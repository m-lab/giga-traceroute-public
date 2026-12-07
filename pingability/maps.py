"""Maps of school-IP responsiveness.

Two ``scattergeo`` figures per country for one month: one per granularity. Same
geometry in both, so the difference between them *is* the population whose
network was reached but whose own address stayed silent.

Colour is pinned to 0-1 on both maps and across all countries — an
auto-scaled colour axis would make a country where everything answers look
identical to one where nothing does.

Markers are one per distinct coordinate, not per IP. HERMES geolocates at city
level (137,734 IPs sat at 1,514 coordinates in Aug 2026), so per-IP markers
stack hundreds deep and claim precision that is not there. A side effect worth
keeping: no IP address reaches the figure, which is a stronger guarantee than
gating hover text on ``GIGA_EXCLUDE_SCHOOLS``.

Figures are written through ``giga_traceroute.plotting.write_plotly_json``.
``tests/test_plotting.py`` scans ``scripts/`` and fails on any raw
``write_html``; inlining Plotly per figure would also cost 4.85 MB x 56.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from giga_traceroute.plotting import write_plotly_json
from pingability.metrics import METRICS, location_summary

#: Same pinned bundle the webapp uses (webapp/templates/country.html).
PLOTLY_CDN = "https://cdn.plot.ly/plotly-3.4.0.min.js"
PLOTLY_SRI = "sha256-KEmPoupLpFyGMyGAiOsiNDbKDKAvxXAn/W+oQa0ZAfk="

#: Red -> amber -> green. Low fraction is the bad case, so it is the red end.
COLORSCALE = [
    [0.0, "#b2182b"], [0.25, "#ef8a62"], [0.5, "#f7f7a0"],
    [0.75, "#7fbf7b"], [1.0, "#1a7837"],
]



def _hover_rows(df: pd.DataFrame, spec: dict) -> list[str]:
    """Hover text per location. No IP address is ever rendered — the markers are
    coordinate aggregates, so there is no individual IP to name."""
    rows = []
    for _, r in df.iterrows():
        frac = r["frac"]
        frac_txt = "n/a" if pd.isna(frac) else f"{float(frac) * 100:.0f}%"
        rows.append("<br>".join([
            f"<b>{r['src_city'] or 'unknown location'}</b>",
            f"{spec['label']}: {frac_txt}",
            f"{int(r['n_responsive']):,} of {int(r['n_ips']):,} IPs responsive",
            f"{int(r['n_meas']):,} measurements",
        ]))
    return rows


def responsiveness_map(ip_flags: pd.DataFrame, country: str, metric: str,
                       *, month: str | None = None) -> go.Figure:
    """One responsiveness map for ``country`` at the ``metric`` granularity.

    ``ip_flags`` is the output of ``metrics.add_ip_flags``, already filtered to
    the country and month being plotted. Markers are one per distinct
    coordinate, not one per IP: HERMES geolocates at city level, so per-IP
    markers stack hundreds deep on a single point. Colour is the share of IPs
    at that location that are responsive; size is how many IPs sit there.
    """
    if metric not in METRICS:
        raise ValueError(
            f"unknown metric {metric!r}; expected one of {sorted(METRICS)}")
    spec = METRICS[metric]

    df = location_summary(ip_flags, metric)
    n_ips = pd.to_numeric(df["n_ips"], errors="coerce").fillna(0) if len(df) else df
    sizes = (7 + 8 * np.log10(n_ips.clip(lower=1) + 1)) if len(df) else []

    fig = go.Figure(go.Scattergeo(
        lat=df["src_lat"].tolist(),
        lon=df["src_lon"].tolist(),
        text=_hover_rows(df, spec),
        hoverinfo="text",
        mode="markers",
        marker=dict(
            size=sizes.tolist() if len(df) else [],
            sizemode="diameter",
            color=pd.to_numeric(df["frac"], errors="coerce").tolist(),
            cmin=0, cmax=1,
            colorscale=COLORSCALE,
            line=dict(width=0.5, color="rgba(40,40,40,0.6)"),
            colorbar=dict(
                title=dict(text=f"share of IPs<br>{spec['label']}", side="right"),
                tickformat=".0%", thickness=14, len=0.7,
            ),
        ),
    ))

    when = f" — {month}" if month else ""
    fig.update_layout(
        title=dict(text=(
            f"{country}: Giga Meter client-IP responsiveness at "
            f"{spec['granularity']} "
            f"granularity{when}<br>"
            f"<sup>{spec['label']} · pingable-proxy (traceroute destination "
            f"reachability, not ICMP echo) · {int(n_ips.sum()) if len(df) else 0:,} "
            f"Giga Meter client IPs at {len(df):,} locations</sup>")),
        geo=dict(
            scope="world", fitbounds="locations",
            showland=True, landcolor="#f2f2ef",
            showcountries=True, countrycolor="#bbbbbb",
            showocean=True, oceancolor="#e8f1f6",
            showlakes=False, resolution=50,
        ),
        margin=dict(l=10, r=10, t=76, b=10),
        height=560,
    )
    return fig


def write_country_figures(ip_flags: pd.DataFrame, country: str, month: str,
                          out_dir) -> dict:
    """Write both granularities for one country. Returns figure specs by name.

    PNG export is attempted only when ``kaleido`` is installed; without it the
    JSON and the index page are still produced.
    """
    out_dir = Path(out_dir) / country
    out_dir.mkdir(parents=True, exist_ok=True)
    slug = month.replace("-", "")
    figures = {}

    for metric, suffix in [("reach_dest", "ip"), ("is_reaching_dst_asn", "asn")]:
        fig = responsiveness_map(ip_flags, country, metric, month=month)
        path = out_dir / f"pingability_{suffix}_{slug}.json"
        written = write_plotly_json(fig, str(path), config={"responsive": True})
        # Read the envelope back rather than re-serialising the figure: one
        # source of truth, and the repo's no-inline guard forbids fig.to_json.
        figures[f"{country}_{suffix}"] = json.loads(
            Path(written).read_text(encoding="utf-8"))
        try:
            fig.write_image(str(path.with_suffix(".png")), width=1100,
                            height=560, scale=2)
        except Exception as exc:              # kaleido missing or export failed
            figures.setdefault("_png_errors", []).append(f"{country}/{suffix}: {exc}")

    return figures


_SHARED_CSS = """
  body { font-family: -apple-system, Arial, sans-serif; margin: 24px auto;
         max-width: 1180px; color: #222; }
  h1 { font-size: 20px; margin-bottom: 4px; }
  p.note { color: #555; font-size: 13px; line-height: 1.5; max-width: 82ch; }
  .pair { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
  @media (max-width: 900px) { .pair { grid-template-columns: 1fr; } }
  .fig { min-height: 560px; }
  table.idx { border-collapse: collapse; font-size: 13px; margin-top: 18px; }
  table.idx th, table.idx td { border: 1px solid #ddd; padding: 4px 10px;
                               text-align: right; }
  table.idx th { background: #f0f0f0; }
  table.idx td.cc, table.idx th.cc { text-align: left; }
  a { color: #14568c; }
"""

_CAVEAT = """<p class="note"><strong>pingable-proxy:</strong> traceroute
destination reachability from M-Lab scamper traces, not ICMP echo. The
<em>IP</em> map is the school's own egress address answering; the <em>ASN</em>
map is the forward path reaching the school's network
(<code>is_reaching_dst_asn</code>, which is the <em>client's</em> ASN despite
the name). The gap between the two is the population whose network was reached
but whose own address stayed silent. Colour is pinned 0-100% on every map so
countries are comparable. One marker is one geolocated <em>location</em>, sized
by how many IPs sit there - HERMES geolocates at city level, so a marker can
stand for hundreds of IPs. Counts are IP-keyed, and cover every Giga Meter
client IP measured in the country, which is broader than the school
registry.</p>"""

_COUNTRY_PAGE = """<!doctype html>
<meta charset="utf-8">
<title>{cc} school-IP pingability - {month}</title>
<script src="{cdn}" integrity="{sri}" crossorigin="anonymous"></script>
<style>{css}</style>
<h1>{cc} - school-IP responsiveness, {month}</h1>
<p class="note"><a href="../index.html">&larr; all countries</a></p>
{caveat}
<div class="pair">{divs}</div>
<script>
const FIGS = {figs};
for (const [id, spec] of Object.entries(FIGS)) {{
  Plotly.newPlot(id, spec.data, spec.layout,
                 {{responsive: true, displayModeBar: false}});
}}
</script>
"""

_LANDING_PAGE = """<!doctype html>
<meta charset="utf-8">
<title>School-IP pingability - {month}</title>
<style>{css}</style>
<h1>School-IP responsiveness - {month}</h1>
{caveat}
<p class="note">One page per country, each with the IP-granularity and
ASN-granularity map side by side. Full table:
<a href="pingability_country_month.html">country x month</a>
(<a href="pingability_country_month.csv">csv</a>).</p>
<table class="idx">
<thead><tr><th class="cc">Country</th><th>IPs measured</th>
<th>Locations</th><th>% responsive (IP)</th><th>% responsive (ASN)</th></tr></thead>
<tbody>
{rows}
</tbody></table>
"""


def write_country_page(country: str, figures: dict, month: str, out_dir) -> str:
    """One page per country: Plotly once from CDN, that country's two figures.

    Per-country rather than one combined page purely for size: 50 figures
    inlined on a single page came to 854 kB, over the 300 kB budget, while each
    country's own page is ~35 kB.
    """
    out_dir = Path(out_dir) / country
    out_dir.mkdir(parents=True, exist_ok=True)
    keys = [f"{country}_{s}" for s in ("ip", "asn") if f"{country}_{s}" in figures]
    divs = "".join(f'<div class="fig" id="{k}"></div>' for k in keys)
    path = out_dir / "index.html"
    path.write_text(_COUNTRY_PAGE.format(
        cc=country, month=month, cdn=PLOTLY_CDN, sri=PLOTLY_SRI,
        css=_SHARED_CSS, caveat=_CAVEAT, divs=divs,
        figs=json.dumps({k: figures[k] for k in keys}, separators=(",", ":")),
    ), encoding="utf-8")
    return str(path)


def write_index(figures: dict, month: str, out_path, summary=None) -> str:
    """Landing page linking to the per-country pages.

    Carries no figure data itself, so it stays a few kB however many countries
    are in the corpus.
    """
    out_path = Path(out_path)
    figures = {k: v for k, v in figures.items() if not k.startswith("_")}
    countries = sorted({k.rsplit("_", 1)[0] for k in figures})
    summary = summary or {}

    rows = []
    for cc in countries:
        s = summary.get(cc, {})
        def cell(key, pct=False):
            v = s.get(key)
            if v is None:
                return "-"
            return f"{v * 100:.1f}%" if pct else f"{int(v):,}"
        rows.append(
            f'<tr><td class="cc"><a href="{cc}/index.html">{cc}</a></td>'
            f"<td>{cell('n_ips')}</td><td>{cell('n_locations')}</td>"
            f"<td>{cell('frac_ip', True)}</td><td>{cell('frac_asn', True)}</td></tr>")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(_LANDING_PAGE.format(
        month=month, css=_SHARED_CSS, caveat=_CAVEAT, rows="\n".join(rows),
    ), encoding="utf-8")
    return str(out_path)
