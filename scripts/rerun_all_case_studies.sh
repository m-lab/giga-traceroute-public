#!/usr/bin/env bash
#
# Re-run the full pipeline for every case study, then rebuild the site inputs.
#
#   scripts/rerun_all_case_studies.sh [logdir]
#
# Uzbekistan runs last: it is ~77% of the giga_meter table and every UZ period
# sets max_measurements, so it is the slowest and the most memory-hungry (see
# case_studies/uzbekistan/README.md).
#
# Per-country logs land in <logdir>/<country>.log. A country that fails does not
# stop the run; failures are listed at the end and the script exits non-zero.
set -uo pipefail

here="$(cd "$(dirname "$0")/.." && pwd)"
cd "$here"

LOGDIR="${1:-/tmp/giga_rerun}"
mkdir -p "$LOGDIR"

# Whatever `python` the active env provides; override with PY=/path/to/python.
# Deliberately not an absolute interpreter path — this script outlives any one
# machine's env layout.
PY="${PY:-python}"
command -v "$PY" >/dev/null 2>&1 || {
  echo "error: '$PY' not on PATH. Activate the project env first:" >&2
  echo "         conda activate scamper-analysis" >&2
  echo "       or run with PY=/path/to/python $0" >&2
  exit 2
}
"$PY" -c 'import giga_traceroute' 2>/dev/null || {
  echo "error: '$PY' cannot import giga_traceroute." >&2
  echo "       Activate the project env (conda activate scamper-analysis)" >&2
  echo "       and install it: pip install -e ." >&2
  exit 2
}

# Built with a read loop rather than mapfile: macOS ships bash 3.2, which has no
# mapfile, and this script is run on the laptop.
countries=()
while IFS= read -r c; do
  countries+=("$c")
done < <(ls case_studies | grep -v '^_template$' | grep -v '^uzbekistan$')
countries+=(uzbekistan)   # last, deliberately

echo "== rerunning ${#countries[@]} case studies =="
echo "   logs: $LOGDIR"
start_all=$SECONDS
failed=()

for c in "${countries[@]}"; do
  cfg="case_studies/$c/config.yaml"
  [[ -f $cfg ]] || { echo "!! $c: no config.yaml, skipping"; continue; }
  printf '%-34s' "$c"
  start=$SECONDS
  if PYTHONPATH=. "$PY" -m giga_traceroute "$cfg" > "$LOGDIR/$c.log" 2>&1; then
    printf 'ok    %5ss\n' "$((SECONDS - start))"
  else
    printf 'FAIL  %5ss   (tail: %s)\n' "$((SECONDS - start))" \
      "$(tail -1 "$LOGDIR/$c.log" | cut -c1-70)"
    failed+=("$c")
  fi
done

echo
echo "== case studies done in $((SECONDS - start_all))s =="
if ((${#failed[@]})); then
  echo "FAILED (${#failed[@]}): ${failed[*]}"
  echo "inspect: $LOGDIR/<country>.log"
  exit 1
fi
echo "all ${#countries[@]} succeeded"
