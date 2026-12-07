"""Daily archiver: pull new giga_traceroutes rows from BigQuery to Parquet.

Extracts the latest `giga_meter_measurements` rows (all countries) from
M-Lab BigQuery and writes one Parquet file per `partition_date`. Incremental
runs are driven by a watermark JSON file. Covers steps 1-2 of GIGA's
archival pipeline (extract -> Parquet); ADLS upload and Delta Lake ingestion
are handled separately.

This module is intentionally self-contained (no `giga_traceroute` imports) so
it can be shared and run in isolation.

Usage:
    python scripts/archive_giga_traceroutes.py --since 2026-07-01
    python scripts/archive_giga_traceroutes.py --dry-run
"""

import argparse
import json
import logging
import os
from datetime import date, datetime, timezone
from pathlib import Path

import pandas as pd

logger = logging.getLogger("archive_giga_traceroutes")

SOURCE_TABLE = "mlab-collaboration.hermes_union.giga_meter_measurements"
DEFAULT_PROJECT = "mlab-collaboration"
DEFAULT_OUTPUT_DIR = Path("out")
DEFAULT_STATE_FILE = Path("state") / "giga_traceroutes_watermark.json"


def read_watermark(state_file: Path) -> date | None:
    """Return the last archived partition_date, or None if no state exists."""
    if not state_file.exists():
        return None
    payload = json.loads(state_file.read_text(encoding="utf-8"))
    return date.fromisoformat(payload["last_partition_date"])


def write_watermark(state_file: Path, last_partition_date: date) -> None:
    """Atomically persist the watermark (temp file in same dir, then replace)."""
    state_file.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "last_partition_date": last_partition_date.isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    tmp_file = state_file.with_suffix(state_file.suffix + ".tmp")
    tmp_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    os.replace(tmp_file, state_file)


# Column projection kept in sync with
# giga_traceroute/core.py::_QUERY_TEMPLATE (minus the src_country filter).
_SELECT_COLUMNS = """\
  id,
  partition_date,
  window_start,
  src AS client_ip,
  src_country,
  src_state,
  src_lat,
  src_lon,
  src_city,
  src_asn,
  src_asn_name,
  dst_country,
  dst_lat,
  dst_lon,
  dst_city,
  dst_site,
  dst_asn,
  ndt_rtt,
  ndt_throughput,
  ndt_loss_rate,
  forward_updated_node_details,
  reverse_updated_node_details,
  forward_distance,
  reverse_distance,
  is_reaching_dst_asn"""


def resolve_lower_bound(watermark: date | None, since: date | None) -> date:
    """Pick the exclusive lower bound: watermark if set, else the bootstrap.

    Raises ValueError on the first run when neither is available.
    """
    if watermark is not None:
        return watermark
    if since is not None:
        return since
    raise ValueError(
        "No watermark file found and no --since bootstrap date given; "
        "pass --since YYYY-MM-DD on the first run."
    )


def build_query() -> str:
    """Return the parameterized SQL for the incremental giga_traceroutes pull."""
    return (
        f"SELECT\n{_SELECT_COLUMNS}\n"
        f"FROM `{SOURCE_TABLE}`\n"
        "WHERE partition_date > @lower_exclusive\n"
        "  AND partition_date < CURRENT_DATE()\n"
    )


def write_daily_parquet(df: pd.DataFrame, output_dir: Path) -> list[date]:
    """Write one Parquet file per partition_date; return written dates sorted.

    File name: ``giga_traceroutes_<YYYY-MM-DD>.parquet``. Writing a day
    overwrites just that day's file, so a single day can be re-run idempotently.
    """
    if df.empty:
        return []

    output_dir.mkdir(parents=True, exist_ok=True)
    day_series = pd.to_datetime(df["partition_date"]).dt.date

    written: list[date] = []
    for day in sorted(day_series.unique()):
        day_df = df.loc[day_series == day]
        out_path = output_dir / f"giga_traceroutes_{day.isoformat()}.parquet"
        day_df.to_parquet(out_path, index=False)
        logger.info("Wrote %d rows to %s", len(day_df), out_path)
        written.append(day)

    return written


def fetch_measurements(client, lower_exclusive: date) -> pd.DataFrame:
    """Query BigQuery for rows with partition_date in (lower_exclusive, today)."""
    from google.cloud import bigquery

    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ScalarQueryParameter(
                "lower_exclusive", "DATE", lower_exclusive
            ),
        ]
    )
    query_job = client.query(build_query(), job_config=job_config)
    return query_job.result().to_dataframe(create_bqstorage_client=False)


def run_archive(
    client,
    *,
    state_file: Path,
    output_dir: Path,
    since: date | None,
    dry_run: bool,
) -> list[date]:
    """Pull new rows and (unless dry_run) write Parquet + advance watermark."""
    watermark = read_watermark(state_file)
    lower_exclusive = resolve_lower_bound(watermark, since)
    logger.info(
        "Pulling partition_date > %s (exclusive) up to yesterday",
        lower_exclusive.isoformat(),
    )

    df = fetch_measurements(client, lower_exclusive)
    if df.empty:
        logger.info("No new rows to archive; watermark unchanged.")
        return []

    if dry_run:
        logger.info("[dry-run] SQL:\n%s", build_query())
        day_counts = (
            pd.to_datetime(df["partition_date"]).dt.date.value_counts().sort_index()
        )
        for day, count in day_counts.items():
            logger.info("[dry-run] %s: %d rows", day.isoformat(), count)
        logger.info("[dry-run] %d total rows; not writing or advancing.", len(df))
        return []

    written = write_daily_parquet(df, output_dir)
    write_watermark(state_file, max(written))
    logger.info("Advanced watermark to %s", max(written).isoformat())
    return written


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments for the archiver."""
    parser = argparse.ArgumentParser(
        description="Daily archive of giga_traceroutes from BigQuery to Parquet.",
    )
    parser.add_argument(
        "--project", default=DEFAULT_PROJECT,
        help="GCP project for the BigQuery client (default: %(default)s)",
    )
    parser.add_argument(
        "--since", type=date.fromisoformat, default=None,
        help="Bootstrap start date (exclusive) used only on the first run, "
             "e.g. 2026-07-01",
    )
    parser.add_argument(
        "--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR,
        help="Directory for Parquet output (default: %(default)s)",
    )
    parser.add_argument(
        "--state-file", type=Path, default=DEFAULT_STATE_FILE,
        help="Watermark JSON path (default: %(default)s)",
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Print the resolved date range, SQL, and per-day row counts without writing.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    """CLI entry point."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    args = parse_args(argv)

    from google.cloud import bigquery

    client = bigquery.Client(project=args.project)
    try:
        run_archive(
            client,
            state_file=args.state_file,
            output_dir=args.output_dir,
            since=args.since,
            dry_run=args.dry_run,
        )
    except ValueError as exc:
        logger.error("%s", exc)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
