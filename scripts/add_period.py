"""Append a new monthly data period to every case study config.

Clones an existing ``data_periods`` entry as a text block — so
comments, ordering and per-country quirks like ``max_measurements`` survive —
and rewrites only label, parquet path and dates.

    python scripts/add_period.py --after "June 2026" --label "July 2026" \
        --start 2026-07-01 --end 2026-07-31 --slug july2026 [--dry-run]

``--before "February 2026"`` back-fills an older month ahead of that block.

Idempotent: a config that already has the target label is skipped.
"""
from __future__ import annotations

import argparse
import glob
import os
import re
import sys

import yaml


def find_block(lines, label):
    """(start, end) line indices of the ``- label: "<label>"`` list item."""
    start = None
    for i, ln in enumerate(lines):
        if re.match(rf'^(\s*)- label:\s*"{re.escape(label)}"\s*$', ln):
            start = i
            break
    if start is None:
        return None
    indent = len(lines[start]) - len(lines[start].lstrip())
    end = start + 1
    while end < len(lines):
        ln = lines[end]
        if ln.strip() == "":                       # blank line: look ahead
            nxt = next((l for l in lines[end + 1:] if l.strip()), "")
            if not nxt.startswith(" " * (indent + 1)):
                break
            end += 1
            continue
        cur = len(ln) - len(ln.lstrip())
        if cur <= indent and not ln.lstrip().startswith("#"):
            break
        end += 1
    return start, end


def insert_period(text: str, *, label: str, start: str, end: str, slug: str,
                  after: str | None = None, before: str | None = None) -> str | None:
    """Clone the ``after`` (or ``before``) period block as ``label``; return the text.

    ``after`` appends the clone right after that block and requires it to end
    up last (the monthly refresh). ``before`` inserts it just ahead of that
    block (back-filling older months). None if ``label`` already exists.
    Raises LookupError when the anchor block is missing.
    """
    if (after is None) == (before is None):
        raise ValueError("give exactly one of after= or before=")
    if f'- label: "{label}"' in text:
        return None
    anchor = after or before
    lines = text.splitlines(keepends=True)
    span = find_block(lines, anchor)
    if span is None:
        raise LookupError(f"no block labelled {anchor!r}")
    s, e = span
    block = lines[s:e]

    new = []
    for ln in block:
        ln = re.sub(r'(- label:\s*)".*"', rf'\g<1>"{label}"', ln)
        ln = re.sub(r'(parquet:\s*"[^"]*giga_[A-Z]{2}_)[^"]*(\.parquet")', rf'\g<1>{slug}\g<2>', ln)
        ln = re.sub(r'(date_start:\s*)"[^"]*"', rf'\g<1>"{start}"', ln)
        ln = re.sub(r'(date_end:\s*)"[^"]*"', rf'\g<1>"{end}"', ln)
        new.append(ln)
    if new and not new[-1].endswith("\n"):
        new[-1] += "\n"

    if after is not None:
        new = (["\n"] if block[-1].strip() else []) + new
        out = "".join(lines[:e] + new + lines[e:])
    else:
        if new[-1].strip():
            new = new + ["\n"]
        while len(new) > 1 and not new[-2].strip() and not new[-1].strip():
            new.pop()
        out = "".join(lines[:s] + new + lines[s:])

    # Parse-check before anyone writes it: a broken config breaks every run.
    parsed = yaml.safe_load(out)
    labels = [p["label"] for p in parsed["data_periods"]]
    if after is not None:
        assert labels[-1] == label, f"new period not last ({labels})"
    else:
        assert labels[labels.index(label) + 1] == before, f"not before {before} ({labels})"
    got = next(p for p in parsed["data_periods"] if p["label"] == label)
    want = f"giga_{parsed['country_code']}_{slug}.parquet"
    assert os.path.basename(got["parquet"]) == want, f"parquet {got['parquet']} != {want}"
    assert got["date_start"] == start
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    where = ap.add_mutually_exclusive_group(required=True)
    where.add_argument("--after", help='label of the block to clone and append after, e.g. "June 2026"')
    where.add_argument("--before", help='label of the block to clone and insert ahead of')
    ap.add_argument("--label", required=True, help='new label, e.g. "July 2026"')
    ap.add_argument("--start", required=True)
    ap.add_argument("--end", required=True)
    ap.add_argument("--slug", required=True, help="parquet filename slug, e.g. july2026")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    anchor = args.after or args.before

    changed = skipped = missing = 0
    for cfg in sorted(glob.glob("case_studies/*/config.yaml")):
        country = os.path.basename(os.path.dirname(cfg))
        if country == "_template":
            continue
        text = open(cfg).read()
        try:
            out = insert_period(text, label=args.label, start=args.start, end=args.end,
                                slug=args.slug, after=args.after, before=args.before)
        except LookupError:
            print(f"! {country:26s} no block labelled {anchor!r}")
            missing += 1
            continue
        if out is None:
            print(f"  {country:26s} already has {args.label}, skipping")
            skipped += 1
            continue
        if not args.dry_run:
            open(cfg, "w").write(out)
        print(f"  {country:26s} + {args.label}")
        changed += 1

    print(f"\n{changed} configs updated, {skipped} already had it, {missing} missing "
          f"the {anchor!r} block")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
