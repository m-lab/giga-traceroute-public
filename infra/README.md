# Bucket CORS

The webapp fetches plot JSON cross-origin from `gs://giga_traceroutes`. Apply
CORS once (bucket-owner account):

    gsutil cors set infra/cors.json gs://giga_traceroutes
    gsutil cors get gs://giga_traceroutes   # verify

Sub-paths (/staging/, /sandbox/<name>/) share the same origin, so one entry covers them.
