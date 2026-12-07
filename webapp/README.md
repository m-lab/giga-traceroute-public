# Country Study Viewer

Local Flask viewer for GIGA traceroute studies.

## Run

    conda activate scamper-analysis
    pip install -e ".[webapp]"
    python -m flask --app webapp.app run --debug

Open http://127.0.0.1:5000 and pick a country. The month slider swaps the
per-period plots; "Show plots" lazily loads each interactive Plotly file.

Each period's download bar offers two files: the raw parquet behind the report,
and the measurement UUIDs `advisory_flags` flagged as circuitous for that month
(sliced out of `output/results/<slug>/<cc>_advisory_flags.csv`, served by
`/download/advisory/<cc>/<period>.csv`). The UUID list is advisory — those
measurements are still in the parquet and in every statistic on the page. See
[`anomalies/methodology.md`](../anomalies/methodology.md).

The security tab is shown locally. It is **excluded from the published site**
(see below) — it is too sensitive to expose.

## Publish as a static site (no server)

The viewer only browses precomputed files, so it freezes to static HTML/JSON
and is served straight from a GCS bucket at
`https://storage.googleapis.com/<bucket>/`.

    python scripts/freeze_site.py dist /<bucket>   # freeze with the bucket as base
    scripts/deploy_static.sh gs://<bucket>         # sync pages + plots, print publish cmds

`freeze_site.py` writes one file per route — `index.html`,
`country/<cc>.html` (flat), `api/country/<cc>/<period>.json` — plus the static
assets. It does **not** copy the plots (`output/plots`, ~1.4 GB) or the raw
parquets; the plots map 1:1 to `<base>/plot/...` and are synced by
`deploy_static.sh`. So `dist/` stays a few MB.

The `<base>` (the bucket name, e.g. `/giga_traceroutes`) is prefixed onto every
generated URL, because on GCS the bucket name is a sub-path — without it the
CSS/JS/plots wouldn't resolve and the page would render unstyled. Pages are
**flat `.html`** files because GCS's object endpoint has no sub-directory index.

Public export excludes two things by default (env vars, also honored live):

- `GIGA_EXCLUDE_SECURITY=1` — drop the security reports (tab + JSON), too
  sensitive to expose.
- `GIGA_EXCLUDE_DOWNLOADS=1` — drop the "download raw data" links; the raw
  parquets hold client-level data and are kept private (never uploaded public).

The flagged-UUID lists ride that same gate, since a measurement UUID resolves
to an M-Lab row and the list therefore says which tests are school tests. To
publish them without the parquets:

- `GIGA_PUBLISH_ADVISORY=1` (or `freeze(..., publish_advisory=True)`) — write
  `dist/download/advisory/<cc>/<period>.csv` and show the button. Adds ~23 MB
  to the export at the current corpus size, so it is off by default.

`deploy_static.sh` uploads pages + plots but does **not** make the bucket
public — it prints the exact `gsutil iam` commands so publishing is a
deliberate step, and the reverse commands to take it private again.

### Split deploy: pages on GitHub Pages, plots on a bucket

A raw `storage.googleapis.com/<bucket>/` root returns bucket-listing XML (its
`index.html` behavior needs a custom domain or load balancer), so the pages are
better hosted on GitHub Pages while the 1.4 GB of plots stay on the bucket. Set
`GIGA_PLOT_BASE` to the bucket so plot iframes load from there:

    # pages base = the GitHub Pages sub-path; plots base = the public bucket
    python -c "from pathlib import Path; from scripts.freeze_site import freeze; \
      freeze(Path('.'), Path('dist'), base='/giga-traceroutes', \
             plot_base='https://storage.googleapis.com/giga_traceroutes')"
    # copy dist/ into <user>.github.io/giga-traceroutes/ and push;
    # upload only plots to the bucket:  gsutil -m rsync -r output/plots gs://<bucket>/plot

The current site is published this way: pages at
`https://burdantes.github.io/giga-traceroutes/`, plots at
`gs://giga_traceroutes/plot` (public; parquets removed).

### Run it as a container (Cloud Run)

For a real URL under one origin (e.g. `giga-traceroutes.measurementlab.net`),
run the Flask viewer as a container. It serves the pages/API at the domain root
and loads plots from the bucket (`GIGA_PLOT_BASE`), so the image is a few MB, not
1.4 GB. Security reports, raw parquets and school-IP lists are excluded from the
image (see `.dockerignore`).

    python scripts/build_plots_manifest.py     # list plots (they aren't in the image)
    docker build -t giga-viewer .
    docker run -p 8080:8080 giga-viewer        # -> http://localhost:8080

Deploy to Cloud Run (scales to zero; pick the project/region):

    gcloud run deploy giga-traceroutes \
      --source . --region us-central1 --allow-unauthenticated \
      --memory 512Mi --min-instances 0 \
      --set-env-vars GIGA_PLOT_BASE=https://storage.googleapis.com/giga_traceroutes,GIGA_EXCLUDE_SECURITY=1,GIGA_EXCLUDE_DOWNLOADS=1

Then map the domain (needs the domain owner / DNS):

    gcloud run domain-mappings create --service giga-traceroutes \
      --domain giga-traceroutes.measurementlab.net --region us-central1

Notes: drop `--allow-unauthenticated` (and add IAM/IAP) for a private site; the
plot bucket must stay readable by viewers (front it with Cloud CDN for speed);
re-run the pipeline → rebuild the image (reports + manifest are baked in) and
`gsutil rsync` new plots to the bucket.
