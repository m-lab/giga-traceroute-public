# Setting up the GIGA monthly-refresh service account

For whoever holds GCP IAM rights in the host project. Everything here is one
sitting; the last section says what to send back.

## Why

The GIGA country-study corpus (https://giga-traceroutes.measurementlab.net) is
regenerated monthly by `.github/workflows/monthly-refresh.yml`. The workflow is
written and tested but has never completed a run: it authenticates to GCP with
Workload Identity Federation and no service account exists, so the schedule
fires on the 4th of each month and every job fails at the auth step. Each
refresh is currently done by hand.

**No keys are created anywhere.** WIF exchanges GitHub's short-lived OIDC token
for GCP credentials, so there is nothing to store, rotate, or leak.

## Fill these in first

| Placeholder | Meaning |
|---|---|
| `PROJECT` | project id that will own the service account and WIF pool |
| `PROJECT_NUMBER` | that project's number (`gcloud projects describe PROJECT --format='value(projectNumber)'`) |

The repo is `m-lab/GIGA-traceroute`, numeric id **`1219077037`**. Trust is
keyed on that id, never the name: the id survives a rename, while a name can be
re-registered by someone else after one. The bucket `gs://mlab-giga-traceroutes`
already exists.

**What is deployed (2026-10-01).** Project `mlab-collaboration` (number
`1031725934094`), pool `github`, provider `github`, service account
`giga-traceroute-refresh@mlab-collaboration.iam.gserviceaccount.com`. The
provider maps `attribute.repository_id` and accepts only
`assertion.repository_id == '1219077037'`. The live names differ from the
placeholders below (`github-actions`, `giga-refresh`); substitute them when
changing the live setup.

## 1. Service account and APIs

    gcloud iam service-accounts create giga-refresh \
      --display-name="GIGA monthly corpus refresh" --project=PROJECT

    gcloud services enable iamcredentials.googleapis.com sts.googleapis.com \
      --project=PROJECT

## 2. Workload Identity pool and provider

    gcloud iam workload-identity-pools create github-actions \
      --location=global --project=PROJECT

    gcloud iam workload-identity-pools providers create-oidc github \
      --location=global --workload-identity-pool=github-actions --project=PROJECT \
      --issuer-uri=https://token.actions.githubusercontent.com \
      --attribute-mapping=google.subject=assertion.sub,attribute.repository=assertion.repository,attribute.repository_id=assertion.repository_id \
      --attribute-condition='assertion.repository_id=="1219077037"'

**The `--attribute-condition` is load-bearing.** Without it the provider trusts
any GitHub Actions token from any repository on GitHub, and any of them could
impersonate this service account. Do not omit it.

## 3. Let that repository — and only that repository — impersonate the account

    gcloud iam service-accounts add-iam-policy-binding \
      giga-refresh@PROJECT.iam.gserviceaccount.com \
      --project=PROJECT \
      --role=roles/iam.workloadIdentityUser \
      --member="principalSet://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/github-actions/attribute.repository_id/1219077037"

## 4. What the service account needs

Storage — the bucket serves the site's plots and parquets, and holds the
pipeline's parquet cache under `cache/`:

    gsutil iam ch \
      serviceAccount:giga-refresh@PROJECT.iam.gserviceaccount.com:roles/storage.objectAdmin \
      gs://mlab-giga-traceroutes

BigQuery — **read-only, and dataset-scoped**. The pipeline bills its queries to
`mlab-collaboration` and reads two tables there,
`hermes_union.giga_meter_measurements` and `hermes_union.giga_school_ips`:

    gcloud projects add-iam-policy-binding mlab-collaboration \
      --member=serviceAccount:giga-refresh@PROJECT.iam.gserviceaccount.com \
      --role=roles/bigquery.jobUser

    gcloud projects add-iam-policy-binding mlab-collaboration \
      --member=serviceAccount:giga-refresh@PROJECT.iam.gserviceaccount.com \
      --role=roles/bigquery.readSessionUser

    bq add-iam-policy-binding \
      --member=serviceAccount:giga-refresh@PROJECT.iam.gserviceaccount.com \
      --role=roles/bigquery.dataViewer \
      mlab-collaboration:hermes_union

`readSessionUser` is easy to skip and expensive to miss: it grants
`bigquery.readsessions.create`, which the Arrow download path in
`to_dataframe()` needs. Without it that path returns 403 and falls back to REST,
turning a seconds-long fetch into hours.

**Cost:** about **44 GiB/month, ~$0.27** at on-demand list — 28 countries, one
month partition each, measured by dry run rather than estimated. The 15 TiB/day
per-user cap applies per identity, so the service account has its own budget and
does not compete with anyone's interactive queries.

## 5. Two grants for the human maintainer

So bucket configuration and auth debugging do not need a round-trip each time:

    # manage CORS, cache headers and lifecycle on the bucket
    gsutil iam ch user:loqman@measurementlab.net:roles/storage.admin \
      gs://mlab-giga-traceroutes

    # read the WIF pool, so a failed auth can be diagnosed from the Actions log
    gcloud projects add-iam-policy-binding PROJECT \
      --member=user:loqman@measurementlab.net --role=roles/viewer

## 6. Send back

Three values, which become GitHub Actions repository variables:

| Variable | Value |
|---|---|
| `GCP_PROJECT` | `PROJECT` |
| `GCP_SERVICE_ACCOUNT` | `giga-refresh@PROJECT.iam.gserviceaccount.com` |
| `GCP_WIF_PROVIDER` | `projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/github-actions/providers/github` |

The other two are already known: `GIGA_PLOT_BUCKET` and `GIGA_ARCHIVE_BUCKET`
are both `mlab-giga-traceroutes`.

## 7. Verifying it works

Trigger `monthly-refresh` by `workflow_dispatch` with an explicit `year`/`month`
for a month **already** in the corpus, and confirm a green `finalize`. Re-running
a month is safe: `load_period_data` reads the cached parquet when present, so
only genuinely missing periods hit BigQuery, and the plot upload is add-only.

If auth fails, the Actions log shows a generic failure. The usual causes are a
typo in `--attribute-condition`, a `principalSet` whose `PROJECT_NUMBER` does not
match the pool's project, or the `iamcredentials`/`sts` APIs not being enabled.
