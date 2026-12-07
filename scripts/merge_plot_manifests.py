"""Merge per-country manifest fragments into output/plots/manifest.json.

Each matrix job writes ``manifest-<cc>.json`` *after* uploading that country's
plots, so a fragment's existence is evidence the upload happened. Merging them is
therefore a consistency proof rather than an assumption — a country whose job
failed contributes no fragment and is caught by the coverage gate.

Usage:
    python scripts/merge_plot_manifests.py output/plots/manifest-*.json \\
        -o output/plots/manifest.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def merge(fragments: list[dict]) -> dict:
    """Country-sorted union of fragments.

    Raises ``ValueError`` if two fragments claim the same country: that means
    the matrix ran a country twice, which is a bug worth failing on rather than
    resolving by last-write-wins.
    """
    merged: dict = {}
    for fragment in fragments:
        for cc, periods in fragment.items():
            if cc in merged:
                raise ValueError(f"duplicate country in fragments: {cc}")
            merged[cc] = periods
    return dict(sorted(merged.items()))


def merge_files(paths: list[Path]) -> dict:
    """Read fragment JSON files and merge them."""
    return merge([json.loads(Path(p).read_text(encoding="utf-8")) for p in paths])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("fragments", nargs="+", type=Path)
    ap.add_argument("-o", "--output", type=Path, required=True)
    args = ap.parse_args()

    merged = merge_files(args.fragments)
    n_files = sum(len(files)
                  for periods in merged.values()
                  for analyses in periods.values()
                  for files in analyses.values())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(merged, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {args.output} — {len(merged)} countries, {n_files} plot files")


if __name__ == "__main__":
    main()
