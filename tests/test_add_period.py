"""scripts/add_period.py: clone a period block, after or before another."""
import yaml

from scripts.add_period import insert_period

CONFIG = '''country_code: "KE"
data_periods:
  - label: "February 2026"
    parquet: "output/cache/giga_KE_february2026.parquet"
    school_ips: "all"
    source: "giga_meter"
    date_start: "2026-02-01"
    date_end: "2026-02-28"

  - label: "March 2026"
    parquet: "output/cache/giga_KE_march2026.parquet"
    school_ips: "all"
    source: "giga_meter"
    date_start: "2026-03-01"
    date_end: "2026-03-31"
'''


def _periods(text):
    return yaml.safe_load(text)["data_periods"]


def test_after_appends_a_clone_last():
    out = insert_period(CONFIG, label="April 2026", start="2026-04-01",
                        end="2026-04-30", slug="april2026", after="March 2026")
    ps = _periods(out)
    assert [p["label"] for p in ps] == ["February 2026", "March 2026", "April 2026"]
    assert ps[-1]["parquet"].endswith("giga_KE_april2026.parquet")
    assert ps[-1]["date_start"] == "2026-04-01"


def test_before_inserts_a_clone_ahead_of_the_named_period():
    out = insert_period(CONFIG, label="January 2026", start="2026-01-01",
                        end="2026-01-31", slug="january2026", before="February 2026")
    ps = _periods(out)
    assert [p["label"] for p in ps] == ["January 2026", "February 2026", "March 2026"]
    assert ps[0]["parquet"].endswith("giga_KE_january2026.parquet")
    assert (ps[0]["date_start"], ps[0]["date_end"]) == ("2026-01-01", "2026-01-31")
    assert ps[1]["parquet"].endswith("giga_KE_february2026.parquet")  # untouched


def test_existing_label_is_skipped():
    assert insert_period(CONFIG, label="March 2026", start="2026-03-01",
                         end="2026-03-31", slug="march2026", after="February 2026") is None


def test_missing_anchor_raises():
    import pytest
    with pytest.raises(LookupError):
        insert_period(CONFIG, label="X", start="2026-01-01", end="2026-01-31",
                      slug="x", before="December 2099")
