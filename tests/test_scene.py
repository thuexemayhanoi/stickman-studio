import unittest
from engine.rig import pose
from engine.scene import overlap, pick, resolve, segment_distance, track
from pipeline.studio import load
class SceneTests(unittest.TestCase):
    def test_crossing_and_parallel(self):
        self.assertEqual(segment_distance((0,0),(4,4),(4,0),(0,4)),0)
        self.assertEqual(segment_distance((0,0),(4,0),(0,3),(4,3)),3)
    def test_collision_positive_and_stage_negative(self):
        p=pose(300,1300,1,'guard',.25)
        self.assertTrue(overlap(p,p))
        self.assertFalse(overlap(p,pose(780,1300,-1,'hop',.25)))
    def test_asset_binding_and_interpolation(self):
        for e in load().values():
            for i in range(len(e['shots'])):
                slots=resolve(e,i)
                self.assertIsNotNone(slots['motion_id'])
                self.assertEqual(slots['motion_id']['params']['action'],e['shots'][i]['action'])
        clip=pick('MT01',0,'motion_id','reach','COMBO-01')
        self.assertNotEqual(track(clip,0),track(clip,.8))
        with self.assertRaises(ValueError):pick('MT01',0,'motion_id','reach','CHAR-01')
