"""HC-VFX-061..090: hình tượng của năm phim cuối, rồi khí trời, ánh sáng, nước lửa khói bụi nhiều phim cùng cần.

Cùng quy ước với lô 01 và 02. Mã khai `at=(0, 0), z=-20` lấy gốc ở góc trên trái cảnh toàn (sàn y=880) và nằm sau diễn viên;
mã khai `screen=True` nhận khung 1920×1080. Trời của bối cảnh được giữ nguyên, hiệu ứng chỉ vẽ phần của mình.
"""
import math
from functools import lru_cache

import numpy as np
import skia

from ...core.registry import asset
from . import kit_khi as K
from .kit_khi import FULL, H, LIN, TAU, W, Pen, after, alpha8, bake, chu, clamp, color, dash_text, ease, grain, grid, lay, lerp, line_path, linear, mask_of, mix, motes, nen, net_dan, nguoi, opaque, pixels, premul, puff, radial, rand, rgb, shade, smooth_path, smudge, soft, soft_dot, spring, sprite, step, strokes, thu, tile, tube, veil, wob  # noqa: F401

SAN = 880                   # sàn của cảnh toàn


# ================================================================ giấy báo cắt hình
def _giay_bao(g, path, key, size=20, c='#ebe2c6', vien=9, net=.55, chu_mo=.62):
    """Tô một hình bằng giấy báo: viền trắng vết kéo, trong là cột chữ xa."""
    g.c.save()
    g.c.translate(7, 10)
    g.c.drawPath(path, g.paint('#000000', .45, 7))
    g.c.restore()
    g.c.drawPath(path, g.stroke_paint('#fffdf4', vien))
    g.c.drawPath(path, g.stroke_paint('#2a231a', 1.5 + 4 * net, net))
    g.c.drawPath(path, g.paint(c))
    b = path.getBounds()
    with g.clip(path):
        for i, y in enumerate(np.arange(b.top() + size, b.bottom() + size, size * 1.05)):
            for j, x in enumerate(np.arange(b.left() + 5, b.right(), 150)):
                dash_text(g, float(x), float(y), 138, size, '#4a4336', chu_mo, f'{key}{i % 7}{j % 3}', 4)


@asset('HC-VFX-061', 'Bản tin bịa diễn bằng hình cắt giấy báo', era='WW2', basis='người lính cao su Amazon đọc báo gói cá và bịa tin cho bạn vui; máy bay bánh mủ cao su là lời bịa trong phim', tags=('do_hoa', 'chu'), at=(1325, 985), dur=8., look='cq_kho_thoc')
def newsprint_play(g, dur=8., tit='TIN TỪ BIỂN LỚN', cues=(.3, 1.5, 3.3, 4.4), mu='#1d1a18', giay='#ebe2c6'):
    """Gốc ở sàn, giữa sân khấu giấy. cues: giây tờ báo mở, máy bay bật ra, máy bay chạm đất, hình nhân nhảy lên."""
    t = g.t
    o, bay, cham, nhay = cues
    k = spring(t - o, .6, 7, 9)
    flat = [(-470, 0), (470, 0), (340, -190), (-340, -190)]               # tờ báo mở nằm trên sàn, làm mặt sân khấu
    g.c.save()
    g.c.scale(max(.02, k), 1)
    g.c.save()
    g.c.translate(10, 16)
    g.c.drawPath(line_path(flat), g.paint('#000000', .38, 10))
    g.c.restore()
    g.path(line_path(flat), giay, width=5, shade_k=.05)
    m = skia.Matrix()
    m.setPolyToPoly([skia.Point(-450, 0), skia.Point(450, 0), skia.Point(450, -400), skia.Point(-450, -400)], [skia.Point(*q) for q in flat])
    g.c.concat(m)
    p, tw = chu(tit, 108, 'Regular')
    z = min(1., 820 / tw)
    g.c.save()
    g.c.translate(0, -40)
    g.c.scale(z, z * 1.12)
    g.c.drawPath(p, g.paint('#2a241c'))
    g.c.restore()
    g.line([(-420, -17), (420, -17)], 6, '#2a241c')
    g.line([(-410, -186), (410, -186)], 8, '#2a241c')
    for col in range(4):
        for r in range(9):
            dash_text(g, -404 + 207 * col, -372 + 25 * r, 184, 23, '#4a4336', .50, f'cột{col}{r}', 5)
    g.c.restore()
    for i, (cx, cy, r, d) in enumerate(((-330, -560, 74, .0), (60, -640, 60, .15), (345, -520, 82, .3))):      # mặt trời, mây giấy thả dây
        up = spring(t - o - .3 - d, .6, 6, 8)
        if up <= 0:
            continue
        cy = lerp(-960, cy, up)
        cx += 9 * math.sin(t * 1.3 + i * 2)
        g.line([(cx, cy - r), (cx, -1000)], 3, '#e9dfc6', .75)
        if i:
            _giay_bao(g, smooth_path([(cx - r * 1.5, cy + r * .4), (cx - r * 1.45, cy - r * .1), (cx - r * .8, cy - r * .25), (cx - r * .3, cy - r * .8), (cx + r * .5, cy - r * .6), (cx + r * .8, cy - r * .1), (cx + r * 1.5, cy), (cx + r * 1.4, cy + r * .45)], True), f'mây{i}', 17, '#fbf5e2', 9, 1., .4)
        else:
            rays = [(cx + (r * (1.35 if j % 2 else .98)) * math.cos(j * TAU / 24 + .1 * math.sin(t)), cy + (r * (1.35 if j % 2 else .98)) * math.sin(j * TAU / 24 + .1 * math.sin(t))) for j in range(24)]
            _giay_bao(g, line_path(rays), 'nắng', 17, '#f0c26a', 9, 1., .4)
    for i in range(4):                          # sóng giấy bốn lớp dựng đứng từ trang báo
        up = ease((t - bay + .5 - .12 * i) / .6)
        if up > 0:
            x = 26 * math.sin(t * 1.5 + i * 1.7)
            top, half = -244 + 34 * i + 60 * (1 - up), 340 + 26 * i
            base = -196 + 25 * i                # lớp trước cùng dừng trên dòng tít, dấu chữ không bị che
            pts = [(-half, base)] + [(-half + half / 7 * j + (x if 0 < j < 14 else 0), min(base, top - (24 if j % 2 else -12))) for j in range(15)] + [(half, base)]
            _giay_bao(g, line_path(pts), f'sóng{i}', 18, mix(giay, '#6f9aa4', .45 + .15 * i), 8, .8, .4)
    e = t - bay
    if e > 0:                                   # máy bay giấy: bật ra, lượn xuống, nảy trên bánh cao su rồi lăn đi
        land = cham - bay
        if e < land:
            s = e / land
            x, y = lerp(360, -150, ease(s)), lerp(-330, -206, s * s) - 190 * math.sin(math.pi * s)
            rot = -10 * math.cos(math.pi * s)
        else:
            f = e - land
            x = -150 + 30 * math.sin(f * 1.1)
            y = -206 - 74 * abs(math.sin(f * 4.4)) * math.exp(-f * 1.0)
            rot = 5 * math.sin(f * 8.8) * math.exp(-f * .9)
        pop = spring(e, .4, 9, 12)
        with g.at(x, y, rot=rot, scale=1.3 * pop):
            body = smooth_path([(-190, -6), (-168, -42), (-90, -58), (60, -52), (176, -34), (206, -20), (176, -2), (40, 24), (-120, 26), (-176, 16)], True)
            _giay_bao(g, line_path([(150, -34), (206, -118), (236, -116), (214, -22)]), 'đuôi', 18, '#fbf5e2', 9, 1., .4)
            _giay_bao(g, body, 'thân', 19, '#fbf5e2', 9, 1., .4)
            _giay_bao(g, line_path([(-60, -12), (54, -8), (132, 92), (84, 96)]), 'cánh', 18, '#fffaf0', 9, 1., .4)
            for j in range(4):
                g.ellipse(-120 + 52 * j, -26, 13, 13, '#6f8f92', width=3, shade_k=0)
            spin = t * 26
            for s in (-1, 1):
                w = 78 * abs(math.cos(spin)) + 7
                g.c.drawOval(skia.Rect.MakeLTRB(-206, -10 - w if s < 0 else -10, -194, -10 if s < 0 else -10 + w), g.paint('#5a5142'))
            for bx in (-96, 74):                # bánh mủ cao su, tròn vo và nảy
                sq = 1 - .22 * math.exp(-abs(y + 206) / 10) * (e > land) * math.exp(-(e - land) * .8)
                g.line([(bx, 20), (bx, 46)], 9, '#4a4336')
                g.ellipse(bx, 66 + 34 * (1 - sq), 38 / sq, 38 * sq, mu, width=3)
                g.ellipse(bx - 10, 54 + 30 * (1 - sq), 9, 6, '#7b746d', outline=False, shade_k=0)
        f = e - land
        if 0 < f < .8:
            for j in range(9):
                a = -math.pi * (j + .5) / 9
                r0, r1 = 60 + 210 * f, 100 + 260 * f
                g.line([(x + r0 * math.cos(a), -52 + r0 * .5 * math.sin(a)), (x + r1 * math.cos(a), -52 + r1 * .5 * math.sin(a))], 6, '#fffdf4', 1 - f / .8)
    e = t - nhay
    if e > 0:                                   # chuỗi hình nhân giấy nắm tay nhau nhảy
        n = 5
        for i in range(n):
            up = spring(e - .13 * i, .5, 8, 11)
            if up <= 0:
                continue
            hop = 38 * abs(math.sin(t * 5 + i * .7)) * min(1, e)
            x, y = 92 + 80 * i, -120 - hop
            s = 205 * up
            arm = .42 + .10 * math.sin(t * 5 + i * .7)
            m = line_path([(x - .10 * s, y), (x - .17 * s, y - .02 * s), (x - .10 * s, y - .46 * s), (x - .26 * s, y - (.46 + arm) * s), (x - .19 * s, y - (.50 + arm) * s), (x - .06 * s, y - .72 * s), (x + .06 * s, y - .72 * s), (x + .19 * s, y - (.50 + arm) * s), (x + .26 * s, y - (.46 + arm) * s), (x + .10 * s, y - .46 * s), (x + .17 * s, y - .02 * s), (x + .10 * s, y), (x, y - .34 * s)])
            _giay_bao(g, m, f'người{i}', 16, ('#f0c987', '#fbf5e2')[i % 2], 7, 1., .25)
            head = skia.Path()
            head.addCircle(x, y - .86 * s, .13 * s)
            _giay_bao(g, head, f'đầu{i}', 13, ('#f0c987', '#fbf5e2')[i % 2], 7, 1., .25)


# ================================================================ làng, kính, tàu, sổ
@asset('HC-VFX-062', 'Đèn làng bật lần lượt nhìn từ núi xa', era='WW3', basis='làng núi hư cấu tắt đèn nhiều đêm, hết nguy thì từng nhà thắp lại', tags=('anh_sang',), at=(0, 0), z=-20, dur=8., bg='HC-BG-990', look='ww3_mat_dien')
def village_lights(g, dur=8., n=46, dau=(690, 700), tu=.6, xong=6.6, c='#ffc562', dat='#141a26'):
    """Gốc góc trên trái cảnh toàn, vẽ sau người đứng nhìn. dau: nhà thắp đầu tiên; đèn lan ra theo khoảng cách từ tu tới xong giây."""
    t = g.t
    x0, x1 = -420, W + 420
    g.path(smooth_path([(x0, 520), (-200, 380), (90, 470), (420, 250), (700, 400), (1010, 210), (1330, 390), (1660, 270), (1980, 430), (x1, 330), (x1, 700), (x0, 700)], True), mix(dat, '#3a4a66', .55), outline=False, shade_k=0)
    g.path(smooth_path([(x0, 640), (0, 560), (420, 640), (900, 560), (1400, 650), (1900, 560), (x1, 600), (x1, 1400), (x0, 1400)], True), mix(dat, '#2a3850', .5), outline=False, shade_k=0)
    q = rand('nhà núi', n, 5)
    houses = []
    for i, (a, b, d, e, f) in enumerate(q):     # nhà xếp bậc trên hai sườn quanh lòng thung
        row = i % 5
        y = 610 + 66 * row + 26 * b
        x = 300 + 1640 * ((i // 5 + .5 * (row % 2) + .55 * a) / (n / 5))
        houses.append((y, x, .55 + .17 * row, d, e, f))
    houses.sort()
    dist = [math.hypot(x - dau[0], (y - dau[1]) * 1.7) for y, x, *_ in houses]
    far = max(dist)
    lit = []
    for (y, x, s, d, e, f), r in zip(houses, dist):
        on = tu + (xong - tu) * (r / far) ** .8 + .5 * (e - .5)
        k = clamp(after(t, on, .22) * (.92 + .08 * wob(t, d * 9, 7.)))
        w, h = (92 + 30 * d) * s, 54 * s
        g.poly([(x - w * .66, y - h), (x, y - h - 50 * s), (x + w * .66, y - h)], shade(dat, .10 + .12 * k), outline=False, shade_k=0)
        g.rect(x - w / 2, y - h, w, h, shade(dat, -.15 + .30 * k), outline=False, shade_k=0)
        if k > .01:
            lit.append((x, y, s, k, f, w, h, t - on))
    with veil(g, 100, 420, 2000, 620, .2, mode='Screen') as p:
        for x, y, s, k, f, w, h, age in lit:
            p.glow(x, y - h * .5, (105 + 150 * math.exp(-max(0, age) * 3)) * s, c, .55 * k)
    for x, y, s, k, f, w, h, age in lit:
        m = 2 if f > .4 else 1
        for j in range(m):
            wx = x + (j - (m - 1) / 2) * w * .42
            g.rect(wx - 11 * s, y - h * .76, 22 * s, 27 * s, mix('#5a3c1c', '#fff0bd', k), outline=False, shade_k=0)
        g.beam([(x - w * .3, y), (x + w * .3, y), (x + w * .55, y + 30 * s), (x - w * .55, y + 30 * s)], c, .34 * k, 7)
    if t > xong:                                # đủ cả làng: đèn thở cùng một nhịp
        g.glow(1100, 740, 900, c, .26 * after(t, xong, 1.) * (.8 + .2 * math.sin(t * 2.4)), sy=.34)


@asset('HC-VFX-063', 'Vệt mưa trên kính chuyển thành vệt sáng trên màn', era='WW3', basis='trạm trực giả tưởng: thứ trên màn chỉ là nhầm lẫn; nối cửa sổ mưa ở phòng điều trần với màn hình đêm ấy', tags=('khong_khi', 'do_hoa'), at=(1300, 500), dur=8., look='ww1_van_phong')
def rain_to_trace(g, dur=8., w=900, h=640, doi=(2.8, 4.4), mua='#d6e6ee', man='#7dffb0', n=26):
    """Gốc giữa ô kính. doi: (bắt đầu, xong) giây kính cửa sổ hóa thành màn hình; mỗi vệt nước duỗi thẳng thành một đường sáng."""
    t = g.t
    k = ease((t - doi[0]) / (doi[1] - doi[0]))
    r = lerp(4, 70, k)
    box = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), r, r)
    out = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 - 34, -h / 2 - 34, w + 68, h + 68), r + 14, r + 14)
    g.path(skia.Path().addRRect(out), mix('#e7dfd0', '#3a4048', k), width=5)
    inside = skia.Path().addRRect(box)
    g.c.drawPath(inside, skia.Paint(AntiAlias=True, Shader=linear((0, -h / 2), (0, h / 2), [(mix('#8ea3ad', '#06170f', k), 1), (mix('#c3cfd0', '#0c2a1b', k), 1)])))
    with g.clip(inside):
        if k < 1:                               # ngoài kính: vườn nhòe
            for i, (a, b, d) in enumerate(rand('ngoài kính', 9, 3)):
                sprite(g, puff('vườn', '#5f7a6c', '#a9bdb4', 96, .5), (a - .5) * w * 1.1, h * (.18 + .3 * b), 120 + 90 * d, .75 * (1 - k))
        if k > 0:                               # lưới màn
            for i in range(1, 9):
                g.line([(-w / 2 + w * i / 9, -h / 2), (-w / 2 + w * i / 9, h / 2)], 2, man, .22 * k)
            for i in range(1, 6):
                g.line([(-w / 2, -h / 2 + h * i / 6), (w / 2, -h / 2 + h * i / 6)], 2, man, .22 * k)
        q = rand('vệt kính', n, 6)
        for i, (a, b, d, e, f, s) in enumerate(q):
            x0 = (a - .5) * w * 1.02
            speed = .13 + .22 * d
            head = ((t * speed * (1 + .5 * math.sin(t * 2 + e * 9) * .2) + b) % 1.25) * 1.15 - .08
            keep = i % 7 == 0                   # chỉ vài vệt thành đường trên màn, phần còn lại tắt
            m = 15
            pts = []
            for j in range(m):
                v = max(0., head - .42 * (1 - j / (m - 1)))
                wx = x0 + 17 * math.sin(v * 17 + e * 20) + 9 * math.sin(v * 41 + f * 9)
                wy = -h / 2 + h * v
                u = j / (m - 1)
                g0 = clamp((t - doi[1] + .7) / 3.2 - .07 * (i // 7))
                tx = lerp(-w * .52, w * (.05 + .085 * (i // 7)), u * g0)
                ty = h * (.40 - .10 * (i // 7)) - h * (.50 + .05 * (i // 7)) * math.sin(1.45 * u * g0)
                pts.append((lerp(wx, tx, k), lerp(wy, ty, k)) if keep else (wx, wy))
            al = 1. if keep else (1 - k) ** 2
            if al > .02:
                p = smooth_path(pts)
                g.c.drawPath(p, g.stroke_paint(mix('#48606c', man, k), lerp(11, 20, k), .42 * al, 1 + 8 * k))
                g.c.drawPath(p, g.stroke_paint(mix(mua, '#eafff2', k), lerp(6, 5, k), .92 * al))
                hx, hy = pts[-1]
                if k < 1:
                    rr = (10 + 9 * s) * (1 - .4 * k)
                    g.ellipse(hx, hy, rr * .8, rr * 1.15, mix('#9fb6c0', man, k), outline=False, shade_k=0, alpha=.95 * al)
                    g.ellipse(hx - rr * .22, hy + rr * .30, rr * .30, rr * .34, '#ffffff', outline=False, shade_k=0, alpha=al)
                if k > .5 and keep:
                    g.glow(hx, hy, 46, man, .9 * (k - .5) * 2)
                    g.ellipse(hx, hy, 8, 8, '#f2fff6', outline=False, shade_k=0)
        if k < 1:                               # hạt đọng
            z = rand('hạt kính', 130, 4)
            motes(g, (z[:, 0] - .5) * w, (z[:, 1] - .5) * h, 2 + 5 * z[:, 2], .75 * (1 - k), '#eef6f8', levels=1)
        if k > .3:                              # vạch quét
            sy = -h / 2 + (t * 260) % (h + 160) - 80
            g.c.drawRect(skia.Rect.MakeLTRB(-w / 2, sy - 80, w / 2, sy), skia.Paint(Shader=linear((0, sy - 80), (0, sy), [(man, 0), (man, .22 * k)])))
        g.beam([(-w * .36, -h / 2), (-w * .18, -h / 2), (-w * .40, h / 2), (-w * .58, h / 2)], '#ffffff', .16, 8)
    if k < 1:                                   # đố cửa
        g.rect(-9, -h / 2, 18, h, '#e7dfd0', width=3, shade_k=0, alpha=1 - k)
        g.rect(-w / 2, -9, w, 18, '#e7dfd0', width=3, shade_k=0, alpha=1 - k)


@asset('HC-VFX-064', 'Phong cảnh trôi nhiều lớp theo vận tốc tàu', era='WW3', basis='nhìn qua cửa sổ toa tàu: lớp gần chạy nhanh, lớp xa gần như đứng; phong cảnh hư cấu', tags=('khong_khi',), at=(0, 0), z=-20, dur=8., look='ww3_ga_dem')
def train_view(g, dur=8., v0=0., v1=900., tang=5., cua=((520, 250, 560, 400), (1150, 250, 560, 400)), troi=('#33456b', '#e0906a'), chieu=1):
    """Gốc góc trên trái cảnh toàn. v0→v1: vận tốc tàu (px/giây ở lớp cột điện) đạt sau `tang` giây. cua: (x, y, rộng, cao) từng ô cửa của toa."""
    t = g.t
    u = min(t, tang)
    run = v0 * t + (v1 - v0) * (u * u * u / tang ** 2 - u ** 4 / (2 * tang ** 3)) + (v1 - v0) * max(0, t - tang)       # tích phân của ease
    speed = lerp(v0, v1, ease(t / tang))
    shake = min(1, speed / 700)
    jolt = 2.2 * shake * math.sin(t * 21) * (math.sin(t * 3.1) > .3)
    clip = skia.Path()
    for x, y, w, h in cua:
        clip.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y + jolt, w, h), 34, 34))
    x0, x1 = min(c[0] for c in cua), max(c[0] + c[2] for c in cua)
    y0, y1 = min(c[1] for c in cua), max(c[1] + c[3] for c in cua)
    hz = lerp(y0, y1, .62)
    with g.clip(clip):
        g.c.drawRect(skia.Rect.MakeLTRB(x0, y0 - 5, x1, y1 + 5), skia.Paint(Shader=linear((0, y0), (0, hz), [(troi[0], 1), (troi[1], 1)])))
        sx = (x0 + x1) / 2 + 210
        g.glow(sx, hz - 26, 260, '#ffd9a0', .8)
        g.ellipse(sx, hz - 26, 40, 40, '#fff0c9', outline=False, shade_k=0)

        def lop(par, c, yy, amp, key, dx=36):
            off = run * par * chieu
            pts = [(x0 - 50, y1 + 20)]
            for x in np.arange(x0 - 50, x1 + dx + 50, dx):
                s = x + off
                pts.append((float(x), yy - amp * (.5 + .5 * math.sin(s * .0061 + key) * math.cos(s * .0023 + key * 2)) - amp * .25 * math.sin(s * .019 + key * 3)))
            g.c.drawPath(line_path(pts + [(x1 + 90, y1 + 20)]), g.paint(c))
            return off
        lop(.018, mix(troi[0], '#6b5f7c', .7), hz, 150, 1.)
        lop(.05, '#4d4a66', hz + 14, 84, 2.4)
        off = lop(.14, '#37405a', hz + 40, 40, 4.1)

        def vat(par, gap, draw, key):           # vật rải đều dọc đường, mỗi vị trí một hình cố định
            off = run * par * chieu
            for i in range(int((x0 + off) // gap) - 1, int((x1 + off) // gap) + 2):
                draw(i * gap - off + gap * .6 * float(rand(f'{key}{i % 40}', 1, 1)[0, 0]), rand(f'{key}h{i % 40}', 1, 4)[0])

        def nha(x, q):
            s = .8 + .5 * q[0]
            y = hz + 62
            g.poly([(x - 44 * s, y - 40 * s), (x, y - 72 * s), (x + 44 * s, y - 40 * s)], '#222a3e', outline=False, shade_k=0)
            g.rect(x - 36 * s, y - 40 * s, 72 * s, 50 * s, '#2a3349', outline=False, shade_k=0)
            if q[1] > .35:
                g.rect(x - 9, y - 30 * s, 18, 17, '#ffd079', outline=False, shade_k=0)
        vat(.15, 260, nha, 'nhà')
        g.c.drawRect(skia.Rect.MakeLTRB(x0, hz + 60, x1, y1 + 10), g.paint('#232c33'))

        def cay(x, q):
            s = 1. + .7 * q[0]
            y = hz + 96
            g.line([(x, y), (x, y - 70 * s)], 9, '#141a20')
            for a, b, r in ((0, -96, 40), (-24, -72, 30), (26, -74, 32)):
                g.ellipse(x + a * s, y + b * s, r * s, r * s * .9, '#18222a', outline=False, shade_k=0)
        vat(.34, 190, cay, 'cây')
        g.c.drawRect(skia.Rect.MakeLTRB(x0, hz + 92, x1, y1 + 10), g.paint('#161d22'))
        blur = min(60., speed * .045)

        def cot(x, q):                          # cột điện: càng nhanh càng nhòe ngang
            for j in range(3 if blur > 8 else 1):
                d = (j - 1) * blur * .4 if blur > 8 else 0
                a = .5 if blur > 8 else 1.
                g.line([(x + d, y1 + 30), (x + d, y0 + 46)], 15, '#0a0d10', a)
                g.line([(x + d - 46, y0 + 78), (x + d + 46, y0 + 78)], 9, '#0a0d10', a)
        gap = 620
        off = run * chieu
        i0 = int((x0 + off) // gap) - 1
        for d in (0, 1):
            pts = []
            for i in range(i0, i0 + 5):
                for f in (0, .25, .5, .75):
                    pts.append(((i + f) * gap - off, y0 + 78 + 26 * d + 70 * (4 * f * (1 - f))))
            g.c.drawPath(line_path(pts, False), g.stroke_paint('#0a0d10', 3.5, .85))
        for i in range(i0, i0 + 5):
            cot(i * gap - off, None)
        q = rand('bụi cỏ tàu', 34, 4)           # cỏ sát đường: thành vệt
        x = x0 + (q[:, 0] * (x1 - x0 + 500) - run * 1.9 * chieu * (.9 + .2 * q[:, 1])) % (x1 - x0 + 500) - 250
        strokes(g, x - 12 - blur * 2.6, y1 - 34 * q[:, 2], x + 12, y1 - 34 * q[:, 2], 12, .8, '#39483a')
        for x, y, w, h in cua:                  # phản chiếu trên kính
            g.beam([(x + w * .10, y), (x + w * .26, y), (x + w * .06, y + h), (x - w * .10, y + h)], '#ffffff', .15, 6)
    for x, y, w, h in cua:
        p = skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y + jolt, w, h), 34, 34))
        g.c.drawPath(p, g.stroke_paint('#23262b', 30))
        g.c.drawPath(p, g.stroke_paint('#8d9299', 16))
        g.line([(x + 30, y + h + 28 + jolt), (x + w - 30, y + h + 28 + jolt)], 12, '#23262b')


# ---------------------------------------------------------------- lời hứa thành đôi giày
GIAY = [(-.52, .20), (-.50, -.06), (-.44, -.44), (-.30, -.50), (-.10, -.44), (-.06, -.24), (.14, -.12), (.40, -.06), (.54, .06), (.54, .20)]      # chiếc giày nhìn nghiêng


@lru_cache(maxsize=4)
def _diem_giay(n):
    m = skia.PathMeasure(smooth_path(GIAY, True), False)
    L, out = m.getLength(), []
    for i in range(n):
        p = m.getPosTan(L * i / n)[0]
        out.append((p.x(), p.y()) if hasattr(p, 'x') else tuple(p))
    return np.array(out)


@asset('HC-VFX-065', 'Chữ trong sổ hóa thành hình việc đã hứa', era='WW3', basis='cuốn sổ hứa ở thị trấn cảng hư cấu; mỗi dòng nợ là một việc sẽ làm', tags=('chu', 'do_hoa'), at=(1330, 900), z=-20, dur=9., look='ww3_ga_dem')
def promise_shoes(g, dur=9., loi=('Một đôi giày,', 'cho đứa nào đi học', 'mà chân ướt.'), w=940, h=640, viet=(.3, 2.6), hoa=(3.4, 5.0), ink='#22305c'):
    """Gốc ở giữa gáy sổ, mép dưới. viet: giây viết xong lời hứa. hoa: giây chữ rời dòng tụ thành đôi giày; sau đó giày tự bước qua gáy sang trang bên."""
    t = g.t
    for s in (-1, 1):                           # sổ mở dựng đứng, hai trang
        page = smooth_path([(0, -h + 26), (s * w * .16, -h - 6), (s * w * .5, -h + 8)])
        page.lineTo(s * w * .5, -10)
        page.quadTo(s * w * .20, -34, 0, 0)
        page.close()
        g.c.save()
        g.c.translate(8, 14)
        g.c.drawPath(page, g.paint('#0c0a08', .40, 12))
        g.c.restore()
        g.path(page, '#f2e7c9', width=5, shade_k=.05)
        with g.clip(page):
            for i in range(1, 9):
                y = -h + 20 + (h - 40) * i / 9
                g.curve([(0, y + 16), (s * w * .16, y - 8), (s * w * .5, y)], 2.4, '#8aa3b8', .6)
            g.c.drawRect(skia.Rect.MakeLTRB(-70, -h - 10, 70, 6), skia.Paint(Shader=linear((-70, 0), (70, 0), [('#6b5530', 0), ('#6b5530', .5), ('#6b5530', 0)])))
    k = clamp((t - viet[0]) / (viet[1] - viet[0]))
    go = ease((t - hoa[0]) / (hoa[1] - hoa[0]))
    lines, size = [], 74
    for i, s in enumerate(loi):
        p, tw = chu(s, size, 'Italic', 'left')
        lines.append((p, min(1., (w * .5 - 84) / tw), -w * .5 + 42, -h + 20 + (h - 40) * (2 + i) / 9 - 8))
    if go < 1:
        for i, (p, z, x, y) in enumerate(lines):
            part = clamp(k * len(loi) - i)
            if part <= 0:
                continue
            g.c.save()
            g.c.translate(x, y)
            g.c.scale(z, z)
            g.c.clipRect(skia.Rect.MakeLTRB(-10, -size, 10 + 560 * part, size * .5))
            g.c.drawPath(p, g.paint(ink, 1 - ease(go * 3)))
            g.c.restore()
    e = max(0., t - hoa[1])
    walk = ease(e / 3.6) * w * .60
    sz = 175
    ph = walk / 95 * math.pi
    base = -150
    feet = []
    for s in (0, 1):                            # hai chiếc giày nhấc lên đặt xuống xen kẽ
        lift = max(0., math.sin(ph + math.pi * s)) * (0 < e < 3.6)
        feet.append((-w * .30 + 92 * s + walk + 26 * math.sin(ph + math.pi * s + .8) * (0 < e < 3.6), base - 26 * s - 58 * lift, -16 * lift))
    if 0 < go < 1.01 and e <= 0:                # chấm mực bay từ dòng chữ thành viền giày
        n = 150
        P = _diem_giay(n)
        for s in (0, 1):
            q = rand(f'mực giày{s}', n, 5)
            li = (q[:, 0] * len(loi)).astype(int)
            sx = np.array([lines[i][2] for i in li]) + q[:, 1] * (w * .5 - 90)
            sy = np.array([lines[i][3] for i in li]) - 24 * q[:, 2]
            f = np.clip(go * 1.5 - .5 * q[:, 3], 0, 1)
            f = f * f * (3 - 2 * f)
            tx, ty = feet[s][0] + P[:, 0] * sz, feet[s][1] + P[:, 1] * sz
            arc = np.sin(np.pi * f)
            motes(g, sx + (tx - sx) * f + arc * 90 * (q[:, 4] - .5), sy + (ty - sy) * f - arc * 120 * q[:, 4], 5.5 - 1.6 * arc, 1., ink, levels=1)
    fill = ease((go - .75) / .25)
    if fill > 0:
        for s in (1, 0):
            x, y, r = feet[s]
            if e > 0:
                g.ellipse(x + 6, base + .23 * sz - 26 * s, 84, 9, '#3b2f1a', outline=False, shade_k=0, alpha=.28)
            with g.at(x, y, rot=r, scale=sz):
                p = smooth_path(GIAY, True)
                g.path(p, '#b5663a', width=.034, shade_k=.16, alpha=fill)
                g.c.drawPath(p, g.stroke_paint(ink, .036, fill))
                g.c.drawPath(line_path([(-.53, .15), (.55, .15), (.55, .24), (-.53, .24)]), g.paint(shade(ink, -.3), fill))
                for j in range(3):
                    a = -.30 + .11 * j
                    g.line([(-.20 + .12 * j, a), (-.02 + .12 * j, a + .10)], .030, '#f7ecd0', fill)
                g.curve([(-.06, -.24), (-.02, -.40), (.10, -.36), (-.02, -.26)], .026, '#f7ecd0', fill)
        for i in range(6):                      # dấu giày ướt để lại sau lưng
            fx = -w * .30 + (i + .5) * w * .10
            if walk > (i + 1.) * w * .10:
                g.ellipse(fx, base + .27 * sz - 22 * (i % 2), 32, 8, ink, outline=False, shade_k=0, alpha=.34)


# ================================================================ nắng, trăng, sao
@asset('HC-VFX-066', 'Ô nắng cửa sổ bò trên sàn theo giờ', era='ALL', basis='nắng qua cửa sổ: sáng nằm dài nghiêng một phía, trưa ngắn và trắng, chiều dài sang phía kia rồi leo lên tường', tags=('anh_sang',), at=(0, 0), z=-5, dur=8., look='cq_som_mai')
def sun_patch(g, dur=8., cua=1080., san=SAN, rong=300, o=(2, 3), sang=(0., 1.), sac=('#ffb86b', '#fff6dc', '#ff8a4a'), manh=.72, bui=True):
    """Gốc góc trên trái cảnh toàn. cua: vị trí ngang của cửa sổ (nắng chiếu từ đó xuống sàn). sang: giờ đầu và giờ cuối, 0 sáng sớm, .5 trưa, 1 chiều tà."""
    t = g.t
    u = lerp(*sang, clamp(t / dur))
    lech = (u - .5) * 2                         # −1 sáng, 0 trưa, 1 chiều
    c = mix(sac[0], sac[1], ease(u * 2)) if u < .5 else mix(sac[1], sac[2], ease(u * 2 - 1))
    dai = 120 + 210 * abs(lech) ** 1.4          # sâu theo chiều ra trước
    x0 = cua + 760 * lech - rong / 2
    skew = 330 * lech
    may = 1 - .45 * max(0., wob(t, 1.3, .9))    # mây thoáng qua
    top = san + 16
    tuong = max(0., lech - .55) / .45 * 330 + max(0., -lech - .55) / .45 * 330      # nắng thấp leo lên tường
    nx, ny = o
    for i in range(nx):
        for j in range(ny):
            a0, a1 = (i + .05) / nx, (i + .95) / nx
            b0, b1 = (j + .07) / ny, (j + .93) / ny
            q = [(x0 + rong * a0 + skew * b0 * .9, top + dai * b0), (x0 + rong * a1 + skew * b0 * .9, top + dai * b0), (x0 + rong * a1 + skew * b1 * .9, top + dai * b1), (x0 + rong * a0 + skew * b1 * .9, top + dai * b1)]
            g.beam(q, c, manh * may, 4 + 5 * abs(lech))
            if tuong > 8:
                w0 = x0 - skew * .10
                g.beam([(w0 + rong * a0, san - tuong * b0), (w0 + rong * a1, san - tuong * b0), (w0 + rong * a1 - skew * .12 * b1, san - tuong * b1), (w0 + rong * a0 - skew * .12 * b1, san - tuong * b1)], c, manh * .85 * may, 6)
    g.glow(x0 + rong / 2 + skew * .4, top + dai * .5, 420, c, .34 * may, sy=.5)
    if bui:
        q = rand('bụi nắng sàn', 60, 5)
        f = (q[:, 0] + t * .035 * (1 + q[:, 1])) % 1.
        x = x0 + rong * q[:, 2] + (cua + 260 * -lech - x0 - rong * q[:, 2]) * f * .7 + 16 * wob(t, q[:, 3] * TAU, .8)
        motes(g, x, top + dai * .4 - 520 * f, 2 + 2.8 * q[:, 4], np.sin(np.pi * f) * .85 * may, '#fff3d6', levels=3)


@asset('HC-VFX-067', 'Mây trôi qua trăng, sáng tối đổi trên cảnh', era='ALL', basis='đêm trăng có mây: khi mây che thì cảnh sầm lại, mép mây viền bạc', tags=('khong_khi', 'anh_sang'), screen=True, at=(0, 0), dur=9., bg='HC-BG-990', look='ww1_lan_dem')
def moon_clouds(g, dur=9., trang=(1430, 215, 84), v=92., toi=.40, c='#f6f1da', may='#27304a', n=9):
    """trang: (x, y, bán kính). v: tốc độ mây (px/giây). toi: độ sầm lúc trăng khuất. Mây chỉ ở nửa trên khung, không đè diễn viên."""
    t = g.t
    x0, y0, r = trang
    q = rand('mây trăng', n, 6)
    clouds = []
    for i, (a, b, d, e, f, s) in enumerate(q):
        x = (a * 3000 + i * 3000 / n + t * v * (.7 + .5 * d)) % 3000 - 540
        y = y0 + (b - .5) * 250
        size = 150 + 120 * d
        clouds.append((x, y, size, i))
    hide = 0.
    for x, y, size, i in clouds:
        hide = max(hide, math.exp(-((x - x0) / (size * 1.15)) ** 2 - ((y - y0) / (size * .55)) ** 2))
    lit = 1 - step(np.float32(hide), .25, .85)
    lit = float(lit)
    gw, gh = 96, 54
    x, y = grid(gw, gh)
    d = np.hypot(x - x0, (y - y0) * 1.15) / 1700
    K.cover(g, np.clip(toi * (1 - lit) * (.35 + .85 * d), 0, 1), '#050916')
    K.cover(g, np.clip((.10 + .16 * lit) * np.clip(1.05 - d * 1.1, 0, 1) * step(y, 60, 900) * lit, 0, 1), '#9fb8e6', .85)
    g.glow(x0, y0, 560, '#b9c9ec', .22 + .5 * lit)
    g.ellipse(x0, y0, r, r, c, outline=False, shade_k=0)
    for a, b, k in ((-.28, -.22, .26), (.24, .12, .30), (-.10, .44, .17), (.42, -.32, .12)):
        g.ellipse(x0 + a * r, y0 + b * r, k * r, k * r * .85, '#d8cfae', outline=False, shade_k=0, alpha=.8)
    for x, y, size, i in clouds:                # thân mây tối, mép gần trăng sáng bạc
        near = math.exp(-((x - x0) / (size * 2.2)) ** 2 - ((y - y0) / (size * 1.3)) ** 2)
        for j in range(6):
            a = (j - 2.5) / 2.5
            sx, sy, sr = x + a * size * 1.05, y + 14 * math.sin(j * 2.3 + i), size * (.60 - .22 * a * a)
            if near > .03:
                sprite(g, puff(f'bạc{j % 3}', '#aebfe2', '#f3f1e2', 120, .55), sx, sy - 9, sr * 1.10, .92 * near, sy=.52)
            sprite(g, puff(f'mt{j % 3}', may, mix(may, '#7f8fb5', .55), 120, .55), sx, sy + 7, sr, .97, sy=.50)


@asset('HC-VFX-068', 'Rạng đông dâng quạt nắng sau đường chân trời', era='ALL', basis='tia hoàng hôn, rạng đông tỏa quạt sau dãy đồi; quan sát tự nhiên, không theo hình cờ hiệu nào', tags=('anh_sang',), at=(0, 0), z=-20, dur=8., bg='HC-BG-990', look='cq_som_mai')
def dawn_fan(g, dur=8., x=1180, horizon=640, len_=2.4, r=78, sac=('#ff9b52', '#ffd58a', '#fff4d0'), doi='#5a5566'):
    """Gốc góc trên trái cảnh toàn, vẽ sau diễn viên. x, horizon: chỗ mặt trời ló. len_: giây bắt đầu ló; tia dài ngắn không đều vì mây thấp chắn từng quãng."""
    t = g.t
    k = ease(t / len_)
    up = ease((t - len_ * .7) / (dur - len_ * .7))
    sy = horizon + r * 1.1 - 250 * up
    with veil(g, x - 1500, horizon - 1000, 3000, 1000, .22, mode='Screen') as p:
        p.glow(x, sy, 980, sac[0], .75 * k, sy=.62)
        n = 17
        q = rand('tia đông', n, 4)
        for i, (a, b, d, e) in enumerate(q):
            ang = math.pi * ((i + .5 + .35 * (a - .5)) / n)
            wd = .034 + .040 * b
            ln = (520 + 640 * d) * ease(k * 1.7 - .6 * e) * (1 + .05 * math.sin(t * .9 + i))
            al = (.30 + .35 * e) * (.80 + .20 * math.sin(t * .7 + i * 2.1)) * k
            pts = [(x + 60 * math.cos(ang - wd), sy - 60 * math.sin(ang - wd)), (x + ln * math.cos(ang - wd), sy - ln * math.sin(ang - wd)), (x + ln * math.cos(ang + wd), sy - ln * math.sin(ang + wd)), (x + 60 * math.cos(ang + wd), sy - 60 * math.sin(ang + wd))]
            p.c.drawPath(line_path(pts), skia.Paint(AntiAlias=True, Shader=radial(x, sy, ln, [(sac[1], al), (sac[1], al * .7), (sac[1], 0)], [0, .45, 1])))
    if up > 0:
        g.c.save()
        g.c.clipRect(skia.Rect.MakeLTRB(-420, -300, W + 420, horizon + 6))
        g.glow(x, sy, r * 3.4, sac[1], .9)
        g.ellipse(x, sy, r, r, sac[2], outline=False, shade_k=0)
        for i in range(3):                      # dải mây mỏng cắt ngang mặt trời
            yy = horizon - 210 + 66 * i
            g.c.drawPath(smooth_path([(x - 330 + 70 * i + 10 * t, yy), (x - 60, yy - 8), (x + 240 - 60 * i + 10 * t, yy + 2), (x - 40, yy + 9)], True), g.paint('#ff9f63', .75 * up))
        g.c.restore()
    for j, (dy, amp, c, sp) in enumerate(((0, 66, mix(doi, sac[0], .35), .0052), (62, 46, doi, .0071), (138, 40, shade(doi, -.35), .0043))):
        pts = [(float(xx), horizon + dy - amp * (.5 + .5 * math.sin(xx * sp + j * 2.2)) * (.35 + .65 * min(1, abs(xx - x) / 420))) for xx in range(-420, W + 421, 70)]
        f = smooth_path(pts)
        f.lineTo(W + 420, horizon + dy + 90)
        f.lineTo(-420, horizon + dy + 90)
        f.close()
        g.c.drawPath(f, skia.Paint(AntiAlias=True, Shader=linear((0, horizon + dy - amp), (0, horizon + dy + 90), [(c, 1), (c, 1 if j < 2 else 0)])))
        g.c.drawPath(smooth_path(pts), g.stroke_paint(sac[1], 4 - j, .8 * k * (1 - .3 * j)))        # viền nắng lưng đồi


GAU = [(0, 0), (.62, .10), (1.10, .30), (1.62, .42), (1.72, .92), (2.42, .98), (2.52, .40)]          # bảy sao Bắc Đẩu, cán rồi gáo


@asset('HC-VFX-069', 'Sao hiện từng cái, chòm sao xoay chậm', era='ALL', basis='người đi thuyền, đi sa mạc nhìn sao Bắc Đẩu quay quanh trời bắc; vẽ theo dáng thật, tốc độ xoay cách điệu', tags=('anh_sang',), at=(0, 0), z=-20, dur=9., bg='HC-BG-990', look='ww1_lan_dem')
def star_turn(g, dur=9., cuc=(1130, 190), n=240, xoay=26., bat=2.2, noi=3.6, c='#eaf2ff', day=720):
    """Gốc góc trên trái cảnh toàn. cuc: điểm trời xoay quanh. xoay: độ quay trong cả đoạn. bat: giây chòm sao bắt đầu sáng, noi: giây nối đường. day: dưới mức này sao mờ dần vào chân trời."""
    t = g.t
    a = -math.radians(xoay) * ease(t / dur)
    q = rand('trời sao', n, 5)
    ang, rr = q[:, 0] * TAU + a, 130 + 1150 * q[:, 1] ** .7
    x, y = cuc[0] + rr * np.cos(ang), cuc[1] + rr * np.sin(ang)
    on = np.clip((t + .5 - 3.2 * q[:, 2]) / .35, 0, 1)
    pop = np.exp(-np.clip(t + .5 - 3.2 * q[:, 2] - .2, 0, 9) * 4) * (on > 0)
    al = on * (.55 + .45 * np.sin(t * (1.5 + 3 * q[:, 3]) + q[:, 4] * TAU)) * np.clip((day - y) / 240, 0, 1)
    size = 3. + 6. * q[:, 3] ** 2.5
    for lag in (1, 2):                          # vệt xoay ngắn sau mỗi sao
        b = ang + .016 * lag * ease(t / 3)
        motes(g, cuc[0] + rr * np.cos(b), cuc[1] + rr * np.sin(b), size * (1 - .25 * lag), al * (.45 - .15 * lag), c, levels=4, sizes=3)
    motes(g, x, y, size + 7 * pop, al, c, levels=5, sizes=4)
    big = np.flatnonzero((q[:, 3] > .86) & (al > .2))
    for i in big:                               # sao lớn có bốn tia
        k = size[i] * 3.4 * float(al[i])
        g.line([(x[i] - k, y[i]), (x[i] + k, y[i])], 2, c, .8 * float(al[i]))
        g.line([(x[i], y[i] - k), (x[i], y[i] + k)], 2, c, .8 * float(al[i]))
    P = []
    for u, v in GAU:                            # chòm sao cùng quay, giữ khoảng cách tới cực
        px, py = -250 + 200 * u, 60 + 200 * v * .9
        P.append((cuc[0] + px * math.cos(a) - py * math.sin(a), cuc[1] + px * math.sin(a) + py * math.cos(a)))
    order = [0, 1, 2, 3, 4, 5, 6, 3]
    part, _ = net_dan(line_path([P[i] for i in order], False), ease((t - noi) / 1.8))
    g.c.drawPath(part, g.stroke_paint('#9cc3ff', 4, .75))
    for i, (px, py) in enumerate(P):
        k = spring(t - bat - .2 * i, .4, 8, 12)
        if k > 0:
            g.glow(px, py, 58 * k, '#bcd6ff', .85)
            g.ellipse(px, py, 9.5 * k, 9.5 * k, '#ffffff', outline=False, shade_k=0)
    k = ease((t - noi - 1.6) / .8)
    if k > 0:                                   # từ hai sao miệng gáo kéo tới sao Bắc Cực
        (ax, ay), (bx, by) = P[5], P[6]
        d = math.hypot(cuc[0] - bx, cuc[1] - by)
        for j in range(int(d // 34)):
            if j * 34 < d * k:
                f = j * 34 / d
                g.ellipse(lerp(bx, cuc[0], f), lerp(by, cuc[1], f), 3.4, 3.4, '#ffe2a0', outline=False, shade_k=0)
        z = spring(t - noi - 2.3, .4, 8, 12)
        if z > 0:
            g.glow(*cuc, 90 * z, '#ffe2a0', .9)
            g.ellipse(*cuc, 11 * z, 11 * z, '#fff8e2', outline=False, shade_k=0)


# ================================================================ lửa trong đêm
def _ngon(g, x, y, h, t, ph, sac, a=1., gio=0., w=.40):
    """Một ngọn lửa ba lớp, gốc ở (x, y)."""
    s = math.sin(t * 9 + ph) * .10 + math.sin(t * 15.7 + ph * 2) * .05
    hh = h * (.92 + .12 * math.sin(t * 11 + ph * 1.3))
    for z, c in zip((1., .66, .34), sac):
        top = (x + (s + gio) * hh * 1.1, y - hh * z)
        r = h * w * z
        g.path(smooth_path([(x - r * .55, y + h * .05), (x - r * .92, y - hh * z * .30), (x - r * .32 + (s + gio) * hh * .45, y - hh * z * .66), top, (x + r * .46 + (s + gio) * hh * .5, y - hh * z * .60), (x + r * .90, y - hh * z * .26), (x + r * .50, y + h * .05)], True), c, outline=False, shade_k=0, alpha=a)


@asset('HC-VFX-070', 'Đốm lửa xanh lập lòe đi trên ruộng', era='MED', basis='lân tinh, đèn hồ ly trong chuyện dân gian Nhật và Việt; chuyện kể, không khẳng định hiện tượng', tags=('lua',), at=(0, 0), z=-20, dur=8., bg='HC-BG-990', look='ww1_lan_dem')
def fox_fires(g, dur=8., n=7, y=800, x=(420, 1850), toc=95., sac=('#1c7fa6', '#58d8e6', '#ecffff'), ruong=True):
    """Gốc góc trên trái cảnh toàn. Từng đốm tắt chỗ này, sáng chỗ kia, cả hàng cứ thế đi ngang; nước ruộng soi bóng."""
    t = g.t
    if ruong:                                   # mép ruộng nước và gốc rạ
        g.c.drawRect(skia.Rect.MakeLTRB(-420, y - 26, W + 420, H + 300), skia.Paint(Shader=linear((0, y - 26), (0, y + 300), [('#0a1a24', 0), ('#0a1a24', .45), ('#050c14', .6)])))
    span = x[1] - x[0]
    for i in range(n):
        a, b, d, e = rand(f'ma trơi{i}', 1, 4)[0]
        per = 1.9 + .8 * b
        ph = (t / per + a) % 1.
        turn = math.floor(t / per + a)
        r1 = rand(f'chỗ{i}{turn % 17}', 1, 3)[0]
        z = .55 + .85 * (i % 3) / 2
        run = (span * (i + .8 * r1[0]) / n + toc * t) % span
        px = x[0] + run
        py = y - 90 - 40 * (i % 3 == 0) + 60 * (z - .55) - 16 * math.sin(t * 2.2 + i) - 26 * r1[1]
        k = ease(ph / .16) * ease((1 - ph) / .30) * ease(run / 170) * ease((span - run) / 170)      # tắt hẳn ở chỗ quay vòng đầu kia
        if k < .02:
            continue
        h = 150 * z * k
        g.glow(px, py - h * .4, 270 * z * k, sac[1], .62 * k)
        _ngon(g, px, py, h, t, i * 2.1, sac, .95, -.16, .36)
        for j in range(3):                      # mẩu lửa rứt ra bay ngược
            f = (t * 1.3 + j / 3 + a) % 1.
            g.ellipse(px - 60 * f * z, py - h * (.9 + .6 * f), 8 * z * (1 - f), 12 * z * (1 - f), sac[1], outline=False, shade_k=0, alpha=.8 * k)
        for j in range(6):                      # bóng trên nước, vỡ thành vạch
            yy = y + 24 + 24 * j * z
            ln = (46 - 5 * j) * z * (.7 + .3 * math.sin(t * 5 + j + i))
            g.line([(px - ln + 7 * math.sin(t * 3 + j), yy), (px + ln + 7 * math.sin(t * 3 + j), yy)], 6 * z, sac[1], (.65 - .09 * j) * k)
    if ruong:
        q = rand('gốc rạ', 96, 4)
        order = np.argsort(q[:, 1])
        for a, b, d, e in q[order]:
            xx, yy = -420 + (W + 840) * a, y + 6 + 250 * b
            z = .5 + 1.2 * b
            for j in (-1, 0, 1):
                g.line([(xx, yy), (xx + j * 11 * z + 3 * math.sin(t * 1.3 + a * 20), yy - (26 + 18 * d) * z)], 4 * z, '#0b1a1a')


@asset('HC-VFX-071', 'Hàng đuốc truyền lửa nối nhau trong đêm', era='ALL', basis='người làng đứng hàng truyền lửa từ đuốc sang đuốc; không phù hiệu, không phải cuộc tấn công', tags=('lua', 'anh_sang'), at=(0, 0), z=-20, dur=8., bg='HC-BG-990', look='cq_dem_vay')
def torch_chain(g, dur=8., n=9, x=(330, 1880), y=(700, 850), cao=(150, 330), start=.4, each=.72, c='#ffab45', bong='#171019'):
    """Gốc góc trên trái cảnh toàn, vẽ sau diễn viên. Hàng người từ xa (trái, nhỏ) tới gần (phải, to). each: giây mỗi lần châm sang đuốc kế."""
    t = g.t
    ppl = []
    for i in range(n):
        v = i / (n - 1)
        u = v ** 1.25
        ppl.append((lerp(x[0], x[1], .35 * v + .65 * u), lerp(y[0], y[1], u), lerp(cao[0], cao[1], u)))
    lit = [clamp((t - start - i * each) / .4) for i in range(n)]
    for (px, py, h), k in zip(ppl, lit):        # vệt sáng hắt xuống đất
        if k > 0:
            f = 1 + .05 * wob(t, px, 10.)
            g.glow(px + h * .2, py - h * .95, h * 1.75 * f, c, .60 * k)
            g.glow(px, py + 6, h * 1.0, c, .42 * k, sy=.20)
    hats = ('khan', '', 'non', 'bui', 'khan', 'toc', '', 'non', 'bui')
    for i, (px, py, h) in enumerate(ppl):
        k = lit[i]
        give = ease((t - start - i * each - .30) / .3) * (1 - ease((t - start - (i + 1) * each - .45) / .5)) if i < n - 1 else 0.
        take = ease((t - start - (i - 1) * each - .22) / .35) * (1 - ease((t - start - i * each - .45) / .5)) if i else 0.
        lean = 10 * give - 5 * take
        ang = lerp(104, 78, give) if not take else lerp(104, 128, take)
        face = 1
        J = nguoi(g, px, py, h, dict(lean=lean, a1=(ang, 22), a2=(-8, 12), l1=(8, 0), l2=(-9, 0)), bong, 1., face, hats[i % 9], skirt=.9 if i % 3 == 1 else 0., rim=c if k > .3 else None, sway=.8 * math.sin(t * 1.3 + i))
        hx, hy = J['a1'][2]
        rot = 24 * give - 30 * take
        tx, ty = hx + h * .40 * math.sin(math.radians(rot)), hy - h * .40 * math.cos(math.radians(rot))
        g.line([(hx - (tx - hx) * .3, hy - (ty - hy) * .3), (tx, ty)], h * .042, '#5b3a22')
        g.line([(lerp(hx, tx, .82), lerp(hy, ty, .82)), (tx, ty)], h * .085, '#2c1b12')
        if k > 0:
            _ngon(g, tx, ty + h * .02, h * .40 * k, t, i * 1.9, ('#e8551c', '#ffb23c', '#fff0b4'), 1., -.10, .42)
        elif i and lit[i - 1] > 0 and take > .5:
            g.glow(tx, ty, h * .3, '#ffe9a8', .9)
    for i, (a, b, d) in enumerate(rand('tàn đuốc', 40, 3)):
        j = i % n
        if lit[j] >= 1:
            px, py, h = ppl[j]
            f = (t * (.45 + .4 * a) + b) % 1.
            g.ellipse(px + h * .22 - 70 * f + 20 * math.sin(f * 9 + i), py - h * 1.25 - h * .9 * f, 3.2, 3.2, '#ffcf72', outline=False, shade_k=0, alpha=(1 - f) * .95)


# ================================================================ sáng tối đi qua phòng
@asset('HC-VFX-072', 'Đèn xe quét qua tường, bóng cửa sổ chạy', era='ALL', basis='xe chạy ngoài đường ban đêm: ô sáng cửa sổ lướt ngược chiều xe, bóng đồ vật giãn ra', tags=('anh_sang',), at=(0, 0), z=-5, dur=5., look='ww1_lan_dem')
def headlight_sweep(g, dur=5., luot=((.05, 2.05), (1.7, 3.5), (3.3, 4.95)), huong=(1, 1, 1), y=(210, 720), c='#ffe9b4', bong=((780, SAN, 330), (1560, SAN, 250)), o=2):
    """Gốc góc trên trái cảnh toàn. luot: (đầu, cuối) giây từng chuyến xe, huong: 1 sáng chạy sang phải; hai xe liền nhau ngược chiều thì để cách nhau hơn một giây. bong: (x, sàn, cao) vật chắn sáng, bóng của nó quét ngược.
    o: số cánh cửa; giữ 1–2 vì mỗi cánh lướt qua là một lần chớp (đo bằng qa.chop). Song giữa chỉ tối hơn kính một chút."""
    t = g.t
    for (a, b), d in zip(luot, huong):
        if not a < t < b:
            continue
        s = (t - a) / (b - a)
        q = s if d > 0 else 1 - s
        x = lerp(-500, W + 300, q)
        k = math.sin(math.pi * s) ** .5
        zoom = .75 + .7 * abs(q - .5) * 2
        skew = (q - .5) * -360
        w = (250 if o > 2 else 330) * zoom
        g.glow(x + w * 1.2, 480, 820, c, .24 * k)
        for i in range(o):                      # từng cánh cửa, mỗi cánh chia bốn ô kính
            x0, sk = x + i * (w + 60 * zoom), (skew * .02, skew * .98)
            g.beam([(x0 + sk[0], y[0] + 8), (x0 + w * .98 + sk[0], y[0] + 18), (x0 + w * .98 + sk[1], y[1] + 2), (x0 + sk[1], y[1] - 8)], c, .64 * k, 7)
            for u in (0, 1):
                for v in (0, 1):
                    x0 = x + i * (w + 60 * zoom) + u * w * .52
                    y0 = lerp(y[0], y[1], .02 + .50 * v)
                    y1 = lerp(y[0], y[1], .48 + .50 * v)
                    sk0, sk1 = skew * (y0 - y[0]) / (y[1] - y[0]), skew * (y1 - y[0]) / (y[1] - y[0])
                    g.beam([(x0 + sk0, y0), (x0 + w * .46 + sk0, y0 + 10), (x0 + w * .46 + sk1, y1 + 10), (x0 + sk1, y1)], c, .42 * k, 5)
        for bx, by, bh in bong:                 # bóng người đổ lên tường, kéo dài và lướt ngược
            off = (bx - x - w * 1.4) * .42
            near = math.exp(-((bx - x - w * 1.4) / 620) ** 2) * k
            if near > .04:
                with veil(g, bx + off - bh, by - bh * 1.9, bh * 2.2, bh * 1.9, .3, .48 * near) as p:
                    p.c.translate(bx + off, by)
                    p.c.skew(-off / 620, 0)
                    p.c.scale(1.06, 1.42)
                    nguoi(p, 0, 0, bh, 'dung', '#0b0a12')
        g.beam([(x - 200, SAN + 10), (x + 3 * w, SAN + 10), (x + 3 * w + skew + 200, H), (x - 260 + skew, H)], c, .30 * k, 22)


@asset('HC-VFX-073', 'Bóng dầm cầu đánh nhịp', era='ALL', basis='tàu qua cầu sắt: dầm chéo cắt nắng thành nhịp sáng tối đều; bóng, không mô tả công trình cụ thể', tags=('anh_sang',), screen=True, at=(0, 0), dur=6., look='ww2_pho_mua')
def girder_beat(g, dur=6., nhip=1.15, tu=.7, den=5.2, toi=.58, nang='#ffd79a', huong=-1):
    """nhip: số dầm mỗi giây. tu..den: giây tàu lên cầu và ra khỏi cầu. Dầm đứng và thanh chéo tạo thành hàng chữ N chạy ngang khung."""
    t = g.t
    gap = 620.
    run = t * nhip * gap * huong
    x_in = lerp(W + 700, -1500, ease((t - tu + .4) / .9)) if huong < 0 else lerp(-700, W + 1500, ease((t - tu + .4) / .9))
    x_out = lerp(W + 1500, -900, ease((t - den + .2) / .9)) if huong < 0 else lerp(-1500, W + 900, ease((t - den + .2) / .9))
    lo, hi = min(x_in, x_out), max(x_in, x_out)
    if hi - lo < 10:
        return
    i0 = int((-800 - run) // gap)
    with veil(g, 0, 0, W, H, .16) as p:         # bóng tối phủ thẳng, không trộn cả khung nên nhanh
        c = '#0d0c10'
        for i in range(i0, i0 + 7):
            x = i * gap + run
            if not lo - 200 < x < hi + 200:
                continue
            p.beam([(x + 190, 60), (x + 330, 60), (x + 250, H), (x + 60, H)], nang, .34, 26)
            p.c.drawLine(x - 90, -40, x + 60, H + 40, p.stroke_paint(c, 112, toi, 7, 'butt'))
            p.c.drawLine(x + 40, H + 40, x + gap - 70, -40, p.stroke_paint(c, 58, toi * .85, 7, 'butt'))
            for yy in (88, H - 70):              # bản mã tam giác ở hai đầu dầm
                k = -1 if yy < 500 else 1
                xx = x - 90 + 150 * (yy + 40) / (H + 80)
                p.beam([(xx - 150, yy + 24 * k), (xx + 150, yy + 24 * k), (xx + 40, yy - 120 * k), (xx - 40, yy - 120 * k)], c, toi, 6)
        a, b = max(-80, lo), min(W + 80, hi)
        p.beam([(a, -30), (b, -30), (b, 92), (a, 92)], c, toi, 9)
        p.beam([(a, H - 74), (b, H - 74), (b, H + 30), (a, H + 30)], c, toi, 9)


CANH_LA = ((-60, -90, 38, 900, 0), (520, -110, 66, 560, 1), (1010, -120, 104, 520, 2), (1560, -110, 118, 640, 3), (2000, 60, 160, 720, 4), (2010, 520, 186, 520, 5), (-90, 420, 14, 460, 6))      # gốc cành (x, y), hướng (độ), dài, khóa


@asset('HC-VFX-074', 'Bóng lá lốm đốm nắng lay', era='ALL', basis='nắng qua tán lá: bóng cành lá trên nền, đốm nắng tròn giữa các kẽ', tags=('anh_sang',), screen=True, at=(0, 0), dur=7., bg='HC-BG-990', look='cq_ngay_gio')
def leaf_shade(g, dur=7., toi=.44, nang=.55, c='#14200f', sac='#fff3bd', gio=1.):
    """toi: độ đậm bóng lá, nang: độ đậm đốm nắng. gio: sức gió. Cành lá vươn từ mép khung vào, giữa khung thưa cho mặt diễn viên sáng."""
    t = g.t
    gust = .6 + .4 * wob(t, 0, .8)
    for u, v, d, e in rand('đốm nắng', 34, 4):  # đốm nắng tròn, nở ra co lại khi lá lay
        x, y = W * u, H * v
        edge = min(1., math.hypot((u - .48) * 1.5, (v - .55) * 1.3) / .42)
        k = clamp(.5 + .75 * wob(t, e * 20, 1.9 * gio)) * (.35 + .65 * edge)
        r = (26 + 58 * d) * (.8 + .3 * k)
        g.beam([(x + r * math.cos(q * TAU / 14) * 1.15, y + r * math.sin(q * TAU / 14) * .86) for q in range(14)], sac, nang * k, 9)
    with veil(g, 0, 0, W, H, .3, toi) as p:
        for x0, y0, a, ln, i in CANH_LA:
            q = rand(f'cành lá{i}', 40, 4)
            sway = gio * gust * (3.2 * math.sin(t * 1.5 + i * 1.3) + 1.2 * math.sin(t * 3.7 + i))
            pts, ang, x, y = [(x0, y0)], math.radians(a), x0, y0
            m = 9
            for j in range(m):
                ang += math.radians(sway * .55 + (q[j, 0] - .5) * 16)
                x, y = x + ln / m * math.cos(ang), y + ln / m * math.sin(ang)
                pts.append((x, y))
                for s in (-1, 1):
                    for z in (0, 1):
                        w = q[(j * 4 + z * 2 + (s > 0)) % 40]
                        b = ang + s * (.75 + .5 * w[1] + .5 * z) + math.radians(9 * gio * math.sin(t * 4.2 + w[2] * 20))
                        L = (86 + 58 * w[3]) * (1 - .35 * j / m)
                        dx, dy = math.cos(b), math.sin(b)
                        bx, by = x + 12 * dx - z * ln / m * .5 * math.cos(ang), y + 12 * dy - z * ln / m * .5 * math.sin(ang)
                        p.c.drawPath(smooth_path([(bx, by), (bx + L * .4 * dx - L * .24 * dy, by + L * .4 * dy + L * .24 * dx), (bx + L * dx, by + L * dy), (bx + L * .4 * dx + L * .24 * dy, by + L * .4 * dy - L * .24 * dx)], True), p.paint(c, 1., 4))
            p.c.drawPath(smooth_path(pts), p.stroke_paint(c, 15, 1., 4))
    for u, v, d, e in rand('lá rơi bóng', 5, 4):  # vài chiếc lá rơi thật qua khung
        f = (t / (5 + 3 * d) + u) % 1.
        with g.at(W * v + 150 * wob(t, e * 9, 1.2), -60 + 1200 * f, rot=70 * wob(t, u * 9, 2.), sy=.35 + .6 * abs(math.sin(t * 2 + e * 9))):
            g.path(smooth_path([(-30, 0), (-4, -15), (32, 0), (-4, 15)], True), '#9aa84a', width=3, shade_k=.1)


# ---------------------------------------------------------------- hoa băng
@lru_cache(maxsize=4)
def _duong_xi_bang(n):
    """Các nhành băng mọc từ mép kính vào: mảng đoạn thẳng (x0, y0, x1, y1, lúc mọc, cỡ nét)."""
    rng, out = np.random.default_rng(91), []
    for i in range(n):
        side = i % 4
        u = float(rng.random())
        if side == 0:
            u = .36 * u if i % 8 == 0 else 1 - .34 * u          # chừa giữa khung cho diễn viên
            x, y, a = W * u, H + 10., -math.pi / 2
        elif side == 1:
            x, y, a = -10., H * (.25 + .8 * u), 0.
        elif side == 2:
            x, y, a = W + 10., H * (.25 + .8 * u), math.pi
        else:
            x, y, a = W * u, -10., math.pi / 2
        a += (rng.random() - .5) * 1.1
        L = (230 + 270 * rng.random()) * (.62 if side == 3 else 1.) * (1.25 if side == 0 else 1)
        turn = (rng.random() - .5) * .10
        t0 = rng.random() * .32
        m = int(L / 15)
        for j in range(m):
            f = j / m
            x1, y1 = x + 15 * math.cos(a), y + 15 * math.sin(a)
            out.append((x, y, x1, y1, t0 + .62 * f, 2))
            ln = 92 * (1 - f) ** .8 * (.35 + .65 * min(1, f * 6)) + 6
            for s in (-1, 1):                   # lá kim hai bên, đều 60 độ như tinh thể băng
                b = a + s * 1.04
                xx, yy, k = x1, y1, max(2, int(ln / 13))
                for q in range(k):
                    x2, y2 = xx + 13 * math.cos(b), yy + 13 * math.sin(b)
                    tt = t0 + .62 * f + .20 * (q + 1) / k
                    out.append((xx, yy, x2, y2, tt, 1))
                    if q % 2 == 0 and ln > 34:
                        w = 13 * (1 - q / k) + 5
                        for z in (-1, 1):
                            out.append((x2, y2, x2 + w * math.cos(b + z * 1.04), y2 + w * math.sin(b + z * 1.04), tt + .05, 0))
                    xx, yy = x2, y2
            x, y, a = x1, y1, a + turn
    return np.array(out, np.float32)


@asset('HC-VFX-075', 'Hoa băng bám kính', era='ALL', basis='hơi ẩm trong nhà đóng thành hoa băng dương xỉ trên kính một lớp mùa đông', tags=('khong_khi',), screen=True, at=(0, 0), dur=7., look='ww1_binh_minh')
def window_frost(g, dur=7., moc=5.4, n=32, c='#f2fbff', suong='#cfe4f0', tan=None):
    """Băng mọc từ mép kính vào, chừa giữa khung cho diễn viên. moc: giây mọc hết cỡ. tan: giây bắt đầu tan ngược ra (None: giữ nguyên)."""
    t = g.t
    k = 1.15 * clamp(t / moc) ** .75
    if tan:
        k *= 1 - ease((t - tan) / 2.)
    x, y = grid(96, 54)
    d = np.minimum(np.minimum(x, W - x) / 1.1, np.minimum(y * 1.5, (H - y) * .82))
    reach = 30 + 330 * min(1., k)
    n0 = tile('sương kính', 96, 54, 1.5)
    K.cover(g, .50 * min(1., k * 1.4) * step(reach + 90 * (n0 - .5) - d, 0, 170), suong)
    S = _duong_xi_bang(n)
    for lv, (w, a) in enumerate(((2.6, .80), (4.2, .92), (6.4, .98))):
        q = S[(S[:, 5] == lv) & (S[:, 4] < k)]
        if not len(q):
            continue
        fresh = np.clip((k - q[:, 4]) / .05, 0, 1)
        x1, y1 = q[:, 0] + (q[:, 2] - q[:, 0]) * fresh, q[:, 1] + (q[:, 3] - q[:, 1]) * fresh
        arr = np.stack([q[:, 0], q[:, 1], x1, y1], 1)
        p = skia.Path()
        for x0, y0, xb, yb in arr.tolist():
            p.moveTo(x0, y0)
            p.lineTo(xb, yb)
        g.c.drawPath(p, g.stroke_paint(c, w, a))
    z = S[(S[:, 5] == 2) & (S[:, 4] < k)][::5]
    if len(z):                                  # lấp lánh ở gốc nhánh
        i = np.arange(len(z))
        al = np.clip(np.sin(t * 2.2 + i * 2.4), 0, 1) ** 6
        for (px, py), a in zip(z[:, :2].tolist(), al.tolist()):
            if a > .25:
                g.glow(px, py, 30, '#ffffff', a)


# ================================================================ bếp, giấy, nến, hương
@asset('HC-VFX-076', 'Bếp lửa ngọn thấp hắt sáng', era='ALL', basis='bếp ba hòn đá đầu rau đun củi, lửa liu riu; bếp dân gian nhiều nơi', tags=('lua', 'anh_sang'), at=(1300, 905), dur=6., look='cq_dem_vay')
def hearth(g, dur=6., s=1.2, lua=1., c=('#d8431a', '#ff9c2e', '#ffe39a'), sang='#ff9440', da='#5a5148'):
    """Gốc ở giữa bếp, mặt đất. lua: sức lửa 0..1.4 (0 là chỉ còn than). Ánh hắt lên người đứng gần rung theo ngọn."""
    t = g.t
    f = 1 + .10 * wob(t, 0, 8.) + .05 * wob(t, 3, 17.)
    g.glow(0, -60 * s, 620 * s * f, sang, .44 * (.4 + .6 * lua))
    g.glow(0, 8 * s, 470 * s * f, sang, .60 * (.4 + .6 * lua), sy=.22)
    g.ellipse(0, 10 * s, 205 * s, 34 * s, '#2a211c', outline=False, shade_k=0)
    for i, (a, b, d) in enumerate(rand('tro bếp', 34, 3)):
        g.ellipse((a - .5) * 350 * s, (4 + 18 * b) * s, (5 + 9 * d) * s, (3 + 4 * d) * s, '#8b8078' if i % 3 else '#c9bfb4', outline=False, shade_k=0, alpha=.7)

    def hon(x, y, r, k):                        # hòn đá đầu rau, mặt quay vào lửa thì sáng
        p = smooth_path([(x - r, y), (x - r * .92, y - r * .9), (x - r * .25, y - r * 1.32), (x + r * .62, y - r * 1.12), (x + r, y - r * .30), (x + r * .86, y)], True)
        g.path(p, da, width=5 * s, shade_k=.18)
        with g.clip(p):
            g.glow(x - k * r * 1.1, y - r * .4, r * 1.9, sang, .85 * f)
    hon(0, -18 * s, 62 * s, 0.)
    logs = ((-190, -4, 26, -44), (185, -2, -20, -46), (-120, 22, 40, -18))
    for i, (x0, y0, x1, y1) in enumerate(logs):  # củi chụm đầu, đầu cháy đỏ
        pts = [(x0 * s, y0 * s), (x1 * s, y1 * s)]
        g.line(pts, 40 * s, '#1c130e')
        g.line(pts, 31 * s, ('#7a4f2f', '#6a4226', '#875a36')[i])
        ex, ey = lerp(x0, x1, .72) * s, lerp(y0, y1, .72) * s
        g.line([(ex, ey), pts[1]], 31 * s, '#2a1712')
        g.line([(lerp(ex, x1 * s, .35), lerp(ey, y1 * s, .35)), pts[1]], 17 * s, '#ff5a22', .70 + .25 * wob(t, i * 2, 5.))
        g.ellipse(x0 * s, y0 * s, 13 * s, 16 * s, '#c99a68', width=4 * s, shade_k=0)
    q = rand('than', 30, 4)
    for a, b, d, e in q:
        g.ellipse((a - .5) * 170 * s, (-6 + 22 * b) * s, (8 + 9 * d) * s, (6 + 5 * d) * s, mix('#7a1d10', '#ffb04a', clamp(.5 + .5 * wob(t, e * 20, 2.6))), outline=False, shade_k=0)
    if lua > .05:
        for i, (x, h, y) in enumerate(((-62, 92, -34), (58, 104, -36), (-22, 150, -30), (22, 132, -22), (0, 88, -8))):
            _ngon(g, x * s, y * s, h * s * lua * (1 + .16 * wob(t, i * 1.9, 6.)), t, i * 1.7, c, .96, .04 * math.sin(t * 1.4), .44)
    hon(-118 * s, 20 * s, 56 * s, -1.)
    hon(122 * s, 22 * s, 58 * s, 1.)
    for i, (a, b, d) in enumerate(rand('tàn bếp', 16, 3)):
        v = (t * (.35 + .35 * a) + b) % 1.
        g.ellipse((d - .5) * 90 * s + 34 * s * wob(t, i, 2.) * v, -70 * s - 330 * s * v, 3.4 * s, 3.4 * s, '#ffd27a', outline=False, shade_k=0, alpha=(1 - v) * lua)
    for i in range(6):                          # khói bếp
        v = (t * .16 + i / 6) % 1.
        sprite(g, puff('khói bếp', '#6d655f', '#b9afa6', 120, .7), 46 * s * math.sin(v * 5 + i) + 60 * v * s, -150 * s - 470 * s * v, (46 + 120 * v) * s, .42 * math.sin(math.pi * v) ** .8, 40 * v)


@asset('HC-VFX-077', 'Tờ giấy cháy cong từ góc', era='ALL', basis='người dân đốt thư, đốt giấy tờ để giữ kín cho nhau', tags=('lua',), at=(1290, 560), dur=7., look='cq_dem_vay')
def paper_burn(g, dur=7., w=560, h=440, start=.4, end=8.2, goc=(1, 1), c='#efe3c4', ink='#4a3d2c', dong=9):
    """Gốc giữa tờ giấy. goc: góc bắt lửa (1, 1 là dưới phải). Mép cháy có viền than, viền đỏ, rồi lửa thấp liếm theo; tàn bay lên. Muốn cháy hết trong đoạn thì đặt end nhỏ hơn dur."""
    t = g.t
    k = clamp((t - start) / (end - start))
    gw, gh = 224, 176
    y, x = np.mgrid[0:gh, 0:gw].astype(np.float32)
    x, y = (x + .5) / gw, (y + .5) / gh
    cx, cy = .5 + .5 * goc[0], .5 + .5 * goc[1]
    d = np.hypot((x - cx) * w / h, y - cy) / math.hypot(w / h, 1.) + .20 * (tile('cháy', gw, gh, 1.8) - .5) + .035 * (tile('cháy nhỏ', gw, gh, 1.1) - .5)
    f = lerp(-.14, 1.16, k)
    left = step(d - f, 0, .010)                 # phần giấy còn
    char = np.exp(-np.clip(d - f, 0, 9) / .045) * left
    hot = np.exp(-((d - f) / .013) ** 2)
    base = np.asarray(rgb(c), np.float32)[None, None] * (1 - .06 * tile('thớ giấy', gw, gh, 1.2, 3.)[..., None])
    base = base * (1 - np.clip(char * 1.25, 0, .93)[..., None]) + np.array([26, 15, 10], np.float32) * np.clip(char * 1.1, 0, 1)[..., None] * .6
    rgbm = base * (1 - hot[..., None]) + np.array([255, 128, 38], np.float32) * hot[..., None]
    alpha = np.clip(np.maximum(left, hot * .95), 0, 1)
    paper = premul(alpha * (1. if k < 1 else 0.), rgbm)
    curl = 26 * k                                # giấy vênh dần về phía cháy
    warm = .5 + .1 * wob(t, 1, 9.)
    if 0 < k < 1:
        ang = math.atan2(-goc[1] * h, -goc[0] * w)
        rr = f * math.hypot(w, h)
        g.glow(goc[0] * w / 2 + rr * .8 * math.cos(ang), goc[1] * h / 2 + rr * .8 * math.sin(ang), 430, '#ff8c3a', warm)
    m = skia.Matrix()
    with g.at(0, 0, rot=-3 + 1.5 * wob(t, 0, 1.3)):
        g.c.save()
        m.setPolyToPoly([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, -h / 2), skia.Point(w / 2, h / 2), skia.Point(-w / 2, h / 2)],
                        [skia.Point(-w / 2, -h / 2), skia.Point(w / 2 - curl * .4, -h / 2 + curl * .3), skia.Point(w / 2 - curl * 1.7, h / 2 - curl * 1.9), skia.Point(-w / 2 + curl * .3, h / 2 - curl * .4)])
        g.c.concat(m)
        full = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        g.c.drawImageRect(paper, full, LIN, skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(9, 13, 9, 9, skia.Color(0, 0, 0, 120))))
        if k < 1:                               # dòng chữ: bị cháy tới đâu mất tới đó
            g.c.saveLayer(full)
            for i in range(dong):
                yy = -h / 2 + 62 + i * (h - 96) / (dong - 1)
                dash_text(g, -w / 2 + 44, yy, (w - 90) * (1 if i < dong - 1 else .45), 30, ink, .85, f'thư cháy{i}', 7)
            g.c.drawImageRect(premul(np.clip((d - f - .05) / .05, 0, 1), '#ffffff'), full, LIN, skia.Paint(BlendMode=skia.BlendMode.kDstIn))
            g.c.restore()
        if 0 < k < 1:
            ys, xs = np.nonzero((np.abs(d - f) < .006))
            if len(xs):
                pick = rand('chỗ lửa', 13, 3)
                order = np.argsort(xs - ys)
                for i, (a, b, e) in enumerate(pick):
                    j = order[int((i + .2 + .6 * a) / len(pick) * (len(order) - 1))]
                    _ngon(g, (xs[j] / gw - .5) * w, (ys[j] / gh - .5) * h, (44 + 56 * b) * (.8 + .3 * wob(t, i * 2.3, 7.)), t, i * 1.9, ('#e2491b', '#ffab3a', '#fff1b8'), .94, .05, .36)
        g.c.restore()
    for i, (a, b, e, s) in enumerate(rand('tàn giấy', 26, 4)):        # mảnh tàn cong bay lên
        t0 = start + (end - start) * a
        v = (t - t0) / 2.6
        if 0 < v < 1 and k > 0:
            kk = lerp(-.14, 1.16, (t0 - start) / (end - start))
            px = goc[0] * w / 2 - goc[0] * w * kk * (.25 + .75 * b) + 90 * wob(t, i, 1.4) * v
            py = goc[1] * h / 2 - goc[1] * h * kk * (1 - b * .7) - 420 * v
            with g.at(px, py, rot=300 * v + 90 * i, sy=.4 + .6 * abs(math.sin(t * 3 + i))):
                r = 9 + 15 * s
                g.path(smooth_path([(-r, 0), (-r * .3, -r * .6), (r, -r * .15), (r * .5, r * .5), (-r * .4, r * .35)], True), mix('#2a211d', '#ff8a3a', max(0., 1 - v * 3.4)), outline=False, shade_k=0, alpha=1 - ease((v - .6) / .4))


# ================================================================ nước
@asset('HC-VFX-078', 'Mặt nước xô rung từng vòng', era='ALL', basis='người trong nhà biết biến cố ở xa nhờ nước trong xô gợn vòng; không thấy nguồn', tags=('khong_khi',), at=(1290, 900), dur=6., look='ww1_nha_may')
def bucket_rings(g, dur=6., s=1., nhip=(.5, 1.5, 2.5, 3.4, 4.2, 4.9), manh=1., vo='#7f8f98', nuoc='#2f5a6e', sang='#cfeaf2'):
    """Gốc ở đáy xô, mặt đất. nhip: giây từng rung truyền tới; mỗi lần sinh một chùm vòng chạy từ thành vào rồi ra, xô giật nhẹ."""
    t = g.t
    jolt = sum(math.exp(-(t - a) * 7) * math.sin((t - a) * 46) for a in nhip if t >= a) * manh
    with g.at(3 * jolt * s, 0, rot=.5 * jolt, scale=s):
        g.ellipse(0, 4, 250, 26, '#000000', outline=False, shade_k=0, alpha=.35)
        body = skia.Path()
        body.moveTo(-262, -380)
        body.lineTo(-196, -16)
        body.quadTo(0, 34, 196, -16)
        body.lineTo(262, -380)
        body.close()
        g.path(body, vo, width=7, shade_k=.16)
        with g.clip(body):
            for y, k in ((-250, .95), (-110, .80)):
                g.curve([(-262 * k, y), (0, y + 46), (262 * k, y)], 12, shade(vo, -.28))
                g.curve([(-262 * k, y - 9), (0, y + 37), (262 * k, y - 9)], 4, shade(vo, .35))
            g.beam([(-196, -360), (-140, -350), (-116, 10), (-150, 6)], '#ffffff', .30, 9)
        g.ellipse(0, -380, 264, 92, shade(vo, .12), width=7, shade_k=0)
        top = skia.Path().addOval(skia.Rect.MakeLTRB(-242, -380 - 78, 242, -380 + 78))
        g.c.drawPath(top, skia.Paint(AntiAlias=True, Shader=linear((-242, -458), (242, -302), [(shade(nuoc, .25), 1), (nuoc, 1), (shade(nuoc, -.35), 1)])))
        with g.clip(top):
            for a in nhip:                      # vòng: phần sáng và phần tối đi liền nhau
                e = t - a
                if not 0 < e < 2.4:
                    continue
                for j in range(5):
                    r = (e - .13 * j) / .95
                    if r <= 0:
                        continue
                    r = 1 - abs(r % 2 - 1)      # chạy từ thành vào giữa rồi bật ra
                    r = 1 - r
                    al = math.exp(-e * 1.25) * (1 - .13 * j) * manh
                    R = 242 * max(.02, r)
                    g.c.drawOval(skia.Rect.MakeLTRB(-R, -380 - R * .322 + 5, R, -380 + R * .322 + 5), g.stroke_paint(shade(nuoc, -.55), 11, .70 * al))
                    g.c.drawOval(skia.Rect.MakeLTRB(-R, -380 - R * .322, R, -380 + R * .322), g.stroke_paint(sang, 8, .98 * al))
            shimmer = 16 * wob(t, 1, 3.) + 34 * jolt
            for i in range(4):                  # ánh cửa sổ vỡ ra trên mặt nước
                yy = -416 + 17 * i
                ln = 62 + 16 * math.sin(i * 2 + t * 4)
                g.line([(40 - ln + shimmer * math.sin(i * 1.9), yy), (40 + ln + shimmer * math.sin(i * 1.9), yy)], 9, '#ffffff', .60)
        for a in nhip:                          # giọt nảy lên khỏi mặt
            e = t - a
            if 0 < e < .62:
                for j, (u, v, z) in enumerate(rand('giọt xô', 7, 3)):
                    g.ellipse((u - .5) * 330, -392 - (170 + 190 * v) * manh * 4 * (e / .62) * (1 - e / .62) * .55, 8 + 5 * z, 11 + 6 * z, sang, width=2.5, shade_k=0)
        swing = 5 * jolt
        g.c.drawArc(skia.Rect.MakeLTRB(-262, -640 + swing, 262, -120 + swing), 180, 180, False, g.stroke_paint('#23282b', 17))
        g.c.drawArc(skia.Rect.MakeLTRB(-262, -640 + swing, 262, -120 + swing), 180, 180, False, g.stroke_paint('#a8b0b4', 7))
        g.line([(-70, -640 + swing), (70, -640 + swing)], 30, '#7a4d2c')


@asset('HC-VFX-079', 'Nước mái hiên nhỏ thành chuỗi', era='ALL', basis='sau mưa, nước từ mái tranh, mái ngói nhỏ thành hàng xuống rãnh hiên', tags=('khong_khi',), at=(0, 0), z=30, dur=6., bg='HC-BG-990', look='ww2_pho_mua')
def eaves_drip(g, dur=6., mai=250, san=965, n=15, x=(60, 1860), mua=1., c='#dff1fa', mai_c='#6b4a35', kieu='ngoi'):
    """Gốc góc trên trái cảnh toàn. mai: mép mái, san: chỗ nước rơi (trước chân diễn viên). mua: 1 chảy chuỗi dày, .2 nhỏ thưa. kieu: ngoi hoặc tranh."""
    t = g.t
    pitch = (x[1] - x[0]) / n
    H0 = san - mai
    T = .62                                     # thời gian một giọt rơi
    roof = [(-420, mai - 340), (W + 420, mai - 340), (W + 420, mai - 24), (-420, mai - 24)]
    if kieu == 'tranh':
        for i in range(170):
            a, b = rand('rơm mái', 170, 2)[i]
            xx = -420 + (W + 840) * i / 170
            g.line([(xx, mai - 330), (xx + 26 * (a - .5), mai + 22 * b)], 19, mix('#a98a52', '#6f5630', b))
    else:
        g.poly(roof, shade(mai_c, -.25), outline=False, shade_k=0)
        for r in range(4):                      # ngói lớp chồng lớp
            yy = mai - 352 + 84 * r
            for i in range(-4, int((W + 840) / 74)):
                xx = -420 + 74 * i + 37 * (r % 2)
                v = float(rand('ngói', 400, 1)[(i * 7 + r * 31) % 400, 0])
                p = smooth_path([(xx, yy), (xx + 72, yy), (xx + 72, yy + 74), (xx + 36, yy + 100), (xx, yy + 74)], True)
                g.path(p, mix(mai_c, '#96694a', v), width=4, shade_k=.12)
    for i in range(n):
        a, b, d, e = rand('hàng nhỏ', n, 4)[i]
        px = x[0] + pitch * (i + .5) + 26 * (a - .5)
        rate = (4.5 + 5. * b) * mua            # giọt mỗi giây
        thick = 5 + 5 * d
        hang = (t * rate + e) % 1.
        g.path(smooth_path([(px - thick * .8, mai - 10), (px + thick * .8, mai - 10), (px + thick * (.7 + .5 * hang), mai + 4 + 20 * hang), (px, mai + 12 + 28 * hang), (px - thick * (.7 + .5 * hang), mai + 4 + 20 * hang)], True), c, width=2.4, shade_k=.1)
        k0 = int(t * rate + e)
        for j in range(0, int(rate * (T + .5)) + 2):        # chuỗi giọt: càng thấp càng thưa và dài
            born = (k0 - j - e + 1) / rate
            v = t - born
            if v < 0:
                continue
            if v < T:
                yy = mai + 20 + H0 * (v / T) ** 2
                ln = 12 + 78 * (v / T)
                g.line([(px, yy - ln), (px, yy)], thick * .62, c, .75)
                g.ellipse(px, yy, thick * .72, thick * 1.15, '#f6fcff', outline=False, shade_k=0)
            else:
                f = (v - T) / .42               # vương miện nước
                if f < 1:
                    R = 16 + 62 * f
                    g.c.drawOval(skia.Rect.MakeLTRB(px - R, san - R * .26, px + R, san + R * .26), g.stroke_paint(c, 4.5 * (1 - f) + 1, .9 * (1 - f)))
                    for s in (-1.1, -.55, .1, .62, 1.15):
                        hh = 58 * 4 * f * (1 - f) * (1 - .35 * abs(s))
                        g.ellipse(px + s * 34 * (.35 + f), san - hh, 4.6 * (1 - .5 * f), 5.6 * (1 - .5 * f), c, outline=False, shade_k=0, alpha=1 - f * .5)
        g.ellipse(px, san + 5, 40, 9, '#0f1a20', outline=False, shade_k=0, alpha=.32)
    g.c.drawPath(smooth_path([(-420, san + 6), (200, san + 1), (700, san + 9), (1300, san + 2), (1900, san + 8), (W + 420, san + 3), (W + 420, san + 24), (-420, san + 26)], True), g.paint('#a9c6d2', .30))


# ---------------------------------------------------------------- dấu chân
CHAN = [(-.30, .50), (-.36, .20), (-.24, -.06), (-.30, -.30), (-.20, -.50), (.06, -.56), (.28, -.44), (.33, -.16), (.22, .10), (.28, .34), (.16, .54), (-.10, .60)]       # đế bàn chân, gót ở dưới


@asset('HC-VFX-080', 'Dấu chân đầy nước soi trời', era='ALL', basis='người gồng gánh đi qua đường bùn sau mưa; vết chân đọng nước soi trời quang', tags=('khong_khi',), at=(0, 0), z=-4, dur=7., bg='HC-BG-990', look='ww2_pho_mua')
def puddle_steps(g, dur=7., dau=((400, 1012, 1.), (700, 948, .9), (985, 1024, 1.06), (1260, 946, .92), (1530, 1018, 1.04), (1790, 944, .9)), troi=('#6fa8d6', '#e9f4fa'), bun='#4a3b2e', hien=(.0, 1.6), huong=78):
    """Gốc góc trên trái cảnh toàn: mặt đường trước chân diễn viên. dau: (x, y, cỡ) từng vết, trái phải xen kẽ. hien: giây nước dâng đầy vết đầu và vết cuối."""
    t = g.t
    g.c.drawRect(skia.Rect.MakeLTRB(-420, 868, W + 420, H + 300), skia.Paint(Shader=linear((0, 868), (0, 910), [(bun, 0), (bun, 1)])))
    for i, (a, b, d, e) in enumerate(rand('bùn', 70, 4)):
        z = .5 + b
        g.c.drawOval(skia.Rect.MakeXYWH(-420 + 2760 * a, 892 + 220 * b, (60 + 150 * d) * z, (8 + 10 * e) * z), g.paint(shade(bun, .16 if i % 2 else -.24), .55))
    for i, (x, y, z) in enumerate(dau):
        side = 1 if i % 2 else -1
        k = ease((t - lerp(*hien, i / max(1, len(dau) - 1))) / 1.1)
        with g.at(x, y, scale=235 * z, sy=.40 * 235 * z):  # nằm bẹp theo mặt đất
            g.c.save()
            g.c.rotate(huong)
            g.c.scale(side, 1)
            rim = smooth_path([(u * 1.30, v * 1.17) for u, v in CHAN], True)
            g.c.drawPath(rim, g.paint(shade(bun, .22)))
            g.c.drawPath(rim, g.stroke_paint(shade(bun, -.45), .022))
            hole = smooth_path(CHAN, True)
            g.c.drawPath(hole, g.paint(shade(bun, -.55)))
            toes = [(-.20 + .125 * j, -.67 + .035 * abs(j - .6) ** 1.6, .095 - .010 * j) for j in range(5)]
            for tx, ty, tr in toes:
                g.c.drawCircle(tx, ty, tr * 1.24, g.paint(shade(bun, .16)))
                hole.addCircle(tx, ty, tr)
                g.c.drawCircle(tx, ty, tr, g.paint(shade(bun, -.55)))
            if k > 0:
                g.c.save()
                g.c.clipPath(hole, skia.ClipOp.kIntersect, True)
                g.c.scale(side, 1)
                g.c.rotate(-huong)
                with g.at(0, 0):                # trong vết là một mảnh trời
                    g.c.drawRect(skia.Rect.MakeLTRB(-1, -1, 1, 1), skia.Paint(Alphaf=k, Shader=linear((0, -.7), (0, .7), [(troi[0], 1), (troi[1], 1)])))
                    for j in range(3):
                        cx = ((t * .045 + j * .42 + i * .23) % 1.5) - .75
                        for dx, dr in ((-.12, .11), (0, .16), (.13, .10)):
                            g.c.drawOval(skia.Rect.MakeLTRB(cx + dx - dr, -.12 + .22 * j - dr * .8, cx + dx + dr, -.12 + .22 * j + dr * .8), g.paint('#ffffff', .85 * k))
                    bird = ((t - 2.2 - .55 * i) / 1.1)          # một cánh chim lướt qua hết vết này sang vết kia
                    if 0 < bird < 1:
                        bx, fl = lerp(-.7, .7, bird), .10 * math.sin(t * 13)
                        g.c.drawPath(smooth_path([(bx - .24, .02 - fl), (bx - .10, -.05), (bx, .04), (bx + .10, -.05), (bx + .24, .02 - fl)]), g.stroke_paint('#22333f', .050))
                    ph = (t * .7 + i * .37) % 1.
                    g.c.drawOval(skia.Rect.MakeLTRB(-.55 * ph, -.42 * ph, .55 * ph, .42 * ph), g.stroke_paint('#ffffff', .030, .8 * (1 - ph) * k))
                g.c.restore()
                g.c.drawPath(hole, g.stroke_paint('#ffffff', .020, .5 * k))
            g.c.restore()


@asset('HC-VFX-081', 'Dấu chân hiện lần lượt trên tuyết, cát', era='ALL', basis='người đi rồi, chỉ còn vết chân nối về phía xa; người vắng mặt kể bằng dấu', tags=('khong_khi',), at=(0, 0), z=-20, dur=7., bg='HC-BG-990', look='ww1_binh_minh')
def vanishing_steps(g, dur=7., nen_c='#dfe8f0', bong='#6f86a3', tu=(1180, 1040), toi=(1420, 716), n=19, bat=.3, each=.27, chan_troi=692, vui=None):
    """Gốc góc trên trái cảnh toàn, vẽ sau diễn viên. tu→toi: đường đi từ gần tới xa. nen_c '#e2c48c' và bong '#8a5f36' cho cát. vui: giây gió bắt đầu lấp vết (None: để nguyên)."""
    t = g.t
    x0, x1 = -420, W + 420
    pts = [(x0, chan_troi + 26), (120, chan_troi - 8), (620, chan_troi + 30), (1150, chan_troi - 4), (1500, chan_troi + 12), (x1, chan_troi - 26)]
    f = smooth_path(pts)
    f.lineTo(x1, H + 300)
    f.lineTo(x0, H + 300)
    f.close()
    g.c.drawPath(f, skia.Paint(AntiAlias=True, Shader=linear((0, chan_troi), (0, H + 100), [(mix(nen_c, bong, .30), 1), (nen_c, 1), (mix(nen_c, bong, .62), 1)], [0, .30, 1])))
    with g.clip(f):
        for i, (a, b, d) in enumerate(rand('gợn tuyết', 22, 3)):          # gờ gió thổi, thưa dần về xa
            z = b * b
            yy = chan_troi + 30 + 470 * z
            xx = x0 + (x1 - x0) * a
            ln = 120 + 520 * z
            g.c.drawPath(smooth_path([(xx - ln, yy), (xx - ln * .3, yy - 14 * (.3 + z)), (xx + ln * .4, yy + 4), (xx + ln, yy - 6 * z)]), g.stroke_paint(bong, 3 + 7 * z, .30))

    def at(v):                                  # đường đi lượn, thu nhỏ theo phối cảnh
        z = max(0., 1 - v) ** 1.9
        y = lerp(toi[1], tu[1], z)
        x = lerp(toi[0], tu[0], z) + 250 * math.sin(v * 4.3 + .3) * (z + .10) ** .8
        return x, y, .13 + 1. * z
    with g.clip(f):                             # bóng đụn xanh thẫm vắt chéo, cho mặt tuyết có khối
        g.c.drawPath(smooth_path([(x0, 1010), (300, 930), (760, 985), (1050, 1120), (1000, H + 320), (x0, H + 320)], True), g.paint(bong, .34, 16))
        g.c.drawPath(smooth_path([(1500, H + 320), (1660, 960), (1900, 850), (x1, 800), (x1, H + 320)], True), g.paint(bong, .30, 16))
    for i in range(n - 1, -1, -1):
        v = i / (n - 1)
        e = t - bat - each * i
        if e <= 0:
            continue
        x, y, z = at(v)
        xx, yy, _ = at(v + .015)
        d = math.atan2(yy - y, (xx - x) * .42)
        s = 1 if i % 2 else -1
        k = min(1., e / .12)
        fade = 1. if vui is None else 1 - ease((t - vui - .08 * i) / 1.2)
        if fade <= 0:
            continue
        px, py = x - math.sin(d) * 52 * z * s, y + math.cos(d) * 18 * z * s
        with g.at(px, py, sy=.42):
            g.c.save()
            g.c.rotate(math.degrees(d) + 90)
            g.c.scale(104 * z * s, 104 * z)
            hole = smooth_path(CHAN, True)
            g.c.drawPath(smooth_path([(u * 1.22, w * 1.12) for u, w in CHAN], True), g.paint('#ffffff', .75 * k * fade))
            g.c.drawPath(hole, g.paint(bong, .95 * k * fade))
            g.c.save()
            g.c.clipPath(hole, skia.ClipOp.kIntersect, True)
            g.c.translate(.07, .10)
            g.c.drawPath(hole, g.paint(mix(bong, nen_c, .45), .9 * k * fade))
            g.c.restore()
            g.c.restore()
        if e < .5:                              # bụi tuyết bật lên chỗ vừa đặt chân
            for j, (a, b, q) in enumerate(rand(f'bật{i}', 9, 3)):
                u = e / .5
                g.ellipse(px + (a - .5) * 190 * z * u, py - 120 * z * b * 4 * u * (1 - u), (5 + 8 * q) * z, (5 + 8 * q) * z, '#ffffff', outline=False, shade_k=0, alpha=.95 * (1 - u))


def _ban_tay_do(g, sac, tay_ao, t, mo):
    """Bàn tay khum nhìn nghiêng, từ phải thò sang, lòng ngửa; mo: kẽ ngón mở. Gốc giữa lòng bàn tay."""
    g.path(smooth_path([(150, -70), (330, -96), (520, -120), (560, 40), (380, 66), (190, 62)], True), tay_ao, width=7, shade_k=.16)
    g.path(smooth_path([(120, -58), (196, -74), (214, 58), (140, 66)], True), shade(sac, -.04), width=6, shade_k=.1)
    g.path(smooth_path([(-120, -34), (-40, -8), (60, -22), (130, -62), (170, 10), (140, 64), (40, 88), (-70, 72), (-128, 26)], True), sac, width=7, shade_k=.14)
    for i in range(4):                          # bốn ngón cong xuống, kẽ hở để cát lọt
        x = -118 + 56 * i
        d = mo * (i - 1.5) * 9
        g.limb([(x + 14, 30), (x - 6 + d, 78), (x + 4 + d, 118 - 7 * abs(i - 1.4))], 47, 36, sac)
        g.curve([(x - 6 + d, 100), (x + 6 + d, 106)], 4, shade(sac, -.35), .8)
    g.limb([(112, -44), (40, -76), (-34, -58)], 52, 38, sac)


@asset('HC-VFX-082', 'Hạt, cát chảy qua kẽ tay', era='ALL', basis='người đi sa mạc bốc cát, người giữ kho xúc lúa: thứ giữ chặt vẫn tuột đi', tags=('ban_tay',), at=(1300, 470), dur=6., look='cq_som_mai')
def sand_through(g, dur=6., c='#e2b765', san=420, sac='#d9a679', tay_ao='#6c7f86', het=5.2, hat='cat'):
    """Gốc giữa lòng bàn tay; san: khoảng xuống mặt đất, chỗ đống cát đầy lên. het: giây trong tay hết sạch. hat: 'cat' hạt mịn, 'lua' hạt thóc dài."""
    t = g.t
    k = clamp(t / het)
    run = 1 - ease((t - het) / .5)
    hh = 26 + 118 * k ** .7                     # đống phía dưới
    w = 96 + 250 * k ** .7
    pile = smooth_path([(-w - 30, san + 4), (-w * .55, san - hh * .42), (-w * .10, san - hh), (w * .16, san - hh * .96), (w * .60, san - hh * .40), (w + 30, san + 4), (0, san + 26)], True)
    g.ellipse(0, san + 14, w + 60, 20, '#000000', outline=False, shade_k=0, alpha=.28)
    g.path(pile, c, width=6, shade_k=.16)
    with g.clip(pile):                          # cát trượt trên sườn
        q = rand('sườn cát', 80, 4)
        f = (q[:, 0] + t * (.5 + .4 * q[:, 1])) % 1.
        s = np.sign(q[:, 2] - .5)
        motes(g, s * w * f, san - hh * (1 - f) + 8 + 30 * q[:, 3], 4 + 3 * q[:, 1], .8 * run + .25, shade(c, .35), levels=2, sizes=2)
        motes(g, -s * w * (f * .9), san - hh * (1 - f) + 26 + 30 * q[:, 3], 4 + 3 * q[:, 1], .7, shade(c, -.28), levels=1, sizes=2)
    if run > 0:
        for i in range(5):                      # năm dòng chảy qua kẽ, chụm dần lại khi xuống
            x = (-142 + 56 * i)
            wd = (13 + 7 * math.sin(i * 2.4)) * run * (1 - .35 * k)
            end = san - hh * (1 - abs(x * .35) / w) + 6
            path = smooth_path([(x - wd * .5, 84), (x * .62 - wd * .36, lerp(84, end, .5)), (x * .35 - wd * .5, end), (x * .35 + wd * .5, end), (x * .62 + wd * .36, lerp(84, end, .5)), (x + wd * .5, 84)], True)
            g.c.drawPath(path, g.paint(c, .92))
            g.c.drawPath(path, g.stroke_paint(shade(c, -.42), 2.6, .55))
        m = 150
        q = rand('hạt rơi', m, 5)
        f = (q[:, 0] + t * 1.5) % 1.
        i = (q[:, 1] * 5).astype(int)
        x = -142 + 56 * i
        yy = 84 + (san - hh - 60) * f * f
        xx = x * (1 - .62 * f) + (q[:, 2] - .5) * (12 + 46 * f)
        if hat == 'lua':
            strokes(g, xx - 5, yy - 10, xx + 5, yy + 6, 8, run, shade(c, .15))
        else:
            motes(g, xx, yy, 2.6 + 3 * q[:, 3], .95 * run, shade(c, .30), levels=1, sizes=2)
        for j in range(3):                      # bụi mịn bay ngang chỗ chạm đất
            v = (t * .5 + j / 3) % 1.
            sprite(g, puff('bụi cát', c, shade(c, .4), 110, .6), 40 + 250 * v, san - hh * .6 - 80 * v, 44 + 90 * v, .42 * (1 - v) * run, 60 * v)
    heap = 60 * (1 - k)
    if heap > 3:
        g.path(smooth_path([(-112, -22), (-50, -26 - heap), (30, -30 - heap * .9), (96, -34), (20, 0), (-60, 2)], True), c, width=6, shade_k=.14)
    _ban_tay_do(g, sac, tay_ao, t, .6 + .4 * k)


# ================================================================ vữa, sáp, hương, bong bóng, bụi
@lru_cache(maxsize=8)
def _cay_nut(seed, w, h):
    """Các đường nứt tỏa nhánh từ giữa trên xuống: danh sách (điểm, lúc bắt đầu, lúc hết, cỡ nét)."""
    rng, out = np.random.default_rng(seed), []

    def go(x, y, a, ln, t0, w0, lv):
        pts, d, a0 = [(x, y)], 0., a
        t1 = t0 + ln / 900
        kids = []
        while d < ln:
            s = 16 + 26 * rng.random()
            a += (rng.random() - .5) * 1.1 + .34 * (a0 - a)          # lệch gãy khúc nhưng vẫn giữ hướng chung
            x, y = x + s * math.cos(a), y + s * math.sin(a)
            d += s
            pts.append((x, y))
            if lv < 3 and rng.random() < (.36 if lv == 0 else .22):
                kids.append((x, y, a + (1 if rng.random() < .5 else -1) * (.5 + .7 * rng.random()), ln * (.24 + .30 * rng.random()), lerp(t0, t1, d / ln), w0 * .60, lv + 1))
        out.append((pts, t0, t1, w0))
        for k in kids:
            go(*k)
    go(w * .12, -h * .50, 1.95, h * 1.02, 0., 17., 0)
    go(w * .06, -h * .30, .72, h * .82, .20, 11., 1)
    go(-w * .02, -h * .10, 2.75, w * .46, .34, 10., 1)
    return out


@asset('HC-VFX-083', 'Vết nứt chạy trên vữa rồi sáng', era='ALL', basis='vách lâu ngày nứt ra, ánh từ bên kia lọt sang: điều giấu kín lộ dần', tags=('anh_sang',), at=(1290, 545), z=-10, dur=7., look='cq_kho_thoc')
def wall_crack(g, dur=7., w=660, h=660, nut=(.4, 3.2), sang=(3.4, 5.6), c='#ffd98c', vua='#cbb894', seed=7):
    """Gốc giữa mảng vữa. nut: giây vết nứt chạy; sang: giây ánh sáng tràn qua khe. Mảnh vữa nhỏ rơi theo đầu vết nứt."""
    t = g.t
    k = clamp((t - nut[0]) / (nut[1] - nut[0]))
    L = ease((t - sang[0]) / (sang[1] - sang[0]))
    patch = smooth_path([(-w * .50, -h * .40), (-w * .20, -h * .52), (w * .24, -h * .48), (w * .51, -h * .36), (w * .47, h * .10), (w * .52, h * .42), (w * .10, h * .50), (-w * .34, h * .47), (-w * .49, h * .20)], True)
    g.path(patch, vua, width=6, shade_k=.06)
    with g.clip(patch):
        g.c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 20, -h / 2 - 30, w + 40, h + 60), grain(_van_vua(), 0, 0, 4., 4., '#5c4a30', .30))
    trees = _cay_nut(seed, w, h)
    tmax = max(q[2] for q in trees)
    run = k * tmax
    g.c.save()
    g.c.clipPath(patch, skia.ClipOp.kIntersect, True)
    lit = skia.Path()
    tips = []
    for pts, t0, t1, w0 in trees:
        f = clamp((run - t0) / max(.01, t1 - t0))
        if f <= 0:
            continue
        m = f * (len(pts) - 1)
        i = int(m)
        q = pts[:i + 1]
        if i < len(pts) - 1:
            q = q + [(lerp(pts[i][0], pts[i + 1][0], m - i), lerp(pts[i][1], pts[i + 1][1], m - i))]
        if len(q) < 2:
            continue
        up, dn = [], []
        for j, (x, y) in enumerate(q):          # khe nhọn dần về đầu
            r = w0 * (1 - .85 * j / max(1, len(pts) - 1)) * (.75 + .5 * ((j * 7) % 5) / 4) * (1 + .9 * L)
            up.append((x, y - r * .5))
            dn.append((x + r * .35, y + r * .5))
        p = line_path(up + dn[::-1])
        g.c.save()
        g.c.translate(3, 5)
        g.c.drawPath(line_path(q, False), g.stroke_paint('#fff6e0', w0 * .5, .55, 1))
        g.c.restore()
        g.c.drawPath(p, g.paint('#1c130b'))
        g.c.drawPath(line_path(q, False), g.stroke_paint('#1c130b', 2.6))
        lit.addPath(p)
        if 0 < f < 1:
            tips.append(q[-1])
    if L > 0:
        g.c.drawPath(lit, g.stroke_paint(c, 34, .50 * L, 16))
        g.c.drawPath(lit, g.stroke_paint(c, 9, .85 * L, 3))
        g.c.drawPath(lit, g.paint('#fffbe8', L))
    g.c.restore()
    if L > 0:                                   # tia lọt qua khe hắt ra phòng, về phía người đứng xem
        with veil(g, -w * 1.25, -h * .62, w * 1.8, h * 1.35, .22) as p:
            pts = trees[0][0]
            for i in range(1, len(pts) - 1, 2):
                x, y = pts[i]
                a = 2.35 + .10 * math.sin(i * 2.1) + .02 * math.sin(t * 1.3 + i)
                ln = (420 + 130 * math.sin(i * 1.7)) * L
                dx, dy = math.cos(a) * ln, math.sin(a) * ln
                p.c.drawPath(line_path([(x, y - 9), (x, y + 13), (x + dx - 10, y + dy + 62), (x + dx - 34, y + dy - 18)]), skia.Paint(AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6), Shader=linear((x, y), (x + dx, y + dy), [(c, .46 * L), (c, 0)])))
    for i, (a, b, d, e) in enumerate(rand('vữa rơi', 24, 4)):         # vảy vữa rơi
        t0 = nut[0] + (nut[1] - nut[0]) * a
        v = t - t0
        if 0 < v < 1.3:
            pts, u0, u1, _ = trees[i % len(trees)]
            x, y = pts[int(b * (len(pts) - 1))]
            yy = y + 620 * v * v
            if yy < 350 + 20 * d and lerp(u0, u1, b) < run:
                with g.at(x + 60 * (d - .5) * v, yy, rot=400 * v * (d - .5)):
                    r = 6 + 9 * e
                    g.poly([(-r, -r * .5), (r * .6, -r * .8), (r, r * .4), (-r * .5, r * .7)], vua, width=3, shade_k=0)


@lru_cache(maxsize=1)
def _van_vua():
    return alpha8(np.clip(tile('vữa', 256, 256, 1.5) * 1.6 - .85, 0, 1))


@asset('HC-VFX-084', 'Nến chảy giọt, ngắn dần', era='ALL', basis='cây nến làm đồng hồ trong đêm thức: sáp chảy, thân ngắn lại theo giờ', tags=('lua', 'anh_sang'), at=(1300, 885), dur=8., look='cq_dem_vay')
def candle_down(g, dur=8., cao=(430, 150), rong=74, c='#efe2c0', sang='#ffb35a', dia='#8f7a52', vach=6):
    """Gốc ở đáy đĩa nến. cao: chiều cao đầu và cuối. vach: số vạch khắc giờ trên thân, sáp cháy tới đâu mất vạch tới đó."""
    t = g.t
    k = clamp(t / dur)
    h = lerp(cao[0], cao[1], ease(k) * .35 + k * .65)
    top = -24 - h
    f = 1 + .07 * wob(t, 0, 7.) + .04 * wob(t, 2, 15.)
    g.glow(0, top - 60, 640 * f, sang, .50)
    g.glow(0, top - 60, 230 * f, '#ffe2a0', .55)
    g.ellipse(0, 2, 190, 26, '#000000', outline=False, shade_k=0, alpha=.35)
    g.ellipse(0, -10, 176, 30, dia, width=6, shade_k=.15)
    g.ellipse(0, -18, 138, 20, shade(dia, -.25), outline=False, shade_k=0)
    pool = 78 + 66 * k
    g.path(smooth_path([(-pool, -16), (-pool * .7, -34 - 10 * k), (0, -44 - 16 * k), (pool * .75, -32 - 12 * k), (pool, -14), (pool * .3, -4), (-pool * .5, -6)], True), c, width=5, shade_k=.08)
    r = rong / 2
    lip = 5 * math.sin(t * .8)
    body = smooth_path([(-r - 2, -24), (-r, top + 40), (-r - 3, top + 6), (-r * .55, top - 12 + lip * .5), (-r * .1, top + 10), (r * .5, top - 4 - lip * .5), (r + 4, top + 2), (r, top + 44), (r + 2, -24)], True)
    g.path(body, c, width=6, shade_k=.16)
    with g.clip(body):
        g.c.drawRect(skia.Rect.MakeLTRB(-r - 8, top - 14, r + 8, top + 200), skia.Paint(Shader=linear((0, top - 14), (0, top + 200), [('#ffbe62', .85), ('#ffbe62', 0)])))
        for i in range(vach):                   # vạch giờ
            y = -24 - cao[0] * (i + .6) / vach
            if y > top + 24:
                g.line([(-r + 6, y), (-r + 34, y)], 5, '#8c6a3a')
    for i, (a, b, d, e) in enumerate(rand('giọt nến', 9, 4)):         # giọt sáp lăn dọc thân rồi đông lại
        t0 = (i - 2.2) * dur / 8.2
        v = t - t0
        if v <= 0:
            continue
        x = (-1 if i % 2 else 1) * r * (.48 + .55 * a)
        y0 = -24 - lerp(cao[0], cao[1], clamp(t0 / dur)) + 12
        y1 = min(-30., y0 + (150 + 210 * b))
        s = ease(v / 2.6)
        y = lerp(y0, y1, s)
        ys = max(y0, top + 8)
        w = 15 + 7 * d
        if y > ys:
            g.path(smooth_path([(x - w * .55, ys - 4), (x + w * .55, ys - 4), (x + w * .5, lerp(ys, y, .6)), (x + w * .85, y - 4), (x, y + w), (x - w * .85, y - 4), (x - w * .5, lerp(ys, y, .6))], True), shade(c, .10), width=4, shade_k=.12)
        if v < 2.6:
            g.ellipse(x - 3, y - 2, 4, 6, '#ffffff', outline=False, shade_k=0)
    g.curve([(0, top + 6), (3, top - 14), (-2, top - 32)], 7, '#2a1a12')
    lean = .10 * wob(t, 5, 1.7)
    hh = 128 * f
    g.path(smooth_path([(-19, top - 22), (-27, top - 50), (-10 + lean * hh * .5, top - 22 - hh * .62), (lean * hh, top - 22 - hh), (13 + lean * hh * .5, top - 22 - hh * .55), (27, top - 48), (17, top - 20)], True), '#ff9d33', outline=False, shade_k=0)
    g.path(smooth_path([(-11, top - 24), (-15, top - 46), (lean * hh * .6, top - 22 - hh * .72), (15, top - 44), (10, top - 22)], True), '#ffe795', outline=False, shade_k=0)
    g.ellipse(0, top - 26, 9, 11, '#6fa6e8', outline=False, shade_k=0, alpha=.7)
    for i in range(3):
        v = (t * .3 + i / 3) % 1.
        g.curve([(lean * hh, top - 30 - hh - 40 * v), (lean * hh + 22 * math.sin(v * 7 + i), top - 60 - hh - 110 * v), (lean * hh + 40 * math.sin(v * 5 + i), top - 90 - hh - 190 * v)], 5, '#cfc3b2', .30 * math.sin(math.pi * v))


@asset('HC-VFX-085', 'Khói hương mảnh cuộn xoáy', era='ALL', basis='ba nén hương trên bát cát: khói lên thẳng một đoạn rồi mới xoắn', tags=('khong_khi',), at=(1290, 890), dur=8., look='cq_dem_vay')
def incense(g, dur=8., n=3, cao=500, khoi='#e6e0f0', bat='#5b7488', gio=.0, dom='#ff6a2a'):
    """Gốc ở đáy bát hương. cao: khói lên tới đâu thì tan. gio: đẩy ngang, −1..1; có người đi qua thì tăng gio."""
    t = g.t
    g.ellipse(0, 2, 150, 20, '#000000', outline=False, shade_k=0, alpha=.35)
    g.path(smooth_path([(-120, -118), (-132, -70), (-92, -14), (-60, 0), (60, 0), (92, -14), (132, -70), (120, -118)], True), bat, width=7, shade_k=.18)
    g.curve([(-122, -72), (0, -48), (122, -72)], 5, shade(bat, .4))
    for i in range(5):
        g.ellipse(-84 + 42 * i, -36 + 8 * abs(i - 2) * -1, 9, 9, shade(bat, .4), outline=False, shade_k=0, alpha=.7)
    g.ellipse(0, -118, 122, 22, '#d9cdb4', width=6, shade_k=0)
    tips = []
    for i in range(n):
        s = i - (n - 1) / 2
        x0, y0, x1, y1 = 26 * s, -118, 74 * s, -330 + 16 * abs(s)
        g.line([(x0, y0), (x1, y1)], 10, '#7b2f24')
        g.line([(lerp(x0, x1, .36), lerp(y0, y1, .36)), (x1, y1)], 14, '#b98a4c')
        g.line([(lerp(x0, x1, .93), lerp(y0, y1, .93)), (x1, y1)], 15, '#c9c0b4')
        p = .75 + .25 * wob(t, i * 2, 3.)
        g.glow(x1, y1, 56, dom, .8 * p)
        g.ellipse(x1, y1, 8, 8, mix(dom, '#ffd9a0', .5 * p), outline=False, shade_k=0)
        tips.append((x1, y1))
    m = 64
    v = np.linspace(0, 1, m)
    for i, (x, y) in enumerate(tips):           # mỗi nén một dải lụa khói: nhiều sợi lệch pha đan vào nhau
        for j in range(9):
            q = j / 8 - .5
            turn = np.clip((v - .20) / .80, 0, 1)
            ph = v * (9.5 + i) - t * (1.55 + .1 * i) + i * 2.1
            amp = 10 * v + 108 * turn ** 1.25
            xx = x + amp * np.sin(ph + q * 2.2 * turn) + 40 * turn * np.sin(ph * 2.3 + i + q * 3.4) + q * 16 * (.4 + v) + gio * 420 * v ** 1.6
            yy = y - cao * v + 58 * turn * np.sin(ph * 1.0 + 1.5 + q * 2.6)       # phần cuộn gập ngược lại
            al = .60 * (1 - v) ** .75
            for a0 in range(0, m - 1, 9):       # nhạt dần khi lên cao
                b0 = min(m, a0 + 10)
                a = float(al[a0]) * (1 - .9 * abs(q)) * (.72 + .28 * math.sin(j * 2 + i))
                if a > .02:
                    g.c.drawPath(line_path(list(zip(xx[a0:b0].tolist(), yy[a0:b0].tolist())), False), g.stroke_paint(khoi, 3.4 + 5. * float(v[a0]), a))


@lru_cache(maxsize=6)
def _bong_bong(i):
    """Một bong bóng xà phòng: viền ngũ sắc, trong suốt ở giữa, ô cửa sổ phản chiếu."""
    n = 220
    y, x = np.mgrid[0:n, 0:n].astype(np.float32) / (n / 2) - 1 + 1 / n
    r, a = np.hypot(x, y), np.arctan2(y, x)
    film = r ** 3 * 7 + .7 * np.sin(a * 2 + i) + 2.4 * tile(f'màng{i}', n, n, 2.4)
    col = 150 + 105 * np.stack([np.sin(film + i), np.sin(film + 2.1 + i), np.sin(film + 4.2 + i)], -1)
    al = np.clip(.10 + .80 * r ** 5, 0, .9) * step(1 - r, 0, .025)
    img = premul(al, np.clip(col * .75 + 62, 0, 255))

    def draw(p):
        p.c.drawImageRect(img, skia.Rect.MakeWH(200, 200), LIN, skia.Paint())
        p.c.drawPath(line_path([(52, 48), (74, 38), (78, 62), (56, 70)]), p.paint('#ffffff', .85, 1))
        p.c.drawPath(line_path([(80, 36), (100, 32), (103, 54), (83, 60)]), p.paint('#ffffff', .75, 1))
        p.c.drawArc(skia.Rect.MakeLTRB(24, 24, 176, 176), 20, 62, False, p.stroke_paint('#ffffff', 5, .55, 1))
    return bake(200, 200, draw, 1.1)


@asset('HC-VFX-086', 'Bong bóng xà phòng', era='ALL', basis='trẻ con thổi bong bóng bằng cọng rơm; việc giặt giũ hằng ngày ở phim hậu phương', tags=('khong_khi',), at=(840, 640), dur=8., look='ww2_pho_mua')
def soap_bubbles(g, dur=8., n=24, toc=1., gio=1., to=(28, 104), vo=.55):
    """Gốc ở miệng người thổi (hay chậu giặt). gio: 1 bay sang phải, −1 sang trái. vo: phần bong bóng vỡ giữa chừng thành giọt li ti."""
    t = g.t * toc
    q = rand('bong bóng', n, 7)
    for i in np.argsort(q[:, 2]):
        a, b, d, e, f, s, z = q[i]
        life = 4.2 + 2.6 * e
        u = (t - i * .33) / life
        if u <= 0:
            continue
        turn = math.floor(u)
        u -= turn
        r = lerp(*to, d ** 1.6)
        grow = ease(u / .10)
        end = .45 + .45 * s if z < vo else 1.2
        x = gio * (24 + 1020 * (u ** .72) * (.22 + .85 * a)) + 46 * wob(t, f * 9 + turn, 1.4) * u
        y = lerp(230, -520, b) * u ** .7 - 60 * u + 20 * wob(t, a * 9, 1.9)
        if u < end:
            w = 1 + .07 * math.sin(t * 5 + i) * (1.6 - u)
            g.c.save()
            g.c.translate(x, y)
            g.c.rotate(9 * math.sin(t * 1.1 + i))
            g.c.scale(w, 1 / w)
            R = r * (.3 + .7 * grow)
            g.c.drawImageRect(_bong_bong(i % 6), skia.Rect.MakeLTRB(-R, -R, R, R), LIN, skia.Paint(Alphaf=min(1., grow * 1.2) * (1 - ease((u - .9) / .1))))
            g.c.drawOval(skia.Rect.MakeLTRB(-R * .985, -R * .985, R * .985, R * .985), g.stroke_paint('#ffffff', 2.4, .75))
            g.c.restore()
        elif u < end + .09:                     # vỡ
            k = (u - end) / .09
            for j in range(12):
                w = j * TAU / 12 + i
                rr = r * (.95 + .8 * k)
                g.line([(x + rr * math.cos(w), y + rr * math.sin(w) + 40 * k * k), (x + (rr + 16 * (1 - k)) * math.cos(w), y + (rr + 16 * (1 - k)) * math.sin(w) + 40 * k * k)], 5 * (1 - k) + 1, '#f2fbff', 1 - k)


@asset('HC-VFX-087', 'Bụi lắng phủ dần lên bàn đồ vật', era='ALL', basis='căn phòng bị bỏ lại: đồ trên bàn bạc màu dưới lớp bụi, tháng năm trôi không cần chữ', tags=('khong_khi',), at=(1290, 890), dur=8., look='cq_som_mai')
def dust_table(g, dur=8., phu=(.4, 6.6), bui='#cfc6b6', go='#7a5236'):
    """Gốc ở chân bàn, mặt đất. phu: giây bụi bắt đầu đọng và dày hết cỡ. Bụi đọng ở mặt trên mọi vật, màu bạc dần, mạng nhện chăng góc."""
    t = g.t
    k = ease((t - phu[0]) / (phu[1] - phu[0]))
    old = lambda c: mix(c, '#a59c8e', .62 * k)      # noqa: E731
    top = -330
    for x in (-330, 330):
        g.poly([(x - 20, top + 30), (x + 20, top + 30), (x + 12, 0), (x - 12, 0)], old(shade(go, -.15)), width=6)
    g.rect(-392, top, 784, 40, old(go), width=6, r=5, shade_k=.12)
    g.rect(-120, top + 40, 240, 62, old(shade(go, -.08)), width=5, r=3)
    g.ellipse(0, top + 71, 11, 11, old('#c79b4a'), width=4, shade_k=0)

    tops = []                                   # các mép trên hứng bụi: (danh sách điểm)
    g.rect(-352, top - 52, 210, 52, old('#7d2f2b'), width=6, r=4)      # chồng sách
    g.rect(-340, top - 96, 184, 44, old('#2f5b6b'), width=6, r=4)
    g.rect(-358, top - 134, 196, 38, old('#c08a34'), width=6, r=4)
    for y, c in ((top - 38, '#e8dcc0'), (top - 84, '#e8dcc0'), (top - 124, '#e8dcc0')):
        g.line([(-190, y + 12), (-168, y + 12)], 20, old(c))
    tops += [[(-358, top - 134), (-162, top - 134)]]
    g.path(smooth_path([(-92, top - 88), (-88, top - 20), (-62, top), (18, top), (44, top - 20), (48, top - 88)], True), old('#e9e4d6'), width=6, shade_k=.12)      # chén nước uống dở
    g.c.drawArc(skia.Rect.MakeLTRB(26, top - 76, 92, top - 18), -90, 190, False, g.stroke_paint('#1c1713', 19))
    g.c.drawArc(skia.Rect.MakeLTRB(26, top - 76, 92, top - 18), -90, 190, False, g.stroke_paint(old('#e9e4d6'), 9))
    g.ellipse(-22, top - 88, 70, 13, old('#7a4a28'), width=6, shade_k=0)
    tops += [[(-90, top - 90), (46, top - 90)]]
    with g.at(196, top, rot=-5):                # khung ảnh dựng nghiêng
        g.rect(-92, -238, 184, 238, old('#5d3b22'), width=7, r=5)
        g.rect(-68, -212, 136, 186, mix('#ece2cb', '#b9b0a2', .7 * k), width=4, shade_k=0)
        nguoi(g, -26, -30, 140, 'dung', mix('#4a3a2c', '#a69d90', .55 * k), 1., 1, 'mu_canh')
        nguoi(g, 26, -30, 122, 'dung', mix('#4a3a2c', '#a69d90', .55 * k), 1., -1, 'toc', 1.)
        d = 20 * k
        if d > .6:
            g.path(smooth_path([(-94, -236), (-60, -238 - d), (0, -238 - d * 1.2), (62, -238 - d * .9), (94, -236)], True), bui, width=2.5, shade_k=0)
        if k > .1:                              # bụi mờ mặt kính
            g.c.drawRect(skia.Rect.MakeXYWH(-68, -212, 136, 186), grain(_van_vua(), 0, 0, 1.6, 1.6, bui, .95 * k))
    tops += [[(-392, top), (-364, top)], [(-140, top), (-96, top)], [(92, top), (106, top)], [(296, top), (392, top)]]
    for i, ((x0, y0), (x1, y1)) in enumerate(tops):       # lớp bụi dày lên, mặt gợn
        d = 25 * k * (.8 + .4 * (i % 3) / 2)
        if d > .6:
            m = max(3, int((x1 - x0) / 26))
            pts = [(x0 - 3, y0 + 2)] + [(lerp(x0, x1, j / m), y0 - d * (.7 + .5 * math.sin(j * 1.9 + i))) for j in range(m + 1)] + [(x1 + 3, y1 + 2)]
            g.path(smooth_path(pts, True), bui, width=2.5, shade_k=0)
    if k > .25:                                 # mạng nhện từ khung ảnh sang chồng sách
        q = ease((k - .25) / .6)
        cx, cy = 106, top - 228
        ends_ = [(cx - 206, cy + 80), (cx - 150, cy + 142), (cx - 70, cy + 190), (cx - 8, cy + 214)]
        for x, y in ends_:
            g.line([(cx, cy), (lerp(cx, x, q), lerp(cy, y, q))], 2.6, '#f4efe4', .85)
        for r in (.32, .55, .78, .96):
            if q > r:
                pts = [(lerp(cx, x, r), lerp(cy, y, r)) for x, y in ends_]
                for a, b in zip(pts, pts[1:]):
                    g.curve([a, ((a[0] + b[0]) / 2 + 9, (a[1] + b[1]) / 2 - 9), b], 2.2, '#f4efe4', .75)
    q = rand('bụi lắng', 110, 6)
    f = (q[:, 0] + t * (.07 + .07 * q[:, 1])) % 1.
    x = (q[:, 2] - .5) * 860 + 34 * np.sin(t * .8 + q[:, 3] * TAU) * (1 - f)
    motes(g, x, top - 520 + 512 * f, 2.6 + 3.6 * q[:, 4], np.sin(np.pi * np.clip(f, 0, 1)) ** .6 * .95 * (1 - .4 * k), '#f7eeda', levels=3)


@lru_cache(maxsize=8)
def _to_giay(i):
    """Một tờ giấy để bay: thư, sổ, bản đồ vẽ tay, ảnh, báo; vẽ một lần."""
    c = ('#f3ead2', '#e9dcb8', '#f7f1e2', '#e2d6bf', '#efe4c6', '#f5efdd', '#e6d2a4', '#efe9da')[i]

    def draw(p):
        p.c.drawRect(skia.Rect.MakeWH(150, 200), p.paint(c))
        p.c.drawRect(skia.Rect.MakeXYWH(2, 2, 146, 196), p.stroke_paint('#5a4d3a', 4))
        if i % 4 == 0:
            for j in range(8):
                dash_text(p, 18, 34 + 21 * j, 112 if j < 7 else 60, 19, '#4a4234', .75, f'bay{i}{j}', 4)
        elif i % 4 == 1:                        # bản đồ tay
            p.curve([(16, 160), (50, 120), (86, 128), (128, 60)], 5, '#b5472f', .9)
            p.curve([(20, 40), (70, 66), (132, 118)], 9, '#7fa3ad', .8)
            p.line([(118, 50), (136, 68)], 5, '#b5472f')
            p.line([(136, 50), (118, 68)], 5, '#b5472f')
        elif i % 4 == 2:                        # tờ báo
            p.rect(16, 18, 118, 26, '#3a3329', outline=False)
            for col in (0, 1):
                for j in range(9):
                    dash_text(p, 16 + 62 * col, 66 + 14 * j, 54, 13, '#4a4234', .65, f'cb{i}{col}{j}', 3)
            p.rect(80, 58, 54, 48, '#8f887a', outline=False)
        else:                                   # ảnh
            p.rect(14, 14, 122, 130, '#8c7a62', outline=False)
            nguoi(p, 60, 140, 104, 'dung', '#3d3226')
            nguoi(p, 96, 140, 78, 'dung', '#3d3226', face=-1, hat='bui')
    return bake(150, 200, draw, 1.2)


@asset('HC-VFX-088', 'Giấy tờ bay qua phố vắng', era='ALL', basis='sau khi cơ quan và nhà cửa bỏ trống, giấy tờ cá nhân bị gió cuốn ngoài phố', tags=('khong_khi',), at=(0, 0), z=20, dur=8., look='ww1_ben_cang')
def paper_storm(g, dur=8., n=26, gio=1., bat=0., het=None, san=930):
    """Gốc góc trên trái cảnh toàn. gio: 1 thổi sang phải, −1 sang trái. bat: giây gió nổi. het: giây gió lặng, giấy đáp xuống và nằm lại."""
    now = g.t
    if het is not None and now > het:           # gió lặng dần trong 2,4 giây rồi giấy nằm yên, không trượt tiếp trên sàn
        w = min(1., (now - het) / 2.4)
        now = het + 2.4 * (w - w * w / 2)
    t = now - bat
    q = rand('giấy bay', n, 8)
    calm = 0. if het is None else ease((g.t - het) / 2.4)
    for i in np.argsort(q[:, 0]):
        a, b, d, e, f, s, z, w = q[i]
        k = .42 + .85 * a                       # xa nhỏ, gần to
        per = (3.2 + 2.8 * b) / (.65 + .5 * a)
        u = (t / per + i * .618 + .1 * d) % 1.12
        if t < per * u - per * .2 and bat > 0:
            continue
        x = -300 + 2600 * u
        gust = math.sin(u * 7 + e * 6)
        y = lerp(300, 830, f) - 210 * k * gust * (.5 + .5 * s) + 40 * math.sin(t * 2.1 + i)
        y = lerp(y, san + 60 * (a - .5), calm)
        spin = t * (1.6 + 2.4 * s) + e * 9
        tilt = math.cos(spin) * (1 - .85 * calm)
        x = x if gio > 0 else W - x
        with g.at(x, y, rot=(34 * math.sin(spin * .6 + i) + 20 * gust) * gio):
            g.c.save()
            g.c.skew(.35 * math.sin(spin * .8), 0)
            sy = tilt if abs(tilt) > .10 else .10 * (1 if tilt >= 0 else -1)
            sy = lerp(sy, .30, calm)
            g.c.scale(k * .92, k * .92 * sy)
            R = skia.Rect.MakeLTRB(-75, -100, 75, 100)
            if tilt > 0 or calm > .5:
                g.c.drawImageRect(_to_giay(int(z * 8) % 8), R, LIN, skia.Paint(Alphaf=1.))
            else:                               # mặt sau trắng ngà, tối hơn
                g.c.drawRect(R, g.paint('#cfc3a8'))
                g.c.drawRect(R, g.stroke_paint('#5a4d3a', 4))
            g.c.restore()
        if a > .55 and calm < .5:               # vệt gió sau những tờ gần
            ln = 150 * k
            g.curve([(x - gio * (90 * k + ln), y + 18 * gust), (x - gio * (90 * k + ln * .5), y + 8), (x - gio * 90 * k, y)], 4 * k, '#f2ece0', .40)


@asset('HC-VFX-089', 'Cột khói xa đổi hướng ở chân trời', era='ALL', basis='dân làng nhìn cột khói xa để đoán chuyện gì, gió đổi chiều thì lòng người đổi theo; không thấy nguồn khói', tags=('khong_khi',), at=(0, 0), z=-20, dur=9., bg='HC-BG-990', look='cq_ngay_gio')
def far_smoke(g, dur=9., goc=((1390, 20, 1.), (1600, 14, .55)), gio=(-1., .9), doi=(2.2, 4.4), c=('#3c3b42', '#8d8890'), dat='#4b4a45'):
    """Gốc góc trên trái cảnh toàn, vẽ sau diễn viên. goc: (x, chìm sau sườn đồi bao nhiêu px, cỡ) từng cột. gio: hướng gió đầu và cuối; doi: giây gió đổi. Khói mới ngả trước, khói cũ trên cao ngả sau."""
    t = g.t

    def suon(xx, j, dy, amp):                   # sườn đồi thứ j tại xx
        return 700 + dy - amp * (.5 + .5 * math.sin(xx * (.0041 + .0013 * j) + j * 1.7)) - (7 * math.sin(xx * .05) if j == 1 else 0)
    for x, chim, z in goc:
        y, n = suon(x, 0, 0, 40) + chim, 30
        g.glow(x, y, 120 * z, '#ff9a4d', .16 + .04 * wob(t, x, 5.), sy=.45)              # ánh hồng mờ, phần lớn khuất sau đồi
        for i in range(n - 1, -1, -1):          # cuộn cũ ở trên vẽ trước
            u = ((i + (t * 2.1) % 1.) / n)
            born = t - u * n / 2.1
            key = int(math.floor(t * 2.1)) - i
            q = rand(f'khói xa{key % 61}', 1, 3)[0]
            w = 0.                              # quãng dạt: cộng gió từ lúc sinh tới giờ
            for s in range(6):
                ts = lerp(born, t, (s + .5) / 6)
                w += lerp(gio[0], gio[1], ease((ts - doi[0]) / (doi[1] - doi[0]))) / 6
            age = u * n / 2.1
            px = x + z * (w * 34 * age ** 1.25 + 26 * (q[0] - .5) * (1 + 3 * u))
            py = y - z * (74 * age ** .80) + z * 26 * (q[1] - .5)
            r = z * (30 + 114 * u ** .8) * (.85 + .3 * q[2])
            sprite(g, puff(f'kx{key % 4}', *c, 130, .72), px, py, r, .92 * (1 - u) ** .55 * min(1., u * n / .5), (key * 47) % 360 + 9 * age, .92)
    for j, (dy, amp, cc) in enumerate(((0, 40, mix(dat, '#9aa0a8', .55)), (52, 58, dat), (120, 36, shade(dat, -.3)))):
        pts = [(float(xx), suon(xx, j, dy, amp)) for xx in range(-420, W + 421, 60)]
        f = smooth_path(pts)
        f.lineTo(W + 420, 700 + dy + 100)
        f.lineTo(-420, 700 + dy + 100)
        f.close()
        g.c.drawPath(f, skia.Paint(AntiAlias=True, Shader=linear((0, 700 + dy - amp), (0, 700 + dy + 100), [(cc, 1), (cc, 1 if j < 2 else 0)])))
        if j == 1:                              # mái nhà, ngọn cau của làng bên kia
            for xx, h in ((980, 26), (1040, 34), (1110, 24), (1190, 30), (560, 26), (620, 22)):
                yy = 752 - 58 * (.5 + .5 * math.sin(xx * .0054 + 1.7)) + 6
                g.poly([(xx - 30, yy), (xx, yy - h), (xx + 30, yy)], shade(dat, -.35), outline=False, shade_k=0)
                g.rect(xx - 22, yy - 1, 44, 20, shade(dat, -.35), outline=False, shade_k=0)
            for xx in (1010, 1150, 590):
                yy = 752 - 58 * (.5 + .5 * math.sin(xx * .0054 + 1.7)) + 8
                g.line([(xx, yy), (xx + 3, yy - 74)], 5, shade(dat, -.35))
                sway = 9 * lerp(gio[0], gio[1], ease((t - doi[0]) / (doi[1] - doi[0])))
                for a in (-1.2, -.6, 0, .6, 1.2):
                    g.curve([(xx + 3, yy - 74), (xx + 3 + 17 * a + sway * .5, yy - 88 + 5 * abs(a)), (xx + 3 + 31 * a + sway, yy - 72 + 7 * abs(a))], 5, shade(dat, -.35))


@asset('HC-VFX-090', 'Ánh chớp xa hắt qua cửa sổ, kính rung', era='ALL', basis='đêm phòng không thời thế chiến: kính dán giấy chéo chống vỡ, chỉ thấy ánh xa và nghe kính rung', tags=('anh_sang',), at=(1330, 470), z=-8, dur=6., look='ww1_lan_dem')
def window_flash(g, dur=6., w=560, h=560, nhip=(.62, .84, 2.72, 2.94, 4.8, 5.06), c='#ffe3b0', troi=('#1c2440', '#4a4a6a'), dan=True):
    """Gốc giữa cửa sổ. nhip: giây từng chớp ở xa; kính rung trễ .45 giây (tiếng tới sau). dan: giấy dán chéo trên kính."""
    t = g.t
    fl = lambda s: sum(math.exp(-(t - a - s) * 3.4) * (.84 + .16 * math.sin((t - a - s) * 34)) for a in nhip if t >= a + s)      # noqa: E731
    f = clamp(fl(0))
    shake = clamp(fl(.45), 0, 1.3)
    dx, dy = 5 * shake * math.sin(t * 71), 4 * shake * math.sin(t * 83 + 1)
    if f > .02:                                 # ô sáng hắt chéo xuống tường và sàn
        for i in (0, 1):
            for j in (0, 1):
                x0 = -w * .5 + w * (.04 + .50 * i) - 330
                y0 = -h * .5 + h * (.04 + .50 * j) + 160
                g.beam([(x0, y0), (x0 + w * .42, y0), (x0 + w * .42 - 170, y0 + h * .42), (x0 - 170, y0 + h * .42)], c, .52 * f, 11)
        g.beam([(-w * 1.05, 412), (-w * .10, 412), (-w * .55, 640), (-w * 1.75, 640)], c, .42 * f, 18)
        g.glow(0, 0, 900, c, .40 * f)
    box = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
    g.rect(-w / 2 - 34, -h / 2 - 34, w + 68, h + 68, '#5b4634', width=7, r=5)
    g.c.save()
    g.c.clipRect(box)
    g.c.drawRect(box, skia.Paint(Shader=linear((0, -h / 2), (0, h / 2), [(mix(troi[0], c, .35 * f), 1), (mix(troi[1], c, .75 * f), 1)])))
    for a in nhip:                              # quầng sáng xa sau mái nhà
        e = t - a
        if 0 <= e < 1.2:
            g.glow(lerp(-w * .4, w * .4, float(rand(f'chỗ chớp{a}', 1, 1)[0, 0])), h * .30, 330, '#fff2d0', math.exp(-e * 4.6))
    roofs = [(-w / 2, h * .22), (-w * .36, h * .10), (-w * .22, h * .22), (-w * .14, h * .22), (-w * .14, h * .02), (-w * .08, h * .02), (-w * .08, h * .22), (w * .05, h * .20), (w * .20, h * .04), (w * .36, h * .20), (w / 2, h * .16), (w / 2, h / 2), (-w / 2, h / 2)]
    g.poly(roofs, '#0d101c', outline=False, shade_k=0)
    g.c.translate(dx, dy)
    for s in (-1, 1):
        g.beam([(s * w * .12, -h / 2), (s * w * .22, -h / 2), (s * w * .22 - 150, h / 2), (s * w * .12 - 150, h / 2)], '#ffffff', .10 + .25 * f, 6)
    if dan:
        for i in (0, 1):
            for j in (0, 1):
                x0, y0 = -w / 2 + w * .5 * i, -h / 2 + h * .5 * j
                for u in (0, 1):
                    p0, p1 = ((x0, y0), (x0 + w / 2, y0 + h / 2)) if u else ((x0 + w / 2, y0), (x0, y0 + h / 2))
                    g.line([p0, p1], 25, '#2a2620', .55)
                    g.line([p0, p1], 20, mix('#a89c80', '#fff3d2', .8 * f))
    for j in range(5):                          # vệt rung hai bên khung kính
        if shake > .12:
            y = -h * .36 + h * .18 * j
            for s in (-1, 1):
                x = s * (w / 2 - 26)
                g.curve([(x, y - 22), (x - s * 11, y), (x, y + 22)], 5, '#ffffff', .8 * min(1, shake))
    g.rect(-9, -h / 2, 18, h, '#6b5440', width=5, shade_k=0)
    g.rect(-w / 2, -9, w, 18, '#6b5440', width=5, shade_k=0)
    g.c.restore()
    g.c.drawRect(box, g.stroke_paint('#1c1512', 6))
    g.rect(-w / 2 - 52, h / 2 + 30, w + 104, 28, '#6b5440', width=6, r=4)
    for a in nhip:                              # bụi trần rắc xuống theo từng đợt rung
        e = t - a - .45
        if 0 < e < 1.9:
            q = rand(f'bụi rung{a}', 34, 5)
            f2 = e / 1.9
            motes(g, (q[:, 0] - .5) * (w + 420), -h / 2 - 210 + (70 + 520 * q[:, 1]) * f2 ** 1.4 + 30 * q[:, 2], 2.5 + 4 * q[:, 3], .85 * (1 - f2) * np.ones(34), '#d9ccb4', levels=1, sizes=2)
