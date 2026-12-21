import unittest

from assets import odd_gym_cast as cast
from assets.odd_gym_cast import qa


class SupportingCastTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = qa.run()

    def test_auto_qa_passes(self):
        failed = [k for k, v in self.report['checks'].items() if not v]
        self.assertEqual(failed, [])

    def test_three_roles_eight_expressions_three_views(self):
        self.assertEqual(set(cast.ROLES), {'coach', 'pip', 'robot'})
        self.assertEqual(len(cast.EXPRESSIONS), 8)
        self.assertEqual(cast.VIEWS, ('front', 'side', 'back'))

    def test_six_closed_motions_each(self):
        for role, motions in cast.MOTIONS.items():
            self.assertEqual(len(motions), 6, role)
            for name, (_, tracks) in motions.items():
                self.assertEqual(tracks[0][1], cast.NEUTRAL, name)
                self.assertEqual(tracks[-1][1], cast.NEUTRAL, name)

    def test_silhouettes_differ_from_copper_and_slate(self):
        for role in cast.ROLES:
            self.assertTrue(self.report['checks'][f'{role}_silhouette_distinct_from_A_B'], role)

    def test_reserved_for_compilation_only(self):
        from pipeline import lot_a
        import inspect
        src = inspect.getsource(lot_a) + inspect.getsource(__import__('engine.lot_a', fromlist=['x']))
        self.assertNotIn('odd_gym_cast', src)
        self.assertTrue(all('long compilation only' in a['usage'] for a in cast.catalog()))

    def test_human_score_kept_separate(self):
        self.assertEqual(self.report['human_visual_score'], 'UNSCORED')


if __name__ == '__main__':
    unittest.main()
