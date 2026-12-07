"""Tests for the manifest-to-bucket consistency gate."""

import contextlib
import io
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts.verify_manifest import diff_manifest, main, manifest_object_names

MANIFEST = {
    "fj": {"july_2026": {"ixp_crossing": ["map.json", "rate.json"]}},
    "mn": {"july_2026": {"temporal_patterns": ["hourly.json"]}},
}
SNAP = "202609-abc1234"


class ObjectNameTests(unittest.TestCase):
    def test_composes_snapshot_prefixed_names(self):
        self.assertEqual(
            manifest_object_names(MANIFEST, SNAP),
            {
                f"{SNAP}/plot/fj/july_2026/ixp_crossing/map.json",
                f"{SNAP}/plot/fj/july_2026/ixp_crossing/rate.json",
                f"{SNAP}/plot/mn/july_2026/temporal_patterns/hourly.json",
            },
        )

    def test_empty_manifest_yields_no_names(self):
        self.assertEqual(manifest_object_names({}, SNAP), set())


class DiffTests(unittest.TestCase):
    def test_clean_when_sets_match(self):
        names = manifest_object_names(MANIFEST, SNAP)
        self.assertEqual(diff_manifest(names, set(names)), (set(), set()))

    def test_reports_objects_referenced_but_absent(self):
        names = manifest_object_names(MANIFEST, SNAP)
        gone = f"{SNAP}/plot/mn/july_2026/temporal_patterns/hourly.json"
        missing, orphaned = diff_manifest(names, set(names) - {gone})
        self.assertEqual(missing, {gone})
        self.assertEqual(orphaned, set())

    def test_reports_objects_present_but_unreferenced(self):
        names = manifest_object_names(MANIFEST, SNAP)
        extra = f"{SNAP}/plot/zz/july_2026/x/y.json"
        missing, orphaned = diff_manifest(names, set(names) | {extra})
        self.assertEqual(missing, set())
        self.assertEqual(orphaned, {extra})

    def test_detects_both_directions_at_once(self):
        names = manifest_object_names(MANIFEST, SNAP)
        gone = f"{SNAP}/plot/fj/july_2026/ixp_crossing/map.json"
        extra = f"{SNAP}/plot/zz/a/b/c.json"
        missing, orphaned = diff_manifest(names, (set(names) - {gone}) | {extra})
        self.assertEqual(missing, {gone})
        self.assertEqual(orphaned, {extra})


class MainCLITests(unittest.TestCase):
    """CLI contract: exit 1 iff something is missing; orphans only warn.

    The network seam (``storage.Client``) and the bucket listing
    (``scripts.verify_manifest.list_bucket``) are patched so no credentials or
    network access are needed — only the pure set logic downstream of them is
    under test here.
    """

    def _write_manifest(self, tmp: str) -> Path:
        path = Path(tmp) / "manifest.json"
        path.write_text(json.dumps(MANIFEST), encoding="utf-8")
        return path

    def _run_main(self, manifest_path: Path, bucket_names: set):
        argv = [
            "verify_manifest.py", str(manifest_path),
            "--snapshot", SNAP, "--bucket", "giga_traceroutes",
        ]
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch("sys.argv", argv), \
             patch("google.cloud.storage.Client") as mock_client, \
             patch("scripts.verify_manifest.list_bucket",
                   return_value=bucket_names) as mock_list_bucket, \
             contextlib.redirect_stdout(stdout), \
             contextlib.redirect_stderr(stderr):
            code = main()
        return code, stdout.getvalue(), stderr.getvalue(), mock_client, mock_list_bucket

    def test_returns_zero_when_bucket_matches_manifest(self):
        with TemporaryDirectory() as tmp:
            manifest_path = self._write_manifest(tmp)
            names = manifest_object_names(MANIFEST, SNAP)
            code, stdout, stderr, mock_client, mock_list_bucket = self._run_main(
                manifest_path, set(names))

        self.assertEqual(code, 0)
        self.assertIn("manifest and bucket agree", stdout)
        self.assertEqual(stderr, "")
        # The network seam was exercised (constructed) but never actually hit.
        mock_client.assert_called_once_with()
        mock_list_bucket.assert_called_once()

    def test_returns_one_when_an_object_is_missing(self):
        with TemporaryDirectory() as tmp:
            manifest_path = self._write_manifest(tmp)
            names = manifest_object_names(MANIFEST, SNAP)
            gone = f"{SNAP}/plot/mn/july_2026/temporal_patterns/hourly.json"
            code, stdout, stderr, _, _ = self._run_main(
                manifest_path, set(names) - {gone})

        self.assertEqual(code, 1)
        self.assertIn(gone, stderr)
        self.assertNotIn("manifest and bucket agree", stdout)

    def test_returns_zero_when_only_orphans_are_present(self):
        # Unreferenced objects must never fail the build.
        with TemporaryDirectory() as tmp:
            manifest_path = self._write_manifest(tmp)
            names = manifest_object_names(MANIFEST, SNAP)
            extra = f"{SNAP}/plot/zz/july_2026/x/y.json"
            code, stdout, stderr, _, _ = self._run_main(
                manifest_path, set(names) | {extra})

        self.assertEqual(code, 0)
        self.assertIn("warning", stdout.lower())
        self.assertIn(extra, stdout)
        self.assertEqual(stderr, "")

    def test_missing_objects_go_to_stderr_not_stdout(self):
        with TemporaryDirectory() as tmp:
            manifest_path = self._write_manifest(tmp)
            names = manifest_object_names(MANIFEST, SNAP)
            gone = f"{SNAP}/plot/fj/july_2026/ixp_crossing/map.json"
            code, stdout, stderr, _, _ = self._run_main(
                manifest_path, set(names) - {gone})

        self.assertEqual(code, 1)
        self.assertIn(gone, stderr)
        self.assertNotIn(gone, stdout)
