"""
Q3: Box plots of loss rate by AS path length (clipped at 8+) with test counts.
    Scatter plot of geographic path distance vs loss rate.
"""

import os

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from giga_traceroute.core import extract_as_path
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json

MAX_AS_DISPLAY = 8  # clip at 8+


def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str) -> dict:
    """Analyse loss rate vs AS path length and geographic distance.

    Args:
        cfg: Case study configuration object.
        schools: DataFrame of school measurements (already filtered).
        period_label: Human-readable label for the data period (for logging).

    Returns:
        dict with keys:
            "loss_by_as_count" - summary DataFrame of loss rate by AS count
            "loss_by_distance" - summary DataFrame of loss rate by distance bucket
    """
    out_dir = cfg.plot_dir(period_label, "loss_analysis")

    # --- Compute AS path length ---
    schools["as_path"] = schools["forward_updated_node_details"].apply(extract_as_path)
    schools["n_as"] = schools["as_path"].apply(len)

    # Filter to rows with valid loss rate
    data = schools.dropna(subset=["ndt_loss_rate"]).copy()
    data = data[data["n_as"] > 0]
    data["dst_type"] = cfg.classify_dst(data)  # used by several plots below

    print(f"[{period_label}] School measurements with valid loss + AS path: {len(data)}")
    print(f"AS path length distribution:")
    print(data["n_as"].value_counts().sort_index().to_string())
    print()

    # --- AS-count plots: control for the traceroute actually reaching the dst ASN ---
    # An incomplete trace (dropped before reaching dst_asn) records only the few
    # ASes seen before it died, which would inflate the short-path buckets and bias
    # their loss rates. Restrict the AS-count analysis to traces that reached the
    # destination ASN. (Distance/CDF plots below still use the full `data`.)
    if "is_reaching_dst_asn" in data.columns:
        reached_mask = data["is_reaching_dst_asn"].fillna(False).astype(bool)
    else:
        reached_mask = pd.Series(True, index=data.index)
    as_data = data[reached_mask].copy()
    print(f"[{period_label}] AS-count plots restricted to traces reaching dst ASN: "
          f"{len(as_data)} kept, {len(data) - len(as_data)} incomplete dropped")

    # --- Clip AS count at MAX_AS_DISPLAY ---
    as_data["as_count_label"] = as_data["n_as"].apply(
        lambda x: f"{MAX_AS_DISPLAY}+" if x >= MAX_AS_DISPLAY else str(x)
    )
    # Sort order: 1, 2, ..., 7, 8+
    label_order = [str(i) for i in range(1, MAX_AS_DISPLAY)] + [f"{MAX_AS_DISPLAY}+"]
    as_data["as_count_label"] = pd.Categorical(
        as_data["as_count_label"], categories=label_order, ordered=True
    )

    # Compute counts per category for annotation
    category_counts = as_data.groupby("as_count_label", observed=True).size().reset_index(name="count")

    # =========================================================================
    # Plot 1: Box plot -- AS count vs loss rate (traces reaching dst ASN only)
    # =========================================================================
    fig_box = px.box(
        as_data,
        x="as_count_label",
        y="ndt_loss_rate",
        category_orders={"as_count_label": label_order},
        labels={
            "as_count_label": "Number of ASes in Forward Path",
            "ndt_loss_rate": "Packet loss rate (fraction of packets lost)",
        },
        title=f"Loss Rate by AS Path Length ({cfg.country_name} Schools, traces reaching dst ASN)",
    )

    # Add test count annotations above each box
    for _, row in category_counts.iterrows():
        fig_box.add_annotation(
            x=row["as_count_label"],
            y=as_data[as_data["as_count_label"] == row["as_count_label"]]["ndt_loss_rate"].quantile(0.95),
            text=f"n={int(row['count'])}",
            showarrow=False,
            yshift=15,
            font=dict(size=11, color="gray"),
        )

    fig_box.update_layout(yaxis_range=[-0.01, min(as_data["ndt_loss_rate"].quantile(0.99) * 1.3, 1.0)])
    fname = f"loss_by_as_count_boxplot.html"
    write_plotly_json(fig_box, os.path.join(out_dir, fname))
    print(f"Wrote {out_dir}/{fname}")

    # Print summary table
    print("\n=== Loss Rate by AS Count (traces reaching dst ASN) ===")
    summary = as_data.groupby("as_count_label", observed=True).agg(
        n=("ndt_loss_rate", "count"),
        median_loss=("ndt_loss_rate", "median"),
        mean_loss=("ndt_loss_rate", "mean"),
        p25_loss=("ndt_loss_rate", lambda x: x.quantile(0.25)),
        p75_loss=("ndt_loss_rate", lambda x: x.quantile(0.75)),
    ).reset_index()

    for _, row in summary.iterrows():
        print(f"  {row['as_count_label']:4s} ASes: n={int(row['n']):5d}  "
              f"median={row['median_loss']:.4f}  mean={row['mean_loss']:.4f}  "
              f"IQR=[{row['p25_loss']:.4f}, {row['p75_loss']:.4f}]")

    # =========================================================================
    # Plot 2: Same box plot split by destination (local vs international)
    # =========================================================================
    fig_box2 = px.box(
        as_data,
        x="as_count_label",
        y="ndt_loss_rate",
        color="dst_type",
        category_orders={"as_count_label": label_order},
        labels={
            "as_count_label": "Number of ASes in Forward Path",
            "ndt_loss_rate": "Packet loss rate (fraction of packets lost)",
            "dst_type": "Destination",
        },
        title=f"Loss Rate by AS Path Length, Local vs International ({cfg.country_name} Schools, traces reaching dst ASN)",
    )
    fig_box2.update_layout(yaxis_range=[-0.01, min(as_data["ndt_loss_rate"].quantile(0.99) * 1.3, 1.0)])
    fname2 = f"loss_by_as_count_boxplot_local_international.html"
    write_plotly_json(fig_box2, os.path.join(out_dir, fname2))
    print(f"Wrote {out_dir}/{fname2}")

    # =========================================================================
    # Plot 3: Scatter -- geographic path distance vs loss rate
    # =========================================================================
    scatter_data = data.dropna(subset=["forward_distance"]).copy()
    scatter_data = scatter_data[scatter_data["forward_distance"] > 0]

    fig_scatter = px.scatter(
        scatter_data,
        x="forward_distance",
        y="ndt_loss_rate",
        color="dst_type",
        opacity=0.4,
        labels={
            "forward_distance": "Forward Path Geographic Distance (km)",
            "ndt_loss_rate": "NDT Loss Rate",
            "dst_type": "Destination",
        },
        title=f"Loss Rate vs Geographic Path Distance ({cfg.country_name} Schools)",
        hover_data=["src_asn", "dst_site", "n_as"],
    )

    # Add trend lines per destination type
    for dst_type in scatter_data["dst_type"].unique():
        subset = scatter_data[scatter_data["dst_type"] == dst_type]
        if len(subset) < 10:
            continue
        # Bin and compute medians for a trend
        subset = subset.sort_values("forward_distance")
        bins = pd.qcut(subset["forward_distance"], q=min(20, len(subset) // 5), duplicates="drop")
        trend = subset.groupby(bins, observed=True).agg(
            x=("forward_distance", "median"),
            y=("ndt_loss_rate", "median"),
        ).dropna()
        fig_scatter.add_scatter(
            x=trend["x"], y=trend["y"],
            mode="lines",
            name=f"{dst_type} (median trend)",
            line=dict(width=3),
        )

    fig_scatter.update_layout(
        xaxis_type="log",
        yaxis_range=[-0.01, min(scatter_data["ndt_loss_rate"].quantile(0.99) * 1.3, 1.0)],
    )
    fname3 = f"loss_vs_distance_scatter.html"
    write_plotly_json(fig_scatter, os.path.join(out_dir, fname3))
    print(f"Wrote {out_dir}/{fname3}")

    # =========================================================================
    # Plot 4: Box plot -- distance bucket vs loss rate
    # =========================================================================
    dist_labels = ["<50 km", "50–200 km", "200–1,000 km", "1,000–5,000 km", ">5,000 km"]
    scatter_data["dist_bucket"] = pd.cut(
        scatter_data["forward_distance"],
        bins=[0, 50, 200, 1000, 5000, 30000],
        labels=dist_labels,
    )

    # Compute counts per bucket for annotation
    dist_counts = scatter_data.groupby("dist_bucket", observed=True).size().reset_index(name="count")

    fig_dist_box = px.box(
        scatter_data.dropna(subset=["dist_bucket"]),
        x="dist_bucket",
        y="ndt_loss_rate",
        category_orders={"dist_bucket": dist_labels},
        labels={
            "dist_bucket": "Forward Path Geographic Distance",
            "ndt_loss_rate": "NDT Loss Rate",
        },
        title=f"Loss Rate by Geographic Path Distance ({cfg.country_name} Schools)",
    )

    for _, row in dist_counts.iterrows():
        bucket_data = scatter_data[scatter_data["dist_bucket"] == row["dist_bucket"]]["ndt_loss_rate"]
        fig_dist_box.add_annotation(
            x=row["dist_bucket"],
            y=bucket_data.quantile(0.95),
            text=f"n={int(row['count'])}",
            showarrow=False,
            yshift=15,
            font=dict(size=11, color="gray"),
        )

    fig_dist_box.update_layout(
        yaxis_range=[-0.01, min(scatter_data["ndt_loss_rate"].quantile(0.99) * 1.3, 1.0)]
    )
    fname4 = f"loss_by_distance_boxplot.html"
    write_plotly_json(fig_dist_box, os.path.join(out_dir, fname4))
    print(f"Wrote {out_dir}/{fname4}")

    # Same box plot split by local vs international
    fig_dist_box2 = px.box(
        scatter_data.dropna(subset=["dist_bucket"]),
        x="dist_bucket",
        y="ndt_loss_rate",
        color="dst_type",
        category_orders={"dist_bucket": dist_labels},
        labels={
            "dist_bucket": "Forward Path Geographic Distance",
            "ndt_loss_rate": "NDT Loss Rate",
            "dst_type": "Destination",
        },
        title=f"Loss Rate by Geographic Distance, Local vs International ({cfg.country_name} Schools)",
    )
    fig_dist_box2.update_layout(
        yaxis_range=[-0.01, min(scatter_data["ndt_loss_rate"].quantile(0.99) * 1.3, 1.0)]
    )
    fname5 = f"loss_by_distance_boxplot_local_international.html"
    write_plotly_json(fig_dist_box2, os.path.join(out_dir, fname5))
    print(f"Wrote {out_dir}/{fname5}")

    # Print distance vs loss summary
    print("\n=== Loss Rate by Distance Bucket ===")
    dist_summary = scatter_data.groupby("dist_bucket", observed=True).agg(
        n=("ndt_loss_rate", "count"),
        median_loss=("ndt_loss_rate", "median"),
        mean_loss=("ndt_loss_rate", "mean"),
        median_dist=("forward_distance", "median"),
    ).reset_index()

    for _, row in dist_summary.iterrows():
        print(f"  {row['dist_bucket']:12s}: n={int(row['n']):5d}  "
              f"median_dist={row['median_dist']:.0f}km  "
              f"median_loss={row['median_loss']:.4f}  mean_loss={row['mean_loss']:.4f}")

    # =========================================================================
    # Plot 6: CDFs — Loss Rate, RTT, Throughput by destination server
    # =========================================================================
    _plot_cdfs(cfg, out_dir, data, scatter_data, period_label)

    return {
        "loss_by_as_count": summary,
        "loss_by_distance": dist_summary,
    }


def _make_cdf(series):
    """Compute CDF from a Series. Returns (sorted_values, cdf_values)."""
    s = series.dropna().sort_values().values
    cdf = np.arange(1, len(s) + 1) / len(s)
    return s, cdf


def _plot_cdfs(cfg, out_dir, data, scatter_data, period_label):
    """Plot cumulative distributions for loss, RTT, throughput, and distance.

    The y-axis is the fraction of tests at or below each x value (each test = one
    school speed test + its traceroute). RTT and throughput are performance
    distributions, so they are written to the path_length / path_quality folders
    respectively; loss rate and geographic distance stay in loss_analysis.
    """
    title_suffix = f" ({cfg.country_name} Schools, {period_label})"
    path_length_dir = cfg.plot_dir(period_label, "path_length")
    path_quality_dir = cfg.plot_dir(period_label, "path_quality")

    # Group by destination server for coloring
    data["server_label"] = data["dst_site"].apply(
        lambda s: f"{s} ({cfg.site_to_city.get(s, '')})" if cfg.site_to_city.get(s) else s
    )

    # col, x-axis label, metric noun (for title), y-axis fraction label,
    # log_x, filename, target folder, source df
    cdf_configs = [
        ("ndt_loss_rate", "Packet loss rate (fraction of packets lost)",
         "packet loss rate", "Fraction of tests with loss rate ≤ x",
         False, "cdf_loss_rate.html", out_dir, data),
        ("ndt_rtt", "Round-trip time (ms)",
         "round-trip time", "Fraction of tests with RTT ≤ x",
         True, "cdf_rtt.html", path_length_dir, data),
        ("ndt_throughput", "Download throughput (Mbps)",
         "download throughput", "Fraction of tests with throughput ≤ x",
         True, "cdf_throughput.html", path_quality_dir, data),
        ("forward_distance", "Geographic path distance (km)",
         "geographic path distance", "Fraction of tests with distance ≤ x",
         True, "cdf_geographic_distance.html", out_dir, scatter_data),
    ]

    for col, xlabel, noun, yfrac_label, log_x, fname, dest_dir, src_df in cdf_configs:
        plot_data = src_df.dropna(subset=[col]).copy()
        if col == "forward_distance":
            plot_data = plot_data[plot_data[col] > 0]
        if len(plot_data) == 0:
            continue

        if "server_label" not in plot_data.columns:
            plot_data["server_label"] = plot_data["dst_site"].apply(
                lambda s: f"{s} ({cfg.site_to_city.get(s, '')})" if cfg.site_to_city.get(s) else s
            )

        fig = go.Figure()
        for server_label in sorted(plot_data["server_label"].unique()):
            subset = plot_data[plot_data["server_label"] == server_label][col]
            vals, cdf = _make_cdf(subset)
            fig.add_trace(go.Scatter(
                x=vals, y=cdf,
                mode="lines",
                name=f"{server_label} (n={len(vals):,})",
                line=dict(width=2),
            ))

        # Also add the across-all-tests distribution
        vals, cdf = _make_cdf(plot_data[col])
        fig.add_trace(go.Scatter(
            x=vals, y=cdf,
            mode="lines",
            name=f"All tests (n={len(vals):,})",
            line=dict(width=2.5, color="black", dash="dash"),
        ))

        fig.update_layout(
            title=f"Distribution of {noun} across school tests{title_suffix}",
            xaxis_title=xlabel,
            yaxis_title=yfrac_label,
            yaxis_range=[0, 1],
            xaxis_type="log" if log_x else "linear",
            height=450,
            legend=dict(yanchor="bottom", y=0.02, xanchor="right", x=0.98,
                        bgcolor="rgba(255,255,255,0.9)"),
        )
        write_plotly_json(fig, os.path.join(dest_dir, fname))
        print(f"Wrote {dest_dir}/{fname}")
