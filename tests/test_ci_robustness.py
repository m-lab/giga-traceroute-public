"""Two failures from the 2026-10-04 monthly refresh, pinned.

1. Under pandas 3 a missing ASN name is NaN (a truthy float), not None. It was
   kept as a name, skipped by the AS Rank fill, and crashed ixp_crossing and
   school_performance for every country in CI.
2. The CI service account cannot open BigQuery Storage Read sessions, so the
   streamed fetch of an oversized month (Kenya, September 2026) died with
   PERMISSION_DENIED instead of falling back to the REST API.
"""
import math
import os
from types import SimpleNamespace

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from giga_traceroute import asrank, core


@pytest.mark.parametrize("value, expected", [
    ("Safaricom", True), (" ", False), ("", False),
    (None, False), (float("nan"), False), (math.nan, False), (64500, False),
])
def test_has_name_rejects_nan_and_blanks(value, expected):
    assert asrank.has_name(value) is expected


def test_fill_treats_nan_as_missing_and_overwrites_it(monkeypatch):
    looked_up = []

    def fake_lookup(asns, cache_path, field):
        looked_up.extend(asns)
        return {a: f"Org {a}" for a in asns}

    monkeypatch.setattr(asrank, "lookup_asn_names_from_asrank", fake_lookup)
    names = {1: "Kept", 2: float("nan"), 3: None}
    asrank.fill_missing_asn_names(names, [1, 2, 3])
    assert sorted(looked_up) == [2, 3]
    assert names == {1: "Kept", 2: "Org 2", 3: "Org 3"}


class _Denied(Exception):
    def __str__(self):
        return ("PERMISSION_DENIED: the user does not have "
                "'bigquery.readsessions.create' permission")


def _fake_bigquery(monkeypatch, *, storage_fails: bool):
    table = pa.table({"client_ip": ["10.0.0.1", "10.0.0.2"], "x": [1, 2]})
    calls = []

    def to_arrow_iterable(bqstorage_client=None):
        calls.append(bqstorage_client)
        if bqstorage_client is not None and storage_fails:
            def boom():
                raise _Denied()
                yield  # pragma: no cover
            return boom()
        return iter(table.to_batches())

    rows = SimpleNamespace(to_arrow_iterable=to_arrow_iterable)
    job = SimpleNamespace(job_id="j1", result=lambda: rows)
    client = SimpleNamespace(query=lambda q: job)
    import google.cloud.bigquery as bq
    monkeypatch.setattr(bq, "Client", lambda project=None: client)
    monkeypatch.setattr(core, "_bqstorage_client_or_none", lambda: "storage-client")
    return calls


def test_streamed_fetch_falls_back_to_rest_when_storage_is_denied(tmp_path, monkeypatch):
    calls = _fake_bigquery(monkeypatch, storage_fails=True)
    out = str(tmp_path / "ke.parquet")
    n = core.fetch_giga_meter_to_parquet("KE", out, date_start="2026-09-01",
                                         date_end="2026-09-30")
    assert n == 2
    assert calls == ["storage-client", None]          # tried storage, then REST
    assert pq.read_table(out).num_rows == 2
    assert not os.path.exists(out + ".part")


def test_streamed_fetch_uses_storage_when_allowed(tmp_path, monkeypatch):
    calls = _fake_bigquery(monkeypatch, storage_fails=False)
    out = str(tmp_path / "ke.parquet")
    assert core.fetch_giga_meter_to_parquet("KE", out, date_start="2026-09-01",
                                            date_end="2026-09-30") == 2
    assert calls == ["storage-client"]


def test_other_errors_are_not_swallowed(tmp_path, monkeypatch):
    _fake_bigquery(monkeypatch, storage_fails=False)
    monkeypatch.setattr(core, "build_query", lambda *a, **k: (_ for _ in ()).throw(ValueError("bad")))
    with pytest.raises(ValueError):
        core.fetch_giga_meter_to_parquet("KE", str(tmp_path / "x.parquet"),
                                         date_start="2026-09-01", date_end="2026-09-30")


def test_school_performance_survives_an_asn_with_no_name(tmp_path, monkeypatch):
    """End to end: an ASN whose every name is null used to crash under pandas 3."""
    import pandas as pd
    from giga_traceroute.config import CaseStudyConfig
    from giga_traceroute.analysis import school_performance

    monkeypatch.setattr(asrank, "lookup_asn_names_from_asrank", lambda *a, **k: {})
    (tmp_path / "config.yaml").write_text(
        f'country_code: "KE"\ncountry_name: "Kenya"\noutput_dir: "{tmp_path}/plots"\n')
    cfg = CaseStudyConfig.from_yaml(str(tmp_path / "config.yaml"))
    rows = []
    for ip, asn, name in [("10.0.0.1", 64500, "Named Org"), ("10.0.0.2", 64501, None)]:
        for i in range(6):
            rows.append({"client_ip": ip, "id": f"{ip}-{i}", "src_asn": asn,
                         "src_asn_name": name, "src_city": "Nairobi",
                         "src_lat": -1.3, "src_lon": 36.8, "ndt_rtt": 50.0 + i,
                         "ndt_throughput": 10.0, "ndt_loss_rate": 0.01,
                         "dst_site": "jnb01"})
    out = school_performance.run(cfg, pd.DataFrame(rows), "September 2026")
    assert out["n_schools"] == 2


def _prepare_steps():
    import yaml
    wf = yaml.safe_load(open(".github/workflows/monthly-refresh.yml", encoding="utf-8"))
    return wf["jobs"]["prepare"]["steps"]


def _index(steps, pred):
    return next(i for i, s in enumerate(steps) if pred(s))


def test_prepare_fetches_the_month_before_the_matrix():
    steps = _prepare_steps()
    fetch = _index(steps, lambda s: "scripts.fetch_month" in s.get("run", ""))
    add = _index(steps, lambda s: "add_period.py" in s.get("run", ""))
    auth = _index(steps, lambda s: "google-github-actions/auth" in s.get("uses", ""))
    matrix = _index(steps, lambda s: s.get("name") == "Emit the country matrix")
    assert add < fetch < matrix and auth < fetch


def test_prepare_pushes_every_country_and_stops_on_first_error():
    steps = _prepare_steps()
    push = next(s["run"] for s in steps if "archive_country push" in s.get("run", ""))
    assert "if !" in push and "&& echo" not in push
    assert "emit_matrix" in push            # every case study, not a hardcoded list


def test_country_job_requires_the_refreshed_month_to_be_registry_filed():
    import yaml
    wf = yaml.safe_load(open(".github/workflows/monthly-refresh.yml", encoding="utf-8"))
    run = next(s for s in wf["jobs"]["country"]["steps"] if s.get("name") == "Run the pipeline")
    assert run["env"]["GIGA_REQUIRE_REGISTRY_PERIOD"] == "${{ needs.prepare.outputs.label }}"


def test_prepare_detects_new_countries_before_fetching_the_month():
    steps = _prepare_steps()
    detect = _index(steps, lambda s: "scripts.detect_new_countries" in s.get("run", "")
                    and "--print-backfill" not in s.get("run", ""))
    fetch = _index(steps, lambda s: "scripts.fetch_month" in s.get("run", "")
                   and "--print-backfill" not in s.get("run", ""))
    add = _index(steps, lambda s: "add_period.py" in s.get("run", ""))
    auth = _index(steps, lambda s: "google-github-actions/auth" in s.get("uses", ""))
    assert add < detect < fetch and auth < detect


def test_prepare_backfills_and_archives_new_countries():
    steps = _prepare_steps()
    bf = next(s["run"] for s in steps if "--print-backfill" in s.get("run", ""))
    assert "scripts.fetch_month" in bf and "archive_country push" in bf
    assert "if !" in bf and "&& echo" not in bf
    assert "new_countries.json" in bf
    assert "rm -f" in bf                     # back months keep only new countries' files


def test_refresh_pr_names_new_countries_and_zero_test_countries():
    import yaml
    wf = yaml.safe_load(open(".github/workflows/monthly-refresh.yml", encoding="utf-8"))
    steps = wf["jobs"]["finalize"]["steps"]
    gate = next(s["run"] for s in steps if "scripts.coverage_gate" in s.get("run", ""))
    assert "--warnings-out" in gate
    pr = next(s["run"] for s in steps if "gh pr create" in s.get("run", ""))
    assert "diff-filter=A" in pr and "coverage_warnings" in pr
