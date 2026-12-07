"""Compare the old country rule with GIGA's registry rule, before restating.

Both rules are evaluated on the same restated parquets and today's registry,
so the table isolates the rule change from registry back-fills since
publication (Jun–Sep filled 2026-10-02, UZ 2026-10-20, appended daily):

- old_rule: tests geolocated to the country, IPv4, IP listed for it
  (what the pipeline did before giga_traceroute/assign.py);
- new_rule: school tests in the country's restated file;
- gained_geo_elsewhere / gained_ipv6 / gained_unlisted_giga (Giga Meter
  tests from IPs GIGA has not listed): what the new rule adds, kept apart;
- lost_reassigned: old-rule tests now filed under another country because
  their IP is multi-listed; lost_ambiguous: dropped ties; lost_unassigned:
  dropped because GIGA lists the IP under a country with no case study
  (both from the sidecar, keyed by geolocated country);
- published: the "School measurements" figure in the current report.

Any old-rule test filed elsewhere *without* being multi-listed is a bug, and
the CLI exits 1 naming the country.

    python -m scripts.restate_compare --new-dir output/cache_restated
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

from giga_traceroute import assign, school_ips
from giga_traceroute.analysis.transit_countries import extract_transit_countries
from giga_traceroute.report import _table

COLUMNS = ["id", "client_ip", "src_country", "geo_country", "flag_geo_elsewhere",
           "flag_multi_listed", "ip_version"]


def _label(slug: str) -> str:
    m = re.fullmatch(r"([a-z]+)(\d{4})", slug)
    return f"{m.group(1).capitalize()} {m.group(2)}" if m else slug


def _published(results_root: Path | None, cc: str, slug: str) -> int | None:
    if results_root is None:
        return None
    hits = sorted(Path(results_root).glob(f"*/{cc.lower()}_analysis_results.md"))
    if not hits:
        return None
    header, label = None, _label(slug)
    for line in hits[0].read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0] == "Metric":
            header = cells
        elif header and cells and cells[0] == "School measurements":
            if label in header:
                return int(cells[header.index(label)].replace(",", ""))
            return None
    return None


def compare_month(new_dir: Path, slug: str, iso3_to_cc: dict[str, str],
                  registry_rows_by_iso3: dict[str, pd.DataFrame],
                  date_start: str, date_end: str,
                  results_root: Path | None = None) -> pd.DataFrame:
    """One row per country: the old rule vs the new one for this month."""
    new_dir = Path(new_dir)
    frames = []
    for cc in iso3_to_cc.values():
        p = assign.month_parquet(new_dir, cc, slug)
        if p.is_file():
            names = set(pq.read_schema(p).names)
            frames.append(pd.read_parquet(p, columns=[c for c in COLUMNS + ["client_name"]
                                                       if c in names]))
    rows = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=COLUMNS)
    if "client_name" not in rows.columns:
        rows["client_name"] = None
    giga = rows["client_name"].eq("giga-meter").fillna(False)
    rows["key"] = rows["client_ip"].map(school_ips.match_key)
    side = new_dir / f"giga_assign_{slug}.json"
    side_data = json.loads(side.read_text()) if side.is_file() else {}
    ambiguous = side_data.get("ambiguous", {})
    unassigned = side_data.get("unassigned_by_geo", {})

    out = []
    for iso3, cc in sorted(iso3_to_cc.items(), key=lambda kv: kv[1]):
        reg = registry_rows_by_iso3.get(iso3)
        sel = (school_ips.select(reg, date_start, date_end).ips
               if reg is not None and not reg.empty else set())
        v4 = {ip for ip in sel if ":" not in ip}
        old = rows[(rows["geo_country"] == cc) & rows["key"].isin(v4)]
        listed = rows["key"].isin(sel)
        # School test: registry IP OR giga-meter client (spec amendment 2026-11-09).
        new = rows[(rows["src_country"] == cc) & (listed | giga)]
        moved = old[old["src_country"] != cc]
        out.append({
            "cc": cc, "month": slug,
            "old_rule": len(old), "new_rule": len(new),
            "gained_geo_elsewhere": int((new["geo_country"] != cc).sum()),
            "gained_ipv6": int(((new["geo_country"] == cc) & (new["ip_version"] == 6)
                                & listed[new.index]).sum()),
            "gained_unlisted_giga": int((~listed[new.index]).sum()),
            "lost_reassigned": int(moved["flag_multi_listed"].sum()),
            "lost_unexplained": int((~moved["flag_multi_listed"].astype(bool)).sum()),
            "lost_ambiguous": int(ambiguous.get(cc, 0)),
            "lost_unassigned": int(unassigned.get(cc, 0)),
            "multi_listed": int(new["flag_multi_listed"].sum()),
            "published": _published(results_root, cc, slug),
        })
    return pd.DataFrame(out)


def unexplained_losses(table: pd.DataFrame) -> list[str]:
    """Countries with an old-rule test filed elsewhere for no registry reason."""
    return sorted(table.loc[table["lost_unexplained"] > 0, "cc"].unique())


def foreign_transit_share(df: pd.DataFrame, cc: str) -> float:
    """Share of tests whose path crosses at least one foreign transit country."""
    if df.empty:
        return float("nan")
    hit = df.apply(lambda r: bool(extract_transit_countries(
        r["forward_updated_node_details"], src_country=cc,
        dst_country=r.get("dst_country"))), axis=1)
    return float(hit.mean())


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--new-dir", type=Path, required=True)
    ap.add_argument("--months", nargs="*", help="slugs (default: every sidecar in --new-dir)")
    ap.add_argument("--results-root", type=Path, default=Path("output/results"))
    ap.add_argument("--out-dir", type=Path, default=Path("output/restatement"))
    ap.add_argument("--root", type=Path, default=Path("."))
    args = ap.parse_args(argv)

    iso3_to_cc = assign.configured_countries(args.root)
    reg = school_ips.load_all_rows(args.root)
    by_iso3 = {k: g[["ip_address", "month_start"]] for k, g in reg.groupby("iso3_code")}
    slugs = args.months or sorted(p.stem[len("giga_assign_"):]
                                  for p in args.new_dir.glob("giga_assign_*.json"))
    tables = []
    for slug in slugs:
        side = json.loads((args.new_dir / f"giga_assign_{slug}.json").read_text())
        tables.append(compare_month(args.new_dir, slug, iso3_to_cc, by_iso3,
                                    side["date_start"], side["date_end"],
                                    results_root=args.results_root))
    table = pd.concat(tables, ignore_index=True)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    table.to_csv(args.out_dir / "comparison.csv", index=False)

    md = ["# Restatement: old rule vs GIGA registry rule\n",
          _table(list(table.columns),
                 [["" if pd.isna(v) else (f"{v:,}" if isinstance(v, (int, float)) else str(v))
                   for v in row] for row in table.itertuples(index=False)]), ""]
    latest = slugs[-1]
    top = (table[table["month"] == latest]
           .nlargest(5, "gained_geo_elsewhere").query("gained_geo_elsewhere > 0"))
    latest_side = json.loads((args.new_dir / f"giga_assign_{latest}.json").read_text())
    if not top.empty:
        md.append(f"\n## Foreign-transit share, {_label(latest)}, with and without "
                  f"tests geolocated abroad\n")
        md.append("| cc | all school tests | without geolocated-abroad |\n|---|---|---|")
        for cc in top["cc"]:
            df = pd.read_parquet(assign.month_parquet(args.new_dir, cc, latest))
            sel = school_ips.select(by_iso3[next(k for k, v in iso3_to_cc.items() if v == cc)],
                                    latest_side["date_start"], latest_side["date_end"]).ips
            df = df[df["client_ip"].map(school_ips.match_key).isin(sel)]
            md.append(f"| {cc} | {foreign_transit_share(df, cc):.1%} | "
                      f"{foreign_transit_share(df[~df['flag_geo_elsewhere']], cc):.1%} |")
    (args.out_dir / "comparison.md").write_text("\n".join(md) + "\n")
    print(f"wrote {args.out_dir / 'comparison.csv'} and comparison.md "
          f"({len(table)} country-months)")

    bad = unexplained_losses(table)
    if bad:
        print(f"ERROR: unexplained losses in {', '.join(bad)}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
