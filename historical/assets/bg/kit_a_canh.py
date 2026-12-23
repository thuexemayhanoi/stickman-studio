"""Hàm vẽ dùng chung của HC-BG-033..076: trời, núi, nước, cây, mưa tuyết, vật liệu xây và đồ đạc nhỏ của nền.

Cùng quy ước với _kit.py: nhận `g` (Pen), không viền mực, màu gốc trung tính ban ngày, `key` là khóa ngẫu nhiên cố định.
Hàm có chữ (sống) đọc g.t, chỉ gọi trong lớp live.
"""
from ._kit import *


# ================================================================ tiện ích
def truoc(c, k=1.62):
    """Bù độ tối lõi áp lên các lớp đứng trước nhân vật (độ sâu > 1); giữ nguyên sắc khi màu đã sáng."""
    q = rgb(c)
    k = min(k, 255 / max(1, *q))
    return tuple(round(v * k) for v in q)


def E(g, x, y, rx, ry, c, a=1., rot=0.):
    g.ellipse(x, y, rx, ry, c, outline=False, shade_k=0, rot=rot, alpha=a)


def Q(g, pts, c, a=1., k=0.):
    g.poly(pts, c, outline=False, shade_k=k, alpha=a)


def B(g, x, y, w, h, c, r=0., k=0., a=1.):
    g.rect(x, y, w, h, c, outline=False, r=r, shade_k=k, alpha=a)


def song(rnd, n=3):
    """Hàm nhấp nhô ngẫu nhiên trong khoảng −1..1, dùng cho sống núi, bờ nước, mép đất."""
    q = [(rnd.uniform(.7, 1.3) * 2.1 ** i, rnd.uniform(0, 6.28), .55 ** i) for i in range(n)]
    s = sum(w for _, _, w in q)
    return lambda u: sum(w * math.sin(u * f + p) for f, p, w in q) / s


def khoi_tru(g, x, y, w, h, c, d=0., cao=0., sang=1, dinh=None):
    """Khối hộp nhìn chéo: mặt trước (x, y là góc dưới trái), mặt bên rộng d (âm là bên trái), mặt trên dày cao."""
    f = L([(x, y), (x, y - h), (x + w, y - h), (x + w, y)])
    fill(g, f, [shade(c, .10 * sang), shade(c, -.10)])
    if d:
        a = x + w if d > 0 else x
        fill(g, L([(a, y), (a, y - h), (a + d, y - h - cao), (a + d, y - cao)]), [shade(c, -.26 * sang - .06), shade(c, -.44)])
    if cao:
        fill(g, L([(x, y - h), (x + d, y - h - cao), (x + w + d, y - h - cao), (x + w, y - h)]), [dinh or shade(c, .34), dinh or shade(c, .22)])
    return f


# ================================================================ trời
def may_dai(g, x, y, w, h, c, a, s, sx=3., off=(0, 0)):
    """Mây dài từ vân khói, mép trên và mép dưới tan dần để không lộ khung chữ nhật."""
    g.c.saveLayer(None, None)
    smoke_tex(g, R(x, y, w, h), c, a, s, sx=sx, off=off)
    p = skia.Paint(BlendMode=skia.BlendMode.kDstIn)
    p.setShader(skia.GradientShader.MakeLinear([(0, y), (0, y + h)], [0x00000000, 0xFF000000, 0xFF000000, 0x00000000], [0., .3, .5, 1.]))
    g.c.drawRect(skia.Rect.MakeXYWH(x - 60, y - 60, w + 120, h + 120), p)
    g.c.restore()


def may_dun(g, x, y, w, h, sang='#fff4e0', bong='#a9a4b0', key='', a=1., n=15):
    """Mây đùn: chùm quầng, bụng sẫm, đỉnh sáng."""
    rnd = g.rng(f'mây{key}{x}')
    for _ in range(n):
        u = rnd.uniform(-1, 1)
        r = h * (1.15 - .75 * abs(u)) * rnd.uniform(.7, 1.15)
        g.glow(x + u * w * .8, y + h * .35 + rnd.uniform(-4, 4), r * 1.9, g.shift(bong), .5 * a, 'SrcOver', sy=.62)
        g.glow(x + u * w * .8 + 12 * g.light.dx, y - r * .35, r * 1.6, g.shift(sang), .72 * a, 'SrcOver', sy=.74)


def nen_troi(g, colors, stops=None, y0=-300, y1=700):
    g.vgrad(-500, y0, 2920, y1 - y0, colors, stops)


def mat_troi(g, x, y, r=90, c='#fff3c8', quang='#ffd08a', a=.6, lan=8):
    g.glow(x, y, r * lan, quang, a * .7)
    g.glow(x, y, r * 2.6, c, a)
    g.glow(x, y, r, '#fffaf0', 1., 'SrcOver', core=.5)


def trang(g, x, y, r=34, c='#f1f0e2', khuyet=0., a=.5):
    """Trăng; khuyet −1..1 là độ lệch của bóng che."""
    g.glow(x, y, r * 7, '#9fb4e0', a * .55)
    g.glow(x, y, r * 2.4, '#d5def2', a)
    d = O(x, y, r, r)
    if khuyet:
        d = skia.Op(d, O(x + r * khuyet, y - r * .18, r * .96, r * .96), skia.PathOp.kDifference_PathOp)
    g.path(d, c, outline=False, shade_k=0)
    if not khuyet:
        for u, v, q in ((-.3, -.2, .26), (.25, .2, .2), (-.05, .42, .16), (.35, -.35, .12)):
            E(g, x + u * r, y + v * r, q * r, q * r * .8, '#c9ccc4', .5)


# ================================================================ núi, đồi
def nui(g, y, h, c, key, f=.004, duoi=None, y1=None, x0=-520, x1=2460, step=20, gai=0., vien=None, a=1.):
    """Một dãy núi: sống lượn (gai>0 thêm đỉnh nhọn), chân tan vào màu `duoi`. Trả về các điểm sống núi."""
    rnd = g.rng(key)
    w, z = song(rnd, 4), song(rnd, 3)
    pts = []
    for x in range(int(x0), int(x1) + step, step):
        v = .5 + .5 * w(x * f)
        if gai:
            v = lerp(v, 1 - abs(z(x * f * 1.7)), gai) + gai * .10 * z(x * f * 9)
        pts.append((x, y - h * v))
    y1 = y1 or y + h * .8
    fill(g, L([(x0, y1), *pts, (pts[-1][0], y1)]), [c, duoi or shade(c, .2)], (0, y - h), (0, y1), a=a)
    if vien:
        g.line(pts, 2.4, vien, .55 * a)
    return pts


def suon(g, pts, c_toi, c_sang, key, sau=160, a=.5, phai=1):
    """Nếp sườn núi: từ mỗi đỉnh rẽ xuống một mảng khuất và một mảng sáng, cho núi có khối."""
    rnd = g.rng(key)
    for i in range(2, len(pts) - 2):
        (x, y) = pts[i]
        if y <= pts[i - 1][1] and y < pts[i + 1][1]:
            d = sau * rnd.uniform(.6, 1.2)
            for s, c in ((-phai, c_toi), (phai, c_sang)):
                q, px, py = [(x, y)], x, y
                for _ in range(4):
                    px += s * d * rnd.uniform(.10, .34)
                    py += d * rnd.uniform(.16, .3)
                    q.append((px, py))
                q += [(x + s * d * .16, y + d * .86), (x - s * d * .04, y + d * .4)]
                fill(g, L(q), [(c, a), (c, 0.)], (0, y), (0, y + d))


def tuyet_dinh(g, pts, sau, c='#f2f6fb', bong='#aebfd8', key='', a=.95, nguong=None):
    """Tuyết trên sống núi: mép dưới răng cưa, mặt khuất ngả xanh."""
    rnd = g.rng(f'tuyết{key}')
    top = min(p[1] for p in pts)
    nguong = nguong or top + sau * 2
    dn = [(x + rnd.uniform(-8, 8), y + max(0., sau * clamp((nguong - y) / (nguong - top)) * rnd.uniform(.25, 1.2))) for x, y in pts]
    fill(g, L(pts + dn[::-1]), [c, mix(c, bong, .5)], a=a)
    for i in range(1, len(pts) - 1):
        if pts[i + 1][1] > pts[i][1]:
            Q(g, [pts[i], pts[i + 1], dn[i + 1], dn[i]], bong, .55 * a)


def nui_voi(g, x, y, w, h, c='#8f9c98', key='voi', cay='#4d6b45', a=1.):
    """Núi đá vôi đứng: vách dựng, đỉnh tròn, cây bám sườn."""
    rnd = g.rng(f'{key}{x}')
    L_, R_, lech = [], [], rnd.uniform(-.14, .14) * w
    for i in range(9):
        v = i / 8
        r = w * max(.17, .5 * (1 - v ** 3.4) ** .46)
        L_.append((x + lech * v - r * rnd.uniform(.93, 1.05), y - h * v * (1 if i < 8 else rnd.uniform(.97, 1.))))
        R_.append((x + lech * v + r * rnd.uniform(.93, 1.05), y - h * v * (1 if i < 8 else rnd.uniform(.94, 1.))))
    p = S(L_ + R_[::-1])
    fill(g, p, [shade(c, .22), c, shade(c, .10)], a=a)
    with g.clip(p):
        for i in range(int(w / 16)):
            u = rnd.uniform(-.5, .5)
            y0 = y - h * rnd.uniform(.2, .95)
            g.curve([(x + u * w, y0), (x + u * w + rnd.uniform(-10, 10), y0 + h * .2), (x + u * w * 1.05, y0 + h * rnd.uniform(.3, .6))], rnd.uniform(2, 7), shade(c, rnd.choice((-.35, -.25, .35))), .35 * a)
        for i in range(int(w / 14)):
            u, v = rnd.uniform(-.5, .5), rnd.random() ** .8
            E(g, x + u * w, y - h * v, rnd.uniform(.04, .10) * w, rnd.uniform(.02, .05) * w, shade(cay, rnd.uniform(-.25, .3)), .8 * a)
    for i in range(12):                                                          # cây bụi viền đỉnh và vai núi
        q = (L_ + R_)[rnd.choice((5, 6, 7, 8, 14, 15, 16, 17))]
        E(g, lerp(q[0], x + lech, rnd.uniform(0, .5)), q[1] + rnd.uniform(-.01, .04) * h, rnd.uniform(.05, .10) * w, rnd.uniform(.02, .045) * w, shade(cay, rnd.uniform(-.2, .3)), .9 * a)
    return p


# ================================================================ nước
def mat_nuoc(g, y0, y1, colors, key='nước', x0=-500, x1=2420, n=70, c=None, a=.35, stops=None, path=None):
    """Mặt nước: chuyển sắc theo khoảng cách và vệt gợn ngang to dần về gần."""
    p = path or R(x0, y0, x1 - x0, y1 - y0)
    fill(g, p, colors, (0, y0), (0, y1), stops)
    rnd = g.rng(key)
    c = c or '#ffffff'
    with g.clip(p):
        for _ in range(n):
            v = rnd.random() ** 1.7
            y, w = lerp(y0 + 2, y1, v), lerp(30, 240, v) * rnd.uniform(.4, 1.3)
            x = rnd.uniform(x0, x1)
            q = c if rnd.random() < .6 else shade(colors[-1] if isinstance(colors[-1], str) else '#223344', -.5)
            E(g, x, y, w, lerp(.8, 3.4, v), q, a * rnd.uniform(.3, 1.))
    return p


def lap_lanh(g, x0, x1, y0, y1, c='#fff2cf', a=.7, n=40, key='lấp lánh', w0=6, w1=60, sp=1.4):
    """(sống) Ánh lấp lánh trên mặt nước: vệt ngắn sáng tắt lệch pha."""
    rnd = g.rng(key)
    for _ in range(n):
        v = rnd.random() ** 1.3
        x, y, p, w = rnd.uniform(x0, x1), lerp(y0, y1, v), rnd.uniform(0, 6.28), lerp(w0, w1, v) * rnd.uniform(.5, 1.2)
        k = max(0., math.sin(g.t * sp * rnd.uniform(.6, 1.3) + p)) ** 2
        if k > .05:
            g.line([(x - w / 2 + 4 * math.sin(g.t * .5 + p), y), (x + w / 2, y)], lerp(1.2, 3.2, v), c, a * k)


def soi_bong(g, fn, y, a=.4, x0=-500, x1=2420, h=400, mo=3., sy=-1.):
    """Vẽ lại fn lật ngược qua đường nước y, mờ và nhạt dần xuống dưới."""
    g.c.saveLayer(skia.Rect.MakeLTRB(x0, y, x1, y + h), skia.Paint(Alphaf=a, ImageFilter=skia.ImageFilters.Blur(mo * 2.2, mo * .6)))
    g.c.save()
    g.c.translate(0, y)
    g.c.scale(1, sy)
    g.c.translate(0, -y)
    fn(g)
    g.c.restore()
    p = skia.Paint(BlendMode=skia.BlendMode.kDstIn)
    p.setShader(skia.GradientShader.MakeLinear([(0, y), (0, y + h)], [0xFF000000, 0x00000000]))
    g.c.drawRect(skia.Rect.MakeLTRB(x0, y, x1, y + h), p)
    g.c.restore()


# ================================================================ mưa, tuyết, bụi (sống)
def hat_mua(g, n=150, x0=-300, x1=2220, y0=-200, y1=1150, dai=46, xien=-9, c='#dfe9f2', a=.34, w=1.8, sp=1.9, key='mưa'):
    rnd, p, h = g.rng(key), skia.Path(), y1 - y0
    for _ in range(n):
        u = (rnd.random() + g.t * sp * rnd.uniform(.85, 1.15)) % 1.
        x, y, d = rnd.uniform(x0, x1) + xien / dai * h * (u - .5), y0 + h * u, dai * rnd.uniform(.6, 1.2)
        p.moveTo(x, y)
        p.lineTo(x + xien * d / dai, y + d)
    g.c.drawPath(p, g.stroke_paint(c, w, a))


def giot(g, x0, x1, y0, y1, n=30, c='#e6eef4', a=.5, key='giọt', r=22, sp=1.6):
    """Vòng tròn mưa nảy trên mặt đất ướt."""
    rnd = g.rng(key)
    for _ in range(n):
        v, p = rnd.random(), rnd.random()
        k = math.floor(g.t * sp + p)
        u = (g.t * sp + p) % 1.
        q = g.rng(f'{key}{_}{k}')
        x, y, s = q.uniform(x0, x1), lerp(y0, y1, q.random()), q.uniform(.5, 1.)
        z = lerp(.5, 1.3, (y - y0) / max(1., y1 - y0)) * s
        g.c.drawPath(O(x, y, r * u * z, r * .30 * u * z), g.stroke_paint(c, 1.8, a * (1 - u)))


def rem_mua(g, x0, x1, y0, y1, c='#e2ecf3', a=.5, n=46, key='rèm mưa', sp=2.4):
    """Nước nhỏ dòng từ mép mái xuống."""
    rnd, p = g.rng(key), skia.Path()
    for i in range(n):
        x = lerp(x0, x1, (i + rnd.uniform(.2, .8)) / n)
        o = rnd.random()
        for j in range(3):
            u = (g.t * sp * rnd.uniform(.9, 1.1) + o + j / 3) % 1.
            y = y0 + (y1 - y0) * u ** 1.6
            p.moveTo(x, y)
            p.lineTo(x, min(y1, y + 26 + 30 * u))
    g.c.drawPath(p, g.stroke_paint(c, 2.2, a))


def tuyet_roi(g, n=90, x0=-300, x1=2220, y0=-150, y1=1120, c='#f4f7fb', a=.85, r=3.4, sp=.09, key='tuyết rơi', gio=60):
    rnd, h = g.rng(key), y1 - y0
    p = skia.Path()
    for _ in range(n):
        o, q, z = rnd.random(), rnd.uniform(0, 6.28), rnd.uniform(.5, 1.)
        u = (o + g.t * sp * lerp(.7, 1.3, z)) % 1.
        x = rnd.uniform(x0, x1) + gio * u + 16 * math.sin(g.t * .8 + q)
        p.addCircle(x, y0 + h * u, r * z)
    g.c.drawPath(p, g.paint(c, a))


def bui(g, x0, x1, y0, y1, n=36, c='#ffe6ae', a=.7, r=2.2, key='bụi', sp=.05):
    """Hạt bụi trong nắng, trôi lờ lững."""
    rnd = g.rng(key)
    for _ in range(n):
        o, q = rnd.random(), rnd.uniform(0, 6.28)
        u = (o + g.t * sp) % 1.
        x = rnd.uniform(x0, x1) + 22 * math.sin(g.t * .3 + q)
        E(g, x, lerp(y1, y0, u), r * rnd.uniform(.5, 1.2), r * rnd.uniform(.5, 1.2), c, a * math.sin(math.pi * u) * (.55 + .45 * math.sin(g.t * 1.3 + q)))


def tan_lua(g, x, y, h, w=80, n=14, c='#ffb04a', key='tàn', gio=40, sp=.22):
    rnd, keep = g.rng(key), g.tint
    g.tint = None
    for _ in range(n):
        o, q = rnd.random(), rnd.uniform(-1, 1)
        u = (o + g.t * sp * rnd.uniform(.7, 1.3)) % 1.
        E(g, x + q * w * (.3 + u) + gio * u * u + 9 * math.sin(g.t * 2 + o * 9), y - h * u, 2.6 * (1 - u) + .8, 2.6 * (1 - u) + .8, c, (1 - u) ** .7)
    g.tint = keep


def ngon_lua(g, x, y, h, a=1.):
    """Bếp lửa: ba bốn ngọn chụm, không quầng."""
    for dx, k, p in ((-.34, .62, 1.), (.30, .70, 2.6), (.05, 1., 0.), (-.10, .45, 4.)):
        flame(g, x + dx * h, y, h * k, a, phase=p + x)


def cui(g, x, y, w, c='#4a3527'):
    """Đống củi cháy: thanh gỗ chụm và than hồng."""
    contact(g, x, y + 4, w * .7, 9, .5)
    E(g, x, y, w * .52, w * .10, '#2b1d18')
    keep, g.tint = g.tint, None
    E(g, x, y - 2, w * .36, w * .07, '#c9531f')
    E(g, x, y - 3, w * .2, w * .04, '#ffb45a')
    g.tint = keep
    for a, b in ((-.5, .22), (.5, -.2), (-.32, .42), (.36, -.4)):
        timber(g, [(x + a * w, y + 5), (x + b * w, y - w * .16)], w * .10, w * .07, c=c, grain=0)


# ================================================================ cây
def thong(g, x, y, h, c='#3f5a45', key='thông', w=.34, tang=7, tuyet=None, than='#4a3a30'):
    """Cây lá kim nhiều tầng, mép răng cưa; tuyet là màu tuyết phủ."""
    rnd = g.rng(f'{key}{x}')
    timber(g, [(x, y), (x, y - h * .5)], h * .035, h * .02, c=than, grain=0)
    for i in range(tang):
        v = i / tang
        yb, yt = y - h * (.10 + .80 * v), y - h * (.10 + .80 * v + 1.5 / tang * .62 + .08)
        r = h * w * .5 * (1 - v) ** .85 + h * .015
        n = 6
        q = [(x, yt)] + [(x + r * (j / n), lerp(yt, yb, (j / n) ** .8) + (h * .012 if j % 2 else -h * .006)) for j in range(1, n + 1)]
        q += [(x + r * u, yb + h * rnd.uniform(.004, .03)) for u in (.62, .3, 0, -.3, -.62)]
        q += [(x - r * (j / n), lerp(yt, yb, (j / n) ** .8) + (h * .012 if j % 2 else -h * .006)) for j in range(n, 0, -1)]
        fill(g, L(q), [shade(c, .20), shade(c, -.28)], (x + r * g.light.dx, yt), (x - r * g.light.dx, yb))
        if tuyet:
            fill(g, S([(x, yt - 2), (x + r * .5, lerp(yt, yb, .5)), (x + r * .95, yb - 2), (x + r * .3, yb - h * .03), (x, yb - h * .045), (x - r * .35, yb - h * .028), (x - r * .92, yb - 2), (x - r * .5, lerp(yt, yb, .5))]), [tuyet, shade(tuyet, -.14)], a=.9)


def bach_duong(g, x, y, h, c='#c9a13f', key='dương', w=.16, than='#8a7a64'):
    """Cây dương thân thẳng, tán hẹp vươn đứng."""
    timber(g, [(x, y), (x + h * .01, y - h * .9)], h * .03, h * .008, c=than, grain=0)
    rnd = g.rng(f'{key}{x}')
    for i in range(6):
        v = .22 + i * .13
        foliage(g, x + rnd.uniform(-.02, .02) * h, y - h * v, h * w * .5 * math.sin(math.pi * clamp(v * .86 + .08)) ** .6, h * .11, shade(c, rnd.uniform(-.08, .08)), f'{key}{x}{i}', 40, h * .022)


def lieu(g, x, y, h, c='#7f9a4a', key='liễu', n=34, than='#5c4a3a', gio=0.):
    """Cây liễu: thân cong, tua lá rủ."""
    rnd = g.rng(f'{key}{x}')
    g.limb([(x, y), (x + h * .04, y - h * .3), (x - h * .02, y - h * .56)], h * .075, h * .04, than, outline=False)
    for k in (-1, 1, .3):
        g.limb([(x - h * .01, y - h * .5), (x + k * h * .12, y - h * .7), (x + k * h * .22, y - h * .78)], h * .035, h * .012, than, outline=False)
    for i in range(n):
        u = rnd.uniform(-1, 1)
        x0, y0 = x + u * h * .30, y - h * (.92 - .20 * u * u) + rnd.uniform(-.03, .03) * h
        d = h * rnd.uniform(.34, .66)
        q = [(x0, y0), (x0 + u * h * .07, y0 + d * .2), (x0 + u * h * .10 + gio, y0 + d * .6), (x0 + u * h * .10 + gio * 1.6, y0 + d)]
        t = shade(c, rnd.uniform(-.34, .26))
        g.curve(q, h * .012, t, .8)
        g.curve([(a + h * .008, b) for a, b in q[1:]], h * .006, shade(t, .2), .6)


def co_cay(g, x, y, h, c='#5f7a45', key='cọ', n=11, than='#7a6450', gio=0., day=False):
    """Cây cọ, chà là hoặc dừa: thân cong, tàu lá tỏa. day=True: thân thẳng dày kiểu chà là."""
    rnd = g.rng(f'{key}{x}')
    k = rnd.uniform(-.06, .06) if day else rnd.uniform(-.16, .16)
    tx, ty = x + k * h, y - h
    g.limb([(x, y), (x + k * h * .3, y - h * .5), (tx, ty)], h * (.07 if day else .045), h * (.055 if day else .028), than, outline=False)
    for i in range(14):
        v = i / 14
        a = h * (.034 if day else .02)
        px, py = x + k * h * v ** 1.6, y - h * v
        g.line([(px - a, py), (px + a, py - h * .008)], h * .006, shade(than, -.4), .5)
    for i in range(n):
        u = lerp(-1.25, 1.25, i / (n - 1)) + rnd.uniform(-.08, .08)
        r = h * rnd.uniform(.30, .40)
        q = [(tx, ty), (tx + math.sin(u) * r * .6 + gio * .3, ty - math.cos(u) * r * .55 - h * .03), (tx + math.sin(u) * r * 1.15 + gio, ty - math.cos(u) * r * .4 + abs(u) * r * .36)]
        t = shade(c, rnd.uniform(-.3, .22))
        g.curve(q, h * .012, shade(t, -.2))
        for j in range(1, 9):
            w = j / 9
            px = (1 - w) ** 2 * q[0][0] + 2 * w * (1 - w) * q[1][0] + w * w * q[2][0]
            py = (1 - w) ** 2 * q[0][1] + 2 * w * (1 - w) * q[1][1] + w * w * q[2][1]
            for s in (-1, 1):
                g.line([(px, py), (px + s * h * .03 + math.sin(u) * h * .03, py + h * .055)], h * .007, t, .9)


def tre(g, x, y, h, c='#6f8a45', key='tre', n=9, gio=0., rong=.22):
    """Bụi tre: thân nhiều đốt ngả ra hai bên, lá nhọn thành chùm."""
    rnd = g.rng(f'{key}{x}')
    for i in range(n):
        u = lerp(-1, 1, (i + rnd.random()) / n)
        hh = h * rnd.uniform(.72, 1.05)
        q = [(x + u * h * .05, y), (x + u * h * rong * .4, y - hh * .5), (x + u * h * rong + gio * .5, y - hh * .85), (x + u * h * rong * 1.6 + gio, y - hh)]
        t = shade(c, rnd.uniform(-.3, .2))
        g.curve(q, h * .014, t)
        g.curve([(a - h * .003, b) for a, b in q], h * .004, shade(t, .4), .6)
        for j in range(9):
            w = rnd.uniform(.45, 1.)
            px, py = lerp(q[1][0], q[3][0], (w - .4) / .6), lerp(q[1][1], q[3][1], (w - .4) / .6)
            for _ in range(4):
                a = rnd.uniform(-1.2, 1.2) + (.5 if u > 0 else -.5)
                d = h * rnd.uniform(.05, .09)
                g.curve([(px, py), (px + math.sin(a) * d * .6, py + d * .3), (px + math.sin(a) * d, py + d * .9)], h * .010, shade(c, rnd.uniform(-.35, .3)), .9)


def lau(g, x0, x1, y, h, c='#a79a62', key='lau', n=40, bong='#d9cba0', gio=0., w=3.):
    """Lau sậy: thân mảnh, lá gập, bông phất."""
    rnd = g.rng(key)
    for _ in range(n):
        x, hh = rnd.uniform(x0, x1), h * rnd.uniform(.55, 1.05)
        k = rnd.uniform(-.12, .16) * hh + gio * rnd.uniform(.7, 1.2)
        t = shade(c, rnd.uniform(-.3, .2))
        g.curve([(x, y), (x + k * .3, y - hh * .55), (x + k, y - hh)], w * rnd.uniform(.7, 1.2), t)
        for s in (-1, 1):
            v = rnd.uniform(.3, .7)
            px, py = x + k * v * .7, y - hh * v
            g.curve([(px, py), (px + s * hh * .10, py - hh * .10), (px + s * hh * .20, py - hh * .01)], w * .8, shade(t, .08), .9)
        if bong and rnd.random() < .7:
            for j in range(5):
                E(g, x + k + j * w * .5 * (1 if k > 0 else -1), y - hh + j * w * 2.4, w * 1.1, w * 2.6, shade(bong, rnd.uniform(-.12, .15)), .8, rot=14 * (1 if k > 0 else -1))


def la_sen(g, x, y, r, c='#6f9464', a=1., dung=0., key=0):
    """Lá sen nằm trên nước (dung=0) hoặc giơ trên cuống cao dung px."""
    if dung:
        g.curve([(x + r * .1, y + dung), (x - r * .04, y + dung * .5), (x, y)], max(1.5, r * .07), shade(c, -.35), a)
    E(g, x, y + r * .05, r, r * .36, shade(c, -.34), a)
    E(g, x, y, r * .97, r * .32, c, a)
    E(g, x + g.light.dx * r * .22, y - r * .05, r * .55, r * .17, shade(c, .22), a * .7)
    if r > 14:
        for i in range(7):
            t = i / 7 * 6.283 + key
            g.line([(x, y - r * .02), (x + math.cos(t) * r * .86, y + math.sin(t) * r * .27)], max(.8, r * .02), shade(c, -.25), .4 * a)


def hoa_sen(g, x, y, r, c='#e9a6b4', dung=0., a=1.):
    if dung:
        g.line([(x, y + dung), (x, y)], max(1.4, r * .12), '#5c7a50', a)
    for k in (-.9, .9, -.5, .5, 0):
        fill(g, S([(x, y + r * .25), (x + k * r - r * .24, y - r * .35), (x + k * r * .9, y - r * (1.05 - .4 * abs(k))), (x + k * r + r * .24, y - r * .35)]), [c, shade(c, .5)], a=a)


# ================================================================ vật liệu xây
def da_tang(g, x0, x1, y0, y1, h=70, c='#b3ab9c', key='đá tảng', path=None, w=(1.2, 2.6), mach=-.45, a=1.):
    """Tường đá đẽo xếp hàng: phiến to nhỏ không đều, gờ trên bắt sáng, mạch hẹp."""
    rnd = g.rng(key)
    g.c.save()
    g.c.clipPath(path or R(x0, y0, x1 - x0, y1 - y0), skia.ClipOp.kIntersect, True)
    B(g, x0, y0, x1 - x0, y1 - y0, shade(c, mach), a=a)
    y = y0
    while y < y1:
        hh = h * rnd.uniform(.82, 1.14)
        x = x0 - rnd.uniform(0, h)
        while x < x1:
            ww = h * rnd.uniform(*w)
            t = shade(c, rnd.uniform(-.13, .12))
            fill(g, R(x + 1.6, y + 1.6, ww - 3.2, hh - 3.2, h * .05), [shade(t, .12), t, shade(t, -.20)], stops=[0, .4, 1], a=a)
            g.line([(x + 5, y + 4), (x + ww - 6, y + 4)], max(1.4, h * .035), shade(t, .42), .55 * a)
            x += ww
        y += hh
    r = R(x0, y0, x1 - x0, y1 - y0)
    tex(g, r, 'dat', 1.5, .30 * a, 'Overlay')
    tex(g, r, 'min', 1., .10 * a, 'Overlay')
    g.c.restore()


def go_tron(g, x0, x1, y0, y1, d=34, c='#8a6a48', key='gỗ tròn', dau=0, path=None):
    """Vách gỗ tròn xếp ngang; dau: −1/1 vẽ đầu gỗ nhô ở mép trái/phải, 2 cả hai."""
    rnd = g.rng(key)
    y = y0
    g.c.save()
    if path is not None:
        g.c.clipPath(path, skia.ClipOp.kIntersect, True)
    while y < y1 - 2:
        t = shade(c, rnd.uniform(-.12, .10))
        fill(g, R(x0, y, x1 - x0, d + 1), [shade(t, -.05), shade(t, .24), t, shade(t, -.52)], stops=[0, .22, .55, 1])
        for _ in range(int((x1 - x0) / 130)):
            q = rnd.uniform(x0, x1)
            g.line([(q, y + d * rnd.uniform(.3, .7)), (q + rnd.uniform(40, 120), y + d * rnd.uniform(.3, .7))], 1.3, shade(t, -.5), .4)
        g.line([(x0, y + d), (x1, y + d)], max(1.6, d * .07), shade(c, -.8), .7, cap='butt')
        for s, X in ((-1, x0), (1, x1)):
            if dau == s or dau == 2:
                E(g, X, y + d * .5, d * .46, d * .50, shade(c, .22))
                for k in (.32, .18):
                    g.c.drawPath(O(X, y + d * .5, d * k, d * k), g.stroke_paint(shade(c, -.25), 1.3, .7))
        y += d
    tex(g, R(x0, y0, x1 - x0, y1 - y0), 'go', 1.2, .22, 'Overlay', rot=90)
    g.c.restore()


def phen(g, x0, x1, y0, y1, c='#8d7350', key='phên', coc=46, day=11):
    """Phên hoặc rào đan: cọc đứng, cành lượn trước sau xen kẽ."""
    rnd = g.rng(key)
    n = max(2, int((x1 - x0) / coc))
    xs = [lerp(x0, x1, i / n) for i in range(n + 1)]
    for x in xs:
        timber(g, [(x, y1 + 6), (x + rnd.uniform(-3, 3), y0 - rnd.uniform(8, 26))], coc * .17, coc * .12, c=shade(c, -.12), grain=0)
    m = max(2, int((y1 - y0) / day))
    for j in range(m):
        y = lerp(y1, y0, (j + .5) / m)
        pts = []
        for i, x in enumerate(xs):
            pts.append((x, y + (day * .28 if (i + j) % 2 else -day * .28) + rnd.uniform(-1, 1)))
        t = shade(c, rnd.uniform(-.24, .18))
        g.curve(pts, day * .82, shade(t, -.45), cap='butt')
        g.curve([(a, b - day * .12) for a, b in pts], day * .55, t, cap='butt')
        for i, x in enumerate(xs):
            if (i + j) % 2:
                g.line([(x, y - day * .5), (x, y + day * .5)], coc * .13, shade(c, .10), .9, cap='butt')


def mai_dao(g, x0, x1, ye, yr, xr0, xr1, c='#7a5a48', cong=60, nhac=24, luong=60, key='mái đao', day=16, dinh='#5a4238'):
    """Mái ngói nhìn chính diện, hai góc hất lên: x0..x1 mép diềm, ye diềm giữa, yr bờ nóc, cong: độ hất góc đao."""
    def e(u):       # đường diềm: phẳng ở giữa, cong ở hai góc
        k = abs(2 * u - 1)
        return lerp(x0, x1, u), ye + nhac * (1 - k * k) * .5 - cong * max(0., (k - .55) / .45) ** 2.2

    def r(u):
        return lerp(xr0, xr1, u), yr + 10 * math.sin(math.pi * u)
    N = 48
    eave, ridge = [e(i / N) for i in range(N + 1)], [r(i / N) for i in range(N + 1)]
    p = L(ridge + eave[::-1])
    fill(g, p, [shade(c, -.12), c, shade(c, .12)], (0, yr), (0, ye), [0, .5, 1])
    rnd = g.rng(key)
    with g.clip(p):
        for i in range(luong + 1):
            u = i / luong
            a, b = r(u), e(u)
            m = (lerp(a[0], b[0], .55), lerp(a[1], b[1], .55) + 10)
            t = rnd.uniform(-.12, .12)
            w = (x1 - x0) / luong
            g.curve([a, m, b], w * .62, shade(c, -.42 + t), .8, cap='butt')
            g.curve([(a[0] - w * .1, a[1]), (m[0] - w * .1, m[1]), (b[0] - w * .1, b[1])], w * .34, shade(c, .22 + t), .8, cap='butt')
    tex(g, p, 'dat', 1.3, .3, 'Overlay')
    low = [(x, y + day) for x, y in eave]
    fill(g, L(eave + low[::-1]), [shade(c, -.2), shade(c, -.62)])
    for i in range(luong + 1):
        x, y = e(i / luong)
        E(g, x, y + day * .3, (x1 - x0) / luong * .33, day * .42, shade(c, .16 + rnd.uniform(-.1, .1)))
    g.curve([(x, y - 6) for x, y in ridge], 17, shade(dinh, -.2))
    g.curve([(x, y - 11) for x, y in ridge], 7, shade(dinh, .3), .8)
    for s, q in ((-1, ridge[0]), (1, ridge[-1])):
        g.curve([(q[0], q[1] - 4), (q[0] + s * 16, q[1] - 26), (q[0] + s * 4, q[1] - 46)], 11, dinh)
        t = eave[0] if s < 0 else eave[-1]
        g.curve([q, (lerp(q[0], t[0], .6), lerp(q[1], t[1], .66) + 14), t, (t[0] + s * 16, t[1] - 22)], 13, shade(dinh, -.05))
    return eave


# ================================================================ đồ đạc nhỏ
def chum(g, x, y, h, c='#8a5a3c', w=.8, mieng=True, trong=None):
    """Chum, vò, thùng nhuộm: (x, y) đáy giữa; trong: màu nước bên trong."""
    r = h * w / 2
    contact(g, x, y, r * 1.1, max(4, h * .06), .45)
    fill(g, S([(x - r * .55, y), (x - r, y - h * .55), (x - r * .72, y - h * .92), (x + r * .72, y - h * .92), (x + r, y - h * .55), (x + r * .55, y)]), [shade(c, -.34), shade(c, .24), c, shade(c, -.5)], (x - r, 0), (x + r, 0), [0, .3 if g.light.dx < 0 else .62, .7 if g.light.dx < 0 else .8, 1])
    if mieng:
        E(g, x, y - h * .93, r * .76, r * .20, shade(c, .22))
        E(g, x, y - h * .925, r * .64, r * .15, trong or shade(c, -.7))


def sot(g, x, y, w, h, c='#a5834f', key='giỏ', day=None):
    """Giỏ, sọt đan; day: màu thứ chất đầy bên trong."""
    contact(g, x, y, w * .5, max(4, h * .08), .4)
    p = S([(x - w * .38, y), (x - w * .5, y - h * .6), (x - w * .5, y - h), (x + w * .5, y - h), (x + w * .5, y - h * .6), (x + w * .38, y)])
    fill(g, p, [shade(c, -.3), shade(c, .16), shade(c, -.45)], (x - w / 2, 0), (x + w / 2, 0), [0, .4, 1])
    with g.clip(p):
        n = max(3, int(h / 11))
        for j in range(n):
            yy = y - h * (j + .5) / n
            for i in range(9):
                u = -0.5 + (i + .5 * (j % 2)) / 8.5
                g.line([(x + u * w, yy), (x + (u + .055) * w, yy)], h / n * .55, shade(c, .22), .7, cap='butt')
            g.line([(x - w, yy + h / n * .5), (x + w, yy + h / n * .5)], 1.6, shade(c, -.7), .5)
    if day:
        E(g, x, y - h, w * .5, h * .20, shade(day, -.2))
        fill(g, S([(x - w * .46, y - h), (x - w * .2, y - h * 1.2), (x + w * .15, y - h * 1.24), (x + w * .46, y - h), (x, y - h * .9)]), [shade(day, .2), day])
    g.c.drawPath(O(x, y - h, w * .5, h * .13), g.stroke_paint(shade(c, .1), max(3, h * .06)))


def bao(g, x, y, w, h, c='#b8a37c', rot=0., buoc=True):
    """Bao vải buộc miệng hoặc bao nằm (buoc=False)."""
    with g.at(x, y, rot=rot):
        contact(g, 0, 0, w * .52, max(4, h * .08), .4)
        if buoc:
            p = S([(-w * .42, 0), (-w * .5, -h * .4), (-w * .30, -h * .78), (-w * .10, -h * .86), (w * .10, -h * .86), (w * .30, -h * .78), (w * .5, -h * .4), (w * .42, 0)])
            fill(g, p, [shade(c, .2), c, shade(c, -.35)], (-w * .3, -h), (w * .4, 0), [0, .5, 1])
            fill(g, S([(-w * .10, -h * .84), (-w * .2, -h), (0, -h * .97), (w * .2, -h * 1.02), (w * .10, -h * .84)]), [shade(c, .22), shade(c, -.1)])
            g.line([(-w * .12, -h * .85), (w * .12, -h * .85)], max(2, h * .045), shade(c, -.55))
        else:
            p = S([(-w * .5, -h * .2), (-w * .42, -h * .82), (0, -h), (w * .42, -h * .82), (w * .5, -h * .2), (w * .3, 0), (-w * .3, 0)])
            fill(g, p, [shade(c, .2), c, shade(c, -.38)], (-w * .1, -h), (w * .1, 0), [0, .45, 1])
        for u in (-.22, .05, .25):
            g.curve([(u * w, -h * .72), (u * w * 1.3, -h * .4), (u * w * 1.1, -h * .12)], max(1.4, w * .02), shade(c, -.4), .5)


def hom(g, x, y, w, h, c='#7a5a3a', key='hòm', d=0., cao=0., nep=True):
    """Hòm, thùng gỗ ván; d, cao như khoi_tru."""
    contact(g, x + w / 2 + d / 2, y, w * .56 + abs(d) * .4, max(4, h * .08), .45)
    if d or cao:
        khoi_tru(g, x, y, w, h, c, d, cao)
    planks_h(g, x, x + w, y - h, y, h / max(2, round(h / 26)), c, f'{key}{x}')
    if nep:
        for q in (x + w * .10, x + w * .90):
            B(g, q - w * .04, y - h, w * .08, h, shade(c, -.18), k=.2)


def leu(g, x, y, w, h, c='#b9a988', key='lều', sang=None, cua=True, cot=True):
    """Lều vải chữ A nhìn chéo: mặt trước tam giác bên trái, mái dài sang phải; w bề ngang, h cao."""
    a = w * .40
    contact(g, x + w * .5, y, w * .56, h * .05, .35)
    fill(g, L([(x + a * .5, y - h), (x + w * .92, y - h * .90), (x + w, y), (x + a, y)]), [shade(c, .16), c, shade(c, -.16)], (x + a * .5, y - h), (x + w * .8, y))
    fill(g, L([(x, y), (x + a * .5, y - h), (x + a, y)]), [shade(c, -.10), shade(c, -.36)])
    rnd = g.rng(f'{key}{x}')
    for i in range(1, 5):
        u = i / 5
        g.line([(lerp(x + a * .5, x + w * .92, u), lerp(y - h, y - h * .9, u)), (lerp(x + a, x + w, u) + rnd.uniform(-4, 4), y)], max(1.2, h * .012), shade(c, -.4), .4)
    if cua:
        q = [(x + a * .30, y), (x + a * .5, y - h * .80), (x + a * .72, y)]
        fill(g, L(q), [mix(sang, '#fff3d0', .3), sang] if sang else ['#2a2422', '#3a302a'])
        g.line([(x + a * .5, y - h * .8), (x + a * .5, y - h)], 2, shade(c, -.5), .5)
    if cot:
        for q in ((x + a * .5, y - h), (x + w * .92, y - h * .9)):
            timber(g, [(q[0], q[1] + 6), (q[0], q[1] - h * .10)], h * .03, c='#6b5038', grain=0)
        rope(g, (x + w * .92, y - h * .9), (x + w * 1.12, y + 2), max(1.5, h * .012))
    if sang:
        g.glow(x + a * .5, y - h * .3, h * .9, sang, .55)


def den_dia(g, x, y, r=16, c='#7a5236'):
    """Đĩa đèn dầu (ngọn lửa vẽ riêng ở lớp sống)."""
    contact(g, x, y, r * 1.2, 4, .4)
    fill(g, S([(x - r, y - r * .5), (x - r * .5, y), (x + r * .5, y), (x + r, y - r * .5)]), [shade(c, .25), shade(c, -.35)])
    E(g, x, y - r * .5, r, r * .22, shade(c, .3))
    E(g, x, y - r * .5, r * .82, r * .15, '#5a3a1c')


def ngon(g, x, y, h=26, r=70, a=.8):
    """(sống) Ngọn đèn kèm quầng nhỏ."""
    flame(g, x, y, h, phase=x)
    g.glow(x, y - h * .5, r * (1 + .05 * math.sin(g.t * 7 + x)), '#ffd28a', a, core=.06)


def den_bao(g, x, y, s=1., c='#3c4448', treo=0.):
    """Đèn bão chụp kính; (x, y) là đáy đèn, treo: chiều dài dây phía trên."""
    if treo:
        g.line([(x, y - 74 * s), (x, y - 74 * s - treo)], 2.4, '#2c2826')
    g.curve([(x - 17 * s, y - 44 * s), (x, y - 80 * s), (x + 17 * s, y - 44 * s)], 2.6 * s, c)
    fill(g, S([(x - 13 * s, y - 14 * s), (x - 16 * s, y - 32 * s), (x - 9 * s, y - 50 * s), (x + 9 * s, y - 50 * s), (x + 16 * s, y - 32 * s), (x + 13 * s, y - 14 * s)]), ['#ffe9b0', '#ffc566'], a=.92)
    for k in (-1, 1):
        g.line([(x + k * 17 * s, y - 10 * s), (x + k * 17 * s, y - 52 * s)], 3 * s, c)
    B(g, x - 19 * s, y - 14 * s, 38 * s, 14 * s, c, r=3 * s, k=.25)
    B(g, x - 12 * s, y - 60 * s, 24 * s, 11 * s, c, r=4 * s, k=.25)


def co_tron(g, x, y0, y1, dai, rong, c, gio_=1., key=0, treo='doc', song_=True):
    """(sống) Cờ đuôi nheo hoặc phướn trơn một màu bay trên cột. treo='ngang' là lá dài bay ngang."""
    timber(g, [(x, y1), (x, y0)], 9, 6, c='#6b5038', grain=0)
    E(g, x, y0 - 4, 6, 8, '#a8803c')
    n, up, dn = 10, [], []
    for i in range(n + 1):
        u = i / n
        w = math.sin(g.t * 3.1 * (1 if song_ else 0) - u * 5 + key) * 13 * u * gio_
        px = x + 4 + dai * u * (.92 + .06 * gio_)
        up.append((px, y0 + 8 + w + 22 * u * (1 - .4 * gio_)))
        dn.append((px - (0 if i < n else dai * .10), y0 + 8 + rong * (1 - .30 * u) + w + 30 * u * (1 - .4 * gio_)))
    dn[-1] = ((up[-1][0] + dn[-1][0]) / 2 - dai * .14, (up[-1][1] + dn[-1][1]) / 2)
    fill(g, S(up + dn[::-1]), [shade(c, .16), c, shade(c, -.25), shade(c, .06)], (x, 0), (x + dai, 0), [0, .35, .7, 1])


def bong_nguoi(g, x, y, h, c='#4a4038', key='', da='#b98f68', a=1., viec=None, f=1):
    """Người nền rất nhỏ (h ≤ 110 px): đầu tròn, thân áo, hai chân; viec: 'ganh', 'vac', 'cuoc', 'ngoi'."""
    rnd = g.rng(f'người{key}{x}{y}')
    s = rnd.uniform(.94, 1.06) * h
    if viec == 'ngoi':
        fill(g, S([(x - s * .15, y), (x - s * .13, y - s * .28), (x + f * s * .02, y - s * .42), (x + s * .13, y - s * .26), (x + f * s * .24, y - s * .05), (x + f * s * .2, y)]), [shade(c, .12), shade(c, -.25)], a=a)
        E(g, x + f * s * .03, y - s * .52, s * .085, s * .095, da, a)
        E(g, x + f * s * .02, y - s * .565, s * .09, s * .06, '#2a2220', a)
        return
    st = rnd.uniform(.05, .13)
    for k in (-1, 1):
        g.line([(x, y - s * .42), (x + k * s * st, y)], s * .062, shade(c, -.4), a)
    fill(g, S([(x - s * .07, y - s * .78), (x + s * .07, y - s * .78), (x + s * .12, y - s * .34), (x - s * .12, y - s * .34)]), [shade(c, .14), shade(c, -.22)], a=a)
    E(g, x, y - s * .885, s * .078, s * .09, da, a)
    E(g, x - f * s * .012, y - s * .93, s * .082, s * .058, '#2a2220', a)
    if viec == 'ganh':
        g.curve([(x - s * .5, y - s * .70), (x, y - s * .80), (x + s * .5, y - s * .70)], s * .03, '#6b5038', a)
        for k in (-1, 1):
            g.line([(x + k * s * .48, y - s * .70), (x + k * s * .48, y - s * .36)], s * .012, '#4a3a2a', a)
            E(g, x + k * s * .48, y - s * .24, s * .13, s * .10, '#8a6a42', a)
    elif viec == 'vac':
        g.line([(x - f * s * .3, y - s * .92), (x + f * s * .35, y - s * .66)], s * .05, '#7a5a3a', a)
        g.line([(x, y - s * .72), (x + f * s * .17, y - s * .74)], s * .045, c, a)
    elif viec == 'cuoc':
        g.line([(x + f * s * .04, y - s * .70), (x + f * s * .22, y - s * .52)], s * .045, c, a)
        g.line([(x + f * s * .12, y - s * .78), (x + f * s * .30, y - s * .06)], s * .03, '#6b5038', a)
    else:
        for k in (-1, 1):
            g.line([(x + k * s * .06, y - s * .73), (x + k * s * .12, y - s * .42)], s * .042, shade(c, -.1), a)


def dan(g, u):
    """Gói nhỏ: danh sách màu áo vải thô cho người nền."""
    return ('#6d5a44', '#7d6a50', '#5a5048', '#8a7456', '#4f4a48', '#76604a')[u % 6]


def tu_sang(fn):
    """Lớp tự phát sáng (lửa, trời có mặt trời): không nhận màu môi trường. Dùng với live=True."""
    def draw(g):
        keep, g.tint = g.tint, None
        fn(g)
        g.tint = keep
    draw.__name__ = fn.__name__
    return draw


def dan_kho(fn, x0=-500, y0=-300, x1=2420, y1=700, k=.75):
    """Cảnh tĩnh nhiều nét nhưng không nhận màu môi trường: dựng một lần thành ảnh, dán lại mỗi khung. Dùng với live=True."""
    kept = {}

    def draw(g):
        key = (g.light.dx, g.light.dy)
        if key not in kept:
            s = skia.Surface(round((x1 - x0) * k), round((y1 - y0) * k))
            c = s.getCanvas()
            c.scale(k, k)
            c.translate(-x0, -y0)
            fn(type(g)(c, 0., g.light, seed=3, outline=2.2))
            kept[key] = s.makeImageSnapshot()
        g.c.drawImageRect(kept[key], skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint())
    draw.__name__ = fn.__name__
    return draw


NEN = R(-500, -300, 2920, 1720)


def nhuom(g, c='#22346a', a=.42):
    """Nhuộm phần đã vẽ của lớp tĩnh (SrcATop): vẽ bằng màu ban ngày rồi phủ sang đêm, thêm đèn sau cùng."""
    p = skia.Paint(Color=color(c, a))
    p.setBlendMode(skia.BlendMode.kSrcATop)
    g.c.drawRect(skia.Rect.MakeLTRB(-1400, -900, 3300, 1900), p)
