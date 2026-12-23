"""Đồ của thế kỷ 20 và 21 cho nhân vật mở rộng: tay đút túi, ống tay quá dài, tai to, giấy phơi, tờ nhạc, rèm, xe đạp, giày đế dây…

Cùng quy ước với kit_ao và kit_do: mọi thứ bám theo khớp của rig, lật theo hướng quay mặt, ngồi hay cúi vẫn đúng chỗ.
"""
import math

from ...core import parts as P
from ...core.draw import INK, clamp, lerp, shade, smooth_path
from . import kit_ao as A
from .kit_do import day, ngoi


def tay_toi(g, S, side, X, Y, form='hold'):
    """Đưa bàn tay tới một điểm trên sân khấu (px), ví dụ ghi đông xe. Lớp back."""
    a = S.pts['sh_' + side]
    A.dat_tay(g, S, side=side, x=(X - a[0]) * S.f / S.h, y=(a[1] - Y) / S.h, luon=True, form=form)


# ---------------------------------------------------------------- tay, đầu
def tay_dai(g, S, side='n', c='#3f566e', them=.030, w=1.6):
    """Ống tay áo dài hơn tay: rũ quá đầu ngón. Lớp far_arm / near_arm."""
    c = shade(c, -.16) if side == 'f' else c
    e, h = P._arm_at(S, side, 1.4), S.pts['ha_' + side]
    k = S.b['arm_w'] * S.h
    d = math.dist(e, h) or 1.
    b = h[0] + (h[0] - e[0]) / d * S.h * .020, h[1] + (h[1] - e[1]) / d * S.h * .014 + S.h * them
    g.limb([e, h, b], k * w, k * w * 1.12, c)
    if g.detail > .3:
        g.curve([(h[0] - k * .7, h[1] - k * .1), (h[0], h[1] + k * .2), (h[0] + k * .7, h[1] - k * .1)], g.width * .7, shade(c, -.4))


def tay_tui(g, S, x=.030, y=-.262):
    """Hai tay đút túi áo. Lớp back; đi cùng mieng_tui ở lớp over để che bàn tay."""
    A.dat_tay(g, S, 'n', x, y, True, 'fist')
    A.dat_tay(g, S, 'f', x + .045, y, True, 'fist')


def mieng_tui(g, S, c='#8d9096', w=.066, h=.066):
    """Miếng túi áo che bàn tay gần đang đút trong túi. Lớp over."""
    x, y = S.pts['ha_n']
    e = S.pts['el_n']
    a = math.degrees(math.atan2((x - e[0]), (y - e[1]))) * -.35
    with g.at(x, y, rot=a):
        k, m = w * S.h / 2, h * S.h
        g.poly([(-k, -m * .22), (k, -m * .30), (k * .94, m * .70), (-k * .88, m * .74)], c)
        g.line([(-k, -m * .22), (k, -m * .30)], S.h * .010, shade(c, -.25))


def tai_to(g, S, da='#e8c3a0', k=1.):
    """Tai to vểnh: thấy rõ cả khi nhìn thẳng lẫn trên bóng đen. Lớp hair_back (vành sau) là đủ."""
    for lon in (-86, 86):
        q, vis = S.face(lon, 4, 1.10)
        if vis > -.35:
            g.ellipse(*q, S.r * .24 * k, S.r * .36 * k, da, rot=S.roll + (10 if q[0] > S.pts['head'][0] else -10))
            g.ellipse(*q, S.r * .11 * k, S.r * .20 * k, shade(da, -.18), outline=False, shade_k=0, rot=S.roll)


def tai_gan(g, S, da='#e8c3a0', k=1.):
    """Tai to phía gần, vẽ đè lên tóc khi đầu quay nghiêng. Lớp hair hoặc hat."""
    for lon in (-84, 84):
        q, vis = S.face(lon, 2, 1.0)
        if vis > .18:
            g.ellipse(*q, S.r * .22 * k, S.r * .33 * k, da, rot=S.roll)
            g.curve([(q[0] - S.r * .06, q[1] + S.r * .14 * k), (q[0] - S.r * .02, q[1] - S.r * .16 * k), (q[0] + S.r * .10 * k, q[1] - S.r * .06)], g.width * .7, shade(da, -.4))


def dau_goi(g, S, side='n', da='#d9a273', k=1.9):
    """Đầu gối to hơn bắp chân của đứa trẻ thiếu ăn. Lớp far_leg / near_leg."""
    x, y = S.pts['kn_' + side]
    w = S.b['leg_w'] * S.h
    c = shade(da, -.16) if side == 'f' else da
    g.ellipse(x, y, w * k * .5, w * k * .56, c)
    if g.detail > .35:
        g.curve([(x - w * .2, y + w * .3), (x + S.f * w * .1, y + w * .42), (x + S.f * w * .45, y + w * .2)], g.width * .6, shade(da, -.35))


def day_giay(g, S, side='n', c='#f0e6cc', de='#b98f4a', day_c='#33466e'):
    """Giày vải đế dây: đế đay bện dày, mũi vải, dải buộc bắt chéo quanh cổ chân. Lớp far_leg / near_leg, sau giày."""
    a, t, k = S.pts['an_' + side], S.pts['to_' + side], S.pts['kn_' + side]
    c, de = (shade(c, -.18), shade(de, -.18)) if side == 'f' else (c, de)
    d = math.dist(a, t) or 1.
    ux, uy = (t[0] - a[0]) / d, (t[1] - a[1]) / d
    nx, ny = (-uy, ux) if ux * S.f > 0 else (uy, -ux)
    if ny < 0:
        nx, ny = -nx, -ny
    H = S.h
    o = lambda x, y: (a[0] + ux * x * H + nx * y * H, a[1] + uy * x * H + ny * y * H)
    L = d / H
    g.path(smooth_path([o(-.026, -.006), o(.010, -.020), o(L * .6, -.012), o(L + .022, .004), o(L + .024, .022), o(-.026, .022)], True), c)
    day(g, S, [o(-.022, .022), o(L + .018, .022)], .016, de)
    w = S.b['leg_w'] * H * .52
    up = lambda z, s: (lerp(a[0], k[0], z) + s * w, lerp(a[1], k[1], z))
    for p, q in ((up(.04, -1), up(.20, 1)), (up(.04, 1), up(.20, -1)), (up(.21, -1), up(.21, 1)), (up(.17, -1), up(.17, 1))):
        g.line([p, q], g.width * 1.5, day_c)


# ---------------------------------------------------------------- mũ
def mu_len_chop(g, S, c='#c2342c', line=36, dai=1.15, tua=True):
    """Mũ len đan có chóp dài đổ ra sau, tua ở đầu; vành gập dày kéo thấp sát mày."""
    k = A.sau(S)
    W = S.b['wide'] * 1.08
    sw = .06 * math.sin(g.t * 1.9 + S.x * .01)
    than = [S.skull(-k * .96 * W, .34), S.skull(-k * .78 * W, .88), S.skull(-k * .20, 1.28), S.skull(k * .46, 1.36), S.skull(k * (1.18 + sw), .98), S.skull(k * (1.46 + sw), 1.02 - dai), S.skull(k * (1.26 + sw), 1.00 - dai), S.skull(k * 1.06 * W, .52), S.skull(k * .98 * W, .20)]
    g.path(smooth_path(than, True), c)
    if tua:
        x, y = S.skull(k * (1.36 + sw), .98 - dai)
        for d in (-.10, .0, .10):
            g.line([(x, y), (x + d * S.r, y + S.r * .34)], S.r * .10, shade(c, .10))
        g.ellipse(x, y, S.r * .11, S.r * .10, shade(c, -.1))
    rim = [S.face(a, lat, 1.06)[0] for a, lat in ((-86, line * .30), (-58, line * .66), (-28, line * .94), (0, line), (28, line * .94), (58, line * .66), (86, line * .30))]
    g.curve(rim, S.r * .28 + g.width * 1.4, INK)
    g.curve(rim, S.r * .28, shade(c, .12))
    if g.detail > .38:
        for a in (-62, -40, -20, 0, 20, 40, 62):
            lat = line * (1 - (abs(a) / 86) ** 1.8 * .70)
            p, q = S.face(a, lat + 6, 1.06), S.face(a, lat - 6, 1.06)
            if p[1] > .05:
                g.line([p[0], q[0]], g.width * .55, shade(c, -.32))


def mu_len(g, S, c='#5b4a4c', line=32, cao=1.24, gap=.26, tua=None):
    """Mũ len ôm đầu, vành gập; chỉ vẽ phần vành nhìn thấy nên quay nghiêng không đè lên mắt."""
    W = S.b['wide'] * 1.05
    g.path(smooth_path([S.skull(-W, .26), S.skull(-W * .90, .84), S.skull(-W * .40, cao * .98), S.skull(W * .40, cao * .98), S.skull(W * .90, .84), S.skull(W, .26), S.skull(W * .5, .50), S.skull(-W * .5, .50)], True), c)
    rim = []
    for i in range(13):
        lon = -90 + 15 * i
        p, vis = S.face(lon, line - 20 * (abs(lon) / 90) ** 2, 1.06)
        if vis > -.02:
            rim.append(p)
    g.curve(rim, S.r * gap + g.width * 1.4, INK)
    g.curve(rim, S.r * gap, shade(c, .12))
    if g.detail > .38:
        for lon in range(-75, 76, 15):
            lat = line - 20 * (abs(lon) / 90) ** 2
            (p, v), (q, _) = S.face(lon, lat + 6, 1.06), S.face(lon, lat - 6, 1.06)
            if v > .1:
                g.line([p, q], g.width * .55, shade(c, -.32))
    if tua:
        g.ellipse(*S.skull(0, cao * 1.06), S.r * .22, S.r * .20, tua)


def mu_nan(g, S, c='#c9a865', quai='#5b4030'):
    """Nón tre tròn thấp kiểu phu kéo xe: chỏm nhỏ nổi trên vành rộng hơi cong xuống."""
    P.chin_strap(g, S, quai)
    with g.at(*S.skull(0, .52), rot=S.roll - 4 * S.f):
        r = S.r
        g.path(smooth_path([(-r * 1.70, r * .06), (-r * .95, -r * .30), (-r * .50, -r * .44), (-r * .40, -r * .86), (r * .40, -r * .86), (r * .50, -r * .44), (r * .95, -r * .30), (r * 1.70, r * .06), (r * .8, r * .10), (-r * .8, r * .10)], True), c)
        if g.detail > .3:
            for x in (-1.2, -.7, -.25, .25, .7, 1.2):
                g.line([(x * r * .42, -r * .44), (x * r, r * .04)], g.width * .6, shade(c, -.34))
            g.line([(-r * .50, -r * .44), (r * .50, -r * .44)], g.width * 1.2, shade(c, -.42))


# ---------------------------------------------------------------- đồ cầm hai tay
def to_giay(g, S, c='#f2ead6', cao=.20, vet='#b9a88a'):
    """Tờ giấy ướt cầm hai góc trên, rủ xuống và khẽ đung đưa. Lớp hat (tay gần đè lên góc)."""
    a, b = S.pts['ha_n'], S.pts['ha_f']
    if a[0] * S.f > b[0] * S.f:
        a, b = b, a
    b = b if abs(b[0] - a[0]) > S.h * .09 else (a[0] + S.f * S.h * .12, (a[1] + b[1]) / 2)
    m = .010 * S.h * math.sin(g.t * 1.4)
    L = min(cao * S.h, S.y - S.h * .01 - max(a[1], b[1]))
    p = [a, (lerp(a[0], b[0], .5), lerp(a[1], b[1], .5) + S.h * .010), b, (b[0] + m * .6, b[1] + L * .5), (b[0] + m, b[1] + L), (lerp(a[0], b[0], .5) + m, lerp(a[1], b[1], .5) + L * 1.03), (a[0] + m, a[1] + L), (a[0] + m * .6, a[1] + L * .5)]
    g.poly(p, c, shade_k=.08)
    if g.detail > .25:
        for q, r, z in ((.35, .030, .30), (.68, .020, .62)):
            g.ellipse(lerp(a[0], b[0], q) + m * z, lerp(a[1], b[1], q) + L * z, S.h * r, S.h * r * .8, vet, outline=False, shade_k=0, alpha=.35)
        for z in (.25, .5, .75):
            g.line([(a[0] + m * z + S.f * S.h * .012, a[1] + L * z), (b[0] + m * z - S.f * S.h * .016, b[1] + L * z)], g.width * .5, shade(c, -.16))


def to_nhac(g, S, c='#f4eedc', bia='#7d6a4e'):
    """Bản nhạc bìa cứng cầm hai tay trước ngực: chỉ có dòng kẻ và chấm nốt."""
    a, b = S.pts['ha_n'], S.pts['ha_f']
    q = A.khung(S, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    g.poly([q(-.058, -.050), q(.010, -.066), q(.020, .032), q(-.050, .046)], c)
    g.poly([q(.010, -.066), q(.066, -.046), q(.070, .044), q(.020, .032)], shade(c, -.08))
    g.line([q(-.050, .046), q(.020, .032), q(.070, .044)], S.h * .008, bia)
    if g.detail > .3:
        for y in (-.034, -.012, .010):
            g.line([q(-.046, y), q(.006, y - .010)], g.width * .55, '#6b5f50')
            g.ellipse(*q(-.030 + (y + .034) * .7, y - .008), S.h * .0055, S.h * .0045, INK, outline=False)
            g.line([q(.024, y - .010), q(.060, y)], g.width * .55, '#6b5f50')


def hop_luu(g, S, c='#b08a5a', nhan='#efe8d6', w=.150, h=.105):
    """Hộp lưu trữ bằng bìa có nắp, bưng hai tay ngang bụng."""
    a, b = S.pts['ha_n'], S.pts['ha_f']
    q = A.khung(S, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    m = w / 2
    g.poly([q(-m, -h * .86), q(m, -h * .86), q(m * .97, h * .16), q(-m * .97, h * .16)], c)
    g.poly([q(-m * 1.08, -h), q(m * 1.08, -h), q(m * 1.08, -h * .70), q(-m * 1.08, -h * .70)], shade(c, .16))
    g.poly([q(-m * .45, -h * .52), q(m * .35, -h * .52), q(m * .35, -h * .14), q(-m * .45, -h * .14)], nhan, width=g.width * .6, shade_k=0)


# ---------------------------------------------------------------- rèm, vải in
def hoa_van(g, S, dai=.24, u=.08, eo=.056, hong=.058, loe=.072, c='#e6d9b8', la='#6f8a5a', to=1.):
    """In hoa to trên váy đã vẽ: gọi sau A.vay với cùng số đo. Lớp skirt."""
    ta = A.Ta(S, [(u, eo, eo)], dai, hong, loe, loe)
    if g.detail < .2:
        return
    for q, z in ((.20, .20), (.60, .34), (.32, .58), (.80, .66), (.52, .86)):
        x, y = ta.tai(ta.L * z, q)
        r = S.h * .013 * to
        for i in range(4):
            a = math.pi * (i / 2 + .25)
            g.ellipse(x + math.cos(a) * r, y + math.sin(a) * r, r * .72, r * .72, c, outline=False, shade_k=0)
        g.ellipse(x, y, r * .5, r * .5, la, outline=False, shade_k=0)


def rem_trum(g, S, c='#a8573f', hoa='#e2c490', lop='sau'):
    """Mép rèm vắt qua đầu và lưng như vừa chui ra: khuyên rèm chạy dọc mép. lop='sau' ở back, 'tren' ở hat."""
    k = A.sau(S)
    if lop == 'sau':
        A.choang(g, S, c=c, dai=.30, lung=.105, loe=.150, lop='sau', vien=shade(c, -.25))
        return
    p = [S.skull(-k * .66, .98), S.skull(-k * .10, 1.24), S.skull(k * .70, 1.12), S.skull(k * 1.24, .52), S.skull(k * 1.42, -.40), S.skull(k * 1.52, -1.40), S.trunk(.60, -.120), S.trunk(.30, -.110), S.trunk(.62, -.060), S.skull(k * .96, -1.05), S.skull(k * .84, -.30), S.skull(k * .66, .40), S.skull(k * .10, .80), S.skull(-k * .52, .74)]
    g.path(smooth_path(p, True), c)
    if g.detail > .25:
        for x, y in ((.52, .98), (1.16, .20), (1.24, -.70)):
            q = S.skull(k * x, y)
            r = S.r * .11
            for i in range(4):
                a = math.pi * (i / 2 + .25)
                g.ellipse(q[0] + math.cos(a) * r, q[1] + math.sin(a) * r, r * .7, r * .7, hoa, outline=False, shade_k=0)
        mep = [p[0], p[-1], p[-2], p[-3], p[-4]]
        g.curve(mep, g.width * 1.2, shade(c, -.35))


def ao_chap(g, S, dai=.33, eo=.052, hong=.056, loe=.082, mau=('#a8573f', '#6f8a7a', '#c9a45a', '#5b5f78')):
    """Áo dài chắp từ mảnh rèm: thân và tà bốn mảng màu lệch nhau, đường khâu to."""
    k = A.quay(S)
    ta = A.Ta(S, [(.10, eo, eo)], dai, hong, loe, loe)
    c0, c1, c2, c3 = mau
    g.path(ta.path, c0)
    a, b = ta.L * .02, ta.L * .985
    P.torso(g, S, c1, chest=.060, waist=eo, hip=hong)
    v = lambda u, x: S.trunk(u, x * k)
    g.poly([v(.96, .004), v(.92, .050), v(.42, .052), v(.46, -.006)], c2, width=g.width * .8)
    g.poly([v(.40, -.052), v(.44, -.004), v(.02, .002), v(.00, -.056)], c3, width=g.width * .8)
    for q0, q1, z0, z1, m in ((.03, .40, 0, .52, c2), (.44, .97, .40, 1., c1), (.06, .38, .60, 1., c3)):
        g.poly([ta.tai(lerp(a, b, z0), q0), ta.tai(lerp(a, b, z0), q1), ta.tai(lerp(a, b, (z0 + z1) / 2), q1), ta.tai(lerp(a, b, z1), q1), ta.tai(lerp(a, b, z1), q0), ta.tai(lerp(a, b, (z0 + z1) / 2), q0)], m, width=g.width * .8)
    if g.detail > .3:
        for i in range(6):
            q = .08 + i * .15
            p = ta.tai(lerp(a, b, .56), min(.95, q))
            g.line([(p[0], p[1] - S.h * .008), (p[0] + S.h * .003, p[1] + S.h * .008)], g.width * .9, '#efe6d0')
            u = .86 - i * .15
            p = v(u, -.002)
            g.line([(p[0] - S.h * .008, p[1]), (p[0] + S.h * .008, p[1] - S.h * .003)], g.width * .9, '#efe6d0')


# ---------------------------------------------------------------- xe đạp dắt
def xe_dap(g, S, c='#2f4a44', x0=.055, so=True, dat=True):
    """Xe đạp cũ dắt bên phía xa: bánh lăn theo bước, chuông, cuốn sổ gác buộc dây ở yên. Lớp back (thân người che phần khung)."""
    q = A.khung(S, S.x, S.y)
    R = .150
    sau, truoc = (x0 - .235, -R), (x0 + .235, -R)
    lan = S.x * S.f / (R * S.h)
    for x, y in (sau, truoc):
        p = q(x, y)
        g.c.drawCircle(*p, R * S.h - S.h * .010, g.stroke_paint(INK, S.h * .024))
        g.c.drawCircle(*p, R * S.h - S.h * .010, g.stroke_paint('#4a4640', S.h * .012))
        if g.detail > .22:
            for i in range(5):
                a = lan + math.pi * i / 5
                dx, dy = math.cos(a) * (R - .018) * S.h, math.sin(a) * (R - .018) * S.h
                g.line([(p[0] - dx, p[1] - dy), (p[0] + dx, p[1] + dy)], g.width * .6, '#8d8a80')
    bb, yen, co = (x0 - .010, -.125), (x0 - .075, -.345), (x0 + .165, -.375)
    for a, b in ((sau, bb), (sau, yen), (bb, yen), (yen, co), (bb, co), (co, truoc)):
        day(g, S, [q(*a), q(*b)], .014, c)
    day(g, S, [q(x0 - .078, -.350), q(x0 - .086, -.390)], .012, '#8d8a80')
    g.poly([q(x0 - .140, -.402), q(x0 - .040, -.396), q(x0 - .060, -.376), q(x0 - .130, -.374)], '#5b3a26')
    gd = q(x0 + .120, -.462)
    day(g, S, [q(*co), q(x0 + .150, -.440), gd], .013, '#8d8a80', True)
    g.ellipse(*q(x0 + .158, -.452), S.h * .013, S.h * .012, '#c9b06a', width=g.width * .6)
    g.ellipse(*q(x0 + .190, -.392), S.h * .020, S.h * .018, '#d9d3c2')
    g.ellipse(*q(*bb), S.h * .022, S.h * .022, '#6d6a60')
    if so:
        g.poly([q(x0 - .215, -.330), q(x0 - .110, -.330), q(x0 - .110, -.300), q(x0 - .215, -.300)], '#7d3b2f')
        g.line([q(x0 - .165, -.332), q(x0 - .165, -.298)], g.width * 1.2, '#e2d3b0')
    if dat and ngoi(S) < .5:
        tay_toi(g, S, 'f', gd[0], gd[1] - S.h * .006)
