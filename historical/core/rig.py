"""Rig người que 2.5D: xương, kênh tư thế, gương mặt và lớp phục trang.

Tư thế là dict kênh số; kênh thiếu lấy ở REST. Góc tính bằng độ, dài tính theo chiều cao H.
Trục cục bộ: x về phía nhân vật đang nhìn, y lên trên, gốc ở mặt đất giữa hai chân.

Kênh thân:  rx ry (dời hông), lean (ngả cả thân, + tới trước), bend (gù ngực), neck, head (gật, + cúi),
            roll (nghiêng đầu sang vai), yaw (0 nhìn thẳng máy, 1 nghiêng hẳn, âm: ngoái lại), breath, shrug
Kênh tay:   n1 n2 tay gần, f1 f2 tay xa: n1 góc bắp tay từ phương thõng, n2 gập khuỷu tới trước
            nw + (nx, ny): kéo bàn tay gần về điểm (nx, ny) theo trọng số nw 0..1; tay xa: fw fx fy
            nk fk: co ngắn bắp tay (0...6) khi khuỷu chĩa về phía máy, dùng khi tay đưa lên mặt, lên tai
Kênh chân:  lnx lny lfx lfy vị trí bàn chân gần/xa; tnp tfp độ nhón (độ)
Kênh mặt:   brow (−1 cau … +1 nhướn), wry (lệch hai mày: + mày gần nhướn, mày xa cau; miệng nhếch theo), sad (đầu mày trong nhấc lên 0..1), lid (0 nhắm, 1 thường, 1.3 trợn),
            smile (−1..1), mouth (hé 0..1), lookx looky (−1..1), tear (0..1)
Mặt thêm:   press môi mím lượn sóng, puff má phồng, crinkle nhăn mũi, wink nhắm một mắt (>0 mắt gần, <0 mắt xa); mặc định 0 thì mặt vẽ y như không có kênh
Giày rộng:  giay 0..1 đổi giày của nhân vật thành giày thừa cỡ, gót tuột khỏi miệng giày khi nhấc chân; mặc định 0 thì giày vẽ y như cũ. Bật cả cảnh: (0, ai, 'set', dict(giay=1), dict(fade=.01))
Kênh rời:   hn, hf: dáng bàn tay 'relax' 'open' 'fist' 'point' 'hold' 'flat', 'so0'…'so5' giơ số ngón đếm được; v: khẩu hình khi nói

build['tilt']: vai gần thấp hơn vai xa (vì đeo nặng), theo H.
Nhân vật (spec) là dict: build, skin, sleeve, trouser, shoe, wear=[(lớp, hàm, tham số)], hair, gait, tics.
Hàm phục trang: `part(g, S, **tham_số)`, dùng S.trunk(u, v), S.face(lon, lat), S.skull(x, y) để bám theo thân.
Thứ tự lớp: back, far_arm, far_leg, near_leg, trunk, skirt, collar, hair_back, head, face, hair, hat, near_arm, over.
"""
import math
from dataclasses import dataclass, field

import numpy as np
import skia

from .draw import INK, clamp, lerp, mix, rgb, shade, smooth_path, tube

H = 330.
REST = dict(rx=0., ry=0., lean=2., bend=3., neck=6., head=0., roll=0., yaw=.36, breath=0., shrug=0.,
            n1=6., n2=16., f1=10., f2=18., nx=0., ny=0., nw=0., fx=0., fy=0., fw=0., nk=0., fk=0., nb=0., fb=0.,
            lnx=-.05, lny=0., lfx=.055, lfy=0., tnp=0., tfp=0.,
            brow=0., wry=0., sad=0., lid=1., smile=0., mouth=0., lookx=0., looky=0., tear=0.,
            press=0., puff=0., crinkle=0., wink=0., giay=0.)
BUILD = dict(h=1., head=.113, neck=.040, torso=.275, thigh=.232, shin=.232, upper=.152, fore=.148,
             shoulder=.068, hip=.05, arm_w=.031, leg_w=.037, hand=.022, foot=.078, hunch=0., belly=0.,
             long=1.06, wide=.95, jaw=.74, eye=1., nose=1., age=0., brow_w=1., lip=1., tilt=0.)
VISEMES = {  # mở, rộng, tròn, răng, lưỡi
    'X': (0., 1., 0., 0., 0.), 'M': (0., .86, 0., 0., 0.), 'F': (.16, .9, 0., 1., 0.),
    'L': (.34, .95, 0., .55, .9), 'K': (.36, 1.02, 0., .6, .3), 'A': (1., 1.02, .15, .35, .5),
    'E': (.42, 1.26, 0., .8, .4), 'O': (.72, .70, .9, .0, .2), 'U': (.36, .48, 1., 0., 0.),
}


def _ik(a, b, l1, l2, bend):
    dx, dy = b[0] - a[0], b[1] - a[1]
    h = math.hypot(dx, dy) or 1e-6
    d = clamp(h, abs(l1 - l2) + 1e-4, l1 + l2 - 1e-4)
    ux, uy = dx / h, dy / h
    along = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    side = bend * math.sqrt(max(0., l1 * l1 - along * along))
    return (a[0] + along * ux - side * uy, a[1] + along * uy + side * ux), (a[0] + d * ux, a[1] + d * uy)


@dataclass
class Skeleton:
    x: float
    y: float
    f: int                      # +1 nhìn sang phải, −1 sang trái
    h: float                    # chiều cao thật theo px
    p: dict
    b: dict
    pts: dict = field(default_factory=dict)
    r: float = 0.               # bán kính đầu, px
    roll: float = 0.            # nghiêng đầu, độ, chiều kim đồng hồ trên màn hình
    yaw: float = 0.             # độ

    def w(self, lx, ly):
        """Cục bộ (theo H) -> thế giới."""
        return self.x + self.f * lx * self.h, self.y - ly * self.h

    def trunk(self, u, v=0.):
        """u: 0 hông → 1 gốc cổ (có thể <0 hoặc >1); v: lệch về phía trước theo H."""
        a, m, c = self.pts['pelvis'], self.pts['waist'], self.pts['chest']
        if u <= .5:
            k, p, q = u * 2, a, m
        else:
            k, p, q = u * 2 - 1, m, c
        x, y = lerp(p[0], q[0], k), lerp(p[1], q[1], k)
        d = math.dist(p, q) or 1.
        tx, ty = (q[0] - p[0]) / d, (q[1] - p[1]) / d
        return x - ty * v * self.h * self.f, y + tx * v * self.h * self.f

    def skull(self, x, y):
        """Điểm phẳng trên đầu theo bán kính: x về phía trước, y lên trên."""
        a = math.radians(self.roll)
        px, py = self.f * x * self.r, -y * self.r
        cx, cy = self.pts['head']
        return cx + px * math.cos(a) - py * math.sin(a), cy + px * math.sin(a) + py * math.cos(a)

    def face(self, lon, lat, out=1.):
        """Điểm trên mặt cầu đầu, lon 0 là sống mũi. Trả (điểm, độ co ngang; ≤0 là khuất)."""
        a, b = math.radians(self.yaw + lon), math.radians(lat)
        return self.skull(math.sin(a) * math.cos(b) * self.b['wide'] * out, math.sin(b) * self.b['long'] * out), math.cos(a)


def solve(spec, pose, x, y, facing=1, scale=1.):
    b = {**BUILD, **spec.get('build', {})}
    p = {**REST, **pose}
    h = H * b['h'] * scale
    S = Skeleton(x, y, 1 if facing >= 0 else -1, h, p, b)
    leg = b['thigh'] + b['shin']
    ankle = .028
    hip_y = leg * .985 + ankle + p['ry']
    pelvis = (p['rx'], hip_y)
    lean = math.radians(p['lean'])
    top = math.radians(p['lean'] + p['bend'] + b['hunch'])
    half = b['torso'] / 2
    waist = pelvis[0] + half * math.sin(lean), pelvis[1] + half * math.cos(lean)
    chest = waist[0] + half * math.sin(top), waist[1] + (half + p['breath'] * .006) * math.cos(top)
    na = math.radians(p['lean'] * .7 + p['bend'] * .5 + b['hunch'] * .75 + p['neck'])
    reach = b['neck'] + b['head'] * .86
    head = chest[0] + reach * math.sin(na), chest[1] + reach * math.cos(na)
    turn = .35 + .65 * (1 - abs(p['yaw'])) if abs(p['yaw']) < 1 else .35
    sw = b['shoulder'] * turn
    lift = p['shrug'] * .03 + p['breath'] * .004
    perp = (math.cos(top), -math.sin(top))
    sh_n = chest[0] - sw * perp[0] - .010 * math.sin(top), chest[1] - sw * perp[1] - .030 + lift
    sh_f = chest[0] + sw * .9 * perp[0], chest[1] + sw * .9 * perp[1] - .028 + lift
    sh_n, sh_f = (sh_n[0], sh_n[1] - b['tilt']), (sh_f[0], sh_f[1] + b['tilt'] * .6)
    P = dict(pelvis=pelvis, waist=waist, chest=chest, head=head, sh_n=sh_n, sh_f=sh_f)
    for side, sh in (('n', sh_n), ('f', sh_f)):
        a1 = math.radians(p[side + '1'] + p['lean'] * .3)
        a2 = a1 + math.radians(p[side + '2'])
        up = b['upper'] * (1 - p[side + 'k'])
        el = sh[0] + up * math.sin(a1), sh[1] - up * math.cos(a1)
        ha = el[0] + b['fore'] * math.sin(a2), el[1] - b['fore'] * math.cos(a2)
        w = clamp(p[side + 'w'])
        if w:
            target = lerp(ha[0], p[side + 'x'], w), lerp(ha[1], p[side + 'y'], w)
            # khuỷu luôn trĩu xuống/ra sau; kênh nb/fb khóa hẳn một phía (−1 ra sau, +1 ra trước) cho động tác đưa tay qua lại dưới vai, kẻo cẳng tay lật trong một khung
            el, ha = _ik(sh, target, up, b['fore'], math.copysign(1, p[side + 'b']) if abs(p[side + 'b']) > .01 else -1 if target[0] >= sh[0] else 1)
        P['el_' + side], P['ha_' + side] = el, ha
    for side, off in (('n', -1), ('f', 1)):
        hip = pelvis[0] + off * b['hip'] * .42, pelvis[1]
        foot = p[f'l{side}x'], p[f'l{side}y'] + ankle
        pitch = math.radians(p[f't{side}p'])
        foot = foot[0], foot[1] + max(0., math.sin(pitch)) * b['foot'] * .8      # nhón: mũi chân vẫn chạm đất
        knee, foot = _ik(hip, foot, b['thigh'], b['shin'], 1)
        P['hip_' + side], P['kn_' + side], P['an_' + side] = hip, knee, foot
        P['to_' + side] = foot[0] + b['foot'] * math.cos(pitch), foot[1] - ankle * .55 - b['foot'] * math.sin(pitch) * .8
    S.pts = {k: S.w(*v) for k, v in P.items()}
    S.r = b['head'] * h
    S.roll = S.f * (math.degrees(na) * .35 + p['head']) + p['roll'] * 14
    S.yaw = p['yaw'] * 84
    return S


# ---------------------------------------------------------------- vẽ
def limb(g, S, a, b_, c, w0, w1, fill, outline=True):
    a, b_, c = S.pts[a], S.pts[b_], S.pts[c]
    q1 = lerp(a[0], b_[0], .55), lerp(a[1], b_[1], .55)
    q2 = lerp(b_[0], c[0], .45), lerp(b_[1], c[1], .45)
    u, v = (b_[0] - a[0], b_[1] - a[1]), (c[0] - b_[0], c[1] - b_[1])
    if u[0] * v[0] + u[1] * v[1] < -.42 * math.hypot(*u) * math.hypot(*v):      # gập quá 115 độ: một ống sẽ tự cắt mình, vẽ hai đoạn chồng nhau
        wm = lerp(w0, w1, .5) * S.h
        g.limb([a, q1, b_], w0 * S.h, wm, fill, outline)
        g.limb([b_, q2, c], wm, w1 * S.h, fill, outline)
        return
    g.limb([a, q1, b_, q2, c], w0 * S.h, w1 * S.h, fill, outline)


def draw_arm(g, S, spec, side):
    b, far = S.b, side == 'f'
    dim = -.16 if far else 0.
    sleeve = shade(spec.get('sleeve', '#5a5f6b'), dim)
    skin = shade(spec.get('skin', '#f0d7b4'), dim)
    ha, el = S.pts['ha_' + side], S.pts['el_' + side]
    draw_hand(g, S, ha, el, skin, S.p.get('h' + side, 'relax'), far)
    short = spec.get('sleeve_len_' + side, spec.get('sleeve_len', 1.))      # 1 dài tới cổ tay, .5 tới khuỷu; _n/_f cho riêng một tay
    if short < .95:
        limb(g, S, 'sh_' + side, 'el_' + side, 'ha_' + side, b['arm_w'] * .8, b['arm_w'] * .62, skin)
        S.pts['_c'] = tuple(lerp(el[i], ha[i], max(0., short * 2 - 1)) for i in (0, 1))
        limb(g, S, 'sh_' + side, 'el_' + side, '_c', b['arm_w'] * 1.15, b['arm_w'] * 1.12, sleeve)
    else:
        S.pts['_c'] = tuple(lerp(el[i], ha[i], .93) for i in (0, 1))
        limb(g, S, 'sh_' + side, 'el_' + side, '_c', b['arm_w'] * 1.12, b['arm_w'] * spec.get('cuff', .92), sleeve)


def draw_hand(g, S, ha, el, skin, form, far=False):
    s = S.b['hand'] * S.h
    ang = math.atan2(ha[1] - el[1], ha[0] - el[0])
    out = g.width * (.8 if not far else .7)
    with g.at(*ha, rot=math.degrees(ang), sy=S.f, scale=1.):
        if form[:2] == 'so':
            return draw_count(g, s, skin, int(form[2:]), out)
        if g.detail < .8 or form in ('fist', 'hold'):
            g.ellipse(s * .35, 0, s * .98, s * .86, skin, width=out)
            if g.detail >= .8:
                for k in (-.35, .08, .5):
                    g.line([(s * .55, s * k), (s * 1.12, s * (k + .05))], out * .6, shade(skin, -.45))
        else:
            spread = {'open': 17, 'flat': 3, 'point': 5, 'relax': 8}.get(form, 8)
            curl = {'open': 0, 'flat': 0, 'point': 0, 'relax': 14}.get(form, 14)
            for i, k in enumerate((-.52, -.17, .17, .5)):
                a = math.radians((i - 1.5) * spread + curl)
                size = s * (1.12 if form != 'point' or i == 0 else .35)
                x0, y0 = s * .72, s * k
                g.limb([(x0, y0), (x0 + size * .5 * math.cos(a), y0 + size * .5 * math.sin(a)),
                        (x0 + size * math.cos(a * 1.4), y0 + size * math.sin(a * 1.4))], s * .42, s * .34, skin, shade_k=0)
            g.limb([(s * .1, -s * .45), (s * .55, -s * .95), (s * .95, -s * 1.0)], s * .42, s * .32, skin, shade_k=0)
            g.ellipse(s * .3, 0, s * .78, s * .74, skin, width=out)
            g.ellipse(s * .5, 0, s * .52, s * .58, skin, outline=False, shade_k=0)


def draw_count(g, s, skin, n, out):
    """Bàn tay giơ số 'so0'…'so5': n ngón duỗi dài và xòe để đếm được từ cỡ trung, ngón còn lại gập thành khớp trên lòng bàn tay. Gập lần lượt từ ngón cái về ngón út."""
    len_, day = (2.35, 2.65, 2.45, 1.95), s * (.62 if g.detail >= .8 else .78)
    for i, a in enumerate((-24, -8, 9, 27)):
        dem = i < n if n < 5 else True
        x0, y0, a = s * .8, s * (-.66 + .44 * i), math.radians(a)
        if dem:
            g.limb([(x0, y0), (x0 + s * len_[i] * .5 * math.cos(a), y0 + s * len_[i] * .5 * math.sin(a)), (x0 + s * len_[i] * math.cos(a), y0 + s * len_[i] * math.sin(a))], day, day * .84, skin, shade_k=0)
    g.ellipse(s * .45, 0, s * 1.02, s * .98, skin, width=out)
    if n == 5:
        g.limb([(s * .2, -s * .5), (s * .7, -s * 1.35), (s * 1.35, -s * 1.95)], day * 1.05, day * .85, skin, shade_k=0)
        g.ellipse(s * .5, 0, s * .8, s * .78, skin, outline=False, shade_k=0)
    elif g.detail >= .8:                                  # ngón gập: vạch khớp, ngón cái chặn ngang
        for i in range(n, 4):
            y0 = s * (-.60 + .40 * i)
            g.line([(s * .75, y0), (s * 1.36, y0)], out * .6, shade(skin, -.45))
        g.limb([(s * .1, -s * .55), (s * .7, -s * .35), (s * .95, s * .15)], day * .8, day * .7, skin, shade_k=0)


def draw_loose_shoe(g, S, q, turn, L, w, h, shoe, sock, k):
    """Giày rộng quá cỡ (kênh `giay` 0..1): mũi giày thừa ra trước, bàn chân nhấc gót thì giày treo ở mũi chân, gót tuột ra khỏi miệng giày."""
    px, py = q(L * .92, .0154 * h + w * .40)              # mũi bàn chân tì vào lòng giày: giày xoay quanh điểm này, chậm hơn bàn chân
    a = turn * lerp(1., .15, k)
    co, si = math.cos(a), math.sin(a)

    def z(x, y):
        return px + S.f * (x * co - y * si), py + x * si + y * co
    dai, cao = lerp(.10, .88, k) * L, lerp(1., 1.75, k) * w
    lung, mieng = -L * lerp(.98, 1.22, k), -L * .30
    g.poly([z(lung + w * .1, -cao * .80), z((lung + mieng) / 2, -cao * 1.22), z(mieng + w * .2, -cao * .95), z((lung + mieng) / 2, -cao * .5)], shade(shoe, -.45), smooth=True)      # miệng giày há
    g.poly([q(-.022 * h, -w * .75), q(w * .55, -w * .7), q(L * .8, .0154 * h - w * .3), q(L * .92, .0154 * h + w * .36), q(-.012 * h, .018 * h + w * .30), q(-.030 * h, .006 * h)], sock, smooth=True)
    g.poly([z(lung, -w * .06), z(lung - w * .05, -cao * .82), z((lung + mieng) / 2, -cao * .72), z(mieng, -cao * .98), z(-L * .05, -cao * .92), z(dai * .72, -cao * .92), z(dai, -cao * .42), z(dai * .93, 0), z(-L * .3, w * .02)], shoe, smooth=True)


def draw_leg(g, S, spec, side):
    b, far = S.b, side == 'f'
    dim = -.18 if far else 0.
    cloth, shoe = shade(spec.get('trouser', '#3c3f49'), dim), shade(spec.get('shoe', '#2c241f'), dim)
    an, to = S.pts['an_' + side], S.pts['to_' + side]
    w, h, form = S.h * .036, S.h, spec.get('shoe_type', 'boot')
    # bàn chân là khối cứng xoay quanh cổ chân
    turn = math.atan2(to[1] - an[1], (to[0] - an[0]) * S.f) - math.atan2(.0154, b['foot'])
    co, si, L = math.cos(turn), math.sin(turn), b['foot'] * h

    def q(x, y):
        return an[0] + S.f * (x * co - y * si), an[1] + x * si + y * co
    if S.p.get('giay', 0.) > .01:
        draw_loose_shoe(g, S, q, turn, L, w, h, shoe, shade(spec.get('sock', spec.get('skin', '#f0d7b4')), dim), min(1., S.p['giay']))
    elif form != 'bare':
        g.poly([q(-.02 * h, -w * .55), q(w * .6, -w * .6), q(L - w * .3, .0154 * h - w * .75), q(L + w * .25, .0154 * h - w * .05),
                q(L, .0154 * h + w * .42), q(-.02 * h, .018 * h + w * .28)], shoe, smooth=True)
    else:
        skin = shade(spec.get('skin', '#f0d7b4'), dim)
        g.poly([q(-.02 * h, -w * .5), q(w * .5, -w * .5), q(L, .0154 * h - w * .35), q(L, .0154 * h + w * .3), q(-.02 * h, .018 * h + w * .2)], skin, smooth=True)
    limb(g, S, 'hip_' + side, 'kn_' + side, 'an_' + side, b['leg_w'] * 1.18, b['leg_w'] * spec.get('hem', .8), cloth)


def draw_neck(g, S, spec):
    a, b = S.trunk(.93, .004), S.skull(-.12, -.55)
    g.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], S.h * .046, S.h * .040, shade(spec.get('skin', '#f0d7b4'), -.12))


def head_path(S, drop=0.):
    b, k = S.b, clamp(abs(S.p['yaw']))
    side = .17 * k * (1 if S.p['yaw'] >= 0 else -1)
    W, L, J = b['wide'], b['long'], b['jaw']
    pts = [(-.02, L), (.62 * W, .80 * L), (W, .18), (.93 * W + side * .4, -.32), (J * .78 * W + side, -.74 * L - drop * .5),
           (side * 1.4, -L - drop), (-J * .78 * W + side * .6, -.74 * L - drop * .4), (-.93 * W, -.30), (-W, .20), (-.64 * W, .80 * L)]
    puff = S.p['puff']
    if puff > .01:                                        # má phồng đẩy viền má ra hai bên, cằm rút lên một chút
        for i, dx, dy in ((3, .16, -.04), (4, .25, .15), (6, -.25, .15), (7, -.16, -.04)):
            pts[i] = (pts[i][0] + dx * puff, pts[i][1] + dy * puff)
    return smooth_path([S.skull(*q) for q in pts], True)


def draw_head(g, S, spec, viseme=None, opened=0.):
    b, p, r, f = S.b, S.p, S.r, S.f
    skin = spec.get('skin', '#f0d7b4')
    vo, vw, vr, vt, vg = VISEMES.get(viseme or 'X', VISEMES['X'])
    gape = max(vo * (.42 + .58 * opened) if viseme and viseme != 'X' else 0., p['mouth'])
    path = head_path(S, gape * .16)
    # tai phía gần, chỉ hiện khi nghiêng
    if not spec.get('hide_ear'):
        q, vis = S.face(-88, 2, .98)
        if vis > .1:
            g.ellipse(*q, r * .17, r * .24, shade(skin, -.08), width=g.width * .8, rot=S.roll)
    g.path(path, skin, shade_k=.14)
    if g.detail < .22:
        for lon in (-25, 25):
            q, vis = S.face(lon, 4)
            if vis > .15:
                g.ellipse(*q, r * .10, r * .15 * clamp(p['lid'], .12, 1.2), INK, outline=False, shade_k=0)
        return
    ow = g.width
    blush = spec.get('blush')
    if blush:
        for lon in (-46, 46):
            q, vis = S.face(lon, -18)
            if vis > .2:
                g.glow(*q, r * .3, blush, .35 * vis, mode='Multiply')
    if b['age'] > .2:
        line = shade(skin, -.42)
        for lon in (-26, 26):
            q0, vis = S.face(lon - 11, -9)
            q1, _ = S.face(lon + 10, -11)
            if vis > .2:
                g.curve([q0, ((q0[0] + q1[0]) / 2, (q0[1] + q1[1]) / 2 + r * .07), q1], ow * .5, line, b['age'])
        for lat in (43, 50):
            g.curve([S.face(lon, lat + 3 * math.cos(lon / 9))[0] for lon in (-28, 0, 28)], ow * .5, line, b['age'] * .8)
        for lon in (-34, 34):
            q, vis = S.face(lon, -30)
            if vis > .2:
                g.curve([S.face(lon * .72, -16)[0], S.face(lon * .95, -28)[0], S.face(lon * .9, -40)[0]], ow * .5, line, b['age'] * .8)
    # mắt và mày; eye_in: phần lòi khỏi viền mặt khi quay nghiêng bị cắt đi
    if spec.get('eye_in'):
        g.c.save()
        g.c.clipPath(path, skia.ClipOp.kIntersect, True)
    for lon in (-23, 23):
        q, vis = S.face(lon, 0)
        if vis < .12:
            continue
        rx, ry = r * .200 * b['eye'] * (.35 + .65 * vis), r * .205 * b['eye']
        lid = clamp(p['lid'], 0., 1.35)
        if p['wink'] * lon < 0:                           # nháy hoặc nheo một mắt: wink > 0 là mắt gần, < 0 là mắt xa
            lid *= 1 - clamp(abs(p['wink']))
        squint = clamp(p['smile'], 0., 1.) * .22
        with g.at(*q, rot=S.roll):
            if lid < .10:
                g.curve([(-rx, 0), (0, ry * (.30 if p['smile'] <= .2 else -.32)), (rx, 0)], ow * .95)
            else:
                top, low = ry * min(1.12, lid), ry * (1 - squint) * (.94 if lid > .5 else .8)
                eye = smooth_path([(-rx, 0), (-rx * .66, -top * .72), (0, -top), (rx * .66, -top * .72), (rx, 0),
                                   (rx * .6, low * .72), (0, low * .92), (-rx * .6, low * .72)], True)
                g.path(eye, '#fbf6ea', outline=False, shade_k=.10)
                with g.clip(eye):
                    px = clamp(p['lookx'], -1.2, 1.2) * rx * .46 * f + f * rx * .10 * clamp(p['yaw'], -1, 1)
                    py = -clamp(p['looky'], -1.2, 1.2) * ry * .42
                    pr = r * .118 * b['eye']
                    g.c.drawOval(skia.Rect.MakeLTRB(px - pr * (.5 + .5 * vis), py - pr * 1.18, px + pr * (.5 + .5 * vis), py + pr * 1.18), g.paint(spec.get('iris', INK)))
                    g.c.drawCircle(px + g.light.dx * pr * .35, py - pr * .45, pr * .30, g.paint('#ffffff', .95))
                    if p['tear'] > .05:
                        k = clamp(p['tear'] / .5)               # nước dâng ở mí dưới: mặt nước sáng, thêm một chấm loáng trong con ngươi
                        top_w = [(-rx, low * (.62 - .22 * k)), (-rx * .35, low * (.80 - .26 * k)), (rx * .35, low * (.82 - .26 * k)), (rx, low * (.62 - .22 * k))]
                        g.c.drawPath(smooth_path([*top_w, (rx, low * 1.3), (-rx, low * 1.3)], True), g.paint('#a9d9f4', .55 + .35 * k))
                        g.curve(top_w, ow * .5, '#ffffff', .9)
                        g.c.drawCircle(px - g.light.dx * pr * .30, py + pr * .30, pr * .24 * k, g.paint('#ffffff', .9))
                g.curve([(-rx * 1.08, -ry * .10), (-rx * .66, -top * .76), (0, -top * 1.02), (rx * .66, -top * .76), (rx * 1.08, -ry * .10)], ow * .95)
                if spec.get('lash'):
                    out = f * (1 if lon > 0 else -1)
                    g.line([(out * rx, -ry * .1), (out * rx * 1.42, -ry * .42)], ow * .7)
        if p['tear'] > .55:
            k = clamp((p['tear'] - .55) / .45)
            a, _ = S.face(lon * 1.25, -11)
            c, _ = S.face(lon * 1.75, -11 - 30 * k)
            g.line([a, c], ow * .7, '#d9eef8', .8)
            g.ellipse(*c, r * .05, r * .075, '#e6f5fb', outline=False, shade_k=0)
        inner = -1 if lon > 0 else 1
        brow = p['brow'] + p['wry'] * (1 if lon < 0 else -1)
        up = 27 + brow * 9 - (1 - clamp(lid)) * 3
        ang = p['sad'] * 11 - clamp(-brow) * 13
        q0 = S.face(lon + inner * 13, up + ang)[0]
        q1 = S.face(lon, up + 4 + p['sad'] * 2)[0]
        q2 = S.face(lon - inner * 15, up - 3 - ang * .45)[0]
        g.limb([q0, q1, q2], r * .105 * b['brow_w'], r * .055 * b['brow_w'], spec.get('brow_c', spec.get('hair_c', '#2b2320')), outline=False, shade_k=0)
    if spec.get('eye_in'):
        g.c.restore()
    cri = clamp(p['crinkle'])
    if cri > .03:                                         # mũi nhăn: ba nếp ngang sống mũi, hai rãnh kéo từ cánh mũi xuống mép
        line = shade(skin, -.52)
        for lat, w in ((3, 6), (-5, 8)):
            g.curve([S.face(-w, lat - 2)[0], S.face(0, lat + 2.5)[0], S.face(w, lat - 2)[0]], ow * .5, line, cri)
        for lon in (-1, 1):
            q, vis = S.face(lon * 26, -26)
            if vis > .2:
                g.curve([S.face(lon * 13, -16)[0], S.face(lon * 23, -22)[0], S.face(lon * 27, -34)[0]], ow * .5, line, cri)
    if p['puff'] > .03:                                   # má phồng: vòng má căng và ửng hai bên miệng
        for lon in (-40, 40):
            q, vis = S.face(lon, -33)
            if vis > .2:
                k = clamp(p['puff'])
                g.glow(*q, r * .36, '#e0785f', .42 * vis * k, mode='Multiply')
                a = 1 if lon > 0 else -1
                g.curve([S.face(lon * .60, -22)[0], S.face(lon * .60 - a * 6, -34)[0], S.face(lon * .66, -47)[0]], ow * .6, shade(skin, -.45), k)
    # mũi
    q0, vis = S.face(-4, 0)
    yaw = math.sin(math.radians(S.yaw))
    tip = S.skull(math.sin(math.radians(S.yaw)) * b['wide'] * (1 + .20 * b['nose'] * abs(yaw)) + .02, -.20 + .07 * cri)
    base = S.face(-7 if yaw >= 0 else 7, -21 + 4 * cri)[0]
    if abs(yaw) > .8:
        g.poly([q0, tip, base], skin, outline=False, shade_k=0)
    g.curve([S.face(2, -2)[0], tip, base], ow * .72, shade(skin, -.62))
    # miệng
    q, vis = S.face(1 - S.yaw * .22, -39)
    if vis > .05:
        mw = r * .30 * b['lip'] * vw * (.45 + .55 * vis)
        o, ex = S.skull(0, 0), S.skull(1, 0)               # quay nghiêng nhiều thì kéo miệng vào trong viền cằm
        ex = ex[0] - o[0], ex[1] - o[1]
        at, bien = ((q[0] - o[0]) * ex[0] + (q[1] - o[1]) * ex[1]) / (ex[0] ** 2 + ex[1] ** 2), b['jaw'] * .84 * b['wide'] + .17 * abs(yaw)
        lo = max(0., abs(at) + mw * .92 / math.hypot(*ex) - bien) * (-1 if at > 0 else 1)
        if not p.get('mieng_cu'):
            q = q[0] + ex[0] * lo, q[1] + ex[1] * lo
        sm = p['smile']
        with g.at(*q, rot=S.roll - p['wry'] * 7 * f):
            if gape < .07:
                dy = -sm * r * .13
                press = 1.25 if viseme == 'M' else 1.
                mim = clamp(p['press'])
                if mim > .03:                             # môi mím: đường miệng dày, lượn sóng, hai mép ghim chặt
                    w, a = mw * (1 + .10 * mim), r * .055 * mim
                    g.curve([(-w, dy), (-w * .52, dy * .2 + a), (0, -dy * .28 - a * .5), (w * .52, dy * .2 + a), (w, dy)], ow * (.9 + .15 * mim), '#4a2226')
                    for e in (-1, 1):
                        g.curve([(e * w * 1.0, dy - r * .075 * mim), (e * w * 1.10, dy), (e * w * 1.0, dy + r * .075 * mim)], ow * .6, shade(skin, -.55), mim)
                    return
                g.curve([(-mw, dy), (-mw * .5, dy * .25 + r * .01), (0, -dy * .28), (mw * .5, dy * .25 + r * .01), (mw, dy)], ow * .9 * press, '#4a2226')
                g.line([(-mw * .35, r * .13), (mw * .35, r * .13)], ow * .5, shade(skin, -.38), .7)
            else:
                mh = r * .34 * gape
                dy = -sm * r * .09
                k = .55 + .45 * vr
                lips = smooth_path([(-mw, dy), (-mw * .66, dy * .3 - mh * .34 * k), (0, -mh * .42), (mw * .66, dy * .3 - mh * .34 * k), (mw, dy),
                                    (mw * .68, mh * .62), (0, mh * .92), (-mw * .68, mh * .62)], True)
                g.path(lips, '#47191f', outline=False, shade_k=0)
                with g.clip(lips):
                    if vg > .1 or gape > .5:
                        g.ellipse(0, mh * .86, mw * .62, mh * .42, '#b5605c', outline=False, shade_k=0)
                    if vt > .1:
                        g.rect(-mw * .8, -mh * .5, mw * 1.6, max(ow * .9, mh * .30 * vt + mh * .1), '#f6efdf', outline=False, shade_k=0, r=2)
                g.c.drawPath(lips, g.stroke_paint('#3a1a1e', ow * .8))


SLOTS = ('back', 'far_arm', 'far_leg', 'near_leg', 'trunk', 'skirt', 'collar', 'hair_back', 'head', 'face', 'hair', 'hat', 'near_arm', 'over')


def draw(g, spec, S, viseme=None, opened=0., held=None):
    """held: {'n': fn, 'f': fn} vẽ vật cầm trong hệ tọa độ bàn tay (gốc ở lòng bàn tay, x dọc cẳng tay)."""
    wear = {}
    for slot, fn, *kw in spec.get('wear', ()):
        wear.setdefault(slot, []).append((fn, kw[0] if kw else {}))
    held = held or {}
    g.detail = clamp(S.r * abs(g.c.getTotalMatrix().getScaleX()) / 85., .12, 1.)

    def grip(side):
        if side in held:
            ha, el = S.pts['ha_' + side], S.pts['el_' + side]
            with g.at(*ha, rot=math.degrees(math.atan2(ha[1] - el[1], (ha[0] - el[0]) * S.f)) * S.f, scale=S.f, sy=1.):
                held[side](g)
    for slot in SLOTS:
        if slot == 'far_arm':
            grip('f')
            draw_arm(g, S, spec, 'f')
        elif slot == 'far_leg':
            draw_leg(g, S, spec, 'f')
        elif slot == 'near_leg':
            draw_leg(g, S, spec, 'n')
        elif slot == 'collar':
            draw_neck(g, S, spec)
        elif slot == 'head':
            draw_head(g, S, spec, viseme, opened)
        elif slot == 'near_arm':
            grip('n')
            draw_arm(g, S, spec, 'n')
        for fn, kw in wear.get(slot, ()):
            fn(g, S, **kw)


def bounds(S, pad=.35):
    xs, ys = zip(*S.pts.values())
    m = pad * S.h
    return skia.Rect.MakeLTRB(min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m * .5)


def draw_lit(g, spec, S, **k):
    """Vẽ nhân vật rồi phủ ánh sáng cảnh: nhuốm môi trường, khối tối phía khuất, ven sáng."""
    lit_group(g, bounds(S, 1.2 if k.get('held') else .35), S.h, S.pts['chest'], lambda q: draw(q, spec, S, **k))      # vật cầm tay dài, quầng đèn: nới vùng vẽ kẻo bị cắt vuông


def lit_group(g, box, h, chest, paint_fn):
    """Vẽ vào mặt phẳng phụ đúng vùng nhìn thấy, thêm bóng khối và ven sáng, rồi đặt lên cảnh."""
    c, L = g.c, g.light
    m = c.getTotalMatrix()
    dev = m.mapRect(box)
    clip = c.getDeviceClipBounds()
    w = max(1.2, h * .0062 * m.getScaleX())
    pad = math.ceil(w) + 2 if L.rim_strength > .02 else 0       # vẽ dư ra ngoài khung: chỗ hình bị mép khung cắt không được tính là ven sáng
    x0, y0 = max(clip.left() - pad, math.floor(dev.left())), max(clip.top() - pad, math.floor(dev.top()))
    x1, y1 = min(clip.right() + pad, math.ceil(dev.right())), min(clip.bottom() + pad, math.ceil(dev.bottom()))
    if x1 - x0 < 2 or y1 - y0 < 2:
        return
    surf = skia.Surface(x1 - x0, y1 - y0)
    sc = surf.getCanvas()
    sc.translate(-x0, -y0)
    sc.concat(m)
    q = type(g)(sc, g.t, L, g.seed, g.width, g.detail)
    q.tint = (*L.ambient, 0, 0, 0)
    paint_fn(q)
    # Vùng vẽ chừa rất rộng cho đồ cầm tay: các lượt phủ sáng chỉ chạy trên phần thật có nét, hình ra y hệt
    pm = skia.Pixmap()
    surf.peekPixels(pm)
    px = np.array(pm, copy=False).reshape(y1 - y0, -1).view(np.uint32)
    ys = np.flatnonzero(px.any(1))
    if not len(ys):
        return
    xs = np.flatnonzero(px[ys[0]:ys[-1] + 1].any(0))
    part = skia.IRect.MakeLTRB(int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1)
    del px, pm
    if L.shade_strength > .02:
        now = sc.getTotalMatrix()
        sc.resetMatrix()
        sc.clipRect(skia.Rect.Make(part))
        sc.setMatrix(now)
        (cx, cy), span = chest, h * .30
        sh = skia.GradientShader.MakeLinear([(cx + L.dx * span, cy + L.dy * span * 1.4), (cx - L.dx * span, cy - L.dy * span * 2.4)],
                                            [skia.ColorSetARGB(0, *rgb(L.shade)), skia.ColorSetARGB(round(255 * L.shade_strength), *rgb(L.shade))])
        sc.drawRect(box, skia.Paint(Shader=sh, Dither=True, BlendMode=skia.BlendMode.kSrcATop))
    c.save()
    c.resetMatrix()
    img = surf.makeImageSnapshot(part)
    x0, y0 = x0 + part.left(), y0 + part.top()
    if L.rim_strength > .02:
        # ven sáng: phần hình không bị chính nó che khi dời về phía khuất
        edge = skia.Surface(part.width(), part.height())
        ec = edge.getCanvas()
        ec.drawImage(img, 0, 0)
        ec.drawColor(skia.ColorSetARGB(255, *rgb(L.rim)), skia.BlendMode.kSrcIn)
        ec.drawImage(img, round(-L.dx * w), round(-L.dy * w), skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kDstOut))
        c.drawImage(img, x0, y0)
        c.drawImage(edge.makeImageSnapshot(), x0, y0, skia.SamplingOptions(), skia.Paint(Alphaf=clamp(L.rim_strength)))
    else:
        c.drawImage(img, x0, y0)
    c.restore()


def ground_shadow(g, S, strength=.34):
    lo, hi = sorted((S.pts['an_n'][0], S.pts['an_f'][0]))
    for q in ('pelvis', 'kn_n', 'kn_f'):            # ngồi đất, quỳ: hông và gối chạm sàn cũng đổ bóng
        x, y = S.pts[q]
        k = clamp(1.25 - (S.y - y) / (S.h * .16))
        lo, hi = lerp(lo, min(lo, x), k), lerp(hi, max(hi, x), k)
    lift = clamp((S.y - max(S.pts['to_n'][1], S.pts['to_f'][1])) / (S.h * .3))
    g.c.save()
    g.c.translate((lo + hi) / 2 - g.light.dx * S.h * .05, S.y + S.h * .012)
    g.c.scale(1, .16)
    g.c.drawCircle(0, 0, (hi - lo) / 2 + S.h * .13, g.paint('#07060c', strength * (1 - .7 * lift), S.h * .035))
    g.c.restore()


__all__ = ['solve', 'draw', 'draw_lit', 'ground_shadow', 'bounds', 'REST', 'BUILD', 'VISEMES', 'SLOTS', 'Skeleton', 'limb', 'tube', 'mix', 'H']
