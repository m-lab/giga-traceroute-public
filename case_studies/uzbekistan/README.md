# Uzbekistan (UZ) — handled separately from the rest of the corpus

**Short version:** UZ is fetched and regenerated *on its own*, after every other
country, purely because it is huge — far more GIGA measurements are run there than
anywhere else. This is real volume, not a data problem. Everything you need is
already wired into `config.yaml`; just run the pipeline for UZ normally.

## Why UZ is separate

UZ simply has far more measurements than any other GIGA country — many more tests
are run there — so it dominates the `giga_meter_measurements` table (figures as of
2026-07):

| | rows | share of whole table |
|---|---|---|
| **UZ** | **31.6 M** | **77.5 %** |
| Sri Lanka (next largest) | 1.6 M | 3.9 % |
| Mongolia | 1.1 M | 2.6 % |
| *every other GIGA country combined* | ~7 M | ~17 % |

This is a **scale** consideration, not a data-quality one — the numbers are
trusted. The only consequence is operational:

**It breaks a naive whole-corpus fetch.** A single all-country monthly query that
loads the result into one in-memory DataFrame is fine for the other 27 countries
(~1 M rows/month between them) but chokes on UZ's volume. When the corpus was
fetched in one pass, UZ made an all-country month take *hours* and never complete;
excluding UZ brought the same fetch down to ~2 minutes. So UZ is pulled by itself,
with a streaming + per-school-sampling path (below) sized to its volume.

## Monthly refresh: UZ is done by hand

`config.yaml` sets `refresh: manual`, so the automated monthly refresh
(`.github/workflows/monthly-refresh.yml`) gives UZ **no matrix job**. Reason:
one sampled UZ month peaks at 7–11 GB, above the private CI runner's 7.8 GB RAM
+ 3 GB swap, and every automated run through 2026-09-30 lost UZ to "The runner
has received a shutdown signal". The other 27 countries are unaffected.

What the automation still does for UZ:

- `prepare` adds the new period to UZ's config like every other country.
- `finalize` **carries UZ forward**: it reuses UZ's entry from the committed
  `output/plots/manifest.json` and copies `gs://mlab-giga-traceroutes/plot/uz/`
  into the new snapshot (`scripts/carry_forward_manual.py`). The coverage gate
  requires UZ to be present with plot files, but not to have the new month.

So after a refresh the site shows UZ as of its last manual update. To add the
new month, on the refresh branch (`sandbox-refresh-<YYYYMM>`, which already has
the new period in `config.yaml`):

```bash
conda activate scamper-analysis
GIGA_EXCLUDE_SCHOOLS=0 python -m giga_traceroute case_studies/uzbekistan/config.yaml

B=mlab-giga-traceroutes
# 1. The location finalize carries forward from, so later refreshes keep it.
gsutil -m rsync -r output/plots/uz gs://$B/plot/uz
# 2. This refresh's snapshot, so its preview shows the new month now.
gsutil -m rsync -r output/plots/uz gs://$B/$(cat output/plots/snapshot.txt)/plot/uz
# 3. Archive the new month's parquet.
python -m scripts.archive_country push --cc uz \
    --config case_studies/uzbekistan/config.yaml --bucket $B
# 4. Replace UZ's manifest entry and commit it with the report.
python scripts/build_plots_manifest.py --only-cc uz
python - <<'PY'
import json
m = json.load(open("output/plots/manifest.json"))
m["uz"] = json.load(open("output/plots/manifest-uz.json"))["uz"]
json.dump(dict(sorted(m.items())), open("output/plots/manifest.json", "w"),
          separators=(",", ":"))
PY
git add output/plots/manifest.json output/results/uzbekistan case_studies/uzbekistan/config.yaml
git commit -m "chore(corpus): Uzbekistan <Month YYYY> (manual)"
```

Skipping this is safe: UZ stays at its previous month, it does not disappear.
Removing `refresh: manual` puts UZ back in the matrix, which is only worth
doing once a single UZ month fits in the runner's memory.

## How to (re)generate UZ

It is already configured — run the normal pipeline:

```bash
conda activate scamper-analysis
python -m giga_traceroute case_studies/uzbekistan/config.yaml
```

Cost: ~39 GiB scanned ≈ **$0.24**, billed to `mlab-collaboration` (three
partition-pruned monthly queries). Dry-run first if you want to confirm.

**What makes it safe** is a single knob in `config.yaml` — every UZ period sets:

```yaml
    max_measurements: 500000
```

That flag routes the period through the oversized-month path in
`CaseStudyConfig.load_period_data`:

- `core.fetch_giga_meter_to_parquet` streams the query to a parquet file in
  **Arrow batches via the BigQuery Storage API** (`bqstorage`), so peak memory is
  one batch, not the whole 3.9 M-row month — no OOM.
- `CaseStudyConfig._load_sampled` then reads back only rows from the period's
  school IPs and, if those exceed `max_measurements`, an even per-IP sample of
  them. The report flags every capped month with how many school measurements
  were left out.

  **Changed 2026-10-02.** Before, the sample was drawn over *all* client IPs and
  the school filter applied afterwards, so the cap was shared with rows the
  analysis then discarded. The UZ reports published before that date were built
  that way; the next regeneration analyses more school measurements per month
  for the same cap, so their counts will rise.

The full raw month stays cached at `output/cache/giga_UZ_<month>.parquet`
(git-ignored) so you can re-sample without re-querying.

## If you add a new UZ period

Copy an existing period block and **keep `max_measurements`** on it. A UZ period
without that flag falls back to the in-memory fetch path and will load the entire
month at once — the exact failure this setup exists to avoid.

See also: the shared-memory note `giga_meter_fetch_perf` (bqstorage is the fast
path on this table; exclude UZ from whole-corpus fetches).
