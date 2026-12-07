"""RIPE Atlas validation of the school-IP pingable-proxy.

Design: pingability/docs/atlas-validation-design.md

Only two modules touch the network: ``atlas_api`` (read-only) and ``submit``
(the sole module that spends credits). Everything else is pure, so a whole
campaign can be planned and asserted offline without an API key.
"""

#: ISO-2 codes that can supply a balanced sample. See the spec for the 16
#: countries excluded and why — 5 have no Atlas probes at all.
ELIGIBLE_COUNTRIES = ("ZA", "KZ", "AL", "MD", "KE", "BA", "LK", "UZ", "MN")

#: Per-country stratum sizes.
STRATUM_SIZES = {"responsive": 50, "unresponsive": 50, "persistent": 25}

#: No single probe carries the campaign, per stage.
MAX_TARGETS_PER_PROBE = 50
