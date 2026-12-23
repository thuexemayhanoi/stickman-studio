"""Lô 03 đạo cụ sân khấu: HC-WPN-049..072, gói tương lai HƯ CẤU hoàn toàn.

Mọi dáng máy đều tưởng tượng, đã tắt hoặc bị phủ kín, KHÔNG vận hành: chỉ khối ngoài, không cơ cấu, không số đo, không tên hãng, không cờ hay huy hiệu.
Gốc (0, 0) là điểm chạm sàn; y âm đi lên; người đứng cao 330 đơn vị.
Tags: tien_canh = mô-đun lớn làm khung hình; gia_kho = nhiều món xếp trật tự; bong_xa = bóng nhỏ ở chân trời; bo_lai = vật nằm lại sau khi người đã đi.
"""
import functools
import math
import random

import skia

from ...core.draw import INK, color, line_path, mix, shade, smooth_path
from ...core.registry import asset

TAU = math.tau
SHELL, SHELL2, DARK, RUBBER, GLASS, AMBER, CANVAS, STEEL, SOIL = '#8d9a9a', '#66747a', '#3a444c', '#2b3037', '#a9cdd0', '#e39a44', '#8f9180', '#7a858c', '#5f5a50'
FAR, FAR2, FAR3 = '#34424f', '#1d2630', '#5a6b79'
FIC = 'hư cấu; đạo cụ sân khấu cách điệu, không vận hành'


# ---- bút phụ
def vien_sang(c='#c9eef2', a=.85, dx=-4., dy=-5.):
    """Viền sáng hắt từ trên trái: vẽ trước một lượt cả vật thành bóng một màu, lệch lên, rồi vẽ vật đè lên. Tách vật khỏi nền xanh đậm của gói này; không dùng cho mã có quầng sáng."""
    def boc(fn):
        @functools.wraps(fn)
        def ve(g, *q, **k):
            g.c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Blend(color(c, a), skia.BlendMode.kSrcIn)))
            try:
                with g.at(dx, dy):
                    fn(g, *q, **k)
            finally:
                g.c.restore()
            return fn(g, *q, **k)
        return ve
    return boc


def turn(x, y, deg):
    r = math.radians(deg)
    return x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)


def cable(g, pts, w=9., c=RUBBER, shine=True):
    g.curve(pts, w + 4, INK)
    g.curve(pts, w, c)
    if shine:
        g.curve([(x - w * .16, y - w * .2) for x, y in pts], max(1.4, w * .18), shade(c, .45), .6)


def bone(g, a, b, w0, w1, c, joint=0.):
    """Đoạn chi máy: ống thuôn, nắp khớp tròn trơn."""
    g.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], w0, w1, c)
    if joint:
        g.ellipse(*a, joint, joint, shade(c, -.25))
        g.ellipse(*a, joint * .45, joint * .45, shade(c, .15), width=2.6, shade_k=0)


def block(g, x, y, w, h, c, r=12., seams=(), band=None):
    """Khối vỏ bo góc; seams: khe ghép dọc theo tỉ lệ bề ngang; band=(tỉ lệ cao, màu) dải màu."""
    g.rect(x, y, w, h, c, r=r)
    if band:
        g.rect(x + 2, y + h * band[0], w - 4, h * .10, band[1], outline=False, shade_k=0)
    for q in seams:
        g.line([(x + w * q, y + 6), (x + w * q, y + h - 6)], 2.2, shade(c, -.5), .8)
    g.line([(x + r, y + 6), (x + w - r, y + 6)], 2.6, shade(c, .45), .55)


def cloth(g, pts, c, folds=(), width=None):
    g.path(smooth_path(pts, True), c, width=width)
    for f in folds:
        g.curve(f, 3, shade(c, -.42), .75)
        g.curve([(x + 5, y) for x, y in f], 2.6, shade(c, .28), .5)


def tuft(g, x, y, n=9, h=60., c='#6f8a4e', key='', spread=30., w=4.5):
    rnd = random.Random(f'cỏ{key}{x}')
    for s, k, m in sorted(((rnd.uniform(-1, 1), rnd.uniform(.5, 1.), rnd.random()) for _ in range(n)), key=lambda q: -q[1]):
        x0, tip = x + s * spread * .5, (x + s * spread * 1.25, y - h * k)
        mid = (x0 + (tip[0] - x0) * .3, y - h * k * .62)
        g.path(smooth_path([(x0 - w / 2, y + 1), (mid[0] - w * .45, mid[1]), tip, (mid[0] + w * .45, mid[1]), (x0 + w / 2, y + 1)], True), mix(c, '#a9b35c', m * .5), shade_k=0, width=2.2)


def leaf(g, x, y, a, s=1., c='#6f9150'):
    with g.at(x, y, rot=a, scale=s):
        g.path(smooth_path([(0, 0), (-8, -12), (-3, -28), (0, -33), (3, -28), (8, -12)], True), c, width=2.4, shade_k=0)
        g.line([(0, -2), (0, -24)], 1.4, shade(c, -.4))


def vine(g, pts, n=9, c='#6f9150', key='', w=5.):
    """Dây leo có lá mọc so le."""
    g.curve(pts, w + 3, INK)
    g.curve(pts, w, shade(c, -.3))
    m = skia.PathMeasure(smooth_path(pts), False)
    rnd = random.Random(f'leo{key}')
    for i in range(n):
        p, tan = m.getPosTan(m.getLength() * (i + .5) / n)
        a = math.degrees(math.atan2(tan.y(), tan.x())) + 90
        leaf(g, p.x(), p.y(), a + (62 if i % 2 else -62) + rnd.uniform(-14, 14), rnd.uniform(.65, 1.05), mix(c, '#9fb75a', rnd.random() * .5))


def rubble(g, x0, x1, n=14, c='#8b8b86', key='', y=0., s=1.):
    rnd = random.Random(f'vụn{key}')
    for _ in range(n):
        x, r = rnd.uniform(x0, x1), rnd.uniform(7, 22) * s
        k = rnd.randint(5, 7)
        g.poly([(x + math.cos(i / k * TAU) * r * rnd.uniform(.7, 1.1), y - r * .5 + math.sin(i / k * TAU) * r * rnd.uniform(.45, .7)) for i in range(k)], shade(c, rnd.uniform(-.25, .2)), width=2.8)


def crack(g, x, y, r, key='', c='#eef6f5', n=6):
    """Vết nứt kính tỏa từ một điểm."""
    rnd = random.Random(f'nứt{key}')
    for i in range(n):
        a, L = i / n * TAU + rnd.uniform(-.3, .3), r * rnd.uniform(.55, 1.)
        p1 = (x + math.cos(a) * L * .5 + rnd.uniform(-4, 4), y + math.sin(a) * L * .5 + rnd.uniform(-4, 4))
        p2 = (x + math.cos(a + rnd.uniform(-.2, .2)) * L, y + math.sin(a) * L)
        g.line([(x, y), p1, p2], 2.6, c, .9)
        if i % 2:
            g.line([p1, (p1[0] + math.cos(a + .9) * L * .3, p1[1] + math.sin(a + .9) * L * .3)], 2, c, .8)


def fullhelm(g, x, y, s=1., c=SHELL, rot=0., visor='#22303a', face=1):
    """Mũ kính liền: chỏm tròn, tấm kính lớn, cằm hẹp."""
    with g.at(x, y, rot=rot, scale=s):
        g.c.scale(face, 1)
        g.path(smooth_path([(-46, -8), (-52, -46), (-36, -84), (2, -98), (38, -84), (52, -50), (50, -22), (36, -2), (6, 4), (-28, 2)], True), c)
        g.path(smooth_path([(-4, -74), (30, -72), (50, -52), (49, -32), (30, -22), (0, -24), (-14, -44)], True), visor, width=3.4, shade_k=0)
        g.curve([(8, -66), (26, -64), (38, -54)], 4, '#dbeef0', .6)
        g.curve([(-40, -30), (-24, -14), (4, -10)], 2.4, shade(c, -.45))
        g.ellipse(-30, -44, 9, 9, shade(c, -.2), width=2.6)


def flyer(g, x, y, s=1., c=SHELL, rot=0., fold=0., arms=6, eye='#1d2a32', broken=()):
    """Thiết bị bay sáu cánh tưởng tượng: thân hạt đậu, cần mảnh, cánh tròn mờ. fold 0 xòe … 1 gập như chim ngủ."""
    with g.at(x, y, rot=rot, scale=s):
        n = arms // 2
        for side in (-1, 1):
            for i in range(n):
                a = (-24 + i * 30) * (1 - fold) + (62 + i * 12) * fold
                L = 92 - i * 8 if (side, i) not in broken else 44
                ex, ey = side * (18 + math.cos(math.radians(a)) * L), -8 + math.sin(math.radians(a)) * L * .62
                g.line([(side * 18, -10), (ex, ey)], 11)
                g.line([(side * 18, -10), (ex, ey)], 6, shade(c, -.2))
                if (side, i) in broken:
                    continue
                rx = 36 * (1 - fold) + 9 * fold
                g.ellipse(ex, ey - 5, rx, 7 + 5 * fold, mix(c, GLASS, .5), width=2.8, shade_k=0, alpha=.9)
                g.ellipse(ex, ey, 7, 7, DARK, width=2.6, shade_k=0)
        g.path(smooth_path([(-38, -8), (-30, -34), (0, -44), (30, -34), (38, -8), (22, 12), (-22, 12)], True), c)
        g.ellipse(0, -8, 13, 12, eye, width=3, shade_k=0)
        g.c.drawCircle(-4, -12, 3, g.paint('#e4f1f2', .7))


def sentinel(g, legs, tilt=0., head=(-196, -150, 0), c=SHELL, body=(0, -210), lens='#1b262d'):
    """Cỗ máy gác bốn chân tưởng tượng: thân ổ bánh mì, đầu tròn một khe kính tối. legs: 4 bộ (háng, gối, bàn chân), hai bộ đầu nằm phía xa."""
    for i, (a, b, f) in enumerate(legs):
        if i == 2:
            with g.at(*body, rot=tilt):
                g.path(smooth_path([(-178, 10), (-166, -52), (-90, -84), (60, -88), (152, -62), (182, -4), (158, 44), (60, 62), (-90, 60), (-160, 44)], True), c)
                g.path(smooth_path([(-96, -82), (0, -106), (92, -84), (60, -70), (-60, -68)], True), shade(c, -.18))
                g.curve([(-150, 22), (-20, 34), (150, 20)], 3, shade(c, -.5))
                for q in (-70, 40):
                    g.curve([(q, -80), (q - 7, -14), (q, 56)], 3, shade(c, -.45), .8)
                g.rect(92, -36, 44, 18, shade(AMBER, -.35), r=6, width=3, shade_k=0)
        tone = shade(c, -.28 if i < 2 else -.06)
        bone(g, b, f, 24, 18, tone, 17)
        bone(g, a, b, 36, 26, tone, 24)
        g.path(smooth_path([(f[0] - 32, f[1] + 2), (f[0] - 22, f[1] - 17), (f[0] + 18, f[1] - 18), (f[0] + 30, f[1] + 2)], True), RUBBER)
    hx, hy, hr = head
    neck = (body[0] + turn(-164, -6, tilt)[0], body[1] + turn(-164, -6, tilt)[1])
    cable(g, [neck, ((neck[0] + hx) / 2 - 8, (neck[1] + hy) / 2 - 14), (hx + 30, hy)], 24, DARK)
    with g.at(hx, hy, rot=hr):
        g.path(smooth_path([(-74, 8), (-66, -38), (-18, -58), (42, -48), (60, -6), (44, 34), (-10, 44), (-58, 34)], True), shade(c, .10))
        g.path(smooth_path([(-70, -14), (-20, -28), (34, -20), (36, 2), (-16, 2), (-68, 10)], True), lens, width=3.4, shade_k=0)
        g.curve([(-54, -12), (-24, -20), (4, -19)], 3.4, '#8fa6ad', .6)


# ---- [dựng tiền cảnh]
@asset('HC-WPN-049', 'Cỗ máy gác bốn chân quỳ gối, đã tắt đèn, ai đó quàng cho vòng hoa giấy', era='WW3', basis=FIC, tags=('tien_canh',), w=900, h=560)
@vien_sang()
def kneeling_guard(g):
    with g.at(40, 0, scale=1.45):
        sentinel(g, (((-86, -176), (-172, -104), (-150, 0)), ((126, -226), (196, -142), (140, 0)), ((-116, -160), (-190, -26), (-96, -2)), ((96, -214), (176, -118), (112, 0))), tilt=-13, head=(-228, -88, -24), body=(0, -200))
        rnd = random.Random('hoa giấy')
        pts = [(-190, -152), (-176, -122), (-150, -102), (-122, -100), (-104, -118)]
        g.curve(pts, 4, INK)
        for i, (x, y) in enumerate(pts):
            c = ('#d9694e', '#e6c15a', '#7fa9b8', '#d99ab0', '#e8e2d0')[i]
            for a in range(5):
                px, py = turn(0, -8, a * 72 + rnd.uniform(0, 40))
                g.ellipse(x + px, y + py, 6.4, 6.4, c, width=2, shade_k=0)
            g.c.drawCircle(x, y, 4, g.paint('#f7f0d8'))
    tuft(g, 330, 0, 8, 46, key='049')


@asset('HC-WPN-050', 'Hàng khiên trong suốt xếp chéo dựa nhau', era='WW3', basis=FIC, tags=('tien_canh',), w=1060, h=500)
def clear_shields(g):
    for i in range(6):
        with g.at(-420 + i * 150, -26, rot=15 + (i * 7) % 4):
            p = smooth_path([(-92, -8), (-98, -200), (-92, -420), (-60, -456), (60, -456), (92, -420), (98, -200), (92, -8), (60, 2), (-60, 2)], True)
            g.path(p, GLASS, alpha=.42, shade_k=0, outline=False)
            g.c.drawPath(p, g.stroke_paint(INK, 5))
            with g.clip(p):
                g.poly([(-120, -300), (40, -470), (96, -470), (-120, -230)], '#f2fbfb', outline=False, shade_k=0, alpha=.34)
                g.poly([(-120, -190), (-120, -166), (110, -396), (110, -420)], '#f2fbfb', outline=False, shade_k=0, alpha=.28)
                g.rect(-98, -52, 196, 60, shade(SHELL2, .1), outline=False, shade_k=0, alpha=.85)
            g.line([(-92, -52), (92, -52)], 3)
            g.rect(-44, -262, 88, 18, DARK, r=8, width=3)
            for q in (-40, 40):
                g.rect(q - 8, -282, 16, 58, RUBBER, r=5, width=3)
            rnd = random.Random(f'xước{i}')
            for _ in range(4):
                x, y = rnd.uniform(-66, 60), rnd.uniform(-400, -90)
                g.line([(x, y), (x + rnd.uniform(-26, 26), y + rnd.uniform(12, 44))], 2, '#f4fbfb', .75)
    block(g, 404, -96, 100, 96, SHELL2, 10, (.5,))         # cục chặn


@asset('HC-WPN-051', 'Thiết bị bay sáu cánh ngủ dưới bạt, trên xe đẩy', era='WW3', basis=FIC, tags=('tien_canh',), w=960, h=440)
@vien_sang()
def covered_flyer(g):
    for x, y in ((-396, -232), (398, -246), (-330, -196), (336, -204)):       # đầu cần thò ra khỏi bạt
        far = abs(x) < 340
        g.line([(x * .5, y + 6), (x, y)], 20)
        g.line([(x * .5, y + 6), (x, y)], 14, shade(SHELL2, -.25 if far else 0))
        g.ellipse(x, y - 18, 72, 11, mix(SHELL, GLASS, .5), width=3, shade_k=0, alpha=.9)
        g.ellipse(x, y - 4, 13, 15, DARK, width=3)
    for x in (-150, 150):               # xe đẩy
        g.line([(x, -138), (x * .55, -40)], 20)
        g.line([(x, -138), (x * .55, -40)], 14, STEEL)
    g.rect(-190, -52, 380, 24, STEEL, r=6)
    for x in (-160, 160):
        g.ellipse(x, -17, 18, 18, RUBBER)
        g.ellipse(x, -17, 6, 6, STEEL, width=2.4, shade_k=0)
    cloth(g, [(-316, -170), (-318, -236), (-240, -272), (-150, -300), (-80, -372), (20, -400), (108, -366), (170, -296), (262, -276), (322, -240), (312, -166), (236, -132), (180, -180), (112, -100), (30, -146), (-54, -96), (-120, -164), (-206, -128)],
          CANVAS, [[(-70, -368), (-52, -240), (-60, -112)], [(24, -398), (40, -270), (30, -160)], [(110, -362), (124, -230), (112, -116)], [(-230, -270), (-206, -200), (-208, -140)], [(250, -274), (232, -200), (236, -146)]])
    cable(g, [(-300, -210), (-150, -190), (10, -210), (170, -190), (306, -214)], 7, '#c29a55')
    cable(g, [(190, -40), (280, -10), (380, 4), (440, -4)], 10)


@asset('HC-WPN-052', 'Khối chắn chân chạc và cuộn cáp lớn', era='WW3', basis=FIC, tags=('tien_canh',), w=1240, h=440)
@vien_sang()
def fork_barrier(g):
    for i, (x, r) in enumerate(((-420, -1.5), (-70, 1.), (276, -.5))):
        with g.at(x, 0, rot=r):
            for q in (-104, 104):
                g.poly([(q - 20, -120), (q + 20, -120), (q + 62, 2), (q + 34, 2), (q, -72), (q - 34, 2), (q - 62, 2)], DARK)
            g.path(smooth_path([(-160, -118), (-166, -250), (-140, -330), (0, -342), (140, -330), (166, -250), (160, -118), (0, -106)], True), shade(SHELL, (-.06, .05, -.12)[i]))
            clip = smooth_path([(-158, -122), (-162, -196), (162, -196), (158, -122), (0, -110)], True)
            with g.clip(clip):          # vạch chéo mòn
                g.rect(-170, -200, 340, 100, '#c98f42', outline=False, shade_k=0)
                for k in range(-4, 6):
                    g.poly([(k * 62, -200), (k * 62 + 30, -200), (k * 62 - 14, -100), (k * 62 - 44, -100)], RUBBER, outline=False, shade_k=0)
            g.line([(-160, -197), (160, -197)], 3)
            g.rect(-46, -300, 92, 30, DARK, r=12, width=3.4)
            rnd = random.Random(f'mòn{i}')
            for _ in range(5):
                a, b = rnd.uniform(-130, 110), rnd.uniform(-300, -215)
                g.line([(a, b), (a + rnd.uniform(14, 34), b + rnd.uniform(-7, 7))], 3, shade(SHELL, .4), .7)
    with g.at(500, -128):               # cuộn cáp dựng nghiêng
        g.ellipse(46, 0, 118, 128, shade(STEEL, -.3))
        for k in range(6):
            g.ellipse(40 - k * 8, 0, 82, 92, shade(RUBBER, .10 if k % 2 else -.05), width=2.6, shade_k=0)
        g.ellipse(-10, 0, 118, 128, STEEL)
        g.ellipse(-10, 0, 84, 92, shade(STEEL, .1), width=2.6, shade_k=0)
        for a in range(6):
            px, py = turn(0, -64, a * 60)
            g.ellipse(-10 + px * .92, py, 14, 15, shade(STEEL, -.45), width=2.6, shade_k=0)
        g.ellipse(-10, 0, 20, 22, DARK)
    cable(g, [(470, -30), (400, 4), (260, 8), (120, 20), (-30, 12)], 13)


@asset('HC-WPN-053', 'Cột cảm biến nghiêng, vành đĩa lặng im, một dây néo đã tuột', era='WW3', basis=FIC, tags=('tien_canh',), w=760, h=920)
@vien_sang()
def leaning_mast(g):
    # dây trái căng từ khuy đất lên đúng đai cột; dây phải tuột khỏi đất, còn treo ở đai và nằm vắt trên cỏ
    cable(g, [(-330, -36), (-142, -290), (48, -548)], 6, '#d9dccf', False)
    cable(g, [(112, -548), (146, -330), (178, -130), (214, -22), (256, -2), (276, -20), (254, -32), (234, -14), (262, 4), (296, 0)], 6, '#d9dccf', False)
    g.poly([(-360, 2), (-342, -40), (-318, -40), (-300, 2)], '#8b949a')
    g.ellipse(-330, -40, 9, 9, '#d9dccf', width=3, shade_k=0)
    g.poly([(322, 4), (338, -36), (360, -36), (376, 4)], '#8b949a')          # khuy phải trống
    g.ellipse(349, -36, 9, 9, '#3f484e', width=3, shade_k=0)
    g.path(smooth_path([(-120, 4), (-104, -46), (0, -64), (104, -46), (122, 4)], True), shade(SHELL2, -.1))
    with g.at(0, -36, rot=9):
        g.poly([(-34, 0), (-24, -640), (24, -640), (34, 0)], '#a3b1b4')
        for y in range(-90, -640, -110):
            k = 34 + 10 * y / 640
            g.rect(-k - 5, y, 2 * k + 10, 18, shade(SHELL2, -.1), r=4, width=3)
        for q in (-33, 33):             # hai khuyên giữ dây trên đai cao nhất
            g.ellipse(q, -521, 8, 8, '#e4dcc0', width=3, shade_k=0)
        for y, s in ((-250, 1), (-400, -1)):        # hộp nhỏ hai bên, đèn tắt
            g.rect(s * 30 - (0 if s > 0 else 62), y, 62, 74, '#d5d3c2', r=8)
            g.ellipse(s * 61, y + 24, 9, 9, '#4a2f24', width=2.6, shade_k=0)
        ring = skia.Path()
        ring.addOval(skia.Rect.MakeLTRB(-210, -800, 210, -640))
        ring.addOval(skia.Rect.MakeLTRB(-166, -774, 166, -666))
        ring.setFillType(skia.PathFillType.kEvenOdd)
        for a in (0, 60, 120):
            px, py = 188 * math.cos(math.radians(a)), 66 * math.sin(math.radians(a))
            g.line([(-px, -720 - py), (px, -720 + py)], 12)
            g.line([(-px, -720 - py), (px, -720 + py)], 7, STEEL)
        g.path(ring, '#cfd8d4')
        for a in range(0, 360, 30):
            g.ellipse(188 * math.cos(math.radians(a)), -720 + 66 * math.sin(math.radians(a)), 7, 5, DARK, width=2, shade_k=0)
        g.path(smooth_path([(-54, -690), (-46, -752), (0, -776), (46, -752), (54, -690), (0, -674)], True), '#e2b878')
        for x, s in ((-150, 1), (-112, -1)):         # hai con chim đậu trên vành
            with g.at(x, -782 + abs(x + 130) * .1, scale=.95):
                g.c.scale(s, 1)
                g.path(smooth_path([(-18, 2), (-14, -18), (4, -30), (15, -26), (17, -14), (8, 0), (-6, 8), (-34, 14)], True), '#4b4f5c', width=3)
                g.poly([(16, -24), (28, -19), (16, -15)], AMBER, width=2, shade_k=0)
                g.c.drawCircle(9, -22, 2, g.paint('#f4f4f0'))
    tuft(g, 120, 2, 8, 54, key='053')
    tuft(g, -130, 2, 6, 40, key='053b')


@asset('HC-WPN-054', 'Cửa cuốn kéo lưng chừng, lộ mũi xe bọc vải', era='WW3', basis=FIC, tags=('tien_canh', 'khung'), w=1360, h=800)
def half_shutter(g):
    g.rect(-600, -700, 1200, 700, '#1a2126', shade_k=0)
    with g.clip(line_path([(-600, -700), (600, -700), (600, 0), (-600, 0)])):
        g.glow(0, -300, 420, '#3f5a62', .5, 'SrcOver')
    for x in (-250, 262):               # bánh xe trong bóng tối
        g.ellipse(x, -72, 76, 78, RUBBER)
        g.ellipse(x, -72, 34, 36, shade(STEEL, -.3))
    cloth(g, [(-420, -90), (-430, -230), (-360, -330), (-210, -372), (-150, -420), (0, -436), (160, -420), (220, -372), (372, -328), (430, -226), (420, -92), (330, -60), (250, -96), (170, -46), (60, -70), (-40, -44), (-150, -76), (-250, -50), (-340, -80)],
          CANVAS, [[(-200, -368), (-190, -230), (-214, -70)], [(0, -434), (8, -260), (-4, -64)], [(210, -368), (196, -230), (214, -66)], [(-360, -326), (-330, -210), (-336, -90)], [(364, -326), (330, -210), (334, -80)]])
    cable(g, [(-424, -196), (-200, -168), (0, -178), (210, -166), (426, -194)], 8, '#c29a55')
    for i in range(6):                  # nan cửa cuốn
        block(g, -606, -704 + i * 47, 1212, 48, shade(SHELL2, (.02, -.05, .05)[i % 3]), 3)
    g.rect(-612, -424, 1224, 26, DARK, r=4)
    g.rect(-52, -412, 104, 20, STEEL, r=8, width=3)
    for x in (-672, 590):
        block(g, x, -770, 82, 774, SHELL, 6, (.5,))
    block(g, -680, -794, 1360, 96, shade(SHELL, -.08), 10, (.2, .8))
    g.ellipse(0, -746, 26, 20, '#5a3324', shade_k=0)        # đèn cửa đã tắt
    for i in range(5):                  # vạch sơn mòn trên trụ
        for x in (-668, 594):
            g.poly([(x, -40 - i * 44), (x + 74, -76 - i * 44), (x + 74, -56 - i * 44), (x, -20 - i * 44)], '#c98f42', outline=False, shade_k=0, alpha=.8)


@asset('HC-WPN-055', 'Đống ống xếp tổ ong bịt đầu, một ống có người từng ngủ', era='WW3', basis=FIC, tags=('tien_canh',), w=860, h=560)
def honeycomb(g):
    R = 76
    for row, n in enumerate((5, 4, 3, 2)):
        for i in range(n):
            x, y = (i - (n - 1) / 2) * R * 2.06, -R - row * R * 1.80
            c = shade(SHELL2, (.04, -.08, .10, 0)[(i + row * 2) % 4])
            g.ellipse(x + 13, y - 7, R, R, shade(c, -.4))
            g.ellipse(x, y, R, R, c)
            if (row, i) == (1, 1):      # ống mở: chăn, gối, đèn con
                g.ellipse(x, y, R - 13, R - 13, '#1c2328', width=3, shade_k=0)
                hole = skia.Path()
                hole.addOval(skia.Rect.MakeLTRB(x - R + 14, y - R + 14, x + R - 14, y + R - 14))
                with g.clip(hole):
                    g.glow(x + 6, y - 14, 84, '#ffca78', .75, 'SrcOver')
                    g.path(smooth_path([(x - 66, y + 14), (x - 52, y - 8), (x - 14, y - 6), (x - 6, y + 12), (x - 20, y + 26), (x - 60, y + 26)], True), '#e6dcc2', width=3)       # gối
                    g.rect(x - 76, y + 18, 152, 60, '#6f8fa0', width=3)
                    g.rect(x + 22, y - 12, 18, 28, '#ffdf9a', r=5, width=3, shade_k=0)      # đèn con
                    g.curve([(x + 24, y - 14), (x + 31, y - 24), (x + 38, y - 14)], 3)
                q = [(x - 48, y + 30), (x + 44, y + 30), (x + 48, y + 112), (x + 22, y + 118), (x - 4, y + 112), (x - 28, y + 119), (x - 52, y + 113)]
                g.poly(q, '#6f8fa0', width=3.4)     # chăn chắp vá thõng ra ngoài
                with g.clip(line_path(q)):
                    for a in range(4):
                        for b in range(4):
                            if (a + b) % 2:
                                g.rect(x - 52 + a * 25, y + 32 + b * 22, 25, 22, ('#c9a35e', '#d8cfb4', '#8d6f8a')[(a * 2 + b) % 3], outline=False, shade_k=0)
                    for a in range(1, 4):
                        g.line([(x - 52 + a * 25, y + 30), (x - 52 + a * 25, y + 116)], 1.8, INK, .55)
                        g.line([(x - 52, y + 32 + a * 22), (x + 50, y + 32 + a * 22)], 1.8, INK, .55)
                g.c.drawPath(line_path(q + q[:1]), g.stroke_paint(INK, 3.4))
                continue
            g.ellipse(x, y, R - 15, R - 15, shade(c, .12), width=3, shade_k=.1)
            a = (i * 37 + row * 23) % 60 - 30
            for q in (a, a + 90):
                p = turn(R - 17, 0, q)
                g.line([(x - p[0], y - p[1]), (x + p[0], y + p[1])], 11, '#b8a878', .92, cap='butt')
            g.ellipse(x, y, 9, 9, DARK, width=2.4, shade_k=0)
    for s in (-1, 1):                   # chèn gỗ
        g.poly([(s * 402, 2), (s * 426, 2), (s * 398, -52)], '#8a6844')


@asset('HC-WPN-056', 'Vòm cáp rủ và hai tủ điều khiển đã chết', era='WW3', basis=FIC, tags=('tien_canh', 'khung'), w=1800, h=1000)
def cable_arch(g):
    for s in (-1, 1):
        with g.at(s * 690, 0):
            block(g, -170, -760, 340, 764, shade(SHELL2, -.15 if s > 0 else -.05), 14, (.5,))
            for i in range(3):          # màn hình tối, một cái nứt
                y = -716 + i * 168
                g.rect(-136, y, 272, 128, '#141b20', r=10, shade_k=0)
                g.poly([(-126, y + 100), (-20, y + 10), (30, y + 10), (-90, y + 118), (-126, y + 118)], '#9fc0c6', outline=False, shade_k=0, alpha=.13)
            if s < 0:
                crack(g, 30, -470, 74, '056')
            for i in range(10):
                g.ellipse(-120 + (i % 5) * 60, -176 + (i // 5) * 52, 14, 14, DARK if (s, i) != (1, 7) else AMBER, width=3, shade_k=0)
            if s > 0:
                g.glow(0, -124, 90, '#ffb45c', .55)
            g.rect(-182, -40, 364, 44, DARK, r=6)
    g.rect(-900, -996, 1800, 60, DARK, r=8)
    rnd = random.Random('vòm cáp')
    for i in range(17):
        x0, x1 = -850 + i * 30 + rnd.uniform(-20, 20), 850 - i * 34 + rnd.uniform(-20, 20)
        sag = -900 + rnd.uniform(0, 170) + 60 * abs(math.sin(i))
        c = (RUBBER, '#3d474e', '#5d4a3a', '#2f4a50', '#54606a')[i % 5]
        cable(g, [(x0, -950), (x0 * .72, sag + 40), (0 + rnd.uniform(-60, 60), sag), (x1 * .72, sag + 36), (x1, -950)], rnd.uniform(9, 20), c)
    for x, L, k in ((-470, 330, .4), (-396, 210, -.6), (430, 270, .5), (486, 420, -.4)):        # đầu cáp đứt buông xuống
        cable(g, [(x, -950), (x + 14 * k, -950 + L * .5), (x + 50 * k, -950 + L)], 13, RUBBER)
        for q in (-6, 0, 6):
            g.line([(x + 50 * k + q * .4, -950 + L), (x + 50 * k + q * 2.2, -950 + L + 26)], 3.4, '#c08a4c')


# ---- [giá trưng bày trong kho]
@asset('HC-WPN-057', 'Bốn khung giáp ngoài đứng trên giá chữ T, tay chống hông, có nhãn kho', era='WW3', basis=FIC, tags=('gia_kho',), w=1080, h=560)
@vien_sang()
def exo_rail(g):
    g.rect(-530, -16, 1060, 18, '#7d7462', r=5)                 # bục gỗ dài sát sàn
    for i, x in enumerate((-384, -128, 128, 384)):
        c, wood = ('#b3c0c0', '#cdbf9b', '#9fb8c2', '#a8b3a2')[i], '#c7924f'
        with g.at(x, -16):
            g.path(smooth_path([(-88, 0), (-76, -16), (0, -24), (76, -16), (88, 0)], True), shade(wood, -.3))         # đế tròn nặng
            g.rect(-9, -520, 18, 504, wood, r=4)                    # cột giá chạy suốt từ đế lên quá vai
            g.ellipse(0, -524, 17, 17, shade(wood, .15))
            g.rect(-102, -442, 204, 20, wood, r=9)                  # thanh ngang chữ T thò ra hai vai
            for s in (-1, 1):
                g.ellipse(s * 102, -432, 13, 13, shade(wood, .15), width=3.4)
        with g.at(x, -500):             # khung giáp khoác lên giá, bàn chân đặt trên đế
            g.path(smooth_path([(-66, 40), (0, 24), (66, 40), (72, 74), (0, 62), (-72, 74)], True), c)
            g.path(smooth_path([(-15, 60), (15, 60), (19, 150), (14, 230), (-14, 230), (-19, 150)], True), shade(c, -.15))
            for q in range(5):
                g.line([(-15, 86 + q * 28), (15, 86 + q * 28)], 3, INK, .7)
            for s in (-1, 1):
                sh, el, ha = (s * 66, 60), (s * 104, 152), (s * 52, 226)          # tay chống hông: dáng đứng, không buông
                hip, kn, ft = (s * 34, 254), (s * 42, 360), (s * 40, 452)
                bone(g, kn, ft, 18, 14, shade(c, -.1), 12)
                bone(g, hip, kn, 22, 17, c, 14)
                g.path(smooth_path([(ft[0] - 18, ft[1] - 4), (ft[0] + 16, ft[1] - 4), (ft[0] + 30, ft[1] + 22), (ft[0] - 22, ft[1] + 22)], True), '#4a545a', width=3)
                bone(g, el, ha, 16, 13, shade(c, -.1), 11)
                bone(g, sh, el, 19, 16, c, 14)
                g.ellipse(*ha, 15, 13, '#4a545a', width=3)
            g.path(smooth_path([(-52, 226), (0, 214), (52, 226), (46, 260), (0, 268), (-46, 260)], True), c)
            with g.at(-90, 70, rot=(5, -4, 3, -6)[i]):     # nhãn kho buộc ở đầu thanh ngang
                g.line([(0, -2), (0, 14)], 2.6, '#efe6cc')
                g.poly([(-17, 24), (0, 12), (17, 24), (17, 66), (-17, 66)], '#efe6cc', width=3, shade_k=0)
                for q in range(i + 1):
                    g.line([(-9, 34 + q * 8), (9, 34 + q * 8)], 3, '#8a4b36')
            if i == 2:                  # người mặc cũ để lại chiếc khăn len
                g.path(smooth_path([(-34, 26), (0, 38), (34, 26), (36, 46), (0, 58), (-36, 46)], True), '#c95f45', width=3)
                g.path(smooth_path([(12, 46), (34, 44), (40, 128), (16, 132)], True), '#c95f45', width=3)
                g.line([(17, 116), (39, 112)], 4, '#efe0c0')
            if i == 0:                  # chim nhỏ làm quen với cái giá
                g.path(smooth_path([(-22, -38), (-12, -56), (4, -66), (16, -62), (18, -50), (8, -40), (-6, -34), (-36, -28)], True), '#e2b878', width=3)
                g.poly([(17, -60), (28, -55), (17, -51)], AMBER, width=2, shade_k=0)
                g.c.drawCircle(10, -57, 2, g.paint(INK))


@asset('HC-WPN-058', 'Tủ ô vòm như chuồng chim câu, mỗi ô một thiết bị bay gập cánh', era='WW3', basis=FIC, tags=('gia_kho',), w=860, h=680)
def dovecote(g):
    g.poly([(-430, -560), (0, -676), (430, -560)], shade(SHELL2, -.1))
    g.rect(-400, -562, 800, 530, SHELL2, r=6)
    g.rect(-420, -34, 840, 36, DARK, r=6)
    for r in range(3):
        for i in range(4):
            x, y = -291 + i * 194, -404 + r * 166
            hole = skia.Path()
            hole.moveTo(x - 74, y + 16)
            hole.lineTo(x - 74, y - 50)
            hole.arcTo(skia.Rect.MakeLTRB(x - 74, y - 128, x + 74, y + 20), 180, 180, False)
            hole.lineTo(x + 74, y + 16)
            hole.close()
            g.path(hole, '#1b2329', shade_k=0)
            if (r, i) in ((0, 2), (2, 0)):
                if r == 0:              # chim câu thật vào ở
                    with g.at(x - 4, y + 4, scale=1.35):
                        g.path(smooth_path([(-26, 6), (-20, -18), (0, -32), (14, -46), (28, -40), (28, -24), (18, 2), (0, 10), (-44, 14)], True), '#b9bcc4', width=3)
                        g.path(smooth_path([(-22, 2), (-8, -18), (10, -14), (4, 4)], True), '#8d93a0', width=2.4, shade_k=0)
                        g.poly([(29, -36), (40, -31), (28, -28)], AMBER, width=2, shade_k=0)
                        g.c.drawCircle(21, -36, 2.6, g.paint(INK))
                    for q in range(7):
                        g.line([(x - 54 + q * 15, y + 13), (x - 42 + q * 14, y + 2 + (q % 3) * 4)], 3.4, '#b89a5a')
                continue
            flyer(g, x, y - 16, .92, (SHELL, '#a09a86', '#7f939c')[(i + r) % 3], fold=1.)
            g.rect(x - 78, y + 12, 156, 13, STEEL, r=4, width=3)
    g.ellipse(0, -610, 22, 18, '#1b2329', shade_k=0)


@asset('HC-WPN-059', 'Cây treo mũ kính liền, bảy khuôn mặt tối', era='WW3', basis=FIC, tags=('gia_kho',), w=700, h=740)
@vien_sang()
def helmet_tree(g):
    g.path(smooth_path([(-150, 4), (-120, -26), (0, -40), (120, -26), (150, 4)], True), '#8a7a5e')
    g.rect(-12, -690, 24, 664, '#c29a5c', r=6)
    arms = ((-1, -120, 196), (1, -196, 214), (-1, -300, 236), (1, -388, 220), (-1, -486, 206), (1, -574, 178))
    for i, (s, y, L) in enumerate(arms):
        cable(g, [(0, y - 20), (s * L * .55, y - 34), (s * L, y - 6), (s * L, y + 8)], 12, '#c29a5c')
    for i, (s, y, L) in enumerate(arms):
        fullhelm(g, s * L, y + 34, 1.12, ('#c4d0cf', '#e0d3ab', '#9fc0cc', '#d08a66', '#b2bfc4', '#b9cba9')[i], rot=s * (2 + i % 3), face=-s if i != 3 else s)
        if i == 2:
            crack(g, s * L + 26, y - 18, 34, '059', n=5)
    fullhelm(g, 0, -640, 1.2, '#ece2c4', face=1)


@asset('HC-WPN-060', 'Dãy ống năng lượng rỗng, còn một ống sáng thoi thóp', era='WW3', basis=FIC, tags=('gia_kho',), w=1040, h=400)
def spent_tubes(g):
    g.rect(-500, -376, 1000, 30, SHELL2, r=8)
    for i in range(9):
        x = -424 + i * 106
        if i == 7:                      # chỗ trống
            g.ellipse(x, -346, 28, 7, '#1d262c', width=3, shade_k=0)
            g.ellipse(x, -66, 30, 8, '#1d262c', width=3, shade_k=0)
            continue
        live = i == 4
        flick = .5 + .5 * math.sin(g.t * 2.3) * math.sin(g.t * 5.1 + 1)
        if live:
            g.glow(x, -200, 170, '#7fe0d2', .26 + .16 * flick)
        g.rect(x - 29, -322, 58, 236, mix('#46565c', GLASS, .35), r=16, alpha=.75, shade_k=0)
        level = (24, 10, 34, 6, 70, 14, 20, 0, 9)[i]
        g.rect(x - 23, -94 - level, 46, level, '#8fe6d8' if live else '#4b6a68', outline=False, r=6, shade_k=0, alpha=.95 if live else .8)
        g.line([(x - 15, -300), (x - 15, -120)], 5, '#eefafa', .45)
        for y in (-346, -96):
            g.rect(x - 34, y, 68, 30, shade(STEEL, (-.1, .05)[i % 2]), r=6, width=3.4)
    g.rect(-500, -70, 1000, 44, SHELL2, r=8)
    for x in (-470, 430):
        g.poly([(x, -30), (x + 40, -30), (x + 54, 2), (x - 14, 2)], DARK)
    for x in (-500, 476):
        g.rect(x, -376, 24, 340, STEEL, r=5)


@asset('HC-WPN-061', 'Hộp lót xốp mở nắp: ba dáng lạ và một ô trống', era='WW3', basis=FIC, tags=('gia_kho',), w=900, h=560)
@vien_sang()
def foam_case(g):
    foam, lo = '#e3d7b4', '#7c7259'
    for x in (-330, 330):               # giá xếp chữ X
        g.line([(x - 70, 0), (x + 70, -150)], 22)
        g.line([(x + 70, 0), (x - 70, -150)], 22)
        g.line([(x - 70, 0), (x + 70, -150)], 15, '#b9a27a')
        g.line([(x + 70, 0), (x - 70, -150)], 15, '#cdb78e')
    with g.at(0, -164):
        g.poly([(-400, -196), (-372, -386), (372, -386), (400, -196)], '#9fb0b2')      # nắp ngả sau
        g.poly([(-366, -208), (-344, -366), (344, -366), (366, -208)], shade(foam, -.12), width=3)
        for i in range(9):
            for j in range(3):
                g.c.drawOval(skia.Rect.MakeXYWH(-318 + i * 72, -350 + j * 46, 44, 24), g.paint(shade(foam, -.28)))
        g.poly([(-400, -192), (400, -192), (430, 0), (-430, 0)], '#b7c5c5')
        g.poly([(-378, -182), (378, -182), (404, -14), (-404, -14)], foam, width=3)

        def hoc(x, r):                  # hốc xốp tròn trũng
            g.ellipse(x, -98, r, r * .86, lo, width=3, shade_k=0)
        # một: vòng khuyên dẹt lồng viên bi
        hoc(-288, 80)
        ring = skia.Path()
        ring.addOval(skia.Rect.MakeLTRB(-356, -160, -220, -40))
        ring.addOval(skia.Rect.MakeLTRB(-324, -131, -252, -69))
        ring.setFillType(skia.PathFillType.kEvenOdd)
        g.path(ring, '#6fc0bd')
        g.curve([(-342, -112), (-326, -142), (-290, -152)], 5, '#e6fbf8', .85)
        g.ellipse(-288, -100, 17, 16, '#f2c46a', width=3)
        # hai: viên sỏi ba thùy
        hoc(-96, 82)
        with g.at(-96, -98):
            pts = []
            for i in range(24):
                a = i / 24 * TAU
                k = 49 + 17 * math.cos(3 * a)
                pts.append((k * math.sin(a), -k * .9 * math.cos(a)))
            g.path(smooth_path(pts, True), '#e0835f')
            for i in range(3):
                x, y = turn(0, -34, i * 120)
                g.ellipse(x, y * .9, 11, 10, '#f6d9b0', width=2.6, shade_k=0)
            g.ellipse(0, 0, 8, 8, '#8f4531', width=2.6, shade_k=0)
        # ba: ô trống hình sao, mẩu giấy gấp thay chỗ món đã đi
        sao = [turn(0, -(84 if i % 2 == 0 else 46), i * 36) for i in range(10)]
        g.path(smooth_path([(98 + x, -98 + y * .84) for x, y in sao], True), lo, width=3, shade_k=0)
        with g.at(100, -84, rot=-9):
            g.poly([(-32, -14), (28, -18), (33, 13), (-28, 17)], '#fbf5df', width=3, shade_k=0)
            g.line([(-2, -16), (3, 15)], 2.4, '#b8a77e')
            g.line([(-24, -4), (-8, -5)], 2.6, '#8a4b36')
            g.line([(10, -6), (24, -7)], 2.6, '#8a4b36')
        # bốn: vỏ ốc cuộn
        hoc(290, 80)
        with g.at(290, -98):
            g.path(smooth_path([(-64, 20), (-58, -30), (-18, -56), (34, -50), (62, -12), (54, 32), (14, 50), (-34, 48)], True), '#b99ad0')
            xoan = [((8 + 5.6 * i) * math.cos(i * .72), (7 + 4.6 * i) * math.sin(i * .72)) for i in range(9)]
            g.curve(xoan, 9, INK)
            g.curve(xoan, 4.4, '#efe2f7')
        g.rect(-60, 0, 120, 24, '#6d5a3f', r=10)
        for q in (-200, 200):
            g.rect(q - 24, -8, 48, 22, '#d9c48f', r=5, width=3)


@asset('HC-WPN-062', 'Xe đẩy ba tầng chở hộp niêm phong', era='WW3', basis=FIC, tags=('gia_kho',), w=720, h=560)
@vien_sang()
def sealed_cart(g):
    for x in (-272, 252):
        g.rect(x, -470, 20, 440, STEEL, r=5)
    for y in (-404, -300):              # tay đẩy hình quai
        g.line([(262, y), (322, y)], 18)
        g.line([(262, y), (322, y)], 11, STEEL)
    g.rect(312, -424, 20, 146, RUBBER, r=9)
    rnd = random.Random('niêm')
    for r, y in enumerate((-330, -186, -44)):
        g.rect(-290, y, 580, 20, shade(STEEL, -.1), r=5)
        x = -262
        while x < 200:
            w = rnd.choice((104, 132, 92, 150))
            if x + w > 262:
                break
            h = rnd.choice((74, 96, 108, 86)) + (18 if r == 0 else 0)
            if not (r == 1 and -40 < x < 60):
                c = shade(('#9a9382', SHELL, SHELL2, '#7f8f8b')[rnd.randrange(4)], rnd.uniform(-.1, .1))
                block(g, x, y - h, w, h, c, 9)
                g.rect(x + w * .42, y - h - 1, w * .16, h + 1, '#cbb98a', outline=False, shade_k=0)
                for q in (.42, .58):
                    g.line([(x + w * q, y - h), (x + w * q, y)], 2, INK, .6)
                g.ellipse(x + w * .5, y - h * .5, 12, 12, '#a8432f', width=2.6, shade_k=0)
            x += w + 10
    for x in (-230, 230):
        g.ellipse(x, -17, 20, 19, RUBBER)
        g.ellipse(x, -17, 7, 7, STEEL, width=2.4, shade_k=0)


# ---- [bóng xa]
def flat(g, pts, c, smooth=True):
    g.path(smooth_path(pts, True) if smooth else line_path(pts), c, outline=False, shade_k=0)


@asset('HC-WPN-063', 'Bóng xa: tháp đĩa nghiêng và hàng cột tắt đèn', era='WW3', basis=FIC, tags=('bong_xa',), w=1300, h=560)
def far_dish(g):
    flat(g, [(-650, 10), (-480, -26), (-160, -40), (180, -30), (460, -36), (650, 10)], FAR)
    flat(g, [(-268, -30), (-226, -300), (-196, -300), (-150, -30)], FAR2, False)
    for q in (.25, .5, .75):
        g.line([(-268 + 42 * q, -30 - 270 * q), (-150 - 46 * q, -30 - 270 * q)], 7, FAR3)
    with g.at(-212, -330, rot=-38):
        flat(g, [(-170, -16), (-120, 30), (0, 52), (120, 30), (170, -16), (0, -4)], FAR2)
        g.ellipse(0, -14, 170, 17, FAR3, outline=False, shade_k=0)
        for q in (-90, 0, 90):
            g.line([(q, -12), (0, -128)], 5, FAR2)
        g.c.drawCircle(0, -132, 13, g.paint(FAR2))
    for i in range(6):
        x, h = 30 + i * 104, 236 - i * 24
        g.line([(x, -34), (x + 3, -34 - h)], 10 - i, FAR2)
        flat(g, [(x - 26 + i * 2, -32 - h), (x + 30 - i * 2, -32 - h), (x + 14, -52 - h), (x - 8, -52 - h)], FAR2, False)
        if i < 5:
            g.curve([(x + 3, -30 - h), (x + 55, 2 - h), (x + 107, -8 - h)], 2.6, FAR2)


@asset('HC-WPN-064', 'Bóng xa: đoàn xe sáu bánh phủ bạt, không ai ngồi lái', era='WW3', basis=FIC, tags=('bong_xa',), w=1460, h=240)
def far_convoy(g):
    flat(g, [(-730, 10), (-600, -16), (0, -24), (600, -14), (730, 10)], FAR)
    for i, (x, s) in enumerate(((-560, .84), (-300, .92), (-20, 1.), (290, 1.08))):
        with g.at(x, -14, scale=s * 1.05):
            for q in (-84, -14, 76):
                g.c.drawCircle(q, -22, 23, g.paint(FAR2))
                g.c.drawCircle(q, -22, 9, g.paint(FAR3))
            flat(g, [(-122, -36), (-126, -56), (126, -56), (140, -36)], FAR2, False)
            flat(g, ([(-120, -54), (-112, -128), (-40, -148), (30, -126), (44, -54)], [(-122, -54), (-118, -112), (-80, -126), (30, -124), (46, -54)],
                     [(-120, -54), (-84, -158), (-52, -160), (22, -110), (46, -54)], [(-120, -54), (-116, -134), (-30, -130), (34, -140), (46, -54)])[i], mix(FAR, FAR3, .25))
            flat(g, [(56, -54), (62, -92), (104, -96), (134, -58), (134, -50)], FAR2)
            g.line([(76, -92), (76, -116)], 3.4, FAR2)
            for q in (-80, -30):
                g.curve([(q, -120), (q + 8, -90), (q, -58)], 3, FAR2, .7)
    with g.at(600, -14):                # một con chó đứng nhìn theo
        flat(g, [(-24, -22), (-20, -36), (10, -36), (22, -50), (34, -46), (32, -36), (18, -22)], FAR2)
        for q in (-20, -12, 10, 17):
            g.line([(q, -26), (q, 0)], 4.6, FAR2)
        g.curve([(-22, -32), (-34, -40), (-36, -52)], 4, FAR2)


@asset('HC-WPN-065', 'Bóng xa: thiết bị bay đậu trên dây điện như đàn chim', era='WW3', basis=FIC, tags=('bong_xa',), w=1300, h=720)
def wire_birds(g):
    flat(g, [(-650, 10), (-420, -16), (0, -10), (420, -20), (650, 10)], FAR)
    poles = (-540, 30, 580)
    for x, h in zip(poles, (560, 610, 570)):
        flat(g, [(x - 13, 0), (x - 8, -h), (x + 8, -h), (x + 13, 0)], FAR2, False)
        for y, w in ((h - 34, 96), (h - 104, 76)):
            g.line([(x - w, -y), (x + w, -y)], 9, FAR2)
            for q in (-w + 8, w - 8):
                g.line([(x + q, -y), (x + q, -y - 20)], 6, FAR2)

    def wire(x, k):                     # võng giữa hai cột
        a, b = (poles[0], poles[1]) if x < poles[1] else (poles[1], poles[2])
        ya, yb = (-(546 - k * 70), -(596 - k * 70)) if x < poles[1] else (-(596 - k * 70), -(556 - k * 70))
        u = (x - a) / (b - a)
        return ya + (yb - ya) * u + 4 * (64 + k * 26) * u * (1 - u)
    for k in (0, 1):
        for a, b in zip(poles, poles[1:]):
            g.curve([(a + (b - a) * i / 8, wire(a + (b - a) * i / 8 + (.01 if i == 0 else -.01), k)) for i in range(9)], 3.4, FAR2)
    for x, k, s in ((-430, 0, .62), (-372, 0, .58), (-250, 0, .66), (-190, 0, .55), (-120, 0, .6), (120, 0, .64), (300, 0, .58), (366, 0, .66), (430, 0, .56), (-320, 1, .6), (190, 1, .62), (252, 1, .55), (470, 1, .6)):
        y = wire(x, k)
        with g.at(x, y, scale=s, rot=(x * 7 % 11) - 5):
            for q in (-9, 9):
                g.line([(q, -16), (q, 2)], 5, FAR2)
            flat(g, [(-34, -20), (-22, -58), (0, -68), (22, -58), (34, -20), (0, -10)], FAR2)
            for q in (-1, 1):           # cần gập như đôi cánh khép
                g.line([(q * 16, -52), (q * 44, -34), (q * 34, 4)], 8, FAR2)
                g.c.drawOval(skia.Rect.MakeXYWH(q * 38 - 13, -8, 26, 11), g.paint(FAR3))
    with g.at(22, -628, scale=.8):       # một con chim thật
        flat(g, [(-18, 0), (-12, -18), (6, -28), (18, -20), (12, -4), (-4, 4), (-36, 12)], FAR2)


@asset('HC-WPN-066', 'Bóng xa: vòm chắn thành phố đã tắt, vỡ vài tấm', era='WW3', basis=FIC, tags=('bong_xa',), w=1500, h=620)
def dead_dome(g):
    rnd = random.Random('phố')
    x = -520
    while x < 520:                      # nhà phố trong lòng vòm
        w = rnd.uniform(38, 84)
        h = (120 + 260 * math.exp(-(x / 260) ** 2)) * rnd.uniform(.55, 1.)
        flat(g, [(x, 4), (x, -h), (x + w * .5, -h - (18 if rnd.random() < .4 else 0)), (x + w, -h), (x + w, 4)], shade(FAR2, rnd.uniform(-.05, .14)), False)
        if rnd.random() < .5:
            g.rect(x + w * .3, -h * .6, 7, 9, '#d9b26a', outline=False, shade_k=0, alpha=.8)
        x += w + rnd.uniform(-6, 12)
    R, squash = 640, .86

    def at(a, k=1.):
        return R * k * math.cos(a), -R * squash * k * math.sin(a)
    lost = {(3, 2), (4, 2), (4, 1), (3, 1), (7, 2), (8, 2), (8, 1), (9, 0)}
    rows = (0., .30, .60, .88, 1.)
    n = 12

    def p(u, v):
        lon, lat = math.pi * (1 - u), rows[v] * math.pi / 2
        return R * math.cos(lon) * math.cos(lat), -R * squash * math.sin(lat)
    for i in range(n):                  # tấm chắn mờ theo kinh tuyến, vài tấm đã rụng
        for j in range(4):
            u0, u1 = i / n, (i + 1) / n
            if (i, j) in lost:          # mảnh vỡ còn dính ở góc khung
                a, b, c, d = p(u0, j), p(u1, j), p(u1, j + 1), p(u0, j + 1)
                k = (.30, .42, .24)[(i + j) % 3]
                for q, r, t in ((a, b, d), (c, d, b)):
                    flat(g, [q, (q[0] + (r[0] - q[0]) * k, q[1] + (r[1] - q[1]) * k), (q[0] + (t[0] - q[0]) * k * 1.4, q[1] + (t[1] - q[1]) * k * 1.4)], FAR2, False)
                continue
            g.path(line_path([p(u0, j), p(u1, j), p(u1, j + 1), p(u0, j + 1)]), FAR3, outline=False, shade_k=0, alpha=.40 + .08 * ((i * 3 + j) % 4))
            g.c.drawPath(line_path([p(u0, j), p(u1, j), p(u1, j + 1), p(u0, j + 1)]), g.stroke_paint(FAR2, 2.6, .75))
    g.curve([at(math.pi * i / 24) for i in range(25)], 6, FAR2)
    flat(g, [(-740, 12), (-660, -14), (0, -10), (660, -16), (740, 12)], FAR)
    for x, y, r in ((-250, -14, 26), (-196, -12, -14), (300, -16, 12)):     # tấm rơi cắm dưới đất
        with g.at(x, y, rot=r):
            flat(g, [(-26, 4), (-20, -62), (22, -70), (30, 4)], FAR3, False)


@asset('HC-WPN-067', 'Bóng xa: cỗ máy khổng lồ quỵ gối bên triền đồi', era='WW3', basis=FIC, tags=('bong_xa',), w=1100, h=640)
def fallen_giant(g):
    flat(g, [(-550, 12), (-470, -40), (-260, -76), (0, -60), (240, -84), (460, -44), (550, 12)], FAR)
    c = FAR2
    for a, b, f, w in (((-120, -330), (-262, -180), (-236, -56), 46), ((60, -340), (196, -236), (150, -64), 50)):       # chân gập
        g.line([a, b], w, c)
        g.line([b, f], w * .8, c)
        g.c.drawCircle(*b, w * .62, g.paint(c))
    flat(g, [(-220, -300), (-236, -420), (-150, -520), (20, -540), (150, -470), (170, -350), (90, -272), (-90, -256)], c)
    flat(g, [(-262, -372), (-352, -380), (-398, -330), (-386, -270), (-316, -252), (-252, -286)], c)       # đầu gục
    g.line([(-230, -400), (-290, -350)], 40, c)
    g.line([(-386, -316), (-318, -306)], 13, FAR3)
    g.line([(-170, -440), (-340, -210)], 44, c)         # tay chống đất
    g.line([(-340, -210), (-420, -46)], 34, c)
    flat(g, [(-462, -36), (-448, -72), (-392, -70), (-372, -40)], c)
    g.line([(130, -430), (280, -330), (330, -90)], 38, c)
    for q in ((-160, -470, -60, -330), (-20, -520, 40, -300), (80, -480, 110, -330)):
        g.line([(q[0], q[1]), (q[2], q[3])], 5, FAR3, .8)
    for x, y, h in ((-60, -536, 46), (-20, -540, 66), (30, -536, 40), (84, -508, 34)):     # cây con mọc trên lưng
        g.line([(x, y), (x + 4, y - h)], 5, c)
        g.c.drawOval(skia.Rect.MakeXYWH(x - 16, y - h - 22, 38, 38), g.paint(FAR))
    with g.at(400, -58, scale=.75):      # người đứng nhìn, để thấy cỡ
        g.line([(0, 0), (3, -30), (3, -50)], 8, c)
        g.c.drawCircle(4, -62, 9, g.paint(c))


# ---- [bỏ lại sau biến cố]
@asset('HC-WPN-068', 'Cỗ máy gác nằm nghiêng, dây leo phủ, mèo ngủ trên hông', era='WW3', basis=FIC, tags=('bo_lai',), w=820, h=400)
@vien_sang()
def cat_guard(g):
    moss = '#c0cdb8'
    with g.at(20, 0):
        sentinel(g, (((-70, -120), (-150, -196), (-226, -150)), ((110, -128), (206, -214), (290, -196)), ((-110, -70), (-196, -40), (-272, -8)), ((120, -70), (224, -46), (318, -10))), tilt=4, head=(-262, -56, 28), c=moss, body=(10, -98), lens='#1b2527')
    vine(g, [(-250, 0), (-180, -60), (-120, -130), (-30, -160), (60, -126), (120, -70), (160, 0)], 15, key='068')
    vine(g, [(300, 0), (240, -70), (180, -128), (120, -150), (70, -170)], 9, key='068b')
    with g.at(6, -196, scale=1.15):      # mèo cuộn tròn, thở nhẹ
        b = 1 + .025 * math.sin(g.t * 1.9)
        with g.at(0, 14, sy=b):
            g.path(smooth_path([(-58, 0), (-60, -26), (-34, -48), (8, -52), (44, -40), (58, -14), (50, 2), (0, 6)], True), '#d08a4e')
            for q in (-18, 2, 22):
                g.curve([(q, -50), (q + 5, -38), (q + 2, -28)], 5, '#9c5a2c')
        g.path(smooth_path([(52, 6), (20, 14), (-26, 14), (-58, 6), (-46, -4), (-14, 2), (30, 0)], True), '#c47d42', width=3.4)
        g.path(smooth_path([(-66, 0), (-68, -20), (-62, -36), (-50, -26), (-38, -28), (-28, -38), (-20, -20), (-24, 0), (-44, 8)], True), '#d99a5e')
        for q in (-54, -34):
            g.curve([(q - 6, -11), (q, -8), (q + 6, -11)], 2.6)
        g.line([(-45, -4), (-43, -2)], 3, '#8f3f34')
    tuft(g, -330, 2, 10, 66, key='068a')
    tuft(g, 240, 2, 10, 52, key='068b')
    tuft(g, 370, 2, 7, 44, key='068c')


@asset('HC-WPN-069', 'Mũ kính nứt đựng nước mưa, một mầm cây đang lên', era='WW3', basis=FIC, tags=('bo_lai',), w=340, h=280)
def rain_helmet(g):
    g.path(smooth_path([(-150, 6), (-90, -6), (60, -8), (150, 4), (60, 14), (-80, 14)], True), '#5d6e78', outline=False, shade_k=0, alpha=.55)
    g.path(smooth_path([(-96, -96), (-104, -50), (-84, -12), (-30, 4), (36, 2), (84, -20), (102, -60), (96, -100), (0, -90)], True), SHELL)        # mũ ngửa
    g.ellipse(0, -98, 98, 24, '#26333b')
    water = skia.Path()
    water.addOval(skia.Rect.MakeLTRB(-86, -112, 86, -80))
    g.path(water, '#7fa3ae', width=2.6, shade_k=0)
    with g.clip(water):
        for i in range(2):              # gợn nước lan khi giọt rơi
            u = (g.t * .45 + i * .5) % 1.
            g.c.drawOval(skia.Rect.MakeXYWH(-30 - 62 * u, -96 - 10 * u, 124 * u, 20 * u), g.stroke_paint('#e6f4f5', 2.4, .8 * (1 - u)))
        g.poly([(-60, -104), (-20, -108), (-34, -92), (-74, -90)], '#d6e9ec', outline=False, shade_k=0, alpha=.55)
    g.path(smooth_path([(-70, -58), (-20, -66), (50, -62), (76, -46), (58, -22), (10, -14), (-44, -20)], True), '#22303a', width=3.4, shade_k=0)
    crack(g, 14, -40, 52, '069', n=7)
    sway = 2.5 * math.sin(g.t * 1.3)
    stem = [(-14, -96), (-18, -134), (-8 + sway * .5, -170), (2 + sway, -200)]
    g.curve(stem, 9, INK)
    g.curve(stem, 5, '#7ea553')
    for x, y, a, s in ((-18, -134, -66, 1.15), (-13, -152, 60, 1.25), (2 + sway, -198, -36, 1.4), (2 + sway, -198, 38, 1.5)):
        leaf(g, x, y, a, s, '#86b25a')
    rubble(g, 104, 160, 4, key='069', s=.7)
    tuft(g, -128, 2, 6, 38, key='069')


@asset('HC-WPN-070', 'Thiết bị bay mắc vào dây phơi áo quần trẻ con', era='WW3', basis=FIC, tags=('bo_lai',), w=980, h=560)
def laundry(g):
    for x, r in ((-450, 3), (446, -4)):
        with g.at(x, 4, rot=r):
            g.poly([(-10, 0), (-8, -500), (8, -500), (10, 0)], '#8a6844')
            g.rect(-42, -486, 84, 13, '#8a6844', r=3)
    w = 5 * math.sin(g.t * 1.4)

    def line_y(x):
        return -478 + 128 * (1 - (x / 440) ** 2)
    g.curve([(x, line_y(x)) for x in range(-436, 441, 73)], 6, INK)
    g.curve([(x, line_y(x)) for x in range(-436, 441, 73)], 2.6, '#d9cfb4')

    def peg(x):
        g.rect(x - 4, line_y(x) - 11, 8, 22, '#d6b070', r=2, width=2.4)
    with g.at(-346, line_y(-346)):      # áo nhỏ
        cloth(g, [(-40, 0), (-14, 6), (14, 6), (40, 0), (72 + w * .3, 34), (54 + w * .3, 54), (38, 38), (42 + w * .6, 112), (-34 + w * .6, 114), (-38, 38), (-54, 54), (-70, 32)], '#d9b84e', [[(0, 14), (3 + w * .3, 60), (2 + w * .6, 104)]])
    with g.at(-222, line_y(-222)):      # quần yếm
        g.poly([(-30, 0), (30, 0), (36 + w * .5, 52), (44 + w, 128), (12 + w, 130), (2 + w * .5, 66), (-8 + w, 130), (-42 + w, 126), (-36 + w * .5, 50)], '#7397b0')
        for q in (-18, 18):
            g.line([(q, 2), (q * .8, -26)], 6, '#7397b0')
    for x in (-380, -314, -246, -198, 238, 288, 344, 372):
        peg(x)
    with g.at(262, line_y(262)):        # váy chấm
        cloth(g, [(-26, 0), (26, 0), (30, 36), (62 + w, 118), (0 + w, 126), (-60 + w, 116), (-30, 36)], '#c9705c', [[(-8, 40), (-18 + w * .6, 110)], [(10, 40), (22 + w * .6, 112)]])
        for x, y in ((-20, 62), (8, 56), (-4, 88), (30, 92), (-34, 100), (20, 22), (-8, 24)):
            g.c.drawCircle(x + w * y / 120, y, 4.6, g.paint('#f1e6cf'))
    for x in (346, 372):                # đôi tất
        with g.at(x, line_y(x), rot=w * .5):
            g.path(smooth_path([(-9, 2), (9, 2), (9, 40), (22, 52), (16, 62), (-4, 58), (-10, 44)], True), '#e8e2d0', width=3)
            g.line([(-8, 12), (8, 12)], 4, '#b5543f')
    with g.at(56, line_y(56) + 40, rot=11 + w * .4):       # vướng giữa dây, một tấm khăn trùm lên
        g.curve([(-60, -30), (-10, -48), (60, -26)], 6, INK)
        g.curve([(-60, -30), (-10, -48), (60, -26)], 2.6, '#d9cfb4')
        flyer(g, 0, 24, 1.3, SHELL, broken=((1, 0),))
        cloth(g, [(-64, -34), (-10, -52), (30, -40), (40, 0), (26, 50), (2, 36), (-22, 62), (-52, 40), (-70, 6)], '#dfe3e0', [[(-20, -44), (-14, 0), (-22, 48)], [(16, -40), (18, 0), (8, 36)]])
    with g.at(150, 0):                  # chậu giặt dưới đất
        g.path(smooth_path([(-66, -50), (-52, -4), (52, -4), (66, -50)], False), '#7a8d96')
        g.ellipse(0, -50, 68, 13, '#b9d2d8', shade_k=0)
    tuft(g, -430, 2, 7, 44, key='070')
    tuft(g, 430, 2, 7, 40, key='070b')


@asset('HC-WPN-071', 'Tấm khiên trong có hình vẽ sáp màu, dựng che chậu cây con', era='WW3', basis=FIC, tags=('bo_lai',), w=440, h=460)
def shield_garden(g):
    with g.at(48, 0):                   # chậu cây sau khiên
        g.poly([(-46, -62), (46, -62), (34, 0), (-34, 0)], '#b0694a')
        g.rect(-52, -78, 104, 20, '#bd7552', r=4)
        g.curve([(0, -76), (-4, -130), (6, -190)], 9, INK)
        g.curve([(0, -76), (-4, -130), (6, -190)], 5, '#6f9150')
        for x, y, a, s in ((-3, -112, -70, 1.5), (-3, -124, 66, 1.6), (1, -152, -58, 1.5), (3, -164, 60, 1.5), (6, -188, -26, 1.6), (6, -188, 32, 1.6)):
            leaf(g, x, y, a, s, '#7aa557')
    with g.at(-26, -20, rot=-12):
        p = smooth_path([(-110, -8), (-118, -200), (-108, -400), (-70, -436), (70, -436), (108, -400), (118, -200), (110, -8), (70, 2), (-70, 2)], True)
        g.path(p, GLASS, alpha=.38, shade_k=0, outline=False)
        with g.clip(p):
            g.poly([(-140, -280), (30, -450), (90, -450), (-140, -210)], '#f2fbfb', outline=False, shade_k=0, alpha=.30)

        def crayon(pts, c, w=7):
            g.curve(pts, w, c, .92)
            g.curve([(x + 2.5, y + 2) for x, y in pts], w * .5, shade(c, .25), .6)
        crayon([(-66, -170), (-66, -238), (0, -294), (62, -236), (62, -170), (-66, -170)], '#3f74c4')        # ngôi nhà
        crayon([(-82, -232), (0, -308), (80, -232)], '#cf4636')
        crayon([(-16, -172), (-16, -208), (14, -208), (14, -172)], '#8a5a2e', 6)
        crayon([(44, -372), (66, -364), (68, -342), (48, -332), (30, -346), (44, -372)], '#e3a92b')
        for a in range(0, 360, 60):
            q, r = turn(0, -34, a), turn(0, -48, a)
            crayon([(49 + q[0], -352 + q[1]), (49 + r[0], -352 + r[1])], '#e3a92b', 5)
        for x, c in ((-46, '#b2459a'), (-4, '#3c9a5a'), (36, '#d9762d')):     # ba người nắm tay
            crayon([(x, -136), (x, -96)], c, 6)
            crayon([(x - 12, -72), (x, -96), (x + 12, -72)], c, 6)
            g.c.drawCircle(x, -146, 10, g.stroke_paint(c, 5.5, .92))
        crayon([(-64, -122), (-46, -126), (-24, -112), (-4, -126), (16, -112), (36, -126), (56, -122)], '#6a5a4c', 4.5)
        crayon([(-92, -56), (-50, -64), (0, -56), (50, -64), (92, -54)], '#4f9a46', 7)
        g.c.drawPath(p, g.stroke_paint(INK, 5))
        crack(g, -76, -330, 40, '071', n=5)
    rubble(g, -190, -120, 5, key='071', s=.8)
    with g.at(128, 0, scale=.9):         # ca tưới bằng ca men
        g.rect(-24, -50, 48, 50, '#d6d2c4', r=6)
        g.curve([(24, -42), (44, -30), (24, -12)], 9, INK)
        g.curve([(24, -42), (44, -30), (24, -12)], 4.5, '#d6d2c4')
        g.line([(-22, -42), (22, -42)], 4, '#46739a')


@asset('HC-WPN-072', 'Cột đổ, ba lô đồ nghề, băng tay và đèn pin leo lét', era='WW3', basis=FIC, tags=('bo_lai',), w=960, h=340)
def dim_torch(g):
    with g.at(150, -58, rot=-7):         # cột bê tông gãy
        g.path(line_path([(-250, -48), (330, -52), (330, 48), (-240, 52), (-268, 26), (-252, 8), (-282, -14)]), '#8f918c')
        for y in (-22, 6, 30):
            g.line([(-240, y), (326, y - 2)], 3, '#6d706c', .8)
        for y, L in ((-30, 40), (-6, 62), (22, 34)):
            g.curve([(-262, y), (-262 - L * .6, y - 8), (-262 - L, y + 6)], 7, INK)
            g.curve([(-262, y), (-262 - L * .6, y - 8), (-262 - L, y + 6)], 3.4, '#8f5d3e')
    rubble(g, -220, -60, 9, key='072')
    rubble(g, 380, 470, 6, key='072b')
    flick = .55 + .45 * max(0., math.sin(g.t * 3.1) * math.sin(g.t * 1.3 + .6))
    with g.at(-300, 0):                 # ba lô đồ nghề
        cloth(g, [(-78, 2), (-88, -90), (-60, -146), (6, -156), (66, -142), (86, -80), (74, 2)], '#5f7078')
        g.rect(-52, -72, 100, 58, shade('#5f7078', .12), r=9, width=3.4)
        g.line([(-46, -56), (42, -56)], 4, INK, .7)
        g.path(smooth_path([(-70, -112), (-40, -152), (10, -166), (60, -146), (78, -104), (8, -90)], True), shade('#5f7078', -.12))
        for x, h, c in ((-28, 40, '#c98f42'), (-6, 52, STEEL), (20, 34, '#a8432f')):        # cán dụng cụ thò ra
            g.rect(x - 7, -164 - h, 14, h + 6, c, r=5, width=3)
        g.curve([(-78, -60), (-122, -30), (-104, 2)], 13, INK)
        g.curve([(-78, -60), (-122, -30), (-104, 2)], 8, RUBBER)
    with g.at(-158, 8, rot=-5):          # băng tay trơn, không ký hiệu
        g.path(smooth_path([(-44, -4), (-34, -30), (24, -34), (46, -12), (34, 6), (-22, 10)], True), AMBER)
        g.path(smooth_path([(-26, -14), (-14, -24), (18, -24), (28, -12), (8, -6), (-14, -6)], True), '#6b4520', width=3, shade_k=0)
    with g.at(-24, -2, rot=3, scale=1.55):          # đèn pin lăn trên đất, vệt sáng yếu
        sh = skia.GradientShader.MakeLinear([(40, 0), (330, 0)], [skia.Color(255, 214, 140, int(205 * flick)), skia.Color(255, 214, 140, 0)])
        g.c.drawPath(line_path([(40, -9), (330, -58), (330, 26), (40, 9)]), skia.Paint(Shader=sh, AntiAlias=True))
        g.rect(-44, -10, 66, 20, DARK, r=5)
        g.poly([(20, -10), (42, -17), (42, 17), (20, 10)], STEEL)
        g.ellipse(42, 0, 6, 16, mix('#6d5a3c', '#ffe6a8', flick), width=3, shade_k=0)
        g.glow(46, 0, 70, '#ffd98c', .5 * flick)
