"""Costumes redrawn for one English film, so the shared library characters keep their code and their receipts."""
import math

from ..assets.bg._kit import ground_dir
from ..assets.chr import batch_04 as B
from ..core import registry
from ..core.draw import shade, smooth_path
from ..core.registry import asset

MERCHANT, SHEET, CLOAK, SCARF_END = 'HC-CHR-906', 'HC-PRP-909', 'HC-PRP-910', 'HC-PRP-922'
SHAWL, BOWL, HEM, LAKE, PLAIN = 'HC-PRP-923', 'HC-PRP-924', 'HC-PRP-925', 'HC-VFX-922', 'HC-BG-920'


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
def scarf_end(g, c='#b98a55', k=1.):
    """Held in the hand: the cloth runs up towards the neck and its loose end turns below the fist."""
    g.c.scale(k, k)
    q = 7 * math.sin(g.t * 5.2)
    g.limb([(0, 0), (-10, -22), (-24, -40)], 13, 18, c)
    for i in range(3):
        g.line([(-4 - 7 * i, -10 - 13 * i), (-14 - 7 * i, -14 - 13 * i)], 2.4, shade(c, -.4))
    g.limb([(0, 2), (q * .5, 20), (q, 38)], 14, 24, c)
    g.line([(q - 9, 46), (q + 9, 46)], 3, shade(c, .3))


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
        for i in range(4):
            u = (g.t * .8 + i / 4) % 1.
            g.ellipse(-9 * u, 72 * u * u, 5.5, 8.5, '#a6dcee', width=1.8)
        return
    (dx, dy), (fx, fy) = ground_dir(g)
    q = lambda f, u: (fx * f + dx * u, fy * f + dy * u)
    wet = shade(c, -.34)
    g.limb([q(-2, 0), q(-22, 34), q(-34, 82)], 22, 62, wet)                      # the raised corner, still joined to the robe behind
    for i in range(3):
        g.curve([q(-6 - 3 * i, 10), q(-20 - 9 * i, 40), q(-22 - 16 * i, 74)], 2.6, shade(c, -.6), .7)
    s = 2.5 * math.sin(g.t * 3)
    g.limb([q(2, -2), q(12 + s, 16), q(10, 36)], 24, 12, wet)                    # wrung end under the fist
    for i in range(3):
        g.line([q(0 + 2 * i, 4 + 10 * i), q(20 - i, 9 + 10 * i)], 2.6, shade(c, -.6))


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
    registry.get('HC-BG-057').fn(b, **o)
    troi = o.get('troi', 'chieu')
    C, dark = dict(chieu=('#e8a860', '#8a4f4a'), trua=('#f0cf94', '#b98a5c'), dem=('#8f86a8', '#3f4270'), rang=('#e6b48e', '#7a5a78'))[troi]

    def mid(g):
        for x, w, y, tone in ((330, 1500, 742, .06), (1560, 1700, 716, .02), (860, 1300, 790, -.04)):
            g.path(smooth_path([(x - w / 2, 905), (x - w * .3, y + 66), (x - w * .06, y + 6), (x + w * .10, y), (x + w * .28, y + 52), (x + w / 2, 905)], True), shade(C, tone), outline=False, width=0)
            g.path(smooth_path([(x + w * .10, y), (x + w * .02, y + 34), (x + w * .08, y + 70), (x - w * .02, 905), (x - w * .20, 905), (x - w * .14, y + 60), (x - w * .05, y + 8)], True), dark, outline=False, width=0, alpha=.45)
    for i, l in enumerate(b.layers):
        if l.name == 'mid' or l.fn.__name__ == 'mid':
            b.layers[i] = type(l)(l.depth, mid, l.blur, l.live, 'mid')
