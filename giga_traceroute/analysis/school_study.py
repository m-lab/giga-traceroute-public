"""
School-Level Study
==================
Attributes traceroutes to *named* GIGA schools instead of to client IPs.

Every other analysis in this repo — including ``school_performance`` — treats a
``client_ip`` as a school. The GIGA Meter API shows that assumption is wrong:
schools move between addresses and share them. This module joins on the M-Lab
NDT test UUID, which the traceroute parquet carries as ``id`` and the API
carries as ``UUID``, so each measurement is attributed to the ``giga_id_school``
that actually produced it.

Four questions:

1. **Coverage** — what fraction of traceroutes can be attributed to a school,
   and how many of the country's registered schools do we see?
2. **Cardinality** — how badly does IP-keying misrepresent schools? This is the
   validity check for every IP-keyed number in the rest of the corpus.
3. **Performance** — per-school RTT/throughput/loss, correctly keyed.
4. **Routing** — per-school IXP crossing, foreign transit, AS-path length and
   path stability. Whether a school's poor service is a *routing* problem is
   the question only this corpus can answer, and it needs school identity to
   ask per school.

Cross-period temporal stability is in ``run_multi_period``.

Output is keyed by ``giga_id_school``, an opaque UUID — no school name or
coordinates are exposed by this API tier. It is still a stable, re-identifiable
identifier for anyone holding GIGA's registry, so the report section is gated
behind ``GIGA_EXCLUDE_SCHOOLS`` (default: excluded).
"""

from __future__ import annotations

import os
import collections
from pathlib import Path
from collections import Counter

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from giga_traceroute import giga_api
from giga_traceroute.asrank import fill_missing_asn_names
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.core import (
    count_ixps, extract_as_path, extract_ixps, normalize_str, iter_nodes,
)
from giga_traceroute.plotting import write_plotly_json

# A school needs this many attributed tests before we report per-school
# statistics for it. Matches school_performance's threshold.
MIN_TESTS = 5


# ── helpers ───────────────────────────────────────────────────────────────

def _asn_name_map(per_school: pd.DataFrame) -> dict[int, str]:
    """ASN -> operator name, filling gaps from CAIDA AS Rank.

    Plots label series by operator name, not by number: "MobiCom Corporation"
    is legible to a ministry reader in a way that "AS55805" is not. The number
    stays in hover text so the network is still identifiable.
    """
    names = {
        int(a): n for a, n in
        per_school.groupby("src_asn")["src_asn_name"].first().items()
        if pd.notna(a) and pd.notna(n)
    }
    all_asns = [int(a) for a in per_school["src_asn"].dropna().unique()]
    fill_missing_asn_names(names, all_asns)
    return names


def _asn_label(asn, names: dict[int, str], width: int = 30) -> str:
    """Legend label for a source ASN: operator name, number only as fallback."""
    if pd.isna(asn):
        return "Unknown ASN"
    asn = int(asn)
    name = names.get(asn)
    if not name or str(name).strip() in ("", "?"):
        return f"AS{asn}"
    name = str(name).strip()
    return name if len(name) <= width else name[: width - 1] + "…"


def _period_for(cfg: CaseStudyConfig, period_label: str):
    for p in cfg.data_periods:
        if p.label == period_label:
            return p
    return None


def _iso3_from_config(cfg: CaseStudyConfig):
    """ISO3 declared on any school-IP list, so we can skip the API lookup."""
    for sip in cfg.school_ip_lists:
        if getattr(sip, "iso3_code", None):
            return sip.iso3_code
    return None


def _transit_ccs(node_details, src_country, dst_country):
    """Country codes on the path that are neither source nor destination."""
    exclude = {c for c in (src_country, dst_country) if c}
    out = set()
    for node in iter_nodes(node_details):
        if not isinstance(node, dict):
            continue
        cc = normalize_str(node.get("cc"))
        if cc is None:
            continue
        cc = cc.upper()
        if cc not in exclude:
            out.add(cc)
    return out


def _spearman(x: pd.Series, y: pd.Series) -> dict | None:
    """Rank correlation between two per-school series.

    Spearman rather than Pearson: latency is heavy-tailed and the relationships
    here are monotonic at best, not linear. Returns None when fewer than 10
    schools have both values — below that the estimate is too noisy to narrate.
    """
    from scipy import stats

    pair = pd.DataFrame({"x": x, "y": y}).dropna()
    if len(pair) < 10 or pair["x"].nunique() < 3 or pair["y"].nunique() < 3:
        return None
    rho, p = stats.spearmanr(pair["x"], pair["y"])
    if not np.isfinite(rho):
        return None
    return {"rho": float(rho), "p": float(p), "n": int(len(pair))}


def _variance_decomposition(per_school: pd.DataFrame, group_col: str = "src_asn",
                            value_col: str = "median_rtt",
                            min_group: int = 3) -> dict | None:
    """How much school-latency variation is *between* ISPs vs *within* one.

    Answers the question the corpus is actually for: if most of the spread sits
    between ISPs, a school's latency is set by which ISP it has; if most sits
    within an ISP, then two schools on the same contract get very different
    service, and the cause is routing or the local loop rather than the
    operator.

    Descriptive eta-squared on log10 RTT (latency is multiplicative, so logs
    keep one 400 ms school from dominating). Restricted to ISPs with >= 3
    measured schools. Not an inferential test: with few groups eta-squared is
    biased upward, so it is reported alongside the group count, never alone.
    """
    if group_col not in per_school.columns or value_col not in per_school.columns:
        return None
    d = per_school[[group_col, value_col]].dropna()
    d = d[d[value_col] > 0]
    if d.empty:
        return None
    sizes = d.groupby(group_col).size()
    keep = sizes[sizes >= min_group].index
    d = d[d[group_col].isin(keep)]
    if d[group_col].nunique() < 2 or len(d) < 10:
        return None

    y = np.log10(d[value_col].to_numpy(dtype=float))
    grand = y.mean()
    ss_total = float(((y - grand) ** 2).sum())
    if ss_total <= 0:
        return None
    ss_between = 0.0
    for _, g in d.assign(_y=y).groupby(group_col):
        ss_between += len(g) * (g["_y"].mean() - grand) ** 2
    eta2 = float(ss_between / ss_total)
    return {
        "eta_squared": max(0.0, min(1.0, eta2)),
        "n_asns": int(d[group_col].nunique()),
        "n_groups": int(d[group_col].nunique()),
        "n_schools": int(len(d)),
        "group_col": group_col,
        "value_col": value_col,
    }


def load_registry(cfg: CaseStudyConfig, period_label: str, *, refresh: bool = False):
    """Registry snapshot for a period, or None if the study can't run."""
    period = _period_for(cfg, period_label)
    if period is None:
        print(f"  School study: no period named '{period_label}' in config — skipping")
        return None
    date_start, date_end = cfg._resolve_period_dates(period)
    return giga_api.fetch_or_load_registry(
        cfg.country_code, period_label, date_start, date_end,
        iso3=_iso3_from_config(cfg), refresh=refresh,
    )


def attribute(schools: pd.DataFrame, registry: pd.DataFrame,
              extra_cols: "list[str] | None" = None) -> pd.DataFrame:
    """Inner-join traceroutes to schools on the NDT test UUID.

    ``extra_cols`` pulls further registry columns through the join — the Wi-Fi
    study needs the radio fields, which the school study does not.
    """
    cols = ["uuid", "giga_id_school", "trigger", "client_isp",
            "api_download_kbps", "api_upload_kbps", "api_latency_ms"]
    cols += [c for c in (extra_cols or []) if c not in cols]
    reg = registry[[c for c in cols if c in registry.columns]].drop_duplicates("uuid")
    return schools.merge(reg, left_on="id", right_on="uuid", how="inner")


def api_country_mismatch(schools: pd.DataFrame, cc: str, period_label: str,
                         cache_dir: str = "output/cache/giga_api") -> int:
    """Tests filed under ``cc`` whose UUID GIGA's API records under another country.

    Snapshots are fetched per country, so joining a country's tests to its own
    snapshot can never show a disagreement; it only shows up as one of this
    country's test UUIDs sitting in another country's snapshot for the same
    period. Counted, never excluded: the registry decides membership.
    """
    own = giga_api.snapshot_path(cc, period_label, cache_dir).name
    suffix = own[len(f"giga_api_{cc.upper()}"):]
    ids = set(schools["id"].dropna())
    claimed: set = set()
    for path in Path(cache_dir).glob(f"giga_api_??{suffix}"):
        if path.name == own:
            continue
        import pyarrow.parquet as pq
        if "uuid" not in pq.read_schema(path).names:   # empty snapshot (e.g. CG, KN)
            continue
        uuids = pd.read_parquet(path, columns=["uuid"])["uuid"]
        claimed |= ids.intersection(uuids.dropna())
    return len(claimed)


# ── main analysis ─────────────────────────────────────────────────────────

def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str = "") -> dict:
    registry = load_registry(cfg, period_label)
    if registry is None or registry.empty:
        return {}

    out_dir = cfg.plot_dir(period_label, "school_study")
    schools = schools.copy()

    matched = attribute(schools, registry)
    n_tr, n_matched = len(schools), len(matched)
    if n_matched == 0:
        print(f"\n=== School Study ({period_label}) ===")
        print("  No traceroute matched a GIGA measurement UUID — skipping.")
        return {}

    n_api_other = api_country_mismatch(schools, cfg.country_code, period_label)
    n_registered = registry["giga_id_school"].nunique()
    n_seen = matched["giga_id_school"].nunique()

    print(f"\n=== School Study ({period_label}) ===")
    print(f"  Traceroutes attributed to a school: {n_matched:,}/{n_tr:,} "
          f"({100*n_matched/n_tr:.1f}%)")
    print(f"  Schools measured: {n_seen} of {n_registered} active in the API this period")

    # ── 1. cardinality: how wrong is IP-keying? ───────────────────
    pairs = matched[["client_ip", "giga_id_school"]].drop_duplicates()
    schools_per_ip = pairs.groupby("client_ip")["giga_id_school"].nunique()
    ips_per_school = pairs.groupby("giga_id_school")["client_ip"].nunique()

    n_ips = int(schools_per_ip.size)
    shared_ips = int((schools_per_ip > 1).sum())
    roaming = int((ips_per_school > 1).sum())
    inflation = n_ips / n_seen if n_seen else float("nan")

    # The ratio can fall below 1: where sharing dominates roaming, distinct IPs
    # are *fewer* than schools and IP-keying undercounts rather than inflates.
    cardinality_direction = (
        "inflates" if inflation > 1.05
        else "understates" if inflation < 0.95
        else "roughly matches"
    )

    cardinality = {
        "n_ips": n_ips,
        "n_schools": int(n_seen),
        "ip_inflation": float(inflation),
        "n_shared_ips": shared_ips,
        "frac_shared_ips": float(shared_ips / n_ips) if n_ips else 0.0,
        "max_schools_per_ip": int(schools_per_ip.max()),
        "n_roaming_schools": roaming,
        "frac_roaming_schools": float(roaming / n_seen) if n_seen else 0.0,
        "max_ips_per_school": int(ips_per_school.max()),
        "median_ips_per_school": float(ips_per_school.median()),
        "direction": cardinality_direction,
        "ips_per_school_hist": ips_per_school.value_counts().sort_index().to_dict(),
        "schools_per_ip_hist": schools_per_ip.value_counts().sort_index().to_dict(),
    }
    print(f"\n  Cardinality — IP is not school:")
    print(f"    {n_ips} IPs carry {n_seen} schools "
          f"(IP count {cardinality_direction} the school count, "
          f"ratio {inflation:.2f}x)")
    print(f"    IPs serving >1 school: {shared_ips} ({100*shared_ips/max(1,n_ips):.1f}%), "
          f"max {schools_per_ip.max()}")
    print(f"    Schools using >1 IP:   {roaming} ({100*roaming/max(1,n_seen):.1f}%), "
          f"max {ips_per_school.max()}")

    # ── 2. per-school performance + routing ───────────────────────
    matched["ixp_count"] = matched["forward_updated_node_details"].apply(count_ixps)
    matched["crosses_ixp"] = matched["ixp_count"] > 0
    # Which exchanges, not just how many: "24% of tests cross an IXP" does not
    # tell a ministry whether that is their own national exchange or a transit
    # hub in another hemisphere.
    matched["ixps"] = matched["forward_updated_node_details"].apply(extract_ixps)
    matched["as_path"] = matched["forward_updated_node_details"].apply(extract_as_path)
    matched["as_path_str"] = matched["as_path"].apply(
        lambda p: "-".join(str(a) for a in p))
    matched["as_path_len"] = matched["as_path"].apply(len)
    matched["has_path"] = matched["as_path_len"] > 0
    matched["n_transit_cc"] = [
        len(_transit_ccs(nd, sc, dc))
        for nd, sc, dc in zip(matched["forward_updated_node_details"],
                              matched.get("src_country", pd.Series([None] * len(matched))),
                              matched.get("dst_country", pd.Series([None] * len(matched))))
    ]

    with_path = matched[matched["has_path"]]

    agg = {
        "n_tests": ("id", "count"),
        "n_ips": ("client_ip", "nunique"),
        "src_asn": ("src_asn", lambda x: x.mode().iloc[0] if len(x.mode()) else np.nan),
        "src_asn_name": ("src_asn_name", "first"),
        "src_city": ("src_city", "first"),
        "median_rtt": ("ndt_rtt", "median"),
        "p95_rtt": ("ndt_rtt", lambda x: x.quantile(0.95)),
        "median_throughput": ("ndt_throughput", "median"),
        "median_loss": ("ndt_loss_rate", "median"),
        "n_servers": ("dst_site", "nunique"),
        "primary_server": ("dst_site", lambda x: x.mode().iloc[0] if len(x.mode()) else "?"),
        "ixp_rate": ("crosses_ixp", "mean"),
        "median_path_len": ("as_path_len", "median"),
        "mean_transit_cc": ("n_transit_cc", "mean"),
        "n_distinct_paths": ("as_path_str", lambda x: x[x != ""].nunique()),
        "frac_with_path": ("has_path", "mean"),
    }
    per_school = matched.groupby("giga_id_school").agg(**agg).reset_index()
    per_school = per_school[per_school["n_tests"] >= MIN_TESTS].copy()

    # Per-school exchange identity: which IXPs this school's traffic touches,
    # counted once per test so a path crossing one IXP twice is not double-counted.
    school_ixps = {}
    for sid, g in matched.groupby("giga_id_school"):
        c = Counter()
        for ixps in g["ixps"]:
            for ixp in set(ixps):
                c[ixp] += 1
        school_ixps[sid] = c
    per_school["ixps"] = per_school["giga_id_school"].map(
        lambda s: ", ".join(n for n, _ in school_ixps.get(s, Counter()).most_common(3))
        or "none")
    per_school["primary_ixp"] = per_school["giga_id_school"].map(
        lambda s: (school_ixps.get(s, Counter()).most_common(1) or [("none", 0)])[0][0])
    per_school["n_ixps"] = per_school["giga_id_school"].map(
        lambda s: len(school_ixps.get(s, Counter())))

    if per_school.empty:
        print(f"  No school reached {MIN_TESTS} attributed tests — "
              f"reporting coverage and cardinality only.")
        return {
            "n_traceroutes": n_tr, "n_matched": n_matched,
            "match_rate": n_matched / n_tr, "n_schools_seen": int(n_seen),
            "n_schools_registered": int(n_registered),
            "cardinality": cardinality, "per_school": pd.DataFrame(),
            "min_tests": MIN_TESTS, "n_api_country_mismatch": n_api_other,
        }

    # Operator names for every label and table below, CAIDA-filled where the
    # measurement data did not name the AS.
    asn_names = _asn_name_map(per_school)
    per_school["asn_label"] = per_school["src_asn"].map(
        lambda a: _asn_label(a, asn_names))

    # Path stability: distinct AS paths per test. 1.0 = a different path every
    # test; near 0 = one stable route.
    per_school["path_churn"] = (
        per_school["n_distinct_paths"] / per_school["n_tests"]).clip(upper=1.0)

    # Underserved, same rule as school_performance but school-keyed.
    loss_thr = per_school["median_loss"].quantile(0.75)
    rtt_thr = per_school["median_rtt"].quantile(0.75)
    per_school["underserved"] = (
        (per_school["median_loss"] >= loss_thr) & (per_school["median_rtt"] >= rtt_thr))
    n_underserved = int(per_school["underserved"].sum())

    print(f"\n  Per-school ({len(per_school)} schools with >= {MIN_TESTS} tests):")
    print(f"    Median RTT across schools: {per_school['median_rtt'].median():.1f} ms")
    print(f"    Underserved (top-quartile RTT and loss): {n_underserved} "
          f"({100*n_underserved/len(per_school):.1f}%)")
    print(f"    Mean per-school IXP crossing rate: {per_school['ixp_rate'].mean():.1%}")
    print(f"    Median distinct AS paths per school: "
          f"{per_school['n_distinct_paths'].median():.0f}")

    # ── 3. is routing the lever? ──────────────────────────────────
    corr = {
        "ixp_vs_rtt": _spearman(per_school["ixp_rate"], per_school["median_rtt"]),
        "pathlen_vs_rtt": _spearman(per_school["median_path_len"], per_school["median_rtt"]),
        "transit_vs_rtt": _spearman(per_school["mean_transit_cc"], per_school["median_rtt"]),
        "churn_vs_loss": _spearman(per_school["path_churn"], per_school["median_loss"]),
    }

    # Destination is a confound: tests to a foreign server both cross more IXPs
    # and take longer, so a raw IXP-vs-RTT correlation across all tests mostly
    # measures how often a school was sent abroad. Recompute on domestic-server
    # tests only, where every school is reaching the same nearby destination.
    corr["ixp_vs_rtt_domestic"] = None
    corr["n_domestic_schools"] = 0
    local_sites = cfg.local_sites
    if local_sites:
        dom = matched[matched["dst_site"].isin(local_sites)]
        if not dom.empty:
            dom_school = dom.groupby("giga_id_school").agg(
                n_tests=("id", "count"),
                median_rtt=("ndt_rtt", "median"),
                ixp_rate=("crosses_ixp", "mean"),
            ).reset_index()
            dom_school = dom_school[dom_school["n_tests"] >= MIN_TESTS]
            corr["n_domestic_schools"] = int(len(dom_school))
            corr["ixp_vs_rtt_domestic"] = _spearman(
                dom_school["ixp_rate"], dom_school["median_rtt"])

    variance = _variance_decomposition(per_school)

    print(f"\n  Routing vs latency (Spearman across schools):")
    for key, label in (("ixp_vs_rtt", "IXP crossing rate"),
                       ("pathlen_vs_rtt", "AS path length"),
                       ("transit_vs_rtt", "transit countries"),
                       ("churn_vs_loss", "path churn vs loss")):
        c = corr.get(key)
        if c:
            print(f"    {label:22s}: rho={c['rho']:+.2f}  p={c['p']:.3g}  n={c['n']}")
        else:
            print(f"    {label:22s}: too few schools to estimate")
    cd = corr.get("ixp_vs_rtt_domestic")
    if cd:
        print(f"    {'IXP rate (domestic only)':22s}: rho={cd['rho']:+.2f}  "
              f"p={cd['p']:.3g}  n={cd['n']}  <- destination held fixed")
    elif local_sites:
        print(f"    {'IXP rate (domestic only)':22s}: too few domestic-server "
              f"schools ({corr['n_domestic_schools']})")
    else:
        print(f"    {'IXP rate (domestic only)':22s}: no domestic server "
              f"configured; the raw correlation is confounded by destination")
    if variance:
        print(f"  Latency variance explained by ISP: "
              f"{variance['eta_squared']:.1%} "
              f"({variance['n_asns']} ISPs, {variance['n_schools']} schools) — "
              f"{1-variance['eta_squared']:.1%} is between schools on the same ISP")

    # ── 4. same ASN, different routing? ───────────────────────────
    # If schools on one ISP see very different IXP rates or path lengths, the
    # variation is routing/peering, not the access network.
    asn_spread = []
    for asn, g in per_school.groupby("src_asn"):
        if len(g) < 3 or pd.isna(asn):
            continue
        asn_spread.append({
            "src_asn": int(asn),
            "asn_name": asn_names.get(int(asn), "?"),
            "n_schools": len(g),
            "median_rtt": float(g["median_rtt"].median()),
            "rtt_iqr": float(g["median_rtt"].quantile(0.75) - g["median_rtt"].quantile(0.25)),
            "ixp_rate_mean": float(g["ixp_rate"].mean()),
            "ixp_rate_std": float(g["ixp_rate"].std(ddof=0)),
            "n_distinct_paths": int(g["n_distinct_paths"].sum()),
            "n_underserved": int(g["underserved"].sum()),
        })
    asn_spread = sorted(asn_spread, key=lambda d: -d["n_schools"])
    if asn_spread:
        print(f"\n  Within-ISP spread (ISPs with >= 3 measured schools):")
        for row in asn_spread[:8]:
            name = str(row["asn_name"])[:28]
            print(f"    AS{row['src_asn']} ({name}): {row['n_schools']} schools, "
                  f"RTT median={row['median_rtt']:.0f}ms IQR={row['rtt_iqr']:.0f}ms, "
                  f"IXP rate={row['ixp_rate_mean']:.0%}±{row['ixp_rate_std']:.0%}")

    # ── 4b. which exchanges, and who reaches them ─────────────────
    n_ixp_tests = int(matched["crosses_ixp"].sum())
    ixp_tests = Counter()
    ixp_schools = collections.defaultdict(set)
    ixp_asns = collections.defaultdict(Counter)
    for sid, asn, ixps in zip(matched["giga_id_school"], matched["src_asn"],
                              matched["ixps"]):
        for ixp in set(ixps):
            ixp_tests[ixp] += 1
            ixp_schools[ixp].add(sid)
            if pd.notna(asn):
                ixp_asns[ixp][int(asn)] += 1

    ixp_breakdown = [
        {
            "ixp": name,
            "n_tests": count,
            "frac_of_ixp_tests": count / n_ixp_tests if n_ixp_tests else 0.0,
            "frac_of_all_tests": count / n_matched if n_matched else 0.0,
            "n_schools": len(ixp_schools[name]),
            "top_asns": [
                {"asn": a, "name": asn_names.get(a, "?"), "n_tests": c}
                for a, c in ixp_asns[name].most_common(3)
            ],
        }
        for name, count in ixp_tests.most_common()
    ]

    if ixp_breakdown:
        print(f"\n  Exchanges crossed ({len(ixp_breakdown)} distinct, "
              f"{n_ixp_tests:,} of {n_matched:,} tests cross at least one):")
        for e in ixp_breakdown[:10]:
            top = ", ".join(
                f"AS{a['asn']} {str(a['name'])[:20]}" for a in e["top_asns"][:2])
            print(f"    {e['ixp'][:28]:28s} {e['n_tests']:6,} tests "
                  f"({e['frac_of_all_tests']:5.1%})  "
                  f"{e['n_schools']:4} schools  via {top}")
    else:
        print("\n  Exchanges crossed: none observed on any attributed path")

    # ── 5. name the worst-served schools ──────────────────────────
    # "N schools are underserved" is not actionable on its own. This lists
    # them with the routing context needed to tell a bad route from a bad link.
    worst_df = per_school.sort_values("median_rtt", ascending=False).head(15)
    worst = [
        {
            "giga_id_school": row["giga_id_school"],
            "src_asn": int(row["src_asn"]) if pd.notna(row["src_asn"]) else None,
            "asn_name": (asn_names.get(int(row["src_asn"]), "?")
                         if pd.notna(row["src_asn"]) else "?"),
            "primary_ixp": row["primary_ixp"],
            "ixps": row["ixps"],
            "src_city": row["src_city"] if pd.notna(row["src_city"]) else "?",
            "n_tests": int(row["n_tests"]),
            "n_ips": int(row["n_ips"]),
            "median_rtt": float(row["median_rtt"]),
            "median_throughput": float(row["median_throughput"]),
            "median_loss": float(row["median_loss"]),
            "ixp_rate": float(row["ixp_rate"]),
            "median_path_len": float(row["median_path_len"]),
            "primary_server": row["primary_server"],
            "underserved": bool(row["underserved"]),
        }
        for _, row in worst_df.iterrows()
    ]
    if worst:
        print(f"\n  Worst-served schools by median RTT (top 5 of {len(worst)}):")
        for w in worst[:5]:
            print(f"    {w['giga_id_school'][:8]}… AS{w['src_asn']} {w['src_city'][:18]:18s} "
                  f"RTT={w['median_rtt']:6.0f}ms loss={w['median_loss']:.3f} "
                  f"IXP={w['ixp_rate']:.0%} hops={w['median_path_len']:.0f}")

    # ── plots ─────────────────────────────────────────────────────
    plots = []

    # IP-vs-school distortion
    hist = cardinality["ips_per_school_hist"]
    fig1 = go.Figure(go.Bar(x=[str(k) for k in hist], y=list(hist.values()),
                            marker_color="#4C78A8"))
    fig1.update_layout(
        title=(f"Distinct IPs per School ({cfg.country_name}, {period_label}) — "
               f"{n_ips} IPs carry {n_seen} schools"),
        xaxis_title="Distinct client IPs used by one school",
        yaxis_title="Schools", height=420)
    plots.append(write_plotly_json(fig1, os.path.join(out_dir, "ips_per_school.json")))

    # Series are coloured and labelled by operator name; the ASN stays in hover.
    per_school["asn_number"] = per_school["src_asn"].map(
        lambda a: f"AS{int(a)}" if pd.notna(a) else "AS?")
    hover_common = ["asn_number", "giga_id_school", "src_city", "n_tests"]

    # Performance, school-keyed
    fig2 = px.scatter(
        per_school, x="median_rtt", y="median_throughput",
        color="asn_label", size="n_tests", opacity=0.65,
        labels={"median_rtt": "Median RTT (ms)",
                "median_throughput": "Median Throughput (Mbps)",
                "asn_label": "Operator"},
        title=f"Per-School RTT vs Throughput ({cfg.country_name}, {period_label})",
        hover_data=hover_common + ["n_ips", "median_loss"])
    fig2.update_layout(xaxis_type="log", height=500)
    plots.append(write_plotly_json(fig2, os.path.join(out_dir, "school_rtt_vs_throughput.json")))

    # Routing vs performance — the question only this corpus answers
    fig3 = px.scatter(
        per_school, x="ixp_rate", y="median_rtt",
        color="asn_label", size="n_tests", opacity=0.65,
        labels={"ixp_rate": "Fraction of tests crossing an IXP",
                "median_rtt": "Median RTT (ms)", "asn_label": "Operator"},
        title=f"Does IXP Crossing Track Latency? Per School ({cfg.country_name}, {period_label})",
        hover_data=hover_common + ["primary_ixp", "ixps", "median_path_len"])
    fig3.update_layout(yaxis_type="log", height=500)
    plots.append(write_plotly_json(fig3, os.path.join(out_dir, "school_ixp_vs_rtt.json")))

    # Path churn
    fig4 = px.scatter(
        per_school, x="n_tests", y="path_churn", color="asn_label",
        opacity=0.65,
        labels={"n_tests": "Attributed tests", "path_churn": "Distinct AS paths per test",
                "asn_label": "Operator"},
        title=f"Per-School Path Stability ({cfg.country_name}, {period_label})",
        hover_data=hover_common + ["n_distinct_paths", "median_path_len"])
    fig4.update_layout(xaxis_type="log", height=450)
    plots.append(write_plotly_json(fig4, os.path.join(out_dir, "school_path_churn.json")))

    # Which exchanges the country's school traffic actually crosses.
    if ixp_breakdown:
        top = ixp_breakdown[:15]
        fig5 = go.Figure(go.Bar(
            x=[e["n_schools"] for e in top],
            y=[e["ixp"] for e in top],
            orientation="h",
            marker_color="#4C78A8",
            customdata=[[e["n_tests"], e["frac_of_all_tests"]] for e in top],
            hovertemplate=("%{y}<br>%{x} schools<br>%{customdata[0]} tests "
                           "(%{customdata[1]:.1%} of attributed)<extra></extra>"),
        ))
        fig5.update_layout(
            title=(f"Exchanges Crossed by School Traffic "
                   f"({cfg.country_name}, {period_label})"),
            xaxis_title="Schools with at least one path through this IXP",
            yaxis_title="",
            yaxis={"autorange": "reversed"},
            height=max(320, 26 * len(top) + 140),
            margin={"l": 220},
        )
        plots.append(write_plotly_json(fig5, os.path.join(out_dir, "school_ixps.json")))

    for p in plots:
        print(f"  Wrote {p}")

    return {
        "n_traceroutes": n_tr,
        "n_matched": n_matched,
        "n_api_country_mismatch": n_api_other,
        "match_rate": float(n_matched / n_tr),
        "n_schools_seen": int(n_seen),
        "n_schools_registered": int(n_registered),
        "n_registry_measurements": int(len(registry)),
        "cardinality": cardinality,
        "per_school": per_school,
        "underserved": per_school[per_school["underserved"]].copy(),
        "n_underserved": n_underserved,
        "asn_spread": asn_spread,
        "ixp_breakdown": ixp_breakdown,
        "n_ixp_tests": n_ixp_tests,
        "n_distinct_ixps": len(ixp_breakdown),
        "correlations": corr,
        "variance_decomposition": variance,
        "worst_schools": worst,
        "loss_threshold": float(loss_thr),
        "rtt_threshold": float(rtt_thr),
        "min_tests": MIN_TESTS,
        "median_school_rtt": float(per_school["median_rtt"].median()),
        "mean_ixp_rate": float(per_school["ixp_rate"].mean()),
        "median_distinct_paths": float(per_school["n_distinct_paths"].median()),
    }


# ── cross-period temporal stability ───────────────────────────────────────

def run_multi_period(cfg: CaseStudyConfig, period_labels=None) -> dict:
    """Track the same schools across data periods.

    Only schools present in at least two periods contribute; the point is
    whether a given school's latency and routing hold still over time, which a
    single period cannot show.
    """
    from giga_traceroute.core import filter_school_measurements

    if not giga_api.available():
        return {}

    periods = cfg.data_periods
    if period_labels is not None:
        wanted = set(period_labels)
        periods = [p for p in cfg.data_periods if p.label in wanted]
    if len(periods) < 2:
        return {}

    frames = []
    for period in periods:
        registry = load_registry(cfg, period.label)
        if registry is None or registry.empty:
            continue
        df = cfg.load_period_data(period)
        school_ips = cfg.load_school_ips_for_period(period)
        schools = filter_school_measurements(df, school_ips)
        matched = attribute(schools, registry)
        if matched.empty:
            continue
        matched["crosses_ixp"] = matched["forward_updated_node_details"].apply(
            count_ixps) > 0
        g = matched.groupby("giga_id_school").agg(
            n_tests=("id", "count"),
            median_rtt=("ndt_rtt", "median"),
            median_throughput=("ndt_throughput", "median"),
            median_loss=("ndt_loss_rate", "median"),
            ixp_rate=("crosses_ixp", "mean"),
            n_ips=("client_ip", "nunique"),
        ).reset_index()
        g = g[g["n_tests"] >= MIN_TESTS]
        g["period"] = period.label
        frames.append(g)

    if len(frames) < 2:
        return {}

    panel = pd.concat(frames, ignore_index=True)
    counts = panel.groupby("giga_id_school")["period"].nunique()
    recurring = counts[counts >= 2].index
    panel = panel[panel["giga_id_school"].isin(recurring)].copy()
    if panel.empty:
        return {}

    print(f"\n=== School Study — temporal stability ===")
    print(f"  Schools tracked across >= 2 periods: {len(recurring)}")

    stab = panel.groupby("giga_id_school").agg(
        n_periods=("period", "nunique"),
        rtt_mean=("median_rtt", "mean"),
        rtt_std=("median_rtt", lambda x: x.std(ddof=0)),
        rtt_min=("median_rtt", "min"),
        rtt_max=("median_rtt", "max"),
        ixp_rate_mean=("ixp_rate", "mean"),
        ixp_rate_std=("ixp_rate", lambda x: x.std(ddof=0)),
    ).reset_index()
    # Coefficient of variation: dimensionless, so schools at different latency
    # scales are comparable.
    stab["rtt_cv"] = (stab["rtt_std"] / stab["rtt_mean"]).replace(
        [np.inf, -np.inf], np.nan)
    stab["rtt_swing"] = stab["rtt_max"] / stab["rtt_min"].replace(0, np.nan)

    median_cv = float(stab["rtt_cv"].median(skipna=True))
    n_volatile = int((stab["rtt_cv"] > 0.25).sum())
    print(f"  Median per-school RTT coefficient of variation: {median_cv:.2f}")
    print(f"  Schools with CV > 0.25 (unstable): {n_volatile} "
          f"({100*n_volatile/len(stab):.1f}%)")

    out_dir = cfg.plot_dir("all_periods", "school_study")
    order = [p.label for p in periods]
    fig = px.box(
        panel, x="period", y="median_rtt", category_orders={"period": order},
        labels={"period": "Period", "median_rtt": "School median RTT (ms)"},
        title=f"Per-School RTT Across Periods ({cfg.country_name}, "
              f"{len(recurring)} recurring schools)")
    fig.update_layout(yaxis_type="log", height=450)
    p1 = write_plotly_json(fig, os.path.join(out_dir, "school_rtt_by_period.json"))

    fig2 = px.histogram(
        stab.dropna(subset=["rtt_cv"]), x="rtt_cv", nbins=40,
        labels={"rtt_cv": "RTT coefficient of variation across periods"},
        title=f"Per-School Latency Stability ({cfg.country_name})")
    fig2.update_layout(yaxis_title="Schools", height=420)
    p2 = write_plotly_json(fig2, os.path.join(out_dir, "school_rtt_stability.json"))
    print(f"  Wrote {p1}\n  Wrote {p2}")

    return {
        "n_recurring_schools": int(len(recurring)),
        "periods": order,
        "panel": panel,
        "stability": stab,
        "median_rtt_cv": median_cv,
        "n_volatile": n_volatile,
        "frac_volatile": float(n_volatile / len(stab)) if len(stab) else 0.0,
    }
