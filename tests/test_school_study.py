"""Tests for the school-level study: the UUID join, the gate, and coercion.

No network. The API client is exercised through its pure helpers and through a
stubbed registry snapshot, so these run offline and without a key.
"""
from __future__ import annotations

import os

import pandas as pd
import pytest

from giga_traceroute import giga_api
from giga_traceroute.analysis import school_study
from giga_traceroute.result_keys import NON_PERIOD_KEYS, period_keys


# ── field coercion ────────────────────────────────────────────────────────

def test_asn_text_passes_through_plain_string():
    assert giga_api._asn_text("AS17882") == "AS17882"


def test_asn_text_unwraps_ipinfo_object():
    """A minority of records carry the raw ipinfo ASN object, not a string."""
    raw = {"asn": "AS55805", "name": "MobiCom Corporation", "type": "isp",
           "route": "202.126.88.0/22", "domain": "mobicom.mn"}
    assert giga_api._asn_text(raw) == "AS55805"


def test_asn_text_handles_none():
    assert giga_api._asn_text(None) is None


def test_text_json_encodes_other_containers():
    assert giga_api._text({"b": 1, "a": 2}) == '{"a":2,"b":1}'


def test_num_rejects_non_numeric():
    assert giga_api._num("not-a-number") is None
    assert giga_api._num(None) is None
    assert giga_api._num("12.5") == 12.5


def test_flatten_measurement_drops_nothing_needed_for_the_join():
    rec = {
        "UUID": "ndt-virtual-x_1_2", "giga_id_school": "abc",
        "Timestamp": "2026-07-01T00:00:00.000Z", "country_code": "MN",
        "ClientInfo": {"ASN": "AS1", "ISP": "Example", "Latitude": 1.5},
        "ServerInfo": {"URL": "mlab1-uln01.example.org", "City": "Ulan Bator"},
        "Download": 100.0, "Latency": 12,
    }
    flat = giga_api._flatten_measurement(rec)
    assert flat["uuid"] == "ndt-virtual-x_1_2"
    assert flat["giga_id_school"] == "abc"
    assert flat["client_asn"] == "AS1"
    assert flat["client_lat"] == 1.5
    assert flat["api_latency_ms"] == 12.0


def test_flatten_measurement_survives_non_dict_clientinfo():
    flat = giga_api._flatten_measurement(
        {"UUID": "u", "ClientInfo": "unexpected", "ServerInfo": None})
    assert flat["uuid"] == "u"
    assert flat["client_asn"] is None


def test_pii_fields_are_stripped():
    rec = {"UUID": "u", "windows_username": "owner", "mac_address": "aa",
           "user_id": "uid", "installed_path": "C:\\x", "giga_id_school": "s"}
    out = giga_api._strip_pii(rec)
    assert out == {"UUID": "u", "giga_id_school": "s"}


# ── the join ──────────────────────────────────────────────────────────────

def _traceroutes():
    return pd.DataFrame({
        "id": ["u1", "u2", "u3", "u4"],
        "client_ip": ["10.0.0.1", "10.0.0.1", "10.0.0.2", "10.0.0.3"],
        "ndt_rtt": [10.0, 20.0, 30.0, 40.0],
    })


def _registry():
    return pd.DataFrame({
        "uuid": ["u1", "u2", "u3", "u9"],
        "giga_id_school": ["schoolA", "schoolB", "schoolA", "schoolC"],
        "trigger": ["daily"] * 4,
    })


def test_attribute_joins_on_uuid_not_ip():
    m = school_study.attribute(_traceroutes(), _registry())
    assert len(m) == 3                       # u4 has no API record
    assert set(m["id"]) == {"u1", "u2", "u3"}
    assert dict(zip(m["id"], m["giga_id_school"])) == {
        "u1": "schoolA", "u2": "schoolB", "u3": "schoolA"}


def test_attribute_captures_shared_ip_and_roaming_school():
    """One IP carrying two schools, and one school on two IPs — both at once."""
    m = school_study.attribute(_traceroutes(), _registry())
    pairs = m[["client_ip", "giga_id_school"]].drop_duplicates()
    schools_per_ip = pairs.groupby("client_ip")["giga_id_school"].nunique()
    ips_per_school = pairs.groupby("giga_id_school")["client_ip"].nunique()
    assert schools_per_ip["10.0.0.1"] == 2   # shared address
    assert ips_per_school["schoolA"] == 2    # roaming school
    # 2 IPs would be reported as 2 "schools" by IP-keying; there are 2 schools
    # but not the same two — this is the distortion the study reports.
    assert len(pairs) == 3


def test_attribute_is_empty_when_no_uuid_overlaps():
    reg = _registry().assign(uuid=["z1", "z2", "z3", "z4"])
    assert school_study.attribute(_traceroutes(), reg).empty


def test_attribute_ignores_duplicate_registry_rows():
    reg = pd.concat([_registry(), _registry()], ignore_index=True)
    m = school_study.attribute(_traceroutes(), reg)
    assert len(m) == 3


# ── added analysis: correlation and variance decomposition ────────────────

def test_spearman_returns_none_below_ten_schools():
    s = pd.Series(range(5), dtype=float)
    assert school_study._spearman(s, s) is None


def test_spearman_detects_a_monotonic_relationship():
    x = pd.Series(range(30), dtype=float)
    y = x ** 2                                   # monotonic but not linear
    out = school_study._spearman(x, y)
    assert out["rho"] == pytest.approx(1.0)
    assert out["n"] == 30


def test_spearman_returns_none_for_a_constant_series():
    x = pd.Series(range(30), dtype=float)
    assert school_study._spearman(x, pd.Series([1.0] * 30)) is None


def test_spearman_ignores_rows_with_missing_values():
    x = pd.Series(list(range(20)) + [None] * 5, dtype=float)
    y = pd.Series(list(range(20)) + [None] * 5, dtype=float)
    assert school_study._spearman(x, y)["n"] == 20


def test_variance_decomposition_all_between_when_isps_are_homogeneous():
    """Schools identical within each ISP, different across: eta^2 -> 1."""
    per = pd.DataFrame({
        "src_asn": [1] * 5 + [2] * 5,
        "median_rtt": [10.0] * 5 + [100.0] * 5,
    })
    out = school_study._variance_decomposition(per)
    assert out["eta_squared"] == pytest.approx(1.0)
    assert out["n_asns"] == 2 and out["n_schools"] == 10


def test_variance_decomposition_near_zero_when_isps_are_indistinguishable():
    per = pd.DataFrame({
        "src_asn": [1, 2] * 10,
        "median_rtt": [10.0, 10.0, 50.0, 50.0] * 5,
    })
    out = school_study._variance_decomposition(per)
    assert out["eta_squared"] == pytest.approx(0.0, abs=1e-9)


def test_variance_decomposition_skips_isps_with_under_three_schools():
    per = pd.DataFrame({
        "src_asn": [1] * 9 + [2],           # AS2 has a single school
        "median_rtt": [10.0] * 9 + [999.0],
    })
    # Only AS1 survives the >=3 filter, leaving one group -> undecidable.
    assert school_study._variance_decomposition(per) is None


def test_variance_decomposition_returns_none_when_all_rtt_identical():
    per = pd.DataFrame({"src_asn": [1] * 5 + [2] * 5, "median_rtt": [20.0] * 10})
    assert school_study._variance_decomposition(per) is None


# ── offline guard ─────────────────────────────────────────────────────────

def test_offline_flag_parsing(monkeypatch):
    monkeypatch.delenv("GIGA_REGISTRY_OFFLINE", raising=False)
    assert giga_api.offline() is False
    for val in ("1", "true", "YES", "on"):
        monkeypatch.setenv("GIGA_REGISTRY_OFFLINE", val)
        assert giga_api.offline() is True
    monkeypatch.setenv("GIGA_REGISTRY_OFFLINE", "0")
    assert giga_api.offline() is False


def test_offline_blocks_fetch_when_no_snapshot(monkeypatch, tmp_path):
    """A missing snapshot must not trigger an API call during a corpus run."""
    monkeypatch.setenv("GIGA_REGISTRY_OFFLINE", "1")
    monkeypatch.setattr(giga_api, "available", lambda: True)

    def explode(*a, **k):
        raise AssertionError("offline mode must never call the API")

    monkeypatch.setattr(giga_api, "_get", explode)
    out = giga_api.fetch_or_load_registry(
        "UZ", "July 2026", "2026-07-01", "2026-07-31", cache_dir=str(tmp_path))
    assert out is None


def test_offline_still_reads_an_existing_snapshot(monkeypatch, tmp_path):
    monkeypatch.setenv("GIGA_REGISTRY_OFFLINE", "1")
    path = giga_api.snapshot_path("MN", "July 2026", str(tmp_path))
    path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({"uuid": ["u1"], "giga_id_school": ["s"]}).to_parquet(path)
    out = giga_api.fetch_or_load_registry(
        "MN", "July 2026", "2026-07-01", "2026-07-31", cache_dir=str(tmp_path))
    assert list(out["uuid"]) == ["u1"]


# ── graceful absence ──────────────────────────────────────────────────────

def test_fetch_or_load_registry_returns_none_without_key(monkeypatch, tmp_path):
    monkeypatch.setattr(giga_api, "available", lambda: False)
    out = giga_api.fetch_or_load_registry(
        "MN", "July 2026", "2026-07-01", "2026-07-31",
        cache_dir=str(tmp_path))
    assert out is None


def test_fetch_or_load_registry_returns_none_without_dates(monkeypatch, tmp_path):
    monkeypatch.setattr(giga_api, "available", lambda: True)
    out = giga_api.fetch_or_load_registry(
        "MN", "July 2026", None, None, cache_dir=str(tmp_path))
    assert out is None


def test_fetch_or_load_registry_prefers_cache(monkeypatch, tmp_path):
    """A cached snapshot is read without the API being touched at all."""
    path = giga_api.snapshot_path("MN", "July 2026", str(tmp_path))
    path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({"uuid": ["u1"], "giga_id_school": ["s"]}).to_parquet(path)

    def explode(*a, **k):
        raise AssertionError("API must not be called when a snapshot exists")

    monkeypatch.setattr(giga_api, "_get", explode)
    out = giga_api.fetch_or_load_registry(
        "MN", "July 2026", "2026-07-01", "2026-07-31", cache_dir=str(tmp_path))
    assert list(out["uuid"]) == ["u1"]


def test_run_returns_empty_dict_when_registry_missing(monkeypatch):
    monkeypatch.setattr(school_study, "load_registry", lambda *a, **k: None)
    assert school_study.run(object(), _traceroutes(), "July 2026") == {}


def test_snapshot_path_slugifies_period_label():
    p = giga_api.snapshot_path("MN", "May 2026 (1-15)", "cache")
    assert p.name == "giga_api_MN_may_2026_1-15.parquet"


# ── publication gate: unset must mean hidden ──────────────────────────────

@pytest.fixture
def clean_flag(monkeypatch):
    monkeypatch.delenv("GIGA_EXCLUDE_SCHOOLS", raising=False)
    return monkeypatch


def _fake_results():
    return {"July 2026": {"school_study": {
        "match_rate": 0.75, "n_matched": 10, "n_traceroutes": 13,
        "n_schools_seen": 5, "n_schools_registered": 9,
        "cardinality": {"n_ips": 12, "n_schools": 5, "ip_inflation": 2.4,
                        "n_shared_ips": 3, "frac_shared_ips": 0.25,
                        "max_schools_per_ip": 2, "n_roaming_schools": 3,
                        "frac_roaming_schools": 0.6, "max_ips_per_school": 4},
        "per_school": None, "asn_spread": []}}}


def test_report_section_hidden_when_flag_unset(clean_flag):
    from giga_traceroute import report
    assert report._school_study(None, _fake_results()) == ""


def test_report_section_shown_only_when_explicitly_disabled(clean_flag):
    from giga_traceroute import report
    clean_flag.setenv("GIGA_EXCLUDE_SCHOOLS", "0")
    out = report._school_study(None, _fake_results())
    assert "School-Level Study" in out
    assert "2.40\\times" in out          # inflation stated, inside math delimiters


@pytest.mark.parametrize("val", ["1", "true", "yes", "on"])
def test_report_section_hidden_when_flag_set(clean_flag, val):
    from giga_traceroute import report
    clean_flag.setenv("GIGA_EXCLUDE_SCHOOLS", val)
    assert report._school_study(None, _fake_results()) == ""


def test_catalog_gate_matches_report_gate(clean_flag):
    from webapp import catalog
    assert catalog.schools_enabled() is False        # unset -> hidden
    clean_flag.setenv("GIGA_EXCLUDE_SCHOOLS", "0")
    assert catalog.schools_enabled() is True


def test_catalog_hides_school_plots_when_gated(clean_flag, tmp_path):
    from webapp import catalog
    d = tmp_path / catalog.PLOTS_DIR / "mn" / "july_2026"
    (d / "school_study").mkdir(parents=True)
    (d / "school_study" / "ips_per_school.json").write_text("{}")
    (d / "ixp_crossing").mkdir(parents=True)
    (d / "ixp_crossing" / "ixp.json").write_text("{}")

    hidden = catalog.period_analyses(tmp_path, "mn", "july_2026")
    assert "school_study" not in hidden
    assert "ixp_crossing" in hidden

    clean_flag.setenv("GIGA_EXCLUDE_SCHOOLS", "0")
    shown = catalog.period_analyses(tmp_path, "mn", "july_2026")
    assert "school_study" in shown


# ── result-key plumbing ───────────────────────────────────────────────────

def test_cross_period_key_is_not_treated_as_a_period():
    results = {"June 2026": {}, "July 2026": {},
               "transit_concentration": {}, "school_study_temporal": {}}
    assert period_keys(results) == ["June 2026", "July 2026"]
    assert "school_study_temporal" in NON_PERIOD_KEYS


def test_report_ignores_cross_period_keys_when_listing_periods():
    from giga_traceroute import report

    class Cfg:
        country_name, country_code = "Mongolia", "MN"

    results = {"July 2026": {"n_total": 1, "n_schools": 1, "n_school_ips": 1,
                             "date_range": ("2026-07-01", "2026-07-31"),
                             "n_days": 31, "dst_sites": {}, "src_asns": {},
                             "src_asn_names": {}, "src_asn_ips": {}},
               "school_study_temporal": {"n_recurring_schools": 5}}
    header = report._header(Cfg(), results)
    assert "July 2026" in header
    assert "school_study_temporal" not in header


# ── cardinality direction: the ratio can go either way ────────────────────

@pytest.mark.parametrize("n_ips,n_schools,expected", [
    (799, 312, "inflates"),        # Mongolia: roaming dominates
    (44, 48, "understates"),       # Malawi: sharing dominates
    (100, 100, "roughly matches"),
])
def test_cardinality_direction(n_ips, n_schools, expected, clean_flag):
    """Malawi genuinely has fewer IPs than schools; the prose must not
    call that an 'inflation'."""
    from giga_traceroute import report
    clean_flag.setenv("GIGA_EXCLUDE_SCHOOLS", "0")
    res = _fake_results()
    res["July 2026"]["school_study"]["cardinality"].update(
        n_ips=n_ips, n_schools=n_schools,
        ip_inflation=n_ips / n_schools, direction=expected)
    out = report._school_study(None, res)
    assert f"{n_ips} client IPs carry {n_schools} schools" in out
    if expected == "inflates":
        assert "overstates the school count" in out
    elif expected == "understates":
        assert "*understates* the school count" in out
    else:
        assert "coincidence" in out


# ── labels use operator names, not bare ASNs ──────────────────────────────

def test_asn_label_prefers_the_operator_name():
    assert school_study._asn_label(55805, {55805: "MobiCom Corporation"}) == \
        "MobiCom Corporation"


def test_asn_label_falls_back_to_the_number_when_unnamed():
    assert school_study._asn_label(55805, {}) == "AS55805"
    assert school_study._asn_label(55805, {55805: "?"}) == "AS55805"
    assert school_study._asn_label(55805, {55805: "  "}) == "AS55805"


def test_asn_label_truncates_long_names():
    long = "The first E-commerce and TriplePlay Service ISP in Mongolia."
    out = school_study._asn_label(17882, {17882: long}, width=30)
    assert len(out) == 30 and out.endswith("…")


def test_asn_label_handles_missing_asn():
    assert school_study._asn_label(float("nan"), {}) == "Unknown ASN"


def test_ixp_table_names_the_exchanges(clean_flag):
    """'24% cross an IXP' is not actionable; the report must say which."""
    from giga_traceroute import report
    clean_flag.setenv("GIGA_EXCLUDE_SCHOOLS", "0")
    res = _fake_results()
    res["July 2026"]["school_study"].update(
        n_distinct_ixps=2, n_ixp_tests=594,
        ixp_breakdown=[
            {"ixp": "MIX_MNDC", "n_tests": 531, "frac_of_ixp_tests": 0.89,
             "frac_of_all_tests": 0.181, "n_schools": 112,
             "top_asns": [{"asn": 55805, "name": "MobiCom Corporation", "n_tests": 400}]},
            {"ixp": "JPIX_TOKYO", "n_tests": 63, "frac_of_ixp_tests": 0.11,
             "frac_of_all_tests": 0.021, "n_schools": 11,
             "top_asns": [{"asn": 14593, "name": "Space Exploration", "n_tests": 63}]},
        ])
    out = report._school_study(None, res)
    assert "MIX MNDC" in out and "JPIX TOKYO" in out
    assert "MobiCom Corporation" in out
    assert "2 distinct IXPs" in out


def test_report_section_survives_absent_ixp_data(clean_flag):
    """Countries where no path crosses an exchange must still render."""
    from giga_traceroute import report
    clean_flag.setenv("GIGA_EXCLUDE_SCHOOLS", "0")
    res = _fake_results()
    res["July 2026"]["school_study"]["ixp_breakdown"] = []
    out = report._school_study(None, res)
    assert "School-Level Study" in out
    assert "Which exchanges" not in out


# ── serve-time gate: markdown on disk must not out-vote the flag ───────────

def test_gated_section_is_dropped_even_when_baked_into_the_report(clean_flag, tmp_path):
    """The report markdown is written at pipeline time, so a report generated
    with the gate open still carries the section on disk. The viewer must drop
    it, or a public export would republish it regardless of the flag."""
    from webapp import catalog

    sections = [
        {"title": "IXP Crossing Analysis", "body": "keep me"},
        {"title": "School-Level Study", "body": "drop me"},
    ]
    assert catalog.SECTION_TO_ANALYSIS["School-Level Study"] == "school_study"

    # unset -> hidden
    assert catalog._analysis_visible("school_study") is False
    assert catalog._analysis_visible("ixp_crossing") is True

    clean_flag.setenv("GIGA_EXCLUDE_SCHOOLS", "0")
    assert catalog._analysis_visible("school_study") is True


def test_freeze_writes_the_flag_explicitly(monkeypatch, tmp_path):
    """freeze() must write '0', not '', to open a fail-closed gate."""
    import scripts.freeze_site as fs
    seen = {}

    def fake_create_app(root):
        seen["schools"] = os.environ.get("GIGA_EXCLUDE_SCHOOLS")
        seen["security"] = os.environ.get("GIGA_EXCLUDE_SECURITY")
        raise RuntimeError("stop here")

    monkeypatch.setattr(fs, "create_app", fake_create_app)
    for excl, expected in ((True, "1"), (False, "0")):
        with pytest.raises(RuntimeError):
            fs.freeze(tmp_path, tmp_path / "d", exclude_schools=excl)
        assert seen["schools"] == expected
        # security stays excluded regardless of the schools flag
        assert seen["security"] == "1"


# ── Wi-Fi feature extraction ──────────────────────────────────────────────

def _wifi_rec(**over):
    ap = {"id": "u", "ssid": "Dreamschool", "bssid": "aa:bb:cc:dd:ee:ff",
          "iface": "Wi-Fi", "model": "Intel AC 8260", "type": "802.11ac",
          "frequency": 5180, "channel": 36, "txRate": 866,
          "quality": 96, "signalLevel": -52, "security": "WPA2-Personal"}
    ap.update(over)
    return {"UUID": "u1", "wifi_connections": [ap]}


def test_wifi_features_keep_the_radio_fields():
    w = giga_api._wifi_features(_wifi_rec())
    assert w["wifi_present"] is True
    assert w["wifi_phy"] == "802.11ac"
    assert w["wifi_band"] == "5 GHz"
    assert w["wifi_tx_rate_mbps"] == 866.0
    assert w["wifi_signal_dbm"] == -52.0
    assert w["wifi_security"] == "WPA2"


def test_wifi_features_drop_every_identifier():
    w = giga_api._wifi_features(_wifi_rec())
    blob = repr(w)
    for ident in ("Dreamschool", "aa:bb:cc:dd:ee:ff", "Wi-Fi"):
        assert ident not in blob, f"{ident} leaked into the snapshot"
    assert not any(k in w for k in ("ssid", "bssid", "id", "iface"))


def test_wifi_absent_is_flagged_not_dropped():
    assert giga_api._wifi_features({"UUID": "u"}) == {"wifi_present": False}
    assert giga_api._wifi_features({"wifi_connections": []})["wifi_present"] is False
    assert giga_api._wifi_features(
        {"wifi_connections": ["junk"]})["wifi_present"] is False


@pytest.mark.parametrize("mhz,band", [
    (2412, "2.4 GHz"), (2484, "2.4 GHz"), (5180, "5 GHz"), (5745, "5 GHz"),
    (6135, "6 GHz"), (None, None), (1000, None),
])
def test_wifi_band_from_frequency(mhz, band):
    assert giga_api._wifi_band(mhz) == band


@pytest.mark.parametrize("raw,norm", [
    ("WPA2-Personal", "WPA2"), ("WPA3-Personal  (H2E)", "WPA3"),
    ("WPA-Personal", "WPA/WEP (legacy)"), ("WEP", "WPA/WEP (legacy)"),
    ("Open", "Open"), (None, None),
])
def test_wifi_security_normalization(raw, norm):
    assert giga_api._wifi_security(raw) == norm


@pytest.mark.parametrize("ssid,expected", [
    # An ISP's router SSID must not read as the handset brand "itel".
    ("UNITEL-453086", False), ("MITEL-99", False), ("Motown Cafe", False),
    ("Dreamschool", False), ("Univision_2.4G/5G-aaa6", False),
    # Real handsets and tethering, including run-together names.
    ("Galaxy A06 4230", True), ("Jawhlan's iPhone", True),
    ("AndroidHotspot7339", True), ("HUAWEI nova 11ih", True),
    ("itel A70", True), ("HONOR X9c", True), ("Personal Hotspot", True),
])
def test_hotspot_detection_boundaries(ssid, expected):
    w = giga_api._wifi_features(_wifi_rec(ssid=ssid))
    assert w["wifi_hotspot_like"] is expected


def test_variance_decomposition_accepts_other_columns():
    """The Wi-Fi study reuses the helper on band, not ASN."""
    per = pd.DataFrame({
        "band": ["2.4 GHz"] * 6 + ["5 GHz"] * 6,
        "median_throughput": [5.0] * 6 + [50.0] * 6,
    })
    out = school_study._variance_decomposition(per, "band", "median_throughput")
    assert out["eta_squared"] == pytest.approx(1.0)
    assert out["n_groups"] == 2


def test_attribute_can_carry_wifi_columns():
    reg = _registry().assign(wifi_band=["5 GHz"] * 4, wifi_present=[True] * 4)
    m = school_study.attribute(_traceroutes(), reg,
                               extra_cols=["wifi_band", "wifi_present"])
    assert "wifi_band" in m.columns and len(m) == 3


def test_wifi_section_hidden_by_the_schools_gate(clean_flag):
    from giga_traceroute import report
    res = {"July 2026": {"wifi_performance": {
        "n_wifi_tests": 10, "n_matched": 20, "frac_wifi": 0.5,
        "n_wifi_schools": 3, "estate": {}, "validity": {}}}}
    assert report._wifi_performance(None, res) == ""   # unset -> hidden
    clean_flag.setenv("GIGA_EXCLUDE_SCHOOLS", "0")
    assert "Wi-Fi and School Performance" in report._wifi_performance(None, res)


# ── parquet downloads on the static export ────────────────────────────────

def test_freeze_sets_download_base_only_when_downloads_are_included(
        monkeypatch, tmp_path):
    """A static export has no Flask route, so the link must be absolute or it
    404s. And the base must not leak in when downloads are excluded."""
    import scripts.freeze_site as fs
    seen = {}

    def fake_create_app(root):
        seen["excl"] = os.environ.get("GIGA_EXCLUDE_DOWNLOADS")
        seen["base"] = os.environ.get("GIGA_DOWNLOAD_BASE")
        raise RuntimeError("stop")

    monkeypatch.setattr(fs, "create_app", fake_create_app)
    with pytest.raises(RuntimeError):
        fs.freeze(tmp_path, tmp_path / "d", exclude_downloads=True)
    assert seen["excl"] == "1" and seen["base"] == ""

    with pytest.raises(RuntimeError):
        fs.freeze(tmp_path, tmp_path / "d", exclude_downloads=False,
                  download_base="https://example.test/parquet")
    assert seen["excl"] == "" and seen["base"] == "https://example.test/parquet"


def test_download_info_uses_the_absolute_base(monkeypatch, tmp_path):
    from webapp import catalog

    (tmp_path / "case_studies/x").mkdir(parents=True)
    (tmp_path / "case_studies/x/config.yaml").write_text(
        "country_code: MN\ndata_periods:\n"
        "  - label: 'July 2026'\n    parquet: 'cache/giga_MN_july2026.parquet'\n",
        encoding="utf-8")
    (tmp_path / "cache").mkdir()
    (tmp_path / "cache/giga_MN_july2026.parquet").write_bytes(b"x" * 2048)

    monkeypatch.setenv("GIGA_DOWNLOAD_BASE", "https://example.test/parquet")
    d = catalog.download_info(tmp_path, "mn", "july_2026")
    assert d["url"] == "https://example.test/parquet/giga_MN_july2026.parquet"
    assert d["filename"] == "giga_MN_july2026.parquet"

    # Without a base it falls back to the Flask route, which only works locally.
    monkeypatch.delenv("GIGA_DOWNLOAD_BASE", raising=False)
    assert catalog.download_info(tmp_path, "mn", "july_2026")["url"].startswith(
        "/download/parquet/")


def test_download_info_falls_back_to_the_manifest_when_cache_is_absent(
        monkeypatch, tmp_path):
    """In CI output/cache/ is gitignored, so the parquet is not on disk. The
    committed manifest must still produce a link, or downloads silently vanish
    from every frozen export."""
    from webapp import catalog

    (tmp_path / "case_studies/x").mkdir(parents=True)
    (tmp_path / "case_studies/x/config.yaml").write_text(
        "country_code: MN\ndata_periods:\n"
        "  - label: 'July 2026'\n    parquet: 'output/cache/giga_MN_july2026.parquet'\n",
        encoding="utf-8")
    (tmp_path / "output/plots").mkdir(parents=True)
    (tmp_path / "output/plots/parquet_manifest.json").write_text(
        '{"mn": {"july_2026": {"filename": "giga_MN_july2026.parquet",'
        ' "bytes": 806912}}}', encoding="utf-8")
    # deliberately no output/cache/ — that is the CI situation

    monkeypatch.setenv("GIGA_DOWNLOAD_BASE", "https://example.test/parquet")
    d = catalog.download_info(tmp_path, "mn", "july_2026")
    assert d["url"] == "https://example.test/parquet/giga_MN_july2026.parquet"
    assert d["size"] == "788 KB"

    # With no base there is nothing to link to: the streaming route needs the
    # local file, so returning a dead link would be worse than none.
    monkeypatch.delenv("GIGA_DOWNLOAD_BASE", raising=False)
    assert catalog.download_info(tmp_path, "mn", "july_2026") is None


def test_download_info_still_hidden_by_the_exclude_flag(monkeypatch, tmp_path):
    from webapp import catalog
    monkeypatch.setenv("GIGA_EXCLUDE_DOWNLOADS", "1")
    monkeypatch.setenv("GIGA_DOWNLOAD_BASE", "https://example.test/parquet")
    assert catalog.download_info(tmp_path, "mn", "july_2026") is None


def test_probe_reports_which_identity_fields_a_key_exposes():
    from scripts.fetch_giga_registry import exposed_identity_fields
    public = [{"UUID": "a", "ClientInfo": {"ASN": "AS1"}}]
    upgraded = [{"UUID": "a", "ip_address": "x", "school_id": 7,
                 "ClientInfo": {"IP": "x"}}]
    assert exposed_identity_fields(public) == set()
    assert exposed_identity_fields(upgraded) == {"ip_address", "school_id", "ClientInfo.IP"}
    assert exposed_identity_fields([{"ip_address": None}, "junk"]) == set()


def test_api_country_mismatch_counts_tests_another_country_claims(tmp_path):
    pd.DataFrame({"uuid": ["t2", "t9"], "country_code": ["AL", "AL"]}).to_parquet(
        tmp_path / "giga_api_AL_october_2026.parquet")
    pd.DataFrame({"uuid": ["t1"], "country_code": ["ME"]}).to_parquet(
        tmp_path / "giga_api_ME_october_2026.parquet")
    pd.DataFrame({"uuid": ["t3"], "country_code": ["AL"]}).to_parquet(
        tmp_path / "giga_api_AL_september_2026.parquet")          # other period: ignored
    schools = pd.DataFrame({"id": ["t1", "t2", "t3"]})
    assert school_study.api_country_mismatch(
        schools, "ME", "October 2026", cache_dir=str(tmp_path)) == 1


def test_api_country_mismatch_line_in_report(monkeypatch):
    from types import SimpleNamespace
    monkeypatch.setenv("GIGA_EXCLUDE_SCHOOLS", "0")
    from giga_traceroute.report import _school_study
    base = {"n_matched": 10, "n_traceroutes": 20, "match_rate": 0.5,
            "n_schools_seen": 3, "n_schools_registered": 5}
    cfg = SimpleNamespace(country_name="Montenegro", country_code="ME")
    with_mm = _school_study(cfg, {"October 2026": {"school_study": {
        **base, "n_api_country_mismatch": 4}}})
    without = _school_study(cfg, {"October 2026": {"school_study": {
        **base, "n_api_country_mismatch": 0}}})
    assert "4 tests" in with_mm and "another country" in with_mm
    assert "another country" not in without


def test_api_country_mismatch_skips_empty_snapshots(tmp_path):
    pd.DataFrame({"uuid": ["t2"]}).to_parquet(tmp_path / "giga_api_AL_october_2026.parquet")
    pd.DataFrame({"x": []}).to_parquet(tmp_path / "giga_api_KN_october_2026.parquet")  # empty, no uuid
    schools = pd.DataFrame({"id": ["t1", "t2"]})
    assert school_study.api_country_mismatch(
        schools, "ME", "October 2026", cache_dir=str(tmp_path)) == 1
