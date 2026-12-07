"""
Interactive path explorer — a single self-contained HTML with a dropdown of
interesting (client IP -> destination server) pairs.  Selecting a pair shows,
for that specific measurement:

  * the geographic path on a map (ASN-colored, proximity-collapsed hops),
  * the logical AS-level path strip,
  * a full hop table (TTL / IP / rDNS / ASN / Org / IXP / Country / City / RTT),
  * a header with why the pair is interesting + RTT / throughput / loss.

Memory-safe: light columns are scanned to pick interesting measurements, then
the heavy hop detail is loaded only for those few rows.

Usage:
    python scripts/path_explorer.py case_studies/mongolia/config.yaml
    python scripts/path_explorer.py case_studies/mongolia/config.yaml --period "May 2026" --dns
"""

import os
import socket
import argparse
from collections import Counter

import db_dtypes  # noqa: F401  (registers 'dbdate' for parquet reads)
import pandas as pd
import pyarrow.parquet as pq
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from giga_traceroute.config import CaseStudyConfig
from giga_traceroute.plotting import write_plotly_json
from giga_traceroute.core import (
    iter_nodes, normalize_asn, normalize_str, normalize_ixp, haversine_km,
)
from giga_traceroute.analysis.path_maps import (
    get_asn_names, asn_color, collapse_nearby_hops, shorten_name,
    DEFAULT_COLOR, SERVER_HOSTING_ASNS,
)
from giga_traceroute.analysis.print_traceroute import rdns

MAX_VALID_RTT_MS = 5000          # above this = measurement error / sentinel
TRACES_PER_PAIR = 5              # geo_line, hop_markers, endpoints, logical, table
FEATURE_SCAN_CAP = 120000        # max school measurements to scan for IXP/geo features

LIGHT_COLS = [
    "id", "partition_date", "client_ip", "src_asn", "src_asn_name",
    "src_lat", "src_lon", "src_city",
    "dst_site", "dst_city", "dst_country", "dst_lat", "dst_lon",
    "ndt_rtt", "ndt_throughput", "ndt_loss_rate", "forward_distance",
]


# ── Feature scan + selection of interesting pairs ─────────────────────────

def scan_features(parquet, school_ips):
    """Stream the parquet in batches and derive lightweight per-measurement
    features (IXPs crossed, country path) without holding the heavy hop column.

    Returns (DataFrame, n_scanned). Capped at FEATURE_SCAN_CAP school rows so
    it stays bounded on large countries.
    """
    pf = pq.ParquetFile(parquet)
    rows, scanned = [], 0
    for batch in pf.iter_batches(
        batch_size=20000,
        columns=LIGHT_COLS + ["forward_updated_node_details"],
    ):
        df = batch.to_pandas()
        df = df[df["client_ip"].isin(school_ips)]
        for _, r in df.iterrows():
            ixps, ccs = set(), []
            for n in iter_nodes(r["forward_updated_node_details"]):
                if not isinstance(n, dict):
                    continue
                ix = normalize_ixp(n.get("associated_ixp"))
                if ix:
                    ixps.add(ix)
                cc = normalize_str(n.get("cc"))
                if cc:
                    cc = cc.upper()
                    if not ccs or ccs[-1] != cc:
                        ccs.append(cc)
            rows.append(dict(
                id=r["id"], client_ip=r["client_ip"], dst_site=r["dst_site"],
                src_asn=r["src_asn"], src_asn_name=r["src_asn_name"],
                ndt_rtt=r["ndt_rtt"], ndt_throughput=r["ndt_throughput"],
                ndt_loss_rate=r["ndt_loss_rate"],
                forward_distance=r["forward_distance"],
                ixps=ixps, n_countries=len(ccs), country_path=ccs,
            ))
        scanned += len(df)
        if scanned >= FEATURE_SCAN_CAP:
            break
    return pd.DataFrame(rows), scanned


def pick_interesting(f, site_city=None):
    """Return [(reason, id)] across geographic, IXP, and performance angles."""
    site_city = site_city or {}
    picks = []  # (reason, id)
    valid = f[f["forward_distance"].notna()].copy()
    valid = valid[(valid["ndt_rtt"].isna()) | (valid["ndt_rtt"] < MAX_VALID_RTT_MS)]
    working = valid[(valid["ndt_throughput"].notna()) & (valid["ndt_throughput"] > 1)]

    def top(frame, col, reason, ascending=False):
        ff = frame[frame[col].notna()]
        if not ff.empty:
            picks.append((reason, ff.sort_values(col, ascending=ascending).iloc[0]["id"]))

    def median_rep(frame, reason):
        if not frame.empty:
            s = frame.sort_values("ndt_rtt", na_position="last")
            picks.append((reason, s.iloc[len(s) // 2]["id"]))

    # ── Geographic interest ──
    top(valid, "forward_distance", "Longest geographic path")
    multi = valid[valid["n_countries"] >= 3]
    if not multi.empty:
        r = multi.sort_values("n_countries", ascending=False).iloc[0]
        median_rep(multi[multi["n_countries"] == r["n_countries"]],
                   f"Most countries crossed ({' → '.join(r['country_path'])})")

    # ── IXP crossings: one representative per top IXP ──
    ixp_rows = valid[valid["ixps"].apply(len) > 0]
    ixp_count = Counter()
    for s in ixp_rows["ixps"]:
        ixp_count.update(s)
    for ixp, _ in ixp_count.most_common(3):
        cand = ixp_rows[ixp_rows["ixps"].apply(lambda s: ixp in s)]
        median_rep(cand, f"Crosses {ixp}")

    # ── Performance extremes ──
    top(valid, "ndt_loss_rate", "Highest packet loss")
    top(working, "ndt_rtt", "Lowest RTT (working test)", ascending=True)
    top(valid, "ndt_throughput", "Highest throughput")

    # ── A typical path to each destination server ──
    site_counts = f["dst_site"].value_counts()
    for site in site_counts.index:
        if site_counts[site] < 10:
            continue
        sub = working[working["dst_site"] == site]
        if sub.empty:
            sub = valid[valid["dst_site"] == site]
        if sub.empty:
            continue
        city = site_city.get(site, "")
        median_rep(sub, f"Typical → {site}" + (f" ({city})" if city else ""))

    # Dedup by (client_ip, dst_site) and by id; keep first (strongest) reason.
    by_id = {r["id"]: r for _, r in f.iterrows()}
    seen_keys, seen_ids, out = set(), set(), []
    for reason, pid in picks:
        r = by_id[pid]
        key = (r["client_ip"], r["dst_site"])
        if key in seen_keys or pid in seen_ids:
            continue
        seen_keys.add(key)
        seen_ids.add(pid)
        out.append((reason, pid))
    return out


# ── Hop extraction ─────────────────────────────────────────────────────────

def hop_records(row, asn_names, resolve_dns):
    nodes = [n for n in iter_nodes(row.get("forward_updated_node_details"))
             if isinstance(n, dict)]
    nodes.sort(key=lambda n: n.get("ttl", 999))
    recs = []
    for n in nodes:
        asn = normalize_asn(n.get("associated_asn"))
        org = (normalize_str(n.get("associated_peeringdb_name"))
               or normalize_str(n.get("associated_org"))
               or (asn_names.get(asn, "") if asn else ""))
        place = normalize_str(n.get("place")) or ""
        city = place.split("-")[0] if place else ""
        rtt = n.get("rtts")
        addr = n.get("addr") or "*"
        lat, lon = n.get("latitude"), n.get("longitude")
        recs.append(dict(
            ttl=n.get("ttl"), addr=addr,
            rdns=(rdns(addr) if (resolve_dns and addr != "*") else ""),
            asn=asn, org=shorten_name(org, 24) if org else "",
            ixp=normalize_ixp(n.get("associated_ixp")) or "",
            cc=(normalize_str(n.get("cc")) or "").upper(), city=city,
            rtt=(rtt if (rtt is not None and rtt >= 0) else None),
            lat=lat, lon=lon,
        ))
    return recs


def geo_hops(recs):
    return [h for h in recs
            if h["lat"] is not None and h["lon"] is not None
            and not (h["lat"] == 0 and h["lon"] == 0)]


def _valid_coord(lat, lon):
    return (lat is not None and lon is not None
            and not (lat == 0 and lon == 0))


def build_trajectory(row, recs):
    """Ordered geo points: server -> geolocated hops (TTL order) -> school.

    The school (client) and M-Lab server endpoints come from the row's
    src_/dst_ lat-lon, so the path is anchored even when intermediate hops
    lack geolocation.
    """
    pts = []
    if _valid_coord(row.get("dst_lat"), row.get("dst_lon")):
        pts.append(dict(kind="server", lat=row["dst_lat"], lon=row["dst_lon"],
                        label=f"{normalize_str(row.get('dst_city')) or row['dst_site']} · server",
                        asn=None, rtt=None))
    for h in collapse_nearby_hops(geo_hops(recs), threshold_km=25):
        pts.append(dict(kind="hop", lat=h["lat"], lon=h["lon"],
                        label=h.get("city") or h.get("cc") or "?",
                        asn=h.get("asn"), rtt=h.get("rtt")))
    if _valid_coord(row.get("src_lat"), row.get("src_lon")):
        pts.append(dict(kind="client", lat=row["src_lat"], lon=row["src_lon"],
                        label=f"{normalize_str(row.get('src_city')) or 'School'} · school",
                        asn=None, rtt=None))
    return pts


# ── Figure assembly ──────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(description="Interactive path explorer")
    ap.add_argument("config")
    ap.add_argument("--period", default=None)
    ap.add_argument("--dns", action="store_true", help="Resolve rDNS per hop")
    args = ap.parse_args()

    cfg = CaseStudyConfig.from_yaml(args.config)
    period = next((p for p in cfg.data_periods if p.label == args.period),
                  cfg.data_periods[0])
    parquet = cfg.resolve_path(period.parquet)
    print(f"{cfg.country_name} — '{period.label}'  ({parquet})")

    school_ips = cfg.load_school_ips_for_period(period)
    feats, scanned = scan_features(parquet, school_ips)
    print(f"  scanned {scanned:,} school measurements for IXP/geo features")

    picks = pick_interesting(feats, cfg.site_to_city)
    ids = [pid for _, pid in picks]
    print(f"  selected {len(ids)} interesting pairs")

    heavy = pq.read_table(
        parquet, columns=LIGHT_COLS + ["forward_updated_node_details"],
        filters=[("id", "in", ids)],
    ).to_pandas()
    by_id = {r["id"]: r for _, r in heavy.iterrows()}

    if args.dns:
        socket.setdefaulttimeout(1.0)

    asn_names = get_asn_names(heavy)

    fig = make_subplots(
        rows=3, cols=1, row_heights=[0.46, 0.16, 0.38],
        specs=[[{"type": "scattergeo"}], [{"type": "xy"}], [{"type": "table"}]],
        subplot_titles=("Geographic path", "Logical AS path", "Traceroute hops"),
        vertical_spacing=0.07,
    )

    buttons = []
    pairs_meta = []
    for k, (reason, pid) in enumerate(picks):
        row = by_id.get(pid)
        if row is None:
            continue
        recs = hop_records(row, asn_names, args.dns)
        # Destination = the school (client_ip). Reached iff the last hop's
        # address is the client. If not reached, append a TTL-less row to
        # make the missing destination explicit.
        client_ip = str(row["client_ip"])
        reached = bool(recs) and str(recs[-1]["addr"]) == client_ip
        if reached:
            dest_idx = len(recs) - 1
        else:
            recs.append(dict(
                ttl=None, addr=client_ip,
                rdns=(rdns(client_ip) if args.dns else ""),
                asn=int(row["src_asn"]) if row.get("src_asn") is not None else None,
                org=shorten_name(normalize_str(row.get("src_asn_name")) or "", 24),
                ixp="", cc="", city=normalize_str(row.get("src_city")) or "",
                rtt=None, lat=None, lon=None,
            ))
            dest_idx = len(recs) - 1

        # Per-row display TTL, city tag, and fill color.
        ttl_disp, city_disp, row_fill = [], [], []
        for i, h in enumerate(recs):
            ttl_disp.append(h["ttl"] if h["ttl"] is not None else "—")
            c = h["city"]
            if i == dest_idx and reached:
                city_disp.append((c or client_ip) + "  ★ DESTINATION (reached)")
                row_fill.append("#e6f4ea")          # green
            elif i == dest_idx and not reached:
                city_disp.append((c or "") + "  ✗ DESTINATION NOT REACHED")
                row_fill.append("#fce8e6")          # red
            elif h["ixp"]:
                city_disp.append(c)
                row_fill.append("#fff4cc")          # amber = IXP hop
            else:
                city_disp.append(c)
                row_fill.append("white")

        vis = (k == 0)
        traj = build_trajectory(row, recs)
        hop_pts = [p for p in traj if p["kind"] == "hop"]
        end_pts = [p for p in traj if p["kind"] != "hop"]

        # 1) geo line: server -> hops -> school
        fig.add_trace(go.Scattergeo(
            lat=[p["lat"] for p in traj], lon=[p["lon"] for p in traj],
            mode="lines", line=dict(width=2, color="#1A73E8"),
            hoverinfo="skip", showlegend=False, visible=vis,
        ), row=1, col=1)
        # 2) hop city markers (ASN-colored) with always-on labels
        fig.add_trace(go.Scattergeo(
            lat=[p["lat"] for p in hop_pts], lon=[p["lon"] for p in hop_pts],
            mode="markers+text",
            marker=dict(size=9, color=[asn_color(p["asn"]) for p in hop_pts],
                        line=dict(width=1, color="white")),
            text=[p["label"] for p in hop_pts],
            textposition="top center", textfont=dict(size=9),
            hovertext=[(f"<b>{p['label']}</b><br>AS{p['asn']} "
                        f"({asn_names.get(p['asn'], '?')})"
                        + (f"<br>RTT: {p['rtt']:.1f} ms" if p["rtt"] else ""))
                       for p in hop_pts],
            hoverinfo="text", showlegend=False, visible=vis,
        ), row=1, col=1)
        # 3) endpoints: M-Lab server (red square) + school (green star)
        fig.add_trace(go.Scattergeo(
            lat=[p["lat"] for p in end_pts], lon=[p["lon"] for p in end_pts],
            mode="markers+text",
            marker=dict(
                size=14,
                color=["#D93025" if p["kind"] == "server" else "#188038"
                       for p in end_pts],
                symbol=["square" if p["kind"] == "server" else "star"
                        for p in end_pts],
                line=dict(width=1, color="white")),
            text=[p["label"] for p in end_pts],
            textposition="bottom center", textfont=dict(size=10),
            hovertext=[p["label"] for p in end_pts], hoverinfo="text",
            showlegend=False, visible=vis,
        ), row=1, col=1)
        # 3) logical AS strip
        fig.add_trace(go.Scatter(
            x=list(range(len(recs))), y=[0] * len(recs),
            mode="lines+markers+text",
            line=dict(color="#888", width=2),
            marker=dict(size=20, color=[asn_color(h["asn"]) for h in recs],
                        line=dict(width=1, color="white")),
            text=[(f"AS{h['asn']}" if h["asn"] else "*") for h in recs],
            textposition="bottom center", textfont=dict(size=9),
            hovertext=[f"TTL {h['ttl']}: {h['addr']}<br>AS{h['asn']} "
                       f"({h['org']})<br>{h['city']} {h['cc']}<br>"
                       f"{'IXP: ' + h['ixp'] if h['ixp'] else ''}" for h in recs],
            hoverinfo="text", showlegend=False, visible=vis,
        ), row=2, col=1)
        # 4) hop table
        fig.add_trace(go.Table(
            columnwidth=[28, 120, 150, 50, 130, 90, 50, 90, 55],
            header=dict(
                values=["TTL", "IP", "rDNS", "ASN", "Org", "IXP",
                        "CC", "City", "RTT(ms)"],
                fill_color="#1A73E8", font=dict(color="white", size=11),
                align="left"),
            cells=dict(
                values=[
                    ttl_disp,
                    [h["addr"] for h in recs],
                    [h["rdns"] for h in recs],
                    [f"AS{h['asn']}" if h["asn"] else "" for h in recs],
                    [h["org"] for h in recs],
                    [h["ixp"] for h in recs],
                    [h["cc"] for h in recs],
                    city_disp,
                    [f"{h['rtt']:.1f}" if h["rtt"] is not None else "" for h in recs],
                ],
                align="left", font=dict(size=10),
                fill_color=[row_fill] * 9,
                height=22),
            visible=vis,
        ), row=3, col=1)

        rtt = row.get("ndt_rtt")
        tput = row.get("ndt_throughput")
        loss = row.get("ndt_loss_rate")
        city = cfg.site_to_city.get(row["dst_site"], "")
        dst_lbl = f"{row['dst_site']}{(' (' + city + ')') if city else ''}"
        reach_txt = ("destination reached ✓" if reached
                     else "destination NOT reached ✗")
        title = (
            f"<b>{reason}</b><br><sub>"
            f"AS{int(row['src_asn'])} {row['client_ip']} → {dst_lbl}"
            f"  ·  RTT {rtt:.0f} ms · {tput:.1f} Mbps · loss {loss:.1%}"
            f"  ·  {reach_txt}  ·  {row['partition_date']}</sub>"
        )
        menu_label = f"{reason}  ({row['client_ip']} → {row['dst_site']})"
        pairs_meta.append((title, menu_label))

    n = len(pairs_meta)
    for k, (title, menu_label) in enumerate(pairs_meta):
        vismask = [False] * (n * TRACES_PER_PAIR)
        for j in range(TRACES_PER_PAIR):
            vismask[k * TRACES_PER_PAIR + j] = True
        buttons.append(dict(
            label=menu_label, method="update",
            args=[{"visible": vismask}, {"title.text": title}],
        ))

    vp = cfg.map_viewport or {}
    fig.update_geos(
        showcountries=True, countrycolor="rgb(204,204,204)",
        showland=True, landcolor="rgb(243,243,243)",
        showocean=True, oceancolor="rgb(210,230,250)",
        showlakes=True, lakecolor="rgb(180,210,250)",
        showframe=False, projection_type="orthographic",
        projection_rotation=dict(lat=vp.get("center_lat", 40),
                                 lon=vp.get("center_lon", 90)),
    )
    fig.update_xaxes(visible=False, row=2, col=1)
    fig.update_yaxes(visible=False, range=[-1, 1], row=2, col=1)
    fig.update_layout(
        title=dict(text=pairs_meta[0][0] if pairs_meta else "", x=0.5,
                   font=dict(size=14)),
        height=1080, margin=dict(l=10, r=10, t=140, b=10),
        updatemenus=[dict(
            buttons=buttons, direction="down", showactive=True,
            x=0.5, xanchor="center", y=1.16, yanchor="top",
            bgcolor="white", bordercolor="#1A73E8",
        )],
        annotations=list(fig.layout.annotations) + [dict(
            text="Pick an interesting pair ▾", x=0.5, xref="paper",
            y=1.19, yref="paper", showarrow=False, font=dict(size=11, color="#555"),
        )],
    )

    out_dir = cfg.plot_dir(period.label, "path_explorer")
    out_path = os.path.join(out_dir, "explorer.html")
    write_plotly_json(fig, out_path)
    print(f"\nWrote {out_path}  ({n} pairs)")


if __name__ == "__main__":
    main()
