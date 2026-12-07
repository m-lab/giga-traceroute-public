"""Print the two RIPE Atlas columns of the worker page, per country.

The page's Atlas columns were computed outside the package and pasted into
``public/index.html``. This reproduces them from the stage-1 Atlas results, so
the next update does not depend on remembering how:

- **Atlas confirms**: share of probe results that answered real ICMP ping,
  among targets sampled from the proxy-*responsive* stratum. The ``n=`` printed
  beside it on the page is this denominator.
- **Atlas false neg.**: share of probe results that answered, among targets
  sampled from the proxy-*unresponsive* stratum, with a 95% Wilson interval.

Strata are the sampling strata from ``pingability.atlas.targets`` (the
``persistent`` control stratum is in neither column), so the target draw must
be rebuilt with the same seed as the campaign: ``targets.DEFAULT_SEED``.

Checked against the published September 2026 page: every per-country rate and
interval, the pooled 7.1% (5.8-8.6%) and the 3.8% excluding Kazakhstan match.

    PYTHONPATH=. python -m pingability.worker.atlas_columns
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from pingability.atlas import ELIGIBLE_COUNTRIES, compare
from pingability.atlas import targets as tgt
from pingability.atlas.__main__ import DEFAULT_CACHE, DEFAULT_OUT, picks_from_results


def atlas_columns(cells: pd.DataFrame) -> pd.DataFrame:
    """Per-country confirm and false-negative rates from ``build_cells`` rows."""
    rows = []
    for cc, g in cells[cells["kind"] == "ping"].groupby("country"):
        resp = g[g["stratum"] == "responsive"]["atlas_responded"]
        unresp = g[g["stratum"] == "unresponsive"]["atlas_responded"]
        lo, hi = compare.wilson_ci(int(unresp.sum()), len(unresp))
        rows.append({
            "country": cc,
            "confirms": resp.mean() if len(resp) else float("nan"),
            "confirms_n": len(resp),
            "false_neg": unresp.mean() if len(unresp) else float("nan"),
            "false_neg_n": len(unresp),
            "ci_low": lo, "ci_high": hi,
        })
    return pd.DataFrame(rows)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas-dir", type=Path, default=DEFAULT_OUT,
                    help="holds results_stage1.parquet and measurements_stage1.parquet")
    ap.add_argument("--cache", type=Path, default=DEFAULT_CACHE,
                    help="the pingability IP-month parquet the targets were drawn from")
    ap.add_argument("--seed", type=int, default=tgt.DEFAULT_SEED)
    args = ap.parse_args()

    results = pd.read_parquet(args.atlas_dir / "results_stage1.parquet")
    measurements = pd.read_parquet(args.atlas_dir / "measurements_stage1.parquet")
    raw = pd.read_parquet(args.cache)
    plan = tgt.plan_targets(raw, seed=args.seed, countries=ELIGIBLE_COUNTRIES)
    cells = compare.build_cells(results, plan.targets,
                                picks_from_results(measurements, results),
                                never_observed=compare.never_observed_ips(raw))
    if len(cells) != len(results):
        print(f"warning: only {len(cells)} of {len(results)} results matched a "
              "target; the seed or cache differs from the campaign's")

    cols = atlas_columns(cells)
    for r in cols.itertuples():
        print(f"{r.country}  confirms {r.confirms:.0%} n={r.confirms_n}   "
              f"false neg. {r.false_neg:.1%} ({r.ci_low:.1%}-{r.ci_high:.1%}, "
              f"n={r.false_neg_n})")
    u = cells[(cells["kind"] == "ping") & (cells["stratum"] == "unresponsive")]
    lo, hi = compare.wilson_ci(int(u["atlas_responded"].sum()), len(u))
    no_kz = u[u["country"] != "KZ"]["atlas_responded"].mean()
    print(f"pooled false neg. {u['atlas_responded'].mean():.1%} "
          f"(95% CI {lo:.1%}-{hi:.1%}); excluding KZ {no_kz:.1%}")


if __name__ == "__main__":
    main()
