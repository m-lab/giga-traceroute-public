"""
Config-driven path-map visualizations (geographic + logical + aggregate).

Reuses the rendering functions in ``giga_traceroute.analysis.path_maps`` but
drives them from a case-study YAML: it loads a data period's parquet, filters
to school IPs, picks a median-length representative traceroute for each entry
in ``cfg.representative_paths``, and writes interactive HTML maps to
``plots/<cc>/<period>/path_maps/``.

Usage:
    python scripts/path_maps_config.py case_studies/mongolia/config.yaml
    python scripts/path_maps_config.py case_studies/mongolia/config.yaml --period "May 2026"
"""

import os
import argparse
from collections import OrderedDict

import db_dtypes  # noqa: F401  (registers 'dbdate' for parquet reads)

from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.core import (
    filter_school_measurements, extract_hops, extract_as_path,
)
from giga_traceroute.analysis import path_maps as pm


def pick_median(subset):
    """Pick the traceroute with hop count closest to the median (>2 hops)."""
    if len(subset) == 0:
        return None
    subset = subset.copy()
    subset["_nhops"] = subset["forward_updated_node_details"].apply(
        lambda nd: len(extract_hops(nd))
    )
    subset = subset[subset["_nhops"] > 2]
    if len(subset) == 0:
        return None
    median_hops = subset["_nhops"].median()
    idx = (subset["_nhops"] - median_hops).abs().idxmin()
    return subset.loc[idx]


def select_paths(cfg, schools):
    """Select one representative traceroute per cfg.representative_paths entry."""
    paths = OrderedDict()
    for rp in cfg.representative_paths:
        sub = schools[
            (schools["dst_site"] == rp.dst_site)
            & (schools["src_asn"] == rp.src_asn)
        ]
        row = pick_median(sub)
        if row is not None:
            paths[rp.label] = row
        else:
            print(f"  (no matching traceroute for: {rp.label})")
    return paths


def main():
    ap = argparse.ArgumentParser(description="Config-driven path maps")
    ap.add_argument("config", help="Path to case study config.yaml")
    ap.add_argument("--period", default=None,
                    help="Data-period label (default: first period)")
    args = ap.parse_args()

    cfg = CaseStudyConfig.from_yaml(args.config)
    period = next(
        (p for p in cfg.data_periods if p.label == args.period),
        cfg.data_periods[0],
    )
    print(f"Loading {cfg.country_name} — period '{period.label}'...")
    df = cfg.load_period_data(period)
    school_ips = cfg.load_school_ips_for_period(period)
    schools = filter_school_measurements(df, school_ips)
    print(f"  {len(schools):,} school measurements")

    asn_names = pm.get_asn_names(df)

    # Apply the config's map viewport + center to the geographic renderer.
    vp = cfg.map_viewport or {}
    if vp:
        pm.GEO_CENTER = dict(lat=vp.get("center_lat", 40),
                             lon=vp.get("center_lon", 90))
        pm.GEO_LAT_RANGE = vp.get("lat_range", [10, 65])
        pm.GEO_LON_RANGE = vp.get("lon_range", [25, 150])

    out_dir = cfg.plot_dir(period.label, "path_maps")
    pm.OUT_DIR = out_dir

    print("\nSelecting representative paths...")
    paths = select_paths(cfg, schools)
    for label, row in paths.items():
        as_path = extract_as_path(row["forward_updated_node_details"])
        hops = pm.extract_geo_hops(row)
        countries = []
        for h in hops:
            cc = h.get("cc")
            if cc and (not countries or countries[-1] != cc):
                countries.append(cc)
        print(f"  {label}")
        print(f"    AS: {' → '.join(f'AS{a}' for a in as_path)}  |  "
              f"{len(hops)} geo hops  |  {' → '.join(countries)}")

    if not paths:
        print("No representative paths matched; nothing to draw.")
        return

    tag = f"{cfg.country_name} Schools — {period.label}"
    pm.build_geographic_map(
        paths, asn_names,
        f"{tag}: Geographic Path View", "geographic.html",
    )
    pm.build_logical_path_diagram(
        paths, asn_names,
        f"{tag}: Logical Path View (IP / AS / City / RTT by hop)", "logical.html",
    )

    # Aggregate flow maps: international-only and all paths.
    local_sites = cfg.local_sites
    intl = schools[~schools["dst_site"].isin(local_sites)] if local_sites else schools
    pm.build_aggregate_flow_map(
        intl, asn_names,
        f"{tag}: Aggregate International Flows"
        "<br><sub>Width ∝ measurement count, color = dominant transit ASN</sub>",
        "aggregate_flow_international.html",
    )
    pm.build_aggregate_flow_map(
        schools, asn_names,
        f"{tag}: All Path Flows (Domestic + International)"
        "<br><sub>Width ∝ measurement count, color = dominant transit ASN</sub>",
        "aggregate_flow_all.html",
    )

    print(f"\nDone. Maps written to {out_dir}/")


if __name__ == "__main__":
    main()
