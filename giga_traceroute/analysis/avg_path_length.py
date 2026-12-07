"""
Average path length comparison: Local vs International server.

Computes per-measurement:
  1. Number of hops (IP-level, from traceroute TTLs)
  2. AS path length (deduplicated consecutive ASNs)
  3. Geographic distance (forward_distance from HERMES, km)
  4. Country path length (distinct countries traversed)

Splits by destination type using the CaseStudyConfig to classify
local vs international servers.
"""

import pandas as pd
import numpy as np

from giga_traceroute.core import (
    extract_as_path,
    extract_hops,
    iter_nodes,
    normalize_str,
)
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json


# ── Helpers ──────────────────────────────────────────────────────────


def extract_country_path(node_details):
    """Extract deduplicated consecutive country codes from hop details."""
    path = []
    for node in iter_nodes(node_details):
        if not isinstance(node, dict):
            continue
        cc = normalize_str(node.get("cc"))
        if cc is None:
            continue
        if len(path) == 0 or path[-1] != cc:
            path.append(cc)
    return path


# ── Metric definitions ───────────────────────────────────────────────

METRICS = ["n_hops", "n_as", "geo_distance_km", "n_countries"]

METRIC_LABELS = {
    "n_hops": "Number of IP Hops",
    "n_as": "AS Path Length",
    "geo_distance_km": "Geographic Distance (km)",
    "n_countries": "Countries Traversed",
}


# ── Main entry point ─────────────────────────────────────────────────


def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str = "") -> dict:
    """Compute average path-length statistics for a case study.

    Parameters
    ----------
    cfg : CaseStudyConfig
        Country / server configuration.
    schools : pd.DataFrame
        Pre-filtered DataFrame of school measurements (output of
        ``filter_school_measurements``).  Must contain at least
        ``forward_updated_node_details``, ``forward_distance``,
        ``dst_site``, ``src_asn``, ``src_asn_name``, ``dst_city``.
    period_label : str, optional
        Human-readable label for the data period (used in output).

    Returns
    -------
    dict
        ``overall``  -- dict keyed by metric name, each value a dict of
                        summary stats (mean, median, std, p25, p75, n).
        ``by_dst_type`` -- nested dict  metric -> dst_type -> stats.
        ``by_asn``      -- nested dict  metric -> asn_label -> {local, international}.
        ``by_site``     -- nested dict  site -> metric -> stats.
    """

    # ── Compute per-measurement metrics ──────────────────────────────

    schools = schools.copy()

    schools["as_path"] = schools["forward_updated_node_details"].apply(extract_as_path)
    schools["n_as"] = schools["as_path"].apply(len)

    schools["hops"] = schools["forward_updated_node_details"].apply(extract_hops)
    schools["n_hops"] = schools["hops"].apply(len)

    schools["country_path"] = schools["forward_updated_node_details"].apply(
        extract_country_path
    )
    schools["n_countries"] = schools["country_path"].apply(len)

    schools["geo_distance_km"] = schools["forward_distance"]

    # ── Label local vs international ─────────────────────────────────

    schools["dst_type"] = cfg.classify_dst(schools)

    # Human-readable label that includes the city name (for printing)
    schools["dst_type_label"] = schools["dst_site"].apply(cfg.dst_type_label)

    # Filter to rows with valid traceroute data
    data = schools[schools["n_hops"] > 0].copy()

    # Collect the distinct dst_type_labels so print output adapts
    dst_type_labels = sorted(data["dst_type_label"].unique())

    # ── Console output ───────────────────────────────────────────────

    header = f"  AVERAGE PATH LENGTH: {cfg.country_name.upper()}"
    if period_label:
        header += f" ({period_label})"

    print(f"Total school measurements: {len(schools)}")
    print(f"With valid traceroute hops: {len(data)}")
    print("Destination breakdown:")
    print(data["dst_type_label"].value_counts().to_string())
    print()

    print("=" * 80)
    print(header)
    print("=" * 80)
    print()

    # ── Summary stats by destination type ────────────────────────────

    results_by_dst_type = {}
    results_overall = {}

    for metric in METRICS:
        metric_data = _filter_metric(data, metric)
        label = METRIC_LABELS[metric]

        print(f"--- {label} ---")
        print(
            f"{'':20s} {'Count':>8s} {'Mean':>10s} {'Median':>10s} "
            f"{'Std':>10s} {'P25':>10s} {'P75':>10s}"
        )

        metric_dst = {}
        for dst_label in dst_type_labels:
            subset = metric_data[metric_data["dst_type_label"] == dst_label][metric]
            stats = _compute_stats(subset)
            metric_dst[dst_label] = stats
            _print_stats_row(dst_label, stats)

        # Overall
        overall_series = (
            metric_data[metric_data[metric] > 0][metric]
            if metric == "geo_distance_km"
            else metric_data[metric]
        )
        overall_stats = _compute_stats(overall_series)
        _print_stats_row("Overall", overall_stats)
        print()

        results_by_dst_type[metric] = metric_dst
        results_overall[metric] = overall_stats

    # ── Breakdown by source ASN ──────────────────────────────────────

    print("=" * 80)
    print("  BREAKDOWN BY SOURCE ASN")
    print("=" * 80)
    print()

    asn_names = data.groupby("src_asn")["src_asn_name"].agg(
        lambda x: (
            x.dropna().value_counts().index[0] if len(x.dropna()) > 0 else "Unknown"
        )
    )

    results_by_asn = {}

    for metric in METRICS:
        metric_data = _filter_metric(data, metric)
        label = METRIC_LABELS[metric]

        print(f"--- {label} ---")
        print(
            f"{'ASN':35s} {'Local':>12s} {'International':>14s} "
            f"{'Local n':>12s} {'Intl n':>8s}"
        )

        asn_metric = {}
        for asn in sorted(metric_data["src_asn"].dropna().unique()):
            asn_data = metric_data[metric_data["src_asn"] == asn]
            local = asn_data[asn_data["dst_type"] == "Local"][metric]
            intl = asn_data[asn_data["dst_type"] == "International"][metric]

            name = asn_names.get(asn, "Unknown")
            asn_label = f"AS{int(asn)} ({name})"
            local_mean = f"{local.mean():.2f}" if len(local) > 0 else "N/A"
            intl_mean = f"{intl.mean():.2f}" if len(intl) > 0 else "N/A"
            print(
                f"  {asn_label:33s} {local_mean:>12s} {intl_mean:>14s} "
                f"{len(local):>12d} {len(intl):>8d}"
            )
            asn_metric[asn_label] = {
                "local_mean": local.mean() if len(local) > 0 else None,
                "local_n": len(local),
                "international_mean": intl.mean() if len(intl) > 0 else None,
                "international_n": len(intl),
            }
        print()
        results_by_asn[metric] = asn_metric

    # ── Per-destination site stats ───────────────────────────────────

    print("=" * 80)
    print("  PER DESTINATION SITE")
    print("=" * 80)
    print()

    results_by_site = {}

    for site in data["dst_site"].unique():
        site_data = data[data["dst_site"] == site]
        dst_city = (
            site_data["dst_city"].mode().iloc[0]
            if len(site_data["dst_city"].mode()) > 0
            else "?"
        )
        print(f"  {site} ({dst_city}):  n={len(site_data)}")

        site_metrics = {}
        for metric in METRICS:
            m = (
                site_data.dropna(subset=[metric])[metric]
                if metric == "geo_distance_km"
                else site_data[metric]
            )
            m = m[m > 0] if metric == "geo_distance_km" else m
            if len(m) > 0:
                print(
                    f"    {METRIC_LABELS[metric]:30s}  "
                    f"mean={m.mean():.2f}  median={m.median():.2f}  std={m.std():.2f}"
                )
                site_metrics[metric] = {
                    "mean": float(m.mean()),
                    "median": float(m.median()),
                    "std": float(m.std()),
                    "n": len(m),
                }
        print()
        results_by_site[site] = {
            "city": dst_city,
            "n": len(site_data),
            "type": cfg.dst_type_label(site),
            "metrics": site_metrics,
        }

    # ── CDF plots ───────────────────────────────────────────────────
    out_dir = cfg.plot_dir(period_label, "path_length")
    _plot_path_cdfs(cfg, out_dir, data, period_label)

    return {
        "overall": results_overall,
        "by_dst_type": results_by_dst_type,
        "by_asn": results_by_asn,
        "by_site": results_by_site,
    }


# ── Internal helpers ─────────────────────────────────────────────────


def _filter_metric(data: pd.DataFrame, metric: str) -> pd.DataFrame:
    """Return rows valid for a given metric."""
    if metric == "geo_distance_km":
        out = data.dropna(subset=[metric])
        return out[out[metric] > 0]
    return data


def _compute_stats(series: pd.Series) -> dict:
    """Compute summary statistics for a Series."""
    if len(series) == 0:
        return {"n": 0, "mean": None, "median": None, "std": None, "p25": None, "p75": None}
    return {
        "n": len(series),
        "mean": float(series.mean()),
        "median": float(series.median()),
        "std": float(series.std()),
        "p25": float(series.quantile(0.25)),
        "p75": float(series.quantile(0.75)),
    }


def _print_stats_row(label: str, stats: dict):
    """Print one formatted row of summary statistics."""
    if stats["n"] == 0:
        print(f"  {label:18s} {'0':>8s} {'N/A':>10s}")
        return
    print(
        f"  {label:18s} {stats['n']:8d} {stats['mean']:10.2f} {stats['median']:10.2f} "
        f"{stats['std']:10.2f} {stats['p25']:10.2f} {stats['p75']:10.2f}"
    )


def _make_cdf(series):
    """Compute CDF from a Series. Returns (sorted_values, cdf_values)."""
    s = series.dropna().sort_values().values
    cdf = np.arange(1, len(s) + 1) / len(s)
    return s, cdf


def _plot_path_cdfs(cfg: CaseStudyConfig, out_dir: str, data: pd.DataFrame, period_label: str):
    """Generate CDF plots for path metrics, split by server and by source ASN."""
    import os
    import plotly.graph_objects as go

    title_suffix = f" ({cfg.country_name}, {period_label})"

    data = data.copy()
    data["server_label"] = data["dst_site"].apply(
        lambda s: f"{s} ({cfg.site_to_city.get(s, '')})" if cfg.site_to_city.get(s) else s
    )

    # Get top ASNs by volume for per-ASN CDFs
    asn_names = data.groupby("src_asn")["src_asn_name"].agg(
        lambda x: x.dropna().value_counts().index[0] if len(x.dropna()) > 0 else "?"
    )
    top_asns = data["src_asn"].value_counts().head(6).index.tolist()

    # Also compute latency for CDFs
    if "ndt_rtt" in data.columns:
        data["rtt_ms"] = data["ndt_rtt"]

    # col, x-axis label, log_x, integer_x (force whole-number ticks)
    cdf_defs = [
        ("n_hops", "Number of IP hops", False, True),
        ("n_as", "Number of ASes in forward path", False, True),
        ("geo_distance_km", "Geographic path distance (km)", True, False),
        ("rtt_ms", "Round-trip time (ms)", True, False),
    ]

    for col, xlabel, log_x, integer_x in cdf_defs:
        plot_data = data.dropna(subset=[col])
        if col == "geo_distance_km":
            plot_data = plot_data[plot_data[col] > 0]
        if len(plot_data) == 0:
            continue

        # ── CDF by destination server ────────────────────────────
        fig = go.Figure()
        for sl in sorted(plot_data["server_label"].unique()):
            vals, cdf = _make_cdf(plot_data[plot_data["server_label"] == sl][col])
            fig.add_trace(go.Scatter(
                x=vals, y=cdf, mode="lines",
                name=f"{sl} (n={len(vals):,})", line=dict(width=2),
            ))
        vals, cdf = _make_cdf(plot_data[col])
        fig.add_trace(go.Scatter(
            x=vals, y=cdf, mode="lines",
            name=f"All (n={len(vals):,})",
            line=dict(width=2.5, color="black", dash="dash"),
        ))
        fig.update_layout(
            title=f"{xlabel} across tests, by destination server{title_suffix}",
            xaxis_title=xlabel, yaxis_title="Fraction of tests ≤ x",
            yaxis_range=[0, 1],
            xaxis_type="log" if log_x else "linear",
            height=450,
            legend=dict(yanchor="bottom", y=0.02, xanchor="right", x=0.98,
                        bgcolor="rgba(255,255,255,0.9)"),
        )
        if integer_x:
            fig.update_xaxes(dtick=1, tickformat="d")
        fname = f"cdf_{col}_by_server.html"
        write_plotly_json(fig, os.path.join(out_dir, fname))
        print(f"Wrote {out_dir}/{fname}")

        # ── CDF by source ASN (top N) ────────────────────────────
        fig2 = go.Figure()
        for asn in top_asns:
            subset = plot_data[plot_data["src_asn"] == asn][col]
            if len(subset) < 10:
                continue
            vals, cdf = _make_cdf(subset)
            name = asn_names.get(asn, "?")
            if len(name) > 20:
                name = name[:19] + "."
            fig2.add_trace(go.Scatter(
                x=vals, y=cdf, mode="lines",
                name=f"AS{int(asn)} ({name}, n={len(vals):,})",
                line=dict(width=2),
            ))
        vals, cdf = _make_cdf(plot_data[col])
        fig2.add_trace(go.Scatter(
            x=vals, y=cdf, mode="lines",
            name=f"All (n={len(vals):,})",
            line=dict(width=2.5, color="black", dash="dash"),
        ))
        fig2.update_layout(
            title=f"{xlabel} across tests, by source ASN{title_suffix}",
            xaxis_title=xlabel, yaxis_title="Fraction of tests ≤ x",
            yaxis_range=[0, 1],
            xaxis_type="log" if log_x else "linear",
            height=450,
            legend=dict(yanchor="bottom", y=0.02, xanchor="right", x=0.98,
                        bgcolor="rgba(255,255,255,0.9)"),
        )
        if integer_x:
            fig2.update_xaxes(dtick=1, tickformat="d")
        fname2 = f"cdf_{col}_by_asn.html"
        write_plotly_json(fig2, os.path.join(out_dir, fname2))
        print(f"Wrote {out_dir}/{fname2}")
