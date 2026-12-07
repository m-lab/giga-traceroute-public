"""NDT MinRTT overflow sentinel: 4294967.295 ms is uint32-max microseconds, not an RTT."""

from pathlib import Path

import numpy as np
import pandas as pd

from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.core import RTT_SENTINEL_MS, null_rtt_sentinel


def test_only_the_sentinel_is_nulled():
    df = pd.DataFrame({"ndt_rtt": [12.5, 16364.0, 4294967.295, np.nan]})
    out = null_rtt_sentinel(df)
    assert out["ndt_rtt"].iloc[0] == 12.5
    assert out["ndt_rtt"].iloc[1] == 16364.0     # slow but real: kept
    assert np.isnan(out["ndt_rtt"].iloc[2])      # sentinel: nulled
    assert np.isnan(out["ndt_rtt"].iloc[3])
    assert RTT_SENTINEL_MS == 4294967.295


def test_frame_without_rtt_column_is_untouched():
    df = pd.DataFrame({"client_ip": ["10.0.0.1"]})
    assert null_rtt_sentinel(df).equals(df)


def test_load_period_data_nulls_the_sentinel(tmp_path: Path):
    pd.DataFrame({
        "client_ip": ["10.0.0.1", "10.0.0.1"],
        "id": ["t0", "t1"],
        "ndt_rtt": [80.0, 4294967.295],
    }).to_parquet(tmp_path / "month.parquet", index=False)
    (tmp_path / "config.yaml").write_text(f"""
country_code: "KZ"
country_name: "Kazakhstan"
data_periods:
  - label: "September 2026"
    parquet: "{tmp_path / 'month.parquet'}"
    school_ips: "all"
""")
    cfg = CaseStudyConfig.from_yaml(str(tmp_path / "config.yaml"))
    df = cfg.load_period_data(cfg.data_periods[0])
    assert df["ndt_rtt"].iloc[0] == 80.0
    assert df["ndt_rtt"].isna().iloc[1]
