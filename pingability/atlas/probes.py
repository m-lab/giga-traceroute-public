"""Near and far probe selection.

"Near" is bounded by what Atlas and the data can actually deliver: probe
coverage is thin (5 of the 25 GIGA countries have none at all) and target
geolocation is city-level. So near means nearest-available-in-country, the
distance is recorded per pick, and the analysis stratifies on it rather than
pretending every near probe is equally near.

Selection prefers a probe outside the target's own ASN — an intra-AS path
would not exercise the domestic path the contrast is about.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from pingability.atlas import MAX_TARGETS_PER_PROBE

EARTH_RADIUS_KM = 6371.0088


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lon2 - lon1)
    a = (math.sin(dp / 2) ** 2
         + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2)
    # Clamp to [0, 1] to prevent domain error on near-antipodal points
    # where floating-point rounding may make a > 1.0
    a = min(1.0, a)
    return 2 * EARTH_RADIUS_KM * math.asin(math.sqrt(a))


@dataclass(frozen=True)
class ProbePick:
    probe_id: int
    arm: str
    distance_km: float
    asn: int | None
    #: The Atlas measurement this pick was actually submitted under. Unknown
    #: at selection time (Atlas assigns the id on creation), so it defaults
    #: to None here and is filled in afterwards -- see
    #: ``compare.build_cells``, which needs it because a probe_id alone
    #: cannot disambiguate arm once near and far pools legitimately overlap
    #: (e.g. a country with a domestic M-Lab site draws both arms from the
    #: same country).
    measurement_id: int | None = None


def _rank(lat, lon, pool, n, load, arm, avoid_asn=None,
          require_v6=False):
    """Closest first, capacity respected, same-ASN demoted rather than
    excluded — in a thin country it may be all there is. Ties on distance
    are broken by probe ID for determinism."""
    scored = []
    for p in pool:
        if load.get(p.id, 0) >= MAX_TARGETS_PER_PROBE:
            continue
        # An IPv6 target is unreachable from an IPv4-only probe; Atlas
        # rejects the measurement outright rather than returning a
        # non-response, so this is a hard filter, not a preference.
        if require_v6 and not getattr(p, "has_v6", False):
            continue
        km = haversine_km(lat, lon, p.lat, p.lon)
        same_asn = avoid_asn is not None and p.asn == avoid_asn
        scored.append((same_asn, km, p.id, p))
    scored.sort(key=lambda t: (t[0], t[1], t[2]))
    picks = []
    for _, km, _, p in scored[:n]:
        load[p.id] = load.get(p.id, 0) + 1
        picks.append(ProbePick(probe_id=p.id, arm=arm,
                               distance_km=km, asn=p.asn))
    return picks


def select_near(target, pool, n, load, target_asn=None,
                require_v6=False) -> list[ProbePick]:
    return _rank(target.lat, target.lon, pool, n, load, "near",
                 target_asn, require_v6)


def select_far(reference, pool, n, load,
               require_v6=False) -> list[ProbePick]:
    return _rank(reference.lat, reference.lon, pool, n, load, "far",
                 None, require_v6)
