"""Tests for merging per-country manifest fragments."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts.merge_plot_manifests import main, merge, merge_files

FJ = {"fj": {"july_2026": {"ixp_crossing": ["map.json"]}}}
MN = {"mn": {"july_2026": {"temporal_patterns": ["hourly.json"]}}}


class MergeTests(unittest.TestCase):
    def test_unions_fragments(self):
        self.assertEqual(merge([FJ, MN]), {**FJ, **MN})

    def test_sorts_countries(self):
        self.assertEqual(list(merge([MN, FJ])), ["fj", "mn"])

    def test_skips_empty_fragments(self):
        self.assertEqual(merge([FJ, {}, MN]), {**FJ, **MN})

    def test_rejects_a_duplicate_country(self):
        # two jobs writing the same country means the matrix ran it twice --
        # a bug worth failing the build over, not silently last-write-wins
        with self.assertRaises(ValueError) as ctx:
            merge([FJ, FJ])
        self.assertIn("fj", str(ctx.exception))

    def test_empty_input_yields_empty_manifest(self):
        self.assertEqual(merge([]), {})


class MergeFilesTests(unittest.TestCase):
    def test_reads_and_merges_from_disk(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "manifest-fj.json").write_text(json.dumps(FJ))
            (root / "manifest-mn.json").write_text(json.dumps(MN))
            merged = merge_files(sorted(root.glob("manifest-*.json")))
        self.assertEqual(list(merged), ["fj", "mn"])


class MainCLITests(unittest.TestCase):
    def test_malformed_fragment_writes_nothing(self):
        # a fragment with the wrong shape (periods should be a dict, not a
        # list) must blow up the n_files count before anything is written --
        # the gate should fail having touched nothing, not half-write then die
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            fragment = root / "manifest-fj.json"
            fragment.write_text(json.dumps({"fj": []}))
            output = root / "manifest.json"
            argv = ["merge_plot_manifests.py", str(fragment), "-o", str(output)]
            with patch("sys.argv", argv):
                with self.assertRaises(AttributeError):
                    main()
            self.assertFalse(output.exists())
