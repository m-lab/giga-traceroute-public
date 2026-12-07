"""Derive the labels and dates a monthly refresh needs.

``scripts/add_period.py`` takes ``--after`` (the previous month's label),
``--label``, ``--start``, ``--end`` and ``--slug``. The scheduled workflow knows
only which month it is refreshing, so it derives all five here — in one tested
place, because a December-to-January mistake would silently skip a month.
"""
from __future__ import annotations

import calendar
from dataclasses import dataclass


@dataclass(frozen=True)
class Period:
    """One monthly data period, in the forms the pipeline's tools expect."""

    label: str          # "July 2026"      — config data_periods label
    prev_label: str     # "June 2026"      — add_period.py --after
    start: str          # "2026-07-01"     — inclusive
    end: str            # "2026-07-31"     — inclusive
    slug: str           # "july2026"       — parquet filename slug
    yyyymm: str         # "202607"         — snapshot id prefix


def resolve_period(year: int, month: int) -> Period:
    """Build the :class:`Period` for ``year``/``month`` (1-12)."""
    if not 1 <= month <= 12:
        raise ValueError(f"month must be 1-12, got {month}")

    name = calendar.month_name[month]
    prev_year, prev_month = (year - 1, 12) if month == 1 else (year, month - 1)
    last_day = calendar.monthrange(year, month)[1]

    return Period(
        label=f"{name} {year}",
        prev_label=f"{calendar.month_name[prev_month]} {prev_year}",
        start=f"{year:04d}-{month:02d}-01",
        end=f"{year:04d}-{month:02d}-{last_day:02d}",
        slug=f"{name.lower()}{year}",
        yyyymm=f"{year:04d}{month:02d}",
    )
