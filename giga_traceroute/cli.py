"""
CLI entry point for GIGA traceroute analysis.

Usage:
    python -m giga_traceroute case_studies/mongolia/config.yaml
    python -m giga_traceroute case_studies/mongolia/config.yaml --only ixp_crossing
    python -m giga_traceroute case_studies/mongolia/config.yaml --report-only
"""

import argparse
import gc
import os
import sys
from datetime import date


def main():
    parser = argparse.ArgumentParser(
        description="GIGA Traceroute Analysis — run a country case study",
    )
    parser.add_argument(
        "config", help="Path to the case study config.yaml",
    )
    parser.add_argument(
        "--only", choices=[
            "ixp_crossing", "transit_countries", "path_length_vs_loss",
            "avg_path_length", "topology_graphs", "transit_concentration",
            "school_performance", "school_study", "wifi_performance",
            "temporal_patterns",
            "path_quality", "rtt_decomposition", "advisory_flags",
            "country_traversal",
        ],
        help="Run only a specific analysis (default: run all)",
    )
    parser.add_argument(
        "--report-only", action="store_true",
        help="Skip analysis, just regenerate the report from cached results",
    )
    parser.add_argument(
        "--period", action="append", metavar="LABEL",
        help="Run only the named data period(s) by label (e.g. --period 'June 2026'). "
             "Repeatable. Useful for very large datasets that can't all be held in "
             "memory at once (default: all periods).",
    )
    args = parser.parse_args()

    from .config import CaseStudyConfig
    from .core import filter_school_measurements
    from .result_keys import NON_PERIOD_KEYS
    from .analysis import (
        ixp_crossing, transit_countries, path_length_vs_loss,
        avg_path_length, topology_graphs, transit_concentration,
        school_performance, school_study, wifi_performance,
        temporal_patterns, path_quality,
        rtt_decomposition, advisory_flags, country_traversal,
    )

    cfg = CaseStudyConfig.from_yaml(args.config)
    os.makedirs(cfg.output_dir, exist_ok=True)
    os.makedirs(cfg.results_dir, exist_ok=True)

    periods = cfg.data_periods
    if args.period:
        wanted = set(args.period)
        periods = [p for p in cfg.data_periods if p.label in wanted]
        if not periods:
            parser.error(
                f"--period {args.period} matched none of "
                f"{[p.label for p in cfg.data_periods]}"
            )

    print(f"{'='*70}")
    print(f"  GIGA Traceroute Analysis — {cfg.country_name} ({cfg.country_code})")
    print(f"  Config: {args.config}")
    print(f"  Periods: {len(periods)}" + (" (filtered)" if args.period else ""))
    print(f"{'='*70}\n")

    all_results = {}

    for period in periods:
        df = cfg.load_period_data(period)
        school_ips = cfg.load_school_ips_for_period(period)
        schools = filter_school_measurements(df, school_ips)

        tag = period.label
        print(f"\n{'='*70}")
        print(f"  {tag}: {len(schools):,} school measurements "
              f"(from {getattr(period, '_source_total', None) or len(df):,} total, {schools['client_ip'].nunique()} IPs)")
        print(f"  Servers: {schools['dst_site'].value_counts().to_dict()}")
        print(f"{'='*70}\n")

        # How many school measurements carry a usable traceroute at all. Readers
        # ask how much was dropped; without this the report only shows the
        # school-IP filter, not the empty-path one every path analysis applies.
        n_with_path = int(
            schools["forward_updated_node_details"]
            .map(lambda v: v is not None and len(v) > 0)
            .sum()
        ) if "forward_updated_node_details" in schools.columns else None

        all_results[tag] = {
            # A capped period loads only school rows; report the month's total.
            "n_total": getattr(period, "_source_total", None) or len(df),
            "n_schools": len(schools),
            "n_with_path": n_with_path,
            "n_school_ips": schools["client_ip"].nunique(),
            "date_range": (str(df["partition_date"].min()), str(df["partition_date"].max())),
            "n_days": df["partition_date"].nunique(),
            "dst_sites": schools["dst_site"].value_counts().to_dict(),
            "src_asns": schools["src_asn"].value_counts().to_dict(),
            "src_asn_names": schools.groupby("src_asn")["src_asn_name"].agg(
                lambda x: x.dropna().value_counts().index[0] if len(x.dropna()) > 0 else "?"
            ).to_dict(),
            "src_asn_ips": schools.groupby("src_asn")["client_ip"].nunique().to_dict(),
        }

        sampled_from = getattr(period, "_sampled_from", None)
        if sampled_from is not None and getattr(period, "_sampled_to", None) != sampled_from:
            all_results[tag]["sampled_from"] = sampled_from
            all_results[tag]["sampled_to"] = period._sampled_to
            all_results[tag]["sampled_cap"] = period.max_measurements

        from .assign import flag_counts
        all_results[tag].update(flag_counts(
            schools, cfg.country_code, cfg.resolve_path(period.parquet)))

        sel = cfg.school_ip_selection.get(tag)
        if sel is not None:
            all_results[tag]["school_ip_through"] = sel.through
            all_results[tag]["school_ip_missing"] = sel.missing

        analyses = {
            "ixp_crossing": lambda: ixp_crossing.run(cfg, schools, tag),
            "transit_countries": lambda: transit_countries.run(cfg, schools, tag),
            "country_traversal": lambda: country_traversal.run(cfg, schools, tag),
            "path_length_vs_loss": lambda: path_length_vs_loss.run(cfg, schools, tag),
            "avg_path_length": lambda: avg_path_length.run(cfg, schools, tag),
            "topology_graphs": lambda: topology_graphs.run(cfg, schools, tag),
            "school_performance": lambda: school_performance.run(cfg, schools, tag),
            "school_study": lambda: school_study.run(cfg, schools, tag),
            "wifi_performance": lambda: wifi_performance.run(cfg, schools, tag),
            "temporal_patterns": lambda: temporal_patterns.run(cfg, schools, tag),
            "path_quality": lambda: path_quality.run(cfg, schools, tag),
            "rtt_decomposition": lambda: rtt_decomposition.run(cfg, schools, tag),
            "advisory_flags": lambda: advisory_flags.run(cfg, schools, tag),
        }

        for name, fn in analyses.items():
            if args.only and args.only != name:
                continue
            try:
                all_results[tag][name] = fn()
            except Exception as e:
                print(f"  !! {name} failed: {e}")
                import traceback
                traceback.print_exc()

        # Release this period before the next one loads. Otherwise ``df`` and
        # ``schools`` stay bound until reassigned, so two periods are resident
        # at once -- enough to push Uzbekistan past the CI runner's memory.
        del df, schools, analyses
        gc.collect()

    # Transit concentration runs across all periods
    if not args.only or args.only == "transit_concentration":
        try:
            labels = [p.label for p in periods] if args.period else None
            all_results["transit_concentration"] = transit_concentration.run_multi_period(
                cfg, period_labels=labels)
        except Exception as e:
            print(f"  !! transit_concentration failed: {e}")
            import traceback
            traceback.print_exc()

    # School-level temporal stability runs across all periods
    if not args.only or args.only == "school_study":
        try:
            labels = [p.label for p in periods] if args.period else None
            res = school_study.run_multi_period(cfg, period_labels=labels)
            if res:
                all_results["school_study_temporal"] = res
        except Exception as e:
            print(f"  !! school_study (temporal) failed: {e}")
            import traceback
            traceback.print_exc()

    # Advisory circuitous-path flags (CSV alongside the report; advisory only)
    if not args.only or args.only == "advisory_flags":
        try:
            adv_path = advisory_flags.write_csv(cfg, all_results)
            n = sum(len(v.get("advisory_flags", {}).get("flagged", []))
                    for k, v in all_results.items()
                    if k not in NON_PERIOD_KEYS and isinstance(v, dict))
            print(f"  Advisory flags: {n} measurements -> {adv_path}")
        except Exception as e:
            print(f"  !! advisory_flags CSV failed: {e}")
            import traceback
            traceback.print_exc()

    # Generate markdown report
    from .report import generate_report
    report_md = generate_report(cfg, all_results)
    report_path = os.path.join(
        cfg.results_dir,
        f"{cfg.file_prefix}_analysis_results.md",
    )
    os.makedirs(cfg.results_dir, exist_ok=True)
    with open(report_path, "w") as f:
        f.write(report_md)

    print(f"\n{'='*70}")
    print(f"  Done.")
    print(f"  Plots:  {cfg.output_dir}/")
    print(f"  Report: {report_path}")
    print(f"{'='*70}")

    return all_results
