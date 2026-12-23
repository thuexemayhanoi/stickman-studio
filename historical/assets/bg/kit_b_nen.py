"""Bộ vẽ dùng chung cho bối cảnh HC-BG-077..120: bầu trời theo giờ, phòng một điểm tụ, rèm, dây phơi, bàn ghế, đèn, cần cẩu, tàu, nhà khung gỗ, mưa trên kính.
Dựa trên _kit, kit_a_canh và kit_a_nha; mọi hàm nhận g (Pen), tọa độ thế giới 1920×1080."""
from .kit_a_nha import *

TROI = {
    'sang': ['#8fbcd6', '#c6dede', '#f4ecd6', '#fbe6c0'], 'ngay': ['#6ea9d4', '#a6cde2', '#d8e9ea', '#eaf1e8'],
    'chieu': ['#7d8fb4', '#d9a99a', '#f3bd84', '#ffd998'], 'hoang': ['#2c3566', '#75588a', '#cf7f78', '#f4b070'],
    'dem': ['#0c1530', '#1a2b56', '#304a80', '#4a6496'], 'xam': ['#8e9aa6', '#aeb8be', '#cdd2d0', '#dcdcd2'],
    'mua': ['#66727e', '#8a969e', '#a8b2b6', '#bcc3c2'], 'tuyet': ['#93a2b4', '#b7c3cf', '#d6dde2', '#e6e6e2'],
    'rang': ['#26345c', '#5a6a94', '#c9a0a0', '#f3cda0'], 'do': ['#1c1a34', '#4a2a44', '#9c4436', '#e08a48'],
}


def troi(g, kieu='ngay', y1=760, sao=100, may=0, key='mây', mc=None):
    """Nền trời theo giờ. may: số dải mây; mc: màu mây."""
    nen_troi(g, TROI[kieu], [0, .42, .78, 1], -300, y1)
    if y1 < 900:
        B(g, -500, y1 - 1, 2920, 902 - y1, TROI[kieu][-1])
    if kieu == 'dem' and sao:
        stars(g, -500, 2420, -290, y1 * .55, sao, key + 'sao', .85)
    r = g.rng(key)
    for i in range(may):
        y = lerp(-40, y1 * .62, (i + .5) / may) + r.uniform(-20, 20)
        may_mem(g, r.uniform(0, 1920), y, r.uniform(900, 1700), r.uniform(80, 190), mc or ('#ffffff' if kieu in ('ngay', 'sang') else '#fbdcc0' if kieu in ('chieu', 'hoang') else '#7f93c0' if kieu == 'dem' else '#e4e8e8'), .62, 1.1, 4., (r.uniform(0, 500), r.uniform(0, 500)))


# ================================================================ phòng một điểm tụ
def phong(g, P, X0, X1, H, sb, tuong, san, tran=None, sf=1.9, trai=None, phai=None):
    """Hộp phòng: tường sau ở độ sâu sb, hai vách bên, trần, sàn. Màu là c hoặc (xa, gần)."""
    d = lambda c: c if isinstance(c, tuple) and len(c) == 2 else (shade(c, -.10), shade(c, .05))
    a, b = P(X0, 0, sb), P(X1, H, sb)
    s = d(san)
    fill(g, L([P(X0, 0, sb), P(X1, 0, sb), P(X1, 0, sf), P(X0, 0, sf)]), list(s), (0, a[1]), (0, 940))
    for X, c in ((X0, trai or tuong), (X1, phai or tuong)):
        c = d(c)
        fill(g, L(P.quad(X, X, 0, H, sb, sf)), [shade(c[0], -.08), c[1]], (P(X, 0, sb)[0], 0), (P(X, 0, 1.1)[0], 0))
    if tran:
        c = d(tran)
        fill(g, L([P(X0, H, sb), P(X1, H, sb), P(X1, H, sf), P(X0, H, sf)]), list(c), (0, b[1]), (0, min(b[1] - 40, 0)))
    c = d(tuong)
    fill(g, L([(a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1])]), [shade(c[0], .06), shade(c[0], -.06)])


def o_vach(P, X, s0, s1, Y0, Y1):
    """Bốn góc một ô (cửa sổ, tủ) nằm trên vách bên X, từ độ sâu s0 (xa) tới s1 (gần)."""
    return [P(X, Y0, s0), P(X, Y1, s0), P(X, Y1, s1), P(X, Y0, s1)]


def cua_vach(g, P, X, s0, s1, Y0, Y1, khung, kinh, o=(2, 3), day=9):
    """Cửa sổ trên vách bên theo phối cảnh, chia ô."""
    q = o_vach(P, X, s0, s1, Y0, Y1)
    fill(g, L(q), kinh, q[1], q[0])
    k = lambda s: max(1.2, day * s)
    for i in range(o[0] + 1):
        s = 1 / lerp(1 / s0, 1 / s1, i / o[0])
        g.line([P(X, Y0, s), P(X, Y1, s)], k(s), khung, cap='butt')
    for j in range(o[1] + 1):
        Y = lerp(Y0, Y1, j / o[1])
        g.poly([P(X, Y - day * .5, s0), P(X, Y + day * .5, s0), P(X, Y + day * .5, s1), P(X, Y - day * .5, s1)], khung, outline=False, shade_k=0)
    return q


def van_san(g, P, X0, X1, s0, s1, w=110, c='#4a3828', a=.4, ngang=True, key='ván sàn'):
    """Mạch ván sàn chạy về điểm tụ, kèm đầu nối so le."""
    r = g.rng(key)
    X = X0
    while X <= X1 + 1:
        g.line([P(X, 0, s0), P(X, 0, s1)], 2.2, c, a)
        if ngang:
            for _ in range(3):
                s = 1 / r.uniform(1 / s1, 1 / s0)
                g.line([P(X, 0, s), P(X + w, 0, s)], max(1., 3 * s), c, a)
        X += w


# ================================================================ vải
def rem(g, x0, x1, y0, y1, c='#6f7c6a', n=12, key='rèm', vong=10, a=1., lech=0.):
    """Rèm vải hay nỉ buông: nếp dọc sáng tối, gấu lượn. lech: gấu xô ngang."""
    r = g.rng(key)
    e = [0.]
    for _ in range(n):
        e.append(e[-1] + r.uniform(.7, 1.35))
    for i in range(n):
        u0, u1 = e[i] / e[-1], e[i + 1] / e[-1]
        a0, a1 = lerp(x0, x1, u0), lerp(x0, x1, u1)
        k = r.uniform(-.06, .06)
        yb = y1 + r.uniform(-.4, .4) * vong
        p = L([(a0 - .6, y0), (a1 + .6, y0), (a1 + lech + .6, y1), ((a0 + a1) / 2 + lech, yb + vong), (a0 + lech - .6, y1)])
        fill(g, p, [shade(c, -.36 + k), shade(c, .10 + k), shade(c, .16 + k), shade(c, -.20 + k)], (a0, 0), (a1, 0), [0, .35, .55, 1], a=a)
    tex(g, L([(x0, y0), (x1, y0), (x1 + lech, y1 + vong), (x0 + lech, y1 + vong)]), 'min', 1., .25 * a)


def vai_phoi(g, x, y, w, h, c, kieu='ga', xo=0., a=1., day=0):
    """Một món đồ phơi treo từ (x, y) giữa mép trên. kieu: 'ga' ga giường, 'ao' áo, 'quan' quần, 'khan' khăn hẹp, 'vay' váy. xo: độ xô ngang của gấu do gió."""
    if kieu == 'ao':
        p = [(x - w * .20, y), (x + w * .20, y), (x + w * .5, y + h * .18), (x + w * .40, y + h * .36), (x + w * .27, y + h * .27), (x + w * .28 + xo, y + h), (x - w * .28 + xo, y + h), (x - w * .27, y + h * .27), (x - w * .40, y + h * .36), (x - w * .5, y + h * .18)]
    elif kieu == 'quan':
        p = [(x - w * .26, y), (x + w * .26, y), (x + w * .34 + xo, y + h), (x + w * .06 + xo, y + h), (x, y + h * .36), (x - w * .06 + xo, y + h), (x - w * .34 + xo, y + h)]
    elif kieu == 'vay':
        p = [(x - w * .18, y), (x + w * .18, y), (x + w * .20, y + h * .34), (x + w * .46 + xo, y + h), (x - w * .46 + xo, y + h), (x - w * .20, y + h * .34)]
    else:
        n = 5
        p = [(x - w / 2, y), (x + w / 2, y)] + [(lerp(x + w / 2, x - w / 2, i / n) + xo, y + h + (4 if i % 2 else -3)) for i in range(n + 1)]
    fill(g, L(p), [shade(c, .16), shade(c, -.16)], (x - w / 2, y), (x + w / 2, y + h), a=a)
    for u in (-.22, .06, .27) if kieu in ('ga', 'khan') else (-.1, .12):
        g.line([(x + w * u, y + 4), (x + w * u * 1.05 + xo * .8, y + h * .9)], max(1.4, w * .035), shade(c, -.22), .35 * a)


def day_phoi(g, a, b, sag, key='dây phơi', kieu=('ga',), mau=('#f2efe6',), h=(110, 150), w=(80, 120), day=.86, gio=6., c='#6a5c4c', bong=False, t=None):
    """Dây phơi võng có đồ treo, đung đưa nhẹ theo g.t khi dùng ở lớp sống. day: tỉ lệ dây có đồ."""
    r = g.rng(key)
    t = g.t if t is None else t
    pt = lambda u: (lerp(a[0], b[0], u), lerp(a[1], b[1], u) + sag * 4 * u * (1 - u))
    g.curve([pt(i / 10) for i in range(11)], max(1.4, w[0] * .02), c, .9)
    ln = math.hypot(b[0] - a[0], b[1] - a[1])
    x = ln * .04
    while x < ln * .95:
        ww = r.uniform(*w)
        if x + ww > ln * .97:
            break
        k, m, hh, ph = r.choice(kieu), r.choice(mau), r.uniform(*h), r.uniform(0, 6)
        if r.random() < day:
            q = pt((x + ww / 2) / ln)
            xo = gio * math.sin(t * 1.3 + ph + x * .01)
            if bong:
                soft(g, L([(q[0] - ww * .45, q[1] + 6), (q[0] + ww * .5, q[1] + 6), (q[0] + ww * .5 + xo, q[1] + hh + 8), (q[0] - ww * .4 + xo, q[1] + hh + 8)]), '#1a1620', .18, 6)
            vai_phoi(g, q[0], q[1], ww, hh, m, k, xo)
            for s in (-.36, .36):
                g.line([(q[0] + ww * s * (.5 if k != 'ga' else 1), q[1] - 5), (q[0] + ww * s * (.5 if k != 'ga' else 1), q[1] + 7)], max(1.6, ww * .035), '#a5875c')
        x += ww * r.uniform(1.04, 1.28)


# ================================================================ đồ đạc
def ban(g, x, y, w, h, c='#7d5c40', d=0, day=16, ngan=0, chan=16):
    """Bàn gỗ nhìn thẳng: (x, y) góc dưới trái; d: mặt bàn thấy được dày bao nhiêu; ngan: số ngăn kéo."""
    contact(g, x + w / 2, y, w * .54, 10, .35)
    for k in (0, 1):
        timber(g, [(x + chan + k * (w - 2 * chan), y - h + day), (x + chan + k * (w - 2 * chan), y)], chan, chan * .8, c=shade(c, -.12))
    if ngan:
        B(g, x + 8, y - h + day, w - 16, h * .24, shade(c, -.18), k=.2)
        for i in range(ngan):
            q = x + 14 + (w - 28) * i / ngan
            B(g, q + 3, y - h + day + 4, (w - 28) / ngan - 6, h * .24 - 9, shade(c, -.04), k=.2)
            E(g, q + (w - 28) / ngan / 2, y - h + day + h * .12, 5, 4, '#c9a45c')
    if d:
        fill(g, L([(x - 8, y - h), (x + w + 8, y - h), (x + w - 6, y - h - d), (x + 6, y - h - d)]), [shade(c, .06), shade(c, .24)])
    fill(g, R(x - 10, y - h, w + 20, day, 3), [shade(c, .26), shade(c, -.20)])


def ghe(g, x, y, h=150, c='#6d4f38', f=1, lung=.5):
    """Ghế gỗ nhìn nghiêng ba phần tư: (x, y) giữa chân, h cả lưng; f: hướng ngồi."""
    s, w = h * (1 - lung), h * .36
    for k, o in ((-1, 0), (1, 0), (-.72, -.08), (.8, -.08)):
        g.line([(x + k * w * .5, y - s), (x + k * w * .56, y + o * s)], h * .042, shade(c, -.3 if o else -.06))
    x0 = x - f * w * .5
    for q in (0, .22):
        g.line([(x0 + f * w * q, y - s), (x0 - f * w * .14 + f * w * q, y - h)], h * .045, shade(c, -.08))
    for u in (.95, .72, .5):
        g.line([(x0 - f * w * .14 * u, y - s - (h - s) * u), (x0 - f * w * .14 * u + f * w * .22, y - s - (h - s) * u)], h * .055, c)
    fill(g, L([(x - w * .58, y - s), (x + w * .58, y - s), (x + w * .5, y - s - h * .06), (x - w * .5, y - s - h * .06)]), [shade(c, .28), shade(c, -.05)])
    B(g, x - w * .58, y - s, w * 1.16, h * .035, shade(c, -.2))


def cua_go(g, x, y, w, h, c='#6d5a46', o=(2, 3), tay=1, khung='#8a7458', day=16):
    """Cửa pa nô: (x, y) góc trên trái."""
    B(g, x - day, y - day, w + 2 * day, h + day, khung, k=.22)
    fill(g, R(x, y, w, h), [shade(c, .12), shade(c, -.14)])
    pw, ph = w / o[0], h / o[1]
    for i in range(o[0]):
        for j in range(o[1]):
            a, b = x + i * pw + pw * .14, y + j * ph + ph * .10
            B(g, a, b, pw * .72, ph * .80, shade(c, -.22))
            B(g, a + 4, b + 4, pw * .72 - 5, ph * .80 - 5, shade(c, .02), k=.15)
    E(g, x + (w * .9 if tay > 0 else w * .1), y + h * .52, 6, 6, '#c9a860')


def den_treo(g, x, y0, y, s=1., c='#46525a', sang='#ffdf9c'):
    """Đèn chụp thả trần (chỉ thân đèn): dây từ y0, miệng chụp ở y."""
    g.line([(x, y0), (x, y - 34 * s)], max(2., 3 * s), '#2a2a2c')
    fill(g, S([(x - 9 * s, y - 36 * s), (x + 9 * s, y - 36 * s), (x + 20 * s, y - 20 * s), (x + 46 * s, y), (x - 46 * s, y), (x - 20 * s, y - 20 * s)]), [shade(c, .25), shade(c, -.3)])
    E(g, x, y + 1, 44 * s, 7 * s, shade(sang, .1))


def quang_den(g, x, y, s=1., c='#ffce82', a=.7):
    """(sống) Quầng và nón sáng dưới đèn treo."""
    k = 1 + .015 * math.sin(g.t * 7.3) + .01 * math.sin(g.t * 13.1)
    g.glow(x, y + 6 * s, 150 * s, c, a * k, core=.1)
    g.glow(x, y + 40 * s, 420 * s, c, .24 * a * k)


def khung_vang(g, x, y, w, h, day=30, trong=None, c='#c9a24e'):
    """Khung tranh mạ vàng chạm: gờ ngoài, lòng máng, hoa góc. trong: màu nền bên trong hoặc None để hở."""
    o = R(x - day, y - day, w + 2 * day, h + 2 * day, 4)
    soft(g, R(x - day + 8, y - day + 16, w + 2 * day, h + 2 * day), '#120c0a', .40, 14)
    p = cut(o, R(x, y, w, h))
    fill(g, p, [shade(c, .42), c, shade(c, -.35), shade(c, .12)], (x - day, y - day), (x + w + day, y + h + day), [0, .3, .7, 1])
    for k, q, a in ((.18, -.45, .7), (.42, .45, .8), (.80, -.5, .8)):
        m = day * (1 - k)
        g.c.drawPath(R(x - m, y - m, w + 2 * m, h + 2 * m), g.stroke_paint(shade(c, q), max(1.5, day * .10), a))
    n = max(6, int((w + h) / (day * 1.7)))
    for i in range(n):
        u = (i + .5) / n
        for a, b in ((x + w * u, y - day * .62), (x + w * u, y + h + day * .62)) + (((x - day * .62, y + h * u), (x + w + day * .62, y + h * u)) if i % 2 else ()):
            E(g, a, b, day * .17, day * .13, shade(c, .4), .7)
    for a in (x - day * .5, x + w + day * .5):
        for b in (y - day * .5, y + h + day * .5):
            E(g, a, b, day * .62, day * .52, shade(c, .10))
            E(g, a - 2, b - 3, day * .36, day * .28, shade(c, .5))
            E(g, a, b, day * .15, day * .12, shade(c, -.4))
    if trong:
        fill(g, R(x, y, w, h), trong if isinstance(trong, list) else [shade(trong, .06), shade(trong, -.12)])


# ================================================================ sắt thép, bến cảng
def gian_thep(g, a, b, w, n, c='#55626a', d=5., sole=True):
    """Dàn thép giữa hai điểm: hai thanh biên cách nhau w, giằng chéo n khoang."""
    vx, vy = b[0] - a[0], b[1] - a[1]
    l = math.hypot(vx, vy) or 1
    nx, ny = -vy / l * w / 2, vx / l * w / 2
    p = lambda u, k: (a[0] + vx * u + nx * k, a[1] + vy * u + ny * k)
    for i in range(n):
        u0, u1 = i / n, (i + 1) / n
        k = 1 if i % 2 else -1
        g.line([p(u0, k), p(u1, -k)], d * .6, shade(c, -.12))
        if not sole:
            g.line([p(u0, -k), p(u1, k)], d * .6, shade(c, -.2))
        g.line([p(u0, -1), p(u0, 1)], d * .5, shade(c, -.12))
    for k in (-1, 1):
        g.line([p(0, k), p(1, k)], d, c, cap='butt')
    g.line([p(1, -1), p(1, 1)], d * .6, c)


def can_cau(g, x, y, h, c='#5a666c', f=1, goc=52, moc=.45):
    """Cần cẩu cảng chân cổng, cần dàn thép vươn lên; đứng yên, móc treo im."""
    w = h * .20
    for k in (-1, 1):
        gian_thep(g, (x + k * w * .5, y), (x + k * w * .34, y - h * .36), h * .035, 5, c, max(2, h * .008))
    B(g, x - w * .62, y - h * .40, w * 1.24, h * .045, shade(c, .05), k=.25)
    B(g, x - f * w * .30 - w * .34, y - h * .54, w * .68, h * .14, shade(c, .10), k=.3)
    B(g, x + f * w * .18 - w * .10, y - h * .52, w * .20, h * .06, '#c9d6d8')
    r = math.radians(goc)
    e = (x + f * h * .78 * math.cos(r), y - h * .48 - h * .78 * math.sin(r))
    gian_thep(g, (x + f * w * .2, y - h * .46), e, h * .038, 11, c, max(2, h * .008))
    g.line([(x - f * w * .5, y - h * .54), (x - f * w * .1, y - h * .74), e], max(1.4, h * .005), shade(c, -.2))
    g.line([(x - f * w * .1, y - h * .74), (x, y - h * .54)], max(2, h * .01), c)
    g.line([e, (e[0], e[1] + h * moc)], max(1.4, h * .005), shade(c, -.3))
    g.curve([(e[0], e[1] + h * moc), (e[0] + h * .012, e[1] + h * (moc + .02)), (e[0], e[1] + h * (moc + .035)), (e[0] - h * .012, e[1] + h * (moc + .02))], max(2, h * .008), shade(c, -.3))


def tau(g, x, y, w, h, c='#46525e', f=1, do='#7d4238', nha='#c9c4b4', khoi_=1, den=None, cot=True):
    """Tàu hàng nhìn ngang: (x, y) giữa mớn nước; w dài, h cao mạn; f hướng mũi; den: màu cửa sổ sáng."""
    q = [(x - f * w * .50, y - h * .92), (x - f * w * .20, y - h * .80), (x + f * w * .24, y - h * .80), (x + f * w * .52, y - h * 1.18), (x + f * w * .46, y), (x - f * w * .46, y)]
    a = x - f * w * .16
    B(g, a - w * .13, y - h * 1.5, w * .26, h * .72, nha, k=.25)
    B(g, a - w * .09, y - h * 1.95, w * .18, h * .48, shade(nha, .06), k=.25)
    for i in range(6):
        B(g, a - w * .115 + i * w * .040, y - h * 1.36, w * .020, h * .16, den or '#3a4650')
    for i in range(4):
        B(g, a - w * .075 + i * w * .040, y - h * 1.80, w * .024, h * .16, den or '#3a4650')
    for i in range(khoi_):
        B(g, a - f * w * (.02 + .08 * i) - w * .024, y - h * 2.7, w * .048, h * .80, '#2f3438', k=.35)
        B(g, a - f * w * (.02 + .08 * i) - w * .024, y - h * 2.5, w * .048, h * .16, do)
    if cot:
        for u in (.16, .36, -.38):
            g.line([(x + f * w * u, y - h * .8), (x + f * w * u, y - h * 2.8)], max(2, w * .007), shade(c, -.1))
            g.line([(x + f * w * u, y - h * 1.0), (x + f * w * (u - .12), y - h * 2.0)], max(1.5, w * .005), shade(c, -.1))
            g.line([(x + f * w * u, y - h * 2.8), (x + f * w * (u + .10), y - h * .84)], 1.2, shade(c, -.3), .7)
    fill(g, L(q), [shade(c, .22), shade(c, -.22)], (0, y - h * 1.1), (0, y))
    with g.clip(L(q)):
        B(g, x - w * .6, y - h * .20, w * 1.2, h * .2, do)
        g.line([(x - f * w * .5, y - h * .84), (x - f * w * .2, y - h * .72), (x + f * w * .24, y - h * .72), (x + f * w * .52, y - h * 1.08)], max(1.5, h * .03), shade(c, .4), .6)
        for i in range(9):
            E(g, x - w * .34 + i * w * .085, y - h * .52, w * .006 + 1, w * .006 + 1, den or shade(c, -.5))


# ================================================================ nhà cửa
def nha_khung(g, x, y, w, h, c='#ece0c8', go='#6b4a34', mai='#a5563c', key='nhà khung', cao=None, tang=2, sang=None, cua=True, o='#4a4a4e', ngang=False):
    """Nhà khung gỗ kiểu Franken: vữa sáng, cột kèo và thanh chéo lộ ra, hồi quay ra quảng trường; ngang=True thì mái quay diềm ra."""
    r = g.rng(key)
    cao = cao or w * .72
    if ngang:
        mai_nhin_ngang(g, x - w * .06, x + w * 1.06, y - h - cao * .62, y - h + 8, w * .10, mai, key, 7, int(w / 13))
    else:
        ap = (x + w / 2, y - h - cao)
        fill(g, L([(x, y - h + 2), (x + w, y - h + 2), ap]), [shade(c, .06), shade(c, -.10)])
    fill(g, R(x, y - h, w, h), [shade(c, .05), shade(c, -.14)])
    tex(g, R(x, y - h, w, h), 'dat', 1.2, .25)
    d = max(4., w * .030)
    T = lambda a, b, k=1.: g.line([a, b], d * k, go, cap='butt')
    th = h / tang
    for t in range(tang + 1):
        T((x, y - t * th), (x + w, y - t * th), 1.3)
    n = 4
    for t in range(1 if cua else 0, tang):                                       # tầng trệt trát vữa hoặc đá
        for i in range(n + 1):
            T((x + w * i / n, y - t * th), (x + w * i / n, y - (t + 1) * th))
        for i in (0, n - 1):
            s = 1 if i == 0 else -1
            a = x + w * (i if s > 0 else i + 1) / n
            T((a, y - t * th), (a + s * w / n, y - (t + 1) * th), .8)
        T((x, y - (t + .5) * th), (x + w / n, y - (t + .5) * th), .7)
        T((x + w * (n - 1) / n, y - (t + .5) * th), (x + w, y - (t + .5) * th), .7)
        for i in range(1, n - 1):
            cua_so(g, x + w * (i + .22) / n, y - (t + .82) * th, w * .56 / n, th * .52, '#efe6d2', ('#36404a', '#5a6a76'), (2, 2), None, sang if sang and r.random() < .6 else None)
    if not ngang:
        for k in (.30, .62):
            T((x + w * k / 2, y - h - cao * k), (x + w * (1 - k / 2), y - h - cao * k))
        T((x + w * .5, y - h), ap, .8)
        for s in (-1, 1):
            T((x + w * .5, y - h - cao * .30), (x + w * (.5 + s * .26), y - h), .8)
            T((x + w * (.5 + s * .25), y - h), (x + w * (.5 + s * .25), y - h - cao * .46), .8)
            a = (x + w * .5 + s * w * .58, y - h + cao * .13)
            fill(g, L([ap, (ap[0], ap[1] - d * 2.6), (a[0] + s * d * 2, a[1] - d * 1.4), (a[0], a[1] + d)]), [shade(mai, .16), shade(mai, -.28)])
        cua_so(g, x + w * .42, y - h - cao * .54, w * .16, cao * .20, '#efe6d2', ('#36404a', '#5a6a76'), (2, 2), None, sang)
    if cua:
        B(g, x + w * .40, y - th * .74, w * .20, th * .74, shade(go, -.1), k=.2)
        g.line([(x + w * .5, y - th * .70), (x + w * .5, y)], d * .4, shade(go, -.45))
        for u in (.12, .70):
            cua_so(g, x + w * u, y - th * .76, w * .18, th * .44, '#efe6d2', ('#36404a', '#5a6a76'), (2, 2), None, sang)


def ong_khoi(g, x, y, w, h, c='#a5604a', n=2):
    B(g, x, y - h, w, h, c, k=.3)
    B(g, x - w * .1, y - h, w * 1.2, h * .14, shade(c, -.2), k=.2)
    for i in range(n):
        B(g, x + w * (i + .25) / n, y - h * 1.32, w * .5 / n, h * .34, '#b8785a', k=.35)


def nguoi_nam(g, x, y, w, c='#7a8494', f=1, da='#c9a07c', key=''):
    """Người ngủ dưới chăn nhìn nghiêng, gối đầu lên bọc áo: (x, y) mặt đất giữa thân."""
    r = g.rng(f'nằm{key}{x:.0f}')
    h = w * r.uniform(.17, .23)
    contact(g, x, y, w * .56, h * .25, .35)
    fill(g, O(x - f * w * .46, y - h * .22, w * .10, h * .30), [shade(c, .2), shade(c, -.3)])
    E(g, x - f * w * .43, y - h * .60, w * .052, w * .056, da)
    E(g, x - f * w * .455, y - h * .72, w * .052, w * .040, r.choice(('#2f2622', '#5a4232', '#8a7a6a', '#3a3030')))
    fill(g, S([(x - f * w * .39, y), (x - f * w * .39, y - h * .5), (x - f * w * .24, y - h), (x - f * w * .02, y - h * .78), (x + f * w * .18, y - h * r.uniform(.7, 1.05)), (x + f * w * .40, y - h * .42), (x + f * w * .50, y - h * .5), (x + f * w * .52, y)]), [shade(c, .24), shade(c, -.32)])
    for u in (-.2, .05, .28):
        g.curve([(x + f * w * u, y - h * .82), (x + f * w * (u + .04), y - h * .4), (x + f * w * (u + .02), y)], max(1.2, w * .012), shade(c, -.36), .5)


# ================================================================ mưa trên kính, tuyết đọng, cửa băng hoa
def kinh_mua(g, x, y, w, h, n=26, c='#dfeaf2', a=.5, key='kính mưa'):
    """(sống) Giọt nước bám và chảy trên ô kính."""
    with g.clip(R(x, y, w, h)):
        for i in range(n):
            r = g.rng(f'{key}{i}')
            px, sp = x + w * r.random(), r.uniform(.03, .11)
            u = (g.t * sp + r.random()) % 1.
            py = y + h * u
            ln = h * r.uniform(.05, .16)
            q = [(px + 2.4 * math.sin(k * 1.7 + i), py - ln * (1 - k / 3)) for k in range(4)]
            g.curve(q, 2., c, a * .6)
            E(g, q[-1][0], q[-1][1], 2.6, 3.8, c, a)
        for i in range(n):
            r = g.rng(f'{key}đọng{i}')
            E(g, x + w * r.random(), y + h * r.random(), r.uniform(1.2, 2.8), r.uniform(1.4, 3.2), c, a * .6)


def bang_hoa(g, x, y, w, h, key='băng hoa', c='#f3f8fc', a=.85, n=7):
    """Hoa băng mọc từ mép ô kính: cành dương xỉ cong, lá kim hai bên."""
    r = g.rng(key)
    with g.clip(R(x, y, w, h)):
        soft(g, R(x, y + h * .72, w, h * .3), c, .55 * a, h * .08)
        for i in range(n):
            px, ang = x + w * (i + r.uniform(.1, .9)) / n, r.uniform(-34, 34)
            py, ln = y + h + 2, h * r.uniform(.35, .85)
            for k in range(9):
                u = k / 9
                an = math.radians(ang * (1 + u * 1.4))
                nx, ny = px + ln / 9 * math.sin(an), py - ln / 9 * math.cos(an)
                g.line([(px, py), (nx, ny)], max(1., w * .016 * (1.2 - u)), c, a)
                for s in (-1, 1):
                    m, e = an + s * .9, ln * .16 * (1.1 - u)
                    g.line([(nx, ny), (nx + e * math.sin(m), ny - e * math.cos(m))], max(.9, w * .010), c, a * .85)
                px, py = nx, ny


def tuyet_san(g, x, y, rx, ry, c='#f0f4f8', key='tuyết sàn', a=.95):
    """Đống tuyết mỏng thổi vào sàn: mép lượn không đều, vụn tuyết lác đác quanh mép."""
    r = g.rng(key)
    q = [r.uniform(.72, 1.18) for _ in range(18)]
    pt = lambda k, dy=0: [(x + rx * k * v * math.cos(2 * math.pi * i / 18), y + dy + ry * k * v * (1.25 if i > 9 else 1.) * math.sin(2 * math.pi * i / 18)) for i, v in enumerate(q)]
    soft(g, S(pt(1.02, 7)), '#4a3a44', .28 * a, 6)
    fill(g, S(pt(1.)), [shade(c, .35), c, '#c3d2e2'], (0, y - ry), (0, y + ry), a=a)
    fill(g, S(pt(.62, -ry * .16)), [('#ffffff', .85 * a), ('#ffffff', .1 * a)])
    for _ in range(26):
        t, k = r.uniform(0, 6.28), r.uniform(1.02, 1.5)
        E(g, x + rx * k * math.cos(t), y + ry * k * 1.2 * math.sin(t), r.uniform(3, 13), r.uniform(1.6, 4), c, a * .8)


def bang_viet(g, x, y, w, h, c='#33443c', khung='#8a6a48', phan=5, key='bảng'):
    """Bảng đen có vài nét phấn (chỉ vạch, không chữ)."""
    r = g.rng(key)
    B(g, x - 12, y - 12, w + 24, h + 24, khung, r=3, k=.2)
    fill(g, R(x, y, w, h), [shade(c, .10), shade(c, -.10)])
    smoke_tex(g, R(x, y, w, h), '#e8ece6', .16, 1.1)
    for i in range(phan):
        yy = y + h * (.18 + .66 * i / max(1, phan))
        a = x + w * r.uniform(.06, .12)
        while a < x + w * r.uniform(.5, .9):
            ln = w * r.uniform(.03, .10)
            g.line([(a, yy + r.uniform(-2, 2)), (a + ln, yy + r.uniform(-2, 2))], max(2, h * .014), '#eef0e6', .62)
            a += ln + w * .025
    B(g, x + 4, y + h + 10, w - 8, 8, shade(khung, .1), k=.25)


def mui_dat(g, x0, x1, y, h, c, key='mũi đất', phai=1, duoi=None):
    """Mũi đất hay đảo thoai thoải nhúng vào mặt nước y: cao ở phía x0 (phai=1) rồi hạ dần về x1. Trả về các điểm sống."""
    f = song(g.rng(key), 4)
    n = 26
    pts = []
    for i in range(n + 1):
        u = i / n
        k = (1 - u) ** 1.25 if phai > 0 else u ** 1.25
        pts.append((lerp(x0, x1, u), y - h * k * (1 + .26 * f(u * 5.)) - (0 if i in (0, n) else 2)))
    fill(g, L(pts + [(x1, y), (x0, y)]), [c, duoi or shade(c, .15)], (0, y - h), (0, y))
    return pts


def may_mem(g, x, y, w, h, c='#ffffff', a=.55, scale=1.1, sx=4., off=(0, 0)):
    """Dải mây từ vân khói, tan dần cả bốn phía; (x, y) là tâm."""
    b = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h)
    g.c.saveLayer(b)
    smoke_tex(g, R(x - w / 2, y - h / 2, w, h), c, a, scale, off, sx)
    m = skia.Matrix()
    m.setScale(1., h / w, x, y)
    p = skia.Paint(Shader=skia.GradientShader.MakeRadial((x, y), w / 2, [skia.ColorBLACK, skia.ColorBLACK, skia.ColorTRANSPARENT], [0, .35, 1.], skia.TileMode.kClamp, 0, m))
    p.setBlendMode(skia.BlendMode.kDstIn)
    g.c.drawPaint(p)
    g.c.restore()


def dat_nut(g, P, X0, X1, s0, s1, w=120, ns=9, key='đất nứt', c='#4f3a28', a=.85, sang='#f0dcb0', d=6., bo=None):
    """Mạng đất nứt chân chim theo phối cảnh: lưới ô lệch hàng có đỉnh xô ngẫu nhiên, khe tối mép sáng. bo(x, y) → True thì bỏ cạnh."""
    r = g.rng(key)
    S_ = P.depth(s0, s1, ns)
    n = int((X1 - X0) / w)
    V = [[P(X0 + (i + r.uniform(-.34, .34)) * w, 0, s * (1 + r.uniform(-.030, .030))) for i in range(n + 1)] for s in S_]
    for j in range(ns + 1):
        for i in range(n):
            ds = [(V[j][i], V[j][i + 1])] if r.random() < .94 else []
            if j < ns and (i + j) % 2 == 0:
                ds.append((V[j][i], V[j + 1][i]))
            elif j < ns and r.random() < .16:
                ds.append((V[j][i], (lerp(V[j][i][0], V[j + 1][i + 1][0], .45), lerp(V[j][i][1], V[j + 1][i + 1][1], .45))))
            for p, q in ds:
                if bo and bo((p[0] + q[0]) / 2, (p[1] + q[1]) / 2):
                    continue
                m = ((p[0] + q[0]) / 2 + r.uniform(-7, 7) * S_[j], (p[1] + q[1]) / 2 + r.uniform(-4, 4) * S_[j])
                k = max(1., d * S_[j] * r.uniform(.5, 1.25))
                g.line([p, m, q], k, c, a)
                g.line([(p[0], p[1] + k * .8), (m[0], m[1] + k * .8), (q[0], q[1] + k * .8)], max(.8, k * .4), sang, a * .6)


def bao_hang(g, x, y, w, h, c='#d9c8a2', rot=0., key=''):
    """Bao tải nằm: thân gối dẹt, hai tai buộc, đường khâu. (x, y) giữa đáy."""
    with g.at(x, y, rot=rot):
        p = S([(-w * .50, -h * .10), (-w * .53, -h * .52), (-w * .44, -h * .94), (0, -h * 1.02), (w * .44, -h * .94), (w * .53, -h * .52), (w * .50, -h * .10), (w * .3, 0), (-w * .3, 0)])
        fill(g, p, [shade(c, .22), c, shade(c, -.30)])
        tex(g, p, 'min', .8, .35)
        for k in (-1, 1):
            fill(g, L([(k * w * .46, -h * .92), (k * w * .58, -h * 1.04), (k * w * .52, -h * .74)]), [shade(c, .1), shade(c, -.2)])
        g.line([(-w * .40, -h * .82), (w * .40, -h * .82)], max(1.5, h * .03), shade(c, -.35), .55)
        g.curve([(-w * .3, -h * .3), (0, -h * .24), (w * .32, -h * .34)], max(1.5, h * .03), shade(c, -.3), .4)


def dua_nuoc(g, x, y, h, lech, c='#5f8f42', key=0, n=26):
    """Một tàu dừa nước mọc từ bùn: sống lá cong ngả, lá chét dày rủ hai bên."""
    r = g.rng(f'tàu{key}')
    P0, P1, P2 = (x, y), (x + lech * .10, y - h * .85), (x + lech, y - h)
    pt = lambda u: ((1 - u) ** 2 * P0[0] + 2 * u * (1 - u) * P1[0] + u * u * P2[0], (1 - u) ** 2 * P0[1] + 2 * u * (1 - u) * P1[1] + u * u * P2[1])
    for s, k in ((-1, -.26), (1, .10)):
        for i in range(n):
            u = .14 + .86 * i / n
            px, py = pt(u)
            e = h * .30 * math.sin(math.pi * (.18 + u * .72)) * r.uniform(.9, 1.1)
            up = 1 - u
            q = (px + s * e * .95 + lech * .10, py - e * (.55 * up - .30 * u))
            m = (px + s * e * .5 + lech * .04, py - e * (.44 * up + .02))
            fill(g, S([(px, py + h * .010), m, q, (m[0], m[1] + h * .030)]), [shade(c, k + .10), shade(c, k - .10)])
    g.curve([pt(k / 7) for k in range(8)], max(2., h * .020), shade(c, .12))


# ================================================================ con vật nền, vòm gạch, khung tranh
def ngua(g, x, y, h, c='#ece8dc', f=1, gam=False, bom='#d2ccbc', key='ngựa'):
    """Ngựa đứng nghiêng: (x, y) mặt đất giữa thân, h cao tới vai; f hướng đầu; gam: cúi gặm cỏ."""
    k = h
    with g.at(x, y, scale=f * k, sy=k):
        toi = shade(c, -.32)
        for X, q in ((-.40, .02), (.30, -.02)):                                  # hai chân phía khuất
            fill(g, L([(X - .05, -.56), (X + .055, -.56), (X + .022 + q, -.30), (X + .030 + q, -.26), (X + .012 + q, -.07), (X + .04 + q, 0), (X - .025 + q, 0), (X - .018 + q, -.26), (X - .024 + q, -.30)]), toi)
        tail = S([(-.55, -.86), (-.66, -.74), (-.68, -.44), (-.63, -.18), (-.58, -.30), (-.56, -.62), (-.50, -.80)])
        fill(g, tail, [bom, shade(bom, -.3)])
        fill(g, S([(-.55, -.84), (-.40, -.95), (-.12, -.90), (.16, -.98), (.34, -.92), (.41, -.70), (.32, -.50), (.05, -.44), (-.22, -.47), (-.44, -.56), (-.57, -.68)]), [shade(c, .22), c, shade(c, -.30)])
        if gam:
            co = [(.12, -.97), (.42, -.86), (.66, -.50), (.74, -.20), (.60, -.14), (.48, -.42), (.30, -.62), (.24, -.70)]
            dau = [(.56, -.36), (.70, -.38), (.79, -.22), (.84, -.04), (.78, .0), (.70, -.02), (.60, -.18)]
            tai, mat = [(.60, -.36), (.61, -.47), (.67, -.37)], (.70, -.25)
            bm = [(.14, -.99), (.40, -.90), (.64, -.54), (.60, -.44), (.46, -.62), (.28, -.80)]
        else:
            co = [(.10, -.96), (.30, -1.10), (.42, -1.34), (.52, -1.44), (.62, -1.34), (.56, -1.14), (.45, -.86), (.38, -.70), (.22, -.74)]
            dau = [(.44, -1.40), (.53, -1.47), (.64, -1.38), (.80, -1.20), (.85, -1.12), (.80, -1.06), (.70, -1.09), (.58, -1.18), (.50, -1.22)]
            tai, mat = [(.47, -1.43), (.48, -1.56), (.55, -1.45)], (.63, -1.31)
            bm = [(.10, -.97), (.26, -1.14), (.38, -1.38), (.50, -1.48), (.47, -1.32), (.40, -1.12), (.28, -.92)]
        fill(g, S(co), [shade(c, .22), c, shade(c, -.22)])
        fill(g, S(dau), [shade(c, .18), shade(c, -.16)])
        fill(g, S(bm), [shade(bom, .1), shade(bom, -.2)])
        fill(g, L(tai), c)
        E(g, mat[0], mat[1], .014, .016, '#2a221e')
        for X in (-.47, .24):                                                    # hai chân phía máy
            fill(g, L([(X - .06, -.62), (X + .10, -.62), (X + .045, -.31), (X + .052, -.26), (X + .026, -.07), (X + .062, 0), (X - .022, 0), (X - .012, -.26), (X - .020, -.31)]), [c, shade(c, -.24)])
            fill(g, L([(X - .014, -.035), (X + .044, -.035), (X + .062, 0), (X - .022, 0)]), '#6d6258')


def dau_ngua(g, x, y, s, c='#ece8dc', f=1, bom='#cfc8b8', nghieng=0.):
    """Đầu và cổ ngựa ló qua vách chuồng: (x, y) chân cổ, s cao từ chân cổ tới đỉnh tai."""
    with g.at(x, y, scale=f * s, sy=s, rot=nghieng):
        fill(g, S([(-.30, .06), (-.26, -.38), (-.10, -.74), (.06, -.90), (.20, -.84), (.24, -.62), (.20, -.38), (.26, .06)]), [shade(c, .2), c, shade(c, -.28)])
        fill(g, L([(.02, -.86), (.04, -1.04), (.13, -.88)]), [c, shade(c, -.2)])
        fill(g, S([(.0, -.84), (.10, -.93), (.24, -.86), (.42, -.62), (.60, -.42), (.63, -.32), (.55, -.25), (.42, -.29), (.26, -.42), (.10, -.52), (.02, -.66)]), [shade(c, .24), c, shade(c, -.22)])
        fill(g, L([(.12, -.88), (.16, -1.05), (.22, -.86)]), [shade(c, .1), shade(c, -.15)])
        fill(g, S([(.03, -.95), (-.14, -.80), (-.30, -.42), (-.36, .0), (-.24, .02), (-.16, -.36), (-.02, -.68), (.08, -.80)]), [shade(bom, .12), shade(bom, -.22)])
        fill(g, S([(.10, -.95), (.24, -.80), (.27, -.68), (.18, -.72), (.12, -.82)]), bom)
        E(g, .25, -.71, .026, .024, '#1e1816')
        E(g, .258, -.718, .008, .008, '#ffffff', .9)
        E(g, .565, -.36, .018, .012, '#5a4a48', rot=40)
        g.curve([(.44, -.30), (.52, -.32), (.58, -.29)], .010, '#7a6a64', .8)


def co_trang(g, x, y, h, c='#fbf8f0', f=1, bay=None):
    """Cò trắng: đứng một dáng, hoặc bay với pha vỗ cánh bay (0..1)."""
    with g.at(x, y, scale=f * h, sy=h):
        if bay is None:
            for q in (-.03, .05):
                g.line([(q, 0), (q + .01, -.42)], .022, '#4a4640')
            fill(g, S([(-.30, -.40), (-.08, -.58), (.12, -.56), (.16, -.46), (.02, -.38), (-.18, -.36)]), [c, shade(c, -.16)])
            g.curve([(.10, -.52), (.20, -.62), (.10, -.76), (.16, -.90), (.24, -.92)], .055, c)
            fill(g, L([(.24, -.96), (.44, -.90), (.24, -.885)]), '#d9a23c')
        else:
            u = math.sin(bay * 2 * math.pi)
            fill(g, S([(-.34, .02), (0., -.07), (.26, -.04), (.30, .02), (.0, .07)]), c)
            for q, k in ((.10, .82), (-.04, 1.)):                                # cánh xa rồi cánh gần, cùng nhịp
                v = -.16 - .52 * u
                fill(g, L([(-.10 + q, 0), (-.30 + q, v * .62 * k), (-.44 + q, v * 1.15 * k), (-.14 + q, v * .92 * k), (.12 + q, 0)]), [shade(c, -.10 if q > 0 else 0), shade(c, -.16)])
            g.line([(-.30, .02), (-.62, .04)], .03, '#4a4640')
            fill(g, L([(.28, -.04), (.48, .0), (.28, .03)]), '#d9a23c')


def vom_gach(g, P, R_, Y0, s0, s1, c='#a5674a', key='vòm gạch', mach=26, hang=9, sang=.2):
    """Vòm nôi gạch một điểm tụ: vách đứng cao Y0 rồi nửa vòm bán kính R_, từ s0 (xa) tới s1 (gần). Vẽ theo từng dải dọc có mạch so le."""
    r = g.rng(key)
    n = 12
    an = [math.pi * i / n for i in range(n + 1)]
    prof = [(-R_, 0), (-R_, Y0 * .33), (-R_, Y0 * .66)] + [(-R_ * math.cos(t), Y0 + R_ * math.sin(t)) for t in an] + [(R_, Y0 * .66), (R_, Y0 * .33), (R_, 0)]
    S_ = P.depth(s0, s1, mach)
    for i in range(len(prof) - 1):
        a, b_ = prof[i], prof[i + 1]
        u = (i + .5) / (len(prof) - 1)
        k = -.34 + .30 * abs(2 * u - 1) + sang * (1 - abs(2 * u - 1)) * .2
        fill(g, L([P(*a, s0), P(*b_, s0), P(*b_, s1), P(*a, s1)]), [shade(c, k - .16), shade(c, k + .10)], P(*a, s0), P(*a, s1))
        for j in range(mach):
            sa, sb = S_[j], S_[j + 1]
            m = 2 if i < 3 or i > len(prof) - 5 else 3
            for q in range(m):
                u0, u1 = q / m, (q + 1) / m
                A = (lerp(a[0], b_[0], u0), lerp(a[1], b_[1], u0))
                B_ = (lerp(a[0], b_[0], u1), lerp(a[1], b_[1], u1))
                if r.random() < .22:
                    fill(g, L([P(*A, sa), P(*B_, sa), P(*B_, sb), P(*A, sb)]), shade(c, k + r.uniform(-.16, .20)), a=.6)
                if (j + q) % 2 == 0:
                    g.line([P(*A, sb), P(*B_, sb)], max(.9, 2.4 * sb), shade(c, -.55), .5)
        g.line([P(*a, s0), P(*a, s1)], 1.8, shade(c, -.55), .45)


def lat_da(g, P, X0, X1, s0, s1, c, w=150, ns=8, key='lát đá', a=1.):
    """Nền lát đá phiến theo phối cảnh: hàng so le, mỗi phiến một sắc."""
    r = g.rng(key)
    S_ = P.depth(s0, s1, ns)
    for j in range(ns):
        X = X0 - r.uniform(0, w)
        while X < X1:
            ww = w * r.uniform(.7, 1.35)
            k = r.uniform(-.13, .13)
            q = [P(X + 3, 0, S_[j] * 1.004), P(X + ww - 3, 0, S_[j] * 1.004), P(X + ww - 3, 0, S_[j + 1] * .994), P(X + 3, 0, S_[j + 1] * .994)]
            fill(g, L(q), [shade(c, k + .05), shade(c, k - .08)], a=a)
            g.line([q[0], q[1]], max(1., 2 * S_[j]), shade(c, k + .24), .5 * a)
            X += ww


def canh(g, pts, w0, w1, c='#5a4436', van=True):
    """Thân hoặc cành cây cong qua nhiều điểm, thon dần từ w0 tới w1, có vệt sáng dọc."""
    q = []
    n = len(pts)
    for i in range(n - 1):
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(n - 1, i + 2)]
        for k in range(6):
            t = k / 6
            q.append(tuple(.5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    q.append(pts[-1])
    a, d = [], []
    for i, (x, y) in enumerate(q):
        x0, y0 = q[max(0, i - 1)]
        x1, y1 = q[min(len(q) - 1, i + 1)]
        l = math.hypot(x1 - x0, y1 - y0) or 1.
        w = lerp(w0, w1, i / (len(q) - 1)) / 2
        nx, ny = -(y1 - y0) / l * w, (x1 - x0) / l * w
        a.append((x + nx, y + ny))
        d.append((x - nx, y - ny))
    xs = [p[0] for p in a + d]
    ys = [p[1] for p in a + d]
    doc = max(ys) - min(ys) > max(xs) - min(xs)
    fill(g, L(a + d[::-1]), [shade(c, .16), c, shade(c, -.30)], (min(xs), 0) if doc else (0, min(ys)), (max(xs), 0) if doc else (0, max(ys)))
    if van and w0 > 14:
        for u in (-.45, .1, .5):
            g.curve([(lerp(p[0], r[0], .5 + u / 2), lerp(p[1], r[1], .5 + u / 2)) for p, r in zip(a[::3], d[::3])], max(1.4, w0 * .05), shade(c, -.4 if u > 0 else .3), .5)


def nguoi_ngu(g, x, y, w, c='#7a8494', f=1, da='#c9a07c', key=''):
    """Người ngủ ngoài trời thấy rõ từ xa: gối bọc đồ, đầu tròn có tóc, chăn hai múi (vai cao, chân thấp), viền chăn sáng. w ≥ 90 mới đẹp."""
    r = g.rng(f'ngủ{key}{x:.0f}')
    h = w * r.uniform(.25, .30)
    X = lambda u: x + f * w * u
    R_ = w * .098                                                                # đầu to rõ, nằm hẳn trên gối
    contact(g, x, y, w * .56, h * .22, .5)
    goi = r.choice(('#f4ead2', '#e6d3b0', '#d3dce8'))
    fill(g, S([(X(-.60), y), (X(-.62), y - h * .26), (X(-.50), y - h * .40), (X(-.34), y - h * .30), (X(-.30), y)]), [goi, shade(goi, -.36)])
    # bàn chân thò khỏi chăn: đọc ra người ngay cả khi nhỏ
    for u, k in ((.50, .34), (.545, .20)):
        fill(g, S([(X(u - .03), y - h * k + h * .16), (X(u - .01), y - h * (k + .34)), (X(u + .035), y - h * (k + .38)), (X(u + .05), y - h * (k + .06)), (X(u + .03), y)]), [shade(da, .06), shade(da, -.22)])
    q = r.uniform(.62, .80)
    p = S([(X(-.29), y), (X(-.31), y - h * .50), (X(-.21), y - h * 1.0), (X(-.05), y - h * .90), (X(.12), y - h * q), (X(.24), y - h * (q + .06)), (X(.38), y - h * .52), (X(.50), y - h * .46), (X(.51), y)])
    fill(g, p, [shade(c, .26), c, shade(c, -.42)], (x, y - h), (x, y))
    with g.clip(p):
        g.curve([(X(-.24), y - h * 1.1), (X(-.20), y - h * .5), (X(-.27), y)], w * .06, shade(c, .5), .95)
        for u in (.05, .24):
            g.curve([(X(u), y - h * .9), (X(u + .05), y - h * .45), (X(u + .03), y)], max(1.4, w * .012), shade(c, -.40), .6)
    E(g, X(-.415), y - h * .40 - R_ * .55, R_, R_ * 1.02, da)
    toc = r.choice(('#2a2220', '#4a342a', '#8a8078', '#30282a', '#6a3e28'))
    yh = y - h * .40 - R_ * .55
    fill(g, S([(X(-.415) - f * R_ * 1.04, yh + R_ * .30), (X(-.415) - f * R_ * 1.12, yh - R_ * .45), (X(-.415) - f * R_ * .30, yh - R_ * 1.16), (X(-.415) + f * R_ * .72, yh - R_ * .92), (X(-.415) + f * R_ * .62, yh - R_ * .46), (X(-.415) - f * R_ * .30, yh - R_ * .30)]), toc)
    if w > 120:
        g.curve([(X(-.415) + f * R_ * .22, yh + R_ * .10), (X(-.415) + f * R_ * .42, yh + R_ * .20), (X(-.415) + f * R_ * .64, yh + R_ * .08)], max(1.6, w * .011), '#3a2a26')
    # cánh tay vắt trên chăn
    g.curve([(X(-.24), y - h * .84), (X(-.10), y - h * .60), (X(.03), y - h * .66)], w * .052, shade(c, .34))
    E(g, X(.045), y - h * .66, w * .030, w * .028, da)
