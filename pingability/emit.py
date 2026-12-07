"""Table emitters for the pingability country-month table.

Three formats, because they serve three different destinations:

* ``to_csv`` — tidy long format for further analysis
* ``to_markdown`` — the repo and chat
* ``to_gdoc_html`` — Google Docs. This one exists because markdown and TSV both
  paste into a Doc as *plain text*; only real table markup survives as a table.

Every emitter carries the pingable-proxy caveat and the note that
``is_reaching_dst_asn`` is the client's ASN. Those two facts have each already
produced a wrong published number, so they are not optional footnotes.
"""

from __future__ import annotations

import html
from pathlib import Path

import pandas as pd

from pingability.metrics import TABLE_COLUMNS

PROXY_NOTE = (
    "pingable-proxy: traceroute destination reachability from M-Lab scamper "
    "traces, NOT ICMP echo. An IP counts as responsive in a month when at "
    "least half of its reachability-known measurements answered."
)

ASN_NOTE = (
    "frac_asn uses is_reaching_dst_asn, which means the forward path reached "
    "the CLIENT's ASN (the school's), not the server's, despite the column name."
)

POPULATION_NOTE = (
    "Unsuffixed columns cover every Giga Meter client IP measured in the "
    "country, which is broader than the school registry: month-matched, 59.6% "
    "of IP-months are registry-listed. The *_registry columns restrict to IPs "
    "the monthly registry listed that month, and are n/a from 2026-06 on "
    "because the registry snapshots stop at 2026-05 (see "
    "registry_snapshot_ips). The filter moves some countries a lot "
    "(LK 10.0% -> 1.9%, TT 30.8% -> 44.5%), so read the pair, not one column."
)

IP_NOTE = (
    "Counts are IP-keyed, never school-keyed: the IP-to-school ratio across "
    "this corpus ranges 0.92x-11.6x with no consistent direction. The newest "
    "month is partial (data to the run date)."
)

CSV_READ_NOTE = (
    "Read this file with pd.read_csv(path, comment='#', keep_default_na=False, "
    "na_values=['']) — Namibia's country code is NA, which pandas otherwise "
    "reads as a missing value, silently reducing the table to 27 countries. "
    "The country_name column survives a naive read either way."
)

NOTES = (PROXY_NOTE, ASN_NOTE, POPULATION_NOTE, IP_NOTE)

#: Columns rendered as percentages in the prose formats.
_PCT = ("frac_ip", "frac_asn", "frac_ip_measurement_level",
        "frac_asn_measurement_level", "frac_ip_registry",
        "frac_asn_registry", "geo_coverage")

_HEADERS = {
    "country": "Code",
    "country_name": "Country",
    "month": "Month",
    "n_ips_measured": "IPs measured",
    "n_ips_known_ip": "IPs w/ IP-reach known",
    "n_ips_responsive_ip": "IPs responsive (IP)",
    "frac_ip": "% responsive (IP)",
    "n_ips_known_asn": "IPs w/ ASN-reach known",
    "n_ips_responsive_asn": "IPs responsive (ASN)",
    "frac_asn": "% responsive (ASN)",
    "frac_ip_measurement_level": "% responsive (IP, per-measurement)",
    "frac_asn_measurement_level": "% responsive (ASN, per-measurement)",
    "n_ips_registry": "IPs in registry",
    "frac_ip_registry": "% responsive (IP, registry only)",
    "frac_asn_registry": "% responsive (ASN, registry only)",
    "registry_snapshot_ips": "Registry IPs that month (global)",
    "n_meas": "Measurements",
    "n_ips_lowvol": "IPs with <3 meas",
    "geo_coverage": "% IPs geolocated",
    "nesting_violations": "Nesting violations",
}


def _fmt(col, val):
    if pd.isna(val):
        return "n/a"
    if col in _PCT:
        return f"{float(val) * 100:.1f}%"
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        return f"{int(val):,}" if float(val).is_integer() else f"{val:.3f}"
    return str(val)


#: Compact per-country view. The full country x month table runs to 409 rows
#: and 20 columns, which is not something anyone pastes into a document.
SUMMARY_COLUMNS = (
    "country", "country_name", "n_ips_measured", "frac_ip", "frac_asn",
    "frac_ip_measurement_level", "n_meas",
)


def summary_table(table: pd.DataFrame, month: str) -> pd.DataFrame:
    """One row per country for ``month``, most responsive first.

    Returns an empty frame (with the right columns) for a month with no data,
    rather than raising — a missing month is a normal state here.
    """
    cols = [c for c in SUMMARY_COLUMNS if c in table.columns]
    if table.empty or "month" not in table.columns:
        return pd.DataFrame(columns=cols)
    sub = table[table["month"].astype(str) == str(month)]
    if sub.empty:
        return pd.DataFrame(columns=cols)
    return (sub[cols]
            .sort_values("frac_ip", ascending=False, na_position="last")
            .reset_index(drop=True))


def to_csv(table: pd.DataFrame) -> str:
    """Tidy long CSV, with the caveats as leading ``#`` comment lines."""
    header = "".join(f"# {n}\n" for n in NOTES + (CSV_READ_NOTE,))
    return header + table.to_csv(index=False, lineterminator="\n")


def to_markdown(table: pd.DataFrame, *, title: str | None = None) -> str:
    """Markdown table plus the caveats. Renders in the repo and in chat."""
    cols = _columns_of(table)
    lines = [f"# {title or 'School-IP pingability by country and month'}", ""]
    lines += [f"**{PROXY_NOTE}**", ""]
    lines += [f"_{n}_\n" for n in (ASN_NOTE, POPULATION_NOTE, IP_NOTE)]
    lines.append("")
    lines.append("| " + " | ".join(_HEADERS.get(c, c) for c in cols) + " |")
    lines.append("|" + "|".join("---" for _ in cols) + "|")
    for _, row in table.iterrows():
        lines.append("| " + " | ".join(_fmt(c, row[c]) for c in cols) + " |")
    return "\n".join(lines) + "\n"


def _columns_of(table: pd.DataFrame) -> list:
    """Preserve the canonical column order for whichever view was passed."""
    order = (SUMMARY_COLUMNS
             if set(table.columns) <= set(SUMMARY_COLUMNS) else TABLE_COLUMNS)
    return [c for c in order if c in table.columns]


def to_gdoc_html(table: pd.DataFrame, *, title: str | None = None) -> str:
    """Self-contained HTML table that pastes into a Google Doc as a table.

    Inline styles only — Docs discards a stylesheet on paste but keeps
    element-level ``style`` attributes.
    """
    cols = _columns_of(table)
    th = ('style="border:1px solid #999;padding:4px 8px;background:#eee;'
          'text-align:left;font-weight:bold"')
    td = 'style="border:1px solid #ccc;padding:4px 8px"'

    parts = [
        f"<h2>{html.escape(title or 'School-IP pingability by country and month')}</h2>",
        f"<p><strong>{html.escape(PROXY_NOTE)}</strong></p>",
        f"<p><em>{html.escape(ASN_NOTE)}</em></p>",
        f"<p><em>{html.escape(POPULATION_NOTE)}</em></p>",
        f"<p><em>{html.escape(IP_NOTE)}</em></p>",
        '<table style="border-collapse:collapse;font-family:Arial,sans-serif;'
        'font-size:10pt">',
        "<thead><tr>"
        + "".join(f"<th {th}>{html.escape(_HEADERS.get(c, c))}</th>" for c in cols)
        + "</tr></thead>",
        "<tbody>",
    ]
    for _, row in table.iterrows():
        parts.append(
            "<tr>" + "".join(f"<td {td}>{html.escape(_fmt(c, row[c]))}</td>"
                             for c in cols) + "</tr>")
    parts += ["</tbody></table>"]
    return "\n".join(parts) + "\n"


def write_all(table: pd.DataFrame, out_dir, *, summary_month: str | None = None) -> list[str]:
    """Write the full table in all three formats, plus — when ``summary_month``
    is given — the compact per-country summary for that month.

    The summary is the one that gets pasted into a document; the full table is
    for analysis.
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = [
        ("pingability_country_month.csv", to_csv(table)),
        ("pingability_country_month.md", to_markdown(table)),
        ("pingability_country_month.html", to_gdoc_html(table)),
    ]
    if summary_month:
        summary = summary_table(table, summary_month)
        if not summary.empty:
            title = f"School-IP responsiveness by country — {summary_month}"
            outputs += [
                (f"pingability_summary_{summary_month.replace('-', '')}.csv",
                 to_csv(summary)),
                (f"pingability_summary_{summary_month.replace('-', '')}.md",
                 to_markdown(summary, title=title)),
                (f"pingability_summary_{summary_month.replace('-', '')}.html",
                 to_gdoc_html(summary, title=title)),
            ]

    written = []
    for name, text in outputs:
        path = out_dir / name
        path.write_text(text, encoding="utf-8")
        written.append(str(path))
    return written
