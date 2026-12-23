"""Bút vẽ vector (Skia, CPU) dùng chung cho mọi tài sản hình.

Đơn vị là pixel thế giới: khung toàn cảnh 1920×1080, y hướng xuống, người lớn cao khoảng 330.
Pen `g` mang sẵn canvas, thời gian `g.t` (giây) và ánh sáng `g.light`.

    g.poly([(0,0),(40,0),(40,-60)], '#6b4a2f')            # mảng có viền mực và một nấc bóng
    g.curve([(0,0),(20,-30),(60,-20)], 8, '#333')          # nét cong bo đầu
    with g.at(300, 880, rot=5, scale=1.2): ...              # hệ tọa độ con, rot tính bằng độ
    rnd = g.rng('mái ngói')                                 # ngẫu nhiên cố định theo khóa

Viền mực `INK` dành cho nhân vật và đạo cụ gần; lớp nền gọi `outline=False`.
"""
import math
import random
from contextlib import contextmanager
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import skia

INK = '#1d1a20'
FONTS = Path(__file__).resolve().parents[1] / 'fonts'


@dataclass
class Light:
    """Hướng sáng tới nhân vật: dx −1 trái … +1 phải; rim là màu ven sáng."""
    dx: float = -0.6
    dy: float = -0.7
    rim: str = '#ffd9a0'
    rim_strength: float = .8
    ambient: tuple = (1., 1., 1.)
    shade: str = '#141828'
    shade_strength: float = .34


@lru_cache(maxsize=4096)
def rgb(c):
    if isinstance(c, str):
        h = c.lstrip('#')
        if len(h) == 3:
            h = ''.join(x * 2 for x in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    return tuple(int(v) for v in c[:3])


def mix(a, b, k):
    a, b = rgb(a), rgb(b)
    return tuple(round(x + (y - x) * k) for x, y in zip(a, b))


def shade(c, k):
    """k<0 tối đi (ngả lạnh), k>0 sáng lên."""
    return mix(c, (18, 16, 32), -k) if k < 0 else mix(c, (255, 250, 238), k)


def color(c, a=1.):
    r, g, b = rgb(c)
    return skia.ColorSetARGB(max(0, min(255, round(a * 255))), r, g, b)


def lerp(a, b, k):
    return a + (b - a) * k


def clamp(x, lo=0., hi=1.):
    return lo if x < lo else hi if x > hi else x


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def smooth_path(pts, closed=False):
    """Đường Catmull-Rom qua mọi điểm."""
    p = skia.Path()
    n = len(pts)
    p.moveTo(*pts[0])
    if n == 2:
        p.lineTo(*pts[1])
        return p
    for i in range(n if closed else n - 1):
        p0 = pts[(i - 1) % n] if closed or i > 0 else pts[0]
        p1, p2 = pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed or i + 2 < n else pts[-1]
        p.cubicTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                  p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if closed:
        p.close()
    return p


def line_path(pts, closed=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if closed:
        p.close()
    return p


@lru_cache(maxsize=16)
def typeface(style='Regular'):
    return skia.Typeface.MakeFromFile(str(FONTS / f'EBGaramond12-{style}.otf'))


@lru_cache(maxsize=256)
def _blur(sigma):
    return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma)


class Pen:
    def __init__(self, canvas, t=0., light=None, seed=0, outline=4., detail=1.):
        self.c, self.t, self.light = canvas, t, light or Light()
        self.seed, self.width, self.detail = seed, outline, detail
        self.tint = None        # (r, g, b, hr, hg, hb): nhân rồi cộng vào mọi màu, thay cho bộ lọc cả lớp

    def shift(self, c):
        q = self.tint
        if q is None:
            return c
        r, g, b = rgb(c)
        return min(255, r * q[0] + q[3]), min(255, g * q[1] + q[4]), min(255, b * q[2] + q[5])

    # ---- hệ tọa độ, ngẫu nhiên
    @contextmanager
    def at(self, x=0., y=0., rot=0., scale=1., sy=None, alpha=1.):
        c = self.c
        if alpha < .999:
            c.saveLayerAlpha(None, round(255 * clamp(alpha)))
        else:
            c.save()
        c.translate(x, y)
        if rot:
            c.rotate(rot)
        if scale != 1. or sy is not None:
            c.scale(scale, scale if sy is None else sy)
        try:
            yield self
        finally:
            c.restore()

    def rng(self, key=''):
        return random.Random(f'{self.seed}:{key}')

    @contextmanager
    def clip(self, path):
        self.c.save()
        self.c.clipPath(path, skia.ClipOp.kIntersect, True)
        try:
            yield self
        finally:
            self.c.restore()

    # ---- cọ
    def paint(self, c, a=1., blur=0., mode=None, shader=None):
        p = skia.Paint(AntiAlias=True, Color=color(self.shift(c), a))
        if blur:
            p.setMaskFilter(_blur(round(blur, 1)))
        if mode:
            p.setBlendMode(getattr(skia.BlendMode, 'k' + mode))
        if shader:
            p.setShader(shader)
        return p

    def stroke_paint(self, c, w, a=1., blur=0., cap='round', mode=None):
        p = self.paint(c, a, blur, mode)
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap({'round': skia.Paint.kRound_Cap, 'butt': skia.Paint.kButt_Cap, 'square': skia.Paint.kSquare_Cap}[cap])
        p.setStrokeJoin(skia.Paint.kRound_Join)
        return p

    # ---- hình đặc: tô, một nấc bóng phía khuất sáng, viền mực
    def path(self, path, fill, outline=True, shade_k=.17, alpha=1., width=None, blur=0.):
        self.c.drawPath(path, self.paint(fill, alpha, blur))
        if shade_k and self.detail > .3 and not blur:
            b = path.getBounds()
            off = max(3., min(b.width(), b.height()) * .24)
            self.c.save()
            self.c.clipPath(path, skia.ClipOp.kIntersect, True)
            inv = skia.Path(path)
            inv.offset(self.light.dx * off, self.light.dy * off * .55)
            inv.setFillType(skia.PathFillType.kInverseWinding)
            self.c.drawPath(inv, self.paint(shade(fill, -.8), shade_k * alpha))
            self.c.restore()
        if outline:
            w = self.width if width is None else width
            self.c.drawPath(path, self.stroke_paint(INK if outline is True else outline, w, alpha))

    def poly(self, pts, fill, outline=True, smooth=False, **k):
        self.path(smooth_path(pts, True) if smooth else line_path(pts), fill, outline, **k)

    def ellipse(self, x, y, rx, ry, fill, outline=True, rot=0., **k):
        p = skia.Path()
        p.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry))
        if rot:
            p.transform(skia.Matrix().setRotate(rot, x, y))
        self.path(p, fill, outline, **k)

    def rect(self, x, y, w, h, fill, outline=True, r=0., **k):
        """x, y là góc trên trái."""
        p = skia.Path()
        p.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r)
        self.path(p, fill, outline, **k)

    # ---- nét
    def line(self, pts, w, c=INK, a=1., blur=0., cap='round'):
        self.c.drawPath(line_path(pts, False), self.stroke_paint(c, w, a, blur, cap))

    def curve(self, pts, w, c=INK, a=1., blur=0., cap='round'):
        self.c.drawPath(smooth_path(pts), self.stroke_paint(c, w, a, blur, cap))

    def limb(self, pts, w0, w1, fill, outline=True, shade_k=.17):
        """Ống thuôn cong qua các điểm: bề dày w0 ở đầu, w1 ở cuối."""
        self.path(tube(pts, w0, w1), fill, outline, shade_k)

    # ---- sáng, mờ, chuyển sắc
    def vgrad(self, x, y, w, h, colors, stops=None, alpha=1.):
        sh = skia.GradientShader.MakeLinear([(x, y), (x, y + h)], [color(self.shift(c), alpha) for c in colors], stops)
        self.c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), skia.Paint(Shader=sh, AntiAlias=True, Dither=True))

    def glow(self, x, y, r, c, a=.6, mode='Screen', core=0., sy=1.):
        """Quầng sáng tròn tắt dần."""
        sh = skia.GradientShader.MakeRadial((0, 0), r, [color(c, a), color(c, a * .38), color(c, 0)], [core, core + (1 - core) * .42, 1.])
        p = skia.Paint(Shader=sh, AntiAlias=True, Dither=True)
        p.setBlendMode(getattr(skia.BlendMode, 'k' + mode))
        with self.at(x, y, scale=1., sy=sy):
            self.c.drawCircle(0, 0, r, p)

    def beam(self, pts, c, a=.2, blur=18., mode='Screen'):
        self.c.drawPath(line_path(pts), self.paint(c, a, blur, mode))

    def text(self, s, x, y, size, c='#f4ead6', a=1., style='Regular', align='center', spacing=0.):
        font = skia.Font(typeface(style), size)
        widths = [font.measureText(ch) + spacing for ch in s] if spacing else None
        w = sum(widths) - spacing if widths else font.measureText(s)
        x -= {'left': 0, 'center': w / 2, 'right': w}[align]
        p = self.paint(c, a)
        if not widths:
            self.c.drawString(s, x, y, font, p)
        else:
            for ch, step in zip(s, widths):
                self.c.drawString(ch, x, y, font, p)
                x += step
        return w


def tube(pts, w0, w1):
    """Đường viền kín của một ống thuôn đi qua các điểm (đầu tròn)."""
    n = len(pts)
    left, right = [], []
    total = sum(math.dist(a, b) for a, b in zip(pts, pts[1:])) or 1.
    run = 0.
    for i, (x, y) in enumerate(pts):
        if i:
            run += math.dist(pts[i - 1], pts[i])
        a, b = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]
        d = math.dist(a, b) or 1.
        nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        r = lerp(w0, w1, run / total) / 2
        left.append((x + nx * r, y + ny * r))
        right.append((x - nx * r, y - ny * r))

    def cap(p, q, r):
        d = math.dist(p, q) or 1.
        return p[0] + (p[0] - q[0]) / d * r, p[1] + (p[1] - q[1]) / d * r
    ring = [cap(pts[0], pts[1], w0 / 2), *left, cap(pts[-1], pts[-2], w1 / 2), *right[::-1]]
    return smooth_path(ring, True)
