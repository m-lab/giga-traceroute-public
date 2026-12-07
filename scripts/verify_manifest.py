"""Fail the build when manifest.json and the plot bucket disagree.

Today the manifest is committed by hand and must match a hand-synced bucket,
with nothing checking it: commit-without-sync gives 404s in production,
sync-without-commit gives invisible plots. This closes that loop.

Pure set logic lives in ``manifest_object_names`` and ``diff_manifest`` so it is
testable without credentials; the bucket listing happens only in ``main``.

Usage:
    python scripts/verify_manifest.py output/plots/manifest.json \\
        --snapshot 202609-abc1234 --bucket giga_traceroutes
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def manifest_object_names(manifest: dict, snapshot: str) -> set[str]:
    """Every object name the manifest references, snapshot-prefixed.

    Mirrors the URL layout in ``webapp/catalog.py``:
    ``<snapshot>/plot/<cc>/<period>/<analysis>/<file>``.
    """
    names: set[str] = set()
    for cc, periods in manifest.items():
        for period, analyses in periods.items():
            for analysis, files in analyses.items():
                for filename in files:
                    names.add(
                        f"{snapshot}/plot/{cc}/{period}/{analysis}/{filename}")
    return names


def diff_manifest(
    manifest_names: set[str], bucket_names: set[str]
) -> tuple[set[str], set[str]]:
    """Return ``(missing, orphaned)``.

    ``missing`` is referenced by the manifest but absent from the bucket — these
    are 404s waiting to happen and must fail the build. ``orphaned`` is present
    but unreferenced, which only wastes storage and is reported as a warning.
    """
    return manifest_names - bucket_names, bucket_names - manifest_names


def list_bucket(bucket, snapshot: str) -> set[str]:
    """Object names under one snapshot prefix. Network call; not unit-tested."""
    return {b.name for b in bucket.list_blobs(prefix=f"{snapshot}/plot/")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest", type=Path)
    ap.add_argument("--snapshot", required=True)
    ap.add_argument("--bucket", required=True)
    args = ap.parse_args()

    from google.cloud import storage

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    expected = manifest_object_names(manifest, args.snapshot)
    found = list_bucket(storage.Client().bucket(args.bucket), args.snapshot)
    missing, orphaned = diff_manifest(expected, found)

    print(f"manifest references {len(expected)} objects; "
          f"bucket holds {len(found)} under {args.snapshot}/plot/")
    if orphaned:
        print(f"warning: {len(orphaned)} unreferenced objects, e.g. "
              f"{sorted(orphaned)[:3]}")
    if missing:
        print(f"ERROR: {len(missing)} referenced objects are absent:",
              file=sys.stderr)
        for name in sorted(missing)[:20]:
            print(f"  {name}", file=sys.stderr)
        if len(missing) > 20:
            print(f"  … and {len(missing) - 20} more", file=sys.stderr)
        return 1
    print("manifest and bucket agree")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
