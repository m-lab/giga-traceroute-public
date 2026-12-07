"""
Geographic + Logical Path Map Visualization
=============================================
Generates interactive maps showing both the physical geographic routing
and the logical AS-level path for representative traceroutes from
Mongolian schools to each destination server.

Inspired by the HERMES visual_interface.py patterns:
 - DBSCAN node collapsing for nearby hops
 - Multi-row logical view (IP / AS / Org / City / RTT by TTL)
 - Dashed line connecting last hop to client
 - ASN-based coloring throughout
"""

import os

import db_dtypes
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from collections import Counter, OrderedDict
from sklearn.cluster import DBSCAN
from geopy.distance import geodesic
from giga_traceroute.core import (
    load_school_ips, filter_school_measurements, extract_hops,
    extract_as_path, iter_nodes, normalize_asn, normalize_str,
    haversine_km,
)
from giga_traceroute.plotting import write_plotly_json
from giga_traceroute.asrank import fill_missing_asn_names

SCHOOL_CSV = os.environ.get("GIGA_SCHOOL_CSV", "data/Mongolia_school.csv")
OUT_DIR = "plots"

PARQUET_OCT = os.environ.get("GIGA_PARQUET_OCT", "cache/hermes_broad_MN_2025-10-01_to_2025-10-31.parquet")
PARQUET_NOV = os.environ.get("GIGA_PARQUET_NOV", "cache/giga_MN.parquet")

SERVER_HOSTING_ASNS = {396982, 15169}

# Geographic viewport (overridable by callers, e.g. from a config's
# map_viewport). Defaults are tuned for the Mongolia region.
GEO_CENTER = dict(lat=40, lon=90)
GEO_LAT_RANGE = [10, 65]
GEO_LON_RANGE = [25, 150]

# Color palette
ASN_COLORS = {
    15169: "#4285F4", 396982: "#4285F4",
    45204: "#FF6D01", 17882: "#0F9D58", 10076: "#AB47BC",
    9934: "#F4511E", 9484: "#00ACC1", 55805: "#E91E63",
    14593: "#212121", 2914: "#FFC107", 10099: "#795548",
    38805: "#607D8B", 10219: "#9C27B0", 139089: "#8BC34A",
    6762: "#FF5722", 1299: "#3F51B5", 38193: "#009688",
    152605: "#009688", 56301: "#8D6E63",
    58439: "#CDDC39", 58625: "#FF9800", 24559: "#03A9F4",
}
DEFAULT_COLOR = "#9E9E9E"

PATH_COLORS = [
    "#0F9D58",  # green - domestic
    "#212121",  # black - starlink
    "#4285F4",  # blue - intl standard
    "#F4511E",  # red - MT japan
    "#AB47BC",  # purple - ERDEMNET
    "#009688",  # teal - lahore
]
PATH_DASHES = ["solid", "dash", "dot", "dashdot", "longdash", "longdashdot"]


def asn_color(asn):
    return ASN_COLORS.get(asn, DEFAULT_COLOR)


def shorten_name(name, max_len=25):
    if name is None:
        return "Unknown"
    name = str(name).split(",")[0].split("(")[0].strip()
    return name[:max_len - 1] + "." if len(name) > max_len else name


def get_asn_names(df):
    names = {}
    seen_asns = set()
    for _, row in df[["src_asn", "src_asn_name"]].dropna().drop_duplicates().iterrows():
        names[int(row["src_asn"])] = shorten_name(row["src_asn_name"])
    for a in df["src_asn"].dropna():
        seen_asns.add(int(a))
    for nd in df["forward_updated_node_details"]:
        for node in iter_nodes(nd):
            if not isinstance(node, dict):
                continue
            asn = normalize_asn(node.get("associated_asn"))
            if asn:
                seen_asns.add(asn)
            org = normalize_str(node.get("associated_peeringdb_name") or node.get("associated_org"))
            if asn and org and asn not in names:
                names[asn] = shorten_name(org)
    # Fill names the data lacks from CAIDA AS Rank (org name, shortened for
    # display); data names above and the curated overrides below both win.
    fill_missing_asn_names(names, seen_asns, transform=shorten_name)
    names.update({
        15169: "Google", 396982: "Google M-Lab", 2914: "NTT",
        10099: "ChinaNet HK", 45204: "Gemnet", 14593: "Starlink",
        6762: "Sparkle", 1299: "Arelion", 38193: "Trans World (PK)",
        152605: "Lahore Server", 56301: "Nat. Data Center",
    })
    return names


def extract_geo_hops(row):
    hops = extract_hops(row["forward_updated_node_details"])
    geo = []
    for h in hops:
        lat, lon = h.get("lat"), h.get("lon")
        if lat is not None and lon is not None and not (lat == 0 and lon == 0):
            geo.append(h)
    return geo


def collapse_nearby_hops(hops, threshold_km=50):
    """Collapse geographically close hops using DBSCAN (like HERMES)."""
    if len(hops) < 2:
        return hops
    coords = np.array([[h["lat"], h["lon"]] for h in hops])
    db = DBSCAN(eps=threshold_km / 6371, min_samples=1, metric="haversine").fit(np.radians(coords))
    clusters = {}
    for i, label in enumerate(db.labels_):
        clusters.setdefault(label, []).append(i)
    # Keep one representative per cluster (first in path order)
    collapsed = []
    seen_clusters = set()
    for i, h in enumerate(hops):
        cl = db.labels_[i]
        if cl not in seen_clusters:
            seen_clusters.add(cl)
            # Use mean lat/lon for the cluster, but keep first hop's metadata
            members = clusters[cl]
            h_copy = dict(h)
            h_copy["lat"] = np.mean([hops[j]["lat"] for j in members])
            h_copy["lon"] = np.mean([hops[j]["lon"] for j in members])
            # Collect all places/ASNs in cluster for hover
            places = [hops[j].get("place") for j in members if hops[j].get("place")]
            h_copy["cluster_places"] = ", ".join(dict.fromkeys(places))
            h_copy["cluster_size"] = len(members)
            collapsed.append(h_copy)
    return collapsed


def select_representative_paths(schools, asn_names):
    """Select representative traceroutes for each key path type."""
    paths = OrderedDict()

    def pick_median(subset, label):
        if len(subset) == 0:
            return None
        subset = subset.copy()
        subset["_nhops"] = subset["forward_updated_node_details"].apply(
            lambda nd: len(extract_hops(nd))
        )
        subset = subset[subset["_nhops"] > 2]
        if len(subset) == 0:
            return None
        median_hops = subset["_nhops"].median()
        idx = (subset["_nhops"] - median_hops).abs().idxmin()
        return subset.loc[idx]

    for label, filt in [
        ("Domestic: Univision → UB",
         lambda s: s[(s["dst_site"] == "uln10076") & (s["src_asn"] == 17882)]),
        ("Domestic: Starlink → Tokyo → UB",
         lambda s: s[(s["dst_site"] == "uln10076") & (s["src_asn"] == 14593)]),
        ("International: Univision → HK → Seoul",
         lambda s: s[(s["dst_site"] == "icn02") & (s["src_asn"] == 17882)]),
        ("International: Mongolia Telecom → JP → Seoul",
         lambda s: s[(s["dst_site"] == "icn02") & (s["src_asn"] == 9934)]),
        ("International: ERDEMNET → HK → Seoul",
         lambda s: s[(s["dst_site"] == "icn02") & (s["src_asn"] == 10076)]),
        ("International: ERDEMNET → Lahore",
         lambda s: s[s["dst_site"] == "lhe152605"]),
    ]:
        r = pick_median(filt(schools), label)
        if r is not None:
            paths[label] = r
    return paths


# ===========================================================================
# Geographic Map
# ===========================================================================

def build_geographic_map(paths, asn_names, title, filename, row_meta=None):
    """Geographic map with collapsed nodes, city labels, and dashed client link."""
    fig = go.Figure()

    for i, (label, row) in enumerate(paths.items()):
        hops = extract_geo_hops(row)
        if not hops:
            continue

        collapsed = collapse_nearby_hops(hops, threshold_km=80)
        color = PATH_COLORS[i % len(PATH_COLORS)]
        dash = PATH_DASHES[i % len(PATH_DASHES)]

        lats = [h["lat"] for h in collapsed]
        lons = [h["lon"] for h in collapsed]

        # Hover text
        hover = []
        for h in collapsed:
            asn = h.get("asn")
            asn_label = f"AS{asn} ({asn_names.get(asn, '?')})" if asn else "?"
            place = h.get("cluster_places") or h.get("place", "?")
            rtt = h.get("rtt")
            rtt_str = f"{rtt:.1f} ms" if rtt else "?"
            hover.append(
                f"<b>{place}</b> ({h.get('cc', '?')})<br>"
                f"ASN: {asn_label}<br>"
                f"RTT: {rtt_str}<br>"
                f"TTL: {h.get('ttl', '?')}"
            )

        # City text labels (short)
        text_labels = []
        for h in collapsed:
            place = h.get("place", "")
            cc = h.get("cc", "")
            if place and len(place) > 20:
                place = place.split("-")[0]
            text_labels.append(f"{place}" if place else cc)

        # Path line
        fig.add_trace(go.Scattergeo(
            lat=lats, lon=lons,
            mode="lines",
            line=dict(width=3, color=color, dash=dash),
            name=label,
            legendgroup=label,
            hoverinfo="skip",
        ))

        # Hop markers with ASN colors + text labels
        point_colors = [asn_color(h.get("asn")) for h in collapsed]
        point_sizes = [10 if h.get("asn") in SERVER_HOSTING_ASNS else 8 for h in collapsed]
        # Make endpoints larger
        if point_sizes:
            point_sizes[0] = 12
            point_sizes[-1] = 12

        fig.add_trace(go.Scattergeo(
            lat=lats, lon=lons,
            mode="markers+text",
            marker=dict(size=point_sizes, color=point_colors,
                        line=dict(width=1, color="white")),
            text=text_labels,
            textposition="top center",
            textfont=dict(size=9, color=color),
            hovertext=hover,
            hoverinfo="text",
            name=label + " (hops)",
            legendgroup=label,
            showlegend=False,
        ))

        # Dashed line to client location (if last hop is far)
        src_lat, src_lon = row.get("src_lat"), row.get("src_lon")
        if src_lat and src_lon and collapsed:
            last = collapsed[-1]
            dist = haversine_km(last["lat"], last["lon"], src_lat, src_lon)
            if dist and dist > 50:
                src_city = normalize_str(row.get("src_city")) or "Client"
                fig.add_trace(go.Scattergeo(
                    lat=[last["lat"], src_lat],
                    lon=[last["lon"], src_lon],
                    mode="lines+markers+text",
                    line=dict(width=2, color=color, dash="dot"),
                    marker=dict(size=[0, 10], color=color, symbol=["circle", "star"]),
                    text=["", f"Client: {src_city}"],
                    textposition="top center",
                    textfont=dict(size=8, color=color),
                    hoverinfo="skip",
                    showlegend=False,
                    legendgroup=label,
                ))

    fig.update_geos(
        showcountries=True, countrycolor="rgb(204,204,204)",
        showland=True, landcolor="rgb(243,243,243)",
        showocean=True, oceancolor="rgb(210,230,250)",
        showlakes=True, lakecolor="rgb(180,210,250)",
        showrivers=True, rivercolor="rgb(170,200,250)",
        showframe=False,
        projection_type="natural earth",
        center=GEO_CENTER,
        lataxis_range=GEO_LAT_RANGE,
        lonaxis_range=GEO_LON_RANGE,
    )
    fig.update_layout(
        title=dict(text=title, x=0.5, font=dict(size=15)),
        height=700,
        margin=dict(l=0, r=0, t=60, b=0),
        legend=dict(yanchor="top", y=0.98, xanchor="left", x=0.01,
                    bgcolor="rgba(255,255,255,0.9)", font=dict(size=11)),
    )
    write_plotly_json(fig, os.path.join(OUT_DIR, filename))
    print(f"Wrote {OUT_DIR}/{filename}")
    return fig


# ===========================================================================
# Logical multi-row diagram (HERMES-inspired)
# ===========================================================================

def build_logical_path_diagram(paths, asn_names, title, filename):
    """Multi-row logical view: IP / AS / Org / City / RTT by TTL for each path."""
    fig = go.Figure()

    # We'll create a sub-plot per path, stacked vertically
    # Each path gets rows: IP, AS, City, RTT
    row_labels = ["RTT", "City", "AS", "IP"]
    n_rows = len(row_labels)
    path_list = list(paths.items())
    n_paths = len(path_list)

    annotations = []
    shapes = []

    for p_idx, (label, row) in enumerate(path_list):
        hops = extract_hops(row["forward_updated_node_details"])
        if not hops:
            continue

        color = PATH_COLORS[p_idx % len(PATH_COLORS)]
        y_offset = -p_idx * (n_rows + 2)  # vertical gap between paths

        # Build TTL -> hop mapping, fill gaps
        ttl_map = {h["ttl"]: h for h in hops if h.get("ttl") is not None}
        max_ttl = max(ttl_map.keys(), default=0)
        ttls = list(range(1, max_ttl + 1))

        ip_labels, as_labels, org_labels, city_labels, rtt_labels = [], [], [], [], []
        as_colors = []
        prev_asn = None

        for ttl in ttls:
            h = ttl_map.get(ttl, {})
            ip = h.get("addr", "*")
            asn = h.get("asn")
            org = shorten_name(asn_names.get(asn), 18) if asn else "*"
            city = h.get("place") or h.get("cc") or "*"
            if city and len(city) > 20:
                city = city.split("-")[0]
            rtt = h.get("rtt")
            rtt_str = f"{rtt:.0f}ms" if rtt else "?"

            ip_labels.append(ip)
            as_labels.append(f"AS{asn}" if asn else "*")
            org_labels.append(org)
            city_labels.append(city)
            rtt_labels.append(rtt_str)
            as_colors.append(asn_color(asn) if asn else DEFAULT_COLOR)

            # Mark AS transitions with vertical line
            if asn and asn != prev_asn and prev_asn is not None:
                shapes.append(dict(
                    type="line",
                    x0=ttl - 0.5, x1=ttl - 0.5,
                    y0=y_offset - 0.5, y1=y_offset + n_rows - 0.5,
                    line=dict(color="lightgray", width=1, dash="dot"),
                ))
            prev_asn = asn

        # Row 0 (top): IP
        fig.add_trace(go.Scatter(
            x=ttls, y=[y_offset + 3] * len(ttls),
            mode="markers+text", text=ip_labels,
            textposition="top center", textfont=dict(size=7, color="gray"),
            marker=dict(size=8, color=as_colors, symbol="circle",
                        line=dict(width=1, color="white")),
            hovertext=[f"TTL {t}: {ip}" for t, ip in zip(ttls, ip_labels)],
            hoverinfo="text", showlegend=False,
        ))

        # Row 1: AS
        fig.add_trace(go.Scatter(
            x=ttls, y=[y_offset + 2] * len(ttls),
            mode="markers+text", text=as_labels,
            textposition="top center", textfont=dict(size=9, color="black"),
            marker=dict(size=10, color=as_colors, symbol="square",
                        line=dict(width=1, color="white")),
            hovertext=[f"{a} ({o})" for a, o in zip(as_labels, org_labels)],
            hoverinfo="text", showlegend=False,
        ))

        # Row 2: City
        for j, ttl in enumerate(ttls):
            annotations.append(dict(
                x=ttl, y=y_offset + 1,
                text=city_labels[j],
                showarrow=False, textangle=30,
                font=dict(size=8, color=as_colors[j]),
                xanchor="center", yanchor="middle",
            ))
        fig.add_trace(go.Scatter(
            x=ttls, y=[y_offset + 1] * len(ttls),
            mode="markers",
            marker=dict(size=8, color=as_colors, symbol="hexagon",
                        line=dict(width=1, color="white")),
            hovertext=city_labels, hoverinfo="text", showlegend=False,
        ))

        # Row 3: RTT
        fig.add_trace(go.Scatter(
            x=ttls, y=[y_offset + 0] * len(ttls),
            mode="markers+text", text=rtt_labels,
            textposition="top center", textfont=dict(size=8, color="gray"),
            marker=dict(size=8, color=as_colors, symbol="diamond",
                        line=dict(width=1, color="white")),
            hoverinfo="text", showlegend=False,
        ))

        # Connecting line through AS row
        fig.add_trace(go.Scatter(
            x=ttls, y=[y_offset + 2] * len(ttls),
            mode="lines", line=dict(width=2, color=color),
            hoverinfo="skip", showlegend=False,
        ))

        # Path label
        annotations.append(dict(
            x=-0.5, y=y_offset + 1.5,
            text=f"<b>{label}</b>",
            showarrow=False, xanchor="right",
            font=dict(size=10, color=color),
        ))

        # Row labels (only for first path)
        if p_idx == 0:
            for r, rl in enumerate(["RTT", "City", "AS", "IP"]):
                annotations.append(dict(
                    x=max_ttl + 0.8, y=y_offset + r,
                    text=f"<i>{rl}</i>",
                    showarrow=False, xanchor="left",
                    font=dict(size=9, color="gray"),
                ))

    fig.update_layout(
        title=dict(text=title, x=0.5, font=dict(size=14)),
        annotations=annotations,
        shapes=shapes,
        xaxis=dict(title="Hop TTL", showgrid=True, gridcolor="rgba(0,0,0,0.05)",
                    zeroline=False, tickmode="linear", dtick=1,
                    range=[0, max(len(extract_hops(r["forward_updated_node_details"])) for _, r in paths.items()) + 2]),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False,
                    range=[-n_paths * (n_rows + 2) - 1, n_rows + 1]),
        height=max(200 + n_paths * 150, 400),
        width=1400,
        margin=dict(l=280, r=60, t=60, b=40),
        plot_bgcolor="white",
    )
    write_plotly_json(fig, os.path.join(OUT_DIR, filename))
    print(f"Wrote {OUT_DIR}/{filename}")
    return fig


# ===========================================================================
# Aggregate flow map
# ===========================================================================

def build_aggregate_flow_map(schools, asn_names, title, filename):
    """Aggregate geographic flow map with weighted links colored by ASN."""
    fig = go.Figure()

    link_counter = Counter()
    link_asn_info = {}

    for _, row in schools.iterrows():
        hops = extract_geo_hops(row)
        if len(hops) < 2:
            continue
        for a, b in zip(hops[:-1], hops[1:]):
            la, lo = round(a["lat"], 1), round(a["lon"], 1)
            lb, lob = round(b["lat"], 1), round(b["lon"], 1)
            if la == lb and lo == lob:
                continue
            key = ((la, lo), (lb, lob))
            link_counter[key] += 1
            asn = b.get("asn") or a.get("asn")
            if asn:
                link_asn_info.setdefault(key, Counter())[asn] += 1

    if not link_counter:
        print("No links.")
        return None

    max_count = max(link_counter.values())

    for key, count in link_counter.most_common():
        (la, lo), (lb, lob) = key
        width = 0.5 + 5.5 * (count / max_count) ** 0.5
        asn_counts = link_asn_info.get(key, Counter())
        dom_asn = asn_counts.most_common(1)[0][0] if asn_counts else None
        color = asn_color(dom_asn) if dom_asn else DEFAULT_COLOR
        name = asn_names.get(dom_asn, f"AS{dom_asn}") if dom_asn else "?"

        fig.add_trace(go.Scattergeo(
            lat=[la, lb], lon=[lo, lob],
            mode="lines",
            line=dict(width=width, color=color),
            opacity=min(0.3 + 0.7 * (count / max_count) ** 0.3, 0.95),
            hovertext=f"AS{dom_asn} ({name})<br>{count:,} tests",
            hoverinfo="text",
            showlegend=False,
        ))

    # Legend entries
    for asn in [15169, 45204, 55805, 2914, 10099, 14593, 9934, 17882, 10076]:
        name = asn_names.get(asn, f"AS{asn}")
        fig.add_trace(go.Scattergeo(
            lat=[None], lon=[None], mode="markers",
            marker=dict(size=10, color=asn_color(asn)),
            name=f"AS{asn} ({name})",
        ))

    fig.update_geos(
        showcountries=True, countrycolor="rgb(204,204,204)",
        showland=True, landcolor="rgb(243,243,243)",
        showocean=True, oceancolor="rgb(210,230,250)",
        showlakes=True, lakecolor="rgb(180,210,250)",
        showrivers=True, rivercolor="rgb(170,200,250)",
        showframe=False,
        projection_type="natural earth",
        center=GEO_CENTER,
        lataxis_range=GEO_LAT_RANGE, lonaxis_range=GEO_LON_RANGE,
    )
    fig.update_layout(
        title=dict(text=title, x=0.5, font=dict(size=14)),
        height=700, margin=dict(l=0, r=0, t=60, b=0),
        legend=dict(yanchor="top", y=0.98, xanchor="left", x=0.01,
                    bgcolor="rgba(255,255,255,0.9)", font=dict(size=10)),
    )
    write_plotly_json(fig, os.path.join(OUT_DIR, filename))
    print(f"Wrote {OUT_DIR}/{filename}")
    return fig


# ===========================================================================
# Main
# ===========================================================================

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    school_ips = load_school_ips(SCHOOL_CSV)

    print("Loading data...")
    df_oct = pd.read_parquet(PARQUET_OCT)
    df_nov = pd.read_parquet(PARQUET_NOV)
    schools_oct = filter_school_measurements(df_oct, school_ips)
    schools_nov = filter_school_measurements(df_nov, school_ips)

    asn_names = get_asn_names(df_oct)
    asn_names.update(get_asn_names(df_nov))

    # ── October ────────────────────────────────────────────────────────
    print("\nSelecting representative October paths...")
    oct_paths = select_representative_paths(schools_oct, asn_names)
    for label, row in oct_paths.items():
        as_path = extract_as_path(row["forward_updated_node_details"])
        hops = extract_geo_hops(row)
        countries = []
        for h in hops:
            cc = h.get("cc")
            if cc and (not countries or countries[-1] != cc):
                countries.append(cc)
        print(f"  {label}")
        print(f"    AS: {' → '.join(f'AS{a}' for a in as_path)}  |  Geo: {len(hops)} hops  |  {' → '.join(countries)}")

    build_geographic_map(
        oct_paths, asn_names,
        "Mongolia School Traceroute Paths — Geographic View (October 2025)",
        "mongolia_path_map_geographic_oct.html",
    )
    build_logical_path_diagram(
        oct_paths, asn_names,
        "Mongolia School Traceroute Paths — Logical View (October 2025)",
        "mongolia_path_map_logical_oct.html",
    )

    # ── November+ ──────────────────────────────────────────────────────
    print("\nSelecting representative November+ paths...")
    nov_paths = select_representative_paths(schools_nov, asn_names)
    for label, row in nov_paths.items():
        as_path = extract_as_path(row["forward_updated_node_details"])
        hops = extract_geo_hops(row)
        countries = []
        for h in hops:
            cc = h.get("cc")
            if cc and (not countries or countries[-1] != cc):
                countries.append(cc)
        print(f"  {label}")
        print(f"    AS: {' → '.join(f'AS{a}' for a in as_path)}  |  Geo: {len(hops)} hops  |  {' → '.join(countries)}")

    build_geographic_map(
        nov_paths, asn_names,
        "Mongolia School Traceroute Paths — Geographic View (November 2025+)",
        "mongolia_path_map_geographic_nov.html",
    )
    build_logical_path_diagram(
        nov_paths, asn_names,
        "Mongolia School Traceroute Paths — Logical View (November 2025+)",
        "mongolia_path_map_logical_nov.html",
    )

    # ── Aggregate flow maps ────────────────────────────────────────────
    print("\nBuilding aggregate flow maps...")
    build_aggregate_flow_map(
        schools_oct[schools_oct["dst_site"] != "uln10076"], asn_names,
        "Aggregate International Path Flows — October 2025<br><sub>Width ∝ measurement count, color = dominant transit ASN</sub>",
        "mongolia_aggregate_flow_oct.html",
    )
    build_aggregate_flow_map(
        schools_nov[schools_nov["dst_site"] != "uln10076"], asn_names,
        "Aggregate International Path Flows — November 2025+<br><sub>Width ∝ measurement count, color = dominant transit ASN</sub>",
        "mongolia_aggregate_flow_nov.html",
    )
    build_aggregate_flow_map(
        schools_nov, asn_names,
        "All Path Flows (Domestic + International) — November 2025+<br><sub>Width ∝ measurement count, color = dominant transit ASN</sub>",
        "mongolia_aggregate_flow_all_nov.html",
    )

    print("\nDone. All maps in plots/")


if __name__ == "__main__":
    main()
