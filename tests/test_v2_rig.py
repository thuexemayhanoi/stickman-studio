import math,unittest
from engine.rig import action_cue_time,action_tempo,pose,solve
class V2RigTests(unittest.TestCase):
    def test_lengths_and_floor(self):
        for facing in (-1,1):
            for action in ('idle','bounce','step','reach','kick','duck','hop','turn','guard','celebrate'):
                for n in range(60):
                    p=pose(500,1310,facing,action,n/60,1,1,1.35,keyframe={'root_x':.46,'root_y':-.22},style='Muay Thai',variant=4)
                    for idx,((j,toe),plant) in enumerate(zip(p['knees'],p['contact'])):
                        self.assertAlmostEqual(math.dist(p['hip'],j),94,places=5)
                        self.assertAlmostEqual(math.dist(j,toe),95,places=5)
                        if plant:
                            self.assertAlmostEqual(toe[1],1310,places=5)
                            self.assertAlmostEqual(toe[0],500+facing*(58 if idx==0 else -49)*1.04,places=5)
                    self.assertLess(max(k[1][1] for k in p['knees']),1310.00001)
                    self.assertTrue(all(math.isfinite(v) for v in p['com']))
    def test_landing(self):
        p=lambda t:pose(300,1300,1,'hop',t)
        self.assertEqual(p(.06)['contact'],(True,True))
        self.assertEqual(p(.24)['contact'],(False,False))
        self.assertEqual(p(.55)['contact'],(True,True))
        self.assertGreater(p(.62)['compression'],p(.55)['compression'])
    def test_cue_and_variety(self):
        s={'action':'hop','camera':'close','tempo':.92}
        self.assertAlmostEqual((action_cue_time(s)+.09)*action_tempo(s),.55)
        a=(390,1300,1,'step',.27)
        self.assertNotEqual(pose(*a,style='Muay Thai'),pose(*a,style='Boxing'))
        self.assertEqual(pose(*a,variant=3),pose(*a,variant=3))
