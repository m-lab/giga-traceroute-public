"""Canonical repo output locations, relative to the working directory.

Everything the pipeline generates or caches lives under ``output/``:
  output/cache    fetched BigQuery data (parquet, gitignored)
  output/plots    interactive HTML plots (gitignored)
  output/results  markdown reports + security/ (tracked)

Kept in one place so the layout can change without hunting through the code.
"""

OUTPUT_DIR = "output"
CACHE_DIR = "output/cache"
PLOTS_DIR = "output/plots"
RESULTS_DIR = "output/results"
