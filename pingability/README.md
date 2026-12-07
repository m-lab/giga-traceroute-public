# Pingability: do school IPs answer a probe?

A separate study from the traceroute pipeline in `giga_traceroute/`. It asks,
per country and month, what share of Giga Meter client IPs respond when M-Lab
probes them back, and then checks that number against real ICMP from RIPE Atlas.

It reads the same `giga_meter_measurements` table and case-study list as the
pipeline, and borrows one helper from it (`giga_traceroute.plotting` for writing
figures); the pipeline imports nothing from here. Nothing here runs in the
monthly refresh; it is run by hand.

## The metric is a proxy

The signal is `reach_dest` in
`mlab-collaboration.hermes_union.giga_meter_measurements`: whether the M-Lab
scamper traceroute reached the client's address. That is **traceroute
reachability, not ICMP echo**, so every table, figure and CSV labels it
*pingable-proxy*. Counts are per IP, not per school (see the IP-to-school ratio
notes in the top-level README). The Atlas validation below exists to measure how
far the proxy is from real ping.

## Layout

| Path | What it is |
|---|---|
| `query.py` | The one BigQuery query, aggregated server-side to `(country, month, IP)` |
| `metrics.py` | Pure pandas: responsiveness per country, month and ASN |
| `emit.py`, `maps.py` | Tables (CSV, Markdown, HTML) and per-country maps |
| `__main__.py` | CLI: `python -m pingability` |
| `atlas/` | RIPE Atlas validation of the proxy: `python -m pingability.atlas` |
| `worker/` | The published summary page (Cloudflare Worker); `worker/README.md` explains how its numbers are produced |
| `docs/` | Design docs for both parts |

Outputs go to `output/pingability/` and `output/atlas/` (both git-ignored).

## Running the pingability table

```bash
conda activate scamper-analysis
PYTHONPATH=. python -m pingability --dry-run    # byte estimate only, spends nothing
PYTHONPATH=. python -m pingability              # tables + maps, from cache if present
PYTHONPATH=. python -m pingability --refresh    # re-query BigQuery
```

Billed to `mlab-collaboration`. The query is a deliberate full scan (there is
no partition filter, for the reason in `query.py`), kept cheap by touching only
narrow columns. Run `--dry-run` first. The IP-month result is cached at
`output/cache/pingability_ip_month.parquet`.

## Validating against RIPE Atlas

```bash
PYTHONPATH=. python -m pingability.atlas plan --countries KE MD   # costs nothing
PYTHONPATH=. python -m pingability.atlas submit --yes             # SPENDS CREDITS
PYTHONPATH=. python -m pingability.atlas collect
PYTHONPATH=. python -m pingability.atlas compare
```

- **`plan` is the default and never spends.** `submit` needs `--yes` and checks
  a credit guard built from the balance fetched at submit time. It refuses above
  50% of the balance unless `--max-fraction` says otherwise.
- `RIPE_ATLAS_KEY` comes from the environment or `.env`. Without a key,
  submission is skipped and everything else still runs.
- Stage 2 (`stage2-plan`, `stage2-submit`) re-measures stage-1 disagreements with
  traceroute and repeated ping. `atlas/run_full.sh` runs the full three-instrument
  campaign.
- Only 9 countries have enough Atlas probes to sample: ZA, KZ, AL, MD, KE, BA,
  LK, UZ, MN. Rwanda has none and Malawi has one, so their published numbers
  cannot be checked this way.

Two design rules matter for anyone changing the sampling. Both are explained in
`docs/atlas-validation-design.md`:

- **Targets come from the newest month.** Client IPs churn heavily month to
  month, so an older month's list measures whoever holds the address now.
- **The far probe is drawn from the M-Lab server's country**, not the target's.
  Drawing both from the target's country makes the vantage-point effect zero by
  construction.

## The published page

`worker/` holds the public summary page (country-level aggregates only, no
per-IP rows). Its table is pasted by hand from
`output/pingability/pingability_summary_<YYYYMM>.csv`; see `worker/README.md`
to deploy.

## Tests

```bash
python -m pytest tests/test_pingability.py tests/test_atlas_validation.py
```
