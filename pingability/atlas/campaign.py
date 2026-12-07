"""Assembles targets, probes and measurement specs into a costed plan.

Nothing here touches the network. A campaign can be built, costed and printed
with no API key, which is what makes ``--dry-run`` the safe default.
"""

from __future__ import annotations

import ipaddress
from dataclasses import dataclass, field

from pingability.atlas import credits, probes as probe_sel

STAGE1_PROBES_PER_ARM = 2
STAGE2_PROBES_PER_ARM = 3
STAGE2_PING_RUNS = 12
STAGE2_MAX_TARGETS = 200


@dataclass(frozen=True)
class Assignment:
    target: object
    picks: list = field(default_factory=list)


@dataclass(frozen=True)
class Campaign:
    stage: int
    assignments: list
    specs: list
    #: country -> count of targets with no usable probes at all (excluded
    #: from ``assignments`` entirely).
    dropped: dict = field(default_factory=dict)
    #: country -> count of targets that were assigned, but with fewer
    #: probes than the stage asked for in at least one arm (pool partly
    #: exhausted). These targets ARE in ``assignments``.
    degraded: dict = field(default_factory=dict)
    #: country -> count of targets with a reference (so a far arm is
    #: structurally expected) but no probe pool at all for the reference's
    #: ``server_country`` -- no Atlas coverage where M-Lab measured from.
    #: This is NOT pool exhaustion (there is nothing to exhaust) and must
    #: not be folded into ``degraded``, which would understate how thin the
    #: gap is by making it look like a partly-provisioned campaign rather
    #: than a structurally far-arm-less one. These targets ARE in
    #: ``assignments`` (near-only).
    no_far_coverage: dict = field(default_factory=dict)

    def credits(self) -> int:
        return credits.campaign_credits(self.specs)


@dataclass(frozen=True)
class _AssignResult:
    assignments: list
    dropped: dict
    degraded: dict
    no_far_coverage: dict
    #: total near/far picks actually handed out, across every assignment.
    #: Costing must be built from these, not from ``per_arm * n_targets``
    #: -- that product assumes every target got a full house in both arms,
    #: which is false the moment a pool is partly exhausted.
    n_near: int
    n_far: int


def is_ipv6(ip: str) -> bool:
    """True for an IPv6 target address. Unparseable addresses read as IPv4
    so they reach Atlas and fail loudly there rather than being silently
    reclassified here."""
    try:
        return ipaddress.ip_address(ip).version == 6
    except ValueError:
        return False


def _assign(targets_, probe_pools, references, per_arm) -> _AssignResult:
    load: dict[int, int] = {}
    out = []
    dropped: dict[str, int] = {}
    degraded: dict[str, int] = {}
    no_far_coverage: dict[str, int] = {}
    n_near = 0
    n_far = 0
    for t in targets_:
        near_pool = probe_pools.get(t.country, [])
        # target_asn stays None: the pingability parquet carries no ASN column,
        # so Target cannot supply one. select_near still supports and tests the
        # preference for a probe outside the target's AS — it simply has nothing
        # to compare against here, and the comparison output says so.
        # The pingability corpus carries IPv6 client addresses as well as
        # IPv4 (10% of a MD+KZ draw). An IPv6 target needs an IPv6-capable
        # probe: Atlas rejects the measurement outright otherwise, which
        # aborts the whole submission rather than yielding a non-response.
        want_v6 = is_ipv6(t.ip)
        near = probe_sel.select_near(t, near_pool, per_arm, load,
                                     target_asn=None, require_v6=want_v6)

        ref = references.get(t.country)
        # The far arm draws from the M-Lab SERVER's country, not the
        # target's -- ref.server_country, not t.country. Drawing it from
        # the target's own pool (the pre-fix bug) makes "far" mean "the
        # target-country probe nearest the server's coordinates", which is
        # still a probe in the target's own country and collapses the
        # vantage contrast this whole study exists to measure. A country's
        # near and far pools CAN legitimately be the same dict entry when
        # the server's country equals the target's (e.g. Mongolia has a
        # domestic M-Lab site) -- that is a coincidence of the data, not
        # something this code special-cases.
        far_pool = probe_pools.get(ref.server_country, []) if ref else []
        has_far_coverage = bool(ref) and bool(far_pool)
        far = (probe_sel.select_far(ref, far_pool, per_arm, load,
                                    require_v6=want_v6)
               if has_far_coverage else [])

        if ref and not far_pool:
            # Structural gap: a reference (server) is known for this
            # country, but Atlas has no probes at all in the server's
            # country -- there is nothing to exhaust, so this is not
            # "degraded". Counted separately so it cannot be mistaken for
            # partial coverage or silently look like a fully-provisioned
            # campaign.
            no_far_coverage[t.country] = no_far_coverage.get(t.country, 0) + 1

        if not near and not far:
            # Nothing to measure this target from at all: dropped, and
            # counted here so the operator sees it rather than a quietly
            # shorter assignment list.
            dropped[t.country] = dropped.get(t.country, 0) + 1
            continue
        # Expected far count is 0, not per_arm, when there is no far-arm
        # coverage for this target at all -- whether because no reference
        # is known for this country, or because the reference's server
        # country has no probe pool. Either way that is a structural gap,
        # not a pool exhaustion, and is not "degraded".
        expected = per_arm + (per_arm if has_far_coverage else 0)
        actual = len(near) + len(far)
        if actual < expected:
            degraded[t.country] = degraded.get(t.country, 0) + 1
        n_near += len(near)
        n_far += len(far)
        out.append(Assignment(target=t, picks=near + far))
    return _AssignResult(assignments=out, dropped=dropped, degraded=degraded,
                         no_far_coverage=no_far_coverage,
                         n_near=n_near, n_far=n_far)


def build_stage1(targets_, probe_pools, references) -> Campaign:
    res = _assign(targets_, probe_pools, references, STAGE1_PROBES_PER_ARM)
    specs = [
        # n_probes=1: the count actually assigned varies per target once a
        # pool is partly exhausted, so the real total goes in n_targets
        # (see Ruling 3 / _AssignResult) rather than in a probe-count that
        # would only be right for a fully-provisioned campaign.
        credits.MeasurementSpec("ping", n_probes=1, n_targets=res.n_near),
        credits.MeasurementSpec("ping", n_probes=1, n_targets=res.n_far),
    ]
    return Campaign(stage=1, assignments=res.assignments, specs=specs,
                    dropped=res.dropped, degraded=res.degraded,
                    no_far_coverage=res.no_far_coverage)


def build_stage2(disagreements, controls, probe_pools, references) -> Campaign:
    """Disagreements first, then controls, capped so a surprising stage 1
    cannot run the budget away."""
    chosen = (list(disagreements) + list(controls))[:STAGE2_MAX_TARGETS]
    res = _assign(chosen, probe_pools, references, STAGE2_PROBES_PER_ARM)
    specs = [
        credits.MeasurementSpec("traceroute", n_probes=1, n_targets=res.n_near),
        credits.MeasurementSpec("traceroute", n_probes=1, n_targets=res.n_far),
        credits.MeasurementSpec("ping", n_probes=1, n_targets=res.n_near,
                                n_runs=STAGE2_PING_RUNS),
        credits.MeasurementSpec("ping", n_probes=1, n_targets=res.n_far,
                                n_runs=STAGE2_PING_RUNS),
    ]
    return Campaign(stage=2, assignments=res.assignments, specs=specs,
                    dropped=res.dropped, degraded=res.degraded,
                    no_far_coverage=res.no_far_coverage)


def render_plan(campaign: Campaign, verdict) -> str:
    by_country: dict[str, int] = {}
    by_stratum: dict[str, int] = {}
    for a in campaign.assignments:
        by_country[a.target.country] = by_country.get(a.target.country, 0) + 1
        by_stratum[a.target.stratum] = by_stratum.get(a.target.stratum, 0) + 1
    lines = [
        f"Stage {campaign.stage} plan",
        f"  targets      {len(campaign.assignments):,}",
        f"  by country   " + ", ".join(
            f"{k} {v}" for k, v in sorted(by_country.items())),
        f"  by stratum   " + ", ".join(
            f"{k} {v}" for k, v in sorted(by_stratum.items())),
    ]
    # Shown only when non-zero: a fully-provisioned campaign has nothing to
    # report here, and an empty "dropped ---" / "degraded ---" line would
    # just be noise. See Ruling 2 -- a country short of coverage is
    # reported, not silently shrunk.
    if campaign.dropped:
        lines.append("  dropped      " + ", ".join(
            f"{k} {v}" for k, v in sorted(campaign.dropped.items())))
    if campaign.degraded:
        lines.append("  degraded     " + ", ".join(
            f"{k} {v}" for k, v in sorted(campaign.degraded.items())))
    if campaign.no_far_coverage:
        # A structural gap, not pool exhaustion: Atlas has zero probes in
        # the M-Lab server's own country, so these targets were assigned
        # near-only. Reported separately from "degraded" so a
        # near-arm-only country cannot be mistaken for one that merely ran
        # short of probes -- see the no_far_coverage field docstring.
        lines.append("  no far arm   " + ", ".join(
            f"{k} {v}" for k, v in sorted(campaign.no_far_coverage.items())))
    lines += ["", "  measurements"]
    for s in campaign.specs:
        pairs = s.n_probes * s.n_targets
        lines.append(f"    {s.kind:<11} {pairs:,} probe-target pair(s) x "
                     f"{s.n_runs} run(s) = {s.credits():,} credits")
    lines += [
        "",
        f"  ESTIMATE     {campaign.credits():,} credits",
        f"  BALANCE      {verdict.balance:,} credits",
        f"  VERDICT      {'ALLOWED' if verdict.allowed else 'REFUSED'} "
        f"— {verdict.reason}",
    ]
    return "\n".join(lines)
