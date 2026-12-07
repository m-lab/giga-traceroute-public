"""
Path Quality Analysis
======================
Measures path stability (AS path changes per school), geographic detour
ratio, reachability (is_reaching_dst_asn), and reverse path asymmetry.
"""

import os
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter

from giga_traceroute.core import (
    extract_as_path, extract_hops, iter_nodes,
    normalize_asn, haversine_km,
)
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json


def _valid_coord(lat, lon):
    return (lat is not None and lon is not None
            and not (lat == 0 and lon == 0))


def anchored_path_km(row):
    """Geographic length of the polyline server -> geolocated hops -> school.

    Anchoring both ends at the same points the great-circle uses (dst server
    and src school) means, by the triangle inequality, the polyline is always
    at least as long as the great-circle distance — so the detour ratio is
    always >= 1. Returns NaN if either endpoint lacks coordinates.
    """
    if not (_valid_coord(row.get("dst_lat"), row.get("dst_lon"))
            and _valid_coord(row.get("src_lat"), row.get("src_lon"))):
        return np.nan
    pts = [(row["dst_lat"], row["dst_lon"])]
    for h in extract_hops(row["forward_updated_node_details"]):
        if _valid_coord(h.get("lat"), h.get("lon")):
            pts.append((h["lat"], h["lon"]))
    pts.append((row["src_lat"], row["src_lon"]))
    total = 0.0
    for (la, lo), (lb, lob) in zip(pts[:-1], pts[1:]):
        d = haversine_km(la, lo, lb, lob)
        if d is not None:
            total += d
    return total


def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str = "") -> dict:
    out_dir = cfg.plot_dir(period_label, "path_quality")
    title_prefix = f"{cfg.country_name} Schools"

    schools = schools.copy()

    results = {}

    # ══════════════════════════════════════════════════════════════
    # 1. Reachability
    # ══════════════════════════════════════════════════════════════
    print(f"\n=== Path Quality ({period_label}) ===")

    if "is_reaching_dst_asn" in schools.columns:
        schools["reached"] = schools["is_reaching_dst_asn"].fillna(False).astype(bool)
        total = len(schools)
        reached = schools["reached"].sum()
        reach_rate = reached / total if total > 0 else 0
        print(f"\n  Reachability: {reached:,} / {total:,} ({reach_rate:.1%})")

        # By server
        reach_by_server = schools.groupby("dst_site").agg(
            n=("reached", "count"),
            n_reached=("reached", "sum"),
        ).reset_index()
        reach_by_server["rate"] = reach_by_server["n_reached"] / reach_by_server["n"]
        print(f"  By server:")
        for _, row in reach_by_server.iterrows():
            city = cfg.site_to_city.get(row["dst_site"], "")
            print(f"    {row['dst_site']:15s} ({city:15s}): {row['rate']:.1%}  n={int(row['n']):,}")

        # By ASN
        reach_by_asn = schools.groupby("src_asn").agg(
            n=("reached", "count"),
            n_reached=("reached", "sum"),
            name=("src_asn_name", "first"),
        ).reset_index()
        reach_by_asn["rate"] = reach_by_asn["n_reached"] / reach_by_asn["n"]
        reach_by_asn = reach_by_asn.sort_values("n", ascending=False)

        results["reachability"] = {
            "overall_rate": float(reach_rate),
            "by_server": reach_by_server,
            "by_asn": reach_by_asn,
        }

    # ══════════════════════════════════════════════════════════════
    # 2. Geographic Detour Ratio
    # ══════════════════════════════════════════════════════════════
    schools["gcd_km"] = schools.apply(
        lambda r: haversine_km(r["src_lat"], r["src_lon"], r["dst_lat"], r["dst_lon"]),
        axis=1,
    )
    # Path distance anchored at both endpoints (server -> hops -> school) so
    # the detour ratio is always >= 1; see anchored_path_km().
    schools["path_km"] = schools.apply(anchored_path_km, axis=1)
    schools["detour_ratio"] = np.where(
        (schools["gcd_km"].notna()) & (schools["gcd_km"] > 0) &
        (schools["path_km"].notna()) & (schools["path_km"] > 0),
        schools["path_km"] / schools["gcd_km"],
        np.nan,
    )

    detour_data = schools.dropna(subset=["detour_ratio"])
    # A measured path cannot be shorter than the great-circle distance between
    # its endpoints, so a detour ratio < 1 means a hop was mis-geolocated.
    # Drop those tests as invalid rather than let them distort the distribution.
    n_before = len(detour_data)
    detour_data = detour_data[detour_data["detour_ratio"] >= 1]
    n_dropped = n_before - len(detour_data)
    if n_dropped:
        print(f"  Dropped {n_dropped:,}/{n_before:,} tests with detour ratio < 1 "
              f"(mis-geolocated hops)")

    if len(detour_data) > 0:
        print(f"\n  Geographic Detour Ratio (path distance / great-circle):")
        print(f"    Overall: mean={detour_data['detour_ratio'].mean():.2f}, "
              f"median={detour_data['detour_ratio'].median():.2f}")

        # By server
        detour_by_server = detour_data.groupby("dst_site")["detour_ratio"].agg(
            ["mean", "median", "count"]
        ).reset_index()
        print(f"    By server:")
        for _, row in detour_by_server.iterrows():
            city = cfg.site_to_city.get(row["dst_site"], "")
            print(f"      {row['dst_site']:15s} ({city}): "
                  f"mean={row['mean']:.2f}, median={row['median']:.2f}, n={int(row['count']):,}")

        # By ASN
        detour_by_asn = detour_data.groupby("src_asn").agg(
            mean_detour=("detour_ratio", "mean"),
            median_detour=("detour_ratio", "median"),
            n=("detour_ratio", "count"),
            name=("src_asn_name", "first"),
        ).reset_index().sort_values("n", ascending=False)

        # Plot: CDF of detour ratio by server
        fig_detour = go.Figure()
        for site in sorted(detour_data["dst_site"].unique()):
            subset = detour_data[detour_data["dst_site"] == site]["detour_ratio"].sort_values()
            city = cfg.site_to_city.get(site, "")
            label = f"{site} ({city})" if city else site
            cdf = np.arange(1, len(subset) + 1) / len(subset)
            fig_detour.add_trace(go.Scatter(
                x=subset.values, y=cdf, mode="lines",
                name=f"{label} (n={len(subset):,})",
            ))
        fig_detour.update_layout(
            title=f"Geographic detour ratio across school tests ({title_prefix}, {period_label})",
            xaxis_title="Detour ratio (server→hops→school path distance / great-circle distance)",
            yaxis_title="Fraction of tests with detour ratio ≤ x",
            yaxis_range=[0, 1],
            xaxis_type="log", height=450,
        )
        # Reference line at the "direct path" ratio of 1.0. add_vline takes the
        # x value in DATA coordinates even on a log axis (Plotly applies the log
        # transform itself); passing log10(1.0)=0 put the line at x=0, whose
        # log is -inf and blew the axis range out to ~10^-60.
        fig_detour.add_vline(x=1.0, line_dash="dash", line_color="gray",
                             annotation_text="Direct (1.0)")
        fname_d = f"cdf_detour_ratio.html"
        write_plotly_json(fig_detour, os.path.join(out_dir, fname_d))
        print(f"    Wrote {out_dir}/{fname_d}")

        results["detour_ratio"] = {
            "overall_mean": float(detour_data["detour_ratio"].mean()),
            "overall_median": float(detour_data["detour_ratio"].median()),
            "by_server": detour_by_server,
            "by_asn": detour_by_asn,
        }

    # ══════════════════════════════════════════════════════════════
    # 3. Path Stability — does the forward AS path stay constant per flow?
    # ══════════════════════════════════════════════════════════════
    # A "flow" is one source host to one destination server: (client_ip, dst_site).
    # We count the distinct forward AS paths seen across that flow's repeated tests
    # (1 = the path never changed = perfectly stable). Holding the destination fixed
    # avoids mistaking a school's use of several servers for routing instability.
    # Results are summarised per (source ASN, destination server).
    schools["as_path_str"] = schools["forward_updated_node_details"].apply(
        lambda nd: " ".join(str(a) for a in extract_as_path(nd))
    )

    flow = schools.groupby(["client_ip", "dst_site"]).agg(
        n_tests=("id", "count"),
        n_unique_paths=("as_path_str", "nunique"),
        src_asn=("src_asn", "first"),
        src_asn_name=("src_asn_name", "first"),
    ).reset_index()
    flow = flow[flow["n_tests"] >= 3].copy()  # need repeated tests to judge stability
    flow["is_stable"] = flow["n_unique_paths"] == 1

    if len(flow) > 0:
        print(f"\n  Path Stability (school→server flows with >= 3 tests: {len(flow)}):")
        print(f"    Flows with a single stable AS path: {int(flow['is_stable'].sum())} "
              f"({100*flow['is_stable'].mean():.1f}%)")
        print(f"    Mean distinct AS paths per flow: {flow['n_unique_paths'].mean():.2f}")

        # Per (source ASN, destination server)
        pair = flow.groupby(["src_asn", "dst_site"]).agg(
            n_flows=("client_ip", "count"),
            mean_unique_paths=("n_unique_paths", "mean"),
            pct_stable=("is_stable", "mean"),
            name=("src_asn_name", "first"),
        ).reset_index()

        print(f"    By (source ASN, destination server):")
        for _, row in pair.sort_values("n_flows", ascending=False).iterrows():
            city = cfg.site_to_city.get(row["dst_site"], "")
            name = str(row["name"])[:22]
            print(f"      AS{int(row['src_asn'])} ({name}) → {row['dst_site']} ({city}): "
                  f"{int(row['n_flows'])} flows, avg {row['mean_unique_paths']:.2f} paths, "
                  f"{row['pct_stable']:.0%} stable")

        # Heatmap: rows = source ASN, cols = destination server,
        # colour = mean distinct forward AS paths per flow (1.0 = always stable).
        pair["asn_label"] = pair.apply(
            lambda r: f"AS{int(r['src_asn'])} ({str(r['name'])[:18]})", axis=1
        )
        pair["server_label"] = pair["dst_site"].apply(
            lambda s: f"{s} ({cfg.site_to_city.get(s, '')})" if cfg.site_to_city.get(s) else s
        )
        mat = pair.pivot(index="asn_label", columns="server_label", values="mean_unique_paths")
        fig_stab = px.imshow(
            mat,
            labels=dict(x="Destination Server", y="Source ASN",
                        color="Avg distinct AS paths / flow"),
            color_continuous_scale="Reds",
            aspect="auto",
            text_auto=".2f",
            title=(f"Path stability: avg distinct forward AS paths per school→server flow "
                   f"({title_prefix}, {period_label})"
                   f"<br><sub>1.0 = path never changes across repeat tests; "
                   f"higher = less stable. Flows with ≥3 tests only.</sub>"),
        )
        fig_stab.update_xaxes(tickangle=-30)
        fig_stab.update_layout(height=450)
        fname_s = f"path_stability.html"
        write_plotly_json(fig_stab, os.path.join(out_dir, fname_s))
        print(f"    Wrote {out_dir}/{fname_s}")

        results["path_stability"] = {
            "n_flows": len(flow),
            "mean_unique_paths": float(flow["n_unique_paths"].mean()),
            "pct_stable": float(flow["is_stable"].mean()),
            "by_pair": pair,
        }

    # ══════════════════════════════════════════════════════════════
    # 4. Reverse Path Analysis
    # ══════════════════════════════════════════════════════════════
    has_reverse = schools["reverse_updated_node_details"].apply(
        lambda nd: len(list(iter_nodes(nd))) > 0
    )
    n_with_reverse = has_reverse.sum()
    pct_reverse = 100 * n_with_reverse / len(schools) if len(schools) else 0
    print(f"\n  Reverse Path: {n_with_reverse:,} / {len(schools):,} measurements "
          f"have reverse traceroute ({pct_reverse:.1f}%)")

    results["reverse_path"] = {
        "n_with_reverse": int(n_with_reverse),
        "n_total": len(schools),
        "pct_with_reverse": float(n_with_reverse / len(schools)) if len(schools) > 0 else 0,
    }

    if n_with_reverse > 100:
        reverse_subset = schools[has_reverse].copy()
        reverse_subset["fwd_as_path"] = reverse_subset["forward_updated_node_details"].apply(
            lambda nd: tuple(extract_as_path(nd))
        )
        reverse_subset["rev_as_path"] = reverse_subset["reverse_updated_node_details"].apply(
            lambda nd: tuple(extract_as_path(nd))
        )
        reverse_subset["paths_match"] = reverse_subset["fwd_as_path"] == reverse_subset["rev_as_path"]
        reverse_subset["fwd_len"] = reverse_subset["fwd_as_path"].apply(len)
        reverse_subset["rev_len"] = reverse_subset["rev_as_path"].apply(len)

        match_rate = reverse_subset["paths_match"].mean()
        print(f"    Forward == Reverse AS path: {match_rate:.1%}")
        print(f"    Forward AS path length: mean={reverse_subset['fwd_len'].mean():.1f}")
        print(f"    Reverse AS path length: mean={reverse_subset['rev_len'].mean():.1f}")

        results["reverse_path"]["asymmetry"] = {
            "n_analyzed": len(reverse_subset),
            "path_match_rate": float(match_rate),
            "mean_fwd_as_len": float(reverse_subset["fwd_len"].mean()),
            "mean_rev_as_len": float(reverse_subset["rev_len"].mean()),
        }

    return results
