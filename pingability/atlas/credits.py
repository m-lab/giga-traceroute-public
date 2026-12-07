"""Credit cost model and the spend guard.

Deliberately pure: the live balance is fetched elsewhere and passed in, so the
arithmetic that decides whether real credits get spent is testable with no key
and no network. Costs are per *result* — one probe, one target, one run —
which is how RIPE bills. Traceroute is 10x ping, and that ratio is the whole
reason the campaign is two-stage.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

PING_CREDITS_PER_RESULT = 3
TRACEROUTE_CREDITS_PER_RESULT = 30

_UNIT_COST = {
    "ping": PING_CREDITS_PER_RESULT,
    "traceroute": TRACEROUTE_CREDITS_PER_RESULT,
}


@dataclass(frozen=True)
class MeasurementSpec:
    """One homogeneous block of Atlas work: a kind, a probe count, a target
    count and a repeat count. A campaign is a list of these."""

    kind: str
    n_probes: int
    n_targets: int
    n_runs: int = 1

    def n_results(self) -> int:
        return self.n_probes * self.n_targets * self.n_runs

    def credits(self) -> int:
        try:
            unit = _UNIT_COST[self.kind]
        except KeyError:
            raise ValueError(
                f"unknown measurement kind {self.kind!r}; "
                f"expected one of {sorted(_UNIT_COST)}") from None
        return unit * self.n_results()


def campaign_credits(specs: Sequence[MeasurementSpec]) -> int:
    return sum(s.credits() for s in specs)


@dataclass(frozen=True)
class GuardVerdict:
    estimate: int
    balance: int
    fraction: float
    allowed: bool
    reason: str


def check_budget(estimate: int, balance: int,
                 max_fraction: float = 0.5) -> GuardVerdict:
    """Refuse to spend more than ``max_fraction`` of the live balance.

    Fails closed: a zero or negative balance always refuses rather than
    dividing by zero or quietly allowing the spend.
    """
    if balance <= 0:
        return GuardVerdict(estimate, balance, float("inf"), False,
                            f"balance is {balance}; nothing can be spent")
    fraction = estimate / balance
    if fraction > max_fraction:
        return GuardVerdict(
            estimate, balance, fraction, False,
            f"estimate {estimate:,} credits is {fraction:.1%} of the "
            f"{balance:,} available, above the {max_fraction:.0%} ceiling")
    return GuardVerdict(
        estimate, balance, fraction, True,
        f"estimate {estimate:,} credits is {fraction:.1%} of the "
        f"{balance:,} available")
