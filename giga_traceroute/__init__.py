"""
GIGA Traceroute Analysis Toolkit
=================================
Reusable library for analyzing HERMES-enriched traceroute data
from M-Lab speed tests at GIGA-connected schools.

Quick start:
    from giga_traceroute import CaseStudyConfig

    cfg = CaseStudyConfig.from_yaml("case_studies/mongolia/config.yaml")
    results = run_analysis(cfg)

Or use individual components:
    from giga_traceroute import extract_as_path, extract_hops, haversine_km
"""

from .config import CaseStudyConfig

from .core import (
    # Data loading
    fetch_or_load,
    fetch_or_load_broad_hermes,
    load_school_ips,
    filter_school_measurements,
    filter_country,
    # Path extraction
    extract_as_path,
    extract_as_city_path_with_names,
    extract_hops,
    extract_ixps,
    count_ixps,
    iter_nodes,
    # Normalization
    normalize_asn,
    normalize_str,
    normalize_ixp,
    # Graph building
    build_as_city_graph,
    build_as_graph,
    # Metrics
    compute_all_metrics,
    calculate_measurement_metrics,
    print_summary,
    # Server performance
    server_performance_by_asn,
    server_performance_by_ip,
    server_performance_summary,
    # Utilities
    haversine_km,
)


def run_analysis(cfg: CaseStudyConfig) -> dict:
    """Run the full analysis pipeline for a case study.

    Loads each data period, filters to school IPs, and runs all
    analysis scripts. Returns a dict of structured results keyed
    by analysis name.

    Args:
        cfg: Case study configuration.

    Returns:
        Dict with keys like 'overview', 'ixp_crossing', etc.
    """
    import os
    from .core import filter_school_measurements
    from .analysis import (
        ixp_crossing, transit_countries, path_length_vs_loss,
        avg_path_length, topology_graphs, transit_concentration,
        school_performance, school_study, wifi_performance,
        temporal_patterns, path_quality,
        rtt_decomposition,
    )

    os.makedirs(cfg.output_dir, exist_ok=True)
    os.makedirs(cfg.results_dir, exist_ok=True)

    all_results = {}

    for period in cfg.data_periods:
        df = cfg.load_period_data(period)
        school_ips = cfg.load_school_ips_for_period(period)
        schools = filter_school_measurements(df, school_ips)

        tag = period.label
        print(f"\n{'='*70}")
        print(f"  {cfg.country_name} — {tag}")
        print(f"  {len(schools):,} school measurements")
        print(f"{'='*70}\n")

        all_results[tag] = {
            "n_total": len(df),
            "n_schools": len(schools),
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

        all_results[tag]["ixp_crossing"] = ixp_crossing.run(cfg, schools, tag)
        all_results[tag]["transit_countries"] = transit_countries.run(cfg, schools, tag)
        all_results[tag]["path_length_vs_loss"] = path_length_vs_loss.run(cfg, schools, tag)
        all_results[tag]["avg_path_length"] = avg_path_length.run(cfg, schools, tag)
        all_results[tag]["topology_graphs"] = topology_graphs.run(cfg, schools, tag)
        all_results[tag]["school_performance"] = school_performance.run(cfg, schools, tag)
        all_results[tag]["school_study"] = school_study.run(cfg, schools, tag)
        all_results[tag]["wifi_performance"] = wifi_performance.run(cfg, schools, tag)
        all_results[tag]["temporal_patterns"] = temporal_patterns.run(cfg, schools, tag)
        all_results[tag]["path_quality"] = path_quality.run(cfg, schools, tag)
        all_results[tag]["rtt_decomposition"] = rtt_decomposition.run(cfg, schools, tag)

    # Transit concentration runs across periods
    all_results["transit_concentration"] = transit_concentration.run_multi_period(cfg)

    school_temporal = school_study.run_multi_period(cfg)
    if school_temporal:
        all_results["school_study_temporal"] = school_temporal

    return all_results
