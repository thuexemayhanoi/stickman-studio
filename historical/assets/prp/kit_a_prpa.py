"""Bộ hình phụ cho các lô đạo cụ mở rộng 03 và 04: khối tròn xoay, hộp chếch, dây, vải, chữ vạch, dấu sáp, mặt nước, chân thú.

Hệ `thang(g)`: vật cầm tay buông theo trọng lực, y luôn chỉ xuống đất và x luôn chỉ về phía người cầm đang nhìn, dù cẳng tay xoay hay lật mặt.
Chuyển động chỉ phụ thuộc g.t và tham số; ngẫu nhiên lấy theo khóa chữ.
"""
import random
from contextlib import contextmanager

from ...core.draw import ease
from ._kit import *
from ._kit import __all__ as _GOC

TAU = math.tau
MUC = '#4a3a30'         # mực cũ


def rnd(key):
    return random.Random(f'prpa:{key}')


@contextmanager
def thang(g, goc=0., held=True):
    """Hệ tọa độ thẳng đứng tại bàn tay; goc: nghiêng thêm (độ), dương là ngả đầu trên về phía trước. held=False: giữ nguyên hệ gốc."""
    g.c.save()
    if held:
        d, f = ground_dir(g)
        m = skia.Matrix()
        m.setAll(f[0], d[0], 0, f[1], d[1], 0, 0, 0, 1)
        g.c.concat(m)
    if goc:
        g.c.rotate(goc)
    try:
        yield g
    finally:
        g.c.restore()


# ================================================================ khối
def tube(pts, w0, w1):
    """Ống thuôn đi qua các điểm, đầu tròn. Lấy mẫu dày theo đường cong rồi mới dựng viền, nên thanh dài ít điểm không bị xoắn ở hai đầu như bản trong core."""
    P = [pts[0], *pts, pts[-1]]
    tim = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1:i + 3]
        n = 1 if len(pts) == 2 else 10
        for j in range(n):
            t = j / n
            tim.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(p0, p1, p2, p3)))
    tim.append(pts[-1])
    total = sum(math.dist(a, b) for a, b in zip(tim, tim[1:])) or 1.
    trai, phai, run, m = [], [], 0., len(tim)
    for i, (x, y) in enumerate(tim):
        run += math.dist(tim[i - 1], tim[i]) if i else 0
        a, b = tim[max(0, i - 1)], tim[min(m - 1, i + 1)]
        d = math.dist(a, b) or 1.
        nx, ny, r = -(b[1] - a[1]) / d, (b[0] - a[0]) / d, lerp(w0, w1, run / total) / 2
        trai.append((x + nx * r, y + ny * r))
        phai.append((x - nx * r, y - ny * r))

    def dau(p, q, r, k):                                                           # nửa vòng tròn ở đầu ống
        a = math.atan2(p[1] - q[1], p[0] - q[0])
        return [(p[0] + r * math.cos(a + k * u), p[1] + r * math.sin(a + k * u)) for u in (1.05, .52, 0, -.52, -1.05)]
    return L([*dau(tim[0], tim[1], w0 / 2, 1), *trai, *dau(tim[-1], tim[-2], w1 / 2, 1), *phai[::-1]])


def cyl(g, path, c, w=2.6, hi=.26, lo=-.48, kind=None, a=.3, scale=.6, rot=0., ink=None):
    """Khối tròn xoay đứng: sáng lệch về phía đèn, tối dần sang phía khuất."""
    if isinstance(path, (list, tuple)):
        path = S(path)
    b = path.getBounds()
    x0, x1 = (b.left(), b.right()) if g.light.dx <= 0 else (b.right(), b.left())
    fill(g, path, [shade(c, -.20), shade(c, hi), c, shade(c, lo)], (x0, 0), (x1, 0), [0, .27, .56, 1])
    if kind and g.detail > .3:
        tex(g, path, kind, scale, a, 'Overlay', rot=rot)
    if w:
        g.c.drawPath(path, g.stroke_paint(ink or shade(c, -.70), w))
    return path


def lan_ngang(g, x0, x1, y, r, c, w=2.4, dau=.42, kind='go', vong=0, key=''):
    """Khúc tròn nằm ngang (cuộn, súc gỗ): dau là độ dẹt của mặt cắt bên phải; vong: số vòng xoắn hay vân trên mặt cắt."""
    q = skia.Path()
    q.addRect(skia.Rect.MakeLTRB(x0, y - r, x1, y + r))
    q = skia.Op(q, O(x0, y, r * dau, r), skia.PathOp.kUnion_PathOp)
    q = skia.Op(q, O(x1, y, r * dau, r), skia.PathOp.kUnion_PathOp)
    fill(g, q, [shade(c, .10), shade(c, .30), c, shade(c, -.46)], (0, y - r), (0, y + r), [0, .22, .5, 1])
    if kind and g.detail > .3:
        tex(g, q, kind, .5, .34, 'Overlay', rot=90)
    g.c.drawPath(q, g.stroke_paint(shade(c, -.68), w))
    ob(g, O(x1, y, r * dau, r), [shade(c, .34), shade(c, -.02)], w * .85, ink=shade(c, -.62))
    for i in range(vong):
        k = 1 - (i + 1) / (vong + 1)
        g.c.drawPath(O(x1, y, r * dau * k, r * k), g.stroke_paint(shade(c, -.42), max(1.1, w * .5), .8))
    return q


def under(g, path, k=.4, c='#120e14', y0=None, y1=None):
    """Tối dần xuống đáy, cho vật nặng bám sàn."""
    b = path.getBounds()
    fill(g, path, [(c, 0.), (c, k)], (0, b.top() if y0 is None else y0), (0, b.bottom() if y1 is None else y1))


def hop(g, x, y, w, h, d, e, c, line=2.4, kind='go', rot=90., mat=True):
    """Hộp nhìn chếch từ trên phải: mặt trước (góc dưới trái x, y; rộng w, cao h), chiều sâu đẩy lên sang phải (d, −e).
    Trả về ba hàm (u, v) → điểm: trước, trên, bên (v từ trên xuống ở mặt trước và bên, từ sau ra trước ở mặt trên)."""
    A, B, C, D = (x, y), (x + w, y), (x + w, y - h), (x, y - h)
    B2, C2, D2 = (B[0] + d, B[1] - e), (C[0] + d, C[1] - e), (D[0] + d, D[1] - e)
    if d:
        ob(g, L([B, B2, C2, C]), [shade(c, -.22), shade(c, -.44)], line, kind=kind, rot=rot, a=.3)
    ob(g, L([D, C, C2, D2]), [shade(c, .30), shade(c, .10)], line, kind=kind, rot=rot, a=.3)
    if mat:
        ob(g, L([A, B, C, D]), [shade(c, .10), shade(c, -.20)], line, kind=kind, rot=rot, a=.34)
    return quad(D, C, B, A), quad(D2, C2, C, D), quad(C, C2, B2, B)


def quad(p0, p1, p2, p3):
    """Hàm (u, v) → điểm trong tứ giác: p0 trái trên, p1 phải trên, p2 phải dưới, p3 trái dưới."""
    return lambda u, v: (lerp(lerp(p0[0], p1[0], u), lerp(p3[0], p2[0], u), v), lerp(lerp(p0[1], p1[1], u), lerp(p3[1], p2[1], u), v))


def manh(q, u0, v0, u1, v1):
    """Ô chữ nhật con trong tứ giác `quad`."""
    return [q(u0, v0), q(u1, v0), q(u1, v1), q(u0, v1)]


def bat_tron(g, x, y, r, h, c, trong=None, muc=.75, nghieng=0., chan_=.36, det=.21, kind='dat', a=.35, w=2.6, song_=True, dem=None):
    """Bát tròn miệng nhìn hơi từ trên: đáy ở (x, y), miệng ở y − h, bán kính r. trong: (sáng, tối) màu thứ đựng bên trong, luôn giữ mặt ngang khi bát nghiêng; muc: mực 0..1; dem: hàm vẽ thêm trong lòng bát (tọa độ tâm miệng)."""
    e = r * det
    with g.at(x, y, rot=nghieng):
        ob(g, O(0, -h, r, e), [shade(c, -.44), shade(c, -.20)], w, (-r, 0), (r, 0))
        with g.clip(O(0, -h, r - w, e - w * .6)):
            if trong:
                with g.at(0, -h, rot=-nghieng):
                    yy = lerp(e * 1.5, e * .10, clamp(muc))
                    fill(g, O(0, yy, r, e * .96), list(trong), (0, yy - e), (0, yy + e))
                    if song_:
                        g.curve([(-r * .52, yy - 1), (0, yy + 1.2 * math.sin(g.t * 1.4)), (r * .52, yy - 1)], max(1.4, r * .035), '#ffffff', .7)
            if dem:
                with g.at(0, -h):
                    dem(g)
        p = skia.Path()
        p.moveTo(-r, -h)
        p.cubicTo(-r * .98, -h * .28, -r * .62, -h * .10, -r * chan_, 0)
        p.lineTo(r * chan_, 0)
        p.cubicTo(r * .62, -h * .10, r * .98, -h * .28, r, -h)
        p.arcTo(skia.Rect.MakeLTRB(-r, -h - e, r, -h + e), 0, 180, False)
        p.close()
        cyl(g, p, c, w, hi=.28, lo=-.46, kind=kind, a=a)
        q = skia.Path()
        q.addArc(skia.Rect.MakeLTRB(-r + w * .7, -h - e + 2, r - w * .7, -h + e + w * .9), 8, 164)
        g.c.drawPath(q, g.stroke_paint(shade(c, .5), max(1.2, w * .6), .7))
    return p


# ================================================================ nét, dây, vải
def dots(g, pts, w, gap, c, a=1., phase=0.):
    p = g.stroke_paint(c, w, a)
    p.setPathEffect(skia.DashPathEffect.Make([.01, gap], phase))
    g.c.drawPath(L(pts, False), p)


def dash(g, pts, w, on, off, c, a=1., smooth=False):
    p = g.stroke_paint(c, w, a, cap='butt')
    p.setPathEffect(skia.DashPathEffect.Make([on, off], 0.))
    g.c.drawPath((S if smooth else L)(pts, False), p)


def rod(g, a, b, w, c, hi=.4):
    """Thanh tròn mảnh: lõi tối, thân, vệt sáng dọc phía đèn."""
    g.line([a, b], w + 3, shade(c, -.68))
    g.line([a, b], w, c)
    d = math.dist(a, b) or 1
    nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
    if nx * g.light.dx + ny * g.light.dy < 0:
        nx, ny = -nx, -ny
    k = w * .24
    g.line([(a[0] + nx * k, a[1] + ny * k), (b[0] + nx * k, b[1] + ny * k)], w * .28, shade(c, hi), .8)


def day(g, pts, w=4., c='#a58a57', xoan=True):
    """Dây thừng cong: viền sẫm, thân, vệt xoắn."""
    g.curve(pts, w + 2.4, shade(c, -.62))
    g.curve(pts, w, c)
    if xoan and w > 3 and g.detail > .3:
        dash(g, pts, w * .62, 2.2, w * .9, shade(c, -.34), .9, smooth=True)


def net(g, pts, w, c, vien=2.4, smooth=True):
    """Nét có viền: dùng cho cành, quai, càng, gọng."""
    f = g.curve if smooth else g.line
    f(pts, w + vien, shade(c, -.66))
    f(pts, w, c)


def nut(g, x, y, s=1., c='#b79a63', tua=True):
    for k in (-1, 1):
        g.curve([(x, y), (x + k * 9 * s, y - 8 * s), (x + k * 13 * s, y - 1 * s), (x, y)], 4.4 * s, shade(c, -.55))
        g.curve([(x, y), (x + k * 9 * s, y - 8 * s), (x + k * 13 * s, y - 1 * s), (x, y)], 2.8 * s, c)
        if tua:
            g.curve([(x, y), (x + k * 5 * s, y + 9 * s), (x + k * 8 * s, y + 16 * s)], 4.2 * s, shade(c, -.55))
            g.curve([(x, y), (x + k * 5 * s, y + 9 * s), (x + k * 8 * s, y + 16 * s)], 2.6 * s, c)


def vai(g, pts, c, w=2.4, k=(.14, -.24), kind='min', a=.22):
    path = pts if isinstance(pts, skia.Path) else S(pts)
    ob(g, path, [shade(c, k[0]), shade(c, k[1])], w, kind=kind, a=a)
    return path


def nep(g, pts, w, c, k=-.42, a=.6):
    """Nếp vải: một nét tối, một nét sáng sát cạnh."""
    g.curve(pts, w, shade(c, k), a)
    g.curve([(x + w * .8, y + w * .2) for x, y in pts], w * .55, shade(c, .4), a * .6)


def va(g, pts, c, stitch='#e8dcc0'):
    """Miếng vá có mũi khâu."""
    ob(g, L(pts), [shade(c, .10), shade(c, -.14)], 1.8, kind='min', a=.25)
    cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    dash(g, [(lerp(x, cx, .16), lerp(y, cy, .16)) for x, y in [*pts, pts[0]]], 1.7, 5, 4.5, stitch, .9)


def rom(g, x, y, w, h, key, c='#cfb06a', n=16, a=.95):
    r = rnd(key)
    for _ in range(n):
        q, k = x + r.uniform(-w / 2, w / 2), r.uniform(-1, 1)
        g.curve([(q, y), (q + k * h * .4, y - h * r.uniform(.3, .7)), (q + k * h * r.uniform(.6, 1.1), y - h * r.uniform(.5, 1.))], r.uniform(1.6, 2.6), shade(c, r.uniform(-.3, .22)), a)


# ================================================================ chữ vạch, dấu
def cot_chu(g, q, cols, key, w=2., c=MUC, a=.85, day_=.9, n=9, u0=.12, u1=.88, v0=.08, v1=.94, trai=False):
    """Cột chữ dọc trừu tượng trong tứ giác q: mỗi chữ là một hai vạch ngắn, không thành chữ thật. day_: phần cột cuối được viết."""
    r = rnd(key)
    for i in range(cols):
        u = lerp(u1, u0, (i + .5) / cols) if not trai else lerp(u0, u1, (i + .5) / cols)
        hw = (u1 - u0) / cols * .30
        end = v1 if i < cols - 1 else lerp(v0, v1, day_)
        dv = (v1 - v0) / n
        v = v0
        while v + dv * .6 < end:
            k = r.random()
            if k < .45:
                g.line([q(u - hw, v + dv * .3), q(u + hw, v + dv * .3)], w, c, a)
                if k < .2:
                    g.line([q(u, v + dv * .1), q(u, v + dv * .7)], w, c, a)
            elif k < .8:
                g.line([q(u - hw * .8, v + dv * .15), q(u + hw * .7, v + dv * .6)], w, c, a)
            else:
                g.line([q(u, v + dv * .1), q(u, v + dv * .65)], w * 1.1, c, a)
            v += dv


def dong_chu(g, q, rows, key, w=1.6, c=MUC, a=.8, u0=.10, u1=.90, v0=.12, v1=.90, dut=True, phai=False):
    """Dòng chữ ngang trừu tượng: mỗi dòng vài đoạn vạch dài ngắn. phai: dòng dạt lề phải (chữ viết từ phải sang)."""
    r = rnd(key)
    for i in range(rows):
        v = lerp(v0, v1, i / max(1, rows - 1))
        e = r.uniform(.72, 1.) if i % 5 != 4 else r.uniform(.3, .55)
        u = 0.
        while u < e:
            s = r.uniform(.10, .26) if dut else e
            a0, a1 = u, min(e, u + s)
            if phai:
                a0, a1 = 1 - a0, 1 - a1
            p0, p1 = q(lerp(u0, u1, a0), v), q(lerp(u0, u1, a1), v)
            g.line([p0, p1], w, c, a)
            u += s + .035


def trien(g, x, y, r, c='#a8322a', hinh=0, a=1.):
    """Dấu sáp tròn mép chảy, giữa có hình trừu tượng (vòng, tia), không phải huy hiệu nào."""
    k = rnd(f'sáp{hinh}')
    pts = [(x + r * k.uniform(.92, 1.12) * math.cos(i / 11 * TAU), y + r * k.uniform(.92, 1.12) * math.sin(i / 11 * TAU)) for i in range(11)]
    ob(g, S(pts), [shade(c, .24), shade(c, -.30)], max(1.4, r * .13))
    g.c.drawPath(O(x, y, r * .66, r * .66), g.stroke_paint(shade(c, -.45), max(1., r * .10), a))
    g.c.drawPath(O(x - r * .05, y - r * .05, r * .66, r * .66), g.stroke_paint(shade(c, .35), max(.8, r * .06), .7 * a))
    for i in range(3 + hinh):
        t = -math.pi / 2 + i * TAU / (3 + hinh)
        g.line([(x, y), (x + r * .42 * math.cos(t), y + r * .42 * math.sin(t))], max(1., r * .12), shade(c, -.5), a)


def dau_son(g, q, u0, v0, u1, v1, c='#b3362a', a=.86):
    """Dấu son vuông đóng trên giấy: khung và vài vạch gấp khúc trừu tượng, mực lấm tấm."""
    P = lambda u, v: q(lerp(u0, u1, u), lerp(v0, v1, v))
    s = math.dist(P(0, 0), P(1, 0))
    g.line([P(0, 0), P(1, 0), P(1, 1), P(0, 1), P(0, 0)], max(1.2, s * .10), c, a)
    for pts in ([(.24, .22), (.24, .78), (.48, .78)], [(.48, .24), (.48, .54), (.78, .54)], [(.78, .22), (.62, .22)], [(.78, .76), (.62, .76)]):
        g.line([P(*p) for p in pts], max(1., s * .09), c, a)


def so(g, n, x, y, size, c='#f2ecdc', a=1., rot=0.):
    """Chữ số viết tay hoặc quét vôi: tâm ở (x, y)."""
    with g.at(x, y, rot=rot):
        g.text(str(n), 0, size * .34, size, c, a, 'Regular', 'center')


def lua(g, x, y, w, h, a=1., key=0, c0='#ff8a2e', c1='#ffd98a'):
    """Lửa thấp bè ngang: vài lưỡi lửa liền chân, đáy ở y."""
    keep, g.tint = g.tint, None
    n = max(3, int(w / (h * .42)))
    for lop, cc, k in ((0, c0, 1.), (1, c1, .58)):
        pts = [(x - w / 2 * (1 - .12 * lop), y)]
        for i in range(n):
            u = (i + .5) / n
            hh = h * k * (.62 + .38 * math.sin(g.t * (7.3 + i % 3) + i * 1.9 + key)) * (.6 + .4 * math.sin(math.pi * u))
            xx = x + (u - .5) * w * (1 - .16 * lop)
            pts += [(xx + 3 * math.sin(g.t * 6 + i + key), y - hh), (xx + w / n / 2, y - hh * .32)]
        pts[-1] = (x + w / 2 * (1 - .12 * lop), y)
        g.poly([*pts, (x, y + h * .06)], cc, outline=False, smooth=True, shade_k=0, alpha=a * (.92 if lop else .85))
    g.glow(x, y - h * .3, max(w, h) * .8, c0, .42 * a)
    g.tint = keep


# ================================================================ nước, đất
def song(g, x0, x1, y, h=26, c='#4f7f8c', key='nước', a=1.):
    """Vạt nước nhìn chếch: đặt vật nổi lên trên, vài vạch lấp lánh trôi chậm, hai đầu tan dần."""
    p = O((x0 + x1) / 2, y, (x1 - x0) / 2, h)
    m = (x0 + x1) / 2
    sh = skia.GradientShader.MakeLinear([(x0, y), (x1, y)], [color(g.shift(c), 0), color(g.shift(c), .85 * a), color(g.shift(shade(c, -.14)), .85 * a), color(g.shift(c), 0)], [0, .24, .76, 1.])
    g.c.drawPath(p, skia.Paint(Shader=sh, AntiAlias=True, Dither=True))
    r = rnd(key)
    for i in range(int((x1 - x0) / 46)):
        u, v = r.uniform(-.86, .86), r.uniform(-.72, .72)
        if u * u + v * v > .86:
            continue
        ln, ph = r.uniform(10, 34), r.uniform(0, 6.28)
        xx, yy = m + u * (x1 - x0) / 2 + 7 * math.sin(g.t * .7 + ph), y + v * h
        k = .5 + .5 * math.sin(g.t * 1.3 + ph)
        g.curve([(xx - ln, yy), (xx, yy - 1.6 * math.sin(g.t + ph)), (xx + ln, yy)], 2.2, shade(c, .55), (.25 + .45 * k) * a * (1 - abs(u)))


def mo_dat(g, x, y, rx, h, c='#7d6447', key='mô', da=8):
    """Mô đất thấp để cắm cọc, cắm mai."""
    r = rnd(key)
    n = 9
    up = [(x - rx + 2 * rx * i / n, y - h * math.sin(math.pi * i / n) * r.uniform(.82, 1.12)) for i in range(n + 1)]
    ob(g, S([*up, (x + rx * .6, y + h * .16), (x, y + h * .22), (x - rx * .6, y + h * .16)]), [shade(c, .16), shade(c, -.32)], 2.2, kind='dat', a=.5)
    for _ in range(da):
        q, s = r.uniform(-.92, .92), r.uniform(2, 4.4)
        g.ellipse(x + rx * q, y - h * .5 * (1 - q * q) + r.uniform(0, h * .5), s, s * .6, shade(c, r.uniform(-.4, .3)), outline=False, shade_k=0)


# ================================================================ chân thú: hai đốt, giậm đúng nhịp với quãng đường
def nhip(p, A, up, tua=.62):
    """Pha bước p (vòng) → (dời ngang, nhấc): `tua` vòng đầu bàn chân đứng yên trên đất (lùi đều so với thân), phần còn lại đưa tới trước."""
    p %= 1.
    if p < tua:
        return lerp(A, -A, p / tua), 0.
    k = (p - tua) / (1 - tua)
    return lerp(-A, A, ease(k)), up * math.sin(math.pi * k)


def chan(g, hip, foot, l1, l2, side, w0, w1, c, mong='#3a2f28', gu=1., w=2.4, hx=0.):
    """Chân thú: hông/vai → gối → móng. side +1 gối đưa ra trước, −1 ra sau; w0, w1 bề dày trên, dưới."""
    dx, dy = foot[0] - hip[0], foot[1] - hip[1]
    h = math.hypot(dx, dy) or 1e-6
    d = clamp(h, abs(l1 - l2) + .1, l1 + l2 - .1)
    ux, uy = dx / h, dy / h
    al = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    s = side * math.sqrt(max(0., l1 * l1 - al * al))
    kx, ky = hip[0] + al * ux + s * uy, hip[1] + al * uy - s * ux
    fx, fy = hip[0] + d * ux, hip[1] + d * uy
    wk = lerp(w0, w1, .62)
    up = tube([hip, (lerp(hip[0], kx, .55), lerp(hip[1], ky, .55)), (kx, ky)], w0, wk * gu)
    dn = tube([(kx, ky), (lerp(kx, fx, .5), lerp(ky, fy, .5)), (fx, fy - w1 * .3)], wk * gu, w1)
    p = skia.Op(up, dn, skia.PathOp.kUnion_PathOp)
    ob(g, p, [shade(c, .12), shade(c, -.24)], w)
    return (kx, ky), (fx, fy)


def bo_keo(g, di=0., c='#b98a55', sung='ngan', gu=.0, vet=None, che=True):
    """Bò kéo nhìn ngang, đầu về +x, gốc ở mặt đất dưới bụng, vai x≈66 cao ≈206. di: quãng đi (px), bước khớp mặt đất.
    sung: 'ngan' sừng ngắn cong lên, 'dai' sừng lưỡi liềm dài; gu: u vai 0..1; vet: màu mảng lông; che: dây thừng mũi."""
    br = 1.3 * math.sin(g.t * 1.6)
    A, up, k = 27., 15., di / 88.
    st = [nhip(k + q, A, up) if di else (0., 0.) for q in (0., .5, .25, .75)]                     # sau gần, sau xa, trước gần, trước xa
    dk = shade(c, -.40)
    mong = '#33291f'

    def leg(x, y, front, s, far):
        cc = shade(c, -.32) if far else shade(c, -.05)
        off = s[0] + (0 if front else -6)
        fx, fy = x + off, -9 - s[1]
        _, f = chan(g, (x, y), (fx, fy), 59 if front else 62, 59 if front else 62, 1 if front else -1, 30 if front else 40, 12, cc)
        ob(g, L([(f[0] - 8, f[1] - 4), (f[0] + 8, f[1] - 4), (f[0] + 12, f[1] + 9), (f[0] - 9, f[1] + 9)]), [shade(mong, .16), mong], 2.)
    sw = 7 * math.sin(g.t * 1.25) + 3 * math.sin(g.t * 2.7)
    tail = [(-124, -182), (-140, -156), (-141 + sw * .4, -118), (-136 + sw, -82)]
    net(g, tail, 5, c, 3.4)
    ob(g, S([(-136 + sw, -88), (-145 + sw, -66), (-137 + sw * 1.25, -42), (-127 + sw, -66)]), ['#5a4330', '#2f2119'], 2)
    leg(-78, -128, False, st[1], True)
    leg(84, -124, True, st[3], True)
    hump = 26 * gu
    body = S([(-126, -152), (-122, -186), (-92, -198), (-34, -190 - br * .3), (24, -194), (48, -206 - hump * .8), (70, -209 - hump), (92, -200 - hump * .2), (108, -156), (94, -112), (50, -88 + br), (-18, -80 + br), (-78, -92), (-116, -116)])
    ob(g, body, [shade(c, .26), c, shade(c, -.42)], 3, (0, -212), (0, -80), kind='min', a=.2)
    if vet:
        with g.clip(body):
            for pts in ([(-70, -204), (-24, -204), (-8, -166), (-34, -134), (-74, -150)], [(10, -120), (40, -128), (58, -96), (20, -76)]):
                g.poly(pts, vet, outline=False, smooth=True, shade_k=0, alpha=.9)
    leg(-98, -130, False, st[0], False)
    leg(66, -124, True, st[2], False)
    with g.clip(body):
        g.curve([(-88, -180), (-98, -152), (-88, -124)], 3, dk, .55)
        for x in (8, 26, 44):
            g.curve([(x, -162), (x + 5, -134), (x, -108)], 2.4, dk, .30)
        g.curve([(70, -186), (54, -154), (62, -118)], 3, dk, .5)
    nod = 2. * math.sin(g.t * .9) + (2.4 * math.sin(TAU * k * 2) if di else 0)
    with g.at(88, -182, rot=nod):
        yem = S([(-26, -26), (8, -30), (34, -34), (54, -24), (58, 2), (44, 26), (30, 50), (16, 82), (-2, 84), (-16, 50), (-34, 16)])
        ob(g, yem, [shade(c, .22), c, shade(c, -.38)], 2.8, (0, -34), (0, 84), kind='min', a=.2)
        with g.clip(yem):
            for q in (0, 14, 28):
                g.curve([(-22 + q, 4 + q * .2), (-14 + q, 36), (-6 + q * .6, 78)], 2.4, dk, .42)
        g.poly([(-34, -12), (-16, -30), (6, -22), (-6, 30), (-24, 26)], c, outline=False, smooth=True, shade_k=0)      # che mối nối cổ với vai
        horn = [(46, -32), (44, -48), (54, -58), (62, -60)] if sung == 'ngan' else [(44, -32), (24, -52), (20, -82), (40, -106), (58, -108)]
        far = [(x + 5, y + 2) for x, y in horn]
        ob(g, tube(far, 9 if sung == 'ngan' else 12, 2.4), ['#a8977a', '#6d5c44'], 2.2)
        chew = 1.6 * math.sin(g.t * 4.1)
        ob(g, S([(50, 12), (74, 26 + chew), (92, 44 + chew), (102, 48 + chew), (100, 36), (80, 10)]), [shade(c, -.08), shade(c, -.42)], 2.2)
        head = S([(32, -26), (50, -36), (72, -28), (94, 8), (112, 30), (110, 44), (96, 45), (74, 30), (50, 20), (34, 4)])
        ob(g, head, [shade(c, .28), c, shade(c, -.28)], 2.8, (60, -36), (62, 42), kind='min', a=.2)
        ob(g, S([(96, 14), (111, 26), (116, 38), (107, 46), (94, 43), (90, 28)]), ['#e3cdb0', '#a5876a'], 2.)
        g.ellipse(107, 32, 3.4, 2.5, '#2c1f1a', outline=False, shade_k=0, rot=40)
        blink = 1. if (g.t * .31) % 1 > .03 else .15
        g.ellipse(67, -4, 5.4, 5 * blink, '#1c1512', outline=False, shade_k=0)
        if blink == 1:
            g.ellipse(65.6, -5.8, 1.7, 1.5, '#fff8e8', outline=False, shade_k=0)
        g.curve([(59, -11), (67, -12.4), (75, -6)], 2.6, dk)
        with g.at(40, -20, rot=6 * math.sin(g.t * 2.2) * max(0., math.sin(g.t * .63))):
            ob(g, S([(2, -4), (-14, -13), (-32, -9), (-27, 4), (-6, 8)]), [shade(c, .1), shade(c, -.3)], 2.4)
            g.poly([(-4, 0), (-15, -6), (-25, -4), (-15, 3)], '#d2a68e', outline=False, smooth=True, shade_k=0)
        ob(g, tube(horn, 10 if sung == 'ngan' else 14, 2.4), ['#6d5840', '#dccaa4', '#efe0bf'], 2.4, (0, horn[-1][1]), (0, horn[0][1]))
        if che:
            for q, w in (('#4a371f', 4.6), ('#a98a55', 2.8)):
                g.curve([(60, 22), (72, 4), (88, -4)], w, q)
                g.curve([(60, 22), (38, 10), (30, -14)], w, q)


__all__ = ['TAU', 'MUC', 'ease', 'tube', 'rnd', 'thang', 'cyl', 'lan_ngang', 'under', 'bat_tron', 'hop', 'quad', 'manh', 'dots', 'dash', 'rod', 'day', 'net', 'nut', 'vai', 'nep', 'va', 'rom',
           'cot_chu', 'dong_chu', 'trien', 'dau_son', 'so', 'lua', 'song', 'mo_dat', 'nhip', 'chan', 'bo_keo', *_GOC]
