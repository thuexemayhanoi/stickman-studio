"""The Man Who Read the News. English film from historical/films/WW2-12.film.txt.

Planted for the last quarter: the drawer with a lock, "ask the man with the newspaper", the general with the big hat, salt that comes wrapped in paper, rain at Tito's place every single month, hats that stay on their hooks, and "nobody can go home without him"
"""
import math

import numpy as np

from ...assets.bg.batch_07 import B as bar, L as path, contact, lap_lanh, mat_nuoc, nen_troi, stars, trang
from ...core.registry import asset, get
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, closer, film as make
from ..seats import STOOL

TAU = 2 * np.pi
INK = '#3a3226'


def chr_(base, kieu=None, drop=(), add=(), tint=None, build=None, **top):
    """A variant of an existing character: other set, fewer things carried, other colours."""
    s = dict(get(base)() if kieu is None else get(base)(kieu=kieu))
    s['build'] = dict(s['build'], **(build or {}))
    t = tint or {}
    s['wear'] = [(a, f, {k: t.get(v, v) if isinstance(v, str) else v for k, v in o.items()}) for a, f, o in s['wear'] if f.__name__ not in drop and (f.__name__, o.get('side')) not in drop] + list(add)
    s.update({k: t.get(v, v) if isinstance(v, str) else v for k, v in s.items() if k not in ('build', 'wear')})
    s.update(top)
    return s


def _part(code, name, kieu=None, **o):
    layer, fn, old = next(w for w in (get(code)() if kieu is None else get(code)(kieu=kieu))['wear'] if w[1].__name__ == name)
    return layer, fn, dict(old, **o)


HAT = ('HC-CHR-155', 'brim_hat', 2)


@asset('HC-CHR-903', 'The man who reads the news, 30', era='WW2', basis='HC-CHR-140 without the small paper in his hand; rubber soldier, Amazon 1943-1946')
def bento():
    return chr_('HC-CHR-140', drop=('to_bao', ('dat_tay', 'f')))


@asset('HC-CHR-997', 'The same man without his white shirt', era='WW2', basis='HC-CHR-140 in an undershirt')
def bento_plain():
    return chr_('HC-CHR-140', drop=('to_bao', ('dat_tay', 'f'), 'lapel', 'buttons'), tint={'#f4efe2': '#a08a66'}, sleeve_len=.45)


@asset('HC-CHR-904', 'The same man at 73', era='ALL', basis='HC-CHR-140, white hair; Brazil 1989')
def bento_old():
    return chr_('HC-CHR-140', drop=('to_bao', ('dat_tay', 'f')), tint={'#1f1816': '#e6e2d8'}, build=dict(hunch=16, age=1., h=1.06), add=[_part('HC-CHR-142', 'kinh', c='#4a4038')])


@asset('HC-CHR-905', 'The woman who can read, 28', era='WW2', basis="HC-CHR-139 (0) in travelling clothes and her husband's shoes; Amazon 1946")
def dora():
    return chr_('HC-CHR-139', 0, drop=('_thay', '_het'), tint={'#a8513f': '#4f7f86', '#6d2f26': '#8a5a34', '#e8dcc0': '#f0e2bc'}, skin='#b9804f', shoe='#6d4426', build=dict(foot=.112))


@asset('HC-CHR-906', 'The same woman with a straw hat', era='WW2', basis='HC-CHR-905 and the hat of HC-CHR-155')
def dora_hat():
    s = dora()
    s['wear'] = s['wear'] + [_part(*HAT[:2], HAT[2], c='#e2c684', band='#7a4a34')]
    return s


@asset('HC-CHR-907', 'The youngest rubber soldier, 17 to 20', era='WW2', basis='HC-CHR-129 without cap and satchel, work clothes; Amazon 1943-1946')
def nino():
    return chr_('HC-CHR-129', drop=('flat_cap', '_cap_hoc_tro', 'leg_wrap', 'toc_bup'), tint={'#5b6b4f': '#c98a4a', '#c8553f': '#efe2c0', '#4a4238': '#5f6a5c'}, add=[_part('HC-CHR-009', 'cap_hair', c='#1b1614')], skin='#8f5a36', blush='#a8503a',
                hair_c='#1b1614', shoe_type='bare', build=dict(h=.99, head=.112))


@asset('HC-CHR-908', 'The youngest one at 63', era='ALL', basis='HC-CHR-907, grey; Brazil 1989')
def nino_old():
    s = nino()
    s['wear'] = [(a, f, dict(o, c='#d8d2c6') if f.__name__ == 'cap_hair' else o) for a, f, o in s['wear']]
    s.update(hair_c='#d8d2c6', shoe_type='shoe', shoe='#4a3426')
    s['build'] = dict(s['build'], age=1., hunch=14)
    return s


@asset('HC-CHR-996', 'The oldest rubber tapper, no bucket', era='WW2', basis='HC-CHR-141 at rest')
def tito():
    return chr_('HC-CHR-141', drop=('xo',))


def _worker(c, trousers, hat, band, skin, beard=False, **b):
    return chr_('HC-CHR-155', 2, drop=('rope_coil', 'stubble', '_day_ao', 'brim_hat'), tint={'#c9bfa4': c}, skin=skin, trouser=trousers, sleeve=c, sleeve_len=.45, build=b,
                add=([_part('HC-CHR-155', 'stubble', 2)] if beard else []) + ([_part(*HAT[:2], HAT[2], c=hat, band=band)] if hat else []))


@asset('HC-CHR-909', 'Rubber soldier in a blue shirt', era='WW2', basis='HC-CHR-155 (2) in other colours')
def worker_blue():
    return _worker('#6f8a9a', '#5b5444', '#dcc07c', '#5b4030', '#8f5a36')


@asset('HC-CHR-980', 'Rubber soldier in a red shirt, unshaven', era='WW2', basis='HC-CHR-155 (2) in other colours')
def worker_red():
    return _worker('#a8604a', '#4f5a52', '#c9a85c', '#3a2a20', '#b37a4c', True, h=.94)


@asset('HC-CHR-995', 'Rubber soldier who lost his brother', era='WW2', basis='HC-CHR-155 (2) in other colours, no hat')
def worker_brother():
    return _worker('#7d8a5a', '#5f5040', None, None, '#7d4c2e', True, h=1.03)


@asset('HC-CHR-998', 'Boatman', era='WW2', basis='HC-CHR-155 (2)')
def boatman():
    return chr_('HC-CHR-155', 2)


# ------------------------------------------------------------------ things
def newspaper(g, turn=0., head='', date='', pic='ship', c='#dcc284', seed='paper'):
    """One front page, 900 by 640, origin in the middle. turn: 180 is upside down."""
    r = g.rng(seed)
    with g.at(0, 0, rot=turn):
        W, H = 450, 320
        pts = [(-W + 60 * i, -H + r.uniform(-7, 7)) for i in range(16)] + [(W + r.uniform(-7, 7), -H + 60 * i) for i in range(1, 11)] + [(W - 60 * i, H + r.uniform(-7, 7)) for i in range(16)] + [(-W + r.uniform(-7, 7), H - 60 * i) for i in range(1, 11)]
        g.poly(pts, c, width=5, shade_k=.14)
        for x in (-140, 150):
            g.line([(x, -H + 16), (x + 4, H - 14)], 5, '#b39a62', .5)
        for u, w in ((-410, 120), (-262, 70), (-164, 160), (24, 96), (150, 130), (310, 96)):
            g.line([(u, -272), (u + w, -272)], 34, INK, .92, cap='butt')
        g.line([(-418, -238), (418, -238)], 4, INK, .8)
        g.line([(-418, -198), (418, -198)], 4, INK, .8)
        if date:
            g.text(date, 0, -207, 32, INK, 1., 'Regular', 'center')
        y = -190
        if head:
            g.text(head, 0, -72, 122, INK, 1., 'Regular', 'center')
            y = -52
        # the picture: a ship; the other way up it is a man in a big hat
        px, pw = -200, 400
        g.rect(px, y + 14, pw, 246, '#b9a478', width=3, shade_k=0)
        if pic == 'ship':
            q = y + 14
            g.poly([(-150, q + 150), (150, q + 150), (104, q + 212), (-112, q + 212)], '#4b402c', outline=False, shade_k=0, smooth=False)
            g.rect(-62, q + 84, 124, 66, '#efe2be', outline=False, shade_k=0)
            for x in (-28, 28):
                g.ellipse(x, q + 116, 9, 11, '#3a3226', outline=False, shade_k=0)
            g.poly([(-26, q + 84), (26, q + 84), (20, q + 34), (-20, q + 34)], '#4b402c', outline=False, shade_k=0)
            for k in range(4):
                g.curve([(-190 + k * 96, q + 218), (-166 + k * 96, q + 208), (-142 + k * 96, q + 218)], 5, '#8a774e')
        else:
            for k in range(13):
                g.ellipse(-180 + k * 30, y + 176 + (k * 17) % 34, 17, 19, '#8a774e' if k % 2 else '#6b5c40', outline=False, shade_k=0)
                g.line([(-180 + k * 30, y + 200), (-190 + k * 30, y + 120 + (k * 29) % 40)], 7, '#6b5c40')
            for k in range(5):
                g.poly([(-170 + 80 * k, y + 60 + 14 * (k % 2)), (-140 + 80 * k, y + 52), (-140 + 80 * k, y + 66)], '#efe2be', outline=False, shade_k=0)
        for x0, x1 in ((-414, -226), (226, 414)):
            for k in range(int((H - 14 - y - 20) / 21)):
                e = x1 - r.uniform(0, 60) * (k % 4 == 3)
                x = x0
                while x < e:
                    w = r.uniform(16, 52)
                    g.line([(x, y + 26 + 21 * k), (min(e, x + w), y + 26 + 21 * k)], 7, INK, .62, cap='butt')
                    x += w + 10
        for k in range(3):
            g.line([(-196, y + 284 + 20 * k), (190 - 60 * (k == 2), y + 284 + 20 * k)], 6, INK, .55, cap='butt')


@asset('HC-PRP-980', 'The newspaper in his hands', era='WW2', basis='Brazilian broadsheet of the 1940s, invented page; every line but the headline and the date is a dash', w=170, h=120, held=True)
def paper_held(g, turn=180., head='PEACE', date='8 MAY 1945', pic='ship', s=.21, held=True):
    with g.at(34, 0, rot=-4 + 1.4 * math.sin(g.t * 1.4), scale=s):
        newspaper(g, turn, head, date, pic)


@asset('HC-VFX-980', 'The newspaper, very close', era='WW2', basis='made for this film', at=(0, 0), z=90, dur=10.)
def paper_close(g, dur=10., a=180., b=180., at_=3., over=1.6, head='PEACE', date='8 MAY 1945', pic='ship', night=False, zoom=1.36, dx=0, dy=0, hands='#9a6238', cuff='#f4efe2'):
    g.vgrad(-400, -300, 2800, 1700, ['#5a4636', '#2a2020'] if not night else ['#26345c', '#10162e'])
    g.glow(960, 460, 1100, '#ffd9a0' if not night else '#a9c0f0', .34)
    u = min(1., max(0., (g.t - at_) / over))
    u = u * u * (3 - 2 * u)
    turn = a + (b - a) * u
    with g.at(960 + dx, 560 + dy, scale=zoom * (1 + .004 * g.t)):
        newspaper(g, turn + .5 * math.sin(g.t * .9), head, date, pic)
    if hands:
        for k in (-1, 1):
            x, y = 960 + k * 600, 830 + 6 * math.sin(g.t * 1.1 + k)
            g.limb([(960 + k * 960, 1240), (x + k * 90, y + 70)], 120, 118, cuff)
            for j in range(4):
                g.limb([(x + k * 40, y + 34 - 6 * j), (x - k * (36 - 5 * abs(j - 1)), y - 8 + 26 * j)], 32, 28, hands)
            g.limb([(x + k * 60, y + 60), (x + k * 8, y - 42)], 38, 32, hands)
            g.ellipse(x + k * 60, y + 56, 60, 56, hands)


STROKES = dict(P=[[(0, 1), (0, 0)], [(0, 0), (.6, 0), (.92, .1), (1, .26), (.92, .42), (.6, .52), (0, .52)]], E=[[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, .5), (.8, .5)]],
               A=[[(0, 1), (.5, 0), (1, 1)], [(.2, .64), (.8, .64)]], C=[[(1, .14), (.72, 0), (.34, 0), (.06, .22), (0, .5), (.06, .78), (.34, 1), (.72, 1), (1, .86)]])


@asset('HC-VFX-981', 'A letter cut into a rubber tree fills with white', era='WW2', basis='rubber tapping cuts, turned into a letter; made for this film', at=(0, 0), z=90, dur=12.)
@closer
def tree_letter(g, dur=12., letters='P', gap_=1.6, at_=1.2):
    g.vgrad(-400, -300, 2800, 1700, ['#8fae7a', '#40583e'])
    g.glow(1500, 200, 900, '#f4f0b8', .5)
    r = g.rng('trunk' + letters)
    g.rect(300, -300, 1320, 1700, '#8a8272', outline=False, shade_k=.35)
    for k in range(46):
        x, y = r.uniform(320, 1590), r.uniform(-60, 1080)
        g.curve([(x, y), (x + r.uniform(-14, 14), y + 60), (x + r.uniform(-10, 10), y + r.uniform(100, 190))], r.uniform(3, 7), '#6a6254', .55)
    for k in range(9):
        x, y = r.uniform(360, 1560), r.uniform(20, 1040)
        g.ellipse(x, y, r.uniform(30, 70), r.uniform(12, 30), '#a8a28e', outline=False, shade_k=0, alpha=.4)
    n = len(letters)
    size = 620 if n == 1 else 330
    for i, ch in enumerate(letters):
        x = 960 + (i - (n - 1) / 2) * 236
        u = min(1., max(0., (g.t - at_ - i * gap_) / 1.1))
        if u <= 0 and n > 1:
            continue
        y = 760 if n == 1 else 660
        q = STROKES[ch]
        k = size * .72
        w = size * .125
        P = [[(x - k * .28 + k * .56 * a, y - k + k * b) for a, b in one] for one in q]
        for one in P:
            g.line([(a + 6, b + 8) for a, b in one], w * 1.35, '#4a3426')
            g.line(one, w * 1.2, '#7a5238')
        if u > 0:
            with g.clip(path([(x - 400, y - size), (x + 400, y - size), (x + 400, y - size + size * 1.3 * u), (x - 400, y - size + size * 1.3 * u)])):
                for one in P:
                    g.line(one, w * .84, '#fbf8ec')
            d = max(0., g.t - at_ - i * gap_ - .8)
            if d > 0:
                l = min(150., 30 * d)
                xx = x if ch == 'C' else x - k * .28
                g.limb([(xx, y - 6), (xx + 2, y + l)], 13, 10, '#fbf8ec')
                g.ellipse(xx + 2, y + l + 4, 10, 14, '#fbf8ec', outline=False)


@asset('HC-VFX-982', 'A tin cup under a rubber tree fills up', era='WW2', basis='latex cup; made for this film', at=(0, 0), z=90, dur=14.)
def cup_fills(g, dur=14., every=1.1):
    g.vgrad(-400, -300, 2800, 1700, ['#7f9a70', '#33482f'])
    g.rect(420, -300, 1080, 1700, '#8a8272', outline=False, shade_k=.35)
    r = g.rng('cup trunk')
    for k in range(40):
        x, y = r.uniform(440, 1480), r.uniform(-60, 1080)
        g.curve([(x, y), (x + r.uniform(-14, 14), y + 60), (x + r.uniform(-10, 10), y + r.uniform(100, 190))], r.uniform(3, 7), '#6a6254', .55)
    for k in range(4):
        y = 40 + k * 92
        g.line([(700, y), (960, y + 110)], 20, '#5a3a28')
        g.line([(1220, y), (960, y + 110)], 20, '#5a3a28')
        g.line([(710, y + 4), (960, y + 111)], 7, '#fbf8ec', .9)
        g.line([(1210, y + 4), (960, y + 111)], 7, '#fbf8ec', .9)
    g.line([(960, 120), (960, 566)], 12, '#fbf8ec')
    u = (g.t % every) / every
    if u > .35:
        v = (u - .35) / .65
        g.ellipse(960, 574 + 190 * v * v, 12, 17, '#fbf8ec', width=3)
    else:
        g.ellipse(960, 572, 6 + 20 * u, 8 + 26 * u, '#fbf8ec', width=3)
    lv = min(1., .25 + .75 * g.t / dur)
    g.poly([(770, 640), (1150, 640), (1112, 990), (808, 990)], '#8d9599', width=7, shade_k=.4)
    g.ellipse(960, 640, 190, 44, '#5d656b', width=7)
    yy = 676 - 26 * lv
    g.ellipse(960, yy, 176 * (.9 + .08 * lv), 34, '#fbf8ec', width=3)
    a = (g.t % every) / every
    g.ellipse(960, yy, 30 + 90 * a, 7 + 16 * a, '#ffffff', outline='#c9c4b0', width=2, alpha=.6 * (1 - a), shade_k=0)
    g.line([(812, 700), (826, 940)], 14, '#c4cbce', .7)


@asset('HC-VFX-983', 'The signature: a small bird', era='WW2', basis='made for this film', at=(0, 0), z=90, dur=8.)
def bird_form(g, dur=8., at_=1.2, title='RUBBER SOLDIER', wood_='#7a5a3e'):
    g.vgrad(-400, -300, 2800, 1700, [wood_, '#3a2a20'])
    g.glow(960, 460, 1000, '#ffe2a8', .36)
    with g.at(960, 560, rot=-2, scale=1.05):
        g.poly([(-520, -420), (520, -420), (524, 420), (-516, 424)], '#f2e8cc', width=5, shade_k=.1)
        g.text(title, 0, -300, 78, INK, 1., 'Regular', 'center')
        for k in range(6):
            g.line([(-430, -220 + 48 * k), (430 - 130 * (k % 3 == 2), -220 + 48 * k)], 9, INK, .5, cap='butt')
        g.text('Sign here', -430, 236, 46, INK, .9, 'Italic', 'left')
        g.line([(-200, 246), (430, 246)], 5, INK, .8)
        u = min(1., max(0., (g.t - at_) / 2.4))
        full = [(-60, 200), (-20, 214), (40, 212), (92, 178), (120, 150), (150, 140), (176, 152), (208, 160), (178, 168), (150, 188), (110, 226), (40, 238), (-10, 226), (-60, 200)]
        k = max(2, int(u * len(full)))
        if u > 0:
            g.curve(full[:k], 8, '#2b3f63')
        if u >= .8:
            g.curve([(-4, 208), (30, 170), (74, 160), (60, 196), (30, 214)], 7, '#2b3f63')
        if u >= 1:
            g.ellipse(156, 154, 6, 6, '#2b3f63', outline=False)
            g.line([(40, 238), (34, 262)], 6, '#2b3f63')
            g.line([(62, 236), (60, 262)], 6, '#2b3f63')


@asset('HC-VFX-984', 'The drawer: three years of newspapers in order', era='WW2', basis='made for this film', at=(0, 0), z=90, dur=9.)
@closer
def drawer(g, dur=9., out=1.4):
    g.vgrad(-400, -300, 2800, 1700, ['#6a4c36', '#2c201a'])
    g.glow(700, 300, 900, '#ffcf8a', .36)
    u = min(1., g.t / out)
    u = u * u * (3 - 2 * u)
    y0 = 330
    d = 520 * u + 40
    g.poly([(250, y0), (1670, y0), (1670 + 60 * u, y0 + d), (250 - 60 * u, y0 + d)], '#3f2c20', width=6, shade_k=0)
    years = ['1946', '1945', '1944', '1943']
    n = 16
    r = g.rng('drawer')
    for k in range(n):
        yy = y0 + 18 + (d - 30) * k / n
        if yy > y0 + d - 20:
            break
        w = 640 + 40 * k / n
        c = ['#efe6cc', '#e6d9b4', '#dcc894', '#d0b67c'][min(3, k * 4 // n)]
        j = r.uniform(-14, 14)
        g.poly([(960 - w + j, yy), (960 + w + j, yy), (960 + w + j, yy + 62), (960 - w + j, yy + 62)], c, width=4, shade_k=.1)
        for q in range(7):
            g.line([(960 - w + 40 + q * 178 + j, yy + 18), (960 - w + 40 + q * 178 + 120 + j, yy + 18)], 9, INK, .55, cap='butt')
        if k % 4 == 0 and d > 300:
            x = 420 + 330 * (k // 4)
            g.poly([(x - 84, yy - 40), (x + 84, yy - 40), (x + 92, yy + 12), (x - 92, yy + 12)], '#f6efdc', width=4)
            g.text(years[k // 4], x, yy + 4, 48, '#6d2f2a', 1., 'Regular', 'center')
    g.rect(170 - 60 * u, y0 + d - 8, 1580 + 120 * u, 190, '#8a6242', r=10, width=7)
    g.ellipse(960, y0 + d + 84, 46, 46, '#c9a24e', width=6)
    g.ellipse(960, y0 + d + 84, 14, 22, '#2a2020', outline=False)


@asset('HC-VFX-985', 'The page round the salt', era='WW2', basis='made for this film', at=(0, 0), z=90, dur=8.)
def salt_page(g, dur=8.):
    g.vgrad(-400, -300, 2800, 1700, ['#5a4636', '#2a2020'])
    g.glow(960, 460, 1100, '#ffd9a0', .34)
    with g.at(960, 780, rot=3, scale=1.9 * (1 + .006 * g.t)):
        newspaper(g, 0, '', 'JULY 1946', 'crowd', c='#ece0bc', seed='salt')
    r = g.rng('salt grains')
    for k in range(150):
        x, y = 960 + r.gauss(0, 330) * (1 + .012 * g.t), 860 + r.gauss(0, 120) + 5 * g.t
        g.ellipse(x, y, r.uniform(3, 7), r.uniform(3, 6), '#ffffff', width=1.4, shade_k=0)


@asset('HC-PRP-981', 'A small parcel of salt', era='WW2', basis='salt wrapped in newspaper', w=70, h=60, held=True)
def salt(g, held=False):
    with g.at(8 if held else 0, 8 if held else 0):
        g.poly([(-34, 0), (34, 0), (30, -40), (10, -52), (-10, -52), (-30, -40)], '#ece0bc', width=3)
        for k in range(4):
            g.line([(-24, -10 - 9 * k), (22 - 8 * (k % 2), -10 - 9 * k)], 3, INK, .5, cap='butt')
        g.line([(-34, -24), (34, -24)], 3, '#a8553f')
        g.poly([(-10, -52), (10, -52), (18, -64), (-16, -66)], '#ece0bc', width=3)


@asset('HC-PRP-982', 'A little man folded out of newspaper', era='WW2', basis='made for this film; after HC-VFX-061', w=80, h=90)
def paper_man(g, jump=1., t_in=0.):
    u = min(1., max(0., (g.t - t_in) / .5))
    if u <= 0:
        return
    h = 26 * jump * abs(math.sin(g.t * 2.6))
    with g.at(0, -h, rot=6 * math.sin(g.t * 2.6), scale=u):
        a = .5 * math.sin(g.t * 5.2)
        g.poly([(-16, -4), (-4, -4), (0, -28), (4, -4), (16, -4), (12, -58), (-12, -58)], '#ebe2c6', width=3)
        g.poly([(-12, -56), (-36, -70 - 16 * a), (-32, -78 - 16 * a), (-8, -60)], '#ebe2c6', width=3)
        g.poly([(12, -56), (36, -70 + 16 * a), (32, -78 + 16 * a), (8, -60)], '#ebe2c6', width=3)
        g.ellipse(0, -72, 14, 14, '#ebe2c6', width=3)
        for k in range(4):
            g.line([(-8, -16 - 10 * k), (8, -16 - 10 * k)], 2.4, INK, .55, cap='butt')


@asset('HC-PRP-983', 'A shop sign in English', era='WW2', basis='made for this film', w=300, h=120)
def sign(g, word='BREAD', c='#a8503a', ink='#fbf0d4', w=300, post=False):
    if post:
        g.rect(-9, -230, 18, 230, '#6d4c34', width=3)
    y = -230 if post else -60
    g.rect(-w / 2, y - 56, w, 112, c, r=12, width=5)
    g.rect(-w / 2 + 12, y - 44, w - 24, 88, c, r=8, outline=ink, width=3, shade_k=0)
    g.text(word, 0, y + 21 * min(1., (w - 60) / (len(word) * 42)), 66 * min(1., (w - 60) / (len(word) * 42)), ink, 1., 'Regular', 'center')


@asset('HC-PRP-984', 'Recruitment poster: rubber for victory', era='WW2', basis='invented poster after the general look of the campaign of 1943; no emblem', w=230, h=330)
def poster(g, torn=False):
    g.rect(-115, -330, 230, 330, '#f0e0b0', width=4)
    g.rect(-103, -318, 206, 196, '#5fa06a', width=3, shade_k=.3)
    g.ellipse(52, -280, 24, 24, '#ffd45e', outline=False)
    for x, h in ((-70, 150), (-20, 170), (40, 140), (84, 160)):
        g.line([(x, -122), (x, -122 - h * .8)], 14, '#7a5a3e')
        g.ellipse(x, -122 - h * .86, 34, 24, '#2f7a4a', width=3)
    g.text('RUBBER', 0, -72, 48, '#a8332a', 1., 'Regular', 'center')
    g.text('FOR VICTORY', 0, -34, 30, '#2b3f63', 1., 'Regular', 'center')
    if torn:
        g.poly([(-120, 6), (-120, -150), (-60, -128), (-10, -170), (40, -120), (122, -160), (122, 6)], '#c9b48c', outline=False, shade_k=0)


@asset('HC-PRP-985', 'Balls of smoked rubber, piled up', era='WW2', basis='HC-PRP-113 (cau): balls of 30 to 40 kg', w=560, h=330)
def rubber_wall(g, n=9, falling=0.):
    spots = [(-192, 0), (-96, 0), (0, 0), (96, 0), (192, 0), (-144, 70), (-48, 70), (48, 70), (144, 70), (-96, 140), (0, 140), (96, 140)]
    for i, (x, y) in enumerate(spots[:n]):
        u = 1. if not falling else min(1., max(0., g.t * falling - i * .55))
        if u <= 0:
            continue
        with g.at(x + 260 * (1 - u) ** 2, -y, scale=1.):
            get('HC-PRP-113')(g, chi='cau', lan=-300 * (1 - u), xep=0)


@asset('HC-PRP-986', 'The debt book, held open', era='WW2', basis='HC-PRP-113 (so)', w=300, h=262)
def debt_book(g, open_=1.):
    get('HC-PRP-113')(g, chi='so', mo=open_)


@asset('HC-PRP-987', 'A form', era='ALL', basis='made for this film', w=60, h=80, held=True)
def form(g, turn=180., held=True):
    with g.at(26, -4, rot=turn - 4):
        g.rect(-32, -44, 64, 88, '#fbf7ea', width=3)
        g.line([(-22, -32), (22, -32)], 7, '#2b3f63', cap='butt')
        for k in range(5):
            g.line([(-22, -16 + 9 * k), (22 - 12 * (k % 2), -16 + 9 * k)], 3, INK, .6, cap='butt')
        g.ellipse(16, 34, 7, 7, '#a8332a', outline=False)


@asset('HC-BG-980', 'Riverboat deck at night', era='WW2', basis='Amazon riverboat of the 1940s: open deck, hammocks, a lamp on a hook', look='trung_tinh')
def boat_deck(b, day=False):
    b.floor = 896
    for k, x in dict(left=560, mid=940, right=1380).items():
        b.mark(k, x)
    T = ['#0f1a42', '#1c2f66', '#36558f', '#5a7cb4'] if not day else ['#e0a26a', '#f0c48a', '#f8dfae', '#fdf0cc']

    def sky(g):
        nen_troi(g, T, [0, .45, .82, 1], -300, 640)
        if not day:
            stars(g, -500, 2420, -290, 460, 150)
            trang(g, 1420, 230, 44)
        mat_nuoc(g, 640, 1190, [T[3], T[2], T[1]], 'night river', n=90, a=.35)

    def bank(g):
        c = '#16244e' if not day else '#8a7a5a'
        r = g.rng('far bank')
        off = (g.t * 26) % 1900
        for rep in (-1, 0, 1):
            p = [(rep * 1900 - off, 700)]
            rr = g.rng('far bank one')
            for x in range(0, 1901, 38):
                e = min(1., x / 200, (1900 - x) / 200)
                p.append((rep * 1900 + x - off, 612 - e * (rr.uniform(0, 44) + (40 if rr.random() < .14 else 0))))
            p.append(((rep + 1) * 1900 - off, 700))
            g.poly(p, c, outline=False, shade_k=0, smooth=False)
        lap_lanh(g, 200, 1900, 660, 850, '#dfeaff' if not day else '#fff6d8', .7, 40)

    def deck(g):
        for x in (330, 1610):
            g.rect(x - 17, -300, 34, 1190, '#6d4c34', width=4, shade_k=.4)
        for y in (736, 800):
            g.rect(-500, y, 2920, 15, '#8a6444', width=3)
        for x in range(-420, 2400, 118):
            g.rect(x, 736, 10, 154, '#8a6444', width=2)
        g.poly([(-500, -300), (2420, -300), (2420, 96), (-500, 96)], '#5a4634', width=5)
        for x in range(-480, 2420, 90):
            g.line([(x, -300), (x, 92)], 4, '#3a2c22', .7)

    def nets(g):
        for i, (a, e, sg, c) in enumerate((((330, 320), (1610, 330), 200, '#c98a6a'), ((-400, 320), (330, 320), 150, '#8fa5a0'), ((1610, 330), (2400, 320), 170, '#d9c49a'))):
            sw = 10 * math.sin(g.t * .9 + i)
            pt = lambda u, o=0: (a[0] + (e[0] - a[0]) * u + sw * 4 * u * (1 - u), a[1] + (e[1] - a[1]) * u + (sg + o) * 4 * u * (1 - u))
            top = [pt(.2 + .6 * k / 14) for k in range(15)]
            bot = [pt(.2 + .6 * k / 14, 46 * math.sin(math.pi * k / 14)) for k in range(15)]
            for h, q in ((a, top[0]), (e, top[-1])):
                g.line([h, q], 4, '#cbb890')
            g.poly(top + bot[::-1], c, width=3, smooth=True, shade_k=.3)

    def floor(g):
        g.rect(-500, 852, 2920, 560, '#7a5a40', outline=False, shade_k=.3)
        for k in range(8):
            y = 866 + 11 * k * (1 + .22 * k)
            g.line([(-500, y), (2420, y)], 3 + .5 * k, '#4a3428', .8)
        if not day:
            g.glow(940, 900, 760, '#ffb45e', .3)

    def lamp(g):
        x = 940 + 8 * math.sin(g.t * .9)
        g.line([(940, 92), (x, 250)], 4, '#2a2220')
        g.rect(x - 20, 250, 40, 58, '#ffe6b0', width=4, r=8)
        g.rect(x - 25, 240, 50, 13, '#3a2c22', width=3)
        if not day:
            g.glow(x, 282, 60, '#ffe6b0', .9)
            g.glow(x, 282, 480, '#ffb45e', .22)

    b.layer(.05, sky)
    b.layer(.30, bank, live=True)
    b.layer(.84, nets, live=True)
    b.layer(.86, deck)
    b.layer(1., floor)
    b.layer(1.02, lamp, live=True)


@asset('HC-PRP-988', 'Office table and chair, 1989', era='ALL', basis='made for this film', w=420, h=170)
def office_table(g, chair=True):
    """Seat at x = -150, 88 high; table top 128 high from -90 to 190."""
    if chair:
        for x in (-190, -118):
            g.rect(x, -84, 9, 84, '#4a3a30', width=3)
        g.rect(-200, -92, 96, 12, '#6d5038', width=3, r=4)
        g.rect(-204, -200, 11, 116, '#4a3a30', width=3)
        g.rect(-210, -206, 22, 62, '#6d5038', width=3, r=6)
    for x in (-74, 168):
        g.rect(x, -118, 12, 118, '#5a4636', width=3)
    g.rect(-96, -132, 292, 16, '#9a7650', width=4, r=3)
    for k in range(4):
        g.rect(96 + 2 * (k % 2), -140 - 7 * k, 72, 7, '#fbf7ea', width=2)
    g.rect(28, -146, 30, 14, '#2b3f63', width=2, r=3)


@asset('HC-PRP-996', 'A folded white shirt', era='WW2', basis='made for this film', w=70, h=50, held=True)
def folded_shirt(g, held=True):
    with g.at(14, 0, rot=-6):
        g.rect(-34, -26, 68, 48, '#f4efe2', width=3, r=5)
        g.poly([(-18, -26), (0, -10), (18, -26)], '#e2dac6', width=3)
        g.line([(0, -10), (0, 20)], 2.5, '#a99f88')


# ------------------------------------------------------------------ the film
CRATE, SEAT, FLOOR = 'HC-PRP-006', 'HC-MOT-006', 'sit_floor'
BENTO, DORA, DORA_HAT, NINO, TITO, GASPAR, BOATMAN = 'HC-CHR-903', 'HC-CHR-905', 'HC-CHR-906', 'HC-CHR-907', 'HC-CHR-996', 'HC-CHR-142', 'HC-CHR-998'
BLUE_, RED_, BROTHER = 'HC-CHR-909', 'HC-CHR-980', 'HC-CHR-995'
V = dict(BENTO='EN-03', DORA='EN-17', NINO='EN-11', TITO='EN-16', GASPAR='EN-05', BOAT='EN-12', MAN='EN-02', LOUD='EN-08', CLERK='EN-10', BENTOO='EN-14', NINOO='EN-13')
VIOLA, NIGHT, CROWD, WATER, BIRDS = 'HC-MUS-055', 'HC-SFX-021', 'HC-SFX-031', 'HC-SFX-110', 'HC-SFX-041'
OLD_NEWS = ('HC-PRP-980', dict(head='', date='1943'))
NEWS = 'HC-PRP-980'
RIGHT_WAY = ('HC-PRP-980', dict(turn=0.))


def store(id, title, time='sang', hats=2, **k):
    return Sc(id, title, 'HC-BG-109', 'trung_tinh', 'hall', bg_opts=dict(gio=time, mu=hats, **k))


def on_the_crate(s, x=800, paper=NEWS, **k):
    s.prop(CRATE, x, 896, z=-5)
    return s.who('BENTO', BENTO, x, 1, 'stand', V['BENTO'], y=808, hold={'n': paper} if paper else None, **k)


def seated(s, key, chr, x, face, vox=None, **k):
    s.prop(CRATE, x - 6 * face, 896, z=-8)
    return s.who(key, chr, x, face, SEAT, vox, **k)


def listeners(s, full=True):
    seated(s, 'TITO', TITO, 1080, -1, V['TITO'])
    s.who('NINO', NINO, 1210, -1, FLOOR, V['NINO'], y=916, z=8)
    seated(s, 'RED', RED_, 1360, -1)
    s.who('MAN', BROTHER, 1500, -1, 'stand', V['MAN'])
    if full:
        s.who('BLUE', BLUE_, 1640, -1, 'stand')
        s.who('W1', RED_, 560, 1, 'stand', y=880, z=-20)
    return s


def s1():
    s = Sc('S1', 'Lamps in the dark', 'HC-BG-110', 'trung_tinh', 'outdoor', bg_opts=dict(gio='truoc_sang', den=7))
    s.who('NINO', NINO, 380, 1, 'stand', V['NINO'], hold={'f': 'HC-PRP-157'}).who('TITO', TITO, 160, 1, 'stand', V['TITO'], hold={'f': 'HC-PRP-157'})
    s.who('BLUE', BLUE_, -60, 1, 'stand').who('RED', RED_, -230, 1, 'stand', hold={'f': 'HC-PRP-157'})
    s.amb(NIGHT, -2).amb('HC-SFX-037', -8).music('HC-MUS-019', -4, t0='S0', t1='S3e', fade_in=1.5, fade_out=2.)
    s.place('The Amazon, 1943', .6, 4.6)
    s.tell(['The Amazon, 1943. Four in the morning.', 'Men with lamps are walking through the jungle, all in the same direction.'], 'WS', at=(900, 560, 1.12),
           do=[(0, 'NINO', 'move', 900, dict(dur=9.5, gait='HC-MOT-019')), (0, 'TITO', 'move', 640, dict(dur=9.5, gait='HC-MOT-019')), (0, 'BLUE', 'move', 420, dict(dur=9.5, gait='HC-MOT-017')), (0, 'RED', 'move', 230, dict(dur=9.5, gait='HC-MOT-017'))])
    s.talk(('NINO', 'Are we winning this month, Tito?', dict(emo='smile', to='TITO', do=[(0, 'NINO', 'face', -1)])), ('TITO', "Walk faster, and we'll be in time to win.", dict(emo='tired', act='sigh')), wide='MS', over=False)
    s.tell('They are not going into battle. They are going to hear a man read the newspaper.', 'WS', at=(960, 560, 1.05), post=.5,
           do=[(0, 'NINO', 'face', 1), (.2, 'NINO', 'move', 1500, dict(dur=6.5, gait='HC-MOT-019')), (.2, 'TITO', 'move', 1220, dict(dur=6.5, gait='HC-MOT-019')), (.2, 'BLUE', 'move', 980, dict(dur=6.5, gait='HC-MOT-017')), (.2, 'RED', 'move', 760, dict(dur=6.5, gait='HC-MOT-017'))])
    s.vfx('HC-VFX-980', 0, 0, z=90, screen=True, t0='S4', opts=dict(head='', date='1943', a=180., b=180.))
    s.shot('WS', on=None, at=(960, 540, 1.), lines=[('KE', 'He is the best reader on the river.', dict(wait=.4)), ('KE', 'And in three years, nobody asks him why he holds it like that.', dict(wait=.5))], sfx=[(.1, 'HC-SFX-124', -8)], post=3.6)
    s.card('THE MAN WHO READ THE NEWS', 'A real war. An invented newspaper.', t0='E-3.9', t1='E')
    return s.cut('page')


def s2():
    s = store('S2', 'One white shirt')
    on_the_crate(s, paper=OLD_NEWS)
    listeners(s)
    s.amb(CROWD, -8).amb('HC-SFX-108', -10).music(VIOLA, -4, fade_in=1., fade_out=1.5)
    s.place('The Good Hour Store')
    s.tell('On the first Sunday of the month, the Good Hour Store belongs to Bento.', 'WS', at=(1000, 560, 1.12))
    s.tell('He owns one white shirt. He wears it twelve times a year.', 'MS', on='BENTO', do=[(.8, 'BENTO', 'gesture', 'HC-MOT-044')])
    s.talk(('BENTO', 'News from the wide sea!', dict(emo='smile', frame='MCU')), ('BENTO', 'An airplane is coming home with a broken wheel. The pilot calls down: send me a new one!', dict(emo='surprised', frame='MS', do=[('L0', 'BENTO', 'gesture', 'HC-MOT-125')])),
           ('BENTO', "And make it one of Tito's!", dict(emo='smile', frame='MCU', act='point')), wide=None, over=False)
    s.hush('CU', 'TITO', 1.6, emo='surprised')
    return s


def s3():
    s = store('S3', 'Paper airplane', 'toi', 2)
    s.prop(CRATE, 560, 896, z=-5).who('BENTO', BENTO, 560, 1, 'stand', V['BENTO'], y=808, hold={'n': OLD_NEWS})
    s.amb('HC-SFX-005', -6).music(VIOLA, -2, fade_out=1.5)
    s.vfx('HC-VFX-061', 1160, 965, z=20, t0=.1, opts=dict(tit='NEWS FROM THE WIDE SEA', cues=(.3, 1.4, 4.6, 6.4)))
    s.shot('WS', on=None, at=(1010, 540, 1.16), lines=[('BENTO', 'It comes in low. It comes in crooked...', dict(wait=1.2)), ('BENTO', "And it lands... on Tito's rubber!", dict(wait=.6))],
           do=[(.6, 'BENTO', 'gesture', 'HC-MOT-030'), ('L1', 'BENTO', 'emo', 'HC-MOT-052')], sfx=[(4.6, 'HC-SFX-063', -8), (6.4, 'HC-SFX-154', -6)], post=2.2)
    return s


def s4():
    s = store('S4', 'One of mine')
    on_the_crate(s, paper=OLD_NEWS)
    listeners(s)
    s.amb(CROWD, -8).amb('HC-SFX-108', -10)
    s.talk(('TITO', 'One of mine?', dict(emo='surprised', to='BENTO', frame='MCU')), ('BENTO', 'The one that smells of tobacco.', dict(emo='smile', frame='MCU')),
           ('TITO', "That's mine, all right.", dict(emo='smile', act='nod', to='BENTO', frame='CU', sfx=[('L0e', 'HC-SFX-154', -4)], post=.8)), wide=None, over=False)
    s.tell('Tito has had no tobacco since Easter. But for a week he walks like a man who holds up airplanes.', 'WS', at=(1080, 580, 1.2), post=.8,
           do=[(.4, 'RED', 'gesture', 'HC-MOT-043'), (1.2, 'TITO', 'gesture', 'HC-MOT-039'), (.6, 'NINO', 'emo', 'HC-MOT-052')])
    return s.cut('sand')


def s5():
    s = Sc('S5', 'The old spelling', 'HC-BG-118', 'med_lang_chieu', 'outdoor', bg_opts=dict(doan=1, mua='thu', gio='chieu'))
    s.prop('HC-PRP-984', 140, 850, z=-30, scale=.94)
    s.prop('HC-PRP-988', 1000, 896, z=6, flip=True, chair=False)
    s.who('CLERK', 'HC-CHR-125', 1130, -1, 'stand', V['CLERK'], z=-2).who('BENTO', BENTO, 800, 1, 'stand', V['BENTO'])
    for i, (c, x) in enumerate(((TITO, 650), (NINO, 540), (RED_, 430), (BLUE_, 320))):
        s.who(f'Q{i}', c, x, 1, 'stand', y=886 + 4 * (i % 2), z=-6)
    s.amb('HC-SFX-118', -4).amb('HC-SFX-108', -8)
    s.place('Three months earlier. The dry northeast of Brazil', t1=5.)
    s.shot('WS', on=None, at=(900, 560, 1.1), lines=[('LOUD', 'Rubber for victory! Good pay! A hammock, a hat and a tin mug! Sign here, and be a soldier!', dict(space='radio', wait=.5))], sfx=[(.1, 'HC-SFX-052', -10)])
    s.tell("The war needs rubber, and Japan holds the plantations of Asia. So tens of thousands of poor men are sent into the Amazon to get it. They are called rubber soldiers.", 'FS', on=['BENTO', 'CLERK'], dx=-160,
           do=[(2., 'Q1', 'emo', 'HC-MOT-052'), (4., 'CLERK', 'gesture', 'HC-MOT-028'), (6.5, 'BENTO', 'gesture', 'HC-MOT-031')])
    s.vfx('HC-VFX-983', 0, 0, z=90, screen=True, t0='S2', t1='S3', opts=dict(at_=.5))
    s.hush('WS', None, 4.4)
    s.d['shots'][-1]['at'] = (960, 540, 1.)
    s.talk(('CLERK', "What's this?", dict(emo='doubt', frame='MCU')), ('BENTO', "My name. It's the old spelling.", dict(emo='calm', frame='MCU', post=1.)), wide=None)
    return s.cut('page')


def s6():
    s = store('S6', 'A little more than last year')
    s.who('GASPAR', GASPAR, 420, 1, 'stand', V['GASPAR']).who('NINO', NINO, 1030, -1, 'stand', V['NINO']).who('TITO', TITO, 1180, -1, 'stand').who('BLUE', BLUE_, 1330, -1, 'stand', y=890, z=-10)
    s.prop('HC-PRP-113', 720, 896, z=-3, scale=.94, chi='ca', xep=3, nghieng=.4)
    s.amb('HC-SFX-108', -8).amb('HC-SFX-172', -14).music('HC-MUS-068', -7, t0='S0', t1='S3e', fade_out=2.)
    s.tell('At the Good Hour, Mr. Gaspar weighs your rubber. Then he takes off what you owe him.', 'WS', at=(800, 580, 1.2), sfx=[(.4, 'HC-SFX-166', -10)])
    s.talk(('GASPAR', 'The knife. The hammock. The rice. And the boat that brought you here.', dict(emo='calm', act='write', frame='MCU')), ('NINO', 'How much do I still owe, sir?', dict(emo='worried')),
           ('GASPAR', 'A little more than last year.', dict(emo='smile')), ('NINO', 'More?', dict(emo='surprised', frame='CU')), ('GASPAR', "Don't worry, my boy. When the war is over, we settle everything.", dict(emo='smile', frame='MS')),
           ('NINO', 'And when is it over?', dict(emo='worried')), ('GASPAR', 'Ask the man with the newspaper.', dict(emo='calm', act='shrug', frame='CU')), wide=None, over=False)
    s.tell("The newspaper is Mr. Gaspar's too. He hands out one a month, from a drawer with a lock.", 'MS', on='GASPAR', sfx=[('L0e-.6', 'HC-SFX-164', -4)], post=.8)
    return s.cut('ripple')


def s7():
    s = store('S7', 'Just enough rain', 'dem', 2)
    seated(s, 'BENTO', BENTO, 860, 1, V['BENTO'], hold={'n': OLD_NEWS})
    seated(s, 'TITO', TITO, 1130, -1, V['TITO'])
    s.who('NINO', NINO, 1330, -1, 'stand', V['NINO']).who('RED', RED_, 1440, -1, 'stand').who('BLUE', BLUE_, 1550, -1, 'stand')
    s.amb('HC-SFX-103', -1).amb('HC-SFX-107', -8).music('HC-MUS-066', -5, fade_in=1.5, fade_out=2.)
    s.tell('After the reading they queue up, one by one. Is there anything in there about me?', 'WS', at=(1100, 580, 1.15), do=[(1., 'TITO', 'gesture', 'HC-MOT-041')])
    s.tell('There always is.', 'MCU', on='BENTO', wait=.2)
    s.talk(('TITO', 'Did it rain at my place?', dict(emo='worried', tone='quiet')), ('BENTO', 'Just enough. Your wife has planted beans.', dict(emo='tender', act='read', tone='quiet')), ('TITO', 'The newspaper knows my wife?', dict(emo='surprised', frame='CU')),
           ('BENTO', "It's a big newspaper.", dict(emo='smile', frame='MS', post=1.2)), wide='MS')
    return s.cut('curtain')


def s8():
    s = store('S8', 'Better land', 'toi', 7)
    on_the_crate(s, paper=('HC-PRP-980', dict(head='', date='1945')))
    listeners(s, full=False)
    s.d['look'] = 'trung_tinh'
    s.amb(WATER, -10).amb('HC-SFX-108', -10).music('HC-MUS-069', -5, fade_in=1.5, fade_out=2.)
    s.place('1945')
    s.tell("Two years go by. The news never misses a Sunday. But there is more room to sit.", 'WS', at=(960, 560, 1.1))
    s.tell("When a man doesn't come any more, his hat stays on the hook.", 'MS', at=(330, 690, 2.9), cam=SLIDE, post=.6)
    s.talk(('BENTO', 'Chico has moved to another branch of the river. Better land. He says: look after my hat.', dict(emo='calm', frame='MCU', act='read')),
           ('NINO', 'A lot of people are moving there.', dict(emo='doubt', to='TITO', frame='MCU')), ('TITO', 'Must be very good land.', dict(emo='sad', to='NINO', frame='CU', tone='quiet', post=1.8)), wide=None, over=False)
    return s.cut('mist')


def s9():
    s = Sc('S9', 'Shoes that are too big', 'HC-BG-084', 'trung_tinh', 'outdoor', bg_opts=dict(gio='sang'))
    s.who('DORA', DORA, 1150, -1, 'stand', V['DORA']).who('NINO', NINO, 640, 1, 'stand', V['NINO']).who('BOAT', BOATMAN, 1420, -1, 'stand', V['BOAT'], y=880, z=-10).who('TITO', TITO, 480, 1, 'stand', y=890, z=-8)
    s.prop(CRATE, 1290, 896, z=-4)
    s.amb(WATER, -5).amb('HC-SFX-111', -14).amb(BIRDS, -9)
    s.place('June 1946')
    s.tell('The boat brings salt, lamp oil, and a woman in shoes that are much too big.', 'WS', at=(960, 560, 1.08), do=[(.4, 'DORA', 'move', 890, dict(dur=4.6, gait='HC-MOT-157'))])
    s.shot('CU', on=None, at=(890, 840, 3.4), dur=1.8)
    s.talk(('DORA', "I'm looking for my husband. Chico. Tall, can't spell. He wrote that he works here.", dict(emo='firm', to='NINO', frame='MCU')),
           ('NINO', 'He moved to another branch, ma\'am. It was in the newspaper.', dict(emo='worried', to='DORA')), ('DORA', 'In which newspaper?', dict(emo='doubt', to='NINO', frame='CU', post=.8)), wide=None)
    s.talk(('BOAT', "I'm going back now. Same price as coming.", dict(emo='calm', to='DORA', frame='MCU')), wide=None, over=False)
    s.tell('She had paid for one direction.', 'WS', at=(1000, 560, 1.12), do=[(.2, 'DORA', 'face', 1), (.4, 'BOAT', 'face', 1), (.5, 'BOAT', 'move', 2100, dict(dur=5., gait='HC-MOT-017'))], sfx=[(1.5, 'HC-SFX-169', -14)], post=1.8)
    return s


def s10():
    s = store('S10', 'His hat', 'sang', 7)
    s.who('DORA', DORA, 760, -1, 'stand', V['DORA']).who('BENTO', BENTO, 1080, -1, 'stand', V['BENTO'])
    s.amb(WATER, -10).amb('HC-SFX-108', -9).music('HC-MUS-069', -6, fade_in=1.5, fade_out=2.)
    s.tell("The shoes were Chico's. He had left his good pair at home, to save them.", 'FS', on='DORA', dx=-120, do=[(1., 'DORA', 'move', 630, dict(dur=3., gait='HC-MOT-157'))])
    s.tell('The hat was his too.', 'MCU', on='DORA', do=[(.2, 'DORA', 'gesture', 'HC-MOT-039')], post=1.2)
    s.talk(('BENTO', "He's doing well there, they say.", dict(emo='worried')), ('DORA', 'Who says?', dict(emo='firm', do=[(0, 'DORA', 'face', 1)])), ('BENTO', 'The paper.', dict(emo='afraid', frame='CU', wait=.7)),
           ('DORA', "Then I'd like to hear it read.", dict(emo='firm', frame='MCU', post=.8)), wide=None)
    return s.cut('ink')


def grove(id, title, time='truoc_sang', lamps=0, man=0., bag=True):
    s = Sc(id, title, 'HC-BG-110', 'trung_tinh', 'outdoor', bg_opts=dict(gio=time, den=lamps))
    return s.prop('HC-PRP-151', 540, 880, z=-30, scale=.92, dua=.35, nam=man, mu=.3)


def s11():
    s = grove('S11', 'The general')
    s.prop(CRATE, 1030, 896, z=-8).who('BENTO', BENTO, 1036, -1, SEAT, V['BENTO'], hold={'n': NEWS})
    s.prop('HC-PRP-157', 860, 896, z=5)
    s.amb(NIGHT, -3).amb('HC-SFX-107', -9).music('HC-MUS-068', -7, t0='S1', fade_out=2.)
    s.tell('The night before every reading, Bento practises alone. He studies the picture for hours.', 'WS', at=(900, 600, 1.25))
    s.vfx('HC-VFX-980', 0, 0, z=90, screen=True, t0='S1', t1='S2', opts=dict(zoom=2.5, dy=190, hands='', night=True))
    s.shot('WS', on=None, at=(960, 540, 1.), lines=[('BENTO', 'This is a general. Big hat. Small beard.', dict(wait=.6))], post=.7)
    s.talk(('BENTO', 'He has won something.', dict(emo='smile', frame='MCU')), ('BENTO', "No. He's sad. He misses his mother.", dict(emo='sad', frame='CU', tone='sad')), ('BENTO', 'No. He needs rubber.', dict(emo='firm', frame='CU', act='nod', wait=.8)), wide=None, over=False)
    s.tell('The general always needed rubber.', 'WS', at=(900, 600, 1.2), post=.8)
    return s


def s12():
    s = store('S12', 'Standing on their heads', 'sang', 7)
    on_the_crate(s)
    s.who('DORA', DORA_HAT, 1090, -1, FLOOR, V['DORA'], y=916, z=8).who('NINO', NINO, 1220, -1, FLOOR, V['NINO'], y=916, z=8)
    seated(s, 'TITO', TITO, 1350, -1, V['TITO'])
    seated(s, 'RED', RED_, 1480, -1)
    s.who('MAN', BROTHER, 1610, -1, 'stand')
    s.amb(CROWD, -9).amb('HC-SFX-108', -10).music(VIOLA, -4, t0='S0', t1='S3e', fade_out=.6)
    s.place('July 1946')
    s.tell("Bento's thirty-eighth reading. Dora sits at the front.", 'WS', at=(1050, 560, 1.12))
    s.talk(('BENTO', 'The great battle is about to begin! And here is the general himself!', dict(emo='smile', frame='MS', do=[('L0', 'BENTO', 'gesture', 'HC-MOT-125')])),
           ('BENTO', 'He says: men, I have everything. All I need is rubber!', dict(emo='firm', frame='MCU')), ('TITO', 'Again? What does he do with it?', dict(emo='doubt', to='BENTO', frame='MCU', sfx=[('L0e', 'HC-SFX-154', -5)])), wide=None, over=False)
    s.talk(('DORA', "He's holding it...", dict(emo='doubt', to='NINO', frame='CU', tone='quiet')), ('NINO', "Shh, ma'am. This is the good part.", dict(emo='smile', to='DORA', frame='CU', tone='quiet')), wide=None, over=False)
    s.vfx('HC-VFX-980', 0, 0, z=90, screen=True, t0='S6')
    s.shot('WS', on=None, at=(960, 540, 1.), lines=[('KE', 'She was the only person in the room who could see it.', dict(wait=.4)), ('KE', 'The letters were standing on their heads.', dict(wait=.4))], post=1.8)
    return s


def s13():
    s = store('S13', 'The right way round', 'dem', 7)
    seated(s, 'DORA', DORA_HAT, 1180, 1, V['DORA'], hold={'n': NEWS})
    s.amb(NIGHT, -3).amb(WATER, -9)
    s.tell('That evening she borrowed the paper, to wrap up some fish.', 'WS', at=(1180, 580, 1.2))
    s.tell('Then she turned it the right way round.', 'MCU', on='DORA', wait=.4)
    s.vfx('HC-VFX-980', 0, 0, z=90, screen=True, t0='S2', t1='S3', opts=dict(a=180., b=0., at_=.4, night=True, hands='#b9804f', cuff='#4f7f86'))
    s.shot('WS', on=None, at=(960, 540, 1.), lines=[('DORA', 'Peace.', dict(wait=2.6, tone='quiet')), ('DORA', 'The eighth of May... 1945.', dict(wait=1., tone='quiet', say='The eighth of May. Nineteen forty-five.'))], sfx=[(.5, 'HC-SFX-124', -4)], post=.8)
    s.talk(('DORA', "That's last year.", dict(do=[(0, 'DORA', 'hold', {'n': RIGHT_WAY})], emo='surprised', frame='CU', tone='quiet', post=1.6)), wide=None, over=False)
    s.shot('WS', on=None, at=(1180, 560, 1.1), lines=[('KE', 'The war had been over for fourteen months.', dict(wait=.5)), ('KE', 'And out in the forest the lamps were lighting up again. It was two in the morning, and the general needed rubber.', dict(wait=.5))], cam=PULL, post=1.4,
           do=[(.3, 'DORA', 'look', (1900, 560)), (.3, 'DORA', 'emo', 'HC-MOT-054')])
    s.music('HC-MUS-019', -4, t0='S4', fade_in=1.5, fade_out=2.)
    return s.cut('lights')


def s14():
    s = grove('S14', 'The big line', 'sang')
    s.who('BENTO', BENTO, 940, 1, 'stand', V['BENTO'], hold={'n': NEWS}).who('DORA', DORA_HAT, 1190, -1, 'stand', V['DORA'])
    s.amb(BIRDS, -4).amb('HC-SFX-108', -9)
    s.talk(('DORA', 'Read me the big line.', dict(emo='calm')), ('BENTO', 'With pleasure. The general thanks every man who...', dict(emo='smile', act='read')), ('DORA', 'Turn it round.', dict(emo='tender', frame='CU', post=.6)), wide='MS')
    s.vfx('HC-VFX-980', 0, 0, z=90, screen=True, t0='S3', t1='S4', opts=dict(a=180., b=0., at_=.7, over=2.4))
    s.shot('WS', on=None, at=(960, 540, 1.), dur=5.2, sfx=[(.8, 'HC-SFX-124', -4)])
    s.hush('CU', 'BENTO', 2., emo='afraid', do=[(0, 'BENTO', 'hold', {'n': RIGHT_WAY})])
    s.talk(('BENTO', 'How long have you known?', dict(emo='afraid', tone='quiet')), ('DORA', "Since you showed us the general. It's a ship, Bento.", dict(emo='tender')), ('BENTO', 'I did think he looked wet.', dict(emo='sad', frame='CU', post=1.2)),
           ('DORA', "You can't read.", dict(emo='calm', frame='MCU')), ('BENTO', 'Not a word. Please. Don\'t tell them.', dict(emo='worried', frame='MS', post=.6)), wide=None)
    return s


def s15():
    s = grove('S15', 'The first lie', 'truoc_sang', man=1.)
    s.d['look'] = 'cq_dem_vay'
    s.who('BENTO', 'HC-CHR-997', 940, -1, 'stand', V['BENTO'], hold={'n': OLD_NEWS}).who('SICK', RED_, 700, 1, 'stand', hidden=True, z=4)
    s.prop('HC-PRP-157', 1060, 896, z=5)
    s.prop('HC-PRP-982', 540, 790, z=6, t0='S1+3.4', t1='S2', scale=1.1)
    s.amb(NIGHT, -4).music('HC-MUS-066', -4, fade_in=1.5, fade_out=2.)
    N = dict(space='narrator')
    s.shot('FS', on=None, at=(760, 640, 1.45), lines=[('BENTO', "In my first month here a man lay down, and he wouldn't get up. He wouldn't eat.", dict(N, wait=.6))], do=[(.6, 'BENTO', 'emo', 'HC-MOT-056'), (2., 'BENTO', 'gesture', 'HC-MOT-032')])
    s.shot('MS', on=None, at=(740, 690, 1.95), lines=[('BENTO', "There was a newspaper. It had come round a fish. I picked it up, and I said: it says here they're waiting for you.", dict(N, wait=.4))], do=[(.6, 'BENTO', 'gesture', 'HC-MOT-036')], sfx=[(3.4, 'HC-SFX-005', -8)], post=.6)
    s.shot('FS', on=None, at=(780, 640, 1.45), lines=[('BENTO', 'And he got up.', dict(N, wait=.8)), ('BENTO', 'The next month there were two of them. Then ten.', dict(N, wait=1.))],
           do=[(0, 'SICK', 'show', None), (0, 'BENTO', 'emo', 'HC-MOT-052'), (.2, 'SICK', 'emo', 'HC-MOT-052'), (1., 'SICK', 'gesture', 'HC-MOT-044')], post=.6)
    for q in s.d['props']:
        if q['id'] == 'HC-PRP-151':
            q['t1'] = 'S2'
    s.prop('HC-PRP-151', 540, 880, z=-30, scale=.92, dua=.6, nam=0., mu=.3, t0='S2')
    return s


def s16():
    s = grove('S16', 'As long as a cup takes to fill', 'sang')
    s.prop(CRATE, 934, 896, z=-8).who('BENTO', BENTO, 940, 1, SEAT, V['BENTO']).prop(CRATE, 1206, 896, z=-8).who('DORA', DORA_HAT, 1200, -1, SEAT, V['DORA'])
    s.amb('HC-SFX-108', -8).amb('HC-SFX-053', -12)
    s.talk(('BENTO', "I didn't mean to lie. I meant to get him to eat his soup.", dict(emo='sad')), ('DORA', 'And Chico?', dict(emo='worried', frame='CU', post=.6)), ('BENTO', 'Fever. Eleven days. I was with him. Then I hung up his hat.', dict(emo='sad', tone='sad')),
           ('DORA', 'And moved him to better land.', dict(emo='tears', frame='CU', tone='sad')), ('BENTO', "I couldn't think of anywhere better.", dict(emo='tears', frame='CU', tone='quiet', post=2.2)), wide='MS')
    s.talk(('DORA', 'Now I have some news for you. The war is over.', dict(emo='calm', frame='MS', wait=.8)), ('BENTO', 'Over? All of it?', dict(emo='surprised')), ('DORA', 'For more than a year.', dict(emo='sad')), ('BENTO', 'Last month I started a big battle.', dict(emo='afraid', frame='CU', post=1.4)), wide=None)
    s.vfx('HC-VFX-982', 0, 0, z=90, screen=True, t0='S9')
    s.shot('WS', on=None, at=(960, 540, 1.), lines=[('KE', 'Then he named the men who had died since that May.', dict(wait=.5)), ('BENTO', 'Chico. Big Pedro. Luis. The one who sang.', dict(wait=.7, tone='quiet')), ('KE', 'It took as long as a cup takes to fill.', dict(wait=1.4))], sfx=[(.6, 'HC-SFX-053', 0)], post=1.6)
    return s.cut('ripple')


def s17():
    s = Sc('S17', 'On one leg', 'HC-BG-110', 'trung_tinh', 'outdoor', bg_opts=dict(gio='sang', den=0))
    s.who('DORA', DORA_HAT, 620, -1, 'stand', V['DORA']).who('BENTO', BENTO, 880, -1, 'stand', V['BENTO'])
    s.amb(BIRDS, -5).amb('HC-SFX-108', -10).music(VIOLA, -7, t0='S1', fade_in=2., fade_out=2.)
    s.tell('They told nobody. Bento was afraid the men would lie down again. Dora was angry, because she could see it too.', 'WS', at=(840, 580, 1.2), do=[(.4, 'DORA', 'emo', 'HC-MOT-058'), (.4, 'BENTO', 'emo', 'HC-MOT-056')])
    s.tell('So she taught him to read.', 'FS', on=['DORA', 'BENTO'], wait=.4, do=[(.2, 'DORA', 'gesture', 'HC-MOT-031'), (.2, 'DORA', 'emo', 'HC-MOT-051')], post=.4)
    s.vfx('HC-VFX-981', 0, 0, z=90, screen=True, t0='S2', t1='S3', opts=dict(letters='P', at_=.8))
    s.shot('WS', on=None, at=(960, 540, 1.), lines=[('DORA', 'This one stands on one leg.', dict(wait=1.)), ('BENTO', 'Like a heron.', dict(wait=.5)), ('DORA', "It's a P.", dict(wait=.4))], post=.8)
    s.talk(('DORA', 'We have to tell them, Bento.', dict(emo='firm', do=[(0, 'DORA', 'face', 1)])), ('BENTO', 'When I can really read it.', dict(emo='worried', post=.8)), wide='MS')
    s.vfx('HC-VFX-981', 0, 0, z=90, screen=True, t0='S5', opts=dict(letters='PEACE', at_=.4, gap_=1.1))
    s.shot('WS', on=None, at=(960, 540, 1.), lines=[('KE', 'By the end of July, he could read one word.', dict(wait=3.4))], post=1.8)
    return s


def s18():
    s = store('S18', 'A little', 'sang', 7)
    s.who('GASPAR', GASPAR, 440, 1, 'stand', V['GASPAR'], hold={'n': ('HC-PRP-980', dict(turn=0., head='', date='', pic='crowd', s=.15))}).who('DORA', DORA_HAT, 740, -1, 'stand', V['DORA'])
    s.amb('HC-SFX-108', -8).amb(WATER, -11)
    s.tell('Dora sewed shirts for the store, and was paid in salt.', 'WS', at=(700, 580, 1.25), do=[(.5, 'DORA', 'gesture', 'HC-MOT-028')])
    s.talk(('GASPAR', 'You are looking at my labels, madam. You can read?', dict(emo='smile')), ('DORA', 'A little.', dict(emo='doubt')), ('GASPAR', "How nice. There isn't much call for it here.", dict(emo='calm', frame='CU', do=[('L0e-.4', 'GASPAR', 'drop', 'n')])), wide=None)
    s.tell('He put away his own newspaper, wrapped her salt, and picked up his fan.', 'MS', on=['GASPAR', 'DORA'], do=[(0, 'GASPAR', 'drop', 'n'), (1.4, 'GASPAR', 'gesture', 'HC-MOT-028'), (2.2, 'DORA', 'hold', {'n': 'HC-PRP-981'})], sfx=[(1.2, 'HC-SFX-005', -4)], post=.9)
    return s.cut('curtain')


def s19():
    s = Sc('S19', 'Nobody can go home', 'HC-BG-017', 'cq_dem_vay', 'hut', bg_opts=dict(mam=False))
    s.prop(STOOL, 696, 930, z=-6, cao=80, w=100).who('NINO', NINO, 700, 1, 'asleep', V['NINO'], y=930).who('BENTO', BENTO, 960, -1, 'kneel', V['BENTO'], y=930, hold={'n': NEWS}).who('DORA', DORA_HAT, 1230, -1, 'stand', V['DORA'], y=915)
    s.prop('HC-PRP-982', 752, 872, z=12, t0='S4+.4', t1='S7', scale=.85, jump=.6)
    s.amb('HC-SFX-131', -8).amb(NIGHT, -8).music('HC-MUS-067', -5, fade_in=2., fade_out=2.)
    s.tell("That week, Nino didn't get up.", 'WS', at=(960, 620, 1.25))
    s.talk(('NINO', 'Bento... are we winning?', dict(emo='tired', to='BENTO', tone='quiet', frame='MCU', wait=.6)), wide=None, over=False)
    s.tell('Bento looked at Dora. A month ago he would have had it ready.', 'MS', on=['BENTO', 'DORA'], do=[(0, 'BENTO', 'face', 1), (0, 'BENTO', 'look', 'DORA'), (0, 'BENTO', 'emo', 'HC-MOT-056'), (0, 'DORA', 'emo', 'HC-MOT-054')], post=.6)
    s.hush('CU', 'DORA', 1.6, emo='sad')
    s.shot('MS', on=None, at=(840, 800, 2.), lines=[('BENTO', "Latest news. They're waiting for a man named Nino. Nobody can go home without him.", dict(wait=.6, tone='quiet'))], do=[(0, 'BENTO', 'face', -1), (0, 'BENTO', 'look', 'NINO'), (0, 'BENTO', 'emo', 'HC-MOT-062')])
    s.talk(('NINO', 'Nobody?', dict(emo='surprised', to='BENTO', tone='quiet', frame='CU')), ('NINO', "Then I'd better get up tomorrow.", dict(emo='tender', to='BENTO', tone='quiet', frame='MCU', wait=.9)), wide=None, over=False)
    s.tell(["Dora didn't stop him.", 'And in the morning, Nino got up.'], 'MCU', on='DORA', do=[(.2, 'DORA', 'gesture', 'HC-MOT-045')], post=1.)
    return s


def s20():
    s = store('S20', 'I paid you by believing it', 'dem', 7)
    seated(s, 'TITO', TITO, 1000, 1, V['TITO'])
    seated(s, 'BENTO', BENTO, 1260, -1, V['BENTO'])
    s.amb('HC-SFX-107', -4).amb(WATER, -9)
    s.tell('The night before the August reading, Tito asked him to sit down.', 'WS', at=(1130, 580, 1.2))
    s.talk(('TITO', 'Thirty-eight readings. And it has rained at my place every single month.', dict(emo='calm')), ('BENTO', 'Just enough.', dict(emo='worried', tone='quiet')), ('TITO', 'Son, I come from the driest place in Brazil.', dict(emo='tender', frame='CU', post=1.2)),
           ('TITO', 'I always knew you made up those beans. I paid you by believing it.', dict(emo='tender', frame='MCU')), wide='MS')
    s.hush('CU', 'BENTO', 1.8, emo='tears')
    s.talk(('TITO', "Now I'm asking. Is there anything out there that I ought to know?", dict(emo='firm', frame='MS')), ('BENTO', "Tomorrow. Tomorrow I'll read it properly.", dict(emo='firm', frame='CU', tone='quiet', post=1.4)), wide='MS')
    return s.cut('ink')


def s21():
    s = store('S21', 'One word', 'sang', 7)
    on_the_crate(s)
    seated(s, 'TITO', TITO, 1080, -1, V['TITO'])
    s.who('NINO', NINO, 1210, -1, FLOOR, V['NINO'], y=916, z=8)
    seated(s, 'RED', RED_, 1360, -1)
    s.who('MAN', BROTHER, 1500, -1, 'stand').who('DORA', DORA_HAT, 1640, -1, 'stand', V['DORA'], hold={'n': 'HC-PRP-981'}).who('GASPAR', GASPAR, 440, 1, 'stand', V['GASPAR'])
    s.amb(WATER, -9).amb('HC-SFX-108', -11)
    s.place('August 1946')
    s.tell('The first Sunday in August. The crate. The white shirt.', 'WS', at=(1040, 560, 1.1), post=.5)
    s.hush('MS', 'BENTO', 2.6, emo='afraid', do=[(1.3, 'BENTO', 'hold', {'n': RIGHT_WAY})])
    s.talk(('BENTO', 'P... E... A... C... E.', dict(emo='worried', frame='CU', say='P. . . E. . . A. . . C. . . E.')), ('BENTO', 'Peace.', dict(emo='tender', frame='CU', wait=.8, post=1.2)), wide=None, over=False)
    s.shot('WS', on=None, at=(1180, 600, 1.3), lines=[('BENTO', "This paper is from May of last year. I can't read. I never could. That's the one word I know.", dict(wait=.3))], do=[('L0+2', 'NINO', 'look', 'TITO'), ('L0+3.4', 'RED', 'emo', 'HC-MOT-059'), ('L0+3', 'MAN', 'emo', 'HC-MOT-059')])
    s.talk(('BENTO', "The war is over. Tito, your airplane... there was no airplane.", dict(emo='sad', frame='MCU', post=1.2)), ('NINO', 'And the wheel?', dict(emo='sad', to='BENTO', frame='CU', tone='quiet', post=2.2)), wide=None, over=False)
    return s


def s22():
    s = store('S22', 'I remember the news that day', 'sang', 7)
    s.prop(CRATE, 800, 896, z=-8).who('BENTO', BENTO, 806, 1, SEAT, V['BENTO']).who('MAN', BROTHER, 1100, -1, 'stand', V['MAN'])
    seated(s, 'TITO', TITO, 1300, 1, V['TITO'])
    s.who('RED', RED_, 1500, 1, 'stand').who('BLUE', BLUE_, 1620, 1, 'stand')
    s.amb(WATER, -7).amb('HC-SFX-038', -14)
    s.tell('Nobody hit him. He had rather hoped that someone would.', 'WS', at=(1040, 560, 1.12), post=1.4, do=[(1., 'RED', 'move', 2100, dict(dur=6., gait='HC-MOT-019')), (1.6, 'BLUE', 'move', 2150, dict(dur=6., gait='HC-MOT-019'))])
    s.talk(('MAN', 'My brother died in October.', dict(emo='sad')), ('BENTO', 'I know.', dict(emo='sad', tone='quiet')), ('MAN', 'He lay there and listened to you. He was smiling.', dict(emo='tears', frame='CU')), ('BENTO', 'I know. I remember the news that day.', dict(emo='tears', frame='CU', tone='quiet', post=2.4)), wide='MS')
    return s


def s23():
    s = store('S23', 'Salt', 'sang', 7)
    s.who('GASPAR', GASPAR, 460, 1, 'stand', V['GASPAR']).who('DORA', DORA_HAT, 760, -1, 'stand', V['DORA'], hold={'n': 'HC-PRP-981'}).who('BENTO', BENTO, 990, -1, 'stand', V['BENTO']).who('TITO', TITO, 1120, -1, 'stand', V['TITO']).who('MAN', BROTHER, 1260, -1, 'stand')
    s.amb('HC-SFX-108', -9).amb('HC-SFX-172', -12)
    s.talk(('GASPAR', 'Very moving. But war or no war, a debt is a debt.', dict(emo='calm', frame='MCU')), wide=None, over=False)
    s.tell('Dora was not looking at Mr. Gaspar. She was looking at her salt.', 'MS', on=['DORA', 'BENTO'], do=[(.2, 'DORA', 'look', (770, 760)), (1., 'DORA', 'emo', 'HC-MOT-061')], post=.4)
    s.vfx('HC-VFX-985', 0, 0, z=90, screen=True, t0='S2', t1='S3')
    s.shot('WS', on=None, at=(960, 540, 1.), lines=[('DORA', 'July, 1946.', dict(wait=1.4)), ('DORA', "My salt came wrapped in last month's newspaper.", dict(wait=.8))], sfx=[(.2, 'HC-SFX-124', -4)], post=.6)
    s.talk(('BENTO', 'There are new ones?', dict(emo='surprised', to='GASPAR', frame='CU', tone='quiet', post=1.)), wide=None, over=False)
    s.tell('There was only one drawer on that river with a lock.', 'MS', on='GASPAR', do=[(.2, 'GASPAR', 'emo', 'HC-MOT-057')], sfx=[('L0e', 'HC-SFX-164', -2)], post=1.)
    s.music('HC-MUS-019', -4, t0='S2', fade_in=1., fade_out=1.)
    return s


def s24():
    s = store('S24', 'The drawer', 'sang', 7)
    s.who('GASPAR', GASPAR, 460, 1, 'stand', V['GASPAR']).who('DORA', DORA_HAT, 730, -1, 'stand', V['DORA']).who('BENTO', BENTO, 900, -1, 'stand', V['BENTO']).who('TITO', TITO, 1060, -1, 'stand', V['TITO']).who('MAN', BROTHER, 1200, -1, 'stand')
    s.amb('HC-SFX-108', -10).amb('HC-SFX-172', -12)
    s.vfx('HC-VFX-984', 0, 0, z=90, screen=True, t0='S0', t1='S1')
    s.shot('WS', on=None, at=(960, 540, 1.), lines=[('KE', 'Three years of newspapers, in perfect order.', dict(wait=1.4))], sfx=[(.1, 'HC-SFX-166', -4)], post=1.)
    s.talk(('DORA', 'You knew the war was over.', dict(emo='angry')), ('GASPAR', 'I read it the week it came.', dict(emo='calm')), ('BENTO', 'But you gave me...', dict(emo='worried', to='GASPAR', frame='CU')), ('GASPAR', 'An old one. You never complained.', dict(emo='calm', to='BENTO', frame='MCU')),
           ('DORA', 'And you knew he held it upside down.', dict(emo='firm', to='GASPAR', frame='CU')), ('GASPAR', 'Since the first month. With a voice like that, why turn it round?', dict(emo='smile', to='DORA', frame='CU', post=1.6)), wide='MS', over=False)
    s.hush('CU', 'BENTO', 1.8, emo='tears')
    s.talk(('GASPAR', 'I have never told a lie in my life, madam. I only sell salt.', dict(emo='calm', to='DORA', frame='MCU', post=.6)), wide=None, over=False)
    s.tell('As long as there was a war, there was rubber. All he had to do was hand over the paper.', 'WS', at=(820, 580, 1.2), post=1.2)
    return s


def s25():
    s = store('S25', 'She reads what is there', 'toi', 7)
    s.who('GASPAR', GASPAR, 430, 1, 'stand', V['GASPAR']).who('DORA', DORA_HAT, 860, -1, 'stand', V['DORA'], z=6)
    s.prop('HC-PRP-986', 660, 896, z=4, scale=1.0)
    s.who('BENTO', BENTO, 1080, -1, 'stand', V['BENTO'])
    seated(s, 'TITO', TITO, 1220, -1, V['TITO'])
    s.who('NINO', NINO, 1350, -1, FLOOR, V['NINO'], y=912, z=8).who('MAN', BROTHER, 1480, -1, 'stand').who('RED', RED_, 1600, -1, 'stand')
    s.amb(WATER, -10).amb(NIGHT, -9)
    s.tell('Then Dora turned his big book round, and read it aloud.', 'WS', at=(980, 570, 1.12), sfx=[(1., 'HC-SFX-124', -2)])
    s.talk(('DORA', 'Tito. One knife. One knife. One knife. One knife.', dict(emo='firm', to='GASPAR', frame='MS')), ('DORA', 'How many knives have you got, Tito?', dict(emo='firm', to='TITO', frame='MCU')), ('TITO', "One. It's been blunt since last year.", dict(emo='doubt', to='DORA', frame='MCU')),
           ('DORA', 'Chico. Rice for April. Rice for May. Rice for June.', dict(emo='sad', to='GASPAR', frame='CU', wait=.8)), ('DORA', 'Where did he eat it, Mr. Gaspar?', dict(emo='tears', to='GASPAR', frame='CU', wait=.8, post=2.)), wide=None, over=False)
    s.talk(('GASPAR', 'You read too fast.', dict(emo='worried', to='DORA', frame='CU')), ('BENTO', 'She reads better than I do.', dict(emo='smile', to='TITO', frame='MCU')), ('TITO', "She reads what's there.", dict(emo='firm', to='BENTO', frame='CU', act='nod', post=1.2)), wide=None, over=False)
    return s.cut('page')


def s26():
    s = store('S26', 'Right in front of his door', 'sang', 0)
    s.prop('HC-PRP-142', 712, 896, z=-20, scale=1.0, kieu='van', mo=0., sang=0., tuong=False)
    s.prop('HC-PRP-985', 790, 906, z=-4, scale=1.12, n=12, falling=2.2)
    s.who('TITO', TITO, 1220, -1, 'stand', V['TITO']).who('NINO', NINO, 1350, -1, 'stand').who('MAN', BROTHER, 1480, -1, 'stand').who('RED', RED_, 1610, -1, 'stand')
    s.amb(BIRDS, -5).amb(WATER, -9).music('HC-MUS-068', -6, fade_in=1., fade_out=1.5)
    s.tell("They didn't hit him, and they didn't burn anything. They weighed their own rubber, worked out what they really owed, and left it at his door.", 'WS', at=(1080, 580, 1.15), sfx=[(1. + .9 * k, 'HC-SFX-037', -8) for k in range(5)])
    s.tell('Right in front of his door. It took him two days to get out.', 'FS', at=(800, 650, 1.6), wait=.4, post=1.2)
    return s


def s27():
    s = Sc('S27', 'The fare', 'HC-BG-084', 'trung_tinh', 'outdoor', bg_opts=dict(gio='chieu'))
    s.who('BOAT', BOATMAN, 1160, -1, 'stand', V['BOAT']).who('BENTO', BENTO, 860, 1, 'stand', V['BENTO']).who('TITO', TITO, 720, 1, 'stand', V['TITO']).who('NINO', NINO, 590, 1, 'stand').who('DORA', DORA_HAT, 460, 1, 'stand')
    s.who('BARE', 'HC-CHR-997', 860, 1, 'stand', hidden=True)
    s.amb(WATER, -5).amb('HC-SFX-169', -15)
    s.talk(('BOAT', "Who's paying?", dict(emo='doubt', frame='MCU', to='BENTO')), wide=None)
    s.tell('Bento looked down at his one white shirt.', 'MS', on='BENTO', do=[(.4, 'BENTO', 'look', (870, 800)), (1., 'BENTO', 'gesture', 'HC-MOT-032')], post=.8)
    s.shot('FS', on=['BENTO', 'BOAT'], lines=[('BOAT', 'Where to?', dict(wait=1.2))], do=[(0, 'BENTO', 'hide', None), (0, 'BARE', 'show', None), (0, 'BOAT', 'hold', {'n': 'HC-PRP-996'}), (.3, 'BOAT', 'emo', 'HC-MOT-052')])
    s.talk(('TITO', 'Where it rains just enough.', dict(emo='smile', to='BOAT', frame='MCU', post=1.2)), wide=None, over=False)
    return s.cut('ripple')


def s28():
    s = Sc('S28', 'News from the river', 'HC-BG-980', 'trung_tinh', 'outdoor')
    s.prop(CRATE, 900, 896, z=-8).who('BENTO', 'HC-CHR-997', 906, 1, SEAT, V['BENTO'])
    seated(s, 'TITO', TITO, 1180, -1, V['TITO'])
    s.who('NINO', NINO, 1310, -1, FLOOR, V['NINO'], y=912, z=8).who('DORA', DORA_HAT, 660, 1, 'stand', V['DORA'], y=884, z=-10).who('MAN', BROTHER, 1470, -1, 'stand', y=884, z=-10).who('RED', RED_, 500, 1, FLOOR, y=905)
    s.amb(WATER, -4).amb('HC-SFX-169', -18).amb(NIGHT, -12)
    s.tell('Nineteen days on the river. On the fifth night, it was very quiet.', 'WS', at=(960, 560, 1.06))
    s.talk(('NINO', 'Bento? Is there any news?', dict(emo='worried', to='BENTO', tone='quiet', frame='MCU', post=1.4)), wide=None, over=False)
    s.hush('MCU', 'BENTO', 1.8, emo='sad')
    s.talk(('TITO', 'Go on, son. Make it up. This time we all know.', dict(emo='tender', to='BENTO', frame='CU', post=.8)), wide=None, over=False)
    s.music(VIOLA, -3, t0='S4', fade_in=1.5, fade_out=2.)
    for i, x in enumerate((1010, 1060, 1110)):
        s.prop('HC-PRP-982', x, 900 + 8 * (i % 2), z=14, t0=f'S4+{1.2 + .7 * i}', scale=.8, jump=.7 + .2 * i)
    s.shot('MS', on=['BENTO', 'TITO'], lines=[('BENTO', "News from the river! There's a boat full of soldiers. Not one of them has ever shot anybody.", dict(wait=.3))], do=[(0, 'BENTO', 'emo', 'HC-MOT-052'), (.4, 'BENTO', 'gesture', 'HC-MOT-030'), (3., 'TITO', 'emo', 'HC-MOT-052')], sfx=[('L0e', 'HC-SFX-032', -4)])
    s.talk(('NINO', 'Are they winning?', dict(emo='smile', to='BENTO', frame='MCU')), ('BENTO', "They're going home.", dict(emo='tender', to='NINO', frame='CU', post=1.)), wide=None, over=False)
    s.hush('WS', None, 3.2, cam=None)
    s.d['shots'][-1]['at'] = (960, 560, 1.06)
    return s.cut('mist')


def s29():
    s = Sc('S29', 'It is all true', 'HC-BG-099', 'trung_tinh', 'outdoor')
    s.who('BENTO', 'HC-CHR-997', 760, 1, 'stand', V['BENTO']).who('DORA', DORA_HAT, 600, 1, 'stand', V['DORA'])
    s.prop('HC-PRP-983', 330, 896, z=-20, word='NO FISHING', c='#2f5f7a', w=420, post=True).prop('HC-PRP-983', 1480, 560, z=-25, word='BREAD', w=230).prop('HC-PRP-983', 1160, 896, z=-20, word='SHOES', c='#4f7a4a', w=240, post=True)
    s.crowd(['HC-CHR-012', 'HC-CHR-011', 'HC-CHR-111', 'HC-CHR-119'], 4, 1300, 1720, 884, 896, ['HC-MOT-010'], faces=-1, seed=4, dim=.05)
    s.amb('HC-SFX-167', -5).amb('HC-SFX-111', -10)
    s.place('The port, September 1946')
    s.tell("There was no band. In the port, nobody knew what kind of soldiers they were.", 'WS', at=(960, 540, 1.04), do=[(.6, 'BENTO', 'move', 900, dict(dur=5., gait='HC-MOT-017')), (.6, 'DORA', 'move', 670, dict(dur=5., gait='HC-MOT-157'))])
    s.talk(('BENTO', 'NO... FISHING.', dict(emo='firm', frame='MS', say='No. . . fishing.', do=[(0, 'BENTO', 'face', -1), (0, 'BENTO', 'look', (330, 660))])), ('BENTO', 'SHOES!', dict(emo='smile', frame='MS', say='Shoes!', do=[(0, 'BENTO', 'face', 1), (.1, 'BENTO', 'look', (1160, 660)), (.2, 'BENTO', 'gesture', 'HC-MOT-030')])),
           ('BENTO', 'BREAD!', dict(emo='smile', frame='MCU', say='Bread!', do=[(0, 'BENTO', 'look', (1480, 520))])), ('DORA', "That's right.", dict(emo='smile', to='BENTO', frame='MCU')),
           ('BENTO', "It's all true. It's a bit dull, though.", dict(emo='doubt', to='DORA', frame='MCU', do=[(0, 'BENTO', 'face', -1)])), ('DORA', 'You get used to it.', dict(emo='smile', to='BENTO', frame='CU', post=1.2)), wide=None, over=False)
    return s.cut('lights')


def s30():
    s = Sc('S30', 'Two witnesses', 'HC-BG-006', 'trung_tinh', 'office')
    s.prop('HC-PRP-988', 900, 896, z=4)
    s.who('BENTOO', 'HC-CHR-904', 756, 1, SEAT, V['BENTOO']).who('NINOO', 'HC-CHR-908', 1160, -1, 'stand', V['NINOO'], hold={'n': 'HC-PRP-987'})
    for i, (c, x) in enumerate((('HC-CHR-124', 1300), ('HC-CHR-111', 1420), ('HC-CHR-040', 1540), ('HC-CHR-022', 1660))):
        s.who(f'O{i}', c, x, -1, 'stand', y=892 - 3 * (i % 2), z=-10)
    s.amb('HC-SFX-172', -6).amb('HC-SFX-031', -16)
    s.place('1989')
    s.tell('Forty-three years later, Brazil gave its rubber soldiers a pension. First they had to prove that they had been there. Most of them still could not read the form.', 'WS', at=(1080, 560, 1.12))
    s.tell('So a tall old man in a white shirt read it to them. He read exactly what it said.', 'MS', on='BENTOO')
    s.shot('MS', on=['BENTOO', 'NINOO'], lines=[('NINOO', 'What does it say?', dict(wait=.6))], do=[(0, 'NINOO', 'look', 'BENTOO'), (.2, 'NINOO', 'gesture', 'HC-MOT-028'), (2.2, 'NINOO', 'drop', 'n'), (2.2, 'BENTOO', 'hold', {'n': 'HC-PRP-987'}), (3.4, 'BENTOO', 'hold', {'n': ('HC-PRP-987', dict(turn=0.))})], sfx=[(2.2, 'HC-SFX-124', -6)], post=1.8)
    s.talk(('BENTOO', 'It says you need two witnesses.', dict(emo='calm', act='read', frame='MCU')), ('NINOO', "They're all dead.", dict(emo='sad', frame='MCU')), ('BENTOO', "I'm not. But they say the newsman on that river got everything wrong.", dict(emo='doubt', frame='CU')),
           ('NINOO', 'He did. Every word.', dict(emo='calm', frame='CU', post=.8)), ('NINOO', 'I got up in the morning, though.', dict(emo='tender', frame='CU', post=1.6)), ('BENTOO', 'Name?', dict(emo='calm', frame='MCU')), ('NINOO', 'Nino.', dict(emo='calm', frame='CU', wait=.6)), wide=None, over=False)
    s.hush('CU', 'BENTOO', 2.8, emo='surprised')
    s.talk(('BENTOO', "It says here... they're waiting for a man named Nino.", dict(emo='tears', frame='CU', tone='quiet')), wide=None, over=False)
    s.hush('CU', 'NINOO', 2.6, emo='surprised')
    s.talk(('BENTOO', "Nobody can go home without him.", dict(emo='tender', frame='CU', tone='quiet')), ('NINOO', "Then I'd better sign.", dict(emo='tears', frame='MCU', post=1.)), wide=None, over=False)
    s.shot('WS', on=None, at=(1040, 560, 1.12), lines=[('KE', "It was the only thing he read out that year that wasn't on the paper.", dict(wait=1.))], do=[(.3, 'NINOO', 'gesture', 'HC-MOT-031'), (.3, 'BENTOO', 'emo', 'HC-MOT-052'), (.3, 'NINOO', 'emo', 'HC-MOT-052')], cam=PULL, post=7.5)
    s.text('THE END', 'E-5.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5', 'E', y=970, size=46, c='#efe2c8')
    return s


def film():
    return make('WW2-12', 'The Man Who Read the News', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26, s27, s28, s29, s30)],
                voices=dict(LOUD=V['LOUD']), score=[dict(id=VIOLA, t0='S30', t1='S30e', gain=-3, fade_in=3., fade_out=3.)],
                chapters=[('Lamps in the jungle', 'S1'), ('The Good Hour Store', 'S2'), ('Rubber soldiers', 'S5'), ('Better land', 'S8'), ('The general', 'S11'), ('The right way round', 'S13'), ('One leg, like a heron', 'S17'), ('One word', 'S21'), ('The drawer', 'S23'), ('The river', 'S28'), ('1989', 'S30')])


THUMB = dict(scene='S12', at=11.2, text="HE|CAN'T|READ", side='left', zoom=1.25, dx=330, dy=40)
SEO = dict(
    title="The Upside-Down Newspaper: Brazil's Forgotten WW2 Rubber Soldiers",
    alt_titles=['He Read the War News Upside Down for Three Years', 'The Man Who Read the News | Rubber Soldiers of the Amazon, Animated'],
    description="""The rubber soldiers of the Amazon were tens of thousands of poor men from Brazil's dry northeast, sent into the rainforest during World War 2 to tap rubber for the Allies. Many stayed there for years, in debt to the store that fed them. Some were never told that the war had ended.

The Man Who Read the News is an animated short film about one invented store on one invented river. Once a month, men walk all day through the jungle to hear Bento read the newspaper. He is the best reader on the river. Then Dora arrives, looking for her husband, and sits down in the front row. She is the first person who notices how he holds the paper.

What is real: the recruitment of 1943, the debt to the trading post that could never be paid off, the men who were left behind when the war ended, and the pension that Brazil finally gave them in 1989.

What is invented: Bento, Dora, Tito, Nino, Mr. Gaspar, the Good Hour Store and every word of the news. Historians still disagree about how many men were sent and how many died, so the film gives no figure for the dead.

New animated history stories on this channel, from ancient times to the twentieth century. Subscribe if you like the small stories inside the big ones.""",
    keywords=['rubber soldiers', 'soldados da borracha', 'amazon ww2', 'brazil world war 2', 'battle for rubber', 'forgotten history', 'world war 2 stories', 'ww2 animation', 'amazon rubber history', 'brazil history', 'animated history', 'stickman animation', 'stick figure history',
              'untold ww2 stories'],
    hashtags=['#WW2', '#History', '#Brazil', '#AnimatedShortFilm'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='Would you have told them the truth straight away, or read one more Sunday?')
