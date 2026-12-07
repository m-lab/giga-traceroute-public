"""
Surface specific, interesting example traceroutes from a GIGA parquet cache.

Picks extreme/notable measurements by light scalar metrics (loss, RTT,
geographic distance, per-ASN diversity), then loads the heavy hop detail
for only those few rows and pretty-prints each as a hop-by-hop table with
AS path, country path, and IXP crossings.

Memory-safe: the full nested ``forward_updated_node_details`` column is only
materialized for the handful of selected rows, never the whole table.

Usage:
    GIGA_PARQUET=cache/giga_UZ_may2026.parquet python scripts/interesting_paths.py
    GIGA_PARQUET=cache/giga_UZ_may2026.parquet python scripts/interesting_paths.py --dns
"""

import os
import argparse

import db_dtypes  # noqa: F401  (registers the 'dbdate' dtype for reading)
import pyarrow.parquet as pq

from giga_traceroute.analysis.print_traceroute import format_traceroute

PARQUET = os.environ.get("GIGA_PARQUET", "output/cache/giga_UZ_may2026.parquet")

LIGHT_COLS = [
    "id", "partition_date", "client_ip", "src_asn", "src_asn_name",
    "dst_site", "dst_city", "dst_country", "ndt_rtt", "ndt_throughput",
    "ndt_loss_rate", "forward_distance",
]


# RTT values at/above this (ms) are measurement errors / sentinels
# (e.g. 4294967.295 = uint32 max), not real round-trip times.
MAX_VALID_RTT_MS = 5000


def pick_interesting(df):
    """Return a list of (reason, id) tuples for notable measurements."""
    picks = []

    valid = df[df["forward_distance"].notna()].copy()
    # Drop obvious RTT errors so extremes reflect real paths.
    valid = valid[(valid["ndt_rtt"].isna()) | (valid["ndt_rtt"] < MAX_VALID_RTT_MS)]

    def top(frame, col, reason, ascending=False):
        f = frame[frame[col].notna()]
        if f.empty:
            return
        row = f.sort_values(col, ascending=ascending).iloc[0]
        picks.append((reason.format(v=row[col], asn=int(row["src_asn"]),
                                    dst=row["dst_site"]), row["id"]))

    top(valid, "forward_distance",
        "Longest geographic path ({v:.0f} km, AS{asn} -> {dst})")
    top(valid, "ndt_loss_rate",
        "Highest packet loss ({v:.3f}, AS{asn} -> {dst})")
    top(valid, "ndt_rtt",
        "Highest RTT ({v:.0f} ms, AS{asn} -> {dst})")
    top(valid, "ndt_rtt",
        "Lowest RTT ({v:.1f} ms, AS{asn} -> {dst})", ascending=True)
    top(valid, "ndt_throughput",
        "Highest throughput ({v:.0f} Mbps, AS{asn} -> {dst})")

    # One typical example per major source ASN, for path diversity.
    for asn in df["src_asn"].value_counts().head(4).index:
        sub = valid[valid["src_asn"] == asn]
        if sub.empty:
            continue
        # median-RTT row for this ASN = a "typical" path
        s = sub.sort_values("ndt_rtt")
        row = s.iloc[len(s) // 2]
        name = (row["src_asn_name"] or "")[:30]
        picks.append((f"Typical path for AS{int(asn)} ({name})", row["id"]))

    # De-duplicate by id, keep first reason.
    seen, out = set(), []
    for reason, _id in picks:
        if _id in seen:
            continue
        seen.add(_id)
        out.append((reason, _id))
    return out


def main():
    ap = argparse.ArgumentParser(description="Print interesting example traceroutes")
    ap.add_argument("--dns", action="store_true", help="Resolve rDNS (slower)")
    args = ap.parse_args()

    print(f"Reading light columns from {PARQUET} ...")
    df = pq.read_table(PARQUET, columns=LIGHT_COLS).to_pandas()
    print(f"  {len(df):,} measurements\n")

    picks = pick_interesting(df)
    ids = [pid for _, pid in picks]
    print(f"Selected {len(ids)} interesting measurements; loading hop detail...\n")

    heavy = pq.read_table(
        PARQUET,
        columns=LIGHT_COLS + ["forward_updated_node_details"],
        filters=[("id", "in", ids)],
    ).to_pandas()
    by_id = {r["id"]: r for _, r in heavy.iterrows()}

    for reason, pid in picks:
        row = by_id.get(pid)
        if row is None:
            continue
        print(f"\n########## {reason} ##########")
        print(format_traceroute(row, resolve_dns=args.dns))


if __name__ == "__main__":
    main()
