# Adding a New Country Case Study

This guide walks through setting up a GIGA traceroute analysis for a new country.

## Prerequisites

- The package installed: `pip install -e .` from the repo root
- **Either** BigQuery access (`gcloud auth application-default login` for the
  `mlab-collaboration` project) so the pipeline can fetch the data itself,
  **or** pre-fetched HERMES parquet file(s) placed in `output/cache/`
- School IPs — either a CSV (one column: `ip_address`) or a BigQuery
  `iso3_code` (see step 3)

## Steps

### 1. Create the case study directory

```bash
cp -r case_studies/_template case_studies/kenya
```

### 2. Point it at the school IPs

Set the country's ISO3 code on the school IP list:

```yaml
school_ip_lists:
  - label: "all"
    source: "bigquery"
    iso3_code: "KEN"
```

The pipeline reads `hermes_union.giga_school_ips` and filters each data period
with the IPs listed in any month up to and including the period's own. Check
that the table has rows for the country and the months you want; if a month is
missing, fill it with `scripts/fill_giga_school_ips.py` (otherwise the period
uses only earlier lists and the report says so). A fixed CSV (`csv: school_ips/all.csv`, one
`ip_address` column) still works for a country the table does not cover, but it
applies the same list to every month.

### 3. Edit the config

Open `case_studies/kenya/config.yaml` and fill in:

- **`country_code`**: ISO 2-letter code (e.g. `"KE"`)
- **`country_name`**: Human-readable name (e.g. `"Kenya"`)
- **`data_periods`**: One entry per period. Give it a `parquet` path plus a
  `source` (`giga_meter` / `hermes_broad`) and `date_start`/`date_end` so the
  pipeline can fetch it from BigQuery if the parquet isn't already in `output/cache/`.
- **`servers`**: Classify which M-Lab `dst_site` values are local vs international

To find server names in your data:

```python
import pandas as pd
df = pd.read_parquet("output/cache/giga_KE.parquet")
print(df["dst_site"].value_counts())
```

### 4. Provide the data

You usually don't need to do anything here: if the period's parquet is absent
and the config gives it a `source` + `date_start`/`date_end`, the pipeline
fetches it from BigQuery on the first run and caches it to `output/cache/` (requires
`gcloud` ADC for `mlab-collaboration`).

If you already have a HERMES-enriched parquet, just place it at the configured
path (e.g. `output/cache/giga_KE_may2026.parquet`) and it will be used as-is. You can
also fetch manually:

```python
from giga_traceroute.core import fetch_or_load
df = fetch_or_load("KE")
```

### 5. Run the analysis

```bash
python -m giga_traceroute case_studies/kenya/config.yaml
```

This will:
- Load each data period
- Filter to school IPs
- Run all analysis modules (IXP crossing, transit countries, path length vs loss, transit concentration)
- Write interactive plots to `output/plots/`
- Print results to stdout

### 6. Run a single analysis (optional)

```bash
python -m giga_traceroute case_studies/kenya/config.yaml --only ixp_crossing
```

### 7. Use from Python (optional)

```python
from giga_traceroute import CaseStudyConfig, run_analysis

cfg = CaseStudyConfig.from_yaml("case_studies/kenya/config.yaml")
results = run_analysis(cfg)
```

Or run individual analyses:

```python
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.core import filter_school_measurements
from giga_traceroute.analysis import ixp_crossing

cfg = CaseStudyConfig.from_yaml("case_studies/kenya/config.yaml")
period = cfg.data_periods[0]
df = cfg.load_period_data(period)
school_ips = cfg.load_school_ips_for_period(period)
schools = filter_school_measurements(df, school_ips)

results = ixp_crossing.run(cfg, schools, period.label)
```

## Config reference

See `case_studies/_template/config.yaml` for a fully commented example of all available options.

## Pre-flag periods

If the giga-meter client flag wasn't set for some period, analyze it from the
broad HERMES table instead; the school-IP filter selects the schools. Every
M-Lab test is a candidate here, so an old school IP since reassigned counts too:

```yaml
school_ip_lists:
  - label: "all"
    source: "bigquery"
    iso3_code: "KEN"

data_periods:
  - label: "October 2025"
    parquet: "output/cache/hermes_broad_KE_2025-10-01_to_2025-10-31.parquet"
    school_ips: "all"
    source: "hermes_broad"
    date_start: "2025-10-01"
    date_end: "2025-10-31"
```
