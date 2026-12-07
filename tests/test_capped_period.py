"""The max_measurements cap: school rows first, then the cap, then a loud flag."""

from pathlib import Path

import pandas as pd
import pytest

from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.report import generate_report


def _config(tmp_path: Path, rows: list[str], school_ips: list[str], cap: int):
    """A one-period case study over a synthetic parquet of client IPs."""
    pd.DataFrame({
        "client_ip": rows,
        "partition_date": pd.to_datetime(["2026-09-01"] * len(rows)).date,
        "id": [f"t{i}" for i in range(len(rows))],
    }).to_parquet(tmp_path / "month.parquet", index=False)
    (tmp_path / "school_ips").mkdir()
    pd.DataFrame({"ip_address": school_ips}).to_csv(
        tmp_path / "school_ips" / "all.csv", index=False)
    (tmp_path / "config.yaml").write_text(f"""
country_code: "KE"
country_name: "Kenya"
school_ip_lists:
  - label: "all"
    csv: "school_ips/all.csv"
data_periods:
  - label: "September 2026"
    parquet: "{tmp_path / 'month.parquet'}"
    school_ips: "all"
    max_measurements: {cap}
""")
    cfg = CaseStudyConfig.from_yaml(str(tmp_path / "config.yaml"))
    return cfg, cfg.data_periods[0]


def test_school_rows_under_the_cap_are_all_kept(tmp_path):
    # Kenya's shape: most rows come from IPs that are not schools.
    rows = ["10.0.0.1"] * 30 + ["10.0.0.2"] * 30 + [f"192.0.2.{i}" for i in range(200)]
    cfg, period = _config(tmp_path, rows, ["10.0.0.1", "10.0.0.2"], cap=100)
    df = cfg.load_period_data(period)
    assert len(df) == 60                       # every school row, nothing else
    assert set(df["client_ip"]) == {"10.0.0.1", "10.0.0.2"}
    assert period._source_total == 260
    assert period._sampled_from == period._sampled_to == 60


def test_the_old_order_would_have_gutted_the_school_rows(tmp_path):
    # Same data, but a cap far below the client-IP count. Before 2026-10-02 the
    # quota was cap // all IPs (40 // 202 -> 1 per IP), keeping 2 school rows.
    rows = ["10.0.0.1"] * 30 + ["10.0.0.2"] * 30 + [f"192.0.2.{i}" for i in range(200)]
    cfg, period = _config(tmp_path, rows, ["10.0.0.1", "10.0.0.2"], cap=40)
    df = cfg.load_period_data(period)
    assert len(df) == 40                       # 20 per school IP, not 1
    assert df["client_ip"].value_counts().to_dict() == {"10.0.0.1": 20, "10.0.0.2": 20}
    assert period._sampled_from == 60 and period._sampled_to == 40


def test_no_school_rows_gives_an_empty_frame_with_columns(tmp_path):
    cfg, period = _config(tmp_path, ["192.0.2.1"] * 5, ["10.0.0.1"], cap=10)
    df = cfg.load_period_data(period)
    assert df.empty and "client_ip" in df.columns
    assert period._source_total == 5 and period._sampled_from == 0


@pytest.mark.parametrize("sampled_to, flagged", [(40, True), (60, False)])
def test_report_flags_a_capped_period_with_how_much_was_left_out(tmp_path, sampled_to, flagged):
    cfg, _ = _config(tmp_path, ["10.0.0.1"], ["10.0.0.1"], cap=40)
    period = {"n_total": 260, "n_schools": sampled_to, "n_school_ips": 2,
              "date_range": ("2026-09-01", "2026-09-30"), "n_days": 30,
              "dst_sites": {}, "src_asns": {}, "src_asn_names": {}, "src_asn_ips": {}}
    if flagged:
        period.update(sampled_from=60, sampled_to=40, sampled_cap=40)
    md = generate_report(cfg, {"September 2026": period})
    if flagged:
        assert "September 2026 is capped at 40 school measurements" in md
        assert "**20 (33%) were left out**" in md
    else:
        assert "is capped" not in md


def test_ipv6_school_rows_written_differently_are_kept(tmp_path):
    cfg, period = _config(tmp_path, ["2001:DB8:0:0::1"] * 3 + ["9.9.9.9"] * 5,
                          ["2001:db8::1"], cap=100)
    df = cfg.load_period_data(period)
    assert list(df["client_ip"]) == ["2001:DB8:0:0::1"] * 3


def test_giga_meter_rows_from_unlisted_ips_are_kept(tmp_path):
    cfg, period = _config(tmp_path, ["10.0.0.1"] * 2 + ["9.9.9.9"] * 3, ["10.0.0.1"], cap=100)
    p = tmp_path / "month.parquet"
    df = pd.read_parquet(p)
    df["client_name"] = ["ist", "ist", "giga-meter", "ist", "giga-meter"]
    df.to_parquet(p, index=False)
    out = cfg.load_period_data(period)
    assert sorted(out["client_name"]) == ["giga-meter", "giga-meter", "ist", "ist"]
