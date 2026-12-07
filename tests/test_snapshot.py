"""Tests for snapshot identifiers and the snapshot-aware plot base."""

import unittest

from giga_traceroute.snapshot import plot_base_for, snapshot_id


class SnapshotIdTests(unittest.TestCase):
    def test_builds_period_and_short_sha(self):
        self.assertEqual(
            snapshot_id("202609", "abc1234def5678"), "202609-abc1234")

    def test_truncates_and_lowercases_the_sha(self):
        self.assertEqual(snapshot_id("202609", "ABC1234"), "202609-abc1234")

    def test_rejects_a_non_yyyymm_period(self):
        for bad in ("2026-09", "20269", "septem"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                snapshot_id(bad, "abc1234")

    def test_rejects_a_non_hex_sha(self):
        with self.assertRaises(ValueError):
            snapshot_id("202609", "zzzzzzz")

    def test_rejects_a_too_short_sha(self):
        with self.assertRaises(ValueError):
            snapshot_id("202609", "abc")


class PlotBaseForTests(unittest.TestCase):
    def test_appends_the_snapshot_segment(self):
        self.assertEqual(
            plot_base_for(
                "https://storage.googleapis.com/giga_traceroutes", "202609-abc1234"),
            "https://storage.googleapis.com/giga_traceroutes/202609-abc1234",
        )

    def test_tolerates_a_trailing_slash_on_the_bucket_url(self):
        self.assertEqual(
            plot_base_for(
                "https://storage.googleapis.com/giga_traceroutes/", "202609-abc1234"),
            "https://storage.googleapis.com/giga_traceroutes/202609-abc1234",
        )

    def test_rejects_a_malformed_snapshot(self):
        with self.assertRaises(ValueError):
            plot_base_for("https://example.test", "not-a-snapshot")

    def test_composed_url_matches_the_viewer_layout(self):
        # webapp/catalog.py:775 builds f"{plot_base()}/plot/{cc}/{period}/…",
        # so the snapshot segment must land BEFORE /plot/.
        base = plot_base_for("https://x.test/bucket", "202609-abc1234")
        self.assertEqual(
            f"{base}/plot/fj/july_2026/ixp_crossing/map.json",
            "https://x.test/bucket/202609-abc1234/plot/fj/july_2026/"
            "ixp_crossing/map.json",
        )
