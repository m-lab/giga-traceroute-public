"""Per-period downloads: the raw parquet and the flagged-UUID list."""
from pathlib import Path

import pytest

from webapp import catalog
from webapp.app import create_app

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def client():
    return create_app(ROOT).test_client()


def _a_country_with_parquet():
    """Pick a (cc, period_key) that has a cached parquet on disk, or skip."""
    for c in catalog.list_countries(ROOT):
        for m in catalog.list_periods(ROOT, c["cc"])["months"]:
            if catalog.download_info(ROOT, c["cc"], m["key"]):
                return c["cc"], m["key"]
    pytest.skip("no cached parquet on disk to exercise the download route")


def test_slugify_matches_pipeline():
    assert catalog._slugify_period("April 2026") == "april_2026"
    assert catalog._slugify_period("May 2026") == "may_2026"


def test_human_size():
    assert catalog._human_size(512) == "512 B"
    assert catalog._human_size(2048) == "2 KB"
    assert catalog._human_size(5 * 1024 * 1024) == "5.0 MB"
    assert catalog._human_size(3 * 1024 ** 3) == "3.0 GB"


def test_view_carries_download_field():
    cc, period = _a_country_with_parquet()
    view = catalog.build_country_view(ROOT, cc, period)
    dl = view["download"]
    assert dl and dl["url"] == f"/download/parquet/{cc}/{period}"
    assert dl["filename"].endswith(".parquet")
    assert dl["size"]


def test_download_route_serves_attachment(client):
    cc, period = _a_country_with_parquet()
    resp = client.get(f"/download/parquet/{cc}/{period}")
    assert resp.status_code == 200
    assert "attachment" in resp.headers.get("Content-Disposition", "")
    assert resp.headers["Content-Disposition"].endswith(".parquet")


def test_download_route_rejects_unknown(client):
    assert client.get("/download/parquet/zz/april_2026").status_code == 404
    cc, _ = _a_country_with_parquet()
    assert client.get(f"/download/parquet/{cc}/nope_1999").status_code == 404


def test_cross_period_has_no_download():
    cc, _ = _a_country_with_parquet()
    view = catalog.build_country_view(ROOT, cc, "cross_period")
    assert view["download"] is None


# ---------------------------------------------------------------- advisory list

ADVISORY_HEADER = ("measurement_id,period,src_country,src_asn,src_asn_name,"
                   "dst_site,dst_city,dst_country,n_hops,gc_km,path_km,extra_km,"
                   "detour_ratio,path_countries,path_asns,"
                   "unexpected_transit_countries,ndt_rtt_ms,flag_reason\n")


def _advisory_repo(repo: Path) -> Path:
    """Give the miniature repo an advisory CSV spanning two periods."""
    out = repo / "output" / "results" / "mongolia" / "mn_advisory_flags.csv"
    out.write_text(
        ADVISORY_HEADER
        + 'ndt-aaa,May 2026,MN,9934,Mobicom,sin01,Singapore,SG,12,1000,5000,4000,'
          '5.0,"MN,SG","AS9934,AS4809",,45.0,"route-outlier detour rho=5.0"\n'
        + 'ndt-bbb,May 2026,MN,9934,Mobicom,sin01,Singapore,SG,12,1000,4000,3000,'
          '4.0,"MN,SG","AS9934",,44.0,"route-outlier detour rho=4.0"\n'
        + 'ndt-ccc,October 2025,MN,9934,Mobicom,sin01,Singapore,SG,12,1000,6000,'
          '5000,6.0,"MN,SG","AS9934",,46.0,"extreme detour rho=6.0"\n',
        encoding="utf-8",
    )
    return out


def _a_country_with_flags():
    """Pick a (slug, cc, period_key) that has advisory flags on disk, or skip."""
    for c in catalog.list_countries(ROOT):
        for m in catalog.list_periods(ROOT, c["cc"])["months"]:
            if catalog.advisory_info(ROOT, c["slug"], c["cc"], m["key"]):
                return c["slug"], c["cc"], m["key"]
    pytest.skip("no advisory flags on disk to exercise the UUID download")


def test_advisory_info_slices_to_the_period(repo):
    _advisory_repo(repo)
    info = catalog.advisory_info(repo, "mongolia", "mn", "may_2026")
    assert info["count"] == 2                       # not the October row
    assert info["url"] == "/download/advisory/mn/may_2026.csv"
    assert info["filename"] == "mn_flagged_uuids_may_2026.csv"

    text = catalog.advisory_csv(repo, "mongolia", "mn", "may_2026")
    assert text.splitlines()[0].startswith("measurement_id,period")
    assert "ndt-aaa" in text and "ndt-bbb" in text and "ndt-ccc" not in text


def test_advisory_range_takes_its_parent_month(repo):
    _advisory_repo(repo)
    # a within-month range has no advisory rows of its own; like the parquet it
    # falls back to the month that was actually flagged
    info = catalog.advisory_info(repo, "mongolia", "mn", "may_2026_1-10")
    assert info and info["count"] == 2


def test_advisory_absent_when_nothing_flagged(repo):
    out = _advisory_repo(repo)
    out.write_text(ADVISORY_HEADER, encoding="utf-8")      # header only
    assert catalog.advisory_info(repo, "mongolia", "mn", "may_2026") is None
    assert catalog.advisory_csv(repo, "mongolia", "mn", "may_2026") is None
    # and no CSV at all (a country that never ran the module)
    out.unlink()
    assert catalog.advisory_info(repo, "mongolia", "mn", "may_2026") is None


def test_advisory_rides_the_download_gate(repo, monkeypatch):
    _advisory_repo(repo)
    monkeypatch.setenv("GIGA_EXCLUDE_DOWNLOADS", "1")
    assert catalog.advisory_info(repo, "mongolia", "mn", "may_2026") is None
    # ...unless a public export opts in deliberately
    monkeypatch.setenv("GIGA_PUBLISH_ADVISORY", "1")
    assert catalog.advisory_info(repo, "mongolia", "mn", "may_2026")


def test_advisory_url_carries_the_static_base(repo, monkeypatch):
    _advisory_repo(repo)
    monkeypatch.setenv("GIGA_STATIC_BASE", "/giga-traceroutes")
    info = catalog.advisory_info(repo, "mongolia", "mn", "may_2026")
    assert info["url"] == "/giga-traceroutes/download/advisory/mn/may_2026.csv"


def test_period_counts_sum_to_the_country_csv():
    """Every flagged row must land in exactly one period's slice."""
    slug, cc, _ = _a_country_with_flags()
    path = ROOT / catalog.RESULTS_DIR / slug / f"{cc}_advisory_flags.csv"
    total = sum(1 for _ in path.read_text(encoding="utf-8").splitlines()) - 1
    sliced = sum(
        (catalog.advisory_info(ROOT, slug, cc, m["key"]) or {}).get("count", 0)
        for m in catalog.list_periods(ROOT, cc)["months"]
    )
    assert sliced == total


def test_view_carries_advisory_field():
    slug, cc, period = _a_country_with_flags()
    view = catalog.build_country_view(ROOT, cc, period)
    adv = view["advisory"]
    assert adv["url"] == f"/download/advisory/{cc}/{period}.csv"
    assert adv["count"] > 0


def test_advisory_route_serves_csv_attachment(client):
    _, cc, period = _a_country_with_flags()
    resp = client.get(f"/download/advisory/{cc}/{period}.csv")
    assert resp.status_code == 200
    assert resp.mimetype == "text/csv"
    assert "attachment" in resp.headers.get("Content-Disposition", "")
    lines = resp.get_data(as_text=True).splitlines()
    assert lines[0].startswith("measurement_id,period")
    assert len(lines) - 1 == catalog.build_country_view(ROOT, cc, period)["advisory"]["count"]


def test_advisory_route_rejects_unknown(client):
    _, cc, _ = _a_country_with_flags()
    assert client.get("/download/advisory/zz/may_2026.csv").status_code == 404
    assert client.get(f"/download/advisory/{cc}/nope_1999.csv").status_code == 404


def test_cross_period_has_no_advisory():
    _, cc, _ = _a_country_with_flags()
    assert catalog.build_country_view(ROOT, cc, "cross_period")["advisory"] is None
