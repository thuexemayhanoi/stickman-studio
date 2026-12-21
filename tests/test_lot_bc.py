"""Lots B and C: Claude-authored plans are checked in code and become valid, wordless timelines."""
import json
import unittest
from collections import defaultdict
from pathlib import Path

from engine import lot_a as engine
from pipeline import lot_a as runner
from scripts.odd_gym_matrix import lot_bc

ROOT = Path(__file__).resolve().parents[1]
PLANS = json.loads(lot_bc.PLANS.read_text()) if lot_bc.PLANS.exists() else {}


class LotBCTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.films, cls.scenes = lot_bc.matrix()
        cls.recipes = json.loads(lot_bc.RECIPES.read_text())

    def test_every_non_lot_a_film_has_a_plan_and_a_timeline(self):
        targets = {f[1] for f in lot_bc.targets(self.films)}
        self.assertEqual(len(targets), 180)
        self.assertEqual(set(PLANS), targets)
        self.assertEqual(set(runner.LOT_BC), targets)
        self.assertEqual(set(self.recipes), targets)
        self.assertFalse(targets & set(runner.LOT_A))

    def test_plans_pass_the_authoring_checks(self):
        from assets.odd_gym_250 import catalog as base
        from assets.odd_gym_v2 import catalog as v2
        assets = base() + v2()
        by_id = {f[1]: f for f in self.films}
        for code, plan in PLANS.items():
            with self.subTest(code=code):
                self.assertEqual(lot_bc.check(plan, by_id[code], self.scenes[code], assets), [])

    def test_timelines_follow_the_matrix_and_lot_a_rhythm(self):
        by_id = {f[1]: f for f in self.films}
        for code in runner.LOT_BC:
            with self.subTest(code=code):
                ep = engine.load(code)
                self.assertEqual(ep['duration'], by_id[code][5])
                self.assertEqual(len(ep['beats']), sum(lot_bc.COUNTS))
                phases = defaultdict(int)
                prev = 0
                for b in ep['beats']:
                    p = b['production']
                    self.assertEqual(p['start_frame'], prev)
                    self.assertIsNone(p['screen_text'])
                    phases[p['purpose']] += 1
                    prev = p['end_frame']
                self.assertEqual(prev, ep['duration'] * 30)
                self.assertEqual(dict(phases), {'hook': 3, 'thử': 4, 'leo thang': 4, 'lật': 3, 'kết': 2})
                self.assertEqual(ep['authoring']['review'], 'NOT_REVIEWED_BY_HUMAN')

    def test_recipes_use_implemented_behaviours_and_real_slots(self):
        ctx = dict(radius=40, scale=1., slot_index=1, beat_index=1)
        for name in lot_bc.BEHAVIOURS:
            moved = any(engine.behaviour(name, t, 2., dict(ctx)) != (0., 0., 0., 1., 1., None)
                        for t in (.06, .3, .56, .8, 1.4))
            self.assertTrue(moved, name)
        for code, rec in self.recipes.items():
            with self.subTest(code=code):
                slots = set(engine.load(code)['beats'][0]['props'])
                self.assertLessEqual(set(rec['props']), slots)
                self.assertIn(rec['music'], lot_bc.MUSIC)
                for rule in rec['props'].values():
                    self.assertLessEqual(set(rule.values()), set(lot_bc.BEHAVIOURS))
                self.assertEqual(engine.RECIPES[code], rec)

    def test_lot_a_recipes_and_timelines_unchanged_by_lot_bc(self):
        from engine.lot_a_recipes import RECIPES
        for code in runner.LOT_A:
            self.assertIs(engine.RECIPES[code], RECIPES[code])
            self.assertEqual(engine.beat_path(code), ROOT / 'beats' / f'{code}.json')

    def test_performers_stand_clear_of_the_hero_prop(self):
        for code in runner.LOT_BC:
            with self.subTest(code=code):
                tl = engine.Timeline(engine.load(code))
                approach = (tl.recipe.get('approach') or [None])[0]
                for b in tl.beats:
                    if b['production']['purpose'] == approach:
                        continue
                    hx, scale = b['props']['p1'][1], b['props']['p1'][3]
                    for a in b['actors']:
                        self.assertTrue(abs(a[0] - hx) >= 60 * scale + 30 or a[0] in (40., 500.), (b['t'], a))

    def test_stretch_and_spill_return_to_shape_bounds(self):
        ctx = dict(radius=40, scale=1., slot_index=0, beat_index=0)
        _, _, _, sx, sy, morph = engine.behaviour('stretch', .8, 1.6, dict(ctx))
        self.assertGreater(sx, 1.3)
        self.assertEqual(morph[0], 'wave')
        _, _, rot, sx, sy, _ = engine.behaviour('spill', 2., 3., dict(ctx))
        self.assertLess(sy, .6)
        self.assertAlmostEqual(rot, 0., places=3)


if __name__ == '__main__':
    unittest.main()
