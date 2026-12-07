"""Tests for figure-caption lookup in the webapp catalog."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from webapp import catalog


class CaptionKeyTests(unittest.TestCase):
    def test_strips_extension(self):
        self.assertEqual(
            catalog.caption_key("school_performance", "school_rtt_by_asn.json", "May 2026"),
            "school_performance/school_rtt_by_asn",
        )

    def test_strips_trailing_period_label(self):
        self.assertEqual(
            catalog.caption_key("transit_countries",
                                "transit_country_sankey_May 2026.json", "May 2026"),
            "transit_countries/transit_country_sankey",
        )

    def test_strips_month_year_defensively_without_period_label(self):
        self.assertEqual(
            catalog.caption_key("transit_countries",
                                "transit_dependency_April 2026.html", None),
            "transit_countries/transit_dependency",
        )

    def test_strips_lowercase_underscore_period(self):
        # transit_concentration filenames use "_<month>_<year>" (lowercase,
        # underscores) — must collapse to one key across periods.
        for fn in ("transit_sankey_may_2026.json",
                   "transit_sankey_april_2026.json"):
            self.assertEqual(
                catalog.caption_key("transit_concentration", fn, "May 2026"),
                "transit_concentration/transit_sankey",
            )


class LoadCaptionsTests(unittest.TestCase):
    def test_loads_flat_map(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "c.yaml"
            p.write_text("a/b: 'hello'\n", encoding="utf-8")
            self.assertEqual(catalog.load_figure_captions(p), {"a/b": "hello"})

    def test_missing_file_returns_empty(self):
        self.assertEqual(catalog.load_figure_captions(Path("/no/such/file.yaml")), {})

    def test_malformed_returns_empty(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "c.yaml"
            p.write_text("[not, a, map]\n", encoding="utf-8")
            self.assertEqual(catalog.load_figure_captions(p), {})


class CaptionForTests(unittest.TestCase):
    def setUp(self):
        self._saved = catalog._CAPTIONS_CACHE
        catalog._CAPTIONS_CACHE = {"school_performance/school_rtt_by_asn": "read me"}

    def tearDown(self):
        catalog._CAPTIONS_CACHE = self._saved

    def test_hit(self):
        self.assertEqual(
            catalog.caption_for("school_performance", "school_rtt_by_asn.json", "May 2026"),
            "read me",
        )

    def test_miss(self):
        self.assertIsNone(
            catalog.caption_for("loss_analysis", "cdf_loss_rate.json", "May 2026"))


class SeedFileTests(unittest.TestCase):
    def test_real_seed_has_known_keys(self):
        caps = catalog.load_figure_captions()  # the real webapp/figure_captions.yaml
        # these must match caption_key() output for real figure filenames
        self.assertIn("school_performance/school_rtt_by_asn", caps)
        self.assertIn("ixp_crossing/ixp_crossing_by_server", caps)
        self.assertEqual(
            catalog.caption_key("ixp_crossing", "ixp_crossing_by_server.json", "May 2026"),
            "ixp_crossing/ixp_crossing_by_server",
        )
