import math,unittest
from engine.rig import fk,pose,solve
from engine.render import frames
class EngineTests(unittest.TestCase):
    def test_links(self):
        self.assertEqual(fk((1,2),3,0),(4,2))
        for b in ((4,6),(90,2),(0,0)):
            elbow,end=solve((0,0),b,4,5)
            self.assertAlmostEqual(math.dist((0,0),elbow),4)
            self.assertAlmostEqual(math.dist(elbow,end),5)
    def test_rear_anchor(self):
        for side in (1,-1):
            for action in ('idle','bounce','step','reach','kick','duck','turn','guard','celebrate'):
                for tick in range(30):
                    ankle=pose(390,900,side,action,tick/30)['knees'][1][1]
                    self.assertAlmostEqual(ankle[1],900)
                    self.assertAlmostEqual(ankle[0],390-49*side)
    def test_stream(self):
        e={'id':'MT01','style':'Muay Thai','title':'Rhythm','duration':1,'shots':[{'start':0,'end':1,'action':'hop','camera':'close','effect':'ring'}]}
        out=list(frames(e,108,192,6))
        self.assertEqual(len(out),6)
        self.assertTrue(all(len(f)==108*192*3 for f in out))
        self.assertGreater(len(set(out)),1)
