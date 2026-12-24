"""Index cards and costumes drawn for one English film, Fourteen Fairy Tales; the shared library keeps its code and receipts."""
import math

from ..assets.vfx.kit_khi import FULL, W, H, alpha8, chu, clamp, ease, grain, lerp, line_path, smooth_path, thu, tile
from ..core import parts as P
from ..core import registry
from ..core.draw import shade
from ..core.registry import asset

ROLL, SOLO, CAPTAIN, COLD, STOKER = 'HC-VFX-920', 'HC-VFX-921', 'HC-CHR-920', 'HC-CHR-921', 'HC-CHR-922'
CARDS12 = (('White Stone', 'cao'), ('Two Rivers', 'qua'), ('Cotton Tree', 'de'), ('Steep Bank', 'trau'), ('Long Field', 'ngua'), ('Old Bridge', 'cho'),
           ('High Spring', 'de'), ('Salt Path', 'ngua'), ('Red Clay', 'qua'), ('Nine Steps', 'trau'), ('Far Mill', 'cho'), ('Pine Gate', 'cao'))
INK_, LEAD = '#2a1d17', '#3b3a40'


def _table(g):
    g.c.drawRect(FULL, g.paint('#5a3d2a'))
    g.c.drawRect(FULL, grain(alpha8(tile('card table', 512, 256, 1.7, 9.)), 0, 0, 3.4, 2.2, '#24140c', .5))


def _word(g, text, x, y, size, c=INK_):
    path, w = chu(text, size)
    g.c.save()
    g.c.translate(x + w / 2, y)                              # chu() centres its path
    p = g.paint(c)
    g.c.drawPath(path, p)
    g.c.restore()


def _bird(g, x, y, s):
    """A sparrow on the ground: round body, short tail, small beak."""
    q = lambda *v: [(x + a * s, y + b * s) for a, b in v]
    for d in (-.06, .12):
        g.c.drawPath(line_path(q((d, -.34), (d + .04, 0), (d + .18, 0)), False), g.stroke_paint(LEAD, .045 * s))
    p = g.paint(LEAD)
    g.c.drawPath(smooth_path(q((-.62, -.50), (-.20, -.34), (.18, -.32), (.46, -.56), (.50, -.92), (.30, -1.12), (.06, -1.02), (-.14, -.82), (-.52, -.66)), True), p)
    g.c.drawPath(line_path(q((-.50, -.66), (-1.06, -.74), (-1.02, -.54), (-.48, -.48))), p)
    g.c.drawPath(line_path(q((.46, -.98), (.70, -.88), (.46, -.80))), p)
    g.c.drawCircle(x + .32 * s, y - .94 * s, .045 * s, g.paint('#f2ead6'))
    g.c.drawPath(smooth_path(q((-.30, -.58), (0, -.44), (.22, -.62)), False), g.stroke_paint('#f2ead6', .035 * s))


def _pencil(g, x, y, s=1.):
    with g.at(x, y, rot=38, scale=s):
        g.poly([(0, 0), (-13, -34), (13, -34)], '#e6c79a', width=2.5)
        g.poly([(-4, -10), (4, -10), (0, 0)], '#2a2a2e', width=1.5)
        g.poly([(-13, -34), (13, -34), (13, -300), (-13, -300)], '#a8432f', width=2.5)


def _card(g, w, h, title, lines, kind, drawn, cross=True, k=1.):
    """One card centred on the origin. drawn: how much of the pencil animal is there, 0..1."""
    g.poly([(-w / 2 + 9, -h / 2 + 13), (w / 2 + 9, -h / 2 + 13), (w / 2 + 9, h / 2 + 13), (-w / 2 + 9, h / 2 + 13)], '#1c0f08', outline=False, shade_k=0, alpha=.38)
    g.poly([(-w / 2, -h / 2), (w / 2 - 16 * k, -h / 2), (w / 2, -h / 2 + 16 * k), (w / 2, h / 2), (-w / 2, h / 2)], '#efe4c8', width=3, shade_k=.05)
    g.line([(-w / 2 + 18 * k, -h * .20), (w / 2 - 18 * k, -h * .20)], 3 * k, '#a8322a', .8)
    _word(g, title, -w / 2 + 24 * k, -h * .26, 50 * k)
    for i, t in enumerate(lines):
        y = -h * .20 + (62 + 56 * i) * k
        if isinstance(t, str):
            _word(g, t, -w / 2 + 24 * k, y, 42 * k)
        else:
            g.line([(-w / 2 + 24 * k, y - 10 * k), (-w / 2 + (24 + t) * k, y - 10 * k)], 6 * k, INK_, .6)
    if cross:
        x, y = w / 2 - 44 * k, -h / 2 + 46 * k
        for a, b in (((0, -26), (0, 26)), ((-17, -8), (17, -8))):
            g.line([(x + a[0] * k, y + a[1] * k), (x + b[0] * k, y + b[1] * k)], 7 * k, '#16110f')
    if kind and drawn > 0:
        s = 74 * k
        x, y = w / 2 - 98 * k, h / 2 - 22 * k
        edge = lerp(x - 1.5 * s, x + 1.5 * s, clamp(drawn))
        g.c.save()
        g.c.clipRect(FULL.MakeLTRB(x - 1.5 * s, y - 2.2 * s, edge, y + 12))
        _bird(g, x, y, s * 1.25) if kind == 'sparrow' else thu(g, kind, x, y, s * (.80 if kind in ('trau', 'ngua', 'cao') else .92), LEAD)
        g.c.restore()
        if drawn < 1:
            _pencil(g, edge, y - s * (.7 + .5 * math.sin(g.t * 17)), 1.1 * k)


@asset(ROLL, 'Twelve index cards with a cross, a small animal drawn on each', era='WW1', basis='speaker cards of a 1916 sound archive, redrawn freely; village names are invented for the film', tags=('do_hoa',), screen=True, at=(0, 0), dur=9., look='ww1_van_phong')
def roll(g, dur=9., draw=None, zoom=.05):
    """Full frame. draw: second at which the pencil starts (None: the animals are already there; False: none yet)."""
    _table(g)
    k = 1 + zoom * ease(clamp(g.t / max(.1, dur)))
    g.c.save()
    g.c.translate(W / 2, H / 2)
    g.c.scale(k, k)
    for i, (name, kind) in enumerate(CARDS12):
        r, c = divmod(i, 4)
        d = 1. if draw is None else 0. if draw is False else clamp((g.t - draw - .42 * i) / .40)
        with g.at((c - 1.5) * 462, (r - 1) * 338, rot=(-1.6, 1.1, -.5, 1.8, .9, -1.3)[(i * 5) % 6]):
            _card(g, 436, 308, name, [(150, 190, 130)[i % 3], (110, 90, 140)[i % 3]], kind, d, k=.92)
    g.c.restore()


@asset(SOLO, 'One index card close up, the animal drawn in the corner', era='WW1', basis='same cards as HC-VFX-920', tags=('do_hoa',), screen=True, at=(0, 0), dur=5., look='ww1_van_phong')
def solo(g, dur=5., title='Cotton Tree', lines=('Weaver', 'Age 20'), kind='de', draw=None, cross=True):
    _table(g)
    k = 1 + .05 * ease(clamp(g.t / max(.1, dur)))
    with g.at(W / 2, H / 2, rot=-1.4, scale=k):
        _card(g, 1130, 760, title, list(lines), kind, 1. if draw is None else clamp((g.t - draw) / 1.8), cross, k=2.35)


def _wear(d, swap):
    return dict(d, wear=[w for w in (swap(*w) for w in d['wear']) if w])


@asset(COLD, 'Prisoner with his scarf pulled down under the chin', era='WW1', base='HC-MOT-003', basis='HC-CHR-009 redrawn for the film Fourteen Fairy Tales; fictional character')
def cold():
    return _wear(registry.get('HC-CHR-009').fn(), lambda slot, fn, o: ('collar', fn, dict(o, wraps=2, high=-1.15, w=.050)) if fn is P.muffler else (slot, fn, o))


def _burns(g, S, c='#c9c4b8'):
    """Sideburns; the one on the far cheek is left out once the head turns, where it used to cover the eye."""
    for s in (-1, 1):
        if S.face(s * 78, -10)[1] > .12 or S.face(s * 78, -10)[1] < -.75:
            if S.face(s * 52, 0)[1] < .75 and S.face(-s * 52, 0)[1] > .3 and abs(S.yaw) > 12 and s * S.yaw > 0:
                continue
        elif s * S.yaw > 0:
            continue
        g.path(smooth_path([S.face(s * 78, 18, 1.04)[0], S.face(s * 52, 6, 1.03)[0], S.face(s * 40, -26, 1.03)[0], S.face(s * 52, -44, 1.10)[0], S.face(s * 80, -34, 1.16)[0]], True), c)


@asset(STOKER, 'Sound technician with grey sideburns, leather apron', era='WW1', base='HC-MOT-004', basis='HC-CHR-124 redrawn for the film Fourteen Fairy Tales; fictional character')
def stoker():
    return _wear(registry.get('HC-CHR-124').fn(), lambda slot, fn, o: (slot, _burns, {}) if fn.__name__ == '_quai_non' else (slot, fn, o))


@asset(CAPTAIN, 'Visiting officer, buttoned coat, stiff cap, grey moustache; no insignia', era='WW1', base='HC-MOT-002', basis='HC-CHR-136 redrawn for the film Fourteen Fairy Tales; fictional character, all insignia left out')
def captain():
    d = registry.get('HC-CHR-136').fn()
    d = dict(d, build=dict(d['build'], h=1.0, head=.114, belly=.034, hunch=0, age=.4, jaw=.92, wide=1.02), hair_c='#a9a49a')
    d = _wear(d, lambda slot, fn, o: (slot, fn, dict(o, c='#a9a49a')) if slot == 'hair' else (slot, fn, o))
    return dict(d, wear=d['wear'] + [('face', P.moustache, dict(c='#a9a49a', w=1.15, droop=-.1))])
