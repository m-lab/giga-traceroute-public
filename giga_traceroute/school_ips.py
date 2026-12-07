"""School IPs from ``hermes_union.giga_school_ips``, month by month.

The table holds one row per (IP, country, month). A period is filtered with the
IPs listed in **any month up to and including the period's last month** -- never
a later month's list, and never a list frozen at some past date.

Why not just the period's own month: a month's list holds only the IPs whose
tests GIGA's backend recorded that month, so a school that tested but went
unrecorded drops out. Measured 2026-10-20 on Kenya, August 2026: of 499 IPs a
pooled list matched, 53 were on August's own list. Filtering strictly by month
kept 89k of 304k August school measurements corpus-wide; to-date keeps 372k.

Why not the old per-country CSVs: they were frozen on 2026-07-14, so 62-65% of
the IPs listed for July-September 2026 were not in them.

The cost is that an IP listed long ago may since have been reassigned. That
matters little for Giga Meter data (every test is from the Giga Meter app) and
more for ``hermes_broad`` periods, which draw on all M-Lab tests.

When the table has no list for a period's own month -- Sri Lanka after June
2026, which GIGA's API cannot serve -- the period still gets everything listed
before it, and ``missing`` records the gap so the report can say so.

Rows are cached per country under ``output/cache/school_ips/`` and refetched
whenever the table's last-modified time changes, so a month filled later is
picked up on the next run. Reading the table costs about 30 MB per country.
"""
from __future__ import annotations

import datetime as dt
import ipaddress
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

import pandas as pd

from giga_traceroute.paths import CACHE_DIR

TABLE = "mlab-collaboration.hermes_union.giga_school_ips"
BILLING_PROJECT = "mlab-collaboration"
CACHE_SUBDIR = Path(CACHE_DIR) / "school_ips"


@dataclass
class Selection:
    """Which months of the table a period's school IPs came from."""
    ips: set[str]
    through: Optional[str]                 # YYYY-MM: latest list used
    missing: list[str] = field(default_factory=list)  # period months with no list
    substitute: Optional[str] = None       # set only when no list is that old

    def describe(self) -> str:
        if self.substitute:
            return (f"{len(self.ips):,} IPs from {self.substitute}, the earliest "
                    f"list (none before the period)")
        text = f"{len(self.ips):,} IPs listed through {self.through}"
        if self.missing:
            text += f" (no list for {', '.join(self.missing)})"
        return text


def _month(d) -> dt.date:
    d = pd.Timestamp(d).date()
    return d.replace(day=1)


def months_between(date_start: str, date_end: str) -> list[dt.date]:
    """First day of every month the inclusive window touches."""
    first, last = _month(date_start), _month(date_end)
    out = []
    while first <= last:
        out.append(first)
        first = (first + dt.timedelta(days=32)).replace(day=1)
    return out


def normalize_ip(ip) -> Optional[str]:
    """Canonical text of an IPv4 or IPv6 address, or None if unparseable.

    HERMES and the registry can spell one IPv6 address differently
    (``2001:DB8:0:0::1`` vs ``2001:db8::1``); comparing raw strings would miss it.
    """
    if not isinstance(ip, str):
        return None
    try:
        return ipaddress.ip_address(ip.strip()).compressed
    except ValueError:
        return None


def match_key(ip):
    """``normalize_ip`` with a fast path for IPv4, for per-row matching.

    IPv4 text is already canonical in HERMES and the registry, so only IPv6
    pays for parsing. Use this wherever a parquet's ``client_ip`` is compared
    with a set built by ``select``.
    """
    if isinstance(ip, str) and ":" not in ip:
        return ip
    return normalize_ip(ip)


def _normalized(ips) -> set[str]:
    return {n for n in map(normalize_ip, ips) if n is not None}


def select(rows: pd.DataFrame, date_start: Optional[str],
           date_end: Optional[str]) -> Selection:
    """The school IPs for a period, from rows of (ip_address, month_start).

    Every IP listed in a month up to and including the period's last month.
    Pure: no I/O, so the month logic is testable without BigQuery.
    """
    if rows.empty:
        return Selection(ips=set(), through=None)
    month_col = pd.to_datetime(rows["month_start"]).dt.date
    have = set(month_col)

    if not (date_start and date_end):
        # No window: every month the table holds.
        return Selection(ips=_normalized(rows["ip_address"]),
                         through=max(have).strftime("%Y-%m"))

    wanted = months_between(date_start, date_end)
    missing = [m.strftime("%Y-%m") for m in wanted if m not in have]
    upto = month_col <= wanted[-1]
    if upto.any():
        return Selection(ips=_normalized(rows.loc[upto, "ip_address"]),
                         through=max(month_col[upto]).strftime("%Y-%m"),
                         missing=missing)

    # Nothing listed that early: the earliest list, flagged.
    first = min(have)
    return Selection(ips=_normalized(rows.loc[month_col == first, "ip_address"]),
                     through=first.strftime("%Y-%m"), missing=missing,
                     substitute=first.strftime("%Y-%m"))


# ── I/O ──────────────────────────────────────────────────────────────

def _cache_paths(iso3: str, root: Path) -> tuple[Path, Path]:
    base = Path(root) / CACHE_SUBDIR
    return base / f"{iso3.upper()}.parquet", base / f"{iso3.upper()}.json"


def _table_modified() -> Optional[str]:
    """The table's last-modified time, or None when it cannot be read."""
    try:
        from google.cloud import bigquery
        client = bigquery.Client(project=BILLING_PROJECT)
        return client.get_table(TABLE).modified.isoformat()
    except Exception as e:  # no credentials, offline, no permission
        print(f"  School IPs: cannot read {TABLE} metadata ({type(e).__name__})")
        return None


def _query(iso3: Optional[str]) -> pd.DataFrame:
    """One country's rows, or every country's (with ``iso3_code``) for None."""
    from google.cloud import bigquery
    client = bigquery.Client(project=BILLING_PROJECT)
    if iso3 is None:
        sql = f"""
            SELECT DISTINCT ip_address, iso3_code, month_start
            FROM `{TABLE}`
            WHERE ip_address IS NOT NULL"""
        params = []
    else:
        sql = f"""
            SELECT DISTINCT ip_address, month_start
            FROM `{TABLE}`
            WHERE iso3_code = @iso3 AND ip_address IS NOT NULL"""
        params = [bigquery.ScalarQueryParameter("iso3", "STRING", iso3)]
    job = client.query(sql, job_config=bigquery.QueryJobConfig(
        query_parameters=params))
    df = job.result().to_dataframe(create_bqstorage_client=False)
    # BigQuery hands back the 'dbdate' extension type; a parquet written with
    # it cannot be read unless db_dtypes happens to be imported. Plain datetime.
    df["month_start"] = pd.to_datetime(df["month_start"].astype(str))
    print(f"  School IPs: {len(df):,} rows for {iso3 or 'all countries'} "
          f"({(job.total_bytes_processed or 0) / 2**20:.0f} MB, "
          f"billed to {BILLING_PROJECT})")
    return df


def load_rows(iso3: str, root: Path = Path(".")) -> pd.DataFrame:
    """Every (ip_address, month_start) row for a country, cached.

    The cache is reused only while the table is unchanged. If the table cannot
    be reached, a cached copy is used and that is said out loud; with no cache
    either, this raises rather than filter with nothing.
    """
    return _load_cached(iso3, root)


ALL_KEY = "_ALL"


def load_all_rows(root: Path = Path(".")) -> pd.DataFrame:
    """Every (ip_address, iso3_code, month_start) row for every country, cached.

    What ``assign.resolve`` needs to settle IPs listed by several countries.
    Same cache rule as ``load_rows``; the whole table is ~30 MB to read.
    """
    return _load_cached(None, root)


def _load_cached(iso3: Optional[str], root: Path) -> pd.DataFrame:
    data, meta = _cache_paths(iso3 or ALL_KEY, root)
    modified = _table_modified()
    cached_modified = None
    if meta.is_file():
        try:
            cached_modified = json.loads(meta.read_text()).get("table_modified")
        except ValueError:
            pass

    if data.is_file() and (modified is None or modified == cached_modified):
        if modified is None:
            print(f"  School IPs: using cached {data} (table last seen "
                  f"{cached_modified}; could not check for updates)")
        return pd.read_parquet(data)
    if modified is None:
        raise RuntimeError(
            f"School IPs for {iso3 or 'all countries'}: {TABLE} is unreachable and there is no "
            f"cache at {data}. Run `gcloud auth application-default login`.")

    df = _query(iso3)
    data.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(data, index=False)
    meta.write_text(json.dumps({"table_modified": modified,
                                "iso3": (iso3 or ALL_KEY).upper()}))
    return df
