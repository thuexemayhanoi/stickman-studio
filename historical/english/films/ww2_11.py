"""The Broken Chair. English film from historical/films/WW2-11.film.txt.

Planted for the last quarter: the chair that never wobbles, the green thread, the rustle under the cushion, a woman frightened of the man with the evening paper, the pictures that face the wall, ten minutes, and "I am always back on Sunday".
"""
import numpy as np

from ...core.registry import asset, get
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

TAU = 2 * np.pi
BLUE = '#2f6a9a'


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


@asset('HC-CHR-972', 'Mother, 22, without her apron', era='WW2', basis='HC-CHR-137 (0); Liverpool 1942')
def kath_out():
    return chr_('HC-CHR-137', 0, drop=('tap_de', '_hoa_tap_de', '_thay', '_het', 'khan_chit'), tint={'#4a6d86': '#b5525a'})


@asset('HC-CHR-973', 'Mother, 48, no quick change', era='WW2', basis='HC-CHR-137 (1); Liverpool 1963')
def kath_mid():
    return chr_('HC-CHR-137', 1, drop=('_thay', '_het'))


@asset('HC-CHR-974', 'Sailor at home, no kitbag', era='WW2', basis='HC-CHR-138; Chinese merchant seaman, Liverpool 1942-1946')
def sam():
    return chr_('HC-CHR-138', drop=('bao_lung', 'quai_vai'))


@asset('HC-CHR-975', 'Brother, 8', era='WW2', basis='HC-CHR-129 without cap and satchel; Liverpool 1953')
def frank_boy():
    return chr_('HC-CHR-129', drop=('flat_cap', '_cap_hoc_tro', 'toc_bup'), tint={'#5b6b4f': '#6f86a0', '#c8553f': '#f2ead8'}, add=[_part('HC-CHR-009', 'cap_hair', c='#1b171c')], hair_c='#1b171c', skin='#f0c9a2', build=dict(belly=.03, wide=1.12))


@asset('HC-CHR-976', 'Brother, 18 to 53, big and kind', era='WW2', basis='HC-CHR-009 without his scarf; Liverpool 1963-1998')
def frank_man():
    return chr_('HC-CHR-009', drop=('muffler', 'quilt'), tint={'#707b66': '#7a5f4c', '#4c463c': '#3c4450'}, add=[_part('HC-CHR-139', 'lapel', 0, c='#7a5f4c', inner='#dfe6ea')], skin='#ecc49c')


@asset('HC-CHR-977', 'Granddaughter at 23 and at 47', era='ALL', basis='HC-CHR-139 (0) with short hair and a mustard jacket')
def jo_grown():
    return chr_('HC-CHR-139', 0, drop=('_thay', '_het', 'toc_sau_vai', 'belt'), tint={'#a8513f': '#c9963c'}, add=[_part('HC-CHR-139', 'side_hair', 1, c='#3a2a26')], hair_c='#3a2a26')


@asset('HC-CHR-978', 'Great-granddaughter, 7, the same chin', era='ALL', basis='HC-CHR-139 (1) in green')
def kit():
    return chr_('HC-CHR-139', 1, tint={'#c9a24a': '#5f9a7a'})


@asset('HC-CHR-979', 'Tea shop owner, hands free', era='WW2', basis='HC-CHR-158 (0); Pitt Street, Liverpool')
def wong():
    return chr_('HC-CHR-158', 0, drop=('_thay', '_het', '_am_tra', 'dat_tay'))


@asset('HC-CHR-981', 'Official in a bowler hat, hands free', era='WW2', basis='HC-CHR-157; aliens office, Liverpool')
def official():
    return chr_('HC-CHR-157', drop=('o_moc', 'cap', 'dat_tay'))


@asset('HC-CHR-982', 'Second official, grey coat', era='WW2', basis='HC-CHR-157 in grey')
def official2():
    return chr_('HC-CHR-157', drop=('o_moc', 'cap', 'dat_tay', 'ria', 'kinh'), tint={'#4a4d5a': '#7a746a', '#5a2f34': '#3f5a4c', '#1f1d24': '#4a3f38'}, build=dict(wide=1.08, jaw=.95))


# ---------------------------------------------------------------- the room
def bowl(g, x, y, r=17, c='#e9eef0'):
    g.poly([(x - r, y - r * .8), (x + r, y - r * .8), (x + r * .55, y), (x - r * .55, y)], c, width=3)
    g.ellipse(x, y - r * .8, r, r * .26, '#fbf6ea', width=2.4)


@asset('HC-PRP-972', 'Front of the dining table, laid for one too many', era='WW2', basis='lies exactly on the table of HC-BG-107, so that people can sit behind it', w=560, h=260)
def dining(g, lunch=1, eggs=1, extra=1, tea=0, cover=0, laptop=0, mess=0, bare=0):
    Y = lambda X, s, H=165: (X * s, 430 + (466 - H) * s - 859)
    for x in (-300, 300):
        a, b = Y(x, 1., 95), Y(x, 1., 0)
        g.line([a, b], 20, '#6d4a32')
    q = [Y(-350, .68), Y(-350, 1.), Y(350, 1.), Y(350, .68)]
    g.poly(q, '#fbf6ea', outline=False)
    g.line(q, 3, '#4a3f38')
    g.poly([Y(-350, 1.), Y(350, 1.), Y(354, 1., 90), Y(-354, 1., 90)], '#e6decd', width=3)
    for k in range(10):
        a, b = Y(-315 + k * 70, 1.), Y(-311 + k * 70, 1., 94)
        g.line([a, b], 3, '#b5ab98', .5)
    if bare:
        return
    if lunch:
        for i, (X, s) in enumerate(((-250, .90), (250, .90), (-190, .75), (190, .75))):
            x, y = Y(X, s)
            g.ellipse(x, y, 38 * s, 10 * s, '#ffffff', width=2.4)
            for j, c in enumerate(('#d9b46a', '#6d9a5a', '#a8623f')):
                g.ellipse(x - 12 * s + 12 * s * j, y - 5, 9 * s, 5 * s, c, width=1.6)
    if extra:
        x, y = Y(0, .745)
        bowl(g, x, y + 2, 20, '#5f8fb8')
        for k in (0, 7):
            g.line([(x + 30 + k + (26 if mess == 2 else 0), y + 8), (x + 34 + k, y - 20)], 4, '#8a4a2c')
    if mess:
        x, y = Y(-60, .86)
        g.ellipse(x, y - 4, 26, 7, '#c9ced0', width=2.4); g.line([(x + 30, y), (x + 70, y - 12)], 5, '#c9ced0')
        g.rect(Y(90, .86)[0], y - 34, 26, 32, '#b5644a', r=4)
    if eggs:
        x, y = Y(-60 if not mess else 40, .87)
        g.ellipse(x, y, 34, 9, '#b9d0d8', width=2.4)
        if cover:
            g.poly([(x - 36, y - 1), (x - 28, y - 20), (x, y - 30), (x + 28, y - 20), (x + 36, y - 1)], '#e4d4d0', smooth=True, width=2.6)
            for k in (-14, 0, 14):
                g.line([(x + k, y - 24), (x + k * 1.3, y - 4)], 2, '#b5525a', .7)
        else:
            for k in (-14, 0, 14):
                g.ellipse(x + k, y - 7 - 5 * (k == 0), 9, 7, '#f3e2c4', width=2)
    if tea:
        x, y = Y(80, .87)
        with g.at(x, y):
            g.rect(-19, -30, 38, 30, '#d9b36a', width=2.6); g.rect(-9, -23, 18, 15, '#b83a2c', outline=False)
            g.line([(0, 0), (0, -30)], 2, '#f0e4c8'); g.line([(-19, -15), (19, -15)], 2, '#f0e4c8')
    if laptop:
        x, y = Y(-120, .90)
        g.poly([(x - 36, y - 40), (x + 32, y - 40), (x + 36, y - 2), (x - 32, y - 2)], '#3a4046', width=3)
        g.poly([(x - 32, y - 2), (x + 36, y - 2), (x + 44, y + 7), (x - 38, y + 7)], '#8a9298', width=2.6)


@asset('HC-PRP-973', 'Kitchen chair, side view', era='WW2', basis='made for this film', w=120, h=200)
def side_chair(g, c='#7a4f34'):
    g.line([(-46, 4), (-46, -100), (-56, -196)], 10, c)
    for y in (-184, -156, -130):
        g.line([(-58, y), (-48, y + 2)], 12, c)
    g.rect(-52, -104, 104, 14, c, r=4)
    g.line([(44, -92), (46, 4)], 10, c)
    g.line([(-46, -46), (44, -46)], 6, c)


@asset('HC-PRP-974', 'A wall of sailors, some facing the wall', era='WW2', basis='made for this film; covers the window of HC-BG-073; no real person', w=880, h=560)
def photo_wall(g, back=7, start=0., step=0., sun=0.):
    """18 frames in 3 rows. The last `back` of them face the wall; step > 0: from second `start` one turns round every `step` seconds."""
    g.rect(-440, -560, 880, 560, '#8a4a38', r=6)
    g.rect(-420, -540, 840, 520, '#c9a77a', r=4)
    order = (2, 7, 10, 4, 12, 15, 8, 0, 5, 13, 17, 1, 11, 3, 16, 6, 9, 14)
    hidden = {k: i for i, k in enumerate(order[:back])}
    r = g.rng('sailors')
    P = [(r.integers(0, 4), r.uniform(.9, 1.1), r.uniform(-3, 3)) for _ in range(18)] if hasattr(r, 'integers') else [(r.randint(0, 3), r.uniform(.9, 1.1), r.uniform(-3, 3)) for _ in range(18)]
    for i in range(18):
        x, y = -350 + 140 * (i % 6), -450 + 172 * (i // 6)
        kind, k, a = P[i]
        u = 1.
        if i in hidden:
            u = 0. if step <= 0 else min(1., max(0., (g.t - start - hidden[i] * step) / .5))
        with g.at(x, y, rot=a):
            w = abs(1 - 2 * u) * 56 + 2 if 0 < u < 1 else 58
            if u > .5:
                g.rect(-w, -70, 2 * w, 140, '#5a3a28', width=4)
                g.rect(-w * .84, -60, 2 * w * .84, 120, '#ead9b4', outline=False)
                if w > 30:
                    c = ('#3a4a5c', '#33517a', '#5a5f66', '#4a4440')[kind]
                    if i == 12:                                                  # Sam: whole figure, feet apart
                        c = '#33517a'
                        for q in (-1, 1):
                            g.line([(q * 5, 10), (q * 20, 50)], 8, '#2a2c38')
                            g.line([(q * 13, -14), (q * 24, 12)], 6, c)
                        g.poly([(-15, -20), (15, -20), (13, 14), (-13, 14)], c, width=2.6)
                        g.ellipse(0, -34, 14, 15, '#e8c39a', width=2.6)
                        g.poly([(-15, -38), (-10, -52), (10, -52), (15, -38)], '#22304a', smooth=True, width=2.6)
                        s = 1.
                    else:
                        g.poly([(-36, 58), (-28, 18), (0, 8), (28, 18), (36, 58)], c, smooth=True, width=2.6)
                        g.ellipse(0, -14, 21 * k, 24, '#e8c39a', width=2.6)
                        if kind == 0:
                            g.poly([(-23, -22), (-20, -40), (20, -40), (23, -22)], '#22304a', width=2.6)
                        elif kind == 1:
                            g.poly([(-22, -20), (-16, -40), (4, -44), (20, -32), (21, -20), (0, -28)], '#1f1a1c', smooth=True, width=2.6)
                        elif kind == 2:
                            g.rect(-24, -40, 48, 14, '#e9e4d6', r=5, width=2.6)
                        else:
                            g.poly([(-21, -16), (-18, -38), (18, -38), (21, -16), (10, -30), (-10, -30)], '#2a2226', smooth=True, width=2.6)
                    yy = -34 if i == 12 else -14
                    d = 5 if i == 12 else 8
                    for q in (-d, d):
                        g.ellipse(q, yy, 2.2, 2.8, '#221a1a', outline=False)
                    g.curve([(-d, yy + 9), (0, yy + 11), (d, yy + 9)], 2, '#7a3a2c')
                if sun:
                    g.glow(0, 0, 90, '#ffe9b0', .16 * sun)
            else:
                g.rect(-w, -70, 2 * w, 140, '#6b4a34', width=4)
                g.rect(-w * .84, -60, 2 * w * .84, 120, '#a58a62', outline=False)
                if w > 30:
                    g.line([(-34, -40), (0, -62), (34, -40)], 2.4, '#4a3a2c')
                    for q in (-38, 38):
                        g.line([(q - 6, 44), (q + 6, 50)], 3, '#5a4632')


@asset('HC-PRP-975', 'Front door with a pane of frosted glass', era='WW2', basis='covers the open door of HC-BG-107', w=190, h=330)
def door(g, hat=1., c='#f0e8d8'):
    g.rect(-96, -330, 192, 332, c)
    g.rect(-62, -296, 124, 176, '#c9b98a', r=6)
    g.vgrad(-58, -292, 116, 168, ['#e8d49a', '#a88a5a'])
    if hat:
        import skia
        with g.clip(skia.Path().addRect(skia.Rect.MakeLTRB(-58, -292, 58, -124))):
            x = 5 * np.sin(g.t * .9)
            k = min(1., hat)
            g.poly([(x - 60, -110), (x - 46, -160), (x, -176), (x + 46, -160), (x + 60, -110)], '#3a2c22', smooth=True, outline=False, alpha=.8 * k)
            g.ellipse(x, -198, 25, 30, '#3a2c22', outline=False, alpha=.8 * k)
            g.ellipse(x, -220, 44, 7, '#3a2c22', outline=False, alpha=.85 * k)
            g.poly([(x - 27, -220), (x - 24, -248), (x, -256), (x + 24, -248), (x + 27, -220)], '#3a2c22', smooth=True, outline=False, alpha=.85 * k)
    g.ellipse(74, -110, 7, 7, '#c9a24e')
    g.rect(-62, -96, 124, 72, c, r=4, width=3)


@asset('HC-PRP-976', 'Mirror on the wall and a candle', era='WW2', basis='made for this film', w=200, h=300)
def mirror(g):
    g.ellipse(0, -210, 74, 96, '#6b4a30')
    g.ellipse(0, -210, 60, 82, '#5a6a72', width=3)
    g.line([(-34, -190), (18, -262)], 7, '#c9d6da', .35); g.line([(-10, -176), (32, -236)], 4, '#c9d6da', .3)
    g.rect(-70, -72, 140, 14, '#6b4a30')
    g.rect(-9, -108, 18, 36, '#efe6cf', r=3)
    f = 1 + .12 * np.sin(g.t * 9) + .08 * np.sin(g.t * 23)
    g.poly([(-6, -110), (0, -134 * (.98 + .02 * f)), (6, -110), (0, -105)], '#ffc85a', smooth=True, outline=False)
    g.glow(0, -120, 190 * f, '#ffc56a', .5)


@asset('HC-PRP-977', 'Coat stand', era='ALL', basis='made for this film: a jumper, a wool cap, two boots', w=150, h=360)
def coat_stand(g):
    a = .8 * np.sin(g.t * .7)
    with g.at(0, 0, rot=a * .5):
        g.line([(0, -10), (0, -330)], 8, '#6b4a30')
        for q in (-1, 1):
            g.line([(0, -60), (q * 34, -2)], 7, '#6b4a30')
            g.rect(q * 34 - 20 + 8 * q, -20, 40, 20, '#2a2c38', r=8)
        g.poly([(-44, -262), (-20, -286), (20, -286), (44, -262), (62, -170), (42, -160), (32, -214), (34, -128), (-34, -128), (-32, -214), (-42, -160), (-62, -170)], '#33517a', width=5)
        g.poly([(-30, -304), (-26, -334), (0, -348), (26, -334), (30, -304)], '#22304a', smooth=True, width=5)
        g.line([(-31, -306), (31, -306)], 11, '#22304a')


# ---------------------------------------------------------------- close-ups
def wood(g, c='#6a4a34'):
    g.vgrad(-400, -300, 2800, 1700, [c, '#2c1f18'])
    for i in range(12):
        g.curve([(-300, 60 + 92 * i), (700, 70 + 92 * i + 12 * np.sin(i)), (2200, 50 + 92 * i)], 5, '#2c1f18', .35)
    g.glow(960, 420, 900, '#ffd9a0', .26)


@asset('HC-VFX-973', "A thing on the table, very close", era='WW2', basis='made for this film', at=(0, 0), z=90, dur=10.)
def close_thing(g, dur=10., code='HC-PRP-110', k=5., cx=960., cy=860., what=(), c='#6a4a34', grow=.004):
    wood(g, c)
    s = k * (1 + grow * g.t)
    with g.at(cx, cy, scale=s):
        get(code)(g, **dict(what))


@asset('HC-VFX-972', 'A file on a desk in an office, only hands', era='WW2', basis='made for this film; the title on the file is the one in the archive, HO 213/926', at=(0, 0), z=90, dur=20.)
def whitehall(g, dur=20., w1=2., x1=6., w2=7.4, x2=11., w3=12.4):
    g.vgrad(-400, -300, 2800, 1700, ['#4d5b4c', '#232c27'])
    g.glow(960, 430, 1000, '#ffd58a', .34)
    with g.at(1010, 590, rot=-3):
        g.rect(-520, -300, 1040, 640, '#c9a66a', r=10)
        g.poly([(-520, -300), (-520, -346), (-240, -346), (-206, -300)], '#c9a66a')
        g.rect(-490, -262, 980, 420, '#d9bb84', outline=False, alpha=.7)
        lines = (('Compulsory repatriation', -170, w1), ('Assisted journeys home', -60, w2), ('Compulsory repatriation', 50, w3))
        import skia
        for i, (s, y, t0) in enumerate(lines):
            u = min(1., max(0., (g.t - t0) / 2.6))
            if u > 0:
                with g.clip(skia.Path().addRect(skia.Rect.MakeLTRB(-480, y - 80, -470 + 950 * u, y + 40))):
                    g.text(s, 0, y, 84, '#2b2f44', style='Italic')
        for y, t0 in ((-196, x1), (-86, x2)):
            u = min(1., max(0., (g.t - t0) / .7))
            if u > 0:
                g.line([(-440, y + 6), (-440 + 880 * u, y - 4)], 8, '#2b2f44')
        t = g.t
        px, py = 420, 210
        for (s, y, t0) in lines:
            if t0 <= t <= t0 + 2.6:
                u = (t - t0) / 2.6
                px, py = -440 + 900 * u, y - 10 + 14 * np.sin(t * 17)
        for y, t0 in ((-196, x1), (-86, x2)):
            if t0 <= t <= t0 + .7:
                px, py = -440 + 880 * (t - t0) / .7, y
        g.line([(px, py), (px + 74, py - 124)], 15, '#2a2226')
        g.limb([(px + 520, py + 760), (px + 280, py + 250), (px + 160, py + 60)], 210, 130, '#3a3f4c')
        g.limb([(px + 178, py + 90), (px + 140, py + 34)], 142, 128, '#f2ede0')
        g.limb([(px + 130, py + 30), (px + 74, py - 22), (px + 44, py - 40)], 104, 66, '#efc8a6')
        g.limb([(px + 116, py + 44), (px + 56, py + 8), (px + 34, py - 30)], 50, 40, '#efc8a6')
    for (x, y, q, c) in ((190, 250, 1, '#5a4a44'), (1760, 230, -1, '#4a5560')):         # two cups of tea, a hand each
        a = .8 * np.sin(g.t * 1.6 + x) * 14
        g.ellipse(x, y, 118, 104, '#f4efe4'); g.ellipse(x, y - 4, 74, 66, '#ffffff'); g.ellipse(x, y - 4, 58, 50, '#a8683a', outline=False)
        g.line([(x + a, y - 6), (x + 70 * q + a, y - 74)], 9, '#c9ced0')
        g.limb([(x + 160 * q, y - 560), (x + 150 * q, y - 240)], 200, 150, c)
        g.limb([(x + 150 * q, y - 250), (x + 142 * q, y - 212)], 150, 140, '#f2ede0')
        g.limb([(x + 142 * q, y - 214), (x + 110 * q + a, y - 130), (x + 74 * q + a, y - 78)], 104, 56, '#e9bf9c')


@asset('HC-VFX-974', "A child's picture of a family", era='WW2', basis='made for this film', at=(0, 0), z=90, dur=10.)
def drawing(g, dur=10.):
    wood(g, '#7a5a44')
    with g.at(960, 560, rot=-3, scale=1 + .004 * g.t):
        g.rect(-640, -420, 1280, 860, '#f6f0e0')
        g.line([(-590, 330), (590, 330)], 10, '#7aa05a')
        g.ellipse(490, -300, 70, 70, '#f2bf4a', width=6)
        g.poly([(-560, 330), (-560, 60), (-420, -60), (-280, 60), (-280, 330)], '#d98a70', width=8)
        g.rect(-450, 190, 70, 140, '#6a8ab0', width=6)
        for x, h, c, skirt, name in ((-150, 330, '#c9574a', 1, 'Mum'), (60, 210, '#c9a24a', 1, 'me'), (220, 180, '#6f86a0', 0, 'Frank'), (430, 390, '#33517a', 0, 'Dad')):
            y = 330 - h
            g.line([(x - 20, 330 - h * .36), (x - 34, 330)], 9, '#3a3438'); g.line([(x + 20, 330 - h * .36), (x + 34, 330)], 9, '#3a3438')
            g.poly([(x - 22, y + h * .30), (x + 22, y + h * .30), (x + (54 if skirt else 30), 330 - h * .34), (x - (54 if skirt else 30), 330 - h * .34)], c, width=6)
            for q in (-1, 1):
                g.line([(x + q * 22, y + h * .34), (x + q * 70, y + h * .54)], 8, c)
            if name != 'Dad':
                g.ellipse(x, y + h * .14, 48, 52, '#f2cfae', width=6)
                for q in (-16, 16):
                    g.ellipse(x + q, y + h * .13, 5, 6, '#2a2226', outline=False)
                g.curve([(x - 16, y + h * .14 + 20), (x, y + h * .14 + 28), (x + 16, y + h * .14 + 20)], 5, '#a8453a')
                g.poly([(x - 50, y + h * .12), (x - 40, y + h * .14 - 54), (x + 40, y + h * .14 - 54), (x + 50, y + h * .12), (x, y + h * .14 - 34)], '#a8562e' if name == 'Mum' else '#1b171c', smooth=True, width=5)
            g.text(name, x, 394, 54, '#5a4a6a', style='Italic')


@asset('HC-VFX-975', 'Ten fingers behind a steamed window', era='WW2', basis='made for this film', at=(0, 0), z=90, dur=10.)
def ten_fingers(g, dur=10.):
    g.vgrad(-400, -300, 2800, 1700, ['#aebcc0', '#7d8f98'])
    for x, w, h in ((180, 300, 760), (1500, 420, 900), (1960, 200, 640)):
        g.rect(x - w / 2, 980 - h, w, h + 200, '#8a6a60', outline=False, alpha=.45)
    up = 1 - np.exp(-max(0., g.t - .5) * 2.4)
    y0 = 1500 - 720 * up + 6 * np.sin(g.t * 2.1)
    g.poly([(740, 1200), (770, 780), (900, 690), (1020, 690), (1150, 780), (1180, 1200)], BLUE, smooth=True, outline=False, alpha=.8)
    g.ellipse(960, 560, 112, 128, '#d9ad86', outline=False, alpha=.9)
    g.poly([(842, 540), (856, 420), (960, 392), (1064, 420), (1078, 540), (960, 500)], '#22304a', smooth=True, outline=False, alpha=.9)
    for q in (-1, 1):
        with g.at(960 + q * 360, y0, rot=q * 5):
            g.limb([(q * -60, 640), (0, 60)], 130, 110, BLUE)
            g.ellipse(0, -40, 84, 92, '#e2b78e', outline=False)
            for i, (a, l) in enumerate(((-62, 150), (-24, 214), (-4, 230), (16, 214), (36, 176))):
                a = np.radians(a * -q)
                g.limb([(44 * np.sin(a), -40 - 44 * np.cos(a)), ((44 + l * .8) * np.sin(a), -40 - (44 + l * .8) * np.cos(a))], 42, 34, '#e2b78e')
    g.rect(-400, -300, 2800, 1700, '#dde6e8', outline=False, alpha=.34, shade_k=0)
    r = g.rng('steam')
    for _ in range(46):
        x, y, s = r.uniform(0, 1920), r.uniform(0, 1), r.uniform(.02, .06)
        yy = ((y + g.t * s) % 1.) * 1080
        g.line([(x, yy - 50), (x, yy)], 5, '#f4f8f8', .4); g.ellipse(x, yy, 6, 9, '#f8fbfb', outline=False, alpha=.7)
    for x in (640, 1290):
        g.rect(x - 16, -300, 32, 1700, '#6a2f28')
    g.rect(-400, -300, 2800, 340, '#6a2f28', outline=False)


# ---------------------------------------------------------------- people and helpers
JO12 = 'HC-CHR-127'


def _set(code, base, k, name, **o):
    asset(code, name, era='WW2', basis=f'{base} ({k})')(lambda: chr_(base, k, drop=('_thay', '_het'), **o))
    return code


KATH = _set('HC-CHR-983', 'HC-CHR-137', 0, 'Mother, 22 to 35')
KATHOLD = _set('HC-CHR-984', 'HC-CHR-137', 2, 'Mother, old')
CON9 = _set('HC-CHR-985', 'HC-CHR-139', 1, 'Daughter, 9')
CON20 = _set('HC-CHR-986', 'HC-CHR-139', 0, 'Daughter, 20')
CON55 = _set('HC-CHR-987', 'HC-CHR-139', 2, 'Daughter, 44 to 55')
CON79 = _set('HC-CHR-988', 'HC-CHR-139', 3, 'Daughter, 79')
WONGOLD = _set('HC-CHR-989', 'HC-CHR-158', 1, 'Tea shop owner, 90')
KATHOUT, KATHMID, SAM, FRANK8, FRANK, JO23, KIT, WONG, BOWLER, BOWLER2, SAILOR = ('HC-CHR-972', 'HC-CHR-973', 'HC-CHR-974', 'HC-CHR-975', 'HC-CHR-976', 'HC-CHR-977', 'HC-CHR-978', 'HC-CHR-979', 'HC-CHR-981', 'HC-CHR-982', 'HC-CHR-138')
MATE = 'HC-CHR-994'

V = dict(KATH='EN-19', KATHOLD='EN-26', CON9='EN-28', CON20='EN-33', CON='EN-31', FRANK8='EN-29', FRANK='EN-06', FRANKOLD='EN-13', SAM='EN-03', WONG='EN-05', WONGOLD='EN-15', JO12='EN-30', JO='EN-20', OFF='EN-10', PIKE='EN-25', W1='EN-06', W2='EN-15', KIT='EN-28')
DANCE, BED, HUSH, EMPTY_SEAT, YEARS, NAMES = 'HC-MUS-054', 'HC-MUS-066', 'HC-MUS-067', 'HC-MUS-069', 'HC-MUS-079', 'HC-MUS-080'
KETTLE, CLOCK, RAIN, SHIP, STEPS, RUSTLE = 'HC-SFX-126', 'HC-SFX-020', 'HC-SFX-105', 'HC-SFX-095', 'HC-SFX-038', 'HC-SFX-005'
SEAT = 'HC-MOT-006'


def room(id, title, year, gio='sang', look='trung_tinh', chair=True, **table):
    """The dining room, always from the same place: door on the left, the chair at the far end."""
    s = Sc(id, title, 'HC-BG-107', look, 'room', bg_opts=dict(thap_nien=year, gio=gio, ghe_trong=False))
    if chair:
        s.prop('HC-PRP-109', 960, 742, z=-20, scale=1.36)
    s.prop('HC-PRP-972', 960, 859, z=-5, **table)
    return s


def left(s, key, chr, face=1, vox=None, base=SEAT, **o):
    s.prop('HC-PRP-973', 584, 862, z=4, scale=1.08)
    return s.who(key, chr, 588, face, base, vox, y=850 if 'CHR-985' not in chr else 836, z=6, **o)


def right(s, key, chr, face=-1, vox=None, base=SEAT, **o):
    s.prop('HC-PRP-973', 1336, 862, z=4, scale=1.08, flip=True)
    return s.who(key, chr, 1332, face, base, vox, y=850 if 'CHR-985' not in chr else 836, z=6, **o)


def far(s, key, chr, x, face, vox=None, y=716, **o):
    """Behind the table."""
    o.setdefault('scale', .88)
    return s.who(key, chr, x, face, SEAT, vox, y=y, z=-9, **o)


ROOM = (960, 640, 1.42)


def s1():
    s = room('S1', 'One too many', 1953, extra=1)
    s.who('KATH', KATH, 700, 1, 'HC-MOT-123', V['KATH'], y=880, z=8)
    right(s, 'CONNY', CON9, vox=V['CON9'], emo='doubt')
    far(s, 'FRANKY', FRANK8, 830, 1, V['FRANK8'])
    s.amb('HC-SFX-179', -4).amb(CLOCK, -10)
    s.music(DANCE, -4, fade_in=2., t0='S3')
    s.shot('WS', at=(960, 660, 1.62), cam=PUSH, lines=[('KE', 'Every Sunday, for fifty years, a woman in Liverpool laid the table for one person too many.', dict(wait=.8))], sfx=[(.6, KETTLE, -3), (3.2, KETTLE, -6)], post=.5)
    s.talk(('CONNY', "Who's that one for?", dict(emo='doubt', to='KATH', wait=.4)),
           ('KATH', 'For the man who left.', dict(emo='calm', wait=.5)),
           ('CONNY', "If he's left, why does he get chopsticks?", dict(emo='doubt', to='KATH')),
           ('KATH', 'So that we remember he left.', dict(emo='firm', wait=.5)),
           ('FRANKY', 'Can I have his potatoes?', dict(emo='smile', to='KATH', post=1.)), wide=None)
    s.shot('WS', at=(960, 620, 1.9), lines=[('KE', 'And nobody was ever allowed to sit in his chair. It was broken, she said.', dict(wait=.6)), ('KE', 'It took her family forty-five years to ask what was wrong with it.', dict(wait=.6))], cam=PUSH, post=1.)
    s.shot('WS', at=(960, 640, 1.42), lines=[], dur=6.4, sfx=[(1., SHIP, -5)])
    s.card('THE BROKEN CHAIR', 'A story from the Second World War, and after it', 'S7+.5', 'S7+6.')
    s.place('Liverpool, 1953', 'S7+.8', 'S7+6.')
    return s


def s2():
    s = room('S2', 'Broken on the inside', 1953)
    s.who('KATH', KATH, 640, 1, 'stand', V['KATH'], y=884, z=8)
    right(s, 'CONNY', CON9, vox=V['CON9'])
    far(s, 'FRANKY', FRANK8, 830, 1, V['FRANK8'])
    s.who('PIKE', 'HC-CHR-117', 1130, -1, 'stand', V['PIKE'], y=716, z=-9, scale=.92, emo='smile')
    s.amb('HC-SFX-179', -4).amb(CLOCK, -10)
    s.tell('Sometimes a neighbour did not know.', 'WS', at=ROOM, wait=.4, do=[(.8, 'PIKE', 'move', 1040, dict(dur=1.4, gait='HC-MOT-018'))], post=.3)
    s.shot('MCU', on='KATH', lines=[('KATH', "Don't! It's broken.", dict(wait=.2, gain=2))], do=[('L0', 'KATH', 'emo', 'HC-MOT-057'), ('L0', 'KATH', 'gesture', 'HC-MOT-048')], sfx=[(.1, 'HC-SFX-166', -6)], post=.6)
    s.talk(('PIKE', 'It looks sound to me, Mrs. Lee.', dict(emo='doubt', to='KATH')),
           ('KATH', "It's broken on the inside.", dict(emo='firm', to='PIKE', wait=.8, post=.9)), wide=None, over=False)
    s.shot('MCU', on='CONNY', lines=[('KE', 'Connie was nine and a half. She had noticed that the chair never wobbled.', dict(wait=.5))], do=[(0, 'CONNY', 'emo', 'HC-MOT-061'), (0, 'CONNY', 'look', (960, 600)), (2.6, 'CONNY', 'look', 'KATH')], post=1.)
    return s


def s3():
    s = Sc('S3', 'The back step', 'HC-BG-103', 'trung_tinh', 'yard', bg_opts=dict(canh='ngay', cua_xe=False))
    s.prop('HC-PRP-006', 830, 900, z=-6, scale=1.3); s.prop('HC-PRP-006', 1030, 900, z=-6, scale=1.3)
    s.who('CONNY', CON9, 840, 1, SEAT, V['CON9'], y=884, emo='sad')
    s.who('KATH', KATH, 1040, -1, SEAT, V['KATH'], y=884)
    s.vfx('HC-VFX-974', screen=True, z=90, t0=0, t1='S1')
    s.amb('HC-SFX-002', -7).amb('HC-SFX-056', -9)
    s.shot('MS', lines=[('KE', 'At school she drew her family. She was asked why her father had no head.', dict(wait=.8)), ('KE', "She didn't know what to put there.", dict(wait=.5))], sfx=[(.3, 'HC-SFX-145', -4, 0., 3.)], post=.8)
    s.place('1954', 'S1+.2', 'S1+5.')
    s.talk(('CONNY', 'They say Dad was sent back.', dict(emo='sad', wait=.6)),
           ('KATH', 'Who says?', dict(emo='worried', wait=.4)),
           ('CONNY', 'Everybody at school.', dict(emo='sad')),
           ('KATH', 'Nobody sent him anywhere. He went.', dict(emo='firm', wait=1., post=.5)), wide='MS', every=99)
    s.shot('MS', on=['CONNY', 'KATH'], lines=[('KATH', "You be angry with him, Connie. You be as angry as you like. It'll keep you warm.", dict(wait=.6))], do=[('L0', 'KATH', 'gesture', 'HC-MOT-043'), ('L0+1', 'KATH', 'emo', 'HC-MOT-062'), ('L0e', 'KATH', 'look', (1500, 500)), ('L0e', 'KATH', 'emo', 'HC-MOT-054')], cam=PULL, post=1.8)
    return s.cut('page')


def s4():
    s = room('S4', 'The knock', 1953, 'toi', 'ww1_lan_dem')
    left(s, 'KATH', KATH, vox=V['KATH'])
    right(s, 'CONNY', CON9, vox=V['CON9'])
    far(s, 'FRANKY', FRANK8, 830, 1, V['FRANK8'])
    s.prop('HC-PRP-975', 522, 712, z=-40, hat=1.)
    s.place('1955')
    s.amb('HC-SFX-179', -6).amb('HC-SFX-002', -12)
    s.shot('WS', at=ROOM, lines=[], dur=3.4, sfx=[(1.4, 'HC-SFX-162', 2, -.4)], do=[(1.6, 'KATH', 'gesture', 'HC-MOT-048'), (1.6, 'KATH', 'emo', 'HC-MOT-057'), (1.6, 'KATH', 'look', (520, 520)), (1.8, 'CONNY', 'look', (520, 520)), (1.8, 'FRANKY', 'look', (520, 520))])
    s.shot('MS', on='KATH', at=(560, 600, 2.3), lines=[('FRANKY', 'Do we owe somebody money?', dict(tone='quiet', wait=.8)), ('KATH', 'Shh.', dict(tone='quiet', wait=.2))], do=[('L1', 'KATH', 'gesture', 'HC-MOT-042')], post=1.4)
    s.shot('MCU', on='CONNY', lines=[('KE', 'Nobody breathed. Then the letter box opened, and in came the Liverpool Echo.', dict(wait=.8))], do=[(0, 'CONNY', 'look', 'KATH'), (0, 'CONNY', 'emo', 'HC-MOT-061')], sfx=[('L0+2.6', 'HC-SFX-124', 1)], post=.7)
    s.talk(('CONNY', 'Mum. You were frightened of the newspaper.', dict(emo='doubt', to='KATH', wait=.5)),
           ('KATH', "Depends what's in it.", dict(emo='tired', wait=.8, post=1.3)), wide=None, over=False)
    return s.cut('ink')


def s5():
    s = room('S5', 'A change of name', 1963, 'chieu')
    s.who('KATH', KATHMID, 620, 1, 'stand', V['KATH'], y=884, z=8)
    s.who('CONYO', CON20, 1290, -1, 'stand', V['CON20'], y=884, z=8, hold={'n': 'HC-PRP-978'}, emo='firm')
    far(s, 'FRANK', FRANK, 820, 1, V['FRANK'], y=722)
    s.place('1963')
    s.amb('HC-SFX-179', -6)
    s.music(DANCE, -5, t1='S1+.6', fade_out=.3)
    s.tell('At twenty, Connie wanted a different name.', 'WS', at=ROOM, wait=.8, post=.5)
    s.shot('MS', on='KATH', lines=[], dur=1.9, do=[(.2, 'KATH', 'look', (300, 640)), (.4, 'KATH', 'gesture', 'HC-MOT-046')], sfx=[(.6, 'HC-SFX-174', -2)])
    s.talk(('CONYO', "I'm taking your name, Mum. Doyle. I'm not signing Lee any more for a man who walked out on us.", dict(emo='angry', to='KATH')),
           ('KATH', "You've got his chin. Will you be changing that as well?", dict(emo='calm', to='CONYO', wait=.8)),
           ('FRANK', "I'm keeping Lee. Three letters. I'm always first out of the bank.", dict(emo='smile', to='CONYO', wait=.5)), wide=None, over=False)
    s.shot('WS', at=(960, 640, 1.6), lines=[('KE', 'Her mother did not argue. She only put a potato in the bowl that nobody ate from.', dict(wait=.6))], do=[(.6, 'KATH', 'move', 720, dict(dur=1.6, gait='HC-MOT-024')), (2.4, 'KATH', 'gesture', 'HC-MOT-028'), (.4, 'CONYO', 'look', 'KATH'), (4., 'CONYO', 'emo', 'HC-MOT-054')], post=1.2)
    return s.cut('page')


def teahouse(id, title, back=7, troi='trua', khach=0, look='trung_tinh', **o):
    s = Sc(id, title, 'HC-BG-073', look, 'store', bg_opts=dict(troi=troi, khach=khach))
    s.prop('HC-PRP-974', 722, 740, z=-120, scale=1.0, back=back, **o)
    return s


def s6():
    s = Sc('S6', 'Pitt Street', 'HC-BG-108', 'trung_tinh', 'outdoor', bg_opts=dict(gio='sang', den=True))
    s.who('CONYO', CON20, 420, 1, 'stand', V['CON20'])
    s.amb('HC-SFX-111', -8).amb('HC-SFX-167', -10)
    s.tell("A year later she went to Pitt Street, where the Chinese sailors used to drink their tea. She only wanted to know what sort of man leaves.", 'FS', on='CONYO', dx=430, do=[(.5, 'CONYO', 'move', 1130, dict(dur=7., gait='HC-MOT-024'))], cam=SLIDE, post=.6)
    s.place('1964')
    return s


def s7():
    s = teahouse('S7', 'Sunlight', back=7, khach=2)
    s.who('WONG', WONG, 1260, -1, 'stand', V['WONG'])
    s.who('CONYO', CON20, 960, 1, 'stand', V['CON20'])
    for i, (c, x) in enumerate(((MATE, 300), ('HC-CHR-160', 440), ('HC-CHR-155', 600))):
        s.who(f'M{i}', c, x, 1, 'stand', y=890 + 5 * i, z=-20)
    s.amb('HC-SFX-179', -4)
    s.shot('WS', on=['CONYO', 'WONG'], dx=-120, lines=[('KE', 'The whole tea shop was talking. Then she said his name.', dict(wait=.5))], sfx=[(0, 'HC-SFX-159', -7, 0., 3.4)], post=.6)
    s.talk(('CONYO', "I'm looking for a sailor. Sam Lee.", dict(emo='firm', to='WONG')),
           ('WONG', 'That is a long time ago. There were many Sams.', dict(emo='worried', act='look_back', wait=1., post=.4)), wide=None)
    s.shot('MS', on='CONYO', at=(800, 560, 1.75), lines=[('CONYO', 'Why are those pictures facing the wall?', dict(wait=.6))], do=[(0, 'CONYO', 'face', -1), (0, 'CONYO', 'look', (640, 420))], post=.3)
    s.talk(('WONG', 'The sun. They would fade.', dict(emo='calm', to='CONYO', wait=.5)),
           ('CONYO', 'There is no sun in here.', dict(emo='doubt', to='WONG', wait=.4)),
           ('WONG', 'You see? It works.', dict(emo='smile', to='CONYO', wait=.5, post=.5)), wide=None)
    s.talk(('WONG', "Does your mother know you're here?", dict(emo='worried', to='CONYO', tone='quiet', wait=.6)),
           ('CONYO', 'No.', dict(emo='doubt', to='WONG', wait=.4)),
           ('WONG', 'Then go home, please. Your lunch will get cold.', dict(emo='sad', to='CONYO', wait=.8, post=1.4)), wide='MS')
    s.d['cast']['CONYO']['face'] = 1
    return s.cut('door')


def s8():
    s = room('S8', 'The years', 1953)
    s.vfx('HC-VFX-060', 0, 0, z=-60, nam=('1965', '1972', '1979', '1986'), doi=(3.4, 7., 10.6))
    left(s, 'KATH', KATHMID, vox=V['KATH'])
    s.who('KATHB', KATHOLD, 588, 1, SEAT, V['KATHOLD'], y=850, z=6, hidden=True)
    right(s, 'CON', CON20, vox=V['CON'])
    s.who('CONB', CON55, 1332, -1, SEAT, V['CON'], y=850, z=6, hidden=True)
    far(s, 'FRANK', FRANK, 820, 1, V['FRANK'], y=722)
    s.who('FRANKB', FRANK, 815, 1, SEAT, V['FRANK'], y=722, z=-9, scale=.98, hidden=True)
    far(s, 'JOJO', JO12, 1120, -1, V['JO12'], y=700, hidden=True)
    s.music(DANCE, -3, fade_in=1.)
    s.amb(KETTLE, -12)
    s.shot('WS', at=(960, 640, 1.36), lines=[('KE', 'The wallpaper changed. The television grew, and so did Frank.', dict(wait=1.)), ('KE', 'Somebody had a baby. The baby learned to use a fork.', dict(wait=1.)), ('KE', 'The fourth place stayed where it was. And every few years, some poor visitor put a hand on that chair.', dict(wait=.8))],
           do=[(7.2, 'KATH', 'hide'), (7.2, 'KATHB', 'show'), (7.2, 'CON', 'hide'), (7.2, 'CONB', 'show'), (3.8, 'FRANK', 'hide'), (3.8, 'FRANKB', 'show'), (7.2, 'JOJO', 'show')], post=.2)
    s.shot('WS', at=(960, 620, 1.62), lines=[('KATHB', "Don't sit there!", dict(wait=.2)), ('CONB', "It's broken.", dict(wait=.15)), ('FRANKB', "It's broken.", dict(wait=.05))], do=[('L0', 'KATHB', 'gesture', 'HC-MOT-048'), ('L1', 'CONB', 'gesture', 'HC-MOT-041')], post=1.2)
    return s


def s9():
    s = room('S9', 'Springs', 1987)
    left(s, 'KATHO', KATHOLD, vox=V['KATHOLD'])
    right(s, 'CON', CON55, vox=V['CON'])
    far(s, 'FRANK', FRANK, 790, 1, V['FRANK'], y=722, scale=.98)
    s.who('JOJO', JO12, 1190, -1, 'stand', V['JO12'], y=692, z=-9, scale=.95)
    s.place('1987')
    s.amb('HC-SFX-179', -4).amb(CLOCK, -9)
    s.shot('WS', at=(960, 630, 1.5), lines=[('KE', "Connie's daughter Jo was twelve. One Sunday she simply sat down.", dict(wait=.6))], do=[(1.2, 'JOJO', 'move', 985, dict(dur=1.6, gait='HC-MOT-022')), (3.3, 'JOJO', 'base', SEAT), (3.4, 'KATHO', 'gesture', 'HC-MOT-048'), (3.4, 'KATHO', 'emo', 'HC-MOT-057'), (3.5, 'CON', 'emo', 'HC-MOT-059'), (3.5, 'FRANK', 'look', 'JOJO'), (3.5, 'FRANK', 'emo', 'HC-MOT-059')], sfx=[(3.4, 'HC-SFX-166', -3)], post=1.)
    s.shot('MCU', on='JOJO', lines=[('JOJO', "It's not broken, Nan. It just rustles.", dict(wait=.8))], do=[('L0', 'JOJO', 'look', 'KATHO'), ('L0', 'JOJO', 'emo', 'HC-MOT-052')], sfx=[(.2, RUSTLE, 5), (1.2, RUSTLE, 4)], post=.6)
    s.talk(('KATHO', 'Get up. Get up now, Jo.', dict(emo='afraid', to='JOJO', wait=.3)),
           ('CON', 'Mum, what is it that rustles?', dict(emo='doubt', to='KATHO', wait=.7)),
           ('KATHO', 'Springs.', dict(emo='worried', to='CON', wait=.6)),
           ('FRANK', "That chair hasn't got springs.", dict(emo='doubt', to='KATHO', wait=.6, post=.6)), wide=None, over=False)
    s.shot('MCU', on='CON', lines=[('KE', 'Connie had seen that face before. But this time there was nobody at the door.', dict(wait=.6))], do=[(0, 'CON', 'look', 'KATHO'), (0, 'CON', 'emo', 'HC-MOT-056')], post=1.4)
    return s.cut('ink')


def s10():
    s = Sc('S10', 'Dance hall', 'HC-BG-079', 'cq_ngay_gio', 'hall', bg_opts=dict(ghe_=False, dem=True))
    s.d['look'] = 'trung_tinh'
    s.who('KATH', KATHOUT, 860, 1, 'stand', V['KATH'], emo='smile')
    s.who('SAM', SAM, 1130, -1, 'stand', V['SAM'], emo='smile')
    s.crowd(['HC-CHR-012', 'HC-CHR-119', 'HC-CHR-016', 'HC-CHR-036', 'HC-CHR-004', 'HC-CHR-114'], 10, 180, 1760, 800, 850, ['HC-MOT-001', 'HC-MOT-016'], faces=None, seed=8, s0=.72, s1=.84, dim=.1, drift=6., gap=(740, 1260), emo='HC-MOT-052')
    s.amb('HC-SFX-031', -8)
    s.music(DANCE, 1, fade_in=.8)
    s.place('Liverpool, 1942')
    s.tell('So here is the beginning. It has the same tune, only faster.', 'WS', on=['KATH', 'SAM'], cam=PUSH, wait=.6, post=.4)
    s.talk(('SAM', 'Miss. This month I am rich. Two pounds more. Can I buy a dance?', dict(emo='smile', act='bow')),
           ('KATH', 'Two pounds? Who gave you that?', dict(emo='doubt')),
           ('SAM', 'Nobody gives. All the Chinese sailors in the port said no on the same day. We got two pounds. I lost one tooth.', dict(emo='smile', act='shrug', wait=.5)),
           ('KATH', "Well, dances aren't for sale. You can borrow one.", dict(emo='smile', act='give', wait=.6, post=.5)))
    sway = [(k, 'SAM', 'move', x, dict(dur=1., gait='HC-MOT-017')) for k, x in ((.2, 1070), (1.3, 1150), (2.4, 1070), (3.5, 1150), (4.6, 1070))] + [(k, 'KATH', 'move', x, dict(dur=1., gait='HC-MOT-017')) for k, x in ((.2, 820), (1.3, 900), (2.4, 820), (3.5, 900), (4.6, 840))]
    s.shot('MS', on=['KATH', 'SAM'], lines=[('KATH', "You dance like there's a storm on.", dict(wait=1.6)), ('SAM', "There isn't?", dict(wait=.5))], do=[*sway, ('L1', 'SAM', 'emo', 'HC-MOT-059'), ('L1e', 'KATH', 'emo', 'HC-MOT-052')], post=1.6)
    return s.cut('curtain')


def office(id, title, look='ww1_van_phong', **o):
    s = Sc(id, title, 'HC-BG-006', look, 'office', bg_opts=o)
    s.who('OFF', BOWLER, 1290, -1, 'formal', V['OFF'])
    return s.amb('HC-SFX-179', -4).amb(CLOCK, -8)


def s11():
    s = office('S11', 'A little book')
    s.who('KATH', KATHOUT, 980, 1, 'stand', V['KATH'], emo='smile')
    s.who('SAM', SAM, 740, 1, 'stand', V['SAM'], emo='smile')
    s.vfx('HC-VFX-973', screen=True, z=90, t0='S3', t1='S4', code='HC-PRP-111', k=6.4, cx=900, cy=900, what=dict(mo=1., held=True))
    s.music(BED, -4, t1='S2')
    s.tell('They got married that autumn. Afterwards there was one more form.', 'WS', on=['SAM', 'OFF'], cam=PUSH, wait=.5, post=.3)
    s.talk(('OFF', 'Congratulations, Mrs. Lee. As of this morning you are a foreigner. Please sign here.', dict(emo='calm', to='KATH')),
           ('KATH', 'I was born on Stanhope Street. You can see it from your window.', dict(emo='surprised', to='OFF', wait=.7)), wide=None)
    s.shot('MS', lines=[('KE', 'That was the law. A British woman who married a man from abroad stopped being British.', dict(wait=.5)), ('KE', 'She got a little grey book, with her photograph in it.', dict(wait=.5))], sfx=[(.3, 'HC-SFX-007', 0), (3.2, 'HC-SFX-007', -2)], post=.6)
    s.talk(('OFF', "Do let us know if you are thinking of leaving Stanhope Street.", dict(emo='calm', to='KATH')),
           ('SAM', "Don't worry. I have been a foreigner for years. I show you how it's done.", dict(emo='smile', to='KATH', wait=.6, post=1.2)), wide='MS', over=False)
    return s


def s12():
    s = room('S12', 'Dry land', 1944, chair=False)
    s.prop('HC-PRP-109', 1130, 905, z=2, scale=1.35, moi=1.)
    s.who('SAM', SAM, 1130, -1, SEAT, V['SAM'], y=896, z=6, scale=1.02, emo='smile')
    s.who('CONNY', CON9, 960, 1, 'stand', V['CON9'], y=905, z=10, scale=.62, hold={'n': ('HC-PRP-970', dict())}, emo='smile')
    s.who('KATH', KATH, 740, 1, 'stand', V['KATH'], y=900, z=6, emo='smile')
    s.place('A Sunday in 1944')
    s.amb('HC-SFX-179', -6).amb(SHIP, -12)
    s.music(BED, -3, fade_in=1.5)
    s.shot('WS', at=(960, 680, 1.45), lines=[('KE', 'He made the chair himself, out of tea chests. He sewed the cushion with green wool from an old jumper.', dict(wait=.6))], cam=PUSH, post=.5)
    s.shot('MS', on='SAM', at=(1090, 690, 1.9), lines=[('SAM', 'On the ship I stand. At home I sit. This chair is dry land.', dict(wait=.4))], do=[('L0', 'SAM', 'look', 'KATH')], post=.5)
    s.shot('MS', on='CONNY', at=(1040, 720, 2.), lines=[('KE', 'He taught Connie to use chopsticks. It took one afternoon to move one pea.', dict(wait=.4))], do=[(0, 'SAM', 'look', 'CONNY'), (.6, 'CONNY', 'gesture', 'HC-MOT-028'), (4.4, 'CONNY', 'gesture', 'HC-MOT-210'), (4.4, 'KATH', 'emo', 'HC-MOT-052'), (4.6, 'SAM', 'emo', 'HC-MOT-052')], sfx=[('L0e', 'HC-SFX-032', -1)], post=1.1)
    s.talk(('KATH', "Seven weeks at sea and one lunch at home. When are you back?", dict(emo='tender', to='SAM', wait=.4)),
           ('SAM', 'Sunday.', dict(emo='smile', to='KATH')),
           ('KATH', 'Which Sunday, Sam?', dict(emo='smile', to='SAM', wait=.4)),
           ('SAM', 'I am always back on Sunday.', dict(emo='tender', to='KATH', wait=.5, post=1.4)), wide='MS', every=99, over=False)
    return s.cut('doors')


def s13():
    s = Sc('S13', 'A name for a file', 'HC-BG-004', 'ww1_van_phong', 'office')
    s.vfx('HC-VFX-972', screen=True, z=90, t0=0, w1=2.6, x1=9., w2=10., x2=14.4, w3=15.4)
    s.amb('HC-SFX-179', -4).amb(CLOCK, -9)
    s.place('Whitehall, October 1945')
    s.shot('MS', lines=[('KE', 'The war was over. In London, some gentlemen had tea and opened a new file.', dict(wait=1.2)),
                        ('W1', 'Some of them have wives in Liverpool. Children too.', dict(wait=1.6)),
                        ('W2', "Then it would be better if the newspapers didn't know that they have.", dict(wait=.6)),
                        ('KE', 'Somebody thought the name of the file sounded harsh. He tried a softer one. Then he wrote the first one again.', dict(wait=.8))],
           sfx=[(2.6, 'HC-SFX-004', 0), (9., 'HC-SFX-004', 0), (10., 'HC-SFX-004', 0), (15.4, 'HC-SFX-004', 0), (.8, 'HC-SFX-059', -8), (7., 'HC-SFX-059', -9)], post=1.8)
    return s.cut('page')


def lunch46(id, title, gio='sang', **o):
    s = room(id, title, 1944, gio, chair=True, **o)
    s.prop('HC-PRP-109', 960, 742, z=-21, scale=1.36)
    s.amb(CLOCK, -5).amb('HC-SFX-112', -12)
    return s


def s14():
    s = lunch46('S14', 'Ten minutes')
    s.who('SAM', SAM, 700, 1, 'stand', V['SAM'], y=890, z=8, emo='smile')
    s.who('KATH', KATH, 1220, -1, 'stand', V['KATH'], y=890, z=8, emo='smile')
    far(s, 'CONNY', CON9, 960, 1, V['CON9'], y=690, scale=.72)
    s.place('A Sunday in the summer of 1946')
    s.tell('Lunch was on the table when Kath saw that there was no tea.', 'WS', at=(960, 650, 1.5), cam=PUSH, wait=.5, post=.3)
    s.talk(('SAM', "I go to Wong's. Don't eat all the eggs.", dict(emo='smile', to='KATH')),
           ('KATH', "It's ten minutes, Sam.", dict(emo='smile', to='SAM', wait=.3)),
           ('SAM', 'In ten minutes I could eat all the eggs.', dict(emo='smile', to='KATH', wait=.3)), wide=None, over=False)
    s.shot('WS', at=(960, 650, 1.42), lines=[('KE', "He didn't take his coat. Kath left the door open for him.", dict(wait=2.4))], do=[(.2, 'SAM', 'face', -1), (.3, 'SAM', 'move', 500, dict(dur=2.2, gait='HC-MOT-023')), (2.5, 'SAM', 'hide'), (0, 'KATH', 'look', 'SAM'), (3.4, 'KATH', 'emo', 'HC-MOT-051'), (.4, 'CONNY', 'look', 'SAM')], sfx=[(1., STEPS, 0, -.3, 2.4), (3.4, 'HC-SFX-039', -3, -.5, 4.)], post=1.4)
    return s


def s15():
    s = lunch46('S15', 'The afternoon', cover=0)
    left(s, 'KATH', KATH, face=-1, vox=V['KATH'], emo='calm')
    far(s, 'CONNY', CON9, 960, 1, V['CON9'], y=690, scale=.72)
    s.vfx('HC-VFX-066', 0, 0, z=-4, cua=1460., san=896, rong=420, sang=(.5, 1.))
    s.shot('WS', at=(960, 650, 1.42), lines=[('KE', 'At one the bells stopped.', dict(wait=2.4)), ('KE', 'At two the potatoes were cold.', dict(wait=2.6)), ('KE', 'At four she put a cloth over the eggs.', dict(wait=2.8))],
           do=[(0, 'KATH', 'look', (520, 560)), (6., 'KATH', 'emo', 'HC-MOT-056'), (6., 'CONNY', 'base', SEAT), (9., 'CONNY', 'emo', 'HC-MOT-060'), ('L2', 'KATH', 'emo', 'HC-MOT-054')], sfx=[(0, 'HC-SFX-017', -6, -.3, 2.2)], post=2.6)
    return s.cut('lights')


def s16():
    s = Sc('S16', 'Eleven people', 'HC-BG-108', 'trung_tinh', 'outdoor', bg_opts=dict(gio='sang', den=True))
    s.d['look'] = 'cq_som_mai'
    s.who('SAM', SAM, 960, -1, 'stand', V['SAM'])
    s.who('OFF', BOWLER, 720, 1, 'formal', V['OFF'])
    s.who('OFFB', BOWLER2, 1140, -1, 'stand', V['OFF'])
    s.vfx('HC-VFX-975', screen=True, z=90, t0='S1')
    s.amb('HC-SFX-002', -8).amb('HC-SFX-111', -12)
    s.music(HUSH, -4, fade_in=1.5)
    s.tell(["This is what was happening on Pitt Street.", 'Two men in hats were talking to Sam. They were very polite. They pointed at a car.'], 'WS', on=['OFF', 'OFFB'], dx=40, cam=PUSH, wait=.6, do=[(4.2, 'OFF', 'gesture', 'HC-MOT-030'), (.8, 'SAM', 'look', 'OFF'), (5.4, 'SAM', 'look', 'OFFB'), (5.4, 'SAM', 'emo', 'HC-MOT-056')], post=.8)
    s.shot('MS', lines=[('KE', 'Sam pointed up the hill, to his house. Then he held up ten fingers.', dict(wait=.6)), ('KE', 'Ten minutes.', dict(wait=.9))], sfx=[(0, 'HC-SFX-128', -8, 0., 7.)], post=1.4)
    return s.cut('mist')


def s161():
    s = teahouse('S161', 'Behind the glass', back=0, khach=0)
    s.d['look'] = 'trung_tinh'
    s.who('WONG', WONG, 1080, -1, 'stand', V['WONG'], emo='afraid')
    for i, (c, x) in enumerate((('HC-CHR-122', 300), (MATE, 440), ('HC-CHR-160', 590), ('HC-CHR-001', 740), ('HC-CHR-155', 890), (MATE, 1330), ('HC-CHR-009', 1480))):
        s.who(f'M{i}', c, x, -1, 'stand', y=890 + 4 * (i % 3), z=-20, emo='worried')
    s.prop('HC-PRP-110', 985, 806, z=-30, scale=.62, chi='tra')
    s.amb('HC-SFX-128', -7)
    s.shot('MS', on='WONG', lines=[('WONG', 'We should go out.', dict(tone='quiet', wait=.8))], do=[(0, 'WONG', 'look', 'cam')], post=1.6)
    s.shot('WS', on='WONG', lines=[('KE', 'Eleven people saw it from the tea shop. His tea was still on the counter.', dict(wait=.4)), ('KE', 'Nobody went out.', dict(wait=1.))], cam=PULL, post=2.)
    return s.cut('ink')


def s17():
    s = office('S17', 'Monday', den=True)
    s.who('KATH', KATH, 960, 1, 'baby', V['KATH'], emo='worried', hold={'n': 'HC-PRP-979'})
    s.who('CONNY', CON9, 850, 1, 'stand', V['CON9'], scale=.62, emo='worried', y=904, z=4)
    s.place('Monday', y=170)
    s.vfx('HC-VFX-973', screen=True, z=90, t0='S2', t1='S3', code='HC-PRP-111', k=6.4, cx=900, cy=900, what=dict(mo=1., held=True), c='#5a4636')
    s.talk(('KATH', "My husband went out for tea. Where is he?", dict(emo='worried', to='OFF', wait=.6)),
           ('OFF', 'May I see your book, Mrs. Lee?', dict(emo='calm', to='KATH', wait=1.)), wide='MS')
    s.shot('MS', lines=[('OFF', "Yes. You are a foreigner here yourself. And the children, we'd have to look into the children.", dict(wait=.9))], sfx=[(.3, 'HC-SFX-124', 0)], post=.4)
    s.talk(('KATH', 'My children were born in Liverpool.', dict(emo='angry', to='OFF', wait=.3)),
           ('OFF', 'So were you, Mrs. Lee.', dict(emo='calm', to='KATH', wait=.9, post=1.)), wide=None)
    s.shot('MCU', on='OFF', lines=[('OFF', 'If you ask a lot of questions, somebody has to look carefully. And when we look, we look at the whole family.', dict(wait=.5))], do=[(0, 'OFF', 'look', 'KATH')], post=.6)
    s.shot('MS', on='KATH', at=(905, 690, 1.9), lines=[], dur=3.2, do=[(0, 'KATH', 'emo', 'HC-MOT-057'), (.6, 'KATH', 'look', 'CONNY'), (1.4, 'CONNY', 'look', 'KATH')], sfx=[(.5, CLOCK, 0)])
    return s.cut('ink')


def s18():
    s = Sc('S18', 'A ship', 'HC-BG-009', 'ww1_lan_dem', 'outdoor', bg_opts=dict(khoi=True, cau=True))
    s.crowd([SAILOR, MATE], 9, 880, 1700, 884, 904, ['HC-MOT-010', 'HC-MOT-012', 'HC-MOT-001'], faces=1, seed=3, s0=.93, s1=1., dim=.3, drift=14.)
    s.amb('HC-SFX-110', -4).amb('HC-SFX-002', -8)
    s.shot('WS', at=(1180, 600, 1.12), cam=SLIDE, lines=[('KE', 'Sam sailed on the Tuesday night. Nobody told his wife.', dict(wait=1.)), ('KE', "The ships on the river all sound the same, so she never knew which one was his.", dict(wait=.8))], sfx=[(.5, SHIP, 2), (6.4, SHIP, -2)], post=1.4)
    return s


def s19():
    s = room('S19', 'The lie', 1944, 'toi', 'ww1_lan_dem', chair=False, lunch=0, eggs=0, extra=0)
    s.prop('HC-PRP-109', 1110, 906, z=2, scale=1.5, t1='S1+.8')
    s.prop('HC-PRP-109', 1110, 906, z=2, scale=1.5, lat=1., t0='S1+.8', t1='S4')
    s.prop('HC-PRP-109', 1110, 906, z=2, scale=1.5, moi=1., t0='S4')
    s.prop('HC-PRP-110', 560, 880, z=2, scale=.9, chi='tra', t1='S1')
    s.prop('HC-PRP-976', 400, 760, z=-30, t0='S4')
    s.who('KATH', KATH, 900, -1, 'stand', V['KATH'], y=896, z=6, emo='worried')
    s.vfx('HC-VFX-973', screen=True, z=90, t0='S2', t1='S3', code='HC-PRP-109', k=6., cx=900, cy=960, what=dict(lat=1., mo=.55), c='#4a3a30')
    s.amb('HC-SFX-179', -8)
    s.shot('WS', at=(860, 660, 1.5), lines=[('KE', 'That same night somebody left a packet of tea on her step, knocked on nothing, and ran.', dict(wait=.6))], do=[(1.4, 'KATH', 'move', 660, dict(dur=1.8, gait='HC-MOT-024')), (0, 'KATH', 'look', (540, 800))], sfx=[(.2, 'HC-SFX-178', -10, -.6, 2.)], post=.6)
    s.shot('MS', on='KATH', at=(1040, 700, 1.8), lines=[], dur=3., do=[(0, 'KATH', 'face', 1), (0, 'KATH', 'move', 970, dict(dur=.1, gait='HC-MOT-024')), (.3, 'KATH', 'gesture', 'HC-MOT-124')], sfx=[(.9, 'HC-SFX-166', -2)])
    s.shot('MS', lines=[('KE', 'She put it all in the chair. His papers. Her papers. The tea.', dict(wait=.5))], sfx=[(.4, RUSTLE, 2), (2., RUSTLE, 0), (3.6, RUSTLE, 1)], post=.5)
    s.shot('MS', on='KATH', at=(1040, 720, 1.9), lines=[('KE', 'Then she sewed it up again, with what was left of the green wool.', dict(wait=.4))], do=[(0, 'KATH', 'base', 'HC-MOT-008'), (.3, 'KATH', 'gesture', 'HC-MOT-032')], sfx=[(.4, 'HC-SFX-135', 3), (2.4, 'HC-SFX-135', 3)], post=.6)
    s.shot('MS', on='KATH', at=(480, 610, 2.1), lines=[('KATH', "He's gone.", dict(tone='sad', wait=.8)), ('KATH', 'He left us. He just left us.', dict(tone='sad', wait=1.2)), ('KATH', 'He left.', dict(wait=1.3))],
           do=[(0, 'KATH', 'base', 'HC-MOT-016'), (0, 'KATH', 'move', 560, dict(dur=.1, gait='HC-MOT-024')), (.12, 'KATH', 'face', -1), (0, 'KATH', 'emo', 'HC-MOT-055'), (0, 'KATH', 'look', (400, 540)), ('L2-.4', 'KATH', 'emo', 'HC-MOT-054')], post=.4)
    s.shot('CU', on='KATH', lines=[('KATH', "He left. Eat your lunch, Connie.", dict(wait=1.2)), ('KE', 'The fourth time, her voice was quite steady.', dict(wait=.7))], do=[(0, 'KATH', 'emo', 'HC-MOT-063'), (0, 'KATH', 'look', (400, 540))], post=2.)
    return s.cut('match')


def s20():
    s = Sc('S20', 'The postcard', 'HC-BG-108', 'ww1_lan_dem', 'outdoor', bg_opts=dict(gio='dem', den=True))
    s.d['look'] = 'trung_tinh'
    s.who('KATH', KATHOUT, 500, 1, 'stand', V['KATH'], emo='worried')
    s.who('OFF', BOWLER, 1500, -1, 'stand', V['OFF'], hold=None)
    s.vfx('HC-VFX-973', screen=True, z=90, t0=0, t1='S1', code='HC-PRP-110', k=11., cx=960, cy=960, what=dict(chi='the', mat='chu'))
    s.amb('HC-SFX-002', -7).amb('HC-SFX-111', -14)
    s.music(EMPTY_SEAT, -3, fade_in=1.5)
    s.shot('MS', lines=[('KE', 'A year later a postcard came. It had a stamp from Hong Kong, and it was all in Chinese. Kath could not read one word.', dict(wait=.7))], sfx=[(.2, 'HC-SFX-005', 0)], post=.6)
    s.place('1947', 'S1+.2', 'S1+5.')
    s.shot('WS', on='KATH', dx=420, lines=[('KE', 'She took it to the tea shop. She had her hand up to knock.', dict(wait=.6))], do=[(.2, 'KATH', 'move', 1120, dict(dur=4.4, gait='HC-MOT-024')), (4.6, 'KATH', 'gesture', 'HC-MOT-213')], post=.6)
    s.shot('MS', on=['KATH', 'OFF'], lines=[('KE', 'Then she saw a hat.', dict(wait=.7))], do=[(.5, 'KATH', 'look', 'OFF'), (.8, 'KATH', 'emo', 'HC-MOT-057'), (.8, 'KATH', 'gesture', 'HC-MOT-048'), (2.2, 'KATH', 'face', -1), (2.4, 'KATH', 'move', 880, dict(dur=1.6, gait='HC-MOT-024'))], post=1.2)
    s.shot('CU', on='KATH', lines=[('KATH', "You might be asking after us, Sam. You might be swearing at me. I'll just put it away. For now.", dict(tone='sad', wait=.7))], do=[(0, 'KATH', 'emo', 'HC-MOT-055'), ('L0+1', 'KATH', 'look', (900, 860))], post=1.8)
    return s.cut('page')


def s21():
    s = room('S21', 'The last lunch', 1987, 'chieu', mess=2)
    s.who('KATHO', KATHOLD, 660, 1, 'HC-MOT-123', V['KATHOLD'], y=884, z=8)
    right(s, 'CON', CON55, vox=V['CON'], emo='sad')
    s.place('1998')
    s.amb(CLOCK, -4)
    s.music(DANCE, -9, fade_in=2.)
    s.tell('Kath was seventy-eight. That Sunday she laid everything in the wrong place. Only the chopsticks were right.', 'WS', at=(960, 640, 1.5), wait=.8, post=.5)
    s.talk(('KATHO', "Leave the door open. His lunch will get cold.", dict(emo='tender', wait=.6)),
           ('CON', "Are you still waiting for him? Mum, he left you.", dict(emo='sad', to='KATHO', wait=.8)),
           ('KATHO', 'Did he? Is that what I said?', dict(emo='doubt', to='CON', wait=1.2)),
           ('CON', 'Every Sunday.', dict(emo='sad', to='KATHO', wait=.5)),
           ('KATHO', "I must have been very good at it.", dict(emo='smile', to='CON', wait=1., post=2.2)), wide=None, over=False)
    return s.cut('lights')


def s22():
    s = room('S22', 'Blue thread', 1987, chair=False, bare=1, lunch=0, eggs=0, extra=0)
    s.prop('HC-PRP-109', 960, 906, z=2, scale=1.5, t1='S3+.8')
    s.prop('HC-PRP-109', 960, 906, z=2, scale=1.5, lat=1., t0='S3+.8', t1='S5')
    s.prop('HC-PRP-109', 960, 906, z=2, scale=1.5, lat=1., mo=1., t0='S5')
    s.who('FRANK', FRANK, 1190, -1, 'stand', V['FRANK'], y=896, z=6)
    s.who('CON', CON55, 760, 1, 'stand', V['CON'], y=896, z=6, emo='sad')
    s.who('JO', JO23, 540, 1, 'stand', V['JO'], y=896, z=6)
    s.vfx('HC-VFX-973', screen=True, z=90, t0='S4', t1='S5', code='HC-PRP-109', k=6., cx=880, cy=960, what=dict(lat=1., mo=.3), c='#6a4a34')
    s.amb('HC-SFX-179', -4)
    s.tell('In the week after the funeral they cleared the house.', 'WS', at=(900, 670, 1.42), wait=.6, post=.3)
    s.talk(('FRANK', "The chair can go. It's broken.", dict(emo='tired', to='CON', wait=.3)),
           ('JO', 'What is wrong with it?', dict(emo='doubt', to='FRANK', wait=.4)), wide=None, over=False)
    s.shot('WS', at=(900, 690, 1.5), lines=[('KE', 'They looked at each other. In forty-five years, nobody had asked.', dict(wait=.9))], do=[(.4, 'FRANK', 'look', 'CON'), (.6, 'CON', 'look', 'FRANK'), (0, 'FRANK', 'emo', 'HC-MOT-061'), ('L0e+.2', 'CON', 'gesture', 'HC-MOT-124')], sfx=[('L0e+.6', 'HC-SFX-166', 0)], post=1.6)
    s.shot('MS', lines=[('KE', 'Green thread. One snip.', dict(wait=.7))], sfx=[(2.2, 'HC-SFX-040', 2), (3., RUSTLE, 5)], post=1.4)
    s.shot('MS', on='CON', at=(900, 700, 1.7), lines=[('KE', 'And there was the sound from 1987.', dict(wait=.5))], do=[(0, 'CON', 'base', 'HC-MOT-008'), (0, 'CON', 'emo', 'HC-MOT-059'), (0, 'JO', 'look', (980, 860)), (0, 'FRANK', 'look', (980, 860)), (0, 'FRANK', 'emo', 'HC-MOT-059')], sfx=[(.1, RUSTLE, 5), (1., RUSTLE, 3)], post=1.4)
    return s


def s23():
    s = room('S23', 'Three streets', 1987, chair=False, bare=1, lunch=0, eggs=0, extra=0)
    s.prop('HC-PRP-109', 960, 906, z=2, scale=1.5, lat=1., mo=1.)
    s.who('FRANK', FRANK, 1220, -1, 'HC-MOT-008', V['FRANK'], y=896, z=6, hold={'n': 'HC-PRP-971'})
    s.who('CON', CON55, 760, 1, 'HC-MOT-008', V['CON'], y=896, z=6, hold={'n': 'HC-PRP-978'})
    s.who('JO', JO23, 560, 1, 'stand', V['JO'], y=896, z=6)
    s.amb('HC-SFX-179', -4)
    s.music(HUSH, -6, fade_in=2.)
    s.talk(('FRANK', 'Mum was a foreigner?', dict(emo='surprised', wait=.6)),
           ('JO', 'She was born three streets away.', dict(emo='doubt', to='FRANK', wait=.5)), wide='MS', every=99, over=False)
    s.shot('MCU', on='CON', lines=[('CON', "Mrs. Lee is advised to make no further inquiries.", dict(wait=.7)), ('CON', "It's dated the Monday.", dict(wait=1.))], do=[('L1', 'CON', 'look', (980, 860)), ('L1', 'CON', 'emo', 'HC-MOT-056')], post=.8)
    s.shot('MCU', on='CON', lines=[('CON', "She knew. She knew by the Monday. And she let me hate him for fifty years.", dict(wait=.6))], do=[('L0', 'CON', 'emo', 'HC-MOT-058'), ('L0+3', 'CON', 'emo', 'HC-MOT-055')], post=2.)
    return s.cut('page')


def s24():
    s = Sc('S24', 'The back step again', 'HC-BG-103', 'trung_tinh', 'yard', bg_opts=dict(canh='ngay', cua_xe=False))
    s.prop('HC-PRP-006', 830, 900, z=-6, scale=1.3); s.prop('HC-PRP-006', 1030, 900, z=-6, scale=1.3)
    s.who('CON', CON55, 840, 1, SEAT, V['CON'], y=884, emo='sad')
    s.who('JO', JO23, 1040, -1, SEAT, V['JO'], y=884, emo='sad')
    s.amb('HC-SFX-002', -7).amb('HC-SFX-056', -9)
    s.music(EMPTY_SEAT, -4, fade_in=2.)
    s.talk(('JO', "Why didn't she tell you?", dict(emo='sad', wait=1.2)),
           ('CON', "Because I'd have knocked on every door in that office.", dict(emo='sad', wait=1.)),
           ('JO', 'Yes. You would.', dict(emo='smile', wait=.5)),
           ('CON', "And they'd have looked at the whole family.", dict(emo='worried', wait=.7, post=.5)), wide='MS', every=99)
    s.shot('MS', on=['CON', 'JO'], lines=[('CON', "So she gave me somebody to be angry with. She didn't want a frightened child. She wanted a loud one.", dict(wait=.8)), ('JO', 'Well. It worked.', dict(wait=.9))], do=[('L0', 'CON', 'look', (1500, 500)), ('L0+4', 'CON', 'emo', 'HC-MOT-062'), ('L1', 'JO', 'gesture', 'HC-MOT-043'), ('L1', 'JO', 'emo', 'HC-MOT-052'), ('L1e', 'CON', 'emo', 'HC-MOT-052')], cam=PULL, post=1.8)
    return s


def s25():
    s = teahouse('S25', 'The packet of tea', back=18, khach=1)
    s.who('WONGO', WONGOLD, 1230, -1, 'stand', V['WONGOLD'])
    s.who('CON', CON55, 940, 1, 'stand', V['CON'], hold={'n': 'HC-PRP-995'})
    s.who('JO', JO23, 700, 1, 'stand', V['JO'])
    s.prop('HC-PRP-110', 1090, 806, z=-30, scale=.66, chi='tra')
    s.amb('HC-SFX-128', -9)
    s.vfx('HC-VFX-973', screen=True, z=90, t0='S3', t1='S4', code='HC-PRP-110', k=11., cx=960, cy=960, what=dict(chi='the', mat='chu', sang_=.7))
    s.tell('Mr. Wong was ninety, and still in his shop. He did not look at the postcard first. He looked at the tea.', 'WS', on=['JO', 'WONGO'], dx=40, cam=PUSH, wait=.6, do=[(4., 'WONGO', 'look', (1090, 780)), (4.6, 'WONGO', 'emo', 'HC-MOT-059')], post=.6)
    s.shot('MS', on=['CON', 'WONGO'], lines=[('CON', "It's from my father. Nobody ever read it to her.", dict(wait=.4))], do=[('L0', 'CON', 'look', 'WONGO'), ('L0e-.6', 'CON', 'gesture', 'HC-MOT-028')], post=.5)
    s.shot('MCU', on='WONGO', lines=[('WONGO', "Dear Kath. Every ship tells me, next week.", dict(wait=1.4))], do=[(0, 'CON', 'drop', 'n'), (0, 'WONGO', 'hold', {'n': 'HC-PRP-995'}), (0, 'WONGO', 'look', (1100, 700)), (.4, 'WONGO', 'gesture', 'HC-MOT-036')], post=.6)
    s.shot('MS', lines=[('WONGO', "Can Connie use her chopsticks now? Is my place still there?", dict(wait=.6)), ('WONGO', 'Sunday I come home for lunch.', dict(wait=1.4))], post=1.4)
    s.talk(('CON', 'Which Sunday?', dict(emo='tears', to='WONGO', wait=1.)),
           ('WONGO', "It doesn't say.", dict(emo='sad', to='CON', wait=1.1, post=1.6)), wide=None)
    s.shot('MCU', on='WONGO', lines=[('WONGO', "I stood here, behind this glass. He held up ten fingers. I saw it. I didn't go out.", dict(wait=.5)), ('WONGO', 'The tea on your step was me. I was too much of a coward to knock.', dict(wait=1.1))], do=[(0, 'WONGO', 'look', (400, 560)), ('L1', 'WONGO', 'look', (1090, 780)), ('L1', 'WONGO', 'emo', 'HC-MOT-055')], post=2.)
    return s


def s26():
    s = teahouse('S26', 'The pictures', back=18, khach=1, start=3.4, step=.95, sun=1.)
    s.who('WONGO', WONGOLD, 1180, -1, 'stand', V['WONGOLD'])
    s.who('CON', CON55, 1360, -1, 'stand', V['CON'])
    s.who('JO', JO23, 1530, -1, 'stand', V['JO'])
    s.amb('HC-SFX-179', -4)
    s.music(NAMES, -2, fade_in=1.5)
    knocks = [(3.4 + .95 * i, 'HC-SFX-174', -4) for i in range(18)]
    s.shot('WS', at=(960, 560, 1.12), lines=[('WONGO', 'Fifty years I said it was the sun.', dict(wait=1.)), ('WONGO', 'Chan Yau. Lam Hing. Big Yip, the cook.', dict(wait=1.2)), ('KE', 'Some of them had wives in Liverpool. Some had babies. Most of the babies had been told that he left.', dict(wait=.9)), ('WONGO', 'And Sam.', dict(wait=1.))],
           do=[(2.6, 'WONGO', 'gesture', 'HC-MOT-028'), (5., 'WONGO', 'gesture', 'HC-MOT-030'), (0, 'WONGO', 'look', (700, 420)), (0, 'CON', 'look', (700, 420)), (0, 'JO', 'look', (700, 420))], sfx=knocks, post=1.)
    s.shot('MS', at=(500, 566, 3.1), cam=PUSH, lines=[('JO', "That's your chin.", dict(wait=1.)), ('CON', "Yes. I couldn't get it changed.", dict(wait=.8))], post=1.8)
    return s.cut('glow')


def s27():
    s = room('S27', 'The right word', 2022, laptop=1, lunch=0, eggs=0)
    left(s, 'JO', JO23, vox=V['JO'])
    right(s, 'CON', CON79, vox=V['CON'])
    s.place('August 2022')
    s.amb('HC-SFX-179', -5).amb(SHIP, -14)
    s.tell('In 2022 the Home Office admitted that some of the men, men with wives and children, had been forced on to the ships.', 'WS', at=(960, 640, 1.5), wait=.6, post=.4)
    s.talk(('JO', 'Coerced, they call it. It goes on for pages, Mum.', dict(emo='calm', to='CON')),
           ('CON', 'Is his name in it?', dict(emo='worried', to='JO', wait=.8)),
           ('JO', 'No.', dict(emo='sad', to='CON', wait=1.)),
           ('CON', 'Does it say about the ten minutes?', dict(emo='sad', to='JO', wait=.8)),
           ('JO', 'No.', dict(emo='sad', to='CON', wait=.7)),
           ('CON', "Then you'd better type.", dict(emo='firm', to='JO', wait=.9, post=1.2)), wide=None, over=False)
    return s


def s28():
    s = room('S28', 'Sunday', 2022, tea=1)
    left(s, 'JO', JO23, vox=V['JO'], emo='smile')
    right(s, 'CON', CON79, vox=V['CON'], emo='smile')
    s.who('FRANKO', 'HC-CHR-993', 790, 1, SEAT, V['FRANKOLD'], y=722, z=-9, scale=.94, emo='smile')
    s.who('KIT', KIT, 1120, -1, 'stand', V['KIT'], y=694, z=-9, scale=.95)
    s.vfx('HC-VFX-066', 0, 0, z=-4, cua=1460., san=896, rong=420, sang=(.4, 1.))
    s.prop('HC-PRP-977', 498, 716, z=-40, scale=.84, t0='S6')
    s.place('Sunday')
    s.amb('HC-SFX-179', -5).amb('HC-SFX-112', -12)
    s.shot('WS', at=(960, 640, 1.42), lines=[('KIT', 'Whose chair is this?', dict(wait=.8))], do=[(.2, 'KIT', 'look', (960, 600)), ('L0e', 'CON', 'look', 'KIT'), ('L0e', 'FRANKO', 'look', 'KIT'), ('L0e', 'JO', 'look', 'CON')], post=.8)
    s.shot('MCU', on='CON', lines=[('CON', "It belongs to a man who went out for tea.", dict(wait=.6)), ('CON', "Go on. Sit down. There's nothing wrong with it.", dict(wait=.9))], do=[(0, 'CON', 'look', 'KIT'), ('L1', 'CON', 'emo', 'HC-MOT-062')], post=.6)
    s.shot('MS', on='KIT', at=(960, 560, 2.2), lines=[], dur=3.6, do=[(.2, 'KIT', 'move', 985, dict(dur=1.2, gait='HC-MOT-022')), (1.5, 'KIT', 'base', SEAT), (2., 'KIT', 'emo', 'HC-MOT-052')], sfx=[(1.5, 'HC-SFX-166', -6)])
    s.tell('Then they opened the packet from 1946.', 'WS', at=(960, 640, 1.42), wait=.5, sfx=[(.8, 'HC-SFX-130', -3)], post=.4)
    s.talk(('FRANKO', 'Seventy-six years old. Is it safe?', dict(emo='doubt', to='CON', wait=.3)),
           ('CON', "It's a bit weak. Well, he did say ten minutes.", dict(emo='smile', to='FRANKO', wait=1.1, post=1.)), wide=None, over=False)
    s.shot('WS', at=(960, 640, 1.42), cam=PULL, lines=[('KE', 'The door was open. For a moment somebody seemed to be standing there, with his feet apart, the way you stand on a ship.', dict(wait=1.2)), ('KE', 'It was probably the coat stand.', dict(wait=1.2)), ('CON', "Don't eat all the eggs.", dict(wait=1.3))],
           do=[('L0+1', 'CON', 'look', (500, 560)), ('L0+2', 'CON', 'emo', 'HC-MOT-062'), ('L2', 'CON', 'look', (500, 560)), ('L2e', 'CON', 'emo', 'HC-MOT-052')], sfx=[(.4, SHIP, -8)], post=7.4)
    s.text('THE END', 'E-5.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5', 'E', y=970, size=46, c='#efe2c8')
    return s


@asset('HC-CHR-994', 'Another sailor, brown jumper', era='WW2', basis='HC-CHR-138 in other colours')
def mate():
    return chr_('HC-CHR-138', drop=('mu_len', 'ao_len_thung'), tint={'#33517a': '#6b5a48', '#d8cdb0': '#9aa08c'}, build=dict(wide=1.06, h=.96))


@asset('HC-PRP-971', 'The grey register, small', era='WW2', basis='HC-PRP-111 at the size of a passport', w=80, h=60, held=True)
def small_book(g, held=True):
    with g.at(18, 0, scale=.46):
        get('HC-PRP-111')(g, mo=.8)


@asset('HC-PRP-995', 'The postcard in a hand', era='WW2', basis='HC-PRP-110 at its real size', w=70, h=50, held=True)
def small_card(g, held=True):
    with g.at(14, 10, rot=-6, scale=.46):
        get('HC-PRP-110')(g, chi='the', mat='chu')


@asset('HC-PRP-970', 'Child chopsticks and one pea', era='WW2', basis='made for this film', w=60, h=60, held=True)
def child_sticks(g, held=True):
    g.line([(0, 0), (34, -34)], 5, '#8a4a2c'); g.line([(4, 6), (40, -32)], 5, '#8a4a2c')
    g.ellipse(40, -38, 7, 7, '#6fae4a', width=2.4)


@asset('HC-PRP-978', 'One official sheet of paper', era='WW2', basis='made for this film; the print is only lines', w=60, h=70, held=True)
def sheet(g, held=True):
    with g.at(16, -14, rot=-8):
        g.rect(-26, -36, 52, 70, '#f6efdc', width=3)
        for i in range(6):
            g.line([(-18, -24 + 9 * i), (18 - 7 * (i % 3), -24 + 9 * i)], 2.2, '#5a5550')


@asset('HC-PRP-979', 'Baby in a blanket', era='WW2', basis='made for this film', w=110, h=70, held=True)
def baby(g, held=True):
    g.poly([(-46, -8), (-30, -34), (10, -38), (48, -20), (50, 6), (20, 22), (-30, 18)], '#e9dcc4', smooth=True)
    g.ellipse(-24, -16, 18, 19, '#f0c9a2', width=3)
    g.poly([(-42, -14), (-34, -36), (-10, -34), (-22, -26)], '#1b171c', smooth=True, width=2.4)
    g.curve([(-30, -13), (-26, -11), (-22, -13)], 2.4, '#3a2a26')


asset('HC-CHR-993', 'Brother, 77', era='ALL', basis='HC-CHR-147 (2) without a beard')(lambda: chr_('HC-CHR-147', 2, drop=('beard', '_thay', '_het'), tint={'#7a8a72': '#7a5f4c', '#c9a45a': '#dfe6ea'}, skin='#ecc49c'))


def film():
    return make('WW2-11', 'The Broken Chair', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s161, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26, s27, s28)],
                voices=dict(FRANK=V['FRANK'], CONNY=V['CON9'], CONYO=V['CON20'], W1=V['W1'], W2=V['W2'], OFF=V['OFF'], WONG=V['WONG'], KATH=V['KATH'], CON=V['CON'], JO=V['JO']), score=[dict(id=DANCE, t0='S28', t1='S28e', gain=-1, fade_in=2., fade_out=3.)],
                chapters=[('One too many', 'S1'), ('The front step', 'S3'), ('A change of name', 'S5'), ('Springs', 'S9'), ('Dance hall, 1942', 'S10'), ('Ten minutes', 'S14'), ('Monday', 'S17'), ('The postcard', 'S20'), ('Green thread', 'S22'), ('Sunday', 'S27')])


THUMB = dict(scene='S9', at=7.3, text="DON'T|SIT|THERE", side='left', zoom=1.75, dx=230, dy=60)
SEO = dict(
    title="Why Liverpool's Chinese Sailors Vanished in 1946 | The Broken Chair",
    alt_titles=["She Laid a Place for Him Every Sunday for 50 Years", 'The Broken Chair | A True Injustice of 1946, Animated'],
    description="""In 1946 hundreds of Chinese sailors vanished from Liverpool. They had served on British merchant ships all through the Second World War. Many of their wives and children were told nothing, and some grew up believing that he had simply left.

The Broken Chair is an animated short film about one invented family and that real history. Every Sunday for fifty years Kath lays the table for one person too many. Nobody may sit in the fourth chair. It is broken, she says. Her daughter Connie grows up angry, changes her name, and never asks what is wrong with it.

What is real: the Chinese sailors of Liverpool and their pay rise of 1942, the secret meeting in Whitehall in October 1945 and the file on compulsory repatriation, the law that took British nationality from women who married men from abroad, and the Home Office report of 2022, which admitted that some of the men had been coerced. One study counts 1,362 men sent away.

What is invented: Kath, Sam, Connie, Frank, Jo, Mr. Wong, the chair, the postcard and every word they say. Historians still argue about some of the numbers.

New animated history stories on this channel, from ancient times to the twentieth century. Subscribe if you like the small stories inside the big ones.""",
    keywords=['chinese sailors liverpool', 'forced repatriation 1946', 'liverpool chinatown history', 'pitt street liverpool', 'world war 2 stories', 'ww2 animation', 'british history', 'merchant navy ww2', 'home office report 2022', 'animated history', 'stickman animation',
              'stick figure history', 'untold history', 'family secrets'],
    hashtags=['#WW2', '#History', '#Liverpool', '#AnimatedShortFilm'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='Is there an empty chair, or an old family sentence, that nobody in your house has ever asked about?')
