import hashlib
import json
import unittest
from collections import Counter

from assets.library import CHANNELS, COUNTS, MOTION, by_kind, load_catalog, sample_motion, synthesize, validate_rows


class AssetCatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = load_catalog()

    def test_catalog_is_complete_without_parameter_only_duplicates(self):
        self.assertEqual(len(self.catalog), 269)
        self.assertEqual(dict(Counter(v["kind"] for v in self.catalog.values())), COUNTS)
        self.assertEqual(len({json.dumps(v["params"], sort_keys=True) for v in self.catalog.values()}), 269)

    def test_motion_endpoints_and_keyframes_preserved(self):
        for a in self.catalog.values():
            if a["kind"] in MOTION:
                self.assertEqual(sample_motion(a, 0), sample_motion(a, 1))
                k = a["params"]["tracks"][1]
                self.assertEqual(sample_motion(a, k["t"]), {v: k[v] for v in CHANNELS})

    def test_duplicates_and_missing_combo_children_rejected(self):
        first = self.catalog["CHAR-01"]
        with self.assertRaises(ValueError):
            validate_rows([first, first], require_complete=False)
        with self.assertRaises(ValueError):
            validate_rows([self.catalog["COMBO-01"]], require_complete=False)

    def test_sound_library_distinct_safe_and_deterministic(self):
        samples = [synthesize(s, 16000) for s in by_kind(self.catalog, "sfx")]
        self.assertEqual(len(samples), 40)
        self.assertEqual(len({hashlib.sha256(repr(s).encode()).hexdigest() for s in samples}), 40)
        self.assertTrue(all(max(abs(v) for v in s) < .25 and s[0] == 0 and s[-1] == 0 for s in samples))
        self.assertEqual(samples[5], synthesize(self.catalog["SFX-06"], 16000))


if __name__ == "__main__":
    unittest.main()
