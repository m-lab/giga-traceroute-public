"""Tests for whole-tree and per-country manifest building."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.build_plots_manifest import build


def _tree(root: Path) -> None:
    for cc, period, analysis, name in [
        ("fj", "july_2026", "ixp_crossing", "map.json"),
        ("fj", "july_2026", "ixp_crossing", "rate.json"),
        ("fj", "june_2026", "ixp_crossing", "map.json"),
        ("mn", "july_2026", "temporal_patterns", "hourly.json"),
    ]:
        d = root / "output" / "plots" / cc / period / analysis
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_text("{}")


class WholeTreeTests(unittest.TestCase):
    def test_writes_manifest_for_every_country(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _tree(root)
            out = build(str(root))
            self.assertEqual(out.name, "manifest.json")
            manifest = json.loads(out.read_text())
            self.assertEqual(sorted(manifest), ["fj", "mn"])
            self.assertEqual(
                sorted(manifest["fj"]["july_2026"]["ixp_crossing"]),
                ["map.json", "rate.json"])


class FragmentTests(unittest.TestCase):
    def test_writes_only_the_named_country(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _tree(root)
            out = build(str(root), only_cc="fj")
            self.assertEqual(out.name, "manifest-fj.json")
            fragment = json.loads(out.read_text())
            self.assertEqual(list(fragment), ["fj"])
            # "july_2026" sorts before "june_2026": 'l' < 'n'
            self.assertEqual(sorted(fragment["fj"]), ["july_2026", "june_2026"])

    def test_does_not_write_the_whole_tree_manifest(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _tree(root)
            build(str(root), only_cc="fj")
            self.assertFalse(
                (root / "output" / "plots" / "manifest.json").exists())

    def test_absent_country_yields_an_empty_fragment(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _tree(root)
            out = build(str(root), only_cc="zz")
            self.assertEqual(json.loads(out.read_text()), {})

    def test_rejects_path_traversal(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _tree(root)
            with self.assertRaises(ValueError):
                build(str(root), only_cc="../../evil")

    def test_rejects_path_separator(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _tree(root)
            with self.assertRaises(ValueError):
                build(str(root), only_cc="fj/x")

    def test_rejects_malformed_country_code(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _tree(root)
            with self.assertRaises(ValueError):
                build(str(root), only_cc="FJ")
            with self.assertRaises(ValueError):
                build(str(root), only_cc="fji")
