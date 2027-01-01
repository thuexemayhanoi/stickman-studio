"""Effects. Reads the wuxia text library (data/vfx-*.txt: 'emitter key=value ; emitter ...') and redraws its emitters as flat glowing cartoon art,
plus Flexville's own gag effects. Everything is a pure function of time. 1 library metre = 560 world units."""
import math, os, functools
from core import *
M = 560.
@functools.lru_cache(None)
def library():
    L = {}
    for f in ('vfx-vo-cong', 'vfx-moi-truong'):
        for ln in open(os.path.join(HERE, 'data', f + '.txt'), encoding='utf8'):
            c = [q.strip() for q in ln.split('|')]
            if len(c) > 4 and ln[0] != '#': L[c[0]] = (c[1], float(c[3]), parse(c[4]))
    return L
def parse(s):
    out = []
    for q in s.split(';'):
        w = q.split()
        if not w: continue
        o = {}
        for x in w[1:]:
            if '=' in x:
                k, v = x.split('=', 1)
                try: o[k] = float(v)
                except ValueError: o[k] = [float(z) for z in v.split(',')] if ',' in v and v[0] != '#' else v
        out.append((w[0], o))
    return tuple(out)
def fx(b, code, t, A, B=None, k=1., dur=None):
    """code = 'VC051' or raw emitter text; A start point, B target (world units, y down)"""
    name, D, E = library()[code] if code in library() else ('', dur or 1., parse(code) if isinstance(code, str) else code); D = dur or D
    if t < 0 or t > D * 1.35: return
    B = B or A
    for i, (em, o) in enumerate(E):
        t0 = o.get('luc', 0) * D; d = o.get('d', 1 - o.get('luc', 0)) * D; u = (t - t0) / max(d, 1e-3)
        if u < 0 or u > 1: continue
        at = o.get('tai', 'tu'); P, Q = {'tu': (A, B), 'den': (B, B), 'dat': ((A[0], 0), (B[0], 0)), 'datden': ((B[0], 0), (B[0], 0))}.get(at, (A, B)); f = EM.get(em)
        if f: f(b, t - t0, cl(u), P, Q, o, k * M, i * 17 + 3, d)
def _f(u): return ss(0, .12, u) * ss(1, .6, u)
def ring(b, x, y, rx, ry, w, c, a): b.c.drawPath(oval(x, y, rx, ry), b.paint(c, a * .5, w * 2.2, mf=max(1, w * .6), bm=skia.BlendMode.kPlus)); b.c.drawPath(oval(x, y, rx, ry), b.paint(sh(c, .55), a, w * .7))
def _vong(b, t, u, P, Q, o, k, s, d):
    n = int(o.get('n', 1)); R = o.get('r', 3) * k
    for i in range(n):
        q = cl(u * (1 + .35 * (n - 1)) - i * .35)
        if 0 < q < 1: r = R * (.06 + .9 * EASE['ra'](q)); flat = o.get('kieu') not in ('mat', 'cam'); ring(b, P[0], P[1], r, r * (.16 if flat else 1), 16 * (1 - q) + 3, o.get('m', '#9fe6ff'), (1 - q) * o.get('sang', 1))
SHAPE = {}
def particle(b, h, x, y, r, c, a, rot, vx=0, vy=0, tail=1.):
    if a <= .02: return
    if h == 'tia':
        v = math.hypot(vx, vy) or 1; L = r * 3.2 * tail; dx, dy = vx / v * L, vy / v * L; b.c.drawLine(x - dx, y - dy, x + dx, y + dy, b.paint(c, a * .55, r * 1.5, bm=skia.BlendMode.kPlus)); b.c.drawLine(x - dx * .7, y - dy * .7, x + dx, y + dy, b.paint(sh(c, .7), a, r * .6)); return
    if h == 'khoi': S = skia.GradientShader.MakeRadial(skia.Point(x, y), max(r, 1), [col(c, a * .75), col(c, a * .4), col(c, 0)], [0, .55, 1]); b.c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=S)); return
    with b.at(x, y, rot):
        if h in ('canh', 'la', 'long'): w = .5 if h == 'canh' else .28; b.f(svg(f'M0 {-r}C{r * w * 1.5} {-r * .4} {r * w * 1.5} {r * .5} 0 {r}C{-r * w * 1.5} {r * .5} {-r * w * 1.5} {-r * .4} 0 {-r}Z'.replace('e-', 'E')) if False else poly([(0, -r), (r * w, -r * .2), (r * w * .8, r * .6), (0, r), (-r * w * .8, r * .6), (-r * w, -r * .2)]), c, 2.5, 0, a=a)
        elif h == 'giay': b.r(-r * .6, -r * .9, r * 1.2, r * 1.8 * abs(math.cos(rot * .05)) + 2, 2, c, 2.5, 0, a)
        elif h == 'giot': b.e(0, 0, r * .8, r, c, 3, .2, a)
        elif h == 'sao': b.star(0, 0, r * 1.5, sh(c, .3), 4, .22, ol=0); b.glow(0, 0, r * 1.6, c, a * .5)
        elif h == 'chim': b.l([(-r, -r * .4 - 6 * math.sin(rot)), (0, 0), (r, -r * .4 - 6 * math.sin(rot))], 6, c, a)
        else: b.c.drawCircle(0, 0, r * 1.7, b.paint(c, a * .35, bm=skia.BlendMode.kPlus)); b.c.drawCircle(0, 0, r * .8, b.paint(sh(c, .55), a))
def _hat(b, t, u, P, Q, o, k, s, d):
    n = int(min(o.get('n', 60), 90)); kd = o.get('kieu', 'no'); h = o.get('h', 'cham'); c1, c2 = o.get('m', '#fff'), o.get('m2', o.get('m', '#fff')); v = o.get('v', 2.4); g = o.get('g', 3 if kd in ('no', 'phun') else 0); co = o.get('co', .05); life = o.get('song', 1); big = co > 2; vg = o.get('vung', [6, 3, 6]); w3 = o.get('gio', [.4, -1, .15]); dx, dy = Q[0] - P[0], Q[1] - P[1]; L = math.hypot(dx, dy) or 1; hx, hy = (dx / L, dy / L) if L > 2 else (1, 0)
    for i in range(n):
        K = [h1(s * 31 + i * 7.3 + j * 1.7) for j in range(7)]; a = K[0] * TAU; z = K[1] * 2 - 1; q = math.sqrt(1 - z * z); dl = K[2] * d * .7 if kd == 'theo' else o.get('rai', 0) * K[6] * d; T = t - dl
        if T < 0 and kd != 'vung': continue
        sg = max(.05, d * (1 - o.get('rai', 0) * .7) * life * (.55 + .45 * K[5])); A_ = ss(0, .06, T) * ss(1, .55, T / sg); vx, vy = 0, -1
        def pos(T):
            if kd == 'no': sp = v * (.35 + .9 * K[2]); e = (1 - math.exp(-2.2 * T)) / 2.2; return P[0] + math.cos(a) * q * sp * e * k, P[1] - (z * .8 + o.get('huonglen', .35)) * sp * e * k + g * T * T * .5 * k
            if kd == 'phun': sp = v * (.5 + .8 * K[2]); e = (1 - math.exp(-1.6 * T)) / 1.6; w = o.get('xoe', .35) * sp * e * K[3]; return P[0] + (hx * sp * e - hy * math.sin(a) * w) * k, P[1] + (hy * sp * e + hx * math.sin(a) * w) * k + g * T * T * .5 * k
            if kd == 'xoay': r = o.get('r', .8) * (.35 + .65 * K[1]); w = a + T * o.get('w', 5) * (.7 + .5 * K[2]); return P[0] + math.cos(w) * r * k, P[1] - (((K[1] + T * o.get('v', .5)) % 1) * o.get('cao', 2) + o.get('cao0', 0)) * k + math.sin(w) * r * .14 * k
            if kd == 'tu': e = 1 - EASE['vao'](cl(T / (d * (.55 + .45 * K[2])))); r = o.get('r', 1.6) * (.4 + .6 * K[3]) * e; w = a + (1 - e) * 3; return P[0] + math.cos(w) * r * k, P[1] - math.sin(w) * r * .9 * k
            if kd == 'len': r = o.get('r', .7) * math.sqrt(K[3]); return P[0] + (math.cos(a) * r + .08 * math.sin(T * 3 + K[4] * 9)) * k, P[1] - v * T * (.4 + .8 * K[2]) * k + math.sin(a) * r * .14 * k
            if kd == 'theo': r = o.get('r', .25) * (1 + T) * K[3]; return P[0] + dx * K[2] + math.cos(a) * r * k, P[1] + dy * K[2] - z * r * k + g * T * T * .5 * k
            if kd == 'vong': e = 1 - math.exp(-2.4 * T); r = o.get('r', 2) * e * (.75 + .3 * K[3]); return P[0] + math.cos(a) * r * k, P[1] - (.1 + K[4] * .4 + v * .2 * T * K[2]) * k + math.sin(a) * r * .15 * k
            f = lambda x, s_: ((x - math.floor(x)) - .5) * s_; sp = .7 + .6 * K[3]; return P[0] + (f(K[0] + T * w3[0] * sp / vg[0], vg[0]) + o.get('lac', .25) * math.sin(T * 1.7 + K[4] * 20)) * k * .6, P[1] - (o.get('cao0', 0) * .5 + f(K[1] + T * w3[1] * sp / vg[1], vg[1])) * k * .8
        x, y = pos(T)
        if h == 'tia': x2, y2 = pos(T + .02); vx, vy = x2 - x, y2 - y
        if kd == 'vung': e = (K[1] + t * w3[1] * (.7 + .6 * K[3]) / vg[1]) % 1; A_ = ss(0, .1, u) * ss(1, .92, u) * ss(0, .1, e) * ss(1, .9, e)
        r = co * k * (.6 + .8 * K[4]) * (1 + o.get('phinh', 0) * T) * (.35 if big else 1) * (1.3 if h != 'khoi' else 1); particle(b, h, x, y, r, mixc(c1, c2, K[5]), A_ * min(1, o.get('dam', 1) * (.9 if h != 'khoi' else .6)) * min(1, o.get('sang', 1) + .2), (K[6] * 360 + T * o.get('quay', 2) * 60), vx, vy, o.get('duoi', 8) / 8)
def _anh(b, t, u, P, Q, o, k, s, d):
    e = EASE.get(o.get('e', 'ra'), EASE['ra'])(u); m = 0 if o.get('yen') else e; x = lerp(P[0], Q[0], m); y = lerp(P[1], Q[1], m) - (o.get('y', 0) + o.get('len', 0) * e) * k; r = o.get('r', 1.6) * k * lerp(o.get('s0', .35), o.get('s1', 1.15), ss(0, .45, u)) * .5; c = o.get('m', '#ffd890'); a = _f(u); h = o.get('hinh', 'nhat'); b.glow(x, y, r * 1.5, c, .5 * a)
    with b.alpha(a) if a < .99 else b.at(0, 0):
        with b.at(x, y, math.degrees(o.get('xoay', 0) * t), r / 60): GLYPH.get(h, GLYPH['nhat'])(b, sh(c, .25), o.get('m2', '#fff'))
def _star(b, c, c2): b.star(0, 0, 56, c, 8, .62, ol=3); b.star(0, 0, 30, c2, 8, .7, ol=0)
GLYPH = dict(nhat=_star, quyen=lambda b, c, c2: (b.e(0, 8, 38, 32, c, 3), [b.e(-26 + i * 17, -18, 10, 16, c, 3) for i in range(4)], b.e(-18, 22, 24, 10, sh(c, -.1), 3)), chuong=lambda b, c, c2: (b.e(0, 26, 30, 34, c, 3), [b.l([(x * .8, 4), (x * 1.3, -h)], 15, c) for x, h in ((-22, 34), (-8, 44), (8, 42), (22, 32))], b.l([(-24, 24), (-48, 2)], 14, c)),
    thaicuc=lambda b, c, c2: (b.e(0, 0, 54, 54, '#fff', 3), b.s('M0 -54C72 -54 72 54 0 54C-28 54 -28 0 0 0C28 0 28 -54 0 -54Z', c, 0), b.e(0, -27, 8, 8, '#fff', 0), b.e(0, 27, 8, 8, c, 0)), hoamai=lambda b, c, c2: [b.e(math.cos(i * 1.257) * 28, math.sin(i * 1.257) * 28, 22, 22, c, 3) for i in range(5)] + [b.e(0, 0, 14, 14, c2, 0)], tuyet=lambda b, c, c2: [b.l([(0, 0), (math.cos(i * 1.047) * 54, math.sin(i * 1.047) * 54)], 7, c) for i in range(6)], mat=lambda b, c, c2: (b.s('M-54 0Q0 -44 54 0Q0 44 -54 0Z', c, 3), b.e(0, 0, 18, 18, INK, 0)),
    buom=lambda b, c, c2: ([b.e(s * 26, y, 24, r, c, 3) for s in (-1, 1) for y, r in ((-14, 20), (18, 14))], b.l([(0, -18), (0, 26)], 7)), batquai=lambda b, c, c2: [b.c.drawPath(poly([(math.cos(a * .785 + .39) * r, math.sin(a * .785 + .39) * r) for a in range(8)]), b.paint(c, 1, 5)) for r in (54, 38, 20)], lon=lambda b, c, c2: [b.l([(math.cos(j * .25 + i * 1.57) * (5 + j * 2), math.sin(j * .25 + i * 1.57) * (5 + j * 2)) for j in range(26)], 7, c) for i in range(4)],
    sen=lambda b, c, c2: [b.at(0, 28, a).__enter__() and b.s('M0 0Q-15 -34 0 -60Q15 -34 0 0Z', c, 3) or b.c.restore() for a in (-70, 70, -46, 46, -22, 22, 0)], nutdat=lambda b, c, c2: [b.l([(0, 0), (math.cos(i) * 26, math.sin(i) * 9), (math.cos(i + .3) * 56, math.sin(i + .3) * 19)], 5, '#2a2430') for i in range(7)], vetchem=lambda b, c, c2: b.s('M-60 3Q0 -7 60 0Q0 8 -60 3Z', c, 0))
def _khi(b, t, u, P, Q, o, k, s, d):
    x, y = lerp(P[0], Q[0], EASE['mem'](u)), lerp(P[1], Q[1], EASE['mem'](u)); r = o.get('r', 1.2) * k * .6 * (.6 + .5 * u); sg = 1 if Q[0] >= P[0] else -1; c = o.get('m', '#7fd8ff'); p = svg(f'M0 {-r}Q{r * 1.1 * sg:.1f} 0 0 {r:.1f}Q{r * .45 * sg:.1f} 0 0 {-r:.1f}Z'); b.c.save(); b.c.translate(x, y); b.c.rotate(o.get('ngh', 90) - 90); b.c.drawPath(p, b.paint(c, _f(u) * .6, 26, mf=9, bm=skia.BlendMode.kPlus)); b.c.drawPath(p, b.paint(sh(c, .5), _f(u))); b.c.restore()
def _chum(b, t, u, P, Q, o, k, s, d): w = o.get('r', .05) * k * (1 - u) * 1.6; c = o.get('m', '#e8fbff'); e = cl(u * 5); q = (lerp(P[0], Q[0], e), lerp(P[1], Q[1], e)); b.c.drawLine(*P, *q, b.paint(c, .6, w * 3.4, mf=10, bm=skia.BlendMode.kPlus)); b.c.drawLine(*P, *q, b.paint('#fff', 1, w))
def zap(b, P, Q, seed, c='#bfe0ff', w=9, lac=.14, a=1.):
    L = math.hypot(Q[0] - P[0], Q[1] - P[1]) or 1; n = max(4, int(L / 70)); nx, ny = -(Q[1] - P[1]) / L, (Q[0] - P[0]) / L; T = [(lerp(P[0], Q[0], i / n) + nx * (h1(seed + i) - .5) * L * lac * 2 * (0 < i < n), lerp(P[1], Q[1], i / n) + ny * (h1(seed + i) - .5) * L * lac * 2 * (0 < i < n)) for i in range(n + 1)]; p = poly(T, False); b.c.drawPath(p, b.paint(c, a * .6, w * 3, mf=8, bm=skia.BlendMode.kPlus)); b.c.drawPath(p, b.paint(c, a, w)); b.c.drawPath(p, b.paint('#fff', a, w * .45))
def _set(b, t, u, P, Q, o, k, s, d): [zap(b, (P[0], P[1] - o.get('cao0', 0) * k * .3), Q if Q != P else (P[0] + (h1(s + i) - .5) * k, P[1]), s * 9 + i * 13 + int(t * 18), o.get('m', '#d8b8ff'), 9, o.get('lac', .12), 1 - u) for i in range(int(o.get('n', 2)))]
def _hao(b, t, u, P, Q, o, k, s, d):
    c, c2 = o.get('m', '#5ad0ff'), o.get('m2', '#fff'); a = ss(0, .15, u) * ss(1, .8, u); hh = o.get('h', 2.6) * k * .72
    for j, (cc, q, al) in enumerate(((c, 1., .38), (c, .74, .45), (c2, .46, .5))):
        pts = [(P[0] - k * .5 * q, 20)]; n = 9
        for i in range(n): x = lerp(-.56, .56, i / (n - 1)) * k * q; y = hh * q * (1 - (abs(i - (n - 1) / 2) / n * 1.7) ** 2) * (.72 + .3 * math.sin(t * o.get('v', 2) * 4 + i * 2.1 + j) + .2 * (i % 2)); pts.append((P[0] + x, -y))
        pts.append((P[0] + k * .5 * q, 20)); b.c.drawPath(smooth(pts, True), b.paint(cc, al * a, mf=12, bm=skia.BlendMode.kScreen))
def _cot(b, t, u, P, Q, o, k, s, d): r = o.get('r', .8) * k * .6; c = o.get('m', '#ffe6a0'); a = _f(u); [b.c.drawRect(skia.Rect.MakeLTRB(P[0] - r * q, -3000, P[0] + r * q, 10), b.paint(cc, a * al, mf=16, bm=skia.BlendMode.kPlus)) for q, al, cc in ((1, .35, c), (.6, .4, c), (.25, .6, '#fff'))]
def _khien(b, t, u, P, Q, o, k, s, d): r = o.get('r', 1.25) * k * .75; c = o.get('m', '#8fe0ff'); a = _f(u); y = -o.get('cao', .9) * k; S = skia.GradientShader.MakeRadial(skia.Point(P[0], y), r, [col(c, 0), col(c, .12 * a), col(c, .6 * a)], [0, .7, 1]); b.c.drawCircle(P[0], y, r, skia.Paint(AntiAlias=True, Shader=S)); ring(b, P[0], y, r, r, 9, c, a); b.arc(P[0], y, r * .86, 200, 250, 12, '#fff', .7 * a)
DEB = dict(go='#b5793f', da='#9a96a0', gom='#d9a070', ngoi='#c8623a', bang='#d8f4ff', tre='#8fc25a')
def _manh(b, t, u, P, Q, o, k, s, d):
    for i in range(int(min(o.get('n', 20), 40))): K = [h1(s + i * 3.1 + j) for j in range(5)]; vx = (K[0] - .5) * 2 * o.get('v', 3) * k * .5; vy = -(o.get('len', 2.6) * (.4 + K[1])) * k * .5; x = P[0] + vx * t; y = min(0, P[1] + vy * t + 2.4 * k * t * t); r = o.get('co', .2) * k * (.2 + .25 * K[2]); b.c.save(); b.c.translate(x, y); b.c.rotate(t * 500 * (K[3] - .5)); b.p([(-r, -r * .5), (r * .6, -r), (r, r * .5), (-r * .4, r * .8)], o.get('m', DEB.get(o.get('loai'), '#9a96a0')), 4, .1, 1 - ss(.7, 1, u)); b.c.restore()
def _rong(b, t, u, P, Q, o, k, s, d):
    c, c2 = o.get('m', '#4ae0b8'), o.get('m2', '#fff'); R = o.get('r', .7) * k * .6; w = o.get('to', .15) * k; n = 34; dx, dy = Q[0] - P[0], Q[1] - P[1]; T = []
    for i in range(n): q = cl(u * 1.5 - i / n * .5); a = q * o.get('vong', 1.5) * TAU; T.append((P[0] + dx * q + math.cos(a) * R * .35, P[1] + dy * q + math.sin(a) * R - o.get('cao0', 0) * k * q * (abs(dx) < 2)))
    a = _f(u)
    for i in range(n - 1): ww = w * (1 - i / n) + 3; b.c.drawLine(*T[i], *T[i + 1], b.paint(c, a * .5, ww * 1.9, bm=skia.BlendMode.kPlus)); 
    for i in range(n - 1): ww = w * (1 - i / n) + 3; b.c.drawLine(*T[i], *T[i + 1], b.paint(mixc(c, c2, .4), a, ww))
def _loc(b, t, u, P, Q, o, k, s, d): r = o.get('r', 1.3) * k * .6; hh = o.get('h', 2.7) * k * .7; c = o.get('m', '#e0ece8'); a = _f(u); [b.c.drawPath(_arcp(P[0] + math.sin(t * 5 + i) * 14, -hh * i / 9, r * (.35 + .65 * i / 9), t * 500 + i * 60), b.paint(sh(c, .3), a * .85, 9)) for i in range(10)]
def _arcp(x, y, r, a0): p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r * .2, x + r, y + r * .2), a0, 230); return p
def _cau(b, t, u, P, Q, o, k, s, d): e = 0 if o.get('yen') else u; x, y = lerp(P[0], Q[0], e), lerp(P[1], Q[1], e); r = o.get('r', .2) * k * ss(0, max(.05, o.get('cho', .2)), u) * (1 + .08 * math.sin(t * 30)); c = o.get('m', '#bff2ff'); b.glow(x, y, r * 3.2, c, .7); b.e(x, y, r, r, sh(c, .5), 0, 0)
def _gai(b, t, u, P, Q, o, k, s, d): n = int(o.get('n', 14)); r = o.get('r', 1.2) * k * .7; g = EASE['ra'](cl(u * 4)) * (1 - ss(.8, 1, u)); [b.p([(P[0] + x - 20, 6), (P[0] + x + 20, 6), (P[0] + x * 1.12, -o.get('co', .6) * k * (.5 + .6 * h1(i + s)) * g)], '#d8f6ff', 5) for i, x in enumerate([lerp(-r, r, j / max(1, n - 1)) for j in range(n)])]
def _tuong(b, t, u, P, Q, o, k, s, d): _hao(b, t, u, P, Q, dict(o, h=o.get('h', 3)), k * 1.6, s, d)
def _kiem(b, t, u, P, Q, o, k, s, d): _hat(b, t, u, P, Q, dict(o, h='tia', kieu='phun', v=5, co=.07, n=o.get('n', 9), g=0), k, s, d)
EM = dict(vong=_vong, hat=_hat, anh=_anh, dat=lambda b, t, u, P, Q, o, k, s, d: _anh(b, t, u, P, P, dict(o, yen=1, xoay=0), k, s, d), khi=_khi, chum=_chum, set=_set, hao=_hao, cot=_cot, khien=_khien, manh=_manh, rong=_rong, loc=_loc, cau=_cau, gai=_gai, tuong=_tuong, kiem=_kiem)
# ---------------------------------------------------------------- Flexville's own gags
def poof(b, t, x, y, r=170, c='#fff', n=9, dur=.7):
    u = t / dur
    if not 0 <= u <= 1: return
    for i in range(n): a = i / n * TAU + h1(i) * .8; d = r * EASE['ra'](u) * (.7 + .5 * h1(i + 3)); q = r * .46 * (1 - u) * (.7 + .6 * h1(i + 7)); q > 3 and b.e(x + math.cos(a) * d, y + math.sin(a) * d * .8, q, q * .92, c, 6, .08)
def bang(b, t, x, y, r, txt='', c='#ffd23f', c2='#fff', tc='#e8433f', dur=.8, rot=-8):
    """comic impact star, optionally with a word"""
    u = t / dur
    if not 0 <= u <= 1: return
    k = EASE['back'](cl(u * 4.5)) * (1 - ss(.82, 1, u))
    if k <= .01: return
    with b.at(x, y, rot + 5 * math.sin(t * 30) * (1 - u), k): b.star(0, 0, r, c, 13, .70, ol=9); b.star(0, 0, r * .78, c2, 13, .74, rot=.2, ol=0); txt and b.t(0, 0, txt, r * .62, tc, 'lucky', 9, INK, fit=r * 1.35); 
def ray(b, x, y, t, n=16, r=2400, c='#fff', a=.22, sp=10):
    for i in range(n): q = i / n * TAU + math.radians(t * sp); w = TAU / n * .25; b.c.drawPath(poly([(x, y), (x + math.cos(q - w) * r, y + math.sin(q - w) * r), (x + math.cos(q + w) * r, y + math.sin(q + w) * r)]), b.paint(c, a))
def speed(b, cx, cy, t, r0=520, r1=1500, n=46, c='#fff', a=.8):
    for i in range(n): q = h1(i * 3 + int(t * 15)) * TAU; r = r0 * (1 + .5 * h1(i + int(t * 15) * 7)); w = 5 + 11 * h1(i * 5); b.c.drawPath(poly([(cx + math.cos(q) * r, cy + math.sin(q) * r), (cx + math.cos(q - w / 900) * r1, cy + math.sin(q - w / 900) * r1), (cx + math.cos(q + w / 900) * r1, cy + math.sin(q + w / 900) * r1)]), b.paint(c, a))
def confetti(b, t, x, y, n=70, k=1.):
    if t < 0: return
    for i in range(n): K = [h1(i * 7.7 + j) for j in range(5)]; vx = (K[0] - .5) * 1700 * k; vy = -(700 + K[1] * 1300) * k; e = (1 - math.exp(-1.5 * t)) / 1.5; X = x + vx * e + math.sin(t * 4 + i) * 20; Y = y + vy * e + 620 * t * t; b.c.save(); b.c.translate(X, Y); b.c.rotate(t * 400 * (K[2] - .5) + i * 40); b.r(-11, -7 * abs(math.cos(t * 7 + i)) - 1, 22, 14 * abs(math.cos(t * 7 + i)) + 2, 2, ['#ff5d7a', '#ffd23f', '#54d07a', '#4aa8ff', '#b28bff', OR][i % 6], 2, 0); b.c.restore()
def twinkle(b, t, x, y, r=40, c='#fff', dur=.6):
    u = t / dur
    if 0 <= u <= 1: q = math.sin(math.pi * u) * r; q > 1 and (b.glow(x, y, q * 2.2, c, .6), b.star(x, y, q, '#fff', 4, .18, rot=u * .8, ol=0))
def mark(b, t, x, y, txt='!', size=150, c='#ffd23f', dur=1.2, rot=8):
    if 0 <= t <= dur: k = EASE['back'](cl(t * 7)) * (1 - ss(dur - .15, dur, t)); k > .02 and b.at(x, y - 20 * math.sin(t * 9) * math.exp(-3 * t), rot, k).__enter__() and (b.t(0, 0, txt, size, c, 'lucky', 12, INK), b.c.restore())
def dust(b, t, x, y=0, k=1., c='#fff', dur=.5):
    u = t / dur
    if 0 <= u <= 1: [b.c.drawCircle(x + s * (30 + 90 * EASE['ra'](u) * (.6 + .5 * h1(i))) * k, y - 14 * k * i * u, 24 * k * (1 - u) * (1 - .16 * i), b.paint(c, .75 * (1 - u))) for i in range(4) for s in (-1, 1)]
