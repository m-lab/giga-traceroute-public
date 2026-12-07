"""Tests for the RIPE Atlas validation campaign.

Everything except ``atlas_api`` and ``submit`` is pure, so the whole campaign
can be planned and asserted without an API key and without spending a credit.
The two spend-relevant facts pinned here are the credit arithmetic (Task 1) and
the refusal behaviour of the guard — a wrong number there costs real credits.
"""

import io
import json
import math
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import pandas as pd

from pingability.atlas import atlas_api, credits, dst_reference, targets
from pingability.atlas import probes as probe_sel
from pingability.atlas import campaign as camp
from pingability.atlas import submit as sub
from pingability.atlas import collect
from pingability.atlas import compare
import collections
import contextlib
import io
import pathlib

from pingability.atlas import __main__ as cli


class CreditModelTests(unittest.TestCase):
    def test_ping_result_costs_three_credits(self):
        spec = credits.MeasurementSpec(kind="ping", n_probes=1, n_targets=1)
        self.assertEqual(spec.credits(), 3)

    def test_traceroute_result_costs_thirty_credits(self):
        spec = credits.MeasurementSpec(kind="traceroute", n_probes=1, n_targets=1)
        self.assertEqual(spec.credits(), 30)

    def test_cost_multiplies_probes_targets_and_runs(self):
        spec = credits.MeasurementSpec(
            kind="ping", n_probes=3, n_targets=200, n_runs=12)
        self.assertEqual(spec.n_results(), 3 * 200 * 12)
        self.assertEqual(spec.credits(), 3 * 3 * 200 * 12)

    def test_unknown_kind_is_rejected(self):
        with self.assertRaises(ValueError):
            credits.MeasurementSpec(kind="dns", n_probes=1, n_targets=1).credits()

    def test_stage_one_costs_13500_credits(self):
        """1,125 targets, ping, 2 probes per arm, 2 arms, one run."""
        specs = [
            credits.MeasurementSpec("ping", n_probes=2, n_targets=1125),  # near
            credits.MeasurementSpec("ping", n_probes=2, n_targets=1125),  # far
        ]
        self.assertEqual(credits.campaign_credits(specs), 13_500)

    def test_stage_two_costs_79200_credits(self):
        """200 targets, 3 probes per arm, traceroute once + ping x12, both arms."""
        specs = [
            credits.MeasurementSpec("traceroute", n_probes=3, n_targets=200),
            credits.MeasurementSpec("traceroute", n_probes=3, n_targets=200),
            credits.MeasurementSpec("ping", n_probes=3, n_targets=200, n_runs=12),
            credits.MeasurementSpec("ping", n_probes=3, n_targets=200, n_runs=12),
        ]
        self.assertEqual(credits.campaign_credits(specs), 79_200)


class GuardTests(unittest.TestCase):
    def test_allows_spend_below_half_the_balance(self):
        v = credits.check_budget(estimate=13_500, balance=100_000)
        self.assertTrue(v.allowed)
        self.assertAlmostEqual(v.fraction, 0.135)

    def test_refuses_spend_above_half_the_balance(self):
        v = credits.check_budget(estimate=60_000, balance=100_000)
        self.assertFalse(v.allowed)
        self.assertIn("60.0%", v.reason)

    def test_refuses_when_estimate_exceeds_balance_entirely(self):
        v = credits.check_budget(estimate=92_700, balance=10_000)
        self.assertFalse(v.allowed)

    def test_threshold_is_overridable(self):
        v = credits.check_budget(estimate=60_000, balance=100_000, max_fraction=0.9)
        self.assertTrue(v.allowed)

    def test_zero_balance_refuses_rather_than_dividing_by_zero(self):
        v = credits.check_budget(estimate=1, balance=0)
        self.assertFalse(v.allowed)
        self.assertIn("balance", v.reason.lower())

    def test_allows_spend_exactly_at_half_the_balance(self):
        """Guard refuses above 50%, so exactly 50% must be allowed."""
        v = credits.check_budget(estimate=50_000, balance=100_000)
        self.assertTrue(v.allowed)
        self.assertAlmostEqual(v.fraction, 0.5)


def fake_opener(payloads):
    """Returns an opener that serves canned JSON by URL substring."""
    def _open(url):
        for needle, body in payloads.items():
            if needle in url:
                return json.dumps(body).encode()
        raise AssertionError(f"unexpected URL: {url}")
    return _open


class AtlasApiTests(unittest.TestCase):
    def test_connected_probes_parses_results(self):
        client = atlas_api.AtlasClient(key="k", opener=fake_opener({
            "/probes/": {"count": 2, "results": [
                {"id": 1, "asn_v4": 3320, "country_code": "KE",
                 "geometry": {"type": "Point", "coordinates": [36.8, -1.2]}},
                {"id": 2, "asn_v4": None, "country_code": "KE",
                 "geometry": {"type": "Point", "coordinates": [36.9, -1.3]}},
            ]},
        }))
        probes = client.connected_probes("KE")
        self.assertEqual([p.id for p in probes], [1, 2])
        self.assertEqual(probes[0].asn, 3320)
        self.assertIsNone(probes[1].asn)

    def test_connected_probes_requests_only_connected_public_probes(self):
        seen = []

        def spy(url):
            seen.append(url)
            return json.dumps({"count": 0, "results": []}).encode()

        atlas_api.AtlasClient(key="k", opener=spy).connected_probes("MW")
        self.assertIn("country_code=MW", seen[0])
        self.assertIn("status=1", seen[0])
        self.assertIn("is_public=true", seen[0])
        # Atlas has no latitude/longitude fields; asking for them returns
        # rows without coordinates and every probe is silently dropped.
        self.assertIn("geometry", seen[0])
        self.assertNotIn("latitude", seen[0])

    def test_probes_with_no_coordinates_are_dropped(self):
        client = atlas_api.AtlasClient(key="k", opener=fake_opener({
            "/probes/": {"count": 2, "results": [
                {"id": 1, "asn_v4": 1, "country_code": "KE",
                 "geometry": None},
                {"id": 2, "asn_v4": 1, "country_code": "KE",
                 "geometry": {"type": "Point", "coordinates": [2.0, 1.0]}},
            ]},
        }))
        self.assertEqual([p.id for p in client.connected_probes("KE")], [2])

    def test_credit_balance_reads_current_balance(self):
        client = atlas_api.AtlasClient(key="k", opener=fake_opener({
            "/credits": {"current_balance": 250_000},
        }))
        self.assertEqual(client.credit_balance(), 250_000)

    def test_credit_balance_without_a_key_raises(self):
        client = atlas_api.AtlasClient(key=None, opener=fake_opener({}))
        with self.assertRaises(atlas_api.MissingKeyError):
            client.credit_balance()

    def test_probe_listing_works_without_a_key(self):
        """The probes endpoint is public; only spending needs the key."""
        client = atlas_api.AtlasClient(key=None, opener=fake_opener({
            "/probes/": {"count": 0, "results": []},
        }))
        self.assertEqual(client.connected_probes("KE"), [])

    def test_key_is_never_placed_in_the_url(self):
        seen = []

        def spy(url):
            seen.append(url)
            return json.dumps({"current_balance": 1}).encode()

        atlas_api.AtlasClient(key="SECRET", opener=spy).credit_balance()
        self.assertNotIn("SECRET", seen[0])

    def test_connected_probes_raises_when_results_key_missing(self):
        """Silent failure if results key is absent is a research hazard."""
        client = atlas_api.AtlasClient(key="k", opener=fake_opener({
            "/probes/": {"count": 0},  # missing "results" key
        }))
        with self.assertRaises(atlas_api.MalformedResponseError):
            client.connected_probes("KE")

    def test_connected_probes_returns_empty_list_when_results_present_but_empty(self):
        """Empty results list is a genuine finding; missing key is an error."""
        client = atlas_api.AtlasClient(key="k", opener=fake_opener({
            "/probes/": {"count": 0, "results": []},  # results present, empty
        }))
        self.assertEqual(client.connected_probes("KE"), [])


class LoadKeyTests(unittest.TestCase):
    def test_load_key_reads_from_environment_variable(self):
        """Environment variable takes precedence."""
        with patch.dict(os.environ, {"RIPE_ATLAS_KEY": "env_key"}):
            self.assertEqual(atlas_api.load_key(), "env_key")

    def test_load_key_strips_whitespace_from_environment(self):
        """Leading/trailing whitespace is removed from env var."""
        with patch.dict(os.environ, {"RIPE_ATLAS_KEY": "  spaced_key  "}):
            self.assertEqual(atlas_api.load_key(), "spaced_key")

    def test_load_key_prefers_environment_over_env_file(self):
        """Environment variable takes precedence over .env file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            env_path = Path(tmpdir) / ".env"
            env_path.write_text("RIPE_ATLAS_KEY=file_key\n")

            with patch.dict(os.environ, {"RIPE_ATLAS_KEY": "env_key"}):
                with patch.object(atlas_api, "REPO_ROOT", Path(tmpdir)):
                    self.assertEqual(atlas_api.load_key(), "env_key")

    def test_load_key_reads_from_env_file_when_environment_unset(self):
        """Falls back to .env when environment variable is not set."""
        with tempfile.TemporaryDirectory() as tmpdir:
            env_path = Path(tmpdir) / ".env"
            env_path.write_text("RIPE_ATLAS_KEY=file_key\n")

            with patch.dict(os.environ, {}, clear=False):
                os.environ.pop("RIPE_ATLAS_KEY", None)
                with patch.object(atlas_api, "REPO_ROOT", Path(tmpdir)):
                    self.assertEqual(atlas_api.load_key(), "file_key")

    def test_load_key_strips_quotes_from_env_file(self):
        """Quotes in .env file are removed."""
        with tempfile.TemporaryDirectory() as tmpdir:
            env_path = Path(tmpdir) / ".env"
            env_path.write_text('RIPE_ATLAS_KEY="quoted_key"\n')

            with patch.dict(os.environ, {}, clear=False):
                os.environ.pop("RIPE_ATLAS_KEY", None)
                with patch.object(atlas_api, "REPO_ROOT", Path(tmpdir)):
                    self.assertEqual(atlas_api.load_key(), "quoted_key")

    def test_load_key_preserves_value_containing_equals(self):
        """Values containing = are preserved whole (e.g., API keys with =)."""
        with tempfile.TemporaryDirectory() as tmpdir:
            env_path = Path(tmpdir) / ".env"
            env_path.write_text("RIPE_ATLAS_KEY=key_with=equals\n")

            with patch.dict(os.environ, {}, clear=False):
                os.environ.pop("RIPE_ATLAS_KEY", None)
                with patch.object(atlas_api, "REPO_ROOT", Path(tmpdir)):
                    self.assertEqual(atlas_api.load_key(), "key_with=equals")

    def test_load_key_ignores_commented_lines(self):
        """Comment lines (starting with #) are ignored."""
        with tempfile.TemporaryDirectory() as tmpdir:
            env_path = Path(tmpdir) / ".env"
            env_path.write_text("# RIPE_ATLAS_KEY=commented_key\nRIPE_ATLAS_KEY=real_key\n")

            with patch.dict(os.environ, {}, clear=False):
                os.environ.pop("RIPE_ATLAS_KEY", None)
                with patch.object(atlas_api, "REPO_ROOT", Path(tmpdir)):
                    self.assertEqual(atlas_api.load_key(), "real_key")

    def test_load_key_ignores_substring_matches(self):
        """Only exact key name matches; substrings like MY_RIPE_ATLAS_KEY are ignored."""
        with tempfile.TemporaryDirectory() as tmpdir:
            env_path = Path(tmpdir) / ".env"
            env_path.write_text(
                "MY_RIPE_ATLAS_KEY=wrong\nRIPE_ATLAS_KEY=right\n"
            )

            with patch.dict(os.environ, {}, clear=False):
                os.environ.pop("RIPE_ATLAS_KEY", None)
                with patch.object(atlas_api, "REPO_ROOT", Path(tmpdir)):
                    self.assertEqual(atlas_api.load_key(), "right")

    def test_load_key_returns_none_when_neither_environment_nor_file(self):
        """Returns None when no environment variable and no .env file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # No .env file created
            with patch.dict(os.environ, {}, clear=False):
                os.environ.pop("RIPE_ATLAS_KEY", None)
                with patch.object(atlas_api, "REPO_ROOT", Path(tmpdir)):
                    self.assertIsNone(atlas_api.load_key())

    def test_load_key_returns_none_when_env_file_empty_or_no_match(self):
        """Returns None when .env file exists but has no matching key."""
        with tempfile.TemporaryDirectory() as tmpdir:
            env_path = Path(tmpdir) / ".env"
            env_path.write_text("OTHER_KEY=value\n")

            with patch.dict(os.environ, {}, clear=False):
                os.environ.pop("RIPE_ATLAS_KEY", None)
                with patch.object(atlas_api, "REPO_ROOT", Path(tmpdir)):
                    self.assertIsNone(atlas_api.load_key())


def ipm(**over):
    """One IP-month row, mirroring tests/test_pingability.py's helper."""
    row = {
        "src_country": "KE", "month": pd.Timestamp("2026-09-01"),
        "src": "1.2.3.4", "n_meas": 10, "n_ip_known": 10, "n_reach_ip": 10,
        "n_asn_known": 10, "n_reach_asn": 10, "n_nesting_violation": 0,
        "src_lat": -1.28, "src_lon": 36.82, "src_city": "Nairobi",
        "in_registry": None, "registry_snapshot_ips": 0,
    }
    row.update(over)
    return row


def frame(rows):
    return pd.DataFrame(rows, columns=list(ipm()))


class TargetSamplingTests(unittest.TestCase):
    def test_latest_month_is_chosen_not_the_published_one(self):
        df = frame([ipm(month=pd.Timestamp("2026-08-01")),
                    ipm(month=pd.Timestamp("2026-09-01"), src="5.6.7.8")])
        self.assertEqual(targets.latest_month(df), pd.Timestamp("2026-09-01"))

    def test_proxy_verdict_is_at_least_half_of_measurements(self):
        df = frame([
            ipm(src="a", n_ip_known=10, n_reach_ip=5),   # exactly half -> True
            ipm(src="b", n_ip_known=10, n_reach_ip=4),   # below half  -> False
            ipm(src="c", n_ip_known=0, n_reach_ip=0),    # unknown     -> NA
        ])
        v = targets.proxy_verdict(df)
        self.assertTrue(bool(v.iloc[0]))
        self.assertFalse(bool(v.iloc[1]))
        self.assertTrue(pd.isna(v.iloc[2]))

    def test_samples_the_configured_stratum_sizes(self):
        rows = ([ipm(src=f"1.0.0.{i}", n_reach_ip=10) for i in range(80)]
                + [ipm(src=f"2.0.0.{i}", n_reach_ip=0) for i in range(80)])
        got = targets.sample_targets(frame(rows), countries=("KE",))
        counts = pd.Series([t.stratum for t in got]).value_counts()
        self.assertEqual(counts["responsive"], 50)
        self.assertEqual(counts["unresponsive"], 50)

    def test_sampling_is_seeded_and_reproducible(self):
        rows = ([ipm(src=f"1.0.0.{i}", n_reach_ip=10) for i in range(80)]
                + [ipm(src=f"2.0.0.{i}", n_reach_ip=0) for i in range(80)])
        df = frame(rows)
        a = targets.sample_targets(df, seed=7, countries=("KE",))
        b = targets.sample_targets(df, seed=7, countries=("KE",))
        self.assertEqual([t.ip for t in a], [t.ip for t in b])

    def test_a_different_seed_draws_a_different_sample(self):
        rows = ([ipm(src=f"1.0.0.{i}", n_reach_ip=10) for i in range(80)]
                + [ipm(src=f"2.0.0.{i}", n_reach_ip=0) for i in range(80)])
        df = frame(rows)
        a = targets.sample_targets(df, seed=1, countries=("KE",))
        b = targets.sample_targets(df, seed=2, countries=("KE",))
        self.assertNotEqual([t.ip for t in a], [t.ip for t in b])

    def test_persistent_stratum_requires_presence_in_both_months(self):
        """"stay"'s current-month verdict is NA (no measurements), so it is
        not already claimed by the responsive/unresponsive draw -- see
        test_no_ip_appears_twice_in_a_countrys_target_list for that
        interaction. This isolates presence-in-both-months as the property
        under test."""
        rows = [ipm(src="stay", month=pd.Timestamp("2026-08-01")),
                ipm(src="stay", month=pd.Timestamp("2026-09-01"),
                    n_ip_known=0, n_reach_ip=0),
                ipm(src="gone", month=pd.Timestamp("2026-09-01"))]
        got = targets.sample_targets(frame(rows), countries=("KE",))
        persistent = [t.ip for t in got if t.stratum == "persistent"]
        self.assertEqual(persistent, ["stay"])

    def test_no_ip_appears_twice_in_a_countrys_target_list(self):
        """persistent is not a partition alongside responsive/unresponsive:
        every IP has a verdict, so a persistent IP is necessarily also
        responsive or unresponsive. All 80 "1.0.0.*" IPs here are both
        responsive and present in both months, so without dedup some would
        be drawn twice -- once as "responsive", once as "persistent"."""
        rows = ([ipm(src=f"1.0.0.{i}", n_reach_ip=10,
                      month=pd.Timestamp("2026-08-01")) for i in range(80)]
                + [ipm(src=f"1.0.0.{i}", n_reach_ip=10) for i in range(80)]
                + [ipm(src=f"2.0.0.{i}", n_reach_ip=0) for i in range(80)])
        got = targets.sample_targets(frame(rows), countries=("KE",))
        ips = [t.ip for t in got]
        self.assertEqual(len(ips), len(set(ips)))
        # Full strata still fill (50 + 50 + 25) despite the dedup, because
        # the persistent-eligible pool (80) is larger than what the
        # responsive draw alone can consume (50).
        self.assertEqual(len(ips), 125)

    def test_a_country_short_of_a_stratum_is_reported_not_silently_shrunk(self):
        rows = [ipm(src=f"1.0.0.{i}", n_reach_ip=10) for i in range(3)]
        report = targets.eligibility_report(frame(rows))
        row = report.set_index("country").loc["KE"]
        self.assertFalse(bool(row["eligible"]))
        self.assertIn("responsive", row["reason"])

    def test_eligible_country_absent_from_frame_is_reported_not_omitted(self):
        """An ELIGIBLE_COUNTRIES member with zero rows in the frame must
        still appear in the report -- omitting it reads as "not evaluated"
        rather than "excluded"."""
        rows = [ipm(src=f"1.0.0.{i}", n_reach_ip=10) for i in range(3)]  # KE only
        report = targets.eligibility_report(frame(rows))
        self.assertTrue(set(targets.ELIGIBLE_COUNTRIES) <= set(report["country"]))
        other = next(cc for cc in targets.ELIGIBLE_COUNTRIES if cc != "KE")
        row = report.set_index("country").loc[other]
        self.assertFalse(bool(row["eligible"]))
        self.assertIn("no rows", row["reason"])

    def test_eligibility_report_sizes_persistent_after_dedup(self):
        """Persistent candidates that are also responsive are consumed by
        the responsive draw before persistent ever samples.
        eligibility_report must size the persistent stratum the way
        sample_targets actually draws it (post-dedup) or it can report
        eligible=True for a persistent stratum sample_targets then cannot
        fill -- exactly the silent shrink this report exists to catch.

        Sized so responsive and unresponsive alone are each exactly at
        their 50-cap (so raw-pool-size eligibility would call both fine,
        and -- since pool size == cap -- .sample() draws literally every
        candidate, with no dependency on the random seed): 30 of the 50
        responsive IPs are also present in both months (persistent-
        eligible), so all 30 get claimed by the responsive draw, leaving
        zero for the persistent stratum's own 25-target requirement.
        """
        rows = []
        for i in range(30):
            ip = f"1.0.0.{i}"
            rows.append(ipm(src=ip, month=pd.Timestamp("2026-08-01")))
            rows.append(ipm(src=ip))  # Sep, default n_reach_ip=10 -> responsive
        rows += [ipm(src=f"1.1.0.{i}") for i in range(20)]  # responsive-only filler
        rows += [ipm(src=f"2.0.0.{i}", n_reach_ip=0) for i in range(50)]  # unresponsive
        report = targets.eligibility_report(frame(rows))
        row = report.set_index("country").loc["KE"]
        self.assertEqual(row["n_responsive"], 50)
        self.assertEqual(row["n_unresponsive"], 50)
        self.assertEqual(row["n_persistent"], 0)
        self.assertEqual(row["n_persistent_excluded_overlap"], 30)
        self.assertFalse(bool(row["eligible"]))
        self.assertIn("persistent", row["reason"])

    def test_report_and_sample_agree_on_persistent_count_for_a_shared_seed(self):
        """eligibility_report(df, seed=N) and sample_targets(df, seed=N,
        countries=(...,)) must agree on the persistent count for the same
        N, including a non-default N -- this is the case a seed literal
        duplicated across two independent implementations could silently
        break if the two ever drifted apart again. Same overlap scenario as
        test_eligibility_report_sizes_persistent_after_dedup, at seed=42
        instead of the default."""
        rows = []
        for i in range(30):
            ip = f"1.0.0.{i}"
            rows.append(ipm(src=ip, month=pd.Timestamp("2026-08-01")))
            rows.append(ipm(src=ip))
        rows += [ipm(src=f"1.1.0.{i}") for i in range(20)]
        rows += [ipm(src=f"2.0.0.{i}", n_reach_ip=0) for i in range(50)]
        df = frame(rows)

        report = targets.eligibility_report(df, seed=42)
        n_persistent_reported = report.set_index("country").loc["KE", "n_persistent"]

        sampled = targets.sample_targets(df, seed=42, countries=("KE",))
        n_persistent_sampled = sum(1 for t in sampled if t.stratum == "persistent")

        self.assertEqual(n_persistent_reported, n_persistent_sampled)
        self.assertEqual(n_persistent_reported, 0)  # the known shrink, not 30

    def test_plan_targets_report_and_targets_are_mutually_consistent(self):
        """The combined entry point's own two products must agree with each
        other by construction: the report's post-dedup persistent count for
        a country equals the number of persistent-stratum Targets actually
        returned for that country, because both come from one draw."""
        rows = ([ipm(src=f"1.0.0.{i}", n_reach_ip=10,
                      month=pd.Timestamp("2026-08-01")) for i in range(80)]
                + [ipm(src=f"1.0.0.{i}", n_reach_ip=10) for i in range(80)]
                + [ipm(src=f"2.0.0.{i}", n_reach_ip=0) for i in range(80)])
        plan = targets.plan_targets(frame(rows), seed=7, countries=("KE",))

        n_persistent_in_report = plan.report.set_index("country").loc["KE", "n_persistent"]
        n_persistent_in_targets = sum(
            1 for t in plan.targets if t.country == "KE" and t.stratum == "persistent")

        self.assertEqual(n_persistent_in_report, n_persistent_in_targets)
        self.assertEqual(n_persistent_in_report, 25)  # the known non-shrink case

    def test_ineligible_countries_yield_no_targets(self):
        rows = [ipm(src_country="RW", src=f"1.0.0.{i}") for i in range(200)]
        self.assertEqual(targets.sample_targets(frame(rows)), [])

    def test_targets_carry_the_verdict_being_validated(self):
        rows = ([ipm(src=f"1.0.0.{i}", n_reach_ip=10) for i in range(60)]
                + [ipm(src=f"2.0.0.{i}", n_reach_ip=0) for i in range(60)])
        got = targets.sample_targets(frame(rows), countries=("KE",))
        resp = next(t for t in got if t.stratum == "responsive")
        unresp = next(t for t in got if t.stratum == "unresponsive")
        self.assertTrue(resp.proxy_responsive)
        self.assertFalse(unresp.proxy_responsive)

    def test_persistent_ip_with_no_proxy_observation_does_not_crash(self):
        """The persistent stratum is selected by month-membership, not by
        verdict, so it is the only stratum that can draw an IP the proxy
        never observed (n_ip_known == 0 -> proxy_verdict is NA, and
        bool(pd.NA) raises TypeError). This pins the chosen mapping: NA
        collapses to proxy_responsive=False ("not confirmed responsive"),
        never a crash and never a fabricated True."""
        rows = [ipm(src="stay", month=pd.Timestamp("2026-08-01"),
                     n_ip_known=0, n_reach_ip=0),
                ipm(src="stay", month=pd.Timestamp("2026-09-01"),
                     n_ip_known=0, n_reach_ip=0)]
        got = targets.sample_targets(frame(rows), countries=("KE",))
        persistent = [t for t in got if t.stratum == "persistent"]
        self.assertEqual(len(persistent), 1)
        self.assertFalse(persistent[0].proxy_responsive)


class DstReferenceTests(unittest.TestCase):
    def test_sql_selects_only_the_five_needed_columns(self):
        sql = dst_reference.build_sql(("KE",), pd.Timestamp("2026-09-01"))
        for col in ("dst_site", "dst_city", "dst_lat", "dst_lon", "src_country"):
            self.assertIn(col, sql)

    def test_sql_selects_dst_country_for_the_far_arm(self):
        """dst_country -- the M-LAB SERVER's country -- is what tells the
        far arm which probe pool to draw from. Without it in the
        projection, nothing downstream can distinguish "far" from a probe
        that merely sits close to the server's coordinates but is still in
        the target's own country."""
        sql = dst_reference.build_sql(("KE",), pd.Timestamp("2026-09-01"))
        self.assertIn("dst_country", sql)

    def test_sql_never_touches_the_node_details_records(self):
        """Those two RECORDs are almost all of the table's bytes."""
        sql = dst_reference.build_sql(("KE",), pd.Timestamp("2026-09-01"))
        self.assertNotIn("updated_node_details", sql)

    def test_sql_filters_to_the_requested_countries(self):
        sql = dst_reference.build_sql(("KE", "ZA"), pd.Timestamp("2026-09-01"))
        self.assertIn("'KE'", sql)
        self.assertIn("'ZA'", sql)

    def test_sql_uses_window_start_not_partition_date(self):
        """partition_date silently drops ~61% of measurements, ASN-correlated."""
        sql = dst_reference.build_sql(("KE",), pd.Timestamp("2026-09-01"))
        self.assertIn("window_start", sql)
        self.assertNotIn("partition_date", sql)

    def test_modal_site_wins_per_country(self):
        rows = pd.DataFrame([
            {"src_country": "KE", "dst_site": "mil01", "dst_city": "Milan",
             "dst_lat": 45.5, "dst_lon": 9.2, "dst_country": "IT", "n": 10},
            {"src_country": "KE", "dst_site": "jnb01", "dst_city": "Johannesburg",
             "dst_lat": -26.2, "dst_lon": 28.0, "dst_country": "ZA", "n": 90},
        ])
        refs = dst_reference.references_from_frame(rows)
        self.assertEqual(refs[0].site, "jnb01")
        self.assertAlmostEqual(refs[0].share, 0.9)
        # server_country is the SERVER's country (ZA), never to be confused
        # with `country` (KE), which is the source/target country -- this
        # is the field the far arm's probe pool selection depends on.
        self.assertEqual(refs[0].server_country, "ZA")
        self.assertEqual(refs[0].country, "KE")

    def test_a_country_with_no_rows_yields_no_reference(self):
        empty = pd.DataFrame(columns=["src_country", "dst_site", "dst_city",
                                      "dst_lat", "dst_lon", "dst_country", "n"])
        self.assertEqual(dst_reference.references_from_frame(empty), [])

    def test_deterministic_modal_site_on_ties(self):
        """When two sites have equal measurement count, the one sorting first
        by name wins. This determinism ensures reproducible far-arm positioning.
        The two candidate sites are given different dst_country values so the
        assertion also pins that server_country travels with the winning row,
        not with whichever row happens to sort first overall."""
        rows = pd.DataFrame([
            {"src_country": "KE", "dst_site": "zzz99", "dst_city": "Z",
             "dst_lat": 0.0, "dst_lon": 0.0, "dst_country": "ZZ", "n": 50},
            {"src_country": "KE", "dst_site": "aaa01", "dst_city": "A",
             "dst_lat": 1.0, "dst_lon": 1.0, "dst_country": "AA", "n": 50},
            # tie, aaa01 < zzz99 by name
        ])
        # Run multiple times to verify determinism across different input orders
        for _ in range(3):
            refs = dst_reference.references_from_frame(rows)
            self.assertEqual(len(refs), 1)
            self.assertEqual(refs[0].site, "aaa01", "Tie should be won by site name")
            self.assertAlmostEqual(refs[0].share, 0.5)
            self.assertEqual(refs[0].server_country, "AA")


def P(pid, lat, lon, asn=100, country="KE"):
    return atlas_api.Probe(id=pid, asn=asn, lat=lat, lon=lon, country=country)


def T(lat=-1.28, lon=36.82, country="KE"):
    return targets.Target(ip="1.2.3.4", country=country, stratum="responsive",
                          proxy_responsive=True, lat=lat, lon=lon, city="Nairobi")


class HaversineTests(unittest.TestCase):
    def test_zero_distance_to_itself(self):
        self.assertAlmostEqual(probe_sel.haversine_km(1.0, 2.0, 1.0, 2.0), 0.0)

    def test_known_distance_nairobi_to_johannesburg(self):
        km = probe_sel.haversine_km(-1.28, 36.82, -26.20, 28.05)
        self.assertAlmostEqual(km, 2927, delta=40)

    def test_near_antipodal_points_do_not_raise_domain_error(self):
        """Floating-point rounding near antipodes can make a > 1.0; haversine
        must handle this gracefully rather than raising math domain error."""
        km = probe_sel.haversine_km(-48.8228, 160.2975, 48.8228, -19.7025)
        self.assertTrue(19000 < km < 20200, f"Distance {km} out of antipode range")


class ProbeSelectionTests(unittest.TestCase):
    def test_near_arm_picks_the_closest_probes(self):
        pool = [P(1, -1.30, 36.80), P(2, 10.0, 36.8), P(3, -1.29, 36.83)]
        picks = probe_sel.select_near(T(), pool, n=2, load={})
        self.assertEqual({p.probe_id for p in picks}, {1, 3})

    def test_near_arm_prefers_a_different_asn_from_the_target(self):
        """An intra-AS path would not test the domestic path at all."""
        pool = [P(1, -1.281, 36.821, asn=3320), P(2, -1.40, 36.90, asn=999)]
        picks = probe_sel.select_near(T(), pool, n=1, load={}, target_asn=3320)
        self.assertEqual(picks[0].probe_id, 2)

    def test_probe_at_capacity_is_skipped(self):
        pool = [P(1, -1.30, 36.80), P(2, -1.31, 36.81)]
        picks = probe_sel.select_near(T(), pool, n=1,
                                      load={1: probe_sel.MAX_TARGETS_PER_PROBE})
        self.assertEqual(picks[0].probe_id, 2)

    def test_selection_records_distance(self):
        picks = probe_sel.select_near(T(), [P(1, -1.30, 36.80)], n=1, load={})
        self.assertGreater(picks[0].distance_km, 0)
        self.assertLess(picks[0].distance_km, 10)

    def test_fewer_probes_than_requested_returns_what_exists(self):
        """One-probe countries must degrade, not crash."""
        picks = probe_sel.select_near(T(), [P(1, -1.30, 36.80)], n=3, load={})
        self.assertEqual(len(picks), 1)

    def test_empty_pool_returns_empty(self):
        self.assertEqual(probe_sel.select_near(T(), [], n=2, load={}), [])

    def test_far_arm_picks_probes_near_the_mlab_server(self):
        ref = dst_reference.DstReference("KE", "jnb01", "Johannesburg",
                                         -26.20, 28.05, 0.9,
                                         server_country="ZA")
        pool = [P(10, -26.21, 28.06, country="ZA"), P(11, 52.4, 4.9, country="NL")]
        picks = probe_sel.select_far(ref, pool, n=1, load={})
        self.assertEqual(picks[0].probe_id, 10)

    def test_arms_are_labelled(self):
        near = probe_sel.select_near(T(), [P(1, -1.30, 36.80)], n=1, load={})
        ref = dst_reference.DstReference("KE", "jnb01", "Johannesburg",
                                         -26.20, 28.05, 0.9,
                                         server_country="ZA")
        far = probe_sel.select_far(ref, [P(10, -26.21, 28.06)], n=1, load={})
        self.assertEqual(near[0].arm, "near")
        self.assertEqual(far[0].arm, "far")

    def test_load_is_mutated_so_the_cap_holds_across_calls(self):
        pool = [P(1, -1.30, 36.80)]
        load = {}
        probe_sel.select_near(T(), pool, n=1, load=load)
        probe_sel.select_near(T(), pool, n=1, load=load)
        self.assertEqual(load[1], 2)

    def test_deterministic_tie_breaking_on_distance(self):
        """When two probes are equidistant, the one with the lower ID wins.
        This ensures reproducible behavior across runs."""
        pool = [P(3, -1.30, 36.80), P(1, -1.30, 36.80), P(2, -1.30, 36.80)]
        picks = probe_sel.select_near(T(), pool, n=1, load={})
        self.assertEqual(picks[0].probe_id, 1, "Lower probe ID should win tie")
        # Verify again to ensure determinism
        picks2 = probe_sel.select_near(T(), pool, n=1, load={})
        self.assertEqual(picks2[0].probe_id, 1, "Same probe should win again")

    def test_same_asn_probe_returned_when_only_candidate(self):
        """When a same-ASN probe is the only option, it is returned (demoted,
        not excluded). Critical for single-probe countries like Malawi."""
        pool = [P(1, -1.30, 36.80, asn=3320)]
        picks = probe_sel.select_near(T(), pool, n=1, load={}, target_asn=3320)
        self.assertEqual(len(picks), 1)
        self.assertEqual(picks[0].probe_id, 1)


#: 45 probes per country x MAX_TARGETS_PER_PROBE(50) = 2,250 probe-slots,
#: comfortably above the 1,200 slots a fully-provisioned 200-target stage 2
#: needs (3 near + 3 far per target). A pool of 5, as this used to be, made
#: the 200-target cap and credit tests measure pool exhaustion instead of
#: the cap and the arithmetic they are named for.
#:
#: "ZA" is the far arm's pool now, not a spare -- build_refs()'s KE
#: reference has server_country="ZA" (M-Lab measured KE from Johannesburg),
#: so a fully-provisioned KE campaign draws near picks from "KE" and far
#: picks from "ZA".
def build_pools():
    return {
        "KE": [P(i, -1.28 + i / 1000, 36.82) for i in range(1, 46)],
        "ZA": [P(100 + i, -26.20, 28.05 + i / 1000, country="ZA")
               for i in range(1, 46)],
    }


def build_refs():
    return {"KE": dst_reference.DstReference("KE", "jnb01", "Johannesburg",
                                             -26.20, 28.05, 0.9,
                                             server_country="ZA")}


class CampaignTests(unittest.TestCase):
    def test_stage1_gives_every_target_two_probes_per_arm(self):
        tgts = [T() for _ in range(3)]
        c = camp.build_stage1(tgts, build_pools(), build_refs())
        for a in c.assignments:
            self.assertEqual(sum(p.arm == "near" for p in a.picks), 2)
            self.assertEqual(sum(p.arm == "far" for p in a.picks), 2)

    def test_far_arm_draws_from_the_servers_country_not_the_targets(self):
        """The defect this whole fix exists for: before, both arms drew
        from ``probe_pools[t.country]``, so "far" was actually just the
        target-country probe nearest the server's coordinates -- never
        foreign at all, and the vantage contrast came out near zero by
        construction. Here country A's pool and country B's pool sit at
        very different coordinates on purpose, so a wrong-pool draw is
        obviously wrong (it would pick the only nearby probe, A's, for
        BOTH arms) rather than merely a formality that distance-sorting
        could paper over."""
        # Two probes per pool: stage 1 asks for STAGE1_PROBES_PER_ARM=2 per
        # arm, so a pool of only 1 would register as "degraded" (pool
        # partly exhausted) for a reason unrelated to what this test is
        # isolating -- which pool each arm draws from.
        ref = dst_reference.DstReference(
            "A", "srv01", "ServerCity", 50.0, 10.0, 1.0, server_country="B")
        pools = {
            "A": [P(1, -1.28, 36.82, country="A"),      # near Nairobi
                  P(3, -1.29, 36.83, country="A")],
            "B": [P(2, 50.0, 10.0, country="B"),         # at the server
                  P(4, 50.01, 10.01, country="B")],
        }
        t = targets.Target(ip="9.9.9.9", country="A", stratum="responsive",
                           proxy_responsive=True, lat=-1.28, lon=36.82, city="")
        c = camp.build_stage1([t], pools, {"A": ref})
        self.assertEqual(len(c.assignments), 1)
        picks = c.assignments[0].picks
        near_ids = {p.probe_id for p in picks if p.arm == "near"}
        far_ids = {p.probe_id for p in picks if p.arm == "far"}
        self.assertEqual(near_ids, {1, 3})
        self.assertEqual(far_ids, {2, 4})
        # Nothing dropped/degraded/uncovered: both pools are provisioned,
        # they are just different pools.
        self.assertEqual(c.dropped, {})
        self.assertEqual(c.degraded, {})
        self.assertEqual(c.no_far_coverage, {})

    def test_server_country_with_no_probe_pool_yields_no_far_arm(self):
        """When the far arm's server country has zero Atlas coverage, the
        far arm cannot exist -- a structural gap (no Atlas coverage where
        M-Lab measured from), not pool exhaustion. It must be counted
        separately from `degraded` and must not silently look like a
        fully-provisioned campaign."""
        # Two probes in "A" so the near arm is fully provisioned
        # (STAGE1_PROBES_PER_ARM=2) and cannot itself register as
        # "degraded" -- isolating the missing-"B"-pool structural gap as
        # the only thing under test.
        ref = dst_reference.DstReference(
            "A", "srv01", "ServerCity", 50.0, 10.0, 1.0, server_country="B")
        pools = {"A": [P(1, -1.28, 36.82, country="A"),
                      P(3, -1.29, 36.83, country="A")]}  # no "B" pool at all
        t = targets.Target(ip="9.9.9.9", country="A", stratum="responsive",
                           proxy_responsive=True, lat=-1.28, lon=36.82, city="")
        c = camp.build_stage1([t], pools, {"A": ref})
        self.assertEqual(len(c.assignments), 1)
        picks = c.assignments[0].picks
        self.assertEqual(sum(p.arm == "near" for p in picks), 2)
        self.assertEqual(sum(p.arm == "far" for p in picks), 0)
        self.assertEqual(c.no_far_coverage, {"A": 1})
        # Structural gap, not "partly exhausted": must not double-count
        # into degraded.
        self.assertEqual(c.degraded, {})
        self.assertEqual(c.dropped, {})
        v = credits.check_budget(c.credits(), balance=100_000)
        text = camp.render_plan(c, v)
        self.assertIn("no far arm", text.lower())
        self.assertIn("A", text)

    def test_stage1_for_1125_targets_costs_13500_credits(self):
        c = camp.Campaign(stage=1, assignments=[], specs=[
            credits.MeasurementSpec("ping", n_probes=2, n_targets=1125),
            credits.MeasurementSpec("ping", n_probes=2, n_targets=1125),
        ])
        self.assertEqual(c.credits(), 13_500)

    def test_stage1_through_build_stage1_for_1125_targets_costs_13500_credits(self):
        """The 13,500-credit headline must be exercised through the real
        _assign path (build_stage1), not only asserted against a hand-built
        Campaign that bypasses spec construction entirely -- a future
        change to build_stage1's spec-building could drift this number
        with nothing failing otherwise. Mirrors
        test_stage2_for_200_targets_costs_79200_credits, which already goes
        through build_stage2.

        1,125 targets x 2 near picks (from "KE") + 2 far picks (from "ZA",
        build_refs()'s server_country for KE) = 2,250 probe-slots needed per
        pool; MAX_TARGETS_PER_PROBE=50 means >=45 probes are required per
        pool, so each pool here uses 100 for headroom -- enough that
        nothing is dropped or degraded, which is asserted explicitly so a
        fixture regression can't silently turn this into a partial-coverage
        test instead. Both pools are required now that near and far draw
        from different countries -- a "KE"-only pool would starve the far
        arm entirely and turn this into a no_far_coverage test instead of
        the fully-provisioned one it is named for.
        """
        pools = {
            "KE": [P(i, -1.28 + i / 1000, 36.82) for i in range(1, 101)],
            "ZA": [P(1000 + i, -26.20, 28.05 + i / 1000, country="ZA")
                   for i in range(1, 101)],
        }
        tgts = [T() for _ in range(1125)]
        c = camp.build_stage1(tgts, pools, build_refs())
        self.assertEqual(len(c.assignments), 1125)
        self.assertEqual(c.dropped, {})
        self.assertEqual(c.degraded, {})
        self.assertEqual(c.no_far_coverage, {})
        self.assertEqual(c.credits(), 13_500)

    def test_stage2_for_200_targets_costs_79200_credits(self):
        c = camp.build_stage2([T() for _ in range(200)], [],
                              build_pools(), build_refs())
        self.assertEqual(c.credits(), 79_200)

    def test_stage2_is_capped_at_200_targets(self):
        c = camp.build_stage2([T() for _ in range(500)], [],
                              build_pools(), build_refs())
        self.assertEqual(len(c.assignments), 200)

    def test_stage2_includes_the_agreeing_control_sample(self):
        c = camp.build_stage2([T() for _ in range(10)], [T() for _ in range(10)],
                              build_pools(), build_refs())
        self.assertEqual(len(c.assignments), 20)

    def test_a_target_with_no_probes_is_dropped_not_assigned_zero(self):
        c = camp.build_stage1([T(country="RW")], {"RW": []}, {})
        self.assertEqual(c.assignments, [])

    def test_render_plan_shows_the_cost_and_the_guard_verdict(self):
        c = camp.build_stage1([T()], build_pools(), build_refs())
        v = credits.check_budget(c.credits(), balance=100_000)
        text = camp.render_plan(c, v)
        self.assertIn("credits", text.lower())
        self.assertIn("100,000", text)

    def test_render_plan_never_contains_the_api_key(self):
        c = camp.build_stage1([T()], build_pools(), build_refs())
        v = credits.check_budget(c.credits(), balance=100_000)
        self.assertNotIn("RIPE_ATLAS_KEY", camp.render_plan(c, v))

    def test_stage1_and_stage2_have_independent_probe_load(self):
        """_assign must build a fresh `load` dict per call. If stage 1 and
        stage 2 shared one, stage 2 would inherit stage 1's usage counts and
        could starve a thin probe pool that stage 1 had already exhausted.
        A single KE probe with MAX_TARGETS_PER_PROBE targets saturates it in
        stage 1; if load leaked, stage 2 would find it unusable and could
        drop the target instead of assigning it."""
        from pingability.atlas import MAX_TARGETS_PER_PROBE

        pools = {"KE": [P(1, -1.28, 36.82)]}
        refs = {}
        stage1_targets = [T() for _ in range(MAX_TARGETS_PER_PROBE)]
        s1 = camp.build_stage1(stage1_targets, pools, refs)
        self.assertEqual(len(s1.assignments), MAX_TARGETS_PER_PROBE)

        s2 = camp.build_stage2([T()], [], pools, refs)
        self.assertEqual(len(s2.assignments), 1)
        # The lone probe is capped at 1 pick regardless of per-arm count
        # (there is only one probe in the pool); what matters here is that
        # it was picked at all, which only happens with a fresh load.
        self.assertEqual(len(s2.assignments[0].picks), 1)

    def test_dropped_targets_are_recorded_per_country(self):
        """A target with no usable probes at all is dropped, and the drop
        is countable per country rather than silently disappearing."""
        c = camp.build_stage1(
            [T(country="RW"), T(country="RW")], {"RW": []}, {})
        self.assertEqual(c.assignments, [])
        self.assertEqual(c.dropped, {"RW": 2})

    def test_degraded_targets_are_recorded_per_country(self):
        """A target that gets assigned fewer probes than the stage asked
        for (pool partly exhausted) is still assigned, but counted as
        degraded rather than passing for fully-provisioned."""
        pools = {"KE": [P(1, -1.28, 36.82)]}  # 1 probe, stage 1 wants 2/arm
        c = camp.build_stage1([T()], pools, {})
        self.assertEqual(len(c.assignments), 1)
        self.assertEqual(c.degraded, {"KE": 1})

    def test_fully_provisioned_campaign_has_no_dropped_or_degraded(self):
        c = camp.build_stage1([T() for _ in range(3)], build_pools(),
                              build_refs())
        self.assertEqual(c.dropped, {})
        self.assertEqual(c.degraded, {})
        self.assertEqual(c.no_far_coverage, {})

    def test_dropped_and_degraded_are_independent_per_country(self):
        pools = {"KE": [P(1, -1.28, 36.82)], "RW": []}
        c = camp.build_stage1([T(), T(country="RW")], pools, {})
        self.assertEqual(len(c.assignments), 1)
        self.assertEqual(c.degraded, {"KE": 1})
        self.assertEqual(c.dropped, {"RW": 1})

    def test_render_plan_shows_dropped_and_degraded_when_present(self):
        pools = {"KE": [P(1, -1.28, 36.82)], "RW": []}
        c = camp.build_stage1([T(), T(country="RW")], pools, {})
        v = credits.check_budget(c.credits(), balance=100_000)
        text = camp.render_plan(c, v)
        self.assertIn("dropped", text.lower())
        self.assertIn("degraded", text.lower())
        self.assertIn("RW", text)
        self.assertIn("KE", text)

    def test_render_plan_omits_dropped_and_degraded_when_absent(self):
        c = camp.build_stage1([T()], build_pools(), build_refs())
        v = credits.check_budget(c.credits(), balance=100_000)
        text = camp.render_plan(c, v)
        self.assertNotIn("dropped", text.lower())
        self.assertNotIn("degraded", text.lower())

    def test_credits_reflect_actual_assigned_picks_not_the_full_request(self):
        """A single-probe pool can only ever give one near pick per target,
        never the 2 stage 1 asks for, and no far pick (no reference is
        passed). The cost must be priced off that 1 real pick, not off
        per_arm x n_targets pretending both arms were fully assigned."""
        pools = {"KE": [P(1, -1.28, 36.82)]}
        c = camp.build_stage1([T()], pools, {})
        self.assertEqual(len(c.assignments[0].picks), 1)
        self.assertEqual(c.credits(), credits.PING_CREDITS_PER_RESULT)

    def test_stage2_credits_reflect_actual_picks_when_pool_is_exhausted(self):
        """Same principle as above, for stage 2's mixed ping/traceroute
        spec list: a pool that cannot supply 3 probes/arm must not be
        priced as if it could."""
        pools = {"KE": [P(1, -1.28, 36.82), P(2, -1.29, 36.83)]}  # 2 probes
        c = camp.build_stage2([T()], [], pools, {})
        n_picks = len(c.assignments[0].picks)
        self.assertEqual(n_picks, 2)  # capped by pool size, not per_arm=3
        expected = n_picks * (credits.TRACEROUTE_CREDITS_PER_RESULT
                              + credits.PING_CREDITS_PER_RESULT * 12)
        self.assertEqual(c.credits(), expected)


class SubmitTests(unittest.TestCase):
    def setUp(self):
        self.campaign = camp.build_stage1([T()], build_pools(), build_refs())
        self.posted = []

        def poster(payload):
            self.posted.append(payload)
            return {"measurements": [12345]}

        self.poster = poster

    def test_refuses_when_the_guard_refuses(self):
        refused = credits.check_budget(estimate=99_999, balance=1_000)
        with self.assertRaises(sub.SubmissionRefused):
            sub.submit_campaign(self.campaign, refused, client=None,
                                confirm=True, poster=self.poster)
        self.assertEqual(self.posted, [])

    def test_refuses_without_explicit_confirmation(self):
        ok = credits.check_budget(estimate=10, balance=100_000)
        with self.assertRaises(sub.SubmissionRefused):
            sub.submit_campaign(self.campaign, ok, client=None,
                                confirm=False, poster=self.poster)
        self.assertEqual(self.posted, [])

    def test_submits_when_allowed_and_confirmed(self):
        ok = credits.check_budget(estimate=10, balance=100_000)
        out = sub.submit_campaign(self.campaign, ok, client=None,
                                  confirm=True, poster=self.poster)
        self.assertTrue(len(self.posted) > 0)
        self.assertIn("measurement_id", out.columns)

    def test_definitions_are_one_off_not_recurring_in_stage1(self):
        for d in sub.measurement_definitions(self.campaign):
            self.assertTrue(d["payload"]["is_oneoff"])

    def test_definitions_carry_the_right_probe_ids(self):
        defs = sub.measurement_definitions(self.campaign)
        ids = {int(i) for d in defs
               for i in d["payload"]["probes"][0]["value"].split(",")}
        expected = {p.probe_id for a in self.campaign.assignments
                    for p in a.picks}
        self.assertEqual(ids, expected)

    def test_definitions_use_ipv4(self):
        for d in sub.measurement_definitions(self.campaign):
            self.assertEqual(d["payload"]["definitions"][0]["af"], 4)

    def test_each_definition_is_tagged_near_or_far(self):
        for d in sub.measurement_definitions(self.campaign):
            self.assertIn(d["arm"], ("near", "far"))

    def test_submitted_rows_carry_arm_and_probe_ids(self):
        """Without these, compare() cannot tell near from far and the 2x2
        collapses to a single 'unknown' bucket with NaN effects."""
        ok = credits.check_budget(estimate=10, balance=100_000)
        out = sub.submit_campaign(self.campaign, ok, client=None,
                                  confirm=True, poster=self.poster)
        self.assertIn("arm", out.columns)
        self.assertIn("probe_ids", out.columns)
        self.assertTrue(set(out["arm"]) <= {"near", "far"})
        self.assertTrue(all(out["probe_ids"].str.len() > 0))

    def test_stage2_recurring_ping_stops_after_the_priced_number_of_runs(self):
        """A stage-2 ping is an interval measurement, not one-off. With no
        stop_time, Atlas keeps billing it forever, while the credit model
        only prices camp.STAGE2_PING_RUNS of them -- the guard cannot catch
        this because it only checks the estimate before submission, and the
        estimate is correct; the runaway happens after the gate. Only
        stage-2 fixtures exercise this -- setUp's campaign is stage 1 and
        never recurs at all, which is exactly why the missing bound went
        unexercised the first time."""
        stage2 = camp.build_stage2([T()], [], build_pools(), build_refs())
        fixed_now = 1_700_000_000
        pings = [d for d in sub.measurement_definitions(stage2, now=fixed_now)
                 if d["payload"]["definitions"][0]["type"] == "ping"]
        self.assertTrue(pings, "stage 2 must produce at least one ping definition")
        for d in pings:
            payload = d["payload"]
            self.assertIn("stop_time", payload)
            self.assertIn("start_time", payload)
            self.assertGreater(payload["stop_time"], payload["start_time"])
            interval = payload["definitions"][0]["interval"]
            expected_span = (camp.STAGE2_PING_RUNS - 1) * interval
            actual_span = payload["stop_time"] - payload["start_time"]
            self.assertGreaterEqual(actual_span, expected_span)
            self.assertLessEqual(actual_span - expected_span,
                                 sub.STAGE2_PING_STOP_MARGIN_SECONDS)

    def test_confirm_must_be_the_literal_true_not_merely_truthy(self):
        """The confirm gate is the one thing standing between a typo and
        real money -- a truthy non-bool (a stray '1' or a non-empty string
        out of an argument parser) must not be able to authorise a spend."""
        ok = credits.check_budget(estimate=10, balance=100_000)
        for bad_confirm in ("yes", 1, ["confirm"]):
            with self.assertRaises(sub.SubmissionRefused):
                sub.submit_campaign(self.campaign, ok, client=None,
                                    confirm=bad_confirm, poster=self.poster)
        self.assertEqual(self.posted, [])

    def test_mid_loop_poster_failure_preserves_already_created_rows(self):
        """A poster raising partway through must not strand already-created
        measurements with no record: they may already be spending credits,
        and the caller needs .created to know what exists and cancel it
        instead of retrying the whole campaign (which would double-submit
        the ones that already succeeded)."""
        campaign = camp.build_stage1([T(), T()], build_pools(), build_refs())
        calls = []

        def flaky(payload):
            calls.append(payload)
            if len(calls) > 2:
                raise RuntimeError("network blip")
            return {"measurements": [100 + len(calls)]}

        ok = credits.check_budget(estimate=10, balance=100_000)
        with self.assertRaises(sub.SubmissionInterrupted) as ctx:
            sub.submit_campaign(campaign, ok, client=None, confirm=True,
                                poster=flaky)
        self.assertIsInstance(ctx.exception.__cause__, RuntimeError)
        created = ctx.exception.created
        self.assertEqual(set(created["measurement_id"]), {101, 102})

    def test_response_missing_measurements_key_raises_not_silently_drops(self):
        """A response shaped unlike anything expected is still a response to
        a request that may have spent credits -- recording nothing and
        raising nothing would be losing the receipt."""
        def malformed(payload):
            return {"unexpected": "shape"}

        ok = credits.check_budget(estimate=10, balance=100_000)
        with self.assertRaises(sub.SubmissionInterrupted):
            sub.submit_campaign(self.campaign, ok, client=None, confirm=True,
                                poster=malformed)

    def test_response_with_empty_measurements_list_is_not_an_error(self):
        """The key being present and empty is a legitimate, understood
        response (nothing created for this definition) -- unlike the key
        being absent altogether, it must not raise."""
        def empty(payload):
            return {"measurements": []}

        ok = credits.check_budget(estimate=10, balance=100_000)
        out = sub.submit_campaign(self.campaign, ok, client=None,
                                  confirm=True, poster=empty)
        self.assertEqual(len(out), 0)


class CollectTests(unittest.TestCase):
    def test_ping_with_replies_is_responsive(self):
        """Minimum RTT is neither first nor last, verifying min() not rtts[0] or rtts[-1]."""
        row = collect.parse_ping_result({
            "msm_id": 1, "prb_id": 2, "dst_addr": "1.2.3.4", "timestamp": 100,
            "result": [{"rtt": 15.0}, {"rtt": 12.0}, {"rtt": 13.0}]})
        self.assertTrue(row["responded"])
        self.assertAlmostEqual(row["rtt_ms"], 12.0)

    def test_ping_with_only_timeouts_is_not_responsive(self):
        row = collect.parse_ping_result({
            "msm_id": 1, "prb_id": 2, "dst_addr": "1.2.3.4", "timestamp": 100,
            "result": [{"x": "*"}, {"x": "*"}, {"x": "*"}]})
        self.assertFalse(row["responded"])
        self.assertIsNone(row["rtt_ms"])

    def test_ping_with_one_reply_out_of_three_is_responsive(self):
        """Any reply proves the host answers; rate is a separate question."""
        row = collect.parse_ping_result({
            "msm_id": 1, "prb_id": 2, "dst_addr": "1.2.3.4", "timestamp": 100,
            "result": [{"x": "*"}, {"rtt": 40.0}, {"x": "*"}]})
        self.assertTrue(row["responded"])

    def test_traceroute_reaching_the_destination_is_responsive(self):
        row = collect.parse_traceroute_result({
            "msm_id": 3, "prb_id": 4, "dst_addr": "1.2.3.4", "timestamp": 100,
            "result": [
                {"hop": 1, "result": [{"from": "10.0.0.1", "rtt": 1.0}]},
                {"hop": 2, "result": [{"from": "1.2.3.4", "rtt": 30.0}]}]})
        self.assertTrue(row["responded"])
        self.assertAlmostEqual(row["rtt_ms"], 30.0)

    def test_traceroute_reaching_the_destination_captures_rtt(self):
        """RTT from destination hop is captured; earlier hops ignored."""
        row = collect.parse_traceroute_result({
            "msm_id": 3, "prb_id": 4, "dst_addr": "1.2.3.4", "timestamp": 100,
            "result": [
                {"hop": 1, "result": [{"from": "10.0.0.1", "rtt": 1.0}]},
                {"hop": 2, "result": [{"from": "1.2.3.4", "rtt": 30.0}]},
                {"hop": 3, "result": [{"from": "5.6.7.8", "rtt": 40.0}]}]})
        self.assertTrue(row["responded"])
        self.assertAlmostEqual(row["rtt_ms"], 30.0)

    def test_traceroute_stopping_short_is_not_responsive(self):
        row = collect.parse_traceroute_result({
            "msm_id": 3, "prb_id": 4, "dst_addr": "1.2.3.4", "timestamp": 100,
            "result": [
                {"hop": 1, "result": [{"from": "10.0.0.1", "rtt": 1.0}]},
                {"hop": 2, "result": [{"x": "*"}]}]})
        self.assertFalse(row["responded"])

    def test_collect_builds_one_row_per_probe_result(self):
        def fetcher(mid):
            return [{"msm_id": mid, "prb_id": p, "dst_addr": "1.2.3.4",
                     "timestamp": 1, "type": "ping",
                     "result": [{"rtt": 1.0}]} for p in (1, 2)]

        df = collect.collect([10, 11], fetcher)
        self.assertEqual(len(df), 4)
        self.assertEqual(set(df["measurement_id"]), {10, 11})

    def test_collect_tolerates_a_measurement_with_no_results(self):
        df = collect.collect([10], lambda mid: [])
        self.assertTrue(df.empty)
        self.assertIn("responded", df.columns)

    def test_ping_missing_msm_id_raises_malformed_response_error(self):
        """Missing identity field raises, not silently converts to None."""
        with self.assertRaises(atlas_api.MalformedResponseError):
            collect.parse_ping_result({
                "prb_id": 2, "dst_addr": "1.2.3.4", "timestamp": 100,
                "result": [{"rtt": 10.0}]})

    def test_ping_missing_prb_id_raises_malformed_response_error(self):
        """Missing probe_id raises, not silently converts to None."""
        with self.assertRaises(atlas_api.MalformedResponseError):
            collect.parse_ping_result({
                "msm_id": 1, "dst_addr": "1.2.3.4", "timestamp": 100,
                "result": [{"rtt": 10.0}]})

    def test_ping_missing_dst_addr_raises_malformed_response_error(self):
        """Missing target address raises, not silently converts to None."""
        with self.assertRaises(atlas_api.MalformedResponseError):
            collect.parse_ping_result({
                "msm_id": 1, "prb_id": 2, "timestamp": 100,
                "result": [{"rtt": 10.0}]})

    def test_ping_missing_timestamp_raises_malformed_response_error(self):
        """Missing timestamp raises, not silently converts to None."""
        with self.assertRaises(atlas_api.MalformedResponseError):
            collect.parse_ping_result({
                "msm_id": 1, "prb_id": 2, "dst_addr": "1.2.3.4",
                "result": [{"rtt": 10.0}]})

    def test_ping_missing_result_field_raises_malformed_response_error(self):
        """Missing 'result' field raises; present-but-empty is valid."""
        with self.assertRaises(atlas_api.MalformedResponseError):
            collect.parse_ping_result({
                "msm_id": 1, "prb_id": 2, "dst_addr": "1.2.3.4", "timestamp": 100})

    def test_ping_with_empty_result_is_valid_non_response(self):
        """Empty 'result' field is legitimate non-response, not malformed."""
        row = collect.parse_ping_result({
            "msm_id": 1, "prb_id": 2, "dst_addr": "1.2.3.4", "timestamp": 100,
            "result": []})
        self.assertFalse(row["responded"])
        self.assertIsNone(row["rtt_ms"])

    def test_traceroute_missing_result_field_raises_malformed_response_error(self):
        """Missing 'result' field raises; present-but-empty is valid."""
        with self.assertRaises(atlas_api.MalformedResponseError):
            collect.parse_traceroute_result({
                "msm_id": 3, "prb_id": 4, "dst_addr": "1.2.3.4", "timestamp": 100})

    def test_traceroute_with_empty_result_is_valid_non_response(self):
        """Empty 'result' field is legitimate non-response, not malformed."""
        row = collect.parse_traceroute_result({
            "msm_id": 3, "prb_id": 4, "dst_addr": "1.2.3.4", "timestamp": 100,
            "result": []})
        self.assertFalse(row["responded"])
        self.assertIsNone(row["rtt_ms"])


class CompareTests(unittest.TestCase):
    def test_wilson_interval_brackets_the_point_estimate(self):
        lo, hi = compare.wilson_ci(25, 50)
        self.assertLess(lo, 0.5)
        self.assertGreater(hi, 0.5)

    def test_wilson_interval_is_bounded_by_zero_and_one(self):
        lo, hi = compare.wilson_ci(0, 10)
        self.assertGreaterEqual(lo, 0.0)
        self.assertLessEqual(hi, 1.0)

    def test_wilson_interval_narrows_as_n_grows(self):
        narrow = compare.wilson_ci(500, 1000)
        wide = compare.wilson_ci(5, 10)
        self.assertLess(narrow[1] - narrow[0], wide[1] - wide[0])

    def test_wilson_interval_at_p_equals_one_stays_in_bounds(self):
        lo, hi = compare.wilson_ci(10, 10)
        self.assertGreaterEqual(lo, 0.0)
        self.assertLessEqual(hi, 1.0)
        self.assertLess(lo, 1.0)

    def test_wilson_interval_on_empty_sample_is_the_full_unit_interval(self):
        lo, hi = compare.wilson_ci(0, 0)
        self.assertEqual((lo, hi), (0.0, 1.0))

    def test_agreement_counts_matching_verdicts(self):
        cells = pd.DataFrame([
            {"country": "KE", "arm": "near", "kind": "ping",
             "proxy_responsive": True, "atlas_responded": True},
            {"country": "KE", "arm": "near", "kind": "ping",
             "proxy_responsive": False, "atlas_responded": True},
        ])
        a = compare.agreement(cells)
        self.assertAlmostEqual(a.iloc[0]["agreement"], 0.5)

    def test_agreement_carries_a_wilson_interval(self):
        cells = pd.DataFrame([
            {"country": "KE", "arm": "near", "kind": "ping",
             "proxy_responsive": True, "atlas_responded": True},
            {"country": "KE", "arm": "near", "kind": "ping",
             "proxy_responsive": False, "atlas_responded": True},
        ])
        a = compare.agreement(cells)
        self.assertIn("ci_low", a.columns)
        self.assertIn("ci_high", a.columns)
        self.assertLessEqual(a.iloc[0]["ci_low"], a.iloc[0]["agreement"])
        self.assertGreaterEqual(a.iloc[0]["ci_high"], a.iloc[0]["agreement"])

    def test_agreement_on_empty_cells_does_not_crash(self):
        cells = pd.DataFrame(columns=["country", "arm", "kind",
                                      "proxy_responsive", "atlas_responded"])
        a = compare.agreement(cells)
        self.assertEqual(len(a), 0)

    def test_vantage_effect_is_near_minus_far(self):
        cells = pd.DataFrame([
            {"country": "KE", "arm": "near", "kind": "ping",
             "proxy_responsive": False, "atlas_responded": True},
            {"country": "KE", "arm": "far", "kind": "ping",
             "proxy_responsive": False, "atlas_responded": False},
        ])
        eff = compare.effects(cells)
        self.assertAlmostEqual(eff["vantage"], 1.0)

    def test_protocol_effect_is_ping_minus_traceroute(self):
        cells = pd.DataFrame([
            {"country": "KE", "arm": "near", "kind": "ping",
             "proxy_responsive": False, "atlas_responded": True},
            {"country": "KE", "arm": "near", "kind": "traceroute",
             "proxy_responsive": False, "atlas_responded": False},
        ])
        eff = compare.effects(cells)
        self.assertAlmostEqual(eff["protocol"], 1.0)

    def test_effects_on_empty_cells_does_not_crash(self):
        cells = pd.DataFrame(columns=["country", "arm", "kind",
                                      "proxy_responsive", "atlas_responded"])
        eff = compare.effects(cells)
        self.assertTrue(math.isnan(eff["vantage"]))
        self.assertTrue(math.isnan(eff["protocol"]))

    def test_build_cells_maps_probe_to_arm_via_picks(self):
        """Without picks feeding the (measurement, probe)->arm map, every
        row lands in one 'unknown' bucket and both main effects go NaN --
        this is the guard against that silently-empty deliverable."""
        t = targets.Target(ip="1.2.3.4", country="KE", stratum="responsive",
                           proxy_responsive=True, lat=0.0, lon=0.0,
                           city="Nairobi")
        picks = [probe_sel.ProbePick(probe_id=111, arm="near",
                                     distance_km=1.0, asn=None,
                                     measurement_id=1)]
        results = pd.DataFrame([{
            "measurement_id": 1, "probe_id": 111, "target": "1.2.3.4",
            "kind": "ping", "responded": True, "rtt_ms": 10.0,
            "timestamp": 0}])
        cells = compare.build_cells(results, [t], picks)
        self.assertEqual(len(cells), 1)
        self.assertEqual(cells.iloc[0]["arm"], "near")
        self.assertEqual(cells.iloc[0]["country"], "KE")

    def test_build_cells_disambiguates_same_probe_id_across_arms_by_measurement(self):
        """Near and far probe pools can legitimately coincide -- e.g.
        Mongolia has a domestic M-Lab site (uln10076), so its near and far
        arms can both draw from the Mongolian pool and a single probe_id
        can genuinely appear in both arms. Keying the probe->arm map by
        probe_id alone (the pre-fix behaviour) would let one arm's entry
        silently overwrite the other's, misattributing every result from
        that probe to a single arm. Keying by (measurement_id, probe_id)
        -- unambiguous, since one Atlas measurement is exactly one
        (target, arm, kind) -- keeps them apart."""
        t1 = targets.Target(ip="1.1.1.1", country="MN", stratum="responsive",
                            proxy_responsive=True, lat=0.0, lon=0.0, city="")
        t2 = targets.Target(ip="2.2.2.2", country="MN", stratum="responsive",
                            proxy_responsive=True, lat=0.0, lon=0.0, city="")
        picks = [
            probe_sel.ProbePick(probe_id=77, arm="near", distance_km=1.0,
                                asn=None, measurement_id=1),
            probe_sel.ProbePick(probe_id=77, arm="far", distance_km=1.0,
                                asn=None, measurement_id=2),
        ]
        results = pd.DataFrame([
            {"measurement_id": 1, "probe_id": 77, "target": "1.1.1.1",
             "kind": "ping", "responded": True, "rtt_ms": 1.0, "timestamp": 0},
            {"measurement_id": 2, "probe_id": 77, "target": "2.2.2.2",
             "kind": "ping", "responded": False, "rtt_ms": None, "timestamp": 0},
        ])
        cells = compare.build_cells(results, [t1, t2], picks)
        near_row = cells[cells["atlas_responded"]].iloc[0]
        far_row = cells[~cells["atlas_responded"]].iloc[0]
        self.assertEqual(near_row["arm"], "near")
        self.assertEqual(far_row["arm"], "far")

    def test_build_cells_result_for_unknown_target_is_dropped(self):
        """A result for a target not in the sample is not silently
        attributed to some country -- it is dropped."""
        results = pd.DataFrame([{
            "measurement_id": 1, "probe_id": 111, "target": "9.9.9.9",
            "kind": "ping", "responded": True, "rtt_ms": 10.0,
            "timestamp": 0}])
        cells = compare.build_cells(results, [], [])
        self.assertEqual(len(cells), 0)

    def test_build_cells_with_no_picks_falls_back_to_unknown_arm(self):
        """The documented failure mode when picks is empty: rows land in
        'unknown', which effects() then excludes -- NaN, not a wrong
        number."""
        t = targets.Target(ip="1.2.3.4", country="KE", stratum="responsive",
                           proxy_responsive=True, lat=0.0, lon=0.0,
                           city="Nairobi")
        results = pd.DataFrame([{
            "measurement_id": 1, "probe_id": 111, "target": "1.2.3.4",
            "kind": "ping", "responded": True, "rtt_ms": 10.0,
            "timestamp": 0}])
        cells = compare.build_cells(results, [t], [])
        self.assertEqual(cells.iloc[0]["arm"], "unknown")
        eff = compare.effects(cells)
        self.assertTrue(math.isnan(eff["vantage"]))

    def test_never_observed_targets_are_excluded_from_agreement(self):
        """A target the proxy never measured must not be scored as a
        proxy false negative just because NA collapsed to False."""
        # ``month`` is required now: never_observed_ips scopes to the latest
        # month, matching plan_targets. The real pingability parquet always
        # carries it; this fixture used to omit it.
        df = pd.DataFrame([
            # never observed: n_ip_known == 0
            {"src": "1.1.1.1", "src_country": "KE", "n_ip_known": 0,
             "n_reach_ip": 0, "month": pd.Timestamp("2026-09-01")},
            # confirmed unresponsive: observed, just failed
            {"src": "2.2.2.2", "src_country": "KE", "n_ip_known": 4,
             "n_reach_ip": 0, "month": pd.Timestamp("2026-09-01")},
        ])
        never_observed = compare.never_observed_ips(df)
        self.assertIn("1.1.1.1", never_observed)
        self.assertNotIn("2.2.2.2", never_observed)

        t1 = targets.Target(ip="1.1.1.1", country="KE", stratum="persistent",
                            proxy_responsive=False, lat=0.0, lon=0.0, city="")
        t2 = targets.Target(ip="2.2.2.2", country="KE", stratum="persistent",
                            proxy_responsive=False, lat=0.0, lon=0.0, city="")
        # Same probe_id under two different measurement ids -- the mapping
        # must resolve both, not just the first one seen.
        picks = [
            probe_sel.ProbePick(probe_id=1, arm="near", distance_km=1.0,
                                asn=None, measurement_id=1),
            probe_sel.ProbePick(probe_id=1, arm="near", distance_km=1.0,
                                asn=None, measurement_id=2),
        ]
        results = pd.DataFrame([
            {"measurement_id": 1, "probe_id": 1, "target": "1.1.1.1",
             "kind": "ping", "responded": True, "rtt_ms": 1.0,
             "timestamp": 0},
            {"measurement_id": 2, "probe_id": 1, "target": "2.2.2.2",
             "kind": "ping", "responded": True, "rtt_ms": 1.0,
             "timestamp": 0},
        ])
        cells = compare.build_cells(results, [t1, t2], picks,
                                    never_observed=never_observed)
        a = compare.agreement(cells)
        # Only the confirmed-unresponsive target's disagreement should
        # count; the never-observed one must be excluded entirely.
        self.assertEqual(a.iloc[0]["n"], 1)
        self.assertAlmostEqual(a.iloc[0]["agreement"], 0.0)

    def test_markdown_names_the_excluded_countries(self):
        cells = pd.DataFrame([
            {"country": "KE", "arm": "near", "kind": "ping",
             "proxy_responsive": True, "atlas_responded": True}])
        md = compare.render_markdown(cells, compare.agreement(cells),
                                     compare.effects(cells),
                                     excluded=["RW", "MW"])
        self.assertIn("RW", md)
        self.assertIn("MW", md)

    def test_markdown_says_stage1_agreement_is_a_lower_bound(self):
        cells = pd.DataFrame([
            {"country": "KE", "arm": "near", "kind": "ping",
             "proxy_responsive": True, "atlas_responded": True}])
        md = compare.render_markdown(cells, compare.agreement(cells),
                                     compare.effects(cells), excluded=[])
        self.assertIn("lower bound", md.lower())

    def test_markdown_does_not_imply_a_country_league_table(self):
        cells = pd.DataFrame([
            {"country": "KE", "arm": "near", "kind": "ping",
             "proxy_responsive": True, "atlas_responded": True}])
        md = compare.render_markdown(cells, compare.agreement(cells),
                                     compare.effects(cells), excluded=[])
        self.assertIn("does not support ranking", md.lower())

    def test_markdown_contains_no_individual_ip(self):
        cells = pd.DataFrame([
            {"country": "KE", "arm": "near", "kind": "ping", "ip": "8.8.8.8",
             "proxy_responsive": True, "atlas_responded": True}])
        md = compare.render_markdown(cells, compare.agreement(cells),
                                     compare.effects(cells), excluded=[])
        self.assertNotIn("8.8.8.8", md)

    def test_markdown_on_empty_cells_is_coherent_not_nan_riddled(self):
        cells = pd.DataFrame(columns=["country", "arm", "kind",
                                      "proxy_responsive", "atlas_responded"])
        md = compare.render_markdown(cells, compare.agreement(cells),
                                     compare.effects(cells), excluded=[])
        self.assertIsInstance(md, str)
        self.assertNotIn("nan", md.lower())

    def test_render_markdown_does_not_print(self):
        cells = pd.DataFrame([
            {"country": "KE", "arm": "near", "kind": "ping",
             "proxy_responsive": True, "atlas_responded": True}])
        buf = io.StringIO()
        with redirect_stdout(buf):
            compare.render_markdown(cells, compare.agreement(cells),
                                    compare.effects(cells), excluded=[])
        self.assertEqual(buf.getvalue(), "")


class CliTests(unittest.TestCase):
    """The CLI must be runnable with no key, no network and no BigQuery.

    Every test builds its own fixture parquet in a temp dir. None may read
    ``output/cache/pingability_ip_month.parquet`` -- it is gitignored and
    absent from a fresh clone, so a test touching it is green here and red
    everywhere else.
    """

    def setUp(self):
        import tempfile
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = pathlib.Path(self._tmp.name)
        self.cache = self.tmp / "ipm.parquet"
        rows = ([ipm(src=f"1.0.0.{i}", n_reach_ip=10) for i in range(60)]
                + [ipm(src=f"2.0.0.{i}", n_reach_ip=0) for i in range(60)])
        frame(rows).to_parquet(self.cache, index=False)
        self.out = self.tmp / "out"
        self.base = ["--cache", str(self.cache), "--out-dir", str(self.out),
                     "--offline", "--countries", "KE"]

    def tearDown(self):
        self._tmp.cleanup()

    def test_plan_is_the_default_and_spends_nothing(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = cli.main(["plan"] + self.base)
        self.assertEqual(rc, 0)
        self.assertIn("ESTIMATE", buf.getvalue())

    def test_plan_shows_the_guard_verdict(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            cli.main(["plan"] + self.base)
        self.assertIn("VERDICT", buf.getvalue())

    def test_submit_without_the_explicit_flag_refuses(self):
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            rc = cli.main(["submit"] + self.base)
        self.assertNotEqual(rc, 0)
        self.assertIn("--yes", buf.getvalue())
        self.assertFalse((self.out / "measurements_stage1.parquet").exists())

    def test_collect_without_measurements_refuses(self):
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            rc = cli.main(["collect"] + self.base)
        self.assertNotEqual(rc, 0)

    def test_compare_without_measurements_refuses(self):
        self.out.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(columns=collect.COLUMNS).to_parquet(
            self.out / "results_stage1.parquet", index=False)
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            rc = cli.main(["compare"] + self.base)
        self.assertNotEqual(rc, 0)
        self.assertIn("cannot map probes to arms", buf.getvalue())

    def test_picks_from_measurements_carries_measurement_id_and_arm(self):
        """picks_from_measurements is the glue Atlas forces on us: a
        measurement id only exists after creation, so the arm mapping has to
        be rebuilt from what submission recorded."""
        self.out.mkdir(parents=True, exist_ok=True)
        path = self.out / "m.parquet"
        pd.DataFrame([
            {"measurement_id": 1, "stage": 1, "kind": "ping", "arm": "near",
             "probe_ids": "11,12", "target": "1.0.0.0", "description": "d"},
            {"measurement_id": 2, "stage": 1, "kind": "ping", "arm": "far",
             "probe_ids": "21", "target": "1.0.0.0", "description": "d"},
        ]).to_parquet(path, index=False)
        picks = cli.picks_from_measurements(path)
        self.assertEqual({(p.measurement_id, p.probe_id, p.arm) for p in picks},
                         {(1, 11, "near"), (1, 12, "near"), (2, 21, "far")})

    def test_probe_pools_include_server_countries_not_just_targets(self):
        """The far arm is drawn from the server's country, so its pool has
        to be fetched too. Fetching only target countries is exactly what
        made the far arm domestic."""
        seen = []

        class FakeClient:
            def connected_probes(self, cc):
                seen.append(cc)
                return []

        ref = dst_reference.DstReference(
            country="MD", site="sof01", city="Sofia", lat=42.7, lon=23.3,
            share=0.9, server_country="BG")
        cli._probe_pools(FakeClient(), ("MD",), {"MD": ref})
        self.assertIn("MD", seen)
        self.assertIn("BG", seen)

    def test_structurally_excluded_countries_are_named(self):
        """Rwanda and Malawi are among the most striking published numbers
        and are exactly the ones this method cannot check."""
        for cc in ("RW", "MW", "BZ", "DM", "GD", "VC", "BW", "FJ", "LS"):
            self.assertIn(cc, cli.STRUCTURALLY_EXCLUDED)


class MonthScopeAndKeyPermissionTests(unittest.TestCase):
    """Two fixes made after the package was merged."""

    def test_never_observed_is_scoped_to_the_latest_month(self):
        """An IP unobserved in an OLDER month but given a definite verdict
        in the latest month must not be called never-observed: the target
        list is drawn from the latest month alone, so excluding it drops a
        real verdict from every agreement rate."""
        df = frame([
            ipm(src="a", month=pd.Timestamp("2026-08-01"),
                n_ip_known=0, n_reach_ip=0),     # unobserved, OLD month
            ipm(src="a", month=pd.Timestamp("2026-09-01"),
                n_ip_known=10, n_reach_ip=10),   # observed, LATEST month
            ipm(src="b", month=pd.Timestamp("2026-09-01"),
                n_ip_known=0, n_reach_ip=0),     # unobserved, LATEST month
        ])
        never = compare.never_observed_ips(df)
        self.assertNotIn("a", never)
        self.assertIn("b", never)

    def test_single_month_frame_still_reports_never_observed(self):
        df = frame([ipm(src="c", n_ip_known=0, n_reach_ip=0)])
        self.assertIn("c", compare.never_observed_ips(df))

    def test_forbidden_balance_raises_an_actionable_error(self):
        """A key scoped only to measurement creation gets 403 here. The
        raw urllib traceback names no permission, so it reads as a broken
        tool rather than a key that cannot see this endpoint."""
        import urllib.error

        def forbidden(url):
            raise urllib.error.HTTPError(url, 403, "Forbidden", {}, None)

        client = atlas_api.AtlasClient(key="k", opener=forbidden)
        with self.assertRaises(atlas_api.InsufficientKeyPermissions) as ctx:
            client.credit_balance()
        msg = str(ctx.exception)
        self.assertIn("403", msg)
        self.assertIn("atlas.ripe.net/keys", msg)
        self.assertNotIn("k", msg.split("https://")[0].replace("key", ""))

    def test_non_permission_http_errors_are_not_swallowed(self):
        import urllib.error

        def boom(url):
            raise urllib.error.HTTPError(url, 500, "Server Error", {}, None)

        client = atlas_api.AtlasClient(key="k", opener=boom)
        with self.assertRaises(urllib.error.HTTPError):
            client.credit_balance()


class ProbeGeometryTests(unittest.TestCase):
    """Atlas probes carry no latitude/longitude fields -- the location is a
    GeoJSON Point, and GeoJSON orders coordinates [longitude, latitude].
    Both facts cost a silent failure before this was fixed: the country
    pools came back empty, every target was dropped, and the plan showed a
    0-credit campaign that looked merely cheap."""

    def test_geometry_is_parsed_as_lon_lat_not_lat_lon(self):
        """Sofia is 42.7N 23.3E. GeoJSON writes that [23.3, 42.7]. Reading
        the pair in the written order would place the probe at 23.3N 42.7E
        -- in Saudi Arabia, ~2,000 km away, with no error raised."""
        client = atlas_api.AtlasClient(key="k", opener=fake_opener({
            "/probes/": {"count": 1, "results": [
                {"id": 9, "asn_v4": 1, "country_code": "BG",
                 "geometry": {"type": "Point", "coordinates": [23.29, 42.73]}},
            ]},
        }))
        probe = client.connected_probes("BG")[0]
        self.assertAlmostEqual(probe.lat, 42.73)
        self.assertAlmostEqual(probe.lon, 23.29)

    def test_a_realistic_payload_yields_probes_not_an_empty_list(self):
        """The regression that shipped: fixtures used a payload shape the
        API never returns, so the parser looked correct while returning
        nothing against real data."""
        client = atlas_api.AtlasClient(key="k", opener=fake_opener({
            "/probes/": {"count": 2, "results": [
                {"asn_v4": 1547, "country_code": "MD", "id": 4149,
                 "type": "Probe",
                 "geometry": {"type": "Point",
                              "coordinates": [29.5995, 46.8515]}},
                {"asn_v4": 60602, "country_code": "MD", "id": 7569,
                 "type": "Probe",
                 "geometry": {"type": "Point",
                              "coordinates": [28.8705, 47.0215]}},
            ]},
        }))
        self.assertEqual(len(client.connected_probes("MD")), 2)

    def test_malformed_geometry_shapes_are_dropped_not_crashed(self):
        for geom in (None, {}, {"coordinates": []}, {"coordinates": [1.0]},
                     {"coordinates": [None, None]}, "nonsense"):
            client = atlas_api.AtlasClient(key="k", opener=fake_opener({
                "/probes/": {"count": 1, "results": [
                    {"id": 1, "asn_v4": 1, "country_code": "KE",
                     "geometry": geom}]},
            }))
            self.assertEqual(client.connected_probes("KE"), [], f"geom={geom!r}")


class IPv6TargetTests(unittest.TestCase):
    """The pingability corpus carries IPv6 client addresses (10% of a MD+KZ
    draw). Hardcoding af=4 made every one a hard Atlas rejection, which
    aborted an entire 500-measurement submission two measurements in."""

    def test_is_ipv6_classifies_addresses(self):
        self.assertTrue(camp.is_ipv6("2a0d:b201:40:cfe3:a5d5:314c:cf:2b92"))
        self.assertFalse(camp.is_ipv6("94.141.240.167"))

    def test_unparseable_address_is_not_called_ipv6(self):
        """It should reach Atlas and fail loudly there, not be silently
        reclassified here."""
        self.assertFalse(camp.is_ipv6("not-an-ip"))

    def test_definition_af_follows_the_target(self):
        v6 = targets.Target(ip="2a0d:b201:40::1", country="MD",
                            stratum="responsive", proxy_responsive=True,
                            lat=47.0, lon=28.8, city="Chisinau")
        v4 = targets.Target(ip="94.141.240.167", country="MD",
                            stratum="responsive", proxy_responsive=True,
                            lat=47.0, lon=28.8, city="Chisinau")
        pool = [atlas_api.Probe(id=1, asn=1, lat=47.0, lon=28.8, country="MD",
                               has_v6=True)]
        refs = {}
        for target, expected in ((v6, 6), (v4, 4)):
            c = camp.build_stage1([target], {"MD": pool}, refs)
            for item in sub.measurement_definitions(c):
                self.assertEqual(item["payload"]["definitions"][0]["af"],
                                 expected, f"{target.ip}")

    def test_ipv6_target_skips_ipv4_only_probes(self):
        """A hard filter, not a preference: Atlas rejects the measurement
        rather than returning a non-response."""
        v6only = atlas_api.Probe(id=1, asn=1, lat=47.0, lon=28.8,
                                 country="MD", has_v6=True)
        v4only = atlas_api.Probe(id=2, asn=1, lat=47.01, lon=28.81,
                                 country="MD", has_v6=False)
        tgt6 = targets.Target(ip="2a0d:b201:40::1", country="MD",
                              stratum="responsive", proxy_responsive=True,
                              lat=47.0, lon=28.8, city="Chisinau")
        picks = probe_sel.select_near(tgt6, [v4only, v6only], n=2, load={},
                                      require_v6=True)
        self.assertEqual([p.probe_id for p in picks], [1])

    def test_ipv4_target_may_use_any_probe(self):
        v6only = atlas_api.Probe(id=1, asn=1, lat=47.0, lon=28.8,
                                 country="MD", has_v6=True)
        v4only = atlas_api.Probe(id=2, asn=1, lat=47.01, lon=28.81,
                                 country="MD", has_v6=False)
        tgt4 = targets.Target(ip="94.141.240.167", country="MD",
                             stratum="responsive", proxy_responsive=True,
                             lat=47.0, lon=28.8, city="Chisinau")
        picks = probe_sel.select_near(tgt4, [v4only, v6only], n=2, load={},
                                      require_v6=False)
        self.assertEqual(len(picks), 2)

    def test_probe_v6_capability_comes_from_asn_v6(self):
        client = atlas_api.AtlasClient(key="k", opener=fake_opener({
            "/probes/": {"count": 2, "results": [
                {"id": 1, "asn_v4": 1, "asn_v6": 4242, "country_code": "MD",
                 "geometry": {"type": "Point", "coordinates": [28.8, 47.0]}},
                {"id": 2, "asn_v4": 1, "asn_v6": None, "country_code": "MD",
                 "geometry": {"type": "Point", "coordinates": [28.9, 47.1]}},
            ]},
        }))
        by_id = {p.id: p.has_v6 for p in client.connected_probes("MD")}
        self.assertEqual(by_id, {1: True, 2: False})


class InterleaveTests(unittest.TestCase):
    """A run that stops early must still be a balanced sample.

    The first live pilot stopped at the Atlas 100-concurrent cap with 50
    responsive targets and 3 unresponsive ones -- the wrong half, since the
    study asks whether IPs the proxy calls unreachable actually answer.
    """

    @staticmethod
    def _t(cc, stratum, i):
        return targets.Target(ip=f"{cc}-{stratum}-{i}", country=cc,
                              stratum=stratum, proxy_responsive=True,
                              lat=0.0, lon=0.0, city="")

    def test_every_prefix_is_balanced_across_country_and_stratum(self):
        raw = ([self._t("MD", "responsive", i) for i in range(20)]
               + [self._t("MD", "unresponsive", i) for i in range(20)]
               + [self._t("KZ", "responsive", i) for i in range(20)]
               + [self._t("KZ", "unresponsive", i) for i in range(20)])
        out = cli.interleave(raw)
        # Any prefix that is a multiple of the group count holds exactly one
        # target from each group.
        for prefix in (4, 8, 40):
            seen = collections.Counter(
                (t.country, t.stratum) for t in out[:prefix])
            self.assertEqual(set(seen.values()), {prefix // 4},
                             f"prefix={prefix} unbalanced: {seen}")

    def test_the_unbalanced_order_would_have_failed_this(self):
        """Guards the regression directly: the raw stratum-blocked order
        puts 20 responsive before any unresponsive."""
        raw = ([self._t("MD", "responsive", i) for i in range(20)]
               + [self._t("MD", "unresponsive", i) for i in range(20)])
        seen = collections.Counter((t.country, t.stratum) for t in raw[:8])
        self.assertEqual(len(seen), 1)          # all one stratum -- the bug
        out = cli.interleave(raw)
        self.assertEqual(len(collections.Counter(
            (t.country, t.stratum) for t in out[:8])), 2)

    def test_no_targets_are_lost_or_duplicated(self):
        raw = ([self._t("MD", "responsive", i) for i in range(7)]
               + [self._t("KZ", "persistent", i) for i in range(3)])
        out = cli.interleave(raw)
        self.assertEqual(sorted(t.ip for t in out), sorted(t.ip for t in raw))

    def test_uneven_groups_do_not_drop_the_remainder(self):
        raw = ([self._t("MD", "responsive", i) for i in range(5)]
               + [self._t("MD", "unresponsive", i) for i in range(2)])
        self.assertEqual(len(cli.interleave(raw)), 7)

    def test_empty_input(self):
        self.assertEqual(cli.interleave([]), [])


if __name__ == "__main__":
    unittest.main()
