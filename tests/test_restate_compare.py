"""Old-rule vs new-rule comparison for the restatement."""
import json

import pandas as pd

from scripts import restate_compare as rc

SLUG = "october2026"
ISO3_TO_CC = {"MNE": "ME", "HRV": "HR", "KEN": "KE"}


def _reg(*rows):
    return pd.DataFrame([(ip, pd.Timestamp(m + "-01")) for ip, m in rows],
                        columns=["ip_address", "month_start"])


REGISTRY = {
    "MNE": _reg(("1.1.1.1", "2026-07"), ("2001:db8::1", "2026-07"), ("5.5.5.5", "2026-05")),
    "HRV": _reg(("5.5.5.5", "2026-08")),          # 5.5.5.5 multi-listed, resolved HRV
    "KEN": _reg(("2.2.2.2", "2026-07")),
}


def _file(tmp_path, cc, rows):
    cols = ["id", "client_ip", "src_country", "geo_country", "flag_geo_elsewhere",
            "flag_multi_listed", "ip_version"]
    pd.DataFrame(rows, columns=cols).to_parquet(tmp_path / f"giga_{cc}_{SLUG}.parquet")


def _month(tmp_path, me_extra=(), hr_extra=()):
    _file(tmp_path, "ME", [
        ("a", "1.1.1.1", "ME", "ME", False, False, 4),       # old and new
        ("b", "1.1.1.1", "ME", "HR", True, False, 4),        # gained: geolocated abroad
        ("c", "2001:db8::1", "ME", "ME", False, False, 6),   # gained: IPv6
        ("d", "9.9.9.9", "ME", "ME", False, False, 4),       # not a school
        *me_extra])
    _file(tmp_path, "HR", [
        ("e", "5.5.5.5", "HR", "ME", True, True, 4),         # lost: reassigned to HR
        *hr_extra])
    _file(tmp_path, "KE", [("f", "2.2.2.2", "KE", "KE", False, False, 4)])
    (tmp_path / f"giga_assign_{SLUG}.json").write_text(json.dumps(
        {"ambiguous": {"ME": 2}, "unassigned_by_geo": {"ME": 4}}))


def _compare(tmp_path, results_root=None):
    return rc.compare_month(tmp_path, SLUG, ISO3_TO_CC, REGISTRY,
                            "2026-10-01", "2026-10-31", results_root=results_root)


def test_old_rule_counts_geo_and_ipv4_only(tmp_path):
    _month(tmp_path)
    me = _compare(tmp_path).set_index("cc").loc["ME"]
    assert me["old_rule"] == 2                 # a and e: geolocated ME, IPv4, listed by MNE
    assert me["new_rule"] == 3                 # a, b, c
    assert me["gained_geo_elsewhere"] == 1 and me["gained_ipv6"] == 1
    assert me["lost_reassigned"] == 1 and me["lost_ambiguous"] == 2
    assert me["multi_listed"] == 0
    assert me["lost_unassigned"] == 4          # registry country without a case study


def test_giga_meter_tests_from_unlisted_ips_count_separately(tmp_path):
    _month(tmp_path, me_extra=[("z", "8.8.8.8", "ME", "ME", False, False, 4)])
    p = tmp_path / f"giga_ME_{SLUG}.parquet"
    df = pd.read_parquet(p)
    df["client_name"] = ["giga-meter" if i == "z" else "ist" for i in df["id"]]
    df.to_parquet(p)
    me = _compare(tmp_path).set_index("cc").loc["ME"]
    assert me["gained_unlisted_giga"] == 1 and me["new_rule"] == 4


def test_unexplained_loss_is_detected(tmp_path):
    # An old-rule row filed elsewhere without being multi-listed is a bug.
    _month(tmp_path, hr_extra=[("g", "1.1.1.1", "HR", "ME", True, False, 4)])
    table = _compare(tmp_path)
    assert rc.unexplained_losses(table) == ["ME"]


def test_clean_month_has_no_unexplained_loss(tmp_path):
    _month(tmp_path)
    assert rc.unexplained_losses(_compare(tmp_path)) == []


def test_published_parsed_from_report_md(tmp_path):
    _month(tmp_path)
    d = tmp_path / "results" / "montenegro"
    d.mkdir(parents=True)
    (d / "me_analysis_results.md").write_text(
        "## Dataset Overview\n\n| Metric | September 2026 | October 2026 |\n"
        "|---|---|---|\n| School measurements | 11,002 | 12,153 |\n")
    me = _compare(tmp_path, results_root=tmp_path / "results").set_index("cc").loc["ME"]
    assert me["published"] == 12_153


def test_foreign_transit_share():
    df = pd.DataFrame({"forward_updated_node_details": [
        [{"cc": "ME"}, {"cc": "HR"},
         {"cc": "DE"}],
        [{"cc": "ME"}, {"cc": "DE"}],
    ], "dst_country": ["DE", "DE"]})
    assert rc.foreign_transit_share(df, "ME") == 0.5


def test_cli_writes_the_table_and_exits_clean(tmp_path, monkeypatch):
    from giga_traceroute import assign, school_ips
    new = tmp_path / "new"
    new.mkdir()
    _month(new)
    side = json.loads((new / f"giga_assign_{SLUG}.json").read_text())
    side.update(date_start="2026-10-01", date_end="2026-10-31")
    (new / f"giga_assign_{SLUG}.json").write_text(json.dumps(side))
    all_rows = pd.concat([g.assign(iso3_code=k) for k, g in REGISTRY.items()])
    monkeypatch.setattr(school_ips, "load_all_rows", lambda root: all_rows)
    monkeypatch.setattr(assign, "configured_countries", lambda root: ISO3_TO_CC)
    for cc in ("ME", "HR", "KE"):          # the transit table reads hop columns
        p = new / f"giga_{cc}_{SLUG}.parquet"
        df = pd.read_parquet(p)
        df["forward_updated_node_details"] = [[{"cc": cc}]] * len(df)
        df["dst_country"] = "DE"
        df.to_parquet(p)
    rc_ = rc.main(["--new-dir", str(new), "--out-dir", str(tmp_path / "out"),
                   "--results-root", str(tmp_path / "none")])
    assert rc_ == 0
    md = (tmp_path / "out" / "comparison.md").read_text()
    assert "| ME |" in md and "Foreign-transit share" in md


# ── IPv6 sanity check ───────────────────────────────────────────────────────
from types import SimpleNamespace  # noqa: E402

from scripts import ipv6_sanity  # noqa: E402


def test_version_metrics_splits_by_ip_version():
    hop = {"associated_asn": 64500, "associated_ixp": "None", "cc": "AL"}
    ixp = {"associated_asn": 64501, "associated_ixp": "DE-CIX", "cc": "DE"}
    df = pd.DataFrame({
        "ip_version": [4, 4, 6, 6],
        "forward_updated_node_details": [[hop, ixp], [hop], [{"cc": "AL"}], None],
        "ndt_rtt": [10.0, 20.0, 30.0, 40.0],
    })
    m = ipv6_sanity.version_metrics(df).set_index("ip_version")
    assert m.loc[4, "tests"] == 2 and m.loc[6, "tests"] == 2
    assert m.loc[4, "share_with_hops"] == 1.0 and m.loc[6, "share_with_hops"] == 0.5
    assert m.loc[4, "share_hops_with_asn"] == 1.0 and m.loc[6, "share_hops_with_asn"] == 0.0
    assert m.loc[4, "ixp_rate"] == 0.5 and m.loc[6, "ixp_rate"] == 0.0
    assert m.loc[6, "median_rtt"] == 35.0


def test_run_modules_reports_errors_without_stopping():
    ok = SimpleNamespace(run=lambda cfg, df, label: {"n": len(df)})

    def boom(cfg, df, label):
        raise KeyError("associated_asn")

    out = ipv6_sanity.run_modules(None, pd.DataFrame({"x": [1]}), "Oct",
                                  {"ok": ok, "bad": SimpleNamespace(run=boom)})
    assert out == {"ok": "ok", "bad": "error: KeyError('associated_asn')"}
