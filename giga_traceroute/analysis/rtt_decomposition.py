"""
RTT Decomposition Per Hop
==========================
Estimates *where* round-trip latency accumulates along the forward path.
For each traceroute we take the cumulative RTT measured to each hop, take
the increment over the previous hop, and attribute that increment to the
hop's AS / country / position. Summed per AS this approximates how much
latency each network on the path adds.

CAVEAT: traceroute hop RTTs are noisy estimates of per-hop latency — each
hop's RTT includes the (possibly different) return path from that hop, and
ICMP de-prioritisation/load can make the cumulative RTT non-monotonic. We
clamp negative increments to 0 and report what fraction of hops that affects,
and we use medians with a minimum sample threshold to limit the noise. Read
the result as an approximate localisation, not an exact latency budget.
"""

import os
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter

from giga_traceroute.core import (
    extract_hops, extract_as_path, iter_nodes, normalize_asn,
)
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json

# Minimum number of samples before an AS / hop position is plotted, so single
# noisy traceroutes don't drive the decomposition.
MIN_SAMPLES = 50

_NOISE_CAVEAT = ("<sub>Approximate: per-hop traceroute RTT is noisy (includes each "
                 "hop's return path; negative increments clamped to 0).</sub>")


def _compute_per_hop_rtt(hops):
    """Compute incremental RTT per hop (delta from previous hop).

    Marks ``clamped=True`` when the raw increment was negative (cumulative RTT
    went down vs the previous hop) and was floored to 0, so callers can report
    how much of the data the clamp affected.
    """
    result = []
    prev_rtt = 0
    for h in hops:
        rtt = h.get("rtt")
        if rtt is not None and rtt > 0:
            raw = rtt - prev_rtt
            delta = max(raw, 0)
            result.append({**h, "rtt_delta": delta, "clamped": raw < 0})
            prev_rtt = rtt
        else:
            result.append({**h, "rtt_delta": None, "clamped": False})
    return result


def _compute_per_as_rtt(hops):
    """Aggregate RTT contribution per AS (sum of deltas within each AS)."""
    per_as = {}
    order = []
    for h in _compute_per_hop_rtt(hops):
        asn = h.get("asn")
        delta = h.get("rtt_delta")
        if asn is not None and delta is not None:
            if asn not in per_as:
                per_as[asn] = {"asn": asn, "rtt_contribution": 0, "n_hops": 0}
                order.append(asn)
            per_as[asn]["rtt_contribution"] += delta
            per_as[asn]["n_hops"] += 1
    return [per_as[a] for a in order]


def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str = "") -> dict:
    out_dir = cfg.plot_dir(period_label, "rtt_decomposition")
    title_prefix = f"{cfg.country_name} Schools"

    schools = schools.copy()

    print(f"\n=== RTT Decomposition ({period_label}) ===")

    # Compute per-hop RTT for all measurements
    all_hop_deltas = []
    all_as_contribs = []

    for _, row in schools.iterrows():
        hops = extract_hops(row["forward_updated_node_details"])
        if not hops:
            continue

        hop_deltas = _compute_per_hop_rtt(hops)
        as_contribs = _compute_per_as_rtt(hops)

        total_rtt = row.get("ndt_rtt")
        if total_rtt is None or total_rtt <= 0:
            continue

        src_asn = normalize_asn(row.get("src_asn"))
        dst_site = row.get("dst_site")

        for h in hop_deltas:
            if h["rtt_delta"] is not None:
                all_hop_deltas.append({
                    "ttl": h["ttl"],
                    "asn": h.get("asn"),
                    "cc": h.get("cc"),
                    "rtt_delta": h["rtt_delta"],
                    "clamped": h.get("clamped", False),
                    "src_asn": src_asn,
                    "dst_site": dst_site,
                })

        for ac in as_contribs:
            all_as_contribs.append({
                "transit_asn": ac["asn"],
                "rtt_contribution": ac["rtt_contribution"],
                "n_hops": ac["n_hops"],
                "total_rtt": total_rtt,
                "pct_of_total": ac["rtt_contribution"] / total_rtt if total_rtt > 0 else 0,
                "src_asn": src_asn,
                "dst_site": dst_site,
            })

    hop_df = pd.DataFrame(all_hop_deltas)
    as_df = pd.DataFrame(all_as_contribs)

    if len(as_df) == 0:
        print("  No valid RTT data for decomposition.")
        return {}

    # Report how much the negative-increment clamp affected the data (noise proxy).
    clamp_note = ""
    if len(hop_df) > 0 and "clamped" in hop_df.columns:
        clamp_frac = hop_df["clamped"].mean()
        print(f"\n  Non-monotonic hops clamped to 0 increment: "
              f"{int(hop_df['clamped'].sum()):,} / {len(hop_df):,} ({clamp_frac:.1%})")
        clamp_note = (f"<br><sub>{clamp_frac:.0%} of hop increments were negative "
                      f"(non-monotonic RTT) and clamped to 0.</sub>")

    # ── Per-AS RTT contribution (aggregated across all measurements) ──
    as_agg = as_df.groupby("transit_asn").agg(
        mean_contribution=("rtt_contribution", "mean"),
        median_contribution=("rtt_contribution", "median"),
        mean_pct=("pct_of_total", "mean"),
        median_pct=("pct_of_total", "median"),
        n=("rtt_contribution", "count"),
    ).reset_index().sort_values("n", ascending=False)

    print(f"\n  Per-AS RTT Contribution (top 10):")
    print(f"  {'ASN':>8s}  {'Mean ms':>8s}  {'Median ms':>10s}  {'Mean %':>7s}  {'n':>8s}")
    for _, row in as_agg.head(10).iterrows():
        print(f"  AS{int(row['transit_asn']):>5d}  {row['mean_contribution']:8.1f}  "
              f"{row['median_contribution']:10.1f}  {row['mean_pct']:6.1%}  {int(row['n']):8,}")

    # ── Per-hop position RTT (by TTL) ─────────────────────────────
    if len(hop_df) > 0:
        ttl_agg = hop_df.groupby("ttl").agg(
            mean_delta=("rtt_delta", "mean"),
            median_delta=("rtt_delta", "median"),
            n=("rtt_delta", "count"),
        ).reset_index()

        # Plot: median RTT delta by TTL position
        ttl_plot = ttl_agg[ttl_agg["n"] >= MIN_SAMPLES]
        fig_ttl = px.bar(
            ttl_plot, x="ttl", y="median_delta",
            labels={"ttl": "Hop position (TTL)", "median_delta": "Median RTT increment (ms)"},
            title=(f"Median latency added at each hop position ({title_prefix}, {period_label})"
                   f"{_NOISE_CAVEAT}"),
            text=ttl_plot["n"].apply(lambda x: f"n={x:,}"),
        )
        fig_ttl.update_traces(textposition="outside", textfont_size=8)
        fig_ttl.update_layout(height=400)
        fname_ttl = f"rtt_per_hop.html"
        write_plotly_json(fig_ttl, os.path.join(out_dir, fname_ttl))
        print(f"\n  Wrote {out_dir}/{fname_ttl}")

    # ── Per-AS contribution box plot ──────────────────────────────
    # Top ASNs by frequency, requiring a minimum sample count so a handful of
    # noisy traceroutes can't define an AS's distribution.
    top_asns = as_agg[as_agg["n"] >= MIN_SAMPLES].head(8)["transit_asn"].tolist()
    as_plot = as_df[as_df["transit_asn"].isin(top_asns)].copy()
    as_plot["asn_label"] = as_plot["transit_asn"].apply(lambda a: f"AS{int(a)}")
    # Order boxes by median contribution (most latency-adding first).
    median_order = (as_plot.groupby("asn_label")["rtt_contribution"].median()
                    .sort_values(ascending=False).index.tolist())

    if len(as_plot) > 0:
        fig_as = px.box(
            as_plot, x="asn_label", y="rtt_contribution",
            category_orders={"asn_label": median_order},
            labels={"asn_label": "Transit ASN",
                    "rtt_contribution": "Latency added by this AS (ms)"},
            title=(f"Latency added per transit AS ({title_prefix}, {period_label})"
                   f"{clamp_note or _NOISE_CAVEAT}"),
        )
        fig_as.update_layout(yaxis_type="log", height=450)
        fname_as = f"rtt_by_transit_asn.html"
        write_plotly_json(fig_as, os.path.join(out_dir, fname_as))
        print(f"  Wrote {out_dir}/{fname_as}")

    # ── Per-country RTT contribution ──────────────────────────────
    if "cc" in hop_df.columns:
        cc_agg = hop_df.dropna(subset=["cc"]).groupby("cc").agg(
            mean_delta=("rtt_delta", "mean"),
            median_delta=("rtt_delta", "median"),
            total_delta=("rtt_delta", "sum"),
            n=("rtt_delta", "count"),
        ).reset_index().sort_values("n", ascending=False)

        if len(cc_agg) > 0:
            print(f"\n  Per-Country RTT Contribution:")
            print(f"  {'CC':>4s}  {'Mean ms':>8s}  {'Median ms':>10s}  {'n hops':>8s}")
            for _, row in cc_agg.head(10).iterrows():
                print(f"  {row['cc']:>4s}  {row['mean_delta']:8.1f}  "
                      f"{row['median_delta']:10.1f}  {int(row['n']):8,}")

    # ── Per-destination breakdown ─────────────────────────────────
    by_dst = as_df.groupby(["dst_site", "transit_asn"]).agg(
        median_contribution=("rtt_contribution", "median"),
        median_pct=("pct_of_total", "median"),
        n=("rtt_contribution", "count"),
    ).reset_index()
    by_dst = by_dst[by_dst["n"] >= MIN_SAMPLES]  # drop thin AS/destination cells

    # Stacked bar: median latency added by the top transit ASes per destination
    dst_stacked = []
    for dst_site in schools["dst_site"].unique():
        dst_data = by_dst[by_dst["dst_site"] == dst_site].sort_values("n", ascending=False)
        for _, row in dst_data.head(5).iterrows():
            dst_stacked.append({
                "server": f"{dst_site} ({cfg.site_to_city.get(dst_site, '')})",
                "asn": f"AS{int(row['transit_asn'])}",
                "median_ms": row["median_contribution"],
            })

    if dst_stacked:
        stacked_df = pd.DataFrame(dst_stacked)
        fig_stack = px.bar(
            stacked_df, x="server", y="median_ms", color="asn",
            labels={"server": "Destination server",
                    "median_ms": "Median latency added (ms)", "asn": "Transit ASN"},
            title=(f"Where latency is added on the way to each server "
                   f"({title_prefix}, {period_label}){_NOISE_CAVEAT}"),
        )
        fig_stack.update_layout(height=450, barmode="stack")
        fname_stack = f"rtt_breakdown_by_server.html"
        write_plotly_json(fig_stack, os.path.join(out_dir, fname_stack))
        print(f"  Wrote {out_dir}/{fname_stack}")

    return {
        "per_as": as_agg,
        "per_hop": ttl_agg if len(hop_df) > 0 else pd.DataFrame(),
        "per_country": cc_agg if "cc" in hop_df.columns and len(hop_df) > 0 else pd.DataFrame(),
    }
