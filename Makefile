# Convenience targets for the GIGA country-study viewer.
# Run inside the project env:  conda activate scamper-analysis
#
#   make corpus     # regenerate every case study's plots, then rebuild the manifest
#   make regen      # just regenerate the plots (JSON) for every case study
#   make manifest   # just rebuild output/plots/manifest.json from the plot tree
#
# `regen` uses the canonical CLI (python -m giga_traceroute <config>) over every
# case study except the annotated _template. It reads each period's cached
# parquet; a period with no cache is fetched from BigQuery on demand (see the
# giga_meter fetch notes — large fetches should use bqstorage and exclude UZ).

CONFIGS := $(filter-out case_studies/_template/config.yaml,$(wildcard case_studies/*/config.yaml))

.PHONY: regen manifest corpus

regen:
	@for cfg in $(CONFIGS); do \
	  echo "===== $$cfg ====="; \
	  python -m giga_traceroute $$cfg || exit 1; \
	done

manifest:
	python scripts/build_plots_manifest.py

corpus: regen manifest
