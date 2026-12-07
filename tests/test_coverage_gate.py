"""Tests for the corpus coverage and staleness gate."""

import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.coverage_gate import CoverageResult, check_coverage

REPO_ROOT = Path(__file__).resolve().parent.parent

PERIOD = "july_2026"
MANIFEST = {
    "fj": {"july_2026": {"ixp_crossing": ["a.json"]},
           "june_2026": {"ixp_crossing": ["b.json"]}},
    "mn": {"july_2026": {"temporal_patterns": ["c.json"]}},
}


class CheckCoverageTests(unittest.TestCase):
    def test_clean_when_every_country_has_the_new_period(self):
        r = check_coverage(MANIFEST, ["fj", "mn"], PERIOD)
        self.assertTrue(r.ok)
        self.assertEqual(r.missing_countries, [])
        self.assertEqual(r.countries_missing_period, [])
        self.assertEqual(r.empty_countries, [])

    def test_flags_a_country_absent_from_the_manifest(self):
        r = check_coverage(MANIFEST, ["fj", "mn", "al"], PERIOD)
        self.assertFalse(r.ok)
        self.assertEqual(r.missing_countries, ["al"])

    def test_flags_a_country_present_but_without_the_new_period(self):
        manifest = {**MANIFEST, "al": {"june_2026": {"x": ["y.json"]}}}
        r = check_coverage(manifest, ["fj", "mn", "al"], PERIOD)
        self.assertFalse(r.ok)
        self.assertEqual(r.countries_missing_period, ["al"])
        self.assertEqual(r.missing_countries, [])

    def test_flags_a_country_whose_period_has_no_plot_files(self):
        manifest = {**MANIFEST, "al": {"july_2026": {}}}
        r = check_coverage(manifest, ["fj", "mn", "al"], PERIOD)
        self.assertFalse(r.ok)
        self.assertEqual(r.empty_countries, ["al"])

    def test_extra_countries_in_the_manifest_are_not_an_error(self):
        # a country in the manifest but not expected is odd, not dangerous;
        # the manifest/bucket gate is what catches genuine inconsistency
        r = check_coverage(MANIFEST, ["fj"], PERIOD)
        self.assertTrue(r.ok)

    def test_results_are_sorted_for_stable_output(self):
        r = check_coverage(MANIFEST, ["zz", "aa", "fj", "mn"], PERIOD)
        self.assertEqual(r.missing_countries, ["aa", "zz"])

    def test_returns_a_coverage_result(self):
        self.assertIsInstance(check_coverage(MANIFEST, ["fj"], PERIOD), CoverageResult)


class ManualCountryCoverageTests(unittest.TestCase):
    """A ``refresh: manual`` country lags, but must never vanish."""

    UZ = {"uz": {"june_2026": {"ixp_crossing": ["u.json"]}}}

    def test_manual_country_need_not_carry_the_new_period(self):
        r = check_coverage({**MANIFEST, **self.UZ}, ["fj", "mn"], PERIOD, ["uz"])
        self.assertTrue(r.ok)

    def test_manual_country_absent_from_the_manifest_fails(self):
        r = check_coverage(MANIFEST, ["fj", "mn"], PERIOD, ["uz"])
        self.assertFalse(r.ok)
        self.assertEqual(r.missing_countries, ["uz"])

    def test_manual_country_with_no_plot_files_fails(self):
        manifest = {**MANIFEST, "uz": {"june_2026": {}}}
        r = check_coverage(manifest, ["fj", "mn"], PERIOD, ["uz"])
        self.assertFalse(r.ok)
        self.assertEqual(r.empty_countries, ["uz"])


def _write_case_study(root: Path, name: str, cc: str) -> None:
    d = root / "case_studies" / name
    d.mkdir(parents=True)
    (d / "config.yaml").write_text(
        f'country_code: "{cc}"\ncountry_name: "{name.title()}"\n', encoding="utf-8")


class CoverageGateCliTests(unittest.TestCase):
    """Runs the gate the way monthly-refresh.yml does: as a module.

    ``python scripts/coverage_gate.py`` sets ``sys.path[0]`` to ``scripts/``,
    breaking the module's own ``from scripts.emit_matrix import
    country_dirs`` with ``ModuleNotFoundError: No module named 'scripts'``.
    ``python -m scripts.coverage_gate`` does not have that problem. This test
    invokes the CLI exactly as the workflow does and asserts on the exit
    code, not merely that the process didn't raise, so a regression to the
    bare-script invocation (or reintroduction of the import bug) fails CI.
    """

    def test_cli_exits_zero_when_coverage_is_complete(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_case_study(root, "fiji", "FJ")
            _write_case_study(root, "mongolia", "MN")

            manifest = {
                "fj": {"july_2026": {"ixp_crossing": ["a.json"]}},
                "mn": {"july_2026": {"temporal_patterns": ["c.json"]}},
            }
            manifest_path = root / "manifest.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

            result = subprocess.run(
                [sys.executable, "-m", "scripts.coverage_gate",
                 str(manifest_path), "--period", "july_2026",
                 "--root", str(root)],
                cwd=REPO_ROOT, capture_output=True, text=True,
            )

            self.assertEqual(
                result.returncode, 0,
                msg=f"stdout={result.stdout!r} stderr={result.stderr!r}")
            self.assertIn("all countries present with the new period",
                          result.stdout)

    def test_cli_exits_nonzero_when_a_country_is_missing_the_period(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_case_study(root, "fiji", "FJ")
            _write_case_study(root, "mongolia", "MN")

            manifest = {
                "fj": {"july_2026": {"ixp_crossing": ["a.json"]}},
                "mn": {"june_2026": {"ixp_crossing": ["b.json"]}},
            }
            manifest_path = root / "manifest.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

            result = subprocess.run(
                [sys.executable, "-m", "scripts.coverage_gate",
                 str(manifest_path), "--period", "july_2026",
                 "--root", str(root)],
                cwd=REPO_ROOT, capture_output=True, text=True,
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("missing the new period", result.stderr)


def test_zero_school_countries_are_listed(tmp_path):
    from scripts.coverage_gate import zero_school_countries
    for slug, cc, cell in (("saint_kitts_and_nevis", "kn", "0"), ("kenya", "ke", "66,971")):
        d = tmp_path / "output" / "results" / slug
        d.mkdir(parents=True)
        (d / f"{cc}_analysis_results.md").write_text(
            "## Dataset Overview\n\n| Metric | September 2026 | October 2026 |\n"
            f"|---|---|---|\n| School measurements | 5 | {cell} |\n")
    assert zero_school_countries(tmp_path, "October 2026") == ["kn"]
