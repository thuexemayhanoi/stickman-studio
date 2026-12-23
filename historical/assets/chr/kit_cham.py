"""Đồ mang và khăn làm lại sau lượt chấm độc lập: tì bà, khăn lúp liền vai, ô kẹp nách, ô móc tay, vạt tai mũ, ba kiểu khăn vai khác dáng, tóc sau vai, ria hai bên.

Quy ước như các kit khác: fn(g, S, **kw), tọa độ bám S.trunk / S.face / S.skull.
"""
import math

import skia

from ...core.draw import INK, clamp, lerp, shade, smooth_path
from . import kit_ao as A
from . import kit_do as D


# ---------------------------------------------------------------- nhạc cụ
def ty_ba(g, S, c='#7a4a2a', mat='#d2a86c', nghieng=24, v=-.100, u=.42):
    """Tì bà (biwa) đeo lưng, quay mặt đàn ra ngoài: bầu quả lê đầy, cần ngắn, hộp trục gập ngang ra sau, dải da ngang chỗ gảy, hai lỗ âm hình trăng, bốn dây song song giữa mặt đàn. Lớp back."""
    with g.at(*S.trunk(u, v), rot=(-nghieng - .5 * S.b['hunch']) * S.f):
        h, s = S.h, S.f
        at = lambda x, y: (s * x * h, y * h)
        # hộp trục gập ngang và bốn trục
        for i in range(4):
            x = -.022 - .017 * i
            g.line([at(x, -.262 - .004 * i), at(x + .003, -.206)], h * .011, '#4a2c1a')
        g.limb([at(.004, -.200), at(-.004, -.236), at(-.050, -.240), at(-.092, -.226)], h * .030, h * .020, shade(c, -.25))
        bau = smooth_path([at(-.015, -.215), at(.015, -.215), at(.026, -.140), at(.072, -.055), at(.106, .040), at(.100, .125), at(.052, .180), at(0, .192), at(-.052, .180), at(-.100, .125), at(-.106, .040), at(-.072, -.055), at(-.026, -.140)], True)
        g.path(bau, c)
        with g.clip(bau):
            g.path(smooth_path([at(-.008, -.150), at(.008, -.150), at(.058, -.046), at(.091, .042), at(.086, .118), at(.044, .165), at(0, .176), at(-.044, .165), at(-.086, .118), at(-.091, .042), at(-.058, -.046)], True), mat, width=g.width * .6)
            g.poly([at(-.120, .020), at(.120, .020), at(.120, .066), at(-.120, .066)], '#5a3524', outline=False, shade_k=0)
        g.c.drawPath(bau, g.stroke_paint(INK, g.width))
        for x in (-.052, .052):
            g.curve([at(x - .012, .000), at(x, -.014), at(x + .012, .000)], h * .008, '#3a2217')
        for x in (-.018, -.006, .006, .018):      # bốn dây song song, mảnh để không dính thành dải
            g.line([at(x * .62, -.205), at(x, .118)], h * .0030, '#3a2217' if g.detail > .28 else shade(mat, -.45))
        g.line([at(-.030, .122), at(.030, .122)], h * .016, '#3a2217')


# ---------------------------------------------------------------- khăn đầu
def khan_lup_vai(g, S, c='#f2eee2', dai=.115):
    """Khăn lúp trung cổ: khăn đầu và yếm cổ là một tấm vải liền, trùm qua cằm, xuôi theo vai, mép dưới lượn thấp giữa ngực. Lớp hat (tay gần đè lên)."""
    k = A.sau(S)
    ng = clamp((abs(S.p['yaw']) - .30) / .60)
    W, L, m, q = S.b['wide'], S.b['long'], 1 + .42 * ng, A.quay(S)
    d = dai / S.b['torso']
    t = -k * lerp(1.12, .80, ng) * W
    dau = smooth_path([S.skull(.10 * S.p['yaw'], 1.16 * L), S.skull(t * .80, .84), S.skull(t, .10), S.skull(t * .92, -.62), S.skull(-k * .40, -1.24), S.skull(k * .30, -1.28), S.skull(k * 1.0 * W, -.86), S.skull(k * 1.18 * W, -.10), S.skull(k * 1.0 * W, .74)], True)
    # yếm: từ hàm xuôi theo dốc vai, mép dưới cong
    yem = smooth_path([S.skull(-k * .62, -.70), S.trunk(1.06, -k * .050), S.trunk(1 - d * .22, -k * .070 * q), S.trunk(1 - d * .62, -k * .078 * q), S.trunk(1 - d * 1.02, -k * .048 * q), S.trunk(1 - d * 1.22, -k * .006),
                       S.trunk(1 - d * 1.04, k * .040 * q), S.trunk(1 - d * .66, k * .076 * q), S.trunk(1 - d * .20, k * .070 * q), S.trunk(1.07, k * .050), S.skull(k * .70, -.60)], True)
    ca = skia.Op(dau, yem, skia.PathOp.kUnion_PathOp)
    mat = smooth_path([S.face(clamp(S.yaw + lon * m, -90, 90) - S.yaw, lat, 1.02)[0] for lon, lat in ((0, 45), (24, 36), (47, 12), (48, -22), (26, -46), (0, -60), (-26, -46), (-48, -22), (-47, 12), (-24, 36))], True)
    if ng > .5:          # quay nghiêng: ô mặt mở hẳn về phía trước, vải không cắt ngang mắt
        mat = skia.Op(mat, smooth_path([S.skull(-k * .46, .58), S.skull(-k * 1.0, .74), S.skull(-k * 1.7, .60), S.skull(-k * 1.7, -.80), S.skull(-k * .9, -.98), S.skull(-k * .46, -.78), S.skull(-k * .40, -.1)], True), skia.PathOp.kUnion_PathOp)
    # tấm lúp sau gáy, buông tới bả vai
    lup = smooth_path([S.skull(k * .20, 1.20), S.skull(k * .86, 1.02), S.skull(k * 1.20, .30), S.skull(k * 1.26, -.55), S.trunk(1.0, k * .092 * q), S.trunk(1 - d * 1.25, k * .088 * q), S.trunk(1 - d * 1.05, k * .040), S.skull(k * .60, -.80), S.skull(k * .3, .4)], True)
    g.path(skia.Op(lup, mat, skia.PathOp.kDifference_PathOp), shade(c, -.10))
    ca = skia.Op(ca, mat, skia.PathOp.kDifference_PathOp)
    g.path(ca, c, shade_k=.12)
    if g.detail > .3:
        n = shade(c, -.28)
        for a, b, e in ((-.030, -.050, .62), (-.006, -.014, .98), (.020, .036, .80)):      # nếp rủ từ cằm tỏa xuống mép yếm
            g.curve([S.trunk(1.02, -k * a * q), S.trunk(1 - d * .40, -k * (a + b) / 2 * q), S.trunk(1 - d * e, -k * b * q)], g.width * .6, n)
        g.curve([S.skull(k * .52, .92), S.skull(k * .84, .20), S.skull(k * .72, -.62)], g.width * .6, n)


def vat_ma(g, S, c='#a88a62', day='#4a3424'):
    """Vạt tai mũ lót lông buông ôm má, cùng màu lông vành mũ, dây hai bên buộc dưới cằm. Lớp hat, đặt trước mũ để vành mũ đè lên gốc vạt."""
    cam, W, L = S.skull(.16 * S.p['yaw'], -1.10), S.b['wide'], S.b['long']
    for s in (1, -1):
        a = math.radians(S.yaw + s * 82)
        if math.cos(a) < -.34:
            continue
        x, w = math.sin(a) * W * 1.05 + math.copysign(.12, math.sin(a)) * clamp(1 - 3 * math.cos(a)), max(.18, .37 * math.cos(a) + .05)      # nhìn thẳng thì vạt mỏng ở hai bên má, nhìn nghiêng thì xòe đủ mặt
        X = lambda u, y: S.skull(x + u * w, y * L)
        if day:
            m = S.skull(lerp(x, .16 * S.p['yaw'], .55), -1.02 * L)
            g.curve([X(0, -.72), m, cam], S.r * .05 + g.width * 1.2, INK)
            g.curve([X(0, -.72), m, cam], S.r * .05, day)
        g.path(smooth_path([X(-.92, .42), X(-1.06, .0), X(-.98, -.48), X(-.56, -.80), X(0, -.90), X(.56, -.80), X(.98, -.48), X(1.06, .0), X(.92, .42)], True), c)
        if g.detail > .3:
            n = shade(c, -.34)
            for y in (.10, -.16, -.42):
                for u in ((-.62, .06, .70) if w > .28 else (0,)):
                    g.line([X(u - .12, y + .07), X(u + .10, y - .07)], g.width * .5, n)
            for u, y in ((-.74, -.56), (-.34, -.74), (.34, -.74), (.74, -.56)):
                if w > .28:
                    g.line([X(u, y), X(u * 1.10, y - .09)], g.width * .5, n)
    if day:
        x, y = cam
        for d in (-1, 1):
            g.path(smooth_path([(x, y), (x + d * S.r * .20, y - S.r * .08), (x + d * S.r * .24, y + S.r * .08)], True), day, width=g.width * .6, shade_k=0)
            g.line([(x, y), (x + d * S.r * .10, y + S.r * .24)], S.r * .05, day)
        g.ellipse(x, y, S.r * .06, S.r * .06, day, width=g.width * .6, shade_k=0)


# ---------------------------------------------------------------- ô
def _o(g, S, at, c, can, moc=True, L=.36):
    """Ô cụp theo trục at(d, w): d = 0 ở cổ cán, đi xuống mũi; w: bề ngang, dương là phía trước. L: chiều dài phần vải."""
    D.day(g, S, [at(-.075), at(.010)], .014, can)
    if moc:
        D.day(g, S, [at(-.070), at(-.096, .010), at(-.094, .034), at(-.070, .040)], .014, can, True)
    g.path(smooth_path([at(0, -.011), at(.05, -.024), at(L * .55, -.027), at(L * .90, -.010), at(L, -.004), at(L, .004), at(L * .90, .010), at(L * .55, .027), at(.05, .024), at(0, .011)], True), c)
    D.day(g, S, [at(L - .006), at(L + .030)], .009, '#9aa0a4')
    if g.detail > .3:
        for w in (-.009, .010):
            g.curve([at(.012, w * .7), at(L * .5, w * 1.2), at(L * .88, w * .4)], g.width * .55, shade(c, .42))
        g.line([at(L * .40, -.026), at(L * .40, .026)], S.h * .010, shade(c, .26))


def _truc(S, m, goc):
    """Trục từ điểm m đi xuống, ngả goc độ về phía sau (âm: ra trước)."""
    r = math.radians(goc)
    u = -S.f * math.sin(r), math.cos(r)
    n = S.f * math.cos(r), math.sin(r)
    return lambda d, w=0.: (m[0] + (u[0] * d + n[0] * w) * S.h, m[1] + (u[1] * d + n[1] * w) * S.h)


def _nga(S, m, goc, ra, L=.39):
    """Góc ngả để mũi ô không lún sàn: thấp quá thì ngả thêm về phía ra (1 sau, -1 trước)."""
    k = clamp((S.y - m[1]) / S.h / L - .03, .10, 1.)
    can = math.degrees(math.acos(k))
    return goc if abs(goc) >= can else ra * can


def o_kep(g, S, side='n', c='#4b4a5e', can='#a06a38'):
    """Ô cụp dựng đứng kẹp dưới nách: móc cán nhô trước ngực, thân ô ép dọc sườn xuống đùi, cánh tay khép đè lên, bàn tay nắm cổ cán. Lớp hat."""
    m = S.trunk(.60, .012)
    _o(g, S, _truc(S, m, _nga(S, m, 10 + 6 * D.ngoi(S), 1)), c, can)


def o_moc(g, S, side='f', c='#2c2b38', can='#a06a38', q=.62):
    """Ô cụp treo bằng móc cán trên cẳng tay gập, buông thẳng xuống theo trọng lực; tay hạ thấp thì mũi ô tì sàn, ngả ra trước. Lớp far_arm khi treo tay xa."""
    e, h = S.pts['el_' + side], S.pts['ha_' + side]
    m = lerp(e[0], h[0], q), lerp(e[1], h[1], q) + S.h * .078
    at = _truc(S, m, _nga(S, m, 2.5 * math.sin(g.t * 1.6 + S.x * .01), -1))
    _o(g, S, at, c, can, moc=False)
    D.day(g, S, [at(-.075), at(-.098, -.006), at(-.110, -.024), at(-.098, -.044), at(-.076, -.046)], .014, can, True)


# ---------------------------------------------------------------- ba kiểu khăn vai
def _chop_vai(S, side, t, truoc, sau_):
    """Hai điểm mép dưới của phần vải trùm đầu vai, ở độ dài t dọc cánh tay trên."""
    a, e = S.pts['sh_' + side], S.pts['el_' + side]
    d = math.dist(a, e) or 1.
    u = (e[0] - a[0]) / d, (e[1] - a[1]) / d
    n = u[1] * S.f, -u[0] * S.f          # pháp tuyến ra trước khi tay buông
    p = a[0] + u[0] * d * t, a[1] + u[1] * d * t
    return (p[0] + n[0] * truoc * S.h, p[1] + n[1] * truoc * S.h), (p[0] - n[0] * sau_ * S.h, p[1] - n[1] * sau_ * S.h)


def khan_cheo(g, S, c='#d9b45a', lop='than', dai=.42, tua='#b98f3c'):
    """Tấm vải choàng chéo: phủ vai gần, vắt qua ngực xuống hông bên kia, đuôi dài buông sau lưng. Tay để hở.

    lop='duoi' ở lớp back (đuôi sau lưng), 'than' ở lớp hat (vạt chéo trước ngực), 'vai' ở lớp over (chỏm vải trên đầu vai)."""
    q = A.quay(S)
    if lop == 'duoi':
        sw = (math.sin(g.t * 1.3 + S.x * .01) * .008) * S.h
        a, b = S.trunk(.98, -.020), S.trunk(.92, -.074)
        y = min(a[1] + dai * S.h, S.y - S.h * .030)
        x = min(b[0] * S.f, S.trunk(.15, -.075)[0] * S.f) * S.f
        w = lambda k_, d: (x - S.f * (d - .008) * S.h + sw * k_, lerp(b[1], y, k_))
        pts = [a, b, w(.35, .012), w(.70, .026), w(1., .034), w(1.02, .004), w(1., -.034), w(.6, -.040), S.trunk(.5, -.01)]
        g.path(smooth_path(pts, True), shade(c, -.10))
        for i in range(6):
            p = lerp(pts[4][0], pts[6][0], i / 5), lerp(pts[4][1], pts[6][1], i / 5) + S.h * .004
            g.line([p, (p[0] + sw * .3, min(S.y - 1, p[1] + S.h * .024))], g.width * 1.1, tua)
        if g.detail > .3:
            g.curve([w(.25, .000), w(.6, .006), w(.95, .014)], g.width * .55, shade(c, -.40))
        return
    if lop == 'than':
        pts = [S.trunk(1.07, -.036), S.trunk(.97, -.068 * q), S.trunk(.80, -.074 * q), S.trunk(.56, -.050 * q), S.trunk(.30, .012), S.trunk(.12, .066 * q), S.trunk(.27, .078 * q), S.trunk(.52, .064 * q), S.trunk(.78, .034), S.trunk(.96, .016), S.trunk(1.08, .004)]
        g.path(smooth_path(pts, True), c, shade_k=.10)
        if g.detail > .28:
            n = shade(c, -.40)
            for a, b, d, e in ((.96, -.026, .56, .034), (.90, -.044, .40, .040), (.80, -.056, .28, .044)):      # nếp gom ở vai, tỏa xuống hông xa
                g.curve([S.trunk(a, b * q), S.trunk((a + d) / 2 - .02, (b + e) / 2 * q - .006), S.trunk(d, e * q)], g.width * .6, n)
        return
    t1, s1 = _chop_vai(S, 'n', .40, .036, .046)       # mép dưới loe ra như vải rủ, không bó thành ống tay
    t2, s2 = _chop_vai(S, 'n', .12, .034, .040)
    m = (t1[0] + s1[0]) / 2, (t1[1] + s1[1]) / 2 + S.h * .004
    g.path(smooth_path([S.trunk(1.06, -.024), s2, s1, m, t1, t2, S.trunk(1.02, .004)], True), c, outline=False, shade_k=0)
    g.curve([S.trunk(1.05, -.034), s2, s1, m, t1, t2], g.width)
    if g.detail > .3:
        for p in (.22, .60):
            g.curve([S.trunk(1.02, -.014), (lerp(s2[0], t2[0], p), lerp(s2[1], t2[1], p)), (lerp(s1[0], t1[0], p), lerp(s1[1], t1[1], p) - S.h * .006)], g.width * .55, shade(c, -.40))


def chan_phu(g, S, c='#c9a77c', lop='sau', dai=.24, vien='#8a5238', soc='#efe0c0'):
    """Chăn khoác từ hai vai xuống quá gối, mở cổ và ngực, sọc ngang gần mép. lop='sau' ở lớp back, 'vai' ở lớp over (đè cánh tay trên, chừa bàn tay)."""
    S.p.setdefault('_t', g.t)
    q = A.quay(S)
    if lop == 'sau':
        ta = A.Ta(S, [(1.02, .060, .040), (.86, .100, .074), (.50, .112, .092), (.18, .116, .100)], dai, .112, .138, .122)
        g.path(ta.path, shade(c, -.16))
        return
    ta = A.Ta(S, [(.10, .05, .05)], dai, .108, .134, .06)
    mep = [S.trunk(1.05, -.012), S.trunk(.90, -.010), S.trunk(.62, .004), S.trunk(.30, .004), *ta.doc(.40, .12, 1., 4)]
    lung = [*ta.doc(-.02, .10, 1., 4)[::-1], S.trunk(.16, -.116 * q), S.trunk(.52, -.114 * q), S.trunk(.84, -.098 * q), S.trunk(1.02, -.060)]
    p = smooth_path(mep + lung, True)
    g.path(p, c, shade_k=.14)
    with g.clip(p):
        for d, w, m in ((.93, .030, vien), (.80, .012, soc), (.72, .012, vien)):
            g.line([ta.tai(ta.L * d, -.3), ta.tai(ta.L * d, .6)], S.h * w, m, cap='butt')
    g.c.drawPath(p, g.stroke_paint(INK, g.width))
    if g.detail > .3:
        n = shade(c, -.38)
        g.curve([S.trunk(.96, -.030), S.trunk(.60, -.040), S.trunk(.20, -.044), ta.tai(ta.L * .62, .18)], g.width * .6, n)
        g.curve([S.trunk(.90, -.066 * q), S.trunk(.55, -.082 * q), S.trunk(.20, -.084 * q)], g.width * .5, n)


def vong_oc(g, S, c='#f6efe0', n=6, r=.036, sau_=.36):
    """Vòng vỏ ốc to đeo cổ: từng vỏ hình giọt có khía, đủ lớn để đọc được từ xa. Lớp over, sau khăn."""
    a, m, b = S.trunk(1.0, -.020), S.trunk(1 - sau_, .030), S.trunk(1.0, .062)
    pts = []
    for i in range(n):
        t = i / (n - 1)
        pts.append(((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * (2 * m[0] - (a[0] + b[0]) / 2) + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * (2 * m[1] - (a[1] + b[1]) / 2) + t * t * b[1]))
    g.curve(pts, g.width * .6, '#6b4a2c')
    for i, p in enumerate(pts):
        j, k = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]
        goc = math.degrees(math.atan2(k[1] - j[1], k[0] - j[0]))
        to = r * (1.25 if i == n // 2 else 1.) * S.h
        with g.at(*p, rot=goc):
            g.path(smooth_path([(-to * .46, -to * .30), (0, -to * .55), (to * .46, -to * .30), (to * .40, to * .50), (0, to * .95), (-to * .40, to * .50)], True), c if i % 2 else shade(c, -.10), width=g.width * .5, shade_k=0)
            if g.detail > .4:
                g.line([(0, -to * .2), (0, to * .6)], g.width * .45, '#a8866a')


def _va(g, S, u, v, r, c, goc=0.):
    """Miếng vá vuông mạng chỉ thô hai cạnh."""
    r *= S.h
    with g.at(*S.trunk(u, v), rot=goc * S.f):
        g.poly([(-r, -r), (r, -r * .9), (r * .9, r), (-r * .9, r * .9)], c, width=g.width * .7, shade_k=0)
        if g.detail > .3:
            for d in (-.5, .1, .7):
                for x in (-1, 1):
                    g.line([(x * r * .74, r * d), (x * r * 1.18, r * d)], g.width * .42, '#e6dcc6')


def khan_tam_giac(g, S, c='#a58a72', lop='truoc', tua='#7d6a5c'):
    """Khăn len tam giác: chóp nhọn ôm lưng rủ tới hông, hai vạt bắt chéo trước ngực rồi giắt ra sau eo. Hai cánh tay để hở.

    lop='sau' ở lớp back, 'truoc' ở lớp hat, 'vai' ở lớp over."""
    q = A.quay(S)
    if lop == 'sau':
        b, d, x = S.trunk(.92, -.074 * q), S.trunk(.42, -.092), S.trunk(-.10, -.100)
        for i in range(7):
            t = (i + .5) / 7
            p = (1 - t) ** 2 * b[0] + 2 * t * (1 - t) * d[0] + t * t * x[0], (1 - t) ** 2 * b[1] + 2 * t * (1 - t) * d[1] + t * t * x[1]
            g.line([p, (p[0] - S.f * S.h * .016, p[1] + S.h * .020)], g.width * 1.2, tua)
        g.path(smooth_path([S.trunk(1.04, -.020), b, d, x, S.trunk(.06, -.050), S.trunk(.5, .0)], True), shade(c, -.10))
        return
    if lop == 'truoc':
        # vạt dưới (từ vai xa) rồi vạt trên (từ vai gần), bắt chéo ở ngực
        g.path(smooth_path([S.trunk(1.06, .040), S.trunk(.94, .072 * q), S.trunk(.66, .062), S.trunk(.36, -.010 * q), S.trunk(.16, -.066 * q), S.trunk(.40, -.070 * q), S.trunk(.66, -.024), S.trunk(.94, .010)], True), shade(c, -.16), shade_k=.08)
        g.path(smooth_path([S.trunk(1.08, -.034), S.trunk(.97, -.070 * q), S.trunk(.74, -.070 * q), S.trunk(.48, -.010), S.trunk(.18, .066 * q), S.trunk(.42, .078 * q), S.trunk(.68, .056), S.trunk(.97, .000)], True), c, shade_k=.08)
        if g.detail > .3:
            for w in (-.018, .010):      # gân đan chạy dọc vạt trên
                g.curve([S.trunk(.92, -.036 * q + w * .6), S.trunk(.62, .010 + w), S.trunk(.34, .056 * q + w * .5)], g.width * .55, shade(c, -.34))
        _va(g, S, .58, .034, .024, '#b9704e', 24)
        return
    t1, s1 = _chop_vai(S, 'n', .30, .026, .032)
    t2, s2 = _chop_vai(S, 'n', .08, .034, .038)
    m = (t1[0] + s1[0]) / 2, (t1[1] + s1[1]) / 2 + S.h * .006
    g.path(smooth_path([S.trunk(1.06, -.028), s2, s1, m, t1, t2, S.trunk(1.03, -.002)], True), c, outline=False, shade_k=0)
    g.curve([S.trunk(1.05, -.036), s2, s1, m, t1, t2], g.width)
    if g.detail > .3:
        g.curve([(lerp(s1[0], s2[0], .25), lerp(s1[1], s2[1], .25)), (m[0], m[1] - S.h * .012), (lerp(t1[0], t2[0], .25), lerp(t1[1], t2[1], .25))], g.width * .6, tua)


# ---------------------------------------------------------------- tóc, râu, mũ
def toc_sau_vai(g, S, c='#1b171c', dai=1.75, lop='sau'):
    """Tóc thẳng dài vén hết ra sau vai, chừa trống cằm và cổ. lop='nen' ở lớp back (tóc thấy hai bên cổ khi nhìn chính diện), 'sau' ở lớp hair_back (mảng phủ lưng)."""
    k = A.sau(S)
    ng = clamp(abs(S.p['yaw']) / .5)
    sw = math.sin(g.t * 1.1 + S.x * .01) * .05
    if lop == 'nen':
        if ng > .95:
            return
        f = lerp(1.02, .10, ng)
        g.path(smooth_path([S.skull(-k * f, .30), S.skull(k * .3, .9), S.skull(k * 1.04, .30), S.skull(k * 1.08, -.70), S.skull(k * 1.0, -dai), S.skull(0, -dai * .96), S.skull(-k * f * .96, -dai), S.skull(-k * f * 1.04, -.70)], True), c, shade_k=.2)
        return
    m = lerp(.72, .34, ng)          # mép trước của mảng tóc, luôn nằm sau tai
    g.path(smooth_path([S.skull(-k * .30, .92), S.skull(k * .44, 1.08), S.skull(k * 1.06, .50), S.skull(k * 1.20, -.50), S.skull(k * (1.18 + sw), -dai * .72), S.skull(k * (1.02 + sw), -dai),
                        S.skull(k * (.62 + sw), -dai * .97), S.skull(k * (m + .12), -dai * .72), S.skull(k * (m + .02), -.92), S.skull(k * m, -.30), S.skull(k * .05, .30)], True), c, shade_k=.24)
    if g.detail > .35:
        for q in (.72, .96):
            g.curve([S.skull(k * q, -.5), S.skull(k * (q + .06), -dai * .6), S.skull(k * (q + sw), -dai * .9)], g.width * .6, shade(c, .30))


def ria_hai(g, S, c='#e2ded4', w=1., ru=1.):
    """Ria bạc hai nhánh: tách ở nhân trung, vòng ngoài hai khóe miệng rồi rủ xuống, không đè đường môi."""
    for s in (-1, 1):
        if S.face(s * 30 * w, -40)[1] < -.02:
            continue
        a, b, m, e = [S.face(s * lon * w, lat, o)[0] for lon, lat, o in ((5, -25, 1.03), (20, -28, 1.04), (33, -42, 1.05), (35, -42 - 30 * ru, 1.08))]
        g.limb([a, b, m, e], S.r * .085, S.r * .030, c, outline=False, shade_k=0)
        g.curve([a, b, m, e], g.width * .35, shade(c, -.35), .6)


def mu_ca(g, S, c='#54606a'):
    """Mũ vải mềm trơn của ca trực hư cấu: chóp và vành xoay cùng một góc, cùng chiều mặt quay."""
    f, r = S.f, S.r
    with g.at(*S.skull(0, .50), rot=S.roll - 6 * f):
        X = lambda x, y: (f * x * r, y * r)
        g.path(smooth_path([X(-.95, .02), X(-1.00, -.34), X(-.78, -.62), X(-.10, -.72), X(.66, -.60), X(1.02, -.36), X(.95, .02)], True), c)
        g.path(smooth_path([X(-.98, .08), X(-.99, -.16), X(-.3, -.27), X(.4, -.27), X(.99, -.16), X(.98, .08), X(.4, -.02), X(-.4, -.02)], True), shade(c, .12))
        if g.detail > .35:
            g.curve([X(-.70, -.50), X(-.05, -.44), X(.72, -.46)], g.width * .6, shade(c, -.35))
