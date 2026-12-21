import unittest
from collections import Counter
from pathlib import Path
from pipeline.studio import load, PILOTS

class SlateTests(unittest.TestCase):
    def test_slate(self):
        rows=load()
        self.assertEqual(len(rows),60)
        self.assertEqual(sorted(Counter(e['style'] for e in rows.values()).values()),[10]*6)
        self.assertEqual(len({e['title'] for e in rows.values()}),60)
        self.assertTrue(PILOTS<=rows.keys())
        for code,e in rows.items():
            with self.subTest(code=code):
                self.assertEqual(e['shots'][0]['start'],0)
                self.assertLessEqual(e['shots'][0]['end'],2)
                self.assertTrue(e['description'] and e['tags'] and e['hashtags'])
                self.assertGreaterEqual(len({s['action'] for s in e['shots']}),4)

if __name__=='__main__': unittest.main()
