import unittest

from historical.audio import english, srt
from historical.english.numbers import spell


class English(unittest.TestCase):
    def test_numbers(self):
        self.assertEqual(spell('1917'), 'nineteen seventeen')
        self.assertIn('thousand', spell('1,797'))
        self.assertNotRegex(spell('On 24 May 1916, 3rd time, 49,000 men'), r'\d')

    def test_shapes_follow_the_model(self):
        t = [['m', .1, .2], ['ˈ', .2, .22], ['a', .22, .3], ['ː', .3, .36], [' ', .36, .4], ['f', .4, .5], ['.', .5, .9], ['b', .9, 1.]]
        self.assertEqual(english.shapes(t), [[.1, .2, 'M'], [.2, .4, 'A'], [.4, .5, 'F'], [.9, 1., 'M']])

    def test_words_when_phonemes_run_together(self):
        t = [['ɪ', .1, .2], ['n', .2, .3], ['ð', .3, .35], ['ə', .35, .4], [' ', .4, .45], ['h', .45, .5], ['ʌ', .5, .6], ['t', .6, .7]]
        w = english.spans([['in', 'ɪn'], ['the', 'ðə'], ['hut', 'hˈʌt']], t, .8)
        self.assertEqual([q[2] for q in w], ['in', 'the', 'hut'])
        self.assertEqual([round(q[0], 2) for q in w], [.1, .3, .45])

    def test_retime(self):
        self.assertEqual(english.retime([['a', 1., 2.]], (0., 2.), (0.5, 1.5)), [['a', 1., 1.5]])

    def test_narrator_is_not_a_character_voice(self):
        self.assertIn('NARRATOR', english.VOICES['EN-01']['desc'])
        self.assertEqual(len(english.VOICES), 33)


if __name__ == '__main__':
    unittest.main()
