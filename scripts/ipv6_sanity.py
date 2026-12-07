"""Do IPv6 school tests look sane to the analyses? Run before restating.

Until 2026-11 every school filter dropped IPv6, so no analysis module has
ever seen an IPv6 school test. This compares IPv4 with IPv6 tests for one
country-month on the measures that would break first (hops present, hops
with an ASN, IXP detection, AS-path length, RTT), then runs every analysis
module on the IPv6-only subset and reports any that raise.

    python -m scripts.ipv6_sanity --cc AL --period "October 2026" \\
        --parquet-dir output/cache_restated

Writes output/restatement/ipv6_sanity_<cc>.md. Plots from the module run go
to a scratch directory, never output/plots.
"""
from __future__ import annotations

import argparse
import tempfile
from pathlib import Path

import pandas as pd

from giga_traceroute.core import (count_ixps, extract_as_path, filter_school_measurements,
                                  iter_nodes, normalize_asn)

MODULES = ("ixp_crossing", "transit_countries", "country_traversal",
           "path_length_vs_loss", "avg_path_length", "topology_graphs",
           "school_performance", "temporal_patterns", "path_quality",
           "rtt_decomposition", "advisory_flags")


def _hops(nd) -> list:
    return [n for n in iter_nodes(nd) if isinstance(n, dict)]


def version_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Per ``ip_version``: the path measures most likely to break on IPv6."""
    out = []
    for v, g in df.groupby("ip_version"):
        hops = g["forward_updated_node_details"].map(_hops)
        n_hops = hops.map(len)
        with_asn = hops.map(lambda hs: sum(normalize_asn(h.get("associated_asn")) is not None
                                           for h in hs))
        has = n_hops > 0
        out.append({
            "ip_version": int(v),
            "tests": len(g),
            "share_with_hops": float(has.mean()),
            "share_hops_with_asn": float(with_asn.sum() / n_hops.sum()) if n_hops.sum() else 0.0,
            "ixp_rate": float((g.loc[has, "forward_updated_node_details"].map(count_ixps) > 0).mean())
                        if has.any() else 0.0,
            "median_as_path": float(g.loc[has, "forward_updated_node_details"]
                                    .map(lambda nd: len(extract_as_path(nd))).median())
                              if has.any() else float("nan"),
            "median_rtt": float(g["ndt_rtt"].median()),
        })
    return pd.DataFrame(out)


def run_modules(cfg, df: pd.DataFrame, label: str, modules: dict) -> dict[str, str]:
    """Run each module's ``run`` on ``df``; ``ok`` or the exception, never stop."""
    status = {}
    for name, mod in modules.items():
        try:
            mod.run(cfg, df, label)
            status[name] = "ok"
        except Exception as e:  # report every failure, keep going
            status[name] = f"error: {e!r}"
    return status


def main(argv=None) -> int:
    import importlib
    import yaml
    from giga_traceroute.config import CaseStudyConfig
    from giga_traceroute.report import _table

    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cc", required=True)
    ap.add_argument("--period", required=True, help='e.g. "October 2026"')
    ap.add_argument("--parquet-dir", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, default=Path("output/restatement"))
    args = ap.parse_args(argv)

    cfg_path = next(p for p in Path("case_studies").glob("*/config.yaml")
                    if str((yaml.safe_load(p.read_text()) or {}).get("country_code", ""))
                    .upper() == args.cc.upper())
    cfg = CaseStudyConfig.from_yaml(str(cfg_path))
    period = next(p for p in cfg.data_periods if p.label == args.period)
    df = pd.read_parquet(args.parquet_dir / Path(period.parquet).name)
    schools = filter_school_measurements(df, cfg.load_school_ips_for_period(period))

    metrics = version_metrics(schools)
    v6 = schools[schools["ip_version"] == 6]
    with tempfile.TemporaryDirectory() as scratch:
        cfg.output_dir = scratch
        cfg.results_dir = scratch
        mods = {m: importlib.import_module(f"giga_traceroute.analysis.{m}") for m in MODULES}
        status = run_modules(cfg, v6, args.period, mods)

    lines = [f"# IPv6 sanity check — {cfg.country_name}, {args.period}\n",
             _table(list(metrics.columns),
                    [[f"{x:.3f}" if isinstance(x, float) else str(x) for x in r]
                     for r in metrics.itertuples(index=False)]),
             f"\n## Modules on the {len(v6):,} IPv6 school tests\n",
             _table(["module", "status"], sorted(status.items()))]
    args.out_dir.mkdir(parents=True, exist_ok=True)
    out = args.out_dir / f"ipv6_sanity_{args.cc.lower()}.md"
    out.write_text("\n".join(lines) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
