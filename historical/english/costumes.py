"""Costumes redrawn for one English film, so the shared library characters keep their code and their receipts."""
import math

from ..assets.chr import batch_04 as B
from ..core import registry
from ..core.draw import shade
from ..core.registry import asset

MERCHANT, SHEET, CLOAK, SCARF_END = 'HC-CHR-906', 'HC-PRP-909', 'HC-PRP-910', 'HC-PRP-922'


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
