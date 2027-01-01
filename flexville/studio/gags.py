"""Staging shared by episodes: the living mirror, big arm, split screens, crowd."""
from director import *
Zc, MZ = 'Zippy', 'Mirror Zip'
def mirror(w, x=250, y=-64, k=1.34, inside=None, rip=(), fog=0., after=None, crack=0., glow=0., wide=1.):
    """the gym mirror. inside() draws in world units and is clipped to the glass; rip = [(age, x, y)] ripple rings"""
    b = w.b; W0, H0 = 430 * k * wide, 820 * k; w.shade(x + 50, y + 26, W0 * .64, 34, .34); g = rrect(x - W0 / 2, y - H0, W0, H0 - 14 * k, 38 * k)
    with b.at(x, y): b.r(-W0 / 2 - 22 * k, -H0 - 22 * k, W0 + 44 * k, H0 + 30 * k, 54 * k, '#c4bdb8', None, .38); b.l([(-W0 / 2 - 11 * k, -H0 * .9), (-W0 / 2 - 11 * k, -H0 * .3)], 7 * k, '#fff', .75)
    glow and b.glow(x, y - H0 / 2, H0 * .95, '#bff4ff', glow); b.f(g, '#7fc3d6', 6, .18)
    with b.clip(g):
        b.r(x - W0 / 2, y - 210 * k, W0, 220 * k, 0, '#5fa6c4', 0, .1); b.l([(x - W0 / 2, y - 210 * k), (x + W0 / 2, y - 210 * k)], 6, '#4b8aa6')
        inside and inside()
        for a, rx, ry in rip:
            for i in range(4):
                q = a * 1.1 - i * .13
                if 0 < q < 1: vfx.ring(b, rx, ry, q * 430, q * 430, 15 * (1 - q) + 2, '#dffaff', (1 - q) * .9)
        for d, q in ((-.44, 50), (-.27, 15), (.33, 40), (.49, 14)): b.p([(x + d * W0, y - H0), (x + d * W0 + q * k, y - H0), (x + d * W0 + q * k - H0 * .4, y), (x + d * W0 - H0 * .4, y)], '#fff', 0, 0, .26)
        if fog: b.r(x - W0 / 2, y - H0, W0, H0, 0, '#e9f6fa', 0, .06, fog)
        if crack: props.crackline(b, x + W0 / 2, y - H0, crack)
        after and after()
    return x - W0 / 2, y - H0, W0, H0
def bigarm(w, sh_, hand, bend=90, hold=None, k=1.):
    """Mirror Zip's arm alone, from sh_ to hand"""
    b = w.b; ex, ey = (sh_[0] + hand[0]) / 2, max(sh_[1], hand[1]) + bend; cast.muscle(b, sh_, (ex, ey), 66 * k, 54 * k, .4); cast.muscle(b, (ex, ey), hand, 54 * k, 30 * k, .42); b.e(ex, ey, 52 * k, 50 * k, INK, 0, 0); A = math.degrees(math.atan2(hand[0] - ex, -(hand[1] - ey))); x, y = lerp(ex, hand[0], .86), lerp(ey, hand[1], .86)
    with b.at(x, y, A): b.r(-48 * k, -32 * k, 96 * k, 64 * k, 16, OR)
    with b.at(hand[0], hand[1], 0): hold and hold(b)
    cast.hand(b, hand[0], hand[1], A, 'nam', 1, INK, 1.7 * k)
def crowd(w, L, y=-130, s=.74, m=None, f='happy'):
    for i, (n, x) in enumerate(L): w.actor(n, x, y - (i % 2) * 30, m[i % len(m)] if m else ['idle', 'arms', 'SH026', 'hips', 'cheer', 'SH034'][i % 6], f if isinstance(f, str) else f[i % len(f)], yaw=-x * .03, s=s)
def split(w, left, right, c1='#ffb45a', c2='#4fa8d8', ang=60, gap=12, x=540):
    """two comic panels with a slanted white gutter; left() and right() draw in screen pixels"""
    b = w.b; w.screen(); d = ang
    for side, c, fn in ((0, c1, left), (1, c2, right)):
        p = poly([(0, 0), (x + d, 0), (x - d, H), (0, H)]) if side == 0 else poly([(x + d, 0), (W, 0), (W, H), (x - d, H)])
        with b.clip(p): S = skia.GradientShader.MakeRadial(skia.Point(270 + 540 * side, 860), 1300, [col(sh(c, .4)), col(sh(c, -.2))]); b.c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=S)); vfx.ray(b, 270 + 540 * side, 860, w.t, a=.15); fn()
    b.l([(x + d, -20), (x - d, H + 20)], 34, INK); b.l([(x + d, -20), (x - d, H + 20)], 20, '#fff')
def pair(w, mz, mm=None, f='calm', fm=None, x=(-300, 250), yaw=28, s=(1., 1.1), talk=False, **k): 
    a = w.actor(Zc, x[0], 0, mz, f, yaw=yaw, s=s[0], talk=talk, **k); return a, w.actor(MZ, x[1], 0, mm or mz, fm or f, yaw=-yaw, s=s[1], lat=True, **k)
pink = lambda b: props.dumbbell(b, props.PK, 1.)
