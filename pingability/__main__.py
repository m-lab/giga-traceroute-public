"""CLI for the school-IP pingability pipeline.

    conda activate scamper-analysis
    PYTHONPATH=. python -m pingability --dry-run     # cost only
    PYTHONPATH=. python -m pingability               # table + maps
    PYTHONPATH=. python -m pingability --refresh     # re-query BigQuery

``PYTHONPATH=.`` matters: without it an editable install can resolve
``pingability`` to a stale worktree copy.

Outputs land in ``output/pingability/``. The maps aggregate by coordinate, so
no individual IP address is ever rendered.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

from pingability import emit, maps, metrics, query

DEFAULT_OUT = query.REPO_ROOT / "output" / "pingability"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="python -m pingability",
        description="School-IP pingability (pingable-proxy) by country and month.")
    p.add_argument("--countries", nargs="*", metavar="CC",
                   help="ISO-2 codes; default is every case study")
    p.add_argument("--out-dir", default=str(DEFAULT_OUT), type=Path)
    p.add_argument("--cache", default=str(query.DEFAULT_CACHE), type=Path,
                   help="IP-month parquet cache path")
    p.add_argument("--refresh", action="store_true",
                   help="re-query BigQuery even if the cache exists")
    p.add_argument("--dry-run", action="store_true",
                   help="print the byte estimate and exit without querying")
    p.add_argument("--month", metavar="YYYY-MM",
                   help="month for the maps; default is the latest complete one")
    p.add_argument("--no-maps", action="store_true", help="table only")
    args = p.parse_args(argv)

    countries = [c.upper() for c in (args.countries or query.case_study_countries())]
    print(f"Countries ({len(countries)}): {' '.join(countries)}\n")

    if args.dry_run:
        sql = query.build_query(countries)
        scanned = query.dry_run_bytes(sql)
        print(f"Billing project : {query.BILLING_PROJECT}")
        print(f"Would scan      : {scanned / 2**30:.2f} GiB "
              f"(~${scanned / 2**40 * 5:.3f} at $5/TiB)")
        print("Full scan is deliberate: partition_date cannot prune this metric.")
        return 0

    ip_month = query.fetch_ip_month(countries, cache_path=args.cache,
                                    refresh=args.refresh)
    if ip_month.empty:
        print("No rows returned — nothing to write.")
        return 1

    table = metrics.country_month_table(
        ip_month, country_names=query.case_study_country_names())
    summary_month = args.month or _default_month(ip_month)
    for path in emit.write_all(table, args.out_dir, summary_month=summary_month):
        print(f"Wrote {path}")

    _print_summary(table)

    if args.no_maps:
        return 0

    month = args.month or _default_month(ip_month)
    if month is None:
        print("\nNo month available for maps.")
        return 0
    print(f"\nMaps for {month}:")
    _write_maps(ip_month, month, args.out_dir)
    return 0


def _default_month(ip_month) -> str | None:
    months = metrics.complete_months(ip_month)
    return pd.Timestamp(months[-1]).strftime("%Y-%m") if months else None


def _write_maps(ip_month: pd.DataFrame, month: str, out_dir: Path) -> None:
    flagged = metrics.add_ip_flags(ip_month)
    flagged = flagged[pd.to_datetime(flagged["month"]).dt.strftime("%Y-%m") == month]
    if flagged.empty:
        print(f"  no data for {month}")
        return

    figures, png_errors, skipped, summary = {}, [], [], {}
    for country, grp in flagged.groupby("src_country", sort=True):
        with_geo = grp[grp["src_lat"].notna() & grp["src_lon"].notna()]
        if with_geo.empty:
            skipped.append(country)
            continue
        figs = maps.write_country_figures(grp, country, month, out_dir)
        png_errors += figs.pop("_png_errors", [])
        figures.update(figs)
        maps.write_country_page(country, figures, month, out_dir)

        loc = metrics.location_summary(grp, "reach_dest")
        loc_asn = metrics.location_summary(grp, "is_reaching_dst_asn")
        summary[country] = {
            "n_ips": int(loc["n_ips"].sum()) if len(loc) else 0,
            "n_locations": len(loc),
            "frac_ip": (loc["n_responsive"].sum() / loc["n_ips"].sum()
                        if len(loc) and loc["n_ips"].sum() else None),
            "frac_asn": (loc_asn["n_responsive"].sum() / loc_asn["n_ips"].sum()
                         if len(loc_asn) and loc_asn["n_ips"].sum() else None),
        }
        # "Giga Meter client IPs", not "school IPs": only ~60% of these are in
        # the school registry in a month that has a snapshot.
        print(f"  {country}: {len(with_geo):,} Giga Meter client IPs at "
              f"{len(loc):,} locations")

    if skipped:
        print(f"  skipped (no geolocated IPs): {' '.join(skipped)}")
    if png_errors:
        print(f"  PNG export failed for {len(png_errors)} figures: {png_errors[0]}")
    if figures:
        print(f"Wrote {maps.write_index(figures, month, Path(out_dir) / 'index.html', summary=summary)}")


def _print_summary(table: pd.DataFrame) -> None:
    """Print the validity checks, not just the headline numbers."""
    print(f"\n{len(table)} country-month rows, "
          f"{table['country'].nunique()} countries, "
          f"{table['month'].nunique()} months")

    violations = int(table["nesting_violations"].sum())
    total = int(table["n_meas"].sum())
    rate = violations / total if total else 0.0
    if rate > 0.005:
        print(f"WARNING: {violations:,} of {total:,} measurements ({rate:.2%}) "
              "have reach_dest true while is_reaching_dst_asn is false. "
              "reach_dest should imply ASN reach — investigate before quoting "
              "frac_asn.")
    else:
        print(f"Nesting check: {violations:,} of {total:,} measurements "
              f"({rate:.3%}) violate reach_dest => ASN reach — negligible, the "
              "nesting holds.")

    registry_months = table[table["registry_snapshot_ips"] > 0]["month"]
    if len(registry_months):
        print(f"Registry-filtered columns available for "
              f"{registry_months.nunique()} of {table['month'].nunique()} months "
              f"(through {registry_months.max()}); n/a after that.")

    thin = table[table["n_ips_lowvol"] > table["n_ips_measured"] * 0.5]
    if len(thin):
        print(f"{len(thin)} country-months have >50% of IPs on <3 measurements — "
              "their fractions are noisy.")

    lowgeo = table[table["geo_coverage"] < 0.9]
    if len(lowgeo):
        print(f"{len(lowgeo)} country-months have <90% of IPs geolocated — "
              "maps show fewer IPs than the table counts.")

    latest = table[table["month"] == table["month"].max()]
    if len(latest):
        print(f"\nLatest month ({latest['month'].iloc[0]}), by IP responsiveness:")
        for _, r in latest.sort_values("frac_ip").iterrows():
            ip_txt = "n/a" if pd.isna(r["frac_ip"]) else f"{r['frac_ip'] * 100:5.1f}%"
            asn_txt = "n/a" if pd.isna(r["frac_asn"]) else f"{r['frac_asn'] * 100:5.1f}%"
            print(f"  {r['country']}  IP {ip_txt}   ASN {asn_txt}   "
                  f"({r['n_ips_measured']:,} IPs)")


if __name__ == "__main__":
    sys.exit(main())
