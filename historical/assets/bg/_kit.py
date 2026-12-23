"""Hàm vẽ dùng chung cho bối cảnh và đạo cụ: chất liệu, phối cảnh một điểm tụ, cây, mái, tường, ánh sáng.

Quy ước: mọi hàm nhận `g` (Pen), vẽ không viền mực, màu gốc trung tính; `key` là khóa ngẫu nhiên cố định.
Vân bề mặt lấy từ ảnh nhiễu tuần hoàn dựng một lần bằng numpy nên rẻ khi dựng lớp tĩnh.
"""
import math
from functools import lru_cache

import numpy as np
import skia

from ...core.draw import clamp, color, lerp, line_path, mix, rgb, shade, smooth_path

LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


# ================================================================ đường nét, mảng tô
def R(x, y, w, h, r=0.):
    p = skia.Path()
    p.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    return p


def L(pts, closed=True):
    return line_path(pts, closed)


def S(pts, closed=True):
    return smooth_path(pts, closed)


def O(x, y, rx, ry, rot=0.):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry))
    if rot:
        p.transform(skia.Matrix().setRotate(rot, x, y))
    return p


def cut(a, *holes):
    """Khoét lỗ (cửa sổ, cửa ra vào) để lớp sau lộ ra."""
    for h in holes:
        a = skia.Op(a, h, skia.PathOp.kDifference_PathOp)
    return a


def fill(g, path, colors, p0=None, p1=None, stops=None, a=1., mode=None, blur=0.):
    """Tô chuyển sắc theo phương p0→p1 (mặc định từ trên xuống theo khung bao). Mỗi màu là c hoặc (c, độ đậm)."""
    if isinstance(path, (list, tuple)):
        path = L(path)
    b = path.getBounds()
    p0 = p0 or (b.left(), b.top())
    p1 = p1 or (b.left(), b.bottom())
    if isinstance(colors, str) or isinstance(colors[0], (int, float)):
        colors = [colors, colors]
    cs = [color(g.shift(c[0]), a * c[1]) if not isinstance(c, str) and len(c) == 2 else color(g.shift(c), a) for c in colors]
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([p0, p1], cs, stops), AntiAlias=True, Dither=True)
    if mode:
        p.setBlendMode(getattr(skia.BlendMode, 'k' + mode))
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    g.c.drawPath(path, p)


def soft(g, path, c='#120e14', a=.35, blur=14., mode=None):
    """Bóng mềm hoặc vệt sáng mềm."""
    if isinstance(path, (list, tuple)):
        path = L(path)
    g.c.drawPath(path, g.paint(c, a, blur, mode))


def contact(g, x, y, rx, ry=None, a=.4, c='#140f12'):
    soft(g, O(x, y, rx, ry or max(4, rx * .10)), c, a, max(3., (ry or rx * .10) * .7))


# ================================================================ vân bề mặt
@lru_cache(maxsize=None)
def _noise(kind):
    n = 512
    rng = np.random.default_rng(dict(dat=7, go=11, min=13, may=17, xuoc=19)[kind])
    f = np.fft.fftfreq(n) * n
    fx, fy = np.meshgrid(f, f)
    if kind == 'dat':           # đất, vữa: loang nhiều cỡ
        amp = 1 / (np.hypot(fx, fy) + 3) ** 1.15
    elif kind == 'go':          # thớ gỗ chạy dọc trục y
        amp = 1 / (np.hypot(fx * .55, fy * 9) + 5) ** 1.05
    elif kind == 'min':         # sạn mịn
        amp = 1 / (np.hypot(fx, fy) + 60) ** .4
    elif kind == 'xuoc':        # vết cọ, vết nước chảy dọc
        amp = 1 / (np.hypot(fx * .8, fy * 4) + 2) ** 1.3
    else:                       # mây
        amp = 1 / (np.hypot(fx, fy * 1.8) + 1) ** 1.9
    amp[0, 0] = 0
    z = np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((n, n))) * amp))
    z = np.clip(z / z.std() * 44 + 128, 0, 255).astype(np.uint8)
    rgba = np.dstack([z, z, z, np.full_like(z, 255)])
    return skia.Image.fromarray(rgba.copy(), colorType=skia.kRGBA_8888_ColorType)


def tex(g, path, kind='dat', scale=1., a=.4, mode='Overlay', rot=0., sx=1., off=(0, 0)):
    """Phủ vân lên vùng đã tô. scale: phóng ô vân 512 px."""
    if isinstance(path, (list, tuple)):
        path = L(path)
    m = skia.Matrix()
    m.preTranslate(*off)
    if rot:
        m.preRotate(rot)
    m.preScale(scale * sx, scale)
    p = skia.Paint(AntiAlias=True, Shader=_noise(kind).makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, LIN, m), Alphaf=a)
    p.setBlendMode(getattr(skia.BlendMode, 'k' + mode))
    g.c.drawPath(path, p)


def smoke_tex(g, path, c, a=.4, scale=2., off=(0, 0), sx=1.6):
    """Mảng mây/sương loang: nhiễu mây làm độ trong của màu c."""
    if isinstance(path, (list, tuple)):
        path = L(path)
    m = skia.Matrix()
    m.preTranslate(*off)
    m.preScale(scale * sx, scale)
    r, q, b = (v / 255 for v in rgb(g.shift(c)))
    p = skia.Paint(AntiAlias=True, Shader=_noise('may').makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, LIN, m))
    p.setColorFilter(skia.ColorFilters.Matrix([0, 0, 0, 0, r, 0, 0, 0, 0, q, 0, 0, 0, 0, b, 2.2 * a, 0, 0, 0, -.72 * a]))
    g.c.drawPath(path, p)


# ================================================================ phối cảnh một điểm tụ
class Persp:
    """Phối cảnh một điểm tụ: P(X, Y, s) → màn hình. X lệch ngang so với điểm tụ, Y cao so với sàn, đo ở mặt phẳng s=1."""

    def __init__(self, vx=960., vy=500., fy=900.):
        self.vx, self.vy, self.fy = vx, vy, fy

    def __call__(self, X, Y, s):
        return self.vx + X * s, self.vy + (self.fy - self.vy - Y) * s

    def quad(self, X0, X1, Y0, Y1, s0, s1):
        """Mặt bên (X0==X1) hay mặt nằm (Y0==Y1) giữa hai độ sâu s0, s1."""
        if X0 == X1:
            return [self(X0, Y0, s0), self(X0, Y1, s0), self(X0, Y1, s1), self(X0, Y0, s1)]
        return [self(X0, Y0, s0), self(X1, Y0, s0), self(X1, Y1, s1), self(X0, Y1, s1)]

    def front(self, X0, X1, Y0, Y1, s):
        return [self(X0, Y0, s), self(X1, Y0, s), self(X1, Y1, s), self(X0, Y1, s)]

    def depth(self, s0, s1, n):
        """n+1 độ sâu cách đều trong không gian thật giữa s0 (xa) và s1 (gần)."""
        z0, z1 = 1 / s0, 1 / s1
        return [1 / lerp(z0, z1, i / n) for i in range(n + 1)]


# ================================================================ gỗ
def planks_v(g, x0, x1, y0, y1, w, c, key='ván', gap=.55, k=.10, nails=True, path=None):
    """Vách ván đứng: từng tấm lệch tông, khe tối, thớ, mắt gỗ, đinh."""
    rnd = g.rng(key)
    g.c.save()
    g.c.clipPath(path or R(x0, y0, x1 - x0, y1 - y0), skia.ClipOp.kIntersect, True)
    x = x0
    while x < x1:
        ww = w * rnd.uniform(.86, 1.14)
        base = shade(c, rnd.uniform(-k, k * .8))
        g.c.drawRect(skia.Rect.MakeXYWH(x, y0, ww + 1, y1 - y0), g.paint(base))
        for _ in range(3):
            gx = x + rnd.uniform(.12, .88) * ww
            g.curve([(gx, y0), (gx + rnd.uniform(-4, 4), lerp(y0, y1, .35)), (gx + rnd.uniform(-5, 5), lerp(y0, y1, .7)), (gx, y1)], rnd.uniform(1, 2.2), shade(base, -.28), rnd.uniform(.18, .40))
        if rnd.random() < .5:
            ky = rnd.uniform(y0, y1)
            g.ellipse(x + ww * rnd.uniform(.3, .7), ky, w * .06, w * .13, shade(base, -.42), outline=False, shade_k=0, alpha=.55)
        g.line([(x, y0), (x, y1)], max(1.6, w * .035), shade(c, -.72), gap, cap='butt')
        g.line([(x + w * .05, y0), (x + w * .05, y1)], max(1., w * .018), shade(c, .30), .28, cap='butt')
        if nails:
            for ny in (y0 + 26, lerp(y0, y1, .5), y1 - 30):
                g.ellipse(x + ww * .5, ny + rnd.uniform(-5, 5), 2., 2., shade(c, -.7), outline=False, shade_k=0, alpha=.5)
        x += ww
    r = R(x0, y0, x1 - x0, y1 - y0)
    tex(g, r, 'go', 1.1, .20, 'Overlay')
    tex(g, r, 'dat', 1.9, .22, 'SoftLight')
    g.c.restore()


def planks_h(g, x0, x1, y0, y1, w, c, key='ván ngang', gap=.6, k=.09, path=None):
    """Vách ván ngang chồng mí: mép dưới mỗi tấm hắt bóng."""
    rnd = g.rng(key)
    g.c.save()
    g.c.clipPath(path or R(x0, y0, x1 - x0, y1 - y0), skia.ClipOp.kIntersect, True)
    y = y0
    while y < y1:
        base = shade(c, rnd.uniform(-k, k))
        g.c.drawRect(skia.Rect.MakeXYWH(x0, y, x1 - x0, w + 1), g.paint(base))
        fill(g, R(x0, y, x1 - x0, w), [(shade(c, .35), .30), (shade(c, .2), 0.), (shade(c, -.6), .34)], stops=[0, .3, 1])
        x = x0 + rnd.uniform(0, 400)
        while x < x1:
            g.line([(x, y), (x, y + w)], 1.8, shade(c, -.7), .45, cap='butt')
            x += rnd.uniform(380, 760)
        g.line([(x0, y + w), (x1, y + w)], max(1.8, w * .06), shade(c, -.75), gap, cap='butt')
        y += w
    r = R(x0, y0, x1 - x0, y1 - y0)
    tex(g, r, 'go', 1.2, .19, 'Overlay', rot=90)
    tex(g, r, 'dat', 2., .22, 'SoftLight')
    g.c.restore()


def timber(g, pts, w0, w1=None, c='#6b5038', hi=.22, lo=-.45, grain=.35):
    """Cột, xà, thanh gỗ thẳng giữa hai điểm: sáng một mép, tối mép kia."""
    (xa, ya), (xb, yb) = pts
    w1 = w0 if w1 is None else w1
    d = math.hypot(xb - xa, yb - ya) or 1
    nx, ny = -(yb - ya) / d, (xb - xa) / d
    if nx * g.light.dx + ny * g.light.dy < 0:
        nx, ny = -nx, -ny
    q = L([(xa + nx * w0 / 2, ya + ny * w0 / 2), (xb + nx * w1 / 2, yb + ny * w1 / 2), (xb - nx * w1 / 2, yb - ny * w1 / 2), (xa - nx * w0 / 2, ya - ny * w0 / 2)])
    w = max(w0, w1)
    mx, my = (xa + xb) / 2, (ya + yb) / 2
    fill(g, q, [shade(c, hi), c, shade(c, lo * .45), shade(c, lo)], (mx + nx * w / 2, my + ny * w / 2), (mx - nx * w / 2, my - ny * w / 2), [0, .3, .68, 1])
    if grain:
        tex(g, q, 'go', .9, grain, 'Overlay', rot=math.degrees(math.atan2(yb - ya, xb - xa)) - 90)
    return q


def post(g, x, y0, y1, w, c='#6b5038', round_=False, base=None, **k):
    """Cột đứng; round_ là cột tròn sáng giữa, base là màu đá kê chân."""
    if round_:
        q = R(x - w / 2, y0, w, y1 - y0)
        fill(g, q, [shade(c, -.40), shade(c, .16), c, shade(c, -.55)], (x - w / 2, 0), (x + w / 2, 0), [0, .32, .55, 1])
        tex(g, q, 'go', 1., .34, 'Overlay')
    else:
        timber(g, [(x, y0), (x, y1)], w, c=c, **k)
    if base:
        q = S([(x - w * .85, y1 + w * .10), (x - w * .72, y1 - w * .28), (x + w * .72, y1 - w * .28), (x + w * .85, y1 + w * .10), (x, y1 + w * .22)])
        fill(g, q, [shade(base, .14), shade(base, -.35)])


def floor_planks(g, y0, y1, vx, vy, c, step=120, fy=900., key='sàn', across=True, x0=-500, x1=2420):
    """Sàn ván chạy về điểm tụ, tông từng tấm lệch nhau."""
    rnd = g.rng(key)
    base = R(x0, y0, x1 - x0, y1 - y0)
    fill(g, base, [shade(c, -.30), c, shade(c, .04)], stops=[0, .38, 1])
    g.c.save()
    g.c.clipPath(base)

    def px(X, y):
        return vx + X * (y - vy) / (fy - vy)
    n = int(max(abs(px(0, y0) - x0), x1 - x0) / step / max(.12, (y0 - vy) / (fy - vy))) + 2
    n = min(n, 90)
    for i in range(-n, n):
        a, b = i * step, (i + 1) * step
        q = L([(px(a, y0), y0), (px(b, y0), y0), (px(b, y1), y1), (px(a, y1), y1)])
        t = rnd.uniform(-.16, .14)
        g.c.drawPath(q, g.paint(shade(c, t), .55))
        g.line([(px(a, y0), y0), (px(a, y1), y1)], 2.4, shade(c, -.8), .42, cap='butt')
        if across:
            y = y0 + (y1 - y0) * rnd.uniform(.1, .95) ** 1.6
            g.line([(px(a, y), y), (px(b, y), y)], 2.4, shade(c, -.8), .5, cap='butt')
    g.c.restore()
    tex(g, base, 'dat', 2.2, .30, 'SoftLight', sx=2.)
    tex(g, base, 'min', 1.2, .12, 'Overlay')


# ================================================================ đất, đá, gạch, mái
def ground(g, y0, c, key='nền', y1=1390, x0=-500, x1=2420, pebbles=90, a=.26, top=None):
    """Nền đất: chuyển sắc, vân, sỏi to dần về gần."""
    base = R(x0, y0, x1 - x0, y1 - y0)
    fill(g, base, [top or shade(c, .10), c, shade(c, -.18)], stops=[0, .4, 1])
    tex(g, base, 'dat', 1.8, a, 'Overlay', sx=2.6)
    tex(g, base, 'min', 1.3, .09, 'Overlay', sx=1.8)
    rnd = g.rng(key)
    for _ in range(pebbles):
        v = rnd.random() ** .7
        y = lerp(y0 + 6, y1, v)
        s = lerp(2., 9., v) * rnd.uniform(.6, 1.3)
        x = rnd.uniform(x0, x1)
        q = shade(c, rnd.uniform(-.35, .22))
        g.ellipse(x + s * .4, y + s * .3, s * 1.2, s * .42, shade(c, -.6), outline=False, shade_k=0, alpha=.35)
        g.ellipse(x, y, s, s * .5, q, outline=False, shade_k=0, alpha=.8)
    return base


def rammed(g, path, c='#a88e68', key='đất nện', lift=26, a=1.):
    """Tường đất nện: lớp nện ngang, lỗ giàn giáo, chân tường mòn."""
    if isinstance(path, (list, tuple)):
        path = L(path)
    b = path.getBounds()
    rnd = g.rng(key)
    fill(g, path, [shade(c, .12), c, shade(c, -.20)], stops=[0, .45, 1], a=a)
    g.c.save()
    g.c.clipPath(path, skia.ClipOp.kIntersect, True)
    y = b.top()
    while y < b.bottom():
        h = lift * rnd.uniform(.8, 1.25)
        g.c.drawRect(skia.Rect.MakeXYWH(b.left(), y, b.width(), h), g.paint(shade(c, rnd.uniform(-.22, .16)), .34 * a))
        x, pts = b.left() - 20, []
        while x < b.right() + 60:
            pts.append((x, y + rnd.uniform(-2.2, 2.2)))
            x += 90
        g.curve(pts, 2., shade(c, -.6), .34 * a)
        g.curve([(q[0], q[1] + 3) for q in pts], 1.4, shade(c, .4), .22 * a)
        y += h
    for _ in range(int(b.width() * b.height() / 52000)):
        x, y = rnd.uniform(b.left(), b.right()), rnd.uniform(b.top(), b.bottom())
        g.ellipse(x, y, 5, 5, shade(c, -.75), outline=False, shade_k=0, alpha=.6 * a)
    for _ in range(int(b.width() / 260)):       # vết nứt
        x, y = rnd.uniform(b.left(), b.right()), rnd.uniform(b.top(), lerp(b.top(), b.bottom(), .6))
        pts = [(x, y)]
        for _ in range(4):
            pts.append((pts[-1][0] + rnd.uniform(-16, 16), pts[-1][1] + rnd.uniform(18, 44)))
        g.line(pts, 1.8, shade(c, -.7), .4 * a)
    g.c.restore()
    tex(g, path, 'dat', 1.5, .27 * a, 'Overlay', sx=1.6)
    tex(g, path, 'min', 1.1, .10 * a, 'Overlay')


def bricks(g, x0, x1, y0, y1, c, w=58, h=24, key='gạch', mortar=-.35, path=None, a=1.):
    rnd = g.rng(key)
    g.c.save()
    g.c.clipPath(path or R(x0, y0, x1 - x0, y1 - y0), skia.ClipOp.kIntersect, True)
    g.c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), g.paint(shade(c, mortar), a))
    y, row = y0, 0
    while y < y1:
        x = x0 - (w / 2 if row % 2 else 0)
        while x < x1:
            q = shade(c, rnd.uniform(-.20, .16))
            g.c.drawRect(skia.Rect.MakeXYWH(x + 1.5, y + 1.5, w - 3, h - 3), g.paint(q, a))
            x += w
        y += h
        row += 1
    r = R(x0, y0, x1 - x0, y1 - y0)
    tex(g, r, 'dat', 2.2, .22 * a, 'Overlay')
    tex(g, r, 'min', 1., .09 * a, 'Overlay')
    g.c.restore()


def rubble(g, x0, x1, y0, y1, c, size=60, key='đá', path=None, mortar=-.45):
    """Tường đá hộc: viên đá đa giác tròn góc xếp so le."""
    rnd = g.rng(key)
    r = R(x0, y0, x1 - x0, y1 - y0)
    g.c.save()
    g.c.clipPath(path or r, skia.ClipOp.kIntersect, True)
    g.c.drawPath(r, g.paint(shade(c, mortar)))
    y, row = y0, 0
    while y < y1 + size:
        h = size * rnd.uniform(.5, .82)
        x = x0 - rnd.uniform(0, size)
        while x < x1:
            w = size * rnd.uniform(.8, 1.7)
            j = size * .07
            pts = [(x + 3 + rnd.uniform(0, j), y + 3 + rnd.uniform(0, j)), (x + w * .5, y + 2 + rnd.uniform(0, j)), (x + w - 3 - rnd.uniform(0, j), y + 3 + rnd.uniform(0, j)),
                   (x + w - 2 - rnd.uniform(0, j), y + h * .55), (x + w - 4 - rnd.uniform(0, j), y + h - 3 - rnd.uniform(0, j)), (x + w * .5, y + h - 2 - rnd.uniform(0, j)), (x + 4 + rnd.uniform(0, j), y + h - 3 - rnd.uniform(0, j)), (x + 2, y + h * .5)]
            q = shade(c, rnd.uniform(-.24, .18))
            fill(g, S(pts), [shade(q, .14), q, shade(q, -.28)], (x, y), (x + w * .4, y + h), [0, .5, 1])
            x += w
        y += h
        row += 1
    tex(g, r, 'dat', 1.4, .24, 'Overlay')
    g.c.restore()


def tiles(g, quad, cols, rows, c='#6d6a64', key='ngói', caps=True):
    """Mái ngói ống: các luống ngói úp chạy dốc, đầu ngói tròn ở diềm. quad: đỉnh trái, đỉnh phải, diềm phải, diềm trái."""
    a, b, d, e = quad
    path = L(quad)
    rnd = g.rng(key)
    fill(g, path, [shade(c, .06), shade(c, -.22)])

    def pt(u, v):
        return lerp(lerp(a[0], b[0], u), lerp(e[0], d[0], u), v), lerp(lerp(a[1], b[1], u), lerp(e[1], d[1], u), v)
    g.c.save()
    g.c.clipPath(path, skia.ClipOp.kIntersect, True)
    for i in range(cols):
        u0, u1 = i / cols, (i + .56) / cols
        t = rnd.uniform(-.10, .10)
        q = L([pt(u0, 0), pt(u1, 0), pt(u1, 1), pt(u0, 1)])
        p, r = pt(u0, .8), pt(u1, .8)
        fill(g, q, [shade(c, -.30 + t), shade(c, .30 + t), shade(c, .02 + t), shade(c, -.46 + t)], p, (r[0], p[1]), [0, .3, .6, 1])
        for j in range(1, rows):
            v = j / rows + rnd.uniform(-.006, .006)
            p, r = pt(u0, v), pt(u1, v)
            g.line([p, ((p[0] + r[0]) / 2, p[1] + 2.5), r], 2., shade(c, -.7), .5, cap='butt')
    g.c.restore()
    tex(g, path, 'dat', 1.3, .22, 'Overlay')
    if caps:
        w = math.dist(pt(0, 1), pt(1 / cols, 1)) * .30
        g.line([pt(0, 1), pt(1, 1)], w * .9, shade(c, -.62), .95, cap='butt')
        for i in range(cols):
            x, y = pt((i + .28) / cols, 1)
            g.ellipse(x, y + w * .1, w, w, shade(c, .10 + rnd.uniform(-.08, .08)), outline=False, shade_k=0)
            g.ellipse(x, y + w * .1, w * .58, w * .58, shade(c, -.34), outline=False, shade_k=0)
            g.ellipse(x, y + w * .1, w * .22, w * .22, shade(c, .12), outline=False, shade_k=0)


def thatch(g, quad, c='#b39a63', key='tranh', layers=6, n=46):
    """Mái tranh/rạ: từng lớp phủ chồng, sợi buông không đều ở mép."""
    a, b, d, e = quad
    rnd = g.rng(key)
    path = L(quad)
    fill(g, path, [shade(c, .10), shade(c, -.25)])

    def pt(u, v):
        return lerp(lerp(a[0], b[0], u), lerp(e[0], d[0], u), v), lerp(lerp(a[1], b[1], u), lerp(e[1], d[1], u), v)
    for j in range(layers):
        v0, v1 = j / layers, (j + 1.35) / layers
        tone = rnd.uniform(-.06, .06)
        for i in range(n):
            u = (i + rnd.uniform(-.4, .4)) / n
            p, q = pt(clamp(u), v0), pt(clamp(u + rnd.uniform(-.006, .006)), min(1.05, v1 + rnd.uniform(-.05, .05)))
            w = math.dist(pt(0, v1), pt(1, v1)) / n
            g.line([p, q], w * rnd.uniform(.5, 1.3), shade(c, tone + rnd.uniform(-.30, .20)), rnd.uniform(.45, .9))
        p, q = pt(0, min(1., v1 - .02)), pt(1, min(1., v1 - .02))
        if j < layers - 1:
            soft(g, L([(p[0], p[1] - 2), (q[0], q[1] - 2), (q[0], q[1] + 10), (p[0], p[1] + 10)]), shade(c, -.8), .28, 5)
    tex(g, path, 'go', .8, .3, 'Overlay')


# ================================================================ cây, cỏ, sương, tuyết
def bare_tree(g, x, y, h, key='cây trụi', c='#4d443e', w=None, spread=30, levels=6, lean=0.):
    """Cây trụi lá mùa đông, cành chia đôi."""
    rnd = g.rng(key)

    def branch(px, py, ang, ln, ww, lv):
        bend = rnd.uniform(-9, 9)
        mx, my = px + ln * .5 * math.sin(math.radians(ang + bend)), py - ln * .5 * math.cos(math.radians(ang + bend))
        ex, ey = px + ln * math.sin(math.radians(ang)), py - ln * math.cos(math.radians(ang))
        g.limb([(px, py), (mx, my), (ex, ey)], ww, ww * .62, c, outline=False, shade_k=0) if ww > 3 else g.curve([(px, py), (mx, my), (ex, ey)], max(.9, ww), c, .9)
        if lv:
            for q in range(2 if lv < levels - 1 or rnd.random() < .5 else 3):
                k = -1 if q == 0 else 1 if q == 1 else rnd.uniform(-.4, .4)
                branch(ex, ey, ang + k * spread * rnd.uniform(.55, 1.15), ln * rnd.uniform(.62, .82), ww * .62, lv - 1)
    branch(x, y, lean, h * .34, w or h * .05, levels)


def foliage(g, x, y, rx, ry, c, key='lá', n=140, size=16, hi=.24, lo=-.42, alpha=.95):
    """Khối lá: mảng tối ở dưới, chấm lá sáng dần về phía nguồn sáng."""
    rnd = g.rng(key)
    for i in range(9):
        a = i / 9 * 6.283 + rnd.uniform(-.3, .3)
        g.ellipse(x + math.cos(a) * rx * .52, y + math.sin(a) * ry * .5 + ry * .1, rx * .52, ry * .50, shade(c, lo), outline=False, shade_k=0, alpha=alpha)
    dots = []
    for _ in range(n):
        a, r = rnd.uniform(0, 6.283), math.sqrt(rnd.random())
        dots.append((math.cos(a) * r, math.sin(a) * r, rnd.uniform(.6, 1.3), rnd.uniform(-60, 60)))
    dots.sort(key=lambda d: d[0] * g.light.dx + d[1] * g.light.dy)
    for u, v, s, rot in dots:
        k = clamp(.5 + .5 * (u * g.light.dx * .8 + v * g.light.dy))
        g.ellipse(x + u * rx, y + v * ry, size * s, size * s * .62, shade(c, lerp(lo * .8, hi, k)), outline=False, shade_k=0, rot=rot, alpha=alpha)


def grass(g, x0, x1, y, h, c, key='cỏ', n=60, w=2.4, lean=6, jitter=4):
    rnd = g.rng(key)
    for _ in range(n):
        x, hh = rnd.uniform(x0, x1), h * rnd.uniform(.45, 1.1)
        k = rnd.uniform(-lean, lean)
        by = y + rnd.uniform(-jitter, jitter)
        g.curve([(x, by), (x + k * .4, by - hh * .6), (x + k * 1.6, by - hh)], w * rnd.uniform(.6, 1.2), shade(c, rnd.uniform(-.30, .24)), .9)


def mist(g, y, h, c='#dfe3e6', a=.4, key='sương', n=9, x0=-500, x1=2420):
    """Dải sương nằm: các vệt ellipse mờ chồng nhau."""
    rnd = g.rng(key)
    for _ in range(n):
        rx = rnd.uniform(260, 640)
        soft(g, O(rnd.uniform(x0, x1), y + rnd.uniform(-.4, .4) * h, rx, h * rnd.uniform(.22, .5)), c, a * rnd.uniform(.4, 1.), h * .28)


def snow_line(g, pts, t, c='#eef2f6', key='tuyết', a=.95):
    """Tuyết đọng trên cạnh ngang: dày t, mép dưới lồi lõm."""
    rnd = g.rng(key)
    (xa, ya), (xb, yb) = pts
    n = max(3, int(abs(xb - xa) / 46))
    up = [(lerp(xa, xb, i / n), lerp(ya, yb, i / n) - t * rnd.uniform(.55, 1.)) for i in range(n + 1)]
    dn = [(lerp(xa, xb, i / n), lerp(ya, yb, i / n) + t * rnd.uniform(.0, .45)) for i in range(n + 1)]
    fill(g, S([(xa - t * .3, ya), *up, (xb + t * .3, yb), *dn[::-1]]), [c, shade(c, -.16)], a=a)


def stars(g, x0, x1, y0, y1, n=120, key='sao', a=.8):
    rnd = g.rng(key)
    for _ in range(n):
        v = rnd.random() ** 1.5
        s = rnd.uniform(.6, 2.)
        g.ellipse(rnd.uniform(x0, x1), lerp(y0, y1, v), s, s, '#e8eefc', outline=False, shade_k=0, alpha=a * rnd.uniform(.2, 1.) * (1 - v * .7))


def shaft(g, pts, c='#ffe7b4', a=.22, blur=16., p0=None, p1=None):
    """Tia sáng nghiêng, tắt dần từ p0 tới p1 (mặc định theo khung bao)."""
    path = L(pts)
    b = path.getBounds()
    p0, p1 = p0 or pts[0], p1 or (b.centerX(), b.bottom())
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([p0, p1], [color(c, a), color(c, a * .55), color(c, 0)], [0, .45, 1]), AntiAlias=True, Dither=True)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    p.setBlendMode(skia.BlendMode.kScreen)
    g.c.drawPath(path, p)


def falloff(g, x, y, r, dark='#0a0c1c', a=.6, inner=.12, sy=1.):
    """Tối dần khi xa nguồn sáng (x, y); chỉ phủ lên phần đã vẽ của lớp tĩnh (SrcATop)."""
    m = skia.Matrix()
    m.preTranslate(x, y)
    m.preScale(1, sy)
    sh = skia.GradientShader.MakeRadial((0, 0), r, [color(dark, 0), color(dark, a * .55), color(dark, a)], [inner, .55, 1.], skia.TileMode.kClamp, 0, m)
    p = skia.Paint(Shader=sh, Dither=True)
    p.setBlendMode(skia.BlendMode.kSrcATop)
    g.c.drawRect(skia.Rect.MakeLTRB(-1400, -900, 3300, 1900), p)


def fade_top(g, y0, y1):
    """Cho mép trên của lớp tĩnh (mặt sàn ở độ sâu 1) tan dần vào lớp sàn phía sau: hết ở y0, đủ ở y1. Gọi cuối lớp."""
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [color('#000000', 0), color('#000000', 1)]))
    p.setBlendMode(skia.BlendMode.kDstIn)
    g.c.drawRect(skia.Rect.MakeLTRB(-1400, -900, 3300, 1900), p)


def warm(g, x, y, r, c='#ffb45e', a=.35, sy=1., core=0.):
    """Ánh đèn hắt lên bề mặt đã vẽ của lớp tĩnh."""
    m = skia.Matrix()
    m.preTranslate(x, y)
    m.preScale(1, sy)
    sh = skia.GradientShader.MakeRadial((0, 0), r, [color(c, a), color(c, a * .4), color(c, 0)], [core, core + (1 - core) * .4, 1.], skia.TileMode.kClamp, 0, m)
    p = skia.Paint(Shader=sh, Dither=True)
    p.setBlendMode(skia.BlendMode.kSrcATop)
    g.c.drawRect(skia.Rect.MakeLTRB(-1400, -900, 3300, 1900), p)


def pool(g, x, y, rx, ry, c='#ffc677', a=.4):
    """Vũng sáng trên sàn."""
    g.glow(x, y, rx, c, a, sy=ry / rx)


def flame(g, x, y, h, a=1., k=.14, sp=9., phase=0.):
    """Ngọn lửa nhỏ sống theo g.t: lõi sáng, vỏ cam, không quầng (quầng gọi riêng)."""
    t, keep, g.tint = g.t * sp + phase, g.tint, None        # lửa tự phát sáng, không nhận màu môi trường
    q = 1 + k * math.sin(t) + k * .6 * math.sin(t * 1.73 + 1)
    s = h * .10 * math.sin(t * .61 + 2)
    w = h * .30
    g.poly([(x - w, y - h * .18), (x - w * .55, y - h * .55 * q), (x + s, y - h * q), (x + w * .6, y - h * .5 * q), (x + w, y - h * .18), (x, y + h * .06)], '#ff9a36', outline=False, smooth=True, shade_k=0, alpha=.92 * a)
    g.poly([(x - w * .55, y - h * .14), (x - w * .25, y - h * .4 * q), (x + s * .5, y - h * .68 * q), (x + w * .3, y - h * .36 * q), (x + w * .55, y - h * .14), (x, y + h * .03)], '#fff0b8', outline=False, smooth=True, shade_k=0, alpha=a)
    g.tint = keep


def steam(g, x, y, h, w=40, c='#f2efe8', a=.20, n=5, sp=.16, key='hơi', sway=18):
    """Hơi nước bốc: vài cụm mờ nổi lên, to dần rồi tan; dùng quầng nên rẻ."""
    rnd = g.rng(key)
    for i in range(n):
        p, q = rnd.random(), rnd.uniform(-1, 1)
        u = (g.t * sp + p) % 1.
        g.glow(x + q * w * .4 + sway * math.sin(u * 4 + p * 6) * u, y - h * u, w * (.5 + 1.1 * u), g.shift(c), a * math.sin(math.pi * u) ** .8, 'SrcOver')


def smoke(g, x, y, h, w=30, c='#8d8f94', a=.22, n=6, sp=.07, key='khói', wind=60):
    """Khói mảnh bốc lên, ngả theo gió."""
    rnd = g.rng(key)
    for i in range(n):
        u = (g.t * sp + (i + rnd.uniform(-.2, .2)) / n) % 1.
        g.glow(x + wind * u ** 1.5 + 8 * math.sin(u * 7 + i), y - h * u, w * (.35 + 1.5 * u), g.shift(c), a * math.sin(math.pi * min(1., u * 1.02)) ** .7, 'SrcOver')


def drift(g, y, h, c='#e8ebee', a=.16, n=5, sp=9., key='sương trôi', r=420):
    """Sương trôi ngang rất chậm (lớp sống, chỉ vài quầng dẹt)."""
    rnd = g.rng(key)
    for i in range(n):
        x = -700 + (rnd.uniform(0, 3300) + g.t * sp * rnd.uniform(.6, 1.4)) % 3300
        g.glow(x, y + rnd.uniform(-.5, .5) * h, r * rnd.uniform(.7, 1.2), g.shift(c), a * rnd.uniform(.5, 1.), 'SrcOver', sy=h / r)


def rope(g, a, b, w=5, c='#9a855f', sag=0.):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag
    g.curve([a, (mx, my), b] if sag else [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], w, shade(c, -.35))
    g.curve([(a[0] - w * .12, a[1] - w * .15), (mx - w * .12, my - w * .15), (b[0] - w * .12, b[1] - w * .15)], w * .55, c)


# ================================================================ dùng chung giữa bối cảnh và đạo cụ
def ground_dir(g):
    """(hướng rơi, hướng trước mặt) tính trong hệ tọa độ hiện tại: vật cầm tay nhờ vậy vẫn buông thẳng dù tay xoay hay lật mặt."""
    m = g.c.getTotalMatrix()
    a, b, c, d = m.getScaleX(), m.getSkewX(), m.getSkewY(), m.getScaleY()
    det = (a * d - b * c) or 1e-6
    s = math.sqrt(abs(det))
    f = 1 if det > 0 else -1
    return (-b / det * s, a / det * s), (d / det * s * f, -c / det * s * f)


def coil(g, a, e, down=(0., 1.), sag=60., turns=30, r=5.2, c='#5a686e', ink='#12181b'):
    """Dây điện thoại xoắn lò xo từ a tới e, võng theo hướng down."""
    pts, n = [], turns * 9 // 2
    for i in range(n + 1):
        u = i / n
        q = 4 * u * (1 - u) * sag
        t = math.tau * turns * u
        k = r * min(1, 12 * u, 12 * (1 - u))
        pts.append((lerp(a[0], e[0], u) + down[0] * q + k * math.cos(t), lerp(a[1], e[1], u) + down[1] * q + k * math.sin(t)))
    g.line(pts, 4.6, ink)
    g.line(pts, 2.2, c)


def wall_phone(g, x, y, s=1., c='#3c464a', ong=True, rung=0., lat=False):
    """Máy thoại bảo trì quay số gắn vách, ống nghe treo bên trái; (x, y) là tâm máy. Dùng chung cho HC-BG-020, HC-BG-022 và HC-PRP-025.
    ong=False: ống nghe đã nhấc; rung: 0..1 máy đang reo; lat: lật ngang, ống nghe treo bên phải.
    Cổ cắm dây nằm dưới đáy máy, phía ống nghe: (x − 18·s, y + 86·s), hoặc (x + 18·s, y + 86·s) khi lat."""
    with g.at(x, y, scale=-s if lat else s, sy=s):
        soft(g, R(-56, -84, 124, 182, 8), '#0a0c10', .5, 8)
        fill(g, R(-58, -90, 116, 176, 12), [shade(c, .22), c, shade(c, -.25)])
        g.rect(-46, -78, 92, 44, shade(c, .10), outline=False, r=6)
        for i in range(5):
            g.line([(-34, -70 + i * 7), (34, -70 + i * 7)], 2.6, shade(c, -.55), .8)
        g.ellipse(6, 18, 40, 40, '#c9c6b6', outline=False)
        g.ellipse(6, 18, 40, 40, '#c9c6b6', outline=shade(c, -.5), width=2.4, shade_k=0)
        for i in range(10):
            a = math.radians(-60 + i * 30)
            g.ellipse(6 + 29 * math.cos(a), 18 + 29 * math.sin(a), 5.4, 5.4, '#3a4246', outline=False, shade_k=0)
        g.ellipse(6, 18, 15, 15, '#e6e2d0', outline=False, shade_k=0)
        g.rect(-46, 66, 92, 10, shade(c, -.3), outline=False, r=3)
        g.rect(-29, 76, 22, 15, shade(c, -.40), outline=False, r=3)                # cổ cắm dây dưới đáy máy
        for yy in (-70, 44):                                                     # hai chấu treo ống nghe
            g.rect(-74, yy, 20, 10, '#8f979a', outline=False, r=3)
        if ong:
            with g.at(0, 0, rot=1.6 * rung):
                g.limb([(-78, -64), (-86, -8), (-78, 52)], 15, 15, '#22292c', outline=False)
                g.ellipse(-76, -66, 17, 13, '#2a3235', outline=False)
                g.ellipse(-76, 54, 17, 13, '#2a3235', outline=False)
        g.ellipse(38, -56, 6, 6, '#ff9a3c' if rung > .1 else '#6d4a34', outline=False, shade_k=0)
        if rung > .1:
            g.glow(38, -56, 34, '#ff9a3c', .8 * rung)


__all__ = ['math', 'np', 'skia', 'clamp', 'color', 'lerp', 'mix', 'rgb', 'shade', 'R', 'L', 'S', 'O', 'cut', 'fill', 'soft', 'contact', 'tex', 'smoke_tex', 'Persp', 'planks_v', 'planks_h',
           'timber', 'post', 'floor_planks', 'ground', 'rammed', 'bricks', 'rubble', 'tiles', 'thatch', 'bare_tree', 'foliage', 'grass', 'mist', 'snow_line', 'stars', 'shaft',
           'falloff', 'fade_top', 'warm', 'ground_dir', 'coil', 'wall_phone', 'pool', 'flame', 'steam', 'smoke', 'drift', 'rope']
