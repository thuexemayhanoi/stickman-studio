"""Lô 01 đạo cụ sân khấu: HC-WPN-001..024, bối cảnh thời Thế chiến thứ nhất (1914–1918).

Đạo cụ cách điệu cho sân khấu, KHÔNG vận hành: chỉ khối dáng ngoài, không cơ cấu, không số đo, không nhà chế tạo, không cờ hay huy hiệu.
Gốc (0, 0) là điểm chạm sàn; y âm đi lên; người đứng cao 330 đơn vị.
Bốn cách dàn cảnh (tags): tien_canh = mô-đun lớn làm khung hình; gia_kho = nhiều món xếp trật tự;
bong_xa = bóng nhỏ ở chân trời (không viền mực); bo_lai = vật nằm lại sau khi người đã đi.
"""
import math
import random

import skia

from ...core.draw import INK, line_path, mix, shade, smooth_path
from ...core.registry import asset

TAU = math.tau
WOOD, WOOD2, IRON, CANVAS, TARP, STRAW, EARTH, LEATHER, RED = '#8a6844', '#6b4e34', '#62666f', '#a2946f', '#7b7a5c', '#cdb06c', '#6e5a44', '#6a4630', '#a8432f'
FAR, FAR2, FAR3 = '#5b6371', '#3f4654', '#717a89'
BASIS = 'đạo cụ sân khấu cách điệu, không vận hành: '


# ---- bút phụ
def turn(x, y, deg):
    r = math.radians(deg)
    return x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)


def plank(g, x, y, w, h, c, key='', nails=0, r=3., **k):
    """Tấm ván: thớ chạy theo cạnh dài, đinh ở hai đầu."""
    rnd = random.Random(f'ván{key}{x}{y}')
    g.rect(x, y, w, h, c, r=r, **k)
    along = w >= h
    for _ in range(2 + int(max(w, h) // 160)):
        q, a, b = rnd.uniform(.18, .82), rnd.uniform(.02, .4), rnd.uniform(.55, .98)
        bend = rnd.uniform(-.06, .06)
        pts = [(x + w * a, y + h * q), (x + w * (a + b) / 2, y + h * (q + bend)), (x + w * b, y + h * q)] if along else [(x + w * q, y + h * a), (x + w * (q + bend), y + h * (a + b) / 2), (x + w * q, y + h * b)]
        g.curve(pts, 1.8, shade(c, -.38), .55)
    for i in range(nails):
        for e in (0, 1):
            px, py = (x + (7 if not e else w - 7), y + h * (i + 1) / (nails + 1)) if along else (x + w * (i + 1) / (nails + 1), y + (7 if not e else h - 7))
            g.c.drawCircle(px, py, 2.4, g.paint(INK, .8))


def beam(g, x0, y0, x1, y1, w, c, key=''):
    """Thanh gỗ nghiêng nối hai điểm."""
    d, rot = math.dist((x0, y0), (x1, y1)), math.degrees(math.atan2(y1 - y0, x1 - x0))
    with g.at(x0, y0, rot=rot):
        plank(g, 0, -w / 2, d, w, c, key)


def rope(g, pts, w=6., c='#b79a63'):
    g.curve(pts, w + 4, INK)
    g.curve(pts, w, c)
    m = skia.PathMeasure(smooth_path(pts), False)
    n = max(2, int(m.getLength() / (w * 1.7)))
    for i in range(n):
        p, tan = m.getPosTan(m.getLength() * (i + .5) / n)
        nx, ny = -tan.y(), tan.x()
        g.line([(p.x() + nx * w * .42 - tan.x() * w * .25, p.y() + ny * w * .42 - tan.y() * w * .25), (p.x() - nx * w * .42 + tan.x() * w * .25, p.y() - ny * w * .42 + tan.y() * w * .25)], 1.6, shade(c, -.55), .8)


def tuft(g, x, y, n=9, h=60., c='#76803f', key='', spread=30., lean=0., w=4.5):
    """Bụi cỏ: lá cong thuôn, có lá gãy."""
    rnd = random.Random(f'cỏ{key}{x}')
    blades = sorted(((rnd.uniform(-1, 1), rnd.uniform(.5, 1.), rnd.random()) for _ in range(n)), key=lambda q: q[1], reverse=True)
    for s, k, m in blades:
        x0, tip = x + s * spread * .5, (x + s * spread * 1.25 + lean * k * h * .5, y - h * k)
        mid = (x0 + (tip[0] - x0) * .30, y - h * k * .62)
        col = mix(c, '#b9ab5c', m * .55)
        g.path(smooth_path([(x0 - w / 2, y + 1), (mid[0] - w * .45, mid[1]), tip, (mid[0] + w * .45, mid[1]), (x0 + w / 2, y + 1)], True), col, shade_k=0, width=2.2)


def poppy(g, x, y, h, lean=0., c='#c4452f', size=11.):
    top = (x + lean, y - h)
    g.curve([(x, y), (x + lean * .3, y - h * .55), top], 3.4, '#5b6a37')
    with g.at(*top, rot=lean * .6):
        for a in (-100, 100, 0, 180):
            px, py = turn(0, -size * .55, a)
            g.ellipse(px, py, size * .72, size * .60, c if a else shade(c, .16), rot=a, width=2.2, shade_k=0)
        g.c.drawCircle(0, 0, size * .30, g.paint('#2a1a1c'))


def soil(g, x0, x1, h=14., c=EARTH, key='', y=0., outline=False):
    """Dải đất gồ thấp dưới chân đạo cụ."""
    rnd = random.Random(f'đất{key}')
    n = max(4, int((x1 - x0) / 60))
    top = [(x0 + (x1 - x0) * i / n, y - h * math.sin(math.pi * i / n) ** .6 * rnd.uniform(.65, 1.1)) for i in range(n + 1)]
    g.path(smooth_path([*top, (x1 - 20, y + 5), ((x0 + x1) / 2, y + 8), (x0 + 20, y + 5)], True), c, outline=outline, shade_k=.12, width=3)
    for _ in range(n):
        px = rnd.uniform(x0 + 30, x1 - 30)
        g.c.drawOval(skia.Rect.MakeXYWH(px, y - rnd.uniform(0, h * .5), rnd.uniform(5, 13), rnd.uniform(3, 6)), g.paint(shade(c, rnd.choice((-.4, .3))), .7))


def wheel(g, x, y, r, c=WOOD2, spokes=12, rim=.13, sy=1., rot=0., lost=(), arc=None, hub=.17):
    """Bánh gỗ nan hoa. lost: nan gãy còn mẩu; arc=(từ độ, quét độ): vành chỉ còn một phần."""
    with g.at(x, y, rot=rot, sy=sy) if sy != 1. or rot else g.at(x, y):
        for i in range(spokes):
            with g.at(0, 0, rot=360 * i / spokes):
                if i in lost:
                    g.poly([(-r * .032, 0), (-r * .036, -r * .44), (-r * .01, -r * .40), (r * .008, -r * .50), (r * .034, -r * .42), (r * .032, 0)], c, width=3)
                else:
                    g.poly([(-r * .036, 0), (-r * .028, -r * .93), (r * .028, -r * .93), (r * .036, 0)], c, width=3)
        ring = skia.Path()
        k = r * (1 - rim)
        if arc:
            a0, sweep = arc
            ring.arcTo(skia.Rect.MakeLTRB(-r, -r, r, r), a0, sweep, True)
            px, py = turn(r * .955, 0, a0 + sweep + 2.5)
            ring.lineTo(px, py)
            ring.arcTo(skia.Rect.MakeLTRB(-k, -k, k, k), a0 + sweep, -sweep, False)
            px, py = turn(r * .92, 0, a0 - 2.5)
            ring.lineTo(px, py)
            ring.close()
        else:
            ring.addOval(skia.Rect.MakeLTRB(-r, -r, r, r))
            ring.addOval(skia.Rect.MakeLTRB(-k, -k, k, k))
            ring.setFillType(skia.PathFillType.kEvenOdd)
        g.path(ring, shade(c, -.12))
        if not arc:
            g.c.drawCircle(0, 0, r * .965, g.stroke_paint(IRON, r * .035))
        g.ellipse(0, 0, r * hub, r * hub, shade(c, .15))
        g.ellipse(0, 0, r * hub * .45, r * hub * .45, IRON, width=2.5)


def longgun(g, x, y, L, rot=0., c=WOOD, strap=True, wrap=False, metal=IRON):
    """Bóng súng trường dài dáng cũ dựng đứng: khối báng gỗ và ống thép trơn, không chi tiết."""
    with g.at(x, y, rot=rot):
        k = L / 300.
        g.rect(-3.4 * k, -L, 6.8 * k, L * .46, metal, r=2, width=3.2)
        g.path(smooth_path([(-16 * k, 0), (13 * k, -5 * k), (11 * k, -54 * k), (4 * k, -86 * k), (7 * k, -118 * k), (6 * k, -212 * k), (0, -219 * k), (-6 * k, -212 * k), (-7 * k, -118 * k), (-8 * k, -90 * k), (-14 * k, -62 * k)], True), c, width=3.6)
        g.curve([(-9 * k, -20 * k), (-6 * k, -52 * k), (-1 * k, -80 * k)], 2 * k, shade(c, .35), .7)
        for q in (142, 200):
            g.rect(-8 * k, -q * k, 16 * k, 6 * k, shade(metal, .12), r=2, width=2.4)
        if strap:
            g.curve([(9 * k, -206 * k), (24 * k, -150 * k), (23 * k, -84 * k), (13 * k, -34 * k)], 6 * k + 3, INK)
            g.curve([(9 * k, -206 * k), (24 * k, -150 * k), (23 * k, -84 * k), (13 * k, -34 * k)], 6 * k, LEATHER)
        if wrap:
            g.path(smooth_path([(-8 * k, -258 * k), (8 * k, -258 * k), (12 * k, -284 * k), (7 * k, -306 * k), (-7 * k, -307 * k), (-12 * k, -283 * k)], True), '#c9bb95', width=3)
            g.line([(-8 * k, -263 * k), (8 * k, -266 * k)], 4 * k, '#7d5c3a')


def helmet(g, x, y, s=1., c='#6c7057', rot=0., flip=False, kind=0):
    """Mũ sắt dáng chung: chỏm tròn, vành loe. flip=True là lật ngửa."""
    with g.at(x, y, rot=rot + (180 if flip else 0), scale=s):
        if kind == 0:           # vành rộng, chỏm thấp
            g.path(smooth_path([(-44, 0), (-38, -26), (-20, -45), (4, -49), (26, -42), (40, -22), (45, 0)], False), c, outline=False, shade_k=0)
            dome = [(-42, -2), (-39, -24), (-22, -44), (3, -49), (27, -42), (40, -22), (43, -2)]
            g.path(smooth_path([*dome, (0, 4)], True), c)
            g.path(smooth_path([(-66, 3), (-40, -8), (0, -11), (42, -8), (67, 3), (42, 7), (0, 6), (-42, 7)], True), shade(c, .08))
        elif kind == 1:         # chỏm cao có gờ dọc
            g.path(smooth_path([(-46, 0), (-44, -30), (-26, -54), (2, -60), (28, -53), (42, -28), (46, -2), (0, 4)], True), c)
            g.path(smooth_path([(-40, -34), (-24, -58), (2, -67), (28, -58), (40, -34), (25, -50), (2, -57), (-23, -50)], True), shade(c, .10), width=3)
            g.path(smooth_path([(-60, 4), (-46, -5), (46, -5), (58, 2), (44, 6), (-44, 7)], True), shade(c, -.1))
        else:                   # sụp gáy
            g.path(smooth_path([(-50, 8), (-48, -20), (-34, -46), (-4, -56), (26, -48), (40, -26), (42, -8), (56, -2), (40, 1), (6, -2), (-24, 6), (-46, 17)], True), c)
        g.curve([(-26, -34), (-10, -43), (8, -45)], 3.5, shade(c, .45), .55)


def bag(g, x, y, w=150., h=58., c=CANVAS, key='', rot=0.):
    """Bao cát: bụng phồng, hai góc túm, chỉ khâu."""
    rnd = random.Random(f'bao{key}{x:.0f}{y:.0f}')
    c = shade(c, rnd.uniform(-.16, .14))
    j = [rnd.uniform(-.04, .04) for _ in range(8)]
    with g.at(x, y, rot=rot + rnd.uniform(-1.6, 1.6)):
        g.path(smooth_path([(-w * .50, -h * (.30 + j[0])), (-w * (.44), -h * .82), (-w * .2, -h * (.99 + j[1])), (w * .18, -h * (1. + j[2])), (w * .43, -h * .84),
                            (w * .50, -h * (.34 + j[3])), (w * .42, -h * .05), (0, h * .02), (-w * .42, -h * .05)], True), c)
        g.curve([(-w * .40, -h * .50), (-w * .1, -h * (.42 + j[4])), (w * .16, -h * (.46 + j[5]))], 2, shade(c, -.4), .6)
        g.curve([(w * .30, -h * .74), (w * .385, -h * .5), (w * .36, -h * .2)], 2.4, shade(c, -.5), .8)
        for q in (.70, .52, .34):
            g.line([(w * .345, -h * q), (w * .415, -h * (q - .03))], 2, shade(c, -.55), .8)


def cloth(g, pts, c, folds=(), width=None, smooth=True, hem=None):
    """Tấm vải, bạt: khối lớn và vài nếp gấp."""
    g.path(smooth_path(pts, True) if smooth else line_path(pts), c, width=width)
    for f in folds:
        g.curve(f, 3, shade(c, -.42), .75)
        g.curve([(x + 5, y) for x, y in f], 2.6, shade(c, .28), .5)
    if hem:
        g.curve(hem, 2.2, shade(c, -.45), .8)


def crate(g, x, y, w, h, c=WOOD, key='', rope_=False, slats=3, lid=True):
    """Hòm gỗ thưa nan, nẹp hai đầu. x, y: góc dưới trái. Không chữ, không ký hiệu."""
    for i in range(slats):
        plank(g, x, y - h + h * i / slats, w, h / slats, shade(c, (-.08, .05, -.02, .08)[i % 4]), f'{key}{i}')
    e = min(24., w * .13)
    for q in (x + 3, x + w - e - 3):
        plank(g, q, y - h - 2, e, h + 4, shade(c, -.14), f'{key}n{q:.0f}', nails=1)
    if lid:
        plank(g, x - 6, y - h - 13, w + 12, 15, shade(c, .10), f'{key}l')
    if rope_:
        for q in (.36, .66):
            rope(g, [(x + w * q, y - h - 13), (x + w * q + 3, y - h * .5), (x + w * q - 1, y)], 6)


def straw(g, x0, x1, y, n=26, h=26., key='', droop=0.):
    rnd = random.Random(f'rơm{key}')
    for _ in range(n):
        x, a = rnd.uniform(x0, x1), rnd.uniform(-1.1, 1.1)
        L = rnd.uniform(.5, 1.) * h
        tip = (x + math.sin(a) * L * 1.2, y - math.cos(a) * L + droop * abs(math.sin(a)) * L)
        g.curve([(x, y + 4), ((x + tip[0]) / 2, (y + tip[1]) / 2 - 4), tip], 5, INK, .85)
        g.curve([(x, y + 4), ((x + tip[0]) / 2, (y + tip[1]) / 2 - 4), tip], 2.6, mix(STRAW, '#a8853f', rnd.random() * .7))


def tag(g, x, y, s=1., rot=6.):
    """Nhãn giấy buộc dây, chữ chỉ là vệt mực."""
    with g.at(x, y, rot=rot, scale=s):
        g.curve([(0, -16), (3, -8), (0, 0)], 2, INK)
        g.poly([(-9, 5), (0, -2), (9, 5), (9, 30), (-9, 30)], '#e9dfc4', width=2.4, shade_k=0)
        for i, w in enumerate((11, 8, 10)):
            g.line([(-6, 11 + i * 6), (-6 + w, 11 + i * 6)], 1.4, '#5a4c40', .8)


def boot(g, x, y, s=1., c='#4b382c', face=1, gape=0., rot=0.):
    """Giày cao cổ: ống xẹp, mũi tròn; gape>0: mõm há."""
    with g.at(x, y, rot=rot, scale=s):
        g.c.scale(face, 1)
        if gape:
            with g.at(6, -8, rot=0):
                g.poly([(-30, 8), (56, 8 + 2), (58, 2), (-30, 0)], shade(c, -.4), width=3)
            g.poly([(14, -10), (56, -14 - gape), (58, 0)], '#241712', outline=False, shade_k=0)
        lift = -gape
        g.path(smooth_path([(-27, -4), (-29, -34), (-24, -66), (-20, -84), (2, -88), (8, -80), (6, -58), (12, -42), (36, -32 + lift * .6), (58, -20 + lift), (60, -6 + lift), (30, -6 + lift * .4), (0, -4)], True), c)
        g.path(smooth_path([(-20, -84), (-8, -90), (4, -87), (0, -80), (-12, -78)], True), '#20150f', width=2.6, shade_k=0)
        if not gape:
            g.rect(-29, -7, 90, 9, shade(c, -.45), r=3, width=3)
        for i in range(4):
            g.line([(4 - i * .5, -74 + i * 10), (14 + i * 3.4, -70 + i * 10.5)], 2.6, '#c8b48a')
        g.curve([(14, -70), (26, -64), (22, -50), (32, -44)], 2.4, '#c8b48a')


def lantern(g, x, y, s=1., on=.9, c='#4a4d54'):
    """Đèn bão treo: (x, y) là móc trên cùng."""
    with g.at(x, y, scale=s):
        g.curve([(0, 0), (-20, 26), (-22, 62)], 4, INK)
        g.curve([(0, 0), (20, 26), (22, 62)], 4, INK)
        g.path(smooth_path([(-13, 18), (0, 10), (13, 18), (18, 32), (-18, 32)], True), c, width=3)
        g.path(smooth_path([(-16, 34), (16, 34), (22, 56), (15, 80), (-15, 80), (-22, 56)], True), mix('#c9d2cf', '#ffcf74', on), width=3, shade_k=0)
        if on:
            g.path(smooth_path([(0, 46), (6, 60), (0, 74), (-6, 60)], True), '#fff3c9', outline='#f0913c', width=2.5, shade_k=0)
        g.rect(-20, 80, 40, 17, c, r=4, width=3)
        for q in (-17, 17):
            g.line([(q, 34), (q, 80)], 3, INK)


def horse(g, x, y, s=1., c=FAR2, step=0.):
    """Bóng ngựa kéo xe rất nhỏ ở xa."""
    with g.at(x, y, scale=s):
        g.path(smooth_path([(-34, -44), (-30, -62), (0, -60), (22, -66), (36, -88), (44, -92), (60, -76), (56, -70), (44, -72), (36, -52), (28, -40), (0, -38)], True), c, outline=False, shade_k=0)
        for q, d in ((-28, -6), (-20, 7), (22, -7), (29, 6)):
            g.line([(q, -46), (q + d * .4 + step, -22), (q + d + step, 0)], 6, c)
        g.curve([(-34, -58), (-44, -44), (-42, -28)], 5, c)


def bare_tree(g, x, y, h, c=FAR2, key='', w=16.):
    """Cây trụi: thân cụt cành, đệ quy ba tầng, tiền định."""
    rnd = random.Random(f'cây{key}')

    def grow(x0, y0, a, L, w0, n):
        x1, y1 = x0 + math.sin(a) * L, y0 - math.cos(a) * L
        g.path(line_path([(x0 - w0 / 2, y0 + 2), (x0 + w0 / 2, y0 + 2), (x1 + w0 * .3, y1), (x1 - w0 * .3, y1)]), c, outline=False, shade_k=0)
        if n:
            for s in (-1, 1) if n > 1 else (rnd.choice((-1, 1)),):
                grow(x1, y1, a + s * rnd.uniform(.32, .72), L * rnd.uniform(.52, .72), w0 * .58, n - 1)
            if rnd.random() < .6:
                q = rnd.uniform(.4, .7)
                grow(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q, a + rnd.choice((-1, 1)) * rnd.uniform(.7, 1.1), L * .45, w0 * .4, 0)
    grow(x, y, rnd.uniform(-.08, .08), h * .46, w, 3)


# ---- [dựng tiền cảnh]
@asset('HC-WPN-001', 'Ba khẩu súng dài dựng chụm, đầu bọc vải, mũ sắt treo', era='WW1', basis=BASIS + 'súng trường bộ binh dài, nói chung, đầu thế kỷ XX; cách dựng chụm khi nghỉ chân', tags=('tien_canh',), w=560, h=640)
def stack_of_arms(g):
    soil(g, -270, 290, 16, key='001')
    longgun(g, 34, -10, 588, rot=-1.5, c=shade(WOOD, -.22), wrap=True)
    longgun(g, -196, 0, 610, rot=19, c=WOOD, wrap=True, strap=False)
    longgun(g, 214, 0, 606, rot=-20.5, c=shade(WOOD, -.08), wrap=True)
    rope(g, [(-34, -486), (-2, -470), (40, -488), (6, -502), (-32, -492)], 8)
    g.curve([(-26, -470), (-44, -430), (-52, -398)], 7, INK)
    g.curve([(-26, -470), (-44, -430), (-52, -398)], 4, LEATHER)
    helmet(g, -56, -362, 1.45, rot=-14)
    with g.at(86, 0):           # túi dết và bi đông để dưới chân
        cloth(g, [(-66, -4), (-70, -78), (-40, -104), (30, -106), (58, -84), (60, -6)], CANVAS, width=4)
        g.path(smooth_path([(-70, -92), (-20, -112), (40, -108), (64, -86), (54, -46), (0, -34), (-58, -46)], True), shade(CANVAS, .08))
        g.rect(-9, -62, 18, 32, LEATHER, r=3, width=3)
    g.ellipse(-86, -38, 34, 38, '#6f7a72')
    g.rect(-94, -92, 16, 18, IRON, r=3, width=3)
    g.curve([(-116, -62), (-86, -30), (-54, -58)], 5, LEATHER)
    tuft(g, 246, 0, 9, 74, key='a')
    tuft(g, -262, 2, 7, 52, key='b')


@asset('HC-WPN-002', 'Tường bao cát chữ U chừa khe nhìn', era='WW1', basis=BASIS + 'bao cát đắp công sự, thế kỷ XX, nói chung', tags=('tien_canh',), w=1420, h=470)
def sandbag_wall(g):
    rnd = random.Random('u')
    soil(g, -710, 710, 20, key='002')
    heights = {-3: 6, -2: 5, -1: 2, 0: 2, 1: 2, 2: 4, 3: 6}
    for row in range(6):
        for col in range(-4, 5):
            slot = col * 186 + (93 if row % 2 else 0)
            level = heights.get(round(slot / 186), 6 if abs(slot) > 600 else 0)
            if abs(slot) > 645 or row >= level:
                continue
            bag(g, slot + rnd.uniform(-6, 6), -row * 70, 200, 78, key=f'{row}{col}')
    plank(g, -262, -166, 540, 24, WOOD2, 'kê')          # ván kê mép khe
    helmet(g, 322, -300, 1.25, kind=0, rot=4)
    g.ellipse(-196, -196, 26, 30, '#c9c3b0')              # ca men, cành lá
    g.curve([(-172, -210), (-154, -196), (-172, -182)], 6, INK)
    g.curve([(-172, -210), (-154, -196), (-172, -182)], 3, '#c9c3b0')
    for x, k, h in ((-560, 'c', 90), (612, 'd', 66)):
        tuft(g, x, -346, 9, h, key=k, spread=44)


@asset('HC-WPN-003', 'Cọc chữ X và dây rối, chiếc khăn mắc lại', era='WW1', basis=BASIS + 'hàng rào dây cọc gỗ, đầu thế kỷ XX', tags=('tien_canh',), w=1240, h=420)
def wire_posts(g):
    soil(g, -610, 610, 16, key='003')
    crosses = ((-430, 1.), (40, 1.16), (470, .94))
    for i, (x, s) in enumerate(crosses):
        with g.at(x, 6, scale=s):
            beam(g, -118, 0, 96, -330, 26, shade(WOOD2, -.1), f'x{i}')
            beam(g, 118, 0, -92, -338, 26, WOOD2, f'y{i}')
            rope(g, [(-16, -150), (12, -176), (18, -140), (-12, -164)], 7, '#8b7a5c')
    rnd = random.Random('dây')
    for j, (y0, y1) in enumerate(((-300, -286), (-196, -214), (-92, -84))):
        pts = [(x, y0 + (y1 - y0) * (x + 560) / 1120 + rnd.uniform(-20, 20)) for x in range(-560, 561, 80)]
        g.curve(pts, 5, INK)
        g.curve([(x, y - 1) for x, y in pts], 1.8, '#9a938c')
        for x, y in pts[1:-1]:
            for a in (35, -40):
                p, q = turn(0, -11, a), turn(0, 11, a)
                g.line([(x + p[0], y + p[1]), (x + q[0], y + q[1])], 3, INK)
    for x, y, r in ((-240, -210, 74), (-150, -150, 60), (262, -180, 82), (320, -120, 54)):       # cuộn dây rối
        for k in range(3):
            g.c.drawOval(skia.Rect.MakeXYWH(x - r * (1 - k * .1), y - r * .8 + k * 9, r * 2 * (1 - k * .16), r * 1.5 - k * 12), g.stroke_paint(INK, 3.4))
    with g.at(-160, -262):          # khăn len đỏ mắc lại, đuôi bay
        w = math.sin(g.t * 1.7) * 7
        cloth(g, [(-26, -16), (26, -24), (34, -2), (70, 26 + w * .3), (150, 34 + w), (156, 66 + w), (70, 62 + w * .3), (12, 22), (-24, 12)], RED, [[(20, 2), (64, 40), (118, 50 + w * .6)]])
        cloth(g, [(-14, 0), (16, -4), (30, 60), (22, 128 + w * .4), (-12, 126 + w * .4), (-6, 60)], shade(RED, -.14), [[(4, 14), (12, 60), (8, 112)]])
        for i in range(5):
            g.line([(-8 + i * 7, 124 + w * .4), (-9 + i * 7, 142 + w * .4)], 3.4, RED)
    tuft(g, -330, 2, 8, 60, key='q')
    tuft(g, 200, 2, 10, 78, key='r', spread=40)


@asset('HC-WPN-004', 'Khẩu pháo cũ ngủ dưới tấm bạt', era='WW1', basis=BASIS + 'pháo dã chiến bánh gỗ, nói chung; phủ kín, chỉ thấy khối', tags=('tien_canh',), w=1120, h=520)
def sleeping_gun(g):
    soil(g, -540, 540, 16, key='004')
    beam(g, 60, -150, 500, -14, 44, WOOD2, 'càng')
    g.rect(462, -44, 62, 40, IRON, r=5)
    wheel(g, 40, -176, 168, shade(WOOD2, -.25), 12)
    cloth(g, [(-520, -330), (-506, -392), (-420, -404), (-210, -404), (-120, -470), (10, -506), (120, -480), (196, -400), (232, -286), (262, -188), (196, -154), (110, -206), (30, -166), (-60, -214),
              (-130, -190), (-190, -286), (-330, -300), (-470, -296)], TARP,
          [[(-120, -462), (-96, -340), (-116, -214)], [(10, -500), (30, -360), (26, -190)], [(116, -470), (160, -330), (186, -176)], [(-400, -400), (-372, -350), (-380, -306)], [(-250, -402), (-226, -340), (-236, -300)]])
    for q in ((-440, -400, -446, -300), (-292, -404, -300, -302)):
        rope(g, [(q[0], q[1]), (q[0] + 12, (q[1] + q[3]) / 2), (q[2], q[3])], 8)
    rope(g, [(-150, -452), (-60, -420), (60, -424), (168, -430)], 8)
    rope(g, [(60, -424), (74, -330), (64, -236)], 8)
    wheel(g, -36, -188, 184, WOOD2, 12)
    tuft(g, -250, 0, 9, 74, key='k', spread=40)
    tuft(g, 170, 2, 11, 92, key='l', spread=46)
    for x, h, le in ((-292, 96, -16), (-212, 78, 12), (216, 104, 18)):
        poppy(g, x, 0, h, le, size=13)


@asset('HC-WPN-005', 'Bánh xe pháo gãy, cỏ đã cao', era='WW1', basis=BASIS + 'bánh gỗ nan hoa của xe kéo, đầu thế kỷ XX', tags=('tien_canh',), w=640, h=540)
def broken_wheel(g):
    soil(g, -310, 310, 26, key='005')
    with g.at(-10, -236, rot=-9):
        wheel(g, 0, 0, 262, shade(WOOD2, .05), 12, rim=.12, lost=(1, 2, 8), arc=(28, 262), hub=.15)
    with g.at(210, -22, rot=-24):           # đoạn vành rơi ra
        g.path(smooth_path([(-120, 6), (-60, -26), (10, -34), (76, -22), (110, 2), (100, 22), (60, 6), (4, -4), (-52, 4), (-104, 30)], True), shade(WOOD2, -.1))
    beam(g, -280, -8, -120, -46, 20, WOOD2, 'nan')
    for x, n, h, k in ((-230, 9, 104, 'a'), (-130, 8, 66, 'b'), (-20, 9, 86, 'c'), (70, 8, 60, 'd'), (268, 8, 78, 'e')):
        tuft(g, x, 4, n, h, key=k, spread=40)
    for x, h, le in ((-184, 128, -10), (-160, 96, 16), (34, 118, 14)):
        poppy(g, x, 2, h, le, size=14)


@asset('HC-WPN-006', 'Khung cửa hầm gỗ, bao cát và ngọn đèn bão', era='WW1', basis=BASIS + 'cửa hầm trú ẩn chống gỗ, nói chung, 1914–1918', tags=('tien_canh', 'khung'), w=1800, h=1000)
def dugout_door(g):
    earth = shade(EARTH, -.35)
    rnd = random.Random('mép đất')
    outer = [(-896, 12), *((-890 + rnd.uniform(-14, 14), y) for y in range(-120, -900, -130)), (-850, -972), *((x, -986 + rnd.uniform(-14, 10)) for x in range(-700, 701, 140)),
             (850, -972), *((890 + rnd.uniform(-14, 14), y) for y in range(-900, -100, 130)), (896, 12)]
    inner = [(500, 12), (506, -400), (512, -812), (0, -816), (-512, -812), (-506, -400), (-500, 12)]
    arch = smooth_path(outer)
    for q in inner:
        arch.lineTo(*q)
    arch.close()
    g.path(arch, earth)
    rnd = random.Random('đất cửa')
    for s in (-1, 1):
        for i in range(16):
            x, y = s * rnd.uniform(600, 860), -rnd.uniform(60, 900)
            g.ellipse(x, y, rnd.uniform(10, 26), rnd.uniform(7, 16), shade(earth, rnd.choice((.18, -.3, .3))), width=2.4, shade_k=0)
        plank(g, s * 500 - 34, -830, 68, 838, WOOD2 if s < 0 else shade(WOOD2, -.12), f'cột{s}')
        for q in (-700, -470, -240):        # ván lót vách
            plank(g, -640 if s < 0 else 538, q, 104, 34, shade(WOOD2, -.25), f'v{q}{s}')
    beam(g, -470, -640, -350, -790, 34, WOOD2, 'chống trái')
    beam(g, 470, -640, 350, -790, 34, WOOD2, 'chống phải')
    plank(g, -600, -862, 1200, 74, WOOD, 'đà', nails=2)
    for i, x in enumerate((-560, -350, -140, 70, 280, 490)):
        bag(g, x + 30, -862, 216, 82, key=f'n{i}')
    for i, x in enumerate((-450, -230, 0, 226, 440)):
        bag(g, x + 20, -930, 214, 80, key=f'm{i}')
    for x, y in ((-700, 0), (-610, -72), (-770, -74), (-690, -146), (700, 0), (800, -70), (650, -72)):
        bag(g, x, y, 214, 84, key='chân')
    g.glow(-258, -660, 330, '#ffbf62', .42)
    g.line([(-258, -790), (-258, -742)], 5, INK)
    lantern(g, -258, -744, 1.35)
    with g.at(396, -640):           # áo mưa treo đinh
        cloth(g, [(-24, 0), (22, -4), (46, 40), (54, 150), (60, 236), (6, 226), (-46, 240), (-52, 120), (-44, 36)], '#5c6350', [[(-8, 30), (-14, 130), (-18, 222)], [(22, 40), (28, 140), (32, 224)]])


@asset('HC-WPN-007', 'Chồng hòm gỗ buộc dây, bạt rủ', era='WW1', basis=BASIS + 'hòm gỗ quân nhu đóng nan, đầu thế kỷ XX; không ký hiệu', tags=('tien_canh',), w=960, h=640)
def crates_l(g):
    crate(g, -440, 0, 300, 190, WOOD, 'a', True)
    crate(g, -128, 0, 300, 170, shade(WOOD, -.1), 'b', True)
    crate(g, 188, 0, 260, 150, shade(WOOD, .08), 'c')
    crate(g, -420, -204, 260, 180, shade(WOOD, .1), 'd')
    crate(g, -430, -398, 220, 150, shade(WOOD, -.06), 'e', True)
    cloth(g, [(-452, -566), (-330, -586), (-196, -572), (-176, -520), (-150, -400), (-40, -238), (30, -200), (60, -172), (24, -120), (-40, -138), (-84, -90), (-130, -150), (-190, -230), (-246, -300), (-296, -420), (-380, -470), (-456, -500)],
          TARP, [[(-300, -574), (-246, -440), (-160, -290), (-60, -150)], [(-220, -560), (-196, -440), (-100, -290), (0, -186)], [(-396, -570), (-376, -520), (-368, -480)]])
    with g.at(318, -164):           # cuộn thừng và cái búa gỗ để quên
        for k in range(4):
            g.c.drawOval(skia.Rect.MakeXYWH(-62 + k * 2, -26 - k * 11, 124 - k * 4, 34), g.stroke_paint(INK, 13))
            g.c.drawOval(skia.Rect.MakeXYWH(-62 + k * 2, -26 - k * 11, 124 - k * 4, 34), g.stroke_paint('#b79a63', 8.5))
    tag(g, 60, -128, 1.7, 5)


@asset('HC-WPN-008', 'Ghế băng nhà ga: áo khoác, khẩu súng, chiếc ba lô chờ chủ', era='WW1', basis=BASIS + 'hành trang bộ binh, nói chung, đầu thế kỷ XX', tags=('tien_canh',), w=820, h=420)
def bench(g):
    for x in (-330, 330):
        g.path(smooth_path([(x - 26, 0), (x - 20, -110), (x + 4, -128), (x + 24, -110), (x + 30, 0), (x + 14, 0), (x + 4, -96), (x - 10, 0)], True), IRON)
        g.rect(x - 9, -330, 18, 220, IRON, r=4)
    for i, y in enumerate((-322, -270, -218)):
        plank(g, -384, y, 768, 38, shade(WOOD, (-.05, .06, -.1)[i]), f'l{i}', nails=1)
    plank(g, -398, -150, 796, 30, shade(WOOD, .12), 'ngồi', nails=1)
    plank(g, -392, -124, 784, 16, shade(WOOD, -.2), 'ngồi dưới')
    longgun(g, 262, 0, 372, rot=5, c=shade(WOOD, -.2))
    # áo khoác vắt qua lưng ghế, tay áo buông
    coat = '#7c7a5e'
    cloth(g, [(-318, -346), (-240, -366), (-150, -360), (-84, -342), (-72, -250), (-60, -130), (-52, -62), (-120, -52), (-190, -66), (-250, -54), (-330, -64), (-326, -180)], coat,
          [[(-240, -356), (-232, -220), (-244, -70)], [(-150, -352), (-142, -200), (-128, -62)]])
    cloth(g, [(-318, -340), (-292, -350), (-276, -280), (-280, -150), (-290, -92), (-326, -90), (-332, -180)], shade(coat, -.12), [[(-300, -320), (-302, -200), (-308, -104)]])
    g.path(smooth_path([(-250, -368), (-196, -388), (-140, -366), (-160, -338), (-200, -350), (-236, -338)], True), shade(coat, .12))
    for y in (-300, -240, -180, -120):
        g.c.drawCircle(-104, y, 6, g.paint('#c9a65a'))
        g.c.drawCircle(-104, y, 6, g.stroke_paint(INK, 2.4))
    # ba lô có chăn cuộn
    with g.at(82, -150):
        cloth(g, [(-78, 2), (-86, -90), (-66, -146), (0, -156), (66, -146), (84, -90), (76, 2)], CANVAS)
        g.path(smooth_path([(-88, -112), (-60, -160), (0, -170), (62, -160), (88, -112), (80, -70), (0, -56), (-80, -70)], True), shade(CANVAS, .1))
        for x in (-38, 38):
            g.rect(x - 8, -128, 16, 96, LEATHER, r=3, width=3)
            g.rect(x - 11, -64, 22, 16, '#b7995c', r=2, width=2.4)
        g.path(smooth_path([(-104, -150), (-96, -186), (0, -198), (96, -186), (104, -150), (0, -160)], True), '#8d8676')
        g.ellipse(-98, -168, 13, 19, shade('#8d8676', -.2), width=3)
    helmet(g, 176, -154, 1.0, kind=2, rot=3)


# ---- [giá trưng bày trong kho]
@asset('HC-WPN-009', 'Giá gỗ mười chỗ, chín khẩu súng dài và một chỗ trống', era='WW1', basis=BASIS + 'giá súng kho quân nhu, nói chung, đầu thế kỷ XX', tags=('gia_kho',), w=880, h=430)
def rack_ten(g):
    plank(g, -430, -400, 30, 400, WOOD2, 'trụ trái')
    plank(g, 400, -400, 30, 400, WOOD2, 'trụ phải')
    plank(g, -412, -292, 824, 26, shade(WOOD2, -.18), 'thanh sau')
    for i in range(10):
        x = -360 + i * 80
        if i == 6:
            continue
        longgun(g, x, -40, 338, rot=(.8, -.6, .4, -.3, .9, 0, 0, -.7, .5, -.4)[i], c=shade(WOOD, (0, -.12, .08, -.2, .05, -.06, 0, -.14, .1, -.04)[i]), strap=i % 3 == 0)
    plank(g, -442, -46, 884, 46, WOOD, 'bệ', nails=1)
    plank(g, -442, -250, 884, 30, WOOD, 'thanh trước', nails=1)
    for i in range(10):
        g.path(smooth_path([(-372 + i * 80, -250), (-360 + i * 80, -236), (-348 + i * 80, -250)], False), shade(WOOD, -.55), width=3, shade_k=0)
    plank(g, -452, -424, 904, 28, shade(WOOD, .1), 'nóc')
    tag(g, 120, -232, 1.8, -5)


@asset('HC-WPN-010', 'Tủ ba tầng xếp mũ sắt', era='WW1', basis=BASIS + 'mũ sắt bộ binh, vài dáng nói chung, 1915–1918', tags=('gia_kho',), w=620, h=620)
def helmet_shelf(g):
    g.rect(-292, -596, 584, 580, shade(WOOD2, -.5), shade_k=0)
    for i in range(7):
        g.line([(-292 + i * 97, -590), (-292 + i * 97, -20)], 2.4, shade(WOOD2, -.75))
    kinds = ((0, 0, 0, 1), (1, 2, 2, 0), (2, 0, 1))
    for r, row in enumerate(kinds):
        y = -418 + r * 180
        n = len(row)
        for i, k in enumerate(row):
            x = (-201 + i * 134) if n == 4 else (-150 + i * 150)
            helmet(g, x + (6 if r == 1 else 0), y - 6, .98, ('#6c7057', '#717a80', '#5f6350', '#7a7460')[(i + r * 2) % 4], rot=(0, -3, 2, 1)[i], kind=k)
        if r == 0:
            tag(g, -262, y + 34, 1.1, 3)
        plank(g, -296, y, 592, 24, WOOD, f'kệ{r}')
    # mũ thứ tư ở kệ dưới lật ngửa, đựng quả bi trẻ con ai bỏ quên
    for x in (-316, 284):
        plank(g, x, -616, 32, 616, WOOD2, f'cột{x}')
    plank(g, -330, -640, 660, 32, shade(WOOD, .08), 'nóc', nails=1)
    plank(g, -300, -34, 600, 34, shade(WOOD2, .06), 'chân')


@asset('HC-WPN-011', 'Bàn kiểm kê: lưỡi lê trong bao, nhãn giấy, sổ và đèn', era='WW1', basis=BASIS + 'lưỡi lê để trong bao, dáng chung, đầu thế kỷ XX', tags=('gia_kho',), w=860, h=500)
def inventory_table(g):
    for x in (-372, 332):
        plank(g, x, -196, 40, 196, WOOD2, f'chân{x}')
    beam(g, -350, -62, 352, -62, 20, shade(WOOD2, -.15), 'giằng')
    plank(g, -418, -222, 836, 34, WOOD, 'mặt', nails=1)
    with g.at(-70, -226):           # bảng nỉ nghiêng treo thành hàng
        plank(g, -300, -248, 600, 248, WOOD2, 'khung')
        g.rect(-280, -230, 560, 212, '#4d5a4a', r=4, shade_k=.1)
        for i in range(8):
            x = -238 + i * 68
            if i == 5:
                g.poly([(x - 9, -196), (x + 9, -196), (x + 8, -70), (x, -56), (x - 8, -70)], shade('#4d5a4a', .22), outline=False, shade_k=0)
                tag(g, x, -60, 1.1, 4)
                continue
            with g.at(x, -200, rot=(1, -1.5, .5, -1, 1.4, 0, -.8, 1)[i]):
                c = ('#4a3a2e', '#55483a', '#3f4248')[i % 3]
                g.rect(-7, -2, 14, 46, WOOD, r=4, width=3)                 # cán gỗ
                g.rect(-13, 42, 26, 8, IRON, r=2, width=2.6)               # chắn tay
                g.path(smooth_path([(-10, 50), (10, 50), (9, 130), (0, 154), (-9, 130)], True), c, width=3)
                g.line([(-9, 64), (9, 64)], 3, '#b7995c')
            tag(g, x, -44, 1., (-3, 4, -2, 5, 3, 0, -4, 2)[i])
    with g.at(296, -224):           # sổ mở và lọ mực
        g.path(smooth_path([(-66, 0), (-62, -20), (-30, -26), (0, -16), (32, -26), (64, -20), (68, 0)], True), '#efe6cd')
        g.line([(0, -16), (0, 0)], 3)
        for q in (-1, 1):
            g.line([(q * 14, -16), (q * 50, -17)], 2, '#5a4c40', .8)
    with g.at(382, -222, scale=.86):
        g.rect(-20, -30, 40, 30, '#2f3340', r=5)
        g.curve([(4, -30), (22, -74), (44, -104)], 5, INK)
        g.curve([(4, -30), (22, -74), (44, -104)], 2.4, '#e9dfc4')
    g.glow(250, -330, 210, '#ffc874', .34)
    g.curve([(214, -224), (206, -330), (232, -396), (264, -400)], 9, INK)
    g.curve([(214, -224), (206, -330), (232, -396), (264, -400)], 4.5, '#b7995c')
    g.poly([(236, -400), (296, -400), (322, -352), (212, -352)], '#3f5a4c')
    g.ellipse(214, -226, 34, 9, '#b7995c')


@asset('HC-WPN-012', 'Ba thùng mở nắp lót rơm, xếp bậc thang', era='WW1', basis=BASIS + 'thùng gỗ lót rơm chở mũ, bi đông, đầu thế kỷ XX', tags=('gia_kho',), w=980, h=520)
def straw_crates(g):
    crate(g, 60, 0, 380, 190, shade(WOOD, -.14), 'đế', lid=False)
    crate(g, 90, -200, 300, 130, shade(WOOD, -.05), 'đế2', lid=False)
    for x, y, w, h, k in ((-470, 0, 300, 120, 'a'), (-168, -96, 290, 120, 'b'), (116, -330, 270, 116, 'c')):
        if k == 'b':
            crate(g, x - 6, 0, w + 12, 92, shade(WOOD, -.12), 'kê b', lid=False, slats=2)
        with g.at(x + w * .5, y - h + 6, rot=-9 if k != 'c' else 8):          # nắp dựa phía sau
            plank(g, -w * .5, -96, w, 92, shade(WOOD, -.28), f'nắp{k}')
        straw(g, x + 14, x + w - 14, y - h + 4, 46, 62, f's{k}')
        if k == 'a':
            for i in range(3):
                g.ellipse(x + 66 + i * 84, y - h - 12, 34, 36, ('#6f7a72', '#7a7f78', '#667068')[i])
                g.rect(x + 58 + i * 84, y - h - 64, 16, 18, IRON, r=3, width=3)
        elif k == 'b':
            for i in range(2):
                helmet(g, x + 84 + i * 122, y - h - 8, .92, rot=(-5, 6)[i], kind=i)
        else:                   # thùng trên cùng trống, chỉ còn vết lõm trong rơm
            g.path(smooth_path([(x + 60, y - h - 6), (x + 134, y - h - 20), (x + 206, y - h - 4), (x + 134, y - h + 8)], True), shade(STRAW, -.6), width=2.6, shade_k=0)
        straw(g, x + 10, x + w - 10, y - h + 12, 34, 38, f't{k}', 1.5)
        crate(g, x, y, w, h, shade(WOOD, (.08, .02, .12)['abc'.index(k)]), k, lid=False)
        tag(g, x + w * .5, y - h * .55, 1.2, 4)


@asset('HC-WPN-013', 'Giá móc mặt nạ phòng độc, sáu khuôn mặt trống', era='WW1', basis=BASIS + 'mặt nạ vải phòng hơi độc, dáng ngoài, 1915–1918', tags=('gia_kho',), w=840, h=520)
def mask_rail(g):
    for x in (-376, 376):
        s = 1 if x > 0 else -1
        beam(g, x + 44 * s, 0, x, -494, 24, WOOD2, f'a{x}')
        beam(g, x - 60 * s, 0, x, -494, 24, shade(WOOD2, -.12), f'b{x}')
        plank(g, x - 48, -150, 96, 18, WOOD2, f'c{x}')
    plank(g, -420, -496, 840, 34, WOOD, 'xà', nails=1)
    for i in range(6):
        x, tone = -290 + i * 116, ('#9a8e6a', '#8a8468', '#a1936c', '#857c5d', '#968a6a', '#8d8160')[i]
        with g.at(x, -462 + (0, 8, 2, 10, 4, 6)[i], rot=(-2, 1.5, 3, -3, 1, -1.5)[i], scale=1.12):
            g.curve([(0, 0), (-3, 14), (0, 26)], 4, INK)
            g.path(smooth_path([(-30, 30), (0, 20), (30, 30), (44, 74), (38, 118), (18, 146), (-18, 146), (-38, 118), (-44, 74)], True), tone)
            g.curve([(-24, 44), (0, 36), (24, 44)], 2.4, shade(tone, -.45), .8)
            for e in (-18, 18):
                g.ellipse(e, 82, 14.5, 15.5, '#b9c4bf', width=4.5, shade_k=0)
                g.c.drawCircle(e - 4, 77, 4, g.paint('#f3f7f2', .85))
            # ống vải và hộp tròn buông thõng, không chi tiết bên trong
            g.limb([(0, 128), (4 * (-1) ** i, 156), (10 * (-1) ** i, 188)], 20, 17, '#6d6a60')
            for q in range(4):
                g.line([(-8 + 2 * (-1) ** i * q, 146 + q * 11), (9 + 2 * (-1) ** i * q, 146 + q * 11)], 2.2, INK, .7)
            g.rect(10 * (-1) ** i - 19, 186, 38, 46, '#737a6a', r=7)


@asset('HC-WPN-014', 'Ống trụ gỗ cắm gươm trong vỏ, gậy và ô', era='WW1', basis=BASIS + 'gươm sĩ quan để trong vỏ, dáng chung, đầu thế kỷ XX', tags=('gia_kho',), w=340, h=640)
def sword_barrel(g):
    def sword(x, rot, c, L=470, knuckle=True):
        with g.at(x, -120, rot=rot):
            g.path(smooth_path([(-9, 0), (-10, -L * .5), (-8, -L * .74), (8, -L * .74), (9, -L * .5), (9, 0)], True), c, width=3.4)
            g.rect(-11, -L * .74 - 6, 22, 12, '#b7995c', r=2, width=3)
            g.rect(-7, -L, 14, L * .26 - 6, '#3c2f28', r=5, width=3.2)
            g.ellipse(0, -L - 4, 11, 10, '#b7995c', width=3)
            if knuckle:
                g.curve([(8, -L * .75), (34, -L * .82), (30, -L * .95), (8, -L)], 7, INK)
                g.curve([(8, -L * .75), (34, -L * .82), (30, -L * .95), (8, -L)], 3.4, '#b7995c')
    sword(-46, -11, '#4c4f58', 470)
    with g.at(4, -110, rot=-2):         # gậy batoong
        g.rect(-7, -500, 14, 500, shade(WOOD, -.25), r=5, width=3.4)
        g.curve([(0, -492), (4, -530), (34, -536), (44, -506)], 18, INK)
        g.curve([(0, -492), (4, -530), (34, -536), (44, -506)], 11, shade(WOOD, -.25))
    with g.at(66, -110, rot=11):        # ô cụp
        g.path(smooth_path([(-8, 0), (-22, -190), (-14, -330), (0, -348), (14, -330), (24, -190), (10, 0)], True), '#33363f')
        g.line([(0, -346), (0, -440)], 9)
        g.curve([(0, -430), (2, -462), (-26, -466), (-30, -442)], 9, INK)
        g.curve([(-6, -330), (-8, -190), (-2, -20)], 2.6, '#565a66')
    sword(28, 4, '#6a5a48', 440)
    sword(-14, -5, '#3f4248', 400, False)
    for i in range(6):                  # thân ống ghép thanh
        plank(g, -108 + i * 36, -214, 37, 206, shade(WOOD, (-.12, .05, -.03, .1, -.08, .02)[i]), f'o{i}')
    for y in (-192, -52):
        g.path(smooth_path([(-114, y), (0, y + 8), (114, y), (114, y + 20), (0, y + 28), (-114, y + 20)], True), IRON, width=3.4)
    g.path(smooth_path([(-112, -214), (0, -228), (112, -214), (0, -204)], True), '#2b211a', width=4, shade_k=0)
    for x, rot, c in ((-46, -11, '#4c4f58'), (28, 4, '#6a5a48')):
        with g.at(x, -120, rot=rot):
            g.rect(-7, -104, 14, 14, c, r=1, outline=False, shade_k=0)
    tag(g, 60, -160, 1.5, 7)


# ---- [bóng xa]
def ridge(g, x0, x1, tops, c, base=12.):
    g.path(smooth_path([(x0, base), *tops, (x1, base)], False), c, outline=False, shade_k=0)
    g.rect(x0, base - 2, x1 - x0, 3, c, outline=False, shade_k=0)


@asset('HC-WPN-015', 'Bóng xa: đoàn xe ngựa phủ bạt trên sống đồi', era='WW1', basis=BASIS + 'xe ngựa tiếp tế mui bạt, đầu thế kỷ XX', tags=('bong_xa',), look='ww1_ben_cang', w=1500, h=250)
def wagon_ridge(g):
    def top(x):
        return -58 - 34 * math.sin((x + 760) / 1500 * math.pi) - 12 * math.sin(x * .011)
    ridge(g, -750, 750, [(x, top(x)) for x in range(-660, 661, 60)], FAR)
    for i, x in enumerate((-520, -238, 62, 372)):
        slope = math.degrees(math.atan2(top(x + 60) - top(x - 60), 120))
        with g.at(x, top(x) + 4, rot=slope, scale=.86 + .05 * (i % 2)):
            g.path(smooth_path([(-62, -34), (-66, -92), (-40, -116), (0, -120), (38, -114), (58, -90), (58, -34)], True), FAR3, outline=False, shade_k=0)
            for q in (-30, 0, 30):
                g.curve([(q - 2, -114), (q - 5, -76), (q, -38)], 3, FAR2, .55)
            g.rect(-68, -40, 134, 14, FAR2, outline=False, shade_k=0)
            for q in (-42, 40):
                g.c.drawCircle(q, -20, 20, g.stroke_paint(FAR2, 5))
                for a in range(4):
                    p = turn(19, 0, a * 45)
                    g.line([(q - p[0], -20 - p[1]), (q + p[0], -20 + p[1])], 2.4, FAR2)
            g.line([(62, -34), (140, -44)], 4, FAR2)
            horse(g, 124, 2, .84, FAR2, (4, -5, 6, -3)[i])
    with g.at(618, top(618) + 3):         # người dắt đầu đoàn, một mình
        g.line([(0, 0), (4, -34), (4, -54)], 7, FAR2)
        g.line([(10, 0), (4, -30)], 6, FAR2)
        g.c.drawCircle(5, -66, 9, g.paint(FAR2))


@asset('HC-WPN-016', 'Bóng xa: dãy nòng pháo phủ bạt dưới hàng cây trụi', era='WW1', basis=BASIS + 'pháo phủ bạt xếp hàng, nói chung, 1914–1918', tags=('bong_xa',), look='ww1_ben_cang', w=1360, h=440)
def covered_row(g):
    for i, (x, h) in enumerate(((-590, 330), (-330, 420), (-60, 350), (230, 400), (520, 370))):
        bare_tree(g, x, 0, h, FAR3, f'{i}', 18)
    ridge(g, -680, 680, [(-600, -16), (-300, -26), (0, -20), (300, -28), (600, -14)], FAR)
    for i, x in enumerate((-480, -190, 100, 390)):
        with g.at(x, -14):
            g.c.drawCircle(4, -34, 34, g.stroke_paint(FAR2, 7))
            for a in range(4):
                p = turn(32, 0, a * 45 + 12)
                g.line([(4 - p[0], -34 - p[1]), (4 + p[0], -34 + p[1])], 3, FAR2)
            g.line([(-20, -40), (-108, -4)], 9, FAR2)
            g.path(smooth_path([(-60, -44), (-30, -88), (10, -100), (44, -92), (128, -128 - 4 * (i % 2)), (142, -116), (138, -100), (60, -62), (30, -44)], True), FAR2, outline=False, shade_k=0)
            g.curve([(-6, -96), (6, -72), (0, -50)], 3, FAR3, .7)
            g.curve([(40, -90), (50, -76), (46, -58)], 3, FAR3, .7)


@asset('HC-WPN-017', 'Bóng xa: khí cầu quan sát neo dây', era='WW1', basis=BASIS + 'khí cầu quan sát neo dây, dáng chung, đầu thế kỷ XX', tags=('bong_xa',), look='ww1_ben_cang', w=640, h=900)
def balloon(g):
    sway = 8 * math.sin(g.t * .5)
    with g.at(-30 + sway, -690, rot=-9):
        g.path(smooth_path([(-250, -20), (-200, -92), (-60, -130), (110, -116), (220, -50), (250, 16), (180, 74), (20, 92), (-140, 74), (-230, 34)], True), FAR3, outline=False, shade_k=0)
        for a in ((-210, 30, -296, 66, -262, 0), (-206, -56, -300, -84, -262, -14), (-180, 40, -230, 120, -120, 74)):       # ba túi lái ở đuôi
            g.path(smooth_path([(a[0], a[1]), (a[2], a[3]), (a[4], a[5])], True), FAR, outline=False, shade_k=0)
        for q in (-130, -30, 80, 170):
            g.curve([(q - 10, -118 + abs(q) * .12), (q + 16, -20), (q - 4, 78 - abs(q) * .12)], 3, FAR, .8)
        lines = ((-140, 74), (-50, 90), (60, 88), (150, 78))
        for x, y in lines:
            g.line([(x, y), (10, 210)], 2.6, FAR2)
    bx, by = -30 + sway + 42, -484
    g.path(line_path([(bx - 24, by), (bx + 24, by), (bx + 19, by + 34), (bx - 19, by + 34)]), FAR2, outline=False, shade_k=0)
    g.c.drawCircle(bx - 6, by - 10, 8, g.paint(FAR2))
    g.curve([(bx, by + 34), (bx + 60, -240), (150, -52)], 3, FAR2)
    ridge(g, -300, 300, [(-220, -22), (-60, -34), (110, -26), (230, -20)], FAR)
    with g.at(150, -22):                # xe tời đứng dưới đất
        g.rect(-44, -36, 88, 22, FAR2, outline=False, shade_k=0)
        g.rect(18, -58, 28, 26, FAR2, outline=False, shade_k=0)
        for q in (-26, 28):
            g.c.drawCircle(q, -9, 11, g.paint(FAR2))


@asset('HC-WPN-018', 'Bóng xa: chòi canh gỗ và hàng cọc dây', era='WW1', basis=BASIS + 'chòi canh gỗ dã chiến, nói chung', tags=('bong_xa',), look='ww1_ben_cang', w=1180, h=600)
def watchtower(g):
    ridge(g, -590, 590, [(-480, -18), (-220, -34), (60, -28), (330, -40), (520, -16)], FAR)
    x = -250
    for a, b in ((-74, -46), (74, 46)):
        g.line([(x + a, -24), (x + b, -420)], 12, FAR2)
    for i in range(3):
        y0, y1 = -40 - i * 125, -40 - (i + 1) * 125
        k0, k1 = 72 - i * 9, 72 - (i + 1) * 9
        g.line([(x - k0, y0), (x + k1, y1)], 6, FAR2)
        g.line([(x + k0, y0), (x - k1, y1)], 6, FAR2)
        g.line([(x - k1, y1), (x + k1, y1)], 6, FAR2)
    g.rect(x - 72, -424, 144, 14, FAR2, outline=False, shade_k=0)
    g.rect(x - 60, -478, 120, 58, FAR2, outline=False, shade_k=0)
    for q in (-54, 54):
        g.line([(x + q, -470), (x + q, -540)], 8, FAR2)
    g.poly([(x - 92, -532), (x - 6, -588), (x + 92, -532)], FAR2, outline=False, shade_k=0)
    g.c.drawCircle(x + 12, -496, 13, g.paint(FAR2))         # một người gác
    g.line([(x + 74, -30), (x + 30, -424)], 4, FAR2)        # thang
    for i in range(8):
        px = -110 + i * 90
        y = -30 - 8 * math.sin(i * .9)
        g.line([(px, y + 10), (px + (5, -4, 7, -6, 3, -7, 5, -3)[i], y - 96)], 8, FAR2)
        if i < 7:
            for q in (-84, -52, -22):
                g.curve([(px, y + q), (px + 45, y + q + 14), (px + 90, y + q - 4)], 2.6, FAR2)


@asset('HC-WPN-019', 'Bóng xa: đoàn toa sàn phủ bạt, đầu máy nhả khói', era='WW1', basis=BASIS + 'tàu hơi nước chở hàng, nói chung, đầu thế kỷ XX', tags=('bong_xa',), look='ww1_ben_cang', w=1420, h=330)
def covered_train(g):
    g.rect(-700, -14, 1340, 26, FAR, outline=False, shade_k=0)
    for i in range(33):
        g.rect(-690 + i * 40, -20, 18, 8, FAR2, outline=False, shade_k=0)
    for i in range(4):
        x = -588 + i * 226
        g.rect(x - 98, -66, 196, 18, FAR2, outline=False, shade_k=0)
        for q in (-66, -36, 36, 66):
            g.c.drawCircle(x + q, -36, 16, g.paint(FAR2))
        g.line([(x + 98, -54), (x + 130, -54)], 5, FAR2)
        shapes = ([(-84, -62), (-78, -128), (-20, -156), (30, -140), (76, -166), (88, -62)], [(-86, -62), (-86, -118), (-40, -134), (0, -126), (40, -134), (86, -116), (86, -62)],
                  [(-82, -62), (-56, -150), (-14, -156), (16, -108), (90, -134), (92, -62)], [(-86, -62), (-70, -106), (-10, -168), (60, -112), (88, -62)])[i]
        with g.at(x, 0):
            g.path(smooth_path(shapes, True), FAR3, outline=False, shade_k=0)
            for q in (-40, 14, 56):
                g.curve([(q, -114), (q + 6, -88), (q, -66)], 3.4, FAR2, .7)
    x = 322                             # toa than và đầu máy
    g.poly([(x - 96, -56), (x - 100, -128), (x - 10, -128), (x - 6, -56)], FAR2, outline=False, shade_k=0)
    g.poly([(x + 6, -56), (x + 6, -172), (x + 84, -172), (x + 84, -56)], FAR2, outline=False, shade_k=0)
    g.rect(x - 2, -182, 96, 12, FAR2, outline=False, shade_k=0)
    g.rect(x + 26, -156, 36, 30, FAR3, outline=False, shade_k=0)
    g.rect(x + 80, -138, 160, 78, FAR2, outline=False, r=22, shade_k=0)
    g.poly([(x + 196, -134), (x + 190, -196), (x + 228, -196), (x + 222, -134)], FAR2, outline=False, shade_k=0)
    g.ellipse(x + 134, -140, 18, 16, FAR2, outline=False, shade_k=0)
    for q, r in ((-70, 16), (-30, 16), (40, 26), (102, 26), (164, 26), (216, 15)):
        g.c.drawCircle(x + q, -14 - r, r, g.paint(FAR2))
    g.poly([(x + 236, -60), (x + 268, -16), (x + 226, -16)], FAR2, outline=False, shade_k=0)
    for i in range(9):                  # khói dạt về cuối đoàn
        s = (i + (g.t * .55) % 1.) / 9
        r = 16 + 52 * s ** .8
        g.ellipse(x + 206 - 600 * s ** 1.15, -210 - 66 * s ** .7 + 6 * math.sin(i * 2.1), r * 1.25, r * .72, mix(FAR3, '#c9ccd2', .6), outline=False, shade_k=0, alpha=.7 * (1 - s) ** .7 * min(1., s * 12 + .3))


# ---- [bỏ lại sau biến cố]
@asset('HC-WPN-020', 'Mũ sắt úp ngửa, cỏ và hoa mọc trong lòng', era='WW1', basis=BASIS + 'mũ sắt bộ binh, dáng chung, 1915–1918', tags=('bo_lai',), w=300, h=250)
def helmet_garden(g):
    soil(g, -140, 146, 18, key='020')
    tuft(g, -6, -58, 11, 96, key='h1', spread=54, c='#7d8a42')
    for x, h, le, s in ((-26, 118, -22, 15), (12, 150, 14, 17), (36, 92, 30, 13)):
        poppy(g, x, -56, h, le, size=s)
    with g.at(0, -10, rot=-9):
        rust = '#7b6a52'
        g.path(smooth_path([(-74, -54), (-60, -26), (-30, -4), (4, 1), (36, -6), (62, -28), (74, -54), (0, -48)], True), rust)
        g.path(smooth_path([(-104, -60), (-60, -52), (0, -48), (60, -52), (104, -60), (62, -42), (0, -38), (-62, -42)], True), shade(rust, .12))
        g.path(smooth_path([(20, -20), (40, -26), (46, -16), (26, -10)], True), '#a4583a', outline=False, shade_k=0, alpha=.7)
        g.path(smooth_path([(-44, -28), (-30, -34), (-22, -24), (-36, -18)], True), '#a4583a', outline=False, shade_k=0, alpha=.6)
        g.curve([(58, -50), (88, -22), (96, 6)], 6, INK)
        g.curve([(58, -50), (88, -22), (96, 6)], 3, LEATHER)
    tuft(g, -108, 2, 7, 46, key='h2', spread=26)
    tuft(g, 116, 2, 6, 36, key='h3', spread=22)


@asset('HC-WPN-021', 'Khẩu súng cắm xuống đất, mũ đội trên báng, đôi giày xếp ngay ngắn', era='WW1', basis=BASIS + 'mộ tạm ngoài đồng, nói chung, 1914–1918', tags=('bo_lai',), w=300, h=400)
def field_marker(g):
    soil(g, -140, 140, 30, key='021')
    with g.at(0, -14, rot=183):         # báng lên trời, nòng xuống đất
        longgun(g, 0, 318, 330, c=shade(WOOD, -.12), strap=False)
    helmet(g, 16, -322, 1.05, rot=5, c='#666a55')
    g.curve([(-28, -322), (-38, -286), (-22, -262)], 6, INK)
    g.curve([(-28, -322), (-38, -286), (-22, -262)], 3, LEATHER)
    with g.at(-6, -196, rot=-4):        # khăn tay buộc ngang
        cloth(g, [(-16, -10), (18, -12), (20, 8), (48, 34), (40, 52), (10, 14), (-8, 40), (-22, 34), (-18, 8)], '#d9d0bb', [[(8, 0), (26, 22), (38, 38)]], width=3)
    boot(g, 62, -4, .82, face=1)
    boot(g, 92, 2, .82, c='#544033', face=1)
    tuft(g, -72, 0, 8, 56, key='m')
    poppy(g, -46, -4, 74, -10, size=11)


@asset('HC-WPN-022', 'Đôi giày há mõm cạnh hòm trống, lá thư ướt', era='WW1', basis=BASIS + 'giày bộ binh đinh, hòm gỗ, thư nhà, nói chung', tags=('bo_lai',), w=720, h=300)
def empty_box(g):
    g.path(smooth_path([(-280, 8), (-180, -8), (60, -10), (300, -4), (345, 8), (150, 18), (-140, 18)], True), '#5b6a75', outline=False, shade_k=0, alpha=.45)       # vũng nước
    beam(g, -346, 2, -284, -196, 20, shade(WOOD, .1), 'nắp')
    with g.at(-196, 0):                # hòm lật nghiêng, lòng tối và trống
        plank(g, -76, -206, 24, 206, shade(WOOD, -.2), 'thành')
        g.rect(-60, -194, 220, 182, '#2a1f19', shade_k=0)
        for i in range(3):
            g.line([(-52, -150 + i * 46), (152, -150 + i * 46)], 2.4, '#4a382c')
        plank(g, -80, -212, 256, 24, WOOD, 'trên')
        plank(g, -80, -20, 256, 24, shade(WOOD, -.1), 'dưới')
        plank(g, 158, -208, 24, 208, shade(WOOD, .06), 'bên')
        straw(g, -40, 60, -20, 10, 22, 'e', .8)
    boot(g, 96, 2, 1.22, gape=22, rot=-3)
    with g.at(306, 4, rot=-86):
        boot(g, 32, 0, 1.12, c='#54402f', gape=0)
    with g.at(-6, 14, rot=-7):          # thư nhòe
        g.poly([(-46, -4), (40, -13), (52, 8), (-36, 17)], '#e6dcc2', width=3, shade_k=0)
        for i in range(3):
            g.line([(-30 + i * 2, 1 + i * 5), (30 - i * 9, -5 + i * 5)], 2, '#56607e', .75)
        g.c.drawOval(skia.Rect.MakeXYWH(6, -7, 30, 13), g.paint('#7c88a4', .55, 2))


@asset('HC-WPN-023', 'Cửa hầm sập, ba lô, cà mèn và chiếc tẩu gãy', era='WW1', basis=BASIS + 'hầm trú ẩn chống gỗ, nói chung, 1914–1918', tags=('bo_lai',), w=1080, h=460)
def collapsed(g):
    dirt = shade(EARTH, -.12)
    g.path(smooth_path([(-520, 6), (-470, -110), (-360, -236), (-190, -330), (-20, -352), (160, -300), (300, -186), (420, -76), (520, 6)], True), dirt)
    rnd = random.Random('sập')
    for _ in range(26):
        x = rnd.uniform(-430, 430)
        y = -rnd.uniform(.08, .82) * 330 * math.cos(x / 520 * 1.45)
        g.ellipse(x, y, rnd.uniform(10, 30), rnd.uniform(7, 17), shade(dirt, rnd.choice((-.35, .2, .3))), width=2.6, shade_k=0, rot=rnd.uniform(-30, 30))
    g.path(smooth_path([(-150, 4), (-138, -120), (-60, -196), (40, -172), (112, -80), (126, 4)], True), '#1f1814')      # miệng hầm còn một góc tối
    beam(g, -176, 0, -150, -250, 38, WOOD2, 'c1')
    beam(g, -252, -258, 196, -110, 42, WOOD, 'đà gãy')
    beam(g, 150, 2, 124, -122, 38, shade(WOOD2, -.1), 'c2')
    g.poly([(186, -138), (222, -128), (208, -112), (232, -98), (196, -86)], WOOD, width=3)
    beam(g, -40, 0, 250, -214, 30, shade(WOOD2, .08), 'chéo')
    beam(g, -380, -40, -230, -330, 26, WOOD2, 'thò')
    for x, y, r in ((270, 0, -4), (400, 2, 6), (330, -64, 3)):
        bag(g, x, y, 170, 68, key='s', rot=r)
    with g.at(-300, 6):                 # ba lô
        cloth(g, [(-70, 0), (-80, -74), (-54, -120), (6, -128), (62, -112), (74, -60), (66, 0)], CANVAS)
        g.path(smooth_path([(-82, -86), (-50, -130), (10, -138), (68, -116), (76, -74), (10, -58), (-60, -62)], True), shade(CANVAS, .08))
        g.curve([(-60, -40), (-110, -14), (-128, 6)], 11, INK)
        g.curve([(-60, -40), (-110, -14), (-128, 6)], 6.5, LEATHER)
        g.rect(-8, -88, 16, 40, LEATHER, r=3, width=3)
    with g.at(6, 8):                    # cà mèn lăn, tẩu gãy đôi
        g.ellipse(0, -26, 30, 28, '#a9aaa2')
        g.ellipse(7, -26, 19, 19, '#33302e', width=3, shade_k=0)
        g.curve([(-26, -40), (-50, -62), (-14, -66), (14, -52)], 4)
    with g.at(92, 10, scale=1.25):
        g.path(smooth_path([(-12, -26), (10, -26), (8, -4), (-6, 0), (-14, -8)], True), '#6b3f26', width=3)
        g.line([(8, -6), (26, -3)], 6, INK)
        g.line([(38, -1), (60, -8)], 6, INK)
        g.line([(39, -1), (59, -7.6)], 2.6, '#8c5a38')


@asset('HC-WPN-024', 'Khẩu pháo gỉ giữa ruộng, tổ chim ở miệng nòng', era='WW1', basis=BASIS + 'pháo dã chiến bỏ hoang, dáng chung', tags=('bo_lai',), w=960, h=440)
def nest(g):
    rust, dark = '#8d5f44', '#6e4a38'
    soil(g, -440, 440, 26, key='024')
    beam(g, -40, -128, -420, -10, 34, dark, 'càng')
    wheel(g, 44, -118, 132, '#5d4a3a', 10, rot=20, lost=(3,))
    with g.at(10, -170, rot=-17):       # ống trơn, chỉ là khối
        g.path(smooth_path([(-120, -34), (-60, -44), (90, -34), (250, -25), (356, -23), (360, 19), (250, 21), (90, 30), (-60, 40), (-122, 30)], True), rust)
        for q in (-40, 110, 330):
            g.rect(q, -40 + abs(q) * .035, 17, 80 - abs(q) * .07, shade(rust, -.18), r=3, width=3)
        for x, y, r in ((40, -8, 15), (170, 4, 19), (250, -10, 11), (-80, 6, 13)):
            g.c.drawOval(skia.Rect.MakeXYWH(x, y, r * 2, r), g.paint('#b9764a', .7))
        g.ellipse(360, -2, 11, 21, '#2c201b', shade_k=0)
    # tổ rơm và chim
    with g.at(360, -282):
        for i in range(3):
            straw(g, -34, 40, 8 - i * 7, 15, 25, f'tổ{i}', 1.1)
        g.path(smooth_path([(-42, -14), (0, -4), (44, -16), (32, 16), (0, 24), (-30, 16)], True), shade(STRAW, -.35), width=3)
        straw(g, -30, 32, 4, 14, 18, 'tổ x', 1.2)
        for q in (-14, 12):             # hai chim non há mỏ
            g.ellipse(q, -20, 10, 10, '#8a6d52', width=2.6)
            g.poly([(q - 6, -28), (q, -42 - 3 * math.sin(g.t * 6 + q)), (q + 6, -28)], '#e3a23c', width=2.4, shade_k=0)
        with g.at(56, -44, rot=8):      # chim mẹ
            g.path(smooth_path([(-22, 6), (-14, -14), (10, -18), (30, -4), (58, 6), (28, 14), (0, 18)], True), '#4d5a70', width=3)
            g.ellipse(-20, -14, 13, 12, '#4d5a70', width=3)
            g.path(smooth_path([(-14, -4), (2, -2), (6, 12), (-10, 12)], True), '#c4663f', outline=False, shade_k=0)
            g.poly([(-32, -16), (-46, -11), (-31, -8)], '#e3a23c', width=2.2, shade_k=0)
            g.c.drawCircle(-23, -16, 2.6, g.paint(INK))
    wheel(g, -4, -128, 142, '#66503d', 10, rot=8, lost=(6,))
    for x, n, h, k in ((-330, 9, 92, 'a'), (-210, 9, 120, 'b'), (-96, 9, 84, 'c'), (92, 10, 104, 'd'), (190, 9, 70, 'e'), (330, 9, 88, 'f')):
        tuft(g, x, 4, n, h, key=k, spread=42, c='#8b8a42')
    for x, h, le in ((-270, 138, -12), (-150, 118, 16), (150, 132, 12), (262, 104, -10)):
        poppy(g, x, 2, h, le, size=13)
