"""Build webapp/static/servers.json: M-Lab site -> location + hosting network.

Merges two sources, both keyed by site code (e.g. "nbo01"):
  1. M-Lab siteinfo registrations (authoritative location): city, country,
     continent, lat/lon, metro.
  2. The cached traceroute parquets (hosting network): dst_asn, plus AS org
     and PeeringDB name resolved from the destination hop's annotations.

Location falls back to the data (dst_city/country/lat/lon) when siteinfo has
no entry for a site. Run from the repo root:

    conda activate scamper-analysis && python scripts/build_servers_json.py
"""
from __future__ import annotations

import collections
import glob
import json
import os
import urllib.request

import db_dtypes  # noqa: F401  (registers the BigQuery 'dbdate' dtype)
import pyarrow.parquet as pq

SITEINFO_URL = "https://locate.measurementlab.net/v2/siteinfo/registrations"
OUT = "webapp/static/servers.json"
CHEAP_COLS = ["dst_site", "dst_city", "dst_country", "dst_asn", "dst_lat", "dst_lon"]
HOP_SAMPLE_ROWS = 20000  # per parquet, for org/peeringdb resolution


def load_siteinfo() -> dict:
    """site code -> {city, country, continent, lat, lon, metro} from M-Lab."""
    try:
        with urllib.request.urlopen(SITEINFO_URL, timeout=30) as r:
            raw = json.load(r)
    except Exception as e:  # offline / unreachable: skip, fall back to data
        print(f"  siteinfo fetch failed ({e}); using data-derived location only")
        return {}
    out = {}
    for entry in raw.values():
        reg = entry.get("Registration") or {}
        site = reg.get("Site")
        if not site or site in out:
            continue
        out[site] = {
            "city": reg.get("City"),
            "country": reg.get("CountryCode"),
            "continent": reg.get("ContinentCode"),
            "lat": reg.get("Latitude"),
            "lon": reg.get("Longitude"),
            "metro": reg.get("Metro"),
        }
    print(f"  siteinfo: {len(out)} sites")
    return out


def sweep_parquets() -> dict:
    """site -> {city, country, lat, lon, asn, org, peeringdb} from the data."""
    sites: dict[str, dict] = {}
    org_ct: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    pdb_ct: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)

    for f in sorted(glob.glob("output/cache/giga_*.parquet")):
        pf = pq.ParquetFile(f)
        # cheap columns across all rows: location + hosting ASN
        tbl = pf.read(columns=CHEAP_COLS).to_pandas()
        for site, g in tbl.groupby("dst_site"):
            if not site:
                continue
            rec = sites.setdefault(site, {})
            rec.setdefault("city", _first(g["dst_city"]))
            rec.setdefault("country", _first(g["dst_country"]))
            rec.setdefault("lat", _firstf(g["dst_lat"]))
            rec.setdefault("lon", _firstf(g["dst_lon"]))
            asn = _first(g["dst_asn"])
            if asn is not None:
                rec.setdefault("asn", int(asn))
        # org / peeringdb from a bounded sample of destination hops
        try:
            batch = next(pf.iter_batches(batch_size=HOP_SAMPLE_ROWS,
                                         columns=["dst_site", "dst_asn",
                                                  "forward_updated_node_details"]))
            hop_df = batch.to_pandas()
        except StopIteration:
            continue
        for _, row in hop_df.iterrows():
            site, asn, hops = row["dst_site"], row["dst_asn"], row["forward_updated_node_details"]
            if not site or asn is None or hops is None:
                continue
            for h in hops:
                try:
                    if h.get("associated_asn") == int(asn):
                        if h.get("associated_org"):
                            org_ct[site][h["associated_org"]] += 1
                        if h.get("associated_peeringdb_name"):
                            pdb_ct[site][h["associated_peeringdb_name"]] += 1
                except Exception:
                    pass
        print(f"  {os.path.basename(f)}: {tbl['dst_site'].nunique()} sites")

    for site, rec in sites.items():
        if org_ct[site]:
            rec["org"] = org_ct[site].most_common(1)[0][0]
        if pdb_ct[site]:
            rec["peeringdb"] = pdb_ct[site].most_common(1)[0][0]
    return sites


def _first(s):
    s = s.dropna()
    return s.iloc[0] if len(s) else None


def _firstf(s):
    v = _first(s)
    return round(float(v), 4) if v is not None else None


def main():
    print("Building servers.json …")
    siteinfo = load_siteinfo()
    data = sweep_parquets()

    servers = {}
    for site in sorted(set(data) | set(siteinfo)):
        d = data.get(site, {})
        si = siteinfo.get(site, {})
        servers[site] = {
            "site": site,
            # location: prefer authoritative siteinfo, fall back to the data
            "city": si.get("city") or d.get("city"),
            "country": si.get("country") or d.get("country"),
            "continent": si.get("continent"),
            "lat": si.get("lat") if si.get("lat") is not None else d.get("lat"),
            "lon": si.get("lon") if si.get("lon") is not None else d.get("lon"),
            "metro": si.get("metro"),
            # hosting network: from the traceroute data
            "asn": d.get("asn"),
            "org": d.get("org"),
            "peeringdb": d.get("peeringdb"),
        }

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(servers, fh, indent=1, sort_keys=True)
    print(f"Wrote {OUT}: {len(servers)} sites "
          f"({sum(1 for v in servers.values() if v['asn'])} with hosting ASN)")


if __name__ == "__main__":
    main()
