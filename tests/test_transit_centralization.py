import pytest
import pandas as pd
from collections import Counter

from giga_traceroute.analysis import transit_concentration as tc
from giga_traceroute import report


def _hop(asn, cc, lat=1.0, lon=1.0):
    return {"associated_asn": asn, "cc": cc, "latitude": lat, "longitude": lon,
            "ttl": 1, "associated_org": None, "associated_peeringdb_name": None,
            "associated_ixp": None, "place": None, "metro": None, "addr": None,
            "rtts": None, "distance_to_destination_km": None,
            "cumulative_distance_km": None, "distance_rtt_check": None,
            "above_baseline_flag": None, "increasing_latency_flag": None}


# src ISP AS8193 (UZ) -> AS28910 UZ transit -> AS3216 VimpelCom (hop still in UZ,
# but RU-registered) -> AS38193 hop in PK (abroad) -> server AS396982
HOPS = [_hop(8193, "UZ"), _hop(28910, "UZ"), _hop(3216, "UZ"),
        _hop(38193, "PK"), _hop(396982, "US")]
ASN_CC = {8193: "UZ", 28910: "UZ", 3216: "RU", 38193: "PK", 396982: "US"}


def test_egress_first_is_first_transit_asn():
    e = tc.egress_asns(HOPS, 8193, 396982, {396982}, "UZ", ASN_CC)
    assert e["first"] == 28910  # AS8193=source, AS396982=server both excluded


def test_egress_out_of_country_is_first_hop_abroad():
    e = tc.egress_asns(HOPS, 8193, 396982, {396982}, "UZ", ASN_CC)
    assert e["out_of_country"] == 38193  # first hop with cc != UZ


def test_egress_foreign_asn_is_first_foreign_registered():
    e = tc.egress_asns(HOPS, 8193, 396982, {396982}, "UZ", ASN_CC)
    assert e["foreign_asn"] == 3216  # RU-registered, though its hop sits in UZ


def test_egress_none_when_no_qualifying_hop():
    hops = [_hop(8193, "UZ"), _hop(28910, "UZ"), _hop(396982, "US")]
    e = tc.egress_asns(hops, 8193, 396982, {396982}, "UZ", ASN_CC)
    assert e["first"] == 28910
    assert e["out_of_country"] is None   # no non-UZ hop before the server
    assert e["foreign_asn"] is None      # 28910 is UZ-registered; server excluded


class _FakeCfg:
    country_code = "UZ"
    server_hosting_asns = {396982}

    def classify_dst(self, df):
        return pd.Series(["International"] * len(df), index=df.index)


def _measure(mid, src_asn, hops):
    return {"id": mid, "src_asn": src_asn, "dst_asn": 396982,
            "dst_site": "icn02", "forward_updated_node_details": hops}


def test_analyze_period_egress_first_is_monopoly():
    rows = [_measure(i, 8193, HOPS) for i in range(20)]
    r = tc.analyze_period(_FakeCfg(), pd.DataFrame(rows), "May 2026",
                          asn_names={}, asn_countries=ASN_CC)
    assert r["egress"]["first"]["hhi"] > 0.99
    assert r["egress"]["first"]["top1_asn"] == 28910
    assert r["egress"]["out_of_country"]["top1_asn"] == 38193
    assert r["egress"]["foreign_asn"]["top1_asn"] == 3216
    assert r["chokepoint_coverage"] > 0.99
    assert "appearance_hhi" in r


def test_analyze_period_even_split_low_egress_hhi():
    rows = []
    for k, egress in enumerate([201, 202, 203, 204]):
        hops = [_hop(8193, "UZ"), _hop(egress, "UZ"), _hop(38193, "PK"), _hop(396982, "US")]
        for i in range(10):
            rows.append(_measure(f"{k}-{i}", 8193, hops))
    r = tc.analyze_period(_FakeCfg(), pd.DataFrame(rows), "May 2026", asn_names={},
                          asn_countries={**ASN_CC, 201: "UZ", 202: "UZ", 203: "UZ", 204: "UZ"})
    assert 0.2 < r["egress"]["first"]["hhi"] < 0.3


def test_report_section_leads_with_chokepoint_and_egress():
    tdf = pd.DataFrame([
        {"asn": 28910, "name": "Uzbektelekom", "country": "UZ", "n_tests": 995,
         "fraction": 0.995, "label": "AS28910 (Uzbektelekom, UZ)"},
    ])
    results = {"transit_concentration": {"periods": {"May 2026": {
        "period": "May 2026", "n_international": 1000, "transit_df": tdf,
        "transit_counter": {28910: 995}, "hhi": 0.27, "appearance_hhi": 0.27,
        "chokepoint_asn": 28910, "chokepoint_coverage": 0.995,
        "egress": {
            "first": {"hhi": 0.99, "top1_share": 0.995, "top1_asn": 28910, "n_defined": 1000, "n_none": 0},
            "out_of_country": {"hhi": 0.93, "top1_share": 0.96, "top1_asn": 38193, "n_defined": 990, "n_none": 10},
            "foreign_asn": {"hhi": 0.92, "top1_share": 0.95, "top1_asn": 3216, "n_defined": 985, "n_none": 15},
        },
        "top1_share": 0.995, "top3_share": 1.0, "per_src": {}, "sankey_links": Counter(),
    }}, "asn_names": {}}}

    class Cfg:
        pass
    md = report._transit_concentration(Cfg(), results)
    assert "## International Transit Concentration" in md
    assert "### May 2026" in md
    assert "99.5%" in md
    assert "AS28910" in md
    assert "$\\mathrm{HHI}" in md
    assert "0.99" in md
    assert "—" not in md


@pytest.mark.parametrize("module", ["transit_countries", "transit_concentration"])
def test_asn_lookup_survives_non_utf8_whois_response(monkeypatch, module):
    """whois.cymru.com can return AS names that are not UTF-8 (UZ, Nov 2026)."""
    import importlib
    tc = importlib.import_module(f"giga_traceroute.analysis.{module}")

    class FakeSocket:
        def __init__(self, *a): self.sent = False
        def settimeout(self, t): pass
        def connect(self, addr): pass
        def sendall(self, b): pass
        def close(self): pass
        def recv(self, n):
            if self.sent:
                return b""
            self.sent = True
            return (b"Bulk mode; whois.cymru.com\n"
                    b"8193    | UZ | ripencc  | 1999-01-01 | UZTELECOM-AS Uzbekistan\xf4n, UZ\n"
                    b"9009    | GB | ripencc  | 2005-01-01 | M247, GB\n")

    monkeypatch.setattr(tc.socket, "socket", FakeSocket)
    assert tc.lookup_asn_countries([8193, 9009]) == {8193: "UZ", 9009: "GB"}
