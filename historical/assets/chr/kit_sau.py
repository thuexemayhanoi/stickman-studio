"""Đồ mặc và đồ cầm của lô 06: tàu chở trẻ em, dân cảng, hóa trang chắp vá, hầm trú, ca trực đêm.

Cùng quy ước với kit_ao và kit_do: bám khớp của rig, lật theo hướng quay mặt, ngồi hay cúi vẫn đúng chỗ. Vật có thể lặp trong đám đông đặt ở lớp
hat/back để giữ màu thật.
"""
import math

from ...core import parts as P
from ...core.draw import INK, clamp, lerp, shade, smooth_path
from . import kit_ao as A
from . import kit_do as D


def _giua_tay(S):
    a, b = S.pts['ha_n'], S.pts['ha_f']
    return A.khung(S, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


# ---------------------------------------------------------------- dáng
def dang_chan(g, S, k=.055):
    """Đứng hơi dang chân như trên boong. Chỉ khi hai bàn chân đang chạm đất và sát nhau. Lớp back."""
    a, b = S.pts['an_n'], S.pts['an_f']
    if abs(a[0] - b[0]) > .16 * S.h or min(a[1], b[1]) < S.y - .05 * S.h or D.ngoi(S) > .3 or not _lan_dau(S, 'dang'):
        return
    for side, s in (('n', -1), ('f', 1)):
        for j, m in (('an_', 1.), ('to_', 1.), ('kn_', .55)):
            x, y = S.pts[j + side]
            S.pts[j + side] = x + S.f * s * k * m * S.h, y


def _lan_dau(S, ten):
    """Đúng một lần cho mỗi khung xương đã giải: vẽ lại cùng S không cộng dồn chỉnh dáng."""
    xong = S.__dict__.setdefault('_xong', set())
    if ten in xong:
        return False
    xong.add(ten)
    return True


def hech_cam(g, S, k=9):
    """Cằm hếch: ngửa cả đầu ra sau một chút. Lớp back."""
    if not _lan_dau(S, 'hech'):
        return
    S.roll -= k * S.f


# ---------------------------------------------------------------- mũ
def mu_ham(g, S, c='#d9a23a', den='#fff2c0'):
    """Mũ bảo hộ có đèn trán."""
    P.chin_strap(g, S, '#3a3438')
    with g.at(*S.skull(0, .46), rot=S.roll):
        r, f = S.r, S.f
        g.path(smooth_path([(-r * 1.04, 0), (-r * 1.0, -r * .52), (-r * .5, -r * .92), (r * .5, -r * .92), (r * 1.0, -r * .52), (r * 1.04, 0)], True), c)
        g.poly([(-f * r * 1.02, -r * .02), (f * r * 1.38, -r * .02), (f * r * 1.34, r * .12), (-f * r * 1.02, r * .10)], shade(c, -.10))
        g.curve([(-r * .12, -r * .90), (-r * .16, -r * .4), (-r * .14, -r * .04)], S.r * .12, shade(c, .16))
        x = f * r * clamp(S.p.get('yaw', .5) * .9 + .1, -.6, .92)
        g.ellipse(x, -r * .40, r * .24, r * .24, '#3a3f48')
        g.ellipse(x + f * r * .04, -r * .40, r * .16, r * .16, den, width=g.width * .7, shade_k=0)
    g.glow(*S.skull(clamp(S.p.get('yaw', .5)) * .9, .86), S.r * .8, '#ffe9a8', .30)


def noi_doi(g, S, c='#8d9298', quai=True):
    """Cái nồi úp lên đầu làm mũ."""
    with g.at(*S.skull(.02, .50), rot=S.roll - 7 * S.f):
        r = S.r
        g.poly([(-r * .98, 0), (-r * .92, -r * 1.02), (r * .92, -r * 1.02), (r * .98, 0)], c)
        g.line([(-r * 1.06, 0), (r * 1.06, 0)], r * .13 + g.width, INK)
        g.line([(-r * 1.06, 0), (r * 1.06, 0)], r * .13, shade(c, .15))
        if quai:
            for s in (-1, 1):
                g.curve([(s * r * .94, -r * .62), (s * r * 1.30, -r * .60), (s * r * 1.28, -r * .28), (s * r * .96, -r * .30)], r * .13 + g.width, INK)
                g.curve([(s * r * .94, -r * .62), (s * r * 1.30, -r * .60), (s * r * 1.28, -r * .28), (s * r * .96, -r * .30)], r * .13, '#3a3438')


def chup_den(g, S, c='#e2b25a', tua='#a8483c'):
    """Chụp đèn bàn đội làm mũ, viền tua."""
    with g.at(*S.skull(0, .46), rot=S.roll + 5 * S.f):
        r = S.r
        g.poly([(-r * 1.42, r * .02), (-r * .62, -r * 1.24), (r * .62, -r * 1.24), (r * 1.42, r * .02)], c)
        for k in (-.6, 0, .6):
            g.line([(r * k * 1.9, 0), (r * k * .86, -r * 1.2)], g.width * .8, shade(c, -.3))
        g.line([(-r * 1.40, r * .03), (r * 1.40, r * .03)], r * .12, tua)
        for i in range(11):
            x = r * (-1.34 + 2.68 * i / 10)
            g.line([(x, r * .06), (x, r * .24)], r * .07, tua)


def mu_giay(g, S, c='#f0ead8'):
    """Mũ gấp bằng giấy hình thuyền, giấy trơn."""
    with g.at(*S.skull(0, .52), rot=S.roll):
        r = S.r
        g.poly([(-r * .78, -r * .1), (0, -r * 1.36), (r * .78, -r * .1)], shade(c, -.08))
        g.poly([(-r * 1.36, -r * .46), (0, -r * .62), (r * 1.36, -r * .46), (r * .98, r * .10), (-r * .98, r * .10)], c)
        g.line([(0, -r * .62), (0, r * .08)], g.width * .8, shade(c, -.3))


def mu_ro(g, S, c='#b98f52'):
    """Cái rổ tre úp đầu."""
    with g.at(*S.skull(0, .42), rot=S.roll + 6 * S.f):
        r = S.r
        g.path(smooth_path([(-r * 1.24, r * .04), (-r * 1.06, -r * .66), (-r * .4, -r * 1.02), (r * .4, -r * 1.02), (r * 1.06, -r * .66), (r * 1.24, r * .04)], True), c)
        if g.detail > .2:
            for k in (-.8, -.4, 0, .4, .8):
                g.curve([(r * k * 1.3, 0), (r * k * 1.1, -r * .5), (r * k * .5, -r * .96)], g.width * .8, shade(c, -.35))
            for y in (.30, .62):
                g.curve([(-r * (1.18 - y * .3), -r * y), (0, -r * y * 1.12), (r * (1.18 - y * .3), -r * y)], g.width * .8, shade(c, -.35))
        g.line([(-r * 1.30, r * .04), (r * 1.30, r * .04)], r * .15 + g.width, INK)
        g.line([(-r * 1.30, r * .04), (r * 1.30, r * .04)], r * .15, shade(c, -.12))


def toc_gie(g, S, c='#e6ddc6'):
    """Bộ tóc giả bằng giẻ lau: dây vải rủ quanh đầu, chừa mặt. Lớp hair."""
    for i in range(15):
        a = -1 + 2 * i / 14
        sw = .05 * math.sin(g.t * 2 + i)
        if abs(a) < .56:
            g.curve([S.skull(a * .2, 1.10), S.skull(a * .8, .98), S.skull(a * 1.14, .60)], S.r * .20, shade(c, -.06 if i % 2 else .04))
            continue
        pts = [S.skull(a * .3, 1.12), S.skull(a * 1.14, .74), S.skull(a * (1.24 + sw), -.10), S.skull(a * (1.18 + sw), -.86 - .1 * (i % 3))]
        g.curve(pts, S.r * .20 + g.width, INK)
        g.curve(pts, S.r * .20, shade(c, -.06 if i % 2 else .04))


def no_lon(g, S, c='#d8563c', x=.0, y=1.16, k=1.):
    """Nơ vải to trên đỉnh đầu. Lớp hat."""
    r = S.r * k
    with g.at(*S.skull(x, y), rot=S.roll):
        for s in (-1, 1):
            g.path(smooth_path([(0, 0), (s * r * .42, -r * .44), (s * r * .92, -r * .34), (s * r * .88, r * .24), (s * r * .40, r * .26)], True), c)
        g.ellipse(0, 0, r * .17, r * .19, shade(c, -.15))


def mu_bap_cai(g, S, c='#7fa05a'):
    """Tàu lá chuối che đầu làm mũ, cuống chĩa ra sau."""
    with g.at(*S.skull(0, .60), rot=S.roll + 4 * S.f):
        r, f = S.r, S.f
        g.path(smooth_path([(f * r * 1.70, r * .10), (f * r * .9, -r * .44), (0, -r * .62), (-f * r * 1.0, -r * .40), (-f * r * 2.0, r * .06), (-f * r * 1.0, r * .02), (0, -r * .02), (f * r * .9, r * .02)], True), c)
        g.curve([(f * r * 1.6, r * .06), (0, -r * .36), (-f * r * 2.1, r * .10)], r * .09, shade(c, .25))
        for x in (-1.2, -.6, .4, 1.0):
            g.line([(f * r * x, -r * .30), (f * r * (x - .22), -r * .02)], g.width * .8, shade(c, -.3))


# ---------------------------------------------------------------- hóa trang chắp vá
def canh_bia(g, S, c='#c9a878', kieu='canh'):
    """Đôi cánh cắt từ bìa cứng buộc sau lưng. Lớp back."""
    f, x0 = S.f, S.trunk(.72, -.02)
    q = A.khung(S, *x0)
    sw = .012 * math.sin(g.t * 2.4)
    for s, k in ((1, .8), (-1, 1.)):
        c1 = shade(c, -.12) if s > 0 else c
        d = s * 1.
        pts = [q(d * .01, .02), q(d * .13, -.17 - sw), q(d * .26 * k, -.20 - sw), q(d * .245 * k, -.09), q(d * .285 * k, -.02), q(d * .22 * k, .03), q(d * .225 * k, .11), q(d * .13, .10), q(d * .04, .09)]
        g.poly(pts, c1)
        if g.detail > .25:
            for a, b in (((.05, -.02), (.22, -.12)), ((.05, .02), (.24, -.01)), ((.05, .05), (.19, .07))):
                g.line([q(d * a[0], a[1]), q(d * b[0] * k, b[1])], g.width * .9, shade(c, -.35))


def hop_bia(g, S, c='#c39a66', nut='#c8553f'):
    """Thân mặc thùng bìa: hộp vuông quanh người, vẽ khuy to bằng phấn. Lớp skirt."""
    k = A.quay(S)
    b = S.b['belly']
    pts = [S.trunk(.96, -.110 * k), S.trunk(.96, .104 * k + b), S.trunk(-.26, .118 * k + b), S.trunk(-.26, -.124 * k)]
    g.poly(pts, c)
    g.poly([S.trunk(.96, -.110 * k), S.trunk(.96, .104 * k + b), S.trunk(.84, .106 * k + b), S.trunk(.84, -.112 * k)], shade(c, .14))
    for u in (.62, .34, .06):
        g.ellipse(*S.trunk(u, .004), S.h * .020, S.h * .020, nut, width=g.width * .8, shade_k=0)
    g.curve([S.trunk(.70, -.075), S.trunk(.58, -.080), S.trunk(.48, -.072)], S.h * .010, '#efe6d0')


def vay_rom(g, S, c='#d8b45a', dai=.24, n=13):
    """Váy rơm bó: từng lọn rơm theo tà áo. Lớp skirt."""
    ta = A.Ta(S, [(.08, .056, .056)], dai, .066, .112, .112)
    g.path(ta.path, shade(c, -.16))
    for i in range(n):
        q0 = .02 + .96 * i / (n - 1)
        a, b = ta.tai(ta.L * .06, q0), ta.tai(ta.L * (1.02 + .07 * (i % 3 - 1)), q0)
        g.curve([a, (lerp(a[0], b[0], .5) + S.h * .004 * math.sin(i * 2 + g.t), lerp(a[1], b[1], .5)), b], S.h * .014, shade(c, .10 if i % 2 else -.04))
    P.belt(g, S, c='#7a5a30', u=.08, w=.022, half=.060, knot=True)


def hoa_choang(g, S, c='#f2d9a0', nhuy='#c8553f', at=((.80, -.060), (.52, -.072), (.62, .052), (.26, -.060), (.30, .050), (.02, -.070))):
    """Hoa to in trên áo choàng, chăn hoa: chấm theo thân nên không trôi. Lớp over."""
    for u, v in at:
        x, y = S.trunk(u, v)
        r = S.h * .014
        for i in range(5):
            a = i * 1.2566 + u * 3
            g.ellipse(x + math.cos(a) * r, y + math.sin(a) * r, r * .72, r * .72, c, outline=False, shade_k=0)
        g.ellipse(x, y, r * .55, r * .55, nhuy, outline=False, shade_k=0)


def vung_nguc(g, S, c='#a9aeb4'):
    """Hai nắp vung đeo dây trước ngực và sau lưng làm giáp giả. Lớp collar."""
    k = A.quay(S)
    x, y = S.trunk(.46, .016)
    r = S.h * .080
    g.curve([S.trunk(1.02, -.034), S.trunk(.72, -.030)], S.h * .010, '#5b4630')
    g.curve([S.trunk(1.02, .038), S.trunk(.72, .046)], S.h * .010, '#5b4630')
    g.ellipse(x, y, r * lerp(.86, 1., k), r, c)
    g.ellipse(x, y, r * .70, r * .80, shade(c, .10), width=g.width * .7)
    g.ellipse(x, y, r * .20, r * .20, '#3a3438')


# ---------------------------------------------------------------- đồ cầm
def den_bao(g, S, side='n', c='#6d5a3c', sang='#ffd98a'):
    """Đèn bão xách tay: bầu dầu, thông phong, quai. Lớp far_arm / near_arm."""
    q0 = D.treo(S, side)
    h = .150
    l = D.tren_san(S, side, h + .02)
    q = lambda x, y: q0(x, y - l)
    g.curve([q(-.030, .034), q0(0, -.004), q(.030, .034)], g.width * 1.5, '#3a3438')
    g.poly([q(-.018, .030), q(.018, .030), q(.026, .046), q(-.026, .046)], c)
    g.path(smooth_path([q(-.022, .046), q(-.034, .076), q(-.024, .108), q(.024, .108), q(.034, .076), q(.022, .046)], True), sang, shade_k=0)
    g.path(smooth_path([q(-.008, .104), q(-.010, .082), q(0, .060), q(.010, .082), q(.008, .104)], True), '#fff6d8', outline=False, shade_k=0)
    g.poly([q(-.030, .108), q(.030, .108), q(.036, .148), q(-.036, .148)], c)
    g.glow(*q(0, .080), S.h * .17, sang, .42)


def den_long(g, S, side='n', c='#e8b25a', can='#6b4a2c'):
    """Đèn lồng giấy treo đầu que ngắn cầm tay, giấy trơn không chữ. Lớp hat."""
    h = S.pts['ha_' + side]
    q = A.khung(S, *h)
    dinh = q(.120, -.045)
    D.day(g, S, [q(-.040, .020), dinh], .011, can)
    sw = .006 * math.sin(g.t * 1.9)
    x0, y0 = dinh[0], dinh[1] + S.h * .030
    y0 = min(y0, S.y - S.h * .15)
    p = lambda x, y: (x0 + S.h * (x + sw), y0 + S.h * y)
    g.line([dinh, p(0, 0)], g.width * 1.3, '#3a3438')
    g.path(smooth_path([p(-.030, .006), p(-.052, .050), p(-.048, .092), p(-.028, .122), p(.028, .122), p(.048, .092), p(.052, .050), p(.030, .006)], True), c, shade_k=.15)
    if g.detail > .22:
        for y, w in ((.032, .046), (.058, .052), (.084, .049)):
            g.curve([p(-w, y), p(0, y + .008), p(w, y)], g.width * .8, shade(c, -.3))
    for y, w in ((.004, .030), (.124, .028)):
        g.line([p(-w, y), p(w, y)], S.h * .014, '#3a2a24')
    g.glow(*p(0, .062), S.h * .19, '#ffd98a', .42)


def to_bao(g, S, side='f', c='#e9e2cc', gap=True):
    """Tờ báo gập đôi cầm một tay: cột xám thay cho chữ. Lớp far_arm / near_arm."""
    h = S.pts['ha_' + side]
    q = A.khung(S, *h)
    c = shade(c, -.06) if side == 'f' else c
    g.poly([q(-.012, -.115), q(.108, -.130), q(.116, .022), q(-.004, .036)], c)
    g.poly([q(-.012, -.115), q(-.026, -.098), q(-.018, .046), q(-.004, .036)], shade(c, -.14))
    if g.detail > .25:
        for x in (.010, .060):
            g.line([q(x, -.094), q(x + .036, -.098)], S.h * .010, '#8a8478')
            for i in range(6):
                y = -.074 + i * .016
                g.line([q(x + .001 + i * .0006, y), q(x + .037 + i * .0006, y - .004)], g.width * .8, '#a39c8c')


def to_dien_van(g, S, c='#f6f0de'):
    """Xấp diễn văn cầm hai tay, dòng kẻ xám. Lớp hat."""
    q = _giua_tay(S)
    for d in (.010, .0):
        g.poly([q(-.060 + d, -.078 - d), q(.056 + d, -.090 - d), q(.066 + d, .018), q(-.050 + d, .030)], shade(c, -.10) if d else c)
    if g.detail > .25:
        for i in range(5):
            g.line([q(-.042 + i * .002, -.056 + i * .017), q(.040 + i * .002, -.064 + i * .017)], g.width * .8, '#a39c8c')


def khay_chao(g, S, c='#7a5a3c', nghieng=11, chao='#e9dcb8'):
    """Khay cháo bưng hai tay, lúc nào cũng nghiêng; bát có hơi. Lớp hat."""
    a, b = S.pts['ha_n'], S.pts['ha_f']
    with g.at((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - S.h * .012, rot=nghieng * S.f):
        H = S.h
        for x in (-.062, .0, .062):
            g.path(smooth_path([(x * H - .026 * H, -.050 * H), (x * H - .018 * H, -.014 * H), (x * H + .018 * H, -.014 * H), (x * H + .026 * H, -.050 * H)], True), '#dfe4e6')
            g.ellipse(x * H, -.050 * H, .027 * H, .008 * H, chao, width=g.width * .8, shade_k=0)
        g.poly([(-.112 * H, -.016 * H), (.112 * H, -.016 * H), (.100 * H, .010 * H), (-.100 * H, .010 * H)], c)
        g.curve([(0, -.066 * H), (.008 * H, -.088 * H), (-.006 * H, -.108 * H), (.004 * H, -.128 * H)], g.width * 1.2, '#f2f0ea', a=.6)


def khay_doi(g, S, c='#a87a48', banh='#cf9650'):
    """Khay bánh đội trên đầu, có vòng lót khăn. Lớp hat."""
    x, y = S.skull(0, 1.14)
    H = S.h
    with g.at(x, y, rot=S.roll * .35):
        g.ellipse(0, -.004 * H, .058 * H, .016 * H, '#efe6d0')
        for i, bx in enumerate((-.100, -.052, .0, .052, .100)):
            g.ellipse(bx * H, -.046 * H, .032 * H, .023 * H, shade(banh, .08 if i % 2 else -.02), rot=-8)
        for i, bx in enumerate((-.072, -.022, .028, .076)):
            g.ellipse(bx * H, -.070 * H, .030 * H, .020 * H, banh, rot=6)
        g.poly([(-.150 * H, -.038 * H), (.150 * H, -.038 * H), (.136 * H, -.012 * H), (-.136 * H, -.012 * H)], c)


def luoi_vai(g, S, c='#5f7f86', phao='#d8873c'):
    """Lưới đánh cá vắt vai, phao gỗ lủng lẳng. Lớp collar."""
    k = A.quay(S)
    pts = [S.trunk(1.06, -.050), S.trunk(1.06, .010), S.trunk(.60, .010), S.trunk(-.12, -.004), S.trunk(-.34, -.030 * k), S.trunk(-.30, -.100), S.trunk(.20, -.104 * k), S.trunk(.80, -.092 * k)]
    g.path(smooth_path(pts, True), c)
    if g.detail > .22:
        for i in range(6):
            u = .92 - i * .19
            g.curve([S.trunk(u, -.088 * k), S.trunk(u - .07, -.044), S.trunk(u, .004)], g.width * .9, shade(c, .34))
            g.curve([S.trunk(u - .10, -.092 * k), S.trunk(u - .02, -.048), S.trunk(u - .10, -.004)], g.width * .9, shade(c, -.30))
    for u, v in ((-.30, -.034), (-.36, -.068), (-.24, -.100)):
        g.ellipse(*S.trunk(u, v), S.h * .017, S.h * .020, phao)


def dan_xep(g, S, c='#9a3a34', phim='#f2ead8'):
    """Đàn phong cầm đeo ngực, hai tay hai bên, hộp gió phập phồng. Lớp hat."""
    k = A.quay(S)
    b = S.b['belly']
    n = .010 * math.sin(g.t * 2.2)
    u0, u1 = .80, .12
    v0, v1 = -.075 - n, .110 + n + b
    P.strap(g, S, '#3a2a24', w=.012)
    g.poly([S.trunk(u0, v0 + .030), S.trunk(u0, v1 - .030), S.trunk(u1, v1 - .030), S.trunk(u1, v0 + .030)], '#d9cdb4')
    for i in range(1, 8):
        v = lerp(v0 + .034, v1 - .034, i / 8)
        g.line([S.trunk(u0, v), S.trunk(u1, v)], g.width * 1.2, '#7a5a48')
    for a, z in ((v0, v0 + .038), (v1 - .038, v1)):
        g.poly([S.trunk(u0 + .05, a), S.trunk(u0 + .05, z), S.trunk(u1 - .05, z), S.trunk(u1 - .05, a)], c)
    for i in range(5):
        g.ellipse(*S.trunk(.72 - i * .13, v1 - .019), S.h * .007, S.h * .007, phim, width=g.width * .5, shade_k=0)


def mo_let(g, S, c='#8d949a', u=.16, v=.040):
    """Mỏ lết giắt túi yếm. Lớp collar."""
    q = A.khung(S, *S.trunk(u, v))
    D.day(g, S, [q(0, .05), q(.006, -.050)], .015, c)
    g.poly([q(-.016, -.046), q(-.022, -.078), q(-.006, -.084), q(-.004, -.062), q(.014, -.062), q(.018, -.082), q(.030, -.074), q(.026, -.044)], c)


def kim_ve(g, S, c='#d8dde0', chi='#c8553f'):
    """Ba cây kim cài ve áo, một sợi chỉ buông. Lớp collar."""
    for i in range(3):
        a, b = S.trunk(.80 - i * .05, .034 + i * .004), S.trunk(.70 - i * .05, .050 + i * .004)
        g.line([a, b], g.width * 1.5, c)
    a = S.trunk(.70, .050)
    g.curve([a, (a[0] + S.f * S.h * .012, a[1] + S.h * .03), (a[0] - S.f * S.h * .004, a[1] + S.h * .06)], g.width * 1.1, chi)


def dai_cheo(g, S, c='#3f6f8a', vien='#e2b85a', hoa='#e8e0cc'):
    """Đai chéo tự may: đường chỉ lược lộ ra, hoa vải ở hông; màu tự đặt, không theo nước nào. Lớp collar."""
    k = A.quay(S)
    b = S.b['belly']
    p = [S.trunk(1.03, -.046), S.trunk(.56, .022 * k + b * .7), S.trunk(.02, .066 * k + b)]
    g.curve(p, S.h * .040 + g.width, INK, cap='butt')
    g.curve(p, S.h * .040, c, cap='butt')
    g.curve(p, S.h * .012, vien, cap='butt')
    if g.detail > .3:
        for i in range(9):
            z = i / 8
            x = lerp(p[0][0], p[2][0], z), lerp(p[0][1], p[2][1], z)
            g.line([(x[0] - S.h * .004, x[1]), (x[0] + S.h * .010, x[1] + S.h * .008)], g.width * .7, '#efe9da')
    x, y = p[2]
    for i in range(7):
        a = i * .8976
        g.ellipse(x + math.cos(a) * S.h * .018, y + math.sin(a) * S.h * .018, S.h * .012, S.h * .012, hoa, width=g.width * .5, shade_k=0)
    g.ellipse(x, y, S.h * .012, S.h * .012, vien, width=g.width * .5)


def ong_ban_do(g, S, c='#8a6a42', nap='#4a3a2c', n=2):
    """Ống tre đựng bản đồ đeo chéo sau lưng. Lớp back."""
    f, k = S.f, A.quay(S)
    for i in range(n):
        d = .018 * i
        a, b = S.trunk(1.22 - d * 2, .010 - d - .02), S.trunk(-.10 + d, -.110 - d)
        D.day(g, S, [a, b], .046, shade(c, .10 * i))
        for p, z in ((a, 1), (b, -1)):
            ux, uy = (a[0] - b[0]), (a[1] - b[1])
            m = math.hypot(ux, uy) or 1.
            e = p[0] - z * ux / m * S.h * .024, p[1] - z * uy / m * S.h * .024
            D.day(g, S, [p, e], .052, nap)


def nut_day(g, S, side='n', c='#c9a45a', n=4):
    """Chùm dây thắt nút đếm ngày quấn cổ tay. Lớp far_arm / near_arm."""
    P.arm_ring(g, S, side, c=c, a=1.72, b=1.90, w=1.25)
    x, y = P._arm_at(S, side, 1.80)
    sw = .004 * math.sin(g.t * 2)
    for i in range(n):
        dx = (-.012 + .009 * i) * S.h
        L = (.060 + .016 * (i % 2)) * S.h
        g.curve([(x + dx * .5, y), (x + dx, y + L * .5), (x + dx + sw * S.h, y + L)], g.width * 1.3, c)
        for z in (.45, .75, 1.):
            g.ellipse(x + dx, y + L * z, S.h * .0055, S.h * .0055, shade(c, -.2), width=g.width * .4)


def dong_ho(g, S, side='n', c='#d9c27a'):
    """Đồng hồ đeo mặt vào trong cổ tay. Lớp far_arm / near_arm."""
    P.arm_ring(g, S, side, c='#4a3428', a=1.80, b=1.90, w=1.12)
    x, y = P._arm_at(S, side, 1.85)
    g.ellipse(x + S.f * S.h * .008, y + S.h * .006, S.h * .013, S.h * .013, c, width=g.width * .8)
    g.ellipse(x + S.f * S.h * .008, y + S.h * .006, S.h * .008, S.h * .008, '#f7f3e6', outline=False, shade_k=0)


def ao_len_thung(g, S, c='#33517a', u=(.10, .30, .50, .70, .90)):
    """Sọc bện nổi trên áo len thủy thủ. Lớp collar."""
    if g.detail < .22:
        return
    for v in (-.034, .004, .040):
        pts = [S.trunk(1. - i * .11, v + (.006 if i % 2 else -.006)) for i in range(9)]
        g.curve(pts, S.h * .010, shade(c, .20))


def chao_nuoc(g, S, c='#8fa9b8', dai=.29, hong=.082, loe=.100):
    """Vệt nước loang theo mép tạp dề ướt và ba giọt đang rơi. Lớp skirt, vẽ sau tạp dề cùng số đo."""
    for u, v, w in ((.30, .034, .024), (.16, .052, .020)):
        g.ellipse(*S.trunk(u, v), S.h * w * .8, S.h * w, c, outline=False, shade_k=0, alpha=.5)
    ta = A.Ta(S, [(.12, .05, .05)], dai, hong, loe, loe)
    for d, q, w in ((.40, .62, .026), (.66, .84, .030), (.74, .56, .022)):
        g.ellipse(*ta.tai(ta.L * d, q), S.h * w * .8, S.h * w, c, outline=False, shade_k=0, alpha=.5)
    for i in range(3):
        x, y = ta.tai(ta.L * .99, .52 + .20 * i)
        z = (g.t * .7 + i * .37) % 1.
        g.ellipse(x, lerp(y, max(y, S.y), z * z), S.h * .0055, S.h * .009, c, outline=False, shade_k=0, alpha=.9 * (1 - z))


def sung_go(g, S, side='n', c='#a57b48'):
    """Gậy tuần gỗ trơn vác vai thay cho khí giới. Lớp hat: gác từ bàn tay lên vai."""
    h = S.pts['ha_' + side]
    s = S.pts['sh_' + side]
    ux, uy = s[0] - S.f * S.h * .06 - h[0], s[1] - S.h * .02 - h[1]
    m = math.hypot(ux, uy) or 1.
    a = h[0] - ux / m * S.h * .10, h[1] - uy / m * S.h * .10
    b = h[0] + ux / m * S.h * .52, h[1] + uy / m * S.h * .52
    D.day(g, S, [a, b], .020, c)


def lua_vai(g, S, c='#f0e8d4', soc='#b5463a'):
    """Khăn lau vắt một vai, sọc hai đầu, vạt trước dài hơn vạt sau. Lớp over."""
    k = A.quay(S)
    g.path(smooth_path([S.trunk(1.10, -.062), S.trunk(1.10, -.006), S.trunk(.80, .006), S.trunk(.36, .004), S.trunk(.34, -.052 * k), S.trunk(.80, -.066 * k)], True), c)
    g.path(smooth_path([S.trunk(1.12, -.060), S.trunk(1.10, -.030), S.trunk(.62, -.082 * k), S.trunk(.60, -.104 * k), S.trunk(.98, -.090 * k)], True), shade(c, -.14))
    for u in (.50, .44):
        g.line([S.trunk(u, -.054 * k), S.trunk(u, .002)], S.h * .008, soc)


def ba_lo(g, S, c='#a8483c', day_c='#3a3438', w=.12, h=.20):
    """Ba lô nhỏ sau lưng, có túi ngoài. Lớp back; dây vai bằng D.quai_vai."""
    P.big_pack(g, S, c=c, strap_c=day_c, w=w, h=h, tools=False, top=.96)


def mam_ca(g, S, c='#8a6a42', ca='#a9bcc8'):
    """Rổ cá cắp hông: đuôi cá thò ra. Lớp hat."""
    q = A.khung(S, *S.trunk(-.02, -.030))
    for x, a in ((-.086, -.4), (-.040, .1), (.012, -.1), (.060, .4)):
        g.path(smooth_path([q(x - .016, .01), q(x - .012 + a * .02, -.050), q(x - .032 + a * .03, -.080), q(x + a * .03, -.066), q(x + .030 + a * .03, -.082), q(x + .012 + a * .02, -.050), q(x + .016, .01)], True), ca)
    g.poly([q(-.120, -.006), q(.100, -.006), q(.078, .082), q(-.098, .082)], c)
    if g.detail > .25:
        for y in (.022, .050):
            g.line([q(-.112 + y * .2, y), q(.092 - y * .2, y)], g.width * 1.1, shade(c, -.35))


def ro_trung(g, S, side='n', c='#b98f52'):
    """Rổ trứng xách tay. Lớp far_arm / near_arm."""
    q0 = D.treo(S, side)
    l = D.tren_san(S, side, .15)
    q = lambda x, y: q0(x, y - l)
    for x in (-.036, .0, .036):
        g.ellipse(*q(x, .058), S.h * .020, S.h * .025, '#fbf3e2', width=g.width * .6, shade_k=.08)
    g.path(smooth_path([q(-.062, .070), q(-.050, .118), q(.050, .118), q(.062, .070)], True), c)
    g.curve([q(-.058, .072), q(-.034, .010), q0(0, 0), q(.034, .010), q(.058, .072)], S.h * .010 + g.width, INK)
    g.curve([q(-.058, .072), q(-.034, .010), q0(0, 0), q(.034, .010), q(.058, .072)], S.h * .010, shade(c, -.2))


# ---------------------------------------------------------------- dáng chủ động
def vay_tay(g, S, side='f', x=.212, y=.165, nhanh=5.2):
    """Giơ tay vẫy qua lại, nhường cho tư thế đã ghim tay. Lớp back."""
    A.dat_tay(g, S, side=side, x=x + .032 * math.sin(g.t * nhanh), y=y + .008 * math.cos(g.t * nhanh * 2), form='open')


def ngu_dung(g, S, gat=.022):
    """Ngủ đứng: mắt nhắm, đầu gục rồi giật nhẹ theo nhịp thở. Lớp back."""
    if not _lan_dau(S, 'ngu'):
        return
    z = .5 + .5 * math.sin(g.t * 1.1)
    S.p = {**S.p, 'lid': 0., 'brow': .2}
    x, y = S.pts['head']
    S.pts['head'] = x + S.f * S.h * (.010 + gat * .4 * z), y + S.h * (.006 + gat * z * .45)
    S.roll += S.f * (10 + 7 * z)


def mu_gau(g, S, c='#8a5f44', trong='#d8b08c'):
    """Mũ len tai gấu: chỉ vẽ vành phía nhìn thấy nên quay nghiêng không sụp che mắt. Lớp hat."""
    from .kit_moi import mu_len
    for x in (-.70, .70):
        g.ellipse(*S.skull(x, 1.12), S.r * .30, S.r * .30, c)
        g.ellipse(*S.skull(x, 1.12), S.r * .15, S.r * .15, trong, outline=False, shade_k=0)
    mu_len(g, S, c=c, line=30)


def o_banh(g, S, c='#d29a4a'):
    """Ổ bánh dài thò khỏi túi áo trước. Lớp skirt, sau túi."""
    q = A.khung(S, *S.trunk(-.06, .052))
    g.path(smooth_path([q(-.018, .050), q(.010, -.074), q(.034, -.088), q(.052, -.070), q(.034, .054)], True), c)
    if g.detail > .25:
        for y in (-.056, -.030, -.004):
            g.line([q(.006 - y * .1, y + .008), q(.040 - y * .1, y - .006)], g.width * 1.2, shade(c, .35))
    g.path(smooth_path([q(-.036, .018), q(.060, .014), q(.058, .076), q(-.030, .080)], True), '#8d8660')


def tui_kep(g, S, c='#5f8fae', go='#e2b06a'):
    """Túi vải đựng kẹp phơi đeo trước ngực: kẹp ló khỏi miệng túi và kẹp cả lên dây đeo. Lớp over, thấp hơn cổ tay nên không đè mặt."""
    p = S.trunk(.44, .040)
    q = A.khung(S, *p)
    for v0, x in ((-.036, -.068), (.040, .056)):
        g.curve([S.trunk(1.03, v0), q(x, -.004)], S.h * .013, shade(c, -.3))
    for i in range(7):
        x = lerp(-.060, .060, i / 6)
        n = -.052 - .016 * (i % 2)
        g.poly([q(x - .008, .016), q(x - .009 + .004 * (i % 3 - 1), n), q(x + .009 + .004 * (i % 3 - 1), n), q(x + .008, .016)], shade(go, -.10 * (i % 2)))
        g.line([q(x + .002 * (i % 3 - 1), n), q(x, -.012)], g.width * .9, '#7a5a30')
    g.path(smooth_path([q(-.078, -.002), q(.074, -.006), q(.084, .064), q(.050, .118), q(-.050, .120), q(-.088, .068)], True), c)
    g.line([q(-.074, .010), q(.072, .006)], S.h * .010, shade(c, .3))
