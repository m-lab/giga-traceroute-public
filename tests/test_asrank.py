"""AS Rank name fallback: parsing, org-name preference, data-priority, caching."""

import json
import unittest
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

from giga_traceroute import asrank


class _FakeResp:
    def __init__(self, payload):
        self._b = json.dumps(payload).encode()

    def read(self):
        return self._b

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def _fake_api(mapping):
    """A urlopen replacement answering from {asn:int -> (asnName, orgName)}.
    Records how many HTTP calls happen so caching can be asserted."""
    calls = {"n": 0}

    def _open(req, timeout=None):
        calls["n"] += 1
        query = json.loads(req.data.decode())["query"]
        data = {}
        for asn, (asn_name, org) in mapping.items():
            if f'a{asn}:' in query:
                data[f"a{asn}"] = {
                    "asnName": asn_name,
                    "organization": {"orgName": org} if org else None,
                }
        # ASNs asked for but unknown -> null node
        import re
        for a in re.findall(r'a(\d+): asn', query):
            data.setdefault(f"a{a}", None)
        return _FakeResp({"data": data})

    return _open, calls


class AsRankTests(unittest.TestCase):
    def test_prefers_orgname_then_falls_back_to_asnname(self):
        api, _ = _fake_api({3356: ("LEVEL3", "Level 3 Parent, LLC"),
                            999: ("ONLY-ASNAME", None)})
        with TemporaryDirectory() as tmp, mock.patch("urllib.request.urlopen", api):
            cache = str(Path(tmp) / "c.json")
            got = asrank.lookup_asn_names_from_asrank([3356, 999], cache_path=cache)
            self.assertEqual(got[3356], "Level 3 Parent, LLC")   # orgName preferred
            self.assertEqual(got[999], "ONLY-ASNAME")            # fallback to asnName

    def test_unknown_asn_omitted_and_cached_as_miss(self):
        api, calls = _fake_api({})  # API knows nothing
        with TemporaryDirectory() as tmp, mock.patch("urllib.request.urlopen", api):
            cache = str(Path(tmp) / "c.json")
            self.assertEqual(asrank.lookup_asn_names_from_asrank([42], cache_path=cache), {})
            # second call must hit cache, not the API again
            asrank.lookup_asn_names_from_asrank([42], cache_path=cache)
            self.assertEqual(calls["n"], 1)
            self.assertIsNone(json.loads(Path(cache).read_text())["42"])

    def test_fill_does_not_overwrite_existing_names(self):
        api, _ = _fake_api({174: ("COGENT-174", "Cogent Communications, LLC")})
        with TemporaryDirectory() as tmp, mock.patch("urllib.request.urlopen", api):
            cache = str(Path(tmp) / "c.json")
            names = {174: "Data Name Wins", 999: None}  # 174 has a data name
            asrank.fill_missing_asn_names(names, [174, 999], cache_path=cache)
            self.assertEqual(names[174], "Data Name Wins")   # not overwritten
            self.assertNotIn(999, {k: v for k, v in names.items() if v})  # unknown stays unfilled

    def test_transform_applied_to_filled_names(self):
        api, _ = _fake_api({174: ("COGENT-174", "Cogent Communications, LLC")})
        with TemporaryDirectory() as tmp, mock.patch("urllib.request.urlopen", api):
            cache = str(Path(tmp) / "c.json")
            names = {}
            asrank.fill_missing_asn_names(names, [174], cache_path=cache,
                                          transform=lambda s: s.split()[0])
            self.assertEqual(names[174], "Cogent")

    def test_asn_label_never_says_unknown(self):
        self.assertEqual(asrank.asn_label(3356, "LEVEL3", "US"), "AS3356 (LEVEL3, US)")
        self.assertEqual(asrank.asn_label(3356, "LEVEL3"), "AS3356 (LEVEL3)")
        self.assertEqual(asrank.asn_label(66001, None, "AL"), "AS66001 (AL)")
        self.assertEqual(asrank.asn_label(66001, "Unknown", "??"), "AS66001")
        self.assertEqual(asrank.asn_label(66001), "AS66001")
        self.assertEqual(asrank.asn_label(66001, ""), "AS66001")

    def test_network_failure_is_graceful(self):
        def boom(req, timeout=None):
            raise OSError("no network")
        with TemporaryDirectory() as tmp, mock.patch("urllib.request.urlopen", boom):
            cache = str(Path(tmp) / "c.json")
            self.assertEqual(asrank.lookup_asn_names_from_asrank([1, 2], cache_path=cache), {})


if __name__ == "__main__":
    unittest.main()
