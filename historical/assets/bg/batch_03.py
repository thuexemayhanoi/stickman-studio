"""Bối cảnh HC-BG-023..031: Thế chiến III giả tưởng (toa ngủ, cầu thang cửa ga, thành phố tắt điện, bờ sông cầu gãy, bếp sân ga),
làng đồi và sảnh đá Trung cổ, phố mưa và bếp nhà Thế chiến II.

Mặt diễn ở độ sâu 1, sàn y≈890–900, người cao khoảng 330 px, mặt ghế cao 86 px. Mốc có y khác sàn thì cảnh phải tự truyền y
(và scale nếu docstring có ghi). Chỉ vẽ đời sống dân thường và hệ quả; không địa danh, cờ, phù hiệu, chữ có thật.
"""
from ...core.registry import asset
from ._kit import *

AMBER = '#ffa03c'
LINEAR = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
GACH, CAM = '#a9b7b6', '#c98a3e'                                                  # gạch men và dải màu tuyến, cùng ga với HC-BG-019


# ================================================================ dùng riêng trong lô
def _tu_sang(fn):
    """Lớp tự phát sáng (trời, đèn, lửa): không nhận màu môi trường. Dùng với live=True."""
    def draw(g):
        keep, g.tint = g.tint, None
        fn(g)
        g.tint = keep
    draw.__name__ = fn.__name__
    return draw


def _tranh_sang(fn, x0=-500, y0=-300, x1=2420, y1=700, k=.75):
    """Như _tu_sang nhưng cho cảnh trời tĩnh nhiều nét: dựng một lần thành ảnh rồi dán lại mỗi khung. Dùng với live=True."""
    kept = {}

    def draw(g):
        key = (g.light.dx, g.light.dy)
        if key not in kept:
            s = skia.Surface(round((x1 - x0) * k), round((y1 - y0) * k))
            c = s.getCanvas()
            c.scale(k, k)
            c.translate(-x0, -y0)
            pen = type(g)(c, 0., g.light, seed=3, outline=2.2)
            fn(pen)
            kept[key] = s.makeImageSnapshot()
        g.c.drawImageRect(kept[key], skia.Rect.MakeLTRB(x0, y0, x1, y1), LINEAR, skia.Paint())
    draw.__name__ = fn.__name__
    return draw


def _may(g, x, y, w, h, c, a, s, sx=3., off=(0, 0)):
    """Mây mỏng từ vân khói, mép trên và mép dưới tan dần để không lộ khung chữ nhật."""
    g.c.saveLayer(None, None)
    smoke_tex(g, R(x, y, w, h), c, a, s, sx=sx, off=off)
    p = skia.Paint(BlendMode=skia.BlendMode.kDstIn)
    p.setShader(skia.GradientShader.MakeLinear([(0, y), (0, y + h)], [0x00000000, 0xFF000000, 0xFF000000, 0x00000000], [0., .3, .5, 1.]))
    g.c.drawRect(skia.Rect.MakeXYWH(x - 60, y - 60, w + 120, h + 120), p)
    g.c.restore()


def _ray(g, x, y, r, c, a, lim=1.):
    """Quầng lên bề mặt đã vẽ của lớp tĩnh, cho chỗ hắt sáng nhỏ."""
    warm(g, x, y, r, c, min(lim, a))


def _so_chin(g, x, y, r):
    """Đĩa số 9 của ga, tự vẽ nét như ở HC-BG-019."""
    g.ellipse(x, y, r, r, '#ece7d6', outline=False, shade_k=0)
    g.ellipse(x, y, r * .85, r * .85, '#24434d', outline=False, shade_k=0)
    pen = g.stroke_paint('#f6efdc', r * .19)
    g.c.drawPath(O(x, y - r * .19, r * .25, r * .27), pen)
    p = skia.Path()
    p.moveTo(x + r * .25, y - r * .19)
    p.cubicTo(x + r * .27, y + r * .22, x + r * .10, y + r * .47, x - r * .20, y + r * .50)
    g.c.drawPath(p, pen)


def _gach_men(g, x0, x1, y0, y1, c=GACH, w=80, h=46, key='gạch men', path=None, band=None, k=.10):
    """Ốp gạch men lớn của ga; band=(y0, y1) là dải màu tuyến."""
    rnd = g.rng(key)
    g.c.save()
    g.c.clipPath(path or R(x0, y0, x1 - x0, y1 - y0), skia.ClipOp.kIntersect, True)
    g.c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), g.paint(shade(c, -.24)))
    y = y0
    while y < y1:
        x = x0
        while x < x1:
            g.c.drawRect(skia.Rect.MakeXYWH(x + 1.4, y + 1.4, w - 2.8, h - 2.8), g.paint(shade(c, rnd.uniform(-k, k))))
            x += w
        y += h
    if band:
        fill(g, R(x0, band[0], x1 - x0, band[1] - band[0]), [CAM, '#a86f2e'])
        for q in band:
            g.line([(x0, q), (x1, q)], 3, '#e8dcc0', .7)
    r = R(x0, y0, x1 - x0, y1 - y0)
    tex(g, r, 'xuoc', 1.7, .30, 'Overlay')
    tex(g, r, 'dat', 2.2, .24, 'SoftLight')
    g.c.restore()


def _rem(g, x0, x1, y0, y1, c, key='rèm', n=7, buoc=None, hoa=None, treo=True, lo=-.36, hi=.15, a=1.):
    """Rèm vải nếp dọc treo khoen. buoc=(x, v): túm lại ở x, độ cao v (0 trên … 1 dưới). hoa: 'soc' | 'cham' | 'va' họa tiết."""
    rnd = g.rng(key)
    cuts = [0.]
    for _ in range(n):
        cuts.append(cuts[-1] + rnd.uniform(.7, 1.35))
    cuts = [q / cuts[-1] for q in cuts]
    vs = [i / 14 for i in range(15)]
    sway = [rnd.uniform(-1, 1) for _ in cuts]
    drop = [rnd.uniform(0, 1) for _ in cuts]

    def at(u, v):
        x_l, x_r = x0, x1
        if buoc:
            p = math.exp(-((v - buoc[1]) / .30) ** 2) if v < buoc[1] else .45 + .55 * math.exp(-((v - buoc[1]) / .16) ** 2)
            half = min(18, (x1 - x0) * .10)
            x_l, x_r = lerp(x0, buoc[0] - half, p), lerp(x1, buoc[0] + half, p)
        i = min(int(u * n), n - 1)
        return lerp(x_l, x_r, u) + sway[i] * 3. * v, lerp(y0, y1, v) + (drop[i] * 7 if v > .99 else 0) + (4 * math.sin(u * n * 6.283) if v < .01 and treo else 0)
    outline = L([at(q / 40, 0) for q in range(41)] + [at(1, v) for v in vs] + [at(q / 40, 1) for q in range(40, -1, -1)] + [at(0, v) for v in vs[::-1]])
    with g.clip(outline):
        g.c.drawPath(outline, g.paint(c, a))
        for u0, u1 in zip(cuts, cuts[1:]):
            m = 7
            peak = rnd.uniform(.34, .5)
            for j in range(m):
                q = (j + .5) / m
                t = 1 - abs(q - peak) / (peak if q < peak else 1 - peak)
                tone = lerp(lo, hi, t ** .85)
                ua, ub = lerp(u0, u1, j / m), lerp(u0, u1, (j + 1) / m) + .0025
                g.c.drawPath(L([at(ua, v) for v in vs] + [at(ub, v) for v in vs[::-1]]), g.paint(shade(c, tone), a))
        if hoa == 'soc':
            for q in (.10, .14, .84, .88, .92):
                g.line([at(i / 30, q) for i in range(31)], (y1 - y0) * .016, shade(c, .5), .45, cap='butt')
        elif hoa == 'cham':
            for _ in range(int((x1 - x0) * (y1 - y0) / 1700)):
                x, y = at(rnd.random(), rnd.random())
                g.ellipse(x, y, 4.6, 4.2, shade(c, .55), outline=False, shade_k=0, alpha=.5)
        elif hoa == 'va':
            for _ in range(4):
                u, v, w = rnd.uniform(.1, .8), rnd.uniform(.15, .8), rnd.uniform(26, 46)
                x, y = at(u, v)
                g.poly([(x, y), (x + w, y + rnd.uniform(-5, 5)), (x + w - 3, y + w), (x + 2, y + w + rnd.uniform(-4, 4))], rnd.choice(('#a9764f', '#7d8f7a', '#c0a566', '#7f8fa0')), outline=False, shade_k=0, alpha=.8)
        fill(g, outline, [('#0c0f16', .30), ('#0c0f16', 0.), ('#0c0f16', .26)], stops=[0, .16, 1])
        tex(g, outline, 'min', .8, .16, 'Overlay')
    if treo:
        g.line([(x0 - 6, y0 - 7), (x1 + 6, y0 - 7)], 7, '#8f979a')
        g.line([(x0 - 6, y0 - 9), (x1 + 6, y0 - 9)], 2, '#e4e8e6', .6)
        for i in range(n + 1):
            x = lerp(x0 + 5, x1 - 5, i / n)
            g.c.drawPath(O(x, y0 - 5, 5, 8), g.stroke_paint('#c9b27a', 2.4))
    if buoc:
        x, y = buoc[0], lerp(y0, y1, buoc[1])
        g.limb([(x - 21, y - 5), (x, y + 2), (x + 21, y - 4)], 13, 13, shade(c, .35), outline=False)
    return outline


def _chan(g, pts, cs, key='chăn', w=46, rot=-6.):
    """Chăn chắp mảnh phủ theo đường bao pts."""
    path, rnd = S(pts), g.rng(key)
    b = path.getBounds()
    with g.clip(path):
        g.c.drawPath(path, g.paint(cs[0]))
        with g.at(b.centerX(), b.centerY(), rot=rot):
            m = int(b.width() / w) + 3
            for j in range(-m // 2, m // 2 + 1):
                for i in range(-m // 2, m // 2 + 1):
                    q = shade(cs[(i * 3 + j * 5 + rnd.randrange(2)) % len(cs)], rnd.uniform(-.08, .08))
                    g.rect(i * w, j * w * .62, w - 1.5, w * .62 - 1.5, q, outline=False, shade_k=0)
        fill(g, path, [('#fff6e4', .22), ('#fff6e4', 0.), ('#0c0d14', .42)], stops=[0, .35, 1])
        for _ in range(5):
            x = rnd.uniform(b.left(), b.right())
            g.curve([(x, b.top()), (x + rnd.uniform(-16, 16), b.centerY()), (x + rnd.uniform(-24, 24), b.bottom())], rnd.uniform(4, 9), '#0e1016', .16)
    return path


def _tranh(g, x, y, w, h, i, rot=0.):
    """Tranh sáp trẻ con dán băng dính: nhà, tàu, mèo, cây, hai người. Không chữ."""
    with g.at(x, y, rot=rot):
        soft(g, R(3, 4, w, h), '#0a0c10', .35, 4)
        g.rect(0, 0, w, h, ('#efe9d8', '#f2ecd2', '#e8e6dc')[i % 3], outline=False, shade_k=0)
        k, i = w / 100, i % 5
        q = lambda pts, c, t=5.: g.line([(a * k, d * h / 70) for a, d in pts], t * k, c, .9)
        if i == 0:
            q([(22, 58), (22, 34), (46, 16), (70, 34), (70, 58), (22, 58)], '#b5483a')
            q([(40, 58), (40, 44), (52, 44), (52, 58)], '#4f6f8f', 4)
            g.ellipse(84 * k, 16 * k, 8 * k, 8 * k, '#e8b13c', outline=False, shade_k=0)
        elif i == 1:
            for a in (10, 40, 70):
                g.rect(a * k, 28 * k, 26 * k, 20 * k, ('#4f8f8a', '#d08a3a', '#4f8f8a')[a // 30], outline=False, shade_k=0)
                g.ellipse((a + 7) * k, 51 * k, 4 * k, 4 * k, '#3a3a40', outline=False, shade_k=0)
                g.ellipse((a + 20) * k, 51 * k, 4 * k, 4 * k, '#3a3a40', outline=False, shade_k=0)
            q([(4, 58), (96, 58)], '#5a5048', 3)
        elif i == 2:
            q([(50, 62), (50, 34)], '#8a5f3c', 7)
            for a, d in ((38, 28), (52, 18), (64, 30), (50, 32)):
                g.ellipse(a * k, d * k, 14 * k, 11 * k, '#6f9a50', outline=False, shade_k=0, alpha=.85)
        elif i == 3:
            for a, c in ((34, '#c0503e'), (62, '#4a6f9a')):
                g.c.drawPath(O(a * k, 20 * k, 8 * k, 8 * k), g.stroke_paint(c, 3.4 * k))
                q([(a, 28), (a, 46), (a - 8, 62)], c, 4)
                q([(a, 46), (a + 8, 62)], c, 4)
            q([(24, 40), (48, 36), (72, 40)], '#6a5a4a', 3.4)
        else:
            g.ellipse(50 * k, 42 * k, 22 * k, 15 * k, '#d79a54', outline=False, shade_k=0)
            g.ellipse(70 * k, 28 * k, 11 * k, 10 * k, '#d79a54', outline=False, shade_k=0)
            g.poly([(62 * k, 22 * k), (64 * k, 10 * k), (71 * k, 19 * k)], '#d79a54', outline=False, shade_k=0)
            g.poly([(72 * k, 19 * k), (79 * k, 11 * k), (79 * k, 24 * k)], '#d79a54', outline=False, shade_k=0)
            q([(28, 44), (14, 30), (18, 18)], '#d79a54', 5)
        g.rect(w * .38, -5, w * .24, 11, '#d8cfa8', outline=False, shade_k=0, alpha=.75)


def _giay(g, x, y, c, s=1., f=1):
    """Một chiếc giày/dép nhìn nghiêng, gót ở x."""
    contact(g, x + 18 * s * f, y, 25 * s, 4, .45)
    with g.at(x, y, scale=s * f, sy=s):
        fill(g, S([(-2, 0), (-3, -20), (10, -24), (17, -13), (34, -11), (40, -3), (38, 0)]), [shade(c, .16), shade(c, -.25)])
        g.line([(-2, 0), (38, 0)], 4, shade(c, -.6))
        g.line([(14, -15), (20, -9)], 2, '#e8e2d0', .7)


def _ngon(g, x, y, h=26, r=60, a=.8):
    """Ngọn đèn dầu/nến sống kèm quầng nhỏ."""
    flame(g, x, y, h, phase=x)
    g.glow(x, y - h * .5, r, '#ffd28a', a, core=.08)


def _front(c):
    """Bù độ tối lõi áp lên các lớp đứng trước nhân vật (độ sâu > 1)."""
    return tuple(min(255, round(v * 1.62)) for v in rgb(c))


def _leu(g, x, y, w, h, c, sang=None):
    """Lều vải thấp ở xa, có đèn bên trong."""
    contact(g, x, y, w * .55, 7, .4)
    fill(g, L([(x - w / 2, y), (x - w * .04, y - h), (x + w * .04, y - h), (x + w / 2, y)]), [shade(c, .12), shade(c, -.25)])
    door = L([(x - w * .16, y), (x, y - h * .80), (x + w * .17, y)])
    fill(g, door, [mix(sang, '#fff3d0', .35), sang] if sang else ['#22282b', '#2f3537'])
    for k in (-.34, .33):
        g.line([(x, y - h), (x + w * k, y)], 2.4, shade(c, -.4), .5)
    if sang:
        g.glow(x, y - h * .35, h * .95, sang, .6)


def _san_lat(g, c='#94a09d', key='sàn lát', step=140, vx=1000, y0=868, ron='#4c5856', lech=0., k=.12, a=.6):
    """Lát vuông trên sàn theo điểm tụ (vx, 520): hàng dày ở xa, thưa dần về máy; lech so le nửa viên."""
    rnd = g.rng(key)
    ys = [y0 + 10 * i + 2.2 * i * i for i in range(17)]
    for j, (p, q) in enumerate(zip(ys, ys[1:])):
        u, v, o = (p - 520) / 380, (q - 520) / 380, lech * (j % 2)
        for i in range(-int(2200 / step), int(2200 / step) + 1):
            g.poly([(vx + (i + o) * step * u, p), (vx + (i + 1 + o) * step * u, p), (vx + (i + 1 + o) * step * v, q), (vx + (i + o) * step * v, q)], shade(c, rnd.uniform(-k, k * .85)), outline=False, shade_k=0, alpha=a)
            g.line([(vx + (i + o) * step * u, p), (vx + (i + o) * step * v, q)], 2.2, ron, .5)
        g.line([(-500, p), (2420, p)], 2.2, ron, .5)


# ================================================================ HC-BG-023
@asset('HC-BG-023', 'Trong toa tàu thành phòng ngủ, rèm vải', era='WW3', basis='hư cấu: toa tàu điện hiện đại không thuộc hãng nào, người trú ngăn thành buồng ngủ bằng rèm và chăn', look='ww3_ga_dem')
def toa_ngu(b, den=True, ngoai='ga', chay=False, tranh=True):
    """Nhìn ngang lòng toa: buồng ngủ rèm vá bên trái, băng ghế trống giữa khung, cửa toa mở bên phải, buồng rèm kín có đèn đọc ở mép phải.
    Mark: 'ghe' ngồi được trên băng ghế (mặt ghế cao 86 so với sàn), 'cua' trước cửa mở.
    ngoai: 'ga' sân ga số 9 | 'dong' đồng trống ban ngày | 'dem' đồng đêm có trăng (hai kiểu sau cửa đóng, dùng cho tàu chạy); chay=True: cột và bụi lướt qua cửa sổ, tay nắm lắc.
    den=False: chỉ còn đèn đọc sau rèm; tranh=False: bỏ tranh trẻ con."""
    b.floor = 895
    b.mark('ghe', 880)
    b.mark('cua', 1330)
    vach, khung, cot = '#c3c6bb', '#59656a', '#d9a441'
    mo = ngoai == 'ga'
    LX, LY = 690, 430
    cua_so = [(-470, 300), (190, 430), (690, 440), (1530, 430), (2020, 380)]

    def tone(g, a=.62):
        if den:
            warm(g, LX, LY + 60, 620, AMBER, .42, sy=.9)
        warm(g, 1740, 600, 420, AMBER, .34)
        if ngoai == 'dong':
            falloff(g, 960, 520, 1700, '#0b1218', .30, inner=.3)
        else:
            falloff(g, 1040, 600, 1420, '#050a12', a, inner=.20, sy=.8)

    def outside(g):
        if ngoai == 'ga':
            _gach_men(g, -500, 2420, 200, 860, band=(520, 566), key='ngoài toa')
            fill(g, R(-500, 800, 2920, 120), ['#7f8b8a', '#a3aca8'])
            fill(g, R(-500, 796, 2920, 9), '#e2b44a')
            for x in (-420, 420, 1330, 2160):
                g.rect(x + 40, 160, 92, 660, '#8fa0a1', outline=False, shade_k=.2)
                fill(g, R(x + 40, 520, 92, 46), [CAM, '#a86f2e'])
                _so_chin(g, x + 86, 446, 38)
            _leu(g, 1262, 812, 190, 128, '#8fa6a4', '#ffb95e')
            _leu(g, 540, 812, 200, 118, '#b0a184', '#ffb95e')
            for x in (-200, 380, 980, 1330, 1900):                                # đèn khẩn cấp treo thấp, thấy được qua cửa
                g.line([(x, 160), (x, 420)], 3, '#3c474b')
                _ray(g, x, 470, 460, '#ffb04e', .62)
        else:
            day = ngoai == 'dong'
            g.vgrad(-500, -300, 2920, 1000, ['#cfe0ea', '#eef0e2', '#f6e6c4'] if day else ['#1a2947', '#35507c', '#6b83a0'], [0, .6, 1.])
            smoke_tex(g, R(-500, 180, 2920, 400), '#ffffff' if day else '#a8bcd8', .5, 2.4, sx=3.)
            if not day:
                g.ellipse(1010, 420, 24, 24, '#f6f3df', outline=False, shade_k=0)
                g.glow(1010, 420, 190, '#cfe0ff', .7)
            c = '#a9b06a' if day else '#3f5560'
            for i, (y, k) in enumerate(((566, .34), (590, .16), (622, 0.))):
                pts = [(x, y - 16 * math.sin(x * .004 + i * 2.1) - 7 * math.sin(x * .011 + i)) for x in range(-520, 2441, 80)]
                fill(g, S([*pts, (2440, 1000), (-520, 1000)]), [mix(c, '#dfe3d6' if day else '#6b83a0', k), shade(c, -.12)])
            for i in range(9):
                foliage(g, -430 + i * 330 + (i * 97) % 120, 570, 54 + (i * 31) % 40, 22, '#7f9a5a' if day else '#33485a', f'xa{i}', 24, 12)

    def lamps_out(g):
        for x in (-200, 380, 980, 1330, 1900):
            g.rect(x - 46, 418, 92, 13, '#ffedbe', outline=False, r=6, shade_k=0)
            g.glow(x, 426, 170, '#ffa845', .8, core=.05)
            g.glow(x, 640, 300, '#ff9a3c', .22)

    def passing(g):
        """Cột điện, bụi cây lướt qua cửa sổ khi tàu chạy."""
        v = g.t * 900.
        c = '#6d665a' if ngoai == 'dong' else '#1c2838'
        for i in range(3):
            x = 2500 - (v + i * 1100) % 3300
            g.line([(x, 250), (x, 760)], 13, c)
            g.line([(x - 46, 300), (x + 46, 300)], 7, c)
        for i in range(6):
            x = 2600 - (v * 1.25 + i * 620) % 3720
            g.glow(x, 700, 150, g.shift('#8a9a5e' if ngoai == 'dong' else '#1c2c36'), .85, 'SrcOver', sy=.55)

    def wall(g):
        """Vỏ trong của toa: vách kem, cửa sổ bo góc, khung cửa đôi, hộc trần nghiêng."""
        glass = [R(x, 392, w, 214, 30) for x, w in cua_so]
        face = cut(R(-500, -300, 2920, 1180), *glass)
        cx = 1330
        if mo:
            face = cut(face, R(cx - 128, 344, 256, 530, 10))
        fill(g, face, [shade(vach, .10), vach, shade(vach, -.20)], (0, 200), (0, 880), [0, .5, 1])
        tex(g, face, 'dat', 2.4, .16, 'SoftLight')
        tex(g, face, 'xuoc', 1.6, .15, 'Overlay')
        for x in (150, 660, 1150, 1510, 1990):                                    # khe nối tấm vách
            g.line([(x, 320), (x, 860)], 2.6, shade(vach, -.5), .5)
            g.line([(x + 3, 320), (x + 3, 860)], 1.6, '#fbf8ec', .4)
        for (x, w), q in zip(cua_so, glass):                                      # gioăng, viền nhôm, kính hắt
            g.c.drawPath(q, g.stroke_paint('#e6e9e2', 17))
            g.c.drawPath(q, g.stroke_paint('#2b3337', 9))
            with g.clip(q):
                g.poly([(x + w * .10, 606), (x + w * .30, 392), (x + w * .42, 392), (x + w * .22, 606)], '#eaf6ff', outline=False, shade_k=0, alpha=.10)
                g.poly([(x + w * .46, 606), (x + w * .66, 392), (x + w * .69, 392), (x + w * .49, 606)], '#eaf6ff', outline=False, shade_k=0, alpha=.09)
                soft(g, R(x - 10, 386, w + 20, 22), '#0a0e14', .5, 8)
        for dx in (0, 1330 * -1):                                                # cửa đôi: trái đóng, phải mở
            c0 = cx + dx
            g.rect(c0 - 166, 306, 332, 36, shade(khung, .12), outline=False, r=6)
            for q in (-150, 132):
                g.rect(c0 + q, 340, 18, 532, shade(khung, .28), outline=False)
            if mo and dx == 0:
                for q, k in ((-132, 1), (108, -1)):                                # mép hai cánh còn ló khỏi hộc
                    fill(g, R(c0 + q, 344, 24, 528), [shade('#cfd3c8', -.05), shade('#cfd3c8', -.30)], (c0 + q, 0), (c0 + q + 24 * k, 0))
                    g.line([(c0 + (q + 24 if k > 0 else q), 346), (c0 + (q + 24 if k > 0 else q), 870)], 7, '#23292c')
                g.rect(c0 - 130, 868, 260, 9, '#e2b44a', outline=False, shade_k=0)
            else:
                fill(g, R(c0 - 132, 344, 264, 530), ['#d3d7cc', '#a9aea6'])
                for q in (-120, 10):
                    g.rect(c0 + q, 392, 110, 260, '#2b3337', outline=False, r=20, shade_k=0)
                    fill(g, R(c0 + q + 7, 399, 96, 246, 16), ['#8fb0c0', '#d7dccb'] if ngoai == 'dong' else ['#1d2a3a', '#31465c'])
                g.line([(c0, 344), (c0, 874)], 8, '#23292c')
            g.ellipse(c0 - 72, 324, 7, 7, '#ff9a3c' if mo and dx == 0 else '#5c4a3a', outline=False, shade_k=0)
        fill(g, L([(-500, 306), (2420, 306), (2420, 214), (-500, 214)]), [shade(vach, .20), shade(vach, -.16)], (0, 214), (0, 306))        # hộc nghiêng trên cửa sổ
        g.line([(-500, 306), (2420, 306)], 5, shade(vach, -.5), .7)
        g.line([(-500, 214), (2420, 214)], 4, shade(vach, -.4), .6)
        for i in range(13):                                                      # khung quảng cáo cũ, nay dán tranh trẻ con
            x = -470 + i * 225
            g.rect(x, 226, 196, 70, shade(khung, .30), outline=False, r=3, shade_k=0)
            g.rect(x + 5, 231, 186, 60, '#d9dcd2', outline=False, shade_k=0)
        if tranh:
            for i in range(13):
                x = -470 + i * 225
                if i % 6 != 4:
                    _tranh(g, x + 50 + (i * 37) % 50, 233, 80, 56, i, (i * 53) % 9 - 4)
            for x, y, i, r in ((672, 616, 0, -3), (1126, 470, 4, 2), (1126, 556, 3, -4), (164, 640, 1, 3)):
                _tranh(g, x, y, 60 if x > 1000 else 90, 46 if x > 1000 else 64, i, r)
        tone(g, .50)

    def ceiling(g):
        """Trần cong chạy về phía máy, hai dải đèn đã tắt, khe gió, dây đèn pin mắc tạm."""
        fill(g, R(-500, -300, 2920, 516), ['#8d948e', '#b3b8ae', '#d2d4c8'], stops=[0, .5, 1])
        for y0, y1, c in ((60, 96, '#8b9390'), (-150, -96, '#8b9390')):
            fill(g, R(-500, y0, 2920, y1 - y0), [shade(c, .15), shade(c, -.2)])
            for x in range(-480, 2420, 330):
                g.rect(x, y0 + 7, 300, y1 - y0 - 14, '#eef6f2' if ngoai == 'dong' else '#a5aeaa', outline=False, r=5, shade_k=0)
        for x in range(-470, 2420, 60):
            for y in (134, 150, 166):
                g.line([(x, y), (x + 38, y)], 4, '#6f7773', .8)
        tex(g, R(-500, -300, 2920, 516), 'dat', 2.2, .22, 'SoftLight')
        if den:
            warm(g, LX, 330, 560, AMBER, .36)
        falloff(g, 1000, 420, 1300, '#050a12', .66 if ngoai != 'dong' else .3, inner=.12)

    def seats(g):
        """Băng ghế bọc nỉ, chân ghế có khe sưởi, đệm chăn trải thành giường."""
        vai = '#3f7f86'
        for x0, x1 in ((-480, -190), (180, 1150), (1520, 2420)):
            contact(g, (x0 + x1) / 2, 874, (x1 - x0) * .52, 13, .5)
            fill(g, R(x0, 822, x1 - x0, 50), ['#7f8885', '#535c5c'])                 # hộp sưởi dưới ghế
            for x in range(int(x0) + 16, int(x1) - 20, 17):
                g.line([(x, 836), (x, 860)], 4, '#30383a', .8)
            n = max(1, round((x1 - x0) / 97))
            for i in range(n):                                                    # từng chỗ ngồi: tựa và mặt ghế
                x, w = lerp(x0, x1, i / n), (x1 - x0) / n
                fill(g, R(x + 2, 640, w - 4, 142, 16), [shade(vai, .18), vai, shade(vai, -.34)])
                fill(g, S([(x + 3, 782), (x + w * .5, 772), (x + w - 3, 782), (x + w + 1, 812), (x + w * .5, 818), (x - 1, 812)]), [shade(vai, .26), shade(vai, .02)])
                for q in range(6):
                    for p in range(3):
                        g.ellipse(x + 14 + p * (w - 28) / 2 + (q % 2) * 8 - 4, 658 + q * 19, 2.6, 2.6, '#e0a552', outline=False, shade_k=0, alpha=.55)
            fill(g, R(x0, 808, x1 - x0, 17, 6), [shade(vai, -.10), shade(vai, -.5)])
            g.line([(x0, 636), (x1, 636)], 7, '#8b9492')
            g.line([(x0, 634), (x1, 634)], 2, '#eef1ea', .6)
        # giường bên trái: đệm, gối, chăn chắp; người ngủ chỉ thấy khối chăn và mái tóc
        fill(g, R(206, 762, 452, 44, 15), ['#d8cfb8', '#a89d86'])
        g.line([(214, 786), (650, 786)], 2.4, '#8a806c', .7)
        fill(g, S([(528, 768), (536, 728), (572, 708), (622, 710), (650, 734), (652, 768)]), ['#f6efe0', '#c2baa8'])
        g.curve([(556, 724), (590, 732), (630, 724)], 3, '#a39a86', .7)
        fill(g, S([(536, 758), (534, 730), (556, 712), (586, 718), (596, 742), (584, 764)]), ['#4a3a34', '#2c2422'])      # mái tóc ló khỏi chăn
        chan = [(226, 790), (244, 742), (300, 726), (372, 720), (430, 696), (500, 692), (556, 726), (566, 768), (558, 812), (430, 818), (300, 820)]
        _chan(g, chan, ['#b9674c', '#5f8f94', '#d8b877', '#7a8f6a', '#c98f7a'], 'chăn trái', 44)
        g.curve([(500, 692), (556, 726), (566, 768)], 9, '#efe3cc', .9)
        for q in (-1, 1):                                                        # thỏ bông ngồi cuối giường
            g.limb([(404 + q * 8, 662), (404 + q * 11, 640), (404 + q * 14, 624)], 11, 8, '#d9cbb4', outline=False)
        g.ellipse(404, 672, 19, 17, '#d9cbb4', outline=False)
        g.ellipse(404, 700, 22, 21, '#cbbba2', outline=False)
        for q in (-6, 7):
            g.ellipse(404 + q, 669, 2.4, 2.8, '#2a2422', outline=False, shade_k=0)
        # chăn gấp và gối ôm ở đầu ghế giữa
        for i, c in enumerate(('#7d97a6', '#c3a068', '#a8604c')):
            fill(g, R(1046 - i * 3, 778 - i * 21, 88 + i * 4, 23, 9), [shade(c, .22), shade(c, -.24)])
            g.line([(1050, 789 - i * 21), (1130, 789 - i * 21)], 2, shade(c, -.5), .5)
        tone(g, .46)

    def curtains(g):
        """Rèm hai buồng: trái buộc túm, phải khép kín có đèn đọc phía sau."""
        _rem(g, 150, 470, 352, 826, '#c08a4c', 'rèm trái', 8, buoc=(182, .56), hoa='soc')
        _rem(g, 648, 684, 352, 826, '#c08a4c', 'rèm trái b', 2, hoa='soc')
        _rem(g, 1516, 1760, 352, 838, '#7f98a4', 'rèm phải', 7, hoa='va')
        _rem(g, 1752, 2010, 352, 838, '#a9654e', 'rèm phải b', 7, hoa='cham')
        _rem(g, 2060, 2420, 352, 838, '#8f9a72', 'rèm phải c', 9, hoa='soc')
        _rem(g, -480, -170, 352, 838, '#8f9a72', 'rèm trái c', 8)
        tone(g, .44)

    def reading(g):
        """Đèn đọc sau rèm phải: vải sáng từ bên trong, hắt bóng một người ngồi đọc."""
        k = 1 - .05 * (.5 + .5 * math.sin(g.t * 1.3))
        g.glow(1700, 620, 300, '#ffb861', .66 * k, sy=1.1)
        g.glow(1690, 610, 120, '#ffe3a8', .55 * k)
        c = '#2a1c1a'
        for path, w in ((O(1776, 636, 30, 34), 3.5), (S([(1734, 812), (1744, 706), (1776, 676), (1816, 710), (1836, 812)]), 4.5),
                        (S([(1752, 712), (1722, 742), (1694, 734), (1692, 722), (1722, 722), (1756, 694)]), 4.), (L([(1668, 700), (1706, 712), (1702, 752), (1664, 738)]), 3.)):
            g.c.drawPath(path, g.paint(c, .46, w))

    def rails(g):
        """Tay vịn dọc ngang và móc treo đồ ở độ sâu gần mặt diễn."""
        for x in (-172, 140, 690, 1160, 1500, 2030):
            contact(g, x, 878, 20, 5, .4)
            fill(g, R(x - 8, -300, 16, 1176), [shade(cot, .30), cot, shade(cot, -.5)], (x - 8, 0), (x + 8, 0), [0, .35, 1])
            g.rect(x - 13, 866, 26, 12, '#7d8685', outline=False, r=4)
        g.line([(-500, 336), (2420, 336)], 13, shade(cot, -.35))
        g.line([(-500, 334), (2420, 334)], 9, cot)
        g.line([(-500, 331), (2420, 331)], 2.4, '#fff0c4', .7)
        for x in (-172, 140, 690, 1160, 1500, 2030):
            g.ellipse(x, 336, 14, 14, shade(cot, -.15), outline=False)
        tone(g, .40)

    def hanging(g):
        """Tay nắm đu đưa, tất và áo trẻ con phơi trên tay vịn, đèn bão."""
        k = 3.4 if chay else .9
        for i, x in enumerate((776, 850, 924, 1218, 1290, 1372, 1444)):
            with g.at(x, 336, rot=k * math.sin(g.t * (2.1 if chay else .9) + i * .4)):
                g.rect(-6, -7, 12, 40, '#4b565b', outline=False, r=3, shade_k=0)
                g.c.drawPath(L([(0, 32), (-19, 66), (19, 66)]), g.stroke_paint('#e9e4d2', 7))
        for i, (x, c) in enumerate(((1000, '#c9b38a'), (1034, '#8fb0b0'), (1068, '#8fb0b0'))):
            with g.at(x, 340, rot=k * .8 * math.sin(g.t * 1.1 + i)):
                g.rect(-3, -8, 6, 15, '#a87f4a', outline=False, shade_k=0)
                g.poly([(-8, 4), (8, 4), (8, 36), (22, 48), (16, 58), (-6, 46)], c, outline=False, shade_k=.12)
                g.line([(-8, 9), (8, 9)], 4, shade(c, .5), .8)
        with g.at(1108, 340, rot=k * .6 * math.sin(g.t * .9 + 2)):
            g.poly([(-22, 0), (-8, 2), (0, 8), (8, 2), (22, 0), (40, 24), (29, 34), (22, 24), (22, 70), (-22, 70), (-22, 24), (-29, 34), (-40, 24)], '#c9745a', outline=False, shade_k=.14)
            for q in (30, 44, 58):
                g.line([(-21, q), (21, q)], 4, '#efe3cc', .75)

    def lamp(g):
        with g.at(LX, 352, rot=(2.6 if chay else .8) * math.sin(g.t * .8)):
            g.line([(0, -8), (0, 34)], 3, '#2b3337')
            g.c.drawPath(O(0, 50, 20, 22), g.stroke_paint('#3f4a4e', 4))
            g.rect(-17, 48, 34, 10, '#6f7b7f', outline=False, r=3)
            g.rect(-14, 58, 28, 42, '#ffe9b4' if den else '#a5aca8', outline=False, r=6, shade_k=0)
            g.rect(-20, 98, 40, 15, '#6f7b7f', outline=False, r=4)
            for q in (-14, 0, 14):
                g.line([(q, 58), (q, 98)], 2.2, '#4c575b', .9)
        if den:
            g.glow(LX, LY, 150, '#ffc873', .85, core=.06)

    def floor(g):
        """Sàn toa trải thảm, giày xếp hàng ở cửa, đồ chơi, ca nước."""
        base = R(-500, 868, 2920, 540)
        fill(g, base, ['#6f7a78', '#828c88', '#6c7674'], stops=[0, .3, 1])
        for i in range(-24, 25):
            g.line([(960 + i * 170 * .93, 868), (960 + i * 170 * 2.25, 1408)], 2.2, '#4a5452', .4)
        for i in range(9):
            g.line([(-500, 884 + i * 10 + i * i * 6), (2420, 884 + i * 10 + i * i * 6)], 2, '#4a5452', .35)
        tex(g, base, 'min', 1.3, .22, 'Overlay')
        tex(g, base, 'dat', 2.2, .3, 'SoftLight', sx=2)
        soft(g, R(-500, 862, 2920, 20), '#0a0e12', .55, 8)
        rug = [(560, 884), (1120, 884), (1190, 960), (510, 960)]                   # thảm vải bện
        soft(g, L([(x, y + 7) for x, y in rug]), '#0a0c10', .4, 8)
        with g.clip(L(rug)):
            for i, c in enumerate(('#a85f48', '#d3b277', '#5f8a8c', '#c98f6a', '#6f7f5f', '#a85f48', '#d3b277')):
                g.rect(480, 884 + i * 11.4, 740, 12, c, outline=False, shade_k=0)
            for i in range(80):
                g.line([(500 + i * 9, 882), (470 + i * 9.8, 962)], 1.5, '#2a2420', .25)
        for i in range(22):
            x = 512 + i * 32
            g.line([(x, 960), (x - 2, 971)], 3, '#d3b277', .8)
        for x, c, s, f in ((1470, '#b08a68', .95, 1), (1482, '#b08a68', .95, 1), (1424, '#e07a68', .66, 1), (1536, '#86a8ba', 1., 1), (1590, '#f0c860', .66, 1)):
            _giay(g, x + 8, 886 + (x % 7) * 1.4, c, s, f)
        for x, y, c in ((1010, 890, '#b9674c'), (1044, 892, '#5f8f94'), (1027, 866, '#d8b877')):         # khối gỗ đồ chơi
            contact(g, x, y, 22, 4, .4)
            g.rect(x - 16, y - 27, 32, 27, c, outline=False, r=3)
        if den:
            pool(g, LX + 60, 912, 520, 64, AMBER, .5)
        if ngoai == 'ga':
            pool(g, 1330, 888, 230, 34, AMBER, .5)
        falloff(g, 1040, 880, 1350, '#050a12', .50 if ngoai != 'dong' else .3, inner=.18, sy=.55)

    def near(g):
        _rem(g, -480, 86, -300, 1400, _front('#a9654e'), 'rèm gần', 6, treo=False)
        g.line([(2010, -300), (2010, 1400)], 58, _front('#d9a441'))

    b.layer(.46, outside)
    if mo:
        b.layer(.465, _tu_sang(lamps_out), live=True)
    if chay and ngoai != 'ga':
        b.layer(.47, passing, live=True)
    b.layer(.84, wall)
    b.layer(.86, ceiling)
    b.layer(.90, seats)
    b.layer(.92, curtains)
    b.layer(.925, reading, live=True)
    b.layer(.95, rails)
    b.layer(.955, hanging, live=True)
    b.layer(.96, _tu_sang(lamp), live=True)
    b.layer(1., floor)
    b.layer(1.6, near, blur=11)
    if den:
        b.light(LX, LY, 520, AMBER, .46, flicker=.06, depth=.96)
        b.light(LX + 80, 700, 620, AMBER, .16, flicker=.06)
    b.light(1712, 640, 330, AMBER, .26, flicker=.04, depth=.93)
    if mo:
        b.light(1330, 640, 420, '#ff9a3c', .22, flicker=.03, depth=.6)


# ================================================================ HC-BG-024
@asset('HC-BG-024', 'Cầu thang lên cửa ga, ánh ngày trên đầu', era='WW3', basis='hư cấu: lối ra ga ngầm hiện đại, hai nhịp thang có chiếu nghỉ, cửa xếp kéo hé; chậu cây trồng trong lon là đồ của người trú', look='ww3_ga_dem')
def cau_thang(b, troi='ngay', cua='he', cay=True):
    """Nhìn thẳng lên hai nhịp thang tới ô trời sáng. Mark 'chan' ở chân thang (sàn); mark 'giua' trên chiếu nghỉ giữa thang: phải truyền y của mốc và scale≈.78
    để người nhỏ dần theo phối cảnh. troi: 'ngay' | 'chieu' | 'dem'. cua: 'he' cửa xếp mở một nửa | 'mo' mở hết | 'dong' khép, chỉ còn khe sáng.
    cay=False: bỏ các lon cây trên chiếu nghỉ."""
    b.floor = 895
    P, D = Persp(1000, 520, 900), 2060.
    RISE, RUN, HALF = 33., 59., 520.
    sc = lambda z: 1 / (1 + z / D)
    Z0, Z1 = 120., 120. + 8 * RUN                                                 # chân thang, đầu nhịp một
    Z2 = Z1 + 300.                                                                # hết chiếu nghỉ
    Z3, YL, YT = Z2 + 16 * RUN, 8 * RISE, 24 * RISE
    b.mark('chan', 720)
    b.mark('giua', 1000, round(P(0, YL, sc((Z1 + Z2) / 2))[1] + 1))
    sky_c = dict(ngay=['#9cc9e4', '#d9edf2', '#fff6de'], chieu=['#c9a98e', '#ffd9a0', '#ffeecb'], dem=['#22365c', '#4a6890', '#8aa6c0'])[troi]
    ray_c = dict(ngay='#fff4da', chieu='#ffd79a', dem='#9dc3ff')[troi]
    power = dict(ngay=1., chieu=.95, dem=.45)[troi] * dict(he=.92, mo=1., dong=.35)[cua]
    x_l, y_l = P(-HALF, YT, sc(Z3))
    x_r = P(HALF, YT, sc(Z3))[0]
    TOP = P(0, YT + 430, sc(Z3))[1]                                               # mép trên ô cửa

    def slope(z, up=0.):
        """Độ cao mũi bậc tại z (cho tay vịn, dải màu chạy theo thang)."""
        if z <= Z1:
            return RISE * max(0., (z - Z0) / RUN) + up
        return YL + max(0., (z - Z2) / RUN) * RISE + up

    def lum(z, up=0.):
        """Ánh ngày tắt dần từ ô cửa xuống chân thang."""
        return clamp((z - 80) / (Z3 - 80)) ** 1.15 * power

    def lit(c, k):
        return mix(shade(c, -.46 + .40 * k), ray_c, clamp(k * .62))

    def sky(g):
        g.vgrad(-300, -120, 2520, 460, sky_c)
        for x, y, r, a in ((840, 120, 120, .8), (1010, 90, 150, .6), (1180, 170, 130, .75)):
            g.glow(x, y, r, '#ffffff', a * (.9 if troi != 'dem' else .25), 'SrcOver', sy=.42)
        house = mix(sky_c[1], '#5d7486', .52)
        for x, w, h in ((700, 150, 150), (862, 74, 92), (1090, 96, 120), (1200, 150, 176)):       # mái phố nhìn từ dưới lên
            g.rect(x, 330 - h, w, h + 40, shade(house, -.06 if h > 130 else .10), outline=False, shade_k=.10)
            for i in range(int(w / 26)):
                for j in range(int(h / 34)):
                    g.rect(x + 9 + i * 26, 340 - h + j * 34, 11, 17, shade(house, -.28), outline=False, shade_k=0)
        g.vgrad(-300, 338, 2520, 440, [shade(house, .16), shade(house, -.22)])       # mặt phố ngang tầm mắt, lộ ra khi máy nhìn cao
        q = mix('#4d6040', sky_c[1], .18)
        g.curve([(1236, 360), (1222, 220), (1150, 140), (1060, 118)], 9, shade(q, -.3))
        g.curve([(1222, 220), (1190, 100)], 6, shade(q, -.3))
        rnd = g.rng('lá trời')
        sway = 3 * math.sin(g.t * .9)
        for i in range(46):
            u = rnd.random()
            x, y = lerp(1040, 1270, u) + rnd.uniform(-22, 22), lerp(112, 176, u) - 40 * math.sin(u * 3.1) + rnd.uniform(-34, 34)
            g.ellipse(x + sway * (.4 + u * .6), y, 13, 8, shade(q, rnd.uniform(-.1, .38)), outline=False, shade_k=0, rot=rnd.uniform(-60, 60))

    def step(g, i, z, y, c):
        """Mặt đứng, mặt bậc và mũi bậc thứ i đặt tại độ sâu z, cao từ y."""
        a, d = sc(z), sc(z + RUN)
        k = lum(z)
        rnd = g.rng(f'bậc{i}')
        q0, q1 = P(-HALF, y, a), P(HALF, y + RISE, a)
        fill(g, R(q0[0], q1[1], q1[0] - q0[0], q0[1] - q1[1] + 1), [lit(shade(c, -.20), k * .62), lit(shade(c, -.40), k * .42)])
        n = 8
        if P.fy - P.vy - y - RISE > 0:                                             # còn dưới tầm mắt: thấy mặt bậc
            for j in range(n):
                X0, X1 = lerp(-HALF, HALF, j / n), lerp(-HALF, HALF, (j + 1) / n)
                g.poly([P(X0, y + RISE, a), P(X1, y + RISE, a), P(X1, y + RISE, d), P(X0, y + RISE, d)], lit(shade(c, rnd.uniform(-.05, .08)), min(1., k * 1.15 + .10)), outline=False, shade_k=0)
        for j in range(1, n):
            x = lerp(q0[0], q1[0], j / n)
            g.line([(x, q1[1]), (x, q0[1])], 1.6 * a, '#0f1a20', .35)
        g.line([q1, (q0[0], q1[1])], max(1.6, 5.2 * a), mix(lit('#cfd8d6', k), ray_c, .15 + .5 * k), .95, cap='butt')      # mũi bậc bắt sáng
        g.line([(q0[0], q1[1] + 5 * a), (q1[0], q1[1] + 5 * a)], 3.4 * a, '#0c151a', .42, cap='butt')
        if y < 40 or abs(y - YL) < 40:
            g.line([(q0[0], q1[1] - .5), (q1[0], q1[1] - .5)], 5 * a, '#e2b44a', .75, cap='butt')           # sơn vàng bậc đầu nhịp

    def side(g, z0, z1, n, ceil=True):
        """Hai vách ốp gạch chạy theo thang, dải màu tuyến, trần."""
        zs = P.depth(sc(z1), sc(z0), n)
        for s1, s0 in zip(zs, zs[1:]):                                            # s1 xa, s0 gần
            za, zb = D * (1 / s0 - 1), D * (1 / s1 - 1)
            k = lum((za + zb) / 2)
            for sg in (-1, 1):
                rnd = g.rng(f'vách{sg}{za:.0f}')
                X = sg * HALF
                ya, yb = slope(za), slope(zb)
                top_a, top_b = 900 + 390 * (za - Z0) / (Z3 - Z0), 900 + 390 * (zb - Z0) / (Z3 - Z0)
                m = 12
                for j in range(m):
                    a0, a1, b0, b1 = lerp(ya, top_a, j / m), lerp(ya, top_a, (j + 1) / m), lerp(yb, top_b, j / m), lerp(yb, top_b, (j + 1) / m)
                    band = j == 4
                    c = CAM if band else shade(GACH, rnd.uniform(-.09, .09))
                    hug = k * (.95 if sg < 0 else .72) * (1.08 - .5 * abs(j / m - .45))
                    q = [P(X, a0, s0), P(X, a1, s0), P(X, b1, s1), P(X, b0, s1)]
                    g.poly(q, lit(c, hug), outline=False, shade_k=0)
                    g.line([q[0], q[1], q[2]], max(.8, 2. * s0), '#1a262b', .30)
            top_a, top_b = 900 + 390 * (za - Z0) / (Z3 - Z0), 900 + 390 * (zb - Z0) / (Z3 - Z0)
            g.poly([P(-HALF, top_a, s0), P(HALF, top_a, s0), P(HALF, top_b, s1), P(-HALF, top_b, s1)], lit('#7f8b8c', k * .8), outline=False, shade_k=0)

    def rail(g, z0, z1):
        """Tay vịn hai bên theo dốc thang."""
        n = 26
        for sg in (-1, 1):
            X = sg * (HALF - 26)
            zz = [lerp(z0, z1, i / n) for i in range(n + 1)]
            for z in zz[1::4]:
                a = P(X, slope(z, 176), sc(z))
                g.line([a, P(X + sg * 26, slope(z, 160), sc(z))], 6 * sc(z), '#2b363b')
            for up, w, dy, c, kk in ((0, 19, 0, '#56646a', .5), (1, 8, -3.5, '#b9c4c4', 1.)):        # thân tối trước, vệt sáng đè lên sau
                for za, zb in zip(zz, zz[1:]):
                    s, k = sc(za), lum(za)
                    p, q = P(X, slope(za, 176), s), P(X, slope(zb, 176), sc(zb))
                    g.line([(p[0], p[1] + dy * s), (q[0], q[1] + dy * s)], w * s, mix(lit(c, k * kk), ray_c, .5 * k * up))

    def upper(g):
        """Nhịp trên, khung cửa và cửa xếp; phần dưới kéo dài ra sau chiếu nghỉ để máy trượt không hở."""
        s = sc(Z3)
        frame = cut(R(300, -400, 1400, 1100), R(x_l, TOP, x_r - x_l, y_l - TOP + 2))
        fill(g, frame, [lit('#7f8b8c', .35), lit('#7f8b8c', .8)], (0, -100), (0, 300))
        side(g, Z2 - 40, Z3, 9)
        for i in range(15, -1, -1):
            step(g, 8 + i, Z2 + i * RUN, YL + i * RISE, '#9aa6a5')
        xa, xb = P(-HALF, 0, sc(Z2))[0], P(HALF, 0, sc(Z2))[0]
        g.rect(xa - 60, P(0, YL, sc(Z2))[1], xb - xa + 120, 90, '#39464b', outline=False, shade_k=0)
        for q in ((x_l, TOP, x_l, y_l), (x_r, TOP, x_r, y_l), (x_l, TOP, x_r, TOP)):       # khung ô cửa bắt sáng
            g.line([q[:2], q[2:]], 11 * s, mix('#8a9798', ray_c, .45))
            g.line([q[:2], q[2:]], 4 * s, ray_c, .9 * power)
        if cua != 'mo':                                                          # cửa xếp mắt cáo dồn sang phải
            w = (x_r - x_l) * (.36 if cua == 'he' else .92)
            m = 6 if cua == 'he' else 14
            for i in range(m + 1):
                x = x_r - w * i / m
                g.line([(x, TOP), (x, y_l)], 3.4, '#33424a')
                if i < m:
                    e = w / m
                    for j in range(7):
                        y0, y1 = lerp(TOP, y_l, j / 7), lerp(TOP, y_l, (j + 1) / 7)
                        g.line([(x, y0), (x - e, y1)], 2, '#3f5058', .9)
                        g.line([(x - e, y0), (x, y1)], 2, '#3f5058', .9)
        rail(g, Z2, Z3 - 30)
        rnd = g.rng('lá trên bậc')
        for _ in range(34):                                                      # lá khô đọng trên mũi bậc
            i = rnd.randrange(2, 16)
            x, y = P(rnd.uniform(-HALF, HALF) * .92, YL + (i + 1) * RISE, sc(Z2 + i * RUN))
            g.ellipse(x, y - 2, 6, 3, rnd.choice(('#c98a44', '#b57e3e', '#d8ac62')), outline=False, shade_k=0, rot=rnd.uniform(-30, 30))
        x, y = P(236, YL + 5 * RISE, sc(Z2 + 4 * RUN))                            # chim sẻ đậu mũi bậc
        for q in (-2, 4):
            g.line([(x + q, y - 8), (x + q - 1, y)], 1.8, '#4a3a30')
        g.poly([(x + 8, y - 15), (x + 30, y - 24), (x + 27, y - 16), (x + 11, y - 8)], '#4a3a30', outline=False, shade_k=0)
        g.ellipse(x, y - 14, 15, 10, '#7a6450', outline=False, rot=-18)
        g.ellipse(x - 2, y - 10, 10, 6, '#cfc0a6', outline=False, shade_k=0, rot=-18)
        g.ellipse(x - 12, y - 25, 8, 8, '#6a5242', outline=False)
        g.poly([(x - 19, y - 27), (x - 27, y - 24), (x - 19, y - 22)], '#d9a94e', outline=False, shade_k=0)
        g.ellipse(x - 14, y - 27, 1.6, 1.8, '#17120f', outline=False, shade_k=0)
        g.glow(1000, (TOP + y_l) / 2, 520, ray_c, .34 * power)

    def lower(g):
        """Tường quanh miệng thang, vách và nhịp dưới, chiếu nghỉ."""
        xa, xb = P(-HALF, 0, sc(Z0))[0], P(HALF, 0, sc(Z0))[0]
        yt = P(0, 900, sc(Z0))[1]
        mouth_ = R(xa, yt, xb - xa, 1000)
        _gach_men(g, -500, 2420, -300, 884, band=(520, 566), key='miệng thang', path=cut(R(-500, -300, 2920, 1184), mouth_))
        falloff(g, 1000, 420, 1600, '#060d13', .58, inner=.24, sy=.9)
        warm(g, 1000, 260, 900, ray_c, .24 * power, sy=.9)
        side(g, Z0, Z2, 7)
        g.poly([P(-HALF, YL, sc(Z1)), P(HALF, YL, sc(Z1)), P(HALF, YL, sc(Z2)), P(-HALF, YL, sc(Z2))], lit('#aab5b2', .72 * power), outline=False, shade_k=0)
        for j in range(1, 10):
            X = lerp(-HALF, HALF, j / 10)
            g.line([P(X, YL, sc(Z1)), P(X, YL, sc(Z2))], 1.5, '#1a262b', .35)
        for i in range(7, -1, -1):
            step(g, i, Z0 + i * RUN, i * RISE, '#98a4a3')
        rail(g, 60, Z2)
        warm(g, 1000, 300, 640, ray_c, .26 * power, sy=.8)
        for x in (xa, xb):                                                       # nẹp inox quanh miệng thang
            g.line([(x, yt), (x, 886)], 17, '#4c5a60')
            g.line([(x + (5 if x < 1000 else -5), yt), (x + (5 if x < 1000 else -5), 886)], 5, mix('#b7c4c6', ray_c, .5 * power))
        g.line([(xa, yt), (xb, yt)], 17, '#4c5a60')
        g.line([(xa, yt + 5), (xb, yt + 5)], 5, mix('#b7c4c6', ray_c, .5 * power))

    def things(g):
        """Biển lối ra, bảng giấy nhắn, xe đẩy, bình nước ở hai bên miệng thang."""
        g.rect(1560, 330, 320, 112, '#22343b', outline=False, r=8)                # biển hộp: đĩa số 9, bậc thang, mũi tên lên
        g.c.drawPath(R(1560, 330, 320, 112, 8), g.stroke_paint('#7f8e92', 5))
        _so_chin(g, 1616, 386, 38)
        g.line([(1684, 416), (1702, 416), (1702, 400), (1720, 400), (1720, 384), (1738, 384), (1738, 368), (1756, 368), (1756, 352), (1774, 352)], 7, '#f3ead2')
        g.line([(1826, 414), (1826, 360)], 9, '#ffb84e')
        g.line([(1804, 382), (1826, 356), (1848, 382)], 9, '#ffb84e')
        for x in (1590, 1850):
            g.line([(x, 330), (x, -300)], 6, '#4c5a60')
        g.rect(96, 330, 330, 250, '#6b5a45', outline=False, r=5)                  # bảng nhắn tin: ảnh, giấy chỉ có vạch
        fill(g, R(106, 340, 310, 230), ['#b08d5e', '#93734a'])
        tex(g, R(106, 340, 310, 230), 'min', .8, .5, 'Overlay')
        rnd = g.rng('bảng nhắn')
        for j in range(3):
            for i in range(5):
                x, y, w, h = 118 + i * 60 + rnd.uniform(-5, 5), 350 + j * 74 + rnd.uniform(-4, 4), rnd.uniform(36, 54), rnd.uniform(42, 62)
                with g.at(x, y, rot=rnd.uniform(-7, 7)):
                    soft(g, R(2, 3, w, h), '#0c0a08', .4, 3)
                    g.rect(0, 0, w, h, rnd.choice(('#efe7d2', '#e2ddd0', '#d9e0dc', '#ecd9b8')), outline=False, shade_k=0)
                    if (i + j) % 3 == 0:
                        g.rect(5, 5, w - 10, h * .56, '#7f8f95', outline=False, shade_k=0)
                        g.ellipse(w / 2, h * .26, 7, 8, '#d9b998', outline=False, shade_k=0)
                        g.poly([(w / 2 - 12, h * .56 + 4), (w / 2 - 8, h * .42), (w / 2 + 8, h * .42), (w / 2 + 12, h * .56 + 4)], '#5a4a4a', outline=False, shade_k=0)
                    for q in range(3):
                        g.line([(6, h * .70 + q * 6), (w - 8 - q * 5, h * .70 + q * 6)], 1.8, '#6d6a5a', .6)
                    g.ellipse(w / 2, 3, 3.4, 3.4, '#c0503e', outline=False, shade_k=0)
        # xe đạp dựng tường phải: bánh, khung, giỏ
        x, y = 1660, 884
        contact(g, x + 100, y, 190, 9, .5)
        for dx in (0, 206):
            g.c.drawPath(O(x + dx, y - 62, 60, 60), g.stroke_paint('#1c2529', 9))
            g.c.drawPath(O(x + dx, y - 62, 56, 56), g.stroke_paint('#8b989b', 2.6))
            for k in range(8):
                a = k * math.pi / 8
                g.line([(x + dx - 55 * math.cos(a), y - 62 - 55 * math.sin(a)), (x + dx + 55 * math.cos(a), y - 62 + 55 * math.sin(a))], 1.2, '#93a0a3', .6)
        for pts in ([(x, y - 62), (x + 58, y - 142), (x + 164, y - 150), (x + 92, y - 60), (x + 58, y - 142)], [(x, y - 62), (x + 92, y - 60)], [(x + 206, y - 62), (x + 160, y - 176)], [(x + 58, y - 142), (x + 50, y - 164)]):
            g.line(pts, 9, '#a8503c')
        g.line([(x + 160, y - 176), (x + 146, y - 190), (x + 128, y - 186)], 7, '#4a565a')
        g.poly([(x + 28, y - 170), (x + 74, y - 168), (x + 66, y - 158), (x + 34, y - 160)], '#3a2f2a', outline=False, smooth=True)
        g.poly([(x + 178, y - 168), (x + 242, y - 168), (x + 234, y - 118), (x + 186, y - 118)], '#b99a62', outline=False)
        for q in range(4):
            g.line([(x + 180, y - 158 + q * 11), (x + 240, y - 158 + q * 11)], 2, '#6d5836', .7)
        for i, (x, h, c) in enumerate(((168, 92, '#7fa3b0'), (232, 92, '#8fb0b8'), (296, 74, '#b7c0ba'))):      # bình nước chờ người lên lấy
            contact(g, x, 884, 32, 5, .5)
            g.rect(x - 27, 884 - h, 54, h, c, outline=False, r=9)
            g.rect(x - 10, 870 - h, 20, 16, shade(c, -.35), outline=False, r=3)
            g.line([(x - 18, 884 - h + 14), (x - 18, 872)], 4, '#eef7f8', .5)
        for x in (255,):                                                         # đèn khẩn cấp trên bảng nhắn
            g.rect(x - 50, 300, 100, 12, '#59636b', outline=False, r=3)
            warm(g, x, 420, 330, AMBER, .42)
        warm(g, 1720, 400, 330, AMBER, .22)

    def plants(g):
        """Cây trồng trong lon đặt ở rìa chiếu nghỉ, chỗ nắng rọi."""
        rnd = g.rng('cây lon')
        y = P(0, YL, sc(Z1 + 40))[1]
        for i, (x, c, h) in enumerate(((622, '#b5c0be', 26), (656, '#c0644c', 30), (694, '#b5c0be', 24), (1312, '#d0a24c', 28), (1350, '#8fa9ad', 25))):
            contact(g, x, y, 17, 3, .45)
            fill(g, R(x - 13, y - h, 26, h, 2), [shade(c, .34), c, shade(c, -.4)], (x - 13, 0), (x + 13, 0))
            for _ in range(9):
                a, r = rnd.uniform(-1.2, 1.2), rnd.uniform(22, 46)
                e = (x + r * .62 * math.sin(a), y - h - r * math.cos(a))
                g.curve([(x, y - h), ((x + e[0]) / 2 + 3, (y - h + e[1]) / 2), e], 2.2, '#5f8648')
                g.ellipse(e[0], e[1], 7.5, 4.6, shade('#8fbf5e', rnd.uniform(-.15, .35)), outline=False, shade_k=0, rot=math.degrees(a) - 90)
        g.ellipse(1348, y - 74, 7, 7, '#f0b43e', outline=False, shade_k=0)

    def floor(g):
        base = R(-500, 868, 2920, 540)
        fill(g, base, ['#8b9795', '#97a3a0', '#7f8a88'], stops=[0, .3, 1])
        with g.clip(base):
            _san_lat(g, key='sàn chân thang')
            for x in range(540, 1470, 22):                                        # dải xúc giác vàng trước bậc đầu
                g.ellipse(x, 896, 6.4, 3.6, '#f3cf74', outline=False, shade_k=0, alpha=.9)
                g.ellipse(x + 11, 904, 6.4, 3.6, '#f3cf74', outline=False, shade_k=0, alpha=.9)
        tex(g, base, 'dat', 2.2, .30, 'SoftLight', sx=2)
        falloff(g, 1000, 880, 1200, '#060d13', .72, inner=.14, sy=.5)
        soft(g, L([(620, 880), (1380, 880), (1560, 1060), (440, 1060)]), ray_c, .30 * power, 40, 'Screen')
        rnd = g.rng('lá khô')
        for _ in range(26):                                                      # lá khô gió lùa xuống
            x, y = rnd.uniform(520, 1560), rnd.uniform(900, 1040)
            g.ellipse(x + 3, y + 3, 10, 3.4, '#0a1014', outline=False, shade_k=0, alpha=.4)
            g.ellipse(x, y, rnd.uniform(7, 11), rnd.uniform(3, 5), rnd.choice(('#c98a44', '#a8743a', '#d0a860')), outline=False, shade_k=0, rot=rnd.uniform(-40, 40))
        fade_top(g, 868, 884)

    def rays(g):
        """Cột nắng đổ xuống thang, bụi lơ lửng."""
        w = .5 + .5 * math.sin(g.t * .35)
        for x0, x1, a0, a1, k in ((770, 860, 430, 700, .20), (900, 960, 720, 900, .15), (1010, 1080, 1010, 1270, .19), (1120, 1150, 1330, 1470, .12)):
            shaft(g, [(x0, y_l - 150), (x1, y_l - 150), (a1, 920), (a0, 920)], ray_c, (k * 1.7 + .05 * w) * power, 18, p0=(960, y_l - 160), p1=(960, 930))
        rnd = g.rng('bụi nắng')
        for i in range(46):
            u = rnd.random()
            x = lerp(rnd.uniform(790, 1160), rnd.uniform(480, 1480), u) + 26 * math.sin(g.t * .30 + i)
            y = lerp(240, 880, u) + 18 * math.sin(g.t * .23 + i * 1.7)
            r = rnd.uniform(1., 2.6)
            g.ellipse(x, y, r, r, '#ffffff', outline=False, shade_k=0, alpha=(.25 + .45 * (.5 + .5 * math.sin(g.t * .8 + i * 2.3))) * power)

    def near(g):
        g.rect(-460, -300, 420, 1700, _front('#7f8e90'), outline=False, shade_k=.3)
        g.rect(-460, 520, 420, 52, _front(CAM), outline=False, shade_k=.2)
        g.curve([(2040, -300), (1976, 300), (2010, 900), (1960, 1400)], 46, _front('#56666c'))

    b.layer(.30, _tu_sang(sky), live=True)
    b.layer(.84, upper)
    b.layer(.95, lower)
    b.layer(.955, things)
    if cay:
        b.layer(.955, plants)
    b.layer(.97, _tu_sang(rays), live=True)
    b.layer(1., floor)
    b.layer(1.6, near, blur=12)
    b.light(1000, 200, 620, ray_c, .70 * power, depth=.85)
    b.light(1000, 600, 720, ray_c, .26 * power, depth=.96)
    b.light(255, 312, 210, AMBER, .60, flicker=.08, depth=.96)


# ================================================================ HC-BG-025
@asset('HC-BG-025', 'Thành phố tắt điện nhìn từ sân thượng ban đêm', era='WW3', basis='hư cấu: thành phố không tên lúc mất điện, chỉ có trăng sao và vài đốm nến; sân thượng chung cư có vườn chậu, bồn nước, dây phơi', look='ww3_ga_dem')
def san_thuong(b, trang=True, den=True, dom=5):
    """Sân thượng nhìn ra thành phố không một ngọn điện, dải Ngân Hà hiện rõ. Mark 'lan' đứng tựa lan can (mặt lan can cao 205 so với sàn).
    trang=False: đêm không trăng, chỉ còn sao; den: ngọn đèn bão đặt trên lan can cạnh mark; dom: số cửa sổ còn ánh nến (0…5)."""
    b.floor = 895
    b.mark('lan', 1080)
    b.sky = '#0a1226'
    MX, MY = 610, 175
    LX, LY = 1330, 650
    moon = '#cfe0ff'

    def sky(g):
        """Trời tự sáng để bóng phố luôn nổi, kể cả với look rất tối."""
        g.vgrad(-500, -300, 2920, 1000, ['#040919', '#0a1732', '#182d55', '#30497a', '#48638d'], [0, .30, .62, .88, 1.])
        for w, a in ((330, .16), (150, .20)):                                     # dải Ngân Hà: quầng, bụi sao, vệt tối giữa
            g.line([(720, 760), (1800, -300)], w, '#8fa9e2', a, blur=70)
        g.c.saveLayer(None, None)
        smoke_tex(g, R(-500, -300, 2920, 1000), '#dbe4ff', .62, 1.5, sx=1., off=(60, 40))
        g.c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kDstIn))
        g.line([(700, 780), (1820, -320)], 170, '#ffffff', .85, blur=52)
        g.c.restore()
        g.c.restore()
        g.curve([(760, 700), (1130, 370), (1330, 150), (1770, -290)], 26, '#0c1a38', .34, blur=16)
        rnd = g.rng('sao dày')
        for _ in range(210):
            u, v = rnd.random(), rnd.gauss(0, 1)
            x, y = lerp(720, 1800, u) + v * 92, lerp(760, -300, u) + v * 78
            if y < 600:
                g.ellipse(x, y, rnd.uniform(.6, 1.7), rnd.uniform(.6, 1.7), '#eef3ff', outline=False, shade_k=0, alpha=rnd.uniform(.25, .8))
        stars(g, -500, 2420, -300, 600, 330, 'sao nền', 1.)
        if trang:
            g.glow(MX, MY, 430, '#6f93d8', .42)
            g.glow(MX, MY, 130, moon, .75)
            g.ellipse(MX, MY, 43, 43, '#fbf6e4', outline=False, shade_k=0)
            for x, y, r in ((-13, -9, 9), (9, 11, 11), (15, -15, 5), (-9, 17, 5)):
                g.ellipse(MX + x, MY + y, r, r * .9, '#d9d6cc', outline=False, shade_k=0, alpha=.7)
            for y, x0, x1, a in ((250, 330, 900, .30), (292, 120, 760, .22), (120, 700, 1080, .12)):         # mây mỏng ăn trăng
                g.line([(x0, y), ((x0 + x1) / 2, y - 8), (x1, y + 5)], 15, '#a9bfe8', a, blur=9)

    def twinkle(g):
        rnd = g.rng('sao nháy')
        for i in range(30):
            x, y = rnd.uniform(-300, 2300), rnd.uniform(-160, 470)
            k = .5 + .5 * math.sin(g.t * rnd.uniform(1., 3.) + i * 2.1)
            r = rnd.uniform(1.4, 2.6)
            g.ellipse(x, y, r, r, '#ffffff', outline=False, shade_k=0, alpha=.35 + .6 * k)
            if i % 6 == 0:
                g.glow(x, y, 13, '#bcd2ff', .5 * k)

    def block(g, x, y0, w, h, c, key, d=22, roof=None, glint=.05):
        """Một khối nhà: mặt trước, mặt bên khuất, mặt mái ăn trăng, lưới cửa sổ tối om."""
        rnd = g.rng(key)
        side = 1 if x + w / 2 > MX else -1                                       # mặt quay về trăng
        fill(g, R(x, y0 - h, w, h + 400), [shade(c, .06), c, shade(c, -.26)], (0, y0 - h), (0, y0 + 60), [0, .4, 1])
        fill(g, L([(x, y0 - h), (x + w, y0 - h), (x + w - d * .7, y0 - h - d * .55), (x + d * .7, y0 - h - d * .55)]), [mix(c, moon, .52 if trang else .16), mix(c, moon, .34 if trang else .10)])
        ex = x if side > 0 else x + w
        g.line([(ex, y0 - h), (ex, y0 + 30)], 3.4, mix(c, moon, .55 if trang else .15), .75, cap='butt')
        g.line([(x, y0 - h), (x + w, y0 - h)], 2.6, mix(c, moon, .72 if trang else .22), .9, cap='butt')
        cw = rnd.choice(((17, 25), (21, 27), (25, 24)))
        nx, ny = max(1, int((w - 12) / cw[0])), int((h + 40) / cw[1])
        ox = x + (w - nx * cw[0]) / 2
        for j in range(ny):
            for i in range(nx):
                gl = rnd.random() < glint and trang
                g.c.drawRect(skia.Rect.MakeXYWH(ox + i * cw[0] + 4, y0 - h + 12 + j * cw[1], cw[0] - 8, cw[1] - 11), g.paint(mix(c, moon, .42) if gl else shade(c, -.50), .95))
        if roof == 'bồn':
            for q in (.24, .62):
                g.rect(x + w * q, y0 - h - d * .5 - 26, 24, 24, mix(c, moon, .24), outline=False, r=6)
                g.line([(x + w * q + 3, y0 - h - d * .3), (x + w * q + 3, y0 - h - d * .5 - 8)], 3, shade(c, -.3))
                g.line([(x + w * q + 21, y0 - h - d * .3), (x + w * q + 21, y0 - h - d * .5 - 8)], 3, shade(c, -.3))
        elif roof == 'cột':
            g.line([(x + w * .5, y0 - h - d * .3), (x + w * .5, y0 - h - 98)], 3, mix(c, moon, .28))
            for q in (40, 62, 80):
                g.line([(x + w * .5 - 13, y0 - h - q), (x + w * .5 + 13, y0 - h - q)], 2, mix(c, moon, .28))
        elif roof == 'chóp':
            g.poly([(x + w * .28, y0 - h - d * .3), (x + w * .72, y0 - h - d * .3), (x + w * .5, y0 - h - 96)], mix(c, moon, .14), outline=False, shade_k=.2)
        elif roof == 'thang':
            g.rect(x + w * .3, y0 - h - d * .3 - 30, w * .34, 32, mix(c, moon, .12), outline=False, shade_k=.2)

    def far_city(g):
        """Phố xa và dòng sông bắt trăng."""
        rnd = g.rng('phố xa')
        fill(g, R(-500, 560, 2920, 400), ['#5d7596', '#3b5170'])
        for row, (y, c, lo, hi) in enumerate(((566, '#6f88ab', 26, 120), (592, '#5a7295', 30, 150))):
            x = -520
            while x < 2440:
                w = rnd.uniform(46, 120)
                mid = clamp(abs(x + w / 2 - 1080) / 700)
                h = lerp(lo, hi, rnd.random() ** 1.4) * lerp(.55, 1.1, mid)
                block(g, x, y, w, h, shade(c, rnd.uniform(-.08, .08)), f'xa{row}{x:.0f}', 12, rnd.choice((None, None, None, 'cột', 'thang')), .02)
                x += w + rnd.uniform(-4, 16)
        river = S([(700, 628), (960, 618), (1250, 630), (1420, 660), (1360, 700), (1000, 690), (760, 664)])
        fill(g, river, ['#a9c2e6', '#7f9cc6'])
        for _ in range(26):
            x, y = rnd.uniform(780, 1340), rnd.uniform(628, 684)
            g.line([(x, y), (x + rnd.uniform(20, 70), y)], 2, '#eaf2ff', rnd.uniform(.2, .7))
        for x0, x1, e in ((800, 968, 1), (1090, 1300, 0)):                        # cây cầu gãy nhịp giữa, nhìn từ xa
            g.line([(x0, 638), (x1, 638)], 8, '#2b3d55')
            g.line([(x0, 633), (x1, 633)], 2, '#c4d6f4', .8)
            for q in range(4):
                xx = lerp(x0 + 8, x1 - 8, q / 3)
                g.line([(xx, 640), (xx, 666)], 7, '#2b3d55')
            g.line([(x1 if e else x0, 638), (x1 + 34 if e else x0 - 30, 668)], 7, '#2b3d55')

    def mid_city(g):
        """Khối nhà tầm trung, càng ra hai cánh càng cao; giữa khung để hở nhìn sâu."""
        rnd = g.rng('phố giữa')
        c = '#46597a'
        for i, (x, y, w, h, roof) in enumerate(((-480, 720, 210, 300, 'bồn'), (-250, 740, 160, 210, None), (-80, 730, 190, 356, 'cột'), (120, 744, 150, 238, 'bồn'), (282, 736, 176, 330, 'thang'),
                                                (470, 756, 132, 176, None), (612, 748, 150, 238, 'bồn'), (768, 790, 114, 112, None), (890, 800, 150, 92, 'bồn'), (1052, 800, 122, 104, None),
                                                (1184, 764, 146, 196, 'cột'), (1340, 756, 128, 150, None), (1478, 748, 172, 290, 'chóp'), (1664, 742, 148, 214, 'bồn'), (1822, 736, 200, 372, 'thang'),
                                                (2036, 740, 160, 236, None), (2206, 730, 210, 310, 'bồn'))):
            block(g, x, y, w, h, shade(c, rnd.uniform(-.14, .12)), f'giữa{i}', 26, roof, .05)
        fill(g, R(-500, 700, 2920, 400), [('#1c2a44', 0.), ('#1c2a44', .8)], (0, 690), (0, 860))
        mist(g, 700, 46, '#8fa6cc', .20, 'sương phố', 8)

    CANDLE = ((651, 582), (1229, 620), (322, 520), (1540, 560), (1898, 470))

    def candles(g):
        """Vài cửa sổ còn ánh nến, và một đốm đèn cầm tay đi dọc phố."""
        for i, (x, y) in enumerate(CANDLE[:dom]):
            k = .78 + .22 * math.sin(g.t * (5 + i) + i * 2) * math.sin(g.t * 2.3 + i)
            g.rect(x - 6, y - 8, 12, 16, '#ffcf80', outline=False, shade_k=0, alpha=k)
            g.glow(x, y, 44, '#ff9e3e', .75 * k)
        if dom:
            x = 820 + (g.t * 7) % 260
            g.ellipse(x, 742, 2.6, 2.6, '#ffe2a8', outline=False, shade_k=0)
            g.glow(x, 742, 26, '#ffb560', .7)

    def roof_things(g):
        """Bồn nước, buồng thang, ăng ten, tấm pin mặt trời ở hai cánh sân thượng."""
        met = '#8b9bb0'
        for x in (96, 176, 330, 410):                                             # bồn nước inox trên giá bên trái
            timber(g, [(x, 866), (x, 560)], 15, c='#4f5f76', grain=0)
        for a, d in (((96, 850), (176, 570)), ((330, 850), (410, 570)), ((96, 700), (410, 700))):
            g.line([a, d], 6, '#46556b')
        for x in (138, 366):
            fill(g, R(x - 104, 372, 208, 196, 34), [shade(met, -.42), shade(met, .46), met, shade(met, -.52)], (x - 104, 0), (x + 104, 0), [0, .36, .6, 1])
            for y in (404, 468, 532):
                g.line([(x - 104, y), (x + 104, y)], 4, shade(met, -.35), .7)
            g.ellipse(x, 372, 62, 15, shade(met, .2), outline=False)
            g.rect(x - 116, 562, 232, 13, '#4f5f76', outline=False)
        wall = '#7d8ba0'                                                         # buồng thang bên phải, cửa treo chăn chắn sáng
        fill(g, R(1700, 386, 460, 482), [shade(wall, .08), shade(wall, -.24)])
        tex(g, R(1700, 386, 460, 482), 'xuoc', 1.8, .4, 'Overlay')
        fill(g, L([(1672, 392), (2190, 392), (2176, 356), (1690, 356)]), [mix(wall, moon, .5), mix(wall, moon, .3)])
        g.rect(1672, 390, 520, 15, shade(wall, -.35), outline=False)
        g.rect(1788, 500, 176, 368, '#232d3d', outline=False)
        _rem(g, 1796, 1956, 512, 862, '#7f6a6a', 'chăn cửa', 5, buoc=(1934, .5), hoa='va', treo=False)
        g.line([(1734, 520), (1734, 868)], 10, shade(wall, -.35))
        for k in range(3):                                                       # tấm pin
            x = 2010 + k * 8
            g.poly([(1470 + k * 72, 860), (1492 + k * 72, 772), (1556 + k * 72, 772), (1534 + k * 72, 860)], '#243a63', outline=False, shade_k=0)
            for q in range(1, 4):
                g.line([(1470 + k * 72 + 22 * q / 4, 860 - 88 * q / 4), (1534 + k * 72 + 22 * q / 4, 860 - 88 * q / 4)], 2, '#7f9ac6', .7)
            g.line([(1492 + k * 72, 772), (1556 + k * 72, 772)], 3, moon, .7)
        falloff(g, 1000, 560, 1500, '#060a16', .42, inner=.3)

    def parapet(g):
        """Lan can gạch thấp có tay vịn, dãy thùng xốp trồng rau dọc chân."""
        c = '#75849a'
        fill(g, R(-500, 716, 2920, 152), [shade(c, .04), shade(c, -.30)])
        bricks(g, -500, 2420, 716, 868, c, 74, 30, 'lan can', -.30)
        fill(g, R(-500, 716, 2920, 152), [('#0a1020', 0.), ('#0a1020', .5)])
        fill(g, L([(-500, 716), (2420, 716), (2420, 690), (-500, 690)]), [mix(c, moon, .62 if trang else .2), mix(c, moon, .35 if trang else .1)])      # mặt gờ ăn trăng
        g.line([(-500, 717), (2420, 717)], 5, shade(c, -.55))
        warm(g, LX, 700, 330, AMBER, .55 if den else 0.)
        rnd = g.rng('vườn chậu')
        for i, x in enumerate((-300, -120, 480, 640, 806, 1424)):                    # thùng xốp trồng rau
            w = 142
            contact(g, x + w / 2, 878, 84, 8, .5)
            fill(g, R(x, 812, w, 64, 5), ['#c3ccd6', '#8a95a4'])
            g.rect(x + 5, 806, w - 10, 12, '#3a3230', outline=False, r=3)
            for k in range(12):
                px, hh = x + rnd.uniform(12, w - 12), rnd.uniform(24, 78 if i % 2 else 50)
                e = px + rnd.uniform(-16, 16)
                g.curve([(px, 810), ((px + e) / 2, 810 - hh * .6), (e, 810 - hh)], 3, '#4f7a5a')
                for q in range(3):
                    g.ellipse(e + rnd.uniform(-11, 11), 810 - hh + q * 11, 11, 6.5, shade('#6f9f72', rnd.uniform(-.25, .3)), outline=False, shade_k=0, rot=rnd.uniform(-50, 50))
                if i % 2 and k % 4 == 0:
                    g.ellipse(e + 7, 822 - hh, 6, 6.6, '#c9584a', outline=False, shade_k=0)
        falloff(g, 1040, 700, 1450, '#060a16', .5, inner=.26, sy=.8)

    def floor(g):
        base = R(-500, 862, 2920, 540)
        fill(g, base, ['#7b8aa2', '#8493aa', '#64728a'], stops=[0, .3, 1])
        with g.clip(base):
            for i in range(-14, 15):
                g.line([(1000 + i * 210 * .9, 862), (1000 + i * 210 * 2.35, 1408)], 3, '#3a465a', .55)
            for y in (884, 926, 1000, 1120, 1290):
                g.line([(-500, y), (2420, y)], 3, '#3a465a', .5)
        tex(g, base, 'dat', 1.9, .36, 'Overlay', sx=2.2)
        tex(g, base, 'min', 1.2, .14, 'Overlay')
        for x, y, rx, ry in ((640, 962, 210, 20), (1520, 1010, 260, 26), (330, 1040, 170, 18)):          # vũng nước giữ trời đêm
            fill(g, S([(x - rx, y), (x - rx * .5, y - ry), (x + rx * .3, y - ry * .8), (x + rx, y - ry * .1), (x + rx * .5, y + ry), (x - rx * .4, y + ry * .8)]), ['#5f7cab', '#a9c4ee'])
            g.line([(x - rx * .6, y - ry * .55), (x + rx * .4, y - ry * .5)], 2.4, '#eef5ff', .6)
        soft(g, R(-500, 856, 2920, 24), '#060a16', .55, 9)
        if den:
            pool(g, LX, 905, 330, 46, AMBER, .55)
        falloff(g, 1020, 900, 1300, '#060a16', .62, inner=.18, sy=.55)
        contact(g, 1620, 930, 74, 8, .4)                                          # ghế gấp vải để trống
        for a, d in (((1570, 930), (1660, 800)), ((1664, 930), (1586, 852))):
            g.line([a, d], 8, '#59677d')
        fill(g, S([(1580, 850), (1620, 866), (1654, 846), (1690, 776), (1676, 770), (1640, 832), (1590, 838)]), ['#b98a6a', '#8a5f4e'])

    def laundry(g):
        """Chăn phơi quên trên dây từ cột ăng ten tới buồng thang, đưa nhẹ theo gió."""
        g.line([(1476, 868), (1476, 330)], 9, '#59677d')
        g.line([(1436, 352), (1516, 352)], 5, '#59677d')
        g.line([(1448, 384), (1504, 384)], 4, '#59677d')
        g.curve([(1476, 470), (1590, 490), (1704, 476)], 3, '#93a2b8')
        for i, (x, w, h, c) in enumerate(((1500, 92, 150, '#c9d4e4'), (1602, 78, 122, '#a7b7cf'))):
            s = [6 * math.sin(g.t * 1.1 + i + q * .9) for q in range(4)]
            y = 484
            pts = [(x, y), (x + w, y + 2), (x + w + s[1], y + h * .5), (x + w + s[2] * 1.7, y + h), (x + w * .5 + s[3] * 1.7, y + h + 6), (x + s[2] * 1.7, y + h + 1), (x + s[1], y + h * .5)]
            g.poly(pts, c, outline=False, smooth=False, shade_k=.16)
            for q in (.28, .55, .8):
                g.curve([(x + w * q, y + 3), (x + w * q + s[1], y + h * .5), (x + w * q + s[2] * 1.7, y + h)], 5, shade(c, -.35), .35)

    def lamp(g):
        """Đèn bão trên gờ lan can."""
        x, y = LX, 694
        g.rect(x - 22, y - 13, 44, 13, '#7a5a44', outline=False, r=4)
        g.rect(x - 15, y - 58, 30, 46, '#ffe0a0', outline=False, r=9, shade_k=0, alpha=.38)
        g.rect(x - 13, y - 70, 26, 13, '#7a5a44', outline=False, r=4)
        g.c.drawPath(O(x, y - 48, 25, 44), g.stroke_paint('#7a5a44', 3))
        _ngon(g, x, y - 15, 26, 92, .8)

    def near(g):
        for i in range(7):
            a = -.9 + i * .3
            g.curve([(2030, 1420), (2030 + 130 * a, 1180), (2030 + 300 * a, 1010 + 40 * abs(a))], 26, _front('#4a6a5c'))
        fill(g, R(-480, -300, 330, 1700), _front('#4a586c'))

    b.layer(.05, _tranh_sang(sky), live=True)
    b.layer(.051, _tu_sang(twinkle), live=True)
    b.layer(.30, far_city)
    b.layer(.52, mid_city)
    b.layer(.521, _tu_sang(candles), live=True)
    b.layer(.90, roof_things)
    b.layer(.915, laundry, live=True)
    b.layer(.94, parapet)
    if den:
        b.layer(.945, _tu_sang(lamp), live=True)
        b.light(LX, LY + 14, 330, AMBER, .50, flicker=.16, depth=.95)
        b.light(LX - 60, 760, 420, AMBER, .22, flicker=.16)
    b.layer(1., floor)
    b.layer(1.6, near, blur=12)
    if trang:
        b.light(MX, MY, 480, '#8fb2ff', .30, depth=.052)


# ================================================================ HC-BG-026
@asset('HC-BG-026', 'Bờ sông có cầu gãy, hai thành phố hai bên', era='WW3', basis='hư cấu: con sông và hai thành phố không tên; cầu giàn thép mất nhịp giữa', look='cq_som_mai')
def bo_song(b, troi='sang', day=True, thuyen=True):
    """Bờ kè nhìn xuôi dòng: phố thấp mái ngói bên TRÁI, phố cao tầng bên PHẢI, cầu giàn gãy đúng giữa khung, mặt trời mọc trong khoảng trống.
    Mark: 'bo' đứng trước lan can, nhìn sang khoảng gãy. troi: 'sang' | 'chieu' | 'dem' (đêm thì dùng look ww3_ga_dem).
    day=False: bỏ sợi cáp buộc vải nối hai đầu cầu; thuyen=False: bỏ thuyền con."""
    b.floor = 895
    b.mark('bo', 1070)
    SX, SY = 985, 470
    dem = troi == 'dem'
    sky_c = dict(sang=['#6fa3cb', '#bcd6da', '#ffd49a', '#ffe3b0'], chieu=['#8c9cc0', '#e3b79c', '#ff9f6a', '#ffc68a'], dem=['#0a1430', '#1b2f58', '#37507c', '#4a6690'])[troi]
    sun = dict(sang='#fff0c4', chieu='#ffc27e', dem='#cfe0ff')[troi]
    haze = sky_c[2]
    steel = '#46565d' if not dem else '#3b4a5e'
    HZ = 556                                                                      # chân trời nước

    def sky(g):
        g.vgrad(-500, -300, 2920, 880, sky_c, [0, .52, .88, 1.])
        _may(g, -500, -200, 2920, 700, '#fff4e2' if not dem else '#7f95c0', .60, 2.6, 3.2)
        if dem:
            stars(g, -500, 2420, -300, 460, 200)
        g.glow(SX, SY, 760, sun, .62 if not dem else .25)
        g.glow(SX, SY, 200, sun, .8)
        g.ellipse(SX, SY + 16, 46, 46, mix(sun, '#ffffff', .45), outline=False, shade_k=0)
        for x0, x1, y, w in ((300, 860, 330, 12), (1080, 1720, 292, 14), (620, 1160, 244, 8), (1240, 1560, 398, 8), (380, 720, 408, 7)):       # vệt mây ăn nắng
            g.line([(x0, y), ((x0 + x1) / 2, y - 7), (x1, y + 4)], w, mix(sun, sky_c[1], .35), .55, blur=6)

    def house(g, x, y, w, h, c, key, kind):
        """Nhà phố trái (mái dốc, ống khói) hoặc khối cao tầng phải; cửa sổ không đèn, vài mái thủng lộ xà."""
        rnd = g.rng(key)
        near_ = x + w < SX                                                       # mặt quay về mặt trời
        a, d = ((x, 0), (x + w, 0)) if near_ else ((x + w, 0), (x, 0))
        fill(g, R(x, y - h, w, h + 60), [shade(c, -.22), c, mix(c, sun, .34)], a, d, [0, .72, 1])
        if kind == 'ngói':
            r = rnd.uniform(.5, .8) * w * .55
            roof = shade('#9a3f28' if not dem else '#4a4152', rnd.uniform(-.14, .14))
            hole = rnd.random() < .22
            pts = [(x - 5, y - h), (x + w * .18, y - h - r), (x + w * .82, y - h - r), (x + w + 5, y - h)]
            fill(g, L(pts), [mix(roof, sun, .24), shade(roof, -.12)])
            if hole:
                g.poly([(x + w * .42, y - h - r), (x + w * .72, y - h - r), (x + w * .66, y - h - r * .3), (x + w * .5, y - h - r * .42)], mix(haze, '#6a5a52', .35), outline=False, shade_k=0)
                for q in (.48, .57, .66):
                    g.line([(x + w * q, y - h - r), (x + w * (q - .02), y - h - r * .3)], 3, shade(roof, -.5))
            else:
                g.rect(x + w * rnd.uniform(.24, .66), y - h - r - 17, 13, 24, shade(c, -.12), outline=False, shade_k=.2)
        elif kind == 'tháp':
            g.poly([(x - 4, y - h), (x + w / 2, y - h - w * 1.7), (x + w + 4, y - h)], mix('#5f7f78', sun, .18), outline=False, shade_k=.2)
            g.ellipse(x + w / 2, y - h + w * .52, w * .30, w * .30, '#f0e6cc', outline=False, shade_k=0)
            g.line([(x + w / 2, y - h + w * .52), (x + w / 2, y - h + w * .32)], 2.4, '#4a3f38')
            g.line([(x + w / 2, y - h + w * .52), (x + w * .64, y - h + w * .60)], 2.4, '#4a3f38')
        else:
            if rnd.random() < .3:                                                # góc tầng trên sứt
                g.poly([(x - 1, y - h - 2), (x + w * .46, y - h - 2), (x + w * .30, y - h + 20), (x + w * .16, y - h + 16), (x - 1, y - h + 46)], mix(sky_c[2], sky_c[1], .3), outline=False, shade_k=0)
            else:
                g.rect(x + w * .3, y - h - 13, w * .3, 14, shade(c, -.1), outline=False, shade_k=.2)
        cw, ch = (15, 22) if kind != 'khối' else (16, 19)
        nx, ny = int((w - 8) / cw), int((h - (w if kind == 'tháp' else 8)) / ch)
        ox = x + (w - nx * cw) / 2
        for j in range(ny):
            for i in range(nx):
                if rnd.random() < .9:
                    lit_ = near_ and i > nx * .6 and rnd.random() < .3
                    g.c.drawRect(skia.Rect.MakeXYWH(ox + i * cw + 3.5, y - ny * ch + j * ch - 2, cw - 7, ch - 10), g.paint(mix(sun, c, .25) if lit_ and not dem else shade(c, -.40), .9))

    def cities(g):
        """Hai thành phố đối nhau, thấp dần về phía chân trời."""
        rnd = g.rng('hai phố')
        for row, k in enumerate((.34, .10, 0.)):                # ba hàng, xa trước
            for sg in (-1, 1):
                n = (15, 12, 9)[row]
                for i in range(n):
                    u = max(0., (i + rnd.uniform(-.2, .2)) / n)                            # 0 sát chân trời … 1 rìa khung
                    x = SX + sg * (64 + 40 * row + 1300 * u ** 1.25)
                    y = HZ + 4 + (10 + 14 * row) * u
                    s = lerp(.42, 1.25, u) * (1.25 - .16 * (2 - row))
                    if sg < 0:
                        tall = row == 2 and i in (4, 7)
                        w, h = (46 * s, 178 * s) if tall else (rnd.uniform(62, 96) * s, rnd.uniform(52, 104) * s)
                        c, kind = rnd.choice(('#d9b98e', '#cfa27a', '#e3cda6', '#c79a7c')), 'tháp' if tall else 'ngói'
                        x -= w
                    else:
                        w, h = rnd.uniform(52, 84) * s, rnd.uniform(110, 250) * s * (1. if row else 1.18)
                        c, kind = rnd.choice(('#8fa3ad', '#a7b3b4', '#7b929f', '#b3aca4')), 'khối'
                    if dem:
                        c = mix(c, '#223556', .68)
                    house(g, x, y, w, h, mix(shade(c, -.10 - .07 * row), haze, k), f'nhà{row}{sg}{i}', kind)

    def river(g):
        """Mặt nước: phản nắng giữa dòng, bóng hai phố ở hai bên."""
        base = R(-500, HZ, 2920, 420)
        fill(g, base, [mix(sky_c[3], sun, .3), mix(sky_c[2], '#5f96a8', .74), '#2f6a80' if not dem else '#2b4468'], stops=[0, .22, 1])
        for sg in (-1, 1):
            q = L([(SX + sg * 60, HZ), (SX + sg * 1560, HZ + 10), (SX + sg * 1560, HZ + 330), (SX + sg * 560, HZ + 180), (SX + sg * 200, HZ + 60)])
            soft(g, q, '#5a5648' if sg < 0 else '#3a5566', .50, 26)
        soft(g, L([(SX - 26, HZ), (SX + 26, HZ), (SX + 210, HZ + 300), (SX - 210, HZ + 300)]), mix(sun, '#ffcf80', .5) if not dem else sun, .52, 34)
        rnd = g.rng('gợn')
        for _ in range(210):
            v = rnd.random() ** 1.5
            y = lerp(HZ + 5, HZ + 300, v)
            x = rnd.uniform(-500, 2420)
            w = lerp(14, 120, v) * rnd.uniform(.5, 1.3)
            mid = abs(x - SX) < 60 + 260 * v
            g.line([(x, y), (x + w, y)], lerp(1.2, 4., v), mix(sun, '#ffffff', .4) if mid else rnd.choice((sky_c[1], '#51686e')), rnd.uniform(.3, .75) if mid else rnd.uniform(.12, .4))
        for sg in (-1, 1):                                                       # kè đá hai bờ
            q = L([(SX + sg * 26, HZ + 2), (SX + sg * 1500, HZ + 40), (SX + sg * 1500, HZ + 118), (SX + sg * 40, HZ + 9)])
            fill(g, q, ['#a08c74' if not dem else '#3d4e6a', '#5b4a3c' if not dem else '#26344e'])
            for t in (.3, .6):
                g.line([(SX + sg * 30, lerp(HZ + 2, HZ + 9, t)), (SX + sg * 1500, lerp(HZ + 40, HZ + 118, t))], 2.2, '#5c5148', .4)
            for i in range(10):                                                  # cây trụi dọc kè
                u = ((i + .5) / 10) ** 1.2
                x, y = SX + sg * (110 + 1250 * u), HZ + 5 + 36 * u
                foliage(g, x, y - 24 * (.4 + u), 26 * (.45 + u), 20 * (.45 + u), mix('#5c7034' if not dem else '#33485a', haze, .30 * (1 - u)), f'cây{sg}{i}', 34, 11 * (.5 + u))

    def truss(g, x0, x1, y, h, n, k=1.):
        """Giàn thép một nhịp: thanh trên dưới, thanh chéo, sàn cầu."""
        c = steel
        for i in range(n + 1):
            x = lerp(x0, x1, i / n)
            g.line([(x, y), (x, y - h)], 5 * k, c)
            if i < n:
                e = lerp(x0, x1, (i + 1) / n)
                a, d = ((x, y), (e, y - h)) if i % 2 else ((x, y - h), (e, y))
                g.line([a, d], 5.5 * k, shade(c, -.12))
        g.line([(x0, y - h), (x1, y - h)], 9 * k, c)
        g.line([(x0, y - h - 3 * k), (x1, y - h - 3 * k)], 2.4 * k, mix(c, sun, .7), .9)
        fill(g, R(min(x0, x1), y - 4, abs(x1 - x0), 17 * k), [mix(c, sun, .25), shade(c, -.4)])

    def bridge(g):
        """Cầu giàn vắt ngang dòng, mất nhịp giữa: sàn oằn xuống nước, thanh cong, chim đậu đầu cầu."""
        Y, H = 512, 74
        stone = '#8f8374' if not dem else '#3c4a62'
        for x, w in ((-330, 60), (-30, 58), (270, 56), (560, 56), (1390, 56), (1690, 56), (1990, 58), (2290, 60)):       # trụ đá
            for q in range(9):                                                   # bóng trụ vỡ thành vạch trên nước
                z = w * (.62 - .035 * q)
                g.line([(x - z + 7 * math.sin(q * 2.1), 678 + q * 13), (x + z + 7 * math.sin(q * 2.1), 678 + q * 13)], 9 - q * .6, '#39525a', .5 - .045 * q)
            q = L([(x - w * .42, Y + 10), (x + w * .42, Y + 10), (x + w * .62, 672), (x - w * .62, 672)])
            fill(g, q, [mix(stone, sun, .35), stone, shade(stone, -.34)], (x + w * (.5 if x < SX else -.5), 0), (x - w * (.5 if x < SX else -.5), 0), [0, .4, 1])
            for j in range(6):
                g.line([(x - w * .46, 536 + j * 24), (x + w * .46, 536 + j * 24)], 2, shade(stone, -.5), .4)
            g.rect(x - w * .58, Y + 6, w * 1.16, 14, shade(stone, .12), outline=False, shade_k=.2)
            g.line([(x - w * .7, 672), (x + w * .7, 672)], 5, '#f3ead2', .5)
        for x0, x1 in ((-630, -330), (-330, -30), (-30, 270), (270, 560), (1390, 1690), (1690, 1990), (1990, 2290), (2290, 2590)):
            truss(g, x0, x1, Y, H, 5)
        truss(g, 560, 748, Y, H, 3)                                              # phần nhịp còn bám hai trụ
        truss(g, 1390, 1236, Y, H, 3)
        for sg, x in ((1, 748), (-1, 1236)):                                     # đầu gãy: thanh oằn, sàn gập, cốt thòng
            for pts, w in (([(x, Y - H), (x + sg * 42, Y - H + 8), (x + sg * 66, Y - H + 40)], 8), ([(x, Y - H), (x + sg * 30, Y - 30), (x + sg * 34, Y + 14)], 5),
                           ([(x, Y), (x + sg * 36, Y - 34), (x + sg * 74, Y - 40)], 5)):
                g.curve(pts, w, steel)
            slab = [(x - sg * 4, Y - 4), (x + sg * 44, Y + 14), (x + sg * 88, Y + 62), (x + sg * 78, Y + 74), (x + sg * 34, Y + 30), (x - sg * 4, Y + 13)]
            fill(g, L(slab), [mix(steel, sun, .3), shade(steel, -.35)])
            for k in range(4):
                g.curve([(x + sg * (72 + k * 5), Y + 58 + k * 4), (x + sg * (86 + k * 6), Y + 80 + k * 5), (x + sg * (80 + k * 9), Y + 100 + k * 3)], 2.2, shade(steel, -.2))
        with g.at(905, 668, rot=-17):                                            # nhịp rơi nằm nghiêng giữa dòng
            with g.clip(L([(-260, -200), (260, -200), (260, 10), (-260, 60)])):
                truss(g, -118, 112, 0, 62, 4, .95)
        g.curve([(770, 704), (870, 694), (980, 672), (1040, 654)], 7, mix(sun, '#ffffff', .4), .75)
        g.curve([(760, 716), (870, 712), (1010, 690)], 4, '#4f666c', .6)
        for x, y, f in ((612, Y - H - 5, 1), (640, Y - H - 5, 1), (1310, Y - H - 5, -1), (1284, Y - H - 5, 1), (1350, Y - H - 5, -1)):      # chim đậu
            g.ellipse(x, y - 6, 8, 5.4, '#3c3f45', outline=False, shade_k=0, rot=-20 * f)
            g.ellipse(x + 6 * f, y - 12, 3.8, 3.8, '#3c3f45', outline=False, shade_k=0)
            g.line([(x - 6 * f, y - 5), (x - 15 * f, y - 1)], 3, '#3c3f45')

    def cable(g):
        """Sợi cáp ai đó kéo nối hai đầu cầu, buộc dải vải phơ phất."""
        a, d = (752, 436), (1232, 436)

        def at(u):
            return lerp(a[0], d[0], u), a[1] + 4 * u * (1 - u) * (64 + 3 * math.sin(g.t * .7))
        g.curve([at(i / 12) for i in range(13)], 2.8, '#33393c')
        for i, c in enumerate(('#d9674e', '#f1e3c0', '#5f93a0', '#e6b04a', '#f1e3c0', '#d9674e', '#7f9f6a', '#f1e3c0', '#5f93a0')):
            x, y = at((i + 1) / 10)
            w = 7 * math.sin(g.t * 2.2 + i * .8)
            g.poly([(x - 6, y), (x + 6, y), (x + 10 + w, y + 27), (x + 3 + w * .7, y + 23), (x - 2 + w, y + 31)], c, outline=False, shade_k=0)

    def boat(g):
        y = 742 + 2.4 * math.sin(g.t * .9)
        with g.at(716, y, rot=1.2 * math.sin(g.t * .7)):
            g.line([(-120, 16), (130, 16)], 4, '#f5e8c8', .5)
            fill(g, S([(-104, -20), (-60, -8), (50, -8), (112, -24), (84, 14), (-74, 14)]), ['#8a5f46', '#54382c'])
            g.line([(-102, -19), (-60, -8), (50, -8), (110, -23)], 5, '#c99a6a')
            g.line([(-44, -6), (-40, -38), (40, -6)], 4, '#6d5038')
            g.rect(-20, -30, 44, 24, '#a7b3a4', outline=False, r=4)

    def ripples(g):
        rnd = g.rng('nước sống')
        for i in range(120):
            v = rnd.random() ** 1.2
            y = lerp(HZ + 10, HZ + 250, v)
            x = SX + rnd.gauss(0, 1) * (40 + 210 * v) + 14 * math.sin(g.t * .6 + i)
            k = .5 + .5 * math.sin(g.t * rnd.uniform(1.2, 2.6) + i * 1.9)
            w = lerp(8, 56, v)
            g.line([(x - w, y), (x + w, y)], lerp(1.4, 4., v), '#fffbe8', .75 * k)

    def quay(g):
        """Kè đá phía mình đứng: gờ đá, lan can sắt mất một khoang, cọc buộc thuyền, đèn đường tắt."""
        st = '#a59a8a' if not dem else '#4a5a74'
        fill(g, R(-500, 836, 2920, 60), [shade(st, .20), shade(st, -.16)])
        rnd = g.rng('đá kè')
        x = -500
        while x < 2420:
            w = rnd.uniform(120, 190)
            g.line([(x, 838), (x - 4, 880)], 3, shade(st, -.55), .6)
            x += w
        g.line([(-500, 837), (2420, 837)], 5, mix(st, sun, .75))
        c = '#46545a' if not dem else '#2a384c'
        for x0, x1 in ((-460, 420), (1240, 2400)):                                # lan can: khoang giữa đã mất, mark 'bo' thoáng tầm nhìn
            for y, w in ((668, 13), (806, 9)):
                g.line([(x0, y), (x1, y)], w, c)
                g.line([(x0, y - w * .3), (x1, y - w * .3)], w * .25, mix(c, sun, .8), .8)
            n = round((x1 - x0) / 34)
            for i in range(n + 1):
                x = lerp(x0, x1, i / n)
                post_ = i % 6 == 0 or i == n
                g.line([(x, 668), (x, 840 if post_ else 806)], 15 if post_ else 6, c)
                if post_:
                    g.ellipse(x, 658, 11, 11, c, outline=False)
        g.curve([(420, 668), (478, 676), (520, 716), (532, 770)], 12, c)          # thanh cong ở chỗ gãy
        g.curve([(420, 806), (462, 812), (490, 836)], 8, c)
        g.curve([(1240, 668), (1204, 684), (1190, 730)], 12, c)
        for x in (604,):                                                        # cọc buộc thuyền
            contact(g, x, 852, 40, 6, .5)
            fill(g, S([(x - 24, 852), (x - 20, 806), (x - 32, 790), (x + 32, 790), (x + 20, 806), (x + 24, 852)]), [shade(c, .25), shade(c, -.3)])
            g.c.drawPath(O(x, 818, 24, 8), g.stroke_paint('#c9ad76', 6))
            if thuyen:
                g.curve([(x + 16, 818), (x + 34, 812), (x + 30, 770), (x + 10, 726)], 4.5, '#c9ad76')
        contact(g, 1610, 868, 46, 7, .5)                                          # đèn đường đã tắt
        timber(g, [(1610, 866), (1610, 196)], 20, 13, c=c, grain=0)
        g.rect(1590, 800, 40, 66, c, outline=False, r=5)
        g.curve([(1610, 210), (1596, 150), (1530, 142)], 11, c)
        fill(g, S([(1486, 160), (1500, 138), (1548, 138), (1560, 160)]), [shade(c, .3), shade(c, -.2)])
        g.ellipse(1523, 162, 30, 9, '#c9d0cc', outline=False, shade_k=0)

    def ground_(g):
        base = R(-500, 872, 2920, 540)
        st = '#a89b87' if not dem else '#4a5a74'
        fill(g, base, [shade(st, .08), st, shade(st, -.20)], stops=[0, .35, 1])
        rnd = g.rng('lát kè')
        with g.clip(base):
            ys = [872 + 15 * i + 3. * i * i for i in range(14)]
            for j, (y0, y1) in enumerate(zip(ys, ys[1:])):
                a, d = (y0 - HZ) / 340, (y1 - HZ) / 340
                o = .5 * (j % 2)
                for i in range(-15, 16):
                    g.poly([(SX + (i + o) * 132 * a, y0), (SX + (i + 1 + o) * 132 * a, y0), (SX + (i + 1 + o) * 132 * d, y1), (SX + (i + o) * 132 * d, y1)], shade(st, rnd.uniform(-.16, .12)), outline=False, shade_k=0, alpha=.7)
                    g.line([(SX + (i + o) * 132 * a, y0), (SX + (i + o) * 132 * d, y1)], 2.6, shade(st, -.6), .5)
                g.line([(-500, y0), (2420, y0)], 2.6, shade(st, -.6), .5)
        tex(g, base, 'dat', 2., .30, 'Overlay', sx=2)
        soft(g, L([(SX - 120, 872), (SX + 120, 872), (SX + 420, 1200), (SX - 420, 1200)]), sun, .30 if not dem else .12, 50, 'Screen')
        for x in (-460, -256, -52, 152, 356, 1240, 1444, 1648, 1852):               # bóng lan can đổ về phía máy
            k = (x - SX) * .34
            soft(g, L([(x - 7, 878), (x + 7, 878), (x + k + 16, 1080), (x + k - 16, 1080)]), '#2a2430', .20, 5)
        for x, n in ((486, 14), (1204, 10), (60, 12), (2010, 12)):                  # cỏ mọc khe đá
            grass(g, x - 50, x + 50, 888, 34, '#8f9a58', f'cỏ{x}', n, 3, 8, 5)
        contact(g, 1900, 936, 190, 12, .4)                                        # ghế đá và chiếc diều giấy bỏ quên
        fill(g, R(1730, 846, 340, 24, 5), ['#c9bca6', '#8f836f'])
        for x in (1766, 1996):
            fill(g, R(x, 868, 38, 66), ['#a3967f', '#6d6252'])
        g.poly([(1800, 844), (1846, 800), (1892, 838), (1850, 846)], '#d9674e', outline=False, shade_k=.15)
        g.line([(1846, 800), (1850, 846)], 2.4, '#f1e3c0')
        g.curve([(1892, 838), (1930, 852), (1944, 880), (1980, 886)], 2.6, '#f1e3c0')

    def near(g):
        rnd = g.rng('lau')
        for i in range(22):
            x = rnd.choice((rnd.uniform(-420, 130), rnd.uniform(1850, 2400)))
            h, k = rnd.uniform(300, 560), rnd.uniform(-60, 90)
            g.curve([(x, 1400), (x + k * .3, 1400 - h * .6), (x + k, 1400 - h)], 9, _front('#8a7f52'))
            g.limb([(x + k, 1400 - h - 80), (x + k * .9, 1400 - h - 30), (x + k * .8, 1400 - h + 16)], 11, 30, _front('#a8926a'), outline=False)

    b.layer(.06, _tranh_sang(sky, y1=640), live=True)
    b.layer(.20, cities)
    b.layer(.26, river)
    b.layer(.261, ripples, live=True)
    b.layer(.40, bridge)
    if day:
        b.layer(.401, cable, live=True)
    if thuyen:
        b.layer(.72, boat, live=True)
    b.layer(.93, quay)
    b.layer(1., ground_)
    b.layer(1.6, near, blur=11)
    b.light(SX, SY, 560, sun, .34 if not dem else .16, depth=.21)
    b.light(SX, 640, 420, sun, .20 if not dem else .08, depth=.42)


# ================================================================ HC-BG-027
@asset('HC-BG-027', 'Góc bếp chung trên sân ga', era='WW3', basis='hư cấu: người trú ngầm kê bếp chung cạnh toa tàu đỗ; bếp gỗ thùng, xoong góp, bàn ván dài', look='ww3_ga_dem')
def bep_ga(b, lua=True, toa=True, bang=True):
    """Bếp chung dựng trên sân ga, sau lưng là toa tàu sáng đèn. Mark: 'bep' đứng bên phải quầy bếp, quay TRÁI là tay chạm nồi; 'ban' đầu trái bàn dài, quay PHẢI là nhìn dọc bàn.
    lua=False: bếp nguội, đèn dây tắt bớt, không hơi nước; toa=False: đường ray trống; bang=False: bỏ bảng phân bữa."""
    b.floor = 895
    b.mark('bep', 830)
    b.mark('ban', 1130)
    WARM = '#ffb45c'
    k0 = 1. if lua else .35
    CUA = [(x, 218, 292 if i % 4 == 2 else 320, 690 if i % 4 == 2 else 520, i) for i, x in enumerate(range(-420, 2400, 300))]
    BULBS = ((190, 232), (360, 262), (540, 274), (720, 262), (900, 232), (1080, 262), (1260, 276), (1440, 266), (1620, 234), (1800, 262))

    def tunnel(g):
        """Vách hầm phía xa sau đường ray."""
        _gach_men(g, -500, 2420, -300, 900, c='#7f9294', band=(430, 470), key='vách hầm bếp', k=.10)
        fill(g, R(-500, 690, 2920, 220), ['#131b1e', '#1d272a'])
        falloff(g, 1000, 420, 1500, '#040b10', .82, inner=.10)
        for x in (-160, 460, 1080, 1700, 2320):
            _ray(g, x, 210, 420, '#9fe0ea', .28)

    def train(g):
        """Toa tàu đỗ: vỏ sọc màu tuyến, cửa sổ ấm, rèm vải, bóng người yên tĩnh."""
        c = '#93a5a8'
        fill(g, R(-500, 236, 2920, 470, 26), [shade(c, .24), c, shade(c, -.38)], stops=[0, .4, 1])
        g.rect(-500, 236, 2920, 26, '#5f7074', outline=False)
        g.rect(-500, 566, 2920, 40, CAM, outline=False, shade_k=.3)
        g.rect(-500, 612, 2920, 8, '#e8d9b0', outline=False, shade_k=0)
        for x, w, y0, y1, _ in CUA:
            g.rect(x - 9, y0 - 9, w + 18, y1 - y0 + 18, '#3d4b50', outline=False, r=22)
            g.rect(x, y0, w, y1 - y0, '#5b6a66', outline=False, r=15)
        g.rect(-500, 700, 2920, 60, '#141d20', outline=False)
        tex(g, R(-500, 236, 2920, 470), 'xuoc', 2.6, .22, 'Overlay')
        falloff(g, 1000, 560, 1500, '#040b10', .55, inner=.32)

    def windows(g):
        """Ruột cửa sổ toa tự sáng: rèm vải, bóng người ngồi yên, vệt kính."""
        rnd = g.rng('cửa toa')
        for x, w, y0, y1, i in CUA:
            dim = 1 - .30 * clamp(abs(x + w / 2 - 960) / 1100)
            fill(g, R(x, y0, w, y1 - y0, 15), [mix('#3a2418', '#f6bd70', dim), mix('#3a2418', '#c9793a', dim)])
            with g.clip(R(x, y0, w, y1 - y0, 15)):
                g.glow(x + w * .5, y0 + 26, 150, '#ffe9b8', .75 * dim, 'SrcOver')
                if y1 - y0 > 300:
                    fill(g, R(x, y1 - 96, w, 96), ['#6f7470', '#4a504e'])
                    g.line([(x + w / 2, y0), (x + w / 2, y1)], 8, '#3d4b50')
                elif i % 3 == 0:
                    _rem(g, x - 4, x + w * .54, y0, y1 + 6, rnd.choice(('#a4513e', '#4f727c', '#b98744')), f'rèm toa{i}', 5, hoa=('soc', 'cham')[i % 2], treo=False)
                else:                                                            # bóng một người ngồi đọc / hai mẹ con
                    X = x + w * (.36 if i % 2 else .66)
                    for dx, k in ((0, 1.),) if i % 2 else ((0, 1.), (-74, .72)):
                        yy = y1 - 74 * k
                        g.ellipse(X + dx, yy - 30 * k, 25 * k, 28 * k, '#5a2f1a', outline=False, shade_k=0, alpha=.62)
                        g.poly([(X + dx - 42 * k, y1 + 6), (X + dx - 34 * k, yy + 16 * k), (X + dx, yy - 2), (X + dx + 34 * k, yy + 16 * k), (X + dx + 42 * k, y1 + 6)], '#5a2f1a', outline=False, shade_k=0, alpha=.62, smooth=True)
                g.line([(x + 24, y1), (x + 104, y0)], 24, '#fff4d8', .13, cap='butt')
                g.c.drawPath(R(x, y0, w, y1 - y0, 15), g.stroke_paint('#3a1c10', 16, .30, 7))

    def platform(g):
        """Cột sân ga ốp gạch, trần thấp có ống và máng đèn, dây bóng đèn."""
        for x in (300, 1680):
            w = 172
            fill(g, R(x - w / 2, -300, w, 1190), ['#5f6f72', '#a9b7b6', '#8b9a9a', '#4d5c5f'], (x - w / 2, 0), (x + w / 2, 0), [0, .34, .62, 1])
            for y in range(-280, 890, 46):
                g.line([(x - w / 2, y), (x + w / 2, y)], 2, '#25343a', .35)
            for q in (-.17, .17):
                g.line([(x + w * q, -300), (x + w * q, 890)], 2, '#25343a', .3)
            fill(g, R(x - w / 2, 520, w, 46), [shade(CAM, -.35), CAM, shade(CAM, -.4)], (x - w / 2, 0), (x + w / 2, 0))
            _so_chin(g, x, 372, 47)
            g.rect(x - w / 2 - 8, 858, w + 16, 32, '#45535a', outline=False)
            g.rect(x - w / 2 - 22, 92, w + 44, 30, '#75868a', outline=False, shade_k=.35)
        fill(g, R(-500, -300, 2920, 396), ['#2c3b41', '#55666b'])
        for y, w, c in ((30, 26, '#6d7f84'), (66, 13, '#9a5f42')):
            g.line([(-500, y), (2420, y)], w, c, cap='butt')
            g.line([(-500, y - w * .24), (2420, y - w * .24)], w * .22, shade(c, .5), .6, cap='butt')
        for x in range(-420, 2400, 240):
            g.rect(x, 8, 14, 74, '#3b4a50', outline=False)
        g.rect(-500, 92, 2920, 13, '#17242a', outline=False)
        for x, y in BULBS:                                                       # quầng đèn dây hắt lên trần và cột
            warm(g, x, y + 20, 230, '#ff9238', .26 * k0)
        warm(g, 600, 560, 640, '#ff9238', .40 * k0)
        warm(g, 1420, 520, 600, '#ff9238', .34 * k0)

    def wires(g):
        """Dây bóng đèn mắc võng giữa các cột, giàn móc treo xoong chảo."""
        for x0, x1 in ((0, 900), (900, 1620), (1620, 2340)):
            g.curve([(x0, 226), ((x0 + x1) / 2, 268), (x1, 226)], 3, '#141c1f')
        for x, y in ((420, 0), (850, 0)):                                         # giàn móc
            g.line([(x, 96), (x, 356)], 4, '#2a2f31')
        g.line([(396, 356), (874, 356)], 9, '#7a5a3c')
        g.line([(396, 353), (874, 353)], 2.4, '#d9ad74', .8)
        for x, kind, c in ((436, 'chảo', '#4d5557'), (520, 'muôi', '#b9c0be'), (566, 'chảo', '#b5774a'), (650, 'rổ', '#c7a566'), (736, 'muôi', '#b9c0be'), (780, 'chảo', '#5c666a'), (842, 'tỏi', '#e8dcc4')):
            g.line([(x, 356), (x, 372)], 3, '#2a2f31')
            if kind == 'chảo':
                g.line([(x, 370), (x, 424)], 8, shade(c, -.3))
                g.ellipse(x, 456, 37, 37, c, outline=False, shade_k=.35)
                g.ellipse(x, 456, 28, 28, shade(c, -.22), outline=False, shade_k=.2)
                g.curve([(x - 21, 438), (x - 8, 428), (x + 8, 428)], 3, '#ffdca0', .7)
            elif kind == 'muôi':
                g.line([(x, 370), (x, 452)], 5, c)
                g.ellipse(x, 462, 13, 15, shade(c, -.1), outline=False)
            elif kind == 'rổ':
                g.poly([(x - 38, 396), (x + 38, 396), (x + 24, 440), (x - 24, 440)], c, outline=False, smooth=False, shade_k=.3)
                for q in range(5):
                    g.line([(x - 34 + q * 17, 396), (x - 22 + q * 11, 440)], 2, shade(c, -.45), .7)
                g.line([(x - 38, 396), (x, 370), (x + 38, 396)], 3, shade(c, -.3))
            else:
                for q in range(6):
                    g.ellipse(x + (-9 if q % 2 else 9), 384 + q * 13, 11, 10, c, outline=False, shade_k=.25)

    def counter(g):
        """Quầy bếp ghép từ thùng gỗ: hai bếp, ba nồi, thớt rau, chồng bát."""
        w0 = '#9a7048'
        contact(g, 590, 892, 260, 11, .6)
        fill(g, R(356, 742, 432, 146), [shade(w0, -.10), shade(w0, -.46)])
        for i, x in enumerate((362, 506, 650)):                                  # ba thùng gỗ xếp
            planks_h(g, x, x + 134, 752, 886, 34, shade(w0, (-.12, .02, -.2)[i]), f'thùng bếp{i}')
            g.c.drawPath(R(x, 752, 134, 134), g.stroke_paint('#2a1a10', 5))
            for q in (x + 7, x + 127):
                g.line([(q, 754), (q, 884)], 11, shade(w0, -.32), cap='butt')
            g.ellipse(x + 67, 806, 22, 8, '#1a100a', outline=False, shade_k=0)
        fill(g, R(338, 726, 468, 20, 3), ['#d3a067', '#8a6038'])                  # mặt bếp
        g.line([(340, 727), (804, 727)], 3, '#ffdca4', .7)
        # bếp dầu hai lò
        for x in (470, 640):
            g.rect(x - 58, 694, 116, 32, '#a34a38', outline=False, r=6)
            g.rect(x - 52, 700, 104, 6, '#d98a6a', outline=False, r=3, shade_k=0)
            g.ellipse(x + 34, 714, 6, 6, '#e8dcc0', outline=False, shade_k=0)
            g.rect(x - 34, 682, 68, 14, '#2b2524', outline=False, r=3)
            for q in (-38, 38):
                g.line([(x + q, 694), (x + q * .84, 676)], 5, '#1d1a1a')
        # nồi lớn và ấm
        for x, w, h, c in ((470, 130, 86, '#c4513a'), (640, 108, 68, '#3f6f86')):
            g.c.drawPath(R(x - w / 2, 676 - h, w, h, 11), g.stroke_paint('#15100f', 5, .7))
            fill(g, R(x - w / 2, 676 - h, w, h, 11), [shade(c, .5), shade(c, .06), shade(c, -.5)], (x + w / 2, 0), (x - w / 2, 0))
            g.rect(x - w / 2 - 6, 672 - h, w + 12, 11, shade(c, .18), outline=False, r=5)
            for sg in (-1, 1):
                g.curve([(x + sg * w / 2, 692 - h), (x + sg * (w / 2 + 19), 697 - h), (x + sg * w / 2, 714 - h)], 6, shade(c, -.45))
            g.curve([(x + w * .30, 688 - h), (x + w * .33, 676 - h * .5), (x + w * .30, 664)], 5, '#fff0cc', .55)
        g.curve([(526, 602), (560, 566), (578, 520)], 7, '#c79a63')               # muôi gỗ gác nồi
        for i, (x, c) in enumerate(((366, '#d9643e'), (384, '#d9643e'), (400, '#e0873e'), (376, '#7fa04e'))):         # cà rốt, rau
            if i < 3:
                g.limb([(x, 724), (x + 11, 700), (x + 14, 684)], 5, 12, c, outline=False)
                g.curve([(x + 14, 684), (x + 17, 668), (x + 24, 660)], 3, '#6f9a48')
            else:
                g.ellipse(x - 14, 712, 16, 13, c, outline=False)
        for q in range(5):                                                       # chồng bát
            g.poly([(730, 722 - q * 9), (786, 722 - q * 9), (776, 730 - q * 9), (740, 730 - q * 9)], ('#e8e0cc', '#cfd6d2')[q % 2], outline=False, shade_k=.25)
        g.rect(744, 652, 30, 32, '#e8e0cc', outline=False, r=5)
        g.curve([(774, 660), (786, 668), (774, 676)], 5, '#cfc6b0')
        warm(g, 560, 690, 420, '#ff9238', .55 * k0)

    def supplies(g):
        """Kệ thùng đồ khô, can nước, bảng phân bữa."""
        for j in range(3):                                                       # kệ bên trái
            planks_h(g, 60, 214, 580 + j * 104, 676 + j * 104, 40, shade('#8a653f', -.05 * j), f'kệ{j}')
            fill(g, R(72, 590 + j * 104, 130, 78), ['#2a1a10', '#3a2616'])
            for i in range(4):
                c = (('#c9b98e', '#b5573f', '#7f9a86', '#d0a552'), ('#a9b5b0', '#c98a4e', '#c9b98e', '#8a5a4a'), ('#7f9a86', '#d0a552', '#a9b5b0', '#b5573f'))[j][i]
                h = (54, 42, 60, 46)[(i + j) % 4]
                g.rect(76 + i * 31, 668 + j * 104 - h, 26, h, c, outline=False, r=4, shade_k=.35)
                g.rect(76 + i * 31, 668 + j * 104 - h * .66, 26, h * .3, '#efe6d0', outline=False, shade_k=0, alpha=.8)
        contact(g, 137, 890, 96, 8, .5)
        for i, (x, c) in enumerate(((912, '#6f9db0'), (966, '#8fb4bc'))):         # can nước cạnh bếp
            contact(g, x, 886, 32, 5, .5)
            g.rect(x - 24, 808, 48, 78, c, outline=False, r=8)
            g.rect(x - 9, 796, 18, 14, shade(c, -.4), outline=False, r=3)
            g.line([(x - 15, 822), (x - 15, 872)], 4, '#eef7f8', .5)
        if bang:                                                                 # bảng phấn: mặt trời/trăng × bát (không chữ)
            x, y = 1000, 392
            g.line([(x + 40, 108), (x + 40, y)], 3, '#1d2629')
            g.line([(x + 180, 108), (x + 180, y)], 3, '#1d2629')
            g.rect(x - 9, y - 9, 238, 178, '#7a5a3c', outline=False, r=4)
            fill(g, R(x, y, 220, 160), ['#2f4540', '#243733'])
            tex(g, R(x, y, 220, 160), 'min', 1.4, .3, 'Screen')
            for j in range(3):
                yy = y + 30 + j * 50
                q = '#ffe6a8'
                if j < 2:
                    g.ellipse(x + 30, yy, 11, 11, q, outline=False, shade_k=0)
                    for a in range(8):
                        r0 = 15 if j == 0 else 0
                        if r0:
                            g.line([(x + 30 + r0 * math.cos(a * .785), yy + r0 * math.sin(a * .785)), (x + 30 + 20 * math.cos(a * .785), yy + 20 * math.sin(a * .785))], 2.4, q)
                    if j == 1:
                        g.line([(x + 10, yy + 12), (x + 50, yy + 12)], 3, q)
                else:
                    g.ellipse(x + 30, yy, 13, 13, q, outline=False, shade_k=0)
                    g.ellipse(x + 37, yy - 4, 11, 11, '#293e39', outline=False, shade_k=0)
                for i in range((3, 4, 2)[j]):
                    X = x + 76 + i * 36
                    g.poly([(X - 13, yy - 3), (X + 13, yy - 3), (X + 8, yy + 9), (X - 8, yy + 9)], '#eef0e4', outline=False, shade_k=0, smooth=False)
                    g.curve([(X - 3, yy - 7), (X, yy - 13), (X - 2, yy - 18)], 2, '#eef0e4', .7)

    def table(g):
        """Bàn ván dài trên mễ gỗ: khăn kẻ, bánh, bát súp, cốc; ghế dài hai bên."""
        x0, x1, y = 1190, 1770, 756
        contact(g, 1480, 894, 320, 12, .5)
        w0 = '#a57a4c'
        for x in (1250, 1700):                                                   # mễ chữ A
            for q in (-1, 1):
                g.line([(x, y + 12), (x + q * 40, 890)], 15, shade(w0, -.32))
            g.line([(x - 26, 846), (x + 26, 846)], 9, shade(w0, -.4))
        fill(g, R(x0, y, x1 - x0, 21, 3), [shade(w0, .32), shade(w0, -.22)])
        cl = [(1290, y - 3), (1650, y - 3), (1656, y + 58), (1600, y + 66), (1540, y + 56), (1470, y + 66), (1400, y + 57), (1340, y + 66), (1284, y + 58)]
        fill(g, L(cl), ['#e9dcc0', '#b9a98c'])
        with g.clip(L(cl)):
            for q in range(1290, 1660, 30):
                g.line([(q, y - 6), (q, y + 70)], 9, '#b5573f', .45, cap='butt')
            for q in (y + 14, y + 40):
                g.line([(1280, q), (1660, q)], 9, '#b5573f', .40, cap='butt')
        fill(g, S([(1392, y - 2), (1396, y - 34), (1430, y - 50), (1486, y - 48), (1512, y - 26), (1512, y - 2)]), ['#e0a35c', '#94582c'])      # ổ bánh
        for q in (1420, 1450, 1480):
            g.curve([(q, y - 45), (q + 10, y - 34), (q + 6, y - 22)], 4, '#f3d59a', .8)
        for x, c in ((1240, '#d8d2c2'), (1336, '#8fb0b0'), (1582, '#d8d2c2'), (1700, '#c98f62')):                      # bát súp
            g.poly([(x - 29, y - 25), (x + 29, y - 25), (x + 17, y - 2), (x - 17, y - 2)], c, outline=False, shade_k=.35, smooth=False)
            g.ellipse(x, y - 25, 29, 6, shade(c, .3), outline=False, shade_k=0)
            g.ellipse(x, y - 24, 23, 4.4, '#c98a3e', outline=False, shade_k=0)
        for x, c in ((1288, '#6f98a0'), (1636, '#c9573f')):
            g.rect(x - 11, y - 31, 22, 29, c, outline=False, r=4)
        x = 1546                                                                 # lon cắm mấy nhành cỏ
        g.rect(x - 11, y - 32, 22, 30, '#a9b3b0', outline=False, r=3)
        for q in range(6):
            a = -.7 + q * .28
            g.curve([(x, y - 30), (x + 14 * a, y - 58), (x + 38 * a, y - 76 + 8 * abs(a))], 2.4, '#7f9f58')
            g.ellipse(x + 38 * a, y - 78 + 8 * abs(a), 5.5, 5.5, ('#f0c85c', '#e9e2cf')[q % 2], outline=False, shade_k=0)
        fill(g, R(1270, 828, 430, 14, 3), [shade(w0, .1), shade(w0, -.35)])       # ghế dài
        for x in (1310, 1660):
            g.rect(x - 8, 840, 16, 50, shade(w0, -.35), outline=False)
        warm(g, 1460, 720, 400, '#ff9238', .46 * k0)

    def floor(g):
        base = R(-500, 868, 2920, 540)
        fill(g, base, ['#8f9b98', '#9aa6a2', '#7e8986'], stops=[0, .3, 1])
        with g.clip(base):
            _san_lat(g, key='sàn bếp ga')
        tex(g, base, 'dat', 2.2, .28, 'SoftLight', sx=2)
        falloff(g, 960, 880, 1250, '#050d12', .58, inner=.24, sy=.5)
        pool(g, 600, 930, 470, 88, '#ff9a42', .95 * k0)
        pool(g, 1450, 930, 460, 84, '#ff9a42', .80 * k0)
        soft(g, R(-500, 862, 2920, 24), '#050d12', .5, 9)
        q = L([(980, 916), (1700, 916), (1790, 978), (910, 978)])                 # chiếu trải trước bàn
        fill(g, q, ['#c9814e', '#96512f'])
        with g.clip(q):
            for i in range(26):
                g.line([(900 + i * 36, 912), (860 + i * 38, 984)], 3, '#5d2c1c', .5)
            for yy in (922, 970):
                g.line([(880, yy), (1800, yy)], 6, '#f0c98a', .8)

    def lights(g):
        """Bóng đèn dây tự sáng, ngọn lửa bếp."""
        for i, (x, y) in enumerate(BULBS):
            if not lua and i % 3:
                g.ellipse(x, y + 13, 8, 11, '#59625f', outline=False, shade_k=0)
                continue
            k = 1 + .05 * math.sin(g.t * 3 + i * 1.7)
            g.rect(x - 5, y - 5, 10, 11, '#22292b', outline=False, shade_k=0)
            g.ellipse(x, y + 14, 9.5, 12.5, '#fff0c4', outline=False, shade_k=0)
            g.glow(x, y + 14, 74 * k, WARM, .85)
        if lua:
            for x in (470, 640):
                for q in range(-3, 4):
                    h = 11 + 3 * math.sin(g.t * 11 + q * 2.1 + x)
                    g.poly([(x + q * 10 - 5, 684), (x + q * 10, 684 - h), (x + q * 10 + 5, 684)], '#8fd0ff' if q % 2 else '#ffd27a', outline=False, shade_k=0, alpha=.9, smooth=True)
                g.glow(x, 680, 78, '#ff9a3c', .62)

    def vapor(g):
        steam(g, 470, 584, 250, 60, '#fff1da', .30, 6, .13)
        steam(g, 640, 604, 200, 44, '#fff1da', .24, 5, .15, 'hơi nồi con')
        for x in (1240, 1336, 1582, 1700):
            steam(g, x, 728, 70, 15, '#fff1da', .20, 3, .2, f'hơi bát{x}', 8)

    def near(g):
        g.rect(-430, 620, 380, 780, _front('#8a653f'), outline=False, shade_k=.3)
        g.rect(-400, 470, 130, 150, _front('#7fa3b0'), outline=False, r=16)
        g.curve([(1500, -300), (1760, -40), (2300, 30)], 30, _front('#5d4a38'))

    b.layer(.55, tunnel)
    if toa:
        b.layer(.68, train)
        if lua:
            b.layer(.681, _tranh_sang(windows, y0=280, y1=700), live=True)
    b.layer(.88, platform)
    b.layer(.90, wires)
    b.layer(.93, supplies)
    b.layer(.95, counter)
    b.layer(.955, table)
    b.layer(.956, _tu_sang(lights), live=True)
    if lua:
        b.layer(.96, _tu_sang(vapor), live=True)
    b.layer(1., floor)
    b.layer(1.6, near, blur=12)
    b.light(560, 640, 520, WARM, .42 * k0, flicker=.06, depth=.955)
    b.light(1420, 520, 520, WARM, .34 * k0, flicker=.03, depth=.955)


# ================================================================ HC-BG-028
@asset('HC-BG-028', 'Làng trên đồi buổi chiều, tháp đá nhỏ, ruộng bậc thang', era='MED', basis='làng đồi châu Âu thế kỷ XIII–XIV dựng chung chung: nhà đá mái ngói quây quanh tháp canh nhỏ, ruộng bậc thang kè đá, tường đá xếp khan', look='med_lang_chieu')
def lang_doi(b, gio=True, cuu=True):
    """Đứng ở con đường đất dưới chân đồi nhìn lên làng, nắng chiều từ bên PHẢI. Mark: 'duong' giữa đường, quay PHẢI là nhìn lên làng; 'tuong' cạnh tường đá, quay TRÁI về phía đường.
    gio=False: lá và khói đứng yên; cuu=False: bỏ đàn cừu trên thửa cỏ."""
    b.floor = 895
    b.mark('duong', 690)
    b.mark('tuong', 1400)
    b.sky = '#e9c48c'
    SX, SY = 1700, 300
    PX, W = 1090, 430                                                             # đỉnh đồi và bề rộng
    NANG, BONG = '#ffd58e', '#5b4a5c'

    def hill(x, up=250.):
        """Đường sống đồi làng: dốc bên trái, thoải bên phải."""
        w = W * (1.25 if x > PX else .92)
        return 616 - up * math.exp(-((x - PX) / w) ** 2) - 10 * math.sin(x * .013) - 5 * math.sin(x * .041)

    def level(x, t):
        """Đường đồng mức thứ t (0 sát chân làng … 1 chân đồi)."""
        return lerp(hill(x) + 58, 838 + 9 * math.sin(x * .006 + 1), t ** .84)

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#5f93bb', '#a9c3c4', '#f3d7a0', '#ffc983', '#ffdca6'], [0, .36, .66, .84, 1.])
        _may(g, -500, -240, 2920, 640, '#fff0d6', .62, 2.4, 3.)
        g.glow(SX, SY, 900, '#ffcf80', .60)
        g.glow(SX, SY, 250, '#fff0c0', .9)
        g.glow(SX, SY, 92, '#fff8e0', 1., 'SrcOver', core=.42)
        for x, y, w, h in ((330, 170, 250, 40), (720, 96, 200, 30), (1240, 210, 260, 34), (1980, 130, 240, 40)):       # mây tích chiều, bụng tím má vàng
            rnd = g.rng(f'mây{x}')
            for q in range(15):
                u = rnd.uniform(-1, 1)
                r = h * (1.15 - .75 * abs(u)) * rnd.uniform(.7, 1.15)
                g.glow(x + u * w * .8, y + h * .35 + rnd.uniform(-4, 4), r * 1.9, '#b79a9c', .50, 'SrcOver', sy=.62)
                g.glow(x + u * w * .8 + 14, y - r * .35, r * 1.6, '#fff1d2', .72, 'SrcOver', sy=.74)

    def mountains(g):
        """Ba dãy núi xa nhạt dần."""
        for i, (y, h, c, f) in enumerate(((520, 170, '#7391bd', .0031), (556, 120, '#6f8fa6', .0046), (590, 80, '#7f9a7a', .0068))):
            pts = [(-520, 760)]
            for x in range(-520, 2461, 40):
                e = math.sin(x * f + i * 2.1) * .5 + math.sin(x * f * 2.3 + i) * .28 + math.sin(x * f * 5.1 + 3 * i) * .10
                pts.append((x, y - h * (.55 + e)))
            pts.append((2460, 760))
            fill(g, L(pts), [mix(c, NANG, .04), mix(c, NANG, .30)], (0, y - h), (0, y + 70))
            g.line(pts[1:-1], 2.4, mix(c, NANG, .75), .5)
        warm(g, SX, 420, 900, '#ffcf80', .55)

    def house(g, x, y, w, h, key, turn=1):
        """Nhà đá nhỏ mái ngói: hồi nhà bên phải ăn nắng, mặt trái ngả bóng."""
        rnd = g.rng(key)
        c = rnd.choice(('#cdb38a', '#c2a37a', '#d8c199', '#b89a76'))
        r = rnd.choice(('#a9573a', '#b5653f', '#96503c'))
        s = w * rnd.uniform(.30, .42)                                             # bề rộng hồi nhà
        fill(g, R(x, y - h, w - s, h + 30), [shade(c, -.30), mix(shade(c, -.44), BONG, .25)])
        rf = h * .46
        gable = L([(x + w - s, y + 30), (x + w - s, y - h), (x + w - s / 2, y - h - rf), (x + w, y - h), (x + w, y + 30)])
        fill(g, gable, [mix(c, NANG, .55), mix(c, NANG, .16)])
        q = [(x - 4, y - h + 3), (x + s * .42, y - h - rf), (x + w - s / 2, y - h - rf), (x + w - s, y - h + 3)]
        fill(g, L(q), [mix(r, NANG, .18), shade(r, -.24)])
        for k in range(1, 5):
            u = k / 5
            g.line([(lerp(q[0][0], q[1][0], u), lerp(q[0][1], q[1][1], u)), (lerp(q[3][0], q[2][0], u), lerp(q[3][1], q[2][1], u))], 1.3, shade(r, -.5), .5)
        g.line([q[1], q[2]], 2.6, mix(r, NANG, .6))
        g.line([(x + w - s / 2, y - h - rf), (x + w + 3, y - h + 3)], 3., mix(r, NANG, .5))
        for i in range(max(1, int((w - s) / 21))):
            for j in range(max(1, int(h / 32))):
                if rnd.random() < .8:
                    wx, wy = x + 9 + i * 21, y - h + 11 + j * 30
                    g.rect(wx, wy, 7.5, 11, '#ffc46a' if rnd.random() < .14 else '#3a2a30', outline=False, shade_k=0)
        g.rect(x + w - s / 2 - 4, y - h * .62, 8, 12, '#4a3430', outline=False, shade_k=0)
        if rnd.random() < .5:
            g.rect(x + w * .30, y - h - rf - 12, 9, 17, mix(c, NANG, .2), outline=False, shade_k=.25)

    def village(g):
        """Đồi làng: sườn cỏ, các dãy nhà bậc lên tháp đá."""
        pts = [(x, hill(x)) for x in range(-520, 2461, 20)]
        fill(g, L([(-520, 900)] + pts + [(2460, 900)]), [mix('#86a04c', NANG, .22), '#6f8c44', '#54703c'], (0, 370), (0, 800))
        g.line(pts, 3, mix('#8f9a4e', NANG, .8), .8)
        rnd = g.rng('làng')
        # tháp đá
        tx, tw, th = PX + 20, 78, 226
        y = hill(tx) + 24
        c = '#c2ad8a'
        fill(g, R(tx - tw / 2, y - th, tw, th + 20), [mix(shade(c, -.46), BONG, .2), shade(c, -.20), mix(c, NANG, .55), mix(c, NANG, .35)], (tx - tw / 2, 0), (tx + tw / 2, 0), [0, .42, .72, 1])
        with g.clip(R(tx - tw / 2, y - th, tw, th + 20)):
            for j in range(20):
                yy = y - th + j * 12.5
                g.line([(tx - tw / 2, yy), (tx + tw / 2, yy)], 1.3, '#4a3a34', .32)
                for i in range(6):
                    g.line([(tx - tw / 2 + (i + .5 * (j % 2)) * 14.5, yy), (tx - tw / 2 + (i + .5 * (j % 2)) * 14.5, yy + 12)], 1.2, '#4a3a34', .28)
        g.rect(tx - tw / 2 - 7, y - th - 4, tw + 14, 13, mix(c, NANG, .3), outline=False, shade_k=.3)
        for i in range(5):                                                       # lỗ châu mai đã xây nối làm chuồng chim
            x = tx - tw / 2 - 7 + i * 19.4
            fill(g, R(x, y - th - 21, 13, 19), [mix(shade(c, -.36 + .14 * i), NANG, .08 * i), shade(c, -.34 + .1 * i)])
        fill(g, L([(tx - 34, y - th - 20), (tx, y - th - 74), (tx + 34, y - th - 20)]), ['#7c4634', mix('#b5653f', NANG, .5)], (tx - 34, 0), (tx + 34, 0))
        for yy, h in ((y - th + 40, 27), (y - th + 108, 22)):
            g.poly([(tx - 7, yy + h), (tx - 7, yy + 6), (tx, yy - 3), (tx + 7, yy + 6), (tx + 7, yy + h)], '#33262c', outline=False, shade_k=0, smooth=False)
        # nhà: ba dãy từ trên xuống, dãy dưới che dãy trên
        for row, (n, spread, dy) in enumerate(((5, 210, 20), (8, 330, 52), (10, 440, 88))):
            xs = [PX + 10 + spread * (-1 + 2 * (i + .5) / n) + rnd.uniform(-9, 9) for i in range(n)]
            for i, x in enumerate(xs):
                w, h = rnd.uniform(62, 88), rnd.uniform(34, 52) * (1.1 - .08 * row)
                if row == 0 and abs(x - tx) < 62:
                    continue
                house(g, x - w / 2, hill(x) + dy, w, h, f'nhà đồi{row}{i}')
                if rnd.random() < .42:                                           # bách nhọn xen nhà
                    X, Y, H = x + w * .62, hill(x) + dy + 8, rnd.uniform(52, 84)
                    fill(g, S([(X, Y - H), (X + 9, Y - H * .4), (X + 8, Y), (X - 8, Y), (X - 9, Y - H * .4)]), ['#2f4430', '#6d8246'], (X - 9, 0), (X + 9, 0))
        for i in range(26):                                                      # bụi cây quanh chân làng
            x = PX + rnd.uniform(-520, 640)
            foliage(g, x, hill(x) + rnd.uniform(88, 112), rnd.uniform(16, 30), rnd.uniform(11, 18), '#73843f', f'bụi{i}', 26, 7)
        warm(g, SX, 460, 1100, '#ffc877', .38)

    def fields(g):
        """Ruộng bậc thang: mỗi bậc một dải có kè đá, chia thửa theo mùa."""
        rnd = g.rng('thửa')
        n = 7
        crops = (('#d9b04e', 'lúa'), ('#7f9c46', 'nho'), ('#a87c4e', 'cày'), ('#a3b352', 'cỏ'), ('#5f9048', 'rau'))
        fill(g, L([(-520, 1000)] + [(x, level(x, 0) - 4) for x in range(-520, 2461, 20)] + [(2460, 1000)]), ['#8f9148', '#6f7a3e'])
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            x = -520 + rnd.uniform(0, 160)
            last = None
            while x < 2460:
                w = rnd.uniform(230, 470) * (.7 + .6 * t0)
                c, kind = rnd.choice([q for q in crops if q[1] != last])
                last = kind
                X = [x + w * q / 14 for q in range(15)]
                top, bot = [(q, level(q, t0)) for q in X], [(q, level(q, t1)) for q in X]
                path = L(top + bot[::-1])
                y0, y1 = min(p[1] for p in top), max(p[1] for p in bot)
                fill(g, path, [mix(c, NANG, .34), c, shade(c, -.16)], (0, y0), (0, y1))
                with g.clip(path):
                    if kind in ('lúa', 'cày', 'rau'):                              # luống chạy theo đường đồng mức
                        m = 5 + i
                        for q in range(1, m):
                            u = lerp(t0, t1, q / m)
                            g.line([(p, level(p, u)) for p in X], 1.4 + .5 * i, shade(c, -.38 if q % 2 else .30), .5)
                    elif kind == 'nho':
                        for q in range(int(w / (15 + 5 * i))):
                            xx = x + q * (15 + 5 * i)
                            for u in (.3, .72):
                                yy = level(xx, lerp(t0, t1, u))
                                g.ellipse(xx, yy, 5 + 1.6 * i, 3.4 + 1.1 * i, shade('#5f7a34', rnd.uniform(-.2, .3)), outline=False, shade_k=0)
                                g.ellipse(xx - 3, yy + 4 + i, 5 + 1.6 * i, 1.6 + .4 * i, '#4a4a2a', outline=False, shade_k=0, alpha=.45)
                x += w + 4
            edge = [(q, level(q, t1)) for q in range(-520, 2461, 20)]             # kè đá mép ruộng
            h = 7 + 3.4 * i
            fill(g, L([(p, q - h * .5) for p, q in edge] + [(p, q + h * .6) for p, q in edge[::-1]]), ['#d8c096', '#6d5a4a'], (0, 600), (0, 860))
            for p, q in edge[::1]:
                for e in (0, 10):
                    g.ellipse(p + e + rnd.uniform(-3, 3), q + rnd.uniform(-1, 2), 5 + .7 * i, h * .42, shade('#b7a07c', rnd.uniform(-.3, .32)), outline=False, shade_k=0)
            g.line([(p, q - h * .5) for p, q in edge], 1.8 + .25 * i, NANG, .75)
        # đường mòn ngoằn ngoèo từ chân đồi lên làng
        way = [(800, 990), (838, 900), (880, 848), (1010, 812), (1190, 786), (1238, 750), (1120, 714), (968, 688), (958, 650), (1070, 614), (1150, 574), (1124, 530), (1096, 498)]
        path = []
        for k in range(len(way) - 1):                                            # nối mốc thành đường cong trơn, thu nhỏ dần
            p0, p1, p2, p3 = way[max(0, k - 1)], way[k], way[k + 1], way[min(len(way) - 1, k + 2)]
            for q in range(14):
                t = q / 14
                path.append(tuple(.5 * (2 * p1[e] + (p2[e] - p0[e]) * t + (2 * p0[e] - 5 * p1[e] + 4 * p2[e] - p3[e]) * t * t + (3 * p1[e] - p0[e] - 3 * p2[e] + p3[e]) * t ** 3) for e in (0, 1)))
        for grow, c, a in ((1.4, '#6d5636', .5), (1., '#edd3a0', 1.), (.35, '#fff0cc', .5)):
            for q, (x, y) in enumerate(path):
                r = lerp(36, 4.5, (q / len(path)) ** .55) * grow
                g.ellipse(x, y, r, r * .46, c, outline=False, shade_k=0, alpha=a if a == 1. else a * .5)
        for i, (x, u) in enumerate(((180, .72), (420, .50), (1560, .62), (1840, .80), (1380, .33), (620, .90))):       # cây lẻ đổ bóng dài sang trái
            y, r = level(x, u), 20 + 26 * u
            g.ellipse(x - r * 1.5, y + 3, r * 1.7, r * .24, '#4b4630', outline=False, shade_k=0, alpha=.45)
            g.line([(x, y + 2), (x, y - r * 1.1)], r * .20, '#5a4232')
            foliage(g, x, y - r * 1.75, r * 1.12, r * .92, '#7f8f3e', f'cây ruộng{i}', 70, r * .30)
        for x, u in ((1500, .955), (1580, .93), (300, .93)):                          # đụn rơm
            y = level(x, u)
            g.ellipse(x - 32, y + 2, 46, 6, '#4b4630', outline=False, shade_k=0, alpha=.45)
            fill(g, S([(x - 25, y + 2), (x - 24, y - 24), (x, y - 50), (x + 24, y - 24), (x + 25, y + 2)]), ['#9a7a3c', '#f3d07a'], (x - 25, 0), (x + 25, 0))
        warm(g, 1900, 600, 1000, '#ffc877', .30)

    def sheep(g):
        rnd = g.rng('cừu')
        for i in range(9):
            x = 330 + i * 38 + rnd.uniform(-14, 14) + (3 * math.sin(g.t * .3 + i) if gio else 0)
            y = level(x, .80) + rnd.uniform(-6, 8)
            nod = max(0., math.sin(g.t * .5 + i * 1.9)) * 4
            g.ellipse(x - 14, y + 1, 17, 3, '#4b4630', outline=False, shade_k=0, alpha=.4)
            for q in (-6, 5):
                g.line([(x + q, y - 5), (x + q, y + 1)], 2.2, '#3f332e')
            g.ellipse(x, y - 11, 12.5, 8.4, '#f3e6cb', outline=False, shade_k=.3)
            g.ellipse(x + 12, y - 11 + nod, 4.6, 5.4, '#4a3c36', outline=False, shade_k=0)

    def chimneys(g):
        for i, x in enumerate((900, 1210, 1330)):
            smoke(g, x, hill(x) + 6, 130, 17, '#f0e2cc', .17, 5, .06 if gio else .02, f'khói bếp{i}', -44)
        rnd = g.rng('chim chiều')
        for i in range(7):                                                       # đàn chim bay về tháp
            u = (g.t * .012 + i * .021 + .32) % 1.
            x, y = lerp(260, 1500, u), 330 - 90 * math.sin(u * 2.6) + rnd.uniform(-16, 16)
            f = 5 * math.sin(g.t * 9 + i * 1.3)
            g.curve([(x - 9, y - 2 - f), (x, y), (x + 9, y - 2 - f)], 2.2, '#4a3a44', .85)

    def near_wall(g):
        """Tường đá xếp khan bên phải, cổng gỗ, giỏ nho; bụi hoa ven đường bên trái."""
        c = '#b09a78'
        contact(g, 1800, 890, 620, 12, .5)
        q = S([(1240, 892), (1236, 800), (1262, 764), (1440, 752), (1700, 760), (2060, 744), (2460, 756), (2460, 892)])
        rubble(g, 1230, 2460, 738, 894, c, 46, 'tường khan', q)
        with g.clip(q):
            fill(g, R(1230, 738, 1230, 160), [('#2a1c28', .02), ('#2a1c28', .42)])
        rnd = g.rng('đá phủ')
        x = 1246
        while x < 2440:                                                          # đá phủ đỉnh tường ăn nắng
            w = rnd.uniform(44, 78)
            y = 760 - 8 * math.sin((x - 1240) * .006)
            tone = rnd.uniform(-.14, .12)
            fill(g, S([(x + 1, y + 13), (x + 4, y - 7), (x + w * .5, y - 12), (x + w - 5, y - 6), (x + w - 2, y + 12)]), [mix(shade(c, tone), NANG, .55), shade(c, tone - .34)])
            g.line([(x + 2, y + 14), (x + w - 2, y + 14)], 4, '#3a2a28', .75)
            g.line([(x + w - 1, y - 5), (x + w - 1, y + 13)], 3, '#3a2a28', .6)
            x += w
        for i, (x, y, r) in enumerate(((1300, 760, 30), (1820, 760, 40), (1960, 880, 46), (1262, 890, 34))):           # thường xuân, bụi
            foliage(g, x, y, r * 1.5, r * .7, '#6f8440', f'ivy{i}', 60, 9)
        x, y = 1560, 748                                                          # giỏ nho và bình gốm để trên tường
        fill(g, S([(x - 42, y - 30), (x - 34, y + 4), (x + 34, y + 4), (x + 42, y - 30)]), ['#8a6236', '#d3a35c'], (x - 40, 0), (x + 40, 0))
        for j in range(3):
            g.curve([(x - 40, y - 22 + j * 10), (x, y - 18 + j * 10), (x + 40, y - 22 + j * 10)], 2.4, '#5a3c22', .7)
        for i in range(20):
            g.ellipse(x + rnd.uniform(-33, 33), y - 34 + rnd.uniform(-9, 6), 7.5, 7.5, rnd.choice(('#5a3a5c', '#6f4a6d', '#48304e')), outline=False, shade_k=.4)
        g.curve([(x - 40, y - 30), (x, y - 88), (x + 40, y - 30)], 5, '#7a5430')
        fill(g, S([(1650, 750), (1636, 716), (1650, 686), (1656, 668), (1684, 668), (1690, 686), (1704, 716), (1690, 750)]), ['#7a452e', '#d98a56'], (1636, 0), (1704, 0))
        g.ellipse(1670, 668, 15, 4, '#4a2a20', outline=False, shade_k=0)
        g.curve([(1690, 684), (1716, 692), (1702, 718)], 6, '#b5653f')

    def tree(g):
        """Cây sồi già bên trái đóng khung làng, có ghế thân gỗ."""
        x, y = 210, 892
        g.ellipse(x - 190, y + 6, 330, 17, '#3a2f30', outline=False, shade_k=0, alpha=.5)
        c = '#6d5040'
        for pts, w0, w1 in (([(x, y + 4), (x + 12, 720), (x - 4, 560), (x + 24, 420)], 88, 46), ([(x + 4, 600), (x + 110, 470), (x + 236, 392)], 40, 17), ([(x - 2, 580), (x - 100, 440), (x - 220, 360)], 42, 18), ([(x + 18, 460), (x + 60, 330), (x + 130, 230)], 30, 13)):
            g.limb(pts, w0, w1, c, outline=False)
            g.curve([(p + w0 * .24, q) for p, q in pts], w1 * .5, mix(c, NANG, .5), .55, blur=5)
            for k in (-.3, -.12, .06):                                            # vỏ nứt dọc
                g.curve([(p + w0 * k * (1 - .4 * i / len(pts)), q) for i, (p, q) in enumerate(pts)], 2.4, shade(c, -.6), .5)
        for q in (-1, 1):
            g.curve([(x + q * 34, 800), (x + q * 60, 872), (x + q * 112, 896)], 24, shade(c, -.12))

    def leaves(g):
        """Tán sồi: mảng lá dày phía trên trái, mép phải ăn nắng."""
        for i, (x, y, rx, ry) in enumerate(((-90, 250, 260, 170), (150, 150, 270, 170), (380, 210, 200, 130), (470, 352, 118, 66), (60, 360, 170, 84), (300, 40, 300, 150), (-250, 120, 240, 200))):
            foliage(g, x, y, rx, ry, '#6f9040', f'tán{i}', int(rx * ry / 105), 21, .42)

    def road(g):
        base = R(-500, 872, 2920, 540)
        fill(g, base, ['#83994a', '#6f8a42', '#547038'], stops=[0, .3, 1])
        tex(g, base, 'dat', 1.8, .32, 'Overlay', sx=2.6)
        way = S([(1180, 868), (640, 872), (-120, 960), (-520, 1060), (-520, 1420), (2440, 1420), (2440, 1090), (1900, 960)])
        fill(g, way, ['#dcbd8a', '#c9a472', '#a07d55'], (0, 870), (0, 1300))
        tex(g, way, 'dat', 1.6, .36, 'Overlay', sx=2.4)
        tex(g, way, 'min', 1.1, .14, 'Overlay', sx=1.6)
        for pts, w in (([(824, 880), (720, 960), (520, 1110), (80, 1420)], 26), ([(884, 880), (872, 960), (846, 1110), (780, 1420)], 26)):       # vệt bánh xe bò
            g.curve(pts, w, '#8f6e48', .42, blur=5)
            g.curve([(p[0] + 7, p[1] - 5) for p in pts], w * .3, '#f3dba8', .5, blur=2)
        rnd = g.rng('sỏi đường')
        for _ in range(130):
            v = rnd.random() ** .8
            x, y, r = rnd.uniform(-400, 2300), lerp(886, 1300, v), lerp(2.4, 9, v) * rnd.uniform(.6, 1.2)
            g.ellipse(x - r * .9, y + r * .3, r * 1.4, r * .4, '#5f4836', outline=False, shade_k=0, alpha=.4)
            g.ellipse(x, y, r, r * .6, shade('#d3b98e', rnd.uniform(-.25, .3)), outline=False, shade_k=0)
        for x0, x1, y, n in ((-480, 560, 884, 190), (1240, 2400, 896, 190), (-480, 120, 940, 90), (1960, 2420, 976, 90)):
            grass(g, x0, x1, y, 40, '#8fa84a', f'cỏ đường{x0}{y}', n, 3.2, 10, 8)
        for _ in range(42):                                                      # hoa dại ven đường
            x = rnd.choice((rnd.uniform(-450, 480), rnd.uniform(1260, 2380)))
            y = rnd.uniform(850, 884)
            g.ellipse(x, y, 5, 5, rnd.choice(('#d9503c', '#f2e2b4', '#e8b43e', '#8a6fa8')), outline=False, shade_k=0)
        soft(g, L([(-500, 880), (420, 884), (260, 990), (-500, 1080)]), '#2f2638', .34, 34)       # bóng tán cây
        soft(g, L([(1236, 888), (2420, 888), (2420, 950), (1100, 946)]), '#2f2638', .34, 16)      # bóng tường đổ về máy
        fade_top(g, 870, 886)

    def near(g):
        rnd = g.rng('cỏ gần')
        for x0, x1 in ((-460, 200), (1780, 2400)):
            for _ in range(30):
                x, h = rnd.uniform(x0, x1), rnd.uniform(180, 380)
                k = rnd.uniform(-70, 40)
                g.curve([(x, 1420), (x + k * .4, 1420 - h * .6), (x + k, 1420 - h)], 11, _front(rnd.choice(('#8f8f3c', '#b7a24a', '#6f7a34'))))

    b.layer(.05, _tranh_sang(sky), live=True)
    b.layer(.15, mountains)
    b.layer(.36, village)
    b.layer(.361, chimneys, live=True)
    b.layer(.58, fields)
    if cuu:
        b.layer(.581, sheep, live=True)
    b.layer(.90, tree)
    b.layer(.905, leaves)
    b.layer(.95, near_wall)
    b.layer(1., road)
    b.layer(1.6, near, blur=11)
    b.light(SX, SY, 620, '#ffd38a', .34, depth=.06)


# ================================================================ HC-BG-029
@asset('HC-BG-029', 'Sảnh đá có lò sưởi và cửa vòm', era='MED', basis='sảnh nhà đá Trung cổ thế kỷ XIII–XIV dựng chung chung: lò sưởi xây tường có chụp đá, cửa vòm nhọn, trần dầm gỗ, thảm treo dệt lưới thoi', look='med_lang_chieu')
def sanh_da(b, lua=True, cua='mo', ban=True):
    """Trong sảnh đá: lò sưởi bên trái, cửa vòm mở ra sân nắng chiều bên phải. Mark: 'lo' bên phải lò sưởi, quay TRÁI là sưởi tay; 'giua' giữa sảnh dưới thảm treo;
    'cua' cạnh ngưỡng cửa, quay TRÁI là vừa bước vào. lua=False: lò nguội; cua: 'mo' | 'dong' (cánh gỗ khép, chỉ còn khe sáng); ban=False: bỏ ghế dài và bàn nhỏ dưới thảm."""
    b.floor = 895
    b.mark('lo', 800)
    b.mark('giua', 1010)
    b.mark('cua', 1270)
    b.sky = '#2a1c18'
    LX, CX, CW, CY = 548, 1470, 264, 470                                          # tâm lò, tâm cửa, bề rộng cửa, chân vòm
    DA, NANG, LUA = '#a4927a', '#ffd694', '#ff9a42'
    mo = cua == 'mo'
    kd = 1. if mo else .18

    def vom(x, w, y0, y1, k=.92):
        """Đường vòm nhọn: chân cột y1, chân vòm y0."""
        p = skia.Path()
        p.moveTo(x - w / 2, y1)
        p.lineTo(x - w / 2, y0)
        p.cubicTo(x - w / 2, y0 - w * .42 * k, x - w * .20, y0 - w * .72 * k, x, y0 - w * .86 * k)
        p.cubicTo(x + w * .20, y0 - w * .72 * k, x + w / 2, y0 - w * .42 * k, x + w / 2, y0)
        p.lineTo(x + w / 2, y1)
        p.close()
        return p

    def outside(g):
        """Sân ngoài cửa: nắng chiều, giếng, cây ô liu, tường rào, đồi xa."""
        x0, w = CX - 420, 840
        g.vgrad(x0, 120, w, 520, ['#6fa6c8', '#d6dcc0', '#ffd894'])
        g.glow(CX + 150, 420, 330, '#fff0c0', .8)
        fill(g, L([(x0, 640), (x0, 560), (CX - 200, 528), (CX - 60, 546), (CX + 90, 510), (CX + 420, 556), (CX + 420, 700)]), ['#a9a87a', '#8f9560'])
        for i in range(7):
            x = CX - 160 + i * 52
            fill(g, S([(x, 520 - 14 * (i % 3)), (x + 8, 552), (x + 6, 580), (x - 6, 580), (x - 8, 552)]), ['#5f7040', '#8f9a58'], (x - 8, 0), (x + 8, 0))
        rubble(g, x0, x0 + w, 584, 716, '#c9ae84', 38, 'rào sân')
        fill(g, R(x0, 574, w, 15), ['#ffe2ac', '#c9a878'])
        fill(g, R(x0, 700, w, 420), ['#e6c48c', '#c79c66'], (0, 700), (0, 930))
        tex(g, R(x0, 700, w, 420), 'dat', 1.6, .35, 'Overlay', sx=2.4)
        x, y = CX + 66, 806                                                      # giếng nước mái gỗ
        g.ellipse(x - 70, y + 4, 120, 13, '#6d4f3a', outline=False, shade_k=0, alpha=.45)
        for q in (-1, 1):
            g.line([(x + q * 43, y - 50), (x + q * 43, y - 148)], 9, '#6a4830')
        fill(g, L([(x - 74, y - 140), (x, y - 192), (x + 74, y - 140)]), ['#8a5a3a', '#d3935a'], (x - 70, 0), (x + 70, 0))
        g.line([(x, y - 146), (x, y - 84)], 3, '#4a3424')
        g.rect(x - 11, y - 88, 22, 22, '#7a5436', outline=False, r=3)
        rubble(g, x - 52, x + 52, y - 54, y + 6, '#c4aa84', 24, 'giếng', R(x - 52, y - 54, 104, 60, 8))
        g.rect(x - 57, y - 60, 114, 13, '#e6cba0', outline=False, r=5)
        x, y = CX - 96, 760                                                       # cây ô liu trong sân
        g.curve([(x, y), (x + 8, y - 60), (x - 4, y - 110)], 17, '#6d5642')
        foliage(g, x - 2, y - 156, 72, 58, '#8a9a62', 'ô liu', 170, 11)

    def wall(g):
        """Tường đá hộc, khoét cửa vòm và hai cửa sổ hẹp; đá khuôn cửa ăn nắng."""
        full = R(-500, -300, 2920, 1200)
        w = cut(full, vom(CX, CW, CY, 900))
        rubble(g, -500, 2420, -300, 896, DA, 66, 'tường sảnh', w)
        with g.clip(w):
            fill(g, full, [('#1a1220', .62), ('#1a1220', .06), ('#1a1220', .30)], (0, 60), (0, 896), [0, .52, 1])
        for sg in (-1, 1):
            for j in range(6):
                y = CY + 6 + j * 72
                x = CX + sg * (CW / 2 + 20)
                ww = 40 if j % 2 else 54
                tone = (-.05, .08, -.12)[j % 3]
                fill(g, R(x - ww / 2 + sg * (ww - 40) / 2, y, ww, 69, 4), [shade('#c4ab86', tone + .1), shade('#c4ab86', tone - .22)])
        for sg in (-1, 1):                                                       # đá khuôn vòm xếp nan quạt mỗi nửa, khóa vòm ở đỉnh
            half = skia.Path()
            w2 = CW + 42
            half.moveTo(CX + sg * w2 / 2, CY + 4)
            half.cubicTo(CX + sg * w2 / 2, CY - w2 * .386, CX + sg * w2 * .20, CY - w2 * .662, CX, CY - w2 * .791)
            pm = skia.PathMeasure(half, False)
            m, ln = 7, pm.getLength() - 16
            for i in range(m):
                pos, tan = pm.getPosTan(ln * (i + .5) / m)
                with g.at(pos.x(), pos.y(), rot=math.degrees(math.atan2(tan.y(), tan.x()))):
                    tone = (-.10, .08, -.02)[(i + (sg > 0)) % 3]
                    fill(g, R(-ln / m / 2 + 1.5, -25, ln / m - 3, 50, 4), [shade('#c4ab86', tone + .10), shade('#c4ab86', tone - .20)])
        ky = CY - (CW + 42) * .791
        fill(g, L([(CX - 25, ky - 34), (CX + 25, ky - 34), (CX + 15, ky + 28), (CX - 15, ky + 28)]), [shade('#d0b890', .12), shade('#c4ab86', -.12)])
        g.c.drawPath(vom(CX, CW, CY, 900), g.stroke_paint(NANG, 7, .75 * kd, 2))
        # hốc cửa sổ hẹp bên trái tường (nắng không rọi thẳng)
        for x in (196, 1858):
            p = vom(x, 74, 330, 520, .8)
            g.c.drawPath(vom(x, 104, 326, 536, .8), g.paint(shade('#b89f7c', -.08)))
            fill(g, p, ['#cfe0dc', '#ffe3ae'] if mo else ['#8fa6b4', '#c9b490'])
            for q in range(1, 6):
                g.line([(x - 37, 262 + q * 44), (x + 37, 262 + q * 44)], 3, '#3a2c28', .7)
            for q in (-12, 12):
                g.line([(x + q, 260), (x + q, 520)], 3, '#3a2c28', .7)
            _ray(g, x, 420, 230, NANG, .30)
        warm(g, CX, 640, 560, NANG, .46 * kd, sy=1.1)
        warm(g, LX, 690, 760, LUA, .50 if lua else 0., sy=.9)
        falloff(g, 980, 560, 1500, '#140c16', .50, inner=.32)

    def beams(g):
        """Trần dầm gỗ: ván, dầm ngang to, chống chéo trên công xon đá."""
        c = '#6b4a32'
        fill(g, R(-500, -300, 2920, 400), ['#1a1114', '#3a261c'])
        planks_h(g, -500, 2420, 34, 100, 22, '#543926', 'ván trần')
        for x in range(-420, 2460, 290):                                         # đầu dầm nhìn trực diện, ăn sáng lửa
            fill(g, R(x - 34, 26, 68, 86, 3), [shade(c, -.10), shade(c, -.46)])
            g.c.drawPath(R(x - 34, 26, 68, 86, 3), g.stroke_paint('#1c110c', 4))
            for r in (22, 14, 7):
                g.c.drawPath(O(x, 70, r, r * 1.15), g.stroke_paint('#2c1a10', 2, .6))
            g.poly([(x - 30, 122), (x + 30, 122), (x + 22, 158), (x + 8, 176), (x - 8, 176), (x - 22, 158)], shade('#b89f7c', -.18), outline=False, shade_k=.35, smooth=False)
        timber(g, [(-500, 118), (2420, 118)], 26, c=c, hi=.3)
        warm(g, LX, 160, 620, LUA, .30 if lua else 0., sy=.4)

    def tapestry(g):
        """Thảm treo dệt lưới thoi và bông bốn cánh; không huy hiệu."""
        x0, x1, y0, y1 = 900, 1200, 236, 546
        g.line([(x0 - 30, y0 - 8), (x1 + 30, y0 - 8)], 11, '#7a5230')
        for x in (x0 - 30, x1 + 30):
            g.ellipse(x, y0 - 8, 10, 10, '#c99a54', outline=False)
        soft(g, R(x0 + 12, y0 + 10, x1 - x0, y1 - y0 + 8), '#120a10', .55, 12)
        q = L([(x0, y0)] + [(x1, y0)] + [(x1 + 3, y1)] + [(lerp(x1, x0, i / 12), y1 + (11 if i % 2 else 0)) for i in range(1, 12)] + [(x0 - 3, y1)])
        fill(g, q, ['#8f3b34', '#6f2c2c'])
        with g.clip(q):
            for a, c in ((12, '#d9ac58'), (22, '#33506a'), (40, '#d9ac58')):
                g.c.drawPath(R(x0 + a, y0 + a, x1 - x0 - 2 * a, y1 - y0 - 2 * a), g.stroke_paint(c, 8 if c != '#33506a' else 14))
            X, Y = (x0 + x1) / 2, (y0 + y1) / 2
            for r in range(-1, 2):                                               # lưới thoi, mỗi ô một bông bốn cánh
                for q in range(-1, 2):
                    x, y = X + q * 66, Y + r * 70
                    c = ('#d9793e', '#5f8f8a', '#e9dcc0')[(q + 2 * r) % 3]
                    g.poly([(x, y - 33), (x + 31, y), (x, y + 33), (x - 31, y)], shade(c, -.10), outline=False, smooth=False, shade_k=0)
                    g.poly([(x, y - 22), (x + 21, y), (x, y + 22), (x - 21, y)], '#6f2c2c', outline=False, smooth=False, shade_k=0)
                    for a, d in ((0, -7), (7, 0), (0, 7), (-7, 0)):
                        g.ellipse(x + a, y + d, 5, 5, '#e6c274', outline=False, shade_k=0)
            tex(g, R(x0, y0, x1 - x0, y1 - y0 + 12), 'go', .5, .30, 'Overlay')
            for i in range(9):                                                   # nếp rũ
                x = lerp(x0, x1, (i + .5) / 9)
                g.line([(x, y0), (x + 2, y1 + 10)], 13, '#1a0c14', .14, blur=5)
        for i in range(31):
            x = lerp(x0, x1, i / 30)
            yy = y1 + (6 if (i // 2) % 2 else 2)
            g.line([(x, yy), (x, yy + 17)], 2.6, '#d9ac58', .85)

    def pot(g):
        """Củi trên giá và nồi treo xích, vẽ trước ngọn lửa."""
        for a, d, w in (((-82, 846), (60, 838), 25), ((-54, 830), (86, 846), 23), ((-40, 822), (52, 816), 20)):
            timber(g, [(LX + a[0], a[1]), (LX + d[0], d[1])], w, c='#4a2a1a')
            g.ellipse(LX + d[0], d[1], w * .3, w * .48, '#b98a5a', outline=False)
        # nồi treo xích
        g.line([(LX, 604), (LX, 690)], 4, '#1a1414')
        g.curve([(LX - 40, 712), (LX, 684), (LX + 40, 712)], 5, '#1a1414')
        fill(g, S([(LX - 46, 712), (LX - 50, 744), (LX - 26, 772), (LX + 26, 772), (LX + 50, 744), (LX + 46, 712)]), ['#1c1818', '#4a3f3c', '#1c1818'], (LX - 50, 0), (LX + 50, 0))
        g.ellipse(LX, 712, 46, 8, '#2f2826', outline=False, shade_k=0)
        if lua:
            g.curve([(LX - 44, 756), (LX - 22, 774), (LX + 22, 774), (LX + 44, 756)], 5, '#ff9a42', .85, blur=2)

    def hearth(g):
        """Lò sưởi: bệ đá, hai trụ, chụp đá hình thang chạy lên trần, xà gỗ đặt bình."""
        c = '#b9a282'
        contact(g, LX, 894, 270, 12, .6)
        hood = L([(LX - 206, 560), (LX - 128, 118), (LX + 128, 118), (LX + 206, 560)])
        rubble(g, LX - 210, LX + 210, 110, 562, c, 58, 'chụp lò', hood)
        with g.clip(hood):
            fill(g, R(LX - 210, 110, 420, 452), [('#1a1018', .55), ('#1a1018', .10)], (0, 118), (0, 500))
            fill(g, R(LX - 210, 110, 420, 452), [('#1a1018', .42), ('#1a1018', 0.), (NANG, .10)], (LX - 206, 0), (LX + 206, 0), [0, .5, 1])
        g.line([(LX + 128, 118), (LX + 206, 560)], 5, mix(c, NANG, .6), .7)
        for sg in (-1, 1):                                                       # trụ
            x = LX + sg * 172
            rubble(g, x - 38, x + 38, 606, 890, shade(c, -.05), 44, f'trụ lò{sg}', R(x - 38, 606, 76, 284))
            fill(g, R(x - 38, 606, 76, 284), [('#1a1018', .38), ('#1a1018', 0.), ('#1a1018', .30)], (x - 38, 0), (x + 38, 0))
        inner = R(LX - 134, 606, 268, 284)
        fill(g, inner, ['#120b0c', '#2a1712'])
        bricks(g, LX - 134, LX + 134, 606, 890, '#4a2e26', 44, 20, 'lưng lò', -.5, inner, .8)
        g.poly([(LX - 60, 890), (LX - 46, 640), (LX, 606), (LX + 46, 640), (LX + 60, 890)], '#0c0708', outline=False, shade_k=0, alpha=.55, smooth=True)
        timber(g, [(LX - 232, 582), (LX + 232, 582)], 46, c='#7a5234', hi=.35)     # xà gỗ
        for x in (LX - 170, LX + 170):
            g.ellipse(x, 582, 6, 6, '#2c1a10', outline=False)
        for x, h, w, col in ((LX - 150, 66, 20, '#9a5a3a'), (LX - 96, 44, 24, '#5f7f86'), (LX + 118, 54, 15, '#c9a24e'), (LX + 160, 54, 15, '#c9a24e')):       # bình gốm, đế nến đồng
            y = 559
            if w > 16:
                fill(g, S([(x - w * .5, y), (x - w, y - h * .45), (x - w * .4, y - h * .8), (x - w * .55, y - h), (x + w * .55, y - h), (x + w * .4, y - h * .8), (x + w, y - h * .45), (x + w * .5, y)]), [shade(col, -.3), shade(col, .4)], (x - w, 0), (x + w, 0))
            else:
                g.poly([(x - 15, y), (x + 15, y), (x + 4, y - 9), (x - 4, y - 9)], col, outline=False, shade_k=.3, smooth=False)
                g.line([(x, y - 6), (x, y - 26)], 5, col)
                g.rect(x - 6, y - 54, 12, 29, '#f1e4c4', outline=False, r=2)
        g.rect(LX - 150, 874, 300, 18, shade(c, -.1), outline=False, shade_k=.3)
        for x in (LX - 70, LX + 70):                                             # giá sắt gác củi
            g.line([(x, 876), (x, 812)], 9, '#241c1c')
            g.ellipse(x, 806, 8, 8, '#3a2e2c', outline=False)
        g.line([(LX - 86, 852), (LX + 86, 852)], 7, '#241c1c')
        if not lua:
            pot(g)
        # củi xếp chồng cạnh lò
        rnd = g.rng('củi')
        for j in range(4):
            for i in range(5 - (j % 2)):
                x, y = LX - 326 + i * 25 + (12 if j % 2 else 0), 878 - j * 23
                r = rnd.uniform(11, 13.5)
                g.ellipse(x, y, r, r, '#c99c68', outline=False, shade_k=.3)
                g.c.drawPath(O(x, y, r, r), g.stroke_paint('#4a3020', 3.4))
                g.c.drawPath(O(x, y, r * .5, r * .5), g.stroke_paint('#8a6038', 1.6, .8))
        warm(g, LX, 760, 330, LUA, .62 if lua else 0.)

    def furniture(g):
        """Ghế dài và rương gỗ dưới thảm treo, đế nến đứng, cánh cửa gỗ mở vào tường."""
        if ban:
            c = '#7d5738'
            contact(g, 1050, 892, 176, 9, .5)
            fill(g, R(900, 770, 300, 116, 4), [shade(c, .14), shade(c, -.34)])     # rương gỗ có nẹp sắt
            planks_h(g, 904, 1196, 800, 884, 42, c, 'rương', path=R(904, 800, 292, 84))
            fill(g, R(890, 758, 320, 40, 12), [shade(c, .36), shade(c, -.12)])
            for x in (944, 1050, 1156):
                g.line([(x, 758), (x, 886)], 13, '#3a302e', cap='butt')
                for y in (772, 812, 850, 878):
                    g.ellipse(x, y, 3.2, 3.2, '#a3978c', outline=False, shade_k=0)
            g.rect(1036, 792, 28, 34, '#54483f', outline=False, r=4)
            g.ellipse(1050, 806, 4.4, 5.4, '#171010', outline=False, shade_k=0)
            fill(g, S([(1090, 758), (1094, 734), (1130, 726), (1180, 732), (1192, 758)]), ['#b86a4a', '#7c3f34'])      # chăn len gấp
            g.curve([(1094, 744), (1140, 738), (1188, 746)], 4, '#e6c274', .8)
            fill(g, S([(920, 757), (914, 742), (926, 734), (972, 734), (982, 744), (978, 757)]), ['#e0bd84', '#94683e'])    # ổ bánh, bình thiếc
            g.curve([(1026, 716), (1050, 722), (1028, 746)], 6, '#7d8284')
            fill(g, L([(994, 758), (1000, 722), (1002, 704), (1026, 704), (1028, 722), (1034, 758)]), ['#5f6466', '#d0d2ca', '#7d8284'], (994, 0), (1034, 0), [0, .62, 1])
            g.line([(999, 704), (1029, 704)], 6, '#a9ada8')
        x = CX - CW / 2 - 64                                                      # cánh cửa mở áp vào tường bên trái cửa
        if mo:
            q = L([(CX + CW / 2 + 40, 892), (CX + CW / 2 + 40, 392), (CX + CW / 2 + 176, 340), (CX + CW / 2 + 176, 905)])
            planks_v(g, CX + CW / 2 + 36, CX + CW / 2 + 180, 330, 906, 34, '#7a5232', 'cánh cửa', path=q)
            with g.clip(q):
                fill(g, R(CX + CW / 2 + 36, 330, 150, 580), [('#1a1018', .10), ('#1a1018', .50)], (CX + CW / 2 + 36, 0), (CX + CW / 2 + 180, 0))
            for y0, y1 in ((478, 452), (760, 770)):
                g.line([(CX + CW / 2 + 40, y0), (CX + CW / 2 + 164, y1)], 13, '#2e2624')
            g.c.drawPath(O(CX + CW / 2 + 150, 636, 14, 17), g.stroke_paint('#2e2624', 6))
        else:
            q = vom(CX, CW - 6, CY, 892)
            planks_v(g, CX - CW / 2, CX + CW / 2, 210, 894, 38, '#7a5232', 'cánh cửa', path=q)
            for y in (520, 770):
                g.line([(CX - CW / 2 + 8, y), (CX + CW / 2 - 30, y)], 15, '#2e2624')
            g.c.drawPath(O(CX + CW / 2 - 48, 660, 15, 18), g.stroke_paint('#2e2624', 7))
        warm(g, LX + 160, 820, 640, LUA, .32 if lua else 0.)
        warm(g, CX, 780, 520, NANG, .40 * kd)

    def floor(g):
        base = R(-500, 872, 2920, 540)
        fill(g, base, ['#9a8a74', '#a3927a', '#7d6d5e'], stops=[0, .3, 1])
        with g.clip(base):
            _san_lat(g, '#a08f78', 'sàn sảnh', 190, 1000, 872, '#4a3c36', .5, .20, .75)
        tex(g, base, 'dat', 1.8, .34, 'Overlay', sx=2)
        falloff(g, 1000, 890, 1350, '#140c16', .62, inner=.2, sy=.55)
        if lua:
            pool(g, LX + 30, 930, 520, 96, LUA, .85)
        q = [(CX - CW / 2, 880), (CX + CW / 2, 880), (CX - 60, 1120), (CX - 620, 1120)]          # vệt nắng qua cửa đổ chếch vào sảnh
        soft(g, L(q), NANG, .72 * kd, 15, 'Screen')
        soft(g, L([(CX - CW / 2 + 20, 880), (CX + CW / 2 - 30, 880), (CX - 170, 1080), (CX - 540, 1080)]), '#fff0c4', .34 * kd, 22, 'Screen')
        rug = L([(812, 916), (1180, 916), (1230, 984), (772, 984)])               # tấm thảm cói dệt
        fill(g, rug, ['#a4533e', '#7c3a32'])
        with g.clip(rug):
            for i, y in enumerate((922, 932, 950, 968, 978)):
                g.line([(740, y), (1260, y)], (4, 3, 13, 3, 4)[i], ('#e6c274', '#33506a', '#e6c274', '#33506a', '#e6c274')[i], .85)
            for i in range(20):
                x = 760 + i * 25
                g.poly([(x, 950), (x + 9, 944), (x + 18, 950), (x + 9, 956)], '#7c3a32', outline=False, shade_k=0, smooth=False)
        g.line([(812, 916), (1180, 916)], 2, '#ffe0a0', .5)
        soft(g, R(-500, 866, 2920, 24), '#140c16', .5, 9)
        fade_top(g, 872, 888)

    def fire(g):
        if not lua:
            return
        for i, (dx, h, k) in enumerate(((-64, 46, .8), (-30, 66, 1.), (26, 64, .95), (60, 44, .8), (0, 52, .9))):
            flame(g, LX + dx, 838, h, .95, .20, 7. + i * .7, i * 1.9)
        g.glow(LX, 820, 210 + 9 * math.sin(g.t * 7), LUA, .62)
        g.glow(LX, 836, 90, '#ffe2a0', .5)
        pot(g)
        rnd = g.rng('tàn lửa')
        for i in range(13):
            u = (g.t * rnd.uniform(.25, .5) + rnd.random()) % 1.
            x = LX + rnd.uniform(-60, 60) + 16 * math.sin(g.t * 2 + i)
            g.ellipse(x, 830 - 190 * u, 2.2, 2.2, '#ffc56a', outline=False, shade_k=0, alpha=1 - u)
        for x in (LX + 118, LX + 160):
            _ngon(g, x, 504, 22, 74, .75)

    def beam_light(g):
        """Chùm nắng xiên từ cửa, bụi vàng trôi."""
        w = .5 + .5 * math.sin(g.t * .4)
        if mo:
            shaft(g, [(CX - 100, 330), (CX + 110, 420), (CX - 60, 1010), (CX - 560, 1010)], NANG, .20 + .04 * w, 26, (CX, 330), (CX - 330, 1010))
        rnd = g.rng('bụi sảnh')
        for i in range(34):
            u = rnd.random()
            x = lerp(CX + rnd.uniform(-110, 110), CX - 420 + rnd.uniform(-170, 170), u) + 22 * math.sin(g.t * .28 + i)
            y = lerp(400, 960, u) + 14 * math.sin(g.t * .21 + 1.7 * i)
            r = rnd.uniform(1.1, 2.7)
            g.ellipse(x, y, r, r, '#fff1c8', outline=False, shade_k=0, alpha=(.2 + .45 * (.5 + .5 * math.sin(g.t * .8 + i * 2.1))) * kd)

    def near(g):
        fill(g, R(-480, -300, 430, 1700), [_front('#6b5a4a'), _front('#a48f74')], (-480, 0), (-50, 0))
        g.rect(-480, 200, 460, 60, _front('#b39c7c'), outline=False, shade_k=.3)

    b.layer(.50, _tranh_sang(outside, CX - 420, 120, CX + 420, 1000, 1.), live=True)
    b.layer(.86, wall)
    b.layer(.865, tapestry)
    b.layer(.88, beams)
    b.layer(.92, hearth)
    b.layer(.925, _tu_sang(fire), live=True)
    b.layer(.95, furniture)
    b.layer(.97, _tu_sang(beam_light), live=True)
    b.layer(1., floor)
    b.layer(1.6, near, blur=12)
    if lua:
        b.light(LX, 800, 560, LUA, .48, flicker=.16, depth=.93)
    b.light(CX, 560, 520, NANG, .36 * kd, depth=.87)


# ================================================================ HC-BG-030
@asset('HC-BG-030', 'Phố nhỏ trong mưa, hiệu buôn kéo rèm tối', era='WW2', basis='phố buôn nhỏ thời kỳ phòng không khoảng 1940: rèm tối, cửa kính dán băng chữ thập, mép vỉa hè và chân cột đèn sơn vạch trắng, đèn đường chụp kín; không địa danh', look='ww2_pho_mua')
def pho_mua(b, mua=True, den=True, he=.8):
    """Dãy hiệu nhỏ nhìn ngang phố, bên phải mở ra một con phố lùi xa. Mark: 'hieu' trước tủ kính hiệu giữa; 'den' dưới cột đèn, lưng là phố xa.
    mua=False: tạnh mưa, mặt đường vẫn ướt; den=False: tắt đèn đường; he: độ sáng khe rèm (0 tối hẳn … 1)."""
    b.floor = 895
    b.mark('hieu', 760)
    b.mark('den', 1345)
    b.sky = '#6d7b88'
    LAMP, GX0, GX1 = 1216, 1262, 1610                                             # cột đèn, hai mép khoảng phố lùi xa
    AM = '#ffbe6e'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#4f6072', '#8497a6', '#b9c4c8'], [0, .55, 1.])
        smoke_tex(g, R(-500, -300, 2920, 1000), '#3f4d5c', .75, 2.8, sx=2.2)
        smoke_tex(g, R(-500, -300, 2920, 1000), '#dfe6e8', .42, 2.1, sx=2.8, off=(300, 90))

    def far_street(g):
        """Con phố lùi xa: hai dãy nhà theo phối cảnh, ống khói, mặt đường loáng."""
        P = Persp(1440, 610, 880)
        pal = ('#7d6a64', '#8b7a6e', '#6f7378', '#86685c')
        fill(g, R(600, 300, 1700, 330), [('#c4ced2', .0), ('#c4ced2', .8)])
        for i, (x, w, h) in enumerate(((1372, 44, 96), (1414, 34, 78), (1446, 42, 104), (1486, 36, 84))):                 # nhà chắn cuối phố
            fill(g, R(x, 616 - h, w, h), ['#8e9aa2', '#a3adb2'])
            fill(g, L([(x - 3, 616 - h), (x + w / 2, 596 - h), (x + w + 3, 616 - h)]), ['#7d8992', '#8a959c'])
            g.rect(x + w * .7, 584 - h, 7, 24, '#7d8992', outline=False, shade_k=0)
        dep = P.depth(.20, 1.7, 8)
        for sg in (-1, 1):
            for i, (s1, s0) in enumerate(zip(dep, dep[1:])):                       # s1 xa, s0 gần
                X = sg * 245
                H = 560 + 60 * ((i * 7 + (sg > 0) * 3) % 4)
                k = clamp((.95 - s0) / .72)
                c = mix(pal[(i + (sg > 0)) % 4], '#a3b0b8', .30 + .50 * k)
                q = [P(X, 0, s0), P(X, H, s0), P(X, H, s1), P(X, 0, s1)]
                fill(g, L(q), [shade(c, .06), shade(c, -.28)], (0, q[1][1]), (0, q[0][1]))
                g.line([q[1], q[2]], 9 * s0, shade(c, -.42))
                rf = P(X + sg * 130, H + 120, s0), P(X + sg * 130, H + 120, s1)
                g.poly([q[1], rf[0], rf[1], q[2]], shade(mix('#4d545e', '#a3b0b8', .3 + .5 * k), .0), outline=False, shade_k=0)
                for r in range(3):                                                # cửa sổ kéo rèm tối
                    for u0, u1 in ((.14, .42), (.58, .86)):
                        a, d = 1 / lerp(1 / s0, 1 / s1, u0), 1 / lerp(1 / s0, 1 / s1, u1)
                        y0 = 60 + r * 175
                        g.poly([P(X, y0, a), P(X, y0 + 105, a), P(X, y0 + 105, d), P(X, y0, d)], shade(c, -.55), outline=False, shade_k=0)
                        g.line([P(X, y0 - 3, a), P(X, y0 - 3, d)], 5 * a, shade(c, .22))
                z = 1 / lerp(1 / s0, 1 / s1, .5)
                p = P(X + sg * 60, H + 120, z)
                g.rect(p[0] - 15 * z, p[1] - 52 * z, 30 * z, 66 * z, shade(c, -.2), outline=False, shade_k=.2)
        road = [P(-245, 0, .20), P(245, 0, .20), P(245, 0, 1.9), P(-245, 0, 1.9)]
        fill(g, L(road), ['#b9c5ca', '#6d7a84', '#4c5963'], (0, 660), (0, 890), [0, .4, 1])
        for sg in (-1, 1):
            g.poly([P(sg * 245, 0, .2), P(sg * 165, 0, .2), P(sg * 165, 0, 1.9), P(sg * 245, 0, 1.9)], '#8b979d', outline=False, shade_k=0)
            for i in range(9):                                                   # mép vỉa hè sơn đứt đoạn trắng
                a, d = 1 / lerp(1 / .25, 1 / 1.05, i / 9), 1 / lerp(1 / .25, 1 / 1.05, (i + .5) / 9)
                g.line([P(sg * 165, 0, a), P(sg * 165, 0, d)], 11 * d, '#eef1ec', .85, cap='butt')
        x, y = P(-60, 0, .42)                                                     # xe đẩy phủ bạt phía xa
        g.rect(x - 26, y - 44, 58, 32, '#4d565c', outline=False, r=8)
        g.ellipse(x - 12, y - 6, 9, 9, '#2f383e', outline=False, shade_k=0)
        g.ellipse(x + 18, y - 6, 9, 9, '#2f383e', outline=False, shade_k=0)
        mist(g, 640, 60, '#c4ced2', .30, 'mưa mù', 9, 900, 2000)

    # ---------------------------------------------------------------- mặt tiền
    SHOPS = ((-470, 408, '#6b3f38', '#2f4a44', 'giày'), (-50, 408, '#80604a', '#5a2f36', 'bánh'), (370, 0, '', '', ''), (370, 470, '#6f4f47', '#27465a', 'kéo'), (852, 330, '#8b7462', '#4a5232', 'tách'),
             (1640, 420, '#74504a', '#3c3350', 'đồng hồ'), (2072, 408, '#7d6a5c', '#2f4a44', 'sách'))

    def sash(g, x, y, w, h, wall, key, lit_=False):
        """Cửa sổ tầng trên: rèm tối kéo kín, băng giấy dán chéo, bậu đá ướt."""
        g.rect(x - 11, y - 14, w + 22, 17, shade(wall, .34), outline=False, shade_k=.3)
        g.rect(x - 5, y, w + 10, h, '#cfc9ba', outline=False, shade_k=.25)
        fill(g, R(x + 3, y + 6, w - 6, h - 12), ['#1d2530', '#2f3b48'])
        fill(g, R(x + 7, y + 8, w - 14, h - 20), ['#262a30', '#1b2026'])
        for q in range(3):
            g.line([(x + 9, y + 26 + q * h * .28), (x + w - 9, y + 26 + q * h * .28)], 1.6, '#3f464e', .8)
        for q0, q1 in ((y + 6, y + h / 2), (y + h / 2, y + h - 6)):
            g.line([(x + 4, q0), (x + w - 4, q1)], 4, '#d8cfb4', .72)
            g.line([(x + w - 4, q0), (x + 4, q1)], 4, '#d8cfb4', .72)
        g.line([(x, y + h / 2), (x + w, y + h / 2)], 7, '#cfc9ba')
        if lit_:
            g.line([(x + 8, y + h - 9), (x + w - 9, y + h - 9)], 3, AM, .9 * he)
        g.rect(x - 14, y + h - 4, w + 28, 15, shade(wall, .42), outline=False, shade_k=.35)
        soft(g, R(x - 12, y + h + 11, w + 24, 16), '#0c1118', .5, 5)

    def sign(g, x, y, kind):
        """Biển treo hình vẽ, không chữ."""
        g.line([(x - 52, y - 58), (x + 46, y - 58)], 6, '#1d2226')
        g.curve([(x - 52, y - 22), (x - 28, y - 30), (x - 8, y - 56)], 4, '#1d2226')
        for q in (-24, 24):
            g.line([(x + q, y - 58), (x + q, y - 40)], 3, '#1d2226')
        g.ellipse(x, y, 45, 45, '#c9a45a', outline=False, shade_k=.3)
        g.ellipse(x, y, 38, 38, '#26333a', outline=False, shade_k=0)
        c = '#ecd9a6'
        if kind == 'kéo':
            for sg in (-1, 1):
                g.line([(x + sg * 13, y - 26), (x - sg * 8, y + 12)], 6, c)
                g.c.drawPath(O(x - sg * 13, y + 20, 8.5, 9.5), g.stroke_paint(c, 5))
            g.ellipse(x, y, 3, 3, '#26333a', outline=False, shade_k=0)
        elif kind == 'tách':
            g.poly([(x - 21, y - 4), (x + 15, y - 4), (x + 9, y + 17), (x - 15, y + 17)], c, outline=False, shade_k=0, smooth=False)
            g.curve([(x + 14, y), (x + 27, y + 4), (x + 11, y + 12)], 5, c)
            g.line([(x - 23, y + 23), (x + 19, y + 23)], 5, c)
            for q in (-10, 3):
                g.curve([(x + q, y - 10), (x + q + 5, y - 18), (x + q, y - 27)], 3.4, c)
        elif kind == 'bánh':
            g.poly([(x - 28, y + 13), (x - 29, y - 4), (x - 13, y - 17), (x + 13, y - 17), (x + 29, y - 4), (x + 28, y + 13)], c, outline=False, shade_k=0, smooth=True)
            for q in (-11, 2, 15):
                g.line([(x + q - 5, y - 10), (x + q + 3, y + 4)], 4, '#26333a')
        elif kind == 'đồng hồ':
            g.c.drawPath(O(x, y, 24, 24), g.stroke_paint(c, 5))
            g.line([(x, y), (x, y - 15)], 4.5, c)
            g.line([(x, y), (x + 11, y + 6)], 4.5, c)
        elif kind == 'giày':
            g.poly([(x - 20, y - 20), (x - 2, y - 20), (x + 2, y), (x + 25, y + 8), (x + 26, y + 17), (x - 20, y + 17)], c, outline=False, shade_k=0, smooth=False)
        else:
            g.poly([(x - 26, y - 14), (x, y - 8), (x + 26, y - 14), (x + 26, y + 15), (x, y + 21), (x - 26, y + 15)], c, outline=False, shade_k=0, smooth=False)
            g.line([(x, y - 8), (x, y + 21)], 3, '#26333a')

    def shop(g, x, w, wall, paint, kind):
        """Một hiệu: tường gạch, hai cửa sổ trên, biển gỗ trống, tủ kính rèm tối, cửa ra vào."""
        bricks(g, x, x + w, -300, 402, wall, 40, 17, f'gạch hiệu{x}', -.32)
        fill(g, R(x, -300, w, 702), [('#0e141c', .34), ('#0e141c', .02), ('#0e141c', .30)], (0, -300), (0, 402))
        for y in (-150, 128):
            m = 2 if w > 340 else 1
            for i in range(m):
                sash(g, x + w * ((i + .5) / m) - 47, y, 94, 178, wall, f'{x}{i}{y}', (x // 7 + i + (y > 0)) % 5 == 0 and y > 0)
        for y, h in ((356, 20), (-196, 14)):                                      # gờ chỉ đá
            g.rect(x, y, w, h, shade(wall, .36), outline=False, shade_k=.35)
        # mặt gỗ hiệu
        fill(g, R(x + 5, 384, w - 10, 506), [shade(paint, .10), shade(paint, -.30)])
        fill(g, R(x + 14, 396, w - 28, 58, 3), [shade(paint, -.22), shade(paint, -.02)])    # bảng hiệu sơn trống chữ
        g.c.drawPath(R(x + 20, 402, w - 40, 46, 3), g.stroke_paint('#c9a45a', 2.6, .75))
        g.rect(x, 376, w, 15, shade(paint, .26), outline=False, shade_k=.3)
        dw = 116
        dx = x + w - dw - 28                                                      # cửa ra vào bên phải
        X0, X1 = x + 26, dx - 24
        g.rect(X0 - 7, 474, X1 - X0 + 14, 286, shade(paint, .20), outline=False, shade_k=.3)      # tủ kính
        fill(g, R(X0, 482, X1 - X0, 270), ['#141a22', '#222c36'])
        fill(g, R(X0 + 5, 484, X1 - X0 - 10, 236), ['#23262c', '#17191f'])          # rèm tối kéo gần hết
        for q in range(1, 5):
            g.line([(X0 + 6, 484 + q * 47), (X1 - 6, 484 + q * 47)], 2, '#3c4048', .7)
        g.line([(X0 + 5, 721), (X1 - 5, 721)], 7, '#4d4640')
        g.line([((X0 + X1) / 2, 722), ((X0 + X1) / 2, 737)], 2.4, '#b9ab86')
        g.ellipse((X0 + X1) / 2, 740, 4.6, 4.6, '#b9ab86', outline=False, shade_k=0)
        if he > 0:                                                               # khe sáng dưới rèm và hàng bày in bóng
            fill(g, R(X0 + 3, 726, X1 - X0 - 6, 25), [(AM, .95 * he), ('#d98a3e', .75 * he)])
            rnd = g.rng(f'hàng{x}')
            q = X0 + 14
            while q < X1 - 26:
                ww, hh = rnd.uniform(12, 30), rnd.uniform(9, 22)
                g.rect(q, 751 - hh, ww, hh, '#2c2018', outline=False, r=3, shade_k=0)
                q += ww + rnd.uniform(4, 16)
        m = 2 if X1 - X0 > 190 else 1
        for i in range(m):                                                       # băng giấy chống vỡ kính
            a, d = lerp(X0, X1, i / m), lerp(X0, X1, (i + 1) / m)
            g.line([(a, 482), (d, 752)], 9, '#d9d0b6', .82)
            g.line([(d, 482), (a, 752)], 9, '#d9d0b6', .82)
            if i:
                g.line([(a, 482), (a, 752)], 8, shade(paint, .20), cap='butt')
        g.line([(X0 + 12, 740), (X0 + 76, 490)], 20, '#c4d4e0', .10, cap='butt')
        fill(g, R(X0 - 7, 766, X1 - X0 + 14, 104), [shade(paint, -.06), shade(paint, -.36)])          # chân tủ kính
        for i in range(m):
            a, d = lerp(X0, X1, i / m) + 9, lerp(X0, X1, (i + 1) / m) - 9
            g.c.drawPath(R(a, 780, d - a, 76, 3), g.stroke_paint(shade(paint, .28), 3, .6))
        g.rect(dx - 8, 466, dw + 16, 424, shade(paint, .24), outline=False, shade_k=.3)               # cửa
        fill(g, R(dx, 474, dw, 414), [shade(paint, -.04), shade(paint, -.36)])
        fill(g, R(dx + 15, 526, dw - 30, 190), ['#22262d', '#171a20'])
        if kind == 'kéo':                                                        # cửa sau mốc 'hieu': chỉ buông rèm, chừa nền yên cho khuôn mặt
            for q in range(1, 4):
                g.line([(dx + 17, 526 + q * 46), (dx + dw - 17, 526 + q * 46)], 2, '#343a44', .8)
        else:
            g.line([(dx + 15, 526), (dx + dw - 15, 716)], 7, '#d9d0b6', .8)
            g.line([(dx + dw - 15, 526), (dx + 15, 716)], 7, '#d9d0b6', .8)
        fill(g, R(dx + 8, 482, dw - 16, 34), ['#232a33', '#2e3843'])
        g.c.drawPath(R(dx + 15, 740, dw - 30, 118, 3), g.stroke_paint(shade(paint, .26), 3.4, .7))
        g.ellipse(dx + dw - 15, 728, 6, 6, '#d0aa5c', outline=False)
        if he > 0:
            g.line([(dx + 3, 885), (dx + dw - 3, 885)], 5, AM, he, cap='butt')
            g.line([(dx + 15, 717), (dx + dw - 15, 717)], 3, AM, .7 * he, cap='butt')
        g.rect(dx - 14, 884, dw + 28, 14, '#a3a8a6', outline=False, shade_k=.3)
        sign(g, x + w - 62 if x < 1000 else x + 62, 318, kind)

    def row(g):
        """Dãy hiệu buôn, ống máng, dải bóng dưới mái."""
        for x, w, wall, paint, kind in SHOPS:
            if w:
                shop(g, x, w, wall, paint, kind)
        for x in (361, 843, 2064):                                               # ống máng giữa hai nhà
            g.line([(x, -300), (x, 872)], 15, '#2c353c', cap='butt')
            g.line([(x - 4, -300), (x - 4, 872)], 4, '#8b9aa4', .7, cap='butt')
            for y in (-80, 210, 500, 770):
                g.rect(x - 11, y, 22, 9, '#222a30', outline=False)
        for x0, x1, sg in ((1182, 1204, 1), (1640, 1616, -1)):                    # hông nhà ở góc phố, ngả vào phố xa
            fill(g, L([(x0, -300), (x1 + sg * 22, -300), (x1 + sg * 22, 892), (x0, 892)]), ['#4a3f3e', '#2c2b30'], (x0, 0), (x1 + sg * 22, 0))
        # mái bạt cuộn của hiệu giữa, thùng cát, bao cát, chai sữa
        x0, x1 = 392, 716
        g.poly([(x0, 458), (x1, 458), (x1 + 8, 506), (x0 - 8, 506)], '#a9a08c', outline=False, shade_k=.2, smooth=False)
        for i in range(9):
            a, d = lerp(x0, x1, i / 9), lerp(x0, x1, (i + .5) / 9)
            g.poly([(a, 458), (d, 458), (lerp(x0 - 8, x1 + 8, (i + .5) / 9), 506), (lerp(x0 - 8, x1 + 8, i / 9), 506)], '#5a6d78', outline=False, shade_k=0, smooth=False)
        for i in range(18):
            u = (i + .5) / 18
            g.ellipse(lerp(x0 - 8, x1 + 8, u), 507, 9.6, 9, '#5a6d78' if i % 2 == 0 else '#a9a08c', outline=False, shade_k=.2)
        soft(g, R(x0 - 6, 510, x1 - x0 + 12, 30), '#0a0f16', .55, 9)
        rnd = g.rng('bao cát')
        for j in range(4):                                                       # bao cát chắn chân tủ kính hiệu trà
            for i in range(4 - j // 2):
                x = 948 + (i - (3 - j // 2) / 2) * 47 + (9 if j % 2 else 0)
                y = 880 - j * 23
                fill(g, S([(x - 27, y - 2), (x - 21, y - 14), (x, y - 17), (x + 21, y - 14), (x + 27, y - 2), (x + 20, y + 9), (x - 20, y + 9)]), [shade('#a3957a', rnd.uniform(-.05, .15)), shade('#6d6452', rnd.uniform(-.1, .1))])
                g.line([(x - 20, y - 12), (x + 20, y - 12)], 2, '#5a523f', .5)
        for x, c in ((506, '#8b3f36'), (556, '#8b3f36')):                          # xô cát phòng cháy
            contact(g, x, 888, 28, 4, .5)
            fill(g, L([(x - 23, 842), (x + 23, 842), (x + 17, 888), (x - 17, 888)]), [shade(c, .28), c, shade(c, -.4)], (x - 23, 0), (x + 23, 0))
            g.ellipse(x, 842, 23, 6, '#c9b48a', outline=False, shade_k=0)
            g.curve([(x - 23, 842), (x, 812), (x + 23, 842)], 3, '#2c3238')
        for x in (1164, 1183):
            g.rect(x - 8, 852, 16, 34, '#e9ece6', outline=False, r=5)
            g.rect(x - 5, 842, 10, 12, '#dfe3dc', outline=False, r=2)
        if den:
            warm(g, LAMP - 30, 420, 420, AM, .42, sy=1.2)
        for x, _, _, _, _ in SHOPS:
            warm(g, x + 150, 790, 210, AM, .26 * he, sy=.6)
        soft(g, R(-500, 850, 2920, 46), '#0b1017', .42, 14)
        falloff(g, 960, 600, 1500, '#0a1018', .42, inner=.34)

    def lamp(g):
        """Cột đèn gang có vạch sơn trắng, chụp che chỉ hở phía dưới; thùng thư trơn."""
        x = LAMP
        contact(g, x, 890, 46, 7, .5)
        c = '#28333a'
        timber(g, [(x, 888), (x, 250)], 21, 13, c=c, grain=0)
        for y, w, h in ((846, 42, 42), (818, 32, 18), (560, 26, 13), (262, 28, 13)):
            g.rect(x - w / 2, y, w, h, c, outline=False, r=4)
        for y in (690, 742, 794):
            g.rect(x - 11, y, 22, 25, '#e9ece6', outline=False, shade_k=.35)
        g.line([(x - 40, 330), (x + 40, 330)], 7, c)
        fill(g, L([(x - 16, 250), (x + 16, 250), (x + 31, 200), (x - 31, 200)]), ['#39464e', '#20292f'])
        fill(g, S([(x - 56, 206), (x - 38, 180), (x, 164), (x + 38, 180), (x + 56, 206)]), ['#3f4d55', '#1d262c'])
        g.ellipse(x, 160, 6, 9, c, outline=False)

    def glow_(g):
        """Đèn đường chỉ hắt một nón sáng nhỏ xuống chân cột."""
        if not den:
            return
        k = 1 + .02 * math.sin(g.t * 5)
        shaft(g, [(LAMP - 44, 208), (LAMP + 44, 208), (LAMP + 190, 880), (LAMP - 190, 880)], AM, .24 * k, 18, (LAMP, 206), (LAMP, 890))
        g.rect(LAMP - 33, 207, 66, 6, '#fff0c4', outline=False, r=3, shade_k=0)
        g.glow(LAMP, 212, 120 * k, AM, .75, sy=.7)

    def floor(g):
        """Vỉa hè đá ướt, mép sơn trắng, lòng đường đá cuội loáng nước, vệt phản chiếu."""
        st = '#7f8b92'
        base = R(-500, 872, 2920, 540)
        fill(g, base, ['#7f8b92', '#75828a', '#56636c'], stops=[0, .2, 1])
        with g.clip(R(-500, 872, 2920, 92)):
            rnd = g.rng('vỉa hè')
            for i in range(-15, 16):
                x = 960 + i * 128
                g.poly([(960 + i * 118, 872), (960 + (i + 1) * 118, 872), (960 + (i + 1) * 146, 964), (960 + i * 146, 964)], shade(st, rnd.uniform(-.14, .12)), outline=False, shade_k=0, smooth=False)
                g.line([(960 + i * 118, 872), (960 + i * 146, 964)], 2.6, '#38434b', .6)
            g.line([(-500, 912), (2420, 912)], 2.6, '#38434b', .5)
        for i in range(-12, 13):                                                 # mép vỉa hè sơn trắng cách quãng
            x = 960 + i * 152
            fill(g, R(x, 962, 150, 26, 3), ['#eef1ec', '#b9c0bf'] if i % 2 else ['#8b979e', '#5d6972'])
        g.line([(-500, 990), (2420, 990)], 8, '#1c252c', .7)
        rnd = g.rng('đá cuội')
        with g.clip(R(-500, 990, 2920, 420)):
            fill(g, R(-500, 990, 2920, 420), ['#4a5761', '#3a464f'])
            y, j = 992, 0
            while y < 1400:
                h = 17 + (y - 992) * .10
                w = h * 2.3
                x = -520 + (w / 2 if j % 2 else 0)
                while x < 2430:
                    q = shade('#66747e', rnd.uniform(-.24, .16))
                    g.ellipse(x + w / 2, y + h / 2, w * .47, h * .44, q, outline=False, shade_k=0)
                    g.line([(x + w * .24, y + h * .28), (x + w * .66, y + h * .24)], 2.2, '#c9d6de', rnd.uniform(.15, .55))
                    x += w
                y += h
                j += 1
        for x, w, k in ((172, 220, .55), (520, 270, .75), (965, 150, .6), (764, 110, .4), (1080, 100, .4), (1800, 230, .5)):          # khe sáng rèm in xuống đường ướt
            soft(g, L([(x - w / 2, 900), (x + w / 2, 900), (x + w * .42, 1080), (x - w * .42, 1080)]), AM, .72 * k * he, 14, 'Screen')
        soft(g, L([(GX0, 880), (GX1, 880), (GX1 + 60, 1200), (GX0 - 60, 1200)]), '#c4d2da', .30, 30, 'Screen')
        if den:
            pool(g, LAMP, 906, 330, 54, AM, 1.)
            soft(g, L([(LAMP - 24, 900), (LAMP + 24, 900), (LAMP + 42, 1160), (LAMP - 42, 1160)]), AM, .70, 14, 'Screen')
        for x, y, rx, ry in ((640, 936, 150, 13), (1430, 926, 130, 11), (980, 1040, 230, 20), (300, 1062, 190, 18), (1700, 1052, 210, 19)):        # vũng nước
            fill(g, S([(x - rx, y), (x - rx * .5, y - ry), (x + rx * .3, y - ry * .8), (x + rx, y - ry * .1), (x + rx * .5, y + ry), (x - rx * .4, y + ry * .8)]), [('#8fa3b0', .85), ('#c9d6dc', .85)])
            g.line([(x - rx * .55, y - ry * .5), (x + rx * .3, y - ry * .46)], 2.2, '#f3f8fa', .6)
        soft(g, R(-500, 866, 2920, 24), '#0a1018', .5, 9)
        falloff(g, 1000, 920, 1400, '#0a1018', .5, inner=.24, sy=.6)
        fade_top(g, 872, 886)

    def rain_path(g, key, n, v, ln, slant, y0, y1):
        rnd = g.rng(key)
        p = skia.Path()
        for _ in range(n):
            sp = v * rnd.uniform(.85, 1.15)
            y = y0 + ((rnd.random() + g.t * sp / (y1 - y0)) % 1.) * (y1 - y0)
            x = rnd.uniform(-520, 2540) - (y - y0) * slant
            q = ln * rnd.uniform(.7, 1.3)
            p.moveTo(x, y)
            p.lineTo(x - q * slant, y + q)
        return p

    def rain_back(g):
        g.c.drawPath(rain_path(g, 'mưa xa', 170, 1500, 44, .16, -320, 900), g.stroke_paint('#dfe9ee', 1.6, .34))
        g.c.drawPath(rain_path(g, 'mưa giữa', 90, 1900, 66, .16, -320, 930), g.stroke_paint('#eef5f8', 2.2, .40))

    def splashes(g):
        """Giọt nảy trên mặt đường, vòng nước lan, nước nhỏ từ mép bạt."""
        rnd = g.rng('giọt nảy')
        for i in range(56):
            u = (g.t * 2.1 + rnd.random()) % 1.
            m = int(g.t * 2.1 + i * .37)
            r2 = (i * 7919 + m * 104729) % 9973 / 9973
            r3 = (i * 6101 + m * 75577) % 9973 / 9973
            x, y = lerp(-420, 2340, r2), lerp(888, 1170, r3 ** 1.3)
            k = lerp(.55, 1.5, (y - 888) / 282)
            g.c.drawPath(O(x, y, (4 + 17 * u) * k, (1.3 + 5 * u) * k), g.stroke_paint('#eaf3f7', 1.7, .60 * (1 - u)))
            if u < .4:
                for sg in (-1, 1):
                    g.ellipse(x + sg * 8 * k * u * 2.5, y - 26 * k * u * (1 - u * 1.6), 1.7, 1.7, '#ffffff', outline=False, shade_k=0, alpha=.8 - 1.6 * u)
        for i in range(9):
            u = (g.t * 1.3 + i * .37) % 1.
            g.ellipse(lerp(392, 718, (i + .5) / 9), 514 + 372 * u * u, 1.8, 4.4, '#eef5f8', outline=False, shade_k=0, alpha=.7)

    def rain_front(g):
        g.c.drawPath(rain_path(g, 'mưa gần', 34, 2500, 120, .16, -340, 1420), g.stroke_paint('#f3f8fa', 3.2, .22, 1.2))

    def near(g):
        g.rect(-440, -300, 330, 1700, _front('#5d4d49'), outline=False, shade_k=.3)
        fill(g, S([(1900, 1420), (1890, 1130), (1990, 1010), (2160, 990), (2330, 1060), (2400, 1420)]), [_front('#46545c'), _front('#2f3a42')])

    b.layer(.08, sky)
    b.layer(.55, far_street)
    b.layer(.93, row)
    b.layer(.965, lamp)
    b.layer(.966, _tu_sang(glow_), live=True)
    if mua:
        b.layer(.97, _tu_sang(rain_back), live=True)
    b.layer(1., floor)
    if mua:
        b.layer(1.001, _tu_sang(splashes), live=True)
        b.layer(1.25, _tu_sang(rain_front), live=True)
    b.layer(1.6, near, blur=12)
    if den:
        b.light(LAMP, 240, 330, AM, .42, flicker=.03, depth=.966)
        b.light(LAMP, 760, 300, AM, .16, flicker=.03, depth=.97)
    if he > 0:
        b.light(520, 748, 240, AM, .26 * he, depth=.94)


# ================================================================ HC-BG-031
@asset('HC-BG-031', 'Bếp nhà dân, cửa sổ dán giấy, bàn ăn nhỏ', era='WW2', basis='bếp nhà phố thập niên 1940: bếp lò gang, chậu sứ, chạn bát, đài gỗ; cửa sổ dán giấy và báo cũ để che sáng', look='ww1_van_phong')
def bep_nha(b, den=True, hoc=True, meo=True):
    """Bếp nhỏ ban đêm, một ngọn đèn thả trên bàn. Mark: 'bep' giữa bếp lò và chậu, quay TRÁI là nấu nướng; 'ban' đầu trái bàn, quay PHẢI là nhìn xuống mặt bàn; 'chan' đầu phải bàn, trước chạn bát, quay TRÁI.
    hoc=False: cất vở, bảng con (bàn ăn thường, còn bát và bánh); den=False: tắt đèn, chỉ còn lửa lò; meo=False: bỏ con mèo ngủ cạnh lò."""
    b.floor = 895
    b.mark('bep', 640)
    b.mark('ban', 1050)
    b.mark('chan', 1530)
    AM, LUA = '#ffc069', '#ff8a3a'
    BX, WX, LX = 1290, 850, 400                                                   # tâm bàn, tâm cửa sổ, tâm bếp lò
    kd = 1. if den else 0.

    def wall(g):
        """Tường giấy dán hoa nhỏ phía trên, ván sơn phía dưới, gờ chân tường."""
        c = '#b7a98a'
        fill(g, R(-500, -300, 2920, 890), [shade(c, -.10), c, shade(c, -.06)])
        for i, x in enumerate(range(-500, 2430, 58)):
            g.rect(x, -300, 29, 890, shade(c, .10), outline=False, shade_k=0, alpha=.45)
            for j in range(22):
                y = -290 + j * 42 + (21 if i % 2 else 0)
                if y < 580:
                    g.ellipse(x + 14, y, 4.2, 4.2, '#a65a48', outline=False, shade_k=0, alpha=.7)
                    for sg in (-1, 1):
                        g.ellipse(x + 14 + sg * 7, y + 6, 5, 2.6, '#6f8456', outline=False, shade_k=0, rot=sg * 34, alpha=.7)
        tex(g, R(-500, -300, 2920, 890), 'dat', 2.6, .28, 'SoftLight')
        d = '#7f9180'
        planks_v(g, -500, 2420, 590, 880, 46, d, 'ván tường', .45, .05, False)
        fill(g, R(-500, 574, 2920, 26), [shade(d, .42), shade(d, -.12)])
        fill(g, R(-500, 846, 2920, 46), [shade(d, .18), shade(d, -.35)])
        fill(g, R(-500, -300, 2920, 356), ['#6b6152', '#8d8069'])                 # trần thấp có dầm
        for x in range(-380, 2400, 420):
            fill(g, R(x, -40, 62, 112), ['#5d4630', '#3f2e20'])
        g.rect(-500, 54, 2920, 15, '#a89a7c', outline=False, shade_k=.35)
        soft(g, R(-500, 68, 2920, 34), '#120d14', .5, 12)
        if den:
            warm(g, BX, 430, 760, AM, .52)
        warm(g, LX, 760, 460, LUA, .34)
        falloff(g, 1060, 480, 1500, '#0b0a18', .62, inner=.18)

    def window(g):
        """Cửa sổ dán giấy nâu và báo cũ chồng mép, băng keo, vài lỗ thủng nhỏ; rèm vải ngắn hai bên."""
        x0, x1, y0, y1 = WX - 158, WX + 158, 196, 520
        soft(g, R(x0 - 26, y0 - 12, x1 - x0 + 60, y1 - y0 + 46), '#0d0a14', .5, 14)
        fr = '#d9cfb4'
        fill(g, R(x0 - 24, y0 - 24, x1 - x0 + 48, y1 - y0 + 48), [shade(fr, .12), shade(fr, -.22)])
        fill(g, R(x0, y0, x1 - x0, y1 - y0), ['#1a2338', '#26324c'])
        with g.clip(R(x0, y0, x1 - x0, y1 - y0)):
            rnd = g.rng('giấy cửa sổ')
            for (px, py, w, h, rot, kind) in ((x0 - 8, y0 - 8, 178, 190, -1.2, 'nâu'), (x0 + 150, y0 - 10, 184, 170, 1.4, 'báo'), (x0 - 10, y0 + 158, 172, 186, 1.1, 'báo'),
                                             (x0 + 146, y0 + 138, 186, 206, -1.3, 'nâu'), (x0 + 92, y0 + 86, 128, 132, 3.2, 'báo'), (x0 + 210, y0 + 214, 96, 84, -5, 'nhạt')):
                c = {'nâu': '#a37f54', 'báo': '#cfc5a6', 'nhạt': '#d8c79a'}[kind]
                with g.at(px, py, rot=rot):
                    soft(g, R(3, 5, w, h), '#120d10', .5, 5)
                    fill(g, R(0, 0, w, h), [shade(c, rnd.uniform(0, .1)), shade(c, -.14)])
                    if kind == 'báo':                                            # báo cũ: cột vạch mờ và ô tranh, không chữ đọc được
                        g.rect(10, 10, w - 20, 9, '#7a7058', outline=False, shade_k=0, alpha=.55)
                        for col in range(3):
                            cx = 10 + col * (w - 14) / 3
                            for q in range(int((h - 34) / 7)):
                                if col == 1 and 3 < q < 11:
                                    continue
                                g.line([(cx, 30 + q * 7), (cx + (w - 14) / 3 - 9 - rnd.uniform(0, 9), 30 + q * 7)], 2.1, '#7a7058', .45)
                            if col == 1:
                                g.rect(cx, 54, (w - 14) / 3 - 8, 48, '#a39a80', outline=False, shade_k=.2, alpha=.8)
                    elif kind == 'nâu':
                        for q in range(5):
                            a = rnd.uniform(0, w)
                            g.line([(a, 0), (a + rnd.uniform(-40, 40), h)], 1.8, shade(c, -.4), .35)
                    g.c.drawPath(R(0, 0, w, h), g.stroke_paint('#5f4a30', 1.8, .5))
            tex(g, R(x0, y0, x1 - x0, y1 - y0), 'dat', 1.2, .30, 'Overlay')
            for a, d in (((x0 + 34, y0 + 158), (x0 + 142, y0 + 160)), ((x0 + 186, y0 + 146), (x0 + 296, y0 + 144)), ((x0 + 152, y0 + 26), (x0 + 156, y0 + 92)), ((x0 + 158, y0 + 232), (x0 + 156, y0 + 312))):         # băng dán
                g.line([a, d], 15, '#e9dfbc', .72, cap='butt')
        for x in (x0, (x0 + x1) / 2, x1):                                         # khung gỗ
            g.line([(x, y0 - 6), (x, y1 + 6)], 13, fr, cap='butt')
            g.line([(x + 6, y0), (x + 6, y1)], 3, '#1a1418', .4, cap='butt')
        for y in (y0, (y0 + y1) / 2, y1):
            g.line([(x0 - 6, y), (x1 + 6, y)], 12, fr, cap='butt')
            g.line([(x0, y + 7), (x1, y + 7)], 3, '#1a1418', .4, cap='butt')
        g.rect(x0 - 40, y1 + 20, x1 - x0 + 80, 17, shade(fr, .16), outline=False, shade_k=.35)     # bậu cửa
        g.line([(x0 - 74, y0 - 44), (x1 + 74, y0 - 44)], 8, '#7a5534')            # thanh rèm
        for sg in (-1, 1):
            X = x0 - 62 if sg < 0 else x1 + 62
            a, d = (X, X + 62) if sg < 0 else (X - 62, X)
            _rem(g, a, d, y0 - 38, y1 + 14, '#b5604a', f'rèm bếp{sg}', 3, hoa='cham', treo=False)
        for x, h, c in ((WX - 96, 40, '#7f9aa0'), (WX + 88, 52, '#a65a48')):         # chậu húng và lọ trên bậu
            y = y1 + 20
            fill(g, L([(x - 17, y - h * .62), (x + 17, y - h * .62), (x + 12, y), (x - 12, y)]), [shade(c, .2), shade(c, -.3)])
            foliage(g, x, y - h * .95, 25, 17, '#6f8f4e', f'húng{x}', 34, 7)
        warm(g, BX, 430, 640, AM, .40 * kd)

    def leaks(g):
        """Trăng lọt qua mấy lỗ thủng trên giấy: đêm bên ngoài vẫn còn đó."""
        for i, (x, y, r) in enumerate(((WX - 92, 250, 2.6), (WX + 47, 312, 2.), (WX - 34, 452, 2.4), (WX + 118, 420, 1.8))):
            k = .75 + .25 * math.sin(g.t * .7 + i)
            g.ellipse(x, y, r, r, '#dcebff', outline=False, shade_k=0, alpha=k)
            g.glow(x, y, 13, '#9cc0ff', .40 * k)

    def stove(g):
        """Bếp lò gang xanh, ống khói, ấm, xoong; giàn khăn phơi trên cao."""
        c = '#2f6e5e'
        x0, x1, y0 = LX - 142, LX + 142, 668
        g.line([(LX + 88, 660), (LX + 88, 250), (LX + 88, 70)], 44, '#2a2c30', cap='butt')           # ống khói
        g.line([(LX + 76, 660), (LX + 76, 70)], 7, '#6d7276', .8, cap='butt')
        for y in (210, 430, 600):
            g.rect(LX + 62, y, 52, 11, '#3f4448', outline=False)
        g.line([(LX - 160, 300), (LX + 56, 300)], 6, '#8a653f')
        for x in (LX - 150, LX + 46):
            g.line([(x, 300), (x, 70)], 2.4, '#5a4a38')
        for i, (x, w, h, col) in enumerate(((LX - 146, 76, 128, '#e3dcc6'), (LX - 62, 88, 104, '#8fa9b0'))):
            q = L([(x, 298), (x + w, 298), (x + w - 2, 298 + h), (x + 3, 298 + h + 5)])
            fill(g, q, [shade(col, .06), shade(col, -.22)])
            with g.clip(q):
                for y in (298 + h - 30, 298 + h - 20):
                    g.line([(x, y), (x + w, y)], 5, '#b5604a', .8)
                for k in (.3, .62):
                    g.line([(x + w * k, 300), (x + w * k + 3, 300 + h)], 6, shade(col, -.4), .35, blur=2)
        contact(g, LX, 890, 170, 10, .6)
        fill(g, R(x0, y0 + 14, x1 - x0, 196, 7), [shade(c, .16), shade(c, -.34)])
        fill(g, R(x0 - 13, y0, x1 - x0 + 26, 19, 4), ['#4a4f54', '#23262a'])
        g.line([(x0 - 10, y0 + 2), (x1 + 10, y0 + 2)], 3, '#c9b28a', .7)
        for x in (x0 + 12, x1 - 12):
            g.rect(x - 9, 872, 18, 20, '#1f2224', outline=False)
        fill(g, R(x0 + 16, y0 + 34, 116, 72, 5), ['#1a1414', '#2a1a14'])           # cửa lò: khe lửa
        g.c.drawPath(R(x0 + 16, y0 + 34, 116, 72, 5), g.stroke_paint(shade(c, .34), 5))
        fill(g, R(x1 - 124, y0 + 34, 108, 142, 5), [shade(c, .06), shade(c, -.36)])                  # lò nướng
        g.c.drawPath(R(x1 - 124, y0 + 34, 108, 142, 5), g.stroke_paint(shade(c, .34), 5))
        g.line([(x1 - 110, y0 + 54), (x1 - 30, y0 + 54)], 7, '#d0aa5c')
        g.c.drawPath(O(x1 - 70, y0 + 112, 20, 20), g.stroke_paint('#d0aa5c', 3.4, .8))
        g.rect(x0 + 16, y0 + 122, 116, 54, shade(c, -.16), outline=False, r=4, shade_k=.3)
        g.ellipse(x0 + 74, y0 + 149, 7, 7, '#d0aa5c', outline=False)
        x, y = LX - 82, y0                                                        # ấm nước
        fill(g, S([(x - 47, y - 8), (x - 43, y - 42), (x - 18, y - 62), (x + 18, y - 62), (x + 43, y - 42), (x + 47, y - 8), (x + 30, y), (x - 30, y)]), ['#8f5a34', '#e0a468', '#8a5230'], (x - 46, 0), (x + 46, 0), [0, .62, 1])
        g.poly([(x + 34, y - 30), (x + 74, y - 58), (x + 79, y - 50), (x + 42, y - 12)], '#a9683c', outline=False, shade_k=.25, smooth=False)
        g.curve([(x - 28, y - 58), (x, y - 98), (x + 28, y - 58)], 7, '#3a2a20')
        g.ellipse(x, y - 66, 6, 6, '#3a2a20', outline=False)
        x = LX + 30                                                               # xoong sữa
        fill(g, R(x - 34, y - 40, 68, 40, 6), ['#cfd6d0', '#e9ece2', '#8d979a'], (x - 34, 0), (x + 34, 0))
        g.line([(x - 36, y - 40), (x + 36, y - 40)], 6, '#3f6078')
        g.line([(x - 34, y - 32), (x - 84, y - 42)], 7, '#3f6078')
        warm(g, LX - 66, y0 + 70, 230, LUA, .62)
        warm(g, BX, 620, 1000, AM, .26 * kd)

    def sink(g):
        """Chậu sứ dưới cửa sổ trên chân gạch, vòi đồng, rèm vải che gầm, giá úp bát."""
        x0, x1 = 716, 986
        contact(g, 850, 888, 150, 8, .5)
        fill(g, R(x0 + 12, 700, x1 - x0 - 24, 188), ['#1c171a', '#2a2222'])
        _rem(g, x0 + 10, x1 - 10, 712, 884, '#7f98a0', 'rèm chậu', 8, hoa='soc', treo=False)
        fill(g, R(x0, 664, x1 - x0, 54, 9), ['#f3efe2', '#d8d4c6', '#a7a69c'])
        g.line([(x0 + 6, 667), (x1 - 6, 667)], 4, '#fffaf0', .9)
        g.line([(x0 + 16, 676), (x1 - 16, 676)], 6, '#8f9290', .6)
        g.curve([(790, 664), (790, 606), (816, 592), (838, 604), (838, 626)], 9, '#b98f4a')          # vòi
        g.line([(776, 622), (804, 622)], 7, '#b98f4a')
        for i in range(4):                                                       # đĩa úp giá
            x = 904 + i * 18
            fill(g, O(x, 636, 8, 27), ['#eee9d8', '#b0ad9f'], (x - 8, 0), (x + 8, 0))
        g.line([(888, 664), (888, 640)], 4, '#8a653f')
        g.line([(974, 664), (974, 640)], 4, '#8a653f')
        g.line([(884, 652), (978, 652)], 5, '#8a653f')
        g.rect(744, 640, 22, 25, '#d9c27a', outline=False, r=5)                   # bánh xà phòng, bàn chải

    def dresser(g):
        """Chạn bát: đĩa hoa dựng, ca treo móc, đài gỗ, hũ, đồng hồ; kệ treo giữa tường."""
        c = '#8a6440'
        x0, x1 = 1580, 1910
        contact(g, (x0 + x1) / 2, 890, 190, 9, .5)
        fill(g, R(x0, 210, x1 - x0, 430), [shade(c, -.50), shade(c, -.34)])
        fill(g, L([(x0 - 14, 214), (x1 + 14, 214), (x1 + 4, 184), (x0 - 4, 184)]), [shade(c, .22), shade(c, -.1)])
        for y in (336, 456, 576):
            soft(g, R(x0 + 8, y + 11, x1 - x0 - 16, 20), '#0d0a10', .6, 6)
            fill(g, R(x0, y, x1 - x0, 13), [shade(c, .30), shade(c, -.16)])
        for x in (x0, x1 - 14):
            fill(g, R(x, 210, 14, 436), [shade(c, .18), shade(c, -.2)])
        for y, r in ((336, 41), (456, 38)):
            for i in range(4):
                x = x0 + 50 + i * 77
                col = ('#e9e4d2', '#d9e0dc')[i % 2]
                g.ellipse(x, y - r - 1, r * .92, r, col, outline=False, shade_k=.25)
                g.c.drawPath(O(x, y - r - 1, r * .70, r * .76), g.stroke_paint(('#4f7088', '#b5604a')[(i + (y > 400)) % 2], 3.4, .85))
                g.ellipse(x, y - r - 1, 5, 5, ('#4f7088', '#b5604a')[(i + (y > 400)) % 2], outline=False, shade_k=0, alpha=.8)
        for i in range(5):                                                       # ca sứ treo móc
            x = x0 + 44 + i * 62
            col = ('#b5604a', '#e9e4d2', '#5f8a88', '#d0a552', '#e9e4d2')[i]
            g.line([(x, 469), (x, 479)], 3, '#c9a45a')
            g.rect(x - 13, 480, 26, 26, col, outline=False, r=5)
            g.c.drawPath(O(x + 17, 492, 7, 8), g.stroke_paint(col, 4))
        for i, (x, w, h, col) in enumerate(((x0 + 34, 34, 48, '#c9b27c'), (x0 + 74, 30, 40, '#a65a48'), (x0 + 110, 34, 52, '#dcd6c0'))):               # hũ
            g.rect(x - w / 2, 576 - h, w, h, col, outline=False, r=6, shade_k=.35)
            g.rect(x - w / 2 - 2, 572 - h, w + 4, 9, shade(col, -.45), outline=False, r=3)
        x = x0 + 226                                                              # đài gỗ
        fill(g, S([(x - 78, 576), (x - 78, 536), (x - 60, 512), (x + 60, 512), (x + 78, 536), (x + 78, 576)]), ['#b07a48', '#6a4226'])
        g.ellipse(x - 30, 546, 25, 23, '#d9c08a', outline=False, shade_k=.2)
        for q in range(-2, 3):
            g.line([(x - 30 + q * 9, 526 + abs(q) * 3), (x - 30 + q * 9, 566 - abs(q) * 3)], 3, '#6a4226')
        g.rect(x + 10, 528, 52, 17, '#f0d79a', outline=False, r=3, shade_k=0)
        g.line([(x + 34, 529), (x + 34, 544)], 2.4, '#a03c2c')
        for q in (22, 50):
            g.ellipse(x + q, 560, 6.5, 6.5, '#3a2418', outline=False)
        fill(g, R(x0 - 12, 640, x1 - x0 + 24, 20, 3), [shade(c, .34), shade(c, -.1)])       # tủ dưới
        fill(g, R(x0, 660, x1 - x0, 222), [shade(c, .02), shade(c, -.40)])
        for i in range(3):
            X = x0 + 10 + i * 105
            g.c.drawPath(R(X, 672, 98, 40, 3), g.stroke_paint(shade(c, .22), 3, .7))
            g.ellipse(X + 49, 692, 6, 6, '#d0aa5c', outline=False)
            g.c.drawPath(R(X, 726, 98, 142, 3), g.stroke_paint(shade(c, .22), 3, .7))
        rnd = g.rng('khoai')                                                     # rổ khoai
        for i in range(11):
            g.ellipse(1618 + (i % 6) * 15 + rnd.uniform(-3, 3), 612 - 9 * (i // 6) + rnd.uniform(-3, 3), 12, 9.5, shade('#c79a62', rnd.uniform(-.2, .15)), outline=False, shade_k=.3, rot=rnd.uniform(-40, 40))
        fill(g, S([(1600, 610), (1612, 640), (1700, 640), (1712, 610)]), ['#a9793f', '#6d4a26'])
        for q in range(3):
            g.line([(1604 + q * 3, 616 + q * 8), (1708 - q * 3, 616 + q * 8)], 2.2, '#5a3a1e', .7)
        # kệ treo giữa cửa sổ và chạn: lon, đèn dầu, đồng hồ quả lắc nhỏ phía trên
        for x in (1116, 1478):
            g.poly([(x, 372), (x + 26, 372), (x, 402)], shade(c, -.2), outline=False, shade_k=.2, smooth=False)
        fill(g, R(1096, 360, 410, 14), [shade(c, .34), shade(c, -.2)])
        soft(g, R(1100, 376, 400, 18), '#0d0a10', .5, 6)
        for i, (x, w, h, col) in enumerate(((1126, 36, 46, '#5f8a88'), (1168, 32, 38, '#d0a552'), (1206, 36, 50, '#dcd6c0'), (1392, 34, 44, '#a65a48'), (1432, 30, 36, '#7f8f98'), (1470, 34, 50, '#c9b27c'))):
            g.rect(x - w / 2, 360 - h, w, h, col, outline=False, r=4, shade_k=.35)
            g.rect(x - w / 2 + 3, 360 - h * .68, w - 6, h * .34, '#efe8d2', outline=False, shade_k=0, alpha=.85)
        warm(g, BX, 520, 720, AM, .46 * kd)

    def table(g):
        """Bàn nhỏ phủ vải dầu kẻ ô, hai ghế, bảng con, vở mở, bút chì, bánh và cốc."""
        c, y = '#9a6f45', 757
        x0, x1 = BX - 176, BX + 176
        for sg in (-1, 1):                                                       # ghế hai đầu, lưng ghế quay ra ngoài
            x = BX + sg * 96
            contact(g, x, 888, 44, 5, .4)
            for q in (-30, 30):
                g.line([(x + q, 812), (x + q * 1.12, 888)], 9, shade(c, -.32))
                g.line([(x + q, 812), (x + q * .92, 640)], 9, shade(c, -.22))
            g.rect(x - 40, 804, 80, 13, shade(c, .04), outline=False, r=4)
            for yy, h in ((640, 20), (684, 14)):
                g.rect(x - 32, yy, 64, h, shade(c, -.10), outline=False, r=6, shade_k=.25)
        contact(g, BX, 892, 200, 11, .55)
        for sg in (-1, 1):
            x = BX + sg * 146
            g.limb([(x, y + 6), (x + sg * 2, y + 80), (x + sg * 4, 890)], 21, 13, shade(c, -.16), outline=False)
        fill(g, R(x0 + 10, y + 10, x1 - x0 - 20, 34), [shade(c, .02), shade(c, -.35)])
        cl = [(x0 - 6, y), (x1 + 6, y)] + [(lerp(x1 + 8, x0 - 8, i / 12), y + (52 if i % 2 else 44)) for i in range(13)]
        fill(g, L(cl), ['#e6dcc2', '#b7aa90'])
        with g.clip(L(cl)):
            for q in range(int(x0), int(x1) + 20, 26):
                g.line([(q, y), (q, y + 60)], 11, '#5f8290', .45, cap='butt')
            for yy in (y + 14, y + 38):
                g.line([(x0 - 10, yy), (x1 + 10, yy)], 11, '#5f8290', .42, cap='butt')
        g.line([(x0 - 6, y + 1), (x1 + 6, y + 1)], 5, '#fff3d2', .9)
        if hoc:
            with g.at(BX - 74, y - 2, rot=-13):                                    # bảng con dựng nghiêng vào chồng sách
                g.rect(-46, -72, 92, 70, '#8a5f3a', outline=False, r=4)
                g.rect(-39, -65, 78, 56, '#2c3a3a', outline=False, shade_k=0)
                g.c.drawPath(O(-18, -40, 11, 11), g.stroke_paint('#eef0e4', 2.8))
                g.line([(4, -29), (15, -51), (26, -29), (4, -29)], 2.8, '#eef0e4')
                g.line([(-28, -18), (26, -18)], 2.2, '#eef0e4', .6)
            for i, (w, col) in enumerate(((74, '#7a3a34'), (66, '#3f6070'), (70, '#a58342'))):
                g.rect(BX - 34 + i * 3, y - 14 - i * 12, w, 12, col, outline=False, r=2, shade_k=.25)
                g.rect(BX - 30 + i * 3, y - 11 - i * 12, w - 6, 5, '#e9dfc4', outline=False, shade_k=0)
            g.poly([(BX + 52, y - 2), (BX + 60, y - 15), (BX + 92, y - 8), (BX + 124, y - 15), (BX + 132, y - 2)], '#f3ead2', outline=False, shade_k=.1, smooth=False)      # vở mở
            g.line([(BX + 92, y - 8), (BX + 92, y - 2)], 2, '#8a7d62')
            for q in range(3):
                g.line([(BX + 62 + q * 3, y - 11 + q * 3), (BX + 87, y - 6 + q * 1.6)], 1.4, '#8a94a4', .8)
                g.line([(BX + 97, y - 6 + q * 1.6), (BX + 121 - q, y - 11 + q * 3)], 1.4, '#8a94a4', .8)
            g.line([(BX + 108, y - 17), (BX + 146, y - 27)], 4.5, '#d9a03e')
        else:
            for x in (BX - 96, BX + 96):
                g.poly([(x - 27, y - 23), (x + 27, y - 23), (x + 16, y - 1), (x - 16, y - 1)], '#e9e4d2', outline=False, shade_k=.3, smooth=False)
                g.ellipse(x, y - 23, 27, 5.4, '#c98a4a', outline=False, shade_k=0)
            fill(g, S([(BX - 40, y - 1), (BX - 36, y - 30), (BX, y - 42), (BX + 38, y - 28), (BX + 42, y - 1)]), ['#d99c58', '#8a5230'])
        for x, col in ((BX - 146, '#e9e4d2'), (BX + 158, '#b5604a')):
            g.rect(x - 11, y - 27, 22, 26, col, outline=False, r=4)
            g.c.drawPath(O(x + (15 if x < BX else -15), y - 15, 7, 8), g.stroke_paint(col, 4))
        warm(g, BX, 700, 420, AM, .62 * kd)

    def floor(g):
        base = R(-500, 872, 2920, 540)
        fill(g, base, ['#a08264', '#94775a', '#6f5742'], stops=[0, .3, 1])
        with g.clip(base):
            ys = [872 + 12 * i + 2.4 * i * i for i in range(16)]
            for j, (p, q) in enumerate(zip(ys, ys[1:])):                         # gạch ca rô hai màu
                u, v = (p - 520) / 380, (q - 520) / 380
                for i in range(-18, 19):
                    g.poly([(1000 + i * 118 * u, p), (1000 + (i + 1) * 118 * u, p), (1000 + (i + 1) * 118 * v, q), (1000 + i * 118 * v, q)], '#b9a684' if (i + j) % 2 else '#7f4f3e', outline=False, shade_k=0, alpha=.78, smooth=False)
        tex(g, base, 'dat', 2., .34, 'Overlay', sx=2)
        falloff(g, BX - 60, 890, 1250, '#0b0a18', .74, inner=.14, sy=.52)
        if den:
            pool(g, BX, 930, 560, 104, AM, .62)
        pool(g, LX - 20, 925, 300, 60, LUA, .55)
        contact(g, BX, 900, 190, 14, .34)
        for r, col in ((1., '#8a4a3c'), (.80, '#c9b27c'), (.60, '#4f6d74'), (.40, '#c9b27c'), (.20, '#8a4a3c')):      # thảm vải bện
            g.ellipse(620, 936, 172 * r, 25 * r, col, outline=False, shade_k=0)
        for i in range(40):
            a = i * math.tau / 40
            g.line([(620 + 60 * math.cos(a), 936 + 9 * math.sin(a)), (620 + 170 * math.cos(a), 936 + 24.6 * math.sin(a))], 1.4, '#2a1c1c', .3)
        soft(g, R(-500, 866, 2920, 24), '#0b0a18', .5, 9)
        fade_top(g, 872, 888)

    def lights(g):
        """Khe lửa lò và hơi ấm nước."""
        fl = .8 + .2 * math.sin(g.t * 6.3) * math.sin(g.t * 2.9)
        for i in range(5):                                                       # song cửa lò
            g.rect(LX - 116 + i * 20, 712, 11, 52, mix('#ff7a2a', '#ffd27a', .5 + .5 * math.sin(g.t * 5 + i * 1.8)), outline=False, r=4, shade_k=0, alpha=.9 * fl)
        g.glow(LX - 72, 738, 130, LUA, .62 * fl)
        steam(g, LX + 4, 604, 170, 30, '#f3e9dc', .17, 5, .2, 'hơi ấm', 20)

    def pendant(g):
        """Chụp đèn men thả trên bàn, đưa nhẹ."""
        s = 2.2 * math.sin(g.t * .8)
        g.line([(BX, -300), (BX + s * .5, 296)], 3.4, '#171214')
        c = '#3d6a60'
        g.poly([(BX + s - 78, 372), (BX + s - 54, 322), (BX + s - 15, 298), (BX + s + 15, 298), (BX + s + 54, 322), (BX + s + 78, 372)], c, outline=False, shade_k=.35, smooth=True)
        g.line([(BX + s - 79, 372), (BX + s + 79, 372)], 6, '#e9e4d2' if den else '#8f8c80')
        if den:
            g.ellipse(BX + s, 378, 17, 15, '#fff6da', outline=False, shade_k=0)
            g.glow(BX + s, 384, 150, AM, .85, sy=.8)
            shaft(g, [(BX + s - 66, 378), (BX + s + 66, 378), (BX + 300, 780), (BX - 300, 780)], AM, .24, 24, (BX, 378), (BX, 800))

    def cat(g):
        """Mèo cuộn ngủ trên bao củi cạnh lò."""
        x, y = 206, 888
        k = 1 + .025 * math.sin(g.t * 1.6)
        contact(g, x, y, 62, 6, .45)
        g.poly([(x - 60, y), (x - 56, y - 30), (x + 56, y - 30), (x + 62, y)], '#8a6a48', outline=False, shade_k=.3, smooth=True)
        g.ellipse(x, y - 45, 45, 24 * k, '#6f6258', outline=False, shade_k=.3)
        g.curve([(x + 40, y - 48), (x + 48, y - 28), (x + 8, y - 26), (x - 22, y - 30)], 11, '#5d5148')
        g.ellipse(x - 27, y - 48, 18, 15, '#7a6c60', outline=False, shade_k=.2)
        for q in (-38, -20):
            g.poly([(x + q - 6, y - 56), (x + q, y - 70), (x + q + 7, y - 58)], '#6f6258', outline=False, shade_k=0, smooth=False)
        g.curve([(x - 37, y - 47), (x - 32, y - 44), (x - 28, y - 47)], 2, '#2a2220')

    def near(g):
        fill(g, R(-460, -300, 370, 1700), [_front('#54432f'), _front('#80684a')], (-460, 0), (-90, 0))
        fill(g, S([(1900, 1420), (1880, 1180), (1980, 1110), (2200, 1110), (2320, 1200), (2340, 1420)]), [_front('#a07a50'), _front('#6b4c30')])

    b.layer(.88, wall)
    b.layer(.885, window)
    b.layer(.886, _tu_sang(leaks), live=True)
    b.layer(.92, dresser)
    b.layer(.93, stove)
    b.layer(.935, sink)
    if meo:
        b.layer(.94, cat, live=True)
    b.layer(.955, table)
    b.layer(.96, _tu_sang(lights), live=True)
    b.layer(.961, _tu_sang(pendant) if den else pendant, live=True)
    b.layer(1., floor)
    b.layer(1.6, near, blur=12)
    if den:
        b.light(BX, 470, 640, AM, .46, flicker=.02, depth=.955)
    b.light(LX - 70, 760, 340, LUA, .34, flicker=.14, depth=.95)
