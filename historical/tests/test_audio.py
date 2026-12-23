"""Âm thanh phim lịch sử: hợp đồng mã, khẩu hình, phụ đề, cộng stem. Không cần VieNeu hay mạng."""
import tempfile
import unittest
from pathlib import Path

import numpy as np
import soundfile as sf

from historical.audio import dsp, lipsync, mix, music, sfx, srt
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
        goc = {a()['voice']: a() for i, a in got.items() if i < 'HC-VOX-025'}
        self.assertEqual(len(goc), sum(i < 'HC-VOX-025' for i in got), '001 đến 024: mỗi hồ sơ một giọng gốc')
        lai = {i: a() for i, a in got.items() if i >= 'HC-VOX-025'}         # chủ dự án duyệt 13 giọng dùng lại giọng gốc
        self.assertEqual(len({v['voice'] for v in lai.values()}), len(lai), 'mỗi giọng gốc chỉ được dùng lại một lần')
        for i, v in lai.items():
            u = goc[v['voice']]
            self.assertGreaterEqual(max(abs(v['pitch'] - u['pitch']), abs(v['formant'] - u['formant'])), 1.4, f'{i} đổi quá ít so với giọng gốc')
        for a in got.values():
            self.assertLessEqual({'voice', 'speed', 'pitch', 'eq', 'space', 'desc'}, set(a()))
            self.assertIn(a()['space'], (*dsp.SPACES, *dsp.BAND_SPACES))


    def test_sounds(self):
        got = {i: a for i, a in registry.load_all().items() if a.kind == 'SFX' and int(i[-3:]) < 900}
        self.assertLessEqual({f'HC-SFX-{k:03d}' for k in range(1, 64)}, set(got))
        rng = np.random.default_rng(0)
        for i in ('HC-SFX-007', 'HC-SFX-033', 'HC-SFX-047'):
            x = got[i](rng, SR)
            self.assertLessEqual(np.abs(x).max(), .9, i)
            self.assertGreater(np.abs(x).max(), .3, i)
        a, b = (got['HC-SFX-007'](np.random.default_rng(5), SR) for _ in 'ab')
        self.assertTrue(np.array_equal(a, b), 'cùng hạt giống phải ra cùng tiếng')

    def test_loop_seam(self):
        x = dsp.mono(registry.get('HC-SFX-044').fn(np.random.default_rng(1), SR, dur=3.))
        self.assertEqual(len(x), 3 * SR)
        jump = abs(x[0] - x[-1])
        self.assertLess(jump, 3 * np.percentile(np.abs(np.diff(x)), 99.5))

    def test_scores_parse(self):
        got = [a for i, a in registry.load_all().items() if a.kind == 'MUS']
        self.assertGreaterEqual(len(got), 20)
        for a in got:
            p = {**a(), 'id': a.id}
            for dur in (None, 24., 47., 83.):   # mỗi câu đủ phách, mọi bè có nhạc cụ, kết không tràn cue
                parts, stop, closed = music.schedule(p, dur, np.random.default_rng(0))
                self.assertTrue(any(parts.values()), a.id)
                self.assertLessEqual({v[0] for v in p['voices'].values()}, set(music.PLAYERS))
                if dur:
                    self.assertTrue(closed and stop < dur, f'{a.id} {dur}')

    def test_every_sound_and_piece_is_in_catalog(self):
        text = (Path(music.__file__).with_name('CATALOG.md')).read_text('utf-8')
        for i, a in registry.load_all().items():
            if a.kind in ('SFX', 'MUS') and int(i[-3:]) < 900:
                self.assertIn(f'| {i} | {a.name} |', text)


class Peak(unittest.TestCase):
    def test_segment_cut_is_not_a_peak(self):
        """Đo theo khúc 10 giây: vết cắt giữa tiếng to không được tính thành đỉnh; đỉnh thật giữa hai mẫu vẫn phải thấy."""
        t = np.arange(dsp.SR * 21) / dsp.SR
        loud = .8 * np.sign(np.sin(2 * np.pi * 2.03 * t)) * np.minimum(1, np.abs(np.sin(2 * np.pi * 2.03 * t)) * 20)
        loud = dsp.fade(loud, .05, .05)      # hai đầu file êm, chỉ còn vết cắt giữa khúc
        self.assertAlmostEqual(dsp.true_peak(loud), dsp.db(.8), delta=.1)
        between = .8 * np.sin(2 * np.pi * dsp.SR / 4 * t + np.pi / 4)           # mẫu nào cũng chỉ tới .566
        self.assertAlmostEqual(dsp.true_peak(between[dsp.SR // 2:]), dsp.db(.8), delta=.4)


class Mix(unittest.TestCase):
    """Cue sheet nhỏ đúng khuôn historical/pipeline/film.py."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        d = Path(cls.tmp.name)
        cls.old, sfx.CACHE = sfx.CACHE, d / 'cache'
        x = fake_speech([(.1, .4), (.4, .8), (.8, 1.3), (1.4, 1.9)])
        sf.write(d / 'a.wav', x * dsp.undb(-20 - dsp.lufs(x)), SR, subtype='PCM_24')
        line = dict(wav=str(d / 'a.wav'), dur=len(x) / SR, gain=0, pan=0, space='room', off=False)
        cls.cues = dict(id='T', title='', fps=24, duration=9., music=[], quiet=[[5., 7.]],
                        dialogue=[dict(line, key='a', t=.5, speaker='Lành', who='A', text='Mẹ ơi, con vẫn khỏe.'),
                                  dict(line, key='b', t=2.8, speaker='Kể', who='KE', off=True, text='Thư đi hai tháng.')],
                        sfx=[dict(id='HC-SFX-044', t=0, dur=9., gain=0, pan=0, fade=1., bed=True),
                             dict(id='HC-SFX-007', t=5.6, gain=0, pan=.2)])
        cls.rep = mix.build(cls.cues, d / 'stems')

    @classmethod
    def tearDownClass(cls):
        sfx.CACHE = cls.old
        cls.tmp.cleanup()

    def test_stems_add_up(self):
        x = {k: sf.read(self.rep[k], always_2d=True)[0] for k in ('dialogue', 'music', 'effects', 'mix')}
        self.assertEqual({len(v) for v in x.values()}, {9 * SR})
        total = x['dialogue'] + x['music'] + x['effects']
        free = np.abs(total).max(axis=1) < .5   # ngoài chỗ bộ chặn đỉnh làm việc
        self.assertLess(np.abs(total - x['mix'])[free].max(), .12)
        self.assertLess(self.rep['stem_sum_error_db'], -60)

    def test_levels(self):
        self.assertAlmostEqual(self.rep['lufs'], -15, delta=.7)
        self.assertLessEqual(self.rep['true_peak_dbtp'], -1.5)
        self.assertEqual(self.rep['human_listen'], 'chưa duyệt')

    def test_quiet_keeps_the_event(self):
        x = sf.read(self.rep['effects'])[0]
        bed, event = x[int(6.75 * SR):int(6.9 * SR)], x[int(6.1 * SR):int(6.3 * SR)]
        self.assertLess(np.abs(bed).max(), .02)
        self.assertGreater(np.abs(event).max(), .05)

    def test_subtitles(self):
        p = Path(self.tmp.name) / 'a.srt'
        self.assertEqual(srt.write(self.cues, p), [])
        self.assertIn('Thư đi hai tháng.', p.read_text('utf-8'))
        self.assertNotIn('KỂ', p.read_text('utf-8'))


class Subtitles(unittest.TestCase):
    def test_long_line_is_split(self):
        text = ('Anh viết thế thì mẹ biết ngay là anh nói dối, mà mẹ biết thì mẹ lại lo, '
                'lo rồi mẹ lại không ngủ được, không ngủ được thì mẹ lại ngồi dậy đọc thư anh lần nữa.')
        cues = dict(duration=20., dialogue=[dict(key='a', t=1., dur=11., text=text, speaker='Lành')])
        rows = srt.entries(cues)
        self.assertGreaterEqual(len(rows), 3)
        self.assertEqual(' '.join(' '.join(r[2].split()) for r in rows), text)
        for (a, b, t), nxt in zip(rows, [*rows[1:], None]):
            self.assertTrue(all(len(x) < 42 for x in t.split('\n')) and t.count('\n') <= 1, t)
            self.assertTrue(nxt is None or b <= nxt[0])

    def test_check_finds_faults(self):
        bad = '1\n00:00:01,000 --> 00:00:03,000\nmột\n\n2\n00:00:02,000 --> 00:00:02,200\n' + 'x' * 60 + '\n'
        self.assertGreaterEqual(len(srt.check(bad, 10)), 2)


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
