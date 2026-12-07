"""Write output/plots/manifest.json — the plot filenames per country/period/analysis.

The viewer normally lists plots by scanning output/plots. When the plot files
live elsewhere (e.g. a Cloud Run container that serves the pages but loads the
1.4 GB of plots from a bucket), the container can't scan them — so it reads this
small manifest instead. Run on a host where output/plots is present.

Usage:
    python scripts/build_plots_manifest.py
"""
import json
import re
from pathlib import Path

from webapp.catalog import PLOTS_DIR, order_plot_files

_CC_RE = re.compile(r"[a-z]{2}")


def build(root: str = ".", only_cc: str | None = None) -> Path:
    """Write the plot manifest and return its path.

    ``only_cc`` restricts the scan to one country and writes a *fragment* at
    ``output/plots/manifest-<cc>.json`` instead of the whole-tree
    ``manifest.json``. A per-country CI matrix has only its own country's plot
    tree, so it emits a fragment; a later step merges the fragments.

    A fragment exists only because that country's job already uploaded its
    plots, which is what makes the merge a consistency proof rather than an
    assumption.

    Raises ``ValueError`` if ``only_cc`` is not a two-letter lowercase ISO
    country code, rather than interpolating it into the output path unchecked.
    """
    plots = Path(root) / PLOTS_DIR
    manifest: dict = {}
    n_files = 0
    cc_dirs = sorted(p for p in plots.iterdir() if p.is_dir())
    if only_cc is not None:
        if not _CC_RE.fullmatch(only_cc):
            raise ValueError(
                f"only_cc must be a two-letter lowercase country code, got {only_cc!r}")
        cc_dirs = [p for p in cc_dirs if p.name == only_cc]
    for cc_dir in cc_dirs:
        for per_dir in sorted(p for p in cc_dir.iterdir() if p.is_dir()):
            for an_dir in sorted(p for p in per_dir.iterdir() if p.is_dir()):
                files = order_plot_files(
                    an_dir.name,
                    (f.name for f in an_dir.iterdir()
                     if f.suffix in (".json", ".html")))
                if files:
                    (manifest.setdefault(cc_dir.name, {})
                             .setdefault(per_dir.name, {}))[an_dir.name] = files
                    n_files += len(files)
    name = "manifest.json" if only_cc is None else f"manifest-{only_cc}.json"
    out = plots / name
    out.write_text(json.dumps(manifest, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {out} — {len(manifest)} countries, {n_files} plot files")
    return out


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--only-cc", default=None,
                    help="build a fragment for one country instead of the "
                         "whole tree (writes manifest-<cc>.json)")
    ap.add_argument("--root", default=".", help="repo root (default: %(default)s)")
    args = ap.parse_args()
    build(args.root, only_cc=args.only_cc)
