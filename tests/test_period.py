"""Tests for monthly period derivation."""

import unittest

from giga_traceroute.period import Period, resolve_period


class ResolvePeriodTests(unittest.TestCase):
    def test_mid_year_month(self):
        p = resolve_period(2026, 7)
        self.assertEqual(p.label, "July 2026")
        self.assertEqual(p.prev_label, "June 2026")
        self.assertEqual(p.start, "2026-07-01")
        self.assertEqual(p.end, "2026-07-31")
        self.assertEqual(p.slug, "july2026")
        self.assertEqual(p.yyyymm, "202607")

    def test_january_looks_back_to_previous_december(self):
        p = resolve_period(2026, 1)
        self.assertEqual(p.label, "January 2026")
        self.assertEqual(p.prev_label, "December 2025")
        self.assertEqual(p.start, "2026-01-01")
        self.assertEqual(p.end, "2026-01-31")

    def test_february_end_in_a_common_year(self):
        self.assertEqual(resolve_period(2026, 2).end, "2026-02-28")

    def test_february_end_in_a_leap_year(self):
        self.assertEqual(resolve_period(2028, 2).end, "2028-02-29")

    def test_thirty_day_month(self):
        self.assertEqual(resolve_period(2026, 9).end, "2026-09-30")

    def test_slug_is_lowercase_month_and_year(self):
        self.assertEqual(resolve_period(2026, 12).slug, "december2026")

    def test_rejects_month_out_of_range(self):
        for bad in (0, 13, -1):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                resolve_period(2026, bad)

    def test_period_is_frozen(self):
        p = resolve_period(2026, 7)
        with self.assertRaises(Exception):
            p.label = "nope"          # type: ignore[misc]

    def test_is_a_period_instance(self):
        self.assertIsInstance(resolve_period(2026, 7), Period)
