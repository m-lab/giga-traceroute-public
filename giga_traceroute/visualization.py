"""
GIGA Traceroute Visualization Module
=====================================
All visualization functions for the GIGA traceroute analysis.

Each function takes pre-built data structures (graphs, DataFrames) and
produces interactive HTML outputs (PyVis, Plotly).

Usage:
    from giga_traceroute import load_data, filter_country, build_as_city_graph, build_as_graph
    from giga_traceroute.visualization import (
        plot_as_graph,
        plot_as_city_force_directed,
        plot_as_city_hierarchical,
        plot_as_city_sankey,
        plot_school_server_sankey,
        print_ixp_analysis,
    )

    df = load_data("my_dataset.parquet")
    df_md = filter_country(df, "MD")
    H_as_city, node_name_votes, df_md = build_as_city_graph(df_md)
    H_as, df_md = build_as_graph(df_md)

    plot_as_graph(H_as, df_md)
    plot_as_city_force_directed(H_as_city)
    plot_as_city_hierarchical(H_as_city, df_md)
    plot_as_city_sankey(H_as_city, df_md)
    plot_school_server_sankey(df_md)
    print_ixp_analysis(df_md)
"""

import math
from collections import Counter, defaultdict
from pathlib import Path

import networkx as nx
import plotly.graph_objects as go
from giga_traceroute.plotting import write_plotly_json
from pyvis.network import Network

from giga_traceroute.core import (
    format_graph_node,
    normalize_str,
    normalize_asn,
    normalize_ixp,
    normalize_place,
    iter_nodes,
    make_as_node,
    make_ixp_node,
    make_school_endpoint_node,
    make_src_endpoint,
    make_server_endpoint,
    expand_path_with_ixps,
    extract_as_city_path_with_names,
    count_ixps,
    _prepare_country_df,
)


# pyvis/vis-network stabilizes the physics layout but never re-fits the view,
# so a large graph ends up zoomed and shoved into a corner of its frame. This
# script (injected into each generated file) freezes the layout once it settles
# and fits the whole graph to its container, and re-fits on resize — so every
# network graph sits cleanly centered inside its box.
_PYVIS_FIT_SCRIPT = """
<script type="text/javascript">
  (function () {
    function fitNet() { try { network.fit({ animation: false }); } catch (e) {} }
    function settle() {
      try { network.setOptions({ physics: false }); } catch (e) {}
      fitNet();
    }
    if (typeof network !== "undefined") {
      network.on("stabilizationIterationsDone", settle);
      setTimeout(settle, 2500);            // fallback if stabilization already fired
      window.addEventListener("resize", fitNet);
    }
  })();
</script>
"""


def _write_pyvis_html(net, output_html):
    """Write a pyvis network to HTML, then inject the fit-and-freeze script."""
    net.write_html(output_html)
    html = Path(output_html).read_text(encoding="utf-8")
    if "</body>" in html:
        html = html.replace("</body>", _PYVIS_FIT_SCRIPT + "</body>", 1)
        Path(output_html).write_text(html, encoding="utf-8")


def _short_place(place):
    """Condense a verbose place string to "City, CC".

    e.g. "Ulan Bator-Ulaanbaatar-MN" -> "Ulan Bator, MN", "Hong Kong-HK" ->
    "Hong Kong, HK". Keeps node labels compact in dense diagrams.
    """
    parts = str(place).split("-")
    return f"{parts[0]}, {parts[-1]}" if len(parts) > 1 else str(place)


# ===========================================================================
# 1. AS-Level Network Graph (no city granularity)
# ===========================================================================

def plot_as_graph(H_as, df_prepared=None, output_html="as_graph.html",
                  output_gexf="as_graph.gexf", min_edge_weight=2):
    """Interactive PyVis graph of the AS-only topology.

    Args:
        H_as: Weighted DiGraph from build_as_graph().
        df_prepared: Prepared DataFrame (for stats printing). Optional.
        output_html: Path for the interactive HTML file.
        output_gexf: Path for Gephi export (None to skip).
        min_edge_weight: Prune observed edges below this weight.
    """
    H_vis = H_as.copy()

    if H_vis.number_of_nodes() > 0:
        largest_cc = max(nx.weakly_connected_components(H_vis), key=len)
        H_vis = H_vis.subgraph(largest_cc).copy()

    edges_to_keep = []
    for u, v, d in H_vis.edges(data=True):
        if d.get("edge_type") in {"server_endpoint", "src_endpoint"}:
            edges_to_keep.append((u, v))
        elif d.get("weight", 1) >= min_edge_weight:
            edges_to_keep.append((u, v))

    H_vis = H_vis.edge_subgraph(edges_to_keep).copy()
    H_vis.remove_nodes_from(list(nx.isolates(H_vis)))

    print(f"AS graph for viz: {H_vis.number_of_nodes()} nodes, {H_vis.number_of_edges()} edges")

    net = Network(height="600px", width="100%", directed=True,
                  notebook=False, cdn_resources="in_line")
    net.barnes_hut(gravity=-25000, central_gravity=0.2, spring_length=120,
                   spring_strength=0.02, damping=0.09, overlap=0)

    for n, data in H_vis.nodes(data=True):
        weighted_deg = H_vis.degree(n, weight="weight")
        node_type = data.get("node_type", "observed")
        as_name = data.get("as_name") or ""
        name_line = f"\n{as_name}" if as_name else ""
        name_disp = as_name if as_name else "Unknown"

        if node_type == "server_endpoint":
            label = f"SERVER\nAS{n}{name_line}"
            title = (f"Server ASN: {n}<br>AS Name: {name_disp}<br>"
                     f"Weighted degree: {weighted_deg}")
            size = 14 + 4 * math.log1p(weighted_deg)
            color = "#ff7f0e"
        elif node_type == "src_endpoint":
            label = f"SCHOOL\nAS{n}{name_line}"
            title = (f"School/source ASN: {n}<br>AS Name: {name_disp}<br>"
                     f"Weighted degree: {weighted_deg}")
            size = 12 + 4 * math.log1p(weighted_deg)
            color = "#d62728"
        else:
            label = f"AS{n}{name_line}"
            title = (f"Observed ASN: {n}<br>AS Name: {name_disp}<br>"
                     f"Weighted degree: {weighted_deg}")
            size = 8 + 3 * math.log1p(weighted_deg)
            color = "#97c2fc"

        net.add_node(str(n), label=label, title=title, size=size,
                     color=color, shape="dot")

    _add_edges_to_pyvis(net, H_vis)

    _write_pyvis_html(net, output_html)
    print(f"Saved: {output_html}")

    if output_gexf:
        nx.write_gexf(H_vis, output_gexf)
        print(f"Saved: {output_gexf}")


# ===========================================================================
# 2. Force-Directed AS-City Network Graph
# ===========================================================================

def plot_as_city_force_directed(H, output_html="as_city_graph_force_directed.html"):
    """Interactive force-directed graph at AS-city granularity.

    Args:
        H: Weighted DiGraph from build_as_city_graph().
        output_html: Path for the interactive HTML file.
    """
    net = Network(height="600px", width="100%", directed=True,
                  notebook=False, cdn_resources="in_line")
    net.barnes_hut(gravity=-25000, central_gravity=0.2, spring_length=120,
                   spring_strength=0.02, damping=0.09, overlap=0)

    for n, data in H.nodes(data=True):
        weighted_deg = H.degree(n, weight="weight")
        node_type = data.get("node_type", "observed_as")
        as_name = data.get("as_name")
        node_info = format_graph_node(n)

        if node_info["kind"] == "IXP":
            ixp_name = node_info["ixp"]
            label = f"IXP\n{ixp_name}"
            title = f"IXP node<br>Name: {ixp_name}<br>Weighted degree: {weighted_deg}"
            size = 10 + 3 * math.log1p(weighted_deg)
            color = "#9467bd"
            shape = "diamond"
        else:
            asn = node_info["asn"]
            place = node_info["place"]
            as_name_display = as_name if as_name is not None else "Unknown"

            if node_type == "server_endpoint":
                label = f"SERVER\nAS{asn} | {place}\n{as_name_display}"
                title = (f"Server endpoint<br>ASN: {asn}<br>AS Name: {as_name_display}<br>"
                         f"Place: {place}<br>Weighted degree: {weighted_deg}")
                size = 14 + 4 * math.log1p(weighted_deg)
                color = "#ff7f0e"
                shape = "dot"
            elif node_type == "src_endpoint":
                label = f"School\nAS{asn} | {place}\n{as_name_display}"
                title = (f"School/source endpoint<br>ASN: {asn}<br>AS Name: {as_name_display}<br>"
                         f"Place: {place}<br>Weighted degree: {weighted_deg}")
                size = 12 + 4 * math.log1p(weighted_deg)
                color = "#d62728"
                shape = "dot"
            else:
                label = f"AS{asn} | {place}\n{as_name_display}"
                title = (f"Observed AS node<br>ASN: {asn}<br>AS Name: {as_name_display}<br>"
                         f"Place: {place}<br>Weighted degree: {weighted_deg}")
                size = 8 + 3 * math.log1p(weighted_deg)
                color = "#97c2fc"
                shape = "dot"

        net.add_node(str(n), label=label, title=title, size=size,
                     color=color, shape=shape)

    _add_edges_to_pyvis(net, H)

    _write_pyvis_html(net, output_html)
    print(f"Saved: {output_html}")


# ===========================================================================
# 3. Hierarchical AS-City Network Graph (School to Server)
# ===========================================================================

def plot_as_city_hierarchical(H, df_prepared, output_html="as_city_graph_hierarchical.html"):
    """Hierarchical left-to-right layout of the AS-city topology.

    Args:
        H: Weighted DiGraph from build_as_city_graph().
        df_prepared: Prepared DataFrame (with as_city_path_with_names column).
        output_html: Path for the interactive HTML file.
    """
    df_valid = df_prepared[df_prepared["path_len_as_city_nodes"] >= 2].copy()

    # Compute hierarchical levels
    node_level = defaultdict(int)

    for _, row in df_valid.iterrows():
        path_info = row["as_city_path_with_names"]
        path = expand_path_with_ixps(path_info)
        src_endpoint_info = row["src_endpoint"]

        if not path:
            continue

        full_path = []
        if src_endpoint_info is not None:
            src_endpoint_node = make_school_endpoint_node(
                src_endpoint_info["asn"], src_endpoint_info["place"]
            )
            full_path.append(src_endpoint_node)
            src_as_node = make_as_node(
                src_endpoint_info["asn"], src_endpoint_info["place"]
            )
            reversed_path = list(reversed(path))
            if reversed_path and reversed_path[0] == src_as_node:
                full_path.extend(reversed_path)
            else:
                full_path.append(src_as_node)
                full_path.extend(reversed_path)
        else:
            full_path.extend(list(reversed(path)))

        for i, node in enumerate(full_path):
            node_level[node] = max(node_level[node], i)

    for n, data in H.nodes(data=True):
        node_type = data.get("node_type", "observed_as")
        if node_type == "src_endpoint":
            node_level[n] = 0

    for n in H.nodes():
        if n not in node_level:
            node_type = H.nodes[n].get("node_type", "observed_as")
            if node_type == "src_endpoint":
                node_level[n] = 0
            elif node_type == "server_endpoint":
                node_level[n] = max(node_level.values(), default=0) + 2
            else:
                node_level[n] = 2

    # Build PyVis graph
    net = Network(height="600px", width="100%", directed=True,
                  notebook=False, cdn_resources="in_line")
    net.set_options("""
var options = {
  "layout": {
    "hierarchical": {
      "enabled": true,
      "direction": "LR",
      "sortMethod": "directed",
      "levelSeparation": 180,
      "nodeSpacing": 160,
      "treeSpacing": 220,
      "blockShifting": true,
      "edgeMinimization": true,
      "parentCentralization": true
    }
  },
  "physics": {
    "enabled": false
  },
  "edges": {
    "smooth": false
  },
  "interaction": {
    "dragNodes": true,
    "dragView": true,
    "zoomView": true
  }
}
""")

    for n, data in H.nodes(data=True):
        weighted_deg = H.degree(n, weight="weight")
        node_type = data.get("node_type", "observed_as")
        as_name = data.get("as_name")
        level = int(node_level.get(n, 0))
        node_info = format_graph_node(n)

        if node_info["kind"] == "IXP":
            ixp_name = node_info["ixp"]
            label = f"IXP\n{ixp_name}"
            title = (f"IXP node<br>Name: {ixp_name}<br>"
                     f"Weighted degree: {weighted_deg}<br>Level: {level}")
            size = 10 + 3 * math.log1p(weighted_deg)
            color = "#9467bd"
            shape = "diamond"
        else:
            asn = node_info["asn"]
            place = node_info["place"]
            as_name_display = as_name if as_name is not None else "Unknown"

            if node_type == "src_endpoint":
                label = f"SCHOOL\nAS{asn} | {place}\n{as_name_display}"
                title = (f"School/source endpoint<br>ASN: {asn}<br>"
                         f"AS Name: {as_name_display}<br>Place: {place}<br>"
                         f"Weighted degree: {weighted_deg}<br>Level: {level}")
                size = 12 + 4 * math.log1p(weighted_deg)
                color = "#d62728"
                shape = "dot"
            elif node_type == "server_endpoint":
                label = f"SERVER\nAS{asn} | {place}\n{as_name_display}"
                title = (f"Server endpoint<br>ASN: {asn}<br>"
                         f"AS Name: {as_name_display}<br>Place: {place}<br>"
                         f"Weighted degree: {weighted_deg}<br>Level: {level}")
                size = 14 + 4 * math.log1p(weighted_deg)
                color = "#ff7f0e"
                shape = "dot"
            else:
                label = f"AS{asn} | {place}\n{as_name_display}"
                title = (f"Observed AS node<br>ASN: {asn}<br>"
                         f"AS Name: {as_name_display}<br>Place: {place}<br>"
                         f"Weighted degree: {weighted_deg}<br>Level: {level}")
                size = 8 + 3 * math.log1p(weighted_deg)
                color = "#97c2fc"
                shape = "dot"

        net.add_node(str(n), label=label, title=title, size=size,
                     color=color, shape=shape, level=level)

    # Edges keep their true orientation (server -> school, the direction the
    # traceroute was collected). The levels put schools on the left, so the
    # arrowheads run right-to-left against the layout; that is intentional.
    # Previously these were flipped purely so the arrows followed the layout,
    # which made the graph disagree with the force-directed views.
    _add_edges_to_pyvis(net, H)

    _write_pyvis_html(net, output_html)
    print(f"Saved: {output_html}")

    return node_level


# ===========================================================================
# 4. Layered Sankey Diagram (School to Server)
# ===========================================================================

def plot_as_city_sankey(H, df_prepared, node_level=None,
                        output_html="as_city_layered_sankey.html",
                        title_text=None, country_code=""):
    """Plotly Sankey diagram of AS-city topology.

    Args:
        H: Weighted DiGraph from build_as_city_graph().
        df_prepared: Prepared DataFrame.
        node_level: Dict of node->level. If None, computed via
                    plot_as_city_hierarchical logic.
        output_html: Path for the HTML file.
        title_text: Custom title. Defaults to country-specific title.
        country_code: For the default title.
    """
    if title_text is None:
        title_text = f"{country_code} AS-City Routing: School to Server (Layered Sankey)"

    # Prune low-volume transit edges so the Sankey shows the significant routing
    # rather than a hairball of ~80 nodes. Endpoint edges (school and server
    # connections) are always kept so every school-to-server path stays intact.
    if H.number_of_edges() > 0:
        obs_weights = [d.get("weight", 1) for _, _, d in H.edges(data=True)
                       if d.get("edge_type", "observed")
                       not in {"server_endpoint", "src_endpoint"}]
        thr = max(3, 0.02 * max(obs_weights)) if obs_weights else 0
        keep = [(u, v) for u, v, d in H.edges(data=True)
                if d.get("edge_type", "observed")
                in {"server_endpoint", "src_endpoint"}
                or d.get("weight", 1) >= thr]
        H = H.edge_subgraph(keep).copy()
        H.remove_nodes_from(list(nx.isolates(H)))

    # Compute node_level if not provided
    if node_level is None:
        node_level = _compute_node_levels(H, df_prepared)

    sankey_nodes = list(H.nodes())
    sankey_node_idx = {n: i for i, n in enumerate(sankey_nodes)}

    # Force schools left and servers right
    sankey_level = dict(node_level)
    for n in sankey_nodes:
        node_type = H.nodes[n].get("node_type", "observed_as")
        if node_type == "src_endpoint":
            sankey_level[n] = 0

    max_non_server_level = max(
        [sankey_level.get(n, 0) for n in sankey_nodes
         if H.nodes[n].get("node_type", "observed_as") != "server_endpoint"],
        default=0,
    )
    server_level = max_non_server_level + 1
    for n in sankey_nodes:
        if H.nodes[n].get("node_type", "observed_as") == "server_endpoint":
            sankey_level[n] = server_level

    max_level = max(sankey_level.values(), default=1) or 1

    # Y positions: spread nodes at same level evenly
    level_groups = defaultdict(list)
    for n in sankey_nodes:
        level_groups[sankey_level.get(n, 0)].append(n)

    node_x, node_y = {}, {}
    for lvl, members in level_groups.items():
        x_val = max(0.001, min(0.999, lvl / max_level))
        members = sorted(members, key=lambda n: (H.nodes[n].get("node_type", "observed_as"), str(n)))
        n_members = len(members)
        for rank, n in enumerate(members):
            node_x[n] = x_val
            node_y[n] = 0.5 if n_members == 1 else max(0.001, min(0.999, (rank + 0.5) / n_members))

    # Labels and colors
    sankey_labels, sankey_colors = [], []
    for n in sankey_nodes:
        data = H.nodes[n] if H.has_node(n) else {}
        node_type = data.get("node_type", "observed_as")
        as_name = data.get("as_name")
        node_info = format_graph_node(n)

        if node_info["kind"] == "IXP":
            sankey_labels.append(f"IXP: {node_info['ixp']}")
            sankey_colors.append("rgba(148, 103, 189, 0.8)")
        else:
            asn = node_info["asn"]
            place = _short_place(node_info["place"])
            # Keep labels short (one line) so many nodes don't overlap; the
            # full AS name lives in the hover tooltip.
            if node_type == "server_endpoint":
                sankey_labels.append(f"SERVER AS{asn} · {place}")
                sankey_colors.append("rgba(255, 127, 14, 0.8)")
            elif node_type == "src_endpoint":
                sankey_labels.append(f"SCHOOL AS{asn} · {place}")
                sankey_colors.append("rgba(214, 39, 40, 0.8)")
            else:
                sankey_labels.append(f"AS{asn} · {place}")
                sankey_colors.append("rgba(151, 194, 252, 0.8)")

    # Links (reversed: school -> server)
    sources, targets, values, link_colors = [], [], [], []
    for u, v, data in H.edges(data=True):
        weight = data.get("weight", 1)
        edge_type = data.get("edge_type", "observed")
        src_idx = sankey_node_idx.get(v)
        tgt_idx = sankey_node_idx.get(u)
        if src_idx is None or tgt_idx is None:
            continue
        sources.append(src_idx)
        targets.append(tgt_idx)
        values.append(weight)
        if edge_type == "server_endpoint":
            link_colors.append("rgba(255, 127, 14, 0.25)")
        elif edge_type == "src_endpoint":
            success = data.get("src_success_count", 0)
            failure = data.get("src_failure_count", 0)
            link_colors.append("rgba(31, 119, 180, 0.25)" if success >= failure
                               else "rgba(44, 160, 44, 0.25)")
        else:
            link_colors.append("rgba(120, 120, 120, 0.2)")

    fig = go.Figure(data=[go.Sankey(
        arrangement="fixed",
        node=dict(
            pad=12, thickness=18,
            line=dict(color="black", width=0.5),
            label=sankey_labels, color=sankey_colors,
            x=[node_x[n] for n in sankey_nodes],
            y=[node_y[n] for n in sankey_nodes],
        ),
        link=dict(source=sources, target=targets, value=values, color=link_colors),
    )])
    # No fixed height/width: the webapp renders this responsively into its box,
    # so a hard-coded 1400x1800 made the Sankey overflow the frame. Let it size
    # to its container instead. Generous left/right margins keep the edge-column
    # node labels (schools on the left, servers on the right) inside the frame.
    fig.update_layout(
        title_text=title_text, font_size=12,
        margin=dict(l=120, r=160, t=80, b=40),
    )
    write_plotly_json(fig, output_html)
    print(f"Saved: {output_html}")
    return fig


# ===========================================================================
# 5. IXP Crossing Analysis
# ===========================================================================

def print_ixp_analysis(df):
    """Print IXP crossing statistics for the dataset.

    Args:
        df: Country-filtered DataFrame (with forward_updated_node_details).
    """
    if "ixp_count" not in df.columns:
        df = _prepare_country_df(df)

    ixp_counter = Counter()
    for row in df["forward_updated_node_details"].dropna():
        for node in iter_nodes(row):
            if not isinstance(node, dict):
                continue
            ixp = normalize_ixp(node.get("associated_ixp"))
            if ixp is not None:
                ixp_counter[ixp] += 1

    print(f"Distinct IXP labels observed: {len(ixp_counter)}")
    print("\nTop 20 IXPs by hop count:")
    for name, count in ixp_counter.most_common(20):
        print(f"  {name}: {count}")
    print(f"\nMeasurements with >=1 IXP crossing: {(df['ixp_count'] > 0).sum()}")
    print(f"Average IXP crossings per measurement: {df['ixp_count'].mean():.2f}")


# ===========================================================================
# 6. School-to-Server Sankey Diagram
# ===========================================================================
def plot_school_server_sankey(df, output_html="school_to_server_sankey.html",

                              max_schools=50, max_servers=25, min_link_count=1,

                              title_text=None, country_code="",

                              local_server_countries=None,

                              height_per_node=55, min_height=900):

    """Two-column Sankey: schools (left) to M-Lab servers (right).

    Uses raw measurement counts, not log-scaled values. Lets Plotly adjust

    vertical node placement to reduce overlap while keeping schools on the

    left and servers on the right.

    """

    if title_text is None:

        title_text = f"{country_code} GIGA measurements: schools -> M-Lab servers"

    if local_server_countries is None:

        local_server_countries = []

    link_counts = Counter()

    school_counts = Counter()

    server_counts = Counter()

    server_country_map = {}

    for _, row in df.iterrows():

        school = _school_label(row)

        server = _server_label(row)

        if school is None or server is None:

            continue

        link_counts[(school, server)] += 1

        school_counts[school] += 1

        server_counts[server] += 1

        dst_country = normalize_str(row.get("dst_country"))

        if server not in server_country_map and dst_country:

            server_country_map[server] = dst_country

    keep_schools = [x for x, _ in school_counts.most_common(max_schools)]

    keep_servers = [x for x, _ in server_counts.most_common(max_servers)]

    keep_schools_set = set(keep_schools)

    keep_servers_set = set(keep_servers)

    sorted_schools = sorted(keep_schools, key=lambda s: -school_counts[s])

    local_codes = set(c.upper() for c in local_server_countries)

    def _server_sort_key(s):

        cc = (server_country_map.get(s) or "").upper()

        is_local = 0 if cc in local_codes else 1

        return (is_local, -server_counts[s])

    sorted_servers = sorted(keep_servers, key=_server_sort_key)

    labels = []

    node_colors = []

    node_index = {}

    node_x = []

    for school in sorted_schools:

        idx = len(labels)

        node_index[school] = idx

        labels.append(f"{school} ({school_counts[school]})")

        node_colors.append("rgba(214, 39, 40, 0.8)")

        node_x.append(0.001)

    for server in sorted_servers:

        idx = len(labels)

        node_index[server] = idx

        labels.append(f"{server} ({server_counts[server]})")

        cc = (server_country_map.get(server) or "").upper()

        is_local = cc in local_codes

        node_colors.append("rgba(255, 127, 14, 0.9)" if is_local

                           else "rgba(151, 194, 252, 0.8)")

        node_x.append(0.999)

    sources, targets, values, link_colors, customdata = [], [], [], [], []

    for (school, server), count in link_counts.items():

        if count < min_link_count:

            continue

        if school not in keep_schools_set or server not in keep_servers_set:

            continue

        sources.append(node_index[school])

        targets.append(node_index[server])

        # Use the real measurement count. No log scaling.

        values.append(count)

        customdata.append(count)

        cc = (server_country_map.get(server) or "").upper()

        if cc in local_codes:

            link_colors.append("rgba(255, 127, 14, 0.2)")

        else:

            link_colors.append("rgba(120, 120, 120, 0.15)")

    total_nodes = max(len(sorted_schools), len(sorted_servers))

    fig_height = max(min_height, total_nodes * height_per_node)

    fig = go.Figure(data=[go.Sankey(

        # "snap" respects x positions but adjusts y to avoid node overlap.

        arrangement="snap",

        node=dict(

            pad=45,

            thickness=18,

            line=dict(width=0.5, color="black"),

            label=labels,

            color=node_colors,

            x=node_x,

            # Do not pass y. Let Plotly place nodes vertically.

        ),

        link=dict(

            source=sources,

            target=targets,

            value=values,

            color=link_colors,

            customdata=customdata,

            hovertemplate="%{source.label} → %{target.label}<br>%{customdata} tests<extra></extra>",

        ),

    )])

    fig.update_layout(

        title_text=title_text,

        font_size=11,

        height=fig_height,

        width=1500,

        margin=dict(l=20, r=20, t=60, b=20),

    )

    write_plotly_json(fig, output_html, config={

        "responsive": True,

        "scrollZoom": True,

        "displayModeBar": True,

    })

    print(f"Saved: {output_html} ({fig_height}px tall, {len(labels)} nodes)")

    return fig
# ===========================================================================
# Internal Helpers
# ===========================================================================

def _add_edges_to_pyvis(net, H):
    """Add edges from a DiGraph to a PyVis network.

    Edges are always drawn in the graph's own orientation — server -> school,
    the direction the traceroute was collected. No view reverses them.
    """
    for u, v, data in H.edges(data=True):
        edge_type = data.get("edge_type", "observed")
        weight = data.get("weight", 1)

        uu, vv = str(u), str(v)

        if edge_type == "observed":
            net.add_edge(uu, vv, value=weight, color="rgba(120,120,120,0.35)",
                         title=f"Observed traceroute edge<br>Count: {weight}",
                         smooth=False)
        elif edge_type == "server_endpoint":
            server_count = data.get("server_count", weight)
            net.add_edge(uu, vv, value=max(1, server_count), color="#ff7f0e",
                         width=2, dashes=False,
                         title=f"Server-start edge<br>Count: {server_count}",
                         smooth=False)
        elif edge_type == "src_endpoint":
            success_count = data.get("src_success_count", 0)
            failure_count = data.get("src_failure_count", 0)
            if success_count >= failure_count:
                color, dashes = "blue", False
                title = (f"User endpoint edge (reached)<br>Count: {weight}<br>"
                         f"Successes: {success_count}<br>Failures: {failure_count}")
            else:
                color, dashes = "green", True
                title = (f"User endpoint edge (not reached)<br>Count: {weight}<br>"
                         f"Successes: {success_count}<br>Failures: {failure_count}")
            net.add_edge(uu, vv, value=max(1, weight), color=color,
                         dashes=dashes, width=2, title=title, smooth=False)


def _compute_node_levels(H, df_prepared):
    """Compute hierarchical node levels from measurement paths."""
    df_valid = df_prepared[df_prepared["path_len_as_city_nodes"] >= 2].copy()
    node_level = defaultdict(int)

    for _, row in df_valid.iterrows():
        path_info = row["as_city_path_with_names"]
        path = expand_path_with_ixps(path_info)
        src_endpoint_info = row["src_endpoint"]

        if not path:
            continue

        full_path = []
        if src_endpoint_info is not None:
            src_endpoint_node = make_school_endpoint_node(
                src_endpoint_info["asn"], src_endpoint_info["place"]
            )
            full_path.append(src_endpoint_node)
            src_as_node = make_as_node(
                src_endpoint_info["asn"], src_endpoint_info["place"]
            )
            reversed_path = list(reversed(path))
            if reversed_path and reversed_path[0] == src_as_node:
                full_path.extend(reversed_path)
            else:
                full_path.append(src_as_node)
                full_path.extend(reversed_path)
        else:
            full_path.extend(list(reversed(path)))

        for i, node in enumerate(full_path):
            node_level[node] = max(node_level[node], i)

    for n, data in H.nodes(data=True):
        if data.get("node_type", "observed_as") == "src_endpoint":
            node_level[n] = 0

    for n in H.nodes():
        if n not in node_level:
            node_type = H.nodes[n].get("node_type", "observed_as")
            if node_type == "src_endpoint":
                node_level[n] = 0
            elif node_type == "server_endpoint":
                node_level[n] = max(node_level.values(), default=0) + 2
            else:
                node_level[n] = 2

    return node_level


def _school_label(row):
    src_city = normalize_str(row.get("src_city")) or "Unknown city"
    src_asn = normalize_asn(row.get("src_asn"))
    src_name = normalize_str(row.get("src_asn_name")) or "Unknown AS"
    if src_asn is None:
        return f"School: {src_city}"
    return f"School: {src_city}<br>AS{src_asn} {src_name}"


def _server_label(row):
    dst_site = normalize_str(row.get("dst_site"))
    dst_city = normalize_str(row.get("dst_city"))
    dst_asn = normalize_asn(row.get("dst_asn"))
    parts = ["M-Lab"]
    if dst_site is not None:
        parts.append(dst_site)
    if dst_city is not None:
        parts.append(dst_city)
    if dst_asn is not None:
        parts.append(f"AS{dst_asn}")
    return "<br>".join(parts)
