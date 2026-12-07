"""Tests for filling hermes_union.giga_school_ips from the GIGA Meter API."""

import datetime as dt

import pandas as pd

from scripts.fill_giga_school_ips import (build_rows, ip_version, month_window,
                                          write_script)


def test_month_window_covers_the_whole_month():
    assert month_window("2026-09") == (dt.date(2026, 9, 1), dt.date(2026, 9, 30))
    assert month_window("2024-02") == (dt.date(2024, 2, 1), dt.date(2024, 2, 29))


def test_ip_version_rejects_non_addresses():
    assert ip_version("192.0.2.1") == 4
    assert ip_version("2001:db8::1") == 6
    assert ip_version("") is None
    assert ip_version(None) is None
    assert ip_version("not-an-ip") is None


def test_build_rows_is_the_union_and_records_which_side_saw_each_ip():
    api = pd.DataFrame({"uuid": ["u1", "u2", "u3"],
                        "ip_address": ["192.0.2.1", "192.0.2.9", None]})
    mlab = pd.DataFrame({"id": ["u1", "u2"],
                         "src": ["192.0.2.1", "192.0.2.10"],
                         "src_asn": [64500, 64500]})
    rows = build_rows(api, mlab, "KEN").set_index("ip_address")
    assert rows.loc["192.0.2.1", "source"] == "both"
    assert rows.loc["192.0.2.9", "source"] == "api"
    assert rows.loc["192.0.2.10", "source"] == "mlab"
    assert len(rows) == 3                      # the None IP is dropped
    assert set(rows["iso3_code"]) == {"KEN"}


def test_build_rows_takes_asn_from_mlab_only():
    api = pd.DataFrame({"uuid": ["u1"], "ip_address": ["192.0.2.9"]})
    mlab = pd.DataFrame({"id": ["u2"], "src": ["192.0.2.1"], "src_asn": [64500]})
    rows = build_rows(api, mlab, "KEN").set_index("ip_address")
    assert rows.loc["192.0.2.1", "asn"] == 64500
    assert pd.isna(rows.loc["192.0.2.9", "asn"])


def test_build_rows_normalises_and_dedups_addresses():
    api = pd.DataFrame({"uuid": ["a", "b"],
                        "ip_address": ["2001:DB8::1", " 2001:db8:0:0::1 "]})
    rows = build_rows(api, pd.DataFrame(columns=["id", "src", "src_asn"]), "MNG")
    assert rows["ip_address"].tolist() == ["2001:db8::1"]
    assert rows["ip_version"].tolist() == [6]


def test_build_rows_handles_empty_inputs():
    rows = build_rows(pd.DataFrame(), pd.DataFrame(), "BEN")
    assert rows.empty
    assert list(rows.columns) == ["ip_address", "iso3_code", "ip_version", "asn", "source"]


def test_write_deletes_only_the_month_and_countries_being_written():
    sql = " ".join(write_script().split())
    assert "BEGIN TRANSACTION" in sql and "COMMIT TRANSACTION" in sql
    delete = sql[sql.index("DELETE"):sql.index("INSERT")]
    assert "month_start = @month" in delete
    assert "iso3_code IN UNNEST(@iso3s)" in delete
    assert "NULLIF(@asn_by_row[OFFSET(i)], -1)" in sql


def test_uuid_chunks_cover_every_uuid_once_within_the_size():
    uuids = [f"u{i}" for i in range(120_001)]
    from scripts.fill_giga_school_ips import uuid_chunks
    chunks = uuid_chunks(uuids, size=50_000)
    assert [len(c) for c in chunks] == [50_000, 50_000, 20_001]
    assert [u for c in chunks for u in c] == uuids
    assert uuid_chunks([]) == []


def test_append_window_is_whole_days_ending_yesterday():
    from scripts.fill_giga_school_ips import append_window
    assert append_window(dt.date(2026, 10, 20), 3) == (dt.date(2026, 10, 17),
                                                       dt.date(2026, 10, 19))


def test_append_rows_files_each_test_under_its_own_month():
    from scripts.fill_giga_school_ips import append_rows
    api = pd.DataFrame({
        "uuid": ["a", "b", "c", "d", "e"],
        "ip_address": ["192.0.2.1", "192.0.2.1", "192.0.2.1", "not-ip", None],
        "timestamp": ["2026-09-30T23:10:00.000Z", "2026-10-01T00:05:00.000Z",
                      "2026-10-01T09:00:00.000Z", "2026-10-01T09:00:00.000Z",
                      "2026-10-01T09:00:00.000Z"]})
    rows = append_rows(api, "UZB")
    assert rows[["ip_address", "month_start"]].values.tolist() == [
        ["192.0.2.1", dt.date(2026, 9, 1)], ["192.0.2.1", dt.date(2026, 10, 1)]]
    assert set(rows["iso3_code"]) == {"UZB"} and set(rows["ip_version"]) == {4}


def test_append_rows_handles_a_key_without_addresses():
    from scripts.fill_giga_school_ips import append_rows
    assert append_rows(pd.DataFrame({"uuid": ["a"], "timestamp": ["2026-10-01"]}),
                       "KEN").empty


def test_append_only_inserts_and_never_deletes():
    from scripts.fill_giga_school_ips import append_script
    sql = append_script()
    assert "WHEN NOT MATCHED THEN" in sql and "INSERT" in sql
    assert "DELETE" not in sql and "UPDATE" not in sql and "WHEN MATCHED" not in sql
    assert "t.month_start = s.m" in sql and "t.iso3_code = s.iso3" in sql


def test_append_refuses_a_key_that_returns_no_addresses(monkeypatch, capsys):
    from giga_traceroute import giga_api
    from scripts import fill_giga_school_ips as fill
    monkeypatch.setattr(giga_api, "fetch_measurement_ips", lambda *a, **k: pd.DataFrame(
        {"uuid": ["a"], "ip_address": [None], "timestamp": ["2026-10-01T00:00:00Z"]}))
    monkeypatch.setattr(fill, "append_write", lambda rows: (_ for _ in ()).throw(
        AssertionError("must not write")))
    assert fill.run_append(["KEN"], dt.date(2026, 10, 1), dt.date(2026, 10, 1), True) == 3
    assert "GIGA_APPS" in capsys.readouterr().err


def _fake_fetch(unauthorized: set[str]):
    """fetch_measurement_ips that refuses ``unauthorized`` the way GIGA does."""
    from giga_traceroute import giga_api

    def fetch(iso3, *a, **k):
        if iso3 in unauthorized:
            raise giga_api.CountryNotAuthorized(f"{iso3}: not authorized to access")
        return pd.DataFrame({"uuid": [iso3], "ip_address": [f"10.0.0.{len(iso3)}"],
                             "timestamp": ["2026-11-28T00:00:00Z"]})
    return fetch


def test_append_skips_a_country_the_key_is_not_authorized_for(monkeypatch, capsys):
    # 2026-12-01: GIGA added Djibouti; the key is not scoped to it, and one
    # country's 400 stopped the append for every country after it.
    from giga_traceroute import giga_api
    from scripts import fill_giga_school_ips as fill
    monkeypatch.setattr(giga_api, "fetch_measurement_ips", _fake_fetch({"DJI"}))
    written = []
    monkeypatch.setattr(fill, "append_write", lambda rows: written.append(rows) or len(rows))
    assert fill.run_append(["ALB", "DJI", "FJI"], dt.date(2026, 11, 28),
                           dt.date(2026, 11, 30), True) == 0
    assert sorted(written[0]["iso3_code"]) == ["ALB", "FJI"]
    assert "DJI" in capsys.readouterr().err


def test_append_fails_when_the_key_is_authorized_for_no_country(monkeypatch):
    from giga_traceroute import giga_api
    from scripts import fill_giga_school_ips as fill
    monkeypatch.setattr(giga_api, "fetch_measurement_ips", _fake_fetch({"ALB", "DJI"}))
    monkeypatch.setattr(fill, "append_write", lambda rows: (_ for _ in ()).throw(
        AssertionError("must not write")))
    assert fill.run_append(["ALB", "DJI"], dt.date(2026, 11, 28),
                           dt.date(2026, 11, 30), True) == 4


def test_month_fill_skips_an_unauthorized_country(monkeypatch):
    # Skipped, not written: run_month's DELETE is scoped to the countries in
    # the rows, so the skipped country's existing rows are left alone.
    from giga_traceroute import giga_api
    from scripts import fill_giga_school_ips as fill
    monkeypatch.setattr(giga_api, "fetch_measurement_ips", _fake_fetch({"DJI"}))
    monkeypatch.setattr(fill, "mlab_srcs", lambda *a: pd.DataFrame(
        {"id": pd.Series(dtype=str), "src": pd.Series(dtype=str),
         "src_asn": pd.Series(dtype="Int64")}))
    rows = fill.compute_rows("2026-11", ["ALB", "DJI"])
    assert set(rows["iso3_code"]) == {"ALB"}
