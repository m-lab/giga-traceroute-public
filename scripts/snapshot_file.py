"""Record which snapshot prefix the published corpus lives under.

``finalize`` writes ``output/plots/snapshot.txt``; the Pages build reads it and
passes the composed base to ``freeze_site.freeze(plot_base=...)``, so the viewer
points at that run's immutable prefix.

A sibling file rather than a key inside ``manifest.json``: Plan A's ``merge`` and
``manifest_object_names`` treat every top-level manifest key as a country code,
so a metadata key there would corrupt that contract.

Usage:
    python scripts/snapshot_file.py output/plots/snapshot.txt \\
        --bucket-url https://storage.googleapis.com/giga_traceroutes
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from giga_traceroute.snapshot import plot_base_for

_SNAPSHOT_RE = re.compile(r"[0-9]{6}-[0-9a-f]{7}")


def write_snapshot(path: Path, snapshot: str) -> Path:
    """Write ``snapshot`` to ``path``, validating its form first."""
    if not _SNAPSHOT_RE.fullmatch(snapshot):
        raise ValueError(f"not a snapshot id: {snapshot!r}")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{snapshot}\n", encoding="utf-8")
    return path


def read_snapshot(path: Path) -> str:
    """Read and validate the snapshot id at ``path``."""
    value = Path(path).read_text(encoding="utf-8").strip()
    if not _SNAPSHOT_RE.fullmatch(value):
        raise ValueError(f"not a snapshot id: {value!r}")
    return value


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", type=Path)
    ap.add_argument("--bucket-url", required=True)
    args = ap.parse_args()
    print(plot_base_for(args.bucket_url, read_snapshot(args.path)))


if __name__ == "__main__":
    main()
