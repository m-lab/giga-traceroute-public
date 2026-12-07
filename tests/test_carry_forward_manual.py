"""Tests for carrying manually refreshed countries into an automated refresh."""

import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.carry_forward_manual import fragments

REPO_ROOT = Path(__file__).resolve().parent.parent

PREVIOUS = {
    "fj": {"august_2026": {"ixp_crossing": ["a.json"]}},
    "uz": {"august_2026": {"ixp_crossing": ["u.json"]}},
}


class FragmentsTests(unittest.TestCase):
    def test_one_fragment_per_manual_country_copied_verbatim(self):
        self.assertEqual(fragments(PREVIOUS, ["uz"]), {"uz": {"uz": PREVIOUS["uz"]}})

    def test_no_manual_countries_means_no_fragments(self):
        self.assertEqual(fragments(PREVIOUS, []), {})

    def test_manual_country_missing_from_previous_manifest_raises(self):
        with self.assertRaises(KeyError):
            fragments(PREVIOUS, ["uz", "kz"])


class CliTests(unittest.TestCase):
    def test_writes_fragments_and_prints_codes(self):
        # Runs against the real corpus, where Uzbekistan is the manual country.
        with TemporaryDirectory() as tmp:
            prev = Path(tmp) / "prev.json"
            prev.write_text(json.dumps(PREVIOUS))
            out = Path(tmp) / "fragments"
            proc = subprocess.run(
                [sys.executable, "-m", "scripts.carry_forward_manual", str(prev),
                 "--out-dir", str(out), "--root", str(REPO_ROOT)],
                cwd=REPO_ROOT, capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual(proc.stdout.split(), ["uz"])
            self.assertEqual(json.loads((out / "manifest-uz.json").read_text()),
                             {"uz": PREVIOUS["uz"]})

    def test_fails_when_the_manual_country_has_nothing_to_carry(self):
        with TemporaryDirectory() as tmp:
            prev = Path(tmp) / "prev.json"
            prev.write_text(json.dumps({"fj": PREVIOUS["fj"]}))
            proc = subprocess.run(
                [sys.executable, "-m", "scripts.carry_forward_manual", str(prev),
                 "--out-dir", str(Path(tmp) / "f"), "--root", str(REPO_ROOT)],
                cwd=REPO_ROOT, capture_output=True, text=True)
            self.assertEqual(proc.returncode, 1)
            self.assertIn("uz", proc.stderr)
