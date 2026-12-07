"""
Wi-Fi and School Performance
============================
What the last hop does to a school's measured connectivity.

Every other analysis in this repo measures the network *between* the school and
an M-Lab server. But the Giga Meter client reports the radio link it was sitting
on when the test ran, and that link is inside the school. If a school's Wi-Fi
negotiates 72 Mb/s on a congested 2.4 GHz 802.11n radio, no amount of upstream
capacity will show up in an NDT result.

That matters for how a poor result is read. The school study found most latency
variation sits *within* an ISP rather than between ISPs, which leaves the cause
open — routing, the local loop, or the school's own network. This module tests
the last of those.

Four questions:

1. **Estate** — what generation of Wi-Fi are these schools running, on which
   band, with what security?
2. **Is the radio the bottleneck?** Compare measured throughput against the
   negotiated PHY rate. Where the two are close, the test was capped inside the
   school and the WAN measurement is a floor, not a ceiling.
3. **Does signal strength track performance?** Weak signal costs throughput
   before it costs anything else.
4. **How much does Wi-Fi explain?** The same between/within variance split the
   school study applies to ISPs, applied to band and PHY generation.

Also reports two validity signals the API exposes and nothing else uses: tests
run over a phone hotspot (derived from the SSID, which is discarded) and tests
whose detected location is far from the school GIGA has registered.

Identifiers are stripped upstream in ``giga_api._wifi_features`` — no SSID,
BSSID, interface name or connection UUID reaches disk. Output is still
per-school, so it sits behind the same ``GIGA_EXCLUDE_SCHOOLS`` gate.
"""

from __future__ import annotations

import os

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from giga_traceroute.analysis.school_study import (
    MIN_TESTS, _spearman, _variance_decomposition, attribute, load_registry,
)
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json

# Registry columns this study needs beyond the join keys.
WIFI_COLS = [
    "wifi_present", "wifi_phy", "wifi_band", "wifi_freq_mhz", "wifi_channel",
    "wifi_tx_rate_mbps", "wifi_signal_dbm", "wifi_security", "wifi_adapter",
    "wifi_hotspot_like", "location_flagged", "location_distance_km",
]

# Signal-strength bands, in dBm. The cuts are the conventional ones used by
# Wi-Fi survey tools rather than anything derived from this data.
SIGNAL_BINS = [-100, -75, -67, -60, -50, 0]
SIGNAL_LABELS = ["≤ −75 (unusable)", "−75 to −67 (weak)", "−67 to −60 (fair)",
                 "−60 to −50 (good)", "≥ −50 (excellent)"]

# A TCP transfer realistically achieves ~50–60% of the negotiated PHY rate
# (802.11 overhead, half-duplex media, retries). At or above this fraction the
# radio link is the plausible limit on the result rather than the WAN.
RADIO_LIMITED_RATIO = 0.5


def _pct(n, d):
    return (100.0 * n / d) if d else 0.0


def _share_table(series: pd.Series, label: str) -> list[dict]:
    """Value counts of a categorical Wi-Fi attribute, as a list of dicts."""
    vc = series.dropna().value_counts()
    total = int(vc.sum())
    return [
        {label: str(k), "n_schools": int(v), "share": float(v / total) if total else 0.0}
        for k, v in vc.items()
    ]


def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str = "") -> dict:
    registry = load_registry(cfg, period_label)
    if registry is None or registry.empty:
        return {}
    if "wifi_present" not in registry.columns:
        print(f"\n=== Wi-Fi & Performance ({period_label}) ===")
        print("  Snapshot predates Wi-Fi extraction — refetch it with "
              "`python -m scripts.fetch_giga_registry <config> --refresh`. Skipping.")
        return {}

    matched = attribute(schools, registry, extra_cols=WIFI_COLS)
    if matched.empty:
        return {}

    out_dir = cfg.plot_dir(period_label, "wifi_performance")
    n_matched = len(matched)

    # NDT throughput is Mb/s in the parquet; the PHY rate is Mb/s too.
    matched["throughput_mbps"] = pd.to_numeric(
        matched["ndt_throughput"], errors="coerce")

    wifi = matched[matched["wifi_present"] == True].copy()  # noqa: E712
    n_wifi = len(wifi)

    print(f"\n=== Wi-Fi & Performance ({period_label}) ===")
    print(f"  Tests reporting a Wi-Fi link: {n_wifi:,}/{n_matched:,} "
          f"({_pct(n_wifi, n_matched):.1f}%)")
    if n_wifi == 0:
        print("  No Wi-Fi telemetry in this period — skipping.")
        return {}

    n_wifi_schools = wifi["giga_id_school"].nunique()
    print(f"  Schools with Wi-Fi telemetry: {n_wifi_schools}")

    # ── 1. validity signals ───────────────────────────────────────
    n_hotspot = int(wifi["wifi_hotspot_like"].fillna(False).sum())
    hotspot_schools = int(
        wifi.loc[wifi["wifi_hotspot_like"] == True, "giga_id_school"].nunique())  # noqa: E712
    loc = matched["location_distance_km"].dropna()
    # The API reports this in metres despite the column name it arrives under.
    loc_km = loc / 1000.0
    n_flagged = int(matched["location_flagged"].fillna(False).sum())

    validity = {
        "n_hotspot_tests": n_hotspot,
        "frac_hotspot_tests": n_hotspot / n_wifi if n_wifi else 0.0,
        "n_hotspot_schools": hotspot_schools,
        "n_location_reported": int(len(loc_km)),
        "n_location_flagged": n_flagged,
        "frac_location_flagged": n_flagged / n_matched if n_matched else 0.0,
        "median_location_km": float(loc_km.median()) if len(loc_km) else None,
        "p90_location_km": float(loc_km.quantile(0.90)) if len(loc_km) else None,
        "max_location_km": float(loc_km.max()) if len(loc_km) else None,
        "n_location_over_10km": int((loc_km > 10).sum()),
    }
    print(f"\n  Validity signals:")
    print(f"    Tests on a phone hotspot: {n_hotspot} "
          f"({_pct(n_hotspot, n_wifi):.1f}% of Wi-Fi tests, {hotspot_schools} schools)")
    if len(loc_km):
        print(f"    Distance from the registered school: median "
              f"{loc_km.median():.2f} km, p90 {loc_km.quantile(0.9):.1f} km, "
              f"max {loc_km.max():.0f} km (reported on {len(loc_km)} tests)")
        print(f"    Tests >10 km from the school: {validity['n_location_over_10km']}; "
              f"GIGA-flagged: {n_flagged}")

    # ── 2. the estate, one row per school ─────────────────────────
    # A school's modal configuration, so a school that ran 50 tests does not
    # outvote one that ran 5 when describing the country's equipment.
    def _mode(x):
        m = x.dropna().mode()
        return m.iloc[0] if len(m) else None

    per_school = wifi.groupby("giga_id_school").agg(
        n_tests=("id", "count"),
        phy=("wifi_phy", _mode),
        band=("wifi_band", _mode),
        security=("wifi_security", _mode),
        adapter=("wifi_adapter", _mode),
        median_signal=("wifi_signal_dbm", "median"),
        median_tx_rate=("wifi_tx_rate_mbps", "median"),
        median_throughput=("throughput_mbps", "median"),
        median_rtt=("ndt_rtt", "median"),
        median_loss=("ndt_loss_rate", "median"),
        hotspot=("wifi_hotspot_like", "max"),
    ).reset_index()
    per_school = per_school[per_school["n_tests"] >= MIN_TESTS].copy()

    estate = {
        "phy": _share_table(per_school["phy"], "phy"),
        "band": _share_table(per_school["band"], "band"),
        "security": _share_table(per_school["security"], "security"),
    }
    if not per_school.empty:
        print(f"\n  Estate ({len(per_school)} schools with >= {MIN_TESTS} Wi-Fi tests):")
        for key, title in (("phy", "Wi-Fi generation"), ("band", "Band"),
                           ("security", "Security")):
            parts = ", ".join(f"{r[key]} {r['share']:.0%}" for r in estate[key][:5])
            print(f"    {title:18s}: {parts}")

    # Legacy security is a finding in its own right.
    weak = [r for r in estate["security"]
            if r["security"] in ("Open", "WPA/WEP (legacy)")]
    n_weak_schools = sum(r["n_schools"] for r in weak)
    if n_weak_schools:
        print(f"    !! {n_weak_schools} schools on open or legacy-encrypted Wi-Fi")

    # ── 3. is the radio the bottleneck? ───────────────────────────
    rate = wifi[(wifi["wifi_tx_rate_mbps"] > 0) & wifi["throughput_mbps"].notna()].copy()
    headroom = None
    if len(rate) >= 10:
        rate["ratio"] = rate["throughput_mbps"] / rate["wifi_tx_rate_mbps"]
        # Ratios above 1 are impossible for a single radio link; they mean the
        # reported PHY rate was not the path actually carrying the test (a
        # stale Wi-Fi entry while the device was on Ethernet, or a rate change
        # mid-test). Kept in the count, reported separately, excluded from the
        # "radio-limited" share so they cannot inflate it.
        n_impossible = int((rate["ratio"] > 1.0).sum())
        usable = rate[rate["ratio"] <= 1.0]
        n_limited = int((usable["ratio"] >= RADIO_LIMITED_RATIO).sum())
        headroom = {
            "n_tests": int(len(rate)),
            "median_ratio": float(rate["ratio"].median()),
            "p90_ratio": float(rate["ratio"].quantile(0.90)),
            "n_radio_limited": n_limited,
            "frac_radio_limited": n_limited / len(usable) if len(usable) else 0.0,
            "n_ratio_over_1": n_impossible,
            "threshold": RADIO_LIMITED_RATIO,
            "median_tx_rate": float(rate["wifi_tx_rate_mbps"].median()),
            "median_throughput": float(rate["throughput_mbps"].median()),
        }
        print(f"\n  Radio headroom ({len(rate):,} tests with both a PHY rate and a result):")
        print(f"    Median negotiated PHY rate: {headroom['median_tx_rate']:.0f} Mb/s; "
              f"median measured throughput: {headroom['median_throughput']:.1f} Mb/s")
        print(f"    Throughput as a share of PHY rate: median "
              f"{headroom['median_ratio']:.2f}, p90 {headroom['p90_ratio']:.2f}")
        print(f"    Plausibly radio-limited (>= {RADIO_LIMITED_RATIO:.0%} of PHY rate): "
              f"{n_limited} ({headroom['frac_radio_limited']:.1%})")
        if n_impossible:
            print(f"    Excluded as impossible (ratio > 1): {n_impossible} — the "
                  f"reported radio was not the path under test")

    # ── 4. signal, band and generation vs performance ─────────────
    corr = {
        "signal_vs_throughput": _spearman(
            per_school["median_signal"], per_school["median_throughput"]),
        "signal_vs_rtt": _spearman(
            per_school["median_signal"], per_school["median_rtt"]),
        "signal_vs_loss": _spearman(
            per_school["median_signal"], per_school["median_loss"]),
        "tx_rate_vs_throughput": _spearman(
            per_school["median_tx_rate"], per_school["median_throughput"]),
    }
    print(f"\n  Wi-Fi vs performance (Spearman across schools):")
    for key, label in (("signal_vs_throughput", "signal vs throughput"),
                       ("signal_vs_rtt", "signal vs RTT"),
                       ("signal_vs_loss", "signal vs loss"),
                       ("tx_rate_vs_throughput", "PHY rate vs throughput")):
        c = corr.get(key)
        print(f"    {label:24s}: " + (
            f"rho={c['rho']:+.2f}  p={c['p']:.3g}  n={c['n']}" if c
            else "too few schools to estimate"))

    variance = {
        "band": _variance_decomposition(per_school, "band", "median_throughput"),
        "phy": _variance_decomposition(per_school, "phy", "median_throughput"),
    }
    for key, label in (("band", "band"), ("phy", "Wi-Fi generation")):
        v = variance.get(key)
        if v:
            print(f"  Throughput variance explained by {label}: "
                  f"{v['eta_squared']:.1%} ({v['n_groups']} groups, "
                  f"{v['n_schools']} schools)")

    by_band = []
    for band, g in per_school.groupby("band"):
        if len(g) < 3:
            continue
        by_band.append({
            "band": str(band),
            "n_schools": int(len(g)),
            "median_throughput": float(g["median_throughput"].median()),
            "median_signal": float(g["median_signal"].median()),
            "median_tx_rate": float(g["median_tx_rate"].median()),
            "median_rtt": float(g["median_rtt"].median()),
        })
    by_band.sort(key=lambda r: -r["n_schools"])

    by_phy = []
    for phy, g in per_school.groupby("phy"):
        if len(g) < 3:
            continue
        by_phy.append({
            "phy": str(phy),
            "n_schools": int(len(g)),
            "median_throughput": float(g["median_throughput"].median()),
            "median_tx_rate": float(g["median_tx_rate"].median()),
            "median_rtt": float(g["median_rtt"].median()),
        })
    by_phy.sort(key=lambda r: -r["n_schools"])

    # ── plots ─────────────────────────────────────────────────────
    plots = []
    title_suffix = f"({cfg.country_name}, {period_label})"

    if estate["phy"] or estate["band"]:
        fig = go.Figure()
        for key, colour in (("phy", "#4C78A8"), ("band", "#F58518"),
                            ("security", "#54A24B")):
            rows = estate[key]
            if not rows:
                continue
            fig.add_trace(go.Bar(
                name=key.replace("phy", "Generation").replace("band", "Band")
                        .replace("security", "Security"),
                x=[r[key] for r in rows], y=[r["n_schools"] for r in rows],
                marker_color=colour,
            ))
        fig.update_layout(
            title=f"Wi-Fi Estate: Generation, Band and Security {title_suffix}",
            yaxis_title="Schools", barmode="group", height=430)
        plots.append(write_plotly_json(fig, os.path.join(out_dir, "wifi_estate.json")))

    if not per_school.empty and per_school["median_signal"].notna().any():
        fig = px.scatter(
            per_school.dropna(subset=["median_signal", "median_throughput"]),
            x="median_signal", y="median_throughput", color="band",
            size="n_tests", opacity=0.7,
            labels={"median_signal": "Median signal strength (dBm)",
                    "median_throughput": "Median throughput (Mb/s)",
                    "band": "Band"},
            title=f"Throughput vs Wi-Fi Signal Strength, Per School {title_suffix}",
            hover_data=["giga_id_school", "phy", "median_tx_rate", "n_tests"])
        fig.update_layout(yaxis_type="log", height=500)
        plots.append(write_plotly_json(
            fig, os.path.join(out_dir, "wifi_throughput_vs_signal.json")))

    if by_band:
        d = per_school.dropna(subset=["band", "median_throughput"])
        if not d.empty:
            fig = px.box(
                d, x="band", y="median_throughput", points="all",
                labels={"band": "Band", "median_throughput": "School median throughput (Mb/s)"},
                title=f"Throughput by Wi-Fi Band {title_suffix}",
                hover_data=["giga_id_school", "phy", "n_tests"])
            fig.update_layout(yaxis_type="log", height=430)
            plots.append(write_plotly_json(
                fig, os.path.join(out_dir, "wifi_throughput_by_band.json")))

    if by_phy:
        d = per_school.dropna(subset=["phy", "median_throughput"])
        if not d.empty:
            order = ["802.11g", "802.11n", "802.11ac", "802.11ax", "802.11be"]
            cats = [p for p in order if p in set(d["phy"])]
            cats += sorted(set(d["phy"]) - set(cats))
            fig = px.box(
                d, x="phy", y="median_throughput", points="all",
                category_orders={"phy": cats},
                labels={"phy": "Wi-Fi generation",
                        "median_throughput": "School median throughput (Mb/s)"},
                title=f"Throughput by Wi-Fi Generation {title_suffix}",
                hover_data=["giga_id_school", "band", "median_tx_rate", "n_tests"])
            fig.update_layout(yaxis_type="log", height=430)
            plots.append(write_plotly_json(
                fig, os.path.join(out_dir, "wifi_throughput_by_phy.json")))

    if headroom:
        ratios = rate.loc[rate["ratio"] <= 1.0, "ratio"]
        fig = go.Figure(go.Histogram(x=ratios, nbinsx=40, marker_color="#4C78A8"))
        fig.add_vline(
            x=RADIO_LIMITED_RATIO, line_dash="dash", line_color="#E45756",
            annotation_text="plausible radio limit", annotation_position="top")
        fig.update_layout(
            title=f"Measured Throughput as a Share of the Wi-Fi PHY Rate {title_suffix}",
            xaxis_title="Throughput ÷ negotiated PHY rate",
            yaxis_title="Tests", height=430)
        plots.append(write_plotly_json(
            fig, os.path.join(out_dir, "wifi_radio_headroom.json")))

    for p in plots:
        print(f"  Wrote {p}")

    return {
        "n_matched": n_matched,
        "n_wifi_tests": n_wifi,
        "frac_wifi": n_wifi / n_matched if n_matched else 0.0,
        "n_wifi_schools": int(n_wifi_schools),
        "n_schools_reported": int(len(per_school)),
        "min_tests": MIN_TESTS,
        "estate": estate,
        "n_weak_security_schools": int(n_weak_schools),
        "headroom": headroom,
        "correlations": corr,
        "variance": variance,
        "by_band": by_band,
        "by_phy": by_phy,
        "validity": validity,
        "per_school": per_school,
    }
