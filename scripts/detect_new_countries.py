"""Add a case study for every GIGA registry country that has tests but no config.

A country qualifies when GIGA's school registry (``hermes_union.giga_school_ips``)
lists it, it has no case study yet, and it has had at least ``--min-tests``
(default 100) Giga Meter tests in at least one month. Its generated config runs
from the first month it has any test through ``--through``, so countries that
appear partway through the collection keep their whole history.

Design: docs/superpowers/specs/2026-11-11-auto-new-countries-design.md.

    python -m scripts.detect_new_countries --through 2026-10        # writes configs
    python -m scripts.detect_new_countries --through 2026-10 --dry-run
    python -m scripts.detect_new_countries --through 2026-10 --print-backfill

Writes ``output/new_countries.json`` (the countries it added). The monthly
refresh reads it to back-fill their earlier months and to name them in the PR.
"""
from __future__ import annotations

import argparse
import calendar
import datetime as dt
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

BILLING_PROJECT = "mlab-collaboration"
FIRST_DATA_DAY = "2025-01-01"      # giga_meter_measurements starts in January 2025
UNKNOWN_ISO3 = "XXX"


@dataclass(frozen=True)
class NewCountry:
    iso3: str
    first_month: str               # YYYY-MM, first month with any test


def qualifying(counts: pd.DataFrame, configured: set[str],
               min_tests: int = 100) -> list[NewCountry]:
    """Registry countries without a case study that reach ``min_tests`` in some month."""
    c = counts[(counts["iso3"] != UNKNOWN_ISO3) & ~counts["iso3"].isin(configured)
               & (counts["tests"] > 0)]
    out = []
    for iso3, g in c.groupby("iso3"):
        if g["tests"].max() >= min_tests:
            out.append(NewCountry(str(iso3), str(g["month"].min())))
    return sorted(out, key=lambda q: q.iso3)


def months(first: str, last: str) -> list[str]:
    """Every YYYY-MM from ``first`` to ``last`` inclusive."""
    y, m = map(int, first.split("-"))
    out = []
    while f"{y:04d}-{m:02d}" <= last:
        out.append(f"{y:04d}-{m:02d}")
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def _month_parts(ym: str) -> tuple[str, str, str, str]:
    """(label, slug, date_start, date_end) for a YYYY-MM, in add_period's naming."""
    y, m = map(int, ym.split("-"))
    name = calendar.month_name[m]
    last = calendar.monthrange(y, m)[1]
    return f"{name} {y}", f"{name.lower()}{y}", f"{ym}-01", f"{ym}-{last:02d}"


def _country(iso3: str):
    import pycountry
    c = pycountry.countries.get(alpha_3=iso3)
    if c is None:
        raise ValueError(f"unknown ISO3 {iso3!r}")
    name = getattr(c, "common_name", None) or c.name
    return c.alpha_2, name


def new_config(iso3: str, first_month: str, through: str) -> tuple[str, str]:
    """(directory name, config.yaml text) in the minimal form most configs use."""
    cc, name = _country(iso3)
    dirname = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
    lines = [
        f'country_code: "{cc}"',
        f'country_name: "{name}"',
        "",
        f"# Added by scripts/detect_new_countries.py: GIGA's school registry lists",
        f"# {iso3} and it first had Giga Meter tests in {first_month}.",
        "school_ip_lists:",
        '  - label: "all"',
        '    source: "bigquery"',
        f'    iso3_code: "{iso3}"',
        "",
        "data_periods:",
    ]
    for ym in months(first_month, through):
        label, slug, start, end = _month_parts(ym)
        lines += [
            f'  - label: "{label}"',
            f'    parquet: "output/cache/giga_{cc}_{slug}.parquet"',
            '    school_ips: "all"',
            '    source: "giga_meter"',
            f'    date_start: "{start}"',
            f'    date_end: "{end}"',
            "",
        ]
    lines += ["servers:", "  local: []", "  international: []", "",
              "server_hosting_asns: [396982, 15169]", "",
              'output_dir: "output/plots"',
              f'results_dir: "output/results/{dirname}"', ""]
    return dirname, "\n".join(lines)


def write_configs(root: Path, news: list[NewCountry], through: str) -> list[dict]:
    """Write a config per new country (never over an existing one); record them."""
    root = Path(root)
    written = []
    for q in news:
        dirname, text = new_config(q.iso3, q.first_month, through)
        path = root / "case_studies" / dirname / "config.yaml"
        if path.parent.exists():
            continue
        path.parent.mkdir(parents=True)
        path.write_text(text, encoding="utf-8")
        cc, name = _country(q.iso3)
        written.append({"iso3": q.iso3, "cc": cc, "name": name, "dir": dirname,
                        "first_month": q.first_month})
    side = root / "output" / "new_countries.json"
    side.parent.mkdir(parents=True, exist_ok=True)
    side.write_text(json.dumps(written, indent=2), encoding="utf-8")
    return written


def backfill_months(written: list[dict], through: str) -> list[tuple[str, str, str]]:
    """(date_start, date_end, slug) for every month before ``through`` a new country needs."""
    if not written:
        return []
    first = min(w["first_month"] for w in written)
    out = []
    for ym in months(first, through):
        if ym == through:
            continue
        _, slug, start, end = _month_parts(ym)
        out.append((start, end, slug))
    return out


def count_query(through: str) -> str:
    """Tests per registry country per month, up to the end of ``through``."""
    _, _, _, end = _month_parts(through)
    return f"""
WITH reg AS (
  SELECT DISTINCT ip_address, iso3_code, month_start
  FROM `mlab-collaboration.hermes_union.giga_school_ips`
  WHERE iso3_code != '{UNKNOWN_ISO3}' AND ip_address IS NOT NULL),
t AS (
  SELECT DISTINCT id, src, DATE_TRUNC(partition_date, MONTH) AS m
  FROM `mlab-collaboration.hermes_union.giga_meter_measurements`
  WHERE partition_date BETWEEN '{FIRST_DATA_DAY}' AND '{end}')
SELECT r.iso3_code AS iso3, FORMAT_DATE('%Y-%m', t.m) AS month,
       COUNT(DISTINCT t.id) AS tests
FROM t JOIN reg r ON r.ip_address = t.src AND r.month_start <= t.m
GROUP BY 1, 2"""


def fetch_counts(through: str) -> pd.DataFrame:
    from google.cloud import bigquery
    client = bigquery.Client(project=BILLING_PROJECT)
    sql = count_query(through)
    dry = client.query(sql, job_config=bigquery.QueryJobConfig(
        dry_run=True, use_query_cache=False))
    print(f"  counting tests per registry country: "
          f"{(dry.total_bytes_processed or 0) / 2**30:.2f} GiB, billed to {BILLING_PROJECT}")
    return client.query(sql).result().to_dataframe(create_bqstorage_client=False)


def _previous_month() -> str:
    first = dt.date.today().replace(day=1)
    return (first - dt.timedelta(days=1)).strftime("%Y-%m")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--through", default=_previous_month(),
                    help="last month to include, YYYY-MM (default: previous month)")
    ap.add_argument("--min-tests", type=int, default=100)
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--dry-run", action="store_true", help="report, write nothing")
    ap.add_argument("--print-backfill", action="store_true",
                    help="print 'start end slug' per month output/new_countries.json needs")
    args = ap.parse_args(argv)

    if args.print_backfill:
        side = json.loads((args.root / "output" / "new_countries.json").read_text())
        for start, end, slug in backfill_months(side, args.through):
            print(start, end, slug)
        return 0

    from giga_traceroute.assign import configured_countries
    configured = set(configured_countries(args.root))
    news = qualifying(fetch_counts(args.through), configured, args.min_tests)
    if not news:
        print("no new registry countries")
    for q in news:
        print(f"  new: {q.iso3} (first tests {q.first_month})")
    if args.dry_run:
        return 0
    written = write_configs(args.root, news, args.through)
    names = ", ".join(f"{w['name']} from {w['first_month']}" for w in written)
    print(f"wrote {len(written)} config(s): {names or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
