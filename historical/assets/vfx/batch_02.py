"""HC-VFX-031..060: hình tượng riêng của từng phim: âm thanh thành hình, chữ thành việc, trí nhớ thành cảnh.

Cùng quy ước với lô 01: `screen=True` nhận khung 1920×1080 gốc góc trên trái; mã còn lại lấy gốc ở điểm phát hoặc chân của
vùng hiệu ứng, y âm là lên trên. Mọi hình tiền định theo `g.t`, tham số đều có giá trị mặc định để chạy thử được ngay.
Hiệu ứng nào tự vẽ thêm vật mang (chuông, bao, tờ giấy, khung tranh) đều có tham số tắt khi cảnh đã có đạo cụ thật.
"""
import math
from functools import lru_cache

import numpy as np
import skia

from ...core.registry import asset
from . import kit_khi as K
from .kit_khi import FULL, H, LIN, TAU, W, Pen, after, alpha8, bake, chu, clamp, color, dash_text, ease, grain, grid, lay, lerp, line_path, linear, mask_of, mix, motes, nen, net_dan, nguoi, opaque, pixels, premul, puff, radial, rand, rgb, shade, smooth_path, smudge, soft, soft_dot, spring, sprite, step, strokes, thu, tile, tube, veil, wob  # noqa: F401


# ================================================================ âm thanh thành hình
@asset('HC-VFX-031', 'Vòng âm thanh lan từ chuông, hai màu cho hai âm', era='CQ', basis='chuông nhạc Chiến Quốc cho hai âm khi gõ giữa và gõ bên; vòng âm là cách điệu', tags=('do_hoa',), at=(1200, 470), dur=5., look='cq_som_mai')
def bell_rings(g, dur=5., hits=((.15, 0), (1.35, 1), (2.45, 0), (2.60, 1), (3.90, 1)), reach=1000., life=2.5, c='#ffbf52', c2='#4fd8c8', strength=1., chuong=True):
    """Gốc ở điểm gõ. hits: (giây, 0 gõ giữa | 1 gõ bên). Âm giữa là vòng tròn đặc nét to, âm bên là bốn cánh răng cưa mảnh và mau."""
    t = g.t
    if chuong:
        push = sum(math.exp(-(t - h) * 3) * math.sin((t - h) * 15) for h, _ in hits if t > h)
        with g.at(0, -175, rot=2.2 * push):
            g.line([(0, -90), (0, 0)], 7, '#4b3526')
            g.poly([(-58, 0), (58, 0), (92, 236), (62, 214), (0, 204), (-62, 214), (-92, 236)], '#6f7a4e', smooth=False)
            for y in (52, 88, 124):
                w = 58 + 34 * y / 236
                g.line([(-w * .84, y), (w * .84, y)], 4, '#3f4a30', .8)
                for i in (-3, -2, -1, 1, 2, 3):
                    g.ellipse(i * w * .24, y - 17, 6, 6, '#a3aa72', outline=False, shade_k=0)
            g.ellipse(0, 176, 15, 13, '#c9c489', outline=False, shade_k=0)
    for h, kind in hits:
        age = t - h
        if not 0 < age < life:
            continue
        k = age / life
        if age < .32:
            g.glow(0 if not kind else 60, 0, 60 + 330 * age, c2 if kind else c, .85 * (1 - age / .32) * strength)
        if not kind:                                  # âm giữa: ba vòng đặc, chậm
            for j in range(3):
                r = reach * (1 - (1 - k) ** 1.5) - 74 * j
                if r > 20:
                    w = lerp(21, 5, k) * (1 - .25 * j)
                    a = strength * (1 - k) ** .9 * (.95 - .24 * j)
                    g.c.drawCircle(0, 0, r, g.stroke_paint(shade(c, -.35), w + 7, a * .35))
                    g.c.drawCircle(0, 0, r, g.stroke_paint(c, w, a))
                    g.c.drawCircle(0, 0, r - w * .22, g.stroke_paint(shade(c, .6), w * .24, a))
        else:                                         # âm bên: bốn cánh răng cưa, mau và mảnh
            q = k ** .8
            for j in range(6):
                r = reach * .92 * (1 - (1 - q) ** 1.7) - 25 * j
                if r < 20:
                    continue
                path = skia.Path()
                for s in range(4):
                    th = np.radians(45 + 90 * s + np.linspace(-32, 32, 33))
                    rr = r * (1 + .026 * (1 - .4 * k) * np.where(np.arange(33) % 2, 1, -1))
                    pts = np.stack([rr * np.cos(th), rr * np.sin(th)], 1)
                    path.moveTo(*map(float, pts[0]))
                    for p in pts[1:]:
                        path.lineTo(*map(float, p))
                a = strength * (1 - k) ** .8 * (.98 - .13 * j)
                g.c.drawPath(path, g.stroke_paint(shade(c2, -.5), 8, a * .4))
                g.c.drawPath(path, g.stroke_paint(c2, 4.4, a))


# ================================================================ nước, bụi, sương
def nut_dat(w, h, n, key, crack=.09):
    """Mặt đất nứt chân chim: ô Voronoi, trả (độ sâu khe 0..1, sắc riêng từng mảng 0..1)."""
    rnd = np.random.default_rng(K.seed_of(key))
    k = max(1, round(math.sqrt(n * h / w)))
    m = max(1, n // k)
    sx = ((np.arange(m)[None, :] + rnd.uniform(.1, .9, (k, m))) / m * w).ravel()
    sy = ((np.arange(k)[:, None] + rnd.uniform(.1, .9, (k, m))) / k * h).ravel()
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    wx, wy = x + 5 * (tile(key + 'x', 128, 128, 1.8)[np.ix_(np.arange(h) % 128, np.arange(w) % 128)] - .5) * 2, y + 5 * (tile(key + 'y', 128, 128, 1.8)[np.ix_(np.arange(h) % 128, np.arange(w) % 128)] - .5) * 2
    d = np.sqrt((wx[..., None] - sx) ** 2 + (wy[..., None] - sy) ** 2)
    i = np.argpartition(d, 1, axis=2)[..., :2]
    q = np.sort(np.take_along_axis(d, i, 2), axis=2)
    near = np.argmin(d, axis=2)
    size = math.sqrt(w * h / n)
    return 1 - step(q[..., 1] - q[..., 0], size * crack * .35, size * crack * 1.5), rnd.random(len(sx))[near]


@lru_cache(maxsize=4)
def _bed(w, h):
    """Lòng kênh khô nứt chân chim, nung sẵn."""
    crack, own = nut_dat(w // 2, h // 2, 170, 'lòng kênh')
    base = np.array(rgb('#a88560'), np.float32) * (.86 + .22 * own[..., None])
    lit = np.clip(np.roll(crack, 1, 0) - crack, 0, 1)[..., None]
    return opaque(base * (1 - crack[..., None]) + np.array(rgb('#38261a'), np.float32) * crack[..., None] - 46 * lit * -1)


@asset('HC-VFX-032', 'Nước đầu tiên bò theo lòng kênh khô', era='CQ', basis='nước dẫn về kênh đất lần đầu: mũi nước đục đẩy rác khô đi trước, đất ngấm sẫm lại', tags=('khong_khi',), at=(960, 975), dur=7., look='cq_som_mai')
def first_water(g, dur=7., w=2000, depth=86, mark=.66, facing=-1, travel=5.2, c='#8fa08c', sky='#e6eee4', kenh=True):
    """Gốc ở giữa lòng kênh. mark: chỗ có cọc mốc (0..1 theo chiều chảy), tới đó nước chậm hẳn. facing: −1 chảy sang trái."""
    t = g.t
    if facing < 0:
        g.c.save()
        g.c.scale(-1, 1)
    mid = lambda x: 15 * math.sin(x / 330 + .6) + 8 * math.sin(x / 140)        # noqa: E731
    hw = lambda x: depth * (.86 + .13 * math.sin(x / 260 + 2.))                 # noqa: E731
    xs = np.linspace(-w / 2, w / 2, 41)
    k = clamp(t / travel)
    s = mark * (1 - (1 - k) ** 1.9) + (.055 * ease((t - travel) / max(.5, dur - travel)) if t > travel else 0)
    front = -w / 2 + w * s
    bed = smooth_path([(x, mid(x) - hw(x)) for x in xs] + [(x, mid(x) + hw(x)) for x in xs[::-1]], True)
    if kenh:
        g.c.drawPath(bed, g.stroke_paint('#5d452f', 34))
        g.c.save()
        g.c.clipPath(bed, skia.ClipOp.kIntersect, True)
        lay(g, _bed(1600, 200), -w / 2, -depth * 1.35, w, depth * 2.7)
        g.c.drawRect(skia.Rect.MakeLTRB(-w / 2, -depth * 1.4, w / 2, -depth * .45), skia.Paint(Shader=linear((0, -depth * 1.1), (0, -depth * .45), [('#1d140d', .62), ('#1d140d', 0)])))
        g.c.restore()
        g.c.drawPath(smooth_path([(x, mid(x) - hw(x) - 6) for x in xs]), g.stroke_paint('#c4a57a', 11))
        g.c.drawPath(smooth_path([(x, mid(x) + hw(x) + 6) for x in xs]), g.stroke_paint('#d3b488', 13))
    mx = -w / 2 + w * mark
    g.c.save()
    g.c.clipPath(bed, skia.ClipOp.kIntersect, True)

    def tongue(f, inset, wave):                 # mũi nước chia ngón, ngón giữa đi trước
        top = [(x, mid(x) - hw(x) * inset) for x in xs if x < f - 90]
        nose = []
        for i in range(13):
            v = -1 + 2 * i / 12
            far = f - 95 * v * v - 26 + 44 * wave * math.sin(i * 2.2 + 1.3) + 9 * wob(t, i * 1.1, 2.2)
            nose.append((far, mid(far) + hw(far) * inset * v * .97))
        low = [(x, mid(x) + hw(x) * inset) for x in xs[::-1] if x < f - 90]
        return smooth_path([(-w / 2 - 40, mid(-w / 2) - hw(0))] + top + nose + low + [(-w / 2 - 40, mid(-w / 2) + hw(0))], True)
    g.c.drawPath(tongue(front + 62, 1.05, 1.3), g.paint('#3c2a1c', .55, 9))            # đất ngấm sẫm trước mũi nước
    body = tongue(front, .95, 1.)
    g.c.drawPath(body, skia.Paint(AntiAlias=True, Shader=linear((0, -depth), (0, depth), [(shade(c, .35), 1), (c, 1), (shade(c, -.38), 1)])))
    g.c.save()
    g.c.clipPath(body, skia.ClipOp.kIntersect, True)
    q = rand(f'{g.seed}loang', 60, 4)
    v = 230 * (1 - .75 * k)
    x = (q[:, 0] * w + t * v * (.6 + .7 * q[:, 2]) + 260 * q[:, 2] * (1 - (1 - k) ** 2)) % w - w / 2
    y = np.array([mid(p) + hw(p) * (1.7 * e - .85) for p, e in zip(x, q[:, 1])])
    ln = 40 + 150 * q[:, 3]
    for lo, a, wd in ((0, .85, 5.), (20, .5, 3.5), (40, .35, 9.)):
        strokes(g, x[lo:lo + 20] - ln[lo:lo + 20], y[lo:lo + 20], x[lo:lo + 20], y[lo:lo + 20], wd, a, sky if lo < 40 else shade(c, -.4))
    g.c.restore()
    g.c.drawPath(body, g.stroke_paint('#fff6de', 9, .95))
    g.c.drawPath(body, g.stroke_paint('#6f5a40', 2.5, .55))
    r = rand(f'{g.seed}rác', 26, 4)             # rơm, lá khô bị mũi nước đẩy đi
    for a, b, d, e in r:
        px = front - 66 * (2 * a - 1) ** 2 + 26 * b + 5 * math.sin(t * 3 + d * 9)
        with g.at(px, mid(px) + hw(px) * .86 * (2 * a - 1), rot=d * 180 + 40 * wob(t, e * 7, 1.6)):
            g.line([(-13 - 9 * e, 0), (13 + 9 * e, 0)], 5, '#5e3f22' if e < .4 else '#d9b56a')
    g.c.restore()
    if mark:
        g.limb([(mx, mid(mx) + hw(mx) + 26), (mx + 3, mid(mx) + hw(mx) - 118)], 15, 13, '#7b5533')
        g.poly([(mx - 9, mid(mx) + hw(mx) - 104), (mx + 15, mid(mx) + hw(mx) - 104), (mx + 15, mid(mx) + hw(mx) - 84), (mx - 9, mid(mx) + hw(mx) - 84)], '#b5412f', width=2.5)
    if facing < 0:
        g.c.restore()


def _stage(g, w, h, warm):
    """Màn vải soi đèn từ sau, khung gỗ."""
    g.rect(-w / 2 - 26, -h - 26, w + 52, h + 52, '#4a3020', r=8)
    g.rect(-w / 2, -h, w, h, '#f1d39a', outline=False, shade_k=0)
    g.c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h, w, h), skia.Paint(Shader=radial(0, -h * .52, w * .62, [('#fff6d2', 1), (warm, 1), (shade(warm, -.55), 1)], [0, .5, 1])))
    g.c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h, w, h), grain(alpha8(tile('vải', 128, 128, .7)), 0, 0, 1.6, 1.2, '#7a4a1e', .16))


@asset('HC-VFX-033', 'Rối bóng cho lời khai mâu thuẫn', era='CQ', basis='bóng hình cắt soi đèn sau màn vải; dùng làm ẩn dụ kể chuyện, không khẳng định loại hình đã có thời Chiến Quốc', tags=('do_hoa',), at=(1230, 880), dur=9., look='cq_dem_vay')
def shadow_play(g, dur=9., w=1000, h=590, doi=(.40, .74), warm='#eeb15c', c='#1d120d', khung=True):
    """Gốc ở giữa chân màn. doi: hai mốc đổi lời khai (phần của dur): bụi cây và lính cao có bóng sừng → cầu dưới mưa → con ngựa."""
    t, u = g.t, g.t / dur
    if khung:
        _stage(g, w, h, warm)
    box = skia.Path()
    box.addRect(skia.Rect.MakeXYWH(-w / 2, -h, w, h))

    def rise(a, b, lag=0.):                     # rối cắm lên từ dưới rồi rút xuống
        up = spring(t - a * dur - lag, .5, 6., 9.)
        return (1 - up) * h * 1.15 + ease((t - b * dur + .45) / .45) * h * 1.2

    with g.clip(box), veil(g, -w / 2, -h, w, h, .62) as p:
        sway = lambda i: 1.6 * wob(t, i * 2.1, 2.3)       # noqa: E731
        g_ = p
        g_.rect(-w / 2, -34, w, 40, c, outline=False, shade_k=0)
        a, b = doi
        if u < a + .01:
            y = rise(0, a)
            with g_.at(-300, y - 30, rot=sway(1)):       # bụi cây
                q = rand('bụi cây', 15, 3)
                for i, (m, n, r) in enumerate(q):
                    g_.ellipse((m - .5) * 210, -70 - 120 * n, 38 + 26 * r, 34 + 20 * r, c, outline=False, shade_k=0)
                g_.line([(0, -60), (0, 40)], 20, c)
            y = rise(0, a, .25)
            with g_.at(60, y - 30, rot=sway(2)):         # lính cao lớn quá cỡ, giáo dựng cho oai
                nguoi(g_, 0, 0, 455, 'chi', c, hat='bui', thick=1.25)
                g_.line([(-70, 6), (-70, -500)], 11, c)
            y = rise(0, a, .55)
            with g_.at(330, y - 30, rot=sway(3), alpha=.62):   # cái bóng có sừng, nhạt vì ở xa màn
                nguoi(g_, 0, 0, 380, 'hai_tay', c, hat='sung', skirt=1., thick=1.2, face=-1)
        if a - .01 < u < b + .01:
            y = rise(a, b)
            with g_.at(0, y - 30, rot=sway(4) * .5):      # cây cầu vồng
                g_.path(smooth_path([(-420, 6), (-250, -96), (0, -150), (250, -96), (420, 6), (330, 6), (190, -66), (0, -104), (-190, -66), (-330, 6)], True), c, outline=False, shade_k=0)
                for i in range(-4, 5):
                    x = i * 78
                    top = -150 + 26 * (i / 2.6) ** 2
                    g_.line([(x, top + 14), (x, top - 58)], 8, c)
                g_.curve([(-330, -92), (-170, -178), (0, -206), (170, -178), (330, -92)], 9, c)
            y = rise(a, b, .3)
            nguoi(g_, 30, y - 168, 215, ('di', 'di2', .5 + .5 * math.sin(t * 5)), c, hat='bui', thick=1.2)
            fall = after(t, a * dur + .25, .4) * (1 - after(t, b * dur - .4, .4))
            q = rand('mưa rối', 46, 3)
            yy = (q[:, 1] * (h + 120) + t * 640) % (h + 120) - h - 60
            strokes(g_, (q[:, 0] - .5) * (w + 200) + 26, yy - 62, (q[:, 0] - .5) * (w + 200), yy, 5, .72 * fall, c)
        if u > b - .01:
            y = rise(b, 9.)
            hop = abs(math.sin(t * 5.2)) * 20
            thu(g_, 'ngua', -40 + 22 * math.sin(t * 2), y - 34 - hop, 232, c, buoc=t * 10.4)
    if khung:
        for i, x in enumerate((-300, 60, 330) if u < doi[0] else (-210, 210) if u < doi[1] else (-120, 60)):
            g.line([(x, 0), (x + 5 * sway(i), 84)], 8, '#a5713c')
            g.line([(x, 0), (x + 5 * sway(i), 84)], 2.5, '#e8bd80')


@asset('HC-VFX-034', 'Mưa lớn nhiều lớp và vũng nước loang', era='CQ', basis='mưa giông xối thẳng trên đường đất, nước đọng thành vũng nối nhau', tags=('khong_khi',), screen=True, at=(0, 0), dur=6., bg='HC-BG-990', look='cq_ngay_gio')
def downpour(g, dur=6., n=230, slant=.07, ground=(820, 1070), grow=5., alpha=1., c='#dbe6ea', mud='#4a3b2c', sky='#a9b8bd'):
    """ground: dải đất đọng vũng. grow: giây để vũng loang hết cỡ. Khác mưa xiên HC-VFX-004: màn nước đổ thẳng, dày, có vũng lớn dần."""
    t, (y0, y1) = g.t, ground
    k = ease(t / grow) * .8 + .2 * clamp(t / grow)
    g.c.drawRect(FULL, g.paint('#243038', .20 * alpha, mode='Multiply'))
    spots = ((300, .55, 330, 1.), (700, .22, 210, .55), (1040, .78, 430, .1), (1500, .40, 300, .35), (1790, .86, 260, .7), (90, .95, 260, .3))
    pools = skia.Path()
    for i, (x, v, r, p) in enumerate(spots):
        rr = r * (.16 + .84 * ease(clamp(k * 1.45 - p * .45)))
        pts = [(x + rr * math.cos(q) * (1 + .20 * math.sin(3 * q + i) + .10 * math.sin(5 * q + 2 * i)), lerp(y0, y1, v) + rr * .19 * math.sin(q) * (1 + .15 * math.sin(2 * q + i))) for q in np.linspace(0, TAU, 19)[:-1]]
        pools.addPath(smooth_path(pts, True))
    pools.setFillType(skia.PathFillType.kWinding)
    g.c.drawPath(pools, g.stroke_paint(mud, 15, .55 * alpha))
    g.c.drawPath(pools, skia.Paint(AntiAlias=True, Shader=linear((0, y0), (0, y1), [(shade(sky, .25), .92 * alpha), (sky, .9 * alpha), (shade(sky, -.45), .92 * alpha)])))
    g.c.save()
    g.c.clipPath(pools, skia.ClipOp.kIntersect, True)
    q = rand(f'{g.seed}vòng', 54, 5)
    per = .7 + .6 * q[:, 2]
    s, turn = (t / per + q[:, 3]) % 1., np.floor(t / per + q[:, 3])
    x = np.modf(np.abs(np.sin((turn + 1) * 12.9898 + q[:, 0] * 78.233)) * 43758.5453)[0] * W
    for px, v, k2 in zip(x, q[:, 1], s):
        z = .6 + .8 * v
        r = (8 + 74 * k2) * z
        py = lerp(y0, y1, v)
        g.c.drawOval(skia.Rect.MakeLTRB(px - r, py - r * .24, px + r, py + r * .24), g.stroke_paint('#f4fafb', 3.4 * z, .85 * (1 - k2) * alpha))
    g.c.restore()
    vein = alpha8(step(tile('màn mưa', 192, 48, 1.1, .16), .50, 1.))          # màn nước: vệt dọc theo từng cơn gió
    for i, (kx, v, a) in enumerate(((9., 1900, .34), (14., 2900, .30))):
        m = skia.Matrix()
        m.setScale(kx, 34)
        m.postSkew(-slant, 0)
        m.postTranslate(t * 210 * (1 + i), t * v % (48 * 34))
        gust = .62 + .38 * math.sin(t * 1.3 + i * 2)
        g.c.drawRect(FULL, skia.Paint(Color=color(c, a * gust * alpha), Shader=vein.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, LIN, m)))
    for i, (share, length, v, wd, a) in enumerate(((.62, 120, 1900, 2.2, .42), (.38, 260, 2900, 4.2, .40))):
        m = round(n * share)
        q = rand(f'{g.seed}xối{i}', m, 4)
        ln = length * (.7 + .6 * q[:, 3])
        y = (q[:, 1] * (H + 500) + t * v * (.9 + .2 * q[:, 2])) % (H + 500) - 160
        x = q[:, 0] * (W + 200) - 100 - slant * (y - H / 2)
        strokes(g, x + slant * ln, y - ln, x, y, wd, a * alpha, c)
    q = rand(f'{g.seed}tung', 60, 5)            # hạt nảy trên đất thành vương miện
    per = .34 + .22 * q[:, 2]
    s, turn = (t / per + q[:, 3]) % 1., np.floor(t / per + q[:, 3])
    x = np.modf(np.abs(np.sin((turn + 1) * 3.17 + q[:, 0] * 91.7)) * 9758.5453)[0] * W
    z = .6 + .9 * q[:, 1]
    y = lerp(y0, y1, q[:, 1])
    for d in (-1.5, -.7, 0, .8, 1.6):
        xx, up = x + d * 21 * z * s, 44 * z * np.sin(np.pi * s) * (1 - .22 * abs(d))
        motes(g, xx, y - up, 3.1 * z, .85 * (1 - s) * alpha, '#f6fbfc', levels=3, sizes=2)
    for i, (a, b, d, e) in enumerate(rand('bụi nước', 14, 4)):
        sprite(g, puff('nước', '#c3d0d3', '#eef5f6'), ((a * 2300 + t * 60 * (.5 + d)) % 2300) - 190, lerp(y0 - 20, y1 - 60, b), 190 + 90 * e, .26 * alpha, sy=.36)


@asset('HC-VFX-035', 'Sương đất thấp và bụi tường sụp', era='MED', basis='tường đất nện sụp vì ngấm nước: bụi lăn sát đất, cục đất rơi; không có người trong vùng sụp', tags=('khong_khi',), at=(1330, 890), dur=6., bg='HC-BG-990', look='med_lang_chieu')
def wall_dust(g, dur=6., tall=380, reach=1050, fall=.35, c='#a78a62', lit='#f0dcb4', fog='#d9ddd8', strength=1., tuong=True):
    """Gốc ở chân tường. fall: giây bắt đầu sụp. Bụi trào hai bên thành sóng lăn, sương thấp bị đẩy giạt ra rồi khép lại."""
    t, e = g.t, g.t - fall
    if tuong:                                   # chân tường còn lại, mép vỡ
        drop = ease(e / .55)
        top = lerp(tall, tall * .34, drop)
        ragged = [(-150 + 300 * i / 13 + 7 * math.sin(i * 5.), -top + (20 * math.sin(i * .9 + 1) + 11 * math.sin(i * 2.9)) * (.25 + 1.5 * drop) - 40 * drop * math.sin(i * .24)) for i in range(14)]
        g.poly([(-168, 8), *ragged, (168, 8)], '#9a7a54')
        for i in range(1, 5):
            if i * 74 < top - 24:
                g.line([(-152, -i * 74), (150, -i * 74 - 5)], 4, '#6d5438', .6)
    if e > 0:
        q = rand('cục đất', 26, 6)
        for a, b, d, r, s, w in q:
            age = e - .25 * a
            if age <= 0:
                continue
            y0, vx = -tall * (.45 + .5 * b), (d - .5) * 620
            land = math.sqrt(2 * -y0 / 1500)
            m = min(age, land)
            x, y = (d - .5) * 260 + vx * m + (vx * .22 * (1 - math.exp(-5 * (age - land))) if age > land else 0), y0 + 750 * m * m
            y -= 46 * r * abs(math.sin((age - land) * 10)) * math.exp(-(age - land) * 6) if age > land else 0
            rr = 11 + 26 * r
            with g.at(x, min(y, 0) + 22 * w, rot=s * 360 + (d - .5) * 700 * min(age, land + .3)):
                g.poly([(-rr, -rr * .5), (-rr * .2, -rr * .8), (rr * .9, -rr * .4), (rr * .8, rr * .5), (-rr * .3, rr * .7)], mix('#8a6a45', '#b08d60', w), width=3)
    x0, w = -reach * 1.25, reach * 2.5
    with veil(g, x0, -tall * 1.9, w, tall * 1.9 + 190, .30) as p:
        part = 1.15 * ease(e / 1.6) * (1 - ease((e - 2.6) / 3.2)) if e > 0 else 0      # sương bị đẩy giạt khỏi chân tường
        for i, (a, b, d, r) in enumerate(rand('sương đất', 34, 4)):
            x = ((a * w + t * 26 * (.5 + d)) % w) + x0
            push = math.exp(-abs(x) / (reach * .6)) * part
            x += math.copysign(reach * .55 * push, x)
            sprite(p, puff(f'sđ{i % 4}', shade(fog, -.1), fog), x, 40 + 90 * b, 230 + 90 * r, strength * .46 * (1 - .75 * push), sy=.34)
        if e > 0:
            for i, (a, b, d, r, s) in enumerate(rand('bụi sụp', 78, 5)):
                side = 1 if i % 2 else -1
                age = e - .30 * a
                life = 2.6 + 2.9 * d
                if not 0 < age < life:
                    continue
                k = age / life
                far = reach * (.10 + .90 * b) * (1 - math.exp(-age * 1.9))
                roll = 46 * math.sin(age * 5 - b * 4) * math.exp(-age * 1.1)
                y = -(tall * (.9 - .75 * b) * (1 - math.exp(-age * 2.2)) * (.35 + .65 * s)) - roll * .6 + 14
                rad = (54 + 215 * (1 - math.exp(-age * 1.3))) * (.62 + .5 * r) * (1 - .30 * b)
                sprite(p, puff(f'bs{i % 5}', c, lit, 144, .9), side * far, y, rad, strength * .80 * ease(age / .16) * (1 - k) ** 1.1, rot=side * (60 * age + 360 * s), sy=.86)


# ================================================================ nghe thành hình
@lru_cache(maxsize=24)
def _nghe(who, gw, gh):
    """Mặt nạ các bóng người cho cảnh nhìn bằng tai: (nổi khối, đường viền)."""
    m = mask_of(W, H, lambda g: [nguoi(g, x, y, h, pose, '#fff', face=f, hat=hat, skirt=sk) for x, y, h, pose, f, hat, sk in who], gw, gh)
    edge = np.hypot(*np.gradient(smudge(m, 1)))
    return smudge(m, 9), m, np.clip(edge * 2.6, 0, 1)


@asset('HC-VFX-036', 'Cảnh nhìn bằng tai, vòng âm vẽ dáng người trong tối', era='MED', basis='hư cấu: cách một nghệ nhân mù nghe ra căn phòng, tiếng gậy và tiếng chân thành vòng', tags=('do_hoa',), screen=True, at=(0, 0), dur=6., look='med_lang_chieu')
def hearing(g, dur=6., hits=((.1, 1180, 905), (1.5, 1330, 905), (2.9, 1470, 905), (4.3, 420, 700)), speed=760., dark=.86, c='#9fdcec', warm='#ffe2a0', who=None):
    """hits: (giây, x, y) nơi phát tiếng. who: (x, y, cao, dáng, hướng, mũ, váy) từng người; mặc định một ông cụ chống gậy đi ngang và một đứa trẻ ngồi nghe."""
    t, gw, gh = g.t, 640, 360
    n = sum(t >= h[0] for h in hits)
    walk = min(2, max(0, n - 1))
    who = who or ((1180 + 145 * walk, 905, 520, 'di' if walk % 2 == 0 else 'di2', 1, 'khan', 0.), (420, 905, 400, 'ngoi', 1, 'bui', 0.), (1690, 905, 560, 'nghe', -1, '', 1.))
    bump, body, edge = _nghe(tuple(tuple(w) for w in who), gw, gh)
    x, y = grid(gw, gh)
    glow, rim, wash = (np.zeros((gh, gw), np.float32) for _ in range(3))
    for h, hx, hy in hits:
        age = t - h
        if not 0 < age < 3.2:
            continue
        d = np.sqrt((x - hx) ** 2 + ((y - hy) * 1.12) ** 2)
        front = speed * age
        env = np.where(d < front, np.exp(-(front - d) / (340 + 160 * age)), np.exp(-((d - front) / 16) ** 2)) * math.exp(-age * .30) * min(1., (3.2 - age) * 1.4)
        line = step(np.cos(TAU * (d - 64 * bump) / 27 - 5 * age), .30, .95)
        glow += env * line * (.58 + .9 * body)
        rim += env * edge * 2.4
        wash += env
    lum = np.clip(glow, 0, 1)
    al = dark * after(t, 0, .25) if t < .25 else dark
    k = np.clip(lum + rim, 0, 1)[..., None]
    w = np.clip(rim * 1.3 + lum * body * .8, 0, 1)[..., None]
    sea = np.clip(wash * 1.15, 0, 1)[..., None]
    col = (np.asarray(rgb('#04060d'), np.float32) * (1 - sea) + np.asarray(rgb('#2f6f93'), np.float32) * sea) * (1 - k) + (np.asarray(rgb(c), np.float32) * (1 - w) + np.asarray(rgb(warm), np.float32) * w) * k
    K.cover(g, np.maximum(al, k[..., 0]), col)
    for h, hx, hy in hits:                      # chỗ phát tiếng
        age = t - h
        if 0 < age < .5:
            g.glow(hx, hy, 60 + 240 * age, warm, .9 * (1 - age / .5))


BIA = [(-.30, 0), (-.30, -.42), (-.30, -.78), (-.20, -.97), (0, -1.04), (.20, -.97), (.30, -.78), (.30, -.42), (.30, 0), (.10, 0), (-.10, 0)]            # bia mộ
MUI = [(-1.25, 0), (-1.52, -.32), (-1.72, -.78), (-1.30, -.60), (-.55, -.46), (.35, -.44), (1.15, -.60), (1.72, -.98), (1.50, -.34), (1.12, 0), (0, .10)]  # thân thuyền, mũi vút


@asset('HC-VFX-037', 'Hạm đội ma hiện từ tiếng đàn', era='MED', basis='nghĩa địa bên biển thành thủy trận trong lời hát đàn tì bà; thuyền là hình cắt, không cờ hiệu thật', tags=('do_hoa',), at=(0, 0), z=-20, dur=8., bg='HC-BG-990', look='ww1_lan_dem')
def ghost_fleet(g, dur=8., notes=(.3, 1.1, 1.7, 2.6, 3.2, 3.9, 4.8, 5.7, 6.6), start=.9, end=5., horizon=560, c='#cfe6ee', stone='#7d8b92', deep='#0a1726', strength=1.):
    """Gốc ở góc trên trái cảnh toàn, vẽ sau lưng người đàn, giữ nguyên trời của bối cảnh. notes: giây từng tiếng gảy (sóng dội trên bốn dây dưới khung). start..end: bia mộ → mũi thuyền, cỏ → sóng, sương → buồm."""
    t = g.t
    k = clamp((t - start) / (end - start))
    ring = sum(math.exp(-(t - n) * 2.4) for n in notes if t > n)
    g.c.drawRect(skia.Rect.MakeLTRB(-420, horizon + 40, W + 420, H + 260), g.paint(deep, .62 * strength * after(t, 0, .8), 30))
    g.c.drawRect(skia.Rect.MakeLTRB(-420, horizon - 40, W + 420, H + 260), skia.Paint(Shader=linear((0, horizon - 40), (0, H), [('#1d4152', 0), ('#1d4152', .55 * ease(k * 1.4) * strength), ('#081420', .8 * ease(k * 1.4) * strength)])))
    g.glow(960, horizon - 20, 900, '#8fc3d6', .30 * strength * (.5 + .5 * k) + .10 * min(1, ring), sy=.36)
    rows = [(170, .10, .0), (520, .04, .10), (860, .0, .05), (1190, .06, .16), (1530, .02, .08), (1800, .12, .2), (330, .42, .22), (1010, .50, .30), (1640, .40, .26)]
    q = rand('cỏ mộ', 210, 5)
    kk = ease(clamp(k * 1.25))
    grass, wave = skia.Path(), skia.Path()
    for i, (a, b, d, e, s) in enumerate(q):                         # cỏ ngả xuống thành lưng sóng
        v = b ** 1.3
        x, y = a * (W + 200) - 100, horizon + 14 + v * 330
        z = .45 + 1.3 * v
        h = (24 + 44 * d) * z * (1 - kk)
        lean = 12 * z * math.sin(t * 1.4 + a * 9) + 26 * kk * z
        ln = (46 + 80 * e) * z * kk
        lift = 11 * z * kk * math.sin(t * 1.9 + a * 14 + v * 6)
        path = wave if s < .45 else grass
        path.moveTo(x - ln, y + lift * .4)
        path.quadTo(x + lean * (1 - kk), y - h * .6 - 13 * z * kk + lift, x + lean + ln, y - h + lift * .4)
    g.c.drawPath(grass, g.stroke_paint(mix('#5b7a66', '#8fc6d6', kk), 3.4, .75 * strength))
    g.c.drawPath(wave, g.stroke_paint(mix('#7d9a7c', c, kk), 4.6, .85 * strength))
    order = sorted(range(9), key=lambda i: rows[i][1])
    for i in order:
        x, v, lag = rows[i]
        m = ease(clamp((k - lag) / .62))
        z = 88 * (1 + 1.5 * v)
        y = horizon + 26 + v * 330 + 9 * m * math.sin(t * 1.3 + i)
        dx = 46 * m * math.sin(t * .35 + i * 1.7) + 24 * m * (t - start) * .5
        if True:
            size = z * lerp(1.28, 1.36, m)
            pts = [(lerp(p[0], r[0], m) * size, lerp(p[1], r[1], m) * size) for p, r in zip(BIA, MUI)]
            with g.at(x + dx, y, rot=2.6 * m * math.sin(t * 1.3 + i)):
                f = skia.Path(smooth_path(pts, True) if m > .5 else line_path(pts))
                g.c.drawPath(f, g.paint(c, .30 * m * strength, 16))
                g.c.drawPath(f, g.paint(mix(stone, '#e2f2f6', m), (.95 - .22 * m) * strength))
                g.c.drawPath(f, g.stroke_paint(mix('#39464e', '#ffffff', m), 3.4, .9 * strength))
                if m < .55:
                    for j in range(3):
                        g.line([(0 if j else 0, -(.80 - .20 * j) * size), (0, -(.68 - .20 * j) * size)], 6, '#39464e', 1 - m / .55)
                if m > .25:                     # sương dựng thành buồm nan ngang
                    sm = ease((m - .25) / .75)
                    hh, bw = 2.35 * size * sm, .74 * size
                    belly = .20 * size * (1 + .3 * math.sin(t * 1.1 + i))
                    sail = smooth_path([(-bw * .8, -.52 * size), (-bw * .72 - belly * .2, -.52 * size - hh * .5), (-bw * .66, -.52 * size - hh), (bw * .60, -.52 * size - hh * .94), (bw * .74 + belly, -.52 * size - hh * .5), (bw * .8, -.52 * size)], True)
                    g.c.drawPath(sail, g.paint(c, .52 * sm * strength, 5))
                    g.c.drawPath(sail, g.stroke_paint('#ffffff', 2.6, .6 * sm * strength))
                    for j in range(1, 5):
                        yy = -.52 * size - hh * j / 5
                        g.curve([(-bw * .74, yy), (0, yy + 5), (bw * .72 + belly * .8, yy)], 2.4, '#ffffff', .5 * sm * strength)
        for j in range(4):                      # sương thấp gom lại phía trên thuyền
            a, b, d, e = rand(f'sương {i}', 4, 4)[j]
            sm = ease(clamp((m - .1) / .7))
            sx, sy = x + dx + lerp((a - .5) * 520, (b - .5) * 150, sm), lerp(y + 6, y - z * (1.2 + 1.7 * j / 3), sm)
            sprite(g, puff(f'ma{j}', '#7fa2b0', c, 96), sx, sy, z * (1.5 - .45 * sm), (.36 - .20 * sm) * strength, sy=lerp(.36, .8, sm))
    for j in range(4):                          # bốn dây tì bà, dội theo tiếng gảy
        y = 905 + 46 * j
        amp = 15 * sum(math.exp(-(t - n) * 2.8) * math.sin((t - n) * (30 + 5 * j)) for a, n in enumerate(notes) if t > n and a % 4 == j or t > n and a % 3 == j % 3)
        pts = [(x, y + amp * max(0, math.sin(math.pi * clamp((x + 300) / (W + 600)))) * math.sin(x / 110 + j)) for x in range(-420, W + 421, 60)]
        g.curve(pts, 9 - 1.5 * j, '#0b1118', .5 * strength)
        g.curve(pts, 5 - .8 * j, '#ffe9ba', (.62 + .38 * min(1, abs(amp) / 8)) * strength)


# ================================================================ chữ thành việc
@lru_cache(maxsize=64)
def diem(path_key, n):
    """n điểm rải đều theo nét của một dòng chữ: khóa (chữ, cỡ, kiểu)."""
    p, _ = chu(*path_key)
    m, parts = skia.PathMeasure(p, False), []
    while True:
        parts.append(m.getLength())
        if not m.nextContour():
            break
    total, out, m, i, run = sum(parts), [], skia.PathMeasure(p, False), 0, 0.
    for j in range(n):
        s = (j + .5) / n * total
        while i < len(parts) - 1 and s > run + parts[i]:
            run += parts[i]
            i += 1
            m.nextContour()
        out.append(tuple(m.getPosTan(clamp(s - run, 0, parts[i]))[0]))
    return np.array([(q.x(), q.y()) if hasattr(q, 'x') else q for q in out], float)


@lru_cache(maxsize=64)
def diem_nguoi(pose, n, sway=0.):
    """n điểm rải theo xương và đầu của bóng người cao 1."""
    J = K.khop(pose, sway)
    segs = [(J['neck'], J['hip'])] + [(J[k][i], J[k][i + 1]) for k in ('a1', 'a2', 'l1', 'l2') for i in (0, 1)]
    ln = [math.dist(a, b) for a, b in segs]
    out, head = [], n // 4
    for j in range(head):
        a, r = j * 2.39996, .074 * math.sqrt((j + .5) / head)
        out.append((J['head'][0] + r * math.cos(a), J['head'][1] + r * math.sin(a)))
    s, tot = 0., sum(ln)
    for j in range(n - head):
        s, i = (j + .5) / (n - head) * tot, 0
        while i < len(ln) - 1 and s > ln[i]:
            s -= ln[i]
            i += 1
        (x0, y0), (x1, y1) = segs[i]
        k = s / ln[i]
        off = .022 * ((j * 7) % 5 - 2) / 2
        out.append((x0 + (x1 - x0) * k + off, y0 + (y1 - y0) * k))
    return np.array(out)


@asset('HC-VFX-038', 'Ghi chú bên lề hóa thành người viết nhỏ xíu', era='MED', basis='lề sách chép tay có lời của nhiều người đọc; người tí hon là hư cấu', tags=('chu', 'do_hoa'), at=(1290, 960), dur=8., look='ww1_van_phong')
def margin_men(g, dur=8., loi=('Cho quế vào.', 'Đừng nghe nó!'), w=860, h=800, ink='#a3281c', ink2='#22456b', giay=True, start=(1.1, 2.3), morph=1.1):
    """Gốc ở giữa mép dưới trang sách. loi: hai lời ghi bên lề, mỗi lời hóa thành một người viết. start: giây từng lời bắt đầu tách khỏi giấy."""
    t = g.t
    if giay:
        g.rect(-w / 2 + 12, -h + 14, w, h, '#2a1a10', outline=False, shade_k=0, alpha=.35)
        g.rect(-w / 2, -h, w, h, '#ecd9ae', width=4, shade_k=0)
        g.c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h, w, h), grain(alpha8(tile('trang cũ', 128, 128, 2.)), -w / 2, -h, w / 128, h / 128, '#a77b41', .34))
        for i in range(11):                     # thân sách: dòng chép dày, chỉ là vạch
            dash_text(g, -w / 2 + 50, -h + 92 + i * 62, w * .43, 44, '#4a3526', .62, f'dòng{i}', 6)
        g.line([(-w * .5 + w * .53, -h + 40), (-w * .5 + w * .53, -40)], 3, ink, .7)
        g.line([(-w * .5 + w * .545, -h + 40), (-w * .5 + w * .545, -40)], 1.6, ink, .6)
    cx = w * .275
    spots = ((cx, -h + 150, 1, 'chong_nanh', 'chi_cao', 'non', ink), (cx, -h * .42 + 20, -1, 'chi', 'chong_nanh', 'khan', ink2))
    for i, (x, y, face, p0, p1, hat, c) in enumerate(spots):
        k = clamp((t - start[i]) / morph)
        size = 56
        path, tw = chu(loi[i], size, 'Italic')
        foot, tall = y + 214, 262
        if k < 1:
            a = 1 - ease(k * 3)
            with g.at(x, y + 8):
                g.c.drawPath(path, g.paint(c, max(.16, a)))
                g.curve([(-tw / 2, 18), (0, 26), (tw / 2, 15)], 4, c, a * .8)
            if k > 0:                           # mực rời giấy, từng chấm chạy về đúng chỗ trên người
                n = 230
                A = diem((loi[i], size, 'Italic'), n) + (x, y + 8)
                B = diem_nguoi(p0, n) * (face * tall, tall) + (x, foot)
                lag = np.linspace(0, .42, n)
                q = step(k - lag, 0, .56)[:, None]
                arc = np.sin(np.pi * q) * np.stack([56 * np.sin(np.arange(n) * 1.7), -46 + 30 * np.cos(np.arange(n) * 2.3)], 1)
                P = A * (1 - q) + B * q + arc
                motes(g, P[:, 0], P[:, 1], 3.2 + 4.6 * q[:, 0], .95, c, levels=2, sizes=3)
        if k >= .93:
            e = t - start[i] - morph * .93
            beat = t * 3.1 + i * 1.57
            s = ease(.5 + .9 * math.sin(beat))          # người này nói thì người kia chống nạnh
            hop = 16 * max(0, math.sin(beat)) ** 3 * min(1, e)
            nguoi(g, x + 7 * math.sin(beat * 2) * s, foot - hop, tall * (1 + .06 * math.exp(-e * 6) * math.sin(e * 22)), (p0, p1, s if i else s), c, face=face, hat=hat, skirt=.55 if i else 0, a=after(e, 0, .12), sway=4 * math.sin(beat * 2) * s)
            if s > .55:                         # lời cãi: nét nguệch ngoạc bắn ra
                for j in range(3):
                    a = math.radians(-58 + 34 * j)
                    r0, r1 = 58, 88 + 14 * math.sin(t * 17 + j)
                    hx, hy = x + face * tall * .05, foot - hop - tall * .93
                    g.line([(hx + face * r0 * math.cos(a), hy + r0 * math.sin(a)), (hx + face * r1 * math.cos(a), hy + r1 * math.sin(a))], 7, c, (s - .55) / .45)


# ================================================================ trời nóng, màu phim
@lru_cache(maxsize=2)
def _town():
    def draw(g):
        c = '#4d5a63'
        for x, w, h in ((40, 90, 60), (150, 70, 84), (240, 120, 56), (380, 80, 78), (480, 110, 52)):
            g.rect(x, 130 - h, w, h, c, outline=False, shade_k=0)
        for x, r, y in ((186, 36, 48), (420, 40, 54)):
            g.ellipse(x, y, r, r * .9, c, outline=False, shade_k=0)
            g.line([(x, y - r), (x, y - r - 20)], 5, c)
        for x, h in ((130, 118), (345, 104), (600, 112), (640, 92)):
            g.curve([(x, 130), (x + 6, 130 - h * .5), (x + 2, 130 - h)], 7, c)
            for a in range(-3, 4):
                g.curve([(x + 2, 130 - h), (x + 2 + a * 9, 130 - h - 15 + 3 * abs(a)), (x + 2 + a * 17, 130 - h + 4 * abs(a) - 2)], 5, c)
    return bake(680, 130, draw)


@asset('HC-VFX-039', 'Ảo ảnh hơi nóng và bão cát nuốt khung', era='MED', basis='ảo ảnh hồ nước trên sa mạc nóng, tường cát cuộn tới; quan sát tự nhiên', tags=('khong_khi',), screen=True, at=(0, 0), dur=8., bg='HC-BG-990', look='med_lang_chieu')
def mirage_storm(g, dur=8., horizon=640, storm=(3., 7.2), facing=-1, colors=('#e2a94e', '#8f5a2c', '#120b08'), glim=True):
    """storm: giây tường cát ló ra và giây nuốt trọn khung. facing: −1 bão đi từ phải sang trái. Màu đi vàng → nâu → đen."""
    t = g.t
    heat = 1 - after(t, storm[0], 2.)
    if heat > 0:
        r0, r1 = (horizon - 110) // 2, (horizon + 130) // 2
        img = nen(g)
        if img is not None:                     # không khí run: cả dải nền sau chân trời gợn thật
            a = img.toarray(colorType=skia.kBGRA_8888_ColorType)[r0:r1].astype(np.float32)
            yy, xx = np.mgrid[0:r1 - r0, 0:960].astype(np.float32)
            band = np.sin(np.linspace(0, math.pi, r1 - r0))[:, None]
            sx = np.clip(xx + band * 4.2 * np.sin(yy * .33 + t * 8 + 1.1 * np.sin(xx * .021 + t * 2)), 0, 958.9)
            i0 = sx.astype(int)
            f, row = (sx - i0)[..., None], np.arange(r1 - r0)[:, None]
            out = (a[row, i0] * (1 - f) + a[row, i0 + 1] * f) * (band * heat)[..., None]
            g.c.drawImageRect(skia.Image.fromarray(out.astype(np.uint8), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType), skia.Rect.MakeLTRB(0, r0 * 2, W, r1 * 2), LIN, skia.Paint())
        for i in range(9):                      # hồ nước giả: vệt bạc nằm ngang, phập phồng
            a, b, d, e = rand('hồ giả', 9, 4)[i]
            w = 420 + 520 * a
            x = 300 + 1320 * b + 26 * math.sin(t * .7 + i)
            y = horizon + 8 + 62 * d + 3 * math.sin(t * 5 + i * 2)
            th = 8 + 17 * e
            g.c.drawOval(skia.Rect.MakeLTRB(x - w / 2, y - th / 2, x + w / 2, y + th / 2), g.paint('#eef6f4', .62 * heat * (.7 + .3 * math.sin(t * 6 + i * 1.3)), 5))
        town = _town()
        for flip in (0, 1):                     # làng ảo lơ lửng trên hồ, có bóng lộn ngược
            for j in range(65):
                s = j / 65
                wave = .30 + .70 * (s if not flip else 1 - s)
                off = 7 * math.sin(j * .24 + t * 6) * wave + 3.2 * math.sin(j * .53 - t * 4.3)
                yy = horizon - 4 + (-150 + 150 * s if not flip else 104 * s)
                src = skia.Rect.MakeXYWH(0, 130 * (s if not flip else 1 - s - 1 / 65), 680, 2)
                g.c.drawImageRect(town, src, skia.Rect.MakeXYWH(930 + off, yy, 790, 2.7 if not flip else 2.), LIN, skia.Paint(Alphaf=heat * (.80 if not flip else .42)))
    k = clamp((t - storm[0]) / (storm[1] - storm[0]))
    if k > 0:
        c0, c1, c2 = colors
        hue = lambda q: mix(c0, c1, q * 2) if q < .5 else mix(c1, c2, q * 2 - 1)          # noqa: E731
        lead = lerp(W * 1.12, -W * .42, ease(k))                        # mép tường ở ngang mặt đất
        with veil(g, 0, 0, W, H, .3) as p:
            if facing > 0:
                p.c.translate(W, 0)
                p.c.scale(-1, 1)
            q = rand('cuộn cát', 96, 6)
            for layer in range(4):                                      # bốn lớp từ xa (nhạt, đi trước) tới gần (sẫm, đi sau)
                sel = q[layer * 24:(layer + 1) * 24]
                dark = clamp(ease(k) * 1.12 - .22 + .16 * layer)
                edge = lead + 215 * layer - 150
                p.c.drawRect(skia.Rect.MakeLTRB(edge + 190, -10, W + 700, H + 10), skia.Paint(Shader=linear((edge + 190, 0), (edge + 520, 0), [(hue(dark), 0), (hue(dark), .93)])))
                body = puff(f'cát{layer}', hue(clamp(dark + .16)), hue(clamp(dark - .20)), 144, .6)
                for a, b, d, e, s, w in sel:
                    y = H * 1.08 - H * 1.18 * a
                    lean = -.26 * (H - y) * (1 - k)                      # đỉnh tường đổ về trước
                    turn = t * (.8 + .7 * d) + e * TAU
                    r = 190 + 150 * s
                    x = edge + lean + 90 * b + 46 * math.cos(turn) + 60
                    sprite(p, body, x, y + 42 * math.sin(turn), r, .96, rot=-math.degrees(turn) * .55)
                    sprite(p, body, x + 260 + 160 * w, y + 60 * math.sin(turn + 2), r * 1.35, .85, rot=-math.degrees(turn) * .4)
        if k > .86:
            g.c.drawRect(FULL, g.paint(c2, ease((k - .86) / .14)))
        if glim and k > .8:                     # trong lòng bão chỉ còn vài vệt cát lóe
            q = rand('cát lóe', 46, 3)
            v = facing * t * 1500
            xs, ys = (q[:, 0] * 2400 + v * (.6 + .5 * q[:, 2])) % 2400 - 240, q[:, 1] * H
            strokes(g, xs, ys, xs - facing * 150, ys - 16, 3, .30 * (k - .8) / .2, '#d99a4c')


@lru_cache(maxsize=4)
def _tints(gw, gh):
    """Ba lớp màu nhuộm phim, mỗi giả thuyết một nguồn sáng khác: cửa sổ rực góc phải, khói đục từ dưới, mưa sáng dọc."""
    x, y = grid(gw, gh)
    x, y = x / W, y / H
    n = tile('nhuộm', 256, 144, 2.)[np.ix_(np.arange(gh) * 144 // gh, np.arange(gw) * 256 // gw)]
    v = lambda c: np.asarray(rgb(c), np.float32)[None, None, :]       # noqa: E731
    r = np.exp(-(((x - .86) / .36) ** 2 + ((y - .20) / .55) ** 2))
    red = v('#7c1712') + (v('#ffb08a') - v('#7c1712')) * np.clip(r + .16 + .12 * (n - .5), 0, 1)[..., None]
    s = np.clip(1.25 - y * 1.25 - .55 * (n - .5) * step(y, .02, .6), 0, 1)
    brown = v('#4a2f16') + (v('#ffe0a6') - v('#4a2f16')) * s[..., None]
    b = np.clip(.18 + .62 * np.exp(-((np.abs(((x * 4 + .10) % 1.) - .5)) / .17) ** 2) * (1 - .45 * y) + .10 * (n - .5), 0, 1)
    blue = v('#0b2a78') + (v('#9fd2ff') - v('#0b2a78')) * b[..., None]
    return red, brown, blue


@asset('HC-VFX-040', 'Màu phim đổi theo từng giả thuyết, đỏ, nâu, xanh', era='MED', basis='nhuộm màu cả đoạn phim để tách từng lời kể, cách điệu', tags=('do_hoa', 'anh_sang'), screen=True, at=(0, 0), dur=7.5)
def hypothesis_tint(g, dur=7.5, doi=(.33, .66), sweep=.75, amount=.92, thu_tu=(0, 1, 2)):
    """doi: mốc đổi giả thuyết (phần của dur), màu mới quét ngang như cọ nhuộm. thu_tu: 0 đỏ cửa sổ rực, 1 nâu khói, 2 xanh song mưa."""
    t, gw, gh = g.t, 480, 270
    fields = _tints(gw, gh)
    x, y = grid(gw, gh)
    n = tile('cọ nhuộm', 128, 135, 1.5, 6.)[np.ix_(np.arange(gh) // 2, np.arange(gw) * 128 // gw)]
    cur, edge = fields[thu_tu[0]], np.zeros((gh, gw), np.float32)
    for i, d in enumerate(doi):
        k = clamp((t - d * dur) / sweep)
        if k <= 0:
            break
        f = 1.35 * ease(k) - (x / W + .12 * y / H + .22 * (n - .5)) - .08
        m = step(f, 0, .045)[..., None]
        cur = cur * (1 - m) + fields[thu_tu[i + 1]] * m
        if k < 1:
            edge = edge + np.exp(-((f - .02) / .022) ** 2)
    drift = 1 + .035 * math.sin(t * 9.1) + .025 * math.sin(t * 13.7)        # phim nhuộm tay không đều màu
    a = np.clip(255 - (255 - cur * drift) * amount, 0, 255)
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kMultiply)
    g.c.drawImageRect(opaque(a), FULL, LIN, p)
    lay(g, opaque(cur), 0, 0, W, H, .27)
    if edge.any():
        K.cover(g, np.clip(edge, 0, 1) * .75, '#fff3d6', .3)


# ================================================================ chữ khắc
def _vo_cay(w, h, i):
    """Đường viền một mảnh vỏ bạch dương, mép ghép răng khớp với mảnh kế."""
    rnd = np.random.default_rng(40 + i)
    top = [(-w / 2 + w * k / 9, -h / 2 + rnd.uniform(-7, 7)) for k in range(10)]
    low = [(w / 2 - w * k / 9, h / 2 + rnd.uniform(-7, 7)) for k in range(10)]
    left = [(-w / 2 + 13 * (-1) ** k, h / 2 - h * k / 6) for k in range(1, 6)]
    right = [(w / 2 + 13 * (-1) ** k, -h / 2 + h * k / 6) for k in range(1, 6)]
    return line_path(top + right + low + left)


@asset('HC-VFX-041', 'Chữ khắc phát sáng, đổi thể loại phim theo từng mảnh', era='MED', basis='thư khắc trên vỏ bạch dương ở Novgorod; chữ sáng và đổi màu là cách kể, lời thư hư cấu', tags=('chu', 'do_hoa'), at=(1330, 560), dur=9., look='ww1_van_phong')
def bark_genres(g, dur=9., manh=('Ba lần nó tìm đến', 'đã đốt cả', 'về trước khi băng tan'), starts=(.2, 3.1, 6.0), w=760, h=176, write=1.5):
    """Gốc ở giữa chồng mảnh. Mảnh 1 lãng mạn (cánh hoa, hồng ấm), mảnh 2 lửa (lưỡi lửa dọc chữ), mảnh 3 băng (tinh thể mọc). starts: giây từng mảnh trượt vào."""
    t = g.t
    live = max((i for i, s in enumerate(starts) if t >= s), default=0)
    tone = ('#ff9aa8', '#ff6a1e', '#8fdcff')
    for i in range(len(manh)):                  # quầng màu thể loại phủ quanh
        k = after(t, starts[i], 1.) * (1 - after(t, starts[i + 1], .8) if i + 1 < len(starts) else 1)
        if k > 0:
            fl = 1 if i != 1 else .82 + .18 * wob(t, 1., 8.)
            g.glow(0, (i - 1) * h * 1.08, 760, tone[i], .62 * k * fl, sy=.72)
    for i, txt in enumerate(manh):
        e = t - starts[i]
        if e <= 0:
            continue
        slide = 1 - spring(e, .5, 5., 7.)
        now = i == live
        with g.at((-34, 30, -12)[i] + (900, -900, 900)[i] * slide, (i - 1) * h * 1.02, rot=(-1.6, 1.2, -.8)[i] + 9 * slide):
            edge = _vo_cay(w, h, i)
            if i == 1 and now:                  # lưỡi lửa liếm quanh mảnh, nằm sau chữ
                up = after(e, .5, 1.2)
                for z, cc, aa in ((1., '#d93a14', .85), (.66, '#ff9a22', .95), (.36, '#ffe38a', .95)):
                    for j, (a, b, c, d) in enumerate(rand('lửa chữ', 46, 4)):
                        x = (a - .5) * w * 1.02
                        ph = (t * (.9 + .7 * b) + c) % 1.
                        hh = (74 + 120 * d) * math.sin(math.pi * ph) ** .7 * up * z
                        side, y0 = (-1, -h / 2 + 20) if j % 3 else (1, h / 2 - 34)
                        if side > 0:
                            hh *= .8
                        sw, bw = 20 * math.sin(t * 6 + j), (22 + 16 * b) * z
                        base = y0 if side < 0 else h / 2 + 24
                        if hh > 8:
                            g.path(smooth_path([(x - bw, base), (x - bw * .8 + sw * .2, base - hh * .5), (x + sw, base - hh), (x + bw * .8 + sw * .2, base - hh * .45), (x + bw, base)], True), cc, outline=False, shade_k=0, alpha=aa)
            g.c.save()
            g.c.translate(7, 11)
            g.c.drawPath(edge, g.paint('#1a0f08', .45, 6))
            g.c.restore()
            g.path(edge, '#d9b98c', shade_k=0, width=4)
            with g.clip(edge):
                g.vgrad(-w / 2, -h / 2, w, h, ['#efd9b4', '#d3ad7a', '#9c7447'], alpha=.75)
                for a, b, c, d in rand(f'vỏ{i}', 26, 4):
                    x, y = (a - .5) * w, (b - .5) * h
                    g.line([(x, y), (x + 18 + 52 * c, y)], 2 + 3 * d, '#5c3d22', .55)
            size = 76 if len(txt) < 18 else 66
            path, tw = chu(txt, size, 'Regular', 'center', 2.)
            k = clamp((e - .45) / write)
            g.c.save()
            g.c.translate(0, size * .30)
            g.c.drawPath(path, g.stroke_paint('#4a2c15', 2.2, .8))
            box = skia.Rect.MakeLTRB(-tw / 2 - 30, -size * 1.4, -tw / 2 + (tw + 30) * k, size)
            g.c.save()
            g.c.clipRect(box)
            hot = tone[i] if now else mix(tone[i], '#6d4422', .72)
            if now:
                g.c.drawPath(path, g.stroke_paint(tone[i], 15, .50, 9))
            g.c.drawPath(path, g.stroke_paint(shade(hot, -.55 if i != 1 else -.4), 6, .95))
            g.c.drawPath(path, g.paint(shade(hot, .72) if now else hot))
            g.c.restore()
            if 0 < k < 1:
                g.glow(-tw / 2 + (tw + 30) * k - 14, -size * .3, 52, '#ffffff', .95)
            g.c.restore()
            if i == 2 and now:                  # tinh thể băng mọc từ mép vào
                for j, (a, b, c, d) in enumerate(rand('băng chữ', 30, 4)):
                    up = 1 if j % 2 else -1
                    x, y, ln = (a - .5) * w, up * h / 2, (22 + 36 * d) * ease(k * 1.6 - b * .6)
                    if ln > 4:
                        ang = math.radians(-90 * up + 70 * (c - .5))
                        ex, ey = x + ln * math.cos(ang), y + ln * math.sin(ang)
                        g.line([(x, y), (ex, ey)], 4.5, '#e9f9ff', .95)
                        for m, r in ((.45, .34), (.72, .24)):
                            for v in (-1, 1):
                                bx, by = lerp(x, ex, m), lerp(y, ey, m)
                                g.line([(bx, by), (bx + ln * r * math.cos(ang + v), by + ln * r * math.sin(ang + v))], 3, '#c8f0ff', .9)
    if live == 0:                               # cánh hoa rơi chậm
        for j, (a, b, c, d) in enumerate(rand('cánh hoa', 22, 4)):
            q = (t * (.10 + .07 * c) + b) % 1.
            x, y = (a - .5) * 1250 + 60 * wob(t, d * 7, .9), -430 + 800 * q
            with g.at(x, y, rot=360 * c + 70 * wob(t, a * 7, 1.1), scale=1. + .5 * d, sy=(1. + .5 * d) * (.35 + .65 * abs(math.sin(t * 1.3 + c * 9))), alpha=ease(q * 6) * ease((1 - q) * 5) * after(t, starts[0], .8)):
                g.poly([(-15, 0), (-6, -11), (10, -9), (17, 0), (8, 10), (-7, 9)], '#ffc2cc', outline='#d9788a', smooth=True, width=2, shade_k=0)
    elif live == 1:
        q = rand('tàn chữ', 60, 5)
        age = (t * (.35 + .4 * q[:, 0]) + q[:, 1]) % 1.
        motes(g, (q[:, 2] - .5) * w * 1.2 + 40 * wob(t, q[:, 3] * TAU, 2.), 60 - 430 * age, 2. + 3 * q[:, 4], step(age, 0, .1) * (1 - age), '#ffb84e')


@asset('HC-VFX-042', 'Mưa rửa trôi phấn hóa trang trong vườn', era='MED', basis='phấn trắng và bồ hóng vẽ mày thời trung đại Nhật gặp mưa; chỉ là phấn trôi, không khóc lóc máu me', tags=('khong_khi',), at=(780, 880), dur=7., bg='HC-BG-990', look='ww2_pho_mua', who='HC-CHR-068')
def powder_rain(g, dur=7., dau=(13, -294, 37), quay=30., huong=1, grow=5.2, co=46, vung=(34, 30, 250, 30), phan='#fbf6ec', da='#e2ab86', muoi='#24222b', bun='#4a4038', mua=True):
    """Gốc ở chân người. dau: (x, y, bán kính) tâm đầu so với chân; quay: mặt quay bao nhiêu độ; huong: 1 nhìn sang phải, −1 sang trái.
    co: vệt phấn chảy quá cằm bao nhiêu px thì tắt. vung: (x, y, rx, ry) vũng mưa dưới chân, phấn chỉ loang thành sợi mờ. Hợp nhất với nhân vật mặt đánh phấn."""
    t = g.t
    hx, hy, r = dau
    vx, vy, rx, ry = vung
    k = ease(t / grow)

    def mat(lon, lat, out=1.):                  # điểm trên mặt cầu đầu, để vệt cong theo má
        a, b = math.radians(quay + lon), math.radians(lat)
        return hx + huong * r * .92 * out * math.sin(a) * math.cos(b), hy - r * 1.10 * out * math.sin(b)

    g.c.drawOval(skia.Rect.MakeLTRB(vx - rx, vy - ry, vx + rx, vy + ry), skia.Paint(AntiAlias=True, Shader=linear((0, vy - ry), (0, vy + ry), [(shade(bun, .22), .55), (shade(bun, -.25), .75)])))
    for i in range(5):                          # phấn trong vũng chỉ còn sợi mờ xoáy chậm
        a = i * 1.9 + .16 * t
        pts = [(vx + rx * (.16 + .13 * i) * m * math.cos(a + 1.5 * m), vy + ry * (.16 + .13 * i) * m * math.sin(a + 1.5 * m)) for m in np.linspace(.35, 1.25, 7)]
        g.c.drawPath(smooth_path(pts), g.stroke_paint(phan, 7 - i * .7, .26 * k * (1 - .10 * i), 3))
    dome = smooth_path([mat(lon, lat) for lon, lat in ((-58, 34), (-30, 50), (20, 50), (56, 30), (60, -10), (46, -44), (0, -80), (-38, -46), (-60, -8))], True)
    g.c.save()
    g.c.clipPath(dome, skia.ClipOp.kIntersect, True)
    g.c.drawPath(dome, g.paint(phan, .42 * (1 - .8 * k), mode='Screen'))                                    # lớp phấn: làm trắng da, mắt mày vẫn rõ
    g.c.drawPath(dome, g.paint(da, .28 * k, mode='Multiply'))                                               # phấn trôi bớt thì da ấm lại
    for lon, lat, b, w in ((-44, 6, .2, 3.6), (-27, -14, 1.3, 3.0), (12, 47, .0, 3.0), (31, -12, .7, 3.4), (50, 20, 1.7, 2.8)):      # nước mưa rửa thành vệt mảnh, cong theo má, tránh mắt
        s = ease((t - .5 - 1.1 * b) / 2.1)
        if s <= 0:
            continue
        lo = lerp(lat, 12 if lat > 40 else -66, s)
        pts = [mat(lon * (1 - .22 * (lat - m) / 90) + 2.6 * math.sin(m * .11 + lon), m) for m in np.linspace(lat, lo, 8)]
        p = smooth_path(pts)
        g.c.drawPath(p, g.stroke_paint(phan, w + 3.4, .62 * (1 - .4 * k), 1))
        g.c.drawPath(p, g.stroke_paint(da, w, .85, 1, mode='Multiply'))
        if s < 1:
            g.ellipse(*pts[-1], w * .75, w * 1.05, phan, outline=False, shade_k=0, alpha=.9)
    for lon in (-24, 27):                       # bồ hóng vẽ mày nhòe xuống một chút
        s = ease((t - 1.6 - .02 * lon) / 2.6)
        if s > 0:
            pts = [mat(lon * 1.12, 27 - 12 * s * m) for m in (0, .5, 1)]
            pn = g.stroke_paint(muoi, 3.4, 1., 1)
            pn.setShader(linear((0, pts[0][1]), (0, pts[-1][1] + 1), [(muoi, .42), (muoi, 0)]))
            g.c.drawPath(smooth_path(pts), pn)
    g.c.restore()
    for i, (lon, b, wd) in enumerate(((-47, .4, 3.4), (-20, 1.0, 2.6), (16, .1, 3.8), (40, .8, 2.8))):       # quá quai hàm: vệt mảnh, ngắn, nhạt dần rồi tắt
        s = ease((t - 1.9 - 1.1 * b) / 2.6)
        if s <= 0:
            continue
        x0, y0 = mat(lon, -56 - 14 * math.cos(math.radians(lon)))
        ln = co * (.55 + .45 * abs(math.cos(i * 1.7))) * s
        pts = [(x0 - huong * lon * .05 * m + 1.6 * math.sin(m * 5 + i), y0 + ln * m) for m in np.linspace(0, 1, 6)]
        fade = .62 * (1 - .5 * after(t, 4.6 + .6 * b, 1.8))
        pn = g.stroke_paint(phan, wd, 1.)
        pn.setShader(linear((0, y0), (0, y0 + ln + 1), [(phan, fade), (phan, .55 * fade), (phan, 0)], [0, .45, 1]))
        g.c.drawPath(smooth_path(pts), pn)
    for i in range(3):                          # giọt đục rời cằm rơi xuống vũng, thưa dần
        per = 1.15 + .23 * i
        f, turn = (t / per + .37 * i) % 1., math.floor(t / per + .37 * i)
        if t < 1.7 or f > .42:
            continue
        x0, y0 = mat((-40, 2, 34)[i], -72, 1.04)
        f /= .42
        g.ellipse(x0 + 3 * (turn % 3 - 1), lerp(y0, vy, f * f), 2.8, 4.4 + 4 * f, mix(phan, '#c9d6dc', k), outline=False, shade_k=0, alpha=.85 * (1 - .5 * k))
    w = rand('giọt vườn', 22, 5)                # giọt mưa điểm trên vũng
    for a, b, c, d, e in w:
        per = .8 + .7 * c
        s, turn = (t / per + d) % 1., math.floor(t / per + d)
        px = vx + rx * 1.7 * ((math.sin((turn + 1) * 7.7 + a * 50) * 437.5) % 1. - .5)
        py = vy + ry * 1.5 * ((math.sin((turn + 1) * 3.1 + b * 70) * 918.7) % 1. - .5)
        rr = 5 + 34 * s
        g.c.drawOval(skia.Rect.MakeLTRB(px - rr, py - rr * .20, px + rr, py + rr * .20), g.stroke_paint('#e6f0f4', 2.4, .6 * (1 - s)))
        if mua and s < .16:
            g.line([(px + 8, py - 190 * (1 - s * 5) - 60), (px, py - 190 * (1 - s * 5))], 3, '#dfe8ec', .7)
    if mua:
        q = rand('mưa vườn', 80, 3)
        y = (q[:, 1] * 1300 + t * 1250 * (.85 + .3 * q[:, 2])) % 1300 - 1150
        x = q[:, 0] * 2500 - 1100 - .10 * y
        strokes(g, x + 9, y - 90, x, y, 2.3, .34, '#dfe8ec')


@asset('HC-VFX-043', 'Vạch thước phóng to thành ruộng bậc và bờ mương', era='WW1', basis='thước gỗ khắc vạch của người đo đất; ruộng bậc và mương dẫn nước', tags=('do_hoa',), at=(0, 0), z=-20, dur=8., bg='HC-BG-990', look='cq_som_mai')
def ruler_terraces(g, dur=8., start=1.1, morph=3.4, y=470, gap=118, xanh=('#5f9a52', '#a8cf72'), nuoc='#bfe0de'):
    """Gốc góc trên trái cảnh toàn, vẽ sau lưng người. start: giây bắt đầu phóng; mỗi vạch thước ngả ra thành một bờ ruộng."""
    t = g.t
    k = clamp((t - start) / morph)
    e = ease(k)
    n, m = 13, 17
    if e < 1:                                   # thanh thước gỗ
        a = 1 - ease(k * 1.5)
        zoom = 1 + 1.6 * e
        with g.at(960, y + 90, scale=zoom, alpha=a):
            g.rect(-1100, -112, 2200, 210, '#d9a862', width=5, shade_k=.12)
            for i, (p, q, r, s) in enumerate(rand('thớ gỗ', 16, 4)):
                g.curve([(-1100, -95 + 180 * p), (-300, -95 + 180 * p + 9 * q), (400, -95 + 180 * p - 9 * r), (1100, -95 + 180 * p)], 2, '#9c6c34', .5)
            for i in range(-9, 10):
                g.text(str(i + 10), i * gap, 72, 56, '#3a2210')
            for i in range(-45, 46):
                if i % 5:
                    g.line([(i * gap / 5, -112), (i * gap / 5, -112 + 38)], 4, '#3a2210')
    rows = []
    for i in range(n):
        lag = .02 * abs(i - n // 2)
        s = ease(clamp((k - lag) / (1 - .02 * (n // 2))))
        x0 = 960 + (i - n // 2) * gap
        v = i / (n - 1)
        yy = 345 + 800 * v ** 1.28
        amp = 30 + 58 * v
        pts = []
        for j in range(m):
            q = j / (m - 1)
            tick = x0, y - 22 + 92 * q
            xx = -440 + 2800 * q
            bank = xx, yy + amp * math.sin(xx / 410 + .55 * i) * .55 + amp * .5 * math.sin(xx / 173 + i * .9)
            pts.append((lerp(tick[0], bank[0], s), lerp(tick[1], bank[1], s)))
        rows.append(pts)
    fill = ease((k - .52) / .48)
    if fill > 0:                                # đất, nước, mạ giữa hai bờ
        g.c.drawPath(line_path(rows[0] + [(2400, 1400), (-440, 1400)]), g.paint('#7a5a3a', fill))
        for i in range(n - 1):
            v = i / (n - 1)
            band = line_path(rows[i] + rows[i + 1][::-1])
            wet = i % 3 == 1
            top, low = rows[i][8][1], rows[i + 1][8][1]
            c0, c1 = (nuoc, shade(nuoc, -.35)) if wet else (xanh[1], xanh[0])
            g.c.drawPath(band, skia.Paint(AntiAlias=True, Shader=linear((0, top), (0, low + 1), [(shade(c0, .15), fill), (c1, fill)])))
            g.c.save()
            g.c.clipPath(band, skia.ClipOp.kIntersect, True)
            q = rand(f'mạ{i}', 34, 3)
            ln = (10 + 24 * v) * ease((k - .7) / .3)
            if wet:
                sh = .5 + .5 * np.sin(t * 2 + q[:, 2] * TAU)
                for a, b, c in zip(q[:, 0] * 2600 - 320 + 14 * t, q[:, 1], sh):
                    yq = lerp(top, low, b)
                    g.line([(a, yq), (a + 60 + 90 * v, yq)], 2 + 3 * v, '#ffffff', .75 * c * fill)
            elif ln > 1:
                x = (np.arange(34) + .5 * (i % 2)) * 82 - 340
                sw = 6 * np.sin(t * 1.6 + x * .008)
                yq = np.interp(x, [p[0] for p in rows[i]], [.5 * (p[1] + r[1]) for p, r in zip(rows[i], rows[i + 1])]) + 9 * v
                for d in (-.5, 0, .5):
                    strokes(g, x, yq + ln * .5, x + d * ln + sw, yq - ln * .6, 3 + 2.4 * v, fill, '#2f6b35' if d else '#3f8a40')
            g.c.restore()
    for i, pts in enumerate(rows):              # vạch thước: từ nét mực thành bờ đất đắp
        v = i / (n - 1)
        wd = lerp(8, 9 + 21 * v, e)
        p = smooth_path(pts)
        g.c.drawPath(p, g.stroke_paint('#2c1a0c', wd + 4, 1.))
        g.c.drawPath(p, g.stroke_paint(mix('#3a2210', '#8c6239', e), wd))
        if e > .4:
            hi = smooth_path([(a, b - wd * .28) for a, b in pts])
            g.c.drawPath(hi, g.stroke_paint('#b8d27e', wd * .30, ease((e - .4) / .6)))


@asset('HC-VFX-044', 'Tuyết bay ngang quầng đèn bão, hơi thở trắng', era='WW1', basis='đèn bão treo ngoài trời gió tuyết: chỉ thấy bông tuyết khi chúng vào quầng sáng', tags=('khong_khi', 'anh_sang'), at=(1120, 520), dur=6., bg='HC-BG-990', look='ww1_lan_dem')
def lantern_snow(g, dur=6., reach=430, wind=620., n=330, c='#ffc06a', tho=((-296, 84, 1),), den=True):
    """Gốc ở ngọn đèn. wind: px/giây, âm là thổi sang trái. reach: bán kính quầng, tuyết chỉ hiện trong đó. tho: (x, y, hướng) từng miệng thở so với đèn; bao nhiêu người thì khai bấy nhiêu."""
    t = g.t
    sw = 7 * wob(t, .4, 2.6)
    f = .90 + .10 * wob(t, 2., 9.)
    with veil(g, -1500, -900, 3000, 1800, .2) as p:             # ngoài quầng là đêm
        p.c.drawRect(skia.Rect.MakeXYWH(-1500, -900, 3000, 1800), skia.Paint(Shader=radial(0, 0, reach * 2.05, [('#050912', 0), ('#050912', .05), ('#050912', .24), ('#050912', .32)], [0, .36, .72, 1])))
    g.glow(0, 0, reach * 1.02, c, .20 * f)
    g.glow(0, 0, reach * .60, c, .30 * f)
    g.glow(0, 0, reach * .24, '#fff0cf', .70 * f)
    q = rand(f'{g.seed}tuyết ngang', n, 7)
    d, half = np.sign(wind), reach * 1.25
    v = wind * (.60 + .75 * q[:, 2])
    x = (q[:, 0] * 2 * half + t * v) % (2 * half) - half
    y = (q[:, 1] - .5) * 2.1 * reach + (16 + 22 * q[:, 5]) * np.sin(t * (1.3 + 1.5 * q[:, 4]) + q[:, 3] * TAU) + .10 * d * x * (q[:, 4] - .2)
    r = np.hypot(x, y)
    y = y + 58 * np.exp(-(r / 150) ** 2) * np.sign(y + 1e-3)    # gió rẽ quanh thân đèn
    lit = np.clip(1.06 - np.hypot(x, y) / reach, 0, 1) ** .75   # ra khỏi quầng là mất
    z = .45 + q[:, 5] ** 2 * 1.05                               # gần xa: đa số bông nhỏ
    dot = q[:, 6] < .55
    motes(g, x[dot], y[dot], 2.2 + 3.6 * z[dot], np.minimum(1, 1.5 * lit[dot]), '#fff3dc', levels=5, sizes=4)
    ln = 5 + 12 * z * np.abs(v) / abs(wind)
    dip = .08 + .16 * np.cos(t * (1.3 + 1.5 * q[:, 4]) + q[:, 3] * TAU) * (.3 + q[:, 5])     # vệt nghiêng theo đường bông tuyết đang lượn
    for lo, hi, a in ((.02, .22, .30), (.22, .50, .70), (.50, 1.2, 1.)):
        for z0, z1, wd in ((0, .60, 3.2), (.60, 1., 5.), (1., 2., 7.4)):
            k = ~dot & (lit >= lo) & (lit < hi) & (z >= z0) & (z < z1)
            strokes(g, x[k] - d * ln[k], y[k] - dip[k] * ln[k], x[k], y[k], wd, a, '#fff3dc')
    for mx, my, face in tho:
        for turn in (math.floor(t / 2.6), math.floor(t / 2.6) - 1):
            for i in range(9):
                age = (t - turn * 2.6 - .1 - i * .09) / 1.7
                if not 0 < age < 1 or turn < 0:
                    continue
                a, b, e = rand(f'thở{mx}', 40, 3)[(turn * 9 + i) % 40]
                push = 1 - (1 - age) ** 2.2
                bx = mx + face * 105 * push + wind * .22 * max(0, age - .22) ** 1.5
                sprite(g, puff(f'hb{i % 3}', '#dbe6f2', '#ffffff', 96, .55), bx, my - 34 * age + 12 * (a - .5), 10 + 54 * age ** .8, .62 * ease(age / .12) * (1 - age) ** 1.2, rot=360 * b, sy=.8)
    if den:
        with g.at(0, 0, rot=sw):
            g.line([(0, -170), (0, -92)], 6, '#1a1712')
            g.c.drawPath(smooth_path([(-40, -34), (-46, -78), (0, -100), (46, -78), (40, -34)]), g.stroke_paint('#2b261e', 7))
            g.poly([(-30, -46), (30, -46), (22, -70), (-22, -70)], '#4a4335', width=4)
            g.ellipse(0, 0, 37, 47, '#ffd98f', outline='#2b261e', width=5, shade_k=0, alpha=.92)
            g.path(smooth_path([(-10, 20), (-12, 2), (0, -26 - 5 * f), (12, 2), (10, 20)], True), '#fff8e6', outline=False, shade_k=0)
            g.poly([(-37, 44), (37, 44), (44, 78), (-44, 78)], '#5a5140', width=4)
            for s in (-1, 1):
                g.line([(s * 41, -40), (s * 44, 52)], 6, '#2b261e')
            g.poly([(-32, -70), (-20, -83), (4, -80), (27, -72), (30, -66)], '#f4f8fb', outline=False, shade_k=0, smooth=True)


# nét khải của hai chữ 平安 trong ô 100×100, theo đúng thứ tự viết: (điểm..., bề dày đầu, bề dày cuối)
BINH_AN = (
    (([(22, 20), (50, 18), (79, 17)], 8, 9), ([(30, 31), (35, 38), (39, 47)], 4, 10), ([(71, 30), (67, 38), (60, 47)], 10, 3), ([(9, 60), (50, 57), (92, 57)], 8, 10), ([(50, 20), (50, 58), (50, 97)], 9, 7)),
    (([(47, 2), (51, 8), (54, 15)], 4, 10), ([(17, 19), (16, 27), (12, 35)], 5, 10), ([(18, 22), (52, 19), (86, 19), (78, 33)], 7, 4), ([(47, 32), (39, 50), (29, 67), (50, 80), (72, 94)], 8, 9), ([(68, 48), (58, 72), (40, 86), (18, 96)], 9, 3), ([(7, 56), (50, 53), (94, 53)], 7, 9)),
)


@asset('HC-VFX-045', 'Chữ khắc sáng dần theo từng nét', era='WW1', basis='thợ người Hoa ở mặt trận phía Tây khắc bình đồng làm kỷ vật; hai chữ 平安 (bình an) dựng tay theo thứ tự nét khải', tags=('chu',), at=(1280, 884), dur=8.)
def engraving(g, dur=8., start=.4, each=.52, gap=.12, hold=True, binh=True, c='#ffd27a', dong='#b98540'):
    """Gốc ở đáy bình. each: giây mỗi nét, gap: nhấc mũi khắc. Chữ đọc từ trên xuống. binh=False thì chỉ còn nét chữ sáng."""
    t = g.t
    if binh:
        out = [(-118, 0), (-126, -26), (-104, -44), (-150, -190), (-166, -380), (-140, -548), (-80, -632), (-92, -690), (92, -690), (80, -632), (140, -548), (166, -380), (150, -190), (104, -44), (126, -26), (118, 0)]
        p = smooth_path(out, True)
        g.path(p, dong, shade_k=0, width=5)
        with g.clip(p):
            g.c.drawRect(skia.Rect.MakeLTRB(-180, -700, 180, 10), skia.Paint(Shader=linear((-168, 0), (168, 0), [('#4d2f12', .85), ('#d9a860', .3), ('#ffe6ad', .75), ('#c08a42', .1), ('#3d2510', .9)], [0, .22, .36, .62, 1])))
            for y in (-640, -590, -96, -60):
                g.curve([(-180, y), (0, y + 15), (180, y)], 5, '#5a3816', .8)
                g.curve([(-180, y + 6), (0, y + 21), (180, y + 6)], 2.5, '#ffe2a2', .7)
            for i in range(9):                  # dải hoa văn chấm
                a = (i - 4) / 4.6
                g.ellipse(168 * math.sin(a), -616 + 15 * math.cos(a), 6 * math.cos(a) + 1, 7, '#5a3816', outline=False, shade_k=0)
    done, spark = 0., None
    size = 2.05
    for j, chars in enumerate(BINH_AN):
        ox, oy = -100 * size / 2, -552 + 226 * j
        for pts, w0, w1 in chars:
            k = clamp((t - start - done) / each)
            done += each + gap
            if k <= 0:
                continue
            P = [(ox + x * size, oy + y * size) for x, y in pts]
            part, tip = net_dan(smooth_path(P) if len(P) != 4 else line_path(P, False), k)
            m = skia.PathMeasure(part, False)
            L = max(1., m.getLength())
            xs = [m.getPosTan(L * q / 7)[0] for q in range(8)]
            xs = [(q.x(), q.y()) if hasattr(q, 'x') else tuple(q) for q in xs]
            if L < 6:
                continue
            f = skia.Path()
            for q0, (a, b) in enumerate(zip(xs, xs[1:])):       # nét khắc thuôn, rãnh chữ V: mép tối, lòng sáng
                wd = size * lerp(w0, w1, (q0 + .5) / 7 * k)
                g.c.drawLine(*a, *b, g.stroke_paint('#3a210b', wd + 6))
            age = t - start - done + gap
            hot = math.exp(-max(0, age) * .9)
            for q0, (a, b) in enumerate(zip(xs, xs[1:])):
                wd = size * lerp(w0, w1, (q0 + .5) / 7 * k)
                if hot > .15:
                    g.c.drawLine(*a, *b, g.stroke_paint(c, wd + 16, .30 * hot, 8))
                g.c.drawLine(*a, *b, g.stroke_paint(mix(c, '#fff8e4', .65 * hot), wd * .82))
            if k < 1:
                spark = xs[-1], k
    if spark:
        (x, y), k = spark
        g.glow(x, y, 66 + 14 * math.sin(t * 40), '#fff2cf', .95)
        for i, (a, b, d) in enumerate(rand('phoi đồng', 14, 3)):
            q = (t * 2.6 + a) % 1.
            ang = -2.5 + 1.5 * b
            g.c.drawLine(x + 70 * q * math.cos(ang), y + 60 * q * math.sin(ang) + 90 * q * q, x + (70 * q + 10) * math.cos(ang), y + (60 * q + 10) * math.sin(ang) + 90 * q * q, g.stroke_paint('#ffe9b0', 3.4, 1 - q))
    if t > start + done:                        # khắc xong: một vệt sáng quét dọc hai chữ
        q = (t - start - done) / 1.1
        if q < 1.2:
            g.beam([(-150, -580 + 520 * q), (150, -640 + 520 * q), (150, -590 + 520 * q), (-150, -530 + 520 * q)], '#fff4d0', .55, 14)


# ================================================================ ấm, lạnh, trăng
@lru_cache(maxsize=2)
def _gach(w, h):
    """Mảng tường gạch tối, nung sẵn."""
    def draw(g):
        g.rect(0, 0, w, h, '#4d3f3b', outline=False, shade_k=0)
        rnd = np.random.default_rng(9)
        for r in range(int(h // 34) + 1):
            for i in range(-1, int(w // 84) + 1):
                x = i * 84 + (42 if r % 2 else 0)
                g.rect(x + 2, r * 34 + 2, 80, 30, mix('#8c4a3c', '#a9604a', rnd.random()), outline=False, r=3, shade_k=.16)
    return bake(w, h, draw, .8)


@asset('HC-VFX-046', 'Hơi ấm lung linh trên mặt gạch, tuyết tan thành vệt tối', era='WW1', basis='lưng tường lò bánh mùa đông 1916–1917: gạch ấm làm sương và tuyết sát chân tường tan', tags=('khong_khi',), at=(1210, 884), z=-20, dur=8., look='ww1_lan_dem')
def warm_wall(g, dur=8., w=1240, h=640, melt=5.5, tam=(0., -270.), tuong=True, c='#ffb980'):
    """Gốc ở giữa chân tường, vẽ sau lưng người đứng dựa. melt: giây tan hết cỡ. tam: chỗ ấm nhất so với gốc."""
    t = g.t
    k = ease(t / melt) * .8 + .2 * clamp(t / melt)
    if tuong:
        lay(g, _gach(w, h), -w / 2, -h, w, h)
    gw, gh = 310, 160
    yy, xx = np.mgrid[0:gh, 0:gw].astype(np.float32)
    x, y = (xx / gw - .5) * w, (yy / gh - 1) * h
    n = tile('sương gạch', 310, 160, 1.9)
    r = np.sqrt(((x - tam[0]) / (w * .47)) ** 2 + ((y - tam[1]) / (h * .56)) ** 2)
    low = 1 - .55 * step(y, -150, 0) * np.exp(-((x - tam[0]) / (w * .36)) ** 2)         # tan nhanh hơn ở chân tường
    f = r * low + .34 * (n - .5)
    reach = .10 + .92 * k
    frost = step(f, reach, reach + .10) * (.62 + .38 * n)
    wet = (1 - step(f, reach - .02, reach + .05)) * (.35 + .65 * step(f, reach - .55, reach))
    lay(g, premul(np.clip(wet * .70, 0, 1), '#150d0e'), -w / 2, -h, w, h)
    lay(g, premul(np.clip(frost * .93, 0, 1), '#e8eff5'), -w / 2, -h, w, h)
    rim = np.exp(-((f - reach) / .028) ** 2)
    lay(g, premul(np.clip(rim * .85, 0, 1), '#ffffff'), -w / 2, -h, w, h)
    beat = .82 + .18 * math.sin(t * 1.7)
    g.glow(tam[0], tam[1], w * .46, c, (.22 + .52 * k) * beat, sy=.72)
    wave = skia.Path()                          # hơi nóng: dải sáng uốn chậm đi lên
    q = rand('hơi gạch', 15, 4)
    for i, (a, b, d, e) in enumerate(q):
        s = (t * (.13 + .06 * d) + b) % 1.
        amp = math.sin(math.pi * s)
        x0, y0 = tam[0] + (a - .5) * w * .62, -20 - s * (h * .82)
        pts = [(x0 + 17 * math.sin(m * 6 + t * 2.4 + i) * (.3 + m), y0 - 150 * m) for m in np.linspace(0, 1, 9)]
        g.c.drawPath(smooth_path(pts), g.stroke_paint('#ffe6c4', 34, .20 * amp * k, 11))
        g.c.drawPath(smooth_path(pts), g.stroke_paint('#fff3df', 9, .40 * amp * k, 5))
    for i, (a, b, d, e) in enumerate(rand('nước rỏ', 14, 4)):       # nước tan chảy thành vệt
        s = clamp((t - .8 - 3.2 * b) / 2.6)
        if s > 0:
            ang = math.pi * (a * 1.3 - .15)
            x0, y0 = tam[0] + math.cos(ang) * w * .40 * (.4 + .6 * k), tam[1] - math.sin(ang) * h * .30 * (.4 + .6 * k)
            y1 = lerp(y0, 0, ease(s))
            g.line([(x0, y0), (x0 + 2, y1)], 6, '#0f0a0c', .55)
            g.ellipse(x0 + 2, y1, 4.5, 7, '#cfe0ec', outline=False, shade_k=0, alpha=.9 * (1 - s ** 6))
    gap = w * (.04 + .36 * k)                   # tuyết chân tường lùi ra hai bên
    for side in (-1, 1):
        a, b = tam[0] + side * gap, side * w * .56
        m = np.linspace(0, 1, 11)
        top = [(lerp(a, b, u), -4 - 44 * ease(u * 2.4) - 8 * math.sin(u * 13 + side)) for u in m]
        g.path(smooth_path(top + [(b, 34), (a - side * 6, 24)], True), '#eef3f8', outline='#8794a6', width=3, shade_k=.10)
    g.ellipse(tam[0], 15, gap * 1.02, 15, '#120c0e', outline=False, shade_k=0, alpha=.60)
    g.line([(tam[0] - gap * .6, 14), (tam[0] - gap * .1, 14)], 4, '#ffcf9a', .55 * k)
    g.line([(tam[0] + gap * .1, 20), (tam[0] + gap * .5, 20)], 3, '#ffcf9a', .45 * k)


@asset('HC-VFX-047', 'Trăng vỡ trên nước, lân tinh theo mái chèo', era='WW1', basis='phá san hô Samoa đêm trăng: sinh vật phát sáng lóe lên khi nước bị khuấy', tags=('khong_khi', 'anh_sang'), at=(0, 0), z=-20, dur=7., bg='HC-BG-990', look='ww1_lan_dem')
def moon_water(g, dur=7., horizon=560, trang=(1180, 250, 92), cheo=(.6, 2.2, 3.8, 5.4), ox=1240, stride=110, c='#fff1cf', lan='#5cf2d6', nuoc='#0c2b3a', troi=None, mai=True):
    """Gốc góc trên trái cảnh toàn, vẽ sau lưng người. trang: (x, y, bán kính). cheo: giây từng nhát chèo, trăng vỡ và lân tinh lóe theo."""
    t = g.t
    x0, y0, r0 = trang
    if troi:                                    # trời đêm riêng, khi bối cảnh không có sẵn
        g.c.drawRect(skia.Rect.MakeLTRB(-420, -300, W + 420, horizon + 2), skia.Paint(Shader=linear((0, -200), (0, horizon), [(troi, .92), (shade(troi, .12), .92)])))
    g.glow(x0, y0, 520, '#c9d8ee', .45)
    g.ellipse(x0, y0, r0, r0, c, outline=False, shade_k=0)
    for a, b, d in ((-.30, -.20, .24), (.22, .10, .30), (-.12, .42, .18), (.40, -.34, .13)):
        g.ellipse(x0 + a * r0, y0 + b * r0, d * r0, d * r0 * .8, '#d9cba4', outline=False, shade_k=0, alpha=.75)
    g.c.drawRect(skia.Rect.MakeLTRB(-420, horizon, W + 420, H + 300), skia.Paint(Shader=linear((0, horizon), (0, H + 100), [(shade(nuoc, .22), 1), (nuoc, 1), (shade(nuoc, -.55), 1)])))
    hit = [(t - s, i) for i, s in enumerate(cheo) if t > s]
    shake = sum(math.exp(-a * 1.1) for a, _ in hit)
    q = rand('mảnh trăng', 74, 5)               # vệt trăng: mảnh ngang, càng gần càng to và càng vỡ
    for i, (a, b, d, e, s) in enumerate(q):
        v = (i + .5) / len(q)
        y = horizon + 6 + (H + 60 - horizon) * v ** 1.35
        z = .35 + 1.5 * v
        split = (16 + 52 * v) * (.55 + 1.5 * min(1.4, shake)) * wob(t * (1.5 + d), a * TAU, 1.7)
        side = (e - .5) * (46 + 210 * v) * (1 + 1.1 * min(1.2, shake))
        ln = (34 + 92 * b) * z * (1 - .30 * min(1, shake)) * (.55 + .45 * math.sin(t * (2 + 2 * s) + a * 9))
        if ln > 4:
            th = (5 + 8 * d) * z
            g.c.drawOval(skia.Rect.MakeLTRB(x0 + side + split - ln, y - th * .5, x0 + side + split + ln, y + th * .5), g.paint(c, .62 + .36 * (1 - v)))
    w = rand('gợn đêm', 60, 4)
    yy = horizon + 10 + (H - horizon + 40) * w[:, 1] ** 1.4
    xx = (w[:, 0] * 2700 + t * 18 * (.5 + w[:, 2])) % 2700 - 390
    ln = 26 + 90 * w[:, 3] * (yy - horizon) / 400
    strokes(g, xx - ln, yy, xx + ln, yy, 2.6, .30, '#7fb0c4')
    for age, i in hit:                          # lân tinh xoáy quanh chỗ mái chèo
        px, py = ox + stride * (i % 2) - 40 * age * .4, 850 + 26 * (i % 2)
        life = 3.4
        if age > life:
            continue
        a = (1 - age / life) ** 1.2
        g.glow(px, py, 210 + 90 * age, lan, .75 * a * min(1, age * 9), sy=.42)
        for s in (0, 1, 2):
            rr = 30 + 74 * s + 95 * (1 - math.exp(-age * 1.4))
            g.c.drawArc(skia.Rect.MakeLTRB(px - rr, py - rr * .32, px + rr, py + rr * .32), 40 + 95 * s + age * 40, 210 - 30 * s, False, g.stroke_paint(lan, 5 - s, .85 * a))
        m = rand(f'lân{i}', 90, 4)
        ang = m[:, 0] * TAU + (2.6 / (1 + 2.2 * m[:, 1])) * (1 - math.exp(-age * 1.8))
        rr = (24 + 230 * m[:, 1]) * (1 - np.exp(-age * (1.6 + m[:, 2])))
        tw = .5 + .5 * np.sin(t * (6 + 8 * m[:, 3]) + m[:, 0] * 40)
        motes(g, px + rr * np.cos(ang), py + rr * .34 * np.sin(ang), 1.8 + 3.8 * m[:, 3], a * (.35 + .65 * tw), '#c9fff2', levels=4)
    if mai:                                     # mái chèo: đưa tới, cắm nước, kéo về
        n = sum(t >= s - .45 for s in cheo) - 1
        s0 = cheo[max(0, n)]
        e = t - s0
        lift = 1 - ease((e + .45) / .45) if e < 0 else ease((e - .75) / .6)
        px = ox + stride * (max(0, n) % 2) - 150 * ease(e / .75)
        with g.at(px + 40, 850 - 170 * lift, rot=16 - 20 * ease(e / .75)):
            g.limb([(0, 46), (0, -420)], 17, 14, '#3b2a1c')
            g.poly([(-9, -30), (-30, 30), (-26, 108), (0, 136), (26, 108), (30, 30), (9, -30)], '#4b3524', smooth=True)
        if 0 < e < .5:
            for d in range(7):
                a = -2.7 + .38 * d
                q0 = e / .5
                g.ellipse(px + 40 + 90 * q0 * math.cos(a), 858 + 120 * q0 * math.sin(a) + 150 * q0 * q0, 5, 6, lan, outline=False, shade_k=0, alpha=1 - q0)


@asset('HC-VFX-048', 'Con vật cổ tích vẽ bằng rãnh đĩa xoáy tròn', era='WW1', basis='đĩa sáp ghi giọng năm 1916–1917; con vật là chuyện kể của người trong đĩa', tags=('do_hoa',), at=(1290, 500), dur=9., look='ww1_van_phong')
def groove_animals(g, dur=9., R=430, con=('cao', 'qua', 'de', 'trau'), spin=.5, gap=11.5, c='#ffcf7a', nen_dia='#17131a', kim=True):
    """Gốc ở tâm đĩa. con: lần lượt từng con (cao, qua, de, trau, ngua, cho); kim quét tới đâu con sau hiện tới đó."""
    t, n = g.t, 560
    each = dur / len(con)
    i = min(len(con) - 1, int(t / each))
    e = t - i * each
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    x, y = (xx + .5) / n * 2 - 1, (yy + .5) / n * 2 - 1
    r = np.sqrt(x * x + y * y)
    th = np.arctan2(y, x)

    def shape(kind):
        return _thu_ranh(kind, n)
    m0, h0 = shape(con[i])
    turn = clamp(e / 1.15)
    a = (th / TAU + .25) % 1.
    k = step(turn * 1.12 - a, 0, .10) if turn < 1 else 1.
    if i:
        m1, h1 = shape(con[i - 1])
        m, bump = m0 * k + m1 * (1 - k), h0 * k + h1 * (1 - k)
    else:
        m, bump = m0 * k, h0 * k
    beat = 1 + .10 * math.sin(t * 9) * math.sin(t * 2.1)
    ph = r * R / gap - th / TAU + spin * t * 1.0 - 1.35 * bump * beat          # rãnh xoắn; chỗ con vật thì rãnh oằn lên
    line = .5 + .5 * np.cos(TAU * ph)
    fine = step(line, .52, .92)
    wedge = np.clip(np.cos(th * 2 - spin * TAU * t * .9 + .6), 0, 1) ** 9
    disc = 1 - step(r, .985, 1.)
    label = 1 - step(r, .195, .21)
    hole = 1 - step(r, .016, .024)
    lum = np.clip(fine * (.20 + .34 * wedge) + .10 * wedge, 0, 1)[..., None]
    gold = np.clip(m * (.10 + .95 * fine), 0, 1)[..., None]
    base = np.asarray(rgb(nen_dia), np.float32) * (1 - lum) + np.asarray(rgb('#b9b2c4'), np.float32) * lum
    col = base * (1 - gold) + np.asarray(rgb(c), np.float32) * gold
    lb = np.asarray(rgb('#7c2f24'), np.float32) * (.85 + .25 * step(np.cos(th * 3 - spin * TAU * t), .7, 1.))[..., None]
    col = col * (1 - label[..., None]) + lb * label[..., None]
    col = col * (1 - hole[..., None])
    g.ellipse(9, 15, R, R, '#0a0608', outline=False, shade_k=0, alpha=.4, blur=12)
    lay(g, premul(disc, col), -R, -R, R * 2, R * 2)
    g.c.drawCircle(0, 0, R - 2, g.stroke_paint('#000000', 6, .9))
    if kim:                                     # cần kim, đung đưa rất nhẹ theo rãnh
        with g.at(R * .92, -R * .86, rot=128 + 1.2 * math.sin(t * 3.3) + 6 * t / dur):
            g.limb([(0, 0), (R * .30, 14), (R * .62, 0)], 26, 15, '#c4a262')
            g.poly([(R * .58, -22), (R * .72, -15), (R * .72, 17), (R * .58, 22)], '#8a6d3a')
            g.ellipse(0, 0, 32, 32, '#a5854c')
    if turn < 1:                                # vệt sáng nơi con vật mới lộ ra
        b = (turn * 1.12 - .30) * TAU
        g.c.drawLine(R * .22 * math.cos(b), R * .22 * math.sin(b), R * .97 * math.cos(b), R * .97 * math.sin(b), g.stroke_paint('#fff2cf', 7, .75, 3))


@lru_cache(maxsize=16)
def _thu_ranh(kind, n):
    """Mặt nạ con thú đứng giữa đĩa, chừa nhãn: (thân, khối nổi)."""
    size, dx, dy = dict(cao=(.72, .05, .50), qua=(.80, .10, .46), de=(.76, 0, .62), trau=(.62, -.06, .52), ngua=(.62, 0, .58), cho=(.80, 0, .50)).get(kind, (.7, 0, .5))
    m = mask_of(2, 2, lambda g: thu(g, kind, 1 + dx, 1 + dy, size, '#ffffff'), n, n)
    return m, smudge(m, 14)


# ================================================================ bao rỗng, ruộng gương, tranh theo lời
def _bao(g, f, so, mo, key, ram=False, lau=0.):
    """Một bao bố, gốc giữa đáy. f: 1 đầy, 0 rỗng. so: số viết bằng vôi, mo: độ rõ của số."""
    h, w = lerp(74, 372, f), lerp(196, 140, f)
    slump = (1 - f) * 40
    out = [(-w, -4), (-w * 1.05, -h * .34), (-w * .93, -h * .72), (-w * .62 - slump * .6, -h * .93), (-w * .24 - slump, -h * 1.00), (-w * .20 - slump, -h * 1.10 - 10), (w * .10 - slump * 1.6, -h * 1.08 - 16), (w * .24 - slump, -h * 1.00), (w * .60, -h * .95), (w * .95, -h * .70), (w * 1.05, -h * .32), (w, -4), (0, 6)]
    p = smooth_path(out, True)
    g.path(p, '#c39a5f', width=5, shade_k=.15)
    with g.clip(p):
        for i in range(-9, 26):                 # sợi bố đan
            y = -i * 17.
            g.line([(-w * 1.2, y), (w * 1.2, y - 5)], 1.6, '#7d5a2c', .40)
        for i in range(-13, 14):
            x = i * 17.
            g.line([(x * w / 210, 6), (x * w / 190, -h * 1.2)], 1.6, '#7d5a2c', .32)
        q = rand(f'nhăn{key}', 9, 4)
        for a, b, c, d in q:                    # nếp nhăn hằn sâu dần khi bao xẹp
            x, y = (a - .5) * w * 1.7, -h * (.12 + .8 * b)
            g.curve([(x - 46, y + 9), (x, y - 12 * (1 - f) - 2), (x + 50, y + 11 * c)], 5 + 4 * d, '#6a4820', .15 + .75 * (1 - f))
        cy = -h * .40
        path, tw = chu(so, 250)
        g.c.save()
        g.c.translate(-slump * .3, cy)
        g.c.scale(1. + .18 * (1 - f), lerp(.30, 1., f ** .6))
        g.c.translate(0, 84)
        g.c.clipPath(path, skia.ClipOp.kIntersect, True)
        worn = np.clip(tile(f'vôi{key}', 128, 96, 1.7) * .9 + mo * 1.5 - .75, 0, 1)
        lay(g, premul(step(worn, .05, .60) * (.20 + .80 * mo), '#fffaf0'), -tw / 2 - 20, -230, tw + 40, 290)
        g.c.restore()
    g.curve([(-w * .24 - slump, -h * .99), (0 - slump * 1.2, -h * .96 + 8), (w * .24 - slump, -h * .99)], 9, '#6a4820')
    return -h, cy


@asset('HC-VFX-049', 'Con số trên bao mờ đi khi bao rỗng', era='WW2', basis='bao gạo ghe chợ miền Tây, số viết bằng vôi để đếm bao; vôi rơi thì số mất', tags=('do_hoa',), at=(1262, 900), z=-20, dur=7.5)
def fading_sacks(g, dur=7.5, so=('10', '11', '12'), start=.5, het=6.2, gao='#fdf6e2', mo_bao=True):
    """Gốc giữa hàng bao, chạm sàn. Bao đầu đã rỗng từ trước, bao giữa xẹp dần trong lúc xem, bao cuối còn đầy và số còn rõ."""
    t = g.t
    k = clamp((t - start) / (het - start))
    pull = k + .018 * math.sin(t * 5.2) * (0 < k < 1)
    f = 1 - ease(pull)
    g.c.save()
    g.c.translate(-370, 0)
    g.ellipse(0, 6, 230, 16, '#000000', outline=False, shade_k=0, alpha=.3)
    _bao(g, .02, so[0], .10, 'a')
    g.c.restore()
    g.c.save()
    g.c.translate(366, 0)
    g.ellipse(0, 6, 170, 16, '#000000', outline=False, shade_k=0, alpha=.3)
    _bao(g, 1., so[2], 1., 'c')
    g.c.restore()
    g.ellipse(0, 6, 190, 16, '#000000', outline=False, shade_k=0, alpha=.3)
    top, cy = _bao(g, f, so[1], clamp(1.04 - k), 'b')
    if 0 < k < 1:                               # gạo được xúc ra từng đợt, rơi vòng sang bên
        n = 90
        q = rand('gạo xúc', n, 5)
        beat = .5 + .5 * math.sin(t * 5.2)
        age = (t * 1.35 + q[:, 0]) % 1.
        x = -40 + (-150 - 80 * q[:, 1]) * age + 14 * (q[:, 2] - .5)
        y = top - 8 - (150 + 60 * q[:, 3]) * age + 520 * age * age
        keep = y < 0
        strokes(g, x[keep], y[keep], x[keep] - 5, y[keep] + 7, 5.5, .55 + .4 * beat, gao)
    m = rand('vôi rơi', 26, 5)                  # phấn vôi rời khỏi con số
    age = (t * (.40 + .3 * m[:, 0]) + m[:, 1]) % 1.
    a = np.sin(math.pi * age) * math.sin(math.pi * clamp(k * 1.05)) ** .6
    motes(g, (m[:, 2] - .5) * 210 + 26 * wob(t, m[:, 3] * TAU, 1.4) - 30 * age, cy + 110 * (m[:, 4] - .5) * f + (-cy) * age ** 1.6, 3 + 3.4 * m[:, 3], a * .95, '#fffaf0')


@asset('HC-VFX-050', 'Mặt ruộng thành gương, trời lộn ngược', era='WW2', basis='ruộng lúa đồng bằng Bắc Bộ mùa nước, mặt nước lặng soi mây', tags=('khong_khi',), at=(0, 0), z=-20, dur=8., bg='HC-BG-990', look='cq_som_mai')
def mirror_field(g, dur=8., horizon=520, ngap=2.6, troi=('#7fb4cf', '#d8e6dd', '#f7dcae'), bun='#6b5138', bong=((780, 884, 330),), giot=((3.4, 1010, 900), (4.9, 620, 960), (6.3, 1400, 860))):
    """Gốc góc trên trái cảnh toàn, vẽ sau diễn viên. ngap: giây nước dâng kín thành gương. bong: (x, y chân, cao) từng người cần bóng ngược. giot: (giây, x, y) vòng gợn."""
    t = g.t
    x0, x1 = -420, W + 420
    k = ease(t / ngap)

    def sky(p, day):
        if day:
            p.c.drawRect(skia.Rect.MakeLTRB(x0, horizon - 640, x1, horizon), skia.Paint(Shader=linear((0, horizon - 640), (0, horizon), [(c, 1) for c in troi], [0, .62, 1])))
        for i, (a, b, c, d) in enumerate(rand('mây gương', 9, 4)):
            x = (a * 3000 + t * (16 + 12 * c)) % 3100 - 640
            y = horizon - 70 - 430 * b
            s = 70 + 130 * (1 - b) * .6 + 60 * d
            for j in range(5):
                sprite(p, puff(f'mg{j % 3}', '#c9d3d6', '#fffdf6', 120, .5), x + (j - 2) * s * .85, y - s * .22 * math.sin(math.pi * j / 4), s * (.7 + .4 * math.sin(math.pi * j / 4)), .92, sy=.55)
        for i in range(7):                      # đàn cò nhỏ bay ngang
            bx = 1840 - t * 120 + 60 * abs(i - 3)
            by = horizon - 330 + 26 * (i - 3)
            f = 17 * math.sin(t * 7 + i * .8)
            p.curve([(bx - 34, by - f), (bx - 12, by - 5), (bx, by), (bx + 12, by - 5), (bx + 34, by - f)], 6, '#3c4a52')
        p.path(smooth_path([(x0, horizon + 2), (x0, horizon - 40), (100, horizon - 74), (420, horizon - 34), (760, horizon - 60), (1150, horizon - 28), (1520, horizon - 88), (1900, horizon - 40), (x1, horizon - 58), (x1, horizon + 2)], True), '#5d7a72', outline=False, shade_k=0)
        for i, (a, b, c) in enumerate(rand('tre xa', 16, 3)):
            xx = x0 + (x1 - x0) * a
            p.ellipse(xx, horizon - 12 - 14 * b, 34 + 40 * c, 22 + 20 * b, '#44604f', outline=False, shade_k=0)
    with veil(g, x0, horizon - 640, x1 - x0, 640, .5) as p:
        sky(p, 0)
    s = skia.Surface(round((x1 - x0) * .5), 320)
    p = Pen(s.getCanvas(), t, g.light, g.seed)
    p.c.scale(.5, .5)
    p.c.translate(-x0, 640 - horizon)
    sky(p, 1)
    up = s.makeImageSnapshot()
    g.c.drawRect(skia.Rect.MakeLTRB(x0, horizon, x1, H + 300), skia.Paint(Shader=linear((0, horizon), (0, H + 100), [(shade(bun, .2), 1), (shade(bun, -.35), 1)])))
    q = rand('bùn', 60, 4)
    for a, b, c, d in q:
        yy = horizon + 14 + 620 * b ** 1.4
        z = .4 + 1.6 * b
        g.ellipse(x0 + (x1 - x0) * a, yy, 60 * z * (.5 + c), 7 * z, shade(bun, -.3 if d > .5 else .22), outline=False, shade_k=0, alpha=.7)
    rows, y = [], 0.
    for i in range(150):                        # ảnh trời lật ngược, cắt lát mỏng, càng gần càng gợn dài
        v = i / 150
        yy = horizon + 640 * v
        drop = sum(10 * math.exp(-((math.hypot(0, (yy - py) * 3.2) - 260 * (t - s)) / 60) ** 2) * math.exp(-(t - s) * 1.1) for s, px, py in giot if t > s)
        amp = (1.2 + 9 * v) * (1 + 1.6 * (1 - k)) + drop
        off = amp * math.sin(yy * (.16 - .09 * v) + t * 2.1) + .5 * amp * math.sin(yy * .043 - t * 1.3)
        src = skia.Rect.MakeXYWH(0, up.height() * (1 - v - 1 / 150), up.width(), up.height() / 150)
        flood = clamp(k * 1.7 - .7 * abs(v - .25) - .12 * math.sin(i * 1.7))
        if flood > 0:
            g.c.save()
            g.c.translate(off, 0)
            g.c.drawImageRect(up, src, skia.Rect.MakeXYWH(x0 - 40, yy, x1 - x0 + 80, 640 / 150 + .8), LIN, skia.Paint(Alphaf=.93 * flood))
            g.c.restore()
    g.c.drawRect(skia.Rect.MakeLTRB(x0, horizon, x1, H + 300), skia.Paint(Shader=linear((0, horizon), (0, H + 60), [('#0f2b33', 0), ('#0f2b33', .34 * k)])))
    for x, yb, h in bong:                       # bóng người lộn ngược dưới chân
        with veil(g, x - h * .5, yb - 6, h, h * 1.1, .4, .62 * k) as p:
            p.c.translate(0, 2 * yb)
            p.c.scale(1, -1)
            nguoi(p, x + 3 * math.sin(t * 2.2), yb, h, 'dung', '#17242a')
    bo = '#5b6b35'                              # bờ ruộng: hai bờ ngang, ba bờ chéo tụ về chân trời
    for yb, wd in ((horizon + 46, 9), (horizon + 150, 17), (H - 30, 36)):
        pts = [(x, yb + wd * .5 * math.sin(x / 260 + yb)) for x in np.linspace(x0, x1, 14)]
        g.curve(pts, wd + 4, '#2e3a1d')
        g.curve(pts, wd, bo)
        g.curve([(x, y - wd * .24) for x, y in pts], wd * .35, '#93a854')
    for xa, xb in ((-900, 700), (1220, 1010), (3000, 1280)):
        a, b = (xb, horizon + 4), (xa, H + 90)
        g.poly([(a[0] - 3, a[1]), (a[0] + 3, a[1]), (b[0] + 34, b[1]), (b[0] - 34, b[1])], bo, width=3, shade_k=.1)
    for s, px, py in giot:
        e = t - s
        if 0 < e < 2.6:
            for j in range(3):
                rr = 250 * e - 46 * j
                if rr > 4:
                    g.c.drawOval(skia.Rect.MakeLTRB(px - rr, py - rr * .26, px + rr, py + rr * .26), g.stroke_paint('#ffffff', 4 - j, .85 * (1 - e / 2.6)))


# ---------------------------------------------------------------- tranh theo lời
@lru_cache(maxsize=2)
def _buc_tranh(w, h):
    """Bức tranh vườn bên biển: nung một lần, trả ảnh và mảng màu để lấy nét cọ."""
    def draw(g):
        g.vgrad(0, 0, w, h * .46, ['#5f9fc6', '#a9d0dc', '#fbe3b2'])
        g.glow(w * .70, h * .34, 150, '#fff1c4', .9)
        g.ellipse(w * .70, h * .34, 34, 34, '#fff4cf', outline=False, shade_k=0)
        g.vgrad(0, h * .44, w, h * .20, ['#2f7f9c', '#4fb0b4'])
        for a, b, c in rand('sóng tranh', 30, 3):
            y = h * (.45 + .18 * b)
            g.line([(a * w, y), (a * w + 26 + 40 * c, y)], 3, '#dff4ee', .85)
        g.poly([(w * .30, h * .46), (w * .36, h * .46), (w * .355, h * .475), (w * .305, h * .475)], '#7a3b26', outline=False)
        g.poly([(w * .33, h * .45), (w * .33, h * .37), (w * .365, h * .45)], '#fff6e6', outline=False)
        g.path(smooth_path([(0, h * .62), (w * .3, h * .57), (w * .6, h * .63), (w, h * .56), (w, h), (0, h)], True), '#7fae4c', outline=False, shade_k=0)
        for a, b, c, d in rand('cỏ tranh', 120, 4):
            y = h * (.64 + .36 * a)
            g.line([(b * w, y), (b * w + 9 * (c - .5), y - 16 - 12 * d)], 4, mix('#4c7f36', '#b9d060', d), .9)
        g.poly([(w * .60, h * .78), (w * .60, h * .66), (w * .72, h * .66), (w * .72, h * .78)], '#a79a8b')      # giếng
        g.ellipse(w * .66, h * .66, w * .062, 11, '#3d4c57', width=4)
        g.line([(w * .605, h * .66), (w * .605, h * .52)], 8, '#5c3b24')
        g.line([(w * .715, h * .66), (w * .715, h * .52)], 8, '#5c3b24')
        g.poly([(w * .58, h * .53), (w * .66, h * .45), (w * .74, h * .53)], '#b5482f')
        g.limb([(w * .19, h * .92), (w * .20, h * .70), (w * .16, h * .52)], 32, 18, '#6b4526')                    # cây lê
        g.limb([(w * .20, h * .70), (w * .27, h * .54)], 18, 10, '#6b4526')
        for a, b, c in rand('tán lê', 26, 3):
            g.ellipse(w * (.05 + .28 * a), h * (.30 + .28 * b), 34 + 16 * c, 28 + 12 * c, mix('#3f7a3a', '#86b04a', c), outline=False, shade_k=0)
        for a, b in ((.09, .56), (.16, .60), (.24, .58), (.29, .49), (.12, .44)):
            x, y = a * w, b * h
            g.path(smooth_path([(x, y - 24), (x + 9, y - 6), (x + 18, y + 14), (x, y + 28), (x - 18, y + 14), (x - 9, y - 6)], True), '#f0c945', width=3)
    img = bake(w, h, draw)
    return img, pixels(img, 200, round(200 * h / w))


@asset('HC-VFX-051', 'Bức tranh hiện dần theo lời tả rồi tan', era='WW2', basis='khung tranh trống ở bảo tàng thời vây hãm, tranh đã sơ tán, người hướng dẫn tả bằng lời; tranh trong khung là hư cấu', tags=('do_hoa',), at=(1350, 440), dur=9., look='ww1_van_phong')
def spoken_painting(g, dur=9., w=750, h=506, loi=((.5, .66, .40), (1.9, .18, .50), (3.3, .66, .66), (4.4, .45, .85)), tan=6.4, khung=True, brush=1150):
    """Gốc giữa khung. loi: (giây, x, y theo tỉ lệ tranh) chỗ mỗi câu tả chạm tới, nét cọ lan ra từ đó. tan: giây tranh bắt đầu rơi thành nét."""
    t = g.t
    if khung:
        g.c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 52, -h / 2 - 40, w + 116, h + 104), g.paint('#140c08', .45, 16))
        for d, c in ((56, '#8a5f24'), (42, '#d3a34a'), (20, '#8f6428')):
            g.rect(-w / 2 - d, -h / 2 - d, w + 2 * d, h + 2 * d, c, width=4, shade_k=.1 if d == 56 else 0)
        for i in range(17):
            x = -w / 2 + w * i / 16
            for y in (-h / 2 - 31, h / 2 + 31):
                g.ellipse(x, y, 13, 9, '#f0cf7d', outline=False, shade_k=0)
        for i in range(1, 12):
            y = -h / 2 + h * i / 12
            for x in (-w / 2 - 31, w / 2 + 31):
                g.ellipse(x, y, 9, 13, '#f0cf7d', outline=False, shade_k=0)
        g.rect(-w / 2, -h / 2, w, h, '#4a3d34', outline=False, shade_k=0)
        g.c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), grain(alpha8(tile('ván trống', 128, 96, 1.8, 3.)), -w / 2, -h / 2, w / 128, h / 96, '#2b221c', .55))
    img, px = _buc_tranh(w, h)
    q = rand('nét cọ', brush, 6)
    ph, pw = px.shape[:2]
    u, v = q[:, 0], q[:, 1]
    col = px[(v * (ph - 1)).astype(int), (u * (pw - 1)).astype(int)]
    birth = np.full(brush, 99.)
    for s, x, y in loi:
        birth = np.minimum(birth, s + 3.1 * np.hypot((u - x) * w / h, v - y) + .35 * q[:, 2])
    sol = ease((t - loi[-1][0] - .6) / 1.2) * (1 - after(t, tan, .5))
    fall = np.clip((t - tan - 1.9 * q[:, 3] - .3 * (1 - v)) / 1.5, 0, 1)
    grow = np.clip((t - birth) / .35, 0, 1)
    xs, ys = (u - .5) * w, (v - .5) * h
    ang = np.where(v < .44, .05, np.where(v < .63, 0., 1.35)) + (q[:, 4] - .5) * .9
    ln = (20 + 26 * q[:, 5]) * grow * (1 - .5 * fall)
    dy = 420 * fall ** 2
    dx = 60 * fall * np.sin(q[:, 4] * TAU + t * 1.6)
    a = np.minimum(1, grow * 1.6) * (1 - fall) ** .8
    ang = ang + fall * 3 * (q[:, 2] - .5)
    ex, ey = np.cos(ang) * ln * .5, np.sin(ang) * ln * .5
    if sol > 0:
        lay(g, img, -w / 2, -h / 2, w, h, sol)
    order = np.argsort(birth) if sol < 1 else []
    g.c.save()
    if t < tan:
        g.c.clipRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h))
    pen = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap)
    for i in order:
        if a[i] > .02:
            pen.setStrokeWidth(float(12 + 12 * q[i, 5]) * (1 - .4 * float(fall[i])))
            pen.setColor(skia.ColorSetARGB(int(255 * a[i]), *(int(c) for c in col[i])))
            x, y = float(xs[i] + dx[i]), float(ys[i] + dy[i])
            g.c.drawLine(x - float(ex[i]), y - float(ey[i]), x + float(ex[i]), y + float(ey[i]), pen)
    g.c.restore()
    for s, x, y in loi:                         # chỗ lời vừa chạm
        e = (t - s) / 1.1
        if 0 < e < 1:
            g.glow((x - .5) * w, (y - .5) * h, 70 + 210 * e, '#fff3d2', .9 * (1 - e))


@asset('HC-VFX-052', 'Viền khung hình mờ dần theo thị lực nhân vật', era='WW2', basis='tầm nhìn hẹp và đục dần do đói và mỏi, tả bằng ống kính; không phải hình y khoa', tags=('anh_sang',), screen=True, at=(0, 0), dur=7., look='ww1_van_phong')
def failing_sight(g, dur=7., nhin=(900, 520), r0=1150., r1=300., hep=5.4, c='#cfd6da', strength=1.):
    """nhin: chỗ mắt còn nhìn rõ. r0→r1: bán kính vùng rõ co lại trong hep giây, có nhịp chớp mắt cố nhìn cho rõ."""
    t = g.t
    k = ease(t / hep)
    blink = max(0., 1 - abs(t - hep * .62) / .16)
    r = lerp(r0, r1, k) * (1 + .05 * math.sin(t * 1.9)) * (1 + .30 * math.exp(-max(0, t - hep * .62 - .1) * 2.4) * (t > hep * .62))
    x0, y0 = nhin
    img = nen(g, 480, 270)
    gw, gh = 240, 135
    x, y = grid(gw, gh)
    n = tile('mây mắt', gw, gh, 2.4)
    d = np.hypot((x - x0) * .84, (y - y0) * 1.1) / r + .16 * (n - .5)
    far = step(d, .62, 1.35) * strength
    if img is not None:
        s = 1.5 + 7 * k
        b = pixels(soft(img, s))
        twin = np.roll(b, (3, int(5 + 9 * k)), (0, 1))                      # hình đôi lệch nhẹ
        b = (b * .58 + twin * .42)
        lum = b @ np.array([.3, .59, .11], np.float32)
        b = b * .45 + lum[..., None] * .55
        big = np.repeat(np.repeat(far, 2, 0), 2, 1)
        big = smudge(big, 2)
        g.c.drawImageRect(premul(np.clip(big * 1.05, 0, 1), b), FULL, LIN, skia.Paint())
    dark = step(d, .95, 2.5) * (.30 + .62 * k)
    K.cover(g, np.clip(far * (.16 + .30 * k) * (.5 + .7 * n) * (1 - dark), 0, 1), mix(c, '#7d7f7e', k))
    K.cover(g, np.clip(dark * .86, 0, 1), '#26282b')
    for a, b, e, f, h in rand('đốm mắt', 7, 5):  # vài sợi đục trôi trong mắt
        ang, rr = a * TAU + .15 * t, (r * (.55 + .6 * b))
        px, py = x0 + rr * math.cos(ang) + 26 * wob(t, e * 9, .8), y0 + .8 * rr * math.sin(ang) + 40 * math.sin(t * .5 + f * 7)
        pts = [(px + 26 * j + 9 * math.sin(j + e * 9), py + 22 * math.sin(j * 1.3 + f * 6 + t * .4)) for j in range(5)]
        g.c.drawPath(smooth_path(pts), g.stroke_paint('#30363b', 7, .34 * k, 3))
    if blink > 0:
        lid = ease(blink) * H * .5
        for s in (0, 1):
            yy = lid if not s else H - lid
            edge = skia.Path()
            edge.moveTo(0, -10 if not s else H + 10)
            edge.lineTo(0, yy)
            edge.quadTo(W / 2, yy + (60 if not s else -60), W, yy)
            edge.lineTo(W, -10 if not s else H + 10)
            g.c.drawPath(edge, g.paint('#0b0a0b', .96, 14))


@asset('HC-VFX-053', 'Giấy rách tự liền, tuyết bay lên, hoa khép lại', era='WW2', basis='thời gian đi ngược trong lời ước của nhân vật; hư cấu', tags=('do_hoa',), at=(1290, 884), dur=7., bg='HC-BG-990', look='ww2_pho_mua')
def time_mends(g, dur=7., lien=3.6, w=560, h=380, y=-440, tuyet=190, hoa=True, giay='#f2e6c6'):
    """Gốc ở sàn, dưới tờ giấy. lien: giây các mảnh khít lại. Tuyết rơi ngược, bông trà khép thành nụ, cánh rụng bay về."""
    t = g.t
    q = rand('tuyết ngược', tuyet, 5)
    sp = 95 + 210 * q[:, 2]
    yy = 190 - (q[:, 1] * 1250 + t * sp) % 1250
    xx = (q[:, 0] - .5) * 2300 - 250 + 34 * wob(t, q[:, 3] * TAU, 1.1)
    r = 3 + 6 * q[:, 2]
    motes(g, xx, yy, r, .95, '#ffffff', levels=1)
    strokes(g, xx, yy + r, xx - 2, yy + r + 20 + 34 * q[:, 2], 3, .34, '#e6eef6')
    k = clamp(t / lien)
    cut = [[(-w / 2, -h / 2), (-w * .12, -h / 2), (-w * .20, -h * .24), (-w * .08, -h * .06), (-w * .24, h * .10), (-w / 2, h * .04)],
           [(-w * .12, -h / 2), (w / 2, -h / 2), (w / 2, -h * .10), (w * .22, -h * .16), (w * .08, h * .02), (-w * .08, -h * .06), (-w * .20, -h * .24)],
           [(w / 2, -h * .10), (w / 2, h / 2), (w * .14, h / 2), (w * .20, h * .24), (w * .08, h * .02), (w * .22, -h * .16)],
           [(-w / 2, h * .04), (-w * .24, h * .10), (-w * .08, -h * .06), (w * .08, h * .02), (w * .20, h * .24), (w * .14, h / 2), (-w / 2, h / 2)]]
    start = [(-330, 250, -160), (120, -190, 120), (-40, 300, 210), (-190, 330, -95)]
    lines = [(-h * .36, -.40, .40), (-h * .22, -.40, .30), (-h * .08, -.40, .42), (h * .06, -.40, .22), (h * .20, -.40, .38), (h * .34, .05, .40)]
    if t > lien:                                # đã liền: một tờ nguyên
        cut, start = [[(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]], [(0, 0, 0)]
    for i, (pts, (dx, dy, rot)) in enumerate(zip(cut, start)):
        s = 1 - ease(clamp((k - .07 * i) / (1 - .07 * 3)))
        with g.at(dx * s + 60 * s * math.sin(s * 5 + i), y + 16 * math.sin(t * 1.3) * (1 - .6 * s) + dy * s, rot=rot * s + 1.5 * math.sin(t * 1.1), sy=1 - .5 * s * abs(math.sin(s * 6 + i))):
            p = line_path(pts)
            g.c.save()
            g.c.translate(9, 14)
            g.c.drawPath(p, g.paint('#0c0f16', .30, 7))
            g.c.restore()
            g.path(p, giay, width=3.5 if s > .02 else .1, outline=s > .02, shade_k=0)
            g.c.save()
            g.c.clipPath(p, skia.ClipOp.kIntersect, True)
            for j, (ly, a, b) in enumerate(lines):
                dash_text(g, a * w, ly + 14, (b - a) * w, 34, '#2d2b45', .85, f'thư{j}', 5 if b - a > .5 else 3)
            g.c.restore()
    seam = [[(-w * .12, -h / 2), (-w * .20, -h * .24), (-w * .08, -h * .06), (w * .08, h * .02), (w * .20, h * .24), (w * .14, h / 2)], [(-w / 2, h * .04), (-w * .24, h * .10), (-w * .08, -h * .06)], [(w * .08, h * .02), (w * .22, -h * .16), (w / 2, -h * .10)]]
    e = t - lien
    a = after(e, -.35, .35) * math.exp(-max(0, e) * .8)
    if a > .01:                                 # chỗ liền sáng lên rồi mất dấu
        with g.at(0, y + 16 * math.sin(t * 1.3), rot=1.5 * math.sin(t * 1.1)):
            for sm in seam:
                p = line_path(sm, False)
                g.c.drawPath(p, g.stroke_paint('#ffd98a', 22, .7 * a, 9, mode='Screen'))
                g.c.drawPath(p, g.stroke_paint('#fffbe8', 6, a))
    if hoa:                                     # cành trà: năm cánh khép dần thành nụ, cánh rụng bay về đài
        op = 1 - ease(clamp((t - .6) / (dur * .72)))
        g.poly([(262, 4), (278, -74), (402, -74), (418, 4)], '#7c8a92')
        g.limb([(340, -70), (332, -170), (356, -250)], 13, 9, '#5a4630')
        for sx, yy0, rr in ((-1, -150, 30), (1, -200, -28), (-1, -225, 18)):
            with g.at(337, yy0, rot=rr):
                g.path(smooth_path([(0, 0), (sx * 40, -30), (sx * 92, -10), (sx * 44, 14)], True), '#3f6a4a', width=3)
        with g.at(356, -262, rot=8):
            for j in (0, 4, 1, 3, 2):
                ang = (j - 2) * lerp(7, 47, op)
                ln = lerp(66, 92, op)
                wd = lerp(17, 37, op)
                with g.at(0, 0, rot=ang):
                    g.path(smooth_path([(0, 4), (-wd, -ln * .45), (-wd * .6, -ln * .95), (0, -ln), (wd * .6, -ln * .95), (wd, -ln * .45)], True), mix('#b5283f', '#e2506a', .5 + .5 * math.cos(j)), width=3)
            if op > .3:
                g.ellipse(0, -26 * op, 17 * op, 14 * op, '#f6cf52', outline=False, shade_k=0)
            g.path(smooth_path([(-19, 6), (-13, -16), (0, -8), (13, -16), (19, 6), (0, 15)], True), '#3f6a4a', width=3)
        for j, (a, b, c) in enumerate(rand('cánh về', 4, 3)):
            s = ease(clamp((t - .3 - .55 * j) / 2.2))
            if s < 1:
                x0, y0 = 160 + 330 * a, 6
                with g.at(lerp(x0, 356, s) + 60 * math.sin(s * 7 + j), lerp(y0, -290, s ** 1.5), rot=300 * (1 - s) * (b - .5) * 2, sy=.55 + .45 * s):
                    g.path(smooth_path([(-28, 0), (-8, -15), (24, -8), (28, 6), (0, 15)], True), '#d4405a', width=3)


@asset('HC-VFX-054', 'Bóng đổ của nhà bên lên rèm như rối bóng', era='WW2', basis='hai gia đình tị nạn chung một phòng ngõ Thượng Hải, ngăn bằng tấm rèm; đèn bên nào sáng thì bóng bên ấy hiện', tags=('do_hoa', 'anh_sang'), at=(1230, 884), z=-20, dur=8., look='ww1_lan_dem')
def curtain_shadows(g, dur=8., w=1080, h=690, vai='#3f7f86', den='#ffdf9a', c='#0e2a31', sang=.7):
    """Gốc giữa mép dưới rèm. Đèn bên kia bật ở giây sang; bà quạt, ông ngâm chân, thợ may giơ tay gần đèn nên tay to như cánh."""
    t = g.t
    k = after(t, sang, .5) * (.94 + .06 * wob(t, 1., 9.))
    g.line([(-w / 2 - 46, -h), (w / 2 + 46, -h)], 12, '#2c211a')
    n = 27
    xs = np.linspace(-w / 2, w / 2, n * 2 + 1)
    low = [(float(x), -6 + 7 * math.sin(i * math.pi / 2 + .5 * math.sin(t * .8 + i * .3))) for i, x in enumerate(xs)]
    edge = line_path([(-w / 2, -h), (w / 2, -h)] + low[::-1])
    g.path(edge, shade(vai, -.45), width=4, shade_k=0)
    with g.clip(edge):
        with veil(g, -w / 2, -h, w, h, .4) as p:
            lx, ly = 60, -h * .46
            p.c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h, w, h), skia.Paint(Shader=radial(lx, ly, w * .66, [(mix(vai, den, .82), k), (mix(vai, den, .40), k), (shade(vai, -.25), k)], [0, .45, 1])))
            if k > .02:
                fan = 22 * math.sin(t * 5.4)

                def quat(q, J):
                    x, y = J['a1'][2]
                    q.c.save()
                    q.c.translate(x, y)
                    q.c.rotate(62 + fan)
                    q.c.drawLine(0, 0, 0, -.10, q.stroke_paint(c, .02))
                    q.c.drawCircle(0, -.20, .125, q.paint(c))
                    q.c.restore()
                a = .93 * k
                nguoi(p, -390, -34, 430, 'quat', c, a, hat='bui', skirt=1., hold=quat, thick=1.1, sway=1.4 * math.sin(t * 5.4))
                p.rect(-452, -148, 124, 114, c, outline=False, shade_k=0, alpha=a)
                dip = .5 + .5 * math.sin(t * 2.1)       # ông ngâm chân: chậu thau và khăn vắt vai
                nguoi(p, -92, -58, 450, dict(lean=22 + 6 * dip, head=12, a1=(50 - 8 * dip, 26), a2=(36, 30), l1=(86, -84 + 6 * dip), l2=(78, -70 - 6 * dip)), c, a, hat='', thick=1.1)
                p.rect(-168, -190, 130, 156, c, outline=False, shade_k=0, alpha=a)
                p.poly([(-34, -76), (186, -76), (160, -30), (-8, -30)], c, outline=False, shade_k=0, alpha=a)
                near = .5 - .5 * math.cos(clamp((t - sang - .6) / (dur - sang - .6)) * TAU)      # thợ may lại gần đèn rồi lui
                nguoi(p, 330, -34, 480, dict(lean=6, a1=(20, 60), a2=(-20, 40), l1=(8, 0), l2=(-8, 0)), c, a, face=-1, hat='mu_canh', thick=1.1)
                z = 1 + 1.25 * near
                for s in (-1, 1):                       # hai bàn tay to dần, vỗ như cánh
                    flap = 14 * math.sin(t * 3.2) * near
                    with p.at(300 + s * 96 * z * .8, -300 - 60 * near, rot=s * (38 - 16 * near + flap), scale=z):
                        for j in range(5):
                            an = math.radians(-90 + (j - 2) * 19)
                            ln = (54, 72, 78, 72, 50)[j]
                            p.c.drawLine(0, 0, ln * math.cos(an), ln * math.sin(an), p.stroke_paint(c, 15, a))
                        p.c.drawCircle(0, 0, 24, p.paint(c, a))
                        p.c.drawLine(0, 8, -s * 10, 92, p.stroke_paint(c, 24, a))
        for i in range(n):                              # nếp rèm: dải sáng tối đi chậm theo gió
            x = xs[2 * i] + 8 * math.sin(t * .8 + i * .55)
            d = w / n
            g.c.drawRect(skia.Rect.MakeXYWH(x, -h, d, h + 12), skia.Paint(Shader=linear((x, 0), (x + d, 0), [('#04161a', .42), ('#04161a', 0), ('#ffffff', .10), ('#04161a', .30)], [0, .35, .6, 1])))
        g.c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h, w, 60), skia.Paint(Shader=linear((0, -h), (0, -h + 60), [('#04161a', .6), ('#04161a', 0)])))
    for i in range(n + 1):
        g.ellipse(-w / 2 + w * i / n, -h, 7, 11, '#b08a4a', width=3)


# bản đồ hư cấu: đất bên phải và trên, biển bên trái và dưới
BO_BIEN = ((-330, -262), (-296, -214), (-316, -168), (-256, -136), (-280, -92), (-214, -72), (-170, -108), (-132, -82), (-146, -34), (-194, 4), (-184, 48), (-126, 56), (-96, 92), (-138, 134), (-110, 184), (-48, 194), (-10, 154), (24, 172), (42, 224), (98, 240), (132, 200), (190, 212), (218, 262), (300, 272))
THANH_PHO = ((-40, -176), (238, 122), (52, -18), (196, -196))


@lru_cache(maxsize=1)
def _ban_do():
    """Các điểm hơi của bản đồ: (toạ độ, bán kính từng điểm). Bờ biển đậm nhất, sông và ký hiệu nhỏ hơn."""
    net = [(BO_BIEN, False, 250, 11.)]
    net += [([(cx + rx * math.cos(a) * (1 + .18 * math.sin(3 * a + p)), cy + ry * math.sin(a)) for a in np.linspace(0, TAU, 9)[:-1]], True, m, 9.) for cx, cy, rx, ry, p, m in ((-268, 96, 46, 26, 0, 34), (-322, 22, 24, 17, 2, 20))]
    net += [([(338, -150), (286, -166), (238, -118), (176, -112), (142, -52), (84, -52), (52, -18), (18, 34), (-44, 42), (-96, 92)], False, 96, 7.5)]              # sông chính ra vịnh
    net += [([(120, -262), (106, -214), (136, -170), (118, -112), (142, -52)], False, 42, 6.5)]                                                                  # nhánh sông
    net += [([(cx - 26, cy + 20), (cx - 3, cy - 22), (cx + 26, cy + 20)], None, 15, 7.) for cx, cy in ((230, -28), (284, 0), (246, 32))]                          # núi
    net += [([(cx - 38, cy), (cx - 19, cy - 9), (cx, cy), (cx + 19, cy + 9), (cx + 38, cy)], False, 13, 6.5) for cx, cy in ((-250, 176), (-44, 252), (-352, -76))]     # sóng
    sao = [(-322 + (50 if i % 4 == 0 else 34 if i % 2 == 0 else 11) * math.sin(TAU * i / 8), 236 - (50 if i % 4 == 0 else 34 if i % 2 == 0 else 11) * math.cos(TAU * i / 8)) for i in range(8)]
    net += [(sao, None, 46, 6.5), ([(-337, 174), (-337, 140), (-307, 174), (-307, 140)], None, 30, 5.)]                                                         # hoa gió, chữ N
    P, r = [], []
    for pts, khep, m, b in net:
        p = line_path(list(pts), len(pts) == 8) if khep is None else smooth_path(list(pts), khep)
        o = skia.PathMeasure(p, False)
        L = o.getLength()
        for i in range(m):
            q = o.getPosTan(L * i / (m if khep or len(pts) == 8 else m - 1))[0]
            P.append((q.x(), q.y()) if hasattr(q, 'x') else tuple(q))
            r.append(b)
    return np.array(P, np.float32), np.array(r, np.float32)


@asset('HC-VFX-055', 'Khói hơi thở hiện thành chữ số, bản đồ', era='WW2', basis='lớp học lén mùa đông Na Uy không có sưởi, thầy trò thở ra khói; chữ số và bờ biển là tưởng tượng, không vẽ nước nào có thật', tags=('khong_khi', 'chu'), at=(822, 603), dur=9., look='ww1_lan_dem')
def breath_figures(g, dur=9., phep='7 × 8 = 56', cho=(463, -128), cues=(.05, 5.2), size=236, c='#eaf3fb', w=760, nha=2):
    """Gốc ở miệng người thở. cues: giây hai lần thở ra; lần một thành phép tính, lần hai thành bản đồ: bờ biển, đảo, sông, núi, thành phố, hoa gió. nha: thành phố nào sáng đèn (0..3), None là không."""
    t = g.t
    n = 460
    A = diem((phep, size), n)
    B, lon = _ban_do()
    for j, (s, P) in enumerate(zip(cues, (A, B))):
        e = t - s
        end = (cues[1] if j == 0 else dur + 1.5) - s
        if not 0 < e < end + .9:
            continue
        q = rand('hơi hình', len(P), 6)
        lag = .55 * q[:, 0]
        k = np.clip((e - lag) / .95, 0, 1)
        k = k * k * (3 - 2 * k)
        out = np.clip((e - end + .1 + .3 * q[:, 1]) / 1., 0, 1)
        tx, ty = cho[0] + P[:, 0], cho[1] + P[:, 1]
        bend, lay_ = np.sin(np.pi * k), 9 - 5 * j                # bản đồ rung ít hơn để đọc được nét
        x = tx * k + bend * 60 * (q[:, 2] - .5) + lay_ * wob(t, q[:, 3] * TAU, .9) * k + 130 * out * (q[:, 4])
        y = ty * k + bend * (90 * (q[:, 5] - .5) - 30) + lay_ * wob(t, q[:, 4] * TAU, .8) * k - 120 * out * q[:, 2]
        r = (lon if j else 11) + (26 - 8 * j) * bend + 4 * q[:, 1] * (1 - j) + 46 * out
        a = np.where(e > lag, .90, 0) * (1 - out) * (.14 + .86 * k ** 3 if j else .45 + .55 * k)      # đang bay thì mờ, tới chỗ mới rõ nét
        im = soft_dot(c, 48, .10 + .25 * j)
        live = float(k.mean()) * (1 - float(out.mean()))
        g.glow(cho[0], cho[1], w * .52, '#c9dcf0', .22 * live, sy=.55)
        if j == 1 and live > .02:               # đất liền phủ sương mỏng, biển để tối
            with veil(g, cho[0] - 420, cho[1] - 330, 840, 660, .25, .50 * live) as p:
                dat = smooth_path([(cho[0] + u, cho[1] + v) for u, v in BO_BIEN])
                dat.lineTo(cho[0] + 360, cho[1] + 250)
                dat.lineTo(cho[0] + 360, cho[1] - 270)
                dat.close()
                p.c.drawPath(dat, p.paint('#b9cfe4', 1., 12, shader=radial(cho[0] + 60, cho[1] - 20, 370, [('#b9cfe4', 1), ('#b9cfe4', .9), ('#b9cfe4', 0)], [0, .5, 1])))
        for i in np.flatnonzero(a > .02):
            sprite(g, im, float(x[i]), float(y[i]), float(r[i]), float(a[i]) * (.8 + .2 * j))
        if j == 1:
            for i, (u, v) in enumerate(THANH_PHO):               # chấm thành phố; nhà mình thì sáng đèn
                z = spring(e - 1.5 - .22 * i - .6 * (i == nha)) * (1 - float(out.mean()))
                if z <= 0:
                    continue
                if i == nha:
                    g.glow(cho[0] + u, cho[1] + v, 78 * z, '#ffc766', .95)
                g.ellipse(cho[0] + u, cho[1] + v, 13 * z, 13 * z, '#ffe2a0' if i == nha else '#ffffff', outline=False, shade_k=0)
                g.c.drawCircle(cho[0] + u, cho[1] + v, 22 * z, g.stroke_paint('#ffd48a' if i == nha else '#ffffff', 4, .9 * min(1, z)))
    for turn in cues:                           # luồng hơi đầu miệng
        for i in range(8):
            a = (t - turn - i * .10) / 1.3
            if 0 < a < 1:
                sprite(g, puff(f'hm{i % 3}', '#cfdeec', '#ffffff', 96, .5), 20 + 190 * a, -38 * a + 16 * math.sin(i * 2.4), 16 + 74 * a, .55 * (1 - a), rot=i * 70)


# ================================================================ chữ của hai người, chữ khi giấy khô
def _bong_loi(g, loi, x, y, size, c, t, t0, each, side, wmax):
    """Một dòng lẩm bẩm: từng chữ bật ra không đều, vừa ra vừa nhỏ dần ở cuối câu như nuốt lời."""
    words, x0 = loi.split(' '), x
    gap = size * .27
    widths = [chu(w, size, 'Italic', 'left')[1] for w in words]
    total = sum(widths) + gap * (len(words) - 1)
    k = min(1., wmax / total)
    if side < 0:
        x = x0 - total * k
    q = rand(loi, len(words), 3)
    for i, (w, wd) in enumerate(zip(words, widths)):
        e = t - t0 - i * each
        if e > 0:
            z = spring(e, .3, 14, 20)
            tail = 1 - .16 * i / max(1, len(words) - 1)
            bob = 3.2 * math.sin(t * 3.1 + i * 1.3) + 9 * (q[i, 0] - .5)
            with g.at(x + wd * k * .5, y + bob, rot=5 * (q[i, 1] - .5), scale=k * z * tail):
                p, _ = chu(w, size, 'Italic', 'center')
                g.c.drawPath(p, g.stroke_paint('#0c0a0d', 13, .85))
                g.c.drawPath(p, g.paint(c))
        x += (wd + gap) * k
    return total * k


@asset('HC-VFX-056', 'Hai phụ đề song song hai màu cho lời độc thoại lẩm bẩm', era='WW2', basis='cách trình bày: hai người nói một mình bằng hai thứ tiếng cùng lúc, mỗi người một màu và một phía', tags=('chu',), screen=True, at=(0, 0), dur=7.)
def twin_mutter(g, dur=7., a='Ria như cái chổi. Chắc giấu được nửa cân đậu trong đó.', b='Ông này gầy đến mức cái áo đang mặc ông ta.', c='#7fd0ff', c2='#ffb45c', starts=(.2, 1.1), each=.27, size=62, y=(872, 990)):
    """a hiện từ mép trái, b căn về mép phải; đầu mỗi dòng có cái miệng lẩm bẩm mấp máy. Hai dòng chạy chồng thời gian, đọc được cả hai."""
    t = g.t
    out = 1 - after(t, dur - .5, .45)
    g.c.saveLayerAlpha(skia.Rect.MakeLTRB(0, 720, W, H), round(255 * out))
    for side, loi, col, t0, yy in ((1, a, c, starts[0], y[0]), (-1, b, c2, starts[1], y[1])):
        e = t - t0
        if e <= 0:
            continue
        k = ease(e / .5)
        x0 = 150 if side > 0 else W - 150
        band = [(0, yy - 66), (1540 * k, yy - 66), (1610 * k, yy + 34), (0, yy + 34)]
        band = band if side > 0 else [(W - p, q) for p, q in band]
        xs = [p for p, _ in band]
        g.c.drawPath(line_path(band), skia.Paint(AntiAlias=True, Shader=linear((0 if side > 0 else W, 0), (max(xs) if side > 0 else min(xs), 0), [('#0c0a0d', .80), ('#0c0a0d', .52), ('#0c0a0d', 0)], [0, .72, 1])))
        g.rect(0 if side > 0 else W - 16, yy - 66, 16, 100, col, outline=False, shade_k=0)
        talk = e < each * len(loi.split(' ')) + .2                  # miệng: mở khép theo từng chữ
        op = (abs(math.sin(e * math.pi / each)) * .8 + .12) if talk else .08
        mx = 76 if side > 0 else W - 76
        with g.at(mx, yy - 16, rot=-7 * side):
            g.path(smooth_path([(-34, 0), (-14, -11 - 9 * op), (0, -7 - 9 * op), (14, -11 - 9 * op), (34, 0), (14, 9 + 17 * op), (-14, 9 + 17 * op)], True), col, width=4, shade_k=0)
            g.path(smooth_path([(-21, 0), (0, -3 - 8 * op), (21, 0), (0, 3 + 12 * op)], True), '#1a1014', outline=False, shade_k=0)
        for j in range(3):                      # tiếng nói nhỏ thoát ra ngoài miệng
            f = (t * 1.6 + j / 3) % 1.
            if talk:
                g.c.drawArc(skia.Rect.MakeXYWH(mx + side * (28 + 26 * f) - 14 - 9 * f, yy - 30 - 9 * f, 28 + 18 * f, 28 + 18 * f), -48 if side > 0 else 132, 96, False, g.stroke_paint(col, 4, 1 - f))
        _bong_loi(g, loi, x0, yy, size, col, t, t0 + .2, each, side, 1560)
    g.c.restore()


@asset('HC-VFX-057', 'Chữ mực nổi lên khi giấy khô', era='WW2', basis='phòng sấy giấy của viện lịch sử Warsaw 1946: vé tàu điện và giấy vụn phơi khô, chữ còn đọc được; nội dung tờ vé hư cấu', tags=('chu',), at=(1310, 172), dur=8., look='ww1_van_phong')
def drying_ink(g, dur=8., w=610, h=660, chu_giay=(('Vé tàu điện', 86, 'Regular', '#2b2350'), ('Một lượt', 104, 'Italic', '#8d2320'), ('Số 0417', 70, 'Regular', '#2b2350')), kho=6.4, giay='#efdfb6', day=True):
    """Gốc ở giữa dây phơi. kho: giây tờ giấy khô hẳn. Chỗ ướt sẫm rút dần xuống góc dưới, mực hiện đúng ở nơi vừa khô."""
    t = g.t
    if day:
        g.curve([(-760, -34), (-w * .4, 0), (w * .4, 2), (760, -30)], 6, '#3a2c20')
    with g.at(0, 4, rot=.9 * math.sin(t * 1.2)):
        gw, gh = 155, 175
        yy, xx = np.mgrid[0:gh, 0:gw].astype(np.float32)
        u, v = xx / gw, yy / gh
        n = tile('giấy ướt', gw, gh, 2.0)
        k = clamp(t / kho)
        d = (v * .72 + abs(u - .62) * .34 + .34 * (n - .5))
        edge = 1.42 * ease(k) - .20
        dry = 1 - step(d, edge - .04, edge + .04)
        wet = 1 - dry
        sway = 6 * math.sin(t * 1.7)
        out = line_path([(-w / 2, 0), (w / 2, 0), (w / 2 + sway, h), (w * .1 + sway, h - 8), (-w * .22 + sway, h + 5), (-w / 2 + sway, h - 2)])
        g.c.save()
        g.c.translate(12, 16)
        g.c.drawPath(out, g.paint('#120c08', .32, 10))
        g.c.restore()
        g.path(out, giay, width=3.5, shade_k=0)
        with g.clip(out):
            base = np.asarray(rgb(giay), np.float32)
            wetc = np.asarray(rgb('#8e7f63'), np.float32)
            col = base * (.90 + .14 * n[..., None]) * dry[..., None] + wetc * (.86 + .2 * n[..., None]) * wet[..., None]
            tide = np.exp(-((wet - .5) / .28) ** 2) * (0 < k < 1)        # vệt ố nơi mép nước rút
            col = col * (1 - .34 * tide[..., None])
            lay(g, opaque(col), -w / 2 - 10, -4, w + 26, h + 14)
            fr = line_path([(-w / 2 + 40, 48), (w / 2 - 40, 48), (w / 2 - 40, h - 56), (-w / 2 + 40, h - 56)])
            sw, sh = 310, 350                   # lớp mực, chỉ còn nơi đã khô
            sf = skia.Surface(sw, sh)
            p = Pen(sf.getCanvas(), t)
            p.c.scale(sw / (w + 26), sh / (h + 14))
            p.c.translate(w / 2 + 10, 4)
            p.c.drawPath(fr, p.stroke_paint('#2b2350', 7, .9))
            yk = 160
            for s, size, st, cc in chu_giay:
                q, tw = chu(s, size, st)
                z = min(1., (w - 130) / tw)
                p.c.save()
                p.c.translate(0, yk)
                p.c.scale(z, z)
                p.c.drawPath(q, p.paint(cc))
                p.c.restore()
                yk += 128
            for j in range(3):
                dash_text(p, -w / 2 + 84, yk - 34 + 44 * j, w - 168, 38, '#2b2350', .8, f'vé{j}', 5)
            m = skia.Paint(BlendMode=skia.BlendMode.kDstIn)
            p.c.resetMatrix()
            p.c.drawImageRect(premul(dry, '#ffffff'), skia.Rect.MakeWH(sw, sh), LIN, m)
            g.c.drawImageRect(sf.makeImageSnapshot(), skia.Rect.MakeXYWH(-w / 2 - 10, -4, w + 26, h + 14), LIN, skia.Paint())
            g.c.drawCircle(w * .30, h - 150, 26, g.paint('#2b1f18', .9))        # lỗ bấm vé
        for i, (a, b, c) in enumerate(rand('giọt giấy', 5, 3)):                  # nước rỏ thưa dần
            per = .7 + 2.8 * k
            f = (t / per + a) % 1.
            if k < .92 and i < 5 * (1 - k) + 1:
                x = (b - .5) * w * .9 + sway
                y = h + 4 + (9 * f if f < .35 else 3 + 640 * (f - .35) ** 2)
                g.path(smooth_path([(x, y - 15), (x + 7, y + 3), (x, y + 10), (x - 7, y + 3)], True), '#cfe0e6', width=2, shade_k=0, alpha=.95 * (1 - f ** 4))
        for x in (-w * .36, w * .36):           # kẹp tre
            g.poly([(x - 13, -42), (x + 13, -42), (x + 10, 34), (x - 10, 34)], '#c99a56', width=3.5)
            g.line([(x, -40), (x, 32)], 3, '#5f4320')


# ---------------------------------------------------------------- voi trong tối
@lru_cache(maxsize=1)
def _voi():
    """Con voi đứng nghiêng, quay đầu sang trái, trong khung 1500×960, nung một lần."""
    def draw(g):
        da, toi = '#8d8790', '#6d6872'
        for x, y in ((1090, 520), (560, 540)):
            g.path(smooth_path([(x - 90, y), (x + 80, y), (x + 74, 850), (x + 88, 930), (x - 86, 930), (x - 72, 850)], True), toi, width=7)
        g.curve([(1330, 380), (1392, 500), (1376, 640)], 22, toi)
        for d in (-14, 0, 13):
            g.line([(1376, 636), (1372 + d, 708)], 8, '#3f3a44')
        g.path(smooth_path([(470, 260), (700, 130), (980, 120), (1230, 190), (1350, 360), (1330, 590), (1160, 690), (820, 700), (560, 640)], True), da, width=8)
        for x in (1210, 690):
            g.path(smooth_path([(x - 104, 540), (x + 96, 540), (x + 84, 840), (x + 100, 936), (x - 100, 936), (x - 84, 840)], True), da, width=8)
            for j in range(4):
                g.path(smooth_path([(x - 82 + 46 * j, 936), (x - 80 + 46 * j, 902), (x - 48 + 46 * j, 902), (x - 46 + 46 * j, 936)], True), '#d8cdbf', width=4, shade_k=0)
            for j in range(3):
                g.curve([(x - 78, 720 + 44 * j), (x, 736 + 44 * j), (x + 78, 720 + 44 * j)], 5, '#5a5460', .8)
        g.path(smooth_path([(560, 210), (420, 130), (280, 180), (214, 330), (226, 470), (262, 600), (246, 730), (196, 806), (120, 800), (132, 860), (222, 872), (310, 790), (342, 640), (372, 560), (470, 540), (590, 420)], True), da, width=8)
        for j in range(9):
            a = 500 + 34 * j
            g.curve([(232 + 5 * j * (j < 4) + 12, a), (280, a + 12), (338 - 2 * j, a)], 5, '#5a5460', .85)
        g.path(smooth_path([(300, 548), (286, 640), (330, 676), (372, 640), (352, 610), (330, 624), (330, 556)], True), '#f1e6cf', width=5)
        g.path(smooth_path([(560, 190), (700, 170), (770, 320), (726, 520), (610, 590), (560, 480), (520, 340)], True), '#a39ca6', width=8)
        for a in (0, 1, 2):
            g.curve([(600 + 34 * a, 250), (640 + 34 * a, 370), (610 + 28 * a, 500)], 5, '#6d6872', .7)
        g.ellipse(352, 330, 30, 23, '#1b1512', width=5)
        g.ellipse(344, 323, 9, 8, '#ffffff', outline=False, shade_k=0)
        for j in range(4):
            g.curve([(312, 296 - 13 * j), (356, 280 - 14 * j), (400, 300 - 12 * j)], 4, '#5a5460', .8)
        for j in range(4):
            g.line([(322 + 16 * j, 304), (314 + 16 * j, 286)], 5, '#1b1512')
        for a, b, c in rand('da voi', 60, 3):
            x, y = 640 + 640 * a, 190 + 440 * b
            g.curve([(x, y), (x + 24 + 30 * c, y + 8), (x + 50 + 40 * c, y - 2)], 4, '#6d6872', .55)
    return bake(1500, 960, draw)


@asset('HC-VFX-058', 'Quầng đèn pin hé từng phần của con voi', era='WW2', basis='Belfast 1941, người trực phòng không soi đèn pin che bớt sáng; con voi con được cô gác vườn thú dắt về nhà là chuyện có thật được kể lại hư cấu', tags=('anh_sang',), screen=True, at=(0, 0), dur=9., look='ww1_lan_dem')
def torch_elephant(g, dur=9., x=640, y=120, scale=.84, r=225, tay=(872, 650), di=((0., .54, .90), (2.0, .57, .37), (3.7, .86, .80), (5.6, .765, .345)), dark=.90, c='#ffe3a6'):
    """x, y, scale: chỗ đặt voi trên khung. di: (giây, x, y theo tỉ lệ thân voi) đèn rọi tới. Ngoài quầng sáng chỉ còn tối; cả con voi không bao giờ hiện hết."""
    t = g.t
    w, h = 1500 * scale, 960 * scale
    i = max(j for j, q in enumerate(di) if t >= q[0])
    a, b = di[i], di[min(i + 1, len(di) - 1)]
    k = ease((t - b[0] + .8) / .8) if b is not a else 0.          # dừng xem một chỗ rồi mới lia đi
    px = x + w * lerp(a[1], b[1], k) + 9 * wob(t, .5, 2.3)
    py = y + h * lerp(a[2], b[2], k) + 9 * wob(t, 2.5, 2.7)
    on = after(t, .0, .25)
    gw, gh = 240, 135
    gx, gy = grid(gw, gh)
    d = np.hypot(gx - px, (gy - py) * 1.04)
    hole = 1 - step(d, r * .82, r * 1.12)
    dx, dy = px - tay[0], py - tay[1]
    L = math.hypot(dx, dy) or 1.
    s = ((gx - tay[0]) * dx + (gy - tay[1]) * dy) / (L * L)
    off = np.abs((gx - tay[0]) * dy - (gy - tay[1]) * dx) / L
    cone = np.clip(1 - off / (14 + (r - 14) * np.clip(s, 0, 1)), 0, 1) ** .7 * (s > 0) * (s < 1.02)
    lui = 1 - .80 * step(tay[0] + 330 - gx, 0, 620)             # phía người đứng còn sáng trời, chỗ con voi mới tối hẳn
    K.cover(g, np.clip(dark * lui - .30 * cone * on, 0, 1) * (1 - hole * on * .15), '#04060b')
    R = r * 1.14
    m_ = R + 24                                 # vùng cắt rộng hơn quầng sáng, chỗ mép đã trong suốt nên không lộ đường kẻ
    box = skia.Rect.MakeLTRB(math.floor(px - m_), math.floor(py - m_), math.ceil(px + m_), math.ceil(py + m_))
    g.c.saveLayer(box, skia.Paint(Alphaf=on))
    g.c.drawRect(box, g.paint('#4a4038'))
    m = skia.Matrix()
    m.setScale(-scale, scale)
    m.postTranslate(x + w + 3 * math.sin(t * 1.4), y + 5 * math.sin(t * 1.4))
    g.c.drawRect(box, skia.Paint(Shader=_voi().makeShader(skia.TileMode.kDecal, skia.TileMode.kDecal, LIN, m)))
    g.c.drawRect(box, skia.Paint(BlendMode=skia.BlendMode.kMultiply, Shader=radial(px, py, R, [('#fff2d2', 1), (c, 1), ('#8b6a3c', 1)], [0, .55, 1])))
    g.c.drawRect(box, skia.Paint(BlendMode=skia.BlendMode.kDstIn, Shader=radial(px, py, R, [('#ffffff', 1), ('#ffffff', 1), ('#ffffff', 0), ('#ffffff', 0)], [0, .84, .985, 1])))
    g.c.restore()
    g.c.drawCircle(px, py, r * .97, g.stroke_paint('#fff4d6', 5, .5 * on, 3))
    K.cover(g, np.clip(cone * .17 * on * (1 - hole), 0, 1), c, .8)
    q = rand('bụi đèn pin', 46, 4)
    s = (q[:, 0] + t * .03) % 1.
    side = (q[:, 1] - .5) * 2 * (12 + (r - 20) * s)
    motes(g, tay[0] + dx * s - dy / L * side + 9 * wob(t, q[:, 2] * TAU, 1.), tay[1] + dy * s + dx / L * side, 1.6 + 2.6 * q[:, 3], .75 * on, '#fff0cc', levels=1)
    with g.at(tay[0], tay[1], rot=math.degrees(math.atan2(dy, dx))):
        g.rect(-74, -13, 62, 26, '#3b3f46', r=5)
        g.poly([(-14, -13), (8, -23), (8, 23), (-14, 13)], '#565b63')
        g.ellipse(8, 0, 6, 21, '#fff6da', outline=False, shade_k=0)


# ---------------------------------------------------------------- làng ga trắng
def _ga(g, x, y, w, h, wind, t, ph, dau=None):
    """Tấm ga treo trên dây: gió thì mép dưới vén lên và thân căng phồng về bên phải."""
    f = math.sin(t * 4.2 + ph) * .10 * wind + math.sin(t * 7.7 + ph * 2) * .04 * wind
    bulge = (.62 + f) * wind
    lift = h * (.42 + f * 1.6) * wind
    push = w * (.60 + f * 2) * wind
    bl, br = (x + push * .75, y + h - lift * .72), (x + w + push, y + h - lift)
    m = skia.Path()
    m.moveTo(x, y)
    m.quadTo(x + w * .5, y + 9 * (1 - wind), x + w, y)
    m.cubicTo(x + w + bulge * w * .72, y + h * .22, br[0] + bulge * w * .30, br[1] - h * .30, *br)
    m.quadTo((bl[0] + br[0]) / 2 - bulge * w * .10, (bl[1] + br[1]) / 2 + h * (.05 + .16 * wind) + 6 * math.sin(t * 3 + ph), *bl)
    m.cubicTo(bl[0] + bulge * w * .34, bl[1] - h * .26, x + bulge * w * .56, y + h * .30, x, y)
    m.close()
    g.path(m, '#f7f6f1', width=3 + w / 130, shade_k=0)
    with g.clip(m):
        g.c.drawRect(skia.Rect.MakeLTRB(x - 10, y - 10, x + w * 2.1, y + h * 1.25), skia.Paint(Shader=linear((x, y), (x + w * 1.45, y + h * .7), [('#8fa0b4', .55), ('#ffffff', 0), ('#ffffff', .15), ('#8494aa', .62)], [0, .34, .62, 1])))
        for j in range(1, 4):
            a = j / 4
            g.curve([(x + w * a, y), (x + w * a + bulge * w * .60, y + h * .35), (lerp(bl[0], br[0], a), lerp(bl[1], br[1], a) + 6)], 2 + w / 80, '#a9b4c4', .75)
    if dau:
        q = .34 + .1 * bulge
        with g.at(lerp(x, bl[0], q) + w * .62, y + h * .42, rot=-16 * wind, scale=w / 190):
            dau(g)


@asset('HC-VFX-059', 'Gió lên làm cả làng trắng phồng như buồm', era='WW2', basis='làng treo ga trắng khắp nơi; dây phơi, ga, tháp chuông; không cờ hiệu', tags=('khong_khi',), at=(0, 0), z=-20, dur=8., bg='HC-BG-990', look='cq_som_mai')
def village_sails(g, dur=8., gio=(1.6, 3.4, 6.6), troi=None, manh=1.):
    """Gốc góc trên trái cảnh toàn, vẽ sau diễn viên. gio: (giây gió nổi, giây căng nhất, giây bắt đầu lặng)."""
    t = g.t
    x0, x1 = -420, W + 420
    if troi:
        g.c.drawRect(skia.Rect.MakeLTRB(x0, -300, x1, 660), skia.Paint(Shader=linear((0, -100), (0, 640), [(troi[0], 1), (troi[1], 1)])))
    wind = manh * after(t, gio[0], gio[1] - gio[0]) * (1 - .72 * after(t, gio[2], 1.6))
    for i, (a, b, c) in enumerate(rand('mây ga', 6, 3)):
        sprite(g, puff(f'mga{i % 3}', '#dfe7ec', '#ffffff', 120, .5), (a * 3000 + t * (20 + 130 * wind)) % 3100 - 640, 40 + 210 * b, 130 + 110 * c, .9, sy=.42)
    g.path(smooth_path([(x0, 620), (x0, 500), (150, 430), (620, 480), (1050, 400), (1500, 460), (x1, 390), (x1, 640)], True), '#8fa87a', outline=False, shade_k=0)
    roof = ('#b2523a', '#9d4431', '#c0644a')
    for i, (a, b, c) in enumerate(rand('nhà làng', 15, 3)):             # hai bậc nhà
        row = i % 2
        x, y, s = x0 + (x1 - x0) * (i + .4 * a) / 15, 560 + 92 * row + 24 * b, 1. + .45 * row
        w, h = (120 + 50 * c) * s, (76 + 26 * b) * s
        g.rect(x, y - h, w, h, ('#efe3cb', '#e2cfae', '#d9d3c4')[i % 3], width=3, shade_k=.1)
        g.poly([(x - 12, y - h), (x + w + 12, y - h), (x + w * .80, y - h - 56 * s), (x + w * .20, y - h - 56 * s)], roof[i % 3], width=3)
        for j in (0, 1):
            g.rect(x + w * (.20 + .40 * j), y - h * .68, w * .17, h * .36, '#4c5a63', width=2, shade_k=0)
    g.rect(1180, 250, 116, 330, '#e8dcc3', width=4)                        # tháp chuông
    g.poly([(1164, 254), (1312, 254), (1238, 96)], '#6d7f78', width=4)
    sw = 26 * math.sin(t * 5) * wind
    with g.at(1238, 292, rot=sw):
        g.poly([(-26, 52), (26, 52), (17, 8), (0, 0), (-17, 8)], '#c49a45', width=3)
    g.rect(x0, 650, x1 - x0, 760, '#b9b09c', outline=False, shade_k=0)     # sân đá
    for i, (a, b, c) in enumerate(rand('đá sân', 70, 3)):
        v = b ** 1.3
        g.ellipse(x0 + (x1 - x0) * a, 668 + 560 * v, 34 + 70 * v, 6 + 14 * v, '#a29884' if c > .5 else '#c9c0ac', outline=False, shade_k=0)

    def vit(p):                                 # miếng vá hình con vịt
        p.path(smooth_path([(-34, 8), (-14, -8), (6, -6), (12, -28), (32, -30), (30, -14), (22, 0), (20, 18), (-14, 24)], True), '#e8b545', width=3)
        p.poly([(31, -25), (48, -20), (31, -16)], '#d9702f', width=2)
    for yy, n, w, h, sag, off in ((470, 13, 96, 84, 16, 0.), (560, 11, 150, 138, 24, 1.), (672, 7, 250, 226, 34, 2.)):
        step_x = (x1 - x0) / n
        pts = [(x0 + step_x * i, yy + sag * (i % 2) - 14 * wind * (i % 2)) for i in range(n + 1)]
        for i in range(n):
            (ax, ay), (bx, by) = pts[i], pts[i + 1]
            g.line([(ax, ay), (bx, by)], 2.5 + off, '#4b4238')
        for i in range(n):
            ph = i * 1.7 + off * 2
            lag = clamp(wind * 1.25 - .25 * abs(math.sin(ph)))
            _ga(g, pts[i][0] + (step_x - w) * .35, lerp(pts[i][1], pts[i + 1][1], .4) + 2, w, h, lag, t, ph, vit if off == 2. and i == 4 else None)
    q = rand('lá ga', 30, 4)
    x = (q[:, 0] * 2900 + (t * 260 + 900 * after(t, gio[0], 5.)) * (.7 + .6 * q[:, 2])) % 2900 - 450
    y = 420 + 560 * q[:, 1] + 34 * wob(t, q[:, 3] * TAU, 2.4)
    strokes(g, x - 60 * wind, y + 5, x, y, 4, .8 * min(1, wind * 1.5), '#ffffff')


# ---------------------------------------------------------------- thập niên trên tường
@lru_cache(maxsize=8)
def _giay_dan(i, w=360, h=360):
    """Một ô giấy dán tường lặp được, theo thập niên."""
    def draw(g):
        if i == 0:                              # 1946: sọc nhạt, bó hoa nhỏ
            g.rect(0, 0, w, h, '#d9c79f', outline=False, shade_k=0)
            for x in range(0, w, 60):
                g.rect(x, 0, 22, h, '#cbb685', outline=False, shade_k=0)
            for x, y in ((70, 80), (250, 80), (160, 260), (340, 260), (-20, 260)):
                for a in range(3):
                    g.curve([(x, y + 44), (x + 13 * (a - 1), y + 14), (x + 24 * (a - 1), y - 6)], 4, '#6f7d4a')
                    g.ellipse(x + 24 * (a - 1), y - 12 - 10 * (a == 1), 14, 14, '#b05a52', outline=False, shade_k=0)
        elif i == 1:                            # 1963: hình học xanh cam
            g.rect(0, 0, w, h, '#a9cdbf', outline=False, shade_k=0)
            for x, y in ((90, 90), (270, 270)):
                g.ellipse(x, y, 82, 82, '#f3e3bf', outline=False, shade_k=0)
                g.c.drawArc(skia.Rect.MakeXYWH(x - 82, y - 82, 164, 164), 90, 180, True, g.paint('#d9783a'))
            for x, y in ((270, 90), (90, 270)):
                g.poly([(x, y - 74), (x + 44, y), (x, y + 74), (x - 44, y)], '#3d7c80', outline=False, shade_k=0)
        elif i == 2:                            # 1987: hoa to nâu kem
            g.rect(0, 0, w, h, '#8a5a3c', outline=False, shade_k=0)
            for x, y, s in ((90, 100, 1.), (270, 280, 1.), (270, 60, .55), (90, 290, .55)):
                for a in range(7):
                    r = a / 7 * TAU
                    g.ellipse(x + 50 * s * math.cos(r), y + 50 * s * math.sin(r), 32 * s, 32 * s, '#e3b06a', outline=False, shade_k=0)
                g.ellipse(x, y, 32 * s, 32 * s, '#f6e3b8', outline=False, shade_k=0)
        else:                                   # 2022: sơn trơn
            g.rect(0, 0, w, h, '#dfe3e0', outline=False, shade_k=0)
    return bake(w, h, draw)


@asset('HC-VFX-060', 'Giấy dán tường và ánh sáng đổi thập niên trong một cú máy', era='WW2', basis='một phòng ăn Liverpool từ 1946 tới 2022; hoa văn tự vẽ theo dáng chung mỗi thời', tags=('do_hoa', 'anh_sang'), at=(0, 0), z=-20, dur=9., bg='HC-BG-990', look='trung_tinh')
def wallpaper_decades(g, dur=9., nam=('1946', '1963', '1987', '2022'), doi=(1.7, 4.1, 6.5), keo=1.35, san=880):
    """Gốc góc trên trái cảnh toàn, vẽ sau diễn viên. doi: giây bắt đầu kéo từng cuộn giấy mới từ trên xuống; ô nắng và màu đèn đổi theo."""
    t = g.t
    x0, x1, top = -420, W + 420, -260
    tint = (('#ffcf87', .30), ('#fff0b8', .20), ('#ff9a4a', .34), ('#dfeaff', .16))

    def tuong(i, y0, y1):
        img = _giay_dan(i)
        m = skia.Matrix()
        m.setScale(.62, .62)
        g.c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.Paint(Shader=img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, LIN, m)))
        c, a = tint[i]
        g.c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), g.paint(c, a))
    now = sum(t >= d + keo for d in doi)
    tuong(now, top, san)
    roll = None
    for i, d in enumerate(doi):
        if d <= t < d + keo:
            yy = lerp(top + 120, san + 60, ease((t - d) / keo))
            g.c.save()
            g.c.clipRect(skia.Rect.MakeLTRB(x0, top, x1, min(yy, san)))
            tuong(i + 1, top, san)
            for x in range(-400, x1, 300):      # mối nối giữa các khổ giấy
                g.line([(x, top), (x, yy)], 3, '#000000', .22 * (1 - (t - d) / keo))
            g.c.restore()
            roll = i, yy
    k = now + (ease((t - doi[now]) / keo) if now < len(doi) and t > doi[now] else 0)
    sx = lerp(420, 1500, k / 3) + 14 * t        # ô nắng đi ngang tường qua các năm
    sun = lerp(.62, .40, abs(math.sin(k * math.pi)))
    slope = lerp(150, -170, k / 3)
    for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)):
        x, y = sx + a * 176 + slope * b * .62, 250 + 210 * b
        g.beam([(x, y), (x + 160, y), (x + 160 + slope * .55, y + 192), (x + slope * .55, y + 192)], mix('#ffd58c', '#fff6df', k / 3), sun, 5)
    g.rect(x0, san - 66, x1 - x0, 66, mix('#6b4a30', '#f1f1ec', k / 3), width=4, shade_k=.1)       # chân tường
    g.rect(x0, san, x1 - x0, 520, mix('#5a3d28', '#b79a74', k / 3), width=4, shade_k=0)
    for i in range(-3, 24):
        g.line([(960 + (i - 10) * 120, san), (960 + (i - 10) * 300, san + 420)], 3, '#2c1c12', .45)
    i, frac = min(3, int(k)), k - int(k)        # tờ lịch treo tường
    with g.at(1530, 330, rot=1.2 * math.sin(t * 1.3)):
        g.line([(0, -120), (-70, -84)], 4, '#2c1c12')
        g.line([(0, -120), (70, -84)], 4, '#2c1c12')
        g.rect(-112, -86, 224, 216, '#fbf6e8', width=5, shade_k=.06)
        g.rect(-112, -86, 224, 52, ('#9c3b2e', '#2f7f7a', '#c46a22', '#3a4a5c')[i], width=4, shade_k=0)
        g.text(nam[i if frac < .5 or i == 3 else i + 1], 0, 66, 104, '#2a1d14')
    if roll:                                    # cuộn giấy đang trải xuống
        i, yy = roll
        g.c.drawRect(skia.Rect.MakeLTRB(x0, yy, x1, yy + 34), g.paint('#000000', .30, 12))
        base = ('#d9c79f', '#a9cdbf', '#8a5a3c', '#dfe3e0')[i + 1]
        g.c.drawRect(skia.Rect.MakeLTRB(x0, yy - 34, x1, yy + 30), skia.Paint(Shader=linear((0, yy - 34), (0, yy + 30), [(shade(base, -.25), 1), (shade(base, .45), 1), (shade(base, .1), 1), (shade(base, -.45), 1)], [0, .35, .6, 1])))
        g.line([(x0, yy + 30), (x1, yy + 30)], 4, '#2c1c12')
        g.line([(x0, yy - 34), (x1, yy - 34)], 3, '#2c1c12', .7)
