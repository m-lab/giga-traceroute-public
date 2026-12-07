#!/usr/bin/env bash
# Full-scale validation: three instruments over one sampled target set.
#
# Paired by construction -- each run uses the same seed, the same draw and
# the same probe pools, so a per-target comparison across instruments is
# valid. Run sequentially, not in parallel: they share one 100-slot Atlas
# concurrency budget and would starve each other.
set -u

CC="ZA KZ AL MD KE BA LK UZ MN"
COMMON="--countries $CC --per-stratum 50 --billing-project nsf-2148275-66720 --yes"
BIN="python -m pingability.atlas"

run () {
  echo "=== $1 ==="
  # shellcheck disable=SC2086
  if $BIN submit $COMMON $2; then
    echo "=== $1 OK ==="
  else
    echo "=== $1 FAILED (rc=$?) -- receipt is on disk, continuing ==="
  fi
}

# ICMP traceroute is deliberately not run. It reached only 1.2% of
# ping-silent targets because it re-runs the ping test: a host that drops
# echo also drops the final ICMP traceroute probe. TCP traceroute answers
# the liveness question (it found Sri Lanka), and its hop data serves the
# "where does the trace die" analysis equally well. Skipping it saves
# 99,360 credits and roughly a third of the wall-clock.
run "1/2 ICMP ping"      "--kinds ping"
run "2/2 TCP traceroute" "--kinds traceroute --traceroute-protocol TCP"
echo "=== all instruments submitted ==="
