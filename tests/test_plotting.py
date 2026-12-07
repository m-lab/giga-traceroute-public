"""Tests for the shared figure-JSON writer and the no-inline regression guard."""

import json
import os
import re
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import plotly.graph_objects as go

from giga_traceroute.plotting import write_plotly_json

REPO_ROOT = Path(__file__).resolve().parent.parent
SCAN_ROOTS = [REPO_ROOT / "giga_traceroute", REPO_ROOT / "scripts",
              REPO_ROOT / "server_reports"]


def _iter_py_files(root):
    """Yield .py files under root, pruning caches and large generated output
    trees (plots_*/reports_*) so the scan stays fast even next to a 500 MB
    server_reports/config tree."""
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames
                       if d != "__pycache__"
                       and not d.startswith(("plots_", "reports_"))]
        for f in filenames:
            if f.endswith(".py"):
                yield Path(dirpath) / f


class WritePlotlyJsonTests(unittest.TestCase):
    def _fig(self):
        f = go.Figure(go.Bar(x=[1, 2], y=[3, 4]))
        f.update_layout(title="t")
        return f

    def test_writes_data_layout_config_envelope(self):
        with TemporaryDirectory() as tmp:
            out = write_plotly_json(self._fig(), str(Path(tmp) / "x.json"),
                                    config={"responsive": True})
            spec = json.loads(Path(out).read_text())
            self.assertEqual(set(spec), {"data", "layout", "config"})
            self.assertEqual(spec["data"][0]["type"], "bar")
            self.assertEqual(spec["config"]["responsive"], True)

    def test_normalizes_html_extension_to_json(self):
        with TemporaryDirectory() as tmp:
            out = write_plotly_json(self._fig(), str(Path(tmp) / "x.html"))
            self.assertTrue(out.endswith("x.json"))
            self.assertTrue(Path(out).exists())

    def test_small_output_no_inlined_library(self):
        with TemporaryDirectory() as tmp:
            out = write_plotly_json(self._fig(), str(Path(tmp) / "x.json"))
            text = Path(out).read_text()
            # a data-only artifact is KB-sized and carries no library/HTML —
            # if plotly.js were inlined this would be multi-MB with <script>.
            self.assertLess(len(text), 50_000)
            for marker in ("plotly.min", "<script", "cdn.plot.ly"):
                self.assertNotIn(marker, text)


class NoInlinePlotlyRegressionTests(unittest.TestCase):
    """No plotly figure may be written to HTML/JSON directly — everything goes
    through write_plotly_json. Matches ANY identifier (not just ``fig*``), so a
    ``chart.write_html`` slips through nowhere. pyvis ``net.write_html`` (vis.js
    network graphs, intentionally HTML) is the one exemption."""

    def test_no_direct_figure_output(self):
        pat = re.compile(r"\b(\w+)\.(write_html|to_html|write_json|to_json)\(")
        offenders = []
        for root in SCAN_ROOTS:
            if not root.exists():
                continue
            for py in _iter_py_files(root):
                if py.name == "plotting.py":
                    continue
                for i, line in enumerate(py.read_text().splitlines(), 1):
                    for m in pat.finditer(line):
                        if m.group(1) == "net":   # pyvis vis.js graphs — allowed
                            continue
                        offenders.append(
                            f"{py.relative_to(REPO_ROOT)}:{i}: {line.strip()}")
        self.assertEqual(offenders, [],
                         "use write_plotly_json:\n" + "\n".join(offenders))
