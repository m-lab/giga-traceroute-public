# Notions of Resilience in the GIGA Reports

There is **no single resilience score** in this pipeline. The word "resilience"
appears in the reports only as prose. What we actually ship is seven distinct
quantities, computed by four different modules, that each capture a *different*
sense of the word. They are not substitutes for one another, and a country can
look good on some and bad on others.

This document states, for each: what it measures, exactly how it is computed,
where it lives, and what it does **not** say. The caveats are the point — several
of these are easy to over-read.

| # | Notion | Metric | Module |
|---|---|---|---|
| 1 | Single-point dependence | Chokepoint coverage | `transit_concentration` |
| 2 | Provider-market concentration | Egress HHI (3 variants) | `transit_concentration` |
| 3 | Per-ISP concentration | Egress HHI by source ASN | `transit_concentration` |
| 4 | Local peering / self-sufficiency | IXP crossing rate | `ixp_crossing` |
| 5 | Foreign-infrastructure dependence | Transit-country dependency; local tests leaving the country | `transit_countries` |
| 6 | Route churn | Path stability | `path_quality` |
| 7 | Forwarding completeness | Reachability | `path_quality` |

Two supporting quantities — the geographic detour ratio and the advisory
circuitousness flags — are *efficiency* measures, not resilience measures, but
they are frequently read as resilience evidence. They get their own section at
the end.

---

## 1. Chokepoint coverage — single-point dependence

**The headline resilience number in the report.**

> Share of a country's *international* tests whose forward path traverses the
> single most-traversed transit AS.

`transit_concentration.py:231`. For each international test, take the set of
transit ASNs on the AS path — the deduplicated AS path minus `src_asn`,
`dst_asn`, and the configured `server_hosting_asns` (Google/M-Lab). Count how
many tests each ASN appears in; `chokepoint_coverage` is the top ASN's count
divided by the number of international tests.

Reported with a three-way band (`report.py:598`): ≥80% "severe single-point
dependence", ≥50% "notable dependence", otherwise "limited dependence".

**Reads as:** if this one AS fails, this share of observed international paths
is affected.

**Does not say:** that the traffic has no alternative. It is a measure of the
*observed* path, not of available capacity. An AS carrying 90% of tests may
still have a working backup that simply is not preferred today. Conversely a
country with two well-used providers can still have both on the same physical
cable — see §5 and the limitations section.

**Caveat:** the metric counts an ASN once if it appears *anywhere* on the path,
so a mid-path tier-1 and a first-hop upstream are treated identically.

---

## 2. Egress HHI — provider concentration, three ways

> Herfindahl–Hirschman Index over the operators through which tests leave the
> country: $\mathrm{HHI} = \sum_i s_i^2$, where $s_i$ is operator $i$'s share of
> tests.

Each test is assigned **exactly one** egress operator, so the shares are a true
partition and the HHI is a proper one (1.0 = a single operator carries
everything; below ~0.25 is conventionally "competitive").

Three definitions of "the egress operator" are computed and reported side by
side (`transit_concentration.py:102`), because they answer different questions:

| Variant | Definition | Question it answers |
|---|---|---|
| `first` | First transit AS on the resolved AS path | Who is the upstream operator? |
| `out_of_country` | First AS at a hop *geolocated* outside the source country | Where does traffic physically cross the border? |
| `foreign_asn` | First transit AS *registered* outside the source country | Who owns the network carrying it? |

These diverge in a meaningful way. Domestic hops are frequently unresolved in
traceroute, so `first` can already be a foreign operator. A locally present ASN
may be foreign-registered (`foreign_asn` catches this, `out_of_country` does
not). A foreign-owned operator may hand traffic off inside the country
(`out_of_country` catches this, `foreign_asn` does not). Reporting all three is
deliberate — a large gap between them is itself a finding about how much of the
domestic path is invisible.

**Caveat — the denominator.** Tests with no qualifying egress operator are
excluded from the HHI, not counted as their own category. The count of excluded
tests is reported as `n_none`; when it is large relative to the total, the HHI
describes a subset and concentration may be over- or under-stated. Always read
`n_none` alongside the HHI.

**A second HHI exists and is not the headline.** `analyze_period` also computes
an *appearance-based* HHI over the transit-ASN counter (`appearance_hhi`, aliased
to `hhi`). Its denominator is total ASN *appearances* across tests, not tests, so
its shares are appearance shares rather than market shares — a test crossing four
transit ASNs contributes to four categories. It is retained for back-compatibility
and deliberately demoted in the main report. Related: `top3_share` sums three
per-test coverages, which overlap, so it is not a "share of the market" and can
in principle exceed 100%.

> **Known inconsistency:** the two-period comparative section
> (`report.py:1281`) still prints `tc['hhi']` — the appearance HHI — under the
> bare label "HHI", next to `top1_share`, which uses the per-test denominator.
> The two numbers in that row are not on the same footing, and the label does not
> say which HHI it is. This should be switched to the egress HHI or relabelled.

---

## 3. Egress HHI by source ASN — per-ISP concentration

The same first-transit egress HHI, computed **within each domestic ISP** that has
at least 5 international tests (`transit_concentration.py:234`), plus that ISP's
top egress operator and its share.

**Reads as:** whether a school's fate depends on which ISP serves it. Two
countries with identical national HHI differ materially if in one the
concentration is a shared national gateway, and in the other each ISP is
independently single-homed to a different upstream. Only this breakdown
separates those cases.

Plotted with a 0.25 reference line ("concentrated threshold") in
`transit_hhi_by_asn.html`.

**Caveat:** the 5-test floor drops small ISPs entirely; they are absent from the
table, not shown as zero.

---

## 4. IXP crossing rate — local peering

> Fraction of school tests whose path crosses an address annotated as belonging
> to an IXP (`associated_ixp` on any hop).

`ixp_crossing.py`, reported overall, by destination server, and by source ASN,
with the list of IXPs actually observed.

**Reads as:** the resilience argument is indirect — a country whose ISPs
interconnect locally keeps domestic traffic domestic, so a failure of
international transit degrades less. High crossing on *domestic* destinations
is the meaningful signal.

**Does not say:** that the IXP is a good thing on its own. A single national IXP
that everything crosses is itself a chokepoint — cross-read with §1. And the
metric depends entirely on IXP prefix annotation coverage; an unannotated
exchange is invisible, so a low rate can be a data gap rather than an absence of
peering.

---

## 5. Transit-country dependency and tromboning

`transit_countries.py` computes, in two independent views:

- **By IP geolocation of hops** (`geo_transit_dependency`) — where packets
  physically go.
- **By AS registration country** (`as_transit_dependency`) — whose network
  carries them.

and, most importantly for resilience, the tromboning statistics
(`transit_countries.py:585`):

| Field | Meaning |
|---|---|
| `n_local`, `n_local_leaving_geo`, `pct_local_leaving_geo` | Domestic-destination tests that transit a hop geolocated abroad |
| `n_local_leaving_as`, `pct_local_leaving_as` | Domestic-destination tests that transit a foreign-registered AS |

**Reads as:** the sharpest resilience finding the pipeline produces. Domestic
traffic that leaves the country is *avoidably* exposed — an international
outage takes down school-to-school and school-to-domestic-service connectivity
that had no physical reason to depend on it.

**Caveat:** the two views disagree on purpose and both have failure modes. Hop
geolocation is wrong often enough that a single mis-geolocated hop creates a
false trombone; AS registration country is a legal fact, not a physical one, and
flags locally-operating foreign-registered ISPs. A finding is solid when both
views agree; when only one fires, check the hops.

---

## 6. Path stability — route churn

> For each (school IP, destination server) flow with ≥3 tests, the number of
> distinct forward AS paths observed. Reported as `pct_stable` (fraction of
> flows that never changed path) and `mean_unique_paths`.

`path_quality.py:186`. Holding the destination fixed is deliberate — otherwise a
school testing against several servers would look unstable.

**This one is the most easily misread.** Stability is *not* resilience, and the
two point in opposite directions:

- Low stability can mean load balancing across multiple healthy paths (a sign of
  redundancy) or genuine routing instability (a sign of fragility). The metric
  does not distinguish them.
- Perfect stability (`pct_stable` = 100%) means the route never changed — which
  may mean there was never an alternative to change to.

Read it as a *descriptive* churn measure, and interpret direction only with the
other metrics: churn plus high loss is instability; churn plus low HHI is
redundancy.

**Caveat:** flows with fewer than 3 tests are excluded, so sparsely-measured
schools contribute nothing.

---

## 7. Reachability — forwarding completeness

> Fraction of traces where `is_reaching_dst_asn` is true; broken down by
> destination server and by source ASN.

`path_quality.py:65`. Banded in the report at 95% / 75%.

**Does not say** that unreachable means broken. The dominant cause of a trace
not reaching the destination ASN is ICMP rate-limiting or filtering at
intermediate hops, not a routing black-hole — the report says this, and it is
worth repeating because a 70% reachability figure looks alarming and usually is
not. The useful signal is *differential*: one server or one ISP much worse than
the rest.

---

## Supporting: efficiency, not resilience

**Geographic detour ratio** $\rho = d_{\text{path}} / d_{\text{gc}}$
(`path_quality.py:28`) — the polyline server → geolocated hops → school, over the
great-circle school–server distance. Anchored at both endpoints so that, by the
triangle inequality, $\rho \geq 1$ always; measurements with $\rho < 1$ are
dropped as mis-geolocated.

**Advisory circuitousness flags** (`advisory_flags.py`) — a conservative,
per-measurement flag written to `<cc>_advisory_flags.csv`. Two tiers: a
*route-outlier* tier (detour ratio above the per-destination median + 1.5·IQR
baseline, ≥1000 km of extra distance, **and** a corroborating hop well off the
source→destination corridor), and an *extreme* fallback (ρ ≥ 4.0) for routes
with too few measurements to form a baseline. Advisory only — nothing is removed
from the dataset. Full method, parameters and calibration history:
[`anomalies/methodology.md`](../anomalies/methodology.md).

Both measure whether a path is *wasteful*, not whether it is *fragile*. They
support a resilience argument only transitively: a domestic path that detours
5,000 km through a foreign hub is both inefficient and exposed. Do not report a
detour ratio as a resilience number on its own.

---

## What none of these measure

Stating the gap explicitly, because reviewers will ask:

- **No counterfactual.** Nothing here simulates a failure. "90% of tests cross
  AS X" is not "90% of traffic would be lost if AS X failed" — we do not observe
  the backup path, and BGP would reconverge.
- **No physical-layer diversity.** Two distinct transit ASNs may share one
  submarine cable or one terrestrial corridor. AS-level diversity can materially
  overstate physical diversity, and this pipeline has no cable or conduit data.
- **No capacity.** Every metric is a share of *tests*, not of bytes. A provider
  carrying 10% of tests may carry most of the capacity, or none of it.
- **No recovery dynamics.** No time-to-reconverge, no outage duration, no
  before/after of a real failure. The temporal module shows day-of-week and
  daily trends, not event response.
- **Vantage-point bias throughout.** Everything is derived from school-side
  M-Lab tests to a handful of servers. Concentration measured over that server
  set is not concentration over the country's full traffic mix.

## Reading them together

- **"Is international connectivity fragile?"** → chokepoint coverage (§1) +
  egress HHI (§2), then check §3 to see whether the concentration is national or
  per-ISP.
- **"Is the fragility avoidable?"** → tromboning (§5) + IXP crossing (§4). Local
  traffic leaving the country while a domestic IXP exists is the actionable case.
- **"Is the network unstable, or just diverse?"** → path stability (§6) is
  ambiguous alone; disambiguate with loss (`path_length_vs_loss`) and HHI.
- **Never** report reachability (§7) or detour ratio as a standalone resilience
  finding.
