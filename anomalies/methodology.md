# Outlier Identification — Methodology

**Was this already documented?** Only partially, and in one place it is now
wrong:

- [`resilience_metrics.md`](../docs/resilience_metrics.md) → *Supporting: efficiency,
  not resilience* — a correct six-line summary, no parameters or rationale.


This file is the current, code-checked description. It documents the one real
outlier detector (`advisory_flags`) plus the separate validity and trimming
rules that live in other modules and are easy to confuse with it.

---

## 1. What counts as an outlier here

There is exactly **one** outlier detector in the pipeline:
`giga_traceroute/analysis/advisory_flags.py`, which flags *circuitous
individual measurements* — paths that take a much longer geographic route than
their peers to the same server.

Three properties are deliberate:

- **Advisory only.** Flagged measurements are written to a CSV and are never
  removed from the dataset, from any aggregate, from the report, or from the
  viewer. GIGA can recompute their own statistics excluding the IDs if they
  choose.
- **Relative, not absolute.** A path is an outlier only against *other paths
  to the same destination server*. A route that is uniformly circuitous is a
  server-placement fact, not an anomaly (see §4).
- **Conservative.** Two independent signals must agree, and a large *absolute*
  excursion is required on every tier.

Everything else in the pipeline that touches extreme values does so as a
**validity filter** or a **plot trim**, not as outlier detection. Those are
listed in §8 so they are not mistaken for this.

---

## 2. The signals

### Geographic detour ratio ρ

    ρ = path_km / gc_km

- `gc_km` — great-circle distance from the school (`src_lat/lon`) to the M-Lab
  server (`dst_lat/lon`), via `core.haversine_km`.
- `path_km` — `path_quality.anchored_path_km(row)`: the length of the polyline
  **server → each geolocated hop (in TTL order) → school**. Hops without
  usable coordinates are skipped; `(0, 0)` counts as missing.

Anchoring the polyline at the same two endpoints the great circle uses means,
by the triangle inequality, `path_km ≥ gc_km`, so **ρ ≥ 1 always**. Any ρ < 1
is a geolocation error by construction, not a short path. The same function
backs the report's Path Quality section, so the numbers agree.

### Absolute extra distance

    extra_km = path_km − gc_km

Required on every tier. Without it a short baseline flags trivially: a 10 km
hop-to-hop wander on a 10 km school→server distance is ρ = 7 but only +60 km
of real detour.

### Unexpected distant transit

A hop qualifies when all three hold:

1. its country `cc` differs from **both** the source and destination country;
2. it has valid coordinates;
3. routing *through it* costs at least `corridor_excess_km` extra:
   `haversine(src, hop) + haversine(hop, dst) − gc_km ≥ corridor_excess_km`.

The de-duplicated country list is reported as `unexpected_transit_countries`.
This is the corroborating signal: it turns "the polyline is long" into "the
path demonstrably left the corridor via a specific foreign country".

---

## 3. The rule, exactly as implemented

`flag_period()` in `advisory_flags.py`:

```
# Step 1 — candidate set ("considered")
for each measurement:
    skip unless src and dst both have valid coordinates
    skip unless gc_km >= min_gc_km            # 50 km: degenerate baseline
    compute rho, extra_km

# Step 2 — per-route baseline, over the considered set
for each dst_site:
    ratios = rho of every considered measurement to that server
    threshold[dst_site] = median(ratios) + outlier_k * IQR(ratios)
                          if len(ratios) >= min_route_n else +inf

# Step 3 — flag
for each considered measurement:
    skip unless extra_km >= min_extra_km      # 1000 km
    skip unless rho      >= detour_floor      # 2.5
    if threshold[dst_site] is finite:
        # route-outlier tier (primary; ~99.9% of all flags)
        flag if rho > threshold[dst_site] AND unexpected_transit_countries != []
    else:
        # extreme tier (fallback only, when the route has too few peers)
        flag if rho >= detour_extreme         # 4.0
```

Points that are easy to get wrong:

- The baseline is **per `dst_site`**, computed **within one data period**, and
  over the whole *considered* set for that route — including measurements that
  are themselves below `min_extra_km`/`detour_floor` and can never be flagged.
- `rho > threshold` is **strict**. Ties do not flag.
- The `extreme` tier is **not** an independent escape hatch. On any route with
  `min_route_n` or more measurements, a ρ = 40 path is flagged *only* if it also
  beats its route baseline and carries unexpected distant transit. This is
  intentional (§4).
- ρ < 1 measurements (mis-geolocated) are not explicitly dropped here — they
  are excluded anyway by `rho >= detour_floor`.

### Parameters

All live in `DEFAULTS`, and each is overridable per country via an optional
`advisory:` block in `config.yaml` (`_params()` merges over the defaults).
**No case study currently overrides anything** — every number below is what
the whole corpus runs with.

| Param | Default | Meaning |
|---|---|---|
| `outlier_k` | 1.5 | k in the per-route `median + k·IQR` baseline |
| `min_route_n` | 8 | measurements a route needs before it gets a baseline |
| `detour_floor` | 2.5 | minimum ρ for any flag |
| `detour_extreme` | 4.0 | ρ that flags on a route with no baseline |
| `min_extra_km` | 1000 | minimum absolute excess distance, all tiers |
| `min_gc_km` | 50 | skip below this school→server distance |
| `corridor_excess_km` | 1000 | how far off the corridor a hop must sit to count |

---

## 4. Why route-relative, and not absolute

The first implementation was absolute: `ρ ≥ 4 AND extra_km ≥ 1000`. It flagged
**45.2% of the corpus**, because a country whose only reachable M-Lab server
sits in a neighbouring country is reached by a systematically tromboned path —
so *every* measurement looked circuitous:

| Country | Flag rate, absolute rule | After route-relative rule |
|---|---|---|
| Benin | 100% | 0% |
| Sri Lanka | 97% | 6% |
| Albania | 94% | — |
| **Corpus overall** | **45.2%** | **6.0%** |

(Measured in commit `0722ea6`, 2026-07-15.)

A 100% flag rate carries no information. The fix reframes the question from
"is this path long?" to "**is this path unusual for its route?**" — structural
tromboning shows up in the route's own median and therefore flags nothing,
which is correct: it is a server-placement finding, reported by
`transit_countries`, not a per-measurement anomaly.

The `extreme` tier survives only as a fallback so that routes with too few
peers to form a baseline still behave as they did before.

---

## 5. Output

One CSV per country, written after the period loop by
`advisory_flags.write_csv()`:

    output/results/<country>/<cc>_advisory_flags.csv

One row per flagged measurement, all periods combined; header-only when
nothing flags. Columns:

    measurement_id, period, src_country, src_asn, src_asn_name,
    dst_site, dst_city, dst_country, n_hops, gc_km, path_km, extra_km,
    detour_ratio, path_countries, path_asns, unexpected_transit_countries,
    ndt_rtt_ms, flag_reason

`flag_reason` states the tier and every number that produced the verdict, so a
row is auditable without re-running anything:

    route-outlier detour ρ=50.9 (dst tgd01 median+1.5·IQR=36.2),
    +6,193 km via distant transit: [AT, DE, IT, SE]

The CSV is deliberately **not** rendered in the markdown report — a flag is not
a finding, and the narrative does not carry one.

The viewer does offer it as a **download**, per period, next to that period's
raw parquet: `/download/advisory/<cc>/<period>.csv`, sliced out of the
country-wide CSV on the `period` column. It is labelled advisory on the page,
and it rides the same publication gate as the parquet — hidden in a public
export unless `GIGA_PUBLISH_ADVISORY=1` opts it in, because a measurement UUID
resolves to an M-Lab row and so the list discloses which tests are school
tests. See [`../webapp/README.md`](../webapp/README.md).

---

## 6. Corpus state

Counted from the committed advisory CSVs (the August-2026 corpus refresh,
commit `dfa2069`; all periods per country):

- **79,246** flagged measurements across 28 countries.
- **79,127 (99.85%)** from the route-outlier tier, **119 (0.15%)** from the
  extreme fallback — i.e. the fallback is genuinely a fallback.
- Concentrated in the high-volume countries: UZ 24,875 · LK 19,544 · AL 18,409
  · KZ 3,790 · FJ 3,331 · BA 2,886, then a long tail. KN and LS flag nothing.

These are counts, not rates: the CSV carries no denominator, so a flag rate
has to come from the per-period measurement totals in the country's report.

---

## 7. Limitations

- **It inherits hop geolocation.** ρ is only as good as the hop lat/lon in
  HERMES. A single badly-placed hop inflates the polyline; the anchoring makes
  ρ ≥ 1 but does not make it correct. The unexpected-transit corroboration
  exists to blunt this — a flag needs a hop that is both far off-corridor *and*
  in a third country — but a systematically mis-geolocated hop can satisfy
  both.
- **`median + 1.5·IQR` is not a tail model.** Detour-ratio distributions per
  route are skewed and often multi-modal (two provider egress paths). The
  threshold is a robust, order-statistic cut, chosen for transparency, not a
  fitted tail. It has no false-positive rate attached, and none is claimed.
- **`min_route_n = 8` is a hard boundary.** A route with 7 measurements is
  judged by the absolute rule, one with 8 by its own baseline. Countries with
  thin per-server volume sit near that edge.
- **Baselines are per period.** A route's threshold is recomputed each period,
  so the same path can flag in one month and not the next if the route's own
  distribution moved. Comparisons across periods are of flag *sets*, not of a
  fixed threshold.
- **One verdict per measurement, not per hop.** The module does not identify
  *which* hop is anomalous, and it is not a per-hop anomaly detector.
- **Efficiency, not fragility.** A detour is waste, not exposure. Do not report
  a flag rate as a resilience number — see
  [`resilience_metrics.md`](../docs/resilience_metrics.md).

---

## 8. Not outlier detection — the other extreme-value rules

These are separate mechanisms with separate purposes. Listing them because
they are routinely mistaken for the above.

| Rule | Where | Purpose |
|---|---|---|
| Drop tests with detour ratio < 1 | `path_quality.py:120` | **Validity.** ρ < 1 is impossible (§2), so the test is mis-geolocated. Dropped from the detour distribution only, with a printed count. |
| Speed-of-light feasibility | `interesting_paths.py` (`_feasible_light`, `hops_feasible`) | **Validity.** An RTT below `2·distance/c` (≈0.00667 ms/km) cannot happen; hop-level check allows 5% slack. Used to keep impossible traces out of the showcased example paths. |
| RTT ≥ 5000 ms treated as a sentinel | `interesting_paths.py:MAX_VALID_RTT_MS` | **Validity.** Error value (e.g. uint32 max), not a real latency. |
| Keep only the 5th–95th percentile | `temporal_patterns.py:119` | **Plot trim.** Day-of-week boxes should show the typical range; box outlier points are also disabled since the tails are already gone. Affects the figure, not any statistic. |
| "Underserved" schools | `school_performance.py:54` | **Ranking, not outliers.** A school IP is flagged when its median loss **and** median RTT are both at or above that country's own 75th percentile. Relative by construction, so "% underserved" is not comparable across countries — the report says so. (The inline code comment says "OR"; the code, and the report prose, are AND.) |
| `n_tests >= 5` per school | `school_performance.py:46` | **Support threshold.** Sparsely-measured school IPs are excluded rather than reported with noisy medians. |
| `n_tests >= 3` per flow | `path_quality.py:202` | **Support threshold.** Path stability needs repeated tests on the same (client_ip, dst_site) flow to be meaningful. |

---

## 9. Running and tuning

```bash
# Just this module, one country, all periods
python -m giga_traceroute case_studies/albania/config.yaml --only advisory_flags

# Tune for one country without touching code — config.yaml:
advisory:
  outlier_k: 2.0
  min_route_n: 12
```

Behaviour is pinned by `tests/test_advisory_flags.py` (`pytest
tests/test_advisory_flags.py`): direct paths do not flag, short high-ρ paths do
not flag, corroboration is required, the `min_gc_km` guard holds, uniformly
circuitous routes flag nothing, and the CSV schema is complete with
header-only output on empty input.

If you change any parameter, re-report the corpus flag rate alongside it. The
45.2% → 6.0% swing in §4 is the reason this method looks the way it does, and
it was only visible corpus-wide.
