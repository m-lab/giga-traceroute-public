"""Generate per-period interesting-path examples for the study viewer.

For each country config and each data period whose parquet is cached on disk,
pick a few notable example traceroutes and write them to
``output/results/<slug>/<cc>_interesting_paths.json`` keyed by period slug.

This is a standalone artifact (like the advisory CSV): it never regenerates
the markdown report, so it can be re-run cheaply without disturbing anything
else. The viewer renders it as an inline section.

Usage:
    python scripts/build_interesting_paths.py                 # all countries
    python scripts/build_interesting_paths.py rwanda mongolia # subset (by slug)
"""
import glob
import json
import os
import sys

from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.analysis import interesting_paths as ip

MAX_PATHS = 5


def _slug(label):
    return (label.lower().replace(" ", "_").replace("(", "").replace(")", "")
            .replace("+", "plus"))


def build_for_config(cfg_path):
    cfg = CaseStudyConfig.from_yaml(cfg_path)
    cc = cfg.country_code.lower()
    by_period = {}
    for period in cfg.data_periods:
        if not period.parquet:
            continue
        path = cfg.resolve_path(period.parquet)
        if not os.path.exists(path):
            continue
        try:
            school_ips = cfg.load_school_ips_for_period(period)
            records = ip.select_from_parquet(path, MAX_PATHS, client_ips=school_ips)
        except Exception as e:  # never let one bad period abort the rest
            print(f"    !! {period.label}: {e}")
            continue
        if records:
            by_period[_slug(period.label)] = records
        print(f"    {period.label}: {len(records)} paths")
    out_dir = cfg.results_dir
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"{cc}_interesting_paths.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(by_period, fh, indent=2, default=str)
    return out_path, sum(len(v) for v in by_period.values())


def main(argv):
    want = set(argv)
    total = 0
    for cfg_path in sorted(glob.glob("case_studies/*/config.yaml")):
        slug = os.path.basename(os.path.dirname(cfg_path))
        if slug == "_template" or (want and slug not in want):
            continue
        print(f"== {slug} ==")
        out_path, n = build_for_config(cfg_path)
        total += n
        print(f"  -> {out_path} ({n} paths)")
    print(f"\nDone. {total} interesting paths written.")


if __name__ == "__main__":
    main(sys.argv[1:])
