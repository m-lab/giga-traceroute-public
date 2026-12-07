"""
Record the per-period parquets and their sizes, so a static export can link
them without having them on disk.

``webapp.catalog.download_info`` normally stats the parquet to get its size.
That works locally, but ``output/cache/`` is gitignored, so in CI — where the
site is frozen — the files are absent and every download link silently
disappears. This is the same problem ``build_plots_manifest.py`` solves for
figures: commit a small index, and let the export read that when the real
files are elsewhere.

Run after syncing parquets to the bucket:

    python scripts/build_parquet_manifest.py                        # sizes from output/cache/
    python scripts/build_parquet_manifest.py --bucket <bucket>      # sizes from gs://<bucket>/parquet/

The monthly refresh uses ``--bucket``: in CI no single job holds every
country's parquets, but the bucket's ``parquet/`` prefix, which the site links
to, does. A period whose file is not there is left out, so the index never
links a download that would 404.

Writes ``output/plots/parquet_manifest.json``:

    {"mn": {"july_2026": {"filename": "giga_MN_july2026.parquet",
                          "bytes": 806912}}}
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

import yaml

MANIFEST = Path("output/plots/parquet_manifest.json")


def _slugify_period(label: str) -> str:
    """Must match webapp.catalog._slugify_period."""
    return (label.lower().replace(" ", "_").replace("(", "").replace(")", "")
            .replace("+", "plus"))


def bucket_sizes(bucket_name: str, prefix: str = "parquet/") -> dict[str, int]:
    """``{filename: bytes}`` for every object under ``gs://<bucket>/<prefix>``."""
    from google.cloud import storage
    bucket = storage.Client().bucket(bucket_name)
    return {b.name[len(prefix):]: b.size
            for b in bucket.list_blobs(prefix=prefix) if b.name != prefix}


def build(root: Path = Path("."), sizes: dict[str, int] | None = None) -> dict:
    """``{cc: {period_slug: {filename, bytes}}}`` for every configured period.

    Sizes come from the local file by default, or from ``sizes`` (filename to
    bytes, e.g. ``bucket_sizes``) when given. Periods with no file are omitted.
    """
    out: dict[str, dict[str, dict]] = {}
    n_missing = 0
    for cfg_path in sorted((root / "case_studies").glob("*/config.yaml")):
        if cfg_path.parent.name == "_template":
            continue
        cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
        cc = (cfg.get("country_code") or "").lower()
        if not cc:
            continue
        for per in cfg.get("data_periods") or []:
            label, rel = per.get("label"), per.get("parquet")
            if not label or not rel:
                continue
            path = (root / rel)
            if sizes is not None:
                size = sizes.get(path.name)
            else:
                size = path.stat().st_size if path.is_file() else None
            if size is None:
                n_missing += 1
                continue
            out.setdefault(cc, {})[_slugify_period(label)] = {
                "filename": path.name,
                "bytes": size,
            }
    if n_missing:
        where = "in the bucket" if sizes is not None else "on disk"
        print(f"  ({n_missing} configured parquets not {where}; omitted)")
    return out


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bucket", help="take sizes from gs://<bucket>/parquet/ "
                                     "instead of output/cache/")
    args = ap.parse_args(argv)
    manifest = build(sizes=bucket_sizes(args.bucket) if args.bucket else None)
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(manifest, indent=1, sort_keys=True),
                        encoding="utf-8")
    n = sum(len(v) for v in manifest.values())
    total = sum(e["bytes"] for v in manifest.values() for e in v.values())
    print(f"wrote {MANIFEST} — {len(manifest)} countries, {n} parquets, "
          f"{total / 1e9:.2f} GB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
