"""BigQuery access for school-IP pingability.

One query, aggregating server-side to ``(src_country, month, src)`` grain. The
source table is 8.04M rows / 24.5 GiB, and Uzbekistan alone is ~77% of it, so
raw rows are never downloaded — only the per-IP-month counts.

Three things in the SQL below are deliberate and load-bearing; each is pinned by
a test in ``tests/test_pingability.py``:

1. The dedupe key is ``(id, src, month)``. ``id`` is **not** unique here —
   49,009 ids repeat and 16,936 of those carry two different ``src`` values in
   two different months. This is *not* ``core._HERMES_BROAD_QUERY_TEMPLATE``'s
   ``(id, partition_date, src_asn, src_city)``.
2. The month bucket is ``DATE_TRUNC(DATE(window_start), MONTH)``, never
   ``partition_date`` — that equality holds only for offset-0 rows and silently
   drops ~61% of measurements, ASN-correlated.
3. There is therefore **no partition filter**, so this is a deliberate full
   scan. It stays cheap only because the column list is narrow: the two
   ``*_updated_node_details`` RECORDs are almost all of the table's bytes.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

import pandas as pd

TABLE = "mlab-collaboration.hermes_union.giga_meter_measurements"
#: Monthly school-IP registry snapshots (ip_address + iso3_code + month_start).
#: Snapshots stop at 2026-05, so recent months cannot be registry-filtered.
REGISTRY_TABLE = "mlab-collaboration.hermes_union.giga_school_ips"
BILLING_PROJECT = "mlab-collaboration"

#: Every column the query is allowed to touch. Adding a RECORD here would
#: multiply the scan cost by more than an order of magnitude.
NARROW_COLUMNS = (
    "id", "src", "src_country", "window_start",
    "reach_dest", "is_reaching_dst_asn",
    "src_lat", "src_lon", "src_city",
)

#: Grain of the fetched frame, and the key that must be unique in it.
IP_MONTH_KEY = ("src_country", "month", "src")

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CACHE = REPO_ROOT / "output" / "cache" / "pingability_ip_month.parquet"

_ISO2 = re.compile(r"^[A-Z]{2}$")

_SQL = """
-- School-IP pingability, per (country, month, IP).
-- pingable-proxy = traceroute destination reachability, NOT ICMP echo.
WITH deduped AS (
  SELECT
    h.src,
    h.src_country,
    DATE_TRUNC(DATE(h.window_start), MONTH) AS month,
    h.reach_dest,
    h.is_reaching_dst_asn,
    h.src_lat,
    h.src_lon,
    h.src_city,
    ROW_NUMBER() OVER (
      PARTITION BY h.id, h.src, DATE_TRUNC(DATE(h.window_start), MONTH)
      ORDER BY h.window_start
    ) AS rn
  FROM `{table}` h
  WHERE h.src_country IN ({countries})
    AND h.src IS NOT NULL
),
one_per_measurement AS (
  SELECT * EXCEPT (rn) FROM deduped WHERE rn = 1
),
counts AS (
  SELECT
    src_country,
    month,
    src,
    COUNT(*)                                              AS n_meas,
    COUNTIF(reach_dest IS NOT NULL)                       AS n_ip_known,
    COUNTIF(reach_dest)                                   AS n_reach_ip,
    COUNTIF(is_reaching_dst_asn IS NOT NULL)              AS n_asn_known,
    COUNTIF(is_reaching_dst_asn)                          AS n_reach_asn,
    -- reach_dest implies is_reaching_dst_asn; a nonzero count means one of the
    -- two columns is lying, so it is surfaced rather than assumed away.
    COUNTIF(reach_dest AND NOT is_reaching_dst_asn)       AS n_nesting_violation
  FROM one_per_measurement
  GROUP BY src_country, month, src
),
-- src_city/src_lat/src_lon are re-derived per day and drift, so one IP can
-- carry several fixes in a month. Take the MODAL fix, not the latest: a single
-- bad geolocation day must not be able to move a dot on the map.
geo AS (
  SELECT src_country, month, src, src_lat, src_lon, src_city
  FROM (
    SELECT
      src_country, month, src, src_lat, src_lon, src_city,
      ROW_NUMBER() OVER (
        PARTITION BY src_country, month, src
        ORDER BY COUNT(*) DESC, src_lat, src_lon
      ) AS grn
    FROM one_per_measurement
    WHERE src_lat IS NOT NULL AND src_lon IS NOT NULL
    GROUP BY src_country, month, src, src_lat, src_lon, src_city
  )
  WHERE grn = 1
),
-- giga_meter_measurements holds every Giga Meter client IP in the country, not
-- only registry school IPs: month-matched, 59.6% of IP-months are in the
-- registry, and the responsive fraction moves a lot for some countries
-- (LK 10.0% -> 1.9%). Both populations are reported, so the registry
-- membership is carried per IP-month rather than used as a filter.
-- DISTINCT because one IP can carry several schools in a month.
registry AS (
  SELECT DISTINCT ip_address, month_start
  FROM `{registry_table}`
),
-- Snapshot size per month, so a month with a thin or absent snapshot is
-- visible instead of silently reading as 0% responsive. Snapshots stop at
-- 2026-05; 2026-06 has 1,744 IPs against ~52,000 in May.
registry_months AS (
  SELECT month_start, COUNT(DISTINCT ip_address) AS registry_snapshot_ips
  FROM `{registry_table}`
  GROUP BY month_start
)
SELECT
  c.src_country, c.month, c.src,
  c.n_meas, c.n_ip_known, c.n_reach_ip,
  c.n_asn_known, c.n_reach_asn, c.n_nesting_violation,
  g.src_lat, g.src_lon, g.src_city,
  r.ip_address IS NOT NULL                    AS in_registry,
  IFNULL(rm.registry_snapshot_ips, 0)         AS registry_snapshot_ips
FROM counts c
LEFT JOIN geo g USING (src_country, month, src)
LEFT JOIN registry r
  ON r.ip_address = c.src AND r.month_start = c.month
LEFT JOIN registry_months rm
  ON rm.month_start = c.month
ORDER BY c.src_country, c.month, c.src
"""


def build_query(countries) -> str:
    """Build the IP-month aggregation SQL for ``countries`` (ISO-2 codes).

    Country codes are interpolated into the SQL, so they are validated against
    ``^[A-Z]{2}$`` rather than trusted from a config file.
    """
    codes = list(dict.fromkeys(countries))
    if not codes:
        raise ValueError("no country codes given")
    for code in codes:
        if not isinstance(code, str) or not _ISO2.match(code):
            raise ValueError(
                f"not an ISO-2 country code: {code!r} — refusing to interpolate")
    return _SQL.format(
        table=TABLE,
        registry_table=REGISTRY_TABLE,
        countries=", ".join(f"'{c}'" for c in codes),
    )


def case_study_countries(repo_root=REPO_ROOT) -> list[str]:
    """ISO-2 codes of every case study, excluding the template's placeholder."""
    codes = []
    for cfg in sorted(Path(repo_root).glob("case_studies/*/config.yaml")):
        for line in cfg.read_text(encoding="utf-8").splitlines():
            if line.startswith("country_code"):
                code = line.split(":", 1)[1].strip().strip("\"'").upper()
                if _ISO2.match(code) and code != "XX":
                    codes.append(code)
                break
    return sorted(set(codes))


def case_study_country_names(repo_root=REPO_ROOT) -> dict:
    """Map ISO-2 code -> country_name, from the case-study configs.

    Used so the emitted table carries a readable name alongside the code. That
    matters beyond presentation: Namibia's code is "NA", which
    ``pandas.read_csv`` treats as a missing value by default.
    """
    names = {}
    for cfg in sorted(Path(repo_root).glob("case_studies/*/config.yaml")):
        code = name = None
        for line in cfg.read_text(encoding="utf-8").splitlines():
            if line.startswith("country_code"):
                code = line.split(":", 1)[1].strip().strip("\"'").upper()
            elif line.startswith("country_name"):
                name = line.split(":", 1)[1].strip().strip("\"'")
            if code and name:
                break
        if code and name and _ISO2.match(code) and code != "XX":
            names[code] = name
    return names


def dry_run_bytes(sql: str, project: str = BILLING_PROJECT) -> int:
    """Bytes ``sql`` would scan. Always call this before the real job."""
    from google.cloud import bigquery

    client = bigquery.Client(project=project)
    cfg = bigquery.QueryJobConfig(dry_run=True, use_query_cache=False)
    return client.query(sql, job_config=cfg).total_bytes_processed


def _to_dataframe(job, *, verbose: bool = True) -> pd.DataFrame:
    """Download a finished query job, falling back off the Arrow/gRPC path.

    ``create_bqstorage_client=True`` is tried first, but it fails in two known
    ways that both look nothing like a data problem: a 403 when the caller
    lacks ``bigquery.readsessions.create``, and a gRPC DNS failure for
    ``bigquerystorage.googleapis.com`` on networks that only allow HTTPS. The
    result here is aggregate-grain, so the slower REST path is a fine fallback
    rather than something to debug in the moment.
    """
    from google.api_core import exceptions as gexc

    try:
        return job.to_dataframe(create_bqstorage_client=True)
    except (gexc.ServiceUnavailable, gexc.Forbidden, gexc.GoogleAPICallError) as exc:
        if verbose:
            print(f"BigQuery Storage path unavailable ({type(exc).__name__}); "
                  "falling back to the REST download.")
        return job.to_dataframe(create_bqstorage_client=False)


def assert_ip_month_unique(df: pd.DataFrame) -> None:
    """Fail loudly if the SQL dedupe did not hold.

    The whole metric rests on one row per (country, month, IP); a duplicate
    would double-count that IP in the country fraction.
    """
    dupes = df.duplicated(subset=list(IP_MONTH_KEY)).sum()
    if dupes:
        raise ValueError(
            f"{dupes} duplicate {IP_MONTH_KEY} rows survived the dedupe — "
            "the ROW_NUMBER window is wrong, do not trust the fractions")


def fetch_ip_month(countries, *, cache_path=DEFAULT_CACHE, refresh: bool = False,
                   project: str = BILLING_PROJECT, verbose: bool = True) -> pd.DataFrame:
    """Fetch (or load from cache) the per-IP-month counts.

    Prints the dry-run byte estimate and the billing project before running the
    real job, and asserts the grain invariant on the way out.
    """
    cache_path = Path(cache_path)
    if cache_path.exists() and not refresh:
        if verbose:
            print(f"Reading cached IP-month counts from {cache_path}")
        df = pd.read_parquet(cache_path)
        assert_ip_month_unique(df)
        return df

    from google.cloud import bigquery

    sql = build_query(countries)
    scanned = dry_run_bytes(sql, project=project)
    if verbose:
        print(f"Billing project : {project}")
        print(f"Countries       : {len(list(countries))}")
        print(f"Dry run         : {scanned / 2**30:.2f} GiB "
              f"(~${scanned / 2**40 * 5:.3f} at $5/TiB)")
        print("Full scan is deliberate — partition_date cannot be used to prune.")

    client = bigquery.Client(project=project)
    df = _to_dataframe(client.query(sql), verbose=verbose)
    df["month"] = pd.to_datetime(df["month"])
    assert_ip_month_unique(df)

    cache_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(cache_path, index=False)
    if verbose:
        print(f"Wrote {len(df):,} IP-month rows to {cache_path}")
    return df


def flag_default_true(name: str) -> bool:
    """Env flag whose *unset* value means True (fail-closed).

    Mirrors ``webapp.catalog._flag_default_true`` and
    ``giga_traceroute.report._flag_default_true``, which is the established
    pattern for these gates in this repo.
    """
    raw = os.environ.get(name)
    if raw is None or not raw.strip():
        return True
    return raw.strip().lower() in ("1", "true", "yes", "on")
