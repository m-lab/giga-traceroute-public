"""
Per-School Performance Analysis
================================
Identifies schools with consistently poor connectivity. Clusters them
by ISP, geography, and destination server. Flags underserved schools.
"""

import os
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from giga_traceroute.core import extract_as_path, extract_hops
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json
from giga_traceroute.asrank import fill_missing_asn_names, has_name


def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str = "") -> dict:
    out_dir = cfg.plot_dir(period_label, "school_performance")
    title_prefix = f"{cfg.country_name} Schools"

    schools = schools.copy()
    min_tests = 5

    # Per-school aggregation
    per_school = schools.groupby("client_ip").agg(
        n_tests=("id", "count"),
        src_asn=("src_asn", "first"),
        src_asn_name=("src_asn_name", "first"),
        src_city=("src_city", "first"),
        src_lat=("src_lat", "first"),
        src_lon=("src_lon", "first"),
        median_rtt=("ndt_rtt", "median"),
        mean_rtt=("ndt_rtt", "mean"),
        p95_rtt=("ndt_rtt", lambda x: x.quantile(0.95)),
        median_throughput=("ndt_throughput", "median"),
        mean_throughput=("ndt_throughput", "mean"),
        median_loss=("ndt_loss_rate", "median"),
        mean_loss=("ndt_loss_rate", "mean"),
        n_servers=("dst_site", "nunique"),
        primary_server=("dst_site", lambda x: x.mode().iloc[0] if len(x.mode()) > 0 else "?"),
    ).reset_index()

    per_school = per_school[per_school["n_tests"] >= min_tests].copy()
    print(f"\n=== Per-School Performance ({period_label}) ===")
    print(f"  Schools with >= {min_tests} tests: {len(per_school)}")

    if len(per_school) == 0:
        return {"per_school": pd.DataFrame(), "underserved": pd.DataFrame()}

    # Flag underserved: high loss OR high RTT (top quartile of both)
    loss_threshold = per_school["median_loss"].quantile(0.75)
    rtt_threshold = per_school["median_rtt"].quantile(0.75)
    per_school["underserved"] = (
        (per_school["median_loss"] >= loss_threshold) &
        (per_school["median_rtt"] >= rtt_threshold)
    )
    n_underserved = per_school["underserved"].sum()
    print(f"  Underserved (top quartile RTT + loss): {n_underserved} ({100*n_underserved/len(per_school):.1f}%)")
    print(f"  Thresholds: RTT >= {rtt_threshold:.1f} ms, Loss >= {loss_threshold:.4f}")

    # Per-ASN summary
    print(f"\n  Per-ASN school stats (median of school medians):")
    asn_summary = per_school.groupby("src_asn").agg(
        n_schools=("client_ip", "count"),
        median_rtt=("median_rtt", "median"),
        median_throughput=("median_throughput", "median"),
        median_loss=("median_loss", "median"),
        n_underserved=("underserved", "sum"),
    ).reset_index()

    asn_names = {int(a): n for a, n in
                 per_school.groupby("src_asn")["src_asn_name"].first().items()
                 if pd.notna(a) and has_name(n)}
    # Fill school ASNs the data didn't name from CAIDA AS Rank (org name).
    fill_missing_asn_names(asn_names, list(asn_names.keys()) +
                           [int(a) for a in per_school["src_asn"].dropna().unique()])
    for _, row in asn_summary.sort_values("n_schools", ascending=False).iterrows():
        name = asn_names.get(int(row["src_asn"]), "?")
        if len(str(name)) > 30:
            name = str(name)[:29] + "."
        print(f"    AS{int(row['src_asn'])} ({name}): "
              f"{int(row['n_schools'])} schools, "
              f"RTT={row['median_rtt']:.1f}ms, "
              f"Tput={row['median_throughput']:.1f}Mbps, "
              f"Loss={row['median_loss']:.4f}, "
              f"underserved={int(row['n_underserved'])}")

    # ── Plots ─────────────────────────────────────────────────────

    # Scatter: RTT vs Throughput per school, colored by ASN
    asn_labels = per_school["src_asn"].map(
        lambda a: f"AS{int(a)} ({(asn_names.get(int(a)) or '?')[:20]})"
    )
    per_school["asn_label"] = asn_labels

    fig1 = px.scatter(
        per_school, x="median_rtt", y="median_throughput",
        color="asn_label", size="n_tests",
        opacity=0.6,
        labels={"median_rtt": "Median RTT (ms)", "median_throughput": "Median Throughput (Mbps)",
                "asn_label": "Source ASN"},
        title=f"Per-School: RTT vs Throughput ({title_prefix}, {period_label})",
        hover_data=["client_ip", "src_city", "n_tests", "median_loss"],
    )
    fig1.update_layout(xaxis_type="log", height=500)
    fname1 = f"school_rtt_vs_throughput.html"
    write_plotly_json(fig1, os.path.join(out_dir, fname1))
    print(f"\n  Wrote {out_dir}/{fname1}")

    # Scatter: RTT vs Loss per school
    fig2 = px.scatter(
        per_school, x="median_rtt", y="median_loss",
        color="asn_label", size="n_tests",
        opacity=0.6,
        labels={"median_rtt": "Median RTT (ms)", "median_loss": "Median Loss Rate",
                "asn_label": "Source ASN"},
        title=f"Per-School: RTT vs Loss ({title_prefix}, {period_label})",
        hover_data=["client_ip", "src_city", "n_tests"],
    )
    fig2.update_layout(xaxis_type="log", height=500)
    fname2 = f"school_rtt_vs_loss.html"
    write_plotly_json(fig2, os.path.join(out_dir, fname2))
    print(f"  Wrote {out_dir}/{fname2}")

    # Box: per-ASN distribution of school median RTT
    fig3 = px.box(
        per_school, x="asn_label", y="median_rtt",
        labels={"asn_label": "Source ASN", "median_rtt": "School Median RTT (ms)"},
        title=f"RTT Distribution Across Schools by ASN ({title_prefix}, {period_label})",
    )
    fig3.update_layout(xaxis_tickangle=-30, yaxis_type="log", height=450)
    fname3 = f"school_rtt_by_asn.html"
    write_plotly_json(fig3, os.path.join(out_dir, fname3))
    print(f"  Wrote {out_dir}/{fname3}")

    underserved = per_school[per_school["underserved"]].copy()

    return {
        "per_school": per_school,
        "underserved": underserved,
        "asn_summary": asn_summary,
        "n_schools": len(per_school),
        "n_underserved": int(n_underserved),
        "loss_threshold": float(loss_threshold),
        "rtt_threshold": float(rtt_threshold),
    }
