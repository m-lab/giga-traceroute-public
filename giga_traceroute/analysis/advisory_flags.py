"""Advisory flags for circuitous / suboptimal traceroute paths.

For each measurement we compute a geographic detour ratio and absolute extra
distance and, conservatively, flag the clear outliers. This is advisory only:
it writes a CSV of measurement IDs with diagnostics and never removes anything
from the dataset. GIGA may optionally exclude these IDs from their own stats.
"""
from __future__ import annotations

import csv
import os

import numpy as np

from giga_traceroute.core import extract_hops, haversine_km
from giga_traceroute.analysis.path_quality import anchored_path_km, _valid_coord
from giga_traceroute.result_keys import NON_PERIOD_KEYS

DEFAULTS = {
    "detour_extreme": 4.0,
    "detour_floor": 2.5,
    "min_extra_km": 1000.0,
    "min_gc_km": 50.0,
    "outlier_k": 1.5,
    "corridor_excess_km": 1000.0,
    "min_route_n": 8,
}


def _params(cfg) -> dict:
    """Merge a config's optional ``advisory`` overrides over the defaults."""
    return {**DEFAULTS, **(getattr(cfg, "advisory", None) or {})}


def detour_metrics(row) -> dict | None:
    """gc_km, path_km, extra_km and ratio for one measurement (or None)."""
    if not (_valid_coord(row.get("src_lat"), row.get("src_lon"))
            and _valid_coord(row.get("dst_lat"), row.get("dst_lon"))):
        return None
    gc = haversine_km(row["src_lat"], row["src_lon"], row["dst_lat"], row["dst_lon"])
    path = anchored_path_km(row)
    if gc is None or gc <= 0 or path is None or not np.isfinite(path):
        return None
    return {"gc_km": gc, "path_km": path, "extra_km": path - gc, "ratio": path / gc}


def unexpected_transit_countries(row, gc_km, src_cc, dst_cc, corridor_excess_km) -> list:
    """Hop countries that sit well off the src->dst corridor.

    A hop counts as an unexpected distant transit when routing
    src -> hop -> dst is at least ``corridor_excess_km`` longer than the direct
    great circle, and the hop's country differs from both endpoints.
    """
    slat, slon = row.get("src_lat"), row.get("src_lon")
    dlat, dlon = row.get("dst_lat"), row.get("dst_lon")
    out = []
    for h in extract_hops(row.get("forward_updated_node_details")):
        cc = h.get("cc")
        if not cc or cc == src_cc or cc == dst_cc:
            continue
        if not _valid_coord(h.get("lat"), h.get("lon")):
            continue
        via = (haversine_km(slat, slon, h["lat"], h["lon"])
               + haversine_km(h["lat"], h["lon"], dlat, dlon))
        if via is not None and (via - gc_km) >= corridor_excess_km and cc not in out:
            out.append(cc)
    return out


def _outlier_threshold(ratios, k, min_n) -> float:
    """median + k * IQR over the ratios (inf if fewer than ``min_n``)."""
    if len(ratios) < min_n:
        return float("inf")
    arr = np.asarray(ratios, dtype=float)
    q1, med, q3 = np.percentile(arr, [25, 50, 75])
    return float(med + k * (q3 - q1))


def _route_thresholds(considered, k, min_n) -> dict:
    """Per-destination (``dst_site``) outlier thresholds over detour ratios.

    A measurement's detour is only unusual relative to *other paths reaching the
    same server*: a route that is uniformly circuitous (e.g. every path to a
    neighbouring-country server tromboning through a distant hub) has a high
    baseline, so none of its measurements is an outlier. Routes with fewer than
    ``min_n`` measurements get no baseline (``inf``) and fall back to the
    absolute rule below.
    """
    by_site: dict = {}
    for row, m in considered:
        by_site.setdefault(row.get("dst_site"), []).append(m["ratio"])
    return {site: _outlier_threshold(r, k, min_n) for site, r in by_site.items()}


def _fmt(x):
    return f"{x:,.0f}"


def flag_period(schools, params) -> list:
    """Return advisory row dicts for the circuitous measurements in a period.

    Two tiers, both requiring a large absolute excursion (``min_extra_km``):
    - route-outlier: ρ strictly exceeds the per-server median+k·IQR baseline and
      the path has unexpected distant transit — the conservative, primary tier;
    - extreme (fallback): ρ ≥ ``detour_extreme`` on a route with too few peers to
      establish a baseline.
    """
    considered = []  # (row, metrics)
    for _, row in schools.iterrows():
        m = detour_metrics(row)
        if m is None or m["gc_km"] < params["min_gc_km"]:
            continue
        considered.append((row, m))

    thresholds = _route_thresholds(considered, params["outlier_k"],
                                   params["min_route_n"])
    flagged = []
    for row, m in considered:
        ratio, extra = m["ratio"], m["extra_km"]
        if extra < params["min_extra_km"] or ratio < params["detour_floor"]:
            continue
        route_thr = thresholds.get(row.get("dst_site"), float("inf"))
        reason = None
        ut = unexpected_transit_countries(
            row, m["gc_km"], row.get("src_country"), row.get("dst_country"),
            params["corridor_excess_km"])
        if np.isfinite(route_thr):
            # Enough peers on this route: flag only genuine outliers with a
            # corroborating distant transit; uniformly-bad routes flag nothing.
            if ratio > route_thr and ut:
                reason = (f"route-outlier detour ρ={ratio:.1f} "
                          f"(dst {row.get('dst_site')} median+{params['outlier_k']}·IQR"
                          f"={route_thr:.1f}), +{_fmt(extra)} km via distant "
                          f"transit: [{', '.join(ut)}]")
        elif ratio >= params["detour_extreme"]:
            # Too few peers to form a baseline: fall back to the absolute rule.
            reason = f"extreme detour ρ={ratio:.1f}, +{_fmt(extra)} km"
        if not reason:
            continue

        hops = extract_hops(row.get("forward_updated_node_details"))
        countries = list(dict.fromkeys(h["cc"] for h in hops if h.get("cc")))
        asns = list(dict.fromkeys(f"AS{h['asn']}" for h in hops if h.get("asn")))
        flagged.append({
            "measurement_id": row.get("id"),
            "src_country": row.get("src_country"),
            "src_asn": row.get("src_asn"),
            "src_asn_name": row.get("src_asn_name"),
            "dst_site": row.get("dst_site"),
            "dst_city": row.get("dst_city"),
            "dst_country": row.get("dst_country"),
            "n_hops": len(hops),
            "gc_km": round(m["gc_km"], 1),
            "path_km": round(m["path_km"], 1),
            "extra_km": round(extra, 1),
            "detour_ratio": round(ratio, 2),
            "path_countries": ",".join(countries),
            "path_asns": ",".join(asns),
            "unexpected_transit_countries": ",".join(ut),
            "ndt_rtt_ms": row.get("ndt_rtt"),
            "flag_reason": reason,
        })
    return flagged


def run(cfg, schools, period_label) -> dict:
    """Per-period entry point. Returns flagged rows tagged with the period."""
    params = _params(cfg)
    flagged = flag_period(schools, params)
    for f in flagged:
        f["period"] = period_label
    print(f"\n  Advisory flags ({period_label}): {len(flagged):,} circuitous "
          f"of {len(schools):,} measurements")
    return {"flagged": flagged, "n_flagged": len(flagged), "n_considered": len(schools)}


CSV_COLUMNS = [
    "measurement_id", "period", "src_country", "src_asn", "src_asn_name",
    "dst_site", "dst_city", "dst_country", "n_hops", "gc_km", "path_km",
    "extra_km", "detour_ratio", "path_countries", "path_asns",
    "unexpected_transit_countries", "ndt_rtt_ms", "flag_reason",
]


def write_csv(cfg, all_results) -> str:
    """Write one combined advisory CSV for the country. Returns the path."""
    rows = []
    for key, res in all_results.items():
        if key in NON_PERIOD_KEYS or not isinstance(res, dict):
            continue
        adv = res.get("advisory_flags")
        if adv:
            rows.extend(adv.get("flagged", []))
    os.makedirs(cfg.results_dir, exist_ok=True)
    path = os.path.join(cfg.results_dir, f"{cfg.file_prefix}_advisory_flags.csv")
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    return path
