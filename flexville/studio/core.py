"""Drawing core: one small brush over Skia. Every shape gets the house look (soft vertical light, ink outline).
World units: Zippy is 1000 units tall, y points down, the floor is y=0 (things stand at negative y)."""
import math, os, re, functools
import skia
W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
INK = '#17161c'
OR = '#ff7d0e'
TAU = math.tau

# ---- numbers ----
def cl(x, a=0., b=1.): return a if x < a else b if x > b else x
def lerp(a, b, t): return a + (b - a) * t
def ss(a, b, x):
    t = cl((x - a) / (b - a)) if a != b else float(x >= a); return t * t * (3 - 2 * t)
def h1(n):  # stable noise 0..1
    x = math.sin(n * 127.1 + 311.7) * 43758.5453; return x - math.floor(x)
def wob(t, s=0.):  # smooth wander -1..1
    return .6 * math.sin(t * 1.3 + s * 7.1) + .4 * math.sin(t * 2.9 + s * 3.7)
def _bat(t, c=1.9): return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
EASE = dict(deu=lambda t: t, mem=lambda t: t * t * (3 - 2 * t), vao=lambda t: t ** 3, ra=lambda t: 1 - (1 - t) ** 3,
            nhanh=lambda t: 1 - (1 - t) ** 5, giat=lambda t: 16 * t ** 5 if t < .5 else 1 - (-2 * t + 2) ** 5 / 2,
            bat=_bat, giu=lambda t: 0. if t < 1 else 1.,
            bounce=lambda t: 1 - abs(math.cos(t * math.pi * 2.5)) * (1 - t) ** 2 if t < 1 else 1.)
EASE.update(lin=EASE['deu'], io=EASE['mem'], i=EASE['vao'], o=EASE['ra'], snap=EASE['nhanh'], back=EASE['bat'], hold=EASE['giu'])
def kf(t, *keys):
    """kf(t, (0,a), (1,b,'back'), ...): value at t; numbers or tuples. The ease name belongs to the arriving key."""
    if t <= keys[0][0]: return keys[0][1]
    for a, b in zip(keys, keys[1:]):
        if t < b[0]:
            u = EASE[b[2] if len(b) > 2 else 'io'](cl((t - a[0]) / (b[0] - a[0])))
            return tuple(lerp(x, y, u) for x, y in zip(a[1], b[1])) if isinstance(a[1], (tuple, list)) else lerp(a[1], b[1], u)
    return keys[-1][1]

# ---- colour ----
@functools.lru_cache(8192)
def rgb(c):
    if isinstance(c, tuple): return c if len(c) == 4 else (*c, 1.)
    c = c.lstrip('#')
    if len(c) in (3, 4): c = ''.join(x * 2 for x in c)
    v = [int(c[i:i + 2], 16) / 255 for i in range(0, len(c), 2)]
    return tuple(v) if len(v) == 4 else (*v, 1.)
@functools.lru_cache(16384)
def col(c, a=1.):
    r, g, b, q = rgb(c); return skia.Color(int(r * 255 + .5), int(g * 255 + .5), int(b * 255 + .5), int(cl(q * a) * 255 + .5))
@functools.lru_cache(8192)
def sh(c, k):
    """k>0 towards light, k<0 towards a cool dark."""
    r, g, b, a = rgb(c); T = (1, .99, .95) if k > 0 else (.07, .05, .16); k = abs(k)
    return (lerp(r, T[0], k), lerp(g, T[1], k), lerp(b, T[2], k), a)
@functools.lru_cache(4096)
def mixc(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(rgb(a), rgb(b)))

# ---- paths ----
_num = re.compile(r'[MLHVCQSTZmlhvcqstz]|-?\d*\.?\d+(?:e[-+]?\d+)?')
@functools.lru_cache(8192)
def svg(d):
    T = _num.findall(d); p = skia.Path(); i = 0; x = y = sx = sy = cx = cy = 0.; cmd = 'M'
    def n():
        nonlocal i; v = float(T[i]); i += 1; return v
    while i < len(T):
        if T[i].isalpha(): cmd = T[i]; i += 1
        r = cmd.islower(); ox, oy = (x, y) if r else (0, 0); u = cmd.upper()
        if u == 'Z': p.close(); x, y = sx, sy; continue
        if u == 'M': x, y = ox + n(), oy + n(); p.moveTo(x, y); sx, sy = x, y; cmd = 'l' if r else 'L'; cx, cy = x, y
        elif u == 'L': x, y = ox + n(), oy + n(); p.lineTo(x, y); cx, cy = x, y
        elif u == 'H': x = ox + n(); p.lineTo(x, y); cx, cy = x, y
        elif u == 'V': y = oy + n(); p.lineTo(x, y); cx, cy = x, y
        elif u == 'Q': cx, cy = ox + n(), oy + n(); x, y = ox + n(), oy + n(); p.quadTo(cx, cy, x, y)
        elif u == 'T': cx, cy = 2 * x - cx, 2 * y - cy; x, y = ox + n(), oy + n(); p.quadTo(cx, cy, x, y)
        elif u == 'C':
            a, b, cx, cy = ox + n(), oy + n(), ox + n(), oy + n(); x, y = ox + n(), oy + n(); p.cubicTo(a, b, cx, cy, x, y)
        elif u == 'S':
            a, b = 2 * x - cx, 2 * y - cy; cx, cy = ox + n(), oy + n(); x, y = ox + n(), oy + n(); p.cubicTo(a, b, cx, cy, x, y)
    return p
def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p
def smooth(pts, close=False, k=.5):
    """Catmull-Rom through points."""
    p = skia.Path(); n = len(pts); p.moveTo(*pts[0]); g = (lambda i: pts[i % n]) if close else (lambda i: pts[max(0, min(n - 1, i))])
    for i in range(n if close else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        p.cubicTo(b[0] + (c[0] - a[0]) * k / 3 * 1., b[1] + (c[1] - a[1]) * k / 3, c[0] - (d[0] - b[0]) * k / 3, c[1] - (d[1] - b[1]) * k / 3, c[0], c[1])
    if close: p.close()
    return p
def rrect(x, y, w, h, r): p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r); return p
def oval(cx, cy, rx, ry=None): p = skia.Path(); ry = rx if ry is None else ry; p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry)); return p
def union(*ps):
    r = ps[0]
    for p in ps[1:]: r = skia.Op(r, p, skia.PathOp.kUnion_PathOp) or r
    return r

# ---- type ----
@functools.lru_cache(64)
def face(name): return skia.Typeface.MakeFromFile(os.path.join(HERE, 'fonts', name + '.ttf'))
@functools.lru_cache(512)
def font(name, size): f = skia.Font(face(name), size); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
def textw(s, size, f='fredoka'): return font(f, size).measureText(s)
@functools.lru_cache(2048)
def blob(s, f, size): return skia.TextBlob.MakeFromString(s, font(f, size))
@functools.lru_cache(64)
def blur(s): return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s)

class Brush:
    """b.r rect, b.e ellipse, b.p polygon, b.s svg path, b.l line, b.a arc, b.t text. ol = outline width (None = house width, 0 = none)."""
    ow = 7.
    def __init__(s, c): s.c = c; s.al = 1.; s.flat = False
    # state
    def at(s, x=0, y=0, rot=0, sx=1, sy=None): return _At(s, x, y, rot, sx, sx if sy is None else sy)
    def alpha(s, a): return _Al(s, a)
    def clip(s, path, inv=False): return _Cl(s, path, inv)
    # raw
    def paint(s, c, a=1., w=0, cap=True, sh_=None, mf=None, bm=None):
        P = skia.Paint(AntiAlias=True, Color=col(c, a * s.al))
        if w: P.setStyle(skia.Paint.kStroke_Style); P.setStrokeWidth(w); P.setStrokeJoin(skia.Paint.kRound_Join); P.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap)
        if sh_: P.setShader(sh_)
        if mf: P.setMaskFilter(blur(mf))
        if bm: P.setBlendMode(bm)
        return P
    def f(s, path, c, ol=None, g=.16, olc=INK, a=1.):
        """filled shape"""
        ol = s.ow if ol is None else ol
        if ol: s.c.drawPath(path, s.paint(olc, a, ol * 2))
        if c is None: return
        if g and not s.flat:
            b = path.getBounds(); y0, y1 = b.top(), b.bottom()
            S = skia.GradientShader.MakeLinear([skia.Point(b.left(), y0), skia.Point(b.left() + (b.width()) * .25, y1)], [col(sh(c, g)), col(c), col(sh(c, -g * .9))], [0., .45, 1.])
            s.c.drawPath(path, s.paint('#fff' if rgb(c)[3] == 1 else c, a, sh_=S))
        else: s.c.drawPath(path, s.paint(c, a))
    def line(s, path, w, c=INK, a=1., cap=True, mf=None): s.c.drawPath(path, s.paint(c, a, w, cap, mf=mf))
    # shapes
    def r(s, x, y, w, h, r=0, c='#fff', ol=None, g=.16, a=1.): s.f(rrect(x, y, w, h, r), c, ol, g, a=a)
    def e(s, cx, cy, rx, ry=None, c='#fff', ol=None, g=.16, a=1.): s.f(oval(cx, cy, rx, ry), c, ol, g, a=a)
    def p(s, pts, c='#fff', ol=None, g=.16, a=1.):
        v = [float(q) for q in pts.replace(',', ' ').split()] if isinstance(pts, str) else None
        s.f(poly(list(zip(v[::2], v[1::2])) if v else pts), c, ol, g, a=a)
    def s(self, d, c='#fff', ol=None, g=.16, a=1.): self.f(svg(d), c, ol, g, a=a)
    def l(s, pts, w=7, c=INK, a=1., sm=False):
        if isinstance(pts, str) and pts[0] in 'Mm': s.line(svg(pts), w, c, a); return
        v = [float(q) for q in pts.replace(',', ' ').split()] if isinstance(pts, str) else None; P = list(zip(v[::2], v[1::2])) if v else pts
        s.line(smooth(P) if sm else poly(P, False), w, c, a)
    def tube(s, pts, w, c, ol=None):  # outlined thick line
        ol = s.ow if ol is None else ol; v = [float(q) for q in pts.replace(',', ' ').split()] if isinstance(pts, str) and pts[0] not in 'Mm' else None
        p = svg(pts) if isinstance(pts, str) and v is None else poly(list(zip(v[::2], v[1::2])) if v else pts, False)
        s.line(p, w + ol * 2); s.line(p, w, c); s.line(p, max(1, w * .22), sh(c, .45), .55)
    def arc(s, cx, cy, r, a0, a1, w=7, c=INK, a=1.):
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), a0, a1 - a0); s.line(p, w, c, a)
    def t(s, x, y, txt, size=60, c=INK, f='lucky', ol=0, olc='#fff', al='c', fit=0, a=1.):
        """text on its vertical middle; \\n makes lines; fit = max width"""
        L = str(txt).split('\n')
        if fit:
            m = max(textw(q, size, f) for q in L)
            if m > fit: size = round(size * fit / m, 1)
        for i, q in enumerate(L):
            w = textw(q, size, f); X = x - (w / 2 if al == 'c' else w if al == 'r' else 0); Y = y + (i - (len(L) - 1) / 2) * size * 1.02 + size * (.36 if f == 'lucky' else .34); B = blob(q, f, size)
            if B is None: continue
            if ol: s.c.drawTextBlob(B, X, Y, s.paint(olc, a, ol * 2))
            s.c.drawTextBlob(B, X, Y, s.paint(c, a))
    def soft(s, cx, cy, rx, ry, c='#000', a=.3, bl=20): s.c.drawPath(oval(cx, cy, rx, ry), s.paint(c, a, mf=bl))
    def glow(s, cx, cy, r, c='#fff', a=.8, add=True):
        S = skia.GradientShader.MakeRadial(skia.Point(cx, cy), max(r, 1), [col(c, a * s.al), col(c, a * s.al * .35), col(c, 0)], [0., .4, 1.])
        P = skia.Paint(AntiAlias=True, Shader=S)
        if add: P.setBlendMode(skia.BlendMode.kPlus if add is True else skia.BlendMode.kScreen)
        s.c.drawCircle(cx, cy, r, P)
    # little helpers used all over the props
    def bolt(s, x, y, k=1., c='#fff', ol=0): 
        with s.at(x, y, 0, k): s.s('M10 -30L-20 6L-2 6L-10 32L20 -7L3 -7Z', c, ol, 0)
    def star(s, x, y, r, c='#ffd23f', n=5, k=.45, rot=0, ol=None):
        s.f(poly([(x + math.sin(rot + i * math.pi / n) * (r if i % 2 == 0 else r * k), y - math.cos(rot + i * math.pi / n) * (r if i % 2 == 0 else r * k)) for i in range(2 * n)]), c, ol)
    def shine(s, x, y, w, h, a=.5): s.c.drawPath(oval(x, y, w, h), s.paint('#fff', a))
    def eyes(s, x, y, d=26, r=8, c=INK): [s.e(x + q * d / 2, y, r, r * 1.35, c, 0, 0) for q in (-1, 1)]; [s.e(x + q * d / 2 - r * .25, y - r * .5, r * .32, r * .32, '#fff', 0, 0) for q in (-1, 1)]
class _At:
    def __init__(s, b, x, y, r, sx, sy): s.b = b; s.v = (x, y, r, sx, sy)
    def __enter__(s): c = s.b.c; c.save(); x, y, r, sx, sy = s.v; c.translate(x, y); r and c.rotate(r); (sx != 1 or sy != 1) and c.scale(sx, sy); return s.b
    def __exit__(s, *_): s.b.c.restore()
class _Al:
    def __init__(s, b, a): s.b = b; s.a = a
    def __enter__(s): s.b.c.saveLayerAlpha(None, int(cl(s.a) * 255)); return s.b
    def __exit__(s, *_): s.b.c.restore()
class _Cl:
    def __init__(s, b, p, inv): s.b = b; s.p = p; s.i = inv
    def __enter__(s): s.b.c.save(); s.b.c.clipPath(s.p, skia.ClipOp.kDifference if s.i else skia.ClipOp.kIntersect, True); return s.b
    def __exit__(s, *_): s.b.c.restore()
