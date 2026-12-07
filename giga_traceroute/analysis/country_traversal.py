"""
Country traversal graph: the *order* in which countries are crossed.

`transit_countries` counts how often each country appears on a path, treating
the countries on a path as an unordered set. That cannot express conditional
structure — that country A is only ever reached *via* country B, which would
make B the real dependency and A a consequence of it.

This module models the path as an ordered sequence and builds a directed graph
over country codes, so it can answer:

  - which country-to-country transitions actually occur, and how often
  - for each transit country, which country traffic enters it *from*, and
    whether one predecessor dominates ("A is gated behind B")
  - which countries are unavoidable: every international path crosses them

Parameterized by a CaseStudyConfig -- no country-specific constants.
"""

import os
from collections import Counter, defaultdict

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from giga_traceroute.core import normalize_str
from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json
from giga_traceroute.analysis.transit_countries import extract_country_path


# A predecessor carrying at least this share of a country's paths is reported
# as that country's gateway.
GATEWAY_THRESHOLD = 0.8


# ---------------------------------------------------------------------------
# Pure helper functions (no config dependency)
# ---------------------------------------------------------------------------

def ordered_country_path(node_details, home_cc, dst_country=None):
    """Ordered country sequence for one measurement, read home -> server.

    The stored traceroute runs server -> client, so the geolocated country path
    is reversed here to read in the direction traffic leaves the school. The
    home country is forced to the front and the server country to the back so
    every sequence starts and ends in a known place; countries repeated later
    in the path are dropped, keeping each sequence a simple path.

    Returns [] when nothing was geolocated.
    """
    cp = extract_country_path(node_details)
    if not cp:
        return []

    home = home_cc.upper() if home_cc else None
    dstc = normalize_str(dst_country)
    dstc = dstc.upper() if dstc else None

    seq, seen = [], set()
    for cc in reversed(cp):
        if cc in seen:
            continue
        seen.add(cc)
        seq.append(cc)

    if home and (not seq or seq[0] != home):
        if home in seq:
            seq.remove(home)
        seq.insert(0, home)
    if dstc and (not seq or seq[-1] != dstc):
        if dstc in seq:
            seq.remove(dstc)
        seq.append(dstc)

    return seq


def build_transitions(sequences):
    """Count directed country-to-country transitions across many sequences.

    Returns a DataFrame [from_country, to_country, n_tests, fraction], where
    fraction is over the number of sequences supplied.
    """
    total = len(sequences)
    counter = Counter()
    for seq in sequences:
        for a, b in zip(seq, seq[1:]):
            counter[(a, b)] += 1

    rows = [
        {
            "from_country": a,
            "to_country": b,
            "n_tests": n,
            "fraction": n / total if total else 0.0,
        }
        for (a, b), n in counter.most_common()
    ]
    return pd.DataFrame(rows)


def compute_conditional_structure(sequences, home_cc):
    """For each country, how traffic enters it and what it is gated behind.

    For every country other than the home country, this records the number of
    paths that reach it, the distribution of the country immediately preceding
    it, and whether one predecessor accounts for at least GATEWAY_THRESHOLD of
    those paths (making that predecessor a gateway).

    Also records `always_via`: countries that appear *before* this one on every
    single path that reaches it. That is the strict reading of "A only ever
    appears if B is in the path first".

    Returns a DataFrame sorted by n_paths descending.
    """
    home = home_cc.upper() if home_cc else None

    n_paths = Counter()
    predecessors = defaultdict(Counter)
    # For each country, the intersection of the "countries seen before it" sets
    # across every path reaching it. Starts as None to distinguish "no path yet"
    # from "no common ancestor".
    common_ancestors = {}

    for seq in sequences:
        for i, cc in enumerate(seq):
            if cc == home:
                continue
            n_paths[cc] += 1
            if i > 0:
                predecessors[cc][seq[i - 1]] += 1
            before = set(seq[:i]) - {home}
            if cc in common_ancestors:
                common_ancestors[cc] &= before
            else:
                common_ancestors[cc] = set(before)

    rows = []
    for cc, n in n_paths.most_common():
        preds = predecessors[cc]
        top_pred, top_n = preds.most_common(1)[0] if preds else (None, 0)
        share = top_n / n if n else 0.0
        # Being entered from the home country is not a gate: it just means this
        # is a first-hop country, which is true of every path's first step and
        # says nothing about a foreign dependency.
        is_gated = bool(
            top_pred and top_pred != home and share >= GATEWAY_THRESHOLD
        )
        rows.append({
            "country": cc,
            "n_paths": n,
            "n_predecessors": len(preds),
            "top_predecessor": top_pred,
            "top_predecessor_share": share,
            "is_gated": is_gated,
            "is_first_hop": bool(top_pred == home),
            "always_via": sorted(common_ancestors.get(cc, set())),
        })
    return pd.DataFrame(rows)


def compute_unavoidable(sequences, home_cc):
    """Countries crossed by *every* sequence (excluding the home country).

    A country here is a hard chokepoint for this set of paths: there is no
    observed route to any measured server that avoids it.
    """
    home = home_cc.upper() if home_cc else None
    common = None
    for seq in sequences:
        s = set(seq) - {home}
        common = s if common is None else (common & s)
        if not common:
            break
    return sorted(common or [])


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def run(cfg: CaseStudyConfig, schools: pd.DataFrame, period_label: str) -> dict:
    """Run the country-traversal analysis for one data period.

    Returns a dict with keys:
      transitions        - DataFrame of directed country-to-country transitions
      conditional        - DataFrame of per-country entry structure
      unavoidable        - list of countries on every international path
      top_sequences      - DataFrame of the most common ordered country paths
      n_sequences        - how many international paths were usable
      n_international    - how many international measurements there were
    """
    out_dir = cfg.plot_dir(period_label, "country_traversal")
    home = cfg.country_code.upper()

    schools = schools.copy()
    schools["_dst_type"] = cfg.classify_dst(schools)
    foreign = schools[schools["_dst_type"] == "International"]

    print("=" * 70)
    print("COUNTRY TRAVERSAL GRAPH")
    print("(Ordered country paths, read school -> server)")
    print("=" * 70)
    print()

    if len(foreign) == 0:
        print("No international measurements; nothing to traverse.")
        return {
            "transitions": pd.DataFrame(),
            "conditional": pd.DataFrame(),
            "unavoidable": [],
            "top_sequences": pd.DataFrame(),
            "n_sequences": 0,
            "n_international": 0,
        }

    sequences = [
        seq for seq in (
            ordered_country_path(nd, home, dstc)
            for nd, dstc in zip(
                foreign["forward_updated_node_details"],
                foreign.get("dst_country", pd.Series([None] * len(foreign))),
            )
        )
        if len(seq) >= 2
    ]

    print(f"International measurements: {len(foreign):,}")
    print(f"  with a usable ordered country path: {len(sequences):,}")
    print()

    if not sequences:
        return {
            "transitions": pd.DataFrame(),
            "conditional": pd.DataFrame(),
            "unavoidable": [],
            "top_sequences": pd.DataFrame(),
            "n_sequences": 0,
            "n_international": len(foreign),
        }

    transitions = build_transitions(sequences)
    conditional = compute_conditional_structure(sequences, home)
    unavoidable = compute_unavoidable(sequences, home)

    seq_counts = Counter(" -> ".join(s) for s in sequences)
    top_sequences = pd.DataFrame(
        [
            {"sequence": s, "n_tests": n, "fraction": n / len(sequences)}
            for s, n in seq_counts.most_common(15)
        ]
    )

    # --- Report ---
    print("=== Most Common Ordered Country Paths (school -> server) ===")
    for _, row in top_sequences.iterrows():
        print(f"  {int(row['n_tests']):5d}  ({row['fraction']*100:5.1f}%)  {row['sequence']}")
    print()

    print("=== Country-to-Country Transitions ===")
    for _, row in transitions.head(20).iterrows():
        print(
            f"  {row['from_country']:>3s} -> {row['to_country']:<3s}  "
            f"{row['fraction']*100:5.1f}%  (n={int(row['n_tests'])})"
        )
    print()

    print("=== Conditional Structure: how each country is entered ===")
    for _, row in conditional.iterrows():
        gate = ""
        if row["is_gated"]:
            gate = f"  ** GATED behind {row['top_predecessor']}"
        elif row["is_first_hop"]:
            gate = "  (first hop out of the country)"
        via = row["always_via"]
        via_str = f"  [always via {', '.join(via)}]" if via else ""
        print(
            f"  {row['country']:>3s}: n={int(row['n_paths']):5d}  "
            f"entered from {int(row['n_predecessors'])} countr"
            f"{'y' if row['n_predecessors'] == 1 else 'ies'}, "
            f"top={row['top_predecessor']} ({row['top_predecessor_share']*100:.1f}%)"
            f"{gate}{via_str}"
        )
    print()

    if unavoidable:
        print(f"=== Unavoidable countries (on 100% of international paths) ===")
        print(f"  {', '.join(unavoidable)}")
    else:
        print("=== No country appears on every international path ===")
    print()

    # --- Plot: transition matrix heatmap ---
    if not transitions.empty:
        countries = sorted(
            set(transitions["from_country"]) | set(transitions["to_country"])
        )
        matrix = pd.DataFrame(0.0, index=countries, columns=countries)
        for _, row in transitions.iterrows():
            matrix.loc[row["from_country"], row["to_country"]] = row["fraction"]

        fig = px.imshow(
            matrix,
            labels=dict(x="To country", y="From country",
                        color="Fraction of intl paths"),
            x=countries,
            y=countries,
            color_continuous_scale="Blues",
            aspect="auto",
            title=f"Country Traversal Transitions "
                  f"({home} schools → foreign servers, {period_label})",
        )
        fig.update_xaxes(side="top")
        fname = f"country_transition_matrix_{period_label}.html"
        write_plotly_json(fig, os.path.join(out_dir, fname))
        print(f"Wrote {out_dir}/{fname}")

    # --- Plot: ordered-position Sankey (home -> 1st transit -> ... -> server) ---
    # Unlike the transit_countries Sankey, which collapses every transit country
    # into one middle column, this places a country at the hop position where it
    # was actually observed, so ordering is visible.
    link_counter = Counter()
    for seq in sequences:
        staged = [f"{cc} · {i}" for i, cc in enumerate(seq)]
        for a, b in zip(staged, staged[1:]):
            link_counter[(a, b)] += 1

    if link_counter:
        labels = []

        def _idx(lbl):
            if lbl not in labels:
                labels.append(lbl)
            return labels.index(lbl)

        sources, targets, values, link_labels = [], [], [], []
        for (src, dst), count in link_counter.most_common():
            sources.append(_idx(src))
            targets.append(_idx(dst))
            values.append(count)
            link_labels.append(f"{src} -> {dst}: {count}")

        display = [lbl.split(" · ")[0] for lbl in labels]
        stages = [int(lbl.split(" · ")[1]) for lbl in labels]
        max_stage = max(stages) or 1
        by_stage = defaultdict(list)
        for i, st in enumerate(stages):
            by_stage[st].append(i)
        node_x = [0.0] * len(labels)
        node_y = [0.0] * len(labels)
        for st, members in by_stage.items():
            x = 0.001 + (0.998 * st / max_stage)
            for rank, i in enumerate(members):
                node_x[i] = x
                node_y[i] = (rank + 1) / (len(members) + 1)

        node_colors = [
            "#1f3a5f" if st == 0 else ("#7a1f1f" if st == max_stage else "#c8a44d")
            for st in stages
        ]

        fig_sankey = go.Figure(
            go.Sankey(
                arrangement="snap",
                node=dict(label=display, color=node_colors, x=node_x, y=node_y,
                          pad=26, thickness=18),
                link=dict(source=sources, target=targets, value=values,
                          label=link_labels),
            )
        )
        fig_sankey.update_layout(
            title=f"Country Traversal Order ({home} schools → foreign servers, "
                  f"{period_label})"
                  f"<br><sub>each column is a position along the path, so a "
                  f"country appears where it is actually crossed</sub>",
            font_size=12,
            height=560,
        )
        fname = f"country_traversal_order_{period_label}.html"
        write_plotly_json(fig_sankey, os.path.join(out_dir, fname))
        print(f"Wrote {out_dir}/{fname}")

    return {
        "transitions": transitions,
        "conditional": conditional,
        "unavoidable": unavoidable,
        "top_sequences": top_sequences,
        "n_sequences": len(sequences),
        "n_international": len(foreign),
    }
