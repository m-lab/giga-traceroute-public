# School IP Pingability — Design

**Date:** 2026-09-08
**Status:** implemented 2026-09-08. Three material divergences from the
approved design are recorded in "What changed during implementation" below.

## Goal

Compute, per country per month, the fraction of GIGA school IPs that respond to
traceroute probing, at two granularities — the school's exact IP and the
school's ASN. Emit a table that pastes into a Google Doc, and two maps per
country showing where the responsive and unresponsive IPs are.

## The metric is a proxy, and every output must say so

The signal is `reach_dest` in
`mlab-collaboration.hermes_union.giga_meter_measurements` (8.04M rows, 24.5 GiB,
partitions from 2025-08-01). The M-Lab scamper trace's destination *is* the
client, so `reach_dest` = "the school's public egress address answered the
probe."

This is **traceroute-destination reachability, not ICMP echo**. Every table
header, figure title and CSV comment labels it **pingable-proxy**. Nothing in
this repo or in `mlab-collaboration` holds real ICMP data:
`hermes_union.giga_school_ips` carries only Censys/TCP + RIPE Atlas fields, and
`data/ip_iso3_date.parquet` has no reachability signal.

The coarser granularity is `is_reaching_dst_asn`, which — despite its name —
means the forward path reached the **client's** ASN, not the server's. This was
verified to 100% agreement with "any forward hop == src_asn" on KE, BW and ZM.
The naming invites the opposite reading and has already produced one wrong
published number, so the documented meaning travels with every output.

The two nest: an IP that answered must also have had its ASN reached. The
pipeline counts violations of that nesting rather than assuming it.

## Grain, keys and traps

**`id` is not unique.** 49,009 ids repeat in this table, and 16,936 of those
carry two different `src` values in two different months — genuine collisions
between distinct measurements, not just HERMES window duplicates. The dedupe key
is `(id, src, month)`, earliest `window_start` winning.

This deliberately differs from `core._HERMES_BROAD_QUERY_TEMPLATE`, which
dedupes on `(id, partition_date, src_asn, src_city)`. That key buckets by
`partition_date` and keys on geo fields that drift; do not copy it here.

**Month is `DATE_TRUNC(DATE(window_start), MONTH)`, never `partition_date`.**
`partition_date = DATE(window_start)` holds only for offset-0 rows and silently
drops ~61% of measurements, ASN-correlated. Consequence: **no partition pruning**
— the query is a deliberate full scan of the narrow columns.

**Geolocation drifts.** `src_city`/`src_lat`/`src_lon` are re-derived per day, so
one IP can carry several fixes within a month. Each IP-month takes its **modal**
fix, not the latest, so a single bad geolocation day cannot move a dot.

## Metric definition

Per IP-month, for each of the two granularities:

```
frac        = n_reach / n_meas
responsive  = frac >= 0.5          # majority rule
```

Per country-month:

```
frac_ip  = responsive_ips / measured_ips
```

The denominator is IPs *measured* that month. Rows where the reachability column
is `NULL` leave the denominator and are counted separately as coverage.

The **measurement-level** fraction (`n_reach / n_meas` pooled over all IPs) is
emitted alongside the IP-majority fraction. The two can diverge sharply when a
few high-volume IPs dominate; publishing only one invites a Simpson's-paradox
misreading.

## Scope

The 28 case-study countries (every `case_studies/*/config.yaml` `country_code`
except the template's `XX`). Maps cover the latest complete month.

## Architecture

```
pingability/
  __init__.py
  query.py      # SQL builder + fetch/cache to one parquet
  metrics.py    # dedupe-aware aggregation, majority rule, validity checks
  maps.py       # two scattergeo figures per country
  emit.py       # long CSV + markdown + Gdoc-pasteable HTML
  __main__.py   # CLI
tests/test_pingability.py
```

Pure functions live in `metrics.py` and are tested without BigQuery or plotly.
`query.py` is the only module that touches BigQuery; `__main__.py` is a thin
driver. This puts logic under `scripts/` rather than the repo's usual
`giga_traceroute/<lib>.py` + `scripts/<driver>.py` split, by request.

### Query

One query, aggregating server-side to `(src_country, month, src)` grain so the
download stays small regardless of Uzbekistan's volume (UZ is ~77% of the
measurement table).

1. `deduped` — `ROW_NUMBER() OVER (PARTITION BY id, src, month ORDER BY window_start)`, keep `rn = 1`
2. `geo` — modal `(src_lat, src_lon, src_city)` per `(src_country, month, src)`
3. final — per IP-month counts joined to the modal fix

Selected columns: `id, src, src_country, window_start, reach_dest,
is_reaching_dst_asn, src_lat, src_lon, src_city`. Result is cached to
`output/cache/pingability_ip_month.parquet` and reused unless `--refresh`.

Billed to `mlab-collaboration` (needs the `ls3748@columbia.edu` ADC identity).
A dry run reports bytes scanned before any real execution.

### Outputs

`output/pingability/`

| File | Purpose |
|---|---|
| `pingability_country_month.csv` | tidy long format, one row per country-month |
| `pingability_country_month.md` | same table for the repo and for chat |
| `pingability_country_month.html` | pastes into a Google Doc as a real table |
| `<CC>/pingability_ip_<month>.json` | map 1 — `reach_dest` per school IP |
| `<CC>/pingability_asn_<month>.json` | map 2 — `is_reaching_dst_asn` per school IP |
| `index.html` | loads Plotly once, renders every figure |
| `<CC>/*.png` | static export, when `kaleido` is installed |

Markdown and TSV both paste into Google Docs as *plain text*; the HTML table is
what survives as a table, which is why it exists.

Columns in the table: `country, month, n_ips_measured, n_ips_responsive_ip,
frac_ip, n_ips_responsive_asn, frac_asn, frac_ip_measurement_level,
frac_asn_measurement_level, n_ips_lowvol, geo_coverage, nesting_violations`.

### Maps

Two `scattergeo` figures per country for the latest complete month. One marker
per school IP at its modal location, colour = fraction responsive on a fixed
0–1 scale (so the two maps and all countries are comparable), size = log
`n_meas`. Written through `giga_traceroute.plotting.write_plotly_json` — the
repo's `tests/test_plotting.py` scans `scripts/` and fails on any raw
`write_html`, and inlining Plotly per figure would cost 4.85 MB × 56.

### Privacy

Hover text shows city, counts and fractions. The school's egress IP appears
**only** when `GIGA_EXCLUDE_SCHOOLS=0` is set explicitly — an IP next to a
lat/lon is re-identifying. Unset means excluded, matching
`report.py` and `webapp/catalog.py`; the helper is mirrored locally with a
docstring pointing at them, as `report.py` already does.

## Testing

`tests/test_pingability.py`, written before the implementation:

- duplicate `(id, src, month)` collapses to one row, earliest `window_start` wins
- one `id` with two different `src` values in two months keeps **both** rows
- majority rule at exactly `0.5` counts as responsive
- `NULL` reachability leaves the denominator and lands in the coverage count
- country-month fraction equals `responsive_ips / measured_ips`
- nesting violations (`reach_dest ∧ ¬is_reaching_dst_asn`) are counted, not dropped
- modal-geo picker returns the most frequent fix, not the latest, under drift
- low-volume IPs (`n_meas < 3`) are flagged
- the IP appears in hover text only when the gate is explicitly opened

## Known limits

The count is **IP-keyed**. "Fraction of schools" is really fraction of *IPs*,
and the IP-to-school ratio ranges 0.92x–11.6x across this corpus with no
consistent direction. Outputs say "school IPs", never "schools".

1,235 ids (0.02%) disagree on `reach_dest` across windows. At that magnitude the
earliest-window tie-break is immaterial, but it is a documented choice rather
than an accident.

## What changed during implementation

Three things the approved design got wrong, each found by running it.

### 1. The population is Giga Meter client IPs, not school IPs

`giga_meter_measurements` is **not** filtered to registry schools. Month-matched
against `hermes_union.giga_school_ips`, **59.6% of IP-months are
registry-listed**, ranging 6% (KE) to 100% (CG).

An earlier comparison against a *static* `school_ips/KEN.csv` snapshot suggested
3.6%; that number is wrong and is an artefact of comparing 17 months of
measurements to one point-in-time CSV while school IPs churn.

The responsive fraction is fairly robust to the filter in aggregate — 11.2% over
all IPs against 10.4% registry-only — but not per country: LK 10.0% → 1.9%,
TT 30.8% → 44.5%, NA 70.6% → 77.3%.

**Registry snapshots stop at 2026-05.** 2026-06 holds 1,744 IPs against ~52,000
in May, and there is nothing after. So registry-filtered columns cannot cover the
months the maps target.

Resolution: report **both** populations. Unsuffixed columns are every Giga Meter
client IP; `*_registry` columns restrict to registry-listed IPs and are `n/a`
where no snapshot exists, never 0 — reporting 0% there would invent a collapse.
`registry_snapshot_ips` carries the month's snapshot size so a thin month is
visible.

### 2. Maps aggregate by coordinate, not per IP

The design said one marker per school IP. That is not plottable and never
carried the information it implied: in August 2026, **137,734 IPs sat at 1,514
distinct coordinates** — Kenya's 18,328 IPs at 32 of them, ~573 markers stacked
per point. HERMES geolocates at city level, so per-IP markers are false
precision.

They were also 49 MB of inlined page. Markers are now one per distinct
coordinate, coloured by the share of IPs there that are responsive and sized by
how many IPs sit there.

A consequence worth keeping: the maps now render **no IP address at all**, so
the `GIGA_EXCLUDE_SCHOOLS` hover gate became unnecessary. Aggregation is a
stronger guarantee than gating, and the test asserts no IP leaks whichever way
the flag is set.

### 3. One page per country, not one combined page

50 figures on a single page came to 854 kB even after aggregation — over the
300 kB artifact budget. Each country now gets `<CC>/index.html` (~35–123 kB,
Plotly once from CDN with SRI), and the landing page carries links and a summary
table but no figure data, so it stays ~5 kB. `tests/test_pingability.py`
enforces the budget across every generated page; the Gdoc table HTML is exempt
and documented, because it is pasted rather than served.

### Smaller findings

- **The Arrow/gRPC download path is not always available.** `create_bqstorage_client=True`
  failed here with a DNS error for `bigquerystorage.googleapis.com`. `query.py`
  now falls back to the REST download, which also covers the known 403 when the
  caller lacks `bigquery.readsessions.create`.
- **Coverage is 17 months, 2025-05 → 2026-09**, not the 14 the design assumed.
  `window_start` reaches back before the partition range, which is the same
  offset behaviour that makes `partition_date` unusable here.
- **The nesting check passes.** 794 of 7,230,737 measurements (0.011%) have
  `reach_dest` true with `is_reaching_dst_asn` false. The warning threshold is
  0.5%, so this reports as negligible rather than as an alarm.
- **Reachability is never NULL** in practice: `n_ip_known == n_asn_known ==
  n_meas` across all 7.23M measurements. The NULL-handling path is retained but
  never fires on current data.
- **The newest month is partial.** 2026-09 is data to the run date; the table
  includes it and the notes say so, and the maps default to the newest
  *complete* month instead.
