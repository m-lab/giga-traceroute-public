"""Tests for runtime country-matrix emission."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.emit_matrix import country_dirs, matrix_json


def _case_studies(root: Path) -> None:
    for name, cc in [("fiji", "FJ"), ("mongolia", "MN"), ("albania", "AL")]:
        d = root / "case_studies" / name
        d.mkdir(parents=True)
        (d / "config.yaml").write_text(
            f'country_code: "{cc}"\ncountry_name: "{name.title()}"\n')
    tmpl = root / "case_studies" / "_template"
    tmpl.mkdir(parents=True)
    (tmpl / "config.yaml").write_text('country_code: "XX"\n')


class CountryDirsTests(unittest.TestCase):
    def test_lists_sorted_and_excludes_template(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _case_studies(root)
            self.assertEqual(country_dirs(root), ["albania", "fiji", "mongolia"])

    def test_ignores_directories_without_a_config(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _case_studies(root)
            (root / "case_studies" / "notacountry").mkdir()
            self.assertEqual(country_dirs(root), ["albania", "fiji", "mongolia"])


class MatrixJsonTests(unittest.TestCase):
    def test_pairs_each_directory_with_its_lowercase_cc(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _case_studies(root)
            entries = json.loads(matrix_json(root))
        self.assertEqual(entries, [
            {"country": "albania", "cc": "al"},
            {"country": "fiji", "cc": "fj"},
            {"country": "mongolia", "cc": "mn"},
        ])

    def test_output_is_single_line_for_github_output(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            _case_studies(root)
            self.assertNotIn("\n", matrix_json(root))

    def test_raises_when_no_countries_found(self):
        # an empty matrix would make the workflow silently succeed having done
        # nothing — the exact silent breakage this project exists to prevent
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "case_studies").mkdir()
            with self.assertRaises(ValueError):
                matrix_json(root)


class ManualRefreshTests(unittest.TestCase):
    """``refresh: manual`` keeps a country out of the matrix (Uzbekistan)."""

    def _root(self, tmp):
        root = Path(tmp)
        _case_studies(root)
        uz = root / "case_studies" / "uzbekistan"
        uz.mkdir(parents=True)
        (uz / "config.yaml").write_text(
            'country_code: "UZ"\ncountry_name: "Uzbekistan"\nrefresh: manual\n')
        return root

    def test_manual_country_is_left_out_of_the_matrix(self):
        from scripts.emit_matrix import manual_ccs
        with TemporaryDirectory() as tmp:
            root = self._root(tmp)
            ccs = [e["cc"] for e in json.loads(matrix_json(root))]
            self.assertEqual(ccs, ["al", "fj", "mn"])
            self.assertEqual(manual_ccs(root), ["uz"])

    def test_the_real_corpus_marks_only_uzbekistan_manual(self):
        from scripts.emit_matrix import manual_ccs
        root = Path(__file__).resolve().parent.parent
        self.assertEqual(manual_ccs(root), ["uz"])
        self.assertNotIn("uz", [e["cc"] for e in json.loads(matrix_json(root))])
