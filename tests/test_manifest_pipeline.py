"""End-to-end test across build -> fragment -> merge -> verify.

Every other test file in this family imports exactly one module under test,
and three of them independently hand-write the same
``{cc: {period: {analysis: [file]}}}`` literal. Nothing composes the real
pipeline, so a future change to nesting or key order in ``build()`` would only
surface in production. This test runs the real functions end to end on a
small on-disk plot tree.
"""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from giga_traceroute.snapshot import snapshot_id
from scripts.build_plots_manifest import build
from scripts.merge_plot_manifests import merge_files
from scripts.verify_manifest import diff_manifest, manifest_object_names

# (cc, period, analysis, filename) — deliberately spans two countries, two
# periods each, and includes a filename with a space, because real plot
# files have them (e.g. "country_transition_matrix_April 2026.json") and the
# gate compares raw GCS object names: an encoding regression here would
# spuriously fail every future build.
PLOT_FILES = [
    ("fj", "april_2026", "country_traversal",
     "country_transition_matrix_April 2026.json"),
    ("fj", "april_2026", "country_traversal", "summary.json"),
    ("fj", "april_2026", "ixp_crossing", "map.json"),
    ("fj", "may_2026", "ixp_crossing", "map.json"),
    ("fj", "may_2026", "ixp_crossing", "rate.json"),
    ("mn", "april_2026", "temporal_patterns", "hourly.json"),
    ("mn", "may_2026", "path_quality", "loss.json"),
    ("mn", "may_2026", "path_quality", "rtt.json"),
]

SPACEY_FILENAME = "country_transition_matrix_April 2026.json"


def _write_tree(root: Path) -> None:
    for cc, period, analysis, name in PLOT_FILES:
        d = root / "output" / "plots" / cc / period / analysis
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_text("{}")


class ManifestPipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        _write_tree(self.root)

    def test_fragments_then_merge_reconstructs_the_whole_tree_manifest(self):
        # Real build() calls, not hand-written literals.
        fj_fragment_path = build(str(self.root), only_cc="fj")
        mn_fragment_path = build(str(self.root), only_cc="mn")
        self.assertEqual(fj_fragment_path.name, "manifest-fj.json")
        self.assertEqual(mn_fragment_path.name, "manifest-mn.json")

        merged = merge_files([fj_fragment_path, mn_fragment_path])

        whole_tree_path = build(str(self.root))
        self.assertEqual(whole_tree_path.name, "manifest.json")
        whole_tree_manifest = json.loads(whole_tree_path.read_text(encoding="utf-8"))

        # The property that matters: fragments-then-merge must reconstruct
        # the whole-tree manifest exactly.
        self.assertEqual(merged, whole_tree_manifest)

        # Sanity: both countries and all periods/analyses are actually present,
        # so the equality above isn't vacuously true over an empty structure.
        self.assertEqual(sorted(merged), ["fj", "mn"])
        self.assertEqual(
            sorted(merged["fj"]["april_2026"]["country_traversal"]),
            sorted([SPACEY_FILENAME, "summary.json"]),
        )

        # The space-containing filename survives, unencoded, through build().
        self.assertIn(
            SPACEY_FILENAME, merged["fj"]["april_2026"]["country_traversal"])

    def test_object_names_and_verify_gate_over_the_merged_manifest(self):
        fj_fragment_path = build(str(self.root), only_cc="fj")
        mn_fragment_path = build(str(self.root), only_cc="mn")
        merged = merge_files([fj_fragment_path, mn_fragment_path])

        snapshot = snapshot_id("202609", "abc1234def")
        self.assertEqual(snapshot, "202609-abc1234")

        names = manifest_object_names(merged, snapshot)

        expected = {
            f"{snapshot}/plot/{cc}/{period}/{analysis}/{filename}"
            for cc, period, analysis, filename in PLOT_FILES
        }
        self.assertEqual(names, expected)

        # The space survives unencoded all the way into the object name —
        # not "%20" — since diff_manifest compares raw GCS object names.
        spacey_name = (
            f"{snapshot}/plot/fj/april_2026/country_traversal/{SPACEY_FILENAME}")
        self.assertIn(spacey_name, names)
        self.assertNotIn("%20", spacey_name)
        self.assertNotIn("%20", "".join(names))

        # Bucket matches manifest exactly: nothing missing, nothing orphaned.
        missing, orphaned = diff_manifest(names, set(names))
        self.assertEqual((missing, orphaned), (set(), set()))

        # Remove exactly one object from the bucket side: exactly one missing.
        bucket_names = set(names) - {spacey_name}
        missing, orphaned = diff_manifest(names, bucket_names)
        self.assertEqual(missing, {spacey_name})
        self.assertEqual(orphaned, set())


if __name__ == "__main__":
    unittest.main()
