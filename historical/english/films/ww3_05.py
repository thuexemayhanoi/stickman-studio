"""Mr. Penny's Book. English film from historical/films/WW3-05.film.txt. Entirely fictional.

Planted for the last quarter: the torn first page with one word left in the corner, Miss Marsh's hands behind her back, Mr. Penny's "there's a debt here", and the first ten bags that nobody ever signed for.
"""
import math

import numpy as np

from ...assets.bg.batch_07 import contact, mat_nuoc, may_mem, nen_troi, stars
from ...assets.chr import kit_nguoi as K
from ...assets.chr.kit_nguoi import hai_quan
from ...assets.mot.kit_dien import Fv, Nv, chan, k as key, lap
from ...audio import dsp
from ...audio.foley import modal, secs, shot
from ...core import motion
from ...core.draw import shade
from ...core.registry import asset, get
from ...core.stage import _do
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, closer, film as make
from . import ww3_02  # noqa: F401  (the tea mug)
from .ww3_04 import _part, chr_

TAU = 2 * math.pi
INK, BLUE, PAPER = '#2f2a2c', '#2b3a66', '#f3e8cb'


def ramp(t, a, b):
    k = min(1., max(0., (t - a) / (b - a)))
    return k * k * (3 - 2 * k)


# ================================================================ people
@asset('HC-CHR-915', 'Mr. Penny at ease: no suitcase', era='WW3', basis='HC-CHR-152 without the case')
def penny():
    return chr_('HC-CHR-152', drop=('cap',))


@asset('HC-CHR-916', 'Mr. Penny, nineteen years later: the suit fits', era='WW3', basis='HC-CHR-152 with white hair, straight shoulders and a woolly hat')
def penny_old():
    s = chr_('HC-CHR-152', drop=('cap', 'felt_hat', 'tay_dai'), tint={'#6b6260': '#e4dfd4'}, build=dict(age=1., shoulder=.062, wide=.95), hair_c='#e4dfd4', cuff=1.2)
    s['wear'] = [(a, f, dict(o, nguc=.074, eo=.070, hong=.072, loe=.080) if 'loe' in o and 've' in o else o) for a, f, o in s['wear']] + [_part('HC-CHR-149', 'mu_len', 6, c='#b5563f', tua='#f0e0c0')]
    return s


@asset('HC-CHR-917', 'Tally, grown up', era='WW3', basis='HC-CHR-151 (6) as a man of 28')
def tally_man():
    a, b = get('HC-CHR-151')(kieu=6), get('HC-CHR-151')(kieu=10)
    return dict(b, build=dict(b['build'], h=1.0), skin=a['skin'], blush=a['blush'], sleeve='#4f8a9a', trouser='#5b5148', hair_c='#33262a',
                wear=[*hai_quan('#5b5148', b=1.2), *[(l, f, dict(o, c='#4f8a9a') if 'c' in o and l == 'trunk' else o) for l, f, o in b['wear'] if l == 'trunk']] + [w for w in a['wear'] if w[1].__name__ in ('shaggy', 'cai_tai', '_so_con')])


@asset('HC-CHR-918', 'Miss Marsh, nineteen years later', era='WW3', basis='HC-CHR-151 (5) with grey hair, no books')
def marsh_old():
    return chr_('HC-CHR-151', 5, drop=('_chong_sach',), tint={'#5b4236': '#d3cdc4', '#7a6a9a': '#5a7a8a'}, build=dict(age=.8, hunch=4), hair_c='#d3cdc4')


@asset('HC-CHR-919', 'Miss Marsh', era='WW3', basis='HC-CHR-151 (5) with her hands free')
def marsh():
    return chr_('HC-CHR-151', 5, drop=('_chong_sach',))


@asset('HC-CHR-991', 'The Mayor without his speech', era='WW3', basis='HC-CHR-151 (2)')
def mayor_bare():
    return chr_('HC-CHR-151', 2, drop=('to_dien_van',))


@asset('HC-MOT-991', 'Both hands behind the back, and kept there', era='WW3', who='HC-CHR-919', basis='the first pose of HC-MOT-131, held')
def hands_behind():
    back = {**Nv(-.032, -.198, 0, 'fist', -1), **Fv(-.022, -.198, 0, 'fist', -1)}
    return lap(6., key(0, back, chan((-.045,), (.050,)), lean=-1, bend=0, neck=5, shrug=.25, breath=0, rx=0), key(1.6, breath=.8, shrug=.45), key(3.1, breath=-.5, rx=-.008, shrug=.2), key(4.4, breath=.7, rx=.006, shrug=.4), key(5.2, breath=0, rx=0))


@asset('HC-MOT-992', 'On a very low chair, both hands behind the back', era='WW3', who='HC-CHR-919', basis='HC-MOT-007 with the arms of HC-MOT-991')
def low_hands_behind():
    q = {a: v for a, v in motion.sample('HC-MOT-007', 0.).items() if a[0] not in 'nf' and a not in ('hn', 'hf')}
    back = {**Nv(-.032, -.198, 0, 'fist', -1), **Fv(-.022, -.198, 0, 'fist', -1)}
    return lap(6., key(0, {**q, **back}, breath=0), key(3., breath=.8), key(4.6, breath=-.4))


# ================================================================ things
@asset('HC-PRP-991', "Tally's portrait of Mr. Penny", era='WW3', basis='made for this film: a child draws what everybody remembers', w=360, h=460)
def portrait(g):
    g.rect(-180, -460, 360, 460, '#fbf6e6', width=5, shade_k=.06)
    for x in (-150, 150):
        g.ellipse(x, -440, 7, 7, '#c0503e', width=2)
    c = '#3b5fa0'
    g.line([(-40, -60), (-40, -210), (30, -210), (30, -20)], 9, c)                    # one long leg, one short: tall and short
    g.ellipse(-4, -240, 74, 58, '#f0c23a', width=6)
    g.line([(-70, -250), (-140, -330)], 9, c)
    g.line([(64, -250), (120, -180), (160, -190)], 9, c)
    g.ellipse(0, -346, 58, 52, '#f7cfa6', width=6)
    g.ellipse(-22, -356, 14, 16, '#ffffff', width=4)
    g.ellipse(24, -356, 14, 16, '#ffffff', width=4)
    g.ellipse(-20, -354, 7, 8, '#2f6fd0', outline=False)
    g.ellipse(26, -354, 7, 8, '#3a9a4a', outline=False)
    g.curve([(-60, -322), (-24, -334), (0, -324), (26, -334), (62, -318)], 11, '#7a4a2c')
    g.curve([(-20, -312), (2, -304), (26, -314)], 5, '#c0503e')
    g.rect(-44, -430, 88, 38, '#3a3a44', width=5)
    g.rect(-76, -398, 152, 12, '#3a3a44', width=5)
    g.ellipse(170 - 20, -196, 26, 11, '#8fb0b8', width=4)
    g.text('MR. PENNY', 96, -24, 30, '#c0503e', align='center')


@asset('HC-PRP-992', 'A chair for a seven-year-old', era='WW3', basis='the chairs of HC-BG-120', w=120, h=150)
def tiny(g, c='#4a7fae'):
    contact(g, 0, 0, 54, 7, .35)
    for x in (-40, 40):
        g.line([(x, 0), (x * .85, -52)], 11, INK)
        g.line([(x, 0), (x * .85, -52)], 6, shade(c, -.2))
    g.rect(-50, -62, 100, 14, c, width=4, r=4)
    g.line([(-42, -58), (-50, -138)], 13, INK)
    g.line([(-42, -58), (-50, -138)], 8, c)
    g.rect(-60, -146, 20, 34, c, width=4, r=5)


def _cod(g):
    g.poly([(-62, 0), (-20, -18), (34, -13), (62, -2), (34, 13), (-20, 16)], '#8fa3a8', smooth=True, width=4)
    g.poly([(-56, 0), (-86, -18), (-80, 0), (-86, 18)], '#7a8f95', width=4)
    g.ellipse(42, -4, 5, 5, '#1f1b1d', outline=False)


def _shoe(g, c='#8a4a2c'):
    g.poly([(-30, 0), (-30, -30), (-8, -30), (2, -16), (32, -12), (34, 0)], c, smooth=False, width=4)
    g.line([(-6, -20), (6, -15)], 3, '#f0e0c0')


def _pile(g, n):
    if n >= 1:
        with g.at(-4, 0):
            _shoe(g)
        with g.at(16, -4):
            _shoe(g, '#a0593a')
    if n >= 2:
        with g.at(4, -42, rot=-8):
            _cod(g)
    if n >= 3:
        g.poly([(-34, -58), (34, -58), (26, -36), (-26, -36)], '#c9a062', width=4)
        for i in range(5):
            g.ellipse(-22 + 11 * i, -62 - 5 * (i % 2), 9, 11, '#f4e6d2', width=3)
    if n >= 4:
        g.poly([(-28, -74), (-24, -104), (0, -116), (24, -104), (28, -74)], '#b5563f', smooth=True, width=4)
        g.rect(-32, -82, 64, 14, '#d07a5c', width=4, r=6)
        g.ellipse(0, -118, 10, 10, '#f0e0c0', width=3)


@asset('HC-PRP-993', 'What the town gives a man who is only getting some air', era='WW3', basis='made for this film: shoes, a cod, six eggs, a woolly hat', w=140, h=160, held=True)
def armful(g, n=4, held=True):
    with g.at(10 if held else 0, 4, rot=-30 if held else 0, scale=.72 if held else 1.):
        _pile(g, n)


@asset('HC-PRP-994', 'The page that was torn out', era='WW3', basis='made for this film', w=100, h=130, held=True)
def torn(g, held=True, rot=-30.):
    with g.at(12, -14, rot=rot, scale=.62):
        p = [(-34, -60), (44, -62), (46, 58), (-40, 60), (-30, 34), (-42, 12), (-32, -8), (-44, -30)]
        g.poly(p, '#e9d6a4', width=4, smooth=False)
        for i in range(6):
            g.line([(-20, -38 + i * 16), (30 - 7 * (i % 3), -38 + i * 16)], 3, BLUE, .7)
        g.line([(4, -60), (4, 58)], 2, '#b89c62', .7)


@asset('HC-PRP-995', "The old harbour ledger, closed", era='WW3', basis='made for this film', w=120, h=140, held=True)
def ledger(g, held=True, rot=-30.):
    with g.at(14, -4, rot=rot, scale=.62):
        g.rect(-52, -66, 104, 132, '#f0e3c0', width=4, r=3)
        g.rect(-58, -70, 104, 134, '#3f6a58', width=5, r=5)
        g.rect(-58, -70, 20, 134, '#8a4a2c', width=4, r=4)
        g.rect(-24, -40, 56, 34, '#efe2bd', width=3, r=3)
        g.line([(-16, -28), (24, -28)], 3, BLUE)
        g.line([(-16, -17), (14, -17)], 3, BLUE)


@asset('HC-PRP-997', 'A rope from hand to hand', era='WW3', basis='made for this film', w=1500, h=80)
def rope(g, w=1400, sag=26., jerk=6., low=0.):
    n = 40
    p = [(-w / 2 + w * i / n, sag * math.sin(math.pi * i / n) + jerk * math.sin(g.t * 3.1 + i * .5) * math.sin(math.pi * i / n) + low * (1 - i / n) ** 3) for i in range(n + 1)]
    g.line(p, 15, INK)
    g.line(p, 9, '#c9a062')
    for i in range(0, n, 1):
        x, y = p[i]
        g.line([(x, y - 4), (x + 9, y + 4)], 2.4, '#8a6a3a')


@asset('HC-PRP-998', 'A stoneware jar of rice', era='WW3', basis='made for this film', w=120, h=150)
def jar(g, full=1.):
    contact(g, 0, 0, 56, 7, .35)
    g.poly([(-46, 0), (-58, -60), (-44, -112), (-34, -126), (34, -126), (44, -112), (58, -60), (46, 0)], '#b98a5a', smooth=True, width=5)
    g.rect(-38, -136, 76, 18, '#8a5f3a', width=4, r=5)
    g.line([(-54, -72), (54, -72)], 6, '#e6d3a8')
    if full > 0:
        g.ellipse(0, -138, 32, 12 * full, '#fbf6e6', width=3)


@asset('HC-PRP-999', 'Tiles, a hammer and a bucket on the roof', era='WW3', basis='made for this film', w=200, h=120)
def tiles(g, n=4):
    contact(g, 0, 0, 70, 6, .3)
    for i in range(n):
        g.poly([(-60, -i * 15), (-52, -14 - i * 15), (52, -14 - i * 15), (60, -i * 15)], shade('#c0603f', .06 * (i % 2)), width=4)
    g.line([(84, 0), (120, -56)], 11, INK)
    g.line([(84, 0), (120, -56)], 6, '#b98a5a')
    g.rect(104, -72, 40, 20, '#7a8288', width=4, r=3)


# ================================================================ pages, full frame
def _desk(g, c='#3a2c26'):
    g.rect(-20, -20, 1960, 1120, c, outline=False, shade_k=.4)
    g.glow(960, 420, 1100, '#ffcf8a', .22)


def _write(g, s, x, y, size, t, c=BLUE, style='Italic', cps=22., a=1.):
    n = int(max(0., t) * cps)
    if n:
        g.text(s[:n], x, y, size, c, a, style, align='left')


@asset('HC-VFX-991', 'The ledger with one page missing', era='WW3', basis='made for this film: a torn edge, a corner with one word on it, and later the page that fits', at=(0, 0), z=90, dur=12.)
def stub(g, dur=12., join=None):
    """join: seconds at which the torn page has slid home. None: only the corner is there."""
    _desk(g)
    t = g.t
    with g.at(960, 560, rot=-.8, scale=1 + .005 * t):
        g.rect(-800, -440, 1600, 880, '#3f6a58', width=8, r=14)
        for i in range(4):
            g.rect(-770 + 4 * i, -414 + 3 * i, 1540 - 8 * i, 828 - 6 * i, shade(PAPER, -.10 + .03 * i), width=2)
        for s in (-1, 1):
            g.poly([(0, -404), (s * 764, -404), (s * 764, 404), (0, 404)], PAPER, width=3, shade_k=.05)
        g.vgrad(-120, -404, 240, 808, ['#c9b487', '#c9b487'], alpha=.35)
        for i in range(11):
            g.line([(-730, -310 + i * 62), (-60, -310 + i * 62)], 2.4, '#9fb0b8', .7)
        r = np.random.default_rng(5)
        edge = [(118 + r.uniform(-26, 26), -404 + 808 * i / 17) for i in range(18)]
        edge[:4] = [(420, -404), (400, -352), (330, -300), (190, -262)]
        for i in range(11):
            g.line([(60, -310 + i * 62), (730, -310 + i * 62)], 2.4, '#9fb0b8', .5)
        off = 1. if join is None else 1 - ramp(t, .3, join)
        if off < 1:                                                                  # the rest of the page
            dx, dy, a = 760 * off, 120 * off, 7 * off
            with g.at(dx, dy, rot=a):
                g.poly(edge + [(764, 404), (764, -404)], '#ead7a6', width=3, smooth=False, shade_k=.05)
                g.line([(442, -404), (442, 404)], 2.4, '#b89c62', .7)
                g.line([(130, 0), (764, 0)], 2.4, '#b89c62', .7)
                for i, q in enumerate(('took from the', 'LIFEBOAT FUND', 'of 42 families', 'everything.')):
                    g.text(q, 210, -150 + i * 124, 66 if i == 1 else 74, '#a8382c' if i in (1, 3) else BLUE, style='Regular' if i == 1 else 'Italic', align='left')
        g.poly([(4, -404)] + edge + [(4, 404)], '#e6d2a0', width=3, smooth=False, shade_k=.05)        # what is left in the book
        g.line([(x + 3, y) for x, y in edge], 5, '#fffaf0', .9)
        g.text('Penny', 70, -322, 128, BLUE, style='Italic', align='left')


@asset('HC-VFX-992', 'A page that somebody writes on', era='WW3', basis='made for this film', at=(0, 0), z=90, dur=14.)
@closer
def page(g, dur=14., title='', lines=(), starts=(), paid=None, size=78, foot=None):
    """lines appear at starts (seconds). paid: seconds at which every line gets its tick. foot: (text, second), written by another hand."""
    _desk(g)
    t = g.t
    with g.at(960, 560, rot=.7):
        g.rect(-700, -510, 1400, 1080, shade(PAPER, -.12), width=4)
        g.rect(-714, -520, 1400, 1080, PAPER, width=5, shade_k=.05)
        for i in range(8):
            g.line([(-680, -290 + i * 104), (650, -290 + i * 104)], 2.6, '#9fb0b8', .75)
        g.line([(-560, -516), (-560, 556)], 3, '#c0705e', .6)
        if title:
            g.text(title, 40, -400, 96, '#2f2a2c', align='center')
        for i, (q, a) in enumerate(zip(lines, starts)):
            _write(g, q, -520, -300 + i * 104, size, t - a)
            if paid is not None and t > paid + i * .35:
                k = ramp(t, paid + i * .35, paid + .3 + i * .35)
                g.line([(-660, -326 + i * 104), (-636, -302 + i * 104), (-636 + 46 * k, -302 + i * 104 - 62 * k)], 13, '#3f8a5a')
        if foot:
            _write(g, foot[0], -520, -300 + 104 * (len(lines) + 1), size, t - foot[1], c='#7a3f6a')


@asset('HC-VFX-993', "Tally's notebook: open doors", era='WW3', basis='made for this film: one bar for every count', at=(0, 0), z=90, dur=8.)
@closer
def doors(g, dur=8., counts=(11, 4), t0=.5):
    _desk(g, '#5a4a3a')
    with g.at(960, 560, rot=-1.4):
        g.rect(-640, -480, 1280, 960, '#fbf8ec', width=5, shade_k=.05)
        for i in range(24):
            g.line([(-620 + i * 54, -470), (-620 + i * 54, 470)], 1.6, '#a8c4d0', .6)
        for i in range(18):
            g.line([(-630, -460 + i * 54), (630, -460 + i * 54)], 1.6, '#a8c4d0', .6)
        g.text('OPEN DOORS', 0, -350, 92, '#c0503e', align='center')
        n = len(counts)
        w = min(190., 1000 / n * .62)
        for i, c in enumerate(counts):
            x = 0 if n == 1 else -430 + 860 * i / (n - 1)
            last = i == n - 1
            k = ramp(g.t, t0, t0 + 1.1) if last else 1.
            h = 560 * c / 62 * k
            g.rect(x - w / 2, 390 - h, w, h, '#efb93c' if last else '#8fb0c0', width=5, shade_k=.1)
            if k > .6:
                g.text(str(c), x, 390 - h - 24, 92 if last else 70, INK, align='center')
        g.line([(-570, 392), (570, 392)], 7, INK)


@asset('HC-VFX-994', 'The first promise turns into a pair of shoes', era='WW3', basis='HC-VFX-065 with English lines, on a desk', at=(0, 0), z=90, dur=9.)
def shoes(g, dur=9.):
    _desk(g)
    with g.at(960, 1010, scale=1.42):
        get('HC-VFX-065')(g, loi=('One pair of shoes,', 'for a child who walks', 'to school in wet feet.'))


@asset('HC-VFX-995', 'Water up to the waist', era='WW3', basis='made for this film: the near water, in front of the swimmers', at=(0, 0), z=60, dur=20.)
def waist(g, dur=20., y=790, dem=False):
    a, b = ('#5fb4c4', '#2f7f9a')
    p = [(-600 + i * 60, y + 7 * math.sin(i * .9 + g.t * 1.4) + 4 * math.sin(i * 1.7 - g.t)) for i in range(54)]
    g.poly(p + [(2640, 1500), (-600, 1500)], b, outline=False, alpha=.90, shade_k=.25, smooth=False)
    g.line(p, 8, '#e4f6f4', .9)
    r = g.rng('glints')
    for i in range(60):
        x, q = r.uniform(-500, 2400), r.uniform(y + 26, 1190)
        w = r.uniform(30, 90)
        g.line([(x + 14 * math.sin(g.t + i), q), (x + w + 14 * math.sin(g.t + i), q)], 4, a, .55)


# ================================================================ places
@asset('HC-BG-991', 'End of the pier at night, with the ferry waiting', era='WW3', basis='invented harbour; the ferry of HC-PRP-123 at its real size', look='trung_tinh')
def pier(b, dem=True):
    b.floor = 896
    for k, x in dict(left=560, mid=940, edge=1290).items():
        b.mark(k, x)
    T = ['#101c4a', '#27407e', '#5a6ea6'] if dem else ['#4f9ac4', '#a9d6e0', '#f3ead0']

    def far(g):
        nen_troi(g, T, [0, .6, 1], -300, 640)
        if dem:
            stars(g, -480, 2400, -260, 470, 110, 'pier stars')
            g.glow(420, 180, 260, '#fff6d8', .55)
            g.ellipse(420, 180, 52, 52, '#fdf3d2', outline=False)
        mat_nuoc(g, 640, 1200, ['#4a66a4', '#22397a', '#14265a'] if dem else ['#cfeef0', '#4fa5c0', '#2f7fa0'], 'pier sea', n=90, a=.35)
        g.poly([(-500, 646), (-300, 560), (-60, 590), (160, 640), (160, 660), (-500, 660)], '#1c2c58' if dem else '#7a9a8c', outline=False, shade_k=0, smooth=True)
        if dem:
            r = g.rng('town lights')
            for _ in range(26):
                x = r.uniform(-480, 40)
                g.rect(x, 640 - r.uniform(8, 60) * (1 - abs(x + 250) / 420), 7, 8, '#ffd88a', outline=False)
            for i in range(8):
                g.line([(400 - 10 * i, 680 + i * 34), (450 + 9 * i, 680 + i * 34)], 5, '#f3e6b8', .35)

    def boat(g):
        with g.at(1840, 880 + 4 * math.sin(g.t * .9), scale=1.75):
            get('HC-PRP-123')(g, cau=(1., 0.), khach=0, khoi=.7, den_=1., nuoc=False)
        g.glow(1700, 640, 420, '#ffd88a', .30)

    def deck(g):
        c = '#5a5066' if dem else '#a8845a'
        for x in (-300, 60, 420, 780, 1140):
            g.rect(x, 900, 34, 300, shade(c, -.35), width=4)
        g.rect(-600, 868, 1910, 86, c, width=5, shade_k=.22)
        for i in range(32):
            g.line([(-590 + i * 60, 870), (-600 + i * 60, 918)], 3, shade(c, -.4), .8)
        g.line([(-600, 920), (1310, 920)], 4, shade(c, -.45))
        for x in (300, 1240):
            g.rect(x - 15, 800, 30, 80, shade(c, -.2), width=5, r=4)
            g.rect(x - 22, 792, 44, 16, shade(c, .1), width=4, r=5)
        g.curve([(300, 812), (770, 858), (1240, 812)], 11, INK)
        g.curve([(300, 812), (770, 858), (1240, 812)], 6, '#c9a062')
        g.line([(760, 868), (760, 500)], 16, INK)
        g.line([(760, 868), (760, 500)], 9, shade(c, -.1))
        g.rect(736, 470, 48, 54, '#ffe2a0' if dem else '#e9efe8', width=5, r=5)
        if dem:
            g.glow(760, 500, 420, '#ffd88a', .55)

    b.layer(.12, far)
    b.layer(.7, boat, live=True)
    b.layer(1., deck, live=True)


@asset('HC-BG-992', 'Shallow water beside the harbour wall', era='WW3', basis='invented harbour in summer; the near water is HC-VFX-995', look='trung_tinh')
def shallows(b):
    b.floor = 896
    for k, x in dict(left=560, mid=940, right=1380).items():
        b.mark(k, x)

    def far(g):
        nen_troi(g, ['#3f98c8', '#9ed4e0', '#f6efd6'], [0, .65, 1], -300, 560)
        for i in range(4):
            may_mem(g, 160 + i * 460, 90 + (i % 2) * 110, 620, 90, '#ffffff', .8, 1.2, 4., (i * 70, i * 40))
        mat_nuoc(g, 560, 1200, ['#d4f0ee', '#5fb4c4', '#2f7f9a'], 'shallows', n=110, a=.4)
        g.poly([(-500, 566), (-200, 470), (140, 500), (420, 566)], '#7f9f8a', outline=False, shade_k=.1, smooth=True)

    def wall(g):
        g.poly([(1330, 720), (2440, 600), (2440, 960), (1330, 860)], '#b9ab94', width=5, shade_k=.25)
        r = g.rng('blocks')
        for j in range(4):
            for i in range(9):
                x = 1350 + i * 124 + (j % 2) * 52
                y = 742 - (x - 1330) * .108 + j * 44
                g.rect(x, y, 112, 38, shade('#c8bba4', r.uniform(-.12, .06)), width=3, r=4, shade_k=.1)
        g.poly([(1310, 716), (2440, 592), (2440, 620), (1310, 744)], '#dccfb8', width=4)
        for i in range(6):
            x = 1420 + i * 150
            y = 706 - (x - 1310) * .110
            g.line([(x, y), (x, y - 60)], 12, INK)
            g.line([(x, y), (x, y - 60)], 6, '#8a6a4a')

    b.layer(.12, far)
    b.layer(.8, wall)


@asset('HC-BG-993', 'On the roof of the school', era='WW3', basis='invented harbour from above: tiles, a chimney, the sea', look='trung_tinh')
def roof(b, holes=3):
    b.floor = 896
    for k, x in dict(left=560, mid=940, right=1300).items():
        b.mark(k, x)

    def far(g):
        nen_troi(g, ['#4a9cc8', '#a9d8e2', '#f6ecd2'], [0, .6, 1], -300, 600)
        for i in range(4):
            may_mem(g, 60 + i * 520, 120 + (i % 2) * 120, 640, 100, '#ffffff', .8, 1.2, 4., (i * 70, i * 40))
        mat_nuoc(g, 560, 800, ['#cfeef0', '#4fa5c0', '#3a8fae'], 'roof sea', n=70, a=.35)

    def town(g):
        r = g.rng('town roofs')
        for j in range(3):
            y = 700 + j * 62
            x = -480.
            while x < 2400:
                w = r.uniform(130, 210)
                c = r.choice(('#eee6d3', '#e6d0ac', '#e8c4b0', '#d3dcd6'))
                g.rect(x, y, w, 220, c, width=4, shade_k=.15)
                g.poly([(x - 10, y + 2), (x + 26, y - 44), (x + w - 26, y - 44), (x + w + 10, y + 2)], shade('#c0603f', r.uniform(-.12, .12)), width=4)
                for q in (.28, .68):
                    g.rect(x + w * q - 12, y + 24, 26, 34, '#4f6f7c', width=3)
                x += w * r.uniform(1.0, 1.25)

    def top(g):
        g.poly([(-600, 872), (2520, 872), (2520, 1300), (-600, 1300)], '#a9502f', width=6, shade_k=.1)
        r = g.rng('own tiles')
        for j in range(5):
            y = 872 + j * 66
            for i in range(44):
                x = -600 + i * 72 + (j % 2) * 36
                g.poly([(x, y), (x + 70, y), (x + 70, y + 46), (x + 35, y + 66), (x, y + 46)], shade('#c86a45', r.uniform(-.14, .10)), width=3.4, shade_k=.12)
        for k in range(holes):
            x = 1010 + k * 150
            g.poly([(x, 940), (x + 108, 940), (x + 100, 1004), (x + 8, 1004)], '#3a2620', width=4)
        g.rect(1560, 620, 150, 262, '#c79a7c', width=5, shade_k=.25)
        for j in range(6):
            for i in range(3):
                g.rect(1566 + i * 48 + (j % 2) * 10, 640 + j * 40, 42, 32, shade('#b8785a', r.uniform(-.1, .1)), width=2.6, shade_k=.1)
        g.rect(1542, 600, 186, 30, '#a87a5c', width=5, r=3)

    b.layer(.10, far)
    b.layer(.35, town)
    b.layer(1., top)


DOORS = ((40, '#4f8a8c', '#efe2c4'), (520, '#b5563f', '#d9e2dc'), (1000, '#5a7294', '#f0d9b8'), (1480, '#7a9a5c', '#ead0c0'), (1960, '#c08a3a', '#dfe4d4'), (-440, '#8a5a7a', '#efe2c4'))


@asset('HC-BG-994', 'Door Street: one house, one door, one window each', era='WW3', basis='invented harbour street, seen straight on', look='trung_tinh')
def street(b, dem=False, opened=.5, late=1.):
    """opened: 0 shut, 1 wide open. late: 0..1 of the windows that are lit at night."""
    b.floor = 896
    for k, x in dict(d1=175, d2=655, d3=1135, d4=1615).items():
        b.mark(k, x)

    def sky(g):
        nen_troi(g, ['#0f1a44', '#24397a', '#46589a'] if dem else ['#5aa4c8', '#a9d6e0', '#f0ead2'], [0, .6, 1], -300, 700)
        if dem:
            g.glow(1500, 60, 240, '#fff6d8', .5)
            g.ellipse(1500, 60, 40, 40, '#fdf3d2', outline=False)

    def row(g):
        r = g.rng('street')
        for i, (x, c, w) in enumerate(DOORS):
            wall = shade(w, -.52) if dem else w
            h = 700 + 60 * (i % 3)
            g.rect(x - 60, 880 - h, 470, h, wall, width=5, shade_k=.16)
            g.poly([(x - 84, 884 - h), (x - 20, 800 - h), (x + 370, 800 - h), (x + 434, 884 - h)], '#5a3a44' if dem else '#c0603f', width=5)
            lit = dem and (i * .37) % 1 < late
            for wx, wy in ((x + 20, 880 - h + 70), (x + 250, 880 - h + 70)):                      # upstairs
                g.rect(wx, wy, 90, 120, '#ffdf9a' if (dem and i % 2) else '#2f4560' if dem else '#8fb4c0', width=5)
                g.line([(wx + 45, wy), (wx + 45, wy + 120)], 4, INK)
                g.line([(wx, wy + 60), (wx + 90, wy + 60)], 4, INK)
            wx, wy = x + 232, 560                                                                 # the shop window
            g.rect(wx, wy, 140, 150, '#ffe2a0' if lit else '#263a5a' if dem else '#9cc0c8', width=6)
            g.line([(wx + 70, wy), (wx + 70, wy + 150)], 5, INK)
            if lit:
                g.glow(wx + 70, wy + 75, 260, '#ffd88a', .5)
            g.rect(wx - 14, wy + 150, 168, 16, shade(c, -.2 if not dem else -.45), width=4)
            g.rect(x + 50, 500, 170, 390, '#efe6d2' if not dem else '#6a6a86', width=5, r=4)          # door frame, floor inside
            g.rect(x + 64, 514, 142, 374, '#ffdf9a' if lit else '#1c2238' if dem else '#5a4636', width=4)
            if lit:
                g.glow(x + 135, 720, 300, '#ffd88a', .45)
            k = opened
            dw = 142 * (1 - .82 * k)
            dc = shade(c, -.42) if dem else c
            g.poly([(x + 64, 514), (x + 64 + dw, 514 + 22 * k), (x + 64 + dw, 888 + 16 * k), (x + 64, 888)], dc, width=5, shade_k=.15)
            if dw > 40:
                for q in (.1, .55):
                    g.rect(x + 64 + dw * .16, 514 + 374 * q, dw * .66, 374 * .32, shade(dc, .10), width=3, shade_k=.1)
                g.ellipse(x + 64 + dw * .88, 716, 7, 7, '#e8c25a', width=3)
            g.rect(x + 40, 884, 190, 18, '#b9ab94' if not dem else '#4a4f70', width=4)
            if i % 2 == 0:
                for q in range(5):
                    g.ellipse(wx + 14 + q * 28, wy + 138, 15, 14, '#5a9a5c' if not dem else '#2f5a50', width=3)
                    g.ellipse(wx + 14 + q * 28, wy + 124, 7, 7, r.choice(('#e0604a', '#f0c23a', '#e88ab0')), width=2)

    def ground(g):
        c = '#cdbfa6' if not dem else '#3c4670'
        g.rect(-600, 896, 3200, 320, c, outline=False, shade_k=.2)
        r = g.rng('cobbles')
        for j in range(5):
            for i in range(40):
                x = -600 + i * 80 + (j % 2) * 40
                g.rect(x, 902 + j * 52, 74, 46, shade(c, r.uniform(-.08, .08)), width=2.4, r=10, shade_k=.06)
        g.line([(-600, 896), (2600, 896)], 5, INK, .8)

    b.layer(.10, sky)
    b.layer(1., row)
    b.layer(1., ground)


# ================================================================ sounds of its own
@shot('HC-SFX-991', 'Ferry horn from the open sea', 'WW3', -26., 'two low reed notes, made for this film')
def horn(rng):
    n = secs(3.2)
    t = np.arange(n) / dsp.SR
    out = np.zeros(n)
    for f0, a in ((138., 1.), (174., .7)):
        ph = TAU * np.cumsum(f0 * (1 + .002 * dsp.wander(rng, n, 5))) / dsp.SR
        out += a * sum(np.sin(k * ph) / k ** 1.15 for k in range(1, 9))
    out = dsp.lp(out / 3, 1600) * np.interp(t, [0, .25, 2.3, 3.2], [0, 1, .9, 0])
    return dsp.space(out, 'outdoor', -7)


@shot('HC-SFX-992', 'A box of chalk falls down stone steps', 'WW3', -27., 'small dry knocks, made for this film')
def chalks(rng):
    out = np.zeros(secs(2.2))
    for i in range(26):
        at = .05 + 1.7 * (i / 26) ** 1.5 + rng.uniform(0, .05)
        f = rng.uniform(1500, 3400)
        dsp.add(out, rng.uniform(.25, 1.) * (1 - i / 34) * modal(rng, secs(.12), np.array([f, f * 1.9, f * 2.7]), [.035, .02, .012], [1, .5, .3]), secs(at))
    return dsp.space(out, 'yard', -16)


# ================================================================ the film
TOWN, TALLY, KID = 'HC-CHR-151', 'HC-CHR-151', 'HC-CHR-149'
MARSH, MARSH2, PENNY, PENNYCASE, PENNY2, TALLY2, MAYOR0 = 'HC-CHR-919', 'HC-CHR-918', 'HC-CHR-915', 'HC-CHR-152', 'HC-CHR-916', 'HC-CHR-917', 'HC-CHR-991'
V = dict(MARSH='EN-31', PENNY='EN-05', DOT='EN-18', GRUBB='EN-16', TALLY='EN-29', MAYOR='EN-07', EGGS='EN-26', TALLY2='EN-04')
KIND = dict(DOT=0, GRUBB=1, MAYOR=2, PILOT=3, BAKER=4, TALLY=6, NET=7, MIDWIFE=8, KEEPER=9, HOBB=10, MECH=11, BLIND=12, EGGS=13)
SEA, BIRDS, WIND, STEPS, PEN, PAGE, CHALK = 'HC-SFX-110', 'HC-SFX-111', 'HC-SFX-002', 'HC-SFX-039', 'HC-SFX-004', 'HC-SFX-124', 'HC-SFX-144'
WALTZ, LINK, YEARS, LIGHT, EMPTY, HOLD, NAMES, BED = 'HC-MUS-060', 'HC-MUS-078', 'HC-MUS-079', 'HC-MUS-068', 'HC-MUS-069', 'HC-MUS-067', 'HC-MUS-080', 'HC-MUS-066'
TENSE = 'HC-MUS-076'
HIDE, SQUAT, WALK, SLOW = 'HC-MOT-991', 'HC-MOT-007', 'HC-MOT-017', 'HC-MOT-018'
FULL = dict(on=None, at=(960, 540, 1.))


def folk(s, *who, base='HC-MOT-010', dy=0):
    """People of Reed Harbour: (key, x, face)."""
    q = getattr(s, 'q', {})
    for i, (k, x, f) in enumerate(who):
        s.who(k, TOWN, x, f, base, V.get(k), y=896 + dy + (4 if k in V else -6), z=0 if k in V else -10 - i)
        q[k] = KIND[k]
    s.q = q
    return s


def done(s):
    """Tell the engine which of the fourteen trades each key is."""
    s.d['shots'][0]['do'] = [_do((-1, k, 'set', {'kieu': str(v)})) for k, v in getattr(s, 'q', {}).items()] + s.d['shots'][0]['do']
    return s


def quay(id, title, gio='xam', look='trung_tinh', **o):
    return Sc(id, title, 'HC-BG-119', look, 'outdoor', bg_opts=dict(gio=gio, **o)).amb(SEA, -5)


def school(id, title, look='trung_tinh', **o):
    return Sc(id, title, 'HC-BG-120', look, 'yard', bg_opts=o).amb(SEA, -13).amb('HC-SFX-112', -9)


def insert(s, i, code, last=False, **o):
    s.vfx(code, 0, 0, z=90, screen=True, t0=f'S{i}', **({} if last else dict(t1=f'S{i + 1}')), **o)


def all_(s, at, what, v, *keys):
    return [(at + .12 * i, k, what, v) for i, k in enumerate(keys)]


def s1():
    s = school('S1', 'The kindness of Mr. Penny', bao_gao=10, gio='sang')
    folk(s, ('DOT', 960, 1), ('GRUBB', 800, 1), ('NET', 660, 1), ('EGGS', 520, 1))
    s.who('MARSH', MARSH, 1290, -1, 'stand', V['MARSH'])
    s.music(WALTZ, -4, fade_in=1.5, fade_out=3.)
    s.tell('For nine months, no ship came to Reed Harbour. The town was kept alive by the kindness of a man called Mr. Penny.', 'WS', at=(960, 560, 1.08), do=[(1.4, 'DOT', 'gesture', 'HC-MOT-029'), (4.2, 'GRUBB', 'gesture', 'HC-MOT-044')], cam=PUSH)
    s.tell('There was only one thing wrong with Mr. Penny.', 'MS', on='MARSH', do=[(0, 'MARSH', 'look', (1090, 600)), (2., 'MARSH', 'look', (900, 980))], post=.4)
    s.talk(('MARSH', 'I made him up.', dict(emo='worried', frame='CU', wait=.7, post=1.5, tone='quiet')), wide=None)
    return done(s)


def s2():
    s = Sc('S2', 'Then he got off the ferry', 'HC-BG-991', 'trung_tinh', 'outdoor', bg_opts=dict(dem=False)).amb(SEA, -4).amb(BIRDS, -8)
    s.who('PENNY', PENNYCASE, 1230, -1, 'stand')
    s.tell('And then, one afternoon in spring, he got off the ferry.', 'WS', at=(960, 540, 1.04), do=[(.6, 'PENNY', 'move', 700, dict(dur=7., gait=SLOW)), (0, 'PENNY', 'emo', 'HC-MOT-056')], sfx=[(0, 'HC-SFX-991', -6), (.8, 'HC-SFX-038', -8, 0, 6.)], wait=1.6, post=4.8)
    s.card("Mr. Penny's Book", 'an entirely fictional story', 'S0+5.4', 'E-.3', y=300)
    return s.cut('page')


def s3():
    s = quay('S3', 'Two fish', mo='khe')
    folk(s, ('DOT', 860, 1), ('GRUBB', 1130, -1), ('TALLY', 1330, -1), ('NET', 420, 1))
    s.tell('Reed Harbour stood on an island, between two countries that had stopped talking and started shooting. In the second month, the money stopped working.', 'WS', at=(960, 520, 1.04), do=[(0, 'TALLY', 'look', (700, 500))])
    s.talk(('DOT', "I'll take money to wrap the fish in. I won't take it for the fish!", dict(emo='angry', to='GRUBB', act='shake_head')), ('GRUBB', 'Yesterday you gave me one for a pair of soles!', dict(emo='angry', to='DOT', act='point', frame='MCU')), ('DOT', 'Yesterday I had two!', dict(emo='firm', to='GRUBB', frame='CU')), wide='MS')
    s.tell('Tally was nine. He liked numbers, because they never shouted.', 'MS', on='TALLY', do=[(.3, 'TALLY', 'gesture', 'HC-MOT-031')])
    insert(s, 5, 'HC-VFX-993', last=True, counts=(11, 4))
    s.shot('WS', **FULL, lines=[('TALLY', 'Yesterday, eleven doors were open. Today it was four.', dict(wait=.5, space='room'))], sfx=[(.2, 'HC-SFX-145', -5)], post=.9)
    s.music(WALTZ, -8, t0='S4', fade_in=1., fade_out=1.5)
    return done(s)


def s4():
    s = Sc('S4', 'A very hard sum', 'HC-BG-096', 'trung_tinh', 'hall', bg_opts=dict(lua=False, ghe_trong=1)).amb('HC-SFX-179', -4)
    s.who('MARSH', MARSH, 620, 1, 'stand', V['MARSH'])
    folk(s, ('TALLY', 900, -1), base='HC-MOT-006', dy=-14)
    for k, x, n in (('K1', 1110, 2), ('K2', 1330, 12), ('K3', 1500, 5)):
        s.who(k, KID, x, -1, 'HC-MOT-006' if k != 'K2' else 'HC-MOT-012', y=886, z=-4)
        s.q[k] = n
    for x in (900, 1110, 1330, 1500):
        s.prop('HC-PRP-006', x, 890, z=-8)
    s.talk(('MARSH', 'Eight sweets. Four children. How many does each of them get?', dict(emo='calm', to='TALLY')), ('TALLY', "That depends. Who's holding the sweets?", dict(emo='doubt', to='MARSH', frame='MCU')), ('MARSH', 'Somebody kind is holding the sweets.', dict(emo='smile', to='TALLY', frame='MCU')), ('TALLY', "Then it's a very hard sum, Miss.", dict(emo='calm', to='MARSH', frame='CU', post=.8)), wide='MS')
    s.tell("In the back row, a girl had fallen asleep. It was ten in the morning. Children who've had breakfast don't fall asleep at ten.", 'MS', on='K2', do=[(0, 'K1', 'look', 'K2')], post=.6)
    s.tell('Every house had a bit of food hidden. And every house knew that the others had, too.', 'CU', on='MARSH', do=[(0, 'MARSH', 'emo', 'HC-MOT-056'), (0, 'MARSH', 'look', 'K2'), (3.4, 'MARSH', 'emo', 'HC-MOT-061')], post=.7)
    return done(s).cut('lights')


def s5():
    s = Sc('S5', 'One word in the corner', 'HC-BG-102', 'ww1_van_phong', 'hut', bg_opts=dict(gio='dem', den=True)).amb('HC-SFX-027', -3)
    s.who('MARSH', MARSH, 860, 1, 'stand', V['MARSH'], hold={'n': 'HC-PRP-995'})
    s.tell("There was rice in Reed Harbour. What had run out was trust. And you can't grow that by Friday.", 'WS', at=(960, 560, 1.1), do=[(0, 'MARSH', 'look', (930, 700))])
    s.tell('In the school cellar, Miss Marsh found an old harbour ledger. The first page had been torn out.', 'MS', on='MARSH', do=[(.4, 'MARSH', 'gesture', 'HC-MOT-034'), (2.8, 'MARSH', 'emo', 'HC-MOT-061')], sfx=[(.8, PAGE, -4)])
    insert(s, 2, 'HC-VFX-991')
    s.shot('WS', **FULL, lines=[('KE', 'Only one corner was left. There was one word on it.', dict(wait=.7))], sfx=[(.1, PAGE, -4)], post=1.)
    s.talk(('MARSH', 'Mr. Penny. ... Mr. Penny lends. ... Kind Mr. Penny lends.', dict(emo='doubt', frame='MCU', say='Mr. Penny. . . . Mr. Penny lends. . . . Kind Mr. Penny lends.', post=.6)), ('MARSH', 'No. Let them find out about the kind part by themselves.', dict(emo='smile', frame='CU', post=1.)), wide=None)
    s.music(LINK, -5, t0='S2', fade_in=1., fade_out=2.)
    return s.cut('page')


def s6():
    s = school('S6', 'A private person', bao_gao=10, gio='sang')
    folk(s, ('GRUBB', 860, 1), ('DOT', 700, 1), ('TALLY', 560, 1), ('NET', 420, 1), ('EGGS', 290, 1))
    s.who('MARSH', MARSH, 1270, -1, 'stand', V['MARSH'])
    s.tell('Ten bags of rice. A pencil on a string. And the whole town, looking at them the way that mice look at cheese.', 'WS', at=(960, 560, 1.08))
    s.talk(('MARSH', "Mr. Penny has asked me to look after his book. Take a bag. Write down what you'll pay him with.", dict(emo='calm', to='GRUBB', frame='MS')), ('GRUBB', "Penny? What Penny? There's no Penny in this town!", dict(emo='doubt', to='MARSH', frame='MCU')), ('MARSH', "He's... a private person.", dict(emo='worried', to='GRUBB', frame='CU', wait=.7, do=[(0, 'MARSH', 'base', HIDE)])),
           ('DOT', 'Private? And he gives rice away? The poor man must be very ill.', dict(emo='worried', to='GRUBB', frame='MCU')), ('TALLY', 'Miss? Why have you got your hands behind your back?', dict(emo='doubt', to='MARSH', frame='MCU')), ('MARSH', "They're cold.", dict(emo='fading_smile', to='TALLY', frame='MS', wait=.8, post=1.1)), wide=None)
    s.music(LIGHT, -6, t0='S2', fade_in=1., fade_out=2.)
    return done(s)


def s7():
    s = school('S7', 'Write it small', look='ww1_binh_minh', bao_gao=10, gio='chieu')
    folk(s, ('GRUBB', 830, 1))
    s.who('MARSH', MARSH, 1290, -1, 'stand', V['MARSH'], hidden=True)
    s.tell('By evening, nobody had taken one. Then the grumpiest man in the harbour came back alone.', 'WS', at=(960, 560, 1.1), do=[(0, 'GRUBB', 'face', -1), (0, 'GRUBB', 'look', (300, 560)), (2.6, 'GRUBB', 'face', 1), (3., 'GRUBB', 'move', 1010, dict(dur=1.8, gait='HC-MOT-023'))])
    s.talk(('GRUBB', 'I can pay with anything?', dict(emo='doubt', to='MARSH', do=[(-.1, 'MARSH', 'show', None)])), ('MARSH', 'With anything.', dict(emo='tender', to='GRUBB', frame='MCU')), ('GRUBB', "Then write. One pair of shoes. For a child who walks to school in wet feet. And don't put my name.", dict(emo='firm', to='MARSH', frame='MCU')),
           ('MARSH', 'Without a name, how will Mr. Penny know who to ask?', dict(emo='smile', to='GRUBB', frame='CU')), ('GRUBB', 'Then write it small.', dict(emo='worried', to='MARSH', frame='CU', wait=1.1, post=.7)), wide='MS')
    insert(s, 6, 'HC-VFX-994', last=True)
    s.shot('WS', **FULL, dur=9., sfx=[(.4, PEN, -3), (5.2, 'HC-SFX-038', -10, .1, 3.4)])
    s.music(WALTZ, -4, t0='S5', fade_in=2., fade_out=2.)
    return done(s).cut('chalk')


def s8():
    s = Sc('S8', 'Promises for money', 'HC-BG-994', 'trung_tinh', 'yard', bg_opts=dict(opened=.6)).amb('HC-SFX-031', -8).amb('HC-SFX-112', -6)
    folk(s, ('DOT', 800, 1), ('EGGS', 420, 1), ('NET', 560, -1), ('MAYOR', 1190, -1), ('HOBB', 1440, -1), ('BAKER', 1620, -1))
    s.music(WALTZ, -2, fade_in=1., fade_out=2.)
    s.tell('After that, promises were as good as money. An afternoon of mending nets bought two eggs. Three bedtime stories bought a load of firewood.', 'WS', at=(960, 560, 1.06), do=[(1.4, 'EGGS', 'gesture', 'HC-MOT-028'), (2., 'NET', 'gesture', 'HC-MOT-029'), (4.6, 'HOBB', 'gesture', 'HC-MOT-028')])
    s.talk(('DOT', "Has anybody got three bedtime stories to spare? My boy's heard all of mine!", dict(emo='worried', frame='MS', on='DOT')), ('MAYOR', 'Madam, I have a speech!', dict(emo='smile', to='DOT', frame='MCU', act='take')), ('DOT', "Even better! He'll be asleep in no time!", dict(emo='smile', to='MAYOR', frame='MCU')), wide=None)
    insert(s, 4, 'HC-VFX-993', last=True, counts=(11, 4, 17))
    s.shot('WS', **FULL, lines=[('TALLY', 'Seventeen doors.', dict(wait=1., space='room'))], sfx=[(.2, 'HC-SFX-145', -5)], post=.9)
    return done(s)


def s9():
    s = Sc('S9', 'The jar', 'HC-BG-031', 'ww1_van_phong', 'room', bg_opts=dict(hoc=False)).amb('HC-SFX-131', -8).amb(SEA, -16)
    s.who('MARSH', MARSH, 860, 1, 'stand', V['MARSH'])
    s.prop('HC-PRP-998', 1040, 896, z=6, full=0.)
    s.tell("Mr. Penny's rice came out of a jar in Miss Marsh's kitchen. On the thirteenth night, she put her hand in and touched the bottom.", 'MS', at=(960, 720, 1.7), do=[(0, 'MARSH', 'look', (1040, 760)), (2.6, 'MARSH', 'base', SQUAT), (5., 'MARSH', 'emo', 'HC-MOT-054')], sfx=[(5.2, 'HC-SFX-118', -14, 0, 1.4)], post=.6)
    s.tell('So Mr. Penny was finished. She put on her coat, and went to take down the book.', 'CU', on='MARSH', do=[(0, 'MARSH', 'base', 'HC-MOT-010')], post=.6)
    s.music(EMPTY, -5, t0='S0+4', fade_in=1.5, fade_out=2.)
    return s.cut('lights')


def s10():
    s = school('S10', 'Twenty bags', bao_gao=20, gio='dem', cua='dong')
    s.who('MARSH', MARSH, 560, 1, 'stand', V['MARSH'])
    s.tell('She had put out ten bags. There were twenty.', 'WS', at=(960, 560, 1.1), do=[(0, 'MARSH', 'move', 850, dict(dur=2.6, gait=WALK)), (2.8, 'MARSH', 'emo', 'HC-MOT-059')], sfx=[(.1, STEPS, -6, 0, 2.6)], wait=2.6, post=.7)
    s.tell('Every one of them had a piece of paper on it.', 'MS', on='MARSH', do=[(.2, 'MARSH', 'look', (1000, 860)), (.8, 'MARSH', 'gesture', 'HC-MOT-036')])
    s.talk(('MARSH', 'From Mr. Penny. ... From Mr. Penny. ... From Mr. Penny.', dict(emo='tears', frame='CU', tone='quiet', say='From Mr. Penny. . . . From Mr. Penny. . . . From Mr. Penny.', post=1.2)), ('MARSH', "You're getting rich, Mr. Penny.", dict(emo='smile', frame='MCU', post=1.5)), wide=None)
    s.music(NAMES, -4, t0='S1', fade_in=2., fade_out=3.)
    return s


def s11():
    s = school('S11', 'Tall and short', bao_gao=14, gio='sang')
    folk(s, ('MAYOR', 700, 1), ('DOT', 860, 1), ('GRUBB', 1020, 1), ('TALLY', 1190, 1))
    s.who('MARSH', MARSH, 1370, -1, 'stand', V['MARSH'])
    s.prop('HC-PRP-991', 1640, 872, z=-6, scale=.85)
    s.tell('Then people started to remember him.', 'WS', at=(1040, 560, 1.12))
    s.talk(('MAYOR', 'He held me on his knee when I was a baby.', dict(emo='tender', to='DOT', frame='MCU')), ('DOT', 'He used to buy fish from my mother. Never once waited for his change!', dict(emo='smile', to='MAYOR', frame='MCU')), ('GRUBB', 'Size nine. Narrow foot.', dict(emo='firm', to='DOT', frame='CU', wait=.6)), wide=None)
    s.shot('MS', on=None, at=(1580, 690, 1.9), dur=2.6, sfx=[(.2, CHALK, -10)])
    s.talk(('TALLY', 'Miss? How can Mr. Penny be tall and short?', dict(emo='doubt', to='MARSH', frame='MCU')), ('MARSH', "It depends. On whether he's... sitting down.", dict(emo='fading_smile', to='TALLY', frame='MS', wait=.7, post=1., do=[(0, 'MARSH', 'base', HIDE)])), wide=None)
    s.music(LIGHT, -6, fade_in=1., fade_out=2.)
    return done(s)


def s12():
    s = Sc('S12', 'Who will pay?', 'HC-BG-011', 'ww1_nha_may', 'hall', bg_opts=dict(hang=5)).amb(WIND, -8)
    folk(s, ('DOT', 700, 1), ('GRUBB', 540, 1), ('NET', 390, 1), ('MIDWIFE', 250, 1), ('HOBB', 1230, -1), ('TALLY', 1010, -1))
    s.who('MARSH', MARSH, 880, -1, 'stand', V['MARSH'], hidden=True)
    s.tell("In the winter, Tally found a sum that didn't come out. Hobb the carpenter had borrowed eleven bags of rice. He hadn't eaten them. He was hoarding them.", 'WS', at=(900, 560, 1.12), do=[(0, 'HOBB', 'emo', 'HC-MOT-056'), (0, 'HOBB', 'look', (1200, 960))])
    s.talk(('DOT', 'Cross him out! If Mr. Penny knew about this, it would kill him!', dict(emo='angry', to='HOBB', act='point', frame='MS')), ('MARSH', "Mr. Penny says: if a man owes, let him pay. Who's going to pay, if you cross him out?", dict(emo='firm', to='DOT', frame='MCU', do=[(-.1, 'MARSH', 'show', None)])),
           ('TALLY', 'When did he say that, Miss?', dict(emo='doubt', to='MARSH', frame='MCU')), ('MARSH', '...Just now.', dict(emo='fading_smile', to='TALLY', frame='CU', say='Just now.', wait=1.2, post=.9, do=[(0, 'MARSH', 'face', 1), (0, 'MARSH', 'base', HIDE)])), wide=None)
    s.tell('Hobb paid. He carried water to old people for forty mornings. On the forty-first morning, he went out and did it again.', 'MS', on='HOBB', do=[(0, 'HOBB', 'emo', 'HC-MOT-054'), (.6, 'HOBB', 'face', 1), (1., 'HOBB', 'move', 1560, dict(dur=6., gait='HC-MOT-025'))], post=.7)
    s.music(BED, -6, t0='S5', fade_in=1., fade_out=2.)
    return done(s).cut('snow')


def s13():
    s = quay('S13', 'Not in the book', gio='dem', mo='mo')
    folk(s, ('GRUBB', 1040, -1), ('DOT', 1210, -1), ('NET', 870, -1), ('HOBB', 1370, -1), ('KEEPER', 1540, -1), ('BAKER', 1700, -1))
    s.who('BOY', KID, 700, 1, 'HC-MOT-010', y=906)
    s.q['BOY'] = 9
    s.prop('HC-PRP-997', 1230, 706, z=8, w=1080, sag=20., low=74.)
    s.vfx('HC-VFX-012', 500, 600, z=-70)
    s.vfx('HC-VFX-004', 0, 0, z=60, screen=True)
    s.amb('HC-SFX-105', -5).amb('HC-SFX-054', -6).amb(WIND, -1)
    pull = [(0, k, 'base', 'HC-MOT-011') for k in ('GRUBB', 'DOT', 'NET', 'HOBB', 'KEEPER', 'BAKER')]
    s.tell('In the seventh month, the war came close enough to hear. The sea threw broken boats at the houses. The lower street went under.', 'WS', at=(1000, 560, 1.08), do=pull + [(0, 'BOY', 'emo', 'HC-MOT-057')], sfx=[(.4, 'HC-SFX-106', -4), (4.4, 'HC-SFX-106', -7)])
    s.tell('The whole town stood on one rope. And nobody asked what anybody was going to pay.', 'FS', on=['NET', 'DOT'], post=.3)
    s.talk(('GRUBB', 'Hold on, boy! You weigh as much as a shark!', dict(emo='worried', to='BOY', frame='MS', act=None)), ('DOT', 'Put it in the book, Grubb! I owe you a son!', dict(emo='tears', to='GRUBB', frame='MCU')), ('GRUBB', "No. ... That one doesn't go in the book.", dict(emo='tender', to='DOT', frame='CU', say="No. . . . That one doesn't go in the book.", wait=.9, tone='quiet', post=2.)), wide=None)
    s.music(TENSE, -5, fade_in=1., fade_out=4., t1='S3')
    return done(s).cut('wave')


def s14():
    s = quay('S14', 'It is a boat', gio='nang', mo='khe')
    folk(s, ('DOT', 900, -1), ('MAYOR', 1110, -1), ('TALLY', 740, -1), ('GRUBB', 1270, -1), ('EGGS', 1430, -1), ('BAKER', 1570, -1))
    s.prop('HC-PRP-123', 250, 640, z=-60, scale=.55, khoi=.8)
    s.amb(BIRDS, -6)
    s.tell('One morning there was a dot on the sea. Nobody said it out loud, in case it turned round.', 'WS', at=(860, 540, 1.06), sfx=[(.3, 'HC-SFX-991', -8)], post=.6)
    s.tell('It was the ferry. Dot sat down among her own fish.', 'MS', on='DOT', do=[(.6, 'DOT', 'emo', 'HC-MOT-055'), (1.6, 'DOT', 'gesture', 'HC-MOT-208')], post=.7)
    s.talk(('MAYOR', "People of Reed Harbour! On this historic... On this... Oh, never mind! It's a boat!", dict(emo='tears', frame='MS', on='MAYOR', sfx=[('L0e', 'HC-SFX-151', -6, 0, 3.)], post=1.)), wide=None)
    insert(s, 3, 'HC-VFX-993', last=True, counts=(11, 4, 17, 62))
    s.shot('WS', **FULL, lines=[('TALLY', "Sixty-two doors. That's all of them.", dict(wait=1.4, space='room'))], sfx=[(.2, 'HC-SFX-145', -5)], post=1.)
    s.music(YEARS, -3, t0='S1', fade_in=1.5, fade_out=2.5)
    return done(s)


def s15():
    s = school('S15', 'The chair', look='ww1_binh_minh', bao_gao=0, gio='chieu', den=True)
    s.prop('HC-PRP-122', 840, 896, z=-6, den_=1.)
    folk(s, ('MAYOR', 1030, 1), ('NET', 660, 1), ('GRUBB', 520, 1), ('EGGS', 380, 1))
    s.who('MARSH', MARSH, 1290, -1, 'stand', V['MARSH'])
    s.tell('Peace came on a Tuesday. By Friday, the town had woven a chair out of fishing net. They were going to have a day to say thank you.', 'WS', at=(920, 560, 1.1), do=[(1., 'NET', 'gesture', 'HC-MOT-046')])
    s.talk(('MAYOR', "Miss Marsh, you're the only one who has ever seen him. You will invite Mr. Penny, won't you?", dict(emo='smile', to='MARSH')), ('MARSH', "I'm afraid that he's... very busy.", dict(emo='afraid', to='MAYOR', frame='CU', wait=.8, post=.9, do=[(0, 'MARSH', 'base', HIDE)])), wide='MS')
    return done(s)


def s16():
    s = Sc('S16', 'Telling the blackboard', 'HC-BG-096', 'ww1_van_phong', 'hall', bg_opts=dict(lua=True, ghe_trong=0, gio='toi')).amb('HC-SFX-020', -8)
    s.who('MARSH', MARSH, 420, -1, 'stand', V['MARSH'])
    s.shot('MS', on=None, at=(330, 640, 1.65), lines=[('MARSH', 'Ladies and gentlemen. Mr. Penny is not... Mr. Penny has never quite...', dict(wait=1.))], do=[(0, 'MARSH', 'emo', 'HC-MOT-056'), (0, 'MARSH', 'look', (90, 420))], post=1.)
    s.shot('MCU', on=None, at=(360, 560, 2.3), lines=[('MARSH', "Oh, for heaven's sake. I can't even tell the blackboard.", dict(wait=.5))], do=[(0, 'MARSH', 'emo', 'HC-MOT-060'), (.1, 'MARSH', 'gesture', 'HC-MOT-041')], post=1.)
    return s.cut('ripple')


def s17():
    s = quay('S17', 'Penny who?', gio='nang', mo='mo')
    s.prop('HC-PRP-145', 420, 896, z=-20, flip=True, ha=1., cao=150.)
    folk(s, ('DOT', 1020, -1), ('BAKER', 1460, 1), ('GRUBB', 1600, -1), ('EGGS', 1310, -1))
    s.who('PENNY', PENNYCASE, 560, 1, 'stand', V['PENNY'])
    s.amb(BIRDS, -6)
    s.tell('Two days before the party, the ferry put down one last passenger. He looked round the harbour like a man who is counting the ways out.', 'WS', at=(900, 560, 1.12), do=[(.6, 'PENNY', 'move', 770, dict(dur=3.2, gait=SLOW)), (4.2, 'PENNY', 'look', (1800, 500)), (5.2, 'PENNY', 'look', (300, 500)), (0, 'PENNY', 'emo', 'HC-MOT-056')], sfx=[(.6, 'HC-SFX-038', -8, -.2, 3.)])
    s.talk(('DOT', "Who are you looking for? Give me the name, I'll shout for you!", dict(emo='smile', to='PENNY')), ('PENNY', "The name? It's... Penny.", dict(emo='worried', to='DOT', frame='MCU', wait=.8)), ('DOT', 'Penny who?', dict(emo='surprised', to='PENNY', frame='CU', wait=.7)),
           ('PENNY', "The one from before. I've come because... there's a debt here.", dict(emo='sad', to='DOT', frame='CU', post=.7)), wide='MS')
    s.hush('CU', 'DOT', 1.6, emo='surprised')
    s.talk(('DOT', "MR. PENNY'S COME HOME!", dict(emo='smile', frame='MS', on='DOT', say="Mr. Penny's come home!", do=[(0, 'DOT', 'face', 1), (0, 'BAKER', 'face', -1)], sfx=[('L0e', 'HC-SFX-178', -5, .3, 2.6)], post=1.3)), wide=None)
    return done(s)


def s18():
    s = quay('S18', 'Have you eaten?', gio='nang', mo='mo', nguoi=True)
    folk(s, ('NET', 800, 1), ('HOBB', 930, 1), ('BAKER', 1060, -1), ('KEEPER', 700, 1), ('DOT', 1230, -1), ('MAYOR', 1400, -1), ('EGGS', 560, 1))
    s.who('PENNY', PENNYCASE, 940, 1, 'HC-MOT-009', V['PENNY'], y=640, z=-14)
    s.who('MARSH', MARSH, 1660, -1, 'stand', V['MARSH'])
    s.amb('HC-SFX-031', -5).music(WALTZ, 0, fade_in=.4, fade_out=2.)
    up = [(0, k, 'base', 'HC-MOT-148') for k in ('NET', 'HOBB', 'BAKER', 'KEEPER')]
    s.shot('WS', on=None, at=(1000, 520, 1.12), lines=[('PENNY', "I'll pay! I'll pay it all back! Don't hit me!", dict(wait=.6))], do=up + [(0, 'PENNY', 'emo', 'HC-MOT-057'), (0, 'PENNY', 'gesture', 'HC-MOT-048')], sfx=[(.1, 'HC-SFX-151', -6, 0, 4.)])
    s.talk(('DOT', 'Hit you? Have you eaten?', dict(emo='smile', to='PENNY', frame='MCU')), ('MAYOR', 'Do you remember holding me on your knee?', dict(emo='tender', to='PENNY', frame='MCU')), ('PENNY', '...Yes? Probably.', dict(emo='doubt', to='MAYOR', frame='CU', say='Yes? Probably.', wait=1.1, post=.8)), wide=None)
    s.tell('At the foot of the steps, Miss Marsh dropped a whole box of chalk.', 'MS', on='MARSH', do=[(0, 'MARSH', 'emo', 'HC-MOT-059'), (0, 'MARSH', 'look', 'PENNY')], sfx=[(.9, 'HC-SFX-992', 0)], post=1.2)
    return done(s)


def s19():
    s = Sc('S19', 'Two liars', 'HC-BG-096', 'ww1_van_phong', 'hall', bg_opts=dict(lua=True, ghe_trong=0, gio='toi')).amb('HC-SFX-020', -7).amb('HC-SFX-131', -10)
    s.prop('HC-PRP-992', 800, 896, z=-6).prop('HC-PRP-992', 1110, 896, z=-6, flip=True, c='#c0603f')
    s.who('MARSH', MARSH, 806, 1, SQUAT, V['MARSH']).who('PENNY', PENNY, 1104, -1, SQUAT, V['PENNY'])
    s.tell('That night they sat in the classroom, on chairs made for seven-year-olds.', 'WS', at=(960, 600, 1.2), post=.4)
    s.talk(('MARSH', 'Who are you?', dict(emo='firm', to='PENNY')), ('PENNY', "I'm Mr. Penny.", dict(emo='calm', to='MARSH', frame='MCU')), ('MARSH', "You can't be. Mr. Penny is...", dict(emo='firm', to='PENNY', frame='CU')), ('PENNY', 'Is what?', dict(emo='doubt', to='MARSH', frame='CU')),
           ('MARSH', "...A friend of mine. I know him very well. He's a decent man.", dict(emo='worried', to='PENNY', frame='MCU', say="A friend of mine. I know him very well. He's a decent man.", wait=1.1)), ('PENNY', "Ah. Then you're right. That isn't me.", dict(emo='fading_smile', to='MARSH', frame='CU', wait=.8, post=.9)), wide='MS')
    s.tell('She thought that he was a fraud. He thought that she was mad. They were both very polite about it.', 'WS', at=(960, 620, 1.35), post=.9)
    return s


def s20():
    s = school('S20', 'It is signed', bao_gao=0, so_dai=True, gio='sang')
    folk(s, ('TALLY', 930, 1), ('GRUBB', 740, 1), ('MAYOR', 580, 1))
    s.who('PENNY', PENNY, 1270, -1, 'stand', V['PENNY'])
    s.tell('To help people believe in him, Miss Marsh had let Mr. Penny make a few promises of his own.', 'WS', at=(960, 560, 1.12))
    insert(s, 1, 'HC-VFX-992', title='MR. PENNY WILL', lines=('mend the school roof', 'teach the children to swim', "listen to the Mayor's whole speech"), starts=(.4, 1.6, 3.0))
    s.shot('WS', **FULL, dur=5.6, sfx=[(.2, PEN, -3), (2.8, PEN, -4)])
    s.talk(('TALLY', "You promised to mend the roof after the peace. It's been peace for nine days.", dict(emo='firm', to='PENNY')), ('PENNY', 'I promised that?', dict(emo='surprised', to='TALLY', frame='MCU')), ('TALLY', "It's signed.", dict(emo='calm', to='PENNY', frame='CU')), ('PENNY', 'So it is. I have... beautiful handwriting.', dict(emo='doubt', to='TALLY', frame='CU', wait=.9, post=1.)), wide='MS', over=False)
    s.music(LIGHT, -6, fade_in=1., fade_out=2.)
    return done(s).cut('page')


def s21():
    s = Sc('S21', 'The paper side', 'HC-BG-993', 'trung_tinh', 'outdoor').amb(BIRDS, -7).amb(SEA, -10)
    s.who('PENNY', PENNY, 900, 1, 'kneel', V['PENNY'])
    folk(s, ('GRUBB', 1180, -1))
    s.prop('HC-PRP-999', 1010, 896, z=8, n=4)
    s.music(WALTZ, -4, fade_in=1., fade_out=2.)
    s.tell('He put the tiles on upside down. The first time it rained, it rained in arithmetic.', 'WS', at=(1000, 580, 1.12), do=[(.6, 'PENNY', 'gesture', 'HC-MOT-046'), (3.4, 'PENNY', 'gesture', 'HC-MOT-046')], sfx=[(.7, 'HC-SFX-162', -10), (3.5, 'HC-SFX-162', -10)])
    s.talk(('GRUBB', "You lent rice to a whole town, and you can't put on a tile?", dict(emo='angry', to='PENNY')), ('PENNY', 'I was more on the... paper side.', dict(emo='worried', to='GRUBB', frame='MCU')), wide='MS', over=False)
    s.tell('At noon, six houses sent up lunch. He wrapped what was left in a handkerchief, twice, like a man who has been hungry for a long time.', 'MS', on='PENNY', do=[(0, 'PENNY', 'emo', 'HC-MOT-054'), (1.4, 'PENNY', 'gesture', 'HC-MOT-035')])
    s.talk(('GRUBB', "Hold on tight. If you fall off, I won't know who to thank.", dict(emo='worried', to='PENNY', frame='MCU', wait=.7, post=.7)), wide=None, over=False)
    return done(s)


def s22():
    s = Sc('S22', 'Three points', 'HC-BG-992', 'trung_tinh', 'outdoor').amb('HC-SFX-110', -6).amb('HC-SFX-056', -9)
    folk(s, ('TALLY', 1130, -1), dy=20)
    s.who('PENNY', PENNY, 880, 1, 'stand', V['PENNY'], y=1000)
    for i, (k, x) in enumerate((('K1', 340), ('K2', 480), ('K3', 620), ('K4', 1300), ('K5', 1440))):
        s.who(k, KID, x, 1 if i < 3 else -1, 'HC-MOT-144', y=915, z=-8)
        s.q[k] = (2, 7, 11, 13, 19)[i]
    s.vfx('HC-VFX-995', 0, 0, z=40)
    s.tell("He couldn't swim, either. So he stood in the water with twelve children, and learned it one page ahead of them.", 'WS', at=(940, 560, 1.1), do=[(0, 'PENNY', 'emo', 'HC-MOT-057')])
    s.talk(('TALLY', 'Three points for swimming, Mr. Penny.', dict(emo='calm', to='PENNY', act='write')), ('PENNY', 'Out of what?', dict(emo='smile', to='TALLY', frame='MCU')), ('TALLY', 'A hundred. But yesterday it was two.', dict(emo='smile', to='PENNY', frame='MCU')), ('PENNY', "In twenty years, nobody's ever given me a better mark than the day before.", dict(emo='tender', to='TALLY', frame='CU', wait=.8, post=1.3)), wide='MS', over=False)
    s.music(BED, -5, fade_in=1., fade_out=2.)
    return done(s)


def s23():
    s = Sc('S23', 'Only getting some air', 'HC-BG-994', 'trung_tinh', 'yard', bg_opts=dict(dem=True, opened=.8, late=1.)).amb('HC-SFX-021', -8).amb(SEA, -10)
    folk(s, ('GRUBB', 330, -1), ('DOT', 840, -1), ('EGGS', 1330, -1))
    s.who('PENNY', PENNYCASE, -40, 1, 'stand', V['PENNY'])
    s.music(WALTZ, -6, fade_in=1.5, fade_out=2.)
    s.tell('And that was the trouble. He was starting to like it. So one night, he packed.', 'WS', at=(960, 560, 1.05), do=[(1., 'PENNY', 'move', 110, dict(dur=5., gait='HC-MOT-023'))], sfx=[(1., STEPS, -12, -.4, 5.)])
    s.talk(('GRUBB', "Off for a walk? Your shoes have got holes in. Take these. Don't thank me, I hate it.", dict(emo='firm', to='PENNY', act='give', frame='MS', do=[('L0e', 'PENNY', 'hold', {'n': ('HC-PRP-993', dict(n=1))}), ('L0e', 'PENNY', 'emo', 'HC-MOT-053')], post=.8)), wide=None)
    s.shot('WS', on=None, at=(960, 560, 1.05), dur=2.6, do=[(0, 'PENNY', 'move', 620, dict(dur=2.6, gait='HC-MOT-023'))], sfx=[(0, STEPS, -12, 0, 2.6)])
    s.talk(('DOT', 'Mr. Penny! At this hour? Here, take a cod!', dict(emo='smile', to='PENNY', act='give', frame='MS', do=[('L0e', 'PENNY', 'hold', {'n': ('HC-PRP-993', dict(n=2))})], post=.5)), ('PENNY', "I'm only... getting some air.", dict(emo='fading_smile', to='DOT', frame='MCU')), wide=None)
    s.shot('WS', on=None, at=(960, 560, 1.05), dur=2.6, do=[(0, 'PENNY', 'move', 1110, dict(dur=2.6, gait='HC-MOT-023'))], sfx=[(0, STEPS, -12, .2, 2.6)])
    s.talk(('EGGS', "Then you'll want a hat, dear. And six eggs. Wherever you're going, be back for breakfast!", dict(emo='tender', to='PENNY', act='give', frame='MS', do=[('L0e', 'PENNY', 'hold', {'n': ('HC-PRP-993', dict(n=4))}), ('L0e', 'PENNY', 'emo', 'HC-MOT-055')], post=1.2)), wide=None)
    return done(s).cut('ripple')


def s24():
    s = Sc('S24', 'The first page', 'HC-BG-991', 'trung_tinh', 'outdoor').amb(SEA, -4)
    s.who('PENNY', PENNYCASE, 1000, 1, 'stand', V['PENNY'], hold={'n': 'HC-PRP-993'}).who('MARSH', MARSH, 330, 1, 'stand', V['MARSH'], hold={'n': 'HC-PRP-995'})
    s.prop('HC-PRP-993', 1230, 884, z=-4, n=4, held=False, t0='S5')
    s.tell("When he reached the ferry, he was carrying a suitcase, a pair of shoes, a cod, six eggs and a woolly hat. He didn't have a hand left for the rail.", 'WS', at=(960, 540, 1.06), do=[(.3, 'PENNY', 'move', 1140, dict(dur=3., gait=SLOW)), (6., 'PENNY', 'gesture', 'HC-MOT-041')], post=.4)
    s.talk(('MARSH', 'Wait!', dict(emo='worried', frame='MS', on='MARSH', do=[(0, 'MARSH', 'move', 820, dict(dur=1.8, gait='HC-MOT-021')), (.6, 'PENNY', 'face', -1)], sfx=[(0, 'HC-SFX-038', -4, -.2, 1.8)], post=1.)), wide=None)
    s.talk(('MARSH', 'I made you up. There never was a Mr. Penny. I took the name out of an old book, because I thought that nobody would remember it.', dict(emo='tears', to='PENNY', frame='MCU')), ('PENNY', 'Nobody does.', dict(emo='sad', to='MARSH', frame='CU', wait=1., tone='quiet')), ('PENNY', 'I tore the page out.', dict(emo='sad', to='MARSH', frame='CU', wait=.9, tone='quiet', post=1.8)), wide=None)
    s.shot('MS', on=['MARSH', 'PENNY'], dur=3.2, do=[(0, 'PENNY', 'hold', {'n': 'HC-PRP-994'}), (.5, 'PENNY', 'gesture', 'HC-MOT-028'), (1.2, 'MARSH', 'emo', 'HC-MOT-059'), (1., 'MARSH', 'look', (960, 700))], sfx=[(.2, PAGE, -4)])
    insert(s, 6, 'HC-VFX-991', join=2.6)
    s.shot('WS', **FULL, dur=8., sfx=[(.4, PAGE, -6), (2.5, 'HC-SFX-005', 0)])
    s.talk(('PENNY', 'Forty-two families had saved up for a lifeboat. I took the money, and I got on a boat.', dict(emo='sad', to='MARSH', frame='MCU')), ('PENNY', 'You had a whole harbour to choose from, Miss Marsh. And you picked the only thief.', dict(emo='fading_smile', to='MARSH', frame='MS', post=.8)), ('MARSH', 'Why did you come back?', dict(emo='worried', to='PENNY', frame='CU')),
           ('PENNY', "To pay. It took me twenty years to save enough for four of them. That leaves thirty-eight.", dict(emo='tears', to='MARSH', frame='CU', wait=.9, post=2.)), wide=None)
    s.music(HOLD, -5, t0='S4', t1='S8', fade_in=2., fade_out=2.)
    return s


def s25():
    s = Sc('S25', 'One name missing', 'HC-BG-096', 'ww1_binh_minh', 'hall', bg_opts=dict(lua=True, ghe_trong=0, gio='sang')).amb(BIRDS, -10).amb('HC-SFX-131', -12)
    s.prop('HC-PRP-992', 800, 896, z=-6).prop('HC-PRP-992', 1110, 896, z=-6, flip=True, c='#c0603f')
    s.who('MARSH', MARSH, 806, 1, SQUAT, V['MARSH']).who('PENNY', PENNY, 1104, -1, SQUAT, V['PENNY'], hold={'n': ('HC-PRP-995', dict(rot=30.))})
    s.tell('They read the book until it was light. Every promise that had been made to him. And every one of them, kept.', 'WS', at=(960, 600, 1.2))
    s.talk(('PENNY', 'I keep thinking that I would like to have met him.', dict(emo='tender', to='MARSH', frame='MCU', wait=.6, post=.8)), ('PENNY', "There's a name missing. The first ten bags. Where did they come from?", dict(emo='doubt', to='MARSH', frame='MS')), ('MARSH', 'From... Mr. Penny.', dict(do=[(0, 'MARSH', 'base', 'HC-MOT-992')], emo='worried', to='PENNY', frame='CU', wait=.8)),
           ('PENNY', "Miss Marsh. I've been lying for twenty years. You've got your hands behind your back.", dict(emo='smile', to='MARSH', frame='MCU', post=.7)), ('MARSH', 'It was wedding rice. My mother filled that jar when I was a girl. ... Nobody ever asked.', dict(emo='tears', to='PENNY', frame='CU', say='It was wedding rice. My mother filled that jar when I was a girl. . . . Nobody ever asked.', wait=.9, tone='quiet', post=2.)), wide=None)
    s.music(EMPTY, -4, t0='S3', fade_in=2., fade_out=3.)
    return s.cut('curtain')


def party(id, title):
    s = school(id, title, bao_gao=0, gio='sang', den=True)
    s.prop('HC-PRP-122', 1130, 896, z=-6, den_=1.)
    folk(s, ('GRUBB', 640, 1), ('DOT', 500, 1), ('MAYOR', 360, 1), ('TALLY', 780, 1), ('EGGS', 230, 1), ('NET', 1570, -1), ('HOBB', 1700, -1), ('BAKER', 100, 1))
    s.who('MARSH', MARSH, 1420, -1, 'stand', V['MARSH'])
    return s


def s26():
    s = party('S26', 'Thank you day')
    s.who('PENNY', PENNY, 960, -1, 'stand', V['PENNY'], hold={'n': 'HC-PRP-994'})
    s.tell("On the day of the party, they showed Mr. Penny to his chair. He didn't sit down in it.", 'WS', at=(900, 560, 1.1), do=[(0, k, 'emo', 'HC-MOT-052') for k in ('GRUBB', 'DOT', 'MAYOR', 'TALLY', 'EGGS')], sfx=[(.1, 'HC-SFX-151', -8, 0, 3.)], post=.5)
    s.talk(('PENNY', 'My name is Penny. I never lent anybody anything.', dict(emo='worried', frame='MCU', on='PENNY', wait=.8, post=.5)), ('PENNY', 'Twenty years ago I took the lifeboat money, from forty-two families, and I ran.', dict(emo='sad', frame='CU', on='PENNY', post=1.2)), wide=None)
    s.shot('MS', on=['DOT', 'GRUBB'], dur=3.6, do=[(.4, 'DOT', 'emo', 'HC-MOT-053'), (1., 'GRUBB', 'emo', 'HC-MOT-054'), (1.6, 'MAYOR', 'emo', 'HC-MOT-059'), (2., 'TALLY', 'emo', 'HC-MOT-061')])
    s.shot('MS', on=None, at=(1190, 660, 1.7), lines=[('PENNY', 'The one who lent you the rice is standing over there, with her hands behind her back.', dict(wait=.5))], do=[(0, 'PENNY', 'face', 1), (0, 'PENNY', 'look', 'MARSH'), (0, 'PENNY', 'emo', 'HC-MOT-062'), (0, 'MARSH', 'base', HIDE), (.5, 'PENNY', 'gesture', 'HC-MOT-030'), (3.4, 'MARSH', 'emo', 'HC-MOT-057')])
    s.talk(('PENNY', "She made me up. She did it so well that I'd nearly started to believe it.", dict(emo='tears', to='MARSH', frame='MCU')), wide=None, over=False)
    s.hush('CU', 'MARSH', 2.4, emo='afraid')
    s.talk(('DOT', 'Then who held the Mayor on his knee?', dict(emo='doubt', to='MAYOR', frame='MCU', wait=.9)), ('MAYOR', 'I... may have made that up, too.', dict(emo='worried', to='DOT', frame='CU', wait=.8, post=1.4)), wide=None)
    return done(s)


def s27():
    s = party('S27', 'Nineteen years and four months')
    s.who('PENNY', PENNY, 960, -1, 'stand', V['PENNY'], hold={'n': 'HC-PRP-994'})
    s.tell('Nobody spoke for a long time. Then Mr. Grubb walked up, took the torn page, and glued it back into the book.', 'WS', at=(900, 560, 1.1), do=[(1.6, 'GRUBB', 'move', 830, dict(dur=2., gait=WALK)), (1., 'TALLY', 'move', 690, dict(dur=1.4, gait='HC-MOT-022')), (2.6, 'TALLY', 'face', 1), (4., 'GRUBB', 'gesture', 'HC-MOT-029'), (4.6, 'PENNY', 'drop', 'n')], wait=1.8, post=.8)
    s.talk(('GRUBB', "Mr. Penny says: if a man owes, let him pay. Who's going to pay, if you cross him out?", dict(emo='firm', to='PENNY', frame='MCU', post=1.2)), ('DOT', "Put me down for thirty mornings of hauling nets! I don't know you. Why should I let you off?", dict(emo='firm', to='PENNY', frame='MCU')), wide=None)
    s.tell('And they queued up. Not to get their money back. To write down what he was going to do.', 'WS', at=(760, 580, 1.15), do=[(.2, k, 'move', x, dict(dur=1.6, gait=WALK)) for k, x in (('DOT', 560), ('MAYOR', 430), ('EGGS', 310), ('BAKER', 190))], sfx=[(1., PEN, -5)])
    s.talk(('TALLY', "All together, that's nineteen years and four months.", dict(emo='calm', to='PENNY', frame='MCU', act='write')), ('PENNY', "So I... I'd have to stay here? For nineteen years?", dict(emo='tears', to='TALLY', frame='CU', post=.5)), ('TALLY', 'If your swimming gets better, eighteen.', dict(emo='smile', to='PENNY', frame='CU', wait=.8, post=1.8)), wide=None)
    s.music(NAMES, -3, t0='S2', fade_in=2., fade_out=3.)
    return done(s).cut('page')


def s28():
    s = school('S28', 'The last line', look='ww1_binh_minh', bao_gao=0, gio='chieu', cua='mo')
    s.who('TALLY2', TALLY2, 780, 1, 'stand', V['TALLY2']).who('PENNY', PENNY2, 1010, -1, 'stand', V['PENNY']).who('MARSH', MARSH2, 1290, -1, 'stand', V['MARSH'])
    s.tell('It took him all nineteen years. His swimming never got above forty.', 'WS', at=(980, 560, 1.12))
    s.talk(('TALLY2', "That's the last one, Mr. Penny. Paid. From tomorrow, you can go anywhere you like.", dict(emo='smile', to='PENNY')), ('PENNY', "There's still a line at the bottom. Could I borrow one more thing?", dict(emo='worried', to='TALLY2', frame='MCU', wait=.9)), ('MARSH', 'What?', dict(emo='doubt', to='PENNY', frame='CU')),
           ('PENNY', "An afternoon. With tea. I'll pay it back with anything.", dict(emo='tender', to='MARSH', frame='CU', wait=.7, do=[(0, 'PENNY', 'face', 1)], post=1.)), ('MARSH', 'Then write it small. People in this town can read.', dict(emo='smile', to='PENNY', frame='MCU', wait=.6, post=.6)), wide='MS')
    s.tell('She held out the pencil. And for once, everybody could see both her hands.', 'MS', on=['PENNY', 'MARSH'], do=[(.2, 'MARSH', 'gesture', 'HC-MOT-028'), (1.4, 'PENNY', 'gesture', 'HC-MOT-029')], post=.8)
    insert(s, 7, 'HC-VFX-992', last=True, title='MR. PENNY', lines=('30 mornings of hauling nets', '1 school roof', '1 speech, the whole of it'), starts=(-9, -9, -9), paid=-9., foot=('one afternoon, with tea', 1.2))
    s.shot('WS', **FULL, dur=5.4, sfx=[(1.1, PEN, -3)])
    return s


def s29():
    s = quay('S29', 'With tea', gio='nang', look='ww1_binh_minh', mo='mo', tau_=True, nguoi=True)
    s.prop('HC-PRP-006', 400, 896, z=-8).prop('HC-PRP-006', 650, 896, z=-8)
    s.who('PENNY', PENNY2, 406, 1, 'HC-MOT-006', V['PENNY'], hold={'n': 'HC-PRP-921'}).who('MARSH', MARSH2, 644, -1, 'HC-MOT-006', V['MARSH'], hold={'n': 'HC-PRP-921'})
    folk(s, ('BAKER', 1560, -1), ('MECH', 1700, 1))
    s.amb(BIRDS, -7)
    s.shot('MS', on=['PENNY', 'MARSH'], dur=4., do=[(0, 'PENNY', 'emo', 'HC-MOT-052'), (0, 'MARSH', 'emo', 'HC-MOT-052'), (0, 'PENNY', 'look', 'MARSH'), (0, 'MARSH', 'look', 'PENNY'), (2., 'MARSH', 'look', (300, 560)), (2.6, 'PENNY', 'look', (300, 560))], sfx=[(.6, 'HC-SFX-059', -8)])
    s.shot('WS', on=None, at=(960, 520, 1.02), lines=[('KE', "For nine months, a town lived on a kind man who didn't exist. It took him a little longer to turn up.", dict(wait=.9))], cam=PULL, post=7.4)
    s.text('THE END', 'E-5.6', 'E', y=210, size=96, spacing=8, plate=.6)
    s.text('Entirely fictional. AI-generated voices.', 'E-5.2', 'E', y=290, size=46, c='#efe2c8')
    return done(s)


def film():
    return make('WW3-05', "Mr. Penny's Book", [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26, s27, s28, s29)],
                voices=dict(TALLY=V['TALLY']), score=[dict(id=WALTZ, t0='S28', t1='S29e', gain=-3, fade_in=2.5, fade_out=3.)],
                chapters=[('A kind man', 'S1'), ('Two fish', 'S3'), ('Write it small', 'S7'), ('Twenty bags', 'S9'), ('Not in the book', 'S13'), ('The chair', 'S15'), ('Penny who?', 'S17'), ('The paper side', 'S20'), ('Some air', 'S23'), ('Thank you day', 'S26'), ('The last line', 'S28')])


THUMB = dict(scene='S1', at=14., text='I MADE|HIM UP', side='left', zoom=1.2, dx=300, dy=0)
SEO = dict(
    title='She Invented a Kind Stranger. Then He Got Off the Ferry | WW3 Fiction',
    alt_titles=["Mr. Penny's Book | A Fictional World War 3 Story", 'The Town That Lived on a Man Who Never Existed | Animated Film'],
    description="""A fictional World War 3 story: a small harbour town is cut off by a war, the money has stopped working, and everybody is hiding food from everybody else. So the schoolteacher hangs up an old book on the school door and tells a lie.

A certain Mr. Penny, she says, is lending rice. You can pay him back with anything. A pair of shoes, three bedtime stories, an afternoon of mending nets. The town starts to trust him, and then itself. People even begin to remember him. There is only one problem: Miss Marsh made him up. And when peace comes and the whole town wants to thank Mr. Penny in person, a thin man with a suitcase gets off the ferry and gives his name.

Mr. Penny's Book is an animated short film about trust, small promises, a very uncomfortable chair of honour, and what happens when a lie turns out to be better than the person it is named after.

Entirely fictional: Reed Harbour, the two countries, the war and everybody in this story are invented. No real place, state, army, year or event is shown or meant.

New animated stories on this channel, from ancient times to wars that never happened. Subscribe if you like the small stories inside the big ones.""",
    keywords=['world war 3 story', 'fictional ww3', 'story about kindness', 'story about trust', 'blockade town story', 'animated short film', 'stickman animation', 'stick figure film', 'emotional short film', 'funny war story', 'plot twist short film', 'storytelling',
              'heartwarming animated story', 'home front fiction'],
    hashtags=['#WW3', '#Fiction', '#AnimatedShortFilm', '#Stickman'],
    playlist='Stickman Historical Cinema: World War III (Fiction)',
    pinned_comment='You can pay with anything. What would you write in the book?')
