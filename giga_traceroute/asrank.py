"""CAIDA AS Rank name lookup — fills ASN names the traceroute data lacks.

Many transit/hop ASNs have no name in the HERMES-enriched data, so plots show
"AS12345 (Unknown)". This module fills those gaps from CAIDA's AS Rank v2
GraphQL API, using the organization name (``organization.orgName``). Results are
cached to a local JSON file so repeat runs — and the other 27 case studies —
don't re-query. Data-derived and curated names always take priority; AS Rank is
a fallback only. Network/API failure degrades gracefully: whatever is cached is
used and any still-missing names are left untouched.

The cache stores misses (as null) too, so an ASN AS Rank cannot name is not
re-queried every run.
"""
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

ASRANK_ENDPOINT = "https://api.asrank.caida.org/v2/graphql"
DEFAULT_CACHE = "output/cache/asrank_names.json"
_BATCH = 40          # ASNs per GraphQL request (aliased sub-queries)
_TIMEOUT = 25        # seconds per request


def _load_cache(path: str) -> dict:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _save_cache(path: str, cache: dict) -> None:
    """Atomic write (temp + os.replace) so concurrent regen workers reading the
    cache never see a half-written file."""
    try:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(p.suffix + f".tmp.{os.getpid()}")
        tmp.write_text(json.dumps(cache), encoding="utf-8")
        os.replace(tmp, p)
    except OSError:
        pass


def _query_batch(asns, field: str) -> dict:
    """One AS Rank request for a batch of ASNs via GraphQL aliases.

    Returns {str(asn): name_or_None}. Prefers ``field`` (orgName by default),
    falling back to the other of orgName/asnName when the preferred is empty.
    """
    parts = [f'a{a}: asn(asn:"{a}") {{ asnName organization {{ orgName }} }}'
             for a in asns]
    query = "{ " + " ".join(parts) + " }"
    body = json.dumps({"query": query}).encode()
    req = urllib.request.Request(
        ASRANK_ENDPOINT, data=body,
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=_TIMEOUT) as resp:
        payload = json.loads(resp.read().decode())
    data = payload.get("data") or {}
    out = {}
    for a in asns:
        node = data.get(f"a{a}")
        if not node:
            out[str(a)] = None
            continue
        org = (node.get("organization") or {}).get("orgName")
        asn_name = node.get("asnName")
        primary, secondary = (org, asn_name) if field == "orgName" else (asn_name, org)
        out[str(a)] = (primary or secondary) or None
    return out


def lookup_asn_names_from_asrank(asns, cache_path: str = DEFAULT_CACHE,
                                 field: str = "orgName") -> dict:
    """Return {int asn: name} for ASNs AS Rank can name. Cached across runs;
    ASNs AS Rank cannot name are cached as misses and omitted from the result."""
    want = sorted({int(a) for a in asns if a is not None})
    if not want:
        return {}
    cache = _load_cache(cache_path)
    missing = [a for a in want if str(a) not in cache]
    if missing:
        fetched = False
        for i in range(0, len(missing), _BATCH):
            chunk = missing[i:i + _BATCH]
            try:
                cache.update(_query_batch(chunk, field))
                fetched = True
            except (urllib.error.URLError, TimeoutError, ValueError, OSError) as e:
                print(f"Warning: AS Rank lookup failed ({e}); using cache only")
                break
        if fetched:
            _save_cache(cache_path, cache)
    return {a: cache[str(a)] for a in want if cache.get(str(a))}


def asn_label(asn, name=None, cc=None) -> str:
    """A display label for an ASN that is never "Unknown".

    ``AS<n> (Name, CC)``, dropping the name and/or country when either is
    missing, down to a bare ``AS<n>`` when nothing is known. "Unknown" and the
    "??" country placeholder are treated as missing, so a nameless (private /
    unrouted) ASN shows as just its number rather than "AS<n> (Unknown)".
    """
    name = None if (not name or str(name) == "Unknown") else str(name)
    cc = None if (not cc or str(cc) == "??") else str(cc)
    inside = ", ".join(x for x in (name, cc) if x)
    return f"AS{int(asn)} ({inside})" if inside else f"AS{int(asn)}"


def has_name(n) -> bool:
    """A usable ASN name: a non-blank string.

    Not merely truthy. A missing name can arrive as ``NaN``, which is a truthy
    float: pandas 3 returns it where pandas 2 returned ``None`` (from a
    groupby-agg over an all-null group). Treating it as a name skipped the AS
    Rank fill and crashed ``(name or '?')[:20]`` in ixp_crossing and
    school_performance for every country in CI, which installs pandas 3.
    """
    return isinstance(n, str) and bool(n.strip())


def fill_missing_asn_names(names: dict, asns, cache_path: str = DEFAULT_CACHE,
                           field: str = "orgName", transform=None) -> dict:
    """Fill AS Rank names into ``names`` for any asn in ``asns`` that lacks a
    truthy name. Existing (data-derived / curated) names are never overwritten.

    ``transform`` optionally post-processes each AS Rank name before storing
    (e.g. a display-shortening function). Keys are ints. Returns ``names``.
    """
    have = {int(a) for a, n in names.items() if has_name(n)}
    need = [a for a in asns if a is not None and int(a) not in have]
    for asn, name in lookup_asn_names_from_asrank(need, cache_path, field).items():
        if not has_name(names.get(asn)):
            names[asn] = transform(name) if transform else name
    return names
