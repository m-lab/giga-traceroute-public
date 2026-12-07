"""
Network topology graph generation.

Builds the AS-level and AS-city-level graphs that were originally explored in
the country notebooks, then writes the interactive HTML/GEXF artifacts into the
standard case-study plot directory.
"""

import os

from giga_traceroute.core import build_as_city_graph, build_as_graph
from giga_traceroute.visualization import (
    plot_as_city_force_directed,
    plot_as_city_hierarchical,
    plot_as_city_sankey,
    plot_as_graph,
)


def run(cfg, schools, period_label) -> dict:
    """Generate reusable topology graphs for one data period."""
    print("\n" + "=" * 60)
    print("NETWORK TOPOLOGY GRAPHS")
    print("=" * 60)

    out_dir = cfg.plot_dir(period_label, "topology_graphs")

    H_as_city, _node_name_votes, df_as_city = build_as_city_graph(schools)
    H_as, df_as = build_as_graph(schools)

    as_graph_html = os.path.join(out_dir, "as_graph.html")
    as_graph_gexf = os.path.join(out_dir, "as_graph.gexf")
    as_city_force_html = os.path.join(out_dir, "as_city_force_directed.html")
    as_city_hierarchical_html = os.path.join(out_dir, "as_city_hierarchical.html")
    as_city_sankey_json = os.path.join(out_dir, "as_city_layered_sankey.json")

    plot_as_graph(
        H_as,
        df_as,
        output_html=as_graph_html,
        output_gexf=as_graph_gexf,
    )
    plot_as_city_force_directed(
        H_as_city,
        output_html=as_city_force_html,
    )
    node_level = plot_as_city_hierarchical(
        H_as_city,
        df_as_city,
        output_html=as_city_hierarchical_html,
    )
    plot_as_city_sankey(
        H_as_city,
        df_as_city,
        node_level=node_level,
        output_html=as_city_sankey_json,
        title_text=(
            f"{cfg.country_name} AS-City Routing: "
            f"School to Server ({period_label})"
        ),
        country_code=cfg.country_code,
    )

    valid_as_city = int((df_as_city["path_len_as_city_nodes"] >= 2).sum())
    valid_as = int((df_as["path_len_as_nodes"] >= 2).sum())
    ixp_nodes = sum(
        1
        for n, data in H_as_city.nodes(data=True)
        if data.get("node_type") == "ixp"
        or (isinstance(n, tuple) and len(n) > 0 and n[0] == "IXP")
    )

    print(f"AS graph: {H_as.number_of_nodes()} nodes, {H_as.number_of_edges()} edges")
    print(
        "AS-city graph: "
        f"{H_as_city.number_of_nodes()} nodes, {H_as_city.number_of_edges()} edges"
    )

    return {
        "valid_as_measurements": valid_as,
        "valid_as_city_measurements": valid_as_city,
        "as_nodes": H_as.number_of_nodes(),
        "as_edges": H_as.number_of_edges(),
        "as_city_nodes": H_as_city.number_of_nodes(),
        "as_city_edges": H_as_city.number_of_edges(),
        "ixp_nodes": ixp_nodes,
        "files": {
            "as_graph_html": as_graph_html,
            "as_graph_gexf": as_graph_gexf,
            "as_city_force_html": as_city_force_html,
            "as_city_hierarchical_html": as_city_hierarchical_html,
            "as_city_sankey_json": as_city_sankey_json,
        },
    }
