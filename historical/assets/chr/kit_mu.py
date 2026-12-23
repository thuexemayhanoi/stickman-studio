"""Mũ, khăn, tóc, râu, đồ trên mặt cho nhóm nhân vật mở rộng. Bám S.skull / S.face; vành mũ luôn nằm trên chân mày."""
import math

from ...core import parts as P
from ...core.draw import INK, clamp, lerp, shade, smooth_path
from .kit_ao import khung, sau


def _soi(g, S, pts, w, c):
    g.curve(pts, w + g.width * 1.3, INK)
    g.curve(pts, w, c)


# ---------------------------------------------------------------- mũ và khăn thời cổ
def mu_cao(g, S, c='#24212a', cao=1.25, w=.50, dai='#7d3b2f', nga=0., y=.62):
    """Mũ cao của kẻ sĩ (thiết vân quan): ống dẹt dựng đứng, loe nhẹ ở đỉnh, dải buộc dưới cằm."""
    P.cap_hair(g, S, '#1f1b1c', line=52, back=-.12)
    for lon in (-70, 70):
        p, vis = S.face(lon, 24, 1.02)
        if vis > .05:
            g.curve([p, S.face(lon * .92, -30, 1.02)[0], S.skull(.12 * S.p['yaw'], -1.12)], S.r * .07 + g.width * .6, dai)
    with g.at(*S.skull(-.06 * S.p['yaw'], y), rot=S.roll + nga * S.f):
        r, s = S.r, S.f
        g.poly([(-r * w, r * .06), (-r * w * .92, -r * cao * .5), (-r * w * 1.22, -r * cao), (r * w * .95, -r * cao * 1.08), (r * w * .86, -r * cao * .5), (r * w, r * .06)], c)
        if g.detail > .3:
            for q in (-.35, .30):
                g.line([(r * w * q, 0), (r * w * q * 1.1, -r * cao * .98)], g.width * .55, shade(c, .35))
        g.rect(-r * w * 1.10, -r * .10, r * w * 2.2, r * .20, dai, r=2, width=g.width * .8)


def bui_lech(g, S, c='#1f1a1b', buoc='#a4483a', x=.30, y=1.16, r=.32, line=52):
    """Tóc vấn lên, búi lệch một bên đỉnh đầu, buộc dây vải: lính và dân thời Tần."""
    P.cap_hair(g, S, c, line=line, back=-.20)
    k = sau(S)
    q = S.skull(-k * x, y)
    g.ellipse(*q, S.r * r, S.r * r * .95, c, rot=S.roll)
    a, b = S.skull(-k * (x - r * .85), y - r * .55), S.skull(-k * (x + r * .55), y - r * .95)
    _soi(g, S, [a, b], S.r * .10, buoc)
    if g.detail > .4:
        g.curve([S.skull(-k * (x - .1), y + .12), S.skull(-k * x, y), S.skull(-k * (x + .12), y + .10)], g.width * .55, shade(c, .3))


def khan_chit(g, S, c='#8b5a3c', bui=True, line=44, x=.24):
    """Khăn chít kín tóc, thắt nút sau gáy; bên trong là búi tóc lệch đội khăn nhô lên."""
    k = sau(S)
    if bui:
        g.ellipse(*S.skull(-k * x, 1.10), S.r * .30, S.r * .30, c, rot=S.roll)
    P.head_cloth(g, S, c, line=line, knot=True)


def khan_dau_riu(g, S, c='#6d3f2c', line=40, toc='#1f1a19'):
    """Khăn đầu rìu: vấn quanh trán, thắt nút phía trước, hai mỏ khăn chĩa lên như lưỡi rìu; đỉnh tóc để hở, búi nhỏ."""
    P.cap_hair(g, S, toc, line=54, back=-.16)
    k = sau(S)
    g.ellipse(*S.skull(k * .30, 1.10), S.r * .24, S.r * .20, toc, rot=S.roll)
    pts = [S.face(a, line - abs(a) * .24, 1.05)[0] for a in (-84, -48, 0, 48, 84)]
    _soi(g, S, pts, S.r * .25, c)
    q = S.face(16, line + 6, 1.08)[0]
    for dx, dy, w in ((.34, .62, .20), (-.20, .56, .18)):
        e = q[0] + S.f * S.r * dx, q[1] - S.r * dy
        g.poly([(q[0] - S.f * S.r * w * .5, q[1]), (e[0] - S.f * S.r * .10, e[1]), (e[0] + S.f * S.r * .12, e[1] + S.r * .10), (q[0] + S.f * S.r * w * .5, q[1] + S.r * .06)], c, smooth=True)
    g.ellipse(*q, S.r * .15, S.r * .13, shade(c, .12))


def mu_da_mem(g, S, c='#6f4b30', chop=.62, vanh='#d8c9a4', nhon=0., tai=False, y=.40):
    """Mũ mềm viền lông: chóp tròn hoặc nhọn, vành lông dày ôm trán. tai: hai vạt che tai buông xuống."""
    k = sau(S)
    if tai:
        for lon in (-82, 82):
            q, vis = S.face(lon, -8, 1.05)
            if vis > -.15:
                g.limb([S.face(lon, 22, 1.05)[0], q, (q[0] - S.f * S.r * .04, q[1] + S.r * .52)], S.r * .42, S.r * .30, vanh)
    W = S.b['wide'] * 1.08
    top = S.skull(k * .10 * nhon, 1.05 + chop * (.45 + nhon))
    g.path(smooth_path([S.skull(-W, y), S.skull(-W * .80, .98), S.skull(-W * (.34 - .16 * nhon), 1.02 + chop * .36), top, S.skull(W * (.34 - .16 * nhon), 1.02 + chop * .36), S.skull(W * .80, .98), S.skull(W, y)], True), c, shade_k=.2)
    if g.detail > .35:
        g.curve([S.skull(0, y + .1), S.skull(.02, 1.), top], g.width * .55, shade(c, -.38))
    pts = [S.skull(-W * 1.05, y + .02), S.skull(-W * .5, y + .15), S.skull(0, y + .19), S.skull(W * .5, y + .15), S.skull(W * 1.05, y + .02)]
    _soi(g, S, pts, S.r * .36, vanh)
    if g.detail > .35:
        for i in range(9):
            q = lerp(-1.05, 1.05, (i + .5) / 9)
            a, b = S.skull(W * q, y + .30 - .16 * q * q), S.skull(W * q * 1.04, y - .02 - .10 * q * q)
            g.line([a, b], g.width * .5, shade(vanh, -.32))


def khan_dong(g, S, c='#d9cfb8', lop=3, day=.30, duoi=.9, duoi_truoc=False, line=40):
    """Khăn đóng nhiều lớp quấn quanh đầu (turban), một đuôi khăn buông sau gáy hoặc trước vai."""
    k = sau(S)
    if duoi:
        x = -k * .5 if duoi_truoc else k * .92
        a = S.skull(x, .15)
        g.limb([a, S.skull(x * 1.18, -.40), S.skull(x * 1.10 + .03 * math.sin(g.t * 1.4), -duoi)], S.r * .24, S.r * .32, c)
    W = S.b['wide']
    g.path(smooth_path([S.skull(-W * .98, .36), S.skull(-W * .85, 1.05), S.skull(0, 1.34 + .08 * lop), S.skull(W * .85, 1.05), S.skull(W * .98, .36)], True), shade(c, -.10))
    for i in range(lop):
        y = .42 + i * day * .72
        w = W * (1.16 - .10 * i)
        lech = .10 * (1 if i % 2 else -1)
        _soi(g, S, [S.skull(-w, y + lech), S.skull(-w * .5, y + .15 + lech * .4), S.skull(0, y + .19), S.skull(w * .5, y + .15 - lech * .4), S.skull(w, y - lech)], S.r * day, shade(c, .05 * (i % 2)))
        if g.detail > .4:
            g.curve([S.skull(-w * .8, y + .12 + lech), S.skull(0, y + .24), S.skull(w * .8, y + .12 - lech)], g.width * .5, shade(c, -.30))


def khan_xep(g, S, c='#26242e', toc='#1f1a19', lop=5, y=.34, cao=.50):
    """Khăn xếp (khăn đóng) Việt Nam: vành nhiều nếp chồng đều, giữa trán nếp chữ nhân, để hở đỉnh đầu."""
    k = sau(S)
    W = S.b['wide']
    fx = -k * min(.62, abs(S.p['yaw']) * .75)
    g.path(smooth_path([S.skull(-W * .90, y + cao * .7), S.skull(-W * .55, y + cao + .34), S.skull(W * .55, y + cao + .34), S.skull(W * .90, y + cao * .7)], True), toc)
    for i in range(lop):
        yy = y + cao * i / (lop - 1)
        w = W * (1.05 + .035 * i)
        _soi(g, S, [S.skull(-w, yy - .08), S.skull((fx - w) / 2, yy + .02), S.skull(fx, yy + .16), S.skull((fx + w) / 2, yy + .02), S.skull(w, yy - .08)], S.r * cao / lop * 1.35, shade(c, .10 if i % 2 else .02))


def khan_sa_mac(g, S, c='#2f416e', ha=True):
    """Khăn chàm của người dẫn đường sa mạc: quấn dày trên đầu, một vòng kéo xuống dưới cằm, phủ cổ vai; chừa mặt để còn nói."""
    k = sau(S)
    a = [S.trunk(1.05, -.070), S.trunk(.98, -.085), S.trunk(.84, -.030), S.trunk(.82, .030), S.trunk(.96, .080), S.trunk(1.06, .066)]
    g.path(smooth_path([*a, S.skull(.30, -.86), S.skull(-.30, -.86)], True), c)
    g.path(P._hole([S.skull(k * 1.16, .10), S.skull(k * .96, .82), S.skull(0, 1.16), S.skull(-k * .92, .72), S.skull(-k * 1.04, .06), S.skull(-k * .86, -.74), S.skull(0, -1.36), S.skull(k * .92, -.90)],
                   [S.face(x, y, 1.)[0] for x, y in ((0, 36), (34, 28), (50, 4), (44, -30), (22, -50), (0, -55), (-22, -50), (-44, -30), (-50, 4), (-34, 28))]), c)
    khan_dong(g, S, c, lop=3, day=.32, duoi=0)
    if g.detail > .35:
        g.curve([S.skull(-.74, -.62), S.skull(-.2, -1.18), S.skull(.6, -.92)], g.width * .6, shade(c, .30))
        g.curve([S.trunk(1.02, -.06), S.trunk(.92, .0), S.trunk(1.0, .06)], g.width * .6, shade(c, .28))


def mu_non_da(g, S, c='#8a5a3a', cao=1.05, vanh='#d9c39a', nga=-8, y=.46):
    """Mũ nỉ chóp nhọn vành hất của lái buôn Con đường tơ lụa."""
    with g.at(*S.skull(0, y), rot=S.roll + nga * S.f):
        r, s = S.r, S.f
        g.poly([(-r * .92, -r * .05), (-r * .70, -r * .62), (-r * .26 - s * r * .06, -r * (.62 + cao * .6)), (-s * r * .16, -r * (.70 + cao)), (r * .20 - s * r * .06, -r * (.62 + cao * .6)), (r * .66, -r * .62), (r * .92, -r * .05)], c, smooth=True)
        if g.detail > .35:
            g.curve([(0, -r * .1), (-s * r * .03, -r * .8), (-s * r * .15, -r * (.62 + cao))], g.width * .55, shade(c, -.38))
        g.poly([(-r * 1.06, -r * .02), (-r * 1.22, -r * .44), (-r * .60, -r * .30), (-r * .15, -r * .62), (r * .42, -r * .28), (r * 1.20, -r * .46), (r * 1.06, -r * .02), (0, r * .14)], vanh, smooth=True)


def mu_coif(g, S, c='#e9e2d0', day=True, line=44):
    """Mũ vải ôm đầu buộc dưới cằm (coif) của châu Âu trung cổ."""
    P.cap_hair(g, S, c, line=line, back=-.42, volume=1.08)
    k = sau(S)
    if g.detail > .3:
        g.curve([S.skull(-k * .4, .98), S.skull(k * .3, 1.04), S.skull(k * .95, .35)], g.width * .55, shade(c, -.28))
    if day:
        for lon in (-66, 66):
            p, vis = S.face(lon, 0, 1.03)
            if vis > .05:
                day3 = [p, S.face(lon * .92, -34, 1.03)[0], S.skull(-sau(S) * .10, -1.12)]
                g.curve(day3, S.r * .05 + g.width * 1.2, INK)
                g.curve(day3, S.r * .05, c)


def khan_trum(g, S, c='#efe9dc', phu=.0, chop=1.16, tran=45, cam=-60, mo=0., duoi=False, rong=1.12, vien=None):
    """Khăn trùm kín đầu chừa mặt. Quay nghiêng thì ô mặt mở rộng và mép trước thu lại, mũi và mắt không bị che.

    phu: phủ xuống vai (H). mo: gấp mỏ nhọn giữa trán (khăn mỏ quạ). duoi: hai đuôi buộc sau gáy. vien: màu nét mép."""
    k = sau(S)
    ng = clamp((abs(S.p['yaw']) - .30) / .60)
    W, L, m = S.b['wide'], S.b['long'], 1 + .42 * ng
    if duoi:
        x, y = S.skull(k * .70, -.72)
        for dx, d in ((.50, .70), (.24, .92)):
            g.limb([(x, y), (x + k * S.f * S.r * dx * .8, y + S.r * d * .5), (x + k * S.f * S.r * dx, y + S.r * d)], S.r * .20, S.r * .30, c)
    t = -k * lerp(rong, .80, ng) * W
    outer = [S.skull(.10 * S.p['yaw'] - k * mo * .16, chop * L), S.skull(t * .80, .84), S.skull(t, .10), S.skull(t * .90, -.62), S.skull(-k * .40, -1.22), S.skull(k * .30, -1.24), S.skull(k * 1.0 * W, -.86), S.skull(k * 1.18 * W, -.10), S.skull(k * 1.0 * W, .74)]
    inner = [S.face(lon * m, lat, 1.02)[0] for lon, lat in ((0, tran + mo * 14), (24, tran - 9 - mo * 6), (47, 12), (48, -22), (26, cam + 14), (0, cam), (-26, cam + 14), (-48, -22), (-47, 12), (-24, tran - 9 - mo * 6))]
    if phu:
        a, b = S.trunk(1.05, -.060), S.trunk(1.05, .066)
        y = S.pts['chest'][1] + phu * S.h
        g.poly([a, S.trunk(.98, -.100), (S.trunk(.8, -.112)[0], y), (S.trunk(.8, .0)[0], y + S.h * .024), (S.trunk(.8, .112)[0], y - S.h * .008), S.trunk(.98, .102), b, S.trunk(1.09, .004)], c, smooth=True)
    g.path(P._hole(outer, inner), c, shade_k=.2)
    if g.detail > .35:
        g.curve([S.skull(-k * .30, 1.04 * chop * .9), S.skull(k * .48, .88), S.skull(k * .98, .10)], g.width * .7, shade(c, .22))
    if vien:
        g.curve([inner[i] for i in (7, 8, 9, 0, 1, 2, 3)], g.width * 1.1, vien)


def khan_lup(g, S, c='#efe9dc', phu=.13):
    """Khăn lúp trùm đầu rủ xuống vai, chừa mặt, có dải quấn cằm: đàn bà châu Âu trung cổ."""
    khan_trum(g, S, c, phu=phu)
    k = sau(S)
    g.path(smooth_path([S.skull(-k * .60, .92), S.skull(-k * .10, 1.22), S.skull(k * .70, 1.10), S.skull(k * 1.20, .40), S.skull(k * 1.36, -.60), S.skull(k * 1.30, -1.40), S.skull(k * .92, -1.30), S.skull(k * .84, -.30), S.skull(k * .56, .50), S.skull(0, .86)], True), shade(c, .06))


def non(g, S, c='#d8c08a', w=1.72, h=.92, y=.44, up=8, me=False, quai='#6b4a34', chop=.0):
    """Nón lá; me=True: nón mê, vành sờn, thủng một mảng."""
    if quai:
        P.chin_strap(g, S, quai, w=.040, y=.36)
    with g.at(*S.skull(-.02, y), rot=S.roll - S.f * up):
        r = S.r
        rim = [(-r * w, r * .10), (-r * w * .5, r * .25), (0, r * .28), (r * w * .5, r * .25), (r * w, r * .10)]
        if me:
            rnd = g.rng('nón')
            rim = []
            for i in range(15):
                q = lerp(-1, 1, i / 14)
                rim.append((r * w * q * (1 - .05 * (i % 2)), r * (.10 + .18 * (1 - q * q)) + r * (.10 if i % 2 else -.03) * rnd.uniform(.5, 1.2)))
        g.poly([(0, -r * h - r * .25), *rim[::-1]], c)
        if g.detail > .35:
            for k in (.35, .62, .85):
                g.curve([(-r * w * k, r * .10 - r * (h + .33) * (1 - k)), (0, r * .20 - r * (h + .33) * (1 - k)), (r * w * k, r * .10 - r * (h + .33) * (1 - k))], g.width * .45, shade(c, -.36))
        if me:
            g.poly([(-r * .62, -r * .20), (-r * .30, -r * .42), (-r * .16, -r * .22), (-r * .44, -r * .04)], shade(c, -.62), width=g.width * .5)
            for q in (.5, .7, .86):
                g.line([(r * w * q, r * .06), (r * w * q * 1.05, r * .34)], g.width * .8, shade(c, -.25))


def khan_vuong(g, S, c='#6c7f96', dom=None, line=46, nut='cam'):
    """Khăn vuông gấp chéo trùm đầu, buộc dưới cằm."""
    k = sau(S)
    P.kerchief(g, S, c, line=line, puff=.05, knot='', dots=dom)
    for lon in (-72, 72):
        a, vis = S.face(lon, 14, 1.05)
        if vis > .0:
            g.limb([a, S.face(lon * .93, -26, 1.06)[0], S.skull(.12 * S.p['yaw'], -1.10)], S.r * .30, S.r * .14, c)
    g.poly([S.skull(k * .70, .10), S.skull(k * 1.10, -.10), S.skull(k * 1.26, -1.00), S.skull(k * .60, -.86)], c, smooth=True)
    q = S.skull(.14 * S.p['yaw'], -1.16)
    for s in (-1, 1):
        g.limb([q, (q[0] + s * S.r * .16, q[1] + S.r * .16), (q[0] + s * S.r * .24, q[1] + S.r * .40)], S.r * .15, S.r * .20, c)


def khan_ran(g, S, c='#efe9dc', ke='#3b3a40', kieu='co', dai=.20):
    """Khăn rằn kẻ ô. kieu: 'co' quấn cổ, 'dau' vấn đầu."""
    if kieu == 'dau':
        k = sau(S)
        a = S.skull(k * .95, .20)
        g.limb([a, S.skull(k * 1.22, -.24), S.skull(k * 1.16, -.86)], S.r * .30, S.r * .36, c)
        P.cap_hair(g, S, c, line=46, back=-.05, volume=1.12)
        if g.detail > .25:
            for lat in (52, 66, 80):
                g.curve([S.face(x, lat, 1.10)[0] for x in (-75, -40, 0, 40, 75)], g.width * .7, ke)
            for x in (-60, -30, 0, 30, 60):
                g.line([S.face(x, 48, 1.10)[0], S.face(x, 80, 1.10)[0]], g.width * .7, ke)
        return
    P.muffler(g, S, c, wraps=2, tail=dai, w=.050)
    if g.detail > .2:
        for u in (1.09, 1.05, 1.01, .965):
            g.curve([S.trunk(u, -.044), S.trunk(u - .035, .006), S.trunk(u, .052)], g.width * .55, ke)
        for v in (-.03, -.01, .012, .034):
            g.line([S.trunk(1.09, v), S.trunk(.94, v)], g.width * .55, ke)


def beret(g, S, c='#2c2f3a', lech=.34, y=.60):
    """Mũ nồi: đĩa len bẹt trễ một bên, cái núm nhỏ."""
    k = sau(S)
    with g.at(*S.skull(0, y), rot=S.roll):
        r, s = S.r, S.f * k
        g.poly([(-s * r * .92, r * .04), (-s * r * .96, -r * .26), (-s * r * .30, -r * .60), (s * r * .60, -r * .66), (s * r * (1.12 + lech), -r * .30), (s * r * (1.08 + lech), r * .10), (s * r * .84, r * .08), (0, -r * .02)], c, smooth=True)
        g.limb([(s * r * .05, -r * .60), (s * r * .05, -r * .68), (s * r * .10, -r * .76)], r * .09, r * .07, c)


def mu_thuy_thu(g, S, c='#f0ece0', vien='#26344f', dai=.9, tron=True):
    """Mũ thủy thủ: đĩa vải phẳng, đai sẫm không chữ, hai dải băng bay sau gáy."""
    k = sau(S)
    for i, L in enumerate((dai, dai * .84)):
        sw = .10 * math.sin(g.t * 2.2 + i)
        a = S.skull(k * .96, .40)
        g.limb([a, S.skull(k * (1.30 + sw), -.02), S.skull(k * (1.34 + i * .18 + sw), -L + .30)], S.r * .12, S.r * .16, vien)
    with g.at(*S.skull(0, .56), rot=S.roll - 4 * S.f):
        r = S.r
        g.ellipse(0, -r * .40, r * 1.22, r * .34, c)
        g.poly([(-r * .98, -r * .28), (-r * .95, r * .06), (0, r * .16), (r * .95, r * .06), (r * .98, -r * .28), (0, -r * .12)], vien, smooth=False)


def mu_vanh_sat(g, S, c='#5c6156', y=.50):
    """Mũ sắt vành rộng dẹt của người gác phòng không, không chữ không phù hiệu."""
    P.chin_strap(g, S, '#3b3128', w=.05, y=.34)
    with g.at(*S.skull(0, y), rot=S.roll - 5 * S.f):
        r = S.r
        g.poly([(-r * .98, -r * .04), (-r * .86, -r * .52), (-r * .34, -r * .78), (r * .34, -r * .78), (r * .86, -r * .52), (r * .98, -r * .04)], c, smooth=True)
        g.ellipse(0, 0, r * 1.52, r * .20, shade(c, .06))


def mu_la(g, S, c='#7f8a4a', y=.52):
    """Mũ lá cọ tự đan, vành lởm chởm."""
    with g.at(*S.skull(0, y), rot=S.roll + 4 * S.f):
        r = S.r
        g.poly([(-r * .9, 0), (-r * .8, -r * .62), (0, -r * .86), (r * .8, -r * .62), (r * .9, 0)], shade(c, -.06), smooth=True)
        rim = []
        for i in range(17):
            a = math.pi * i / 16
            rim.append((-math.cos(a) * r * (1.62 if i % 2 else 1.36), r * (.06 + .16 * math.sin(a)) + r * (.10 if i % 2 else 0)))
        g.poly([(-r * .92, -r * .10), *rim, (r * .92, -r * .10), (0, r * .06)], c)
        if g.detail > .35:
            for q in (-.6, -.2, .2, .6):
                g.line([(r * q, -r * .1), (r * q * .8, -r * .72)], g.width * .5, shade(c, -.34))


def mu_tai_gau(g, S, c='#8a5f44', trong='#d8b08c'):
    """Mũ len có hai tai gấu."""
    for x in (-.62, .62):
        g.ellipse(*S.skull(x, 1.12), S.r * .28, S.r * .28, c)
        g.ellipse(*S.skull(x, 1.12), S.r * .14, S.r * .14, trong, outline=False, shade_k=0)
    P.beanie(g, S, c, line=36, slump=0., rib=True)


# ---------------------------------------------------------------- tóc
def toc_xoa(g, S, c='#17141a', dai=2.2, w=.62, truoc=True, gio=0.):
    """Tóc dài buông quá vai, một lọn trước ngực. Tấm sau ở lớp hair_back; gọi toc_lon ở lớp hair cho lọn trước."""
    k = sau(S)
    sw = math.sin(g.t * 1.1 + S.x * .01) * .06 + gio
    g.path(smooth_path([S.skull(-k * .60, .80), S.skull(k * .40, 1.08), S.skull(k * 1.10, .50), S.skull(k * 1.24, -.60), S.skull(k * (1.20 + sw), -dai * .72), S.skull(k * (.98 + sw), -dai),
                        S.skull(k * (.30 + sw), -dai * .94), S.skull(-k * .30, -dai * .80), S.skull(-k * .62, -.90), S.skull(-k * .80, .1)], True), c, shade_k=.24)
    if g.detail > .35:
        for q in (.35, .75):
            g.curve([S.skull(k * q, -.8), S.skull(k * (q + .08), -dai * .6), S.skull(k * (q + sw), -dai * .9)], g.width * .6, shade(c, .30))


def toc_lon(g, S, c='#17141a', dai=1.7, w=.30, lon=-66):
    """Lọn tóc buông trước tai xuống ngực."""
    for a in (lon, -lon):
        p, vis = S.face(a, 24, 1.04)
        if vis > .1:
            q = S.face(a, -30, 1.10)[0]
            g.limb([p, q, (q[0] + (q[0] - p[0]) * .3, q[1] + S.r * (dai - .8))], S.r * w, S.r * w * .55, c)


def bim(g, S, c='#3a2a22', dai=1.4, w=.26, buoc='#b5523f', truoc=True, day=4, x=.80):
    """Hai bím tóc tết. Ngoái đầu thì bím phía khuất nằm sau. Đặt ở lớp hair."""
    k = sau(S)
    for s in (1, -1):
        a = S.skull(k * s * x, -.25)
        vis = S.face(-72 * s * k * (1 if S.f else 1), 0)[1]
        if s < 0 and abs(S.p['yaw']) > .8:
            continue
        sw = .06 * math.sin(g.t * 1.7 + s)
        pts = [a, S.skull(k * s * (x + .20), -.70), S.skull(k * s * (x + .16 + sw), -.25 - dai)]
        g.limb(pts, S.r * w * 1.1, S.r * w * .62, c)
        if g.detail > .35:
            for i in range(1, day):
                q = i / day
                m = lerp(pts[0][0], pts[2][0], q) + (pts[1][0] - lerp(pts[0][0], pts[2][0], .5)) * 4 * q * (1 - q) * .5, lerp(pts[0][1], pts[2][1], q)
                g.line([(m[0] - S.r * w * .4, m[1] - S.r * .05), (m[0] + S.r * w * .4, m[1] + S.r * .05)], g.width * .6, shade(c, -.45))
        e = pts[2]
        g.ellipse(e[0], e[1], S.r * .13, S.r * .10, buoc, width=g.width * .7)
        g.limb([e, (e[0], e[1] + S.r * .12), (e[0] + S.r * .03 * s, e[1] + S.r * .24)], S.r * .12, S.r * .05, c)


def vong_tet(g, S, c='#8a5f35', line=54):
    """Bím tết quấn thành vòng quanh đầu."""
    P.cap_hair(g, S, c, line=line, back=-.12)
    pts = [S.face(a, 48 - abs(a) * .10, 1.10)[0] for a in (-88, -58, -28, 0, 28, 58, 88)]
    _soi(g, S, pts, S.r * .25, shade(c, .08))
    if g.detail > .3:
        for a in range(-80, 81, 20):
            p, q = S.face(a - 5, 55 - abs(a) * .1, 1.12)[0], S.face(a + 6, 41 - abs(a) * .1, 1.08)[0]
            g.line([p, q], g.width * .6, shade(c, -.40))


def toc_bup(g, S, c='#2a2220', dai=.62, line=50, mai=0., ngo=None, cup=.10):
    """Tóc cắt ngắn ngang hàm (bob). mai > 0: mái bằng trước trán."""
    k = sau(S)
    for s in (1, -1):
        p, vis = S.face(-s * k * 74, 20, 1.06)
        if s > 0 or vis > .1:
            g.path(smooth_path([S.skull(k * s * .72, .55), S.skull(k * s * 1.12, .30), S.skull(k * s * (1.18 + cup), -dai * .7), S.skull(k * s * 1.0, -dai), S.skull(k * s * .74, -dai * .86), S.skull(k * s * .78, -.10)], True), c)
    P.cap_hair(g, S, c, line=line, back=-.30, fringe=0., part=ngo)
    if mai:
        rim = [S.face(a, line - mai + (2 if i % 2 else 0), 1.03)[0] for i, a in enumerate((-56, -38, -19, 0, 19, 38, 56))]
        top = [S.face(a, line + 24, 1.04)[0] for a in (56, 28, 0, -28, -56)]
        g.path(smooth_path(rim + top, True), c, shade_k=.15)
        if g.detail > .4:
            for a in (-28, -9, 10, 29):
                g.line([S.face(a, line - mai + 6, 1.03)[0], S.face(a * .9, line + 6, 1.03)[0]], g.width * .5, shade(c, .28))


def toc_uon(g, S, c='#5a3a26', line=50, lon=5, dai=.55):
    """Tóc uốn lọn thập niên 1940: cuộn cao trên trán, lọn chạm cổ."""
    k = sau(S)
    for i in range(lon):
        q = i / max(1, lon - 1)
        x, y = S.skull(k * lerp(.72, 1.18, math.sin(math.pi * q) * .5 + .4), lerp(.62, -dai - .15, q))
        g.ellipse(x, y, S.r * .30, S.r * .27, c)
        if g.detail > .4:
            g.curve([(x - S.r * .12, y), (x, y - S.r * .10), (x + S.r * .12, y + S.r * .02)], g.width * .5, shade(c, .28))
    P.cap_hair(g, S, c, line=line, back=-.20)
    for a, r in ((-24, .26), (18, .32)):
        q = S.face(a, line + 16, 1.06)[0]
        g.ellipse(*q, S.r * r * 1.15, S.r * r * .82, c, rot=S.roll)
        if g.detail > .4:
            g.curve([(q[0] - S.r * r * .6, q[1] + S.r * .02), (q[0], q[1] - S.r * r * .4), (q[0] + S.r * r * .6, q[1])], g.width * .5, shade(c, .28))


def dau_troc(g, S, c='#8d8078', da='#e0b184'):
    """Đầu cạo: chân tóc mờ, một vệt sáng trên đỉnh."""
    if g.detail > .2:
        k = sau(S)
        p = smooth_path([S.face(a, 56 - abs(a) * .3, 1.0)[0] for a in (-70, -35, 0, 35, 70)] + [S.skull(-k * .82, .62), S.skull(-k * .3, 1.04), S.skull(k * .4, 1.02), S.skull(k * .92, .5)][:: (1 if k > 0 else -1)], True)
        g.path(p, c, outline=False, shade_k=0, alpha=.22)
        g.curve([S.skull(-.38, .78), S.skull(-.14, .90), S.skull(.10, .93)], g.width * 1.1, shade(da, .45), .8)


def trom_toc(g, S, c='#2a2220', line=50, tua=7, back=-.10):
    """Tóc tự cắt lởm chởm."""
    P.shaggy(g, S, c, line=line, n=tua, spike=.13, sharp=True, fringe=8)


# ---------------------------------------------------------------- râu, mắt, đồ cài
def rau_xoan(g, S, c='#2f2420', dai=.42, w=.95, n=9):
    """Râu quai nón xoăn thành từng lọn."""
    P.beard(g, S, c, length=dai, w=w)
    if g.detail > .25:
        for i in range(n):
            q = i / (n - 1) * 2 - 1
            x, y = S.skull(q * .74 * w + .08 * S.p['yaw'], -1.02 - dai * (1 - q * q) * .75 + .16 * abs(q))
            g.ellipse(x, y, S.r * .17, S.r * .16, c)
            if g.detail > .5:
                g.curve([(x - S.r * .07, y), (x, y - S.r * .06), (x + S.r * .06, y + S.r * .02)], g.width * .5, shade(c, .35))


def bang_mat(g, S, c='#e8dfca', lat=2):
    """Dải vải băng ngang hai mắt, nút buộc sau đầu."""
    k = sau(S)
    x, y = S.skull(k * 1.02, .08)
    for dx, L in ((.30, .62), (.10, .78)):
        g.limb([(x, y), (x + k * S.f * S.r * dx * .8, y + S.r * L * .5), (x + k * S.f * S.r * dx, y + S.r * L)], S.r * .14, S.r * .18, c)
    pts = [S.face(a, lat + (1 if a else 0), 1.04)[0] for a in (-88, -55, -20, 0, 20, 55, 88)]
    _soi(g, S, pts, S.r * .46, c)
    if g.detail > .35:
        for d in (-7, 7):
            g.curve([S.face(a, lat + d + a * .04, 1.05)[0] for a in (-70, -30, 10, 50, 74)], g.width * .5, shade(c, -.32))


def mat_duc(g, S, ben=(1,), c='#a9bcc4', nham=(), da='#c89a6a'):
    """Mắt đục: màng trắng xanh phủ con ngươi. ben: 1 mắt xa (lon +23), -1 mắt gần. nham: mắt nhắm hẳn. Lớp face."""
    for s in ben:
        q, vis = S.face(23 * s, 0)
        if vis > .15 and S.p['lid'] > .25:
            rx, ry = S.r * .200 * S.b['eye'] * (.35 + .65 * vis), S.r * .205 * S.b['eye']
            px = clamp(S.p['lookx'], -1.2, 1.2) * rx * .46 * S.f + S.f * rx * .10 * clamp(S.p['yaw'], -1, 1)
            py = -clamp(S.p['looky'], -1.2, 1.2) * ry * .42
            g.ellipse(q[0] + px, q[1] + py, S.r * .125 * S.b['eye'] * (.5 + .5 * vis), S.r * .145 * S.b['eye'], c, outline=shade(c, -.22), width=g.width * .5, shade_k=0)
    for s in nham:
        q, vis = S.face(23 * s, 0)
        if vis > .12:
            rx, ry = S.r * .215 * S.b['eye'] * (.35 + .65 * vis), S.r * .235 * S.b['eye']
            g.ellipse(*q, rx * 1.12, ry * 1.02, da, outline=False, shade_k=0)
            g.curve([(q[0] - rx, q[1]), (q[0], q[1] + ry * .34), (q[0] + rx, q[1])], g.width * .95)


def kinh(g, S, c='#3b3230', r=.27, lat=4, day=False):
    """Kính tròn; lat thấp = kính trễ xuống mũi."""
    import skia
    rims = []
    for lon in (-26, 26):
        q, vis = S.face(lon, lat, 1.05)
        if vis > .15:
            w = S.r * r * (.42 + .58 * vis)
            with g.at(*q, rot=S.roll):
                box = skia.Rect.MakeLTRB(-w, -S.r * r, w, S.r * r)
                g.c.drawOval(box, g.paint('#e6f2f4', .18))
                g.c.drawOval(box, g.stroke_paint(INK, g.width * 1.15))
                g.c.drawOval(box, g.stroke_paint(c, g.width * .75))
            rims.append(q)
    if len(rims) == 2:
        g.line([S.face(-9, lat + 3, 1.07)[0], S.face(9, lat + 3, 1.07)[0]], g.width * .9, c)
    k = sau(S)
    if day:
        a = S.face(-26 * -k * (1 if k < 0 else -1), lat, 1.05)[0]
        g.curve([a, S.skull(k * .98, -.35), S.trunk(1.0, .03 * -k)], g.width * .8, c)


def ria(g, S, c='#2c2321', w=.9, day=.12, cong=-4):
    """Ria tỉa gọn sát môi."""
    pts = [S.face(a * w, -28 + (cong if abs(a) > 10 else 0), 1.02)[0] for a in (-24, -11, 0, 11, 24)]
    if S.face(24 * w, -28)[1] < .1:
        pts = pts[:4]
    g.curve(pts, S.r * day, c, cap='round')


def cai_toc(g, S, c='#b5372f', x=.95, y=.62, dai=.85, goc=28, w=.075, ngoi=None):
    """Que, bút chì hoặc trâm cài xiên qua búi tóc sau đầu."""
    k = sau(S)
    p = S.skull(k * x, y)
    a = math.radians(goc)
    dx, dy = math.cos(a) * dai * S.r * .5 * S.f * k, math.sin(a) * dai * S.r * .5
    pts = [(p[0] - dx, p[1] + dy), (p[0] + dx, p[1] - dy)]
    g.line(pts, S.r * w + g.width * 1.2, INK)
    g.line(pts, S.r * w, c)
    if ngoi:
        g.ellipse(*pts[1], S.r * w * 1.1, S.r * w * 1.1, ngoi, width=g.width * .6)


def cai_tai(g, S, c='#7a5a34', ngoi='#1f1b1d', dai=.95, w=.085, but=True):
    """Bút lông hoặc bút chì gài tai, chĩa ra trước."""
    p, vis = S.face(-80 if S.p['yaw'] >= -.1 else 80, 12, 1.05)
    s = S.f * (1 if S.p['yaw'] >= -.1 else -1)
    a, b = (p[0] - s * S.r * dai * .42, p[1] + S.r * .10), (p[0] + s * S.r * dai * .52, p[1] - S.r * .20)
    g.line([a, b], S.r * w + g.width * 1.2, INK)
    g.line([a, b], S.r * w, c)
    if but:
        g.poly([(b[0], b[1] - S.r * w * .8), (b[0] + s * S.r * .26, b[1] - S.r * .05), (b[0], b[1] + S.r * w * .8)], ngoi, width=g.width * .7)


def ngam_dinh(g, S, c='#8b939a'):
    """Ba cây đinh ngậm ở mép."""
    a = S.face(12, -36, 1.03)[0]
    for i, (dx, dy) in enumerate(((.30, .04), (.27, .15), (.20, .24))):
        e = a[0] + S.f * S.r * dx, a[1] + S.r * dy
        g.line([a, e], g.width * 1.5, INK)
        g.line([a, e], g.width * .7, c)
        g.ellipse(*e, S.r * .045, S.r * .045, c, width=g.width * .5, shade_k=0)


def tau_ngan(g, S, c='#5a3420', khoi=True, uop=False):
    """Tẩu nhỏ cán ngắn ngậm mép. uop: tẩu rỗng, úp miệng xuống."""
    a = S.face(14, -35, 1.02)[0]
    b = a[0] + S.f * S.r * .52, a[1] + S.r * .10
    g.line([a, b], S.r * .07 + g.width * 1.2, INK)
    g.line([a, b], S.r * .07, c)
    s = 1 if uop else -1
    g.poly([(b[0] - S.r * .12, b[1] - s * S.r * .02), (b[0] - S.r * .14, b[1] + s * S.r * .27), (b[0] + S.r * .15, b[1] + s * S.r * .27), (b[0] + S.r * .11, b[1] - s * S.r * .02)], c)
    if khoi and not uop:
        for i in range(2):
            u = (g.t * .35 + i * .5) % 1
            g.ellipse(b[0] + S.f * S.r * .15 * math.sin(u * 5), b[1] - S.r * (.35 + .8 * u), S.r * (.06 + .10 * u), S.r * (.05 + .08 * u), '#e8e4da', outline=False, shade_k=0, alpha=.45 * (1 - u))
