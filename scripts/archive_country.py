"""Move one country's cached parquets between the repo and the shared archive.

``giga_traceroute/archive.py`` deliberately knows nothing about case-study
configs, and its ``push_cache`` requires an explicit ``filenames`` list because
``output/cache/`` is flat and shared by every country — a glob there would file
one country's parquets under another. This module is the bridge that reads a
config and supplies that list.

Usage:
    python scripts/archive_country.py pull --cc FJ \\
        --config case_studies/fiji/config.yaml --bucket my-archive
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path

import yaml

from giga_traceroute.archive import pull_cache, push_cache

DEFAULT_CACHE_DIR = Path("output/cache")


def period_parquet_names(config_path: Path) -> list[str]:
    """Sorted, de-duplicated parquet basenames from a config's data periods."""
    cfg = yaml.safe_load(Path(config_path).read_text(encoding="utf-8")) or {}
    names = {
        os.path.basename(p["parquet"])
        for p in (cfg.get("data_periods") or [])
        if p.get("parquet")
    }
    return sorted(names)


def run(action: str, bucket, cc: str, config_path: Path, cache_dir: Path,
        only: list[str] | None = None) -> list[str]:
    """Perform ``pull`` or ``push`` for one country. Returns the filenames moved.

    ``only`` restricts a push to those basenames, which must belong to the
    config. The monthly refresh pushes just the month it fetched: older
    periods are not on the runner at that point.
    """
    if action == "pull":
        return pull_cache(bucket, cc, cache_dir)
    if action == "push":
        names = period_parquet_names(config_path)
        if only is not None:
            stray = sorted(set(only) - set(names))
            if stray:
                raise ValueError(f"{', '.join(stray)} not in {config_path}'s periods")
            names = [n for n in names if n in set(only)]
        return push_cache(bucket, cc, cache_dir, names)
    raise ValueError(f"action must be 'pull' or 'push', got {action!r}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action", choices=["pull", "push"])
    ap.add_argument("--cc", required=True, help="ISO 3166-1 alpha-2 country code")
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--bucket", required=True, help="archive bucket name (shares the plot bucket)")
    ap.add_argument("--cache-dir", type=Path, default=DEFAULT_CACHE_DIR)
    ap.add_argument("--only", nargs="+", metavar="FILE",
                    help="push only these parquet basenames (must be in the config)")
    args = ap.parse_args()

    from google.cloud import storage

    bucket = storage.Client().bucket(args.bucket)
    moved = run(args.action, bucket, args.cc, args.config, args.cache_dir,
                only=args.only)
    print(f"{args.action}: {len(moved)} file(s) for {args.cc}")
    for name in moved:
        print(f"  {name}")


if __name__ == "__main__":
    main()
