"""Phục trang bám thân cho nhóm nhân vật mở rộng: váy, áo dài, áo choàng, tạp dề, quần phủ theo cả đùi lẫn cẳng chân.

Khác P.skirt: tà đi theo hông → gối → cổ chân của cả hai chân, nên ngồi thì vải nằm trên đùi rồi rủ khỏi gối, không vỡ, không để hở chân.
Mọi độ dài theo chiều cao H của người.
"""
import math

import skia

from ...core.draw import INK, clamp, lerp, shade, smooth_path


def khung(S, x, y):
    """Hệ con theo H: q(tới trước, xuống dưới)."""
    return lambda px, py: (x + S.f * px * S.h, y + py * S.h)


def quay(S):
    """Co bề ngang theo góc quay thân."""
    return .74 + .26 * (1 - abs(S.p['yaw']))


def sau(S):
    return -1 if S.p['yaw'] >= 0 else 1


def tren_tay(S, side, t):
    a, b, c = S.pts['sh_' + side], S.pts['el_' + side], S.pts['ha_' + side]
    p, q, k = (a, b, t) if t <= 1 else (b, c, t - 1)
    return lerp(p[0], q[0], k), lerp(p[1], q[1], k)


# ---------------------------------------------------------------- lõi hình của tà
def _bao(pts):
    """Bao lồi."""
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in pts))
    if len(pts) < 3:
        return pts
    def nua(seq):
        out = []
        for p in seq:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return nua(pts) + nua(pts[::-1])


def _chan(S, side):
    """d (px dọc chân, từ hông) -> (điểm trên trục chân, véc-tơ ra mặt trước)."""
    h, k, a = S.pts['hip_' + side], S.pts['kn_' + side], S.pts['an_' + side]
    l1, l2 = math.dist(h, k) or 1., math.dist(k, a) or 1.
    u1, u2 = ((k[0] - h[0]) / l1, (k[1] - h[1]) / l1), ((a[0] - k[0]) / l2, (a[1] - k[1]) / l2)

    def at(d):
        if d <= l1:
            p = h[0] + u1[0] * d, h[1] + u1[1] * d
        else:
            p = k[0] + u2[0] * (d - l1), k[1] + u2[1] * (d - l1)
        w = clamp((d - l1) / (.10 * S.h) + .5)
        x, y = lerp(u1[0], u2[0], w), lerp(u1[1], u2[1], w)
        n = math.hypot(x, y) or 1.
        return p, (y / n * S.f, -x / n * S.f)
    return at, l1, l1 + l2


class Ta:
    """Hình của tà: path tổng, B(d) mép sau, F(d) mép trước, d theo px từ hông."""

    def __init__(self, S, muc, dai, hong, loe, loe_t=None, dun=1., gio=0.):
        k = quay(S)
        self.S, belly = S, S.b['belly']
        loe_t = loe if loe_t is None else loe_t
        (n, l1, ln), (f, m1, lf) = _chan(S, 'n'), _chan(S, 'f')
        L = min(dai * S.h, max(ln, lf) + .010 * S.h)
        gap = clamp((S.pts['kn_n'][1] - S.pts['pelvis'][1]) / (.23 * S.h) * .5 + (S.pts['kn_f'][1] - S.pts['pelvis'][1]) / (.23 * S.h) * .5)       # 1 đứng, 0 ngồi
        self.dung = gap
        lac = (math.sin(S_t(S) * 1.6 + S.x * .013) * .004 + gio) * S.h * S.f

        def be(d, side):
            q = clamp(d / max(1., L))
            w = lerp(hong, loe if side < 0 else loe_t, q ** dun) * k
            thap = clamp((l1 - d) / (.05 * S.h))                      # đoạn đùi lúc ngồi: vải ép theo đùi
            return lerp(min(w, .046), w, max(gap, 1 - thap)) * S.h

        def cat(at, d):
            p, m = at(d)
            wb, wf = be(d, -1), be(d, 1)
            w = lac * clamp(d / max(1., L)) ** 2
            tran = S.y - S.h * .006
            return ((p[0] - m[0] * wb + w, min(p[1] - m[1] * wb, tran)), (p[0] + m[0] * wf + w, min(p[1] + m[1] * wf, tran)))
        self.cat = [lambda d: cat(n, d), lambda d: cat(f, d)]
        self.L = L
        steps = max(6, int(L / S.h / .035))
        path = None
        than = [(S.trunk(u, -b * k), S.trunk(u, t * k + belly * clamp(1.25 - abs(u - .3) * 1.3))) for u, b, t in muc]
        lat = [[*p] for p in than]
        lat.append([S.trunk(-.03, -hong * k), S.trunk(-.03, hong * k + belly * .55), *cat(n, .012 * S.h), *cat(f, .012 * S.h)])
        for i in range(1, steps + 1):
            d = L * i / steps
            lat.append([*cat(n, d), *cat(f, d)])
        for a, b in zip(lat, lat[1:]):
            q = skia.Path()
            q.addPoly([skia.Point(*p) for p in _bao(a + b)], True)
            path = q if path is None else skia.Op(path, q, skia.PathOp.kUnion_PathOp)
        self.path = path
        self.than = than

    def tai(self, d, q):
        """Điểm trên tà ở độ dài d (px), q: 0 mép sau → 1 mép trước."""
        S = self.S
        (b1, f1), (b2, f2) = self.cat[0](d), self.cat[1](d)
        b, f = min(b1, b2, key=lambda p: p[0] * S.f), max(f1, f2, key=lambda p: p[0] * S.f - p[1] * (1 - self.dung))
        return lerp(b[0], f[0], q), lerp(b[1], f[1], q)

    def doc(self, q, d0=0., d1=1., n=5):
        return [self.tai(self.L * lerp(d0, d1, i / n), q) for i in range(n + 1)]


def S_t(S):
    return S.p.get('_t', 0.)


def _net(g, S, ta, c, nep, vien, vat, vien_w=.016):
    if g.detail > .3:
        for i in range(nep):
            q = (i + 1) / (nep + 1)
            g.curve(ta.doc(q, .10 if i % 2 else .30, .97), g.width * .55, shade(c, -.38))
        if vat:
            g.curve([S.trunk(.12, -.022), *ta.doc(.32, .0, .99)] if S.f > 0 else [S.trunk(.12, .030), *ta.doc(.70, .0, .99)], g.width * .8, shade(c, -.55))      # mép vạt ngoài luôn nằm bên phải người mặc
    if vien:
        g.c.save()
        g.c.clipPath(ta.path, skia.ClipOp.kIntersect, True)
        for a in (0, 1):
            b, f = ta.cat[a](ta.L)
            g.line([b, f], S.h * vien_w * 2.2, vien, cap='butt')
        g.line([ta.tai(ta.L, 0.), ta.tai(ta.L, 1.)], S.h * vien_w * 2.2, vien, cap='butt')
        g.c.restore()


def vay(g, S, c='#5a5f6b', dai=.40, u=.10, eo=.050, hong=.058, loe=.080, loe_t=None, nep=3, vien=None, vat=False, dun=1., gio=0.):
    """Váy hoặc tà áo từ eo xuống. dai: độ dài từ hông dọc theo chân (0.46 là tới mắt cá). vat: đường vạt áo đè nhau."""
    S.p.setdefault('_t', g.t)
    ta = Ta(S, [(u, eo, eo)], dai, hong, loe, loe_t, dun, gio)
    g.path(ta.path, c)
    _net(g, S, ta, c, nep, vien, vat)


def ao_suong(g, S, c='#5a5f6b', vai=.056, nguc=.058, eo=.056, hong=.060, dai=.22, loe=.070, loe_t=None, nep=2, vien=None, vat=False, dun=1.):
    """Áo một mảnh từ vai xuống gấu, không thắt eo: áo tơi, áo choàng tu sĩ, áo khoác dài, áo thụng."""
    S.p.setdefault('_t', g.t)
    ta = Ta(S, [(.985, .032, .036), (.90, vai, vai), (.70, nguc, nguc), (.45, eo, eo), (.18, (eo + hong) / 2, (eo + hong) / 2)], dai, hong, loe, loe_t, dun)
    g.path(ta.path, c)
    _net(g, S, ta, c, nep, vien, vat)


def tap_de(g, S, c='#cdbf9f', dai=.24, yem=True, q0=.34, q1=1.02, u=.12, tui=None, vien=None, dun=1., hong=.056, loe=.062):
    """Tạp dề phủ mặt trước tà: ngồi thì nằm trên đùi. dai theo dọc chân."""
    S.p.setdefault('_t', g.t)
    ta, k, b = Ta(S, [(u, .050, .050)], dai, hong, loe, None, dun), quay(S), S.b['belly']
    if yem:
        g.poly([S.trunk(.74, -.016 * k), S.trunk(.76, .040 * k + b * .5), S.trunk(.42, .046 * k + b * 1.02), S.trunk(u, .050 * k + b), S.trunk(u, -.020 * k)], c, width=g.width * .8)
        for v0, v1 in ((-.012, -.020), (.036, .026)):
            g.line([S.trunk(.75, v0 * k + (b * .5 if v0 > 0 else 0)), S.trunk(.99, v1)], S.h * .010, shade(c, -.12))
    a, z = ta.doc(q0, .0, 1., 6), ta.doc(q1, .0, 1., 6)
    top = [S.trunk(u + .03, -.022 * k), S.trunk(u + .03, .052 * k + b)]
    m = ta.tai(ta.L, (q0 + q1) / 2)
    g.path(smooth_path([top[0], *a[1:-1], a[-1], (m[0], m[1] + S.h * .008 * ta.dung), z[-1], *z[1:-1][::-1], top[1]], True), c)
    if vien:
        g.curve([a[-1], (m[0], m[1] + S.h * .008 * ta.dung), z[-1]], S.h * .012, vien)
    if g.detail > .35:
        g.curve(ta.doc((q0 + q1) / 2, .25, .9), g.width * .5, shade(c, -.32))
    if tui:
        p = [ta.tai(ta.L * d, q) for d, q in ((.22, .50), (.22, .92), (.60, .92), (.60, .50))]
        g.poly(p, tui, width=g.width * .7)


def vat_truoc(g, S, c='#7d3b2f', dai=.20, q0=.62, q1=.86, u=.10, vien=None):
    """Dải vải hẹp buông phía trước: đuôi khố, dải lưng, tấm che."""
    S.p.setdefault('_t', g.t)
    ta = Ta(S, [(u, .050, .050)], dai, .056, .060)
    a, z = ta.doc(q0, .0, 1., 4), ta.doc(q1, .0, 1., 4)
    top = S.trunk(u, lerp(-.05, .05, q0)), S.trunk(u, lerp(-.05, .05, q1) + S.b['belly'] * .8)
    g.poly([top[0], *a, *z[::-1], top[1]], c, width=g.width * .8)
    if vien:
        g.line([a[-1], z[-1]], S.h * .014, vien)


def choang(g, S, c='#5b4636', dai=.34, truoc=.030, lung=.082, loe=.115, vien=None, mu=False, lop='sau'):
    """Áo choàng khoác vai. Đặt hai lần: lop='sau' ở lớp back (tấm lưng), lop='vai' ở lớp hat (vạt vai gần, tay ló ra dưới vạt)."""
    S.p.setdefault('_t', g.t)
    if lop == 'sau':
        ta = Ta(S, [(1.02, .050, .040), (.90, lung, .058), (.55, lung * 1.12, .060), (.20, lung * 1.16, .062)], dai, lung * 1.05, loe, .062)
        g.path(ta.path, c)
        if vien:
            _net(g, S, ta, c, 0, vien, False)
        return
    ta = Ta(S, [(.10, .05, .05)], dai, lung, loe, .05)
    rim = [S.trunk(1.03, truoc), S.trunk(.80, truoc * .55), S.trunk(.45, -.012), S.trunk(.12, -.026), *ta.doc(.26, .15, 1., 4)]
    lung_ = [*ta.doc(-.02, .1, 1., 4)[::-1], S.trunk(.14, -lung * 1.12), S.trunk(.50, -lung * 1.08), S.trunk(.88, -lung * .92), S.trunk(1.03, -.044)]
    g.path(smooth_path(rim + lung_, True), c)
    if g.detail > .35:
        g.curve([S.trunk(.92, -.030), S.trunk(.45, -.052), S.trunk(.1, -.060), ta.tai(ta.L * .8, .10)], g.width * .55, shade(c, -.38))
    if vien:
        g.curve(rim, S.h * .010, vien)


def khan_vai(g, S, c='#7a5648', dai=.17, rong=.092, vien=None, tua=False, buoc=True):
    """Khăn choàng vai: phủ hai vai xuống khuỷu, buộc trước ngực. Lớp over để đè lên cánh tay trên."""
    k = quay(S)
    y = S.trunk(1 - dai / S.b['torso'], 0)
    pts = [S.trunk(1.06, -.040), S.trunk(.97, -rong * .90 * k), S.trunk(1 - dai / S.b['torso'] * .55, -rong * 1.14 * k), S.trunk(1 - dai / S.b['torso'], -rong * .86 * k),
           (y[0], y[1] + S.h * .012), S.trunk(1 - dai / S.b['torso'] * .92, rong * .80 * k), S.trunk(1 - dai / S.b['torso'] * .5, rong * 1.04 * k), S.trunk(.98, rong * .84 * k), S.trunk(1.05, .044)]
    p = smooth_path(pts, True)
    g.path(p, c)
    if vien:
        g.curve([pts[2], pts[3], pts[4], pts[5], pts[6]], S.h * .010, vien)
    if tua:
        for i in range(7):
            q = i / 6
            a = lerp(pts[3][0], pts[5][0], q), lerp(pts[3][1], pts[5][1], q) + S.h * .012 * math.sin(math.pi * q)
            g.line([a, (a[0], a[1] + S.h * .022)], g.width * 1.1, shade(c, -.2))
    if g.detail > .35:
        g.curve([S.trunk(1.03, .010), S.trunk(.80, .014), S.trunk(1 - dai / S.b['torso'] * .95, .026)], g.width * .7, shade(c, -.42))
        g.curve([S.trunk(.98, -.040), S.trunk(.82, -.056 * k), S.trunk(.70, -.062 * k)], g.width * .5, shade(c, -.35))
    if buoc:
        x = S.trunk(.80, .022)
        g.ellipse(*x, S.h * .017, S.h * .014, c, width=g.width * .8)


# ---------------------------------------------------------------- quần, chân
def quan(g, S, side='n', c='#5b5040', w0=1.5, w1=1.5, b=1.9, gau=None, xan=False, tum=False):
    """Ống quần đè lên chân. b: tới đâu theo 0 hông → 1 gối → 2 cổ chân. xan: gấu xắn; tum: túm gấu. Đặt ở far_leg/near_leg."""
    c = shade(c, -.18) if side == 'f' else c
    h, k, a = S.pts['hip_' + side], S.pts['kn_' + side], S.pts['an_' + side]
    e = (lerp(h[0], k[0], b), lerp(h[1], k[1], b)) if b <= 1 else (lerp(k[0], a[0], b - 1), lerp(k[1], a[1], b - 1))
    w = S.b['leg_w'] * S.h
    mid = k if b > 1.05 else (lerp(h[0], e[0], .5), lerp(h[1], e[1], .5))
    if b > 1.05:
        v1, v2 = (k[0] - h[0], k[1] - h[1]), (a[0] - k[0], a[1] - k[1])
        if v1[0] * v2[0] + v1[1] * v2[1] < -.3 * math.hypot(*v1) * math.hypot(*v2):
            g.limb([h, (lerp(h[0], k[0], .5), lerp(h[1], k[1], .5)), k], w * w0, w * (w0 + w1) / 2, c)
            g.limb([k, (lerp(k[0], e[0], .5), lerp(k[1], e[1], .5)), e], w * (w0 + w1) / 2, w * w1 * (.7 if tum else 1), c)
            return
    g.limb([h, (lerp(h[0], mid[0], .55), lerp(h[1], mid[1], .55)), mid, (lerp(mid[0], e[0], .5), lerp(mid[1], e[1], .5)), e], w * w0, w * w1 * (.72 if tum else 1), c)
    if xan or gau:
        o = k if b > 1.05 else h
        d = math.dist(o, e) or 1.
        ux, uy, r, L = (e[0] - o[0]) / d, (e[1] - o[1]) / d, w * w1 * .64, S.h * .026
        g.poly([(e[0] - ux * L - uy * r, e[1] - uy * L + ux * r), (e[0] - ux * L + uy * r, e[1] - uy * L - ux * r), (e[0] + ux * L * .25 + uy * r, e[1] + uy * L * .25 - ux * r), (e[0] + ux * L * .25 - uy * r, e[1] + uy * L * .25 + ux * r)], gau or shade(c, .14))


def ung(g, S, side='n', c='#4a3626', cao=.62, w=1.45, mieng=None):
    """Ủng cao: cổ ủng loe tới giữa cẳng. cao: 0 cổ chân → 1 gối."""
    c = shade(c, -.18) if side == 'f' else c
    k, a = S.pts['kn_' + side], S.pts['an_' + side]
    w = S.b['leg_w'] * S.h * w
    top = lerp(a[0], k[0], cao), lerp(a[1], k[1], cao)
    g.limb([top, (lerp(top[0], a[0], .5), lerp(top[1], a[1], .5)), (a[0], a[1] + S.h * .010)], w, w * .86, c)
    d = math.dist(top, a) or 1.
    nx, ny = -(a[1] - top[1]) / d, (a[0] - top[0]) / d
    g.line([(top[0] - nx * w * .54, top[1] - ny * w * .54), (top[0] + nx * w * .54, top[1] + ny * w * .54)], S.h * .014 + g.width, INK)
    g.line([(top[0] - nx * w * .54, top[1] - ny * w * .54), (top[0] + nx * w * .54, top[1] + ny * w * .54)], S.h * .014, mieng or shade(c, .18))


def quan_chan(g, S, side='n', c='#b7a582', n=4):
    """Bàn chân và mắt cá quấn giẻ."""
    c = shade(c, -.18) if side == 'f' else c
    a, t, k = S.pts['an_' + side], S.pts['to_' + side], S.pts['kn_' + side]
    w = S.h * .046
    up = lerp(a[0], k[0], .30), lerp(a[1], k[1], .30)
    g.limb([up, (lerp(up[0], a[0], .6), lerp(up[1], a[1], .6)), (a[0], a[1] + S.h * .004)], w * .86, w, c)
    e = lerp(a[0], t[0], .82), lerp(a[1], t[1], .82)
    g.limb([(a[0] - S.f * S.h * .012, a[1] + S.h * .004), (lerp(a[0], e[0], .5), lerp(a[1], e[1], .5)), e], w, w * .84, c)
    if g.detail > .3:
        for i in range(n):
            q = (i + .6) / n
            x, y = lerp(a[0], e[0], q), lerp(a[1], e[1], q)
            g.line([(x - S.f * S.h * .010, y - w * .46), (x + S.f * S.h * .006, y + w * .44)], g.width * .55, shade(c, -.42))
        for q in (.25, .62):
            x, y = lerp(up[0], a[0], q), lerp(up[1], a[1], q)
            g.line([(x - w * .44, y + S.h * .004), (x + w * .44, y - S.h * .006)], g.width * .55, shade(c, -.42))


def goi_tray(g, S, side='n', c='#c4664f'):
    """Vết trầy đầu gối: hai vệt hồng nhỏ, một miếng vải dán."""
    k = S.pts['kn_' + side]
    w = S.b['leg_w'] * S.h
    if g.detail > .2:
        g.ellipse(k[0] + S.f * w * .15, k[1], w * .36, w * .28, c, outline=False, shade_k=0)
        g.line([(k[0] - w * .1, k[1] + w * .5), (k[0] + S.f * w * .4, k[1] + w * .42)], g.width * .8, shade(c, -.2))


# ---------------------------------------------------------------- thân trần, tay
def than_tran(g, S, c='#c08a5c', nguc=.060, eo=.050, hong=.050, suon=False):
    """Thân trần của người lao động: đường ngực, rốn, vài nét sườn cho người gầy."""
    from ...core import parts as P
    P.torso(g, S, c, chest=nguc, waist=eo, hip=hong)
    if g.detail > .3:
        ink = shade(c, -.36)
        g.curve([S.trunk(.70, -.034), S.trunk(.66, -.012), S.trunk(.70, .006)], g.width * .7, ink)
        g.curve([S.trunk(.70, .010), S.trunk(.66, .030), S.trunk(.71, .048)], g.width * .7, ink)
        g.ellipse(*S.trunk(.20, .020 + S.b['belly'] * .7), S.h * .004, S.h * .006, ink, outline=False, shade_k=0)
        if suon:
            for u in (.54, .47, .40):
                g.curve([S.trunk(u, -.036), S.trunk(u - .03, -.018), S.trunk(u - .01, -.004)], g.width * .5, ink)


def tay_nhung(g, S, side='n', c='#3a4668', a=1.25, b=2.0, w=1.02):
    """Da tay nhuộm màu tới khuỷu (thợ nhuộm chàm, tay đỏ vì nước giặt). Vẽ cả bàn tay."""
    c = shade(c, -.16) if side == 'f' else c
    k = S.b['arm_w'] * S.h
    p, m, q = tren_tay(S, side, a), tren_tay(S, side, (a + b) / 2), tren_tay(S, side, b)
    g.limb([p, m, q], k * w * .80, k * w * .66, c)
    h = S.pts['ha_' + side]
    s = S.b['hand'] * S.h
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    g.ellipse(h[0] + math.cos(ang) * s * .45, h[1] + math.sin(ang) * s * .45, s * 1.12, s * .90, c, rot=math.degrees(ang))
    if g.detail > .5:
        for i in (-.3, .15):
            x, y = h[0] + math.cos(ang) * s * .9 - math.sin(ang) * s * i, h[1] + math.sin(ang) * s * .9 + math.cos(ang) * s * i
            g.line([(x, y), (x + math.cos(ang) * s * .55, y + math.sin(ang) * s * .55)], g.width * .55, shade(c, -.45))


def gang(g, S, side='n', c='#efeadd', co=1.72, w=1.0):
    """Găng tay vải: phủ bàn tay và cổ tay."""
    c = shade(c, -.14) if side == 'f' else c
    p, q = tren_tay(S, side, co), S.pts['ha_' + side]
    k, s = S.b['arm_w'] * S.h, S.b['hand'] * S.h * w
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    ca, sa = math.cos(ang), math.sin(ang)
    at = lambda x, y: (q[0] + ca * x - sa * y, q[1] + sa * x + ca * y)
    up = -S.f
    g.limb([at(s * .2, up * s * .3), at(s * .7, up * s * 1.0), at(s * 1.1, up * s * 1.15)], s * .56, s * .42, c)
    g.limb([p, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), q], k * 1.12, k * .92, c)
    g.path(smooth_path([at(-s * .5, -s * .62), at(s * .7, -s * .86), at(s * 1.75, -s * .62), at(s * 1.95, 0), at(s * 1.7, s * .62), at(s * .6, s * .84), at(-s * .5, s * .62)], True), c)
    if g.detail > .45:
        for y in (-.30, .06, .40):
            g.line([at(s * .95, s * y), at(s * 1.72, s * y * .9)], g.width * .55, shade(c, -.40))
    a, b = at(-math.dist(p, q), -k * .62), at(-math.dist(p, q), k * .62)
    g.line([a, b], g.width * 1.3, shade(c, -.35))


def tay_ghim(g, S, side='n', c='#7a7f86', dai=.6, ghim='#d9d3c2'):
    """Ống tay trống gập lên, ghim lại dưới vai. Đi đôi với an_tay ở lớp back."""
    c = shade(c, -.14) if side == 'f' else c
    a, e = S.pts['sh_' + side], S.pts['el_' + side]
    k = S.b['arm_w'] * S.h
    g.limb([a, (lerp(a[0], e[0], .5), lerp(a[1], e[1], .5)), e], k * 1.25, k * 1.30, c)
    m = lerp(a[0], e[0], .42), lerp(a[1], e[1], .42)
    g.limb([e, (lerp(e[0], m[0], .5) - S.f * k * .18, lerp(e[1], m[1], .5)), (m[0] - S.f * k * .15, m[1])], k * 1.10, k * .92, shade(c, .10))
    if g.detail > .3:
        g.line([(m[0] - k * .5, m[1] + k * .25), (m[0] + k * .5, m[1] + k * .05)], g.width * 1.6, INK)
        g.line([(m[0] - k * .5, m[1] + k * .25), (m[0] + k * .5, m[1] + k * .05)], g.width * .8, ghim)


def an_tay(g, S, side='n', con=.56):
    """Cánh tay cụt: rút xương về phần còn lại. Đặt ở lớp back, trước mọi lớp khác."""
    a = S.pts['sh_' + side]
    top = S.trunk(.5, 0), S.trunk(1., 0)
    dx, dy = (top[0][0] - top[1][0]), (top[0][1] - top[1][1])
    n = math.hypot(dx, dy) or 1.
    L = S.b['upper'] * S.h * con
    e = a[0] + dx / n * L - S.f * L * .10, a[1] + dy / n * L
    S.pts['el_' + side] = e
    S.pts['ha_' + side] = lerp(e[0], a[0], .30), lerp(e[1], a[1], .30)


def dat_tay(g, S, side='n', x=.10, y=.06, luon=False, form='hold'):
    """Đưa bàn tay tới chỗ (x tới trước, y lên trên) tính từ vai, để tay luôn nắm đúng đồ mang theo người. Đặt ở lớp back.

    Nhường cho tư thế nào đã tự ghim tay (kênh nw/fw), trừ khi luon=True."""
    from ...core import rig
    if S.p.get(side + 'w', 0.) > .5 and not luon:
        return
    a = S.pts['sh_' + side]
    sh = (a[0] - S.x) * S.f / S.h, (S.y - a[1]) / S.h
    t = sh[0] + x, sh[1] + y
    el, ha = rig._ik(sh, t, S.b['upper'], S.b['fore'], -1 if t[0] >= sh[0] else 1)
    S.pts['el_' + side], S.pts['ha_' + side] = S.w(*el), S.w(*ha)
    S.p['h' + side] = form
