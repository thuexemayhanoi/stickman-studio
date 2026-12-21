import collections, tempfile,unittest
from pathlib import Path
from engine.odd_gym import frame
from pipeline.odd_gym import IDS,load,authorized_batch
class OddGymTests(unittest.TestCase):
    def test_exact_workbook_slate(self):
        lengths=[25,24,25,28,26,20,30,30,25,25,18,24]
        eps=[load(i) for i in sorted(IDS)]
        self.assertEqual([x['duration'] for x in eps],lengths)
        self.assertEqual(collections.Counter(x['group'] for x in eps),{'Phòng tập':4,'Đồ vật lạ':4,'Hai nhân vật':4})
        self.assertEqual(len({x['title'] for x in eps}),12)
    def test_pilot_and_batch_guard(self):
        with tempfile.TemporaryDirectory() as d:
            d=Path(d)
            authorized_batch(['01-bell'],d)
            with self.assertRaises(FileNotFoundError):authorized_batch(['02-sandbag'],d)
            with self.assertRaises(ValueError):authorized_batch(sorted(IDS)[:5],d)
        with self.assertRaises(ValueError):load('MT10')
    def test_wordless_stage_generates_frames(self):
        ep=load('01-bell')
        one=frame(ep,.36)
        two=frame(ep,2.5)
        self.assertEqual(one.size,(540,960))
        self.assertNotEqual(one.tobytes(),two.tobytes())
