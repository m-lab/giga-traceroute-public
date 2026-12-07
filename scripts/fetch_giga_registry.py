"""
Snapshot the GIGA Meter registry for one or more country-periods.

Fetch once here, read the snapshot everywhere else. The monthly refresh calls
this in its ``prepare`` stage so the per-country matrix jobs never touch the
API: one consistent registry version per run, reproducible after the fact, and
no N-way hammering of GIGA's backend.

Usage
-----
    # every period declared in a country's config
    python -m scripts.fetch_giga_registry case_studies/mongolia/config.yaml

    # a single period, forcing a refetch of an existing snapshot
    python -m scripts.fetch_giga_registry case_studies/mongolia/config.yaml \
        --period "July 2026" --refresh

    # every case study
    python -m scripts.fetch_giga_registry --all

    # what the key can reach, and how big the corpus is
    python -m scripts.fetch_giga_registry --probe

Exits 0 when there is no API key, printing a notice — absence is a skip, not a
failure, so the seam stays dormant on machines without the secret. Use
``--require-key`` in CI to make a missing key fatal instead.
"""

from __future__ import annotations

import argparse
import glob
import os
import sys

from giga_traceroute import giga_api
from giga_traceroute.config import CaseStudyConfig


def _iso3_from_config(cfg: CaseStudyConfig):
    for sip in cfg.school_ip_lists:
        if getattr(sip, "iso3_code", None):
            return sip.iso3_code
    return None


def probe() -> int:
    """Report what this key can reach. Cheap, and the first thing to run."""
    if not giga_api.available():
        print("No GIGA_METER_API_KEY set.")
        return 1
    print(f"Base: {giga_api.api_base()}")
    try:
        countries = giga_api.fetch_countries()
    except giga_api.GigaApiError as e:
        print(f"!! country list failed: {e}")
        return 1
    print(f"Countries on Giga Meter: {len(countries)}")

    reachable, denied = [], []
    for path in ("/api/v1/dailycheckapp_countries?size=1",
                 "/api/v1/dailycheckapp_schools?size=1",
                 "/api/v1/measurements?size=1",
                 "/api/v1/metrics",
                 "/api/v1/public/schools?size=1",
                 "/api/v1/admin/schools?size=1",
                 "/api/v1/ip-metadata/8.8.8.8",
                 "/api/v1/connectivity?size=1",
                 "/api/v1/measurements/v2?size=1"):
        try:
            giga_api._get(path, retries=1)
            reachable.append(path)
        except giga_api.GigaApiError:
            denied.append(path)
    print("\nReachable:")
    for p in reachable:
        print(f"  ok    {p}")
    print("Denied (above this key's tier):")
    for p in denied:
        print(f"  403   {p}")
    try:
        sample = giga_api._get("/api/v1/measurements?size=5", retries=1) or []
    except giga_api.GigaApiError:
        sample = []
    exposed = exposed_identity_fields(sample)
    print("\nIdentity fields in /measurements (values not shown):")
    for name in IDENTITY_FIELDS:
        print(f"  {'yes' if name in exposed else 'no ':3s}   {name}")
    if "ip_address" not in exposed:
        print("This key's category strips client IPs, so there is no "
              "school-to-IP mapping; attribute through the NDT test UUID.")
    return 0


#: Fields a key category may strip. Their presence is what separates the
#: PUBLIC tier from GIGA_APPS and above (category.config.ts upstream).
IDENTITY_FIELDS = ("ip_address", "school_id", "ClientInfo.IP")


def exposed_identity_fields(records) -> set[str]:
    """Which of ``IDENTITY_FIELDS`` carry a value in any of ``records``."""
    found = set()
    for rec in records or []:
        if not isinstance(rec, dict):
            continue
        if rec.get("ip_address"):
            found.add("ip_address")
        if rec.get("school_id"):
            found.add("school_id")
        client = rec.get("ClientInfo")
        if isinstance(client, dict) and client.get("IP"):
            found.add("ClientInfo.IP")
    return found


def snapshot_config(path: str, only_period: str | None, refresh: bool,
                    skip: set[str] | None = None) -> int:
    cfg = CaseStudyConfig.from_yaml(path)
    if skip and cfg.country_code.upper() in skip:
        print(f"\n{cfg.country_name} ({cfg.country_code}) — skipped by --skip")
        return 0
    iso3 = _iso3_from_config(cfg)
    n_ok = 0
    for period in cfg.data_periods:
        if only_period and period.label != only_period:
            continue
        date_start, date_end = cfg._resolve_period_dates(period)
        print(f"\n{cfg.country_name} ({cfg.country_code}) — {period.label}")
        df = giga_api.fetch_or_load_registry(
            cfg.country_code, period.label, date_start, date_end,
            iso3=iso3, refresh=refresh,
        )
        if df is None:
            continue
        n_ok += 1
        out = giga_api.snapshot_path(cfg.country_code, period.label)
        n_schools = df["giga_id_school"].nunique() if not df.empty else 0
        print(f"  {len(df):,} measurements, {n_schools} schools -> {out}")
    return n_ok


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", nargs="?", help="Path to a case study config.yaml")
    ap.add_argument("--all", action="store_true",
                    help="Every case_studies/*/config.yaml")
    ap.add_argument("--period", help="Only this period label")
    ap.add_argument("--refresh", action="store_true",
                    help="Refetch even if a snapshot exists")
    ap.add_argument("--probe", action="store_true",
                    help="Report which endpoints this key can reach, then exit")
    ap.add_argument("--require-key", action="store_true",
                    help="Exit non-zero if no API key is configured (for CI)")
    ap.add_argument("--skip", action="append", default=[], metavar="CC",
                    help="Skip a country by ISO2 code. Repeatable. Use for UZ, "
                         "whose share of the Giga Meter corpus makes 100-per-page "
                         "API paging impractical (see case_studies/uzbekistan/README.md).")
    args = ap.parse_args()

    if args.probe:
        return probe()

    if not giga_api.available():
        msg = ("GIGA_METER_API_KEY is not set — no registry snapshot written. "
               "The school study will be skipped.")
        if args.require_key:
            print(f"!! {msg}", file=sys.stderr)
            return 1
        print(msg)
        return 0

    if args.all:
        configs = sorted(
            p for p in glob.glob("case_studies/*/config.yaml")
            if os.path.basename(os.path.dirname(p)) != "_template"
        )
    elif args.config:
        configs = [args.config]
    else:
        ap.error("give a config path, or --all, or --probe")

    skip = {c.strip().upper() for c in args.skip}
    total = 0
    for path in configs:
        try:
            total += snapshot_config(path, args.period, args.refresh, skip)
        except Exception as e:  # noqa: BLE001 — one bad country must not stop the rest
            print(f"!! {path}: {e}", file=sys.stderr)
    print(f"\n{total} snapshot(s) available.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
