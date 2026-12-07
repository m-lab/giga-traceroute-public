"""Push and pull cached period parquets to a shared GCS archive.

``output/cache/`` is the pipeline's analysis input. On a laptop it persists
between runs; on a CI runner it starts empty, and
``CaseStudyConfig.load_period_data`` (config.py:341) refetches from BigQuery on a
cache miss. Without a shared archive an unattended run therefore refetches every
historical period every month, growing linearly with corpus age.

The bucket is injected rather than constructed, so every rule here is testable
without credentials.

This archive holds client-level data (school IPs, the same address again as the
traceroute's last hop, per-hop geo). It is **not** private: as of 2026-09-04 it
shares the public plot bucket under the ``cache/`` prefix, by explicit decision.
That is coherent because the very same parquets are already published for
download at the bucket's ``parquet/`` prefix, and have been since 2026-08-26 —
an earlier version of this docstring claimed the archive was private and must
never reach the public bucket, which was already false in practice. Withdrawing
this data means setting ``INCLUDE_DOWNLOADS: ''`` in ``pages.yml`` and moving
this prefix, not relying on a guarantee here.
"""
from __future__ import annotations

from pathlib import Path

ARCHIVE_PREFIX = "cache"


def cache_blob_name(cc: str, filename: str) -> str:
    """Object name for one cached parquet: ``cache/<cc>/<filename>``.

    The country code is lowercased for a stable prefix; the filename is left
    verbatim because it already encodes the country in its own convention
    (``giga_FJ_july2026.parquet``, ``hermes_broad_MN_2025-10.parquet``).
    """
    return f"{ARCHIVE_PREFIX}/{cc.lower()}/{filename}"


def pull_cache(bucket, cc: str, dest_dir: Path) -> list[str]:
    """Download every archived parquet for ``cc`` into ``dest_dir``.

    Returns the filenames written, sorted. An absent prefix yields an empty
    list rather than an error — a country archived for the first time is normal.
    """
    dest_dir = Path(dest_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    written: list[str] = []
    for blob in bucket.list_blobs(prefix=f"{ARCHIVE_PREFIX}/{cc.lower()}/"):
        name = blob.name.rsplit("/", 1)[-1]
        if not name:            # directory placeholder object
            continue
        blob.download_to_filename(str(dest_dir / name))
        written.append(name)
    return sorted(written)


def push_cache(bucket, cc: str, src_dir: Path, filenames: list[str]) -> list[str]:
    """Upload the named parquets for ``cc``; never overwrite an existing object.

    ``filenames`` is required, not defaulted to a glob: the local cache
    directory is flat and shared by every country, so globbing would file other
    countries' parquets under this one. Callers derive the list from the
    country's config periods.

    An archived period is immutable — if the object exists it is left alone.
    Returns the filenames actually uploaded, sorted.
    """
    src_dir = Path(src_dir)
    uploaded: list[str] = []
    for name in filenames:
        blob = bucket.blob(cache_blob_name(cc, name))
        if blob.exists():
            continue
        blob.upload_from_filename(str(src_dir / name))
        uploaded.append(name)
    return sorted(uploaded)
