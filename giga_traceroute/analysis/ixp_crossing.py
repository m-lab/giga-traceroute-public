"""
Q1: IXP Crossing Analysis
==========================
Which school traceroutes cross IXP addresses? How does crossing vary
by destination server and source ASN?
"""

import os
from collections import Counter

import db_dtypes
import pandas as pd
import numpy as np
import plotly.express as px

from giga_traceroute.core import (
    load_school_ips, filter_school_measurements, count_ixps, extract_ixps,
    iter_nodes, normalize_ixp, normalize_str,
)
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json
from giga_traceroute.asrank import fill_missing_asn_names, asn_label, has_name


def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str = "") -> dict:
    """Run IXP crossing analysis.

    Args:
        cfg: Case study configuration.
        schools: DataFrame filtered to school measurements.
        period_label: Human-readable period label for titles.

    Returns:
        Dict with keys: overall_rate, n_crossing, n_total, by_server, by_asn, ixp_list.
    """
    out_dir = cfg.plot_dir(period_label, "ixp_crossing")
    title_prefix = f"{cfg.country_name} Schools"

    schools = schools.copy()
    schools["ixp_count"] = schools["forward_updated_node_details"].apply(count_ixps)
    schools["crosses_ixp"] = schools["ixp_count"] > 0
    schools["ixps"] = schools["forward_updated_node_details"].apply(extract_ixps)

    total = len(schools)
    n_crossing = int(schools["crosses_ixp"].sum())
    overall_rate = n_crossing / total if total > 0 else 0

    print(f"\n=== Overall IXP Crossing Rate ===")
    print(f"  Tests with >= 1 IXP hop:  {n_crossing} / {total}  ({overall_rate:.1%})")

    # Source-ASN names for the table and plot: data-derived, then gap-filled
    # from CAIDA AS Rank. Nameless ASNs stay unset (rendered as their number).
    asn_names = {
        int(a): n for a, n in
        schools.dropna(subset=["src_asn"]).groupby("src_asn")["src_asn_name"].agg(
            lambda x: x.dropna().value_counts().index[0] if len(x.dropna()) else None
        ).items() if has_name(n)
    }
    fill_missing_asn_names(
        asn_names, [int(a) for a in schools["src_asn"].dropna().unique()])

    # ── By destination server ─────────────────────────────────────
    schools["is_local"] = cfg.classify_dst(schools) == "Local"
    schools["server_label"] = schools["dst_site"].apply(
        lambda s: f"{s} ({cfg.site_to_city.get(s, '')})" if cfg.site_to_city.get(s) else s
    )

    print(f"\n=== IXP Crossing Rate by Destination Server ===")
    by_server = {}
    for dst_site, group in schools.groupby("dst_site"):
        n = len(group)
        n_ixp = int(group["crosses_ixp"].sum())
        rate = n_ixp / n if n > 0 else 0
        avg_ixps = group["ixp_count"].mean()
        print(f"  {dst_site:15s}: {rate:5.1%} cross IXP  (avg {avg_ixps:.2f} IXPs)  n={n}")
        by_server[dst_site] = {"n": n, "n_ixp": n_ixp, "rate": rate, "avg_ixps": avg_ixps}

    # ── By source ASN ─────────────────────────────────────────────
    print(f"\n=== IXP Crossing Rate by Source ASN ===")
    by_asn = {}
    for src_asn, group in schools.groupby("src_asn"):
        asn_name = asn_names.get(int(src_asn)) or ""
        n = len(group)
        n_ixp = int(group["crosses_ixp"].sum())
        rate = n_ixp / n if n > 0 else 0
        # Specific IXPs crossed by this ASN's paths, counted once per test,
        # with the fraction of the ASN's tests crossing each IXP.
        ixp_test_counter = Counter()
        for ixps in group["ixps"]:
            for ixp in set(ixps):
                ixp_test_counter[ixp] += 1
        asn_ixps = [
            {"ixp": ixp, "n_tests": c, "fraction": (c / n if n > 0 else 0)}
            for ixp, c in ixp_test_counter.most_common()
        ]
        by_asn[int(src_asn)] = {
            "name": asn_name, "n": n, "n_ixp": n_ixp, "rate": rate,
            "ixps": asn_ixps,
        }

    for asn in sorted(by_asn, key=lambda a: by_asn[a]["n"], reverse=True)[:10]:
        info = by_asn[asn]
        print(f"  AS {asn:5d} ({info['name'][:40]:40s}): {info['rate']:5.1%} cross IXP  n={info['n']}")

    # ── IXPs observed ─────────────────────────────────────────────
    ixp_counter = Counter()
    ixp_countries = {}
    ixp_servers = {}
    for _, row in schools[schools["crosses_ixp"]].iterrows():
        for ixp in row["ixps"]:
            ixp_counter[ixp] += 1
        for node in iter_nodes(row["forward_updated_node_details"]):
            if not isinstance(node, dict):
                continue
            ixp = normalize_ixp(node.get("associated_ixp"))
            if ixp:
                cc = normalize_str(node.get("cc"))
                if cc:
                    ixp_countries.setdefault(ixp, set()).add(cc)
                ixp_servers.setdefault(ixp, set()).add(row["dst_site"])

    print(f"\n=== IXPs Observed ===")
    ixp_list = []
    for ixp, count in ixp_counter.most_common():
        countries = sorted(ixp_countries.get(ixp, set()))
        servers = sorted(ixp_servers.get(ixp, set()))
        print(f"  {ixp:30s}: {count} hops  countries={countries}  servers={servers}")
        ixp_list.append({"ixp": ixp, "hops": count, "countries": countries, "servers": servers})

    # ── Plots ─────────────────────────────────────────────────────
    # Heatmap: which IXPs each destination server crosses.
    # Cell = fraction of that server's tests whose forward path crosses the IXP
    # (counted once per test, even if the IXP appears on multiple hops).
    server_totals = schools.groupby("server_label").size()
    cross_records = []
    for _, row in schools.iterrows():
        for ixp in set(row["ixps"]):  # unique IXPs per test
            cross_records.append((row["server_label"], ixp))

    fname1 = f"ixp_crossing_by_server.html"
    if cross_records:
        cross = pd.DataFrame(cross_records, columns=["server_label", "ixp"])
        # counts: tests crossing each (ixp, server)
        counts = (
            cross.groupby(["ixp", "server_label"]).size()
            .unstack(fill_value=0)
            .reindex(columns=server_totals.index, fill_value=0)  # show every server
        )
        # order IXPs by overall prevalence (most-crossed at top)
        counts = counts.loc[counts.sum(axis=1).sort_values(ascending=False).index]
        frac = counts.divide(server_totals.reindex(counts.columns), axis=1)

        fig1 = px.imshow(
            frac,
            labels=dict(x="Destination Server", y="IXP",
                        color="Fraction of server's tests"),
            color_continuous_scale="Blues",
            zmin=0, zmax=1,
            aspect="auto",
            text_auto=".0%",
            title=f"IXPs Crossed by Destination Server ({title_prefix}, {period_label})",
        )
        fig1.update_coloraxes(colorbar_tickformat=".0%")
        fig1.update_xaxes(tickangle=-30)
        write_plotly_json(fig1, os.path.join(out_dir, fname1))
        print(f"\nWrote {out_dir}/{fname1}  ({frac.shape[0]} IXPs × {frac.shape[1]} servers)")
    else:
        print(f"\nNo IXP crossings observed — skipping {fname1}")

    local_schools = schools[schools["is_local"]].copy()
    if len(local_schools) > 0:
        local_schools["asn_label"] = local_schools["src_asn"].map(
            lambda a: asn_label(a, asn_names.get(int(a)))
        )
        asn_data = local_schools.groupby("asn_label").agg(
            n=("crosses_ixp", "count"), n_ixp=("crosses_ixp", "sum"),
        ).reset_index()
        asn_data["rate"] = asn_data["n_ixp"] / asn_data["n"]
        asn_data = asn_data.sort_values("rate", ascending=False)

        fig2 = px.bar(
            asn_data, x="asn_label", y="rate",
            text=asn_data["rate"].apply(lambda x: f"{x:.1%}"),
            labels={"rate": "IXP Crossing Rate", "asn_label": "Source ASN"},
            title=f"IXP Crossing by Source ASN — Local Tests ({title_prefix}, {period_label})",
        )
        fig2.update_yaxes(tickformat=".0%")
        fig2.update_xaxes(tickangle=-30)
        fname2 = f"ixp_crossing_by_asn_local.html"
        write_plotly_json(fig2, os.path.join(out_dir, fname2))
        print(f"Wrote {out_dir}/{fname2}")

    return {
        "overall_rate": overall_rate,
        "n_crossing": n_crossing,
        "n_total": total,
        "by_server": by_server,
        "by_asn": by_asn,
        "ixp_list": ixp_list,
    }
