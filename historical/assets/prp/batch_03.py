"""Đạo cụ HC-PRP-041..070: Chiến Quốc (chuông, thư gỗ, kênh, chợ chữ, công đường, cổng thành), Trung cổ (Việt, Nhật, Ả Rập, Sahara, Đôn Hoàng, Novgorod, Anh), làng Bắc Kỳ 1916.

Quy ước: gốc (0, 0) ở điểm chạm sàn giữa vật, y âm là lên trên; người lớn cao khoảng 330, nên 2 đơn vị ≈ 1 cm.
Vật cầm tay (held=True): gốc ở lòng bàn tay, thân vật tự buông theo trọng lực qua `thang`. Nhiều mã có tham số `chi`: chỉ vẽ một món trong bộ để nhân vật cầm.
Chữ trên mọi vật chỉ là vạch; vật nhỏ được phóng 1,3–1,7 lần để đọc được ở cỡ điện thoại, ghi trong docstring.
"""
from ...core.registry import asset
from .kit_a_prpa import *


# ================================================================ Chiến Quốc: nước Tăng, bộ chuông
DONG = '#7f8159'


def _chuong(g, x, y, h, c=DONG, kieu='dung', rot=0., ky=1., w=None):
    """Chuông đồng treo tại (x, y), cao h kể cả cán. kieu: 'dung' có cán, miệng cong lõm; 'nut' quai vòng nhỏ; 'bac' miệng phẳng, quai rồng. ky: độ chi tiết."""
    with g.at(x, y, rot=rot):
        cao = {'dung': .34, 'nut': .22, 'bac': .24}[kieu] * h
        b = h - cao
        wt, wb = b * .33, b * .46
        if kieu == 'bac':
            wt, wb = b * .40, b * .50
        vien = w or clamp(h * .018, 1.2, 2.8)
        if kieu == 'dung':
            ob(g, L([(-h * .042, 0), (h * .042, 0), (h * .062, cao + 2), (-h * .062, cao + 2)]), [shade(c, .10), shade(c, -.30)], vien)
            if ky > .4:
                g.line([(-h * .07, cao * .62), (h * .07, cao * .62)], h * .035, shade(c, -.25))
        elif kieu == 'nut':
            net(g, [(-wt * .42, cao + 1), (-wt * .40, cao * .2), (wt * .40, cao * .2), (wt * .42, cao + 1)], h * .05, c, vien * 1.4)
        else:                                                                       # quai: hai con thú uốn lưng quay đầu ra
            for s in (-1, 1):
                net(g, [(0, cao * .10), (s * wt * .42, cao * .02), (s * wt * .70, cao * .42), (s * wt * .44, cao * .74), (s * wt * .80, cao)], h * .046, shade(c, .06), vien * 1.5)
                net(g, [(s * wt * .62, cao * .30), (s * wt * 1.05, cao * .22), (s * wt * 1.06, cao * .52)], h * .030, shade(c, .10), vien * 1.4)
                g.ellipse(s * wt * .98, cao * .26, h * .010, h * .010, '#e7c46a', outline=False, shade_k=0)
            net(g, [(0, 0), (0, cao)], h * .06, c, vien * 1.4)
        than = skia.Path()
        than.moveTo(-wt, cao)
        than.quadTo(-(wt + wb) * .53, cao + b * .55, -wb, h)
        if kieu == 'bac':
            than.quadTo(0, h + b * .05, wb, h)
        else:
            than.quadTo(0, h - b * .30, wb, h)
        than.quadTo((wt + wb) * .53, cao + b * .55, wt, cao)
        than.quadTo(0, cao - b * .07, -wt, cao)
        than.close()
        if kieu != 'bac':                                                          # vành sau của miệng, tối
            ob(g, S([(-wb, h), (-wb * .5, h - b * .075), (0, h - b * .05), (wb * .5, h - b * .075), (wb, h), (0, h - b * .16)]), [shade(c, -.62), shade(c, -.5)], 0)
        cyl(g, than, c, vien, hi=.30, lo=-.52)
        if ky <= .15:
            return
        vang = '#d9b45e'
        y0, y1 = cao + b * .10, cao + b * .56
        for s in (-1, 1):                                                          # núm chuông ba hàng hai bên
            p = skia.Path()
            for i in range(3):
                yy = lerp(y0, y1, (i + .5) / 3)
                ww = lerp(wt, wb, (yy - cao) / b)
                p.moveTo(s * ww * .34, yy)
                p.lineTo(s * ww * .88, yy)
            gp = lerp(wt, wb, .3) * .255
            for q, r, dx in ((shade(c, -.55), h * .036, h * .004), (shade(c, .34), h * .024, 0)):
                sp = g.stroke_paint(q, r)
                sp.setPathEffect(skia.DashPathEffect.Make([.01, gp], 0.))
                g.c.save()
                g.c.translate(dx, dx)
                g.c.drawPath(p, sp)
                g.c.restore()
        p = skia.Path()                                                            # khung và chữ khảm vàng: vạch
        for i in range(4):
            yy = lerp(y0, y1, (i + .5) / 4)
            p.moveTo(-wt * .13, yy)
            p.lineTo(wt * .13, yy)
        p.moveTo(0, y0)
        p.lineTo(0, y1)
        g.c.drawPath(p, g.stroke_paint(vang, max(1., h * .012), .9))
        g.curve([(-wt * 1.08, y1 + b * .07), (0, y1 + b * .10), (wt * 1.08, y1 + b * .07)], max(1., h * .012), shade(c, -.55), .8)
        if ky > .6:
            for s in (-1, 1):                                                      # mặt trống: xoáy mây
                g.curve([(0, y1 + b * .20), (s * wt * .34, y1 + b * .15), (s * wt * .46, y1 + b * .25), (s * wt * .26, y1 + b * .27), (s * wt * .26, y1 + b * .20)], max(1.2, h * .013), shade(c, -.55), .85)


def _luc_si(g, x, y, h, s=1):
    """Tượng đồng đứng đỡ xà: hai tay giơ, đầu đội; chân ở (x, y), đỉnh tay ở y − h."""
    c = '#6d7350'
    with g.at(x, y, scale=h / 100.):
        k = 2.4 * 100 / h
        ao = S([(-13, -52), (-16, -24), (-19, 0), (19, 0), (16, -24), (13, -52)])
        cyl(g, ao, '#5a2f2a', k, hi=.2)
        for q in (-9, 0, 9):
            g.line([(q * .8, -48), (q * 1.3, -2)], 1.4, '#2a1512', .6)
        g.line([(-17.5, -5), (17.5, -5)], 3.2, '#c79b4a', .9)
        for q in (-1, 1):
            net(g, [(q * 11, -68), (q * 22, -74), (q * 19, -97)], 7, c, k)
        ob(g, S([(-13, -52), (-14, -70), (-6, -76), (6, -76), (14, -70), (13, -52)]), [shade(c, .16), shade(c, -.3)], k)
        g.line([(-13, -53), (13, -53)], 4, '#2b2118')
        g.line([(s * 4, -56), (s * 15, -34)], 3.2, '#2b2118')                        # kiếm đeo trong bao, một nét
        ob(g, O(0, -85, 9, 10), [shade(c, .26), shade(c, -.25)], k)
        ob(g, L([(-10, -91), (10, -91), (9, -100), (-9, -100)]), [shade(c, -.1), shade(c, -.4)], k)
        for q in (-3.4, 3.4):
            g.ellipse(q, -85, 1.3, 1.5, '#1d1a14', outline=False, shade_k=0)
        g.line([(-2.6, -79.6), (2.6, -79.6)], 1.3, '#1d1a14')


def _xa(g, p0, p1, w0, w1, dau0=True, dau1=True):
    """Xà gỗ sơn đen vẽ son, đầu bịt đồng."""
    (xa, ya), (xb, yb) = p0, p1
    c = '#3a2620'
    q = L([(xa, ya), (xb, yb), (xb, yb + w1), (xa, ya + w0)])
    ob(g, q, [shade(c, .16), shade(c, -.25)], 2.4, kind='go', rot=90, a=.25)
    dash(g, [(xa, ya + w0 * .5), (xb, yb + w1 * .5)], w0 * .42, 13, 9, '#a8402e', .95)
    dash(g, [(xa + 4, ya + w0 * .5), (xb, yb + w1 * .5)], w0 * .16, 5, 17, '#d9b45e', .95)
    for on, x, y, w in ((dau0, xa, ya, w0), (dau1, xb, yb, w1)):
        if on:
            ob(g, R(x - 9, y - 3, 18, w + 6, 3), ['#a79a5e', '#5d5a38'], 2.2)


@asset('HC-PRP-041', 'Giàn chuông 65 quả, tượng người đỡ xà', era='CQ', basis='bộ chuông mộ Tăng hầu Ất, Tùy Châu, khoảng 433 TCN: ba tầng tám nhóm, giá hình thước thợ, tượng đồng đỡ xà; hoa văn và chữ vẽ khái quát bằng vạch', w=1270, h=556)
def gian_chuong(g, trong=(), go=(), bac=True, vo=True):
    """Nhánh dài nhìn thẳng, nhánh ngắn lùi vào sâu bên phải; quả lớn nhất ở góc phải tầng dưới. Đủ 65 quả: 19 trên, 33 giữa, 13 dưới.
    trong: chỉ số quả đã tháo (0..9 tầng dưới nhánh dài, 10..32 tầng giữa, 33..45 tầng trên, 46..48 / 49..58 / 59..64 nhánh ngắn dưới/giữa/trên); go: ((chỉ số, giây), ...) quả đung đưa sau cú gõ;
    bac: quả số 5 là chuông bác miệng phẳng của Sở; vo: cây vồ dài dựa đầu giàn."""
    hit = dict(go)
    x0, x1 = -606., 420.
    dx, dy, sc = 214., -52., .80                                                    # nhánh ngắn: dời, thu nhỏ ở đầu xa
    B1, B2, B3 = -318., -452., -546.

    def lac(i):
        t = g.t - hit.get(i, 1e9)
        return 3.4 * math.exp(-1.5 * t) * math.sin(t * 7.) if t > 0 else 0.

    def P(u, y):
        return x1 + dx * u, dy * u + y * lerp(1., sc, u)

    def qua(i, x, y, h, kieu, ky, rot=0.):
        if i in trong:
            g.curve([(x, y - 3), (x - 4, y + 8), (x + 4, y + 11), (x + 5, y + 4)], 3, '#a79a5e')
            return
        c = shade(DONG, rnd(f'chuông{i}').uniform(-.14, .12))
        _chuong(g, x, y, h, c, kieu, rot + lac(i), ky)
    contact(g, -90, 0, 560, 12, .30)
    soft(g, L([(x1 - 10, 6), (x1 + dx + 30, dy + 8), (x1 + dx + 20, dy - 8), (x1 - 40, -10)]), '#140f12', .30, 7)
    # nhánh ngắn: xa vẽ trước
    for u in (1., .52):
        px, py = P(u, 0)
        s = lerp(1., sc, u)
        cyl(g, S([(px - 34 * s, py), (px - 30 * s, py - 26 * s), (px, py - 40 * s), (px + 30 * s, py - 26 * s), (px + 34 * s, py)]), '#6f7350', 2.2)
        _luc_si(g, px, py - 36 * s, (-B1 - 60) * s, -1)
        qx, qy = P(u, B1)
        _luc_si(g, qx, qy, 106 * s, -1)
    n = 6
    for k in range(n):
        u = lerp(.97, .16, k / (n - 1))
        px, py = P(u, B3 + 16)
        s = lerp(1., sc, u)
        if k == 0:
            for uu in (.98, .56, .14):
                a, e = P(uu, B3), P(uu, B2)
                rod(g, a, e, 7, '#7b3d30')
        qua(64 - k, px, py, lerp(44, 58, k / (n - 1)) * s, 'nut', .3)
    _xa(g, P(.10, B3), P(1.02, B3), 14, 12, False, True)
    for k in range(10):
        u = lerp(.95, .10, k / 9)
        px, py = P(u, B2 + 24)
        qua(58 - k, px, py, lerp(66, 88, k / 9) * lerp(1., sc, u), 'dung', .3, 5)
    _xa(g, P(0, B2), P(1.05, B2), 24, 20, False, True)
    for k in range(3):
        u = (.80, .50, .20)[k]
        px, py = P(u, B1 + 28)
        qua(48 - k, px, py, (150, 172, 196)[k] * lerp(1., sc, u), 'dung', .7, 4)
    _xa(g, P(0, B1), P(1.05, B1), 28, 23, False, True)
    # nhánh dài
    if vo:
        rod(g, (x0 - 34, -8), (x0 + 8, -404), 8, '#b08a58')
        ob(g, R(x0 - 6, -420, 30, 20, 6), ['#c9a56c', '#7d5e38'], 2.2)
    for x in (x0 + 26, -96, x1 - 6):
        cyl(g, S([(x - 40, 0), (x - 36, -30), (x, -46), (x + 36, -30), (x + 40, 0)]), '#737852', 2.6)
        for q in (-20, 0, 20):
            g.curve([(x + q - 8, -10), (x + q, -26), (x + q + 8, -12), (x + q, -9)], 2.4, '#d9b45e', .7)
        _luc_si(g, x, -42, -B1 - 42 - 28, 1)
    big = (128, 138, 148, 160, 0, 184, 0, 200, 216, 236)
    xs = (-534, -462, -386, -306, -212, 0, 92, 172, 256, 346)
    hs = (126, 136, 146, 158, 170, 190, 178, 192, 210, 238)
    del big
    for i, (x, h) in enumerate(zip(xs, hs)):
        qua(i, x, B1 + 28, h, 'bac' if bac and i == 5 else 'dung', 1., 3.5 if not (bac and i == 5) else 0)
    _xa(g, (x0, B1), (x1 + 8, B1), 28, 28)
    for x in (x0 + 26, -96, x1 - 6):
        _luc_si(g, x, B1, 112, 1)
    slots = [lerp(x0 + 62, x1 - 44, i / 23.) for i in range(24)]
    slots = [x for x in slots if abs(x + 96) > 20][:23]
    for k, x in enumerate(slots):
        qua(10 + k, x, B2 + 24, 66 + 34 * abs(math.sin(k * .42 + .5)), 'dung', .5, 5)
    _xa(g, (x0, B2), (x1 + 8, B2), 24, 24)
    j = 33
    for a, e, n in ((x0 + 34, -196, 6), (-128, x1 - 30, 7)):
        for x in (a, e):
            rod(g, (x, B3), (x, B2), 8, '#7b3d30')
        for k in range(n):
            qua(j, lerp(a + 34, e - 34, k / (n - 1)), B3 + 16, 40 + 3.2 * k, 'nut', .5)
            j += 1
        _xa(g, (a - 14, B3), (e + 14, B3), 16, 16)


@asset('HC-PRP-042', 'Quả chuông lớn lẻ bộ trên xe bò', era='CQ', basis='chuông bác miệng phẳng quai rồng (quà Sở Huệ vương, khoảng 433 TCN) chở trên xe hai càng bánh nhiều nan; chằng buộc là dựng khái quát', w=738, h=362)
def chuong_xe_bo(g, di=0., bo=True, kieu='bac', he=0., go=None):
    """Đầu xe và bò quay về +x. di: quãng đã đi (px), quay bánh và bước chân bò khớp nhau; kieu: 'bac' quả vua Sở tặng, 'dung' quả lớn góc giàn bị loại (cán dài);
    he: 0..1 mép chuông nhấc hé (có người nấp trong lòng); go: giây có tiếng gõ khẽ, chuông rung nhẹ; bo=False: càng xe chống nạng."""
    r, ax, c = 86., -132., '#86603f'
    rot = math.degrees(di / r)
    xoc = 1.4 * math.sin(di / 23.) if di else 0.
    contact(g, ax, 0, 150, 10, .36)
    wheel(g, ax + 18, -r + 3, r * .95, shade(c, -.42), 18, rim=.13, hub=.17, rot=rot + 8, iron='#2f2a28')
    timber(g, [(-40, -108), (236 if bo else 206, -172 if bo else -108)], 12, 9, c=shade(c, -.25))
    if bo:
        contact(g, 214, 0, 126, 9, .34)
        with g.at(212, 0):
            bo_keo(g, di, '#a97b4c', 'ngan', gu=.5)
    with g.at(0, xoc):
        hop(g, -316, -100, 300, 16, 30, 12, c, 2.6)
        rom(g, -160, -112, 260, 20, 'rơm lót chuông', n=34)
        H = 236. if kieu == 'bac' else 262.
        lac = 0.
        if go is not None and g.t > go:
            lac = .9 * math.exp(-5 * (g.t - go)) * math.sin((g.t - go) * 46)
        hb = 15. * ease(he)
        px = 88. if kieu == 'bac' else 82.
        with g.at(-176 + px, -118):                                                # bản lề nhấc ở mép phải
            if he > .02:
                g.poly([(-px * 2 + 6, 0), (0, 0), (-px * 2 + 6, -2 * px * math.sin(math.radians(hb)))], '#120d10', outline=False, shade_k=0)
                if he > .5:                                                        # hai mắt trong bóng tối
                    for q in (0, 15):
                        g.ellipse(-px * 1.80 + q, -15, 5, 5.4 * (1 if (g.t * .4) % 1 > .05 else .15), '#f7efdc', outline=False, shade_k=0)
                        g.ellipse(-px * 1.80 + q + 1.4, -14.6, 2.3, 2.7, '#17110f', outline=False, shade_k=0)
            with g.at(0, 0, rot=hb + lac):
                _chuong(g, -px, -H, H, shade(DONG, .04), kieu, 0, 1.)
                yb = -H * .30
                for q in (0, 9):                                                   # hai vòng thừng quanh bụng chuông
                    day(g, [(-px * 1.90, yb + q), (-px, yb + q + 9), (-px * .10, yb + q)], 5)
                nut(g, -px, yb + 12, 1.1)
        for x, e in ((-300, -244), (-30, -104)):                                    # dây chằng xuống thành xe
            day(g, [(e, -118 - H * .34), ((x + e) / 2, -118 - H * .16), (x, -106)], 4.6)
        ob(g, R(-322, -108, 312, 15, 2), [shade(c, .16), shade(c, -.24)], 2.8, kind='go', rot=90, a=.4)
        for x in (-312, -272, -70, -20):
            timber(g, [(x, -94), (x, -140)], 9, c=c)
            g.c.drawPath(R(x - 4.5, -140, 9, 46), g.stroke_paint(shade(c, -.72), 2))
        dots(g, [(-306, -100), (-22, -100)], 4.2, 40, '#2e221a')
    tip = (262, -190) if bo else (216, -102)
    q = timber(g, [(-60, -101), tip], 14, 10, c=c)
    g.c.drawPath(q, g.stroke_paint(shade(c, -.72), 2.4))
    if bo:                                                                         # ách gỗ
        net(g, [(256, -214), (270, -226), (290, -222), (302, -206)], 11, shade(c, .08), 4)
        net(g, [(262, -216), (254, -170), (272, -130), (290, -136)], 4.6, '#b08a58', 3.4)
        day(g, [(262, -192), (268, -206), (272, -222)], 5)
    else:
        q = timber(g, [(186, -100), (192, 0)], 11, c=shade(c, -.1))
        g.c.drawPath(q, g.stroke_paint(shade(c, -.72), 2.2))
        contact(g, 192, 0, 16, 3, .34)
    wheel(g, ax, -r, r, c, 18, rim=.14, hub=.19, rot=rot, iron='#4a433e')
    ob(g, R(ax - 8, -r - 6, 16, 12, 3), ['#8d8a5e', '#4d4c30'], 2)                  # chốt đầu trục đồng


# ================================================================ Chiến Quốc: thư lính Tần
@asset('HC-PRP-043', 'Thư gỗ hai mặt chữ, dây buộc', era='CQ', basis='hai mảnh thư gỗ của lính Tần, mộ số 4 Thụy Hổ Địa, An Lục, thế kỷ 3 TCN; phóng 1,6 lần, chữ là vạch', w=68, h=128, held=True)
def thu_go(g, held=True, mo=.5, mat=1, lat=0., buoc=True, uot=0.):
    """Gốc ở chỗ tay cầm (chân hai mảnh gỗ). mo: 0 hai mảnh úp khít … 1 xòe rộng để đọc; mat: 1 hay 2, mặt chữ quay ra; lat: 0..1 đang lật mặt; buoc: còn sợi dây gai buộc; uot: 0..1 gỗ ướt mưa."""
    c = mix('#c79f68', '#7d5f42', .5 * clamp(uot))
    sw = .10 * math.sin(g.t * 1.5)

    def tam(rot, key, sau, lech):
        with g.at(0, 10, rot=rot, scale=max(.06, abs(math.cos(math.pi * clamp(lat)))), sy=1.):
            P = L([(-13, 6), (13, 5), (14, -112 + lech), (4, -114 + lech), (-13, -110 + lech)])
            ob(g, P, [shade(c, .24 if not sau else .02), shade(c, -.10 if not sau else -.30)], 2.4, kind='go', a=.5, scale=.4)
            q = quad((-12, -106 + lech), (13, -108 + lech), (12, 2), (-12, 2))
            cot_chu(g, q, 2, key, 2.1, '#2c211c', .88, .62 if key.endswith('2') else .95, 11, .10, .92, .04, .96)
            if sau:
                g.line([(-9, -104 + lech), (-9, 0)], 1.4, shade(c, .4), .5)
    with thang(g, 0., held):
        g.c.scale(.92, .92)
        g.c.translate(0, 20)                                                       # chừa mặt người đọc: hai mảnh ngả ra phía trước
        tam(30 * mo + 9, f'thư gỗ mặt {3 - mat}', True, 6)
        tam(4 * mo + 6, f'thư gỗ mặt {mat if lat < .5 else 3 - mat}', False, 0)
        g.c.translate(0, -8)
        if buoc:
            for y in (-1, -7):
                day(g, [(-16, y + 3), (0, y + 6), (16, y)], 3.4, '#a5563c')
            nut(g, 3, 2, .72, '#b3603f', tua=False)
            g.curve([(3, 3), (9 + 10 * sw, 22), (4 + 30 * sw, 44)], 4.2, '#4a2016')
            g.curve([(3, 3), (9 + 10 * sw, 22), (4 + 30 * sw, 44)], 2.4, '#b3603f')
            g.curve([(2, 3), (-5 + 8 * sw, 20), (-9 + 26 * sw, 34)], 4.2, '#4a2016')
            g.curve([(2, 3), (-5 + 8 * sw, 20), (-9 + 26 * sw, 34)], 2.4, '#b3603f')
        if uot > .3:
            for i in range(4):
                u = (g.t * .5 + i * .27) % 1
                g.ellipse(-10 + i * 7, 14 + 40 * u, 1.8, 3.4, '#bcd3da', outline=False, shade_k=0, alpha=(1 - u) * uot)


def _ao_he(g, k, gio=0., key=0):
    """Một chiếc áo hè đơn, cổ chéo; gốc ở giữa cổ áo phía sau (điểm vắt sào), k: 1..6."""
    c = ('#d9cba6', '#cdbb94', '#c2ab80', '#8fa3a0', '#7e4a38', '#e3d9bd')[k - 1]
    dai = (104, 100, 108, 84, 122, 92)[k - 1]
    tay = (66, 62, 64, 36, 58, 62)[k - 1]                                            # dài tay áo
    mieng = (25, 24, 26, 30, 44, 24)[k - 1]                                          # rộng miệng tay
    than = (33, 34, 35, 31, 34, 32)[k - 1]
    sw = gio * (3.2 * math.sin(g.t * 1.4 + key) + 1.6 * math.sin(g.t * 2.7 + key * 2))
    seam = shade(c, -.55)

    def ong(s, cut_=False):
        t = tay * (.34 if cut_ else 1.)
        pts = [(s * 12, -3), (s * (than + t * .5), 0), (s * (than + t), 3 + abs(sw) * .3), (s * (than + t) + sw * .5, 3 + mieng), (s * (than + t * .45), mieng * (.95 if k != 5 else .82) + 4), (s * (than - 2), 34)]
        if k == 5:                                                                 # ống tay thụng kiểu Sở, bo sẫm
            pts = [(s * 12, -3), (s * (than + t * .5), -1), (s * (than + t), 2), (s * (than + t) + sw * .6, 36), (s * (than + t * .72) + sw * .4, 54), (s * (than + t * .3), 44), (s * (than - 2), 32)]
        ob(g, L(pts), [shade(c, .10), shade(c, -.20)], 2.4, kind='min', a=.24)
        return t
    ong(-1)
    ong(1, k == 6)
    d = sw * .8
    lung = L([(-14, -5), (14, -5), (15, 6), (0, 12), (-15, 6)])
    ob(g, lung, [shade(c, -.30), shade(c, -.44)], 1.8)
    if k == 5:
        p = S([(-30, -2), (-than, 34), (-than - 3 + d * .4, dai * .7), (-than - 9 + d, dai - 6), (-8 + d, dai + 6), (than + 6 + d, dai - 10), (than + 2 + d * .4, dai * .6), (than, 34), (30, -2), (14, -5), (0, 44), (-14, -5)])
    else:
        p = L([(-30, -3), (-than, 32), (-than - 2 + d * .5, dai * .62), (-than - 5 + d, dai), (0 + d, dai + 3), (than + 5 + d, dai - 1), (than + 2 + d * .5, dai * .62), (than, 32), (30, -3), (13, -5), (1, 40), (-13, -5)])
    ob(g, p, [shade(c, .20), shade(c, -.16)], 2.6, kind='min', a=.24)
    if k == 5:
        with g.clip(p):
            g.curve([(-than - 12 + d, dai - 8), (-8 + d, dai + 4), (than + 10 + d, dai - 12)], 13, '#2c2a33')
        for s in (-1, 1):
            e = s * (than + tay)
            g.line([(e, 5), (e + sw * .6, 33)], 7, '#2c2a33')
    co = {5: '#2c2a33', 4: '#5e7472'}.get(k, shade(c, -.34))
    g.line([(-13, -5), (3, 44), (18 + d * .3, dai * .60)], 8.4, shade(co, -.5))        # cổ chéo vạt trái đè phải
    g.line([(-13, -5), (3, 44), (18 + d * .3, dai * .60)], 5.4, co)
    g.line([(13, -5), (3, 30)], 8.4, shade(co, -.5))
    g.line([(13, -5), (3, 30)], 5.4, co)
    # đường may: chỗ khác nhau của sáu chiếc
    if k == 1:                                                                     # mũi đều, ngả phải
        for s in (-1, 1):
            dash(g, [(s * (than - 6), 34), (s * (than - 3) + d * .8, dai - 4)], 2, 6, 4, seam)
        dash(g, [(-than + d, dai - 9), (than + d, dai - 9)], 2, 6, 4, seam)
    elif k == 2:                                                                   # mũi xiên ngược của người thuận tay trái
        for i in range(9):
            y = 40 + i * (dai - 48) / 8
            for s in (-1, 1):
                x = s * (than - 5) + d * y / dai
                g.line([(x + 4, y - 4), (x - 4, y + 4)], 2.2, seam)
        for i in range(8):
            x = -than + 5 + i * (2 * than - 10) / 7 + d
            g.line([(x + 4, dai - 12), (x - 3, dai - 5)], 2.2, seam)
    elif k == 3:                                                                   # vá
        va(g, [(-28, 58), (-6, 56), (-4, 82), (-27, 84)], '#8e8a6a')
        va(g, [(16, dai - 34), (34, dai - 32), (33, dai - 10), (15, dai - 12)], '#a0785a')
        va(g, [(-than - 40, 8), (-than - 20, 8), (-than - 20, 25), (-than - 40, 25)], '#7e6a55')
    elif k == 4:                                                                   # áo cộc, xẻ tà, buộc dải
        g.line([(than - 1 + d * .7, dai * .64), (than - 6 + d, dai)], 3, seam)
        g.curve([(18, dai * .60), (30, dai * .68), (24 + sw, dai * .92)], 3, co)
        g.curve([(18, dai * .60), (12, dai * .72), (16 + sw, dai * .88)], 3, co)
    elif k == 6:                                                                   # áo may dở: thiếu một ống tay, kim còn cài
        e = than + tay * .34
        dash(g, [(e, 4), (e, 26)], 2.2, 4, 4, seam)
        g.curve([(e, 18), (e + 14, 34), (e + 6 + sw, 58), (e + 12 + sw, 80)], 1.8, '#5b2f22')
        g.line([(e + 12 + sw, 80), (e + 12 + sw, 96)], 2.6, '#5e646b')
        dash(g, [(-than + d, dai - 6), (d, dai - 4)], 2, 4, 7, seam)
    nep(g, [(-10, 48), (-12 + d * .4, dai * .7), (-14 + d, dai - 8)], 2.6, c)


@asset('HC-PRP-044', 'Áo hè sáu chiếc khác nhau đường may', era='CQ', basis='áo đơn vải gai cổ chéo (đan y) thời Chiến Quốc–Tần, thư lính Thụy Hổ Địa xin áo hè; kiểu may từng chiếc là hư cấu', w=560, h=350)
def ao_he(g, chiec=0, gio=1., gap=0):
    """chiec=0: cả sáu chiếc phơi hai sào trên giá tre (1 mũi đều tay phải, 2 mũi xiên ngược tay trái, 3 vá, 4 cộc tay xẻ tà, 5 tay thụng bo sẫm kiểu Sở, 6 may dở còn kim).
    chiec=1..6: một chiếc, gốc ở cổ áo, để giơ hoặc khoác; gap=1..6: chồng áo gấp buộc dây, gốc ở sàn. gio: sức gió."""
    if gap:
        contact(g, 0, 0, 46, 5, .4)
        for i in range(gap):
            c = ('#d9cba6', '#8fa3a0', '#c2ab80', '#7e4a38', '#cdbb94', '#e3d9bd')[i]
            ob(g, R(-42 + (i % 3 - 1) * 2, -(i + 1) * 11, 84, 11, 5), [shade(c, .16), shade(c, -.24)], 2.2, kind='min', a=.24)
            g.line([(-36, -(i + 1) * 11 + 6), (30, -(i + 1) * 11 + 6)], 1.4, shade(c, -.4), .7)
        h = gap * 11
        ob(g, L([(-40, -h), (40, -h), (33, -h - 12), (-33, -h - 12)]), ['#e6dab8', '#c5b48c'], 2.2, kind='min', a=.24)
        g.line([(-14, -h - 11), (0, -h - 2), (13, -h - 11)], 4, '#a08c62')
        for x in (-22, 22):
            g.line([(x, 0), (x * .96, -h), (x * .84, -h - 12)], 4.6, '#4a2016')
            g.line([(x, 0), (x * .96, -h), (x * .84, -h - 12)], 2.6, '#a5563c')
        return
    if chiec:
        _ao_he(g, int(chiec), gio, 0)
        return
    tre = '#a99a55'
    contact(g, 0, 2, 270, 9, .30)
    for x, s in ((-262, -1), (262, 1)):                                              # hai cặp cọc chéo
        for e in (-16, 18):
            rod(g, (x + e * 1.3, 0), (x - e * .3, -346), 7, shade(tre, -.12 if e < 0 else 0))
        day(g, [(x - 9, -326), (x, -321), (x + 9, -327)], 4, '#8a6a42')
        day(g, [(x - 13, -170), (x, -165), (x + 13, -171)], 4, '#8a6a42')
    for y, w in ((-318, 278), (-164, 274)):
        ob(g, R(-w, y - 5, 2 * w, 10, 5), [shade(tre, .30), shade(tre, -.34)], 2.4)
        for q in range(-3, 4):
            g.line([(q * 78 + 20, y - 5), (q * 78 + 20, y + 5)], 2.4, shade(tre, -.5))
    for i, (x, y) in enumerate(((-172, -316), (4, -316), (176, -316), (-176, -162), (0, -162), (174, -162))):
        with g.at(x, y):
            _ao_he(g, (1, 4, 3, 2, 5, 6)[i], gio, i * 1.1)


# ================================================================ Chiến Quốc: kênh Trịnh Quốc
def _vach(g, x, y0, y1, w, n, c, key='', sau=None):
    """n vạch khắc ngang trên cán thẳng đứng, từ y0 (dưới) lên y1; mỗi vạch thứ năm dài hơn."""
    for i in range(n):
        y = lerp(y0, y1, i / max(1, n - 1))
        k = 1. if i % 5 == 4 else .62
        g.line([(x - w / 2, y), (x - w / 2 + w * k, y)], 2.6 if i % 5 == 4 else 2., sau or shade(c, -.7), .95)


@asset('HC-PRP-045', 'Cái mai cán gỗ có vạch, sáu trạng thái mòn', era='CQ', basis='mai (sáp) lưỡi gỗ bịt sắt chữ U cán gỗ tròn, công cụ đào kênh Chiến Quốc–Tần; vạch trên cán là hư cấu của phim', w=56, h=342, held=True)
def cai_mai(g, held=True, mon=1, buoc=False, cam_dat=True, nua=False, bong=0., xuong=205.):
    """Mai dựng đứng. Cầm tay: gốc ở lòng bàn tay, lưỡi chạm đất cách tay `xuong` đơn vị (thế tay cầm chuẩn là 205); held=False: gốc ở chân lưỡi, cam_dat cắm vào mô đất.
    mon 1..6: vạch dày dần (4 → 46), chỗ tay nắm lõm và bóng dần, lưỡi sắt cùn dần; buoc: cán gãy đã nẹp, quấn dây; nua: nửa vạch cuối khắc dở; bong: 0..1 vệt nắng trên chỗ nắm."""
    m = int(clamp(mon, 1, 6))
    k = (m - 1) / 5.
    c = mix('#b98f58', '#8a6238', k)
    with thang(g, 0., held):
        y0 = xuong if held else (18. if cam_dat else 0.)
        if not held:
            contact(g, 0, 0, 40, 6, .34)
        g.c.save()
        g.c.translate(0, y0)
        if not held and cam_dat:                                                   # phần lưỡi ngập đất không vẽ
            g.c.clipRect(skia.Rect.MakeLTRB(-90, -400, 90, -12))
        luoi = lerp(70, 54, k)
        # vai gỗ và lưỡi sắt
        vai_ = L([(-25, -96), (-8, -112), (8, -112), (25, -96), (24, -27), (-24, -27)])
        ob(g, vai_, [shade(c, .10), shade(c, -.28)], 2.6, kind='go', a=.45)
        sat = '#5b5f66'
        u = skia.Path()
        u.moveTo(-27, -luoi - 4)
        u.lineTo(-27, -22)
        u.quadTo(-25, -2 - 5 * k, 0, 0 - 6 * k)
        u.quadTo(25, -2 - 9 * k, 27, -22 - 4 * k)
        u.lineTo(27, -luoi - 4)
        u.lineTo(16, -luoi - 4)
        u.lineTo(15, -36)
        u.quadTo(0, -26, -15, -36)
        u.lineTo(-16, -luoi - 4)
        u.close()
        ob(g, u, [shade(sat, .25), shade(sat, -.3)], 2.6, kind='min', a=.4)
        g.curve([(-21, -14 - 4 * k), (0, -5 - 7 * k), (21, -14 - 8 * k)], 2.2, shade(sat, .7), .75)
        with g.clip(u):                                                            # mẻ và rỉ
            for i in range(m - 1):
                q = rnd(f'mẻ{i}').uniform(-20, 20)
                g.poly([(q - 4, 2), (q, -11 - 5 * k), (q + 4, 2)], '#2b2a2c', outline=False, shade_k=0, alpha=.8)
        if True:                                                                   # đất dính
            g.poly([(-23, -62), (-10, -72), (4, -64), (16, -70), (23, -58), (22, -46), (-23, -46)], '#6b5136', outline=False, smooth=True, shade_k=0, alpha=.75)
        # cán: thắt dần ở hai chỗ tay nắm
        a, b = -104., -332.
        th = 3.4 * k
        pts_l, pts_r = [], []
        for i in range(23):
            y = lerp(a, b, i / 22)
            nam = math.exp(-((y + 205) / 15) ** 2) + .8 * math.exp(-((y + 284) / 14) ** 2)
            r = 6.6 - th * nam
            pts_l.append((-r, y))
            pts_r.append((r, y))
        can = S([*pts_l, (0, b - 4), *pts_r[::-1], (0, a + 3)])
        cyl(g, can, c, 2.6, hi=.32, lo=-.40, kind='go', a=.42)
        ob(g, R(-9, b - 9, 18, 13, 5), [shade(c, .14), shade(c, -.3)], 2.4)
        if m > 1:                                                                  # chỗ nắm sẫm và bóng
            with g.clip(can):
                for yy, q in ((-205, 1.), (-284, .8)):
                    g.ellipse(0, yy, 12, 26 * q, '#4c2f18', outline=False, shade_k=0, alpha=.34 * k + .1, blur=5)
                    g.line([(-2.6, yy - 15), (-2.6, yy + 15)], 2.2, '#f6e2ba', .25 + .5 * k + .25 * bong)
        n = (4, 11, 19, 28, 37, 46)[m - 1]
        d1 = min(n, 11 if n < 28 else 17)
        _vach(g, 0, -116, -116 - min(72., 7.2 * (d1 - 1)), 11, d1, c)
        if n > d1:
            _vach(g, 0, -224, -224 - min(40., 6.4 * (n - d1 - 1)), 11, min(n - d1, 12), c)
        if n - d1 > 12:
            _vach(g, 0, -300, -326, 11, min(8, n - d1 - 12), c)
        if nua:
            g.line([(-6, -271), (-.5, -271)], 3.4, '#2a1a10')
            g.line([(-6, -274), (-.5, -274)], 1.6, '#f1d8a8')
        if buoc:
            for q in (-7.4, 7.4):
                g.line([(q, -222), (q, -270)], 6.4, shade(c, -.6))
                g.line([(q, -222), (q, -270)], 3.8, shade(c, .3))
            for y in (-228, -237, -246, -255, -264):
                g.line([(-11, y + 2.4), (11, y - 2.4)], 6, '#3f2d1a')
                g.line([(-11, y + 2.4), (11, y - 2.4)], 3.6, '#c0a068')
            g.curve([(10, -228), (19, -218), (16, -202 + 2 * math.sin(g.t * 1.6))], 3, '#c0a068')
        g.c.restore()
        if not held and cam_dat:
            mo_dat(g, 0, 3, 44, 17, key='mô mai')


@asset('HC-PRP-046', 'Thước quan dài và mẩu thước cưa thừa', era='CQ', basis='thước một trượng (mười xích, khoảng 231 cm) và thước xích đồng, gỗ thời Tần; chuyện cưa đầu thước là hư cấu', w=50, h=458, held=True)
def thuoc_quan(g, held=True, khop=0., manh=True, tay='thuoc', lung=0., xuong=205.):
    """held=True: thước dựng đứng, gốc ở lòng bàn tay, chân thước chạm đất cách tay `xuong`; mẩu cưa buộc dây treo ở thân thước. held=False: hai cọc chống thước nằm ngang trước mặt, gốc ở sàn giữa thước. tay='manh': chỉ cầm mẩu cưa một đốt.
    khop: 0 mẩu cưa rời ra … 1 khớp khít vào đầu thước (vân gỗ liền nhau); manh=False: chưa cưa, đầu thước nguyên; lung: 0..1 vệt sáng chỗ vết cưa mới."""
    c, moi = '#7a5a3a', '#e6c48c'

    def vach(x0, x1, y0, y1, n0, xich):
        for i in range(int((x1 - x0) / (xich / 10.)) + 1):
            x = x0 + i * xich / 10.
            j = (i + n0) % 10
            h = 1. if j == 0 else (.66 if j == 5 else .38)
            g.line([(x, y0), (x, lerp(y0, y1, h))], 3. if j == 0 else 1.9, '#241910', .95)
            if j == 0:
                g.ellipse(x, lerp(y0, y1, .80), 3.1, 3.1, '#d9b45e', outline=False, shade_k=0)

    def khuc(x0, x1, w, moi0=False, moi1=False):
        p = R(x0, -w / 2, x1 - x0, w, 1.5)
        ob(g, p, [shade(c, .22), shade(c, -.16)], 2.6, kind='go', rot=90, a=.55, scale=.8)
        for yy, a in ((-w * .18, .5), (w * .10, .45), (w * .30, .35)):              # vân gỗ chạy suốt, để mẩu khớp nối liền
            g.curve([(x0 + 2, yy + 1.6 * math.sin(x0 * .05)), ((x0 + x1) / 2, yy + 1.6 * math.sin((x0 + x1) * .025)), (x1 - 2, yy + 1.6 * math.sin(x1 * .05))], 1.3, shade(c, -.45), a)
        for on, x, s in ((moi0, x0, 1), (moi1, x1, -1)):                           # mặt cưa mới: gỗ sáng, răng cưa lởm
            if on:
                pts = [(x, -w / 2 + 1)] + [(x + s * (9 if i % 2 else 5), lerp(-w / 2 + 1, w / 2 - 1, i / 6)) for i in range(7)] + [(x, w / 2 - 1)]
                g.poly(pts, moi, outline=False, shade_k=0)
                g.line([(x, -w / 2), (x, w / 2)], 2.4, shade(moi, -.5))
                if lung:
                    g.glow(x, 0, 34, '#ffe6a8', .8 * lung)
    if tay == 'manh':
        with thang(g, 0., held):
            with g.at(0, -14, rot=-78):
                khuc(-22, 34, 20, moi0=True)
                vach(-12, 32, -10, 10, 1, 46)
        return
    if held:
        with thang(g, 0., True):
            g.c.rotate(-90)                                                        # x chạy lên trời
            khuc(-xuong, 455 - xuong if manh else 474 - xuong, 18, moi1=manh)
            vach(-xuong + 14, 450 - xuong, -9, 9, 0, 46)
            ob(g, R(-xuong - 1, -11, 12, 22, 2), ['#a79a5e', '#5d5a38'], 2.2)
        if manh:
            with thang(g, 0., True):
                sw = 3.4 * math.sin(g.t * 1.5)
                for y in (-92, -87):
                    g.line([(-11, y), (11, y + 2)], 4.6, '#4a2016')
                    g.line([(-11, y), (11, y + 2)], 2.8, '#b3603f')
                day(g, [(10, -88), (22, -78), (27 + sw * .3, -50)], 3.4, '#b3603f', xoan=False)
                with g.at(27 + sw * .3, -52, rot=90 + sw):
                    khuc(0, 50, 18, moi0=True)
                    vach(8, 48, -9, 9, 2, 46)
                    g.line([(7, -10), (7, 10)], 3.4, '#b3603f')
        return
    contact(g, 0, 2, 190, 6, .26)
    for x in (-128, 128):                                                          # hai cọc chạc
        q = timber(g, [(x, 4), (x, -112)], 11, 9, c='#8b6a44')
        g.c.drawPath(q, g.stroke_paint('#33241a', 2.2))
        for s in (-1, 1):
            net(g, [(x, -106), (x + s * 10, -122), (x + s * 15, -142)], 7, '#8b6a44')
    L_ = 200.
    with g.at(-34, -126):
        khuc(-L_, L_, 26, moi1=manh)
        vach(-L_ + 14, L_ - 8, -13, 13, 0, 46)
        ob(g, R(-L_ - 6, -16, 14, 32, 2), ['#a79a5e', '#5d5a38'], 2.4)
        if manh:
            e = 1 - ease(khop)
            with g.at(L_ + 24 + 42 * e, -30 * e + 0, rot=14 * e):
                khuc(-24, 26, 26, moi0=True)
                vach(-16, 24, -13, 13, 2, 46)


@asset('HC-PRP-047', 'Bát nước làm mức, thuyền lá', era='CQ', basis='phép lấy mức bằng mặt nước (chuẩn) trong sách thời Chiến Quốc–Hán; bát gốm đất nung và cọc ngắm dựng khái quát', w=354, h=198)
def bat_nuoc(g, chi='ca', me=False, day_=1., nghieng=0., noi=0., day_ngam=True):
    """Bát nước kê trên cọc bệ đất, dây ngắm hai cọc, chiếc thuyền lá thả bên cạnh. chi: 'ca' cả bộ, 'bat' riêng bát (gốc ở đáy bát), 'thuyen' riêng thuyền lá có vạt nước.
    me: miệng mẻ một mảnh; day_: 0..1 mực nước; nghieng: bát nghiêng (độ), mặt nước vẫn ngang; noi: quãng thuyền trôi (px)."""
    def thuyen(x, y, s=1.):
        bob = 1.6 * math.sin(g.t * 1.7 + x)
        with g.at(x, y + bob, rot=2.4 * math.sin(g.t * 1.3 + x), scale=s):
            la = '#6f9440'
            ob(g, S([(-44, -10), (-30, 3), (0, 8), (30, 3), (47, -13), (28, -9), (0, -4), (-28, -7)]), [shade(la, .20), shade(la, -.35)], 2.4)
            g.poly([(-40, -9), (-26, -6), (0, -3.5), (28, -8), (42, -12), (24, -13), (0, -11), (-26, -12)], shade(la, -.45), outline=False, smooth=True, shade_k=0)
            g.curve([(-40, -7), (0, 4), (42, -11)], 1.6, shade(la, .55), .8)
            g.line([(-3, -5), (0, -52)], 4.4, '#33241a')
            g.line([(-3, -5), (0, -52)], 2.4, '#a5814e')
            sail = S([(2, -50), (25, -36), (27, -18), (3, -13)])
            ob(g, sail, [shade('#97b35a', .16), shade('#97b35a', -.22)], 2.2)
            for q in (-42, -33, -24):
                g.curve([(3, q + 4), (15, q + 6), (25, q + 10)], 1.3, '#56712f', .8)
    if chi == 'thuyen':
        song(g, -130, 130, 0, 16, key='nước thuyền')
        thuyen(noi, -7)
        g.curve([(noi - 40, 5), (noi, 9), (noi + 44, 4)], 2.4, '#e3f1ee', .7)
        return

    def bat(x, y):
        c = '#a0643f'
        bat_tron(g, x, y, 62, 52, c, ('#d8ecea', '#5f97a3'), day_, nghieng, det=.23)
        with g.at(x, y, rot=nghieng):
            g.curve([(-55, -24), (0, -11), (55, -24)], 2.2, shade(c, -.45), .7)
            g.curve([(-52, -19), (0, -6), (52, -19)], 1.6, shade(c, .4), .4)
            if me:
                g.poly([(17, -40), (24, -54), (46, -50), (45, -38), (34, -29)], '#dcab84', shade_k=.1, width=2.2)
                g.line([(34, -29), (26, -18), (31, -9)], 2., shade(c, -.7))
    if chi == 'bat':
        contact(g, 0, 0, 40, 5, .36)
        bat(0, 0)
        return
    contact(g, -60, 0, 60, 6, .36)
    # bệ đất nện
    ob(g, L([(-118, 2), (-108, -92), (-12, -92), (-2, 2)]), ['#a0805a', '#6b4f34'], 2.8, kind='dat', a=.55)
    ob(g, L([(-108, -92), (-12, -92), (-22, -102), (-98, -102)]), ['#c2a177', '#a0805a'], 2.4, kind='dat', a=.4)
    for y in (-22, -46, -70):
        g.line([(-113 - y * .1, y), (-7 + y * .1, y + 1)], 1.8, '#4f3a26', .5)
    bat(-60, -99)
    if day_ngam:                                                                   # hai cọc và sợi dây ngang mặt nước
        for x, y in ((-168, 0), (52, 0)):
            contact(g, x, 0, 14, 3, .3)
            q = timber(g, [(x, y + 2), (x, -196)], 10, 8, c='#8b6a44')
            g.c.drawPath(q, g.stroke_paint('#33241a', 2.2))
            for yy in (-163, -156):
                g.line([(x - 6, yy), (x + 6, yy)], 3.4, '#a83c2a')
        g.line([(-168, -160), (52, -160)], 3.8, '#3a1c14')
        g.line([(-168, -160), (52, -160)], 2., '#e0b98a')
    # máng nước nhỏ với thuyền lá
    ob(g, S([(72, 2), (84, -10), (128, -13), (166, -9), (176, 2), (126, 8)]), ['#8a6c49', '#5b432c'], 2.4, kind='dat', a=.5)
    fill(g, O(125, -3, 43, 6.4), ['#9ccac8', '#3f7280'], (0, -9), (0, 4))
    with g.clip(skia.Path().addRect(skia.Rect.MakeLTRB(70, -90, 180, 3))):
        thuyen(125 + clamp(noi, -14, 14), -9, .84)


# ================================================================ Chiến Quốc: chợ Hàm Dương treo nghìn thẻ chữ
@asset('HC-PRP-048', 'Mành thẻ tre khổng lồ có dây xâu', era='CQ', basis='thẻ tre xâu dây (giản sách) thời Chiến Quốc–Tần phóng lớn; cảnh treo sách ở cổng chợ Hàm Dương theo Sử ký, truyện Lã Bất Vi', w=560, h=560)
def manh_the(g, cuon=0., gio=1., the=None, moi=None, roi=0., gia=True):
    """Mành ba tầng thẻ treo xà, gốc ở sàn giữa mành. cuon: 0 thả hết … 1 cuộn gọn lên xà; gio: sức gió lay; the: chỉ số thẻ (0..23) sáng rõ để quay cận;
    moi: chỉ số thẻ vừa thay, gỗ còn tươi; roi: 0..1 thẻ `the` tuột dây rơi xuống đất; gia=False: chỉ mành, treo vào cổng của cảnh nền."""
    tre = '#c3a25c'
    W, n = 226., 24
    top, cao, ho = -506., 146., 8.
    ds = 1 - clamp(cuon)
    if gia:
        contact(g, 0, 2, 270, 8, .30)
        for x in (-256, 256):
            ob(g, S([(x - 24, 2), (x - 19, -18), (x + 19, -18), (x + 24, 2)]), ['#a39d90', '#6b665e'], 2.6, kind='dat', a=.4)
            q = timber(g, [(x, -14), (x, -536)], 21, 18, c='#7b3d30')
            g.c.drawPath(q, g.stroke_paint('#2b1512', 2.8))
        ob(g, L([(-280, -542), (280, -542), (274, -520), (-274, -520)]), ['#8a4838', '#4e251d'], 2.8, kind='go', rot=90, a=.4)
        for x in (-272, 272):
            ob(g, R(x - 8, -546, 16, 30, 3), ['#a79a5e', '#5d5a38'], 2.2)
    for x in (-150, 0, 150):
        day(g, [(x, -528), (x + 1, -516), (x, top)], 5, '#a5563c')

    def lay(x, y):
        k = clamp((y - top) / 460.)
        return gio * k * (9 * math.sin(g.t * 1.2 - x * .010) + 4 * math.sin(g.t * 2.3 - x * .02 - y * .004)), gio * k * 5 * math.sin(g.t * 1.2 - x * .010 + 1.2)
    if cuon > .03:                                                                 # phần đã cuộn nằm sát xà
        rc = 12 + 26 * clamp(cuon)
        yc = top + rc + 3 + ds * (3 * cao + 2 * ho)
        lan = (-W - 8, W + 8)
    if ds > .02:
        lim = ds * (3 * cao + 2 * ho)
        for tang in range(3):
            y0 = top + tang * (cao + ho)
            if (y0 - top) >= lim:
                break
            h = min(cao, lim - (y0 - top))
            for i in range(n):
                j = tang * n + i
                x = lerp(-W, W, (i + .5) / n)
                w = 2 * W / n - 2.2
                if tang == 1 and the == i and roi > 0:
                    continue
                r = rnd(f'thẻ lớn {j}')
                dx0, dy0 = lay(x, y0)
                dx1, dy1 = lay(x, y0 + h)
                cc = mix(shade(tre, r.uniform(-.20, .10)), '#ecd38b', .85 if tang == 1 and moi == i else 0.)
                P = [(x - w / 2 + dx0, y0 + dy0), (x + w / 2 + dx0, y0 + dy0), (x + w / 2 + dx1, y0 + h + dy1), (x - w / 2 + dx1, y0 + h + dy1)]
                p = L(P)
                ob(g, p, [shade(cc, .20), shade(cc, -.14)], 1.9, (P[0][0], 0), (P[1][0], 0), ink=shade(cc, -.66))
                if tang == 1 and the == i:
                    g.glow((P[0][0] + P[1][0]) / 2, y0 + h / 2, 46, '#ffe9b0', .55)
                    ob(g, p, ['#f0d796', '#d8b566'], 2.4)
                if h > cao * .55:
                    q = quad(*P)
                    vv, u = .07, .5
                    ph = skia.Path()
                    while vv < h / cao * .93:
                        if not (.20 < vv < .29 or .71 < vv < .80):
                            k = r.random()
                            for a, b in (((-.24, 0), (.24, 0)), ((0, -.02), (0, .025))) if k < .3 else ((((-.24, 0), (.24, 0)),) if k < .6 else (((-.2, -.015), (.18, .02)),)):
                                ph.moveTo(*q(u + a[0], vv + a[1]))
                                ph.lineTo(*q(u + b[0], vv + b[1]))
                        vv += .058
                    g.c.drawPath(ph, g.stroke_paint('#2c1f16', 2.2, .86))
            for v in (.245, .755):                                                 # hai hàng dây gai xâu thẻ
                if v * cao < h:
                    pts = []
                    for i in range(13):
                        x = lerp(-W - 5, W + 5, i / 12)
                        dx, dy = lay(x, y0 + v * cao)
                        pts.append((x + dx, y0 + v * cao + dy))
                    g.curve(pts, 7, '#4a2016')
                    g.curve(pts, 4.4, '#b3603f')
                    dash(g, pts, 3, 2, 2 * W / n - 2, '#e0a37a', .8, smooth=True)
        if ds > .97:                                                               # tua dây hai đầu dưới
            for x in (-W - 4, W + 4):
                dx, dy = lay(x, top + lim)
                dx2, _ = lay(x, top + lim + 60)
                g.curve([(x + dx, top + lim - 36 + dy), (x + dx * 1.2, top + lim + 4), (x + dx2 * 1.7, top + lim + 26)], 5.4, '#4a2016')
                g.curve([(x + dx, top + lim - 36 + dy), (x + dx * 1.2, top + lim + 4), (x + dx2 * 1.7, top + lim + 26)], 3.2, '#b3603f')
    if cuon > .03:
        lan_ngang(g, lan[0], lan[1], yc, rc, tre, vong=int(2 + 3 * cuon), kind=None)
        for i in range(n):
            x = lerp(-W, W, i / n)
            g.curve([(x, yc - rc), (x + 3, yc), (x, yc + rc)], 1.6, shade(tre, -.5), .7)
        for x in (-130, 130):
            g.curve([(x, yc - rc - 1), (x + 6, yc), (x, yc + rc + 1)], 6.4, '#4a2016')
            g.curve([(x, yc - rc - 1), (x + 6, yc), (x, yc + rc + 1)], 4, '#b3603f')
    if the is not None and roi > 0:                                                # thẻ rơi, chạm đất thì nằm
        k = ease(clamp(roi))
        x = lerp(-W, W, (the + .5) / n)
        yy = lerp(top + cao * 1.5 + ho, -9, k)
        if k > .8:
            contact(g, x, 0, 60, 4, .3)
        with g.at(x + 20 * math.sin(k * 5), yy, rot=lerp(0, 90, k)):
            ob(g, R(-9, -cao / 2, 18, cao, 2), ['#ecd38b', '#b9934a'], 2.4)
            cot_chu(g, quad((-9, -cao / 2), (9, -cao / 2), (9, cao / 2), (-9, cao / 2)), 1, 'thẻ rơi', 2.4, '#2c1f16', .9, .95, 13, .1, .9)


@asset('HC-PRP-049', 'Hòm nghìn vàng niêm dây lụa và đất sét', era='CQ', basis='hòm gỗ sơn then vẽ mây, bịt đồng; niêm bằng dây lụa luồn hai vòng đồng, nút dây ép cục đất sét in dấu (phong nê), lối niêm Chiến Quốc–Tần–Hán, không dùng khóa ống lò xo vì chưa thấy bằng chứng trước thời Hán; treo giải nghìn vàng theo Sử ký; hình dấu là nét trừu tượng', w=216, h=438)
def hom_vang(g, treo=True, mo=0., rong=True, lac=1., cao=238.):
    """Mặc định treo dây lơ lửng, đáy hòm cách sàn `cao` (dây chạy lên khỏi hòm 90 đơn vị), bóng nhạt trên sàn; treo=False: đặt đất, gốc ở sàn, ngồi lên được (cao 104).
    mo: 0..1 mở nắp (từ .5 niêm coi như đã bẻ: dây buông, còn nửa cục sét); rong=True: trong hòm chỉ có lớp lót đỏ, không có vàng; lac: độ đung đưa."""
    c, dong = '#4a2a22', '#c39a4c'
    w, h, d, e = 176., 78., 30., 18.
    contact(g, 0, 0, 104 if not treo else 84, 9 if not treo else 6, .40 if not treo else .18)
    sw = 2.6 * lac * math.sin(g.t * 1.15) if treo else 0.
    g.c.save()
    if treo:
        g.c.translate(0, -cao - h - 118)
        g.c.rotate(sw)
        g.c.translate(0, h + 118)
        day(g, [(14, -h - 118), (14, -h - 92), (14, -h - 66)], 7, '#b58c52')
        ob(g, O(14, -h - 70, 9, 9), ['#d8b566', '#7d6130'], 2.4)
        for x in (-w / 2 + 16, w / 2 + d - 18):
            day(g, [(14, -h - 66), ((14 + x) / 2, -h - 44), (x, -h - e * .5)], 6, '#b58c52')
    x0 = -w / 2
    if mo > .02:                                                                   # nắp bật ra sau
        k = ease(mo)
        hh = 58 * math.sin(k * 1.9)
        dd = lerp(0, 26, k)
        ob(g, L([(x0 + d, -h - e), (x0 + d + w, -h - e), (x0 + d + w + dd * .5, -h - e - hh), (x0 + d + dd * .5, -h - e - hh)]), [shade(c, .10), shade(c, -.2)], 2.6, kind='go', rot=90, a=.3)
        q = quad((x0 + d + dd * .5, -h - e - hh), (x0 + d + w + dd * .5, -h - e - hh), (x0 + d + w, -h - e), (x0 + d, -h - e))
        ob(g, L(manh(q, .06, .14, .94, .92)), ['#a83a2c', '#6d2018'], 2)
    T, U, V = hop(g, x0, 0, w, h, d, e, c, 2.8)
    if mo > .02:
        ob(g, L(manh(U, .05, .12, .95, .92)), ['#8f2f24', '#3b110e'], 2.2)
        g.poly([U(.05, .12), U(.95, .12), U(.95, .42), U(.05, .42)], '#2a0c0b', outline=False, shade_k=0, alpha=.6)
        if not rong:
            for i in range(9):
                u = .12 + i * .095
                ob(g, O(*U(u, .55 + .2 * (i % 2)), 11, 8), ['#ffe39a', '#c08a2c'], 1.8)
    else:
        ob(g, L([(x0 - 5, -h), (x0 + w + 5, -h), (x0 + w + 5, -h + 13), (x0 - 5, -h + 13)]), [shade(c, .22), shade(c, -.05)], 2.6, kind='go', rot=90, a=.3)
        ob(g, L([(x0 - 5, -h), (x0 + w + 5, -h), (x0 + w + d + 3, -h - e - 2), (x0 + d - 3, -h - e - 2)]), [shade(c, .34), shade(c, .10)], 2.6, kind='go', rot=90, a=.3)
    for s in (0, 1):                                                               # mây khảm: xoáy vàng
        u0 = .25 if s == 0 else .75
        q = 1 if s else -1
        cx, cy = T(u0, .62)
        for dx, dy, r in ((0, 0, 11), (-17, 7, 8), (17, 7, 8)):
            g.curve([(cx + dx + r * (1 - i / 14) * math.cos(q * i * .62), cy + dy - r * (1 - i / 14) * math.sin(i * .62)) for i in range(13)], 2.4, dong, .9)
        g.curve([(cx - 30, cy + 17), (cx, cy + 21), (cx + 30, cy + 17)], 2.4, dong, .9)
    for u, v in ((0, 0), (1, 0), (0, 1), (1, 1)):                                  # bịt góc đồng
        x, y = T(u, v)
        sx, sy = (1 if u == 0 else -1), (1 if v == 0 else -1)
        ob(g, L([(x, y), (x + sx * 24, y), (x + sx * 15, y + sy * 9), (x + sx * 9, y + sy * 15), (x, y + sy * 24)]), [shade(dong, .3), shade(dong, -.25)], 2)
    for v in (.16, .9):
        dots(g, [V(.5, v), V(.52, v + .001)], 7, 40, dong)
    x, y = T(.5, .24)                                                              # vòng đồng trên thân, vòng đồng ở nắp, dây lụa luồn qua cả hai
    lua, det_ = '#b8392e', '#96684a'

    def vong_dong(xx, yy, r=7.5):
        ob(g, R(xx - 9, yy - 8, 18, 9, 3), [shade(dong, .32), shade(dong, -.30)], 2)
        g.c.drawPath(O(xx, yy + 4, r, r), g.stroke_paint('#3a2a14', 6))
        g.c.drawPath(O(xx, yy + 4, r, r), g.stroke_paint(shade(dong, .2), 3.4))
    if mo < .5:
        vong_dong(x, -h + 7)
        vong_dong(x, y + 6)
        for dx in (-6, 6):
            g.line([(x + dx, -h + 9), (x - dx * .4, y + 12)], 6, shade(lua, -.6))
            g.line([(x + dx, -h + 9), (x - dx * .4, y + 12)], 3.8, lua)
        lay = 1.6 * math.sin(g.t * 1.9)
        for dx, dy in ((-15, 38), (13, 33)):                                       # hai đầu dây thả
            pts = [(x + dx * .3, y + 22), (x + dx * .9, y + 22 + dy * .5), (x + dx + lay, y + 22 + dy)]
            g.curve(pts, 6, shade(lua, -.6))
            g.curve(pts, 3.8, lua)
        ob(g, S([(x - 19, y + 5), (x - 13, y - 6), (x + 3, y - 9), (x + 17, y - 4), (x + 20, y + 11), (x + 13, y + 25), (x - 3, y + 28), (x - 17, y + 20)]), [shade(det_, .34), shade(det_, -.22)], 2.6, kind='dat', a=.5)
        q = quad((x - 9, y - 1), (x + 10, y - 1), (x + 10, y + 18), (x - 9, y + 18))
        g.poly(manh(q, 0, 0, 1, 1), shade(det_, -.34), outline=False, shade_k=0)
        dau_son(g, q, .08, .08, .92, .92, shade(det_, .6), 1.)
    else:                                                                          # niêm đã bẻ
        vong_dong(x, y + 6)
        for pts in ([(x - 5, y + 14), (x - 15, y + 30), (x - 12, y + 48)], [(x + 4, y + 14), (x + 15, y + 26), (x + 21, y + 44)]):
            g.curve(pts, 6, shade(lua, -.6))
            g.curve(pts, 3.8, lua)
        ob(g, L([(x - 14, y + 13), (x - 8, y + 8), (x + 1, y + 12), (x - 2, y + 18), (x + 4, y + 24), (x - 6, y + 30), (x - 15, y + 24)]), [shade(det_, .34), shade(det_, -.22)], 2.4, kind='dat', a=.5)
    if treo:                                                                       # hai vòng dây ôm hòm
        for u in (.10, .90):
            a, b = T(u, 0), T(u, 1)
            day(g, [U(u, 0), a, b], 6.4, '#b58c52')
        g.curve([(-60, 2), (-62, 16), (-58 + sw, 30)], 3, '#b58c52', .0)
    g.c.restore()


# ================================================================ Chiến Quốc: công đường, cổng thành
@asset('HC-PRP-050', 'Hộp gỗ niêm phong đất sét có dấu', era='CQ', basis='niêm phong bằng dây buộc và cục đất sét in dấu (phong nê) trên thư, hòm thời Chiến Quốc–Tần–Hán; hình dấu là nét trừu tượng', w=236, h=96)
def hop_niem(g, vo=0., mo=0., do_=('dep', 'luoc'), bui=0.):
    """Hộp có hai quai gỗ hai đầu cho hai người cùng giữ; gốc ở sàn giữa hộp. vo: 0 niêm nguyên … 1 niêm vỡ, dây tuột; mo: 0..1 nhấc nắp; do_: đồ trong hộp ('dep', 'luoc') hoặc (); bui: lớp bụi kho."""
    c = '#a87a4a'
    w, h, d, e = 160., 58., 34., 22.
    x0 = -w / 2 - 14
    contact(g, 4, 0, 108, 8, .42)
    for s, x, y in ((-1, x0, -30), (1, x0 + w + d * .5, -40)):                      # quai
        net(g, [(x - 2 * s, y - 13), (x + s * 21, y - 13), (x + s * 24, y), (x + s * 21, y + 13), (x - 2 * s, y + 13)], 9, shade(c, -.12), 4)
    T, U, V = hop(g, x0, 0, w, h, d, e, c, 2.8)
    if mo > .02:
        ob(g, L(manh(U, .05, .08, .95, .94)), ['#5a3c24', '#20130c'], 2.2)
        if 'dep' in do_:
            with g.at(*U(.34, .40), rot=-16, scale=.62):
                _dep_rom(g, 0, 0, 1, True)
        if 'luoc' in do_:
            with g.at(*U(.74, .40), rot=62, scale=.70):
                _luoc_go(g, 0, 0)
        g.poly(manh(U, .05, .70, .95, .94), '#20130c', outline=False, shade_k=0, alpha=.6)
    k = ease(clamp(mo))
    # nắp: nhấc lên và ngả về sau bên trái
    with g.at(-26 * k, -54 * k, rot=-13 * k):
        N = 12.
        ob(g, L([(x0 - 5, -h - N), (x0 + w + 4, -h - N), (x0 + w + 4, -h), (x0 - 5, -h)]), [shade(c, .30), shade(c, -.02)], 2.8, kind='go', rot=90, a=.45)
        ob(g, L([(x0 + w + 4, -h - N), (x0 + w + d + 5, -h - e - N), (x0 + w + d + 5, -h - e), (x0 + w + 4, -h)]), [shade(c, -.1), shade(c, -.34)], 2.6)
        top = L([(x0 - 5, -h - N), (x0 + w + 4, -h - N), (x0 + w + d + 5, -h - e - N), (x0 + d - 4, -h - e - N)])
        ob(g, top, [shade(c, .40), shade(c, .16)], 2.8, kind='go', rot=90, a=.45)
        if bui:
            with g.clip(top):
                soft(g, O(x0 + w * .55, -h - N - 12, 70, 10), '#e9e0cc', .5 * bui, 6)
        if vo < .5:
            tp = lambda u, v: quad((x0 + d - 4, -h - e - N), (x0 + w + d + 5, -h - e - N), (x0 + w + 4, -h - N), (x0 - 5, -h - N))(u, v)
            for u in (.44, .56):
                g.line([tp(u, 0), tp(u, 1)], 7, '#4a2f18')
                g.line([tp(u, 0), tp(u, 1)], 4.4, '#cbb07a')
    if vo < .5:
        for u in (.44, .56):
            a = (lerp(x0 - 5, x0 + w + 4, u), -h - 12)
            g.line([a, (a[0], -1)], 7, '#4a2f18')
            g.line([a, (a[0], -1)], 4.4, '#cbb07a')
        for v in (.45,):
            g.line([(x0, -h * v), (x0 + w, -h * v), V(1, 1 - v)], 7, '#4a2f18')
            g.line([(x0, -h * v), (x0 + w, -h * v), V(1, 1 - v)], 4.4, '#cbb07a')
        x, y = x0 + w * .5, -h * .45
        det_ = '#8c5a40'
        ob(g, R(x - 25, y - 20, 50, 40, 4), [shade(c, .05), shade(c, -.3)], 2.4, kind='go', a=.4)
        ob(g, S([(x - 20, y - 15), (x, y - 17), (x + 20, y - 14), (x + 21, y + 13), (x, y + 16), (x - 21, y + 14)]), [shade(det_, .28), shade(det_, -.22)], 2.4, kind='dat', a=.5)
        q = quad((x - 13, y - 11), (x + 13, y - 11), (x + 13, y + 11), (x - 13, y + 11))
        g.poly(manh(q, 0, 0, 1, 1), shade(det_, -.30), outline=False, shade_k=0)
        dau_son(g, q, .10, .10, .90, .90, shade(det_, .55), 1.)
        g.curve([(x + 24, y + 6), (x + 34, y + 18), (x + 31, y + 34)], 5.4, '#4a2f18')
        g.curve([(x + 24, y + 6), (x + 34, y + 18), (x + 31, y + 34)], 3.2, '#cbb07a')
    else:                                                                          # niêm vỡ: mảnh sét và dây tuột trên sàn
        for i, (x, y, s) in enumerate(((-26, 14, 1.), (6, 19, .8), (-52, 18, .7), (32, 13, .6))):
            r = rnd(f'mảnh sét{i}')
            ob(g, L([(x + 12 * s * math.cos(a) * r.uniform(.7, 1.1), y + 7 * s * math.sin(a)) for a in (.3, 1.5, 2.7, 3.9, 5.3)]), ['#b07a5a', '#74442f'], 2, kind='dat', a=.4)
        day(g, [(-92, 12), (-60, 25), (-10, 27), (44, 22), (92, 10), (110, 16)], 4.6, '#cbb07a')


def _dep_rom(g, x, y, s=1., mon=False, c='#c9a55c'):
    """Một chiếc dép rơm nhìn từ trên hơi chếch, mũi về +x; dài 72 đơn vị trước khi co giãn. mon: mòn vẹt một bên gót."""
    with g.at(x, y, scale=s):
        de = [(-36, -5), (-30, -14), (-6, -15), (20, -17), (36, -7), (36, 6), (20, 15), (-6, 13), (-28, 13), (-36, 6)]
        if mon:
            de = [(-31, -3), (-29, -13), (-6, -15), (20, -17), (36, -7), (36, 6), (20, 15), (-4, 13), (-18, 9), (-27, 5)]
        ob(g, S([(a, b + 6) for a, b in de]), [shade(c, -.35), shade(c, -.55)], 2.4)
        p = S(de)
        ob(g, p, [shade(c, .20), shade(c, -.16)], 2.4)
        with g.clip(p):
            for i in range(13):
                xx = -34 + i * 6
                g.curve([(xx, -18), (xx + 3, 0), (xx, 18)], 2., shade(c, -.42), .75)
            for yy in (-6, 4):
                g.curve([(-36, yy), (0, yy - 2), (36, yy)], 1.6, shade(c, .4), .6)
        if mon:
            for q in range(5):
                g.line([(-25 + q * 3, 6 + q * 1.2), (-31 + q * 3, 13 + q)], 1.9, shade(c, -.2))
        for pts in ([(22, -12), (10, -24), (-6, -12)], [(22, 10), (8, -10), (-8, 10)], [(24, -2), (12, -20), (4, -21)]):
            net(g, pts, 4.4, shade(c, .12), 2.6)


def _luoc_go(g, x, y, c='#8a5a34'):
    """Lược gỗ lưng cong, thiếu hai răng; rộng 58, cao 52."""
    with g.at(x, y):
        rang = skia.Path()
        for i in range(12):
            if i in (4, 7):
                continue
            xx = -25 + i * 4.5
            rang.addRect(skia.Rect.MakeXYWH(xx - 1.3, -8, 2.7, 32))
        g.c.drawPath(rang, g.stroke_paint(shade(c, -.68), 2.4))
        g.c.drawPath(rang, g.paint(shade(c, .18)))
        for i in (4, 7):
            xx = -25 + i * 4.5
            g.line([(xx, -6), (xx, -1)], 3, shade(c, .4))
        p = skia.Path()
        p.moveTo(-29, 0)
        p.cubicTo(-30, -20, -14, -28, 0, -28)
        p.cubicTo(14, -28, 30, -20, 29, 0)
        p.close()
        ob(g, p, [shade(c, .30), shade(c, -.20)], 2.6, kind='go', a=.4)
        g.curve([(-22, -7), (0, -19), (22, -7)], 2, '#d9b45e', .85)
        for q in (-9, 0, 9):
            g.ellipse(q, -11, 1.7, 1.7, '#d9b45e', outline=False, shade_k=0)


@asset('HC-PRP-051', 'Dép rơm, thẻ tên và lược gỗ', era='CQ', basis='dép rơm bện, thẻ gỗ ghi tên và lược gỗ lưng cong trong mộ thường dân thời Chiến Quốc–Tần; phóng 1,4 lần', w=246, h=52)
def dep_the_luoc(g, chi='ca', mon=True, khan=True, nam_dat=False):
    """chi: 'ca' bày trên tấm vải gai; 'dep', 'the', 'luoc' từng món để cầm (gốc ở giữa món). mon: dép vẹt một bên gót; nam_dat: thêm nắm đất gói lá."""
    def the(x, y, rot=0., s=1.):
        with g.at(x, y, rot=rot, scale=s):
            c = '#cda66a'
            ob(g, L([(-11, -34), (-7, -39), (7, -39), (11, -34), (11, 34), (-11, 34)]), [shade(c, .22), shade(c, -.14)], 2.5, kind='go', a=.5)
            g.ellipse(0, -31, 2.8, 2.8, '#3a2618', outline=False, shade_k=0)
            g.curve([(0, -31), (9, -46), (20, -40), (24, -52)], 4.4, '#4a2016')
            g.curve([(0, -31), (9, -46), (20, -40), (24, -52)], 2.4, '#b3603f')
            cot_chu(g, quad((-10, -26), (10, -26), (10, 32), (-10, 32)), 1, 'thẻ tên', 2.6, '#2c1f16', .92, .8, 7, .05, .95)
    if chi == 'dep':
        _dep_rom(g, 0, 0, 1., mon)
        return
    if chi == 'the':
        the(0, 0)
        return
    if chi == 'luoc':
        _luoc_go(g, 0, 0)
        return
    contact(g, 0, 2, 126, 7, .30)
    if khan:
        v = L([(-122, 8), (-96, -18), (104, -20), (124, 6), (92, 14), (-60, 16)])
        ob(g, v, ['#a89f86', '#7d745e'], 2.4, kind='min', a=.4)
        g.line([(-104, 4), (-84, -13), (96, -15)], 1.8, '#5c5442', .5)
    _dep_rom(g, -62, -26, 1., mon)
    _dep_rom(g, -50, -4, 1., False)
    the(26, -20, 74, .92)
    with g.at(82, -22, rot=-14):
        _luoc_go(g, 0, 0)
    if nam_dat:
        g.poly([(96, 4), (110, -8), (132, -6), (138, 6), (118, 13)], '#5f7a3c', smooth=True)
        ob(g, S([(100, 0), (108, -14), (122, -15), (131, 0), (116, 5)]), ['#7d5a3c', '#4a3222'], 2.2, kind='dat', a=.5)


@asset('HC-PRP-052', 'Bó phù gỗ khớp đôi và then cổng lớn', era='CQ', basis='thẻ phù bằng gỗ xẻ đôi có khấc để khớp, qua cửa quan thời Chiến Quốc–Tần; then ngang cổng thành gỗ bọc sắt', w=420, h=342)
def phu_then(g, chi='ca', nang=0., khop=1., roi=None):
    """chi: 'ca' then cổng trên hai tay đỡ, bó phù treo dưới; 'phu' một đôi phù (gốc giữa đôi, để cầm hoặc quay cận); 'bo' bó phù buộc dây (gốc ở nút treo).
    nang: 0..1 then nhấc nửa gang; roi: giây then rơi xuống nảy nhẹ; khop: 1 hai mảnh khít, 0 tách rời."""
    c = '#c29a5e'

    def nua(s, x, y, rot=0.):
        """s=+1 mảnh trái (khấc lồi bên phải), −1 mảnh phải (khấc lõm); cao 96."""
        with g.at(x, y, rot=rot):
            kh = [(0, -48), (0, -30), (9, -24), (9, -10), (0, -4), (0, 12), (9, 18), (9, 32), (0, 38), (0, 48)]
            pts = [(-24, 48), (-24, -42), (-18, -48), *kh] if s > 0 else [*kh, (24, 48), (24, -42), (18, -48)]
            ob(g, L(pts), [shade(c, .24 if s > 0 else .10), shade(c, -.14 if s > 0 else -.24)], 2.8, kind='go', a=.5)
            xx = -13 if s > 0 else 17
            for i in range(6):
                yy = -34 + i * 13
                r = rnd(f'phù{i}').random()
                g.line([(xx - 5, yy), (xx + 5, yy + (5 if r < .4 else 0))], 2.4, '#2c1f16', .9)
                if r > .6:
                    g.line([(xx, yy - 3), (xx, yy + 6)], 2.4, '#2c1f16', .9)

    def doi(x, y, rot=0., k=1.):
        with g.at(x, y, rot=rot):
            e = 1 - ease(clamp(k))
            nua(1, -17 * e, 0, -5 * e)
            nua(-1, 17 * e, -4 * e, 6 * e)
            if e < .05:
                g.line([(-22, -2), (22, -2)], 7, '#4a2016')
                g.line([(-22, -2), (22, -2)], 4.4, '#b3603f')
                g.line([(-22, 6), (22, 6)], 7, '#4a2016')
                g.line([(-22, 6), (22, 6)], 4.4, '#b3603f')

    def bo(x, y):
        sw = 3 * math.sin(g.t * 1.3)
        with g.at(x, y, rot=sw):
            for i, (dx, rot) in enumerate(((-30, 13), (31, -14), (-13, 5), (15, -6), (0, 0))):
                day(g, [(0, 0), (dx * .4, 16), (dx * .8, 34)], 3.4, '#b3603f', xoan=False)
                with g.at(dx, 58 + abs(dx) * .1, rot=rot, scale=.66):
                    doi(0, 0, 0, 1.)
            nut(g, 0, 4, 1., '#b3603f', tua=False)
    if chi == 'phu':
        doi(0, 0, 0, khop)
        return
    if chi == 'bo':
        bo(0, 0)
        return
    go_ = '#6f4c30'
    contact(g, 0, 2, 200, 8, .36)
    y0 = -232.
    if roi is not None and g.t > roi:
        t = g.t - roi
        hh = 34 * abs(math.cos(t * 7)) * math.exp(-3.4 * t) if t < 1.4 else 0.
    else:
        hh = 34 * ease(nang)
    for x in (-132, 132):                                                          # hai trụ cổng có tay đỡ
        ob(g, R(x - 27, -334, 54, 336, 3), [shade(go_, .06), shade(go_, -.34)], 2.8, kind='go', a=.42)
        for yy in (-312, -60):
            ob(g, R(x - 30, yy, 60, 17, 2), ['#6a6a6e', '#36363a'], 2.2)
            dots(g, [(x - 21, yy + 8.5), (x + 24, yy + 8.5)], 5.4, 21, '#b9b7b0')
        net(g, [(x - 20, y0 + 4), (x - 20, y0 + 40), (x + 20, y0 + 40), (x + 20, y0 + 4)], 13, '#5a5b60', 4.4, smooth=False)
    if nang > .02 or roi is not None:
        for x in (-132, 132):
            soft(g, R(x - 24, y0 - 2, 48, 32), '#120c0a', .4, 3)
    then = R(-206, y0 - 22 - hh, 412, 52, 5)
    ob(g, then, [shade(go_, .42), shade(go_, -.10)], 3, kind='go', rot=90, a=.55)
    for x in (-206, -78, 60, 188):
        ob(g, R(x, y0 - 25 - hh, 18, 58, 2), ['#75767b', '#3a3b40'], 2.2)
        dots(g, [(x + 9, y0 - 14 - hh), (x + 9, y0 + 26 - hh)], 5, 17, '#c9c6bd')
    for x in (-132, 132):                                                          # vấu ngoài của tay đỡ, che trước then
        ob(g, L([(x - 27, y0 + 44), (x - 27, y0 + 4), (x - 14, y0 + 4), (x - 14, y0 + 32), (x + 14, y0 + 32), (x + 14, y0 + 4), (x + 27, y0 + 4), (x + 27, y0 + 44)]), ['#83858b', '#3f4046'], 2.6)
    day(g, [(-8, y0 - 24 - hh), (-6, y0 + 10 - hh), (0, y0 + 44 - hh)], 4.4, '#b3603f')
    bo(0, y0 + 44 - hh)


@asset('HC-PRP-053', 'Đai lưng xếp thành hình thành lũy', era='CQ', basis='Mặc tử, thiên Công Thâu: Mặc tử cởi đai làm thành, lấy thẻ gỗ làm khí cụ (khoảng thế kỷ 5 TCN)', w=522, h=74)
def dai_thanh(g, buoc=4, lui=0., cong=True):
    """Đai vải dài uốn vòng thành khép kín trên sàn, gốc giữa vòng; mẩu gỗ của bên công tiến từ bên phải. buoc 0..9: số lượt đã tiến (mẩu nhích gần tường rồi dừng); lui: 0..1 cả bọn lui ra xa; cong: mẩu gỗ giữ cổng."""
    c = '#4f6f73'
    song_dai = [(-196, 6), (-206, -14), (-176, -30), (-150, -30), (-146, -40), (-104, -44), (-100, -35), (-52, -38), (-48, -47), (4, -49), (10, -39), (58, -38), (62, -46), (102, -42), (112, -30), (124, -12), (112, 8), (70, 16), (62, 24), (18, 27), (12, 18), (-40, 20), (-46, 28), (-96, 26), (-102, 17), (-150, 16)]
    contact(g, -40, 4, 178, 30, .22)
    H = 24.
    pts = [*song_dai, song_dai[0]]

    def doan(i0, i1):
        """Dải đai đứng trên cạnh: mặt đai cao H, mép trên sáng."""
        for i in range(i0, i1):
            a, b = pts[i], pts[i + 1]
            q = [(a[0], a[1]), (b[0], b[1]), (b[0], b[1] - H), (a[0], a[1] - H)]
            k = .16 if b[0] > a[0] else -.06
            ob(g, L(q), [shade(c, k), shade(c, k - .24)], 2.2, kind='min', a=.35)
            g.line([(a[0], a[1] - H * .5), (b[0], b[1] - H * .5)], 3.2, '#d8c08a', .85)
            g.line([(a[0], a[1] - H), (b[0], b[1] - H)], 3.4, shade(c, .5))
    fill(g, L(song_dai), [('#0f1416', .20), ('#0f1416', .05)], (0, -48), (0, 28))
    doan(1, 15)
    # trong thành: vài mẩu gỗ là nhà và người giữ
    for x, y, s in ((-128, -6, 1.), (-66, -14, 1.15), (-10, -8, 1.), (48, -14, .9)):
        go_ = '#c9a468'
        g.ellipse(x + 3, y + 1, 13 * s, 4, '#0f1416', outline=False, shade_k=0, alpha=.25)
        ob(g, L([(x - 9 * s, y), (x + 9 * s, y), (x + 9 * s, y - 18 * s), (x, y - 27 * s), (x - 9 * s, y - 18 * s)]), [shade(go_, .24), shade(go_, -.2)], 2.2, kind='go', a=.4)
    doan(15, 26)
    doan(0, 1)
    # đầu đai: khóa móc đồng và đuôi đai vắt ra sàn
    vai(g, L([(-196, 6), (-196, -18), (-240, -10), (-262, 0), (-250, 12), (-224, 8)]), c, 2.2)
    g.curve([(-198, -7), (-230, 0), (-252, 5)], 3, '#d8c08a', .85)
    net(g, [(-188, -12), (-172, -14), (-160, -8), (-166, 0)], 5.4, '#c39a4c', 3)
    if cong:
        ob(g, R(101, -22, 13, 26, 2), ['#e0bd80', '#94713f'], 2.2, kind='go', a=.4)
    # chín mẩu gỗ của bên công: đã đi buoc lượt thì buoc mẩu dồn tới, còn lại xếp hàng
    b = clamp(buoc, 0, 9)
    for i in range(9):
        hx, hy = 206 + (i % 3) * 23, -22 + (i // 3) * 21
        u = clamp(b - i) * (1 - ease(lui))
        x, y = lerp(hx, 146 + (i % 3) * 9, ease(u)), lerp(hy, (-20, -2, 14)[i // 3], ease(u))
        nghieng = 0.
        if b - i > 1 and lui < .5 and i % 3 == 0:
            nghieng = 64.
        with g.at(x, y, rot=nghieng):
            g.ellipse(2, 1, 9, 3, '#0f1416', outline=False, shade_k=0, alpha=.28)
            ob(g, L([(-6, 0), (6, 0), (6, -22), (0, -29), (-6, -22)]), ['#b4683f', '#6f3620'], 2.2, kind='go', a=.4)


# ================================================================ Trung cổ: thành đá nhà Hồ
@asset('HC-PRP-054', 'Khối đá vôi hai mươi tấn, con lăn gỗ và bi đá', era='MED', basis='đá vôi xanh xây thành nhà Hồ, Vĩnh Lộc, Thanh Hóa, 1397; bi đá và giả thuyết kéo bằng con lăn, bi đá theo hiện vật ở khu di sản', w=860, h=372)
def khoi_da(g, di=0., keo=True, bi=True, lan=True, vet=False):
    """Khối dài khoảng 3 m, cao hơn 1,5 m, gốc ở sàn giữa khối. di: quãng khối đã dịch (px): con lăn và bi quay khớp, đi chậm bằng nửa khối; keo: dây chão kéo sang phải căng;
    lan=False: khối nằm hẳn xuống đất; vet: vệt đục mới ở mặt khối."""
    da = '#9aa29e'
    w, h, d, e = 540., 268., 84., 46.
    r = 23.
    by = -2 * r - 16 if lan else 0.                                                # đáy khối
    contact(g, 10, 2, 350, 14, .46)
    if lan:
        for y0, y1, x0, x1, k in ((-9, 3, -392, 404, 0.), (-24, -14, -340, 440, -.2)):      # ván lót đường
            ob(g, L([(x0, y0), (x1, y0), (x1 - 8, y1), (x0 + 6, y1)]), [shade('#8a6a44', .16 + k), shade('#8a6a44', -.22 + k)], 2.4, kind='go', rot=90, a=.5)
        for x in (-250, -80, 96, 268):
            g.line([(x, -9), (x + 3, 3)], 2.4, '#2f2117')
        step = 118.
        off = (di * .5) % step
        for i in range(5):                                                         # con lăn: thấy mặt cắt, vân vòng xoay theo
            x = -254 + i * step + off - step * .5
            if abs(x) > 300:
                continue
            g.line([(x + 16, -9 - r - 9), (x, -9 - r)], 2 * r + 2, '#2b1d13', cap='butt')
            ob(g, O(x + 14, -9 - r - 8, r, r), ['#8a6238', '#5b3d22'], 2.4)
            ob(g, O(x, -9 - r, r, r), ['#d2a873', '#94683c'], 2.8, kind='go', a=.3)
            for k in (.72, .44, .18):
                g.c.drawPath(O(x, -9 - r, r * k, r * k), g.stroke_paint('#6d4a29', 1.8))
            a = (di * .5) / r + i
            g.line([(x, -9 - r), (x + r * .92 * math.cos(a), -9 - r + r * .92 * math.sin(a))], 2.6, '#5b3a1e')
        ob(g, L([(-w / 2 - 12, by), (w / 2 + 14, by), (w / 2 + 8, by + 16), (-w / 2 - 6, by + 16)]), ['#a07a4c', '#63452a'], 2.6, kind='go', rot=90, a=.5)
        ob(g, L([(w / 2 + 14, by), (w / 2 + 14 + d * .9, by - e * .9), (w / 2 + 8 + d * .9, by - e * .9 + 16), (w / 2 + 8, by + 16)]), ['#6d4c2f', '#4a321e'], 2.4)
    xx = -w / 2
    y = by
    # khối đá mép không thẳng tuyệt đối
    F = [(xx + 3, y - h), (xx + w * .32, y - h - 3), (xx + w * .7, y - h + 2), (xx + w, y - h), (xx + w + 2, y - h * .5), (xx + w - 1, y), (xx + w * .5, y - 2), (xx, y), (xx - 3, y - h * .45)]
    ob(g, L([F[3], (xx + w + d, y - h - e), (xx + w + d + 2, y - e - 4), F[5]]), [shade(da, -.16), shade(da, -.42)], 3.4, kind='dat', a=.55, scale=.9)
    ob(g, L([F[0], F[1], F[2], F[3], (xx + w + d, y - h - e), (xx + w * .5 + d, y - h - e - 3), (xx + d, y - h - e)]), [shade(da, .46), shade(da, .24)], 3.4, kind='dat', a=.45, scale=.9)
    p = L(F)
    ob(g, p, [shade(da, .22), shade(da, -.16)], 3.6, kind='dat', a=.6, scale=.9)
    rr = rnd('vết đục đá')
    with g.clip(p):
        soft(g, O(xx + w * .3, y - h * .7, 150, 60), '#ffffff', .16, 26)
        soft(g, O(xx + w * .7, y - 10, 240, 44), '#1c2220', .30, 22)
        ph = skia.Path()
        for _ in range(90 if g.detail > .4 else 30):                               # vết choòng xiên
            a, b = xx + rr.uniform(8, w - 8), y - rr.uniform(8, h - 8)
            ph.moveTo(a, b)
            ph.lineTo(a + 13, b + 7)
        g.c.drawPath(ph, g.stroke_paint(shade(da, -.42), 2.2, .55))
        for pts in ([(xx + 60, y - h), (xx + 84, y - h * .72), (xx + 70, y - h * .5), (xx + 92, y - h * .3)], [(xx + w - 110, y), (xx + w - 132, y - 60), (xx + w - 118, y - 96)]):
            g.curve(pts, 3, shade(da, -.55), .8)
            g.curve([(q + 2.4, t + 1) for q, t in pts], 1.6, shade(da, .5), .6)
        if vet:
            for i in range(7):
                q = xx + w * .55 + i * 15
                g.line([(q, y - h * .56), (q + 9, y - h * .40)], 5, shade(da, .6))
    for u in (.30, .74):                                                           # mấu đá để bẩy
        q = xx + w * u
        ob(g, L([(q - 17, y - 26), (q + 17, y - 26), (q + 21, y - 4), (q - 21, y - 4)]), [shade(da, .3), shade(da, -.28)], 2.6, kind='dat', a=.4)
    if keo:                                                                        # chão ôm khối rồi kéo sang phải
        cc = '#b8955c'
        for q in (0, 13):
            day(g, [(xx - 5, y - h * .40 + q), (xx + w * .5, y - h * .37 + q), (xx + w + 1, y - h * .40 + q)], 8.4, cc)
        day(g, [(xx + w, y - h * .40 + 6), (xx + w + d, y - h * .40 - e + 8)], 8.4, cc)
        rung = 1.6 * math.sin(g.t * 9) if di else 0.
        day(g, [(xx + w - 2, y - h * .40 + 6), (xx + w + 60, y - h * .37 + rung), (xx + w + 168, y - h * .31)], 9.4, cc)
        day(g, [(xx + w + d - 2, y - h * .40 - e + 8), (xx + w + 128, y - h * .44 - e * .4 + rung), (xx + w + 172, y - h * .37)], 8.4, cc)
        net(g, [(xx + w + 166, y - h * .31 + 5), (xx + w + 180, y - h * .35), (xx + w + 174, y - h * .40)], 9, cc)
    if bi:                                                                         # bi đá: vài viên trước khối, một viên to hơn
        for i, (q, s) in enumerate(((-318, 21), (-278, 15), (322, 24), (366, 17), (398, 13))):
            x = q + (di * .5 if q > 0 else 0)
            contact(g, x, 5, s * 1.1, 3.6, .4)
            pp = O(x, 5 - s, s, s)
            fill(g, pp, [shade(da, .5), shade(da, .05), shade(da, -.42)], (x - s * .7, 5 - 1.8 * s), (x + s * .7, 5))
            tex(g, pp, 'dat', .5, .5, 'Overlay')
            g.c.drawPath(pp, g.stroke_paint(shade(da, -.7), 2.6))
            a = (di * .5 / s if q > 0 else 0) + i
            g.ellipse(x + s * .45 * math.cos(a), 5 - s + s * .45 * math.sin(a), s * .16, s * .12, shade(da, -.4), outline=False, shade_k=0)


@asset('HC-PRP-055', 'Hũ cốt bằng sành phủ vải điều', era='MED', basis='hũ sành tròn miệng loe, nắp đất nung, da nâu lốm đốm, kiểu vại hũ gia dụng Đại Việt cuối thời Trần; việc dời mộ khỏi chân công trường năm 1397 là hư cấu; phủ vải điều đỏ, không lộ thứ bên trong', w=136, h=128)
def hu_cot(g, phu=.5, day_=True, bui=0.):
    """Gốc ở đáy giữa hũ; hai tay đỡ hai bên bụng hũ, cách gốc ±54, y=-34. phu: 0 vải gấp vắt trên nắp … .5 trùm nắp, buộc ở cổ hũ (thấy bụng sành) … 1 trùm gần tới đáy; day_: dây vàng buộc vải ở cổ hũ; bui: 0..1 bụi đất."""
    c = '#80543a'
    contact(g, 0, 0, 58, 7, .44)
    than = S([(-33, 0), (-45, -14), (-57, -36), (-58, -56), (-46, -75), (-31, -85), (-29, -92), (29, -92), (31, -85), (46, -75), (58, -56), (57, -36), (45, -14), (33, 0), (0, 3)])
    cyl(g, than, c, 3, hi=.36, lo=-.5, kind='dat', a=.4)
    r = rnd('da sành hũ cốt')
    with g.clip(than):
        for y, k in ((-66, 8), (-60, 9), (-22, 7)):                                # vạch vuốt trên bàn xoay
            g.curve([(-62, y), (0, y + k), (62, y)], 2.2, shade(c, -.5), .75)
        g.curve([(-60 + i * 7.5, -49 + (5 if i % 2 else -3) + 5 * math.sin(i / 16 * math.pi)) for i in range(17)], 2.4, shade(c, .42), .6)      # khắc vạch sóng
        for _ in range(26):
            g.ellipse(r.uniform(-54, 54), r.uniform(-84, -4), r.uniform(1, 2.6), r.uniform(.8, 2), shade(c, r.choice((-.5, -.4, .4))), outline=False, shade_k=0, alpha=.6)
        g.poly([(-44, -64), (-36, -68), (-38, -30), (-45, -34)], '#ffe8c4', outline=False, smooth=True, shade_k=0, alpha=.32)
    nap = S([(-39, -91), (-37, -99), (-20, -107), (-9, -109), (-8, -117), (0, -120), (8, -117), (9, -109), (20, -107), (37, -99), (39, -91), (0, -86)])
    cyl(g, nap, shade(c, .08), 2.8, hi=.36, lo=-.5, kind='dat', a=.35)
    g.curve([(-37, -94), (0, -89), (37, -94)], 2.2, shade(c, -.55))
    k = clamp(phu)
    do = '#b5302a'
    sw = .9 * math.sin(g.t * 1.1)
    if k < .15:                                                                    # vải gấp vắt ngang nắp
        ob(g, S([(-31, -106), (-14, -119), (0, -125), (15, -119), (32, -105), (35, -88), (22, -84), (17, -101), (0, -107), (-17, -102), (-23, -85), (-35, -89)]), [shade(do, .24), shade(do, -.3)], 2.7, kind='min', a=.22)
        g.curve([(-29, -96), (-13, -111), (0, -116), (14, -111), (29, -95)], 2.2, '#e2b052', .8)
    else:
        y1 = lerp(-78, -8, (k - .15) / .85)                                        # mép vải dưới
        b = lambda y: 61. if y > -58 else lerp(42., 61., clamp((y + 90) / 32))      # vải ôm theo bụng hũ
        x1 = b(y1) + 4
        mep = []
        for i in range(9):
            u = 1 - i / 4.
            mep.append((x1 * u + sw * (1 if i % 2 else .4), y1 + (6 if i % 2 else -5) + 7 * (1 - u * u)))
        ben = [(b(lerp(-84, y1, q)) + 2, lerp(-84, y1, q)) for q in (.34, .7)] if y1 > -56 else []
        p = S([(-37, -86), (-43, -97), (-26, -112), (-11, -122), (0, -126), (12, -122), (27, -112), (43, -97), (37, -86)] + ben + mep + [(-x, y) for x, y in reversed(ben)])
        ob(g, p, [shade(do, .26), do, shade(do, -.34)], 3, (0, -124), (0, y1), kind='min', a=.24)
        with g.clip(p):
            for x0, xa, xb in ((-9, -24, -44), (-3, -9, -17), (4, 9, 15), (10, 25, 45)):
                nep(g, [(x0, -118), (xa, -92), (xb, y1 + 4)], 3, do)
            g.curve([(q, t - 8) for q, t in mep], 2.4, '#e2b052', .85)
        if day_:
            g.curve([(-38, -88), (0, -80), (38, -88)], 7, '#3f1512')
            g.curve([(-38, -88), (0, -80), (38, -88)], 4, '#e2b052')
            nut(g, 9, -81, .95, '#e2b052')
    if bui:
        soft(g, O(0, -112, 30, 9), '#e9e0cc', .5 * bui, 6)
        soft(g, O(0, -6, 48, 8), '#8a6a48', .5 * bui, 5)


# ================================================================ Trung cổ: Thăng Long 1258
def _long_ban(g, x, y, r, h, rot=0., truoc=1.):
    """Lồng bàn tre đan thưa hình chỏm, miệng ở y."""
    c = '#c9a75e'
    with g.at(x, y, rot=rot):
        p = skia.Path()
        p.moveTo(-r, 0)
        p.cubicTo(-r * .96, -h * .86, -r * .46, -h, 0, -h)
        p.cubicTo(r * .46, -h, r * .96, -h * .86, r, 0)
        p.arcTo(skia.Rect.MakeLTRB(-r, -r * .2, r, r * .2), 0, 180, False)
        p.close()
        fill(g, p, [(shade(c, .1), .46 * truoc), (shade(c, -.3), .56 * truoc)], (0, -h), (0, r * .2))
        with g.clip(p):
            ph = skia.Path()
            for i in range(-8, 9):                                                 # nan dọc và nan vòng
                u = i / 8.
                ph.moveTo(u * r * .16, -h)
                ph.quadTo(u * r * 1.16, -h * .84, u * r, r * .2 * math.sqrt(max(0, 1 - u * u)))
            for v in (.22, .42, .62, .80, .93):
                yy = -h * v
                rr = r * math.sqrt(max(0., 1 - v ** 2.4))
                ph.addArc(skia.Rect.MakeLTRB(-rr, yy - rr * .18, rr, yy + rr * .18), 0, 180)
            g.c.drawPath(ph, g.stroke_paint(shade(c, -.55), 4))
            g.c.drawPath(ph, g.stroke_paint(shade(c, .22), 2.2))
        g.c.drawPath(p, g.stroke_paint(shade(c, -.7), 2.6))
        q = skia.Path()
        q.addArc(skia.Rect.MakeLTRB(-r, -r * .2, r, r * .2), 0, 180)
        g.c.drawPath(q, g.stroke_paint(shade(c, -.7), 9))
        g.c.drawPath(q, g.stroke_paint(c, 5.6))
        net(g, [(-10, -h + 2), (0, -h - 15), (10, -h + 2)], 5, c)


@asset('HC-PRP-056', 'Mâm gỗ năm bát, lồng bàn tre, ống đũa', era='MED', basis='mâm gỗ chân thấp, bát gốm men ngọc và men nâu thời Lý–Trần, lồng bàn tre đan; Thăng Long 1258', w=348, h=156)
def mam_go(g, long_='dung', com=(1., .8, 1., .6, 1.), up=(), dua=5, hoi=True, bui=0.):
    """Gốc ở sàn giữa mâm. long_: 'dung' lồng bàn dựng nghiêng cạnh mâm, 'day' đậy kín, 'nhac' nhấc lửng, None không có; com: mức đầy từng bát 0..1 (thứ tự: sau trái, sau phải, trước trái, trước giữa, trước phải là bát thứ năm);
    up: chỉ số bát úp; dua: số đôi đũa trong ống; hoi: hơi nóng; bui: bụi phủ khi nhà bỏ trống."""
    go_ = '#8a4a30'
    contact(g, 0, 0, 122, 8, .40)
    for x in (-74, 0, 74):
        ob(g, L([(x - 13, -34), (x + 13, -34), (x + 9, 0), (x - 9, 0)]), [shade(go_, -.05), shade(go_, -.4)], 2.4, kind='go', a=.4)
    cyl(g, L([(-114, -50), (114, -50), (112, -34), (-112, -34)]), go_, 0, kind='go', rot=90)
    pp = skia.Path()
    pp.addArc(skia.Rect.MakeLTRB(-116, -73, 116, -27), 0, 180)
    pp.close()
    ob(g, pp, [shade(go_, -.05), shade(go_, -.4)], 2.6, kind='go', rot=90)
    ob(g, O(0, -54, 118, 24), [shade(go_, .30), shade(go_, .02)], 2.8, kind='go', rot=90, a=.5)
    g.c.drawPath(O(0, -54, 104, 19), g.stroke_paint(shade(go_, -.45), 2.4))
    g.c.drawPath(O(0, -53, 104, 19), g.stroke_paint(shade(go_, .45), 1.4, .7))
    men = ('#9fb79a', '#a88a5c', '#a88a5c', '#9fb79a', '#c9c2a6')
    cho = ((-34, -58), (38, -58), (-66, -41), (-6, -35), (60, -42))
    for i, ((x, y), c) in enumerate(zip(cho, men)):
        r, h = 26., 24.
        g.ellipse(x + 3, y + 1, r * .8, 5, '#1a0d08', outline=False, shade_k=0, alpha=.35)
        if i in up:
            p = skia.Path()
            p.moveTo(-r, 0)
            p.cubicTo(-r, -h * .8, -r * .6, -h, -r * .36, -h)
            p.lineTo(r * .36, -h)
            p.cubicTo(r * .6, -h, r, -h * .8, r, 0)
            p.arcTo(skia.Rect.MakeLTRB(-r, -5, r, 5), 0, 180, False)
            p.close()
            with g.at(x, y):
                cyl(g, p, c, 2.4, hi=.34, lo=-.4)
                ob(g, O(0, -h, r * .38, 3.4), [shade(c, .2), shade(c, -.2)], 2)
        else:
            f = clamp(com[i] if i < len(com) else 1.)

            def dem(q, f=f):
                if f > .12:
                    yy = lerp(6, 0, f)
                    pq = S([(-21, yy + 1), (-15, yy - 7 * f), (-4, yy - 13 * f), (8, yy - 12 * f), (18, yy - 5 * f), (21, yy + 2), (0, yy + 7)])
                    ob(q, pq, ['#fffaf0', '#dcd2bd'], 1.4, ink='#8d8068')
                    dots(q, [(-13, yy - 3 * f), (-4, yy - 7 * f), (6, yy - 5 * f), (13, yy - 1)], 2.2, 7, '#b8ab91', .9)
            bat_tron(g, x, y, r, h, c, None, 1., det=.27, kind=None, w=2.4)
            with g.at(x, y - h):
                if f > .12:                                                        # cơm vun cao hơn miệng bát
                    with g.clip(cut(skia.Path().addRect(skia.Rect.MakeLTRB(-40, -40, 40, 5)))):
                        dem(g)
            g.curve([(x - r + 2, y - h + 2), (x, y - h + 8.4), (x + r - 2, y - h + 2)], 2.8, shade(c, -.55))
            if hoi and f > .5 and long_ != 'day':
                steam(g, x, y - h - 8, 40, 12, a=.45, n=2, key=f'cơm{i}')
    # ống đũa tre
    x, y = 6, -66
    tre = '#b69a50'
    for i in range(int(dua) * 2):
        r = rnd(f'đũa{i}')
        a = r.uniform(-9, 9)
        g.line([(x + r.uniform(-6, 6), y - 30), (x + a * 1.3, y - 64 - r.uniform(0, 8))], 5, '#2f1c12')
        g.line([(x + r.uniform(-6, 6), y - 30), (x + a * 1.3, y - 64 - r.uniform(0, 8))], 2.8, '#a8552f' if i % 3 else '#c89a5a')
    cyl(g, L([(x - 13, y - 40), (x + 13, y - 40), (x + 12, y), (x - 12, y)]), tre, 2.5, hi=.4, lo=-.45)
    ob(g, O(x, y - 40, 13, 3.6), [shade(tre, -.5), shade(tre, -.3)], 2)
    for yy in (-28, -10):
        g.curve([(x - 13, y + yy), (x, y + yy + 3), (x + 13, y + yy)], 2.4, shade(tre, -.5))
    if bui:
        soft(g, O(0, -54, 100, 16), '#e9e0cc', .4 * bui, 7)
    if long_ == 'dung':
        contact(g, 172, 0, 44, 5, .34)
        _long_ban(g, 156, -78, 76, 60, 74)
    elif long_ == 'day':
        _long_ban(g, 0, -47, 112, 88)
    elif long_ == 'nhac':
        _long_ban(g, 6, -156, 108, 76, -7)


@asset('HC-PRP-057', 'Khăn chàm có hoa văn ba con cá', era='MED', basis='vải bông nhuộm chàm in hoa văn chừa trắng (sáp ong), Bắc Bộ; in sáp ong thế kỷ 13 chưa có nguồn chắc (docs/SU_LIEU.md); mẫu ba con cá là dấu riêng của nhân vật', w=108, h=152, held=True)
def khan_cham(g, held=True, mo=1., gio=.4, uot=0.):
    """Cầm tay: gốc ở chỗ nắm giữa mép trên, khăn buông xuống. held=False: khăn phơi, gốc ở giữa sợi dây. mo: 0 gấp gọn thành xấp trong tay … 1 buông hết; gio: gió lay; uot: 0..1 sũng nước, đậm màu và nhỏ giọt."""
    c = mix('#2f4f7c', '#1c3050', .6 * clamp(uot))
    trang = '#e8e6da'
    with thang(g, 0., held):
        k = ease(clamp(mo))
        if k < .12:                                                                # xấp gấp tư, một con cá lộ ra ngoài
            for i, dy in enumerate((9, 0)):
                ob(g, R(-34 + i * 2, -14 + dy, 68, 26, 6), [shade(c, .24 - i * .02), shade(c, -.14)], 2.4, kind='min', a=.3)
            _ca(g, 2, 0, .72, trang)
            g.line([(-28, 17), (28, 17)], 2, trang, .8)
            return
        W, H = 118. if not held else 104., 150. * k
        n = 8

        def P(u, v):
            """u ngang 0..1, v dọc 0..1: cầm tay thì mép trên chụm lại ở chỗ nắm."""
            chum = (lerp(.10, 1., min(1., (v * 1.75) ** .72)) if held else 1.)
            s = gio * v * (7 * math.sin(g.t * 1.6 - v * 2 + u * 1.5) + 3 * math.sin(g.t * 2.9 + u * 3))
            vong = 0 if held else 4 * math.sin(math.pi * u)
            return ((u - .5) * W * chum + s, v * H * (1 - (.14 * abs(u - .5) * 2 if held else 0)) + vong)
        mep = [P(i / n, 0) for i in range(n + 1)] + [P(1, i / n) for i in range(1, n + 1)] + [P(1 - i / n, 1) for i in range(1, n + 1)] + [P(0, 1 - i / n) for i in range(1, n)]
        if not held:
            g.curve([(-150, -5), (0, 3), (150, -5)], 5, '#4a3a22')
            g.curve([(-150, -5), (0, 3), (150, -5)], 2.8, '#c0a068')
        p = L(mep)
        ob(g, p, [shade(c, .22), c, shade(c, -.26)], 2.8, (0, 0), (0, H), kind='min', a=.35)
        with g.clip(p):
            for a, b in ((.07, 2.6), (.13, 1.6)):                                   # viền hai đường chừa trắng
                q = [P(a, .22 if held else a * .7), P(a, 1 - a * .7), P(.5, 1 - a * .7), P(1 - a, 1 - a * .7), P(1 - a, .22 if held else a * .7)]
                g.line(q if held else [*q, q[0]], b, trang, .9)
            if k > .5:
                for u, v, s, r in ((.36, .42, .80, 8), (.63, .60, .80, -10), (.38, .79, .80, 6)):
                    x, y = P(u, v)
                    with g.at(x, y, rot=r + 6 * gio * math.sin(g.t * 1.6 - v * 2)):
                        _ca(g, 0, 0, s, trang)
                for u, v in ((.70, .36), (.26, .62), (.72, .80), (.5, .92)):
                    x, y = P(u, v)
                    g.ellipse(x, y, 2.6, 2.6, trang, outline=False, shade_k=0, alpha=.85)
            for u in (.22, .5, .8):
                nep(g, [P(lerp(.5, u, .6), .05), P(u, .5), P(u + .02, .98)], 3, c, -.5, .5)
        if uot > .3:
            for i in range(3):
                q = (g.t * .7 + i * .37) % 1
                x, y = P(.2 + .3 * i, 1.)
                g.ellipse(x, y + 40 * q * q, 2, 4, '#bcd3da', outline=False, shade_k=0, alpha=1 - q)


def _ca(g, x, y, s, c):
    """Con cá chừa trắng, dài khoảng 52·s, đầu về +x."""
    with g.at(x, y, scale=s):
        g.poly([(25, 0), (12, -9), (-6, -8), (-16, -2), (-28, -11), (-25, 0), (-28, 11), (-16, 2), (-6, 8), (12, 9)], c, outline=False, smooth=False, shade_k=0)
        g.ellipse(4, 0, 17, 9, c, outline=False, shade_k=0)
        g.ellipse(15, -2.4, 2.2, 2.2, '#24406a', outline=False, shade_k=0)
        for q in (6, -1, -8):
            g.curve([(q, -6), (q - 4, 0), (q, 6)], 1.9, '#2c4b78')


@asset('HC-PRP-058', 'Đàn tì bà và miếng gảy lớn', era='MED', basis='biwa của nhạc sư mù kể truyện Heike, Nhật Bản, thế kỷ 12–14: bầu giọt lệ, cổ bẻ gập, bốn dây; miếng gảy gỗ hình quạt vừa bàn tay, phóng khoảng 1,4 lần (loại xòe rất rộng thuộc đàn satsuma biwa về sau)', w=192, h=172, held=True)
def ty_ba(g, held=True, chi='ca', gay=None, dut=0, nghieng=34.):
    """Cầm tay: gốc ở cần đàn dưới các phím, bầu đàn buông xuống trước bụng, `nghieng` độ ngả của cần; miếng gảy giắt dưới dây. held=False: đàn dựng nghiêng trên giá thấp, gốc ở sàn.
    chi: 'ca', 'dan' (không miếng gảy), 'gay' chỉ miếng gảy (gốc ở chuôi, để tay kia cầm). gay: giây vừa gảy, dây rung; dut: số dây đứt."""
    def bachi(rot=0., s=1.):
        with g.at(0, 0, rot=rot, scale=s):
            c = '#ead9b4'
            ob(g, S([(-5, 10), (-4.6, -10), (-7, -24), (-21, -45), (-18, -51), (0, -48), (18, -51), (21, -45), (7, -24), (4.6, -10), (5, 10), (0, 12)]), [shade(c, .16), shade(c, -.22)], 2.4, kind='go', a=.35)
            g.curve([(-17, -47), (0, -44), (17, -47)], 1.8, shade(c, -.45), .7)
            ob(g, R(-6, -10, 12, 20, 4), ['#8a4a30', '#4e261a'], 2.1)
    if chi == 'gay':
        with thang(g, 0., held):
            bachi(0, 1.)
        return
    c = '#a8683a'
    if not held:
        contact(g, 0, 0, 74, 6, .38)
        for s in (-1, 1):
            q = timber(g, [(s * 44, 0), (-s * 8, -92)], 10, 8, c='#5b3a28')
            g.c.drawPath(q, g.stroke_paint('#24140d', 2.2))
        g.c.translate(8, -137)
        nghieng = 14.
    with thang(g, nghieng, held):
        # cần đàn
        ob(g, L([(-7, -44), (7, -44), (10, 22), (-10, 22)]), ['#4a2f26', '#26150f'], 2.6)
        # hộp trục dây bẻ ngược ra sau
        ob(g, S([(8, -42), (6, -52), (26, -60), (52, -56), (56, -46), (30, -42), (8, -34)]), [shade(c, .06), shade(c, -.36)], 2.6, kind='go', a=.4)
        for i in range(4):
            x = 18 + i * 10
            y = -56 + abs(i - 1) * 1.4
            net(g, [(x, y + 6), (x + (3 if i % 2 else -3), y - 15 if i % 2 else y + 24)], 5, '#3b2219', 2.4)
        # bầu đàn
        bau = S([(-10, 14), (-20, 30), (-44, 58), (-55, 92), (-44, 124), (0, 137), (44, 124), (55, 92), (44, 58), (20, 30), (10, 14), (0, 10)])
        cyl(g, bau, c, 2.8, hi=.30, lo=-.34, kind='go', a=.5)
        with g.clip(bau):
            g.poly([(-60, 74), (60, 74), (60, 96), (-60, 96)], '#3a231a', outline=False, shade_k=0)      # dải da chắn miếng gảy
            for x, y in ((-24, 82), (4, 88), (28, 80)):
                g.curve([(x - 9, y + 2), (x - 2, y - 5), (x + 6, y), (x + 11, y - 4)], 2, '#d9b45e', .9)
            for s in (-1, 1):                                                      # hai lỗ âm hình trăng khuyết
                g.curve([(s * 27, 50), (s * 34, 58), (s * 32, 68)], 5, '#1f110b')
        for i, y in enumerate((-34, -18, -2, 16)):                                  # phím cao
            ob(g, L([(-9 - i * .8, y), (9 + i * .8, y), (8 + i * .8, y - 6), (-8 - i * .8, y - 6)]), ['#f0e2bd', '#a88f5c'], 1.9)
        ob(g, R(-26, 110, 52, 11, 3), ['#5b3a28', '#2c1911'], 2.4)
        tt = (g.t - gay) if gay is not None and g.t > gay else 9.
        for i in range(4):
            x0, x1 = -5 + i * 3.4, -16 + i * 10.6
            if i < dut:
                g.curve([(x1, 112), (x1 + 12, 96), (x1 + 26, 104), (x1 + 33, 92)], 2., '#e9dcb8')
                g.curve([(x0, -42), (x0 - 6, -20), (x0 - 16, -10)], 2., '#e9dcb8')
                continue
            a = 2.6 * math.exp(-2.4 * tt) * math.sin(tt * 60 + i)
            g.curve([(x0, -42), (lerp(x0, x1, .5) + a, 36), (x1, 112)], 3.2, '#2a1a12', .55)
            g.curve([(x0, -42), (lerp(x0, x1, .5) + a, 36), (x1, 112)], 1.8, '#f3e8c9')
        if chi == 'ca':                                                            # miếng gảy giắt ngang dưới dây
            with g.at(-26, 74, rot=104, scale=1.):
                bachi()
            for i in range(dut, 4):
                x0, x1 = -5 + i * 3.4, -16 + i * 10.6
                g.line([(lerp(x0, x1, .58), 48), (lerp(x0, x1, .74), 73)], 1.8, '#f3e8c9')


# ================================================================ Trung cổ: Baghdad 1258
def _banh_dac(g, x, y, r, c, rot=0.):
    """Bánh xe đặc ba tấm ván ghép, hai nẹp ngang."""
    p = O(x, y, r, r)
    ob(g, p, [shade(c, .18), shade(c, -.22)], 3, kind='go', a=.5)
    with g.at(x, y, rot=rot):
        with g.clip(O(0, 0, r, r)):
            for q in (-.36, .36):
                g.line([(-r, q * r), (r, q * r)], 3, shade(c, -.62))
            for q in (-.52, .52):
                ob(g, R(q * r - 7, -r * .9, 14, r * 1.8, 2), [shade(c, .06), shade(c, -.3)], 2.2, kind='go', a=.3)
                dots(g, [(q * r, -r * .7), (q * r, r * .75)], 4, r * .35, '#2a211c')
            for a in (.5, 2.4, 3.9, 5.5):
                g.line([(r * .8 * math.cos(a), r * .8 * math.sin(a)), (r * .98 * math.cos(a + .1), r * .98 * math.sin(a + .1))], 2, shade(c, -.5), .7)
    g.c.drawPath(O(x, y, r - 3.4, r - 3.4), g.stroke_paint('#4a433e', 6))
    g.c.drawPath(p, g.stroke_paint('#1f1a18', 2.6))
    ob(g, O(x, y, r * .20, r * .20), [shade(c, .1), shade(c, -.4)], 2.6)
    ob(g, R(x - 5, y - r * .13, 10, r * .26, 2), ['#6a5a48', '#2e2620'], 2)


def _gay_sach(g, x, y, w, h, c, key):
    """Một quyển nằm: bìa da và gáy giấy, y là đáy."""
    r = rnd(key)
    ob(g, R(x, y - h, w, h, 3), [shade(c, .12), shade(c, -.28)], 2.2)
    g.poly([(x + 5, y - h + 3), (x + w + .5, y - h + 3), (x + w + .5, y - 3), (x + 5, y - 3)], '#e2d2a8', outline=False, shade_k=.1)
    for q in range(1, int(h / 4)):
        g.line([(x + 7, y - h + 2 + q * 4), (x + w - 1, y - h + 2 + q * 4)], 1, '#a18c5e', .8)
    g.c.drawPath(R(x, y - h, w, h, 3), g.stroke_paint(shade(c, -.7), 2.2))
    if r.random() < .6:
        g.ellipse(x + w * r.uniform(.3, .8), y - h * .5, w * .10, h * .3, '#4f3a26', outline=False, shade_k=0, alpha=.6)


@asset('HC-PRP-059', 'Xe bò chở sách phủ bạt', era='MED', basis='xe hai bánh đặc ván ghép kéo bằng bò, xe theo quân Mông Cổ (xe bánh khi ấy hiếm ở Trung Đông); sách rời Baghdad 1258 sang đài thiên văn Maragha là nền truyện; bạt lông dê, chở sách dựng khái quát', w=778, h=280)
def xe_sach(g, di=0., bo=True, lat=0., nap=False, gio=.5, day_=1.):
    """Đầu xe và bò quay về +x. di: quãng đi (px); lat: 0..1 vén góc bạt phía sau, lộ chồng sách; nap: có cô bé hai bím tóc nấp giữa sách, ló ra khi vén; day_: 0..1 lượng sách (bạt cao thấp theo); gio: bạt phập phồng."""
    r, ax, c = 78., -168., '#8d6a45'
    rot = math.degrees(di / r)
    xoc = 1.5 * math.sin(di / 19.) if di else 0.
    contact(g, ax, 0, 170, 10, .38)
    _banh_dac(g, ax + 24, -r + 3, r * .95, shade(c, -.40), rot + 20)
    if bo:
        contact(g, 226, 0, 126, 9, .34)
        with g.at(224, 0):
            bo_keo(g, di, '#6e6a68', 'dai', gu=.9, vet='#d8d2c4')
    H = lerp(66, 128, clamp(day_))
    with g.at(0, xoc):
        x0, x1 = -336., -24.
        ob(g, L([(x0, -96), (x1, -96), (x1 + 34, -110), (x0 + 34, -110)]), [shade(c, -.1), shade(c, -.3)], 2.4)
        # sách xếp dưới bạt: chỉ lộ khi vén
        mau = ('#7a3b2c', '#3f5a4a', '#8a6a34', '#4a3b5e', '#6a2f3a', '#2f4a62')
        k = ease(clamp(lat))
        if k > .02:
            r0 = rnd('chồng sách')
            for cot, xx in enumerate((x0 + 14, x0 + 78, x0 + 142)):
                y, i = -106., 0
                while y > -106 - H * (.78 + .12 * (cot % 2)) and i < 9:
                    if nap and cot == 1 and i == 2:
                        break
                    h = r0.uniform(12, 18)
                    _gay_sach(g, xx + r0.uniform(-4, 4), y, r0.uniform(52, 62), h, mau[(i + cot * 2) % 6], f'gáy{cot}{i}')
                    y -= h
                    i += 1
            if nap:                                                                # Maryam ló đầu: tóc đen hai bím
                hx, hy = x0 + 108, -178 + 3 * math.sin(g.t * 1.1)
                for s in (-1, 1):
                    net(g, [(hx + s * 18, hy + 4), (hx + s * 29, hy + 22), (hx + s * 25, hy + 46)], 9, '#2a2024', 3)
                    g.line([(hx + s * 28, hy + 32), (hx + s * 23, hy + 35)], 4, '#b5302a')
                ob(g, S([(hx - 24, hy + 62), (hx - 18, hy + 34), (hx + 18, hy + 34), (hx + 24, hy + 62)]), ['#4f7a72', '#335650'], 2.6)
                ob(g, O(hx, hy + 8, 21, 23), ['#e8bd92', '#cf9c70'], 2.8, ink='#33211a')
                ob(g, S([(hx - 23, hy + 10), (hx - 22, hy - 12), (hx, hy - 20), (hx + 22, hy - 12), (hx + 23, hy + 10), (hx + 14, hy - 4), (hx, hy - 7), (hx - 14, hy - 4)]), ['#3a2d30', '#1d1518'], 2.2)
                bl = 1. if (g.t * .33) % 1 > .04 else .15
                for s in (-1, 1):
                    g.ellipse(hx + s * 8, hy + 8, 4.6, 5.4 * bl, '#fff8ea', outline=False, shade_k=0)
                    g.ellipse(hx + s * 8 - 1.4, hy + 8.6, 2.4, 3 * bl, '#1c1512', outline=False, shade_k=0)
                g.curve([(hx - 5, hy + 19), (hx, hy + 21), (hx + 5, hy + 19)], 2.2, '#5c2f25')
        # bạt lông dê sọc: gợn theo gió, vén góc sau
        ph = lambda q: gio * 3 * math.sin(g.t * 1.8 + q)
        bat = '#b7a37c'
        xv = lerp(x0 - 10, x0 + 196, k)
        yv = lerp(-92, -104 - H * .86, k)
        v = [(xv, yv), (xv + lerp(4, 6, k), lerp(-150, yv - 14, k)), (lerp(x0 + 26, xv + 20, k), -100 - H * .84 + ph(0)), (x0 + 110 + 96 * k, -108 - H + ph(1)), (x0 + 200 + 30 * k, -104 - H * .97 + ph(2)), (x1 - 40, -100 - H * .90 + ph(3)), (x1 - 2, -146 + ph(4) * .5), (x1 + 8, -92), (x1 - 66, -86 + ph(5) * .6), (x1 - 140, -93), (lerp(x0 + 90, xv + 34, k), lerp(-86, -90, k) + ph(6) * .6), (lerp(x0 + 40, xv + 8, k), lerp(-93, -120, k))]
        p = S(v)
        ob(g, p, [shade(bat, .22), bat, shade(bat, -.34)], 3, (0, -110 - H), (0, -88), kind='min', a=.4)
        with g.clip(p):
            for q, cc in ((.24, '#7a4534'), (.32, '#3f3a3a'), (.72, '#7a4534'), (.80, '#3f3a3a')):
                g.curve([(x0 - 14, -92 - H * q * .5), (x0 + 60, -96 - H * q * .96), ((x0 + x1) / 2, -98 - H * q), (x1 - 40, -96 - H * q * .92), (x1 + 14, -92 - H * q * .5)], 6 if cc[1] == '7' else 3.4, cc, .8)
            for q in (.30, .52, .74, .9):
                x = lerp(x0, x1, q)
                if x > xv + 10:
                    nep(g, [(x - 8, -104 - H * .92), (x + 4, -120 - H * .3), (x - 4, -90)], 3.4, bat, -.5, .55)
        for q in (.42, .78):                                                       # chão chằng bạt
            x = lerp(x0, x1, q)
            if x > xv + 26:
                day(g, [(x - 6, -92), (x - 2, -100 - H * .6), (x + 6, -106 - H * .98 + ph(1))], 5, '#8a6a42')
        ob(g, R(x0 - 8, -106, x1 - x0 + 16, 17, 2), [shade(c, .16), shade(c, -.26)], 2.8, kind='go', rot=90, a=.45)
        for q in (.02, .34, .66, .97):
            x = lerp(x0, x1, q)
            ob(g, R(x - 6, -112, 12, 30, 2), [shade(c, .02), shade(c, -.36)], 2.2, kind='go', a=.4)
    tip = (274, -196) if bo else (214, -96)
    q = timber(g, [(-70, -97), tip], 15, 11, c=c)
    g.c.drawPath(q, g.stroke_paint(shade(c, -.72), 2.4))
    if bo:
        timber(g, [(262, -222), (300, -214)], 14, 12, c=shade(c, .1))
        g.c.drawPath(tube([(262, -222), (300, -214)], 14, 12), g.stroke_paint(shade(c, -.72), 2.4))
        net(g, [(272, -212), (264, -168), (282, -128), (302, -132)], 4.8, '#9a7a4c', 3.4)
    else:
        q = timber(g, [(188, -94), (194, 0)], 11, c=shade(c, -.1))
        g.c.drawPath(q, g.stroke_paint(shade(c, -.72), 2.2))
        contact(g, 194, 0, 16, 3, .34)
    _banh_dac(g, ax, -r, r, c, rot)


VET = (('dầu', '#a8792c'), ('nến', '#efe3c0'), ('bùn', '#7a5636'), ('rượu', '#9c3040'), ('mực', '#26304a'), ('móng mèo', '#4a3a34'))


def _vet_o(g, k, s=1., hinh=0., key=''):
    """Vết ố thứ k (1..6) quanh gốc, bán kính khoảng 26·s; hinh 0..1: nét mực vẽ thêm biến vết thành hình kể chuyện (nồi bếp, sao, dòng nước, trăng, chim, mèo)."""
    c = VET[k - 1][1]
    r = rnd(f'vết{k}{key}')
    h = ease(clamp(hinh))
    muc = '#3a2a22'

    def loang(x, y, q, n=11, a=.75, cc=c):
        pts = [(x + q * r.uniform(.8, 1.14) * math.cos(i / n * TAU), y + q * r.uniform(.8, 1.14) * math.sin(i / n * TAU)) for i in range(n)]
        g.poly(pts, cc, outline=False, smooth=True, shade_k=0, alpha=a)
        g.c.drawPath(S(pts), g.stroke_paint(shade(cc, -.4), 1.8 * s, a * .8))
    with g.at(0, 0, scale=s):
        g.c.save()
        s = 1.
        if k == 1:                                                                 # dầu: ba giọt tròn trong mờ
            loang(0, 4, 20, a=.6)
            loang(-19, -18, 8, a=.6)
            loang(18, -17, 6, a=.6)
            if h > .05:
                for pts in ([(-24, 2), (-22, 22), (0, 27), (22, 22), (24, 2)], [(-27, 2), (27, 2)], [(-25, 6), (-34, 8), (-31, 16)], [(25, 6), (34, 8), (31, 16)], [(-9, -6), (-13, -15), (-7, -22)], [(6, -6), (2, -15), (8, -23)]):
                    g.curve(pts, 2.8, muc, h)
        elif k == 2:                                                               # nến: sáp đặc nổi, có bóng
            for x, y, q in ((0, 0, 17), (20, -12, 7), (-18, 14, 8), (13, 18, 5)):
                loang(x + 1.5, y + 2, q, a=.35, cc='#8a7a52')
                loang(x, y, q, a=1.)
                g.ellipse(x - q * .3, y - q * .35, q * .3, q * .18, '#ffffff', outline=False, shade_k=0, alpha=.9)
            if h > .05:
                for i in range(8):
                    a = i * TAU / 8
                    g.line([(20 * math.cos(a), 20 * math.sin(a)), ((34 if i % 2 == 0 else 27) * math.cos(a), (34 if i % 2 == 0 else 27) * math.sin(a))], 2.8, muc, h)
        elif k == 3:                                                               # bùn: vệt quệt tay
            for i in range(4):
                y = -17 + i * 11
                g.curve([(-28 + i * 3, y), (-4, y + r.uniform(-4, 4)), (26 - i * 4, y + r.uniform(-3, 5))], 8.6, c, .72)
            loang(-20, 14, 9)
            if h > .05:
                for q in (-24, -8, 8):
                    g.curve([(-30, q), (-10, q + 8), (8, q - 2), (31, q + 6)], 2.8, muc, h)
                g.line([(31, -22), (31, 20)], 2.8, muc, h)
        elif k == 4:                                                               # rượu: vòng đáy chén
            g.c.drawPath(O(-3, 1, 23, 22), g.stroke_paint(c, 6, .72))
            g.c.drawPath(O(-3, 1, 23, 22), g.stroke_paint(shade(c, -.3), 1.6, .6))
            loang(22, 18, 6)
            loang(28, 2, 3.4)
            if h > .05:
                g.curve([(4, -20), (-14, -10), (-15, 12), (5, 23)], 2.8, muc, h)
                g.ellipse(-3, 1, 19, 18, '#f0dca0', outline=False, shade_k=0, alpha=.5 * h)
        elif k == 5:                                                               # mực: đốm tóe tia
            loang(0, 0, 17, 13, .95)
            for i in range(9):
                a = i * TAU / 9 + r.uniform(-.2, .2)
                q = r.uniform(22, 33)
                g.line([(14 * math.cos(a), 14 * math.sin(a)), (q * math.cos(a), q * math.sin(a))], 3, c, .9)
                g.ellipse(q * math.cos(a), q * math.sin(a), 2.8, 2.8, c, outline=False, shade_k=0, alpha=.95)
            if h > .05:
                g.curve([(10, -12), (26, -24), (40, -14)], 2.8, muc, h)
                g.curve([(-12, 6), (-32, 2), (-40, 12), (-24, 16), (-10, 12)], 2.8, muc, h)
        else:                                                                      # chân mèo
            for x, y, q in ((-15, 12, 1.), (15, -13, 1.)):
                g.ellipse(x, y + 4, 9 * q, 7.4 * q, c, outline=False, shade_k=0, alpha=.85)
                for a in (-10, -3.6, 3.6, 10):
                    g.ellipse(x + a, y - 7 + abs(a) * .35, 3.1, 4.1, c, outline=False, shade_k=0, alpha=.85)
            if h > .05:
                for pts in ([(-40, 28), (-34, 4), (-30, 14)], [(26, 8), (42, 14), (40, 30)]):
                    g.curve(pts, 2.8, muc, h)
        g.c.restore()


@asset('HC-PRP-060', 'Bộ sách bẩn, sáu kiểu vết ố kể chuyện', era='MED', basis='sách chép tay Ả Rập bìa da có nắp gập năm cạnh, Baghdad 1258; trang mở trên giá gỗ chữ X; vết ố và hình vẽ thêm là hư cấu', w=464, h=116)
def sach_ban(g, vet=0, hinh=0., bia=False, giay=1.):
    """vet=0: cả bộ sáu quyển dựng trên giá, mỗi bìa một vết (dầu, nến, bùn, rượu, mực, chân mèo). vet=1..6: một quyển mở trên giá chữ X, gốc ở sàn giữa giá; hinh 0..1: nét mực thêm vào biến vết thành hình.
    bia=True: bìa sau quyển `vet`, góc dưới có dấu ngón cái; giay: độ mới của giấy (1 vàng nhạt, 0 sém)."""
    mau = ('#8a5a2c', '#3f5a4a', '#6d4a3a', '#7a3b2c', '#4a4a62', '#8a7448')

    def bia_da(x, y, w, h, c, k, rot=0., tay=False):
        with g.at(x, y, rot=rot):
            for i in range(3):
                g.poly([(w / 2 - 1, -h + 4 + i), (w / 2 + 5 - i * 1.6, -h + 7 + i), (w / 2 + 5 - i * 1.6, -3 - i), (w / 2 - 1, -1)], shade('#e2d2a8', -.12 * i), shade_k=0, width=1.4)
            ob(g, R(-w / 2, -h, w, h, 3), [shade(c, .22), shade(c, -.18)], 2.6, kind='min', a=.35)
            g.c.drawPath(R(-w / 2 + 5, -h + 5, w - 10, h - 10, 2), g.stroke_paint('#d9b45e', 1.8, .75))
            ob(g, L([(w / 2 - 2, -h + 6), (w / 2 - 20, -h * .62), (w / 2 - 26, -h * .5), (w / 2 - 20, -h * .38), (w / 2 - 2, -6)]), [shade(c, .06), shade(c, -.24)], 2, kind='min', a=.3)      # nắp gập
            g.ellipse(w / 2 - 17, -h * .5, 2.6, 2.6, '#d9b45e', outline=False, shade_k=0)
            if tay:
                g.poly([(-w * .30 + 7 * math.cos(a), -h * .16 + 9 * math.sin(a)) for a in [i * .7 for i in range(9)]], '#2a1c16', outline=False, smooth=True, shade_k=0, alpha=.7)
                for q in (2.4, 5):
                    g.c.drawPath(O(-w * .30, -h * .16, q, q * 1.3), g.stroke_paint(shade(c, .3), 1.2))
            if k:
                with g.clip(R(-w / 2, -h, w, h, 3)):
                    with g.at(-w * .12, -h * .52):
                        _vet_o(g, k, w / 74.)
    if not vet:
        contact(g, 0, 2, 236, 8, .36)
        go_ = '#7d5836'
        ob(g, L([(-232, -14), (232, -14), (226, 0), (-226, 0)]), [shade(go_, .06), shade(go_, -.3)], 2.6, kind='go', rot=90, a=.45)
        ob(g, L([(-226, -24), (226, -24), (232, -14), (-232, -14)]), [shade(go_, .4), shade(go_, .16)], 2.4, kind='go', rot=90, a=.45)
        ob(g, L([(-222, -60), (222, -60), (222, -50), (-222, -50)]), [shade(go_, -.1), shade(go_, -.36)], 2.2, kind='go', rot=90, a=.4)
        for i in range(6):
            bia_da(-186 + i * 74, -16, 62, (92, 98, 88, 96, 90, 95)[i], mau[i], i + 1, (-3, 1.5, -1, 2, -2, 3)[i], tay=True)
        return
    c = mau[vet - 1]
    if bia:
        contact(g, 0, 0, 60, 5, .36)
        bia_da(0, 0, 112, 146, c, 0, -2, tay=True)
        return
    contact(g, 0, 0, 104, 7, .40)
    go_ = '#7d5836'
    for s in (1, -1):                                                              # giá chữ X
        ob(g, L([(-s * 74, 0), (-s * 52, 0), (s * 92, -92), (s * 78, -100)]), [shade(go_, .12 if s < 0 else -.1), shade(go_, -.3)], 2.6, kind='go', a=.45)
    g.ellipse(0, -46, 6, 6, '#d9b45e')
    gi = mix('#a5824e', '#f0e2bd', clamp(giay))
    ob(g, L([(-128, -128), (0, -76), (128, -128), (126, -114), (0, -60), (-126, -114)]), [shade(c, .1), shade(c, -.3)], 2.6)
    for s in (-1, 1):
        for i in range(4, -1, -1):
            y = -i * 2.6
            pg = S([(0, -74 - y * .2), (s * 40, -98 + y * .4), (s * 124, -126 + y), (s * 128, -196 + y), (s * 60, -176 + y), (0, -146)])
            ob(g, L([(0, -76), (s * 40, -92 - 5 + y * .3), (s * 126, -128 + y), (s * 130, -198 + y), (s * 56, -172 + y), (0, -146)]) if i else pg, [shade(gi, -.05 * i), shade(gi, -.16)], 1.8 if i else 2.4, ink='#6d5a3a')
    qs = {}
    for s in (-1, 1):
        a, b = (s * 124, -192), (s * 8, -144)
        d_, e_ = (s * 120, -130), (s * 8, -84)
        qs[s] = quad(a, b, e_, d_) if s < 0 else quad(b, a, d_, e_)
    dong_chu(g, qs[1], 8, f'trang phải{vet}', 2., '#4a3628', .8, .06, .94, .08, .94, phai=True)
    dong_chu(g, qs[-1], 3, f'trang trái{vet}', 2., '#4a3628', .8, .06, .94, .04, .18, phai=True)
    x, y = qs[-1](.47, .56)
    with g.at(x, y, rot=20):
        _vet_o(g, vet, 1.02, hinh)
    x, y = qs[1](.80, .88)
    g.ellipse(x, y, 5, 7, '#2a1c16', outline=False, shade_k=0, alpha=.6)


# ================================================================ Trung cổ: Sahara 1352
def _lac_da(g, di=0., nam=0., c='#c39a66', muoi=1., key=0, xa=False):
    """Lạc đà một bướu nhìn ngang, đầu về +x, gốc ở đất dưới bụng; đỉnh bướu cao ≈ 372. Bước kiểu đi nước lạc đà: hai chân cùng bên gần như đi một lượt. nam: 0 đứng … 1 nằm phủ phục."""
    A, up, k = 38., 20., di / 122.
    nm = ease(clamp(nam))
    st = [nhip(k + q + key * .23, A, up) if di and nm < .1 else (0., 0.) for q in (0., .5, .16, .66)]      # sau gần, sau xa, trước gần, trước xa
    ha = 168 * nm
    nhun = 2.4 * math.sin(TAU * 2 * (k + key * .23)) if di else 0.
    br = 1.4 * math.sin(g.t * 1.3 + key)

    def leg(x, y, front, s, far):
        cc = shade(c, -.34) if far else shade(c, -.06)
        if nm > .5:                                                                # chân gập dưới bụng
            if front:
                p = skia.Op(tube([(x - 6, -62), (x + 14, -40), (x + 30, -17)], 34, 19), tube([(x + 32, -13), (x - 4, -11), (x - 44, -8)], 19, 12), skia.PathOp.kUnion_PathOp)
            else:
                p = skia.Op(S([(x - 30, -62), (x + 2, -76), (x + 34, -52), (x + 40, -24), (x + 14, -10), (x - 24, -20)]), tube([(x + 36, -15), (x, -11), (x - 42, -8)], 19, 13), skia.PathOp.kUnion_PathOp)
            ob(g, p, [shade(cc, .12), shade(cc, -.24)], 2.6)
            ob(g, S([(x - 56, 0), (x - 54, -11), (x - 42, -14), (x - 36, -2)]), [shade(cc, -.1), shade(cc, -.36)], 2.2)
            return
        hy = y + ha + nhun
        fx, fy = x + (4 if front else -8) + s[0] + (-20 if front else 24) * nm, -7 - s[1]
        _, f = chan(g, (x, hy), (fx, fy), 100 if front else 102, 100 if front else 102, 1 if front else -1, 34 if front else 46, 13, cc, gu=1.12)
        ob(g, S([(f[0] - 13, f[1] + 7), (f[0] - 10, f[1] - 4), (f[0] + 6, f[1] - 6), (f[0] + 18, f[1] + 3), (f[0] + 17, f[1] + 8)]), [shade(c, -.16), shade(c, -.44)], 2.2)
    leg(-66, -206, False, st[1], True)
    leg(74, -206, True, st[3], True)
    g.c.save()
    g.c.translate(0, ha + nhun)
    sw = 6 * math.sin(g.t * 1.1 + key)
    net(g, [(-112, -262), (-124, -234), (-122 + sw * .5, -204), (-118 + sw, -178)], 5, c, 3)
    g.poly([(-122 + sw, -186), (-128 + sw, -168), (-119 + sw * 1.2, -150), (-111 + sw, -168)], '#4a3423', smooth=True)
    # cổ và đầu
    gd = 3 * math.sin(TAU * (k + key * .23) * 2) if di else 1.6 * math.sin(g.t * .8 + key)
    with g.at(96, -238, rot=gd * .5):
        co = S([(-26, -34), (10, -22), (42, -14), (62, -34), (70, -74), (76, -106), (96, -112), (102, -92), (98, -50), (84, -6), (54, 20), (14, 32), (-24, 30)])
        ob(g, co, [shade(c, .20), c, shade(c, -.32)], 3, (0, -112), (0, 34), kind='min', a=.25)
        with g.clip(co):
            for q in range(6):
                g.curve([(8 + q * 13, 26 - q * 9), (12 + q * 13, 14 - q * 9)], 3, shade(c, -.45), .5)
        nhai = 1.8 * math.sin(g.t * 3.4 + key)
        ob(g, S([(104, -92), (122, -88 + nhai), (140, -84 + nhai), (150, -90), (138, -98), (112, -102)]), [shade(c, -.08), shade(c, -.4)], 2.2)
        ob(g, S([(74, -104), (78, -122), (94, -130), (110, -126), (132, -114), (154, -106), (158, -96), (150, -90), (128, -94), (104, -92), (84, -92)]), [shade(c, .28), c, shade(c, -.26)], 2.8, kind='min', a=.25)
        g.curve([(150, -91), (138, -96), (126, -95)], 2, shade(c, -.6))
        g.ellipse(152, -102, 2.8, 2, '#3a261c', outline=False, shade_k=0)
        bl = 1. if (g.t * .29 + key * .3) % 1 > .05 or nm > .9 else .2
        g.ellipse(105, -113, 4.6, (4.2 if nm < .9 else 1.4) * bl, '#1c1512', outline=False, shade_k=0)
        g.curve([(97, -117), (105, -120), (113, -114)], 3, shade(c, -.6))
        with g.at(82, -124, rot=7 * math.sin(g.t * 2.1 + key) * max(0., math.sin(g.t * .57 + key))):
            ob(g, S([(-3, 4), (-9, -10), (-2, -15), (5, -3)]), [shade(c, .06), shade(c, -.36)], 2.2)
        for q, w in (('#4a1f18', 5.4), ('#a83c2a', 3.2)):                             # dây cương thừng đỏ
            g.curve([(128, -115), (124, -104), (128, -94)], w, q)
            g.curve([(127, -106), (104, -101), (84, -106)], w, q)
        g.curve([(128, -94), (112, -58), (96, -40)], 3, '#a83c2a')
    than = S([(-112, -236), (-114, -262), (-96, -284), (-58, -300), (-36, -330), (-10, -352), (16, -338), (38, -304), (78, -288), (106, -272), (112, -238), (92, -204), (46, -186 + br), (-18, -184 + br), (-74, -196), (-104, -212)])
    ob(g, than, [shade(c, .26), c, shade(c, -.40)], 3.2, (0, -356), (0, -182), kind='min', a=.3)
    with g.clip(than):
        g.curve([(-78, -272), (-90, -238), (-78, -204)], 3.2, shade(c, -.42), .5)
        g.curve([(74, -276), (60, -240), (70, -204)], 3.2, shade(c, -.42), .5)
        for q in range(7):
            g.line([(-24 + q * 6, -348 + abs(q - 3) * 4), (-22 + q * 6, -334 + abs(q - 3) * 4)], 2.2, shade(c, -.4), .5)
    if muoi > 0:                                                                   # yên đệm và phiến muối hai bên
        for s, dx, dy, k2 in ((-1, 20, -20, -.16), (1, 0, 0, 0.)):
            if s > 0:
                ob(g, S([(-74, -306), (-44, -332), (-12, -358), (22, -340), (52, -306), (56, -262), (-10, -250), (-78, -264)]), ['#8f3a2a', '#5a2219'], 2.8, kind='min', a=.35)
                for q in (-60, -32, -4, 24):
                    g.line([(q, -318 + abs(q + 6) * .2), (q + 2, -258)], 3.2, '#d9b45e', .8)
            if s < 0:
                continue
            _phien_muoi(g, -8, -196, 154, 86)
        day(g, [(-46, -334), (-52, -284), (-54, -194)], 6, '#7a5a3a')
        day(g, [(30, -334), (38, -284), (40, -194)], 6, '#7a5a3a')
        day(g, [(-54, -196), (-30, -186), (0, -184), (24, -186), (40, -196)], 5, '#7a5a3a')
    g.c.restore()
    leg(-90, -208, False, st[0], False)
    leg(58, -204, True, st[2], False)


def _phien_muoi(g, x, y, w, h, rot=0.):
    """Phiến muối mỏ: tấm dày trắng xám có vân lớp; (x, y) là giữa cạnh đáy."""
    c = '#e6e4dc'
    with g.at(x, y, rot=rot):
        p = L([(-w / 2, 0), (-w / 2 + 2, -h), (w / 2 - 3, -h + 1), (w / 2, -h * .5), (w / 2 - 1, 0)])
        ob(g, L([(-w / 2 + 2, -h), (-w / 2 + 11, -h - 9), (w / 2 + 5, -h - 8), (w / 2 - 3, -h + 1)]), ['#ffffff', '#dcdad0'], 2.6)
        ob(g, L([(w / 2 - 3, -h + 1), (w / 2 + 5, -h - 8), (w / 2 + 8, -8), (w / 2 - 1, 0)]), ['#b9b8b2', '#918f8c'], 2.6)
        ob(g, p, ['#fbfaf5', c, '#b7b8b8'], 2.8, (0, -h), (0, 0), kind='dat', a=.3)
        with g.clip(p):
            for q, a in ((.22, .5), (.44, .7), (.70, .5)):
                g.curve([(-w / 2, -h * q), (0, -h * q + 4), (w / 2, -h * q - 2)], 2.2, '#8e9196', a)
            g.poly([(-w * .4, -h), (-w * .26, -h), (-w * .38, 0), (-w * .5, 0)], '#ffffff', outline=False, shade_k=0, alpha=.5)


@asset('HC-PRP-061', 'Lạc đà chở hai phiến muối, hàng dài', era='MED', basis='đoàn buôn muối mỏ Taghaza đi Walata theo Ibn Battuta, 1352: mỗi lạc đà mang hai phiến muối; lạc đà một bướu Bắc Phi', w=1178, h=378)
def lac_da(g, di=0., so=3, nam=0., roi=False, muoi=1., noi=True):
    """Đoàn đi về +x, con đầu đàn đứng bên phải, gốc ở đất giữa đoàn. so: số con (1..5) nối nhau bằng dây; di: quãng đi (px), bước chân khớp đất; nam: 0..1 cả đoàn nằm tránh bão;
    roi: một phiến tuột khỏi con đầu, nằm vỡ góc trên cát (con đó còn một phiến phía khuất); muoi=0: không chở."""
    so = int(clamp(so, 1, 5))
    mau = ('#c39a66', '#a97e50', '#d2b184', '#b58a5c', '#9c7650')
    B = 398.
    xs = [((so - 1) / 2 - i) * B - 20 for i in range(so)]
    for i in range(so - 1, -1, -1):
        x = xs[i]
        contact(g, x, 0, 130, 9 + 5 * nam, .32 + .1 * nam)
    for i in range(so - 1, -1, -1):
        x = xs[i]
        with g.at(x, 0):
            m = muoi if not (roi and i == 0) else 0.
            _lac_da(g, di, nam, mau[i], m, i)
        if noi and i > 0:                                                          # dây nối hàm con sau với đuôi con trước
            y1, y2 = -334 + 168 * ease(nam), -250 + 168 * ease(nam)
            day(g, [(x + 224, y1), (x + 254, (y1 + y2) / 2 + 34), (xs[i - 1] - 112, y2)], 4.6, '#8a6a42', xoan=False)
    if roi:
        x = xs[0] - 8
        contact(g, x, 4, 100, 8, .4)
        _phien_muoi(g, x, 8, 158, 60, -3)
        for q, s in ((-96, 9), (92, 12), (112, 7), (-112, 6)):
            ob(g, L([(x + q - s, 8), (x + q - s * .4, 8 - s), (x + q + s * .7, 6 - s), (x + q + s, 9)]), ['#ffffff', '#c2c1bd'], 2)


@asset('HC-PRP-062', 'Bầu da nước và bảng gỗ khế ước', era='MED', basis='bầu da dê (guerba) của người Tuareg và bảng gỗ (lawh) viết mực rửa được, Sahara–Mali thế kỷ 14; chữ là vạch', w=348, h=292)
def bau_bang(g, chi='ca', day_=.9, xoa=0., cot=1., nap=False, uot=0.):
    """'ca': giá ba chân treo bầu da, bảng gỗ dựa bên. 'bau': riêng bầu da, gốc ở quai (để đeo hoặc cầm buông xuống); 'bang': riêng bảng gỗ, gốc ở chuôi cầm phía dưới; 'nap': nắp gỗ chia nước, gốc giữa nắp.
    day_: 0..1 nước trong bầu (xẹp dần); xoa: 0..1 bảng bị rửa trôi chữ; cot: 0..1 phần cột bên phải đã viết; nap: nắp chia nước buộc cạnh cổ bầu."""
    def bau(x, y):
        c = '#6f4a2e'
        k = clamp(day_)
        sw = 1.4 * math.sin(g.t * 1.2)
        with g.at(x, y, rot=sw):
            b = lerp(24, 47, k)                                                    # bụng xẹp theo mực nước
            for s in (-1, 1):                                                      # bốn túm chân da buộc thừng
                day(g, [(0, 0), (s * 40, 18), (s * 72, 40)], 5.4, '#b58c52')
            p = S([(-88, 42), (-74, 34), (-52, 44), (0, 50 + (1 - k) * 12), (50, 42), (68, 32), (92, 40), (86, 54), (70, 58), (62, 58 + b * .9), (30, 56 + b * 1.7), (-14, 56 + b * 1.8), (-48, 56 + b * 1.2), (-70, 60), (-92, 56)])
            ob(g, p, [shade(c, .30), c, shade(c, -.42)], 3, (0, 34), (0, 60 + b * 1.7), kind='min', a=.4)
            with g.clip(p):
                rr = rnd('lông da')
                for _ in range(26):
                    q, t = rr.uniform(-60, 60), rr.uniform(56, 50 + b * 1.6)
                    g.line([(q, t), (q + 4, t + 9)], 2, shade(c, rr.choice((-.4, .3))), .55)
                g.curve([(-54, 62), (0, 74), (58, 60)], 2.6, shade(c, -.5), .6)
                if k < .6:
                    for q in (-30, 2, 30):
                        g.curve([(q, 56), (q + 6, 72), (q, 90)], 3, shade(c, -.5), .7)
                g.poly([(-44, 66), (-30, 62), (-26, 56 + b), (-40, 52 + b)], '#ffe2bc', outline=False, smooth=True, shade_k=0, alpha=.22)
            for q in ((-80, 47), (80, 46)):
                g.line([(q[0] - 3, q[1] - 12), (q[0] + 3, q[1] + 12)], 7, '#3a2618')
                g.line([(q[0] - 3, q[1] - 12), (q[0] + 3, q[1] + 12)], 4, '#c9a468')
            ob(g, S([(84, 38), (108, 30), (118, 36), (112, 48), (88, 56)]), [shade(c, .1), shade(c, -.4)], 2.8)      # cổ bầu
            g.line([(100, 30), (106, 52)], 6.4, '#3a2618')
            g.line([(100, 30), (106, 52)], 3.6, '#c9a468')
            if nap:
                day(g, [(103, 50), (108, 70), (104, 84)], 3.2, '#c9a468', xoan=False)
                _nap(g, 104, 92)

    def _nap(g, x, y):
        ob(g, O(x, y + 4, 15, 6), ['#5b3d26', '#38241a'], 2.2)
        cyl(g, L([(x - 15, y - 6), (x + 15, y - 6), (x + 15, y + 4), (x - 15, y + 4)]), '#a87a4a', 2.2)
        ob(g, O(x, y - 6, 15, 6), ['#d6ab74', '#a87a4a'], 2.2)
        fill(g, O(x, y - 5.6, 11, 4), ['#cfe6e4', '#5f97a3'], (0, y - 10), (0, y - 1))

    def bang(x, y, rot=0.):
        c = '#b98a55'
        with g.at(x, y, rot=rot):
            ob(g, S([(-10, 16), (-9, -8), (-13, -22), (13, -22), (9, -8), (10, 16), (0, 21)]), [shade(c, .05), shade(c, -.32)], 2.6, kind='go', a=.4)
            g.ellipse(0, 9, 3.4, 3.4, '#33211a', outline=False, shade_k=0)
            ob(g, L([(-50, -20), (50, -20), (54, -148), (44, -160), (-44, -160), (-54, -148)]), [shade(c, .34), shade(c, -.05)], 3, kind='go', a=.5)
            ob(g, R(-44, -150, 88, 122, 3), ['#f1e6cb', '#d8c79f'], 1.8, kind='go', a=.25, ink='#8a6a42')
            a = 1 - .92 * clamp(xoa)
            g.line([(0, -146), (0, -32)], 2.6, '#8a4a34', .9 * a)
            for s, e in ((-1, 1.), (1, clamp(cot))):
                q = quad((s * 22 - 18, -146), (s * 22 + 18, -146), (s * 22 + 18, -34), (s * 22 - 18, -34))
                n = int(round(8 * e))
                if n:
                    dong_chu(g, q, n, f'khế{s}', 2.8, '#33231c', .92 * a, .02, .98, .03, .03 + .13 * max(1, n - 1) if n > 1 else .04, phai=True)
            if xoa > .1:                                                           # nước rửa mực chảy loang
                for i in range(5):
                    q = -34 + i * 17
                    g.curve([(q, -120), (q + 3, -80), (q - 1, -34)], 6, '#6f665c', .22 * xoa)
                    u = (g.t * .6 + i * .23) % 1
                    g.ellipse(q, -30 + 44 * u, 2.4, 4.4, '#54606a', outline=False, shade_k=0, alpha=.7 * (1 - u))
    if chi == 'bau':
        bau(0, 0)
        return
    if chi == 'bang':
        bang(0, 0)
        return
    if chi == 'nap':
        _nap(g, 0, 0)
        return
    contact(g, -50, 2, 118, 8, .30)
    contact(g, 118, 0, 52, 5, .36)
    go_ = '#8a6844'
    for a, b, z in (((-48, -286), (-54, -18), -.25), ((-40, -290), (-150, 2), 0.), ((-58, -290), (54, 2), 0.)):
        q = timber(g, [a, b], 8, 9, c=shade(go_, z))
        g.c.drawPath(q, g.stroke_paint('#2c1d13', 2.2))
    for y in (-268, -262, -256):
        g.line([(-64, y), (-36, y + 1)], 5.6, '#3a2618')
        g.line([(-64, y), (-36, y + 1)], 3.2, '#c9a468')
    day(g, [(-50, -262), (-50, -240), (-50, -222)], 5.4, '#b58c52')
    bau(-50, -222)
    if day_ > .3 and uot:
        g.ellipse(-50, 0, 30, 5, '#5b4a38', outline=False, shade_k=0, alpha=.4)
    bang(120, -14, 7)


@asset('HC-PRP-063', 'Cuộn kinh, bó khế ước và bài tập học trò', era='MED', basis='văn bản hang Tàng Kinh, Mạc Cao, Đôn Hoàng, trước khi bịt cửa đầu thế kỷ 11: cuộn giấy lõi gỗ gói vải, khế ước, bài tập trẻ học chữ', w=424, h=238)
def cuon_kinh(g, chi='dong', cao=1., mo=1.):
    """'dong': đống cuộn xếp kim tự tháp, bó khế ước buộc dây và tờ bài tập trải trước, gốc ở sàn. cao: 0..1 chiều cao đống (xếp dần lên tới trần thì ghép nhiều đống). 'cuon': một cuộn mở dở để đọc, gốc giữa (mo 0..1);
    'khe': riêng bó khế ước, gốc ở đáy; 'bai': riêng tờ bài tập viết xấu, gốc ở mép dưới giữa tờ."""
    giay = '#e6d3a2'

    def dau_cuon(x, y, r, i):
        q = rnd(f'cuộn{i}')
        c = shade(giay, q.uniform(-.16, .05))
        boc = q.choice(('#7a3b2c', '#3f5a62', '#8a6a34', None, None))
        ob(g, O(x + 5, y - 3, r, r), [shade(boc or c, -.3), shade(boc or c, -.5)], 2)
        ob(g, O(x, y, r, r), [shade(boc or c, .12), shade(boc or c, -.2)], 2.4)
        g.ellipse(x, y, r - (4 if boc else 1.6), r - (4 if boc else 1.6), c, outline=False, shade_k=.08)
        g.c.drawPath(S([(x + (r - 5) * (1 - k / 22) * math.cos(k * .8 + i), y + (r - 5) * (1 - k / 22) * math.sin(k * .8 + i)) for k in range(20)], False), g.stroke_paint(shade(c, -.45), 1.7))
        ob(g, O(x, y, 4.4, 4.4), ['#8a3b28', '#54211a'], 1.8)
        if q.random() < .45:                                                       # thẻ tên buộc ở đầu lõi
            g.curve([(x, y + 3), (x + 2, y + r * .6), (x - 1, y + r * .9)], 1.8, '#5b2f22')
            ob(g, R(x - 5, y + r * .8, 9, 15, 1), ['#f3e8c9', '#cdb98a'], 1.6)

    def khe(x, y):
        for i, (rot, dx) in enumerate(((-7, -5), (5, 4), (-2, 0))):
            with g.at(x + dx, y - i * 7, rot=rot):
                ob(g, R(-46, -13, 92, 13, 2), [shade(giay, .16), shade(giay, -.18)], 2.2)
                for q in (-9, -5):
                    g.line([(-43, q), (43, q)], 1.2, shade(giay, -.4), .8)
        top = L([(x - 42, y - 27), (x + 44, y - 27), (x + 34, y - 45), (x - 34, y - 45)])
        ob(g, top, ['#fbf1d2', '#e2cd98'], 2.2)
        q = quad((x - 34, y - 45), (x + 34, y - 45), (x + 44, y - 27), (x - 42, y - 27))
        cot_chu(g, q, 6, 'khế ước', 1.7, '#3a2a22', .85, .5, 4, .2, .98)
        dau_son(g, q, .03, .45, .18, .95)
        for u in (-16, 18):
            g.line([(x + u * .8, y - 45), (x + u, y - 27), (x + u, y + 1)], 5, '#4a2016')
            g.line([(x + u * .8, y - 45), (x + u, y - 27), (x + u, y + 1)], 2.8, '#b3603f')

    def bai(x, y, s=1.):
        with g.at(x, y, scale=s):
            ob(g, L([(-58, 0), (62, 3), (48, -56), (20, -53), (-44, -57)]), ['#f6ebc8', '#dcc794'], 2.4, kind='min', a=.2)
            q = quad((-42, -53), (46, -52), (56, -1), (-52, -3))
            r = rnd('học trò')
            for a in range(5):                                                     # chữ to nhỏ xiêu vẹo
                for b in range(4):
                    u, v = .10 + a * .20 + r.uniform(-.03, .03), .14 + b * .24 + r.uniform(-.03, .03)
                    d = r.uniform(.05, .09)
                    g.line([q(u - d, v), q(u + d, v + r.uniform(-.04, .06))], 2.6, '#2c211c', .88)
                    if r.random() < .7:
                        g.line([q(u + r.uniform(-.03, .03), v - .07), q(u, v + .09)], 2.4, '#2c211c', .88)
            x0, y0 = q(.86, .80)                                                   # hình con vịt học trò vẽ lén
            g.curve([(x0 - 9, y0), (x0 - 4, y0 + 6), (x0 + 7, y0 + 5), (x0 + 8, y0 - 2), (x0 + 1, y0 - 1), (x0 - 4, y0 - 8), (x0 - 9, y0 - 5), (x0 - 13, y0 - 5)], 2, '#a8322a', .9)
    if chi == 'khe':
        contact(g, 0, 0, 50, 5, .36)
        khe(0, 0)
        return
    if chi == 'bai':
        bai(0, 0)
        return
    if chi == 'cuon':
        w = lerp(10, 104, ease(clamp(mo)))
        ob(g, L([(-w, -40), (w, -40), (w, 40), (-w, 40)]), ['#f6ebc8', '#d9c48f'], 2.6, kind='min', a=.2)
        if mo > .15:
            q = quad((-w + 8, -36), (w - 8, -36), (w - 8, 36), (-w + 8, 36))
            for u in [i / 11 for i in range(1, 11)]:
                g.line([q(u, 0), q(u, 1)], 1.2, '#b08a4c', .7)
            cot_chu(g, q, 11, 'kinh', 2.2, '#2c211c', .88, .6, 8, 0, 1, .04, .98)
        for s in (-1, 1):
            cyl(g, R(s * w - 12, -44, 24, 88, 5), shade(giay, -.06), 2.6)
            for y in (-53, 53):
                ob(g, R(s * w - 4.4, y - 9, 8.8, 18, 3), ['#8a3b28', '#54211a'], 2)
        return
    contact(g, -46, 2, 168, 9, .42)
    contact(g, 152, 4, 60, 6, .34)
    n0 = 7
    r = 22.
    rows = max(1, int(round(6 * clamp(cao))))
    k = 0
    for h in range(rows):
        m = n0 - h
        for i in range(m):
            x = -46 + (i - (m - 1) / 2) * r * 2.02 + rnd(f'lệch{k}').uniform(-1.5, 1.5)
            dau_cuon(x, -r - h * r * 1.74, r, k)
            k += 1
    khe(150, 2)
    if cao > .5:                                                                   # một cuộn tuột ra lăn mở
        ob(g, L([(-206, 6), (-136, 2), (-126, 18), (-214, 22)]), ['#f6ebc8', '#d9c48f'], 2.2)
        cot_chu(g, quad((-203, 7), (-140, 4), (-131, 17), (-209, 20)), 7, 'cuộn tuột', 1.7, '#2c211c', .8, 1., 3)
        lan_ngang(g, -218, -206, 9, 11, giay, 2.2, kind=None, vong=2)
    bai(40, 24, .95)


@asset('HC-PRP-064', 'Thùng vữa, bay, sàng cát', era='MED', basis='vữa đất trộn rơm và vôi trát tường bịt cửa hang, Đôn Hoàng đầu thế kỷ 11: thùng gỗ đai tre, bay sắt, sàng tre', w=392, h=202)
def thung_vua(g, chi='ca', uot=1., khuay=0., tay=0., day_=1.):
    """'ca': thùng gỗ có gậy khuấy, bay cắm cạnh, sàng cát dựng và đống cát; 'bay': riêng cái bay, gốc ở chuôi (để cầm, lưỡi về +x); 'mang': mảng vữa vừa trát có năm vết ngón tay trẻ, gốc giữa mảng.
    uot: 1 vữa ướt bóng … 0 khô nứt; khuay: pha quấy (vòng); tay: 0..1 vết năm ngón tay hiện trên mảng; day_: 0..1 lượng vữa."""
    vua = mix('#c8b490', '#9a7f5c', clamp(uot))

    def bay_(x, y, rot=0., s=1., ban=True):
        with g.at(x, y, rot=rot, scale=s):
            net(g, [(20, 0), (34, 1), (38, 10), (48, 12)], 5, '#6a6d72', 3)
            ob(g, L([(44, 7), (72, -1), (112, 12), (72, 26), (44, 18)]), ['#c4c8ca', '#6f747a'], 2.6, kind='min', a=.3)
            g.line([(50, 11), (100, 12)], 2, '#ffffff', .6)
            if ban:
                g.poly([(66, 2), (90, 4), (110, 12), (84, 22), (72, 18)], vua, smooth=True, shade_k=.1, width=1.8)
            ob(g, S([(-22, -5), (-10, -8), (18, -6), (22, 0), (18, 6), (-10, 8), (-22, 5)]), ['#b07a46', '#6b4526'], 2.4, kind='go', rot=90, a=.4)
    if chi == 'bay':
        bay_(0, 0)
        return
    if chi == 'mang':
        p = S([(-96, -58), (-40, -72), (36, -66), (98, -52), (104, 8), (84, 60), (18, 70), (-58, 64), (-104, 40), (-108, -10)])
        ob(g, p, [shade(vua, .22), shade(vua, -.12)], 2.6, kind='dat', a=.55)
        with g.clip(p):
            for i in range(6):
                y = -52 + i * 21
                g.curve([(-110, y + 8), (-30, y - 7), (50, y + 6), (112, y - 3)], 3, shade(vua, -.25), .55)
            if uot > .5:
                g.poly([(-80, -48), (-20, -58), (0, -46), (-60, -34)], '#fff8e4', outline=False, smooth=True, shade_k=0, alpha=.3 * uot)
            else:
                for pts in ([(-60, -70), (-44, -30), (-58, 6), (-36, 40)], [(60, 66), (52, 30), (72, 2)], [(-44, -30), (4, -40), (30, -66)]):
                    g.curve(pts, 2.6, shade(vua, -.6), .8 * (1 - uot))
        if tay > 0:                                                                # năm vết lõm đầu ngón tay
            for x, y, q in ((-34, 12, 1.), (-17, -14, 1.05), (4, -22, 1.1), (25, -14, 1.05), (46, 14, .95)):
                g.ellipse(x, y, 8.6 * q, 12 * q, shade(vua, -.42), outline=False, shade_k=0, alpha=clamp(tay), rot=x * .35)
                g.ellipse(x + 1, y + 2, 6.4 * q, 9 * q, shade(vua, -.24), outline=False, shade_k=0, alpha=clamp(tay), rot=x * .35)
                g.curve([(x - 7, y + 9 * q), (x, y + 13 * q), (x + 7, y + 8 * q)], 2.2, shade(vua, .5), .8 * clamp(tay))
        return
    contact(g, -96, 0, 88, 8, .42)
    contact(g, 110, 2, 110, 8, .32)
    # đống cát và sàng dựng
    mo_dat(g, 122, 4, 100, 52, '#cfb07a', 'cát', 16)
    q = timber(g, [(208, 0), (166, -150)], 8, 7, c='#8a6844')
    g.c.drawPath(q, g.stroke_paint('#2c1d13', 2))
    with g.at(118, -2, rot=-17):
        ob(g, R(-9, -174, 118, 176, 3), [shade('#a87a4a', .16), shade('#a87a4a', -.22)], 2.8, kind='go', a=.4)
        lo = R(3, -162, 94, 150)
        g.poly([(3, -162), (97, -162), (97, -12), (3, -12)], '#d9c08a', outline=False, shade_k=0, alpha=.42)
        ph = skia.Path()
        for i in range(12):
            ph.moveTo(3 + i * 8.5, -162)
            ph.lineTo(3 + i * 8.5, -12)
        for i in range(18):
            ph.moveTo(3, -160 + i * 8.6)
            ph.lineTo(97, -160 + i * 8.6)
        with g.clip(lo):
            g.c.drawPath(ph, g.stroke_paint('#5a4326', 1.8, .85))
            for i in range(14):                                                    # cát lọt qua
                q = rnd(f'hạt{i}')
                g.ellipse(q.uniform(8, 92), q.uniform(-60, -16), 3, 2.6, '#8f744a', outline=False, shade_k=0)
        g.c.drawPath(lo, g.stroke_paint('#33241a', 2.2))
    # thùng ghép ván, đai tre
    go_ = '#a07446'
    x, r0, r1, h = -96., 72., 58., 96.
    e = 16.
    ob(g, O(x, -h, r0, e), [shade(go_, -.5), shade(go_, -.3)], 2.8)
    with g.clip(O(x, -h, r0 - 4, e - 2.4)):
        yy = -h + lerp(24, 1, clamp(day_))
        fill(g, O(x, yy, r0, e), [shade(vua, .24), shade(vua, -.14)], (0, yy - e), (0, yy + e))
        a = khuay * TAU
        for q in (.35, .62, .85):
            g.curve([(x + r0 * q * math.cos(a + i * .5), yy + e * q * .8 * math.sin(a + i * .5)) for i in range(9)], 3, shade(vua, -.3), .7)
        for i in range(8):
            z = rnd(f'rơm vữa{i}')
            p0 = (x + z.uniform(-50, 50), yy + z.uniform(-8, 8))
            g.line([p0, (p0[0] + z.uniform(-12, 12), p0[1] + z.uniform(-4, 4))], 2, '#e2c988', .9)
    sx = x + 30 * math.cos(khuay * TAU) * .6
    rod(g, (sx, -h + 6), (x - 34 + sx * .1, -h - 88), 8, '#b58c5a')
    p = skia.Path()
    p.moveTo(x - r0, -h)
    p.lineTo(x - r1, -3)
    p.quadTo(x, 9, x + r1, -3)
    p.lineTo(x + r0, -h)
    p.arcTo(skia.Rect.MakeLTRB(x - r0, -h - e, x + r0, -h + e), 0, 180, False)
    p.close()
    cyl(g, p, go_, 2.8, kind='go', a=.5)
    with g.clip(p):
        for i in range(-4, 5):
            g.line([(x + i * r0 / 4.6, -h), (x + i * r1 / 4.6, 6)], 2, shade(go_, -.55), .8)
        for yy in (-h + 34, -24):
            rr = lerp(r0, r1, (yy + h) / h)
            g.curve([(x - rr - 2, yy - 6), (x, yy + 9), (x + rr + 2, yy - 6)], 11, '#4a3a20')
            g.curve([(x - rr - 2, yy - 6), (x, yy + 9), (x + rr + 2, yy - 6)], 7, '#c3a254')
    g.poly([(x - 30, -h + 14), (x - 12, -h + 15), (x - 14, -h + 44), (x - 20, -h + 58), (x - 26, -h + 40)], vua, smooth=True, shade_k=.12, width=2)
    g.poly([(x - 62, 1), (x - 30, -5), (x + 6, 1), (x + 20, 5), (x - 8, 9), (x - 46, 8)], vua, smooth=True, shade_k=.1, width=2)
    bay_(-24, -8, 7, .92)


# ================================================================ Trung cổ: Novgorod
BACH = '#e8d5b0'


@asset('HC-PRP-065', 'Sáu mảnh vỏ bạch dương ghép được thành một', era='MED', basis='thư vỏ bạch dương (beresta) vạch bằng bút xương, Novgorod; hiện vật tham chiếu thế kỷ 13–14, muộn hơn phim (khoảng 1100), nhưng thư vỏ cây đã có từ thế kỷ 11; phóng lớn để đọc; chữ là vạch', w=322, h=198)
def vo_bach_duong(g, ghep=6, khit=.8, chi=0, nap=False, sang=None):
    """Bày trên khay gỗ dựng chếch, gốc ở mép dưới khay. ghep 0..6: số mảnh đã nằm đúng chỗ (mảnh khác nằm rải quanh); khit: 0 còn hở … 1 khít liền nét chữ;
    chi=1..6: riêng một mảnh (gốc giữa mảnh, để cầm); nap: thêm nắp hộp thoi, mảnh thứ sáu vốn là nắp; sang: số mảnh đang được đèn soi."""
    W, H = 236., 128.
    cx = [-118, -36, 44, 118]
    # đường rách dùng chung cho hai mảnh kề nhau
    r = rnd('đường rách')
    doc = {}
    for i in (1, 2):
        for j in (0, 1):
            y0, y1 = (-H / 2, 0) if j == 0 else (0, H / 2)
            doc[i, j] = [(cx[i] + (r.uniform(-9, 9) if 0 < k < 5 else 0), lerp(y0, y1, k / 5)) for k in range(6)]
    ngang = [[(lerp(cx[i], cx[i + 1], k / 5), (r.uniform(-7, 7) if 0 < k < 5 else 0)) for k in range(6)] for i in range(3)]
    manh_ = []
    for j in (0, 1):
        for i in range(3):
            tr = doc[i, j] if i else [(-W / 2 - 2, -H / 2 if j == 0 else 0), (-W / 2 + 4, -H * .28 if j == 0 else H * .2), (-W / 2, 0 if j == 0 else H / 2)]
            ph = doc[i + 1, j] if i < 2 else [(W / 2, -H / 2 if j == 0 else 0), (W / 2 + 4, -H * .2 if j == 0 else H * .24), (W / 2 - 3, 0 if j == 0 else H / 2)]
            if j == 0:
                pts = [*tr, *ngang[i][1:-1], *ph[::-1]]
            else:
                pts = [*tr[::-1], *ngang[i][1:-1], *ph]
            manh_.append(pts)
    tam_ = [((cx[k % 3] + cx[k % 3 + 1]) / 2, -H / 4 if k < 3 else H / 4) for k in range(6)]

    def chu():
        q = quad((-W / 2 + 12, -H / 2 + 12), (W / 2 - 10, -H / 2 + 12), (W / 2 - 10, H / 2 - 10), (-W / 2 + 12, H / 2 - 10))
        z = rnd('thư bạch dương')
        for a in range(5):
            u = .0
            while u < (.98 if a < 4 else .6):
                v = a / 4.6 + .03
                d = z.uniform(.004, .016)
                k = z.random()
                h = .13 if k < .62 else .07                                        # vạch bút xương: đứng, xiên, dài ngắn; không ghép thành chữ
                g.line([q(u, v + (.13 - h) * (k > .8)), q(u + d * (1 if k < .3 else -1), v + h + (.13 - h) * (k > .8))], 2.7, '#6b4226', .95)
                if k > .9:
                    g.ellipse(*q(u, v + .03), 1.8, 1.8, '#6b4226', outline=False, shade_k=0)
                d = .0 if k < .5 else .018
                u += d + .030

    def mot(k, s=1.):
        p = L(manh_[k])
        c = shade(BACH, (-.02, -.10, .02, -.06, .03, -.12)[k])
        if sang == k + 1:
            g.glow(tam_[k][0], tam_[k][1], 74, '#ffd98a', .6)
        g.c.save()
        g.c.translate(2.4, 3.4)
        soft(g, p, '#1a1009', .35, 3)
        g.c.restore()
        ob(g, p, [shade(c, .16), shade(c, -.14)], 2.6, kind='go', rot=90, a=.35, ink='#5b4029')
        with g.clip(p):
            z = rnd('vân bạch dương')
            for _ in range(46):                                                    # vằn ngang của vỏ
                x, y = z.uniform(-W / 2, W / 2), z.uniform(-H / 2, H / 2)
                g.line([(x, y), (x + z.uniform(6, 20), y)], 1.8, '#a5825a', .55)
            chu()
        for q in range(0, len(manh_[k]) - 1, 2):                                   # mép quăn sáng
            g.line([manh_[k][q], manh_[k][q + 1]], 1.6, '#fff6e0', .7)
    if chi:
        k = int(chi) - 1
        g.c.save()
        g.c.translate(-tam_[k][0], -tam_[k][1])
        mot(k)
        g.c.restore()
        return
    contact(g, 0, 2, 164, 8, .38)
    go_ = '#5f4230'
    ob(g, L([(-158, 0), (158, 0), (146, -196), (-146, -196)]), [shade(go_, .22), shade(go_, -.16)], 3, kind='go', rot=90, a=.5)
    ob(g, L([(-146, -10), (146, -10), (136, -186), (-136, -186)]), [shade(go_, -.24), shade(go_, -.04)], 2.2, kind='go', rot=90, a=.5)
    ob(g, L([(-160, 0), (160, 0), (160, 11), (-160, 11)]), [shade(go_, .08), shade(go_, -.36)], 2.6, kind='go', rot=90, a=.4)
    rai = ((-96, -152, -24), (4, -168, 14), (100, -150, 28), (-104, -34, 18), (8, -24, -12), (102, -36, -26))
    n = int(clamp(ghep, 0, 6))
    e = (1 - clamp(khit)) * 13
    for k in range(6):
        i, j = k % 3 - 1, -.5 if k < 3 else .5
        g.c.save()
        if k < n:
            g.c.translate(i * e, -98 + j * e)
            g.c.rotate((1 - clamp(khit)) * (3, -2, 2, -3, 2, -2)[k])
        else:
            x, y, rot = rai[k]
            g.c.translate(x, y)
            g.c.rotate(rot)
            g.c.scale(.62, .62)
            g.c.translate(-tam_[k][0], -tam_[k][1])
        mot(k)
        g.c.restore()
    if nap:
        contact(g, 204, 2, 40, 5, .36)
        ob(g, S([(164, -2), (166, -30), (204, -40), (242, -30), (244, -2), (204, 6)]), [shade(BACH, -.05), shade(BACH, -.36)], 2.6, kind='go', rot=90, a=.4)
        ob(g, O(204, -34, 38, 10), ['#3a2618', '#5b3d26'], 2.4)
        for q in (-14, 6, 22):
            g.line([(192 + q, -36), (206 + q, -52 - q * .3)], 6, '#6d4a2c')
            g.line([(192 + q, -36), (206 + q, -52 - q * .3)], 3.4, '#c99a62')


@asset('HC-PRP-066', 'Đai dệt hoa văn chữ lộn ngược', era='MED', basis='đai dệt thẻ hoa văn hình học ở Novgorod; hiện vật tham chiếu thế kỷ 13–14, muộn hơn phim (khoảng 1100); ý chữ giấu trong hoa văn lộn ngược là hư cấu; chữ là vạch', w=296, h=258)
def dai_det(g, chi='khung', lat=0., soi=1., det=.7, held=True):
    """'khung': khung dệt nhỏ treo đai, chậu nước đặt dưới soi bóng lật xuôi hoa văn, gốc ở sàn. 'dai': riêng đai buông xuống, gốc ở chỗ nắm giữa đai (để cầm); 'ruong': chín đai cuộn trong rương, gốc ở sàn.
    lat: 0..1 lật đai cho chữ xuôi; soi: 0..1 bóng trong chậu rõ dần; det: phần đai đã dệt."""
    nen, van = '#a8362c', '#f0dfb4'

    def hoa(q, n, key, nguoc=True, a=1., w=2.8, v0=0.):
        """Hoa văn: xen kẽ hình thoi và chữ vạch có chân; nguoc: chữ quay đầu xuống."""
        r = rnd(key)
        s = -1 if nguoc else 1
        for i in range(n):
            v = (i + .5) / n
            if v < v0:
                r.random()
                continue
            d = .36 / n
            if i % 2 == 0:
                g.line([q(.5, v - d), q(.84, v), q(.5, v + d), q(.16, v), q(.5, v - d)], w, van, a)
                r.random()
            else:
                k = int(r.random() * 3)
                g.line([q(.26, v - s * d), q(.26, v + s * d)], w * 1.2, van, a)
                g.line([q(.74, v - s * d), q(.74, v + s * d * (1 if k != 1 else 0))], w * 1.2, van, a)
                g.line([q(.26, v - s * d * (1 if k == 0 else 0)), q(.74, v - s * d * (1 if k == 0 else 0))], w * 1.2, van, a)
                g.ellipse(*q(.5, v + s * d * 1.1), w * .7, w * .7, van, outline=False, shade_k=0, alpha=a)

    def dai(P, n, key, nguoc=True, a=1., ria=True):
        q = quad(*P)
        ob(g, L(P), [shade(nen, .14), shade(nen, -.2)], 2.4, kind='min', a=.35)
        for u in (.06, .94):
            g.line([q(u, 0), q(u, 1)], 3, '#e2b052', .95)
        hoa(q, n, key, nguoc, a)
        return q
    if chi == 'dai':
        with thang(g, 0., held):
            sw = 5 * math.sin(g.t * 1.4)
            co = math.cos(math.pi * clamp(lat))
            w = 15 * max(.12, abs(co))
            for x, y1, k in ((-20, 118, 'a'), (6, 138, 'b')):                       # hai vế đai vắt qua tay
                P = [(x - w + 14, -6), (x + w + 14, -6), (x + w + sw, y1), (x - w + sw, y1)]
                dai(P, 7, f'đai {k}', co > 0)
                for q in range(6):
                    xx = x - w + sw + (q + .5) * w / 3
                    g.curve([(xx, y1), (xx + 1, y1 + 10), (xx + sw * .3, y1 + 20)], 2.6, ('#e2b052', nen)[q % 2])
            ob(g, S([(-24, -4), (-10, -14), (22, -14), (36, -2), (20, 6), (-10, 6)]), [shade(nen, .22), shade(nen, -.1)], 2.4, kind='min', a=.35)
        return
    if chi == 'ruong':
        contact(g, 0, 0, 96, 7, .4)
        T, U, V = hop(g, -88, 0, 160, 62, 30, 20, '#7d5836', 2.8)
        ob(g, L([U(0, 0), U(1, 0), (U(1, 0)[0] + 10, U(1, 0)[1] - 52), (U(0, 0)[0] + 10, U(0, 0)[1] - 52)]), ['#8a6440', '#5b3f28'], 2.6, kind='go', rot=90, a=.4)
        ob(g, L(manh(U, .03, .06, .97, .96)), ['#2c1a11', '#4a2f1e'], 2)
        for i in range(9):
            x, y = U(.10 + (i % 5) * .20 + (.10 if i > 4 else 0), .28 if i < 5 else .72)
            c = (nen, '#3f5a72', '#5f7a4a', '#c08a3a', '#6d4a62')[i % 5]
            ob(g, O(x, y - 6, 15, 12), [shade(c, .22), shade(c, -.2)], 2.2)
            g.c.drawPath(S([(x + 11 * (1 - k / 14) * math.cos(k * .8), y - 6 + 9 * (1 - k / 14) * math.sin(k * .8)) for k in range(12)], False), g.stroke_paint(van, 1.7))
        g.line([T(0, .06), T(1, .06)], 5, '#b08a58')
        return
    contact(g, 0, 2, 150, 8, .34)
    go_ = '#8a6440'
    for x in (-118, 118):
        q = timber(g, [(x, 2), (x, -250)], 13, 11, c=go_)
        g.c.drawPath(q, g.stroke_paint('#2c1d13', 2.4))
        ob(g, L([(x - 30, 2), (x + 30, 2), (x + 20, -9), (x - 20, -9)]), [shade(go_, .1), shade(go_, -.3)], 2.4, kind='go', rot=90)
    ob(g, R(-134, -258, 268, 15, 4), [shade(go_, .25), shade(go_, -.2)], 2.6, kind='go', rot=90, a=.45)
    # đai treo từ xà xuống: phần chưa dệt là sợi dọc
    sw = 2 * math.sin(g.t * 1.1)
    y0, y1 = -243., -86.
    ym = lerp(y0, y1, clamp(det))
    for i in range(9):
        u = -27 + i * 6.75
        g.curve([(u, ym - 4), (u * .8 + sw * .6, (ym + y1) / 2), (u * .55 + sw, y1 + 4)], 2.2, ('#e2b052', nen, van)[i % 3])
    co = math.cos(math.pi * clamp(lat))
    w = 31 * max(.12, abs(co))
    dai([(-w, y0), (w, y0), (w + sw * .5, ym), (-w + sw * .5, ym)], 5, 'đai khung', co > 0)
    if det < .98:                                                                  # thẻ dệt và que nện
        for i in range(6):
            x = -26 + i * 10 + sw * .5
            ob(g, R(x - 6, ym + 6 + (i % 2) * 2, 13, 20, 2), ['#ead9b4', '#b09a6c'], 1.8, kind='go')
            g.ellipse(x + .5, ym + 12 + (i % 2) * 2, 1.6, 1.6, '#33241a', outline=False, shade_k=0)
        ob(g, S([(-66, ym + 1), (-40, ym - 6), (52, ym - 3), (72, ym + 1), (52, ym + 5), (-40, ym + 5)]), ['#c9a468', '#8a6438'], 2.2, kind='go', rot=90)
    ob(g, O(sw, y1 + 12, 13, 13), ['#a39d90', '#6b665e'], 2.4, kind='dat')            # quả dọi đất nung
    # chậu nước soi bóng
    c = '#8f6a4a'
    ob(g, O(0, -44, 86, 25), [shade(c, .1), shade(c, -.2)], 2.6, kind='go', rot=90)
    mat_ = O(0, -43, 77, 20)
    fill(g, mat_, ['#b9d3d2', '#4d7a86'], (0, -64), (0, -22))
    with g.clip(mat_):
        if soi > 0:                                                                # trong bóng nước chữ xuôi
            ww = 3 * math.sin(g.t * 1.5)
            g.poly([(-31 + ww, -65), (31 + ww, -65), (34 - ww, -22), (-34 - ww, -22)], nen, outline=False, shade_k=0, alpha=.62 * soi)
            hoa(quad((-31 + ww, -65), (31 + ww, -65), (34 - ww, -22), (-34 - ww, -22)), 2, 'bóng đai', False, .95 * soi, 3.4)
        for i in range(3):
            g.curve([(-60 + i * 34, -52 + i * 9), (-44 + i * 34, -54 + i * 9 + math.sin(g.t * 1.6 + i)), (-26 + i * 34, -52 + i * 9)], 1.8, '#ffffff', .7)
    p = skia.Path()
    p.moveTo(-86, -44)
    p.lineTo(-70, -4)
    p.quadTo(0, 10, 70, -4)
    p.lineTo(86, -44)
    p.arcTo(skia.Rect.MakeLTRB(-86, -69, 86, -19), 0, 180, False)
    p.close()
    cyl(g, p, c, 2.8, kind='go', a=.5)
    with g.clip(p):
        for i in range(-4, 5):
            g.line([(i * 19, -40), (i * 15.6, 6)], 2, shade(c, -.55), .7)
        g.curve([(-80, -26), (0, 0), (80, -26)], 8, '#4a3a20')
        g.curve([(-80, -26), (0, 0), (80, -26)], 5, '#c3a254')


# ================================================================ Trung cổ: Anh, trại người bệnh phong
@asset('HC-PRP-067', 'Mõ gỗ ba thanh của người bệnh', era='MED', basis='mõ gỗ (lazar clapper) ba thanh lắp bản lề dây da của người bệnh phong, Anh, thế kỷ 14; phóng 1,4 lần', w=172, h=148, held=True)
def mo_go(g, held=True, go=1., gio=0.):
    """Cầm tay: gốc ở chuôi, hai thanh nhỏ kẹp thanh giữa và vỗ lách cách; go: 0 im … 1 đang lắc (nhịp 3,2 lần mỗi giây). held=False: treo dây ở cổng, gốc ở đinh treo, gio: 0..1 gió lay làm mõ tự kêu."""
    c = '#a8743f'
    if held:
        k = clamp(go)
        a = 24 * k * abs(math.sin(g.t * TAU * 1.6))
        lac = 5 * k * math.sin(g.t * TAU * 1.6 + .6)
        goc = 14.
    else:
        k = clamp(gio)
        a = 4 + 22 * k * abs(math.sin(g.t * TAU * .9))
        lac = 9 * k * math.sin(g.t * TAU * .9 + .6)
        goc = 180.
    with thang(g, 0., held):
        if not held:
            g.ellipse(0, 0, 4.4, 4.4, '#4a4b50')
            day(g, [(0, 2), (-4, 14), (0, 30)], 4, '#7a5a3a')
            g.c.translate(0, 58)
        g.c.rotate(goc + lac)
        g.c.scale(.86, .86)

        def thanh(s, rot, z):
            """Thanh nhỏ, bản lề ở (0, −30)."""
            with g.at(s * 7, -34, rot=rot):
                ob(g, S([(-14, 2), (-17, -40), (-13, -86), (0, -96), (13, -86), (17, -40), (14, 2), (0, 7)]), [shade(c, .22 + z), shade(c, -.2 + z)], 2.6, kind='go', a=.5)
                g.curve([(-9, -78), (0, -86), (9, -78)], 2, shade(c, -.5), .8)
                g.line([(-9, -20), (9, -20)], 2, shade(c, -.5), .7)
        thanh(-1, -a - 5, -.18)
        ob(g, S([(-9, 30), (-7, 4), (-8, -20), (-19, -34), (-21, -80), (-15, -112), (0, -122), (15, -112), (21, -80), (19, -34), (8, -20), (7, 4), (9, 30), (0, 36)]), [shade(c, .10), shade(c, -.3)], 2.8, kind='go', a=.55)
        g.ellipse(0, 25, 3.4, 3.4, '#33211a', outline=False, shade_k=0)
        thanh(1, a + 5, .06)
        for y in (-29, -35):                                                       # dây da bản lề xuyên ba thanh
            g.line([(-20, y + 2), (20, y - 2)], 6, '#2c1a12')
            g.line([(-20, y + 2), (20, y - 2)], 3.6, '#6b3f28')
        g.curve([(20, -34), (28, -26), (25, -14)], 3, '#6b3f28')
        if k > .2 and a > 18 * k:                                                  # vạch tiếng kêu ngắn, đúng lúc thanh bật
            for s in (-1, 1):
                for q in (-14, 0, 14):
                    t = math.radians(-90 + s * (46 + q))
                    g.line([(104 * math.cos(t), -52 + 74 * math.sin(t)), (118 * math.cos(t), -52 + 86 * math.sin(t))], 3, '#f4e6c4', .75)


@asset('HC-PRP-068', 'Cuộn điều lệ có dấu triện và giấy chứng nhận lành', era='MED', basis='cuộn da thuộc nội quy nhà cứu tế treo dấu sáp và giấy chứng nhận của giáo xứ, Anh, thế kỷ 14; dấu trừu tượng, chữ là vạch', w=422, h=178)
def cuon_dieu_le(g, mo=.8, chung=True, ban=True, chi='ca'):
    """'ca': cuộn trải trên mặt bàn dài thấp, đầu cuộn buông qua mép, gốc ở sàn giữa bàn (ban=False: gốc ở mặt bàn). mo: 0 cuộn chặt … 1 lăn hết bàn và rủ chạm sàn. 'chung': riêng giấy chứng nhận lành, gốc giữa mép dưới; 'cuon': cuộn đóng buộc dây để cầm, gốc giữa."""
    da = '#ead8ae'

    def trien_treo(x, y, s=1., h=0):
        sw = 3 * math.sin(g.t * 1.3 + x)
        for q in (-4, 4):
            g.curve([(x + q, y), (x + q * .7 + sw * .5, y + 16 * s), (x + sw, y + 30 * s)], 4.4, '#33271c')
            g.curve([(x + q, y), (x + q * .7 + sw * .5, y + 16 * s), (x + sw, y + 30 * s)], 2.6, '#c9b27a')
        trien(g, x + sw, y + 38 * s, 15 * s, '#a8322a' if h else '#6d3a26', h)

    def giay(x, y, rot=0., s=1.):
        with g.at(x, y, rot=rot, scale=s):
            ob(g, L([(-46, 0), (46, 2), (44, -112), (18, -109), (-6, -113), (-45, -110)]), ['#fbf1d6', '#dcc592'], 2.6, kind='min', a=.2)
            q = quad((-45, -110), (44, -111), (46, 2), (-46, 0))
            g.ellipse(*q(.20, .16), 9, 9, '#a8322a', outline=False, shade_k=0, alpha=.9)          # chữ hoa đầu tô đỏ, hình trừu tượng
            g.line([q(.14, .12), q(.26, .21)], 2.4, '#fbf1d6')
            g.line([q(.20, .09), q(.20, .23)], 2.4, '#fbf1d6')
            dong_chu(g, q, 2, 'chứng nhận đầu', 2.4, '#3a2a22', .85, .34, .92, .11, .20)
            dong_chu(g, q, 5, 'chứng nhận', 2.4, '#3a2a22', .85, .10, .92, .32, .66)
            trien_treo(16, -14, .92, 1)
    if chi == 'chung':
        giay(0, 0)
        return
    if chi == 'cuon':
        lan_ngang(g, -58, 58, 0, 17, da, 2.6, kind='min', vong=3)
        for x in (-7, 1):
            g.curve([(x, -18), (x + 5, 0), (x, 18)], 5, '#33271c')
            g.curve([(x, -18), (x + 5, 0), (x, 18)], 2.8, '#a8322a')
        trien_treo(0, 16, .8)
        return
    Y = -96. if ban else 0.
    go_ = '#7a5638'
    if ban:
        contact(g, 0, 2, 200, 8, .34)
        for x in (-168, 168):
            ob(g, L([(x - 9, Y), (x + 9, Y), (x + 16, 0), (x + 2, 0), (x, -20), (x - 2, 0), (x - 16, 0)]), [shade(go_, .05), shade(go_, -.34)], 2.6, kind='go', a=.45)
        ob(g, R(-164, -40, 328, 9, 2), [shade(go_, -.1), shade(go_, -.35)], 2.2, kind='go', rot=90)
        ob(g, L([(-206, Y), (206, Y), (196, Y - 26), (-196, Y - 26)]), [shade(go_, .36), shade(go_, .12)], 2.6, kind='go', rot=90, a=.5)
        ob(g, R(-206, Y, 412, 12, 2), [shade(go_, .12), shade(go_, -.3)], 2.6, kind='go', rot=90, a=.45)
    k = clamp(mo)
    x0 = -172.
    x1 = lerp(-120, 196, min(1., k / .72))
    if k > .05:
        p0 = [(x0, Y - 3), (x1, Y - 3), (x1 - 8, Y - 23), (x0 + 6, Y - 23)]
        ob(g, L(p0), [shade(da, .16), shade(da, -.06)], 2.4, kind='min', a=.25)
        q = quad(p0[3], p0[2], p0[1], p0[0])
        n = max(1, int((x1 - x0) / 34))
        cc = rnd('điều lệ')
        for i in range(n):                                                         # các khoản: khối dòng ngắn đặt theo chiều cuộn
            u0, u1 = (i + .14) / n, (i + .86) / n
            for v in (.22, .42, .62, .82):
                g.line([q(u0, v), q(lerp(u0, u1, cc.uniform(.6, 1.)), v)], 1.9, '#3a2a22', .85)
    if k > .72:                                                                    # rủ qua mép bàn
        d = (k - .72) / .28
        ye = lerp(Y + 6, 4 if ban else Y + 60, d)
        sw = 3 * math.sin(g.t * 1.1) * d
        P = [(x1 - 6, Y - 22), (x1 + 12, Y - 6), (x1 + 13 + sw, ye), (x1 - 37 + sw, ye), (x1 - 30, Y + 1), (x1 - 20, Y - 4)]
        ob(g, L([(x1 - 34, Y - 4), (x1 + 11, Y - 5), (x1 + 13 + sw, ye), (x1 - 37 + sw, ye)]), [shade(da, .1), shade(da, -.18)], 2.4, kind='min', a=.25)
        del P
        qq = quad((x1 - 34, Y - 4), (x1 + 11, Y - 5), (x1 + 13 + sw, ye), (x1 - 37 + sw, ye))
        dong_chu(g, qq, max(2, int(9 * d)), 'điều lệ rủ', 1.9, '#3a2a22', .85, .12, .9, .08, .92)
        lan_ngang(g, x1 - 40 + sw, x1 + 14 + sw, ye + 1 - 8, 9, da, 2.4, kind='min', vong=2)
    else:
        r = lerp(22, 9, k)
        with g.at(x1, Y - 10):
            ob(g, S([(-r, 6), (-r, -14), (r * .4, -22 - r * .3), (r + 4, -12), (r, 8), (0, 12)]), [shade(da, .1), shade(da, -.3)], 2.6, kind='min')
            ob(g, O(0, 2, r, r), [shade(da, .2), shade(da, -.16)], 2.4)
            for q in (.7, .4):
                g.c.drawPath(O(0, 2, r * q, r * q), g.stroke_paint(shade(da, -.5), 1.8))
    lan_ngang(g, x0 - 12, x0 + 14, Y - 14, 13, da, 2.4, kind='min', vong=2)
    if ban:
        trien_treo(-96, Y - 4, 1.15)
        trien_treo(-50, Y - 4, 1.15)
    if chung:                                                                      # giấy chứng nhận dựng tựa hộp mực
        ob(g, R(38, Y - 46, 52, 34, 3), ['#5b3d2c', '#33211a'], 2.4, kind='go')
        giay(60, Y - 10, 5, .62)


# ================================================================ Bắc Kỳ 1916: đình làng tuyển mộ
@asset('HC-PRP-069', 'Cây thước gỗ lim khắc vạch, hai bản giống nhau', era='WW1', basis='thước đo chiều cao tuyển mộ lính thợ Đông Dương, Bắc Kỳ 1916; mức 1,50 m; hai cây thật giả là hư cấu của phim', w=202, h=404)
def thuoc_lim(g, ban='ca', muc=338., tay=0., goc=0, lung=0.):
    """Hai cây thước đứng trên đế, gốc ở sàn giữa hai cây. ban: 'ca' cả đôi, 1 cây thật, 2 cây khắc lại (mức vạch đỏ cao hơn hai đốt ngón tay). 'kep': hai cây áp sát để so.
    muc: độ cao thanh trượt (đơn vị cảnh, 300 = một mét rưỡi, chạm đỉnh đầu người đo); tay: 0..1 thanh trượt gỡ ra; lung: 0..1 sáng chỗ vạch đỏ lệch."""
    c = '#4e2f22'

    def cay(x, gia, truot):
        lech = 9. if gia else 0.
        ob(g, L([(x - 40, 0), (x + 40, 0), (x + 28, -15), (x - 28, -15)]), [shade(c, .22), shade(c, -.25)], 2.8, kind='go', rot=90, a=.5)
        for s in (-1, 1):
            ob(g, L([(x + s * 10, -13), (x + s * 28, -13), (x + s * 10, -52)]), [shade(c, .1), shade(c, -.3)], 2.4, kind='go')
        ob(g, R(x - 12, -392, 24, 380, 2), [shade(c, .34), shade(c, -.10)], 3, (x - 12, 0), (x + 12, 0), kind='go', a=.55)
        ob(g, L([(x - 15, -392), (x + 15, -392), (x + 9, -403), (x - 9, -403)]), ['#c39a4c', '#7d6130'], 2.4)
        for i in range(37):                                                        # vạch trắng: năm phân một vạch, mỗi mười vạch chấm tròn
            y = -24 - i * 10 - (lech if i > 20 else 0)
            if y < -388:
                break
            k = 1. if i % 10 == 0 else (.7 if i % 5 == 0 else .42)
            g.line([(x + 10, y), (x + 10 - 19 * k, y)], 2.8 if k > .6 else 2., '#ead9b4', .95)
            if i % 10 == 0:
                g.ellipse(x - 5, y - 5.4, 2.4, 2.4, '#d9b45e', outline=False, shade_k=0)
        yy = -300 - lech
        if lung:
            g.glow(x, yy, 40, '#ff9a6a', .7 * lung)
        g.line([(x - 12, yy), (x + 12, yy)], 5.4, '#c8402c')
        if gia:                                                                    # dấu tay thợ: nét khắc còn mới
            g.line([(x - 12, yy + 3.4), (x + 12, yy + 3.4)], 1.6, '#e2a27c', .9)
        if truot:
            y = -muc
            ob(g, R(x - 19, y - 27, 38, 32, 3), [shade(c, .42), shade(c, .02)], 2.8, kind='go', a=.4)
            g.ellipse(x, y - 11, 5, 5, '#c39a4c')
            ob(g, L([(x + 16, y - 9), (x + 92, y - 7), (x + 96, y), (x + 16, y + 4)]), [shade(c, .45), shade(c, .05)], 2.8, kind='go', rot=90, a=.45)
            net(g, [(x + 18, y - 24), (x + 34, y - 20), (x + 48, y - 10)], 5, shade(c, .2))
    contact(g, 0 if ban in ('ca', 'kep') else 0, 2, 118 if ban in ('ca', 'kep') else 46, 6, .38)
    if ban == 'ca':
        cay(-64, False, tay < .5)
        cay(56, True, False)
    elif ban == 'kep':
        cay(-15, False, False)
        cay(15, True, False)
        for y in (-120, -250):
            for q in (0, 6):
                g.line([(-30, y + q), (30, y + q + 2)], 4.8, '#33241a')
                g.line([(-30, y + q), (30, y + q + 2)], 3, '#c9a468')
    else:
        cay(0, ban == 2, tay < .5)


@asset('HC-PRP-070', 'Sổ đinh bìa nâu, triện gỗ lý trưởng', era='WW1', basis='sổ đinh giấy bản khâu gáy bìa phất cậy nâu và triện gỗ lý trưởng, Bắc Kỳ đầu thế kỷ 20; phóng 1,4 lần; dấu và chữ là vạch', w=288, h=90)
def so_dinh(g, chi='ca', mo=1., an=0., dau=True, trang=0., gach=False):
    """'ca': sổ mở trên kệ thấp, triện và nghiên son bên cạnh, gốc ở sàn (hoặc mặt chiếu) giữa sổ. mo: 0 đóng … 1 mở; an: 0..1 triện hạ xuống trang; dau: vết son đã đóng; trang: 0..1 đang lật tờ; gach: một dòng bị gạch.
    'trien': riêng triện, gốc ở chuôi (để cầm); 'so': riêng sổ đóng, gốc giữa (để cặp tay)."""
    bia, giay = '#5a3626', '#e9dab2'

    def trien_go(x, y, rot=0., s=1.):
        with g.at(x, y, rot=rot, scale=s):
            c = '#7a4a2c'
            ob(g, L([(-19, 22), (19, 22), (17, 6), (-17, 6)]), [shade(c, .15), shade(c, -.3)], 2.6, kind='go', a=.45)
            g.line([(-19, 24), (19, 24)], 5, '#a8281e')
            cyl(g, S([(-14, 6), (-8, -4), (-7, -18), (-12, -28), (-8, -39), (0, -42), (8, -39), (12, -28), (7, -18), (8, -4), (14, 6), (0, 9)]), c, 2.6, kind='go', a=.4)
            g.curve([(-9, -4), (0, -1), (9, -4)], 2.4, '#d9b45e', .9)
    if chi == 'trien':
        trien_go(0, 8)
        return
    if chi == 'so':
        ob(g, R(-44, -58, 88, 116, 3), [shade(bia, -.1), shade(bia, -.4)], 2.4)
        g.poly([(-40, -54), (46, -56), (47, 56), (-40, 56)], giay, shade_k=.1, width=1.6)
        ob(g, R(-46, -60, 88, 116, 3), [shade(bia, .28), shade(bia, -.12)], 2.8, kind='min', a=.45)
        dots(g, [(-38, -52), (-38, 54)], 3.4, 24, '#e9dab2')
        dash(g, [(-38, -58), (-38, 54)], 1.8, 24, 0.1, '#e9dab2', .9)
        ob(g, R(-24, -48, 22, 66, 1), ['#f3e8c9', '#cdb98a'], 2)
        cot_chu(g, quad((-24, -48), (-2, -48), (-2, 18), (-24, 18)), 1, 'nhãn sổ', 2.6, '#2c211c', .92, .9, 7, .1, .9)
        return
    contact(g, -20, 2, 118, 7, .38)
    k = ease(clamp(mo))
    # kệ thấp nghiêng
    go_ = '#7a4a30'
    ob(g, L([(-140, 0), (86, 0), (70, -16), (-124, -16)]), [shade(go_, .05), shade(go_, -.35)], 2.6, kind='go', rot=90, a=.4)
    A, B, C_, D = (-134, -16), (80, -16), (62, -74), (-116, -74)
    ob(g, L([A, B, C_, D]), [shade(go_, .32), shade(go_, .04)], 2.6, kind='go', rot=90, a=.45)
    if k < .06:
        P = [(-72, -20), (20, -20), (10, -72), (-62, -72)]
        ob(g, L([(-72, -14), (20, -14), (20, -22), (-72, -22)]), [giay, shade(giay, -.25)], 2)
        ob(g, L(P), [shade(bia, .28), shade(bia, -.06)], 2.8, kind='min', a=.45)
        q = quad(P[3], P[2], P[1], P[0])
        ob(g, L(manh(q, .12, .1, .34, .72)), ['#f3e8c9', '#cdb98a'], 1.8)
        cot_chu(g, quad(q(.12, .1), q(.34, .1), q(.34, .72), q(.12, .72)), 1, 'nhãn sổ', 2, '#2c211c', .9, .9, 5, .1, .9)
        dots(g, [q(.94, .06), q(.94, .96)], 3.2, 12, '#e9dab2')
    else:
        ob(g, L([(-131, -16), (77, -16), (60, -80), (-114, -80)]), [shade(bia, .1), shade(bia, -.2)], 2.6, kind='min')
        for s in (-1, 1):
            for i in (2, 1, 0):
                x0, x1 = (-27, -126 - i * 1.5) if s < 0 else (-27, 72 + i * 1.5)
                xt = -110 if s < 0 else 56
                y = -20 + i * 1.6
                ob(g, S([(x0, y - 2), ((x0 + x1) / 2, y - 10), (x1, y - 1), (xt, y - 60), ((x0 + xt) / 2, y - 68), (x0, y - 59)]) if i == 0 else L([(x0, y - 2), (x1, y - 1), (xt, y - 60), (x0, y - 59)]), [shade(giay, .12), shade(giay, -.12)], 2.2, ink='#6d5a3a')
        ql, qr = quad((-107, -78), (-31, -80), (-31, -25), (-121, -24)), quad((-23, -80), (53, -78), (67, -24), (-23, -25))
        for q in (ql, qr):
            for u in [i / 6 for i in range(7)]:
                g.line([q(u, .0), q(u, 1)], 1.3, '#b3543f', .75)
        cot_chu(g, qr, 6, 'đinh a', 2.1, '#2c211c', .9, .8, 6, 0, 1, .06, .96)
        cot_chu(g, ql, 6, 'đinh b', 2.1, '#2c211c', .9, .5, 6, 0, 1, .06, .96)
        if gach:
            g.line([qr(.42, .04), qr(.42, .94)], 3, '#a8281e', .95)
        if dau:
            dau_son(g, ql, .06, .30, .34, .74)
        if trang > .02:                                                            # tờ đang lật
            t = clamp(trang)
            a = math.pi * t
            xe = -27 + 96 * math.cos(a)
            ye = -48 * math.sin(a)
            ob(g, S([(-27, -22), ((xe - 27) / 2 + 4, -30 + ye * .8), (xe, -21 + ye), (xe - 8 * math.cos(a), -79 + ye), ((xe - 27) / 2, -86 + ye * .8), (-27, -80)]), [shade(giay, .16), shade(giay, -.16)], 2.2, ink='#6d5a3a')
    # nghiên son
    contact(g, 118, 2, 34, 4, .36)
    ob(g, R(90, -14, 58, 14, 4), ['#4d4a50', '#26242a'], 2.4)
    ob(g, O(119, -14, 28, 7), ['#6b2018', '#c23a2a'], 2.2)
    if an > .02:
        x, y = ql(.20, .52)
        trien_go(x, y - 24 - 70 * (1 - ease(clamp(an))), 0, 1.)
    else:
        trien_go(119, -40, 0, 1.)
