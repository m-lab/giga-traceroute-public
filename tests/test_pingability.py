"""Tests for the school-IP pingability pipeline.

The dedupe and IP-month aggregation happen in BigQuery (the table is 8M rows,
so it cannot be done client-side). Those are guarded here by asserting the
*facts* about the generated SQL that are easy to regress and expensive to catch
later — the dedupe key, the month expression, and the absence of a
``partition_date`` filter — plus a post-fetch uniqueness invariant.

Everything downstream of the IP-month grain is pure pandas and is tested
directly.
"""

import os
import re
import unittest

import pandas as pd

REPO_ROOT = __import__('pathlib').Path(__file__).resolve().parent.parent

from pingability import emit, maps, metrics, query


def ip_month(**over):
    """One IP-month row with sane defaults; override what a test cares about."""
    row = {
        "src_country": "KE", "month": pd.Timestamp("2026-08-01"),
        "src": "1.2.3.4", "n_meas": 10,
        "n_ip_known": 10, "n_reach_ip": 10,
        "n_asn_known": 10, "n_reach_asn": 10,
        "n_nesting_violation": 0,
        "src_lat": -1.28, "src_lon": 36.82, "src_city": "Nairobi",
        "in_registry": True, "registry_snapshot_ips": 52000,
    }
    row.update(over)
    return row


def frame(*rows):
    return pd.DataFrame(list(rows), columns=list(ip_month()))


# ---------------------------------------------------------------- SQL guards

class QuerySqlTests(unittest.TestCase):
    def setUp(self):
        self.sql = query.build_query(["KE", "MN"])

    def test_dedupe_key_is_id_src_month(self):
        """(id, src, month) — NOT core.py's (id, partition_date, src_asn,
        src_city). 49,009 ids repeat and 16,936 carry two src values."""
        m = re.search(r"PARTITION BY\s+(.+?)\s+ORDER BY", self.sql, re.S | re.I)
        self.assertIsNotNone(m, "no ROW_NUMBER dedupe window found")
        key = m.group(1).lower()
        self.assertIn("id", key)
        self.assertIn("src", key)
        self.assertIn("month", key)
        self.assertNotIn("partition_date", key)
        self.assertNotIn("src_asn", key)

    def test_dedupe_keeps_earliest_window(self):
        self.assertRegex(self.sql, r"(?is)ORDER BY\s+\w*\.?window_start\b(?!\s+DESC)")
        self.assertRegex(self.sql, r"(?i)WHERE\s+rn\s*=\s*1")

    def test_month_comes_from_window_start_not_partition_date(self):
        """partition_date = DATE(window_start) holds only for offset-0 rows and
        silently drops ~61% of measurements, ASN-correlated."""
        self.assertRegex(
            self.sql,
            r"(?i)DATE_TRUNC\(\s*DATE\(\s*\w*\.?window_start\s*\)\s*,\s*MONTH\s*\)")

    def test_no_partition_date_filter(self):
        """The full scan is deliberate. A partition filter would prune away the
        offset>0 rows this metric depends on."""
        self.assertNotRegex(self.sql, r"(?i)WHERE[^;]*partition_date")
        self.assertNotRegex(self.sql, r"(?i)AND\s+\w*\.?partition_date\s*(BETWEEN|>=|<=|=)")

    def test_selects_only_narrow_columns(self):
        """The node-details RECORDs are ~24 of the table's 24.5 GiB. Selecting
        one would multiply the scan cost."""
        self.assertNotIn("forward_updated_node_details", self.sql)
        self.assertNotIn("reverse_updated_node_details", self.sql)
        for col in query.NARROW_COLUMNS:
            self.assertIn(col, self.sql, f"{col} missing from query")

    def test_country_filter_is_quoted_and_complete(self):
        self.assertIn("'KE'", self.sql)
        self.assertIn("'MN'", self.sql)

    def test_country_codes_are_validated(self):
        """String-interpolated SQL — reject anything that is not an ISO-2 code
        rather than trusting a config file."""
        for bad in ["K'E", "KE; DROP", "kenya", "", "K"]:
            with self.assertRaises(ValueError, msg=f"accepted {bad!r}"):
                query.build_query(["KE", bad])

    def test_modal_geo_not_latest(self):
        """src_city/lat/lon are re-derived daily and drift; the mode must win so
        one bad geolocation day cannot move a dot."""
        self.assertRegex(self.sql, r"(?i)ORDER BY\s+COUNT\(\*\)\s+DESC")


class UniquenessInvariantTests(unittest.TestCase):
    def test_duplicate_ip_month_is_rejected(self):
        df = frame(ip_month(), ip_month())
        with self.assertRaises(ValueError):
            query.assert_ip_month_unique(df)

    def test_same_ip_different_months_is_fine(self):
        df = frame(ip_month(), ip_month(month=pd.Timestamp("2026-07-01")))
        query.assert_ip_month_unique(df)


# ------------------------------------------------------------- per-IP metric

class IpFlagTests(unittest.TestCase):
    def test_majority_boundary_is_inclusive(self):
        """Exactly half responsive counts as responsive (the agreed rule)."""
        out = metrics.add_ip_flags(frame(ip_month(n_ip_known=10, n_reach_ip=5)))
        self.assertEqual(out["frac_ip"].iloc[0], 0.5)
        self.assertTrue(bool(out["responsive_ip"].iloc[0]))

    def test_just_below_majority_is_not_responsive(self):
        out = metrics.add_ip_flags(frame(ip_month(n_ip_known=10, n_reach_ip=4)))
        self.assertFalse(bool(out["responsive_ip"].iloc[0]))

    def test_all_null_reachability_is_unknown_not_unresponsive(self):
        """An IP whose reach_dest was always NULL must not be counted as a
        failure — it leaves the denominator entirely."""
        out = metrics.add_ip_flags(frame(ip_month(n_ip_known=0, n_reach_ip=0)))
        self.assertTrue(pd.isna(out["frac_ip"].iloc[0]))
        self.assertFalse(bool(out["responsive_ip"].iloc[0]))
        self.assertFalse(bool(out["known_ip"].iloc[0]))

    def test_low_volume_is_flagged(self):
        out = metrics.add_ip_flags(frame(ip_month(n_meas=2)))
        self.assertTrue(bool(out["lowvol"].iloc[0]))
        out = metrics.add_ip_flags(frame(ip_month(n_meas=3)))
        self.assertFalse(bool(out["lowvol"].iloc[0]))

    def test_asn_granularity_is_computed_independently(self):
        out = metrics.add_ip_flags(frame(
            ip_month(n_ip_known=10, n_reach_ip=1, n_asn_known=10, n_reach_asn=9)))
        self.assertFalse(bool(out["responsive_ip"].iloc[0]))
        self.assertTrue(bool(out["responsive_asn"].iloc[0]))


# --------------------------------------------------------- country-month roll

class CountryMonthTests(unittest.TestCase):
    def test_fraction_is_responsive_over_known_ips(self):
        df = frame(
            ip_month(src="1.1.1.1", n_reach_ip=10),
            ip_month(src="2.2.2.2", n_reach_ip=10),
            ip_month(src="3.3.3.3", n_reach_ip=0),
            ip_month(src="4.4.4.4", n_reach_ip=0),
        )
        t = metrics.country_month_table(df)
        self.assertEqual(len(t), 1)
        row = t.iloc[0]
        self.assertEqual(row["n_ips_measured"], 4)
        self.assertEqual(row["n_ips_known_ip"], 4)
        self.assertEqual(row["n_ips_responsive_ip"], 2)
        self.assertAlmostEqual(row["frac_ip"], 0.5)

    def test_unknown_ips_leave_the_denominator(self):
        df = frame(
            ip_month(src="1.1.1.1", n_reach_ip=10),
            ip_month(src="2.2.2.2", n_ip_known=0, n_reach_ip=0),
        )
        row = metrics.country_month_table(df).iloc[0]
        self.assertEqual(row["n_ips_measured"], 2)
        self.assertEqual(row["n_ips_known_ip"], 1)
        self.assertAlmostEqual(row["frac_ip"], 1.0)

    def test_measurement_level_fraction_can_diverge_from_ip_level(self):
        """One high-volume unresponsive IP against many low-volume responsive
        ones — the pair of fractions is what prevents a Simpson's-paradox read."""
        df = frame(
            ip_month(src="1.1.1.1", n_meas=1000, n_ip_known=1000, n_reach_ip=0),
            ip_month(src="2.2.2.2", n_meas=5, n_ip_known=5, n_reach_ip=5),
            ip_month(src="3.3.3.3", n_meas=5, n_ip_known=5, n_reach_ip=5),
        )
        row = metrics.country_month_table(df).iloc[0]
        self.assertAlmostEqual(row["frac_ip"], 2 / 3)
        self.assertAlmostEqual(row["frac_ip_measurement_level"], 10 / 1010)

    def test_nesting_violations_are_surfaced(self):
        """reach_dest implies is_reaching_dst_asn. A nonzero count means one of
        the two columns is lying and the numbers need re-checking."""
        df = frame(ip_month(n_nesting_violation=7))
        self.assertEqual(metrics.country_month_table(df).iloc[0]["nesting_violations"], 7)

    def test_geo_coverage_is_share_of_ips_with_a_fix(self):
        df = frame(
            ip_month(src="1.1.1.1"),
            ip_month(src="2.2.2.2", src_lat=None, src_lon=None),
        )
        self.assertAlmostEqual(metrics.country_month_table(df).iloc[0]["geo_coverage"], 0.5)

    def test_one_row_per_country_month_sorted(self):
        df = frame(
            ip_month(src_country="MN", month=pd.Timestamp("2026-08-01")),
            ip_month(src_country="KE", month=pd.Timestamp("2026-08-01")),
            ip_month(src_country="KE", month=pd.Timestamp("2026-07-01")),
        )
        t = metrics.country_month_table(df)
        self.assertEqual(len(t), 3)
        self.assertEqual(list(t["country"]), ["KE", "KE", "MN"])
        self.assertEqual(list(t.columns), list(metrics.TABLE_COLUMNS))

    def test_empty_input_gives_empty_table_with_columns(self):
        t = metrics.country_month_table(frame())
        self.assertTrue(t.empty)
        self.assertEqual(list(t.columns), list(metrics.TABLE_COLUMNS))


class RegistryPopulationTests(unittest.TestCase):
    """``giga_meter_measurements`` is every Giga Meter client IP in the country,
    not only registry school IPs — 59.6% of IP-months match the registry, and
    the responsive fraction swings hard for some countries (LK 10.0%->1.9%).
    Both populations are therefore reported side by side."""

    def test_registry_subset_is_computed_separately(self):
        df = frame(
            ip_month(src="1.1.1.1", in_registry=True, n_reach_ip=10),
            ip_month(src="2.2.2.2", in_registry=False, n_reach_ip=0),
        )
        row = metrics.country_month_table(df).iloc[0]
        self.assertEqual(row["n_ips_measured"], 2)
        self.assertAlmostEqual(row["frac_ip"], 0.5)
        self.assertEqual(row["n_ips_registry"], 1)
        self.assertAlmostEqual(row["frac_ip_registry"], 1.0)

    def test_no_snapshot_month_reports_na_not_zero(self):
        """Registry snapshots stop at 2026-05. A month with no snapshot must
        read n/a — reporting 0% would invent a collapse in responsiveness."""
        df = frame(ip_month(in_registry=False, registry_snapshot_ips=0))
        row = metrics.country_month_table(df).iloc[0]
        self.assertTrue(pd.isna(row["frac_ip_registry"]))
        self.assertTrue(pd.isna(row["frac_asn_registry"]))
        self.assertEqual(row["registry_snapshot_ips"], 0)

    def test_snapshot_size_is_carried_so_thin_months_are_visible(self):
        """2026-06 has 1,744 registry IPs against ~52,000 in May; the reader
        needs to see that rather than trust the fraction."""
        df = frame(ip_month(registry_snapshot_ips=1744))
        self.assertEqual(
            metrics.country_month_table(df).iloc[0]["registry_snapshot_ips"], 1744)


# ------------------------------------------------------------------- emitters

class SummaryTableTests(unittest.TestCase):
    """A compact one-row-per-country table for a given month. The full
    409-row country x month table is not realistically pasteable."""

    def setUp(self):
        self.table = metrics.country_month_table(
            frame(ip_month(src_country="KE", n_reach_ip=10),
                  ip_month(src_country="MN", month=pd.Timestamp("2026-08-01"),
                           src="9.9.9.9", n_reach_ip=0),
                  ip_month(src_country="KE", month=pd.Timestamp("2026-07-01"),
                           src="8.8.8.8")),
            country_names={"KE": "Kenya", "MN": "Mongolia"})

    def test_one_row_per_country_for_the_chosen_month(self):
        s = emit.summary_table(self.table, "2026-08")
        self.assertEqual(len(s), 2)
        self.assertEqual(set(s["country_name"]), {"Kenya", "Mongolia"})

    def test_sorted_by_responsiveness_descending(self):
        s = emit.summary_table(self.table, "2026-08")
        self.assertEqual(list(s["country_name"]), ["Kenya", "Mongolia"])

    def test_unknown_month_gives_an_empty_table_not_an_error(self):
        self.assertTrue(emit.summary_table(self.table, "1999-01").empty)

    def test_renders_as_a_gdoc_table_with_the_month_in_the_heading(self):
        html_text = emit.to_gdoc_html(emit.summary_table(self.table, "2026-08"),
                                      title="Results — 2026-08")
        self.assertIn("<table", html_text)
        self.assertIn("2026-08", html_text)
        self.assertIn("Kenya", html_text)


class NamibiaNaTrapTests(unittest.TestCase):
    """Namibia's ISO-2 code is "NA", which pandas.read_csv treats as a missing
    value by default: a naive read returns 27 countries, not 28, and Namibia
    loses its identity. The country_name column survives that, and the CSV
    header carries the incantation."""

    def setUp(self):
        self.table = metrics.country_month_table(
            frame(ip_month(src_country="NA")),
            country_names={"NA": "Namibia"})

    def test_country_name_column_is_present(self):
        self.assertEqual(self.table.iloc[0]["country_name"], "Namibia")
        self.assertEqual(self.table.iloc[0]["country"], "NA")

    def test_name_survives_a_naive_csv_read(self):
        import io
        text = emit.to_csv(self.table)
        naive = pd.read_csv(io.StringIO(text), comment="#")
        self.assertTrue(pd.isna(naive["country"].iloc[0]))          # the trap
        self.assertEqual(naive["country_name"].iloc[0], "Namibia")  # the guard

    def test_csv_header_documents_the_safe_read(self):
        self.assertIn("keep_default_na=False", emit.to_csv(self.table))

    def test_missing_name_falls_back_to_the_code(self):
        t = metrics.country_month_table(frame(ip_month(src_country="ZZ")))
        self.assertEqual(t.iloc[0]["country_name"], "ZZ")


class EmitTests(unittest.TestCase):
    def setUp(self):
        self.table = metrics.country_month_table(frame(ip_month()))

    def test_html_is_a_real_table(self):
        """Markdown and TSV paste into a Google Doc as plain text; only real
        HTML table markup survives as a table."""
        html = emit.to_gdoc_html(self.table)
        self.assertIn("<table", html)
        self.assertIn("<th", html)
        self.assertIn("<td", html)

    def test_every_emitter_carries_the_proxy_label(self):
        """The metric is traceroute-destination reachability, not ICMP echo, and
        must never travel without saying so."""
        for text in (emit.to_gdoc_html(self.table),
                     emit.to_markdown(self.table),
                     emit.to_csv(self.table)):
            self.assertIn("pingable-proxy", text.lower())

    def test_markdown_documents_the_asn_column_meaning(self):
        """is_reaching_dst_asn is the CLIENT's ASN despite the name; that has
        already produced one wrong published number."""
        self.assertIn("client", emit.to_markdown(self.table).lower())

    def test_every_emitter_names_the_population(self):
        """The unfiltered population is Giga Meter client IPs, which is broader
        than registry school IPs. Calling it "schools" would overstate it."""
        for text in (emit.to_gdoc_html(self.table), emit.to_markdown(self.table),
                     emit.to_csv(self.table)):
            self.assertIn("giga meter client ip", text.lower())

    def test_country_name_precedes_the_metrics(self):
        self.assertEqual(list(metrics.TABLE_COLUMNS)[:3],
                         ["country", "country_name", "month"])

    def test_csv_columns_match_the_table(self):
        body = [ln for ln in emit.to_csv(self.table).splitlines()
                if ln and not ln.startswith("#")]
        self.assertEqual(body[0].split(","), list(metrics.TABLE_COLUMNS))

    def test_fractions_render_as_percentages_in_prose_outputs(self):
        self.assertIn("100.0%", emit.to_markdown(self.table))


class LocationAggregationTests(unittest.TestCase):
    """HERMES geolocation is city-level: in Aug 2026, 137,734 school IPs sat at
    1,514 distinct coordinates (Kenya's 18,328 at 32). Per-IP markers are
    overplotting and false precision, so the maps aggregate by coordinate."""

    def test_ips_at_one_coordinate_collapse_to_one_marker(self):
        df = metrics.add_ip_flags(frame(
            ip_month(src="1.1.1.1", n_reach_ip=10),
            ip_month(src="2.2.2.2", n_reach_ip=10),
            ip_month(src="3.3.3.3", n_reach_ip=0),
        ))
        loc = metrics.location_summary(df, "reach_dest")
        self.assertEqual(len(loc), 1)
        self.assertEqual(loc.iloc[0]["n_ips"], 3)
        self.assertEqual(loc.iloc[0]["n_responsive"], 2)
        self.assertAlmostEqual(loc.iloc[0]["frac"], 2 / 3)

    def test_distinct_coordinates_stay_distinct(self):
        df = metrics.add_ip_flags(frame(
            ip_month(src="1.1.1.1"),
            ip_month(src="2.2.2.2", src_lat=47.9, src_lon=106.9, src_city="UB"),
        ))
        self.assertEqual(len(metrics.location_summary(df, "reach_dest")), 2)

    def test_ips_without_a_fix_are_excluded(self):
        df = metrics.add_ip_flags(frame(
            ip_month(src="1.1.1.1"),
            ip_month(src="2.2.2.2", src_lat=None, src_lon=None)))
        loc = metrics.location_summary(df, "reach_dest")
        self.assertEqual(len(loc), 1)
        self.assertEqual(loc.iloc[0]["n_ips"], 1)

    def test_unknown_reachability_ips_leave_the_denominator(self):
        df = metrics.add_ip_flags(frame(
            ip_month(src="1.1.1.1", n_reach_ip=10),
            ip_month(src="2.2.2.2", n_ip_known=0, n_reach_ip=0)))
        loc = metrics.location_summary(df, "reach_dest")
        self.assertEqual(loc.iloc[0]["n_ips"], 1)
        self.assertAlmostEqual(loc.iloc[0]["frac"], 1.0)

    def test_measurements_are_summed_per_location(self):
        df = metrics.add_ip_flags(frame(
            ip_month(src="1.1.1.1", n_meas=10), ip_month(src="2.2.2.2", n_meas=7)))
        self.assertEqual(metrics.location_summary(df, "reach_dest").iloc[0]["n_meas"], 17)


# ----------------------------------------------------------------- map privacy

class MapTests(unittest.TestCase):
    def setUp(self):
        self.ip = metrics.add_ip_flags(frame(ip_month()))
        os.environ.pop("GIGA_EXCLUDE_SCHOOLS", None)

    def tearDown(self):
        os.environ.pop("GIGA_EXCLUDE_SCHOOLS", None)

    def _hover(self, fig):
        return "\n".join("".join(str(x) for x in (tr.text or [])) for tr in fig.data)

    def test_no_ip_address_is_ever_rendered(self):
        """The maps aggregate by coordinate, so no individual egress IP reaches
        the figure — a stronger guarantee than gating the hover text, and it
        holds whichever way GIGA_EXCLUDE_SCHOOLS is set."""
        for gate in (None, "1", "0"):
            if gate is None:
                os.environ.pop("GIGA_EXCLUDE_SCHOOLS", None)
            else:
                os.environ["GIGA_EXCLUDE_SCHOOLS"] = gate
            hover = self._hover(maps.responsiveness_map(self.ip, "KE", "reach_dest"))
            self.assertNotIn("1.2.3.4", hover, f"IP leaked with gate={gate}")
            self.assertIn("Nairobi", hover)

    def test_hover_reports_the_ip_count_behind_each_marker(self):
        """One marker can stand for hundreds of IPs (Kenya: 573 per
        coordinate), so the count has to be visible."""
        df = metrics.add_ip_flags(frame(
            ip_month(src="1.1.1.1"), ip_month(src="2.2.2.2")))
        self.assertIn("2", self._hover(maps.responsiveness_map(df, "KE", "reach_dest")))

    def test_colour_scale_is_pinned_zero_to_one(self):
        """Comparability across the two maps and all 28 countries."""
        fig = maps.responsiveness_map(self.ip, "KE", "reach_dest")
        marker = fig.data[0].marker
        self.assertEqual((marker.cmin, marker.cmax), (0, 1))

    def test_ips_without_a_fix_are_dropped_not_plotted_at_null_island(self):
        df = metrics.add_ip_flags(frame(
            ip_month(src="1.1.1.1"),
            ip_month(src="2.2.2.2", src_lat=None, src_lon=None)))
        fig = maps.responsiveness_map(df, "KE", "reach_dest")
        self.assertEqual(len(fig.data[0].lat), 1)

    def test_marker_count_is_coordinates_not_ips(self):
        """The size fix and the honesty fix are the same fix: 49 MB of stacked
        per-IP markers became one marker per real location."""
        df = metrics.add_ip_flags(frame(
            *[ip_month(src=f"1.1.1.{i}") for i in range(1, 21)]))
        fig = maps.responsiveness_map(df, "KE", "reach_dest")
        self.assertEqual(len(fig.data[0].lat), 1)

    def test_title_names_the_granularity_and_the_proxy(self):
        for metric, word in [("reach_dest", "IP"), ("is_reaching_dst_asn", "ASN")]:
            title = maps.responsiveness_map(self.ip, "KE", metric).layout.title.text
            self.assertIn(word, title)
            self.assertIn("pingable-proxy", title.lower())

    def test_unknown_metric_is_rejected(self):
        with self.assertRaises(ValueError):
            maps.responsiveness_map(self.ip, "KE", "reach_something_else")


class ArtifactBudgetTests(unittest.TestCase):
    """Generated pages must stay small. A 49 MB index.html was produced once by
    inlining a marker per IP; the budget is what stops that returning."""

    OUT = REPO_ROOT / "output" / "pingability"
    INDEX = OUT / "index.html"

    def test_every_generated_page_is_under_budget(self):
        """Not just the landing page: a per-country page is where the figure
        data actually lives."""
        if not self.OUT.exists():
            self.skipTest("no generated output")
        over = {p.relative_to(self.OUT): p.stat().st_size
                for p in self.OUT.rglob("*.html")
                # the Gdoc table is pasted, never served, and is data-sized
                if p.name != "pingability_country_month.html"
                and p.stat().st_size > 300_000}
        self.assertEqual(over, {},
                         f"over the 300 kB budget: "
                         f"{ {str(k): v // 1024 for k, v in over.items()} }")

    def test_index_loads_plotly_once_from_cdn_with_sri(self):
        if not self.INDEX.exists():
            self.skipTest("no generated index.html")
        pages = [p for p in self.OUT.rglob("*.html")
                 if p.name != "pingability_country_month.html"]
        self.assertTrue(pages)
        for page in pages:
            text = page.read_text(encoding="utf-8")
            # the landing page carries no figures, so it needs no library
            self.assertLessEqual(text.count("cdn.plot.ly"), 1, page.name)
            if "cdn.plot.ly" in text:
                self.assertIn("integrity=", text, page.name)


if __name__ == "__main__":
    unittest.main()
