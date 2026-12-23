"""Thú và chim nhìn ngang, đầu về +x, gốc ở mặt đất dưới bụng: ngựa, trâu, chó, mèo, lợn, gà, vịt, vẹt.

Mọi con có thở, chớp mắt, tai, đuôi theo g.t; bước chân theo quãng đường `di` (px) nên bàn chân bám đất khi cảnh đẩy con vật đi đúng bằng ấy px.
Muốn quay đầu sang trái: đặt mặt vật âm (g.c.scale(-1, 1)) ở phía gọi.
"""
from .kit_b_vatdung import *


def chop(g, key=0., p=.27, d=.04):
    """Độ mở mắt 0..1, chớp nhanh theo chu kỳ."""
    return .12 if (g.t * p + key * .37) % 1 < d else 1.


def mat(g, x, y, r, key=0., mo=None, c='#1a1412', trang='#fff8e8'):
    k = chop(g, key) if mo is None else mo
    g.ellipse(x, y, r, r * max(.14, k), c, outline=False, shade_k=0)
    if k > .5:
        g.ellipse(x - r * .3, y - r * .34, r * .34, r * .3, trang, outline=False, shade_k=0)


def hop_op(*ps):
    q = ps[0]
    for p in ps[1:]:
        q = skia.Op(q, p, skia.PathOp.kUnion_PathOp)
    return q


def ghep(than, co, x, y, rot):
    """Hợp đường viền cổ (hệ riêng, đặt ở x, y, xoay rot độ) vào thân để không có đường nối."""
    m = skia.Matrix()
    m.preTranslate(x, y)
    m.preRotate(rot)
    q = skia.Path(co)
    q.transform(m)
    return hop_op(than, q)


# ================================================================ ngựa
def ngua(g, di=0., phi=0., cui=0., c='#9a6a42', bom='#2d221d', yen='yen', key=0, vo='#3a312b', chan_trang=False, cuong=True):
    """Ngựa thảo nguyên, vai cao 272 (136 cm). phi: 0 đi bước … 1 phi nước đại; cui: 0..1 cúi gặm cỏ; yen: '' để trần, 'yen' yên gỗ bọc da, 'sach' thồ hai chồng sách. Mặt yên ở y≈-282."""
    br = 1.6 * math.sin(g.t * 1.5 + key)
    if phi > .5:
        A, up, tua, ph = 104., 58., .36, (.10, 0., .56, .44)
    else:
        A, up, tua, ph = 42., 24., .62, (0., .5, .25, .75)
    k = di / (2 * A / tua)
    st = [nhip(k + q, A, up, tua) if di else (0., 0.) for q in ph]                # sau gần, sau xa, trước gần, trước xa
    nhun = (-13 * math.sin(TAU * (k + .12)) - 6 if phi > .5 else -2.4 * abs(math.sin(TAU * k * 2))) if di else 0.
    lac = 3.6 * math.sin(TAU * (k + .34)) if phi > .5 and di else 0.
    chay = 1. if phi > .5 and di else 0.
    dk = shade(c, -.42)
    contact(g, 0, 2, 150, 10, .40 - .12 * phi)

    def leg(x, y, front, s, far):
        cc = shade(c, -.34) if far else shade(c, -.04)
        fx, fy = x + s[0] + (4 if front else -10), -11 - s[1]
        tai = math.radians(lac)
        hx, hy = x, y + nhun + x * math.tan(tai)
        _, f = chan(g, (hx, hy), (fx, fy), 93 + 5 * chay if front else 112, 90 + 10 * chay if front else 82 + 12 * chay, 1 if front else -1, 42 if front else 62, 15, cc, gu=1.06, w=2.8)
        if chan_trang and not far:
            ob(g, tube([(f[0] - 1, f[1] - 26), (f[0], f[1] - 6)], 17, 16), ['#efe7d8', '#c9bfac'], 1.8)
        nga = 26 if s[1] > 16 else 0
        with g.at(f[0], f[1], rot=nga):
            ob(g, L([(-9, -8), (8, -8), (14, 11), (-11, 11)]), [shade(vo, .22), vo], 2.2)

    # đuôi
    v = 1. if phi > .5 and di else 0.
    sw = 9 * math.sin(g.t * 1.3 + key) + 5 * math.sin(g.t * 3.1)
    leg(-88, -196, False, st[1], True)
    leg(98, -190, True, st[3], True)
    g.c.save()
    g.c.translate(0, nhun)
    g.c.rotate(lac)
    if v:
        duoi = [(-128, -250), (-176, -268 + sw * .5), (-232, -252 + sw), (-286, -224 + sw * 1.6), (-236, -222 + sw), (-180, -230), (-132, -222)]
    else:
        duoi = [(-124, -252), (-150, -238), (-160 + sw * .3, -176), (-158 + sw * .8, -104), (-146 + sw, -64), (-136 + sw * .8, -106), (-134 + sw * .3, -170), (-126, -216)]
    p = S(duoi)
    ob(g, p, [shade(bom, .16), shade(bom, -.3)], 2.6)
    with g.clip(p):
        for q in (.25, .5, .75):
            a, b, z = duoi[0], duoi[3], duoi[-1]
            g.curve([(lerp(a[0], z[0], q), lerp(a[1], z[1], q)), (lerp(duoi[2][0], duoi[-2][0], q), lerp(duoi[2][1], duoi[-2][1], q)), b], 2, shade(bom, .4), .6)
    than = S([(-134, -196), (-138, -232), (-116, -262), (-78, -272), (-30, -258), (24, -258), (62, -272), (98, -262), (124, -228), (122, -190), (98, -160), (50, -146 + br), (-8, -140 + br), (-58, -150), (-104, -164)])
    nod = 2.4 * math.sin(g.t * .8 + key) + ((5 * math.sin(TAU * k) if phi > .5 else 3 * math.sin(TAU * k * 2)) if di else 0.)
    goc = lerp(0, 92, ease(clamp(cui))) + (20 if phi > .5 else 0) + nod
    co = S([(-50, -26), (-28, -44), (4, -84), (28, -124), (50, -136), (72, -118), (74, -92), (58, -56), (44, -14), (34, 26), (4, 42), (-26, 32)])
    with g.at(92, -226, rot=goc):                                                 # bờm phía sau cổ
        bay = chay
        ob(g, S([(38, -138), (14, -122 - 6 * bay), (-10 - 20 * bay, -92 - 8 * bay), (-34 - 26 * bay, -58 - 8 * bay), (-52 - 26 * bay, -30), (-30, -30), (-2, -66), (24, -110)]), [shade(bom, .2), shade(bom, -.3)], 2.4)
    than = ghep(than, co, 92, -226, goc)
    ob(g, than, [shade(c, .28), c, shade(c, -.44)], 3.2, (0, -290), (0, -138), kind='min', a=.2)
    with g.clip(than):
        g.curve([(-84, -258), (-104, -214), (-84, -164)], 4, dk, .45)
        g.curve([(82, -250), (62, -206), (76, -160)], 4, dk, .45)
        soft(g, O(-96, -244, 26, 18), '#ffffff', .12, 8)
    # cổ và đầu
    with g.at(92, -226, rot=goc):
        with g.clip(co):
            g.curve([(48, -72), (26, -30), (18, 30)], 4, dk, .35)
        for i in range(8):                                                         # lọn bờm rủ sang phía gần
            u = i / 7
            x, y = lerp(42, -34, u), lerp(-128, -34, u)
            z = 5 * math.sin(g.t * 1.6 + i * .7) + 14 * bay * -1
            g.curve([(x - 5, y - 2), (x + 3 + z * .4, y + 16), (x - 2 + z, y + 32 + 7 * (i % 3))], 8.4 - .4 * (i % 2), shade(bom, -.35))
            g.curve([(x - 5, y - 2), (x + 3 + z * .4, y + 16), (x - 2 + z, y + 32 + 7 * (i % 3))], 5, shade(bom, .14))
        with g.at(56, -118, rot=lerp(0, -34, ease(clamp(cui))) - (12 if phi > .5 else 0)):      # đầu
            for dx, cc in ((9, shade(c, -.3)), (-4, c)):
                with g.at(dx, -12, rot=(-26 if phi > .5 else 0) + 7 * math.sin(g.t * 1.9 + dx) * max(0., math.sin(g.t * .6 + dx))):
                    ob(g, S([(-7, 2), (-7, -14), (1, -31), (8, -14), (7, 2)]), [shade(cc, .1), shade(cc, -.3)], 2.4)
                    if dx < 0:
                        g.poly([(-3, -2), (-3, -13), (1, -23), (4, -13), (3, -2)], '#5a4236', outline=False, smooth=True, shade_k=0)
            hang = 1.4 * math.sin(g.t * 4.3 + key) * (.3 + cui)
            ob(g, S([(20, 24), (44, 44 + hang), (66, 63 + hang), (74, 60 + hang), (68, 46), (44, 24)]), [shade(c, -.1), shade(c, -.42)], 2.4)
            dau = S([(-14, -4), (-6, -18), (14, -20), (34, -8), (58, 26), (78, 50), (82, 62), (72, 68), (58, 58), (34, 38), (10, 28), (-10, 16)])
            ob(g, dau, [shade(c, .28), c, shade(c, -.32)], 3, (20, -20), (24, 50), kind='min', a=.2)
            with g.clip(dau):
                g.poly([(56, 26), (90, 50), (90, 76), (56, 62)], shade(c, -.38), outline=False, smooth=True, shade_k=0, alpha=.75)
                if chan_trang:
                    g.poly([(14, -18), (24, -14), (62, 34), (54, 34)], '#efe7d8', outline=False, shade_k=0)
                g.curve([(6, 26), (22, 20), (26, 4)], 2.6, dk, .5)
            g.ellipse(74, 54, 4, 3, '#1f1612', outline=False, shade_k=0, rot=40)
            mat(g, 22, -2, 5.2, key)
            g.curve([(14, -8), (23, -10), (31, -3)], 2.6, dk)
            ob(g, S([(-8, -16), (4, -28), (16, -22), (24, -6 + 2 * math.sin(g.t * 1.6)), (10, -10)]), [shade(bom, .2), shade(bom, -.2)], 1.8)      # tóc trán
            if cuong and yen:
                for w, q in ((6, '#3a2418'), (3.6, '#8a4a2c')):
                    g.curve([(48, 44), (58, 30), (62, 22)], w, q)
                    g.curve([(50, 40), (26, 14), (2, -12)], w, q)
                ob(g, O(50, 43, 5, 5), ['#e4c47a', '#8f6a2c'], 1.8)
                for w, q in ((5.4, '#3a2418'), (3.2, '#8a4a2c')):
                    g.curve([(48, 46), (10, 58), (-44, 66)] if cui < .5 else [(48, 46), (6, 30), (-40, 22)], w, q)
    if yen == 'yen':
        ob(g, S([(-66, -262), (-60, -218), (-20, -196), (28, -200), (58, -222), (60, -268), (0, -262)]), ['#a8432f', '#6b241b'], 2.8, kind='min', a=.35)
        dash(g, [(-58, -226), (-20, -204), (26, -208), (52, -228)], 3, 7, 6, '#e0b45a', .9, smooth=True)
        net(g, [(4, -204), (6, -170), (2, -144)], 7, '#6b4a2c', 2.4)
        ob(g, S([(-50, -262), (-54, -286), (-44, -296), (-28, -276), (4, -270), (32, -278), (42, -304), (52, -302), (54, -272), (48, -256), (0, -250)]), ['#8a5a34', '#4a2c18'], 2.8, kind='go')
        net(g, [(8, -252), (14, -208), (12, -176)], 5, '#6b4a2c', 2.2)
        g.c.drawPath(O(12, -164, 12, 12), g.stroke_paint('#26211d', 7))
        g.c.drawPath(O(12, -164, 12, 12), g.stroke_paint('#a9a49a', 3.8))
    elif yen == 'sach':
        ob(g, S([(-70, -264), (-60, -226), (0, -214), (56, -224), (62, -268), (0, -264)]), ['#c9a86a', '#8f6f3c'], 2.6, kind='xuoc')
        r = rnd('sách trên ngựa')
        for x0, n in ((-44, 7), (8, 6)):
            y = -210.
            for i in range(n):
                h, w = r.uniform(11, 16), r.uniform(44, 54)
                cc = r.choice(('#7c3a2a', '#3f5a6a', '#8a6a34', '#4f6a48', '#6a3f5a', '#a8783c'))
                x = x0 + r.uniform(-4, 4)
                ob(g, R(x, y - h, w, h, 2), [shade(cc, .22), shade(cc, -.24)], 2.2)
                g.rect(x + w - 6, y - h + 2.4, 7, h - 4.8, '#efe2c2', outline=False, shade_k=0)
                y -= h
            day(g, [(x0 + 22, -206), (x0 + 24, (y - 206) / 2), (x0 + 22, y - 3)], 4.4, '#c2a46a')
        day(g, [(-56, -262), (0, -256), (64, -262)], 5, '#c2a46a')
        net(g, [(4, -210), (6, -172), (2, -144)], 6, '#6b4a2c', 2.2)
    g.c.restore()
    leg(-108, -198, False, st[0], False)
    leg(78, -188, True, st[2], False)


# ================================================================ trâu
def trau(g, di=0., nam=0., cui=0., c='#5f5a57', key=0, thung=True):
    """Trâu đầm lầy Bắc Bộ, vai cao 252. nam: 0..1 nằm nhai lại; cui: 0..1 cúi đầu gặm; thung: dây sẹo mũi. Lưng ngồi được ở y≈-246 (đứng), -146 (nằm)."""
    br = 2.2 * math.sin(g.t * 1.2 + key)
    A, up, k = 32., 16., di / (64 / .62)
    st = [nhip(k + q, A, up) if di and nam < .1 else (0., 0.) for q in (0., .5, .25, .75)]
    e = ease(clamp(nam))
    ha = 90 * e
    dk = shade(c, -.5)
    contact(g, 6, 2, 172 + 14 * e, 11, .44)

    def leg(x, y, front, s, far):
        cc = shade(c, -.36) if far else shade(c, -.06)
        if e > .55:                                                                # gập dưới thân
            q = 10 if far else 0
            if front:
                p, m = S([(x - 34, -38 - q), (x - 8, -52 - q), (x + 26, -40 - q), (x + 50, -22 - q), (x + 44, -6 - q * .5), (x + 10, -2 - q * .5), (x - 18, -6 - q * .5)]), (x - 20, -10 - q * .5)
            else:
                p, m = S([(x - 34, -30 - q), (x - 20, -62 - q), (x + 22, -62 - q), (x + 60, -36 - q), (x + 70, -14 - q), (x + 44, -2 - q * .5), (x - 8, -2 - q * .5)]), (x + 60, -8 - q * .5)
            ob(g, p, [shade(cc, .12), shade(cc, -.24)], 2.8)
            ob(g, R(m[0] - 13, m[1] - 9, 27, 17, 6), ['#3a322c', '#1f1a17'], 2.2)
            return
        fx, fy = x + s[0] + (2 if front else -8), -12 - s[1]
        _, f = chan(g, (x, y + ha), (fx, fy), 64 if front else 78, 63 if front else 58, 1 if front else -1, 46 if front else 62, 20, cc, w=2.8)
        ob(g, L([(f[0] - 13, f[1] - 5), (f[0] + 12, f[1] - 5), (f[0] + 17, f[1] + 12), (f[0] - 14, f[1] + 12)]), ['#3a322c', '#1f1a17'], 2.2)

    leg(-92, -140, False, st[1], True)
    leg(88, -134, True, st[3], True)
    g.c.save()
    g.c.translate(0, ha + (-1.6 * abs(math.sin(TAU * k * 2)) if di else 0))
    sw = 10 * math.sin(g.t * 1.1 + key) + 4 * math.sin(g.t * 2.9)
    day_ = 1 - .45 * e
    net(g, [(-140, -206), (-158, -176), (-160 + sw * .4, -138 * day_ - 20), (-156 + sw, -92 - 50 * e)], 7, c, 3)
    ob(g, S([(-157 + sw, -100 - 50 * e), (-168 + sw * 1.1, -76 - 52 * e), (-157 + sw * 1.2, -52 - 56 * e), (-147 + sw, -78 - 52 * e)]), ['#3a322c', '#1f1a17'], 2.2)
    than = S([(-146, -176), (-144, -214), (-112, -236), (-64, -232), (-10, -224), (44, -238), (84, -250), (116, -232), (132, -190), (120, -140), (86, -108), (26, -92 + br * 1.4), (-44, -88 + br * 1.4), (-100, -104), (-134, -136)])
    nod = 1.8 * math.sin(g.t * .7 + key) + (2 * math.sin(TAU * k * 2) if di else 0.)
    goc = nod + 46 * ease(clamp(cui)) * (1 - e)
    co = S([(-40, -44), (0, -50), (44, -42), (72, -22), (74, 10), (52, 34), (22, 52), (-14, 58), (-44, 40)])
    than = ghep(than, co, 104, -194, goc)
    ob(g, than, [shade(c, .32), c, shade(c, -.44)], 3.4, (0, -250), (0, -86), kind='min', a=.35)
    with g.clip(than):
        g.curve([(-100, -220), (-118, -172), (-98, -118)], 4, dk, .5)
        g.curve([(84, -234), (62, -180), (78, -116)], 4, dk, .5)
        for q in (-20, 2, 24):
            g.curve([(q, -196), (q + 7, -160), (q, -122)], 3, dk, .28)
        r = rnd('bùn trâu')
        for _ in range(9):
            soft(g, O(r.uniform(-130, 110), r.uniform(-116, -92), r.uniform(10, 24), r.uniform(5, 10)), '#a58a5c', .5, 4)
        soft(g, O(-60, -226, 60, 9), '#ffffff', .16, 7)
    # cổ thấp đưa ra trước, đầu ngang
    with g.at(104, -194, rot=goc):
        g.curve([(20, 48), (34, 24), (52, 14)], 7, '#cfc6b6', .8)                    # vệt trắng dưới họng
        nhai = 2.4 * math.sin(g.t * 3.6 + key)
        # sừng xa, tai xa
        ob(g, tube([(72, -40), (62, -66), (34, -92), (0, -108), (-30, -132)], 19, 3), ['#6d655c', '#4a433c'], 2.4)
        ob(g, S([(74, 22), (100, 42 + nhai), (128, 58 + nhai), (142, 58 + nhai), (140, 44), (110, 20)]), [shade(c, -.12), shade(c, -.44)], 2.6)
        dau = S([(48, -30), (68, -44), (94, -40), (118, -8), (142, 20), (152, 36), (150, 52), (134, 58), (108, 44), (76, 32), (50, 14)])
        ob(g, dau, [shade(c, .32), c, shade(c, -.34)], 3, (80, -44), (90, 56), kind='min', a=.35)
        ob(g, S([(134, 14), (150, 28), (156, 44), (146, 57), (130, 54), (124, 34)]), ['#4d4744', '#2a2523'], 2.4)
        g.ellipse(146, 36, 5, 3.8, '#0f0c0b', outline=False, shade_k=0, rot=36)
        g.ellipse(138, 26, 6, 2.4, '#9a928b', outline=False, shade_k=0, rot=40, alpha=.6)
        mat(g, 92, -10, 6, key, lerp(chop(g, key), .5, .6 * e))
        g.curve([(80, -19), (92, -22), (103, -13)], 3.2, dk)
        with g.at(62, -20, rot=8 * math.sin(g.t * 1.7 + key) * max(0., math.sin(g.t * .5 + key))):
            ob(g, S([(6, -8), (-16, -14), (-40, -4), (-46, 8), (-24, 12), (4, 8)]), [shade(c, .12), shade(c, -.32)], 2.6)
            g.poly([(-4, 0), (-20, -4), (-36, 4), (-18, 7)], '#a08478', outline=False, smooth=True, shade_k=0)
        sung = [(76, -36), (50, -54), (12, -62), (-28, -62), (-62, -78), (-82, -108)]      # sừng dày vắt ra sau, ngọn cong lên
        ob(g, tube(sung, 30, 4), ['#8b8379', '#5b534b', '#39332d'], 2.8, (0, -84), (0, -40))
        for i in range(7):
            u = i / 7
            a, b = sung[int(u * 5)], sung[int(u * 5) + 1]
            f = u * 5 % 1
            x, y = lerp(a[0], b[0], f), lerp(a[1], b[1], f)
            t = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2
            z = lerp(13.5, 3, u)
            g.line([(x - z * math.cos(t), y - z * math.sin(t)), (x + z * math.cos(t), y + z * math.sin(t))], 2, '#2f2924', .55)
        if thung:
            day(g, [(140, 46), (120, 70), (70, 62), (20, 54), (-30, 24)], 4, '#b59a5e')
            g.c.drawPath(O(143, 44, 5, 6), g.stroke_paint('#b59a5e', 3))
    g.c.restore()
    leg(-112, -142, False, st[0], False)
    leg(72, -134, True, st[2], False)


# ================================================================ chó, mèo
def _van(g, path, c, key, n, x0, x1, y0, y1, w=4, a=.8, cong=5):
    """Vằn dọc thân thú."""
    r = rnd(key)
    with g.clip(path):
        for i in range(n):
            x = lerp(x0, x1, (i + .5) / n) + r.uniform(-3, 3)
            g.curve([(x, y0), (x + r.uniform(-cong, cong), (y0 + y1) / 2), (x + r.uniform(-cong, cong), lerp(y0, y1, r.uniform(.6, 1)))], w * r.uniform(.6, 1.2), c, a)


def cho_ta(g, the='dung', di=0., chay=0., vay=.7, nghe=0., sua=0., c='#a9743f', van='#3a281c', key=0):
    """Chó ta lông vện, vai cao 104, đuôi cong lưỡi liềm. the: 'dung' (đi, chạy theo di), 'ngoi', 'nam' (cuộn tròn ngủ). vay: 0..1 vẫy đuôi; nghe: nghiêng đầu −1..1; sua: 0..1 há miệng sủa."""
    bung = '#e6c79a'
    br = 1.1 * math.sin(g.t * (2.2 if the != 'nam' else 1.1) + key)
    if the == 'nam':
        contact(g, 0, 2, 82, 8, .42)
        p = S([(-76, -8), (-80, -30), (-60, -50 - br * 1.4), (-20, -58 - br * 1.6), (26, -52 - br), (62, -34), (72, -14), (60, -1), (0, 2), (-56, 1)])
        ob(g, p, [shade(c, .24), c, shade(c, -.36)], 2.8, kind='min')
        _van(g, p, van, 'vện nằm', 15, -72, 62, -60, 0, 5)
        ob(g, tube([(-66, -10), (-30, -6), (18, -8), (48, -10)], 15, 8), [shade(c, .1), shade(c, -.3)], 2.4)      # đuôi vòng ra trước
        with g.at(46, -22):
            ob(g, S([(-26, -14), (-12, -28), (10, -28), (30, -14), (48, -4), (50, 6), (34, 13), (0, 15), (-24, 8)]), [shade(c, .26), c, shade(c, -.28)], 2.6, kind='min')
            ob(g, S([(26, -12), (46, -5), (51, 4), (38, 12), (22, 10)]), ['#4a382c', '#2a1e17'], 1.8)
            ob(g, S([(-14, -24), (-26, -20), (-30, -2), (-18, 2), (-6, -16)]), [shade(c, -.2), shade(c, -.44)], 2.2)
            g.ellipse(48, -3, 4.4, 3.4, '#17110f', outline=False, shade_k=0)
            g.curve([(8, -8), (14, -5), (20, -8)], 2.6, '#1f1612')
        return
    A, up, tua, ph = (46., 26., .40, (.08, 0., .55, .47)) if chay > .5 else (17., 10., .60, (0., .5, .25, .75))
    k = di / (2 * A / tua)
    st = [nhip(k + q, A, up, tua) if di and the == 'dung' else (0., 0.) for q in ph]
    nhun = (-6 * math.sin(TAU * (k + .1)) if chay > .5 else -1.2 * abs(math.sin(TAU * 2 * k))) if di else 0.
    ngoi = the == 'ngoi'
    contact(g, 0, 2, 60 if ngoi else 74, 7, .42)

    def leg(x, y, front, s, far):
        cc = shade(c, -.34) if far else shade(c, -.02)
        fx, fy = x + s[0] + (2 if front else -6), -6 - s[1]
        z = 7 if chay > .5 and di else 0
        _, f = chan(g, (x, y + nhun), (fx, fy), 29.5 + z if front else 37 + z, 29 + z if front else 30 + z, 1 if front else -1, 19 if front else 29, 9.4, cc, w=2.3)
        ob(g, S([(f[0] - 7, f[1] + 5), (f[0] - 5, f[1] - 4), (f[0] + 6, f[1] - 4), (f[0] + 13, f[1] + 3), (f[0] + 11, f[1] + 6)]), [shade(bung if not far else cc, .1), shade(bung if not far else cc, -.24)], 1.8)

    def dau(x, y):
        with g.at(x, y, rot=12 * nghe + 1.5 * math.sin(g.t * 1.1 + key) - 12 * sua):
            ob(g, S([(7, -20), (12, -39), (21, -29), (22, -16)]), [shade(c, -.2), shade(c, -.44)], 2.2)
            if sua > .05:
                ob(g, S([(16, 4), (40, 8 + 13 * sua), (46, 10 + 14 * sua), (42, 3), (24, -4)]), ['#8c3f3a', '#5a2420'], 2)
            p = S([(-20, 6), (-18, -14), (-4, -26), (14, -24), (26, -13), (46, -7), (52, 0), (46, 8), (26, 10), (8, 16), (-10, 18)])
            ob(g, p, [shade(c, .28), c, shade(c, -.26)], 2.6, kind='min')
            _van(g, p, van, 'vện đầu', 5, -18, 14, -26, 6, 3.4)
            ob(g, S([(26, -10), (44, -7), (52, 0), (46, 8), (28, 9), (24, 0)]), ['#4d3a2d', '#2c2019'], 1.8)
            g.ellipse(50, -3, 4.6, 3.8, '#15100e', outline=False, shade_k=0)
            mat(g, 16, -9, 4, key)
            with g.at(-4, -20, rot=6 * math.sin(g.t * 2.3 + key) * max(0., math.sin(g.t * .7))):
                ob(g, S([(-10, 5), (-8, -14), (-1, -21), (9, -9), (11, 4)]), [shade(c, .1), shade(c, -.32)], 2.3)
                g.poly([(-4, 1), (-3, -10), (0, -14), (5, -5), (5, 1)], '#8a5a4a', outline=False, smooth=True, shade_k=0)

    w = vay * 13 * math.sin(g.t * 11)
    if ngoi:
        ob(g, tube([(-40, -10), (-66, -14), (-86 + w * .6, -34), (-82 + w, -56)], 13, 5), [shade(c, .16), shade(c, -.3)], 2.4)
        leg(38, -62, True, (-2, 0), True)
        p = S([(-50, -4), (-54, -34), (-34, -66), (-2, -96), (24, -110), (44, -92), (44, -62), (30, -34), (14, -8), (-14, 1)])
        ob(g, p, [shade(c, .26), c, shade(c, -.36)], 2.8, kind='min')
        _van(g, p, van, 'vện ngồi', 10, -48, 34, -104, 0, 4.4)
        ob(g, S([(28, -96), (44, -86), (42, -52), (32, -40), (28, -66)]), [shade(bung, .1), shade(bung, -.2)], 1.6)
        q = S([(-48, -4), (-46, -32), (-24, -44), (0, -30), (4, -8), (22, -5), (22, 5), (-30, 5)])
        ob(g, q, [shade(c, .14), shade(c, -.28)], 2.5, kind='min')
        _van(g, q, van, 'vện đùi', 5, -42, -4, -42, -10, 4)
        leg(28, -62, True, (-2, 0), False)
        dau(34, -112)
        return
    leg(-44, -66, False, st[1], True)
    leg(46, -62, True, st[3], True)
    g.c.save()
    g.c.translate(0, nhun)
    ob(g, tube([(-60, -92), (-82, -104), (-92 + w * .5, -128), (-74 + w, -146)] if chay < .5 else [(-60, -92), (-92, -100 + w * .3), (-124, -92 + w)], 13, 5), [shade(c, .16), shade(c, -.3)], 2.4)
    p = S([(-66, -74), (-64, -98), (-40, -106), (0, -101), (42, -108), (62, -94), (64, -68), (42, -50), (8, -52 + br), (-30, -60), (-56, -58)])
    p = hop_op(p, S([(36, -102), (58, -124), (80, -122), (80, -98), (68, -74), (46, -66), (30, -80)]))      # cổ liền thân
    ob(g, p, [shade(c, .26), c, shade(c, -.36)], 2.8, (0, -124), (0, -50), kind='min')
    _van(g, p, van, 'vện thân', 15, -62, 74, -128, -58, 4.6)
    dau(76, -128)
    g.c.restore()
    leg(-54, -68, False, st[0], False)
    leg(38, -62, True, st[2], False)


def meo_muop(g, the='ngoi', di=0., duoi=.6, keu=0., nguoc=0., c='#a89878', van='#4a4034', key=0):
    """Mèo mướp phóng 1,35 lần, vai cao chừng 72. the: 'ngoi', 'di' (di âm là đi lùi), 'nam' (cuộn trên chiếu). duoi: 0..1 đuôi ve vẩy; keu: 0..1 há miệng kêu."""
    bung = '#ece2cc'
    br = .9 * math.sin(g.t * (1.9 if the != 'nam' else 1.) + key)
    w = duoi * 10 * math.sin(g.t * 1.7 + key)

    def dau(x, y, mo=None, rot=0.):
        """Đầu quay ba phần tư về người xem."""
        with g.at(x, y, rot=rot + 1.6 * math.sin(g.t * .9 + key)):
            for s, xx in ((1, 15), (-1, -11)):
                with g.at(xx, -17, rot=s * 10 + 5 * math.sin(g.t * 2.4 + s) * max(0., math.sin(g.t * .8 + s))):
                    ob(g, L([(-9, 6), (s * 3, -17), (9, 6)]), [shade(c, .08), shade(c, -.28)], 2.2)
                    g.poly([(-4, 4), (s * 2, -9), (5, 4)], '#c98f80', outline=False, shade_k=0)
            p = S([(-24, 2), (-22, -14), (-9, -23), (12, -23), (26, -13), (28, 3), (18, 16), (2, 20), (-14, 16)])
            ob(g, p, [shade(c, .28), c, shade(c, -.2)], 2.5, kind='min')
            with g.clip(p):
                for q in (-5, 2, 9):                                              # vằn chữ M trên trán
                    g.line([(q, -24), (q + .8, -13)], 3, van, .9)
                for s, xx in ((-1, -24), (1, 28)):
                    for z in (0, 7):
                        g.curve([(xx, -2 + z), (xx - s * 9, 0 + z)], 2.6, van, .85)
            ob(g, S([(-7, 6), (3, 1), (14, 6), (13, 15), (3, 18), (-6, 15)]), [shade(bung, .2), shade(bung, -.08)], 1.2)
            m = chop(g, key, .19) if mo is None else mo
            for xx in (-8, 14):
                if m > .3:
                    g.ellipse(xx, -3, 5, 5 * m, '#c9b14a', width=1.6, shade_k=0)
                    g.ellipse(xx, -3, 1.9, 4.4 * m, '#15120f', outline=False, shade_k=0)
                else:
                    g.curve([(xx - 5, -3), (xx, -.6), (xx + 5, -3)], 2.2, '#2a221b')
            g.poly([(0, 4), (6, 4), (3, 7.6)], '#b56a5c', outline=False, shade_k=0)
            if keu > .05:
                g.ellipse(3, 12, 4, 1 + 4.4 * keu, '#7a3430', width=1.3, shade_k=0)
            else:
                g.curve([(-3, 11), (0, 12), (3, 9.6), (6, 12), (9, 11)], 1.5, '#4a3a30')
            for s in (-1, 1):
                for z in (-2, 2):
                    g.line([(3 + s * 8, 8 + z * .5), (3 + s * 28, 6 + z * 2.4)], 1.1, '#f4efe2', .85)

    if the == 'nam':
        contact(g, 0, 2, 66, 7, .4)
        p = S([(-58, -8), (-60, -28), (-42, -45 - br * 1.5), (-8, -50 - br * 1.6), (28, -44 - br), (52, -26), (56, -8), (40, 1), (-40, 1)])
        ob(g, p, [shade(c, .26), c, shade(c, -.32)], 2.7, kind='min')
        _van(g, p, van, 'mướp nằm', 11, -54, 44, -54, -8, 5)
        dau(38, -24, 0.)
        q = tube([(-54, -12), (-28, -4), (10, -5), (34 + w * .2, -7)], 14, 9)
        ob(g, q, [shade(c, .16), shade(c, -.24)], 2.3)
        with g.clip(q):
            for i in range(6):
                g.line([(-46 + i * 15, -18), (-43 + i * 15, 4)], 5, van, .85)
        return
    if the == 'ngoi':
        contact(g, -2, 2, 44, 7, .42)
        q = tube([(-28, -8), (-52, -6), (-68, -16), (-70 + w * .4, -40), (-58 + w, -58)], 12, 7)
        ob(g, q, [shade(c, .16), shade(c, -.26)], 2.4)
        with g.clip(q):
            for i in range(7):
                a = i / 7
                g.line([(-34 - 34 * a, -22 - 10 * a), (-36 - 42 * a, 2 - 34 * a)], 4.4, van, .8)
        p = S([(-38, -2), (-40, -26), (-26, -56), (-6, -76 - br), (14, -78 - br), (26, -60), (28, -30), (24, -4), (0, 3)])
        ob(g, p, [shade(c, .24), c, shade(c, -.32)], 2.7, kind='min')
        _van(g, p, van, 'mướp ngồi', 8, -38, 12, -78, -4, 4.6)
        ob(g, S([(6, -70), (24, -62), (26, -32), (16, -20), (6, -42)]), [shade(bung, .16), shade(bung, -.12)], 1.5)
        for x in (24, 12):
            ob(g, tube([(x - 4, -40), (x, -20), (x + 2, -5)], 13, 9), [shade(c, .2), shade(c, -.2)], 2.2)
            ob(g, S([(x - 6, 3), (x - 5, -5), (x + 5, -6), (x + 12, -1), (x + 10, 3)]), [shade(bung, .2), shade(bung, -.16)], 1.7)
        ob(g, S([(-36, -2), (-34, -22), (-16, -28), (0, -16), (2, -4), (10, -3), (10, 4), (-26, 4)]), [shade(c, .14), shade(c, -.24)], 2.3, kind='min')
        dau(18, -92)
        return
    A, up, tua = 13., 7., .62
    k = di / (2 * A / tua)
    st = [nhip(k + q, A, up, tua) if di else (0., 0.) for q in (0., .5, .25, .75)]
    contact(g, 0, 2, 56, 6, .4)

    def leg(x, y, front, s, far):
        cc = shade(c, -.32) if far else c
        _, f = chan(g, (x, y), (x + s[0], -4 - s[1]), 21 if front else 25, 21 if front else 21, 1 if front else -1, 15 if front else 22, 9, cc, w=2.1)
        ob(g, S([(f[0] - 6, f[1] + 4), (f[0] - 4, f[1] - 3), (f[0] + 5, f[1] - 3), (f[0] + 10, f[1] + 2), (f[0] + 8, f[1] + 4)]), [shade(bung if not far else cc, .1), shade(bung if not far else cc, -.2)], 1.6)
    leg(-30, -44, False, st[1], True)
    leg(32, -42, True, st[3], True)
    q = tube([(-46, -62), (-66, -74), (-74 + w * .4, -100), (-62 + w, -124)], 11, 7)
    ob(g, q, [shade(c, .16), shade(c, -.26)], 2.3)
    with g.clip(q):
        for i in range(6):
            g.line([(-88, -70 - i * 10), (-46, -66 - i * 10)], 4, van, .8)
    p = S([(-50, -52), (-48, -68), (-26, -73), (6, -69), (34, -74), (48, -62), (48, -44), (26, -36 + br), (-14, -36 + br), (-42, -40)])
    ob(g, p, [shade(c, .24), c, shade(c, -.32)], 2.6, kind='min')
    _van(g, p, van, 'mướp đi', 11, -48, 40, -76, -42, 4.4)
    dau(54, -80)
    leg(-38, -46, False, st[0], False)
    leg(24, -42, True, st[2], False)


# ================================================================ lợn
def lon(g, di=0., ui=0., c='#c08a78', dom='#4a3f3b', key=0):
    """Lợn nhà lưng gồ, mõm dài, lông bờm dựng; vai cao 148. ui: 0..1 chúi mõm ủi đất, đầu hất nhịp."""
    br = 1.8 * math.sin(g.t * 1.9 + key)
    A, up, k = 20., 10., di / (40 / .62)
    st = [nhip(k + q, A, up) if di else (0., 0.) for q in (0., .5, .25, .75)]
    dk = shade(c, -.5)
    contact(g, 0, 2, 124, 9, .44)

    def leg(x, y, front, s, far):
        cc = shade(c, -.34) if far else shade(c, -.06)
        _, f = chan(g, (x, y), (x + s[0], -9 - s[1]), 35 if front else 41, 34 if front else 33, 1 if front else -1, 34 if front else 42, 14, cc, w=2.5)
        ob(g, L([(f[0] - 8, f[1] - 4), (f[0] + 7, f[1] - 4), (f[0] + 10, f[1] + 9), (f[0] - 8, f[1] + 9)]), ['#4a3f3b', '#241e1c'], 1.9)
    leg(-74, -76, False, st[1], True)
    leg(66, -74, True, st[3], True)
    sw = 4 * math.sin(g.t * 4.1)
    net(g, [(-112, -112), (-126, -118), (-130 + sw, -106), (-120 + sw, -102), (-122, -114), (-136 + sw, -92)], 4.6, c, 2.4)
    than = S([(-116, -92), (-112, -122), (-82, -142), (-30, -152), (28, -150), (70, -136), (92, -108), (84, -70), (44, -50 + br), (-20, -44 + br), (-78, -54), (-108, -68)])
    r = rnd('lông bờm')
    for i in range(24):                                                            # lông gáy dựng, vẽ sau lưng
        x = lerp(-66, 74, i / 23)
        y = -146 - 6 * math.sin(math.pi * i / 23)
        g.line([(x, y + 6), (x - 5 + r.uniform(-3, 3), y - r.uniform(7, 15))], 3, dom, .95)
    hat_ = 7 * math.sin(g.t * 6.5) * ui
    goc = 48 * ease(clamp(ui)) + hat_ + 2 * math.sin(g.t * 1.1)
    than = ghep(than, S([(-34, -32), (0, -38), (24, -28), (30, 0), (22, 30), (-6, 36), (-34, 24)]), 76, -104, goc)
    ob(g, than, [shade(c, .28), c, shade(c, -.38)], 3.2, (0, -152), (0, -44), kind='min', a=.35)
    with g.clip(than):
        for x, y, a, b in ((-60, -118, 34, 24), (18, -76, 26, 17), (-14, -140, 22, 12)):
            fill(g, O(x, y, a, b, 14), [(dom, .85), (dom, .7)], blur=2)
        g.curve([(52, -138), (40, -100), (54, -62)], 3.4, dk, .4)
        for i in range(16):
            x, y = r.uniform(-100, 70), r.uniform(-140, -64)
            g.line([(x, y), (x - 6, y + 7)], 1.6, dk, .4)
    with g.at(76, -104, rot=goc):
        ob(g, S([(2, -24), (-2, -44), (14, -52), (24, -34), (22, -18)]), [shade(c, -.2), shade(c, -.42)], 2.2)
        ob(g, S([(20, 26), (48, 32), (74, 34), (78, 27), (56, 16)]), [shade(c, -.14), shade(c, -.42)], 2.2)
        p = S([(-8, -34), (10, -36), (28, -26), (52, -4), (82, 8), (88, 20), (82, 30), (56, 26), (30, 31), (12, 34), (-4, 26), (-14, -4)])
        ob(g, p, [shade(c, .3), c, shade(c, -.3)], 2.9, (0, -38), (0, 36), kind='min', a=.35)
        for q in (56, 64, 72):
            g.curve([(q, -1 + (q - 56) * .3), (q + 3, 8), (q + 1, 16)], 1.8, dk, .6)
        ob(g, O(86, 19, 6, 11.5, -8), ['#e0a896', '#b57a68'], 2.2)
        for q in (14.6, 23):
            g.ellipse(87.5, q, 1.8, 2.4, '#3a2420', outline=False, shade_k=0)
        mat(g, 30, -8, 4, key)
        with g.at(8, -26, rot=10 * math.sin(g.t * 2 + key) * max(0., math.sin(g.t * .7))):
            ob(g, S([(-10, 0), (-4, -22), (14, -28), (32, -10), (30, 4), (12, 2)]), [shade(c, .14), shade(c, -.3)], 2.4)
    leg(-88, -78, False, st[0], False)
    leg(50, -74, True, st[2], False)


# ================================================================ bò
def bo_vang(g, di=0., nam=0., cui=0., tho='', c='#c98f4c', key=0, u=.6, mui=True):
    """Bò vàng Á Đông, vai cao 226, u vai thấp, yếm rủ, sừng ngắn. nam: 0..1 nằm; cui: 0..1 gặm; tho: '' hoặc 'bao' thồ hai bao tải."""
    br = 1.8 * math.sin(g.t * 1.4 + key)
    A, up, k = 30., 15., di / (60 / .62)
    st = [nhip(k + q, A, up) if di and nam < .1 else (0., 0.) for q in (0., .5, .25, .75)]
    e = ease(clamp(nam))
    ha = 92 * e
    dk = shade(c, -.5)
    contact(g, 4, 2, 150 + 12 * e, 10, .43)

    def leg(x, y, front, s, far):
        cc = shade(c, -.34) if far else shade(c, -.04)
        if e > .55:
            q = 9 if far else 0
            if front:
                p, m = S([(x - 30, -32 - q), (x - 8, -46 - q), (x + 22, -36 - q), (x + 46, -20 - q), (x + 40, -5 - q * .5), (x + 8, -2 - q * .5), (x - 16, -5 - q * .5)]), (x - 17, -9 - q * .5)
            else:
                p, m = S([(x - 30, -28 - q), (x - 18, -56 - q), (x + 20, -56 - q), (x + 54, -32 - q), (x + 62, -13 - q), (x + 40, -2 - q * .5), (x - 8, -2 - q * .5)]), (x + 54, -8 - q * .5)
            ob(g, p, [shade(cc, .12), shade(cc, -.24)], 2.7)
            ob(g, R(m[0] - 11, m[1] - 8, 24, 15, 5), ['#4a3a2c', '#241b14'], 2.)
            return
        fx, fy = x + s[0] + (2 if front else -8), -10 - s[1]
        _, f = chan(g, (x, y + ha), (fx, fy), 61 if front else 74, 60 if front else 56, 1 if front else -1, 36 if front else 52, 14, cc, w=2.7)
        ob(g, tube([(f[0], f[1] - 22), (f[0], f[1] - 5)], 15, 15), ['#efe2c8', '#c4ae88'], 1.6)
        ob(g, L([(f[0] - 9, f[1] - 5), (f[0] + 9, f[1] - 5), (f[0] + 13, f[1] + 10), (f[0] - 10, f[1] + 10)]), ['#4a3a2c', '#241b14'], 2.1)

    leg(-84, -130, False, st[1], True)
    leg(80, -124, True, st[3], True)
    g.c.save()
    g.c.translate(0, ha + (-1.6 * abs(math.sin(TAU * k * 2)) if di else 0))
    sw = 11 * math.sin(g.t * 1.2 + key) + 4 * math.sin(g.t * 2.7)
    q_ = 1 - .5 * e
    net(g, [(-126, -196), (-142, -170), (-143 + sw * .4, -130 * q_ - 24), (-138 + sw, -84 - 50 * e)], 6, c, 2.8)
    ob(g, S([(-139 + sw, -92 - 50 * e), (-151 + sw * 1.1, -66 - 52 * e), (-140 + sw * 1.2, -40 - 56 * e), (-129 + sw, -70 - 52 * e)]), ['#3a2c22', '#1f1712'], 2.1)
    than = S([(-130, -166), (-130, -198), (-104, -210), (-50, -204), (10, -202), (40, -206 - 10 * u), (62, -218 - 12 * u), (90, -212), (112, -186), (112, -140), (86, -108), (30, -94 + br * 1.3), (-36, -92 + br * 1.3), (-90, -106), (-120, -132)])
    nod = 1.8 * math.sin(g.t * .8 + key) + (2.4 * math.sin(TAU * k * 2) if di else 0.)
    goc = nod + 74 * ease(clamp(cui)) * (1 - e)
    co = S([(-40, -34), (-8, -46), (22, -62), (44, -62), (56, -40), (46, -6), (34, 32), (20, 58), (-2, 66), (-30, 48)])      # cổ có yếm rủ
    than = ghep(than, co, 96, -172, goc)
    ob(g, than, [shade(c, .32), c, shade(c, -.42)], 3.2, (0, -236), (0, -90), kind='min', a=.25)
    with g.clip(than):
        g.curve([(-88, -198), (-104, -160), (-86, -114)], 3.6, dk, .45)
        g.curve([(74, -204), (54, -160), (70, -114)], 3.6, dk, .45)
        for q in (-30, -10, 10):
            g.curve([(q, -178), (q + 6, -146), (q, -116)], 2.6, dk, .25)
        soft(g, L([(-110, -86), (90, -86), (70, -104), (-90, -106)]), '#fff0d0', .5, 7)
        soft(g, O(-50, -204, 60, 8), '#ffffff', .2, 6)
    with g.at(96, -172, rot=goc):
        for q in (0, 9):
            g.curve([(8 + q, 44 - q * 2), (22 + q, 14), (32 + q * .6, -14)], 2.4, dk, .4)
        nhai = 2.2 * math.sin(g.t * 3.5 + key)
        with g.at(44, -56, rot=lerp(0, -22, ease(clamp(cui)) * (1 - e))):
            ob(g, tube([(14, -18), (24, -34), (22, -54)], 12, 3), ['#cbbfa4', '#7d6f58'], 2.2)      # sừng xa
            ob(g, S([(26, 18), (46, 34 + nhai), (68, 46 + nhai), (78, 42 + nhai), (72, 30), (48, 14)]), [shade(c, -.12), shade(c, -.42)], 2.4)
            p = S([(-10, -4), (-4, -20), (16, -24), (32, -14), (54, 12), (76, 28), (84, 40), (76, 50), (58, 44), (32, 32), (8, 22), (-8, 12)])
            ob(g, p, [shade(c, .34), c, shade(c, -.3)], 2.8, (10, -24), (20, 44), kind='min', a=.25)
            with g.clip(p):
                g.poly([(58, 12), (92, 24), (92, 60), (62, 48)], '#f3e4c6', outline=False, smooth=True, shade_k=0, alpha=.95)      # mõm trắng
            ob(g, S([(74, 26), (84, 34), (85, 44), (76, 49), (69, 40)]), ['#5a4438', '#33251e'], 1.9)
            g.ellipse(79, 37, 3.6, 2.8, '#150f0c', outline=False, shade_k=0, rot=40)
            mat(g, 26, -3, 5, key, lerp(chop(g, key), .5, .6 * e))
            g.curve([(17, -10), (27, -12), (36, -4)], 2.6, dk)
            with g.at(-2, -10, rot=9 * math.sin(g.t * 1.8 + key) * max(0., math.sin(g.t * .55 + key))):
                ob(g, S([(6, -6), (-12, -12), (-32, -6), (-38, 4), (-20, 9), (4, 8)]), [shade(c, .14), shade(c, -.3)], 2.3)
                g.poly([(-4, 0), (-16, -4), (-30, 2), (-14, 5)], '#d9a890', outline=False, smooth=True, shade_k=0)
            sg = [(8, -18), (6, -38), (18, -54), (34, -60)]
            ob(g, tube(sg, 15, 3), ['#e4d9bd', '#a4957a', '#5f5444'], 2.4, (0, -60), (0, -16))
            if mui:
                day(g, [(80, 38), (56, 56), (14, 50), (-24, 34)], 3.6, '#b59a5e')
                g.c.drawPath(O(82, 36, 4, 5), g.stroke_paint('#b59a5e', 2.8))
    if tho == 'bao':
        ob(g, S([(-58, -206), (-50, -176), (0, -166), (44, -176), (50, -210), (0, -206)]), ['#a8432f', '#6b241b'], 2.5, kind='xuoc')
        for x in (-28, 26):
            p = S([(x - 30, -204), (x - 32, -150), (x - 22, -122), (x + 20, -122), (x + 31, -150), (x + 28, -204), (x, -212)])
            ob(g, p, ['#d3b680', '#a5854e'], 2.6, kind='xuoc', a=.4)
            nep(g, [(x - 14, -196), (x - 18, -164), (x - 10, -132)], 3, '#b79a68')
            net(g, [(x - 6, -214), (x, -222), (x + 7, -214)], 6, '#b79a68', 2.2)
        day(g, [(-64, -186), (-28, -176), (0, -186), (26, -176), (58, -188)], 4.4, '#8f6f3c')
        net(g, [(-2, -124), (0, -108), (-4, -94)], 6, '#6b4a2c', 2)
    g.c.restore()
    leg(-100, -132, False, st[0], False)
    leg(66, -124, True, st[2], False)


# ================================================================ chim
def chim(g, loai='qua', bay=0., di=0., mo_=0., cui=0., key=0, bong=True):
    """Chim nhìn ngang, đầu về +x, gốc ở bàn chân (khi đậu) hoặc giữa thân (khi bay = 1). loai: 'qua' quạ, 'cau' bồ câu, 'se' chim sẻ, 'dieu' diều hâu. mo_: 0..1 há mỏ; cui: 0..1 cúi mổ; di: quãng nhảy (px)."""
    c, bung, canh_c, mo_c, s = {'qua': ('#33353f', '#3d404b', '#262831', '#4a4a50', 1.), 'cau': ('#8f9cae', '#b8c0cb', '#74829a', '#c9a08a', .88),
                                'se': ('#a87848', '#e6d6b8', '#7a5230', '#5a4a3a', .56), 'dieu': ('#8a6240', '#d9bd92', '#6b4a2e', '#e0b04a', 1.25)}[loai]
    v = ease(clamp(bay))
    if loai == 'dieu' and v > .5:                                                  # lượn: nhìn từ phía trước, hai cánh dang
        with g.at(0, 0, rot=7 * math.sin(g.t * .7 + key), scale=1.25):
            ob(g, S([(-14, 14), (-24, 52), (-10, 58), (0, 54), (10, 58), (24, 52), (14, 14)]), [shade(canh_c, .1), shade(canh_c, -.3)], 2.2)
            for q in (-9, 0, 9):
                g.line([(q * .6, 24), (q * 1.4, 50)], 1.8, shade(canh_c, .4), .6)
            for k in (-1, 1):
                z = 5 * math.sin(g.t * 1.6 + key)
                p = S([(k * 6, -12), (k * 40, -30 - z * .4), (k * 82, -34 - z), (k * 122, -26 - z * 1.8), (k * 140, -10 - z * 2), (k * 118, -8 - z * 1.6), (k * 124, 4 - z * 1.6), (k * 98, 2 - z), (k * 96, 14 - z), (k * 66, 12 - z * .6), (k * 36, 18), (k * 8, 14)])
                ob(g, p, [shade(canh_c, .22), canh_c, shade(canh_c, -.2)], 2.4)
                with g.clip(p):
                    g.curve([(k * 10, -2), (k * 52, -12 - z * .6), (k * 104, -12 - z * 1.5)], 9, bung, .5)
                    for q in range(5):
                        g.line([(k * (44 + q * 16), -4 - z), (k * (54 + q * 17), 16 - z)], 1.8, shade(canh_c, -.55), .6)
            ob(g, S([(-13, -14), (0, -22), (13, -14), (14, 8), (0, 26), (-14, 8)]), [shade(bung, .16), shade(bung, -.24)], 2.2, kind='min', a=.2)
            for x, y in ((-5, 0), (4, 4), (0, 12), (-3, -8), (6, -6)):
                g.ellipse(x, y, 1.8, 2.6, shade(c, -.2), outline=False, shade_k=0)
            ob(g, O(0, -22, 11, 10.4), [shade(c, .26), shade(c, -.2)], 2.1)
            g.poly([(-4, -21), (4, -21), (1, -12)], mo_c, width=1.4, shade_k=.2)
            for k in (-1, 1):
                g.ellipse(k * 5, -25, 1.9, 1.9 * chop(g, key, .4), '#120f0e', outline=False, shade_k=0)
        return
    dap = math.sin(g.t * (13 if loai != 'dieu' else 1.6) + key)
    nhay = 8 * abs(math.sin(math.pi * di / 26)) if di else 0.
    with g.at(0, -nhay * (1 - v), scale=s):
        if v < .5:
            if bong:
                contact(g, 0, 1 + nhay, 24, 3.6, .34)
            for x in (-3, 5):
                g.line([(x - 2, -20), (x, -2)], 4.6, '#241c18')
                g.line([(x - 2, -20), (x, -2)], 2.2, '#c98a5a' if loai == 'cau' else '#6a5a4c')
                for z in (-6, 4, 9):
                    g.line([(x, -2), (x + z, 0)], 2.6, '#241c18')
        goc = lerp(lerp(-24 if loai in ('qua', 'dieu') else -14, 34, ease(clamp(cui))), 0 + 3 * dap, v)
        with g.at(0, lerp(-34, 0, v), rot=goc):
            if v > .5:                                                             # cánh xa
                with g.at(2, -6, rot=(-30 - 46 * dap) if loai != 'dieu' else -16 - 6 * dap, scale=.94):
                    ob(g, S([(14, 2), (0, -34), (-22, -74), (-42, -88), (-38, -56), (-30, -26), (-14, 4)]), [shade(canh_c, -.1), shade(canh_c, -.4)], 2.1)
            ob(g, L([(-34, -6), (-72, -8 - 5 * v), (-76, 3), (-70, 10 + 5 * v), (-34, 7)]), [shade(canh_c, .08), shade(canh_c, -.3)], 2.1)      # đuôi
            p = S([(-40, 0), (-24, -13), (4, -17), (26, -16), (36, -6), (30, 9), (8, 17), (-18, 13)])
            ob(g, p, [shade(c, .28), c, bung, shade(bung, -.24)], 2.3, (0, -17), (0, 17), kind='min', a=.2)
            if loai == 'cau':
                g.poly([(22, -15), (36, -12), (34, 4), (22, 6)], '#4f8a7c', outline=False, smooth=True, shade_k=0, alpha=.7)
            gat = 3.4 * math.sin(g.t * 2.2 + key) * (1 - v)
            with g.at(34 + gat * (.6 if loai == 'cau' else .1), -13, rot=-goc * .7 * (1 - v) + (0 if loai == 'cau' else gat)):
                h = 11 * clamp(mo_)
                if loai == 'se':
                    mm = [(9, -3), (20, 1), (9, 5)]
                elif loai == 'cau':
                    mm = [(10, -3), (22, 1), (20, 4), (10, 4)]
                elif loai == 'dieu':
                    mm = [(9, -6), (20, -4), (24, 5), (18, 4), (10, 5)]
                else:
                    mm = [(9, -6), (24, -4), (33, 3), (22, 3), (10, 4)]
                if h > 1:
                    with g.at(9, 3, rot=h * 1.8):
                        ob(g, L([(0, -2), (18, 0), (0, 4)]), [shade(mo_c, -.1), shade(mo_c, -.4)], 1.6)
                ob(g, O(0, -2, 13.4, 12), [shade(c, .3), c, shade(c, -.2)], 2.2)
                ob(g, L(mm), [shade(mo_c, .24), shade(mo_c, -.24)], 1.7)
                if loai == 'se':
                    g.poly([(-8, -12), (4, -14), (11, -6), (-10, -4)], '#6b3f22', outline=False, smooth=True, shade_k=0)
                g.ellipse(4, -4, 3.4, 3.4, '#e8e2d2' if loai != 'cau' else '#e07a3a', outline=False, shade_k=0)
                g.ellipse(4.6, -4, 2.2, 2.2 * chop(g, key, .4), '#120f0e', outline=False, shade_k=0)
            if v > .5:                                                             # cánh gần
                with g.at(2, -4, rot=(-10 + 52 * dap) if loai != 'dieu' else 14 - 6 * dap):
                    q = S([(18, 2), (8, -34), (-14, -76), (-38, -98), (-50, -86), (-48, -60), (-40, -30), (-22, 6), (0, 10)])
                    ob(g, q, [shade(canh_c, .1), canh_c, shade(canh_c, -.2)], 2.3)
                    for z in range(4):
                        g.curve([(-14 + z * 5, -8 - z * 4), (-26 + z * 4, -40 - z * 5), (-38 + z * 5, -70 - z * 3)], 1.7, shade(canh_c, .34), .6)
            else:
                ob(g, S([(20, -8), (4, -14), (-22, -9), (-54, 2), (-44, 9), (-16, 11), (10, 6)]), [shade(canh_c, .14), shade(canh_c, -.26)], 2.1)
                for z in range(3):
                    g.curve([(-40 + z * 13, 4 - z * 1.6), (-24 + z * 11, 3 - z * 2), (-8 + z * 8, -3 - z)], 1.6, shade(canh_c, .4), .65)
                if loai == 'cau':
                    for z in (-16, -6):
                        g.line([(z - 4, -7), (z - 8, 8)], 3.6, '#3a4252', .85)


# ================================================================ gà, vịt, vẹt
def ga(g, trong=True, mo=0., di=0., key=0, c=None):
    """Gà ri: trống cao chừng 118, mái chừng 84. mo: 0..1 cúi mổ; di: bước."""
    c = c or ('#b5612c' if trong else '#b98d58')
    s = 1. if trong else .86
    A, up, k = 11., 9., di / (22 / .6)
    st = [nhip(k + q, A, up, .6) if di else (0., 0.) for q in (0., .5)]
    e = ease(clamp(mo))
    contact(g, 0, 1, 34 * s, 4.6, .38)
    with g.at(0, 0, scale=s):
        for i, (dx, q) in enumerate(((7, st[1]), (-3, st[0]))):                       # chân vàng, ngón xòe
            cc = '#c9952f' if i else '#9a6f22'
            fx, fy = dx + q[0], -2 - q[1]
            g.line([(dx - 2, -40), (dx + 4 + q[0] * .4, -22), (fx, fy)], 6.4, '#4a3412')
            g.line([(dx - 2, -40), (dx + 4 + q[0] * .4, -22), (fx, fy)], 3.6, cc)
            for z in (-8, 5, 11):
                g.line([(fx, fy), (fx + z, fy + 2)], 4.6, '#4a3412')
                g.line([(fx, fy), (fx + z, fy + 2)], 2.4, cc)
        w = 2.4 * math.sin(g.t * 1.6 + key)
        if trong:                                                                  # lông đuôi cong ánh xanh
            for i, (rr, h, hh) in enumerate(((66, 82, 26), (62, 100, 40), (50, 112, 54), (36, 114, 60), (20, 108, 52))):
                cc = ('#23383f', '#1f4a42', '#2f6a55', '#2b5a5a', '#1f4a42')[i]
                x0, y0 = -26, -60
                a = [(x0, y0 - 8), (x0 - .30 * rr, -h * .92), (x0 - .72 * rr + w * .5, -h - 2), (x0 - rr + w, -h * .80), (x0 - rr - 4 + w * 1.4, -h + hh)]
                b = [(x0 - rr + 9 + w, -h * .74), (x0 - .70 * rr + w * .5, -h + 13), (x0 - .30 * rr, -h * .74), (x0, y0 + 6)]
                ob(g, S(a + b), [shade(cc, .36), shade(cc, -.2)], 1.9)
        else:
            ob(g, S([(-24, -58), (-44, -86 + w), (-58, -80 + w), (-46, -58), (-26, -46)]), [shade(c, -.1), shade(c, -.4)], 2.2)
        p = S([(-34, -58), (-20, -72), (6, -70), (28, -66), (36, -50), (24, -32), (0, -26), (-22, -34)])
        ob(g, p, [shade(c, .22), c, shade(c, -.4)], 2.5, kind='min')
        if trong:
            ob(g, S([(-6, -32), (14, -42), (32, -48), (26, -32), (6, -27)]), ['#4a3028', '#271b17'], 1.4)
        ob(g, S([(-26, -56), (-6, -66), (16, -56), (10, -42), (-10, -38), (-30, -44)]), [shade(c, -.06), shade(c, -.44)], 2.2)      # cánh
        for i in range(3):
            g.curve([(-22 + i * 9, -44), (-12 + i * 9, -48), (-2 + i * 8, -54)], 1.8, shade(c, .3), .8)
        gat = 4 * math.sin(g.t * 2.7 + key) * (1 - e)
        with g.at(22, -56, rot=lerp(0, 112, e) + (7 * math.sin(g.t * 9) * e)):
            cc = '#e0a040' if trong else shade(c, .16)
            ob(g, S([(-14, 6), (-8, -20), (0, -40 - gat * .3), (12, -42 - gat * .3), (18, -26), (16, -4), (8, 12)]), [shade(cc, .3), cc, shade(cc, -.3)], 2.3)
            for z in (-5, 2, 9):
                g.curve([(z, -28), (z + 1, -12), (z - 2, 4)], 1.8, shade(cc, -.4), .6)
            with g.at(7, -44, rot=-lerp(0, 70, e) + gat):
                z = 1.3 if trong else .72
                ob(g, S([(-8 * z, -5), (-10 * z, -15 * z), (-4 * z, -13 * z), (-2 * z, -21 * z), (3 * z, -14 * z), (8 * z, -19 * z), (9 * z, -8 * z), (9, -3)]), ['#d8392c', '#94201a'], 1.9)      # mào
                ob(g, O(1, 1, 10, 9.6), [shade(cc, .2), shade(cc, -.2)], 2.1)
                ob(g, L([(9, -4), (22, 1), (9, 5)]), ['#e8c060', '#b58a30'], 1.7)
                ob(g, S([(5, 6), (11, 6), (11, 13 + 5 * z), (6, 13 + 5 * z)]), ['#d8392c', '#94201a'], 1.5)
                g.ellipse(4, -1.6, 2.7, 2.7 * chop(g, key), '#15110f', outline=False, shade_k=0)


def ga_con(g, x, y, key=0):
    b = 1.6 * abs(math.sin(g.t * 5 + key))
    g.line([(x - 2, y - 7), (x - 2, y)], 2.4, '#a8761f')
    g.line([(x + 3, y - 7), (x + 3, y)], 2.4, '#a8761f')
    ob(g, O(x, y - 13 - b * .4, 10.5, 8.8), ['#ffe69a', '#dca93a'], 1.8)
    ob(g, O(x + 8, y - 23 - b, 6.8, 6.6), ['#ffe69a', '#e3b344'], 1.8)
    g.poly([(x + 14, y - 24 - b), (x + 19, y - 22 - b), (x + 14, y - 20.6 - b)], '#d98a2e', outline=False, shade_k=0)
    g.ellipse(x + 10, y - 24 - b, 1.3, 1.3, '#17120f', outline=False, shade_k=0)


def vit(g, trong=True, di=0., boi=True, bay=0., cui=0., key=0):
    """Vịt trời phóng 1,3 lần. boi: nửa thân dưới chìm nước (gốc ở mặt nước); không bơi thì gốc ở đất; bay: 0..1 dang cánh vỗ cất lên."""
    c = '#b7a488' if trong else '#a5845a'
    dau_ = '#2e6b4a' if trong else '#8f7048'
    w = 1.6 * math.sin(g.t * 1.9 + key)
    y0 = 0 if boi else -20
    if not boi and bay < .3:
        contact(g, 0, 1, 34, 4.6, .38)
        k = di / 34
        for i, q in enumerate((nhip(k + .5, 10, 7, .6), nhip(k, 10, 7, .6))):
            q = q if di else (0., 0.)
            x = (4, -4)[i] + q[0]
            g.line([((4, -4)[i], -22), (x, -3 - q[1])], 5, '#8a4a18')
            ob(g, L([(x - 4, -4 - q[1]), (x + 11, 1 - q[1]), (x - 5, 1 - q[1])]), ['#e8893a', '#b05e1e'], 1.6)
    v = clamp(bay)
    dap = math.sin(g.t * 15 + key)
    with g.at(0, y0 + w * .5 * (1 if boi else 0), rot=(4 * math.sin(TAU * di / 34) if di and not boi else 0) - 24 * v):
        def canh(k, cc):
            a = -58 * dap - 18
            with g.at(-2, -22, rot=a if k > 0 else a * .8 - 14):
                ob(g, S([(-10, 4), (-34, -10), (-70, -20), (-96, -12), (-74, 2), (-40, 12), (4, 12)]), [shade(cc, .2), shade(cc, -.3)], 2.2)
                for z in (-78, -60, -42):
                    g.curve([(z, 2), (z + 10, -8)], 1.8, shade(cc, -.5), .8)
                ob(g, S([(-44, 9), (-26, 2), (-10, 5), (-22, 13)]), ['#4f6fb5', '#2c4580'], 1.4)
        if v > .05:
            canh(-1, shade(c, -.24))
        ob(g, S([(-40, -14), (-62, -26), (-56, -12), (-40, -6)]), ['#efe8d8', '#8d8270'], 2)
        if trong:
            net(g, [(-48, -20), (-58, -32), (-48, -36)], 3.4, '#2a2522', 1.4)
        p = S([(-48, -14), (-34, -28), (0, -31), (28, -30), (42, -16), (36, 0), (14, 9), (-22, 8), (-44, 0)])
        ob(g, p, [shade(c, .3), c, shade(c, -.3)], 2.4, kind='min')
        ob(g, S([(22, -30), (42, -20), (40, -2), (24, 7), (16, -8)]), ['#7d4630', '#54291c'] if trong else [shade(c, .06), shade(c, -.2)], 1.8)
        if v < .05:
            ob(g, S([(-42, -16), (-20, -28), (12, -24), (18, -10), (-4, -2), (-30, -4)]), [shade(c, .06), shade(c, -.36)], 2.1)
            ob(g, S([(-26, -8), (-10, -13), (4, -9), (-8, -4)]), ['#4f6fb5', '#2c4580'], 1.4)
            for z in range(3):
                g.curve([(-34 + z * 12, -18), (-24 + z * 12, -15), (-16 + z * 12, -17)], 1.6, shade(c, -.4), .7)
        else:
            canh(1, c)
        e = ease(clamp(cui))
        with g.at(34, -20, rot=78 * e + 24 * v + 3 * math.sin(g.t * 1.3 + key)):
            ob(g, tube([(-4, 6), (2, -12), (8, -30)], 21, 15), [shade(dau_, .16), shade(dau_, -.3)], 2.2)
            if trong:
                g.line([(-9, -4), (9, -7)], 4, '#f2ecdc')
            ob(g, S([(-4, -30), (0, -44), (14, -48), (25, -40), (24, -28), (10, -23)]), [shade(dau_, .34), dau_, shade(dau_, -.3)], 2.2)
            ob(g, S([(22, -40), (36, -35), (45, -31), (36, -28), (22, -29)]), ['#e8c24a', '#b58a2a'] if trong else ['#d99048', '#9a5c22'], 1.9)
            g.ellipse(15, -38, 2.7, 2.7 * chop(g, key), '#0f0d0c', outline=False, shade_k=0)
            g.ellipse(14.2, -39, .9, .9, '#ffffff', outline=False, shade_k=0)
    if boi and v < .3:                                                             # vòng nước quanh thân
        for i in range(2):
            f = (g.t * .45 + i * .5 + key * .2) % 1
            g.c.drawPath(O(-2, 5, 46 + 26 * f, 6 + 5 * f), g.stroke_paint('#dff0f2', 2.4, .6 * (1 - f)))


def vet(g, noi=0., nghieng=0., xoe=0., key=0):
    """Vẹt má vàng–xanh lục phóng 1,5 lần, đứng quay ngang; gốc ở bàn chân trên cành. noi: 0..1 mỏ mấp máy; nghieng: −1..1 nghiêng đầu; xoe: 0..1 xòe cánh."""
    c = '#4f9a4a'
    br = .8 * math.sin(g.t * 2 + key)
    with g.at(0, 0, rot=2 * math.sin(g.t * 1.4 + key) + 5 * xoe * math.sin(g.t * 9)):
        for a, cc in ((-6, '#3a7fa0'), (2, '#4f9a4a'), (9, '#6fb052')):                 # đuôi dài thuôn
            ob(g, tube([(-10, -14), (-18 + a * .3, 26), (-24 + a * .8, 74)], 13, 4), [shade(cc, .22), shade(cc, -.3)], 2)
        def canh_xoe(goc, cc):
            with g.at(-4, -62, rot=goc + 14 * math.sin(g.t * 13) * xoe, scale=.55 + .45 * xoe):
                ob(g, S([(10, 6), (2, -14), (-30, -34), (-70, -40), (-96, -28), (-88, -16), (-78, -6), (-60, 2), (-40, 12), (-14, 18)]), [shade(cc, .1), shade(cc, -.34)], 2.3)
                for q in range(4):
                    g.curve([(-26 - q * 14, 8 - q * 5), (-34 - q * 14, -8 - q * 5), (-34 - q * 13, -22 - q * 3)], 1.8, shade(cc, -.55), .7)
                ob(g, S([(6, 2), (0, -11), (-22, -20), (-24, -10), (-8, 4)]), ['#d8543c', '#94301f'], 1.5)
        if xoe > .05:
            canh_xoe(34, shade(c, -.16))
        p = S([(-20, -4), (-26, -34), (-18, -66), (0, -80), (16, -68), (20, -40), (12, -12), (0, 2)])
        ob(g, p, [shade('#8fc25c', .2), c, shade(c, -.36)], 2.6, (20, -40), (-26, -30), kind='min')
        if xoe > .05:
            canh_xoe(-8, c)
        else:
            with g.at(-4, -54):
                ob(g, S([(8, -10), (-10, -12), (-22, 14), (-26, 50), (-14, 54), (2, 30), (10, 8)]), [shade(c, .06), shade(c, -.36)], 2.3)
                ob(g, S([(6, -8), (-8, -9), (-12, 4), (4, 4)]), ['#d8543c', '#94301f'], 1.6)
                for i in range(4):
                    g.curve([(-16 + i * 5, 8 + i), (-18 + i * 5, 24), (-16 + i * 5, 38 - i * 4)], 1.8, shade(c, -.5), .7)
        with g.at(4, -78, rot=16 * nghieng + 3 * math.sin(g.t * 1.1 + key)):
            ob(g, S([(-18, 8), (-19, -10), (-6, -23), (11, -21), (21, -8), (18, 8), (4, 14)]), [shade('#8fc25c', .3), '#6fb052', shade(c, -.2)], 2.4)
            h = clamp(noi) * (.5 + .5 * math.sin(g.t * 13)) * 7
            ob(g, S([(12, 4 + h * .5), (22, 8 + h), (20, 13 + h), (11, 10 + h * .6)]), ['#9a2f22', '#5f1a13'], 1.7)
            ob(g, S([(13, -11), (27, -9), (34, 3), (30, 13), (26, 5), (14, 5)]), ['#e8604a', '#a83222'], 2.1)
            g.curve([(-16, 6), (0, 11), (14, 8)], 4.6, '#26241f')                        # vòng cổ sẫm
            g.curve([(-17, 9), (-2, 14), (12, 11)], 3, '#e59a8a')
            g.ellipse(6, -7, 6.4, 6.4, '#f2eee0', width=1.3, shade_k=0)
            g.ellipse(7, -7, 3, 3 * chop(g, key, .33), '#17120f', outline=False, shade_k=0)
        for x in (-4, 6):                                                          # ngón quặp cành
            ob(g, S([(x - 6, 4), (x - 5, -5), (x + 5, -5), (x + 7, 4), (x + 3, 9), (x - 3, 9)]), ['#a89c90', '#6d635a'], 1.7)


__all__ = ['chop', 'mat', 'ghep', 'hop_op', 'ngua', 'trau', 'bo_vang', 'chim', 'cho_ta', 'meo_muop', 'lon', 'ga', 'ga_con', 'vit', 'vet']
