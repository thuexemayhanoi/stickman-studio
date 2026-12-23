"""Bộ hình phụ cho lô đạo cụ 05 và 06: bao tải, phong bì, tờ giấy đứng, chữ r viết lệch, bánh xe cao su, ô kính, vệt nước, thân thú bốn chân.

Lấy lại toàn bộ kit_a_prpa (khối tròn xoay, hộp chếch, dây, vải, chữ vạch, chân thú) để cùng nét với lô 03 và 04.
Chuyển động chỉ phụ thuộc g.t và tham số; ngẫu nhiên lấy theo khóa chữ.
"""
from .kit_a_prpa import *
from .kit_a_prpa import __all__ as _GOC


# ================================================================ giấy tờ
def to_giay(g, w, h, c='#f1e3c2', line=2.2, rach=0., cong=0., key='tờ'):
    """Tờ giấy đứng, gốc giữa mép dưới; rach: độ sờn mép; cong: mép trên cuộn ra. Trả về q(u, v)."""
    q = quad((-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0))
    r = rnd(f'mép{key}')
    j = lambda: r.uniform(-1, 1) * rach
    pts = [(x + j(), y + j()) for x, y in [q(0, 0), q(.34, 0), q(.68, 0), q(1, 0), q(1, .4), q(1, .76), q(1, 1), q(.62, 1), q(.3, 1), q(0, 1), q(0, .66), q(0, .3)]]
    ob(g, L(pts), [shade(c, .12), c, shade(c, -.14)], line, kind='dat', a=.18, ink='#6d5b40')
    if cong:
        fill(g, L([q(0, 0), q(1, 0), q(1, .1), q(0, .1)]), [('#5b4630', .32 * cong), ('#5b4630', 0.)])
    return q


def chu_r(g, x, y, s, c='#4a3568', w=None, lech=16, a=1.):
    """Một chữ r viết tay ngả lệch: nét sổ, nét móc vắt sang phải rồi hất lên. (x, y) là chân chữ."""
    w = w or max(1.4, s * .15)
    with g.at(x, y, rot=lech):
        g.curve([(-s * .30, -s * .62), (-s * .12, -s * .78), (-s * .06, -s * .60), (-s * .04, 0)], w, c, a)
        g.curve([(-s * .05, -s * .46), (s * .10, -s * .74), (s * .30, -s * .80), (s * .42, -s * .62)], w, c, a)


def dong_tay(g, q, rows, key, w=1.8, c='#4a3568', a=.9, u0=.1, u1=.9, v0=.12, v1=.9, r=()):
    """Dòng chữ viết tay trừu tượng: nét lượn liền, không thành chữ. r: các ô (dòng, u) có chữ r lệch thật."""
    k = rnd(key)
    dv = (v1 - v0) / max(1, rows - 1) if rows > 1 else .2
    for i in range(rows):
        v = v0 + i * dv
        e = k.uniform(.74, .98) if i % 4 != 3 else k.uniform(.34, .6)
        u = 0.
        while u < e:
            n = k.randint(3, 6)
            s = min(e - u, n * .026)
            if not any(ri == i and abs(lerp(u0, u1, u + s / 2) - ru) < .07 for ri, ru in r):
                pts = []
                for j in range(n * 2 + 1):
                    pts.append(q(lerp(u0, u1, u + s * j / (n * 2)), v + dv * (.16 if j % 2 else -.10) * k.uniform(.5, 1.2)))
                g.curve(pts, w, c, a)
            u += s + .035
    for i, u in r:
        x, y = q(u, v0 + i * dv + dv * .22)
        h = math.dist(q(u, v0), q(u, v0 + dv)) * .95 if rows > 1 else 14
        chu_r(g, x, y, h, c, w * 1.25)


def phong_bi(g, w, h, c='#6f93b8', mat='truoc', tem=0., key='bì', mo=0., line=2.2, tem_c='#b9583f'):
    """Phong bì, gốc giữa mép dưới. mat 'truoc': địa chỉ vạch và tem dán lệch tem độ; 'sau': nắp tam giác, mo 0..1 nắp bật lên."""
    p = R(-w / 2, -h, w, h, 1.5)
    if mat == 'sau' and mo > .02:
        e = ease(mo)
        ob(g, L([(-w / 2, -h), (0, -h - h * .62 * e), (w / 2, -h)]), [shade(c, .22), shade(c, .02)], line)
    ob(g, p, [shade(c, .18), c, shade(c, -.20)], line, kind='min', a=.2)
    if mat == 'sau':
        g.line([(-w / 2 + 2, -2), (-w * .06, -h * .46), (w * .06, -h * .46), (w / 2 - 2, -2)], line * .7, shade(c, -.4), .8)
        if mo <= .02:
            ob(g, L([(-w / 2, -h), (0, -h * .40), (w / 2, -h)]), [shade(c, .16), shade(c, -.08)], line)
        return
    q = quad((-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0))
    dong_chu(g, q, 3, f'địa chỉ{key}', max(1.6, h * .045), '#26303f', .85, .16, .78, .46, .82)
    x, y = q(.86, .24)
    with g.at(x, y, rot=tem):
        s = h * .15
        ob(g, R(-s, -s * 1.2, s * 2, s * 2.4), ['#f4ead2', '#d9c9a4'], line * .6)
        ob(g, R(-s * .72, -s * .92, s * 1.44, s * 1.84), [shade(tem_c, .2), shade(tem_c, -.2)], line * .4)
        g.ellipse(0, -s * .1, s * .36, s * .44, '#f0d9c0', outline=False, shade_k=0)
    for i in range(3):
        g.curve([(x - h * .52, y - h * .10 + i * h * .10), (x - h * .30, y - h * .15 + i * h * .10), (x - h * .08, y - h * .09 + i * h * .10)], max(1.1, h * .026), '#26303f', .6)


# ================================================================ bao, giỏ
def bao_tai(g, w, h, c='#b79a68', key='bao', buoc=True, mieng=None, soc=None, w_=2.8):
    """Bao tải đứng, gốc giữa đáy. mieng: hàm vẽ thứ bên trong khi bao mở miệng (tọa độ tâm miệng, bán kính)."""
    r = rnd(key)
    m = w * (.30 if buoc else .43)
    p = S([(-w * .44, 0), (-w * .52, -h * .16), (-w * .50, -h * .50), (-w * .42, -h * .82), (-m, -h * .92), (m, -h * .92), (w * .43, -h * .80), (w * .51, -h * .46), (w * .52, -h * .14), (w * .42, 0), (0, h * .015)])
    if not buoc:
        ob(g, O(0, -h * .92, m, h * .085), [shade(c, -.55), shade(c, -.35)], w_)
        if mieng:
            mieng(g, 0, -h * .92, m)
    ob(g, p, [shade(c, .22), c, shade(c, -.36)], w_, (-w * .5, -h), (w * .5, 0), kind='xuoc', a=.3)
    with g.clip(p):
        for i in range(int(h / 9)):
            g.line([(-w * .6, -h + i * 9 + 4), (w * .6, -h + i * 9 + 8)], 1.1, shade(c, -.3), .26)
        for i in range(int(w / 9)):
            x = -w * .5 + i * 9
            g.curve([(x * .86, -h * .92), (x * 1.06, -h * .4), (x, 0)], 1.1, shade(c, -.3), .22)
        for s in (-1, 1):
            g.curve([(s * m * .7, -h * .90), (s * w * .34, -h * .66), (s * w * .28, -h * .42)], 3, shade(c, -.42), .5)
        if soc:
            for x in (-w * .10, w * .10):
                g.curve([(x * .7, -h * .95), (x, -h * .5), (x, 4)], w * .055, soc, .8)
        under(g, p, .3)
    if buoc:
        ob(g, S([(-m, -h * .91), (-w * .11, -h * .97), (-w * .23, -h * 1.10), (-w * .06, -h * 1.07), (w * .05, -h * 1.12), (w * .20, -h * 1.09), (w * .10, -h * .97), (m, -h * .91), (0, -h * .89)]), [shade(c, .2), shade(c, -.2)], w_ * .9, kind='xuoc')
        g.curve([(-w * .13, -h * .965), (0, -h * .95), (w * .12, -h * .965)], 6, '#4d3a22')
        g.curve([(-w * .13, -h * .965), (0, -h * .95), (w * .12, -h * .965)], 3.6, '#d9bd84')
    else:
        q = skia.Path()
        q.addArc(skia.Rect.MakeLTRB(-m, -h * .92 - h * .085, m, -h * .92 + h * .085), 0, 180)
        g.c.drawPath(q, g.stroke_paint(shade(c, -.62), 13))
        g.c.drawPath(q, g.stroke_paint(shade(c, .18), 8.5))
    return p


def hat(g, x, y, r, c, rot=0.):
    g.ellipse(x, y, r * 1.25, r * .86, shade(c, -.55), outline=False, shade_k=0, rot=rot)
    g.ellipse(x, y - r * .1, r, r * .66, c, outline=False, shade_k=0, rot=rot)


# ================================================================ xe cộ
def banh_lop(g, x, y, r, rot=0., c='#7c6a52', nan=10, kieu='go', lop='#23231f', w=2.8):
    """Bánh lốp cao su. kieu 'go': nan gỗ; 'nan': nan thép mảnh; 'dia': mâm đĩa có lỗ. rot: radian."""
    ob(g, O(x, y, r, r), [shade(lop, .25), lop, shade(lop, -.3)], w, ink='#0e0d0c')
    g.c.drawPath(O(x, y, r * .90, r * .90), g.stroke_paint(shade(lop, .35), max(1.2, r * .03), .7))
    vanh = r * .74
    if kieu == 'dia':
        ob(g, O(x, y, vanh, vanh), [shade(c, .24), shade(c, -.28)], w * .8)
        for i in range(nan):
            a = rot + i * TAU / nan
            g.ellipse(x + vanh * .66 * math.cos(a), y + vanh * .66 * math.sin(a), vanh * .13, vanh * .13, '#1b1916', outline=False, shade_k=0)
        ob(g, O(x, y, vanh * .34, vanh * .34), [shade(c, .4), shade(c, -.1)], w * .7)
    else:
        g.ellipse(x, y, vanh, vanh, '#2a2723', outline=False, shade_k=0)
        for i in range(nan):
            a = rot + i * TAU / nan
            p = [(x + r * .1 * math.cos(a), y + r * .1 * math.sin(a)), (x + vanh * math.cos(a), y + vanh * math.sin(a))]
            if kieu == 'go':
                g.line(p, r * .13, shade(c, -.55))
                g.line(p, r * .085, shade(c, .12))
            else:
                g.line(p, max(1.6, r * .028), shade(c, .3))
        g.c.drawPath(O(x, y, vanh * .95, vanh * .95), g.stroke_paint(shade(c, -.6), r * .12))
        g.c.drawPath(O(x, y, vanh * .95, vanh * .95), g.stroke_paint(shade(c, .1), r * .075))
        ob(g, O(x, y, r * .19, r * .19), [shade(c, .3), shade(c, -.25)], w * .8)
    g.ellipse(x, y, r * .07, r * .07, '#1b1916', outline=False, shade_k=0)


def o_kinh(g, path, sang=0., w=2.4, vien='#2c2a28', toi=('#5b6b74', '#2c363d'), am='#ffcf7a'):
    """Ô kính: tối ngả lam, có vệt phản chiếu; sang 0..1: đèn vàng bên trong."""
    k = clamp(sang)
    fill(g, path, [mix(toi[0], shade(am, .3), k), mix(toi[1], am, k)])
    b = path.getBounds()
    with g.clip(path):
        x, y, ww, h = b.left(), b.top(), b.width(), b.height()
        g.poly([(x + ww * .12, y + h), (x + ww * .42, y), (x + ww * .60, y), (x + ww * .30, y + h)], '#ffffff', outline=False, shade_k=0, alpha=.14 if k < .5 else .20)
    if w:
        g.c.drawPath(path, g.stroke_paint(vien, w))
    if k > .05:
        keep, g.tint = g.tint, None
        g.glow(b.centerX(), b.centerY(), max(b.width(), b.height()) * 1.1, am, .34 * k)
        g.tint = keep


def tim(p, A):
    """Nhịp tuần hoàn êm quanh 0."""
    return A * math.sin(TAU * p)


__all__ = ['to_giay', 'chu_r', 'dong_tay', 'phong_bi', 'bao_tai', 'hat', 'banh_lop', 'o_kinh', 'tim', *_GOC]
