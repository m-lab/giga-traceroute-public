"""How giga_api._get reports the API's 400s."""

import io
import urllib.error

import pytest

from giga_traceroute import giga_api


def _http_400(body: bytes):
    def urlopen(req, timeout=None):
        raise urllib.error.HTTPError(req.full_url, 400, "Bad Request", {}, io.BytesIO(body))
    return urlopen


def test_not_authorized_400_is_its_own_error(monkeypatch):
    # The body GIGA sent for DJI on 2026-12-01, with a key not scoped to it.
    monkeypatch.setenv("GIGA_METER_API_KEY", "k")
    monkeypatch.setattr(giga_api.urllib.request, "urlopen", _http_400(
        b'{"statusCode":400,"message":"not authorized to access"}'))
    with pytest.raises(giga_api.CountryNotAuthorized, match="not authorized to access"):
        giga_api._get("/api/v1/measurements?country_iso3_code=DJI")


def test_other_400_is_not_an_authorization_skip_and_shows_the_body(monkeypatch):
    monkeypatch.setenv("GIGA_METER_API_KEY", "k")
    monkeypatch.setattr(giga_api.urllib.request, "urlopen", _http_400(
        b'{"statusCode":400,"message":"size must not be greater than 100"}'))
    with pytest.raises(giga_api.GigaApiError, match="size must not be") as e:
        giga_api._get("/api/v1/measurements?size=500")
    assert not isinstance(e.value, giga_api.CountryNotAuthorized)
