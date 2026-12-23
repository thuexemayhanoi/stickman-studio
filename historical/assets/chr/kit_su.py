"""Phục trang sửa theo đối chiếu sử liệu (docs/SU_LIEU.md): mũ quan Tần tấm dẹt, kỷ tựa, hũ cốt, khăn trơn bọc búi, cổ chéo cài phải, tóc cắt sát, viền dệt, túi da rút dây."""
import math

from ...core import parts as P
from ...core.draw import INK, clamp, lerp, shade, smooth_path
from . import kit_ao as A
from . import kit_do as D


def _khoi(S, truoc, len_, ngang):
    """Điểm khối quanh đầu (bán kính đầu): tới trước, lên trên, ngang sang trái người mặc. Chiếu đúng theo góc quay mặt."""
    a = math.radians(S.yaw)
    return S.skull((truoc * math.sin(a) + ngang * math.cos(a)) * S.b['wide'], len_ * S.b['long'])


def _quai(g, S, c, w=.055, tua=.0):
    """Quai mũ: từ mép tấm mũ xuống trước tai, buộc dưới cằm."""
    cam = S.skull(.12 * S.p['yaw'], -1.10)
    for lon in (-72, 72):
        if S.face(lon, 0)[1] > .04:
            pts = [S.face(lon * .90, 46, 1.03)[0], S.face(lon, 12, 1.03)[0], S.face(lon * .84, -34, 1.02)[0], cam]
            g.curve(pts, S.r * w + g.width * 1.3, INK)
            g.curve(pts, S.r * w, c)
    if tua:
        for d in (-.10, .12):
            g.limb([cam, (cam[0] + S.r * d, cam[1] + S.r * tua * .5), (cam[0] + S.r * d * 1.5, cam[1] + S.r * tua)], S.r * .08, S.r * .10, c)


def mu_quan(g, S, c='#23201f', trim='#7d3b2f', dai=1.0, ban=.38, cao=.42, day=.15, gap=.34, kep=False, toc='#1f1a1b', bui=.30, tua=.0, lech=0.):
    """Mũ quan thời Tần theo tượng đất: tấm dẹt dài gác từ chân tóc trước ra sau, ngửa lên phía sau rồi gập xuống, không có vành quanh đầu.

    dai: vươn ra sau. ban: nửa bề ngang. cao: độ ngửa. kep: hai tấm ghép (cấp cao hơn). lech: nghiêng sang bên (độ). Buộc quai dưới cằm."""
    if bui:
        g.ellipse(*_khoi(S, -.42, .98, 0), S.r * bui, S.r * bui, toc, rot=S.roll)
    _quai(g, S, trim, tua=tua)
    n = math.tan(math.radians(lech))
    p = lambda t, l, s: _khoi(S, t, l + s * n, s * lerp(1.22, .84, clamp((t + dai) / (dai + .74))))        # tấm mũ xòe dần về phía sau
    a, b, e = (.74, .74), (-dai, .98 + cao), (-dai - .16, .98 + cao - gap)
    ban_ = ((-ban, -.05), (.05, ban)) if kep else ((-ban, ban),)
    for s0, s1 in ban_[:: (1 if S.f * S.yaw >= 0 else -1)]:
        cheo = lambda s: .16 * (abs(s) > .1) if kep else 0.          # hai tấm: mép ngoài phía sau nhô cao hơn khe giữa
        g.poly(A._bao([p(t + dt, l + cheo(s), s) for t, l in (b, e) for dt in (0, day) for s in (s0, s1)]), shade(c, -.12))
        g.poly(A._bao([p(t, l + dl + cheo(s) * (t < 0), s) for t, l in (a, (.10, .98), b) for dl in (0, day) for s in (s0, s1)]), c)
    if kep and g.detail > .2:
        g.line([p(.62, .80 + day, 0), p(-dai, .98 + cao + day, 0)], g.width * 1.2, shade(trim, -.1))
    g.poly(A._bao([p(t, l + dl, s) for t, l in (a, (.56, .80)) for dl in (-.01, day) for s in (-ban, ban)]), trim, width=g.width * .8)
    if g.detail > .3:
        g.line([p(.40, .86 + day, ban * .9), p(-dai * .92, .95 + cao * .92 + day, ban * .9)], g.width * .6, shade(c, .35))


def ky_tua(g, S, c='#8a4a34', dem='#c9a65a', nua=.150, cao=.125):
    """Kỷ tựa thấp: mặt gỗ hẹp võng giữa, hai chân bè, đệm nhỏ buộc trên mặt. Đứng, đi: buộc dây sau lưng; ngồi xuống: đặt trên sàn cạnh hông để gác tay. Lớp back."""
    k = D.ngoi(S)
    a, b = S.trunk(.46, -.128), S.pts['pelvis']
    h = S.h
    x, y = lerp(a[0], b[0] - S.f * .090 * h, k), lerp(a[1], S.y - cao * h, k)
    if k < .5:
        for u in (.72, .20):
            D.day(g, S, [S.trunk(u, .02), S.trunk(u, -.110)], .010, '#5b4630')
    with g.at(x, y, rot=lerp(-97 * S.f, 0, k)):
        for s in (-1, 1):
            g.poly([(s * nua * .78 * h - .016 * h, .008 * h), (s * nua * .78 * h + .016 * h, .008 * h), (s * nua * .86 * h + .020 * h, cao * h), (s * nua * .86 * h - .020 * h, cao * h)], shade(c, -.18))
            g.line([(s * nua * .86 * h - .034 * h, cao * h), (s * nua * .86 * h + .034 * h, cao * h)], h * .016 + g.width, INK)
            g.line([(s * nua * .86 * h - .034 * h, cao * h), (s * nua * .86 * h + .034 * h, cao * h)], h * .016, shade(c, -.10))
        g.path(smooth_path([(-nua * h, -.022 * h), (-nua * .5 * h, -.004 * h), (0, .004 * h), (nua * .5 * h, -.004 * h), (nua * h, -.022 * h), (nua * 1.04 * h, .006 * h), (nua * .5 * h, .024 * h), (0, .030 * h), (-nua * .5 * h, .024 * h), (-nua * 1.04 * h, .006 * h)], True), c)
        g.path(smooth_path([(-.070 * h, .002 * h), (-.076 * h, -.028 * h), (0, -.040 * h), (.076 * h, -.028 * h), (.070 * h, .002 * h), (0, .010 * h)], True), dem)
        if g.detail > .3:
            for s in (-.036, .036):
                g.line([(s * h, -.036 * h), (s * h, .008 * h)], h * .008, shade(dem, -.45))


def hu_cot(g, S, q, c='#8f5a3c', vai='#a8382f'):
    """Hũ cốt sành tròn bụng, miệng phủ vải buộc dây; không lộ gì bên trong. Vẽ theo hệ con q, miệng ở (0, 0)."""
    g.path(smooth_path([q(-.044, .012), q(-.080, .046), q(-.082, .084), q(-.046, .128), q(0, .134), q(.046, .128), q(.082, .084), q(.080, .046), q(.044, .012)], True), c)
    if g.detail > .3:
        g.curve([q(-.076, .082), q(0, .096), q(.076, .082)], g.width * .7, shade(c, -.40))
    g.path(smooth_path([q(-.046, -.006), q(0, -.022), q(.046, -.006), q(.056, .020), q(.066, .044), q(.036, .036), q(.012, .048), q(-.016, .037), q(-.040, .047), q(-.066, .040), q(-.056, .018)], True), vai)
    D.day(g, S, [q(-.052, .014), q(0, .022), q(.052, .014)], .008, '#e2cf9e', True)


def khan_bui(g, S, c='#3a2f33', toc='#1f1a19', x=.40, y=1.06, r=.40, line=52, truoc=34, sau_=48):
    """Khăn vải trơn bọc búi tóc: vải trùm kín búi, ôm quanh chân búi rồi buộc sát, không vành quanh đầu, không đuôi. Tóc trước vẫn thấy.

    x: búi lệch ra sau, y: cao (bán kính đầu). truoc/sau_: vải ôm sọ bao nhiêu độ về trước và về sau búi."""
    k = A.sau(S)
    P.cap_hair(g, S, toc, line=line, back=-.18, part=0.)
    goc = math.atan2(y, x)
    cung = lambda ban, a0, a1, n=6: [S.skull(k * math.cos(goc + math.radians(lerp(a0, a1, i / n))) * ban * S.b['wide'], math.sin(goc + math.radians(lerp(a0, a1, i / n))) * ban * S.b['long']) for i in range(n + 1)]
    g.path(smooth_path(cung(1.10, -sau_, truoc) + cung(.74, truoc * .55, -sau_ * .55, 4), True), c, shade_k=.2)
    p = S.skull(k * x, y)
    d = math.hypot(x, y)
    g.ellipse(*p, S.r * r, S.r * r * .94, c, rot=S.roll)
    ux, uy = x / d, y / d                                              # hướng từ tâm đầu ra búi
    at = lambda ra, ngang: S.skull(k * (x + ux * ra * r - uy * ngang * r), y + uy * ra * r + ux * ngang * r)
    D.day(g, S, [at(-.62, -.78), at(-.86, 0), at(-.62, .78)], .012, shade(c, -.30), True)
    if g.detail > .3:
        for n, m in ((-.46, -.16), (.10, .16), (.58, .40)):
            g.curve([at(-.50, n), at(.10, (n + m) * .5), at(.52, m)], g.width * .7, shade(c, -.36))


def _phai(S):
    """Dấu để vạt áo luôn cài về bên phải người mặc, dù nhân vật quay mặt sang hướng nào."""
    return -1 if S.f > 0 else 1


def co_cheo(g, S, c='#d8cba8', w=.022, sau_=.52, c2=None, trong=None, u0=.80, day=None, mo=.034):
    """Cổ chéo cài bên phải người mặc, không cổ đứng, không khuy. trong: màu áo lót hoặc yếm lộ ở hõm cổ. day: màu dây buộc bên sườn. mo: nửa bề rộng hõm cổ."""
    k = _phai(S)
    b = S.b['belly'] if k > 0 else 0.
    if trong:
        g.poly([S.trunk(1.02, -mo), S.trunk(1.02, mo + .006), S.trunk(lerp(1., u0, .6), .004 + mo * .6), S.trunk(u0 - .03, .004), S.trunk(lerp(1., u0, .6), .004 - mo * .6)], trong, width=g.width * .8)
    tren = [S.trunk(1.01, .004 - k * mo), S.trunk(u0, .004 - k * .002), S.trunk(sau_, .004 + k * .046 + b * .3)]
    duoi = [S.trunk(1.01, .004 + k * mo), S.trunk(lerp(1., u0, .6), .004 + k * mo * .55), S.trunk(u0 - .05, .004 - k * .002)]
    for pts, col in ((duoi, c2 or shade(c, -.14)), (tren, c)):
        g.curve(pts, w * S.h + g.width * 1.3, INK, cap='butt')
        g.curve(pts, w * S.h, col, cap='butt')
    if day:
        for u in (sau_ + .02, sau_ - .16):
            p = S.trunk(u, .004 + k * .046 + b * .3)
            g.line([p, S.trunk(u + .02, .004 + k * .018 + b * .3)], S.h * .010 + g.width, INK)
            g.line([p, S.trunk(u + .02, .004 + k * .018 + b * .3)], S.h * .010, day)
            q = A.khung(S, *p)
            for dx, dy in ((-.012, .046), (.012, .054)):
                D.day(g, S, [q(0, 0), q(dx, dy)], .010, day)
            for dx in (-.016, .016):
                g.ellipse(*q(dx, -.002), S.h * .014, S.h * .009, day, width=g.width * .7, shade_k=0)


def toc_sat(g, S, c='#1c1718', line=58, chai=0., day=1.02):
    """Tóc thẳng cắt sát đầu: khối ôm sọ, mép chân tóc lởm chởm ngắn. chai: độ dày phần đỉnh chải lệch (0 = đều)."""
    k = A.sau(S)
    W, L = S.b['wide'] * day, S.b['long'] * day
    vien = []
    for i, a in enumerate(range(-66, 67, 12)):
        vien.append(S.face(a, line - abs(a) * .30 - (2.6 if i % 2 else 0), 1.012)[0])
    ring = [S.skull(-k * math.cos(math.radians(a)) * W, math.sin(math.radians(a)) * L * (1 + chai * max(0., math.sin(math.radians(a))) ** 3)) for a in range(26, 197, 10)]
    g.path(smooth_path((vien if k < 0 else vien[::-1]) + ring, True), c, shade_k=.18)
    if g.detail > .3:
        for a in range(-54, 55, 18):
            q, vis = S.face(a, line + 4, 1.0)
            if vis > .1:
                g.line([q, S.face(a * .9, line + 15, 1.0)[0]], g.width * .55, shade(c, .16))
        for x, y in ((.66, .30), (.78, .08), (.80, -.12)):
            g.line([S.skull(k * x, y), S.skull(k * (x + .10), y - .12)], g.width * .55, shade(c, .16))


def vien_det(g, S, c='#e2cf9e', hoa='#a8382f', xe=.62, w=.020):
    """Cổ áo vải len xẻ trước, viền băng dệt: băng ôm cổ, băng đôi hai mép xẻ, ô trám nhỏ. Không phải đan."""
    co = [S.trunk(1.01, -.040), S.trunk(.925, .004), S.trunk(1.01, .044)]
    xe_ = [S.trunk(.935, .006), S.trunk(xe, .014)]
    for p in (xe_, co):
        D.day(g, S, p, w, c, p is co)
    g.line([S.trunk(.93, .006), S.trunk(xe + .04, .013)], S.h * .005, shade(c, -.60))
    if g.detail > .3:
        for i in range(4):
            u = lerp(.90, xe + .03, i / 3)
            for v in (-.0055, .0055):
                x, y = S.trunk(u, .010 + v)
                g.ellipse(x, y, S.h * .0032, S.h * .0042, hoa, outline=False, shade_k=0)
        for i in (.16, .34, .66, .84):
            x = lerp(lerp(co[0][0], co[1][0], i), lerp(co[1][0], co[2][0], i), i)
            y = lerp(lerp(co[0][1], co[1][1], i), lerp(co[1][1], co[2][1], i), i)
            g.ellipse(x, y, S.h * .0042, S.h * .0042, hoa, outline=False, shade_k=0)


def tui_rut(g, S, c='#8a5230', u=.10, v=-.060, w=.130, h=.120, chi='#e2cf9e'):
    """Túi da rút dây đeo hông: thân bầu, cổ túm có nếp, dây rút hai tua. Ngồi sát đất thì túi nằm trên sàn chứ không chìm."""
    x, y = S.trunk(u, v)
    y = min(y, S.y - (h + .040) * S.h)
    q = A.khung(S, x, y)
    for dx in (-.16, .16):
        D.day(g, S, [q(0, -.006), q(w * dx, .034)], .009, shade(c, -.35))
    m = .040
    g.path(smooth_path([q(-w * .24, m), q(-w * .44, .014), q(-w * .22, .022), q(-w * .04, .010), q(w * .14, .022), q(w * .42, .012), q(w * .24, m), q(w * .37, m + h * .30), q(w * .50, m + h * .72), q(w * .36, m + h), q(-w * .36, m + h), q(-w * .50, m + h * .72), q(-w * .37, m + h * .30)], True), c)
    if g.detail > .3:
        for dx in (-.30, -.10, .12, .32):
            g.curve([q(w * dx * .55, m + .004), q(w * dx, m + h * .22), q(w * dx * 1.35, m + h * .50)], g.width * .7, shade(c, -.42))
    g.line([q(-w * .27, m), q(w * .27, m)], S.h * .010 + g.width * .8, INK)
    g.line([q(-w * .27, m), q(w * .27, m)], S.h * .008, chi)
    for dx, dy in ((.02, .052), (.20, .066)):
        e = q(w * dx, m + dy)
        g.curve([q(w * .06, m), q(w * (dx + .05), m + dy * .5), e], S.h * .005 + g.width * .4, chi)
        g.ellipse(*e, S.h * .006, S.h * .007, chi, width=g.width * .5, shade_k=0)
