"""CLI for the RIPE Atlas validation campaign.

    conda activate scamper-analysis
    PYTHONPATH=. python -m pingability.atlas plan            # costs nothing
    PYTHONPATH=. python -m pingability.atlas submit --yes    # SPENDS CREDITS
    PYTHONPATH=. python -m pingability.atlas collect
    PYTHONPATH=. python -m pingability.atlas compare

``PYTHONPATH=.`` matters: without it an editable install can resolve
``scripts`` to a stale worktree copy.

``plan`` is the default and never spends. ``submit`` requires ``--yes`` AND a
credit guard built from a freshly fetched balance; neither is satisfied by
default, and the verdict is never constructed from a flag or a cached number.

``--countries`` narrows the campaign, which is how a small pilot is run
before committing to the full nine-country design.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import pandas as pd

from pingability.atlas import (ELIGIBLE_COUNTRIES, atlas_api,
                                      campaign as camp, collect as collect_mod,
                                      compare, credits, dst_reference,
                                      probes as probe_sel, submit as sub,
                                      targets as tgt)

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_CACHE = REPO_ROOT / "output" / "cache" / "pingability_ip_month.parquet"
DEFAULT_OUT = REPO_ROOT / "output" / "atlas"

#: Countries this method cannot validate at all, and why. Carried into the
#: study report so their published figures are visibly neither confirmed nor
#: refuted rather than quietly absent.
STRUCTURALLY_EXCLUDED = ("RW", "BZ", "DM", "GD", "VC",
                         "MW", "BW", "FJ", "LS", "TT", "LC")


def interleave(targets_):
    """Round-robin the target list across (country, stratum) groups.

    The draw hands back all of one stratum, then the next. Submission walks
    that order, so a run that stops early -- and against a 100-concurrent
    cap it will -- measures one stratum almost exclusively. A first pilot
    stopped with 50 responsive targets and 3 unresponsive ones, which is
    precisely the wrong half: the study's question is whether IPs the proxy
    calls UNREACHABLE actually answer.

    Interleaving makes every prefix of the list balanced, so a partial run
    is a smaller version of the intended sample rather than a biased one.
    Order within each group is preserved, so the seeded draw stays
    reproducible.
    """
    groups = {}
    for t_ in targets_:
        groups.setdefault((t_.country, t_.stratum), []).append(t_)
    out = []
    for i in range(max((len(v) for v in groups.values()), default=0)):
        for key in sorted(groups):
            if i < len(groups[key]):
                out.append(groups[key][i])
    return out


def reprice(campaign, kinds, stage=1):
    """Re-cost a campaign for the instruments actually being created.

    build_stage1 prices a ping campaign. Running traceroute over the same
    target set costs 10x per result, so the guard must see the real number
    -- it is the figure that decides whether real credits are spent.
    """
    if kinds == ["ping"]:
        return campaign
    n_near = sum(1 for a_ in campaign.assignments
                 for p_ in a_.picks if p_.arm == "near")
    n_far = sum(1 for a_ in campaign.assignments
                for p_ in a_.picks if p_.arm == "far")
    return camp.Campaign(
        stage=stage, assignments=campaign.assignments,
        specs=[credits.MeasurementSpec(k, 1, n)
               for k in kinds for n in (n_near, n_far)],
        dropped=campaign.dropped, degraded=campaign.degraded,
        no_far_coverage=campaign.no_far_coverage)


def stage2_targets(args, all_targets):
    """Targets worth a traceroute after stage 1.

    Ping alone cannot tell "the host filters ICMP" from "the host is
    dark" -- both are silence. Traceroute can: if a hop's address equals
    the destination while ping got nothing, the host is reachable and
    filtering echo. That is the whole reason stage 2 exists, and it is the
    open question for Uzbekistan (0 of 44 proxy-responsive IPv4 targets
    answered) and Sri Lanka (0 of 28).

    Selected: every target where Atlas and the proxy DISAGREED, plus a
    size-matched sample that agreed. The control matters -- without it a
    high traceroute-reach rate among disagreements has nothing to be
    compared against.
    """
    out = Path(args.out_dir)
    mpath, rpath = (out / "measurements_stage1.parquet",
                    out / "results_stage1.parquet")
    if not (mpath.exists() and rpath.exists()):
        raise SystemExit("stage 2 needs stage-1 measurements and results")
    meas = pd.read_parquet(mpath)
    res = pd.read_parquet(rpath)
    answered = (res.merge(meas[["measurement_id"]], on="measurement_id")
                   .groupby("target").responded.any())
    by_ip = {t_.ip: t_ for t_ in all_targets}
    disagree, agree = [], []
    for ip, atlas_up in answered.items():
        t_ = by_ip.get(ip)
        if t_ is None:
            continue
        (disagree if bool(t_.proxy_responsive) != bool(atlas_up)
         else agree).append(t_)
    # Deterministic control sample, same size as the disagreement set.
    agree = sorted(agree, key=lambda x: x.ip)[:len(disagree)]
    return disagree, agree


def picks_from_results(measurements: pd.DataFrame,
                       results: pd.DataFrame) -> list:
    """Probe -> arm, derived from the results rather than from probe_ids.

    Each Atlas measurement covers exactly one (target, arm, kind), and each
    result carries the measurement it came from, so the arm follows from
    the measurement alone. That makes probe_ids redundant -- and it is the
    only route that works for measurements recovered from the account
    listing (see ``recover.py``), which has no probe list.
    """
    arm_of = dict(zip(measurements["measurement_id"], measurements["arm"]))
    picks = []
    for mid, pid in zip(results["measurement_id"], results["probe_id"]):
        arm = arm_of.get(mid)
        if arm is None or pd.isna(pid):
            continue
        picks.append(probe_sel.ProbePick(
            probe_id=int(pid), arm=arm, distance_km=float("nan"), asn=None,
            measurement_id=int(mid)))
    return picks


def picks_from_measurements(path) -> list:
    """Rebuild probe -> arm from what submission recorded.

    Atlas assigns a measurement id at creation, so a ``ProbePick`` cannot
    carry one at selection time; this fills it in afterwards. The pairing
    matters because a probe id alone cannot disambiguate the arm once the
    near and far pools legitimately overlap (a country with a domestic
    M-Lab site draws both arms from the same country).
    """
    df = pd.read_parquet(path)
    picks = []
    for _, r in df.iterrows():
        for pid in str(r["probe_ids"]).split(","):
            if pid:
                picks.append(probe_sel.ProbePick(
                    probe_id=int(pid), arm=r["arm"], distance_km=float("nan"),
                    asn=None, measurement_id=int(r["measurement_id"])))
    return picks


def _offline_opener(url: str) -> bytes:
    """A deterministic stand-in for the Atlas API, for smoke-testing the
    plan path with no key and no network. Two probes per country, placed
    near the equator so distances stay finite and ranking stays stable."""
    if "/probes/" in url:
        cc = "XX"
        for part in url.split("?", 1)[-1].split("&"):
            if part.startswith("country_code="):
                cc = part.split("=", 1)[1]
        base = sum(ord(c) for c in cc)
        results = [{"id": base * 10 + i, "asn_v4": 64500 + i,
                    "latitude": (base % 60) - 30 + i,
                    "longitude": (base % 120) - 60 + i,
                    "country_code": cc} for i in range(2)]
        return json.dumps({"count": len(results), "results": results}).encode()
    return json.dumps({"current_balance": 0}).encode()


def _probe_pools(client, countries, references) -> dict:
    """Pools for the target countries AND for every server country a far arm
    will be drawn from. Fetching only the target countries is what made the
    far arm domestic; the server-country pools are what make it foreign."""
    wanted = set(countries)
    wanted.update(r.server_country for r in references.values()
                  if getattr(r, "server_country", None))
    return {cc: client.connected_probes(cc) for cc in sorted(wanted)}


def _references(args, countries) -> dict:
    """Modal M-Lab server per country. Skipped offline — it needs BigQuery,
    and a plan smoke test must not bill a query."""
    if args.offline:
        return {}
    df = pd.read_parquet(args.cache)
    month = tgt.latest_month(df)
    cache = Path(args.out_dir) / "dst_reference.parquet"
    cache.parent.mkdir(parents=True, exist_ok=True)
    return {r.country: r
            for r in dst_reference.fetch_references(
                countries, month, cache,
                billing_project=args.billing_project)}


def _build(args, client):
    """Draw targets once, fetch the probe pools they need, and assemble the
    stage-1 campaign."""
    df = pd.read_parquet(args.cache)
    countries = tuple(args.countries) if args.countries else ELIGIBLE_COUNTRIES
    plan = tgt.plan_targets(df, seed=args.seed, countries=countries)
    chosen = interleave(plan.targets)
    if not args.include_ipv6:
        # An IPv6 client address cannot be re-probed after the fact. Every
        # IPv6 target in this corpus carries a random interface identifier
        # (RFC 4941 privacy addressing), which rotates every few hours to
        # days; the target list comes from a MONTHLY aggregate, so by probe
        # time the address no longer exists on any host. Measured: 0 of 247
        # IPv6 results answered, across all seven countries, while IPv4 ran
        # at 37% -- and the payloads were clean ICMPv6 from v6-connected
        # probes. Counting those as "unreachable" is counting a dead
        # address, so they are excluded rather than scored.
        before = len(chosen)
        chosen = [x for x in chosen if not camp.is_ipv6(x.ip)]
        if before != len(chosen):
            print(f"excluded {before - len(chosen)} IPv6 target(s): a client "
                  "IPv6 address is ephemeral and cannot be re-probed")
    if args.per_stratum:
        # Keep the interleaved balance while shrinking: take the first N
        # from each (country, stratum) group, not the first N overall.
        seen = {}
        capped = []
        for t_ in chosen:
            k = (t_.country, t_.stratum)
            seen[k] = seen.get(k, 0) + 1
            if seen[k] <= args.per_stratum:
                capped.append(t_)
        chosen = capped
    plan = tgt.SamplePlan(targets=chosen, report=plan.report)
    references = _references(args, countries)
    pools = _probe_pools(client, countries, references)
    return plan, camp.build_stage1(plan.targets, pools, references)


def _coverage_path(out_dir: Path) -> Path:
    return Path(out_dir) / "coverage_stage1.json"


def _write_coverage(out_dir: Path, campaign) -> None:
    """Persist the campaign's structural gaps so ``compare`` can disclose
    them. A country with near-arm data but no far-arm coverage contributes
    only to the protocol effect, and the study report has to say so."""
    _coverage_path(out_dir).write_text(json.dumps({
        "dropped": campaign.dropped,
        "degraded": campaign.degraded,
        "no_far_coverage": campaign.no_far_coverage,
    }, indent=2, sort_keys=True))


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="python -m pingability.atlas",
        description="RIPE Atlas validation of the school-IP pingable-proxy.")
    p.add_argument("command", nargs="?", default="plan",
                   choices=["plan", "submit", "collect", "compare",
                            "stage2-plan", "stage2-submit"])
    p.add_argument("--cache", default=str(DEFAULT_CACHE), type=Path,
                   help="pingability IP-month parquet")
    p.add_argument("--out-dir", default=str(DEFAULT_OUT), type=Path)
    p.add_argument("--seed", type=int, default=tgt.DEFAULT_SEED)
    p.add_argument("--countries", nargs="*", metavar="CC",
                   help="narrow the campaign; default is all nine eligible")
    p.add_argument("--max-fraction", type=float, default=0.5,
                   help="refuse to spend more than this share of the balance")
    p.add_argument("--yes", action="store_true",
                   help="confirm submission; without it submit refuses")
    p.add_argument("--billing-project", default=None, metavar="PROJECT",
                   help="bill the far-arm BigQuery lookup here; default "
                        f"{dst_reference.BILLING_PROJECT}. Identity and "
                        "billing are separable: an account without "
                        "jobs.create in the table's project can still read "
                        "it by billing a project it owns.")
    p.add_argument("--kinds", default="ping",
                   help="comma-separated measurement kinds for the main "
                        "submit: ping, traceroute. Run once per instrument "
                        "over the SAME target set so the three are paired "
                        "per target rather than sampled separately.")
    p.add_argument("--traceroute-protocol", default="ICMP",
                   choices=["ICMP", "UDP", "TCP"],
                   help="stage 2 traceroute protocol. ICMP re-runs the ping "
                        "test with extra steps: a host filtering echo also "
                        "drops the final ICMP probe. TCP/UDP identify the "
                        "destination by RST/SYN-ACK or port-unreachable, so "
                        "they can see a host that is up but ICMP-silent")
    p.add_argument("--traceroute-only", action="store_true",
                   help="stage 2: skip the repeated ping. Each recurring "
                        "ping holds an Atlas concurrency slot for its whole "
                        "3-day life, so 240 of them would saturate the "
                        "100-slot account for three days")
    p.add_argument("--include-ipv6", action="store_true",
                   help="probe IPv6 targets too. Off by default: client "
                        "IPv6 addresses are RFC 4941 privacy addresses and "
                        "have rotated away by probe time (measured 0/247)")
    p.add_argument("--per-stratum", type=int, default=None, metavar="N",
                   help="cap each (country, stratum) group at N targets; "
                        "use for a small balanced pilot")
    p.add_argument("--offline", action="store_true",
                   help="build the plan from cached data only, no API calls")
    args = p.parse_args(argv)
    out_dir = Path(args.out_dir)

    key = atlas_api.load_key()
    client = atlas_api.AtlasClient(
        key=key, opener=_offline_opener if args.offline else None)

    if args.command == "plan":
        plan, campaign = _build(args, client)
        campaign = reprice(
            campaign, [k.strip() for k in args.kinds.split(",") if k.strip()])
        # Offline and keyless runs cannot know the balance; the guard then
        # refuses by construction, which is the honest rendering.
        try:
            balance = (0 if (args.offline or not key)
                       else client.credit_balance())
        except atlas_api.InsufficientKeyPermissions as e:
            print(f"[balance unavailable] {e}\n", file=sys.stderr)
            balance = 0
        verdict = credits.check_budget(campaign.credits(), balance,
                                       args.max_fraction)
        print(camp.render_plan(campaign, verdict))
        ineligible = plan.report[~plan.report["eligible"]]
        if len(ineligible):
            print("\n  countries not supplying a full sample")
            for _, r in ineligible.iterrows():
                print(f"    {r['country']:<4} {r['reason']}")
        return 0

    if args.command == "submit":
        if not args.yes:
            print("refusing to submit without --yes", file=sys.stderr)
            return 2
        if not key:
            print("RIPE_ATLAS_KEY is not set; skipping submission",
                  file=sys.stderr)
            return 3
        _, campaign = _build(args, client)
        kinds1 = [k.strip() for k in args.kinds.split(",") if k.strip()]
        campaign = reprice(campaign, kinds1)
        # The verdict is built here, from a balance fetched now — never from
        # a flag, a cached number, or a verdict handed in from elsewhere.
        # If the balance cannot be read, submission is refused rather than
        # proceeding blind: a guard that cannot see the balance is not a
        # guard, and this is the only code path that spends real money.
        try:
            balance = client.credit_balance()
        except atlas_api.InsufficientKeyPermissions as e:
            print(str(e), file=sys.stderr)
            return 9
        verdict = credits.check_budget(campaign.credits(), balance,
                                       args.max_fraction)
        print(camp.render_plan(campaign, verdict))
        out_dir.mkdir(parents=True, exist_ok=True)
        # Resume: anything an earlier partial run already created is skipped,
        # so a retry does not duplicate those measurements or pay twice.
        kinds1 = [k.strip() for k in args.kinds.split(",") if k.strip()]
        tag = "" if kinds1 == ["ping"] else "_" + "_".join(
            k if k != "traceroute" else f"tr{args.traceroute_protocol.lower()}"
            for k in kinds1)
        mpath = out_dir / f"measurements_stage1{tag}.parquet"
        prior = pd.DataFrame()
        already = set()
        if mpath.exists():
            prior = pd.read_parquet(mpath)
            already = set(zip(prior["target"], prior["arm"], prior["kind"]))
            print(f"resuming: {len(already)} measurement(s) already created, "
                  "skipping those")

        # Small waves with a shallow drain keep the account near the cap.
        # Waiting for a deep drain then bursting is worse: wave 75 with a
        # <=20 threshold oscillates 20->95 for a mean of ~57 concurrent,
        # while wave 20 with <=78 oscillates 78->98 for a mean of ~88.
        # Throughput is set by how full the account stays, not wave size.
        WAVE = 20

        def checkpoint(rows):
            """Persist the receipt as it grows.

            submit_campaign used to hold every created measurement id in
            memory until the run ended. A process killed outside the
            interrupt path -- a terminated background job -- left them
            created, billing, and unrecorded; 747 were orphaned that way
            and had to be recovered from the account listing.
            """
            if not rows:
                return
            df_ = pd.DataFrame(rows)
            if len(prior):
                df_ = pd.concat([prior, df_], ignore_index=True)
            df_.to_parquet(mpath, index=False)

        def wait_for_slot(created_so_far):
            """Block until the account is under the Atlas concurrency limit.

            Atlas refuses a create once 100 measurements are running, which
            is what stopped an earlier run 105 measurements into 500. One-off
            pings finish in about a minute, so this drains rather than fails.
            """
            # Leave room for the whole next wave plus slack: waiting until
            # merely "under the limit" and then firing a full batch would
            # cross it again mid-wave.
            headroom = sub.ATLAS_CONCURRENT_LIMIT - WAVE - 2
            for _ in range(120):
                n = sub.running_count(key)
                if n <= headroom:
                    return
                print(f"  {created_so_far} created; {n} running, waiting for "
                      f"<= {headroom} ...", flush=True)
                time.sleep(15)
            raise sub.SubmissionRefused(
                "measurements still running after 30 minutes; stopping "
                "rather than hammering the API")

        try:
            out = sub.submit_campaign(
                campaign, verdict, client, confirm=True,
                already_created=already, wait_for_slot=wait_for_slot,
                batch_size=WAVE, checkpoint=checkpoint,
                kinds_override=kinds1,
                traceroute_protocol=args.traceroute_protocol)
            if len(prior):
                out = pd.concat([prior, out], ignore_index=True)
        except sub.SubmissionRefused as e:
            print(str(e), file=sys.stderr)
            return 4
        except sub.SubmissionInterrupted as e:
            if len(prior):
                e.created = pd.concat([prior, e.created], ignore_index=True)
            # Partial spend already happened. The receipt is the only way to
            # find and stop those measurements, so persist it before failing.
            e.created.to_parquet(out_dir / "measurements_stage1.parquet",
                                 index=False)
            print(f"submission interrupted after {len(e.created)} "
                  f"measurement(s); receipt written to "
                  f"{out_dir / 'measurements_stage1.parquet'}", file=sys.stderr)
            # Without the chained cause this says only THAT it stopped, not
            # why -- which cost a separate reproduction to find out.
            cause = e.__cause__
            if cause is not None:
                detail = ""
                if hasattr(cause, "read"):
                    try:
                        detail = cause.read()[:400].decode(errors="replace")
                    except Exception:  # noqa: BLE001
                        detail = ""
                print(f"  cause: {type(cause).__name__}: {cause}",
                      file=sys.stderr)
                if detail:
                    print(f"  body:  {detail}", file=sys.stderr)
            return 5
        out.to_parquet(out_dir / "measurements_stage1.parquet", index=False)
        _write_coverage(out_dir, campaign)
        print(f"submitted {len(out)} measurements")
        return 0

    if args.command in ("stage2-plan", "stage2-submit"):
        plan, _ = _build(args, client)
        disagree, agree = stage2_targets(args, plan.targets)
        references = _references(args, tuple(args.countries) if args.countries
                                 else ELIGIBLE_COUNTRIES)
        pools = _probe_pools(client, {t_.country for t_ in disagree + agree},
                             references)
        campaign = camp.build_stage2(disagree, agree, pools, references)
        kinds = ["traceroute"] if args.traceroute_only else None
        if kinds:
            # Price only what will actually be created.
            n_tr = sum(1 for a_ in campaign.assignments
                       for p_ in a_.picks if p_.arm == "near")
            n_tf = sum(1 for a_ in campaign.assignments
                       for p_ in a_.picks if p_.arm == "far")
            campaign = camp.Campaign(
                stage=2, assignments=campaign.assignments,
                specs=[credits.MeasurementSpec("traceroute", 1, n_tr),
                       credits.MeasurementSpec("traceroute", 1, n_tf)],
                dropped=campaign.dropped, degraded=campaign.degraded,
                no_far_coverage=campaign.no_far_coverage)
        try:
            balance = client.credit_balance()
        except atlas_api.InsufficientKeyPermissions as e:
            print(str(e), file=sys.stderr)
            return 9
        verdict = credits.check_budget(campaign.credits(), balance,
                                       args.max_fraction)
        print(f"stage 2: {len(disagree)} disagreement(s) + {len(agree)} "
              f"matched control(s)")
        print(camp.render_plan(campaign, verdict))
        if args.command == "stage2-plan":
            return 0
        if not args.yes:
            print("refusing to submit without --yes", file=sys.stderr)
            return 2
        out_dir.mkdir(parents=True, exist_ok=True)
        suffix = ("" if args.traceroute_protocol == "ICMP"
                  else f"_{args.traceroute_protocol.lower()}")
        m2 = out_dir / f"measurements_stage2{suffix}.parquet"
        prior2 = pd.read_parquet(m2) if m2.exists() else pd.DataFrame()
        already2 = (set(zip(prior2["target"], prior2["arm"], prior2["kind"]))
                    if len(prior2) else set())

        def cp2(rows):
            if rows:
                df_ = pd.DataFrame(rows)
                if len(prior2):
                    df_ = pd.concat([prior2, df_], ignore_index=True)
                df_.to_parquet(m2, index=False)

        def slot2(n):
            for _ in range(240):
                k = sub.running_count(key)
                if k <= sub.ATLAS_CONCURRENT_LIMIT - 45:
                    return
                print(f"  {n} created; {k} running, waiting ...", flush=True)
                time.sleep(15)
            raise sub.SubmissionRefused("still saturated after 60 minutes")

        try:
            out = sub.submit_campaign(campaign, verdict, client, confirm=True,
                                      already_created=already2,
                                      wait_for_slot=slot2, batch_size=40,
                                      checkpoint=cp2, kinds_override=kinds,
                                      traceroute_protocol=args.traceroute_protocol)
        except sub.SubmissionInterrupted as e:
            cp2(e.created.to_dict("records"))
            print(f"interrupted after {len(e.created)}; receipt at {m2}",
                  file=sys.stderr)
            if e.__cause__ is not None:
                print(f"  cause: {e.__cause__}", file=sys.stderr)
            return 5
        if len(prior2):
            out = pd.concat([prior2, out], ignore_index=True)
        out.to_parquet(m2, index=False)
        print(f"submitted {len(out)} stage-2 measurements")
        return 0

    if args.command == "collect":
        kinds1 = [k.strip() for k in args.kinds.split(",") if k.strip()]
        tag = "" if kinds1 == ["ping"] else "_" + "_".join(
            k if k != "traceroute" else f"tr{args.traceroute_protocol.lower()}"
            for k in kinds1)
        mpath = out_dir / f"measurements_stage1{tag}.parquet"
        if not mpath.exists():
            print(f"no measurements at {mpath}", file=sys.stderr)
            return 6
        ids = pd.read_parquet(mpath)["measurement_id"].tolist()
        df = collect_mod.collect(ids)
        df.to_parquet(out_dir / "results_stage1.parquet", index=False)
        print(f"collected {len(df)} results")
        return 0

    rpath = out_dir / "results_stage1.parquet"
    mpath = out_dir / "measurements_stage1.parquet"
    if not rpath.exists():
        print(f"no results at {rpath}", file=sys.stderr)
        return 7
    if not mpath.exists():
        print(f"no measurements at {mpath}; cannot map probes to arms",
              file=sys.stderr)
        return 8
    results = pd.read_parquet(rpath)
    raw = pd.read_parquet(args.cache)
    countries = tuple(args.countries) if args.countries else ELIGIBLE_COUNTRIES
    plan = tgt.plan_targets(raw, seed=args.seed, countries=countries)
    cells = compare.build_cells(
        results, plan.targets,
        picks_from_results(pd.read_parquet(mpath), results),
        never_observed=compare.never_observed_ips(raw))
    excluded = list(STRUCTURALLY_EXCLUDED)
    cov = _coverage_path(out_dir)
    if cov.exists():
        no_far = json.loads(cov.read_text()).get("no_far_coverage", {})
        excluded += [f"{cc} (no far-arm coverage; near-arm only)"
                     for cc in sorted(no_far)]
    md = compare.render_markdown(cells, compare.agreement(cells),
                                 compare.effects(cells), excluded=excluded)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "comparison_stage1.md").write_text(md)
    print(f"wrote {out_dir / 'comparison_stage1.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
