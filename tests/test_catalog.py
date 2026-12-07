from pathlib import Path

from webapp import catalog


def test_iso3_from_config_override():
    assert catalog.iso3_for("md", "MDA") == "MDA"


def test_iso3_from_pycountry():
    assert catalog.iso3_for("mn") == "MNG"


def test_iso3_unknown_returns_none():
    assert catalog.iso3_for("zz") is None


def test_list_countries(repo: Path):
    countries = catalog.list_countries(repo)
    by_cc = {c["cc"]: c for c in countries}
    assert set(by_cc) == {"mn", "md"}
    assert by_cc["mn"] == {
        "cc": "mn", "slug": "mongolia", "name": "Mongolia",
        "iso3": "MNG", "has_security": True,
    }
    assert by_cc["md"]["iso3"] == "MDA"
    assert by_cc["md"]["has_security"] is False
    # sorted by name
    assert [c["name"] for c in countries] == ["Moldova", "Mongolia"]


def test_list_countries_missing_case_studies_dir(tmp_path: Path):
    """list_countries returns [] when case_studies/ does not exist."""
    assert catalog.list_countries(tmp_path) == []


def test_list_countries_skips_template(repo: Path):
    """_template entries are never included in the catalog."""
    tmpl = repo / "case_studies" / "_template"
    tmpl.mkdir(parents=True, exist_ok=True)
    (tmpl / "config.yaml").write_text('country_code: "XX"\ncountry_name: "Template"\n')
    (repo / "output" / "plots" / "xx").mkdir(parents=True, exist_ok=True)
    countries = catalog.list_countries(repo)
    assert not any(c["cc"] == "xx" for c in countries)


def test_list_periods_classifies_months_ranges_specials(repo: Path):
    periods = catalog.list_periods(repo, "mn")
    months = periods["months"]
    # chronological order
    assert [m["key"] for m in months] == ["october_2025", "may_2026"]
    oct_ = months[0]
    assert oct_["label"] == "October 2025"
    assert oct_["ranges"] == []
    may = months[1]
    assert may["label"] == "May 2026"
    assert [r["key"] for r in may["ranges"]] == ["may_2026_1-10", "may_2026_17-31"]
    assert may["ranges"][0]["label"] == "May 1–10"
    assert {s["key"] for s in periods["specials"]} == {"cross_period", "legacy"}


def test_list_periods_unknown_dir_becomes_special(repo: Path):
    (repo / "output" / "plots" / "mn" / "weird_thing" / "x").mkdir(parents=True)
    specials = {s["key"] for s in catalog.list_periods(repo, "mn")["specials"]}
    assert "weird_thing" in specials


def test_list_periods_range_only_month_sorts_by_day(repo: Path):
    """Ranges without a bare month dir sort by numeric start day, not lexicographic."""
    # Create three range dirs for june_2026 in non-sorted, mixed-digit order.
    # Lexicographic order would be: june_2026_1-10, june_2026_17-31, june_2026_9-15
    # Correct numeric order should be: june_2026_1-10, june_2026_9-15, june_2026_17-31
    for range_dir in ("june_2026_17-31", "june_2026_1-10", "june_2026_9-15"):
        d = repo / "output" / "plots" / "mn" / range_dir / "temporal"
        d.mkdir(parents=True, exist_ok=True)
        (d / "hourly.html").write_text("<html>plot</html>")

    periods = catalog.list_periods(repo, "mn")
    months_by_key = {m["key"]: m for m in periods["months"]}

    # setdefault must have created june_2026 despite no bare june_2026 dir
    assert "june_2026" in months_by_key, "june_2026 month was not created by setdefault"

    june = months_by_key["june_2026"]
    range_keys = [r["key"] for r in june["ranges"]]
    assert range_keys == ["june_2026_1-10", "june_2026_9-15", "june_2026_17-31"], (
        f"Expected numeric-by-start-day order, got: {range_keys}"
    )


def test_period_analyses_lists_html(repo: Path):
    analyses = catalog.period_analyses(repo, "mn", "may_2026")
    assert analyses == {
        "ixp_crossing": ["ixp_map.html"],
        "temporal": ["hourly.html"],
        "topology_graphs": ["graph.html"],
    }


def test_period_analyses_missing_period_is_empty(repo: Path):
    assert catalog.period_analyses(repo, "mn", "nope_2099") == {}


def test_report_sections_parses_headers_and_tables(repo: Path):
    sections = catalog.report_sections(repo, "mongolia", "mn")
    titles = [s["title"] for s in sections]
    assert titles == ["Dataset Overview", "IXP Crossing Analysis", "Temporal Patterns"]
    ixp = next(s for s in sections if s["title"] == "IXP Crossing Analysis")
    assert "IXP narrative." in ixp["general_md"]
    assert ixp["per_period_md"] == {}  # fixture report has no ### month subsections
    temporal = next(s for s in sections if s["title"] == "Temporal Patterns")
    assert "| Day |" in temporal["general_md"]  # markdown table kept in general body


def test_report_sections_splits_period_subsections(repo: Path, tmp_path: Path):
    md = tmp_path / "output" / "results" / "x"
    md.mkdir(parents=True)
    (md / "xx_analysis_results.md").write_text(
        "## Sec A\n\nintro line\n\n### May 2026\n\nmay stuff\n\n### June 2026\n\njune stuff\n"
    )
    secs = catalog.report_sections(tmp_path, "x", "xx")
    a = next(s for s in secs if s["title"] == "Sec A")
    assert "intro line" in a["general_md"]
    assert set(a["per_period_md"]) == {"May 2026", "June 2026"}
    assert "may stuff" in a["per_period_md"]["May 2026"]
    assert "june stuff" in a["per_period_md"]["June 2026"]


def test_filter_table_columns_drops_other_month():
    md = ("| Metric | May 2026 | June 2026 |\n|---|---|---|\n"
          "| Tests | 100 | 5 |")
    out = catalog._filter_table_columns(md, "June 2026", {"May 2026"})
    assert "June 2026" in out and "May 2026" not in out
    assert "5" in out and "100" not in out and "Metric" in out


def test_section_narrative_isolates_selected_month():
    sec = {
        "title": "X",
        "general_md": "| Metric | May 2026 | June 2026 |\n|---|---|---|\n| Tests | 100 | 5 |",
        "per_period_md": {"May 2026": "MAY BODY", "June 2026": "JUNE BODY"},
    }
    html = catalog._section_narrative(sec, "June 2026", {"May 2026", "June 2026"})
    assert "JUNE BODY" in html and "MAY BODY" not in html
    assert "100" not in html  # May column filtered out of the shared table


def test_build_country_view_pairs_and_appends_plotonly(repo: Path):
    view = catalog.build_country_view(repo, "mn", "may_2026")
    assert view["country"]["name"] == "Mongolia"
    assert view["default_period"] == "may_2026"
    by_title = {s["title"]: s for s in view["sections"]}
    # paired section: report title -> analysis -> plot urls
    ixp = by_title["IXP Crossing Analysis"]
    assert ixp["analysis"] == "ixp_crossing"
    assert ixp["plots"] == [{"url": "/plot/mn/may_2026/ixp_crossing/ixp_map.html", "caption": None}]
    assert "IXP narrative." in ixp["narrative_html"]
    # narrative-only section (no plots for this analysis)
    assert by_title["Dataset Overview"]["plots"] == []
    # plot-only analysis (no matching report section) appended at end
    topo = by_title["Topology Graphs"]
    assert topo["narrative_html"] == ""
    assert topo["plots"] == [{"url": "/plot/mn/may_2026/topology_graphs/graph.html", "caption": None}]


def test_list_countries_and_periods_from_manifest(repo: Path):
    import json
    # a country with a config but NO local plots dir — present only in the manifest
    # (this is the Cloud Run case: plots live on a bucket, not in the container)
    (repo / "case_studies" / "zeta").mkdir()
    (repo / "case_studies" / "zeta" / "config.yaml").write_text(
        'country_code: "ZZ"\ncountry_name: "Zeta"\n')
    (repo / "output" / "plots" / "manifest.json").write_text(json.dumps(
        {"zz": {"may_2026": {"ixp_crossing": ["m.html"]}}}))
    assert "zz" in {c["cc"] for c in catalog.list_countries(repo)}
    assert [m["key"] for m in catalog.list_periods(repo, "zz")["months"]] == ["may_2026"]


def test_period_analyses_falls_back_to_manifest(repo: Path):
    import json
    (repo / "output" / "plots" / "manifest.json").write_text(json.dumps(
        {"xx": {"jan_2026": {"ixp_crossing": ["a.html", "b.html"]}}}))
    # no local dir for xx/jan_2026 -> served from the manifest
    assert catalog.period_analyses(repo, "xx", "jan_2026") == {
        "ixp_crossing": ["a.html", "b.html"]}
    # a period that has a local plot dir still uses the filesystem
    assert "ixp_crossing" in catalog.period_analyses(repo, "mn", "may_2026")


def test_sections_carry_data_source_labels(repo: Path):
    view = catalog.build_country_view(repo, "mn", "may_2026")
    by = {s["title"]: s for s in view["sections"]}
    # path-only vs path+NDT, with clean labels
    assert by["IXP Crossing Analysis"]["data_source"]["key"] == "traceroute"
    assert by["IXP Crossing Analysis"]["data_source"]["label"] == "Traceroute"
    assert by["Temporal Patterns"]["data_source"]["key"] == "traceroute-ndt"
    assert by["Temporal Patterns"]["data_source"]["label"] == "Traceroute + NDT"
    # plot-only analyses are tagged too; meta sections are not
    assert by["Topology Graphs"]["data_source"]["key"] == "traceroute"
    assert by["Dataset Overview"]["data_source"] is None


def test_plot_urls_encode_spaces(repo: Path):
    # plot files can carry the period label with a space; the URL must encode it
    d = repo / "output" / "plots" / "mn" / "may_2026" / "transit_countries"
    d.mkdir(parents=True, exist_ok=True)
    (d / "sankey_May 2026.html").write_text("<html>plot</html>")
    view = catalog.build_country_view(repo, "mn", "may_2026")
    urls = [p["url"] for s in view["sections"] for p in s["plots"]]
    assert any("sankey_May%202026.html" in u for u in urls)
    assert all(" " not in u for u in urls)


def test_build_country_view_defaults_to_latest_month(repo: Path):
    view = catalog.build_country_view(repo, "mn")
    assert view["default_period"] == "may_2026"


def test_build_country_view_unknown_country_is_none(repo: Path):
    assert catalog.build_country_view(repo, "zz") is None


def test_build_country_view_invalid_period_falls_back_to_default(repo):
    view = catalog.build_country_view(repo, "mn", "nope_2099")
    assert view["default_period"] == "may_2026"


def test_build_country_view_narrative_only_section_has_none_analysis(repo):
    view = catalog.build_country_view(repo, "mn", "may_2026")
    by_title = {s["title"]: s for s in view["sections"]}
    assert by_title["Dataset Overview"]["analysis"] is None
    assert by_title["Dataset Overview"]["plots"] == []


def test_report_sections_missing_file_returns_empty(repo):
    # moldova (slug "moldova", cc "md") has no results/moldova/md_analysis_results.md in the fixture
    assert catalog.report_sections(repo, "moldova", "md") == []


def test_report_sections_ignores_h3(repo, tmp_path):
    md = tmp_path / "output" / "results" / "x"
    md.mkdir(parents=True)
    (md / "xx_analysis_results.md").write_text(
        "## Only Section\n\nbody\n\n### A Subheading\n\nmore body\n"
    )
    sections = catalog.report_sections(tmp_path, "x", "xx")
    assert [s["title"] for s in sections] == ["Only Section"]
    # non-period ### stays inside the section's general body
    assert "A Subheading" in sections[0]["general_md"]
    assert "more body" in sections[0]["general_md"]


def test_security_view_renders_report(repo: Path):
    view = catalog.security_view(repo, "MNG")
    assert view is not None
    assert "Risk narrative." in view["html"]


def test_security_view_absent_returns_none(repo: Path):
    assert catalog.security_view(repo, "MDA") is None
    assert catalog.security_view(repo, None) is None


def test_flag_emoji():
    assert catalog.flag_emoji("mn") == "\U0001F1F2\U0001F1F3"
    assert catalog.flag_emoji("MN") == "\U0001F1F2\U0001F1F3"
    assert catalog.flag_emoji("x") == "\U0001F310"   # too short -> globe
    assert catalog.flag_emoji("") == "\U0001F310"


def test_country_overview(repo: Path):
    overview = catalog.country_overview(repo)
    by_cc = {c["cc"]: c for c in overview}
    mn = by_cc["mn"]
    assert mn["flag"] == "\U0001F1F2\U0001F1F3"
    assert mn["month_count"] == 2          # october_2025 + may_2026
    assert mn["latest_label"] == "May 2026"
    assert mn["has_security"] is True
    md = by_cc["md"]
    assert md["month_count"] == 1          # november_2025
    assert md["latest_label"] == "November 2025"


def test_build_country_view_includes_flag_and_blurbs(repo: Path):
    view = catalog.build_country_view(repo, "mn", "may_2026")
    assert view["country"]["flag"] == "\U0001F1F2\U0001F1F3"
    by_title = {s["title"]: s for s in view["sections"]}
    # section-title keyed blurb
    assert by_title["Dataset Overview"]["blurb"].startswith("Tests, school IPs")
    # analysis-keyed blurb
    assert "Internet Exchange Point" in by_title["IXP Crossing Analysis"]["blurb"]


def test_report_sections_sanitizes_html(tmp_path):
    md = tmp_path / "output" / "results" / "x"
    md.mkdir(parents=True)
    (md / "xx_analysis_results.md").write_text(
        "## Danger\n\nhello <script>alert(1)</script> world\n"
    )
    sec = catalog.report_sections(tmp_path, "x", "xx")[0]
    html = catalog._section_narrative(sec, None, set())
    assert "<script>" not in html
    assert "hello" in html and "world" in html
