"""Flexville studio: every asset draws, no two look the same, every cue has a sound, equipment rotates."""
import collections, hashlib, importlib.util, json, os, pathlib, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'flexville')
HAVE = all(importlib.util.find_spec(m) for m in ('skia', 'scipy', 'numpy'))
@unittest.skipUnless(HAVE, 'needs skia-python, scipy, numpy (flexville/studio/requirements.txt)')
class Studio(unittest.TestCase):
    @classmethod
    def setUpClass(cls): sys.path.insert(0, os.path.join(ROOT, 'studio'))
    def picture(self, fn):
        import skia; from core import Brush
        s = skia.Surface(300, 300); c = s.getCanvas(); c.clear(0); c.scale(.12, .12); c.translate(1250, 2050); fn(Brush(c)); a = s.makeImageSnapshot().toarray(); self.assertGreater(int((a[..., 3] > 60).sum()), 40); return hashlib.sha256(a.tobytes()).hexdigest()
    def test_assets_are_all_different(self):
        import props, sets, beasts
        fn = [lambda b, f=f: f(b, .4) for v in props.PR.values() for _, f in v] + [f for p in sets.POOL.values() for _, f in p] + [lambda b, f=f: f(b, .35) for f in beasts.ALL.values()]
        self.assertEqual(sum(len(v) for v in props.PR.values()), 200); self.assertEqual(len({self.picture(f) for f in fn}), len(fn))
    def test_motions_and_poses(self):
        import rig
        self.assertEqual(len(rig.LIB), 350)
        for k in list(rig.LIB) + list(rig.GYM):
            m = rig.get(k)
            for u in (0, .37, .8): J = rig.bones(rig.sample(m, m['dur'] * u)['P']); self.assertTrue(all(abs(v) < 5000 for v in J['head'] + J['haL'] + J['haR']))
    def test_every_cue_has_a_sound(self):
        import sound
        names = {s['sfx'] for i in range(1, 51) for s in json.loads(pathlib.Path(ROOT, f'inputs/Flexville/ZG{i:02d}/script.json').read_text(encoding='utf8'))['scenes']}; self.assertFalse([n for n in names if sound.cue(n) is None])
    def test_equipment_rotates(self):
        import sets
        u = collections.Counter(x for v in sets.schedule().values() for x in v); self.assertLessEqual(max(u.values()), 3)
    def test_added_assets_are_all_different(self):
        import extras, special, cast
        from core import Brush
        role = lambda n: lambda b: cast.draw(b, n, special.pose('flex', .3), .2, t=.4)
        fn = [lambda b, f=f: f(b, .4) for _, f in extras.XP.values()] + [role(n) for n in special.ROLES] + [lambda b, f=f: f(b, .4) for f in (*special.BODIES.values(), *special.TRICKS.values())]
        self.assertEqual(len({self.picture(f) for f in fn}), len(fn))
    def test_every_scripted_thing_has_a_drawing(self):
        import checklist

        self.assertEqual(len(checklist.table()), 50); self.assertEqual(checklist.missing(), [])
    def test_encoder_keeps_colours(self):
        import inspect, director
        self.assertIn('out_color_matrix=bt709', inspect.getsource(director._seg))
    def test_calendar_and_titles(self):
        import seo
        C = seo.calendar(); M = [seo.meta(n) for n in range(1, 51)]; self.assertEqual(sorted(C), list(range(1, 51)))
        by = collections.defaultdict(list); [by[t.date()].append(t) for t in C.values()]; days = sorted(by)
        for d in days:
            self.assertEqual([t.hour for t in sorted(by[d])], [10, 19] if d.weekday() >= 4 else [19]); self.assertTrue(all(str(t.tzinfo) == 'America/New_York' and t.minute == 0 for t in by[d]))
        self.assertEqual((days[-1] - days[0]).days + 1, len(days))
        for m in M: self.assertTrue(3 <= len(m['title'].split()) <= 5, m['title']); self.assertIs(m['made_for_kids'], False); self.assertIn('sub_confirmation=1', m['description']); self.assertLessEqual(sum(len(t) + 2 for t in m['tags']), 500)
        self.assertEqual(len({m['title'] for m in M}), 50); self.assertEqual(len({m['description'] for m in M}), 50)
if __name__ == '__main__': unittest.main()
