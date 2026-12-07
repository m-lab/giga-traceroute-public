"""Reserved top-level keys in the ``all_results`` dict.

``all_results`` is keyed by data-period label, with a few cross-period analyses
stored alongside them at the top level. Anything iterating it to enumerate
periods must skip these, or a cross-period result gets rendered as a period and
every ``results[period]["n_total"]`` lookup fails.
"""

# Cross-period analyses stored at the top level rather than under a period.
NON_PERIOD_KEYS = frozenset({
    "transit_concentration",
    "school_study_temporal",
})


def period_keys(results) -> list:
    """The data-period labels in an ``all_results`` dict, in insertion order."""
    return [k for k in results if k not in NON_PERIOD_KEYS]
