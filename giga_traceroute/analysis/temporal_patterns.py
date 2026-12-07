"""
Temporal Patterns Analysis
===========================
Examines how performance (RTT, loss, throughput) and routing vary
by day of week and over time.
"""

import os
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from giga_traceroute.core import extract_as_path
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json


def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str = "") -> dict:
    out_dir = cfg.plot_dir(period_label, "temporal")
    title_prefix = f"{cfg.country_name} Schools"

    schools = schools.copy()
    tz = cfg.tz_name

    # Derive local-time fields. Prefer the precise window_start timestamp
    # (UTC) converted to the country's local timezone; fall back to the
    # date-only partition_date when window_start is unavailable (older caches).
    has_hour = ("window_start" in schools.columns
                and schools["window_start"].notna().any())
    if has_hour:
        local = pd.to_datetime(schools["window_start"], utc=True).dt.tz_convert(tz)
        schools["date"] = local.dt.tz_localize(None).dt.normalize()
        schools["day_of_week"] = local.dt.day_name()
        schools["day_num"] = local.dt.dayofweek
        schools["hour"] = local.dt.hour
    else:
        schools["date"] = pd.to_datetime(schools["partition_date"].apply(str))
        schools["day_of_week"] = schools["date"].dt.day_name()
        schools["day_num"] = schools["date"].dt.dayofweek  # 0=Mon

    schools["dst_type"] = cfg.classify_dst(schools)

    print(f"\n=== Temporal Patterns ({period_label}) ===")
    print(f"  Local timezone: {tz}  (hour-of-day: "
          f"{'enabled' if has_hour else 'unavailable — no window_start in cache'})")

    # ── Daily aggregates ──────────────────────────────────────────
    daily = schools.groupby("date").agg(
        n_tests=("id", "count"),
        n_ips=("client_ip", "nunique"),
        median_rtt=("ndt_rtt", "median"),
        median_throughput=("ndt_throughput", "median"),
        median_loss=("ndt_loss_rate", "median"),
        pct_local=("dst_type", lambda x: (x == "Local").mean()),
    ).reset_index()

    print(f"  Days: {len(daily)}")
    print(f"  Tests/day: mean={daily['n_tests'].mean():.0f}, "
          f"min={daily['n_tests'].min()}, max={daily['n_tests'].max()}")

    # ── Day-of-week aggregates ────────────────────────────────────
    dow_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    dow = schools.groupby("day_of_week").agg(
        n_tests=("id", "count"),
        median_rtt=("ndt_rtt", "median"),
        median_throughput=("ndt_throughput", "median"),
        median_loss=("ndt_loss_rate", "median"),
    ).reindex(dow_order).dropna(how="all").reset_index()

    if len(dow) > 0:
        print(f"\n  Day-of-week performance:")
        for _, row in dow.iterrows():
            print(f"    {row['day_of_week']:10s}: n={int(row['n_tests']):>6,}  "
                  f"RTT={row['median_rtt']:.1f}ms  "
                  f"Tput={row['median_throughput']:.1f}Mbps  "
                  f"Loss={row['median_loss']:.4f}")

    # ── Plots ─────────────────────────────────────────────────────

    # Daily time series: tests + RTT + throughput + loss
    if len(daily) > 1:
        fig_daily = go.Figure()
        fig_daily.add_trace(go.Scatter(
            x=daily["date"], y=daily["median_rtt"],
            mode="lines+markers", name="Median RTT (ms)",
            yaxis="y1",
        ))
        fig_daily.add_trace(go.Scatter(
            x=daily["date"], y=daily["median_throughput"],
            mode="lines+markers", name="Median Throughput (Mbps)",
            yaxis="y2",
        ))
        fig_daily.add_trace(go.Bar(
            x=daily["date"], y=daily["n_tests"],
            name="Tests", opacity=0.3, yaxis="y3",
        ))
        fig_daily.update_layout(
            title=f"Daily Performance ({title_prefix}, {period_label})",
            xaxis_title="Date",
            yaxis=dict(title="RTT (ms)", side="left"),
            yaxis2=dict(title="Throughput (Mbps)", side="right", overlaying="y"),
            yaxis3=dict(title="Tests", side="right", overlaying="y", position=0.95, showgrid=False),
            height=450,
            legend=dict(orientation="h", yanchor="bottom", y=1.02),
        )
        fname1 = f"daily_performance.html"
        write_plotly_json(fig_daily, os.path.join(out_dir, fname1))
        print(f"\n  Wrote {out_dir}/{fname1}")

    # Day-of-week box plots
    if len(dow) > 1:
        for metric, label, log_y in [
            ("ndt_rtt", "RTT (ms)", True),
            ("ndt_throughput", "Throughput (Mbps)", True),
            ("ndt_loss_rate", "Loss Rate", False),
        ]:
            plot_data = schools.dropna(subset=[metric]).copy()
            # Keep only the central 90% (5th–95th percentile); treat the tails as
            # outliers and drop them so the boxes reflect the typical range.
            p5, p95 = plot_data[metric].quantile([0.05, 0.95])
            plot_data = plot_data[(plot_data[metric] >= p5) & (plot_data[metric] <= p95)]
            fig = px.box(
                plot_data, x="day_of_week", y=metric,
                category_orders={"day_of_week": dow_order},
                labels={"day_of_week": "Day of Week", metric: label},
                title=f"{label} by Day of Week — 5th–95th percentile ({title_prefix}, {period_label})",
            )
            fig.update_traces(boxpoints=False)  # tails already removed
            if log_y:
                fig.update_yaxes(type="log")
            fig.update_layout(height=400)
            fname = f"dow_{metric}.html"
            write_plotly_json(fig, os.path.join(out_dir, fname))
            print(f"  Wrote {out_dir}/{fname}")

    # Daily server split (stacked bar)
    if len(daily) > 1:
        daily_server = schools.groupby(["date", "dst_site"]).size().reset_index(name="n")
        fig_srv = px.bar(
            daily_server, x="date", y="n", color="dst_site",
            labels={"date": "Date", "n": "Tests", "dst_site": "Server"},
            title=f"Daily Server Selection ({title_prefix}, {period_label})",
        )
        fig_srv.update_layout(height=400)
        fname_srv = f"daily_server_split.html"
        write_plotly_json(fig_srv, os.path.join(out_dir, fname_srv))
        print(f"  Wrote {out_dir}/{fname_srv}")

    # ── Hour-of-day aggregates (local time) ───────────────────────
    hourly = None
    if has_hour:
        hourly = schools.groupby("hour").agg(
            n_tests=("id", "count"),
            median_rtt=("ndt_rtt", "median"),
            median_throughput=("ndt_throughput", "median"),
            median_loss=("ndt_loss_rate", "median"),
            pct_local=("dst_type", lambda x: (x == "Local").mean()),
        ).reindex(range(24)).reset_index()

        peak = hourly.loc[hourly["n_tests"].idxmax()]
        print(f"\n  Hour-of-day (local {tz}):")
        print(f"    Peak usage hour: {int(peak['hour']):02d}:00 local "
              f"({int(peak['n_tests']):,} tests)")

        if len(hourly["n_tests"].dropna()) > 1:
            fig_h = go.Figure()
            fig_h.add_trace(go.Bar(
                x=hourly["hour"], y=hourly["n_tests"],
                name="Tests", opacity=0.3, yaxis="y3",
            ))
            fig_h.add_trace(go.Scatter(
                x=hourly["hour"], y=hourly["median_rtt"],
                mode="lines+markers", name="Median RTT (ms)", yaxis="y1",
            ))
            fig_h.add_trace(go.Scatter(
                x=hourly["hour"], y=hourly["median_throughput"],
                mode="lines+markers", name="Median Throughput (Mbps)", yaxis="y2",
            ))
            fig_h.update_layout(
                title=f"Performance by Local Hour ({title_prefix}, {period_label})",
                xaxis=dict(title=f"Hour of day (local time, {tz})",
                           tickmode="linear", dtick=2),
                yaxis=dict(title="RTT (ms)", side="left"),
                yaxis2=dict(title="Throughput (Mbps)", side="right", overlaying="y"),
                yaxis3=dict(title="Tests", side="right", overlaying="y",
                            position=0.97, showgrid=False),
                height=450,
                legend=dict(orientation="h", yanchor="bottom", y=1.02),
            )
            fname_h = "hourly_performance.html"
            write_plotly_json(fig_h, os.path.join(out_dir, fname_h))
            print(f"  Wrote {out_dir}/{fname_h}")

    return {
        "timezone": tz,
        "daily": daily,
        "day_of_week": dow,
        "hourly": hourly,
    }
