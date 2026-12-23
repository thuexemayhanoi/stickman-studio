"""Đồ nghề chung cho các lô hiệu ứng 02 trở đi: vân nhiễu, cuộn khói, chấm, nét vẽ dần, bóng người, lấy lại hình nền.

Chép lại phần dùng được của lô 01 để lô cũ giữ nguyên dấu vân tay, cộng thêm:
- `nen(g, q)`: ảnh thu nhỏ của những gì đã vẽ trên khung, để làm gợn, nhòe, soi gương thật (chỉ cho mã `screen=True`).
- `nguoi(...)`: bóng người que cắt giấy, dùng cho rối bóng, hồi ức, bóng rèm.
- `net_dan(path, q)`: phần đầu của một đường, để vẽ dần theo nét.
Không hàm nào giữ trạng thái giữa các khung.
"""
import math
from contextlib import contextmanager
from functools import lru_cache

import numpy as np
import skia

from ...core.draw import Pen, clamp, color, ease, lerp, line_path, mix, rgb, shade, smooth_path, tube, typeface  # noqa: F401

W, H = 1920, 1080
FULL = skia.Rect.MakeWH(W, H)
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
MIP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
TAU = math.tau


# ================================================================ số và vân
def seed_of(key):
    n = 2166136261
    for ch in str(key).encode():
        n = (n ^ ch) * 16777619 & 0xffffffff
    return n


@lru_cache(maxsize=192)
def tile(key, w, h, beta=2.2, stretch=1.):
    """Vân nhiễu lặp liền mép, trải đều 0..1. stretch>1: vân kéo dài theo chiều ngang."""
    rng = np.random.default_rng(seed_of(key))
    f = np.fft.rfft2(rng.standard_normal((h, w)))
    fy, fx = np.fft.fftfreq(h)[:, None] * h, np.fft.rfftfreq(w)[None, :] * w
    r = np.sqrt((fx * stretch) ** 2 * (h / w) ** 2 + fy ** 2) + 1.4
    f /= r ** beta
    f[0, 0] = 0
    a = np.fft.irfft2(f, (h, w))
    order = np.empty(a.size, np.float32)
    order[np.argsort(a, axis=None)] = np.linspace(0, 1, a.size, dtype=np.float32)
    return order.reshape(h, w)


@lru_cache(maxsize=512)
def rand(key, n, k):
    """Bảng n×k số 0..1 cố định theo khóa: mỗi hạt một hàng."""
    return np.random.default_rng(seed_of(key)).random((n, k))


def step(x, a, b):
    q = np.clip((x - a) / (b - a), 0, 1)
    return q * q * (3 - 2 * q)


def wob(t, p, f):
    """Dao động trơn, không lặp thấy được; nhận số hoặc mảng."""
    s = np.sin if isinstance(p, np.ndarray) or isinstance(t, np.ndarray) else math.sin
    return .58 * s(t * f + p) + .30 * s(t * f * 2.17 + p * 1.7) + .30 * s(t * f * .43 + p * 2.9)


@lru_cache(maxsize=16)
def grid(w, h):
    """Tọa độ khung 1920×1080 trên lưới w×h: (x, y)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    return (x + .5) * W / w, (y + .5) * H / h


def after(t, t0, d):
    """Mức 0..1 mượt, bắt đầu ở t0, kéo dài d giây."""
    return ease((t - t0) / d)


def spring(t, d=.5, k=9., f=17.):
    """0 lên 1 có nảy nhẹ."""
    return 0. if t <= 0 else 1 - math.exp(-t * k) * math.cos(t * f) if t < d * 4 else 1.


# ================================================================ mảng thành ảnh
def alpha8(a):
    return skia.Image.fromarray(np.ascontiguousarray(np.clip(a * 255, 0, 255).astype(np.uint8)), colorType=skia.kAlpha_8_ColorType)


def premul(alpha, c, light=0.):
    """Mảng alpha 0..1 và màu (hoặc mảng h×w×3) thành ảnh. light>0: phần cộng sáng, nền bên dưới bị che ít đi."""
    h, w = alpha.shape
    c = np.asarray(rgb(c) if isinstance(c, str) else c, np.float32)
    out = np.empty((h, w, 4), np.float32)
    out[..., :3] = (c if c.ndim == 3 else c[None, None, :])[..., ::-1] * alpha[..., None]
    out[..., 3] = alpha * 255 * (1 - light)
    return skia.Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType)


def opaque(a):
    """Mảng h×w×3 (0..255, thứ tự đỏ lục lam) thành ảnh đặc."""
    out = np.empty((*a.shape[:2], 4), np.uint8)
    out[..., :3] = np.clip(a[..., ::-1], 0, 255)
    out[..., 3] = 255
    return skia.Image.fromarray(out, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType)       # premul: Skia đi đường nhanh khi phóng lên


def pixels(img, w=None, h=None):
    """Ảnh thành mảng h×w×3 số thực, thứ tự đỏ lục lam."""
    if w and (w, h) != (img.width(), img.height()):
        img = img.resize(w, h, MIP)
    return img.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32)


def cover(g, alpha, c, light=0.):
    g.c.drawImageRect(premul(alpha, c, light), FULL, LIN, skia.Paint())


def lay(g, img, x, y, w, h, a=1., mode=None):
    p = skia.Paint(Alphaf=clamp(a))
    if mode:
        p.setBlendMode(getattr(skia.BlendMode, 'k' + mode))
    g.c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, w, h), LIN, p)


def bake(w, h, draw, q=1., bg=None):
    """Vẽ một lần ra ảnh: draw(Pen) trong khung w×h, cỡ thật nhân q."""
    s = skia.Surface(max(2, math.ceil(w * q)), max(2, math.ceil(h * q)))
    c = s.getCanvas()
    if bg:
        c.clear(color(bg))
    c.scale(s.width() / w, s.height() / h)
    draw(Pen(c, 0.))
    return s.makeImageSnapshot()


def mask_of(w, h, draw, gw, gh):
    """Vẽ rồi lấy riêng độ phủ thành mảng gh×gw, 0..1."""
    s = skia.Surface(gw, gh)
    c = s.getCanvas()
    c.scale(gw / w, gh / h)
    draw(Pen(c, 0.))
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., 3].astype(np.float32) / 255


@contextmanager
def veil(g, x, y, w, h, q=.25, a=1., mode=None):
    """Bút trên giấy nháp nhỏ hơn q lần, xong thì phóng lên vùng (x, y, w, h) trong một lượt vẽ."""
    sw, sh = max(4, math.ceil(w * q)), max(4, math.ceil(h * q))
    s = skia.Surface(sw, sh)
    c = s.getCanvas()
    c.scale(sw / w, sh / h)
    c.translate(-x, -y)
    yield Pen(c, g.t, g.light, g.seed)
    lay(g, s.makeImageSnapshot(), x, y, w, h, a, mode)


def nen(g, w=960, h=540):
    """Những gì đã vẽ trên cả khung, thu về w×h. None nếu canvas không đọc lại được."""
    s = g.c.getSurface()
    if s is None:
        return None
    img = s.makeImageSnapshot()
    return img.resize(w, h, LIN if w * 2 >= img.width() else MIP)


def soft(img, sigma):
    """Làm nhòe một ảnh nhỏ."""
    s = skia.Surface(img.width(), img.height())
    s.getCanvas().drawImage(img, 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(sigma, sigma, skia.TileMode.kClamp)))
    return s.makeImageSnapshot()


def smudge(a, n=1):
    for _ in range(n):
        a = (a + np.roll(a, 1, 0) + np.roll(a, -1, 0) + np.roll(a, 1, 1) + np.roll(a, -1, 1)) / 5
    return a


# ================================================================ cọ, chấm, cuộn khói
def grain(img, x, y, kx, ky, c, a, mode=None):
    """Cọ tô bằng vân lặp ngang và dọc: một điểm vân rộng kx×ky, dịch (x, y)."""
    m = skia.Matrix()
    m.setScale(kx, ky)
    m.postTranslate(x, y)
    p = skia.Paint(Color=color(c, a), Shader=img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, LIN, m))
    if mode:
        p.setBlendMode(getattr(skia.BlendMode, 'k' + mode))
    return p


def linear(p0, p1, colors, stops=None):
    return skia.GradientShader.MakeLinear([p0, p1], [color(c, a) for c, a in colors], stops)


def radial(x, y, r, colors, stops=None):
    return skia.GradientShader.MakeRadial((x, y), r, [color(c, a) for c, a in colors], stops)


@lru_cache(maxsize=96)
def puff(key, c, lit, size=144, ragged=.75):
    """Cuộn khói, hơi, bụi mềm, trên sáng dưới tối."""
    n, n2 = tile(f'{key}a', size, size, 1.9), tile(f'{key}b', size, size, 2.6)
    y, x = np.mgrid[0:size, 0:size].astype(np.float32) / (size / 2) - 1 + 1 / size
    r = np.sqrt(x * x + y * y)
    a = step(1 - r - (n - .5) * ragged * np.clip(r * 1.6, 0, 1), .0, .72) * step(1 - r, 0, .18)
    k = np.clip(.5 - y * .42 - x * .15 + (n2 - .5) * .8, 0, 1)[..., None]
    return premul(a, np.asarray(rgb(c), np.float32) * (1 - k) + np.asarray(rgb(lit), np.float32) * k)


@lru_cache(maxsize=96)
def soft_dot(c, size=48, core=.15):
    y, x = np.mgrid[0:size, 0:size].astype(np.float32) / (size / 2) - 1 + 1 / size
    return premul(step(1 - np.sqrt(x * x + y * y), 0, 1 - core), c)


def sprite(g, img, x, y, r, a, rot=0., sy=1.):
    if a <= .004:
        return
    c = g.c
    c.save()
    c.translate(x, y)
    if rot:
        c.rotate(rot)
    c.drawImageRect(img, skia.Rect.MakeLTRB(-r, -r * sy, r, r * sy), LIN, skia.Paint(Alphaf=min(1., a)))
    c.restore()


def motes(g, x, y, r, a, c, levels=5, sizes=3):
    """Vẽ nhiều chấm tròn, gom theo cỡ và độ đậm nên nhanh."""
    x, y, r, a = (np.broadcast_to(np.asarray(q, float), np.shape(x)) for q in (x, y, r, a))
    keep = a > .012
    if not keep.any():
        return
    x, y, r, a = x[keep], y[keep], r[keep], a[keep]
    r0, r1, a1 = r.min(), r.max() + 1e-6, a.max() + 1e-6
    ri, ai = np.minimum((r - r0) / (r1 - r0) * sizes, sizes - 1).astype(int), np.minimum(a / a1 * levels, levels - 1).astype(int)
    for i in np.unique(ri * 100 + ai):
        q = ri * 100 + ai == i
        g.c.drawPoints(skia.Canvas.PointMode.kPoints_PointMode, [skia.Point(float(u), float(v)) for u, v in zip(x[q], y[q])],
                       g.stroke_paint(c, 2 * float(r[q].mean()), float(a[q].mean())))


def strokes(g, x0, y0, x1, y1, w, a, c, mode=None):
    pts = [skia.Point(float(v), float(q)) for u in zip(x0, y0, x1, y1) for v, q in ((u[0], u[1]), (u[2], u[3]))]
    if pts:
        g.c.drawPoints(skia.Canvas.PointMode.kLines_PointMode, pts, g.stroke_paint(c, w, a, mode=mode))


# ================================================================ nét vẽ dần, chữ thành đường
def net_dan(path, q, q0=0.):
    """Đoạn từ q0 tới q (0..1) của mọi nét trong đường, theo thứ tự nét. Trả (đường, đầu bút hoặc None)."""
    out, tip = skia.Path(), None
    if q <= q0:
        return out, tip
    parts, m = [], skia.PathMeasure(path, False)
    while True:
        parts.append(m.getLength())
        if not m.nextContour():
            break
    total, run, m = sum(parts) or 1., 0., skia.PathMeasure(path, False)
    for n in parts:
        a, b = clamp((q0 * total - run) / (n or 1)) * n, clamp((q * total - run) / (n or 1)) * n
        if b > a:
            m.getSegment(a, b, out, True)
            p = m.getPosTan(b)
            tip = p[0] if p else tip
        run += n
        m.nextContour()
    return out, tip


@lru_cache(maxsize=256)
def chu(s, size, style='Regular', align='center', spacing=0.):
    """Dòng chữ thành đường viền, gốc ở chân chữ. Trả (đường, bề rộng)."""
    font = skia.Font(typeface(style), size)
    ids = font.textToGlyphs(s)
    widths = font.getWidths(ids)
    w = sum(widths) + spacing * max(0, len(ids) - 1)
    x, out = {'left': 0., 'center': -w / 2, 'right': -w}[align], skia.Path()
    for i, k in zip(ids, widths):
        p = font.getPath(i)
        if p is not None:
            out.addPath(p, x, 0)
        x += k + spacing
    return out, w


def dash_text(g, x, y, w, size, c, a, key, words=5):
    """Dòng chữ xa: chuỗi vạch ngắn dài khác nhau, không giả làm chữ thật."""
    q = rand(key, words, 1)[:, 0] + .45
    q = q / q.sum() * w
    for k in q:
        g.c.drawRoundRect(skia.Rect.MakeXYWH(x, y - size * .36, max(2., k - size * .4), size * .30), size * .12, size * .12, g.paint(c, a))
        x += k


# ================================================================ bóng người
DANG = {       # góc tính từ phương thẳng xuống, dương là về phía trước mặt: (vai, khuỷu cộng thêm), (hông, gối cộng thêm)
    'dung': dict(a1=(8, 10), a2=(-8, 8), l1=(4, -2), l2=(-5, -2)),
    'chong_nanh': dict(a1=(38, -108), a2=(-42, 108), l1=(9, 0), l2=(-9, 0)),
    'chi': dict(lean=6, a1=(88, 6), a2=(-42, 108), l1=(14, -4), l2=(-12, 0)),
    'chi_cao': dict(lean=4, a1=(130, 10), a2=(20, 30), l1=(10, -4), l2=(-10, 0)),
    'vay': dict(a1=(150, 18), a2=(-10, 8), l1=(6, 0), l2=(-7, 0)),
    'hai_tay': dict(a1=(150, 14), a2=(-150, -14), l1=(9, 0), l2=(-9, 0)),
    'di': dict(lean=5, a1=(-24, 22), a2=(26, 26), l1=(26, -6), l2=(-22, -18)),
    'di2': dict(lean=5, a1=(16, 24), a2=(-14, 18), l1=(-6, -28), l2=(8, -4)),
    'ngoi': dict(lean=8, a1=(38, 40), a2=(28, 44), l1=(88, -84), l2=(80, -78)),
    'ngoi_bet': dict(lean=6, a1=(42, 50), a2=(34, 48), l1=(112, -100), l2=(96, -8)),
    'cui': dict(lean=52, head=20, a1=(58, 14), a2=(46, 10), l1=(14, -18), l2=(-4, -14)),
    'quy': dict(lean=10, a1=(40, 30), a2=(30, 36), l1=(74, -78), l2=(8, -96)),
    'thi_tham': dict(lean=16, head=10, a1=(76, 72), a2=(12, 26), l1=(12, -6), l2=(-10, 0)),
    'nghe': dict(lean=-4, head=-8, a1=(60, 116), a2=(8, 14), l1=(6, 0), l2=(-8, 0)),
    'om': dict(lean=4, head=12, a1=(48, 74), a2=(40, 78), l1=(5, 0), l2=(-6, 0)),
    'quat': dict(lean=4, a1=(52, 78), a2=(14, 40), l1=(88, -84), l2=(80, -78)),
    'khau': dict(lean=20, head=16, a1=(58, 44), a2=(44, 40), l1=(88, -84), l2=(80, -78)),
    'cheo': dict(lean=18, a1=(66, 30), a2=(50, 40), l1=(80, -70), l2=(70, -66)),
    'gio_den': dict(a1=(100, 24), a2=(-8, 10), l1=(8, 0), l2=(-8, 0)),
}


def khop(pose, sway=0.):
    """Khớp của bóng người cao 1, chân chạm y=0. pose: tên trong DANG, hoặc dict, hoặc (tên, tên, k) để hòa."""
    if isinstance(pose, tuple):
        p, q, k = DANG[pose[0]] if isinstance(pose[0], str) else pose[0], DANG[pose[1]] if isinstance(pose[1], str) else pose[1], pose[2]
        pose = {n: (lerp(p.get(n, 0), q.get(n, 0), k) if n in ('lean', 'head') else tuple(lerp(u, v, k) for u, v in zip(p[n], q[n]))) for n in ('lean', 'head', 'a1', 'a2', 'l1', 'l2')}
    p = DANG[pose] if isinstance(pose, str) else pose

    def go(o, ang, n):
        r = math.radians(ang)
        return o[0] + math.sin(r) * n, o[1] + math.cos(r) * n
    hip = (0., 0.)
    lean = p.get('lean', 0) + sway
    neck = go(hip, 180 - lean, .315)
    head = go(neck, 180 - lean - p.get('head', 0), .105)
    out = dict(hip=hip, neck=neck, head=head)
    for n in ('a1', 'a2'):
        s, e = p[n]
        out[n] = (neck[0], neck[1] + .025), go((neck[0], neck[1] + .025), s, .165), None
        out[n] = (*out[n][:2], go(out[n][1], s + e, .155))
    for n in ('l1', 'l2'):
        s, e = p[n]
        kn = go(hip, s, .245)
        out[n] = hip, kn, go(kn, s + e, .245)
    low = max(out['l1'][2][1], out['l2'][2][1], .02)
    up = lambda q: (q[0], q[1] - low - .012)      # noqa: E731
    return {k: up(v) if isinstance(v[0], float) else tuple(up(q) for q in v) for k, v in out.items()}


def nguoi(g, x, y, h, pose='dung', c='#141018', a=1., face=1, hat='', skirt=0., thick=1., sway=0., rim=None, hold=None):
    """Bóng người que cắt giấy, chân ở (x, y). hat: non, mu, mu_canh, khan, toc, bui, sung. Trả các khớp theo tọa độ đang vẽ."""
    J = khop(pose, sway)
    c0 = g.c
    c0.save()
    c0.translate(x, y)
    c0.scale(face * h, h)
    layer = a < .995
    if layer:
        c0.saveLayerAlpha(skia.Rect.MakeLTRB(-.75, -1.35, .75, .08), round(255 * clamp(a)))
    pn = lambda w: g.stroke_paint(c, w * thick)      # noqa: E731
    for n, w in (('a2', .042), ('l2', .058), ('l1', .062)):
        c0.drawPath(line_path(J[n], False), pn(w))
        if n[0] == 'l':
            f = J[n][2]
            c0.drawPath(line_path([(f[0] - .012, f[1] - .004), (f[0] + .052, f[1] + .002)], False), pn(.036))
    c0.drawPath(tube([J['neck'], ((J['neck'][0] + J['hip'][0]) / 2, (J['neck'][1] + J['hip'][1]) / 2), J['hip']], .115 * thick, .098 * thick), g.paint(c))
    if skirt:
        hx, hy = J['hip']
        lo = min(-.02, hy + .42 * skirt)
        kx = (J['l1'][1][0] + J['l2'][1][0]) / 2
        c0.drawPath(smooth_path([(hx - .055, hy - .06), (hx + .055, hy - .06), (kx + .11 + .05 * skirt, lo), (kx, lo + .012), (kx - .11 - .05 * skirt, lo)], True), g.paint(c))
    c0.drawPath(line_path(J['a1'], False), pn(.046))
    hx, hy = J['head']
    c0.drawCircle(hx, hy, .074, g.paint(c))
    tilt = math.degrees(math.atan2(hx - J['neck'][0], J['neck'][1] - hy))
    c0.save()
    c0.translate(hx, hy)
    c0.rotate(tilt)
    if hat == 'non':
        c0.drawPath(line_path([(-.150, -.022), (0, -.140), (.150, -.022)]), g.paint(c))
    elif hat == 'mu':
        c0.drawPath(line_path([(-.076, -.02), (-.066, -.088), (.05, -.096), (.078, -.034), (.124, -.022), (.124, -.008), (-.07, -.01)]), g.paint(c))
    elif hat == 'mu_canh':
        c0.drawPath(line_path([(-.130, -.032), (-.062, -.046), (-.052, -.122), (.052, -.122), (.062, -.046), (.130, -.032), (.130, -.020), (-.130, -.020)]), g.paint(c))
    elif hat == 'khan':
        c0.drawPath(smooth_path([(-.05, -.09), (.05, -.088), (.088, -.02), (.05, .085), (-.07, .13), (-.135, .16), (-.10, .03)], True), g.paint(c))
    elif hat == 'toc':
        c0.drawPath(smooth_path([(-.02, -.09), (.07, -.06), (.02, -.02), (-.04, .06), (-.075, .20), (-.13, .19), (-.10, .0)], True), g.paint(c))
    elif hat == 'bui':
        c0.drawCircle(-.062, -.062, .036, g.paint(c))
    elif hat == 'sung':
        for s in (-1, 1):
            c0.drawPath(smooth_path([(s * .03, -.05), (s * .10, -.10), (s * .115, -.21), (s * .075, -.115), (s * .055, -.02)], True), g.paint(c))
    if rim:
        c0.drawArc(skia.Rect.MakeLTRB(-.070, -.070, .070, .070), -95, 130, False, g.stroke_paint(rim, .012, .8))
    c0.restore()
    if hold:
        hold(g, J)
    if layer:
        c0.restore()
    c0.restore()
    return {k: (x + v[0] * face * h, y + v[1] * h) if isinstance(v[0], float) else tuple((x + q[0] * face * h, y + q[1] * h) for q in v) for k, v in J.items()}


# ================================================================ chuyển cảnh
def put(g, img, x=0., y=0., w=W, h=H, a=1.):
    """Dán ảnh; đúng cỡ và đúng chỗ thì dán thẳng từng điểm."""
    if (w, h) == (img.width(), img.height()) and x == int(x) and y == int(y):
        g.c.drawImage(img, x, y, skia.SamplingOptions(), skia.Paint(Alphaf=clamp(a)))
    else:
        g.c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, w, h), LIN, skia.Paint(Alphaf=clamp(a)))


def ends(g, a, b, u):
    """Hai đầu chuyển cảnh phải đúng hệt ảnh nguồn. Trả True nếu đã vẽ xong."""
    if u <= 0 or u >= 1:
        put(g, a if u <= 0 else b)
        return True
    return False


def tone(img, w, h):
    """Ảnh nguồn thành mảng sáng tối h×w, 0..1."""
    return pixels(img, w, h) @ np.array([.30, .59, .11], np.float32) / 255


# ================================================================ bóng thú
def _ong(c, p, *parts):
    for pts, w0, w1 in parts:
        c.drawPath(tube(pts, w0, w1), p)


def thu(g, kind, x, y, s, c='#141018', a=1., face=1, buoc=0.):
    """Bóng con thú, chân chạm (x, y), cao chừng 1.6 lần s. kind: ngua, trau, de, cao, qua, cho. buoc: pha bước chân (radian)."""
    k0 = g.c
    k0.save()
    k0.translate(x, y)
    k0.scale(face * s, s)
    if a < .995:
        k0.saveLayerAlpha(skia.Rect.MakeLTRB(-2.2, -2.6, 2.2, .1), round(255 * clamp(a)))
    p = g.paint(c)
    sw = [math.sin(buoc + v) * .16 for v in (0., math.pi, math.pi * .9, -.1)] if buoc else [0, .05, -.04, .02]

    def chan(xs, top, w, w1):
        for q, d in zip(xs, sw):
            _ong(k0, p, ([(q, top), (q + d * .4 + .02, top * .5), (q + d, -.02)], w, w1))
    if kind == 'ngua':
        chan((-.52, -.38, .40, .52), -.78, .19, .085)
        _ong(k0, p, ([(-.56, -.90), (-.10, -.86), (.50, -.92)], .42, .42), ([(.46, -.98), (.70, -1.28), (.84, -1.56)], .38, .20), ([(.80, -1.60), (.98, -1.50), (1.16, -1.32)], .22, .13))
        k0.drawPath(line_path([(.76, -1.62), (.79, -1.80), (.88, -1.65)]), p)
        k0.drawPath(smooth_path([(.80, -1.70), (.58, -1.46), (.36, -1.06), (.52, -1.02), (.72, -1.36)], True), p)
        k0.drawPath(smooth_path([(-.70, -1.02), (-.92, -.86), (-.98, -.42), (-.84, -.40), (-.80, -.74), (-.64, -.88)], True), p)
    elif kind == 'trau':
        chan((-.62, -.44, .40, .56), -.66, .24, .13)
        _ong(k0, p, ([(-.68, -.82), (-.05, -.80), (.56, -.86)], .56, .60), ([(.60, -.96), (.86, -1.00), (1.02, -.92)], .42, .32), ([(.98, -.98), (1.16, -.80), (1.24, -.66)], .30, .22))
        for d in (0, .14):
            k0.drawPath(smooth_path([(.98 + d, -1.10), (.80 + d, -1.24), (.52 + d, -1.30), (.30 + d, -1.18), (.50 + d, -1.38), (.86 + d, -1.38), (1.08 + d, -1.12)], True), p)
        k0.drawPath(smooth_path([(-.92, -.96), (-1.02, -.60), (-.98, -.28), (-.90, -.30), (-.90, -.62), (-.84, -.90)], True), p)
    elif kind == 'de':
        chan((-.38, -.26, .28, .38), -.62, .14, .07)
        _ong(k0, p, ([(-.44, -.76), (0, -.74), (.36, -.80)], .36, .36), ([(.34, -.88), (.50, -1.10), (.58, -1.24)], .26, .17), ([(.54, -1.28), (.68, -1.22), (.82, -1.10)], .19, .10))
        k0.drawPath(smooth_path([(.76, -1.08), (.74, -.88), (.68, -1.04)], True), p)
        for d in (0, .09):
            k0.drawPath(smooth_path([(.54 + d, -1.34), (.44 + d, -1.56), (.20 + d, -1.68), (.02 + d, -1.60), (.22 + d, -1.60), (.36 + d, -1.48), (.46 + d, -1.30)], True), p)
        k0.drawPath(smooth_path([(.46, -1.28), (.30, -1.20), (.42, -1.18)], True), p)
        k0.drawPath(smooth_path([(-.56, -.90), (-.72, -1.08), (-.62, -.80)], True), p)
    elif kind == 'cao':
        chan((-.34, -.22, .30, .40), -.40, .13, .06)
        _ong(k0, p, ([(-.40, -.52), (0, -.50), (.36, -.56)], .30, .30), ([(.34, -.62), (.52, -.80), (.60, -.88)], .28, .24), ([(.56, -.90), (.74, -.84), (.96, -.74)], .26, .05))
        for d in (0, .15):
            k0.drawPath(line_path([(.44 + d, -.98), (.48 + d, -1.24), (.62 + d, -1.00)]), p)
        k0.drawPath(smooth_path([(-.48, -.60), (-.80, -.56), (-1.16, -.78), (-1.40, -1.10), (-1.22, -.52), (-.90, -.32), (-.52, -.44)], True), p)
    elif kind == 'qua':
        for q in (-.04, .10):
            k0.drawPath(line_path([(q, -.40), (q + .02, -.02), (q + .16, -.0)], False), g.stroke_paint(c, .05))
        k0.drawPath(smooth_path([(-1.05, -.34), (-.52, -.44), (-.20, -.34), (.14, -.38), (.40, -.66), (.44, -.92), (.30, -1.10), (.06, -1.04), (-.12, -.86), (-.50, -.68)], True), p)
        k0.drawPath(line_path([(.34, -1.04), (.80, -.94), (.40, -.88)]), p)
    elif kind == 'cho':
        chan((-.36, -.26, .28, .38), -.44, .13, .07)
        _ong(k0, p, ([(-.40, -.56), (0, -.52), (.36, -.58)], .28, .32), ([(.34, -.66), (.48, -.84), (.54, -.92)], .24, .20), ([(.50, -.94), (.66, -.90), (.82, -.84)], .24, .13))
        k0.drawPath(smooth_path([(.44, -1.02), (.36, -.84), (.46, -.76), (.54, -.96)], True), p)
        k0.drawPath(smooth_path([(-.50, -.62), (-.74, -.86), (-.78, -1.08), (-.66, -.88), (-.46, -.70)], True), p)
    if a < .995:
        k0.restore()
    k0.restore()
