"""Đồ mang theo người cho nhóm nhân vật mở rộng: gánh, gùi, bao, thước, vồ, mái chèo, túi, chìa khóa.

Vật dài có gốc ở lòng bàn tay hoặc trên vai; đứng thì chống hay vác, ngồi thì đặt ngang đùi hoặc hạ xuống đất cạnh người.
Mọi thứ nằm trong .35 H quanh thân để khung vẽ nhân vật của lõi (rig.bounds) không cắt cụt.
"""
import math

from ...core import parts as P
from ...core.draw import INK, clamp, lerp, shade, smooth_path
from .kit_ao import khung, quay, sau, tren_tay


def ngoi(S):
    """0 đứng → 1 hông đã hạ xuống ghế thấp hay mặt đất."""
    return clamp((.36 - (S.y - S.pts['pelvis'][1]) / S.h) / .10)


def day(g, S, pts, w, c, cong=False):
    (g.curve if cong else g.line)(pts, S.h * w + g.width * 1.3, INK)
    (g.curve if cong else g.line)(pts, S.h * w, c)


def tranh_dau(S, h, u, tren, le=1.16):
    """Xoay véc-tơ u (từ tay lên) ra trước cho tới khi đoạn dài `tren` (H) không cắt ngang mặt."""
    cx, cy = S.pts['head']
    r, a = S.r * le, math.atan2(u[1], u[0])
    for i in range(0, 26):
        b = a + S.f * math.radians(2.6 * i)
        ux, uy = math.cos(b), math.sin(b)
        k = clamp(((cx - h[0]) * ux + (cy - h[1]) * uy) / (tren * S.h), 0., 1.) * tren * S.h
        if math.hypot(h[0] + ux * k - cx, h[1] + uy * k - cy) > r:
            return ux, uy
    return u


# ---------------------------------------------------------------- vật chứa, vẽ theo hệ con q(tới trước, xuống dưới), miệng ở (0, 0)
def thung_tre(g, S, q, c='#b98f52', w=.16, h=.10, day_=None):
    """Thúng đan: miệng rộng đáy hẹp."""
    if day_:
        g.path(smooth_path([q(-w * .46, .01), q(-w * .34, -.030), q(0, -.046), q(w * .34, -.030), q(w * .46, .01)], True), day_, shade_k=.12)
    g.poly([q(-w * .5, 0), q(w * .5, 0), q(w * .40, h * .78), q(w * .24, h), q(-w * .24, h), q(-w * .40, h * .78)], c)
    if g.detail > .28:
        for k in (.33, .66):
            g.curve([q(-w * (.5 - .13 * k), h * k), q(0, h * k + .008), q(w * (.5 - .13 * k), h * k)], g.width * .55, shade(c, -.40))
        for i in (-2, -1, 0, 1, 2):
            g.line([q(w * .18 * i, .014), q(w * .11 * i, h * .95)], g.width * .45, shade(c, -.28))
    day(g, S, [q(-w * .52, 0), q(w * .52, 0)], .014, shade(c, .18))


def bo_the(g, S, q, c='#c9ab6e', w=.10, h=.14, n=5, day_c='#7d3b2f'):
    """Bó thẻ tre hoặc thư cuộn: đầu thẻ so le, buộc dây."""
    for i in range(n):
        x = lerp(-w * .42, w * .42, i / (n - 1))
        up = -.012 * ((i * 7) % 3)
        g.poly([q(x - w * .12, up), q(x + w * .12, up), q(x + w * .11, h), q(x - w * .11, h)], shade(c, -.07 * (i % 2)), width=g.width * .7)
    for k in (.30, .72):
        day(g, S, [q(-w * .52, h * k), q(w * .52, h * k)], .008, day_c)


def bao_vai(g, S, c='#b3a07a', w=.30, h=.13, x=-.03, y=.055, buoc=True):
    """Bao tải vắt ngang vai gần, hai đầu trễ xuống. Lớp collar."""
    p = S.trunk(1., 0)
    q = khung(S, p[0], p[1])
    g.path(smooth_path([q(x - w * .52, -y + .045), q(x - w * .40, -y - h * .55), q(x, -y - h * .78), q(x + w * .36, -y - h * .55), q(x + w * .46, -y + .02), q(x + w * .30, -y + .062), q(x, -y + .022), q(x - w * .34, -y + .075)], True), c)
    if g.detail > .3:
        g.curve([q(x - w * .34, -y - h * .30), q(x - w * .1, -y - h * .42), q(x + w * .2, -y - h * .34)], g.width * .55, shade(c, -.36))
        g.curve([q(x - w * .40, -y - h * .02), q(x - w * .2, -y - h * .12), q(x, -y - h * .10)], g.width * .55, shade(c, -.36))
    if buoc:
        e = q(x - w * .50, -y + .020)
        g.poly([e, q(x - w * .62, -y - .02), q(x - w * .64, -y + .05)], shade(c, .08), smooth=True, width=g.width * .8)


def bao_lung(g, S, c='#a8926a', w=.17, h=.24, top=1.04, day_c='#5b4630', phong=1.):
    """Bao hoặc tay nải lớn cõng sau lưng. Lớp back."""
    p = S.trunk(top, -.040)
    q = khung(S, *p)
    g.path(smooth_path([q(.02, .02), q(-w * .30, -.040), q(-w * .85, .01), q(-w * 1.08 * phong, h * .45), q(-w * .92 * phong, h * .92), q(-w * .30, h * 1.04), q(.02, h * .86)], True), c)
    if g.detail > .3:
        g.curve([q(-w * .15, h * .10), q(-w * .6, h * .30), q(-w * .85, h * .75)], g.width * .55, shade(c, -.36))
    g.poly([q(-w * .20, -.030), q(-w * .36, -.085), q(-w * .56, -.070), q(-w * .44, -.028)], shade(c, .10), smooth=True)
    day(g, S, [q(-w * .16, -.034), q(-w * .50, -.036)], .012, day_c)


def quai_vai(g, S, c='#5b4630', w=.015):
    """Hai quai gùi vòng trước vai."""
    for v, u in ((-.030, .94), (.036, .95)):
        pts = [S.trunk(1.01, v), S.trunk(.78, v * 1.25), S.trunk(.46, v * .9 - .030)]
        g.curve(pts, S.h * w + g.width, INK, cap='butt')
        g.curve(pts, S.h * w, c, cap='butt')


def gui(g, S, c='#a97f45', w=.17, h=.25, top=.98, chat='#8a7a5a', cao=.05, xa=.018):
    """Gùi đan sau lưng, miệng loe, chất hàng cao quá miệng. Lớp back."""
    p = S.trunk(top, -.048 - xa)
    with g.at(*p, rot=(5 + .5 * (S.p['lean'] + S.p['bend'] + S.b['hunch'])) * S.f):
        q = khung(S, 0, 0)
        if chat:
            g.path(smooth_path([q(.004, .02), q(-w * .2, -cao * .8), q(-w * .6, -cao * 1.15), q(-w * 1.0, -cao * .6), q(-w * 1.12, .02)], True), chat)
        g.poly([q(.010, 0), q(-w * 1.18, 0), q(-w * 1.02, h * .8), q(-w * .86, h), q(-w * .16, h), q(.0, h * .8)], c)
        if g.detail > .28:
            for k in (.25, .5, .75):
                g.curve([q(.006 - .01 * k, h * k), q(-w * .58, h * k + .008), q(-w * (1.18 - .16 * k), h * k)], g.width * .55, shade(c, -.40))
            for i in range(5):
                x = -w * (.12 + .22 * i)
                g.line([q(x, .012), q(x * .90 - .008, h * .96)], g.width * .45, shade(c, -.28))
        day(g, S, [q(.014, 0), q(-w * 1.20, 0)], .016, shade(c, .18))


def don_ganh(g, S, truoc=None, cuoi=None, c='#9a7442', nua=.262, day_=.27, lop='sau', vai='n', c1='#b98f52', c2='#b98f52', day_c='#6d5a3a', w=.016, dun=1.):
    """Đòn gánh trên vai, hai đầu treo hàng. truoc/cuoi: hàm vẽ (g, S, q) tại miệng vật treo.

    Gọi hai lần: lop='sau' ở lớp back (dây và hàng), lop='don' ở lớp collar (đòn đè lên vai, cằm nằm trước đòn). Ngồi nghỉ: hàng đặt đất, đòn gác ngang miệng."""
    k = ngoi(S)
    sh = S.pts['sh_' + vai]
    nhun = dun * .010 * math.sin(g.t * 3.1)
    y = lerp(sh[1] - S.h * .034, S.y - S.h * .155, k)
    x = lerp(sh[0], S.pts['pelvis'][0], k)
    ends = [(x + S.f * d * nua * S.h, y + S.h * (.020 + nhun * (1 - k))) for d in (1, -1)]
    if lop == 'sau':
        for (ex, ey), fn, col in zip(ends, (truoc, cuoi), (c1, c2)):
            if not fn:
                continue
            my = min(ey + day_ * S.h * (1 - k) + S.h * .010, S.y - S.h * .115)
            lech = S.f * S.h * .010 * math.sin(g.t * 2.3 + ex * .01) * (1 - k)
            q = khung(S, ex + lech, my)
            for d in (-.050, .050):
                g.line([(ex, ey), q(d, 0)], g.width * 1.5, day_c)
            fn(g, S, q)
        if k > .5:
            day(g, S, [ends[0], ends[1]], w, c)
    elif k <= .5:
        g.curve([ends[0], (x, y - S.h * .006), ends[1]], S.h * w + g.width * 1.3, INK)
        g.curve([ends[0], (x, y - S.h * .006), ends[1]], S.h * w, c)


# ---------------------------------------------------------------- vật dài cầm tay
def gay(g, S, side='n', c='#8a6a42', tren=.34, w=.016, dau=None, duoi=None, nghieng=.05, ngang=False):
    """Vật dài chống đất theo bàn tay: sào, gậy, thước, vồ dài, cây lau. tren: phần trên bàn tay. dau/duoi: hàm (g, S, điểm, véc-tơ dọc) vẽ hai đầu.

    ngang=True: ngồi xuống thì đặt ngang đùi."""
    k = ngoi(S) if ngang else 0.
    h = S.pts['ha_' + side]
    chan = h[0] + S.f * nghieng * S.h, S.y - S.h * .004
    d = math.dist(chan, h) or 1.
    ux, uy = (h[0] - chan[0]) / d, (h[1] - chan[1]) / d
    if k < .5:
        ux, uy = tranh_dau(S, h, (ux, uy), tren + .05)
        L = min((S.y - S.h * .004 - h[1]) / max(.35, -uy), .30 * S.h / max(.05, abs(ux)))
        chan = h[0] - ux * L, h[1] - uy * L
        d = math.dist(chan, h) or 1.
        tren = max(.05, min(tren, (h[1] - S.pts['head'][1] + S.h * .31) / max(.3, -uy) / S.h))
    dinh = h[0] + ux * tren * S.h, h[1] + uy * tren * S.h
    if k > 0:
        kx, ky = (S.pts['kn_n'][0] + S.pts['kn_f'][0]) / 2, min(S.pts['kn_n'][1], S.pts['kn_f'][1]) - S.h * .040
        L = (tren + d / S.h) * .5 * S.h
        m = lerp(S.pts['pelvis'][0], kx, .55)
        a, b = (m + S.f * min(L, .34 * S.h), ky - S.h * .012), (m - S.f * min(L, .30 * S.h), ky + S.h * .014)
        chan, dinh = (lerp(chan[0], a[0], k), lerp(chan[1], a[1], k)), (lerp(dinh[0], b[0], k), lerp(dinh[1], b[1], k))
        d2 = math.dist(chan, dinh) or 1.
        ux, uy = (dinh[0] - chan[0]) / d2, (dinh[1] - chan[1]) / d2
    day(g, S, [chan, dinh], w, c)
    if dau:
        dau(g, S, dinh, (ux, uy))
    if duoi:
        duoi(g, S, chan, (-ux, -uy))
    return chan, dinh


def dau_vo(c='#7a5430', dai=.12, w=.052):
    """Đầu vồ gỗ ngang cán."""
    def ve(g, S, p, u):
        n = -u[1], u[0]
        a, b = (p[0] - n[0] * dai * .5 * S.h, p[1] - n[1] * dai * .5 * S.h), (p[0] + n[0] * dai * .5 * S.h, p[1] + n[1] * dai * .5 * S.h)
        g.limb([a, p, b], w * S.h, w * S.h, c)
        if g.detail > .3:
            for q in (.2, .8):
                x, y = lerp(a[0], b[0], q), lerp(a[1], b[1], q)
                g.line([(x - u[0] * w * .5 * S.h, y - u[1] * w * .5 * S.h), (x + u[0] * w * .5 * S.h, y + u[1] * w * .5 * S.h)], g.width * .7, shade(c, -.4))
    return ve


def vo_go(g, S, side='n', c='#a57b48', dai=.30, goc=-58, dau='#7a5430', w=.013, to=1.):
    """Vồ gỗ gõ chuông cầm tay, đầu vồ hướng lên trước."""
    h, e = S.pts['ha_' + side], S.pts['el_' + side]
    a = math.radians(goc) if S.f > 0 else math.pi - math.radians(goc)
    u = tranh_dau(S, h, (math.cos(a), math.sin(a)), dai * .8 + .04)
    p, q = (h[0] - u[0] * dai * .20 * S.h, h[1] - u[1] * dai * .20 * S.h), (h[0] + u[0] * dai * .80 * S.h, h[1] + u[1] * dai * .80 * S.h)
    day(g, S, [p, q], w, c)
    dau_vo(dau, .085 * to, .040 * to)(g, S, q, u)


def thuoc(g, S, side='n', c='#d6b478', dai=.52, goc=-74, w=.022, vach=9):
    """Thước dài có khía, cầm dựng trước người."""
    h = S.pts['ha_' + side]
    a = math.radians(goc) if S.f > 0 else math.pi - math.radians(goc)
    u = tranh_dau(S, h, (math.cos(a), math.sin(a)), dai * .62)
    xuong = min(.42 * dai, max(.05, (S.y - h[1]) / S.h - .02))
    p, q = (h[0] - u[0] * xuong * S.h, h[1] - u[1] * xuong * S.h), (h[0] + u[0] * (dai - xuong) * S.h, h[1] + u[1] * (dai - xuong) * S.h)
    day(g, S, [p, q], w, c)
    if g.detail > .25:
        n = -u[1] * w * .5 * S.h, u[0] * w * .5 * S.h
        for i in range(1, vach):
            k = i / vach
            x, y = lerp(p[0], q[0], k), lerp(p[1], q[1], k)
            L = 1. if i % 3 == 0 else .2
            g.line([(x - n[0], y - n[1]), (x + n[0] * L, y + n[1] * L)], g.width * .7, shade(c, -.55))


def cheo(g, S, side='n', c='#a9743f', la='#8a5a30', tren=.40):
    """Mái chèo: đứng thì chống, bản chèo hướng lên; ngồi thì đặt ngang đùi."""
    def ban(g, S, p, u):
        n = -u[1], u[0]
        at = lambda a, b: (p[0] + u[0] * a * S.h + n[0] * b * S.h, p[1] + u[1] * a * S.h + n[1] * b * S.h)
        g.path(smooth_path([at(-.09, -.008), at(-.02, -.034), at(.07, -.036), at(.14, 0), at(.07, .036), at(-.02, .034), at(-.09, .008)], True), la)
        g.line([at(-.05, 0), at(.10, 0)], g.width * .7, shade(la, -.4))
    gay(g, S, side, c, tren=tren, w=.015, dau=ban, ngang=True)


def lau(g, S, side='n', c='#a88a5e', gie='#cfcabb', tren=.40, dau_tren=True):
    """Cây lau cao hơn người: búi giẻ ở đầu trên khi vác đứng, hoặc dưới sàn."""
    def bui(g, S, p, u):
        r = g.rng('lau')
        g.limb([(p[0] - S.h * .05, p[1]), p, (p[0] + S.h * .05, p[1])], S.h * .020, S.h * .020, '#6d6a60')
        for i in range(7):
            x = p[0] + S.h * lerp(-.048, .048, i / 6)
            L = S.h * (.085 + .02 * r.random())
            g.limb([(x, p[1]), (x + S.h * .006 * math.sin(g.t * 2 + i), p[1] + L * .5), (x + S.h * lerp(-.02, .02, i / 6), p[1] + L)], S.h * .018, S.h * .014, shade(gie, -.06 * (i % 2)))
    gay(g, S, side, c, tren=tren, w=.015, dau=bui if dau_tren else None, duoi=None if dau_tren else bui)


# ---------------------------------------------------------------- vật treo ở tay
def treo(S, side):
    h = S.pts['ha_' + side]
    return khung(S, h[0], h[1] + S.b['hand'] * S.h * .5)


def tren_san(S, side, h):
    """Đáy vật treo không lún xuống sàn: trả độ nâng theo H."""
    y = (S.y - S.pts['ha_' + side][1]) / S.h
    return max(0., h - y)


def xo(g, S, side='n', c='#8a6a42', w=.10, h=.10, quai=.075, chat=None, dai='#4a4038'):
    """Xô gỗ hoặc xô tôn xách tay."""
    len_ = tren_san(S, side, h + quai + .02)
    q0 = treo(S, side)
    q = lambda x, y: q0(x, y - len_)
    g.curve([q(-w * .46, quai), q0(0, 0), q(w * .46, quai)], g.width * 1.5, dai)
    if chat:
        g.path(smooth_path([q(-w * .45, quai + .01), q(0, quai - .022), q(w * .45, quai + .01)], True), chat, shade_k=.1)
    g.poly([q(-w * .5, quai), q(w * .5, quai), q(w * .40, quai + h), q(-w * .40, quai + h)], c)
    if g.detail > .28:
        for k in (.25, .75):
            g.line([q(-w * (.5 - .1 * k), quai + h * k), q(w * (.5 - .1 * k), quai + h * k)], S.h * .009, dai)


def cap(g, S, side='n', c='#5a3a28', w=.15, h=.095, khoa='#c9a24a', day_=None, quai=.018, bung=False):
    """Cặp, vali xách tay. day_: dây buộc chằng quanh. bung: túi miệng phồng kiểu cặp thầy thuốc."""
    len_ = tren_san(S, side, h + quai + .012)
    q0 = treo(S, side)
    q = lambda x, y: q0(x, y - len_)
    g.curve([q(-w * .18, quai + .004), q0(-w * .10, .0), q0(w * .10, .0), q(w * .18, quai + .004)], S.h * .011 + g.width, INK)
    g.curve([q(-w * .18, quai + .004), q0(-w * .10, .0), q0(w * .10, .0), q(w * .18, quai + .004)], S.h * .011, shade(c, -.2))
    if bung:
        g.path(smooth_path([q(-w * .30, quai), q(w * .30, quai), q(w * .52, quai + h * .55), q(w * .50, quai + h), q(-w * .50, quai + h), q(-w * .52, quai + h * .55)], True), c)
        g.line([q(-w * .32, quai + .006), q(w * .32, quai + .006)], S.h * .013, khoa)
    else:
        g.poly([q(-w * .5, quai), q(w * .5, quai), q(w * .5, quai + h), q(-w * .5, quai + h)], c)
        if g.detail > .28 and khoa:
            g.line([q(-w * .5, quai + h * .30), q(w * .5, quai + h * .30)], g.width * .8, shade(c, -.45))
            for x in (-.28, .28):
                g.ellipse(*q(w * x, quai + h * .30), S.h * .008, S.h * .007, khoa, width=g.width * .6, shade_k=0)
    if day_:
        for x in (-.22, .22):
            day(g, S, [q(w * x, quai - .002), q(w * x, quai + h + .002)], .007, day_)
        day(g, S, [q(-w * .52, quai + h * .55), q(w * .52, quai + h * .55)], .007, day_)
        g.ellipse(*q(w * .22, quai + h * .55), S.h * .013, S.h * .011, day_, width=g.width * .6)


def o_nach(g, S, side='n', c='#22212a', can='#7a4f2c'):
    """Ô đen cụp kẹp nách: cán cong chĩa ra trước, mũi ô chĩa sau xuống. Lớp hat để tay gần đè lên."""
    a, e = S.pts['sh_' + side], S.pts['el_' + side]
    m = S.trunk(.58, -.010)
    r = math.radians(20 - .55 * S.p['bend'])
    u = -S.f * math.cos(r), math.sin(r)
    at = lambda d, w=0.: (m[0] + u[0] * d * S.h - u[1] * w * S.h, m[1] + u[1] * d * S.h + u[0] * w * S.h)
    day(g, S, [at(-.185), at(-.10)], .014, can)
    p = at(-.185)
    day(g, S, [p, (p[0] + S.f * S.h * .022, p[1] - S.h * .012), (p[0] + S.f * S.h * .030, p[1] + S.h * .018), (p[0] + S.f * S.h * .014, p[1] + S.h * .030)], .014, can, True)
    g.path(smooth_path([at(-.12, -.010), at(.02, -.030), at(.18, -.030), at(.275, -.006), at(.275, .006), at(.18, .028), at(.02, .028), at(-.12, .010)], True), c)
    day(g, S, [at(.26), at(.305)], .010, '#9aa0a4')
    if g.detail > .3:
        for w in (-.010, .010):
            g.line([at(-.08, w * .6), at(.24, w)], g.width * .55, shade(c, .4))
        g.line([at(.10, -.030), at(.10, .030)], S.h * .010, shade(c, .22))


# ---------------------------------------------------------------- đồ ôm, đeo trước ngực
def ban_deo(g, S, c='#a87e4a', day_c='#5b4630', giay='#e8dcb8', w=.17, but=True):
    """Bàn gỗ nhỏ đeo trước ngực: hai dây vòng cổ, mặt bàn chìa ra trước để viết. Lớp hat."""
    a = S.trunk(.36, .040 + S.b['belly'])
    q = khung(S, *a)
    for v, x in ((-.030, .02), (.036, w * .92)):
        g.line([S.trunk(1.02, v), q(x, -.002)], S.h * .011 + g.width, INK)
        g.line([S.trunk(1.02, v), q(x, -.002)], S.h * .011, day_c)
    g.poly([q(-.012, .010), q(w, -.018), q(w + .006, .004), q(-.006, .034)], c)
    if giay:
        g.poly([q(.030, -.004), q(w * .78, -.022), q(w * .82, -.014), q(.036, .008)], giay, width=g.width * .7)
        if g.detail > .4:
            for k in (.25, .5, .75):
                g.line([q(lerp(.034, w * .78, k), lerp(-.003, -.020, k)), q(lerp(.038, w * .81, k), lerp(.005, -.013, k))], g.width * .5, '#5b5048')
    if but:
        g.ellipse(*q(w * .90, -.022), S.h * .012, S.h * .009, '#2a2426', width=g.width * .7)


def om_bo(g, S, ve, u=.46, v=.075, xoay=-18):
    """Ôm một vật trước ngực: ve(g, S, q). Lớp hat, tay gần đè lên."""
    p = S.trunk(u, v + S.b['belly'] * .8)
    with g.at(*p, rot=xoay * S.f):
        ve(g, S, khung(S, 0, 0))


def the_hong(g, S, c='#c9ab6e', day_c='#7d3b2f', u=.04, v=-.036, n=4, h=.115, tui=None, dao=True):
    """Chùm thẻ tre treo hông, kèm dao khắc và túi mực."""
    p = S.trunk(u, v)
    q0 = khung(S, *p)
    g.line([q0(0, -.012), q0(0, .02)], g.width * 1.6, day_c)
    for i in range(n):
        x = (i - (n - 1) / 2) * .018
        g.poly([q0(x - .010, .012), q0(x + .010, .012), q0(x * 1.35 + .011, h - .012 * (i % 2)), q0(x * 1.35 - .011, h - .012 * (i % 2))], shade(c, -.07 * (i % 2)), width=g.width * .7)
        if g.detail > .4:
            g.line([q0(x * 1.15 - .005, h * .45), q0(x * 1.15 + .005, h * .45)], g.width * .6, shade(c, -.55))
    if tui:
        r = khung(S, *S.trunk(u, .046 + S.b['belly'] * .6))
        g.line([r(0, -.01), r(0, .02)], g.width * 1.2, day_c)
        g.path(smooth_path([r(-.014, .014), r(.014, .014), r(.030, .050), r(.020, .074), r(-.020, .074), r(-.030, .050)], True), tui)
        g.line([r(-.014, .022), r(.014, .022)], S.h * .008, day_c)
    if dao:
        r = khung(S, *S.trunk(u, .012))
        g.limb([r(0, 0), r(.002, .020), r(.004, .040)], S.h * .014, S.h * .012, '#5a3b26')
        g.limb([r(.004, .040), r(.006, .060), r(.010, .082)], S.h * .018, S.h * .013, '#4a4038')


def kim_chi(g, S, side='f', vai='#cbb48c', chi='#a4483a'):
    """Tay cầm kim, chỉ nối xuống mảnh vải ở tay kia. Lớp hat."""
    a, b = S.pts['ha_' + side], S.pts['ha_' + ('n' if side == 'f' else 'f')]
    p = a[0] + S.f * S.h * .022, a[1] - S.h * .012
    k = khung(S, *b)
    g.path(smooth_path([k(-.012, -.026), k(.050, -.034), k(.068, .020), k(.050, .078), k(.006, .070), k(-.022, .024)], True), vai)
    if g.detail > .35:
        for i in range(4):
            g.line([k(.004 + .013 * i, -.012 + .018 * i), k(.012 + .013 * i, -.004 + .018 * i)], g.width * .8, chi)
    m = (p[0] + k(.03, 0)[0]) / 2, max(p[1], k(.03, 0)[1]) + S.h * .030
    g.curve([p, m, k(.030, .010)], g.width * .9, chi)
    g.line([(p[0] - S.f * S.h * .010, p[1] + S.h * .012), (p[0] + S.f * S.h * .022, p[1] - S.h * .030)], g.width * 1.2, '#e9e6dc')


def trang_hat(g, S, c='#6b3f24', n=15, r=.0085, dai=.42):
    """Tràng hạt gỗ đeo cổ."""
    pts = [(1.03, -.036), (.86, -.030), (1 - dai, .010), (.70, .040), (.88, .046), (1.03, .040)]
    ps = [S.trunk(*p) for p in pts]
    for i in range(n):
        q = i / (n - 1) * (len(ps) - 1)
        j = min(len(ps) - 2, int(q))
        g.ellipse(lerp(ps[j][0], ps[j + 1][0], q - j), lerp(ps[j][1], ps[j + 1][1], q - j), r * S.h, r * S.h, c, width=g.width * .55, shade_k=0)


def day_the(g, S, c='#e9dcb6', n=7, day_c='#6b4a2c'):
    """Dây xâu thẻ số đeo chéo người, mỗi thẻ chỉ có vạch đếm."""
    P.strap(g, S, day_c, w=.007)
    ps = [S.trunk(.97, -.034), S.trunk(.5, .006), S.trunk(.06, .052)]
    for i in range(n):
        q = (i + .6) / n * 2
        j = min(1, int(q))
        x, y = lerp(ps[j][0], ps[j + 1][0], q - j), lerp(ps[j][1], ps[j + 1][1], q - j)
        with g.at(x, y, rot=(8 if i % 2 else -10) + 4 * math.sin(g.t * 2 + i)):
            w, h = S.h * .034, S.h * .046
            g.rect(-w / 2, 0, w, h, shade(c, -.06 * (i % 2)), r=2, width=g.width * .7, shade_k=0)
            if g.detail > .45:
                for k in range(1 + i % 3):
                    g.line([(-w * .2 + k * w * .2, h * .35), (-w * .2 + k * w * .2, h * .75)], g.width * .6, '#6b3a30')


def chum_khoa(g, S, c='#c9b06a', u=.05, v=.026, n=5, big=1.25):
    """Chùm chìa khóa vòng to đeo thắt lưng; ngồi thấp thì nằm trên sàn chứ không lún xuống đất."""
    x, y = S.trunk(u, v)
    r, dai = S.h * .022 * big, S.h * .072 * big
    y = min(y + r, S.y - r * 1.2)
    xoe = clamp((y + r + dai - S.y) / dai)                         # sát đất: chìa xòe ngang ra
    D0 = math.sin(g.t * 2.2 + S.x) * 4
    for i in range(n):
        a = math.radians(lerp(-34, 34, i / max(1, n - 1)) * (1 + 1.3 * xoe) + D0)
        d = dai * (.82 + .18 * (i % 2))
        p, q = (x + math.sin(a) * r, y + math.cos(a) * r), (x + math.sin(a) * (r + d), min(y + math.cos(a) * (r + d), S.y - S.h * .004))
        m = c if i % 2 else shade(c, .28)
        day(g, S, [p, q], .0085 * big, m)
        e = lerp(p[0], q[0], .82), lerp(p[1], q[1], .82)
        day(g, S, [e, (e[0] + math.cos(a) * S.h * .012 * big, e[1] - math.sin(a) * S.h * .012 * big)], .0065 * big, m)
    k = g.stroke_paint(INK, S.h * .009 * big + g.width * 1.2)
    g.c.drawCircle(x, y, r, k)
    g.c.drawCircle(x, y, r, g.stroke_paint(c, S.h * .009 * big))


def chia_co(g, S, c='#c9a24a', day_c='#3b2f28', u=.52, to=1.):
    """Chìa khóa to đeo cổ."""
    p = S.trunk(u, .012 + S.b['belly'] * .7)
    g.curve([S.trunk(1.03, -.034), S.trunk(.78, -.012), p], g.width * 1.3, day_c)
    g.curve([S.trunk(1.03, .040), S.trunk(.80, .034), p], g.width * 1.3, day_c)
    q = khung(S, *p)
    r = .016 * to
    import skia
    for w, col in ((g.width * 3.2, INK), (g.width * 1.6, c)):
        g.c.drawOval(skia.Rect.MakeLTRB(*q(-r * S.f, .004), *q(r * S.f, .004 + 2 * r)), g.stroke_paint(col, w))
    day(g, S, [q(0, .004 + 2 * r), q(0, .080 * to)], .009 * to, c)
    for y in (.062, .076):
        day(g, S, [q(0, y * to), q(.017 * to, y * to)], .007 * to, c)


def thuoc_day(g, S, c='#e0c25a'):
    """Thước dây vắt cổ của thợ may."""
    for v, u in ((-.034, .52), (.042, .40)):
        pts = [S.trunk(1.04, v * .8), S.trunk(.84, v), S.trunk(u, v * .9)]
        g.curve(pts, S.h * .016 + g.width, INK, cap='butt')
        g.curve(pts, S.h * .016, c, cap='butt')
        if g.detail > .4:
            for i in range(1, 6):
                a, b = S.trunk(lerp(1., u, i / 6), v - .006), S.trunk(lerp(1., u, i / 6), v + .004)
                g.line([a, b], g.width * .55, '#4a3a20')
    g.curve([S.trunk(1.05, -.030), S.trunk(1.09, .004), S.trunk(1.05, .036)], S.h * .014, c)


def tui_truoc(g, S, c='#cbb48c', chat='#d9a25a', u=.20, w=.13, h=.12, kep=True):
    """Túi vải đeo trước bụng đựng kẹp phơi, kẹp ló ra."""
    p = S.trunk(u, .046 + S.b['belly'] * .8)
    q = khung(S, *p)
    g.curve([S.trunk(1.03, -.034), S.trunk(.70, -.010), q(-w * .45, 0)], S.h * .012, shade(c, -.25))
    g.curve([S.trunk(1.03, .040), S.trunk(.70, .050), q(w * .40, 0)], S.h * .012, shade(c, -.25))
    if kep:
        for i in range(6):
            x = lerp(-w * .38, w * .38, i / 5)
            g.limb([q(x, .02), q(x + .004 * (i % 3 - 1), -.012), q(x + .010 * (i % 3 - 1), -.034 - .008 * (i % 2))], S.h * .013, S.h * .011, shade(chat, -.10 * (i % 2)))
    g.path(smooth_path([q(-w * .5, 0), q(w * .5, 0), q(w * .54, h * .6), q(w * .30, h), q(-w * .30, h), q(-w * .54, h * .6)], True), c)
    if g.detail > .35:
        g.curve([q(-w * .40, h * .16), q(0, h * .24), q(w * .40, h * .16)], g.width * .6, shade(c, -.38))


def tui_banh(g, S, c='#6d7a5c', banh='#c98f4a', u=-.02, v=.040):
    """Túi áo phồng vì bánh mì, mẩu bánh ló ra."""
    for d, k in ((v, 1.), (-v * .9, .9)):
        q = khung(S, *S.trunk(u, d))
        g.path(smooth_path([q(-.020, .008), q(-.012, -.030), q(.014, -.036), q(.028, -.004)], True), banh)
        g.path(smooth_path([q(-.034 * k, -.004), q(.036 * k, -.004), q(.046 * k, .040), q(.030 * k, .070), q(-.028 * k, .070), q(-.044 * k, .040)], True), c)
        g.line([q(-.034 * k, .002), q(.036 * k, .002)], S.h * .010, shade(c, -.25))


def dan_lung(g, S, c='#8a5a34', mat='#c59a62', bao=None):
    """Đàn tì bà đeo sau lưng: bầu đàn quả lê, cần ngắn gập đầu. Lớp back."""
    p = S.trunk(.44, -.075)
    with g.at(*p, rot=(-20 - .5 * S.b['hunch']) * S.f):
        h, s = S.h, S.f
        at = lambda x, y: (s * x * h, y * h)
        g.limb([at(.0, -.16), at(.0, -.26), at(.0, -.34)], h * .034, h * .026, shade(c, -.15))
        g.limb([at(.0, -.34), at(-.035, -.355), at(-.070, -.335)], h * .026, h * .020, shade(c, -.15))
        for i in range(3):
            g.line([at(-.012 - .018 * i, -.375), at(-.012 - .018 * i, -.325)], h * .010, shade(c, .2))
        g.path(smooth_path([at(-.016, -.19), at(.016, -.19), at(.050, -.09), at(.094, .03), at(.084, .13), at(0, .175), at(-.084, .13), at(-.094, .03), at(-.050, -.09)], True), c)
        if g.detail > .28:
            g.path(smooth_path([at(-.004, -.13), at(.028, -.06), at(.066, .04), at(.056, .11), at(0, .140), at(-.056, .11), at(-.066, .04), at(-.036, -.06)], True), mat, width=g.width * .7)
            for x in (-.018, -.006, .006, .018):
                g.line([at(x * .6, -.18), at(x, .09)], g.width * .5, shade(c, -.5))
            day(g, S, [at(-.030, .09), at(.030, .09)], .012, shade(c, -.2))


def em_cong(g, S, ao='#a35f48', da='#d9a06e', toc='#1f1a19', quan='#4a4438'):
    """Đứa em được cõng: đầu ló trên vai, tay vòng cổ anh, chân kẹp hông. Lớp back; tay và chân gần vẽ bằng em_tay ở lớp over."""
    p = S.trunk(.78, -.070)
    q = khung(S, *p)
    r = S.h * .076
    g.path(smooth_path([q(.03, -.05), q(-.045, -.060), q(-.080, .02), q(-.075, .13), q(-.020, .16), q(.04, .12)], True), ao)
    k = sau(S)
    c = q(-.030, -.125 + .003 * math.sin(g.t * 1.6))
    g.ellipse(*c, r, r * 1.02, da)
    g.path(smooth_path([(c[0] - S.f * r * 1.04, c[1] + r * .25), (c[0] - S.f * r * .98, c[1] - r * .75), (c[0], c[1] - r * 1.14), (c[0] + S.f * r * .86, c[1] - r * .70), (c[0] + S.f * r * .72, c[1] - r * .36), (c[0] - S.f * r * .25, c[1] - r * .52), (c[0] - S.f * r * .70, c[1] + r * .10)], True), toc)
    if g.detail > .3:
        for dx in (.18, .62):
            g.ellipse(c[0] + S.f * r * dx, c[1] + r * .02, r * .13, r * .17, INK, outline=False, shade_k=0)
        g.curve([(c[0] + S.f * r * .22, c[1] + r * .48), (c[0] + S.f * r * .42, c[1] + r * .56), (c[0] + S.f * r * .62, c[1] + r * .46)], g.width * .8, '#7a3b34')


def em_tay(g, S, ao='#a35f48', da='#d9a06e', quan='#4a4438'):
    """Tay em vòng cổ, chân em kẹp hông anh; tay anh đỡ dưới."""
    a, b, c = S.trunk(.94, -.080), S.trunk(.95, -.010), S.trunk(.80, .040)
    w = S.h * .026
    g.limb([a, b, c], w * 1.2, w, ao)
    g.ellipse(*c, S.h * .017, S.h * .016, da, width=g.width * .8)
    h, k, f = S.trunk(.36, -.085), S.trunk(.24, .020), S.trunk(.02, .038)
    g.limb([h, k, f], S.h * .042, S.h * .030, quan)
    g.poly([(f[0] - S.f * S.h * .010, f[1] - S.h * .010), (f[0] + S.f * S.h * .012, f[1] - S.h * .012), (f[0] + S.f * S.h * .046, f[1] + S.h * .010), (f[0] - S.f * S.h * .006, f[1] + S.h * .016)], da, smooth=True, width=g.width * .8)


def phien_muoi(g, S, c='#e9ebe6', w=.16, h=.30, x=-.075, u=.90, day_c='#7a5a38'):
    """Phiến muối đẽo phẳng cõng sau lưng, buộc dây. Lớp back."""
    p = S.trunk(u, x)
    with g.at(*p, rot=(4 + .8 * (S.p['lean'] + S.p['bend'] + S.b['hunch'])) * S.f):
        q = khung(S, 0, 0)
        g.poly([q(.022, -.045), q(-w * .30, -.058), q(-w * .42, -.040), q(-w * .42, h * .96), q(-w * .30, h), q(.016, h * .97)], c)
        g.line([q(-w * .30, -.056), q(-w * .30, h)], g.width * .9, shade(c, -.30))
        if g.detail > .3:
            for k in (.2, .45, .7):
                g.line([q(.010, h * k), q(-w * .24, h * (k + .03))], g.width * .6, shade(c, -.22))
        for k in (.22, .72):
            day(g, S, [q(.026, h * k), q(-w * .45, h * k)], .010, day_c)


def khuc_go(g, S, c='#a87a48', nua=.34, w=.060, x=.0, y=.034):
    """Xà gỗ hoặc phiến dài vác trên vai gần. Lớp collar để cằm nằm trước gỗ."""
    p = S.pts['sh_n']
    q = khung(S, *p)
    a, b = q(x + nua, -y + .012), q(x - nua, -y - .012)
    g.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], S.h * w, S.h * w, c)
    g.ellipse(*a, S.h * w * .34, S.h * w * .5, shade(c, .25))
    if g.detail > .35:
        g.ellipse(*a, S.h * w * .16, S.h * w * .26, shade(c, .10), width=g.width * .5)
        g.curve([q(x + nua * .7, -y), q(x, -y - .008), q(x - nua * .8, -y - .012)], g.width * .55, shade(c, -.35))


def nang(g, S, side='n', c='#8a6a42'):
    """Nạng gỗ kẹp nách: hai thanh chụm ở chân nạng."""
    a = S.trunk(.80, -.030)
    h = S.pts['ha_' + side]
    e = h[0] + S.f * S.h * .010, S.y - S.h * .004
    day(g, S, [(a[0] - S.f * S.h * .012, a[1]), e], .012, c)
    day(g, S, [(a[0] + S.f * S.h * .026, a[1] - S.h * .004), e], .012, c)
    g.limb([(a[0] - S.f * S.h * .034, a[1] - S.h * .004), (a[0], a[1] - S.h * .012), (a[0] + S.f * S.h * .046, a[1] - S.h * .006)], S.h * .026, S.h * .026, shade(c, .15))


def giau_cang(g, S, side='n'):
    """Đặt ở lớp ngay trước chân (far_leg cho chân gần, far_arm cho chân xa): che cẳng chân thật, chan_go mở lại rồi vẽ chân gỗ."""
    import skia
    k, a, t = S.pts['kn_' + side], S.pts['an_' + side], S.pts['to_' + side]
    g.c.save()
    w = S.h * .040
    for p, q, e in ((k, a, 0.), (a, t, w)):
        d = math.dist(p, q) or 1.
        u = (q[0] - p[0]) / d, (q[1] - p[1]) / d
        n = -u[1] * w, u[0] * w
        a0, b0 = (p[0] - u[0] * (e if e else -w * .35), p[1] - u[1] * (e if e else -w * .35)), (q[0] + u[0] * w * 1.4, q[1] + u[1] * w * 1.4)
        path = skia.Path()
        path.addPoly([skia.Point(a0[0] - n[0], a0[1] - n[1]), skia.Point(a0[0] + n[0], a0[1] + n[1]), skia.Point(b0[0] + n[0], b0[1] + n[1]), skia.Point(b0[0] - n[0], b0[1] - n[1])], True)
        g.c.clipPath(path, skia.ClipOp.kDifference, True)


def chan_go(g, S, side='n', c='#9a7442', ong='#5b5040'):
    """Chân gỗ thay cẳng chân: ống quần buộc túm ở gối, cọc gỗ thuôn, đệm da ở đầu. Đi cặp với giau_cang."""
    g.c.restore()
    k, a = S.pts['kn_' + side], S.pts['an_' + side]
    if side == 'f':
        c, ong = shade(c, -.16), shade(ong, -.16)
    e = a[0], a[1] + S.h * S.b['foot'] * .28
    m = lambda q: (lerp(k[0], e[0], q), lerp(k[1], e[1], q))
    g.limb([m(.05), m(.5), m(1.)], S.h * .034, S.h * .020, c)
    g.limb([m(-.06), m(.10), m(.24)], S.h * .054, S.h * .044, ong)
    day(g, S, [(m(.24)[0] - S.h * .020, m(.24)[1]), (m(.24)[0] + S.h * .020, m(.24)[1])], .009, '#2f2620')


def bay(g, S, c='#8b939a', can='#8a5a30', u=.10, v=.030):
    """Cái bay giắt thắt lưng."""
    q = khung(S, *S.trunk(u, v + S.b['belly'] * .8))
    g.limb([q(-.004, -.060), q(0, -.036), q(.002, -.014)], S.h * .017, S.h * .014, can)
    g.poly([q(-.016, -.006), q(.022, -.010), q(.012, .064)], c)


def mieng_luoc(g, S, c='#2a2426', u=.66, v=.030, keo=None):
    """Lược giắt túi ngực, có thể thêm kéo."""
    q = khung(S, *S.trunk(u, v))
    g.rect(*(min(q(-.024, 0)[0], q(.026, 0)[0]), q(0, 0)[1]), S.h * .050, S.h * .042, '#e9e4d6', width=g.width * .6)
    g.poly([q(-.006, .012), q(.010, .010), q(.014, -.058), q(-.002, -.060)], c, width=g.width * .8)
    if g.detail > .4:
        for i in range(5):
            g.line([q(.012, -.010 - .011 * i), q(.021, -.012 - .011 * i)], g.width * .7, c)
    if keo:
        g.line([q(-.016, .012), q(-.022, -.045)], g.width * 1.6, keo)


def so_lon(g, S, c='#5a2f2a', giay='#ece2c6', w=.20, h=.27):
    """Sổ nợ khổng lồ ôm bên sườn như cánh cửa. Lớp hat, tay gần đè lên."""
    p = S.trunk(.40, .010)
    with g.at(*p, rot=-6 * S.f):
        q = khung(S, 0, 0)
        g.poly([q(-w * .42, -h * .47), q(w * .56, -h * .47), q(w * .56, h * .53), q(-w * .42, h * .53)], giay, width=g.width * .8)
        g.poly([q(-w * .5, -h * .5), q(w * .5, -h * .5), q(w * .5, h * .5), q(-w * .5, h * .5)], c)
        day(g, S, [q(-w * .40, -h * .5), q(-w * .40, h * .5)], .010, shade(c, -.3))
        for x, y in ((.42, -.44), (.42, .44)):
            g.poly([q(w * x + .008, h * y - .012 * (1 if y < 0 else -1) * 0), q(w * x - .030, h * y), q(w * x + .008, h * y + (.030 if y < 0 else -.030))], '#c9a24a', width=g.width * .6)
        if g.detail > .35:
            g.rect(*(min(q(-w * .18, 0)[0], q(w * .28, 0)[0]), q(0, -h * .22)[1]), S.h * w * .46, S.h * h * .16, shade(c, .5), width=g.width * .6, shade_k=0)


def quat_la(g, S, side='f', c='#8f9a52'):
    """Quạt lá cọ cầm tay."""
    h, e = S.pts['ha_' + side], S.pts['el_' + side]
    q = khung(S, *h)
    day(g, S, [q(0, .02), q(.012, -.05)], .010, '#7a5a34')
    pts = [q(.0, -.045), q(-.055, -.080), q(-.060, -.145), q(.010, -.180), q(.080, -.150), q(.080, -.085), q(.026, -.045)]
    g.path(smooth_path(pts, True), c)
    if g.detail > .3:
        for x, y in ((-.040, -.13), (-.012, -.16), (.020, -.168), (.055, -.14)):
            g.line([q(.012, -.05), q(x, y)], g.width * .55, shade(c, -.38))


def bup_be(g, S, side='n', ao='#c9563c', da='#e9cfa8'):
    """Búp bê vải cầm tay buông xuống."""
    q = treo(S, side)
    g.ellipse(*q(0, .020), S.h * .022, S.h * .022, da)
    g.poly([q(-.014, .040), q(.014, .040), q(.030, .100), q(-.030, .100)], ao)
    for x in (-.012, .012):
        g.line([q(x, .100), q(x, .124)], g.width * 1.6, da)


def tui_giay(g, S, c='#c9b489', u=.42, v=.050, w=.115, h=.135, giay=3, day_c='#6b4a34', to=1.):
    """Túi giấy tờ bó trước ngực, mép giấy ló ra, có dây niêm."""
    p = S.trunk(u, v + S.b['belly'] * .8)
    with g.at(*p, rot=8 * S.f):
        q = khung(S, 0, 0)
        for i in range(giay):
            x = -.03 + .024 * i
            g.poly([q(x - .016, 0), q(x - .020 + .006 * i, -.105 - .010 * (i % 2)), q(x + .018 + .006 * i, -.110 + .008 * i), q(x + .022, 0)], ('#efe6cf', '#e2d5b4', '#f4eedd')[i % 3], width=g.width * .7)
        g.poly([q(-w * .5, -h * .5), q(w * .5, -h * .5), q(w * .46, h * .5), q(-w * .46, h * .5)], c)
        g.poly([q(-w * .5, -h * .5), q(w * .5, -h * .5), q(0, h * .06)], shade(c, .10), width=g.width * .8)
        g.ellipse(*q(0, h * .06), S.h * .010, S.h * .010, '#a13d32', width=g.width * .6)
