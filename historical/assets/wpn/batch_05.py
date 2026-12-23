"""Lô 05 đạo cụ sân khấu: HC-WPN-097..120, bối cảnh Chiến Quốc (thế kỷ V–III TCN).

Đạo cụ cách điệu cho sân khấu, KHÔNG vận hành: chỉ khối dáng ngoài, không cơ cấu, không số đo, không chữ trên phướn, không huy hiệu nước nào.
Gốc (0, 0) là điểm chạm sàn; y âm đi lên; người đứng cao 330 đơn vị.
Tags: tien_canh = mô-đun lớn làm khung hình; gia_kho = nhiều món xếp trật tự; bong_xa = bóng nhỏ ở chân trời; bo_lai = vật nằm lại sau khi người đã đi.
"""
import math
import random

import skia

from ...core.draw import INK, line_path, mix, shade, smooth_path
from ...core.registry import asset

TAU = math.tau
WOOD, WOOD2, BRONZE, LACQ, RED, EARTH, BAMBOO, STRAW, HIDE, CLAY = '#8f6a45', '#6d4c33', '#a9935a', '#33272a', '#a63a2c', '#b4946a', '#c0a55d', '#d0b26c', '#7a4c33', '#a86f4c'
FAR, FAR2, FAR3 = '#8d7762', '#574637', '#a8927a'
BASIS = 'đạo cụ sân khấu cách điệu, không vận hành: '


# ---- bút phụ
def turn(x, y, deg):
    r = math.radians(deg)
    return x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)


def plank(g, x, y, w, h, c, key='', r=3., **k):
    rnd = random.Random(f'ván{key}{x}{y}')
    g.rect(x, y, w, h, c, r=r, **k)
    along = w >= h
    for _ in range(2 + int(max(w, h) // 180)):
        q, a, b = rnd.uniform(.2, .8), rnd.uniform(.02, .4), rnd.uniform(.55, .98)
        g.line([(x + w * a, y + h * q), (x + w * b, y + h * q)] if along else [(x + w * q, y + h * a), (x + w * q, y + h * b)], 1.8, shade(c, -.38), .55)


def beam(g, x0, y0, x1, y1, w, c, key=''):
    with g.at(x0, y0, rot=math.degrees(math.atan2(y1 - y0, x1 - x0))):
        plank(g, 0, -w / 2, math.dist((x0, y0), (x1, y1)), w, c, key)


def rope(g, pts, w=6., c='#c6a763'):
    g.curve(pts, w + 4, INK)
    g.curve(pts, w, c)
    m = skia.PathMeasure(smooth_path(pts), False)
    n = max(2, int(m.getLength() / (w * 1.8)))
    for i in range(n):
        p, tan = m.getPosTan(m.getLength() * (i + .5) / n)
        nx, ny = -tan.y() * w * .42, tan.x() * w * .42
        g.line([(p.x() + nx, p.y() + ny), (p.x() - nx + tan.x() * w * .5, p.y() - ny + tan.y() * w * .5)], 1.6, shade(c, -.55), .8)


def tuft(g, x, y, n=9, h=60., c='#8a8a45', key='', spread=30., w=4.5):
    rnd = random.Random(f'cỏ{key}{x}')
    for s, k, m in sorted(((rnd.uniform(-1, 1), rnd.uniform(.5, 1.), rnd.random()) for _ in range(n)), key=lambda q: -q[1]):
        x0, tip = x + s * spread * .5, (x + s * spread * 1.25, y - h * k)
        mid = (x0 + (tip[0] - x0) * .3, y - h * k * .62)
        g.path(smooth_path([(x0 - w / 2, y + 1), (mid[0] - w * .45, mid[1]), tip, (mid[0] + w * .45, mid[1]), (x0 + w / 2, y + 1)], True), mix(c, '#c9b465', m * .5), shade_k=0, width=2.2)


def leaf(g, x, y, a, s=1., c='#7d9150', wide=1.):
    with g.at(x, y, rot=a, scale=s):
        g.path(smooth_path([(0, 0), (-9 * wide, -10), (-6 * wide, -24), (0, -34), (6 * wide, -24), (9 * wide, -10)], True), c, width=2.4, shade_k=0)
        g.line([(0, -2), (0, -25)], 1.4, shade(c, -.4))


def soil(g, x0, x1, h=14., c='#8a6c4a', key='', y=0.):
    rnd = random.Random(f'đất{key}')
    n = max(4, int((x1 - x0) / 60))
    top = [(x0 + (x1 - x0) * i / n, y - h * math.sin(math.pi * i / n) ** .6 * rnd.uniform(.65, 1.1)) for i in range(n + 1)]
    g.path(smooth_path([*top, (x1 - 20, y + 5), ((x0 + x1) / 2, y + 8), (x0 + 20, y + 5)], True), c, outline=False, shade_k=.12)


def wheel(g, x, y, r, c=WOOD2, spokes=18, sy=1., rot=0., lost=(), key=''):
    """Bánh lớn nhiều nan mảnh, vành hẹp: dáng xe cổ."""
    with g.at(x, y, rot=rot, sy=sy):
        for i in range(spokes):
            with g.at(0, 0, rot=360 * i / spokes):
                L = r * (.42 if i in lost else .95)
                g.poly([(-r * .024, 0), (-r * .018, -L), (r * .018, -L - (r * .07 if i in lost else 0)), (r * .024, 0)], c, width=2.8)
        ring = skia.Path()
        ring.addOval(skia.Rect.MakeLTRB(-r, -r, r, r))
        k = r * .90
        ring.addOval(skia.Rect.MakeLTRB(-k, -k, k, k))
        ring.setFillType(skia.PathFillType.kEvenOdd)
        g.path(ring, shade(c, -.10))
        g.ellipse(0, 0, r * .15, r * .15, shade(c, .15))
        g.ellipse(0, 0, r * .065, r * .065, BRONZE, width=2.6)


def halberd(g, x, y, L, rot=0., c=WOOD, metal=BRONZE, tassel=True, k=1., flip=1):
    """Bóng cây kích sân khấu: cán trơn, đầu lá và nhánh ngang cách điệu, có túm lông đỏ."""
    with g.at(x, y, rot=rot):
        g.rect(-4.5 * k, -L, 9 * k, L, c, r=3, width=3.2)
        if tassel:
            g.path(smooth_path([(-7 * k, -L + 6), (7 * k, -L + 6), (14 * k, -L + 40 * k), (4 * k, -L + 34 * k), (0, -L + 46 * k), (-5 * k, -L + 34 * k), (-13 * k, -L + 39 * k)], True), RED, width=3, shade_k=.1)
        with g.at(0, -L, scale=k):
            g.c.scale(flip, 1)
            g.path(smooth_path([(3, -10), (34, -20), (62, -14), (36, -6), (3, 2)], True), metal, width=3)
            g.path(smooth_path([(-7, 6), (-9, -26), (0, -66), (9, -26), (7, 6)], True), metal, width=3)
            g.line([(0, -4), (0, -48)], 2, shade(metal, .5), .8)


def rammed(g, p, box, c='#9d8056', key='', cracks=()):
    """Tường đất nện: lớp nện dày mỏng không đều, mép gợn, sẫm nhạt loang; sỏi, sành, rơm trộn đất; cracks: (x, y, tỉ lệ) chỗ rạn chân chim."""
    x0, y0, x1, y1 = box
    W, H = x1 - x0, y1 - y0
    rnd = random.Random(f'nện{key}')
    g.path(p, c, shade_k=.08)
    with g.clip(p):
        y = y1
        while y > y0:
            h = rnd.uniform(17, 34)
            m = max(5, int(W / 58))
            q = [(x0 - 20 + (W + 40) * i / m, y + rnd.uniform(-6, 6)) for i in range(m + 1)]
            g.path(smooth_path([*q, (x1 + 20, y - h), ((x0 + x1) / 2, y - h + rnd.uniform(-7, 7)), (x0 - 20, y - h)], True), shade(c, rnd.uniform(-.09, .08)), outline=False, shade_k=0, alpha=.75)
            for _ in range(max(2, int(W / 240))):       # vết nện đứt quãng
                x, w = rnd.uniform(x0, x1 - 60), rnd.uniform(24, 100)
                g.curve([(x, y + rnd.uniform(-3, 3)), (x + w * .5, y + rnd.uniform(-5, 5)), (x + w, y + rnd.uniform(-3, 3))], 2.2, shade(c, -.4), rnd.uniform(.2, .45))
            y -= h
        for _ in range(int(W * H / 3600)):
            x, y, k = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.random()
            if k < .8:
                g.c.drawOval(skia.Rect.MakeXYWH(x, y, rnd.uniform(4, 16), rnd.uniform(4, 10)), g.paint(shade(c, rnd.choice((-.40, -.28, .32, .48))), .85))
            else:
                g.line([(x, y), (x + rnd.uniform(-16, 16), y + rnd.uniform(-9, 9))], 2.4, '#e0cb95', .75)
        for x, y, k in cracks:
            for i in range(2):
                pts = [(x, y)]
                for _ in range(6):
                    pts.append((pts[-1][0] + rnd.uniform(-20, 20) + (i * 14 - 7), pts[-1][1] + rnd.uniform(14, 34) * k))
                g.line(pts, 3.4 - i, shade(c, -.62), .85)
    g.c.drawPath(p, g.stroke_paint(INK, 4))


def shield(g, s=1., c=LACQ, line=RED, key='', crack=False):
    """Khiên sơn mài vai cong, vẽ xoáy mây; gốc ở giữa mép dưới."""
    with g.at(0, 0, scale=s):
        p = smooth_path([(-78, 0), (-84, -90), (-76, -176), (-92, -204), (-70, -250), (-34, -262), (-22, -296), (0, -310), (22, -296), (34, -262), (70, -250), (92, -204), (76, -176), (84, -90), (78, 0), (0, 4)], True)
        g.path(p, c)
        with g.clip(p):
            q = skia.Path(p)
            q.transform(skia.Matrix.Scale(.84, .88).preTranslate(0, -18))
            g.c.drawPath(q, g.stroke_paint(line, 5.5))
            for sx in (-1, 1):
                for y, r in ((-196, 21), (-84, 25)):
                    g.curve([(sx * 8, y + 28), (sx * (12 + r), y + 22), (sx * (14 + r * 1.2), y - 6), (sx * (12 + r * .4), y - 14), (sx * (8 + r * .2), y + 2), (sx * (16 + r * .4), y + 7)], 5, line)
        g.line([(0, -286), (0, -12)], 5, shade(c, .30), .9)
        g.ellipse(0, -140, 15, 19, BRONZE, width=3)


def cloth(g, pts, c, folds=()):
    g.path(smooth_path(pts, True), c)
    for f in folds:
        g.curve(f, 3, shade(c, -.42), .7)


def flat(g, pts, c, smooth=True):
    g.path(smooth_path(pts, True) if smooth else line_path(pts), c, outline=False, shade_k=0)


# ---- [dựng tiền cảnh]
@asset('HC-WPN-097', 'Bó kích dựng tựa tường đất nện, buộc thừng', era='CQ', basis=BASIS + 'kích đồng cán dài và tường đất nện, dáng chung, thế kỷ V–III TCN', tags=('tien_canh',), w=820, h=800)
def tied_halberds(g, mot=False, cao=205., nghieng=7.):
    """Mặc định: bó kích tựa tường, gốc ở mặt đất. mot=True: MỘT cây kích nghi lễ cán quấn vải, đầu bọc kín trong túi vải, làm vật cầm tay để ôm; gốc ở chỗ nắm, luôn đứng thẳng dù tay xoay.
    Cho người gác ngủ gật (HC-MOT-075) cầm bằng tay xa, hold={'f': ('HC-WPN-097', {'mot': True})}: cán đi sau đầu, gục xuống cũng không cắt ngang mặt; cầm tay gần thì lúc gục cán che má.
    cao: từ chỗ nắm xuống chân cán (tay xa đứng gác ở 205, tay gần 180; cao=0 thì gốc ở chân cán, dựng như vật để đất); nghieng: độ ngả đầu cán về phía trước mặt."""
    if mot:
        _kich_nghi_le(g, cao, nghieng)
        return
    p = line_path([(-96, 4), (-84, -396), (-60, -424), (40, -416), (150, -430), (262, -410), (372, -420), (384, 4)])
    rammed(g, p, (-110, -440, 390, 4), key='097', cracks=((20, -412, 1.2), (330, -416, 1), (-60, -170, .8)))
    for L, r, c, f in ((640, 1, WOOD, -1), (560, 6.5, '#a07a4e', -1), (690, 11, shade(WOOD, -.15), 1), (590, 17, WOOD, -1), (700, 21.5, '#a07a4e', 1), (610, 28, shade(WOOD, -.1), 1)):       # bó xòe trên nút buộc
        t = math.tan(math.radians(r))
        halberd(g, -160 - 262 * t * .55, 0, L, r * .86, c, k=1.32, flip=f)
    for y in (-246, -264, -282):
        rope(g, [(-184, y + 5), (-140, y + 14), (-92, y - 2)], 9)
    rope(g, [(-100, -262), (-74, -224), (-88, -180), (-70, -150)], 7)
    tuft(g, -290, 2, 8, 50, key='097')
    tuft(g, 330, 4, 9, 62, key='097b')


def _kich_nghi_le(g, cao, nghieng):
    m = g.c.getTotalMatrix()
    a, b, c, d = m.getScaleX(), m.getSkewX(), m.getSkewY(), m.getScaleY()
    det = (a * d - b * c) or 1e-6
    k, f = math.sqrt(abs(det)), 1 if det > 0 else -1
    thang = skia.Matrix()               # hệ thẳng đứng tại bàn tay, x về trước mặt
    thang.setAll(d / det * k * f, -b / det * k, 0, -c / det * k * f, a / det * k, 0, 0, 0, 1)
    g.c.save()
    g.c.concat(thang)
    with g.at(0, 0, rot=nghieng):
        L = 440.                        # chân cán tới cổ túi vải
        cloth_, day_ = '#8f4538', '#d9b777'
        g.rect(-6.5, cao - L - 40, 13, L + 40, '#8f6a45', r=5, width=3.2)
        g.rect(-8.5, cao - 24, 17, 24, BRONZE, r=4, width=3)
        with g.clip(skia.Path().addRect(skia.Rect.MakeLTRB(-8.5, cao - L + 60, 8.5, cao - 70))):         # vải quấn cán, hai màu chéo nhau
            g.rect(-9, cao - L + 60, 18, L - 130, cloth_, outline=False, shade_k=.1)
            y = cao - L + 60
            while y < cao - 60:
                g.line([(-10, y + 9), (10, y)], 2.4, shade(cloth_, -.5))
                g.line([(-10, y + 12), (10, y + 3)], 2, shade(cloth_, .4), .8)
                y += 17
        for x in (-8.5, 8.5):
            g.line([(x, cao - L + 60), (x, cao - 70)], 3)
        for y in (cao - L + 60, cao - 70):
            rope(g, [(-10, y), (0, y + 3), (10, y)], 5, day_)
        with g.at(0, cao - L):          # túi vải trùm kín đầu, buộc cổ: chỉ còn một bọc mềm lệch một bên
            w = 2.5 * math.sin(g.t * 1.2)
            g.path(smooth_path([(-9, 6), (-17, -22), (-17, -66), (-8, -104), (1, -118), (10, -104), (15, -78), (44, -74), (68, -62), (62, -48), (32, -42), (16, -24), (10, 6)], True), '#e4d6b4')
            g.curve([(-8, 0), (-10, -36), (-2, -84)], 3, '#a8946a', .8)
            g.curve([(5, 0), (8, -34), (44, -58)], 3, '#a8946a', .8)
            g.path(smooth_path([(-9, 6), (-16, 26), (-6, 30), (0, 14), (8, 32), (17, 24), (10, 6)], True), '#e4d6b4', width=3)
            rope(g, [(-12, 5), (0, 9), (13, 5)], 6, cloth_)
            for s_, h in ((1, 62), (-1, 48)):               # hai dải lụa
                g.path(smooth_path([(s_ * 6, 8), (s_ * 18 + w, 8 + h * .5), (s_ * 12 + w * 2, 8 + h), (s_ * 4 + w * 2, 4 + h), (s_ * 8 + w, 8 + h * .5), (0, 12)], True), cloth_, width=2.6)
    g.c.restore()


@asset('HC-WPN-098', 'Hàng khiên sơn mài dựng sát nhau, thiếu một tấm', era='CQ', basis=BASIS + 'khiên gỗ da sơn mài vẽ xoáy mây, vùng Sở, thế kỷ IV–III TCN', tags=('tien_canh',), w=1180, h=430)
def shield_row(g):
    for x in (-540, -10, 540):          # hàng rào gỗ phía sau
        plank(g, x - 13, -300, 26, 302, WOOD2, f'098{x}')
    for y in (-250, -96):
        plank(g, -576, y, 1152, 24, WOOD, f'098{y}')
    for i in range(6):
        x = -452 + i * 181
        if i == 4:
            rope(g, [(x - 26, -240), (x - 6, -196), (x + 18, -200), (x + 26, -242)], 6)
            tuft(g, x, 4, 10, 58, key='098')
            continue
        with g.at(x, 2, rot=(-2, 1.5, -1, 2.5, 0, -4)[i]):
            shield(g, 1.16, (LACQ, '#40272a', LACQ, '#2b2a33', LACQ, '#40272a')[i], (RED, '#d09a4a', RED, '#c25a3c', RED, '#d09a4a')[i])


@asset('HC-WPN-099', 'Xe ngựa bánh lớn không ngựa, càng chống xuống đất', era='CQ', basis=BASIS + 'xe hai bánh một càng, mộ xe ngựa thế kỷ V–III TCN', tags=('tien_canh',), w=1240, h=470)
def lone_chariot(g):
    wheel(g, 250, -186, 176, shade(WOOD2, -.25), 20)
    shaft = [(330, -186), (120, -186), (-120, -196), (-330, -160), (-470, -60), (-560, -8)]        # càng đơn cong
    g.curve(shaft, 27, INK)
    g.curve(shaft, 19, WOOD)
    g.curve([(x, y - 4) for x, y in shaft], 3, shade(WOOD, .35), .6)
    with g.at(-486, -52, rot=52):       # ách
        g.rect(-10, -96, 20, 192, WOOD2, r=8)
        for y in (-62, 62):
            g.curve([(-8, y - 26), (-50, y - 16), (-54, y + 18), (-10, y + 26)], 15, INK)
            g.curve([(-8, y - 26), (-50, y - 16), (-54, y + 18), (-10, y + 26)], 8, LACQ)
    plank(g, 60, -214, 330, 32, LACQ, 'sàn', r=6)       # thùng xe thấp
    for x in (74, 146, 218, 290, 362):
        g.rect(x, -330, 13, 118, LACQ, r=4, width=3.4)
    for y in (-336, -276):
        g.rect(62, y, 326, 15, RED, r=6, width=3.4)
    g.curve([(68, -334), (56, -384), (96, -404), (150, -398)], 18, INK)
    g.curve([(68, -334), (56, -384), (96, -404), (150, -398)], 11, LACQ)
    cloth(g, [(300, -340), (392, -342), (410, -292), (404, -232), (380, -244), (356, -226), (330, -246), (306, -238)], '#7c8a6a', [[(330, -334), (334, -250)], [(366, -334), (360, -236)]])        # áo choàng ai để lại
    wheel(g, 206, -178, 180, WOOD2, 20)
    rope(g, [(-470, -96), (-420, -40), (-380, -4), (-300, 2), (-250, -6)], 6)       # cương thả lỏng
    tuft(g, -600, 2, 8, 46, key='099')
    tuft(g, 420, 2, 9, 56, key='099b')


@asset('HC-WPN-100', 'Trống lớn treo giữa hai chim gỗ đứng trên lưng hổ', era='CQ', basis=BASIS + 'trống treo giá chim đậu trên hổ phục, vùng Sở, thế kỷ IV–III TCN', tags=('tien_canh',), w=900, h=700)
def bird_drum(g):
    for s in (-1, 1):
        with g.at(s * 268, 0):
            g.c.scale(s, 1)
            g.path(smooth_path([(-120, 2), (-126, -44), (-70, -74), (60, -78), (112, -108), (158, -96), (168, -52), (138, -36), (128, 2), (88, 2), (84, -20), (-66, -20), (-76, 2)], True), LACQ)       # hổ phục
            for q in (-60, -16, 28):
                g.curve([(q - 10, -70), (q + 4, -50), (q - 8, -28)], 6, '#d09a4a')
            g.ellipse(134, -74, 7, 7, '#d09a4a', width=2.6, shade_k=0)
            g.curve([(-118, -40), (-156, -76), (-142, -112)], 17, INK)
            g.curve([(-118, -40), (-156, -76), (-142, -112)], 10, LACQ)
            for q in (-18, 22):         # chân chim
                g.line([(q, -74), (q * .5 + 4, -190)], 15)
                g.line([(q, -74), (q * .5 + 4, -190)], 8, RED)
            g.path(smooth_path([(-86, -196), (-40, -250), (30, -252), (44, -330), (28, -470), (40, -560), (70, -590), (100, -574), (156, -548), (100, -540), (84, -500), (92, -350), (70, -210), (10, -176)], True), RED)     # thân, cổ dài, mỏ
            g.path(smooth_path([(-126, -226), (-60, -262), (30, -250), (40, -216), (-10, -196), (-80, -200)], True), LACQ)
            for q in (-76, -44, -12):
                g.curve([(q, -238), (q + 16, -220), (q + 6, -206)], 4.5, '#d09a4a')
            for y in (-320, -380, -440):
                g.curve([(36 + abs(y + 380) * .05, y), (62, y - 12), (88, y - 2)], 5, LACQ)
            g.ellipse(78, -564, 8, 8, '#f0dfb0', width=3, shade_k=0)
            g.c.drawCircle(80, -564, 3.4, g.paint(INK))
            g.curve([(60, -588), (52, -630), (22, -642)], 14, INK)      # mào
            g.curve([(60, -588), (52, -630), (22, -642)], 7, LACQ)
    for s in (-1, 1):
        rope(g, [(s * 312, -404), (s * 238, -416), (s * 160, -436)], 9)
    g.ellipse(9, -330, 196, 196, shade(RED, -.35))
    g.ellipse(0, -330, 194, 194, RED)
    g.ellipse(0, -330, 158, 158, '#e2cda0')
    for a in range(0, 360, 15):
        px, py = turn(0, -176, a)
        g.c.drawCircle(px, -330 + py, 6.4, g.paint('#e6b860'))
        g.c.drawCircle(px, -330 + py, 6.4, g.stroke_paint(INK, 2))
    for a in range(0, 360, 90):         # hoa văn mây xoáy
        with g.at(0, -330, rot=a):
            g.curve([(-30, -92), (0, -118), (34, -96), (16, -72), (-4, -86), (10, -98)], 7, RED, .85)
    g.ellipse(0, -330, 26, 26, '#cbb283', outline=False, shade_k=0)


@asset('HC-WPN-101', 'Cự mã cọc gỗ chắn đường, vướng một dải khăn', era='CQ', basis=BASIS + 'chướng ngại cọc gỗ đan chéo, dáng chung thời cổ', tags=('tien_canh',), w=1140, h=400)
def cheval(g):
    rnd = random.Random('cự mã')
    stakes = [(-430 + i * 108, s) for i in range(9) for s in (-1, 1)]

    def stake(x, s, c):
        a, b = (x - s * 124, 4), (x + s * 132, -334 + rnd.uniform(-16, 14))
        d = math.dist(a, b)
        with g.at(*a, rot=math.degrees(math.atan2(b[0] - a[0], a[1] - b[1]))):
            g.poly([(-11, 0), (-10, -d + 46), (0, -d), (10, -d + 46), (11, 0)], c)
            g.poly([(-10, -d + 46), (0, -d), (10, -d + 46), (0, -d + 38)], shade(c, .38), width=2.6, shade_k=0)
            g.line([(-3, -30), (-2, -d * .7)], 1.8, shade(c, -.4), .6)
    for x, s in stakes:
        if s < 0:
            stake(x, s, shade(WOOD2, rnd.uniform(-.2, 0)))
    beam(g, -540, -170, 540, -158, 42, WOOD, '101')
    g.ellipse(540, -158, 10, 21, shade(WOOD, .3))
    for x, s in stakes:
        if s > 0:
            stake(x, s, shade(WOOD, rnd.uniform(-.12, .1)))
    for x in (-322, -106, 218):
        rope(g, [(x - 15, -186), (x + 4, -166), (x + 15, -140)], 8)
        rope(g, [(x + 15, -186), (x - 2, -164), (x - 15, -142)], 8)
    w = math.sin(g.t * 1.5)
    tail = [(96, -268), (150, -262), (210, -238 + 7 * w), (276, -252 + 13 * w), (330, -232 + 18 * w)]       # khăn mắc cọc, bay lật phật
    low = [(322, -188 + 18 * w), (268, -206 + 13 * w), (204, -190 + 7 * w), (146, -216), (92, -232)]
    g.path(line_path([*tail, (312, -222 + 18 * w), (336, -208 + 18 * w), (308, -200 + 18 * w), *low, (96, -268)]), '#4f7c86')
    g.curve([(a[0], a[1] + 15) for a in tail[:-1]], 3, shade('#4f7c86', -.4), .7)
    g.path(smooth_path([(84, -276), (112, -282), (120, -240), (106, -196), (88, -178), (78, -206)], True), shade('#4f7c86', .12))
    tuft(g, -480, 4, 9, 54, key='101')
    tuft(g, 60, 6, 8, 44, key='101b')


@asset('HC-WPN-102', 'Giá cắm ba cột phướn trơn đuôi rách, gió thổi', era='CQ', basis=BASIS + 'phướn dài cắm giá gỗ, dáng chung; không chữ, không hiệu', tags=('tien_canh',), w=900, h=960)
def bare_banners(g):
    beam(g, -230, -14, 210, -14, 34, WOOD2, '102')
    for x in (-200, 180):
        g.poly([(x - 60, 4), (x - 20, -40), (x + 20, -40), (x + 60, 4)], WOOD)
    for i, (x, H, c, L) in enumerate(((-150, 760, '#8f3a30', 330), (0, 930, '#c08a3c', 400), (150, 680, '#56707a', 300))):
        g.rect(x - 7, -H, 14, H - 10, '#a07a4e', r=4)
        g.path(smooth_path([(x - 9, -H + 2), (x, -H - 34), (x + 9, -H + 2)], True), BRONZE, width=3)
        g.line([(x - 10, -H + 26), (x + 62, -H + 20)], 13)
        g.line([(x - 10, -H + 26), (x + 62, -H + 20)], 7, WOOD2)
        n, top, bot = 9, [], []
        for k in range(n + 1):          # phướn lượn sóng, biên độ tăng dần về đuôi
            u = k / n
            y = 34 * u ** 1.2 * math.sin(g.t * 2.1 - u * 5.2 + i * 1.7) + 90 * u ** 2
            top.append((x + 8 + L * u, -H + 34 + y))
            bot.append((x + 8 + L * u * (.93 if k == n else 1), -H + 168 - 26 * u + y * 1.08))
        tail = [((top[-1][0] * (1 - q) + bot[-1][0] * q) - (44 if j % 2 == 0 else -14), top[-1][1] * (1 - q) + bot[-1][1] * q) for j, q in enumerate((.2, .36, .52, .7, .86))]
        g.path(line_path([*top, *tail, *bot[::-1]], ), c)
        for q in (.3, .62):
            g.curve([(a[0], a[1] * (1 - q) + b[1] * q) for a, b in zip(top[:-1], bot[:-1])], 3, shade(c, -.35), .55)
        g.curve([(a[0], a[1] + 14) for a in top[:-1]], 5, shade(c, .35), .6)
        for q in range(4):
            g.line([(x - 9, -H + 44 + q * 38), (x + 12, -H + 48 + q * 38)], 5, '#d9c08a')


@asset('HC-WPN-103', 'Ba ống tên mây đan cao ngang ngực', era='CQ', basis=BASIS + 'ống tên và giỏ mây đan, dáng chung, thế kỷ V–III TCN', tags=('tien_canh',), w=700, h=500)
def quivers(g):
    rnd = random.Random('ống tên')
    for i, (x, H, W, rot, c) in enumerate(((-190, 258, 62, -7, BAMBOO), (8, 296, 70, 2, '#a9834b'), (208, 226, 66, 9, '#b8974f'))):
        with g.at(x, 2, rot=rot):
            for q in range((8, 10, 5)[i]):       # đuôi lông, đầu nhọn giấu trong ống
                px, L, a = rnd.uniform(-W * .7, W * .7), rnd.uniform(70, 150), rnd.uniform(-8, 8)
                with g.at(px * .8, -H + 10, rot=a + px * .12):
                    g.line([(0, 0), (0, -L)], 7.5)
                    g.line([(0, 0), (0, -L)], 3.6, '#c8a769')
                    f = ('#e6dcc4', '#8d8272', '#b5543f')[rnd.randrange(3)]
                    for s in (-1, 1):
                        g.path(smooth_path([(0, -L + 2), (s * 12, -L - 4), (s * 13, -L + 34), (0, -L + 48)], True), f, width=2.6, shade_k=0)
            p = smooth_path([(-W, -H), (-W * .82, -H * .5), (-W * .78, -8), (0, 4), (W * .78, -8), (W * .82, -H * .5), (W, -H), (0, -H + 10)], True)
            g.path(p, c)
            with g.clip(p):             # nan đan lóng mốt
                for r in range(int(H / 17)):
                    y = -4 - r * 17
                    for k in range(-5, 6):
                        if (k + r) % 2:
                            g.rect(k * W / 5 - W * .09, y - 14, W * .18, 13, shade(c, -.26), outline=False, shade_k=0, r=3)
                    g.line([(-W, y), (W, y + 1)], 1.8, shade(c, -.45), .7)
            g.ellipse(0, -H, W + 4, 14, shade(c, -.2))
            g.ellipse(0, -H, W - 9, 8, '#2b1f1a', width=2.6, shade_k=0)
            g.curve([(-W * .84, -H * .56), (0, -H * .52), (W * .84, -H * .56)], 15, INK)
            g.curve([(-W * .84, -H * .56), (0, -H * .52), (W * .84, -H * .56)], 9, HIDE)
    with g.at(98, -5, rot=84):          # một mũi tên cùn rơi cạnh, chỉ thấy đuôi lông
        g.line([(0, 20), (0, -140)], 7.5)
        g.line([(0, 20), (0, -140)], 3.6, '#c8a769')
        for s in (-1, 1):
            g.path(smooth_path([(0, -136), (s * 12, -142), (s * 13, -104), (0, -90)], True), '#e6dcc4', width=2.6, shade_k=0)


@asset('HC-WPN-104', 'Khung lỗ châu mai đất nện và khiên gỗ lăn', era='CQ', basis=BASIS + 'tường thành đất nện có tường răng, tấm chắn gỗ có bánh, dáng chung, thế kỷ V–III TCN', tags=('tien_canh', 'khung'), w=1700, h=760)
def crenel(g):
    # răng tường: răng mép, khe hẹp, răng lớn có lỗ nhìn, khoảng mở giữa, rồi đối xứng
    tren = [(-850, -700), (-792, -716), (-716, -708), (-706, -604), (-712, -292), (-640, -276), (-566, -290), (-572, -600), (-560, -706), (-440, -722), (-318, -704), (-308, -560), (-316, -290),
            (-160, -270), (20, -280), (180, -268), (316, -288), (306, -580), (320, -708), (446, -720), (560, -704), (572, -590), (564, -292), (640, -274), (712, -290), (704, -610), (718, -710), (790, -718), (850, -700)]
    tuong = line_path([(-850, 6), *tren, (850, 6)])
    for x in (-440, 440):               # lỗ châu mai: miệng loe xuống
        tuong.addPath(line_path([(x - 26, -560), (x + 26, -560), (x + 40, -430), (x - 40, -430)]))
    tuong.setFillType(skia.PathFillType.kEvenOdd)
    c = '#9d8056'
    rammed(g, tuong, (-850, -730, 850, 6), c, '104', ((-806, -690, 1), (-520, -700, 1), (-120, -266, .8), (400, -712, .8), (660, -270, 1), (800, -500, .9)))
    with g.clip(tuong):
        g.poly([(-316, -290), (-160, -270), (20, -280), (180, -268), (316, -288), (316, -250), (-316, -250)], shade(c, .24), outline=False, shade_k=0, alpha=.7)        # mặt tường được nắng
    g.c.drawPath(tuong, g.stroke_paint(INK, 4.4))
    for x0, x1, y in ((-572, -306, -712), (306, 574, -712), (-862, -704, -708), (704, 862, -708)):          # gờ đất vuốt tròn trên đầu răng
        g.path(smooth_path([(x0 - 10, y + 16), (x0 - 4, y - 16), ((x0 + x1) / 2, y - 26), (x1 + 4, y - 16), (x1 + 10, y + 16), ((x0 + x1) / 2, y + 10)], True), shade(c, -.16))
    with g.at(-110, -272):              # đĩa đèn dầu trên bệ tường
        g.path(smooth_path([(-40, -26), (40, -26), (20, -4), (22, 2), (-22, 2), (-20, -4)], True), CLAY)
        f = 1 + .12 * math.sin(g.t * 7) * math.sin(g.t * 3.1)
        g.glow(18, -44, 130, '#ffb45c', .5 * f)
        g.path(smooth_path([(10, -26), (8, -42), (18, -62 * f), (28, -42), (26, -26)], True), '#ffd27a', width=2.6, shade_k=0)
    with g.at(638, 4, scale=.86):       # khiên gỗ lăn đứng bịt khe răng bên phải
        for x in (-104, 104):
            wheel(g, x, -52, 52, WOOD2, 8)
        plank(g, -160, -104, 320, 30, WOOD2, 'trục')
        for i in range(5):
            plank(g, -135 + i * 54, -470 + (i * 37) % 28, 54, 382, shade(WOOD, (-.05, .07, -.12, .03, -.08)[i]), f'104{i}')
        for y in (-404, -180):
            plank(g, -148, y, 296, 30, WOOD2, f'104n{y}')
        g.rect(-34, -330, 68, 42, '#2a1d18', r=4, shade_k=0)
        for x, y in ((-108, -389), (108, -389), (-108, -165), (108, -165), (0, -389), (0, -165)):
            g.ellipse(x, y, 7, 7, BRONZE, width=2.4, shade_k=0)
    tuft(g, -500, -730, 8, 46, key='104')
    tuft(g, 380, -730, 7, 40, key='104b')
    tuft(g, -640, 6, 10, 70, key='104c')


# ---- [giá trưng bày trong kho]
@asset('HC-WPN-105', 'Giá ngang ba tầng gác cán dài, đầu bọc vải', era='CQ', basis=BASIS + 'giá gác vũ khí cán dài trong kho, dáng chung', tags=('gia_kho',), w=1240, h=470)
def shaft_rack(g):
    for y, n in ((-104, 3), (-238, 4), (-372, 3)):
        for i in range(n):
            yy, x0, x1 = y - 9 - i * 17 * (1 if i < 3 else .98), -560 + (i * 53) % 90, 440 + (i * 71) % 70
            c = (WOOD, '#a07a4e', shade(WOOD, -.18))[i % 3]
            g.rect(x0, yy - 6, x1 - x0, 12, c, r=4, width=3)
            g.path(smooth_path([(x1 - 8, yy - 9), (x1 + 34, yy - 15), (x1 + 88, yy - 3), (x1 + 84, yy + 6), (x1 + 34, yy + 13), (x1 - 8, yy + 9)], True), ('#d6c8a2', '#a9b0a0', '#c9a889')[(i + n) % 3], width=3)
            g.line([(x1 + 6, yy - 11), (x1 + 6, yy + 11)], 5, HIDE)
    for x in (-440, -30, 380):
        plank(g, x - 14, -452, 28, 456, WOOD2, f'105{x}')
        for y in (-104, -238, -372):
            g.path(smooth_path([(x - 26, y + 2), (x + 26, y + 2), (x + 40, y - 14), (x + 34, y + 20), (x - 34, y + 20), (x - 40, y - 14)], True), WOOD, width=3.4)
    plank(g, -480, -470, 900, 26, WOOD, '105t')
    with g.at(-232, -444):              # thẻ tre buộc dây, không chữ
        g.line([(0, 0), (0, 24)], 4)
        for i in range(3):
            g.rect(-20 + i * 14, 22, 12, 66, BAMBOO, r=2, width=2.6)


@asset('HC-WPN-106', 'Vách treo nỏ úp mặt, một móc trống còn in vệt bụi', era='CQ', basis=BASIS + 'nỏ gỗ sơn, chỉ dáng ngoài, thế kỷ IV–III TCN', tags=('gia_kho',), w=1020, h=520)
def crossbow_wall(g):
    for x in (-470, 446):
        plank(g, x, -500, 26, 504, WOOD2, f'106{x}')
    for i in range(5):
        plank(g, -446, -470 + i * 76, 894, 74, shade('#a5835a', (-.04, .05, -.08, .02, -.02)[i]), f'106b{i}')

    def bow(c, ghost=False):
        arc = [(-104, -22), (-82, -60), (-40, -82), (0, -88), (40, -82), (82, -60), (104, -22)]
        if ghost:
            g.curve(arc, 15, '#d8c49a', .75)
            g.line([(0, -84), (0, 128)], 22, '#d8c49a', .75)
            return
        g.curve([arc[0], (0, -8), arc[-1]], 4.6, INK)       # dây chùng, không căng
        g.curve(arc, 19, INK)
        g.curve(arc, 12, c)
        for q in (-40, 40):
            g.line([(q - 6, -90), (q + 6, -72)], 6, RED)
        g.path(smooth_path([(-13, -100), (13, -100), (15, 20), (24, 60), (16, 84), (22, 132), (-22, 132), (-16, 84), (-15, 20)], True), LACQ)
        g.line([(-4, -84), (-5, 10)], 3, shade(LACQ, .5), .7)
        for y in (40, 104):
            g.line([(-14, y), (14, y)], 5, RED)
    for i, x in enumerate((-340, -112, 116, 342)):
        with g.at(x, -262 + (i % 2) * 34, rot=(3, -2, 0, -4)[i]):
            bow((WOOD, '#7a5a3a', None, '#9a7748')[i] or WOOD, i == 2)
        g.ellipse(x, -388 + (i % 2) * 34, 9, 11, BRONZE, width=3)
        g.line([(x, -386 + (i % 2) * 34), (x, -356 + (i % 2) * 34)], 5, '#c6a763')


@asset('HC-WPN-107', 'Ba bộ giáp da tấm mặc trên giá chữ thập, một bộ rất nhỏ', era='CQ', basis=BASIS + 'giáp tấm da sơn xâu dây, vùng Sở, thế kỷ V–IV TCN', tags=('gia_kho',), w=900, h=440)
def lamellar(g):
    for i, (x, s, c, lace) in enumerate(((-270, 1.08, '#4a2f2b', RED), (42, 1.18, '#5e3b2a', '#d09a4a'), (302, .72, '#3e3532', '#c25a3c'))):
        with g.at(x, 0, scale=s):
            g.poly([(-70, 4), (-14, -30), (14, -30), (70, 4)], WOOD2)
            g.rect(-9, -350, 18, 330, WOOD, r=4)
            g.rect(-112, -298, 224, 18, WOOD, r=6)
            for k in range(3):          # vạt dưới xòe
                y0, w0 = -146 + k * 32, 66 + k * 9
                for q in range(6):
                    a = -w0 + q * w0 / 3
                    g.rect(a, y0, w0 / 3, 36, shade(c, (-.10, .08)[(q + k) % 2]), r=4, width=2.8, shade_k=.08)
                    g.line([(a + w0 / 6, y0 + 8), (a + w0 / 6, y0 + 16)], 3.4, lace)
            g.path(smooth_path([(-70, -292), (-36, -306), (-22, -286), (22, -286), (36, -306), (70, -292), (62, -210), (66, -138), (-66, -138), (-62, -210)], True), c)
            for k in range(4):
                y = -262 + k * 32
                g.line([(-62, y), (62, y)], 2.8, INK, .75)
                for q in range(-2, 3):
                    g.line([(q * 25, y - 6), (q * 25, y + 6)], 3.6, lace)
            for q in (-37, -12, 12, 37):
                g.line([(q, -284), (q, -140)], 2.2, INK, .5)
            for sx in (-1, 1):          # tay áo giáp
                for k in range(4):
                    g.path(smooth_path([(sx * (64 + k * 3), -300 + k * 30), (sx * (104 + k * 5), -290 + k * 30), (sx * (108 + k * 5), -258 + k * 30), (sx * (66 + k * 3), -264 + k * 30)], True), shade(c, .08 - k * .05), width=3)
            g.path(smooth_path([(-30, -300), (-24, -334), (24, -334), (30, -300), (0, -290)], True), shade(c, -.2))
            g.curve([(-64, -152), (0, -144), (64, -152)], 13, INK)
            g.curve([(-64, -152), (0, -144), (64, -152)], 7, lace)
    with g.at(302, 0):                  # bộ nhỏ: đôi hài trẻ đặt ngay ngắn bên dưới
        for q in (-62, -30):
            g.path(smooth_path([(q - 14, 6), (q - 14, -10), (q, -14), (q + 14, -6), (q + 18, 6)], True), '#b5543f', width=3)


@asset('HC-WPN-108', 'Hộp sơn mài mở nắp, kiếm đồng nằm trên lụa cạnh một rãnh trống', era='CQ', basis=BASIS + 'kiếm đồng và hộp sơn mài, thế kỷ V–III TCN', tags=('gia_kho',), w=820, h=360)
def sword_box(g):
    for s in (-1, 1):                   # án thấp chân cong
        g.path(smooth_path([(s * 316, -92), (s * 360, -92), (s * 350, -50), (s * 372, -4), (s * 330, 2), (s * 318, -44)], True), LACQ)
    plank(g, -390, -112, 780, 28, LACQ, '108', r=6)
    g.line([(-380, -98), (380, -98)], 4, RED)
    g.poly([(-326, -196), (-306, -346), (306, -346), (326, -196)], RED)     # nắp mở
    g.poly([(-296, -208), (-280, -330), (280, -330), (296, -208)], '#7c2b25', width=3)
    for x in (-190, 0, 190):
        g.curve([(x - 44, -250), (x - 10, -300), (x + 38, -286), (x + 22, -256), (x - 4, -268), (x + 10, -282)], 5.5, '#d9a552')
    g.poly([(-330, -198), (330, -198), (352, -112), (-352, -112)], LACQ)
    g.poly([(-306, -188), (306, -188), (322, -126), (-322, -126)], '#d8b46a', width=3)
    for q in range(-5, 6):              # nếp lụa
        g.curve([(q * 56 - 8, -186), (q * 58 + 10, -158), (q * 60 - 4, -128)], 2.6, shade('#d8b46a', -.32), .55)
    g.path(line_path([(-236, -146), (-150, -146), (-150, -153), (-132, -153), (-132, -148), (200, -147), (242, -140), (200, -133), (-132, -132), (-132, -127), (-150, -127), (-150, -134), (-236, -134)]), '#8a6530', width=2.6, shade_k=0)      # rãnh trống hình thanh kiếm
    with g.at(-24, -172, rot=-1.5, scale=.98):      # kiếm đồng dáng ngoài
        g.path(smooth_path([(-120, -10), (110, -9), (196, -7), (246, 0), (196, 7), (110, 9), (-120, 10)], True), BRONZE)
        g.line([(-112, 0), (232, 0)], 2.6, shade(BRONZE, .5))
        g.rect(-134, -17, 17, 34, shade(BRONZE, .15), r=4, width=3.4)
        g.rect(-206, -7, 74, 14, HIDE, r=4, width=3.4)
        for q in range(4):
            g.line([(-196 + q * 18, -7), (-190 + q * 18, 7)], 3, '#d9a552')
        g.ellipse(-212, 0, 13, 15, shade(BRONZE, .15), width=3.4)
    rope(g, [(300, -190), (336, -150), (344, -96), (330, -60), (340, -30)], 5, RED)


@asset('HC-WPN-109', 'Chum gốm lớn cắm giáo gãy như cắm chổi', era='CQ', basis=BASIS + 'chum gốm in văn thừng, thế kỷ V–III TCN', tags=('gia_kho',), w=640, h=560)
def jar_of_shafts(g):
    rnd = random.Random('chum')
    for x, a, L, k in ((-50, -16, 330, 0), (-22, -7, 420, 1), (8, 2, 372, 2), (34, 9, 452, 0), (58, 17, 316, 2), (-6, -2, 300, 0), (44, 24, 270, 1)):
        with g.at(x, -230, rot=a):
            top = -L + 70
            g.poly([(-7, 60), (-6, top), (-2, top - 20), (1, top - 6), (5, top - 26), (6, top), (7, 60)], (WOOD, '#a07a4e', WOOD2)[k])
            g.line([(-1, 40), (0, top + 14)], 1.8, shade(WOOD, -.4), .6)
            if k == 1:                  # dải vải buộc quanh cán
                g.path(smooth_path([(-9, top + 50), (9, top + 48), (26, top + 92), (12, top + 88), (4, top + 70), (-9, top + 68)], True), RED, width=3)
    p = smooth_path([(-86, -284), (-92, -262), (-136, -210), (-150, -130), (-116, -44), (-74, 4), (74, 4), (116, -44), (150, -130), (136, -210), (92, -262), (86, -284), (0, -274)], True)
    g.path(p, CLAY)
    with g.clip(p):
        for y in range(-226, -40, 13):  # văn thừng
            for x in range(-150, 151, 15):
                g.line([(x, y), (x + 8, y + 7)], 2.4, shade(CLAY, -.36), .55)
        for y in (-234, -150, -62):
            g.line([(-160, y), (160, y)], 6, shade(CLAY, -.28))
        g.curve([(-104, -204), (-122, -130), (-96, -58)], 12, shade(CLAY, .4), .4)
    g.path(smooth_path([(-98, -292), (0, -304), (98, -292), (98, -276), (0, -262), (-98, -276)], True), shade(CLAY, .1))
    g.curve([(-80, -285), (0, -291), (80, -285)], 5, '#3a2219')
    for x, s, c in ((-226, .56, '#8d5b3e'), (232, .72, '#9b7a5a')):      # hai vò nhỏ
        with g.at(x, 2, scale=s):
            g.path(smooth_path([(-54, -188), (-60, -170), (-110, -110), (-96, -30), (-50, 0), (50, 0), (96, -30), (110, -110), (60, -170), (54, -188), (0, -180)], True), c)
            g.ellipse(0, -190, 60, 13, shade(c, -.2))
            g.ellipse(0, -190, 44, 7, '#2b1c15', width=2.6, shade_k=0)
            g.curve([(-104, -98), (0, -84), (104, -98)], 5, shade(c, -.4), .7)
    for _ in range(5):                  # dăm gỗ
        x = rnd.uniform(-160, 170)
        g.poly([(x, 6), (x + 26, 1), (x + 30, 7), (x + 4, 11)], WOOD, width=2.4, shade_k=0)


@asset('HC-WPN-110', 'Mũ da xếp chồng như bát trên sạp tre, một chiếc ngửa đựng kê', era='CQ', basis=BASIS + 'mũ tấm da ghép, dáng chung, thế kỷ V–III TCN', tags=('gia_kho',), w=860, h=440)
def bowl_helmets(g):
    for x in (-350, 0, 350):
        g.rect(x - 15, -112, 30, 114, BAMBOO, r=6)
        g.line([(x - 14, -56), (x + 14, -56)], 4)
    for i in range(3):
        g.rect(-410, -140 + i * 15, 820, 16, shade(BAMBOO, (.08, -.05, .02)[i]), r=7, width=3)
        for x in range(-340 + i * 47, 400, 150):
            g.line([(x, -139 + i * 15), (x, -126 + i * 15)], 3, shade(BAMBOO, -.5))

    def cap(c, top):
        g.path(smooth_path([(-72, 0), (-68, -34), (-40, -66), (0, -76), (40, -66), (68, -34), (72, 0), (40, 8), (0, 10), (-40, 8)], True), c)
        for q in (-42, -15, 15, 42):
            g.curve([(q * .5, -72), (q * .95, -36), (q * 1.05, 6)], 2.8, INK, .7)
        g.curve([(-71, -5), (0, 6), (71, -5)], 11, INK)
        g.curve([(-71, -5), (0, 6), (71, -5)], 6, RED)
        if top:
            g.path(smooth_path([(-10, -70), (-8, -92), (0, -100), (8, -92), (10, -70)], True), BRONZE, width=3)
            g.path(smooth_path([(-4, -96), (-20, -126), (4, -138), (20, -118), (5, -96)], True), RED, width=3)
    for i, (x, n, c) in enumerate(((-290, 5, '#5e3b2a'), (-96, 3, '#4a2f2b'), (100, 6, '#6d4a34'))):
        for k in range(n):
            with g.at(x + 5 * math.sin(k * 2.1 + i), -148 - k * 29, rot=2.4 * math.sin(k * 1.7 + i * 2)):
                cap(shade(c, .06 * (k % 3) - .06), k == n - 1)
    with g.at(296, -140):               # mũ ngửa đựng kê, thìa gỗ
        g.path(smooth_path([(-76, -72), (-70, -34), (-40, -6), (0, 2), (40, -6), (70, -34), (76, -72), (0, -62)], True), '#5e3b2a')
        g.ellipse(0, -72, 78, 18, '#2e1d17')
        g.path(smooth_path([(-64, -72), (-30, -96), (6, -102), (40, -92), (64, -72), (0, -60)], True), '#e0b851', width=3)
        rnd = random.Random('kê')
        for _ in range(34):
            g.c.drawCircle(rnd.uniform(-46, 46), -76 - rnd.uniform(-6, 14), 2.6, g.paint(rnd.choice(('#b98a2c', '#f4d884'))))
        g.line([(20, -92), (76, -150)], 14)
        g.line([(20, -92), (76, -150)], 8, WOOD)


# ---- [bóng xa]
@asset('HC-WPN-111', 'Bóng xa: thành lũy dài và chòi canh mái cong', era='CQ', basis=BASIS + 'tường thành đất nện có chòi, dáng chung, thế kỷ V–III TCN', tags=('bong_xa',), w=1500, h=420)
def far_rampart(g):
    flat(g, [(-750, 12), (-560, -30), (-200, -46), (240, -34), (560, -44), (750, 12)], FAR)
    pts = [(-690, 0), (-676, -96)]
    for i in range(33):                 # tường răng, có đoạn sạt
        x = -676 + i * 41
        h = 128 + 22 * math.sin(i * .35) - (58 if 21 <= i <= 23 else 0)
        pts += [(x, -h), (x + 23, -h), (x + 23, -h + 15), (x + 41, -h + 15)]
    flat(g, [*pts, (690, 0)], FAR2, False)

    def tower(x, w, h, n):
        flat(g, [(x - w * .62, -40), (x - w * .5, -h), (x + w * .5, -h), (x + w * .62, -40)], FAR2, False)
        y = -h
        for k in range(n):
            q = w * (.80 - .16 * k)
            flat(g, [(x - q - 16, y - 6), (x - q * .7, y - 22), (x - q * .4, y - 46), (x + q * .4, y - 46), (x + q * .7, y - 22), (x + q + 16, y - 6), (x + q, y + 4), (x - q, y + 4)], FAR2)
            if k < n - 1:
                flat(g, [(x - q * .5, y - 40), (x - q * .5, y - 78), (x + q * .5, y - 78), (x + q * .5, y - 40)], FAR2, False)
                for s in (-.26, .02):
                    g.rect(x + q * s, y - 70, q * .22, 20, '#e8b769', outline=False, shade_k=0, alpha=.85)
            y -= 74
    tower(-430, 120, 210, 2)
    tower(40, 170, 196, 3)
    tower(520, 104, 200, 2)
    flat(g, [(4, 0), (4, -64), (24, -88), (56, -88), (76, -64), (76, 0)], FAR3)     # cổng mở, không lính
    g.curve([(40, -8), (90, 6), (60, 22)], 6, FAR3, .7)


@asset('HC-WPN-112', 'Bóng xa: đoàn xe bò rỗng quay về', era='CQ', basis=BASIS + 'xe thồ hai bánh do bò kéo, dáng chung thời cổ', tags=('bong_xa',), w=1500, h=260)
def far_carts(g):
    flat(g, [(-750, 12), (-600, -14), (-100, -30), (400, -16), (750, 12)], FAR)
    for i, (x, s) in enumerate(((-560, .86), (-240, .96), (100, 1.04), (450, 1.12))):
        with g.at(x, -16 - 8 * math.cos((x + 100) / 400), scale=s * 1.06):
            g.line([(-86, -72), (78, -66)], 9, FAR2)
            for q in (-80, -46, -12, 22, 54):
                g.line([(q, -70), (q - 5, -112 + (i * q) % 14)], 5, FAR2)
            g.line([(-88, -104), (54, -102)], 4.4, FAR2)
            g.line([(76, -66), (132, -52)], 6, FAR2)
            ring = g.stroke_paint(FAR2, 7)
            g.c.drawCircle(-14, -44, 41, ring)
            for a in range(0, 180, 30):
                p = turn(40, 0, a + i * 11)
                g.line([(-14 - p[0], -44 - p[1]), (-14 + p[0], -44 + p[1])], 3, FAR2)
            flat(g, [(104, -30), (100, -62), (122, -76), (168, -72), (190, -84), (212, -74), (222, -54), (206, -46), (192, -52), (180, -28), (112, -26)], FAR2)     # bò cúi đầu
            for q, k in ((110, 0), (124, 4), (164, -3), (177, 3)):
                g.line([(q, -34), (q + k, 0)], 7, FAR2)
            g.curve([(196, -80), (200, -98), (214, -100)], 4, FAR2)
            g.curve([(102, -58), (92, -40), (94, -22)], 3.6, FAR2)
            if i == 1:                  # một người ngồi bó gối trên sàn xe
                flat(g, [(-62, -72), (-66, -104), (-48, -116), (-30, -100), (-24, -74)], FAR2)
                g.c.drawCircle(-44, -126, 12, g.paint(FAR2))
                flat(g, [(-72, -128), (-44, -148), (-18, -128)], FAR2, False)


@asset('HC-WPN-113', 'Bóng xa: rừng kích nhô sau đồi', era='CQ', basis=BASIS + 'kích cán dài, dáng chung, thế kỷ V–III TCN', tags=('bong_xa',), w=1340, h=460)
def far_forest(g):
    rnd = random.Random('rừng kích')
    ridge = lambda x: -110 - 96 * math.exp(-((x + 60) / 330) ** 2) - 40 * math.exp(-((x - 430) / 160) ** 2)
    for row, c in ((1, FAR3), (0, FAR2)):
        for i in range(30 if row else 26):
            x = -540 + i * (37 if row else 42) + rnd.uniform(-12, 12)
            L, a = rnd.uniform(110, 168) + row * 34, rnd.uniform(-5, 5)
            with g.at(x, ridge(x) * min(1., (670 - abs(x)) / 420) ** 1.4 + 26, rot=a):
                g.line([(0, 0), (0, -L)], 5 - row, c)
                flat(g, [(-5, -L + 4), (0, -L - 32), (5, -L + 4)], c, False)
                s = 1 if i % 3 else -1
                flat(g, [(0, -L + 2), (s * 28, -L - 7), (0, -L - 7)], c, False)
                if i % 9 == 4:
                    w = 5 * math.sin(g.t * 2 + i)
                    flat(g, [(0, -L + 12), (36, -L + 14 + w), (72, -L + 28 + w), (36, -L + 32 + w), (0, -L + 42)], c, False)
    thoai = lambda x: ridge(x) * min(1., ((670 - abs(x)) / 420)) ** 1.4      # hai đầu đồi vuốt thoải xuống đất
    flat(g, [(-670, 8), *((x, thoai(x)) for x in range(-630, 631, 70)), (670, 8), (0, 14)], FAR)
    flat(g, [(-670, 10), (-400, -20), (-60, -24), (300, -30), (670, 10), (0, 14)], shade(FAR, -.14))
    for x in (-250, -228, 300):         # chim bay lên khỏi đồi
        y = -390 + (x * 3) % 40
        g.curve([(x - 13, y - 5), (x - 5, y - 9), (x, y), (x + 6, y - 9), (x + 14, y - 5)], 3.4, FAR2)


@asset('HC-WPN-114', 'Bóng xa: tháp gỗ công thành đứng im, chim làm tổ', era='CQ', basis=BASIS + 'tháp gỗ có bánh, dáng chung thời cổ', tags=('bong_xa',), w=860, h=820)
def far_tower(g):
    flat(g, [(-430, 12), (-280, -20), (0, -30), (260, -18), (430, 12)], FAR)
    c = FAR2
    for x in (-132, -48, 48, 132):
        g.c.drawCircle(x, -44, 33, g.paint(c))
        g.c.drawCircle(x, -44, 11, g.paint(FAR3))
    g.rect(-184, -96, 368, 34, c, outline=False, shade_k=0)
    lean = lambda x, y: (x * (1 + y / 1700.), y)
    for x in (-150, -52, 52, 150):
        g.line([lean(x, -90), lean(x, -700 + (60 if x == 150 else 0))], 17, c)
    for i, y in enumerate((-220, -350, -480, -610)):
        a, b = lean(-164, y), lean(164, y)
        g.line([a, b], 18, c)
        p, q = lean(-150, y), lean(150, y + 130)
        if i != 2:
            g.line([p, q], 8, c)
        g.line([lean(150, y), lean(-150, y + 130)], 8, c)
    for i, (y, h) in enumerate(((-350, 122), (-610, 118))):          # tấm ván che, thủng vài chỗ
        for k in range(8):
            if (i, k) in ((0, 5), (1, 2), (1, 6)):
                continue
            x = -150 + k * 38
            flat(g, [lean(x, y), lean(x + 34, y), lean(x + 34, y + h - (k * 17) % 26), lean(x, y + h - (k * 11) % 20)], c, False)
    flat(g, [(-120, -700), (-84, -744), (70, -738), (112, -690)], c, False)
    g.line([(150, -96), (292, -8)], 11, c)      # thang ngả xuống đất
    g.line([(190, -110), (330, -20)], 11, c)
    for k in range(6):
        u = (k + .5) / 6
        g.line([(150 + 142 * u, -96 + 88 * u), (190 + 140 * u, -110 + 90 * u)], 6, c)
    flat(g, [(-84, -736), (-72, -768), (28, -770), (44, -736)], c)       # tổ chim lớn
    for x, s, y in ((-46, -1, -766), (12, 1, -764)):
        with g.at(x, y, scale=1.05):
            g.c.scale(s, 1)
            g.line([(0, 0), (2, -34)], 4, c)
            flat(g, [(-26, -34), (-6, -52), (12, -50), (16, -74), (26, -80), (46, -72), (26, -70), (20, -46), (4, -32)], c)
    tuft_c = c
    for x in (-250, -232, -214, 236):
        g.line([(x, -14), (x + 5, -46)], 4, tuft_c)


@asset('HC-WPN-115', 'Bóng xa: lều trại và khói bếp chiều', era='CQ', basis=BASIS + 'lều vải dựng cọc, dáng chung thời cổ', tags=('bong_xa',), w=1460, h=560)
def far_camp(g):
    for i, (x, h) in enumerate(((-330, 300), (60, 360), (420, 270))):     # khói bay chậm, tan dần
        for k in range(11):
            u = (k + (g.t * .16 + i * .3) % 1.) / 11
            r = 9 + 46 * u
            g.c.drawOval(skia.Rect.MakeXYWH(x + 90 * u ** 1.4 + 13 * math.sin(k * .9 + g.t * .5 + i) * u - r, -84 - h * u - r * .7, r * 2, r * 1.4), g.paint(FAR3, .55 * (1 - u) * min(1., u * 9)))
    flat(g, [(-730, 12), (-520, -26), (-80, -38), (360, -24), (730, 12)], FAR)
    for x, w, h, k in ((-560, 170, 120, 0), (-410, 130, 96, 1), (-190, 230, 168, 0), (190, 190, 130, 1), (330, 128, 100, 0), (560, 180, 132, 1)):
        y = -16
        if k:                           # lều chóp có cọc thò
            flat(g, [(x - w / 2, y), (x - w * .16, y - h * .55), (x, y - h), (x + w * .16, y - h * .55), (x + w / 2, y)], FAR2)
            for s in (-1, 1):
                g.line([(x, y - h + 8), (x + s * 13, y - h - 20)], 4.4, FAR2)
        else:                           # lều mái dài
            flat(g, [(x - w / 2, y), (x - w * .42, y - h * .5), (x - w * .3, y - h), (x + w * .3, y - h * .94), (x + w * .42, y - h * .5), (x + w / 2, y)], FAR2, False)
            g.line([(x - w * .3, y - h), (x - w * .3, y - h - 26)], 4.4, FAR2)
        flat(g, [(x - w * .09, y), (x, y - h * .5), (x + w * .09, y)], '#e2a45a' if x in (-190, 330) else FAR3, False)
        g.line([(x - w / 2, y), (x - w * .62, y + 6)], 3, FAR2)
    for x, c in ((-36, 1), (20, 1), (92, 1)):   # ba người ngồi quanh bếp
        flat(g, [(x - 17, -26), (x - 13, -60), (x + 3, -70), (x + 15, -54), (x + 21, -26)], FAR2)
        g.c.drawCircle(x + (5 if x < 40 else -5), -80, 11, g.paint(FAR2))
    f = 1 + .2 * math.sin(g.t * 6) * math.sin(g.t * 2.3)
    g.glow(56, -44, 90, '#ffab52', .6 * f)
    flat(g, [(44, -28), (48, -46), (56, -66 * f), (64, -46), (70, -28)], '#ffc86e')


# ---- [bỏ lại sau biến cố]
@asset('HC-WPN-116', 'Khiên nứt đôi tựa gốc cây đang nảy chồi', era='CQ', basis=BASIS + 'khiên gỗ da sơn mài, vùng Sở, thế kỷ IV–III TCN', tags=('bo_lai',), w=700, h=520)
def split_shield(g):
    bark = '#7a5d47'
    g.path(smooth_path([(-250, 6), (-150, -26), (-96, -110), (-100, -300), (-70, -330), (-30, -304), (20, -340), (74, -310), (92, -200), (110, -90), (180, -30), (290, 6), (60, 12), (-60, 12)], True), bark)
    g.path(smooth_path([(-98, -304), (-68, -334), (-28, -308), (20, -344), (74, -312), (40, -284), (-40, -280)], True), '#d3b184')
    g.curve([(-60, -306), (-10, -316), (44, -308)], 3, '#9c7a52')
    for a in ([(-60, -270), (-70, -150), (-110, -50)], [(20, -280), (30, -150), (10, -20)], [(68, -260), (74, -130), (120, -40)], [(-20, -240), (-16, -160), (-30, -80)]):
        g.curve(a, 3.4, shade(bark, -.45), .75)
    sway = 2 * math.sin(g.t * 1.2)
    for x, h, k in ((-66, 96, -14), (28, 132, 10), (62, 82, 26)):         # chồi non
        tip = (x + k + sway, -322 - h)
        g.curve([(x, -318), (x + k * .4, -322 - h * .55), tip], 8, INK)
        g.curve([(x, -318), (x + k * .4, -322 - h * .55), tip], 4.4, '#7d9150')
        for q, s in ((.45, -1), (.62, 1), (.8, -1), (1., 0)):
            leaf(g, x + k * q + sway * q, -320 - h * q, s * 58 + k * .4, 1.05, '#93b05a')
    with g.at(196, -18, rot=-17):
        rnd = random.Random('nứt khiên')
        cut = [(18, 10), *((rnd.uniform(-10, 26) + 6, y) for y in range(-20, -320, -34)), (4, -330)]
        for s in (0, 1):                # hai nửa hở nhau
            side = [(-140, 20), (-140, -340)] if s == 0 else [(140, 20), (140, -340)]
            p = line_path([*cut, side[1], side[0]])
            with g.at(0 if s == 0 else 30, 0 if s == 0 else 8, rot=0 if s == 0 else 13):
                with g.clip(p):
                    shield(g, 1.02)
                g.c.drawPath(line_path(cut[1:-1]), g.stroke_paint(INK, 4))
    tuft(g, 132, 8, 9, 66, '#93a04c', key='116')
    tuft(g, 300, 8, 9, 56, '#93a04c', key='116b')
    tuft(g, -210, 6, 8, 44, '#93a04c', key='116c')


@asset('HC-WPN-117', 'Đôi giày cỏ và cây kích gãy trong tuyết, dấu chân đi mất', era='CQ', basis=BASIS + 'giày cỏ bện và kích đồng, dáng chung, thế kỷ V–III TCN', tags=('bo_lai',), w=1040, h=330)
def snow_sandals(g):
    snow = '#e9edf0'
    g.path(smooth_path([(-510, 10), (-400, -20), (-230, -54), (-60, -40), (120, -62), (320, -30), (510, 10), (200, 20), (-200, 20)], True), snow, shade_k=.10)
    for i in range(7):                  # dấu chân nhỏ dần
        x, s = 96 + i * 60, 1 - i * .075
        g.ellipse(x, -40 + i * 6.4 + (9 if i % 2 else -4), 20 * s, 7.5 * s, '#a9b8c6', outline=False, shade_k=0)
        g.ellipse(x + 2, -38 + i * 6.4 + (9 if i % 2 else -4), 14 * s, 4.6 * s, '#8c9db0', outline=False, shade_k=0)
    with g.at(-330, -26, rot=16):       # nửa cán cắm nghiêng còn đầu kích
        halberd(g, 0, 0, 212, 0, WOOD, k=1.45)
        g.path(smooth_path([(8, -231), (40, -242), (72, -234), (44, -228), (10, -221)], True), snow, width=2.4, shade_k=0)     # tuyết đọng trên nhánh ngang
    with g.at(-148, -34, rot=-9):        # nửa cán gãy nằm
        g.poly([(-104, -8), (150, -6), (150, 6), (-100, 8), (-118, 2), (-98, 1), (-122, -5)], WOOD)
        g.path(smooth_path([(-20, -8), (20, -19), (80, -17), (116, -6)], True), snow, width=2.6, shade_k=0)
    for x, r, f in ((-34, -8, 1), (44, 12, 1)):        # giày cỏ bện
        with g.at(x, -46, rot=r):
            g.path(smooth_path([(-44, 0), (-46, -12), (-10, -15), (34, -14), (50, -4), (36, 6), (-20, 8)], True), STRAW)
            for q in range(-34, 40, 11):
                g.line([(q, -13), (q + 5, 5)], 2.2, shade(STRAW, -.42), .8)
            g.curve([(-32, -12), (-18, -44), (10, -40), (30, -12)], 10, INK)
            g.curve([(-32, -12), (-18, -44), (10, -40), (30, -12)], 5.4, shade(STRAW, -.12))
            g.curve([(-40, -10), (-52, -34), (-28, -44)], 9, INK)
            g.curve([(-40, -10), (-52, -34), (-28, -44)], 4.6, shade(STRAW, -.12))
            g.path(smooth_path([(-30, -13), (-6, -25), (24, -14), (0, -9)], True), snow, width=2.2, shade_k=0)
    g.path(smooth_path([(-420, 8), (-330, -30), (-270, -22), (-200, 6)], True), snow, width=3, shade_k=.06)
    rnd = random.Random('cỏ khô')
    for x in (-456, 250, 268):
        for _ in range(3):
            g.line([(x, -6), (x + rnd.uniform(-16, 20), -rnd.uniform(48, 86))], 3.6, '#8f7b52')


@asset('HC-WPN-118', 'Bánh xe lớn chôn nửa, dây bầu leo kín và ra quả', era='CQ', basis=BASIS + 'bánh xe nhiều nan, mộ xe ngựa thế kỷ V–III TCN', tags=('bo_lai',), w=680, h=430)
def gourd_wheel(g):
    with g.clip(line_path([(-400, -600), (400, -600), (400, -4), (-400, -4)])):
        wheel(g, 0, -96, 236, '#7d6a56', 20, rot=9, lost=(3, 4, 11))
    soil(g, -340, 340, 34, '#8a6c4a', '118')
    vine = [(-262, -14), (-250, -120), (-180, -262), (-60, -330), (70, -326), (180, -250), (222, -130), (170, -60)]
    vine2 = [(-262, -14), (-150, -60), (-60, -150), (30, -130), (120, -190), (190, -240)]
    rnd = random.Random('bầu')
    for v, n in ((vine, 15), (vine2, 9)):
        g.curve(v, 9, INK)
        g.curve(v, 5, '#5f7a3e')
        m = skia.PathMeasure(smooth_path(v), False)
        for i in range(n):
            q, tan = m.getPosTan(m.getLength() * (i + .5) / n)
            a = math.degrees(math.atan2(tan.y(), tan.x())) + (150 if i % 2 else 20)
            leaf(g, q.x(), q.y(), a, rnd.uniform(1.1, 1.7), mix('#74904a', '#a9ba5e', rnd.random() * .5), 1.9)
    sway = 2.5 * math.sin(g.t * 1.1)
    for x, y, s, c in ((-120, -286, 1., '#c9b25e'), (92, -316, 1.25, '#b7a552'), (4, -140, .85, '#9fae5a')):       # quả bầu eo
        with g.at(x, y, rot=sway * (1 if x < 0 else -1), scale=s):
            g.curve([(0, 0), (3, 12), (0, 24)], 7, INK)
            g.curve([(0, 0), (3, 12), (0, 24)], 3.6, '#5f7a3e')
            g.path(smooth_path([(-7, 22), (7, 22), (20, 40), (13, 62), (34, 86), (26, 118), (0, 128), (-26, 118), (-34, 86), (-13, 62), (-20, 40)], True), c)
            g.curve([(-12, 38), (-14, 50)], 5, shade(c, .5), .6)
            g.curve([(-22, 86), (-20, 106)], 6, shade(c, .5), .6)
    for x, y in ((-226, -178), (150, -282), (-20, -166), (206, -160)):         # hoa bầu trắng
        for a in range(0, 360, 72):
            px, py = turn(0, -10, a)
            g.ellipse(x + px, y + py, 8, 8, '#f6f1e2', width=2, shade_k=0)
        g.c.drawCircle(x, y, 5, g.paint('#e3b945'))
    tuft(g, 280, 2, 8, 50, key='118')


@asset('HC-WPN-119', 'Trống thủng mặt thành ổ gà mái', era='CQ', basis=BASIS + 'trống gỗ bịt da, dáng chung, thế kỷ V–III TCN', tags=('bo_lai',), w=720, h=420)
def hen_drum(g):
    g.path(smooth_path([(-190, -8), (-214, -120), (-190, -232), (-70, -276), (90, -276), (150, -230), (150, -20), (80, 6), (-90, 6)], True), RED)       # tang trống nằm ngang
    for a in (-140, -84):
        g.curve([(a, -262 + abs(a) * .1), (a - 22, -130), (a, 0)], 3.4, shade(RED, -.45), .8)
    g.ellipse(96, -134, 118, 142, shade(RED, .06))
    for a in range(0, 360, 20):
        x, y = 96 + 108 * math.cos(math.radians(a)), -134 + 131 * math.sin(math.radians(a))
        g.ellipse(x, y, 5.6, 6.4, '#e6b860', width=2, shade_k=0)
    g.ellipse(96, -134, 94, 116, '#e2cda0')
    hole = smooth_path([(24, -190), (52, -226), (96, -206), (134, -222), (166, -178), (160, -110), (172, -66), (120, -34), (70, -30), (26, -62), (36, -120)], True)
    g.path(hole, '#2b1b17', shade_k=0)
    with g.clip(hole):
        rnd = random.Random('rơm ổ')
        for _ in range(46):
            x, y = rnd.uniform(10, 176), rnd.uniform(-92, -26)
            a = rnd.uniform(-.7, .7)
            g.line([(x - 26 * math.cos(a), y - 26 * math.sin(a)), (x + 26 * math.cos(a), y + 26 * math.sin(a))], 3.6, mix(STRAW, '#8f7033', rnd.random() * .6))
    for x, a in ((40, -30), (164, 24), (150, -20)):        # mảnh da cong ra
        g.path(smooth_path([(x, -200 if a < 0 else -70), (x + a, -188 if a < 0 else -52), (x + a * .6, -160 if a < 0 else -88)], True), '#d3bb8a', width=3)
    bob = 1.5 * math.sin(g.t * 2.2)
    with g.at(98, -58, scale=1.1):       # gà mái ấp
        g.path(smooth_path([(-62, -6), (-78, -52), (-58, -66), (-36, -46), (6, -50), (26, -84 + bob), (44, -96 + bob), (60, -82 + bob), (56, -50), (50, -10), (24, 8), (-34, 8)], True), '#c98a4a')
        g.path(smooth_path([(-40, -34), (-4, -40), (18, -20), (-6, -4), (-36, -10)], True), '#a96a34', width=3)
        for q in (-24, -6):
            g.curve([(q, -32), (q + 8, -20), (q, -9)], 2.6, '#7a4822')
        g.path(smooth_path([(32, -92 + bob), (34, -108 + bob), (42, -100 + bob), (49, -110 + bob), (53, -92 + bob)], True), '#c23a2c', width=2.6, shade_k=0)
        g.poly([(59, -84 + bob), (74, -76 + bob), (58, -72 + bob)], '#e3a93c', width=2.4, shade_k=0)
        g.c.drawCircle(49, -83 + bob, 3.4, g.paint(INK))
    for i, (x, s) in enumerate(((216, 1), (268, -1), (310, 1))):       # gà con
        hop = 3 * abs(math.sin(g.t * 2.6 + i * 2))
        with g.at(x, 0):
            g.c.scale(s, 1)
            for q in (-4, 5):
                g.line([(q, -10), (q + 1, 2)], 3.4, '#c98a2c')
            g.ellipse(0, -20 - hop * .4, 18, 15, '#efc954', width=3)
            g.ellipse(11, -39 - hop, 11, 11, '#f3d468', width=3)
            g.poly([(20, -41 - hop), (30, -37 - hop), (20, -33 - hop)], '#d98a2c', width=2, shade_k=0)
            g.c.drawCircle(14, -41 - hop, 2.2, g.paint(INK))
    for x, y in ((236, 6), (252, 2), (288, 7), (334, 4), (196, 7)):
        g.c.drawCircle(x, y, 3, g.paint('#e0b851'))
    tuft(g, -236, 4, 9, 58, key='119')


@asset('HC-WPN-120', 'Lưỡi qua cũ tra cán thành cuốc, bên luống mầm và nón', era='CQ', basis=BASIS + 'qua đồng tái dùng làm nông cụ, ý dàn dựng', tags=('bo_lai',), w=1000, h=440)
def hoe_garden(g):
    for r, (y, h) in enumerate(((-26, 26), (4, 30))):       # hai luống đất
        soil(g, -470 + r * 40, 440 + r * 40, h, shade('#7d5c3d', -.08 * r), f'120{r}', y)
        for i in range(9):
            x = -400 + r * 52 + i * 92
            if r == 1 and i in (4, 5):
                continue
            k = .8 + .35 * ((i * 7 + r * 3) % 5) / 5
            g.curve([(x, y - h + 6), (x + 2, y - h - 20 * k)], 6.5, INK)
            g.curve([(x, y - h + 6), (x + 2, y - h - 20 * k)], 3.4, '#7da052')
            for a in (-52, 50):
                leaf(g, x + 2, y - h - 16 * k, a, k * 1.0, '#93b85a', 1.2)
    with g.at(30, -8, rot=-14):         # cuốc cắm đất, lưỡi là qua đồng cũ
        g.rect(-7, -390, 14, 384, WOOD, r=5)
        g.path(smooth_path([(-14, -36), (30, -44), (86, -24), (112, 12), (74, 2), (30, -14), (-14, -12)], True), BRONZE)
        g.curve([(0, -28), (50, -26), (90, -4)], 2.8, shade(BRONZE, .5))
        rope(g, [(-12, -44), (12, -34)], 7)
        rope(g, [(-12, -30), (12, -20)], 7)
        g.path(smooth_path([(-12, -386), (12, -386), (12, -330), (-12, -330)], True), RED, width=3)
        g.path(smooth_path([(-104, -302), (-50, -346), (-4, -392), (46, -350), (100, -314), (50, -292), (-46, -286)], True), STRAW)        # nón treo đầu cán
        for q in (-70, -36, 0, 36, 68):
            g.curve([(-4, -386), (q * .6, -338), (q * 1.1, -294)], 2.4, shade(STRAW, -.4), .7)
        g.curve([(-60, -298), (-20, -262), (34, -296)], 3.4, HIDE)
    with g.at(300, -6):                 # giỏ hạt và gáo nước
        g.path(smooth_path([(-70, -64), (-54, -4), (54, -4), (70, -64), (0, -54)], True), BAMBOO)
        for q in range(-3, 4):
            g.line([(q * 18, -58), (q * 14, -8)], 2.4, shade(BAMBOO, -.4), .7)
        g.curve([(-62, -36), (0, -28), (62, -36)], 2.6, shade(BAMBOO, -.4), .8)
        g.ellipse(0, -64, 71, 15, shade(BAMBOO, -.25))
        g.path(smooth_path([(-54, -64), (-10, -86), (40, -78), (56, -64), (0, -54)], True), '#e0b851', width=3)
    with g.at(-300, -44):               # một con sẻ nhìn luống mầm
        g.path(smooth_path([(-22, -4), (-14, -24), (6, -34), (22, -28), (22, -12), (8, 2), (-8, 4), (-42, 8)], True), '#9a6c48', width=3)
        g.poly([(22, -26), (34, -20), (22, -17)], '#d99a3c', width=2, shade_k=0)
        g.c.drawCircle(14, -25, 2.4, g.paint(INK))
        for q in (-4, 5):
            g.line([(q, 2), (q + 1, 14)], 3)
