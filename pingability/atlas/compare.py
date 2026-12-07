"""The 2x2: protocol (ping vs traceroute) x vantage (near vs far).

Reported with Wilson intervals, which behave at the extremes this data
produces -- several countries sit near 0% or 100% responsiveness (Zambia
0.5%, Kyrgyzstan 0.0%, Namibia 54%), where the normal approximation gives
intervals that leave [0, 1].

n=50 per stratum per country is roughly +/-14pp at 95%. That detects a large
effect and does not support ranking countries against each other, so every
place this module renders the per-country breakdown says so rather than
implying a league table.

Stage-1 agreement with the proxy is a lower bound, not a measured protocol/
vantage difference: the proxy's verdict is a monthly ">=50% of measurements
answered" rule, and a one-off Atlas ping is a single sample. Some of the
disagreement this module reports is therefore sampling noise, not method.

No individual IP address is ever written into rendered output -- only
country-level aggregates. ``render_markdown`` never prints the raw ``cells``
frame, only the aggregated tables built from it, so a per-target column
(``ip``, ``target``) present in ``cells`` cannot leak through.
"""

from __future__ import annotations

import math

import pandas as pd

from pingability.atlas import targets as targets_mod

AGREEMENT_COLUMNS = ["country", "arm", "kind", "n", "agreement",
                     "ci_low", "ci_high"]


def wilson_ci(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for a binomial proportion.

    Used instead of the normal (Wald) approximation because several
    countries in this corpus sit at or near 0% or 100% responsiveness --
    the normal approximation there produces an interval that extends past
    0 or 1, which is visibly wrong in a published table. Wilson stays
    inside [0, 1] by construction and is the standard fix for exactly this
    small-n / extreme-p regime.
    """
    if n == 0:
        return (0.0, 1.0)
    p = successes / n
    d = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / d
    return (max(0.0, centre - half), min(1.0, centre + half))


def never_observed_ips(df: pd.DataFrame) -> set:
    """IPs the proxy never measured at all (``n_ip_known == 0``), from the
    same raw pingability frame ``targets.plan_targets`` draws from.

    ``targets.Target.proxy_responsive`` is a plain ``bool`` that already
    collapsed the proxy's "never observed" state to ``False`` (see
    ``targets._verdict_to_bool``), so a target the proxy never measured is
    indistinguishable from one it measured and found unresponsive by the
    time it reaches a ``Target``. Recovering the distinction requires going
    back to the raw frame and asking ``targets.proxy_verdict`` directly --
    that is what this helper does, so callers can pass the resulting set
    into ``build_cells`` and keep never-observed targets out of any rate
    computed against the proxy's verdict.

    **Scoped to the latest month**, matching ``targets.plan_targets``, which
    builds every ``Target.proxy_responsive`` from that month alone. The raw
    parquet this is documented to take is multi-month, so computing the
    verdict over the whole frame would mark an IP never-observed on the
    strength of an *older* month in which it happened to have no
    measurements -- even though the latest month, the only one the target
    list is drawn from, gave it a definite verdict. That target's real
    verdict would then be dropped from every agreement rate. The error is
    conservative (it loses power rather than inventing a finding), which is
    why it went unnoticed, but it is still an answer computed from the
    wrong rows.
    """
    current = df[df["month"] == targets_mod.latest_month(df)]
    verdict = targets_mod.proxy_verdict(current)
    return set(current.loc[verdict.isna(), "src"])


def build_cells(results: pd.DataFrame, targets_, picks,
                never_observed=None) -> pd.DataFrame:
    """Join Atlas results to the proxy verdict, one row per
    (target, arm, kind, probe).

    ``picks`` supplies the (measurement, probe) -> arm mapping: the Atlas
    result payload itself does not carry near/far, so without a correct
    ``picks`` every row falls into the "unknown" arm bucket and both main
    effects come out NaN (see ``effects``) -- a silently empty deliverable
    rather than a crash. ``picks`` is any iterable of objects with
    ``.measurement_id``, ``.probe_id`` and ``.arm`` (``probes.ProbePick``
    in practice). ``measurement_id`` is unknown at selection time (Atlas
    assigns it on creation, in ``submit.submit_campaign``'s response), so a
    caller must attach it to each pick -- e.g. from the ``measurement_id``
    and ``probe_ids`` the submitted-campaign DataFrame carries per (target,
    arm, kind) -- before calling this function; no such glue exists yet
    elsewhere in this package.

    The mapping is keyed by ``(measurement_id, probe_id)``, not
    ``probe_id`` alone: near and far probe pools can legitimately coincide
    (a country whose M-Lab server is domestic to it, e.g. Mongolia's
    ``uln10076``, draws both arms from the same pool), so the same
    ``probe_id`` can validly appear in both arms across different
    measurements. Keying by ``probe_id`` alone would let one arm's entry
    silently overwrite the other's in the lookup dict, misattributing
    every result from that probe to a single arm. Each Atlas measurement
    covers exactly one (target, arm, kind), and results carry the
    measurement id they came from (``msm_id`` in the raw Atlas payload,
    ``measurement_id`` in ``results``), so the pair is unambiguous.

    A result whose target IP is not in ``targets_`` is dropped rather than
    attributed to some guessed country -- it cannot be scored against a
    proxy verdict it has no country/stratum context for.

    ``never_observed`` (optional, from ``never_observed_ips``) marks rows
    whose proxy verdict was NA rather than a confirmed False. Those rows
    still appear in the output (as a ``proxy_observed=False`` row) so they
    can be reported as their own category, but ``agreement`` excludes them
    from the agreement rate -- the proxy made no claim about them, so
    scoring Atlas against a claim it never made would overstate the
    proxy's error rate.
    """
    never_observed = set(never_observed) if never_observed else set()
    meta = {t.ip: (t.country, t.stratum, t.proxy_responsive) for t in targets_}
    arm_of = {(p.measurement_id, p.probe_id): p.arm for p in picks}

    rows = []
    for _, r in results.iterrows():
        info = meta.get(r["target"])
        if info is None:
            continue
        country, stratum, proxy = info
        rows.append({
            "country": country,
            "stratum": stratum,
            "arm": arm_of.get((r["measurement_id"], r["probe_id"]), "unknown"),
            "kind": r["kind"],
            "proxy_responsive": bool(proxy),
            "proxy_observed": r["target"] not in never_observed,
            "atlas_responded": bool(r["responded"]),
        })
    return pd.DataFrame(rows)


def agreement(cells: pd.DataFrame) -> pd.DataFrame:
    """Agreement with the proxy per (country, arm, kind), with a Wilson CI.

    Rows marked ``proxy_observed=False`` (see ``build_cells``) are excluded
    before scoring: the proxy made no claim for a target it never measured,
    so counting Atlas's answer as a "disagreement" there would attribute a
    verdict the proxy never gave.
    """
    if cells.empty:
        return pd.DataFrame(columns=AGREEMENT_COLUMNS)

    scored = cells
    if "proxy_observed" in cells.columns:
        scored = cells[cells["proxy_observed"] != False]  # noqa: E712

    out = []
    for (country, arm, kind), sub in scored.groupby(["country", "arm", "kind"]):
        n = len(sub)
        agree_n = int((sub["proxy_responsive"] == sub["atlas_responded"]).sum())
        lo, hi = wilson_ci(agree_n, n)
        out.append({
            "country": country, "arm": arm, "kind": kind, "n": n,
            "agreement": agree_n / n if n else float("nan"),
            "ci_low": lo, "ci_high": hi,
        })
    if not out:
        return pd.DataFrame(columns=AGREEMENT_COLUMNS)
    return pd.DataFrame(out)


def effects(cells: pd.DataFrame) -> dict:
    """Main effects as differences in Atlas response rate, pooled across
    every country and stratum.

    vantage  = near - far response rate (holding protocol pooled)
    protocol = ping - traceroute response rate (holding vantage pooled)

    Rows with arm "unknown" (no matching pick -- see ``build_cells``) are
    excluded from ``vantage`` by construction, since neither ``rate()``
    mask selects them; an empty or all-"unknown" ``cells`` frame produces
    NaN here rather than a wrong number.
    """
    def rate(mask: pd.Series) -> float:
        sub = cells[mask] if len(cells) else cells
        return sub["atlas_responded"].mean() if len(sub) else float("nan")

    if cells.empty:
        return {"vantage": float("nan"), "protocol": float("nan")}

    return {
        "vantage": rate(cells["arm"] == "near") - rate(cells["arm"] == "far"),
        "protocol": (rate(cells["kind"] == "ping")
                     - rate(cells["kind"] == "traceroute")),
    }


def _md_table(df: pd.DataFrame, float_cols=()) -> str:
    """A minimal markdown table renderer -- ``DataFrame.to_markdown`` needs
    the optional ``tabulate`` package, which is not a project dependency."""
    if df.empty:
        return "*(no rows)*"
    cols = list(df.columns)
    lines = ["| " + " | ".join(cols) + " |",
             "|" + "|".join(["---"] * len(cols)) + "|"]
    for _, row in df.iterrows():
        cells_out = []
        for c in cols:
            v = row[c]
            if c in float_cols and isinstance(v, (int, float)):
                cells_out.append(f"{v:.3f}")
            else:
                cells_out.append(str(v))
        lines.append("| " + " | ".join(cells_out) + " |")
    return "\n".join(lines)


def render_markdown(cells: pd.DataFrame, agree: pd.DataFrame, eff: dict,
                    excluded) -> str:
    """Country-level aggregates only -- no individual IP address is ever
    written into the returned string. Returns the markdown text; does not
    print."""
    excluded = list(excluded) if excluded else []
    n_countries = cells["country"].nunique() if len(cells) else 0

    lines = [
        "# RIPE Atlas validation of the school-IP pingable-proxy",
        "",
        "Country-level aggregates only; no individual address appears here.",
        "",
        "## Coverage",
        "",
        f"Countries measured: {n_countries}.",
    ]

    if excluded:
        lines += [
            "",
            f"**Not measurable by this method: {', '.join(sorted(excluded))}.** "
            "These countries have zero, one, or two RIPE Atlas probes, so "
            "\"near\" is not meaningfully near. Their published pingability "
            "figures are neither confirmed nor refuted here.",
        ]

    if "proxy_observed" in cells.columns:
        n_never = int((~cells["proxy_observed"]).sum())
        if n_never:
            lines += [
                "",
                f"{n_never} result(s) are on targets the proxy never "
                "observed (zero measurements that month) and are excluded "
                "from the agreement rate below -- the proxy made no claim "
                "about them, so they are reported here as their own "
                "category rather than scored as a proxy error.",
            ]

    if cells.empty:
        lines += [
            "",
            "## No data",
            "",
            "No Atlas results are available for this run.",
        ]
        return "\n".join(lines)

    vantage_line = (
        f"- **Vantage** (near - far Atlas response rate): {eff['vantage']:+.3f}"
        if not math.isnan(eff["vantage"])
        else "- **Vantage** (near - far Atlas response rate): n/a (no data)")
    protocol_line = (
        f"- **Protocol** (ping - traceroute Atlas response rate): "
        f"{eff['protocol']:+.3f}"
        if not math.isnan(eff["protocol"])
        else "- **Protocol** (ping - traceroute Atlas response rate): n/a (no data)")

    lines += [
        "",
        "## Agreement with the proxy",
        "",
        "Stage-1 agreement with the proxy is a **lower bound** on true "
        "agreement, not a clean measurement of protocol or vantage "
        "difference: the proxy's verdict is a monthly rule (at least half "
        "that month's measurements answered), while a one-off Atlas probe "
        "is a single sample. Some of the disagreement below is sampling "
        "noise, not a real protocol or vantage effect.",
        "",
        _md_table(agree, float_cols={"agreement", "ci_low", "ci_high"}),
        "",
        "At n=50 per stratum per country, a Wilson interval is roughly "
        "+/-14 percentage points at 95% confidence. That is enough to "
        "detect a large effect within one country, but it does not "
        "support ranking countries against each other -- the table above "
        "is not a league table, and differences between rows of similar "
        "size are not distinguishable from noise at this sample size.",
        "",
        "## Main effects",
        "",
        vantage_line,
        protocol_line,
        "",
        "These are pooled differences across every country and stratum, "
        "not per-country effects -- the per-country sample size does not "
        "support splitting them further.",
        "",
        "## Caveats",
        "",
        "Near-arm probes were chosen by distance only. The source data "
        "carries no ASN for the target, so ``select_near`` could not "
        "apply its own-AS avoidance preference here; a near probe may "
        "therefore sit in the target's own AS and measure an intra-AS "
        "path rather than the domestic path the contrast is meant to "
        "isolate.",
    ]
    return "\n".join(lines)
