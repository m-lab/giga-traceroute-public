"""Month-by-month school IPs from hermes_union.giga_school_ips."""
import datetime as dt

import pandas as pd
import pytest

from giga_traceroute import school_ips
from giga_traceroute.config import CaseStudyConfig, DataPeriod, SchoolIPList


def _rows(*pairs):
    return pd.DataFrame(
        [(ip, dt.date.fromisoformat(m + "-01")) for ip, m in pairs],
        columns=["ip_address", "month_start"])


ROWS = _rows(("1.1.1.1", "2026-06"), ("2.2.2.2", "2026-07"),
             ("3.3.3.3", "2026-07"), ("4.4.4.4", "2026-08"),
             ("2001:db8::1", "2026-07"))


def test_months_between_spans_every_touched_month():
    assert school_ips.months_between("2026-07-17", "2026-09-02") == [
        dt.date(2026, 7, 1), dt.date(2026, 8, 1), dt.date(2026, 9, 1)]


def test_a_period_gets_every_month_up_to_its_own_including_ipv6():
    sel = school_ips.select(ROWS, "2026-07-01", "2026-07-31")
    assert sel.ips == {"1.1.1.1", "2.2.2.2", "3.3.3.3", "2001:db8::1"}  # June + July
    assert sel.through == "2026-07" and not sel.missing and sel.substitute is None


def test_ipv6_is_normalised():
    rows = _rows(("2001:DB8:0:0::1", "2026-07"))
    assert school_ips.select(rows, "2026-07-01", "2026-07-31").ips == {"2001:db8::1"}
    assert school_ips.normalize_ip("not-an-ip") is None


def test_a_later_months_list_is_never_used():
    sel = school_ips.select(ROWS, "2026-06-01", "2026-06-30")
    assert sel.ips == {"1.1.1.1"}                              # not July's or August's


def test_a_multi_month_period_runs_to_its_last_month_and_names_gaps():
    sel = school_ips.select(ROWS, "2026-08-01", "2026-09-30")
    assert sel.ips == {"1.1.1.1", "2.2.2.2", "3.3.3.3", "4.4.4.4", "2001:db8::1"}
    assert sel.through == "2026-08" and sel.missing == ["2026-09"]


def test_a_period_past_the_last_list_keeps_everything_and_is_flagged():
    sel = school_ips.select(ROWS, "2026-10-01", "2026-10-31")
    assert sel.ips == {"1.1.1.1", "2.2.2.2", "3.3.3.3", "4.4.4.4", "2001:db8::1"}
    assert sel.through == "2026-08" and sel.missing == ["2026-10"]
    assert sel.substitute is None


def test_a_period_before_any_list_uses_the_earliest():
    sel = school_ips.select(ROWS, "2026-01-01", "2026-01-31")
    assert sel.substitute == "2026-06" and sel.ips == {"1.1.1.1"}


def test_no_dates_means_every_month():
    sel = school_ips.select(ROWS, None, None)
    assert sel.ips == {"1.1.1.1", "2.2.2.2", "3.3.3.3", "4.4.4.4", "2001:db8::1"}


def test_load_rows_refetches_only_when_the_table_changes(tmp_path, monkeypatch):
    calls = []
    modified = {"v": "2026-10-01T00:00:00"}
    monkeypatch.setattr(school_ips, "_table_modified", lambda: modified["v"])
    monkeypatch.setattr(school_ips, "_query",
                        lambda iso3: calls.append(iso3) or ROWS.copy())

    school_ips.load_rows("MNG", tmp_path)
    school_ips.load_rows("MNG", tmp_path)
    assert calls == ["MNG"]                      # second read is the cache

    modified["v"] = "2026-10-20T00:00:00"        # a month was filled
    school_ips.load_rows("MNG", tmp_path)
    assert calls == ["MNG", "MNG"]


def test_load_rows_uses_the_cache_offline_and_refuses_without_one(tmp_path, monkeypatch):
    monkeypatch.setattr(school_ips, "_table_modified", lambda: "t1")
    monkeypatch.setattr(school_ips, "_query", lambda iso3: ROWS.copy())
    school_ips.load_rows("MNG", tmp_path)

    monkeypatch.setattr(school_ips, "_table_modified", lambda: None)
    assert len(school_ips.load_rows("MNG", tmp_path)) == len(ROWS)
    with pytest.raises(RuntimeError, match="no cache"):
        school_ips.load_rows("FJI", tmp_path)


def _cfg():
    return CaseStudyConfig(
        country_code="MN", country_name="Mongolia",
        school_ip_lists=[SchoolIPList(label="all", source="bigquery",
                                      iso3_code="MNG")])


def test_config_filters_each_period_to_date_and_records_it(monkeypatch):
    monkeypatch.setattr(school_ips, "load_rows", lambda iso3, root=None: ROWS)
    cfg = _cfg()
    jun = DataPeriod(label="June 2026", parquet="x", school_ips="all",
                     date_start="2026-06-01", date_end="2026-06-30")
    oct_ = DataPeriod(label="October 2026", parquet="x", school_ips="all",
                      date_start="2026-10-01", date_end="2026-10-31")
    assert cfg.load_school_ips_for_period(jun) == {"1.1.1.1"}
    assert len(cfg.load_school_ips_for_period(oct_)) == 5  # incl. the IPv6 school
    assert cfg.school_ip_selection["October 2026"].missing == ["2026-10"]


def test_config_refuses_an_empty_list(monkeypatch):
    monkeypatch.setattr(school_ips, "load_rows",
                        lambda iso3, root=None: ROWS.iloc[0:0])
    p = DataPeriod(label="July 2026", parquet="x", school_ips="all",
                   date_start="2026-07-01", date_end="2026-07-31")
    with pytest.raises(ValueError, match="no IPv4 school IPs"):
        _cfg().load_school_ips_for_period(p)


def test_the_cache_reads_back_in_a_process_without_db_dtypes(tmp_path):
    """A fresh process must read the cache with nothing BigQuery imported."""
    import subprocess, sys
    pytest.importorskip("db_dtypes")
    from google.cloud import bigquery  # noqa: F401  (registers dbdate)
    import db_dtypes
    rows = ROWS.copy()
    rows["month_start"] = pd.Series(rows["month_start"], dtype=db_dtypes.DateDtype())
    rows["month_start"] = pd.to_datetime(rows["month_start"].astype(str))  # what _query does
    path = tmp_path / "MNG.parquet"
    rows.to_parquet(path, index=False)
    # os._exit skips interpreter teardown: on the CI runner pyarrow's thread pool
    # intermittently aborts there ("terminate called without an active
    # exception", SIGABRT) after the work and the print have succeeded, which
    # failed the pages deploy of an unrelated commit (38e62ab, 2026-10-23).
    code = (f"import os, sys, pandas as pd; from giga_traceroute import school_ips as s; "
            f"r = pd.read_parquet({str(path)!r}); "
            f"print(len(s.select(r, '2026-07-01', '2026-07-31').ips)); "
            f"sys.stdout.flush(); os._exit(0)")
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    assert out.stdout.strip() == "4"  # incl. the IPv6 school


def test_school_filter_matches_ipv6_written_differently():
    from giga_traceroute.core import filter_school_measurements
    df = pd.DataFrame({"client_ip": ["2001:DB8:0:0::1", "1.1.1.1", "9.9.9.9"]})
    kept = filter_school_measurements(df, {"2001:db8::1", "1.1.1.1"})
    assert list(kept["client_ip"]) == ["2001:DB8:0:0::1", "1.1.1.1"]


def test_csv_school_list_keeps_ipv6(tmp_path):
    from giga_traceroute.core import load_school_ips
    p = tmp_path / "ips.csv"
    p.write_text("ip_address\n1.1.1.1\n2001:DB8::1\n")
    assert load_school_ips(str(p)) == {"1.1.1.1", "2001:db8::1"}


def test_fetch_selects_client_name():
    from giga_traceroute.core import build_query
    assert "h.client_name" in build_query(None, "2026-10-01", "2026-10-31")


def test_school_filter_keeps_registry_ips_or_giga_meter_client():
    from giga_traceroute.core import filter_school_measurements
    df = pd.DataFrame({"client_ip": ["1.1.1.1", "9.9.9.9", "9.9.9.8", "1.1.1.1"],
                       "client_name": ["ist", "giga-meter", "ist", None]})
    kept = filter_school_measurements(df, {"1.1.1.1"})
    assert list(kept.index) == [0, 1, 3]       # listed IP (any client) OR giga-meter


def test_school_filter_without_client_name_column_is_ip_only():
    from giga_traceroute.core import filter_school_measurements
    df = pd.DataFrame({"client_ip": ["1.1.1.1", "9.9.9.9"]})
    assert list(filter_school_measurements(df, {"1.1.1.1"}).index) == [0]
