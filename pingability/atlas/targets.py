"""Strata sampling from the pingability IP-month parquet.

Two traps, both measured before this was written and both recorded in the spec:

1. Only 3.5-24% of a month's IPs survive to the next month, so targets are
   drawn from the **latest** month present. Probing a published month's list
   measures whoever holds the address now.
2. The persistent (present-in-both-months) subset is 2-3x more responsive than
   the population it came from, because persistence selects for static
   addressing and static addresses answer. It is therefore a labelled control
   stratum, never the main population.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from pingability.atlas import ELIGIBLE_COUNTRIES, STRATUM_SIZES

#: The one place the default seed is spelled out. ``sample_targets`` and
#: ``eligibility_report`` both default to this, but that only makes their
#: *unparameterized* calls agree -- see ``plan_targets`` for why an explicit,
#: possibly-mismatched seed passed to the two separately is still a hazard
#: this constant alone cannot close.
DEFAULT_SEED = 20260916


@dataclass(frozen=True)
class Target:
    """One IP the campaign will probe.

    ``proxy_responsive`` is always a definite True/False, never the proxy's
    raw NA -- see ``_verdict_to_bool`` for why NA can reach here at all and
    what it collapses to.
    """

    ip: str
    country: str
    stratum: str
    proxy_responsive: bool
    lat: float
    lon: float
    city: str


def latest_month(df: pd.DataFrame) -> pd.Timestamp:
    """The newest month present in the frame -- never a published month.

    Only 3.5-24% of a month's IPs survive to the next month, so a stale list
    measures whoever holds the address now, not the school it was published
    for.
    """
    return df["month"].max()


def proxy_verdict(df: pd.DataFrame) -> pd.Series:
    """The published rule: responsive iff at least half the month's
    measurements answered.

    Returns a nullable ``boolean`` Series. NA means the proxy has zero
    measurements for that IP (``n_ip_known == 0``) -- a real third state
    ("never observed"), not a 0/0 rounding artefact that happens to compare
    unresponsive.
    """
    known = df["n_ip_known"].astype("Float64")
    reach = df["n_reach_ip"].astype("Float64")
    return (reach / known.where(known > 0)) >= 0.5


def _verdict_to_bool(value) -> bool:
    """Collapse one nullable-boolean verdict to a definite bool.

    ``bool(pd.NA)`` raises ``TypeError``, and NA reaches here through the
    persistent stratum: it is selected by month-membership, not by verdict,
    so it is the only stratum that can draw an IP the proxy never measured
    at all. NA maps to False -- ``proxy_responsive`` answers "did the proxy
    confirm this IP as responsive", and an absent observation is not a
    confirmation. This is a deliberate, documented choice, not a silent
    default: a caller that needs to distinguish "confirmed unresponsive"
    from "never observed" should call ``proxy_verdict`` directly instead of
    reading it off a ``Target``.

    Checks ``pd.isna`` first rather than ``value is True``: a scalar pulled
    out of a nullable-``boolean`` Series is ``numpy.bool_``, and
    ``numpy.bool_(True) is True`` is False -- an identity check against the
    Python singleton silently misclassifies every real True as NA-like.
    """
    if pd.isna(value):
        return False
    return bool(value)


def _month_slices(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(current, previous) row slices: current is the latest month present,
    previous is the one before it (empty if only one month exists)."""
    months = sorted(df["month"].unique())
    current = df[df["month"] == months[-1]]
    previous = df[df["month"] == months[-2]] if len(months) > 1 else df.iloc[:0]
    return current, previous


def _pools(sub: pd.DataFrame, verdict: pd.Series,
           prev_ips: set) -> dict[str, pd.DataFrame]:
    """The three candidate pools for one country's current-month rows,
    before any dedup between them.

    Built with explicit ``fillna`` calls rather than ``verdict == True`` /
    ``verdict == False``: those comparisons propagate NA instead of False on
    a nullable-boolean Series, so an unguarded mask would either mix
    "confirmed unresponsive" together with "never observed", or drop such
    rows outright -- which one happens depends on how a given pandas version
    indexes with a boolean mask that contains NA, which is not worth
    depending on.
    """
    responsive_mask = verdict.fillna(False)
    unresponsive_mask = (~verdict).fillna(False)
    return {
        "responsive": sub[responsive_mask],
        "unresponsive": sub[unresponsive_mask],
        "persistent": sub[sub["src"].isin(prev_ips)],
    }


#: Draw order matters: responsive/unresponsive are drawn first, and
#: persistent is drawn only from what is left. See _stratum_draw.
_STRATUM_DRAW_ORDER = ("responsive", "unresponsive", "persistent")


def _stratum_draw(sub: pd.DataFrame, verdict: pd.Series, prev_ips: set,
                   seed: int) -> tuple[dict[str, pd.DataFrame], int]:
    """The actual per-stratum draw for one country's current-month rows, in
    the order it is used everywhere else: responsive and unresponsive first,
    then persistent from whichever persistent-eligible IPs are left over.

    ``persistent`` is not a partition alongside ``responsive`` /
    ``unresponsive`` -- every IP has a proxy verdict, so a persistent IP is
    necessarily also responsive or unresponsive. Drawing all three pools
    independently would let some IPs surface under two stratum labels, which
    would (a) inflate the credit cost per unique target beyond what the cost
    model prices, (b) waste a measurement submitting two arms for one IP
    from overlapping probe sets, and (c) double-count that IP's agreement
    rate in the analysis. So responsive/unresponsive are drawn first, and
    persistent is drawn only from persistent IPs not already drawn into one
    of those two -- keeping to ``sum(STRATUM_SIZES.values())`` unique
    targets per country (125, at the configured sizes).

    This makes the persistent sample a slightly non-random subset of
    persistent IPs -- specifically excluding whichever ones the earlier draw
    happened to take. That is a deliberate, accepted second-order bias: a
    duplicate target that costs real credits and double-counts in the
    analysis is worse than a persistent stratum that is not perfectly
    uniform over persistent IPs. Do not "fix" this by drawing persistent
    independently again.

    Returns ``(drawn, excluded)``: ``drawn[stratum]`` is the sub-frame that
    is (or would be) actually sampled for that stratum -- already capped at
    ``STRATUM_SIZES[stratum]`` and, for persistent, already deduplicated
    against the other two draws -- and ``excluded`` is how many
    persistent-eligible IPs were dropped from the persistent pool because
    the earlier two draws already claimed them.

    Called once per country by ``plan_targets``, which is in turn the only
    thing ``sample_targets`` and ``eligibility_report`` call -- so the two
    can never disagree about how many targets, persistent in particular, a
    country can actually supply. Sizing eligibility from the raw
    (pre-dedup) persistent pool, as an earlier version did, could report a
    country eligible with ``n_persistent >= 25`` while the actual sample
    then returned fewer than 25, because the dedup shrink was invisible to
    the report; calling this function from two independent call sites with
    two independently-supplied seeds reopens the same gap, just moved --
    see ``plan_targets`` for why the fix is one draw, not one function.
    """
    pools = _pools(sub, verdict, prev_ips)
    drawn: dict[str, pd.DataFrame] = {}
    drawn_ips: set = set()
    excluded = 0
    for stratum in _STRATUM_DRAW_ORDER:
        pool = pools[stratum]
        if stratum == "persistent" and drawn_ips:
            available = pool[~pool["src"].isin(drawn_ips)]
            excluded = len(pool) - len(available)
            pool = available
        n = min(STRATUM_SIZES[stratum], len(pool))
        drawn[stratum] = pool.sample(n=n, random_state=seed) if n else pool.iloc[:0]
        drawn_ips.update(drawn[stratum]["src"])
    return drawn, excluded


@dataclass(frozen=True)
class SamplePlan:
    """The two products of one stratified draw, computed together so they
    cannot disagree: ``targets`` is what ``sample_targets`` returns,
    ``report`` is what ``eligibility_report`` returns, for the same
    ``(df, seed)``. See ``plan_targets``.
    """

    targets: list[Target]
    report: pd.DataFrame


def plan_targets(df: pd.DataFrame, seed: int = DEFAULT_SEED,
                  countries=None) -> SamplePlan:
    """Perform the stratified draw exactly once and return both products.

    ``sample_targets`` and ``eligibility_report`` are thin wrappers over
    this function -- calling the two of them separately, with different
    seeds, is the failure mode this function exists to close. Their default
    seed literals happening to match (``DEFAULT_SEED``, spelled once) only
    makes the *unparameterized* pair agree; an operator who checks
    eligibility with ``eligibility_report(df)`` and then samples with
    ``sample_targets(df, seed=42)`` for the actual campaign gets a
    different responsive/unresponsive draw, therefore a different
    excluded-overlap set, therefore a different post-dedup persistent
    count -- reproducing the exact silent shrink ``n_persistent_excluded_
    overlap`` exists to catch, now gated by seed mismatch instead of
    pre/post-dedup confusion. Two functions computing the same draw
    independently can always drift this way, however carefully each one is
    written; this function removes the second computation, not just the
    discrepancy it happened to have. Prefer calling this directly over
    calling the two wrappers separately -- the CLI (a later module) is
    expected to; reach for the wrappers only where an existing caller
    already expects their narrower return type.

    ``countries`` restricts which countries' rows appear in ``.targets``
    (matching ``sample_targets``'s ``countries`` parameter). ``.report``
    always covers every country present in ``df`` plus every
    ``ELIGIBLE_COUNTRIES`` member, regardless of ``countries`` -- narrowing
    sampling to one country must not blind the eligibility report to the
    others.
    """
    wanted = tuple(countries) if countries is not None else ELIGIBLE_COUNTRIES
    current, previous = _month_slices(df)
    verdict = proxy_verdict(current)

    targets: list[Target] = []
    report_rows = []
    seen = set()
    for cc, idx in current.groupby("src_country").groups.items():
        seen.add(cc)
        sub = current.loc[idx]
        v = verdict.loc[idx]
        prev_ips = set(previous.loc[previous["src_country"] == cc, "src"])
        drawn, excluded = _stratum_draw(sub, v, prev_ips, seed)

        counts = {k: len(drawn[k]) for k in STRATUM_SIZES}
        short = [f"{k} ({counts[k]}/{STRATUM_SIZES[k]})"
                 for k in STRATUM_SIZES if counts[k] < STRATUM_SIZES[k]]
        report_rows.append({
            "country": cc,
            **{f"n_{k}": counts[k] for k in STRATUM_SIZES},
            "n_persistent_excluded_overlap": excluded,
            "eligible": not short and cc in ELIGIBLE_COUNTRIES,
            "reason": ("short: " + ", ".join(short)) if short
                      else ("" if cc in ELIGIBLE_COUNTRIES
                            else "not in ELIGIBLE_COUNTRIES"),
        })

        if cc not in wanted:
            continue
        for stratum, rows in drawn.items():
            if rows.empty:
                continue
            drawn_verdict = v.loc[rows.index]
            for row_id, r in rows.iterrows():
                targets.append(Target(
                    ip=r["src"], country=cc, stratum=stratum,
                    proxy_responsive=_verdict_to_bool(drawn_verdict.loc[row_id]),
                    lat=float(r["src_lat"]), lon=float(r["src_lon"]),
                    city=str(r["src_city"])))

    for cc in ELIGIBLE_COUNTRIES:
        if cc in seen:
            continue
        report_rows.append({
            "country": cc,
            **{f"n_{k}": 0 for k in STRATUM_SIZES},
            "n_persistent_excluded_overlap": 0,
            "eligible": False,
            "reason": "no rows in frame",
        })

    report = pd.DataFrame(report_rows).sort_values("country").reset_index(drop=True)
    return SamplePlan(targets=targets, report=report)


def eligibility_report(df: pd.DataFrame, seed: int = DEFAULT_SEED) -> pd.DataFrame:
    """One row per country: can it supply every stratum, and if not, which.

    A country short of a stratum is reported here rather than silently
    shrunk elsewhere -- an under-filled stratum would quietly change what
    the campaign measures. This includes every country in
    ``ELIGIBLE_COUNTRIES`` even when it has zero rows in ``df`` at all: a
    country that produced no data must still be named as ineligible, not
    simply absent from the report, since an operator reading the report has
    no way to tell "excluded" from "not evaluated" otherwise.

    A thin wrapper over ``plan_targets`` -- see its docstring for why
    calling this and ``sample_targets`` separately with mismatched seeds is
    the exact hazard this pairing exists to eliminate, and prefer
    ``plan_targets`` directly when a caller needs both products from one
    draw. ``n_persistent`` here reflects the post-dedup count
    ``sample_targets`` would actually be able to draw for the *same seed*,
    not the raw (pre-dedup) candidate count; ``n_persistent_excluded_
    overlap`` names how many persistent-eligible IPs were dropped for that
    reason.
    """
    return plan_targets(df, seed=seed).report


def sample_targets(df: pd.DataFrame, seed: int = DEFAULT_SEED,
                    countries=None) -> list[Target]:
    """Draw the three strata per eligible country, deduplicated so each IP
    appears at most once per country's target list.

    A thin wrapper over ``plan_targets`` -- see its docstring for why
    calling this and ``eligibility_report`` separately with mismatched
    seeds is the exact hazard this pairing exists to eliminate, and prefer
    ``plan_targets`` directly when a caller needs both products from one
    draw. The draw itself -- including the persistent-stratum dedup and its
    accepted second-order bias -- is ``_stratum_draw``; see its docstring.

    Seeded, so a rerun with the same seed draws the same targets and a
    campaign can be resumed; a different seed draws a different sample.
    """
    return plan_targets(df, seed=seed, countries=countries).targets
