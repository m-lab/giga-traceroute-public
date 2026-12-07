"""Select a few notable example traceroutes per period, as structured data.

Mirrors the selection in ``scripts/interesting_paths.py`` (longest path,
worst loss, RTT extremes, best throughput) but returns JSON-friendly dicts —
hop list, AS path, country path, IXPs, summary metrics — for rendering in the
study viewer. The heavy nested ``forward_updated_node_details`` column is only
materialized for the handful of selected rows, never the whole table.
"""
from __future__ import annotations

from giga_traceroute.core import iter_nodes

LIGHT_COLS = [
    "id", "partition_date", "client_ip", "src_asn", "src_asn_name",
    "dst_site", "dst_city", "dst_country", "dst_asn", "ndt_rtt", "ndt_throughput",
    "ndt_loss_rate", "forward_distance", "is_reaching_dst_asn",
]

# RTT at/above this (ms) is a sentinel/error (e.g. uint32 max), not a real path.
MAX_VALID_RTT_MS = 5000

# A round trip cannot beat light in vacuum: ~0.00667 ms per km of one-way path
# distance (2 * dist / c). An RTT below this for the measured distance is
# physically impossible — usually inflated hop geolocation — and looks wrong as
# an example, so such measurements are excluded.
MIN_MS_PER_KM = 2000.0 / 299_792.458


def _i(v):
    return None if v is None else int(v)


def _f(v):
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return None if f != f else f  # drop NaN


# A hop's cumulative distance from the trace origin can't be covered faster
# than light either; allow a little slack for geolocation/rounding noise before
# calling a hop impossible.
_SPEED_SLACK = 1.05


def _feasible_light(df):
    """Rows whose end-to-end RTT is physically possible for the path distance."""
    v = df[df["forward_distance"].notna() & df["ndt_rtt"].notna()].copy()
    v = v[v["ndt_rtt"] < MAX_VALID_RTT_MS]
    v = v[v["ndt_rtt"] >= v["forward_distance"] * MIN_MS_PER_KM]
    return v


def hops_feasible(nodes):
    """True if no hop is faster than light for its cumulative distance.

    ``cumulative_distance_km`` and ``rtts`` are both measured from the trace
    origin, so a hop is impossible when its RTT can't cover the round trip over
    that cumulative distance at light speed. Hops without both values are
    skipped (can't judge). This vets the whole path, not just its endpoint.
    """
    for n in nodes:
        rtt = n.get("rtts")
        cd = n.get("cumulative_distance_km")
        if rtt is None or cd is None or rtt <= 0 or cd <= 0:
            continue
        if rtt < cd * MIN_MS_PER_KM / _SPEED_SLACK:
            return False
    return True


def pick_interesting(df, max_paths=5):
    """Return up to ``max_paths`` (reason, id) tuples for notable measurements."""
    picks = []
    # Every example must carry a real, physically feasible latency, else the
    # path (e.g. a huge distance with an impossibly low RTT) looks wrong.
    valid = _feasible_light(df)

    def top(col, reason, ascending=False):
        f = valid[valid[col].notna()]
        if f.empty:
            return
        row = f.sort_values(col, ascending=ascending).iloc[0]
        picks.append((reason.format(v=row[col], asn=int(row["src_asn"]),
                                    dst=row["dst_site"]), row["id"]))

    top("forward_distance", "Longest geographic path ({v:,.0f} km, AS{asn} → {dst})")
    top("ndt_loss_rate", "Highest packet loss ({v:.1%}, AS{asn} → {dst})")
    top("ndt_rtt", "Highest RTT ({v:,.0f} ms, AS{asn} → {dst})")
    top("ndt_throughput", "Highest throughput ({v:,.0f} Mbps, AS{asn} → {dst})")
    top("ndt_rtt", "Lowest RTT ({v:.1f} ms, AS{asn} → {dst})", ascending=True)

    # One typical (median-RTT) path per major source ASN, for diversity.
    for asn in df["src_asn"].value_counts().head(4).index:
        sub = valid[valid["src_asn"] == asn]
        if sub.empty:
            continue
        s = sub.sort_values("ndt_rtt")
        row = s.iloc[len(s) // 2]
        name = (row["src_asn_name"] or "")[:40]
        picks.append((f"Typical path for AS{int(asn)} ({name})", row["id"]))

    seen, out = set(), []
    for reason, _id in picks:
        if _id in seen:
            continue
        seen.add(_id)
        out.append((reason, _id))
        if len(out) >= max_paths:
            break
    return out


def _hops_and_paths(row):
    """Structured hops plus deduped AS path, country path and IXP list."""
    nodes = [n for n in iter_nodes(row.get("forward_updated_node_details"))
             if isinstance(n, dict)]
    nodes.sort(key=lambda n: n.get("ttl", 999))

    hops, as_path, cc_path, ixps = [], [], [], []
    prev_asn = prev_cc = None
    for n in nodes:
        asn = n.get("associated_asn")
        asn = int(asn) if asn is not None else None
        cc = (n.get("cc") or "").upper() or None
        ixp_raw = n.get("associated_ixp")
        ixp = "" if ixp_raw is None or str(ixp_raw).strip() in ("", "None", "nan") \
            else str(ixp_raw).strip()
        org = n.get("associated_peeringdb_name") or n.get("associated_org") or ""
        place = n.get("place") or ""
        city = place.split("-")[0] if place else ""
        rtts = n.get("rtts")
        rtt = float(rtts) if (rtts is not None and rtts >= 0) else None

        change = ""
        if ixp:
            change = "ixp"
        elif asn is not None and prev_asn is not None and asn != prev_asn:
            change = "as"
        elif cc and prev_cc and cc != prev_cc:
            change = "country"

        hops.append({
            "ttl": n.get("ttl"),
            "ip": n.get("addr") or "*",
            "asn": asn,
            "org": org,
            "ixp": ixp,
            "country": cc or "",
            "city": city,
            "rtt": rtt,
            "change": change,
        })
        if asn is not None and (not as_path or as_path[-1] != asn):
            as_path.append(asn)
        if cc and (not cc_path or cc_path[-1] != cc):
            cc_path.append(cc)
        if ixp and ixp not in ixps:
            ixps.append(ixp)
        if asn is not None:
            prev_asn = asn
        if cc:
            prev_cc = cc
    return hops, as_path, cc_path, ixps


def path_record(reason, row):
    """A single JSON-friendly interesting-path record."""
    hops, as_path, cc_path, ixps = _hops_and_paths(row)
    # Whether the trace reached the destination ASN. None = unknown (don't claim
    # either way); False = the trace ended before the destination network.
    reached_raw = row.get("is_reaching_dst_asn")
    if reached_raw is None or (isinstance(reached_raw, float) and reached_raw != reached_raw):
        reached = None
    else:
        reached = bool(reached_raw)
    return {
        "reason": reason,
        "id": row.get("id"),
        "date": str(row.get("partition_date")),
        "src_asn": _i(row.get("src_asn")),
        "src_asn_name": row.get("src_asn_name") or "",
        "dst_site": row.get("dst_site"),
        "dst_city": row.get("dst_city"),
        "dst_country": row.get("dst_country"),
        "dst_asn": _i(row.get("dst_asn")),
        "reached_dst": reached,
        "ndt_rtt_ms": _f(row.get("ndt_rtt")),
        "ndt_throughput_mbps": _f(row.get("ndt_throughput")),
        "ndt_loss_rate": _f(row.get("ndt_loss_rate")),
        "distance_km": _f(row.get("forward_distance")),
        "hops": hops,
        "as_path": as_path,
        "country_path": cc_path,
        "ixps": ixps,
    }


# How many top candidates per metric to fetch hop detail for, so per-hop
# feasibility can skip impossible paths and still fill the final few examples.
_POOL_PER_METRIC = 30


def _candidate_pool(valid, k):
    """Ids of the top-k feasible-latency candidates for each selection metric."""
    ids = set()
    for col, ascending in [("forward_distance", False), ("ndt_loss_rate", False),
                           ("ndt_rtt", False), ("ndt_rtt", True),
                           ("ndt_throughput", False)]:
        sub = valid[valid[col].notna()].sort_values(col, ascending=ascending).head(k)
        ids.update(sub["id"].tolist())
    for asn in valid["src_asn"].value_counts().head(4).index:
        sub = valid[valid["src_asn"] == asn].sort_values("ndt_rtt")
        if len(sub):
            ids.add(sub.iloc[len(sub) // 2]["id"])
    return list(ids)


def select_from_parquet(path, max_paths=5, client_ips=None):
    """Pick and structure up to ``max_paths`` interesting paths from a parquet.

    Memory-safe: light scalar columns choose end-to-end-feasible candidates,
    then the heavy hop column is read only for a bounded candidate pool. Every
    hop of a candidate is checked for geographic feasibility (see
    ``hops_feasible``); paths with an impossible hop are dropped, and the final
    examples are picked from what survives. ``client_ips`` restricts selection
    to the study's school IPs.
    """
    import db_dtypes  # noqa: F401  (registers 'dbdate' for reading)
    import pyarrow.parquet as pq

    light = pq.read_table(path, columns=LIGHT_COLS).to_pandas()
    if client_ips is not None:
        light = light[light["client_ip"].isin(client_ips)]
    valid = _feasible_light(light)
    if valid.empty:
        return []

    pool = _candidate_pool(valid, _POOL_PER_METRIC)
    if not pool:
        return []
    heavy = pq.read_table(
        path,
        columns=LIGHT_COLS + ["forward_updated_node_details"],
        filters=[("id", "in", pool)],
    ).to_pandas()

    # A measurement id can appear as several rows (differing geolocation of the
    # same trace). Feasibility and the rendered row must come from the SAME row,
    # so keep one representative per id, preferring a feasible one.
    by_id, feasible = {}, set()
    for _, r in heavy.iterrows():
        rid = r["id"]
        ok = hops_feasible(iter_nodes(r["forward_updated_node_details"]))
        if rid not in by_id:
            by_id[rid] = r  # first-seen fallback
        if ok and rid not in feasible:
            by_id[rid] = r  # upgrade to a feasible representative
            feasible.add(rid)

    picks = pick_interesting(valid[valid["id"].isin(feasible)], max_paths)
    out = []
    for reason, pid in picks:
        row = by_id.get(pid)
        if row is not None:
            out.append(path_record(reason, row))
    return out
