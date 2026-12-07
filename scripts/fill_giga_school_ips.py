"""Fill ``hermes_union.giga_school_ips`` for a month from the GIGA Meter API.

The table lists the client IPs of GIGA schools, one row per (IP, country,
month). The deployed HERMES pipeline (``04_mapping_union.sql`` in m-lab/hermes)
reads it to pull tests into ``giga_meter_measurements``: a test counts as GIGA
when its client is ``giga-meter`` **or** its ``src`` is listed here for that
month. So writing this table changes what HERMES produces for that month from
its next nightly run on.

For each country and month this takes **both** addresses seen for each Giga
Meter test, matched by NDT test UUID:

- ``api``: the ``ip_address`` GIGA's backend recorded (needs a GIGA_APPS-tier
  key or above), and
- ``mlab``: the ``src`` M-Lab recorded for the same UUID in
  ``giga_meter_measurements``.

They agree for most tests; where they differ it is mostly a neighbouring
address in the same /24. Their union is written.

Writing replaces **one month, for the countries written only**: their rows for
that month are deleted and the new ones inserted in one transaction. Other
months, other countries, and the Censys/RIPE Atlas columns of untouched rows
are left alone. New rows carry ``ip_address``, ``iso3_code``, ``month_start``,
``ip_version`` and, where M-Lab saw the address, ``asn``; the enrichment columns
stay empty until that enrichment is re-run.

Planning is the default and writes nothing to the table. It saves the rows it
would write to ``output/cache/school_ips_fill/rows_<YYYY-MM>.parquet``
(git-ignored and never uploaded by CI; it holds IP addresses, so keep it local),
so the reviewed plan can be written without fetching the API again:

    PYTHONPATH=. python -m scripts.fill_giga_school_ips --month 2026-09          # plan
    PYTHONPATH=. python -m scripts.fill_giga_school_ips --month 2026-09 --write --from-plan
    PYTHONPATH=. python -m scripts.fill_giga_school_ips --month 2026-09 --write  # refetch, then write

Uzbekistan is skipped unless named with ``--countries``: its volume makes
100-per-page paging impractical. Sri Lanka has no ISO3 code in GIGA's API and
cannot be fetched at all. Both are reported, never silently dropped.

**Daily mode.** HERMES checks this table when its nightly processes a date
(15:00 UTC, the previous two days), so a month filled after it ends comes too
late: those dates keep only tests whose client says ``giga-meter``, and that
flag misses 79% of Uzbekistan's Giga Meter tests and 14-37% in several other
countries (measured 2026-10-20). ``--append`` adds the school IPs of the last
few days, every country including Uzbekistan, without deleting anything; the
``daily-school-ips`` workflow runs it at 12:00 UTC:

    PYTHONPATH=. python -m scripts.fill_giga_school_ips --append --write          # last 3 days
    PYTHONPATH=. python -m scripts.fill_giga_school_ips --append --start 2026-10-01 --write
"""
from __future__ import annotations

import argparse
import calendar
import datetime as dt
import ipaddress
import sys
from pathlib import Path

import pandas as pd

TABLE = "mlab-collaboration.hermes_union.giga_school_ips"
MLAB_TABLE = "mlab-collaboration.hermes_union.giga_meter_measurements"
BILLING_PROJECT = "mlab-collaboration"
#: Skipped unless named explicitly: paging its API volume is impractical.
SKIP_BY_DEFAULT = ("UZB",)
#: HERMES's partition_date is its analysis date, with a 7-day lookback, so a
#: test can land in a partition up to a week after it ran.
PARTITION_LAG_DAYS = 8
PLAN_DIR = Path("output/cache/school_ips_fill")
#: --append looks back this many whole days. Tests reach GIGA's backend late
#: sometimes, and overlapping windows cost nothing: the MERGE skips known rows.
APPEND_DAYS = 3
#: UUIDs per M-Lab lookup query: ~1.8 MB of array parameter, well inside limits.
UUID_CHUNK = 50_000


def plan_path(ym: str) -> Path:
    return PLAN_DIR / f"rows_{ym}.parquet"


# ── Pure logic ─────────────────────────────────────────────────────

def month_window(ym: str) -> tuple[dt.date, dt.date]:
    """First and last day of ``YYYY-MM``."""
    year, month = (int(x) for x in ym.split("-"))
    return (dt.date(year, month, 1),
            dt.date(year, month, calendar.monthrange(year, month)[1]))


def ip_version(addr) -> int | None:
    """4 or 6, or None for anything that is not an IP address."""
    try:
        return ipaddress.ip_address(str(addr).strip()).version
    except ValueError:
        return None


def build_rows(api: pd.DataFrame, mlab: pd.DataFrame, iso3: str) -> pd.DataFrame:
    """One row per distinct IP for a country-month, from both sources.

    ``api`` has ``uuid`` and ``ip_address``; ``mlab`` has ``id``, ``src`` and
    ``src_asn`` for the same tests. ``source`` records which side saw the
    address (``api``, ``mlab`` or ``both``); it is reported, not written.
    """
    seen: dict[str, dict] = {}

    def add(addr, side, asn=None):
        if ip_version(addr) is None:
            return
        addr = str(ipaddress.ip_address(str(addr).strip()))
        row = seen.setdefault(addr, {"sides": set(), "asn": None})
        row["sides"].add(side)
        if asn is not None and not pd.isna(asn) and row["asn"] is None:
            row["asn"] = int(asn)

    for addr in (api["ip_address"] if "ip_address" in api else []):
        add(addr, "api")
    for r in (mlab.itertuples() if len(mlab) else []):
        add(r.src, "mlab", getattr(r, "src_asn", None))

    rows = [{
        "ip_address": a,
        "iso3_code": iso3,
        "ip_version": ip_version(a),
        "asn": v["asn"],
        "source": "both" if len(v["sides"]) == 2 else next(iter(v["sides"])),
    } for a, v in sorted(seen.items())]
    return pd.DataFrame(rows, columns=["ip_address", "iso3_code", "ip_version",
                                       "asn", "source"])


def append_window(today: dt.date, days: int) -> tuple[dt.date, dt.date]:
    """The ``days`` whole days ending yesterday (today is still filling up)."""
    end = today - dt.timedelta(days=1)
    return end - dt.timedelta(days=days - 1), end


def append_rows(api: pd.DataFrame, iso3: str) -> pd.DataFrame:
    """One row per distinct (IP, month of the test) from the API's own addresses.

    Each test lands in the month of its own timestamp, so a window spanning a
    month boundary feeds both months. M-Lab's side is not consulted: the only
    M-Lab table keyed by test UUID before HERMES runs is the GIGA table, which
    holds exactly the flagged tests this mode exists to look past.
    """
    cols = ["ip_address", "iso3_code", "month_start", "ip_version"]
    if api.empty or "ip_address" not in api:
        return pd.DataFrame(columns=cols)
    rows = set()
    for addr, ts in zip(api["ip_address"], api["timestamp"]):
        if ip_version(addr) is None or not isinstance(ts, str) or len(ts) < 7:
            continue
        addr = str(ipaddress.ip_address(str(addr).strip()))
        month = dt.date(int(ts[:4]), int(ts[5:7]), 1)
        rows.add((addr, iso3, month, ip_version(addr)))
    return pd.DataFrame(sorted(rows), columns=cols)


def append_script() -> str:
    """Insert rows the table does not already hold; never delete or update.

    Safe to run any number of times over overlapping windows, and it leaves the
    enrichment columns (Censys, RIPE Atlas) of existing rows untouched.
    """
    return f"""
MERGE `{TABLE}` t
USING (
  SELECT ip, @iso3_by_row[OFFSET(i)] AS iso3, @month_by_row[OFFSET(i)] AS m,
         @ver_by_row[OFFSET(i)] AS v
  FROM UNNEST(@ip_by_row) AS ip WITH OFFSET AS i
) s
ON t.ip_address = s.ip AND t.iso3_code = s.iso3 AND t.month_start = s.m
WHEN NOT MATCHED THEN
  INSERT (ip_address, iso3_code, month_start, ip_version) VALUES (s.ip, s.iso3, s.m, s.v)
"""


def append_write(rows: pd.DataFrame) -> int:
    """Run the MERGE; the number of rows actually inserted."""
    bigquery, client = _bq()
    params = [
        bigquery.ArrayQueryParameter("ip_by_row", "STRING", rows["ip_address"].tolist()),
        bigquery.ArrayQueryParameter("iso3_by_row", "STRING", rows["iso3_code"].tolist()),
        bigquery.ArrayQueryParameter("month_by_row", "DATE", rows["month_start"].tolist()),
        bigquery.ArrayQueryParameter("ver_by_row", "INT64",
                                     [int(v) for v in rows["ip_version"]]),
    ]
    job = client.query(append_script(), job_config=bigquery.QueryJobConfig(
        query_parameters=params))
    job.result()
    return int(job.num_dml_affected_rows or 0)


def fetch_or_skip(iso3: str, start: dt.date, end: dt.date,
                  refused: list[str]) -> pd.DataFrame | None:
    """A country's tests, or None (noted in ``refused``) if the key may not see it.

    GIGA lists new countries before a key is granted them, so one refusal must
    not stop the countries after it. Any other API error still raises.
    """
    from giga_traceroute import giga_api
    try:
        return giga_api.fetch_measurement_ips(iso3, start.isoformat(), end.isoformat(),
                                              verbose=False)
    except giga_api.CountryNotAuthorized as e:
        refused.append(iso3)
        print(f"  !! {iso3}: skipped, the key is not authorized for it ({e})",
              file=sys.stderr, flush=True)
        return None


def run_append(iso3s: list[str], start: dt.date, end: dt.date, write: bool) -> int:
    """Pull each country's tests in [start, end] and add any new school IPs."""
    print(f"\n=== append {start} .. {end} ===")
    frames, tests_with_ip, tests, refused = [], 0, 0, []
    for iso3 in iso3s:
        api = fetch_or_skip(iso3, start, end, refused)
        if api is None:
            continue
        rows = append_rows(api, iso3)
        tests += len(api)
        tests_with_ip += int(api["ip_address"].notna().sum()) if len(api) else 0
        if len(api):
            print(f"  {iso3}: {len(api):,} tests, {len(rows):,} (IP, month) rows",
                  flush=True)
        frames.append(rows)
    if refused and len(refused) == len(iso3s):
        # Every country refused is a key problem, not a new country.
        print("  !! the key is authorized for none of these countries",
              file=sys.stderr)
        return 4
    rows = pd.concat(frames, ignore_index=True) if frames else append_rows(pd.DataFrame(), "")
    if tests and not tests_with_ip:
        # A PUBLIC-tier key returns tests with the address stripped. Writing
        # nothing would look like success; say what is wrong instead.
        print("  !! the API returned no ip_address on any test: the key lacks the "
              "GIGA_APPS tier", file=sys.stderr)
        return 3
    print(f"  total: {tests:,} tests, {len(rows):,} (IP, month) rows")
    if not write:
        print("  plan only: nothing written (use --write)")
        return 0
    if rows.empty:
        print("  nothing to write")
        return 0
    inserted = append_write(rows)
    print(f"  inserted {inserted:,} new rows into {TABLE} "
          f"({len(rows) - inserted:,} were already there)")
    return 0


def write_script() -> str:
    """The replace-one-month transaction.

    The DELETE is scoped to ``@iso3s``, the countries being written, so a
    country this run skipped (Uzbekistan, Sri Lanka) keeps its rows. Rows go in
    as parallel arrays because array query parameters cannot hold NULL; ``asn``
    uses -1 for "unknown".
    """
    return f"""
BEGIN TRANSACTION;
DELETE FROM `{TABLE}`
WHERE month_start = @month AND iso3_code IN UNNEST(@iso3s);
INSERT INTO `{TABLE}` (ip_address, iso3_code, month_start, ip_version, asn)
SELECT ip, @iso3_by_row[OFFSET(i)], @month, @ver_by_row[OFFSET(i)],
       NULLIF(@asn_by_row[OFFSET(i)], -1)
FROM UNNEST(@ip_by_row) AS ip WITH OFFSET AS i;
COMMIT TRANSACTION;
"""


# ── I/O ────────────────────────────────────────────────────────────

def _bq():
    from google.cloud import bigquery
    return bigquery, bigquery.Client(project=BILLING_PROJECT)


def uuid_chunks(uuids: list[str], size: int = UUID_CHUNK) -> list[list[str]]:
    """Split the UUID list so no single query parameter nears BigQuery's limit."""
    return [uuids[i:i + size] for i in range(0, len(uuids), size)]


def mlab_srcs(uuids: list[str], start: dt.date, end: dt.date) -> pd.DataFrame:
    """M-Lab's ``src`` (and ASN) for each test UUID run in the month.

    One query per chunk of UUIDs. Uzbekistan's August 2026 is ~222k tests, about
    8 MB of UUIDs in one array parameter -- enough to fail the request after the
    hours of API paging that produced them.
    """
    if not uuids:
        return pd.DataFrame(columns=["id", "src", "src_asn"])
    chunks = uuid_chunks(uuids)
    frames = [_mlab_srcs_chunk(c, start, end) for c in chunks]
    return pd.concat(frames, ignore_index=True).drop_duplicates()


def _mlab_srcs_chunk(uuids: list[str], start: dt.date, end: dt.date) -> pd.DataFrame:
    bigquery, client = _bq()
    sql = f"""
SELECT DISTINCT id, src, src_asn
FROM `{MLAB_TABLE}`
WHERE partition_date BETWEEN @start AND @last_partition
  AND DATE(window_start) BETWEEN @start AND @end
  AND id IN UNNEST(@ids)"""
    params = [
        bigquery.ScalarQueryParameter("start", "DATE", start),
        bigquery.ScalarQueryParameter("end", "DATE", end),
        bigquery.ScalarQueryParameter(
            "last_partition", "DATE", end + dt.timedelta(days=PARTITION_LAG_DAYS)),
        bigquery.ArrayQueryParameter("ids", "STRING", uuids),
    ]
    dry = client.query(sql, job_config=bigquery.QueryJobConfig(
        query_parameters=params, dry_run=True))
    print(f"  M-Lab lookup: {dry.total_bytes_processed / 2**30:.2f} GiB "
          f"(billed to {BILLING_PROJECT})")
    return client.query(sql, job_config=bigquery.QueryJobConfig(
        query_parameters=params)).to_dataframe(create_bqstorage_client=False)


def existing_rows(month: dt.date) -> pd.DataFrame:
    """The table's current (ip_address, iso3_code) rows for the month."""
    bigquery, client = _bq()
    sql = f"SELECT ip_address, iso3_code FROM `{TABLE}` WHERE month_start = @m"
    return client.query(sql, job_config=bigquery.QueryJobConfig(query_parameters=[
        bigquery.ScalarQueryParameter("m", "DATE", month)])).to_dataframe(
        create_bqstorage_client=False)


def write_month(month: dt.date, rows: pd.DataFrame, iso3s: list[str]) -> None:
    bigquery, client = _bq()
    params = [
        bigquery.ScalarQueryParameter("month", "DATE", month),
        bigquery.ArrayQueryParameter("iso3s", "STRING", iso3s),
        bigquery.ArrayQueryParameter("ip_by_row", "STRING", rows["ip_address"].tolist()),
        bigquery.ArrayQueryParameter("iso3_by_row", "STRING", rows["iso3_code"].tolist()),
        bigquery.ArrayQueryParameter("ver_by_row", "INT64",
                                     [int(v) for v in rows["ip_version"]]),
        bigquery.ArrayQueryParameter("asn_by_row", "INT64",
                                     [-1 if pd.isna(a) else int(a) for a in rows["asn"]]),
    ]
    client.query(write_script(), job_config=bigquery.QueryJobConfig(
        query_parameters=params)).result()


def countries(requested: list[str] | None) -> tuple[list[str], list[str]]:
    """ISO3 codes to fetch, and the notes on what was left out and why."""
    from giga_traceroute import giga_api
    listed = giga_api.fetch_countries()
    if requested:
        return [c.upper() for c in requested], []
    codes, notes = [], []
    for c in listed:
        iso3 = (c.get("code_iso3") or "").strip().upper()
        name = c.get("name") or c.get("code") or "?"
        if not iso3:
            notes.append(f"{name}: no ISO3 code in GIGA's API, cannot be fetched")
        elif iso3 in SKIP_BY_DEFAULT:
            notes.append(f"{iso3}: skipped by default (volume); name it with --countries")
        else:
            codes.append(iso3)
    return sorted(set(codes)), notes


# ── CLI ────────────────────────────────────────────────────────────

def compute_rows(ym: str, iso3s: list[str]) -> pd.DataFrame:
    """Fetch the API and M-Lab sides for every country and build the rows."""
    start, end = month_window(ym)
    per_country, refused = [], []
    for iso3 in iso3s:
        api = fetch_or_skip(iso3, start, end, refused)
        if api is None:
            continue
        per_country.append((iso3, api))
        print(f"  {iso3}: {len(api):,} API tests", flush=True)
    uuids = sorted({u for _, api in per_country for u in api.get("uuid", [])})
    mlab = mlab_srcs(uuids, start, end)
    frames = [build_rows(api, mlab[mlab["id"].isin(set(api.get("uuid", [])))], iso3)
              for iso3, api in per_country]
    return (pd.concat(frames, ignore_index=True) if frames
            else build_rows(pd.DataFrame(), pd.DataFrame(), ""))


def run_month(ym: str, iso3s: list[str], write: bool, from_plan: bool) -> int:
    start, _ = month_window(ym)
    print(f"\n=== {ym} ===")
    path = plan_path(ym)
    if from_plan:
        if not path.exists():
            print(f"  no saved plan at {path}; run without --from-plan first",
                  file=sys.stderr)
            return 2
        rows = pd.read_parquet(path)
        print(f"  using the saved plan {path} ({len(rows):,} rows)")
    else:
        rows = compute_rows(ym, iso3s)
        path.parent.mkdir(parents=True, exist_ok=True)
        rows.to_parquet(path, index=False)

    old = existing_rows(start)
    written = sorted(rows["iso3_code"].unique()) if len(rows) else []
    print(f"\n  {'iso3':5s} {'IPs':>7s} {'both':>6s} {'api':>6s} {'mlab':>6s} "
          f"{'existing':>9s} {'dropped':>8s}")
    for iso3 in written:
        r = rows[rows["iso3_code"] == iso3]
        o = set(old.loc[old["iso3_code"] == iso3, "ip_address"])
        sc = r["source"].value_counts()
        print(f"  {iso3:5s} {len(r):7,d} {sc.get('both', 0):6,d} {sc.get('api', 0):6,d} "
              f"{sc.get('mlab', 0):6,d} {len(o):9,d} {len(o - set(r['ip_address'])):8,d}")
    kept = sorted(set(old["iso3_code"]) - set(written))
    if kept:
        print(f"  untouched (in the table, not written this run): {', '.join(kept)}")
    print(f"  total: {len(rows):,} IPs for {len(written)} countries; "
          f"{int(old['iso3_code'].isin(written).sum()):,} existing rows would be replaced")

    if not write:
        print("  plan only: nothing written (use --write)")
        return 0
    if rows.empty:
        print("  nothing to write")
        return 0
    write_month(start, rows, written)
    print(f"  wrote {len(rows):,} rows to {TABLE} for {ym}")
    return 0


def main(argv=None) -> int:
    from giga_traceroute import giga_api
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--month", action="append", metavar="YYYY-MM",
                    help="month to fill; repeat for several")
    ap.add_argument("--append", action="store_true",
                    help="add new IPs from recent days instead of replacing a month "
                         "(the daily workflow); includes Uzbekistan")
    ap.add_argument("--days", type=int, default=APPEND_DAYS,
                    help=f"with --append: whole days ending yesterday "
                         f"(default {APPEND_DAYS})")
    ap.add_argument("--start", type=dt.date.fromisoformat, metavar="YYYY-MM-DD",
                    help="with --append: explicit first day, instead of --days")
    ap.add_argument("--end", type=dt.date.fromisoformat, metavar="YYYY-MM-DD",
                    help="with --append and --start: last day (default yesterday)")
    ap.add_argument("--countries", nargs="*", metavar="ISO3",
                    help="ISO3 codes; default is every Giga Meter country except UZB")
    ap.add_argument("--write", action="store_true",
                    help="replace the month's rows for these countries; default is plan only")
    ap.add_argument("--from-plan", action="store_true",
                    help="use the rows saved by the last plan run instead of refetching")
    args = ap.parse_args(argv)
    if bool(args.month) == args.append:
        ap.error("give either --month (replace months) or --append (add recent days)")

    if not args.from_plan and not giga_api.available():
        print("GIGA_METER_API_KEY is not set.", file=sys.stderr)
        return 1

    if args.append:
        iso3s, notes = countries(args.countries)
        if not args.countries:
            # A few days of Uzbekistan pages in minutes; the month-at-once volume
            # that makes --month skip it does not apply.
            iso3s = sorted(set(iso3s) | {"UZB"})
            notes = [n for n in notes if not n.startswith("UZB")]
        for n in notes:
            print(f"note: {n}")
        if args.start:
            start, end = args.start, args.end or append_window(dt.date.today(), 1)[1]
        else:
            start, end = append_window(dt.date.today(), args.days)
        return run_append(iso3s, start, end, args.write)

    iso3s, notes = ([], []) if args.from_plan else countries(args.countries)
    for n in notes:
        print(f"note: {n}")
    for ym in args.month:
        rc = run_month(ym, iso3s, args.write, args.from_plan)
        if rc:
            return rc
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
