"""Location flags and IPv6 counts reach the results and the report."""
import json
from types import SimpleNamespace

import pandas as pd

from giga_traceroute import assign
from giga_traceroute.report import _overview

CFG = SimpleNamespace(country_name="Montenegro", country_code="ME")


def _schools():
    return pd.DataFrame({
        "client_ip": ["1.1.1.1", "1.1.1.2", "2001:db8::1", "3.3.3.3"],
        "geo_country": ["HR", "HR", "ME", "AL"],
        "flag_geo_elsewhere": [True, True, False, True],
        "flag_multi_listed": [False, True, False, False],
        "ip_version": [4, 4, 6, 4],
    })


def _with_drops(tmp_path, drops):
    import pyarrow as pa
    import pyarrow.parquet as pq
    path = tmp_path / "giga_ME_october2026.parquet"
    table = pa.Table.from_pandas(_schools())
    if drops is not None:
        table = table.replace_schema_metadata(
            {**(table.schema.metadata or {}), assign.DROP_COUNTS_KEY: json.dumps(drops)})
    pq.write_table(table, path)
    return path


def test_flag_counts_from_school_rows(tmp_path):
    path = _with_drops(tmp_path, {"ambiguous": 7, "unassigned": 2})
    got = assign.flag_counts(_schools(), "ME", path)
    assert got == {"n_geo_elsewhere": 3, "geo_elsewhere_top": [("HR", 2), ("AL", 1)],
                   "n_multi_listed": 1, "n_ipv6": 1, "n_ambiguous": 7, "n_unassigned": 2}


def test_flag_counts_on_an_old_parquet_is_empty(tmp_path):
    old = pd.DataFrame({"client_ip": ["1.1.1.1"]})
    assert assign.flag_counts(old, "ME", tmp_path / "missing.parquet") == {}


def test_flag_counts_without_drop_metadata_has_no_drop_counts(tmp_path):
    got = assign.flag_counts(_schools(), "ME", _with_drops(tmp_path, None))
    assert got["n_ambiguous"] is None and got["n_unassigned"] is None


def _results(**flags):
    base = {"n_schools": 12_241, "n_total": 20_000, "n_school_ips": 900,
            "date_range": ("2026-10-01", "2026-10-31")}
    return {"October 2026": {**base, **flags}}


def test_overview_shows_flag_rows_only_when_nonzero():
    text = _overview(CFG, _results(n_geo_elsewhere=661, geo_elsewhere_top=[("HR", 661)],
                                   n_multi_listed=0, n_ipv6=40, n_ambiguous=0))
    assert "…over IPv6" in text and "…from schools geolocated abroad" in text
    assert "listed by several countries" not in text


def test_geo_elsewhere_sentence_names_countries():
    text = _overview(CFG, _results(n_geo_elsewhere=661, geo_elsewhere_top=[("HR", 661)],
                                   n_multi_listed=0, n_ipv6=0, n_ambiguous=3))
    assert "661 school tests (5.4%)" in text and "HR 661" in text
    assert "Montenegro" in text
    assert "3 tests geolocated here were dropped" in text


def test_old_results_without_flag_keys_render_unchanged():
    text = _overview(CFG, _results())
    assert "IPv6" not in text and "geolocat" not in text


def test_unassigned_drop_sentence():
    text = _overview(CFG, _results(n_geo_elsewhere=0, n_ipv6=0, n_multi_listed=0,
                                   n_ambiguous=0, n_unassigned=5))
    assert "5 tests geolocated here were dropped" in text
    assert "no case study" in text


def test_flag_counts_non_giga_client(tmp_path):
    s = _schools().assign(client_name=["giga-meter", "ist", None, "giga-meter"])
    got = assign.flag_counts(s, "ME", tmp_path / "missing.parquet")
    assert got["n_non_giga_client"] == 2


def test_overview_shows_non_giga_row():
    text = _overview(CFG, _results(n_geo_elsewhere=0, n_ipv6=0, n_multi_listed=0,
                                   n_non_giga_client=37))
    assert "…not run by the Giga Meter app" in text and "37" in text
