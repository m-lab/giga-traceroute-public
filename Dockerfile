# Lean container for the GIGA study viewer (Flask), for Cloud Run / any host.
#
# It serves the pages + JSON API only. The ~1.4 GB of interactive plots load from
# the GCS bucket (GIGA_PLOT_BASE), so they are NOT in the image — the container
# lists them from output/plots/manifest.json (build it first with
# scripts/build_plots_manifest.py). No pipeline / pandas / BigQuery deps.
#
#   python scripts/build_plots_manifest.py         # refresh the plot manifest
#   docker build -t giga-viewer .
#   docker run -p 8080:8080 giga-viewer            # http://localhost:8080
FROM python:3.11-slim

WORKDIR /app
RUN pip install --no-cache-dir \
      flask gunicorn markdown nh3 pycountry pyyaml

# App code + the small content it serves. Plots, parquets, school-IP lists and
# security reports are kept out via .dockerignore.
COPY webapp/ ./webapp/
COPY case_studies/ ./case_studies/
COPY output/results/ ./output/results/
COPY output/plots/manifest.json ./output/plots/manifest.json

# Served at the domain root; plots from the bucket; security + downloads stay
# private on the public deployment. Override any of these at `docker run` /
# `gcloud run deploy --set-env-vars`.
ENV GIGA_PLOT_BASE=https://storage.googleapis.com/giga_traceroutes \
    GIGA_EXCLUDE_SECURITY=1 \
    GIGA_EXCLUDE_DOWNLOADS=1 \
    PORT=8080
EXPOSE 8080

# Cloud Run injects $PORT; gunicorn serves the Flask app factory.
CMD exec gunicorn --bind :$PORT --workers 2 --threads 8 --timeout 30 \
      "webapp.app:create_app()"
