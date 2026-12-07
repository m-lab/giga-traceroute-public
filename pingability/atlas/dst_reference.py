"""Which M-Lab server each country's Giga Meter tests actually reached.

The far arm of the 2x2 has to sit near where M-Lab measured from, or the
vantage contrast is meaningless. That server is in the data (``dst_site``,
``dst_lat``, ``dst_lon``, and -- critically -- ``dst_country``), so it is
read from there rather than from the ``servers:`` block in
case_studies/*/config.yaml, which is hand-maintained and empty for Kenya
among others.

``dst_country`` (exposed as ``DstReference.server_country``) is what the far
arm's probe pool must be drawn from. Drawing it from the target's own
country's pool instead (``probe_pools[t.country]``, the same pool the near
arm uses) makes "far" mean "closest target-country probe to the server's
coordinates" -- still a probe in the target's own country, not a foreign
one -- which collapses the vantage contrast this whole study exists to
measure.

This is a separate, narrow query rather than a widening of
``pingability.query``: that one is a deliberate full scan kept cheap by
its column list, and the monthly pipeline should not get more expensive to
serve this.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

TABLE = "mlab-collaboration.hermes_union.giga_meter_measurements"
BILLING_PROJECT = "mlab-collaboration"

_SQL = """
-- Modal M-Lab server per country for one month. Scalar columns only: the
-- two RECORD columns with hop details are almost all of this table's bytes.
-- Location fields (city/lat/lon) *and* dst_country are kept together via
-- STRUCT to ensure all four come from the same row -- dst_country is the
-- server's own country (used to pick the far arm's probe pool), and it
-- must not silently pair with a city/lat/lon aggregated from a different
-- row. Assumes a site maps to one physical location.
SELECT
  src_country, dst_site,
  (ARRAY_AGG(STRUCT(dst_city, dst_lat, dst_lon, dst_country)
     ORDER BY dst_city, dst_lat, dst_lon LIMIT 1)[OFFSET(0)]).dst_city AS dst_city,
  (ARRAY_AGG(STRUCT(dst_city, dst_lat, dst_lon, dst_country)
     ORDER BY dst_city, dst_lat, dst_lon LIMIT 1)[OFFSET(0)]).dst_lat AS dst_lat,
  (ARRAY_AGG(STRUCT(dst_city, dst_lat, dst_lon, dst_country)
     ORDER BY dst_city, dst_lat, dst_lon LIMIT 1)[OFFSET(0)]).dst_lon AS dst_lon,
  (ARRAY_AGG(STRUCT(dst_city, dst_lat, dst_lon, dst_country)
     ORDER BY dst_city, dst_lat, dst_lon LIMIT 1)[OFFSET(0)]).dst_country AS dst_country,
  COUNT(*) AS n
FROM `{table}`
WHERE src_country IN ({countries})
  AND DATE_TRUNC(DATE(window_start), MONTH) = DATE('{month}')
  AND dst_site IS NOT NULL
GROUP BY src_country, dst_site
ORDER BY src_country, n DESC, dst_site
"""


@dataclass(frozen=True)
class DstReference:
    country: str
    site: str
    city: str
    lat: float
    lon: float
    share: float
    #: The M-Lab server's own country -- NOT src_country (which is the
    #: source/target country and is what ``country`` above already holds).
    #: This is what the far arm's probe pool must be drawn from: probes
    #: near where M-Lab actually measured from, not probes in the target's
    #: own country that merely happen to sit close to those coordinates.
    server_country: str


def build_sql(countries, month) -> str:
    quoted = ", ".join(f"'{c}'" for c in countries)
    return _SQL.format(table=TABLE, countries=quoted,
                       month=pd.Timestamp(month).date())


def dry_run_bytes(sql: str, billing_project: str | None = None) -> int:
    """Bytes this query would scan. Always call before fetching — this table
    is 24.5 GiB and the billing project is shared.

    ``billing_project`` overrides where the job is billed. It matters
    because identity and billing are separable here: reading
    ``mlab-collaboration``'s table does not require creating jobs *in* that
    project, and an identity that lacks ``bigquery.jobs.create`` there can
    still run this by billing a project it does own.
    """
    from google.cloud import bigquery

    client = bigquery.Client(project=billing_project or BILLING_PROJECT)
    job = client.query(sql, job_config=bigquery.QueryJobConfig(dry_run=True))
    return job.total_bytes_processed


def references_from_frame(df: pd.DataFrame) -> list[DstReference]:
    """Modal site per country, with the share of that country's tests it
    carried. Deterministic on ties: when two sites have equal count, the one
    that sorts first by name wins. A low share means the far arm represents
    that country poorly and the comparison should flag it.

    ``server_country`` (from the frame's ``dst_country``) travels with the
    modal site, unmodified by the tie-break -- it is a property of the same
    row the city/lat/lon came from, not a separately-chosen value."""
    out = []
    for cc, sub in df.groupby("src_country"):
        total = sub["n"].sum()
        if total == 0:
            continue
        # Sort deterministically: descending count, then ascending site name.
        # This ensures reproducible results when sites tie on count.
        sorted_sub = sub.sort_values(by=["n", "dst_site"],
                                      ascending=[False, True])
        top = sorted_sub.iloc[0]
        out.append(DstReference(
            country=cc, site=top["dst_site"], city=top["dst_city"],
            lat=float(top["dst_lat"]), lon=float(top["dst_lon"]),
            share=float(top["n"]) / float(total),
            server_country=top["dst_country"]))
    return sorted(out, key=lambda r: r.country)


def fetch_references(countries, month, cache: Path, refresh: bool = False,
                     billing_project: str | None = None) -> list[DstReference]:
    """Cached fetch. Prints the dry-run estimate before spending anything."""
    cache = Path(cache)
    if cache.exists() and not refresh:
        return references_from_frame(pd.read_parquet(cache))
    from google.cloud import bigquery

    project = billing_project or BILLING_PROJECT
    sql = build_sql(countries, month)
    gib = dry_run_bytes(sql, project) / 2**30
    print(f"[dst_reference] dry run: {gib:.2f} GiB, billed to {project}")
    df = bigquery.Client(project=project).query(sql).to_dataframe()
    cache.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(cache, index=False)
    return references_from_frame(df)
