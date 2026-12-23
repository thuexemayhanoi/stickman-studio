"""Washing Day. English film from historical/films/WW2-10.film.txt.

Planted for the last quarter: the blue shirt that is washed clean although it is clean, the forty-second peg, the shoulders in it, and the officer who stands very still while a button is sewn on.
"""
import numpy as np

from ...core.registry import asset, get
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make


def chr_(base, drop=(), add=(), tint=None, build=None, **top):
    """A variant of an existing character: drop garments by drawing-function name, add new ones, swap colours."""
    s = dict(get(base)())
    s['build'] = dict(s['build'], **(build or {}))
    t = tint or {}
    s['wear'] = [(a, f, {k: t.get(v, v) if isinstance(v, str) else v for k, v in o.items()}) for a, f, o in s['wear'] if f.__name__ not in drop] + list(add)
    s.update({k: t.get(v, v) if isinstance(v, str) else v for k, v in s.items() if k not in ('build', 'wear')})
    s.update(top)
    return s


def _part(code, name, **o):
    """Take one garment from another character."""
    layer, fn, old = next(w for w in get(code)()['wear'] if w[1].__name__ == name)
    return layer, fn, dict(old, **o)


def deep_helmet(g, S, c='#5c6156', y=.20, big=1.):
    """Plain steel helmet in a general shape: high bowl, short rim. No insignia."""
    from ...core import parts
    parts.chin_strap(g, S, '#3b3128', w=.05, y=.2)
    with g.at(*S.skull(0, y), rot=S.roll - 5 * S.f):
        r = S.r * big
        g.poly([(-r * 1.10, r * .16), (-r * 1.12, -r * .30), (-r * .72, -r * .92), (0, -r * 1.10), (r * .72, -r * .92), (r * 1.12, -r * .30), (r * 1.10, r * .06), (0, r * .02)], c, smooth=True)
        g.poly([(-r * 1.30, r * .26), (-r * 1.10, -r * .04), (0, -r * .12), (r * 1.10, -r * .10), (r * 1.34, r * .10), (0, r * .10)], c, smooth=True)


def stitches(g, S):
    """The outline of a cloth badge that has been cut off."""
    q = [S.trunk(u, v) for u, v in ((.80, .012), (.66, .034), (.52, .012), (.66, -.010))]
    for a, b in zip(q, q[1:] + q[:1]):
        for k in (.08, .42, .76):
            g.line([(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k), (a[0] + (b[0] - a[0]) * (k + .2), a[1] + (b[1] - a[1]) * (k + .2))], 3, '#e8d9a8')


def pin_hole(g, S):
    x, y = S.trunk(.82, .040)
    g.ellipse(x, y, S.h * .009, S.h * .009, '#1d1719', outline=False)
    g.ellipse(x, y, S.h * .017, S.h * .017, '#6b6470', outline=False, alpha=.45)


def wet_ends(g, S):
    for i in range(2):
        z = (g.t * .6 + i * .5) % 1.
        x, y = S.skull(.55 - .5 * i, .1)
        g.ellipse(x, y + S.r * 1.6 * z * z, S.r * .06, S.r * .10, '#8fb4c8', outline=False, alpha=.9 * (1 - z))


@asset('HC-CHR-940', 'Polish forced labourer, 27', era='WW2', basis='women taken from Poland to German farms, 1940-1945; the badge has been cut off and only its stitches are left')
def danuta():
    return chr_('HC-CHR-004', drop=('kerchief', 'apron'), tint={'#5d7a8c': '#8a6f56', '#4a5f70': '#5c5148', '#b9a988': '#4b4037', '#8a4a2c': '#3a2c28'},
                add=[_part('HC-CHR-134', 'khan_vuong', c='#7f9a86', nut='cam'), ('trunk', stitches, {})], build=dict(jaw=.58, eye=1.02, brow_w=.95), skin='#ecc9ab')


@asset('HC-CHR-941', 'Village mayor, sixty, with a hole in his lapel', era='WW2', basis='small-town official in Germany, April 1945; no badge is shown')
def kolb():
    return chr_('HC-CHR-005', drop=('arm_ring',), tint={'#5a4a3e': '#a9a198', '#4c4650': '#5a5046', '#7b3433': '#4b5a50'}, add=[('trunk', pin_hole, {})],
                build=dict(h=.97, head=.12, belly=.05, shoulder=.07, arm_w=.032, hunch=5, wide=1.05, jaw=.86, age=.6, neck=.03))


def _toni(helmet=True, coat='#7d7f6c'):
    return chr_('HC-CHR-129', drop=('flat_cap', '_cap_hoc_tro'), tint={'#5b6b4f': coat, '#c8553f': '#d9d0b8'}, add=[('hat', deep_helmet, dict(c='#5c6156', y=.16, big=1.14))] if helmet else [],
                build=dict(h=.92, head=.132, neck=.03, torso=.27, thigh=.225, shin=.222, long=1.06, jaw=.66))


@asset('HC-CHR-942', 'Boy of fifteen in a helmet that is far too big', era='WW2', basis='schoolboys called up in the last weeks of the war; no insignia')
def toni():
    return _toni()


@asset('HC-CHR-943', 'The same boy without helmet and tunic', era='WW2', basis='HC-CHR-942 after noon')
def toni2():
    return _toni(False, '#a88a6a')


@asset('HC-CHR-944', 'Officer in a borrowed blue shirt', era='WW2', basis='HC-CHR-136 in civilian clothes, hair still wet')
def officer2():
    return chr_('HC-CHR-136', drop=('vay', 'pockets', 'belt', 'gang', '_mu_si_quan', 'ung', 'buttons'), tint={'#6a6d62': '#4f84bd', '#3a3d38': '#4f84bd', '#4a4c48': '#6b5a49', '#c9b48a': '#8c7850'},
                add=[('trunk', get('HC-CHR-136')()['wear'][7][1], dict(c='#e9e2cf', n=4, v=.02, lo=.1, hi=.8)), ('hair', wet_ends, {})], shoe='#4a382b')


@asset('HC-CHR-945', 'American corporal, 24', era='WW2', basis='tired infantryman of 1945, drawn in general shapes; no insignia, no weapon')
def reed():
    return chr_('HC-CHR-001', drop=('satchel', 'pencil', 'cap_hair'), tint={'#a08c5e': '#7f8060', '#8f7c52': '#6f7053', '#6e6247': '#6a6549', '#5e5136': '#4b4a38'},
                add=[('hair', get('HC-CHR-129')()['wear'][9][1], dict(c='#6d4a30', dai=.12)), ('hat', deep_helmet, dict(c='#6a6c4e', y=.36, big=1.02))], skin='#efc9a8', build=dict(h=1.04, jaw=.74, nose=.95))


@asset('HC-CHR-946', 'Old villager in a black kerchief', era='WW2', basis='HC-CHR-117 with a kerchief: rural Franconia, 1945')
def zapf():
    return chr_('HC-CHR-117', drop=('toc_uon', 'tay_tui', 'mieng_tui'), tint={'#9a9da4': '#6e6472', '#5a4a5c': '#4a4048'}, add=[_part('HC-CHR-134', 'cap_hair', c='#d6d2cc'), _part('HC-CHR-134', 'khan_vuong', c='#3d3946', nut='cam')])


@asset('HC-CHR-947', 'Villager in a good blouse', era='WW2', basis='HC-CHR-128 without the paper: rural Franconia, 1945')
def brandt():
    return chr_('HC-CHR-128', drop=('to_giay', 'gang', 'dat_tay', 'belt'), tint={'#9296a0': '#8a5f58', '#4a3a34': '#9a6a3e'})


@asset('HC-CHR-948', 'Villager in a white kerchief', era='WW2', basis='HC-CHR-134 in other colours')
def vogel():
    return chr_('HC-CHR-134', tint={'#c9a24a': '#dfe3e4', '#5b6a86': '#6f7f63', '#6d5a5c': '#4f5a66'}, build=dict(h=.93, shoulder=.07, belly=0., wide=.96))


@asset('HC-PRP-940', 'Wooden tub turned upside down', era='WW2', basis='washhouse tub; as high as the crate HC-PRP-006, so that people can sit on it', w=170, h=92)
def tub(g, toe=0.):
    if toe:
        g.ellipse(-86, -9, 24, 12, '#4a3428')
        g.ellipse(-104, -11, 9, 9, '#5f4433', outline=False)
    g.poly([(-78, 0), (-64, -86), (64, -86), (78, 0)], '#a88254')
    for i in range(1, 6):
        k = i / 6 * 2 - 1
        g.line([(78 * k, -2), (64 * k, -84)], 2.4, '#7a5a38', .8)
    for y, w in ((-20, 75), (-64, 68)):
        g.rect(-w, y - 6, 2 * w, 11, '#6f747a', r=3.)
    g.ellipse(0, -86, 65, 9, '#bd9767')


@asset('HC-PRP-941', 'Compost heap with one leather glove', era='WW2', basis='farmyard in spring; the glove belongs to nobody any more', w=430, h=170)
def compost(g):
    r = g.rng('heap')
    g.poly([(-210, 0), (-170, -60), (-90, -112), (10, -132), (100, -104), (176, -52), (212, 0)], '#5a4632', smooth=True)
    for _ in range(46):
        x = r.uniform(-180, 180)
        y = -r.uniform(4, max(8, 120 - abs(x) * .62))
        a = r.uniform(-.5, .5)
        g.line([(x, y), (x + 26 * np.cos(a), y + 26 * np.sin(a))], 4, ('#c2a052', '#8a9a4a', '#a9824a', '#3f3226')[int(r.uniform(0, 3.99))])
    with g.at(64, -88, rot=118):
        g.limb([(0, 30), (0, 0), (4, -34)], 34, 30, '#1c1b20')
        for i, q in enumerate((-13, -3, 7, 16)):
            g.limb([(q, -30), (q * 1.5 + 4, -52), (q * 2 + 12, -62 + 5 * abs(i - 1.5))], 11, 8, '#1c1b20')
        g.limb([(-12, -16), (-30, -28), (-36, -40)], 11, 8, '#1c1b20')
        g.line([(-17, 8), (18, 5)], 3, '#55525c')


@asset('HC-PRP-942', 'Empty line with one small piece of cloth', era='WW2', basis='made for this film', w=1000, h=440)
def last_cloth(g, wind=.4):
    for x in (-470, 470):
        g.rect(x - 9, -430, 18, 430, '#8a6a48')
        g.line([(x - 30, -418), (x + 30, -418)], 9, '#8a6a48')
    g.curve([(-470, -416), (-160, -372), (160, -366), (470, -416)], 4, '#4b4238')
    s = 5 * np.sin(g.t * 2.1) * wind
    g.poly([(-34, -368), (32, -367), (36 + s, -272), (2 + s * .6, -266), (-32 + s, -274)], '#e9e2cf')
    g.line([(-30 + s * .5, -318), (31 + s * .5, -316)], 2, '#cfc5ac')
    for x in (-28, 26):
        g.rect(x - 4, -382, 8, 26, '#c99a5c', r=2.)


@asset('HC-PRP-943', 'Folded sheet with lace', era='WW2', basis='linen from a wedding chest', w=130, h=80, held=True)
def folded(g, held=True):
    for i, c in enumerate(('#e6dfcf', '#f4efe2', '#fbf8ee')):
        g.rect(-58 + 3 * i, 6 - 17 * i, 116 - 6 * i, 17, c, r=5.)
    for i in range(9):
        g.ellipse(-48 + 12 * i, 24, 6, 5, '#fbf8ee')


@asset('HC-PRP-944', 'Helmet left on the stones', era='WW2', basis='general shape, no insignia', w=170, h=80)
def helmet(g, roll=1.):
    k = max(0., 1 - g.t / 3.2) * roll
    with g.at(-260 * k * k, -30, rot=-420 * k * k + 9 * np.sin(g.t * 5) * k - 172):
        g.poly([(-52, 0), (-46, -34), (-18, -50), (18, -50), (46, -34), (52, 0)], '#5c6156', smooth=True)
        g.ellipse(0, 0, 80, 12, '#6b7064')
        g.ellipse(0, 1, 46, 7, '#34352f', outline=False)


@asset('HC-PRP-945', 'White washing seen through the school windows', era='WW2', basis='covers the frost flowers of HC-BG-096: it is April here', w=1100, h=420)
def window_washing(g):
    for i, (x, y, w, h) in enumerate(WINDOWS):
        g.rect(x, y, w, h, '#bcd3dc', outline=False)
        for k in range(3):
            s = 9 * np.sin(g.t * 1.3 + i + k * 1.7)
            a, b = x + 8 + (w - 16) * k / 3, x + 8 + (w - 16) * (k + 1) / 3 - 8
            top = y + 40 + 26 * ((i + k) % 2)
            g.poly([(a, top), (b, top), (b + s, y + h - 24), ((a + b) / 2 + s, y + h - 14), (a + s, y + h - 26)], '#fbf9f2')
            if (i, k) == (1, 1):
                duck(g, (a + b) / 2 + s * .6, top + 120, 1.1)
        g.line([(x, y + 38), (x + w, y + 44)], 3, '#4b4238')
        g.rect(x + w / 2 - 6, y, 12, h, '#e9e4d6', outline=False); g.rect(x, y + h * .5 - 6, w, 12, '#e9e4d6', outline=False)


WINDOWS = ((336, 156, 198, 352), (646, 156, 198, 352), (956, 156, 198, 352))


def duck(g, x, y, s=1.):
    with g.at(x, y, scale=s):
        g.poly([(-34, 8), (-14, -8), (6, -6), (12, -28), (32, -30), (30, -14), (22, 0), (20, 18), (-14, 24)], '#e8b545', smooth=True)
        g.poly([(31, -25), (48, -20), (31, -16)], '#d9702f')
        g.ellipse(22, -20, 3, 3, '#211a18', outline=False)


@asset('HC-PRP-946', 'Laundry basket', era='WW2', basis='willow basket', w=190, h=110)
def basket(g, spill=0.):
    with g.at(0, 0, rot=74 * spill):
        for x, y in ((-46, -84), (0, -96), (44, -82)):
            g.ellipse(x, y, 46, 26, '#f4f0e6')
        g.poly([(-84, -78), (84, -78), (66, 0), (-66, 0)], '#b98f58')
        for j in range(5):
            g.line([(-80 + 3 * j, -66 + 15 * j), (80 - 3 * j, -66 + 15 * j)], 3, '#8a6538')
        g.rect(-90, -86, 180, 13, '#c9a068', r=6.)
    if spill:
        for i, x in enumerate((60, 120, 190)):
            g.ellipse(x, -14 - 4 * (i % 2), 52, 17, '#f4f0e6')


@asset('HC-PRP-947', 'Blue shirt, crumpled', era='WW2', basis='the shirt of HC-PRP-107', w=130, h=120, held=True)
def shirt(g, held=True):
    c = '#4f84bd'
    g.limb([(-26, 0), (-58, 34), (-52, 78)], 30, 24, c)
    g.poly([(-40, -14), (-14, -22), (16, -20), (44, -10), (50, 34), (40, 92), (4, 100), (-34, 88), (-44, 30)], c, smooth=True)
    g.limb([(34, 2), (62, 36), (50, 70)], 28, 22, c)
    g.poly([(-16, -24), (2, -6), (18, -22), (10, -32), (-10, -32)], '#6f9ccb')
    g.curve([(-18, 24), (2, 40), (24, 30)], 3, '#3a659a'); g.curve([(-24, 62), (4, 74), (28, 60)], 3, '#3a659a')


@asset('HC-PRP-948', 'Basin with a blue shirt in the suds', era='WW2', basis='wooden wash basin', w=250, h=130)
def basin(g, c='#4f84bd'):
    b = 4 * np.sin(g.t * 5)
    g.poly([(-60, -96 - b), (-20, -118 + b), (34, -112 - b), (64, -92), (40, -76), (-50, -76)], c, smooth=True)
    g.poly([(-116, -84), (116, -84), (92, 0), (-92, 0)], '#a88254')
    for i in range(1, 7):
        k = i / 7 * 2 - 1
        g.line([(114 * k, -82), (92 * k, -2)], 2.4, '#7a5a38', .8)
    g.rect(-104, -48, 208, 11, '#6f747a', r=3.)
    for i in range(11):
        g.ellipse(-104 + 20.8 * i, -86 - 4 * (i % 3), 13, 10, '#f3f7f8', outline=False)


@asset('HC-VFX-940', 'The village through field glasses', era='WW2', basis='HC-VFX-059 seen through two round lenses', at=(0, 0), z=90, dur=8.)
def glasses(g, dur=8.):
    import skia
    c = g.c
    p = skia.Path()
    p.addRect(skia.Rect.MakeLTRB(-600, -600, 2600, 1800))
    w = 6 * np.sin(g.t * 1.1)
    hole = skia.Path()
    for x in (690, 1230):
        hole.addCircle(x + w, 540, 430)
    hole = skia.Op(hole, hole, skia.PathOp.kUnion_PathOp)
    c.save(); c.clipPath(hole, True); c.translate(-90 + w, 40)
    get('HC-VFX-059')(g, dur=dur, gio=(1.2, 3., 7.), troi=('#8fb3cf', '#e6eef0'))
    c.restore()
    c.drawPath(skia.Op(p, hole, skia.PathOp.kDifference_PathOp), skia.Paint(Color=0xFF0B0A0C, AntiAlias=True))
    c.drawPath(hole, skia.Paint(Color=0xFF2A2A30, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=16))


MARTA, LENA, OFFICER, DANUTA, KOLB, TONI, SHIRT, REED, ZAPF, BRANDT, VOGEL = 'HC-CHR-134', 'HC-CHR-135', 'HC-CHR-136', 'HC-CHR-940', 'HC-CHR-941', 'HC-CHR-942', 'HC-CHR-944', 'HC-CHR-945', 'HC-CHR-946', 'HC-CHR-947', 'HC-CHR-948'
V = dict(MARTA='EN-21', LENA='EN-28', OFFICER='EN-10', DANUTA='EN-18', KOLB='EN-16', TONI='EN-11', FRITZ='EN-04', REED='EN-02', ZAPF='EN-27', BRANDT='EN-22', CAPTAIN='EN-06', SOLDIER='EN-12')
WOMEN = [VOGEL, BRANDT, ZAPF, 'HC-CHR-004', 'HC-CHR-026', 'HC-CHR-012']
OLDMEN = ['HC-CHR-124', 'HC-CHR-115', 'HC-CHR-040', 'HC-CHR-003', 'HC-CHR-022']
ACC, SOFT, BREATH = 'HC-MUS-053', 'HC-MUS-066', 'HC-MUS-067'
WASH, FAR, WIND, CLOTH, DRIP, BIRDS, STEP = 'HC-SFX-094', 'HC-SFX-054', 'HC-SFX-002', 'HC-SFX-040', 'HC-SFX-053', 'HC-SFX-112', 'HC-SFX-039'
SHEET, SPLASH, ROOM = {'n': 'HC-PRP-943'}, 'HC-SFX-147', 'HC-SFX-179'


def washhouse(id, title, gio='sang', **o):
    s = Sc(id, title, 'HC-BG-106', 'cq_dem_vay' if gio == 'dem' else 'trung_tinh', 'hall', bg_opts=dict(gio=gio, **o))
    return s.amb(DRIP, -4).amb('HC-SFX-131', -10)


def square(id, title, gio='sang', khan=True, look=None, birds=True):
    s = Sc(id, title, 'HC-BG-105', look or dict(sang='trung_tinh', chieu='med_lang_chieu', dem='ww1_lan_dem')[gio], 'yard', bg_opts=dict(gio=gio, khan=khan))
    s.amb(WIND, -9)
    return s.amb(BIRDS, -10) if birds else s


def yard(id, title, look='trung_tinh', ao=1., thoi=1953, troi='ngay', **o):
    s = Sc(id, title, 'HC-BG-071', look, 'yard', bg_opts=dict(thoi=1919 if thoi is None else thoi, troi=troi))
    s.prop('HC-PRP-107', 960, 872, z=-30, ao=ao, **o)
    return s.amb(WIND, -9).amb(BIRDS, -9)


def school(id, title):
    s = Sc(id, title, 'HC-BG-096', 'trung_tinh', 'room', bg_opts=dict(lua=False, ghe_trong=0))
    s.prop('HC-PRP-945', 0, 0, z=-60)
    return s.amb(ROOM, -3).amb(BIRDS, -14)


def s1():
    s = washhouse('S1', 'Monday', 'dem')
    s.who('MARTA', MARTA, 'giua-60', 1, 'HC-MOT-167', V['MARTA'])
    s.who('LENA', LENA, 'giua+330', -1, 'stand', V['LENA'])
    s.prop('HC-PRP-948', 'giua+66', 906, z=6, scale=.7)
    s.shot('MS', on=['MARTA', 'LENA'], cam=PUSH, lines=[('LENA', 'Is somebody moving furniture upstairs?', dict(wait=2.)), ('MARTA', "That's the war. It moves a little closer every day.", dict(wait=.7))], sfx=[(.2, FAR, 3), (.1, WASH, -2)], do=[(0, 'LENA', 'look', (1200, 200)), ('L1', 'LENA', 'look', 'MARTA')], post=.9)
    s.tell(['In April 1945, in a small German village, hanging out a white flag could get your family shot.', 'Not hanging one out could get your village shelled.', 'So on Monday the sixteenth, the women did something that nobody had forbidden.'], 'WS', on=['MARTA', 'LENA'], cam=PULL, sfx=[(1., FAR, -2), ('L2', SPLASH, -3)], post=1.)
    s.card('WASHING DAY', 'Franconia, April 1945', 'S1+1.', 'S1+9.')
    s.music(ACC, -4, t0='S1', fade_in=2.)
    return s


def s2():
    s = washhouse('S2', 'Forty-one pegs', 'dem')
    s.who('MARTA', MARTA, 'giua-60', 1, 'HC-MOT-167', V['MARTA'])
    s.who('LENA', LENA, 'giua+300', -1, 'stand', V['LENA'])
    s.prop('HC-PRP-948', 'giua+66', 906, z=6, scale=.7)
    s.shot('MCU', on='LENA', lines=[('LENA', "But Martin's shirt isn't dirty.", dict(wait=.7))], do=[(0, 'LENA', 'look', (950, 830))], post=.3)
    s.shot('MS', on='MARTA', dx=60, lines=[('MARTA', "It's Monday. On Monday we wash.", dict(wait=.6))], sfx=[(.1, WASH, -3)], do=[(0, 'MARTA', 'look', (950, 800))], post=.3)
    s.talk(('LENA', 'Forty-one pegs. One is missing.', dict(emo='worried', wait=.4, act='think')),
           ('MARTA', "That one is for the shirt. It's always the same one.", dict(emo='tender', wait=.7, post=.6)), wide=None, over=False, every=9)
    s.tell(['The shirt belonged to her son. She washed it every Monday, before anybody else\'s.', 'Nobody in the village asked about it. They all knew.'], 'FS', on=['MARTA', 'LENA'], cam=PUSH, sfx=[(.2, WASH, -4)], post=1.3)
    return s.cut('mist')


def s3():
    s = square('S3', 'Does it apply?', khan=False, look='ww1_binh_minh', birds=False)
    s.who('KOLB', KOLB, 'thap+30', -1, 'stand', V['KOLB'], emo='worried')
    s.who('MARTA', MARTA, 'thap+300', -1, 'stand', V['MARTA'])
    s.prop('HC-PRP-949', 'thap-120', 896, z=-12)
    s.place('Twenty to six in the morning')
    s.shot('FS', on=['KOLB', 'MARTA'], cam=PUSH, lines=[('KOLB', 'Is it straight?', dict(wait=1.2)), ('MARTA', 'No.', dict(wait=.7)), ('KOLB', 'Now?', dict(wait=1.6)), ('MARTA', 'No. What does it say?', dict(wait=.5))], do=[(0, 'KOLB', 'gesture', 'HC-MOT-046'), ('L1e', 'KOLB', 'gesture', 'HC-MOT-046'), (0, 'MARTA', 'look', (440, 620))], sfx=[(.2, 'HC-SFX-005', -2), ('L1e+.2', 'HC-SFX-005', -2)], post=.3)
    s.talk(('KOLB', 'If a house shows a white flag, all the men in it will be shot.', dict(emo='afraid', wait=.6, hear='firm')),
           ('MARTA', 'And if there are no men in the house?', dict(emo='calm', wait=.8)),
           ('KOLB', 'Then it... does not apply.', dict(emo='doubt', wait=.6)),
           ('MARTA', 'How many houses in this village does it still apply to?', dict(emo='firm', wait=.4)),
           ('KOLB', 'Mine.', dict(emo='worried', tone='quiet', wait=1.2, post=.8)),
           ('KOLB', "I don't write these things, Marta. I only put them up.", dict(emo='worried', wait=.4)),
           ('MARTA', 'Yes. You always only put them up.', dict(emo='calm', wait=.5, post=1.)), wide=None, every=9)
    s.shot('CU', on='KOLB', lines=[('KE', 'There was a small hole in Mayor Kolb\'s lapel. Until last week there had been a badge in it.', dict(wait=.3))], do=[(0, 'KOLB', 'look', 'MARTA'), (1.2, 'KOLB', 'gesture', 'HC-MOT-045')], dy=60, post=.8)
    s.amb('HC-SFX-041', -5)
    return s


def s4():
    s = square('S4', 'At the well', khan=False, look='cq_som_mai')
    s.who('ZAPF', ZAPF, 'gieng+130', 1, 'stand', V['ZAPF'])
    s.who('BRANDT', BRANDT, 'gieng+390', -1, 'stand', V['BRANDT'])
    s.who('MARTA', MARTA, 'gieng+640', -1, 'stand', V['MARTA'], hidden=True)
    s.crowd([VOGEL, 'HC-CHR-004', 'HC-CHR-026', 'HC-CHR-012'], 4, 330, 660, 862, 890, ['HC-MOT-016', 'HC-MOT-002'], faces=1, look=(900, 620), seed=8, dim=.12, s0=.9, s1=1.)
    s.tell(['At the well they were whispering about Windsheim, a town down the road.', 'Four days earlier, three hundred women had stood in front of the town hall there and asked for peace.', 'The next day, one of them was dead.'], 'WS', on=['ZAPF', 'BRANDT'], dx=-90, cam=PUSH, sfx=[(.3, 'HC-SFX-055', 0), (.1, 'HC-SFX-130', -4)], post=1.4)
    s.talk(('ZAPF', 'Put out a flag, and our own side shoots the men.', dict(tone='quiet', emo='worried')),
           ('BRANDT', 'Put out nothing, and tonight the other side shoots everybody.', dict(tone='quiet', emo='afraid', wait=.4)),
           ('ZAPF', "I don't even own a flag. I only own sheets.", dict(emo='doubt', wait=.6, post=.9)), wide=None, every=9)
    s.shot('MS', on=['BRANDT', 'MARTA'], lines=[('MARTA', 'What day is it?', dict(wait=.8)), ('BRANDT', 'Monday.', dict(wait=.4)), ('MARTA', 'Well, then. On Monday we wash.', dict(wait=1.))], do=[(0, 'MARTA', 'show'), (0, 'BRANDT', 'face', 1), (0, 'BRANDT', 'look', 'MARTA'), (0, 'MARTA', 'look', 'BRANDT'), ('L2', 'BRANDT', 'emo', 'HC-MOT-059')], post=1.2)
    s.music(ACC, -3, t0='S4+4', fade_in=1.)
    return s.cut('cloth')


def s5():
    s = Sc('S5', 'How big?', 'HC-BG-031', 'cq_som_mai', 'room', bg_opts=dict(den=False))
    s.who('ZAPF', ZAPF, 'ban+260', -1, 'stand', V['ZAPF'])
    s.who('LENA', LENA, 'ban-10', 1, 'stand', V['LENA'])
    s.tell('Nobody said the word flag. The word went from house to house, and the word was laundry.', 'WS', on=['ZAPF', 'LENA'], cam=PUSH, sfx=[(.2, 'HC-SFX-162', -3)], post=.2)
    s.talk(('LENA', "Aunt Marta says it's a big wash today.", dict(emo='calm')),
           ('ZAPF', 'How big?', dict(emo='doubt', wait=.4)),
           ('LENA', 'Big enough to see from the hill.', dict(emo='smile', wait=.5, hear='surprised', post=1.1)), wide=None, every=9)
    s.shot('MS', on=['LENA', 'ZAPF'], lines=[('ZAPF', "My wedding sheet. Eighteen ninety-nine. It has never been on a bed. I was saving it.", dict(wait=.9)), ('LENA', 'What for?', dict(wait=.4)), ('ZAPF', "I've forgotten. Take it.", dict(wait=1.2)), ('ZAPF', 'And the tablecloth. That one is for a funeral.', dict(wait=.5)), ('LENA', 'Whose?', dict(wait=.3)), ('ZAPF', 'Mine. I hope.', dict(wait=.5))],
           do=[(0, 'ZAPF', 'hold', SHEET), (0, 'ZAPF', 'emo', 'HC-MOT-062'), ('L2', 'ZAPF', 'gesture', 'HC-MOT-028'), ('L2e', 'ZAPF', 'drop', 'n'), ('L2e', 'LENA', 'hold', SHEET)], sfx=[(.1, CLOTH, 0)], post=.8)
    s.amb('HC-SFX-020', -8).amb(ROOM, -4)
    return s


def s6():
    s = school('S6', 'Keep yourself clean')
    s.who('OFFICER', OFFICER, 'giua+190', -1, 'formal', V['OFFICER'])
    s.who('TONI', TONI, 'giua-70', 1, 'stand', V['TONI'], emo='worried')
    s.crowd([TONI], 3, 420, 700, 880, 900, ['HC-MOT-016', 'HC-MOT-002'], faces=1, seed=3, look=(1100, 560), s0=.94, s1=1.)
    s.tell('In the school there was still a squad of soldiers. Their officer had taken five boys out of the top class and given them helmets.', 'WS', on=['TONI', 'OFFICER'], dx=-60, cam=PUSH, sfx=[(.3, STEP, -3)], post=.4)
    s.talk(('OFFICER', 'Toni. What does your mother do?', dict(emo='calm', wait=.6)),
           ('TONI', 'She washes, sir.', dict(emo='afraid', wait=.8)),
           ('OFFICER', 'And your father?', dict(emo='calm')),
           ('TONI', 'He is in Russia, sir. We think.', dict(emo='sad', wait=.6, post=.4)), wide='MS', every=9)
    s.shot('MCU', on='OFFICER', at=None, lines=[('OFFICER', 'Then you know how to keep yourself clean.', dict(tone='quiet', wait=1.4))], do=[(0, 'OFFICER', 'look', 'TONI'), (.2, 'OFFICER', 'gesture', 'HC-MOT-043'), ('L0', 'OFFICER', 'emo', 'HC-MOT-052')], sfx=[(.4, CLOTH, -2)], post=1.)
    s.tell("He put the boy's helmet straight, very gently. He was always polite. That was the frightening part.", 'MS', on=['TONI', 'OFFICER'], do=[(0, 'TONI', 'look', 'OFFICER'), (0, 'TONI', 'emo', 'HC-MOT-057')], post=1.2)
    s.music(BREATH, -4, fade_in=2.)
    return s


def s7():
    s = washhouse('S7', 'Twelve years')
    s.who('BRANDT', BRANDT, 'giua-200', 1, 'stand', V['BRANDT'])
    s.who('DANUTA', DANUTA, 'giua+130', -1, 'stand', V['DANUTA'])
    s.crowd([VOGEL, 'HC-CHR-004', 'HC-CHR-026'], 3, 1160, 1560, 880, 900, ['HC-MOT-167', 'HC-MOT-168'], faces=(1, -1), seed=5, s0=.94, s1=1., dim=.06)
    s.prop('HC-PRP-108', 'giua-400', 896, z=-14, scale=1.)
    s.tell(['By eight the washhouse was full. And not everything in the tubs was sheets.', 'Mrs. Brandt had a new apron. It was very red, with a round patch in the middle that had not faded.'], 'WS', on=['BRANDT', 'DANUTA'], cam=PUSH, sfx=[(.2, WASH, 0), (6., SPLASH, -3)], post=.5)
    s.shot('MS', on='BRANDT', dx=-150, dur=2.2, do=[(0, 'BRANDT', 'look', (500, 640)), (.6, 'BRANDT', 'look', 'DANUTA'), (.6, 'BRANDT', 'emo', 'HC-MOT-056')])
    s.talk(('DANUTA', 'There is a lot of dirt today.', dict(emo='calm', wait=.4)),
           ('BRANDT', "Well. We haven't had a proper wash for three years.", dict(emo='worried', wait=.5)),
           ('DANUTA', 'Twelve.', dict(emo='firm', wait=.7, hear='fading_smile', post=1.4)),
           ('BRANDT', "It's only an apron.", dict(emo='worried', tone='quiet', wait=.3)),
           ('DANUTA', 'I can see what it is.', dict(emo='calm', wait=.4, post=.9)), wide=None, every=9)
    s.tell(['Danuta had been taken from Poland in 1942, and made to work here. She carried the water.', 'People forget that whoever carries the water sees into every tub.'], 'FS', on=['BRANDT', 'DANUTA'], cam=PULL, do=[('L1', 'DANUTA', 'look', (1300, 860))], sfx=[(.3, WASH, -4)], post=1.2)
    return s


def s8():
    s = square('S8', 'Hold the ladder', khan=True)
    s.who('MARTA', MARTA, 'giua+10', 1, 'HC-MOT-168', V['MARTA'], y=760)
    s.who('KOLB', KOLB, 'giua-190', 1, 'stand', V['KOLB'], emo='worried')
    s.who('LENA', LENA, 'giua+330', -1, 'stand', V['LENA'])
    s.prop('HC-PRP-139', 'giua+0', 900, z=-4, kieu='a', cao=330.)
    s.talk(('KOLB', "You'll be the death of me, Marta! I'm a man, you know!", dict(emo='afraid')),
           ('MARTA', 'Then hold the ladder. Nobody has forbidden ladders.', dict(emo='firm', wait=.4)),
           ('KOLB', 'And if he asks who started it?', dict(emo='worried')),
           ('MARTA', 'The calendar.', dict(emo='calm', wait=.4, post=.6)), wide='FS', every=9, over=False)
    s.tell('They ran the lines from the bell tower to the bakery, and from the school to the well. Christening gowns. Tablecloths. Nappies. One wedding sheet.', 'EWS', on=['KOLB', 'MARTA', 'LENA'], dy=-160, cam=CRANE_UP, sfx=[(.3, CLOTH, 2, -.4), (2.4, CLOTH, 1, .4), (4.8, CLOTH, 0, 0.)], post=.4)
    s.shot('MCU', on='LENA', lines=[('LENA', 'Three hundred and twelve!', dict(wait=.3))], do=[(0, 'LENA', 'look', (900, 200)), ('L0', 'LENA', 'emo', 'HC-MOT-052')], post=.7)
    s.music(ACC, -2, fade_in=1.)
    return s


def s9():
    s = square('S9', 'Last Monday it rained', birds=False)
    s.who('OFFICER', OFFICER, 'giua-40', 1, 'formal', V['OFFICER'])
    s.who('MARTA', MARTA, 'giua+250', -1, 'stand', V['MARTA'])
    s.crowd([VOGEL, BRANDT, ZAPF, 'HC-CHR-026'], 4, 1460, 1880, 866, 892, ['HC-MOT-016'], faces=-1, seed=9, look=(980, 560), s0=.9, s1=.98, dim=.1, emo='HC-MOT-056')
    s.prop('HC-PRP-107', 520, 948, z=40, scale=1.18, ao=0., gio=.35, t1='S1')
    s.shot('MS', on='OFFICER', at=(700, 700, 1.4), cam=SLIDE, dur=4., do=[(0, 'OFFICER', 'move', 'giua-60', dict(dur=3.4, gait='HC-MOT-024'))], sfx=[(.1, STEP, 2, -.4, 3.6), (1.2, CLOTH, -2)])
    s.talk(('OFFICER', 'You ladies do a great deal of washing.', dict(emo='calm', wait=.6)),
           ('MARTA', "It's Monday.", dict(emo='firm')),
           ('OFFICER', 'Last Monday I saw less of it.', dict(emo='smile')),
           ('MARTA', 'Last Monday it rained.', dict(emo='firm', wait=.4, post=.8)), wide='FS', every=9)
    s.shot('CU', on='OFFICER', lines=[('OFFICER', 'At noon you will take it in. Any white cloth I see after noon, I shall understand as a flag.', dict(wait=.6))], do=[(0, 'OFFICER', 'look', 'MARTA'), (0, 'OFFICER', 'emo', 'HC-MOT-051')], post=.4)
    s.talk(('MARTA', "And if it isn't dry?", dict(emo='calm', wait=.5)),
           ('OFFICER', 'Then I am sorry for the men.', dict(tone='quiet', emo='calm', wait=.8, hear='worried', post=1.6)), wide=None, every=9)
    s.music(BREATH, -3, t0='S1', fade_in=2.)
    return s


def s10():
    s = washhouse('S10', 'October')
    s.who('ZAPF', ZAPF, 'giua-240', 1, 'HC-MOT-006', V['ZAPF'])
    s.who('BRANDT', BRANDT, 'giua-20', 1, 'HC-MOT-006', V['BRANDT'])
    s.who('DANUTA', DANUTA, 'giua+330', -1, 'stand', V['DANUTA'])
    s.prop('HC-PRP-940', 'giua-240', z=-6).prop('HC-PRP-940', 'giua-20', z=-6)
    s.talk(('ZAPF', 'He means it. We take it all in at noon, and we pray.', dict(emo='afraid')),
           ('BRANDT', 'We only wanted to be seen.', dict(emo='worried', wait=.4)),
           ('DANUTA', 'Seen by who? Who are you hanging it out for? For the Americans?', dict(emo='doubt', to='BRANDT', wait=.4)),
           ('DANUTA', 'Or for us?', dict(emo='firm', wait=.7, post=1.2)), wide='WS', every=9, over=False)
    s.shot('MCU', on='DANUTA', cam=PUSH, lines=[('DANUTA', 'My brother hung one piece of cloth over the stable door. To keep the horses cool. Somebody told Mayor Kolb that it was a signal for the planes.', dict(tone='quiet', wait=.9))], do=[(0, 'DANUTA', 'look', (760, 700)), (0, 'DANUTA', 'emo', 'HC-MOT-054')], post=1.)
    s.talk(('BRANDT', "That's an old story.", dict(tone='quiet', emo='worried', wait=.4)),
           ('DANUTA', 'October.', dict(emo='firm', wait=.8, hear='sad', post=2.)), wide=None, every=9)
    return s


def s11():
    s = yard('S11', 'It still has his shoulders in it', gio=.3)
    s.who('MARTA', MARTA, 720, 1, 'stand', V['MARTA'])
    s.who('LENA', LENA, 1010, -1, 'stand', V['LENA'])
    s.who('DANUTA', DANUTA, 1060, -1, 'HC-MOT-121', V['DANUTA'], hidden=True)
    s.shot('WS', on=['MARTA', 'LENA'], cam=PUSH, dur=2.6, do=[(0, 'LENA', 'look', (1060, 560))], sfx=[(.3, CLOTH, -4)])
    s.talk(('LENA', "Why can't anybody wear Martin's shirt?", dict(emo='doubt', wait=.3)),
           ('MARTA', 'It still has his shoulders in it.', dict(tone='quiet', emo='tender', wait=1., hear='sad', post=1.6)), wide=None, every=9)
    s.shot('FS', on=['MARTA', 'DANUTA'], lines=[('KE', 'It takes two people to wring out a sheet. One of them turns it one way, and one turns it the other.', dict(wait=.5))], do=[(0, 'LENA', 'hide'), (0, 'DANUTA', 'show'), (0, 'MARTA', 'base', 'HC-MOT-121')], sfx=[(.4, CLOTH, 2), (2.6, SPLASH, -4)], post=.5)
    s.prop('HC-PRP-950', 890, 712, z=8, t0='S3')
    s.shot('MCU', on='DANUTA', lines=[('DANUTA', "My brother didn't leave a shirt.", dict(tone='quiet', wait=.8))], do=[(0, 'DANUTA', 'look', 'MARTA'), (0, 'DANUTA', 'emo', 'HC-MOT-054')], post=.8)
    s.shot('MCU', on='MARTA', lines=[('MARTA', 'I know. I washed the horse blanket that day. I knew, and I washed it.', dict(tone='quiet', wait=1.4))], do=[(0, 'MARTA', 'look', 'DANUTA'), ('L0+2', 'MARTA', 'look', (900, 860)), (0, 'MARTA', 'emo', 'HC-MOT-054')], post=2.)
    s.shot('FS', on=['MARTA', 'DANUTA'], dur=3.4, cam=PULL, sfx=[(.2, SPLASH, -2)])
    return s


def s12():
    s = school('S12', 'The duck')
    s.who('TONI', TONI, 'giua-40', -1, 'stand', V['TONI'])
    s.who('FRITZ', TONI, 'giua+230', -1, 'stand', V['FRITZ'], scale=1.05)
    s.d['cast']['FRITZ']['chr'] = 'HC-CHR-949'
    s.prop('HC-WPN-033', 1560, 896, z=-20)
    s.shot('WS', on=['TONI', 'FRITZ'], cam=PUSH, lines=[('TONI', "That one's ours. The one with the duck on it.", dict(wait=1.))], do=[(0, 'TONI', 'look', (760, 380)), (0, 'FRITZ', 'look', (760, 380))], sfx=[(.3, CLOTH, -8)])
    s.talk(('FRITZ', 'Did your mother sew that on?', dict(emo='smile')),
           ('TONI', 'I did.', dict(emo='worried', wait=.4)),
           ('FRITZ', 'Ours is the one with the holes. My mother says it is lace.', dict(emo='smile', wait=.4, post=.5)),
           ('FRITZ', 'If he gives the order. What do we aim at?', dict(tone='quiet', emo='worried', wait=1.)),
           ('TONI', 'I am not aiming at the duck.', dict(emo='firm', wait=.9, post=1.4)), wide=None, every=9)
    s.music(SOFT, -5, fade_in=2.)
    return s


def s13():
    s = Sc('S13', 'Is that a yes?', 'HC-BG-092', 'cq_ngay_gio', 'outdoor', bg_opts=dict(giay=False))
    s.who('REED', REED, 'giua-80', 1, 'stand', V['REED'])
    s.place('The hill opposite, a quarter past eleven')
    s.vfx('HC-VFX-940', 0, 0, z=90, screen=True, t0='S1', t1='S2')
    s.shot('WS', on='REED', cam=PUSH, lines=[('CAPTAIN', 'Reed. The guns are ready for twelve. Any white flags in that village?', dict(space='radio', wait=.8))], do=[(0, 'REED', 'look', (1800, 560))], post=.3)
    s.shot('WS', on='REED', lines=[('REED', 'No, sir. No flags.', dict(wait=1.2)), ('REED', 'Laundry.', dict(wait=1.1))], sfx=[(.4, CLOTH, -5)], post=.9)
    s.shot('MCU', on='REED', lines=[('CAPTAIN', 'Say again?', dict(space='radio', wait=.3)), ('REED', 'Laundry, sir. About three hundred sheets.', dict(wait=.4)), ('CAPTAIN', 'Laundry does not surrender, Reed.', dict(space='radio', wait=.5)), ('REED', "No, sir. But it doesn't shoot, either.", dict(wait=.4))], do=[(0, 'REED', 'emo', 'HC-MOT-061'), (0, 'REED', 'look', (1800, 560))], post=.4)
    s.shot('MS', on='REED', dx=120, lines=[('REED', "I think they're trying to say something, sir. And I think they're saying it very loud.", dict(wait=.7)), ('REED', 'Give them till one o\'clock. My mother does hers on Mondays too.', dict(wait=.7))], do=[(0, 'REED', 'look', (1800, 560)), ('L1', 'REED', 'emo', 'HC-MOT-062')], post=1.3)
    s.amb(BIRDS, -4).amb('HC-SFX-118', -6)
    return s


def s14():
    s = square('S14', 'Not dry', birds=False)
    s.who('MARTA', MARTA, 'giua+210', -1, 'stand', V['MARTA'])
    s.who('KOLB', KOLB, 'giua-60', 1, 'stand', V['KOLB'], emo='afraid')
    s.who('LENA', LENA, 'giua-560', 1, 'stand', V['LENA'])
    s.crowd([VOGEL, BRANDT, ZAPF, 'HC-CHR-026', 'HC-CHR-012', 'HC-CHR-004'], 6, 1400, 1960, 862, 896, ['HC-MOT-168', 'HC-MOT-016'], faces=(1, -1), seed=14, s0=.9, s1=.99, dim=.08, emo='HC-MOT-056')
    s.place('A quarter to twelve')
    s.shot('MS', on='LENA', cam=SLIDE, lines=[('LENA', 'Three hundred and twelve. Three hundred and twelve. Still three hundred and twelve.', dict(tone='quiet', wait=.5))], do=[(0, 'LENA', 'look', (900, 200)), (1.4, 'LENA', 'look', (300, 200)), (.4, 'LENA', 'gesture', 'HC-MOT-030')], post=.2)
    s.tell('Nobody wanted to be the first to take a sheet in. Nobody wanted to be the last with a sheet out.', 'WS', on=['KOLB', 'MARTA'], dx=160, cam=PUSH, sfx=[(.2, 'HC-SFX-020', 0)], post=.4)
    s.talk(('KOLB', "Marta. I'm begging you.", dict(emo='afraid', wait=.4, tone='quiet')),
           ('MARTA', 'Not dry.', dict(emo='firm', wait=1.2, post=1.4)), wide=None, every=9)
    return s


def s15():
    s = square('S15', 'Twelve strokes', birds=False)
    s.who('OFFICER', OFFICER, 'giua+40', -1, 'formal', V['OFFICER'], hidden=True)
    s.prop('HC-PRP-944', 'giua-300', 904, z=20, t0='S1')
    s.vfx('HC-VFX-059', 0, 0, z=60, screen=True, t0=0, t1='S1', gio=(.8, 4.2, 9.), troi=('#8fb3cf', '#e6eef0'))
    s.shot('EWS', on=None, at=(960, 540, 1.), dur=10.4, lines=[('KE', 'And at noon, the wind came.', dict(wait=2.4))], sfx=[(.1, 'HC-SFX-017', 2, 0., 9.), (1., WIND, 8, 0., 9.), (1.6, CLOTH, 6, -.5), (3., CLOTH, 6, .5), (4.4, CLOTH, 5, 0.), (6., CLOTH, 4, .3)])
    s.shot('FS', at=(760, 800, 1.6), dur=4.2, do=[(0, 'OFFICER', 'show')], sfx=[(.4, 'HC-SFX-059', 2, -.4), (1.4, 'HC-SFX-059', -3, -.1)])
    s.shot('MS', on='OFFICER', lines=[('OFFICER', 'How many men?', dict(wait=.6)), ('SOLDIER', 'Four, sir.', dict(space='yard', wait=.5)), ('OFFICER', 'This morning there were fourteen.', dict(wait=.9))], do=[(0, 'OFFICER', 'look', (700, 800)), ('L1', 'OFFICER', 'look', (500, 520)), ('L2', 'OFFICER', 'emo', 'HC-MOT-061')], post=.6)
    s.tell('Somewhere between the first stroke and the twelfth, ten soldiers had walked behind a sheet and not come out on the other side.', 'WS', on='OFFICER', cam=PULL, sfx=[(.5, CLOTH, -2)], post=1.4)
    return s.cut('cloth')


def s16():
    s = washhouse('S16', 'A steady hand')
    for k, (key, c, x) in enumerate((('ZAPF', ZAPF, 520), ('BRANDT', BRANDT, 730), ('DANUTA', DANUTA, 1360), ('W4', VOGEL, 1560))):
        s.who(key, c, x, 1 if x < 1000 else -1, 'HC-MOT-169' if key != 'DANUTA' else 'HC-MOT-006', V.get(key))
        s.prop('HC-PRP-940', x, z=-6, toe=float(key == 'DANUTA'))
    s.who('MARTA', MARTA, 960, 1, 'HC-MOT-169', V['MARTA'])
    s.prop('HC-PRP-940', 960, z=-6)
    s.who('OFFICER', OFFICER, 1175, -1, 'formal', V['OFFICER'], hidden=True)
    s.prop('HC-PRP-946', 1262, 902, z=14, scale=.8, t0='S3')
    s.tell('Five women sat in the washhouse on five upturned tubs, and mended socks.', 'WS', on=['ZAPF', 'BRANDT', 'MARTA', 'DANUTA'], cam=PUSH, sfx=[(.3, 'HC-SFX-135', 0)], post=.2)
    s.shot('MS', on='DANUTA', dur=2.6, sfx=[(.9, 'HC-SFX-157', -6)], do=[(0, 'DANUTA', 'look', (1270, 890)), (1., 'DANUTA', 'emo', 'HC-MOT-059')])
    s.shot('WS', on=['ZAPF', 'BRANDT', 'MARTA', 'DANUTA'], dur=3., sfx=[(.3, 'HC-SFX-165', 0, .4), (1.3, 'HC-SFX-157', 1, -.4), (1.55, 'HC-SFX-157', 0, .3), (1.8, 'HC-SFX-157', 1, 0.), (2.1, 'HC-SFX-157', 0, .5)], do=[(1.2, 'ZAPF', 'gesture', 'HC-MOT-048'), (1.4, 'BRANDT', 'gesture', 'HC-MOT-048'), (1.6, 'MARTA', 'gesture', 'HC-MOT-048'), (1.9, 'DANUTA', 'gesture', 'HC-MOT-048')])
    s.tell('One tub sneezed. So all five women sneezed.', 'MS', on=['MARTA', 'DANUTA'], do=[(0, 'DANUTA', 'emo', 'HC-MOT-051'), (.2, 'MARTA', 'look', (1300, 560))], post=.3)
    s.shot('FS', on=['MARTA', 'OFFICER'], lines=[('OFFICER', 'Bless you, ladies. Ten of my men are missing. Has anybody seen them?', dict(wait=.9)), ('MARTA', 'We only see laundry.', dict(wait=.5))], do=[(0, 'OFFICER', 'show'), (0, 'OFFICER', 'look', 'MARTA'), (0, 'MARTA', 'look', 'OFFICER')], sfx=[(.1, STEP, 0, .4, 1.4)], post=.3)
    s.shot('MS', on=['ZAPF', 'BRANDT'], lines=[('OFFICER', 'And what is that you are mending?', dict(wait=.3)), ('ZAPF', 'A sock.', dict(wait=.3)), ('OFFICER', 'It is a glove.', dict(wait=.5)), ('ZAPF', "Not when I've finished with it.", dict(wait=.5))], do=[(0, 'ZAPF', 'look', 'OFFICER'), (0, 'BRANDT', 'look', 'ZAPF')], post=.5)
    s.shot('FS', on=['MARTA', 'OFFICER'], lines=[('OFFICER', 'I have lost my collar button.', dict(wait=.6)), ('MARTA', "Come here, then. I'll sew one on. Stand still.", dict(wait=.6))], do=[(0, 'MARTA', 'base', 'HC-MOT-016'), (0, 'MARTA', 'look', 'OFFICER'), (0, 'OFFICER', 'look', 'MARTA')], post=.4)
    s.shot('MCU', on=['MARTA', 'OFFICER'], dy=-30, lines=[('OFFICER', 'You have a steady hand.', dict(tone='quiet', wait=1.2)), ('MARTA', "I've been practising since this morning.", dict(tone='quiet', wait=.8))], do=[(0, 'MARTA', 'move', 1010, dict(dur=.1)), (0, 'MARTA', 'gesture', 'HC-MOT-046'), (2.6, 'MARTA', 'gesture', 'HC-MOT-046'), (0, 'MARTA', 'look', (1160, 640)), (0, 'OFFICER', 'look', (900, 420))], sfx=[(.5, 'HC-SFX-135', 3)], post=1.6)
    s.music(BREATH, -3, fade_in=1.5)
    return s


def s17():
    s = square('S17', 'Attention', birds=False)
    s.who('OFFICER', OFFICER, 'giua-120', 1, 'formal', V['OFFICER'])
    s.prop('HC-PRP-137', 1500, 900, z=-10, scale=1.5, di=0., t1='S1')
    s.tell('At one o\'clock his last four men took the truck. Nobody had told them to.', 'WS', on='OFFICER', dx=260, sfx=[(.1, 'HC-SFX-169', 1, .3, 5.), (1.6, 'HC-SFX-008', -4, .5)], do=[(0, 'OFFICER', 'look', (1600, 700))], post=1.2)
    s.shot('EWS', on='OFFICER', dy=-60, cam=PULL, lines=[('OFFICER', 'Attention!', dict(wait=1.6))], do=[('L0', 'OFFICER', 'emo', 'HC-MOT-063')], sfx=[('L0e+.3', CLOTH, -4)], post=2.)
    s.tell('There was nobody left to stand to it.', 'MCU', on='OFFICER', do=[(0, 'OFFICER', 'look', (300, 700)), ('L0', 'OFFICER', 'emo', 'HC-MOT-056'), ('L0e', 'OFFICER', 'look', (1500, 380))], post=1.6)
    return s


def s18():
    s = yard('S18', 'The gap', ao=0., gio=.3)
    s.who('MARTA', MARTA, 620, 1, 'stand', V['MARTA'], hidden=True)
    s.who('LENA', LENA, 880, -1, 'stand', V['LENA'], hidden=True)
    s.prop('HC-PRP-941', 1560, 904, z=4)
    s.shot('FS', at=(1010, 690, 1.5), cam=SLIDE, dur=5., sfx=[(.2, 'HC-SFX-118', -4), (2., 'HC-SFX-112', -4)])
    s.talk(('MARTA', "Lena? Did you take Martin's shirt in?", dict(emo='doubt', wait=.6, do=[(0, 'MARTA', 'show'), (0, 'LENA', 'show')])),
           ('LENA', 'I would never.', dict(emo='worried', wait=.4, post=1.2)), wide='WS', over=False, every=9)
    s.shot('MS', at=(1560, 760, 2.1), dur=4., cam=PUSH, sfx=[(.4, 'HC-SFX-063', -6)])
    return s


def s19():
    s = square('S19', 'In this soup', gio='chieu', look='cq_ngay_gio')
    s.who('REED', REED, 'giua+150', -1, 'stand', V['REED'], hold={'f': 'HC-PRP-951'})
    s.who('MARTA', MARTA, 'giua-130', 1, 'stand', V['MARTA'])
    s.who('LENA', LENA, 'giua-320', 1, 'stand', V['LENA'])
    s.prop('HC-WPN-041', 1130, 852, z=-24, scale=1.05, t1='S1')
    s.place('Three in the afternoon')
    s.tell("The first American tank came round the corner with a wedding sheet over its nose. So that was what she had been saving it for.", 'WS', on=['MARTA', 'REED'], dx=80, cam=PUSH, sfx=[(.1, 'HC-SFX-169', 0, .4, 7.), (.4, 'HC-SFX-168', 0, .4, 6.)], do=[(0, 'LENA', 'look', (1500, 700)), (0, 'MARTA', 'look', 'REED')], post=.4)
    s.shot('MCU', on='REED', lines=[('REED', 'Good day... ladies. Are there... any soldiers... in this soup?', dict(wait=.6))], do=[(0, 'REED', 'look', (1080, 720)), ('L0e-1', 'REED', 'look', 'MARTA')], sfx=[(.1, 'HC-SFX-124', -2)], post=.5)
    s.talk(('MARTA', 'Not since noon.', dict(emo='calm', wait=.6)),
           ('REED', 'House. In this house. Sorry. Wrong page.', dict(emo='worried', wait=.6)),
           ('LENA', 'Are you the ones who move the furniture?', dict(emo='listening', wait=.5, to='REED')),
           ('REED', 'Sorry?', dict(emo='doubt', to='LENA')),
           ('MARTA', 'She means come in.', dict(emo='calm', wait=.4, to='REED', post=.8)), wide=None, over=False, every=9)
    s.music(ACC, -4, t0='S1', fade_in=1.)
    return s


def s20():
    s = square('S20', 'My cousin', gio='chieu', look='cq_ngay_gio')
    s.who('REED', REED, 'giua-250', 1, 'stand', V['REED'], hold={'f': 'HC-PRP-951'})
    s.who('KOLB', KOLB, 'giua+10', -1, 'stand', V['KOLB'], emo='worried')
    s.who('OFFICER', SHIRT, 'giua+240', -1, 'HC-MOT-122', V['OFFICER'])
    s.crowd(OLDMEN, 6, 1430, 1960, 880, 898, ['HC-MOT-004', 'HC-MOT-001', 'HC-MOT-016'], faces=-1, seed=20, s0=.95, s1=1., look=(760, 560))
    s.tell(['The men of the village had to stand in a line. There were eleven of them.', 'Between them they had about eighteen good legs.', 'At the end of the line stood number twelve.'], 'WS', on=['REED', 'KOLB', 'OFFICER'], dx=280, cam=SLIDE, do=[(0, 'OFFICER', 'hide'), ('L2', 'OFFICER', 'show')], sfx=[(.4, 'HC-SFX-157', -5, .4)], post=.5)
    s.talk(('REED', 'And this one?', dict(emo='calm', to='KOLB')),
           ('KOLB', "My... my cousin. On my mother's side.", dict(emo='afraid', wait=.7, act='wipe_eye')), wide=None, every=9, over=False)
    s.talk(('OFFICER', 'I am a farmer.', dict(emo='calm', wait=.4, to='REED')),
           ('REED', 'What do you grow?', dict(emo='doubt', to='OFFICER')),
           ('OFFICER', 'Wheat.', dict(emo='calm', wait=.5, to='REED')),
           ('OFFICER', 'Barley.', dict(emo='worried', wait=1.1, to='REED', post=.4)),
           ('REED', 'You have very clean hands for a farmer.', dict(emo='doubt', to='OFFICER', wait=.5)),
           ('OFFICER', 'It was washing day.', dict(emo='calm', to='REED', wait=.6, post=.8)), wide=None, every=9, over=False)
    s.tell('He tried to stoop like the others. But his back kept standing up straight again.', 'FS', on=['KOLB', 'OFFICER'], do=[(0, 'REED', 'gesture', 'HC-MOT-031')], sfx=[(.4, 'HC-SFX-004', 0, -.3)], post=1.)
    return s


def s21():
    s = square('S21', 'Nobody wears that shirt', gio='chieu', look='cq_ngay_gio', birds=False)
    s.d['amb'][0]['gain'] = -16
    s.who('REED', REED, 'giua-250', 1, 'stand', V['REED'])
    s.who('KOLB', KOLB, 'giua+420', -1, 'stand', V['KOLB'], emo='worried')
    s.who('OFFICER', SHIRT, 'giua+170', -1, 'HC-MOT-122', V['OFFICER'])
    s.who('MARTA', MARTA, 560, 1, 'stand', V['MARTA'])
    s.who('LENA', LENA, 400, 1, 'stand', V['LENA'])
    s.crowd([*OLDMEN, *WOMEN], 7, 1560, 2040, 872, 896, ['HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=21, s0=.94, s1=1., look=(620, 560), emo='HC-MOT-056', drift=0)
    s.prop('HC-PRP-946', 640, 904, z=8, spill=1., t0='S0+.6')
    s.shot('MS', on='MARTA', dx=60, dur=3.4, do=[(0, 'MARTA', 'look', (1170, 640)), (.5, 'MARTA', 'emo', 'HC-MOT-059')], sfx=[(.55, 'HC-SFX-040', 2), (.6, 'HC-SFX-166', -6)])
    s.shot('MS', on='OFFICER', dy=60, dur=2.8, cam=PUSH, do=[(0, 'OFFICER', 'look', (800, 560))])
    s.shot('CU', on='MARTA', lines=[('KE', 'She saw the shoulders first. For one second, it was Martin.', dict(wait=.6))], do=[(0, 'MARTA', 'look', (1170, 600)), (.2, 'MARTA', 'emo', 'HC-MOT-062'), ('L0e+.4', 'MARTA', 'emo', 'HC-MOT-054')], post=1.8)
    s.shot('WS', on=['MARTA', 'OFFICER'], dx=200, lines=[('KE', 'The whole village saw it. And not one grown-up opened their mouth.', dict(wait=.8))], post=1.8)
    s.shot('MCU', on='LENA', lines=[('LENA', 'Nobody wears that shirt.', dict(wait=.6))], do=[(0, 'LENA', 'look', (1170, 640)), (0, 'LENA', 'emo', 'HC-MOT-063')], post=1.)
    s.shot('MCU', on='REED', lines=[('REED', 'What did you say?', dict(wait=.3))], do=[(0, 'REED', 'face', -1), (0, 'REED', 'look', 'LENA')])
    s.shot('MCU', on='LENA', cam=PUSH, lines=[('LENA', "That's Martin's shirt. Aunt Marta washes it every Monday. Martin is dead.", dict(wait=.4)), ('LENA', 'Everybody knows nobody wears that shirt.', dict(wait=.6))], do=[(0, 'LENA', 'look', 'REED'), ('L1', 'LENA', 'look', (1170, 640))], post=2.)
    return s


def s22():
    s = square('S22', 'The collar button', gio='chieu', look='cq_ngay_gio', birds=False)
    s.d['amb'][0]['gain'] = -14
    s.who('MARTA', MARTA, 'giua-110', 1, 'stand', V['MARTA'], emo='firm')
    s.who('OFFICER', SHIRT, 'giua+110', -1, 'HC-MOT-122', V['OFFICER'], emo='worried')
    s.crowd([*OLDMEN, *WOMEN], 7, 1500, 2040, 872, 896, ['HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=21, s0=.94, s1=1., look=(1000, 860), emo='HC-MOT-054', drift=0)
    s.shot('FS', on=['MARTA', 'OFFICER'], cam=PUSH, dur=3.4, do=[(.3, 'MARTA', 'move', 'giua-60', dict(dur=1.6, gait='HC-MOT-018')), (0, 'MARTA', 'look', 'OFFICER'), (2., 'MARTA', 'gesture', 'HC-MOT-046')], sfx=[(.4, STEP, -3, -.2, 1.5)])
    s.shot('MS', on=['MARTA', 'OFFICER'], lines=[('KE', 'She did up the top button for him. And he stood to attention.', dict(wait=1.))], do=[(0, 'MARTA', 'gesture', 'HC-MOT-046'), (.6, 'OFFICER', 'base', 'HC-MOT-002'), (.6, 'OFFICER', 'look', (300, 420))], sfx=[(.6, 'HC-SFX-007', 3)], post=1.4)
    s.talk(('MARTA', 'At noon I stood this close to you, with a needle. You stood very still then, too.', dict(tone='quiet', emo='firm', wait=.4, hear='surprised', post=1.)),
           ('OFFICER', "You don't understand. I only want to go home.", dict(tone='quiet', emo='afraid', wait=.6, post=.6)),
           ('MARTA', 'So did he.', dict(tone='quiet', emo='sad', wait=1.2, post=1.4)),
           ('MARTA', 'Take it off.', dict(emo='firm', wait=.3, post=2.)), wide=None, every=9, over=False)
    return s


def s23():
    s = square('S23', "I'm a witness", gio='chieu', look='cq_ngay_gio')
    s.who('REED', REED, 'giua-60', 1, 'stand', V['REED'], hold={'f': 'HC-PRP-951'})
    s.who('BRANDT', BRANDT, 'giua+200', -1, 'stand', V['BRANDT'], emo='smile')
    s.who('DANUTA', DANUTA, 'giua-330', 1, 'stand', V['DANUTA'])
    s.who('KOLB', KOLB, 'giua+430', -1, 'stand', V['KOLB'])
    s.who('MARTA', MARTA, 'giua-560', 1, 'stand', V['MARTA'])
    s.prop('HC-PRP-108', 'giua+560', 890, z=-14, gio=.8)
    s.talk(('REED', 'Anybody else I should know about?', dict(emo='calm', to='BRANDT')),
           ('BRANDT', 'Here? No! We were all against them here. We hung out three hundred white flags!', dict(emo='smile', to='REED', wait=.4, post=.4)), wide='FS', every=9, over=False)
    s.shot('MS', on='DANUTA', lines=[('DANUTA', "Very beautiful. Now I'll read, and you write.", dict(wait=1.))], do=[(0, 'DANUTA', 'look', 'BRANDT'), (.2, 'DANUTA', 'emo', 'HC-MOT-052'), ('L0+1.4', 'DANUTA', 'look', 'REED'), ('L0+1.4', 'DANUTA', 'emo', 'HC-MOT-063'), (0, 'REED', 'face', -1), ('L0', 'REED', 'look', 'DANUTA')], post=.7)
    s.shot('WS', on=['DANUTA', 'REED', 'BRANDT', 'KOLB'], cam=SLIDE, lines=[('DANUTA', 'That red apron. Ask her what it was in March.', dict(wait=.6)), ('DANUTA', 'That horse blanket. October. His name was Janek.', dict(say='That horse blanket. October. His name was Yahneck.', wait=.9))], do=[(0, 'DANUTA', 'gesture', 'HC-MOT-030'), ('L0e', 'BRANDT', 'emo', 'HC-MOT-057'), ('L1', 'REED', 'gesture', 'HC-MOT-031'), ('L1', 'KOLB', 'emo', 'HC-MOT-057')], sfx=[('L0e', 'HC-SFX-004', 0), ('L1e', 'HC-SFX-004', 0)], post=.8)
    s.shot('MCU', on='KOLB', lines=[('KOLB', 'Danuta, please. That old business...', dict(tone='quiet', wait=.3))], do=[(0, 'KOLB', 'look', 'DANUTA'), (0, 'KOLB', 'emo', 'HC-MOT-057')], post=.3)
    s.shot('MCU', on='MARTA', lines=[('MARTA', "Let her read it out. I'm a witness. I washed it.", dict(wait=.7))], do=[(0, 'MARTA', 'look', 'KOLB'), (0, 'MARTA', 'emo', 'HC-MOT-063')], post=1.8)
    return s


def s24():
    s = Sc('S24', 'Next Monday', 'HC-BG-071', 'med_lang_chieu', 'yard', bg_opts=dict(thoi=1953, troi='chieu'))
    s.prop('HC-PRP-107', 960, 872, z=-30, ao=0., thao=.8, gio=.2)
    s.who('MARTA', MARTA, 800, 1, 'HC-MOT-006', V['MARTA'], hold={'n': 'HC-PRP-947'}, emo='sad')
    s.who('DANUTA', DANUTA, 1040, -1, 'HC-MOT-006', V['DANUTA'], hidden=True)
    s.who('TONI', 'HC-CHR-943', 1400, -1, 'HC-MOT-003', V['TONI'])
    s.prop('HC-PRP-940', 800, z=-6).prop('HC-PRP-940', 1040, z=-6)
    s.shot('FS', on=['MARTA', 'TONI'], cam=PUSH, lines=[('TONI', 'Is it over? Mrs. Brandt sat on me for two hours.', dict(wait=.8)), ('TONI', 'Is there anything to eat?', dict(wait=.6))], do=[(0, 'TONI', 'look', 'MARTA')], post=.8)
    s.tell('For the first time, the shirt was dirty. Somebody else had sweated in it.', 'MS', on='MARTA', do=[(0, 'TONI', 'hide'), (0, 'MARTA', 'look', (860, 800))], post=1.4)
    s.shot('MS', on=['MARTA', 'DANUTA'], lines=[('DANUTA', 'So. Next Monday.', dict(tone='quiet', wait=1.)), ('MARTA', 'No. Tonight.', dict(tone='quiet', wait=1.2)), ('MARTA', 'And then Toni can have it. He has the shoulders for it.', dict(tone='quiet', wait=1.4))], do=[(0, 'DANUTA', 'show'), (0, 'DANUTA', 'look', 'MARTA'), ('L1', 'MARTA', 'look', 'DANUTA'), ('L2', 'MARTA', 'look', (860, 800)), ('L2', 'MARTA', 'emo', 'HC-MOT-062')], post=2.4)
    s.amb('HC-SFX-021', -6).amb(WIND, -12)
    s.music(SOFT, -5, t0='S2', fade_in=2.)
    return s


def s25():
    s = square('S25', 'That one stays', gio='dem', khan=False, birds=False)
    s.prop('HC-PRP-942', 1120, 890, z=-8)
    s.who('LENA', LENA, 'giua-400', 1, 'stand', V['LENA'])
    s.who('MARTA', MARTA, 'giua-160', -1, 'stand', V['MARTA'])
    s.who('KOLB', KOLB, 1500, -1, 'stand', V['KOLB'], hidden=True)
    s.place('Evening')
    s.shot('WS', on=['LENA', 'MARTA'], dx=180, cam=PUSH, lines=[('LENA', "Forty-two. That's all of them, Aunt Marta.", dict(wait=1.4)), ('MARTA', 'Count again.', dict(wait=.7))], do=[(0, 'LENA', 'look', (640, 760)), ('L1', 'LENA', 'look', 'MARTA')], sfx=[(.3, 'HC-SFX-059', -10)], post=.9)
    s.shot('MCU', on='LENA', lines=[('LENA', "There's still one out there.", dict(wait=.4))], do=[(0, 'LENA', 'look', (1120, 600)), (0, 'LENA', 'gesture', 'HC-MOT-030')], post=.4)
    s.shot('MS', at=(1120, 600, 2.4), lines=[('MARTA', 'That one stays.', dict(tone='quiet', wait=1.2))], cam=PUSH, post=1.6)
    s.tell(['It was a piece of cloth about the size of a hand. Danuta had cut it from a horse blanket.', 'It hung where the whole village had to walk past it.'], 'FS', at=(1240, 640, 1.35), do=[(0, 'LENA', 'hide'), (0, 'MARTA', 'hide'), (0, 'KOLB', 'show'), (0, 'KOLB', 'look', (1130, 600)), ('L1', 'KOLB', 'base', 'HC-MOT-184'), ('L1', 'KOLB', 'emo', 'HC-MOT-054')], post=1.8)
    s.shot('EWS', at=(1100, 560, 1.05), cam=PULL, lines=[('KE', 'And that night, for the first time, nobody was moving furniture upstairs.', dict(wait=1.))], do=[(0, 'KOLB', 'look', (1130, 600))], post=7.4)
    s.text('THE END', 'E-5.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5', 'E', y=970, size=46, c='#efe2c8')
    s.amb('HC-SFX-021', -6)
    return s


@asset('HC-CHR-949', 'Second schoolboy in a helmet', era='WW2', basis='HC-CHR-942 with other hair and a longer face')
def fritz():
    s = _toni(True, '#747a66')
    s['build'] = dict(s['build'], jaw=.82, nose=1.05, h=.95)
    s['wear'] = [(a, f, dict(o, c='#b98d4a') if f.__name__ == 'toc_bup' else o) for a, f, o in s['wear']]
    return s


@asset('HC-PRP-949', 'Village notice board', era='WW2', basis='board on two posts; the notice is only lines, no text and no emblem', w=230, h=330)
def board(g):
    for x in (-84, 84):
        g.rect(x - 8, -320, 16, 320, '#7a5a3c')
    g.rect(-108, -310, 216, 176, '#9a7750')
    with g.at(2, -222, rot=-7):
        g.rect(-62, -68, 124, 140, '#ece2c8')
        for i in range(8):
            g.line([(-48, -46 + 14 * i), (48 - 22 * (i % 3 == 2), -46 + 14 * i)], 5 if i < 2 else 3, '#4a4038', .85)


@asset('HC-PRP-950', 'Twisted wet sheet between two people', era='WW2', basis='made for this film', w=280, h=120)
def twisted(g):
    b = 6 * np.sin(g.t * 2.4)
    g.limb([(-128, 0), (0, 16 + b), (128, 0)], 34, 34, '#f1efe8')
    for i in range(9):
        x = -112 + 28 * i
        y = 16 * (1 - (x / 128) ** 2) + b * .8
        g.curve([(x - 8, y - 15), (x, y), (x + 12, y + 15)], 3, '#b8bcbf')
    for i in range(4):
        z = (g.t * .9 + i * .27) % 1.
        g.ellipse(-40 + 26 * i, 34 + 210 * z * z, 4, 7, '#8fb4c8', outline=False, alpha=.9 * (1 - z * .6))


@asset('HC-PRP-951', 'Pocket phrase book', era='WW2', basis='soldier\'s phrase book, 1945; no print on the cover', w=60, h=60, held=True)
def phrases(g, held=True):
    g.poly([(-30, -22), (0, -16), (30, -22), (30, 20), (0, 26), (-30, 20)], '#6b6a4a')
    g.poly([(-26, -25), (0, -19), (0, 20), (-26, 15)], '#f2ead4'); g.poly([(26, -25), (0, -19), (0, 20), (26, 15)], '#f7f1df')
    for i in range(3):
        g.line([(-21, -14 + 9 * i), (-5, -11 + 9 * i)], 2, '#6a6258'); g.line([(5, -11 + 9 * i), (21, -14 + 9 * i)], 2, '#6a6258')


def film():
    return make('WW2-10', 'Washing Day', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25)],
                voices=dict(CAPTAIN=V['CAPTAIN'], SOLDIER=V['SOLDIER']), score=[dict(id=ACC, t0='S25', t1='S25e', gain=0, fade_in=2.5, fade_out=3.)],
                chapters=[('Monday', 'S1'), ('Does it apply?', 'S3'), ('A big wash', 'S5'), ('Three hundred and twelve', 'S8'), ('October', 'S10'), ('Is that a yes?', 'S13'), ('Twelve strokes', 'S15'),
                          ('The gap', 'S18'), ('The line of men', 'S20'), ('That one stays', 'S25')])


THUMB = dict(scene='S9', at=14.5, text='NO FLAGS|JUST|LAUNDRY', side='left', zoom=1.25, dx=170, dy=40)
SEO = dict(
    title='White Flags Meant Death in 1945, So They Did the Laundry',
    alt_titles=['Washing Day | A World War 2 Story', '312 White Sheets: How a German Village Said It Without a Flag'],
    description="""World War 2 story, Germany, April 1945: a white flag on your house can get every man in it shot. No white flag can get your village shelled. So on Monday morning, a washerwoman called Marta decides that it is time for a very big wash.

By nine o'clock there are three hundred and twelve sheets over the village square. An officer walks between them and starts to understand. On the hill opposite, a tired American corporal has to explain to his captain what he is looking at. And in the washhouse, some people are washing things that are not sheets at all.

Washing Day is an animated short film about one Monday, one blue shirt, a girl who counts everything, and a woman from Poland who carried the water and saw into every tub.

The history behind it: an order of 3 April 1945 demanded that all men in a house showing a white flag be shot. On 12 April 1945 up to three hundred women, children and old people gathered in Windsheim in Franconia and asked for their town not to be defended. One woman was killed the next day. The village in this film, its washing day and all its people are invented. No shooting is shown.

New animated history stories on this channel. Subscribe if you like the small stories inside the big ones.""",
    keywords=['world war 2 story', 'germany 1945', 'end of world war 2', 'white flag 1945', 'ww2 animation', 'animated history', 'stickman history', 'women of windsheim', 'ww2 home front', 'german village ww2', 'animated short film', 'stick figure film',
              'forced labour ww2', 'history storytelling', 'emotional short film'],
    hashtags=['#WW2', '#1945', '#AnimatedHistory', '#Stickman'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='Everybody in the square recognised the shirt. Why do you think only the child said something?')
