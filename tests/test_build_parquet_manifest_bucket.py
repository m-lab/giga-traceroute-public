"""build_parquet_manifest from bucket sizes, as the monthly refresh runs it."""
from pathlib import Path

from scripts.build_parquet_manifest import build


def _case_study(root: Path):
    d = root / "case_studies" / "kenya"
    d.mkdir(parents=True)
    (d / "config.yaml").write_text("""
country_code: "KE"
data_periods:
  - label: "August 2026"
    parquet: "output/cache/giga_KE_august2026.parquet"
  - label: "September 2026"
    parquet: "output/cache/giga_KE_september2026.parquet"
""")
    (root / "case_studies" / "_template").mkdir()


def test_sizes_come_from_the_bucket_and_missing_files_get_no_link(tmp_path):
    _case_study(tmp_path)
    sizes = {"giga_KE_september2026.parquet": 1234}      # August not published
    assert build(tmp_path, sizes=sizes) == {
        "ke": {"september_2026": {"filename": "giga_KE_september2026.parquet",
                                  "bytes": 1234}}}


def test_without_sizes_it_still_reads_local_files(tmp_path):
    _case_study(tmp_path)
    cache = tmp_path / "output" / "cache"
    cache.mkdir(parents=True)
    (cache / "giga_KE_august2026.parquet").write_bytes(b"x" * 10)
    assert build(tmp_path) == {
        "ke": {"august_2026": {"filename": "giga_KE_august2026.parquet", "bytes": 10}}}
