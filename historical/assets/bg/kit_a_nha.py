"""Bộ vẽ dùng chung cho lô bối cảnh 05: nhà cửa, lạc đà, đồi cát, cuộn giấy, đồ phố. Dựa trên _kit và kit_a_canh; chỉ hình trang trí nền."""
from .kit_a_canh import *


# ================================================================ sa mạc
def lac_da(g, x, y, h, c='#b08a5c', f=1, nam=False, hang=None, a=1.):
    """Lạc đà một bướu cỡ nền: (x, y) chân giữa, h cao tới đầu; nam: nằm; hang: màu hàng thồ."""
    s, d = h, shade(c, -.32)
    if nam:
        y -= s * .02
        fill(g, S([(x - f * s * .42, y), (x - f * s * .40, y - s * .20), (x - f * s * .12, y - s * .34), (x + f * s * .02, y - s * .50), (x + f * s * .16, y - s * .32), (x + f * s * .34, y - s * .22), (x + f * s * .36, y)]), [shade(c, .22), shade(c, -.28)], a=a)
        g.curve([(x + f * s * .30, y - s * .16), (x + f * s * .52, y - s * .12), (x + f * s * .56, y - s * .46)], s * .085, c, a)
        E(g, x + f * s * .62, y - s * .50, s * .10, s * .055, c, a, rot=f * 12)
        g.line([(x - f * s * .3, y - s * .02), (x + f * s * .42, y - s * .02)], s * .06, d, a)
    else:
        for k, o in ((-.24, .02), (-.14, -.02), (.20, .02), (.29, -.02)):
            g.line([(x + f * k * s, y - s * .40), (x + f * (k + o) * s, y)], s * .042, d if o < 0 else shade(c, -.1), a)
        fill(g, S([(x - f * s * .33, y - s * .36), (x - f * s * .33, y - s * .54), (x - f * s * .12, y - s * .62), (x, y - s * .78), (x + f * s * .12, y - s * .62), (x + f * s * .32, y - s * .56), (x + f * s * .34, y - s * .38), (x, y - s * .34)]), [shade(c, .24), shade(c, -.26)], a=a)
        g.curve([(x + f * s * .30, y - s * .50), (x + f * s * .50, y - s * .48), (x + f * s * .52, y - s * .86)], s * .075, c, a)
        E(g, x + f * s * .58, y - s * .90, s * .095, s * .05, c, a, rot=f * 12)
        g.curve([(x - f * s * .33, y - s * .5), (x - f * s * .38, y - s * .4), (x - f * s * .37, y - s * .28)], s * .02, d, a)
    if hang:
        t = y - (s * .16 if nam else s * .44)
        fill(g, S([(x - s * .20, t - s * .22), (x + s * .20, t - s * .22), (x + s * .24, t + s * .06), (x - s * .24, t + s * .06)]), [shade(hang, .2), shade(hang, -.25)], a=a)
        g.line([(x - s * .2, t - s * .08), (x + s * .2, t - s * .08)], s * .02, '#5a4030', a)


def don_cat(g, chan, dinh, song_, c, toi, phai=1):
    """Đụn cát: chan (x0, x1, y) đáy, dinh là các điểm sống lưng trái→phải, song_ là đường gờ uốn từ đỉnh xuống đáy chia mặt nắng và mặt khuất.
    phai=1: nắng từ phải."""
    x0, x1, y = chan
    ca = smooth_top(dinh)
    p = L(ca + [(x1, y), (x0, y)])
    fill(g, p, [shade(c, .16), c, shade(c, -.12)], (0, min(q[1] for q in dinh)), (0, y))
    ridge = smooth_top(song_)
    side = [q for q in ca if (q[0] < ridge[0][0] if phai > 0 else q[0] > ridge[0][0])]
    if phai > 0:
        m = L(side + ridge + [(x0, y)])
    else:
        m = L([(x1, y)] + ridge[::-1] + side)
    with g.clip(p):
        fill(g, m, [toi, mix(toi, c, .35)], (0, min(q[1] for q in dinh)), (0, y))
        g.line(ridge, 3.2, shade(c, .5), .75)
    g.line(ca, 2.4, shade(c, .5), .5)


def smooth_top(pts, n=9):
    """Các điểm trên đường Catmull-Rom đi qua pts."""
    q = [pts[0], *pts, pts[-1]]
    out = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]
        for k in range(n):
            t = k / n
            out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return out + [pts[-1]]


def gon_cat(g, y0, y1, c, key='gợn cát', n=60, a=.4, x0=-500, x1=2420):
    """Vân gợn trên cát gần, to dần về phía máy."""
    rnd = g.rng(key)
    for i in range(n):
        v = (i / n) ** 1.5
        y = lerp(y0, y1, v)
        x = rnd.uniform(x0, x1 - 200)
        w = rnd.uniform(180, 520)
        k = lerp(2, 9, v)
        pts = [(x + w * j / 7, y + k * math.sin(j * 1.2 + i) + rnd.uniform(-1, 1)) for j in range(8)]
        g.curve(pts, lerp(1.6, 5, v), shade(c, -.30), a)
        g.curve([(p, q + lerp(1.8, 5, v)) for p, q in pts], lerp(1.2, 4, v), shade(c, .28), a)


# ================================================================ giấy cuộn
def cuon(g, x, y, r, c='#d9c08a', a=1.):
    """Đầu cuộn giấy nhìn thẳng."""
    fill(g, O(x, y, r, r), [shade(c, .22), shade(c, -.26)], (x - r, y - r), (x + r, y + r), a=a)
    g.c.drawPath(O(x, y, r * .62, r * .62), g.stroke_paint(shade(c, -.42), max(1., r * .10), .7 * a))
    E(g, x, y, r * .26, r * .26, shade(c, -.62), a)
    g.line([(x + r * .30, y - r * .2), (x + r * .86, y - r * .34)], max(1., r * .08), shade(c, -.42), .7 * a)


def chong_cuon(g, path, box, r, key='cuộn', c=('#d9c08a', '#c9a86c', '#e4d0a0', '#b8945c', '#cdb27a')):
    """Lấp kín một vùng bằng đầu cuộn giấy xếp so le, lẫn vài bọc vải."""
    x0, y0, x1, y1 = box
    rnd = g.rng(key)
    fill(g, path, ['#4a3422', '#2e2018'])
    with g.clip(path):
        j, y = 0, y1 + r
        while y > y0 - r:
            x = x0 - r + (j % 2) * r
            while x < x1 + r:
                k = r * rnd.uniform(.84, 1.02)
                cuon(g, x + rnd.uniform(-2, 2), y + rnd.uniform(-2, 2), k, shade(rnd.choice(c), rnd.uniform(-.14, .12)))
                x += 2 * r * .97
            y -= r * 1.70
            j += 1


# ================================================================ nhà cửa
def nha_go(g, x, y, w, h, c='#8a6a48', key='nhà gỗ', cao=None, cua=True, sang=None, mai='#6d5844', dien='#c9a56c'):
    """Nhà gỗ tròn đầu hồi quay ra: vách gỗ tròn, diềm mái chạm răng cưa, cửa sổ nhỏ. (x, y) góc dưới trái."""
    cao = cao or w * .62
    ap, m = (x + w / 2, y - h - cao), w * .10
    go_tron(g, x, x + w, y - h, y, max(12, h / 9), c, key, 2)
    with g.clip(L([(x, y - h + 4), (x + w, y - h + 4), ap])):
        planks_v(g, x, x + w, y - h - cao, y - h + 4, max(12, w * .07), shade(c, -.08), key + 'hồi')
    for sg in (-1, 1):
        a = (x + w / 2 + sg * (w / 2 + m), y - h + m * 1.15)
        q = L([ap, (ap[0], ap[1] - w * .09), (a[0] + sg * 4, a[1] - w * .04), (a[0], a[1] + w * .02)])
        fill(g, q, [shade(mai, .2), shade(mai, -.25)])
        n = 13
        for i in range(n):                                                       # răng cưa diềm mái
            u = (i + .5) / n
            bx, by = lerp(ap[0], a[0], u), lerp(ap[1], a[1], u)
            Q(g, [(bx - w * .026, by - 2), (bx + w * .026, by - 2 + sg * 0), (bx, by + w * .045)], dien)
        g.line([ap, a], w * .022, shade(dien, .15), cap='butt')
    B(g, ap[0] - w * .022, ap[1] - w * .16, w * .044, w * .20, dien, r=3, k=.2)
    s = w * .15
    for i, u in enumerate((.26, .74) if cua else (.22, .5, .78)):
        cx, cy = x + w * u, y - h * .56
        g.path(R(cx - s * .66, cy - s * .72, s * 1.32, s * 1.44), dien, outline=False, shade_k=.2)
        fill(g, R(cx - s * .46, cy - s * .52, s * .92, s * 1.04), [sang, shade(sang, -.2)] if sang and i == 0 else ['#2c2a30', '#45424a'])
        g.line([(cx, cy - s * .5), (cx, cy + s * .5)], s * .08, shade(dien, -.2))
    if cua:
        B(g, x + w * .43, y - h * .62, w * .16, h * .62, shade(c, -.40), k=.2)
        B(g, x + w * .41, y - h * .66, w * .20, h * .05, dien, k=.2)


def cua_vom(g, x, y, w, h, c, trong='#2a1f20', nhon=False, vien=8):
    """Ô cửa vòm tròn hoặc nhọn; (x, y) là giữa ngưỡng."""
    r = w / 2
    n = 12
    if nhon:
        pts = [(x - r, y), (x - r, y - h + r * 1.5), (x - r * .72, y - h + r * .72), (x, y - h), (x + r * .72, y - h + r * .72), (x + r, y - h + r * 1.5), (x + r, y)]
    else:
        pts = [(x - r, y)] + [(x - r * math.cos(math.pi * i / n), y - h + r - r * math.sin(math.pi * i / n)) for i in range(n + 1)] + [(x + r, y)]
    fill(g, L(pts), [trong, shade(trong, .18)] if isinstance(trong, str) else trong)
    if vien:
        g.line(pts, vien, c)
        g.line([(a + vien * .3, b + vien * .2) for a, b in pts], vien * .3, shade(c, .35), .7)
    return pts


def mai_nhin_ngang(g, x0, x1, y0, y1, lech, c, key, hang=6, cot=30):
    """Mái dốc nhìn ngang: diềm y1, nóc y0, thụt hai đầu lech; ngói hàng cột nhẹ nét."""
    q = [(x0 + lech, y0), (x1 - lech, y0), (x1, y1), (x0, y1)]
    fill(g, L(q), [shade(c, .16), shade(c, -.18)], (0, y0), (0, y1))
    rnd = g.rng(key)
    for j in range(1, hang):
        u = j / hang
        g.line([(lerp(q[0][0], q[3][0], u), lerp(y0, y1, u)), (lerp(q[1][0], q[2][0], u), lerp(y0, y1, u))], 2.4, shade(c, -.36), .5)
    for j in range(hang):
        for i in range(cot):
            u, v = (i + (j % 2) * .5) / cot, j / hang
            a = lerp(lerp(q[0][0], q[3][0], v), lerp(q[1][0], q[2][0], v), u)
            g.line([(a, lerp(y0, y1, v)), (a, lerp(y0, y1, v + 1 / hang))], 1.6, shade(c, rnd.choice((-.4, -.3, .2))), .4)
    g.line([q[0], q[1]], 8, shade(c, -.25))
    g.line([q[3], q[2]], 6, shade(c, -.45))


def cua_so(g, x, y, w, h, khung='#d9d2c0', kinh=('#3a4552', '#5e6d7a'), o=(2, 3), chop=None, sang=None):
    """Cửa sổ kính chia ô; (x, y) góc trên trái; chop: màu cánh chớp hai bên; sang: màu đèn trong nhà."""
    if chop:
        for k in (-1, 1):
            a = x - w * .46 if k < 0 else x + w * 1.02
            B(g, a, y, w * .44, h, chop, k=.2)
            for i in range(int(h / 11)):
                g.line([(a + w * .05, y + 7 + i * 11), (a + w * .39, y + 7 + i * 11)], 3, shade(chop, -.3), .6)
    B(g, x - 6, y - 6, w + 12, h + 12, khung, k=.2)
    fill(g, R(x, y, w, h), [mix(sang, '#ffffff', .2), sang] if sang else list(kinh), (x, y), (x + w, y + h))
    if not sang:
        fill(g, L([(x, y + h * .5), (x + w * .5, y), (x + w * .8, y), (x, y + h * .8)]), [('#ffffff', .16)] * 2)
    for i in range(1, o[0]):
        B(g, x + w * i / o[0] - 2.5, y, 5, h, khung)
    for j in range(1, o[1]):
        B(g, x, y + h * j / o[1] - 2, w, 4, khung)
    B(g, x - 12, y + h + 5, w + 24, 9, shade(khung, -.1), k=.25)


def mau_nui(a, b, n):
    return [mix(a, b, i / max(1, n - 1)) for i in range(n)]


# ================================================================ tường chạy xiên theo phối cảnh
class TuongXien:
    """Mặt phẳng đứng chạy xiên: cạnh xa (x0, đỉnh yt0, chân yb0), cạnh gần (x1, yt1, yb1). Gọi (u, v): u 0..1 dọc tường tính đúng phối cảnh, v 0 chân, 1 đỉnh."""

    def __init__(self, x0, yt0, yb0, x1, yt1, yb1):
        self.a, self.b = (x0, yt0, yb0), (x1, yt1, yb1)
        self.z0, self.z1 = 1. / (yb0 - yt0), 1. / (yb1 - yt1)

    def z(self, u):
        return lerp(self.z0, self.z1, u)

    def k(self, u):
        """Bề cao tường trên màn hình ở u."""
        return 1. / self.z(u)

    def __call__(self, u, v):
        z = self.z(u)
        x, t, b = (lerp(p * self.z0, q * self.z1, u) / z for p, q in zip(self.a, self.b))
        return x, lerp(b, t, v)

    def o(self, u0, u1, v0, v1):
        return [self(u0, v0), self(u1, v0), self(u1, v1), self(u0, v1)]

    def vom(self, uc, w, v0, v1, n=12, nhon=False):
        """Đường viền ô vòm tâm uc, nửa rộng w (theo u), từ v0 lên đỉnh v1."""
        r = min(.5, .9) * (v1 - v0)
        out = [self(uc - w, v0)]
        for i in range(n + 1):
            a = math.pi * i / n
            h = math.sin(a) ** (1. if not nhon else 1.5)
            out.append(self(uc - w * math.cos(a), v1 - r + r * h))
        return out + [self(uc + w, v0)]


def nha_dat(g, x, y, w, h, d, c, key='nhà đất', bong='#8a5a50', sang=1, xien=.42, cua=1, vien='#f3e7d2', lo_tran=True):
    """Nhà đất mái bằng nhìn từ trên cao xuống: (x, y) góc trước dưới trái; d: bề sâu lùi lên trên; sang=1 nắng từ phải."""
    rnd = g.rng(f'{key}{x:.0f}{y:.0f}')
    dx, dy = d * xien * sang * -1, -d * .55
    top = [(x, y - h), (x + w, y - h), (x + w + dx, y - h + dy), (x + dx, y - h + dy)]
    if sang > 0:                                                                # thấy hồi phải: mặt hồi hứng nắng
        side = [(x + w, y), (x + w - dx * .0 + d * .30, y - d * .40), (x + w + d * .30, y - h - d * .40), (x + w, y - h)]
        top = [(x, y - h), (x + w, y - h), (x + w + d * .30, y - h - d * .40), (x + d * .30, y - h - d * .40)]
    else:
        side = [(x, y), (x - d * .30, y - d * .40), (x - d * .30, y - h - d * .40), (x, y - h)]
        top = [(x, y - h), (x + w, y - h), (x + w - d * .30, y - h - d * .40), (x - d * .30, y - h - d * .40)]
    fill(g, L(side), [shade(c, .30), shade(c, .12)])
    f = L([(x, y), (x + w, y), (x + w, y - h), (x, y - h)])
    fill(g, f, [mix(bong, c, .42), mix(bong, c, .22)], (x, y), (x + w, y - h))
    fill(g, L(top), [shade(c, .22), shade(c, .02)], top[3], top[0])
    if lo_tran:                                                                 # lan can và lòng mái
        m = [(lerp(sum(p[0] for p in top) / 4, p[0], .86), lerp(sum(p[1] for p in top) / 4, p[1], .80)) for p in top]
        fill(g, L(m), [mix(bong, c, .55), shade(c, .06)], m[3], m[0])
        g.line(m[2:] + m[:1], 2, shade(c, -.35), .5)
    g.line([top[0], top[1]], 2.4, shade(c, .42), .8)
    if cua:
        u = rnd.uniform(.22, .6)
        a, b_ = x + w * u, h * .56
        cua_vom(g, a, y, max(9, w * .15), b_, vien, '#3a2424', vien=max(1.5, w * .022))
        for k in range(rnd.randint(1, 3)):
            q = x + w * ((u + .22 + k * .16) % .9 + .04)
            B(g, q, y - h * .72, max(3, w * .035), max(4, h * .13), '#3a2424')
    for k in range(int(w / 26)):                                                # đầu dầm nhô
        E(g, x + 12 + k * 26, y - h * .90, 2.4, 2., shade(bong, -.3))


def tang_bang(g, x, y, rx, ry, c='#f2f8fb', canh='#8fb4c4', key=0, day=.5):
    """Một tảng băng trôi nhìn chếch: mặt trắng nhiều cạnh, bề dày xanh phía trước."""
    r = g.rng(f'băng{key}')
    n = 9
    p = [(x + rx * r.uniform(.72, 1.) * math.cos(2 * math.pi * i / n), y + ry * r.uniform(.72, 1.) * math.sin(2 * math.pi * i / n)) for i in range(n)]
    low = [(a, b + ry * day) for a, b in p]
    fill(g, L(low), [canh, shade(canh, -.25)])
    fill(g, L([p[k] for k in range(n)]), [c, mix(c, canh, .22)])
    a, d = p[n // 2], p[0]
    g.line([(lerp(a[0], d[0], .3), lerp(a[1], d[1], .3) - ry * .2), (x, y), (lerp(a[0], d[0], .8), lerp(a[1], d[1], .8) + ry * .2)], max(1.5, ry * .09), mix(canh, '#ffffff', .3), .7)


def thuyen_go(g, x, y, w, h, c='#7a5a3e', key='thuyền gỗ', mui=1, cot=0., buom='#cdbb98', trong=True):
    """Thuyền ván chồng mép nhìn ngang: (x, y) giữa đáy; w dài, h bề cao mạn; mui: hướng mũi; cot: cao cột có buồm cuốn."""
    s = mui
    top = [(x - s * w * .52, y - h * 1.35), (x - s * w * .38, y - h * .98), (x, y - h * .84), (x + s * w * .36, y - h * 1.02), (x + s * w * .54, y - h * 1.60)]
    hull = smooth_top(top) + smooth_top([(x + s * w * .54, y - h * 1.60), (x + s * w * .44, y - h * .5), (x + s * w * .28, y - h * .06), (x - s * w * .26, y - h * .06), (x - s * w * .44, y - h * .5), (x - s * w * .52, y - h * 1.35)])
    if cot:
        g.line([(x, y - h * .5), (x, y - cot)], max(4, w * .018), shade(c, -.15))
        for k in (-1, 1):
            g.line([(x, y - cot * .97), (x + k * w * .46, y - h * 1.1)], 2, shade(c, -.4), .8)
        g.line([(x - w * .24, y - cot * .74), (x + w * .24, y - cot * .80)], max(3, w * .012), shade(c, -.1))
        fill(g, S([(x - w * .23, y - cot * .74), (x + w * .23, y - cot * .80), (x + w * .20, y - cot * .72), (x + w * .06, y - cot * .70), (x - w * .1, y - cot * .67), (x - w * .20, y - cot * .67)]), [shade(buom, .2), shade(buom, -.25)])
        for k in range(5):
            g.line([(x - w * .18 + k * w * .09, y - cot * (.755 + k * .010)), (x - w * .17 + k * w * .09, y - cot * (.675 + k * .012))], 3, shade(buom, -.45))
    p = L(hull)
    if trong:
        fill(g, S([(q[0], q[1]) for q in top] + [(x, y - h * .66)]), [shade(c, -.55), shade(c, -.35)])
    fill(g, p, [shade(c, .22), shade(c, -.32)], (0, y - h * 1.3), (0, y))
    with g.clip(p):
        for k in range(1, 6):
            v = k / 6
            g.curve([(a, lerp(b, y - h * .04, v)) for a, b in top], max(1.5, h * .035), shade(c, -.42), .7)
            g.curve([(a, lerp(b, y - h * .04, v) + h * .04) for a, b in top], max(1., h * .02), shade(c, .30), .5)
    g.curve(top, max(3, h * .10), shade(c, .12))


def mai_tranh(g, x0, x1, ye, yr, lech=40, c='#b89a5c', key='mái tranh', vom=0.):
    """Mái rạ nhìn ngang, nóc bo tròn, diềm dày, sợi rạ rủ."""
    p = S([(x0 - 14, ye + 8), (x0 + lech * .3, lerp(ye, yr, .5)), (x0 + lech, yr + 12), (x0 + lech + 40, yr), ((x0 + x1) / 2, yr - vom), (x1 - lech - 40, yr), (x1 - lech, yr + 12), (x1 - lech * .3, lerp(ye, yr, .5)), (x1 + 14, ye + 8), ((x0 + x1) / 2, ye + 16)])
    fill(g, p, [shade(c, .28), c, shade(c, -.28)], (0, yr), (0, ye + 14))
    rnd = g.rng(key)
    with g.clip(p):
        for _ in range(int((x1 - x0) * .55)):
            x, v = rnd.uniform(x0 - 10, x1 + 10), rnd.uniform(0, 1)
            y = lerp(yr, ye, v)
            m = (x0 + x1) / 2
            g.line([(x, y), (x + (x - m) * .035, y + rnd.uniform(16, 40))], rnd.uniform(1.2, 3), shade(c, rnd.uniform(-.4, .35)), .55)
        for v in (.36, .70):
            g.curve([(x0, lerp(yr, ye, v)), ((x0 + x1) / 2, lerp(yr, ye, v) + 6), (x1, lerp(yr, ye, v))], 6, shade(c, -.35), .35, blur=3)
    for i in range(int((x1 - x0) / 9)):
        x = x0 - 8 + i * 9
        g.line([(x, ye + 4), (x + rnd.uniform(-3, 3), ye + rnd.uniform(14, 24))], 3, shade(c, rnd.uniform(-.5, -.1)), .8)
    g.curve([(x0 + lech, yr + 8), ((x0 + x1) / 2, yr - vom - 3), (x1 - lech, yr + 8)], 14, shade(c, -.16))
    for i in range(int((x1 - x0 - 2 * lech) / 34)):
        x = x0 + lech + 10 + i * 34
        g.line([(x, yr + 4), (x + 17, yr - 7 - vom * .6), (x + 34, yr + 4)], 3, shade(c, -.42), .7)


def rao_dan(g, x0, x1, y, h, c='#8a6d4c', key='rào đan', w=5.):
    """Rào cành đan ngang quanh cọc."""
    rnd = g.rng(key)
    n = max(2, int((x1 - x0) / 46))
    for j in range(int(h / 9)):
        yy = y - 6 - j * 9
        c1 = shade(c, rnd.uniform(-.26, .24))
        g.curve([(x0 + (x1 - x0) * i / (2 * n), yy + 2.6 * (1 if (i + j) % 2 else -1) + rnd.uniform(-1, 1)) for i in range(2 * n + 1)], w, c1)
    for i in range(n + 1):
        x = lerp(x0, x1, i / n)
        g.line([(x, y + 6), (x + rnd.uniform(-3, 3), y - h - rnd.uniform(6, 22))], w * 1.7, shade(c, -.22))
        g.line([(x - 2, y), (x - 2, y - h)], w * .5, shade(c, .3), .6)


def sap_cho(g, x, y, w, h, vai, key='sạp', hang='bat', soc=None):
    """Sạp chợ: hai cọc, mái vải võng, bàn, hàng bày; hang: 'bat' | 'rau' | 'vai' | 'gio' | 'banh'."""
    rnd = g.rng(key)
    for k in (0, 1):
        g.line([(x + w * k, y), (x + w * k, y - h * (.92 + .08 * k))], 9, '#6d523a')
    ban = y - h * .36
    fill(g, L([(x - 8, ban), (x + w + 8, ban), (x + w - 2, ban + h * .07), (x + 2, ban + h * .07)]), ['#b08a5c', '#7a5a3a'])
    fill(g, L([(x + 6, ban + h * .07), (x + w - 6, ban + h * .07), (x + w - 14, y), (x + 14, y)]), ['#5a4432', '#6d523a'])
    n = max(3, int(w / 34))
    for i in range(n):
        a = x + 14 + (w - 28) * (i + .5) / n
        c = rnd.choice({'bat': ('#a5603c', '#c98f5c', '#8a5a3c'), 'rau': ('#6f8f4a', '#8fa55c', '#c9803c'), 'vai': ('#8f3f38', '#4f6a86', '#b89a4c'), 'gio': ('#a5834f', '#8a6c40'), 'banh': ('#c98f4c', '#b8783c')}[hang])
        if hang == 'vai':
            fill(g, R(a - 13, ban - 26, 26, 26, 5), [shade(c, .25), shade(c, -.25)])
        elif hang == 'bat':
            for k in range(rnd.randint(1, 3)):
                fill(g, S([(a - 14, ban - 13 - k * 9), (a + 14, ban - 13 - k * 9), (a + 8, ban - k * 9), (a - 8, ban - k * 9)]), [shade(c, .25), shade(c, -.25)])
        else:
            for k in range(4):
                E(g, a + rnd.uniform(-12, 12), ban - 6 - k * 4, 9, 7, shade(c, rnd.uniform(-.2, .2)))
    t = [(x - 22, y - h * .86), (x + w * .5, y - h * .80), (x + w + 22, y - h * .92)]
    p = [(x - 6, y - h * 1.12), (x + w * .5, y - h * 1.07), (x + w + 6, y - h * 1.16)]
    fill(g, S(p + t[::-1]), [shade(vai, .28), shade(vai, -.16)], (0, y - h * 1.12), (0, y - h * .82))
    m = 7
    if soc:
        for i in range(0, m, 2):
            u0, u1 = i / m, (i + 1) / m
            q = [(lerp(p[0][0], p[2][0], u0), lerp(p[0][1], p[2][1], u0) + h * .05 * math.sin(math.pi * u0)), (lerp(p[0][0], p[2][0], u1), lerp(p[0][1], p[2][1], u1) + h * .05 * math.sin(math.pi * u1)),
                 (lerp(t[0][0], t[2][0], u1), lerp(t[0][1], t[2][1], u1) + h * .09 * math.sin(math.pi * u1)), (lerp(t[0][0], t[2][0], u0), lerp(t[0][1], t[2][1], u0) + h * .09 * math.sin(math.pi * u0))]
            fill(g, L(q), [shade(soc, .2), shade(soc, -.2)], a=.9)
    for i in range(m * 2):
        u = (i + .5) / (m * 2)
        a, d = lerp(t[0][0], t[2][0], u), lerp(t[0][1], t[2][1], u) + h * .09 * math.sin(math.pi * u)
        E(g, a, d, w / (m * 4) + 3, h * .045, shade(soc if soc and i % 4 < 2 else vai, -.12))


def ngon_canh(g, x, y, h, key, spread=30, levels=6, lean=0.):
    """Tọa độ các đầu cành của bare_tree cùng tham số (đi lại đúng chuỗi ngẫu nhiên) để đặt hoa, nụ đúng cành."""
    rnd, ra = g.rng(key), []

    def di(px, py, ang, ln, lv):
        rnd.uniform(-9, 9)
        ex, ey = px + ln * math.sin(math.radians(ang)), py - ln * math.cos(math.radians(ang))
        if not lv:
            ra.append((ex, ey))
            return
        for q in range(2 if lv < levels - 1 or rnd.random() < .5 else 3):
            k = -1 if q == 0 else 1 if q == 1 else rnd.uniform(-.4, .4)
            di(ex, ey, ang + k * spread * rnd.uniform(.55, 1.15), ln * rnd.uniform(.62, .82), lv - 1)
    di(x, y, lean, h * .34, levels)
    return ra


def hoi_bac(g, x, y, w, h, c, key='hồi bậc', bac=5, tang=2, sang=None, vien='#efe6d0'):
    """Nhà phố Flanders: hồi bậc thang quay ra đường, cửa sổ chữ thập, tầng trệt là cửa hàng có mái hiên vải."""
    hh = w * .62
    q = [(x, y), (x, y - h)]
    for i in range(bac):
        a = w * .5 * i / bac
        q += [(x + a, y - h - hh * (i + 1) / bac), (x + a + w * .5 / bac, y - h - hh * (i + 1) / bac)]
    q += [(2 * x + w - a, b) for a, b in q[::-1]]
    p = L(q)
    fill(g, p, [shade(c, .10), shade(c, -.12)])
    bricks(g, x, x + w, y - h - hh, y, c, max(14, w * .10), max(6, w * .045), key, -.18, path=p)
    for a, b in zip(q[1:-1:2], q[2:-1:2]):
        if abs(a[1] - b[1]) < 1:
            g.line([(a[0] - 3, a[1]), (b[0] + 3, b[1])], max(3, w * .03), vien)
    o = w * .15
    for t in range(tang):
        for k in range(3):
            cua_so(g, x + w * (.14 + k * .29), y - h + 8 + t * (h * .62) / tang, o, h * .40 / tang, vien, o=(2, 2), sang=sang)
    cua_so(g, x + w * .5 - o * .5, y - h - hh * .52, o, hh * .26, vien, o=(2, 2), sang=sang)
    B(g, x + w * .08, y - h * .30, w * .84, h * .30, '#4a5a64', k=.2)
    B(g, x + w * .60, y - h * .28, w * .24, h * .28, shade(c, -.4), k=.2)
