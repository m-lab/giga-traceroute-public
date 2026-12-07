"""
Auto-generate a markdown analysis report from structured results.

Usage:
    from giga_traceroute.report import generate_report
    md = generate_report(cfg, all_results)
    with open("output/results/report.md", "w") as f:
        f.write(md)
"""

import os
import re
from datetime import date
from urllib.parse import quote
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.asrank import fill_missing_asn_names
from giga_traceroute.result_keys import period_keys


def _flag_default_true(name: str) -> bool:
    """Env-var boolean where *unset means True* — the fail-closed convention.

    Mirrors ``webapp.catalog._flag_default_true``. Used for gates whose safe
    state is "hidden", so forgetting to set the variable hides the section
    rather than publishing it.
    """
    raw = os.environ.get(name)
    if raw is None or not raw.strip():
        return True
    return raw.strip().lower() in ("1", "true", "yes", "on")


def generate_report(cfg: CaseStudyConfig, all_results: dict) -> str:
    """Generate a full markdown report from pipeline results.

    Args:
        cfg: Case study configuration.
        all_results: Dict returned by run_analysis(). Keyed by period label,
                     plus a top-level "transit_concentration" key.

    Returns:
        Markdown string.
    """
    sections = []
    sections.append(_header(cfg, all_results))
    sections.append(_how_to_read(cfg, all_results))
    sections.append(_overview(cfg, all_results))
    sections.append(_topology_graphs(cfg, all_results))
    sections.append(_avg_path_length(cfg, all_results))
    sections.append(_ixp_crossing(cfg, all_results))
    sections.append(_transit_countries(cfg, all_results))
    sections.append(_country_traversal(cfg, all_results))
    sections.append(_transit_concentration(cfg, all_results))
    sections.append(_loss_analysis(cfg, all_results))
    sections.append(_school_performance(cfg, all_results))
    sections.append(_school_study(cfg, all_results))
    sections.append(_wifi_performance(cfg, all_results))
    sections.append(_temporal_patterns(cfg, all_results))
    sections.append(_path_quality(cfg, all_results))
    sections.append(_rtt_decomposition(cfg, all_results))
    sections.append(_comparative_analysis(cfg, all_results))

    return "\n---\n\n".join(s for s in sections if s)


# ── Section formatters ────────────────────────────────────────────


def _header(cfg, results):
    periods = period_keys(results)
    lines = [
        f"# {cfg.country_name} School Traceroute Analysis Results\n",
        f"**Country:** {cfg.country_name} ({cfg.country_code})  ",
        f"**Analysis date:** {date.today().isoformat()}  ",
        f"**Periods:** {', '.join(periods)}",
    ]
    return "\n".join(lines)


def _how_to_read(cfg, results):
    """Cross-cutting definitions that apply to every section below.

    This section exists because the same handful of questions came back from
    every reader of these reports: which direction was measured, what a source
    ASN is, and why loss and reachability disagree. Answering them once here
    keeps each analysis section from having to re-litigate the basics.
    """
    lines = ["## How to Read This Report\n"]

    lines.append(
        "- **Direction.** Every path is a traceroute from an M-Lab server "
        "towards the school. Routing is often asymmetric, so these findings "
        "need not hold for traffic leaving the school.\n"
        "- **Source ASN.** The AS announcing the school's IP — in practice "
        "the ISP holding the connectivity contract.\n"
        "- **Loss is not reachability.** Loss is end-to-end from the NDT "
        "transfer; reachability is whether traceroute probes arrived. A "
        "transfer can show zero loss while its traceroute stops short.\n"
        "- **Thresholds are relative.** \"Underserved\", \"high\" and \"low\" "
        "are cut from this country's own distribution, so they do not compare "
        "across countries."
    )
    lines.append("")

    return "\n".join(lines)


_FLAG_ROWS = (
    ("…over IPv6", "n_ipv6"),
    ("…from schools geolocated abroad", "n_geo_elsewhere"),
    ("…from IPs listed by several countries", "n_multi_listed"),
    ("…not run by the Giga Meter app", "n_non_giga_client"),
)


def _flag_rows(rows):
    """Overview rows for IPv6 and location flags, only those with a value."""
    out = []
    for label, key in _FLAG_ROWS:
        if any(r.get(key) for r in rows):
            out.append([label] + [f"{r[key]:,}" if key in r else "--" for r in rows])
    return out


def _geo_elsewhere_note(cfg, period, r):
    """One sentence on school tests GIGA files here but geolocation puts abroad."""
    out = []
    n, total = r.get("n_geo_elsewhere") or 0, r.get("n_schools") or 0
    if n and total:
        top = ", ".join(f"{cc} {k:,}" for cc, k in r.get("geo_elsewhere_top", []))
        out.append(
            f"\n{n:,} school tests ({n / total:.1%}) in {period} are from schools "
            f"GIGA lists in {cfg.country_name} that geolocation places elsewhere "
            f"({top}). They are counted here.")
    if r.get("n_ambiguous"):
        out.append(
            f"\n{r['n_ambiguous']:,} tests geolocated here were dropped because "
            f"their IP is listed by more than one country in the same month.")
    if r.get("n_unassigned"):
        out.append(
            f"\n{r['n_unassigned']:,} tests geolocated here were dropped because "
            f"GIGA lists their IP in a country with no case study yet.")
    return out


def _overview(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""

    lines = ["## Dataset Overview\n"]

    lines.append(
        "Coverage of the measurement dataset: school IPs that contributed "
        "tests, M-Lab destination servers selected by NDT clients, and source "
        "ASNs. These figures set the context for downstream analyses. "
        "Interpret a period with very few tests or schools cautiously."
    )
    lines.append("")

    # Build comparison table
    headers = ["Metric"] + periods
    rows = []
    for p in periods:
        r = results[p]
        rows.append(r)

    def _with_path_cell(r):
        n = r.get("n_with_path")
        total = r.get("n_schools", 0)
        if n is None:
            return "--"
        return f"{n:,}" + (f" ({100*n/total:.1f}%)" if total else "")

    lines.append(_table(headers, [
        ["School measurements"] + [f"{r.get('n_schools', 0):,}" for r in rows],
        ["…with a usable traceroute"] + [_with_path_cell(r) for r in rows],
        ["Total rows"] + [f"{r.get('n_total', 0):,}" for r in rows],
        ["Unique school IPs"] + [f"{r.get('n_school_ips', 0):,}" for r in rows],
        *_flag_rows(rows),
        ["Date range"] + [
            f"{r.get('date_range', ('?','?'))[0]} to {r.get('date_range', ('?','?'))[1]}"
            for r in rows
        ],
    ]))

    lines.append(
        "\n*Total rows* is everything fetched; *school measurements* is what "
        "survives the school-IP filter; *with a usable traceroute* is those "
        "carrying at least one hop. Measurements without a hop still count "
        "toward RTT, throughput and loss, but are excluded from every "
        "path-based analysis."
    )

    lines.extend(_geo_elsewhere_note(cfg, periods[-1], results[periods[-1]]))

    for p in periods:
        r = results[p]
        if r.get("school_ip_missing"):
            lines.append(
                f"\n> **{p} has no school-IP list of its own.** GIGA's school-IP "
                f"table has nothing for {', '.join(r['school_ip_missing'])}, so "
                f"this period is filtered with the IPs listed through "
                f"{r.get('school_ip_through')}. Schools that changed address since "
                f"then are not counted."
            )

    sampled = [(p, results[p]) for p in periods if results[p].get("sampled_from")]
    for p, r in sampled:
        left_out = r["sampled_from"] - r["sampled_to"]
        cap = r.get("sampled_cap")
        cap_txt = f" at {cap:,} school measurements" if cap else ""
        lines.append(
            f"\n> **{p} is capped{cap_txt}.** The month had "
            f"{r['sampled_from']:,} school measurements; {r['sampled_to']:,} were "
            f"analysed and **{left_out:,} ({left_out / r['sampled_from']:.0%}) were "
            f"left out**, sampled evenly across school IPs. Rates, medians and "
            f"shares are representative; absolute counts cover the sample only."
        )

    # Destination servers
    lines.append("\n### Destination Servers\n")
    all_sites = set()
    for r in rows:
        all_sites.update(r.get("dst_sites", {}).keys())

    site_headers = ["Server"] + [f"{p} Tests" for p in periods] + [f"{p} %" for p in periods]
    site_rows = []
    for site in sorted(all_sites):
        city = cfg.site_to_city.get(site, "")
        label = f"{site} ({city})" if city else site
        counts = [r.get("dst_sites", {}).get(site, 0) for r in rows]
        totals = [r.get("n_schools", 1) for r in rows]
        pcts = [f"{100*c/t:.1f}%" if t > 0 else "--" for c, t in zip(counts, totals)]
        site_rows.append([label] + [f"{c:,}" if c > 0 else "--" for c in counts] + pcts)
    lines.append(_table(site_headers, site_rows))

    # Source ASNs
    lines.append("\n### Source ASNs\n")
    lines.append(
        "The networks announcing the school IP addresses that contributed "
        "tests — normally the schools' contracted ISPs. \"Tests\" counts "
        "measurements; \"IPs\" counts distinct school addresses seen in that "
        "network, which is the better indicator of how many schools a provider "
        "actually serves.\n"
    )
    all_asns = set()
    for r in rows:
        all_asns.update(r.get("src_asns", {}).keys())

    # Collect ASN names (take the first real one across periods; "?"/"Unknown"
    # count as missing), then fill the gaps from CAIDA AS Rank (org name).
    asn_name_map = {}
    for r in rows:
        for asn, name in r.get("src_asn_names", {}).items():
            clean = name if name and name not in ("?", "Unknown") else None
            if clean and not asn_name_map.get(asn):
                asn_name_map[asn] = clean
    fill_missing_asn_names(asn_name_map, all_asns)

    per_period_cols = []
    for p in periods:
        per_period_cols.append(f"{p} Tests")
        per_period_cols.append(f"{p} IPs")
    asn_headers = ["ASN", "Organization"] + per_period_cols
    asn_rows = []
    for asn in sorted(all_asns, key=lambda a: max(r.get("src_asns", {}).get(a, 0) for r in rows), reverse=True):
        name = _clean_name(asn_name_map.get(asn))
        if len(str(name)) > 40:
            name = str(name)[:39] + "."
        row_cells = [_asn_link(asn), name]
        for r in rows:
            tests = r.get("src_asns", {}).get(asn, 0)
            ips = r.get("src_asn_ips", {}).get(asn, 0)
            row_cells.append(f"{tests:,}" if tests > 0 else "--")
            row_cells.append(f"{ips:,}" if ips > 0 else "--")
        asn_rows.append(row_cells)
    lines.append(_table(asn_headers, asn_rows[:15]))

    return "\n".join(lines)


def _topology_graphs(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""

    lines = ["## Network Topology Graphs\n"]

    lines.append(
        "Four views of one measured topology. **AS-city force-directed** is "
        "the one to start from: clusters show where routing concentrates. "
        "AS-level collapses each operator to a single node; AS-city splits it "
        "by the city its routers were seen in, which is what makes localized "
        "routing visible. Arrows point server → school throughout."
    )
    lines.append("")

    found = False

    for p in periods:
        r = results[p].get("topology_graphs")
        if not r:
            continue
        found = True

        lines.append(f"### {p}\n")

        # Period-specific narration
        as_nodes = r.get("as_nodes", 0)
        as_edges = r.get("as_edges", 0)
        as_city_nodes = r.get("as_city_nodes", 0)
        ixp_nodes = r.get("ixp_nodes", 0)
        valid_as = r.get("valid_as_measurements", 0)

        if valid_as > 0:
            lines.append(
                f"The AS-level graph for this period contains {as_nodes:,} autonomous systems "
                f"connected by {as_edges:,} observed edges, built from {valid_as:,} valid "
                f"traceroute measurements. Each node is a network operator; each edge is a "
                f"peering or transit link observed at least once in school traffic. "
            )
            if ixp_nodes > 0:
                lines.append(
                    f"The finer-grained AS-city graph resolves routing through "
                    f"{as_city_nodes:,} location-specific nodes, of which "
                    f"**{ixp_nodes:,}** are Internet Exchange Points: physical "
                    f"facilities where ISPs and content networks peer directly. "
                    f"A high IXP-node count suggests traffic is exchanged at "
                    f"multiple peering locations rather than being funnelled through "
                    f"a single upstream provider."
                )
            else:
                lines.append(
                    f"No IXP nodes were detected in the AS-city graph for this period, "
                    f"which may indicate that school traffic does not pass through "
                    f"recognisable exchange points or that geolocation data is limited."
                )
        lines.append("")

        lines.append(_table(
            ["Graph", "Nodes", "Edges", "Valid measurements"],
            [
                [
                    "AS-level",
                    f"{as_nodes:,}",
                    f"{as_edges:,}",
                    f"{valid_as:,}",
                ],
                [
                    "AS-city",
                    f"{as_city_nodes:,}",
                    f"{r.get('as_city_edges', 0):,}",
                    f"{r.get('valid_as_city_measurements', 0):,}",
                ],
            ],
        ))
        lines.append(f"- IXP nodes in AS-city graph: **{ixp_nodes:,}**")
        # (Interactive graph HTML/GEXF files are surfaced via the "Show plots"
        # toggle in the viewer — no inline download links here.)
        lines.append("")

    return "\n".join(lines) if found else ""


def _avg_path_length(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""

    lines = ["## Average Path Length: Local vs International\n"]

    lines.append(
        "Path length counts the intermediate hops, at both the IP and "
        "autonomous-system level, that school traffic traverses before reaching its "
        "destination. Longer paths generally correlate with higher latency and "
        "more opportunities for packet loss. The table below shows mean / median "
        "across local (domestic M-Lab server) and international destinations."
    )
    lines.append("")

    for p in periods:
        r = results[p].get("avg_path_length")
        if not r:
            continue

        lines.append(f"### {p}\n")

        by_dst = r.get("by_dst_type", {})
        overall = r.get("overall", {})

        # Collect all dst types
        all_dst_types = set()
        for metric_data in by_dst.values():
            all_dst_types.update(metric_data.keys())
        dst_types = sorted(all_dst_types)

        # Period-specific narration — pull key numbers safely
        ov_hops = overall.get("n_hops", {})
        ov_as = overall.get("n_as", {})
        ov_dist = overall.get("geo_distance_km", {})
        ov_countries = overall.get("n_countries", {})

        intl_hops = by_dst.get("n_hops", {}).get("international", {})
        local_hops = by_dst.get("n_hops", {}).get("local", {})

        narration_parts = []
        if ov_hops.get("mean") is not None and ov_as.get("mean") is not None:
            narration_parts.append(
                f"Across all destinations this period, traceroutes traverse a mean of "
                f"**{ov_hops['mean']:.1f} IP hops** and cross **{ov_as['mean']:.1f} "
                f"autonomous systems** on average."
            )
        if intl_hops.get("mean") is not None and local_hops.get("mean") is not None:
            diff = intl_hops["mean"] - local_hops["mean"]
            direction = "more" if diff > 0 else "fewer"
            narration_parts.append(
                f"International paths are {abs(diff):.1f} IP hops {direction} than local paths "
                f"on average, reflecting the additional routing overhead of reaching "
                f"overseas servers."
            )
        elif intl_hops.get("mean") is not None:
            narration_parts.append(
                f"International paths average {intl_hops['mean']:.1f} IP hops."
            )
        if ov_dist.get("mean") is not None:
            narration_parts.append(
                f"The mean geographic path distance is {ov_dist['mean']:,.0f} km "
                f"(median {ov_dist['median']:,.0f} km), which reflects the physical "
                f"routing footprint of school traffic."
            )
        if narration_parts:
            lines.append(" ".join(narration_parts))
            lines.append("")

        headers = ["Metric"] + dst_types + ["Overall"]
        table_rows = []
        for metric, label in [
            ("n_hops", "IP Hops"),
            ("n_as", "AS Path Length"),
            ("geo_distance_km", "Geographic Distance (km)"),
            ("n_countries", "Countries Traversed"),
        ]:
            metric_by_dst = by_dst.get(metric, {})
            ov = overall.get(metric, {})
            row = [f"**{label}**"]
            for dt in dst_types:
                s = metric_by_dst.get(dt, {})
                if s and s.get("mean") is not None:
                    row.append(f"{s['mean']:.1f} / {s['median']:.1f}")
                else:
                    row.append("--")
            if ov and ov.get("mean") is not None:
                row.append(f"{ov['mean']:.1f} / {ov['median']:.1f}")
            else:
                row.append("--")
            table_rows.append(row)

        lines.append(_table(headers, table_rows))
        lines.append("*(mean / median)*\n")

    return "\n".join(lines)


def _ixp_crossing(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""

    lines = ["## IXP Crossing Analysis\n"]

    lines.append(
        "IXPs are shared facilities where networks interconnect directly "
        "instead of buying transit. $f_{\\text{IXP}}$ is the share of tests "
        "with at least one hop in a known IXP prefix. It indicates local "
        "interconnection, not quality — crossing an IXP is not automatically "
        "faster, and more crossings are not better."
    )
    lines.append("")

    for p in periods:
        r = results[p].get("ixp_crossing")
        if not r:
            continue

        lines.append(f"### {p}\n")
        rate = r.get("overall_rate", 0)
        n_cross = r.get("n_crossing", 0)
        n_total = r.get("n_total", 0)

        # Period-specific narration
        if n_total > 0:
            tex_frac = (
                f"$f_{{\\text{{IXP}}}} = {n_cross:,} / {n_total:,} "
                f"= {rate:.1\\%}$"
                if False  # build it cleanly below
                else f"$f_{{\\text{{IXP}}}} = {n_cross:,} / {n_total:,} = "
                     f"{rate*100:.1f}\\%$"
            )
            if rate >= 0.7:
                interp = (
                    f"A crossing rate this high ({tex_frac}) means the vast "
                    f"majority of school traffic passes through at least one "
                    f"Internet Exchange. That is consistent with an active "
                    f"peering fabric being used, though where those exchanges "
                    f"physically are matters as much as how often they are "
                    f"touched — check the IXP table below and the detour ratio "
                    f"before reading this as evidence of *local* interconnection."
                )
            elif rate >= 0.3:
                interp = (
                    f"With a crossing rate of {tex_frac}, a substantial share of "
                    f"school traffic touches an IXP, but a significant fraction "
                    f"is exchanged some other way — settlement-free private "
                    f"peering and paid transit both leave no IXP hop."
                )
            else:
                interp = (
                    f"The low crossing rate ({tex_frac}) means most school "
                    f"traffic does not pass through a recognised IXP. This is "
                    f"not by itself a performance finding: it is equally "
                    f"consistent with traffic being exchanged over private "
                    f"interconnects, with limited local peering, or with gaps "
                    f"in IXP prefix coverage in the dataset."
                )
            lines.append(interp)
            lines.append("")

        lines.append(f"**Overall:** {rate:.1%} of tests cross at least one IXP ({n_cross:,} / {n_total:,})\n")

        # By server
        by_server = r.get("by_server", {})
        if by_server:
            headers = ["Server", "IXP Rate", "Avg IXPs", "n"]
            srv_rows = []
            for site, info in sorted(by_server.items()):
                city = cfg.site_to_city.get(site, "")
                label = f"{site} ({city})" if city else site
                srv_rows.append([
                    label,
                    f"{info['rate']:.1%}",
                    f"{info['avg_ixps']:.2f}",
                    f"{info['n']:,}",
                ])
            lines.append(_table(headers, srv_rows))

        # By ASN
        by_asn = r.get("by_asn", {})
        if by_asn:
            lines.append("")
            headers = ["ASN", "Organization", "IXP Rate", "n",
                       "IXPs Crossed (% of tests)"]
            asn_rows = []
            for asn in sorted(by_asn, key=lambda a: by_asn[a]["rate"], reverse=True):
                info = by_asn[asn]
                name = _clean_name(info.get("name"))
                if len(name) > 35:
                    name = name[:34] + "."
                ixps = info.get("ixps", [])
                if ixps:
                    shown = ", ".join(
                        f"{_ixp_link(ix['ixp'])} ({ix['fraction']:.1%})" for ix in ixps[:6]
                    )
                    if len(ixps) > 6:
                        shown += f", +{len(ixps) - 6} more"
                else:
                    shown = "--"
                asn_rows.append([
                    _asn_link(asn),
                    name,
                    f"**{info['rate']:.1%}**" if info['rate'] > 0.5 else f"{info['rate']:.1%}",
                    f"{info['n']:,}",
                    shown,
                ])
            lines.append(_table(headers, asn_rows))

        # IXPs observed
        ixp_list = r.get("ixp_list", [])
        if ixp_list:
            lines.append("")
            headers = ["IXP", "Hops", "Countries", "Servers"]
            ixp_rows = []
            for ix in ixp_list:
                ixp_rows.append([
                    _ixp_link(ix["ixp"]),
                    f"{ix['hops']:,}",
                    ", ".join(ix.get("countries", [])),
                    ", ".join(ix.get("servers", [])),
                ])
            lines.append(_table(headers, ixp_rows))

        lines.append("")

    return "\n".join(lines)


def _transit_countries(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""

    lines = ["## Transit Country Dependency\n"]

    lines.append(
        "A transit country carries the traffic but is neither origin nor "
        "destination. Two views, both reported because they answer different "
        "questions: **IP geolocation** is where the hop physically sits, "
        "**AS registration** is where its operator is incorporated. A large "
        "gap between them is itself informative. More transit countries means "
        "more exposure to foreign outages and to more legal jurisdictions."
    )
    lines.append("")

    for p in periods:
        r = results[p].get("transit_countries")
        if not r:
            continue

        lines.append(f"### {p}\n")

        # Geo transit
        geo_dep = r.get("geo_transit_dependency")
        if geo_dep is not None and len(geo_dep) > 0:
            # Build interpretive note for dominant country if present
            dominant_rows = geo_dep[geo_dep.get("is_dominant", False) == True] if "is_dominant" in geo_dep.columns else geo_dep.head(0)
            top_row = geo_dep.iloc[0] if len(geo_dep) > 0 else None
            if top_row is not None:
                top_cc = top_row.get("transit_country", "")
                top_frac = top_row.get("fraction", 0)
                is_dom = top_row.get("is_dominant", False)
                if is_dom:
                    lines.append(
                        f"By IP geolocation, **{top_cc}** is the dominant transit country, "
                        f"appearing in {top_frac:.1%} of international tests. "
                        f"A single dominant transit country means that a large share of "
                        f"the country's outbound school traffic is physically routed "
                        f"through foreign infrastructure before reaching its destination."
                    )
                elif top_frac > 0:
                    lines.append(
                        f"By IP geolocation, **{top_cc}** is the most common transit "
                        f"country ({top_frac:.1%} of international tests), but no single "
                        f"country dominates. Traffic is distributed across multiple "
                        f"transit nations."
                    )
                lines.append("")

            lines.append("**By IP Geolocation:**\n")
            headers = ["Transit Country", "% of Intl Tests", "n"]
            geo_rows = []
            for _, row in geo_dep.iterrows():
                flag = " **DOMINANT**" if row.get("is_dominant") else ""
                geo_rows.append([
                    row["transit_country"],
                    f"{row['fraction']:.1%}{flag}",
                    f"{int(row['n_tests']):,}",
                ])
            lines.append(_table(headers, geo_rows[:10]))

        # AS registration transit
        as_dep = r.get("as_transit_dependency")
        if as_dep is not None and len(as_dep) > 0:
            lines.append("\n**By AS Registration Country:**\n")
            headers = ["Transit Country", "% of Intl Tests", "n"]
            as_rows = []
            for _, row in as_dep.iterrows():
                flag = " **DOMINANT**" if row.get("is_dominant") else ""
                as_rows.append([
                    row["transit_country"],
                    f"{row['fraction']:.1%}{flag}",
                    f"{int(row['n_tests']):,}",
                ])
            lines.append(_table(headers, as_rows[:10]))

        # Local transit
        local_stats = r.get("local_transit_stats", {})
        # Keys must match transit_countries.run()'s results dict; they read
        # "geo_count"/"geo_total" before, which never existed, so this whole
        # block silently never rendered.
        geo_local = local_stats.get("n_local_leaving_geo", 0)
        geo_total = local_stats.get("n_local", 0)
        if geo_total > 0:
            pct = 100 * geo_local / geo_total
            if geo_local > 0:
                lines.append(
                    f"\n**Local paths crossing foreign countries:** {geo_local:,} / {geo_total:,} ({pct:.1f}%). "
                    f"Even nominally domestic paths sometimes egress to a foreign country before "
                    f"returning, a phenomenon known as tromboning, which adds unnecessary "
                    f"latency and exposes local traffic to foreign jurisdictions.\n"
                )
            else:
                lines.append(f"\n**Local paths crossing foreign countries:** {geo_local:,} / {geo_total:,} ({pct:.1f}%)\n")

        lines.append("")

    return "\n".join(lines)


def _country_traversal(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""
    if not any(results[p].get("country_traversal") for p in periods):
        return ""

    home = cfg.country_code.upper()
    lines = ["## Country Traversal Graph\n"]

    lines.append(
        "The transit tables answer *which* countries carry the traffic; this "
        "answers *in what order*. A country on many paths may not be a "
        "dependency in its own right — if it is only reachable through one "
        "neighbour, that neighbour is the real chokepoint."
    )
    lines.append("")
    lines.append(
        "**Entry structure** is the table to read. **Gated** means a country "
        f"is entered from one foreign predecessor on ≥80% of paths, so "
        f"removing that predecessor removes the route; entry straight from "
        f"{home} is marked *first hop* and carries no such meaning. *Always "
        "via* lists countries preceding it on every path without exception."
    )
    lines.append("")

    for p in periods:
        r = results[p].get("country_traversal")
        if not r:
            continue

        n_seq = r.get("n_sequences", 0)
        n_intl = r.get("n_international", 0)
        if not n_seq:
            continue

        lines.append(f"### {p}\n")
        lines.append(
            f"{n_seq:,} of {n_intl:,} international measurements yielded a "
            f"usable ordered country path.\n"
        )

        unavoidable = r.get("unavoidable") or []
        if unavoidable:
            lines.append(
                f"**Unavoidable transit:** no measured path avoids "
                f"{', '.join(f'**{c}**' for c in unavoidable)}.\n"
            )
        else:
            lines.append(
                "**No country is unavoidable:** every foreign country here is "
                "bypassed by at least some measured route.\n"
            )

        top_seq = r.get("top_sequences")
        if top_seq is not None and len(top_seq) > 0:
            lines.append("**Most common ordered paths (school → server):**\n")
            rows = [
                [f"`{row['sequence']}`", f"{row['fraction']:.1%}",
                 f"{int(row['n_tests']):,}"]
                for _, row in top_seq.head(10).iterrows()
            ]
            lines.append(_table(["Country sequence", "% of Intl Paths", "n"], rows))
            lines.append("")

        trans = r.get("transitions")
        if trans is not None and len(trans) > 0:
            lines.append("**Country-to-country transitions:**\n")
            rows = [
                [f"{row['from_country']} → {row['to_country']}",
                 f"{row['fraction']:.1%}", f"{int(row['n_tests']):,}"]
                for _, row in trans.head(12).iterrows()
            ]
            lines.append(_table(["Transition", "% of Intl Paths", "n"], rows))
            lines.append("")

        cond = r.get("conditional")
        if cond is not None and len(cond) > 0:
            lines.append("**Entry structure — how each country is reached:**\n")
            rows = []
            for _, row in cond.head(12).iterrows():
                if row.get("is_gated"):
                    gated = " **gated**"
                elif row.get("is_first_hop"):
                    gated = " *(first hop)*"
                else:
                    gated = ""
                pred = row.get("top_predecessor") or "--"
                via = row.get("always_via") or []
                rows.append([
                    row["country"],
                    f"{int(row['n_paths']):,}",
                    f"{int(row['n_predecessors'])}",
                    f"{pred} ({row['top_predecessor_share']:.0%}){gated}",
                    ", ".join(via) if via else "--",
                ])
            lines.append(_table(
                ["Country", "Paths", "Entered from", "Main predecessor",
                 "Always via"],
                rows,
            ))
            lines.append("")

            gated = cond[cond["is_gated"] == True] if "is_gated" in cond.columns \
                else cond.head(0)
            gated = gated[gated["top_predecessor"].notna()]
            if len(gated) > 0:
                described = ", ".join(
                    f"**{row['country']}** behind **{row['top_predecessor']}** "
                    f"({row['top_predecessor_share']:.0%})"
                    for _, row in gated.head(4).iterrows()
                )
                lines.append(
                    f"Gated relationships found: {described}. For these, the "
                    f"predecessor is the dependency that matters — the "
                    f"downstream country's share in the transit tables above "
                    f"is largely inherited from it rather than independently "
                    f"chosen.\n"
                )

        lines.append("")

    return "\n".join(lines)


def _transit_concentration(cfg, results):
    tc = results.get("transit_concentration")
    if not tc:
        return ""

    periods_data = tc.get("periods", {})
    if not periods_data:
        return ""

    lines = ["## International Transit Concentration\n"]
    lines.append(
        "This measures how centralized a country's international routing is. "
        "Chokepoint coverage is the share of international tests whose path "
        "includes the single most-traversed transit AS. The egress Herfindahl-"
        "Hirschman Index partitions tests by one representative egress operator "
        "each and is defined as"
    )
    lines.append("\n$$\\mathrm{HHI} = \\sum_{i} s_i^2$$\n")
    lines.append(
        "where $s_i$ is operator $i$'s share of tests. $\\mathrm{HHI}$ near $1$ "
        "means a single operator carries essentially all traffic. Three egress "
        "views are reported: the first observed transit AS, the first AS "
        "outside the country (physical border), and the first "
        "foreign-registered AS (ownership)."
    )

    def _reason(name, e):
        if e.get("top1_asn") is None:
            return f"- {name}: no qualifying transit ($\\mathrm{{HHI}}$ undefined; {e.get('n_none', 0):,} tests)"
        note = f" ({e['n_none']:,} tests without one)" if e.get("n_none") else ""
        return (f"- {name}: $\\mathrm{{HHI}}={e['hhi']:.3f}$, top operator "
                f"AS{e['top1_asn']} carries {e['top1_share']:.1%} of tests{note}")

    for period_label, r in periods_data.items():
        lines.append(f"\n### {period_label}\n")
        cov = r.get("chokepoint_coverage", 0.0)
        ca = r.get("chokepoint_asn")
        band = ("severe single-point dependence" if cov >= 0.8
                else "notable dependence" if cov >= 0.5 else "limited dependence")
        lines.append(
            f"Chokepoint coverage: **{cov:.1%}** of international tests traverse "
            f"the single most-used transit AS (AS{ca}), indicating {band}.\n")
        eg = r.get("egress", {})
        empty = {"top1_asn": None, "n_none": 0}
        lines.append(_reason("Egress, first observed transit", eg.get("first", empty)))
        lines.append(_reason("Egress, first out-of-country", eg.get("out_of_country", empty)))
        lines.append(_reason("Egress, first foreign-registered", eg.get("foreign_asn", empty)))
        lines.append("")

        transit_df = r.get("transit_df")
        if transit_df is not None and len(transit_df) > 0:
            headers = ["Rank", "Transit ASN", "Organization", "Reg.", "Tests", "Coverage"]
            t_rows = []
            for i, (_, row) in enumerate(transit_df.head(10).iterrows()):
                t_rows.append([
                    str(i + 1), _asn_link(row["asn"]), _clean_name(row["name"]),
                    row["country"],
                    f"{int(row['n_tests']):,}", f"{row['fraction']:.1%}",
                ])
            lines.append(_table(headers, t_rows))

        per_src = r.get("per_src", {})
        if per_src:
            lines.append("\n**Egress concentration by source ASN (first-transit HHI):**\n")
            headers = ["Source ASN", "Intl n", "Egress HHI", "Top egress"]
            src_rows = []
            asn_names = tc.get("asn_names", {})
            for src_asn in sorted(per_src):
                info = per_src[src_asn]
                name = _clean_name(asn_names.get(src_asn))
                if len(str(name)) > 25:
                    name = str(name)[:24] + "."
                top = info.get("egress_counter", info["counter"]).most_common(1)
                top_label = f"{_asn_link(top[0][0])} ({top[0][1]/info['n']:.0%})" if top else "direct"
                src_label = f"{_asn_link(src_asn)} ({name})" if name else _asn_link(src_asn)
                src_rows.append([
                    src_label, f"{info['n']:,}",
                    f"{info.get('egress_hhi', 0):.2f}", top_label,
                ])
            lines.append(_table(headers, src_rows))
        lines.append("")

    return "\n".join(lines)


def _loss_analysis(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""

    lines = ["## Loss Rate Analysis\n"]

    lines.append(
        "Loss is the NDT test's end-to-end packet loss. Longer and more "
        "dispersed paths usually lose more; loss concentrated on *short* paths "
        "points at the last mile rather than the backbone. Geographic distance "
        "is the traceroute's own length, summed between geolocated hops, so it "
        "already includes detours."
    )
    lines.append("")
    lines.append(
        "These tables pool every test in the period, so they describe the "
        "population rather than any one school."
    )
    lines.append("")

    for p in periods:
        r = results[p].get("path_length_vs_loss")
        if not r:
            continue

        lines.append(f"### {p}\n")

        # Loss by AS count
        summary = r.get("loss_by_as_count")
        if summary is not None and len(summary) > 0:
            # Find the AS-count bucket with highest loss
            try:
                worst_idx = summary["mean_loss"].idxmax()
                worst_row = summary.loc[worst_idx]
                best_idx = summary["mean_loss"].idxmin()
                best_row = summary.loc[best_idx]
                lines.append(
                    f"Loss rates are highest for paths traversing "
                    f"**{worst_row['as_count_label']} AS hops** "
                    f"(mean loss {worst_row['mean_loss']:.4f}), and lowest for "
                    f"**{best_row['as_count_label']} AS hops** "
                    f"(mean loss {best_row['mean_loss']:.4f}). "
                    f"A clear monotonic increase with path length would implicate "
                    f"backbone transit; a spike at short paths suggests last-mile "
                    f"or access network issues."
                )
                lines.append("")
            except Exception:
                pass

            lines.append("**Loss Rate by AS Path Length:**\n")
            headers = ["AS Count", "n", "Median Loss", "Mean Loss", "IQR"]
            loss_rows = []
            for _, row in summary.iterrows():
                loss_rows.append([
                    str(row["as_count_label"]),
                    f"{int(row['n']):,}",
                    f"{row['median_loss']:.4f}",
                    f"{row['mean_loss']:.4f}",
                    f"[{row['p25_loss']:.4f}, {row['p75_loss']:.4f}]",
                ])
            lines.append(_table(headers, loss_rows))

        # Loss by distance
        dist_summary = r.get("loss_by_distance")
        if dist_summary is not None and len(dist_summary) > 0:
            try:
                worst_dist = dist_summary.loc[dist_summary["mean_loss"].idxmax()]
                lines.append(
                    f"\nGeographically, loss is highest in the "
                    f"**{_texify_ineq(worst_dist['dist_bucket'])}** distance bucket "
                    f"(mean loss {worst_dist['mean_loss']:.4f}), pointing to "
                    f"where in the routing chain congestion or quality degradation "
                    f"is most pronounced."
                )
                lines.append("")
            except Exception:
                pass

            lines.append("\n**Loss Rate by Geographic Distance:**\n")
            headers = ["Distance", "n", "Median Dist (km)", "Median Loss", "Mean Loss"]
            dist_rows = []
            for _, row in dist_summary.iterrows():
                dist_rows.append([
                    _texify_ineq(row["dist_bucket"]),
                    f"{int(row['n']):,}",
                    f"{row['median_dist']:,.0f}",
                    f"{row['median_loss']:.4f}",
                    f"{row['mean_loss']:.4f}",
                ])
            lines.append(_table(headers, dist_rows))

        lines.append("")

    return "\n".join(lines)


def _school_performance(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""

    lines = ["## Per-School Performance\n"]

    lines.append(
        "RTT, throughput and loss per school IP. Schools in the top quartile "
        "of both RTT and loss are flagged underserved. The cuts are this "
        "country's own 75th percentiles, so roughly a quarter of schools sit "
        "above each one by construction and \"% underserved\" is not "
        "comparable across countries."
    )
    lines.append("")
    lines.append(
        "For an absolute yardstick: ~$80$–$100$ ms is the threshold of "
        "perceivable delay and ~$230$–$250$ ms human reaction time, beyond "
        "which an application feels unresponsive (Mohan et al., "
        "[*Pruning Edge Research with Latency Shears*]"
        "(https://doi.org/10.1145/3422604.3425943), HotNets 2020)."
    )
    lines.append("")

    for p in periods:
        r = results[p].get("school_performance")
        if not r:
            continue

        lines.append(f"### {p}\n")
        n_schools = r.get("n_schools", 0)
        n_under = r.get("n_underserved", 0)
        rtt_thr = r.get("rtt_threshold", 0)
        loss_thr = r.get("loss_threshold", 0)

        # Period-specific narration
        if n_schools > 0:
            under_pct = 100 * n_under / n_schools
            if under_pct >= 30:
                quality_note = (
                    f"A notable {under_pct:.1f}% of schools ({n_under:,} of "
                    f"{n_schools:,}) fall into the underserved category "
                    f"(RTT $\\geq {rtt_thr:.1f}$ ms and loss $\\geq {loss_thr:.4f}$), "
                    f"suggesting widespread path-quality challenges rather than "
                    f"isolated problems."
                )
            elif under_pct >= 10:
                quality_note = (
                    f"{under_pct:.1f}% of schools ({n_under:,} of {n_schools:,}) "
                    f"are underserved (RTT $\\geq {rtt_thr:.1f}$ ms and loss "
                    f"$\\geq {loss_thr:.4f}$), indicating a meaningful minority "
                    f"experiencing poor path quality."
                )
            else:
                quality_note = (
                    f"Only {under_pct:.1f}% of schools ({n_under:,} of {n_schools:,}) "
                    f"are underserved (RTT $\\geq {rtt_thr:.1f}$ ms and loss "
                    f"$\\geq {loss_thr:.4f}$), suggesting generally adequate path "
                    f"quality across the school population."
                )
            lines.append(quality_note)
            lines.append("")

        lines.append(f"- Schools with $\\geq 5$ tests: **{n_schools:,}**")
        lines.append(f"- Underserved (top quartile RTT + loss): **{n_under:,}** "
                      f"({100*n_under/n_schools:.1f}%)" if n_schools > 0 else "")
        lines.append(f"- Thresholds: RTT $\\geq {rtt_thr:.1f}$ ms, loss $\\geq {loss_thr:.4f}$")
        lines.append("")

        asn_summary = r.get("asn_summary")
        if asn_summary is not None and len(asn_summary) > 0:
            lines.append("**Per-ASN School Stats (median of school medians):**\n")
            headers = ["ASN", "Schools", "Median RTT (ms)", "Median Tput (Mbps)", "Median Loss", "Underserved"]
            rows = []
            for _, row in asn_summary.sort_values("n_schools", ascending=False).iterrows():
                rows.append([
                    _asn_link(row['src_asn']),
                    f"{int(row['n_schools']):,}",
                    f"{row['median_rtt']:.1f}",
                    f"{row['median_throughput']:.1f}",
                    f"{row['median_loss']:.4f}",
                    f"{int(row['n_underserved'])}",
                ])
            lines.append(_table(headers, rows))
        lines.append("")

    return "\n".join(lines)


def _school_study(cfg, results):
    """School-level study — gated, because it keys on GIGA school identifiers."""
    if _flag_default_true("GIGA_EXCLUDE_SCHOOLS"):
        return ""

    periods = period_keys(results)
    have = [p for p in periods if results[p].get("school_study")]
    temporal = results.get("school_study_temporal") or {}
    if not have and not temporal:
        return ""

    lines = ["## School-Level Study\n"]
    lines.append(
        "Traceroutes here are attributed to GIGA schools by joining the M-Lab "
        "NDT test UUID, which both the traceroute record and the Giga Meter API "
        "carry, so each measurement is tied to the school that produced it "
        "rather than to its address. Schools are identified by opaque "
        "`giga_id_school` UUIDs; the API exposes no name or coordinates."
    )
    lines.append("")

    for p in have:
        r = results[p]["school_study"]
        lines.append(f"### {p}\n")

        match_rate = r.get("match_rate", 0)
        lines.append(
            f"**Coverage.** {r.get('n_matched', 0):,} of "
            f"{r.get('n_traceroutes', 0):,} traceroutes ({match_rate:.1%}) were "
            f"attributed to a school, covering {r.get('n_schools_seen', 0)} of "
            f"{r.get('n_schools_registered', 0)} schools active on Giga Meter "
            f"this period. Unattributed traceroutes are tests the Giga Meter "
            f"backend has no record of; everything below describes the "
            f"attributed subset only."
        )
        if r.get("n_api_country_mismatch"):
            lines.append(
                f"\n{r['n_api_country_mismatch']:,} tests counted here are "
                f"recorded by GIGA's API under another country. GIGA's school "
                f"registry places them in {cfg.country_name}, so they stay.")
        lines.append("")

        c = r.get("cardinality") or {}
        if c:
            direction = c.get("direction", "inflates")
            if direction == "inflates":
                headline = (
                    f"counting IPs overstates the school count by "
                    f"${c['ip_inflation']:.2f}\\times$")
            elif direction == "understates":
                headline = (
                    f"counting IPs *understates* the school count — there are "
                    f"fewer distinct addresses than schools "
                    f"(${c['ip_inflation']:.2f}\\times$), because sharing "
                    f"outweighs address churn here")
            else:
                headline = (
                    f"the two counts happen to land close together "
                    f"(${c['ip_inflation']:.2f}\\times$), which is coincidence "
                    f"rather than agreement — the mapping is still not 1:1")
            lines.append(
                f"**One IP is not one school.** {c['n_ips']} client IPs carry "
                f"{c['n_schools']} schools: {headline}. "
                f"{c['n_shared_ips']} IPs ({c['frac_shared_ips']:.1%}) serve more "
                f"than one school (up to {c['max_schools_per_ip']}), and "
                f"{c['n_roaming_schools']} schools ({c['frac_roaming_schools']:.1%}) "
                f"appear on more than one IP (up to {c['max_ips_per_school']}). "
                f"Both errors are present at once and they do not cancel: any "
                f"per-school figure elsewhere in this report that counts client "
                f"IPs — including *Per-School Performance* above — is distorted."
            )
            lines.append("")

        ps = r.get("per_school")
        if ps is not None and len(ps) > 0:
            n_under = r.get("n_underserved", 0)
            lines.append(
                f"**Performance.** Of {len(ps)} schools with at least "
                f"{r.get('min_tests', 5)} attributed tests, median RTT across "
                f"schools is {r.get('median_school_rtt', 0):.0f} ms and "
                f"{n_under} ({100*n_under/len(ps):.1f}%) fall in the top "
                f"quartile of both RTT and loss."
            )
            lines.append("")
            lines.append(
                f"**Routing.** Schools cross an IXP on "
                f"{r.get('mean_ixp_rate', 0):.1%} of their tests on average, and "
                f"take a median of {r.get('median_distinct_paths', 0):.0f} "
                f"distinct AS paths over the period."
            )
            lines.append("")

        # Is a school's latency set by its ISP, or by something below it?
        var = r.get("variance_decomposition")
        if var:
            eta = var["eta_squared"]
            within = 1 - eta
            verdict = (
                "Most of the gap between schools therefore sits *within* an "
                "ISP: two schools on the same contract get materially different "
                "service, which points at routing or the local loop rather than "
                "at the operator."
                if within >= 0.5 else
                "Most of the gap between schools is therefore explained by "
                "*which* ISP they are on, making procurement the lever rather "
                "than routing."
            )
            lines.append(
                f"**Where the variation lives.** Which ISP a school is on "
                f"explains {eta:.0%} of the variance in school median RTT "
                f"(log scale; {var['n_asns']} ISPs, {var['n_schools']} schools), "
                f"leaving {within:.0%} unexplained. {verdict} This is a "
                f"descriptive split, not a significance test, and with few ISPs "
                f"the ISP share is biased upward."
            )
            lines.append("")

        corr = r.get("correlations") or {}
        rows = []
        for key, label in (
            ("ixp_vs_rtt", "IXP crossing rate vs median RTT"),
            ("pathlen_vs_rtt", "AS path length vs median RTT"),
            ("transit_vs_rtt", "Transit countries vs median RTT"),
            ("churn_vs_loss", "Path churn vs median loss"),
        ):
            c = corr.get(key)
            if c:
                sig = "yes" if c["p"] < 0.05 else "no"
                rows.append([label, f"${c['rho']:+.2f}$", f"${_texify_p(c['p'])}$",
                             c["n"], sig])
        if rows:
            lines.append(
                "**Does routing track performance?** Spearman rank correlation "
                "across schools, one point per school."
            )
            lines.append("")
            dom = corr.get("ixp_vs_rtt_domestic")
            if dom:
                rows.append([
                    "IXP crossing vs RTT, domestic server only",
                    f"${dom['rho']:+.2f}$", f"${_texify_p(dom['p'])}$",
                    dom["n"], "yes" if dom["p"] < 0.05 else "no",
                ])
            lines.append(_table(
                ["Relationship", "$\\rho$", "$p$", "Schools", "$p<0.05$"], rows))
            lines.append("")

            raw = corr.get("ixp_vs_rtt")
            if raw and raw["rho"] > 0:
                lines.append(
                    "**Reading the IXP sign.** Schools that cross an exchange "
                    "more often are the *slower* ones here. The obvious "
                    "explanation is destination: a test sent abroad both "
                    "crosses more IXPs and takes longer, so the raw row can "
                    "just be measuring how often a school was routed out of "
                    "the country."
                )
                if dom and dom["p"] < 0.05 and dom["rho"] > 0:
                    lines.append("")
                    lines.append(
                        f"That is not what is happening. Restricted to tests "
                        f"reaching the domestic server — where every school is "
                        f"aiming at the same nearby destination — the "
                        f"relationship holds at $\\rho={dom['rho']:+.2f}$ over "
                        f"{dom['n']} schools. So among schools reaching the "
                        f"same domestic target, the ones whose traffic goes via "
                        f"an exchange are slower, which points at *how* their "
                        f"ISP reaches that server rather than at exchanges "
                        f"being harmful. The within-ISP table below is where to "
                        f"look next: the operators differ sharply in both IXP "
                        f"rate and latency."
                    )
                elif dom:
                    lines.append("")
                    lines.append(
                        "Restricted to domestic-server tests, where every school "
                        "aims at the same nearby destination, the relationship "
                        "does not hold — so the raw row is the destination "
                        "artefact and not a routing effect."
                    )
                else:
                    lines.append("")
                    lines.append(
                        "There is no domestic server configured for this "
                        "country, so that confound cannot be removed here and "
                        "the row must not be read as a routing effect."
                    )
                lines.append("")

            lines.append(
                "Correlation across schools is not causal in either direction: "
                "schools differ in distance to the server as well as in routing."
            )
            lines.append("")

        ixps = r.get("ixp_breakdown") or []
        if ixps:
            n_ixp_tests = r.get("n_ixp_tests", 0)
            lines.append(
                f"**Which exchanges.** School traffic crossed "
                f"{r.get('n_distinct_ixps', len(ixps))} distinct IXPs; "
                f"{n_ixp_tests:,} attributed tests cross at least one. Naming "
                f"them matters: a path through the country's own exchange is a "
                f"different fact from one through a hub on another continent."
            )
            lines.append("")
            irows = []
            for e in ixps[:12]:
                via = ", ".join(
                    f"{_clean_name(a['name'])} ({_asn_link(a['asn'])})"
                    for a in e.get("top_asns", [])[:2]) or "?"
                irows.append([
                    _ixp_link(e["ixp"]),
                    f"{e['n_tests']:,}",
                    f"{e['frac_of_all_tests']:.1%}",
                    e["n_schools"],
                    via,
                ])
            lines.append(_table(
                ["IXP", "Tests", "Share of attributed tests", "Schools",
                 "Reached mainly via"], irows))
            lines.append("")

        worst = r.get("worst_schools") or []
        if worst:
            lines.append(
                "**Worst-served schools.** Ranked by median RTT, with the "
                "routing context needed to separate a bad route from a bad "
                "link. A high IXP rate with high RTT is a school whose traffic "
                "reaches an exchange and is still slow; a long path with few "
                "IXPs is a school being carried abroad unnecessarily."
            )
            lines.append("")
            wrows = []
            for w in worst[:10]:
                operator = _clean_name(w.get("asn_name") or "?")
                if w.get("src_asn"):
                    operator = f"{operator} ({_asn_link(w['src_asn'])})"
                ixp = w.get("primary_ixp") or "none"
                wrows.append([
                    f"`{w['giga_id_school'][:8]}`",
                    operator,
                    _clean_name(w["src_city"]),
                    w["n_tests"],
                    f"{w['median_rtt']:.0f}",
                    f"{w['median_throughput']:.1f}",
                    f"{w['median_loss']:.3f}",
                    f"{w['ixp_rate']:.0%}",
                    _ixp_link(ixp) if ixp != "none" else "—",
                    f"{w['median_path_len']:.0f}",
                    "yes" if w["underserved"] else "",
                ])
            lines.append(_table(
                ["School", "Operator", "City", "Tests", "RTT (ms)",
                 "Tput (Mbps)", "Loss", "IXP rate", "Main IXP", "AS hops",
                 "Underserved"], wrows))
            lines.append("")

        spread = r.get("asn_spread") or []
        if spread:
            lines.append(
                "Within-ISP spread. A wide RTT interquartile range or IXP-rate "
                "spread among schools on one ISP points at routing or "
                "peering rather than the access link."
            )
            lines.append("")
            rows = []
            for s in spread[:10]:
                rows.append([
                    _clean_name(s["asn_name"]),
                    _asn_link(s["src_asn"]),
                    s["n_schools"],
                    f"{s['median_rtt']:.0f}",
                    f"{s['rtt_iqr']:.0f}",
                    f"{s['ixp_rate_mean']:.0%} ± {s['ixp_rate_std']:.0%}",
                    s["n_underserved"],
                ])
            lines.append(_table(
                ["Operator", "ASN", "Schools", "Median RTT (ms)", "RTT IQR (ms)",
                 "IXP rate", "Underserved"], rows))
            lines.append("")

    if temporal:
        lines.append("### Stability Across Periods\n")
        lines.append(
            f"{temporal.get('n_recurring_schools', 0)} schools were measured in "
            f"at least two of {len(temporal.get('periods', []))} periods. Median "
            f"per-school RTT coefficient of variation is "
            f"{temporal.get('median_rtt_cv', float('nan')):.2f}; "
            f"{temporal.get('n_volatile', 0)} schools "
            f"({temporal.get('frac_volatile', 0):.1%}) exceed $0.25$, meaning "
            f"their latency changes more between months than a stable "
            f"connection would explain."
        )
        lines.append("")

    return "\n".join(lines)


def _wifi_performance(cfg, results):
    """Wi-Fi estate and its effect on measured performance. Gated with schools."""
    if _flag_default_true("GIGA_EXCLUDE_SCHOOLS"):
        return ""

    periods = period_keys(results)
    have = [p for p in periods if results[p].get("wifi_performance")]
    if not have:
        return ""

    lines = ["## Wi-Fi and School Performance\n"]
    lines.append(
        "Every other section measures the network between the school and an "
        "M-Lab server. This one looks at the link inside the school: the Giga "
        "Meter client reports the Wi-Fi it was connected to when the test ran, "
        "so a poor result can be checked against the radio that carried it. "
        "No network name, MAC address or interface name is retained — only "
        "band, generation, signal, rate and security."
    )
    lines.append("")

    for p in have:
        r = results[p]["wifi_performance"]
        lines.append(f"### {p}\n")

        lines.append(
            f"**Coverage.** {r.get('n_wifi_tests', 0):,} of "
            f"{r.get('n_matched', 0):,} attributed tests ({r.get('frac_wifi', 0):.1%}) "
            f"reported a Wi-Fi link, across {r.get('n_wifi_schools', 0)} schools. "
            f"Tests on Ethernet report nothing here, so this is a subset and not "
            f"a census of school networks."
        )
        lines.append("")

        # ── validity first: it qualifies everything downstream ──
        v = r.get("validity") or {}
        if v:
            bits = []
            if v.get("n_hotspot_tests"):
                bits.append(
                    f"**{v['frac_hotspot_tests']:.0%} of Wi-Fi tests "
                    f"({v['n_hotspot_tests']:,}, across {v['n_hotspot_schools']} "
                    f"schools) ran over a phone hotspot**, judged from the "
                    f"network name before it was discarded. Those tests measure "
                    f"a cellular link, not the school's connection"
                )
            if v.get("median_location_km") is not None:
                bits.append(
                    f"the client was a median {v['median_location_km']:.2f} km "
                    f"from the school GIGA has registered, but "
                    f"{v['p90_location_km']:.0f} km at the 90th percentile and "
                    f"{v['max_location_km']:.0f} km at worst, with "
                    f"{v['n_location_over_10km']:,} tests beyond 10 km"
                )
            if bits:
                lines.append("**Are these measurements at the school?** "
                             + "; ".join(bits) + ".")
                lines.append("")
                lines.append(
                    "This is the largest caveat on the school-level numbers "
                    "above, and it is not corrected for anywhere in this report. "
                    "The hotspot share is a lower bound: the test only catches "
                    "network names carrying a handset brand, so a tethered phone "
                    "named after its owner is counted as school Wi-Fi."
                )
                lines.append("")

        # ── the estate ──
        est = r.get("estate") or {}
        if est.get("phy") or est.get("band"):
            lines.append(
                f"**The estate.** Modal configuration per school, over the "
                f"{r.get('n_schools_reported', 0)} schools with at least "
                f"{r.get('min_tests', 5)} Wi-Fi tests."
            )
            lines.append("")
            rows = []
            for key, label in (("phy", "Generation"), ("band", "Band"),
                               ("security", "Security")):
                for e in est.get(key, [])[:6]:
                    rows.append([label, _clean_name(e[key]), e["n_schools"],
                                 f"{e['share']:.0%}"])
            lines.append(_table(["Attribute", "Value", "Schools", "Share"], rows))
            lines.append("")
            if r.get("n_weak_security_schools"):
                lines.append(
                    f"{r['n_weak_security_schools']} schools run open or "
                    f"legacy-encrypted Wi-Fi (WEP or the original WPA), both of "
                    f"which are broken and trivially readable by anyone in range."
                )
                lines.append("")

        # ── is the radio the bottleneck? ──
        h = r.get("headroom")
        if h:
            verdict = (
                "so for most schools the radio is not what limits the result — "
                "the constraint is upstream, and the connectivity numbers in "
                "this report can be read at face value"
                if h["frac_radio_limited"] < 0.25 else
                "so a substantial minority of these results were capped inside "
                "the school; for those, the measured throughput is a floor on "
                "the school's connection, not a measure of it"
            )
            lines.append(
                f"**Is the Wi-Fi the bottleneck?** Median negotiated radio rate "
                f"is {h['median_tx_rate']:.0f} Mb/s against a median measured "
                f"{h['median_throughput']:.1f} Mb/s — a ratio of "
                f"{h['median_ratio']:.2f}. Only {h['frac_radio_limited']:.1%} of "
                f"tests reached {h['threshold']:.0%} of the negotiated rate, the "
                f"point past which a TCP transfer is plausibly radio-limited, "
                f"{verdict}."
            )
            lines.append("")
            if h.get("n_ratio_over_1"):
                lines.append(
                    f"{h['n_ratio_over_1']} tests exceeded their own radio rate, "
                    f"which is impossible on a single link and means the reported "
                    f"Wi-Fi was not the path under test. They are excluded from "
                    f"the share above rather than allowed to inflate it."
                )
                lines.append("")

        # ── does Wi-Fi track performance? ──
        corr = r.get("correlations") or {}
        rows = []
        for key, label in (("signal_vs_throughput", "Signal strength vs throughput"),
                           ("signal_vs_rtt", "Signal strength vs RTT"),
                           ("signal_vs_loss", "Signal strength vs loss"),
                           ("tx_rate_vs_throughput", "Radio rate vs throughput")):
            c = corr.get(key)
            if c:
                rows.append([label, f"${c['rho']:+.2f}$", f"${_texify_p(c['p'])}$",
                             c["n"], "yes" if c["p"] < 0.05 else "no"])
        if rows:
            lines.append(
                "**Does the radio track the result?** Spearman rank correlation "
                "across schools, one point per school."
            )
            lines.append("")
            lines.append(_table(
                ["Relationship", "$\\rho$", "$p$", "Schools", "$p<0.05$"], rows))
            lines.append("")
            lines.append(
                "Signal strength and the client's \"quality\" percentage are the "
                "same measurement rescaled, so only the dBm value is used. A "
                "correlation between radio rate and throughput is expected but "
                "not causal on its own: a school with newer Wi-Fi tends to have "
                "a better connection behind it too."
            )
            lines.append("")

        var = r.get("variance") or {}
        parts = []
        for key, label in (("band", "band"), ("phy", "Wi-Fi generation")):
            d = var.get(key)
            if d:
                parts.append(f"{label} explains {d['eta_squared']:.0%} "
                             f"({d['n_groups']} groups, {d['n_schools']} schools)")
        if parts:
            lines.append(
                "**Where throughput variation lives.** Of the spread in school "
                "median throughput, " + "; ".join(parts) + ". Compare that with "
                "the ISP share reported in the school study: the school's own "
                "equipment is not a rounding error next to its provider. "
                "Descriptive only, and biased upward when there are few groups."
            )
            lines.append("")

        by_band = r.get("by_band") or []
        if by_band:
            rows = [[b["band"], b["n_schools"], f"{b['median_throughput']:.1f}",
                     f"{b['median_tx_rate']:.0f}", f"{b['median_signal']:.0f}",
                     f"{b['median_rtt']:.0f}"] for b in by_band]
            lines.append(_table(
                ["Band", "Schools", "Median throughput (Mb/s)",
                 "Median radio rate (Mb/s)", "Median signal (dBm)",
                 "Median RTT (ms)"], rows))
            lines.append("")

        by_phy = r.get("by_phy") or []
        if by_phy:
            rows = [[b["phy"], b["n_schools"], f"{b['median_throughput']:.1f}",
                     f"{b['median_tx_rate']:.0f}", f"{b['median_rtt']:.0f}"]
                    for b in by_phy]
            lines.append(_table(
                ["Generation", "Schools", "Median throughput (Mb/s)",
                 "Median radio rate (Mb/s)", "Median RTT (ms)"], rows))
            lines.append("")

    return "\n".join(lines)


def _temporal_patterns(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""

    lines = ["## Temporal Patterns\n"]

    lines.append(
        "How RTT, throughput and loss shift by hour and day of week. A large "
        "diurnal swing means capacity, not routing — fine at 03:00 and poor at "
        "11:00 is contention, fixed by an upgrade rather than a peering "
        "change. A flat profile means the opposite: the problem is structural, "
        "so look at *Path Quality* and the transit sections."
    )
    lines.append("")

    for p in periods:
        r = results[p].get("temporal_patterns")
        if not r:
            continue

        lines.append(f"### {p}\n")

        tz = r.get("timezone")
        if tz:
            lines.append(f"_Day-of-week and hour-of-day are in local time ({tz})._\n")

        # Hour-of-day table (local time)
        hourly = r.get("hourly")
        if hourly is not None and len(hourly.dropna(subset=["n_tests"])) > 0:
            h = hourly.dropna(subset=["n_tests"])
            peak = h.loc[h["n_tests"].idxmax()]
            quiet = h.loc[h["n_tests"].idxmin()]
            best = h.loc[h["median_rtt"].idxmin()] if h["median_rtt"].notna().any() else None
            worst = h.loc[h["median_rtt"].idxmax()] if h["median_rtt"].notna().any() else None

            # Period-specific temporal narration
            if best is not None and worst is not None:
                rtt_swing = worst["median_rtt"] - best["median_rtt"]
                if rtt_swing > 20:
                    congestion_note = (
                        f"There is a pronounced diurnal RTT swing of "
                        f"**{rtt_swing:.1f} ms** between the best hour "
                        f"({int(best['hour']):02d}:00, {best['median_rtt']:.1f} ms) "
                        f"and the worst ({int(worst['hour']):02d}:00, "
                        f"{worst['median_rtt']:.1f} ms), consistent with "
                        f"shared-infrastructure congestion during peak hours."
                    )
                else:
                    congestion_note = (
                        f"RTT variation across the day is modest ({rtt_swing:.1f} ms "
                        f"peak-to-trough), suggesting relatively stable path quality "
                        f"regardless of time of day."
                    )
                lines.append(congestion_note)
                lines.append("")

            lines.append("**Hour-of-Day (local time):**\n")
            lines.append(f"- Peak usage: **{int(peak['hour']):02d}:00** "
                         f"({int(peak['n_tests']):,} tests); quietest: "
                         f"{int(quiet['hour']):02d}:00 ({int(quiet['n_tests']):,})")
            if best is not None and worst is not None:
                lines.append(f"- Median RTT: best at {int(best['hour']):02d}:00 "
                             f"({best['median_rtt']:.1f} ms), worst at "
                             f"{int(worst['hour']):02d}:00 ({worst['median_rtt']:.1f} ms)")
            lines.append("")

        # Day-of-week table
        dow = r.get("day_of_week")
        if dow is not None and len(dow) > 0:
            lines.append("**Day-of-Week Performance:**\n")
            headers = ["Day", "Tests", "Median RTT (ms)", "Median Tput (Mbps)", "Median Loss"]
            rows = []
            for _, row in dow.iterrows():
                rows.append([
                    row["day_of_week"],
                    f"{int(row['n_tests']):,}",
                    f"{row['median_rtt']:.1f}",
                    f"{row['median_throughput']:.1f}",
                    f"{row['median_loss']:.4f}",
                ])
            lines.append(_table(headers, rows))

        # Daily summary stats
        daily = r.get("daily")
        if daily is not None and len(daily) > 1:
            lines.append(f"\n- Tests/day: mean={daily['n_tests'].mean():,.0f}, "
                          f"min={daily['n_tests'].min():,}, max={daily['n_tests'].max():,}")
            lines.append(f"- IPs/day: mean={daily['n_ips'].mean():,.0f}")
        lines.append("")

    return "\n".join(lines)


def _path_quality(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""

    lines = ["## Path Quality\n"]

    lines.append(
        "**Reachability** — the share of traceroutes reaching the destination "
        "AS. Not packet loss: a test can show zero loss yet stop short, "
        "because middleboxes drop traceroute probes while forwarding real "
        "traffic."
    )
    lines.append("")
    lines.append(
        "**Geographic detour ratio** $\\rho = d_{\\text{path}} / "
        "d_{\\text{gc}}$ — measured path distance over the school-to-server "
        "great-circle distance. $\\rho = 1.0$ is direct; high values mean "
        "traffic physically travels much farther than it needs to, usually "
        "tromboning out of and back into the country, and that directly "
        "explains excess latency."
    )
    lines.append("")
    lines.append(
        "**Path stability** — how often a school→server pair keeps the same AS "
        "route. Generally desirable, though load balancing lowers it with "
        "nothing wrong."
    )
    lines.append("")

    for p in periods:
        r = results[p].get("path_quality")
        if not r:
            continue

        lines.append(f"### {p}\n")

        # Reachability
        reach = r.get("reachability")
        if reach:
            rate = reach.get("overall_rate", 0)

            if rate >= 0.95:
                reach_interp = (
                    f"Reachability is high at {rate:.1%}, meaning nearly all "
                    f"traceroutes successfully reach the destination AS. "
                    f"This indicates reliable forwarding across observed paths."
                )
            elif rate >= 0.75:
                reach_interp = (
                    f"Reachability stands at {rate:.1%}. A meaningful fraction of "
                    f"traceroutes do not reach the destination AS, which may reflect "
                    f"ICMP rate-limiting at intermediate hops or routing issues "
                    f"on specific server paths."
                )
            else:
                reach_interp = (
                    f"Reachability is low at {rate:.1%}. More than a quarter of "
                    f"traceroutes fail to reach the destination AS. This is a "
                    f"significant signal that warrants investigation of routing "
                    f"or firewall policies on affected server paths."
                )
            lines.append(reach_interp)
            lines.append("")

            lines.append(f"**Reachability:** {rate:.1%} of traceroutes reach the destination ASN\n")

            by_server = reach.get("by_server")
            if by_server is not None and len(by_server) > 0:
                headers = ["Server", "Reachability", "n"]
                rows = []
                for _, row in by_server.iterrows():
                    city = cfg.site_to_city.get(row["dst_site"], "")
                    label = f"{row['dst_site']} ({city})" if city else row["dst_site"]
                    rows.append([label, f"{row['rate']:.1%}", f"{int(row['n']):,}"])
                lines.append(_table(headers, rows))
            lines.append("")

        # Detour ratio
        detour = r.get("detour_ratio")
        if detour:
            det_mean = detour.get("overall_mean")
            det_median = detour.get("overall_median")

            # Narrate the MEDIAN, not the mean. rho = path / great-circle is
            # heavy-tailed: a few paths with a tiny great-circle denominator drag
            # the mean far above anything typical. Kenya, August 2026 had
            # mean=384.44 against median=1.00, and narrating the mean claimed
            # "traffic travels roughly 384.4x the great-circle distance" when the
            # typical route was direct.
            det_typical = det_median if det_median is not None else det_mean

            if det_typical is not None:
                if det_typical >= 2.0:
                    detour_interp = (
                        f"The median detour ratio $\\rho = {det_typical:.2f}$ is "
                        f"substantially above 1.0, indicating that typical school "
                        f"traffic travels roughly {det_typical:.1f}$\\times$ the "
                        f"great-circle distance. This level of circuitousness "
                        f"commonly arises when traffic exits and re-enters the "
                        f"country through distant peering points."
                    )
                elif det_typical >= 1.3:
                    detour_interp = (
                        f"The median detour ratio $\\rho = {det_typical:.2f}$ "
                        f"indicates moderate routing inefficiency. Typical paths "
                        f"are about {(det_typical-1)*100:.0f}\\% longer than the "
                        f"geographic optimum."
                    )
                else:
                    detour_interp = (
                        f"The median detour ratio $\\rho = {det_typical:.2f}$ is "
                        f"close to the theoretical minimum of 1.0, suggesting that "
                        f"typical school traffic follows geographically efficient "
                        f"routes."
                    )
                lines.append(detour_interp)
                lines.append("")

                # A wide mean/median gap is itself a finding: typical routing is
                # fine while a minority of paths are extremely circuitous.
                if (det_mean is not None and det_median is not None
                        and det_median > 0 and det_mean >= 1.5 * det_median):
                    lines.append(
                        f"The mean is $\\rho = {det_mean:.2f}$, far above the "
                        f"median: a minority of paths are far more circuitous than "
                        f"the typical route. Read the per-server medians below "
                        f"rather than the means."
                    )
                    lines.append("")

            lines.append(f"**Geographic Detour Ratio** (path distance / great-circle distance):\n")
            if det_mean is not None and det_median is not None:
                lines.append(f"- Overall: mean={det_mean:.2f}, "
                              f"median={det_median:.2f}")
            lines.append(f"- A ratio of 1.0 = perfectly direct; higher = more circuitous routing\n")

            by_server = detour.get("by_server")
            if by_server is not None and len(by_server) > 0:
                headers = ["Server", "Mean Detour", "Median Detour", "n"]
                rows = []
                for _, row in by_server.iterrows():
                    city = cfg.site_to_city.get(row["dst_site"], "")
                    label = f"{row['dst_site']} ({city})" if city else row["dst_site"]
                    rows.append([label, f"{row['mean']:.2f}", f"{row['median']:.2f}", f"{int(row['count']):,}"])
                lines.append(_table(headers, rows))
            lines.append("")

        # Path stability
        stab = r.get("path_stability")
        if stab:
            pct_stable = stab.get("pct_stable", 0)
            mean_paths = stab.get("mean_unique_paths", 0)

            if pct_stable >= 0.8:
                stab_interp = (
                    f"Path stability is high: {pct_stable:.1%} of school-server "
                    f"flows use a single consistent AS path, and the mean number of "
                    f"distinct paths per flow is {mean_paths:.2f}. Stable routing "
                    f"simplifies troubleshooting and suggests well-established "
                    f"peering relationships."
                )
            elif pct_stable >= 0.5:
                stab_interp = (
                    f"Path stability is moderate: {pct_stable:.1%} of flows use a "
                    f"single AS path, with an average of {mean_paths:.2f} distinct "
                    f"paths per flow. Some churn in routing paths may reflect load "
                    f"balancing or peering changes."
                )
            else:
                stab_interp = (
                    f"Path stability is low: only {pct_stable:.1%} of flows "
                    f"consistently use the same AS path, averaging {mean_paths:.2f} "
                    f"distinct paths. High path diversity can complicate performance "
                    f"diagnosis and may indicate unstable routing."
                )
            lines.append(stab_interp)
            lines.append("")

            lines.append(f"**Path Stability** (school→server flows with $\\geq 3$ tests):\n")
            lines.append(f"- Flows analyzed: {stab['n_flows']:,}")
            lines.append(f"- Mean distinct AS paths per flow: {mean_paths:.2f}")
            lines.append(f"- Flows with a single stable path: {pct_stable:.1%}")
            lines.append("")

        # Reverse path
        rev = r.get("reverse_path")
        if rev:
            pct = rev.get("pct_with_reverse", 0)
            lines.append(
                "**Reverse Path** (school → server, from Reverse Traceroute) "
                "— the opposite direction to everything above, available for a "
                "subset only. A low match rate is normal: routing is commonly "
                "asymmetric, which is why findings above need not hold for "
                "traffic leaving the school.\n"
            )
            lines.append(f"- {rev['n_with_reverse']:,} / {rev['n_total']:,} "
                          f"measurements have a reverse traceroute ({pct:.1%})")
            asym = rev.get("asymmetry")
            if asym:
                lines.append(f"- Forward/reverse AS path match: {asym['path_match_rate']:.1%}")
                lines.append(f"- Mean forward AS length: {asym['mean_fwd_as_len']:.1f}, "
                              f"reverse: {asym['mean_rev_as_len']:.1f}")
            lines.append("")

    return "\n".join(lines)


def _rtt_decomposition(cfg, results):
    periods = period_keys(results)
    if not periods:
        return ""

    lines = ["## RTT Decomposition\n"]

    lines.append(
        "RTT decomposition attributes total round-trip latency to individual "
        "transit autonomous systems and countries by computing the incremental "
        "delay added at each hop. This pinpoints which network operators or "
        "geographic segments contribute the most to observed latency. "
        "The detour ratio $\\rho = d_{\\text{path}} / d_{\\text{gc}}$ "
        "(path distance over great-circle distance) contextualises whether "
        "latency stems from physical distance or routing inefficiency."
    )
    lines.append("")

    for p in periods:
        r = results[p].get("rtt_decomposition")
        if not r:
            continue

        lines.append(f"### {p}\n")

        # Per-AS RTT contribution
        per_as = r.get("per_as")
        if per_as is not None and len(per_as) > 0:
            # Find top contributor
            try:
                top_row = per_as.iloc[0]
                top_asn = int(top_row["transit_asn"])
                top_mean = top_row["mean_contribution"]
                top_pct = top_row["mean_pct"]
                lines.append(
                    f"The single largest RTT contributor is **AS{top_asn}**, "
                    f"adding a mean of **{top_mean:.1f} ms** per traceroute "
                    f"({top_pct:.1%} of total observed RTT). "
                    f"Identifying the operator and location of this AS can guide "
                    f"peering negotiations or routing policy changes to reduce "
                    f"latency for schools."
                )
                lines.append("")
            except Exception:
                pass

            lines.append("**RTT Contribution by Transit ASN (top 10):**\n")
            headers = ["ASN", "Mean (ms)", "Median (ms)", "Mean % of Total", "n"]
            rows = []
            for _, row in per_as.head(10).iterrows():
                rows.append([
                    _asn_link(row['transit_asn']),
                    f"{row['mean_contribution']:.1f}",
                    f"{row['median_contribution']:.1f}",
                    f"{row['mean_pct']:.1%}",
                    f"{int(row['n']):,}",
                ])
            lines.append(_table(headers, rows))

        # Per-country RTT
        per_cc = r.get("per_country")
        if per_cc is not None and len(per_cc) > 0:
            try:
                top_cc_row = per_cc.iloc[0]
                top_cc = top_cc_row["cc"]
                top_cc_mean = top_cc_row["mean_delta"]
                lines.append(
                    f"\nBy country, **{top_cc}** contributes the most to RTT with a "
                    f"mean of {top_cc_mean:.1f} ms per traceroute, reflecting the "
                    f"latency added by hops within or through that country's "
                    f"network infrastructure."
                )
                lines.append("")
            except Exception:
                pass

            lines.append("\n**RTT Contribution by Country (top hops):**\n")
            headers = ["Country", "Mean (ms)", "Median (ms)", "n hops"]
            rows = []
            for _, row in per_cc.head(8).iterrows():
                rows.append([
                    row["cc"],
                    f"{row['mean_delta']:.1f}",
                    f"{row['median_delta']:.1f}",
                    f"{int(row['n']):,}",
                ])
            lines.append(_table(headers, rows))
        lines.append("")

    return "\n".join(lines)


def _comparative_analysis(cfg, results):
    """Generate a comparative analysis section when multiple periods exist."""
    periods = period_keys(results)
    if len(periods) < 2:
        return ""

    lines = ["## Comparative Analysis\n"]

    p1, p2 = periods[0], periods[1]
    r1, r2 = results[p1], results[p2]

    # ── Server selection shift ────────────────────────────────────
    lines.append("### Server Selection\n")
    dst1 = r1.get("dst_sites", {})
    dst2 = r2.get("dst_sites", {})
    n1 = r1.get("n_schools", 1)
    n2 = r2.get("n_schools", 1)

    all_sites = sorted(set(list(dst1.keys()) + list(dst2.keys())))
    headers = ["Server", f"{p1} %", f"{p2} %", "Change"]
    srv_rows = []
    for site in all_sites:
        city = cfg.site_to_city.get(site, "")
        label = f"{site} ({city})" if city else site
        pct1 = 100 * dst1.get(site, 0) / n1 if n1 > 0 else 0
        pct2 = 100 * dst2.get(site, 0) / n2 if n2 > 0 else 0
        delta = pct2 - pct1
        arrow = "+" if delta > 0 else ""
        srv_rows.append([label, f"{pct1:.1f}%", f"{pct2:.1f}%", f"{arrow}{delta:.1f}pp"])
    lines.append(_table(headers, srv_rows))
    lines.append("")

    # ── Path metrics comparison ───────────────────────────────────
    apl1 = r1.get("avg_path_length", {}).get("overall", {})
    apl2 = r2.get("avg_path_length", {}).get("overall", {})
    if apl1 and apl2:
        lines.append("### Path Metrics (Overall)\n")
        headers = ["Metric", f"{p1}", f"{p2}", "Change"]
        metric_rows = []
        for metric, label, unit in [
            ("n_hops", "IP Hops", ""),
            ("n_as", "AS Path Length", ""),
            ("geo_distance_km", "Geo Distance", " km"),
            ("n_countries", "Countries Traversed", ""),
        ]:
            s1 = apl1.get(metric, {})
            s2 = apl2.get(metric, {})
            m1 = s1.get("mean")
            m2 = s2.get("mean")
            if m1 is not None and m2 is not None:
                delta = m2 - m1
                arrow = "+" if delta > 0 else ""
                metric_rows.append([
                    f"**{label}** (mean)",
                    f"{m1:.1f}{unit}",
                    f"{m2:.1f}{unit}",
                    f"{arrow}{delta:.1f}{unit}",
                ])
        lines.append(_table(headers, metric_rows))
        lines.append("")

    # ── IXP comparison ────────────────────────────────────────────
    ixp1 = r1.get("ixp_crossing", {})
    ixp2 = r2.get("ixp_crossing", {})
    if ixp1 and ixp2:
        lines.append("### IXP Crossing\n")
        rate1 = ixp1.get("overall_rate", 0)
        rate2 = ixp2.get("overall_rate", 0)
        lines.append(f"- **{p1}:** {rate1:.1%} ({ixp1.get('n_crossing', 0):,} / {ixp1.get('n_total', 0):,})")
        lines.append(f"- **{p2}:** {rate2:.1%} ({ixp2.get('n_crossing', 0):,} / {ixp2.get('n_total', 0):,})")
        lines.append("")

        # IXPs observed across both periods
        ixps1 = {ix["ixp"]: ix for ix in ixp1.get("ixp_list", [])}
        ixps2 = {ix["ixp"]: ix for ix in ixp2.get("ixp_list", [])}
        all_ixps = sorted(set(list(ixps1.keys()) + list(ixps2.keys())))
        if all_ixps:
            headers = ["IXP", f"{p1} Hops", f"{p2} Hops", "Countries"]
            ixp_rows = []
            for ixp in all_ixps:
                h1 = ixps1.get(ixp, {}).get("hops", 0)
                h2 = ixps2.get(ixp, {}).get("hops", 0)
                cc = ixps1.get(ixp, ixps2.get(ixp, {})).get("countries", [])
                ixp_rows.append([
                    ixp,
                    f"{h1:,}" if h1 > 0 else "--",
                    f"{h2:,}" if h2 > 0 else "--",
                    ", ".join(cc),
                ])
            lines.append(_table(headers, ixp_rows))
        lines.append("")

    # ── Transit concentration comparison ──────────────────────────
    tc = results.get("transit_concentration", {}).get("periods", {})
    tc1 = tc.get(p1)
    tc2 = tc.get(p2)
    if tc1 and tc2:
        lines.append("### Transit Concentration\n")
        headers = ["Metric", f"{p1}", f"{p2}"]
        tc_rows = [
            ["International tests", f"{tc1['n_international']:,}", f"{tc2['n_international']:,}"],
            ["Unique transit ASNs", f"{len(tc1['transit_counter'])}", f"{len(tc2['transit_counter'])}"],
            ["HHI", f"{tc1['hhi']:.3f}", f"{tc2['hhi']:.3f}"],
            ["Top-1 share", f"{tc1['top1_share']:.1%}", f"{tc2['top1_share']:.1%}"],
        ]
        lines.append(_table(headers, tc_rows))
        lines.append("")

    # ── Loss comparison ───────────────────────────────────────────
    loss1 = r1.get("path_length_vs_loss", {}).get("loss_by_distance")
    loss2 = r2.get("path_length_vs_loss", {}).get("loss_by_distance")
    if loss1 is not None and loss2 is not None and len(loss1) > 0 and len(loss2) > 0:
        lines.append("### Loss Rate by Distance\n")
        # Merge on bucket
        d1 = {str(row["dist_bucket"]): row for _, row in loss1.iterrows()}
        d2 = {str(row["dist_bucket"]): row for _, row in loss2.iterrows()}
        all_buckets = list(dict.fromkeys(list(d1.keys()) + list(d2.keys())))
        headers = ["Distance", f"{p1} Median Loss", f"{p2} Median Loss", f"{p1} n", f"{p2} n"]
        loss_rows = []
        for b in all_buckets:
            r_1 = d1.get(b)
            r_2 = d2.get(b)
            loss_rows.append([
                _texify_ineq(b),
                f"{r_1['median_loss']:.4f}" if r_1 is not None else "--",
                f"{r_2['median_loss']:.4f}" if r_2 is not None else "--",
                f"{int(r_1['n']):,}" if r_1 is not None else "--",
                f"{int(r_2['n']):,}" if r_2 is not None else "--",
            ])
        lines.append(_table(headers, loss_rows))
        lines.append("")

    return "\n".join(lines)


# ── Helpers ───────────────────────────────────────────────────────


def _asn_link(asn) -> str:
    """Markdown link for an ASN to its CAIDA AS Rank page."""
    try:
        n = int(asn)
    except (TypeError, ValueError):
        return f"AS{asn}"
    return f"[AS{n}](https://asrank.caida.org/asns/{n})"


def _clean_name(name):
    """ASN name for a table cell — never renders 'Unknown'/'?'. Blank when the
    name is unknown; the ASN number is already shown as a link in the adjacent
    column, so a blank name reads cleanly."""
    s = str(name).strip() if name is not None else ""
    return "" if s in ("", "Unknown", "?") else s


def _ixp_link(name) -> str:
    """Markdown link for an IXP name to a PeeringDB search for it."""
    label = str(name).replace("_", " ").strip()
    return f"[{label}](https://www.peeringdb.com/search?q={quote(label)})"


def _texify_ineq(label) -> str:
    """Render a leading < / > comparison in a bucket label as inline TeX.

    "<50 km" -> "$<50$ km"; ">5,000 km" -> "$>5{,}000$ km"; ranges unchanged.
    """
    m = re.match(r"^\s*([<>])\s*([\d,]+)(.*)$", str(label))
    if not m:
        return str(label)
    op, num, rest = m.groups()
    return f"${op}{num.replace(',', '{,}')}${rest}"


def _report_relative_path(cfg, path):
    """Return a plot path relative to the markdown report directory."""
    return os.path.relpath(path, start=cfg.results_dir)


def _texify_p(p: float) -> str:
    """Render a p-value for the report, without fake precision.

    Anything below 1e-4 is reported as a bound rather than a figure: the exact
    value of a very small p is not meaningful at these sample sizes.
    """
    if p < 1e-4:
        return "<10^{-4}"
    if p < 0.001:
        return f"{p:.1e}".replace("e-0", r"\times 10^{-") + "}"
    return f"{p:.3f}"


def _table(headers, rows):
    """Format a markdown table."""
    lines = []
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("|" + "|".join("---" for _ in headers) + "|")
    for row in rows:
        lines.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(lines)
