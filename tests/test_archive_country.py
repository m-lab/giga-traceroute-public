"""Tests for the config-to-archive bridge."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

from scripts.archive_country import period_parquet_names, run

CONFIG = """\
country_code: "FJ"
country_name: "Fiji"
data_periods:
  - label: "June 2026"
    parquet: "output/cache/giga_FJ_june2026.parquet"
    school_ips: "all"
  - label: "July 2026"
    parquet: "output/cache/giga_FJ_july2026.parquet"
    school_ips: "all"
"""


def _config(root: Path) -> Path:
    p = root / "config.yaml"
    p.write_text(CONFIG)
    return p


class PeriodParquetNamesTests(unittest.TestCase):
    def test_returns_sorted_basenames_not_paths(self):
        with TemporaryDirectory() as tmp:
            names = period_parquet_names(_config(Path(tmp)))
        self.assertEqual(
            names,
            ["giga_FJ_july2026.parquet", "giga_FJ_june2026.parquet"],
        )
        for n in names:
            self.assertNotIn("/", n)

    def test_deduplicates_repeated_parquet_paths(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "config.yaml").write_text(
                CONFIG + '  - label: "Dup"\n'
                         '    parquet: "output/cache/giga_FJ_july2026.parquet"\n'
                         '    school_ips: "all"\n')
            names = period_parquet_names(root / "config.yaml")
        self.assertEqual(names.count("giga_FJ_july2026.parquet"), 1)

    def test_empty_when_no_periods(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "config.yaml").write_text('country_code: "FJ"\n')
            self.assertEqual(period_parquet_names(root / "config.yaml"), [])


class RunTests(unittest.TestCase):
    def test_pull_delegates_to_pull_cache(self):
        bucket = MagicMock()
        with TemporaryDirectory() as tmp, \
                patch("scripts.archive_country.pull_cache") as pull:
            pull.return_value = ["giga_FJ_june2026.parquet"]
            root = Path(tmp)
            run("pull", bucket, "FJ", _config(root), root / "cache")
        pull.assert_called_once()
        self.assertEqual(pull.call_args.args[1], "FJ")

    def test_push_passes_the_config_derived_filenames(self):
        bucket = MagicMock()
        with TemporaryDirectory() as tmp, \
                patch("scripts.archive_country.push_cache") as push:
            push.return_value = []
            root = Path(tmp)
            run("push", bucket, "FJ", _config(root), root / "cache")
        # the explicit list is the whole point: a glob would sweep up other
        # countries' parquets from the flat shared cache directory
        self.assertEqual(
            push.call_args.args[3],
            ["giga_FJ_july2026.parquet", "giga_FJ_june2026.parquet"],
        )

    def test_rejects_an_unknown_action(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                run("sync", MagicMock(), "FJ", _config(root), root / "cache")


class OnlyTests(unittest.TestCase):
    def test_push_only_restricts_to_the_named_files(self):
        bucket = MagicMock()
        with TemporaryDirectory() as tmp, \
                patch("scripts.archive_country.push_cache", return_value=[]) as push:
            run("push", bucket, "fj", _config(Path(tmp)), Path(tmp),
                only=["giga_FJ_july2026.parquet"])
        self.assertEqual(push.call_args.args[3], ["giga_FJ_july2026.parquet"])

    def test_only_naming_a_file_outside_the_config_is_refused(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                run("push", MagicMock(), "fj", _config(Path(tmp)), Path(tmp),
                    only=["giga_KE_july2026.parquet"])
