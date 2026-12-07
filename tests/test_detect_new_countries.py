"""scripts/detect_new_countries.py: registry countries without a case study."""
import json

import pandas as pd
import pytest
import yaml

from scripts import detect_new_countries as d


def _counts(*rows):
    return pd.DataFrame(rows, columns=["iso3", "month", "tests"])


COUNTS = _counts(
    ("SLE", "2025-02", 600), ("SLE", "2025-03", 408),          # mid-collection, then gone
    ("MEX", "2026-06", 116), ("MEX", "2026-10", 1977),
    ("SEN", "2026-09", 3), ("SEN", "2026-10", 202),             # first month has 3 tests
    ("ESP", "2026-08", 11), ("ESP", "2026-09", 14),             # never reaches 100
    ("KEN", "2026-10", 66000),                                 # already a case study
    ("XXX", "2026-10", 5000),                                  # unknown-country code
)


def test_qualifying_needs_100_tests_in_some_month():
    got = d.qualifying(COUNTS, configured={"KEN"}, min_tests=100)
    assert [(q.iso3, q.first_month) for q in got] == [
        ("MEX", "2026-06"), ("SEN", "2026-09"), ("SLE", "2025-02")]


def test_qualifying_threshold_is_inclusive():
    got = d.qualifying(_counts(("ATG", "2026-10", 100)), configured=set(), min_tests=100)
    assert [q.iso3 for q in got] == ["ATG"]


def test_months_from_first_month_through():
    assert d.months("2025-11", "2026-02") == ["2025-11", "2025-12", "2026-01", "2026-02"]


def test_new_config_is_the_minimal_form_and_loads(tmp_path):
    name, text = d.new_config("TCA", "2026-08", "2026-10")
    assert name == "turks_and_caicos_islands"
    cfg = yaml.safe_load(text)
    assert cfg["country_code"] == "TC" and cfg["country_name"] == "Turks and Caicos Islands"
    assert cfg["school_ip_lists"] == [{"label": "all", "source": "bigquery", "iso3_code": "TCA"}]
    ps = cfg["data_periods"]
    assert [p["label"] for p in ps] == ["August 2026", "September 2026", "October 2026"]
    assert ps[0]["parquet"] == "output/cache/giga_TC_august2026.parquet"
    assert (ps[-1]["date_start"], ps[-1]["date_end"]) == ("2026-10-01", "2026-10-31")
    assert all(p["source"] == "giga_meter" and p["school_ips"] == "all" for p in ps)
    # reports go to the country's own folder, where the site looks for them
    assert cfg["results_dir"] == "output/results/turks_and_caicos_islands"
    assert cfg["output_dir"] == "output/plots"
    # and the pipeline's own loader accepts it
    from giga_traceroute.config import CaseStudyConfig
    (tmp_path / "config.yaml").write_text(text)
    assert CaseStudyConfig.from_yaml(str(tmp_path / "config.yaml")).country_code == "TC"


def test_write_configs_never_touches_an_existing_case_study(tmp_path):
    (tmp_path / "case_studies" / "mexico").mkdir(parents=True)
    (tmp_path / "case_studies" / "mexico" / "config.yaml").write_text("keep: me\n")
    news = d.qualifying(COUNTS, configured={"KEN"}, min_tests=100)
    written = d.write_configs(tmp_path, news, through="2026-10")
    assert (tmp_path / "case_studies" / "mexico" / "config.yaml").read_text() == "keep: me\n"
    assert sorted(w["cc"] for w in written) == ["SL", "SN"]
    side = json.loads((tmp_path / "output" / "new_countries.json").read_text())
    assert {s["cc"]: s["first_month"] for s in side} == {"SL": "2025-02", "SN": "2026-09"}


def test_backfill_months_excludes_the_refreshed_month():
    side = [{"cc": "SN", "first_month": "2026-09"}, {"cc": "MX", "first_month": "2026-08"}]
    got = d.backfill_months(side, through="2026-10")
    assert got == [("2026-08-01", "2026-08-31", "august2026"),
                   ("2026-09-01", "2026-09-30", "september2026")]


def test_count_query_is_partition_filtered():
    sql = d.count_query("2026-10")
    assert "partition_date BETWEEN" in sql and "giga_school_ips" in sql and "'XXX'" in sql


def test_unknown_iso3_is_refused():
    with pytest.raises(ValueError):
        d.new_config("ZZZ", "2026-10", "2026-10")
