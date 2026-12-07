# Anomalous measurements: circuitous-path flags

Some traceroutes take a far longer geographic route than their peers to the
same M-Lab server, for example a school in Albania reaching Podgorica by way of
Germany and Sweden. This part of the repo explains how those measurements are
identified, and lets anyone reproduce the list.

The flags are **advisory**. Nothing is removed from any analysis; the output is
a list of measurement IDs with diagnostics, which GIGA may choose to exclude
from its own statistics.

## Where each piece lives

| Path | What it is |
|---|---|
| [`methodology.md`](methodology.md) | The rule, its parameters and why they were chosen. Start here. |
| `giga_traceroute/analysis/advisory_flags.py` | The detector itself. It stays inside the pipeline because it runs on every country, every month. |
| `output/results/<country>/<cc>_advisory_flags.csv` | The published flag list per country, all months. |


## How it runs

The detector is a normal pipeline module, so every pipeline run, including the
automated monthly refresh, rewrites the flag lists:

```bash
python -m giga_traceroute case_studies/albania/config.yaml --only advisory_flags
```

Each row of the CSV is one flagged measurement: its `measurement_id` (the NDT
test UUID), the detour ratio and extra distance, the countries and ASes on the
path, and a plain-language `flag_reason`. The viewer offers each month's list
as a download beside the data (see `webapp/README.md` for the publication
gate).

## The notebook


## Tests

```bash
python -m pytest tests/test_advisory_flags.py
```
