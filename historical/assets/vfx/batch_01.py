"""HC-VFX-001..030: không khí, nguồn sáng, nét viết và chuyển cảnh.

Mọi hiệu ứng tiền định theo `g.t` (cùng t cho cùng hình) và không giữ trạng thái giữa các khung; phần nặng (vân nhiễu,
sprite khói) nung một lần rồi nhớ theo tham số. Mảng phủ rộng dựng ở cỡ nhỏ trong `veil` rồi phóng lên một lượt cho nhanh.

Tọa độ: mã khai `screen=True` nhận khung 1920×1080, gốc góc trên trái. Mã còn lại lấy gốc tại điểm phát (miệng, nồi, lưỡi
khắc, ống khói) hoặc tại chân của vùng hiệu ứng, y âm là lên trên.
Chuyển cảnh `fn(g, a, b, u)`: u=0 trùng khít ảnh a, u=1 trùng khít ảnh b.
"""
import math
from contextlib import contextmanager
from functools import lru_cache

import numpy as np
import skia

from ...core.draw import Pen, clamp, color, ease, lerp, line_path, mix, rgb, shade, smooth_path, typeface
from ...core.registry import asset

W, H = 1920, 1080
FULL = skia.Rect.MakeWH(W, H)
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
TAU = math.tau


# ================================================================ đồ nghề chung
def seed_of(key):
    """Số hạt ổn định giữa các lần chạy (hash() của Python thì không)."""
    n = 2166136261
    for ch in str(key).encode():
        n = (n ^ ch) * 16777619 & 0xffffffff
    return n


@lru_cache(maxsize=128)
def tile(key, w, h, beta=2.2, stretch=1.):
    """Vân nhiễu lặp liền mép, giá trị trải đều 0..1. stretch>1: vân kéo dài theo chiều ngang."""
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


@lru_cache(maxsize=256)
def rand(key, n, k):
    """Bảng n×k số 0..1 cố định theo khóa: mỗi hạt một hàng."""
    return np.random.default_rng(seed_of(key)).random((n, k))


def step(x, a, b):
    """Bậc mượt trên mảng: 0 khi x<=a, 1 khi x>=b."""
    q = np.clip((x - a) / (b - a), 0, 1)
    return q * q * (3 - 2 * q)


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


@contextmanager
def veil(g, x, y, w, h, q=.25, a=1.):
    """Bút trên giấy nháp nhỏ hơn q lần, xong thì phóng lên vùng (x, y, w, h) trong một lượt vẽ."""
    sw, sh = max(4, math.ceil(w * q)), max(4, math.ceil(h * q))
    s = skia.Surface(sw, sh)
    c = s.getCanvas()
    c.scale(sw / w, sh / h)
    c.translate(-x, -y)
    yield Pen(c, g.t, g.light, g.seed)
    g.c.drawImageRect(s.makeImageSnapshot(), skia.Rect.MakeXYWH(x, y, w, h), LIN, skia.Paint(Alphaf=clamp(a)))


def grain(img, x, y, kx, ky, c, a, mode=None):
    """Cọ tô bằng vân lặp ngang và dọc: một điểm vân rộng kx×ky, dịch (x, y)."""
    m = skia.Matrix()
    m.setScale(kx, ky)
    m.postTranslate(x, y)
    p = skia.Paint(Color=color(c, a), Shader=img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, LIN, m))
    if mode:
        p.setBlendMode(getattr(skia.BlendMode, 'k' + mode))
    return p


@lru_cache(maxsize=64)
def puff(key, c, lit, size=144, ragged=.75):
    """Cuộn khói/hơi mềm, trên sáng dưới tối."""
    n, n2 = tile(f'{key}a', size, size, 1.9), tile(f'{key}b', size, size, 2.6)
    y, x = np.mgrid[0:size, 0:size].astype(np.float32) / (size / 2) - 1 + 1 / size
    r = np.sqrt(x * x + y * y)
    a = step(1 - r - (n - .5) * ragged * np.clip(r * 1.6, 0, 1), .0, .72) * step(1 - r, 0, .18)
    k = np.clip(.5 - y * .42 - x * .15 + (n2 - .5) * .8, 0, 1)[..., None]
    return premul(a, np.asarray(rgb(c), np.float32) * (1 - k) + np.asarray(rgb(lit), np.float32) * k)


@lru_cache(maxsize=64)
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


def strokes(g, x0, y0, x1, y1, w, a, c):
    pts = [skia.Point(float(v), float(q)) for u in zip(x0, y0, x1, y1) for v, q in ((u[0], u[1]), (u[2], u[3]))]
    if pts:
        g.c.drawPoints(skia.Canvas.PointMode.kLines_PointMode, pts, g.stroke_paint(c, w, a))


def wob(t, p, f):
    """Dao động trơn, không lặp thấy được; nhận số hoặc mảng."""
    s = np.sin if isinstance(p, np.ndarray) or isinstance(t, np.ndarray) else math.sin
    return .58 * s(t * f + p) + .30 * s(t * f * 2.17 + p * 1.7) + .30 * s(t * f * .43 + p * 2.9)


def linear(p0, p1, colors, stops=None):
    return skia.GradientShader.MakeLinear([p0, p1], [color(c, a) for c, a in colors], stops)


# ================================================================ không khí
@asset('HC-VFX-001', 'Bụi lơ lửng trong tia sáng', era='ALL', basis='bụi trong luồng nắng xiên, quan sát chung', tags=('khong_khi',), at=(1060, 900), dur=6., look='cq_kho_thoc')
def dust_beam(g, dur=6., w=380, h=860, angle=30., n=150, strength=.62, c='#ffe7bd'):
    """Gốc ở giữa vệt sáng trên sàn; angle dương là nguồn sáng ở trên bên phải."""
    lean, t = math.tan(math.radians(angle)), g.t
    top = lean * h
    x0, x1 = min(0, top) - w * .8, max(0, top) + w * .8
    vein = alpha8(.45 + .55 * tile('beam', 192, 192, 1.8))
    with veil(g, x0, -h - 20, x1 - x0, h + 70) as p:
        for k, q in ((1., .55), (.62, .75)):
            path = line_path([(-w / 2 * k, 8), (w / 2 * k, 8), (top + w * .30 * k, -h), (top - w * .30 * k, -h)])
            paint = p.paint(c, 1., 16 + 14 * k)
            paint.setShader(linear((0, 0), (0, -h), [(c, strength * .30 * q), (c, strength * .62 * q), (c, strength * q)], [0, .45, 1]))
            p.c.drawPath(path, paint)
        box = skia.Rect.MakeLTRB(x0, -h - 20, x1, 50)
        p.c.drawRect(box, grain(vein, t * 11, -t * 7, 3.4, 5.2, '#ffffff', 1., 'DstIn'))
        p.c.drawRect(box, grain(vein, -t * 8 + 90, t * 5, 6.1, 7.3, '#ffffff', 1., 'DstIn'))
        p.ellipse(0, 8, w * .50, 17, c, outline=False, shade_k=0, alpha=strength * .34, blur=15)
    q = rand(f'{g.seed}bụi', n, 7)
    s = (q[:, 0] - t * .010 * (.4 + q[:, 3])) % 1.
    v = (q[:, 1] - .5) * 1.7 + .10 * wob(t, q[:, 2] * TAU, .5)
    inside = step(1.05 - np.abs(v) * 2, 0, .35)
    y = -s * h
    x = lean * s * h + v * w * (1 - .4 * s) + 14 * wob(t, q[:, 4] * TAU, .33)
    a = (.10 + .80 * inside) * (.45 + .55 * np.sin(t * (.5 + q[:, 5]) + q[:, 6] * TAU) ** 2) * step(s, 0, .06) * step(1 - s, 0, .08)
    big = q[:, 3] > .90
    motes(g, x[~big], y[~big], 1. + 2.1 * q[~big, 5] ** 2, a[~big], shade(c, .35))
    for i in np.nonzero(big)[0]:
        sprite(g, soft_dot(c), x[i], y[i], 7 + 9 * q[i, 5], a[i] * .42)


@asset('HC-VFX-002', 'Sương thấp trôi ngang', era='ALL', basis='sương mặt đất sáng sớm', tags=('khong_khi',), at=(960, 905), dur=8., bg='HC-BG-990', look='cq_som_mai')
def low_fog(g, dur=8., w=2700, h=330, density=.62, speed=24., c='#e4eaec', under=190):
    """Gốc ở giữa dải sương, sát sàn. speed là px/giây, âm thì trôi sang trái. under: phần sương tràn xuống dưới chân."""
    t, tall = g.t, h + under
    with veil(g, -w / 2, -h, w, tall, .2) as p:
        for i, (kx, ky, v, a, high) in enumerate(((7.2, 1., .55, .52, 1.), (10.5, .88, -.35, .60, .85), (5.6, .62, 1.25, .66, .6))):
            m = skia.Matrix()
            m.setScale(kx, tall * ky / 128)
            m.postTranslate((t * speed * v + i * 731) % (384 * kx), under - tall * ky)
            sh = _fog(i, high).makeShader(skia.TileMode.kRepeat, skia.TileMode.kDecal, LIN, m)
            p.c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h, w, tall), skia.Paint(Color=color(shade(c, -.12 + .10 * i), density * a * (.92 + .08 * math.sin(t * .3 + i * 2))), Shader=sh))


@lru_cache(maxsize=8)
def _fog(i, high):
    """Dải sương lặp ngang 384×128: đặc ở ngang mặt đất, đỉnh bồng theo vân, đáy tan dần."""
    n = tile(f'sương{i}', 384, 128, 2.25, 1.5)
    y = np.linspace(1, 0, 128, dtype=np.float32)[:, None]        # 1 ở đỉnh
    a = step(n * 1.25 - np.clip(y - .30, 0, 1) * high * 1.55 - .02, 0., 1.05) * step(y, 0., .34) * step(1 - y, 0., .2)
    return alpha8(a)


@asset('HC-VFX-003', 'Tuyết rơi thưa có chiều sâu', era='ALL', basis='tuyết rơi nhẹ, ba lớp gần xa', tags=('khong_khi',), screen=True, at=(0, 0), dur=6., bg='HC-BG-990', look='ww1_ben_cang')
def snow(g, dur=6., n=210, wind=.22, speed=1., size=1., alpha=1., c='#f4f7fb'):
    """wind: độ lệch ngang trên mỗi px rơi (âm là sang trái)."""
    t = g.t
    for i, (share, r0, r1, v, a, soft) in enumerate(((.60, .9, 1.7, 62, .55, 0), (.32, 1.9, 3.4, 118, .80, 0), (.08, 8., 17., 215, .42, 1))):
        m = max(1, round(n * share))
        q = rand(f'{g.seed}tuyết{i}', m, 6)
        fall = v * speed * (.75 + .5 * q[:, 2])
        y = (q[:, 1] * (H + 80) + t * fall) % (H + 80) - 40
        x = (q[:, 0] * (W + 160) + wind * t * fall * 1.6 + (10 + 9 * i) * wob(t, q[:, 3] * TAU, .8 + .5 * q[:, 4])) % (W + 160) - 80
        r = (r0 + (r1 - r0) * q[:, 5]) * size
        if soft:
            for j in range(m):
                sprite(g, soft_dot(c), x[j], y[j], r[j], a * alpha, rot=math.degrees(math.atan(wind)), sy=1.18)
        else:
            motes(g, x, y, r, a * alpha * (.6 + .4 * q[:, 4]), c, levels=3)


@asset('HC-VFX-004', 'Mưa xiên và vệt nước', era='ALL', basis='mưa rào nhẹ hắt xiên, nước bắn trên nền', tags=('khong_khi',), screen=True, at=(0, 0), dur=5., bg='HC-BG-990', look='ww2_pho_mua')
def rain(g, dur=5., n=300, slant=.20, ground=(850, 1075), speed=1., alpha=1., c='#cfdeea', splash=34, glass=0):
    """slant: lệch ngang trên mỗi px rơi. ground: dải mặt đất hứng nước (None để tắt). glass: số vệt nước chảy trên kính."""
    t = g.t
    for i, (share, length, v, w, a) in enumerate(((.52, 38, 900, 1.3, .36), (.34, 74, 1350, 2.1, .46), (.14, 140, 2100, 3.4, .32))):
        m = round(n * share)
        q = rand(f'{g.seed}mưa{i}', m, 4)
        tilt = slant * (1 + .10 * wob(t, .7 + i, .5))
        ln = length * (.7 + .6 * q[:, 3])
        y = (q[:, 1] * (H + 260) + t * v * speed * (.86 + .28 * q[:, 2])) % (H + 260) - 130
        x = (q[:, 0] * (W + 500)) % (W + 500) - 250 + tilt * (y - H / 2)
        strokes(g, x - tilt * ln, y - ln, x, y, w, a * alpha, c)
    if ground:
        y0, y1 = ground
        q = rand(f'{g.seed}bắn', splash, 5)
        per = .55 + .5 * q[:, 2]
        k = (t / per + q[:, 3]) % 1.
        turn = np.floor(t / per + q[:, 3])
        jump = np.modf(np.sin((turn + 1) * 12.9898 + q[:, 0] * 78.233) * 43758.5453)[0] % 1.
        v = q[:, 1] ** .8
        xs, ys = jump * W, y0 + (y1 - y0) * v
        for x, y, s, z in zip(xs, ys, k, .55 + .9 * v):
            rr = (5 + 30 * s) * z
            g.c.drawOval(skia.Rect.MakeLTRB(x - rr, y - rr * .30, x + rr, y + rr * .30), g.stroke_paint(c, 1.7 * z, .50 * (1 - s) ** 1.3 * alpha))
            if s < .5:
                hop = math.sin(math.pi * s * 2) * 17 * z
                for d in (-1, .2, 1.1):
                    g.c.drawCircle(float(x + d * 12 * z * s * 2), float(y - hop * (1.15 - .3 * abs(d))), 1.7 * z, g.paint(c, .65 * alpha))
        r = rand(f'{g.seed}loáng', 26, 4)      # vệt nước loáng trên nền ướt
        for x, u, s, p in r:
            y, ln = lerp(y0, y1, u), 30 + 80 * s
            sh = .5 + .5 * math.sin(t * (1.1 + s) + p * TAU)
            g.c.drawRect(skia.Rect.MakeXYWH(x * W, y, 3 + 5 * u, ln), skia.Paint(Shader=linear((0, y), (0, y + ln), [(c, 0), (c, .20 * sh * alpha), (c, 0)])))
    for i in range(glass):
        a, b, s, p = rand(f'{g.seed}kính', glass, 4)[i]
        x, v = 60 + a * (W - 120), 70 + 120 * s
        head = (b * 1500 + t * v) % 1500 - 200
        pts = [(x + 9 * wob(yy * .016, p * TAU, 1.), yy) for yy in np.linspace(head - 240 - 120 * s, head, 12)]
        g.curve(pts, 4.5, c, .20 * alpha)
        g.ellipse(*pts[-1], 6, 9, c, outline=False, shade_k=0, alpha=.45 * alpha)
        g.ellipse(pts[-1][0] - 2, pts[-1][1] - 3, 2, 3, '#ffffff', outline=False, shade_k=0, alpha=.7 * alpha)


@asset('HC-VFX-005', 'Khói ống khói bốc xa', era='ALL', basis='khói than ống khói nhà máy, đầu thế kỷ XX', tags=('khong_khi',), at=(860, 760), dur=9., bg='HC-BG-990', look='ww1_ben_cang')
def chimney(g, dur=9., h=470, wind=270, r=21, n=38, life=8.5, c='#3f3d43', lit='#97928f', alpha=.88):
    """Gốc ở miệng ống khói. h: độ cao tan hết; wind: độ dạt ngang lúc tan (âm là sang trái)."""
    t = g.t + life          # khói đã bốc sẵn từ trước khung đầu
    first, pad = math.floor((t - life) * n / life), r * 6
    x0, x1 = min(0, wind) - pad, max(0, wind) + pad
    with veil(g, x0, -h - pad, x1 - x0, h + pad + r * 1.5, .4) as p:
        for i in range(first, first + n + 1):
            age = (t - i * life / n) / life
            if not 0 <= age < 1:
                continue
            q = rand(f'{g.seed}khói', 64, 5)[i % 64]
            y = -h * (1 - (1 - age) ** 1.55)
            x = wind * age ** 1.7 + (6 + 46 * age) * wob(t * .5, q[0] * TAU + i * .11, .9) * .5
            rad = r * (.9 + 4.6 * age ** .85) * (.8 + .45 * q[1])
            sprite(p, puff(f'k{i % 5}', c, lit), x, y, rad, alpha * ease(age / .05) * (1 - age) ** 1.25, rot=q[2] * 360 + age * (90 * q[3] - 45), sy=.86)


@asset('HC-VFX-006', 'Hơi thở lạnh', era='ALL', basis='hơi thở ngưng thành sương khi trời rét', tags=('khong_khi',), at=(806, 640), dur=9., bg='HC-BG-990', look='ww1_lan_dem')
def breath(g, dur=7., facing=1, period=3.5, size=1.25, strength=.85, c='#dfe9f2', phase=0.):
    """Gốc ở miệng. facing: 1 nhìn phải, −1 nhìn trái. period: giây mỗi nhịp thở."""
    t = g.t + phase * period
    for turn in (math.floor(t / period), math.floor(t / period) - 1):
        for i in range(10):
            born = turn * period + .12 + i * .105
            age = (t - born) / 2.1
            if born < 0 or not 0 < age < 1:
                continue
            q = rand(f'{g.seed}thở', 60, 4)[(turn * 10 + i) % 60]
            push = 1 - (1 - age) ** 2.4
            x = facing * (9 + (76 + 34 * q[0]) * push) * size
            y = (4 - 30 * age ** 1.4 - 10 * age * i / 9 + 6 * (q[1] - .5)) * size
            rad = (7 + 40 * age ** .75) * (.8 + .4 * q[2]) * size
            sprite(g, puff(f'h{i % 4}', c, '#ffffff', 96, .55), x, y, rad, strength * .40 * ease(age / .14) * (1 - age) ** 1.35, rot=q[3] * 360 + facing * 60 * age, sy=.84)


@asset('HC-VFX-007', 'Tàn lửa bay lên từ lò', era='ALL', basis='tàn than hồng bay theo khí nóng', tags=('lua',), at=(1130, 880), dur=5., look='ww1_lan_dem')
def embers(g, dur=5., n=80, w=120, h=560, wind=.12, glow=.55, c='#ffd58a', deep='#ff6a22'):
    """Gốc ở miệng lò. w: bề ngang miệng lò, h: độ cao tàn bay tới."""
    t = g.t
    f = .82 + .18 * wob(t, 1.3, 5.)
    g.glow(0, -10, w * 1.7, deep, glow * .75 * f, sy=.72)
    g.glow(0, -4, w * .8, c, glow * .7 * f, sy=.55)
    q = rand(f'{g.seed}tàn', n, 7)
    life = 1.7 + 2.0 * q[:, 0]

    def where(tt):
        age = (tt / life + q[:, 1]) % 1.
        rise = 1 - (1 - age) ** 1.5
        x = (q[:, 2] - .5) * w * (1 - .3 * age) + (10 + 70 * rise) * wob(tt, q[:, 3] * TAU, 1.5) + wind * h * rise
        return age, x, -h * rise * (.45 + .55 * q[:, 4])
    age, x, y = where(t)
    _, x2, y2 = where(t - .030)
    ok = np.abs(y - y2) < 60
    twinkle = .55 + .45 * np.sin(t * (9 + 8 * q[:, 5]) + q[:, 6] * TAU)
    a = step(age, 0, .06) * step(1 - age, 0, .45) * twinkle
    r = 1.1 + 2.1 * q[:, 5]
    motes(g, x, y, r * 3.6, a * .26, deep, levels=3, sizes=2)
    hot = age < .45
    for sel, col in ((hot & ok, c), (~hot & ok, deep)):
        for lo, hi in ((0., .5), (.5, 1.1)):
            s = sel & (a >= lo) & (a < hi)
            strokes(g, x2[s], y2[s], x[s], y[s], 3.4 if hi > 1 else 2.4, .95 if hi > 1 else .45, col)


LEAVES = ([(0, -1), (.42, -.45), (.34, .25), (0, .72), (-.34, .25), (-.42, -.45)],
          [(0, -1), (.22, -.5), (.62, -.42), (.36, 0), (.5, .42), (0, .62), (-.5, .42), (-.36, 0), (-.62, -.42), (-.22, -.5)],
          [(0, -1), (.25, -.3), (.22, .4), (0, .85), (-.22, .4), (-.25, -.3)])


@asset('HC-VFX-008', 'Lá khô cuốn theo gió', era='ALL', basis='lá rụng cuối thu', tags=('khong_khi',), at=(960, 900), dur=6.)
def leaves(g, dur=6., n=20, w=2300, h=560, wind=230., size=20., palette=('#a4622c', '#c08a3c', '#7d4a2a', '#8f7a3a')):
    """Gốc ở giữa vùng gió, sát đất. wind px/giây, âm thì cuốn sang trái."""
    t, d = g.t, 1 if wind >= 0 else -1
    for i, q in enumerate(rand(f'{g.seed}lá', n, 8)):
        low = i % 3 == 0                    # một phần ba lướt sát đất
        v = abs(wind) * (.62 + .7 * q[0]) * (.7 if low else 1.)
        run = q[1] * w + v * t + 60 * wob(t, q[2] * TAU, .9)
        x = d * (run % w - w / 2)
        if low:
            y = -5 - 46 * abs(math.sin(run * .011 + q[3] * TAU)) ** 2.4
        else:
            y = -h * (.16 + .72 * q[3]) + 62 * math.sin(run * .0062 + q[4] * TAU) + 24 * wob(t, q[5] * TAU, 1.7)
        s = size * (.7 + .8 * q[6]) * (.85 if low else 1.)
        turn = run * (.9 if low else .55) + q[7] * 360
        flip = math.cos(run * .019 + q[5] * TAU)
        flat = math.copysign(max(.16, abs(flip)), flip)
        edge = ease(clamp(min(run % w, w - run % w) / 90))
        base = palette[i % len(palette)]
        with g.at(x, y, rot=turn * d, scale=s, sy=s * flat):
            g.poly(LEAVES[i % 3], base if flip > 0 else shade(base, -.30), outline=shade(base, -.6), smooth=i % 3 != 1, shade_k=.16, alpha=edge, width=.09)
            g.line([(0, -.8), (0, 1.05)], .075, shade(base, -.55), edge)


@asset('HC-VFX-009', 'Mạt tre rơi khỏi lưỡi khắc', era='ALL', basis='khắc chữ trên thẻ tre, vụn gọt cuộn lại', tags=('ban_tay',), at=(1010, 610), dur=5., look='cq_kho_thoc')
def shavings(g, dur=5., rate=1.6, facing=1, ground=230, size=1.5, keep=34, c='#ead9a0', skin='#a89a58'):
    """Gốc ở mũi dao. ground: khoảng rơi xuống mặt bàn. rate: số nhát mỗi giây. Vụn đã rơi nằm lại."""
    t, G = g.t, 980.
    q = rand(f'{g.seed}mạt', 160, 8)
    last = int(t * rate)
    items = [(k, j) for k in range(max(0, last - keep // 2), last + 1) for j in range(2 + k % 2)]
    for k, j in items:
        e = q[(k * 3 + j) % 160]
        age = t - k / rate - j * .05
        if age <= 0:
            continue
        vx, vy = facing * (20 + 250 * e[0] ** 1.4) * (1 if e[1] > .22 else -.45), -(110 + 150 * e[2])
        far = ground + 34 * (e[3] - .3)
        land = (-vy + math.sqrt(vy * vy + 2 * G * far)) / G
        a = min(age, land)
        x, y = vx * a + (9 * wob(a, e[4] * TAU, 7.)), vy * a + G * a * a / 2
        if age > land:                      # nảy nhẹ rồi nằm yên
            b = age - land
            x += vx * .10 * (1 - math.exp(-b * 7))
            y -= 14 * e[5] * abs(math.sin(b * 11)) * math.exp(-b * 7)
        spin = e[6] * 360 + 520 * (e[7] - .5) * min(age, land + .15)
        s, turns, kind = (8 + 9 * e[5]) * size, .8 + .9 * e[2], (k * 3 + j) % 4
        us = np.linspace(0, 1, 15)
        if kind == 3:               # dăm thẳng hơi vênh
            pts = [(s * 2.4 * (u - .5), s * .5 * math.sin(u * 2.6)) for u in us[::3]]
        else:                       # phoi cuộn: vòng lò xo kéo giãn, đuôi duỗi ra
            pts = [(math.cos(u * turns * TAU) * s * (1 - .62 * u) + s * 1.7 * u * u, math.sin(u * turns * TAU) * s * (1 - .62 * u) * .85) for u in us]
        flat = 1 - .48 * ease((age - land) / .14)       # nằm bẹp xuống mặt bàn
        with g.at(x, y, sy=flat), g.at(0, 0, rot=spin, scale=ease(age / .10)):
            g.curve(pts, 5.0 * size, shade(skin, -.62))
            g.curve(pts, 3.1 * size, c if kind != 1 else shade(skin, .30))
            g.curve(pts[:len(pts) // 2], 1.2 * size, shade(c, .5), .8)
    for k in range(max(0, last - 2), last + 1):     # bụi tre mịn theo từng nhát
        age = t - k / rate
        e = q[(k * 7) % 100:(k * 7) % 100 + 22]
        life = .55 + .5 * e[:, 0]
        u = np.clip(age / life, 0, 1)
        x, y = facing * (90 * e[:, 1] - 14) * u, -70 * e[:, 2] * u + 250 * (u * life) ** 2
        motes(g, x, np.minimum(y, ground), (.9 + 1.4 * e[:, 3]) * size, .9 * (1 - u) * (u > 0), c, levels=3, sizes=2)


@asset('HC-VFX-010', 'Tro mỏng bay ngang chân trời', era='ALL', basis='tro nhẹ bay sau đám cháy xa, không cảnh cháy', tags=('khong_khi',), at=(960, 660), dur=7., bg='HC-BG-990', look='cq_ngay_gio')
def ash(g, dur=7., n=120, w=2500, h=520, wind=46., haze=.40, c='#4a4548', pale='#b9b1a8'):
    """Gốc ở giữa đường chân trời, tro bay trong dải cao h phía trên."""
    t = g.t
    vein = alpha8(step(tile('tro', 256, 64, 2.4, 2.6), .22, 1.05) * np.sin(np.linspace(0, math.pi, 64))[:, None] ** 2.2)
    with veil(g, -w / 2, -h, w, h, .2) as p:
        for i, (ky, y, v, a) in enumerate(((4.9, -.66, .8, 1.), (3.4, -.98, 1.5, .7))):
            m = skia.Matrix()
            m.setScale(8.6 - 2 * i, ky)
            m.postTranslate((t * wind * v + 500 * i) % 4000, y * h)
            p.c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h, w, h), skia.Paint(Color=color(c, haze * a), Shader=vein.makeShader(skia.TileMode.kRepeat, skia.TileMode.kDecal, LIN, m)))
    d = 1 if wind >= 0 else -1
    for i, q in enumerate(rand(f'{g.seed}tro', n, 8)):
        run = q[0] * w + abs(wind) * (.6 + 1.3 * q[1]) * t
        x = d * (run % w - w / 2) + 16 * wob(t, q[2] * TAU, .9)
        drop = (q[3] * h + t * (9 + 13 * q[4])) % h
        y = -h + drop + 12 * wob(t, q[5] * TAU, 1.3)
        s = 1.9 + 5.6 * q[6] ** 2.
        a = .85 * ease(min(drop, h - drop) / 70) * ease(min(run % w, w - run % w) / 120)
        flat = max(.18, abs(math.cos(t * (1.2 + 2 * q[7]) + q[2] * TAU)))
        with g.at(x, y, rot=q[5] * 360 + t * 50 * (q[4] - .5), scale=s, sy=s * flat):
            g.c.drawPath(line_path([(-1, -.4), (.1, -.9), (1, -.1), (.4, .8), (-.7, .6)]), g.paint(pale if i % 3 == 0 else c, a))


@asset('HC-VFX-011', 'Hơi nước từ nồi, bát', era='ALL', basis='hơi nước nóng bốc từ bát cháo', tags=('ban_tay',), at=(1080, 800), dur=6., look='cq_kho_thoc')
def steam(g, dur=6., w=92, h=270, strength=.62, ribbons=6, wind=.10, c='#f6f1e7'):
    """Gốc ở giữa miệng nồi. w: bề ngang miệng nồi, h: độ cao tan hết."""
    t = g.t
    vein = alpha8(.30 + .70 * tile('hơi', 128, 128, 1.7))
    q = rand(f'{g.seed}hơi', ribbons, 5)
    span = w * 2.6 + abs(wind) * h * 2
    with veil(g, -span / 2, -h - 12, span, h + 24, .5) as p:
        for i in range(ribbons):
            breathe = .60 + .40 * math.sin(t * (.55 + .4 * q[i, 0]) + q[i, 1] * TAU)
            tall = h * (.62 + .38 * q[i, 2])
            x0 = ((i + .5) / ribbons - .5) * w * .8
            pts = []
            for u in np.linspace(0, 1, 9):
                pts.append((x0 * (1 - .35 * u) + (4 + 30 * u) * math.sin(u * 5.2 - t * (1.5 + .5 * q[i, 3]) + q[i, 4] * TAU) + wind * h * u * u, -tall * u))
            paint = p.stroke_paint(c, 1, 1., 5.)
            sh = linear((0, 0), (0, -tall), [(c, 0), (c, strength * breathe), (c, strength * .55 * breathe), (c, 0)], [0, .16, .55, 1])
            paint.setShader(sh)
            for width, a in ((w * .30, .55), (w * .12, 1.)):
                paint.setStrokeWidth(width)
                paint.setAlphaf(a)
                p.c.drawPath(smooth_path(pts), paint)
        p.c.drawRect(skia.Rect.MakeXYWH(-span / 2, -h - 12, span, h + 24), grain(vein, 6 * math.sin(t * .4), -t * 52, 1.3, 2.4, '#ffffff', 1., 'DstIn'))


# ================================================================ ánh sáng
@asset('HC-VFX-012', 'Quầng sáng xa nhấp nháy sau đường chân trời', era='ALL', basis='ánh chớp xa phản lên mây, chỉ thấy quầng', tags=('anh_sang',), at=(960, 700), dur=6., bg='HC-BG-990', look='cq_dem_vay')
def far_flashes(g, dur=6., w=2300, h=460, rate=.95, strength=1., c='#ffb27c', cloud='#8f7f8c', flashes=None):
    """Gốc ở giữa đường chân trời, chỉ vẽ phía trên. flashes: [(giây, x, độ mạnh)] nếu muốn đặt nhịp bằng tay."""
    t = g.t
    if flashes is None:
        q = rand(f'{g.seed}chớp', 64, 4)
        now = int(t * rate)
        flashes = [((i + .75 * q[i % 64, 0]) / rate, (q[i % 64, 1] - .5) * w * .72, .45 + .55 * q[i % 64, 2]) for i in range(max(0, now - 4), now + 1)]
    lit = []
    for t0, x, k in flashes:
        s = t - t0
        if s > 0:
            pulse = sum(b * ease((s - d) / .07) * math.exp(-max(0., s - d) * 3.4) for d, b in ((0, .8), (.19, 1.), (.46, .45)))
            lit.append((x, k * min(1.2, pulse) * strength))
    vein = alpha8(step(tile('mây', 256, 128, 1.9, 2.2), .25, .95))
    with veil(g, -w / 2, -h, w, h, .2) as p:
        p.vgrad(-w / 2, -h, w, h, [c, c], alpha=.0)
        for x, k in lit:
            if k > .01:
                p.glow(x, 6, h * 1.05, c, .62 * k, 'SrcOver', sy=.62)
                p.glow(x, 6, h * .42, shade(c, .55), .75 * k, 'SrcOver', sy=.42)
        for x, k in lit:            # bụng mây ăn sáng
            if k > .01:
                sh = skia.Shaders.Blend(skia.BlendMode.kDstIn, skia.GradientShader.MakeRadial((x, -h * .52), h * .95, [color(cloud, .85 * k), color(cloud, 0)], None),
                                        grain(vein, t * 5, -h, 6., 3.4, '#ffffff', 1.).getShader())
                p.c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h, w, h), skia.Paint(Shader=sh))
    top = max((k for _, k in lit), default=0.)
    if top > .02:
        for x, k in lit:            # gờ đất hắt sáng, tan dần về hai bên
            if k > .02:
                sh = linear((x - w * .30, 0), (x + w * .30, 0), [(c, 0), (c, .5 * min(1., k)), (c, 0)], [0, .5, 1])
                g.c.drawRect(skia.Rect.MakeXYWH(x - w * .30, -2, w * .60, 3), skia.Paint(Shader=sh, AntiAlias=True))


@asset('HC-VFX-013', 'Đèn khẩn cấp yếu dần rồi sáng lại', era='ALL', basis='đèn khẩn cấp hầm ga, hư cấu', tags=('anh_sang',), screen=True, at=(0, 0), dur=6., look='ww3_ga_dem')
def emergency(g, dur=6., keys=((0., 1.), (1.6, .55), (2.6, .10), (3.6, .06), (5.0, 1.)), x=960., y=90., reach=1180., c='#ffb14a', dark='#04060b', lamps=()):
    """keys: danh sách (giây, độ sáng 0..1). (x, y): chỗ dãy đèn trên khung. lamps: [(x, y)] bóng đèn cần thấy quầng."""
    b = _level(keys, g.t)
    b = clamp(b * (1 - .07 * (1 - b) * (1 + wob(g.t, .4, 23.)) - .02 * (1 + wob(g.t, 2., 9.))))
    near, far = lerp(.74, .0, b ** .75), lerp(.965, .40, b ** .85)
    with veil(g, 0, 0, W, H, .2) as p:
        rad = reach * (.55 + .55 * b)
        sh = skia.GradientShader.MakeRadial((x, y), rad, [color(dark, near), color(dark, lerp(near, far, .55)), color(dark, far)], [0, .55, 1])
        p.c.drawRect(FULL, skia.Paint(Shader=sh, Dither=True))
        p.glow(x, y, reach * .95, c, .30 * b ** .6 + .05, 'SrcOver')
    for lx, ly in lamps:
        g.glow(lx, ly, 150, c, .20 + .55 * b)
        g.ellipse(lx, ly, 13, 9, shade(c, .5 * b - .3), outline=False, shade_k=0, alpha=.35 + .65 * b)


def _level(keys, t):
    keys = sorted((float(a), float(b)) for a, b in keys)
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(a, b, ease((t - t0) / max(1e-6, t1 - t0)))
    return keys[-1][1]


@asset('HC-VFX-014', 'Ánh đèn dầu chập chờn phủ cảnh', era='ALL', basis='đèn dầu, đèn mỡ một ngọn', tags=('anh_sang',), screen=True, at=(0, 0), dur=5.)
def oil_light(g, dur=5., x=1060., y=560., reach=900., amount=1., c='#ff9d45', dark='#0a0510', gust=1.):
    """(x, y): ngọn đèn trên khung. gust: độ chao của lửa; amount: độ đậm toàn hiệu ứng."""
    t = g.t
    f = 1 + gust * (.10 * wob(t, .3, 6.1) + .06 * wob(t, 2.1, 13.7) - .16 * ease(wob(t, 4.4, 1.15) * 1.6 - .55))
    cx, cy = x + 13 * gust * wob(t, 1.1, 3.1), y + 7 * gust * wob(t, 3.3, 4.3)
    r = reach * (.72 + .28 * f)
    with veil(g, 0, 0, W, H, .2) as p:
        sh = skia.GradientShader.MakeRadial((cx, cy), r, [color(dark, 0), color(dark, .10 * amount), color(dark, .46 * amount), color(dark, .66 * amount)], [0, .30, .74, 1.])
        p.c.drawRect(FULL, skia.Paint(Shader=sh, Dither=True))
        p.glow(cx, cy, r * .82, c, .27 * amount * f, 'SrcOver')
        p.glow(cx, cy, r * .26, shade(c, .35), .22 * amount * f, 'SrcOver')
        for i in range(3):          # bóng dài đung đưa ngược theo ngọn lửa
            u = rand('bóng', 3, 3)[i]
            ang = u[0] * TAU + .07 * gust * wob(t, u[1] * TAU, 2.4)
            d0, d1, wd = r * .50, r * 1.5, .10 + .08 * u[2]
            path = line_path([(cx + math.cos(ang + s * wd * .5) * d0, cy + math.sin(ang + s * wd * .5) * d0) for s in (-1, 1)]
                             + [(cx + math.cos(ang + s * wd) * d1, cy + math.sin(ang + s * wd) * d1) for s in (1, -1)])
            p.c.drawPath(path, p.paint(dark, .17 * amount, 26))


@asset('HC-VFX-015', 'Tia sáng xiên qua khe ván', era='ALL', basis='nắng lọt khe vách gỗ kho, lán', tags=('anh_sang',), at=(900, 905), dur=7.)
def slats(g, dur=7., n=7, w=900, h=820, angle=26., strength=.42, c='#ffe2a8', dust=60):
    """Gốc ở giữa các vệt nắng trên sàn; angle dương là nắng từ phía trên bên phải."""
    t, lean = g.t, math.tan(math.radians(angle))
    top = lean * h
    x0, x1 = min(0, top) - w * .62, max(0, top) + w * .62
    vein = alpha8(.35 + .65 * tile('khe', 160, 160, 1.7))
    q = rand(f'{g.seed}khe', n, 4)
    beams = []
    for i in range(n):
        x = ((i + .5) / n - .5) * w + (q[i, 0] - .5) * w / n * .7
        beams.append((x, 9 + 26 * q[i, 1] ** 1.5, .5 + .5 * q[i, 2]))
    with veil(g, x0, -h, x1 - x0, h + 46, .3) as p:
        for i, (x, b, k) in enumerate(beams):
            k *= strength * (.86 + .14 * math.sin(t * .37 + q[i, 3] * TAU))
            paint = p.paint(c, 1., 5.)
            paint.setShader(linear((0, 0), (0, -h), [(c, k * .30), (c, k * .62), (c, k)], [0, .5, 1]))
            p.c.drawPath(line_path([(x - b, 6), (x + b, 6), (x * .94 + top + b * .42, -h), (x * .94 + top - b * .42, -h)]), paint)
        p.c.drawRect(skia.Rect.MakeLTRB(x0, -h, x1, 46), grain(vein, t * 13, -t * 6, 3.3, 4.6, '#ffffff', 1., 'DstIn'))
        for x, b, k in beams:       # vệt nắng nằm trên sàn
            p.c.drawPath(line_path([(x - b, -4), (x + b, -4), (x + b * 1.3 - lean * 46, 38), (x - b * 1.3 - lean * 46, 38)]), p.paint(c, k * strength * 1.25, 3.))
    e = rand(f'{g.seed}bụi khe', dust, 6)
    pick = (e[:, 0] * n).astype(int)
    bx, bb = np.array([q_[0] for q_ in beams])[pick], np.array([q_[1] for q_ in beams])[pick]
    s = (e[:, 1] + t * .012 * (e[:, 2] - .3)) % 1.
    off = (e[:, 3] - .5) * 2.4 + .5 * wob(t, e[:, 4] * TAU, .6)
    motes(g, bx + top * s + off * bb, -s * h, 1 + 1.6 * e[:, 5] ** 2, .95 * step(1.2 - np.abs(off), 0, .5) * (.4 + .6 * np.sin(t * .9 + e[:, 4] * 9) ** 2) * step(s, 0, .05), shade(c, .4))


@asset('HC-VFX-016', 'Bụi rơi từ trần khi mặt đất rung', era='ALL', basis='vữa, bụi trần rơi khi có chấn động xa', tags=('khong_khi',), at=(960, 235), dur=5.)
def ceiling_dust(g, dur=5., w=1250, h=670, hits=(0., 2.1), spouts=8, strength=1., c='#d3c6ab', dark='#8f8269'):
    """Gốc ở giữa trần. h: khoảng từ trần xuống sàn. hits: các mốc rung (giây)."""
    t, G = g.t, 720.
    waves = [(i, t - t0) for i, t0 in enumerate(hits) if 0 < t - t0 < 5.5]
    if not waves:
        return
    with veil(g, -w / 2 - 170, -20, w + 340, h + 60, .28) as p:      # màn bụi mịn sà xuống sau
        for i, s in waves:
            for j, q in enumerate(rand(f'{g.seed}trần{i}', spouts, 6)):
                x0 = ((j + .5) / spouts - .5) * w + (q[0] - .5) * w / spouts
                for k, e in enumerate(rand(f'{g.seed}màn{i}{j}', 9, 4)):
                    b = s - .10 * q[2] - k * .11 * (.5 + .9 * q[3])
                    u = b / (2.6 + 1.3 * e[0])
                    if 0 < u < 1:
                        y = min(h * .95, 16 + (130 + 140 * e[1]) * b)
                        sprite(p, puff(f't{k % 4}', dark, c, 112, .6), x0 + (e[2] - .5) * 46 + 20 * wob(t, e[3] * TAU, .6), y, 26 + 104 * u ** .7,
                               .62 * strength * (.45 + .55 * q[1]) * ease(u / .22) * (1 - u) ** 1.2, rot=e[3] * 360, sy=1.35)
    for i, s in waves:
        for j, q in enumerate(rand(f'{g.seed}trần{i}', spouts, 6)):
            x0 = ((j + .5) / spouts - .5) * w + (q[0] - .5) * w / spouts
            power, pour = strength * (.45 + .55 * q[1]), .5 + .9 * q[3]
            e = rand(f'{g.seed}hạt{i}{j}', 34, 5)
            age = s - .10 * q[2] - e[:, 0] ** 1.6 * pour
            on = age > 0
            if not on.any():
                continue
            y = np.minimum(G * age * age / 2 * (.55 + .6 * e[:, 1]) + 18 * age, h + 9 * (e[:, 2] - .5))
            rest = y >= h - 5
            x = x0 + (e[:, 2] - .5) * (10 + 26 * np.sqrt(np.clip(age, 0, 2)))
            tail = np.clip(G * np.clip(age, 0, 1) * .03, 0, 15)
            f = on & ~rest
            strokes(g, x[f] + 1.5 * (e[f, 3] - .5), y[f] - tail[f], x[f], y[f] + 2, 1.7, .30 * power, c)       # vệt ngắn, mờ: bụi vữa chứ không phải giọt nước
            motes(g, x[on], y[on], .9 + 1.7 * e[on, 4] ** 2, power * (.95 - .5 * e[on, 3]) * np.where(rest[on], np.clip(1 - (s - 1.6) * .3, 0, 1), 1), c, levels=2, sizes=2)


@asset('HC-VFX-017', 'Sóng nhiễu dây thoại chạy ngang khung', era='ALL', basis='tiếng nhiễu đường dây vẽ thành sóng, cách điệu', tags=('do_hoa',), screen=True, at=(0, 0), dur=4., look='ww3_ga_dem')
def line_noise(g, dur=4., y=540., amp=120., level=1., facing=1, speed=.55, c='#a8ecff', echo='#ffb667', width=3.4):
    """level 0..1: độ gắt của nhiễu (0 còn sóng êm). facing: chiều tín hiệu chạy."""
    t = g.t
    x = np.linspace(-20, W + 20, 420)
    u = x / W if facing > 0 else 1 - x / W

    def wave(lag, k):
        tt, env = t - lag, .10 + .05 * np.sin(u * 7 - t * 1.3)
        for i in range(3):          # gói tín hiệu lướt qua khung
            head = ((tt * speed + i * .39) % 1.34) - .17
            env = env + (.95 - .22 * i) * np.exp(-((u - head) / (.085 + .035 * i)) ** 2)
        calm = np.sin(u * 62 - tt * 19) + .45 * np.sin(u * 23 - tt * 8 + 1)
        rough = wob(u * 260 - tt * 34, np.full_like(u, 1.7), 1.) + .8 * np.sin(u * 410 + 9 * np.sin(u * 37 - tt * 11))
        return y + k * amp * env * ((1 - .62 * level) * calm + .85 * level * rough) * .62

    def trace(lag, k, col, w, a, blur=0.):
        g.c.drawPath(line_path(list(zip(x.tolist(), wave(lag, k).tolist())), False), g.stroke_paint(col, w, a, blur))
    trace(.10, .82, echo, width * .8, .34)
    trace(.05, 1.12, c, width * .8, .28)
    trace(0, 1., c, width * 4.6, .16)
    trace(0, 1., shade(c, .5), width, .95)
    e = rand(f'{g.seed}lách tách', 40, 4)
    live = np.modf(e[:, 0] + t * (1.4 + e[:, 1]))[0]
    a = step(.24 - live, 0, .24) * level
    xs = np.modf(e[:, 2] + np.floor(e[:, 0] + t * (1.4 + e[:, 1])) * .6180)[0] * W
    ys = y + (e[:, 3] - .5) * amp * 2.3
    for i in np.nonzero(a > .05)[0]:
        g.line([(xs[i], ys[i]), (xs[i] + 14 + 34 * e[i, 1], ys[i])], 2.4, c, .55 * float(a[i]), cap='butt')


# ================================================================ mực, chữ, màu vẽ
@lru_cache(maxsize=32)
def bleed_field(key, size, drops, rough=.34):
    """Thời điểm mực loang tới từng điểm (0 sớm … 1 muộn). drops: ((x, y, tốc độ, trễ), ...) theo tọa độ 0..1."""
    w, h = size
    y, x = np.mgrid[0:h, 0:w].astype(np.float32) / h
    n = tile(f'{key}r', w, h, 2.5) - .5            # thùy lớn, tròn
    vein = np.abs(tile(f'{key}g', w, h, 2.05) - .5) * 2     # gân: chỗ mực chạy trước thành tua
    fine = tile(f'{key}f', w, h, 1.5) - .5
    f = np.full((h, w), 9., np.float32)
    for i, (dx, dy, v, late) in enumerate(drops):
        ang = np.arctan2(y - dy, x - dx * w / h)
        spoke = .05 * np.sin(ang * 3 + dx * 40) + .035 * np.sin(ang * 7 + dy * 70)
        d = np.sqrt((x - dx * w / h) ** 2 + (y - dy) ** 2)
        out = np.clip(d * 4.5, 0, 1)
        f = np.minimum(f, (d * (1 + spoke) + rough * out * (.46 * n + .17 * (vein - .3)) + .020 * fine * out) / v + late)
    return f


@asset('HC-VFX-018', 'Mực loang trên giấy', era='ALL', basis='mực nước thấm giấy thô', tags=('muc',), at=(960, 600), dur=5.)
def ink_bleed(g, dur=5., w=820, h=560, grow=3.6, drops=((.42, .46, 1., 0.), (.66, .64, .62, .14), (.24, .74, .42, .30), (.78, .26, .36, .36)), reach=.46, c='#1a1420', wash='#3b4a78', paper='#eaddc0'):
    """Gốc ở giữa tờ giấy. drops: (x, y, tốc độ, trễ) theo khổ giấy 0..1. grow: giây loang hết. paper=None khi giấy đã có sẵn trong cảnh."""
    if paper:
        sheet = _sheet(w, h, paper)
        g.c.drawImageRect(sheet, skia.Rect.MakeXYWH(-w / 2 - 16, -h / 2 - 16, w + 32, h + 32), LIN, skia.Paint())
    k = 1 - (1 - clamp(g.t / grow)) ** 2.1
    sw, sh = round(w * .5), round(h * .5)
    f = bleed_field('mực', (sw, sh), tuple(tuple(q) for q in drops))
    u = k * reach + .004 * min(g.t, 6.)
    fibre, pool = tile('thớ', sw, sh, 1.3, 3.) - .5, tile('đọng', sw, sh, 2.6) - .5
    body = step(u - f - .012 * fibre, 0, .020)
    rim = step(u - f, .0, .014) * (1 - step(u - f, .012, .060))      # viền đọng mực đậm hơn
    halo = step(u + .012 + .055 * k - f + .035 * fibre, 0, .075) * ease(k * 3)
    y, x = np.mgrid[0:sh, 0:sw]
    edge = np.clip(np.minimum(np.minimum(x, sw - 1 - x), np.minimum(y, sh - 1 - y)) / 7., 0, 1)
    a = np.clip(np.maximum(halo * .34, body * (.93 + .05 * fibre + .07 * rim)), 0, 1) * edge
    mixk = np.clip(body, 0, 1)[..., None]
    deep = np.clip(.36 + pool * .55 - rim * .5, 0, .6)[..., None]          # giữa vệt loáng xanh nhẹ, viền sẫm
    col = np.asarray(rgb(wash), np.float32) * (1 - mixk) + (np.asarray(rgb(c), np.float32) * (1 - deep) + np.asarray(rgb(wash), np.float32) * deep * .8) * mixk
    g.c.drawImageRect(premul(a.astype(np.float32), col.astype(np.float32)), skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), LIN, skia.Paint())
    shine = clamp(1 - g.t / grow) * .20
    if shine > .01:
        x0, y0 = (drops[0][0] - .5) * w, (drops[0][1] - .5) * h
        g.ellipse(x0 - 12, y0 - 16, 34 * k + 5, 13 * k + 3, '#c9d6ff', outline=False, shade_k=0, alpha=shine, blur=5)


@lru_cache(maxsize=8)
def _sheet(w, h, c):
    s = skia.Surface(w + 32, h + 32)
    p = Pen(s.getCanvas(), outline=2.)
    rnd = p.rng('mép giấy')
    pts = [(16 + w * i / 12, 16 + rnd.uniform(-3, 3)) for i in range(13)] + [(16 + w + rnd.uniform(-3, 3), 16 + h * i / 8) for i in range(1, 9)]
    pts += [(16 + w * (1 - i / 12), 16 + h + rnd.uniform(-3, 3)) for i in range(1, 13)] + [(16 + rnd.uniform(-3, 3), 16 + h * (1 - i / 8)) for i in range(1, 8)]
    p.c.drawPath(line_path([(x + 5, y + 9) for x, y in pts]), p.paint('#1a1210', .40, 6))
    path = line_path(pts)
    p.path(path, c, outline=shade(c, -.45), shade_k=0)
    p.c.clipPath(path, skia.ClipOp.kIntersect, True)
    p.c.drawRect(skia.Rect.MakeWH(w + 32, h + 32), grain(alpha8(tile('giấy', 256, 256, 1.1)), 0, 0, 2.2, 2.2, '#7a5b34', .20))
    p.vgrad(0, 0, w + 32, h + 32, ['#ffffff', '#ffffff', '#8a6a40'], alpha=.12)
    for y in range(3):
        p.line([(16, 16 + h * (y + 1) / 4), (16 + w, 16 + h * (y + 1) / 4 + 2)], 1.6, shade(c, -.25), .30)
    return s.makeImageSnapshot()


@asset('HC-VFX-019', 'Dòng chữ viết tay hiện dần theo nét', era='ALL', basis='chữ quốc ngữ viết bút sắt, phông EB Garamond nghiêng', tags=('muc', 'chu'), screen=True, at=(640, 300), dur=7., look='ww1_lan_dem')
def handwriting(g, dur=7., lines=('Mẹ ơi, con vẫn khỏe.', 'Dạo này con tập viết, chữ còn xấu,', 'mẹ đừng cười.'), size=78, speed=15., gap=1.5, pause=.35, c='#f6ecd6', halo=.55, align='left', nib=True,
                vung=0., tay=None, giay=None, cho=.15, moc=(), ten='Thìn', ngay=('24', '29'), thang='tháng Tư 1917', khoanh=False):
    """Gốc ở đầu chân dòng thứ nhất. speed: chữ mỗi giây; pause: nghỉ giữa hai dòng.
    Viết lên giấy sáng thì dùng c='#2a2230', halo=0. align='center' để mỗi dòng cân quanh gốc.

    Cận giấy tờ (đều tiền định theo g.t):
    vung: 0..1 độ vụng, chữ viết từng nét run, lệch dòng. tay: 'lanh' | 'gam', bàn tay cầm bút sắt chạy đúng theo nét đang viết, xong thì nhấc ra. cho: giây chờ trước nét đầu.
    giay: tự vẽ nền kín khung 1920x1080, khi đó gọi với screen=True và để x, y mặc định:
      'thu'    một tờ thư phủ khung, `lines` viết trên đó (speed lớn: chữ đã viết sẵn);
      'hai_to' giấy báo tử cạnh lá thư, cùng `ten`, `ngay` khác nhau; moc = (giây khoanh ngày trái, giây khoanh ngày phải);
      'dau'    lá thư nằm trên bàn, tay cầm con dấu; moc = (giây con dấu chạm giấy,). khoanh=True: đúng tờ thư bên phải của 'hai_to', còn dòng ngày và vòng khoanh xanh."""
    if vung or tay or giay:
        ink_, skin_ = '#1b1512', dict(lanh='#e8c79c', gam='#efcda2', duyet='#ecd2b8')
        cloth = dict(lanh=('#a08c5e', '#8f7c52'), gam=('#a06c44', '#8a5a38'), duyet=('#24232b', '#efe9da'))

        def nen(kind):
            """Mặt giấy hoặc mặt bàn gỗ kín khung, ánh đèn từ góc trên."""
            base = '#efe0bd' if kind == 'giay' else '#6d4c33'
            g.c.drawRect(FULL, g.paint(base))
            if kind == 'giay':
                g.c.drawRect(FULL, grain(alpha8(tile('thớ giấy', 256, 256, .75, 2.)), 0, 0, 1.9, 1.5, '#7a5b34', .13))
                for x in (330, 1610):
                    g.line([(x, -20), (x + 1, 540), (x - 1, 1100)], 2.4, '#8f7142', .55)
                    g.line([(x + 3, -20), (x + 4, 540), (x + 2, 1100)], 3., '#fff8e6', .5)
                g.line([(-20, 912), (960, 910), (1940, 913)], 2.4, '#8f7142', .55)
                g.c.drawPath(smooth_path([(1712 + 118 * math.cos(q * TAU / 16), 172 + 112 * math.sin(q * TAU / 16)) for q in range(16)], True), g.stroke_paint('#a8814c', 9, .26))     # vòng cốc
            else:
                g.c.drawRect(FULL, grain(alpha8(tile('gỗ bàn', 512, 256, 1.7, 9.)), 0, 0, 3.4, 2.2, '#24140c', .55))
                for y in (196, 470, 742, 1010):
                    g.line([(-20, y), (700, y + 3), (1940, y - 2)], 4.5, '#1d110b', .8)
                    g.line([(-20, y + 5), (700, y + 8), (1940, y + 3)], 2., '#b58a5e', .35)

        def anh_sang(x=1180, y=250, a=.62):
            k = 1 + .035 * math.sin(g.t * 5.1) + .02 * math.sin(g.t * 12.7)
            sh = skia.GradientShader.MakeRadial((x, y), 1500 * k, [color('#2a180c', 0), color('#2a180c', a * .35), color('#1a0e08', a)], [.22, .55, 1.])
            g.c.drawRect(FULL, skia.Paint(Shader=sh, AntiAlias=True, Dither=True))
            g.glow(x, y, 1100 * k, '#ffd08a', .16 * k)

        def to_giay(x, y, w, h, rot, mau='#f1e5c8'):
            """Tờ giấy phẳng trên bàn, có bóng; trả về ngữ cảnh gốc góc trên trái."""
            g.c.save()
            g.c.translate(x, y)
            g.c.rotate(rot)
            box = line_path([(0, 0), (w, -3), (w + 3, h), (-3, h + 2)])
            g.c.drawPath(line_path([(10, 14), (w + 14, 12), (w + 18, h + 16), (8, h + 18)]), g.paint('#120a06', .5, 12))
            g.c.drawPath(box, g.paint(mau))
            g.c.save()
            g.c.clipPath(box, skia.ClipOp.kIntersect, True)
            g.c.drawRect(skia.Rect.MakeWH(w + 6, h + 6), grain(alpha8(tile('thớ giấy', 256, 256, .75, 2.)), 0, 0, 1.9, 1.5, '#7a5b34', .13))
            for yy in (h * .5,):
                g.line([(-4, yy), (w + 4, yy - 2)], 2.2, shade(mau, -.35), .5)
                g.line([(-4, yy + 3), (w + 4, yy + 1)], 2.2, '#fffaf0', .6)
            g.c.restore()
            g.c.drawPath(box, g.stroke_paint(shade(mau, -.5), 2.4))

        def chu(line, x0, y0, cao, n, mau, run, dam=.022):
            """Viết n chữ cái đầu (số thực) của dòng bằng nét tay; trả về (x, y) đầu bút."""
            f = skia.Font(typeface('Italic'), cao)
            rnd = g.rng(f'tay{line}')
            x, tip = 0., (x0, y0)
            for i, ch in enumerate(line):
                step_ = f.measureText(ch)
                dy, rot = (rnd.uniform(-.055, .055) + .03 * math.sin(i * .55)) * cao * run, rnd.uniform(-6., 6.) * run
                k, wide = 1 + rnd.uniform(-.10, .13) * run, 1 + rnd.uniform(-.02, .16) * run
                if i < n:
                    u = min(1., n - i)
                    if ch != ' ':
                        p = g.paint(mau, .94)
                        p.setStyle(skia.Paint.kStrokeAndFill_Style)
                        p.setStrokeWidth(cao * (dam + .012 * run * rnd.random()))
                        p.setStrokeJoin(skia.Paint.kRound_Join)
                        if run:
                            p.setPathEffect(skia.PathEffect.MakeCompose(skia.CornerPathEffect.Make(cao * .05), skia.DiscretePathEffect.Make(cao * .10, cao * .016 * run, 7 + i)))
                        with g.at(x0 + x, y0 + dy, rot=rot, scale=k):
                            if u < 1:
                                g.c.save()
                                g.c.clipRect(skia.Rect.MakeLTRB(-cao * .3, -cao * 1.3, step_ * u * 1.12 - cao * .02, cao * .5), skia.ClipOp.kIntersect, True)
                            g.c.drawPath(f.getPath(f.textToGlyphs(ch)[0]), p)
                            if u < 1:
                                g.c.restore()
                    lift = 0. if ch != ' ' else .10
                    tip = x0 + x + step_ * u, y0 + dy - cao * (.02 + lift * math.sin(math.pi * u) + .34 * abs(math.sin(math.pi * u * (1.5 if step_ > cao * .3 else 1.))) * (ch != ' '))
                x += step_ * wide
            return tip

        def ban_tay(x, y, ai, cam, nhac=0., xoay=0.):
            """Bàn tay phải từ góc dưới phải vào khung; (x, y) là chỗ ngòi (hay mặt dấu) chạm giấy. nhac: 0..1 nhấc khỏi giấy."""
            skin, (ao, bo) = skin_[ai], cloth[ai]
            up = 1 + .05 * nhac
            with g.at(x + 46 * nhac, y + 62 * nhac):                                    # bóng tay đổ trên giấy, tách ra khi nhấc
                g.c.drawPath(smooth_path([(6, 8), (70, 40), (150, 60), (330, 210), (760, 640), (520, 700), (170, 330), (60, 170)], True), g.paint('#1a0f08', .34 - .12 * nhac, 16 + 14 * nhac))
            with g.at(x + 6 * nhac, y - 58 * nhac, rot=xoay, scale=up):
                old, g.width = g.width, 5.4
                g.limb([(150, 118), (330, 300), (560, 540), (800, 800)], 128, 210, ao)       # cẳng tay trong tay áo
                g.line([(214, 246), (292, 168)], 20, ink_)
                g.line([(214, 246), (292, 168)], 11, bo)
                g.limb([(128, 170), (92, 128), (62, 84), (58, 44)], 62, 40, shade(skin, -.10))                       # ngón giữa, áp út co phía dưới
                g.limb([(170, 196), (126, 172), (96, 134), (104, 96)], 60, 40, shade(skin, -.14))
                g.poly([(92, 64), (150, 10), (226, 52), (262, 138), (206, 222), (134, 206), (92, 140)], skin, smooth=True)
                if cam == 'but':
                    g.line([(26, -30), (292, -342)], 25, ink_)                             # quản gỗ
                    g.line([(26, -30), (292, -342)], 15, '#a2482f')
                    g.line([(40, -52), (276, -328)], 4, '#e0977a', .8)
                    g.limb([(20, -23), (44, -52)], 20, 21, '#b99a55')
                    g.poly([(0, 0), (9, -27), (22, -40), (34, -28), (24, -14)], '#8f989c', width=3.4)
                    g.line([(4, -5), (22, -27)], 2.4, '#1d2a3a')
                elif cam == 'chi':
                    g.line([(28, -33), (258, -302)], 33, ink_, cap='butt')
                    g.line([(28, -33), (255, -299)], 23, '#3f63a8', cap='butt')
                    g.line([(36, -50), (250, -298)], 5, '#8fb0e8', .8)
                    g.poly([(0, 0), (12, -30), (34, -14)], '#e2c08c', width=3.2)
                    g.poly([(0, 0), (6, -13), (14, -7)], '#2c4f9c', outline=False)
                g.poly([(150, 100), (96, 62), (62, 2), (60, -40), (104, -40), (156, 24)], shade(skin, -.24), outline=False, smooth=True)
                g.limb([(158, 34), (116, -34), (74, -62), (42, -48)], 60, 40, skin)          # ngón trỏ gác trên quản
                g.limb([(128, 128), (84, 62), (58, 20), (46, -22)], 58, 42, skin)            # ngón cái ép bên này
                g.curve([(40, -30), (47, -14), (58, -12)], 3, shade(skin, -.35), .8)
                g.ellipse(148, 92, 44, 52, skin, outline=False, shade_k=0)
                if ai == 'gam':                                                              # đầu ngón dính mực
                    for q in ((60, -46, 9, 6), (64, 26, 8, 6), (90, -30, 5, 4)):
                        g.ellipse(*q, '#1d2233', outline=False, shade_k=0, alpha=.75)
                g.width = old
        t = g.t
        if giay == 'hai_to':
            nen('ban')
            t1, t2 = moc or (1., 3.)
            muc, but_chi = '#2c211d', '#2f55b8'
            to_giay(150, 44, 770, 900, -1.6, '#e9ddc0')                                      # tờ báo tử: chữ in, chỗ trống điền tay
            g.c.drawPath(line_path([(30, 30), (740, 27), (743, 862), (28, 864)]), g.stroke_paint('#5a4a3a', 3, .8))
            g.text('GIẤY BÁO TỬ', 385, 142, 84, muc, spacing=8.)
            g.line([(220, 176), (550, 174)], 3, '#5a4a3a', .8)
            g.text('Họ tên', 70, 330, 58, '#5a4a3a', align='left')
            chu(ten, 300, 332, 150, 99, muc, .12)
            g.line([(290, 356), (700, 354)], 2, '#5a4a3a', .7)
            g.text('Mất ngày', 70, 560, 58, '#5a4a3a', align='left')
            chu(ngay[0], 330, 584, 230, 99, muc, .10, .03)
            g.line([(300, 618), (700, 616)], 2, '#5a4a3a', .7)
            g.text(thang, 385, 716, 76, muc)
            g.c.restore()
            to_giay(985, 70, 800, 880, 1.8)                                                 # lá thư: chữ tay vụng
            g.text('Ngày', 60, 176, 58, '#4a3b30', align='left', style='Italic')
            chu(ngay[1], 210, 200, 230, 99, '#3a2418', .5, .03)
            g.text(thang, 468, 178, 54, '#4a3b30', align='left', style='Italic')
            for i, line in enumerate(lines[:3]):
                chu(line, 60, 372 + i * 104, 80, 99, '#3a2418', .9)
            chu(ten, 440, 760, 150, 99, '#3a2418', .8)
            g.c.restore()
            tip = None
            for (cx, cy, rx, ry), t0 in (((590, 556, 172, 122), t1), ((1297, 212, 166, 116), t2)):       # khoanh bút chì xanh quanh ngày
                u = clamp((t - t0) / .75)
                if u > 0:
                    a = [math.radians(-60 - 400 * ease(u) * k / 40) for k in range(41)]
                    pts = [(cx + rx * (1 + .07 * k / 40) * math.cos(q), cy + ry * (1 + .10 * k / 40) * math.sin(q)) for k, q in enumerate(a)]
                    g.curve(pts, 11, but_chi, .85)
                    tip = pts[-1]
            a0, a1 = (590 + 86, 556 - 106), (1297 + 83, 212 - 100)
            end0, end1 = (590 + 172 * 1.07 * math.cos(math.radians(-460)), 556 + 122 * 1.10 * math.sin(math.radians(-460))), (1297 + 166 * 1.07 * math.cos(math.radians(-460)), 212 + 116 * 1.10 * math.sin(math.radians(-460)))
            if t < t1:                                                                       # tay vào, chờ, sang tờ kia, nhấc ra
                q = ease((t - t1 + .7) / .7)
                ban_tay(lerp(a0[0] + 420, a0[0], q), lerp(a0[1] + 420, a0[1], q), 'duyet', 'chi', 1 - q)
            elif t < t1 + .75:
                ban_tay(*tip, 'duyet', 'chi')
            elif t < t2:
                q = ease((t - t2 + .8) / .8)
                back = ease((t - t1 - .75) / .45) * (1 - q)
                ban_tay(lerp(end0[0] + 150 * back, a1[0], q), lerp(end0[1] + 170 * back, a1[1], q), 'duyet', 'chi', max(back, math.sin(math.pi * q)))
            elif t < t2 + .75:
                ban_tay(*tip, 'duyet', 'chi')
            else:
                q = ease((t - t2 - .75) / .7)
                ban_tay(end1[0] + 240 * q, end1[1] + 330 * q, 'duyet', 'chi', q)
            return anh_sang(980, 300, .55)
        if giay == 'dau':
            nen('ban')
            hit = (moc or (1.2,))[0]
            if khoanh:
                to_giay(455, 6, 1000, 1100, 1.2)
                g.text('Ngày', 75, 200, 72, '#4a3b30', align='left', style='Italic')
                chu(ngay[1], 262, 228, 270, 99, '#3a2418', .5, .03)
                g.text(thang, 585, 202, 66, '#4a3b30', align='left', style='Italic')
                for i, line in enumerate(lines[:3]):
                    chu(line, 75, 420 + i * 118, 92, 99, '#3a2418', .9)
                chu(ten, 610, 930, 180, 99, '#3a2418', .8)
                a = [math.radians(-60 - 10 * k) for k in range(41)]
                g.curve([(365 + 196 * (1 + .07 * k / 40) * math.cos(q), 142 + 128 * (1 + .10 * k / 40) * math.sin(q)) for k, q in enumerate(a)], 12, '#2f55b8', .85)
            else:
                to_giay(330, 30, 1180, 1120, -1.2)
                for i, line in enumerate(lines[:4]):
                    chu(line, 90, 190 + i * 132, 96, 99, '#3a2418', .9)
                chu(ten, 210, 800, 150, 99, '#3a2418', .8)
            g.c.restore()
            mx, my = (780, 900) if khoanh else (1130, 700)                                   # tâm vết dấu
            if t >= hit + .50:                                                               # chỉ lộ vết khi con dấu đã nhấc lên
                with g.at(mx, my, rot=-6):
                    for rx, ry, w in ((226, 112, 10), (202, 91, 4)):
                        g.c.drawPath(smooth_path([(rx * math.cos(q * TAU / 24), ry * math.sin(q * TAU / 24)) for q in range(24)], True), g.stroke_paint('#8a2436', w, .84))
                    for q in (-1.3, 1.3):
                        g.text('ĐÃ KIỂM', q, -8, 72, '#8a2436', .74, spacing=5.)
                        g.text('DUYỆT', q, 60, 72, '#8a2436', .74, spacing=9.)
            up = 1 + .02 * math.sin(t * 2.3)                                                 # dừng giữa không trung, lấy đà, ấn xuống, giữ, nhấc ra
            if t > hit - .52:
                up = 1 + .28 * ease((t - hit + .52) / .30)
            if t > hit - .16:
                up = 1.28 * (1 - clamp((t - hit + .16) / .16) ** 2)
            away = 0.
            if t > hit + .34:
                up, away = 1.05 * ease((t - hit - .34) / .40), ease((t - hit - .46) / .85)
            sink = .10 * clamp(1 - (t - hit) / .12) if t >= hit else 0.
            hx, hy = mx + 1650 * away, my + 90 * away                                        # nhấc xong thì tay ra hẳn khỏi khung
            g.c.drawPath(smooth_path([(hx + 70 * up + q[0], hy + 66 * up + q[1]) for q in ((-190, -30), (0, -90), (190, -30), (420, 150), (700, 420), (420, 420), (150, 160), (0, 90), (-170, 50))], True), g.paint('#140a06', .50 - .18 * min(1., up), 9 + 26 * max(0., up)))
            with g.at(hx, hy - 118 - 128 * up, rot=-5 + 3 * up, scale=1 + .07 * up, sy=(1 + .07 * up) * (1 - sink)):
                old, g.width = g.width, 5.4
                skin, (ao, bo) = skin_['duyet'], cloth['duyet']
                g.limb([(150, -330), (420, -190), (760, 40), (1000, 230), *([(1420, 560)] if khoanh else [])], 120, 200, ao)
                g.line([(230, -368), (176, -238)], 34, ink_)
                g.line([(230, -368), (176, -238)], 24, bo)
                g.poly([(-238, 178), (-228, 92), (-150, 46), (150, 46), (228, 92), (238, 178), (182, 234), (-182, 234)], '#a5764a')      # đế dấu gỗ
                g.poly([(-233, 196), (233, 196), (180, 234), (-180, 234)], '#7a2c3a', outline=False)
                g.poly([(-220, 94), (-148, 51), (148, 51), (220, 94)], '#c4946a', outline=False, shade_k=0)
                g.line([(-224, 97), (224, 97)], 5, '#dcb684', .8)
                g.poly([(-52, 70), (-38, -60), (-64, -190), (-52, -292), (0, -318), (52, -292), (64, -190), (38, -60), (52, 70), (0, 82)], '#b98a58', smooth=True)
                g.poly([(20, -372), (96, -392), (168, -340), (180, -236), (128, -168), (54, -170), (12, -250)], skin, smooth=True)       # mu bàn tay
                for k, yy in enumerate((-300, -246, -196)):                                   # ba ngón quấn quanh cán
                    g.limb([(104, yy + 6), (20, yy + 2), (-54, yy + 12), (-66, yy + 26)], 58, 42, skin)
                g.limb([(70, -352), (10, -372), (-44, -340), (-58, -318)], 54, 40, skin)
                g.ellipse(112, -262, 48, 70, skin, outline=False, shade_k=0)
                g.width = old
            return anh_sang(1150, 330, .55)
        x0, y0 = (0., 0.)
        if giay == 'thu':
            nen('giay')
            x0, y0 = 300., 390.
        start, tip, nhac, xong = cho, None, 1., 0.
        f = skia.Font(typeface('Italic'), size)
        for i, line in enumerate(lines):
            n, y = (t - start) * speed, y0 + i * size * gap
            if n <= 0:
                if tip is None:
                    q = ease((t - start + .4) / .4)                                          # tay chờ phía trên, hạ xuống đầu dòng
                    tip, nhac = (x0 + 130 * (1 - q), y + 110 * (1 - q)), 1 - q
                else:                                                                        # cuối dòng: nhấc bút về đầu dòng sau
                    q = ease(1 + n / speed / max(pause, 1e-3))
                    tip, nhac = (lerp(tip[0], x0, q), lerp(tip[1], y, q)), .75 * math.sin(math.pi * q)
                break
            tip, nhac = chu(line, x0, y, size, n, c, vung), 0.
            start += len(line) / speed
            xong = t - start
            start += pause
        if giay == 'thu':
            anh_sang()
        if tay and tip:
            if xong > 0 and i == len(lines) - 1 and n > len(line):                           # viết xong: chấm câu, nhấc tay, lùi về góc
                q = ease((xong - .12) / .8)
                tip, nhac = (tip[0] + 190 * q, tip[1] + 170 * q), .9 * q
            ban_tay(*tip, tay, 'but', nhac, 1.6 * math.sin(t * 6.1) * (1 - nhac))
        return
    font = skia.Font(typeface('Italic'), size)
    start = .15
    for i, line in enumerate(lines):
        chars = (g.t - start) * speed
        start += len(line) / speed + pause
        if chars <= 0:
            break
        rnd = g.rng(f'dòng{i}{line}')
        whole = font.measureText(line)
        x0 = {'left': 0., 'center': -whole / 2, 'right': -whole}[align]
        y0 = i * size * gap
        n = int(chars)
        pen = whole if n >= len(line) else font.measureText(line[:n]) + (chars - n) * (font.measureText(line[:n + 1]) - font.measureText(line[:n]))
        done, x, pos = pen >= whole, 0., 0
        for word in line.split(' '):
            ww = font.measureText(word)
            dy, rot = rnd.uniform(-.030, .030) * size, rnd.uniform(-1.1, 1.1)
            if x > pen:
                break
            with g.at(x0 + x, y0 + dy, rot=rot):
                strips = [(None, 1.)]
                if not done and x + ww * 1.06 > pen - size * .2:       # chữ đang viết: hé dần, mép xiên theo nét nghiêng
                    r = pen - x
                    strips = [((-size, r - size * .10), 1.), ((r - size * .10, r + size * .03), .55), ((r + size * .03, r + size * .13), .22)]
                for span, a in strips:
                    g.c.save()
                    if span:
                        s = size * .26
                        g.c.clipPath(line_path([(span[0] + s, -size * 1.2), (span[1] + s, -size * 1.2), (span[1] - s * .4, size * .5), (span[0] - s * .4, size * .5)]), skia.ClipOp.kIntersect, True)
                    if halo:
                        g.c.drawString(word, 1, 3, font, g.paint('#000000', halo * a, 7))
                        g.text(word, 1.5, 2.5, size, '#000000', halo * .6 * a, 'Italic', 'left')
                    g.text(word, 0, 0, size, c, a * .96, 'Italic', 'left')
                    g.c.restore()
            pos += len(word) + 1
            x = font.measureText(line[:pos])
        if nib and not done:
            wag = math.sin(g.t * 17)
            px, py = x0 + pen + size * .06, y0 - size * (.18 + .13 * wag)
            g.ellipse(px, py, size * .045, size * .045, c, outline=False, shade_k=0, alpha=.9)
            g.ellipse(px, py, size * .16, size * .16, c, outline=False, shade_k=0, alpha=.16, blur=6)


@lru_cache(maxsize=4)
def _crayon(w, h):
    """Các nét trẻ con vẽ: (đường, màu, bề dày, lúc bắt đầu, lúc xong)."""
    r = np.random.default_rng(9)

    def shaky(pts, k=3.2, closed=False):
        return smooth_path([(x * w + r.normal(0, k), -y * h + r.normal(0, k)) for x, y in pts], closed)
    out = [(shaky([(-.50, .10), (-.36, .13), (-.2, .10), (-.04, .14), (.12, .11), (.30, .17), (.44, .30), (.50, .47)]), '#d8412f', 13, 0., .52),
           (shaky([(-.50, .02), (-.34, .05), (-.18, .02), (-.02, .06), (.14, .03), (.33, .08), (.50, .24)]), '#d8412f', 11, .05, .55)]
    for i in range(13):
        x = -.47 + i * .068
        out.append((shaky([(x, -.01), (x + .012, .17)], 2.), '#8a4b32', 8, .08 + i * .032, .13 + i * .032))
    out += [(shaky([(-.36, .20), (-.36, .52), (-.16, .54), (-.15, .21), (-.36, .20)]), '#2f6fc0', 11, .30, .48),       # nhà ga
            (shaky([(-.40, .50), (-.26, .74), (-.11, .52)]), '#c8372c', 12, .44, .54),
            (shaky([(-.29, .21), (-.29, .37), (-.22, .37), (-.22, .22)]), '#2f6fc0', 9, .50, .57),
            (shaky([(.055, .80), (.085, .86), (.13, .855), (.15, .80), (.145, .70), (.115, .62), (.075, .62), (.05, .70), (.055, .80)], 2.), '#3f9a4a', 11, .52, .64),    # con vẹt
            (shaky([(.115, .62), (.15, .52), (.19, .47), (.165, .55), (.135, .63)], 1.5), '#2f7fb8', 10, .63, .69),
            (shaky([(.145, .76), (.175, .68), (.16, .60), (.125, .66), (.12, .74)], 1.5), '#e3b12b', 10, .66, .72),
            (shaky([(.056, .82), (.025, .80), (.022, .745), (.045, .755)], 1.), '#d8412f', 10, .70, .74),
            (shaky([(.082, .805), (.090, .812), (.088, .798)], .5), '#26222a', 9, .73, .74), (shaky([(.02, .60), (.10, .605), (.20, .595)], 1.5), '#8a4b32', 9, .72, .75),
            (shaky([(.085, .63), (.082, .595)], 1.), '#c87a2c', 7, .74, .75), (shaky([(.105, .63), (.105, .595)], 1.), '#c87a2c', 7, .75, .76)]
    sun = [(.40 + .058 * math.cos(q), .84 + .10 * math.sin(q)) for q in np.linspace(0, 6.6, 12)]
    out.append((shaky(sun, 2.), '#e8a51e', 12, .72, .82))
    for i in range(7):
        q = i / 7 * TAU
        out.append((shaky([(.40 + .080 * math.cos(q), .84 + .138 * math.sin(q)), (.40 + .112 * math.cos(q), .84 + .192 * math.sin(q))], 1.5), '#e8a51e', 9, .81 + i * .018, .83 + i * .018))
    for x, c, d in ((.24, '#7d4fa0', .86), (.335, '#d0632a', .90)):     # hai người cầm tay nhau
        out += [(shaky([(x + .017 * math.cos(q), .47 + .03 * math.sin(q)) for q in np.linspace(0, 6.6, 8)], 1.), c, 8, d, d + .03),
                (shaky([(x, .44), (x + .002, .30), (x - .018, .20)], 1.5), c, 8, d + .02, d + .05), (shaky([(x, .31), (x + .02, .21)], 1.5), c, 8, d + .04, d + .06)]
    out.append((shaky([(.20, .36), (.24, .40), (.287, .35), (.335, .40), (.375, .36)], 1.5), '#7d4fa0', 7, .95, 1.))
    return out


@asset('HC-VFX-020', 'Nét bút màu trẻ con bò trên tường', era='ALL', basis='tranh sáp màu trẻ em, hư cấu', tags=('chu', 'do_hoa'), at=(1020, 660), dur=7.)
def crayon(g, dur=7., w=880, h=470, grow=5.6, alpha=.95, delay=0.):
    """Gốc ở giữa mép dưới bức vẽ. grow: giây vẽ xong. Nét đỏ là đường ray chạy trước, rồi nhà ga, con vẹt, mặt trời, hai người."""
    k = clamp((g.t - delay) / grow)
    wax = alpha8(.34 + .66 * step(tile('sáp', 160, 160, .75), .16, .52))
    for path, c, width, t0, t1 in _crayon(w, h):
        q = clamp((k - t0) / (t1 - t0))
        if q <= 0:
            continue
        m = skia.PathMeasure(path, False)
        part = skia.Path()
        m.getSegment(0, m.getLength() * q, part, True)
        for dx, dy, kw, a in ((0, 0, 1., .92), (1.6, -2.2, .55, .55)):
            p = grain(wax, dx * 9, dy * 7, .9, .9, c if a > .6 else shade(c, .22), alpha * a)
            p.setAntiAlias(True)
            p.setStyle(skia.Paint.kStroke_Style)
            p.setStrokeWidth(width * kw)
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setStrokeJoin(skia.Paint.kRound_Join)
            g.c.save()
            g.c.translate(dx, dy)
            g.c.drawPath(part, p)
            g.c.restore()


# ================================================================ chuyển cảnh
def put(g, img, x=0., y=0., w=W, h=H, a=1.):
    """Dán ảnh; đúng cỡ và đúng chỗ thì dán thẳng từng điểm."""
    if (w, h) == (img.width(), img.height()) and x == int(x) and y == int(y):
        g.c.drawImage(img, x, y, skia.SamplingOptions(), skia.Paint(Alphaf=a))
    else:
        g.c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, w, h), LIN, skia.Paint(Alphaf=a))


def cover(g, alpha, c, light=0.):
    g.c.drawImageRect(premul(alpha, c, light), FULL, LIN, skia.Paint())


def ends(g, a, b, u):
    """Hai đầu chuyển cảnh phải đúng hệt ảnh nguồn. Trả True nếu đã vẽ xong."""
    if u <= 0 or u >= 1:
        put(g, a if u <= 0 else b)
        return True
    return False


@lru_cache(maxsize=16)
def spread(key, drops, rough=.34, power=.62, size=(960, 540)):
    """Trường loang đã trải đều: ngưỡng u phủ dần tới kín đúng lúc u=1."""
    f = bleed_field(key, size, drops, rough)
    order = np.empty(f.size, np.float32)
    order[np.argsort(f, axis=None)] = np.linspace(0, 1, f.size, dtype=np.float32) ** power
    return order.reshape(f.shape)


@asset('HC-VFX-021', 'Chuyển: mực loang nuốt cảnh cũ, mở cảnh mới', era='ALL', basis='mực nước loang trên giấy', tags=('transition',), dur=1.8)
def tr_ink(g, a, b, u, c='#100c16', wash='#2a3050'):
    if ends(g, a, b, u):
        return
    ink, thin = np.asarray(rgb(c), np.float32), np.asarray(rgb(wash), np.float32)
    if u < .52:
        put(g, a)
        k = clamp(u / .47)
        f = spread('nuốt', ((.36, .40, 1.05, 0.), (.70, .64, .85, .10), (.14, .78, .6, .20), (.86, .20, .6, .24), (.55, .08, .5, .30)))
        s = ease(k) * .35 + k * .65
        body, halo = step(s * 1.05 - f, 0, .030), step(s * 1.13 + .03 * min(1., k * 9) - f, 0, .10)
    else:
        put(g, b)
        k = clamp((u - .53) / .47)
        f = spread('mở', ((.56, .50, 1., 0.), (.20, .30, .7, .14), (.84, .76, .7, .18), (.90, .14, .45, .30), (.08, .90, .45, .30)), .42)
        s = k * k * .3 + k * .7
        body, halo = 1 - step(s * 1.08 - f, 0, .035), 1 - step(s * 1.12 - .06 - f, 0, .05)
        halo *= clamp((1 - u) * 9)
        body *= clamp((1 - u) * 14)
    al = np.maximum(body, halo * .45)
    q = body[..., None]
    cover(g, al, ink * q + thin * (1 - q))


def _door(g, side, k):
    """Một cánh cửa kho xoay quanh bản lề ở mép khung; k=0 mở hết, k=1 khép kín. Vẽ thẳng bằng phối cảnh."""
    if k <= .004:
        return
    ang = (1 - k) * math.pi / 2
    far = 2600.

    def at(s, y):       # s: 0 bản lề … 1 mép cánh; y theo khung
        x3, z3 = 962 * s * math.cos(ang), 962 * s * math.sin(ang)
        p = far / (far + z3)        # cánh mở vào trong, mép tự do nhỏ lại
        x = x3 * (.55 + .45 * p)
        return (x if side < 0 else W - x, H / 2 + (y - H / 2) * p)
    dim = .55 + .45 * k
    wood = ['#4d3826', '#463321', '#533c29', '#40301f', '#4a3524', '#4f3a28', '#443222']

    def quad(s0, y0, s1, y1):
        return line_path([at(s0, y0), at(s1, y0), at(s1, y1), at(s0, y1)])

    def tone(c):
        return mix('#000000', c, dim)
    rnd = g.rng(f'cánh{side}')
    for i in range(7):
        s0, s1 = i / 7, (i + 1) / 7
        g.c.drawPath(quad(s0, -30, s1 + .003, H + 30), g.paint(tone(wood[i])))
        for _ in range(5):
            s, y, ln = s0 + rnd.uniform(.02, .12), rnd.uniform(-20, H), rnd.uniform(90, 420)
            g.line([at(s, y), at(s + rnd.uniform(-.004, .004), y + ln)], 2.2, tone('#2b1e14'), .55)
        g.line([at(s1, -30), at(s1, H + 30)], 5 * (.35 + .65 * k), tone('#191009'))
        g.line([at(s0 + .008, -30), at(s0 + .008, H + 30)], 2., tone('#7a5a3c'), .55)
    for y in (150, 850):
        g.c.drawPath(quad(0, y, 1, y + 96), g.paint(tone('#5d4530')))
        g.line([at(0, y + 2), at(1, y + 2)], 4, tone('#8a6847'), .8)
        g.line([at(0, y + 97), at(1, y + 97)], 7, tone('#150d07'), .8)
        for i in range(7):
            for dy in (26, 70):
                x, yy = at((i + .5) / 7, y + dy)
                g.ellipse(x, yy, 8 * (.3 + .7 * k), 8, tone('#241a14'), outline=False, shade_k=0)
                g.ellipse(x - 2 * k, yy - 3, 3 * (.3 + .7 * k), 2.6, tone('#a08a70'), outline=False, shade_k=0)
    g.c.drawPath(line_path([at(.04, 850), at(.13, 850), at(.96, 246), at(.87, 246)]), g.paint(tone('#553f2b')))
    x, y = at(.90, 560)
    g.c.drawOval(skia.Rect.MakeLTRB(x - 30 * (.2 + .8 * k), y - 38, x + 30 * (.2 + .8 * k), y + 38), g.stroke_paint(tone('#17110d'), 13))
    g.c.drawOval(skia.Rect.MakeLTRB(x - 30 * (.2 + .8 * k), y - 38, x + 30 * (.2 + .8 * k), y + 38), g.stroke_paint(tone('#6d6257'), 4))


@asset('HC-VFX-022', 'Chuyển: hai cánh cửa kho khép rồi mở', era='ALL', basis='cửa kho gỗ ghép ván, đinh tán, thời xưa nói chung', tags=('transition',), dur=2.)
def tr_doors(g, a, b, u, dust='#cbb894'):
    if ends(g, a, b, u):
        return
    if u < .5:
        k = clamp(u / .44)
        k = k ** 2.1 if k < 1 else 1.
        put(g, a)
    else:
        k = 1 - ease(clamp((u - .55) / .45)) ** 1.15
        put(g, b)
    shut = clamp((k - .55) / .45)
    if 0 < shut:
        g.c.drawRect(FULL, g.paint('#0a0604', .55 * shut * (1 if u < .5 else .8)))
    jolt = 7 * math.exp(-(u - .44) * 38) * math.sin((u - .44) * 190) if u > .44 else 0.
    with g.at(jolt, 0):
        _door(g, -1, k)
    with g.at(-jolt, 0):
        _door(g, 1, k)
    if k > .97:
        glow = clamp((u - .47) / .08) if u < .6 else 1.
        g.line([(960, -5), (960, H + 5)], 5, '#0b0705')
        for wide, al in ((26, .10), (15, .16), (7, .35), (3, .8)):
            g.line([(960, 0), (960, H)], wide, '#ffe0a4', al * glow, cap='butt')
        s = clamp((u - .44) / .16)
        for i, q in enumerate(rand('bụi cửa', 14, 4)):
            sprite(g, puff(f'c{i % 4}', '#8b7a5e', dust, 112), 960 + (q[0] - .5) * 260 * s, 90 + i * 70 + 40 * s, 40 + 120 * s, .34 * (1 - s) * ease(s * 6), rot=q[1] * 360)


@lru_cache(maxsize=2)
def _slips():
    """Mười mảnh tre khác nhau, vẽ sẵn: thẻ dài, thẻ gãy, có đốt, có khía."""
    out = []
    for i in range(10):
        w, h = (96, 540) if i % 3 else (128, 400)
        s = skia.Surface(w + 44, h + 44)
        p = Pen(s.getCanvas())
        rnd = p.rng(f'thẻ{i}')
        base = ['#a98f52', '#94803f', '#b89c60', '#7f7038', '#a3884a', '#b3985a', '#8b7a44', '#bfa56c', '#99824a', '#87763c'][i]
        x0, x1, y1 = 18, 18 + w, 18 + h
        snap = rnd.random() < .5                      # đầu gãy xơ hay đầu gọt phẳng
        end = [(x1, y1 - rnd.uniform(0, 22)), (x0 + w * .72, y1 - rnd.uniform(10, 44)), (x0 + w * .5, y1), (x0 + w * .3, y1 - rnd.uniform(14, 40)), (x0, y1 - 6)] if snap else [(x1, y1 - rnd.uniform(0, 12)), (x0, y1 - rnd.uniform(0, 12))]
        pts = [(x0, 18 + rnd.uniform(0, 12)), (x1, 18 + rnd.uniform(0, 12)), *end]
        path = line_path(pts)
        p.c.drawPath(line_path([(x + 6, y + 9) for x, y in pts]), p.paint('#0c0704', .60, 6))
        p.path(path, base, shade_k=0, outline='#2a1f10', width=4)
        p.c.save()
        p.c.clipPath(path, skia.ClipOp.kIntersect, True)
        p.c.drawRect(skia.Rect.MakeWH(w + 44, h + 44), skia.Paint(Shader=linear((x0, 0), (x1, 0), [(shade(base, .4), .75), (base, 0), (shade(base, -.6), .8)], [0, .36, 1])))
        for _ in range(8):
            x = rnd.uniform(x0 + 6, x1 - 6)
            p.line([(x, 16), (x + rnd.uniform(-4, 4), y1)], rnd.uniform(1, 2.6), shade(base, rnd.choice((-.4, -.25, .3))), .55)
        for y in ((150, 390), (240,), (110, 340), (290,), (190, 440), (330,), (130, 310), (250, 470), (80, 260), (200,))[i]:
            p.rect(x0 - 4, y, w + 8, 8, shade(base, -.5), outline=False, shade_k=0)
            p.rect(x0 - 4, y - 5, w + 8, 5, shade(base, .30), outline=False, shade_k=0)
        if i % 2 == 0:
            for j in range(3 + i % 3):
                p.line([(x0 + 1, 64 + j * 17), (x0 + w * .42, 61 + j * 17)], 6, shade(base, -.8))
        p.c.restore()
        out.append(s.makeImageSnapshot())
    return out


@lru_cache(maxsize=2)
def _bamboo_plan(cols, rows):
    """Danh sách mảnh theo thứ tự chạm chỗ: (lúc thả, x, y, góc, số thứ tự ảnh, lệch bay)."""
    n = cols * rows
    q = rand('tre rơi', n, 7)
    out = []
    for i in range(n):
        row, col = divmod(i, cols)          # hàng dưới lấp trước, dâng dần lên
        e = q[i]
        out.append((row * .045 + e[3] * .10, (col + .5 + (row % 2) * .5 - .25 + (e[0] - .5) * .6) / cols * W, H + 10 - row * 232 + (e[1] - .5) * 60,
                    (e[2] - .5) * 52, i * 7 % 10, float(e[4] - .5), float(e[5] - .5)))
    return sorted(out)


BAMBOO_CHUNK, BAMBOO_FALL = 8, .13


def _lay(c, img, x, y, rot, flying=False):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions() if flying else LIN, skia.Paint())
    c.restore()


@lru_cache(maxsize=16)
def _pile(cols, rows, m):
    """Đống m mảnh chạm chỗ sớm nhất, vẽ gộp một lần."""
    s = skia.Surface(W, H)
    for _, x, y, rot, k, _, _ in _bamboo_plan(cols, rows)[:m]:
        _lay(s.getCanvas(), _slips()[k], x, y, rot)
    return s.makeImageSnapshot()


@asset('HC-VFX-023', 'Chuyển: mảnh tre rơi lấp kín khung', era='CQ', basis='thẻ tre ghi chép thời Chiến Quốc', tags=('transition',), dur=2.2)
def tr_bamboo(g, a, b, u, cols=14, rows=6):
    if ends(g, a, b, u):
        return
    put(g, a if u < .5 else b)
    plan, slips = _bamboo_plan(cols, rows), _slips()
    n = len(plan)
    if u < .5:                              # rơi xuống, xếp chồng theo thứ tự chạm
        fill = clamp((u - .41) / .07)
        still = sum(1 for q in plan if u >= q[0] + BAMBOO_FALL)
    else:                                   # mảnh nằm trên cùng tuột đi trước
        fill = clamp((.60 - u) / .06)
        go = [.53 + .30 * (n - 1 - i) / n for i in range(n)]
        still = sum(1 for t0 in go if u <= t0)
    if fill > 0:
        g.c.drawRect(FULL, g.paint('#1a1008', fill))
    base = still // BAMBOO_CHUNK * BAMBOO_CHUNK if still < n else n
    if base:
        g.c.drawImage(_pile(cols, rows, base), 0, 0)
    for i in range(base, n):
        t0, x, y, rot, k, sway, spin = plan[i]
        if i < still:
            _lay(g.c, slips[k], x, y, rot)
            continue
        if u < .5:
            s = clamp((u - t0) / BAMBOO_FALL)
            if s <= 0:
                continue
            fall = s * s
            _lay(g.c, slips[k], x + (1 - fall) * sway * 240, lerp(-330, y, fall), rot + (1 - fall) * spin * 230, True)
        else:
            s = (u - go[i]) / .15
            if y + 1700 * s * s < H + 340:
                _lay(g.c, slips[k], x + s * s * sway * 260, y + 1700 * s * s, rot + s * s * spin * 200, True)


@asset('HC-VFX-024', 'Chuyển: nhiễu dây thoại thành sóng nước', era='WW3', basis='hư cấu: đường nhiễu dịu thành mặt nước', tags=('transition',), dur=2.2)
def tr_line_water(g, a, b, u, c='#a8ecff', deep='#0d3444'):
    if ends(g, a, b, u):
        return
    x = np.linspace(-10, W + 10, 330)
    v = x / W
    calm = ease((u - .16) / .34)                    # nhiễu gắt → sóng tròn
    open_ = ease((u - .30) / .62)
    fade = clamp((1 - u) / .14)
    rough = (wob(v * 250 - u * 60, np.full_like(v, 1.7), 1.) + .8 * np.sin(v * 380 + 9 * np.sin(v * 31 - u * 24))) * (.35 + .65 * np.sin(v * 9 - u * 21) ** 2)
    amp = 120 * ease(u / .12) * (1 - calm) + 62 * calm * (1 - .55 * open_)

    def edge(side):
        soft = np.sin(v * 9.5 - u * 15 * side + side) + .42 * np.sin(v * 21 + u * 19 + side * 2) + .18 * np.sin(v * 43 - u * 25)
        return 540 + side * open_ * 700 + amp * ((1 - calm) * rough + calm * soft * .8)
    up, down = edge(-1), edge(1)
    # cảnh cũ rung theo dải khi đường dây nhiễu
    shake = ease(u / .10) * (1 - calm)
    if shake > .02:
        g.c.clear(color('#05080c'))
        bands = 54
        r = np.sin(np.arange(bands) * 12.9 + math.floor(u * 40) * 4.1) * 43758.5
        r = (r - np.floor(r) - .5) * np.exp(-((np.arange(bands) / bands - .5) / .23) ** 2)
        for i in range(bands):
            y = i * H // bands
            h = (i + 1) * H // bands - y
            dx = round(float(r[i]) * 110 * shake)
            src = skia.Rect.MakeXYWH(0, y * a.height() / H, a.width(), h * a.height() / H)
            g.c.drawImageRect(a, src, skia.Rect.MakeXYWH(dx, y, W, h), skia.SamplingOptions(), skia.Paint())
    else:
        put(g, a)
    if open_ > 0:                                   # giữa hai mép sóng là cảnh mới nhìn qua nước
        ring = line_path(list(zip(x.tolist(), up.tolist())) + list(zip(x[::-1].tolist(), down[::-1].tolist())))
        g.c.save()
        g.c.clipPath(ring, skia.ClipOp.kIntersect, True)
        swim = 26 * (1 - ease((u - .34) / .60))
        if swim > .4:
            bands = 72
            for i in range(bands):
                y = i * H // bands
                h = (i + 1) * H // bands - y
                dx = round(swim * math.sin(i * .33 - u * 34) + swim * .5 * math.sin(i * .13 + u * 21))
                src = skia.Rect.MakeXYWH(0, y * b.height() / H, b.width(), h * b.height() / H)
                if dx:          # lấp mép hở bằng chính cột ảnh rìa
                    g.c.drawImageRect(b, skia.Rect.MakeXYWH(0 if dx > 0 else b.width() - 40, src.y(), 40, src.height()), skia.Rect.MakeXYWH(-8 if dx > 0 else W - 48, y, 56, h), skia.SamplingOptions(), skia.Paint())
                g.c.drawImageRect(b, src, skia.Rect.MakeXYWH(dx, y, W, h), skia.SamplingOptions(), skia.Paint())
        else:
            put(g, b)
        g.c.drawRect(FULL, g.paint(deep, .55 * (1 - ease((u - .30) / .55))))
        for i in range(7):                          # gợn sáng loang dần
            y0 = 540 + (i - 3) * 118 * (.25 + open_)
            path = line_path(list(zip(x[::6].tolist(), (y0 + 15 * np.sin(v[::6] * (8 + i) + u * 17 + i * 2) + 8 * np.sin(v[::6] * 23 - u * 26 + i)).tolist())), False)
            g.c.drawPath(path, g.stroke_paint(c, 4 + 3 * math.sin(i * 2.1) ** 2, .26 * (1 - ease((u - .45) / .45))))
        g.c.restore()
    for line, k in ((up, 1.), (down, 1. if open_ > .01 else 0.)):
        if k and fade > 0:
            path = line_path(list(zip(x.tolist(), line.tolist())), False)
            g.c.drawPath(path, g.stroke_paint(c, 20, .20 * fade * ease(u / .08)))
            g.c.drawPath(path, g.stroke_paint('#effcff', 4.5 + 3 * calm, .95 * fade * ease(u / .08)))


@asset('HC-VFX-025', 'Chuyển: đèn tắt từng dãy, bật ở nơi khác', era='ALL', basis='dãy đèn trần tắt lần lượt', tags=('transition',), dur=2.2)
def tr_lamps(g, a, b, u, rows=6, lamp='#ffbe63', dark='#030409'):
    if ends(g, a, b, u):
        return
    first = u < .5
    put(g, a if first else b)
    size = W / rows
    soft = np.zeros((1, 240), np.float32)
    x = (np.arange(240) + .5) / 240 * rows
    glow = []
    for i in range(rows):
        if first:                       # tắt từ trái sang phải, mỗi dãy nháy một cái trước khi tắt hẳn
            s = (u - i * .40 / rows) / .115
            lit = 1. if s <= 0 else 0. if s >= 1 else (1 - ease(s / .30)) if s < .30 else .62 * math.sin((s - .30) / .45 * math.pi) if s < .75 else 0.
        else:                           # bật lại từ giữa ra
            j = abs(i - (rows - 1) / 2) - .5
            s = (u - .545 - j * .105) / .15
            lit = 0. if s <= 0 else 1. if s >= 1 else .75 * math.sin(s / .32 * math.pi) if s < .32 else .12 if s < .42 else ease((s - .42) / .58)
        glow.append(clamp(lit))
        soft += (1 - glow[-1]) * (step(x, i - .16, i + .16) * (1 if i else 0) + (i == 0) - step(x, i + 1 - .16, i + 1 + .16) * (i < rows - 1))[None, :].astype(np.float32)
    y = np.linspace(0, 1, 60, dtype=np.float32)[:, None]
    cover(g, np.clip(soft, 0, 1) * (.90 + .085 * y), dark)
    tail = clamp((1 - u) / .16) if not first else clamp(u / .05)
    for i, k in enumerate(glow):
        cx = (i + .5) * size
        if first and k < 1 and u - i * .40 / rows < .36:      # tim đèn còn đỏ một lát
            ember = clamp(1 - (u - i * .40 / rows) / .36)
            g.ellipse(cx, 46, 52, 6, '#ff7a30', outline=False, shade_k=0, alpha=.8 * ember, blur=3)
        if 0 < k and tail > 0:
            hot = 4 * k * (1 - k) if first else 1 - ease((u - .80) / .2)
            g.rect(cx - 62, 38, 124, 13, shade(lamp, .55), outline=False, r=6, shade_k=0, alpha=k * hot * tail)
            g.glow(cx, 46, 300, lamp, .55 * k * hot * tail, 'SrcOver', sy=.9)


@lru_cache(maxsize=4)
def _desk(c):
    s = skia.Surface(W, H)
    p = Pen(s.getCanvas())
    p.c.drawRect(FULL, skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 520), 1150, [color(shade(c, .20)), color(shade(c, -.55))], None)))
    rnd = p.rng('vân bàn')
    for i in range(46):
        y = rnd.uniform(0, H)
        p.curve([(x, y + 9 * math.sin(x * .004 + i) + rnd.uniform(-3, 3)) for x in range(-20, W + 200, 190)], rnd.uniform(1.5, 5), shade(c, rnd.choice((-.5, -.35, .16))), .35)
    for y in (258, 690):
        p.line([(0, y), (W, y + 14)], 6, shade(c, -.75), .8)
    return s.makeImageSnapshot()


@asset('HC-VFX-026', 'Chuyển: khung hình gấp như lá thư', era='ALL', basis='thư gấp ba bằng tay', tags=('transition',), dur=2.4)
def tr_letter(g, a, b, u, paper='#e9dcbe', desk='#2b1d15', ink='#3c3042'):
    if ends(g, a, b, u):
        return
    g.c.drawImage(_desk(desk), 0, 0)
    img = a if u < .5 else b
    q = u if u < .5 else 1 - u                      # nửa sau là phim gấp chạy ngược với ảnh mới
    top, bot = ease((q - .04) / .16), ease((q - .17) / .16)
    turn = ease((q - .41) / .09)                    # lá thư gấp gọn lật úp
    z = 1 - .30 * ease(q / .30)
    third = H / 3
    drop = 1 - .55 * ease(q / .3)
    with g.at(960, 540, rot=-3.2 * ease((q - .32) / .10) * (1 if u < .5 else -1), scale=z, sy=z * max(.02, math.cos(turn * math.pi / 2))):
        c = g.c
        if q > .02:                                 # bóng mềm xếp lớp, rẻ hơn làm nhòe cả mảng
            for i in range(5):
                c.drawRoundRect(skia.Rect.MakeLTRB(-W / 2 + 22 - i * 6, -H / 2 * (1 - .66 * top) + 34 - i * 6, W / 2 + 16 + i * 6, H / 2 * (1 - .66 * bot) + 22 + i * 6), 8 + i * 5, 8 + i * 5, g.paint('#000000', .13 * (1 - drop) / .55))

        def page(i, k, y_fold, sign):
            """Một phần ba tờ thư gập quanh nếp y_fold; k 0..1 là góc gập, quá nửa thì lật mặt sau."""
            f = math.cos(k * math.pi)
            c.save()
            c.translate(0, y_fold)
            c.scale(1 + .05 * math.sin(k * math.pi), f if abs(f) > .012 else .012)
            r = skia.Rect.MakeXYWH(-W / 2, -third if sign < 0 else 0, W, third)
            if f > 0:
                src = skia.Rect.MakeXYWH(0, img.height() * i / 3, img.width(), img.height() / 3)
                c.drawImageRect(img, src, r, LIN, skia.Paint())
                c.drawRect(r, g.paint('#160c08', .55 * math.sin(k * math.pi)))
            else:
                c.drawRect(r, g.paint(mix(paper, '#6b4d30', .42 * math.sin(k * math.pi))))
                for j in range(4):                  # mặt sau có vết chữ hằn mờ
                    y = (r.top() + third * (.2 + .2 * j))
                    pts = [(-W * .36 + s * 26, y + 7 * math.sin(s * 1.9 + j * 2) * (.6 + .4 * math.sin(s * .7))) for s in range(int(52 - 14 * (j == 3)))]
                    g.curve(pts, 3., ink, .30)
                g.line([(-W / 2, r.top()), (W / 2, r.top())], 3, shade(paper, .4), .7)
            c.restore()
        if min(top, bot) < .999:
            page(1, 0., -third / 2, 1)
        if top <= .5:
            page(0, top, -third / 2, -1)
        page(2, bot, third / 2, 1) if bot <= .5 or top > .5 else None
        if top > .5:
            page(0, top, -third / 2, -1)
            if bot > .5:
                page(2, bot, third / 2, 1)
        if q > .03:
            for y in (-third / 2, third / 2):
                g.line([(-W / 2, y), (W / 2, y)], 3, '#2a1a10', .35 * ease(q / .1))
        if bot > .96 and turn < 1:
            g.c.drawRect(skia.Rect.MakeLTRB(-W / 2, -third / 2, W / 2, third / 2), g.stroke_paint(shade(paper, -.5), 4, .6))
            k = ease((q - .355) / .035)             # giọt sáp trơn niêm thư, không dấu hiệu
            if k > 0:
                with g.at(0, 18, scale=(1.9 - .9 * k)):
                    g.poly([(math.cos(i / 11 * TAU) * (62 + 9 * math.sin(i * 2.7)), math.sin(i / 11 * TAU) * (58 + 8 * math.cos(i * 3.1))) for i in range(11)], '#7d2622', outline='#3d0f0f', smooth=True, alpha=k, width=5)
                    g.ellipse(0, 0, 38, 35, '#8e2f29', outline='#5a1a18', width=4, alpha=k)
                    g.curve([(-26, -22), (-6, -32), (16, -28)], 5, '#d98a7a', .6 * k)
    if turn > .55:
        g.c.drawRect(FULL, g.paint('#120a07', .35 * (turn - .55) / .45))


STAMPS = ((.12, 620, 430, 760, 270, -5.), (.25, 1330, 620, 1080, 480, 3.5), (.38, 960, 540, 2300, 1420, -1.5))      # (lúc chạm, x, y, rộng, cao, góc)


@lru_cache(maxsize=8)
def _imprint(i):
    """(mặt dấu, chỗ mực bắt) của lần đóng thứ i, cỡ 960×540."""
    _, cx, cy, bw, bh, rot = STAMPS[i]
    vein, streak = tile('dấu', 960, 540, 1.2), tile('vệt dấu', 960, 540, 1.5, 7.)
    y, x = np.mgrid[0:540, 0:960].astype(np.float32) * 2
    r = math.radians(rot)
    px, py = (x - cx) * math.cos(r) + (y - cy) * math.sin(r), -(x - cx) * math.sin(r) + (y - cy) * math.cos(r)
    d = np.maximum(np.abs(px) - bw / 2, np.abs(py) - bh / 2)      # khoảng cách tới mép dấu
    solid = step(-d + (vein - .5) * 26, 0, 9)
    if i < 2:       # khe viền trong của mặt dấu và chỗ mực không bắt
        solid = solid * (1 - .8 * step(-d - 26, 0, 5) * step(d + 40, 0, 5)) * step(vein * .55 + streak * .55, .10, .24)
    return solid.astype(np.float32), step(vein * .5 + streak * .6, .12, .30).astype(np.float32)


@asset('HC-VFX-027', 'Chuyển: dấu mực đen đóng tràn khung', era='ALL', basis='dấu kiểm duyệt bôi đen, không chữ không huy hiệu', tags=('transition',), dur=1.8)
def tr_stamp(g, a, b, u, c='#0d0b10'):
    if ends(g, a, b, u):
        return
    w, h, hits = 960, 540, STAMPS
    shake = sum(math.exp(-(u - t0) * 42) * math.sin((u - t0) * 260) * (6 + 8 * i) for i, (t0, *_) in enumerate(hits) if u > t0)
    if u < .52:
        put(g, a, round(shake * .6), round(shake)) if abs(shake) > .5 else put(g, a)
        al = None
        for i, (t0, cx, cy, bw, bh, rot) in enumerate(hits):
            if u < t0:
                # bóng con dấu sà xuống trước khi chạm
                near = clamp((u - t0 + .085) / .085)
                if near > 0:
                    k = 1 + .9 * (1 - near ** 2)
                    with g.at(cx, cy - 210 * (1 - near ** 2), rot=rot * (1 - near) * 2 + rot, scale=k):
                        for j in range(3):          # bóng mềm xếp lớp, nét dần khi dấu xuống sát
                            e = (j - 1) * (5 + 44 * (1 - near))
                            g.rect(-bw / 2 - e, -bh / 2 - e, bw + 2 * e, bh + 2 * e, '#000000', outline=False, r=max(2., 26 + e), shade_k=0, alpha=(.05 + .32 * near ** 3) / 1.4)
                continue
            solid, caught = _imprint(i)
            one = solid * (.86 + .14 * clamp((u - t0) / .05))
            if i == 2 and u < t0 + .07:
                one = one * (1 - (1 - caught) * (1 - (u - t0) / .07))
            al = one if al is None else np.maximum(al, one)
        if al is not None:
            cover(g, al, c)
    else:
        vein, streak = tile('dấu', w, h, 1.2), tile('vệt dấu', w, h, 1.5, 7.)
        put(g, b)                                   # mực khô bong theo vệt lăn, lộ cảnh mới
        k = clamp((u - .54) / .46)
        f = .50 * streak + .22 * vein + .28 * np.linspace(0, 1, w, dtype=np.float32)[None, :]
        s = k * .75 + k * k * .25
        cover(g, (1 - step(s * 1.10 - f * .96, 0, .06)) * clamp((1 - u) * 16), c)


@asset('HC-VFX-028', 'Chuyển: tan qua quầng đèn', era='ALL', basis='quầng sáng ngọn đèn lan rồi rút', tags=('transition',), dur=2.)
def tr_halo(g, a, b, u, x=960., y=470., c='#ffb75e', hot='#fff1cf'):
    """(x, y): ngọn đèn trên khung."""
    if ends(g, a, b, u):
        return
    far = math.hypot(max(x, W - x), max(y, H - y))
    grow = ease(u / .54)
    r = 60 + far * 1.18 * grow ** 1.7               # mép quầng đang lan
    inner = far * 1.30 * ease((u - .40) / .56) ** 1.25      # vùng cảnh mới đã lộ rõ
    put(g, a)
    q = 4
    yy, xx = np.mgrid[0:H // q, 0:W // q].astype(np.float32) * q + q / 2
    ang = np.arctan2(yy - y, xx - x)
    d = np.sqrt((xx - x) ** 2 + ((yy - y) * 1.06) ** 2) * (1 + .022 * np.sin(ang * 9 + u * 3) + .012 * np.sin(ang * 23 - u * 5))
    body = step(r - d, -40 - 120 * grow, 260 + 420 * grow) * ease(u / .12)
    lift = ease((u - .42) / .30)                    # lõi quầng trong dần, cảnh mới hiện từ giữa ra
    if r > far * 1.10 and u > .42:
        put(g, b)
    body = body * (1 - lift * step(inner - d, -520, 420))
    wide = step(r * 1.75 - d, 0, r * 1.75) * .42 * ease(u / .10) * clamp((1 - u) / .28)
    al = np.clip(np.maximum(body, wide), 0, 1) * clamp((1 - u) / .10)
    core = np.clip(body * 1.25 - .25, 0, 1)[..., None]
    cover(g, al, np.asarray(rgb(c), np.float32) * (1 - core) + np.asarray(rgb(hot), np.float32) * core, .25 * (1 - grow))


@asset('HC-VFX-029', 'Chuyển: tuyết trắng dày kín khung', era='ALL', basis='bão tuyết che mắt', tags=('transition',), dur=2.2)
def tr_snow(g, a, b, u, c='#c6d0da', wind=.55):          # trắng ngả xanh: kín khung mà không chói trong phòng tối
    if ends(g, a, b, u):
        return
    put(g, a if u < .5 else b)
    k = ease(u / .47) if u < .5 else ease((1 - u) / .47)
    q = 4
    w, h = W // q, H // q
    n = tile('bão', 512, 512, 2.1)
    ox, oy = int(u * 520), int(u * 860)
    drift = n[(np.arange(h) - oy)[:, None] % 512, (np.arange(w) - ox)[None, :] % 512]
    fine = tile('bão nhỏ', 512, 512, 1.4)[(np.arange(h) - int(u * 1500))[:, None] % 512, (np.arange(w) - int(u * 900))[None, :] % 512]
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    rim = np.maximum(np.abs(x / w - .5) * 2, np.abs(y / h - .5) * 2)       # sương giá bám từ mép vào
    al = step(k * 1.72 - .62 * (1 - rim * .75) - .55 * drift - .12 * fine, 0, .42)
    shadow = (.90 + .10 * np.clip(drift * .7 + fine * .5, 0, 1))[..., None]
    cover(g, np.clip(al, 0, 1), np.asarray(rgb(c), np.float32) * shadow)
    t = u * 2.2
    for i, (m, r0, r1, v, al_) in enumerate(((330, 1.4, 2.8, 700, .85), (150, 3.4, 6.5, 1250, .9), (30, 16, 38, 2100, .55))):
        e = rand(f'bão{i}', m, 5)
        yy = (e[:, 1] * (H + 160) + t * v * (.8 + .4 * e[:, 2])) % (H + 160) - 80
        xx = (e[:, 0] * (W + 700) + wind * t * v * 1.2 + 30 * np.sin(t * 3 + e[:, 3] * TAU)) % (W + 700) - 350
        on = e[:, 4] < k * 1.35 - .04
        if i == 2:
            for j in np.nonzero(on)[0]:
                sprite(g, soft_dot('#ffffff'), xx[j], yy[j], r0 + (r1 - r0) * e[j, 3], al_ * k, rot=30, sy=1.5)
        else:
            motes(g, xx[on], yy[on], r0 + (r1 - r0) * e[on, 3], al_ * min(1., k * 2.4), '#ffffff' if i else '#dfe8f0', levels=1)


@asset('HC-VFX-030', 'Chuyển: sương lau ngang khung', era='ALL', basis='băng sương trôi qua ống kính', tags=('transition',), dur=2.2)
def tr_fog(g, a, b, u, c='#d5dcdf', low='#9aa6ac', facing=1):
    """facing=1: sương lau từ trái sang phải."""
    if ends(g, a, b, u):
        return
    q = 4
    w, h = W // q, H // q
    x = np.linspace(0, 1, w, dtype=np.float32)[None, :]
    if facing < 0:
        x = 1 - x
    n1, n2 = tile('lau', 960, 480, 2.4, 1.3), tile('lau2', 960, 480, 2., 1.3)
    d1 = n1[(np.arange(h))[:, None] % 480, (np.arange(w) - int(u * 210 * facing))[None, :] % 960]
    d2 = n2[(np.arange(h) + int(u * 70))[:, None] % 480, (np.arange(w) - int(u * 420 * facing))[None, :] % 960]
    mass = d1 * .65 + d2 * .35
    mid = lerp(-.62, 1.62, u * .55 + ease(u) * .45)     # tâm băng sương
    p = (x - mid) / .52
    al = step(1.34 - np.abs(p) - (mass - .5) * 1.3 * np.clip(np.abs(p) * 1.5, 0, 1), 0, .74)
    cut = clamp(mid) * W                                # mối nối nằm giấu dưới chỗ sương đặc nhất
    put(g, a)
    if cut > 0:
        g.c.save()
        g.c.clipRect(skia.Rect.MakeLTRB(0, 0, cut, H) if facing > 0 else skia.Rect.MakeLTRB(W - cut, 0, W, H))
        put(g, b)
        g.c.restore()
    k = np.clip(.18 + mass * 1.0 - np.linspace(-.10, .32, h, dtype=np.float32)[:, None], 0, 1)[..., None]
    cover(g, al * clamp(u / .05) * clamp((1 - u) / .05), np.asarray(rgb(low), np.float32) * (1 - k) + np.asarray(rgb(c), np.float32) * k)
