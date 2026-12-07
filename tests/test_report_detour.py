"""Tests for the detour-ratio narration in the path-quality report section.

The detour ratio is path distance over great-circle distance, so its
distribution is heavy-tailed: a handful of paths with a tiny great-circle
denominator drag the mean far above anything typical. Kenya, August 2026, is
the case that exposed this — mean 384.44 against a median of 1.00, narrated as
"school traffic travels roughly 384.4x the great-circle distance" when the
typical route is direct.
"""

import unittest
from unittest.mock import MagicMock

from giga_traceroute.report import _path_quality


def _results(mean, median):
    return {
        "August 2026": {
            "path_quality": {
                "detour_ratio": {
                    "overall_mean": mean,
                    "overall_median": median,
                    "by_server": None,
                }
            }
        }
    }


class DetourNarrationTests(unittest.TestCase):
    # Kenya's real figures.
    SKEWED = (384.44, 1.00)
    # Fiji's real figures: a genuinely tight distribution.
    TIGHT = (2.56, 2.59)

    def test_narrates_the_median(self):
        out = _path_quality(MagicMock(), _results(*self.SKEWED))
        self.assertIn("median detour ratio $\\rho = 1.00$", out)

    def test_does_not_claim_the_mean_as_the_typical_multiple(self):
        out = _path_quality(MagicMock(), _results(*self.SKEWED))
        self.assertNotIn("384.4$\\times$", out)

    def test_direct_routing_is_not_called_circuitous(self):
        out = _path_quality(MagicMock(), _results(*self.SKEWED))
        self.assertNotIn("circuitousness", out)

    def test_surfaces_the_skew_when_mean_far_exceeds_median(self):
        out = _path_quality(MagicMock(), _results(*self.SKEWED))
        self.assertIn("far above the median", out)

    def test_tight_distribution_narrates_the_median_and_is_not_flagged(self):
        out = _path_quality(MagicMock(), _results(*self.TIGHT))
        self.assertIn("median detour ratio $\\rho = 2.59$", out)
        self.assertNotIn("far above the median", out)

    def test_both_statistics_remain_in_the_table(self):
        out = _path_quality(MagicMock(), _results(*self.SKEWED))
        self.assertIn("mean=384.44, median=1.00", out)

    def test_missing_median_does_not_crash(self):
        r = _results(2.5, None)
        out = _path_quality(MagicMock(), r)
        self.assertIsInstance(out, str)
