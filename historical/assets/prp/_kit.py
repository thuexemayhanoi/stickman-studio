"""Bộ vẽ dùng chung cho đạo cụ: khối có viền, ván, giấy, thư, đèn dầu, bánh gỗ. Tất cả tự viết, không tải tài nguyên ngoài.

Lấy lại toàn bộ hàm hình/vân/lửa/hơi của bối cảnh (historical/assets/bg/_kit.py) để hai nhóm cùng một chất liệu:
R, L, S, O (đường bao), cut, fill, soft, contact, tex, timber, flame, steam, smoke, ground_dir (hướng rơi cho vật cầm tay)...
"""
from ..bg import _kit as _bg
from ..bg._kit import *

def ob(g, path, colors, w=2.6, p0=None, p1=None, kind=None, a=.3, scale=.6, rot=0., ink=None):
    """Khối đặc có viền sẫm mảnh hơn viền nhân vật một bậc; kind: vân phủ."""
    fill(g, path, colors, p0, p1)
    if kind and g.detail > .3:
        tex(g, path, kind, scale, a, 'Overlay', rot=rot)
    if w:
        base = colors[-1] if isinstance(colors, list) else colors
        g.c.drawPath(path, g.stroke_paint(ink or shade(base, -.62), w))


def plank(g, x, y, w, h, c, line=2.4, k=.1, rot=90.):
    ob(g, R(x, y, w, h, 2), [shade(c, k + .06), shade(c, -.14)], line, kind='go', rot=rot, scale=.5, a=.32)


def oil_lamp(g, x, y, s=1.):
    """Đèn dầu để bàn: bầu thiếc, cổ, bóng thủy tinh, ngọn lửa sống."""
    with g.at(x, y, scale=s):
        g.glow(0, -58, 150, '#ffb255', .42 + .05 * math.sin(g.t * 9.3) + .03 * math.sin(g.t * 23.))
        ob(g, S([(-20, 0), (-22, -8), (-12, -13), (-17, -24), (-12, -33), (12, -33), (17, -24), (12, -13), (22, -8), (20, 0)]), ['#b39a5e', '#6f5a34'], 2.4, (-20, 0), (20, 0))
        g.rect(16, -31, 9, 5, '#8d7746', outline=False, r=2)
        flame(g, 0, -36, 30, phase=1.3)
        glass = S([(-9, -36), (-15, -52), (-12, -70), (-7, -88), (7, -88), (12, -70), (15, -52), (9, -36)])
        fill(g, glass, [('#fff2cc', .30), ('#ffdf9c', .12)])
        g.c.drawPath(glass, g.stroke_paint('#e9dcc0', 1.8, .7))
        g.curve([(-10, -48), (-9, -66), (-5, -82)], 2.4, '#ffffff', .6)


def paper(g, pts, c='#efe4c8', lines=0, w=1.8, key='giấy', seed_a=.75):
    """Tờ giấy bốn góc, có dòng chữ trừu tượng chạy theo tờ giấy."""
    ob(g, L(pts), [shade(c, .10), shade(c, -.10)], w, ink='#7d6d50')
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
    rnd = g.rng(key)
    for i in range(lines):
        v = (i + 1.2) / (lines + 1.6)
        a, e = .12, rnd.uniform(.62, .90) if i % 4 != 3 else .4
        q = lambda u: (lerp(lerp(x0, x1, u), lerp(x3, x2, u), v), lerp(lerp(y0, y1, u), lerp(y3, y2, u), v))
        g.line([q(a), q(e)], 1.5, '#5b4a3a', seed_a)


def ink_pot(g, x, y, s=1.):
    """Lọ mực thủy tinh dày, nút bấc để cạnh."""
    with g.at(x, y, scale=s):
        ob(g, S([(-13, 0), (-14, -13), (-7, -19), (-7, -24), (7, -24), (7, -19), (14, -13), (13, 0)]), ['#5a7488', '#1d2a3a'], 2.2, (-13, 0), (13, 0))
        g.rect(-8, -28, 16, 5, '#8ba0ac', outline=False, r=2)
        g.line([(-8, -13), (-8, -4)], 2.4, '#c5d8e2', .7)


def letters(g, x, y, n, w, key, tie=True, c0=('#e3d6b4', '#d3c196', '#efe4c8', '#c7b78f')):
    rnd = g.rng(key)
    for q in range(n):
        dx = rnd.uniform(-w * .05, w * .05)
        ob(g, R(x - w / 2 + dx, y - (q + 1) * 6.4, w, 6.2, 1), rnd.choice(c0), 1.2, ink='#7d6d50')
    if tie:
        g.line([(x - w * .1, y), (x - w * .1, y - n * 6.4)], 3, '#8a4a3a')
        g.curve([(x - w * .1, y - n * 6.4), (x - w * .22, y - n * 6.4 - 9), (x - w * .08, y - n * 6.4 - 1), (x + w * .06, y - n * 6.4 - 10), (x - w * .08, y - n * 6.4)], 2.4, '#8a4a3a')


def wheel(g, x, y, r, c='#8a6a48', spokes=10, rim=.15, hub=.2, rot=0., iron='#4b443e'):
    """Bánh gỗ nan hoa, vành bọc."""
    ring = cut(O(x, y, r, r), O(x, y, r * (1 - rim), r * (1 - rim)))
    for i in range(spokes):
        a = math.radians(rot + i * 360 / spokes)
        timber(g, [(x + r * .1 * math.cos(a), y + r * .1 * math.sin(a)), (x + r * (1 - rim * .8) * math.cos(a), y + r * (1 - rim * .8) * math.sin(a))], r * .09, c=c, grain=.1)
    ob(g, ring, [shade(c, .12), shade(c, -.2)], 2.6, kind='go', a=.3)
    if iron:
        g.c.drawPath(O(x, y, r, r), g.stroke_paint(iron, r * .045))
    ob(g, O(x, y, r * hub, r * hub), [shade(c, .2), shade(c, -.25)], 2.4)
    g.ellipse(x, y, r * hub * .4, r * hub * .4, '#3b2f26', outline=False, shade_k=0)


__all__ = [*_bg.__all__, 'ob', 'plank', 'oil_lamp', 'paper', 'ink_pot', 'letters', 'wheel']
