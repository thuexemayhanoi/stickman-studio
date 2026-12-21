import csv
import json
import unittest
from pathlib import Path

from assets.library import MOTION, load_catalog
from assets.preview import card

ROOT=Path(__file__).resolve().parents[1]


class AssetProofTests(unittest.TestCase):
    def test_catalog_revisions_and_rendered_proof_inventory(self):
        catalog=load_catalog()
        proof=json.loads((ROOT/'qa/asset_proofs.json').read_text())
        with (ROOT/'qa/ASSET_UPGRADES.csv').open() as f:
            ledger=list(csv.DictReader(f))
        self.assertEqual(269,proof['verified'])
        self.assertEqual({x['id'] for x in proof['results']},set(catalog))
        self.assertEqual({x['asset_id'] for x in ledger},set(catalog))
        self.assertTrue(all(a['revision']==2 for a in catalog.values()))
        self.assertTrue(all(x['human_review']=='UNSCORED' and not x['visual_score'] for x in ledger))
        self.assertEqual(40,sum('wavsha' in x['metrics'] for x in proof['results']))

    def test_assets_revised_for_actually_renderable_payloads(self):
        catalog=load_catalog()
        for a in catalog.values():
            if a['kind'] in MOTION:
                self.assertGreaterEqual(len(a['params']['tracks']),5)
        for key in ('CHAR-10','SPORT-22','COMBO-11','BG-02','PROP-09','VFX-23','CAM-04','SFX-15'):
            with self.subTest(key=key):
                img,audio,_=card(catalog[key],catalog)
                self.assertGreater(len(img.getcolors(maxcolors=img.width*img.height)),18)
                self.assertEqual(key.startswith('SFX-'),audio is not None)
