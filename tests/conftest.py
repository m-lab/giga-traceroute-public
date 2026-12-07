from pathlib import Path

import pytest


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A miniature repo tree exercising the catalog scanners."""
    # case_studies with configs
    mn = tmp_path / "case_studies" / "mongolia"
    mn.mkdir(parents=True)
    (mn / "config.yaml").write_text(
        'country_code: "MN"\ncountry_name: "Mongolia"\n'
    )
    md = tmp_path / "case_studies" / "moldova"
    md.mkdir(parents=True)
    (md / "config.yaml").write_text(
        'country_code: "MD"\ncountry_name: "Moldova"\n'
        'school_ip_lists:\n  - label: "all"\n    source: "bigquery"\n'
        '    iso3_code: "MDA"\n'
    )

    # plots/<cc>/<period>/<analysis>/*.html
    def plot(cc, period, analysis, name):
        d = tmp_path / "output" / "plots" / cc / period / analysis
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_text("<html>plot</html>")

    plot("mn", "october_2025", "ixp_crossing", "ixp_map.html")
    plot("mn", "may_2026", "ixp_crossing", "ixp_map.html")
    plot("mn", "may_2026", "temporal", "hourly.html")
    plot("mn", "may_2026", "topology_graphs", "graph.html")
    plot("mn", "may_2026_1-10", "temporal", "hourly.html")
    plot("mn", "may_2026_17-31", "temporal", "hourly.html")
    plot("mn", "cross_period", "transit_concentration", "conc.html")
    plot("mn", "legacy", "ixp_crossing", "old.html")
    plot("md", "november_2025", "ixp_crossing", "ixp_map.html")

    # results/<slug>/<cc>_analysis_results.md
    res = tmp_path / "output" / "results" / "mongolia"
    res.mkdir(parents=True)
    (res / "mn_analysis_results.md").write_text(
        "# Mongolia Results\n\n"
        "## Dataset Overview\n\nSome text.\n\n"
        "## IXP Crossing Analysis\n\nIXP narrative.\n\n"
        "## Temporal Patterns\n\n| Day | Tests |\n|---|---|\n| Mon | 5 |\n"
    )

    # results/security/<ISO3>/
    sec = tmp_path / "output" / "results" / "security" / "MNG"
    sec.mkdir(parents=True)
    (sec / "mng_security_results.md").write_text(
        "# Mongolia Security\n\nRisk narrative.\n"
    )
    return tmp_path
