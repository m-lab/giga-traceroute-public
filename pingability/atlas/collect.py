"""Fetches Atlas results and flattens them to one row per probe result.

'Responded' is defined to match what the pingable-proxy claims, so the two are
comparable: for ping, at least one reply; for traceroute, a hop whose address
equals the destination. Any reply proves the host answers — how *often* it
answers is a separate question the repeated stage-2 sampling addresses.
"""

from __future__ import annotations

from pathlib import Path

import json
import urllib.request

import pandas as pd

from pingability.atlas import atlas_api

COLUMNS = ["measurement_id", "probe_id", "target", "kind",
           "responded", "rtt_ms", "timestamp"]


def _base(raw: dict, kind: str) -> dict:
    """Extract required identity fields. Raises if any are missing."""
    if "msm_id" not in raw or "prb_id" not in raw or "dst_addr" not in raw or "timestamp" not in raw:
        raise atlas_api.MalformedResponseError(
            f"Result missing required fields: expected msm_id, prb_id, dst_addr, timestamp")
    if "result" not in raw:
        raise atlas_api.MalformedResponseError(
            f"Result missing required 'result' field")
    return {"measurement_id": raw["msm_id"], "probe_id": raw["prb_id"],
            "target": raw["dst_addr"], "kind": kind,
            "timestamp": raw["timestamp"]}


def parse_ping_result(raw: dict) -> dict:
    row = _base(raw, "ping")
    rtts = [r["rtt"] for r in raw["result"] if isinstance(r, dict)
            and "rtt" in r]
    row["responded"] = bool(rtts)
    row["rtt_ms"] = min(rtts) if rtts else None
    return row


def parse_traceroute_result(raw: dict) -> dict:
    row = _base(raw, "traceroute")
    dst = row["target"]
    reached, rtt = False, None
    for hop in raw["result"]:
        for probe in hop.get("result", []):
            if probe.get("from") == dst:
                reached = True
                rtt = probe.get("rtt") if rtt is None else rtt
    row["responded"] = reached
    row["rtt_ms"] = rtt
    return row


def default_fetcher(measurement_id: int) -> list[dict]:
    url = f"{atlas_api.API}/measurements/{measurement_id}/results/"
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.loads(r.read())


def collect_resumable(measurement_ids, out_path, fetcher=None,
                      flush_every: int = 50) -> pd.DataFrame:
    """Fetch results, appending to ``out_path`` as it goes.

    Long fetches get killed -- by a job timeout, a laptop sleeping -- and
    starting over wastes the whole pass. This skips measurement ids already
    present in the output and flushes periodically, so a kill costs at most
    ``flush_every`` fetches and a rerun resumes where it stopped.
    """
    out_path = Path(out_path)
    done, frames = set(), []
    if out_path.exists():
        prior = pd.read_parquet(out_path)
        done = set(prior["measurement_id"].unique())
        frames.append(prior)
    todo = [m for m in measurement_ids if m not in done]
    fetcher = fetcher or default_fetcher
    batch = []
    for i, mid in enumerate(todo, 1):
        try:
            for raw in fetcher(mid):
                kind = raw.get("type", "ping")
                batch.append(parse_traceroute_result(raw)
                             if kind == "traceroute"
                             else parse_ping_result(raw))
        except Exception:  # noqa: BLE001 -- one bad id must not lose the pass
            continue
        if i % flush_every == 0 and batch:
            frames.append(pd.DataFrame(batch, columns=COLUMNS))
            batch = []
            pd.concat(frames, ignore_index=True).to_parquet(out_path,
                                                            index=False)
    if batch:
        frames.append(pd.DataFrame(batch, columns=COLUMNS))
    result = (pd.concat(frames, ignore_index=True) if frames
              else pd.DataFrame(columns=COLUMNS))
    result.to_parquet(out_path, index=False)
    return result


def collect(measurement_ids, fetcher=None) -> pd.DataFrame:
    fetcher = fetcher or default_fetcher
    rows = []
    for mid in measurement_ids:
        for raw in fetcher(mid):
            kind = raw.get("type", "ping")
            rows.append(parse_traceroute_result(raw) if kind == "traceroute"
                        else parse_ping_result(raw))
    return pd.DataFrame(rows, columns=COLUMNS)
