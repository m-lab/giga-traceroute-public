# Analysis Modules — What Each One Does and How to Read It

This guide explains the ten analysis modules in `giga_traceroute/analysis/`. Each
module exposes a single `run(cfg, schools, period_label) -> dict` function, prints a
human-readable summary to stdout, writes interactive HTML plots to
`output/plots/<cc>/<period>/<analysis>/`, and returns a results dict that `report.py` formats
into `output/results/<country>/<cc>_analysis_results.md`.

**How to run them**

```bash
# All modules for a country
python -m giga_traceroute case_studies/mongolia/config.yaml

# A single module
python -m giga_traceroute case_studies/mongolia/config.yaml --only ixp_crossing
```

**Where to look at results**

| Artifact | Location |
|----------|----------|
| Interactive plots | `output/plots/<cc>/<period>/<analysis>/*.html` |
| Markdown report (all modules) | `output/results/<country>/<cc>_analysis_results.md` |
| Console summary | stdout during the run |

**Related docs**

- [`data_schema.md`](data_schema.md) — the BigQuery source table, the projected
  parquet the modules read, and the nested hop struct.
- [`resilience_metrics.md`](resilience_metrics.md) — the seven distinct notions of
  resilience across these modules, how each is computed, and what each does not say.
- [`anomalies/methodology.md`](../anomalies/methodology.md) — how circuitous measurements
  are flagged (`advisory_flags`), and the separate validity/trim rules that are not
  outlier detection.

A handful of shared concepts recur across modules — worth knowing up front:

- **Path extraction** — every module reads the nested `forward_updated_node_details`
  column (the traceroute hops) via core helpers: `extract_as_path` (deduplicated
  consecutive ASNs), `extract_hops` (IP-level hop list), `iter_nodes` (per-hop struct
  iterator), and country-path extraction (deduplicated consecutive `cc` codes).
- **Local vs international** — `cfg.classify_dst(schools)` labels each measurement by
  whether the destination M-Lab server is domestic or foreign, derived from
  `dst_country`. This split is the backbone of most comparisons.
- **Transit ASNs** — Google/M-Lab hosting ASNs (`server_hosting_asns` in the config)
  are excluded so transit analysis reflects the country's actual upstream providers,
  not the server's own network.

---

## 1. Topology Graphs (`topology_graphs`)

**Question:** What ASes, IXPs, schools, and M-Lab servers form the observed routing
topology, and how are they connected?

**What it does:** Builds two graphs from the traceroutes — an AS-level graph
(`build_as_graph`) and an AS+city-level graph (`build_as_city_graph`) — and renders
them as interactive HTML plus a GEXF export (for Gephi). The AS-city graph gets three
layouts: force-directed, hierarchical, and a layered Sankey.

**Outputs:**
- `as_graph.html`, `as_graph.gexf`
- `as_city_force_directed.html`, `as_city_hierarchical.html`, `as_city_layered_sankey.html`

**How to study it:** Start with the force-directed AS-city graph to see clusters and
which ASes act as hubs. Use the Sankey to read the *direction* of traffic (school →
domestic ISP → transit → server). Open the GEXF in Gephi for centrality/community
analysis. Look for: a single AS that every path funnels through (transit chokepoint),
domestic ASes that connect directly vs. those that detour abroad.

---

## 2. IXP Crossing (`ixp_crossing`)

**Question:** Which school traceroutes cross an IXP (Internet Exchange Point) address?
How does crossing vary by destination server and by source ASN?

**What it does:** Flags each measurement for IXP hops (`count_ixps` / `extract_ixps`),
then computes the overall crossing rate and breaks it down by destination server and
source ASN. Also lists the specific IXPs observed.

**Returns:** `overall_rate`, `n_crossing`, `n_total`, `by_server`, `by_asn`, `ixp_list`.

**How to study it:** A high crossing rate means ISPs are peering locally (good — keeps
traffic in-country and lowers latency). Read `by_asn` to see which ISPs peer at the IXP
and which bypass it; compare `by_server` to confirm domestic destinations cross IXPs
more than international ones. The `ixp_list` tells you *which* exchange is doing the
work. Pair this with Transit Countries — bypassing the IXP often means routing abroad.

---

## 3. Transit Countries (`transit_countries`)

**Question:** For traceroutes leaving the country to foreign servers, which countries do
they cross? Are the transit countries consistent? Do *domestic* tests ever leave the
country (a "tromboning" red flag)?

**What it does:** Extracts two kinds of country path per trace — by **IP geolocation**
of each hop (`cc`) and by **AS registration country** (the country an ASN is registered
in). It reports the most common country paths for foreign-destined tests, breaks transit
dependency down by source IP geolocation, destination server, and source ASN, and
specifically flags **local tests that transit through foreign countries**.

**How to study it:** The two views answer different questions — IP geolocation tells you
where packets physically go; AS registration tells you whose network carries them (a
locally-present ASN may still be foreign-registered). The most important signal is the
local-tests-leaving-the-country section: domestic traffic that loops through another
country is a latency and resilience problem. Cross-reference repeated transit countries
with Transit Concentration to see if one foreign hub dominates.

---

## 3b. Country Traversal Graph (`country_traversal`)

**Question:** Not *which* countries a path crosses, but *in what order* — and is any
country only ever reachable *through* another one?

**What it does:** Reads each international path as an ordered country sequence
(school → server, so the stored server → client path is reversed) and builds a directed
graph over country codes. It reports the most common ordered sequences, the directed
country-to-country transitions that make up the graph's edges, and a per-country **entry
structure**: how many distinct countries traffic arrives from, the share held by the
most common one, and the countries that precede it on *every* path reaching it
(`always_via`). A country entered from one foreign predecessor on ≥80% of its paths is
flagged **gated**. It also reports countries crossed by 100% of paths (**unavoidable**).

**How to study it:** This is the conditional complement to Transit Countries, which
treats a path's countries as an unordered set and so cannot distinguish a genuine
dependency from an inherited one. If country A is gated behind B, A's high share in the
transit tables is largely a consequence of the choice to route via B — B is where the
leverage is, and diversifying away from A means changing the B step. "Entered from" > 1
with no dominant predecessor is the healthy case: multiple observed ways in. Note that
being entered directly from the home country is marked *first hop*, not gated, since
every path's first step qualifies and it says nothing about foreign dependency.

**Caveats:** built from geolocated hops only, so an unmapped hop can make two countries
look adjacent; sequences are deduplicated at first appearance; and "unavoidable" is a
statement about the measured servers and window, not about routing in principle.

---

## 4. Transit Concentration (`transit_concentration`)

**Question:** How dependent is the country on a small number of transit providers for
international connectivity?

**What it does:** Computes the set of transit ASNs per measurement (excluding
server-hosting ASNs), then concentration metrics — the **HHI** (Herfindahl-Hirschman
Index) and **top-N share** — over the whole country. It looks up the registration
country of transit ASNs via Team Cymru whois to label them.

**How to study it:** HHI ranges 0–1; closer to 1 means a few providers carry almost all
international traffic (fragile — one outage or price change has outsized impact). Read
the top-N share alongside it: "top 3 ASNs carry 90%" is a concentration risk. Low
concentration with diverse transit is healthier. Combine with Transit Countries to see
whether the dominant providers are domestic or foreign.

---

## 5. Average Path Length (`avg_path_length`)

**Question:** How long are paths — in hops, AS hops, geographic distance, and countries
traversed — and how does that differ for local vs international destinations?

**What it does:** For each measurement computes four length metrics: IP hop count
(`extract_hops`), AS path length (`extract_as_path`), geographic distance
(`forward_distance` from HERMES, km), and country-path length (distinct countries). It
splits all four by local vs international destination and reports summary statistics
(mean, median, std, p25, p75).

**How to study it:** Compare the local vs international columns. Local paths *should* be
short (few hops, few ASes, small distance, one country). If local distance or country
count is high, traffic is detouring abroad — confirm against Transit Countries.
Internationally, large geographic distance with few AS hops is normal; many AS hops for
a short distance suggests inefficient routing.

---

## 6. Loss Analysis (`path_length_vs_loss`)

**Question:** How do AS path length and geographic distance correlate with packet loss?

**What it does:** Computes AS path length per trace (clipped at 8+ for display) and
draws box plots of `ndt_loss_rate` by AS count, with test counts annotated. It also
buckets by geographic distance and produces a distance-vs-loss scatter. Returns summary
tables `loss_by_as_count` and `loss_by_distance`.

**How to study it:** Look for a rising trend — more AS hops or more distance generally
means more loss. The interesting findings are the *deviations*: a specific AS-count
bucket with anomalously high loss points to a problematic provider at that path depth.
Always check the per-bucket test counts; a high median loss over very few tests is
noise, not a finding.

---

## 7. School Performance (`school_performance`)

**Question:** Which individual schools have consistently poor connectivity, and what do
the worst performers have in common?

**What it does:** Aggregates per school (`client_ip`) — test count, source ASN/city/geo,
median/mean/p95 RTT, median/mean throughput, median/mean loss, number of distinct
destination servers. It applies a minimum-tests threshold (`min_tests = 5`) so
single-test schools don't dominate, then flags **underserved** schools and clusters by
ISP, geography, and destination.

**Returns:** `per_school` table and `underserved` table.

**How to study it:** Sort the `per_school` table by median RTT or loss to find the worst
schools, then look for clustering in the `underserved` set — if the bad schools share an
ISP or a region, the problem is structural, not site-specific. p95 RTT reveals schools
with bad tail latency even when the median looks fine. This is the module that turns
country-level findings into an actionable list of sites.

---

## 8. Temporal Patterns (`temporal_patterns`)

**Question:** How do performance (RTT, loss, throughput) and routing vary by day of week
and over the measurement window?

**What it does:** Parses `partition_date` into dates and day-of-week, then aggregates
daily (test count, distinct IPs, median RTT/throughput/loss, and the share of tests to
local servers). Day-of-week aggregation surfaces weekly cycles.

**How to study it:** Look for congestion signatures — RTT/loss rising on weekdays or
during school hours, throughput dipping. A changing `pct_local` over time means routing
itself shifted (e.g. a new peering arrangement). Watch the daily test/IP counts: a day
with few tests gives unreliable medians, so don't over-interpret spikes on thin data.

---

## 9. Path Quality (`path_quality`)

**Question:** Are paths reaching their destination, taking geographic detours, stable
over time, and symmetric?

**What it does:** Four sub-analyses:
- **Reachability** — fraction of traces where `is_reaching_dst_asn` is true.
- **Geographic detour ratio** — actual path distance vs. the straight-line
  source→destination distance (`haversine_km`); >1 means detour.
- **AS path stability** — how often a school's AS path changes across its tests.
- **Reverse path asymmetry** — whether the return path differs from the forward path.

**How to study it:** Low reachability means traces die before the destination ASN
(filtering, or measurement gaps). A high detour ratio confirms inefficient/abroad
routing found elsewhere. Frequent AS-path changes for one school indicate load balancing
or instability. High asymmetry is normal on the Internet but extreme asymmetry can
explain RTT that looks worse than distance suggests.

---

## Reading the modules together

The modules reinforce each other — no single one tells the whole story:

- **Is the country routing efficiently?** → Transit Countries + Average Path Length +
  Path Quality (detour ratio). Local tests leaving the country, long local distances,
  and high detour ratios all point to the same problem.
- **How resilient is international connectivity?** → Transit Concentration (HHI) +
  Transit Countries (which foreign hubs) + IXP Crossing (is there local peering?).
  See [`resilience_metrics.md`](resilience_metrics.md) — these are seven separate
  notions, not one score, and several are easy to over-read.
- **Why is performance poor, and for whom?** → School Performance (who) + RTT
  Decomposition (where the latency is) + Loss Analysis (does path length explain loss) +
  Temporal Patterns (when).
- **What does the network look like?** → Topology Graphs as the visual map underlying
  all of the above.

A good workflow: skim the markdown report top-to-bottom for the headline numbers, open
the Topology Graphs to orient yourself, then drill into whichever module the report
flags an anomaly in, and confirm the finding against a second module before drawing a
conclusion.

