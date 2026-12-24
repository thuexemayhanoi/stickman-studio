"""Costumes redrawn for one English film, so the shared library characters keep their code and their receipts."""
import math

from ..assets.bg._kit import ground_dir
from ..assets.bg.kit_a_nha import L, dan_kho, don_cat, fill, smooth_top
from ..assets.chr import batch_04 as B
from ..core import parts as P
from ..core import registry
from ..core.draw import mix, shade, smooth_path
from ..core.registry import asset

MERCHANT, SHEET, CLOAK, SCARF_END = 'HC-CHR-906', 'HC-PRP-909', 'HC-PRP-910', 'HC-PRP-922'
SHAWL, BOWL, HEM, LAKE, PLAIN = 'HC-PRP-923', 'HC-PRP-924', 'HC-PRP-925', 'HC-VFX-922', 'HC-BG-920'
SEAT, SLAB, SLOPE = 'HC-PRP-926', 'HC-PRP-927', 'HC-PRP-928'
DUNE, GIRL, GUIDE, TRADER, INDIGO = 'HC-BG-921', 'HC-CHR-923', 'HC-CHR-924', 'HC-CHR-925', '#3f63ad'
ELDER = 'HC-CHR-926'


def _case(g, S, c='#8a5a36', u=.40, v=.050):
    """Leather letter case on a shoulder strap, straight flap tied with a cord; sheets of paper show above it."""
    k, p = B.A.quay(S), S.trunk(u, v + S.b['belly'] * .8)
    B.D.day(g, S, [S.trunk(1.0, -.046 * k), S.trunk(.78, .012 * k), p], .017, shade(c, -.32), True)
    with g.at(*p, rot=8 * S.f):
        q = B.D.khung(S, 0, 0)
        for i in range(3):
            x = -.03 + .024 * i
            g.poly([q(x - .016, 0), q(x - .018 + .004 * i, -.088 - .008 * (i % 2)), q(x + .018 + .004 * i, -.090 + .006 * i), q(x + .022, 0)], ('#efe6cf', '#e2d5b4', '#f4eedd')[i], width=g.width * .7)
        g.poly([q(-.066, -.056), q(.066, -.056), q(.061, .056), q(-.061, .056)], c)
        g.poly([q(-.070, -.060), q(.070, -.060), q(.066, -.004), q(-.066, -.004)], shade(c, .14), width=g.width * .8)
        g.line([q(0, -.058), q(0, .054)], g.width * 1.2, shade(c, -.45))
        g.ellipse(*q(0, -.002), S.h * .008, S.h * .008, '#d9c48c', width=g.width * .5)


@asset(MERCHANT, 'Salt-caravan merchant with a strapped letter case and a short sash', era='MED', base='HC-MOT-011', basis='HC-CHR-075 redrawn for the film One More Day; fictional character')
def merchant():
    d = registry.get('HC-CHR-075').fn()
    wear = []
    for slot, fn, o in d['wear']:
        if fn is B.P.sash:
            o = dict(o, tail=.075)                                        # long ends went through the ground when he sat
        if fn is B.D.tui_giay:
            fn, o = _case, {}
        wear.append((slot, fn, o))
    return dict(d, wear=wear)


@asset(SHEET, 'Sheet of paper, whole or one torn half', era='ALL', basis='generic sheet; the lines are abstract marks', w=70, h=100)
def sheet(g, half=0):
    """half: 0 the whole sheet, -1 or 1 the torn half held in one hand."""
    if half:
        g.poly([(-16 * half, -46), (-20 * half, -26), (-13 * half, -6), (-19 * half, 16), (-15 * half, 38), (15 * half, 38), (15 * half, -46)], '#efe6cf', width=2)
    else:
        g.poly([(-30, -46), (30, -46), (30, 38), (-30, 38)], '#efe6cf', width=2)
    for y in (-34, -22, -10, 2, 14, 26):
        g.line([(-9 if half else -23, y), (10 if half else 23, y)], 2, '#4a3a2a', .7)


@asset(CLOAK, 'Cloth lying over the shoulders of someone seated', era='ALL', basis='HC-PRP-012, the coat alone', w=110, h=160)
def cloak(g):
    registry.get('HC-PRP-012').fn(g, ao='khoac')


@asset(SCARF_END, 'End of a neck scarf pulled forward and twisted in the hand', era='MED', basis='generic cotton scarf, drawn for the film One More Day', w=60, h=110)
def scarf_end(g, c=INDIGO, k=1.):
    """Held in the hand: a thin wrung cloth runs up to the neck, a loose fringed end hangs below the fist."""
    (dx, dy), (fx, fy) = ground_dir(g)
    q = lambda f, u: ((fx * f + dx * u) * k, (fy * f + dy * u) * k)
    s = 5 * math.sin(g.t * 5.2)
    g.limb([q(0, 0), q(-12, -26), q(-34, -58), q(-52, -86)], 9 * k, 15 * k, c)
    for i in range(6):
        f, u = -5 - 8 * i, -10 - 13 * i
        g.line([q(f - 5, u + 4), q(f + 5, u - 4)], 2.2, shade(c, -.45))
    g.poly([q(-4, 2), q(5, 2), q(15 + s, 44), q(2 + s, 50), q(-13 + s, 45)], c, width=2.6)
    for f in (-10, -4, 2, 8, 13):
        g.line([q(f + s, 46), q(f + s * 1.3, 58)], 2.4, shade(c, .35))


def _bands(g, a, b, c, n=2):
    """Woven stripes: lines between two edges of a cloth."""
    for i in range(n):
        q = .80 + .09 * i
        g.curve([(p[0] + (r[0] - p[0]) * q, p[1] + (r[1] - p[1]) * q) for p, r in zip(a, b)], 4.5, c, .85)


@asset(SHAWL, 'Plain woven cloth: over the shoulders, over someone lying down, or hanging from the hand', era='MED', basis='undyed woollen wrap with two dark stripes, generic; drawn for the film One More Day', w=190, h=170)
def shawl(g, way='on', c='#a58058'):
    """way: 'on' the shoulders of someone seated (origin between the shoulders, facing +x) | 'over' someone lying face down (origin on the ground under the hips) | 'hand' hanging from the fist."""
    dark, w = shade(c, -.45), 3.2
    v = math.sin(g.t * 1.7)
    if way == 'on':
        g.path(smooth_path([(10, -20), (-14, -20), (-36, -2), (-56, 38), (-68, 84), (-72, 112), (-46, 119), (-14, 116), (14, 108), (34, 92), (36, 62), (33, 30), (27, 2)], True), c, width=w)
        _bands(g, [(-36, -2), (-20, 8), (0, 10), (27, 2)], [(-73, 114), (-30, 121), (8, 113), (37, 94)], dark)
        for a, m, e in (((-14, -6), (-36, 40), (-50, 84)), ((-2, 0), (-14, 44), (-22, 86)), ((10, 2), (12, 40), (8, 80)), ((18, 0), (26, 30), (27, 62))):
            g.curve([a, m, e], 2.4, dark, .5)
        g.path(smooth_path([(-16, -22), (4, -27), (24, -17), (32, -2), (24, 7), (8, -4), (-8, -7), (-22, -6)], True), shade(c, .18), width=w * .8)
    elif way == 'over':
        g.path(smooth_path([(-104, 2), (-98, -22), (-80, -52), (-50, -70), (-12, -70 + v), (30, -58 + v), (62, -44), (80, -26), (92, -4), (78, 6), (58, -1), (34, 7), (6, 0), (-24, 8), (-54, 1), (-82, 8)], True), c, width=w)
        _bands(g, [(-50, -70), (10, -64), (62, -44)], [(-92, 2), (4, 2), (88, 0)], dark, 1)
        for a, m, e in (((-62, -54), (-74, -30), (-82, 0)), ((-30, -58), (-44, -30), (-54, -4)), ((6, -56), (2, -28), (6, -4)), ((38, -46), (50, -24), (58, -6))):
            g.curve([a, m, e], 2.4, dark, .5)
    else:
        g.path(smooth_path([(-30, -8), (-6, -13), (18, -7), (24 + v, 36), (22 + 2 * v, 84), (-6 + 2 * v, 92), (-36 + 2 * v, 84), (-34 + v, 34)], True), c, width=w)
        _bands(g, [(-30, -6), (-6, -10), (18, -6)], [(-36 + 2 * v, 88), (-6 + 2 * v, 96), (22 + 2 * v, 88)], dark)
        g.curve([(-12, 0), (-14 + v, 40), (-16 + 2 * v, 66)], 2.4, dark, .5)


@asset(BOWL, 'Gourd lid of water resting on the hand', era='MED', basis='HC-PRP-062, the lid alone, level on the palm', w=60, h=40)
def bowl(g, k=1.5):
    (dx, dy), (fx, fy) = ground_dir(g)
    with g.at(fx * 9 * k - dx * 5 * k, fy * 9 * k - dy * 5 * k, rot=math.degrees(math.atan2(dy, dx)) - 90):
        g.c.scale(k, k)
        registry.get('HC-PRP-062').fn(g, chi='nap')


@asset(HEM, 'Wet hem of a robe squeezed in the fist, water dripping', era='MED', basis='plain wet cloth and drops, drawn for the film One More Day', w=110, h=150)
def hem(g, c='#dcd2b8', drops=False):
    """drops: only the falling water, placed in the scene in front of the sleeper."""
    if drops:
        for i in range(3):
            u = (g.t * .95 + i / 3) % 1.
            y, k = 93 * u * (.35 + .65 * u), .75 + .5 * u
            g.poly([(0, y - 11 * k), (4.6 * k, y), (0, y + 5.5 * k), (-4.6 * k, y)], '#c4ecf7', width=1.6, smooth=True)
        return
    (dx, dy), (fx, fy) = ground_dir(g)
    q = lambda f, u: (fx * f + dx * u, fy * f + dy * u)
    wet = shade(c, -.30)
    g.limb([q(-2, 0), q(-26, 10), q(-58, 34)], 18, 46, wet)                      # the raised corner, still joined to the robe behind
    for i in range(3):
        g.curve([q(-6, 2 + 2 * i), q(-26, 8 + 6 * i), q(-50, 22 + 11 * i)], 2.4, shade(c, -.6), .7)
    s = 2.5 * math.sin(g.t * 3)
    g.limb([q(1, -2), q(5 + s, 12), q(3, 26)], 20, 9, wet)                       # wrung end under the fist
    for i in range(2):
        g.line([q(-4, 6 + 9 * i), q(11, 10 + 9 * i)], 2.4, shade(c, -.6))


@asset(LAKE, 'Mirage of a lake with palms, trembling over far sand', era='MED', basis='inferior mirage over hot sand, natural observation; drawn for the film One More Day', tags=('khong_khi',), at=(0, 0), dur=8., bg='HC-BG-057', look='cq_ngay_gio')
def lake(g, y=690, x0=1010, x1=1900, dur=8.):
    """Drawn in the scene behind the actors. y: far shore."""
    t = g.t
    w = x1 - x0
    water = [(x0 + w * i / 24, y + 3 * math.sin(i * .9 + t * 3)) for i in range(25)] + [(x1 - w * i / 24, y + 78 * math.sin(math.pi * i / 24) ** .8 + 3 * math.sin(i * 1.3 - t * 3)) for i in range(25)]
    g.poly(water, '#a9d5e0', outline=False, width=0)
    for i in range(16):
        a = (i * .618) % 1.
        x, yy = x0 + w * (.24 + .52 * a), y + 10 + 46 * ((i * .37) % 1.)
        k = 40 + 60 * ((i * .73) % 1.)
        g.line([(x - k, yy), (x + k, yy + math.sin(t * 5 + i))], 4, '#f2fbfa', .45 + .35 * math.sin(t * 4 + i * 1.7))
    for i, (u, h) in enumerate(((.16, 120), (.25, 92), (.62, 104), (.72, 134), (.80, 96))):
        for flip in (0, 1):
            s = -1 if not flip else .42
            col, al = '#3f7a5a', .95 if not flip else .35
            p = [(x0 + w * u + 5 * math.sin(j * .9 + t * 5 + i) * (1 if flip else .5) + 10 * (j / 6) ** 2, y + s * h * j / 6) for j in range(7)]
            g.curve(p, 7, '#6a5a44', al)
            for a in range(7):
                ang = math.pi * (a / 6)
                e = (p[-1][0] + math.cos(ang) * 46, p[-1][1] + s * (18 * math.sin(ang) - 14))
                g.curve([p[-1], ((p[-1][0] + e[0]) / 2, p[-1][1] + s * (22 * math.sin(ang) + 8)), e], 7, col, al)


@asset(PLAIN, 'Low open dunes, before the storm', era='MED', basis='HC-BG-057 with low dunes instead of the big one, so the caravan is seen to move', look='med_lang_chieu')
def plain(b, **o):
    _dunes(b, o.get('troi', 'chieu'), False, o)


@asset(DUNE, 'The big dune with soft low dunes behind it', era='MED', basis='HC-BG-057; the far dunes run out to the ground instead of ending in a straight edge', look='med_lang_chieu')
def dune(b, **o):
    _dunes(b, o.get('troi', 'chieu'), True, o)


def _dunes(b, troi, big, o):
    registry.get('HC-BG-057').fn(b, **o)
    c, dark = dict(chieu=('#e8a860', '#8a4f4a'), trua=('#f0cf94', '#b98a5c'), dem=('#8f86a8', '#3f4270'), rang=('#e6b48e', '#7a5a78'))[troi]
    haze = mix(c, dict(chieu='#ffcf90', trua='#fff0d0', dem='#6078ac', rang='#ffcfa8')[troi], .55)

    def one(g, x, w, y, k, sun, shadow):
        don_cat(g, (x - w * 1.5, x + w * 1.5, 905), [(x - w * 1.5, 900), (x - w * .75, y + 60), (x - w * .25, y - k * .3), (x, y - k), (x + w * .28, y - k * .3), (x + w * .8, y + 64), (x + w * 1.5, 900)],
                [(x, y - k), (x - w * .07, y - k * .35), (x + w * .05, y + 6), (x - w * .12, y + 90), (x - w * .04, 905)], sun, shadow)

    def far(g):
        for i, (x, w, y, k) in enumerate(((-150, 620, 640, 74), (430, 560, 634, 96), (1010, 700, 638, 70), (1700, 700, 640, 90), (170, 700, 676, 84), (860, 640, 680, 70), (1520, 760, 680, 88))):
            near = i > 3
            one(g, x, w, y, k, haze if near else mix(haze, '#ffffff', .15), mix(dark, haze, .5 if near else .7))

    def mid(g):
        one(g, -120, 760, 706, 74, shade(c, -.05), dark)
        if big:
            don_cat(g, (360, 2700, 900), [(360, 870), (620, 800), (880, 690), (1080, 540), (1230, 400), (1340, 316), (1450, 350), (1650, 470), (1900, 590), (2200, 660), (2700, 720)],
                    [(1340, 316), (1290, 400), (1330, 500), (1230, 610), (1090, 700), (1130, 790), (960, 900)], c, dark)
            rnd = g.rng('sand grain')
            for _ in range(46):
                x, y = rnd.uniform(1300, 2350), rnd.uniform(480, 880)
                g.curve([(x, y), (x + 60, y + 9), (x + 130, y + 6), (x + 200, y + 16)], 2.4, shade(c, -.2), .30)
        else:
            one(g, 760, 900, 776, 46, shade(c, .03), dark)
            one(g, 1640, 820, 760, 66, c, dark)
    for i, l in enumerate(b.layers):
        if l.name in ('far', 'mid'):
            fn = dan_kho(far, y1=900) if l.name == 'far' else dan_kho(mid, y1=920) if l.live else mid
            b.layers[i] = type(l)(l.depth, fn, l.blur, l.live, l.name)


def _neckline(g, S):
    g.curve([S.trunk(1.0, -.030), S.trunk(.66, .012), S.trunk(1.0, .040)], S.h * .010, '#33477e')


def _cane(g, S, **o):
    if str(S.p.get('kieu')) != '1':
        P.cane(g, S, **o)


@asset(GUIDE, 'Blind desert guide, plain neckline; variant 1 has laid his stick down', era='MED', base='HC-MOT-004', basis='HC-CHR-073 redrawn for the film One More Day; fictional character')
def guide(kieu=0):
    d = registry.get('HC-CHR-073').fn()
    return dict(d, wear=[(slot, _cane if fn is P.cane else _neckline if fn.__name__ == '_yem_thung' else fn, o) for slot, fn, o in d['wear']])


def _scarf(g, S, c=INDIGO, w=.050):
    """Neck scarf. Variant 1: its loose end runs from the neck down into her two hands, and she is twisting it."""
    if str(S.p.get('kieu')) != '1':
        return P.muffler(g, S, c=c, wraps=1, tail=.17, w=w)
    h = S.h
    x, y = S.trunk(.97, .030)
    hands = sorted((S.pts['ha_n'], S.pts['ha_f']), key=lambda q: q[1])
    (ax, ay), (bx, by) = hands
    s = math.sin(g.t * 4.2) * h * .012
    g.limb([(x, y), (.5 * (x + ax) + S.f * h * .012, .5 * (y + ay) + h * .014), (ax, ay)], w * h * .92, w * h * .62, c)      # neck to the upper hand
    g.limb([(ax, ay), (.5 * (ax + bx) + s * .4, .5 * (ay + by)), (bx, by)], w * h * .52, w * h * .52, c)                       # wrung part between the hands
    for i in range(3):
        k = (i + .5) / 3
        px, py = ax + (bx - ax) * k, ay + (by - ay) * k
        g.line([(px - h * .011, py + h * .007), (px + h * .011, py - h * .007)], g.width * .8, shade(c, -.45))
    g.poly([(bx - h * .012, by), (bx + h * .012, by), (bx + h * .030 + s, by + h * .105), (bx - h * .026 + s, by + h * .110)], c)
    for i in (-1, 0, 1):
        g.line([(bx + s + i * h * .020, by + h * .106), (bx + s * 1.3 + i * h * .022, by + h * .126)], g.width * .8, c)
    P.muffler(g, S, c=c, wraps=1, tail=0, w=w)


@asset(GIRL, 'Guide\'s granddaughter: long tied hair and an indigo scarf', era='MED', base='HC-MOT-010', basis='HC-CHR-074, the child, redrawn for the film One More Day; fictional character')
def girl():
    d = B._taghaza(3)
    hair = '#17120f'
    wear = [q for q in d['wear'] if q[1] not in (B.D.bao_vai, B.M.trom_toc)]
    wear += [('hair_back', P.long_hair, dict(c=hair, length=1.7, w=.50, tie=INDIGO)), ('hair', P.cap_hair, dict(c=hair, line=46)), ('collar', _scarf, dict(c=INDIGO))]
    return dict(d, wear=wear)


@asset(TRADER, 'Another Saharan merchant: green cloak, yellow turban, short beard', era='MED', base='HC-MOT-011', basis='HC-CHR-075 redrawn in other colours and without the letter case for the film One More Day; fictional character')
def trader():
    d = registry.get('HC-CHR-075').fn()
    swap = {'#7d2f35': '#2f6f5e', '#c98f3a': '#7a3f2c'}
    wear = []
    for slot, fn, o in d['wear']:
        if fn in (B.D.tui_giay, B.A.dat_tay, B.M.ria):
            continue
        o = {k: swap.get(v, v) if isinstance(v, str) else v for k, v in o.items()}
        if fn is B.M.khan_dong:
            o = dict(o, c='#d9a441')
        if fn is B.P.beard:
            o = dict(o, length=.16)
        if fn is B.P.sash:
            o = dict(o, tail=.075)
        wear.append((slot, fn, o))
    return dict(d, skin='#8a5a3a', wear=wear)


@asset(SEAT, 'Rolled camel blanket to sit on', era='MED', basis='rolled woollen saddle blanket tied with cord, generic; drawn for the film One More Day', w=130, h=80)
def seat(g, c='#9a4a34', w=124, h=74):
    g.path(smooth_path([(-w * .5, -h * .45), (-w * .42, -h * .94), (0, -h), (w * .42, -h * .94), (w * .5, -h * .45), (w * .42, -2), (0, 1), (-w * .42, -2)], True), c, width=3.2)
    for x in (-w * .27, w * .25):
        g.curve([(x, -h * .98), (x + 5, -h * .5), (x, 0)], 6, '#d8b98a')
    for u in (.30, .62):
        g.curve([(-w * .46, -h * u), (0, -h * u - 5), (w * .46, -h * u)], 2.2, shade(c, -.4), .6)


@asset(SLAB, 'Falling slabs of salt', era='MED', basis='HC-PRP-061, the load alone, untied', w=280, h=110)
def slab(g, h=100):
    g.poly([(-135, -h), (125, -h), (138, -h - 10), (-120, -h - 10)], '#fbf8ee', width=3)
    g.poly([(-135, -h), (125, -h), (125, 0), (-135, 0)], '#e9e4d6', width=3.2)
    for i in (1, 2, 3):
        g.line([(-133, -h * i / 4), (123, -h * i / 4)], 2, '#b9b3a4', .8)


@asset(SLOPE, 'Foot of the big dune, seen from the town side', era='MED', basis='film-only foreground of HC-BG-057 for the film One More Day', w=900, h=560)
def slope(g, c='#e2a873', dark='#a5685a', ground='#d98d58'):
    pts = smooth_top([(-760, -600), (-560, -570), (-420, -520), (-300, -444), (-200, -360), (-120, -272), (-40, -190), (40, -124), (130, -70), (230, -32), (330, -10), (420, 2)])
    fill(g, L(pts + smooth_top([(420, 2), (240, 18), (0, 26), (-300, 34), (-760, 36)])), [c, c, ground], (0, -420), (0, 24))
    fill(g, L([(-760, -600), (-560, -570), (-420, -520)] + smooth_top([(-420, -520), (-330, -420), (-390, -300), (-250, -180), (-330, -80), (-240, 10)]) + [(-760, 34)]), [dark, dark, ground], (0, -420), (0, 24))
    g.line(pts, 2.6, shade(c, .5), .7)


@asset(ELDER, 'The old man once he has laid his stick down', era='MED', base='HC-MOT-010', basis='HC-CHR-074, the old man, without the stick, for the film One More Day; fictional character')
def elder():
    d = B._taghaza(2)
    return dict(d, wear=[q for q in d['wear'] if q[1] is not B.P.cane])
