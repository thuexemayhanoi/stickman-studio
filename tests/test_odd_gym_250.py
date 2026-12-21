import unittest
from collections import Counter
from assets.odd_gym_250 import catalog,render,pose,synth
from assets.odd_gym_250.qa import bindings
class OddGymTests(unittest.TestCase):
    def test_counts(self):
        rows=catalog()
        self.assertEqual(len({r['id'] for r in rows}),250)
        self.assertEqual(Counter(r['kind'] for r in rows),{'prop':150,'character':2,'background':10,'motion':25,'vfx':20,'sfx':43})
    def test_all_render(self):
        for a in catalog():
            with self.subTest(asset=a['id']):
                self.assertTrue(render(a).getbbox())
    def test_motion(self):
        for a in catalog():
            if a['kind']=='motion':
                self.assertEqual(pose(a,0),pose(a,1))
                self.assertNotEqual(pose(a,0),pose(a,.53))
    def test_sound(self):
        for a in catalog():
            if a['kind']=='sfx':
                pcm=synth(a)
                self.assertEqual(pcm[0],0)
                self.assertEqual(pcm[-1],0)
                self.assertLess(max(map(abs,pcm)),16384)
    def test_episode_suggestions(self):
        rows=catalog(); b=bindings(rows);ids={r['id'] for r in rows}
        self.assertEqual(len({r['episode'] for r in b}),200)
        self.assertTrue(all(set(r['suggested_assets'])<=ids for r in b))
if __name__=='__main__':unittest.main()
