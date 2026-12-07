"""Carry manually refreshed countries into an automated refresh.

A case study with ``refresh: manual`` (Uzbekistan) gets no matrix job, so it
produces no manifest fragment and uploads nothing to the new snapshot. Without
this, finalize would publish a manifest with that country missing -- the
coverage gate would fail, and even past it the site would lose the country.

This writes a ``manifest-<cc>.json`` fragment for each manual country from the
previously committed manifest, so ``merge_plot_manifests.py`` merges it exactly
like a fragment from a matrix job. The workflow then copies the country's plots
from the bucket's root ``plot/<cc>/`` (where a manual regeneration uploads them)
into the new snapshot prefix, and ``verify_manifest.py`` proves the two agree.

Usage:
    git show HEAD:output/plots/manifest.json > /tmp/previous_manifest.json
    python -m scripts.carry_forward_manual /tmp/previous_manifest.json \\
        --out-dir /tmp/fragments --root .
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def fragments(previous: dict, manual_ccs: list[str]) -> dict[str, dict]:
    """One ``{cc: periods}`` fragment per manual country, from ``previous``.

    Raises ``KeyError`` when a manual country is absent from the previous
    manifest: there is nothing to carry forward, and publishing without it is the
    silent loss the coverage gate exists to prevent.
    """
    missing = [cc for cc in manual_ccs if cc not in previous]
    if missing:
        raise KeyError(
            f"manual countries absent from the previous manifest: {', '.join(missing)}")
    return {cc: {cc: previous[cc]} for cc in manual_ccs}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("previous", type=Path, help="previously committed manifest.json")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--root", default=".", help="repo root (default: %(default)s)")
    args = ap.parse_args()

    from scripts.emit_matrix import manual_ccs

    manual = manual_ccs(Path(args.root))
    previous = json.loads(args.previous.read_text(encoding="utf-8"))
    try:
        frags = fragments(previous, manual)
    except KeyError as e:
        print(f"ERROR: {e.args[0]}", file=sys.stderr)
        return 1
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for cc, frag in frags.items():
        (args.out_dir / f"manifest-{cc}.json").write_text(
            json.dumps(frag, separators=(",", ":")), encoding="utf-8")
    # stdout is the list of codes, one per line, for the workflow's copy loop.
    for cc in manual:
        print(cc)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
