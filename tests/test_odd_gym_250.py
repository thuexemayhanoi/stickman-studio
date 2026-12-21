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
    def test_v2_ik_fixed_lengths(self):
        from assets.odd_gym_250.polish import limb
        from math import dist
        for target in ((0,0),(10,20),(90,80),(-50,50),(0,70)):
            joint,end=limb((0,0),target,29,34,1)
            self.assertAlmostEqual(dist((0,0),joint),29,places=6)
            self.assertAlmostEqual(dist(joint,end),34,places=6)
    def test_v2_motion_and_vfx_temporal(self):
        for a in catalog():
            if a['kind']=='motion':
                for t,v in a['params']['tracks']:
                    for x,y in zip(pose(a,t),v):self.assertAlmostEqual(x,y,places=7)
            if a['kind']=='vfx' and a['name']!='shadow':
                self.assertEqual(render(a,0,128).getchannel('A').getextrema()[1],0)
                self.assertEqual(render(a,1,128).getchannel('A').getextrema()[1],0)
                self.assertGreater(render(a,.53,128).getchannel('A').getextrema()[1],0)
    def test_episode_suggestions(self):
        rows=catalog(); b=bindings(rows);ids={r['id'] for r in rows}
        self.assertEqual(len({r['episode'] for r in b}),200)
        self.assertTrue(all(set(r['suggested_assets'])<=ids for r in b))
if __name__=='__main__':unittest.main()
