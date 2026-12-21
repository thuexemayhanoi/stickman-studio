import unittest
from collections import Counter
from engine.cinema import prop_position,score_pattern
from engine.scene import resolve
from pipeline.studio import load
class V2TimelineTests(unittest.TestCase):
    def test_explicit_all_shots(self):
        a=load()
        self.assertEqual(sum(len(e['shots']) for e in a.values()),420)
        for e in a.values():
            self.assertEqual(e['timeline_version'],2)
            self.assertEqual(len(e['character_ids']),2)
            for i,s in enumerate(e['shots']):
                self.assertIn(s['featured'],('duo','left','right'))
                bindings=resolve(e,i)
                for field,row in bindings.items():
                    self.assertEqual(s[field],row['id'] if row else None)
    def test_distinct_pilots_and_scores(self):
        a=load()
        pilot=[a[k] for k in ('MT01','KB01','MMA01')]
        self.assertEqual(len({tuple(s['action'] for s in e['shots']) for e in pilot}),3)
        self.assertEqual(len({score_pattern(e) for e in a}),60)
        self.assertNotEqual(prop_position('orbit',0,0,10,10),prop_position('orbit',1,1,10,10))
