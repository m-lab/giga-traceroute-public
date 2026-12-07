"""Fetch one month of Giga Meter tests for every country, filed by GIGA's registry.

One query for the whole month (the table is not clustered, so a per-country
query scans the same bytes), then one parquet per configured country at the
path its config already uses. See giga_traceroute/assign.py.

    python -m scripts.fetch_month --start 2026-10-01 --end 2026-10-31 \\
        --slug october2026 [--out-dir output/cache] [--overwrite]

Billed to mlab-collaboration; the dry-run size is printed before the query.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from giga_traceroute import assign


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--start", required=True, help="first day, YYYY-MM-DD")
    ap.add_argument("--end", required=True, help="last day, YYYY-MM-DD (inclusive)")
    ap.add_argument("--slug", required=True, help="parquet slug, e.g. october2026")
    ap.add_argument("--out-dir", type=Path, default=Path("output/cache"))
    ap.add_argument("--root", type=Path, default=Path("."),
                    help="repo root holding case_studies/ (default: %(default)s)")
    ap.add_argument("--overwrite", action="store_true",
                    help="replace country files that already exist")
    args = ap.parse_args(argv)

    s = assign.fetch_month(args.start, args.end, args.slug, args.out_dir,
                           root=args.root, overwrite=args.overwrite)
    total = sum(s.rows_written.values())
    print(f"wrote {total:,} rows for {len(s.rows_written)} countries "
          f"({s.gib_scanned:.2f} GiB scanned)")
    for label, c in (("ambiguous (dropped)", s.counts.ambiguous),
                     ("registry country, no case study", s.counts.unassigned_iso3),
                     ("not a school, country not configured", s.counts.unfiled)):
        if c:
            print(f"  {label}: {sum(c.values()):,}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
