"""
GIGA Traceroute Analysis Library
=================================
Reusable library for querying, processing, and analyzing GIGA-meter
traceroute measurements from M-Lab BigQuery infrastructure.

Supports parameterized queries by date range and post-query filtering
by country code.

Usage:
    from giga_traceroute import fetch_data, load_data, build_as_city_graph, build_as_graph

    # Option A: query BigQuery directly
    df = fetch_data(target_date="2026-04-01", date_range_end="2026-04-08")
    df.to_parquet("my_dataset.parquet")

    # Option B: load from existing parquet
    df = load_data("my_dataset.parquet")

    # Filter to a country and build graphs
    df_country = filter_country(df, "MD")
    H_as_city, node_name_votes = build_as_city_graph(df_country)
    H_as = build_as_graph(df_country)
"""

import re
import math
import time
import unicodedata
from collections import Counter, defaultdict

from giga_traceroute.paths import CACHE_DIR

import numpy as np
import pandas as pd
import networkx as nx


# ===========================================================================
# BigQuery SQL Template
# ===========================================================================

_QUERY_TEMPLATE = r"""
SELECT
  h.id,
  h.partition_date,
  h.window_start,
  h.src AS client_ip,
  h.src_country,
  h.src_state,
  h.src_lat,
  h.src_lon,
  h.src_city,
  h.src_asn,
  h.src_asn_name,
  h.client_name,
  h.dst_country,
  h.dst_lat,
  h.dst_lon,
  h.dst_city,
  h.dst_site,
  h.dst_asn,
  h.ndt_rtt,
  h.ndt_throughput,
  h.ndt_loss_rate,
  h.forward_updated_node_details,
  h.reverse_updated_node_details,
  h.forward_distance,
  h.reverse_distance,
  h.is_reaching_dst_asn
FROM `mlab-collaboration.hermes_union.giga_meter_measurements` h
WHERE h.src_country = '{country}'
"""

# Query template for the broader HERMES table (all measurements, not just
# giga-meter).  Useful for pre-November 2025 data when the giga-meter client
# flag was not yet set.  Filters by source country + date range, and
# deduplicates rows that appear in multiple overlapping windows.
_HERMES_BROAD_QUERY_TEMPLATE = r"""
SELECT
  id,
  partition_date,
  client_ip,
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
  is_reaching_dst_asn
FROM (
  SELECT
    h.id,
    h.partition_date,
    h.src AS client_ip,
    h.src_country,
    h.src_state,
    h.src_lat,
    h.src_lon,
    h.src_city,
    h.src_asn,
    h.src_asn_name,
    h.dst_country,
    h.dst_lat,
    h.dst_lon,
    h.dst_city,
    h.dst_site,
    h.dst_asn,
    h.ndt_rtt,
    h.ndt_throughput,
    h.ndt_loss_rate,
    h.forward_updated_node_details,
    h.reverse_updated_node_details,
    h.forward_distance,
    h.reverse_distance,
    h.is_reaching_dst_asn,
    ROW_NUMBER() OVER (
      PARTITION BY h.id, h.partition_date, h.src_asn, h.src_city
      ORDER BY h.window_start
    ) AS rn
  FROM `mlab-collaboration.hermes_union.transient_events_with_as_and_geoloc` h
  WHERE h.src_country = '{country}'
    AND h.partition_date BETWEEN '{date_start}' AND '{date_end}'
)
WHERE rn = 1
"""


# ===========================================================================
# Query Building & Data Acquisition
# ===========================================================================

def build_query(country, date_start=None, date_end=None):
    """Build the giga-meter BigQuery SQL for a given country.

    Args:
        country: ISO 2-letter country code (e.g. "MN", "MD").
        date_start: Optional start date, e.g. "2026-05-01". When both
            ``date_start`` and ``date_end`` are given, the query is
            restricted to that ``partition_date`` range (inclusive).
        date_end: Optional end date, e.g. "2026-05-31".

    Returns:
        The fully interpolated SQL string.
    """
    if country is None:
        # Every country at once: the table is partitioned by day and not
        # clustered, so a country filter never reduced the bytes scanned.
        # Without dates this would read the whole table; refuse.
        if not (date_start and date_end):
            raise ValueError("build_query(None, ...) needs date_start and date_end")
        query = _QUERY_TEMPLATE.replace(
            "WHERE h.src_country = '{country}'", "WHERE TRUE")
    else:
        query = _QUERY_TEMPLATE.format(country=country)
    if date_start and date_end:
        query += (
            f"  AND h.partition_date BETWEEN "
            f"'{date_start}' AND '{date_end}'\n"
        )
    return query


def build_broad_hermes_query(country, date_start, date_end):
    """Build a query against the full HERMES table (no giga-meter filter).

    Use this for data before November 2025 when the giga-meter client flag
    was not set.  The query returns all NDT measurements from the country in
    the given date range (with traceroute enrichment).  Filter to school IPs
    afterward with ``filter_school_measurements``.

    Args:
        country: ISO 2-letter country code (e.g. "MN").
        date_start: Start date string, e.g. "2025-06-01".
        date_end: End date string, e.g. "2025-10-31".

    Returns:
        The fully interpolated SQL string.
    """
    return _HERMES_BROAD_QUERY_TEMPLATE.format(
        country=country, date_start=date_start, date_end=date_end,
    )


def fetch_data(country, project_id="mlab-collaboration",
               date_start=None, date_end=None):
    """Run the giga-meter BigQuery query and return a DataFrame.

    Args:
        country: ISO 2-letter country code.
        project_id: GCP project ID for billing.
        date_start: Optional inclusive start date (e.g. "2026-05-01").
        date_end: Optional inclusive end date (e.g. "2026-05-31").
            When both dates are given, results are restricted to that
            ``partition_date`` range.

    Returns:
        pd.DataFrame with the query results.
    """
    from google.cloud import bigquery

    query = build_query(country, date_start, date_end)
    client = bigquery.Client(project=project_id)
    print(f"Running BigQuery job for {country}...")
    print(query)
    job = client.query(query)
    print(f"Job ID: {job.job_id} — waiting for results...")
    try:
        df = job.to_dataframe(create_bqstorage_client=True)
    except Exception:
        df = job.to_dataframe(create_bqstorage_client=False)
    print(f"Downloaded {len(df)} rows")
    return df


def _bqstorage_client_or_none():
    """A BigQuery Storage read client for fast Arrow streaming, or None."""
    try:
        from google.cloud import bigquery_storage
        return bigquery_storage.BigQueryReadClient()
    except Exception:
        return None  # falls back to the REST API (slower, still batched)


def _is_permission_error(e: BaseException) -> bool:
    """A 403 from BigQuery or its Storage Read API, in any of its wrappings."""
    try:
        from google.api_core import exceptions as gexc
        if isinstance(e, (gexc.PermissionDenied, gexc.Forbidden)):
            return True
    except ImportError:
        pass
    text = str(e)
    return "PERMISSION_DENIED" in text or "readsessions" in text or "403" in text


def arrow_batches(job):
    """Arrow record batches of a finished query job, Storage API first.

    Falls back to the REST API when the Storage Read API is refused
    (``bigquery.readsessions.create`` missing), which happens when the read
    session opens, before any row arrives -- the same fallback as
    ``fetch_giga_meter_to_parquet``. A failure after rows have been yielded
    is re-raised: restarting then would duplicate them.
    """
    bqstorage = _bqstorage_client_or_none()
    started = False
    try:
        try:
            it = job.result().to_arrow_iterable(bqstorage_client=bqstorage)
        except TypeError:  # older client without the kwarg
            it = job.result().to_arrow_iterable()
        for batch in it:
            started = True
            yield batch
    except Exception as e:
        if started or bqstorage is None or not _is_permission_error(e):
            raise
        print(f"  Storage Read API refused ({type(e).__name__}); "
              "streaming over the REST API instead")
        yield from job.result().to_arrow_iterable(bqstorage_client=None)


def fetch_giga_meter_to_parquet(country, out_path, project_id="mlab-collaboration",
                                date_start=None, date_end=None):
    """Stream a giga-meter query straight to parquet, in Arrow batches.

    Same query as :func:`fetch_data`, but for months too large to hold in
    memory as one DataFrame: results are written to ``out_path`` incrementally
    via a ``ParquetWriter`` so peak memory is one batch, not the whole month.
    Returns the number of rows written. The cached parquet is then read back
    with a memory-safe per-school sample (see ``CaseStudyConfig._load_sampled``).

    Writes to a ``.part`` file and renames only once the footer is on disk. A
    ParquetWriter aborted mid-stream (Ctrl-C, OOM kill, laptop sleep) leaves a
    file with no footer, and because ``load_period_data`` treats "the parquet
    exists" as "the cache is good", that truncated file then breaks every later
    run with "Parquet magic bytes not found in footer". Renaming atomically
    means an interrupted fetch leaves no cache at all, so the next run refetches.
    """
    import os
    import pyarrow.parquet as pq
    from google.cloud import bigquery

    query = build_query(country, date_start, date_end)
    client = bigquery.Client(project=project_id)
    print(f"Running BigQuery job for {country} (streaming to parquet)...")
    job = client.query(query)
    print(f"Job ID: {job.job_id} — streaming results...")
    part = out_path + ".part"

    def _stream(batches) -> int:
        """Write ``batches`` to ``part``; return the row count."""
        writer = None
        n = 0
        try:
            for batch in batches:
                if batch.num_rows == 0:
                    continue
                if writer is None:
                    writer = pq.ParquetWriter(part, batch.schema)
                writer.write_batch(batch)
                n += batch.num_rows
        finally:
            if writer is not None:
                writer.close()
        if writer is None:  # empty result set: still write a valid parquet
            job.result().to_dataframe(create_bqstorage_client=False).to_parquet(part)
        return n

    try:
        bqstorage = _bqstorage_client_or_none()
        try:
            try:
                batches = job.result().to_arrow_iterable(bqstorage_client=bqstorage)
            except TypeError:  # older client without the kwarg
                batches = job.result().to_arrow_iterable()
            n = _stream(batches)
        except Exception as e:
            # The Storage Read API needs bigquery.readsessions.create, which an
            # identity can lack while still able to run the query. It fails
            # when the read session opens, before any row arrives, so restart
            # over the REST API: slower, still streamed in batches. This is
            # what stopped Kenya in the 2026-10-04 refresh (CI service account).
            if bqstorage is None or not _is_permission_error(e):
                raise
            print(f"  Storage Read API refused ({type(e).__name__}); "
                  "streaming over the REST API instead")
            if os.path.exists(part):
                os.remove(part)
            n = _stream(job.result().to_arrow_iterable(bqstorage_client=None))
        os.replace(part, out_path)
    except BaseException:
        if os.path.exists(part):
            os.remove(part)
        raise
    print(f"  Streamed {n:,} rows to {out_path}")
    return n


def fetch_broad_hermes(country, date_start, date_end,
                       project_id="mlab-collaboration"):
    """Query the full HERMES table (no giga-meter filter) for a date range.

    Returns all NDT measurements from ``country`` between ``date_start``
    and ``date_end``, with full traceroute enrichment.  Use
    ``filter_school_measurements`` afterward to narrow to school IPs.

    Args:
        country: ISO 2-letter country code.
        date_start: Start date, e.g. "2025-06-01".
        date_end: End date, e.g. "2025-10-31".
        project_id: GCP project ID for billing.

    Returns:
        pd.DataFrame with the query results.
    """
    from google.cloud import bigquery

    query = build_broad_hermes_query(country, date_start, date_end)
    client = bigquery.Client(project=project_id)
    print(f"Running BigQuery job (broad HERMES) for {country} "
          f"{date_start} to {date_end}...")
    print(query)
    job = client.query(query)
    print(f"Job ID: {job.job_id} — waiting for results...")
    try:
        df = job.to_dataframe(create_bqstorage_client=True)
    except Exception:
        df = job.to_dataframe(create_bqstorage_client=False)
    print(f"Downloaded {len(df)} rows")
    return df


def fetch_or_load(country, project_id="mlab-collaboration",
                  cache_dir=CACHE_DIR, force_refresh=False):
    """Fetch from BigQuery or load from cache.

    First checks if a cached parquet file exists for this country.
    If it does (and force_refresh is False), loads from cache.
    Otherwise queries BigQuery and saves the result to cache.

    Args:
        country: ISO 2-letter country code (e.g. "MN", "MD").
        project_id: GCP project ID for billing.
        cache_dir: Directory for cached parquet files (default: "output/cache/").
        force_refresh: If True, always re-query BigQuery even if cache exists.

    Returns:
        pd.DataFrame with the query results.
    """
    import os
    os.makedirs(cache_dir, exist_ok=True)
    path = os.path.join(cache_dir, f"giga_{country}.parquet")

    if not force_refresh and os.path.exists(path):
        print(f"Loading from cache: {path}")
        return pd.read_parquet(path)

    print(f"Querying BigQuery for {country}...")
    df = fetch_data(country, project_id)
    df.to_parquet(path)
    print(f"Cached to: {path} ({len(df)} rows)")
    return df


def fetch_or_load_broad_hermes(country, date_start, date_end,
                               project_id="mlab-collaboration",
                               cache_dir=CACHE_DIR, force_refresh=False):
    """Fetch from the broad HERMES table or load from cache.

    Like ``fetch_or_load`` but queries ``transient_events_with_as_and_geoloc``
    (no giga-meter filter) for a specific date range.  Use this for
    pre-November 2025 data, then call ``filter_school_measurements`` to
    narrow to known school IPs.

    Args:
        country: ISO 2-letter country code.
        date_start: Start date, e.g. "2025-06-01".
        date_end: End date, e.g. "2025-10-31".
        project_id: GCP project ID for billing.
        cache_dir: Directory for cached parquet files.
        force_refresh: If True, always re-query BigQuery.

    Returns:
        pd.DataFrame with the query results.
    """
    import os
    os.makedirs(cache_dir, exist_ok=True)
    path = os.path.join(
        cache_dir,
        f"hermes_broad_{country}_{date_start}_to_{date_end}.parquet",
    )

    if not force_refresh and os.path.exists(path):
        print(f"Loading from cache: {path}")
        return pd.read_parquet(path)

    print(f"Querying broad HERMES for {country} ({date_start} to {date_end})...")
    df = fetch_broad_hermes(country, date_start, date_end, project_id)
    df.to_parquet(path)
    print(f"Cached to: {path} ({len(df)} rows)")
    return df


# ===========================================================================
# Lightweight NDT-only query (no traceroute hops -- fast, no complexity limit)
# ===========================================================================

_NDT_ONLY_QUERY_TEMPLATE = r"""
SELECT
  ndt.id,
  ndt.a.MinRTT              AS baseline_median_rtt,
  ndt.a.MeanThroughputMbps  AS ndt_throughput_mbps,
  ndt.a.LossRate            AS ndt_loss_rate,
  ndt.raw.ClientIP          AS client_ip,
  ndt.client.Geo.Latitude   AS src_lat,
  ndt.client.Geo.Longitude  AS src_lon,
  CONCAT(ndt.client.Geo.City, '-', ndt.client.Geo.CountryCode) AS src_city,
  ndt.client.Geo.Subdivision1ISOCode AS src_state,
  ndt.client.Geo.CountryCode AS src_country,
  ndt.client.Network.ASNumber AS src_asn,
  ndt.client.Network.ASName   AS src_asn_name,
  ndt.server.Geo.Latitude   AS dst_lat,
  ndt.server.Geo.Longitude  AS dst_lon,
  ndt.server.Geo.CountryCode AS dst_country,
  ndt.server.Geo.City        AS dst_city,
  ndt.server.Site            AS dst_site,
  ndt.server.Network.ASNumber AS dst_asn,
  CAST(ndt.date AS STRING) AS date
FROM `measurement-lab.ndt.ndt7_union` ndt
WHERE
  ndt.date BETWEEN '{date_start}' AND '{date_end}'
  AND (
    SELECT cm2.Value
    FROM UNNEST(ndt.raw.Download.ClientMetadata) AS cm2
    WHERE cm2.Name = 'client_name'
  ) = 'giga-meter'
"""


def build_ndt_query(date_start, date_end=None):
    """Build a lightweight NDT-only query (no traceroute joins).

    Much faster and avoids BigQuery complexity limits. Sufficient for
    school-to-server Sankey, throughput analysis, geographic analysis, etc.
    """
    if date_end is None:
        date_end = date_start
    return _NDT_ONLY_QUERY_TEMPLATE.format(date_start=date_start, date_end=date_end)


def fetch_ndt_only(date_start, date_end=None, project_id="mlab-collaboration"):
    """Fetch NDT metadata only (no traceroute hops). Fast query."""
    from google.cloud import bigquery

    query = build_ndt_query(date_start, date_end)
    client = bigquery.Client(project=project_id)
    print(f"Running BigQuery job (NDT only)...")
    job = client.query(query)
    print(f"Job ID: {job.job_id} — waiting for results...")
    df = job.to_dataframe()
    print(f"Downloaded {len(df)} rows")
    return df


def fetch_or_load_ndt(date_start, date_end=None,
                      project_id="mlab-collaboration",
                      cache_dir=CACHE_DIR, force_refresh=False):
    """Fetch NDT-only data from BigQuery or load from cache."""
    import os
    os.makedirs(cache_dir, exist_ok=True)
    end = date_end or date_start
    path = os.path.join(cache_dir, f"giga_ndt_{date_start}_to_{end}.parquet")

    if not force_refresh and os.path.exists(path):
        print(f"Loading from cache: {path}")
        return pd.read_parquet(path)

    print(f"Querying BigQuery (NDT only) for {date_start} to {end} ...")
    df = fetch_ndt_only(date_start, date_end, project_id)
    df.to_parquet(path)
    print(f"Cached to: {path} ({len(df)} rows)")
    return df


def filter_country(df, country_code):
    """Filter the DataFrame to measurements originating from a country.

    Args:
        df: Full measurement DataFrame.
        country_code: ISO 2-letter country code (e.g. "MD", "KE", "RW").

    Returns:
        Filtered DataFrame (copy).
    """
    return df[df["src_country"] == country_code].copy()


# ===========================================================================
# Text Normalization
# ===========================================================================

def is_nullish(x):
    if x is None:
        return True
    try:
        if pd.isna(x):
            return True
    except Exception:
        pass
    return str(x).strip() in {"", "None", "nan", "NaN", "null", "NULL"}


def strip_accents(text):
    if text is None:
        return None
    text = str(text)
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


def normalize_str(x):
    if is_nullish(x):
        return None
    return str(x).strip()


def normalize_asn(asn):
    if is_nullish(asn):
        return None
    try:
        asn = int(asn)
        return asn if asn > 0 else None
    except Exception:
        return None


def normalize_ixp(ixp):
    if is_nullish(ixp):
        return None
    return str(ixp).strip()


def normalize_city_label(place):
    if is_nullish(place):
        return None
    place = strip_accents(str(place).strip())
    parts = [p.strip() for p in re.split(r"\s*-\s*", place) if p.strip()]
    if len(parts) >= 2:
        return f"{parts[0]}-{parts[-1]}"
    return place


def normalize_as_name(name):
    return normalize_str(name)


def normalize_dst_city(city):
    return normalize_str(city)


def normalize_src_city(city):
    return normalize_str(city)


# ===========================================================================
# Node Iteration & Path Extraction
# ===========================================================================

def iter_nodes(node_details):
    if node_details is None:
        return []
    try:
        if pd.isna(node_details):
            return []
    except Exception:
        pass
    if isinstance(node_details, np.ndarray):
        return node_details.tolist()
    if isinstance(node_details, (list, tuple)):
        return list(node_details)
    return []


def normalize_place(node):
    for key in ["place", "metro", "cc"]:
        value = node.get(key)
        if not is_nullish(value):
            return str(value).strip()
    return None


def extract_as_city_path_with_names(node_details):
    path = []
    for node in iter_nodes(node_details):
        if not isinstance(node, dict):
            continue
        asn = normalize_asn(node.get("associated_asn"))
        place = normalize_place(node)
        as_name = normalize_as_name(
            node.get("associated_peeringdb_name") or node.get("associated_org")
        )
        ixp = normalize_ixp(node.get("associated_ixp"))
        if asn is None or place is None:
            continue
        current = {"asn": asn, "place": place, "as_name": as_name, "ixp": ixp}
        if len(path) == 0 or (path[-1]["asn"], path[-1]["place"], path[-1]["ixp"]) != (asn, place, ixp):
            path.append(current)
    return path


def extract_as_path(node_details):
    path = []
    for node in iter_nodes(node_details):
        if not isinstance(node, dict):
            continue
        asn = normalize_asn(node.get("associated_asn"))
        if asn is None:
            continue
        if len(path) == 0 or path[-1] != asn:
            path.append(asn)
    return path


def count_ixps(node_details):
    ixps = set()
    for node in iter_nodes(node_details):
        if not isinstance(node, dict):
            continue
        ixp = normalize_ixp(node.get("associated_ixp"))
        if ixp is not None:
            ixps.add(ixp)
    return len(ixps)


def extract_hops(node_details):
    hops = []
    for node in iter_nodes(node_details):
        if not isinstance(node, dict):
            continue
        hops.append({
            "ttl": node.get("ttl"),
            "addr": normalize_str(node.get("addr")),
            "asn": normalize_asn(node.get("associated_asn")),
            "org": normalize_str(node.get("associated_peeringdb_name") or node.get("associated_org")),
            "ixp": normalize_str(node.get("associated_ixp")),
            "place": normalize_str(node.get("place")),
            "metro": normalize_str(node.get("metro")),
            "cc": normalize_str(node.get("cc")),
            "lat": node.get("latitude"),
            "lon": node.get("longitude"),
            "rtt": node.get("rtts"),
            "distance_to_destination_km": node.get("distance_to_destination_km"),
            "cumulative_distance_km": node.get("cumulative_distance_km"),
            "distance_rtt_check": normalize_str(node.get("distance_rtt_check")),
            "above_baseline_flag": normalize_str(node.get("above_baseline_flag")),
            "increasing_latency_flag": normalize_str(node.get("increasing_latency_flag")),
        })
    return sorted(hops, key=lambda h: h["ttl"] if h["ttl"] is not None else 10**9)


def extract_ixps(node_details):
    ixps = []
    for hop in extract_hops(node_details):
        ixp = hop["ixp"]
        if ixp is not None and ixp not in ixps:
            ixps.append(ixp)
    return ixps


# ===========================================================================
# Graph Node Helpers
# ===========================================================================

def make_as_node(asn, place):
    return ("AS", int(asn), str(place))


def make_ixp_node(ixp):
    return ("IXP", str(ixp))


def make_school_endpoint_node(asn, place):
    return ("SCHOOL_ENDPOINT", str(asn), str(place))


def format_graph_node(n):
    if isinstance(n, tuple) and len(n) >= 2 and n[0] == "IXP":
        return {"kind": "IXP", "ixp": n[1], "asn": None, "place": None}
    if isinstance(n, tuple) and len(n) >= 3 and n[0] == "SCHOOL_ENDPOINT":
        return {"kind": "SCHOOL_ENDPOINT", "ixp": None, "asn": n[1], "place": n[2]}
    if isinstance(n, tuple) and len(n) >= 3 and n[0] == "AS":
        return {"kind": "AS", "ixp": None, "asn": n[1], "place": n[2]}
    return {"kind": "UNKNOWN", "ixp": None, "asn": "Unknown", "place": str(n)}


def expand_path_with_ixps(path_info):
    expanded = []
    for hop in path_info:
        ixp = normalize_ixp(hop.get("ixp"))
        if ixp is not None:
            ixp_node = make_ixp_node(ixp)
            if len(expanded) == 0 or expanded[-1] != ixp_node:
                expanded.append(ixp_node)
        as_node = make_as_node(hop["asn"], hop["place"])
        if len(expanded) == 0 or expanded[-1] != as_node:
            expanded.append(as_node)
    cleaned = []
    for node in expanded:
        if len(cleaned) == 0 or cleaned[-1] != node:
            cleaned.append(node)
    return cleaned


# ===========================================================================
# Endpoint Helpers
# ===========================================================================

def make_server_endpoint(row):
    asn = normalize_asn(row.get("dst_asn"))
    city = normalize_dst_city(row.get("dst_city"))
    as_name = normalize_as_name(row.get("dst_site"))
    if asn is None or city is None:
        return None
    return {"asn": asn, "place": city, "as_name": as_name}


def make_src_endpoint(row):
    asn = normalize_asn(row.get("src_asn"))
    city = normalize_src_city(row.get("src_city"))
    as_name = normalize_as_name(row.get("src_asn_name"))
    if asn is None or city is None:
        return None
    return {"asn": asn, "place": city, "as_name": as_name}


def make_src_asn_endpoint(row):
    return normalize_asn(row.get("src_asn"))


def make_server_asn_endpoint(row):
    return normalize_asn(row.get("dst_asn"))


# ===========================================================================
# Geographic Distance
# ===========================================================================

def haversine_km(lat1, lon1, lat2, lon2):
    if any(is_nullish(x) for x in [lat1, lon1, lat2, lon2]):
        return None
    try:
        lat1, lon1, lat2, lon2 = map(float, [lat1, lon1, lat2, lon2])
    except Exception:
        return None
    R = 6371.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))


# ===========================================================================
# Graph Construction
# ===========================================================================

def _prepare_country_df(df):
    """Add derived columns needed for graph building."""
    df = df.copy()
    df["src_endpoint"] = df.apply(make_src_endpoint, axis=1)
    df["server_endpoint"] = df.apply(make_server_endpoint, axis=1)
    df["as_city_path_with_names"] = df["forward_updated_node_details"].apply(extract_as_city_path_with_names)
    df["as_city_path"] = df["as_city_path_with_names"].apply(
        lambda path: [(x["asn"], x["place"]) for x in path]
    )
    df["path_len_as_city_nodes"] = df["as_city_path"].apply(len)
    df["path_len_as_city_edges"] = df["path_len_as_city_nodes"].apply(lambda x: max(x - 1, 0))
    df["ixp_count"] = df["forward_updated_node_details"].apply(count_ixps)
    df["src_asn_endpoint"] = df.apply(make_src_asn_endpoint, axis=1)
    df["server_asn_endpoint"] = df.apply(make_server_asn_endpoint, axis=1)
    df["as_path"] = df["forward_updated_node_details"].apply(extract_as_path)
    df["path_len_as_nodes"] = df["as_path"].apply(len)
    df["path_len_as_edges"] = df["path_len_as_nodes"].apply(lambda x: max(x - 1, 0))
    return df


def build_as_city_graph(df):
    """Build a weighted DiGraph at AS-city granularity from measurement data.

    Args:
        df: DataFrame filtered to one country (output of filter_country).

    Returns:
        (H, node_name_votes, df_prepared) where:
        - H is a weighted nx.DiGraph
        - node_name_votes maps node keys to Counter of AS names
        - df_prepared is the df with all derived columns added
    """
    df = _prepare_country_df(df)
    df_valid = df[df["path_len_as_city_nodes"] >= 2].copy()

    G = nx.MultiDiGraph()
    node_name_votes = defaultdict(Counter)

    for _, row in df_valid.iterrows():
        path_info = row["as_city_path_with_names"]
        expanded_path = expand_path_with_ixps(path_info)
        src_endpoint_info = row["src_endpoint"]
        server_endpoint_info = row["server_endpoint"]
        reached = bool(row.get("is_reaching_dst_asn", False))

        if not expanded_path:
            continue

        for x in path_info:
            node_key = make_as_node(x["asn"], x["place"])
            if x["as_name"] is not None:
                node_name_votes[node_key][x["as_name"]] += 1

        for node in expanded_path:
            G.add_node(node, node_type="ixp" if node[0] == "IXP" else "observed_as")
        for u, v in zip(expanded_path[:-1], expanded_path[1:]):
            G.add_edge(u, v, edge_type="observed", weight=1)

        if server_endpoint_info is not None:
            server_node = make_as_node(server_endpoint_info["asn"], server_endpoint_info["place"])
            if server_endpoint_info["as_name"] is not None:
                node_name_votes[server_node][server_endpoint_info["as_name"]] += 1
            G.add_node(server_node, node_type="server_endpoint")
            if expanded_path[0] != server_node:
                G.add_edge(server_node, expanded_path[0], edge_type="server_endpoint", weight=1)

        if src_endpoint_info is not None:
            src_endpoint_node = make_school_endpoint_node(
                src_endpoint_info["asn"], src_endpoint_info["place"]
            )
            src_as_node = make_as_node(
                src_endpoint_info["asn"], src_endpoint_info["place"]
            )
            if src_endpoint_info["as_name"] is not None:
                node_name_votes[src_endpoint_node][src_endpoint_info["as_name"]] += 1
                node_name_votes[src_as_node][src_endpoint_info["as_name"]] += 1

            G.add_node(src_endpoint_node, node_type="src_endpoint",
                        asn=src_endpoint_info["asn"], place=src_endpoint_info["place"])
            G.add_node(src_as_node, node_type="observed_as",
                        asn=src_endpoint_info["asn"], place=src_endpoint_info["place"])

            if expanded_path[-1] != src_as_node:
                G.add_edge(expanded_path[-1], src_as_node, edge_type="observed", weight=1)
                G.add_edge(src_as_node, src_endpoint_node, edge_type="src_endpoint",
                            reached=reached, weight=1)
            else:
                G.add_edge(expanded_path[-1], src_endpoint_node, edge_type="src_endpoint",
                            reached=reached, weight=1)

    # Collapse into weighted DiGraph
    H = nx.DiGraph()
    for u, v, data in G.edges(data=True):
        edge_type = data.get("edge_type", "observed")
        if not H.has_edge(u, v):
            H.add_edge(u, v, weight=0, edge_type=edge_type,
                        src_success_count=0, src_failure_count=0, server_count=0)
        H[u][v]["weight"] += 1
        if edge_type == "src_endpoint":
            if data.get("reached", False):
                H[u][v]["src_success_count"] += 1
            else:
                H[u][v]["src_failure_count"] += 1
        elif edge_type == "server_endpoint":
            H[u][v]["server_count"] += 1

    for n, data in G.nodes(data=True):
        node_type = data.get("node_type", "observed_as")
        if not H.has_node(n):
            H.add_node(n, node_type=node_type)
        else:
            existing = H.nodes[n].get("node_type", "observed_as")
            priority = {"observed_as": 0, "ixp": 1, "src_endpoint": 2, "server_endpoint": 3}
            if priority.get(node_type, 0) > priority.get(existing, 0):
                H.nodes[n]["node_type"] = node_type

    for node_key, votes in node_name_votes.items():
        best_name = votes.most_common(1)[0][0] if votes else None
        if H.has_node(node_key):
            H.nodes[node_key]["as_name"] = best_name

    for n in H.nodes():
        if "as_name" not in H.nodes[n]:
            H.nodes[n]["as_name"] = None

    return H, node_name_votes, df


def build_as_graph(df):
    """Build a weighted DiGraph at AS-only granularity (no city).

    Args:
        df: DataFrame filtered to one country (output of filter_country).

    Returns:
        (H_as, df_prepared) where:
        - H_as is a weighted nx.DiGraph with ASN integers as nodes
        - df_prepared is the df with all derived columns added
    """
    df = _prepare_country_df(df)
    df_valid = df[df["path_len_as_nodes"] >= 2].copy()

    G = nx.MultiDiGraph()
    node_name_votes = defaultdict(Counter)  # asn -> Counter of observed AS names

    for _, row in df_valid.iterrows():
        path = row["as_path"]
        src_asn = row["src_asn_endpoint"]
        server_asn = row["server_asn_endpoint"]
        reached = bool(row.get("is_reaching_dst_asn", False))

        if not path:
            continue

        # Vote an AS name per ASN from the same source the AS-city graph uses.
        for x in row.get("as_city_path_with_names") or []:
            if x.get("as_name") is not None:
                node_name_votes[x["asn"]][x["as_name"]] += 1
        for ep in (row.get("src_endpoint"), row.get("server_endpoint")):
            if ep is not None and ep.get("as_name") is not None:
                node_name_votes[ep["asn"]][ep["as_name"]] += 1

        for asn in path:
            G.add_node(asn, node_type="observed")
        for u, v in zip(path[:-1], path[1:]):
            G.add_edge(u, v, edge_type="observed", weight=1)

        if server_asn is not None:
            G.add_node(server_asn, node_type="server_endpoint")
            if path[0] != server_asn:
                G.add_edge(server_asn, path[0], edge_type="server_endpoint", weight=1)

        if src_asn is not None:
            G.add_node(src_asn, node_type="src_endpoint")
            if path[-1] != src_asn:
                G.add_edge(path[-1], src_asn, edge_type="src_endpoint",
                            reached=reached, weight=1)

    # Collapse into weighted DiGraph
    H = nx.DiGraph()
    for u, v, data in G.edges(data=True):
        edge_type = data.get("edge_type", "observed")
        if not H.has_edge(u, v):
            H.add_edge(u, v, weight=0, edge_type=edge_type,
                        src_success_count=0, src_failure_count=0, server_count=0)
        H[u][v]["weight"] += 1
        if edge_type == "src_endpoint":
            if data.get("reached", False):
                H[u][v]["src_success_count"] += 1
            else:
                H[u][v]["src_failure_count"] += 1
        elif edge_type == "server_endpoint":
            H[u][v]["server_count"] += 1

    for n, data in G.nodes(data=True):
        node_type = data.get("node_type", "observed")
        if not H.has_node(n):
            H.add_node(n, node_type=node_type)
        else:
            existing = H.nodes[n].get("node_type", "observed")
            if existing == "observed" and node_type in {"src_endpoint", "server_endpoint"}:
                H.nodes[n]["node_type"] = node_type
            elif existing == "src_endpoint" and node_type == "server_endpoint":
                H.nodes[n]["node_type"] = node_type

    # Attach the most-voted AS name to each node ("" when unknown, so the
    # attribute stays a string for GEXF export).
    for asn, votes in node_name_votes.items():
        if H.has_node(asn) and votes:
            H.nodes[asn]["as_name"] = votes.most_common(1)[0][0]
    for n in H.nodes():
        H.nodes[n].setdefault("as_name", "")

    return H, df


# ===========================================================================
# Per-Measurement Metrics
# ===========================================================================

def calculate_measurement_metrics(row, path_col="forward_updated_node_details"):
    """Compute path metrics for a single measurement row.

    Args:
        row: A DataFrame row (dict-like).
        path_col: Column name holding the node details array.

    Returns:
        dict of computed metrics.
    """
    node_details = row[path_col]
    hops = extract_hops(node_details)
    as_path = extract_as_path(node_details)
    ixps = extract_ixps(node_details)

    src_lat, src_lon = row.get("src_lat"), row.get("src_lon")
    dst_lat, dst_lon = row.get("dst_lat"), row.get("dst_lon")
    endpoint_gcd_km = haversine_km(src_lat, src_lon, dst_lat, dst_lon)

    geo_points = [(h["lat"], h["lon"]) for h in hops
                  if not is_nullish(h["lat"]) and not is_nullish(h["lon"])]
    observed_geo_distance_km = sum(
        haversine_km(a[0], a[1], b[0], b[1]) or 0
        for a, b in zip(geo_points[:-1], geo_points[1:])
    )

    ixp_hops = [h for h in hops if h["ixp"] is not None]
    first_ixp = ixp_hops[0] if ixp_hops else None

    as_hop_positions = {f"as_hop_{i+1}": asn for i, asn in enumerate(as_path)}

    metrics = {
        "measurement_id": row.get("id"),
        "path_col": path_col,
        "src_asn": normalize_asn(row.get("src_asn")),
        "src_asn_name": normalize_str(row.get("src_asn_name")),
        "src_city": normalize_str(row.get("src_city")),
        "dst_asn": normalize_asn(row.get("dst_asn")),
        "dst_site": normalize_str(row.get("dst_site")),
        "dst_city": normalize_str(row.get("dst_city")),
        "num_hops": len(hops),
        "num_as_hops": len(as_path),
        "num_as_edges": max(len(as_path) - 1, 0),
        "as_path": as_path,
        "crosses_ixp": len(ixps) > 0,
        "num_ixps": len(ixps),
        "ixps": ixps,
        "first_ixp": first_ixp["ixp"] if first_ixp else None,
        "first_ixp_distance_from_src_km": (
            haversine_km(src_lat, src_lon, first_ixp["lat"], first_ixp["lon"])
            if first_ixp else None
        ),
        "first_ixp_distance_from_dst_km": (
            haversine_km(dst_lat, dst_lon, first_ixp["lat"], first_ixp["lon"])
            if first_ixp else None
        ),
        "endpoint_gcd_km": endpoint_gcd_km,
        "observed_geo_distance_km": observed_geo_distance_km,
        "geo_stretch_vs_endpoint_gcd": (
            observed_geo_distance_km / endpoint_gcd_km
            if endpoint_gcd_km not in [None, 0] else None
        ),
        "min_rtt_ms": row.get("ndt_rtt"),
        "throughput_mbps": row.get("ndt_throughput"),
        "loss_rate": row.get("ndt_loss_rate"),
        "is_reaching_dst_asn": row.get("is_reaching_dst_asn"),
    }
    metrics.update(as_hop_positions)
    return metrics


def compute_all_metrics(df, directions=("forward", "reverse")):
    """Compute metrics for all rows in both forward and reverse directions.

    Args:
        df: Country-filtered DataFrame.
        directions: Tuple of direction names to compute.

    Returns:
        dict mapping direction name to a DataFrame of metrics.
    """
    col_map = {
        "forward": "forward_updated_node_details",
        "reverse": "reverse_updated_node_details",
    }
    results = {}
    for direction in directions:
        col = col_map[direction]
        metrics = [calculate_measurement_metrics(row, col) for _, row in df.iterrows()]
        results[direction] = pd.DataFrame(metrics)
    return results


def print_summary(df, country_code):
    """Print a summary of the dataset for a given country."""
    df = _prepare_country_df(df)
    df_valid = df[df["path_len_as_nodes"] >= 2]

    print(f"=== {country_code} Summary ===")
    print(f"  Total measurements: {len(df)}")
    print(f"  Valid traceroutes (>=2 AS nodes): {len(df_valid)}")
    print(f"  Average AS path length (nodes): {df_valid['path_len_as_nodes'].mean():.1f}")
    print(f"  Median AS path length (edges): {df_valid['path_len_as_edges'].median():.0f}")
    print(f"  Average IXP crossings: {df_valid['ixp_count'].mean():.2f}")
    print(f"  Measurements with >=1 IXP: {(df['ixp_count'] > 0).sum()}")


# ===========================================================================
# Server Performance Analysis
# ===========================================================================

def load_school_ips(csv_path):
    """Load school IP addresses from a CSV file.

    Args:
        csv_path: Path to CSV with an 'ip_address' column.

    Returns:
        Set of unique IP address strings, IPv4 and IPv6, normalised.
    """
    from giga_traceroute.school_ips import normalize_ip
    schools = pd.read_csv(csv_path)
    ips = (normalize_ip(ip) for ip in schools["ip_address"].dropna().unique())
    return {ip for ip in ips if ip is not None}


# NDT reports a missing MinRTT as uint32-max microseconds. 3,745 of 4.7M
# measurements (Feb-Sep 2026) carry exactly this value; the largest real RTT
# seen is ~16 s. Left in, it stretches every RTT axis to ~5,000,000 ms.
RTT_SENTINEL_MS = 4294967.295


def null_rtt_sentinel(df):
    """Replace the NDT MinRTT overflow sentinel in ``ndt_rtt`` with NaN."""
    if "ndt_rtt" not in df.columns:
        return df
    df = df.copy()
    df.loc[df["ndt_rtt"] >= RTT_SENTINEL_MS, "ndt_rtt"] = float("nan")
    return df


GIGA_CLIENT = "giga-meter"


def filter_school_measurements(df, school_ips):
    """Filter DataFrame to measurements from known school IPs.

    Args:
        df: NDT measurement DataFrame with 'client_ip' column.
        school_ips: Set of IP address strings.

    Returns:
        Filtered DataFrame (copy).
    """
    from giga_traceroute.school_ips import match_key
    keep = df["client_ip"].map(match_key).isin(school_ips)
    # A Giga Meter test is a school test even from an IP GIGA has not listed
    # (spec amendment 2026-11-09: registry IP OR giga-meter client).
    if "client_name" in df.columns:
        keep |= df["client_name"].eq(GIGA_CLIENT).fillna(False)
    return df[keep].copy()


def _agg_performance(group):
    """Aggregate performance metrics for a group of measurements."""
    return pd.Series({
        "n_measurements": len(group),
        "median_rtt_ms": group["ndt_rtt"].median(),
        "mean_rtt_ms": group["ndt_rtt"].mean(),
        "p25_rtt_ms": group["ndt_rtt"].quantile(0.25),
        "p75_rtt_ms": group["ndt_rtt"].quantile(0.75),
        "median_throughput_mbps": group["ndt_throughput"].median(),
        "mean_throughput_mbps": group["ndt_throughput"].mean(),
        "p25_throughput_mbps": group["ndt_throughput"].quantile(0.25),
        "p75_throughput_mbps": group["ndt_throughput"].quantile(0.75),
        "median_loss_rate": group["ndt_loss_rate"].median(),
        "mean_loss_rate": group["ndt_loss_rate"].mean(),
    })


def server_performance_by_ip(df, school_ips, min_measurements=2):
    """Compare server performance for each school IP that tested multiple servers.

    Args:
        df: NDT DataFrame (use the NDT-only query output or full HERMES output).
        school_ips: Set of school IP addresses.
        min_measurements: Minimum measurements per (client_ip, dst_site) pair.

    Returns:
        DataFrame with one row per (client_ip, dst_site) pair, containing
        aggregated performance metrics. Only includes IPs that reached at
        least 2 different servers.
    """
    schools = filter_school_measurements(df, school_ips)
    grouped = schools.groupby(["client_ip", "dst_site"]).apply(
        _agg_performance, include_groups=False
    ).reset_index()
    grouped = grouped[grouped["n_measurements"] >= min_measurements]

    # Keep only IPs that reached multiple servers
    ip_server_counts = grouped.groupby("client_ip")["dst_site"].nunique()
    multi_server_ips = ip_server_counts[ip_server_counts > 1].index
    result = grouped[grouped["client_ip"].isin(multi_server_ips)].copy()

    return result.sort_values(["client_ip", "median_rtt_ms"])


def server_performance_by_asn(df, school_ips=None, min_measurements=5):
    """Compare server performance for each source ASN.

    Args:
        df: NDT DataFrame.
        school_ips: Optional set of school IPs to filter to. If None, uses
                    all measurements in df.
        min_measurements: Minimum measurements per (src_asn, dst_site) pair.

    Returns:
        DataFrame with one row per (src_asn, src_asn_name, dst_site, dst_city)
        pair, containing aggregated performance metrics.
    """
    data = filter_school_measurements(df, school_ips) if school_ips else df.copy()
    grouped = data.groupby(["src_asn", "dst_site"]).apply(
        _agg_performance, include_groups=False
    ).reset_index()
    grouped = grouped[grouped["n_measurements"] >= min_measurements]

    # Enrich with ASN name and dst_city (majority vote)
    asn_names = data.groupby("src_asn")["src_asn_name"].agg(
        lambda x: x.dropna().value_counts().index[0] if len(x.dropna()) > 0 else None
    )
    dst_cities = data.groupby("dst_site")["dst_city"].agg(
        lambda x: x.dropna().value_counts().index[0] if len(x.dropna()) > 0 else None
    )
    grouped["src_asn_name"] = grouped["src_asn"].map(asn_names)
    grouped["dst_city"] = grouped["dst_site"].map(dst_cities)

    cols = ["src_asn", "src_asn_name", "dst_site", "dst_city"] + [
        c for c in grouped.columns
        if c not in ("src_asn", "src_asn_name", "dst_site", "dst_city")
    ]
    return grouped[cols].sort_values(["src_asn", "median_rtt_ms"])


def server_performance_summary(df, school_ips=None, min_measurements=5):
    """Global per-server performance summary across all sources.

    Args:
        df: NDT DataFrame.
        school_ips: Optional set of school IPs to filter to.
        min_measurements: Minimum measurements per server.

    Returns:
        DataFrame with one row per dst_site.
    """
    data = filter_school_measurements(df, school_ips) if school_ips else df.copy()
    grouped = data.groupby("dst_site").apply(
        _agg_performance, include_groups=False
    ).reset_index()
    grouped = grouped[grouped["n_measurements"] >= min_measurements]

    dst_cities = data.groupby("dst_site")["dst_city"].agg(
        lambda x: x.dropna().value_counts().index[0] if len(x.dropna()) > 0 else None
    )
    grouped["dst_city"] = grouped["dst_site"].map(dst_cities)

    cols = ["dst_site", "dst_city"] + [
        c for c in grouped.columns if c not in ("dst_site", "dst_city")
    ]
    return grouped[cols].sort_values("median_rtt_ms")


# ===========================================================================
# Server Performance Visualization
# ===========================================================================

def plot_server_comparison_by_asn(df, school_ips=None, metric="ndt_rtt",
                                  ylabel=None, title=None, min_measurements=10):
    """Box plots of a performance metric per server, faceted by source ASN.

    Args:
        df: NDT DataFrame.
        school_ips: Optional set of school IPs to filter to.
        metric: Column name to plot (ndt_rtt, ndt_throughput, ndt_loss_rate).
        ylabel: Y-axis label. Defaults to metric name.
        title: Plot title.
        min_measurements: Minimum measurements per (src_asn, dst_site) to include.

    Returns:
        plotly Figure.
    """
    import plotly.express as px

    data = filter_school_measurements(df, school_ips) if school_ips else df.copy()
    data = data.dropna(subset=[metric, "src_asn", "dst_site"])

    # Filter to (asn, server) pairs with enough data
    pair_counts = data.groupby(["src_asn", "dst_site"]).size()
    valid_pairs = pair_counts[pair_counts >= min_measurements].index
    data = data[data.set_index(["src_asn", "dst_site"]).index.isin(valid_pairs)].copy()

    if data.empty:
        print("No data after filtering. Try lowering min_measurements.")
        return None

    # Build ASN label
    asn_names = data.groupby("src_asn")["src_asn_name"].agg(
        lambda x: x.dropna().value_counts().index[0] if len(x.dropna()) > 0 else "Unknown"
    )
    data["asn_label"] = data["src_asn"].map(
        lambda a: f"AS{int(a)} ({asn_names.get(a, 'Unknown')})"
    )

    # Build server label with city
    dst_cities = data.groupby("dst_site")["dst_city"].agg(
        lambda x: x.dropna().value_counts().index[0] if len(x.dropna()) > 0 else ""
    )
    data["server_label"] = data["dst_site"].map(
        lambda s: f"{s} ({dst_cities.get(s, '')})"
    )

    ylabel = ylabel or metric
    title = title or f"{ylabel} by destination server (per source ASN)"

    fig = px.box(
        data, x="server_label", y=metric, color="server_label",
        facet_col="asn_label", facet_col_wrap=2,
        labels={metric: ylabel, "server_label": "Server"},
        title=title,
    )
    fig.update_layout(showlegend=False, height=300 * max(1, data["src_asn"].nunique() // 2))
    fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1]))
    return fig


def plot_server_comparison_by_ip(df, school_ips, metric="ndt_rtt",
                                  ylabel=None, title=None, top_n_ips=20):
    """Paired dot plot: for each school IP that hit multiple servers, show the
    metric value per server side-by-side.

    Args:
        df: NDT DataFrame.
        school_ips: Set of school IP addresses.
        metric: Column name to plot.
        ylabel: Y-axis label.
        title: Plot title.
        top_n_ips: Show the N IPs with most measurements.

    Returns:
        plotly Figure.
    """
    import plotly.express as px

    schools = filter_school_measurements(df, school_ips)
    schools = schools.dropna(subset=[metric])

    # IPs that reached multiple servers
    ip_servers = schools.groupby("client_ip")["dst_site"].nunique()
    multi_ips = ip_servers[ip_servers > 1].index

    data = schools[schools["client_ip"].isin(multi_ips)].copy()
    if data.empty:
        print("No IPs reached multiple servers.")
        return None

    # Pick top N by measurement count
    ip_counts = data["client_ip"].value_counts()
    top_ips = ip_counts.head(top_n_ips).index
    data = data[data["client_ip"].isin(top_ips)]

    # Median per (ip, server)
    medians = data.groupby(["client_ip", "dst_site"])[metric].median().reset_index()

    dst_cities = data.groupby("dst_site")["dst_city"].agg(
        lambda x: x.dropna().value_counts().index[0] if len(x.dropna()) > 0 else ""
    )
    medians["server_label"] = medians["dst_site"].map(
        lambda s: f"{s} ({dst_cities.get(s, '')})"
    )

    ylabel = ylabel or metric
    title = title or f"{ylabel} per school IP across servers"

    fig = px.strip(
        medians, x="server_label", y=metric, hover_data=["client_ip"],
        color="server_label",
        labels={metric: ylabel, "server_label": "Server"},
        title=title,
    )
    # Add lines connecting the same IP across servers
    for ip in medians["client_ip"].unique():
        ip_data = medians[medians["client_ip"] == ip].sort_values("server_label")
        if len(ip_data) > 1:
            fig.add_scatter(
                x=ip_data["server_label"], y=ip_data[metric],
                mode="lines", line=dict(color="gray", width=0.5),
                opacity=0.3, showlegend=False, hoverinfo="skip",
            )

    fig.update_layout(showlegend=False)
    return fig


def plot_rtt_vs_throughput_by_server(df, school_ips=None, min_measurements=5):
    """Scatter plot of median RTT vs median throughput, colored by server.

    Each point is a (src_asn, dst_site) pair.

    Args:
        df: NDT DataFrame.
        school_ips: Optional set of school IPs to filter to.
        min_measurements: Minimum measurements per pair.

    Returns:
        plotly Figure.
    """
    import plotly.express as px

    perf = server_performance_by_asn(df, school_ips, min_measurements)
    if perf.empty:
        print("No data.")
        return None

    perf["asn_label"] = perf.apply(
        lambda r: f"AS{int(r['src_asn'])} ({r['src_asn_name']})" if pd.notna(r["src_asn_name"])
        else f"AS{int(r['src_asn'])}", axis=1
    )
    perf["server_label"] = perf.apply(
        lambda r: f"{r['dst_site']} ({r['dst_city']})" if pd.notna(r["dst_city"])
        else r["dst_site"], axis=1
    )

    fig = px.scatter(
        perf, x="median_rtt_ms", y="median_throughput_mbps",
        color="server_label", size="n_measurements",
        hover_data=["asn_label", "n_measurements"],
        labels={
            "median_rtt_ms": "Median RTT (ms)",
            "median_throughput_mbps": "Median Throughput (Mbps)",
            "server_label": "Server",
        },
        title="RTT vs Throughput by destination server (each dot = src_asn × server)",
    )
    return fig


def print_server_performance_report(df, school_ips=None, country_code="MN"):
    """Print a concise text report of per-server performance.

    Args:
        df: NDT DataFrame.
        school_ips: Optional set of school IPs.
        country_code: Country code for filtering (applied if df has src_country).
    """
    if "src_country" in df.columns and country_code:
        df = df[df["src_country"] == country_code]

    data = filter_school_measurements(df, school_ips) if school_ips else df

    print(f"=== Server Performance Report ({country_code}) ===")
    print(f"  Total measurements: {len(data)}")
    print(f"  Unique school IPs: {data['client_ip'].nunique()}")
    print(f"  Unique servers: {data['dst_site'].nunique()}")
    print()

    # Per-server summary
    summary = server_performance_summary(df, school_ips, min_measurements=3)
    print("--- Per-Server Summary ---")
    for _, row in summary.iterrows():
        print(f"  {row['dst_site']:15s} ({str(row.get('dst_city','')):15s}): "
              f"n={int(row['n_measurements']):5d}  "
              f"RTT={row['median_rtt_ms']:7.1f}ms  "
              f"Tput={row['median_throughput_mbps']:7.1f}Mbps  "
              f"Loss={row['median_loss_rate']:.4f}")
    print()

    # Per-ASN breakdown for top ASNs
    asn_perf = server_performance_by_asn(df, school_ips, min_measurements=5)
    if not asn_perf.empty:
        print("--- Per-ASN × Server Breakdown (n≥5) ---")
        for _, row in asn_perf.iterrows():
            asn_str = f"AS{int(row['src_asn'])}"
            name = row.get("src_asn_name", "")
            print(f"  {asn_str:8s} ({str(name):20s}) → {row['dst_site']:15s}: "
                  f"n={int(row['n_measurements']):4d}  "
                  f"RTT={row['median_rtt_ms']:7.1f}ms  "
                  f"Tput={row['median_throughput_mbps']:7.1f}Mbps")
