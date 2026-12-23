"""Bút phụ dùng chung cho gói đạo cụ Thế chiến II (batch_02) và Trung cổ (batch_04).

Mọi thứ là khối gỗ, bìa, vải của đoàn kịch: chỉ dáng ngoài, không cơ cấu. Gốc (0, 0) là điểm chạm sàn, y âm đi lên, người đứng cao 330.
Ngẫu nhiên lấy theo khóa chữ; chuyển động (nếu có) chỉ theo g.t.
"""
import math
import random

import skia

from ...core.draw import INK, line_path, mix, shade, smooth_path

__all__ = ['math', 'random', 'skia', 'INK', 'line_path', 'mix', 'shade', 'smooth_path', 'TAU', 'turn', 'rect_', 'shadow', 'plank', 'beam', 'rope', 'cord', 'tuft', 'leaf', 'bloom', 'soil', 'snow', 'cloth', 'sheet',
           'flat', 'ridge', 'bag', 'helmet', 'bird', 'bucket', 'crate', 'tag', 'spoked', 'reed', 'smoke', 'man']
TAU = math.tau


def turn(x, y, deg):
    r = math.radians(deg)
    return x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)


def rect_(x, y, w, h):
    return skia.Rect.MakeXYWH(x, y, w, h)


# ---------------------------------------------------------------- nền đất
def shadow(g, x0, x1, y=3., h=None, k=.32):
    """Bóng tiếp đất mềm dưới chân vật."""
    h = h or min(34., max(12., (x1 - x0) * .05))
    g.c.drawOval(rect_(x0, y - h * .5, x1 - x0, h), g.paint('#160f18', k, h * .22))


def soil(g, x0, x1, h=14., c='#6e5a44', key='', y=0., crumbs=True):
    """Dải đất gồ thấp, kèm bóng mềm mép ngoài."""
    shadow(g, x0 - 8, x1 + 8, y + 5, 20, .24)
    rnd = random.Random(f'đất{key}')
    n = max(4, int((x1 - x0) / 60))
    top = [(x0 + (x1 - x0) * i / n, y - h * math.sin(math.pi * i / n) ** .6 * rnd.uniform(.65, 1.1)) for i in range(n + 1)]
    g.path(smooth_path([*top, (x1 - 20, y + 5), ((x0 + x1) / 2, y + 8), (x0 + 20, y + 5)], True), c, outline=False, shade_k=.12)
    for _ in range(n if crumbs else 0):
        px = rnd.uniform(x0 + 30, x1 - 30)
        g.c.drawOval(rect_(px, y - rnd.uniform(0, h * .5), rnd.uniform(5, 13), rnd.uniform(3, 6)), g.paint(shade(c, rnd.choice((-.4, .3))), .7))


def snow(g, x0, x1, h=26., key='', y=0., c='#e4ebf1'):
    shadow(g, x0 - 6, x1 + 6, y + 6, 20, .22)
    rnd = random.Random(f'tuyết{key}')
    n = max(4, int((x1 - x0) / 90))
    top = [(x0 + (x1 - x0) * i / n, y - h * math.sin(math.pi * i / n) ** .7 * rnd.uniform(.6, 1.1)) for i in range(n + 1)]
    g.path(smooth_path([*top, (x1 - 24, y + 6), ((x0 + x1) / 2, y + 9), (x0 + 24, y + 6)], True), c, outline='#8b9aad', shade_k=.10, width=2.6)


def tuft(g, x, y, n=9, h=60., c='#76803f', key='', spread=30., w=4.5, lean=0.):
    """Bụi cỏ lá thuôn cong."""
    rnd = random.Random(f'cỏ{key}{x}')
    for s, k, m in sorted(((rnd.uniform(-1, 1), rnd.uniform(.5, 1.), rnd.random()) for _ in range(n)), key=lambda q: -q[1]):
        x0, tip = x + s * spread * .5, (x + s * spread * 1.25 + lean * k * h, y - h * k)
        mid = (x0 + (tip[0] - x0) * .3, y - h * k * .62)
        g.path(smooth_path([(x0 - w / 2, y + 1), (mid[0] - w * .45, mid[1]), tip, (mid[0] + w * .45, mid[1]), (x0 + w / 2, y + 1)], True), mix(c, '#b9ab5c', m * .55), shade_k=0, width=2.2)


def leaf(g, x, y, a, s=1., c='#6f8a4a', wide=1.):
    with g.at(x, y, rot=a, scale=s):
        g.path(smooth_path([(0, 0), (-9 * wide, -10), (-6 * wide, -24), (0, -34), (6 * wide, -24), (9 * wide, -10)], True), c, width=2.4, shade_k=0)
        g.line([(0, -2), (0, -25)], 1.4, shade(c, -.4))


def bloom(g, x, y, h, lean=0., c='#e8e2cf', size=9., mid='#d9a43a', stem='#5b6a37', n=5):
    """Hoa đồng nội cánh tròn có cuống."""
    top = (x + lean, y - h)
    if h:
        g.curve([(x, y), (x + lean * .3, y - h * .55), top], 3.2, stem)
    for i in range(n):
        px, py = turn(0, -size * .62, 360 * i / n + 12)
        g.ellipse(top[0] + px, top[1] + py, size * .46, size * .46, c, width=2., shade_k=0)
    g.c.drawCircle(*top, size * .34, g.paint(mid))


def reed(g, x, y, h, lean=0., head=True, c='#7d7a43'):
    tip = (x + lean, y - h)
    g.curve([(x, y), (x + lean * .3, y - h * .55), tip], 6, INK)
    g.curve([(x, y), (x + lean * .3, y - h * .55), tip], 3, c)
    if head:
        with g.at(tip[0], tip[1], rot=lean * .35):
            g.rect(-5.5, -30, 11, 36, '#6a4426', r=5, width=2.6)


# ---------------------------------------------------------------- gỗ, dây, vải
def plank(g, x, y, w, h, c, key='', nails=0, r=3., **k):
    """Tấm ván: thớ chạy theo cạnh dài, đinh ở hai đầu."""
    rnd = random.Random(f'ván{key}{x}{y}')
    g.rect(x, y, w, h, c, r=r, **k)
    along = w >= h
    for _ in range(2 + int(max(w, h) // 170)):
        q, a, b = rnd.uniform(.2, .8), rnd.uniform(.03, .4), rnd.uniform(.55, .97)
        g.line([(x + w * a, y + h * q), (x + w * b, y + h * q)] if along else [(x + w * q, y + h * a), (x + w * q, y + h * b)], 1.8, shade(c, -.38), .55)
    for i in range(nails):
        for e in (0, 1):
            px, py = (x + (7 if not e else w - 7), y + h * (i + 1) / (nails + 1)) if along else (x + w * (i + 1) / (nails + 1), y + (7 if not e else h - 7))
            g.c.drawCircle(px, py, 2.4, g.paint(INK, .8))


def beam(g, x0, y0, x1, y1, w, c, key='', nails=0):
    with g.at(x0, y0, rot=math.degrees(math.atan2(y1 - y0, x1 - x0))):
        plank(g, 0, -w / 2, math.dist((x0, y0), (x1, y1)), w, c, key, nails)


def rope(g, pts, w=6., c='#b79a63'):
    """Thừng bện có vân xoắn."""
    g.curve(pts, w + 4, INK)
    g.curve(pts, w, c)
    m = skia.PathMeasure(smooth_path(pts), False)
    n = max(2, int(m.getLength() / (w * 1.8)))
    for i in range(n):
        p, tan = m.getPosTan(m.getLength() * (i + .5) / n)
        nx, ny = -tan.y() * w * .42, tan.x() * w * .42
        g.line([(p.x() + nx, p.y() + ny), (p.x() - nx + tan.x() * w * .5, p.y() - ny + tan.y() * w * .5)], 1.6, shade(c, -.55), .8)


def cord(g, pts, w=4., c='#6a4630'):
    """Dây trơn: quai da, dây phơi."""
    g.curve(pts, w + 3.4, INK)
    g.curve(pts, w, c)


def cloth(g, pts, c, folds=(), width=None, smooth=True):
    g.path(smooth_path(pts, True) if smooth else line_path(pts), c, width=width)
    for f in folds:
        g.curve(f, 3, shade(c, -.42), .7)
        g.curve([(x + 5, y) for x, y in f], 2.4, shade(c, .28), .45)


def sheet(g, x, y, w, h, c='#efeadd', key='', amp=9., rate=1.1, pegs=2, folds=3, a=1.):
    """Tấm vải kẹp trên dây, gấu phất nhẹ theo gió. (x, y) là góc trên trái."""
    ph = random.Random(f'ga{key}').uniform(0, 6)
    s = lambda q: math.sin(g.t * rate + ph + q)
    top = [(x + w * i / 4, y + 5 * math.sin(math.pi * i / 4)) for i in range(5)]
    bot = [(x + w * i / 4 + amp * s(i * .9), y + h + amp * .5 * s(i * 1.7 + 1)) for i in range(4, -1, -1)]
    p = skia.Path()
    p.moveTo(*top[0])
    for q in top[1:]:
        p.lineTo(*q)
    r = [(x + w + amp * .5 * s(3), y + h * .5)]
    p.quadTo(*r[0], *bot[0])
    for i in range(1, 5):
        m = ((bot[i - 1][0] + bot[i][0]) / 2, (bot[i - 1][1] + bot[i][1]) / 2 + (7 if i % 2 else -5))
        p.quadTo(*m, *bot[i])
    p.quadTo(x + amp * .5 * s(2), y + h * .5, *top[0])
    p.close()
    g.path(p, c, alpha=a)
    for i in range(folds):
        q = (i + 1) / (folds + 1)
        g.curve([(x + w * q, y + 14), (x + w * q + amp * .4 * s(q * 3), y + h * .5), (x + w * q + amp * .8 * s(q * 3.6), y + h * .9)], 2.6, shade(c, -.28), .6)
    for i in range(pegs):
        q = x + w * (i + .5) / pegs if pegs > 2 else x + 10 + (w - 20) * i
        g.rect(q - 4, y - 9, 8, 21, '#c49a62', r=2, width=2.4, shade_k=0)


def flat(g, pts, c, smooth=True, a=1.):
    """Mảng nền không viền mực."""
    g.path(smooth_path(pts, True) if smooth else line_path(pts), c, outline=False, shade_k=0, alpha=a)


def ridge(g, x0, x1, tops, c, base=12.):
    g.path(smooth_path([(x0, base), *tops, (x1, base)], False), c, outline=False, shade_k=0)


# ---------------------------------------------------------------- vật lặp lại
def bag(g, x, y, w=150., h=58., c='#a2946f', key='', rot=0.):
    """Bao cát: bụng phồng, góc túm, chỉ khâu."""
    rnd = random.Random(f'bao{key}{x:.0f}{y:.0f}')
    c = shade(c, rnd.uniform(-.16, .14))
    j = [rnd.uniform(-.04, .04) for _ in range(6)]
    with g.at(x, y, rot=rot + rnd.uniform(-1.6, 1.6)):
        g.path(smooth_path([(-w * .50, -h * (.30 + j[0])), (-w * .44, -h * .82), (-w * .2, -h * (.99 + j[1])), (w * .18, -h * (1. + j[2])), (w * .43, -h * .84),
                            (w * .50, -h * (.34 + j[3])), (w * .42, -h * .05), (0, h * .02), (-w * .42, -h * .05)], True), c)
        g.curve([(-w * .40, -h * .50), (-w * .1, -h * (.42 + j[4])), (w * .16, -h * (.46 + j[5]))], 2, shade(c, -.4), .6)
        g.curve([(w * .30, -h * .74), (w * .385, -h * .5), (w * .36, -h * .2)], 2.4, shade(c, -.5), .8)
        for q in (.70, .52, .34):
            g.line([(w * .345, -h * q), (w * .415, -h * (q - .03))], 2, shade(c, -.55), .8)


def helmet(g, x, y, s=1., c='#667058', rot=0., kind=0, flip=False):
    """Mũ sắt dáng chung: 0 vành rộng chỏm thấp, 1 chỏm sâu vành ngắn, 2 sụp gáy. flip: lật ngửa."""
    with g.at(x, y, rot=rot + (180 if flip else 0), scale=s):
        if kind == 0:
            g.path(smooth_path([(-42, -2), (-39, -24), (-22, -44), (3, -49), (27, -42), (40, -22), (43, -2), (0, 4)], True), c)
            g.path(smooth_path([(-66, 3), (-40, -8), (0, -11), (42, -8), (67, 3), (42, 7), (0, 6), (-42, 7)], True), shade(c, .08))
        elif kind == 1:
            g.path(smooth_path([(-47, 2), (-50, -26), (-34, -54), (2, -66), (36, -54), (50, -26), (48, 2), (0, 6)], True), c)
            g.path(smooth_path([(-54, 6), (-48, -4), (0, 1), (50, -4), (60, 6), (46, 9), (0, 9), (-46, 11)], True), shade(c, .07), width=3.4)
        else:
            g.path(smooth_path([(-54, 12), (-50, -20), (-36, -48), (-4, -60), (28, -52), (43, -28), (45, -9), (60, -2), (44, 3), (34, -2), (24, 13), (-12, 15), (-46, 19)], True), c)
            g.curve([(-48, -5), (-18, -3), (14, -6), (42, -10)], 2.4, shade(c, -.4), .7)
        g.curve([(-26, -34), (-10, -44), (8, -46)], 3.5, shade(c, .45), .55)


def bird(g, x, y, s=1., c='#6b5a48', belly='#d8c6a4', face=1, rot=0.):
    """Chim sẻ đậu: (x, y) là chân."""
    with g.at(x, y, rot=rot, scale=s):
        g.c.scale(face, 1)
        g.line([(-3, -6), (-4, 0)], 2.4, INK)
        g.line([(3, -6), (3, 0)], 2.4, INK)
        g.path(smooth_path([(-34, -4), (-18, -12), (-8, -22), (8, -22), (14, -12), (6, -4), (-8, -3)], True), c, width=2.8)
        g.ellipse(11, -24, 9.5, 9, c, width=2.8)
        g.path(smooth_path([(2, -16), (14, -14), (6, -5), (-6, -5)], True), belly, outline=False, shade_k=0)
        g.poly([(19, -27), (29, -23), (18, -20)], '#c98f3a', width=2, shade_k=0)
        g.c.drawCircle(13, -26, 1.9, g.paint(INK))
        g.curve([(-20, -10), (-8, -15), (2, -13)], 2.2, shade(c, -.45))


def bucket(g, x, y, w=60., h=58., c='#a8392d', key='', fill=None, handle=True, rot=0.):
    """Xô miệng loe; (x, y) giữa đáy."""
    with g.at(x, y, rot=rot):
        if handle:
            g.curve([(-w * .5, -h), (-w * .42, -h * 1.5), (0, -h * 1.72), (w * .42, -h * 1.5), (w * .5, -h)], 6, INK)
            g.curve([(-w * .5, -h), (-w * .42, -h * 1.5), (0, -h * 1.72), (w * .42, -h * 1.5), (w * .5, -h)], 2.8, '#9aa0a6')
        g.poly([(-w * .5, -h), (w * .5, -h), (w * .38, 0), (-w * .38, 0)], c)
        g.ellipse(0, -h, w * .5, w * .11, shade(c, -.55), width=3, shade_k=0)
        if fill:
            g.path(smooth_path([(-w * .44, -h), (-w * .2, -h - w * .16), (w * .16, -h - w * .19), (w * .44, -h), (0, -h + w * .08)], True), fill, width=2.4, shade_k=0)
        for q in (.24, .8):
            g.line([(-w * (.5 - .12 * q), -h * (1 - q)), (w * (.5 - .12 * q), -h * (1 - q))], 2.2, shade(c, -.4), .8)


def crate(g, x, y, w, h, c='#8a6844', key='', slats=3, lid=True):
    """Hòm gỗ thưa nan, nẹp hai đầu. x, y: góc dưới trái."""
    for i in range(slats):
        plank(g, x, y - h + h * i / slats, w, h / slats, shade(c, (-.08, .05, -.02, .08)[i % 4]), f'{key}{i}')
    e = min(24., w * .13)
    for q in (x + 3, x + w - e - 3):
        plank(g, q, y - h - 2, e, h + 4, shade(c, -.14), f'{key}n{q:.0f}', nails=1)
    if lid:
        plank(g, x - 6, y - h - 13, w + 12, 15, shade(c, .10), f'{key}l')


def tag(g, x, y, s=1., rot=6.):
    """Nhãn giấy buộc dây, chữ chỉ là vệt mực."""
    with g.at(x, y, rot=rot, scale=s):
        g.curve([(0, -16), (3, -8), (0, 0)], 2, INK)
        g.poly([(-9, 5), (0, -2), (9, 5), (9, 30), (-9, 30)], '#e9dfc4', width=2.4, shade_k=0)
        for i, w in enumerate((11, 8, 10)):
            g.line([(-6, 11 + i * 6), (-6 + w, 11 + i * 6)], 1.4, '#5a4c40', .8)


def spoked(g, x, y, r, c='#6b4e34', n=8, rim=.15, rot=0., tyre=None):
    """Bánh nan hoa trơn."""
    with g.at(x, y, rot=rot):
        for i in range(n):
            with g.at(0, 0, rot=360 * i / n):
                g.poly([(-r * .045, 0), (-r * .035, -r * .92), (r * .035, -r * .92), (r * .045, 0)], c, width=2.8)
        ring = skia.Path()
        ring.addOval(skia.Rect.MakeLTRB(-r, -r, r, r))
        k = r * (1 - rim)
        ring.addOval(skia.Rect.MakeLTRB(-k, -k, k, k))
        ring.setFillType(skia.PathFillType.kEvenOdd)
        g.path(ring, tyre or shade(c, -.12))
        g.ellipse(0, 0, r * .17, r * .17, shade(c, .15), width=3)


def smoke(g, x, y, n, dx, dy, r0, r1, c, a=.6, rate=.45):
    """Khói dạt dần, tắt ở cuối."""
    for i in range(n):
        s = (i + (g.t * rate) % 1.) / n
        r = r0 + (r1 - r0) * s ** .8
        g.ellipse(x + dx * s ** 1.1 + r * .3 * math.sin(i * 2.1), y + dy * s ** .8, r * 1.2, r * .75, c, outline=False, shade_k=0, alpha=a * (1 - s) ** .8 * min(1., s * 10 + .3))


def man(g, x, y, s=1., c='#3f4654', load=None, step=0.):
    """Bóng người rất nhỏ ở xa. load: 'ganh' đôi quang gánh, 'bao' bao trên vai, 'xe' đẩy tay."""
    with g.at(x, y, scale=s):
        g.line([(-7 - step, 0), (0, -30)], 6, c)
        g.line([(7 + step, 0), (0, -30)], 6, c)
        g.line([(0, -30), (1, -54)], 9, c)
        g.c.drawCircle(2, -67, 8.5, g.paint(c))
        if load == 'ganh':
            g.curve([(-44, -52), (0, -60), (44, -52)], 3.4, c)
            for q in (-44, 44):
                g.line([(q, -52), (q, -24)], 2, c)
                g.ellipse(q, -17, 13, 9, c, outline=False, shade_k=0)
        elif load == 'bao':
            g.ellipse(-9, -60, 17, 10, c, outline=False, shade_k=0, rot=-18)
