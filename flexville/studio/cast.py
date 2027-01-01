"""The Flexville cast on the 3D skeleton. Zippy is locked to inputs/references (01-pose, 02-mirror, 03-pink)."""
import math, functools
import skia
from core import *
import rig
# ---------------------------------------------------------------- faces
# bL/bR brow angle (+ = angry), hL/hR brow lift, eo eye open, es eye size, ew right wink, mc smile, mw width, mo open, te teeth (1 row, 2 gritted), ms side pull, lid squint
F0 = dict(bL=.0, bR=.0, hL=0, hR=0, eo=1, es=1, ew=0, mc=.5, mw=.34, mo=0, te=0, ms=0, lid=0, hap=0, sweat=0, tear=0, blush=0, px=0, py=0)
FACE = dict(calm={}, cocky=dict(bL=-.5, hL=.55, bR=.9, mc=.75, mo=.34, te=1, ms=.35, mw=.36), smirk=dict(bL=.75, bR=.75, mc=.7, ms=.55, mw=.30), proud=dict(bL=-.35, bR=-.35, hL=.3, hR=.3, hap=1, mc=.9, mo=.25, te=1),
    happy=dict(bL=-.3, bR=-.3, hL=.3, hR=.3, mc=.9, mo=.55, te=1, mw=.38), laugh=dict(bL=-.4, bR=-.4, hL=.5, hR=.5, hap=1, mc=1, mo=1, te=1, mw=.42), wow=dict(bL=-.35, bR=-.35, hL=1, hR=1, es=1.35, mc=-.1, mo=.85, mw=.17),
    shock=dict(bL=-.6, bR=-.6, hL=1.1, hR=1.1, es=1.5, mc=-.3, mo=1.1, mw=.24, te=1, sweat=1), strain=dict(bL=1.15, bR=1.15, hL=-.25, hR=-.15, ew=1, mc=-.25, mo=.50, mw=.44, te=2, sweat=1), grit=dict(bL=1, bR=1, mc=-.1, mo=.42, mw=.42, te=2),
    angry=dict(bL=1.2, bR=1.2, hL=-.2, hR=-.2, lid=.35, mc=-.7, mw=.28), yell=dict(bL=1.1, bR=1.1, lid=.2, mc=-.35, mo=.95, mw=.36, te=1), sad=dict(bL=-1, bR=-1, hL=.15, hR=.15, mc=-.75, mw=.24), cry=dict(bL=-1, bR=-1, hap=-1, mc=-.8, mo=.5, mw=.3, tear=1),
    worry=dict(bL=-.9, bR=-.9, hL=.4, hR=.4, mc=-.35, mw=.26, sweat=1), think=dict(bL=.5, bR=-.5, hR=.6, mc=-.1, ms=.5, mw=.2, px=.3, py=-.3), suspect=dict(bL=.7, bR=-.3, hR=.45, lid=.45, mc=-.15, mw=.24, ms=-.3), plot=dict(bL=.9, bR=.9, lid=.3, mc=.85, mw=.38, ms=.25),
    wink=dict(bL=-.4, hL=.5, bR=.2, ew=1, mc=.8, ms=.35, mw=.34), tired=dict(bL=-.5, bR=-.5, lid=.6, mc=-.3, mw=.22), flat=dict(mc=0, mw=.24), dizzy=dict(bL=-.6, bR=.6, es=1.2, mc=-.2, mo=.3, mw=.3, te=2), love=dict(bL=-.4, bR=-.4, hL=.5, hR=.5, mc=.9, mw=.3, blush=1), smile=dict(bL=-.2, bR=-.2, hL=.15, hR=.15, mc=.85, mw=.3),
    browup=dict(bL=-.7, hL=1.7, mc=0, mw=.24), sneeze=dict(bL=-.9, bR=-.9, hL=.9, hR=.9, hap=-1, mc=-.2, mo=.7, mw=.2), achoo=dict(bL=1, bR=1, hap=-1, mc=-.1, mo=1, mw=.34, te=1))
@functools.lru_cache(None)
def getface(n): return dict(F0, **FACE[n])
def mixface(a, b, k): return {q: lerp(a[q], b[q], k) for q in F0}
def drawface(b, M, r, F, talk=0., blink=0., c=INK, t=0.):
    """M head matrix; features sit on the sphere and foreshorten when the head turns"""
    yaw = math.atan2(M[2], M[8]); pit = -math.asin(cl(M[5], -1, 1)); cy = math.cos(yaw)
    if cy < .12: return
    q = r / 100.
    def pt(lon, lat):
        v = rig.mv(M, (math.sin(lon) * math.cos(lat), math.sin(lat), math.cos(lon) * math.cos(lat))); return v[0] * r, -v[1] * r, v[2]
    fw = lambda lon: max(.3, abs(math.cos(yaw + lon))) ** .6
    for i, (lon, br, h) in enumerate(((.30, F['bL'], F['hL']), (-.30, F['bR'], F['hR']))):   # i=0 is the character's left = screen right
        lon += .05 * 0; x, y, z = pt(lon, .0)
        if z < .05: continue
        w = fw(lon); sd = 1 if i == 0 else -1; win = F['ew'] if i == 0 else 0; eo = F['eo'] * (1 - blink) * (1 - F['lid'] * .55); hp = F['hap']
        ex, ey = x, y + 2 * q
        if win > .5: b.l([(ex - 15 * q * w, ey - 7 * q), (ex + 13 * q * w, ey + 1 * q)], 7 * q, c); b.l([(ex - 15 * q * w, ey + 9 * q), (ex + 13 * q * w, ey + 1 * q)], 7 * q, c)
        elif hp > .5: b.l(f'M{ex - 13 * q * w} {ey + 6 * q}Q{ex} {ey - 18 * q} {ex + 13 * q * w} {ey + 6 * q}', 7.5 * q, c)
        elif hp < -.5: b.l(f'M{ex - 13 * q * w} {ey - 2 * q}Q{ex} {ey + 12 * q} {ex + 13 * q * w} {ey - 2 * q}', 7.5 * q, c)
        elif eo < .15: b.l([(ex - 11 * q * w, ey + 2 * q), (ex + 11 * q * w, ey + 2 * q)], 7 * q, c)
        else:
            es = F['es']; rx, ry = 9.2 * q * w * es, 22 * q * es ** .8 * eo
            if es > 1.18: b.e(ex, ey, rx * 1.75, ry * 1.18, '#fff', 4 * q, 0); b.e(ex + F['px'] * 8 * q, ey + F['py'] * 10 * q, rx * .8, ry * .55, c, 0, 0); b.e(ex - rx * .15 + F['px'] * 8 * q, ey - ry * .22, rx * .25, rx * .3, '#fff', 0, 0)
            else: b.e(ex + F['px'] * 6 * q, ey + F['py'] * 7 * q, rx, ry, c, 0, 0); b.e(ex - rx * .25 + F['px'] * 6 * q, ey - ry * .42 + F['py'] * 7 * q, rx * .28, ry * .18, '#fff', 0, 0)
            if F['lid'] > .1: b.l([(ex - 15 * q * w, ey - ry * 1.02 - sd * 3 * q), (ex + 15 * q * w, ey - ry * 1.02 + sd * 3 * q)], 6 * q, c)
        bx, by = pt(lon * 1.02, .385 + h * .10)[:2]; tl = br * sd * 11 * q; cv = -5 * q * (1 - abs(br) * .5)
        b.l(f'M{bx - 21 * q * w} {by + tl}Q{bx} {by + cv} {bx + 21 * q * w} {by - tl}', 9.5 * q, c)
    mo = max(F['mo'] * (1 - .35 * (talk > .02)), 0) ; 
    if talk > .02: mo = max(mo * .55, talk * (.9 if F['te'] != 2 else .6))
    lon = -F['ms'] * .0; x, y, z = pt(F['ms'] * .22, -.46)
    if z > .02:
        w = fw(0); mw = F['mw'] * 100 * q * w * (1 - .22 * talk); mc = F['mc'] * 15 * q; k = F['ms'] * 9 * q; op = mo * 30 * q
        L, R = (x - mw, y - mc * .9 + k * .5), (x + mw, y - mc * .9 - k)
        if op < 3 * q:
            b.l(f'M{L[0]} {L[1]}Q{x} {y + mc * 1.5} {R[0]} {R[1]}', 7 * q, c)
            if F['ms'] > .2: b.l([(R[0] - 5 * q, R[1] - 6 * q), (R[0] + 5 * q, R[1] + 3 * q)], 5.5 * q, c)
        else:
            up = y + mc * .55 - op * .30; lo = y + mc * 1.35 + op * 1.55
            if F['te'] == 2 and talk < .05:
                p = svg(f'M{L[0]} {y - op * .1}Q{L[0]} {y - op * .9} {x} {y - op * .95}Q{R[0]} {y - op * .9} {R[0]} {y - op * .1}Q{R[0] + 2 * q} {y + op * .95} {x} {y + op * .9}Q{L[0] - 2 * q} {y + op * .95} {L[0]} {y - op * .1}Z'); b.f(p, '#fff', 4.5 * q, .05)
                with b.clip(p): [b.l([(x + i * mw * .36, y - op * 1.1), (x + i * mw * .34, y + op * 1.1)], 3.4 * q, c) for i in (-2, -1, 0, 1, 2)]
            else:
                p = svg(f'M{L[0]} {L[1]}Q{x} {up} {R[0]} {R[1]}Q{x + mw * .75} {lo} {x} {lo}Q{x - mw * .75} {lo} {L[0]} {L[1]}Z'); b.f(p, '#6b1a22', 4.5 * q, .1)
                with b.clip(p):
                    if op > 12 * q: b.e(x, lo + 1 * q, mw * .62, op * .55, '#f0707c', 0, .1)
                    if F['te']: b.f(svg(f'M{L[0]} {L[1]}Q{x} {up} {R[0]} {R[1]}L{R[0]} {R[1] + op * .42}Q{x} {up + op * .55} {L[0]} {L[1] + op * .42}Z'), '#fff', 2.5 * q, 0)
    if F['blush'] > .3: [b.soft(pt(s * .62, -.22)[0], pt(s * .62, -.22)[1], 17 * q, 10 * q, '#ff6b7d', .5, 4) for s in (-1, 1)]
    if F['sweat'] > .4:
        for i in range(3): u = (t * 1.1 + i * .33) % 1; a = -.9 - i * .42; d = (1.10 + u * .5) * r; drop(b, math.sin(a) * d, -math.cos(a) * d + u * u * 40 * q, 15 * q * (1 - .4 * u), a * 57)
    if F['tear'] > .4:
        for s in (-1, 1): u = (t * .9 + (s > 0) * .5) % 1; x, y, _ = pt(s * .36, -.1); drop(b, x + s * u * 10 * q, y + u * 75 * q, 10 * q, 0)
def drop(b, x, y, r, rot=0, c='#63bdf7'):
    with b.at(x, y, rot, r / 10): b.s('M0 -20C5 -10 10 -4 10 4A10 10 0 0 1 -10 4C-10 -4 -5 -10 0 -20Z'.replace('A10 10 0 0 1 -10 4', 'C10 17 -10 17 -10 4'), c, 3, .2); b.e(-3, 3, 2.4, 3.6, '#fff', 0, 0, .8)
# ---------------------------------------------------------------- head
def band(b, M, r, c=OR, bolt=True, tails=True, t=0., wind=0., lat=(.41, .83), c2='#fff', pre=False):
    """a cloth ring round the sphere, tipped up at the front like the references"""
    Mb = rig.mm(M, rig.rot(-.20, 0, -.05)); yaw = math.atan2(M[2], M[8])
    def edge(la):
        P = []
        for i in range(73):
            lo = i / 72 * TAU; v = rig.mv(Mb, (math.sin(lo) * math.cos(la), math.sin(la), math.cos(lo) * math.cos(la)))
            P.append((lo, v[0] * r, -v[1] * r, v[2]))
        k = [i for i in range(72) if P[i][3] <= 0 < P[i + 1][3]]; k = k[0] + 1 if k else 0
        Q = [P[(k + j) % 72] for j in range(72)]; out = []
        for q in Q:
            if q[3] < 0: break
            out.append((q[1], q[2]))
        if len(out) < 2: return [(-r, -r * math.sin(la)), (r, -r * math.sin(la))]
        return out if out[0][0] < out[-1][0] else out[::-1]
    lo, hi = edge(lat[0]), edge(lat[1]); ow = b.ow * r / 150
    yk = lerp(1, -1, ss(.12, .55, yaw)) if abs(yaw) < 2.2 else 1; hid = abs(yk) < .86   # mid-turn the knot passes behind the head
    if tails and pre == hid:   # the knot stays on the side away from where he looks
        k = lerp(1, -1, ss(.12, .55, yaw)) if abs(yaw) < 2.2 else 1; sgn = 1 if k >= 0 else -1; kx, ky = k * r * .965, -r * .50 - r * .02 * sgn
        for a0, L, w in ((-22, .66, .16), (22, .60, .15)):
            a = a0 + math.sin(t * 3.1 + a0) * (5 + 12 * wind) - wind * 14
            with b.at(kx, ky, a * sgn, sgn, 1): u = math.sin(t * 5 + a0) * 6; b.s(f'M0 {-r * .05}Q{r * .3} {-r * w + u} {r * L} {-r * w * 1.05}L{r * L * .93} {r * w * .1}L{r * L * 1.02} {r * w * 1.1}Q{r * .3} {r * w * .7 + u} 0 {r * .07}Z', sh(c, -.04), ow, .14)
        b.e(kx, ky, r * .085, r * .11, c, ow, .1)
    if pre: return
    p = skia.Path(); p.moveTo(*lo[0]); [p.lineTo(*q) for q in lo[1:]]; A, B2 = lo[-1], hi[-1]; p.lineTo(A[0] + r * .03, (A[1] + B2[1]) / 2); [p.lineTo(*q) for q in hi[::-1]]; p.lineTo(lo[0][0] - r * .03, (lo[0][1] + hi[0][1]) / 2); p.close()
    with b.clip(oval(0, 0, r + ow, r + ow)): b.f(p, c, ow, .16)
    if bolt:
        v = rig.mv(Mb, (0, math.sin(sum(lat) / 2), math.cos(sum(lat) / 2)))
        if v[2] > .15: 
            with b.at(v[0] * r, -v[1] * r, 0, max(.25, math.cos(yaw)) * r / 150, r / 150): b.bolt(0, 0, .98, c2)
def headball(b, r, c='#fff', a=1.):
    ow = b.ow * r / 150 * 1.15; b.c.drawCircle(0, 0, r + ow * .5, b.paint(INK, a))
    S = skia.GradientShader.MakeRadial(skia.Point(-r * .22, -r * .25), r * 1.35, [col(sh(c, .5)), col(c), col(mixc(c, '#9a96b4', .22)), col(mixc(c, '#7d7aa0', .45))], [0., .45, .8, 1.])
    b.c.drawCircle(0, 0, r - ow * .5, b.paint('#fff', a, sh_=S))
# ---------------------------------------------------------------- hands, feet, cloth
def hand(b, x, y, ang, k, side, c=INK, s=1., o=''):
    """ang = screen angle of the forearm (deg, 0 = pointing up)"""
    g = '#55545f'; 
    with b.at(x, y, ang, s * side, s):
        if k in ('nam', 'like', 'chi', 'kiemchi', 'pinky'):
            if k in ('chi', 'kiemchi'): b.l([(6, -36), (8, -82)], 19, c)
            if k == 'like': b.l([(-16, -24), (-22, -74)], 20, c)
            if k == 'pinky': b.l([(24, -26), (34, -66)], 13, c)
            b.e(0, -26, 34, 31, c, 0, 0); b.l('M12 -50Q4 -36 10 -18', 3, g, .8); b.l('M25 -42Q17 -32 22 -16', 3, g, .8); b.l('M-20 -22Q-6 -10 12 -12', 3, g, .8)
        else:
            sp = {'xoe': 24, 'mo': 13, 'trao': 15}.get(k, 9); L = 34 if k != 'long' else 26
            b.e(0, -18, 25, 25, c, 0, 0)
            for i in range(4): a = (i - 1.5) * sp * RAD_; b.l([(math.sin(a) * 20, -24 - math.cos(a) * 8), (math.sin(a) * (24 + L), -22 - math.cos(a) * (16 + L))], 14.5, c)
            a = -(50 if k == 'long' else 68) * RAD_; b.l([(-10, -12), (-10 + math.sin(a) * 34, -14 - math.cos(a) * 30)], 15, c)
RAD_ = math.pi / 180
def shoe(b, x, y, yaw, pit, side, c='#fff', sole=OR, s=1., roll=0.):
    """chunky sneaker; side profile that shortens towards the camera"""
    a = yaw + side * .62; sx = math.sin(a); d = 1 if sx >= 0 else -1; L = .70 + .36 * abs(sx)
    if math.cos(a) < -.35: L *= .92
    with b.at(x, y, pit * 57 * d * .9 * max(.25, abs(sx)), d * L * s, s):
        b.s('M-52 -18C-60 -62 -50 -104 -20 -112C2 -116 22 -110 28 -98C48 -74 92 -70 112 -44C122 -30 122 -18 118 -12L-50 -12Z', c, None, .13)
        b.s('M-34 -112C-28 -124 14 -124 24 -108C26 -98 18 -88 -2 -88C-22 -88 -36 -98 -34 -112Z', sole if c == '#fff' else sh(c, -.2), 5, .1)
        for i, (u, v) in enumerate(((20, -86), (38, -72), (58, -61))): b.l(f'M{u - 14} {v + 10}Q{u + 2} {v - 8} {u + 22} {v - 2}', 13, INK); b.l(f'M{u - 14} {v + 10}Q{u + 2} {v - 8} {u + 22} {v - 2}', 7, sh(c, .5))
        b.s('M-60 -22C-62 -4 -56 2 -40 2L-6 2L2 -6L26 -6L32 2L104 2C124 2 130 -8 124 -26C96 -14 20 -14 -60 -22Z', sole, None, .12)
def limb(b, P, w, c=INK, hl=True, ol=0, k=.34):
    (ax, ay), (bx, by), (cx, cy) = P; u = lambda p, q, t: (lerp(p[0], q[0], t), lerp(p[1], q[1], t)); m, n = u((bx, by), (ax, ay), k), u((bx, by), (cx, cy), k)
    p = skia.Path(); p.moveTo(ax, ay); p.lineTo(*m); p.quadTo(bx, by, *n); p.lineTo(cx, cy)
    if ol: b.line(p, w + ol * 2)
    b.line(p, w, c)
    if hl: b.line(p, w * .16, '#77757f' if rgb(c)[0] < .2 else sh(c, .5), .55)
def shorts(b, hip, up, legs, c=OR, trim='#fff', L=100, W=46, wl=44, ol=None):
    """legs: [(hipjoint, knee)] in screen space; each leg is a quad from the full waistband to its hem, so the crotch appears by itself"""
    ux, uy = up; rx, ry = -uy, ux; top = (hip[0] + ux * wl, hip[1] + uy * wl); ww = W * .96; A, Z = (top[0] - rx * ww, top[1] - ry * ww), (top[0] + rx * ww, top[1] + ry * ww)
    if A[0] > Z[0]: A, Z = Z, A
    ps, ends = [], []
    for (h, kn) in legs:
        dx, dy = kn[0] - h[0], kn[1] - h[1]; n = math.hypot(dx, dy)
        if n < 30: dx, dy, n = -ux, -uy, 30
        dx, dy = dx / n, dy / n; k = min(1, .35 + n / 200); nx, ny = -dy, dx
        if nx * rx + ny * ry > 0 and rx > 0 or (nx < 0 and rx <= 0): nx, ny = -nx, -ny
        if nx > 0: nx, ny = -nx, -ny
        e = (h[0] + dx * L * k, h[1] + dy * L * k); l, r = (e[0] + nx * W, e[1] + ny * W), (e[0] - nx * W, e[1] - ny * W)
        p = skia.Path(); p.moveTo(*A); p.lineTo(*Z); p.quadTo(lerp(Z[0], r[0], .5) + 7, lerp(Z[1], r[1], .5), *r); p.quadTo(e[0] + dx * 9, e[1] + dy * 9, *l); p.quadTo(lerp(A[0], l[0], .5) - 7, lerp(A[1], l[1], .5), *A); p.close(); ps.append(p); ends.append((e, (dx, dy), (nx, ny), l, r))
    U = union(*ps); b.f(U, c, ol, .15)
    with b.clip(U):
        if trim:
            for p, (e, d, n, l, r) in zip(ps, ends):
                q = skia.Path(); q.moveTo(l[0] - d[0] * 8, l[1] - d[1] * 8); q.quadTo(e[0] + d[0] * 1, e[1] + d[1] * 1, r[0] - d[0] * 8, r[1] - d[1] * 8); b.line(q, 9, trim)
                o = l if (e[0] - hip[0]) < 0 else r; i = A if (e[0] - hip[0]) < 0 else Z; g = 11 if i is A else -11
                if abs(e[0] - hip[0]) > 14: b.l([(o[0] + g, o[1] - 8), (lerp(o[0], i[0], .78) + g * 1.1, lerp(o[1], i[1], .78))], 8, trim)
        b.l([(A[0] - ux * 17, A[1] - uy * 17), (Z[0] - ux * 17, Z[1] - uy * 17)], 4, sh(c, -.35))
        b.l([(top[0] - ux * 18, top[1] - uy * 18), (hip[0] - ux * 26, hip[1] - uy * 26)], 3.4, sh(c, -.35), .7)
def torso(b, neck, hip, c, w0=46, w1=54, ol=None, deco=None):
    dx, dy = hip[0] - neck[0], hip[1] - neck[1]; n = math.hypot(dx, dy) or 1; a = math.degrees(math.atan2(-dx, dy))
    with b.at(neck[0], neck[1], a):
        b.s(f'M{-w0 * .5} 2C{-w0} 6 {-w0 - 6} 26 {-w0 - 4} 54L{-w1} {n + 26}Q0 {n + 42} {w1} {n + 26}L{w0 + 4} 54C{w0 + 6} 26 {w0} 6 {w0 * .5} 2Z', c, ol)
        if deco: deco(b, n, w0, w1)
# ---------------------------------------------------------------- hair and hats, head units r=100, f = face centre x, c = cos(yaw)
def hair_bun(h, big=40, y=-118):
    def back(b, f, c, t): b.e(-f * .5, y, big, big * .92, h); b.e(0, -12, 106, 100, h)
    def front(b, f, c, t):
        with b.clip(oval(0, 0, 103, 103)): b.s(f'M-120 -20C-110 -60 {f - 50} -66 {f} -74C{f + 50} -66 110 -60 120 -20L120 -130L-120 -130Z', h, 5) if c > -.2 else b.e(0, 0, 104, 104, h, 5)
    return back, front
def hair_cap(h, hat=None, brim=True, badge=None, back_=True):
    def back(b, f, c, t): back_ and h and b.s('M-104 -10C-112 40 -96 66 -84 70L-60 30L60 30L84 70C96 66 112 40 104 -10Z', h)
    def front(b, f, c, t):
        H_ = hat or h; b.s(f'M-104 -18C-104 -96 -50 -124 0 -124C50 -124 104 -96 104 -18C60 {-44 - 8 * c} -60 {-44 - 8 * c} -104 -18Z', H_)
        if brim:
            d = 1 if f >= 0 else -1
            if c > -.2: b.s(f'M{f * .9 - 74} -32C{f * 1.05 - 60} -60 {f * 1.05 + 60} -60 {f * .9 + 74} -32C{f * 1.5 + 60} {-8} {f * 1.5 - 60} {-8} {f * .9 - 74} -32Z', sh(H_, -.15))
        b.e(0, -124, 9, 7, H_, 4)
        if badge and c > .1: badge(b, f * .92, -82)
    return back, front
def glasses(kind='round', col_='#22222a', lens='#bfe6ff'):
    def front(b, f, c, t):
        if c < .15: return
        w = max(.45, c)
        for s in (-1, 1):
            x = f * .96 + s * 31 * w
            if kind == 'round': b.e(x, 0, 25 * w, 26, lens, 0, 0, .35); b.c.drawPath(oval(x, 0, 25 * w, 26), b.paint(col_, 1, 7))
            else: b.c.drawPath(rrect(x - 26 * w, -22, 52 * w, 42, 7), b.paint(lens, .35)); b.c.drawPath(rrect(x - 26 * w, -22, 52 * w, 42, 7), b.paint(col_, 1, 8))
        b.l([(f * .96 - 7 * w, -2), (f * .96 + 7 * w, -2)], 6, col_)
    return None, front
def goggles(c1='#ffc926', up=True, lens='#8fe3ff'):
    def front(b, f, c, t):
        y = -62 if up else 0
        with b.clip(oval(0, 0, 104, 104)): b.l(f'M-106 {y + 14}Q{f} {y - 6} 106 {y + 14}', 22, INK); b.l(f'M-106 {y + 14}Q{f} {y - 6} 106 {y + 14}', 13, '#4a4550')
        if c > .05:
            for s in (-1, 1): w = max(.4, c); x = f * .9 + s * 31 * w; b.e(x, y, 31 * w, 29, c1, 5); b.e(x, y, 21 * w, 19, lens, 4); b.l([(x - 9 * w, y + 5), (x + 3 * w, y - 9)], 5, '#fff', .8)
    return None, front
def tail_hair(h, n=1, y=-30, L=150, braid=False, tie='#fff'):
    def back(b, f, c, t):
        b.e(0, -10, 107, 102, h)
        for i in range(n):
            s = (1 if i else -1) if n > 1 else (-1 if f > 12 else 1); x = s * 92 - (f * .4 if n == 1 else 0); w = math.sin(t * 2.6 + i) * 10
            if braid: [b.e(x + s * (10 + j * 3) + w * j * .15, y + 20 + j * 30, 20 - j * 1.6, 19, sh(h, -.05 * (j % 2)), 5) for j in range(5)]
            else: b.s(f'M{x - 20} {y}C{x + s * 70} {y - 40} {x + s * 96 + w} {y + L * .5} {x + s * 46 + w} {y + L}C{x + s * 50} {y + L * .5} {x + s * 20} {y + 50} {x - 10} {y + 34}Z', h)
            b.e(x + s * 4, y + 8, 13, 15, tie, 4)
    def front(b, f, c, t):
        with b.clip(oval(0, 0, 104, 104)):
            if c > -.2: b.s(f'M-120 0C-112 -50 {f - 60} -40 {f - 30} -66C{f + 20} -46 {f + 70} -60 120 0L120 -130L-120 -130Z', h, 5)
            else: b.e(0, 0, 106, 106, h, 5)
    return back, front
def bob(h, curl=False, L=74):
    def back(b, f, c, t):
        if curl: [b.e(math.cos(a) * 92, -18 + math.sin(a) * 84, 36, 35, h) for a in [i * .52 + .2 for i in range(13)] if math.sin(a) < .75]
        else: b.s(f'M-112 -10C-116 -130 116 -130 112 -10L116 {L}Q92 {L + 18} 70 {L}L-70 {L}Q-92 {L + 18} -116 {L}Z', h)
    def front(b, f, c, t):
        with b.clip(oval(0, 0, 105, 105)):
            if c > -.2: b.s(f'M-120 20C-112 -30 {f - 66} -34 {f - 52} -60C{f - 10} -44 {f + 40} -44 {f + 56} -60C{f + 70} -34 112 -30 120 20L120 -130L-120 -130Z', h, 5)
            else: b.e(0, 0, 107, 107, h, 5)
        if curl: [b.e(f * .5 + i * 36, -96 + abs(i) * 11, 27, 24, h, 5) for i in (-2, -1, 1, 2, 0)]
    return back, front
def stache(c='#4b3226', w=34):
    def front(b, f, cy, t):
        if cy > .15: k = max(.5, cy); b.s(f'M{f} 22C{f + 10 * k} 12 {f + w * k} 16 {f + (w + 12) * k} 32C{f + w * k} 36 {f + 10 * k} 38 {f} 30C{f - 10 * k} 38 {f - w * k} 36 {f - (w + 12) * k} 32C{f - w * k} 16 {f - 10 * k} 12 {f} 22Z', c, 4)
    return None, front
def tuft(h, n=3):
    def front(b, f, c, t): [b.l(f'M{i * 16 - f * .3} -94Q{i * 20 - f * .3} -124 {i * 24 + 16 - f * .3} -132', 10, h) for i in range(-(n // 2), n // 2 + 1)]
    return None, front
def visor(c='#18a8a8'):
    def front(b, f, cy, t):
        b.s('M-103 -22C-60 -52 60 -52 103 -22L100 -48C60 -76 -60 -76 -100 -48Z', c)
        if cy > -.2: b.s(f'M{f - 70} -38C{f - 50} -60 {f + 50} -60 {f + 70} -38C{f * 1.5 + 62} -14 {f * 1.5 - 62} -14 {f - 70} -38Z', sh(c, .25))
    return None, front
def tophat(c='#26325f', bnd='#ffc93c'):
    def front(b, f, cy, t): b.s('M-62 -84L-70 -196Q0 -214 70 -196L62 -84Z', c); b.s('M-64 -104L-66 -128Q0 -140 66 -128L64 -104Q0 -118 -64 -104Z', bnd, 4); b.s('M-112 -72Q0 -122 112 -72Q116 -58 100 -58Q0 -96 -100 -58Q-116 -58 -112 -72Z', c)
    return None, front
def headband(c, bolt=False): return 'band', c, bolt
# body decorations, in torso space (0,0 neck, n down)
def zipdeco(c='#fff'): return lambda b, n, a, w: (b.l([(0, 8), (0, n + 26)], 4, c), b.l([(-a, 30), (-w + 4, n + 20)], 7, c), b.l([(a, 30), (w - 4, n + 20)], 7, c))
def overall(c='#2f6fd0'):
    def d(b, n, a, w): b.s(f'M{-a * .62} {n * .36}L{a * .62} {n * .36}L{w - 1} {n * .72}L{w} {n + 26}Q0 {n + 42} {-w} {n + 26}L{-w + 1} {n * .72}Z', c, 5); b.l([(-a * .5, n * .38), (-a * .62, 6)], 11, c); b.l([(a * .5, n * .38), (a * .62, 6)], 11, c); b.r(-20, n * .48, 40, 34, 6, sh(c, .12), 4); [b.e(s * a * .5, n * .4, 6, 6, '#ffd24a', 3) for s in (-1, 1)]; b.r(-w - 4, n + 4, w * 2 + 8, 18, 6, '#8a5a34', 4); b.r(w - 22, n + 8, 20, 32, 5, '#a8703f', 4)
    return d
def cardigan(c='#8d4fa0', shirt='#f6e9ff'): return lambda b, n, a, w: (b.s(f'M-14 4L14 4L12 {n + 32}L-12 {n + 32}Z', shirt, 4), [b.e(-20, 40 + i * n * .28, 6, 6, '#ffd76a', 3) for i in range(3)])
def dots(c='#fff', bg=None): return lambda b, n, a, w: ([b.e(x, 26 + y * 34 + (i % 2) * 12, 7, 7, c, 0, 0) for i, x in enumerate((-30, -10, 10, 30)) for y in range(int(n / 34))], b.l([(0, 6), (0, n + 26)], 4, INK, .5), b.l([(-18, 4), (4, n * .5), (22, 4)], 4, INK), b.e(4, n * .54, 17, 17, '#ffd23f', 5), b.e(4, n * .54, 10, 10, '#fff', 3), b.l([(4, n * .54), (4, n * .54 - 7)], 3))
def robe(c1='#6a8fc8', c2='#f2f5ff'):
    def d(b, n, a, w):
        p = svg(f'M{-a * .5} 2C{-a} 6 {-a - 6} 26 {-a - 4} 54L{-w - 22} {n + 190}Q0 {n + 210} {w + 22} {n + 190}L{a + 4} 54C{a + 6} 26 {a} 6 {a * .5} 2Z'); b.f(p, c1)
        with b.clip(p): [b.l([(x, 0), (x * 1.5, n + 210)], 9, c2, .85) for x in range(-60, 61, 20)]; b.s(f'M-20 0L0 {n * .6}L20 0Z', '#fff', 4)
        b.l([(-22, 2), (4, n * .62), (6, n + 200)], 5); b.l([(22, 2), (4, n * .62)], 5); b.r(-w - 2, n - 8, w * 2 + 4, 22, 8, sh(c1, -.35), 5); b.tube([(10, n + 6), (22, n + 60)], 11, sh(c1, -.35), 4)
    return d
def sash(c='#20306e', suit='#4b5f8f', txt='MAYOR'):
    def d(b, n, a, w): b.s('M-16 2L0 40L16 2Z', '#fff', 4); b.s('M-7 10L7 10L10 56L0 70L-10 56Z', '#e8433f', 4); p = svg(f'M{-a - 2} 30L{-a + 20} 6L{w + 2} {n + 2}L{w - 6} {n + 30}Z'); b.f(p, c, 5); b.l([(-a + 4, 26), (w - 10, n + 18)], 4, '#ffcf4a')
    return d
def apron(c='#ffb38a'): return lambda b, n, a, w: (b.s(f'M{-a * .5} {n * .25}L{a * .5} {n * .25}L{w + 2} {n * .7}L{w + 4} {n + 64}Q0 {n + 84} {-w - 4} {n + 64}L{-w - 2} {n * .7}Z', c, 5), b.r(-22, n * .8, 44, 34, 8, sh(c, .3), 4))
def vest(c='#5b4aa8'): return lambda b, n, a, w: ([b.s(f'M{s * 10} 4L{s * a * .9} 8L{s * (a + 4)} 54L{s * w} {n + 24}L{s * 16} {n + 30}Z', c, 5) for s in (-1, 1)], [b.r(s * 32 - 13, n * .62, 26, 26, 4, sh(c, .25), 4) for s in (-1, 1)], b.l([(28, n * .62), (30, n * .45)], 7, '#c9ced8'), b.l([(38, n * .62), (39, n * .48)], 7, '#ff8a3a'))
def belt(c='#7a4a2a'): return lambda b, n, a, w: (b.r(-w - 6, n - 24, w * 2 + 12, 40, 8, c, 5), b.r(-16, n - 20, 32, 32, 5, '#ffd24a', 4))
def stripes(c='#fff', k=3): return lambda b, n, a, w: [b.l([(-a + 2, 34 + i * n / k), (a - 2, 34 + i * n / k)], 12, c) for i in range(k)]
def badge_star(b, x, y): b.star(x, y, 22, '#ffd23f', ol=4)
def plain(b, n, a, w): pass
# ---------------------------------------------------------------- roster
def D(**k): return k
CAST = {
 'Zippy': D(band=OR, bottom=('shorts', OR), wrist=OR),
 'Mirror Zip': D(body='muscle', band=OR, bottom=('shorts', OR), wrist=OR),
 'Mom': D(top='#12a5a0', deco=zipdeco(), sleeve='#12a5a0', bottom=('pants', '#12a5a0'), hd=[hair_bun('#6b3f2a')], shoe=('#fff', '#ff6f91'), s=.97),
 'Dad': D(top='#ffe08a', deco=overall(), sleeve='#ffe08a', short=1, bottom=('pants', '#2f6fd0'), hd=[tuft('#5a3b28', 3), goggles('#ffc926'), stache('#5a3b28')], shoe=('#8a5a34', '#3c2a1e'), s=1.02, w=(54, 62)),
 'Gran June': D(top='#8d4fa0', deco=cardigan(), sleeve='#8d4fa0', bottom=('skirt', '#5c3a78'), hd=[hair_bun('#dfe2ea', 38), glasses('round', '#b8862b')], shoe=('#37c26b', '#fff'), s=.86, face='calm'),
 'Pip': D(top='#ffd23f', deco=stripes('#ff8a3a'), bottom=('shorts', '#7a4fd0'), hd=[hair_cap('#8a5230', '#7a4fd0', badge=badge_star)], shoe=('#ff6f91', '#fff'), s=.66, hr=1.18),
 'Mr. Pike': D(top='#6a8fc8', deco=robe(), sleeve='#6a8fc8', bottom=('bare', '#fff'), hd=[tuft('#7a7f8c', 3), glasses('square')], shoe=('#b9573f', '#6a2e22'), s=.95, face='suspect'),
 'Coach Dot': D(top='#18a8a8', deco=dots(), sleeve='#18a8a8', bottom=('pants', '#1d3557'), hd=[bob('#26222c', L=40), visor()], shoe=('#fff', '#18a8a8'), s=.98),
 'Mayor Watt': D(top='#4b5f8f', deco=sash(), sleeve='#4b5f8f', bottom=('pants', '#4b5f8f'), hd=[tophat(), stache('#e9e9ef', 40)], shoe=('#ffd24a', '#c98a12'), s=.98, w=(56, 68)),
 'Luna': D(top='#f4f1ff', deco=zipdeco('#a58be8'), bottom=('pants', '#6d5bd0'), hd=[tail_hair('#b79cf2', 1)], shoe=('#fff', '#b79cf2'), s=.95),
 'Ruby': D(top='#e8433f', deco=belt(), bottom=('shorts', '#2c2a38'), hd=[tail_hair('#c8321f', 2, braid=True, tie='#ffd24a')], shoe=('#e8433f', '#fff'), s=1.03, w=(66, 60), arm=1.55),
 'Mia': D(top='#fff', deco=stripes('#12b5b0', 4), sleeve='#12b5b0', bottom=('pants', '#2c3350'), hd=[bob('#17b8b0', L=52)], shoe=('#12b5b0', '#fff'), s=.95, face='suspect'),
 'Bella': D(top='#fff3e6', deco=apron(), sleeve='#fff3e6', short=1, bottom=('pants', '#9a6a4c'), hd=[bob('#8c4a2c', curl=True), glasses('round', '#e07a4a')], shoe=('#ffb38a', '#fff'), s=.95),
 'Nova': D(top='#dfe3f0', deco=vest(), sleeve='#dfe3f0', bottom=('pants', '#3a3f5c'), hd=[bob('#3a2f55', L=30), goggles('#9a5cff', lens='#d8b8ff')], shoe=('#9a5cff', '#fff'), s=.96),
 'Zara': D(top='#2fbf71', deco=stripes('#fff', 2), bottom=('shorts', '#1d6b46'), hd=[bob('#231d20', curl=True), headband('#2fbf71')], shoe=('#2fbf71', '#fff'), s=.99),
 'Cleaner': D(top='#7fb7a2', deco=overall('#3f7f6c'), sleeve='#dff0ea', bottom=('pants', '#3f7f6c'), hd=[hair_cap('#6a4a36', '#3f7f6c'), stache('#6a4a36', 30)], shoe=('#5b6472', '#2e333c'), s=.93, w=(52, 60)),
}
HC = ['#2b2430', '#6b3f2a', '#a8632e', '#e0b04a', '#c8421f', '#8d93a3', '#3f6fd0', '#d05fa0', '#2f9f7a']
TC = ['#ef5b5b', '#3f8fe8', '#ffb52e', '#38b27a', '#8f62d8', '#ff8a4c', '#19a7b5', '#e0669a', '#5b6bc0', '#9ac23c', '#d9d2c5', '#40465a']
@functools.lru_cache(None)
def extra(n):
    """a townsperson from a number: hair x hat x clothes x build, so a crowd never repeats"""
    h = lambda k: h1(n * 13.7 + k * 3.1); pk = lambda L, k: L[int(h(k) * len(L)) % len(L)]; hc, tc, pc = pk(HC, 1), pk(TC, 2), pk(['#2c3350', '#4a4f63', '#6a4a36', '#2f6fd0', '#7a7f8c', '#a2543a'], 3)
    hd = [pk([hair_bun(hc), bob(hc), bob(hc, True), bob(hc, L=36), tail_hair(hc, 1), tail_hair(hc, 2), tuft(hc, 5), hair_cap(hc, pk(TC, 9)), hair_cap(hc, pk(TC, 10), False), tuft(hc, 3)], 4)]
    if h(5) > .72: hd.append(glasses(pk(['round', 'square'], 6)))
    if h(7) > .84: hd.append(stache(hc))
    return D(top=tc, deco=pk([plain, stripes('#fff', 3), zipdeco(), overall(pk(TC, 11)), dots('#fff') if h(12) > .8 else plain, vest(pk(TC, 13)), apron(pk(TC, 14)) if h(15) > .7 else stripes(pk(TC, 16), 2)], 8), sleeve=tc if h(17) > .35 else None, short=int(h(18) > .6), bottom=(pk(['pants', 'pants', 'shorts', 'skirt'], 19), pc), hd=hd, shoe=(pk(['#fff', '#40465a', '#e8433f', '#ffd24a', '#6a4a36'], 20), pk(['#fff', '#22222a', OR], 21)), s=.86 + h(22) * .18, w=(44 + h(23) * 16, 50 + h(23) * 18))
# ---------------------------------------------------------------- drawing a body
TILT = .12
def sc(p): return (p[0], -p[1] + p[2] * TILT)
MUS = dict(leg=(205, 196), ank=64, spine=280, arm=(196, 176), sw=128, hw=62, head=132, neck=22, ax=.84)
@functools.lru_cache(None)
def build(name, hr=1.):
    c = CAST.get(name) or extra(name); return dict(MUS) if c.get('body') == 'muscle' else dict(rig.ZIP, head=150 * c.get('hr', 1.))
def draw(b, name, P, yaw=0., lift=0., lr=(0, 0), F=None, talk=0., blink=0., t=0., wind=0., shadow=True, sun=.34, ghost=0., over=None):
    """draws at the origin with feet on y=0; returns screen joints for props"""
    c = CAST.get(name) or extra(name); B = build(name); J = rig.bones(P, B, yaw, lift, lr); S = {k: sc(v) for k, v in J.items() if isinstance(v, tuple) and len(v) == 3}; F = F or getface(c.get('face', 'calm')); cz = J['chest'][2]; mus = c.get('body') == 'muscle'
    if shadow:  # contact shadow plus a long soft cast of the skeleton across the floor
        g = lambda k: (J[k][0] + J[k][1] * sun, J[k][2] * TILT + J[k][1] * .10 + 4); A = .20 * (1 - ss(0, 700, lift)); p = skia.Path()
        for q in (('anL', 'knL', 'hip'), ('anR', 'knR', 'hip'), ('hip', 'chest', 'neck'), ('shL', 'elL', 'haL'), ('shR', 'elR', 'haR')): p.moveTo(*g(q[0])); [p.lineTo(*g(k)) for k in q[1:]]
        b.line(p, 90 if mus else 40, '#0a1030', A, mf=9); hx, hy = g('head'); b.soft(hx, hy, B['head'] * 1.02, B['head'] * .36, '#0a1030', A, 9)
        for k in 'LR': fx, fz = J['an' + k][0], J['an' + k][2]; k2 = 1 - ss(0, 260, J['an' + k][1] - B['ank']); b.soft(fx + 20, fz * TILT + 2, 105, 20, '#0a1030', .36 * k2 + .05, 9)
    skin = c.get('limb', INK); aw = 24 * c.get('arm', 1); lw = 26; bot, bc = c.get('bottom', ('bare', None)); sole = c.get('shoe', ('#fff', OR)); wr = c.get('wrist'); ang = lambda p, q: math.degrees(math.atan2(q[0] - p[0], -(q[1] - p[1])))
    def leg(s):
        h, k, a = S['hj' + s], S['kn' + s], S['an' + s]; sd = 1 if s == 'L' else -1
        if mus: muscle(b, h, k, 58, 42, .30); muscle(b, k, a, 42, 25, .34); b.e(k[0], k[1], 38, 36, INK, 0, 0)
        elif bot == 'pants': limb(b, (h, k, (lerp(k[0], a[0], .86), lerp(k[1], a[1], .86))), 50, bc, True, b.ow); limb(b, ((lerp(k[0], a[0], .9), lerp(k[1], a[1], .9)), a, a), 22, skin, False)
        else: limb(b, (h, k, a), lw, skin)
        shoe(b, a[0], a[1] + B['ank'] * (1 if not (lr[0] or lr[1]) else .6), J['fy' + s], J['fp' + s], sd, *((over or {}).get('shoe' + s) or sole), s=1.12 if mus else 1.)
    def arm(s, hand_=True):
        h, e, a = S['sh' + s], S['el' + s], S['ha' + s]; sd = 1 if s == 'L' else -1; kk = P['k' + s]; A = ang(e, a)
        if mus: muscle(b, h, e, 50, 40, .55); muscle(b, e, a, 42, 24, .45); b.e(h[0], h[1] + 4, 62, 58, INK, 0, 0); hilite(b, h[0] - 14, h[1] - 18, 34, 26)
        else:
            limb(b, (h, e, a), aw, skin)
            if c.get('sleeve'):
                if c.get('short'): limb(b, (h, (lerp(h[0], e[0], .5), lerp(h[1], e[1], .5)), (lerp(h[0], e[0], .78), lerp(h[1], e[1], .78))), 40 * max(1, c.get('arm', 1) * .8), c['sleeve'], True, b.ow)
                else: limb(b, (h, e, (lerp(e[0], a[0], .74), lerp(e[1], a[1], .74))), 42 * max(1, c.get('arm', 1) * .8), c['sleeve'], True, b.ow)
        if hand_: 
            if wr:
                x, y = lerp(e[0], a[0], .86), lerp(e[1], a[1], .86)
                with b.at(x, y, A): k = 1.4 if mus else 1.; b.r(-31 * k, -24 * k, 62 * k, 48 * k, 13, wr, None, .14); b.l([(-20 * k, 9 * k), (20 * k, 9 * k)], 3, sh(wr, -.3), .6)
            hand(b, a[0], a[1], A, kk, sd * (1 if math.cos(yaw) > 0 else -1), skin, 1.42 if mus else 1., P['o' + s])
    R = (lambda s: (J['kn' + s][2] + J['an' + s][2]) / 2); over = {**c.get('over', {}), **(over or {})}; NL = over.get('nolegs')
    if over.get('back'): over['back'](b, S, J, t)
    NL or [leg(s) for s in sorted('LR', key=R)]
    if over.get('neck'): S['head'] = (S['head'][0] + over.get('sway', 0), S['head'][1] - over['neck'])
    hide = over.get('hide', ''); arm0 = arm; arm = lambda s: None if s in hide else arm0(s)
    za = {s: (J['el' + s][2] + J['ha' + s][2]) / 2 - cz for s in 'LR'}; bk = [s for s in 'LR' if za[s] < (-10 if not mus else -40)]; fr = [s for s in sorted('LR', key=lambda s: za[s]) if s not in bk]
    if over.get('mid0'): over['mid0'](b, S, J)
    [arm(s) for s in bk]
    n_, h_ = S['neck'], S['hip']; dx, dy = n_[0] - h_[0], n_[1] - h_[1]; n = math.hypot(dx, dy) or 1; up = (dx / n, dy / n)
    hs, hd = [], c.get('hd', []); Mh = over.get('hM') or J['Qd']; r = B['head']; fy = math.atan2(Mh[2], Mh[8]); fx = math.sin(fy) * 100; cy = math.cos(fy); roll = math.degrees(math.atan2(Mh[3], Mh[4]))
    def head_(part):
        with b.at(S['head'][0], S['head'][1], over.get('hrot', 0)):
            if part == 0:
                with b.at(0, 0, -roll, r / 100.): [q[0](b, fx, cy, t) for q in hd if q[0] not in (None, 'band')]
            else:
                if c.get('band'): band(b, Mh, r, c['band'], True, True, t, wind, pre=True)
                for q in hd:
                    if q[0] == 'band': band(b, Mh, r, q[1], q[2], True, t, wind, pre=True)
                headball(b, r, c.get('skin', '#fff'), 1.)
                if c.get('band'): band(b, Mh, r, c['band'], True, True, t, wind)
                drawface(b, Mh, r, F, talk, blink, INK, t)
                for q in hd:
                    if q[0] == 'band': band(b, Mh, r, q[1], q[2], True, t, wind)
                with b.at(0, 0, -roll, r / 100.): [q[1](b, fx, cy, t) for q in hd if q[0] != 'band']
    head_(0)
    if mus: chestplate(b, S, J, up)
    else:
        cxp = (S['chest'][0], S['chest'][1]); limb(b, (h_, cxp, n_), 28, skin)
        if over.get('neck'): q = S['head']; m = ((n_[0] + q[0]) / 2 - over.get('sway', 0) * .6, (n_[1] + q[1]) / 2); pa = svg(f'M{n_[0]} {n_[1]}Q{m[0]} {m[1]} {q[0]} {q[1] + r * .8}'); b.line(pa, 30); b.line(pa, 5, '#77757f', .55)
        if bot == 'skirt' and not NL:
            L, Rk = S['knL'], S['knR']; x0, x1 = min(L[0], Rk[0]) - 46, max(L[0], Rk[0]) + 46; yb = max(L[1], Rk[1]) + 26; b.s(f'M{h_[0] - 46} {h_[1] - 30}L{h_[0] + 46} {h_[1] - 30}C{x1 - 10} {h_[1] + 60} {x1} {yb - 40} {x1} {yb}Q{(x0 + x1) / 2} {yb + 20} {x0} {yb}C{x0} {yb - 40} {x0 + 10} {h_[1] + 60} {h_[0] - 46} {h_[1] - 30}Z', bc)
        if c.get('top'): torso(b, (n_[0], n_[1] + 4), h_, c['top'], *c.get('w', (48, 54)), deco=c.get('deco'))
    if bot == 'shorts' and not NL: shorts(b, h_, up, [(S['hj' + s], S['kn' + s]) for s in sorted('LR', key=R)], bc, '#fff', *((120, 76, 56) if mus else (100, 46, 44)))
    if over.get('mid'): over['mid'](b, S, J)
    hz = J['head'][2]; late = [s for s in fr if J['ha' + s][2] > hz - 30]; [arm(s) for s in fr if s not in late]
    head_(1); [arm(s) for s in late]
    if over.get('front'): over['front'](b, S, J)
    S['yaw'] = fy; S['r'] = r; S['angL'], S['angR'] = ang(S['elL'], S['haL']), ang(S['elR'], S['haR']); return S
def hilite(b, x, y, rx, ry, a=.5): b.soft(x, y, rx * .62, ry * .62, '#9a98a8', a, 11)
def muscle(b, p, q, w0, w1, bulge):
    dx, dy = q[0] - p[0], q[1] - p[1]; n = math.hypot(dx, dy) or 1; 
    with b.at(p[0], p[1], math.degrees(math.atan2(-dx, dy))):
        k = bulge * w0; b.s(f'M{-w0} 0C{-w0 - k} {n * .28} {-w1 - k * .8} {n * .55} {-w1} {n}Q0 {n + w1 * .9} {w1} {n}C{w1 + k * .8} {n * .55} {w0 + k} {n * .28} {w0} 0Q0 {-w0 * .9} {-w0} 0Z', INK, 0, 0); hilite(b, -w0 * .35, n * .38, w0 * .5, n * .30, .42)
def chestplate(b, S, J, up):
    n, h, L, R = S['neck'], S['hip'], S['shL'], S['shR']; cx = lerp(n[0], h[0], .35); 
    if L[0] < R[0]: L, R = R, L
    wl, wr = L[0], R[0]; b.s(f'M{wr - 30} {R[1] - 24}Q{n[0]} {n[1] - 78} {wl + 30} {L[1] - 24}C{wl + 34} {L[1] + 90} {h[0] + 92} {h[1] - 110} {h[0] + 74} {h[1] + 8}L{h[0] - 74} {h[1] + 8}C{h[0] - 92} {h[1] - 110} {wr - 34} {R[1] + 90} {wr - 30} {R[1] - 24}Z', INK, 0, 0)
    fz = max(0, math.cos(math.atan2(J['Qc'][2], J['Qc'][8]))); sx = math.sin(math.atan2(J['Qc'][2], J['Qc'][8])) * 40
    with b.alpha(1) if False else b.at(0, 0):
        m = (n[0] + sx, lerp(n[1], h[1], .28)); w = (wl - wr) * .30
        for s in (-1, 1): b.e(m[0] + s * w * 1.0, m[1], w * .98, 66, '#25242c', 0, .22); hilite(b, m[0] + s * w - 12, m[1] - 22, w * .9, 34, .5 * max(.3, fz))
        for i in range(3):
            for s in (-1, 1): y = lerp(n[1], h[1], .55 + i * .15); b.r(m[0] + s * 33 - 29, y - 17, 58, 36, 15, '#2b2a33', 0, .25); hilite(b, m[0] + s * 33 - 6, y - 6, 20, 11, .4 * max(.3, fz))
    b.s(f'M{n[0] - 40} {n[1] - 30}Q{n[0]} {n[1] - 50} {n[0] + 40} {n[1] - 30}L{n[0] + 62} {n[1] + 16}L{n[0] - 62} {n[1] + 16}Z', INK, 0, 0)
