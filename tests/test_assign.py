"""GIGA's registry decides a test's country (giga_traceroute.assign)."""
import datetime as dt
from pathlib import Path

import pandas as pd

from giga_traceroute import assign, school_ips
from giga_traceroute.assign import Resolution

OCT = dt.date(2026, 10, 1)


def _reg(*rows):
    return pd.DataFrame(
        [(ip, iso3, pd.Timestamp(m + "-01")) for ip, iso3, m in rows],
        columns=["ip_address", "iso3_code", "month_start"])


def test_single_listing_resolves():
    resolved, ambiguous = assign.resolve(_reg(("1.1.1.1", "MNE", "2026-07")), OCT)
    assert resolved == {"1.1.1.1": Resolution("MNE", False)} and ambiguous == set()


def test_multi_listed_takes_latest_listing():
    resolved, _ = assign.resolve(_reg(("2.2.2.2", "MNE", "2026-05"),
                                      ("2.2.2.2", "HRV", "2026-08"),
                                      ("2.2.2.2", "MNE", "2026-06")), OCT)
    assert resolved["2.2.2.2"] == Resolution("HRV", True)


def test_multi_listed_tie_is_ambiguous():
    resolved, ambiguous = assign.resolve(_reg(("3.3.3.3", "UZB", "2026-09"),
                                              ("3.3.3.3", "KAZ", "2026-09")), OCT)
    assert "3.3.3.3" not in resolved and ambiguous == {"3.3.3.3"}


def test_listing_after_end_month_is_ignored():
    resolved, ambiguous = assign.resolve(_reg(("4.4.4.4", "FJI", "2026-11")), OCT)
    assert resolved == {} and ambiguous == set()


def test_a_later_listing_does_not_break_an_earlier_tie_or_choice():
    # HRV only lists it after October, so for October it is MNE alone.
    resolved, _ = assign.resolve(_reg(("6.6.6.6", "MNE", "2026-07"),
                                      ("6.6.6.6", "HRV", "2026-11")), OCT)
    assert resolved["6.6.6.6"] == Resolution("MNE", False)


def test_xxx_is_never_a_candidate():
    resolved, _ = assign.resolve(_reg(("5.5.5.5", "XXX", "2026-07"),
                                      ("5.5.5.5", "BIH", "2026-06")), OCT)
    assert resolved["5.5.5.5"] == Resolution("BIH", False)


def test_ipv6_keys_are_normalised():
    resolved, _ = assign.resolve(_reg(("2001:DB8:0:0::1", "UGA", "2026-09"),
                                      ("not-an-ip", "UGA", "2026-09")), OCT)
    assert resolved == {"2001:db8::1": Resolution("UGA", False)}


def test_load_all_rows_caches_every_country(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(school_ips, "_table_modified", lambda: "t1")

    def fake_query(iso3):
        calls.append(iso3)
        return _reg(("1.1.1.1", "MNE", "2026-07"), ("2.2.2.2", "KEN", "2026-07"))

    monkeypatch.setattr(school_ips, "_query", fake_query)
    first = school_ips.load_all_rows(tmp_path)
    again = school_ips.load_all_rows(tmp_path)
    assert calls == [None]                                  # one query, no country filter
    assert set(again["iso3_code"]) == {"MNE", "KEN"} and len(first) == 2
    assert (tmp_path / "output/cache/school_ips/_ALL.parquet").is_file()


# ── routing ─────────────────────────────────────────────────────────────────
import pyarrow as pa  # noqa: E402

ISO3_TO_CC = {"MNE": "ME", "KEN": "KE"}
RESOLVED = {
    "1.1.1.1": Resolution("MNE", False),      # Montenegrin school geolocated HR
    "2.2.2.2": Resolution("KEN", False),      # Kenyan school geolocated KE
    "3.3.3.3": Resolution("KEN", True),       # listed by KEN and another country
    "5.5.5.5": Resolution("MEX", False),      # registry country with no case study
    "2001:db8::1": Resolution("KEN", False),  # IPv6 school, written differently below
}
AMBIGUOUS = {"4.4.4.4"}


def _batch():
    return pa.RecordBatch.from_pydict({
        "id": ["a", "b", "c", "d", "e", "f", "g", "h"],
        "client_ip": ["1.1.1.1", "2.2.2.2", "3.3.3.3", "4.4.4.4", "5.5.5.5",
                      "6.6.6.6", "7.7.7.7", "2001:DB8::1"],
        "src_country": ["HR", "KE", "UG", "UZ", "MX", "KE", None, "KE"],
    })


def _route():
    counts = assign.RouteCounts()
    return assign.route_batch(_batch(), RESOLVED, AMBIGUOUS, ISO3_TO_CC, counts), counts


def test_route_files_by_registry_and_flags_geo_elsewhere():
    out, _ = _route()
    me = out["ME"].to_pydict()
    assert me["id"] == ["a"]
    assert me["src_country"] == ["ME"] and me["geo_country"] == ["HR"]
    assert me["flag_geo_elsewhere"] == [True] and me["registry_iso3"] == ["MNE"]
    assert me["flag_multi_listed"] == [False]


def test_multi_listed_and_geo_elsewhere_can_both_be_set():
    out, _ = _route()
    ke = out["KE"].to_pydict()
    row = ke["id"].index("c")
    assert ke["flag_multi_listed"][row] and ke["flag_geo_elsewhere"][row]


def test_non_registry_rows_stay_with_geolocated_country():
    out, _ = _route()
    ke = out["KE"].to_pydict()
    row = ke["id"].index("f")
    assert ke["registry_iso3"][row] is None
    assert not ke["flag_geo_elsewhere"][row] and not ke["flag_multi_listed"][row]
    assert sorted(ke["id"]) == ["b", "c", "f", "h"]


def test_dropped_rows_are_counted():
    out, counts = _route()
    assert set(out) == {"ME", "KE"}
    assert counts.ambiguous == {"UZ": 1}
    assert counts.unassigned_iso3 == {"MEX": 1}
    assert counts.unfiled == {"?": 1}


def test_ip_version_column():
    out, _ = _route()
    ke = out["KE"].to_pydict()
    versions = dict(zip(ke["id"], ke["ip_version"]))
    assert versions["h"] == 6 and versions["b"] == 4


def test_configured_countries_reads_configs(tmp_path):
    for name, body in {
        "montenegro": 'country_code: "ME"\nschool_ip_lists:\n  - label: all\n'
                      '    source: bigquery\n    iso3_code: "MNE"\n',
        "fiji": 'country_code: "FJ"\nschool_ip_lists:\n  - label: all\n'
                '    csv: school_ips/all.csv\n',
        "_template": 'country_code: "XX"\n',
    }.items():
        (tmp_path / "case_studies" / name).mkdir(parents=True)
        (tmp_path / "case_studies" / name / "config.yaml").write_text(body)
    assert assign.configured_countries(tmp_path) == {"MNE": "ME", "FJI": "FJ"}


# ── fetching a month ────────────────────────────────────────────────────────
import json  # noqa: E402

import pyarrow.parquet as pq  # noqa: E402
import pytest  # noqa: E402

from giga_traceroute import core  # noqa: E402


def _case_studies(root, **countries):
    for name, (cc, iso3) in countries.items():
        d = root / "case_studies" / name
        d.mkdir(parents=True)
        (d / "config.yaml").write_text(
            f'country_code: "{cc}"\nschool_ip_lists:\n  - label: all\n'
            f'    source: bigquery\n    iso3_code: "{iso3}"\n')


REG = _reg(("1.1.1.1", "MNE", "2026-07"), ("2.2.2.2", "KEN", "2026-07"))


def _month_batches():
    yield pa.RecordBatch.from_pydict({
        "id": ["a", "b"], "client_ip": ["1.1.1.1", "2.2.2.2"],
        "src_country": ["HR", "KE"], "ndt_rtt": [10.0, 20.0]})
    yield pa.RecordBatch.from_pydict({
        "id": ["c"], "client_ip": ["9.9.9.9"], "src_country": ["KE"], "ndt_rtt": [30.0]})


def _fetch(tmp_path, **kw):
    return assign.fetch_month("2026-10-01", "2026-10-31", "october2026",
                              tmp_path / "cache", root=tmp_path,
                              registry_rows=REG, **kw)


def test_build_query_without_country_has_no_country_predicate():
    q = core.build_query(None, "2026-10-01", "2026-10-31")
    assert "src_country =" not in q and "partition_date BETWEEN" in q


def test_build_query_without_country_requires_dates():
    with pytest.raises(ValueError):
        core.build_query(None)


def test_fetch_month_writes_every_configured_country(tmp_path):
    _case_studies(tmp_path, montenegro=("ME", "MNE"), kenya=("KE", "KEN"),
                  saint_kitts_and_nevis=("KN", "KNA"))
    summary = _fetch(tmp_path, batches=_month_batches())
    cache = tmp_path / "cache"
    me = pq.read_table(cache / "giga_ME_october2026.parquet").to_pydict()
    ke = pq.read_table(cache / "giga_KE_october2026.parquet").to_pydict()
    assert me["id"] == ["a"] and sorted(ke["id"]) == ["b", "c"]
    kn = pq.read_table(cache / "giga_KN_october2026.parquet")
    assert kn.num_rows == 0 and set(assign.FLAG_COLUMNS) <= set(kn.schema.names)
    assert summary.rows_written == {"ME": 1, "KE": 2, "KN": 0}


def test_fetch_month_is_all_or_nothing(tmp_path):
    _case_studies(tmp_path, montenegro=("ME", "MNE"), kenya=("KE", "KEN"))

    def broken():
        yield next(_month_batches())
        raise RuntimeError("connection reset")

    with pytest.raises(RuntimeError):
        _fetch(tmp_path, batches=broken())
    assert list((tmp_path / "cache").glob("*")) == []


def test_fetch_month_keeps_existing_files(tmp_path):
    _case_studies(tmp_path, montenegro=("ME", "MNE"), kenya=("KE", "KEN"))
    cache = tmp_path / "cache"
    cache.mkdir()
    existing = cache / "giga_KE_october2026.parquet"
    existing.write_bytes(b"keep me")
    _fetch(tmp_path, batches=_month_batches())
    assert existing.read_bytes() == b"keep me"
    assert (cache / "giga_ME_october2026.parquet").is_file()


def test_fetch_month_writes_summary_json(tmp_path):
    _case_studies(tmp_path, kenya=("KE", "KEN"))
    _fetch(tmp_path, batches=_month_batches())
    side = json.loads((tmp_path / "cache" / "giga_assign_october2026.json").read_text())
    assert side["rows_written"] == {"KE": 2}
    assert side["unassigned_iso3"] == {"MNE": 1}
    assert side["ambiguous"] == {} and side["unfiled"] == {}


# ── cold start ──────────────────────────────────────────────────────────────
from giga_traceroute.config import CaseStudyConfig  # noqa: E402


def _kenya_config(tmp_path, parquet_name, **period_extra):
    d = tmp_path / "case_studies" / "kenya"
    d.mkdir(parents=True)
    extra = "".join(f"\n    {k}: {v}" for k, v in period_extra.items())
    (d / "config.yaml").write_text(f"""
country_code: "KE"
country_name: "Kenya"
school_ip_lists:
  - label: "all"
    source: "bigquery"
    iso3_code: "KEN"
data_periods:
  - label: "October 2026"
    parquet: "{tmp_path / 'cache' / parquet_name}"
    school_ips: "all"
    source: "giga_meter"
    date_start: "2026-10-01"
    date_end: "2026-10-31"{extra}
""")
    cfg = CaseStudyConfig.from_yaml(str(d / "config.yaml"))
    return cfg, cfg.data_periods[0]


def test_cold_start_fetches_the_whole_month_once(tmp_path, monkeypatch):
    cfg, period = _kenya_config(tmp_path, "giga_KE_october2026.parquet")
    calls = []

    def fake_fetch_month(date_start, date_end, slug, out_dir, **kw):
        calls.append((date_start, date_end, slug, Path(out_dir), kw))
        pd.DataFrame({"client_ip": ["2.2.2.2"], "id": ["b"],
                      "partition_date": pd.to_datetime(["2026-10-02"]).date}
                     ).to_parquet(Path(out_dir) / f"giga_KE_{slug}.parquet")

    monkeypatch.setattr(assign, "fetch_month", fake_fetch_month)
    df = cfg.load_period_data(period)
    assert list(df["id"]) == ["b"]
    assert len(calls) == 1
    start, end, slug, out_dir, kw = calls[0]
    assert (start, end, slug, out_dir) == ("2026-10-01", "2026-10-31", "october2026",
                                          tmp_path / "cache")
    assert kw.get("overwrite", False) is False
    assert kw["countries"]["KEN"] == "KE"          # own country always written


def test_cold_start_rejects_unconventional_parquet_name(tmp_path, monkeypatch):
    cfg, period = _kenya_config(tmp_path, "foo.parquet")
    monkeypatch.setattr(assign, "fetch_month",
                        lambda *a, **k: pytest.fail("must not fetch"))
    with pytest.raises(ValueError, match="foo.parquet"):
        cfg.load_period_data(period)


def test_fetch_month_countries_override(tmp_path):
    summary = _fetch(tmp_path, batches=_month_batches(), countries={"KEN": "KE"})
    assert summary.rows_written == {"KE": 2}


def test_cold_start_without_dates_refuses(tmp_path, monkeypatch):
    cfg, period = _kenya_config(tmp_path, "giga_KE_october2026.parquet")
    period.date_start = None
    monkeypatch.setattr(assign, "fetch_month",
                        lambda *a, **k: pytest.fail("must not fetch"))
    with pytest.raises(ValueError, match="date_start"):
        cfg.load_period_data(period)


def test_fetch_month_cli_passes_its_arguments(tmp_path, monkeypatch):
    from scripts import fetch_month as cli
    seen = {}
    monkeypatch.setattr(assign, "fetch_month",
                        lambda *a, **k: seen.update(args=a, kw=k)
                        or assign.MonthSummary({"KE": 3}, assign.RouteCounts(), 1.46))
    rc = cli.main(["--start", "2026-10-01", "--end", "2026-10-31",
                   "--slug", "october2026", "--out-dir", str(tmp_path), "--overwrite"])
    assert rc == 0
    assert seen["args"] == ("2026-10-01", "2026-10-31", "october2026", tmp_path)
    assert seen["kw"]["overwrite"] is True


# ── review fixes ────────────────────────────────────────────────────────────

def test_drop_counts_travel_inside_each_country_file(tmp_path):
    """CI matrix jobs pull parquets only; the counts must be in the parquet."""
    _case_studies(tmp_path, montenegro=("ME", "MNE"), kenya=("KE", "KEN"))
    reg = _reg(("1.1.1.1", "MNE", "2026-07"), ("2.2.2.2", "KEN", "2026-07"),
               ("4.4.4.4", "UZB", "2026-09"), ("4.4.4.4", "KAZ", "2026-09"),
               ("5.5.5.5", "MEX", "2026-09"))
    batch = pa.RecordBatch.from_pydict({
        "id": ["a", "b", "d", "e"], "client_ip": ["1.1.1.1", "2.2.2.2", "4.4.4.4", "5.5.5.5"],
        "src_country": ["HR", "KE", "ME", "ME"]})
    assign.fetch_month("2026-10-01", "2026-10-31", "october2026", tmp_path / "cache",
                       root=tmp_path, registry_rows=reg, batches=iter([batch]))
    meta = assign.drop_counts(tmp_path / "cache" / "giga_ME_october2026.parquet")
    assert meta == {"ambiguous": 1, "unassigned": 1}
    assert assign.drop_counts(tmp_path / "cache" / "giga_KE_october2026.parquet") == {
        "ambiguous": 0, "unassigned": 0}


def test_unassigned_drops_are_counted_by_geolocated_country():
    out, counts = _route()
    assert counts.unassigned_by_geo == {"MX": 1}


def test_flag_counts_reads_drop_counts_from_the_parquet(tmp_path):
    _case_studies(tmp_path, montenegro=("ME", "MNE"))
    reg = _reg(("1.1.1.1", "MNE", "2026-07"), ("4.4.4.4", "UZB", "2026-09"),
               ("4.4.4.4", "KAZ", "2026-09"))
    batch = pa.RecordBatch.from_pydict({
        "id": ["a", "d"], "client_ip": ["1.1.1.1", "4.4.4.4"], "src_country": ["HR", "ME"]})
    assign.fetch_month("2026-10-01", "2026-10-31", "october2026", tmp_path / "cache",
                       root=tmp_path, registry_rows=reg, batches=iter([batch]))
    path = tmp_path / "cache" / "giga_ME_october2026.parquet"
    schools = pd.read_parquet(path)
    got = assign.flag_counts(schools, "ME", path)
    assert got["n_ambiguous"] == 1 and got["n_unassigned"] == 0


def test_client_ip_is_stored_canonical():
    out, _ = _route()
    ke = out["KE"].to_pydict()
    assert ke["client_ip"][ke["id"].index("h")] == "2001:db8::1"


def test_refresh_period_refuses_an_old_rule_parquet(tmp_path, monkeypatch):
    cfg, period = _kenya_config(tmp_path, "giga_KE_october2026.parquet")
    (tmp_path / "cache").mkdir()
    pd.DataFrame({"client_ip": ["2.2.2.2"], "id": ["b"]}).to_parquet(
        tmp_path / "cache" / "giga_KE_october2026.parquet")      # no registry columns
    monkeypatch.setenv("GIGA_REQUIRE_REGISTRY_PERIOD", "October 2026")
    with pytest.raises(RuntimeError, match="registry"):
        cfg.load_period_data(period)


def test_other_periods_may_still_be_old_rule(tmp_path, monkeypatch):
    cfg, period = _kenya_config(tmp_path, "giga_KE_october2026.parquet")
    (tmp_path / "cache").mkdir()
    pd.DataFrame({"client_ip": ["2.2.2.2"], "id": ["b"]}).to_parquet(
        tmp_path / "cache" / "giga_KE_october2026.parquet")
    monkeypatch.setenv("GIGA_REQUIRE_REGISTRY_PERIOD", "November 2026")
    assert len(cfg.load_period_data(period)) == 1


def test_pycountry_is_a_core_dependency():
    """configured_countries imports it on every cold start, not just the webapp."""
    import tomllib
    deps = tomllib.loads(Path("pyproject.toml").read_text())["project"]["dependencies"]
    assert any(d.split(">")[0].split("=")[0].strip() == "pycountry" for d in deps)
