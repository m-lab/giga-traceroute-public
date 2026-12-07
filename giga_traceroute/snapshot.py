"""Snapshot identifiers for immutable, per-run plot prefixes.

Plots publish to ``<bucket_url>/<snapshot>/plot/<cc>/<period>/<analysis>/<file>``.

The snapshot segment sits BEFORE ``/plot/`` deliberately: ``webapp/catalog.py``
composes plot URLs as ``f"{plot_base()}/plot/{cc}/{period}/{analysis}/{file}"``
with ``/plot/`` hardcoded, so putting the snapshot in the base needs no viewer
change at all.

Immutable per-run prefixes are what let production, staging and each sandbox pin
different corpora safely — which retires the all-environments-at-once pruning
hazard that ``scripts/deploy_static.sh`` currently has to warn about.
"""
from __future__ import annotations

import re

_PERIOD_RE = re.compile(r"[0-9]{6}")
_SHA_RE = re.compile(r"[0-9a-f]{7}")
_SNAPSHOT_RE = re.compile(r"[0-9]{6}-[0-9a-f]{7}")


def snapshot_id(period_yyyymm: str, sha: str) -> str:
    """Compose ``<YYYYMM>-<sha7>``, e.g. ``202609-abc1234``.

    ``sha`` may be a full commit hash; it is lowercased and truncated to seven
    characters. Raises ``ValueError`` on a malformed period or a non-hex sha,
    rather than producing a prefix that would silently scatter plots.
    """
    if not _PERIOD_RE.fullmatch(period_yyyymm):
        raise ValueError(f"period must be YYYYMM, got {period_yyyymm!r}")
    short = sha.strip().lower()[:7]
    if not _SHA_RE.fullmatch(short):
        raise ValueError(f"sha must be at least 7 hex characters, got {sha!r}")
    return f"{period_yyyymm}-{short}"


def plot_base_for(bucket_url: str, snapshot: str) -> str:
    """The ``GIGA_PLOT_BASE`` value that pins ``snapshot``."""
    if not _SNAPSHOT_RE.fullmatch(snapshot):
        raise ValueError(f"not a snapshot id: {snapshot!r}")
    return f"{bucket_url.rstrip('/')}/{snapshot}"
