"""
Q2: For traceroutes leaving a country to servers elsewhere, what countries
do they cross?  Are transit countries consistent?

Parameterized by a CaseStudyConfig -- no country-specific constants.
"""

import os
import socket

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter

from giga_traceroute.core import (
    iter_nodes,
    normalize_asn,
    normalize_str,
)
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json


# ---------------------------------------------------------------------------
# Pure helper functions (no config dependency)
# ---------------------------------------------------------------------------

def extract_country_path(node_details):
    """Extract ordered list of unique country codes traversed (deduplicated consecutively)."""
    countries = []
    for node in iter_nodes(node_details):
        if not isinstance(node, dict):
            continue
        cc = normalize_str(node.get("cc"))
        if cc is None:
            continue
        cc = cc.upper()  # normalize geolocation casing (e.g. "jp" -> "JP")
        if len(countries) == 0 or countries[-1] != cc:
            countries.append(cc)
    return countries


def lookup_asn_countries(asns):
    """Bulk-lookup ASN registration countries via Team Cymru whois (TCP).

    Args:
        asns: iterable of integer ASNs

    Returns:
        dict mapping ASN (int) -> 2-letter country code
    """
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
        print(f"Warning: Team Cymru lookup failed ({e}), using empty mapping")
        return {}

    mapping = {}
    # AS names are free text and not always UTF-8; only the ASN and country
    # fields are parsed, so undecodable bytes in a name are harmless.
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


def extract_as_country_path(node_details, asn_country_map):
    """Extract ordered list of AS registration countries traversed (deduplicated consecutively).

    Unlike extract_country_path which uses IP geolocation (cc field),
    this uses the registration country of each hop's ASN.
    """
    countries = []
    for node in iter_nodes(node_details):
        if not isinstance(node, dict):
            continue
        asn = normalize_asn(node.get("associated_asn"))
        if asn is None:
            continue
        cc = asn_country_map.get(asn)
        if cc is None:
            continue
        if len(countries) == 0 or countries[-1] != cc:
            countries.append(cc)
    return countries


def extract_transit_countries(node_details, src_country=None, dst_country=None):
    """Extract countries traversed that are neither source nor destination country.

    A transit country is any country in the path that is NOT the source country
    and NOT the destination country. This handles cases where the first/last
    geolocated hop may not match the actual source/destination (e.g., a Seoul
    server's first hop geolocates to HK).

    Args:
        node_details: forward_updated_node_details from HERMES
        src_country: source country code (e.g. "MN").  Required.
        dst_country: destination country code (e.g. "KR" for Seoul server).
            If None, uses the first country in the path as a fallback
            (forward path goes server -> client, so first = server side).

    Returns the set of transit countries.
    """
    path = extract_country_path(node_details)
    if not path:
        return set()

    exclude = {src_country}
    if dst_country:
        exclude.add(dst_country)
    else:
        # Fallback: assume first country in path is the destination side
        exclude.add(path[0])

    return set(path) - exclude


def compute_transit_dependency(transit_series):
    """Compute transit dependency: fraction of tests that traverse each transit country.

    Args:
        transit_series: Series of sets, each containing transit countries for one test.

    Returns:
        DataFrame with columns: transit_country, n_tests, fraction, is_dominant
    """
    total = len(transit_series)
    counter = Counter()
    for transit_set in transit_series:
        for cc in transit_set:
            counter[cc] += 1

    rows = []
    for cc, count in counter.most_common():
        rows.append({
            "transit_country": cc,
            "n_tests": count,
            "fraction": count / total if total > 0 else 0,
        })

    dep = pd.DataFrame(rows)
    if not dep.empty:
        dep["is_dominant"] = dep["fraction"] > 0.5
    return dep


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str) -> dict:
    """Run transit-country analysis for one data period.

    Args:
        cfg: Case-study configuration (country code, local sites, output dir, ...).
        schools: DataFrame of school measurements (already filtered).
        period_label: Human-readable label for this period (used in titles/filenames).

    Returns:
        dict with keys:
          geo_transit_dependency   - DataFrame
          as_transit_dependency    - DataFrame
          per_server               - dict[dst_site -> DataFrame]
          per_src_asn              - dict[src_asn -> DataFrame]
          local_transit_stats      - dict with counts / fraction
    """
    out_dir = cfg.plot_dir(period_label, "transit_countries")

    country_code = cfg.country_code
    country_name = cfg.country_name

    # Split local vs foreign based on dst_country
    schools["_dst_type"] = cfg.classify_dst(schools)
    foreign = schools[schools["_dst_type"] == "International"].copy()
    local = schools[schools["_dst_type"] == "Local"].copy()

    local_sites = sorted(local["dst_site"].unique()) if len(local) > 0 else []
    print(f"Total school measurements: {len(schools)}")
    print(f"  Local ({', '.join(local_sites)}):  {len(local)}")
    print(f"  Foreign servers:   {len(foreign)}")
    print(f"  Foreign dst_sites: {foreign['dst_site'].value_counts().to_dict()}")
    print()

    # --- Build ASN-to-registration-country mapping ---
    all_asns = set()
    for nd in schools["forward_updated_node_details"]:
        for node in iter_nodes(nd):
            if isinstance(node, dict):
                asn = normalize_asn(node.get("associated_asn"))
                if asn is not None:
                    all_asns.add(asn)
    print(f"Unique ASNs in traceroute hops: {len(all_asns)}")
    asn_country_map = lookup_asn_countries(all_asns)
    print(f"ASN registration countries resolved: {len(asn_country_map)}")
    for asn in sorted(asn_country_map):
        print(f"  AS{asn} -> {asn_country_map[asn]}")
    print()

    # --- Extract GEOLOCATION country paths ---
    foreign["country_path"] = foreign["forward_updated_node_details"].apply(
        extract_country_path
    )
    foreign["transit_countries"] = foreign.apply(
        lambda row: extract_transit_countries(
            row["forward_updated_node_details"],
            src_country=country_code,
            dst_country=row.get("dst_country"),
        ),
        axis=1,
    )
    foreign["n_transit_countries"] = foreign["transit_countries"].apply(len)
    foreign["country_path_str"] = foreign["country_path"].apply(
        lambda p: " -> ".join(p) if p else ""
    )

    # --- Also check local paths for comparison ---
    local["country_path"] = local["forward_updated_node_details"].apply(
        extract_country_path
    )
    local["transit_countries"] = local.apply(
        lambda row: extract_transit_countries(
            row["forward_updated_node_details"],
            src_country=country_code,
            dst_country=row.get("dst_country"),
        ),
        axis=1,
    )

    # --- Report: most common country paths for foreign ---
    print("=" * 70)
    print("IP GEOLOCATION TRANSIT ANALYSIS")
    print("(Based on IP geolocation of each hop)")
    print("=" * 70)
    print()
    print("=== Most Common Geo Country Paths (Foreign Servers) ===")
    path_counts = foreign["country_path_str"].value_counts().head(15)
    for path, count in path_counts.items():
        print(f"  {count:4d}  {path}")
    print()

    # --- Transit dependency for foreign servers ---
    print("=== Transit Dependency by IP Geolocation (Foreign Servers) ===")
    dep = compute_transit_dependency(foreign["transit_countries"])
    if not dep.empty:
        for _, row in dep.iterrows():
            flag = " ** DOMINANT" if row["is_dominant"] else ""
            print(
                f"  {row['transit_country']:4s}: {row['fraction']*100:5.1f}% of tests  "
                f"(n={int(row['n_tests'])}){flag}"
            )
    else:
        print("  No transit countries detected.")
    print()

    # --- Transit dependency per destination server ---
    per_server = {}
    print("=== Transit Dependency by Destination Server ===")
    for dst_site, group in foreign.groupby("dst_site"):
        print(f"\n  --- {dst_site} (n={len(group)}) ---")
        dep_site = compute_transit_dependency(group["transit_countries"])
        per_server[dst_site] = dep_site
        if dep_site.empty:
            print("    No transit countries.")
            continue
        for _, row in dep_site.iterrows():
            print(
                f"    {row['transit_country']:4s}: {row['fraction']*100:5.1f}%  "
                f"(n={int(row['n_tests'])})"
            )
    print()

    # --- Transit dependency per source ASN (for foreign) ---
    per_src_asn = {}
    print("=== Transit Dependency by Source ASN (Foreign, n>=5) ===")
    for src_asn, group in foreign.groupby("src_asn"):
        if len(group) < 5:
            continue
        asn_name = (
            group["src_asn_name"].dropna().value_counts().index[0]
            if len(group["src_asn_name"].dropna()) > 0
            else "Unknown"
        )
        print(f"\n  --- AS{int(src_asn)} ({asn_name}) -> Foreign  (n={len(group)}) ---")
        dep_asn = compute_transit_dependency(group["transit_countries"])
        per_src_asn[int(src_asn)] = dep_asn
        if dep_asn.empty:
            print("    No transit countries.")
            continue
        for _, row in dep_asn.iterrows():
            print(
                f"    {row['transit_country']:4s}: {row['fraction']*100:5.1f}%  "
                f"(n={int(row['n_tests'])})"
            )
    print()

    # --- Check: do local tests also leave the country? ---
    local_leaving = local[local["transit_countries"].apply(len) > 0]
    local_sites_str = ", ".join(sorted(cfg.local_sites))
    print(f"=== Local Tests ({local_sites_str}) That Transit Through Foreign Countries ===")
    n_local = len(local)
    n_local_leaving = len(local_leaving)
    pct_local_leaving = 100 * n_local_leaving / n_local if n_local else 0
    print(f"  {n_local_leaving} / {n_local}  ({pct_local_leaving:.1f}%)")
    dep_local = pd.DataFrame()
    if n_local_leaving > 0:
        dep_local = compute_transit_dependency(local_leaving["transit_countries"])
        for _, row in dep_local.iterrows():
            print(
                f"    {row['transit_country']:4s}: {row['fraction']*100:5.1f}%  "
                f"(n={int(row['n_tests'])})"
            )
    print()

    # =========================================================================
    # AS REGISTRATION COUNTRY analysis (parallel to geolocation above)
    # =========================================================================
    print("=" * 70)
    print("AS REGISTRATION COUNTRY TRANSIT ANALYSIS")
    print("(Based on ASN registration country, NOT IP geolocation)")
    print("=" * 70)
    print()

    # Extract AS-registration-country paths
    foreign["as_country_path"] = foreign["forward_updated_node_details"].apply(
        lambda nd: extract_as_country_path(nd, asn_country_map)
    )
    foreign["as_transit_countries"] = foreign.apply(
        lambda row: set(
            extract_as_country_path(
                row["forward_updated_node_details"], asn_country_map
            )
        )
        - {row.get("dst_country"), country_code}
        - {None},
        axis=1,
    )
    foreign["as_country_path_str"] = foreign["as_country_path"].apply(
        lambda p: " -> ".join(p) if p else ""
    )

    local["as_country_path"] = local["forward_updated_node_details"].apply(
        lambda nd: extract_as_country_path(nd, asn_country_map)
    )
    local["as_transit_countries"] = local.apply(
        lambda row: set(
            extract_as_country_path(
                row["forward_updated_node_details"], asn_country_map
            )
        )
        - {row.get("dst_country"), country_code}
        - {None},
        axis=1,
    )

    # Report: most common AS-country paths for foreign
    print("=== Most Common AS-Registration Country Paths (Foreign Servers) ===")
    as_path_counts = foreign["as_country_path_str"].value_counts().head(15)
    for path, count in as_path_counts.items():
        print(f"  {count:4d}  {path}")
    print()

    # Transit dependency (AS registration)
    print("=== Transit Dependency by AS Registration Country (Foreign Servers) ===")
    dep_as = compute_transit_dependency(foreign["as_transit_countries"])
    if not dep_as.empty:
        for _, row in dep_as.iterrows():
            flag = " ** DOMINANT" if row["is_dominant"] else ""
            print(
                f"  {row['transit_country']:4s}: {row['fraction']*100:5.1f}% of tests  "
                f"(n={int(row['n_tests'])}){flag}"
            )
    else:
        print("  No AS-registration transit countries detected.")
    print()

    # Local tests with AS-registration transit
    local_as_leaving = local[local["as_transit_countries"].apply(len) > 0]
    n_local_as_leaving = len(local_as_leaving)
    pct_local_as_leaving = 100 * n_local_as_leaving / n_local if n_local else 0
    print(f"=== Local Tests ({local_sites_str}) Crossing Foreign-Registered ASes ===")
    print(f"  {n_local_as_leaving} / {n_local}  ({pct_local_as_leaving:.1f}%)")
    dep_local_as = pd.DataFrame()
    if n_local_as_leaving > 0:
        dep_local_as = compute_transit_dependency(
            local_as_leaving["as_transit_countries"]
        )
        for _, row in dep_local_as.iterrows():
            print(
                f"    {row['transit_country']:4s}: {row['fraction']*100:5.1f}%  "
                f"(n={int(row['n_tests'])})"
            )
    print()

    # Comparison table: geolocation vs AS registration for local transit
    print("=== Comparison: Geo vs AS-Registration Transit (Local Tests) ===")
    print(f"  {'Metric':<30s} {'Geo':<20s} {'AS Registration':<20s}")
    print(
        f"  {'Tests w/ foreign transit':<30s} "
        f"{n_local_leaving:<20d} {n_local_as_leaving:<20d}"
    )
    if n_local:
        print(
            f"  {'% of local tests':<30s} "
            f"{pct_local_leaving:<20.1f} "
            f"{pct_local_as_leaving:<20.1f}"
        )
    print()

    # --- Plot: Transit dependency bar chart (AS registration) ---
    if not dep_as.empty:
        fig_as = px.bar(
            dep_as,
            x="transit_country",
            y="fraction",
            text="n_tests",
            labels={
                "transit_country": "Transit Country (AS Registration)",
                "fraction": "Fraction of Foreign Tests",
            },
            title=f"Transit Country Dependency by AS Registration "
            f"({country_code} -> Foreign Servers, {period_label})",
        )
        fig_as.update_traces(texttemplate="n=%{text}", textposition="outside")
        fig_as.update_yaxes(tickformat=".0%")
        fname = f"transit_dependency_as_registration_{period_label}.html"
        write_plotly_json(fig_as, os.path.join(out_dir, fname))
        print(f"Wrote {out_dir}/{fname}")

    # --- Plot: Transit dependency bar chart ---
    if not dep.empty:
        fig = px.bar(
            dep,
            x="transit_country",
            y="fraction",
            text="n_tests",
            labels={
                "transit_country": "Transit Country",
                "fraction": "Fraction of Foreign Tests",
            },
            title=f"Transit Country Dependency "
            f"({country_code} -> Foreign Servers, {period_label})",
        )
        fig.update_traces(texttemplate="n=%{text}", textposition="outside")
        fig.update_yaxes(tickformat=".0%")
        fname = f"transit_dependency_{period_label}.html"
        write_plotly_json(fig, os.path.join(out_dir, fname))
        print(f"Wrote {out_dir}/{fname}")

    # --- Sankey: home country -> transit countries -> server country ---
    # Traceroutes are measured server -> client, so we reverse each path to read
    # client(home) -> ... -> server. The server's own country is rendered as a
    # distinct node ("<CC> · server") so flows leaving the home country stand out.
    # Includes BOTH foreign and local (domestic) servers, so the home-country
    # server (e.g. "MN · server") appears too.
    flows = pd.concat([foreign, local]) if len(local) else foreign
    if len(flows) > 0:
        home = country_code
        link_counter = Counter()
        for _, row in flows.iterrows():
            cp = extract_country_path(row["forward_updated_node_details"])
            dstc = normalize_str(row.get("dst_country"))
            dstc = dstc.upper() if dstc else None
            # paths are stored server -> client; reverse to read home -> server
            seen, transit = set(), []
            for c in reversed(cp):
                if c == home or c == dstc or c in seen:
                    continue
                seen.add(c)
                transit.append(c)
            server_label = f"{dstc} · server" if dstc else "server"
            seq = [home] + transit + [server_label]
            for a, b in zip(seq, seq[1:]):
                link_counter[(a, b)] += 1

        if link_counter:
            labels = []
            def _idx(lbl):
                if lbl not in labels:
                    labels.append(lbl)
                return labels.index(lbl)

            sources, targets, values, link_labels = [], [], [], []
            for (src, dst), count in link_counter.most_common():
                sources.append(_idx(src))
                targets.append(_idx(dst))
                values.append(count)
                link_labels.append(f"{src} -> {dst}: {count}")

            # Classify each node into a column: home (left) / transit (mid) /
            # server (right), then lay them out so server nodes sit on the right
            # and are spread vertically (no overlapping labels).
            def _col(lbl):
                if lbl == home:
                    return 0
                return 2 if lbl.endswith("server") else 1
            tot = Counter()
            for s, t, v in zip(sources, targets, values):
                tot[s] += v
                tot[t] += v
            col_x = {0: 0.001, 1: 0.5, 2: 0.999}
            node_x = [0.0] * len(labels)
            node_y = [0.0] * len(labels)
            for c in (0, 1, 2):
                members = sorted(
                    [i for i, l in enumerate(labels) if _col(l) == c],
                    key=lambda j: -tot[j],
                )
                for rank, j in enumerate(members):
                    node_x[j] = col_x[c]
                    node_y[j] = (rank + 1) / (len(members) + 1)

            node_colors = []
            for lbl in labels:
                if lbl == home:
                    node_colors.append("#1f3a5f")        # home country (blue)
                elif lbl.endswith("server"):
                    node_colors.append("#7a1f1f")        # server country (red)
                else:
                    node_colors.append("#c8a44d")        # transit (amber)

            fig_sankey = go.Figure(
                go.Sankey(
                    arrangement="snap",
                    node=dict(
                        label=labels,
                        color=node_colors,
                        x=node_x,
                        y=node_y,
                        pad=30,
                        thickness=18,
                    ),
                    link=dict(
                        source=sources,
                        target=targets,
                        value=values,
                        label=link_labels,
                    ),
                )
            )
            fig_sankey.update_layout(
                title=f"Country-Level Path Flow "
                f"({country_code} schools → server country, {period_label})"
                f"<br><sub>left: home ({home}) · middle: transit countries "
                f"· right: server country (incl. the domestic {home} server)</sub>",
                font_size=12,
                height=560,
            )
            fname = f"transit_country_sankey_{period_label}.html"
            write_plotly_json(fig_sankey, os.path.join(out_dir, fname))
            print(f"Wrote {out_dir}/{fname}")

    # --- Assemble results dict ---
    results = {
        "geo_transit_dependency": dep,
        "as_transit_dependency": dep_as,
        "per_server": per_server,
        "per_src_asn": per_src_asn,
        "local_transit_stats": {
            "n_local": n_local,
            "n_local_leaving_geo": n_local_leaving,
            "pct_local_leaving_geo": pct_local_leaving,
            "geo_dep": dep_local,
            "n_local_leaving_as": n_local_as_leaving,
            "pct_local_leaving_as": pct_local_as_leaving,
            "as_dep": dep_local_as,
        },
    }
    return results
