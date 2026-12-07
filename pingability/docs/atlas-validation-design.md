# RIPE Atlas validation of the school-IP pingable-proxy

**Status:** design, awaiting review
**Date:** 2026-09-16
**Relates to:** `pingability/docs/pingability-design.md`, `pingability`

## The question

`output/pingability` reports that school IPs answer probes rarely — 5.1% in South
Africa, 2.0% in Malawi, 0.5% in Zambia. That number is **not ping**. It is
traceroute destination reachability observed from M-Lab servers, mostly foreign
ones, and the published page labels it `pingable-proxy` for exactly that reason.

Two explanations survive the existing data and it cannot separate them:

1. **The proxy is wrong.** ICMP echo would answer where traceroute's last hop did
   not, and the low numbers are a measurement artifact.
2. **The vantage is wrong.** The hosts are reachable from inside their own
   country but not across the international path M-Lab traverses, and the low
   numbers are a real finding about transit rather than about schools.

RIPE Atlas can separate them, because it can vary protocol and vantage point
independently. That is what this work is for.

## What the design must survive

Four constraints were measured before designing, not assumed. Each one killed a
simpler design.

### Atlas coverage is anti-correlated with where the result is interesting

Connected, public probes per country (Atlas API, 2026-09-16):

| Tier | Countries | Probes |
|---|---|---|
| Usable diversity | ZA 137, KZ 76, AL 30, MD 23, KG 22, KE 17, BA 15, LK 12, HN 10, UZ 10, MN 8, ME 7 | ≥7 |
| Single vantage point | ZM 5, NA 4, TT 2, LC 2, MW 1, BW 1, FJ 1, LS 1 | 1–5 |
| No route in | RW, BZ, DM, GD, VC | 0 |

Rwanda (3.0% responsive) and Malawi (2.0%) — two of the most striking published
numbers — have zero and one probe respectively. **They cannot be validated by
this method and the write-up must say so rather than quietly omitting them.**

### The August target list has mostly churned

Only **3.5%–24%** of August client IPs reappear in September (LK 3.8%, BA 3.5%,
ZA 14.5%, KE 23.9%, MN 22.3%). These are Giga Meter *client* addresses, largely
dynamic. Probing the August list would measure whoever holds the address now.

**Consequence:** targets are drawn from the most recent month, never from the
published month.

### Restricting to stable IPs would pick the answer

IPs present in both months are month-over-month stable (98.8% agreement on the
responsiveness verdict across 16,029 paired IP-months, Jul→Aug), but they are far
more responsive than the population they came from:

| | MD | KE | NA | BA |
|---|---|---|---|---|
| All August IPs | 52.6% | 27.4% | 54.4% | 27.3% |
| Persistent subset | 84.0% | 49.1% | 64.7% | 37.6% |

Persistence selects for static addressing, and static addresses answer. A
persistent-only study would disagree with the published page for a selection
reason and read as a protocol finding.

**Consequence:** persistent IPs appear only as a labelled control stratum, never
as the main population.

### A single ping is not comparable to a monthly rule

The proxy's verdict is *"≥50% of that month's measurements answered"*. A host up
40% of the time yields a stable `False` from the proxy and a coin flip from one
Atlas ping. Comparing them directly manufactures disagreement that is purely
about sampling.

**Consequence:** stage 2 repeat-samples. Stage 1 does not, and its measured
agreement rate is therefore a **lower bound** — this must be stated wherever the
stage-1 number appears.

## Design

A 2×2: **protocol** (ICMP echo vs traceroute) × **vantage** (in-country vs
foreign), run on one target set inside one time window, so neither contrast is
confounded by the other or by time of day.

Executed in two stages, because traceroute costs 10× ping and most targets will
agree.

### Stage 1 — screen

Ping only, one-off, 2 probes per arm, every target. **~13,500 credits.**

Answers the headline question — does Atlas see something different — for 6% of
the cost of measuring everything. If agreement is near-total, the proxy is sound,
the work stops here, and 13.5k credits bought a publishable negative result.

### Stage 2 — deep

Every target where Atlas and the proxy disagree, plus a size-matched sample of
targets that agree (the control — without it, disagreements have nothing to be
compared against). **Capped at 200 targets total**, allocated proportionally
across countries if disagreements exceed the cap, so the budget cannot run away
on a surprising stage-1 result; the credit guard re-runs against the actual
count before submission. 3 probes per arm:

- traceroute, one-off, both arms
- ping, repeated every 6h for 3 days (12 runs), both arms

**~79,200 credits.** Total campaign **~92,700 credits.**

## Target selection

Drawn from the **most recent month present** in
`output/cache/pingability_ip_month.parquet`, at `(src_country, month, src)` grain
— September at time of writing. September is still accumulating, so its IPs have
fewer measurements each than a complete month and its proxy verdicts are
correspondingly noisier. That is the deliberate trade: a live address list beats
a complete but churned one, since a stale target measures the wrong host
entirely. See Open Questions for the alternative.

Three strata per country:

| Stratum | n | Purpose |
|---|---|---|
| `responsive` | 50 | False-positive rate of the proxy |
| `unresponsive` | 50 | False-negative rate — the case that matters most |
| `persistent` | 25 | Control; IPs in both of the last two months |

Nine countries can supply a balanced sample: **ZA, KZ, AL, MD, KE, BA, LK, UZ,
MN**. Total **1,125 targets**.

Excluded and why — this list goes in the output, not just here:

- **KG, HN, ME, ZM, NA** — probe-bearing but too few responsive IPs to stratify
  (ZM has exactly 1 in September).
- **RW, BZ, DM, GD, VC** — no Atlas probes.
- **MW, BW, FJ, LS, TT, LC** — 1–2 probes; "near" is not meaningfully near.

Sampling is seeded and the seed recorded, so a rerun draws the same targets.

**Registry filtering is impossible for these months.** Registry snapshots stop at
2026-05; the August join yields zero matches. Targets are Giga Meter client IPs,
not confirmed schools, and every output repeats that.

## Probe selection

**Near arm.** Probes in the target's own country, ranked by great-circle distance
to the target's `src_lat`/`src_lon`, preferring a different ASN from the target's
so the path is not trivially intra-AS. Geolocation here is city-level, so "near"
means same-city-or-nearest-available and nothing finer.

**Far arm.** Probes near the M-Lab server the country's tests actually used,
taken from `dst_site`/`dst_city`/`dst_lat`/`dst_lon` in
`hermes_union.giga_meter_measurements` — **not** from the `servers:` block in
`case_studies/*/config.yaml`, which is hand-maintained and empty for Kenya. The
modal `dst_site` per country defines the far reference point.

Adding those columns widens the pingability query. That query is a deliberate
full scan kept cheap by a narrow column list, so the widened query is
**dry-run first and the byte estimate recorded** before it is run, per
`bq-cost-guard`. Billing project is `mlab-collaboration`, which requires the
`ls3748@columbia.edu` identity.

A probe is used at most `MAX_TARGETS_PER_PROBE = 50` times per stage so no single
probe carries the campaign, and so a probe going offline degrades coverage
instead of erasing a stratum. In the 1-to-5-probe countries this cap cannot be
met — which is a second, independent reason those countries are excluded.

## Credit guard

Mirrors `bq-cost-guard`. Before any measurement is created:

1. Compute the exact credit cost from the concrete measurement specs —
   `ping = 3`, `traceroute = 30` credits per result, result = one probe × one
   target × one run.
2. Fetch the live balance from the Atlas API.
3. **Refuse to submit** if the estimate exceeds a configured fraction of the
   balance. Default 50%; overridable with an explicit flag, never silently.
4. Print the estimate, the balance, and the per-stratum breakdown, and require
   confirmation unless `--yes`.

`--dry-run` prints the full plan — targets, probes, specs, cost — and creates
nothing. It is the default; submitting requires an explicit flag.

## Credentials

`RIPE_ATLAS_KEY` from the environment or the gitignored `.env`, following the
`GIGA_METER_API_KEY` pattern already in this repo: **absent key means the module
skips, loudly, and everything else still runs.** The key is never written to
disk, logs, or any output file.

## Layout

```
pingability/atlas/
  __init__.py
  targets.py    # strata sampling from the pingability parquet
  probes.py     # near/far probe selection
  credits.py    # cost model + balance guard
  submit.py     # measurement creation (the only module that writes to Atlas)
  collect.py    # result fetching -> parquet
  compare.py    # the 2x2 analysis
  __main__.py   # CLI: plan / submit / collect / compare
tests/test_atlas_validation.py
output/atlas/
  targets_<month>.parquet        # sampled targets + stratum + seed
  measurements_<campaign>.parquet # Atlas measurement ids + specs
  results_<campaign>.parquet     # per (target, probe, protocol, arm, run)
  comparison_<campaign>.md       # the write-up
```

`submit.py` is the only module that can spend credits. Everything else is
offline and testable without a key.

## Analysis

Per target, the proxy verdict is compared against four Atlas cells: {ping,
traceroute} × {near, far}. Reported per country and pooled:

- **Agreement rate** with the proxy, per cell.
- **Protocol effect** — ping vs traceroute holding vantage fixed. A large effect
  means the proxy's name is the problem.
- **Vantage effect** — near vs far holding protocol fixed. A large effect means
  the schools are reachable domestically and the published number is a statement
  about international paths.
- **Interaction** — the interesting cell is *unreachable by traceroute from far,
  reachable by ping from near*, which is the signature of both effects at once.

Confidence intervals on every rate. n=50 per stratum per country gives roughly
±14pp at 95% on a mid-range proportion, which is enough to detect a large effect
and **not** enough to rank countries against each other — the write-up says so
rather than implying a league table.

## Measurement ethics

ICMP echo and traceroute at Atlas's default rates, a handful of packets per
target per run, to addresses that already appear in a public M-Lab dataset. This
is ordinary active measurement well within Atlas AUP. Targets are not re-probed
beyond the schedule above. No per-IP results are published; outputs are
country-level aggregates, matching the existing `GIGA_EXCLUDE_SCHOOLS` posture.

## What would invalidate the result

Stated up front so they are not rationalised away later:

- **Targets went stale mid-campaign.** Even September addresses churn. Stage 2
  re-checks that the target still appears in the current month's data; those that
  do not are reported separately rather than pooled.
- **The near arm is not near.** In several countries the nearest probe is
  hundreds of km away in a different AS. Per-target near-probe distance is
  recorded and the analysis is stratified by it.
- **Probe-side filtering.** A probe's own network may block outbound ICMP,
  producing a false "unreachable" that looks like a target property. Using ≥2
  probes per arm and recording per-probe agreement exposes this.
- **Atlas probes are not in school networks.** They sit in ISP and enthusiast
  networks. "Near" is a proxy for the domestic path, not for the school LAN.

## Out of scope

- Probing the 11 countries Atlas cannot reach.
- Any claim about schools as opposed to Giga Meter client IPs.
- Changing `pingability` or the published page. If Atlas contradicts the
  page, that is a finding to write up and decide on, not an automatic edit.

## Open questions

1. **Credit ceiling.** ~92,700 credits is the plan. The guard's default refusal
   threshold (50% of balance) may need tuning once the balance is known.
2. **Which month.** September is still accumulating. Running against complete
   October data would give a cleaner target list at the cost of waiting.
