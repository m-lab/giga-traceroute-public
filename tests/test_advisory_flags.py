import numpy as np

from giga_traceroute.analysis import advisory_flags as af


def _hop(cc, lat, lon, asn=None):
    # mimic a raw HERMES node dict as stored in forward_updated_node_details
    return {"cc": cc, "latitude": lat, "longitude": lon, "associated_asn": asn,
            "ttl": 1, "associated_org": None, "associated_peeringdb_name": None,
            "associated_ixp": None, "place": None, "metro": None, "addr": None,
            "rtts": None, "distance_to_destination_km": None,
            "cumulative_distance_km": None, "distance_rtt_check": None,
            "above_baseline_flag": None, "increasing_latency_flag": None}


def _row(src, dst, hops):
    # src/dst are (lat, lon); hops is a list of _hop dicts
    return {
        "src_lat": src[0], "src_lon": src[1],
        "dst_lat": dst[0], "dst_lon": dst[1],
        "forward_updated_node_details": hops,
    }


def test_detour_metrics_direct_path_ratio_near_one():
    # Nairobi school -> Nairobi server, one nearby hop
    row = _row((-1.29, 36.82), (-1.30, 36.90), [_hop("KE", -1.3, 36.85)])
    m = af.detour_metrics(row)
    assert m is not None
    assert m["ratio"] >= 1.0 and m["ratio"] < 1.5
    assert m["extra_km"] < 50


def test_detour_metrics_invalid_coords_returns_none():
    row = _row((0, 0), (-1.30, 36.90), [_hop("KE", -1.3, 36.85)])
    assert af.detour_metrics(row) is None


def test_unexpected_transit_detects_far_country():
    # Kenya -> Kenya but routed via London: London is a huge corridor excess
    row = _row((-1.29, 36.82), (-1.30, 36.90),
               [_hop("GB", 51.5, -0.12), _hop("KE", -1.3, 36.85)])
    gc = af.detour_metrics(row)["gc_km"]
    ut = af.unexpected_transit_countries(row, gc, "KE", "KE", corridor_excess_km=1000)
    assert ut == ["GB"]


def test_unexpected_transit_ignores_endpoint_and_near_countries():
    row = _row((-1.29, 36.82), (-1.30, 36.90), [_hop("KE", -1.3, 36.85)])
    gc = af.detour_metrics(row)["gc_km"]
    assert af.unexpected_transit_countries(row, gc, "KE", "KE", 1000) == []


import pandas as pd


def _schools(rows):
    # rows: list of dicts already carrying src/dst coords + hops + id + meta
    return pd.DataFrame(rows)


def _full_row(mid, src, dst, hops, src_cc="KE", dst_cc="KE", **extra):
    r = _row(src, dst, hops)
    r.update({"id": mid, "src_country": src_cc, "dst_country": dst_cc,
              "src_asn": 100, "src_asn_name": "ISP", "dst_site": "nbo01",
              "dst_city": "Nairobi", "ndt_rtt": 40.0})
    r.update(extra)
    return r


LONDON = (51.5, -0.12)
# src->dst ~80 km apart (> min_gc_km=50) so the measurement is considered,
# yet the London detour makes the path wildly circuitous.
NBO = (-1.30, 37.55)
NBO_SCHOOL = (-1.29, 36.82)


def test_extreme_transcontinental_detour_is_flagged():
    # Kenya school -> Kenya server routed via London and back: huge ρ + extra_km
    row = _full_row("m1", NBO_SCHOOL, NBO, [_hop("GB", *LONDON), _hop("KE", -1.3, 36.85)])
    flagged = af.flag_period(_schools([row]), af.DEFAULTS)
    assert len(flagged) == 1
    f = flagged[0]
    assert f["measurement_id"] == "m1"
    assert "extreme detour" in f["flag_reason"]
    assert f["detour_ratio"] > 4.0 and f["extra_km"] >= 1000
    assert f["unexpected_transit_countries"] == "GB"


def test_short_high_ratio_small_extra_not_flagged():
    # ρ is high but the absolute excursion is tiny -> must NOT flag
    row = _full_row("m2", (-1.290, 36.820), (-1.291, 36.821),
                    [_hop("KE", 0.5, 36.9)])  # a small local wiggle north
    flagged = af.flag_period(_schools([row]), af.DEFAULTS)
    assert flagged == []


def test_direct_longhaul_not_flagged():
    # Kenya -> Seoul, direct-ish: ρ near 1
    seoul = (37.46, 126.44)
    row = _full_row("m3", NBO_SCHOOL, seoul, [_hop("KE", -1.0, 37.0), _hop("KR", 37.0, 126.0)],
                    dst_cc="KR")
    flagged = af.flag_period(_schools([row]), af.DEFAULTS)
    assert flagged == []


def test_run_wraps_and_labels_period():
    row = _full_row("m1", NBO_SCHOOL, NBO, [_hop("GB", *LONDON), _hop("KE", -1.3, 36.85)])

    class Cfg:
        advisory = {}
    out = af.run(Cfg(), _schools([row]), "May 2026")
    assert out["n_flagged"] == 1
    assert out["flagged"][0]["period"] == "May 2026"


# A server ~240 km east of the school; direct paths hug it, a London detour
# blows the ratio up. dst_cc left as KE so GB reads as unexpected transit.
NEAR_SERVER = (-1.30, 39.0)


def _direct_near(mid):
    return _full_row(mid, NBO_SCHOOL, NEAR_SERVER, [_hop("KE", -1.3, 38.0)],
                     dst_cc="KE", dst_site="mba01")


def _tromboned_near(mid, dst_site="mba01"):
    return _full_row(mid, NBO_SCHOOL, NEAR_SERVER,
                     [_hop("GB", *LONDON), _hop("KE", -1.3, 38.9)],
                     dst_cc="KE", dst_site=dst_site)


def test_uniformly_tromboned_route_flags_none():
    # 10 identical circuitous paths to one server: the detour IS the norm for
    # this route, so no single measurement is an outlier -> flag none.
    rows = [_tromboned_near(f"u{i}", dst_site="los02") for i in range(10)]
    assert af.flag_period(_schools(rows), af.DEFAULTS) == []


def test_route_outlier_flags_only_the_anomaly():
    # 9 direct measurements to a server establish the baseline; the single
    # London-tromboned path is the outlier for that route.
    rows = [_direct_near(f"d{i}") for i in range(9)] + [_tromboned_near("bad")]
    flagged = af.flag_period(_schools(rows), af.DEFAULTS)
    assert len(flagged) == 1
    assert flagged[0]["measurement_id"] == "bad"
    assert "route-outlier" in flagged[0]["flag_reason"]
    assert "GB" in flagged[0]["unexpected_transit_countries"]


def test_write_csv_schema_and_rows(tmp_path):
    class Cfg:
        results_dir = str(tmp_path)
        file_prefix = "ke"
        advisory = {}
    all_results = {
        "May 2026": {"advisory_flags": {"flagged": [{
            "measurement_id": "m1", "period": "May 2026", "src_country": "KE",
            "src_asn": 100, "src_asn_name": "ISP", "dst_site": "nbo01",
            "dst_city": "Nairobi", "dst_country": "KE", "n_hops": 2,
            "gc_km": 10.0, "path_km": 90.0, "extra_km": 80.0, "detour_ratio": 9.0,
            "path_countries": "GB,KE", "path_asns": "AS1", "ndt_rtt_ms": 40.0,
            "unexpected_transit_countries": "GB", "flag_reason": "extreme detour ρ=9.0, +80 km",
        }]}},
        "transit_concentration": {"periods": {}},  # must be ignored
    }
    path = af.write_csv(Cfg(), all_results)
    assert path.endswith("ke_advisory_flags.csv")
    import csv
    with open(path) as fh:
        reader = csv.DictReader(fh)
        assert reader.fieldnames == af.CSV_COLUMNS
        rows = list(reader)
    assert len(rows) == 1 and rows[0]["measurement_id"] == "m1"


def test_write_csv_empty_writes_header_only(tmp_path):
    class Cfg:
        results_dir = str(tmp_path)
        file_prefix = "xx"
        advisory = {}
    all_results = {"May 2026": {"advisory_flags": {"flagged": []}}}
    path = af.write_csv(Cfg(), all_results)
    with open(path) as fh:
        lines = fh.read().splitlines()
    assert lines == [",".join(af.CSV_COLUMNS)]
