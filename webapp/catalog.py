"""Filesystem discovery for the country study viewer. No Flask imports."""
from __future__ import annotations

import calendar
import csv
import html
import io
import json
import logging
import os
import re
from pathlib import Path
from urllib.parse import quote

import markdown
import nh3
import pycountry
import yaml

# Pipeline output layout, relative to the repo root (mirrors
# giga_traceroute/paths.py; kept local so the webapp needn't import the pipeline).
RESULTS_DIR = "output/results"
PLOTS_DIR = "output/plots"

FIGURE_CAPTIONS_PATH = Path(__file__).resolve().parent / "figure_captions.yaml"
_CAPTIONS_CACHE: dict[str, str] | None = None

_MONTHS = ("January|February|March|April|May|June|July|August|September|"
           "October|November|December")
# Strip a trailing period label in any form the pipeline emits:
#   " April 2026"  (transit_countries)  and  "_may_2026"  (transit_concentration).
# Case-insensitive, with space OR underscore separators on both sides.
_PERIOD_SUFFIX_RE = re.compile(rf"[ _](?:{_MONTHS})[ _]\d{{4}}$", re.IGNORECASE)


def load_figure_captions(path: Path = FIGURE_CAPTIONS_PATH) -> dict[str, str]:
    """Load the figure-caption map; empty on missing/invalid file."""
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except Exception as exc:  # malformed YAML
        logging.getLogger("webapp.catalog").warning(
            "figure_captions.yaml unreadable: %s", exc)
        return {}
    if not isinstance(data, dict):
        logging.getLogger("webapp.catalog").warning(
            "figure_captions.yaml: expected a mapping, got %s", type(data).__name__)
        return {}
    return {str(k): str(v).strip() for k, v in data.items()}


def _figure_captions() -> dict[str, str]:
    global _CAPTIONS_CACHE
    if _CAPTIONS_CACHE is None:
        _CAPTIONS_CACHE = load_figure_captions()
    return _CAPTIONS_CACHE


def caption_key(analysis: str, filename: str, period_label: str | None) -> str:
    """Figure identity: <analysis>/<stem>, period label stripped."""
    stem = filename.rsplit(".", 1)[0]
    if period_label and stem.endswith(period_label):
        stem = stem[: -len(period_label)].rstrip(" _")
    stem = _PERIOD_SUFFIX_RE.sub("", stem)
    return f"{analysis}/{stem}"


def caption_for(analysis: str, filename: str, period_label: str | None) -> str | None:
    """Caption text for a figure, or None if none is configured."""
    return _figure_captions().get(caption_key(analysis, filename, period_label))


def _flag(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in ("1", "true", "yes", "on")


def _flag_default_true(name: str) -> bool:
    """Like _flag, but an unset variable means True (fail-closed)."""
    raw = os.environ.get(name)
    if raw is None or not raw.strip():
        return True
    return raw.strip().lower() in ("1", "true", "yes", "on")


def _exclude_security() -> bool:
    """Whether to hide the (sensitive) security reports — set for public export."""
    return _flag("GIGA_EXCLUDE_SECURITY")


def security_enabled() -> bool:
    """Whether security content is shown at all (used to hide every mention of
    it — stat, badge, tab — in a public export)."""
    return not _exclude_security()


def _exclude_schools() -> bool:
    """Whether to hide the school-level study — set for public export.

    Per-school output keys on GIGA's own `giga_id_school`. Even though no name
    or coordinate is exposed, the identifier is stable and re-identifiable by
    anyone holding GIGA's registry, and ministries are stakeholders alongside
    M-Lab. Defaults to hidden; publication is a separate decision.
    """
    return _flag_default_true("GIGA_EXCLUDE_SCHOOLS")


def schools_enabled() -> bool:
    """Whether school-level content is shown at all."""
    return not _exclude_schools()


def _exclude_downloads() -> bool:
    """Whether to hide the raw-parquet download links — set for public export."""
    return _flag("GIGA_EXCLUDE_DOWNLOADS")


def _advisory_visible() -> bool:
    """Whether to offer the per-period list of flagged measurement UUIDs.

    It rides the same gate as the raw parquet by default: a measurement UUID
    resolves to a public M-Lab row, so a list of a country's *school* tests
    discloses roughly what the school-IP lists do, and those are withheld from
    the public export. ``GIGA_PUBLISH_ADVISORY=1`` is the deliberate opt-in for
    an export that wants the advisory list without the parquets.
    """
    return _flag("GIGA_PUBLISH_ADVISORY") or not _exclude_downloads()


def static_base() -> str:
    """URL prefix when the site is served under a sub-path (e.g. a bucket name).

    Empty for the live app (root-absolute URLs). Set ``GIGA_STATIC_BASE`` (e.g.
    ``/giga_traceroutes``) for a static export served from that path, and every
    generated URL is prefixed with it.
    """
    return os.environ.get("GIGA_STATIC_BASE", "").rstrip("/")


def index_href() -> str:
    b = static_base()
    return f"{b}/" if b else "/"


def country_href(cc: str) -> str:
    """Link to a country page: flat ``.html`` for static hosting (GCS's endpoint
    has no sub-directory index), or the dir-style route for the live app.

    Static is signalled by ``GIGA_STATIC_BASE`` being SET (the freeze always
    sets it, the live app never does) — not by it being non-empty, because a
    static export served at a domain root has an empty base."""
    if os.environ.get("GIGA_STATIC_BASE") is not None:
        return f"{static_base()}/country/{cc}.html"
    return f"/country/{cc}/"


def static_url(path: str) -> str:
    return f"{static_base()}/static/{path}"


def plot_base() -> str:
    """Where plot files are served from; defaults to the site's own base.

    For a split deploy — pages on GitHub Pages, the 1.4 GB of plots on a bucket —
    set ``GIGA_PLOT_BASE`` to the bucket URL (e.g.
    ``https://storage.googleapis.com/giga_traceroutes``). Plotly plot JSON is
    fetched cross-origin (CORS-allowed on the bucket) and rendered client-side
    via ``Plotly.newPlot``; only pyvis network-graph HTML files use an iframe.
    """
    return os.environ.get("GIGA_PLOT_BASE", "").rstrip("/") or static_base()


def iso3_for(cc: str, config_iso3: str | None = None) -> str | None:
    """ISO 3166-1 alpha-3 for a lowercase alpha-2 code.

    Prefers an explicit config value; falls back to pycountry lookup.
    """
    if config_iso3:
        return config_iso3.upper()
    match = pycountry.countries.get(alpha_2=cc.upper())
    return match.alpha_3 if match else None


def _config_iso3(cfg: dict) -> str | None:
    for lst in cfg.get("school_ip_lists") or []:
        if isinstance(lst, dict) and lst.get("iso3_code"):
            return lst["iso3_code"]
    return None


def _slugify_period(label: str) -> str:
    """Period label -> directory slug, matching giga_traceroute.config.plot_dir."""
    return (label.lower().replace(" ", "_").replace("(", "").replace(")", "")
            .replace("+", "plus"))


def _load_config_for_cc(root: Path, cc: str) -> dict | None:
    cfg_dir = root / "case_studies"
    if not cfg_dir.is_dir():
        return None
    for cfg_path in cfg_dir.glob("*/config.yaml"):
        if cfg_path.parent.name == "_template":
            continue
        cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
        if (cfg.get("country_code") or "").lower() == cc.lower():
            return cfg
    return None


def parquet_for_period(root: Path, cc: str, period: str) -> Path | None:
    """Absolute path of the parquet backing a period, or None if unavailable.

    The period slug is matched against each data period's label. A within-month
    range slug (e.g. ``april_2026_1-15``) downloads its parent month's parquet,
    since parquets are cached per month. Only paths declared in the config are
    ever returned (never raw URL input), so this is safe to serve from.
    """
    cfg = _load_config_for_cc(root, cc)
    if not cfg:
        return None
    base = re.sub(r"_\d+-\d+$", "", period)  # strip a trailing range suffix
    for per in cfg.get("data_periods") or []:
        label, rel = per.get("label"), per.get("parquet")
        if not label or not rel:
            continue
        if _slugify_period(label) in (period, base):
            return (root / rel).resolve()
    return None


def _human_size(n: int) -> str:
    size = float(n)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            return f"{size:.0f} {unit}" if unit in ("B", "KB") else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def download_info(root: Path, cc: str, period: str | None) -> dict | None:
    """Download metadata for a period's raw parquet, or None if not on disk.

    The URL is the live streaming route by default. For a static export set
    ``GIGA_DOWNLOAD_BASE`` (e.g. ``/cache``) and the URL points straight at the
    parquet object there instead, so the big files are served from a bucket.
    """
    if not period or _exclude_downloads():
        return None
    base = os.environ.get("GIGA_DOWNLOAD_BASE", "").rstrip("/")

    path = parquet_for_period(root, cc, period)
    if path is not None and path.is_file():
        name, size = path.name, path.stat().st_size
    else:
        # Not on disk. That is the normal case when freezing the site in CI,
        # where output/cache/ is gitignored and the parquets live on a bucket,
        # so fall back to the committed manifest of names and sizes. Without a
        # download base there is nothing to point at, since the streaming route
        # needs the local file.
        entry = _parquet_manifest(root).get(cc, {}).get(period)
        if not entry or not base:
            return None
        name, size = entry["filename"], entry["bytes"]

    url = f"{base}/{name}" if base else f"/download/parquet/{cc}/{period}"
    return {"url": url, "filename": name, "size": _human_size(size)}


def advisory_rows(root: Path, slug: str, cc: str, period: str | None) -> tuple | None:
    """``(header, rows)`` of the advisory flags for one period, or None.

    Slices the country-wide ``<cc>_advisory_flags.csv`` written by
    ``advisory_flags.write_csv`` down to the selected period, matching on the
    ``period`` column's slug. A within-month range slug (``april_2026_1-15``)
    takes its parent month's rows, like the parquet does.
    """
    if not period:
        return None
    path = root / RESULTS_DIR / slug / f"{cc}_advisory_flags.csv"
    if not path.is_file():
        return None
    base = re.sub(r"_\d+-\d+$", "", period)  # strip a trailing range suffix
    try:
        with path.open(newline="", encoding="utf-8") as fh:
            reader = csv.reader(fh)
            header = next(reader, None)
            if not header or "period" not in header:
                return None
            i = header.index("period")
            rows = [r for r in reader
                    if len(r) > i and _slugify_period(r[i]) in (period, base)]
    except OSError:
        return None
    return header, rows


def advisory_csv(root: Path, slug: str, cc: str, period: str | None) -> str | None:
    """The period's advisory flags as CSV text, or None if there are none."""
    if not _advisory_visible():
        return None
    found = advisory_rows(root, slug, cc, period)
    if not found or not found[1]:
        return None
    header, rows = found
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(header)
    writer.writerows(rows)
    return buf.getvalue()


def advisory_info(root: Path, slug: str, cc: str, period: str | None) -> dict | None:
    """Download metadata for the period's flagged measurement UUIDs, or None.

    Unlike the parquet this is generated on demand from a small committed CSV,
    so the URL is a site-relative path that the live route serves and the
    static freeze writes as a real file.
    """
    if not _advisory_visible():
        return None
    found = advisory_rows(root, slug, cc, period)
    if not found or not found[1]:
        return None
    return {
        "url": f"{static_base()}/download/advisory/{cc}/{period}.csv",
        "filename": f"{cc}_flagged_uuids_{period}.csv",
        "count": len(found[1]),
    }


def list_countries(root: Path) -> list[dict]:
    """Countries that have a config and plots (a local plots/<cc>/ dir, or an
    entry in the plots manifest when the plots live on a bucket)."""
    countries = []
    cfg_dir = root / "case_studies"
    if not cfg_dir.is_dir():
        return countries
    manifest = _plots_manifest(root)
    for cfg_path in sorted(cfg_dir.glob("*/config.yaml")):
        if cfg_path.parent.name == "_template":
            continue
        cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
        code = cfg.get("country_code")
        if not code:
            continue
        cc = code.lower()
        if not ((root / PLOTS_DIR / cc).is_dir() or cc in manifest):
            continue
        iso3 = iso3_for(cc, _config_iso3(cfg))
        has_security = bool(iso3) and not _exclude_security() and (
            root / RESULTS_DIR / "security" / iso3
        ).is_dir()
        countries.append({
            "cc": cc,
            "slug": cfg_path.parent.name,
            "name": cfg.get("country_name", cc.upper()),
            "iso3": iso3,
            "has_security": has_security,
        })
    countries.sort(key=lambda c: c["name"])
    return countries


SPECIAL_PERIODS = {"cross_period", "legacy"}

# lowercase full month name -> month number, e.g. {"october": 10}
_MONTHS = {calendar.month_name[i].lower(): i for i in range(1, 13)}

_PERIOD_RE = re.compile(r"^([a-z]+)_(\d{4})(?:_(\d+)-(\d+))?$")


def _range_label(month_num: int, start: str, end: str) -> str:
    return f"{calendar.month_name[month_num]} {start}–{end}"


def _period_names(root: Path, cc: str) -> list[str]:
    """Period slugs for a country: local plot dirs, or the manifest keys."""
    plots_dir = root / PLOTS_DIR / cc
    if plots_dir.is_dir():
        return sorted(p.name for p in plots_dir.iterdir() if p.is_dir())
    return sorted(_plots_manifest(root).get(cc, {}).keys())


def list_periods(root: Path, cc: str) -> dict:
    months: dict[str, dict] = {}
    specials: list[dict] = []
    entries = _period_names(root, cc)
    if not entries:
        return {"months": [], "specials": []}

    for name in entries:
        if name in SPECIAL_PERIODS:
            specials.append({"key": name, "label": name.replace("_", "-").capitalize()})
            continue
        m = _PERIOD_RE.match(name)
        if not m or m.group(1) not in _MONTHS:
            # unrecognized: fail open as a special tab (never silently dropped)
            specials.append({"key": name, "label": name.replace("_", " ").title()})
            continue
        month_name, year, start, end = m.groups()
        month_num = _MONTHS[month_name]
        base_key = f"{month_name}_{year}"
        base = months.setdefault(base_key, {
            "key": base_key,
            "label": f"{calendar.month_name[month_num]} {year}",
            "year": int(year),
            "month": month_num,
            "ranges": [],
        })
        if start is not None:
            base["ranges"].append({
                "key": name,
                "label": _range_label(month_num, start, end),
            })

    ordered = sorted(months.values(), key=lambda mo: (mo["year"], mo["month"]))
    for mo in ordered:
        mo["ranges"].sort(key=lambda r: int(r["key"].rsplit("_", 1)[-1].split("-")[0]))
    return {"months": ordered, "specials": specials}


def _parquet_manifest(root: Path) -> dict:
    """{cc: {period: {filename, bytes}}} from output/plots/parquet_manifest.json.

    The counterpart of ``_plots_manifest`` for raw parquets: it lets a frozen
    export offer downloads when ``output/cache/`` is not present, which is
    always the case in CI. Written by ``scripts/build_parquet_manifest.py``.
    """
    path = root / PLOTS_DIR / "parquet_manifest.json"
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8")) or {}
    except (ValueError, OSError):
        return {}


def _plots_manifest(root: Path) -> dict:
    """{cc: {period: {analysis: [files]}}} from output/plots/manifest.json.

    Lets a deployment list available plots when the plot files themselves are
    not on the local filesystem (e.g. a container that serves plots from a
    bucket). Written by ``scripts/build_plots_manifest.py``.
    """
    path = root / PLOTS_DIR / "manifest.json"
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8")) or {}
    except (ValueError, OSError):
        return {}


def order_plot_files(analysis: str, names) -> list[str]:
    """Display order for a section's plot files.

    Alphabetical by filename, except Network Topology Graphs (``topology_graphs``)
    where the layered Sankey is placed last — after the network graphs — instead
    of sorting into the middle by its ``as_city_layered_sankey`` name.
    """
    ordered = sorted(names)
    if analysis == "topology_graphs":
        ordered.sort(key=lambda n: "sankey" in n.lower())  # stable: Sankey(s) last
    return ordered


# Analysis plot directories hidden when their content gate is closed. The
# pipeline writes these figures regardless; the gate decides who sees them.
_GATED_ANALYSES = {"school_study": schools_enabled,
                   "wifi_performance": schools_enabled}


def _analysis_visible(name: str) -> bool:
    gate = _GATED_ANALYSES.get(name)
    return gate() if gate else True


def period_analyses(root: Path, cc: str, period: str) -> dict[str, list[str]]:
    base = root / PLOTS_DIR / cc / period
    if not base.is_dir():
        # no local plot files -> fall back to the manifest (plots-on-bucket deploy)
        manifest = _plots_manifest(root).get(cc, {}).get(period, {})
        return {k: v for k, v in manifest.items() if _analysis_visible(k)}
    result: dict[str, list[str]] = {}
    for analysis_dir in sorted(base.iterdir()):
        if not analysis_dir.is_dir() or not _analysis_visible(analysis_dir.name):
            continue
        files = order_plot_files(
            analysis_dir.name,
            (f.name for f in analysis_dir.iterdir()
             if f.suffix in (".json", ".html")))
        if files:
            result[analysis_dir.name] = files
    return result


# Report section title -> plot analysis directory name.
# Kept in one place so it is easy to adjust as reports/modules evolve.
SECTION_TO_ANALYSIS: dict[str, str] = {
    "Average Path Length: Local vs International": "path_length",
    "IXP Crossing Analysis": "ixp_crossing",
    "Transit Country Dependency": "transit_countries",
    "Country Traversal Graph": "country_traversal",
    "Loss Rate Analysis": "loss_analysis",
    "Per-School Performance": "school_performance",
    "School-Level Study": "school_study",
    "Wi-Fi and School Performance": "wifi_performance",
    "Temporal Patterns": "temporal",
    "Path Quality": "path_quality",
    "RTT Decomposition": "rtt_decomposition",
    "International Transit Concentration": "transit_concentration",
    "Network Topology Graphs": "topology_graphs",
}

_MD_EXTENSIONS = ["tables", "fenced_code"]

# Report sections that only make sense across periods (they compare months).
# Hidden in a single-month view; shown under the cross-period/special tabs.
CROSS_PERIOD_SECTIONS = {"Comparative Analysis"}

_NH3_TAGS = {
    "a", "p",
    "h1", "h2", "h3", "h4", "h5", "h6",
    "ul", "ol", "li",
    "strong", "em", "code", "pre",
    "blockquote", "hr", "br",
    "table", "thead", "tbody", "tr", "th", "td",
    "span",
}


def _render_md(text: str) -> str:
    """Render markdown to sanitized HTML (reports may contain external strings)."""
    return nh3.clean(
        markdown.markdown(text, extensions=_MD_EXTENSIONS),
        tags=_NH3_TAGS,
        attributes={"a": {"href", "title"}},
    )

# Plain-language explainers shown under each analysis heading. Keyed by the
# plot analysis directory name; kept here so the copy lives in one place.
ANALYSIS_INFO: dict[str, str] = {
    "topology_graphs": "The autonomous-system graph school traffic crosses to leave the country. Nodes are networks; edges are observed links.",
    "path_length": "Hop counts from schools to domestic versus foreign servers. Fewer hops mean more direct routes.",
    "ixp_crossing": "How often traffic crosses an Internet Exchange Point, where networks peer locally instead of routing abroad.",
    "transit_countries": "The foreign countries school traffic transits before reaching its destination. More countries mean more external dependence.",
    "country_traversal": "The order countries are crossed in, not just which ones. Shows when one country is only reachable through another.",
    "transit_concentration": "How concentrated international routes are across transit providers. High concentration is a resilience risk.",
    "loss_analysis": "Packet loss along measured paths, and how it tracks with path length and distance.",
    "school_performance": "Round-trip time, throughput, and loss per school. Flags the underserved.",
    "school_study": "Measurements attributed to GIGA schools by test UUID rather than by IP address. Shows how far IP-keying misstates school counts, and per-school routing.",
    "wifi_performance": "The Wi-Fi link inside the school: generation, band, signal and security, and whether the radio — rather than the connection — is what limits the result.",
    "temporal": "How performance shifts by hour and day of week, in local time.",
    "path_quality": "Route stability and health over the period.",
    "rtt_decomposition": "Where latency accumulates: domestic access versus international transit.",
    "path_explorer": "Drill into individual measured routes, hop by hop.",
    "path_maps": "Maps of the routes traffic takes between schools and servers.",
}

# Explainers keyed by report section title, for sections with no plot folder.
SECTION_INFO: dict[str, str] = {
    "Dataset Overview": "Tests, school IPs, and destination servers for this period.",
}


def _humanize(name: str) -> str:
    return name.replace("_", " ").title()


def _blurb(title: str, analysis: str | None) -> str:
    """Plain-language explainer for a section, by title then analysis key."""
    if title in SECTION_INFO:
        return SECTION_INFO[title]
    if analysis and analysis in ANALYSIS_INFO:
        return ANALYSIS_INFO[analysis]
    return ""


def flag_emoji(cc: str) -> str:
    """Regional-indicator flag emoji for a two-letter country code."""
    cc = cc.strip().lower()
    if len(cc) != 2 or not cc.isalpha():
        return "🌐"
    return "".join(chr(0x1F1E6 + (ord(ch) - ord("a"))) for ch in cc)


def country_overview(root: Path) -> list[dict]:
    """Landing-page summary per country: months, latest period, badges."""
    overview = []
    for c in list_countries(root):
        periods = list_periods(root, c["cc"])
        months = periods["months"]
        overview.append({
            **c,
            "flag": flag_emoji(c["cc"]),
            "month_count": len(months),
            "special_count": len(periods["specials"]),
            "latest_label": months[-1]["label"] if months else "—",
        })
    return overview


def _report_path(root: Path, slug: str, cc: str) -> Path:
    return root / RESULTS_DIR / slug / f"{cc}_analysis_results.md"


# Distinct, readable hues assigned to ASNs in order of appearance within a path,
# so autonomous-system boundaries are visible at a glance.
_ASN_PALETTE = [
    "#4285F4", "#0F9D58", "#F4511E", "#9334E6", "#00897B", "#C0392B",
    "#3949AB", "#E8710A", "#0B8043", "#D81B60", "#5E35B1", "#00838F",
]

INTERESTING_PATHS_TITLE = "Interesting Example Paths"
INTERESTING_PATHS_INFO = (
    "A few notable measured routes for this period — the longest detour, the "
    "worst loss, the RTT and throughput extremes — shown hop by hop with their "
    "AS path, country path and any IXP crossings."
)

# Which measurement inputs each analysis draws on, for a per-section label.
# "traceroute" = the measured route only; "traceroute-ndt" = the route plus NDT
# speed-test metrics (RTT, throughput, loss).
_TRACEROUTE_ONLY = {
    "topology_graphs", "path_length", "ixp_crossing",
    "transit_countries", "transit_concentration", "country_traversal",
}
_TRACEROUTE_NDT = {
    "loss_analysis", "school_performance", "school_study",
    "wifi_performance", "temporal",
    "path_quality", "rtt_decomposition",
}
_DATA_SOURCE_LABEL = {
    "traceroute": ("Traceroute", "Derived from the measured route only."),
    "traceroute-ndt": ("Traceroute + NDT",
                       "Combines the route with NDT speed-test metrics "
                       "(RTT, throughput, loss)."),
}


def _data_source(analysis, title):
    """A ``{key, label, tip}`` data-source tag for a section, or None."""
    if analysis in _TRACEROUTE_ONLY:
        key = "traceroute"
    elif analysis in _TRACEROUTE_NDT or title == INTERESTING_PATHS_TITLE:
        key = "traceroute-ndt"
    else:
        return None  # Dataset Overview / Comparative Analysis / unclassified
    label, tip = _DATA_SOURCE_LABEL[key]
    return {"key": key, "label": label, "tip": tip}


def interesting_paths(root: Path, slug: str, cc: str) -> dict:
    """period_slug -> list of example-path records, from the JSON artifact."""
    path = root / RESULTS_DIR / slug / f"{cc}_interesting_paths.json"
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8")) or {}
    except (ValueError, OSError):
        return {}


def _num(v, suffix="", digits=0):
    if v is None:
        return "—"
    return f"{v:,.{digits}f}{suffix}"


def _ixp_name(raw: str) -> str:
    """Tidy an IXP code for display, e.g. 'KIXP_-_Nairobi' -> 'KIXP - Nairobi'."""
    return " ".join((raw or "").replace("_", " ").split())


def _render_interesting_paths(paths: list) -> str:
    """Trusted HTML for a period's example paths. All leaf values are escaped;
    the structure/classes are ours, so this is injected without markdown."""
    e = html.escape
    change_label = {"as": "AS change", "country": "country change", "ixp": "IXP"}
    cards = []
    for i, p in enumerate(paths):
        dst = ", ".join(x for x in (p.get("dst_city"), p.get("dst_country")) if x)
        route = (f"AS{p['src_asn']} {e(p.get('src_asn_name') or '')} "
                 f"&rarr; {e(p.get('dst_site') or '')}"
                 + (f" &middot; {e(dst)}" if dst else ""))
        # Flag traces that did not reach the destination network (ASN). None =
        # unknown -> no claim; only an explicit False is flagged.
        reached = p.get("reached_dst")
        dst_asn = p.get("dst_asn")
        _dst_tail = f" (AS{dst_asn})" if dst_asn else ""
        unreached = (
            f'<span class="ipath-unreached">&#9888; did not reach destination '
            f'network{e(_dst_tail)}</span>'
        ) if reached is False else ""
        loss = p.get("ndt_loss_rate")
        chips = " ".join(
            f'<span class="ip-chip">{c}</span>' for c in [
                f"{_num(p.get('distance_km'))} km",
                f"RTT {_num(p.get('ndt_rtt_ms'), ' ms', 1)}",
                f"{_num(p.get('ndt_throughput_mbps'), ' Mbps', 1)}",
                f"loss {('—' if loss is None else format(loss, '.1%'))}",
                e(str(p.get("date") or "")),
            ])
        # One colour per ASN, assigned in order of appearance in this path.
        asn_color, order = {}, []
        for h in p.get("hops", []):
            a = h.get("asn")
            if a is not None and a not in asn_color:
                asn_color[a] = _ASN_PALETTE[len(order) % len(_ASN_PALETTE)]
                order.append(a)

        def as_link(a):
            c = asn_color.get(a, "#5b6b7b")
            return (f'<span class="ip-asn" style="background:{c}">AS{a}</span>')

        as_path = " &rarr; ".join(as_link(a) for a in p.get("as_path", []))
        cc_path = " &rarr; ".join(e(c) for c in p.get("country_path", []))
        ixps = ", ".join(e(_ixp_name(x)) for x in p.get("ixps", [])) or "none"

        rows = []
        hop_list = p.get("hops", [])
        for hi, h in enumerate(hop_list):
            ch = h.get("change") or ""
            if ch == "ixp":
                name = e(_ixp_name(h.get("ixp") or ""))
                label = f"IXP &middot; {name}" if name else "IXP"
                note = f'<span class="ip-flag ip-flag-ixp">{label}</span>'
            elif ch:
                note = (f'<span class="ip-flag ip-flag-{ch}">'
                        f'{change_label.get(ch, "")}</span>')
            else:
                note = ""
            if reached is False and hi == len(hop_list) - 1:
                term = (f'<span class="ip-flag ip-flag-unreached">&#9888; trace '
                        f'ended before destination{e(_dst_tail)}</span>')
                note = f"{note} {term}" if note else term
            a = h.get("asn")
            col = asn_color.get(a, "#5b6b7b")
            asn_cell = as_link(a) if a is not None else ""
            ttl_style = f' style="border-left:3px solid {col}"' if a is not None else ""
            rtt = "" if h.get("rtt") is None else f"{h['rtt']:.1f}"
            rows.append(
                "<tr>"
                f"<td class=\"ip-ttl\"{ttl_style}>{e(str(h.get('ttl', '')))}</td>"
                f"<td class=\"ip-ip\">{e(str(h.get('ip') or '*'))}</td>"
                f"<td>{asn_cell}</td>"
                f"<td>{e(h.get('org') or '')}</td>"
                f"<td>{e(h.get('country') or '')}</td>"
                f"<td>{e(h.get('city') or '')}</td>"
                f"<td class=\"ip-rtt\">{rtt}</td>"
                f"<td class=\"ip-note\">{note}</td>"
                "</tr>"
            )
        open_attr = " open" if i == 0 else ""
        cards.append(
            f'<details class="ipath"{open_attr}>'
            f'<summary class="ipath-sum"><span class="ipath-reason">'
            f'{e(p.get("reason") or "")}</span>'
            f'<span class="ipath-route">{route}</span>{unreached}</summary>'
            f'<div class="ipath-body"><div class="ip-chips">{chips}</div>'
            f'<div class="ipath-summary">'
            f'<div><span class="ip-k">AS path</span>{as_path or "—"}</div>'
            f'<div><span class="ip-k">Countries</span>{cc_path or "—"}</div>'
            f'<div><span class="ip-k">IXPs</span>{ixps}</div></div>'
            f'<table class="ipath-hops"><thead><tr>'
            f'<th>#</th><th>IP</th><th>ASN</th><th>Org</th><th>Country</th>'
            f'<th>City</th><th>RTT</th><th></th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div></details>'
        )
    return f'<div class="ipaths">{"".join(cards)}</div>'


# "May 2026", "November 2025", … — a per-period ### subsection heading.
_MONTH_YEAR_RE = re.compile(
    r"^(?:" + "|".join(calendar.month_name[i] for i in range(1, 13)) + r")\s+\d{4}$"
)


def report_sections(root: Path, slug: str, cc: str) -> list[dict]:
    """Parse the report into ##-level sections, period-aware.

    Each section is ``{title, general_md, per_period_md}`` where
    ``per_period_md`` maps a "Month YYYY" label to that period's ``###``
    subsection body. Non-period ``###`` subsections stay in ``general_md``.
    """
    path = _report_path(root, slug, cc)
    if not path.is_file():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()

    sections: list[dict] = []
    title: str | None = None
    general: list[str] = []
    per: dict[str, list[str]] = {}
    cur_period: str | None = None

    def flush():
        if title is not None:
            sections.append({
                "title": title,
                "general_md": "\n".join(general).strip(),
                "per_period_md": {k: "\n".join(v).strip() for k, v in per.items()},
            })

    for line in lines:
        if line.startswith("## ") and not line.startswith("### "):
            flush()
            title, general, per, cur_period = line[3:].strip(), [], {}, None
        elif title is None:
            continue
        elif line.startswith("### "):
            sub = line[4:].strip()
            if _MONTH_YEAR_RE.match(sub):
                cur_period = sub
                per.setdefault(cur_period, [])
            else:  # non-period subheading — keep it in the general body
                cur_period = None
                general.append(line)
        else:
            (per[cur_period] if cur_period else general).append(line)
    flush()
    return sections


def _filter_table_columns(md: str, keep_label: str | None, drop_labels: set[str]) -> str:
    """Drop markdown table columns whose header names a non-selected period.

    A column is removed when its header contains a label in ``drop_labels``
    and not ``keep_label`` — e.g. selecting June drops "May 2026 Tests".
    """
    if not drop_labels:
        return md
    out: list[str] = []
    block: list[str] = []

    def flush_block():
        if not block:
            return
        header = block[0].split("|")[1:-1]
        keep = [
            i for i, h in enumerate(header)
            if not (any(d in h for d in drop_labels)
                    and (keep_label is None or keep_label not in h))
        ]
        for row in block:
            cells = row.split("|")[1:-1]
            if len(cells) == len(header):
                out.append("|" + "|".join(cells[i] for i in keep) + "|")
            else:
                out.append(row)
        block.clear()

    for line in md.split("\n"):
        if line.lstrip().startswith("|"):
            block.append(line)
        else:
            flush_block()
            out.append(line)
    flush_block()
    return "\n".join(out)


def _section_narrative(sec: dict, period_label: str | None, all_labels: set[str]) -> str:
    """Render one section's HTML for the selected period.

    For a specific month, show only that month's subsection (plus any general
    body) and strip other months' table columns. For a cross-period/None
    selection, show the whole section unfiltered.
    """
    general = sec["general_md"]
    per = sec["per_period_md"]
    if period_label is None:  # cross-period / special: full narrative
        parts = [general] + [per[k] for k in per]
        return _render_md("\n\n".join(p for p in parts if p).strip())
    body = per.get(period_label, "")
    md = "\n\n".join(p for p in (general, body) if p).strip()
    md = _filter_table_columns(md, period_label, all_labels - {period_label})
    return _render_md(md)


def build_country_view(root: Path, cc: str, period: str | None = None) -> dict | None:
    country = next((c for c in list_countries(root) if c["cc"] == cc), None)
    if country is None:
        return None
    country = {**country, "flag": flag_emoji(country["cc"])}
    if not security_enabled():
        # keep the word out of the page entirely in a public export
        country.pop("has_security", None)
    periods = list_periods(root, cc)
    valid = {m["key"] for m in periods["months"]}
    valid |= {r["key"] for m in periods["months"] for r in m["ranges"]}
    valid |= {s["key"] for s in periods["specials"]}
    if period not in valid:
        period = periods["months"][-1]["key"] if periods["months"] else (
            periods["specials"][0]["key"] if periods["specials"] else None
        )

    analyses = period_analyses(root, cc, period) if period else {}

    # Label of the selected month ("May 2026"), used to isolate its narrative.
    # Ranges fall back to their parent month; specials have no month label.
    period_label = None
    for m in periods["months"]:
        if m["key"] == period or any(r["key"] == period for r in m["ranges"]):
            period_label = m["label"]
            break
    all_labels = {m["label"] for m in periods["months"]}

    def plot_urls(analysis: str) -> list[dict]:
        pbase = plot_base()
        # plot filenames can contain spaces / unicode (e.g. "..._April 2026.json")
        # -> URL-encode so the src is valid; the live /plot route decodes it back
        # and GCS matches the literal object name.
        return [
            {
                "url": f"{pbase}/plot/{cc}/{period}/{analysis}/{quote(f)}",
                "caption": caption_for(analysis, f, period_label),
            }
            for f in analyses.get(analysis, [])
        ]

    sections: list[dict] = []
    used: set[str] = set()
    for sec in report_sections(root, country["slug"], cc):
        # cross-period sections (month comparisons) only belong in a
        # cross-period/special view, not when a single month is selected.
        if period_label is not None and sec["title"] in CROSS_PERIOD_SECTIONS:
            continue
        analysis = SECTION_TO_ANALYSIS.get(sec["title"])
        # Gated sections are baked into the report markdown at pipeline time,
        # so the generation-time flag cannot retract them. Drop them here as
        # well, or a report generated with the gate open would keep publishing
        # its section from disk no matter how the site is exported.
        if analysis and not _analysis_visible(analysis):
            continue
        if analysis:
            used.add(analysis)
        sections.append({
            "title": sec["title"],
            "analysis": analysis,
            "blurb": _blurb(sec["title"], analysis),
            "narrative_html": _section_narrative(sec, period_label, all_labels),
            "plots": plot_urls(analysis) if analysis else [],
            "data_source": _data_source(analysis, sec["title"]),
        })
    # Interesting example paths for the selected month (not for cross-period
    # views, where there is no single parquet). Inserted right after the
    # Dataset Overview so the examples sit near the top.
    if period_label is not None:
        base_period = re.sub(r"_\d+-\d+$", "", period) if period else period
        by_period = interesting_paths(root, country["slug"], cc)
        records = by_period.get(base_period) or (by_period.get(period) if period else None)
        if records:
            section = {
                "title": INTERESTING_PATHS_TITLE,
                "analysis": None,
                "blurb": INTERESTING_PATHS_INFO,
                "narrative_html": _render_interesting_paths(records),
                "plots": [],
                "data_source": _data_source(None, INTERESTING_PATHS_TITLE),
            }
            after = next((i for i, s in enumerate(sections)
                          if s["title"] == "Dataset Overview"), -1)
            sections.insert(after + 1, section)

    # plot-only analyses with no matching report section, appended in order
    for analysis in analyses:
        if analysis in used:
            continue
        title = _humanize(analysis)
        sections.append({
            "title": title,
            "analysis": analysis,
            "blurb": _blurb(title, analysis),
            "narrative_html": "",
            "plots": plot_urls(analysis),
            "data_source": _data_source(analysis, title),
        })

    return {
        "country": country,
        "periods": periods,
        "default_period": period,
        "sections": sections,
        "download": download_info(root, cc, period),
        "advisory": advisory_info(root, country["slug"], cc, period),
    }


def security_view(root: Path, iso3: str | None) -> dict | None:
    """Rendered per-country security report, or None if absent/excluded."""
    if not iso3 or _exclude_security():
        return None
    sec_dir = root / RESULTS_DIR / "security" / iso3
    md_path = sec_dir / f"{iso3.lower()}_security_results.md"
    if not md_path.is_file():
        return None
    html = _render_md(md_path.read_text(encoding="utf-8"))
    return {"html": html}
