from pathlib import Path

import pytest

from webapp.app import create_app


@pytest.fixture
def client(repo: Path):
    app = create_app(root=repo)
    app.config.update(TESTING=True)
    return app.test_client()


def test_index_lists_countries(client):
    resp = client.get("/")
    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert "Mongolia" in body and "Moldova" in body


def test_country_page_renders(client):
    resp = client.get("/country/mn/")
    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert "IXP Crossing Analysis" in body
    assert "May 2026" in body  # slider month label


def test_country_slashless_redirects(client):
    # the slashless form redirects to the trailing-slash (freezable) URL
    resp = client.get("/country/mn")
    assert resp.status_code in (301, 308)
    assert resp.headers["Location"].endswith("/country/mn/")


def test_country_unknown_404(client):
    assert client.get("/country/zz/").status_code == 404


def test_api_returns_period_view(client):
    resp = client.get("/api/country/mn/october_2025.json")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["default_period"] == "october_2025"
    ixp = next(s for s in data["sections"] if s["title"] == "IXP Crossing Analysis")
    assert ixp["plots"] == [{"url": "/plot/mn/october_2025/ixp_crossing/ixp_map.html", "caption": None}]


def test_api_security(client):
    resp = client.get("/api/security/mn.json")
    assert resp.status_code == 200
    assert "Risk narrative." in resp.get_json()["html"]


def test_plot_serves_file(client):
    resp = client.get("/plot/mn/may_2026/ixp_crossing/ixp_map.html")
    assert resp.status_code == 200
    assert "plot" in resp.get_data(as_text=True)


def test_plot_rejects_unlisted_file(client):
    # evil.html is not in the catalog allowlist — blocked by the app-level guard.
    assert client.get("/plot/mn/may_2026/ixp_crossing/evil.html").status_code == 404
    # ".." in the URL is rejected by Flask/Werkzeug URL routing before the view runs.
    assert client.get("/plot/mn/may_2026/../../etc/passwd").status_code == 404


def test_static_assets_served(client):
    assert client.get("/static/app.js").status_code == 200
    assert client.get("/static/app.css").status_code == 200


def test_country_page_embeds_initial_view(client):
    body = client.get("/country/mn/").get_data(as_text=True)
    assert 'id="initial-view"' in body
    assert 'id="months-data"' in body
    assert 'src="/static/app.js"' in body


def test_api_security_absent_country_404(client):
    # md (Moldova) is listed but has no security report dir in the fixture
    assert client.get("/api/security/md.json").status_code == 404
