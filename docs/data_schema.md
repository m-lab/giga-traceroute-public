# Data Schema — the GIGA traceroute table

The pipeline's traceroute data comes from
`mlab-collaboration.hermes_union.giga_meter_measurements`
(`transient_events_with_as_and_geoloc` is the pre-flag fallback), cached as one
parquet per country × period under `output/cache/`.


---

## 1. Source table fields

### Identity and endpoints

| Field | Type | Meaning |
|---|---|---|
| `id` | STRING | Measurement ID; joins to the NDT/M-Lab record |
| `src` | STRING | Client IP — renamed to `client_ip` in the projection, matched against the school IP list |
| `dst` | STRING | Server IP |
| `partition_date` | DATE | Partition key; the day this row was written, **not** the measurement date |
| `window_start` | TIMESTAMP | The measurement time |
| `start` | INTEGER | Measurement start, epoch |
| `ip_version` | STRING | `"4"` / `"6"` |
| `client_name` | STRING | Client software label; carries the giga-meter flag upstream |
| `total_windows` | INTEGER | Number of HERMES windows this measurement appears in |
| `is_consistent` | BOOLEAN | HERMES cross-window consistency flag |

### Source-side annotation

| Field | Type | Meaning |
|---|---|---|
| `src_country` | STRING | ISO-2 country of the client; the country filter in every pipeline query |
| `src_state` | STRING | Sub-national region |
| `src_city` | STRING | City — re-derived per day, so it drifts across copies |
| `src_lat`, `src_lon` | FLOAT | Client geolocation; the school-side anchor for detour ratio |
| `src_asn` | INTEGER | Client ASN |
| `src_asn_name` | STRING | Client AS name; sparse, backfilled from CAIDA AS Rank |

### Destination-side annotation

| Field | Type | Meaning |
|---|---|---|
| `dst_country` | STRING | ISO-2 country of the M-Lab server; drives the local/international split |
| `dst_city`, `dst_lat`, `dst_lon` | STRING/FLOAT | Server location; the server-side anchor for detour ratio |
| `dst_site` | STRING | M-Lab site code (e.g. `icn02`); the per-server grouping key |
| `dst_asn` | INTEGER | Server ASN; excluded from transit via `server_hosting_asns` |

### Performance

| Field | Type | Meaning |
|---|---|---|
| `ndt_rtt` | FLOAT | NDT minimum RTT (ms) |
| `ndt_throughput` | FLOAT | NDT download throughput |
| `ndt_loss_rate` | FLOAT | NDT loss rate |
| `traceroute_rtt` | FLOAT | RTT from the traceroute|
| `median_upload_throughput` | FLOAT | Upload throughput |

### Traceroute

| Field | Type | Meaning |
|---|---|---|
| `forward_updated_node_details` | RECORD REPEATED | The forward traceroute — hop structs, AS/geo/IXP-annotated (§3) |
| `reverse_updated_node_details` | RECORD REPEATED | Reverse traceroute (RevTr), same struct plus three extra fields (§3) |
| `forward_distance` | FLOAT | Geographic length of the forward path (km) |
| `reverse_distance` | FLOAT | Same, reverse |
| `both_way_distance` | FLOAT | Round-trip geographic distance |
| `is_reaching_dst_asn` | BOOLEAN | Does trace reached the destination ASN?|
| `reach_dest` | BOOLEAN | Reached the destination *IP*; stricter than reaching the ASN |
| `is_virtual` | BOOLEAN | Does it reach a virtual server (i.e., Google Cloud) |
| `forward_loop`, `reverse_loop` | BOOLEAN | A routing loop was observed in that direction |
| `forward_unresponse_within_AS` | BOOLEAN | Unresponsive hops inside an AS, forward (field name typo is real) |
| `reverse_unresponsive_within_AS` | BOOLEAN | Same, reverse |

### Reverse-traceroute provenance

| Field | Type | Meaning |
|---|---|---|
| `revtr_id` | INTEGER | RevTr request ID |
| `revtr_system_label` | STRING | Which RevTr system produced it |
| `revtr_stop_reason` | STRING | Why the reverse trace terminated |
| `revtr_fail_reason` | STRING | Failure reason when it did not complete |
| `is_try_from_destination_AS` | BOOLEAN | Whether RevTr attempted from within the destination AS |

### Baselines

Reference values for comparing a measurement to "normal" for its site/city.
None are used by this repo's analyses. All FLOAT:
`number_of_measurements_baseline`, `number_of_unique_src_ips_baseline`,
`unique_ip_count_per_site`, `measurement_count_per_site`,
`baseline_median_rtt`, `baseline_median_throughput`,
`baseline_median_upload_throughput`, `baseline_median_loss`,
`city_median_rtt`, `city_oneth_percentile_rtt`, `city_tenth_percentile_rtt`,
`city_ninetyth_percentile_rtt`, `city_median_throughput`,
`city_ninetyth_percentile_throughput`.

### Anomaly detection

The HERMES event-detection layer. The GIGA pipeline ignores all of it.

Scalars: `anomaly_ratio_rtt`, `anomaly_rtt_count`, `anomaly_ratio_throughput`,
`anomaly_throughput_count`, `anomaly_ratio_upload_throughput`,
`anomaly_upload_throughput_count`, `anomaly_loss_ratio`, `difference_latency`,
`difference_throughput`, `difference_upload_throughput`.

| Record | Sub-fields |
|---|---|
| `wasserstein_throughput_result` | `distance`, `p_value` |
| `wasserstein_upload_throughput_result` | `distance`, `p_value` |
| `mann_whitney_latency` | `U`, `Z`, `p_value`, `meanU`, `stdU` |
| `mann_whitney_throughput` | `U`, `Z`, `p_value`, `meanU`, `stdU` |
| `mann_whitney_upload_throughput` | `U`, `Z`, `p_value`, `meanU`, `stdU` |
| `t_test_latency` | `t_stat`, `degrees_of_freedom`, `p_value`, `mean1`, `mean2`, `se1`, `se2` |

---

## 2. Projected parquet

`build_query()` selects 24 of the 75 columns. This is the schema of every
`output/cache/giga_<CC>_<period>.parquet` and what every analysis module codes
against.

| Column | Arrow type |
|---|---|
| `id` | string |
| `partition_date` | date32[day] |
| `window_start` | timestamp[us, UTC] |
| `client_ip` | string (renamed from `src`) |
| `src_country`, `src_state`, `src_city` | string |
| `src_lat`, `src_lon` | double |
| `src_asn` | int64 |
| `src_asn_name` | string |
| `dst_country`, `dst_city`, `dst_site` | string |
| `dst_lat`, `dst_lon` | double |
| `dst_asn` | int64 |
| `ndt_rtt`, `ndt_throughput`, `ndt_loss_rate` | double |
| `forward_updated_node_details` | list\<struct\> (§3) |
| `reverse_updated_node_details` | list\<struct\> (§3) |
| `forward_distance`, `reverse_distance` | double |
| `is_reaching_dst_asn` | bool |

The broad-HERMES projection is the same minus `window_start`.

Arrow infers types per file, so an all-NULL nested field can land as `null`
type rather than its BigQuery type (observed: `clli`, `ixp_partition_date`).
Read hop fields through `iter_nodes` / `extract_hops`, which tolerate this.

---

## 3. The hop struct

Both traceroute columns are REPEATED records — one entry per hop, in TTL order.

### Shared fields

| Field | Type | Meaning |
|---|---|---|
| `ttl` | INTEGER | Hop index |
| `addr` | STRING | Hop IP address |
| `rdns_name` | STRING | Reverse DNS |
| `rtts` | FLOAT | RTT to this hop (ms); a single value despite the plural name |
| `associated_asn` | INTEGER | Hop ASN — the input to `extract_as_path` |
| `associated_org` | STRING | Org name for the ASN |
| `associated_peeringdb_name` | STRING | PeeringDB name; preferred over `associated_org` |
| `associated_ixp` | STRING | IXP name if the hop is an IXP address — the input to `count_ixps` |
| `latitude`, `longitude` | FLOAT | Hop geolocation; the polyline vertices for detour ratio |
| `place`, `metro`, `clli` | STRING | Location labels |
| `cc` | STRING | Hop country — the input to country-path extraction |
| `score` | FLOAT | Geolocation confidence |
| `geo_source` | STRING | Which geolocation database produced the fix |
| `geo_partition_date` | DATE | Vintage of the geo snapshot used |
| `ixp_partition_date` | DATE | Vintage of the IXP snapshot used |
| `facilities_info` | RECORD REPEATED | Candidate colo facilities: `facility_name`, `facility_city`, `distance_km` |
| `cumulative_distance_km` | FLOAT | Distance along the path up to this hop |
| `distance_to_destination_km` | FLOAT | Remaining distance to the destination |
| `speed_of_internet_fiber` | FLOAT | Misnamed: a lower-bound RTT in **ms**, not a speed (§4) |
| `distance_rtt_check` | STRING | `"Above threshold"` / `"Below threshold"` — geolocation-vs-RTT plausibility (§4) |
| `above_baseline_flag` | STRING | Hop RTT above its baseline |
| `increasing_latency_flag` | STRING | Latency monotonicity check |

### Forward-only

| Field | Type | Meaning |
|---|---|---|
| `baseline_consistency_flag` | STRING | Consistency against the hop's baseline |

### Reverse-only

| Field | Type | Meaning |
|---|---|---|
| `hop_type` | INTEGER | RevTr hop provenance |
| `is_interdomain_symmetry` | BOOLEAN | Whether this measurement relies on interdomain assumptions|
| `is_fishy_type_4` | BOOLEAN | RevTr quality flag on type-4 hops |

The two structs are not interchangeable — code walking both must not assume a
common field set beyond the shared list.

---

## 4. `distance_rtt_check` and `speed_of_internet_fiber`

Both are computed upstream in HERMES (`04_mapping_union.sql`), not in this repo.
No analysis module here reads them, but they are the standard sanity check on a
hop's geolocation, so the definition is recorded here.

`speed_of_internet_fiber` is **not** a speed. It is a lower-bound one-way
traversal time in milliseconds for the whole path *via this hop*, assuming light
in fiber propagates at 200 km/ms (≈ ⅔ c):

```
speed_of_internet_fiber = cumulative_distance_km / 200
                        + distance(hop, far_endpoint)_km / 200
```

That is, distance already travelled to reach this hop, plus distance still to
go, converted to milliseconds. The canonical hop struct in newer HERMES exposes
the same quantity under the honest names `fiber_lower_bound_rtt_ms` and
`propagation_speed_km_s = 200000`.

`distance_rtt_check` compares that bound against the hop's measured `rtts`:

| Value | Condition | Meaning |
|---|---|---|
| `"Above threshold"` | `speed_of_internet_fiber > rtts` | The measured RTT is *faster* than physics allows for the claimed geolocation — so the geolocation is likely wrong |
| `"Below threshold"` | otherwise | Consistent; the RTT is achievable given the claimed positions |
| `NULL` | any of `cumulative_distance_km`, hop lat/lon, or endpoint lat/lon is NULL | Not computable |

The naming is counter-intuitive: `"Above threshold"` is the *bad* case (implausible
geolocation), not the good one. HERMES's own path-attribution code treats
`"Above threshold"` as the flagged state (`path_local_attribution.py`).

Two caveats when using these fields:

- The bound is one-way over the full path distance, so it is compared against a
  round-trip `rtts`. It is therefore a loose bound — it flags only clear
  contradictions, not marginal ones.
- **Suspected upstream bug (verified in the SQL, not yet with M-Lab):** in the
  forward-path CTE the NULL guard and `distance_to_destination_km` use
  `src_lat`/`src_lon` (correct — the forward trace runs server → client, so the
  far endpoint is the client), but the `speed_of_internet_fiber` and
  `distance_rtt_check` expressions in that same CTE measure to `dst_lon`/`dst_lat`.
  The reverse CTE uses `dst` consistently throughout. If confirmed, forward-path
  values of both fields are computed against the wrong endpoint.
