"""The AS-only graph labels nodes with their AS name, not just the ASN."""
import networkx as nx

from giga_traceroute.visualization import plot_as_graph


def test_as_graph_labels_include_as_name(tmp_path):
    H = nx.DiGraph()
    H.add_node(100, node_type="src_endpoint", as_name="Acme Telecom")
    H.add_node(200, node_type="observed", as_name="Transit Co")
    H.add_node(300, node_type="server_endpoint", as_name="")  # unknown name
    H.add_edge(100, 200, weight=5, edge_type="observed")
    H.add_edge(200, 300, weight=5, edge_type="server_endpoint")

    out = tmp_path / "as_graph.html"
    plot_as_graph(H, output_html=str(out), output_gexf=str(tmp_path / "g.gexf"),
                  min_edge_weight=1)
    html = out.read_text()

    # names show in labels and tooltips
    assert "Acme Telecom" in html and "Transit Co" in html
    assert "AS Name: Acme Telecom" in html
    # an unnamed node still renders by ASN, tooltip says Unknown
    assert "AS300" in html and "AS Name: Unknown" in html
    # GEXF export still succeeds with the string as_name attribute
    assert (tmp_path / "g.gexf").is_file()
