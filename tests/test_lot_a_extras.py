"""Tests for the fixes made after the Lot A trial renders and for the compilation helpers."""
import json
import unittest

from PIL import Image

from engine import lot_a
from pipeline import lot_a_compilation as comp
from pipeline import lot_a_seo as seo


class AfterTrialFixes(unittest.TestCase):
    def test_props_hold_on_final_beat(self):
        tl = lot_a.Timeline(lot_a.load('OG-001'))
        st = lot_a.prop_state(tl, 'p1', tl.duration - .05)
        self.assertGreater(st[5], .99)          # opacity: no fade-out at the end

    def test_depth_scale_shrinks_back_props(self):
        tl = lot_a.Timeline(lot_a.load('OG-141'))
        b = tl.beats[8]['props']['p1']
        st = lot_a.prop_state(tl, 'p1', tl.times[8] + .01)
        self.assertLess(st[3], b[3] * .99)     # drawn smaller than authored: it stands behind the floor line

    def test_contact_point_is_drawing_bottom(self):
        spr, ax, ay = lot_a.placed_sprite('OG-PROP-151', .3, 0, 1, 1, None, 1)
        box = spr.getchannel('A').getbbox()
        self.assertLessEqual(abs(box[3] - 1 - ay), 3)

    def test_shadow_vfx_lies_flat(self):
        canvas = Image.new('RGBA', (lot_a.W, lot_a.H))
        lot_a.draw_vfx(canvas, 'OG-VFX-016', 270, 680, .5)
        box = canvas.getchannel('A').getbbox()
        if box:
            self.assertLess(box[3] - box[1], (box[2] - box[0]) * .5)

    def test_camera_keeps_focus_prop_when_cheap(self):
        z, cx, cy = lot_a.frame_limits(1.85, 270, 585, [200, 330], [(380, 470)])
        self.assertLessEqual(470, cx + 540 / z / 2 + 1)


class CompilationHelpers(unittest.TestCase):
    def test_order_groups_and_strongest_first(self):
        seq, eps, score = comp.order()
        self.assertEqual(sorted(seq), sorted(lot_a.load(c)['id'] for c in seq))
        self.assertEqual(len(seq), 20)
        self.assertEqual(seq[0], max(seq, key=lambda c: score[c]))
        groups = [eps[c]['group'] for c in seq]
        seen = []
        for g in groups:                      # each group is contiguous
            if not seen or seen[-1] != g:
                self.assertNotIn(g, seen)
                seen.append(g)

    def test_side_fill_has_no_black_bars(self):
        im = comp.side_plate('OG-BG-011')
        self.assertEqual(im.size, (1920, 1080))
        for x in (5, 300, 1615, 1914):
            col = [im.getpixel((x, y)) for y in range(0, 1080, 40)]
            self.assertTrue(all(sum(p) > 120 for p in col), x)

    def test_transition_frame(self):
        im = comp.transition_frame(1.2, 'OG-BG-011', 'robot', 0)
        self.assertEqual(im.size, (1920, 1080))


class SeoGuards(unittest.TestCase):
    def test_tags_filtered_to_pool(self):
        self.assertEqual(seo.keep_allowed(['Stick Figure Comedy', 'made up keyword', '#oddstick gym'],
                                          ['stick figure comedy', 'oddstick gym']),
                         ['stick figure comedy', 'oddstick gym'])

    def test_spend_cap_below_owner_limit(self):
        self.assertLessEqual(seo.SPEND_CAP_USD, 50)


if __name__ == '__main__':
    unittest.main()
