#!/usr/bin/env bash
#
# Deploy the frozen viewer to a Google Cloud Storage bucket served as a website
# at  https://storage.googleapis.com/<bucket>/
#
#   python scripts/freeze_site.py dist /<bucket>     # freeze with the bucket as base
#   scripts/deploy_static.sh gs://<bucket>           # sync pages + plots
#
# Layout on the bucket (matches the base-prefixed URLs the pages reference):
#   /                 <- dist/          (index, flat country/*.html, api json, static)
#   /plot/<cc>/...    <- output/plots/  (~1.4 GB, self-contained plot html)
#
# The raw parquets (output/cache) are NOT uploaded — they hold client-level data
# and are kept private. This does NOT make the bucket public; it prints the
# commands to do that deliberately.
#
# Requires gsutil (gcloud) authenticated with write access to the bucket.
set -euo pipefail

BUCKET="${1:?usage: deploy_static.sh gs://your-bucket}"
here="$(cd "$(dirname "$0")/.." && pwd)"
cd "$here"

[[ -d dist ]] || { echo "dist/ not found — run scripts/freeze_site.py first" >&2; exit 1; }

echo ">> pages -> $BUCKET  (leaving plot/ intact, never touching cache/)"
# -d prunes stale pages (e.g. removed countries); never the big plot tree or any
# private cache/ objects. -j gzips text assets on the fly (Content-Encoding:
# gzip) so the browser gets them compressed — GCS does not gzip by itself.
gsutil -m rsync -r -d -j js,css,html,json,svg,xml,txt -x '^(plot|cache)/.*' dist "$BUCKET"

echo ">> plots -> $BUCKET/plot"
plots="$(cd output/plots && pwd -P)"   # resolve the symlink so gsutil traverses it
# The /plot tree is ONE bucket shared by every environment (prod, staging, and
# every sandbox) — there is no per-env plot prefix, so pruning here deletes
# objects for ALL envs at once. That is only safe during a coordinated corpus
# cutover, once every live env's committed manifest references the new files; a
# sandbox still serving the old paths would 404. So -d is opt-in, never default:
#   PRUNE_PLOTS=1 scripts/deploy_static.sh gs://bucket   # deliberate cutover
# Without it we add-only, which is safe but leaves superseded files behind.
prune=""; [[ -n "${PRUNE_PLOTS:-}" ]] && { prune="-d"; echo "   (PRUNE_PLOTS set: pruning stale objects across ALL envs)"; }
# -j gzips the plot JSON (and pyvis HTML) so the ~KB figures transfer smaller.
gsutil -m rsync -r $prune -j json,html "$plots" "$BUCKET/plot"

echo ">> no-cache on pages/api/assets (so a redeploy shows immediately; plots stay cacheable)"
# Without this, GCS caches public objects for ~1h and a redeploy serves stale
# pages. Plots are immutable per snapshot, so they keep the default long cache.
gsutil -m setmeta -h "Cache-Control:no-cache, max-age=0" \
  "$BUCKET/index.html" "$BUCKET/country/**" "$BUCKET/api/**" "$BUCKET/static/**"

echo ">> website config (serve index.html at the bucket root)"
gsutil web set -m index.html -e index.html "$BUCKET"

cat <<EOF

Uploaded. The bucket is NOT public yet. To publish (pages + plots only), run:

  gsutil pap set inherited $BUCKET
  gsutil iam ch allUsers:objectViewer $BUCKET

Then the site is live at:
  https://storage.googleapis.com/${BUCKET#gs://}/

To take it private again:
  gsutil iam ch -d allUsers:objectViewer $BUCKET
  gsutil pap set enforced $BUCKET
EOF
