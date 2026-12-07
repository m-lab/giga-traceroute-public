"""Which country a Giga Meter test belongs to: GIGA's registry decides.

A test belongs to the country whose ``hermes_union.giga_school_ips`` lists its
client IP. HERMES geolocation (``src_country``) used to decide this, in the
fetch SQL, and dropped school tests whose IP geolocates abroad: in October
2026 every IP geolocated to Croatia was a Montenegrin school (661 tests).
Geolocation is now kept only to flag the disagreement.

Design: docs/superpowers/specs/2026-11-09-giga-registry-country-design.md.
"""
from __future__ import annotations

import datetime as dt
import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Optional

import pandas as pd
import pyarrow as pa
import pyarrow.compute  # noqa: F401  (registers pa.compute)

from giga_traceroute.school_ips import match_key, normalize_ip

# An unknown-country code in the registry table; never a candidate.
UNKNOWN_ISO3 = "XXX"


@dataclass(frozen=True)
class Resolution:
    """The country an IP is filed under, and whether others listed it too."""
    iso3: str
    multi_listed: bool


def _ip_keys(ips: pd.Series) -> pd.Series:
    """Normalised IP text, None where unparseable; vectorised for IPv4.

    Parsing ~1M registry rows one by one took over a minute; IPv4 text only
    needs a shape check, so only IPv6 goes through ``normalize_ip``.
    """
    text = ips.astype("string").str.strip()
    out = pd.Series(None, index=ips.index, dtype="object")
    v4 = text.str.fullmatch(r"(?:\d{1,3}\.){3}\d{1,3}").fillna(False)
    out[v4] = text[v4]
    v6 = text.str.contains(":", regex=False).fillna(False)
    out[v6] = text[v6].map(normalize_ip)
    return out


def resolve(rows: pd.DataFrame, end_month: dt.date
            ) -> tuple[dict[str, Resolution], set[str]]:
    """Resolve every registry IP to one country, for periods ending in ``end_month``.

    ``rows`` has ``ip_address, iso3_code, month_start`` for every country.
    Candidates are the countries listing the IP in a month up to
    ``end_month`` (the months-to-date rule of ``school_ips.select``). Several
    candidates: the one whose latest listing is most recent wins; a tie on
    that month cannot be settled, so the IP is returned in the ambiguous set.

    A single month's list is thin (KE August 2026: 53 of 499 testing school
    IPs were on August's own list), which is why the latest listing decides
    rather than the test's own month alone.
    """
    if rows.empty:
        return {}, set()
    df = pd.DataFrame({
        "ip": _ip_keys(rows["ip_address"]),
        "iso3": rows["iso3_code"],
        "month": pd.to_datetime(rows["month_start"]),
    })
    df = df[df["ip"].notna() & (df["iso3"] != UNKNOWN_ISO3)
            & (df["month"] <= pd.Timestamp(end_month))]
    latest = df.groupby(["ip", "iso3"], as_index=False)["month"].max()
    by_ip = latest.groupby("ip")["month"]
    latest["n_countries"] = by_ip.transform("size")
    top = latest[latest["month"] == by_ip.transform("max")]
    n_top = top.groupby("ip")["iso3"].transform("size")

    ambiguous = set(top.loc[n_top > 1, "ip"])
    sole = top[n_top == 1]
    resolved = {ip: Resolution(iso3, n > 1) for ip, iso3, n in
                zip(sole["ip"], sole["iso3"], sole["n_countries"])}
    return resolved, ambiguous


# ── routing a fetched month to per-country tables ───────────────────────────

FLAG_COLUMNS = ("geo_country", "registry_iso3", "flag_geo_elsewhere",
                "flag_multi_listed", "ip_version")


def configured_countries(root: Path = Path(".")) -> dict[str, str]:
    """``{iso3: cc}`` for every case study (``cc`` uppercase ISO2).

    The ISO3 comes from a ``source: bigquery`` school-IP list; configs that use
    a CSV list (FJ, MW, MN, UZ) get theirs from pycountry.
    """
    import pycountry
    import yaml

    out: dict[str, str] = {}
    for cfg_path in sorted(Path(root).glob("case_studies/*/config.yaml")):
        if cfg_path.parent.name == "_template":
            continue
        cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
        cc = str(cfg.get("country_code") or "").upper()
        if not cc:
            continue
        iso3 = next((s.get("iso3_code") for s in cfg.get("school_ip_lists") or []
                     if s.get("source") == "bigquery" and s.get("iso3_code")), None)
        if iso3 is None:
            country = pycountry.countries.get(alpha_2=cc)
            iso3 = country.alpha_3 if country else None
        if iso3:
            out[str(iso3).upper()] = cc
    return out


@dataclass
class RouteCounts:
    """Rows the routing could not file, so a report can say they were dropped."""
    ambiguous: Counter = field(default_factory=Counter)        # by geolocated cc
    unassigned_iso3: Counter = field(default_factory=Counter)  # registry country, no case study
    unfiled: Counter = field(default_factory=Counter)          # not a school, cc not configured
    unassigned_by_geo: Counter = field(default_factory=Counter)  # same drops, by geolocated cc

    def update(self, other: "RouteCounts") -> None:
        self.ambiguous.update(other.ambiguous)
        self.unassigned_iso3.update(other.unassigned_iso3)
        self.unfiled.update(other.unfiled)
        self.unassigned_by_geo.update(other.unassigned_by_geo)


def route_batch(batch: pa.RecordBatch, resolved: dict[str, Resolution],
                ambiguous: set[str], iso3_to_cc: dict[str, str],
                counts: RouteCounts) -> dict[str, pa.RecordBatch]:
    """Split one fetched batch into per-country batches, with flag columns.

    A registry IP files the row under its registry country, whatever the
    geolocation says; any other row stays with its geolocated country, as it
    always did. ``src_country`` becomes the filed country and the original is
    kept in ``geo_country``. Rows that cannot be filed are counted, not kept.
    """
    configured = set(iso3_to_cc.values())
    geo = batch.column("src_country").to_pylist()
    target: list[Optional[str]] = []
    reg_iso3, multi, version, canonical = [], [], [], []
    for raw, g in zip(batch.column("client_ip").to_pylist(), geo):
        ip = match_key(raw)
        canonical.append(ip if ip is not None else raw)
        res = resolved.get(ip)
        cc = None
        if ip in ambiguous:
            counts.ambiguous[g or "?"] += 1
        elif res is not None:
            cc = iso3_to_cc.get(res.iso3)
            if cc is None:
                counts.unassigned_iso3[res.iso3] += 1
                counts.unassigned_by_geo[g or "?"] += 1
        elif g in configured:
            cc = g
        else:
            counts.unfiled[g or "?"] += 1
        target.append(cc)
        reg_iso3.append(res.iso3 if res is not None and cc is not None else None)
        multi.append(bool(res is not None and res.multi_listed))
        version.append(None if ip is None else (6 if ":" in ip else 4))

    filed = pa.array(target, type=pa.string())
    # client_ip in canonical form, so every later comparison and per-IP count
    # treats one IPv6 address as one address however HERMES spelled it.
    base = batch.set_column(batch.schema.get_field_index("client_ip"),
                            batch.schema.field("client_ip"),
                            pa.array(canonical, type=batch.schema.field("client_ip").type))
    if "src_country" in base.schema.names:
        base = base.drop_columns(["src_country"])
    full = pa.RecordBatch.from_arrays(
        base.columns + [
            filed,
            pa.array(geo, type=pa.string()),
            pa.array(reg_iso3, type=pa.string()),
            pa.array([t is not None and g != t for t, g in zip(target, geo)]),
            pa.array(multi),
            pa.array(version, type=pa.int8()),
        ],
        names=base.schema.names + ["src_country", *FLAG_COLUMNS])

    out: dict[str, pa.RecordBatch] = {}
    for cc in sorted({t for t in target if t is not None}):
        out[cc] = full.filter(pa.compute.equal(filed, cc))
    return out


# ── fetching one month for every country ────────────────────────────────────

BILLING_PROJECT = "mlab-collaboration"


def routed_schema(schema: pa.Schema) -> pa.Schema:
    """The schema ``route_batch`` produces from a fetched batch's schema."""
    base = [f for f in schema if f.name != "src_country"]
    return pa.schema(base + [
        pa.field("src_country", pa.string()),
        pa.field("geo_country", pa.string()),
        pa.field("registry_iso3", pa.string()),
        pa.field("flag_geo_elsewhere", pa.bool_()),
        pa.field("flag_multi_listed", pa.bool_()),
        pa.field("ip_version", pa.int8()),
    ])


@dataclass
class MonthSummary:
    rows_written: dict[str, int]
    counts: RouteCounts
    gib_scanned: float


def month_parquet(out_dir: Path, cc: str, slug: str) -> Path:
    """Where a country's month lives: the path every config already uses."""
    return Path(out_dir) / f"giga_{cc.upper()}_{slug}.parquet"


def _query_batches(date_start: str, date_end: str) -> tuple[Iterable[pa.RecordBatch], float]:
    from google.cloud import bigquery
    from giga_traceroute.core import arrow_batches, build_query

    sql = build_query(None, date_start, date_end)
    client = bigquery.Client(project=BILLING_PROJECT)
    dry = client.query(sql, job_config=bigquery.QueryJobConfig(
        dry_run=True, use_query_cache=False))
    gib = (dry.total_bytes_processed or 0) / 2**30
    print(f"  Giga Meter {date_start} → {date_end}, all countries: "
          f"{gib:.2f} GiB, billed to {BILLING_PROJECT}")
    job = client.query(sql)
    return arrow_batches(job), gib


def fetch_month(date_start: str, date_end: str, slug: str, out_dir: Path, *,
                root: Path = Path("."), overwrite: bool = False,
                batches: Optional[Iterable[pa.RecordBatch]] = None,
                registry_rows: Optional[pd.DataFrame] = None,
                countries: Optional[dict[str, str]] = None) -> MonthSummary:
    """Fetch one month of Giga Meter tests once, file them per country.

    Writes ``giga_<CC>_<slug>.parquet`` for every configured country (an empty
    file where it had no tests, so the next run does not refetch) and
    ``giga_assign_<slug>.json`` with what was written and what was dropped.
    All-or-nothing: files are written as ``.part`` and renamed only once the
    whole stream has been read, so an interrupted fetch leaves nothing that
    later looks complete. With ``overwrite=False`` an existing country file
    is left untouched.

    ``countries`` (``{iso3: cc}``) overrides the case studies found under
    ``root``. ``batches`` and ``registry_rows`` replace BigQuery in tests.
    """
    from giga_traceroute import school_ips
    import pyarrow.parquet as pq

    out_dir = Path(out_dir)
    iso3_to_cc = countries if countries is not None else configured_countries(root)
    if registry_rows is None:
        registry_rows = school_ips.load_all_rows(root)
    end_month = pd.Timestamp(date_end).date().replace(day=1)
    resolved, ambiguous = resolve(registry_rows, end_month)

    gib = 0.0
    if batches is None:
        batches, gib = _query_batches(date_start, date_end)

    targets = {cc: month_parquet(out_dir, cc, slug) for cc in iso3_to_cc.values()}
    write = {cc for cc, p in targets.items() if overwrite or not p.exists()}
    counts = RouteCounts()
    written = {cc: 0 for cc in write}
    writers: dict[str, pq.ParquetWriter] = {}
    schema: Optional[pa.Schema] = None
    out_dir.mkdir(parents=True, exist_ok=True)
    parts = {cc: targets[cc].with_name(targets[cc].name + ".part") for cc in write}
    try:
        for batch in batches:
            if schema is None:
                schema = routed_schema(batch.schema)
            for cc, rb in route_batch(batch, resolved, ambiguous,
                                      iso3_to_cc, counts).items():
                if cc not in write or rb.num_rows == 0:
                    continue
                if cc not in writers:
                    writers[cc] = pq.ParquetWriter(parts[cc], schema)
                writers[cc].write_batch(rb.cast(schema) if rb.schema != schema else rb)
                written[cc] += rb.num_rows
        if schema is None:
            raise RuntimeError(f"no rows at all for {date_start} → {date_end}; "
                               "refusing to write empty files for every country")
        # The drop counts ride in each file's footer: CI matrix jobs pull the
        # parquets from the archive and nothing else.
        for cc in write:
            meta = {DROP_COUNTS_KEY: json.dumps({
                "ambiguous": int(counts.ambiguous.get(cc, 0)),
                "unassigned": int(counts.unassigned_by_geo.get(cc, 0))})}
            if cc in writers:
                writers[cc].add_key_value_metadata(meta)
            else:
                pq.write_table(schema.empty_table().replace_schema_metadata(
                    {**(schema.metadata or {}), **meta}), parts[cc])
        for w in writers.values():
            w.close()
        writers.clear()
        for cc in write:
            parts[cc].replace(targets[cc])
    except BaseException:
        for w in writers.values():
            w.close()
        for p in parts.values():
            p.unlink(missing_ok=True)
        raise

    side = out_dir / f"giga_assign_{slug}.json"
    side.write_text(json.dumps({
        "date_start": date_start, "date_end": date_end,
        "rows_written": written,
        "ambiguous": dict(counts.ambiguous),
        "unassigned_iso3": dict(counts.unassigned_iso3),
        "unfiled": dict(counts.unfiled),
        "unassigned_by_geo": dict(counts.unassigned_by_geo),
        "gib_scanned": round(gib, 3),
    }, indent=2, sort_keys=True))
    if counts.unassigned_iso3:
        top = ", ".join(f"{k} {v:,}" for k, v in counts.unassigned_iso3.most_common())
        print(f"  Registry countries with no case study: {top}")
    return MonthSummary(written, counts, gib)


# ── what the report says about the filing ───────────────────────────────────

DROP_COUNTS_KEY = "giga_assign_drops"


def drop_counts(parquet_path: str | Path) -> dict:
    """This country's dropped-row counts, from the parquet footer ({} if none)."""
    import pyarrow.parquet as pq
    try:
        meta = pq.read_metadata(str(parquet_path)).metadata or {}
    except (OSError, ValueError):
        return {}
    raw = meta.get(DROP_COUNTS_KEY.encode())
    return json.loads(raw) if raw else {}


def flag_counts(schools: pd.DataFrame, cc: str,
                parquet_path: Optional[str | Path]) -> dict:
    """Per-period counts of location flags and IPv6 among school tests.

    Empty for a parquet written before the registry decided countries (no
    flag columns), so old results render as they always did.
    """
    if "flag_geo_elsewhere" not in schools.columns:
        return {}
    geo = schools.loc[schools["flag_geo_elsewhere"].fillna(False).astype(bool),
                      "geo_country"].fillna("?")
    drops = drop_counts(parquet_path) if parquet_path is not None else {}
    return {
        "n_geo_elsewhere": int(len(geo)),
        "geo_elsewhere_top": [(k, int(v)) for k, v in geo.value_counts().head(3).items()],
        "n_multi_listed": int(schools["flag_multi_listed"].fillna(False).astype(bool).sum()),
        "n_ipv6": int((schools["ip_version"] == 6).sum()),
        **({"n_non_giga_client": int((~schools["client_name"].eq("giga-meter").fillna(False)).sum())}
           if "client_name" in schools.columns else {}),
        "n_ambiguous": drops.get("ambiguous"),
        "n_unassigned": drops.get("unassigned"),
    }
