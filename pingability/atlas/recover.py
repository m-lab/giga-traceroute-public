"""Rebuild a submission receipt from Atlas itself.

``submit_campaign`` holds its receipt in memory and writes it once, at the
end or on a handled interruption. A process killed outside that path (a
terminated background job, a machine sleeping) leaves the measurements
created and billing with no local record of them.

Recovery is possible because every measurement's ``description`` is tagged
at creation with stage, arm, country and stratum --
``giga-atlas s1 near KZ responsive`` -- so the account's own measurement
list carries everything the analysis needs except the probe ids, and those
come from the results, which carry ``prb_id`` alongside ``msm_id``.

    PYTHONPATH=. python -m pingability.atlas.recover
"""

from __future__ import annotations

import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

from pingability.atlas import atlas_api

#: Every description this package writes starts with this.
TAG = "giga-atlas s"


def _get(url: str, key: str) -> dict:
    req = urllib.request.Request(url)
    req.add_header("Authorization", f"Key {key}")
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def fetch_ours(key: str, stage: int = 1) -> pd.DataFrame:
    """Every measurement this package created, from the account listing."""
    url = (f"{atlas_api.API}/measurements/my/?page_size=500"
           "&fields=id,description,target,type,af,status,creation_time")
    rows = []
    while url:
        page = _get(url, key)
        for m in page.get("results", []):
            desc = m.get("description") or ""
            if not desc.startswith(f"{TAG}{stage} "):
                continue
            parts = desc.split()
            # giga-atlas s1 <arm> <country> <stratum>
            if len(parts) < 5:
                continue
            rows.append({
                "measurement_id": int(m["id"]),
                "stage": stage,
                "kind": m.get("type", "ping"),
                "arm": parts[2],
                "probe_ids": "",       # recovered from results instead
                "target": m.get("target"),
                "description": desc,
            })
        url = page.get("next")
    return pd.DataFrame(rows).drop_duplicates("measurement_id")


def main(argv=None) -> int:
    key = atlas_api.load_key()
    if not key:
        print("RIPE_ATLAS_KEY is not set", file=sys.stderr)
        return 1
    out = Path("output/atlas")
    out.mkdir(parents=True, exist_ok=True)
    path = out / "measurements_stage1.parquet"

    found = fetch_ours(key)
    if found.empty:
        print("no giga-atlas measurements found on the account",
              file=sys.stderr)
        return 2

    if path.exists():
        prior = pd.read_parquet(path)
        # Keep prior rows (they carry real probe_ids) and add anything the
        # account knows about that the local receipt missed.
        missing = found[~found.measurement_id.isin(prior.measurement_id)]
        merged = pd.concat([prior, missing], ignore_index=True)
        print(f"local receipt had {len(prior)}; account has {len(found)}; "
              f"recovered {len(missing)} orphaned measurement(s)")
    else:
        merged = found
        print(f"no local receipt; recovered {len(found)} measurement(s)")

    merged.to_parquet(path, index=False)
    by = merged.description.str.split()
    merged = merged.assign(cc=by.str[-2], stratum=by.str[-1])
    print(f"\nreceipt now holds {len(merged)} measurements, "
          f"{merged.target.nunique()} targets")
    print(merged.groupby(["cc", "stratum"]).target.nunique().to_string())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
