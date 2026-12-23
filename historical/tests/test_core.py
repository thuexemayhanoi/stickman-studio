"""Test lõi hình, dòng thời gian, sổ mã. Không cần giọng, chạy dưới một phút.

    python -m unittest discover -s historical/tests -t .
"""
import csv
import hashlib
import unittest

import numpy as np
import skia

from historical.core import motion, registry
from historical.core.stage import Compiled, Renderer, Scene, pixels, scene_hash
from historical.matrix import filmfmt
from historical.matrix.registry_csv import CORE, TOTAL, core_names, is_core
from historical.pipeline import film as F
from historical.qa import batch, samples  # noqa: F401  nạp mã mẫu 9xx

SMALL = (480, 270)


def scene():
    return (Scene('T1', 'Thử', bg='HC-BG-990', look='trung_tinh')
            .cast('A', 'HC-CHR-901', x=700, face=1, base='HC-MOT-901', vox='HC-VOX-001')
            .cast('B', 'HC-CHR-902', x=1200, face=-1, base='HC-MOT-901', vox='HC-VOX-002')
            .shot('MS', on=['A', 'B'], lines=[('A', 'Chào bác.')], do=[('L0', 'A', 'move', 820)])
            .shot('CU', on='B', dur=2., over='A'))


class Registry(unittest.TestCase):
    def test_targets(self):
        self.assertEqual(sum(TOTAL.values()), 1320)
        self.assertEqual(sum(CORE.values()), 400)
        self.assertEqual({k: v[1:] for k, v in registry.KINDS.items()}, {k: (TOTAL[k], CORE[k]) for k in TOTAL})
        self.assertEqual(sum(is_core(k, n) for k, t in TOTAL.items() for n in range(1, t + 1)), 400)

    def test_every_asset_has_origin_and_licence(self):
        for i, a in registry.load_all().items():
            with self.subTest(i):
                self.assertTrue(a.name and a.basis and a.license and a.source)
                self.assertIn(a.era, registry.ERAS)
                self.assertNotRegex(a.license, r'(?i)\bNC\b|noncommercial')

    def test_core_names_keep_their_meaning(self):
        for i, (era, _) in core_names().items():
            self.assertRegex(i, registry.ID)
            self.assertIn(era, registry.ERAS)

    def test_fingerprint_is_per_asset(self):
        got = registry.fingerprint(['HC-CHR-901', 'HC-CHR-902'])
        self.assertNotEqual(got['HC-CHR-901'], got['HC-CHR-902'])

    def test_need_map_codes_are_unique(self):
        path = registry.ROOT / 'matrix/NEED_MAP.csv'
        if path.exists():
            rows = list(csv.DictReader(path.read_text(encoding='utf-8-sig').splitlines()))
            fresh = [(r['code'], r['kind']) for r in rows if r['cách_nối'] == 'mở rộng']
            self.assertTrue(all(c.split('-')[1] == k for c, k in fresh))


class Films(unittest.TestCase):
    def test_scripts_are_valid(self):
        for film in filmfmt.load_all():
            with self.subTest(film['id']):
                self.assertEqual(filmfmt.problems(film), [])


class Stage(unittest.TestCase):
    def test_same_time_same_pixels_in_any_order(self):
        d = scene().d
        one, two = Renderer(Compiled(d), SMALL), Renderer(Compiled(d), SMALL)
        a = bytes(pixels(one.frame(1.5)))
        for t in (0., 3., .7):
            two.frame(t)
        self.assertEqual(hashlib.sha256(a).digest(), hashlib.sha256(bytes(pixels(two.frame(1.5)))).digest())

    def test_mouth_follows_the_track(self):
        d = scene().d
        frames = [dict(v='A', open=.9)] * 40
        try:
            c = Compiled(d, {'T1.00.0': dict(dur=1.6, track=dict(fps=24, frames=frames))})
        except (KeyError, TypeError) as e:
            self.fail(f'khuôn track đổi: {e}')
        t = (c.lines[0]['t0'] + c.lines[0]['t1']) / 2
        shut = Renderer(Compiled(d, {'T1.00.0': dict(dur=1.6)}), SMALL).frame(t)
        wide = Renderer(c, SMALL).frame(t)
        self.assertGreater(np.abs(np.asarray(bytearray(pixels(shut)), int) - np.asarray(bytearray(pixels(wide)), int)).max(), 40)

    def test_audio_only_edits_keep_the_picture(self):
        a, b = scene(), scene()
        b.amb('HC-SFX-002').music('HC-MUS-001')
        self.assertEqual(scene_hash(a.d), scene_hash(b.d))
        self.assertNotEqual(scene_hash(a.d), scene_hash(scene().vfx('HC-VFX-901', 900, 600).d))

    def test_named_positions(self):
        s = Scene('T2', '', bg='HC-BG-901', look='trung_tinh')
        c = Compiled(s.cast('A', 'HC-CHR-901', x='ban+50', base='HC-MOT-901').shot('MS', on='A', dur=1.).d)
        self.assertEqual(c.actors['A'].x_at(0), c.bg.marks['ban'][0] + 50)
        with self.assertRaises(KeyError):
            Compiled(Scene('T3', '', bg='HC-BG-901').cast('A', 'HC-CHR-901', x='khongco').shot('MS', on='A', dur=1.).d)

    def test_no_one_stands_next_to_their_copy(self):
        s = scene().crowd(['HC-CHR-901', 'HC-CHR-902'], 9, 100, 1800, 850, 880, ['HC-MOT-901'], seed=3)
        r = Renderer(Compiled(s.d), SMALL)
        row = [m['chr'] for m in sorted(r.crowd_members(0, s.d['crowds'][0]), key=lambda m: m['x'])]
        self.assertEqual(len(row), 9)
        self.assertTrue(all(a != b for a, b in zip(row, row[1:])), row)

    def test_transition_starts_and_ends_on_its_pictures(self):
        from historical.core.draw import Pen
        r = Renderer(Compiled(scene().d))
        a, b = r.frame(.5), r.frame(3.)
        for i in sorted(k for k, v in registry.load_all().items() if 'transition' in v.tags):
            with self.subTest(i):
                for u, want in ((0., a), (1., b)):
                    s = skia.Surface(1920, 1080)
                    registry.get(i)(Pen(s.getCanvas(), u), a, b, u)
                    diff = np.abs(np.asarray(bytearray(pixels(s.makeImageSnapshot())), np.int16) - np.asarray(bytearray(pixels(want)), np.int16)).mean()
                    self.assertLess(diff, 1.5)

    def test_motion_loops_close(self):
        for i, a in registry.load_all().items():
            if a.kind == 'MOT' and a()['kind'] == 'base':
                clip, one, two = a(), motion.sample(i, 0.), motion.sample(i, a()['dur'])
                with self.subTest(i):
                    for k, v in one.items():
                        if not isinstance(v, str):
                            self.assertAlmostEqual(v, two[k], delta=max(.02, abs(v) * .02), msg=k)
                    self.assertGreater(clip['dur'], 1.)


class FilmTime(unittest.TestCase):
    def film(self):
        a, b = scene().into('HC-VFX-902', 1.), scene()
        b.d['id'] = 'T9'
        return F.breathe(F.Film('X-01', 'x', 'ALL', [a, b]))

    def test_overlap_and_frames(self):
        tl = F.Timeline(self.film(), {'T1.00.0': dict(dur=1.4), 'T9.00.0': dict(dur=1.4)})
        self.assertAlmostEqual(tl.dur, tl.comps[0].dur + tl.comps[1].dur - 1., places=4)
        self.assertEqual(tl.frames, round(tl.dur * 24))
        self.assertEqual(tl.problems(), [])
        ends = [s['at'] + (s['t1'] - s['t0'] if s['kind'] == 'scene' else s['dur']) for s in tl.segments]
        for left, right in zip(ends, tl.segments[1:]):
            self.assertAlmostEqual(left, right['at'], places=4)

    def test_missing_companion_command(self):
        kem = registry.get('HC-MOT-107').meta['kem']
        for co, loi in ((kem, 0), ((), len(kem))):
            s = Scene('T1', 'Thử', bg='HC-BG-990', look='trung_tinh').cast('A', 'HC-CHR-901', x=700, face=1, base='HC-MOT-901')
            s.shot('WS', dur=9., do=[(.5, 'A', 'gesture', 'HC-MOT-107'), *((.5 + t, 'A', *lenh) for t, *lenh in co)])
            tl = F.Timeline(F.Film('X-01', 'x', 'ALL', [s]), {})
            self.assertEqual(sum('thiếu lệnh' in q for q in tl.problems()), loi, tl.problems())

    def test_score_marks(self):
        tl = F.Timeline(self.film(), {'T1.00.0': dict(dur=1.4), 'T9.00.0': dict(dur=1.4)})
        self.assertAlmostEqual(tl.at('T9'), tl.starts[1])
        self.assertAlmostEqual(tl.at('T9e-1'), tl.dur - 1.)
        with self.assertRaises(KeyError):
            tl.at('S99')


if __name__ == '__main__':
    unittest.main()
