import unittest
from qa.review import CRITERIA,evaluate
class ReviewTests(unittest.TestCase):
    def test_digest_and_gate(self):
        review=dict(reviewer='Sample tester',device='test device',date='2026-12-21',sha256='exact',
                    scores={k:{'score':8,'reason':'fixture'} for k in CRITERIA})
        tech=dict(status='TECHNICAL_PASS',sha256='exact')
        r=evaluate(review,tech)
        self.assertEqual(r['status'],'MEETS_RUBRIC')
        self.assertFalse(r['owner_approval'])
        review['scores']['phone_legibility']['score']=5.9
        self.assertEqual(evaluate(review,tech)['status'],'NEEDS_REVISION')
        review['sha256']='different'
        with self.assertRaises(ValueError):evaluate(review,tech)
