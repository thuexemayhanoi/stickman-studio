"""Voi con đi bằng chính các kênh dáng đi của người: lớp back vẽ trọn con voi rồi chặn vùng vẽ, lớp over mở lại (cùng mẹo với kit_bo).

Khung xương người chỉ làm giá đỡ: hông là giữa thân voi, đầu người là đầu voi, bốn chân mượn hai kênh bàn chân (chân sau chéo với chân trước).
Vì vậy cúi, ngoái, đứng, ngồi, đi, nhón đều dùng lại được, máy quay cận mặt vẫn bắt đúng đầu voi. Đơn vị u = S.h.
"""
import math

import skia

from ...core.draw import INK, clamp, lerp, shade, smooth_path

DANG = dict(h=1.50, thigh=.135, shin=.115, torso=.16, neck=.175, head=.085, hunch=88, shoulder=.030, hip=.03, foot=.185, upper=.10, fore=.10)


def voi(g, S, c='#8d8f9c', hong='#c99a9a', tai=1.):
    g.c.save()
    u, f = S.h, S.f
    px, py = S.pts['pelvis'][0], min(S.pts['pelvis'][1], S.y - .150 * u)
    q = lambda x, y: (px + f * x * u, py - y * u)
    gio = math.sin(g.t * 1.3 + 1.)
    # đuôi
    g.curve([q(-.255, .085), q(-.300, .02), q(-.296 + .012 * gio, -.075)], u * .017 + g.width, INK)
    g.curve([q(-.255, .085), q(-.300, .02), q(-.296 + .012 * gio, -.075)], u * .017, c)
    e = q(-.296 + .012 * gio, -.075)
    g.path(smooth_path([(e[0] - u * .010, e[1] - u * .008), (e[0] + u * .010, e[1] - u * .008), (e[0] + u * .013, e[1] + u * .036), (e[0], e[1] + u * .046), (e[0] - u * .013, e[1] + u * .036)], True), shade(c, -.45))
    # chân xa: trước theo kênh lf, sau theo kênh ln
    _chan(g, S, q, py, .125, 'f', shade(c, -.20), .024)
    _chan(g, S, q, py, -.170, 'n', shade(c, -.20), .024)
    # thân
    E = S.pts['head']
    E = S.pts['head'] = px + f * clamp((E[0] - px) * f, .215 * u, .350 * u), clamp(E[1], py - .260 * u, S.y - .185 * u)      # ngồi, quỳ, cúi: đầu không lún xuống sàn
    ex, ey = (E[0] - px) * f / u, (py - E[1]) / u
    than = [q(-.262, .010), q(-.262, .105), q(-.190, .172), q(-.060, .186), q(.060, .160), q(lerp(.060, ex, .72), max(.120, ey + .055)), q(max(.17, ex - .01), ey), q(max(.17, ex - .055), ey - .105), q(.170, -.040), q(.060, -.092), q(-.070, -.100), q(-.190, -.080)]
    g.path(smooth_path(than, True), c)
    if g.detail > .3:       # nếp da
        for x, y, r in ((-.215, .10, .030), (-.10, .135, .026), (.02, -.055, .030)):
            g.curve([q(x - r, y), q(x, y - .010), q(x + r, y - .002)], g.width * .7, shade(c, -.25), a=.8)
    _chan(g, S, q, py, -.185, 'f', c, 0., True)
    _chan(g, S, q, py, .110, 'n', c, 0., True)
    _dau(g, S, c, hong, tai, gio)
    g.c.clipRect(skia.Rect.MakeEmpty())


def _chan(g, S, q, py, x, kenh, c, lech, gan=False):
    """Chân voi: cột tròn, bàn chân phẳng có móng. Bàn chân lấy đúng bước của kênh nên không trượt trên sàn."""
    u, f = S.h, S.f
    dx = clamp(S.p[f'l{kenh}x'] - S.p['rx'], -.21, .21)           # đọc thẳng kênh: nhón chân của người không nhấc bàn chân voi khỏi sàn
    cao = clamp(S.p[f'l{kenh}y'], 0., .055)
    chan = q(x + lech + dx, 0)[0], S.y - (.006 + cao * .9) * u - lech * u * .4
    tren = q(x + lech, -.005)
    goi = lerp(tren[0], chan[0], .55) + f * u * (.012 + cao * .5), lerp(tren[1], chan[1], .56)
    w0, w1, w2 = .062 * u, .050 * u, .053 * u
    trai = [(tren[0] - w0, tren[1]), (goi[0] - w1, goi[1]), (chan[0] - w2, chan[1])]
    phai = [(chan[0] + w2, chan[1]), (goi[0] + w1, goi[1]), (tren[0] + w0, tren[1])]
    if gan:
        g.path(smooth_path([(tren[0] - w0 * .9, tren[1] - u * .05), *trai, *phai, (tren[0] + w0 * .9, tren[1] - u * .05)], True), c, outline=False)
        g.curve(trai, g.width * 1.15, INK)
        g.curve(phai, g.width * 1.15, INK)
        g.line([trai[-1], phai[0]], g.width * 1.15, INK)
    else:
        g.path(smooth_path([*trai, *phai], True), c)
        g.line([trai[-1], phai[0]], g.width * 1.1, INK)
    for k in (.30, .62, .90):
        x0 = lerp(chan[0] - f * w2, chan[0] + f * w2, k)
        g.ellipse(x0, chan[1] - u * .010, u * .0105, u * .011, '#e2d8c8', width=g.width * .6, shade_k=0)
    if g.detail > .35:
        g.curve([(goi[0] - w1 * .7, goi[1]), (goi[0], goi[1] + u * .008), (goi[0] + w1 * .7, goi[1])], g.width * .7, shade(c, -.28))


def _dau(g, S, c, hong, tai, gio):
    u = S.h
    yaw = S.p.get('yaw', 0.)
    f = S.f if yaw > -.25 else -S.f                      # ngoái lại: cả đầu quay ra sau
    E = S.pts['head']
    nghieng = clamp(S.p.get('head', 0.) + S.p.get('neck', 0.) * .3, -30, 30)
    vay = .5 + .5 * math.sin(g.t * 1.7 + .6)             # tai phe phẩy
    giat = clamp(S.p.get('brow', 0.), -1, 1) * .12       # mày nhướn thì tai xòe
    co = 1 - .16 * vay + giat
    gio_voi = clamp((S.pts['chest'][1] - S.pts['ha_n'][1]) / (.10 * u) + .2)      # tay gần giơ cao thì vòi vươn lên
    with g.at(E[0], E[1], rot=nghieng * f):
        q = lambda x, y: (f * x * u, -y * u)
        t = tai
        # tai xa ló sau trán
        g.path(smooth_path([q(-.022, .084), q(-.052 * t * co, .124 * t), q(-.094 * t * co, .108 * t), q(-.082 * t * co, .050), q(-.03, .02)], True), shade(c, -.16))
        # vòi
        ha = [(.070, -.022), (.128, -.070), (.140, -.165), (.122, -.236), (.146, -.282), (.180, -.268)]
        len_ = [(.070, -.022), (.150, -.052), (.205, -.030), (.228, .045), (.214, .108), (.180, .128)]
        sw = .010 * gio
        pts = [(lerp(a[0], b[0], gio_voi) + sw * i / 5, lerp(a[1], b[1], gio_voi)) for i, (a, b) in enumerate(zip(ha, len_))]
        san = (S.y - E[1]) / u - .022                    # nằm phục: vòi trải ra trước chứ không chọc xuống sàn
        pts = [(x + max(0., -y - san) * .9, max(y, -san)) for x, y in pts]
        # sọ, trán gồ, má
        g.path(smooth_path([q(-.075, .055), q(-.020, .118), q(.045, .112), q(.092, .055), q(.104, -.010), q(.080, -.070), q(.020, -.100), q(-.060, -.070)], True), c)
        g.limb([q(*p) for p in pts], u * .086, u * .034, c)
        g.path(smooth_path([q(.010, .078), q(.070, .060), q(.100, .012), q(.092, -.050), q(.050, -.058), q(.010, -.030)], True), c, outline=False)
        if g.detail > .22:
            for k in range(1, 9):
                i, z = divmod(k * .52, 1)
                i = min(int(i), 4)
                a, b = pts[i], pts[i + 1]
                x, y = lerp(a[0], b[0], z), lerp(a[1], b[1], z)
                dx, dy = b[0] - a[0], b[1] - a[1]
                d = math.hypot(dx, dy) or 1.
                w = lerp(.036, .014, k / 9)
                g.line([q(x - dy / d * w, y + dx / d * w), q(x + dy / d * w * .2, y - dx / d * w * .2)], g.width * .7, shade(c, -.28))
        x, y = pts[-1]
        g.ellipse(*q(x + .002, y), u * .010, u * .012, hong, width=g.width * .7, shade_k=0)
        # miệng cười nhỏ, má hồng, mắt
        g.curve([q(.066, -.076), q(.040, -.088), q(.012, -.080)], g.width * 1.3, INK)
        g.ellipse(*q(.030, -.034), u * .018, u * .012, hong, outline=False, shade_k=0, alpha=.45)
        lid = clamp(S.p.get('lid', 1.), 0., 1.25)
        m = q(.046, .018)
        if lid < .12:
            g.curve([q(.028, .018), q(.046, .010), q(.064, .018)], g.width * 1.5, INK)
        else:
            g.ellipse(*m, u * .017, u * .020 * min(1., lid), '#fbf7ee', shade_k=0)
            g.ellipse(m[0] + (f * .005 + S.p.get('lookx', 0.) * .004 * S.f) * u, m[1] - S.p.get('looky', 0.) * .004 * u, u * .009, u * .012 * min(1., lid), INK, outline=False, shade_k=0)
            g.ellipse(m[0] + f * .008 * u, m[1] - .005 * u, u * .003, u * .003, '#ffffff', outline=False, shade_k=0)
        for k in (0, 1, 2):
            g.line([q(.036 + .012 * k, .042), q(.034 + .015 * k, .054)], g.width * .8, INK)
        # chỏm lông trên đầu
        for k in (-.012, .004, .020):
            g.curve([q(k, .114), q(k + .004, .132), q(k + .014 + .004 * gio, .142)], g.width * .9, shade(c, -.45))
        # tai gần: tam giác nhỏ, chóp chúc xuống, không trùm vai; viền trong hồng
        g.path(smooth_path([q(-.002, .070), q(-.046 * t * co, .090 * t), q(-.096 * t * co, .072 * t), q(-.104 * t * co, .024), q(-.074 * t * co, -.044 * t), q(-.048 * t * co, -.082 * t), q(-.026, -.048), q(.000, .004)], True), shade(c, .05))
        g.path(smooth_path([q(-.016, .056), q(-.048 * t * co, .070 * t), q(-.082 * t * co, .056 * t), q(-.086 * t * co, .020), q(-.062 * t * co, -.032 * t), q(-.046 * t * co, -.058 * t), q(-.030, -.030), q(-.013, .010)], True), hong, outline=False, shade_k=0, alpha=.42)


def het_voi(g, S):
    g.c.restore()
