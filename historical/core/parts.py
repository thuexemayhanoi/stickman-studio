"""Phục trang và tóc dùng lại được. Mỗi hàm: part(g, S, **tham_số), bám vào S.trunk / S.skull / S.face."""
import math

from .draw import INK, clamp, lerp, line_path, shade, smooth_path


def _side(S, u, v):
    return S.trunk(u, v)


# ---------------------------------------------------------------- thân
def torso(g, S, c='#5a5f6b', chest=.060, waist=.044, hip=.052, lo=-.04):
    """Thân áo ôm người. chest/waist/hip là nửa bề rộng theo H."""
    k = .72 + .28 * (1 - abs(S.p['yaw']))
    belly = S.b['belly']
    pts = [_side(S, .985, -.030), _side(S, .90, -chest * k), _side(S, .52, -waist * k), _side(S, lo, -hip * k),
           _side(S, lo, hip * k + belly * .5), _side(S, .42, waist * k + belly), _side(S, .86, chest * k), _side(S, .985, .034)]
    g.path(smooth_path(pts, True), c)


def skirt(g, S, c='#5a5f6b', length=.24, top=.056, flare=.085, u=.10, hem=None, sway=0., folds=2, slit=False):
    """Tà áo/váy từ eo xuống, đi theo hai gối."""
    k = .75 + .25 * (1 - abs(S.p['yaw']))
    a, b = S.trunk(u, -top * k), S.trunk(u, top * k + S.b['belly'] * .5)
    kn = [S.pts['kn_n'], S.pts['kn_f']]
    hip = S.pts['pelvis']
    drop = length * S.h
    back, front = min(kn, key=lambda q: q[0] * S.f), max(kn, key=lambda q: q[0] * S.f)

    def end(kp, spread):
        dx, dy = kp[0] - hip[0], kp[1] - hip[1]
        d = math.hypot(dx, dy) or 1.
        reach = min(drop, d)
        x, y = hip[0] + dx / d * reach, hip[1] + dy / d * reach
        return x + S.f * spread * S.h, min(y + max(0., drop - d), S.y - S.h * .012)     # quỳ, ngồi đất: gấu áo trải trên sàn
    wob = math.sin(g.t * 1.7 + S.x * .01) * .004 + sway
    lo_b, lo_f = end(back, -flare + wob), end(front, flare * .9 + wob)
    mid = (lo_b[0] + lo_f[0]) / 2, max(lo_b[1], lo_f[1]) + S.h * .010
    path = smooth_path([a, (lerp(a[0], lo_b[0], .5) - S.f * S.h * .006, lerp(a[1], lo_b[1], .5)), lo_b, mid, lo_f,
                        (lerp(b[0], lo_f[0], .5) + S.f * S.h * .008, lerp(b[1], lo_f[1], .5)), b], True)
    g.path(path, c)
    if g.detail > .35:
        for i in range(folds):
            q = (i + 1) / (folds + 1)
            top_p = lerp(a[0], b[0], q), lerp(a[1], b[1], q) + S.h * .03
            low = lerp(lo_b[0], lo_f[0], q), lerp(lo_b[1], lo_f[1], q) - S.h * .006
            g.curve([top_p, (lerp(top_p[0], low[0], .5) + S.h * .004, lerp(top_p[1], low[1], .5)), low], g.width * .55, shade(c, -.38))
        if slit:
            g.line([S.trunk(u, .01), (lerp(lo_b[0], lo_f[0], .62), mid[1])], g.width * .7)
    if hem:
        g.curve([lo_b, mid, lo_f], S.h * .016, hem)


def belt(g, S, c='#3a2a1e', u=.10, w=.022, half=.056, buckle=None, knot=False):
    k = .75 + .25 * (1 - abs(S.p['yaw']))
    a, b = S.trunk(u, -half * k), S.trunk(u, half * k + S.b['belly'] * .8)
    g.line([a, b], w * S.h + g.width * 1.4, INK)
    g.line([a, b], w * S.h, c)
    m = S.trunk(u, .022)
    if buckle:
        s = w * S.h * .75
        g.rect(m[0] - s, m[1] - s, s * 2, s * 2, buckle, r=2, width=g.width * .6)
    if knot:
        g.limb([m, (m[0] + S.f * 5, m[1] + S.h * .05), (m[0] + S.f * 2, m[1] + S.h * .10)], S.h * .018, S.h * .022, c)


def buttons(g, S, c='#c9a24a', n=4, v=.018, lo=.18, hi=.86, r=.0065):
    if g.detail < .25:
        return
    for i in range(n):
        g.ellipse(*S.trunk(lerp(lo, hi, i / max(1, n - 1)), v), r * S.h, r * S.h, c, width=g.width * .45, shade_k=0)


def lapel(g, S, c='#3f434d', inner='#d9cfb8', depth=.36):
    """Cổ áo mở chữ V."""
    v = .030
    g.poly([S.trunk(1., -v), S.trunk(1. - depth, .014), S.trunk(1., v + .012)], inner, width=g.width * .7)
    for s in (-1, 1):
        g.poly([S.trunk(1.02, s * v), S.trunk(1. - depth, .014), S.trunk(1. - depth * .55, s * .050 + .006), S.trunk(.93, s * .056)], c, width=g.width * .7)


def stand_collar(g, S, c='#4b5563', h=.045):
    a, b = S.trunk(.985, -.036), S.trunk(.985, .040)
    d = h * S.h
    g.poly([a, (a[0], a[1] - d), (b[0], b[1] - d * .8), b, S.trunk(.90, .008)], c, smooth=False)      # chân cổ áo xuống tới hõm cổ, che gốc cổ


def cross_collar(g, S, c='#e6dcc3', w=.020, depth=.52, c2=None):
    """Cổ áo giao lĩnh, vạt trái đè vạt phải."""
    lines = [[S.trunk(1.01, -.034), S.trunk(.80, .004), S.trunk(1 - depth, .046)], [S.trunk(1.01, .038), S.trunk(.84, .018), S.trunk(.70, .000)]]
    for pts, col in zip(lines[::-1], (c2 or shade(c, -.12), c)):
        g.curve(pts, w * S.h + g.width * 1.3, INK, cap='butt')
        g.curve(pts, w * S.h, col, cap='butt')


def scarf(g, S, c='#9b3d32', tail=.12, side=-1):
    a, m, b = S.trunk(1.03, -.040), S.trunk(.97, .010), S.trunk(1.03, .046)
    w = S.h * .042
    x, y = S.trunk(.98, side * .030)
    sw = math.sin(g.t * 1.3 + S.x) * S.h * .008
    if tail:
        g.limb([(x, y), (x + side * S.f * S.h * .012 + sw * .5, y + tail * S.h * .55), (x + side * S.f * S.h * .010 + sw, y + tail * S.h)], w * .72, w * .8, c)
    g.curve([a, m, b], w + g.width * 1.5, INK)
    g.curve([a, m, b], w, c)
    if g.detail > .5:
        g.curve([S.trunk(1.045, -.030), S.trunk(.985, .010), S.trunk(1.045, .036)], g.width * .5, shade(c, -.35))


def strap(g, S, c='#4a3524', w=.014, flip=1):
    pts = [S.trunk(.97, -.034 * flip), S.trunk(.5, .006), S.trunk(.06, .052 * flip)]
    g.curve(pts, w * S.h + g.width, INK, cap='butt')
    g.curve(pts, w * S.h, c, cap='butt')


def cape(g, S, c='#3b3540', length=.46, flare=.10):
    a, b = S.trunk(1.0, -.050), S.trunk(1.0, .044)
    sw = math.sin(g.t * 1.1 + S.x * .02) * S.h * .010
    y = S.pts['chest'][1] + length * S.h
    g.poly([a, (a[0] - S.f * flare * S.h * .7, lerp(a[1], y, .5)), (a[0] - S.f * flare * S.h + sw, y), (b[0] + S.f * flare * S.h * .3 + sw, y - 4), b], c, smooth=True)


def apron(g, S, c='#cdbf9f', length=.20, bib=True):
    if bib:
        g.poly([S.trunk(.72, -.022), S.trunk(.72, .046), S.trunk(.10, .056), S.trunk(.10, -.026)], c, width=g.width * .8)
    a, b = S.trunk(.10, -.030), S.trunk(.10, .060 + S.b['belly'] * .5)
    kn = S.pts['kn_n']
    y = min(a[1] + length * S.h, kn[1] + S.h * .05)
    g.poly([a, (a[0] - S.f * 3, y), ((a[0] + kn[0]) / 2 + S.f * S.h * .035, y + 5), (b[0] + S.f * S.h * .026, y), b], c, smooth=True, width=g.width * .8)


def patch(g, S, c='#8a7a5c', u=.4, v=.02, s=.018):
    if g.detail < .3:
        return
    x, y = S.trunk(u, v)
    if u < 0:       # vá trên tà áo: đi theo đùi, ngồi hay quỳ vẫn nằm trong vạt
        hip, kn = S.pts['pelvis'], max(S.pts['kn_n'], S.pts['kn_f'], key=lambda q: q[0] * S.f)
        down = math.dist((x, y), hip)
        dx, dy = kn[0] - hip[0], kn[1] - hip[1]
        reach = math.hypot(dx, dy) or 1.
        bent = clamp(1.6 - 2. * dy / reach)         # đứng: giữ đúng chỗ cũ; đùi càng ngang càng bám theo đùi
        k = min(down, reach * .7) / reach
        x, y = lerp(x, hip[0] + dx * k, bent), lerp(y, hip[1] + dy * k, bent)
    d = s * S.h
    g.rect(x - d, y - d, 2 * d, 2 * d, c, outline=shade(c, -.55), r=1.5, width=g.width * .5, shade_k=0)


# ---------------------------------------------------------------- đầu
def cap_hair(g, S, c='#2a2220', line=50, back=-.15, volume=1.06, part=None, fringe=0.):
    """Mũ tóc ôm sọ. line: vĩ độ chân tóc trước trán, back: độ dài sau gáy."""
    f = S.p['yaw']
    lon = (-62, -30, 0, 30, 62)
    front = [S.face(a, line - abs(a) * .28 - fringe * 14 * (1 if a in (-30, 30) else .5), 1.01)[0] for a in lon]
    W, L = S.b['wide'] * volume, S.b['long'] * volume
    rear = -1 if f >= 0 else 1
    ring = [S.skull(-rear * .86 * W, .50), S.skull(-rear * .56 * W, .90 * L), S.skull(rear * .04, L * 1.07), S.skull(rear * .66 * W, .84 * L),
            S.skull(rear * 1.04 * W, .34), S.skull(rear * .98 * W, back)]
    pts = (front if rear < 0 else front[::-1]) + ring
    g.path(smooth_path(pts, True), c, shade_k=.22)
    if part is not None and g.detail > .4:
        g.curve([S.face(part, line + 8)[0], S.skull(part / 90., .98)], g.width * .5, shade(c, .22))


def long_hair(g, S, c='#241d1c', length=1.6, w=.62, tie=None):
    rear = -1 if S.p['yaw'] >= 0 else 1
    sw = math.sin(g.t * 1.2 + S.x) * .05
    a, b, d = S.skull(rear * .55, .55), S.skull(rear * 1.0, -.45), S.skull(rear * (.86 + sw), -length)
    g.limb([a, b, d], S.r * w * 1.4, S.r * w * (.55 if tie else .9), c)
    if tie:
        g.line([S.skull(rear * 1.12, -.62), S.skull(rear * .66, -.70)], S.r * .14, tie)


def _behind(S):
    """1 khi mặt quay ra trước, -1 khi ngoái lại, đi êm qua 0: thứ gắn sau đầu nằm phía đối diện với mặt."""
    return clamp(S.p['yaw'] / .3, -1., 1.)


def bun(g, S, c='#241d1c', x=-.55, y=.95, r=.34, pin=None):
    """Búi tóc. Búi thấp sau gáy (y < .5) phải đặt ở lớp hair_back để khuất sau đầu lúc mặt quay qua."""
    k = _behind(S)
    q = S.skull(x * k, y)
    if pin:
        d = 1 if k >= 0 else -1
        ends = [S.skull(x * k - .52 * d, y + .10), S.skull(x * k + .50 * d, y - .06)]
        g.line(ends, S.r * .085 + g.width, INK)
        g.line(ends, S.r * .085, pin)
    g.ellipse(*q, r * S.r, r * S.r * .92, c, rot=S.roll)


def moustache(g, S, c='#3a302b', w=1., droop=.0):
    for s in (-1, 1):
        a, vis = S.face(s * 3, -30)
        m, _ = S.face(s * 16 * w, -31 - droop * 8)
        b, v2 = S.face(s * 27 * w, -33 - droop * 26)
        if v2 > -.1:
            g.limb([a, m, b], S.r * .15, S.r * .05, c, outline=False, shade_k=0)


def beard(g, S, c='#8d8780', length=.7, w=.55, opened=0.):
    """Râu ôm hàm rồi buông nhọn dưới cằm. length: phần buông theo bán kính đầu, w: bề rộng phần buông."""
    q, jaw = .1 * S.p['yaw'], .62 + .30 * S.b['jaw']
    inner = [S.face(a, lat, 1.02)[0] for a, lat in ((-57, -24), (-42, -38), (-22, -48), (0, -52), (22, -48), (42, -38), (57, -24))]
    ww = min(w, .95 * jaw)
    outer = [S.face(58, -42, 1.06)[0], S.skull(max(ww * .80, .46 * jaw) + q, -.97), S.skull(ww * .52 + q, -1.02 - length * .5), S.skull(.18 * S.p['yaw'], -1.02 - length),
             S.skull(-ww * .52 + q, -1.02 - length * .5), S.skull(-max(ww * .80, .46 * jaw) + q, -.97), S.face(-58, -42, 1.06)[0]]
    g.path(smooth_path(inner + outer, True), c)


def glasses(g, S, c='#3b3230', r=.27):
    rims = []
    for lon in (-27, 27):
        q, vis = S.face(lon, 4, 1.04)
        if vis > .15:
            a = math.radians(S.roll)
            mid = S.skull(0, 0)
            off = abs((q[0] - mid[0]) * math.cos(a) + (q[1] - mid[1]) * math.sin(a))
            w = min(S.r * r * (.4 + .6 * vis), max(S.r * .06, S.r * 1.07 - off))      # tròng xa không lòi khỏi viền mặt
            with g.at(*q, rot=S.roll):
                import skia
                box = skia.Rect.MakeLTRB(-w, -S.r * r, w, S.r * r)
                g.c.drawOval(box, g.paint('#dfeef2', .16))
                g.c.drawOval(box, g.stroke_paint(c, g.width * .75))
            rims.append(q)
    if len(rims) == 2:
        g.line([S.face(-10, 6, 1.05)[0], S.face(10, 6, 1.05)[0]], g.width * .7, c)


def brim_hat(g, S, c='#4a4038', crown=.62, brim=1.55, y=.52, band=None, tilt=0.):
    """Mũ có vành: vành là elip dẹt, chóp ôm sọ."""
    with g.at(*S.skull(0, y), rot=S.roll + tilt * S.f):
        r = S.r
        g.ellipse(0, 0, r * brim, r * .24, c)
        g.poly([(-r * .92, -r * .02), (-r * .84, -r * crown * .8), (-r * .3, -r * crown * 1.05), (r * .3, -r * crown * 1.05), (r * .84, -r * crown * .8), (r * .92, -r * .02)], c, smooth=True)
        if band:
            g.curve([(-r * .92, -r * .06), (0, r * .06), (r * .92, -r * .06)], r * .16, band)


def conical_hat(g, S, c='#d8c08a', w=1.75, h=.95, y=.42, up=0.):
    """up: hất vành trước lên chừng ấy độ, để vành không sập xuống mắt khi cúi đầu."""
    with g.at(*S.skull(-.02, y), rot=S.roll - S.f * up):
        r = S.r
        g.poly([(-r * w, r * .10), (0, -r * h - r * .25), (r * w, r * .10), (r * w * .5, r * .26), (-r * w * .5, r * .26)], c)
        if g.detail > .4:
            for k in (.35, .62, .85):
                g.curve([(-r * w * k, r * .10 - r * (h + .33) * (1 - k)), (0, r * .20 - r * (h + .33) * (1 - k)), (r * w * k, r * .10 - r * (h + .33) * (1 - k))], g.width * .45, shade(c, -.36))


def head_cloth(g, S, c='#3d3a45', line=48, knot=True):
    """Khăn quấn/khăn vấn quanh đầu."""
    cap_hair(g, S, c, line=line, back=-.02, volume=1.12)
    if g.detail > .35:
        for k in (.30, .62):
            g.curve([S.skull(-.95, .18 + k * .6), S.skull(0, .42 + k * .72), S.skull(.92, .26 + k * .62)], g.width * .5, shade(c, -.4))
    if knot:
        rear = -1 if S.p['yaw'] >= 0 else 1
        x, y = S.skull(rear * 1.02, .22)
        g.limb([(x, y), (x + rear * S.f * S.r * .25, y + S.r * .4), (x + rear * S.f * S.r * .2, y + S.r * .85)], S.r * .22, S.r * .28, c)


def flat_cap(g, S, c='#5b4a3a', y=.50, k=1.):
    d = 1 if S.p['yaw'] >= 0 else -1
    with g.at(*S.skull(0, y), rot=S.roll, scale=1.):
        r, s = S.r * k, S.f * d
        g.poly([(-s * r * 1.04, r * .02), (-s * r * 1.08, -r * .42), (-s * r * .3, -r * .78), (s * r * .72, -r * .60), (s * r * 1.12, -r * .16), (s * r * .95, r * .04)], c, smooth=True)
        g.poly([(s * r * .45, -r * .06), (s * r * 1.12, -r * .16), (s * r * 1.52, r * .10), (s * r * .95, r * .14)], shade(c, -.2), smooth=True)


def hood(g, S, c='#4a4450'):
    rear = -1 if S.p['yaw'] >= 0 else 1
    g.path(smooth_path([S.skull(-rear * .86, .10), S.skull(-rear * .70, .95), S.skull(0, 1.30), S.skull(rear * .95, 1.05), S.skull(rear * 1.32, .10),
                        S.skull(rear * 1.10, -.95), S.skull(rear * .2, -1.25), S.skull(-rear * .25, -1.12), S.skull(rear * .52, -.70), S.skull(rear * .74, .06), S.skull(rear * .35, .64), S.skull(-rear * .4, .66)], True), c)


def backpack(g, S, c='#6b6246', w=.075, h=.20):
    a = S.trunk(.92, -.055)
    b = S.trunk(.92 - h / S.b['torso'], -.055)
    n = -S.f * w * S.h
    g.poly([a, (a[0] + n, a[1] + 4), (b[0] + n * 1.1, b[1]), b], c)
    g.line([(a[0] + n * .1, a[1] + S.h * .06), (a[0] + n, a[1] + S.h * .065)], g.width * .6, shade(c, -.5))


def ushanka_flaps(g, S, c='#7d6a4e'):
    for lon in (-80, 80):
        q, vis = S.face(lon, -5, 1.03)
        if vis > -.1:
            g.ellipse(q[0], q[1], S.r * .26, S.r * .52, c, rot=S.roll)



# ================================================================ bộ 44 nhân vật: đồ đeo, tay chân, mũ khăn theo thời kỳ
def _rear(S):
    return -1 if S.p['yaw'] >= 0 else 1


def _frame(S, x, y):
    """Hệ con tính theo H: q(tới trước, xuống dưới) -> thế giới."""
    return lambda px, py: (x + S.f * px * S.h, y + py * S.h)


def _hole(outer, inner):
    """Mảng có lỗ (khăn trùm chừa mặt)."""
    import skia
    p = smooth_path(outer, True)
    p.addPath(smooth_path(inner, True))
    p.setFillType(skia.PathFillType.kEvenOdd)
    return p


def _arm_at(S, side, t):
    """Điểm trên cánh tay: 0 vai, 1 khuỷu, 2 cổ tay."""
    a, b, c = S.pts['sh_' + side], S.pts['el_' + side], S.pts['ha_' + side]
    p, q, k = (a, b, t) if t <= 1 else (b, c, t - 1)
    return lerp(p[0], q[0], k), lerp(p[1], q[1], k)


# ---------------------------------------------------------------- tay và chân (đặt ở lớp far_arm/near_arm, far_leg/near_leg)
def arm_ring(g, S, side='n', c='#2a2a30', a=1.0, b=1.9, w=1.35, w2=None):
    """Bọc một đoạn cánh tay: bao tay áo, băng tay, gấu tay xắn. a, b theo 0 vai → 1 khuỷu → 2 cổ tay."""
    pts = [_arm_at(S, side, a)] + ([_arm_at(S, side, 1.)] if a < .98 and b > 1.02 else [_arm_at(S, side, (a + b) / 2)]) + [_arm_at(S, side, b)]
    k = S.b['arm_w'] * S.h
    g.limb(pts, k * w, k * (w2 or w), shade(c, -.16) if side == 'f' else c)


def wide_sleeve(g, S, side='n', c='#5a5f6b', drop=.075, start=.55, lining=None):
    """Ống tay áo rộng: miệng tay trễ xuống dưới cẳng tay."""
    c = shade(c, -.16) if side == 'f' else c
    e0, el, wr = _arm_at(S, side, start), _arm_at(S, side, 1.), _arm_at(S, side, 1.86)
    dx, dy = wr[0] - el[0], wr[1] - el[1]
    d = math.hypot(dx, dy) or 1.
    nx, ny = -dy / d, dx / d
    if ny < -.05 or (abs(ny) <= .05 and nx * S.f > 0):
        nx, ny = -nx, -ny
    ox, oy = nx, ny + .55
    k = math.hypot(ox, oy) or 1.
    ox, oy, th = ox / k * drop * S.h, oy / k * drop * S.h, S.b['arm_w'] * S.h * .62
    mouth = wr[0] + ox, wr[1] + oy
    g.poly([(e0[0] - nx * th, e0[1] - ny * th), (el[0] - nx * th, el[1] - ny * th), (wr[0] - nx * th, wr[1] - ny * th), mouth,
            (lerp(el[0], mouth[0], .45) + ox * .30, lerp(el[1], mouth[1], .45) + oy * .30), (e0[0] + nx * th * 1.1, e0[1] + ny * th * 1.1)], c, smooth=True)
    if lining and g.detail > .35:
        g.line([(wr[0] - nx * th * .7, wr[1] - ny * th * .7), mouth], S.h * .014, lining)


def leg_wrap(g, S, side='n', c='#8a7f66', a=1.12, b=1.92, w=1.12, w2=.92, bands=5, plain=False):
    """Xà cạp hoặc cổ ủng quấn cẳng chân. a, b theo 0 hông → 1 gối → 2 cổ chân."""
    kn, an = S.pts['kn_' + side], S.pts['an_' + side]
    c = shade(c, -.18) if side == 'f' else c

    def at(t):
        return lerp(kn[0], an[0], t - 1), lerp(kn[1], an[1], t - 1)
    k = S.b['leg_w'] * S.h
    g.limb([at(a), at((a + b) / 2), at(b)], k * w, k * w2, c)
    if g.detail > .4 and not plain:
        for i in range(bands):
            t = lerp(a + .06, b - .06, i / max(1, bands - 1))
            x, y = at(t)
            h = k * lerp(w, w2, (t - a) / (b - a)) * .46
            g.line([(x - h, y - h * .30), (x + h, y + h * .30)], g.width * .5, shade(c, -.42))


def clog(g, S, side='n', c='#b98f58'):
    """Guốc gỗ: khối đế dày dưới bàn chân."""
    an, to = S.pts['an_' + side], S.pts['to_' + side]
    c = shade(c, -.18) if side == 'f' else c
    d = math.dist(an, to) or 1.
    ux, uy = (to[0] - an[0]) / d, (to[1] - an[1]) / d
    turn = math.atan2(uy, ux * S.f) - math.atan2(.0154, S.b['foot'])
    co, si, h, L = math.cos(turn), math.sin(turn), S.h, S.b['foot'] * S.h

    def q(x, y):
        return an[0] + S.f * (x * co - y * si), an[1] + x * si + y * co
    g.poly([q(-.026 * h, -.002 * h), q(.022 * h, .004 * h), q(L * .72, -.016 * h), q(L + .016 * h, -.012 * h), q(L + .012 * h, .027 * h), q(-.026 * h, .030 * h)], c, smooth=True)


def cane(g, S, c='#6b4a2c', length=.50, side='n', crook=True):
    """Gậy theo bàn tay: chạm đất phía trước nếu với tới, không thì buông thẳng."""
    x, y = S.pts['ha_' + side]
    L, dy = length * S.h, S.y - y
    if abs(dy) < L:
        foot = x + S.f * min(math.sqrt(L * L - dy * dy), .06 * S.h), S.y
    else:
        foot = x + S.f * L * .10, y + L * .995
    ux, uy = (foot[0] - x) / L, (foot[1] - y) / L
    top = x - ux * S.h * .035, y - uy * S.h * .035
    pts = [foot, (x, y), top]
    if crook:
        pts += [(top[0] + S.f * S.h * .016, top[1] - S.h * .020), (top[0] + S.f * S.h * .044, top[1] - S.h * .008)]
    w = S.h * .017
    g.curve(pts, w + g.width * 1.5, INK)
    g.curve(pts, w, c)


# ---------------------------------------------------------------- đồ đeo trên thân
def satchel(g, S, c='#93794c', strap_c='#5b4a30', u=-.05, v=-.030, w=.115, h=.105, papers=0, flap=True):
    """Túi đeo chéo: quai từ vai xa xuống hông gần. papers: số tờ giấy ló miệng túi."""
    x, y = S.trunk(u, v)
    pts = [S.trunk(1.0, .034), S.trunk(.55, .012), (x, y)]
    g.curve(pts, S.h * .015 + g.width * 1.2, INK, cap='butt')
    g.curve(pts, S.h * .015, strap_c, cap='butt')
    sw = math.sin(g.t * 1.6 + S.x * .02) * .003
    q = _frame(S, x, y)
    for i in range(papers):
        dx = -.03 + i * .024
        g.poly([q(dx - .016, .02), q(dx - .022 + i * .006, -.034 - .008 * (i % 2)), q(dx + .014 + i * .006, -.040 + .006 * i), q(dx + .020, .02)], ('#efe6cf', '#e2d5b4', '#f4eedd')[i % 3], width=g.width * .7)
    g.poly([q(-w * .5, 0), q(w * .5, 0), q(w * .54 + sw, h * .86), q(w * .40 + sw, h), q(-w * .40 + sw, h), q(-w * .54 + sw, h * .86)], c)
    if flap:
        g.poly([q(-w * .51, -.004), q(w * .51, -.004), q(w * .50, h * .44), q(0, h * .56), q(-w * .50, h * .44)], shade(c, .10), width=g.width * .8)
        if g.detail > .35:
            g.ellipse(*q(0, h * .50), S.h * .008, S.h * .008, strap_c, width=g.width * .5, shade_k=0)


def basket(g, S, c='#b98f52', strap_c='#7a5a30', u=-.02, v=-.040, w=.13, h=.11):
    """Giỏ tre đeo chéo, miệng loe, có nan đan."""
    x, y = S.trunk(u, v)
    pts = [S.trunk(1.0, .034), S.trunk(.55, .010), (x, y)]
    g.curve(pts, S.h * .012 + g.width * 1.2, INK, cap='butt')
    g.curve(pts, S.h * .012, strap_c, cap='butt')
    q = _frame(S, x, y)
    g.poly([q(-w * .55, 0), q(w * .55, 0), q(w * .44, h * .72), q(w * .28, h), q(-w * .28, h), q(-w * .44, h * .72)], c)
    if g.detail > .3:
        for i in range(1, 4):
            k = i / 4
            g.curve([q(-w * (.55 - .12 * k), h * k), q(0, h * k + .006), q(w * (.55 - .12 * k), h * k)], g.width * .55, shade(c, -.42))
        for i in range(-2, 3):
            g.line([q(w * .20 * i, .012), q(w * .13 * i, h * .94)], g.width * .5, shade(c, -.30))
    g.line([q(-w * .57, 0), q(w * .57, 0)], S.h * .018 + g.width * 1.2, INK)
    g.line([q(-w * .57, 0), q(w * .57, 0)], S.h * .018, shade(c, .16))


def sash(g, S, c='#7d3b2f', u=.10, w=.030, half=.056, tail=.16, side=.022):
    """Thắt lưng vải buộc phía trước, hai dải buông."""
    belt(g, S, c, u, w, half)
    x, y = S.trunk(u, side)
    sw = math.sin(g.t * 1.4 + S.x * .03) * .006
    q = _frame(S, x, y)
    for dx, k in ((.012, 1.), (-.006, .82)):
        g.limb([q(0, 0), q(dx + sw * .4, tail * k * .5), q(dx * 1.6 + sw, tail * k)], S.h * .018, S.h * .024, c)
    g.ellipse(x, y, S.h * .016, S.h * .014, c)


def open_front(g, S, c='#6b4a32', inner='#d9c9a4', w=.026, lo=.06):
    """Áo mở phanh, lộ yếm hoặc áo trong giữa hai vạt (áo tứ thân, áo khoác không cài)."""
    v = .010
    g.poly([S.trunk(1.0, v - w * .9), S.trunk(1.0, v + w), S.trunk(.55, v + w * 1.1), S.trunk(lo, v + w * .75), S.trunk(lo, v - w * .75), S.trunk(.55, v - w)], inner, width=g.width * .8)
    if g.detail > .35:
        g.curve([S.trunk(1.0, v - w * .8), S.trunk(.90, v + .004), S.trunk(1.0, v + w * .9)], g.width * .8, shade(inner, -.45))


def waistcoat(g, S, c='#4a3b34', shirt='#e4dcc8', chain='#c9a24a'):
    """Gi lê cổ V có dây đồng hồ, vẽ trên thân áo sơ mi."""
    k = .72 + .28 * (1 - abs(S.p['yaw']))
    b = S.b['belly']
    g.path(smooth_path([S.trunk(.93, -.052 * k), S.trunk(.52, -.050 * k), S.trunk(-.03, -.054 * k), S.trunk(-.07, .036 + b * .55), S.trunk(-.02, .056 * k + b * .62),
                        S.trunk(.42, .048 * k + b * 1.04), S.trunk(.86, .062 * k)], True), c)
    g.poly([S.trunk(1.0, -.026), S.trunk(.58, .020 + b * .72), S.trunk(1.0, .040)], shirt, width=g.width * .8)
    if g.detail > .3:
        buttons(g, S, shade(c, .35), n=4, v=.020 + b * .85, lo=.06, hi=.50, r=.0055)
        g.curve([S.trunk(.26, .022 + b * .9), S.trunk(.16, .040 + b * .95), S.trunk(.24, .058 + b * .9)], g.width * .8, chain)


def crossed_cords(g, S, c='#d8cdb0', w=.011):
    """Dây buộc tay áo bắt chéo trước ngực cho gọn việc."""
    for a, b_ in ((S.trunk(.98, -.036), S.trunk(.42, .052 + S.b['belly'])), (S.trunk(.98, .042), S.trunk(.42, -.048))):
        g.curve([a, S.trunk(.70, .004 + S.b['belly'] * .3), b_], w * S.h + g.width * 1.1, INK, cap='butt')
        g.curve([a, S.trunk(.70, .004 + S.b['belly'] * .3), b_], w * S.h, c, cap='butt')


def lamellar(g, S, c='#7b4a30', lace='#c9a56a', rows=4, chest=.066, hip=.066, lo=-.10, shoulder=True):
    """Giáp da phiến xếp hàng, kiểu tấm che ngực và vai; chỉ là phục trang."""
    k = .74 + .26 * (1 - abs(S.p['yaw']))
    g.path(smooth_path([S.trunk(.95, -.040 * k), S.trunk(.72, -chest * k), S.trunk(lo, -hip * k), S.trunk(lo, hip * k + S.b['belly'] * .5), S.trunk(.42, chest * .95 * k + S.b['belly']),
                        S.trunk(.80, chest * k), S.trunk(.95, .046 * k)], True), c)
    if g.detail > .28:
        for i in range(rows):
            u = lerp(.74, lo + .13, i / max(1, rows - 1))
            half = lerp(chest, hip, i / max(1, rows - 1)) * k * .94
            g.line([S.trunk(u, -half), S.trunk(u, half + S.b['belly'] * .6)], g.width * .75, shade(c, -.55))
            if g.detail > .45:
                for j in range(-2, 3):
                    x, y = S.trunk(u - .055, half * .42 * j)
                    g.line([(x, y - S.h * .010), (x, y + S.h * .010)], g.width * .8, lace)


def shoulder_guard(g, S, side='n', c='#6b3f29', lace='#c9a56a'):
    a, b = _arm_at(S, side, -.10), _arm_at(S, side, .58)
    k = S.h * (.072 if side == 'n' else .060)
    c = shade(c, -.16) if side == 'f' else c
    g.limb([a, _arm_at(S, side, .25), b], k * .86, k * 1.05, c)
    if g.detail > .35:
        for t in (.12, .36):
            p = _arm_at(S, side, t)
            d = (b[1] - a[1], a[0] - b[0])
            n = math.hypot(*d) or 1.
            g.line([(p[0] - d[0] / n * k * .42, p[1] - d[1] / n * k * .42), (p[0] + d[0] / n * k * .42, p[1] + d[1] / n * k * .42)], g.width * .6, lace)


def rope_coil(g, S, c='#c2a468', r=.082):
    """Cuộn dây thừng khoác vai gần."""
    x, y = S.trunk(.70, -.046)
    for k, col in ((1., c), (.74, shade(c, -.14))):
        for w, cc in ((S.h * .020 + g.width * 1.3, INK), (S.h * .020, col)):
            with g.at(x, y, rot=8 * S.f):
                import skia
                g.c.drawOval(skia.Rect.MakeLTRB(-r * .62 * k * S.h, -r * 1.30 * k * S.h, r * .62 * k * S.h, r * 1.30 * k * S.h), g.stroke_paint(cc, w))


def baby_back(g, S, c='#8a5a44', cloth='#a9744f', skin='#efcfa6', hair='#2a2220'):
    """Địu con: bọc vải sau lưng, đầu bé ngả bên vai. Đặt ở lớp back."""
    x, y = S.trunk(.52, -.085)
    bob = math.sin(g.t * 1.5) * .003
    q = _frame(S, x, y + bob * S.h)
    r = S.h * .058
    g.ellipse(*q(-.030, -.108), r, r * 1.02, skin)
    g.poly([q(-.092, -.116), q(-.080, -.160), q(-.030, -.176), q(.022, -.155), q(.028, -.118), q(-.012, -.142), q(-.060, -.134)], hair, smooth=True)
    if g.detail > .4:
        for dx in (-.052, -.018):
            g.curve([q(dx - .008, -.108), q(dx, -.103), q(dx + .008, -.108)], g.width * .7)
        g.curve([q(-.046, -.082), q(-.036, -.079), q(-.028, -.082)], g.width * .6, '#7a3b34')
    g.poly([q(.030, -.070), q(-.030, -.066), q(-.086, -.050), q(-.104, .020), q(-.078, .090), q(-.010, .110), q(.040, .080)], cloth, smooth=True)
    if g.detail > .35:
        g.curve([q(-.084, -.020), q(-.050, .030), q(.010, .050)], g.width * .6, shade(cloth, -.4))


def carry_straps(g, S, c='#a9744f', w=.020):
    """Dải địu vòng qua ngực, buộc trước bụng."""
    for a, b in ((S.trunk(1.0, -.034), S.trunk(.30, .050)), (S.trunk(1.0, .040), S.trunk(.30, -.046))):
        g.curve([a, S.trunk(.62, .004), b], w * S.h + g.width * 1.2, INK, cap='butt')
        g.curve([a, S.trunk(.62, .004), b], w * S.h, c, cap='butt')
    belt(g, S, c, .24, w * 1.1)


def bundle(g, S, c='#b9785a', skin='#f0cfa8', hair='#33261f', stripe='#e6d3ae'):
    """Con quấn chăn trước ngực, đầu tựa vai xa. Đặt ở lớp hat để nằm trước mặt mẹ và dưới tay gần."""
    x, y = S.trunk(.52, .064)
    q = _frame(S, x, y)
    r = S.h * .056
    g.poly([q(-.060, .060), q(-.070, .000), q(-.020, -.066), q(.060, -.092), q(.104, -.040), q(.092, .040), q(.040, .100), q(-.020, .100)], c, smooth=True)
    g.ellipse(*q(.050, -.088), r, r * 1.02, skin)
    g.poly([q(-.006, -.100), q(.010, -.140), q(.056, -.156), q(.100, -.128), q(.102, -.094), q(.080, -.120), q(.034, -.118)], hair, smooth=True)
    if g.detail > .4:
        for dx in (.030, .066):
            g.curve([q(dx - .008, -.090), q(dx, -.085), q(dx + .008, -.090)], g.width * .7)
        g.curve([q(.042, -.064), q(.050, -.061), q(.058, -.064)], g.width * .6, '#7a3b34')
    g.poly([q(-.050, -.012), q(.004, -.056), q(.052, -.034), q(.108, -.062), q(.116, -.010), q(.040, .030), q(-.040, .050)], shade(c, .10), smooth=True, width=g.width * .8)
    if stripe and g.detail > .35:
        g.curve([q(-.048, .034), q(.030, .014), q(.104, -.030)], S.h * .010, stripe)


def hi_vis(g, S, c='#e8742c', tape='#e9ecd8', edge='#f2c12e'):
    """Áo gi lê phản quang, hai vạch dọc một vạch ngang."""
    torso(g, S, c, chest=.064, waist=.054, hip=.060, lo=-.10)
    k = .74 + .26 * (1 - abs(S.p['yaw']))
    for v in (-.030, .036):
        pts = [S.trunk(.93, v * 1.05), S.trunk(.45, v), S.trunk(-.09, v * 1.05)]
        g.curve(pts, S.h * .021 + g.width * .8, edge, cap='butt')
        g.curve(pts, S.h * .015, tape, cap='butt')
    pts = [S.trunk(.18, -.052 * k), S.trunk(.18, .054 * k)]
    g.line(pts, S.h * .028 + g.width * .8, edge, cap='butt')
    g.line(pts, S.h * .020, tape, cap='butt')


def big_pack(g, S, c='#4f5b52', strap_c='#2f3a35', w=.150, h=.27, top=1.05, tools=True, bulge=1.):
    """Túi đồ nghề hoặc ba lô to sau lưng. Đặt ở lớp back; quai vẽ bằng pack_strap."""
    x, y = S.trunk(top, -.030)
    q = _frame(S, x, y)
    sw = math.sin(g.t * 1.9 + S.x * .02) * .003
    if tools:
        for dx, up, cc in ((-.092, .078, '#c9c3b4'), (-.126, .096, '#d98a34'), (-.156, .058, '#9fb0ba')):
            g.line([q(dx + .010, .04), q(dx + sw * 4, -up)], S.h * .017 + g.width * 1.2, INK)
            g.line([q(dx + .010, .04), q(dx + sw * 4, -up)], S.h * .017, cc)
    g.poly([q(.010, .004), q(-w * .45, -.022), q(-w * .98, .010), q(-w * 1.06 * bulge - sw, h * .50), q(-w * .98 * bulge, h * .92), q(-w * .5, h * 1.03), q(.012, h * .94)], c, smooth=True)
    if g.detail > .28:
        g.poly([q(-w * .24, h * .50), q(-w * .94, h * .46), q(-w * .96, h * .86), q(-w * .30, h * .90)], shade(c, .12), width=g.width * .8)
        g.curve([q(0, h * .20), q(-w * .5, h * .25), q(-w * 1.0, h * .19)], g.width * .8, strap_c)


def pack_strap(g, S, c='#2f3a35', w=.017, v=.044):
    """Quai ba lô vòng qua vai xuống sườn."""
    for a, b, d in ((-.034, -.046, -.030), (.040, v, .030)):
        pts = [S.trunk(1.0, a), S.trunk(.66, b), S.trunk(.30, d)]
        g.curve(pts, w * S.h + g.width * 1.1, INK, cap='butt')
        g.curve(pts, w * S.h, c, cap='butt')


def key_ring(g, S, c='#c9b06a', u=.02, v=-.020, n=4, big=1.):
    """Chùm chìa khóa đeo hông, đu đưa."""
    import skia
    x, y = S.trunk(u, v)
    sw = math.sin(g.t * 2.3 + S.x * .03) * 5
    R = S.h * .030 * big
    with g.at(x, y, rot=sw):
        g.line([(0, 0), (0, S.h * .030)], g.width * 1.4, '#3a332c')
        for w, cc in ((g.width * 2.6, INK), (g.width * 1.2, c)):
            g.c.drawOval(skia.Rect.MakeLTRB(-R, S.h * .026, R, S.h * .026 + R * 2), g.stroke_paint(cc, w))
        for i in range(n):
            with g.at((i - (n - 1) / 2) * R * .55, S.h * .026 + R * 1.86, rot=(1.5 - i) * 13):
                L = S.h * (.062 + .010 * (i % 2)) * big
                cc = (c, '#a9a294', shade(c, -.2), '#8a7a58')[i % 4]
                g.line([(0, 0), (0, L)], S.h * .012 + g.width, INK)
                g.line([(0, 0), (0, L)], S.h * .012, cc)
                g.line([(0, L * .86), (S.h * .014, L * .86)], S.h * .010, cc)


def headphones_neck(g, S, c='#2b2f38', pad='#c65a3e', k=1.):
    """Tai nghe kéo xuống cổ."""
    a, b = S.trunk(1.02, -.050), S.trunk(1.02, .058)
    m = S.trunk(1.13, .000)
    g.curve([a, m, b], S.h * .017 + g.width * 1.2, INK)
    g.curve([a, m, b], S.h * .017, c)
    for p, z in ((b, .9 * k), (a, k)):
        g.ellipse(p[0], p[1] + S.h * .012, S.h * .025 * z, S.h * .036 * z, c)
        g.ellipse(p[0], p[1] + S.h * .012, S.h * .012 * z, S.h * .020 * z, pad, width=g.width * .5, shade_k=0)


def turtleneck(g, S, c='#3f4d5c', h=.060):
    """Cổ lọ gập ôm sát cằm."""
    a, b = S.trunk(.96, -.030), S.trunk(.96, .038)
    k = S.skull(-.06, -.78)
    m = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    g.limb([m, ((m[0] + k[0]) / 2, (m[1] + k[1]) / 2), k], S.h * .066, S.h * .058, c)
    if g.detail > .35:
        p = lerp(m[0], k[0], .52), lerp(m[1], k[1], .52)
        g.curve([(p[0] - S.h * .029, p[1] - 1), (p[0], p[1] + S.h * .008), (p[0] + S.h * .029, p[1] - 1)], g.width * .7, shade(c, -.45))


def ledger(g, S, c='#7a3b34', page='#eee6d0', k=1.):
    """Sổ kẹp nách tay gần. Đặt ở lớp hat để tay gần đè lên."""
    a, b = S.pts['sh_n'], S.pts['el_n']                  # kẹp giữa bắp tay và sườn: bìa ló ra trước và sau cánh tay
    x, y = lerp(a[0], b[0], .72) + S.f * S.h * .012, lerp(a[1], b[1], .72)
    rot = (math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) - 90) * .6 + 8 * S.f
    out = clamp(((b[0] - a[0]) * S.f / S.h - .02) / .05)      # tay vươn ra trước: sổ nằm lại bên sườn, không theo tay lên mặt
    at = S.trunk(.34, -.030)
    x, y, rot = lerp(x, at[0], out), lerp(y, at[1], out), lerp(rot, -6. * S.f, out)
    with g.at(x, y, rot=rot):
        w, h = S.h * .150 * k, S.h * .104 * k
        g.rect(-w * .5, -h * .5, w, h, c, r=3)
        g.rect(-w * .5 + S.f * w * .03 - (0 if S.f > 0 else -w * .0), h * .26, w * .96, h * .16, page, width=g.width * .6, shade_k=0)


def puffer(g, S, c='#a8432f', rows=4, chest=.088, waist=.090, hip=.082, lo=-.16):
    """Áo phao phồng: các múi ngang căng tròn."""
    k = .80 + .20 * (1 - abs(S.p['yaw']))
    for i in range(rows):
        u1 = lerp(.97, lo, i / rows)
        u0 = lerp(.97, lo, (i + 1) / rows) - .02
        half = (chest, waist, waist, hip, hip)[min(i, 4)] * k * (1. if i else .88)
        m = (u0 + u1) / 2
        g.path(smooth_path([S.trunk(u1, -half * .80), S.trunk(m, -half * 1.06), S.trunk(u0, -half * .82), S.trunk(u0 - .02, .004), S.trunk(u0, half * .86 + S.b['belly'] * .5),
                            S.trunk(m, half * 1.10 + S.b['belly'] * .6), S.trunk(u1, half * .84), S.trunk(u1 + .02, .004)], True), c)
    if g.detail > .35:
        g.curve([S.trunk(.95, .014), S.trunk(.4, .020), S.trunk(lo, .016)], g.width * .8, shade(c, -.45))


def puffer_sleeve(g, S, side='n', c='#a8432f', n=3):
    """Tay áo phao: ba múi phồng."""
    c = shade(c, -.16) if side == 'f' else c
    k = S.b['arm_w'] * S.h
    for i in range(n - 1, -1, -1):
        a, b = _arm_at(S, side, 1.82 * i / n), _arm_at(S, side, 1.82 * (i + 1) / n)
        m = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        g.ellipse(*m, math.dist(a, b) * .60 + k * .16, k * (1.10 - .10 * i), c, rot=math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))


def stethoscope(g, S, c='#33383f', cup='#c3ccd2'):
    pts = [S.trunk(1.0, -.030), S.trunk(.80, -.026), S.trunk(.56, .006), S.trunk(.78, .044), S.trunk(1.0, .040)]
    g.curve(pts, g.width * 2.2, INK)
    g.curve(pts, g.width * 1.1, shade(c, .3))
    a = S.trunk(.56, .006)
    g.line([a, (a[0], a[1] + S.h * .050)], g.width * 1.7, c)
    g.ellipse(a[0], a[1] + S.h * .058, S.h * .013, S.h * .013, cup, width=g.width * .7)


def instrument_case(g, S, c='#3f342f', trim='#8a6a3c'):
    """Bao đàn lớn sau lưng: thân bầu dưới, cần dài vượt đầu. Đặt ở lớp back."""
    x, y = S.trunk(.40, -.070)
    with g.at(x, y, rot=-13 * S.f):
        h = S.h
        g.path(smooth_path([(-.030 * h, -.60 * h), (.030 * h, -.60 * h), (.036 * h, -.32 * h), (.082 * h, -.20 * h), (.070 * h, -.06 * h), (.112 * h, .08 * h), (.086 * h, .20 * h), (0, .235 * h),
                            (-.086 * h, .20 * h), (-.112 * h, .08 * h), (-.070 * h, -.06 * h), (-.082 * h, -.20 * h), (-.036 * h, -.32 * h)], True), c)
        if g.detail > .28:
            g.curve([(-.072 * h, .16 * h), (-.088 * h, .07 * h), (-.050 * h, -.05 * h), (-.058 * h, -.17 * h)], g.width * .8, trim)
            g.line([(-.030 * h, -.40 * h), (.030 * h, -.40 * h)], h * .016, trim)


def cargo_box(g, S, c='#2f7d74', lid='#e2dcc8'):
    """Thùng giao hàng vuông đeo sau lưng, không nhãn hiệu. Đặt ở lớp back."""
    x, y = S.trunk(.98, -.040)
    q = _frame(S, x, y)
    g.poly([q(0, .000), q(-.170, -.012), q(-.176, .200), q(-.004, .206)], c)
    g.poly([q(.004, -.010), q(-.176, -.024), q(-.178, .022), q(.004, .030)], shade(c, .16))
    if g.detail > .3:
        g.line([q(-.090, .034), q(-.092, .200)], g.width * 1.6, lid)


def letter_tube(g, S, c='#8a5a34', cap='#5e3b22'):
    """Ống tre đựng thư đeo chéo sau lưng."""
    a, b = S.trunk(1.12, -.095), S.trunk(.30, .000)
    g.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], S.h * .038, S.h * .036, c)
    t = lerp(a[0], b[0], .10), lerp(a[1], b[1], .10)
    g.limb([a, ((a[0] + t[0]) / 2, (a[1] + t[1]) / 2), t], S.h * .046, S.h * .044, cap)


# ---------------------------------------------------------------- cổ và mặt
def pencil(g, S, c='#d09a3a'):
    """Bút chì gài tai gần."""
    r = _rear(S)
    a, b, d = S.skull(r * 1.12, -.06), S.skull(r * .46, .30), S.skull(r * .34, .365)
    g.line([a, b], S.r * .115 + g.width * 1.2, INK)
    g.line([a, b], S.r * .115, c)
    g.line([b, d], S.r * .07 + g.width, INK)
    g.line([b, d], S.r * .07, '#efd9b0')


def pipe(g, S, c='#5a3420', smoke=True):
    """Tẩu cong ngậm ở khóe miệng, khói mỏng."""
    k = 1 if S.p['yaw'] >= 0 else -1
    x, y = S.face(16 * k - S.yaw * .16, -40)[0]
    s, r = S.f * k, S.r
    pts = [(x, y), (x + s * r * .30, y + r * .16), (x + s * r * .46, y + r * .52), (x + s * r * .66, y + r * .60)]
    g.curve(pts, r * .11 + g.width * 1.3, INK)
    g.curve(pts, r * .11, '#2c2320')
    bx, by = x + s * r * .80, y + r * .46
    g.poly([(bx - r * .20, by - r * .26), (bx + r * .20, by - r * .26), (bx + r * .17, by + r * .16), (bx - r * .02, by + r * .26), (bx - r * .19, by + r * .14)], c, smooth=True)
    g.ellipse(bx, by - r * .24, r * .18, r * .055, '#2a1a12', width=g.width * .6, shade_k=0)
    if smoke and g.detail > .25:
        wisp = [(bx + s * r * .55 * q * q + math.sin(q * 5.2 - g.t * 2.1) * r * .20 * q, by - r * (.26 + 1.9 * q)) for q in (i / 11 for i in range(12))]      # một sợi bốc thẳng từ nõ, càng cao càng loãng
        for n, w, a in ((12, .20, .05), (10, .16, .06), (8, .12, .08), (6, .09, .10), (4, .06, .14)):
            g.c.drawPath(smooth_path(wisp[:n]), g.stroke_paint('#e9e4da', r * w, a, blur=r * w * .45))


def handlebar(g, S, c='#4a2f1f', w=1.):
    """Râu ghi đông: hai đầu vểnh."""
    for s in (-1, 1):
        a, m, b, d = (S.face(s * lon * w, lat)[0] for lon, lat in ((1, -29), (17, -34), (33, -29), (40, -17)))
        if S.face(s * 30 * w, -30)[1] > -.1:
            g.path(smooth_path([a, (lerp(a[0], m[0], .6), a[1] - S.r * .06), m, b, d, (lerp(b[0], d[0], .4), b[1] + S.r * .13), (m[0], m[1] + S.r * .15), (a[0], a[1] + S.r * .13)], True), c, width=g.width * .7)


def wisp_beard(g, S, c='#4b443f', length=.62, n=3, w=.30):
    """Râu thưa vài sợi dưới cằm và hai mép."""
    for i in range(n):
        q = (i - (n - 1) / 2) / max(1, (n - 1) / 2)
        a = S.skull(q * w * .5 + .16 * S.p['yaw'], -.94)
        b = S.skull(q * w * .35 + .20 * S.p['yaw'], -.98 - length * (1 - .25 * abs(q)))
        g.limb([a, ((a[0] + b[0]) / 2 + S.f * q * S.r * .05, (a[1] + b[1]) / 2), b], S.r * .11, S.r * .03, c, outline=False, shade_k=0)
    for s in (-1, 1):
        a, vis = S.face(s * 14, -31)
        b, m = S.face(s * 27, -60)[0], S.face(s * 25, -40)[0]
        if vis > -.05:
            g.limb([a, m, b], S.r * .10, S.r * .03, c, outline=False, shade_k=0)


def stubble(g, S, c='#4a4038', a=.26):
    """Râu lún phún: mảng tối mờ quanh cằm."""
    pts = [S.face(lon, lat)[0] for lon, lat in ((-58, -22), (-34, -30), (0, -27), (34, -30), (58, -22), (44, -52), (0, -78), (-44, -52))]
    g.path(smooth_path(pts, True), c, outline=False, shade_k=0, alpha=a)


def muffler(g, S, c='#8b3f38', wraps=2, high=0., tail=.16, w=.056, side=-1):
    """Khăn quấn dày kín cổ. high: nâng lên che cằm (0..1). Đặt ở lớp face để che cằm."""
    x, y = S.trunk(1.0, side * .030)
    sw = math.sin(g.t * 1.2 + S.x) * S.h * .008
    if tail:
        g.limb([(x, y), (x + side * S.f * S.h * .016 + sw * .5, y + tail * S.h * .55), (x + side * S.f * S.h * .012 + sw, y + tail * S.h)], w * S.h * .78, w * S.h * .92, c)
        if g.detail > .4:
            for i in (-1, 0, 1):
                ex, ey = x + side * S.f * S.h * .012 + sw + i * w * S.h * .28, y + tail * S.h + w * S.h * .30
                g.line([(ex, ey), (ex, ey + S.h * .014)], g.width * .9, c)
    k0, k1 = S.trunk(1.0, 0), S.skull(.06 * S.p['yaw'], -.80)
    for i in range(wraps):
        q = (i / max(1, wraps - 1)) if wraps > 1 else .4
        q = q * (.70 + .55 * high)
        cx, cy = lerp(k0[0], k1[0], q), lerp(k0[1], k1[1], q)
        h = lerp(S.h * .062, max(S.h * .056, S.r * (.42 + .34 * S.b['jaw'])), min(1., q))
        d = S.h * w * .34
        pts = [(cx - h, cy - d * .7), (cx, cy + d * .7), (cx + h, cy - d * .6)]
        g.curve(pts, w * S.h + g.width * 1.5, INK)
        g.curve(pts, w * S.h, shade(c, .05 * i))
        if g.detail > .4:
            g.curve([(px, py - w * S.h * .10) for px, py in pts], g.width * .5, shade(c, -.38))


# ---------------------------------------------------------------- tóc
def shaggy(g, S, c='#2a2220', line=46, back=196, volume=1.05, n=6, spike=.17, sharp=False, fringe=6, start=24, swirl=.0):
    """Tóc bờm xờm hoặc dựng: vòng ngoài răng cưa quanh sọ. back: góc kết thúc sau gáy, spike: độ nhô của lọn."""
    r = _rear(S)
    front = [S.face(a, line - abs(a) * .28 - (fringe if i % 2 else -fringe * .5), 1.02)[0] for i, a in enumerate((-64, -44, -22, 0, 22, 44, 64))]
    W, L = S.b['wide'] * volume, S.b['long'] * volume
    ring = []
    for i in range(2 * n + 1):
        a = math.radians(lerp(start, back, i / (2 * n)) + (swirl * 9 if i % 2 else 0))
        k = 1 + (spike * (1 + .25 * math.sin(i * 2.7)) if i % 2 else 0.)
        ring.append(S.skull(-r * math.cos(a) * W * k, math.sin(a) * L * k))
    pts = (front if r < 0 else front[::-1]) + ring
    from .draw import line_path
    g.path(line_path(pts) if sharp else smooth_path(pts, True), c, shade_k=.22)


def side_hair(g, S, c='#2a2220', length=1.0, w=.34, flip=.0, both=True):
    """Tóc buông hai bên má hoặc sau gáy đến ngang `length` bán kính dưới tâm đầu. Đặt ở lớp hair_back."""
    r = _rear(S)
    k = 1.05
    pts = [S.skull(-r * .80 * k, .35), S.skull(0, 1.0), S.skull(r * 1.02 * k, .45), S.skull(r * (1.10 + flip) * k, -length * .55), S.skull(r * (1.02 + flip * 1.4), -length),
           S.skull(r * .30, -length * 1.02), S.skull(-r * .55, -length * .92 if both else -.2), S.skull(-r * .84, -length * .40 if both else 0.)]
    g.path(smooth_path(pts, True), c, shade_k=.2)


def ponytail(g, S, c='#2a2220', x=1.0, y=.55, length=.95, w=.40, tie='#d8563c', out=.35):
    """Đuôi tóc buộc lệch, nảy theo nhịp."""
    r = _rear(S)
    sw = math.sin(g.t * 1.9 + S.x * .02) * .05
    a, m, b = S.skull(r * x, y), S.skull(r * (x + out + sw), y - length * .38), S.skull(r * (x + out * .75 + sw * 1.6), y - length)
    g.limb([a, m, b], S.r * w, S.r * w * .55, c)
    g.ellipse(*a, S.r * .15, S.r * .17, tie, rot=S.roll, width=g.width * .8)


def tufts(g, S, c='#2a2220', tie='#a8453a', y=.80, r=.30):
    """Hai chỏm tóc trẻ con."""
    for lon in (-1, 1):
        q = S.skull(lon * .66 - .12 * S.p['yaw'], y + .14)
        g.ellipse(*q, S.r * r, S.r * r * 1.05, c)
        t = S.skull(lon * .56 - .12 * S.p['yaw'], y - .06)
        g.line([(t[0] - S.r * .13, t[1]), (t[0] + S.r * .13, t[1])], S.r * .11, tie)


def comb_over(g, S, c='#4a3f38', line=60, n=4):
    """Tóc rẽ thưa: vài lọn vắt ngang đỉnh đầu hói, hai bên tai còn tóc."""
    r = _rear(S)
    g.path(smooth_path([S.face(58 * r, 26)[0], S.skull(r * .62, .62), S.skull(r * 1.00, .34), S.skull(r * 1.03, -.22), S.skull(r * .80, -.30)], True), c, shade_k=.2)
    for i in range(n):
        q = i / max(1, n - 1)
        a = S.skull(r * .78, .62)
        m = S.skull(-r * .02, 1.10 - .13 * q)
        b = S.skull(-r * (.34 + .30 * q), 1.00 - .26 * q)
        g.curve([a, m, b], S.r * lerp(.075, .035, q), c)


# ---------------------------------------------------------------- mũ và khăn
def beanie(g, S, c='#4a5a50', line=34, ear=-14, slump=.18, rib=True, pom=None, volume=1.10):
    """Mũ len kéo che tai, vành gập dày."""
    r = _rear(S)
    rim = [S.face(a, lat, 1.05)[0] for a, lat in ((-84, ear), (-56, line * .42), (-28, line * .90), (0, line), (28, line * .90), (56, line * .42), (78, ear * .4))]
    W, L = S.b['wide'] * volume, S.b['long'] * volume
    ring = [S.skull(-r * .92 * W, .44), S.skull(-r * .62 * W, .92 * L), S.skull(r * .06, L * 1.12), S.skull(r * (.72 + slump) * W, (.98 + slump * .4) * L), S.skull(r * (1.06 + slump * .5) * W, .40), S.skull(r * 1.05 * W, -.10)]
    g.path(smooth_path((rim if r < 0 else rim[::-1]) + ring, True), c, shade_k=.22)
    g.curve(rim, S.r * .27 + g.width * 1.4, INK)
    g.curve(rim, S.r * .27, shade(c, .12))
    if rib and g.detail > .38:
        for a in (-70, -50, -30, -10, 10, 30, 50):
            lat = line * (1 - (abs(a) / 78) ** 2 * 1.05)
            p, q = S.face(a, lat + 6, 1.05), S.face(a, lat - 6, 1.05)
            if p[1] > .05:
                g.line([p[0], q[0]], g.width * .55, shade(c, -.32))
    if pom:
        g.ellipse(*S.skull(r * .30, L * 1.22), S.r * .24, S.r * .23, pom)


def kerchief(g, S, c='#8a4a44', line=44, puff=.22, knot='nape', dots=None):
    """Khăn trùm tóc thợ máy: ôm trán, phồng sau vì tóc búi bên trong. knot: 'nape' hoặc 'top'."""
    r = _rear(S)
    rim = [S.face(a, line - abs(a) * .36, 1.03)[0] for a in (-74, -44, -16, 14, 44, 70)]
    W, L = S.b['wide'] * 1.09, S.b['long'] * 1.07
    ring = [S.skull(-r * .84 * W, .52), S.skull(-r * .52 * W, .92 * L), S.skull(r * .10, L * 1.09), S.skull(r * (.80 + puff * .6) * W, .88 * L), S.skull(r * (1.08 + puff) * W, .30), S.skull(r * (1.02 + puff * .5) * W, -.26), S.skull(r * .86 * W, -.36)]
    x, y = S.skull(r * .98, -.24)
    if knot == 'nape':
        for dx, L2 in ((.34, .62), (.10, .74)):
            g.limb([(x, y), (x + r * S.f * S.r * dx * .8, y + S.r * L2 * .5), (x + r * S.f * S.r * dx, y + S.r * L2)], S.r * .16, S.r * .26, c)
    g.path(smooth_path((rim if r < 0 else rim[::-1]) + ring, True), c, shade_k=.22)
    if g.detail > .38:
        g.curve([S.skull(-r * .60, .66), S.skull(r * .20, .74), S.skull(r * .92, .16)], g.width * .6, shade(c, -.38))
        g.curve([S.skull(-r * .30, .92), S.skull(r * .42, .90), S.skull(r * 1.02, .34)], g.width * .6, shade(c, -.38))
        if dots:
            rnd = g.rng('chấm')
            with g.clip(smooth_path((rim if r < 0 else rim[::-1]) + ring, True)):
                for i in range(12):
                    p = S.skull(r * lerp(-.45, 1.05, (i % 4 + .5 + rnd.uniform(-.2, .2)) / 4), lerp(.98, .15, (i // 4 + .5 + rnd.uniform(-.2, .2)) / 3))
                    g.ellipse(*p, S.r * .040, S.r * .040, dots, outline=False, shade_k=0)
    if knot == 'top':
        p = S.skull(-r * .22, 1.02)
        for s in (-1, 1):
            g.poly([p, (p[0] + s * S.r * .16, p[1] - S.r * .42), (p[0] + s * S.r * .46, p[1] - S.r * .30), (p[0] + s * S.r * .30, p[1] - S.r * .02)], c, smooth=True)
        g.ellipse(*p, S.r * .15, S.r * .13, c)


def wrapped_face(g, S, c='#2b2622', peak=1.24, open_lat=46, chin=-62, beak=.0, tails=True, edge=None, drape=0., wide=1.16):
    """Khăn trùm kín đầu chừa mặt. beak > 0: gấp mỏ nhọn giữa trán (khăn mỏ quạ). drape: phủ xuống vai theo H."""
    r = _rear(S)
    if tails:
        x, y = S.skull(r * .70, -.72)
        for dx, L in ((.50, .70), (.24, .92)):
            g.limb([(x, y), (x + r * S.f * S.r * dx * .8, y + S.r * L * .5), (x + r * S.f * S.r * dx, y + S.r * L)], S.r * .20, S.r * .30, c)
    W = S.b['wide'] * wide
    top = S.skull(.12 * S.p['yaw'] - r * beak * .16, peak * S.b['long'])
    outer = [top, S.skull(-r * .74 * W, .72 * peak), S.skull(-r * .99 * W, .10), S.skull(-r * .86 * W, -.62), S.skull(-r * .40, -1.20), S.skull(r * .30, -1.24),
             S.skull(r * .94 * W, -.86), S.skull(r * 1.12 * W, -.10), S.skull(r * .92 * W, .74)]
    inner = [S.face(a, lat, 1.)[0] for a, lat in ((0, open_lat + beak * 16), (24, open_lat - 9 - beak * 6), (47, 12), (48, -22), (26, chin + 14), (0, chin), (-26, chin + 14), (-48, -22), (-47, 12), (-24, open_lat - 9 - beak * 6))]
    g.path(_hole(outer, inner), c, shade_k=.2)
    if drape:
        a, b = S.trunk(1.05, -.060), S.trunk(1.05, .066)
        y = S.pts['chest'][1] + drape * S.h
        g.poly([a, S.trunk(.98, -.100), (S.trunk(.8, -.112)[0], y), (S.trunk(.8, .0)[0], y + S.h * .024), (S.trunk(.8, .112)[0], y - S.h * .008), S.trunk(.98, .102), b, S.trunk(1.09, .004)], c, smooth=True)
    if g.detail > .35:
        g.curve([S.skull(-r * .30, 1.02 * peak * .9), S.skull(r * .48, .86), S.skull(r * .98, .10)], g.width * .6, shade(c, .20))
        if beak:
            g.curve([S.face(-24, open_lat - 3 - beak * 6)[0], S.face(0, open_lat + beak * 16 + 5)[0], S.face(24, open_lat - 3 - beak * 6)[0]], g.width * .7, shade(c, .30))
            g.curve([top, S.face(0, open_lat + beak * 16 + 12)[0], S.face(0, open_lat + beak * 16)[0]], g.width * .6, shade(c, .22))
        if edge:
            g.path(smooth_path(inner, True), c, outline=edge, shade_k=0, alpha=0.)


def vietnamese_turban(g, S, c='#2a2422', tail='#1f1a19', hair='#1f1a19'):
    """Khăn vấn: vành tròn quấn quanh đầu, đuôi gà thò sau gáy."""
    r = _rear(S)
    cap_hair(g, S, hair, line=52, back=-.18, part=0.)
    sw = math.sin(g.t * 1.5) * .04
    g.limb([S.skull(r * .96, .30), S.skull(r * (1.36 + sw), -.12), S.skull(r * (1.22 + sw), -.62)], S.r * .20, S.r * .07, tail)
    pts = [S.skull(r * 1.02, .22), S.skull(r * .66, .76), S.skull(0, .98), S.skull(-r * .62, .84), S.skull(-r * .94, .42)]
    g.curve(pts, S.r * .30 + g.width * 1.5, INK)
    g.curve(pts, S.r * .30, c)
    if g.detail > .4:
        for k in (.18, .40, .62, .84):
            i = k * 4
            j = min(3, int(i))
            p = lerp(pts[j][0], pts[j + 1][0], i - j), lerp(pts[j][1], pts[j + 1][1], i - j)
            g.line([(p[0] - S.r * .05, p[1] - S.r * .13), (p[0] + S.r * .07, p[1] + S.r * .12)], g.width * .5, shade(c, .24))


def chin_strap(g, S, c='#8a6a3c', w=.045, y=.40):
    """Quai mũ vòng dưới cằm."""
    pts = [S.face(-62, y * 40)[0], S.face(-50, -34)[0], S.skull(.10 * S.p['yaw'], -1.10), S.face(50, -34)[0], S.face(62, y * 40)[0]]
    g.curve(pts, S.r * w + g.width * .7, c)


def bowler(g, S, c='#2b2829', band='#4a4242'):
    """Mũ quả dưa: chóp tròn cứng, vành cuộn hai bên."""
    r = S.r
    with g.at(*S.skull(0, .74), rot=S.roll):
        g.path(smooth_path([(-r * .90, 0), (-r * .92, -r * .46), (-r * .56, -r * .92), (0, -r * 1.04), (r * .56, -r * .92), (r * .92, -r * .46), (r * .90, 0)], True), c)
        g.curve([(-r * .88, -r * .09), (0, r * .03), (r * .88, -r * .09)], r * .15, band, cap='butt')
        g.path(smooth_path([(-r * 1.34, -r * .20), (-r * 1.10, r * .04), (0, r * .16), (r * 1.10, r * .04), (r * 1.34, -r * .20), (r * 1.22, r * .14), (0, r * .30), (-r * 1.22, r * .14)], True), c)


def felt_hat(g, S, c='#6b6250', band='#4a4234', droop=.16):
    """Mũ nỉ mềm: vành rủ, chóp lõm giữa."""
    r, s = S.r, S.f * (1 if S.p['yaw'] >= 0 else -1)
    with g.at(*S.skull(0, .58), rot=S.roll):
        g.path(smooth_path([(-r * .92, 0), (-r * .90, -r * .52), (-r * .60, -r * .80), (-r * .10, -r * .66), (r * .42, -r * .84), (r * .88, -r * .48), (r * .92, 0)], True), c)
        g.curve([(-r * .90, -r * .10), (0, r * .02), (r * .90, -r * .10)], r * .16, band, cap='butt')
        g.path(smooth_path([(-s * r * 1.50, r * (.06 + droop)), (-s * r * .92, -r * .08), (0, r * .04), (s * r * .95, -r * .06), (s * r * 1.62, r * (.10 + droop * 1.4)),
                            (s * r * .98, r * .20), (0, r * .24), (-s * r * .96, r * .16)], True), c)


def crest_helmet(g, S, c='#6f7d88'):
    """Mũ sắt tròn có sống và vành ngắn, kiểu bộ binh Pháp 1915, để trơn không huy hiệu."""
    r, s = S.r, S.f * (1 if S.p['yaw'] >= 0 else -1)
    with g.at(*S.skull(0, .44), rot=S.roll):
        g.path(smooth_path([(-r * 1.02, 0), (-r * 1.00, -r * .50), (-r * .58, -r * .92), (0, -r * 1.02), (r * .58, -r * .92), (r * 1.00, -r * .50), (r * 1.02, 0)], True), c)
        g.path(smooth_path([(-s * r * .88, -r * .66), (-s * r * .30, -r * 1.12), (s * r * .34, -r * 1.14), (s * r * .74, -r * .80), (s * r * .30, -r * .98), (-s * r * .34, -r * .97)], True), shade(c, .12), width=g.width * .8)
        g.path(smooth_path([(-s * r * 1.34, r * .20), (-s * r * 1.02, -r * .06), (0, r * .02), (s * r * 1.02, -r * .05), (s * r * 1.40, r * .12), (s * r * .98, r * .16), (0, r * .20), (-s * r * 1.0, r * .22)], True), c)


def nurse_veil(g, S, c='#f1eee6', band='#ffffff'):
    """Khăn trắng dài phủ vai của nữ hộ lý, viền trán."""
    r = _rear(S)
    sw = math.sin(g.t * 1.1) * .03
    rim = [S.face(a, 46 - abs(a) * .30, 1.04)[0] for a in (-78, -50, -20, 10, 40, 66)]
    y1 = S.trunk(.70, -.090)
    ring = [S.skull(-r * .92, .50), S.skull(-r * .58, 1.02), S.skull(r * .10, 1.20), S.skull(r * .86, 1.00), S.skull(r * 1.24, .20), S.skull(r * (1.30 + sw), -.80),
            (y1[0] - S.f * S.h * (.030 + sw * .1), y1[1]), (y1[0] + S.f * S.h * .058, y1[1] + S.h * .010), S.skull(r * .78, -1.06), S.skull(r * .92, -.36)]
    g.path(smooth_path((rim if r < 0 else rim[::-1]) + ring, True), c, shade_k=.16)
    g.curve(rim, S.r * .17 + g.width * 1.1, INK)
    g.curve(rim, S.r * .17, band)
    if g.detail > .35:
        g.curve([S.skull(r * .70, .70), S.skull(r * 1.06, -.10), S.skull(r * (1.08 + sw), -1.00)], g.width * .6, shade(c, -.28))


def official_cap(g, S, c='#23201f', trim='#7d3b2f', h=.20):
    """Mũ quan thấp: vành ôm trán, chóp dẹt ngả ra sau, dải buộc dưới cằm."""
    r, s = S.r, S.f * (1 if S.p['yaw'] >= 0 else -1)
    chin_strap(g, S, trim, w=.050, y=.45)
    k = clamp(abs(S.p['yaw']) * 1.8)            # nhìn chính diện thì chóp cân, quay nghiêng mới thấy ngả ra sau
    with g.at(*S.skull(0, .66), rot=S.roll):
        g.poly([(s * r * .86, -r * .02), (s * r * lerp(.92, .74, k), -r * (h + .44)), (-s * r * .92, -r * (h + .44 + .14 * k)), (-s * r * lerp(.92, 1.22, k), -r * (h + .30)), (-s * r * .88, r * .02)], c, smooth=False)
        g.line([(s * r * .80, -r * (h + .26)), (-s * r * lerp(.86, 1.12, k), -r * (h + .26))], g.width * .8, shade(c, .30))
        g.curve([(-r * .88, r * .02), (0, r * .10), (r * .88, r * .02)], r * .28 + g.width * 1.3, INK)
        g.curve([(-r * .88, r * .02), (0, r * .10), (r * .88, r * .02)], r * .28, c)
        if g.detail > .35:
            g.curve([(-r * .86, r * .10), (0, r * .19), (r * .86, r * .10)], r * .05, trim)


def tall_wrap(g, S, c='#5b4a5e', h=.62, stripe=None, y0=.58):
    """Khăn vấn cao: ba vòng vải chồng, hơi ngả ra sau. y0: độ cao vòng dưới cùng (nâng lên để lộ mày)."""
    r = _rear(S)
    for i in range(3):
        k = i / 2
        cx, y = r * (.06 + .16 * k), y0 + h * k
        w = .92 - .20 * k
        pts = [S.skull(cx - w, y - .06 + .10 * (1 - k) * (0 if r < 0 else 1)), S.skull(cx - w * .3, y + .10), S.skull(cx + w * .4, y + .10), S.skull(cx + w, y - .04)]
        g.curve(pts, S.r * .36 + g.width * 1.4, INK)
        g.curve(pts, S.r * .36, shade(c, .06 * i))
        if stripe and g.detail > .35:
            g.curve([(x, yy + S.r * .08) for x, yy in pts], g.width * .7, stripe)
    g.ellipse(*S.skull(r * .22, y0 + .04 + h * 1.18), S.r * .46, S.r * .20, shade(c, .10), rot=S.roll)
    x, y = S.skull(r * .96, y0 - .12)
    g.limb([(x, y), (x + r * S.f * S.r * .22, y + S.r * .34), (x + r * S.f * S.r * .16, y + S.r * .74)], S.r * .18, S.r * .26, c)


def leather_cap(g, S, c='#7b4a30', tilt=-13, flap=True):
    """Mũ da ghép múi đội lệch, có mảnh che tai và núm đỉnh."""
    r, s = S.r, S.f * (1 if S.p['yaw'] >= 0 else -1)
    if flap:                                    # mảnh che tai bám đúng vị trí tai nên quay mặt không che mắt
        for lon in (_rear(S) * 84, -_rear(S) * 84):
            q, vis = S.face(lon, 2, 1.05)
            if vis > -.55 and (lon * _rear(S) > 0 or abs(S.p['yaw']) < .12):
                g.ellipse(q[0], q[1], r * .24, r * .46, shade(c, -.12), rot=S.roll)
    with g.at(*S.skull(0, .56), rot=S.roll + tilt * S.f):
        g.path(smooth_path([(-r * 1.02, r * .06), (-r * 1.00, -r * .46), (-r * .52, -r * .86), (0, -r * .98), (r * .52, -r * .86), (r * 1.00, -r * .46), (r * 1.02, r * .06), (0, r * .20)], True), c)
        g.ellipse(0, -r * 1.02, r * .13, r * .12, shade(c, .1))
        if g.detail > .35:
            for k in (-.46, 0, .46):
                g.curve([(k * r * .3, -r * .92), (k * r * 1.1, -r * .46), (k * r * 1.6, r * .06)], g.width * .65, shade(c, -.5))
        g.curve([(-r * 1.00, r * .02), (0, r * .16), (r * 1.00, r * .02)], r * .16, shade(c, -.30), cap='butt')


def headband(g, S, c='#c9b98f', w=.24, y=30, tails=True):
    """Khăn buộc trán, hai đầu thắt sau gáy."""
    r = _rear(S)
    if tails:
        x, yy = S.skull(r * .98, .30)
        for dx, L in ((.46, .30), (.34, .62)):
            g.limb([(x, yy), (x + r * S.f * S.r * dx * .7, yy + S.r * L * .5), (x + r * S.f * S.r * dx, yy + S.r * L)], S.r * .10, S.r * .18, c)
    pts = [S.face(a, y - abs(a) * .12, 1.05)[0] for a in (-84, -50, -16, 18, 50, 76)]
    if r > 0:
        pts = pts[::-1]
    g.curve(pts, S.r * w + g.width * 1.3, INK)
    g.curve(pts, S.r * w, c)


def soft_cap(g, S, c='#4a5668', tails=True):
    """Mũ vải mềm học trò: chóp vuông xẹp ngả sau, hai dải rủ."""
    r = _rear(S)
    sw = math.sin(g.t * 1.3) * .05
    if tails:
        x, y = S.skull(r * .92, .46)
        for dx, L in ((.42, 1.10), (.18, 1.28)):
            g.limb([(x, y), (x + r * S.f * S.r * (dx + sw) * .8, y + S.r * L * .5), (x + r * S.f * S.r * (dx + sw), y + S.r * L)], S.r * .15, S.r * .20, c)
    rim = [S.face(a, 42 - abs(a) * .20, 1.04)[0] for a in (-78, -46, -14, 18, 48, 72)]
    ring = [S.skull(-r * .82, .66), S.skull(-r * .70, 1.24), S.skull(r * .02, 1.40), S.skull(r * .74, 1.52), S.skull(r * 1.26, 1.16), S.skull(r * 1.12, .60), S.skull(r * 1.02, .16)]
    g.path(smooth_path((rim if r < 0 else rim[::-1]) + ring, True), c, shade_k=.2)
    if g.detail > .35:
        g.curve([S.skull(-r * .60, .98), S.skull(r * .20, 1.04), S.skull(r * 1.02, .82)], g.width * .7, shade(c, -.4))
    g.curve(rim, S.r * .17, shade(c, -.22))


def peaked_cap(g, S, c='#2f3f52', peak='#1c1e24', band='#54657a', k=1.):
    """Mũ nhân viên có lưỡi trai, chóp phẳng loe, để trơn không phù hiệu."""
    r, s = S.r * k, S.f * (1 if S.p['yaw'] >= 0 else -1)
    with g.at(*S.skull(0, .66), rot=S.roll):
        g.path(smooth_path([(-s * r * .92, -r * .20), (-s * r * 1.16, -r * .62), (-s * r * .50, -r * .86), (s * r * .50, -r * .94), (s * r * 1.20, -r * .74), (s * r * .94, -r * .24)], True), c)
        g.poly([(-s * r * .92, r * .06), (-s * r * .94, -r * .28), (s * r * .94, -r * .30), (s * r * .94, r * .02)], band, smooth=False)
        g.path(smooth_path([(s * r * .22, r * .00), (s * r * .96, -r * .06), (s * r * 1.46, r * .16), (s * r * .96, r * .20), (s * r * .40, r * .16)], True), peak)


def chef_cap(g, S, c='#efeae0'):
    """Mũ vải bếp xẹp, không phải mũ cao tầng."""
    r = _rear(S)
    ring = [S.skull(-r * .90, .56), S.skull(-r * 1.06, .98), S.skull(-r * .60, 1.34), S.skull(r * .10, 1.40), S.skull(r * .82, 1.36), S.skull(r * 1.26, 1.00), S.skull(r * 1.06, .50)]
    g.path(smooth_path([S.skull(-r * .5, .52), *ring, S.skull(r * .4, .52)], True), c, shade_k=.16)
    rim = [S.face(a, 50 - abs(a) * .20, 1.05)[0] for a in (-80, -46, -14, 18, 48, 74)]
    g.curve(rim, S.r * .28 + g.width * 1.4, INK)
    g.curve(rim, S.r * .28, shade(c, -.08))
    if g.detail > .35:
        for q in (-.4, .1, .6):
            g.curve([S.skull(r * q, .74), S.skull(r * (q + .05), 1.00), S.skull(r * (q - .02), 1.20)], g.width * .55, shade(c, -.30))


def round_helmet(g, S, c='#c94f35', visor='#2a3138', stripe='#efe9da'):
    """Mũ bảo hiểm tròn nửa đầu, kính gạt lên trán, quai cằm."""
    r, s = S.r, S.f * (1 if S.p['yaw'] >= 0 else -1)
    chin_strap(g, S, '#2a2a2e', w=.075, y=.2)
    with g.at(*S.skull(0, .16), rot=S.roll):
        g.path(smooth_path([(-s * r * 1.20, r * .30), (-s * r * 1.28, -r * .44), (-s * r * .78, -r * 1.16), (0, -r * 1.34), (s * r * .82, -r * 1.12), (s * r * 1.18, -r * .50), (s * r * 1.02, -r * .22),
                            (s * r * .20, -r * .26), (-s * r * .50, -r * .16), (-s * r * .74, r * .34)], True), c)
        g.curve([(-s * r * .86, -r * 1.00), (0, -r * 1.16), (s * r * .86, -r * .92)], r * .13, stripe)
        g.path(smooth_path([(-s * r * .10, -r * .48), (s * r * .60, -r * .58), (s * r * 1.30, -r * .46), (s * r * 1.34, -r * .20), (s * r * .64, -r * .18), (-s * r * .06, -r * .22)], True), visor)
        g.curve([(s * r * .10, -r * .40), (s * r * .60, -r * .47), (s * r * 1.02, -r * .41)], r * .06, '#8fa6b2')


def hood_down(g, S, c='#e3b23c', k=1.):
    """Mũ trùm lật ra sau gáy."""
    x, y = S.trunk(1.02, -.040)
    q0 = _frame(S, x, y)
    q = lambda px, py: q0(px * k, py * k)
    g.poly([q(.030, -.020), q(-.030, -.040), q(-.080, -.010), q(-.074, .040), q(-.020, .056), q(.036, .030)], c, smooth=True)
    if g.detail > .35:
        g.curve([q(.016, -.012), q(-.034, -.016), q(-.060, .012)], g.width * .7, shade(c, -.4))



def tool_sheath(g, S, c='#5a3b26', grip='#c8a56a', u=.06, v=-.030, h=.105):
    """Bao da đựng dao khắc thẻ của thợ ghi chép, đeo hông; đồ nghề viết, không phải vũ khí."""
    x, y = S.trunk(u, v)
    q = _frame(S, x, y)
    sw = math.sin(g.t * 1.8) * .003
    g.line([q(0, -.012), q(-.002, .020)], g.width * 1.3, shade(c, -.3))
    g.limb([q(-.004, .016), q(-.006 + sw, .034), q(-.008 + sw, .052)], S.h * .017, S.h * .020, grip)
    g.limb([q(-.008 + sw, .050), q(-.012 + sw, h * .8), q(-.016 + sw * 2, h + .020)], S.h * .031, S.h * .018, c)


def pockets(g, S, c='#8d7950', at=((.62, .034), (.62, -.026)), w=.034, h=.036):
    """Túi áo đắp có nắp."""
    if g.detail < .28:
        return
    for u, v in at:
        q = _frame(S, *S.trunk(u, v))
        g.poly([q(-w * .5, 0), q(w * .5, 0), q(w * .5, h), q(-w * .5, h)], c, width=g.width * .6, shade_k=0)
        g.line([q(-w * .5, h * .34), q(w * .5, h * .34)], g.width * .55, shade(c, -.5))



def tie(g, S, c='#7b3433'):
    """Cà vạt ngắn luồn trong gi lê."""
    a, b = S.trunk(.97, .010), S.trunk(.60, .024 + S.b['belly'] * .7)
    g.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], S.h * .012, S.h * .022, c)
    g.ellipse(*a, S.h * .011, S.h * .010, c, width=g.width * .7)


def front_flaps(g, S, c='#6a4630', length=.21, gap=.018, tie_c=None, muc=()):
    """Hai vạt trước áo tứ thân buông rời hai bên, lộ váy ở giữa. muc: vết mực (ngang, dọc theo vạt, cỡ) thấm trên vạt gần, đi theo vạt và không tràn ra ngoài mép."""
    sw = math.sin(g.t * 1.3 + S.x * .02) * .005
    for s, k in ((-1, 1.), (1, .92)):
        x, y = S.trunk(.10, s * gap + .006)
        q = _frame(S, x, y)
        L = length * k
        edge = [q(-.022 * 1., 0), q(.022, 0), q(s * .020 + .026 + sw, L * .96), q(s * .020 - .024 + sw, L)]
        g.poly(edge, c, width=g.width * .85)
        if muc and s < 0:
            with g.clip(line_path(edge)):
                for u, v, r in muc:
                    o = (s * .020 + sw) * v + u
                    g.poly([q(o + .016 * r * m * math.cos(a), L * v + .018 * r * m * math.sin(a)) for a, m in ((0, 1.), (.9, .8), (1.8, 1.1), (2.7, .8), (3.6, 1.05), (4.5, .75), (5.4, 1.1))],
                           '#1d2233', outline=False, smooth=True, shade_k=0, alpha=.86)
        if tie_c:
            g.line([q(-.02, L * .1), q(.02, L * .1)], S.h * .010, tie_c)


def hat_wear(g, S, c='#8a6f3c', y=.56, w=1.95, h=.80, up=0.):
    """Nón cũ: một mảng lá sờn và vành sứt."""
    if g.detail < .3:
        return
    with g.at(*S.skull(-.02, y), rot=S.roll - S.f * up):
        r = S.r
        g.poly([(-r * w * .52, -r * .34), (-r * w * .30, -r * .58), (-r * w * .20, -r * .30), (-r * w * .40, -r * .10)], c, outline=shade(c, -.4), width=g.width * .5, shade_k=0)
        g.line([(r * w * .80, r * .06), (r * w * .70, r * .20)], g.width * .8)


def quilt(g, S, c='#707b66', n=3):
    """Đường chần áo bông."""
    if g.detail < .3:
        return
    b = S.b['belly']
    for i in range(n):
        u = lerp(.76, .10, i / max(1, n - 1))
        k = math.sin(math.pi * min(1., max(0., (1 - u) * .9)))
        g.curve([S.trunk(u, -.050), S.trunk(u - .05, .008 + b * .4), S.trunk(u, .048 + b * k)], g.width * .75, shade(c, -.42))
    g.curve([S.trunk(.92, .014), S.trunk(.45, .020 + b * .7), S.trunk(-.02, .022 + b * .5)], g.width * .9, shade(c, -.5))


def field_pack(g, S, c='#8a7a58', roll='#6f7f8e', strap_c='#4b3524'):
    """Ba lô lính cuộn chăn trên nóc, cà mèn treo ngoài. Đặt ở lớp back."""
    x, y = S.trunk(.98, -.040)
    q = _frame(S, x, y)
    g.poly([q(.006, .010), q(-.112, .004), q(-.122, .190), q(.000, .196)], c)
    g.poly([q(.006, .008), q(-.114, .002), q(-.116, .088), q(-.006, .092)], shade(c, .10), width=g.width * .8)
    g.limb([q(.014, -.012), q(-.056, -.026), q(-.128, -.006)], S.h * .070, S.h * .066, roll)
    for dx in (-.030, -.090):
        g.line([q(dx, -.056), q(dx - .004, .100)], S.h * .010, strap_c)
    g.ellipse(*q(-.140, .110), S.h * .030, S.h * .040, '#9a9c98')


def turned_flap(g, S, c='#7f93a6', inner='#5f7183', length=.27, u=.08):
    """Vạt trước áo choàng vén cài ra sau, lộ quần."""
    a, b = S.trunk(u, .004), S.trunk(u, .056)
    kn = S.pts['kn_f']
    y = a[1] + length * S.h
    x = lerp(a[0], kn[0], .55)
    g.poly([a, b, (b[0] + S.f * S.h * .016, lerp(a[1], y, .55)), (x + S.f * S.h * .004, y - S.h * .055)], inner, width=g.width * .8)
    g.poly([a, (x + S.f * S.h * .004, y - S.h * .055), (x - S.f * S.h * .052, y - S.h * .030), (lerp(a[0], x, .3) - S.f * S.h * .012, lerp(a[1], y, .45))], shade(c, .10), width=g.width * .8)


def bun_tie(g, S, c='#8a5a3a', x=-.24, y=.98):
    p = S.skull(x * _behind(S), y)
    g.line([(p[0] - S.r * .20, p[1] + S.r * .02), (p[0] + S.r * .20, p[1] - S.r * .02)], S.r * .13 + g.width, INK)
    g.line([(p[0] - S.r * .20, p[1] + S.r * .02), (p[0] + S.r * .20, p[1] - S.r * .02)], S.r * .13, c)


def bandage(g, S, side='n', c='#efe6d2', at=1.02):
    """Băng vải quanh gối: chỗ đau cũ khiến đi tập tễnh."""
    a, k, n = S.pts['pelvis'], S.pts['kn_' + side], S.pts['an_' + side]
    p, q = (lerp(a[0], k[0], .84), lerp(a[1], k[1], .84)), (lerp(k[0], n[0], .20), lerp(k[1], n[1], .20))
    w = S.b['leg_w'] * S.h
    g.limb([p, k, q], w * 1.22, w * 1.18, c)
    if g.detail > .4:
        for t in (-.3, .3):
            m = lerp(p[0], q[0], .5 + t * .8), lerp(p[1], q[1], .5 + t * .8)
            g.line([(m[0] - w * .5, m[1] + w * .16), (m[0] + w * .5, m[1] - w * .16)], g.width * .55, shade(c, -.38))


def bald_fringe(g, S, c='#d8d2c6'):
    """Đầu hói: chỉ còn viền tóc quanh gáy và trên tai."""
    r = _rear(S)
    g.path(smooth_path([S.face(56 * r, 16)[0], S.skull(r * .50, .58), S.skull(r * .84, .66), S.skull(r * 1.05, .22), S.skull(r * 1.02, -.34), S.skull(r * .72, -.30)], True), c, shade_k=.2)
    if g.detail > .4:
        g.curve([S.skull(-r * .30, .80), S.skull(-r * .02, .86), S.skull(r * .22, .82)], g.width * .5, shade(S.spec.get('skin', '#e8c49a') if hasattr(S, 'spec') else '#cfa074', -.3))



def hand_stick(g, S, side='n', c='#c79a5a', length=.17, turn=62, w=.013):
    """Que ngắn cầm trong tay (que gõ, dùi trống con). turn: góc so với cẳng tay."""
    el, ha = S.pts['el_' + side], S.pts['ha_' + side]
    a = math.atan2(ha[1] - el[1], ha[0] - el[0]) - math.radians(turn) * S.f
    L = length * S.h
    p, q = (ha[0] - math.cos(a) * L * .22, ha[1] - math.sin(a) * L * .22), (ha[0] + math.cos(a) * L, ha[1] + math.sin(a) * L)
    g.line([p, q], w * S.h + g.width * 1.3, INK)
    g.line([p, q], w * S.h, c)
    g.ellipse(*q, w * S.h * 1.0, w * S.h * 1.0, c, width=g.width * .7)



def high_knot(g, S, c='#1c1718', h=.95):
    """Búi tóc cao hai vòng. Đặt ở lớp hair_back."""
    r = _rear(S)
    a, b = S.skull(r * .10, .95), S.skull(r * .30, 1.02 + h)
    g.limb([a, S.skull(r * .16, 1.05 + h * .45), b], S.r * .52, S.r * .40, c)
    g.ellipse(*S.skull(r * .52, 1.00 + h * .86), S.r * .40, S.r * .25, c, rot=S.roll + 18 * S.f * -r)
    if g.detail > .35:
        g.curve([S.skull(r * -.06, 1.10 + h * .30), S.skull(r * .20, 1.18 + h * .30), S.skull(r * .42, 1.10 + h * .30)], g.width * .7, shade(c, .35))


def hair_pins(g, S, c='#e0b85a', gem='#6fae9a'):
    """Trâm cài ngang búi tóc, một chuỗi hạt rủ."""
    r = _rear(S)
    a, b = S.skull(-r * .50, 1.36), S.skull(r * .86, 1.24)
    g.line([a, b], S.r * .075 + g.width * 1.2, INK)
    g.line([a, b], S.r * .075, c)
    g.ellipse(*a, S.r * .13, S.r * .13, gem, width=g.width * .7)
    sw = math.sin(g.t * 2.1 + S.x * .02) * .05
    for i in range(3):
        p = S.skull(-r * (.50 + sw * (i + 1) * .4), 1.36 - .20 * (i + 1))
        g.ellipse(p[0], p[1], S.r * .055, S.r * .065, c, width=g.width * .5, shade_k=0)


def leather_apron(g, S, c='#7a4f30', length=.24):
    """Tạp dề da phồng theo bụng, có đường khâu."""
    b = S.b['belly']
    top = [S.trunk(.70, -.020), S.trunk(.74, .040 + b * .3)]
    lo = S.trunk(.02, -.030), S.trunk(.02, .066 + b * .7)
    y = lo[0][1] + length * S.h
    pts = [top[0], top[1], S.trunk(.42, .058 + b * 1.02), lo[1], (lo[1][0] + S.f * S.h * .006, y), ((lo[0][0] + lo[1][0]) / 2, y + S.h * .012), (lo[0][0] - S.f * S.h * .008, y), lo[0], S.trunk(.40, -.030)]
    g.path(smooth_path(pts, True), c)
    if g.detail > .35:
        g.curve([S.trunk(.62, -.008), S.trunk(.36, .026 + b * .9), (lerp(lo[0][0], lo[1][0], .72), y - S.h * .02)], g.width * .6, shade(c, .28))


def short_cape(g, S, c='#9c8a55', length=.155):
    """Áo choàng cỏ ngắn phủ vai, gấu tua."""
    a, b = S.trunk(1.04, -.036), S.trunk(1.04, .040)
    y = S.pts['chest'][1] + length * S.h
    x0, x1 = S.trunk(.55, -.112)[0], S.trunk(.55, .086)[0]
    hem = []
    for i in range(9):
        k = i / 8
        hem.append((lerp(x0, x1, k), y - S.h * .018 * math.sin(math.pi * k) * -1 + (S.h * .012 if i % 2 else -S.h * .006)))
    g.poly([b, (lerp(b[0], x1, .75), lerp(b[1], y, .38)), *hem[::-1], (lerp(a[0], x0, .75), lerp(a[1], y, .38)), a], c)
    if g.detail > .35:
        for k in (.2, .42, .64, .84):
            g.line([(lerp(a[0], b[0], k), lerp(a[1], b[1], k) + S.h * .03), (lerp(x0, x1, k), y - S.h * .010)], g.width * .55, shade(c, -.38))


def side_clip(g, S, c='#f2c12e', tuft='#2b2224'):
    """Tóc cặp lệch: chỏm tóc nhô một bên, kẹp màu nổi."""
    r = _rear(S)
    sw = math.sin(g.t * 1.8 + S.x * .02) * .03
    a, b = S.skull(r * .60, .78), S.skull(r * (1.42 + sw), 1.02)
    g.limb([a, S.skull(r * 1.08, 1.10), b], S.r * .42, S.r * .20, tuft)
    p, q = S.skull(r * .46, .92), S.skull(r * .88, .66)
    g.line([p, q], S.r * .16 + g.width * 1.2, INK)
    g.line([p, q], S.r * .16, c)


def neck_tube(g, S, c='#3f6f7a'):
    """Khăn ống cao tới cằm, nhăn ngang."""
    k0, k1 = S.trunk(.96, .004), S.skull(.05 * S.p['yaw'], -.74)
    w = max(S.h * .052, S.r * .56)
    g.poly([(k0[0] - w * 1.12, k0[1]), (k1[0] - w * 1.02, k1[1] - S.r * .02), (k1[0], k1[1] + S.r * .16), (k1[0] + w * 1.02, k1[1] - S.r * .02), (k0[0] + w * 1.12, k0[1]), (k0[0], k0[1] + S.h * .026)], c, smooth=True)
    if g.detail > .35:
        for q in (.35, .68):
            y, x = lerp(k0[1], k1[1], q), lerp(k0[0], k1[0], q)
            g.curve([(x - w * .85, y - S.r * .02), (x, y + S.r * .12), (x + w * .85, y - S.r * .02)], g.width * .7, shade(c, -.38))


def pouch(g, S, c='#446c7a'):
    """Túi bụng áo nỉ."""
    b = S.b['belly']
    g.poly([S.trunk(.30, -.030), S.trunk(.30, .044 + b), S.trunk(-.04, .056 + b), S.trunk(-.04, -.040)], c, width=g.width * .8)


def hoodie(g, S, c='#4f7a8a', lining=None):
    """Mũ áo nỉ trùm đầu, chừa khuôn mặt và ít tóc mái."""
    r = _rear(S)
    top = S.skull(r * .12, 1.26)
    outer = [top, S.skull(-r * .62, 1.04), S.skull(-r * 1.02, .40), S.skull(-r * .92, -.42), S.skull(-r * .42, -1.12), S.skull(r * .36, -1.22), S.skull(r * 1.04, -.92), S.skull(r * 1.30, -.10), S.skull(r * 1.06, .82)]
    inner = [S.face(a, lat, 1.)[0] for a, lat in ((0, 62), (34, 44), (58, 14), (54, -26), (30, -54), (0, -72), (-30, -54), (-54, -26), (-58, 14), (-34, 44))]
    g.path(_hole(outer, inner), c, shade_k=.2)
    if g.detail > .35:
        g.curve([S.skull(r * .60, .96), S.skull(r * 1.02, .20), S.skull(r * .82, -.72)], g.width * .7, shade(c, -.38))


def drawstrings(g, S, c='#efe8d8'):
    sw = math.sin(g.t * 1.6 + S.x * .02) * .004
    for v, L in ((-.010, .105), (.026, .085)):
        a = S.trunk(.98, v)
        b = a[0] + S.f * sw * S.h, a[1] + L * S.h
        g.line([a, b], g.width * 2.2, INK)
        g.line([a, b], g.width * 1.1, c)


def cowlick(g, S, c='#6b4528'):
    """Lọn tóc vểnh trên đỉnh đầu trẻ con."""
    r = _rear(S)
    sw = math.sin(g.t * 2.2 + S.x * .02) * .04
    for dx, up in ((.10, .42), (.34, .34)):
        g.limb([S.skull(r * dx, .98), S.skull(r * (dx + .06), 1.0 + up * .7), S.skull(r * (dx + .26 + sw), 1.02 + up)], S.r * .22, S.r * .08, c)


__all__ = [n for n in dir() if not n.startswith('_') and callable(globals()[n])] + ['clamp']
