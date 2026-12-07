"""
GIGA Meter API client — school identity for traceroute measurements
====================================================================

The traceroute corpus keys everything by ``client_ip``. GIGA's own Meter
backend keys everything by ``giga_id_school``. The bridge between them is the
**M-Lab NDT test UUID**, which both sides carry:

    traceroute parquet ``id``  ==  GIGA Meter API ``UUID``  ->  ``giga_id_school``

That is an exact per-measurement join, not an IP match, so it is immune to the
NAT/DHCP ambiguity that makes ``client_ip`` a poor school proxy.

What the API actually exposes
-----------------------------
Access is tiered by API-key category (see ``category.config.ts`` in
``unicef/giga-meter-backend``). This project's key reaches four GETs:

    /api/v1/dailycheckapp_countries   ISO2 <-> ISO3 <-> internal country_id
    /api/v1/dailycheckapp_schools     registered schools (giga_id_school + device)
    /api/v1/measurements              one row per speed test: UUID + giga_id_school
    /api/v1/metrics                   global counts

Everything else (``/public/*``, ``/admin/*``, ``/ip-metadata/*``,
``/connectivity``, ``/measurements/v2``, ``/ping-aggregation/*``) returns 403.

The key started on the PUBLIC tier, which strips ``ip_address`` and
``school_id``. Since 2026-10-02 it returns both (and ``ClientInfo.IP``). The
UUID join is still the route for attribution, and this module still does not
write IPs: ``_flatten_measurement`` and ``fetch_registered_schools`` keep an
explicit list of fields. ``fetch_giga_registry --probe`` reports which identity
fields the current key exposes.

Snapshot, don't hammer
----------------------
``fetch_or_load_registry`` writes one parquet per country-period under
``output/cache/giga_api/`` and reuses it. Downstream code never sees HTTP: if
GIGA later exposes this as a BigQuery table, only this module changes.

Privacy
-------
The measurements and schools endpoints return device-identifying fields
(``windows_username``, ``installed_path``, ``mac_address``, ``user_id``,
``BrowserID``, ``device_hardware_id``). None of them are needed to attribute a
traceroute to a school, so ``_PII_FIELDS`` is dropped before anything is
written to disk. Snapshots are safe to archive; they are not safe to publish —
see ``GIGA_EXCLUDE_SCHOOLS``.

Credentials
-----------
``GIGA_METER_API_KEY`` (and optionally ``GIGA_METER_API_BASE``) from the
environment, or from a ``.env`` at the repo root. With no key the module is
inert: ``available()`` is False and every fetch returns ``None``, which is what
lets the analysis degrade to "section omitted" rather than crash.
"""

from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Optional

import pandas as pd

DEFAULT_BASE = "https://uni-ooi-giga-meter-backend.azurewebsites.net"

# Max records the API returns per request (documented cap on /measurements).
PAGE_SIZE = 100

# Refuse to page forever. 100 rec/page, so this is 500k measurements — well
# past any normal country-month, but it stops a misconfigured range from
# spinning. UZ is the one country that can legitimately approach this; see
# case_studies/uzbekistan/README.md.
MAX_PAGES = 5000

# Dropped before anything touches disk — device/user identifiers we have no
# analytical use for.
_PII_FIELDS = {
    "windows_username", "installed_path", "mac_address", "user_id",
    "BrowserID", "device_hardware_id", "network_information",
}

# `wifi_connections` is NOT dropped wholesale — its radio fields (band, PHY,
# signal, rate, security) are the input to the Wi-Fi study. Only the
# identifying members of each entry are discarded, in `_wifi_features`:
#
#   ssid   names the network, and often the place or person ("Rash's iPhone")
#   bssid  is the access point's MAC — WiFi-positioning databases map it to a
#          precise physical location, so it is the strongest identifier here
#   id     a per-connection UUID with no analytical use
#   iface  usually "Wi-Fi", but observed carrying "Matuatabu Primary" and
#          "Univision _HUDS", i.e. it leaks the same thing ssid does
#
# The SSID is read once, before being dropped, to derive a hotspot flag; the
# string itself never reaches disk.
_WIFI_IDENTIFYING = {"ssid", "bssid", "id", "iface"}

# Handset and tethering markers that identify an SSID as a phone hotspot
# rather than school Wi-Fi. Matched case-insensitively, on WORD BOUNDARIES:
# a bare substring match reads "UNITEL-453086" — a Mongolian ISP's router SSID
# — as the handset brand "itel", which mislabelled 30 of 618 sampled entries
# as hotspots. Anchoring fixes that while still catching "UNITEL" never being
# a handset.
#
# This is a heuristic and a LOWER bound in both directions: it cannot see a
# hotspot named "Bagsh", and mangled non-ASCII SSIDs ("Ariuka-D<?> S24 Ultra")
# defeat brand matching. Treat the resulting share as "at least this many".
# Long enough to be unambiguous, so matched anywhere in the string — this is
# what catches run-together names like "AndroidHotspot7339", which a
# word-boundary match would miss.
_HOTSPOT_SUBSTRINGS = (
    "iphone", "galaxy", "redmi", "xiaomi", "huawei", "android", "hotspot",
    "realme", "oneplus", "infinix", "motorola", "samsung", "tethering",
    "z flip", "z fold",
)

# Short or word-like, so anchored to word boundaries to avoid swallowing
# unrelated names ("UNITEL" is not "itel"; "Motown" is not "moto").
_HOTSPOT_WORDS = (
    "itel", "moto", "vivo", "oppo", "poco", "honor", "pixel", "tecno",
    "nokia", "mi phone",
)

_HOTSPOT_MARKERS = _HOTSPOT_SUBSTRINGS + _HOTSPOT_WORDS

_HOTSPOT_RE = re.compile(
    "|".join(
        [re.escape(m) for m in _HOTSPOT_SUBSTRINGS]
        + [r"\b" + re.escape(m) + r"\b" for m in _HOTSPOT_WORDS]
    ),
    re.IGNORECASE,
)

_ENV_LOADED = False
_COUNTRIES_CACHE: Optional[list[dict]] = None


# ── credentials ───────────────────────────────────────────────────────────

def _load_dotenv() -> None:
    """Read a repo-root .env into os.environ without clobbering real env vars."""
    global _ENV_LOADED
    if _ENV_LOADED:
        return
    _ENV_LOADED = True
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        os.environ.setdefault(key.strip(), val.strip())


def api_base() -> str:
    _load_dotenv()
    return os.environ.get("GIGA_METER_API_BASE", DEFAULT_BASE).rstrip("/")


def api_key() -> Optional[str]:
    _load_dotenv()
    key = os.environ.get("GIGA_METER_API_KEY", "").strip()
    return key or None


def available() -> bool:
    """Whether a key is configured. False makes every fetch a no-op."""
    return api_key() is not None


def offline() -> bool:
    """Whether analysis code may hit the API, or must use snapshots only.

    Set ``GIGA_REGISTRY_OFFLINE=1`` for corpus-wide runs. Spec §7 of the
    monthly-refresh design is explicit that the per-country jobs read the
    snapshot and never the API: one consistent registry version per run, and no
    N-way hammering of GIGA. It also stops a country with no snapshot — UZ,
    whose share of the corpus makes paging impractical — from silently kicking
    off an hours-long fetch in the middle of a batch.
    """
    _load_dotenv()
    raw = os.environ.get("GIGA_REGISTRY_OFFLINE", "")
    return raw.strip().lower() in ("1", "true", "yes", "on")


# ── transport ─────────────────────────────────────────────────────────────

class GigaApiError(RuntimeError):
    pass


class CountryNotAuthorized(GigaApiError):
    """The key is valid but not scoped to this country.

    GIGA answers HTTP 400 ``not authorized to access``, not 403, so it reads
    like a bad parameter. Seen 2026-12-01 for Djibouti, a day after GIGA added
    it to dailycheckapp_countries: new countries are listed before a key is
    granted them, so callers looping over that list should skip, not stop.
    """


def _error_message(e: urllib.error.HTTPError) -> str:
    """The ``message`` of an error response, or its raw text."""
    try:
        text = e.read().decode("utf-8", "replace")
    except Exception:  # noqa: BLE001 — the body is a diagnostic, never required
        return ""
    try:
        return str(json.loads(text).get("message", text))
    except (ValueError, AttributeError):
        return text.strip()[:200]


def _get(path: str, *, timeout: int = 120, retries: int = 3):
    """GET a path, returning the decoded ``data`` payload.

    Retries transient failures with linear backoff. A 401/403 is *not*
    transient — it means the key is wrong or the endpoint is above this key's
    tier — so it raises immediately.
    """
    key = api_key()
    if key is None:
        raise GigaApiError("GIGA_METER_API_KEY is not set")

    url = api_base() + path
    req = urllib.request.Request(
        url, headers={"accept": "application/json", "Authorization": f"Bearer {key}"}
    )
    last = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            if isinstance(body, dict) and body.get("success") is False:
                raise GigaApiError(f"{path}: {body.get('message')}")
            return body.get("data") if isinstance(body, dict) else body
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                raise GigaApiError(
                    f"{path}: HTTP {e.code} — key lacks access to this endpoint"
                ) from e
            if e.code == 400:
                # Permanent rejection, not flakiness — retrying just wastes time.
                # The body says which kind: "not authorized to access" for a
                # country outside the key's scope, otherwise e.g. Sri Lanka,
                # whose `code_iso3` is empty in dailycheckapp_countries, so
                # `country_iso3_code=LKA` is unresolvable.
                message = _error_message(e)
                if "not authorized" in message.lower():
                    raise CountryNotAuthorized(
                        f"{path}: HTTP 400 {message!r} — the key is not "
                        f"authorized for this country"
                    ) from e
                raise GigaApiError(
                    f"{path}: HTTP 400 {message!r} — the API rejected these "
                    f"parameters. Usual causes: size above the documented max "
                    f"of {PAGE_SIZE}, or a country whose ISO3 is unregistered "
                    f"on GIGA's side (LK has an empty code_iso3, so LKA is "
                    f"unresolvable)"
                ) from e
            last = e
        except Exception as e:  # noqa: BLE001 — network flakiness, retry
            last = e
        if attempt < retries - 1:
            time.sleep(2 * (attempt + 1))
    raise GigaApiError(f"{path}: {last}")


def _strip_pii(rec: dict) -> dict:
    return {k: v for k, v in rec.items() if k not in _PII_FIELDS}


# ── country lookup ────────────────────────────────────────────────────────

def fetch_countries() -> list[dict]:
    """All countries with at least one registered Giga Meter school."""
    global _COUNTRIES_CACHE
    if _COUNTRIES_CACHE is None:
        _COUNTRIES_CACHE = _get("/api/v1/dailycheckapp_countries/all") or []
    return _COUNTRIES_CACHE


def iso3_for(country_code: str) -> Optional[str]:
    """Map an ISO2 country code to ISO3 using the API's own country list."""
    cc = (country_code or "").upper()
    for c in fetch_countries():
        if (c.get("code") or "").upper() == cc:
            return c.get("code_iso3")
    return None


# ── measurements ──────────────────────────────────────────────────────────

def _text(v):
    """Coerce an API value to a string column.

    ``ClientInfo.ASN`` and friends are usually strings but occasionally arrive
    as dicts or lists for a minority of records. Left alone, that makes the
    whole column an ``object`` of mixed types and parquet refuses to write it.
    """
    if v is None or isinstance(v, str):
        return v
    if isinstance(v, (dict, list)):
        return json.dumps(v, separators=(",", ":"), sort_keys=True)
    return str(v)


def _asn_text(v):
    """``ClientInfo.ASN`` normalized to an ``"AS####"`` string.

    Almost always already that string, but a small minority of records (3 of
    6,231 for MN July 2026) carry the raw ipinfo.io ASN object instead —
    ``{"asn": "AS55805", "name": ..., "route": ..., "domain": ...}`` — because
    the client stored the lookup without flattening it. Unwrap to ``asn`` so
    the column stays usable rather than becoming JSON for those rows.
    """
    if isinstance(v, dict):
        return _text(v.get("asn"))
    return _text(v)


def _num(v):
    """Coerce to float, or None when the API sends something non-numeric."""
    if v is None or isinstance(v, bool):
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _wifi_band(freq_mhz) -> Optional[str]:
    """Radio band from the centre frequency in MHz."""
    f = _num(freq_mhz)
    if f is None:
        return None
    if 2400 <= f < 2500:
        return "2.4 GHz"
    if 4900 <= f < 5900:
        return "5 GHz"
    if 5925 <= f <= 7125:
        return "6 GHz"
    return None


def _wifi_security(raw) -> Optional[str]:
    """Normalize the security string to a comparable generation.

    The client reports variants like "WPA3-Personal  (H2E)" and
    "WPA2-Enterprise"; collapsing to the generation is what makes an estate
    comparable across countries. WPA (v1) and WEP are folded into a single
    "WPA/WEP (legacy)" bucket since both are broken.
    """
    s = _text(raw)
    if s is None:
        return None
    u = s.upper()
    if "WPA3" in u:
        return "WPA3"
    if "WPA2" in u:
        return "WPA2"
    if "WEP" in u or "WPA" in u:
        return "WPA/WEP (legacy)"
    if "OPEN" in u or u in ("NONE", "UNSECURED"):
        return "Open"
    return s


def _wifi_features(rec: dict) -> dict:
    """Radio characteristics of the active Wi-Fi link, identifiers removed.

    Records carry at most one entry (verified across MN/AL/FJ: 377 of 377
    Wi-Fi records had exactly one), so the first is the active connection.
    Note that the client's ``quality`` field is exactly ``2*(signalLevel+100)``
    — the same variable rescaled — so only the dBm value is kept; treating them
    as two predictors would double-count one measurement.
    """
    conns = rec.get("wifi_connections")
    if not isinstance(conns, list) or not conns:
        return {"wifi_present": False}
    ap = conns[0]
    if not isinstance(ap, dict):
        return {"wifi_present": False}

    ssid = ap.get("ssid")
    return {
        "wifi_present": True,
        "wifi_phy": _text(ap.get("type")),
        "wifi_band": _wifi_band(ap.get("frequency")),
        "wifi_freq_mhz": _num(ap.get("frequency")),
        "wifi_channel": _num(ap.get("channel")),
        "wifi_tx_rate_mbps": _num(ap.get("txRate")),
        "wifi_signal_dbm": _num(ap.get("signalLevel")),
        "wifi_security": _wifi_security(ap.get("security")),
        "wifi_adapter": _text(ap.get("model")),
        # Derived from the SSID, which is then discarded. A hotspot means the
        # test measured a cellular link, not the school's connection.
        "wifi_hotspot_like": bool(
            _HOTSPOT_RE.search(ssid)) if isinstance(ssid, str) else False,
    }


def _flatten_measurement(rec: dict) -> dict:
    """One API measurement -> one flat row keyed by the NDT UUID."""
    client = rec.get("ClientInfo") or {}
    server = rec.get("ServerInfo") or {}
    if not isinstance(client, dict):
        client = {}
    if not isinstance(server, dict):
        server = {}
    return {
        "uuid": _text(rec.get("UUID")),
        "giga_id_school": _text(rec.get("giga_id_school")),
        "timestamp": _text(rec.get("Timestamp")),
        "country_code": _text(rec.get("country_code")),
        "trigger": _text(rec.get("Notes")),
        "source": _text(rec.get("source")),
        "app_version": _text(rec.get("app_version")),
        "device_type": _text(rec.get("DeviceType")),
        "api_download_kbps": _num(rec.get("Download")),
        "api_upload_kbps": _num(rec.get("Upload")),
        "api_latency_ms": _num(rec.get("Latency")),
        "client_asn": _asn_text(client.get("ASN")),
        "client_isp": _text(client.get("ISP")),
        "client_city": _text(client.get("City")),
        "client_region": _text(client.get("Region")),
        "client_country": _text(client.get("Country")),
        "client_lat": _num(client.get("Latitude")),
        "client_lon": _num(client.get("Longitude")),
        "server_url": _text(server.get("URL") or server.get("FQDN")),
        "server_city": _text(server.get("City")),
        "server_country": _text(server.get("Country")),
        "location_flagged": bool(rec.get("detected_location_is_flagged"))
        if rec.get("detected_location_is_flagged") is not None else None,
        "location_distance_km": _num(rec.get("detected_location_distance")),
        **_wifi_features(rec),
    }


def _iter_measurement_records(iso3: str, date_start: str, date_end: str,
                              *, verbose: bool = True):
    """Raw ``/measurements`` records for a country, oldest first, PII stripped.

    Dates are inclusive ``YYYY-MM-DD``. The API supports only a single
    ``filterBy``/``filterCondition``/``filterValue`` triple, so the lower bound
    is pushed to the server and paging stops once a page passes ``date_end``;
    callers still trim to the window.
    """
    start_iso = f"{date_start}T00:00:00.000Z"
    end_iso = f"{date_end}T23:59:59.999Z"
    page = n = 0
    while page < MAX_PAGES:
        q = urllib.parse.urlencode({
            "size": PAGE_SIZE,
            "page": page,
            "country_iso3_code": iso3,
            "orderBy": "timestamp",
            "filterBy": "timestamp",
            "filterCondition": "gte",
            "filterValue": start_iso,
        })
        batch = _get(f"/api/v1/measurements?{q}") or []
        if not batch:
            return
        for r in batch:
            yield _strip_pii(r)
        n += len(batch)
        last_ts = batch[-1].get("Timestamp") or ""
        if last_ts > end_iso:
            return
        page += 1
        if verbose and page % 25 == 0:
            print(f"    ... {n:,} measurements ({page} pages)")
    print(f"  !! {iso3}: hit the {MAX_PAGES}-page cap; result is truncated")


def _trim_window(df: pd.DataFrame, date_start: str, date_end: str) -> pd.DataFrame:
    """Keep rows inside the window, one per UUID.

    The server filter is one-sided, and offset paging over a live table can
    repeat a row if one is inserted mid-scan.
    """
    if df.empty:
        return df
    start_iso = f"{date_start}T00:00:00.000Z"
    end_iso = f"{date_end}T23:59:59.999Z"
    df = df[df["uuid"].notna()]
    df = df[(df["timestamp"] >= start_iso) & (df["timestamp"] <= end_iso)]
    return df.drop_duplicates(subset="uuid").reset_index(drop=True)


def fetch_measurements(iso3: str, date_start: str, date_end: str,
                       *, verbose: bool = True) -> pd.DataFrame:
    """Every Giga Meter measurement for a country in ``[date_start, date_end]``.

    Dates are inclusive ``YYYY-MM-DD``. Rows are flattened by
    ``_flatten_measurement``, which keeps an explicit list of fields: no IP
    address is ever included, so the result is safe to snapshot.
    """
    flat = [_flatten_measurement(r)
            for r in _iter_measurement_records(iso3, date_start, date_end,
                                               verbose=verbose)]
    return _trim_window(pd.DataFrame(flat), date_start, date_end)


def fetch_measurement_ips(iso3: str, date_start: str, date_end: str,
                          *, verbose: bool = True) -> pd.DataFrame:
    """UUID, school and client IP for each measurement in the window.

    Needs a key category that returns ``ip_address`` (GIGA_APPS or above; this
    project's key since 2026-10-02). Unlike ``fetch_measurements`` the result
    holds client IP addresses: keep it in memory and **never snapshot it** to
    ``output/cache/giga_api/``, which the CI uploads as an artifact. It exists to
    fill ``hermes_union.giga_school_ips`` (``scripts/fill_giga_school_ips.py``).
    """
    rows = [{
        "uuid": _text(r.get("UUID")),
        "giga_id_school": _text(r.get("giga_id_school")),
        "timestamp": _text(r.get("Timestamp")),
        "ip_address": _text(r.get("ip_address")),
    } for r in _iter_measurement_records(iso3, date_start, date_end,
                                         verbose=verbose)]
    return _trim_window(
        pd.DataFrame(rows, columns=["uuid", "giga_id_school", "timestamp", "ip_address"]),
        date_start, date_end)


def fetch_registered_schools(iso3: str) -> pd.DataFrame:
    """Schools registered on Giga Meter for a country (the coverage denominator).

    This is registration, not activity: a school appears here once the app is
    installed, whether or not it ever produced a measurement.
    """
    rows: list[dict] = []
    page = 0
    while page < MAX_PAGES:
        q = urllib.parse.urlencode(
            {"size": PAGE_SIZE, "page": page, "country_iso3_code": iso3}
        )
        batch = _get(f"/api/v1/dailycheckapp_schools?{q}") or []
        if not batch:
            break
        rows.extend(_strip_pii(r) for r in batch)
        page += 1

    df = pd.DataFrame(rows)
    if df.empty:
        return df
    keep = [c for c in ("giga_id_school", "country_code", "os", "app_version",
                        "is_blocked", "is_active", "created_at") if c in df.columns]
    return df[keep].drop_duplicates(subset="giga_id_school").reset_index(drop=True)


# ── snapshot cache ────────────────────────────────────────────────────────

def _slug(text: str) -> str:
    return (text.lower().replace(" ", "_").replace("(", "").replace(")", "")
            .replace("+", "plus").replace("/", "-"))


def snapshot_path(country_code: str, period_label: str,
                  cache_dir: str = "output/cache/giga_api") -> Path:
    return Path(cache_dir) / f"giga_api_{country_code.upper()}_{_slug(period_label)}.parquet"


def fetch_or_load_registry(country_code: str, period_label: str,
                           date_start: Optional[str], date_end: Optional[str],
                           *, iso3: Optional[str] = None,
                           cache_dir: str = "output/cache/giga_api",
                           refresh: bool = False,
                           verbose: bool = True) -> Optional[pd.DataFrame]:
    """Registry snapshot for one country-period, fetching it if not cached.

    Returns ``None`` — never raises — when the study cannot run: no API key, no
    date range on the period, no ISO3 mapping, or an API failure. Callers treat
    ``None`` as "omit the school section".
    """
    path = snapshot_path(country_code, period_label, cache_dir)
    if path.exists() and not refresh:
        try:
            return pd.read_parquet(path)
        except Exception as e:  # noqa: BLE001 — a corrupt cache should refetch
            print(f"  !! unreadable snapshot {path} ({e}); refetching")

    if offline():
        if verbose:
            print(f"  GIGA registry: no snapshot for {country_code} "
                  f"'{period_label}' and GIGA_REGISTRY_OFFLINE is set — "
                  f"skipping school study")
        return None
    if not available():
        if verbose:
            print("  GIGA registry: GIGA_METER_API_KEY not set — skipping school study")
        return None
    if not (date_start and date_end):
        if verbose:
            print(f"  GIGA registry: period '{period_label}' has no date range — skipping")
        return None

    try:
        code3 = iso3 or iso3_for(country_code)
        if not code3:
            print(f"  GIGA registry: no ISO3 for {country_code} in the API's country "
                  f"list (country may not be on Giga Meter) — skipping")
            return None
        if verbose:
            print(f"  GIGA registry: fetching {code3} {date_start}..{date_end} ...")
        df = fetch_measurements(code3, date_start, date_end, verbose=verbose)
    except GigaApiError as e:
        print(f"  !! GIGA registry fetch failed: {e} — skipping school study")
        return None

    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(path, index=False)
    if verbose:
        n_schools = df["giga_id_school"].nunique() if not df.empty else 0
        print(f"  GIGA registry: {len(df):,} measurements, {n_schools} schools -> {path}")
    return df
