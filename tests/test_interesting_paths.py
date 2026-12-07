"""Interesting-path selection (analysis) + viewer rendering (catalog)."""
import pandas as pd

from giga_traceroute.analysis import interesting_paths as ip
from webapp import catalog


def _node(ttl, cc, asn, org="Org", ixp=None, rtt=1.0, place=None, addr="1.2.3.4"):
    return {"ttl": ttl, "cc": cc, "associated_asn": asn, "associated_org": org,
            "associated_peeringdb_name": None, "associated_ixp": ixp,
            "rtts": rtt, "place": place, "addr": addr}


def test_hops_and_paths_dedupes_and_flags_changes():
    row = {"forward_updated_node_details": [
        _node(1, "KE", 100), _node(2, "KE", 100),
        _node(3, "GB", 200), _node(4, "GB", 200, ixp="LINX"),
    ]}
    hops, as_path, cc_path, ixps = ip._hops_and_paths(row)
    assert as_path == [100, 200]
    assert cc_path == ["KE", "GB"]
    assert ixps == ["LINX"]
    assert [h["change"] for h in hops] == ["", "", "as", "ixp"]


def test_pick_interesting_selects_extremes():
    df = pd.DataFrame({
        "id": ["a", "b", "c"],
        "src_asn": [1, 1, 2], "src_asn_name": ["X", "X", "Y"],
        "dst_site": ["s", "s", "s"],
        "ndt_rtt": [10.0, 20.0, 120.0],  # c: 120 ms is feasible for 9000 km
        "ndt_throughput": [5.0, 50.0, 1.0],
        "ndt_loss_rate": [0.0, 0.9, 0.1],
        "forward_distance": [100.0, 200.0, 9000.0],
    })
    picks = ip.pick_interesting(df, max_paths=5)
    reasons = " ".join(r for r, _ in picks)
    assert "Longest geographic path" in reasons
    assert picks[0][1] == "c"  # farthest feasible measurement first
    assert len(picks) <= 5


def test_hops_feasible_rejects_faster_than_light_hop():
    # A hop 8000 km out with only 5 ms RTT is impossible (needs >= ~53 ms).
    ok = [{"rtts": 1.0, "cumulative_distance_km": 10},
          {"rtts": 60.0, "cumulative_distance_km": 8000}]
    bad = [{"rtts": 1.0, "cumulative_distance_km": 10},
           {"rtts": 5.0, "cumulative_distance_km": 8000}]
    assert ip.hops_feasible(ok) is True
    assert ip.hops_feasible(bad) is False
    # hops missing distance or RTT can't be judged -> ignored, not rejected
    assert ip.hops_feasible([{"rtts": None, "cumulative_distance_km": 8000},
                             {"rtts": -1.0, "cumulative_distance_km": 8000}]) is True


def test_infeasible_latency_is_excluded():
    # 'farbad' claims 15000 km but only 20 ms — impossible; must be dropped so
    # the longest example is the shorter but feasible 'near'.
    df = pd.DataFrame({
        "id": ["near", "farbad"],
        "src_asn": [1, 1], "src_asn_name": ["X", "X"], "dst_site": ["s", "s"],
        "ndt_rtt": [80.0, 20.0],
        "ndt_throughput": [10.0, 10.0],
        "ndt_loss_rate": [0.0, 0.0],
        "forward_distance": [500.0, 15000.0],
    })
    picks = ip.pick_interesting(df, max_paths=5)
    ids = {i for _, i in picks}
    assert "farbad" not in ids
    assert any(r.startswith("Longest") and i == "near" for r, i in picks)


def test_render_escapes_and_builds_cards():
    paths = [{
        "reason": "Longest <geo> path", "id": "m1", "date": "2026-04-01",
        "src_asn": 100, "src_asn_name": "Net & Co", "dst_site": "nbo01",
        "dst_city": "Nairobi", "dst_country": "KE",
        "ndt_rtt_ms": 42.5, "ndt_throughput_mbps": 12.0, "ndt_loss_rate": 0.05,
        "distance_km": 24276.0, "as_path": [100, 200], "country_path": ["KE", "GB"],
        "ixps": ["KIXP_-_Nairobi"],
        "hops": [
            {"ttl": 1, "ip": "1.2.3.4", "asn": 100, "org": "A<b>", "ixp": "",
             "country": "KE", "city": "Nairobi", "rtt": 1.0, "change": ""},
            {"ttl": 2, "ip": "5.6.7.8", "asn": 200, "org": "B", "ixp": "KIXP_-_Nairobi",
             "country": "KE", "city": "Nairobi", "rtt": 3.0, "change": "ixp"},
        ],
    }]
    h = catalog._render_interesting_paths(paths)
    assert '<details class="ipath" open>' in h  # first card open
    assert "Longest &lt;geo&gt; path" in h       # reason escaped
    assert "Net &amp; Co" in h                    # asn name escaped
    assert "A&lt;b&gt;" in h                       # hop org escaped
    assert "24,276 km" in h and "loss 5.0%" in h
    assert 'class="ip-asn"' in h and "background:" in h  # ASN coloured
    # the specific IXP name is shown (tidied), not just an "IXP" tag
    assert "IXP &middot; KIXP - Nairobi" in h
    assert "KIXP - Nairobi" in h  # also in the summary IXP list


def test_path_record_carries_reach_signal():
    base = {"id": 1, "partition_date": "2026-03-01", "src_asn": 8193,
            "src_asn_name": "Uztelecom", "dst_site": "icn02", "dst_city": "Seoul",
            "dst_country": "KR", "dst_asn": 4766, "ndt_rtt": 210.0,
            "ndt_throughput": 10.0, "ndt_loss_rate": 0.0, "forward_distance": 4900.0,
            "forward_updated_node_details": []}
    assert ip.path_record("r", {**base, "is_reaching_dst_asn": False})["reached_dst"] is False
    assert ip.path_record("r", {**base, "is_reaching_dst_asn": True})["reached_dst"] is True
    assert ip.path_record("r", {**base, "is_reaching_dst_asn": None})["reached_dst"] is None
    assert ip.path_record("r", {**base, "is_reaching_dst_asn": False})["dst_asn"] == 4766


def _upath(reached):
    return [{
        "reason": "Highest RTT", "id": "m1", "date": "2026-03-01",
        "src_asn": 8193, "src_asn_name": "Uz", "dst_site": "icn02",
        "dst_city": "Seoul", "dst_country": "KR", "dst_asn": 4766,
        "reached_dst": reached,
        "ndt_rtt_ms": 210.0, "ndt_throughput_mbps": 10.0, "ndt_loss_rate": 0.0,
        "distance_km": 4900.0, "as_path": [8193, 1299], "country_path": ["UZ", "KR"],
        "ixps": [],
        "hops": [
            {"ttl": 1, "ip": "1.1.1.1", "asn": 8193, "org": "Uz", "ixp": "",
             "country": "UZ", "city": "Tashkent", "rtt": 1.0, "change": ""},
            {"ttl": 2, "ip": "*", "asn": None, "org": "", "ixp": "",
             "country": "", "city": "", "rtt": None, "change": ""},
        ],
    }]


def test_render_flags_unreached_paths():
    h = catalog._render_interesting_paths(_upath(False))
    assert "did not reach destination network (AS4766)" in h  # summary badge
    assert "trace ended before destination (AS4766)" in h     # terminal-hop marker


def test_render_reached_path_has_no_flag():
    h = catalog._render_interesting_paths(_upath(True))
    assert "did not reach" not in h
    # unknown (None) also makes no claim
    assert "did not reach" not in catalog._render_interesting_paths(_upath(None))


def test_missing_json_is_empty(tmp_path):
    assert catalog.interesting_paths(tmp_path, "nowhere", "xx") == {}
