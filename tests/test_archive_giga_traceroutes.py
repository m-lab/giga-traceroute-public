"""Tests for the daily giga_traceroutes BigQuery -> Parquet archiver."""

import json
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock

import pandas as pd

from scripts.archive_giga_traceroutes import (
    build_query,
    fetch_measurements,
    parse_args,
    read_watermark,
    resolve_lower_bound,
    run_archive,
    write_daily_parquet,
    write_watermark,
)

try:
    from google.cloud import bigquery as _bq
    _BQ_AVAILABLE = True
except ImportError:
    _BQ_AVAILABLE = False


class WatermarkTests(unittest.TestCase):
    """Watermark JSON read/write round-trip and edge cases."""

    def test_read_missing_file_returns_none(self) -> None:
        with TemporaryDirectory() as tmp:
            state_file = Path(tmp) / "missing.json"
            self.assertIsNone(read_watermark(state_file))

    def test_write_then_read_round_trip(self) -> None:
        with TemporaryDirectory() as tmp:
            state_file = Path(tmp) / "nested" / "watermark.json"
            write_watermark(state_file, date(2026, 7, 21))
            self.assertEqual(read_watermark(state_file), date(2026, 7, 21))

    def test_write_payload_shape(self) -> None:
        with TemporaryDirectory() as tmp:
            state_file = Path(tmp) / "watermark.json"
            write_watermark(state_file, date(2026, 7, 21))
            payload = json.loads(state_file.read_text())
            self.assertEqual(payload["last_partition_date"], "2026-07-21")
            self.assertIn("updated_at", payload)


class LowerBoundTests(unittest.TestCase):
    def test_watermark_wins_when_present(self) -> None:
        self.assertEqual(
            resolve_lower_bound(date(2026, 7, 20), date(2026, 1, 1)),
            date(2026, 7, 20),
        )

    def test_falls_back_to_since_when_no_watermark(self) -> None:
        self.assertEqual(
            resolve_lower_bound(None, date(2026, 1, 1)),
            date(2026, 1, 1),
        )

    def test_raises_when_both_missing(self) -> None:
        with self.assertRaises(ValueError):
            resolve_lower_bound(None, None)


class QueryTests(unittest.TestCase):
    def test_query_targets_source_table(self) -> None:
        sql = build_query()
        self.assertIn(
            "mlab-collaboration.hermes_union.giga_meter_measurements", sql
        )

    def test_query_uses_param_and_current_date_bounds(self) -> None:
        sql = build_query()
        self.assertIn("@lower_exclusive", sql)
        self.assertIn("CURRENT_DATE()", sql)
        self.assertNotIn("src_country =", sql)  # global feed, no country filter


class WriteParquetTests(unittest.TestCase):
    def _frame(self) -> pd.DataFrame:
        return pd.DataFrame(
            {
                "id": ["a", "b", "c"],
                "partition_date": [
                    date(2026, 7, 20),
                    date(2026, 7, 20),
                    date(2026, 7, 21),
                ],
                "src_country": ["MN", "MD", "UZ"],
            }
        )

    def test_writes_one_file_per_partition_date(self) -> None:
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            written = write_daily_parquet(self._frame(), out)
            self.assertEqual(written, [date(2026, 7, 20), date(2026, 7, 21)])
            self.assertTrue((out / "giga_traceroutes_2026-07-20.parquet").exists())
            self.assertTrue((out / "giga_traceroutes_2026-07-21.parquet").exists())

    def test_file_contents_are_split_correctly(self) -> None:
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            write_daily_parquet(self._frame(), out)
            day20 = pd.read_parquet(out / "giga_traceroutes_2026-07-20.parquet")
            self.assertEqual(len(day20), 2)
            self.assertEqual(set(day20["id"]), {"a", "b"})

    def test_empty_frame_writes_nothing(self) -> None:
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            written = write_daily_parquet(
                pd.DataFrame({"id": [], "partition_date": []}), out
            )
            self.assertEqual(written, [])
            self.assertEqual(list(out.iterdir()), [])


def _client_returning(df: pd.DataFrame) -> MagicMock:
    client = MagicMock()
    client.query.return_value.result.return_value.to_dataframe.return_value = df
    return client


class RunArchiveTests(unittest.TestCase):
    def _frame(self) -> pd.DataFrame:
        return pd.DataFrame(
            {
                "id": ["a", "b"],
                "partition_date": [date(2026, 7, 20), date(2026, 7, 21)],
            }
        )

    def test_happy_path_writes_files_and_advances_watermark(self) -> None:
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            state = Path(tmp) / "wm.json"
            client = _client_returning(self._frame())
            written = run_archive(
                client, state_file=state, output_dir=out,
                since=date(2026, 7, 1), dry_run=False,
            )
            self.assertEqual(written, [date(2026, 7, 20), date(2026, 7, 21)])
            self.assertEqual(read_watermark(state), date(2026, 7, 21))
            self.assertTrue((out / "giga_traceroutes_2026-07-21.parquet").exists())

    def test_nothing_new_leaves_watermark_unchanged(self) -> None:
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            state = Path(tmp) / "wm.json"
            write_watermark(state, date(2026, 7, 19))
            client = _client_returning(
                pd.DataFrame({"id": [], "partition_date": []})
            )
            written = run_archive(
                client, state_file=state, output_dir=out,
                since=None, dry_run=False,
            )
            self.assertEqual(written, [])
            self.assertEqual(read_watermark(state), date(2026, 7, 19))

    def test_dry_run_writes_nothing_and_keeps_watermark(self) -> None:
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            state = Path(tmp) / "wm.json"
            client = _client_returning(self._frame())
            written = run_archive(
                client, state_file=state, output_dir=out,
                since=date(2026, 7, 1), dry_run=True,
            )
            self.assertEqual(written, [])
            self.assertFalse(state.exists())
            self.assertFalse(out.exists())


    def test_first_run_no_since_raises_value_error(self) -> None:
        """run_archive with no watermark and no since must raise ValueError."""
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            state = Path(tmp) / "missing_wm.json"  # does not exist
            client = MagicMock()
            with self.assertRaises(ValueError):
                run_archive(
                    client,
                    state_file=state,
                    output_dir=out,
                    since=None,
                    dry_run=False,
                )


class FetchMeasurementsTests(unittest.TestCase):
    """Query parameter contract for fetch_measurements."""

    def test_query_parameter_contract(self) -> None:
        if not _BQ_AVAILABLE:
            self.skipTest("google-cloud-bigquery not installed in this env")

        mock_client = MagicMock()
        mock_client.query.return_value.result.return_value.to_dataframe.return_value = (
            pd.DataFrame()
        )

        lower = date(2026, 7, 1)
        fetch_measurements(mock_client, lower)

        mock_client.query.assert_called_once()
        _, kwargs = mock_client.query.call_args
        self.assertIn("job_config", kwargs)
        params = kwargs["job_config"].query_parameters
        self.assertEqual(len(params), 1)
        param = params[0]
        self.assertEqual(param.name, "lower_exclusive")
        self.assertEqual(param.type_, "DATE")
        self.assertEqual(param.value, lower)


class ParseArgsTests(unittest.TestCase):
    def test_defaults(self) -> None:
        args = parse_args([])
        self.assertEqual(args.project, "mlab-collaboration")
        self.assertFalse(args.dry_run)
        self.assertIsNone(args.since)

    def test_since_parsed_as_date(self) -> None:
        args = parse_args(["--since", "2026-07-01"])
        self.assertEqual(args.since, date(2026, 7, 1))
