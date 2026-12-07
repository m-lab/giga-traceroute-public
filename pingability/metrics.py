"""Pingability metrics: per-IP flags and the country-month roll-up.

Pure pandas over the IP-month grain produced by :mod:`pingability.query`.
No BigQuery, no plotly, no filesystem.

The metric is IP-keyed, and the population is every Giga Meter client IP in the
country — broader than the school registry (59.6% of IP-months match it). So
"fraction of schools" would be wrong twice over: the IP-to-school ratio across
this corpus ranges 0.92x to 11.6x with no consistent direction, and not every
measured IP is a registry school. The ``*_registry`` columns are the filtered
view.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

#: An IP counts as responsive in a month when at least half of its
#: reachability-known measurements answered. Agreed majority rule.
MAJORITY = 0.5

#: Fewer than this many measurements in the month makes the IP's own fraction
#: noisy. Such IPs are still counted, but the share of them is reported so a
#: thin country-month is visible rather than implied.
LOWVOL = 3

#: Columns expected from ``query.fetch_ip_month``.
IP_MONTH_COLUMNS = (
    "src_country", "month", "src",
    "n_meas", "n_ip_known", "n_reach_ip",
    "n_asn_known", "n_reach_asn", "n_nesting_violation",
    "src_lat", "src_lon", "src_city",
    "in_registry", "registry_snapshot_ips",
)

#: Emitted country-month table, in order. The ``*_registry`` columns restrict
#: to IPs the monthly school registry listed that month; the unsuffixed ones
#: cover every Giga Meter client IP measured in the country.
TABLE_COLUMNS = (
    # country_name is not decoration: Namibia's ISO-2 code is "NA", which
    # pandas.read_csv reads as a missing value, so the code alone can vanish on
    # a naive read of the CSV.
    "country", "country_name", "month", "n_ips_measured",
    "n_ips_known_ip", "n_ips_responsive_ip", "frac_ip",
    "n_ips_known_asn", "n_ips_responsive_asn", "frac_asn",
    "frac_ip_measurement_level", "frac_asn_measurement_level",
    "n_ips_registry", "frac_ip_registry", "frac_asn_registry",
    "registry_snapshot_ips",
    "n_meas", "n_ips_lowvol", "geo_coverage", "nesting_violations",
)

#: The two granularities, and the IP-month columns each is computed from.
METRICS = {
    "reach_dest": {
        "known": "n_ip_known", "reach": "n_reach_ip",
        "frac": "frac_ip", "responsive": "responsive_ip", "known_flag": "known_ip",
        "label": "client IP answered", "granularity": "IP",
    },
    "is_reaching_dst_asn": {
        "known": "n_asn_known", "reach": "n_reach_asn",
        "frac": "frac_asn", "responsive": "responsive_asn", "known_flag": "known_asn",
        "label": "client ASN reached", "granularity": "ASN",
    },
}


def _safe_ratio(num, den):
    """num/den, NaN where den == 0 — an unknown is not a zero."""
    num = pd.to_numeric(num, errors="coerce")
    den = pd.to_numeric(den, errors="coerce")
    return np.where(den > 0, num / den.where(den > 0), np.nan)


def add_ip_flags(ip_month: pd.DataFrame, *, majority: float = MAJORITY,
                 lowvol: int = LOWVOL) -> pd.DataFrame:
    """Add per-IP fractions and responsive/known/lowvol flags.

    An IP whose reachability column was always NULL gets ``frac = NaN`` and
    ``responsive = False`` but ``known = False``, so it leaves the denominator
    instead of being counted as a failure.
    """
    out = ip_month.copy()
    for spec in METRICS.values():
        frac = _safe_ratio(out[spec["reach"]], out[spec["known"]])
        out[spec["frac"]] = frac
        out[spec["known_flag"]] = pd.to_numeric(
            out[spec["known"]], errors="coerce").fillna(0) > 0
        out[spec["responsive"]] = pd.Series(frac, index=out.index).ge(majority).fillna(False)
    out["lowvol"] = pd.to_numeric(out["n_meas"], errors="coerce").fillna(0) < lowvol
    out["has_geo"] = out["src_lat"].notna() & out["src_lon"].notna()
    return out


def country_month_table(ip_month: pd.DataFrame, *, majority: float = MAJORITY,
                        lowvol: int = LOWVOL,
                        country_names: dict | None = None) -> pd.DataFrame:
    """Roll IP-month rows up to one row per country-month.

    Two fractions are emitted per granularity:

    * ``frac_*`` — responsive IPs over reachability-known IPs (the majority
      rule applied per IP, then averaged over IPs)
    * ``frac_*_measurement_level`` — responsive measurements over known
      measurements, pooled

    They diverge when a few high-volume IPs dominate a country-month. Reporting
    only one of them invites a Simpson's-paradox reading, so both travel
    together.
    """
    if ip_month.empty:
        return pd.DataFrame(columns=list(TABLE_COLUMNS))

    flagged = add_ip_flags(ip_month, majority=majority, lowvol=lowvol)
    rows = []
    for (country, month), grp in flagged.groupby(["src_country", "month"], sort=True):
        ip_spec = METRICS["reach_dest"]
        asn_spec = METRICS["is_reaching_dst_asn"]
        row = {
            "country": country,
            "country_name": (country_names or {}).get(country, country),
            "month": pd.Timestamp(month).strftime("%Y-%m"),
            "n_ips_measured": int(len(grp)),
            "n_ips_known_ip": int(grp[ip_spec["known_flag"]].sum()),
            "n_ips_responsive_ip": int(grp[ip_spec["responsive"]].sum()),
            "n_ips_known_asn": int(grp[asn_spec["known_flag"]].sum()),
            "n_ips_responsive_asn": int(grp[asn_spec["responsive"]].sum()),
            "n_meas": int(grp["n_meas"].sum()),
            "n_ips_lowvol": int(grp["lowvol"].sum()),
            "geo_coverage": float(grp["has_geo"].mean()),
            "nesting_violations": int(grp["n_nesting_violation"].sum()),
        }
        row["frac_ip"] = _scalar_ratio(row["n_ips_responsive_ip"], row["n_ips_known_ip"])
        row["frac_asn"] = _scalar_ratio(row["n_ips_responsive_asn"], row["n_ips_known_asn"])
        row["frac_ip_measurement_level"] = _scalar_ratio(
            grp[ip_spec["reach"]].sum(), grp[ip_spec["known"]].sum())
        row["frac_asn_measurement_level"] = _scalar_ratio(
            grp[asn_spec["reach"]].sum(), grp[asn_spec["known"]].sum())
        row.update(_registry_columns(grp, ip_spec, asn_spec))
        rows.append(row)

    table = pd.DataFrame(rows)
    return table[list(TABLE_COLUMNS)].sort_values(["country", "month"]).reset_index(drop=True)


def _scalar_ratio(num, den):
    return float(num) / float(den) if den else float("nan")


def _registry_columns(grp: pd.DataFrame, ip_spec: dict, asn_spec: dict) -> dict:
    """Fractions restricted to IPs the school registry listed that month.

    Where the month has no registry snapshot at all, the fractions are NaN
    rather than 0 — the registry stops at 2026-05, and reporting 0% there would
    invent a collapse in responsiveness that the data does not show.
    """
    snapshot = int(pd.to_numeric(
        grp.get("registry_snapshot_ips", 0), errors="coerce").fillna(0).max())
    reg = grp[grp["in_registry"].fillna(False).astype(bool)] \
        if "in_registry" in grp else grp.iloc[0:0]

    out = {"registry_snapshot_ips": snapshot, "n_ips_registry": int(len(reg))}
    if snapshot == 0 or reg.empty:
        out["frac_ip_registry"] = float("nan")
        out["frac_asn_registry"] = float("nan")
        return out
    for spec, name in [(ip_spec, "frac_ip_registry"), (asn_spec, "frac_asn_registry")]:
        known = reg[reg[spec["known_flag"]]]
        out[name] = _scalar_ratio(int(known[spec["responsive"]].sum()), len(known))
    return out


def location_summary(ip_flags: pd.DataFrame, metric: str) -> pd.DataFrame:
    """Collapse IP-month rows to one row per distinct coordinate.

    HERMES geolocates at city level, so many IPs share an identical fix: in
    August 2026, 137,734 school IPs sat at 1,514 distinct coordinates, and
    Kenya's 18,328 IPs at 32 of them. Drawing a marker per IP stacks ~570
    markers on one point — it claims spatial precision that does not exist, and
    it produced a 49 MB page.

    Returns ``src_lat, src_lon, src_city, n_ips, n_responsive, frac, n_meas``,
    where ``n_ips`` counts only IPs whose reachability was known.
    """
    if metric not in METRICS:
        raise ValueError(f"unknown metric {metric!r}; expected one of {sorted(METRICS)}")
    spec = METRICS[metric]

    df = ip_flags[ip_flags["src_lat"].notna() & ip_flags["src_lon"].notna()]
    df = df[df[spec["known_flag"]]]
    if df.empty:
        return pd.DataFrame(columns=["src_lat", "src_lon", "src_city", "n_ips",
                                     "n_responsive", "frac", "n_meas"])

    grouped = df.groupby(["src_lat", "src_lon"], dropna=True, sort=False)
    out = grouped.agg(
        src_city=("src_city", lambda s: s.dropna().mode().iat[0]
                  if len(s.dropna().mode()) else "unknown location"),
        n_ips=("src", "size"),
        n_responsive=(spec["responsive"], "sum"),
        n_meas=("n_meas", "sum"),
    ).reset_index()
    out["n_responsive"] = out["n_responsive"].astype(int)
    out["frac"] = out["n_responsive"] / out["n_ips"]
    return out


def latest_month(ip_month: pd.DataFrame) -> pd.Timestamp | None:
    """The most recent month present. Callers decide whether it is complete."""
    if ip_month.empty:
        return None
    return pd.to_datetime(ip_month["month"]).max()


def complete_months(ip_month: pd.DataFrame) -> list[pd.Timestamp]:
    """Months present, oldest first, dropping the newest.

    The table's newest month is partial by construction (it is still being
    written), and the oldest is partial too — coverage starts 2025-07-25. Only
    the newest is dropped here; the oldest is left in and flagged by its own
    ``n_meas``, because dropping data on a guess is worse than showing it.
    """
    if ip_month.empty:
        return []
    months = sorted(pd.to_datetime(ip_month["month"]).unique())
    return [pd.Timestamp(m) for m in months[:-1]] or [pd.Timestamp(months[0])]
