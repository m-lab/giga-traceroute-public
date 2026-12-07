"""The static freeze writes a browsable tree mirroring the live routes."""
import json

from scripts.freeze_site import freeze


def test_freeze_writes_static_tree(repo, tmp_path):
    dist = tmp_path / "dist"
    n = freeze(repo, dist)

    # landing page, a flat country page, and copied static assets
    assert (dist / "index.html").is_file()
    assert (dist / "country" / "mn.html").is_file()          # flat, not mn/index.html
    assert (dist / "static" / "app.js").is_file()

    # one JSON per period, path-based (no query string) and valid
    view = json.loads((dist / "api" / "country" / "mn" / "may_2026.json").read_text())
    assert view["default_period"] == "may_2026"
    assert any(s["title"] == "IXP Crossing Analysis" for s in view["sections"])
    assert (dist / "api" / "country" / "mn" / "cross_period.json").is_file()
    assert n >= 5


def test_freeze_base_prefixes_all_urls(repo, tmp_path):
    dist = tmp_path / "dist"
    freeze(repo, dist, base="/giga_traceroutes")

    index = (dist / "index.html").read_text()
    assert "/giga_traceroutes/static/app.css" in index          # assets
    assert 'href="/giga_traceroutes/country/mn.html"' in index  # country link (flat)

    country = (dist / "country" / "mn.html").read_text()
    assert "/giga_traceroutes/static/app.js" in country
    assert 'data-base="/giga_traceroutes"' in country           # app.js reads this

    # plot URLs inside the period JSON are prefixed too
    view = json.loads((dist / "api" / "country" / "mn" / "may_2026.json").read_text())
    plots = [p["url"] for s in view["sections"] for p in s["plots"]]
    assert plots and all(u.startswith("/giga_traceroutes/plot/") for u in plots)


def test_freeze_at_domain_root_keeps_flat_links(repo, tmp_path):
    # served at a custom domain's root: base is empty, but links must stay
    # flat .html — the dir-style live routes 404 on static hosting
    dist = tmp_path / "dist"
    freeze(repo, dist, base="")
    index = (dist / "index.html").read_text()
    assert 'href="/country/mn.html"' in index
    assert 'href="/country/mn/"' not in index


def test_freeze_split_plot_base(repo, tmp_path):
    # pages on one base (GitHub Pages sub-path), plots on another (a bucket)
    dist = tmp_path / "dist"
    freeze(repo, dist, base="/giga-traceroutes",
           plot_base="https://storage.googleapis.com/giga_traceroutes")
    assert "/giga-traceroutes/static/app.css" in (dist / "index.html").read_text()
    view = json.loads((dist / "api" / "country" / "mn" / "may_2026.json").read_text())
    plots = [p["url"] for s in view["sections"] for p in s["plots"]]
    assert plots and all(
        u.startswith("https://storage.googleapis.com/giga_traceroutes/plot/")
        for u in plots)


def test_freeze_excludes_security_and_downloads_by_default(repo, tmp_path):
    dist = tmp_path / "dist"
    freeze(repo, dist, base="/giga_traceroutes")
    # no security JSON, and the word "security" appears nowhere on any page
    assert not (dist / "api" / "security" / "mn.json").exists()
    assert "security" not in (dist / "country" / "mn.html").read_text().lower()
    assert "security" not in (dist / "index.html").read_text().lower()
    # no download link anywhere (raw parquets stay private)
    view = json.loads((dist / "api" / "country" / "mn" / "may_2026.json").read_text())
    assert view["download"] is None


def test_freeze_can_include_security_when_asked(repo, tmp_path):
    dist = tmp_path / "dist"
    freeze(repo, dist, exclude_security=False)
    assert (dist / "api" / "security" / "mn.json").is_file()
    assert "tab-security" in (dist / "country" / "mn.html").read_text()
    # the mentions come back when security is enabled
    assert "security reports" in (dist / "index.html").read_text().lower()


def test_freeze_does_not_leak_env(repo, tmp_path):
    import os
    keys = ("GIGA_STATIC_BASE", "GIGA_EXCLUDE_SECURITY", "GIGA_EXCLUDE_DOWNLOADS")
    before = {k: os.environ.get(k) for k in keys}
    freeze(repo, tmp_path / "dist", base="/x")
    assert {k: os.environ.get(k) for k in keys} == before


def test_freeze_advisory_csvs_are_opt_in(repo, tmp_path):
    from tests.test_webapp_download import _advisory_repo
    _advisory_repo(repo)

    # public export: the flagged-UUID lists ride the parquet gate, so nothing
    plain = tmp_path / "dist_plain"
    freeze(repo, plain)
    assert not list(plain.rglob("download/advisory/*/*.csv"))

    # opt-in: one real CSV per flagged period, fetched through the live route
    opted = tmp_path / "dist_adv"
    freeze(repo, opted, base="/giga-traceroutes", publish_advisory=True)
    csv_path = opted / "download" / "advisory" / "mn" / "may_2026.csv"
    assert csv_path.is_file()
    assert "ndt-aaa" in csv_path.read_text() and "ndt-ccc" not in csv_path.read_text()
    view = json.loads((opted / "api" / "country" / "mn" / "may_2026.json").read_text())
    assert view["advisory"]["url"] == "/giga-traceroutes/download/advisory/mn/may_2026.csv"
