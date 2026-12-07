"""Shared figure-JSON writer (code/data separation, issue #9).

Analysis modules write each plot as a small JSON envelope
``{data, layout, config}`` instead of a self-contained HTML file. The webapp
loads Plotly once and renders these via ``Plotly.newPlot``, so the ~4.85 MB
library is fetched and parsed once per page rather than once per plot.
"""

from __future__ import annotations

import json
from pathlib import Path

import plotly.io as pio


def write_plotly_json(fig, path, *, config=None) -> str:
    """Write ``fig`` as a ``{data, layout, config}`` JSON envelope.

    The output path is normalized to a ``.json`` suffix (a ``.html`` path is
    accepted and rewritten), so existing call sites can pass their current
    paths unchanged. ``config`` is the optional Plotly render config (e.g.
    ``{"responsive": True}``); it is not part of ``fig.to_json()`` so it is
    stored explicitly. Returns the path written.
    """
    out = Path(path).with_suffix(".json")
    spec = json.loads(pio.to_json(fig))          # numpy/pandas-safe {data, layout}
    spec["config"] = config or {}
    out.write_text(json.dumps(spec, separators=(",", ":")), encoding="utf-8")
    return str(out)
