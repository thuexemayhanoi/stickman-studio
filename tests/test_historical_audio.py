"""Âm thanh phim lịch sử: hợp đồng mã, khẩu hình, phụ đề, cộng stem. Không cần VieNeu hay mạng."""
import unittest

import numpy as np

from historical.audio import dsp, lipsync
from historical.core import registry

SR = 48000


def fake_speech(plan, seed=0):
    """Tiếng giả: mỗi âm tiết một cụm hài âm có chỗ khép, biết trước mốc thời gian."""
    rng = np.random.default_rng(seed)
    x = 1e-4 * rng.standard_normal(int(plan[-1][1] * SR) + SR // 5)
    for i, (a, b) in enumerate(plan):
        n = int((b - a) * SR)
        t = np.arange(n) / SR
        f = 130 + 20 * (i % 3)
        v = sum(np.sin(2 * np.pi * f * k * t) / k ** 1.2 * (1 + 2 * np.exp(-((f * k - 600 - 250 * (i % 3)) / 250) ** 2))
                for k in range(1, 24))
        x[int(a * SR):int(a * SR) + n] += v * .06 * np.clip((t - .04) / .03, 0, 1) * np.clip((b - a - t) / .05, 0, 1)
    return x


class Lipsync(unittest.TestCase):
    plan = [(.10, .33), (.33, .58), (.58, .85), (1.25, 1.50), (1.50, 1.78), (1.78, 2.10)]
    text = 'mẹ đọc thư, mai con về'

    def setUp(self):
        self.x = fake_speech(self.plan)
        self.t = lipsync.track(self.x, self.text)

    def test_shape(self):
        self.assertEqual(self.t['fps'], 24)
        self.assertEqual(len(self.t['frames']), int(np.ceil(len(self.x) / SR * 24)))
        self.assertTrue(all(f['v'] in 'XMFLKAEOU' and 0 <= f['open'] <= 1 for f in self.t['frames']))
        self.assertEqual([s[2] for s in self.t['syllables']], ['mẹ', 'đọc', 'thư', 'mai', 'con', 'về'])

    def test_timing(self):
        for (a, b), (t0, t1, w) in zip(self.plan, self.t['syllables']):
            self.assertLess(abs((a + b) / 2 - (t0 + t1) / 2), .09, w)

    def test_mouth_shuts(self):
        gap = [f for i, f in enumerate(self.t['frames']) if .95 < i / 24 < 1.15]
        self.assertTrue(gap and all(f['open'] == 0 for f in gap))
        s = lipsync.score(self.t, self.x)
        self.assertEqual(s['m_closed'], 1.0)
        self.assertGreater(s['corr_open_energy'], .6)
        self.assertGreaterEqual(s['closed_in_silence'], .9)

    def test_spelling(self):
        self.assertEqual(lipsync.parts('nghiêng'), ('ngh', 'iê', 'ng'))
        self.assertEqual(lipsync.parts('gì'), ('gi', 'i', ''))
        self.assertEqual(lipsync.parts('quyển'), ('qu', 'yê', 'n'))
        self.assertEqual([s for s, _ in lipsync.shapes('mưa')], ['M', 'U', 'A'])
        self.assertEqual(lipsync.shapes('cơm')[-1][0], 'M')


class Contract(unittest.TestCase):
    def test_voices(self):
        got = {i: a for i, a in registry.load_all().items() if a.kind == 'VOX'}
        self.assertGreaterEqual(len(got), 14)
        base = [a()['voice'] for a in got.values()]
        self.assertEqual(len(set(base)), len(base), 'mỗi hồ sơ một giọng gốc')
        for a in got.values():
            self.assertLessEqual({'voice', 'speed', 'pitch', 'eq', 'space', 'desc'}, set(a()))
            self.assertIn(a()['space'], (*dsp.SPACES, *dsp.BAND_SPACES))


class Meter(unittest.TestCase):
    def test_loudness_and_limiter(self):
        t = np.arange(SR * 3) / SR
        x = dsp.stereo(.1 * np.sin(2 * np.pi * 997 * t))
        self.assertAlmostEqual(dsp.lufs(x), -20, delta=.1)
        y, gain = dsp.limiter(x * 12, -1.5)
        self.assertLessEqual(dsp.true_peak(y), -1.45)
        self.assertLess(gain.min(), 1)


if __name__ == '__main__':
    unittest.main()
