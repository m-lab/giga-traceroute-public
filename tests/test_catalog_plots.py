"""period_analyses must list JSON plots (plotly) and HTML plots (pyvis)."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from webapp.catalog import order_plot_files, period_analyses


class OrderPlotFilesTests(unittest.TestCase):
    def test_topology_puts_sankey_last(self):
        names = ["as_graph.html", "as_city_layered_sankey.json",
                 "as_city_force_directed.html", "as_city_hierarchical.html"]
        self.assertEqual(
            order_plot_files("topology_graphs", names),
            ["as_city_force_directed.html", "as_city_hierarchical.html",
             "as_graph.html", "as_city_layered_sankey.json"],
        )

    def test_non_topology_stays_alphabetical(self):
        names = ["transit_dependency.json", "transit_country_sankey.json",
                 "transit_dependency_as_registration.json"]
        self.assertEqual(order_plot_files("transit_countries", names), sorted(names))


class PeriodAnalysesTests(unittest.TestCase):
    def test_lists_json_and_html(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            d = root / "output" / "plots" / "mn" / "may_2026"
            (d / "school_performance").mkdir(parents=True)
            (d / "school_performance" / "a.json").write_text("{}")
            (d / "topology_graphs").mkdir()
            (d / "topology_graphs" / "g.html").write_text("<html></html>")
            got = period_analyses(root, "mn", "may_2026")
            self.assertEqual(got["school_performance"], ["a.json"])
            self.assertEqual(got["topology_graphs"], ["g.html"])

    def test_mixed_json_and_html_in_same_dir(self):
        """A topology dir with both .json and .html returns both, Sankey last."""
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            d = root / "output" / "plots" / "mn" / "may_2026" / "topology_graphs"
            d.mkdir(parents=True)
            (d / "as_city_layered_sankey.json").write_text("{}")
            (d / "as_graph.html").write_text("<html></html>")
            got = period_analyses(root, "mn", "may_2026")
            # topology_graphs orders the layered Sankey after the network graphs
            self.assertEqual(
                got["topology_graphs"],
                ["as_graph.html", "as_city_layered_sankey.json"],
            )
