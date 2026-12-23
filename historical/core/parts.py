"""Phục trang và tóc dùng lại được. Mỗi hàm: part(g, S, **tham_số), bám vào S.trunk / S.skull / S.face."""
import math

from .draw import INK, clamp, lerp, shade, smooth_path


def _side(S, u, v):
    return S.trunk(u, v)


# ---------------------------------------------------------------- thân
def torso(g, S, c='#5a5f6b', chest=.060, waist=.044, hip=.052, lo=-.04):
    """Thân áo ôm người. chest/waist/hip là nửa bề rộng theo H."""
    k = .72 + .28 * (1 - abs(S.p['yaw']))
    belly = S.b['belly']
    pts = [_side(S, .985, -.030), _side(S, .90, -chest * k), _side(S, .52, -waist * k), _side(S, lo, -hip * k),
           _side(S, lo, hip * k + belly * .5), _side(S, .42, waist * k + belly), _side(S, .86, chest * k), _side(S, .985, .034)]
    g.path(smooth_path(pts, True), c)


def skirt(g, S, c='#5a5f6b', length=.24, top=.056, flare=.085, u=.10, hem=None, sway=0., folds=2, slit=False):
    """Tà áo/váy từ eo xuống, đi theo hai gối."""
    k = .75 + .25 * (1 - abs(S.p['yaw']))
    a, b = S.trunk(u, -top * k), S.trunk(u, top * k + S.b['belly'] * .5)
    kn = [S.pts['kn_n'], S.pts['kn_f']]
    hip = S.pts['pelvis']
    drop = length * S.h
    back, front = min(kn, key=lambda q: q[0] * S.f), max(kn, key=lambda q: q[0] * S.f)

    def end(kp, spread):
        dx, dy = kp[0] - hip[0], kp[1] - hip[1]
        d = math.hypot(dx, dy) or 1.
        reach = min(drop, d)
        x, y = hip[0] + dx / d * reach, hip[1] + dy / d * reach
        return x + S.f * spread * S.h, y + max(0., drop - d)
    wob = math.sin(g.t * 1.7 + S.x * .01) * .004 + sway
    lo_b, lo_f = end(back, -flare + wob), end(front, flare * .9 + wob)
    mid = (lo_b[0] + lo_f[0]) / 2, max(lo_b[1], lo_f[1]) + S.h * .010
    path = smooth_path([a, (lerp(a[0], lo_b[0], .5) - S.f * S.h * .006, lerp(a[1], lo_b[1], .5)), lo_b, mid, lo_f,
                        (lerp(b[0], lo_f[0], .5) + S.f * S.h * .008, lerp(b[1], lo_f[1], .5)), b], True)
    g.path(path, c)
    if g.detail > .35:
        for i in range(folds):
            q = (i + 1) / (folds + 1)
            top_p = lerp(a[0], b[0], q), lerp(a[1], b[1], q) + S.h * .03
            low = lerp(lo_b[0], lo_f[0], q), lerp(lo_b[1], lo_f[1], q) - S.h * .006
            g.curve([top_p, (lerp(top_p[0], low[0], .5) + S.h * .004, lerp(top_p[1], low[1], .5)), low], g.width * .55, shade(c, -.38))
        if slit:
            g.line([S.trunk(u, .01), (lerp(lo_b[0], lo_f[0], .62), mid[1])], g.width * .7)
    if hem:
        g.curve([lo_b, mid, lo_f], S.h * .016, hem)


def belt(g, S, c='#3a2a1e', u=.10, w=.022, half=.056, buckle=None, knot=False):
    k = .75 + .25 * (1 - abs(S.p['yaw']))
    a, b = S.trunk(u, -half * k), S.trunk(u, half * k + S.b['belly'] * .8)
    g.line([a, b], w * S.h + g.width * 1.4, INK)
    g.line([a, b], w * S.h, c)
    m = S.trunk(u, .022)
    if buckle:
        s = w * S.h * .75
        g.rect(m[0] - s, m[1] - s, s * 2, s * 2, buckle, r=2, width=g.width * .6)
    if knot:
        g.limb([m, (m[0] + S.f * 5, m[1] + S.h * .05), (m[0] + S.f * 2, m[1] + S.h * .10)], S.h * .018, S.h * .022, c)


def buttons(g, S, c='#c9a24a', n=4, v=.018, lo=.18, hi=.86, r=.0065):
    if g.detail < .25:
        return
    for i in range(n):
        g.ellipse(*S.trunk(lerp(lo, hi, i / max(1, n - 1)), v), r * S.h, r * S.h, c, width=g.width * .45, shade_k=0)


def lapel(g, S, c='#3f434d', inner='#d9cfb8', depth=.36):
    """Cổ áo mở chữ V."""
    v = .030
    g.poly([S.trunk(1., -v), S.trunk(1. - depth, .014), S.trunk(1., v + .012)], inner, width=g.width * .7)
    for s in (-1, 1):
        g.poly([S.trunk(1.02, s * v), S.trunk(1. - depth, .014), S.trunk(1. - depth * .55, s * .050 + .006), S.trunk(.93, s * .056)], c, width=g.width * .7)


def stand_collar(g, S, c='#4b5563', h=.045):
    a, b = S.trunk(.985, -.036), S.trunk(.985, .040)
    d = h * S.h
    g.poly([a, (a[0], a[1] - d), (b[0], b[1] - d * .8), b], c, smooth=False)


def cross_collar(g, S, c='#e6dcc3', w=.020, depth=.52, c2=None):
    """Cổ áo giao lĩnh, vạt trái đè vạt phải."""
    lines = [[S.trunk(1.01, -.034), S.trunk(.80, .004), S.trunk(1 - depth, .046)], [S.trunk(1.01, .038), S.trunk(.84, .018), S.trunk(.70, .000)]]
    for pts, col in zip(lines[::-1], (c2 or shade(c, -.12), c)):
        g.curve(pts, w * S.h + g.width * 1.3, INK, cap='butt')
        g.curve(pts, w * S.h, col, cap='butt')


def scarf(g, S, c='#9b3d32', tail=.12, side=-1):
    a, m, b = S.trunk(1.03, -.040), S.trunk(.97, .010), S.trunk(1.03, .046)
    w = S.h * .042
    x, y = S.trunk(.98, side * .030)
    sw = math.sin(g.t * 1.3 + S.x) * S.h * .008
    if tail:
        g.limb([(x, y), (x + side * S.f * S.h * .012 + sw * .5, y + tail * S.h * .55), (x + side * S.f * S.h * .010 + sw, y + tail * S.h)], w * .72, w * .8, c)
    g.curve([a, m, b], w + g.width * 1.5, INK)
    g.curve([a, m, b], w, c)
    if g.detail > .5:
        g.curve([S.trunk(1.045, -.030), S.trunk(.985, .010), S.trunk(1.045, .036)], g.width * .5, shade(c, -.35))


def strap(g, S, c='#4a3524', w=.014, flip=1):
    pts = [S.trunk(.97, -.034 * flip), S.trunk(.5, .006), S.trunk(.06, .052 * flip)]
    g.curve(pts, w * S.h + g.width, INK, cap='butt')
    g.curve(pts, w * S.h, c, cap='butt')


def cape(g, S, c='#3b3540', length=.46, flare=.10):
    a, b = S.trunk(1.0, -.050), S.trunk(1.0, .044)
    sw = math.sin(g.t * 1.1 + S.x * .02) * S.h * .010
    y = S.pts['chest'][1] + length * S.h
    g.poly([a, (a[0] - S.f * flare * S.h * .7, lerp(a[1], y, .5)), (a[0] - S.f * flare * S.h + sw, y), (b[0] + S.f * flare * S.h * .3 + sw, y - 4), b], c, smooth=True)


def apron(g, S, c='#cdbf9f', length=.20, bib=True):
    if bib:
        g.poly([S.trunk(.72, -.022), S.trunk(.72, .046), S.trunk(.10, .056), S.trunk(.10, -.026)], c, width=g.width * .8)
    a, b = S.trunk(.10, -.030), S.trunk(.10, .060 + S.b['belly'] * .5)
    kn = S.pts['kn_n']
    y = min(a[1] + length * S.h, kn[1] + S.h * .05)
    g.poly([a, (a[0] - S.f * 3, y), ((a[0] + kn[0]) / 2 + S.f * S.h * .035, y + 5), (b[0] + S.f * S.h * .026, y), b], c, smooth=True, width=g.width * .8)


def patch(g, S, c='#8a7a5c', u=.4, v=.02, s=.018):
    if g.detail < .3:
        return
    x, y = S.trunk(u, v)
    d = s * S.h
    g.rect(x - d, y - d, 2 * d, 2 * d, c, outline=shade(c, -.55), r=1.5, width=g.width * .5, shade_k=0)


# ---------------------------------------------------------------- đầu
def cap_hair(g, S, c='#2a2220', line=50, back=-.15, volume=1.06, part=None, fringe=0.):
    """Mũ tóc ôm sọ. line: vĩ độ chân tóc trước trán, back: độ dài sau gáy."""
    f = S.p['yaw']
    lon = (-62, -30, 0, 30, 62)
    front = [S.face(a, line - abs(a) * .28 - fringe * 14 * (1 if a in (-30, 30) else .5), 1.01)[0] for a in lon]
    W, L = S.b['wide'] * volume, S.b['long'] * volume
    rear = -1 if f >= 0 else 1
    ring = [S.skull(-rear * .86 * W, .50), S.skull(-rear * .56 * W, .90 * L), S.skull(rear * .04, L * 1.07), S.skull(rear * .66 * W, .84 * L),
            S.skull(rear * 1.04 * W, .34), S.skull(rear * .98 * W, back)]
    pts = (front if rear < 0 else front[::-1]) + ring
    g.path(smooth_path(pts, True), c, shade_k=.22)
    if part is not None and g.detail > .4:
        g.curve([S.face(part, line + 8)[0], S.skull(part / 90., .98)], g.width * .5, shade(c, .22))


def long_hair(g, S, c='#241d1c', length=1.6, w=.62, tie=None):
    rear = -1 if S.p['yaw'] >= 0 else 1
    sw = math.sin(g.t * 1.2 + S.x) * .05
    a, b, d = S.skull(rear * .55, .55), S.skull(rear * 1.0, -.45), S.skull(rear * (.86 + sw), -length)
    g.limb([a, b, d], S.r * w * 1.4, S.r * w * (.55 if tie else .9), c)
    if tie:
        g.line([S.skull(rear * 1.12, -.62), S.skull(rear * .66, -.70)], S.r * .14, tie)


def bun(g, S, c='#241d1c', x=-.55, y=.95, r=.34, pin=None):
    q = S.skull(x, y)
    if pin:
        g.line([S.skull(x - .52, y + .10), S.skull(x + .50, y - .06)], S.r * .085 + g.width, INK)
        g.line([S.skull(x - .52, y + .10), S.skull(x + .50, y - .06)], S.r * .085, pin)
    g.ellipse(*q, r * S.r, r * S.r * .92, c, rot=S.roll)


def moustache(g, S, c='#3a302b', w=1., droop=.0):
    for s in (-1, 1):
        a, vis = S.face(s * 3, -30)
        m, _ = S.face(s * 16 * w, -31 - droop * 8)
        b, v2 = S.face(s * 27 * w, -33 - droop * 26)
        if v2 > -.1:
            g.limb([a, m, b], S.r * .15, S.r * .05, c, outline=False, shade_k=0)


def beard(g, S, c='#8d8780', length=.7, w=.55, opened=0.):
    a, b = S.face(-52, -30)[0], S.face(52, -30)[0]
    chin = S.skull(.18 * S.p['yaw'], -1.0 - length)
    g.path(smooth_path([a, S.face(-30, -46)[0], S.face(0, -54)[0], S.face(30, -46)[0], b,
                        S.skull(w * .8 + .1 * S.p['yaw'], -1.0), chin, S.skull(-w * .8 + .1 * S.p['yaw'], -1.0)], True), c)


def glasses(g, S, c='#3b3230', r=.27):
    rims = []
    for lon in (-27, 27):
        q, vis = S.face(lon, 4, 1.04)
        if vis > .15:
            w = S.r * r * (.4 + .6 * vis)
            with g.at(*q, rot=S.roll):
                import skia
                box = skia.Rect.MakeLTRB(-w, -S.r * r, w, S.r * r)
                g.c.drawOval(box, g.paint('#dfeef2', .16))
                g.c.drawOval(box, g.stroke_paint(c, g.width * .75))
            rims.append(q)
    if len(rims) == 2:
        g.line([S.face(-10, 6, 1.05)[0], S.face(10, 6, 1.05)[0]], g.width * .7, c)


def brim_hat(g, S, c='#4a4038', crown=.62, brim=1.55, y=.52, band=None, tilt=0.):
    """Mũ có vành: vành là elip dẹt, chóp ôm sọ."""
    with g.at(*S.skull(0, y), rot=S.roll + tilt * S.f):
        r = S.r
        g.ellipse(0, 0, r * brim, r * .24, c)
        g.poly([(-r * .92, -r * .02), (-r * .84, -r * crown * .8), (-r * .3, -r * crown * 1.05), (r * .3, -r * crown * 1.05), (r * .84, -r * crown * .8), (r * .92, -r * .02)], c, smooth=True)
        if band:
            g.curve([(-r * .92, -r * .06), (0, r * .06), (r * .92, -r * .06)], r * .16, band)


def conical_hat(g, S, c='#d8c08a', w=1.75, h=.95, y=.42):
    with g.at(*S.skull(-.02, y), rot=S.roll):
        r = S.r
        g.poly([(-r * w, r * .10), (0, -r * h - r * .25), (r * w, r * .10), (r * w * .5, r * .26), (-r * w * .5, r * .26)], c)
        if g.detail > .4:
            for k in (.35, .62, .85):
                g.curve([(-r * w * k, r * .10 - r * (h + .33) * (1 - k)), (0, r * .20 - r * (h + .33) * (1 - k)), (r * w * k, r * .10 - r * (h + .33) * (1 - k))], g.width * .45, shade(c, -.36))


def head_cloth(g, S, c='#3d3a45', line=48, knot=True):
    """Khăn quấn/khăn vấn quanh đầu."""
    cap_hair(g, S, c, line=line, back=-.02, volume=1.12)
    if g.detail > .35:
        for k in (.30, .62):
            g.curve([S.skull(-.95, .18 + k * .6), S.skull(0, .42 + k * .72), S.skull(.92, .26 + k * .62)], g.width * .5, shade(c, -.4))
    if knot:
        rear = -1 if S.p['yaw'] >= 0 else 1
        x, y = S.skull(rear * 1.02, .22)
        g.limb([(x, y), (x + rear * S.f * S.r * .25, y + S.r * .4), (x + rear * S.f * S.r * .2, y + S.r * .85)], S.r * .22, S.r * .28, c)


def flat_cap(g, S, c='#5b4a3a', y=.50):
    d = 1 if S.p['yaw'] >= 0 else -1
    with g.at(*S.skull(0, y), rot=S.roll, scale=1.):
        r, s = S.r, S.f * d
        g.poly([(-s * r * 1.04, r * .02), (-s * r * 1.08, -r * .42), (-s * r * .3, -r * .78), (s * r * .72, -r * .60), (s * r * 1.12, -r * .16), (s * r * .95, r * .04)], c, smooth=True)
        g.poly([(s * r * .45, -r * .06), (s * r * 1.12, -r * .16), (s * r * 1.52, r * .10), (s * r * .95, r * .14)], shade(c, -.2), smooth=True)


def hood(g, S, c='#4a4450'):
    rear = -1 if S.p['yaw'] >= 0 else 1
    g.path(smooth_path([S.skull(-rear * .86, .10), S.skull(-rear * .70, .95), S.skull(0, 1.30), S.skull(rear * .95, 1.05), S.skull(rear * 1.32, .10),
                        S.skull(rear * 1.10, -.95), S.skull(rear * .2, -1.25), S.skull(-rear * .25, -1.12), S.skull(rear * .52, -.70), S.skull(rear * .74, .06), S.skull(rear * .35, .64), S.skull(-rear * .4, .66)], True), c)


def backpack(g, S, c='#6b6246', w=.075, h=.20):
    a = S.trunk(.92, -.055)
    b = S.trunk(.92 - h / S.b['torso'], -.055)
    n = -S.f * w * S.h
    g.poly([a, (a[0] + n, a[1] + 4), (b[0] + n * 1.1, b[1]), b], c)
    g.line([(a[0] + n * .1, a[1] + S.h * .06), (a[0] + n, a[1] + S.h * .065)], g.width * .6, shade(c, -.5))


def ushanka_flaps(g, S, c='#7d6a4e'):
    for lon in (-80, 80):
        q, vis = S.face(lon, -5, 1.03)
        if vis > -.1:
            g.ellipse(q[0], q[1], S.r * .26, S.r * .52, c, rot=S.roll)


__all__ = [n for n in dir() if not n.startswith('_') and callable(globals()[n])] + ['clamp']
