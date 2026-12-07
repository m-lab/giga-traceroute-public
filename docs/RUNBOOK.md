# Monthly refresh — runbook

The corpus refresh runs itself. This is what to do when it does not.

## What runs, and when

`.github/workflows/monthly-refresh.yml`, 06:00 UTC on the 4th of each month, plus
`workflow_dispatch` for manual and backfill runs.

    prepare  ->  country (one job per case study, fail-fast: false)  ->  finalize
                                                                          |
                                                          notify (only on failure)

`prepare` adds the new period to all case-study configs, pushes
`sandbox-refresh-<YYYYMM>`, computes the snapshot id, and emits the matrix.
Each `country` job restores that country's parquets from the archive, runs the
pipeline, pushes new parquets back, uploads plots to the snapshot prefix, and
emits a manifest fragment. `finalize` merges the fragments, pins the snapshot,
runs both gates, commits, and opens the PR.

**Uzbekistan is not in the matrix.** Its config sets `refresh: manual` because
one UZ month exceeds the runner's memory. `finalize` carries its last published
plots and manifest entry into the new snapshot, so it never drops off the site;
adding the new month to UZ is a manual step, documented in
`case_studies/uzbekistan/README.md`.

### Daily: school IPs

`.github/workflows/daily-school-ips.yml`, 12:00 UTC every day, plus
`workflow_dispatch` (input `days`). It runs
`scripts/fill_giga_school_ips.py --append --write`: the last three days of Giga
Meter tests from GIGA's API, every country including Uzbekistan, and inserts
any (IP, country, month) not yet in `hermes_union.giga_school_ips`. It never
deletes, so reruns and overlapping windows are harmless. About 12 minutes.

**Why it is daily.** The HERMES nightly (15:00 UTC, the previous two days)
admits a test to `giga_meter_measurements` if its client says `giga-meter` OR
its IP is on that month's list, checked when the date is processed. The flag
misses 79% of Uzbekistan's Giga Meter tests and 14-37% in Namibia, Kenya, South
Africa, Honduras, Belize and Trinidad (measured 2026-10-20). Before this job the
list was filled after each month ended, so July-September 2026 kept flagged
tests only -- UZ September: 46k rows against ~222k tests GIGA recorded.

**If it fails** an issue titled *Daily school-IP append failed* opens. Fix the
cause, then dispatch it with `days` covering the gap. Dates the nightly
processed in between still lack those tests; only a HERMES step-04 rerun for
those dates recovers them.

**A country the key is not authorized for is skipped, not fatal.** GIGA lists
new countries before our key is granted them, and answers HTTP 400 `not
authorized to access` (Djibouti, 2026-12-01). The run logs `!! <ISO3>: skipped`
and carries on; ask GIGA to add the country to the key. It fails (exit 4) only
when every country is refused, which means the key itself is wrong.

**One-time setup.** The service account reads `hermes_union` but cannot write
it. The dataset owner grants write on this one table only:

    gcloud auth login ls3748@columbia.edu
    bq add-iam-policy-binding \
      --member=serviceAccount:giga-traceroute-refresh@mlab-collaboration.iam.gserviceaccount.com \
      --role=roles/bigquery.dataEditor \
      'mlab-collaboration:hermes_union.giga_school_ips'

The `GIGA_METER_API_KEY` secret must be a GIGA_APPS-tier key (it has to return
`ip_address`); with a PUBLIC key the job exits 3 rather than write nothing.

## Publishing

Review the sandbox preview linked from the PR, merge to publish to `/staging/`,
then tag `v*` to publish to production. That promotion path is the pre-existing
`pages.yml` workflow and is unchanged.

## Required configuration

Repository variables (Settings → Secrets and variables → Actions → Variables):

| Variable | What it is |
|---|---|
| `GCP_PROJECT` | Project the service account belongs to |
| `GCP_WIF_PROVIDER` | Full Workload Identity provider resource name |
| `GCP_SERVICE_ACCOUNT` | Service-account email |
| `GIGA_ARCHIVE_BUCKET` | Parquet archive bucket — the **same** bucket as below, `cache/` prefix |
| `GIGA_PLOT_BUCKET` | Public plot bucket (`mlab-giga-traceroutes`) |

There are no secrets — Workload Identity Federation means no stored key.

## Arming the automation — what is still missing

As of 2026-09-04 the workflow has **never completed a run**. The schedule fires
and fails: on 2026-09-04 06:07 UTC all 28 `country` jobs and `finalize` died at
`google-github-actions/auth@v2` because the five repository variables are unset
(`gh api repos/<repo>/actions/variables` returns `total_count: 0`). That is the
documented fail-closed behaviour, not a regression — but it now recurs every
month on the 4th until the steps below are done.

### 1. GCP identity (needs IAM rights in the host project)

**Hand `docs/gcp-service-account-setup.md` to whoever holds GCP IAM rights** —
it is the copy-pasteable version of steps 1 and 2, and ends with the three
values to send back for the repository variables.

In short: a `giga-refresh` service account, a Workload Identity pool and OIDC
provider whose `--attribute-condition` pins the repo's numeric id,
`assertion.repository_id == "1219077037"`, and a
`roles/iam.workloadIdentityUser` binding from that id's `principalSet` to the
account. Keying on the id, not the name, is why renaming the repo from
`2026-04-giga-traceroute` to `GIGA-traceroute` (2026-10-01) needed no further
GCP change. No keys are created; WIF exchanges GitHub's OIDC token directly.

Decided 2026-09-04: a **service account**, not direct WIF resource access and
not a human account. A human account cannot be used — Google user credentials
need interactive OAuth, and the reauth policy on these accounts forced
interactive re-login four times in a single working session; unattended at
06:00 UTC it would simply fail. Direct WIF (granting roles to the repo
principal, no service account) is a legitimate fallback if creating an account
is refused, but a named `giga-refresh@…` gives readable audit logs and its own
BigQuery quota.

### 2. Permissions the service account needs

| Target | Role | Note |
|---|---|---|
| `mlab-collaboration` | `roles/bigquery.jobUser` + read on `hermes_union` | The pipeline bills `project_id="mlab-collaboration"` (`core.fetch_or_load`). **Only an M-Lab admin can grant this.** The 15 TiB/user/day cap is per identity, so the SA gets its own budget rather than competing with a human's. |
| `hermes_union.giga_school_ips` (table only) | `roles/bigquery.dataEditor` | the daily school-IP append writes it; see *Daily: school IPs* |
| `mlab-giga-traceroutes` | `roles/storage.objectAdmin` | serves the site **and** holds the `cache/` archive prefix — one bucket, see step 3 |

### 3. The archive — done, and it is the same bucket

**Settled 2026-09-04: there is one bucket, not two.** `GIGA_ARCHIVE_BUCKET` and
`GIGA_PLOT_BUCKET` are both `mlab-giga-traceroutes`; the archive lives under its
`cache/<cc>/<filename>` prefix (`giga_traceroute/archive.py`). `deploy_static.sh`
already excludes `^(plot|cache)/.*` from its pruning rsync, so this is the layout
the tooling was written for.

The archive is **public**, because the bucket is. That is coherent rather than an
oversight: the identical parquets are already published for download at the
`parquet/` prefix and have been since 2026-08-26, so a private archive would have
been protecting data anyone could already fetch. Confirmed by measurement — a
published `giga_MN_august2026.parquet` carries a `client_ip` column with 3,677
unique school IPs plus city and ISP, and an anonymous range request returns 206.
To withdraw it, set `INCLUDE_DOWNLOADS: ''` in `pages.yml` **and** move this
prefix; do not rely on bucket permissions that do not exist.

Seeded 2026-09-04 by server-side copy from the bucket's own `parquet/` prefix
(no upload): 198 objects, 28 countries, every one md5-matching its published
twin at the name `archive.pull_cache` expects. To re-seed or add a country from
a machine holding the local cache:

    python -m scripts.archive_country push --cc <CC> \
      --config case_studies/<country>/config.yaml --bucket mlab-giga-traceroutes

### 4. Set the five repository variables (needs repo admin)

`GCP_PROJECT`, `GCP_WIF_PROVIDER`, `GCP_SERVICE_ACCOUNT`, `GIGA_ARCHIVE_BUCKET`,
`GIGA_PLOT_BUCKET`. Settings -> Secrets and variables -> Actions -> Variables.
`Burdantes` has `push` but `admin: false` on this repo, so this is an ask.

### 5. Add the GIGA Meter API key secret

Three defects that would have shipped a degraded corpus were fixed on
2026-09-04 (see the workflow's own comments):

- `notify` now passes `-R "$GITHUB_REPOSITORY"` to its `gh issue` calls. It has
  no `actions/checkout`, so without that flag every call died with
  `failed to run git: fatal: not a git repository` — which is exactly what
  happened on the 2026-09-04 run: the refresh failed, `notify` failed with it,
  no issue was opened, and only the last committer was emailed.
- The `country` job now sets `GIGA_EXCLUDE_SCHOOLS: '0'`. Unset means
  *excluded* in `report.py`, so the committed reports would have omitted the
  school and Wi-Fi sections while `pages.yml` published them.
- `prepare` now snapshots the GIGA Meter registry once and hands it to the
  matrix as an artifact; the `country` job restores it and runs with
  `GIGA_REGISTRY_OFFLINE: '1'`.

**One thing remains, and it is a repo secret, not a variable:**
`GIGA_METER_API_KEY` (Settings -> Secrets and variables -> Actions -> Secrets).
Until it exists the snapshot step is a no-op, the artifact is empty, and
`school_study` and `wifi_performance` skip for all 28 countries. Nothing fails —
the degradation is deliberate and silent, so the absence of the key will not
announce itself. Check a refresh's reports for the school sections if unsure.

### 6. Dry-run before trusting the schedule

`workflow_dispatch` with an explicit `year`/`month` for a month **already** in
the corpus, and confirm a green `finalize`. Re-running a month is safe:
`load_period_data` reads the cached parquet when present, so only genuinely
missing periods hit BigQuery, and the plot upload is add-only.

Then let the schedule take over.

## When it fails

A failure opens (or comments on) an issue titled **Monthly refresh failed**.

| Symptom | Cause | Action |
|---|---|---|
| Auth step fails on every job | WIF variables unset or the provider is wrong | Check the five repository variables |
| One country red, 27 green | That country's data or config | Open its job log; re-run just that job |
| `coverage_gate` fails | A country produced no plots for the new period | Its `country` job failed, or the month genuinely has no data for it |
| — | `coverage_gate` implements only the presence checks of spec §6 Gate 2 (missing country / missing period / empty period). The month-over-month >50% drop warning in the spec is deliberately not implemented yet. | — |
| `verify_manifest` fails with missing objects | Plot upload partially failed | Re-run the failed `country` jobs, then re-run `finalize` |
| `add_period` finds no `--after` block | Previous month's label absent from configs | A month was skipped; run `workflow_dispatch` for the missing month first |
| BigQuery quota errors | 15 TiB/user/day cap on `mlab-collaboration` | Wait for the 07:00 UTC roll, then re-run |

## Re-running safely

Re-running a country is safe: `load_period_data` reads the cached parquet when it
exists, so only genuinely missing periods hit BigQuery. Plot upload is an
add-only `rsync` into an immutable snapshot prefix.

Never prune the plot bucket during a run — prefixes are shared across
environments, and `scripts/deploy_static.sh` documents why pruning is opt-in.

## Doing it by hand

The manual path still works and is the fallback if Actions is down:

    conda activate scamper-analysis
    python scripts/add_period.py --after "<prev>" --label "<new>" --start ... --end ... --slug ...
    make corpus
    scripts/deploy_static.sh gs://giga_traceroutes
