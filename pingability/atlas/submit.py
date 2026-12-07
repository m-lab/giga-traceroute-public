"""Measurement creation — the only module in this package that spends credits.

Two independent gates, both of which must pass: the credit guard's verdict and
an explicit confirmation. Neither can be satisfied by default, so a stray
import or a mistyped CLI invocation cannot spend anything.

``poster`` is injectable so the gates are tested without an account.
"""

from __future__ import annotations

import json
import time
import urllib.request

import pandas as pd

from pingability.atlas import atlas_api, campaign as camp

API = atlas_api.API

#: Buffer added to a bounded recurring measurement's stop_time, past the
#: instant of its last priced run, so that run is not clipped by ordinary
#: Atlas scheduling jitter. Small relative to the 6-hour interval on
#: purpose -- big enough to absorb a late tick, nowhere near big enough to
#: invite an unpriced extra run.
STAGE2_PING_STOP_MARGIN_SECONDS = 300


class SubmissionRefused(RuntimeError):
    """Raised instead of spending when a gate is not satisfied."""


class SubmissionInterrupted(RuntimeError):
    """Raised when a submission stops partway through a campaign, after some
    measurements may already exist on Atlas and be spending credits.

    Neither gate was bypassed to get here -- this is the aftermath of a
    legitimate, properly-gated submission going wrong mid-loop: a network
    blip, an Atlas 5xx, a quota hiccup, or a response shaped unlike anything
    this module understands. Losing track of what was already created would
    mean losing the receipt on money that cannot be refunded, and inviting a
    caller to "just retry" would double-submit (and double-spend on)
    whatever already succeeded.

    ``created`` is a DataFrame with the same columns ``submit_campaign``
    returns on success, built from every definition that was confirmed
    created before the interruption -- so a caller can persist it and cancel
    what exists, instead of blindly retrying the whole campaign.
    """

    def __init__(self, message: str, created: pd.DataFrame):
        super().__init__(message)
        self.created = created


#: Traceroute protocol. ICMP cannot separate "filters ICMP echo" from
#: "dark" -- a host that drops echo also drops the final ICMP traceroute
#: probe, so it re-runs the ping test with extra steps. TCP detects the
#: destination by its RST or SYN-ACK and UDP by an ICMP port-unreachable,
#: so either can see a host that answers nothing on ICMP.
TRACEROUTE_PROTOCOL = "ICMP"
TRACEROUTE_TCP_PORT = 80


def _definition(kind: str, target_ip: str, description: str,
                traceroute_protocol: str | None = None) -> dict:
    # af follows the target address. Hardcoding 4 made every IPv6 target a
    # hard Atlas rejection, which aborted the entire submission at the
    # first one -- 2 measurements in, on a 500-measurement run.
    d = {"type": kind, "af": 6 if camp.is_ipv6(target_ip) else 4,
         "target": target_ip, "description": description}
    if kind == "ping":
        d["packets"] = 3
    else:
        proto = (traceroute_protocol or TRACEROUTE_PROTOCOL).upper()
        d["protocol"] = proto
        if proto == "TCP":
            # TCP traceroute needs a destination port; the destination is
            # identified by its RST or SYN-ACK rather than an echo reply.
            d["port"] = TRACEROUTE_TCP_PORT
    return d


def measurement_definitions(campaign: camp.Campaign, *,
                            kinds_override=None,
                            traceroute_protocol=None,
                            now: float | None = None) -> list[dict]:
    """One Atlas measurement per (target, arm, kind), each tagged with the arm
    and probe ids it was built from.

    The ``arm`` travels with the measurement because the analysis needs to map
    a result back to near-or-far, and the Atlas result payload does not carry
    it. Stage 1 is one-off; stage 2's repeated ping becomes an interval
    measurement.

    A recurring measurement is bounded with ``start_time``/``stop_time`` so it
    stops on its own after exactly ``STAGE2_PING_RUNS`` runs -- the number the
    credit model actually prices. Without a stop_time, Atlas keeps billing an
    interval measurement indefinitely: at the stage 2 ping's 1,200
    probe-target pairs/run and 3 credits/result that is 3,600 credits every 6
    hours, which clears the entire 12-run, 43,200-credit budget in 3 days and
    then keeps spending, unnoticed by the credit guard -- the guard only
    checks the *estimate* before submission, and the estimate is correct; the
    runaway happens after the gate, on Atlas's own schedule. ``start_time``
    and ``stop_time`` are RIPE Atlas *global* request fields (they sit beside
    ``definitions``/``probes``, not inside a definition), per the API's
    "Creating measurements" docs. ``now`` is injectable so callers -- tests
    included -- do not depend on wall-clock time.
    """
    start = int(time.time() if now is None else now)
    kinds = ["ping"] if campaign.stage == 1 else ["ping", "traceroute"]
    if kinds_override:
        kinds = list(kinds_override)
    out = []
    for a in campaign.assignments:
        for arm in ("near", "far"):
            ids = [p.probe_id for p in a.picks if p.arm == arm]
            if not ids:
                continue
            for kind in kinds:
                is_oneoff = campaign.stage == 1 or kind == "traceroute"
                body = {
                    "definitions": [_definition(
                        kind, a.target.ip,
                        f"giga-atlas s{campaign.stage} {arm} "
                        f"{a.target.country} {a.target.stratum}",
                        traceroute_protocol)],
                    "probes": [{"type": "probes", "requested": len(ids),
                                "value": ",".join(str(i) for i in ids)}],
                    "is_oneoff": is_oneoff,
                }
                if not is_oneoff:
                    interval = 6 * 3600
                    body["definitions"][0]["interval"] = interval
                    body["start_time"] = start
                    body["stop_time"] = (
                        start + (camp.STAGE2_PING_RUNS - 1) * interval
                        + STAGE2_PING_STOP_MARGIN_SECONDS)
                out.append({"payload": body, "arm": arm,
                            "probe_ids": ",".join(str(i) for i in ids)})
    return out


def _default_poster(key: str):
    def _post(payload: dict) -> dict:
        req = urllib.request.Request(
            f"{API}/measurements/",
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json",
                     "Authorization": f"Key {key}"},
            method="POST")
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read())
    return _post


#: RIPE Atlas refuses a create once the account already has this many
#: measurements running ("You are not permitted to run more than 100
#: concurrent measurements", HTTP 400 code 102). A 250-target stage 1 needs
#: 500 one-off measurements, so they have to go out in waves that wait for
#: the previous wave to finish rather than all at once.
ATLAS_CONCURRENT_LIMIT = 100


def running_count(key: str) -> int:
    """How many of this account's measurements are Scheduled or Ongoing.

    Status 1 is Scheduled, 2 is Ongoing; a finished one-off drops to 4
    (Stopped) and stops counting against the concurrency limit.
    """
    import json as _json
    import urllib.request as _u

    total = 0
    for status in (1, 2):
        req = _u.Request(
            f"{API}/measurements/my/?status={status}&page_size=1")
        req.add_header("Authorization", f"Key {key}")
        with _u.urlopen(req, timeout=60) as r:
            total += int(_json.loads(r.read()).get("count", 0))
    return total


def submit_campaign(campaign, verdict, client=None, confirm: bool = False,
                    poster=None, already_created=None, wait_for_slot=None,
                    batch_size: int = 40, checkpoint=None,
                    checkpoint_every: int = 10,
                    kinds_override=None,
                    traceroute_protocol=None) -> pd.DataFrame:
    """Create the measurements. Refuses unless BOTH gates pass:
    ``verdict.allowed`` and an explicit ``confirm=True``. ``client`` is
    accepted for interface symmetry with the rest of the package but is not
    consulted -- the live key only needs to be read once, by the default
    poster, when no injected ``poster`` is supplied.

    ``confirm`` is checked against the literal ``True``, not mere truthiness:
    this is the one gate standing between a typo and real money, and a
    truthy-but-wrong value (a non-empty string, a stray ``1`` out of some
    argument parser) must not be able to authorise a spend.
    """
    if not verdict.allowed:
        raise SubmissionRefused(f"credit guard refused: {verdict.reason}")
    if confirm is not True:
        raise SubmissionRefused(
            "submission requires explicit confirmation; re-run with --submit")
    if poster is None:
        key = atlas_api.load_key()
        if not key:
            raise SubmissionRefused("RIPE_ATLAS_KEY is not set")
        poster = _default_poster(key)

    # (target, arm, kind) already on Atlas from an earlier partial run.
    # Re-posting them would create duplicates AND spend again, so a resume
    # skips them rather than starting the campaign over.
    done = set(already_created or ())
    rows = []
    # Start "due for a check" so headroom is verified BEFORE the first
    # post, not only after a full batch. Without this a resume walks
    # straight into an account that is already at the limit.
    submitted_since_pause = batch_size
    for item in measurement_definitions(
            campaign, kinds_override=kinds_override,
            traceroute_protocol=traceroute_protocol):
        payload = item["payload"]
        definition = payload["definitions"][0]
        fingerprint = (definition["target"], item["arm"], definition["type"])
        if fingerprint in done:
            continue
        if wait_for_slot is not None and submitted_since_pause >= batch_size:
            # Wait for the account to drop below the concurrency limit
            # before starting the next wave.
            wait_for_slot(len(rows))
            submitted_since_pause = 0
        try:
            result = poster(payload)
        except Exception as exc:
            raise SubmissionInterrupted(
                f"poster raised after creating {len(rows)} measurement(s); "
                "they may already exist on Atlas and be spending credits -- "
                "see .created for what is known to exist, persist it, and "
                "do not blindly retry the whole campaign",
                pd.DataFrame(rows)) from exc
        if "measurements" not in result:
            # A response shaped unlike anything expected, for a request that
            # may have spent credits regardless -- silently treating this as
            # "zero measurements created" (result.get("measurements", []))
            # would record nothing and say nothing about a request that may
            # have paid. Raise, the same choice atlas_api.connected_probes
            # already makes for a probes response missing 'results'.
            raise SubmissionInterrupted(
                f"Atlas response had no 'measurements' key after creating "
                f"{len(rows)} measurement(s) already; this request's "
                "outcome cannot be confirmed from the response -- see "
                ".created for what is known to exist", pd.DataFrame(rows))
        submitted_since_pause += 1
        if checkpoint is not None and len(rows) % checkpoint_every == 0:
            checkpoint(list(rows))
        for mid in result["measurements"]:
            rows.append({
                "measurement_id": mid,
                "stage": campaign.stage,
                "kind": definition["type"],
                "arm": item["arm"],
                "probe_ids": item["probe_ids"],
                "target": definition["target"],
                "description": definition["description"],
            })
    if checkpoint is not None:
        checkpoint(list(rows))
    return pd.DataFrame(rows)
