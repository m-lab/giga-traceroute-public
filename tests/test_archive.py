"""Tests for the private GCS cache archive."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock

from giga_traceroute.archive import cache_blob_name, pull_cache, push_cache


def _blob(name: str, exists: bool = True) -> MagicMock:
    b = MagicMock()
    b.name = name
    b.exists.return_value = exists
    return b


class CacheBlobNameTests(unittest.TestCase):
    def test_lowercases_country_code(self):
        self.assertEqual(
            cache_blob_name("FJ", "giga_FJ_july2026.parquet"),
            "cache/fj/giga_FJ_july2026.parquet",
        )

    def test_does_not_touch_the_filename(self):
        # the filename encodes the country in uppercase; leave it alone
        self.assertTrue(
            cache_blob_name("mn", "hermes_broad_MN_2025-10.parquet")
            .endswith("hermes_broad_MN_2025-10.parquet")
        )


class PullCacheTests(unittest.TestCase):
    def test_downloads_each_blob_and_returns_sorted_names(self):
        bucket = MagicMock()
        bucket.list_blobs.return_value = [
            _blob("cache/fj/giga_FJ_july2026.parquet"),
            _blob("cache/fj/giga_FJ_2025-11.parquet"),
        ]
        with TemporaryDirectory() as tmp:
            dest = Path(tmp) / "cache"
            written = pull_cache(bucket, "FJ", dest)

        bucket.list_blobs.assert_called_once_with(prefix="cache/fj/")
        self.assertEqual(
            written, ["giga_FJ_2025-11.parquet", "giga_FJ_july2026.parquet"])

    def test_creates_destination_directory(self):
        bucket = MagicMock()
        bucket.list_blobs.return_value = []
        with TemporaryDirectory() as tmp:
            dest = Path(tmp) / "does" / "not" / "exist"
            pull_cache(bucket, "FJ", dest)
            self.assertTrue(dest.is_dir())

    def test_empty_prefix_returns_empty_list(self):
        bucket = MagicMock()
        bucket.list_blobs.return_value = []
        with TemporaryDirectory() as tmp:
            self.assertEqual(pull_cache(bucket, "ZZ", Path(tmp)), [])

    def test_skips_directory_placeholder_objects(self):
        # GCS "folders" surface as a zero-byte object ending in /
        bucket = MagicMock()
        bucket.list_blobs.return_value = [_blob("cache/fj/")]
        with TemporaryDirectory() as tmp:
            self.assertEqual(pull_cache(bucket, "FJ", Path(tmp)), [])


class PushCacheTests(unittest.TestCase):
    def test_uploads_only_missing_objects(self):
        present = _blob("cache/fj/old.parquet", exists=True)
        absent = _blob("cache/fj/new.parquet", exists=False)
        bucket = MagicMock()
        bucket.blob.side_effect = lambda n: (
            present if n.endswith("old.parquet") else absent)

        with TemporaryDirectory() as tmp:
            src = Path(tmp)
            (src / "old.parquet").write_bytes(b"x")
            (src / "new.parquet").write_bytes(b"y")
            uploaded = push_cache(
                bucket, "FJ", src, ["old.parquet", "new.parquet"])

        self.assertEqual(uploaded, ["new.parquet"])
        absent.upload_from_filename.assert_called_once()
        present.upload_from_filename.assert_not_called()

    def test_requires_explicit_filenames(self):
        # the local cache dir is flat and shared across all countries, so a
        # glob-by-default would upload other countries' parquets under this cc
        with self.assertRaises(TypeError):
            push_cache(MagicMock(), "FJ", Path("."))
