"""Read-only RIPE Atlas HTTP access.

stdlib ``urllib`` on purpose: ``requests`` is not a project dependency and two
GETs do not justify adding one. The opener is injectable so every test runs
offline.

Nothing here spends credits. The probes endpoint is public and needs no key;
only the balance does. The key travels in the Authorization header and is
never interpolated into a URL, because URLs reach logs and exception traces.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

API = "https://atlas.ripe.net/api/v2"
REPO_ROOT = Path(__file__).resolve().parent.parent.parent


class InsufficientKeyPermissions(RuntimeError):
    """The key authenticated but lacks permission for this endpoint."""


class MissingKeyError(RuntimeError):
    """Raised when an operation needs RIPE_ATLAS_KEY and it is not set."""


class MalformedResponseError(RuntimeError):
    """Raised when the API response lacks expected structure."""


@dataclass(frozen=True)
class Probe:
    id: int
    asn: int | None
    lat: float
    lon: float
    country: str
    #: Whether the probe has IPv6 connectivity (it reports an IPv6 ASN).
    #: An IPv6 target can only be measured from a probe that has it, and
    #: 33-56% of probes in the countries this study uses do not.
    has_v6: bool = False


def load_key() -> str | None:
    """Environment first, then a gitignored .env — the GIGA_METER_API_KEY
    pattern already used in this repo. Returns None rather than raising, so
    callers can skip loudly instead of failing the process."""
    key = os.environ.get("RIPE_ATLAS_KEY")
    if key:
        return key.strip()
    env = REPO_ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "RIPE_ATLAS_KEY":
                return value.strip().strip('"').strip("'") or None
    return None


def _coords(geometry) -> tuple[float, float] | None:
    """(lon, lat) from a probe's GeoJSON ``geometry``, or None if absent.

    Atlas probes carry **no** ``latitude``/``longitude`` fields -- the
    location is a GeoJSON Point under ``geometry``, and GeoJSON orders
    coordinates **[longitude, latitude]**, the reverse of how they are
    usually written. Both facts cost a silent failure: asking for
    ``fields=latitude,longitude`` returns rows without them, so every probe
    was dropped as location-less and each country came back with zero
    probes; and reading the pair in the obvious order would have placed
    every probe somewhere else entirely without erroring.
    """
    if not isinstance(geometry, dict):
        return None
    pair = geometry.get("coordinates")
    if not isinstance(pair, (list, tuple)) or len(pair) < 2:
        return None
    if pair[0] is None or pair[1] is None:
        return None
    return float(pair[0]), float(pair[1])


class AtlasClient:
    def __init__(self, key: str | None = None,
                 opener: Callable[[str], bytes] | None = None):
        self._key = key
        self._opener = opener or self._default_opener

    def _default_opener(self, url: str) -> bytes:
        req = urllib.request.Request(url)
        if self._key:
            req.add_header("Authorization", f"Key {self._key}")
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()

    def _get(self, url: str) -> dict:
        return json.loads(self._opener(url))

    def connected_probes(self, country: str) -> list[Probe]:
        """Every currently-connected public probe in a country.

        status=1 is 'Connected'. A probe with no coordinates cannot be ranked
        by distance, so it is dropped here rather than crashing selection.
        Raises MalformedResponseError if the response lacks a 'results' key.
        """
        url = (f"{API}/probes/?country_code={country}&status=1&is_public=true"
               "&page_size=500&fields=id,asn_v4,asn_v6,geometry,country_code")
        response = self._get(url)
        if "results" not in response:
            raise MalformedResponseError(
                f"Probes endpoint did not return 'results' key for {country}")
        out = []
        for p in response.get("results", []):
            point = _coords(p.get("geometry"))
            if point is None:
                continue
            lon, lat = point
            out.append(Probe(
                id=int(p["id"]), asn=p.get("asn_v4"), lat=lat, lon=lon,
                country=p.get("country_code") or country,
                has_v6=bool(p.get("asn_v6"))))
        return out

    def credit_balance(self) -> int:
        """The account's live credit balance.

        Needs a key whose permissions include reading credits. A key scoped
        only to measurement creation gets HTTP 403 here, which is worth
        translating: the raw urllib traceback says nothing about which
        permission is missing, and the balance is what the spend guard
        evaluates, so a bare 403 reads as "the tool is broken" rather than
        "your key cannot see this".
        """
        if not self._key:
            raise MissingKeyError(
                "RIPE_ATLAS_KEY is not set; cannot read the credit balance")
        try:
            return int(self._get(f"{API}/credits").get("current_balance", 0))
        except urllib.error.HTTPError as exc:
            if exc.code in (401, 403):
                raise InsufficientKeyPermissions(
                    "RIPE_ATLAS_KEY was accepted but is not permitted to read "
                    "the credit balance (HTTP "
                    f"{exc.code} from {API}/credits). Grant the key a "
                    "credits/account permission at "
                    "https://atlas.ripe.net/keys/, or create a second key "
                    "that has one. The spend guard cannot run without a live "
                    "balance, and submission is refused rather than "
                    "proceeding blind.") from exc
            raise
