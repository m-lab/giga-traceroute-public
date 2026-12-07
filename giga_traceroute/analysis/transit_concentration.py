"""
International Transit Concentration Analysis
=============================================
Quantifies a country's reliance on a small number of transit providers
for international connectivity. Computes per-measurement transit ASNs,
concentration metrics (HHI, top-N share), and generates visualizations.
"""

import os
import socket
from collections import Counter

import db_dtypes
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from giga_traceroute.core import (
    load_school_ips, filter_school_measurements, extract_as_path,
    extract_hops, iter_nodes, normalize_asn, normalize_str,
)
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json
from giga_traceroute.asrank import fill_missing_asn_names, asn_label


# ── Helpers (reusable, no country-specific logic) ─────────────────

def lookup_asn_countries(asns):
    """Bulk-lookup ASN registration countries via Team Cymru whois (TCP)."""
    asn_list = sorted(set(int(a) for a in asns if a is not None))
    if not asn_list:
        return {}
    query_lines = ["begin", "verbose"] + [f"AS{a}" for a in asn_list] + ["end"]
    query = "\n".join(query_lines) + "\n"
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(15)
        s.connect(("whois.cymru.com", 43))
        s.sendall(query.encode())
        response = b""
        while True:
            data = s.recv(4096)
            if not data:
                break
            response += data
        s.close()
    except (socket.error, socket.timeout) as e:
        print(f"Warning: Team Cymru lookup failed ({e})")
        return {}
    mapping = {}
    # AS names are free text and not always UTF-8; only ASN and country are parsed.
    for line in response.decode("utf-8", errors="replace").splitlines():
        if line.startswith("Bulk") or not line.strip():
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 2:
            try:
                asn = int(parts[0])
                cc = parts[1].strip().upper()
                if len(cc) == 2:
                    mapping[asn] = cc
            except ValueError:
                continue
    return mapping


def lookup_asn_names_from_data(df):
    """Build ASN -> name mapping from src_asn_name + hop org names."""
    names = {}
    for _, row in df[["src_asn", "src_asn_name"]].dropna().drop_duplicates().iterrows():
        names[int(row["src_asn"])] = row["src_asn_name"]
    for nd in df["forward_updated_node_details"]:
        for node in iter_nodes(nd):
            if not isinstance(node, dict):
                continue
            asn = normalize_asn(node.get("associated_asn"))
            org = normalize_str(node.get("associated_peeringdb_name") or node.get("associated_org"))
            if asn and org and asn not in names:
                names[asn] = org
    return names


def extract_transit_asns(node_details, src_asn, dst_asn, server_hosting_asns):
    """Extract transit ASNs (excluding source, destination, and server hosting infra)."""
    as_path = extract_as_path(node_details)
    if not as_path:
        return []
    exclude = {src_asn, dst_asn} | server_hosting_asns
    transit = []
    for asn in as_path:
        if asn not in exclude:
            if len(transit) == 0 or transit[-1] != asn:
                transit.append(asn)
    return transit


def _valid_cc(cc):
    return isinstance(cc, str) and len(cc.strip()) == 2


def egress_asns(node_details, src_asn, dst_asn, server_hosting_asns, src_cc, asn_countries):
    """Egress ASNs for one measurement (any value may be None).

      first          - first transit ASN (upstream operator)
      foreign_asn    - first transit ASN registered outside src_cc (ownership)
      out_of_country - first transit ASN at a hop geolocated outside src_cc

    ``first`` and ``foreign_asn`` come from the resolved AS path
    (``extract_transit_asns``), which fills domestic ASNs that per-hop
    annotations often miss. ``out_of_country`` needs the physical hop location,
    so it walks the hops and uses their geolocated country.
    """
    src = (src_cc or "").strip().upper()
    exclude = {src_asn, dst_asn} | set(server_hosting_asns)

    transit = extract_transit_asns(node_details, src_asn, dst_asn, server_hosting_asns)
    first = transit[0] if transit else None
    foreign_asn = None
    for asn in transit:
        reg = asn_countries.get(asn)
        if _valid_cc(reg) and reg.strip().upper() != src:
            foreign_asn = asn
            break

    out_of_country = None
    for h in extract_hops(node_details):
        asn = h.get("asn")
        if asn is None or asn in exclude:
            continue
        cc = h.get("cc")
        if _valid_cc(cc) and cc.strip().upper() != src:
            out_of_country = asn
            break

    return {"first": first, "out_of_country": out_of_country, "foreign_asn": foreign_asn}


def compute_hhi(counter):
    """Compute Herfindahl-Hirschman Index."""
    total = sum(counter.values())
    if total == 0:
        return 0
    return sum((count / total) ** 2 for count in counter.values())


def shorten_name(name, max_len=30):
    if name is None:
        return "Unknown"
    name = str(name).split(",")[0].split("(")[0].strip()
    return name[:max_len - 1] + "." if len(name) > max_len else name


# ── Single-period analysis ────────────────────────────────────────

def sankey_links(cfg, foreign) -> Counter:
    """First-transit Sankey links (source AS -> first transit -> server site).

    Computed per period inside ``analyze_period`` so the result holds this small
    Counter rather than the international rows it was derived from; keeping those
    frames for every period is what exhausted memory on large countries.
    """
    link_counter = Counter()
    for _, row in foreign.iterrows():
        src = int(row["src_asn"])
        dst_site = row["dst_site"]
        transits = extract_transit_asns(
            row["forward_updated_node_details"],
            normalize_asn(row["src_asn"]), normalize_asn(row["dst_asn"]),
            cfg.server_hosting_asns,
        )
        if transits:
            first_transit = transits[0]
            link_counter[(f"AS{src}", f"transit:AS{first_transit}")] += 1
            link_counter[(f"transit:AS{first_transit}", dst_site)] += 1
        else:
            link_counter[(f"AS{src}", dst_site)] += 1
    return link_counter


def analyze_period(cfg, schools, period_label, asn_names, asn_countries):
    """Run transit concentration for one period. Returns results dict or None."""
    foreign = schools[cfg.classify_dst(schools) == "International"].copy()

    if len(foreign) == 0:
        print(f"  [{period_label}] No international tests found.")
        return None

    hosting_asns = cfg.server_hosting_asns

    foreign["transit_asns"] = foreign.apply(
        lambda r: set(extract_transit_asns(
            r["forward_updated_node_details"],
            normalize_asn(r["src_asn"]),
            normalize_asn(r["dst_asn"]),
            hosting_asns,
        )),
        axis=1,
    )
    foreign["n_transit_asns"] = foreign["transit_asns"].apply(len)

    transit_counter = Counter()
    for asn_set in foreign["transit_asns"]:
        for asn in asn_set:
            transit_counter[asn] += 1

    total = len(foreign)

    rows = []
    for asn, count in transit_counter.most_common():
        name = shorten_name(asn_names.get(asn))
        name = "" if name == "Unknown" else name   # nameless -> bare AS number
        cc = asn_countries.get(asn, "??")
        rows.append({
            "asn": asn, "name": name, "country": cc,
            "n_tests": count, "fraction": count / total,
            "label": asn_label(asn, name, cc),
        })
    transit_df = pd.DataFrame(rows)

    hhi = compute_hhi(transit_counter)
    top1_share = transit_df.iloc[0]["fraction"] if len(transit_df) > 0 else 0
    # head(3) already returns min(3, len) rows; guard len==0 (empty df has no
    # "fraction" column, so indexing it would KeyError) for sparse-transit periods.
    top3_share = transit_df.head(3)["fraction"].sum() if len(transit_df) > 0 else 0

    # Per-test egress ASNs (three partition variants) + chokepoint coverage
    egress_series = foreign.apply(
        lambda r: egress_asns(
            r["forward_updated_node_details"],
            normalize_asn(r["src_asn"]), normalize_asn(r["dst_asn"]),
            hosting_asns, cfg.country_code, asn_countries),
        axis=1,
    )
    foreign["egress_first"] = [e["first"] for e in egress_series]
    foreign["egress_out"] = [e["out_of_country"] for e in egress_series]
    foreign["egress_foreign"] = [e["foreign_asn"] for e in egress_series]

    def _egress_stats(col):
        ctr = Counter(int(v) for v in foreign[col] if pd.notna(v))
        n_def = sum(ctr.values())
        top = ctr.most_common(1)
        return {
            "hhi": compute_hhi(ctr),
            "top1_share": (top[0][1] / n_def) if n_def else 0.0,
            "top1_asn": int(top[0][0]) if top else None,
            "n_defined": n_def,
            "n_none": len(foreign) - n_def,
        }

    egress = {
        "first": _egress_stats("egress_first"),
        "out_of_country": _egress_stats("egress_out"),
        "foreign_asn": _egress_stats("egress_foreign"),
    }
    chokepoint_asn = int(transit_df.iloc[0]["asn"]) if len(transit_df) else None
    chokepoint_coverage = float(top1_share)

    per_src = {}
    for src_asn, group in foreign.groupby("src_asn"):
        if len(group) < 5:
            continue
        src_counter = Counter()
        for asn_set in group["transit_asns"]:
            for asn in asn_set:
                src_counter[asn] += 1
        eg_ctr = Counter(int(v) for v in group["egress_first"] if pd.notna(v))
        per_src[int(src_asn)] = {
            "n": len(group), "counter": src_counter,
            "egress_counter": eg_ctr,
            "hhi": compute_hhi(src_counter),
            "egress_hhi": compute_hhi(eg_ctr),
            "n_unique_transit": len(src_counter),
        }

    # Print summary
    print(f"\n{'='*70}")
    print(f"  TRANSIT CONCENTRATION — {period_label}")
    print(f"{'='*70}")
    print(f"  International tests: {total:,}")
    print(f"  Unique transit ASNs: {len(transit_counter)}")
    print(f"  HHI (concentration): {hhi:.4f}  (1.0 = single provider, <0.25 = competitive)")
    print(f"  Top-1 transit share: {top1_share:.1%}")
    print(f"  Top-3 transit share: {top3_share:.1%}")
    print()

    print("  Transit ASN ranking:")
    print(f"  {'Rank':>4s}  {'ASN':>7s}  {'Organization':30s}  {'Reg':>3s}  {'Tests':>7s}  {'Share':>7s}")
    for i, (_, row) in enumerate(transit_df.iterrows()):
        print(f"  {i+1:4d}  AS{int(row['asn']):>5d}  {row['name']:30s}  {row['country']:>3s}  "
              f"{int(row['n_tests']):7d}  {row['fraction']:7.1%}")
    print()

    print("  Per source ASN:")
    print(f"  {'Source ASN':35s}  {'n Intl':>7s}  {'Unique Transit':>14s}  {'HHI':>6s}  {'Top transit ASN':30s}")
    for src_asn in sorted(per_src):
        info = per_src[src_asn]
        src_name = shorten_name(asn_names.get(src_asn))
        top_transit = info["counter"].most_common(1)
        top_label = f"AS{top_transit[0][0]} ({top_transit[0][1] / info['n']:.0%})" if top_transit else "none"
        print(f"  AS{src_asn} ({src_name:27s})  {info['n']:7d}  {info['n_unique_transit']:14d}  "
              f"{info['hhi']:6.3f}  {top_label}")
    print()

    return {
        "period": period_label,
        "n_international": total,
        "transit_df": transit_df,
        "transit_counter": transit_counter,
        "hhi": hhi,                     # alias, retained for back-compat
        "appearance_hhi": hhi,          # old appearance-based value (not headline)
        "chokepoint_asn": chokepoint_asn,
        "chokepoint_coverage": chokepoint_coverage,
        "egress": egress,
        "top1_share": top1_share,
        "top3_share": top3_share,
        "per_src": per_src,
        "sankey_links": sankey_links(cfg, foreign),
    }


# ── Plots ─────────────────────────────────────────────────────────

def make_plots(cfg, results, asn_names, asn_countries):
    """Generate visualizations from results of multiple periods."""
    out_dir = cfg.plot_dir("cross_period", "transit_concentration")
    title_prefix = f"{cfg.country_name} Schools"

    # Plot 1: Transit ASN share bar chart
    frames = []
    for r in results:
        # Skip periods with no transit ASNs: an empty transit_df has no
        # "fraction"/"asn" columns, so concatenating it below would drop those
        # columns and make px.bar(y="fraction") KeyError (sparse-data countries).
        if r is None or len(r["transit_df"]) == 0:
            continue
        top = r["transit_df"].head(10).copy()
        top["period"] = r["period"]
        top["asn_label"] = top.apply(
            lambda row: (f"AS{int(row['asn'])}\n{row['name']}\n({row['country']})"
                         if row['name'] else f"AS{int(row['asn'])}\n({row['country']})"), axis=1
        )
        frames.append(top)

    if frames:
        combined = pd.concat(frames, ignore_index=True)
        fig = px.bar(
            combined, x="asn_label", y="fraction", color="period",
            barmode="group",
            text=combined["fraction"].apply(lambda x: f"{x:.1%}"),
            labels={"fraction": "Share of Intl Tests", "asn_label": "Transit ASN", "period": "Period"},
            title=f"International Transit ASN Concentration ({title_prefix})",
        )
        fig.update_yaxes(tickformat=".0%")
        fig.update_layout(xaxis_tickangle=-30, height=500,
                          legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
        fname = f"transit_asn_concentration.html"
        print(f"Wrote {write_plotly_json(fig, os.path.join(out_dir, fname))}")

    # Plot 2: Per source-ASN HHI
    hhi_rows = []
    for r in results:
        if r is None:
            continue
        for src_asn, info in r["per_src"].items():
            hhi_rows.append({
                "src_label": asn_label(src_asn, shorten_name(asn_names.get(src_asn))),
                "src_asn": src_asn, "hhi": info["egress_hhi"],
                "n_intl": info["n"], "period": r["period"],
            })
    if hhi_rows:
        hhi_df = pd.DataFrame(hhi_rows)
        fig_hhi = px.bar(
            hhi_df.sort_values(["src_asn", "period"]),
            x="src_label", y="hhi", color="period", barmode="group",
            text=hhi_df.sort_values(["src_asn", "period"])["hhi"].apply(lambda x: f"{x:.2f}"),
            labels={"hhi": "Egress HHI (first-transit)", "src_label": "Source ASN", "period": "Period"},
            title=f"Egress Concentration (first-transit HHI) by Source ASN ({title_prefix})",
        )
        fig_hhi.add_hline(y=0.25, line_dash="dash", line_color="green",
                          annotation_text="Concentrated threshold (0.25)")
        fig_hhi.update_layout(xaxis_tickangle=-30, height=500,
                              legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
        fname = f"transit_hhi_by_asn.html"
        print(f"Wrote {write_plotly_json(fig_hhi, os.path.join(out_dir, fname))}")

    # Plot 3: Sankey per period
    for r in results:
        if r is None:
            continue
        link_counter = r["sankey_links"]
        if not link_counter:
            continue

        all_nodes = sorted(set(n for pair in link_counter for n in pair))
        node_to_idx = {n: i for i, n in enumerate(all_nodes)}
        node_colors = []
        node_labels = []
        for n in all_nodes:
            if n.startswith("transit:"):
                node_colors.append("rgba(255, 127, 14, 0.8)")
                asn_num = int(n.split("AS")[1])
                name = shorten_name(asn_names.get(asn_num), 20)
                cc = asn_countries.get(asn_num, "??")
                node_labels.append(asn_label(asn_num, name, cc))
            elif n.startswith("AS"):
                node_colors.append("rgba(31, 119, 180, 0.8)")
                asn_num = int(n[2:])
                node_labels.append(asn_label(asn_num, shorten_name(asn_names.get(asn_num), 20)))
            else:
                node_colors.append("rgba(44, 160, 44, 0.8)")
                node_labels.append(n)

        sources, targets, values = [], [], []
        for (s, t), v in link_counter.most_common():
            sources.append(node_to_idx[s])
            targets.append(node_to_idx[t])
            values.append(v)

        fig_sankey = go.Figure(go.Sankey(
            node=dict(label=node_labels, pad=15, thickness=20, color=node_colors),
            link=dict(source=sources, target=targets, value=values),
        ))
        period_tag = r["period"].lower().replace(" ", "_").replace("+", "plus")
        fig_sankey.update_layout(
            title=f"International Transit Flow — {r['period']}<br>"
                  f"<sub>Blue = source ASN, Orange = transit ASN, Green = destination</sub>",
            font_size=11, height=600,
        )
        fname = f"transit_sankey_{period_tag}.html"
        print(f"Wrote {write_plotly_json(fig_sankey, os.path.join(out_dir, fname))}")

    # Plot 4: Treemap per period
    for r in results:
        # Empty transit_df -> columnless top; apply(axis=1) below would raise
        # "Cannot set a DataFrame without columns" (sparse-data countries).
        if r is None or len(r["transit_df"]) == 0:
            continue
        top = r["transit_df"].head(10).copy()
        top["label"] = top.apply(
            lambda row: (f"AS{int(row['asn'])}<br>{row['name']}<br>({row['country']})<br>{row['fraction']:.1%}"
                         if row['name'] else f"AS{int(row['asn'])}<br>({row['country']})<br>{row['fraction']:.1%}"),
            axis=1,
        )
        fig_tree = px.treemap(
            top, path=["label"], values="n_tests",
            color="fraction", color_continuous_scale="Reds",
            title=f"Transit ASN Market Share — {r['period']}",
        )
        fig_tree.update_layout(height=450)
        period_tag = r["period"].lower().replace(" ", "_").replace("+", "plus")
        fname = f"transit_treemap_{period_tag}.html"
        print(f"Wrote {write_plotly_json(fig_tree, os.path.join(out_dir, fname))}")


# ── Multi-period entry point (called from run_analysis) ───────────

def run_multi_period(cfg: CaseStudyConfig, period_labels=None) -> dict:
    """Run transit concentration across data periods in the config.

    Two passes, each holding one period in memory at a time. The first collects
    the ASNs and data-derived names of every period, which the global registry
    lookup needs before any period can be analysed; the second reloads each
    period and analyses it. This used to keep every period's frame alive between
    the passes, and for Uzbekistan that exhausted the CI runner's memory on every
    monthly refresh. Reloading is safe because ``load_period_data`` is
    deterministic, including the stratified sample of an oversized month.

    ``period_labels`` optionally restricts to a subset (used by ``--period``).
    """
    import gc

    all_asns = set()
    asn_names = {}

    periods = cfg.data_periods
    if period_labels is not None:
        wanted = set(period_labels)
        periods = [p for p in cfg.data_periods if p.label in wanted]

    for period in periods:
        df = cfg.load_period_data(period)
        for nd in df["forward_updated_node_details"]:
            for node in iter_nodes(nd):
                if isinstance(node, dict):
                    asn = normalize_asn(node.get("associated_asn"))
                    if asn:
                        all_asns.add(asn)
        all_asns.update(df["src_asn"].dropna().astype(int).unique())
        all_asns.update(df["dst_asn"].dropna().astype(int).unique())
        asn_names.update(lookup_asn_names_from_data(df))
        del df
        gc.collect()

    print(f"\nLooking up {len(all_asns)} ASN registrations...")
    asn_countries = lookup_asn_countries(all_asns)
    # Fill names the data lacks from CAIDA AS Rank (org name); data names win.
    before = sum(1 for a in all_asns if asn_names.get(a))
    fill_missing_asn_names(asn_names, all_asns)
    print(f"  ASN names: {before} from data, "
          f"{sum(1 for a in all_asns if asn_names.get(a)) - before} added from AS Rank")

    results = []
    for period in periods:
        df = cfg.load_period_data(period)
        school_ips = cfg.load_school_ips_for_period(period)
        schools = filter_school_measurements(df, school_ips)
        del df
        r = analyze_period(cfg, schools, period.label, asn_names, asn_countries)
        del schools
        gc.collect()
        if r is not None:
            results.append(r)

    make_plots(cfg, results, asn_names, asn_countries)

    return {
        "periods": {r["period"]: r for r in results},
        "asn_countries": asn_countries,
        "asn_names": asn_names,
    }
