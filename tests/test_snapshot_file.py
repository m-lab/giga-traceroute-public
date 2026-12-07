"""Tests for the committed snapshot pin."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.snapshot_file import read_snapshot, write_snapshot


class SnapshotFileTests(unittest.TestCase):
    def test_round_trip(self):
        with TemporaryDirectory() as tmp:
            p = write_snapshot(Path(tmp) / "snapshot.txt", "202609-abc1234")
            self.assertEqual(read_snapshot(p), "202609-abc1234")

    def test_writes_a_trailing_newline_for_clean_diffs(self):
        with TemporaryDirectory() as tmp:
            p = write_snapshot(Path(tmp) / "snapshot.txt", "202609-abc1234")
            self.assertTrue(p.read_text().endswith("\n"))

    def test_read_tolerates_surrounding_whitespace(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "snapshot.txt"
            p.write_text("  202609-abc1234\n\n")
            self.assertEqual(read_snapshot(p), "202609-abc1234")

    def test_write_rejects_a_malformed_snapshot(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                write_snapshot(Path(tmp) / "snapshot.txt", "not-a-snapshot")

    def test_read_rejects_a_malformed_snapshot(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "snapshot.txt"
            p.write_text("garbage\n")
            with self.assertRaises(ValueError):
                read_snapshot(p)

    def test_read_missing_file_raises_file_not_found(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                read_snapshot(Path(tmp) / "absent.txt")

    def test_creates_parent_directories(self):
        with TemporaryDirectory() as tmp:
            p = write_snapshot(
                Path(tmp) / "nested" / "deep" / "snapshot.txt", "202609-abc1234")
            self.assertTrue(p.is_file())
