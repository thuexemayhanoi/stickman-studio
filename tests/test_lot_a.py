import json
import unittest
from pathlib import Path

from PIL import Image

from engine import lot_a
from pipeline import lot_a as runner

ROOT = Path(__file__).resolve().parents[1]


class LotATimelineTests(unittest.TestCase):
    def test_all_twenty_load_and_authorised_list_matches_beats(self):
        files = sorted(p.stem for p in (ROOT / 'beats').glob('OG-*.json'))
        self.assertEqual(files, sorted(runner.LOT_A))
        for code in runner.LOT_A:
            tl = lot_a.Timeline(lot_a.load(code))
            self.assertEqual(len(tl.beats), 16)
            self.assertEqual(tl.beats[0]['t'], 0)
            self.assertTrue(any(0 < b['t'] <= 2 for b in tl.beats))
            self.assertIn(code, lot_a.RECIPES)

    def test_screen_text_rejected(self):
        ep = json.loads((ROOT / 'beats/OG-041.json').read_text())
        ep['beats'][3]['production']['screen_text'] = 'HELLO'
        path = ROOT / 'beats/OG-041.json'
        original = path.read_text()
        try:
            path.write_text(json.dumps(ep))
            with self.assertRaises(ValueError):
                lot_a.load('OG-041')
        finally:
            path.write_text(original)

    def test_pilot_runner_unchanged_scope(self):
        from pipeline import odd_gym
        self.assertEqual(len(odd_gym.IDS), 12)
        self.assertNotIn('OG-001', odd_gym.IDS)


class EngineFeatureTests(unittest.TestCase):
    def test_foot_lock_planted_feet_do_not_slide(self):
        tl = lot_a.Timeline(lot_a.load('OG-002'))
        seg = next(g for g in tl.gaits[0] if abs(g['x1'] - g['x0']) > 1)
        prev = None
        slides = []
        for n in range(1, 400):
            t = seg['ts'] + (seg['te'] - seg['ts']) * n / 400
            _, feet, _, _, _ = lot_a.gait_state(tl, 0, t)
            if prev:
                for (x0, l0), (x1, l1) in zip(prev, feet):
                    if l0 == 0 and l1 == 0:
                        slides.append(abs(x1 - x0))
            prev = feet
        self.assertTrue(slides)
        self.assertLess(max(slides), 1e-9)

    def test_gait_reaches_destination_stance(self):
        tl = lot_a.Timeline(lot_a.load('OG-002'))
        for g in tl.gaits[0]:
            x, feet, *_ = lot_a.gait_state(tl, 0, g['te'])
            self.assertAlmostEqual(x, g['x1'], places=6)
            for (fx, lift), target in zip(feet, g['f1']):
                self.assertAlmostEqual(fx, target, places=6)
                self.assertAlmostEqual(lift, 0, places=6)

    def test_parallax_layers_move_at_different_rates(self):
        rel = {n: 1 - d / lot_a.ACTOR_DEPTH for n, d in lot_a.LAYER_DEPTH.items()}
        self.assertGreater(rel['back'], rel['mid'])
        self.assertEqual(rel['floor'], 0)
        self.assertLess(rel['foreground'], 0)
        layers = lot_a.bg_layers('OG-BG-011')
        self.assertGreater(layers['back'][0].width, 1080 + 2 * 90)

    def test_squash_stretch_preserves_area(self):
        for local in (0., .1, .31, .62, .63):
            _, _, _, sx, sy, _ = lot_a.behaviour('bounce', local, 2, dict(radius=30, scale=1, slot_index=0))
            self.assertAlmostEqual(sx * sy, 1, places=6)

    def test_mesh_morph_changes_pixels_but_keeps_size(self):
        im = lot_a.prop_texture('OG-PROP-001', 160)
        for kind in ('wave', 'bend', 'fold'):
            out = lot_a.warp(im, (kind, .7))
            self.assertEqual(out.size, im.size)
            self.assertNotEqual(out.tobytes(), im.tobytes())

    def test_prop_rig_rotates_about_contact_point(self):
        spr, ax, ay = lot_a.placed_sprite('OG-PROP-062', .5, 30, 1, 1, None, 1)
        self.assertEqual((ax, ay), (spr.width // 2, spr.height // 2))
        flat, _, _ = lot_a.placed_sprite('OG-PROP-062', .5, 0, 1, 1, None, 1)
        self.assertNotEqual(spr.tobytes(), flat.tobytes())

    def test_spawn_snap_pops_in_with_overshoot(self):
        values = [lot_a.ease_out_back(u, 2.2) for u in [i / 50 for i in range(51)]]
        self.assertGreater(max(values), 1.0)
        self.assertAlmostEqual(values[-1], 1.0)
        self.assertEqual(values[0], 0.0)

    def test_behaviours_crossfade_without_pops(self):
        tl = lot_a.Timeline(lot_a.load('OG-001'))
        for k in range(1, len(tl.beats)):
            t = tl.times[k]
            before = lot_a.prop_offsets(tl, 'p1', t - 1e-4, dict(radius=30, scale=.6, slot_index=0))
            after = lot_a.prop_offsets(tl, 'p1', t + 1e-4, dict(radius=30, scale=.6, slot_index=0))
            self.assertLess(abs(before[0] - after[0]), 3)
            self.assertLess(abs(before[1] - after[1]), 3)

    def test_camera_keeps_both_performers_in_frame(self):
        for code in ('OG-001', 'OG-061', 'OG-182'):
            tl = lot_a.Timeline(lot_a.load(code))
            for n in range(0, round(tl.duration * 30), 7):
                t = n / 30
                z, cx, cy = lot_a.camera(tl, t)
                half = 270 / z
                for i in range(2):
                    x = lot_a.actor_x(tl, i, t)
                    self.assertGreaterEqual(x - 50, cx - half - 1e-6)
                    self.assertLessEqual(x + 50, cx + half + 1e-6)

    def test_reflection_and_occlusion_render(self):
        tl = lot_a.Timeline(lot_a.load('OG-001'))
        im = lot_a.frame(tl, 1.2, record=False)
        self.assertEqual(im.size, (1080, 1920))
        self.assertEqual(im.mode, 'RGB')

    def test_expressions_change_face_pixels(self):
        from assets import odd_gym_250 as v1
        from assets.odd_gym_v2 import art
        faces = set()
        for e in art.EXPRESSIONS:
            im = Image.new('RGBA', (80, 80))
            sd = v1._ScaledDraw(im, 2)
            art.face(sd, 20, 20, e, False)
            faces.add(im.tobytes())
        self.assertEqual(len(faces), len(art.EXPRESSIONS))


class LotAAudioTests(unittest.TestCase):
    def test_captions_have_no_dialogue_and_are_ordered(self):
        tl = lot_a.Timeline(lot_a.load('OG-021'))
        srt = runner.captions(tl)
        blocks = [b for b in srt.strip().split('\n\n') if b]
        self.assertGreater(len(blocks), 5)
        last = -1
        for b in blocks:
            lines = b.split('\n')
            self.assertTrue(lines[2].startswith('[') and lines[2].endswith(']'))
            start = lines[1].split(' --> ')[0]
            h, m, rest = start.split(':')
            s = int(h) * 3600 + int(m) * 60 + float(rest.replace(',', '.'))
            self.assertGreaterEqual(s, last)
            last = s

    def test_every_lot_a_cue_has_caption_text(self):
        for code in runner.LOT_A:
            tl = lot_a.Timeline(lot_a.load(code))
            for _, aid, _, text in runner.events(tl):
                self.assertIn(lot_a.asset(aid)['name'], runner.CAPTION)


if __name__ == '__main__':
    unittest.main()
