"""Đạo cụ HC-PRP lô 02: lán thợ và nhà ăn 1917, chợ và bếp phát cháo Chiến Quốc, ga trú ẩn giả tưởng, làng Trung cổ, nhà phố Thế chiến II.

Quy ước: gốc (0, 0) ở điểm chạm sàn giữa vật, y âm là lên trên; người lớn cao khoảng 330, nên 2 đơn vị ≈ 1 cm.
Ngoại lệ ghi trong docstring: HC-PRP-010 cầm tay (gốc ở lòng bàn tay), HC-PRP-025 gắn vách (gốc ở TÂM máy), HC-PRP-031 (gốc ở ngưỡng cửa toa).
Chuyển động chỉ phụ thuộc g.t và tham số nên cùng t luôn ra cùng ảnh; ngẫu nhiên lấy theo khóa chữ, không theo thứ tự đạo cụ trong cảnh.
"""
import random
from contextlib import contextmanager

from ...core.draw import ease, tube
from ...core.registry import asset
from ._kit import *
from .batch_01 import than_ong

TAU = math.tau


# ================================================================ dùng riêng trong lô
def _rnd(key):
    return random.Random(f'prp02:{key}')


def _cyl(g, path, c, w=2.6, hi=.26, lo=-.48, kind=None, a=.3, scale=.6, rot=0., ink=None):
    """Khối tròn xoay đứng: sáng lệch về phía đèn, tối dần sang phía khuất."""
    b = path.getBounds()
    x0, x1 = (b.left(), b.right()) if g.light.dx <= 0 else (b.right(), b.left())
    fill(g, path, [shade(c, -.20), shade(c, hi), c, shade(c, lo)], (x0, 0), (x1, 0), [0, .27, .56, 1])
    if kind:
        tex(g, path, kind, scale, a, 'Overlay', rot=rot)
    if w:
        g.c.drawPath(path, g.stroke_paint(ink or shade(c, -.70), w))


def _under(g, path, k=.4, c='#120e14', y0=None, y1=None):
    """Tối dần xuống đáy, cho vật nặng bám sàn."""
    b = path.getBounds()
    fill(g, path, [(c, 0.), (c, k)], (0, b.top() if y0 is None else y0), (0, b.bottom() if y1 is None else y1))


def _dots(g, pts, w, gap, c, a=1., phase=0.):
    """Hàng chấm tròn đều (đinh tán, lỗ đục) bằng một nét đứt đầu tròn."""
    p = g.stroke_paint(c, w, a)
    p.setPathEffect(skia.DashPathEffect.Make([.01, gap], phase))
    g.c.drawPath(L(pts, False), p)


def _dash(g, pts, w, on, off, c, a=1., smooth=False):
    p = g.stroke_paint(c, w, a, cap='butt')
    p.setPathEffect(skia.DashPathEffect.Make([on, off], 0.))
    g.c.drawPath((S if smooth else L)(pts, False), p)


def _patch(g, pts, c, stitch='#e8dcc0'):
    """Miếng vá vải có mũi khâu."""
    ob(g, L(pts), [shade(c, .10), shade(c, -.14)], 1.8, kind='min', a=.25)
    cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    _dash(g, [(lerp(x, cx, .16), lerp(y, cy, .16)) for x, y in [*pts, pts[0]]], 1.7, 5, 4.5, stitch, .9)


def _knot(g, x, y, s=1., c='#b79a63'):
    for k in (-1, 1):
        g.curve([(x, y), (x + k * 9 * s, y - 8 * s), (x + k * 13 * s, y - 1 * s), (x, y)], 3 * s, c)
        g.curve([(x, y), (x + k * 5 * s, y + 9 * s), (x + k * 8 * s, y + 16 * s)], 2.8 * s, c)


def _rod(g, a, b, w, c, hi=.4):
    """Thanh tròn mảnh: lõi tối, thân, vệt sáng dọc phía đèn."""
    g.line([a, b], w + 3, shade(c, -.68))
    g.line([a, b], w, c)
    d = math.dist(a, b) or 1
    nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
    if nx * g.light.dx + ny * g.light.dy < 0:
        nx, ny = -nx, -ny
    k = w * .24
    g.line([(a[0] + nx * k, a[1] + ny * k), (b[0] + nx * k, b[1] + ny * k)], w * .28, shade(c, hi), .8)


def _cloth(g, pts, c, w=2.4, k=(.14, -.24), kind='min', a=.22):
    path = S(pts)
    ob(g, path, [shade(c, k[0]), shade(c, k[1])], w, kind=kind, a=a)
    return path


def _crate(g, x, y, w, h, c, key='', mark=None, lid=True):
    """Thùng gỗ đóng nan nhìn thẳng, góc dưới giữa ở (x, y)."""
    rnd = _rnd(f'thùng{key}')
    g.rect(x - w / 2, y - h, w, h, shade(c, -.62), outline=False, shade_k=0)
    n = max(3, round(h / 26))
    for i in range(n):
        plank(g, x - w / 2 + 2, y - h + i * h / n + 1, w - 4, h / n - 2, shade(c, rnd.uniform(-.12, .10)), 1.6)
    for side in (-1, 1):
        plank(g, x + side * (w / 2 - 8) - 8, y - h, 16, h, shade(c, .08), 2.2, rot=0)
        for q in range(n):
            g.ellipse(x + side * (w / 2 - 8), y - h + (q + .5) * h / n, 1.8, 1.8, '#2c2420', outline=False, shade_k=0)
    if lid:
        plank(g, x - w / 2 - 3, y - h - 6, w + 6, 9, shade(c, .14), 2.2)
    if mark == 'ly':                                                             # dấu hàng dễ vỡ: chiếc ly
        g.poly([(x - 12, y - h * .70), (x + 12, y - h * .70), (x + 3, y - h * .46), (x - 3, y - h * .46)], '#33292a', outline=False, shade_k=0, alpha=.72)
        g.line([(x, y - h * .46), (x, y - h * .28)], 4, '#33292a', .72)
        g.line([(x - 10, y - h * .26), (x + 10, y - h * .26)], 4, '#33292a', .72)
    elif mark == 'len':                                                          # hai mũi tên hướng lên
        for q in (-13, 13):
            g.line([(x + q, y - h * .26), (x + q, y - h * .62)], 4.4, '#33292a', .72, cap='butt')
            g.poly([(x + q - 9, y - h * .58), (x + q + 9, y - h * .58), (x + q, y - h * .78)], '#33292a', outline=False, shade_k=0, alpha=.72)


def _straw(g, x, y, w, h, key, c='#cfb06a', n=16):
    rnd = _rnd(key)
    for _ in range(n):
        a, q = x + rnd.uniform(-w / 2, w / 2), rnd.uniform(-1, 1)
        g.curve([(a, y), (a + q * h * .4, y - h * rnd.uniform(.3, .7)), (a + q * h * rnd.uniform(.6, 1.1), y - h * rnd.uniform(.5, 1.))], rnd.uniform(1.6, 2.6), shade(c, rnd.uniform(-.3, .22)), .95)


def _bowl(g, x, y, r, c='#c9d0ce', rim='#3d5870', soup=None, day=1., h=None):
    """Bát tròn miệng rộng nhìn hơi từ trên; (x, y) là đáy bát."""
    h = h or r * .72
    body = S([(x - r, y - h), (x - r * .86, y - h * .42), (x - r * .42, y - 1), (x + r * .42, y - 1), (x + r * .86, y - h * .42), (x + r, y - h)])
    _cyl(g, body, c, 2.2)
    fill(g, O(x, y - h, r, r * .24), [shade(c, -.42), shade(c, .02)])
    if soup and day > .05:
        k = lerp(.62, .90, clamp(day))
        fill(g, O(x, y - h + r * .12 * (1 - clamp(day)) + 1, r * k, r * .24 * k), [shade(soup, .12), shade(soup, -.14)])
    g.c.drawPath(O(x, y - h, r, r * .24), g.stroke_paint(rim, 2.6))


def _spoon(g, x, y, rot, s=1., c='#b9bfbd'):
    with g.at(x, y, rot=rot, scale=s):
        g.line([(0, 0), (38, 0)], 6, shade(c, -.68))
        g.line([(0, 0), (38, 0)], 3.2, c)
        ob(g, O(-9, 0, 11, 6), [shade(c, .3), shade(c, -.25)], 1.8)


# ================================================================ Thế chiến I
@asset('HC-PRP-007', 'Bao bưu và chồng thư buộc dây', era='WW1', basis='bao thư vải bố của quân bưu đầu thế kỷ 20, dựng khái quát; không dấu bưu điện thật', w=250, h=190)
def bao_buu(g, mo=True, thu=9, roi=True):
    """mo: miệng bao mở, thư thò ra; False: túm cổ buộc dây, treo niêm chì. thu: số phong mỗi chồng (0 bỏ chồng); roi: có phong thư rơi trước bao."""
    c = '#b3a27c'
    contact(g, -44, 0, 100, 9, .34)
    rnd = _rnd('bao bưu')
    if mo:
        fill(g, O(-48, -154, 54, 14), ['#2a221c', '#4a3d2e'])
        for i, (dx, dy, rot, w) in enumerate(((-34, -22, -20, 40), (24, -20, 17, 42), (-10, -30, -6, 44), (8, -14, 9, 40), (-22, -8, 4, 36))):   # thư thò ra
            with g.at(-48 + dx, -152 + dy, rot=rot):
                q = ('#e9dcb9', '#d8c69a', '#f0e6cc', '#cfc0a0', '#e3d3ac')[i]
                ob(g, R(-w / 2, -13, w, 44, 2), [shade(q, .08), shade(q, -.10)], 1.8, ink='#6f5f45')
                if i % 2:
                    g.line([(-w / 2 + 2, -12), (0, 8), (w / 2 - 2, -12)], 1.6, '#8d7a58')
                else:
                    g.rect(w / 2 - 14, -9, 10, 12, ('#a4523f', '#4f7184', '#7a8450')[i // 2], outline=False, shade_k=0)
                    for k in range(3):
                        g.line([(-w / 2 + 6, 1 + k * 6), (w / 2 - 14 - k * 4, 1 + k * 6)], 1.6, '#6d5c48', .8)
        pts = [(-134, -4), (-143, -44), (-134, -96), (-116, -128), (-104, -152), (-78, -145), (-48, -141), (-18, -145), (8, -152), (22, -126), (40, -92), (47, -42), (38, -4), (0, 1), (-96, 1)]
    else:
        pts = [(-132, -4), (-142, -46), (-132, -96), (-100, -128), (-66, -142), (-74, -164), (-88, -180), (-60, -176), (-44, -184), (-28, -175), (-6, -181), (-22, -162), (-30, -142), (6, -126), (38, -94), (46, -44), (38, -4), (0, 1), (-96, 1)]
    body = S(pts)
    _cyl(g, body, c, 2.8, hi=.20, lo=-.42, kind='min', a=.34, scale=.8)
    with g.clip(body):
        g.poly([(-150, -58), (60, -62), (60, -46), (-150, -42)], '#5f7482', outline=False, shade_k=0, alpha=.62)       # vằn xanh phai
        g.poly([(-150, -36), (60, -40), (60, -35), (-150, -31)], '#5f7482', outline=False, shade_k=0, alpha=.5)
        for x0, x1, k in ((-100, -118, .5), (-72, -82, .4), (-30, -22, .42), (0, 16, .55), (16, 30, .4)):                 # nếp vải
            g.curve([(x0, -140), ((x0 + x1) / 2 + 4, -84), (x1, -10)], 3.2, shade(c, -.5), k)
            g.curve([(x0 + 4, -138), ((x0 + x1) / 2 + 8, -84), (x1 + 4, -14)], 2, shade(c, .4), k * .8)
        _under(g, body, .34, y0=-60)
    _patch(g, [(-8, -104), (26, -100), (24, -72), (-10, -76)], '#8f7f62')
    if mo:                                                                       # mép bao lộn ra, khuy đồng luồn dây
        lip = S([(-106, -156), (-80, -147), (-48, -143), (-16, -147), (10, -156), (14, -143), (-14, -131), (-48, -127), (-82, -131), (-110, -143)])
        ob(g, lip, [shade(c, .24), shade(c, -.16)], 2.4, kind='min')
        for x, y in ((-92, -143), (-64, -136), (-34, -136), (-4, -142)):
            g.ellipse(x, y, 4.2, 4, '#9a8248', outline='#4a3a20', width=1.6, shade_k=0)
        rope(g, (-92, -141), (-64, -134), 3.4, sag=4)
        rope(g, (-34, -134), (-4, -140), 3.4, sag=4)
        g.curve([(-4, -140), (18, -112), (10, -86), (16, -66)], 3.6, '#8d774c')
        tx, ty = 16, -64
    else:
        rope(g, (-68, -146), (-28, -146), 5)
        rope(g, (-68, -141), (-28, -141), 5)
        g.curve([(-30, -142), (0, -120), (-4, -96)], 3.6, '#8d774c')
        g.ellipse(-4, -92, 7, 7, '#8b9196', outline='#3b4046', width=2)
        tx, ty = -6, -84
    with g.at(tx, ty, rot=6 + 1.5 * math.sin(g.t * 1.2)):                         # thẻ giấy buộc dây
        ob(g, L([(-5, 0), (5, 0), (11, 8), (11, 34), (-11, 34), (-11, 8)]), ['#ecdfbd', '#cdbb90'], 1.8, ink='#6f5f45')
        for k in range(3):
            g.line([(-7, 14 + k * 6), (7 - k * 3, 14 + k * 6)], 1.5, '#6d5c48', .8)
    if thu:
        contact(g, 80, 0, 46, 6, .34)
        h = 0
        for i, (n, w, dx, rot) in enumerate(((thu, 74, 80, 0), (max(2, thu * 2 // 3), 64, 82, -3))):
            with g.at(dx, -h, rot=rot):
                for q in range(n):
                    p = ('#e9dcb9', '#cdbb90', '#f0e6cc', '#bfae88', '#ddd0ae')[(q * 3 + i) % 5]
                    ob(g, R(-w / 2 + rnd.uniform(-2.5, 2.5), -(q + 1) * 6, w, 5.8, 1), [shade(p, .06), shade(p, -.12)], 1.3, ink='#7a6a4c')
                th = n * 6
                g.line([(-w * .12, 0), (-w * .12, -th)], 4.6, '#6d3527')
                g.line([(-w * .12, 0), (-w * .12, -th)], 2.4, '#a5513c')
                if i:                                                            # phong trên cùng nhìn chếch, dây buộc chữ thập
                    ob(g, L([(-w * .5, -th), (w * .5, -th), (w * .43, -th - 14), (-w * .43, -th - 14)]), ['#f3e9cf', '#dccda6'], 1.8, ink='#6f5f45')
                    g.line([(-w * .12, -th), (-w * .10, -th - 14)], 3, '#a5513c')
                    g.line([(-w * .47, -th - 7), (w * .47, -th - 7)], 3, '#a5513c')
                    _knot(g, -w * .11, -th - 8, .8, '#a5513c')
            h += n * 6
    if roi:
        with g.at(34, 6, rot=-7):
            ob(g, L([(-28, 0), (26, 0), (20, -17), (-22, -17)]), ['#f0e6cc', '#d9c9a2'], 1.8, ink='#6f5f45')
            g.line([(-21, -16), (0, -6), (19, -16)], 1.6, '#8d7a58')
            g.ellipse(0, -7, 4.4, 3.2, '#9c3f33', outline='#5a201b', width=1.2, shade_k=0)


@asset('HC-PRP-008', 'Bếp lò than trong lán, ống khói', era='WW1', basis='lò gang bụng phình sưởi lán gỗ 1914–1918, dựng khái quát', w=280, h=570)
def lo_than(g, lua=1., ong=560, am=True, tat=True):
    """lua: 0 tắt … 1 cháy đượm; ong: chiều cao đầu ống khói so với sàn (chỉnh cho chạm trần); am: ấm nước trên mặt lò; tat: đôi tất phơi."""
    iron, k = '#55555a', clamp(lua)
    f = k * (1 + .10 * math.sin(g.t * 9.1) + .07 * math.sin(g.t * 15.7 + 1))
    ob(g, L([(-104, 5), (104, 5), (88, -13), (-88, -13)]), ['#8b8477', '#6d675c'], 2.2, kind='xuoc', a=.35)       # tấm tôn lót sàn
    _dots(g, [(-92, 1), (94, 1)], 3, 23, '#453f38', .8)
    contact(g, 0, -4, 66, 6, .34)
    # ống khói phía sau
    x0 = 20
    pipe = R(x0 - 17, -ong, 34, ong - 170)
    _cyl(g, pipe, '#6a6a6e', 2.6, kind='xuoc', a=.4)
    y = -236
    while y > -ong + 30:
        _cyl(g, R(x0 - 20, y - 6, 40, 12, 3), '#77777a', 2.2)
        y -= 118
    g.poly([(x0 - 34, -ong + 2), (x0 + 34, -ong + 2), (x0 + 28, -ong - 9), (x0 - 28, -ong - 9)], '#8b8477', width=2.4)
    for yy, h in ((-330, 60), (-452, 46)):                                       # vệt gỉ
        g.curve([(x0 + 8, yy), (x0 + 10, yy + h * .5), (x0 + 7, yy + h)], 5, '#8a4f30', .34)
    _rod(g, (x0 - 34, -262), (x0 + 24, -262), 4, '#8f8d86')                       # then gió
    g.ellipse(x0 - 38, -262, 7, 7, '#a39c8c', width=2.2)
    # chân và thân
    for x in (-40, 40):
        ob(g, S([(x - 9, -30), (x + 9, -30), (x + (13 if x > 0 else 5), -4), (x + (17 if x > 0 else 3), 0), (x - (3 if x > 0 else 17), 0), (x - (5 if x > 0 else 13), -4)]), ['#4b4b50', '#2a2a2e'], 2.2)
    _cyl(g, R(-52, -42, 104, 18, 4), iron, 2.6)
    body = S([(-44, -40), (-54, -66), (-59, -98), (-54, -130), (-42, -156), (42, -156), (54, -130), (59, -98), (54, -66), (44, -40)])
    _cyl(g, body, iron, 2.8, hi=.30, kind='min', a=.22)
    for yy, w in ((-140, 48), (-60, 51)):
        g.curve([(-w, yy), (0, yy + 5), (w, yy)], 4, shade(iron, -.45), .9)
        g.curve([(-w, yy - 3), (0, yy + 2), (w, yy - 3)], 1.6, shade(iron, .4), .6)
    _cyl(g, R(-60, -168, 120, 14, 4), shade(iron, .08), 2.6)
    ob(g, O(0, -168, 56, 7), [shade(iron, .22), shade(iron, -.1)], 2)
    # cửa lò: khe mi-ca sáng lửa
    ob(g, R(-29, -122, 58, 50, 7), [shade(iron, .16), shade(iron, -.22)], 2.6)
    for i in range(4):
        xx = -19 + i * 12.6
        g.rect(xx - 3.6, -114, 7.2, 34, mix('#26201e', '#ff9a3a', min(1, f)), outline=False, shade_k=0, r=3)
        if k:
            keep, g.tint = g.tint, None
            g.rect(xx - 2.2, -100 - 6 * f, 4.4, 20 + 5 * f, '#ffe09a', outline=False, shade_k=0, r=2, alpha=.85 * min(1, f))
            g.tint = keep
    for yy in (-112, -82):
        g.rect(-37, yy - 5, 10, 10, '#3b3b40', width=1.8, r=2)
    g.curve([(31, -98), (42, -102), (46, -94), (42, -88)], 5, '#b08a55')
    ob(g, R(-24, -62, 48, 15, 3), [shade(iron, .10), shade(iron, -.24)], 2.2)       # hộc tro
    g.line([(-9, -54), (9, -54)], 3.6, '#a5a29a')
    if k:
        g.glow(0, -96, 96, '#ff8a2e', .30 * f)
        g.glow(0, 0, 140, '#ff8a2e', .26 * f, sy=.16)
    if am:                                                                       # ấm tráng men sứt
        with g.at(-24, -170, scale=.92, rot=.5 * k * math.sin(g.t * 31)):
            g.curve([(-24, -30), (-22, -62), (22, -62), (24, -30)], 5, '#3a4a52')
            ob(g, S([(26, -26), (44, -38), (50, -50), (56, -47), (50, -26), (28, -10)]), ['#7f979c', '#4f666c'], 2.2)
            _cyl(g, S([(-26, 0), (-34, -14), (-28, -34), (-14, -42), (14, -42), (28, -34), (34, -14), (26, 0)]), '#8aa3a6', 2.4)
            ob(g, S([(-15, -41), (0, -49), (15, -41)]), ['#8aa3a6', '#5f7679'], 2)
            g.ellipse(0, -51, 4, 4, '#2f3a3e', width=1.6)
            g.ellipse(12, -13, 5, 3.4, '#2b2f32', outline=False, shade_k=0)
            g.ellipse(-16, -26, 3, 2.4, '#2b2f32', outline=False, shade_k=0)
        if k:
            steam(g, 28, -214, 92, 20, a=.24 * k, n=5, sp=.32, key='ấm', sway=12)
    if tat:                                                                      # dây kẽm quanh ống, đôi tất phơi
        for q, c in ((6., '#26262a'), (3., '#a9a69c')):
            g.line([(x0 + 112, -304), (x0 + 16, -352)], q, c)
            g.curve([(x0 + 14, -300), (x0 + 60, -297), (x0 + 112, -304)], q, c)
        for i, (xx, c) in enumerate(((x0 + 50, '#a9a08c'), (x0 + 88, '#a0927c'))):
            with g.at(xx, -299, rot=2.2 * math.sin(g.t * 1.1 + i * 1.7)):
                _cloth(g, [(-10, 0), (10, 0), (10, 40), (12, 52), (28, 60), (27, 72), (8, 73), (-9, 62), (-10, 40)], c)
                g.line([(-9, 9), (9, 9)], 3, shade(c, -.4), .7)
                if i:
                    _patch(g, [(-6, 48), (8, 50), (8, 63), (-6, 60)], '#6f7f86')
                g.rect(-2.5, -7, 5, 13, '#a57c48', width=1.4)
    # xô than và xẻng
    contact(g, 104, 0, 38, 5, .34)
    _cyl(g, L([(74, -52), (136, -52), (127, 0), (83, 0)]), '#737a7d', 2.6, kind='xuoc', a=.4)
    fill(g, O(105, -52, 31, 7), ['#1d1b1e', '#3a373b'])
    rnd = _rnd('than')
    for i in range(11):
        xx, yy = 105 + rnd.uniform(-24, 24), -54 - rnd.uniform(0, 9)
        g.poly([(xx - 8, yy), (xx - 3, yy - 8), (xx + 6, yy - 6), (xx + 9, yy + 2), (xx, yy + 5)], ('#2b292d', '#3a383d', '#1f1d21')[i % 3], width=1.4, shade_k=.1)
    g.c.drawPath(O(105, -52, 31, 7), g.stroke_paint('#3a4043', 2.2))
    g.curve([(75, -54), (80, -24), (105, -14), (130, -24), (135, -54)], 3, '#4a5053')
    _rod(g, (118, -58), (146, -112), 5, '#a07a4e')
    for xx, yy, s in ((60, 2, 6), (146, 1, 5), (152, 3, 3.4)):
        g.poly([(xx - s, yy), (xx - s * .3, yy - s), (xx + s, yy - s * .5), (xx + s * .8, yy + 1)], '#2b292d', width=1.2, shade_k=0)


@asset('HC-PRP-009', 'Bàn dài nhà ăn, bát sắt và thìa', era='WW1', basis='bàn ăn tập thể mặt ván chân chữ X, bát sắt tráng men đầu thế kỷ 20', w=620, h=214)
def ban_an(g, bat=6, day=1., up=1, noi=True):
    """Mặt bàn cao 150. bat: số bát; day: 0 cạn … 1 đầy canh; up: số bát úp ở đầu phải (chỗ người chưa về); noi: nồi canh và bánh giữa bàn."""
    wood = '#94714c'
    for x in (-235, 235):
        contact(g, x, 0, 62, 7, .34)
    for x0, x1 in ((-236, -222), (222, 236)):                                      # ghế băng phía sau
        plank(g, x0, -82, 14, 74, '#5b4532', rot=0)
    plank(g, -290, -94, 580, 13, '#6d543c')
    g.line([(-214, -58), (214, -58)], 12, shade(wood, -.72))                       # giằng dọc
    g.line([(-214, -58), (214, -58)], 8, shade(wood, -.32))
    for x in (-226, 226):                                                         # chân chữ X
        for a, e in ((-46, 40), (46, -40)):
            timber(g, [(x + a, 0), (x + e, -136)], 14, c=shade(wood, -.12))
            g.line([(x + a - 7, 0), (x + e - 7, -136)], 2, shade(wood, -.72))
            g.line([(x + a + 7, 0), (x + e + 7, -136)], 2, shade(wood, -.72))
        g.ellipse(x, -66, 5, 5, '#55565a', width=2)
    top = L([(-292, -164), (292, -164), (306, -146), (-306, -146)])
    ob(g, top, [shade(wood, -.02), shade(wood, .20)], 2.2, kind='go', rot=90, a=.35, scale=.7)
    g.line([(-298, -156), (298, -156)], 1.8, shade(wood, -.6), .7)
    plank(g, -306, -147, 612, 15, wood)
    for x, w in ((-250, 40), (-60, 26), (140, 52)):                                # xước và vòng ố
        g.line([(x, -141), (x + w, -140)], 1.6, shade(wood, -.5), .7)
    for x in (-150, 60):
        g.c.drawPath(O(x, -152, 17, 4), g.stroke_paint(shade(wood, -.45), 1.8, .5))
    slots = sorted(((-256, -190, -124, 96, 170, 244) if bat <= 6 else (-270, -215, -160, -105, 90, 146, 202, 258))[:max(0, bat)])
    for i, x in enumerate(slots):
        flipped = i >= len(slots) - up
        g.ellipse(x + 4, -150, 30, 4, '#2a1d16', outline=False, shade_k=0, alpha=.4)
        if flipped:
            _cyl(g, S([(x - 25, -150), (x - 21, -160), (x - 11, -169), (x + 11, -169), (x + 21, -160), (x + 25, -150)]), '#c3cbc9', 2.2)
            g.line([(x - 25, -150), (x + 25, -150)], 3, '#3d5870')
            _spoon(g, x + 34, -152, -8, .8)
            continue
        _bowl(g, x, -149, 26, soup='#b0703a', day=day)
        g.poly([(x + 13, -161), (x + 19, -162), (x + 18, -157)], '#2c3033', outline=False, shade_k=0)   # men sứt
        if i % 3 == 1 and day > .1:
            _spoon(g, x + 8, -170, -52, .9)
        else:
            _spoon(g, x + 42, -151, 6 - i * 3, .8)
        if day > .3:
            steam(g, x, -168, 60, 13, a=.13 * day, n=5, sp=.22, key=f'bát{i}', sway=9)
    if noi:
        g.ellipse(4, -150, 44, 5, '#2a1d16', outline=False, shade_k=0, alpha=.4)
        _cyl(g, S([(-34, -150), (-38, -170), (-36, -196), (40, -196), (42, -170), (38, -150)]), '#7e8a8e', 2.6, kind='xuoc', a=.3)
        for s in (-1, 1):
            g.curve([(2 + s * 38, -186), (2 + s * 50, -186), (2 + s * 50, -174), (2 + s * 39, -174)], 4.6, '#3d464a')
        fill(g, O(2, -196, 38, 8), ['#4c3a2c', '#8f5a32'])
        g.c.drawPath(O(2, -196, 38, 8), g.stroke_paint('#39434a', 2.6))
        _rod(g, (12, -194), (38, -232), 4, '#a9b0af')
        steam(g, 0, -200, 86, 26, a=.20, n=5, sp=.2, key='nồi ăn', sway=14)
        ob(g, S([(-72, -150), (-76, -160), (-64, -170), (-48, -170), (-44, -160), (-45, -150)]), ['#c98f4e', '#8a5528'], 2.2, kind='min')   # ổ bánh cắt dở
        ob(g, O(-47, -159, 6, 10), ['#f0ddb0', '#d9bd86'], 1.8)
        for q in range(2):
            g.curve([(-68 + q * 9, -168), (-64 + q * 9, -162)], 2, '#6e4120', .8)


@asset('HC-PRP-010', 'Kèn bầu', era='WW1', basis='kèn bầu dân gian Việt: thân gỗ thuôn khoét lỗ, loa đồng, dăm sậy; theo chân lính thợ sang Pháp', w=170, h=80, held=True)
def ken_bau(g, held=True, goc=26., tua=True):
    """Gốc ở chỗ tay cầm (1/3 thân tính từ miệng). Kèn luôn chúc goc độ so với phương ngang của thế giới dù tay xoay hay lật;
    tay để ngang ngực trước mặt thì dăm vừa tới môi. goc: 0 ngang … 60 chúc mạnh; tua: tua đỏ buông theo trọng lực."""
    if held:
        down, fwd = ground_dir(g)
        a = math.radians(goc)
        ux, uy = fwd[0] * math.cos(a) + down[0] * math.sin(a), fwd[1] * math.cos(a) + down[1] * math.sin(a)
        rot = math.degrees(math.atan2(uy, ux))
        sy = 1. if -uy * down[0] + ux * down[1] >= 0 else -1.
    else:
        down, rot, sy = (0, 1), 0., 1.
    c = '#7a3a24'
    with g.at(0, 0, rot=rot, scale=1., sy=sy):
        ob(g, L([(-64, -2.4), (-52, -3.2), (-52, 3.2), (-64, 2.4)]), ['#ecd9a0', '#b99a58'], 1.6)          # dăm sậy
        g.rect(-53, -9, 4.4, 18, '#d8b25a', width=1.8, r=2)                                             # đĩa tì môi
        ob(g, R(-49, -3.4, 13, 6.8, 1), ['#f0d07a', '#8e6a2c'], 1.8)
        up = [(-37, -6), (-26, -6.6), (0, -8.4), (28, -11), (52, -14.4)]
        body = L([*up, *[(x, -y) for x, y in reversed(up)]])
        ob(g, body, [shade(c, .30), c, shade(c, -.36)], 2.4, (0, -13), (0, 13), kind='go', rot=90, scale=.4)
        for i in range(7):                                                                            # ngấn tiện và lỗ bấm
            x = -29 + i * 12.6
            r = 6.6 + i * 1.05
            g.line([(x, -r), (x, r)], 3.2, shade(c, -.55))
            g.line([(x + 1.8, -r), (x + 1.8, r * .2)], 1.4, shade(c, .5), .8)
            g.ellipse(x + 6.6, -1.6, 2.5, 2.9, '#1d1210', outline=False, shade_k=0)
        bell = S([(50, -13), (62, -15), (76, -22), (90, -36), (96, -37), (96, 37), (90, 36), (76, 22), (62, 15), (50, 13)])
        ob(g, bell, ['#f2d27e', '#c0923e', '#76511f'], 2.6, (0, -34), (0, 34))
        ob(g, O(95, 0, 9, 37), ['#8d6426', '#c79a48'], 2.6)
        fill(g, O(96, 1, 5.4, 26), ['#2a1b0e', '#5a3d18'])
        g.curve([(60, -10), (76, -15), (88, -25)], 3, '#fff0bd', .8)
        g.ellipse(74, 9, 5, 3, '#7a531f', outline=False, shade_k=0, alpha=.7)                              # vết móp loa
        g.rect(49, -14.6, 6, 29.2, '#b98e42', width=1.8, r=2)
        px, py = 8 * math.cos(math.radians(rot)), 8 * math.sin(math.radians(rot))
    if tua:
        sw = .16 * math.sin(g.t * 1.6)
        dx, dy = down[0] - sw * down[1], down[1] + sw * down[0]
        g.line([(px, py), (px + dx * 24, py + dy * 24)], 2.6, '#a5322a')
        for k in (-4, -1.5, 1.5, 4):
            g.line([(px + dx * 24, py + dy * 24), (px + dx * 46 - dy * k, py + dy * 46 + dx * k)], 2.6, ('#c4402f', '#93281f')[k > 0])
        g.ellipse(px + dx * 24, py + dy * 24, 4.6, 4.6, '#d8b25a', width=1.6, shade_k=0)


@asset('HC-PRP-011', 'Xe goòng chở thùng gỗ', era='WW1', basis='goòng đẩy tay trên ray khổ hẹp nội bộ nhà máy và kho bãi 1914–1918; dấu trên thùng là ký hiệu chung', w=440, h=276)
def xe_goong(g, thung=3, lan=0., ray=True):
    """thung: 0..4 thùng; lan: quãng đã lăn (px) để bánh quay khớp với dịch chuyển; ray: vẽ kèm đoạn ray dài 460."""
    contact(g, 0, 2, 200, 9, .34)
    if ray:
        soft(g, R(-226, -8, 452, 13, 4), '#1a1614', .75, 3)
        rnd = _rnd('đá dăm')
        for _ in range(46):
            x, q = rnd.uniform(-226, 226), rnd.uniform(3, 6)
            g.ellipse(x, rnd.uniform(-3, 5), q, q * .6, ('#6d675e', '#8a8378', '#565049')[int(q) % 3], outline=False, shade_k=0)
        for x in range(-206, 210, 58):
            ob(g, R(x - 17, -5, 34, 11, 2), ['#7d654a', '#54422f'], 2, kind='go', rot=90)
        g.line([(-228, -9), (228, -9)], 8.5, '#2f2c2f')
        g.line([(-228, -10), (228, -10)], 5, '#87878a')
        g.line([(-228, -12), (228, -12)], 1.8, '#d6d3c8', .8)
    iron = '#5e6064'
    for x in (-104, 104):                                                         # bánh gang có gờ
        r = 29
        with g.at(x, -13 - r):
            _cyl(g, O(0, 0, r, r), iron, 2.6)
            ob(g, O(0, 0, r * .78, r * .78), [shade(iron, .02), shade(iron, -.34)], 2)
            for i in range(5):
                a = lan / r + i * TAU / 5
                g.ellipse(r * .47 * math.cos(a), r * .47 * math.sin(a), 5.2, 5.2, '#242327', outline=False, shade_k=0)
            g.ellipse(0, 0, 7.5, 7.5, '#8b8b8c', width=2)
    for x in (-104, 104):                                                         # hộp trục, lá nhíp
        g.rect(x - 15, -62, 30, 20, '#4a4b50', width=2.2, r=3)
    ob(g, R(-186, -74, 372, 16, 2), ['#74777b', '#3f4146'], 2.6, kind='xuoc', a=.3)
    _dots(g, [(-172, -66), (176, -66)], 4, 29, '#2c2d31')
    for s in (-1, 1):                                                             # đầu đấm và móc
        g.rect(s * 186 - (0 if s > 0 else 14), -76, 14, 20, '#4a4b50', width=2.2, r=3)
        g.curve([(s * 200, -62), (s * 212, -60), (s * 214, -50), (s * 205, -47)], 4.6, '#3b3c40')
    plank(g, -190, -86, 380, 13, '#8a6b48')
    for s in (-1, 1):                                                             # cọc chắn hai đầu
        plank(g, s * 178 - 7, -152, 14, 70, '#75593c', rot=0)
    g.line([(-178, -138), (-178, -100)], 2, '#3a2c20', .5)
    if thung >= 1:
        _crate(g, -88, -86, 150, 96, '#a98455', 'a', 'len')
    if thung >= 2:
        _crate(g, 74, -86, 156, 82, '#93714a', 'b')
        _straw(g, 118, -170, 60, 20, 'rơm goòng')
        with g.at(118, -168, rot=-9):                                             # nắp bung, rơm lòi
            plank(g, -46, -7, 84, 9, '#b08d5e', 2.2)
    if thung >= 3:
        with g.at(-70, -188, rot=-1.4):
            _crate(g, 0, 0, 118, 80, '#b8925f', 'c', 'ly')
    if thung >= 4:
        _crate(g, 60, -176, 92, 58, '#a07c50', 'd')
    if thung >= 3:                                                               # dây chằng
        rope(g, (-184, -148), (-132, -262), 5)
        rope(g, (-14, -270), (6, -182), 5)
        rope(g, (6, -182), (4, -88), 5)
        g.curve([(-132, -266), (-70, -275), (-14, -274)], 5, '#8d774c')


# ================================================================ Chiến Quốc
def _grain(g, path, key, c='#d9b563', n=60):
    """Mặt thóc: nền vàng và hạt rải."""
    fill(g, path, [shade(c, .14), shade(c, -.16)])
    b = path.getBounds()
    rnd = _rnd(key)
    with g.clip(path):
        for i in range(n):
            x, y, a = rnd.uniform(b.left(), b.right()), rnd.uniform(b.top(), b.bottom()), rnd.uniform(0, 3.14)
            g.line([(x - 3 * math.cos(a), y - 1.6 * math.sin(a)), (x + 3 * math.cos(a), y + 1.6 * math.sin(a))], 2.4, shade(c, (-.38, .30, -.2)[i % 3]), .8)


def _spill(g, x0, x1, y0, y1, n, key, c='#e2c176'):
    rnd = _rnd(key)
    for _ in range(n):
        x, y, a = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(0, 3.14)
        g.line([(x - 3.2 * math.cos(a), y - 1.4 * math.sin(a)), (x + 3.2 * math.cos(a), y + 1.4 * math.sin(a))], 2.6, shade(c, rnd.uniform(-.35, .12)))


@asset('HC-PRP-014', 'Đấu gỗ đong thóc và thanh gạt', era='CQ', basis='đấu vuông miệng loe và thanh gạt (khái) của phép đong thời Chiến Quốc; vạch khắc là ký hiệu trừu tượng', w=186, h=104)
def dau_go(g, day=1., gat=None, co=.76):
    """day: 0 cạn … 1 đầy có ngọn; gat: None thanh gạt dựng tựa đấu, 0..1 thanh đang lướt từ trái sang phải trên miệng (phần đã qua phẳng, phần chưa qua còn vun).
    co: cỡ đấu (.76: miệng rộng 125, cao 59)."""
    with g.at(0, 0, scale=co):
        _ve_dau(g, day, gat)


def _ve_dau(g, day, gat):
    d, c = clamp(day), '#96673c'
    contact(g, 0, 0, 104, 8, .34)
    ob(g, S([(-116, 2), (-104, -10), (-40, -15), (50, -15), (108, -9), (118, 3), (60, 10), (-62, 10)]), ['#c6aa70', '#a08450'], 2.2, kind='go', rot=90, a=.3)   # manh chiếu lót
    for i in range(-9, 10):
        g.line([(i * 10.5 + 2, -13), (i * 12 + 2, 8)], 1.5, '#7c6438', .55)
    lt, rt, lb, rb, h, back = -82, 82, -62, 62, 78, 22
    mouth = L([(lt, -h), (rt, -h), (rt - 14, -h - back), (lt + 14, -h - back)])
    for s in (-1, 1):                                                              # tai cầm hai bên
        ob(g, S([(s * 74, -58), (s * 104, -60), (s * 108, -50), (s * 102, -42), (s * 71, -42)]), [shade(c, .1), shade(c, -.3)], 2.4, kind='go', rot=90)
    ob(g, mouth, [shade(c, -.5), shade(c, -.30)], 2.4)
    if d > .02:
        dep = lerp(20, 0, min(1, d / .85))                                          # độ hụt so với miệng
        q = L([(lt + 5 + dep * .2, -h + 2 + 0), (rt - 5 - dep * .2, -h + 2), (rt - 17, -h - back + 3 + dep * .72), (lt + 17, -h - back + 3 + dep * .72)])
        with g.clip(mouth):
            _grain(g, q, 'mặt đấu', n=56)
            if dep > 3:
                fill(g, L([(lt, -h - back), (rt, -h - back), (rt, -h - back + dep), (lt, -h - back + dep)]), [('#1d120a', .6), ('#1d120a', .0)])
        if d > .85:                                                                # ngọn thóc
            u = 0. if gat is None else clamp(gat)
            x0 = lerp(lt + 8, rt - 8, u)
            hh = 30 * (d - .85) / .15
            if rt - 8 - x0 > 14:
                hp = hh * (1 + .35 * u)
                heap = S([(x0, -h - 5), (lerp(x0, rt, .10), -h - 12 - hp * (.95 if u else .35)), (lerp(x0, rt, .36), -h - 14 - hp), (lerp(x0, rt, .62), -h - 12 - hp * .78), (rt - 8, -h - 5), (lerp(x0, rt, .5), -h + 3)])
                ob(g, heap, ['#e2c176', '#b98f42'], 2., ink='#7a5a24')
                _grain(g, S([(x0 + 4, -h - 5), (lerp(x0, rt, .12), -h - 9 - hp * (.85 if u else .3)), (lerp(x0, rt, .36), -h - 11 - hp * .94), (lerp(x0, rt, .62), -h - 9 - hp * .72), (rt - 13, -h - 5), (lerp(x0, rt, .5), -h + 1)]), 'ngọn', n=54)
    front = L([(lt, -h), (rt, -h), (rb, 0), (lb, 0)])
    ob(g, front, [shade(c, .16), shade(c, -.20)], 2.8, kind='go', rot=90, scale=.7, a=.42)
    g.line([(lt + 7, -h + 27), (rt - 7, -h + 27)], 2, shade(c, -.6), .75)            # khe ghép ván
    g.line([(lt + 13.5, -h + 53), (rt - 13.5, -h + 53)], 2, shade(c, -.6), .75)
    g.line([(lt, -h), (rt, -h)], 7, shade(c, -.62))
    g.line([(lt, -h), (rt, -h)], 3.6, shade(c, .30))
    for s in (-1, 1):                                                              # đai đồng ở góc
        for yy, w in ((-h + 2, 20), (-15, 17)):
            xx = s * lerp(82, 62, (yy + h) / h)
            ob(g, L([(xx, yy), (xx - s * w, yy), (xx - s * (w + 1.5), yy + 13), (xx - s * 3.4, yy + 13)]), ['#8fa07a', '#5b6b50'], 1.8)
            g.ellipse(xx - s * 11, yy + 6.5, 2, 2, '#2d3a2c', outline=False, shade_k=0)
    for i in range(5):                                                             # khắc vạch mức
        g.line([(-24 + i * 12, -46), (-24 + i * 12, -46 + (14 if i % 2 == 0 else 8))], 2.6, shade(c, -.7), .85)
    g.line([(-30, -48), (30, -48)], 2.4, shade(c, -.7), .8)
    if d > .3:
        _spill(g, -108, 108, -4, 7, 34, 'thóc vãi')
    else:
        _spill(g, -60, 100, -2, 6, 7, 'thóc vãi')
    stick = '#b88a56'
    if gat is None:                                                                # thanh gạt dựng nghiêng bên phải
        timber(g, [(112, 4), (66, -116)], 13, c=stick)
        g.line([(118.5, 1.4), (72.5, -118.4)], 2.2, shade(stick, -.7))
        g.line([(105.5, 6.6), (59.5, -113.6)], 2.2, shade(stick, -.7))
        g.line([(105.5, 6.6), (118.5, 1.4)], 2.2, shade(stick, -.7))
        g.line([(59.5, -113.6), (72.5, -118.4)], 2.2, shade(stick, -.7))
    else:
        x = lerp(lt + 4, rt - 4, clamp(gat))                                         # thanh nằm vắt miệng đấu, chạy theo chiều sâu
        q = L([(x - 7, -h + 8), (x + 7, -h + 8), (x + 5, -h - back - 12), (x - 7, -h - back - 12)])
        ob(g, q, [shade(stick, .2), shade(stick, -.1)], 2.4, kind='go')
        ob(g, L([(x - 7, -h + 8), (x + 7, -h + 8), (x + 7, -h + 15), (x - 7, -h + 15)]), shade(stick, -.2), 2.2)
        if .02 < gat < .98:                                                         # hạt bị gạt văng theo tay
            _spill(g, x + 8, x + 26, -h - 8, -h + 4, 9, 'hạt gạt')


@asset('HC-PRP-021', 'Chum nước có gáo', era='CQ', basis='chum gốm xám văn thừng, gáo bầu khô; đồ chứa nước gia dụng Chiến Quốc, dựng khái quát', w=206, h=212)
def chum_nuoc(g, nuoc=.85, nap=True, gao=True):
    """Miệng chum cao 176. nuoc: 0 cạn … 1 đầy; nap: nửa nắp gỗ khép; gao: gáo bầu gác miệng chum."""
    c = '#7d7c74'
    contact(g, 0, 0, 84, 9, .34)
    fill(g, O(20, 3, 78, 7), [('#2a241d', .30), ('#2a241d', .10)])                   # đất ẩm quanh chum
    for x, y, r in ((-62, 0, 15), (-32, 4, 13), (0, 5, 15), (32, 4, 13), (60, 0, 14)):       # đá kê
        ob(g, O(x, y - 7, r + 3, 9), ['#9a9184', '#5f584e'], 2.2, kind='min')
    body = S([(-44, -10), (-62, -34), (-80, -78), (-84, -112), (-72, -144), (-56, -160), (-55, -172), (55, -172), (56, -160), (72, -144), (84, -112), (80, -78), (62, -34), (44, -10), (0, -6)])
    _cyl(g, body, c, 2.8, hi=.24, lo=-.52, kind='min', a=.3, scale=.7)
    with g.clip(body):
        for j, y in enumerate((-138, -124, -110)):                                    # băng văn thừng
            _dash(g, [(-88, y - 3), (-40, y + 4), (0, y + 6), (40, y + 4), (88, y - 3)], 8, 2.4, 5.2, shade(c, -.5), .6, smooth=True)
        for y in (-148, -98):
            g.curve([(-88, y - 3), (0, y + 7), (88, y - 3)], 2.6, shade(c, -.55), .7)
            g.curve([(-88, y - .4), (0, y + 9.6), (88, y - .4)], 1.4, shade(c, .4), .5)
        fill(g, R(-90, -92, 180, 92), [('#22303a', 0.), ('#22303a', .30)])            # chân chum đẫm nước
        for x, y, h in ((-30, -170, 66), (-24, -168, 38), (44, -166, 52)):             # nước rỉ
            g.curve([(x, y), (x + 3, y + h * .5), (x + 1, y + h)], 3.4, '#4f5c62', .5)
        g.line([(24, -96), (32, -74), (26, -58), (36, -34)], 2.6, '#33312e', .9)          # đường nứt hàn sơn
        for q, (x, y) in enumerate(((28, -85), (29, -66), (31, -46))):
            g.line([(x - 8, y - 2), (x + 8, y + 2)], 4, '#8a4a2c')
    rim = O(0, -174, 60, 13)
    ob(g, rim, [shade(c, .26), shade(c, -.1)], 2.6)
    inner = O(0, -174, 50, 9.6)
    fill(g, inner, ['#1c1c1c', '#3d3b37'])
    n = clamp(nuoc)
    if n > .03:
        dy = 7 * (1 - n)
        with g.clip(inner):
            fill(g, O(0, -174 + dy, 49, 9), ['#456a78', '#7fa3a8'])
            for i, r in enumerate((14, 28, 41)):                                     # vân nước loang
                q = (g.t * .22 + i / 3) % 1
                g.c.drawPath(O(-14, -173 + dy, 8 + 42 * q, 1.4 + 7.6 * q), g.stroke_paint('#dcebea', 1.6, .6 * (1 - q)))
            g.line([(-34, -177 + dy), (-14, -178.5 + dy)], 2, '#eef6f2', .8)
    g.poly([(-48, -183), (-38, -186), (-40, -179)], '#4c4a45', outline=False, shade_k=0)       # miệng sứt
    if nap:                                                                        # nửa nắp ván
        lid = skia.Op(O(0, -180, 63, 14), R(6, -200, 70, 40), skia.PathOp.kIntersect_PathOp)
        side = skia.Path(lid)
        side.offset(0, 6)
        ob(g, side, '#5d452e', 2.4)
        ob(g, lid, ['#a57f52', '#83613c'], 2.4, kind='go', a=.4)
        for x in (24, 43):
            g.line([(x, -193), (x, -167)], 1.8, '#4d3823', .8)
        timber(g, [(16, -186), (56, -186)], 8, c='#8b6841')
        g.c.drawPath(R(16, -190, 40, 8, 2), g.stroke_paint('#3b2a1a', 2))
    if gao:                                                                        # gáo bầu: đầu tròn gác trong miệng, cán vểnh ra trái
        s = 1.2 * math.sin(g.t * .9)
        with g.at(-30, -180, rot=s):
            ob(g, S([(-4, -5), (-26, -18), (-48, -34), (-60, -39), (-66, -33), (-52, -24), (-30, -7), (-6, 7)]), ['#d9b070', '#8f6630'], 2.4)
            g.ellipse(-60, -34, 2.6, 2.6, '#3b2713', outline=False, shade_k=0)
            g.curve([(-60, -34), (-70, -26), (-66, -14)], 2.4, '#7c5a34')
            ob(g, S([(-12, -10), (4, -17), (24, -13), (31, 0), (22, 11), (4, 13), (-10, 6)]), ['#e0ba7a', '#9a7038'], 2.4)
            ob(g, O(11, -4, 16, 8.4, 6), ['#6f4a22', '#a9803f'], 1.8)
            if n > .2:
                fill(g, O(11, -2.6, 12, 5, 6), ['#5b828c', '#93b4b4'])


def _bat_gom(g, x, y, up=True, c='#a87f58', chao=.8, z=1.):
    """Bát gốm thô nhà nghèo: đáy phẳng, vai phồng, không chân đế, men không có. Gốc ở đáy bát, rộng 60; up=False: bát úp, trôn lên trên."""
    ink = '#2a1a10'
    with g.at(x, y, scale=z):
        if not up:
            q = S([(-31, -1), (-29.5, -9), (-24, -20), (-15, -27), (15, -27), (24, -20), (29.5, -9), (31, -1), (0, 2.4)])
            ob(g, q, [shade(c, .30), shade(c, -.10), shade(c, -.48)], 2.6, (-22, -26), (26, 0), ink=ink)
            with g.clip(q):
                g.curve([(-33, -5.5), (0, -2), (33, -5.5)], 1.6, shade(c, -.5), .8)                # vành miệng
                for i, yy in enumerate((-11, -15)):
                    g.curve([(-30, yy), (0, yy + 3.6), (30, yy)], 1.1, shade(c, -.42), .6)              # ngấn vuốt
                for i in range(26):
                    g.ellipse(-28 + (i * 37) % 57, -3 - (i * 23) % 22, 1., .7, shade(c, -.5 if i % 2 else .4), outline=False, shade_k=0, alpha=.45)
                g.curve([(-21, -9), (-17, -17), (-10, -22)], 2.6, '#ffe9c2', .55)
            ob(g, O(0, -26.6, 15, 3.6), [shade(c, .34), shade(c, -.02)], 1.8, ink=ink)
            g.c.drawPath(O(0, -26.4, 9.5, 2), g.stroke_paint(shade(c, -.4), 1.1, .7))
            return
        q = S([(-31, -27), (-29.5, -18), (-24, -7), (-15, 0), (15, 0), (24, -7), (29.5, -18), (31, -27)])
        ob(g, q, [shade(c, .22), shade(c, -.08), shade(c, -.46)], 2.6, (-26, -20), (26, 0), ink=ink)
        with g.clip(q):
            for yy in (-13, -9):
                g.curve([(-30, yy), (0, yy + 4), (30, yy)], 1.1, shade(c, -.42), .6)
            g.curve([(-24, -17), (-19, -8), (-12, -4)], 2.4, '#ffe9c2', .4)
        ob(g, O(0, -27, 31, 6.4), [shade(c, .34), shade(c, .06)], 2.4, ink=ink)
        ob(g, O(0, -26.6, 26.5, 4.8), ['#2e1e14', '#4a3222'], 1.4, ink=ink)
        if chao:
            with g.clip(O(0, -26.6, 26, 4.5)):
                fill(g, O(0, lerp(-22, -25.6, clamp(chao)), 25.5, 4.2), ['#f3dfa6', '#d8b86c'])           # cháo kê loãng
                for i in range(11):
                    g.ellipse(-20 + (i * 17) % 41, -26.6 + (i * 5) % 4, 1.5, .8, '#fff3cc' if i % 2 else '#b98f45', outline=False, shade_k=0, alpha=.85)


@asset('HC-PRP-022', 'Nồi cháo lớn trên kiềng ba chân', era='CQ', basis='nồi đồng đáy tròn (phủ) đặt trên kiềng ba chân, bếp củi phát cháo; mâm gỗ thấp và bát gốm thô; dựng khái quát', w=330, h=290)
def noi_chao(g, lua=1., day=.85, muoi=True, bat=4, kieu='noi'):
    """Miệng nồi cao 184. lua: 0 tắt … 1 cháy to; day: 0 cạn đáy … 1 đầy; muoi: muôi gỗ cắm trong nồi; bat: số bát gốm xếp chờ bên phải.
    kieu='mam': mâm gỗ thấp dùng ở nhà, rộng 190, mặt mâm ở y=−38: hai bát cháo kê loãng còn bốc hơi, ở giữa phía trong là một bát úp."""
    if kieu == 'mam':
        contact(g, 0, 0, 94, 8, .6)
        for k in (-72, 58):
            ob(g, S([(k, -30), (k + 15, -30), (k + 17, -2), (k - 3, -2)]), ['#7d5236', '#452e21'], 2.4)
        ob(g, S([(-94, -38), (94, -38), (88, -25), (-88, -25)]), ['#a8734b', '#5e3f2b'], 2.6)
        ob(g, O(0, -38, 95, 12.5), ['#b9835a', '#8f5f3e'], 2.6)
        g.c.drawPath(O(0, -38, 85, 9.4), g.stroke_paint('#6d452b', 1.6, .7))
        for y in (-42, -37, -32.5):
            g.line([(-62, y), (66, y + .6)], 1., '#6d452b', .4)
        soft(g, O(4, -39, 33, 4.5), '#1a0f08', .6, 3)
        _bat_gom(g, 2, -42, up=False)
        for x in (-54, 58):
            soft(g, O(x + 2, -33, 25, 4), '#1a0f08', .6, 3)
            _bat_gom(g, x, -33, c='#9c7450' if x < 0 else '#ad845c')
            steam(g, x, -62, 46, 20, '#f3e6d2', .24, 4, .22, f'hơi bát{x}', 7.)
        for y0, y1, c in ((-34, -36, '#7a5a34'), (-30.5, -32, '#a07c50')):                        # đũa
            g.line([(-24, y0), (30, y1)], 4., '#2a1a10')
            g.line([(-24, y0), (30, y1)], 2.4, c)
        return
    k, n = clamp(lua), clamp(day)
    f = 1 + .10 * math.sin(g.t * 8.3) + .06 * math.sin(g.t * 14.1 + 2)
    contact(g, 0, 0, 118, 10, .34)
    fill(g, O(0, 2, 92, 9), ['#4a443f', '#6f665d'])                                  # tro
    iron = '#4f4a46'
    ob(g, S([(12, -96), (22, -96), (20, -50), (16, -8), (8, -8), (10, -50)]), [shade(iron, -.2), shade(iron, -.45)], 2)       # chân sau
    for x0, y0, x1, y1 in ((-58, -4, 40, -18), (62, -2, -34, -20), (-30, 4, 26, -26)):     # củi
        timber(g, [(x0, y0), (x1, y1)], 14, 11, c='#5c4330')
        g.c.drawPath(O(x0, y0, 6.4, 7.4), g.paint('#a67c50'))
        g.c.drawPath(O(x0, y0, 6.4, 7.4), g.stroke_paint('#2a1c14', 2))
        g.line([(x0, y0 - 7), (x1, y1 - 5.5)], 2, '#2a1c14')
        g.line([(x0, y0 + 7), (x1, y1 + 5.5)], 2, '#2a1c14')
    if k:
        g.glow(0, -30, 150, '#ff8a2e', .42 * k * f)
        g.glow(0, 2, 190, '#ff8a2e', .34 * k * f, sy=.18)
        rnd = _rnd('than hồng')
        keep, g.tint = g.tint, None
        for i in range(12):
            g.ellipse(rnd.uniform(-46, 46), rnd.uniform(-10, 1), rnd.uniform(3, 7), rnd.uniform(2, 4), ('#ff7a28', '#ffb347', '#e0481c')[i % 3], outline=False, shade_k=0, alpha=k * (.65 + .35 * math.sin(g.t * 3 + i * 2.1)))
        g.tint = keep
        for x, h, p in ((-40, 52, 0), (-14, 74, 1.7), (16, 68, 3.1), (42, 50, 4.4)):
            flame(g, x, -8, h * (.45 + .55 * k), phase=p, sp=8)
    bronze = '#6e5c40'                                                             # nồi
    pot = S([(-104, -178), (-108, -156), (-98, -120), (-66, -88), (0, -74), (66, -88), (98, -120), (108, -156), (104, -178)])
    _cyl(g, pot, bronze, 3, hi=.26, lo=-.5, kind='min', a=.28)
    with g.clip(pot):
        fill(g, R(-112, -150, 224, 80), [('#15110f', 0.), ('#15110f', .82)])          # muội khói
        if k:
            fill(g, R(-112, -112, 224, 40), [('#ff7a20', 0.), ('#ff7a20', .34 * k * f)])
        g.curve([(-112, -150), (0, -138), (112, -150)], 3, shade(bronze, -.6), .8)
        g.curve([(-112, -146.6), (0, -134.6), (112, -146.6)], 1.6, shade(bronze, .45), .6)
        _dash(g, [(-112, -160), (0, -148), (112, -160)], 7, 9, 6, shade(bronze, -.45), .55, smooth=True)       # băng hoa văn vòng
    for s in (-1, 1):                                                              # quai
        g.curve([(s * 98, -172), (s * 126, -176), (s * 128, -154), (s * 104, -150)], 11, shade(bronze, -.72))
        g.curve([(s * 98, -172), (s * 126, -176), (s * 128, -154), (s * 104, -150)], 6, shade(bronze, .05))
    # kiềng: vành và hai chân trước
    ring = S([(-86, -110), (-44, -90), (0, -85), (44, -90), (86, -110)], False)
    g.c.drawPath(ring, g.stroke_paint(shade(iron, -.7), 14))
    g.c.drawPath(ring, g.stroke_paint(iron, 9))
    g.curve([(-84, -113), (-44, -93), (0, -88), (44, -93)], 2, shade(iron, .4), .7)
    for s in (-1, 1):
        ob(g, S([(s * 72, -108), (s * 86, -110), (s * 94, -60), (s * 104, -6), (s * 112, 2), (s * 92, 3), (s * 86, -10), (s * 80, -56)]), [shade(iron, .18), shade(iron, -.28)], 2.6)
    ob(g, O(0, -182, 106, 20), [shade(bronze, .34), shade(bronze, -.05)], 2.8)        # miệng
    inner = O(0, -182, 94, 15.6)
    fill(g, inner, ['#221a12', '#4c3e2a'])
    if n > .02:
        dy = 12 * (1 - n)
        with g.clip(inner):
            fill(g, O(0, -181 + dy, 92, 14.6), ['#e9dfc4', '#cbbd97'])
            rnd = _rnd('cháo')
            for i in range(9):                                                     # bọt sôi phồng rồi vỡ
                x, y, p, sp = rnd.uniform(-70, 70), rnd.uniform(-7, 7), rnd.random(), rnd.uniform(.5, .9)
                q = (g.t * sp + p) % 1.
                if k > .15 and q < .8:
                    r = 3 + 8 * q
                    g.ellipse(x, -181 + dy + y, r, r * .55, '#f7f0dc', outline='#a8986f', width=1.3, shade_k=0, alpha=.95 * (1 if q < .66 else (.8 - q) / .14))
            for x, y in ((-46, 3), (22, -5), (52, 4), (-10, 7)):                       # cọng rau dại
                g.curve([(x, -182 + dy + y), (x + 6, -185 + dy + y), (x + 13, -182 + dy + y)], 2.6, '#7c8a4a', .9)
    if muoi:
        sw = 2.2 * math.sin(g.t * 1.1) * (k > 0)
        with g.at(34, -182, rot=sw):
            timber(g, [(0, 4), (52, -96)], 9, 7, c='#a77c4c')
            g.line([(-4, 2), (48.5, -98)], 2, '#3b2818')
            g.line([(4, 6), (55.5, -94)], 2, '#3b2818')
            g.ellipse(52, -97, 5, 5, '#a77c4c', width=2)
            if n > .02:
                g.ellipse(0, 4 + 12 * (1 - n), 13, 4, '#f2e9d2', outline='#a8986f', width=1.4, shade_k=0)
    if k:
        steam(g, -8, -196, 120, 52, a=.24 * (.4 + .6 * k) * (n > .02), n=7, sp=.17, key='nồi cháo', sway=22)
    for i in range(max(0, bat)):                                                    # bát gốm úp chồng chờ phát
        y = -i * 13
        _cyl(g, S([(138, y - 26), (143, y - 12), (154, y - 1), (176, y - 1), (187, y - 12), (192, y - 26)]), ('#9a7a58', '#a88763', '#8c6f50')[i % 3], 2.2)
        if i == bat - 1:
            ob(g, O(165, y - 26, 27, 6), ['#5a442f', '#7d6245'], 2.2)
    if bat:
        contact(g, 165, 1, 30, 4, .34)


@asset('HC-PRP-023', 'Xe kéo tay bánh gỗ', era='CQ', basis='xe hai bánh nan hoa dày, khái quát từ xe tải và di vật bánh xe Chiến Quốc–Tần; đẩy kéo bằng người', w=520, h=230)
def xe_keo(g, hang=2, nang=0., lan=0.):
    """Đầu càng quay về +x. nang: 0 càng gác xuống đất … 1 nâng ngang tay người kéo; lan: quãng đã lăn (px) cho bánh quay; hang: 0 trống, 1 chiếu cuộn, 2 thêm bao thóc và hũ."""
    r, ax = 78., -52.
    th = lerp(15.2, -2.5, clamp(nang))
    rot = math.degrees(lan / r) + 7
    c = '#8f6b43'
    contact(g, ax, 0, 118, 9, .34)
    if nang < .15:
        contact(g, 250, 0, 26, 4, .34)
    with g.at(ax + 12, -r - 4):                                                     # bánh xa
        wheel(g, 0, 4, r * .97, shade(c, -.38), 18, rim=.11, hub=.17, rot=rot + 9, iron=None)
    with g.at(ax, -r, rot=th):
        for s in (0, 1):                                                          # hai càng
            y = -4 - s * 9
            timber(g, [(-168 + s * 8, y - 12), (318 - s * 6, y - 12)], 13, 9, c=shade(c, -.28 * s), grain=.3)
            g.line([(-168 + s * 8, y - 5.5), (318 - s * 6, y - 7.5)], 2.2, shade(c, -.72))
            g.line([(-168 + s * 8, y - 18.5), (318 - s * 6, y - 16.5)], 2.2, shade(c, -.72))
        _cyl(g, R(300, -30, 9, 26, 3), shade(c, .1), 2.2)                            # tay ngang buộc dây
        for q in range(4):
            g.line([(262 + q * 5, -10), (264 + q * 5, -24)], 3.4, '#c2a56c')
        ob(g, L([(-172, -30), (118, -30), (118, -20), (-172, -20)]), [shade(c, .22), shade(c, -.12)], 2.4, kind='go', rot=90)
        if hang >= 1:                                                             # hàng trên sàn xe
            if hang >= 2:
                for x, w, h, cc, q in ((-112, 116, 74, '#b9a078', -2), (-14, 104, 66, '#a98f68', 3)):
                    with g.at(x, -30, rot=q):
                        b = S([(-w * .48, 0), (-w * .52, -h * .4), (-w * .40, -h * .88), (-w * .1, -h * .98), (w * .28, -h * .96), (w * .50, -h * .56), (w * .48, 0)])
                        ob(g, b, [shade(cc, .18), shade(cc, -.28)], 2.6, kind='min', a=.36, scale=.8)
                        for u in (-.22, .06, .30):
                            g.curve([(w * u, -h * .9), (w * u * 1.3 + 4, -h * .5), (w * u * 1.2, -4)], 2.4, shade(cc, -.45), .5)
                        g.line([(-w * .38, -h * .9), (w * .3, -h * .97)], 2.6, shade(cc, -.6), .6)
                _patch(g, [(-136, -70), (-108, -74), (-104, -50), (-132, -46)], '#8b7a5e', '#efe1bd')
                with g.at(66, -30):                                               # hũ sành
                    _cyl(g, S([(-17, 0), (-28, -22), (-24, -42), (-13, -52), (-14, -60), (14, -60), (13, -52), (24, -42), (28, -22), (17, 0)]), '#7a5a44', 2.4)
                    ob(g, S([(-17, -58), (-14, -70), (0, -74), (14, -70), (17, -58), (0, -55)]), ['#c5b48c', '#93825c'], 2.2, kind='min')
                    g.line([(-15, -58), (15, -58)], 3.2, '#8a6a3c')
            mx, my = (-64, -112) if hang >= 2 else (-40, -44)                          # chiếu cuộn
            with g.at(mx, my, rot=1.5):
                _cyl_h(g, -80, 80, 0, 14, '#c5aa6c', key='chiếu xe')
            if hang >= 2:                                                        # dây chằng qua hàng
                for x in (-128, -18):
                    g.curve([(x - 6, -26), (x - 3, -92), (x + 2, -128), (x + 8, -100), (x + 14, -28)], 3.6, '#7d6238')
        for x in (-160, -98, -36, 26, 88):                                          # cọc và thanh chắn thành xe
            plank(g, x - 4, -62, 8, 40, shade(c, .04), 2, rot=0)
        timber(g, [(-168, -60), (96, -60)], 8, c=shade(c, .1))
        g.c.drawPath(R(-168, -64, 264, 8, 1), g.stroke_paint(shade(c, -.7), 2.2))
    with g.at(ax, -r):                                                            # bánh gần
        wheel(g, 0, 0, r, c, 18, rim=.12, hub=.19, rot=rot, iron=None)
        q = math.radians(rot + 80)                                                # nan gãy bó dây
        for u in (.46, .52, .58):
            x, y = r * u * math.cos(q), r * u * math.sin(q)
            g.line([(x - 7 * math.sin(q), y + 7 * math.cos(q)), (x + 7 * math.sin(q), y - 7 * math.cos(q))], 3.4, '#d0b57c')
        g.ellipse(0, 0, 6, 6, '#8b8b80', width=2)


def _cyl_h(g, x0, x1, y, r, c, key='cuộn', tie='#7a4a34'):
    """Cuộn chiếu/chăn nằm ngang, đầu cuộn xoắn ốc bên phải; y là trục."""
    q = R(x0, y - r, x1 - x0, 2 * r, r * .5)
    ob(g, q, [shade(c, .26), c, shade(c, -.42)], 2.4, (0, y - r), (0, y + r), kind='go', a=.32, scale=.5)
    rnd = _rnd(key)
    for _ in range(4):
        yy = y + rnd.uniform(-.6, .7) * r
        g.line([(x0 + 5, yy), (x1 - 9, yy + rnd.uniform(-1, 1))], 1.4, shade(c, -.45), .6)
    ob(g, O(x1 - 1, y, r * .46, r), [shade(c, .1), shade(c, -.25)], 2.2)
    for k in (.66, .36):
        g.c.drawPath(O(x1 - 1, y, r * .46 * k, r * k), g.stroke_paint(shade(c, -.55), 1.8))
    if tie:
        for u in (.2, .72):
            x = lerp(x0, x1, u)
            g.curve([(x, y - r - .6), (x + 4, y), (x, y + r + .6)], 4.6, shade(tie, -.4))
            g.curve([(x, y - r - .6), (x + 4, y), (x, y + r + .6)], 2.4, shade(tie, .2))


@asset('HC-PRP-024', 'Trống canh trên giá gỗ', era='CQ', basis='trống tang gỗ bịt da đóng đinh tre, treo giá hai trụ; dựng khái quát từ tranh khắc và đồ sơn Chiến Quốc', w=330, h=344)
def trong_canh(g, danh=(), dui=True):
    """Mặt trống cao ngang ngực (tâm y=-186, bán kính 84). danh: các mốc giây (theo g.t của đạo cụ) có tiếng dùi, mặt da rung và trống lắc rồi tắt dần; dui: đôi dùi treo trụ phải."""
    amp = sum(math.exp(-5. * (g.t - q)) for q in danh if 0 <= g.t - q < 2.)
    ph = min((g.t - q for q in danh if g.t >= q), default=0.)
    red, wood = '#8e3324', '#6f4c30'
    for x in (-128, 128):
        contact(g, x, 0, 52, 7, .34)
    timber(g, [(-128, -40), (128, -40)], 14, c=shade(wood, -.15))                     # giằng dưới
    g.c.drawPath(R(-128, -47, 256, 14, 2), g.stroke_paint(shade(wood, -.72), 2.4))
    for x in (-128, 128):                                                          # chân đế và trụ
        ob(g, S([(x - 50, 1), (x - 46, -12), (x - 16, -22), (x + 16, -22), (x + 46, -12), (x + 50, 1)]), [shade(wood, .10), shade(wood, -.32)], 2.6, kind='go', rot=90)
        timber(g, [(x, -16), (x, -318)], 19, 16, c=wood)
        g.c.drawPath(L([(x - 9.5, -16), (x + 9.5, -16), (x + 8, -318), (x - 8, -318)]), g.stroke_paint(shade(wood, -.72), 2.4))
        for y in (-60, -296):
            g.rect(x - 12, y - 6, 24, 12, red, width=2.2, r=2)
            g.line([(x - 9, y - 2.6), (x + 9, y - 2.6)], 1.8, '#d9a24a', .9)
    beam = S([(-172, -334), (-160, -322), (-120, -312), (0, -310), (120, -312), (160, -322), (172, -334), (168, -314), (128, -296), (0, -294), (-128, -296), (-168, -314)])
    ob(g, beam, [shade(red, .18), shade(red, -.24)], 2.8, kind='go', rot=90, a=.25)    # xà đầu cong vẽ mây
    g.curve([(-150, -314), (-120, -305), (0, -303), (120, -305), (150, -314)], 2.4, '#dba850', .9)
    with g.at(0, -302, rot=1.6 * amp * math.sin(ph * 22)):
        for s in (-1, 1):                                                          # dây treo
            rope(g, (s * 40 + 14, 6), (s * 56 + 16, 46), 7, '#a8895a')
        body = S([(-14, 26), (28, 23), (68, 36), (95, 70), (102, 116), (95, 162), (68, 196), (28, 209), (-14, 206), (-58, 172), (-74, 116), (-58, 60)])
        ob(g, body, [shade(red, .22), red, shade(red, -.46)], 2.8, (0, 24), (0, 208), kind='go', a=.26, scale=.6)
        with g.clip(body):
            fill(g, R(40, 20, 70, 200), [('#1a0c0c', 0.), ('#1a0c0c', .5)], (40, 0), (104, 0))
            for y in (62, 116, 170):                                                # vân mây vẽ vàng
                g.curve([(56, y + 12), (70, y + 2), (82, y + 6), (80, y + 14), (72, y + 12)], 3, '#d9a24a', .75)
                g.curve([(66, y - 14), (80, y - 16), (88, y - 8)], 3, '#d9a24a', .6)
        g.c.drawPath(O(-14, 116, 84, 91), g.paint(shade(red, -.35)))
        g.c.drawPath(O(-14, 116, 84, 91), g.stroke_paint(shade(red, -.75), 2.8))
        face = O(-16, 116, 78, 85)
        skin = '#dcc79c'
        fill(g, face, [shade(skin, .20), skin, shade(skin, -.24)], (-70, 40), (50, 196))
        tex(g, face, 'dat', .7, .34, 'Overlay')
        g.glow(-16, 120, 48, g.shift('#8a6436'), .42, 'SrcOver')                       # chỗ da mòn vì dùi
        for a in range(3):
            g.c.drawPath(O(-16, 116, 66 - a * 25, 72 - a * 27), g.stroke_paint('#a78a58', 1.6, .34))
        if amp > .02:                                                              # da rung: vòng loang
            for i in range(3):
                u = (ph * 2.4 + i / 3) % 1
                g.c.drawPath(O(-16 + 3 * math.sin(ph * 60), 116, 78 * u, 85 * u), g.stroke_paint('#fff6dc', 3.4, .65 * amp * (1 - u)))
        g.c.drawPath(face, g.stroke_paint(shade(skin, -.6), 2.4))
        for i in range(26):                                                        # đinh tre quanh mép
            a = i / 26 * TAU
            g.ellipse(-15 + 80.5 * math.cos(a), 116 + 87.5 * math.sin(a), 3.5, 3.7, '#e2b765', outline='#4a2516', width=1.3, shade_k=0)
        g.curve([(-60, 64), (-56, 74), (-62, 84), (-58, 92)], 2.2, '#8b6d42', .8)       # vết rạn khâu lại
        for y in (68, 76, 85):
            g.line([(-65, y), (-54, y + 1)], 2, '#5d4426', .9)
    if dui:                                                                        # đôi dùi quấn vải
        _rod(g, (136, -240), (160, -240), 5, '#8a6844')
        for i, x in enumerate((146, 154)):
            with g.at(x, -238, rot=(-3 if i else 3) + 1.4 * math.sin(g.t * 1.2 + i)):
                g.curve([(0, -2), (-3, 8), (0, 18)], 2.4, '#b79a63')
                timber(g, [(0, 14), (0, 92)], 7, c='#b08a58')
                g.c.drawPath(R(-3.5, 14, 7, 78, 2), g.stroke_paint('#3b2818', 2))
                ob(g, O(0, 98, 9.5, 14), ['#c9b48c', '#8f774e'], 2.2, kind='min')
                g.line([(-8, 90), (8, 91)], 2.4, '#7a3a2a')


# ================================================================ Trung cổ châu Âu
def _ox(g, buoc=0., c='#a9764a'):
    """Bò kéo nhìn ngang, đầu về +x, vai ở x≈70; gốc ở mặt đất dưới bụng. buoc: pha bước (vòng)."""
    br = 1.2 * math.sin(g.t * 1.7)
    dark = shade(c, -.36)

    def leg(x, front, ph, far):
        a = math.sin(TAU * (buoc + ph)) if buoc else 0.
        up = max(0., math.cos(TAU * (buoc + ph))) if buoc else 0.
        cc = shade(c, -.30 if far else -.04)
        dx = 24 * a
        hx, hy = x + dx, -11 - 11 * up
        if front:
            pts = [(x, -122), (x + 2 + dx * .45, -62 - 6 * up), (hx, hy)]
        else:
            pts = [(x + 4, -126), (x - 10 + dx * .4, -64 - 5 * up), (hx, hy)]
        path = tube(pts, 34 if not front else 28, 13)
        ob(g, path, [shade(cc, .12), shade(cc, -.22)], 2.6)
        ob(g, L([(hx - 8, hy - 1), (hx + 8, hy - 1), (hx + 11, hy + 11), (hx - 9, hy + 11)]), ['#4a3d34', '#241d1a'], 2.2)
        g.line([(hx - 7, hy - 5), (hx + 7, hy - 5)], 5, '#e2d2b4', .85)
    sw = 6 * math.sin(g.t * 1.3)
    g.curve([(-122, -176), (-140, -150), (-142 + sw * .5, -112), (-138 + sw, -76)], 7.5, shade(c, -.72))    # đuôi
    g.curve([(-122, -176), (-140, -150), (-142 + sw * .5, -112), (-138 + sw, -76)], 4, c)
    ob(g, S([(-138 + sw, -82), (-147 + sw, -62), (-138 + sw * 1.2, -40), (-129 + sw, -62)]), ['#4d3626', '#2c1f18'], 2)
    leg(-74, False, .5, True)
    leg(88, True, 0., True)
    body = S([(-126, -152), (-120, -184), (-88, -196), (-30, -188 - br * .4), (26, -192), (62, -208), (94, -196), (106, -150), (92, -108), (46, -86 + br), (-20, -78 + br), (-78, -90), (-116, -116)])
    nod = 2.2 * math.sin(g.t * .9)
    neck = S([(-40, -26), (-10, -31), (16, -34), (48, -28), (62, 0), (44, 22), (28, 44), (12, 74), (-6, 78), (-24, 44), (-50, 10)])
    m = skia.Matrix()
    m.preTranslate(92, -178)
    m.preRotate(nod)
    neck.transform(m)
    ob(g, skia.Op(body, neck, skia.PathOp.kUnion_PathOp), [shade(c, .26), c, shade(c, -.40)], 3, (0, -210), (0, -80), kind='min', a=.2)
    leg(-98, False, 0., False)
    leg(68, True, .5, False)
    with g.clip(body):
        g.poly([(-60, -200), (-20, -200), (-6, -160), (-30, -128), (-62, -146)], '#e6d6b8', outline=False, smooth=True, shade_k=0, alpha=.92)       # mảng lông trắng
        g.curve([(-90, -178), (-98, -150), (-90, -124)], 3, dark, .6)                  # hông, sườn
        for x in (6, 24, 42):
            g.curve([(x, -160), (x + 5, -132), (x, -108)], 2.4, dark, .32)
        g.curve([(64, -178), (52, -150), (60, -118)], 3, dark, .55)
    with g.at(92, -178, rot=nod):                                                   # yếm, đầu
        g.curve([(-18, -8), (-26, 24), (-14, 58)], 3, dark, .5)
        g.curve([(20, 26), (12, 48), (2, 66)], 2.4, dark, .5)
        g.curve([(46, -30), (40, -52), (54, -66), (62, -64)], 9.5, '#4a3a2a')              # sừng xa
        g.curve([(46, -30), (40, -52), (54, -66), (62, -64)], 5.6, '#b9a684')
        chew = 1.6 * math.sin(g.t * 4.2)
        ob(g, S([(48, 10), (74, 22 + chew), (96, 40 + chew), (106, 44 + chew), (104, 34), (80, 8)]), [shade(c, -.05), shade(c, -.4)], 2.4)          # hàm dưới
        head = S([(30, -26), (48, -36), (72, -28), (98, 6), (118, 26), (116, 40), (100, 41), (76, 26), (50, 18), (34, 4)])
        ob(g, head, [shade(c, .28), c, shade(c, -.26)], 2.8, (60, -36), (66, 40), kind='min', a=.2)
        ob(g, S([(100, 12), (116, 22), (121, 34), (112, 42), (98, 39), (94, 24)]), ['#e0c8a8', '#a88a6c'], 2.2)       # mõm
        g.ellipse(112, 28, 3.6, 2.6, '#2c1f1a', outline=False, shade_k=0, rot=40)
        g.poly([(56, -30), (70, -24), (84, -4), (72, -2), (60, -14)], '#e6d6b8', outline=False, smooth=True, shade_k=0)          # vệt trán
        g.ellipse(66, -5, 5.6, 5, '#1c1512', outline=False, shade_k=0)
        g.ellipse(64.6, -6.8, 1.8, 1.6, '#fff8e8', outline=False, shade_k=0)
        g.curve([(58, -12), (66, -13), (74, -7)], 2.6, dark)
        ear = 5 * math.sin(g.t * 2.3) * max(0., math.sin(g.t * .7))
        with g.at(38, -20, rot=ear):
            ob(g, S([(2, -4), (-16, -12), (-32, -6), (-26, 6), (-6, 8)]), [shade(c, .1), shade(c, -.3)], 2.4)
            g.poly([(-4, 0), (-16, -5), (-25, -2), (-15, 4)], '#d8ac94', outline=False, smooth=True, shade_k=0)
        g.curve([(50, -30), (52, -56), (70, -70), (80, -66)], 11, '#4a3a2a')               # sừng gần
        g.curve([(50, -30), (52, -56), (70, -70), (80, -66)], 6.8, '#dccaa4')
        g.line([(74, -70), (80, -66)], 5, '#5d4a34')
        g.curve([(62, 18), (76, 2), (92, -8)], 3.4, '#8d6f42')                           # dây mũi
        g.curve([(62, 18), (40, 8), (32, -12)], 3.4, '#8d6f42')


@asset('HC-PRP-037', 'Xe bò chở cỏ khô', era='MED', basis='xe hai bánh có thang chắn chở cỏ, bò kéo bằng ách gỗ; theo tranh lịch nông vụ cuối Trung cổ, dựng khái quát', w=800, h=362)
def xe_bo(g, co=1., bo=True, di=0.):
    """Đầu xe và bò quay về +x. co: 0 xe trống … 1 cỏ chất ngọn; bo: có bò (False: càng xe chống xuống nạng); di: quãng đã đi (px), quay bánh và bước chân bò khớp nhau."""
    r, ax, c = 92., -196., '#8a6844'
    k = clamp(co)
    rot = math.degrees(di / r)
    contact(g, ax, 0, 160, 10, .34)
    wheel(g, ax + 16, -r + 2, r * .95, shade(c, -.40), 10, rim=.17, hub=.2, rot=rot + 14, iron='#2f2a28')
    timber(g, [(-60, -112), (230 if bo else 196, -176 if bo else -120)], 13, 10, c=shade(c, -.2))       # càng xa
    if bo:
        contact(g, 208, 0, 128, 9, .34)
        with g.at(204, 0):
            _ox(g, di / 150. if di else 0.)
    if k > .02:                                                                    # đụn cỏ
        H = lerp(30, 178, k)
        hay = '#c9a557'
        base = -124
        out = [(-372, base + 6), (-392, base - H * .42), (-356, base - H * .80), (-286, base - H * 1.0), (-196, base - H * 1.06), (-110, base - H * .96), (-44, base - H * .72), (-14, base - H * .34), (-32, base + 6)]
        m = S(out)
        ob(g, m, [shade(hay, .22), hay, shade(hay, -.36)], 2.8, (0, base - H), (0, base + 6), kind='go', a=.5, scale=.7, rot=14)
        rnd = _rnd('cỏ khô')
        with g.clip(m):
            for i, (tone, w) in enumerate(((-.34, 2.4), (.34, 2.2), (-.18, 2.8), (.16, 1.8), (-.30, 1.7), (.30, 2.6))):    # gộp cọng cùng màu một lần vẽ
                blades = skia.Path()
                for _ in range(22):
                    x, y = rnd.uniform(-388, -20), base - H * rnd.uniform(-.03, 1.)
                    a, q = rnd.uniform(-.5, 1.1), rnd.uniform(14, 34)
                    blades.moveTo(x, y)
                    blades.quadTo(x + q * .5 * math.cos(a), y - q * .8 * math.sin(a) - 2, x + q * math.cos(a), y + q * .25)
                g.c.drawPath(blades, g.stroke_paint(shade(hay, tone), w, .85))
            for x0, x1 in ((-330, -300), (-200, -186), (-90, -110)):
                g.curve([(x0, base - H), (x1, base - H * .5), (x0 + 8, base)], 7, shade(hay, -.5), .20)
        _straw(g, -290, base - H * .97, 110, 26, 'tua a', hay, 14)
        _straw(g, -130, base - H * .92, 110, 24, 'tua b', hay, 12)
        for x, y, q in ((-392, -160, -1), (-388, -138, -1), (-18, -146, 1), (-24, -128, 1)):       # cọng rủ
            for j in range(4):
                g.curve([(x - q * 6, y - j * 5), (x + q * 9, y - j * 4 + 3), (x + q * (13 + j * 2), y + 16 + j * 5)], 2, shade(hay, .1 - j * .12), .95)
        if k > .5:
            g.curve([(-360, base + 2), (-300, base - H * .72), (-200, base - H * 1.09), (-100, base - H * .80), (-38, base + 2)], 5.4, '#5d4526')
            g.curve([(-360, base + 2), (-300, base - H * .72), (-200, base - H * 1.09), (-100, base - H * .80), (-38, base + 2)], 3, '#a58a57')
            with g.at(-296, base - H * .9, rot=-27):                                  # chĩa gỗ cắm trên ngọn
                timber(g, [(0, 40), (0, -96)], 7, c='#a98357')
                g.c.drawPath(R(-3.5, -96, 7, 136), g.stroke_paint('#3f2c1c', 2))
                g.ellipse(0, -97, 4.6, 4.6, '#a98357', width=2)
    for x in (-366, -298, -230, -162, -94, -26):                                     # thang chắn
        timber(g, [(x, -106), (x + (x + 196) * .10, -186)], 9, c=c)
        x1 = x + (x + 196) * .10
        g.line([(x - 4.5, -106), (x1 - 4.5, -186)], 2, shade(c, -.72))
        g.line([(x + 4.5, -106), (x1 + 4.5, -186)], 2, shade(c, -.72))
    for y, e in ((-176, 11), (-142, 6)):
        timber(g, [(-374 - e, y), (-18 + e, y)], 10, c=shade(c, .08))
        g.c.drawPath(R(-374 - e, y - 5, 356 + 2 * e, 10, 2), g.stroke_paint(shade(c, -.72), 2.2))
    ob(g, R(-380, -120, 370, 17, 2), [shade(c, .16), shade(c, -.24)], 2.8, kind='go', rot=90, a=.4)
    _dots(g, [(-366, -111), (-20, -111)], 4.4, 34, '#2e221a')
    tip = (252, -190) if bo else (204, -114)                                         # càng gần
    timber(g, [(-80, -104), tip], 15, 11, c=c)
    g.line([(-80, -111.5), (tip[0], tip[1] - 5.5)], 2.4, shade(c, -.72))
    g.line([(-80, -96.5), (tip[0], tip[1] + 5.5)], 2.4, shade(c, -.72))
    if bo:                                                                         # ách
        for q, w in ((shade(c, -.72), 17), (shade(c, .06), 12)):
            g.curve([(246, -214), (262, -222), (282, -218), (294, -206)], w, q)
        g.curve([(254, -216), (244, -166), (262, -124), (282, -132)], 9, '#3c2c1f')
        g.curve([(254, -216), (244, -166), (262, -124), (282, -132)], 5, '#b08a58')
        rope(g, (252, -194), (262, -218), 5)
    else:                                                                          # nạng chống càng
        timber(g, [(176, -112), (182, 0)], 11, c=shade(c, -.1))
        g.line([(170.5, -112), (176.5, 0)], 2, shade(c, -.72))
        g.line([(181.5, -112), (187.5, 0)], 2, shade(c, -.72))
        contact(g, 182, 0, 16, 3, .34)
    wheel(g, ax, -r, r, c, 10, rim=.18, hub=.22, rot=rot, iron='#3d3836')
    for i in range(10):                                                            # đinh vành sắt
        a = math.radians(rot + 18 + i * 36)
        g.ellipse(ax + r * .91 * math.cos(a), -r + r * .91 * math.sin(a), 2.6, 2.6, '#2b2624', outline=False, shade_k=0)


@asset('HC-PRP-038', 'Giếng đá có tay quay', era='MED', basis='giếng làng thành đá tròn, tời gỗ tay quay, mái ván; dựng khái quát', w=336, h=410)
def gieng_da(g, quay=0., xo=1., mai=True):
    """Thành giếng cao 96. quay: số vòng tay quay đã quay (thực); xo: vị trí xô, 0 chìm trong lòng giếng … 1 kéo lên trên miệng; mai: có mái ván."""
    stone, wood = '#9b958a', '#7b5d40'
    contact(g, 0, 0, 142, 11, .34)
    top, rx, ry = -96, 118, 21
    for x in (-98, 98):                                                            # hai trụ sau miệng
        timber(g, [(x, -86), (x, -312)], 18, c=wood)
        g.c.drawPath(R(x - 9, -312, 18, 226), g.stroke_paint(shade(wood, -.72), 2.6))
    if mai:
        for x, s in ((-98, 1), (98, -1)):
            timber(g, [(x, -262), (x + s * 38, -304)], 10, c=shade(wood, -.12))
            g.line([(x, -256), (x + s * 40, -299)], 2, shade(wood, -.72))
    ax_y = -226                                                                    # tời
    for q, w in ((shade(wood, -.72), 33), (shade(wood, .06), 28)):
        g.line([(-84, ax_y), (84, ax_y)], w, q, cap='butt')
    fill(g, R(-84, ax_y - 14, 168, 28), [(shade(wood, .4), .55), (shade(wood, .1), 0.), (shade(wood, -.6), .6)], stops=[0, .4, 1])
    for x in (-84, 84):
        g.rect(x - 5, ax_y - 20, 10, 40, '#55524e', width=2.2, r=2)
    a = TAU * quay
    for i in range(9):                                                             # dây quấn
        x = -34 + i * 8.4
        g.curve([(x, ax_y - 15), (x + 5, ax_y), (x + 2, ax_y + 15)], 6.4, '#5d4a2c')
        g.curve([(x, ax_y - 15), (x + 5, ax_y), (x + 2, ax_y + 15)], 4, ('#c0a26a', '#ae9058')[i % 2])
    _rod(g, (107, ax_y), (138, ax_y), 7, '#6a6864')                                    # tay quay: trục ngang, tay đòn nhìn nghiêng dài ngắn theo góc
    cy = ax_y + 46 * math.cos(a)
    _rod(g, (138, ax_y), (138 + 7 * math.sin(a), cy), 8, '#6a6864')
    _cyl_grip(g, 138 + 7 * math.sin(a), cy)
    # miệng giếng
    ob(g, O(0, top, rx, ry), [shade(stone, .10), shade(stone, -.18)], 2.8, kind='dat')
    hole = O(0, top + 1, rx - 25, ry - 5.4)
    fill(g, hole, ['#0f1214', '#23292b'])
    u = clamp(xo)
    yb = lerp(top + 96, top - 34, u)                                                 # đáy xô
    sw = 2.4 * math.sin(g.t * 1.25) * (.4 + .6 * u)
    under = skia.Path()
    under.addRect(skia.Rect.MakeLTRB(-rx, -400, rx, top + 1))
    under = skia.Op(under, hole, skia.PathOp.kUnion_PathOp)
    with g.clip(under):
        with g.at(0, ax_y + 8, rot=sw):
            L_ = yb - ax_y - 8
            g.line([(0, 0), (0, L_ - 62)], 6, '#4b3a22')
            g.line([(0, 0), (0, L_ - 62)], 3.4, '#c0a26a')
            g.curve([(-25, L_ - 40), (-20, L_ - 58), (0, L_ - 66), (20, L_ - 58), (25, L_ - 40)], 4.6, '#3f3c39')
            pail = L([(-27, L_ - 42), (27, L_ - 42), (22, L_), (-22, L_)])
            _cyl(g, pail, '#94704a', 2.6, kind='go', a=.4)
            for q in (-14, -4, 6, 15):
                g.line([(q, L_ - 41), (q * .84, L_)], 1.6, '#4a3524', .8)
            for y in (L_ - 32, L_ - 9):
                g.line([(-25.4 + (y - L_ + 42) * .1, y), (25.4 - (y - L_ + 42) * .1, y)], 4.6, '#55524e', cap='butt')
            ob(g, O(0, L_ - 42, 27, 5), ['#3a4b52', '#7fa0a6'], 2.2)
            if u > .55:                                                            # nước nhỏ giọt
                for i in range(3):
                    q = (g.t * 1.1 + i / 3) % 1
                    g.ellipse(-12 + i * 11, L_ + 4 + 70 * q * q, 1.9, 3., '#b9d6da', outline=False, shade_k=0, alpha=.85 * (1 - q))
    if u < .55:                                                                    # xô chìm vào bóng tối lòng giếng
        fill(g, hole, [('#0f1214', .78 * (1 - u / .55)), ('#0f1214', .55 * (1 - u / .55))])
    front = skia.Path()
    front.moveTo(-rx, top)
    front.cubicTo(-rx + 6, top + ry * 1.32, rx - 6, top + ry * 1.32, rx, top)
    front.lineTo(rx + 6, -5)
    front.cubicTo(rx - 20, 11, -rx + 20, 11, -rx - 6, -5)
    front.close()
    rubble(g, -rx - 8, rx + 8, top - 2, 12, stone, 46, 'đá giếng', front)
    fill(g, front, [('#1a1614', .30), ('#fff4dc', .10), ('#1a1614', 0.), ('#1a1614', .55)] if g.light.dx <= 0 else [('#1a1614', .55), ('#1a1614', 0.), ('#fff4dc', .10), ('#1a1614', .30)], (-rx, 0), (rx, 0), [0, .3, .6, 1])
    g.c.drawPath(front, g.stroke_paint(shade(stone, -.72), 2.8))
    lip = skia.Op(O(0, top, rx, ry), O(0, top + 1, rx - 25, ry - 5.4), skia.PathOp.kDifference_PathOp)
    lipf = skia.Op(lip, R(-rx - 2, top, 2 * rx + 4, 60), skia.PathOp.kIntersect_PathOp)
    fill(g, lipf, [shade(stone, .26), shade(stone, .06)])
    tex(g, lipf, 'dat', .8, .3)
    for q in (-92, -56, -16, 28, 66, 98):
        y0 = top + (ry - 5) * math.sqrt(max(0, 1 - (q * .8 / (rx - 25)) ** 2)) if abs(q * .8) < rx - 25 else top
        y1 = top + ry * math.sqrt(max(0, 1 - (q / rx) ** 2))
        g.line([(q * .8, y0), (q, y1)], 2, shade(stone, -.6), .8)
    with g.clip(R(-rx, top + 2, 2 * rx, 40)):
        g.c.drawPath(hole, g.stroke_paint(shade(stone, -.7), 1.8, .6))
    rnd = _rnd('rêu')
    for _ in range(26):                                                            # rêu và cỏ chân giếng
        x = rnd.choice((-1, 1)) * rnd.uniform(40, 112)
        g.ellipse(x, rnd.uniform(-26, 2), rnd.uniform(4, 10), rnd.uniform(2, 5), shade('#6f7f45', rnd.uniform(-.3, .2)), outline=False, shade_k=0, alpha=.75)
    for x0, x1 in ((-140, -98), (92, 142)):
        for _ in range(12):
            x, h = rnd.uniform(x0, x1), rnd.uniform(10, 26)
            q = rnd.uniform(-7, 7)
            g.curve([(x, 5), (x + q * .4, 5 - h * .6), (x + q, 5 - h)], 2.6, shade('#6f7f45', rnd.uniform(-.35, .25)))
    if mai:                                                                        # mái ván lợp hai dốc, nhìn mặt trước
        ry0, ry1 = -384, -300
        ob(g, L([(-122, ry0), (122, ry0), (160, ry1), (-160, ry1)]), ['#8b6f50', '#5f4833'], 2.8)
        rnd = _rnd('ván mái')
        for j in range(4):
            v0, v1 = j / 4, min(1.03, (j + 1.12) / 4)
            n = 11 + j
            for i in range(n):
                a0, a1 = i / n, (i + 1) / n
                x0, x1 = lerp(-122, -160, v0), lerp(-122, -160, v1)
                y0, y1 = lerp(ry0, ry1, v0), lerp(ry0, ry1, v1) + rnd.uniform(-1.5, 3)
                cc = shade('#8d7150', rnd.uniform(-.24, .20))
                q = L([(lerp(x0, -x0, a0) + .8, y0), (lerp(x0, -x0, a1) - .8, y0), (lerp(x1, -x1, a1) - .8, y1), (lerp(x1, -x1, a0) + .8, y1)])
                if j == 2 and i == 8:
                    g.c.drawPath(q, g.paint('#3b2c20'))
                    continue
                fill(g, q, [shade(cc, -.16), shade(cc, .12)])
                g.line([(lerp(x1, -x1, a0) + .8, y1), (lerp(x1, -x1, a1) - .8, y1)], 2, '#2f2219', .85, cap='butt')
        tex(g, L([(-122, ry0), (122, ry0), (160, ry1), (-160, ry1)]), 'go', .6, .34)
        plank(g, -128, ry0 - 9, 256, 14, '#7b5d40')
        g.ellipse(-70, -326, 22, 6, '#6f7f45', outline=False, shade_k=0, alpha=.6)
        g.ellipse(-54, -338, 14, 5, '#7f8f50', outline=False, shade_k=0, alpha=.6)


def _cyl_grip(g, x, y):
    ob(g, R(x - 2, y - 7, 30, 14, 5), ['#c29766', '#a57c4e', '#6e4f30'], 2.4, (0, y - 7), (0, y + 7), kind='go', rot=90)


# ================================================================ ga trú ẩn giả tưởng
AMBER = '#ffb14a'


@contextmanager
def _raw(g):
    """Tạm bỏ nhuộm môi trường cho phần tự phát sáng: with _raw(g): ..."""
    keep, g.tint = g.tint, None
    try:
        yield
    finally:
        g.tint = keep


def _nhay(t, k=1.):
    """Đèn khẩn cấp chập chờn nhẹ: gần 1, thỉnh thoảng sụt một nhịp ngắn."""
    dip = max(0., math.sin(t * .9 + .4) * math.sin(t * 2.3)) ** 8
    return 1 - k * (.05 + .05 * math.sin(t * 7.1) + .55 * dip * (.5 + .5 * math.sin(t * 31)))


def giac_day(g, giac):
    """Chỗ nối dây bên trái máy: 1 đang nối, 0 rời; 'cho' phích đang trong tay; 'rut' và 'cam' diễn theo g.t (rút ra rồi rơi, chờ rồi cắm). Trả về mức đang nối 0..1.
    Điểm tay cầm phích so với gốc: nối (-150, 84); vừa rút, chờ cắm (-184, 104)."""
    home, out, rest = (-150., 84.), (-184., 104.), (-196., 168.)
    t = g.t
    if giac == 'cho':
        x, y, on, rot = out[0] + 2 * math.sin(t * 5), out[1] + 1.5 * math.sin(t * 7), 0., -8.
    elif giac == 'rut':
        q, fall = ease(t / .16), clamp((t - .75) / .34)
        x, y = lerp(home[0], out[0], q), lerp(home[1], out[1], q)
        x, y, on, rot = lerp(x, rest[0], fall), lerp(y, rest[1], fall * fall), 1. - q, -8 * q + 98 * fall + (14 * math.sin((t - 1.09) * 7) * math.exp(-(t - 1.09) * 2.2) if t > 1.09 else 0)
    elif giac == 'cam':
        q = ease((t - .9) / .28)
        x, y, on, rot = lerp(out[0], home[0], q) + (2 * math.sin(t * 9) if t < .9 else 0), lerp(out[1], home[1], q), q, -8 * (1 - q)
    else:
        on = clamp(giac)
        x, y, rot = (home[0], home[1], 0.) if on > .5 else (rest[0], rest[1], 90 + 2 * math.sin(t * 1.7))
    ink, vo = '#1b1613', '#d9742c'
    treo = clamp(rot / 90.)                                                                       # phích thả rơi: treo ở đầu dây, chấu chúc xuống
    clip = (-262., 40.)
    a = math.radians(rot)
    tail = x - 20 * math.cos(a), y - 20 * math.sin(a)
    for w, col in ((9., ink), (5.6, '#c8b27a')):                                                 # dây từ tủ sang, qua kẹp tường, tới phích
        g.c.drawPath(S([(-430, -520), (-442, -300), (-424, -60), (-376, 44), (-304, 34), clip], False), g.stroke_paint(col, w))
        g.c.drawPath(S([clip, (lerp((clip[0] + tail[0]) / 2 - 6, tail[0] - 12, treo), lerp(max(clip[1], tail[1]) + 26 * (1 - .5 * on), (clip[1] + tail[1]) / 2 - 16, treo)), tail], False), g.stroke_paint(col, w))
        g.c.drawPath(S([(-96, 84), (-70, 92), (-52, 104), (-34, 88)], False), g.stroke_paint(col, w))
    ob(g, R(clip[0] - 8, clip[1] - 9, 16, 18, 3), ['#8d9599', '#4d5659'], 2.)
    ob(g, R(-128, 71, 34, 26, 5), [shade(vo, .16), shade(vo, -.24)], 2.6)                         # ổ cắm, dính về phía máy
    g.rect(-128, 75, 5, 18, '#2a2420', width=1.2, r=1)
    with g.at(x, y, rot=rot):
        for yy in (-5, 5):
            g.rect(18, yy - 2, 14, 4, '#e6dfc6', width=1.2, r=1)                               # hai chân phích
        ob(g, R(-20, -12, 38, 24, 5), [shade('#efe4c4', .1), shade('#efe4c4', -.24)], 2.6)
        g.line([(-10, -7), (-10, 7)], 2., '#8d8060')
        g.line([(-3, -7), (-3, 7)], 2., '#8d8060')
    if giac in ('rut', 'cam'):                                                                   # lóe rất ngắn lúc rời hoặc chạm
        s = t - (.05 if giac == 'rut' else 1.12)
        if 0 < s < .16:
            g.glow(-126, 84, 74, '#bfe6ff', .8 * (1 - s / .16))
            for i in range(5):
                r = math.radians(200 + i * 38)
                g.line([(-126 + 9 * math.cos(r), 84 + 9 * math.sin(r)), (-126 + 27 * math.cos(r), 84 + 27 * math.sin(r))], 2.4, '#eaf7ff', 1 - s / .16)
    return on


def can_dien(g, can, x=100., y=25.):
    """Cần gạt dãy đèn trên vách cạnh máy: 1 gạt lên (giữ cho dãy đèn sáng), 0 hạ xuống; 'ha' hạ dần theo g.t. Điểm tay nắm: (x, y - 34 * mức)."""
    v = 1 - 2 * ease((g.t - .2) / .9) if can == 'ha' else 2 * clamp(can) - 1
    ob(g, R(x - 21, y - 50, 42, 100, 5), ['#6d777a', '#3b4447'], 2.6)
    ob(g, R(x - 6, y - 40, 12, 80, 4), ['#171c1e', '#2a3235'], 1.6)
    tip = x, y - 34 * v
    g.limb([(x, y), tip], 9, 8, '#aab3b4')
    g.ellipse(tip[0], tip[1], 11, 9, '#c0432f', width=2.4)
    g.ellipse(x, y - 58, 4.6, 4.6, '#ffcf73' if v > 0 else '#4a4030', outline='#1d2426', width=1.6, shade_k=0)
    if v > 0:
        g.glow(x, y - 58, 26, '#ffc66b', .5 * v)


@asset('HC-PRP-025', 'Máy thoại bảo trì quay số gắn tường', era='WW3', basis='hư cấu: máy thoại nội bộ đường hầm kiểu cũ, cùng hình học với bối cảnh HC-BG-020/022', w=196, h=262)
def may_thoai(g, ong=True, rung=0., lat=False, quay=0., day=True, c='#3c464a', cao=None, giac=None, can=None):
    """GỐC Ở TÂM MÁY (thân 116x176, treo ngang ngực: đặt y ≈ sàn - 215). Trùng khít máy vẽ sẵn trong HC-BG-020/022 (mark 'ong'), dùng khi tắt máy của phông hoặc cho vách khác.
    ong: ống nghe còn treo (False: đã nhấc, dây do HC-PRP-026 lo); rung: 0..1 máy đang reo (rung và đèn nháy theo t);
    lat: ống nghe treo bên phải; quay: 0..1 đĩa số quay tới chốt; day: dây xoắn; cao: tự vẽ cột đứng cao chừng này nếu không có vách;
    giac: chỗ nối dây bên trái máy (xem giac_day); can: cần gạt dãy đèn bên phải máy (xem can_dien)."""
    k = clamp(rung)
    if giac is not None:
        giac_day(g, giac)
    if can is not None:
        can_dien(g, can)
    ring = k * (1. if g.t % 3. < 1.4 else 0.)                                          # reo từng hồi
    if cao:
        contact(g, 0, cao, 46, 6, .34)
        _cyl(g, R(-9, -100, 18, cao + 98, 2), '#5d686b', 2.4)
        ob(g, L([(-34, cao), (34, cao), (24, cao - 10), (-24, cao - 10)]), ['#6b7679', '#434c4f'], 2.4)
    for x in (24, 38):                                                             # ống luồn dây lên trần
        _cyl(g, R(x - 5, -128, 10, 44, 2), '#7d8788', 2.)
        g.rect(x - 8, -112, 16, 6, '#5a6466', width=1.6, r=1)
    ob(g, R(-70, -100, 140, 196, 8), [shade('#69767a', .12), shade('#69767a', -.22)], 2.6, kind='xuoc', a=.4)     # tấm đế
    for x in (-62, 62):
        for y in (-92, 88):
            g.ellipse(x, y, 3.8, 3.8, '#a9b1b0', outline='#2d3538', width=1.4, shade_k=0)
            g.line([(x - 2.4, y - 1.6), (x + 2.4, y + 1.6)], 1.4, '#2d3538')
    with g.at(1.2 * ring * math.sin(g.t * 71), .8 * ring * math.sin(g.t * 63 + 1)):
        wall_phone(g, 0, 0, 1., c, False, ring, lat)
        s = -1 if lat else 1
        g.c.drawPath(R(-58, -90, 116, 176, 12), g.stroke_paint(shade(c, -.72), 2.8))      # viền mực cho nổi khỏi vách
        g.c.drawPath(R(-46, -78, 92, 44, 6), g.stroke_paint(shade(c, -.6), 1.6, .8))
        g.line([(-50, -86), (50, -86)], 2.4, shade(c, .5), .55)
        with g.at(6 * s, 18, rot=-300 * clamp(quay) * s):                               # vành quay có lỗ và chốt
            for i in range(10):
                a = math.radians(-60 + i * 30)
                g.ellipse(29 * math.cos(a) * s, 29 * math.sin(a), 5.8, 5.8, '#262d30', outline='#f0ecdc', width=1.5, shade_k=0)
        g.line([(6 * s + 34 * s, 36), (6 * s + 22 * s, 32)], 4, '#8d9599')
        g.line([(6 * s - 8, 18), (6 * s + 8, 18)], 1.8, '#5b564c', .7)
        if ong:
            with g.at(-68 * s, -6, rot=(-90 + 1.6 * ring) * s, scale=1.4 * s, sy=1.4):              # cùng một ống nghe với HC-PRP-026, chỉ to hơn vì còn trên máy
                than_ong(g)
        g.poly([(18 * s, 58), (44 * s, 54), (46 * s, 84), (20 * s, 87)], '#e6dcc0', width=1.6)       # mẩu giấy dán: giờ thay ca, chữ nguệch ngoạc
        for i in range(3):
            g.line([(23 * s, 65 + i * 6.5), ((40 - i * 4) * s, 62.5 + i * 6.5)], 1.8, '#5b5a66', .85)
        g.line([(30 * s, 54), (37 * s, 59)], 5, '#cfc8a4', .9, cap='butt')
        g.curve([(-50 * s, -28), (-44 * s, -10), (-52 * s, 14)], 2.4, shade(c, .42), .5)       # sơn xước
        if day and ong:                                                            # dây xoắn từ đáy máy về đuôi ống nghe
            coil(g, (-34 * s, 88), (-66 * s, 52), sag=58., turns=22, r=4.6)
        if ring > .1:
            for i in range(2):                                                    # vạch rung hai bên
                for q in (-1, 1):
                    r = 104 + i * 15 + 4 * math.sin(g.t * 20)
                    g.c.drawPath(S([(q * r * .93, -96), (q * r, -76), (q * r * .95, -56)], False), g.stroke_paint('#ffd08a', 3.4, .75 * ring * (1 - i * .35)))


@asset('HC-PRP-029', 'Lều vải nhỏ và chiếu cuộn', era='WW3', basis='hư cấu: lều chữ A tự khâu từ vải bạt trong ga trú ẩn', w=420, h=236)
def leu(g, mo=.8, den=True, cuon=True, c='#6f8a7c'):
    """mo: 0 vạt cửa buông kín … 1 vén hết; den: đèn nhỏ bên trong lều (ấm, thở nhẹ); cuon: chiếu cuộn và đôi dép trước lều; c: màu bạt."""
    contact(g, 0, 0, 176, 9, .34)
    k = clamp(mo)
    apex, lb, rb, ridge, rr = (-54, -212), (-172, 0), (72, 0), (104, -186), (188, -4)
    for a, b in (((-54, -212), (-206, 4)), ((104, -186), (212, 2))):                      # dây chằng và cọc
        g.line([a, b], 4.4, '#2b2a28', .9)
        g.line([a, b], 2.2, '#c9bb94')
        ob(g, L([(b[0] - 6, b[1] - 8), (b[0] + 6, b[1] - 8), (b[0] + 4, b[1] + 3), (b[0] - 4, b[1] + 3)]), ['#8b9294', '#4d5456'], 1.8)
    side = L([apex, ridge, rr, rb])                                               # mái bên, chạy lùi về sau
    ob(g, side, [shade(c, -.06), shade(c, -.40)], 2.8, kind='min', a=.34)
    with g.clip(side):
        for u in (.24, .5, .76):                                                    # đường may và nếp trũng
            a = (lerp(apex[0], ridge[0], u), lerp(apex[1], ridge[1], u))
            b = (lerp(rb[0], rr[0], u), lerp(rb[1], rr[1], u))
            g.curve([a, ((a[0] + b[0]) / 2 - 7, (a[1] + b[1]) / 2 + 7), b], 3, shade(c, -.55), .55)
        g.poly([(24, -164), (80, -156), (118, -70), (58, -74)], '#8d7a5e', width=2)            # tấm vải vá khác màu
        _dash(g, [(30, -158), (76, -151), (110, -76), (62, -80), (30, -158)], 1.8, 5, 5, '#e6d9b8', .8)
        g.poly([(128, -64), (166, -54), (178, -22), (138, -26)], '#5e6f86', width=2)
        _dash(g, [(132, -59), (162, -51), (171, -27), (141, -31), (132, -59)], 1.8, 5, 5, '#e6d9b8', .8)
    g.curve([apex, (24, -196), ridge], 4.4, shade(c, -.6))
    front = L([apex, rb, lb])                                                    # mặt trước: lòng lều
    glow = (.86 + .06 * math.sin(g.t * 2.1) + .04 * math.sin(g.t * 5.3)) if den else 0.
    fill(g, front, ['#241f22', '#352c2c'])
    if den:
        with g.clip(front):
            with _raw(g):
                fill(g, front, [mix('#241f22', '#e39a4a', .55 * glow), mix('#241f22', '#c77a34', .8 * glow)])
            g.glow(-30, -78, 130, '#ffbe6a', .6 * glow)
            g.line([(-52, -200), (-46, -112)], 2.4, '#5b3a1e')                        # đèn lồng treo xà
            with _raw(g):
                g.ellipse(-46, -98, 11, 15, '#ffe2a0', outline='#6b431f', width=2.2, shade_k=0)
    with g.clip(front):                                                          # chăn gối trong lều
        ob(g, S([(-140, 4), (-132, -20), (-88, -30), (-20, -26), (34, -22), (52, 4)]), ['#a8674f', '#6b3d33'], 2.2, kind='min')
        ob(g, S([(-134, -14), (-126, -34), (-96, -38), (-80, -26), (-92, -14)]), ['#e3dac4', '#b0a68e'], 2.2)
        for x in (-50, -14, 20):
            g.curve([(x, -27), (x + 7, -12), (x + 3, 2)], 2.2, '#4e2b25', .6)
    spread = lerp(.02, .62, k)
    for s, corner in ((-1, lb), (1, rb)):                                          # hai vạt cửa, vén bằng dây buộc
        foot = (lerp(-50, corner[0], spread + .30 * k), 0)
        tie = (lerp(apex[0], corner[0], .60), lerp(apex[1], corner[1], .60))
        inn = (lerp(-51, tie[0] - s * 18, k), lerp(-96, tie[1] + 4, k))
        path = skia.Path()
        path.moveTo(*apex)
        path.quadTo(lerp(apex[0], inn[0], .5) - s * 6 * k, lerp(apex[1], inn[1], .55), *inn)
        path.quadTo(inn[0] + s * 10 * k, lerp(inn[1], 0, .55), *foot)
        path.lineTo(*corner)
        path.close()
        ob(g, path, [shade(c, .26), shade(c, -.12)], 2.8, kind='min', a=.34)
        with g.clip(path):
            for u in (.35, .7):
                q = (lerp(inn[0], tie[0], u), lerp(inn[1], tie[1], u))
                g.curve([(lerp(apex[0], q[0], .3), lerp(apex[1], q[1], .3)), q, (lerp(foot[0], corner[0], u), 0)], 2.6, shade(c, -.45), .5)
            if den:
                g.glow(lerp(foot[0], -50, .4), -70, 90, '#ffbe6a', .22 * glow)
        if k > .3:
            g.line([(inn[0] - s * 3, inn[1] - 2), (tie[0], tie[1])], 4.6, '#c9bb94')
            _knot(g, inn[0] + s * 2, inn[1], .7, '#c9bb94')
    g.line([(-54, -226), (-54, -206)], 9, '#2b2a28')                                  # đầu cọc lều
    g.line([(-54, -226), (-54, -206)], 5, '#a58255')
    for x, y, q in ((-90, -146, -28), (12, -110, 32)):                                # kẹp phơi đồ thay khóa
        with g.at(x, y, rot=q):
            g.rect(-3.4, -9, 6.8, 19, '#c98f4e', width=1.6, r=1)
    if den:
        g.glow(-50, 2, 150, '#ffb45e', .22 * glow, sy=.14)
    if cuon:
        contact(g, 128, 6, 66, 5, .34)
        _cyl_h(g, 72, 186, -13, 18, '#c0a468', key='chiếu lều', tie='#6b7f8a')
        for i, x in enumerate((-128, -98)):                                          # đôi dép
            with g.at(x, 6, rot=-4 + i * 9):
                ob(g, S([(-14, 0), (-12, -5), (10, -6), (15, -1), (10, 3), (-10, 3)]), ['#4f6d86', '#334a5e'], 2)
                g.curve([(-2, -5), (4, -13), (11, -4)], 3.6, '#d0b88a')


@asset('HC-PRP-030', 'Đèn khẩn cấp chân đứng màu hổ phách', era='WW3', basis='hư cấu: đèn pin công trường ba chân, chụp lưới, hộp ắc quy', w=236, h=338)
def den_khan(g, sang=1., nhay=1., xoay=0.):
    """sang: 0 tắt … 1 sáng; nhay: mức chập chờn (0 đứng yên); xoay: độ ngẩng/cúi của chụp (-25..25). Quầng sáng loang quanh đầu đèn và vũng sáng dưới sàn là phần cộng sáng, không tính vào khổ."""
    p = clamp(sang) * _nhay(g.t, clamp(nhay))
    contact(g, 0, 0, 92, 8, .34)
    if p > .02:
        g.glow(0, 4, 230, AMBER, .30 * p, sy=.15)
    met = '#7a8386'
    _rod(g, (0, -132), (12, -14), 7, shade(met, -.25))                                # chân sau
    ob(g, S([(6, -16), (19, -16), (21, -8), (6, -8)]), ['#33383a', '#1f2324'], 1.8)
    _cyl(g, R(-6, -238, 12, 116, 2), met, 2.4)                                        # cột rút
    _cyl(g, R(-9, -196, 18, 16, 3), '#4d5558', 2.2)
    _rod(g, (9, -188), (24, -188), 4, '#4d5558')
    g.ellipse(26, -188, 6, 6, '#c9702e', width=2)
    for s in (-1, 1):                                                              # hai chân trước và thanh giằng
        _rod(g, (0, -134), (s * 78, -5), 8.5, met)
        _rod(g, (0, -74), (s * 43, -63), 4, shade(met, -.1))
        ob(g, S([(s * 72, -10), (s * 86, -10), (s * 91, 0), (s * 70, 1)]), ['#3c4244', '#202426'], 2)
    _cyl(g, R(-10, -146, 20, 20, 4), '#4d5558', 2.4)
    ob(g, R(-32, -40, 58, 40, 5), ['#c98a35', '#8a5a20'], 2.6, kind='xuoc', a=.35)          # hộp ắc quy
    ob(g, R(-35, -48, 64, 11, 3), ['#4a5153', '#2c3133'], 2.4)
    g.curve([(-18, -48), (-14, -61), (8, -61), (12, -48)], 5, '#2c3133')
    with g.clip(R(-32, -40, 58, 40, 5)):
        for i in range(5):                                                        # vạch cảnh báo phai
            x = -36 + i * 17
            g.line([(x, -2), (x + 13, -14)], 6, '#2c2a26', .75, cap='butt')
    with _raw(g):
        g.ellipse(14, -28, 3.6, 3.6, mix('#3a2a1c', '#ffcf70', p), outline='#2b1c10', width=1.4, shade_k=0)
    g.curve([(24, -30), (62, -14), (40, -120), (8, -170), (22, -230), (16, -262)], 5.4, '#15181a')     # cáp
    g.curve([(24, -30), (62, -14), (40, -120), (8, -170), (22, -230), (16, -262)], 2.2, '#4a5153', .8)
    with g.at(0, -272, rot=clamp(xoay, -25, 25)):
        g.curve([(-46, 4), (-46, 36), (0, 38), (46, 36), (46, 4)], 9, shade(met, -.7))     # càng chữ U
        g.curve([(-46, 4), (-46, 36), (0, 38), (46, 36), (46, 4)], 5, met)
        ob(g, R(-52, -46, 104, 74, 13), ['#565f62', '#2f3638'], 3)                      # hộp đèn
        for i in range(6):                                                        # cánh tản nhiệt trên lưng
            g.rect(-38 + i * 14, -53, 7, 9, '#3f4749', width=1.6, r=1)
        lens = R(-43, -37, 86, 56, 8)
        fill(g, lens, ['#6b5636', '#4a3a26'])
        with _raw(g):
            fill(g, lens, [('#ffd27a', p), ('#f08f26', p)])
            if p > .05:
                fill(g, O(0, -9, 26, 17), ['#fff2c8', '#ffd98c'], a=min(1., p), blur=6)
        for x in range(-28, 29, 14):                                               # kính sọc và lưới thép
            g.line([(x, -35), (x, 17)], 1.8, '#8a5418', .5)
        for y in (-22, -9, 4):
            g.line([(-44, y), (44, y)], 3.6, '#2a2f31')
            g.line([(-44, y - 1), (44, y - 1)], 1.2, '#8f999b', .8)
        for x in (-22, 22):
            g.line([(x, -38), (x, 20)], 3.6, '#2a2f31')
        g.c.drawPath(lens, g.stroke_paint('#1c2022', 3))
        g.poly([(24, -37), (43, -37), (43, -20)], '#c9bfa6', outline=False, shade_k=0, alpha=.5)      # góc kính dán băng
        for s in (-1, 1):
            g.ellipse(s * 52, 0, 7, 7, '#c9702e', width=2)
        g.line([(-42, -43), (42, -43)], 2, '#a9b1b0', .7)
    if p > .02:
        g.glow(0, -281, 190, AMBER, .38 * p)
        g.glow(0, -281, 64, '#ffe0a0', .35 * p)


@asset('HC-PRP-031', 'Toa tàu điện đứng im, cửa mở', era='WW3', basis='hư cấu: toa tàu điện ngầm hình hộp, không theo hãng hay thành phố nào', w=910, h=560)
def toa_tau(g, dai=1.3, mo=1., den=0., gam=False, c='#8fa0a3'):
    """GỐC Ở NGƯỠNG CỬA (giữa cửa đầu tiên, đúng mặt sân ga); toa cao 520 phía trên gốc. Đặt vào HC-BG-019 tại (960, 806) với z âm.
    dai: số khoang 700 px (mỗi khoang một cửa đôi, hai ô kính); 1.3 (một cửa, 910 px) để xem thử, cảnh ga rộng dùng 3..5 cho tàu tràn khung. mo: 0 cửa đóng … 1 mở hết;
    den: 0 toa tối … 1 đèn trong toa sáng; gam: vẽ gầm và bánh dưới ngưỡng (khi thấy cả đường ray)."""
    W = 700.
    half = max(1., dai) * W / 2
    H, k, p = 520., clamp(mo), clamp(den)
    n = int(math.ceil((half - 130) / W))
    doors = [i * W for i in range(-n, n + 1) if abs(i * W) + 130 < half]
    if not gam:
        fill(g, R(-half + 8, -3, 2 * half - 16, 7), [('#0a0d10', .85), ('#0a0d10', .25)])
    else:
        fill(g, R(-half + 20, 0, 2 * half - 40, 46), ['#23292c', '#12161a'])
        for i in doors:
            for q in (-205, 205):
                if abs(i + q) + 90 > half:
                    continue
                g.rect(i + q - 84, 20, 168, 34, '#2f373b', width=2.4, r=6)
                for u in (-54, 54):
                    _cyl(g, O(i + q + u, 62, 32, 32), '#565e61', 2.4)
                    g.ellipse(i + q + u, 62, 10, 10, '#7d8688', width=2)
    body = skia.Path()
    body.moveTo(-half, 0)
    body.lineTo(-half, -H + 66)
    body.cubicTo(-half, -H + 22, -half + 18, -H, -half + 60, -H)
    body.lineTo(half - 60, -H)
    body.cubicTo(half - 18, -H, half, -H + 22, half, -H + 66)
    body.lineTo(half, 0)
    body.close()
    ends = [-half, *doors, half]
    glass = []                                                                    # (x0, x1, có băng dán) của các ô kính giữa hai cửa
    for i, x in enumerate(ends[:-1]):
        x0, x1 = x + (166 if i else 34), ends[i + 1] - (166 if i + 1 < len(ends) - 1 else 34)
        m = max(1, round((x1 - x0) / 190))
        glass += [(x0 + (x1 - x0) * q / m + 9, x0 + (x1 - x0) * (q + 1) / m - 9, (i + q) % 3 == 1) for q in range(m) if (x1 - x0) / m > 64]
    skin = cut(body, *[R(x0, -418, x1 - x0, 202, 16) for x0, x1, _ in glass], *[R(d - 84 - 76 * k, -432, 168 + 152 * k, 432) for d in doors])      # chỗ sẽ bị kính và cửa che thì khỏi tô
    fill(g, skin, [shade(c, -.18), shade(c, .16), c, shade(c, -.30)], (0, -H), (0, 0), [0, .14, .55, 1])
    tex(g, skin, 'xuoc', 1.3, .34, 'Overlay')
    with g.clip(body):
        fill(g, R(-half, -H, 2 * half, 50), [shade(c, -.42), shade(c, -.16)])             # mái
        g.line([(-half, -H + 50), (half, -H + 50)], 3.4, shade(c, -.6))
        fill(g, R(-half, -146, 2 * half, 40), ['#c08a3c', '#99682a'])                     # dải màu tuyến phai
        g.line([(-half, -148), (half, -148)], 2.6, '#e6dcc4', .75)
        g.line([(-half, -104), (half, -104)], 2.6, '#e6dcc4', .75)
        for y in (-84, -66, -48, -30):                                               # gân sườn
            g.line([(-half, y), (half, y)], 2.6, shade(c, -.42), .7)
            g.line([(-half, y + 2.6), (half, y + 2.6)], 1.4, shade(c, .42), .5)
        rnd = _rnd('toa')
        for _ in range(int(9 * dai)):                                               # vệt nước bẩn, xước
            x, y, h = rnd.uniform(-half, half), rnd.uniform(-H + 52, -250), rnd.uniform(40, 150)
            g.curve([(x, y), (x + 3, y + h * .5), (x + 1, y + h)], rnd.uniform(3, 7), '#3a4446', .16)
        for x in range(int(-half) + 50, int(half), 116):                              # khe thoát gió mái
            for q in range(3):
                g.line([(x, -H + 18 + q * 9), (x + 54, -H + 18 + q * 9)], 3, shade(c, -.62), .8)
    g.c.drawPath(body, g.stroke_paint(shade(c, -.74), 3.2))
    dark, lit = '#141b20', '#c9a469'

    def interior(q, seat):
        """Lòng toa qua ô cửa: vách, ghế, tay vịn; sáng theo den."""
        b = q.getBounds()
        fill(g, q, [mix(dark, '#7d6a4c', p * .8), mix('#222b30', lit, p * .8)])
        with g.clip(q):
            if seat:
                for i in range(8):
                    x = b.left() - 20 + i * 62
                    ob(g, S([(x, -196), (x + 5, -252), (x + 45, -252), (x + 50, -196)]), [mix('#2c4650', '#4f7a80', p), mix('#1d2f37', '#38585e', p)], 1.8)
            g.line([(b.left(), -400), (b.right(), -400)], 4, mix('#4b565b', '#d9d2bc', p))
            for i in range(9):                                                      # quai nắm lặng im
                x = b.left() + 18 + i * 40
                g.line([(x, -400), (x, -376)], 2.6, mix('#4b565b', '#e5dcc2', p))
                g.c.drawPath(O(x, -368, 7, 8), g.stroke_paint(mix('#59656a', '#efe6cc', p), 2.8))
            if p:
                g.glow((b.left() + b.right()) / 2, b.top(), 240, '#ffdf9e', .40 * p)

    for x0, x1, dan in glass:
        win = R(x0, -418, x1 - x0, 202, 16)
        interior(win, True)
        with g.clip(win):                                                     # phản chiếu hắt chéo
            w = x1 - x0
            g.poly([(x0 + w * .12, -418), (x0 + w * .38, -418), (x0 + w * .12, -216), (x0 - w * .14, -216)], '#dfeaea', outline=False, shade_k=0, alpha=.13)
            g.poly([(x0 + w * .48, -418), (x0 + w * .56, -418), (x0 + w * .30, -216), (x0 + w * .22, -216)], '#dfeaea', outline=False, shade_k=0, alpha=.10)
        g.c.drawPath(win, g.stroke_paint('#1d2529', 7))
        g.c.drawPath(win, g.stroke_paint(shade(c, .22), 2.2, .7))
        if dan:                                                    # một ô nứt dán băng
            for u, v in (((x0 + 22, -392), (x0 + 62, -340)), ((x0 + 64, -392), (x0 + 20, -340))):
                g.line([u, v], 9, '#d5cdb4', .85, cap='butt')
    for d in doors:                                                               # cửa đôi trượt
        hole = R(d - 84, -432, 168, 432, 8)
        interior(hole, False)
        with g.clip(hole):
            fill(g, L([(d - 84, 0), (d + 84, 0), (d + 66, -40), (d - 66, -40)]), [mix('#39444a', '#a08a62', p), mix('#262f34', '#6f6046', p)])      # sàn toa
            ob(g, R(d - 70, -118, 140, 78, 4), [mix('#2c4650', '#4f7a80', p), mix('#1b2b32', '#35545a', p)], 2)             # ghế dài bên kia
            ob(g, R(d - 70, -206, 140, 70, 8), [mix('#2f4a54', '#567f84', p), mix('#22363e', '#3d5f64', p)], 2)
            far = R(d - 62, -372, 124, 140, 10)
            fill(g, far, ['#0b1013', '#1a2226'])
            g.c.drawPath(far, g.stroke_paint('#0e1417', 4))
            for x in (d - 34,):                                                   # cột tay vịn
                g.line([(x, -432), (x, -22)], 7, '#141a1d')
                g.line([(x, -432), (x, -22)], 4, mix('#8b979a', '#efe6cc', p))
            fill(g, L([(d - 60, 0), (d + 60, 0), (d + 34, -36), (d - 40, -36)]), [(AMBER, .20), (AMBER, .0)], (0, 0), (0, -36))       # ánh ga hắt vào
        off = lerp(0, 76, k)
        with g.clip(R(d - 168, -440, 336, 442)):
            for s in (-1, 1):
                x0 = d + (0 if s > 0 else -84) + s * off
                leaf = R(x0, -432, 84, 432, 3)
                fill(g, leaf, [shade(c, .06), shade(c, .20), shade(c, -.24)], stops=[0, .3, 1])
                fill(g, R(x0, -146, 84, 40), ['#c08a3c', '#99682a'])
                win = R(x0 + 15, -400, 54, 176, 10)
                fill(g, win, [mix('#1a2328', '#8a7450', p * .8), mix('#2a353a', '#b8965e', p * .8)])
                g.poly([(x0 + 24, -400), (x0 + 42, -400), (x0 + 24, -280), (x0 + 15, -280)], '#dfeaea', outline=False, shade_k=0, alpha=.16)
                g.c.drawPath(win, g.stroke_paint('#1d2529', 5))
                g.c.drawPath(leaf, g.stroke_paint(shade(c, -.74), 2.8))
                e = x0 + (3 if s > 0 else 81)                                         # gioăng cao su
                g.line([(e, -430), (e, -2)], 5, '#15191b')
        g.c.drawPath(hole, g.stroke_paint(shade(c, -.74), 3.4))
        for s in (-1, 1):                                                          # tay nắm đứng ngoài cửa, đèn cửa
            _rod(g, (d + s * 176, -300), (d + s * 176, -190), 5, '#c9c3ae') if k < .5 else None
        with _raw(g):
            g.ellipse(d, -450, 8, 6, mix('#4a3524', '#ffb14a', max(p, .55 + .35 * math.sin(g.t * 2.2)) if k > .05 else .1), outline='#20180f', width=1.8, shade_k=0)
        fill(g, R(d - 92, -9, 184, 9, 1), ['#d8b04c', '#9a7424'])                         # ngưỡng cửa vàng
        g.line([(d - 92, -9), (d + 92, -9)], 1.8, '#3b2d12')
    for s in (-1, 1):                                                              # đầu toa: đèn và móc nối
        g.rect(s * half - (12 if s > 0 else 0), -96, 12, 26, '#a5523c', width=2, r=3)


@asset('HC-PRP-032', 'Ghế băng sân ga', era='WW3', basis='hư cấu: ghế thép dập lỗ của ga ngầm, một nan đã thay bằng gỗ', w=404, h=172)
def ghe_ga(g, chan=True, tui=True):
    """Mặt ghế cao 88, dài 388, ngồi được ba người (x ≈ -124, 0, 124). chan: chăn gấp để đầu trái; tui: túi vải dưới gầm."""
    met = '#6f8489'
    contact(g, 0, 0, 176, 8, .34)
    for x in (-134, 134):                                                          # chân gang chữ T
        ob(g, S([(x - 30, 1), (x - 26, -9), (x - 8, -16), (x - 7, -70), (x + 7, -70), (x + 8, -16), (x + 26, -9), (x + 30, 1)]), ['#565f62', '#2d3436'], 2.6)
        for q in (-20, 20):
            g.ellipse(x + q, -4, 2.6, 2.6, '#a9b1b0', outline=False, shade_k=0)
        g.curve([(x - 5, -66), (x - 14, -92), (x - 12, -160)], 10, '#1f2527')                # tay đỡ lưng
        g.curve([(x - 5, -66), (x - 14, -92), (x - 12, -160)], 6, '#59646a')
    if tui:
        ob(g, S([(-54, 1), (-62, -22), (-50, -42), (-14, -46), (20, -40), (30, -20), (24, 1)]), ['#8a7352', '#564530'], 2.6, kind='min', a=.35)
        g.curve([(-40, -42), (-32, -60), (-4, -60), (2, -44)], 4.6, '#3f3222')
        g.line([(-46, -34), (16, -34)], 2.4, '#3f3222', .8)
        _patch(g, [(-10, -26), (12, -26), (12, -8), (-10, -8)], '#6d7f72')
    ob(g, R(-180, -80, 360, 12, 2), ['#454f52', '#272d2f'], 2.4)                         # dầm đỡ
    for y, h, cc in ((-172, 24, met), (-142, 24, met), (-112, 15, met)):                    # nan lưng
        path = R(-194, y, 388, h, 6)
        ob(g, path, [shade(cc, .24), shade(cc, -.22)], 2.6, kind='xuoc', a=.3)
        g.line([(-188, y + 3), (188, y + 3)], 1.8, shade(cc, .55), .6)
        if h > 20:
            for q in (y + 9, y + 16):
                _dots(g, [(-180, q), (182, q)], 4.2, 12, shade(cc, -.66), .9, 0 if q < y + 12 else 6)
    seat = L([(-186, -102), (186, -102), (198, -84), (-198, -84)])
    ob(g, seat, [shade(met, .06), shade(met, .28)], 2.4)
    for q in (-97, -92, -87):
        _dots(g, [(-184, q), (186, q)], 4, 13, shade(met, -.6), .8, 0 if q != -92 else 6.5)
    for a, b in ((-62, -66), (62, 66)):                                                # vạch chia chỗ
        g.line([(a, -101), (b, -85)], 3, shade(met, -.5), .8)
    plank(g, 66, -103, 122, 19, '#a97f4f')                                             # đoạn mặt ghế thay ván gỗ
    for x in (76, 178):
        g.ellipse(x, -93, 2.6, 2.6, '#33291f', outline=False, shade_k=0)
    ob(g, R(-198, -85, 396, 10, 4), [shade(met, .10), shade(met, -.35)], 2.6)
    for s in (-1, 1):                                                               # tay vịn
        g.curve([(s * 188, -76), (s * 198, -112), (s * 192, -126), (s * 166, -128)], 11, '#1f2527')
        g.curve([(s * 188, -76), (s * 198, -112), (s * 192, -126), (s * 166, -128)], 7, '#8f999b')
    if chan:                                                                       # chăn gấp vuông
        for i, (cc, w) in enumerate((('#8d5a4a', 84), ('#a4705a', 82), ('#8d5a4a', 80))):
            ob(g, R(-122 - w / 2, -100 - (i + 1) * 11, w, 12, 5), [shade(cc, .20), shade(cc, -.18)], 2.2, kind='min')
        for x in (-150, -142, -96):
            g.line([(x, -132), (x, -100)], 3.4, '#e0cda4', .65, cap='butt')


@asset('HC-PRP-033', 'Bếp cồn nhỏ và nồi canh', era='WW3', basis='hư cấu: bếp cồn gấp của người trú ẩn, đặt trên viên gạch lát', w=236, h=172)
def bep_con(g, lua=1., nap=.5, bat=2):
    """Miệng nồi cao 96. lua: 0 tắt … 1 cháy xanh đều; nap: 0 đậy kín … 1 mở hẳn (nắp gác bên); nắp khẽ rung khi sôi; bat: số bát (0..2). Chai cồn không nhãn đặt lùi bên trái."""
    k, m = clamp(lua), clamp(nap)
    contact(g, 0, 0, 104, 7, .34)
    ob(g, L([(-62, 3), (62, 3), (54, -9), (-54, -9)]), ['#b5b9b1', '#868c86'], 2.4, kind='dat')       # viên gạch lát kê
    g.line([(-20, -9), (-24, 3)], 2, '#5d625d', .7)
    ob(g, L([(-104, 0), (-76, 0), (-76, -46), (-82, -58), (-84, -72), (-96, -72), (-98, -58), (-104, -46)]), [('#a9c8c8', .75), ('#6f9294', .8)], 2.4, ink='#26383a')       # chai cồn vơi
    fill(g, R(-102, -24, 24, 22), [('#cfe6ea', .9), ('#92b8c0', .9)])
    g.rect(-98, -80, 16, 10, '#a5523c', width=2, r=2)
    g.line([(-99, -56), (-99, -8)], 2.4, '#eef6f4', .7)
    g.rect(-100, -40, 20, 12, '#e6dcc0', outline=False, shade_k=0, alpha=.85)
    for x0, x1 in ((-34, -44), (34, 44)):                                              # chân bếp gấp
        ob(g, L([(x0 - 4, -50), (x0 + 4, -50), (x1 + 4, -8), (x1 - 4, -8)]), ['#848d90', '#4a5254'], 2)
    _cyl(g, R(-24, -26, 48, 18, 3), '#a5803e', 2.2)                                       # cốc cồn đồng
    g.line([(-22, -20), (22, -20)], 1.8, '#5b431c', .7)
    if k:
        g.glow(0, -34, 76, '#4aa8ff', .42 * k)
        with _raw(g):
            for i in range(7):                                                     # lưỡi lửa xanh, chóp vàng
                x = -20 + i * 6.7
                h = k * (17 + 5 * math.sin(g.t * 11 + i * 2.1) + 3 * math.sin(g.t * 17 + i))
                q = skia.Path()
                q.moveTo(x - 4.4, -26)
                q.quadTo(x - 4.6, -26 - h * .55, x + 1.4 * math.sin(g.t * 8 + i), -26 - h)
                q.quadTo(x + 4.6, -26 - h * .55, x + 4.4, -26)
                q.close()
                fill(g, q, [('#bfe6ff', .95), ('#2f7bf0', .85)])
    ob(g, R(-50, -53, 100, 6, 2), ['#6b7477', '#3c4345'], 2)                             # vỉ đỡ
    pot = R(-43, -97, 86, 43, 9)
    _cyl(g, pot, '#c4573f', 2.8, hi=.34, lo=-.42)                                        # nồi tráng men đỏ
    with g.clip(pot):
        fill(g, R(-46, -70, 92, 20), [('#17120f', 0.), ('#17120f', .55)])
        g.ellipse(22, -72, 6, 4, '#24282a', outline=False, shade_k=0)
        g.ellipse(-28, -84, 3.4, 2.6, '#24282a', outline=False, shade_k=0)
    for s in (-1, 1):
        g.curve([(s * 42, -86), (s * 57, -88), (s * 57, -76), (s * 43, -75)], 7, '#2b1a16')
        g.curve([(s * 42, -86), (s * 57, -88), (s * 57, -76), (s * 43, -75)], 3.6, '#4a3a36')
    ob(g, O(0, -97, 43, 9), ['#efe8d8', '#c4bba6'], 2.4)
    if m > .04:
        fill(g, O(0, -96, 37, 6.8), ['#c08a45', '#9a662c'])                                # canh, rau, bọt
        with g.clip(O(0, -96, 37, 6.8)):
            for x, y in ((-20, -97), (6, -94), (22, -98)):
                g.ellipse(x, y, 5, 2.2, '#6f8f45', outline=False, shade_k=0)
            for i in range(5):
                q = (g.t * .8 + i * .37) % 1
                if k > .2:
                    g.ellipse(-26 + i * 13, -95 + (i % 2) * 3, 1 + 3 * q, .8 + 1.6 * q, '#f3dcae', outline=False, shade_k=0, alpha=.9 * (1 - q))
    jig = k * (1 - m) * .9 * abs(math.sin(g.t * 13)) * (.5 + .5 * math.sin(g.t * 2.7))
    with g.at(lerp(0, 40, ease(m)), lerp(-98, -104, m) - 2.4 * jig, rot=lerp(0, 34, ease(m)) + 2.4 * jig):         # nắp
        ob(g, S([(-44, 0), (-40, -8), (-18, -15), (18, -15), (40, -8), (44, 0), (0, 5)]), ['#d8745a', '#8f3a2a'], 2.4)
        g.ellipse(0, -19, 7, 5.4, '#2b2b2e', width=1.8)
        g.line([(-28, -8), (-8, -12)], 2.4, '#f4b8a2', .7)
    if k:
        steam(g, lerp(-26, -10, m), -104, 70, lerp(12, 24, m), a=.24 * k * (.5 + .5 * m), n=6, sp=.28, key='canh', sway=12)
    if bat >= 1:
        _bowl(g, 82, 0, 25, c='#d9d2bd', rim='#5d7f8a', soup='#b88442', day=.8)
        _spoon(g, 88, -22, -48, .8)
    if bat >= 2:
        _bowl(g, 118, 5, 21, c='#c9b08a', rim='#8a5a3a')


# ---- chữ số viết phấn: mỗi nét là một dãy điểm trong ô 0..1 (rộng) x 0..1 (cao, xuống dưới)
_SO = {'0': [[(.5, 0), (.1, .2), (.05, .6), (.4, 1), (.85, .75), (.9, .3), (.55, .02)]], '1': [[(.2, .25), (.55, 0), (.55, 1)]],
       '2': [[(.1, .25), (.4, 0), (.85, .2), (.7, .55), (.1, 1)], [(.1, 1), (.9, .97)]], '3': [[(.12, .1), (.6, 0), (.8, .25), (.42, .46)], [(.42, .46), (.88, .65), (.6, 1), (.1, .9)]],
       '4': [[(.65, 1), (.62, 0), (.08, .68)], [(.08, .68), (.95, .66)]], '5': [[(.85, .02), (.22, .03), (.16, .42)], [(.16, .42), (.7, .4), (.85, .72), (.5, 1), (.1, .92)]],
       '6': [[(.75, .02), (.25, .4), (.12, .78), (.45, 1), (.85, .78), (.6, .52), (.2, .66)]], '7': [[(.08, .03), (.9, .02)], [(.9, .02), (.55, .5), (.4, 1)]],
       '8': [[(.5, .46), (.15, .25), (.5, 0), (.82, .22), (.5, .46), (.1, .74), (.5, 1), (.9, .74), (.5, .46)]], '9': [[(.82, .3), (.45, .5), (.15, .28), (.45, 0), (.82, .3), (.75, .7), (.5, 1)]],
       ':': [[(.45, .28), (.5, .32)], [(.45, .74), (.5, .78)]], '-': [[(.1, .52), (.9, .5)]], '/': [[(.85, 0), (.15, 1)]]}


def _phan(g, s, x, y, h, c='#eef0e6', a=.92, w=None, key='phấn'):
    """Viết phấn: chuỗi số bằng nét tay hơi run; trả về x cuối. Chữ cái dùng nét gạch thay tên ga."""
    rnd = _rnd(key + s)
    w = w or h * .13
    for ch in s:
        ww = h * (.30 if ch == ':' else .56)
        for st in _SO.get(ch, []):
            pts = [(x + px * ww + rnd.uniform(-.5, .5), y + py * h + rnd.uniform(-.6, .6)) for px, py in st]
            (g.curve if len(pts) > 3 else g.line)(pts, w, c, a)
        x += ww + h * .17
    return x


@asset('HC-PRP-034', 'Cụm loa ga treo và bảng giờ tàu viết phấn', era='WW3', basis='hư cấu: loa nén và bảng phấn thay bảng điện tử đã tắt trong ga trú ẩn', w=384, h=560)
def loa_bang(g, gio=('05:40', '07:15', '--:--'), noi=0., xoa=1):
    """Giá thép chân đế đặt trên sàn, cao 545; loa treo xà ngang, bảng phấn ngang tầm mắt. gio: các dòng giờ (chỉ số, ':' và '-'); noi: 0..1 loa đang phát (rung, vòng âm); xoa: số thứ tự dòng (1..) bị xóa dở, 0 là không."""
    met, k = '#5f6b6f', clamp(noi)
    for x in (-150, 150):
        contact(g, x, 0, 46, 6, .34)
        ob(g, S([(x - 44, 1), (x - 38, -8), (x - 12, -14), (x + 12, -14), (x + 38, -8), (x + 44, 1)]), ['#565f62', '#2d3436'], 2.6)
        _cyl(g, R(x - 7, -520, 14, 508), met, 2.6)
        for y in (-40, -470):
            _cyl(g, R(x - 10, y - 7, 20, 14, 3), shade(met, -.12), 2.2)
    _cyl(g, R(-9, -541, 18, 24, 3), met, 2.2)
    ob(g, R(-188, -528, 376, 15, 4), [shade(met, .3), met, shade(met, -.4)], 2.6)                # xà
    g.curve([(-150, -520), (-120, -500), (-60, -512), (0, -500), (62, -512), (120, -500), (150, -470), (158, -330), (157, -60)], 4.6, '#171b1d')         # dây loa buộc cột
    for y in (-420, -240, -110):
        g.rect(148, y, 16, 6, '#c9bb94', width=1.4, r=1)
    for s in (-1, 1):                                                              # hai loa nén miệng loe
        jig = k * 1.5 * math.sin(g.t * 47 + s)
        _rod(g, (s * 60, -514), (s * 60, -484), 6, '#7d8688')
        with g.at(s * 60 + jig, -466, rot=s * 6, scale=s * .94, sy=.94):
            _cyl(g, R(-34, -15, 26, 30, 6), '#4d575a', 2.4)                              # củ loa
            g.curve([(-22, -14), (-6, -28), (6, -12)], 5, '#2c3335')
            horn = S([(-10, -9), (8, -12), (30, -20), (52, -36), (60, -40), (60, 40), (52, 36), (30, 20), (8, 12), (-10, 9)])
            ob(g, horn, ['#c3cbc6', '#8d9894', '#59645f'], 2.8, (0, -38), (0, 38))
            ob(g, O(60, 0, 13, 40), ['#6b7672', '#a8b2ad'], 2.6)
            fill(g, O(61, 0, 8.6, 30), ['#1b2123', '#39433f'])
            ob(g, O(62, 0, 4.4, 11), ['#8d9894', '#4c5653'], 1.8)
            g.curve([(6, -9), (30, -15), (50, -28)], 3, '#eef2ee', .7)
            if s < 0:
                g.poly([(24, 6), (42, 12), (40, 26), (24, 17)], '#d5cdb4', width=1.6)         # miếng băng dán vết móp
            if k > .04:
                for i in range(3):
                    q = (g.t * 1.5 + i / 3) % 1
                    r = 26 + 52 * q
                    g.c.drawPath(S([(74 + r * .55, -r * .7), (74 + r * .85, 0), (74 + r * .55, r * .7)], False), g.stroke_paint('#ffe3ac', 3.6, .7 * k * (1 - q)))
    # bảng phấn
    x0, y0, w, h = -136, -404, 272, 214
    for x in (-96, 96):
        g.line([(x, -513), (x, y0 + 2)], 3.4, '#24292b')
        _dash(g, [(x, -513), (x, y0 + 2)], 2.6, 5, 4, '#9aa3a4')
    ob(g, R(x0 - 11, y0 - 11, w + 22, h + 22, 4), ['#a67d4e', '#74532f'], 2.8, kind='go', rot=90)
    brd = R(x0, y0, w, h)
    fill(g, brd, ['#2f4a42', '#243a35'])
    tex(g, brd, 'min', 1.8, .30, 'Overlay')
    with g.clip(brd):
        rnd = _rnd('bụi phấn')
        for _ in range(7):                                                         # vệt lau cũ
            x, y = rnd.uniform(x0, x0 + w), rnd.uniform(y0, y0 + h)
            g.curve([(x - 60, y), (x, y - 14), (x + 60, y + 6)], rnd.uniform(14, 26), '#cfdcd2', .05)
        g.text('GIỜ TÀU', 0, y0 + 40, 32, '#f0f1e6', .94, align='center')
        g.line([(x0 + 40, y0 + 52), (x0 + w - 42, y0 + 50)], 3, '#f0f1e6', .8)
        for i, s in enumerate(gio[:3]):
            y = y0 + 68 + i * 48
            half = i + 1 == xoa
            a = .92
            e = _phan(g, s, x0 + 18, y, 31, '#f4e2a0' if i == 0 else '#eef0e6', a, key=f'dòng{i}')
            rr = _rnd(f'tên ga{i}')                                                 # tên ga: nét chữ nối không đọc được
            x = e + 16
            for wd in range(2):
                ln = rr.uniform(34, 52)
                if x + ln > x0 + w - 12:
                    break
                pts = [(x + ln * u / 9, y + 17 + (rr.uniform(-9, -4) if u % 2 else rr.uniform(2, 8))) for u in range(10)]
                g.curve(pts, 2.8, '#eef0e6', .85)
                x += ln + 12
            if half:                                                              # tay áo quệt qua, còn mờ
                g.curve([(x0 + 60, y + 20), (x0 + 130, y + 10), (x0 + 230, y + 22)], 27, '#6f857b', .50)
                g.curve([(x0 + 76, y + 14), (x0 + 150, y + 22), (x0 + 236, y + 12)], 10, '#b9c8be', .20)
        g.line([(x0 + 14, y0 + h - 7), (x0 + 60, y0 + h - 8)], 2.4, '#eef0e6', .5)
    g.c.drawPath(brd, g.stroke_paint('#1a2622', 2.4))
    plank(g, x0 - 4, y0 + h + 9, w + 8, 9, '#8a653d')                                   # máng phấn, giẻ lau
    for x, cc, ln in ((-86, '#f4f2e8', 20), (-58, '#f0d98a', 13), (-38, '#f4f2e8', 9)):
        g.line([(x, y0 + h + 6), (x + ln, y0 + h + 6)], 6, shade(cc, -.55))
        g.line([(x, y0 + h + 6), (x + ln, y0 + h + 6)], 3.6, cc)
    _cloth(g, [(58, y0 + h + 4), (92, y0 + h + 1), (112, y0 + h + 6), (110, y0 + h + 34), (98, y0 + h + 27), (84, y0 + h + 40), (72, y0 + h + 28), (60, y0 + h + 22)], '#b9a58a')


def _vali(g, x, y, w, h, c, rot=0., dai=None, nhan=0, quai=True, goc=True):
    """Va li nhìn mặt trước nằm ngang, góc dưới giữa ở (x, y)."""
    with g.at(x, y, rot=rot):
        if quai:
            g.curve([(-15, -h), (-13, -h - 11), (13, -h - 11), (15, -h)], 7.6, shade(c, -.75))
            g.curve([(-15, -h), (-13, -h - 11), (13, -h - 11), (15, -h)], 4.2, shade(c, -.25))
        p = R(-w / 2, -h, w, h, 7)
        ob(g, p, [shade(c, .22), c, shade(c, -.30)], 2.8, kind='min', a=.3)
        g.line([(-w / 2 + 2, -h * .60), (w / 2 - 2, -h * .60)], 2.6, shade(c, -.6), .9)
        g.line([(-w / 2 + 3, -h * .60 - 3), (w / 2 - 3, -h * .60 - 3)], 1.6, shade(c, .5), .5)
        if goc:
            for s in (-1, 1):
                for v in (0, 1):
                    yy = -h if v else 0
                    q = 1 if v else -1
                    g.poly([(s * w / 2, yy), (s * (w / 2 - 17), yy), (s * w / 2, yy + q * 17)], shade(c, -.40), width=1.8, shade_k=0)
        for q in (-.27, .27):                                                      # khóa
            g.rect(w * q - 7, -h * .60 - 6, 14, 13, '#c0a562', width=1.8, r=2)
            g.line([(w * q, -h * .60), (w * q, -h * .60 + 4)], 2, '#4a3a18')
        if dai:
            for q in (-.38, .38):
                g.rect(w * q - 6, -h - 1, 12, h + 2, dai, width=2, r=1)
                g.rect(w * q - 7, -h * .40, 14, 11, '#c9c3ae', width=1.6, r=2)
        for i in range(nhan):                                                       # nhãn trống dán chéo, không chữ
            cc = ('#d8c69a', '#7f9b94', '#b8705a')[i % 3]
            with g.at(-w * .12 + i * w * .22, -h * .28, rot=(-14, 11, -5)[i % 3]):
                g.rect(-13, -8, 26, 16, cc, width=1.4, r=2)
                g.line([(-8, -2), (8, -2)], 1.6, shade(cc, -.5), .7)
                g.line([(-8, 3), (3, 3)], 1.6, shade(cc, -.5), .7)


@asset('HC-PRP-036', 'Va li, thùng và chăn chất đống', era='WW3', basis='hư cấu: hành lý mang vội của người trú ẩn, mọi nhãn để trống', w=390, h=292)
def dong_vali(g, tang=3):
    """tang: số lớp chất 1..3 (1 chỉ hàng đáy, 3 có chăn cuộn, ba lô con và chiếc ô trên ngọn)."""
    contact(g, 0, 0, 180, 9, .34)
    if tang >= 2:                                                                  # va li dựng đứng phía sau
        with g.at(120, 0, rot=4):
            ob(g, R(-42, -168, 84, 168, 8), ['#7c8f8a', '#4a5c58'], 2.8, kind='xuoc', a=.3)
            g.curve([(-14, -168), (-12, -181), (12, -181), (14, -168)], 7, '#24302d')
            g.line([(22, -166), (22, -3)], 2.6, '#2f3d3a', .9)
            for y in (-138, -40):
                g.rect(-43, y, 86, 11, '#a87a45', width=2, r=1)
                g.rect(-8, y - 2, 16, 15, '#c9c3ae', width=1.6, r=2)
    _vali(g, -92, 0, 178, 86, '#8a5a3c', dai='#5e4030', nhan=0)                           # hàng đáy
    with g.at(70, 0):                                                             # thùng các-tông dán băng
        ob(g, R(-64, -92, 128, 92, 2), ['#c9a673', '#977546'], 2.8, kind='min', a=.3)
        ob(g, L([(-64, -92), (64, -92), (72, -107), (-52, -107)]), ['#a88656', '#c3a06c'], 2.4)
        ob(g, L([(-64, -92), (-4, -92), (-20, -70), (-78, -72)]), ['#d6b684', '#b8945c'], 2.2)      # nắp gập bật ra
        g.rect(-6, -92, 15, 92, '#d9cda6', outline=False, shade_k=0, alpha=.8)
        g.line([(-6, -92), (-6, 0)], 1.4, '#8d7a50', .7)
        g.line([(9, -92), (9, 0)], 1.4, '#8d7a50', .7)
        for i, cc in enumerate(('#b8705a', '#5f7f94', '#d8c69a', '#7a8450')):              # gáy sách thò lên
            g.rect(16 + i * 11, -118 + (i % 2) * 5, 10, 25 - (i % 2) * 5, cc, width=1.6, r=1)
        g.line([(22, -30), (52, -30)], 3, '#6d5330', .55)
        g.line([(22, -21), (42, -21)], 3, '#6d5330', .55)
    with g.at(-6, 4):                                                            # giày trẻ con buộc dây nhau
        for i, x in enumerate((-10, 14)):
            ob(g, S([(x - 9, 0), (x - 9, -15), (x + 1, -16), (x + 4, -8), (x + 15, -5), (x + 15, 1), (x, 2)]), ['#b0503c', '#74291f'], 2.)
            g.line([(x - 10, 1), (x + 15, 1)], 3, '#e6dcc4')
        g.curve([(-14, -14), (0, -24), (10, -14)], 2.2, '#e6dcc4')
    if tang >= 2:
        _vali(g, -86, -87, 146, 62, '#50708a', rot=-1.6, nhan=2)
        with g.at(52, -112, rot=2):                                                 # chăn bông gấp phồng, góc rủ
            _cloth(g, [(-64, 4), (-72, -10), (-60, -24), (0, -28), (56, -25), (68, -10), (62, 5), (0, 8)], '#a85f4c', k=(.2, -.2))
            _cloth(g, [(-60, -20), (-66, -33), (-52, -45), (2, -49), (50, -46), (62, -32), (56, -20), (0, -17)], '#c98f5a', k=(.2, -.2))
            for x in (-40, -16, 10, 36):
                g.curve([(x, -47), (x + 3, -32), (x, -19)], 2.4, '#7a4f2c', .55)
                g.curve([(x + 4, -26), (x + 7, -10), (x + 4, 6)], 2.4, '#5e2f26', .55)
            _cloth(g, [(38, -4), (68, -8), (74, 18), (66, 42), (54, 30), (44, 38), (36, 14)], '#a85f4c')
    if tang >= 3:
        _cyl_h(g, -152, -34, -170, 21, '#7e8a5e', key='chăn cuộn', tie='#d0b98a')
        with g.at(34, -160, rot=-4):                                                # ba lô trẻ con
            g.curve([(-12, -64), (-10, -78), (10, -78), (12, -64)], 6, '#2c3f4d')
            ob(g, S([(-34, 0), (-39, -34), (-30, -60), (0, -70), (30, -60), (39, -34), (34, 0), (0, 3)]), ['#e0aa4c', '#a8722a'], 2.8, kind='min')
            ob(g, R(-24, -33, 48, 30, 8), ['#d0963c', '#94621f'], 2.4)
            g.line([(-20, -25), (20, -25)], 2.6, '#5e3d12')
            g.curve([(-30, -46), (0, -53), (30, -46)], 2.6, '#5e3d12')
            g.ellipse(-8, -14, 2.6, 2.6, '#3b2713', outline=False, shade_k=0)              # mặt gấu thêu
            g.ellipse(8, -14, 2.6, 2.6, '#3b2713', outline=False, shade_k=0)
            g.curve([(-5, -8), (0, -5), (5, -8)], 2.2, '#3b2713')
        with g.at(96, -196, rot=-63):                                               # chiếc ô gác
            ob(g, L([(-4, 60), (4, 60), (9, -50), (0, -66), (-9, -50)]), ['#3f5360', '#26343d'], 2.4)
            g.line([(0, -66), (0, -78)], 3.4, '#8f999b')
            g.line([(0, 60), (0, 82)], 4.6, '#8a6844')
            g.curve([(0, 82), (0, 98), (14, 98), (15, 86)], 6, '#5b4028')
            g.line([(-7, 8), (7, 4)], 3.6, '#c9bb94')
    with g.at(-160, -52, rot=5 + 2 * math.sin(g.t * 1.1)):                              # thẻ tên để trống
        g.line([(4, -26), (0, 0)], 2.2, '#c9bb94')
        ob(g, L([(-9, 6), (0, 0), (9, 6), (9, 28), (-9, 28)]), ['#efe4c8', '#cfc09a'], 1.8)
        g.line([(-5, 14), (5, 14)], 1.5, '#8d7a58', .7)
        g.line([(-5, 20), (5, 20)], 1.5, '#8d7a58', .7)


# ================================================================ nhà phố Thế chiến II
@asset('HC-PRP-039', 'Xe đạp dựng tường có giỏ', era='WW2', basis='xe đạp khung võng phổ thông thập niên 1930–1940: chắn bùn, chắn xích, giỏ mây, đèn có chao che sáng', w=364, h=228)
def xe_dap(g, gio=True, bong=True, lan=0., nghieng=1.):
    """Bánh trước ở +x. gio: giỏ mây có bánh mì và khăn; bong: bóng xe hắt mờ trên tường sau lưng (tắt khi không có tường); lan: quãng đã lăn (px) khi dắt; nghieng: độ xe ngả tay lái vào tường (0..1)."""
    r, a, b = 63., (-107., -65.), (107., -65.)                                       # bán kính, trục sau, trục trước
    fr = '#3f5b52'
    q = math.degrees(lan / r)
    bbk, seat, head0, head1 = (-22, -62), (-52, -148), (70, -146), (80, -118)
    if bong:
        shadow = skia.Path()                                                      # gộp một đường để chỗ chồng nhau không đậm gấp đôi
        for x in (a, b):
            shadow.addPath(O(x[0], x[1], r, r))
        for u, v in ((a, bbk), (seat, bbk), (bbk, head1), (seat, a), (head0, b), ((56, -192), head0)):
            shadow.addPath(L([u, v], False))
        with g.at(16, -7):
            g.c.drawPath(shadow, g.stroke_paint('#15101a', 7, .24, 2.5))
    contact(g, 0, 0, 158, 6, .34)

    def banh(x, y, rot):
        g.c.drawPath(O(x, y, r - 1, r - 1), g.stroke_paint('#1d1b1d', 10))
        g.c.drawPath(O(x, y, r - 1, r - 1), g.stroke_paint('#4b4748', 5))
        g.c.drawPath(O(x, y, r - 7.5, r - 7.5), g.stroke_paint('#a8a79c', 3.4))
        for i in range(18):                                                        # nan hoa chéo
            u = math.radians(rot + i * 20)
            v = u + (.5 if i % 2 else -.5)
            g.line([(x + 6 * math.cos(v), y + 6 * math.sin(v)), (x + (r - 9) * math.cos(u), y + (r - 9) * math.sin(u))], 1.5, '#c4c2b6', .85)
        u = math.radians(rot + 50)                                                  # van bơm
        g.line([(x + (r - 9) * math.cos(u), y + (r - 9) * math.sin(u)), (x + (r - 17) * math.cos(u), y + (r - 17) * math.sin(u))], 4, '#2b2826')

    def tuyp(u, v, w=8.5, c=fr):
        _rod(g, u, v, w, c)

    banh(*a, q)
    banh(*b, q + 7)
    for x, y, a0, a1 in ((*a, 186, 318), (*b, 205, 352)):                                # chắn bùn
        p = skia.Path()
        p.addArc(skia.Rect.MakeLTRB(x - r - 8, y - r - 8, x + r + 8, y + r + 8), a0, a1 - a0)
        g.c.drawPath(p, g.stroke_paint('#17201d', 9.5))
        g.c.drawPath(p, g.stroke_paint(shade(fr, -.05), 5.4))
    _rod(g, (a[0] - 4, a[1]), (-172, -98), 2.6, '#8d918c')
    tuyp(a, bbk, 6.5)                                                                # khung võng
    tuyp(seat, a, 6)
    tuyp((-54, -154), bbk)
    for off, w in ((0, 8.5), (24, 8)):                                                # hai ống võng
        p = [(bbk[0] - off * .42, bbk[1] - off), (16, -82 - off), (52, -108 - off * .8), (77, -126 - off * .6)]
        g.c.drawPath(S(p, False), g.stroke_paint(shade(fr, -.68), w + 3))
        g.c.drawPath(S(p, False), g.stroke_paint(fr, w))
        g.c.drawPath(S([(x, y - 2.2) for x, y in p], False), g.stroke_paint(shade(fr, .45), 2, .8))
    tuyp(head0, (82, -112), 10)                                                       # cổ phuốc và càng cong
    g.c.drawPath(S([(82, -114), (90, -94), (107, -65)], False), g.stroke_paint(shade(fr, -.68), 10))
    g.c.drawPath(S([(82, -114), (90, -94), (107, -65)], False), g.stroke_paint(fr, 6.6))
    # yên sau và gói hàng
    _rod(g, (-60, -140), (-160, -138), 4.6, '#6d736f')
    _rod(g, (a[0], a[1]), (-146, -138), 3.6, '#6d736f')
    _rod(g, (a[0], a[1]), (-104, -138), 3.6, '#6d736f')
    ob(g, L([(-156, -141), (-84, -141), (-86, -170), (-154, -170)]), ['#b89a6a', '#86693f'], 2.6, kind='min')         # gói giấy buộc dây
    g.line([(-120, -170), (-120, -141)], 3, '#e0d0a4')
    g.line([(-155, -156), (-85, -156)], 3, '#e0d0a4')
    _knot(g, -120, -171, .7, '#e0d0a4')
    # đùi đĩa, chắn xích
    ob(g, S([(-118, -76), (-70, -84), (-18, -84), (0, -72), (-2, -54), (-22, -44), (-70, -52), (-116, -58)]), [shade(fr, .20), shade(fr, -.25)], 2.6)
    g.curve([(-104, -68), (-60, -74), (-24, -74)], 2.6, '#c9b070', .8)
    g.ellipse(*bbk, 12, 12, '#a8a79c', width=2.4)
    u = math.radians(q * .4 + 62)
    for s in (1, -1):
        px, py = bbk[0] + s * 30 * math.cos(u), bbk[1] + s * 30 * math.sin(u)
        _rod(g, bbk, (px, py), 5, '#a8a79c')
        g.rect(px - 13, py - 4, 26, 8, '#2b2826', width=1.8, r=2)
    g.ellipse(*a, 6, 6, '#a8a79c', width=2)
    g.ellipse(*b, 5.4, 5.4, '#a8a79c', width=2)
    _rod(g, (-88, -52), (-66, -3), 4.6, '#6d736f') if nghieng < .5 else None               # chân chống khi không tựa tường
    _rod(g, (-54, -150), (-60, -168), 5.6, '#a8a79c')                                   # yên da lò xo
    for x in (-78, -66):
        _dash(g, [(x, -178), (x, -166)], 7, 2.4, 2, '#6d736f')
    ob(g, S([(-96, -186), (-84, -193), (-58, -191), (-34, -184), (-26, -178), (-36, -174), (-62, -174), (-88, -172), (-97, -177)]), ['#a0673c', '#5e3820'], 2.6, kind='min')
    g.line([(-88, -188), (-60, -187)], 2, '#e0b088', .7)
    # tay lái
    top = (60, -186)
    _rod(g, (70, -148), top, 6, '#b5b4a8')
    dy = 6 * clamp(nghieng)
    for w, c in ((10, '#24262a'), (6, '#b5b4a8')):
        g.c.drawPath(S([(74, -194 - dy), (62, -188), (42, -192), (24, -186), (8, -178)], False), g.stroke_paint(c, w))
    g.line([(26, -187), (6, -177)], 12, '#1f1a18')
    g.line([(26, -187), (6, -177)], 8, '#6b4630')
    g.curve([(44, -188), (34, -176), (20, -172)], 3.2, '#8d918c')                          # tay phanh, dây
    g.curve([(48, -190), (82, -196), (92, -150), (96, -124)], 2.8, '#1f1a18')
    ob(g, O(36, -199, 9, 7), ['#d8d6ca', '#8d918c'], 2)                                   # chuông
    # đèn có chao che
    _rod(g, (82, -140), (100, -140), 4, '#6d736f')
    if not gio:
        ob(g, S([(98, -150), (112, -152), (118, -140), (112, -128), (98, -130)]), ['#4b5150', '#24282a'], 2.4)
        g.ellipse(115, -139, 4, 9, '#d8cfae', width=1.8, shade_k=0)
        g.poly([(108, -154), (130, -148), (128, -141), (112, -144)], '#24282a', width=1.8)
    else:                                                                          # giỏ mây trước tay lái
        for x in (92, 146):
            _rod(g, (x, -152), (108 if x > 100 else 92, -118), 3.4, '#6d736f')
        for i, (x, h, rr) in enumerate(((104, 40, -14), (120, 46, 6), (135, 34, 20))):         # bánh mì dài và khăn
            with g.at(x, -196, rot=rr):
                ob(g, R(-7.5, -h, 15, h + 20, 7), ['#d9a45c', '#a06a2e'], 2.2, kind='min')
                for j in range(3):
                    g.line([(-5, -h + 10 + j * 11), (5, -h + 6 + j * 11)], 2, '#7a4a1c', .8)
        _cloth(g, [(82, -198), (98, -208), (126, -206), (152, -200), (158, -184), (142, -190), (128, -180), (108, -188), (92, -178), (80, -184)], '#d9d3c4', k=(.1, -.14))
        for x in (96, 114, 134):
            g.line([(x, -204), (x + 3, -186)], 2.6, '#a5523c', .8)
        bk = L([(82, -196), (158, -196), (149, -146), (91, -146)])
        ob(g, bk, ['#c69a5a', '#8d6331'], 2.8)
        with g.clip(bk):
            for j in range(5):
                y = -190 + j * 10
                _dash(g, [(78, y), (162, y)], 5.4, 8, 5, '#6d4a22', .75)
                _dash(g, [(84.5, y + 5), (162, y + 5)], 3, 8, 5, '#e3c088', .55)
        g.line([(80, -196), (160, -196)], 9, '#4a3014')
        g.line([(80, -196), (160, -196)], 5.4, '#c69a5a')
        _dash(g, [(80, -196), (160, -196)], 5, 4, 5, '#8d6331', .9)
        with g.at(126, -132):                                                       # đèn dưới giỏ
            ob(g, S([(-14, -9), (2, -11), (8, 0), (2, 11), (-14, 9)]), ['#4b5150', '#24282a'], 2.4)
            g.ellipse(5, 1, 4, 9, '#d8cfae', width=1.8, shade_k=0)
            g.poly([(-3, -13), (20, -8), (18, 0), (2, -4)], '#24282a', width=1.8)                 # chao che ánh đèn


@asset('HC-PRP-040', 'Máy thu thanh để bàn', era='WW2', basis='máy thu thanh vỏ gỗ đầu vòm thập niên 1930, mặt số không ghi tên đài', w=150, h=136)
def may_thu(g, bat=True, muc=.42, am=1., khan=True, co=.72):
    """Gốc ở đáy máy, đặt lên mặt bàn/kệ. bat: đang mở (mặt số ấm sáng, thở theo đèn điện tử); muc: vị trí kim dò 0..1; am: 0..1 tiếng ra loa (vải loa rung nhẹ, vòng âm mảnh); khan: khăn ren lót dưới.
    co: cỡ máy (.72 ứng với máy cao chừng 60 cm, hơi lớn hơn thật cho dễ đọc)."""
    with g.at(0, 0, scale=co):
        _ve_may_thu(g, bat, muc, am, khan)


def _ve_may_thu(g, bat, muc, am, khan):
    c = '#8a5230'
    p = (.90 + .05 * math.sin(g.t * 2.3) + .05 * math.sin(g.t * 7.7)) if bat else 0.
    contact(g, 0, 0, 84, 6, .34)
    if khan:                                                                       # khăn ren rủ mép
        ob(g, L([(-94, -1), (94, -1), (86, -8), (-86, -8)]), ['#f0e9d8', '#d5ccb6'], 2, ink='#8d8470')
        for i in range(12):
            x = -86 + i * 15.6
            g.c.drawPath(S([(x - 7.8, -1), (x - 5, 7), (x, 9), (x + 5, 7), (x + 7.8, -1)]), g.paint('#ece4d2'))
            g.c.drawPath(S([(x - 7.8, -1), (x - 5, 7), (x, 9), (x + 5, 7), (x + 7.8, -1)], False), g.stroke_paint('#8d8470', 1.6))
            g.ellipse(x, 3, 1.8, 1.8, '#a89d86', outline=False, shade_k=0)

    def vom(m, y0=-8.):                                                              # dáng vòm, lùi vào m
        q = skia.Path()
        x, t = 72 - m, 172 - m
        q.moveTo(-x, y0 - m * .6)
        q.lineTo(-x, -92)
        q.cubicTo(-x, -140, -34, -t, 0, -t)
        q.cubicTo(34, -t, x, -140, x, -92)
        q.lineTo(x, y0 - m * .6)
        q.close()
        return q
    sd = skia.Path(vom(0))                                                         # bề dày hông máy
    sd.offset(9, -3)
    ob(g, sd, [shade(c, -.35), shade(c, -.55)], 2.8, ink='#24140c')
    ob(g, vom(0), [shade(c, .28), c, shade(c, -.28)], 3, kind='go', a=.5, scale=.7, ink='#24140c')
    g.c.drawPath(vom(8), g.stroke_paint(shade(c, -.55), 3))
    g.c.drawPath(vom(10.5), g.stroke_paint(shade(c, .5), 1.4, .6))
    ob(g, R(-80, -13, 169, 13, 4), [shade(c, .06), shade(c, -.38)], 2.8, kind='go', rot=90, ink='#24140c')
    # ô loa hình vòm: vải dệt và ba thanh gỗ xòe
    gr = skia.Path()
    gr.moveTo(-46, -84)
    gr.lineTo(-46, -100)
    gr.cubicTo(-46, -132, -22, -154, 0, -154)
    gr.cubicTo(22, -154, 46, -132, 46, -100)
    gr.lineTo(46, -84)
    gr.close()
    fill(g, gr, ['#c9a768', '#94723c'])
    with g.clip(gr):
        tex(g, gr, 'min', .8, .5)
        beat = am * p * .5 * (.5 + .5 * math.sin(g.t * 9.3) * math.sin(g.t * 3.1))
        g.glow(0, -112, 40, '#3a2410', .34 - .18 * beat, 'SrcOver')
        for i in range(12):
            g.line([(-46 + i * 8.4, -156), (-46 + i * 8.4, -82)], 1.2, '#6d5026', .5)
        for i in range(9):
            g.line([(-48, -152 + i * 8.4), (48, -152 + i * 8.4)], 1.2, '#e6cc92', .4)
        for pts in ([(0, -82), (0, -156)], [(-15, -82), (-17, -118), (-34, -144)], [(15, -82), (17, -118), (34, -144)]):
            g.c.drawPath(S(pts, False), g.stroke_paint('#24140c', 9.4))
            g.c.drawPath(S(pts, False), g.stroke_paint(shade(c, .05), 6))
    g.c.drawPath(gr, g.stroke_paint('#24140c', 3))
    # mặt số
    dial = O(0, -58, 34, 17)
    ob(g, O(0, -58, 39, 21), ['#d8b25a', '#8a6326'], 2.4)
    fill(g, dial, ['#5b4a34', '#7d684a'])
    if p:
        with _raw(g):
            fill(g, dial, [('#ffe6a6', .96 * p), ('#f0a94a', .96 * p)])
    with g.clip(dial):
        for i in range(11):
            u = math.radians(200 + i * 14)
            r0 = .74 if i % 5 else .60
            g.line([(34 * r0 * math.cos(u), -52 + 20 * r0 * math.sin(u)), (34 * .95 * math.cos(u), -52 + 20 * .95 * math.sin(u))], 1.8, '#4a3018')
        u = math.radians(lerp(205, 335, clamp(muc)))
        g.line([(0, -49), (32 * math.cos(u), -49 + 21 * math.sin(u))], 2.8, '#b03a26')
        g.ellipse(0, -48, 4, 3.4, '#4a3018', outline=False, shade_k=0)
        g.poly([(-30, -70), (-14, -76), (-26, -46), (-36, -46)], '#fffbe8', outline=False, shade_k=0, alpha=.35)
    g.c.drawPath(dial, g.stroke_paint('#3b2712', 2))
    if p:
        g.glow(0, -58, 80, '#ffc870', .34 * p)
    for x, rr, an in ((-45, 9, 40), (0, 7, -60), (45, 9, 130)):                            # ba núm
        _cyl(g, O(x, -29, rr, rr), '#4a2c1a', 2.4)
        u = math.radians(an + (90 * (muc - .42) if x > 0 else 0))
        g.line([(x, -29), (x + rr * .7 * math.cos(u), -29 + rr * .7 * math.sin(u))], 2.2, '#e6cc92')
    g.curve([(-58, -118), (-52, -138), (-36, -154)], 4, shade(c, .75), .55)                  # véc-ni bóng, góc đế sứt
    g.poly([(-80, -13), (-66, -13), (-71, -7), (-80, -4)], shade(c, .55), outline='#24140c', width=1.6, shade_k=0)
    g.curve([(84, -22), (104, -20), (100, -6), (112, 4)], 4, '#2a1d16')                     # dây điện bọc vải
    if am * p > .1:                                                                # vòng âm rất mảnh trên nóc
        for i in range(2):
            q = (g.t * .55 + i / 2) % 1
            g.c.drawPath(S([(-26 - 26 * q, -176 - 22 * q), (0, -184 - 26 * q), (26 + 26 * q, -176 - 22 * q)], False), g.stroke_paint('#fff0cc', 2.6, .30 * am * (1 - q)))
