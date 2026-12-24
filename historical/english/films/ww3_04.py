"""The Train That Wasn't Allowed to Stop. English film from historical/films/WW3-04.film.txt. Entirely fictional.

Planted for the last quarter: the same yellow boots under three disguises, ears like a jug, one pull on the whistle and somebody who cheers in the dark, seven photographs that are not the driver's, a woman by the crossing who never dresses up, Quietmere with its swimming cows and its soup lake
"""
import math

import numpy as np

from ...assets.bg.batch_07 import B as bar, L as path, contact, nen_troi, stars, trang
from ...assets.chr.kit_nguoi import hai_ung
from ...audio import dsp
from ...audio.foley import metal, modal, secs, shot
from ...audio.foley2 import curve
from ...core import motion, rig
from ...core.stage import _do
from ...core.draw import shade
from ...core.registry import asset, get
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, closer, film as make

TAU = 2 * np.pi
INK = '#2f2a2c'


def chr_(base, kieu=None, drop=(), add=(), tint=None, build=None, **top):
    """A variant of an existing character: other set, fewer things carried, other colours."""
    s = dict(get(base)() if kieu is None else get(base)(kieu=kieu))
    s['build'] = dict(s['build'], **(build or {}))
    t = tint or {}
    s['wear'] = [(a, f, {k: t.get(v, v) if isinstance(v, str) else v for k, v in o.items()}) for a, f, o in s['wear'] if f.__name__ not in drop] + list(add)
    s.update({k: t.get(v, v) if isinstance(v, str) else v for k, v in s.items() if k not in ('build', 'wear')})
    s.update(top)
    return s


def _part(code, name, kieu=None, **o):
    layer, fn, old = next(w for w in (get(code)() if kieu is None else get(code)(kieu=kieu))['wear'] if w[1].__name__ == name)
    return layer, fn, dict(old, **o)


def jug_ears(g, S, c='#c98f60'):
    """Ears that stick out: father and child have the same pair."""
    for lon in (-88, 88):
        q, vis = S.face(lon, -2, 1.10)
        if vis > -.35:
            g.ellipse(*q, S.r * .25, S.r * .36, c)
            g.ellipse(*q, S.r * .11, S.r * .20, shade(c, -.25), outline=False)


EARS = ('hat', jug_ears, {})
EARS_BACK = ('hair_back', jug_ears, {})
BOOTS = hai_ung('#efb92e', cao=.95, w=1.75, mieng='#fbe08a')
SKIN = '#c98f60'


@asset('HC-CHR-952', 'Teacher in charge of carriage five', era='WW3', basis='HC-CHR-151 (5) without books, with an apron')
def hollis():
    return chr_('HC-CHR-151', 5, drop=('_chong_sach',), tint={'#7a6a9a': '#b56a5a', '#4a4a56': '#4f5a6a'}, add=[_part('HC-CHR-151', 'tap_de', 8, c='#e9dfc6')])


@asset('HC-CHR-953', 'Driver of the white train, 61', era='WW3', basis='HC-CHR-130, older, with a white beard')
def bram():
    s = chr_('HC-CHR-130', drop=('patch', '_lem'), build=dict(age=.9, hunch=8), hair_c='#d8d2c6', add=[_part('HC-CHR-151', 'beard', 7, c='#dcd6ca', length=.6), _part('HC-CHR-151', 'moustache', 7, c='#dcd6ca')])
    return s


def _pot(k=''):
    s = chr_('HC-CHR-150', 1, drop=('noi_doi',) if k else (), tint={'#d9a273': SKIN}, build=dict(h=1.0), skin=SKIN, shoe='#efb92e')
    s['wear'] = list(BOOTS) + s['wear'] + [EARS_BACK]
    return s


@asset('HC-CHR-954', 'The saucepan man', era='WW3', basis='HC-CHR-150 (1) with yellow boots and ears')
def pot_man():
    return _pot()


@asset('HC-CHR-970', 'The saucepan man, hands down', era='WW3', basis='HC-CHR-954')
def pot_man_quiet():
    s = _pot()
    s['wear'] = [w for w in s['wear'] if w[1].__name__ != 'vay_tay']
    return s


@asset('HC-CHR-955', 'The saucepan man without his saucepan', era='WW3', basis='HC-CHR-954')
def pot_man_bare():
    s = _pot('bare')
    s['wear'] = [w for w in s['wear'] if w[1].__name__ != 'vay_tay'] + [EARS]
    return s


@asset('HC-CHR-956', 'The same man in a straw hat', era='WW3', basis='HC-CHR-954 with the hat of HC-CHR-155')
def hat_man():
    s = _pot('bare')
    s['wear'] = [w for w in s['wear'] if w[1].__name__ not in ('choang', 'ao_suong', 'patch')] + [_part('HC-CHR-155', 'brim_hat', 2, c='#e2c684', band='#8a3f34')]
    return s


@asset('HC-CHR-957', 'The same man under a flowered blanket', era='WW3', basis='HC-CHR-954 with the blanket of HC-CHR-150 (2)')
def blanket_man():
    s = _pot('bare')
    s['wear'] = [w for w in s['wear'] if w[1].__name__ not in ('choang', 'ao_suong', 'patch')] + [_part('HC-CHR-150', 'khan_vai', 2), _part('HC-CHR-150', 'hoa_choang', 2), _part('HC-CHR-151', 'khan_trum', 13, c='#d86a7a')]
    return s


@asset('HC-CHR-958', 'Pip, the small one with the ears', era='WW3', basis='HC-CHR-149 (15) with ears')
def pip():
    return chr_('HC-CHR-149', 15, add=[EARS], skin=SKIN)


@asset('HC-CHR-959', 'The woman in the blue scarf, hands down', era='WW3', basis='HC-CHR-150 (0) not waving')
def blue():
    return chr_('HC-CHR-150', 0, drop=('vay_tay',))


@asset('HC-CHR-910', 'Nell with a saucepan on her head', era='WW3', basis='HC-CHR-149 (0) and the pot of HC-CHR-150 (1)')
def wren_pot():
    return chr_('HC-CHR-149', 0, add=[_part('HC-CHR-150', 'noi_doi', 1)])


for _i, (_code, _k) in enumerate((('HC-CHR-911', 4), ('HC-CHR-912', 5), ('HC-CHR-913', 8), ('HC-CHR-914', 3))):       # wavers with their hands down
    def _mk(k=_k):
        return chr_('HC-CHR-150', k, drop=('vay_tay',))
    asset(_code, f'Waver {_k}, hands down', era='WW3', basis=f'HC-CHR-150 ({_k})')(_mk)


# ================================================================ things
SEASON = dict(summer=dict(sky=['#5b9fce', '#a9d3e4', '#eef2dc'], hill='#7fa07a', tree='#5f8f56', field='#8fb45c', near='#6d9a48'),
              autumn=dict(sky=['#8a9ab4', '#dcc4a8', '#fbdca4'], hill='#a59a84', tree='#c9853c', field='#d6b25c', near='#b58f44'),
              winter=dict(sky=['#8a9cb0', '#bccad4', '#e6eaea'], hill='#b3c0ca', tree='#8f979e', field='#eaf0f3', near='#dbe4ea'),
              spring=dict(sky=['#8fc0dc', '#cfe4e6', '#f6eee0'], hill='#a5bfa0', tree='#eab3c2', field='#a9c87c', near='#8fb562'))


def person(g, code, x, y, face=-1, scale=1., base='HC-MOT-010', emo=None, off=0., kieu=None):
    """A figure drawn by the engine inside a picture of mine: stands in the landscape and slides past with it."""
    spec = get(code)() if kieu is None else get(code)(kieu=kieu)
    p = {**rig.REST, **motion.sample(base, g.t + off)}
    if emo:
        for k, v in motion.sample(emo, g.t).items():
            p[k] = v if isinstance(v, str) else p[k] + v - rig.REST[k]
    S = rig.solve(spec, p, x, y, face, scale)
    b = rig.bounds(S)
    rig.ground_shadow(g, S, .26)
    rig.lit_group(g, b, S.h, ((b.left() + b.right()) / 2, S.pts['chest'][1]), lambda pen: rig.draw(pen, spec, S))
    return S


def plank(g, x, y, lines, w=400, h=150):
    g.rect(x - 9, y - 10, 18, 190, '#8a6a48', width=4)
    g.rect(x - w / 2, y - h, w, h, '#d9b98a', width=6, r=6, shade_k=.25)
    for i, s in enumerate(lines):
        g.text(s, x, y - h + 58 + i * 56, 50, '#2a3f63', align='center')


@asset('HC-VFX-952', 'Four seconds: the view from the window of carriage five', era='WW3', basis='made for this film: landscape in layers, people beside the line, children at the glass', at=(0, 0), z=90, dur=8.)
def window_view(g, dur=8., season='summer', who=(), v=400., bridge=False, gap_at=2.2, rag=False, sign=(), sign_at=2., kids=(300, 520, 1480), hush=False):
    """who: ((code, second at which they pass the middle, base, emo), ...). bridge: the girders pass outside the glass, one bar is missing at gap_at."""
    C, t = SEASON[season], g.t
    g.rect(-20, -20, 1960, 1120, '#6d5442', outline=False, shade_k=.25)
    for x in range(-20, 1960, 98):
        g.line([(x, -20), (x, 1100)], 3, '#543f32', .6)
    W = (150, 70, 1620, 800)
    box = bar_path(*W, 70)
    with g.clip(box):
        nen_troi(g, C['sky'], [0, .6, 1], 0, 560)
        for i in range(5):
            x = (i * 520 - t * 9 + 200) % 2600 - 300
            for q, r in ((-90, 46), (-20, 70), (60, 56), (130, 36)):
                g.ellipse(x + q, 210 + 60 * (i % 2) - r * .3, r * 1.4, r * .7, '#ffffff', outline=False, alpha=.75, shade_k=0)
        r = g.rng('hill')
        hs = [r.uniform(20, 90) for _ in range(40)]
        g.poly([(-100, 620)] + [(i * 130 - (t * 26) % 130 - 100, 548 - hs[int(i + t * 26 // 130) % 40]) for i in range(18)] + [(2100, 620)], C['hill'], outline=False, smooth=False, shade_k=0)
        if not bridge:
            for i in range(26):
                k = int(i + t * 80 // 90)
                rr = g.rng(f'tree{k % 60}')
                x, h = i * 90 - (t * 80) % 90 - 100, rr.uniform(30, 80)
                g.ellipse(x, 588 - h * .4, h * .7, h * .6, shade(C['tree'], rr.uniform(-.12, .12)), outline=False, shade_k=.2)
        g.vgrad(0, 580, 1920, 300, [shade(C['field'], .1), C['field'], C['near']]) if not bridge else g.vgrad(0, 580, 1920, 300, ['#cfe0dc', '#7faab0', '#4f8494'] if season != 'winter' else ['#d9e2e6', '#9ab0bc', '#6d8898'])
        if not bridge:
            for i in range(16):                                                 # furrows run away from the train and turn as it passes
                x = i * 160 - (t * v * .55) % 160 - 200
                g.line([(960 + (x - 960) * .55, 584), (x + (x - 960) * .9, 880)], 3, shade(C['near'], -.14), .5)
            for i in range(4):
                x = i * 900 - (t * v * .8) % 900 - 300
                g.line([(x, 640), (x, 150)], 13, '#5b4a40')
                g.line([(x - 52, 196), (x + 52, 196)], 10, '#5b4a40')
                g.line([(x - 45, 190), (x + 855, 190)], 2.4, '#4a4040', .7)
        for i, q in enumerate(who):
            code, at = q[0], q[1]
            base, emo = (q[2] if len(q) > 2 and q[2] else 'HC-MOT-010'), (q[3] if len(q) > 3 else 'HC-MOT-052')
            x = 960 - (t - at) * v
            if -300 < x < 2200:
                with g.at(x, 838, scale=1.28):
                    person(g, code, 0, 0, 1 if x < 960 else -1, 1., base, emo, off=i * 1.7)
                    if sign and i == 0:
                        plank(g, -262, -178, sign)
        if bridge:
            P, vb = 380., 300.                                           # slow enough that the bars do not flicker
            n0 = int(gap_at * vb // P)
            for i in range(-2, 9):
                k = i + int(t * vb // P)
                x = i * P - (t * vb) % P + 960 - (gap_at * vb) % P
                gap = k == n0
                c = '#a5503f'
                if not gap:
                    a, d = ((x, 800), (x + P, 60)) if k % 2 else ((x, 60), (x + P, 800))
                    g.line([a, d], 34, c, cap='butt')
                    g.line([(a[0] - 8, a[1]), (d[0] - 8, d[1])], 7, shade(c, .3), .7, cap='butt')
                g.line([(x, 40), (x, 840)], 46, shade(c, -.12), cap='butt')
                g.line([(x - 13, 40), (x - 13, 840)], 7, shade(c, .3), .7, cap='butt')
                for yy in (110, 760):
                    g.rect(x - 46, yy - 34, 92, 68, shade(c, -.02), width=5, r=6)
                    for q in (-26, 26):
                        g.ellipse(x + q, yy, 6, 6, shade(c, -.35), outline=False)
                if gap:
                    g.glow(x + P / 2, 430, 330, '#fff2cc', .55)
                    if rag:
                        pts = [(x + 10 + j * 20, 690 + 12 * math.sin(t * 5 - j * .7) * j / 7 + j * 5) for j in range(11)]
                        g.poly(pts + [(a + 2, d + 36) for a, d in pts[::-1]], '#e0453a', width=5, smooth=True)
                        g.rect(x - 28, 676, 56, 46, '#c9382f', width=5, r=9)
            g.rect(-20, 800, 1960, 50, '#8f4a3c', width=5)
        else:
            rr = g.rng('grass')
            for i in range(40):
                x = (i * 62 + rr.uniform(-20, 20) - t * v * 1.9) % 2400 - 200
                g.line([(x, 890), (x + 40, 850 - rr.uniform(0, 26))], 7, shade(C['near'], -.12), .75)
        g.poly([(330, 60), (560, 60), (250, 880), (20, 880)], '#ffffff', outline=False, alpha=.10, shade_k=0, smooth=False)
        g.poly([(640, 60), (700, 60), (390, 880), (330, 880)], '#ffffff', outline=False, alpha=.08, shade_k=0, smooth=False)
        if season == 'winter':
            fr = g.rng('frost')
            for i in range(60):
                a = fr.uniform(0, TAU)
                x, y = 960 + 830 * math.cos(a), 470 + 420 * math.sin(a)
                g.ellipse(x, y, fr.uniform(30, 90), fr.uniform(20, 60), '#f4fafd', outline=False, alpha=.35, shade_k=0)
    frame_line(g, W)
    g.rect(60, 868, 1800, 46, '#9a7657', width=6, r=8)
    for i, x in enumerate(kids):                                                # the backs of small heads
        rr = g.rng(f'kid{i}{x}')
        y = 1010 + 26 * math.sin(i * 2.1) + 5 * math.sin(t * 2.4 + i)
        c = ('#2b2126', '#3a2a24', '#5b3a2c', '#33262a')[i % 4]
        g.ellipse(x, y + 190, 150, 130, ('#4f7a6a', '#a8553f', '#4a5a8a', '#b58a3c')[i % 4], width=6)
        g.ellipse(x, y, 104, 112, c, width=6)
        g.glow(x, y - 90, 90, '#ffffff', .10)


def bar_path(x, y, w, h, r):
    import skia
    p = skia.Path()
    p.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    return p


def frame_line(g, W):
    x, y, w, h = W
    for d, wd, c in ((0, 40, '#2f2622'), (0, 26, '#b9b4a6'), (-6, 7, '#e9e4d6')):
        pts = []
        for cx, cy, a0 in ((x + w - 70, y + 70, -90), (x + w - 70, y + h - 70, 0), (x + 70, y + h - 70, 90), (x + 70, y + 70, 180)):
            pts += [(cx + (70 + d) * math.cos(math.radians(a0 + a)), cy + (70 + d) * math.sin(math.radians(a0 + a))) for a in range(0, 91, 10)]
        g.line(pts + pts[:2], wd, c)


@asset('HC-PRP-952', 'The white train goes past', era='WW3', basis='HC-PRP-119, side view, in motion', w=3000, h=430)
def train_past(g, at_=0., v=820., toa=4, son='trang', bien=False, slow=0., crawl=False):
    """Moves to the left. at_: second at which its middle is in the middle of the picture. slow: seconds of braking before it stands at the middle."""
    t = g.t
    if slow:
        u = max(0., slow - t)
        x = v * u * u / (2 * slow)
    else:
        x = (at_ - t) * v
    if abs(x) < 780 * toa / 2 + 1500:
        with g.at(x, 0):
            get('HC-PRP-119')(g, kieu='ngang', son=son, toa=toa, di=-x if (slow or v) else 0., tre=1., bien=bien)


@asset('HC-PRP-953', 'A child\'s picture of a man with a saucepan', era='WW3', basis='made for this film', w=120, h=100, held=True)
def drawing(g, held=True):
    with g.at(16, 6, rot=-38, scale=.55):
        g.rect(-62, -52, 124, 100, '#fbf7ea', width=4)
        g.line([(-8 + 13 * math.cos(a), -12 + 13 * math.sin(a)) for a in np.linspace(0, TAU, 16)], 4, '#3a6fae')
        g.line([(-26, -26), (10, -26), (10, -42), (-26, -42), (-26, -26)], 4, '#7a7f86')
        g.line([(-8, 2), (-8, 24), (-22, 40)], 4, '#3a6fae')
        g.line([(-8, 24), (6, 40)], 4, '#3a6fae')
        g.line([(-30, -2), (-8, 8), (16, -8)], 4, '#3a6fae')
        g.line([(-26, 41), (-18, 41)], 7, '#efb92e')
        g.line([(4, 41), (12, 41)], 7, '#efb92e')
        g.line([(34 + 6 * math.cos(a), -30 + 6 * math.sin(a)) for a in np.linspace(0, TAU, 9)], 6, '#e8a53a')


@asset('HC-PRP-957', 'A red ribbon tied to a stone', era='WW3', basis='made for this film', w=60, h=60, held=True)
def ribbon(g, held=True):
    p = [(4, 6), (20, 22 + 3 * math.sin(g.t * 2)), (14, 44), (34, 62 + 4 * math.sin(g.t * 2 - 1))]
    g.curve(p, 15, '#2f2a2c')
    g.curve(p, 9, '#e0453a')
    g.ellipse(4, -4, 21, 17, '#8f949a', width=4)
    g.line([(-14, -8), (22, 0)], 8, '#e0453a')


@asset('HC-PRP-954', 'A saucepan on the ground', era='WW3', basis='the pot of HC-CHR-150 (1)', w=90, h=60)
def saucepan(g, fall=0.):
    y = 0. if not fall else -max(0., 330 * (1 - (g.t / .42) ** 2)) if g.t < .42 else -26 * abs(math.sin((g.t - .42) * 9)) * math.exp(-(g.t - .42) * 5)
    contact(g, 0, 2, 52, 8, .35)
    with g.at(0, y, rot=8 if y > -2 else 0):
        g.rect(-42, -48, 84, 48, '#9aa1a8', width=5, r=9)
        g.rect(-48, -54, 96, 13, '#b9c0c6', width=4, r=5)
        g.rect(46, -42, 54, 11, '#4a4a50', width=4, r=5)


@asset('HC-PRP-955', 'A small flag', era='WW3', basis='crossing keeper\'s flag, plain', w=90, h=90, held=True)
def flag(g, held=True):
    g.line([(0, 26), (0, -110)], 7, '#8a6a48')
    p = [(0, -108), (30, -112 + 5 * math.sin(g.t * 5)), (70, -104 + 8 * math.sin(g.t * 5 - 1)), (70, -62 + 8 * math.sin(g.t * 5 - 1)), (30, -66 + 5 * math.sin(g.t * 5)), (0, -62)]
    g.poly(p, '#5aa06a', width=4, smooth=False)


@asset('HC-PRP-956', 'Seven photographs above the dials', era='WW3', basis='made for this film', w=640, h=90)
def photos(g, n=7):
    for i in range(n):
        r = g.rng(f'photo{i}')
        with g.at(-270 + i * 90, 0, rot=r.uniform(-6, 6)):
            g.rect(-32, -84, 64, 80, '#f4eedf', width=3)
            g.rect(-25, -77, 50, 54, ('#a9c4cf', '#d9c09a', '#b9cfa8')[i % 3], width=2)
            c = (SKIN, '#eec09a', '#d9a273')[i % 3]
            g.ellipse(0, -48, 14, 15, c, width=2.6)
            g.poly([(-15, -52), (-9, -66), (9, -66), (15, -52), (0, -58)], ('#2a2022', '#6b3a2c', '#c9a45a')[(i * 2) % 3], width=2)
            g.rect(-13, -33, 26, 11, ('#a8553f', '#4f7a6a', '#4a5a8a')[(i + 1) % 3], width=2)
            g.rect(-9, -90, 18, 10, '#e9dcae', width=0, outline=False, alpha=.8)


# ================================================================ chalk
CH = ['#f4efe2', '#f0b8a8', '#a8d0e8', '#f2dc8a', '#b8dca8']


def _chalk(g, pts, c, w=7., t0=0., d=.5):
    """A chalk line that draws itself."""
    u = min(1., max(0., (g.t - t0) / d))
    if u <= 0:
        return
    pts = [tuple(p) for p in pts]
    n = max(2, int(round(len(pts) * u)))
    if len(pts) == 2 and u < 1:
        a, b = pts
        pts, n = [a, (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)], 2
    g.line(pts[:n], w, c, .92)
    g.line([(x + 2, y + 2) for x, y in pts[:n]], w * .4, '#ffffff', .25)


def _ring(x, y, rx, ry, n=26):
    return [(x + rx * math.cos(a), y + ry * math.sin(a)) for a in np.linspace(-1.5, TAU - 1.4, n)]


def _figure(g, x, y, kind, t0, s=1.):
    """hat | pot | blanket | blue | lamp | kid"""
    c = {'blue': CH[2], 'kid': CH[0]}.get(kind, CH[0])
    q = lambda *p: [(x + a * s, y + b * s) for a, b in p]
    _chalk(g, _ring(x, y - 230 * s, 36 * s, 40 * s), c, 7 * s ** .5, t0)
    _chalk(g, q((0, -190), (0, -84)), c, 7 * s ** .5, t0 + .3)
    _chalk(g, q((0, -84), (-34, -8)), c, 7 * s ** .5, t0 + .45)
    _chalk(g, q((0, -84), (34, -8)), c, 7 * s ** .5, t0 + .5)
    _chalk(g, q((-62, -112), (0, -168), (66, -238)), c, 7 * s ** .5, t0 + .6)
    if kind == 'hat':
        _chalk(g, q((-74, -258), (74, -258)), CH[3], 9 * s ** .5, t0 + .8)
        _chalk(g, q((-36, -260), (-28, -302), (28, -302), (36, -260)), CH[3], 8 * s ** .5, t0 + .9)
    if kind == 'pot':
        _chalk(g, q((-44, -256), (-44, -310), (44, -310), (44, -256), (-44, -256)), '#c9ced2', 8 * s ** .5, t0 + .8)
        _chalk(g, q((44, -298), (104, -298)), '#c9ced2', 9 * s ** .5, t0 + 1.)
        for k in (-1, 1):
            _chalk(g, _ring(x + 46 * k * s, y - 228 * s, 12 * s, 18 * s, 14), c, 6 * s ** .5, t0 + 1.1)
    if kind == 'blanket':
        _chalk(g, q((-20, -262), (-70, -180), (-84, -70), (84, -70), (70, -180), (20, -262)), CH[1], 8 * s ** .5, t0 + .8, .8)
        for a, b in ((-40, -130), (30, -110), (-6, -92), (46, -158)):
            _chalk(g, _ring(x + a * s, y + b * s, 9 * s, 9 * s, 10), CH[3], 5 * s ** .5, t0 + 1.3)
        _chalk(g, q((-24, -214), (-8, -220), (0, -214), (8, -220), (24, -214)), c, 8 * s ** .5, t0 + 1.5)
    if kind == 'blue':
        _chalk(g, q((-36, -236), (-20, -272), (22, -272), (38, -236)), '#5ab4dc', 14 * s ** .5, t0 + .8)
        _chalk(g, q((-36, -240), (-84, -214), (-100, -236)), '#5ab4dc', 12 * s ** .5, t0 + 1.)
    if kind == 'lamp':
        _chalk(g, q((-52, -256), (-26, -312), (26, -312), (52, -256), (-52, -256)), CH[3], 8 * s ** .5, t0 + .8)


def _boots(g, x, y, t0, s=1.):
    for a in (-34, 34):
        _chalk(g, [(x + (a - 12) * s, y - 46 * s), (x + (a - 12) * s, y + 4 * s), (x + (a + 34) * s, y + 4 * s), (x + (a + 30) * s, y - 14 * s), (x + (a + 12) * s, y - 18 * s), (x + (a + 12) * s, y - 46 * s), (x + (a - 12) * s, y - 46 * s)], '#ffc83a', 11 * s ** .5, t0, .5)


@asset('HC-VFX-953', 'Chalk on the wall of carriage five', era='WW3', basis='made for this film', at=(0, 0), z=90, dur=12.)
@closer
def chalk_wall(g, dur=12., mode='boots', t0=.2, boots=5.):
    g.rect(-20, -20, 1960, 1120, '#7a5c44', outline=False, shade_k=.2)
    g.rect(44, 34, 1832, 1012, '#4a3426', width=5, r=14); g.rect(62, 52, 1796, 976, '#2c4a44', width=3, r=6, shade_k=.18)
    r = g.rng('dust')
    for _ in range(26):
        g.ellipse(r.uniform(120, 1800), r.uniform(110, 980), r.uniform(60, 190), r.uniform(12, 34), '#e9efe6', outline=False, alpha=.035, shade_k=0)
    if mode == 'boots':
        for i, (k, x) in enumerate((('hat', 430), ('pot', 960), ('blanket', 1490))):
            _figure(g, x, 800, k, t0 + i * 1.5, 1.85)
            _boots(g, x, 800, boots + i * .5, 1.85)
    elif mode == 'pairs':
        names = ('PIP', 'OLLIE', 'JUNE', 'SAM', 'TESS')
        kinds = ('pot', 'lamp', 'hat', 'blanket', 'lamp')
        ys = [150 + i * 112 for i in range(5)]
        order = (2, 0, 4, 1, 3)
        for i, n in enumerate(names):
            g.text(n, 330, ys[i] + 22, 62, CH[0], .92, align='left')
            _figure(g, 1430, ys[i] + 40, kinds[order[i]], -3, .26)
            _chalk(g, [(560, ys[i]), (1360, ys[order.index(i)])], CH[(i + 1) % 5], 6, t0 + .4 + i * .45, .5)
        a = min(1., max(0., (g.t - t0 - 3.2) / .6))
        g.text('NELL', 330, 800, 74, CH[0], .95 * a, align='left')
        g.text('TOBY', 330, 910, 74, CH[0], .95 * a, align='left')
        if g.t > t0 + 5.6:
            _figure(g, 1430, 960, 'blue', t0 + 5.6, .82)
    elif mode == 'quietmere':
        b = lambda *p: list(p)
        _chalk(g, b((380, 720), (380, 470), (760, 470), (760, 720), (380, 720)), CH[0], 9, -2)
        _chalk(g, b((330, 480), (570, 290), (810, 480), (330, 480)), '#e8604a', 14, -2)
        _chalk(g, b((540, 720), (540, 590), (620, 590), (620, 720)), CH[3], 8, -2)
        for x in (430, 680):
            _chalk(g, b((x, 530), (x + 44, 530), (x + 44, 574), (x, 574), (x, 530)), CH[3], 7, -2)
        lake = _ring(1310, 800, 420, 120, 40)
        _chalk(g, lake, CH[2], 9, t0, .9)
        for i, (x, y) in enumerate(((1120, 790), (1420, 830))):                # cows that swim
            _chalk(g, b((x - 60, y), (x - 54, y - 50), (x + 44, y - 50), (x + 60, y)), CH[0], 9, t0 + 1. + i * .8)
            _chalk(g, _ring(x + 80, y - 66, 28, 24, 16), CH[0], 8, t0 + 1.3 + i * .8)
            _chalk(g, b((x + 62, y - 86), (x + 54, y - 108)), CH[0], 7, t0 + 1.5 + i * .8)
            _chalk(g, b((x + 98, y - 86), (x + 106, y - 108)), CH[0], 7, t0 + 1.5 + i * .8)
            _chalk(g, _ring(x - 10, y - 30, 16, 11, 12), CH[0], 9, t0 + 1.6 + i * .8)
        g.text('SOUP', 1290, 902, 58, CH[1], .95 * min(1., max(0., (g.t - t0 - 2.6) / .4)), align='center')
        _chalk(g, b((1500, 560), (1500, 330)), '#c9a07a', 14, t0 + 3.)
        for i, (a, q) in enumerate(((-120, 330), (-50, 250), (50, 240), (125, 320))):
            x = 1500 + a
            _chalk(g, b((1500, 400), (x, q)), '#c9a07a', 9, t0 + 3.2)
            _chalk(g, b((x - 12, q), (x - 12, q + 52), (x + 26, q + 58), (x + 28, q + 38), (x + 12, q + 32), (x + 12, q), (x - 12, q)), CH[(i + 1) % 5], 8, t0 + 3.5 + i * .2)
        g.text('QUIETMERE', 960, 170, 96, CH[3], .95, align='center')


@asset('HC-VFX-954', 'The map: a line that closes', era='WW3', basis='invented map: a ring line with twenty bridges round some hills', at=(0, 0), z=90, dur=14.)
def ring_map(g, dur=14., t0=.4):
    g.rect(-20, -20, 1960, 1120, '#3a3030', outline=False, shade_k=.4)
    g.glow(960, 460, 1100, '#ffcf8a', .20)
    with g.at(960, 540, rot=-1.6):
        g.rect(-690, -440, 1380, 880, '#e9dcb8', width=6, shade_k=.18)
        for x in (-230, 230):
            g.line([(x, -438), (x, 438)], 3, '#b9a67c', .7)
        g.line([(-688, 0), (688, 0)], 3, '#b9a67c', .7)
        g.poly([(-688, -438), (-60, -438), (-20, -240), (-70, 0), (10, 230), (-40, 438), (-688, 438)], '#d9a07a', outline=False, alpha=.28, shade_k=0, smooth=False)
        g.poly([(688, -438), (-60, -438), (-20, -240), (-70, 0), (10, 230), (-40, 438), (688, 438)], '#8fb0b8', outline=False, alpha=.28, shade_k=0, smooth=False)
        for i in range(9):
            x, y = -170 + (i % 5) * 84 + 30 * (i // 5), -40 + 90 * (i // 5)
            g.line([(x - 40, y + 30), (x, y - 30), (x + 40, y + 30)], 6, '#8a7450')
        f = lambda a: ((460 + 52 * math.sin(3 * a + .6)) * math.cos(a), (300 + 44 * math.sin(4 * a)) * math.sin(a))
        u = min(1., max(0., (g.t - t0) / 4.5))
        pts = [f(-1.57 + TAU * u * i / 120) for i in range(121)]
        if u > .01:
            g.line(pts, 15, '#4a3a34')
            g.line(pts, 6, '#f7f1de')
        for i in range(20):
            if u > (i + .5) / 20:
                a = -1.57 + TAU * (i + .5) / 20
                (x, y), (x1, y1) = f(a), f(a + .01)
                d = math.atan2(y1 - y, x1 - x)
                for k in (-1, 1):
                    ox, oy = -math.sin(d) * 17 * k, math.cos(d) * 17 * k
                    g.line([(x - 17 * math.cos(d) + ox, y - 17 * math.sin(d) + oy), (x + 17 * math.cos(d) + ox, y + 17 * math.sin(d) + oy)], 6, '#a8453a' if i else '#e0302a')
        a = -1.57 + TAU * (u if u < 1 else 1 + (g.t - t0 - 4.5) / 22)
        for k in range(5):
            x, y = f(a - .055 * k)
            g.ellipse(x, y, 15, 12, '#ffffff', width=4)


# ================================================================ places
@asset('HC-BG-953', 'Cab of the white train', era='WW3', basis='invented: two panes over the line, dials, a lever, a whistle cord; no real type', look='trung_tinh')
def cab(b, flash=True, moving=1., dawn=False, v=1.):
    b.floor = 896
    for k, x in dict(left=560, mid=940, right=1320).items():
        b.mark(k, x)
    T = ['#0c1436', '#1b2c60', '#3f5a94'] if not dawn else ['#5b7ab0', '#d9a890', '#ffdca8']

    def out(g):
        nen_troi(g, T, [0, .6, 1], -100, 470)
        t = g.t
        if not dawn:
            stars(g, 100, 1820, -40, 330, 120)
        if flash:
            for x, per, ph in ((420, 5.3, .8), (1540, 6.7, 3.1), (1180, 8.9, 5.5)):
                q = (t + ph) % per
                a = max(0., math.sin(math.pi * min(1., q / 1.1))) if q < 1.1 else 0.
                g.glow(x, 440, 330, '#ffe9c4', .60 * a)
        g.poly([(-100, 470), (200, 424), (520, 456), (820, 440), (960, 462), (1200, 430), (1560, 452), (2020, 420), (2020, 480), (-100, 480)], '#101a3e' if not dawn else '#6d7a94', outline=False, shade_k=0)
        g.rect(-100, 462, 2120, 300, '#162042' if not dawn else '#8a8f78', outline=False, shade_k=.2)
        g.glow(960, 640, 420, '#ffe6a8', .34)
        for i in range(12):
            z = (i + (t * 2.6 * v * moving) % 1) / 12
            k = z ** 2.6
            y, w = 466 + 300 * k, 14 + 420 * k
            g.line([(960 - w, y), (960 + w, y)], 2 + 22 * k, '#4a4038', .95)
        for s_ in (-1, 1):
            g.poly([(960 + s_ * 4, 464), (960 + s_ * 6, 464), (960 + s_ * 300, 770), (960 + s_ * 268, 770)], '#cfd6da', outline=False, shade_k=0, smooth=False)

    def wall(g):
        w = '#5d6a66'
        g.rect(-500, -300, 2920, 400, w, outline=False, shade_k=.1)
        g.rect(-500, 540, 2920, 380, w, outline=False, shade_k=.3)
        for x0, x1 in ((-500, 250), (1670, 2420)):
            g.rect(x0, 60, x1 - x0, 520, w, outline=False, shade_k=.1)
        for d, c in ((16, '#2a302f'), (7, '#93a09a')):
            g.line([(250, 100), (1670, 100), (1670, 540), (250, 540), (250, 100)], d, c)
        for x in range(-460, 2420, 120):
            for y in (30, 620):
                g.ellipse(x, y, 6, 6, '#3f4a47', outline=False)
        g.rect(300, 640, 1330, 60, '#3d4644', width=5, r=8)
        g.rect(330, 700, 1270, 190, '#4a5552', width=5)
        for i, x in enumerate((420, 560, 700, 1220, 1360, 1500)):
            g.ellipse(x, 792, 50, 50, '#f0ead8', width=7)
            a = 2.4 + .4 * i + .05 * math.sin(g.t * 3 + i)
            for q in range(7):
                e = 2.2 + q * .66
                g.line([(x + 36 * math.cos(e), 792 + 36 * math.sin(e)), (x + 43 * math.cos(e), 792 + 43 * math.sin(e))], 3, '#33302c')
            g.line([(x, 792), (x + 34 * math.cos(a), 792 + 34 * math.sin(a))], 5, '#c9402f')
        g.rect(560, 580, 120, 70, '#2f3634', width=5, r=8)
        g.line([(620, 600), (580, 510)], 13, '#c9a24a')
        g.ellipse(578, 504, 20, 20, '#a83a30', width=5)

    def floor(g):
        g.rect(-500, 880, 2920, 560, '#4a3d34', outline=False, shade_k=.3)
        for k in range(6):
            y = 900 + 16 * k * (1 + .3 * k)
            g.line([(-500, y), (2420, y)], 3, '#33291f', .7)

    def cord(g):
        x = 1130 + 5 * math.sin(g.t * 2.2)
        g.line([(1130, -200), (x, 330)], 5, '#d8c9a0')
        g.ellipse(x, 344, 13, 18, '#a8453a', width=4)
        lx = 420 + 4 * math.sin(g.t * 2.6)
        g.line([(420, -200), (lx, 40)], 4, '#22201e')
        g.poly([(lx - 60, 74), (lx - 20, 36), (lx + 20, 36), (lx + 60, 74)], '#3a4a44', width=4, smooth=False)
        g.glow(lx, 84, 60, '#ffe6b0', .8)
        g.glow(lx, 120, 620, '#ffbe6e', .20)

    b.layer(.10, out, live=True)
    b.layer(.88, wall, live=True)
    b.layer(1., floor)
    b.layer(1.01, cord, live=True)


@asset('HC-BG-955', 'The bridge in winter: the train goes past once', era='WW3', basis='HC-BG-117', look='trung_tinh')
def bridge_once(b, mua='dong'):
    layer = b.layer

    def once(depth, fn, **k):
        if fn.__name__ != 'train':
            return layer(depth, fn, **k)

        def train(g):
            t = g.t
            g.t = t * 1.7 if t * 1.7 < 13. else 13.13 + .08 * math.sin(t * 3)
            fn(g)
            g.t = t
        return layer(depth, train, **k)
    b.layer = once
    get('HC-BG-117')(b, mua=mua, thieu_thanh=True, vai_do=True, tau_=True)
    b.layer = layer


@asset('HC-BG-954', 'Over the hill: the line winds about below', era='WW3', basis='invented hills in snow at dusk; the short way across', look='trung_tinh')
def hill(b, white=True):
    b.floor = 896
    for k, x in dict(left=560, mid=940, right=1380).items():
        b.mark(k, x)

    def line_(u):
        return 2050 - 2250 * u + 150 * math.sin(u * 8), 640 - 230 * u + 34 * math.sin(u * 11 + 1)

    def far(g):
        nen_troi(g, ['#43527e', '#8a87a8', '#e0b09a', '#fbdcb0'], [0, .45, .8, 1], -300, 470)
        for y, h, c, s in ((470, 90, '#9a98b4', 1), (500, 60, '#b4b6cc', 2)):
            r = g.rng(f'ridge{s}')
            g.poly([(-500, 620)] + [(-500 + i * 120, y - r.uniform(.2, 1.) * h) for i in range(26)] + [(2600, 620)], c, outline=False, shade_k=0)
        g.rect(-500, 520, 2920, 420, '#c9d2e2', outline=False, shade_k=.25)
        r = g.rng('small trees')
        for _ in range(70):
            x, y = r.uniform(-450, 2400), r.uniform(540, 760)
            h = 16 + (y - 540) * .16
            g.poly([(x - h * .4, y), (x, y - h * 1.6), (x + h * .4, y)], '#5f6f8c', outline=False, smooth=False)

    def rail(g):
        pts = [line_(i / 80) for i in range(81)]
        g.line(pts, 13, '#a9b4c9')
        g.line(pts, 5, '#5d6480')
        u0 = (g.t * .022 + .12) % 1.2
        for k in range(7):
            u = u0 - k * .017
            if 0 < u < 1:
                x, y = line_(u)
                s = 1.15 - .5 * u
                g.rect(x - 17 * s, y - 21 * s, 34 * s, 19 * s, '#ffffff', width=2.6, r=4)
                g.rect(x - 12 * s, y - 16 * s, 24 * s, 7 * s, '#ffd88a', width=1, outline=False)
                g.glow(x, y - 10, 40 * s, '#ffd88a', .5)

    def slope(g):
        g.poly([(-520, 850), (0, 822), (700, 840), (1300, 822), (1900, 842), (2440, 826), (2440, 1400), (-520, 1400)], '#eef3f8', width=5, shade_k=.16)
        r = g.rng('prints')
        for i in range(46):
            x = -400 + i * 62
            g.ellipse(x, 905 + 9 * (i % 2) + r.uniform(-4, 4), 15, 6, '#a9b8cd', outline=False)
        for x, h in ((250, 560), (1690, 620)):
            g.line([(x, 868), (x + 10, 868 - h * .5), (x - 8, 868 - h)], 22, '#4a4252')
            for k in range(6):
                y = 868 - h * (.42 + .1 * k)
                for s_ in (-1, 1):
                    q = 150 - 17 * k
                    g.line([(x, y), (x + s_ * q, y - 70)], 8, '#4a4252')
                    g.line([(x + s_ * q * .3, y - 26), (x + s_ * q, y - 75)], 7, '#f6fafc')

    b.layer(.12, far)
    b.layer(.30, rail, live=True)
    b.layer(1., slope)


# ================================================================ sounds of its own
@shot('HC-SFX-952', 'One pull on the whistle, from the cab', 'WW3', -25., 'two reed notes, made for this film')
def pull(rng):
    n = secs(1.7)
    t = np.arange(n) / dsp.SR
    out = np.zeros(n)
    for f0, a in ((311., 1.), (392., .8), (466., .55)):
        f = f0 * curve(n, (0, .94), (.08, 1.), (.8, 1.), (1, .95)) * (1 + .003 * dsp.wander(rng, n, 9))
        ph = TAU * np.cumsum(f) / dsp.SR
        out += a * sum(np.sin(k * ph) / k ** 1.25 for k in range(1, 8))
    out = (out / 4 + .10 * dsp.bp(dsp.noise(rng, n), 900, 5200)) * np.interp(t, [0, .07, 1.25, 1.7], [0, 1, .92, 0])
    return dsp.space(dsp.lp(out, 4200), 'yard', -13)


@shot('HC-SFX-953', 'The whistle, from over the hill', 'WW3', -31., 'HC-SFX-952, far away')
def pull_far(rng):
    x = dsp.mono(pull(rng, dsp.SR))
    return dsp.space(dsp.lp(x, 1300), 'outdoor', -5)


@shot('HC-SFX-954', 'A saucepan falls on gravel', 'WW3', -25., 'thin aluminium, made for this film')
def clang(rng):
    out = np.zeros(secs(1.8))
    f = np.array([612., 1130., 1745., 2480., 3390., 4470.])
    for at, a in ((0, 1.), (.30, .5), (.47, .3), (.57, .18), (.64, .10)):
        k = secs(.9)
        dsp.add(out, a * modal(rng, k, f * rng.uniform(.99, 1.01), [.7, .5, .36, .25, .18, .12], [1, .8, .7, .5, .35, .2]), secs(at))
    return dsp.space(out, 'yard', -18)


@shot('HC-SFX-955', 'A long train brakes until it stands', 'WW3', -26., 'iron on iron, slower and slower, made for this film')
def brakes(rng):
    n = secs(7.)
    t = np.arange(n) / dsp.SR
    f = curve(n, (0, 1500), (.5, 1320), (.9, 1090), (1, 820)) * (1 + .012 * dsp.wander(rng, n, 6))
    ph = TAU * np.cumsum(f) / dsp.SR
    sq = (np.sin(ph) + .5 * np.sin(1.503 * ph) + .3 * np.sin(2.01 * ph)) * (.6 + .4 * dsp.wander(rng, n, 4))
    out = .20 * sq * np.interp(t, [0, 1.4, 5.6, 6.5, 7], [0, .7, 1, .5, 0]) + .5 * dsp.bp(dsp.noise(rng, n, -3), 90, 900) * np.interp(t, [0, 6.4, 7], [1, .2, 0])
    at, gap = .2, .30
    while at < 6.5:
        dsp.add(out, .8 * modal(rng, secs(.3), np.array([70., 118., 210.]), [.16, .1, .06], [1, .7, .4]) * (1 - at / 9), secs(at))
        at, gap = at + gap, gap * 1.13
    return dsp.space(out, 'yard', -16)


# ================================================================ the film
KID, HOLLIS, BRAM, PIP = 'HC-CHR-149', 'HC-CHR-952', 'HC-CHR-953', 'HC-CHR-958'
POT, POTQ, POT0, HAT, BLANKET, BLUEW, BLUE = 'HC-CHR-954', 'HC-CHR-970', 'HC-CHR-955', 'HC-CHR-956', 'HC-CHR-957', 'HC-CHR-150', 'HC-CHR-959'
BOX, LAMP, LEAF, WINGS = 'HC-CHR-911', 'HC-CHR-912', 'HC-CHR-913', 'HC-CHR-914'
V = dict(WREN='EN-30', TOBY='EN-29', QUINN='EN-33', PIP='EN-28', HOLLIS='EN-22', BRAM='EN-16', POT='EN-09', BLUE='EN-25', LAMP='EN-21', BOX='EN-13', RADIO='EN-08')
RAILS, WIND, STEPS = 'HC-SFX-170', 'HC-SFX-002', 'HC-SFX-037'
LULL, TENSE, LINK, YEARS, EMPTY, HOLD, NAMES = 'HC-MUS-059', 'HC-MUS-076', 'HC-MUS-078', 'HC-MUS-079', 'HC-MUS-069', 'HC-MUS-067', 'HC-MUS-080'
CRATE, SEAT, FLOOR = 'HC-PRP-006', 'HC-MOT-006', 'HC-MOT-009'
JUMP, HOP = 'HC-MOT-210', 'HC-MOT-156'


def dress(s, **q):
    """Which child of the set each key is."""
    s.d['shots'][0]['do'] = [_do((-1, k, 'set', {'kieu': str(v)})) for k, v in q.items()] + s.d['shots'][0]['do']
    return s


def car(id, title, out='dong', look='trung_tinh', **k):
    return Sc(id, title, 'HC-BG-023', look, 'hall', bg_opts=dict(ngoai=out, chay=True, **k)).amb(RAILS, -3)


def rest(s, seats=((560, 1), (1090, -1)), kinds=(6, 12), y=900):
    """Other children of carriage five, sitting about."""
    q = {}
    for i, ((x, f), k) in enumerate(zip(seats, kinds)):
        s.who(f'K{i}', KID, x, f, FLOOR, y=y, z=-6)
        q[f'K{i}'] = k
    return q


def window(s, i, sfx=(), j=None, **o):
    """Shot i of the scene is the view from the window."""
    s.vfx('HC-VFX-952', 0, 0, z=90, screen=True, t0=f'S{i}', t1=j or f'S{i + 1}', **o)


FULL = dict(on=None, at=(960, 540, 1.))


def s1():
    s = Sc('S1', 'It was not allowed to stop', 'HC-BG-118', 'ww3_ga_dem', 'outdoor', bg_opts=dict(doan=1, gio='chieu', mua='ha'))
    s.prop('HC-PRP-952', 960, 850, z=-60, at_=9., v=150., toa=6)
    for i, (c, x, f, b) in enumerate((('HC-CHR-016', 330, 1, 'HC-MOT-010'), ('HC-CHR-036', 480, 1, 'HC-MOT-010'), ('HC-CHR-026', 830, 1, 'HC-MOT-016'), ('HC-CHR-035', 1560, -1, 'HC-MOT-010'), ('HC-CHR-128', 1690, -1, 'HC-MOT-016'))):
        s.who(f'P{i}', c, x, f, b, y=884 + 4 * (i % 2), z=-20, emo='worried')
    s.who('HOLLIS', HOLLIS, 640, 1, 'stand', V['HOLLIS']).who('WREN', KID, 1260, -1, 'stand', V['WREN']).who('TOBY', KID, 1400, -1, 'stand', V['TOBY'], scale=.95)
    s.amb('HC-SFX-031', -4).amb(RAILS, -6).amb(WIND, -8).music(TENSE, -4, t0='S0', fade_in=2., fade_out=3.)
    s.shot('WS', on=None, at=(960, 560, 1.05), lines=[('KE', 'There was one rule about the white train. It was not allowed to stop.', dict(wait=1.2)), ('KE', 'Not even to let the children on.', dict(wait=.7))], sfx=[(.1, 'HC-SFX-012', -8)], post=.5)
    s.shot('MS', on='HOLLIS', lines=[('HOLLIS', "Quickly, please! It can't wait for you!", dict(wait=.3))], do=[(0, 'HOLLIS', 'emo', 'HC-MOT-056'), (.3, 'HOLLIS', 'gesture', 'HC-MOT-030')])
    s.shot('FS', on=['WREN', 'TOBY'], lines=[('KE', 'A hundred and twelve children got on at walking pace.', dict(wait=.4))], do=[(0, 'WREN', 'move', 1010, dict(dur=4.6, gait='HC-MOT-022')), (0, 'TOBY', 'move', 1140, dict(dur=4.6, gait='HC-MOT-022')), (0, 'WREN', 'emo', 'HC-MOT-056'), (0, 'TOBY', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='TOBY', lines=[('TOBY', "Where's Mum?", dict(wait=.4))], do=[(0, 'TOBY', 'face', 1), (0, 'TOBY', 'look', (1900, 560)), (0, 'TOBY', 'emo', 'HC-MOT-056')])
    s.shot('CU', on='WREN', lines=[('WREN', "She's... on the next one.", dict(wait=.9, tone='quiet'))], do=[(0, 'WREN', 'face', 1), (0, 'WREN', 'look', (1900, 560)), (1.2, 'WREN', 'look', 'TOBY'), (0, 'WREN', 'emo', 'HC-MOT-054')], post=.7)
    s.shot('WS', on=None, at=(960, 500, 1.), lines=[('KE', 'There was no next one.', dict(wait=.6))], do=[(0, 'WREN', 'hide', None), (0, 'TOBY', 'hide', None), (0, 'HOLLIS', 'hide', None)], post=5.4)
    s.card("The Train That Wasn't Allowed to Stop", 'an entirely fictional story', 'S5+2.6', 'E-.3', y=430)
    s.cut('train')
    return dress(s, WREN=0, TOBY=1)


def s2():
    s = car('S2', 'Quietmere')
    s.who('HOLLIS', HOLLIS, 720, 1, 'stand', V['HOLLIS']).who('QUINN', KID, 1000, -1, 'stand', V['QUINN']).who('TOBY', KID, 880, -1, FLOOR, V['TOBY'], y=916, z=8).who('WREN', KID, 1190, -1, 'stand', V['WREN'])
    q = rest(s, ((560, 1), (1330, -1), (470, 1)), (6, 12, 7))
    s.tell('Carriage five had thirty children, one teacher, and wet coats.', 'WS', at=(960, 580, 1.12))
    s.shot('MS', on=['HOLLIS', 'QUINN'], lines=[('HOLLIS', 'Both sides have promised. A white train, full of children. Nobody will touch it. As long as it keeps moving.', dict(wait=.4))], do=[(0, 'HOLLIS', 'emo', 'HC-MOT-062'), (0, 'HOLLIS', 'look', 'QUINN'), (0, 'QUINN', 'look', 'HOLLIS')])
    s.talk(('QUINN', 'And if it stops?', dict(emo='doubt', to='HOLLIS')), ('HOLLIS', "We are moving, Quinn. So we needn't think about stopping.", dict(emo='worried', to='QUINN', frame='CU', post=.8)), wide=None)
    s.talk(('TOBY', 'Where are we going?', dict(emo='calm', to='HOLLIS', frame='MCU')), ('HOLLIS', 'To Quietmere.', dict(emo='smile', to='TOBY', frame='MCU')), ('TOBY', 'Are there cows in Quietmere?', dict(emo='calm', to='HOLLIS', frame='CU')), ('HOLLIS', 'Yes. They... swim.', dict(emo='surprised', to='TOBY', frame='CU', wait=.7, post=1.)), wide=None, over=False)
    s.tell('That was the first thing that anybody knew about Quietmere.', 'MS', on=['TOBY', 'QUINN'], do=[(.2, 'TOBY', 'emo', 'HC-MOT-052'), (.4, 'QUINN', 'gesture', 'HC-MOT-037')], post=.5)
    return dress(s, QUINN=2, TOBY=1, WREN=0, **q)


def s3():
    s = car('S3', 'Gap-Tooth Bridge')
    s.who('WREN', KID, 850, 1, SEAT, V['WREN'], y=890).who('TOBY', KID, 1070, -1, SEAT, V['TOBY'], y=890)
    s.amb('HC-SFX-054', -14, t0='S1', t1='S3').music(LULL, -5, fade_in=1.5, fade_out=2.)
    s.tell("Nell was ten. When she didn't want to think, she counted things. That day, she counted bridges.", 'MS', on='WREN', do=[(0, 'WREN', 'look', (960, 420))])
    window(s, 1, bridge=True, gap_at=4.6, kids=(560, 760))
    s.shot('WS', **FULL, lines=[('KE', 'The first one had three arches, and one bar missing in the middle.', dict(wait=.6))], sfx=[(0, 'HC-SFX-099', -4, 0, 5.)], post=.8)
    s.talk(('WREN', 'One.', dict(emo='calm', frame='CU', act='write')), ('TOBY', "What's it called?", dict(emo='calm', to='WREN', frame='MCU')), ('WREN', 'Gap-Tooth Bridge.', dict(emo='smile', to='TOBY', frame='MCU')), wide=None, over=False)
    window(s, 5, season='summer', who=((HAT, 2.2, None, 'HC-MOT-052'),), kids=(560, 760))
    s.shot('WS', **FULL, lines=[('TOBY', "Who's he waving at?", dict(wait=1.6, space='room'))], post=.6)
    s.talk(('WREN', 'The train. People wave at trains.', dict(emo='calm', to='TOBY', frame='MS', post=.6)), wide=None, over=False)
    return dress(s, WREN=0, TOBY=1).cut('curtain')


def s4():
    s = car('S4', 'The man with the saucepan')
    s.who('TOBY', KID, 860, 1, SEAT, V['TOBY'], y=890).who('QUINN', KID, 1010, -1, 'stand', V['QUINN']).who('HOLLIS', HOLLIS, 1180, -1, 'stand', V['HOLLIS']).who('WREN', KID, 740, 1, SEAT, V['WREN'], y=890)
    s.music('HC-MUS-068', -5, fade_in=1., fade_out=2.)
    window(s, 0, who=((WINGS, 1.6, JUMP), (LAMP, 3.2), (BOX, 4.9), (LEAF, 6.4)), kids=(300, 520, 1300, 1500))
    s.shot('WS', **FULL, lines=[('KE', 'There were a lot of people along that line. And they were dressed very oddly.', dict(wait=.8))], post=.8)
    s.talk(('TOBY', 'Nell! A man with a saucepan on his head!', dict(emo='surprised', to='WREN', frame='MCU', act='point')), wide=None, over=False)
    window(s, 2, who=((POT, 1.7, JUMP), (BLANKET, 3.7)), kids=(300, 520, 760, 1300, 1500))
    s.shot('WS', **FULL, lines=[('QUINN', 'Everybody round here has gone mad.', dict(wait=.7, space='room'))], sfx=[(.2, 'HC-SFX-154', -14)], post=1.1)
    s.talk(('TOBY', "That lady's got a moustache.", dict(emo='doubt', to='QUINN', frame='CU')), ('QUINN', 'Some do.', dict(emo='calm', to='TOBY', frame='MCU')), ('HOLLIS', "Wave back, please. It's polite.", dict(emo='tender', to='TOBY', frame='MCU')), wide=None, over=False)
    s.tell("Miss Hollis didn't wave. She stood behind them, and looked at the floor.", 'MS', on='HOLLIS', do=[(0, 'HOLLIS', 'look', (1090, 960)), (0, 'HOLLIS', 'emo', 'HC-MOT-054')], post=.9)
    return dress(s, TOBY=1, QUINN=2, WREN=0)


def cabin(id, title, look='trung_tinh', **o):
    s = Sc(id, title, 'HC-BG-953', look, 'room', bg_opts=o)
    return s.prop('HC-PRP-956', 960, 142, z=20)


def s5():
    s = cabin('S5', 'Owls')
    s.who('BRAM', BRAM, 820, 1, 'stand', V['BRAM']).who('WREN', KID, 1240, -1, 'stand', V['WREN'])
    s.amb(RAILS, -2)
    s.tell('On the fourth night, Nell walked the whole length of the train, to ask the one person who had to know.', 'WS', at=(960, 540, 1.04), do=[(0, 'WREN', 'move', 1090, dict(dur=3., gait='HC-MOT-023'))])
    s.talk(('WREN', 'When do we get there?', dict(emo='worried', to='BRAM')), ('BRAM', "It's a long line.", dict(emo='tired', to='WREN')), ('WREN', 'How many bridges long?', dict(emo='firm', to='BRAM', frame='CU')), ('BRAM', "You're counting?", dict(emo='surprised', to='WREN', frame='CU', wait=.9)),
           ('BRAM', "Then count properly. And don't count out loud.", dict(emo='tender', to='WREN', frame='MCU', wait=.9, post=.7)), wide='MS')
    s.shot('AT', on=None, at=(960, 250, 2.), lines=[('KE', 'Above the window there were seven photographs of children. None of them were his.', dict(wait=.4))], post=.5)
    s.talk(('BRAM', 'Want to pull the whistle? One pull. Not two.', dict(emo='smile', to='WREN', frame='MS')), ('WREN', "What's two?", dict(emo='doubt', to='BRAM', frame='CU')), ('BRAM', "Two means something's wrong.", dict(emo='calm', to='WREN', frame='CU')), wide=None)
    s.shot('MS', on='WREN', dur=3.4, do=[(.2, 'WREN', 'look', (1130, 340)), (.5, 'WREN', 'gesture', 'HC-MOT-030'), (.9, 'WREN', 'emo', 'HC-MOT-052')], sfx=[(1., 'HC-SFX-952', 2)])
    s.shot('WS', on=None, at=(960, 480, 1.12), lines=[('KE', 'And far out in the dark, somebody cheered.', dict(wait=1.5))], sfx=[(.3, 'HC-SFX-151', -20, .3, 2.6)], do=[(1., 'WREN', 'look', (300, 400)), (1.2, 'WREN', 'emo', 'HC-MOT-059')])
    s.talk(('WREN', 'Who was that?', dict(emo='surprised', to='BRAM', frame='MCU')), ('BRAM', 'Owls.', dict(emo='calm', to='WREN', frame='CU', wait=.7, post=1.2)), wide=None)
    return dress(s, WREN=0)


def s6():
    s = car('S6', 'One leg out', 'dem', 'ww3_ga_dem')
    s.who('QUINN', KID, 1080, -1, 'HC-MOT-012', V['QUINN'], y=905, z=6).who('WREN', KID, 690, 1, SEAT, V['WREN'], y=890).who('TOBY', KID, 900, -1, SEAT, V['TOBY'], y=890)
    q = rest(s, ((560, 1), (1330, -1)), (9, 8))
    s.music(LULL, -4, fade_in=1.5, fade_out=3.)
    s.tell(['At night, everybody missed home in their own way.', "Quinn was twelve, and she couldn't stand small children."], 'WS', at=(940, 600, 1.2))
    s.tell('She slept with one leg out, so that none of them could roll into the gangway.', 'MS', at=(1080, 800, 2.1), post=.9)
    s.talk(('TOBY', 'Did Mum go over Gap-Tooth Bridge?', dict(emo='tired', to='WREN', tone='quiet', frame='MCU')), ('WREN', "She'll have to. There's only one line.", dict(emo='tender', to='TOBY', tone='quiet', frame='MCU')), ('TOBY', "Then she'll see where we've been.", dict(emo='smile', to='WREN', tone='quiet', frame='CU')), ('WREN', 'Go to sleep.', dict(emo='sad', to='TOBY', tone='quiet', frame='CU', wait=.7, post=1.4)), wide=None, over=False)
    return dress(s, QUINN=2, WREN=0, TOBY=1, **q).cut('train')


def s7():
    s = car('S7', 'Twenty-one')
    s.who('WREN', KID, 880, 1, SEAT, V['WREN'], y=890).who('QUINN', KID, 1090, -1, 'stand', V['QUINN'])
    s.tell('They crossed twenty bridges. Nell gave every one of them a name. A week after the first, the light came through the window in a way that she knew.', 'MS', on='WREN', do=[(4.6, 'WREN', 'emo', 'HC-MOT-061'), (4.6, 'WREN', 'look', (960, 420))])
    window(s, 1, season='autumn', bridge=True, gap_at=2.8, kids=(700,))
    s.shot('WS', **FULL, dur=5., sfx=[(0, 'HC-SFX-099', -3, 0, 5.)])
    s.talk(('WREN', 'Twenty-one.', dict(emo='calm', frame='CU')), ('WREN', 'No. One.', dict(emo='afraid', frame='CU', tone='quiet', wait=1.1, post=.7)), ('QUINN', 'What are you muttering?', dict(emo='tired', to='WREN', frame='MCU')), ('WREN', 'Could there be two bridges with the same tooth missing?', dict(emo='worried', to='QUINN', frame='MS')), ('QUINN', 'If the same idiot built them.', dict(emo='calm', to='WREN', frame='CU', post=.9)), wide=None, over=False)
    s.music(TENSE, -7, t0='S1', fade_in=1., fade_out=2.)
    return dress(s, WREN=0, QUINN=2).cut('chalk')


def s8():
    s = car('S8', 'Ahead of us', 'dem', 'ww3_ga_dem')
    s.prop('HC-PRP-120', 640, 896, z=-14, cau=21, nha=1., vay=0., giay_=0.)
    s.who('HOLLIS', HOLLIS, 880, 1, 'stand', V['HOLLIS']).who('WREN', KID, 1130, -1, 'stand', V['WREN']).who('TOBY', KID, 720, -1, FLOOR, y=916, z=8)
    q = rest(s, ((560, 1), (460, 1)), (12, 10), y=912)
    s.vfx('HC-VFX-953', 0, 0, z=90, screen=True, t0='S0', t1='S1', mode='quietmere')
    s.shot('WS', **FULL, lines=[('KE', 'By then, Quietmere had swimming cows, a lake of soup, and a tree that grew socks. The little ones added something every evening.', dict(wait=.6))], sfx=[(.4, 'HC-SFX-144', -6), (3.4, 'HC-SFX-144', -7)], post=.8)
    s.talk(('WREN', 'Miss? Which way is Quietmere?', dict(emo='doubt', to='HOLLIS')), ('HOLLIS', 'Ahead of us.', dict(emo='smile', to='WREN')), ('WREN', 'If you go ahead for long enough, can it turn into behind?', dict(emo='firm', to='HOLLIS', frame='CU')), wide='MS')
    s.shot('CU', on='HOLLIS', dur=2.4, do=[(.4, 'HOLLIS', 'emo', 'HC-MOT-057'), (.6, 'HOLLIS', 'look', (960, 960))], sfx=[(.5, 'HC-SFX-126', -12)])
    s.talk(('HOLLIS', 'Nell. Have you still got your chalk?', dict(emo='worried', to='WREN', frame='MCU', tone='quiet')), ('WREN', 'Yes, Miss.', dict(emo='worried', to='HOLLIS', frame='CU')), ('HOLLIS', 'Lend me a piece. I promised them a harbour tonight.', dict(emo='tears', to='WREN', frame='CU', tone='quiet', post=1.6)), wide=None)
    return dress(s, WREN=0, TOBY=1, **q)


def s9():
    s = car('S9', 'It takes talent to miss a bridge')
    s.who('QUINN', KID, 1010, -1, 'stand', V['QUINN']).who('WREN', KID, 790, 1, 'stand', V['WREN'], hold={'n': 'HC-PRP-957'})
    s.music('HC-MUS-068', -6, fade_in=1., fade_out=2.)
    s.tell('Nell wanted to be sure. Quinn gave up her red hair ribbon. Nell had a stone.', 'MS', on=['WREN', 'QUINN'])
    s.talk(('QUINN', "And if it's still there next week?", dict(emo='doubt', to='WREN')), ('WREN', "Then we're going round in a circle.", dict(emo='firm', to='QUINN')), ('QUINN', "And if it isn't?", dict(emo='doubt', to='WREN', frame='CU')), ('WREN', 'Then there are two bridges with bad teeth.', dict(emo='calm', to='QUINN', frame='MCU')), wide=None)
    s.shot('MS', on=['WREN', 'QUINN'], lines=[('KE', 'The first week, they missed the bridge. The second week, they missed the bridge.', dict(wait=.4)), ('KE', 'Quinn said that it took talent to miss a bridge.', dict(wait=.4))], do=[(.4, 'WREN', 'gesture', 'HC-MOT-028'), (0, 'WREN', 'look', (960, 420)), (3.4, 'WREN', 'gesture', 'HC-MOT-028'), (5.8, 'WREN', 'gesture', 'HC-MOT-041'), (5.8, 'QUINN', 'look', 'WREN'), (5.8, 'QUINN', 'emo', 'HC-MOT-052')], post=.4)
    return dress(s, QUINN=2, WREN=0).cut('ink')


def s10():
    s = Sc('S10', 'The third week', 'HC-BG-117', 'trung_tinh', 'outdoor', bg_opts=dict(mua='thu', thieu_thanh=True, vai_do=True))
    s.amb(WIND, -2).amb('HC-SFX-118', -8)
    s.shot('WS', on=None, at=(840, 480, 1.18), lines=[('KE', 'The third week, it caught.', dict(wait=1.2))], sfx=[(.1, 'HC-SFX-016', -12, -.4, 4.)], cam=PUSH, post=2.2)
    return s


def s11():
    s = car('S11', 'Four seconds')
    s.who('TOBY', KID, 840, 1, SEAT, V['TOBY'], y=890).who('WREN', KID, 1070, -1, SEAT, V['WREN'], y=890)
    s.tell("There was one who never dressed up. She stood just past the bridge, by the crossing gate, in a blue scarf. She didn't jump.", 'MS', on='WREN', do=[(0, 'WREN', 'look', (960, 420))])
    window(s, 1, season='autumn', who=((BLUEW, 3.4, None, 'HC-MOT-062'),), kids=(1480,), v=360.)
    s.shot('WS', **FULL, dur=7., lines=[('WREN', 'One... two... three... four.', dict(wait=1.6, tone='quiet', space='room', say='One. . . two. . . three. . . four.'))])
    s.tell('She only put up one hand, not very high, as if she might be disturbing someone.', 'MCU', on='WREN', do=[(0, 'WREN', 'look', (960, 420)), (0, 'WREN', 'emo', 'HC-MOT-064')], post=.4)
    s.talk(('TOBY', "The blue lady's waving at you.", dict(emo='calm', to='WREN', frame='MCU')), ('WREN', "I don't know her.", dict(emo='doubt', to='TOBY', frame='CU')), ('TOBY', "So wave. Then you'll know her.", dict(emo='smile', to='WREN', frame='CU', post=1.4)), wide=None, over=False)
    s.d['amb'][0]['gain'] = -8
    return dress(s, TOBY=1, WREN=0).cut('snow')


def s12():
    s = car('S12', 'The ribbon', look='ww1_binh_minh')
    s.who('WREN', KID, 860, 1, 'stand', V['WREN']).who('QUINN', KID, 1060, -1, 'stand', V['QUINN'])
    q = rest(s, ((560, -1), (460, 1), (1330, 1)), (6, 12, 9), y=912)
    s.tell('The week it snowed, Nell and Quinn were at the window before anybody else was awake.', 'MS', on=['WREN', 'QUINN'], do=[(0, 'WREN', 'look', (960, 420)), (0, 'QUINN', 'look', (960, 420))])
    window(s, 1, season='winter', bridge=True, gap_at=2.8, rag=True, kids=(720, 1180))
    s.shot('WS', **FULL, dur=5.6, sfx=[(0, 'HC-SFX-099', -5, 0, 5.4)])
    s.talk(('QUINN', "That's my ribbon.", dict(emo='afraid', frame='CU', tone='quiet', wait=.7, post=1.)), ('QUINN', "There isn't anywhere to get to, is there?", dict(emo='tears', to='WREN', frame='MS', tone='quiet')), ('WREN', "Don't cry. You're the oldest.", dict(emo='worried', to='QUINN', frame='MCU')), ('QUINN', "Who's crying? There's a draught.", dict(emo='firm', to='WREN', frame='CU', post=.8)), wide=None, over=False)
    s.tell('Behind them, the little ones were arguing about how deep the soup was.', 'WS', at=(900, 620, 1.35), sfx=[(.2, 'HC-SFX-056', -12, -.3, 4.)], post=1.)
    s.music(EMPTY, -4, t0='S1+2.6', fade_in=2., fade_out=3.)
    return dress(s, WREN=0, QUINN=2, **q)


def s13():
    s = cabin('S13', 'One sentence')
    s.who('BRAM', BRAM, 820, 1, 'stand', V['BRAM']).who('WREN', KID, 1090, -1, 'stand', V['WREN'])
    s.amb(RAILS, -3)
    s.talk(('WREN', "It's a circle.", dict(emo='firm', to='BRAM')), ('BRAM', "I told you not to count out loud.", dict(emo='sad', to='WREN', post=.8)), wide='MS')
    s.vfx('HC-VFX-954', 0, 0, z=90, screen=True, t0='S2', t1='S3')
    s.shot('WS', **FULL, lines=[('BRAM', 'They signed one sentence. As long as the train is moving, nobody fires.', dict(wait=.6, space='room')), ('BRAM', "Wherever it stops, it's standing on somebody's land.", dict(wait=.5, space='room'))], sfx=[(.1, 'HC-SFX-124', -6)], post=1.1)
    s.talk(('WREN', 'So when do we stop?', dict(emo='worried', to='BRAM', frame='MCU')), ('BRAM', "When they've finished being angry.", dict(emo='tired', to='WREN', frame='MCU')), ('WREN', 'Do grown-ups stay angry for long?', dict(emo='doubt', to='BRAM', frame='CU')), ('BRAM', "Longer than my fuel lasts. That's why I drive slowly.", dict(emo='tired', to='WREN', frame='CU', post=.8)),
           ('WREN', 'Does Miss Hollis know?', dict(emo='worried', to='BRAM', frame='MS')), ('BRAM', 'Everybody over four feet tall knows.', dict(emo='calm', to='WREN', frame='MCU')), ('WREN', "I'm four foot two.", dict(emo='firm', to='BRAM', frame='CU', wait=.8)), ('BRAM', "Well. Now you know.", dict(emo='tender', to='WREN', frame='CU', wait=.8, post=1.4)), wide=None)
    s.music(TENSE, -7, t0='S2', t1='S4', fade_in=1., fade_out=2.)
    return dress(s, WREN=0).cut('lights')


def s14():
    s = car('S14', 'Gap-Tooth Two')
    s.who('PIP', PIP, 880, 1, 'stand', V['PIP']).who('WREN', KID, 1090, -1, 'stand', V['WREN']).who('QUINN', KID, 1230, -1, 'stand', V['QUINN']).who('TOBY', KID, 760, 1, FLOOR, V['TOBY'], y=916, z=8).who('HOLLIS', HOLLIS, 620, 1, 'stand', V['HOLLIS'])
    q = rest(s, ((1360, -1), (500, 1)), (12, 6))
    s.talk(('PIP', 'Nell? Why have we been over Gap-Tooth Bridge again?', dict(emo='doubt', to='WREN')), wide='MS')
    s.tell('Nobody in carriage five moved.', 'WS', at=(930, 600, 1.2), do=[(0, 'HOLLIS', 'emo', 'HC-MOT-057'), (0, 'QUINN', 'emo', 'HC-MOT-057')], post=1.2)
    s.hush('CU', 'HOLLIS', 1.5, emo='afraid')
    s.talk(('WREN', "That wasn't Gap-Tooth. That was Gap-Tooth Two.", dict(emo='calm', to='PIP', frame='CU', wait=.9)), ('WREN', 'They built seven of them. It was cheaper.', dict(emo='calm', to='PIP', frame='MCU')), ('QUINN', "It's true. My dad builds bridges. There's always a bit missing.", dict(emo='firm', to='PIP', frame='MCU', wait=.6)), ('TOBY', "Then we're nearly there!", dict(emo='smile', to='WREN', frame='MCU')), wide=None, over=False)
    s.tell('Miss Hollis sat down for the first time since summer.', 'MS', on='HOLLIS', do=[(.3, 'HOLLIS', 'gesture', 'HC-MOT-041'), (0, 'HOLLIS', 'emo', 'HC-MOT-055')], post=1.)
    return dress(s, WREN=0, QUINN=2, TOBY=1, **q).cut('chalk')


def s15():
    s = car('S15', 'The same boots', 'dem', 'ww3_ga_dem')
    s.prop('HC-PRP-120', 640, 896, z=-14, cau=33, nha=1., vay=1., giay_=0.)
    s.who('WREN', KID, 880, 1, 'stand', V['WREN']).who('QUINN', KID, 1090, -1, 'stand', V['QUINN']).who('PIP', PIP, 1330, -1, FLOOR, V['PIP'], y=905)
    s.music(HOLD, -5, fade_in=1., fade_out=2.)
    s.vfx('HC-VFX-953', 0, 0, z=90, screen=True, t0='S0', t1='S1', mode='boots', boots=7.6)
    s.shot('WS', **FULL, lines=[('KE', 'Nell drew the people from outside. The hat. The saucepan. The lady with the moustache.', dict(wait=.5)), ('KE', 'She drew them all the way down to the ground. And there she stopped.', dict(wait=.4))], sfx=[(.3, 'HC-SFX-144', -6), (3., 'HC-SFX-144', -7), (7.7, 'HC-SFX-144', -5)], post=1.4)
    s.talk(('WREN', 'Same boots.', dict(emo='surprised', to='QUINN', frame='CU', tone='quiet')), ('QUINN', 'One man got ahead of a train? Three times?', dict(emo='doubt', to='WREN', frame='MS')), ('WREN', 'The train goes round. He goes across.', dict(emo='firm', to='QUINN', frame='MCU')), ('QUINN', "Who's got time for that?", dict(emo='doubt', to='WREN', frame='MCU', post=.6)), wide=None, over=False)
    s.tell("Nell looked at the saucepan man's ears. Then she looked along the carriage.", 'MS', on='WREN', do=[(0, 'WREN', 'face', -1), (0, 'WREN', 'look', (640, 640)), (2.7, 'WREN', 'face', 1), (2.9, 'WREN', 'look', 'PIP'), (3., 'WREN', 'emo', 'HC-MOT-059')], post=.6)
    s.talk(('WREN', "Pip? Do your dad's ears stick out?", dict(emo='worried', to='PIP', frame='MCU', tone='quiet')), ('PIP', 'Like a jug! How did you know?', dict(emo='smile', to='WREN', frame='CU', post=1.8)), wide=None, over=False)
    return dress(s, WREN=0, QUINN=2)


def s16():
    s = Sc('S16', 'The other side of the glass', 'HC-BG-955', 'trung_tinh', 'outdoor')
    s.who('POT', POTQ, 860, 1, 'stand', V['POT']).who('LAMP', LAMP, 1060, -1, 'stand', V['LAMP']).who('BOX', BOX, 1200, -1, 'stand', V['BOX']).who('LEAF', LEAF, 640, 1, 'stand').who('WINGS', WINGS, 470, 1, 'stand').who('BLUE', BLUE, 1420, -1, 'stand', V['BLUE'])
    s.amb(WIND, -1)
    s.vfx('HC-VFX-003', 0, 0, z=60, screen=True)
    s.shot('WS', on=None, at=(900, 560, 1.12), lines=[('KE', 'This is what it looked like from the other side of the glass.', dict(wait=2.2))], do=[(0, k, 'emo', 'HC-MOT-052') for k in ('POT', 'LAMP', 'BOX', 'LEAF', 'WINGS')] + [(0, k, 'gesture', 'HC-MOT-039') for k in ('LEAF', 'BOX')] + [(0, 'POT', 'base', JUMP), (0, 'WINGS', 'base', JUMP)], sfx=[(.1, 'HC-SFX-099', -6, 0, 6.)], post=1.4)
    s.shot('FS', on=['POT', 'LAMP'], dur=3.6, do=[(0, 'POT', 'base', 'HC-MOT-010'), (0, 'WINGS', 'base', 'HC-MOT-010')] + [(.4 + .2 * i, k, 'emo', 'HC-MOT-060') for i, k in enumerate(('POT', 'LAMP', 'BOX', 'LEAF', 'WINGS'))] + [(.9, 'POT', 'gesture', 'HC-MOT-041')], sfx=[(1.4, 'HC-SFX-157', -6)])
    s.talk(('POT', "Quick! Forty minutes till it comes round the hill! Who's got the blanket?", dict(emo='worried', to='LAMP', frame='MS')), ('LAMP', 'Did he smile?', dict(emo='worried', to='BOX', frame='MCU')), ('BOX', 'He smiled. Did he look thinner?', dict(emo='tender', to='LAMP', frame='MCU')), ('LAMP', "I couldn't see. I was jumping.", dict(emo='tears', to='BOX', frame='CU', post=1.4)),
           ('BLUE', "Go on without me. It's my leg. I'll do the crossing.", dict(emo='calm', to='POT', frame='MCU', post=.5)), wide=None, over=False)
    return s.cut('snow')


def s17():
    s = Sc('S17', 'Over the hill', 'HC-BG-954', 'trung_tinh', 'outdoor')
    for i, (k, c, x) in enumerate((('POT', POTQ, 1640), ('LAMP', LAMP, 1790), ('BOX', BOX, 1940), ('LEAF', LEAF, 2080), ('WINGS', WINGS, 2210))):
        s.who(k, c, x, -1, 'stand', V.get(k), y=900 + 6 * (i % 2), hold={'n': 'HC-PRP-157'} if k in ('BOX', 'WINGS') else None)
    s.amb(WIND, 0).amb(STEPS, -8, t1='S2')
    s.vfx('HC-VFX-003', 0, 0, z=60, screen=True)
    run = [(0, k, 'move', x, dict(dur=11.5, gait='HC-MOT-026')) for k, x in (('POT', 520), ('LAMP', 690), ('BOX', 860), ('LEAF', 1010), ('WINGS', 1160))]
    s.shot('WS', on=None, at=(960, 580, 1.08), lines=[('KE', 'The train took the long way round. On foot, over the top, you could meet it three or four times a week. If you ran.', dict(wait=.8))], do=run, post=.5)
    s.shot('MS', on=None, at=(780, 700, 1.75), lines=[('KE', "They had sold their good coats by then. So they dressed up. A child who is looking at a saucepan doesn't look at how thin the face is.", dict(wait=.4))], post=1.)
    s.shot('MS', on='POT', dur=4.6, do=[(.9, 'POT', 'look', (1500, 420)), (.9, 'POT', 'face', 1), (1.2, 'POT', 'emo', 'HC-MOT-059')], sfx=[(.5, 'HC-SFX-953', 3)])
    s.talk(('POT', "One whistle! They're all right! They're all right!", dict(emo='smile', to='LAMP', frame='MCU', sfx=[('L0e', 'HC-SFX-151', -14, 0, 2.6)], post=1.6)), wide=None, over=False)
    s.music(YEARS, -3, t0='S1', fade_in=2., fade_out=3.)
    return s


def s18():
    s = car('S18', 'Two names left', 'dem', 'ww3_ga_dem')
    s.prop('HC-PRP-120', 640, 896, z=-14, cau=35, nha=1., vay=1., giay_=1.)
    s.who('WREN', KID, 880, 1, SEAT, V['WREN'], y=890).who('TOBY', KID, 1060, -1, 'HC-MOT-012', V['TOBY'], y=905)
    s.vfx('HC-VFX-953', 0, 0, z=90, screen=True, t0='S0', t1='S1', mode='pairs')
    s.shot('WS', **FULL, lines=[('KE', 'It took Nell three nights to work out who belonged to whom.', dict(wait=.4)), ('KE', 'A hundred and ten children had somebody out there.', dict(wait=.3)), ('KE', "And one blue scarf didn't belong to anybody.", dict(wait=1.))], sfx=[(.5, 'HC-SFX-144', -7), (2.4, 'HC-SFX-144', -8)], post=1.3)
    s.shot('MCU', on='WREN', lines=[('WREN', "Mum's fast. If she was out there, she would have got here by now.", dict(wait=1.2, tone='quiet'))], do=[(0, 'WREN', 'look', (640, 640)), (0, 'WREN', 'emo', 'HC-MOT-054')], post=1.6)
    s.talk(('TOBY', 'Nell? Has Mum waved yet?', dict(emo='tired', to='WREN', tone='quiet', frame='MCU')), wide=None, over=False)
    s.hush('CU', 'WREN', 2.4, emo='tears')
    s.talk(('WREN', 'Yes. You were asleep.', dict(emo='tender', to='TOBY', tone='quiet', frame='CU', post=2.8)), wide=None, over=False)
    s.d['amb'][0]['gain'] = -8
    return dress(s, WREN=0, TOBY=1).cut('breath')


def s19():
    s = car('S19', 'A new rule')
    s.who('WREN', KID, 900, 1, 'stand', V['WREN']).who('PIP', PIP, 1100, -1, 'stand', V['PIP'], hold={'n': 'HC-PRP-953'}).who('QUINN', KID, 760, 1, 'stand', V['QUINN']).who('HOLLIS', HOLLIS, 1330, -1, 'stand', V['HOLLIS'])
    q = rest(s, ((620, 1), (500, 1)), (12, 6))
    s.music(LINK, -4, fade_in=1., fade_out=2.)
    s.tell('Then it was spring, and carriage five had a new rule.', 'WS', at=(940, 590, 1.18))
    s.talk(('WREN', 'Pip, window three. Ten past ten. Hold your picture up high.', dict(emo='firm', to='PIP')), ('PIP', 'Why do I have to show it to the saucepan man?', dict(emo='doubt', to='WREN')), ('WREN', 'He likes pictures. He likes yours best.', dict(emo='tender', to='PIP', frame='CU')), ('QUINN', 'And which window is yours?', dict(emo='worried', to='WREN', frame='MCU')),
           ('WREN', "I'm in charge. People in charge don't sit at windows.", dict(emo='calm', to='QUINN', frame='MCU', post=.8)), wide='MS')
    s.tell('Miss Hollis went behind the curtain for a moment. She came back with her apron on inside out.', 'MS', at=(1360, 690, 1.7), do=[(.2, 'HOLLIS', 'emo', 'HC-MOT-055'), (.6, 'HOLLIS', 'face', 1), (.7, 'HOLLIS', 'move', 1660, dict(dur=1.8, gait='HC-MOT-017')), (4., 'HOLLIS', 'face', -1), (4., 'HOLLIS', 'move', 1390, dict(dur=1.6, gait='HC-MOT-017')), (4.2, 'HOLLIS', 'emo', 'HC-MOT-052')], post=.6)
    return dress(s, WREN=0, QUINN=2, **q)


def s20():
    s = Sc('S20', 'Ten past ten', 'HC-BG-118', 'trung_tinh', 'outdoor', bg_opts=dict(doan=4, gio='sang', mua='ha'))
    s.who('POT', POT, 820, 1, 'stand', V['POT']).who('POT0', POT0, 820, 1, 'stand', hidden=True).who('LAMP', LAMP, 1060, -1, 'stand').who('WINGS', WINGS, 600, 1, 'stand')
    s.prop('HC-PRP-952', 960, 850, z=-60, at_=3.4, v=760., toa=4)
    s.prop('HC-PRP-954', 905, 900, z=12, t0='S1+1.2', fall=1.)
    s.amb('HC-SFX-112', -4).amb(WIND, -8)
    s.shot('WS', on=None, at=(900, 560, 1.14), lines=[('KE', 'At ten past ten, the saucepan man forgot to jump.', dict(wait=3.6))], do=[(0, 'POT', 'base', JUMP), (0, 'WINGS', 'base', JUMP), (0, 'LAMP', 'gesture', 'HC-MOT-039'), (0, 'POT', 'emo', 'HC-MOT-052'), (2.9, 'POT', 'base', 'HC-MOT-010'), (2.9, 'POT', 'emo', 'HC-MOT-059'), (5.6, 'WINGS', 'base', 'HC-MOT-010')], sfx=[(.1, 'HC-SFX-099', -5, 0, 6.)], post=.7)
    s.shot('MS', on=None, at=(840, 700, 2.), dur=4.6, do=[(1.2, 'POT', 'hide', None), (1.2, 'POT0', 'show', None), (1.2, 'POT0', 'look', (1500, 560)), (1.2, 'POT0', 'emo', 'HC-MOT-055')], sfx=[(1.55, 'HC-SFX-954', 2)])
    s.hush('CU', 'POT0', 2.8, emo='tears')
    return s.cut('curtain')


def s21():
    s = car('S21', 'Since the boots')
    s.who('PIP', PIP, 800, 1, SEAT, V['PIP'], y=890).who('WREN', KID, 1030, -1, SEAT, V['WREN'], y=890).who('HOLLIS', HOLLIS, 1220, -1, 'stand', V['HOLLIS'])
    s.talk(('PIP', "He dropped his saucepan. Didn't he like it?", dict(emo='worried', to='WREN')), ('WREN', 'He liked it very much.', dict(emo='tender', to='PIP', post=.9)), wide='MS', over=False)
    s.talk(('HOLLIS', 'How long have you known?', dict(emo='worried', to='WREN', tone='quiet', frame='MS')), ('WREN', "Since the boots. Don't tell the little ones, Miss. They'd break the doors.", dict(emo='firm', to='HOLLIS', tone='quiet', frame='MCU')), ('HOLLIS', 'I was told not to tell you.', dict(emo='tears', to='WREN', tone='quiet', frame='CU', post=1.6)), wide=None, over=False)
    return dress(s, WREN=0)


def s22():
    s = car('S22', 'Window five')
    s.who('TOBY', KID, 840, 1, SEAT, V['TOBY'], y=890).who('WREN', KID, 1070, -1, SEAT, V['WREN'], y=890)
    s.tell('And that same week, the woman in the blue scarf had brought a plank.', 'MS', on=['TOBY', 'WREN'], do=[(0, 'WREN', 'look', (960, 420)), (0, 'TOBY', 'look', (960, 420)), (1.6, 'WREN', 'emo', 'HC-MOT-059')])
    s.talk(('TOBY', 'What did it say?', dict(emo='surprised', to='WREN', frame='MCU')), ('WREN', 'I was too slow. Next week.', dict(emo='worried', to='TOBY', frame='CU')), wide=None, over=False)
    s.tell('Nell waited seven days for four seconds.', 'CU', on='WREN', do=[(0, 'WREN', 'look', (960, 420))], post=.4)
    window(s, 4, season='spring', who=((BLUEW, 3.2, None, 'HC-MOT-052'),), sign=('HELLO', 'WINDOW FIVE'), kids=(420, 1500), v=300.)
    s.shot('WS', **FULL, dur=7.2, lines=[('WREN', 'It says... Hello, window five.', dict(wait=2.4, space='room'))])
    s.talk(('TOBY', "That's you!", dict(emo='smile', to='WREN', frame='MCU')), wide=None, over=False)
    s.hush('CU', 'WREN', 2.6, emo='tender')
    s.music(LULL, -4, t0='S3', fade_in=1.5, fade_out=3.)
    s.d['amb'][0]['gain'] = -6
    return dress(s, TOBY=1, WREN=0)


def s23():
    s = cabin('S23', 'One more sentence', flash=False)
    s.who('BRAM', BRAM, 820, 1, 'stand', V['BRAM']).who('WREN', KID, 1090, -1, 'stand', V['WREN'], hidden=True)
    s.amb(RAILS, -4).amb('HC-SFX-021', -8, t0='S1')
    s.tell('One night in summer, the edge of the sky stayed dark. No flashes. Then the radio read out one sentence.', 'WS', at=(960, 480, 1.08), do=[(4.5, 'BRAM', 'emo', 'HC-MOT-064')])
    s.shot('MCU', on='BRAM', lines=[('RADIO', 'White train, you may stop.', dict(wait=.8))], sfx=[(.1, 'HC-SFX-057', -10, 0, 1.2)], do=[('L0e', 'BRAM', 'emo', 'HC-MOT-059')], post=1.6)
    s.tell("Mr. Bram took his hand off the lever. He didn't seem to know where to put it.", 'MS', on='BRAM', do=[(.4, 'BRAM', 'gesture', 'HC-MOT-027'), (2.6, 'BRAM', 'gesture', 'HC-MOT-206')], post=.6)
    s.talk(('BRAM', 'They say I can stop.', dict(emo='worried', to='WREN', do=[(-.1, 'WREN', 'show', None)])), ('WREN', 'Where?', dict(emo='surprised', to='BRAM')), ('BRAM', "Anywhere. That's why I'm asking you. I only know how to keep going.", dict(emo='tender', to='WREN', frame='CU')), wide='MS')
    s.hush('CU', 'WREN', 2.2, emo='doubt')
    s.talk(('WREN', 'Gap-Tooth Bridge.', dict(emo='smile', to='BRAM', frame='CU', post=1.2)), wide=None, over=False)
    return dress(s, WREN=0)


def s24():
    s = Sc('S24', 'The brakes', 'HC-BG-118', 'ww1_binh_minh', 'outdoor', bg_opts=dict(doan=3, gio='chieu', mua='ha'))
    s.prop('HC-PRP-952', 1300, 850, z=-60, slow=7., v=700., toa=5)
    s.amb('HC-SFX-041', -7).amb('HC-SFX-021', -12)
    s.shot('WS', on=None, at=(960, 540, 1.05), lines=[('KE', 'It took a mile and a half to stop. And then came a sound that some of the small ones had never slept through.', dict(wait=3.))], sfx=[(.1, 'HC-SFX-955', 0)], post=.3)
    return s


def s25():
    s = Sc('S25', 'Nothing', 'HC-BG-023', 'ww1_binh_minh', 'hall', bg_opts=dict(ngoai='dong', chay=False))
    s.who('TOBY', KID, 900, 1, 'stand', V['TOBY']).who('WREN', KID, 1050, -1, 'stand', V['WREN']).who('BRAM', BRAM, 1430, -1, 'stand', V['BRAM'], hidden=True).who('PIP', PIP, 620, 1, FLOOR, y=905)
    q = rest(s, ((500, 1), (740, -1)), (12, 6), y=908)
    s.shot('WS', on=None, at=(960, 580, 1.12), lines=[('KE', 'Nothing.', dict(wait=1.6))], do=[(.4, 'TOBY', 'look', (960, 960)), (.6, 'TOBY', 'emo', 'HC-MOT-057')], post=1.6)
    s.talk(('TOBY', "Nell! The train's dead!", dict(emo='afraid', to='WREN', frame='MCU')), ('WREN', "It isn't dead. It's asleep. It's been up all year.", dict(emo='tender', to='TOBY', frame='MCU', post=.8)), wide=None, over=False)
    s.shot('MS', on='BRAM', lines=[('BRAM', "Open the door for me, would you? My hands won't.", dict(wait=.5))], do=[(-.1, 'BRAM', 'show', None), (0, 'BRAM', 'emo', 'HC-MOT-055'), (0, 'BRAM', 'look', 'WREN')], sfx=[('E-.7', 'HC-SFX-165', -2)], post=1.4)
    return dress(s, TOBY=1, WREN=0, **q)


def by_the_gate(id, title, look='trung_tinh', gio='sang', mo=1.):
    s = Sc(id, title, 'HC-BG-118', look, 'outdoor', bg_opts=dict(doan=2, gio=gio, mua='ha'))
    s.prop('HC-PRP-119', 960, 850, z=-60, kieu='ngang', toa=3, tre=.0, mo=mo)
    return s.amb('HC-SFX-112', -5).amb('HC-SFX-021', -10)


def s26():
    s = by_the_gate('S26', 'Out of time')
    s.who('PIP', PIP, 900, 1, 'stand', V['PIP']).who('POT', POTQ, 1130, -1, 'stand', V['POT']).who('POT0', POT0, 1130, -1, 'stand', V['POT'], hidden=True)
    s.who('LAMP', LAMP, 1560, -1, 'stand').who('K0', KID, 1450, 1, 'stand').who('BOX', BOX, 420, 1, 'stand').who('K1', KID, 540, -1, 'stand').who('HOLLIS', HOLLIS, 720, 1, 'stand', V['HOLLIS'], hidden=True)
    s.tell('Word had gone over the hill faster than the train. They were all there, in their saucepans and their lampshades. And for once, nobody had to run.', 'WS', at=(960, 560, 1.08), do=[(0, 'LAMP', 'emo', 'HC-MOT-055'), (0, 'BOX', 'emo', 'HC-MOT-055')])
    s.prop('HC-PRP-954', 905, 902, z=14, t0='S4')
    s.tell('The saucepan man stood in front of Pip, and did the only thing he could think of.', 'WS', at=(1010, 650, 1.55), do=[(0, 'POT', 'look', 'PIP'), (0, 'PIP', 'look', 'POT'), (2.6, 'POT', 'base', JUMP), (0, 'POT', 'emo', 'HC-MOT-056')], sfx=[(4., STEPS, -8, 0, 1.6)], post=1.6)
    s.shot('CU', on='PIP', dur=4.2, do=[(.2, 'PIP', 'look', (1130, 900)), (1.8, 'PIP', 'look', (1130, 470)), (2.4, 'PIP', 'emo', 'HC-MOT-059'), (0, 'POT', 'base', 'HC-MOT-010')])
    s.shot('MS', on=['PIP', 'POT0'], dur=3.4, do=[(.2, 'PIP', 'move', 1000, dict(dur=.8, gait='HC-MOT-017')), (1.1, 'PIP', 'gesture', 'HC-MOT-039'), (1.7, 'POT', 'hide', None), (1.7, 'POT0', 'show', None), (1.7, 'POT0', 'emo', 'HC-MOT-055'), (1.7, 'POT0', 'look', 'PIP'), (1.7, 'PIP', 'hold', {'n': 'HC-PRP-954'})])
    s.talk(('POT0', 'Was I funny?', dict(do=[(0, 'PIP', 'drop', 'n')], emo='worried', to='PIP', tone='quiet', frame='CU')), ('PIP', 'You were funny. You were always a bit late, though.', dict(emo='tender', to='POT0', frame='MCU')), ('POT0', 'I know. I came over the hill.', dict(emo='tears', to='PIP', tone='quiet', frame='CU', wait=.7, post=2.2)), wide=None, over=False)
    s.shot('MCU', on='HOLLIS', lines=[('HOLLIS', 'A hundred and twelve. They gave me a hundred and twelve, and here are a hundred and twelve.', dict(wait=.6))], do=[(-.1, 'HOLLIS', 'show', None), (-.1, 'POT0', 'hide', None), (-.1, 'PIP', 'hide', None), (0, 'HOLLIS', 'look', (1500, 700)), (0, 'HOLLIS', 'emo', 'HC-MOT-055')], post=1.2)
    s.music(NAMES, -3, t0='S1', fade_in=2., fade_out=3.)
    return dress(s, K0=5, K1=10)


def s27():
    s = by_the_gate('S27', 'Whose are you?')
    s.prop(CRATE, 840, 896, z=-8).prop(CRATE, 700, 896, z=-9)
    s.who('WREN', KID, 846, 1, SEAT, V['WREN']).who('TOBY', KID, 706, 1, SEAT, V['TOBY']).who('BLUE', BLUE, 1500, -1, 'stand', V['BLUE'])
    s.tell('Nell sat outside carriage five, and tied a shoelace that was already tied.', 'MS', on=['WREN', 'TOBY'], do=[(0, 'WREN', 'look', (880, 900))], post=.4)
    s.shot('WS', on=None, at=(990, 650, 1.55), dur=5.4, do=[(0, 'BLUE', 'move', 1130, dict(dur=3.6, gait='HC-MOT-020')), (2.6, 'WREN', 'look', 'BLUE'), (4., 'BLUE', 'gesture', 'HC-MOT-203'), (0, 'BLUE', 'emo', 'HC-MOT-056')])
    s.talk(('WREN', 'Excuse me. Whose are you?', dict(emo='doubt', to='BLUE', frame='MCU')), ('BLUE', "Nobody's. I mind the crossing.", dict(emo='calm', to='WREN', frame='MCU', post=.8)), ('BLUE', 'The first week, I saw that every window had somebody waving at it. Except five.', dict(emo='tender', to='WREN', frame='CU', post=1.4)), wide=None, over=False)
    s.hush('CU', 'WREN', 2.2, emo='tears')
    s.talk(('WREN', 'So you stood there all year?', dict(emo='tears', to='BLUE', tone='quiet', frame='CU')), ('BLUE', "I've got a bad leg. Standing suits me. And waving's free.", dict(emo='calm', to='WREN', frame='MCU')), ('WREN', "Four seconds a week. That's three and a half minutes a year. I worked it out.", dict(emo='tender', to='BLUE', frame='MS')), ('BLUE', 'Is that all? It felt like a job.', dict(emo='smile', to='WREN', frame='CU', post=1.4)),
           ('TOBY', 'Have you got a cow?', dict(emo='calm', to='BLUE', frame='MCU')), ('BLUE', 'One.', dict(emo='surprised', to='TOBY', frame='MCU')), ('TOBY', 'Can it swim?', dict(emo='firm', to='BLUE', frame='CU')), ('BLUE', "I've never asked.", dict(emo='tender', to='TOBY', frame='CU', wait=.8, post=.9)), wide=None, over=False)
    s.tell("She had soup on. It wasn't a lake. But there was enough.", 'WS', at=(980, 560, 1.12), do=[(.4, 'BLUE', 'gesture', 'HC-MOT-028'), (.8, 'TOBY', 'emo', 'HC-MOT-052'), (.8, 'WREN', 'emo', 'HC-MOT-053')], post=1.6)
    s.music(HOLD, -6, t0='S1', t1='S4', fade_in=1.5, fade_out=2.)
    return dress(s, WREN=0, TOBY=1).cut('train')


def s28():
    s = Sc('S28', 'Four seconds', 'HC-BG-118', 'trung_tinh', 'outdoor', bg_opts=dict(doan=3, gio='sang', mua='thu'))
    s.who('BLUE', BLUE, 1120, -1, 'stand', V['BLUE']).who('WREN', 'HC-CHR-910', 760, 1, 'stand', V['WREN']).who('TOBY', KID, 940, -1, 'stand', V['TOBY'], hold={'n': 'HC-PRP-955'})
    s.prop('HC-PRP-952', 960, 850, z=-60, at_=2.6, v=900., toa=3, son='xanh', bien=True, t0='S4')
    s.amb('HC-SFX-112', -5).amb(WIND, -7)
    s.tell('The next autumn, the train was green. It had a place written on it, and it stopped there.', 'WS', at=(940, 560, 1.12), do=[(0, 'TOBY', 'face', 1)])
    s.talk(('TOBY', 'Where does this one go?', dict(emo='calm', to='WREN', frame='MCU')), ('WREN', 'There. It really goes there.', dict(emo='smile', to='TOBY', frame='MCU', post=.6)), wide=None, over=False)
    window(s, 3, season='autumn', who=(('HC-CHR-910', 3., JUMP, 'HC-MOT-052'), (BLUEW, 4.25, None, 'HC-MOT-052')), kids=(960,), v=330.)
    s.shot('WS', **FULL, dur=6.6, lines=[('BLUE', "Higher! There's one in window three who isn't smiling yet!", dict(wait=.8, space='yard'))], sfx=[(5., 'HC-SFX-032', -8)])
    s.shot('WS', on=None, at=(940, 560, 1.12), lines=[('QUINN', "What are you staring at? I came to visit, and it doesn't stop here! Do I have to wave as well?", dict(wait=.8, space='yard'))], do=[(.6, 'WREN', 'gesture', 'HC-MOT-039'), (.4, 'BLUE', 'emo', 'HC-MOT-052'), (.3, 'TOBY', 'gesture', 'HC-MOT-039'), ('L0+2', 'WREN', 'emo', 'HC-MOT-059'), ('L0e', 'WREN', 'emo', 'HC-MOT-052')], sfx=[(.1, 'HC-SFX-099', -5, 0, 6.), (.2, 'HC-SFX-952', -5)], post=.7)
    s.hush('MCU', 'WREN', 2.8, emo='smile', do=[(0, 'WREN', 'look', (300, 520))])
    s.shot('WS', on=None, at=(960, 500, 1.02), lines=[('KE', "Four seconds. Then it was gone. And this time, it didn't come round again.", dict(wait=.8))], do=[(.2, k, 'look', (200, 560)) for k in ('WREN', 'TOBY', 'BLUE')] + [(.2, k, 'face', -1) for k in ('WREN', 'TOBY', 'BLUE')], cam=PULL, post=7.6)
    s.text('THE END', 'E-5.6', 'E', y=210, size=96, spacing=8, plate=.6)
    s.text('Entirely fictional. AI-generated voices.', 'E-5.2', 'E', y=290, size=46, c='#efe2c8')
    return dress(s, TOBY=1)


def film():
    return make('WW3-04', "The Train That Wasn't Allowed to Stop", [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26, s27, s28)],
                voices=dict(RADIO=V['RADIO'], QUINN=V['QUINN']), score=[dict(id=LULL, t0='S28', t1='S28e', gain=-3, fade_in=2.5, fade_out=3.)],
                chapters=[('The rule', 'S1'), ('Gap-Tooth Bridge', 'S3'), ('Owls', 'S5'), ('Twenty-one', 'S7'), ('Four seconds', 'S11'), ('Four foot two', 'S13'), ('The boots', 'S15'), ('A new rule', 'S19'), ('Window five', 'S22'), ('One more sentence', 'S23'), ('Green', 'S28')])


THUMB = dict(scene='S1', at=22.4, text="DON'T|LET IT|STOP", side='left', zoom=1.2, dx=330, dy=40)
SEO = dict(
    title="The Children's Train That Was Never Allowed to Stop | WW3 Fiction",
    alt_titles=["The Train That Wasn't Allowed to Stop | A Fictional World War 3 Story", 'If This Train Stops, the Promise Ends | Animated Short Film'],
    description="""A fictional World War 3 story: a train full of children is painted white, and both sides of a war have promised not to touch it. There is one condition. It has to keep moving.

A hundred and twelve children live on board, on their way to a place called Quietmere, where the cows can swim. Nell is ten and counts bridges so that she doesn't have to think. Then she notices something about the bridge with the missing bar. And something about the odd people beside the line, the ones with saucepans and lampshades on their heads, who wave at every window as the train goes by.

The Train That Wasn't Allowed to Stop is an animated short film about a promise with one sentence in it, a teacher who makes things up as she goes along, a driver who doesn't like counting out loud, and four seconds a week.

Entirely fictional: the train, the line, the two sides, their war, Quietmere and all the people in it are invented. No real country, army, year, railway or event is shown or meant.

New animated stories on this channel, from ancient times to wars that never happened. Subscribe if you like the small stories inside the big ones.""",
    keywords=['world war 3 story', 'fictional ww3', 'evacuation train story', 'children in war fiction', 'train story animation', 'animated short film', 'stickman animation', 'stick figure film', 'emotional short film', 'anti war animation', 'wartime family story',
              'storytelling', 'sad animated story', 'plot twist short film'],
    hashtags=['#WW3', '#Fiction', '#AnimatedShortFilm', '#Stickman'],
    playlist='Stickman Historical Cinema: World War III (Fiction)',
    pinned_comment='Four seconds, once a week, for a year. What would you have held up at the window?')
