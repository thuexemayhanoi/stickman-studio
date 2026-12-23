"""Bối cảnh HC-BG-001..018: Thế chiến I (lán thợ, nhà máy, làng quê, bến cảng) và Chiến Quốc (Hàm Đan bị vây).

Mặt diễn ở độ sâu 1, sàn y≈880–900. Lớp có độ sâu 1.02–1.06 là đồ đạc đứng TRƯỚC nhân vật (bàn, quầy, lan can);
lõi làm tối các lớp >1 nên những lớp ấy vẽ sáng hơn bình thường.
"""
from ...core.registry import asset
from ._kit import *


# ================================================================ dùng riêng trong lô
def _coat(g, x, y, h, c, key='áo'):
    """Áo treo móc."""
    rnd = g.rng(key)
    w = h * .30
    q = S([(x - w * .16, y), (x + w * .16, y), (x + w * .55, y + h * .14), (x + w * .50, y + h * .6), (x + w * .62, y + h), (x, y + h * 1.03), (x - w * .58, y + h * .98), (x - w * .48, y + h * .55), (x - w * .55, y + h * .15)])
    fill(g, q, [shade(c, .10), shade(c, -.30)])
    for k in (-.25, .05, .3):
        g.curve([(x + k * w, y + h * .2), (x + k * w * 1.3 + rnd.uniform(-4, 4), y + h * .6), (x + k * w * 1.5, y + h * .97)], 2.4, shade(c, -.5), .5)


def _oil_lamp(g, x, y, s=1., glass='#ffe2a0', body='#6f6a58'):
    """Đèn dầu treo: chụp sắt, bóng thủy tinh, bầu dầu. (x, y) là tâm ngọn lửa."""
    with g.at(x, y, scale=s):
        g.line([(-17, 28), (-20, -8), (0, -52), (20, -8), (17, 28)], 2.4, shade(body, -.35))
        g.poly([(-30, -30), (30, -30), (11, -46), (-11, -46)], body, outline=False)
        g.poly([(-9, 16), (9, 16), (15, 2), (9, -28), (-9, -28), (-15, 2)], glass, outline=False, smooth=True, shade_k=0, alpha=.62)
        g.glow(0, 0, 46, '#ffd98e', .95, core=.12)
        flame(g, 0, 10, 30)
        g.rect(-17, 16, 34, 18, body, outline=False, r=5)
        g.rect(-10, 32, 20, 5, shade(body, -.3), outline=False)


@asset('HC-BG-001', 'Lán gỗ lính thợ ban đêm', era='WW1', basis='lán gỗ tháo lắp cho lao động thuộc địa ở Pháp 1916–1918, dựng khái quát', look='ww1_lan_dem')
def lan_dem(b, den=True, giuong=True, troi='dem', cua=None, treo=0, tuyet=True):
    """Nhìn ngang lán: dãy giường sau quay chân ra lối đi, dãy trước chìm trong tối ở tiền cảnh.
    den=False bỏ đèn treo (khi đã có PRP-001); giuong=False bỏ chiếc giường ngang ở mặt diễn (khi dùng PRP-012);
    troi: 'dem' | 'ngay' | 'tuyet' là màu ngoài cửa sổ. tuyet=False: ngoài cửa sổ hết tuyết, dùng cho cảnh mùa ấm.
    cua: (giây bắt đầu mở, giây sập kín) cánh cửa hồi mở ra ngoài rồi sập lại, trời tuyết hắt sáng xanh vào sàn; vách hồi khi ấy nằm ở mặt diễn,
    người đi trên vạch y=862 (cỡ .95) qua cửa ở x 1611..1787 rồi khuất sau khung cửa gần.
    treo: số px kéo ngọn đèn treo lên cao, để đèn không nằm ngay trên đầu người đứng ở x≈1076."""
    b.floor = 890
    b.mark('ban', 980)
    b.mark('giuong', 420)
    b.mark('cua', 1660)
    P = Persp(960, 500, 900)
    wood, S0, S1 = '#9a8064', .60, .80
    sky = dict(dem=['#33456e', '#6f86b4'], ngay=['#b9cbd8', '#eef0e6'], tuyet=['#7f8fa8', '#d5dde8'])[troi]
    xs = [-1750 + 300 * i for i in range(9)]            # tâm các giường, ở s=1
    right = 880                                         # vách hồi bên phải (X ở s=1)

    def outside(g):
        g.vgrad(-500, -300, 2920, 1100, sky)
        g.poly([(-500, 560), (300, 470), (900, 540), (1500, 462), (2420, 540), (2420, 900), (-500, 900)], shade(sky[0], -.35), outline=False, shade_k=0)
        for x in range(-400, 2400, 240) if tuyet else ():
            snow_line(g, [(x, 548), (x + 190, 520)], 14, key=f'mái{x}', a=.8)

    def wall(g):
        x1 = P(right, 0, S0)[0]
        top, bot = P(0, 420, S0)[1], P(0, 0, S0)[1]
        holes = [L(P.front(x - 62, x + 62, 210, 350, S0)) for x in (-1000, -100, 500)]
        face = cut(R(-500, -300, x1 + 700, bot + 304), *holes)
        planks_v(g, -500, x1 + 200, top - 60, bot + 4, 58, wood, path=face)
        g.c.drawRect(skia.Rect.MakeLTRB(-500, -300, x1 + 200, top - 58), g.paint('#5b4836'))
        fill(g, face, [('#0d1024', .5), ('#0d1024', .5), ('#0d1024', 0), ('#0d1024', .30)], stops=[0, .55, .8, 1])
        for x in (-1000, -100, 500):                    # khung cửa sổ, băng ở góc kính
            q = P.front(x - 62, x + 62, 210, 350, S0)
            for k in (0, 1, 2, 3):
                timber(g, [q[k], q[(k + 1) % 4]], 10, c='#6b533b')
            timber(g, [((q[0][0] + q[1][0]) / 2, q[0][1]), ((q[0][0] + q[1][0]) / 2, q[2][1])], 6, c='#6b533b')
            timber(g, [(q[0][0], (q[0][1] + q[2][1]) / 2), (q[1][0], (q[0][1] + q[2][1]) / 2)], 6, c='#6b533b')
            g.poly([q[0], (q[0][0] + 26, q[0][1]), (q[0][0], q[0][1] - 22)], '#e6eef8', outline=False, shade_k=0, alpha=.7)
        y = P(0, 178, S0)[1]                            # kệ và móc áo
        timber(g, [(-500, y), (x1, y)], 8, c='#7a6248')
        soft(g, R(-500, y + 4, x1 + 500, 10), '#1a1216', .4, 5)
        rnd = g.rng('đồ trên kệ')
        for i, X in enumerate(xs):
            x, _ = P(X, 0, S0)
            for k in range(3):
                kind, dx = rnd.choice(('hop', 'bat', 'goi', 'ca', '')), -44 + 40 * k + rnd.uniform(-6, 6)
                if kind == 'hop':
                    g.rect(x + dx, y - 24, 32, 20, rnd.choice(('#8a8f88', '#a08a58', '#7d8a90')), outline=False, r=3)
                elif kind == 'bat':
                    g.poly([(x + dx, y - 16), (x + dx + 26, y - 16), (x + dx + 20, y - 4), (x + dx + 6, y - 4)], '#c9ccc6', outline=False)
                elif kind == 'goi':
                    g.poly([(x + dx, y - 4), (x + dx + 4, y - 26), (x + dx + 20, y - 32), (x + dx + 38, y - 22), (x + dx + 40, y - 4)], rnd.choice(('#a59478', '#7f8574')), outline=False, smooth=True)
                elif kind == 'ca':
                    g.rect(x + dx, y - 22, 15, 18, '#b5b9b4', outline=False, r=2)
            if i % 2 == 0:
                _coat(g, x + 66, y + 8, 100, rnd.choice(('#8c8468', '#76806f', '#6f7684')), key=f'áo{i}')
        shade_room(g, S0)

    def shade_room(g, d):
        if den:
            warm(g, 1076, 500, 760, a=.26)
            falloff(g, 1076, 520, 1250, a=.80, inner=.10)
        else:
            falloff(g, 960, 520, 1700, a=.4)

    def bed(g, X, i):
        rnd = g.rng(f'giường{i}')
        w, h = 74, 74
        for sx in (-w, w):                              # chân
            for s in (S0 + .01, S1):
                a = P(X + sx, 0, s)
                timber(g, [a, (a[0], P(0, h + (52 if s < .7 else 14), s)[1])], 12 * s, c='#5d4833')
        fill(g, P.quad(X - w, X + w, h, h, S0, S1), ['#cfc7b4', '#a9a08b'])
        fill(g, P.front(X - w, X + w, h - 22, h, S1), ['#7b6247', '#54412e'])
        c = rnd.choice(('#8b8f8c', '#7d8488', '#98907c'))
        a, bb = P(X - w, h, S1), P(X + w, h, S1)
        mid = lerp(S0, S1, .35)
        p, q = P(X - w, h, mid), P(X + w, h, mid)
        if i % 3 == 1:                                  # người nằm trùm chăn
            top = [(p[0], p[1]), (lerp(p[0], q[0], .3), p[1] - 34), (lerp(p[0], q[0], .7), p[1] - 30), (q[0], q[1])]
            fill(g, S([a, (a[0] - 3, a[1] - 14), *top, (bb[0] + 3, bb[1] - 14), bb]), [shade(c, .14), shade(c, -.25)])
            g.curve([(lerp(p[0], q[0], .2), p[1] - 18), (lerp(a[0], bb[0], .35), a[1] - 26), (lerp(a[0], bb[0], .3), a[1])], 2.4, shade(c, -.5), .5)
        else:
            fill(g, S([a, (a[0] - 2, a[1] - 8), (p[0], p[1] - 9), (q[0], q[1] - 9), (bb[0] + 2, bb[1] - 8), bb]), [shade(c, .12), shade(c, -.2)])
            g.line([(p[0] + 4, p[1] - 6), (q[0] - 4, q[1] - 6)], 7, shade(c, .3), .8)
        g.poly([(a[0], a[1] - 2), (bb[0], bb[1] - 2), (bb[0] - 2, bb[1] + 30 + rnd.uniform(0, 14)), (lerp(a[0], bb[0], .5), a[1] + 26), (a[0] + 4, a[1] + 34 + rnd.uniform(0, 14))], shade(c, -.12), outline=False)
        n0 = P(X, h + 14, S0 + .03)
        g.ellipse(n0[0], n0[1], 34, 12, '#d8d1bf', outline=False)

    def beds(g):
        fill(g, R(-500, P(0, 0, S0)[1] - 2, 2920, 700), ['#6b553f', '#5a4633'])
        for i, X in enumerate(xs):
            contact(g, *P(X, 0, .73), 110, 30, .5)
        for i, X in enumerate(xs):
            if P(X + 80, 0, S1)[0] < P(right, 0, S1)[0]:
                bed(g, X, i)
        shade_room(g, .72)

    def side(g):
        """Vách hồi bên phải có cửa ra vào, nhìn xiên."""
        q = L([P(right, -30, S0), P(right, 480, S0), P(right, 980, 1.7), P(right, -300, 1.7)])
        d = P.quad(right, right, 0, 300, .74, .94)
        g.c.save()
        g.c.clipPath(q, skia.ClipOp.kIntersect, True)
        for i, (s0, s1) in enumerate(zip(P.depth(S0, 1.7, 17), P.depth(S0, 1.7, 17)[1:])):
            t = g.rng(f'hồi{i}').uniform(-.14, .06)
            g.poly(P.quad(right, right, -400, 1100, s0, s1), shade(wood, t - .12), outline=False, shade_k=0)
            g.line([P(right, -400, s1), P(right, 1100, s1)], 3, shade(wood, -.75), .55)
        g.c.restore()
        tex(g, q, 'go', 1., .16, 'Overlay')
        fill(g, q, [('#0d1024', .10), ('#0d1024', .45)], P(right, 0, S0), P(right, 0, 1.5))
        fill(g, d, ['#8a7358', '#6a553f'])
        for s in (.79, .84, .89):
            g.line([P(right, 0, s), P(right, 300, s)], 2.4, '#3c2e22', .6)
        for y in (60, 240):
            timber(g, [P(right, y, .75), P(right, y, .93)], 13, c='#5a4531')
        g.line([P(right, 2, .74), P(right, 2, .94)], 5, '#a9c0e6', .75)
        g.line([P(right, 2, .94), P(right, 300, .94)], 3.4, '#a9c0e6', .55)
        for a, c in ((P(right, 0, .74), P(right, 312, .74)), (P(right, 0, .94), P(right, 312, .94)), (P(right, 306, .735), P(right, 306, .945))):
            timber(g, [a, c], 15, c='#5b4632')
        g.ellipse(*P(right, 140, .77), 6, 8, '#b9b4a4', outline=False)
        shade_room(g, .82)

    FAR, NEAR, LEAF = .74, .94, 1 / .74 - 1 / .94       # hai khung cửa theo độ sâu, bề rộng cánh cửa

    def swing(t):
        """0 đóng .. 1 mở; sập nhanh, kín đúng giây cua[1], nảy nhẹ."""
        u = clamp((t - cua[0]) / .8)
        k = u * u * (3 - 2 * u) if t < cua[1] - .32 else 1 - clamp((t - cua[1] + .32) / .32) ** 2
        return max(k, .05 * math.sin(math.pi * clamp((t - cua[1]) / .16)) if t >= cua[1] else 0.)

    def side_open(g):
        """Vách hồi ở mặt diễn, cửa đang mở: ngoài trời tuyết, cánh cửa quay ra ngoài quanh khung gần."""
        k = swing(g.t)
        if k > .02:                                     # vệt sáng lạnh đổ vào sàn
            fill(g, L([P(right, 0, FAR), P(right, 0, NEAR), P(right - 760, 0, 1.0), P(right - 700, 0, .80)]), [('#9fc0f2', .50 * k), ('#9fc0f2', 0)], P(right, 0, .84), P(right - 700, 0, .9))
        g.c.save()
        g.c.clipPath(L([P(right, 0, S0), P(right, 480, S0), P(right, 980, 1.7), P(right, 0, 1.7)]), skia.ClipOp.kIntersect, True)
        side(g)
        g.c.restore()
        if k <= .004:
            return
        d = P.quad(right, right, 2, 298, FAR + .004, NEAR - .004)
        with g.clip(L(d)):
            (x0, _), (x1, _) = P(right, 0, FAR), P(right, 0, NEAR)
            g.vgrad(x0 - 10, 380, x1 - x0 + 40, 520, ['#223358', '#5876a8', '#a9bfe0'])
            fill(g, S([(x0 - 20, 742), (x0 + 60, 726), (x1 - 40, 738), (x1 + 30, 728), (x1 + 30, 960), (x0 - 20, 960)]), ['#e6eefb', '#a9bedf'])
            g.poly([(x0 - 10, 742), (x0 - 10, 640), (x0 + 46, 612), (x0 + 104, 640), (x0 + 104, 736)], '#1f2c49', outline=False, shade_k=0)         # lán bên kia sân
            for e in ([(x0 - 14, 642), (x0 + 47, 611)], [(x0 + 45, 611), (x0 + 108, 642)]):
                snow_line(g, e, 9, key='mái lán kia', a=.95)
            rnd = g.rng('tuyết cửa')
            for i in range(46):                         # tuyết bay ngoài cửa
                x, y, v = rnd.uniform(x0 - 30, x1 + 40), rnd.uniform(0, 560), rnd.uniform(60, 120)
                g.ellipse(x0 - 20 + (x - x0 - g.t * v * .9) % (x1 - x0 + 60), 360 + (y + g.t * v) % 560, *(2 * [rnd.uniform(1.8, 4.2)]), '#ffffff', outline=False, shade_k=0, alpha=.9)
            a = math.radians(84 * k)                    # cánh cửa quay ra ngoài
            sf, Xf = 1 / (1 / NEAR + LEAF * math.cos(a)), right + LEAF * 900 * math.sin(a)
            leaf = [P(right, 0, NEAR), P(Xf, 0, sf), P(Xf, 300, sf), P(right, 300, NEAR)]
            fill(g, L(leaf), [shade('#8a7358', -.1 - .3 * k), shade('#6a553f', -.2 - .3 * k)])
            for u in (.25, .5, .75):
                g.line([(lerp(leaf[0][0], leaf[1][0], u), lerp(leaf[0][1], leaf[1][1], u)), (lerp(leaf[3][0], leaf[2][0], u), lerp(leaf[3][1], leaf[2][1], u))], 2.4, '#2a1f18', .7)
            g.line([leaf[1], leaf[2]], 5, '#c8d8f4', .8)
        rnd = g.rng('gió tuyết')
        for i in range(34):                             # gió đẩy bông tuyết qua ngưỡng cửa
            u = (rnd.random() + g.t * rnd.uniform(.35, .6)) % 1.
            x, y = 1700 - 420 * u, rnd.uniform(600, 820) + 70 * u + 10 * math.sin(g.t * 3 + i)
            g.ellipse(x, y, *(2 * [rnd.uniform(1.6, 3.4)]), '#eef4ff', outline=False, shade_k=0, alpha=.85 * k * (1 - u))

    def side_near(g):
        """Phần vách phía máy che người đã bước ra ngoài; bù lại độ tối mà khung hình dành cho tiền cảnh."""
        g.c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([1 / .55, 0, 0, 0, 0, 0, 1 / .55, 0, 0, 0, 0, 0, 1 / .55, 0, 0, 0, 0, 0, 1, 0])))
        g.c.clipPath(L([P(right, 0, NEAR - .006), P(right, 700, NEAR - .006), P(right, 980, 1.7), P(right, 0, 1.7)]), skia.ClipOp.kIntersect, True)
        side(g)
        g.c.restore()

    def roof(g):
        """Mái dốc từ đầu vách ngả về phía máy: đòn tay, cầu phong, ván lợp."""
        a, c = P(0, 420, S0)[1], P(0, 860, 1.25)[1]
        q = [(-900, a), (P(right, 0, S0)[0], a), (P(right, 0, 1.25)[0], c), (-2600, c)]
        fill(g, L([(-500, a), (P(right, 0, S0)[0], a), (P(right, 860, 1.25)), (-500, c)]), ['#5b4836', '#7a624a'], (0, a), (0, c))
        for i in range(1, 9):
            s, y = lerp(S0, 1.25, i / 9), lerp(420, 860, i / 9)
            p = P(right, y, s)
            g.line([(-500, p[1]), p], 3, '#2d221b', .5)
        for X in range(-2500, right + 1, 225):
            timber(g, [P(X, 420, S0), P(X, 860, 1.25)], 12, 26, c='#5f4a35')
        soft(g, R(-500, a - 8, P(right, 0, S0)[0] + 500, 16), '#150e12', .55, 7)
        shade_room(g, .84)

    def frames(g):
        """Hàng cột giữa lán đỡ xà dọc."""
        s, y = .86, 520
        timber(g, [(-500, P(0, y, s)[1]), P(right, y, s)], 30, c='#6d553d')
        for X in (-1500, -760, 60, 760):
            x, yy = P(X, 0, s)
            contact(g, x, yy, 40, 10, .5)
            post(g, x, P(0, y, s)[1], yy, 30, '#6d553d')
            for k in (-1, 1):
                timber(g, [(x, P(0, y - 120, s)[1]), (x + k * 96, P(0, y, s)[1] + 6)], 17, c='#5f4a35')
        x, y = P(-760, 330, s)
        _coat(g, x + 4, y, 150, '#7d7760', 'áo cột')
        shade_room(g, .86)

    def lamp(g):
        x, y = P(60, 520, .86)
        r = 1.6 * math.sin(g.t * .9)
        with g.at(x + 74, y + 8, rot=r):
            g.line([(0, 0), (0, 86 - treo)], 2.4, '#8f8a78')
            _oil_lamp(g, 0, 136 - treo, 1.15)

    def floor(g):
        floor_planks(g, 812, 1390, 960, 500, '#7c644a', step=104)
        if den:
            falloff(g, 1085, 900, 1300, a=.72, sy=.42)
            pool(g, 1085, 905, 720, 130, '#ffb25e', .50)
        if giuong:                                      # giường ngang ở mặt diễn
            contact(g, 420, 892, 240, 16, .55)
            for x in (228, 604):
                timber(g, [(x, 892), (x, 770 if x < 300 else 796)], 15, c='#634d37')
            timber(g, [(222, 824), (612, 824)], 17, c='#6e5740')
            fill(g, S([(224, 816), (228, 796), (420, 792), (604, 796), (610, 816)]), ['#d2cab7', '#a89f8a'])
            fill(g, S([(226, 818), (226, 792), (360, 786), (496, 790), (502, 822), (446, 830), (360, 826), (280, 831), (230, 826)]), ['#8e9391', '#6a7072'])
            g.curve([(310, 790), (318, 808), (310, 826)], 2.4, '#4f5557', .6)
            g.curve([(410, 788), (404, 808), (414, 826)], 2.4, '#4f5557', .6)
            g.poly([(518, 799), (516, 786), (536, 774), (584, 776), (596, 798)], '#e2dccb', outline=False, smooth=True)
            g.rect(500, 846, 86, 44, '#77603f', outline=False)
            g.line([(500, 860), (586, 860)], 2.4, '#4a3a26', .7)

    def near(g):
        for x, y in ((-420, 1000), (90, 1034), (1500, 985), (2010, 1000)):
            timber(g, [(x, 1400), (x, y - 60)], 44, c='#8a6d50')
            timber(g, [(x + 320, 1400), (x + 320, y - 60)], 44, c='#8a6d50')
            timber(g, [(x - 10, y + 10), (x + 330, y + 10)], 34, c='#97795a')
            fill(g, S([(x - 6, y + 30), (x + 30, y - 22), (x + 160, y - 34), (x + 290, y - 18), (x + 326, y + 34), (x + 320, 1300), (x, 1300)]), ['#b7bab4', '#6f7470'])

    b.layer(.3, outside)
    b.layer(S0, wall)
    b.layer(.72, beds)
    if not cua:
        b.layer(.82, side)
    b.layer(.84, roof)
    b.layer(.86, frames)
    if den:
        b.layer(.87, lamp, live=True)
        b.light(1076, 420 - treo, 520, '#ffb25e', .62, flicker=.22, depth=.87)
        b.light(1076, 700, 760, '#ff9f45', .20, flicker=.18)
    b.light(1650, 760, 260, '#8fb0e8', .20)
    b.layer(1., floor)
    if cua:
        b.layer(1., side_open, live=True)
        b.layer(1.0005, side_near)
    b.layer(1.45, near, blur=7)


@asset('HC-BG-002', 'Cổng và mái hiên khu lán, sáng sương', era='WW1', basis='khu lán lao động thuộc địa cạnh nhà máy thuốc súng Pháp 1916–1918, dựng khái quát', look='ww1_ben_cang')
def cong_lan(b, tuyet=True, mua=False):
    """Bên trái là hiên lán có cột chống, bên phải sân mở ra cổng gỗ trong sương. Đám đông đứng dọc từ hiên tới cổng."""
    b.floor = 890
    b.mark('thung', 470)
    b.mark('hang', 960, 875)
    b.mark('cong', 1530, 850)
    P = Persp(1500, 520, 900)
    wood = '#8e7a64'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1100, ['#93a3b6', '#c3c9cd', '#efe3cf', '#dcd8d0'], [0, .40, .66, 1.])
        g.glow(1560, 430, 620, '#ffe9bd', .85)
        g.ellipse(1560, 430, 44, 44, '#fff6df', outline=False, shade_k=0, alpha=.85)
        smoke_tex(g, R(-500, -300, 2920, 700), '#f3efe8', .5, 3.2, sx=2.6)

    def far(g):
        for x, h, w in ((1010, 330, 24), (1110, 270, 22), (1900, 300, 24)):      # ống khói nhà máy
            fill(g, L([(x - w * .5, 600), (x - w * .36, 600 - h), (x + w * .36, 600 - h), (x + w * .5, 600)]), ['#8c8f98', '#a7abb0'])
            for i in range(9):                                                   # khói đứng, nhòe dần theo gió
                u = i / 8
                soft(g, O(x + 330 * u ** 1.3, 590 - h - 130 * u, 14 + 64 * u, 12 + 34 * u), '#858993', .42 * (1 - u * .75), 8 + 20 * u)
        g.poly([(-500, 600), (-500, 520), (700, 530), (760, 500), (980, 500), (980, 540), (1300, 540), (2420, 530), (2420, 620)], '#9ba1a8', outline=False, shade_k=0)
        for i in range(15):
            bare_tree(g, 760 + i * 118 + (i % 3) * 14, 610, 230 + (i * 37 % 60), key=f'dương{i}', c='#8b8f95', w=7, spread=13, levels=5)
        mist(g, 590, 90, '#e6e4df', .7)

    def rows(g):
        """Các lán xa xếp hàng lùi dần."""
        fill(g, R(-500, 588, 2920, 300), ['#b9b8b2', '#a7a297'])
        for s, x0, x1 in ((.26, 900, 1240), (.36, 760, 1130)):
            y0, yr = P(0, 0, s)[1], P(0, 520, s)[1]
            fill(g, L([(x0, y0), (x0, yr + 60 * s), (x1, yr + 60 * s), (x1, y0)]), ['#9b968c', '#8b867c'])
            fill(g, L([(x0 - 20, yr + 66 * s), (x0 + 50 * s, yr - 130 * s), (x1 - 40 * s, yr - 130 * s), (x1 + 20, yr + 66 * s)]), ['#7b7d80', '#8a8a88'])
            if tuyet:
                snow_line(g, [(x0 + 50 * s, yr - 122 * s), (x1 - 40 * s, yr - 122 * s)], 34 * s, key=f't{s}')
            for x in range(int(x0) + 40, int(x1) - 20, int(210 * s) + 30):
                g.rect(x, yr + 150 * s, 46 * s, 66 * s, '#5d6470', outline=False, shade_k=0)
        for x in (1290, 1370, 1700, 1800, 1905, 2010, 2130, 2260):
            timber(g, [(x, 650), (x, 560)], 8, c='#7f786e')
        for y in (572, 596, 620):
            g.line([(1240, y), (1420, y)], 1.6, '#7f786e', .7)
            g.line([(1650, y), (2420, y + 8)], 1.6, '#7f786e', .7)
        mist(g, 640, 60, '#e9e8e4', .75, 'sương hai')

    def gate(g):
        fill(g, R(-500, 668, 2920, 300), ['#a8a49b', '#8f897d'])
        tex(g, R(-500, 668, 2920, 300), 'dat', 1.4, .3, 'Overlay', sx=3)
        g.poly([(1380, 960), (1470, 668), (1590, 668), (1760, 960)], '#8a8276', outline=False, shade_k=0, alpha=.7)
        for x in (1372, 1694):                                                   # trụ cổng
            contact(g, x, 764, 44, 9, .35)
            timber(g, [(x, 764), (x, 372)], 34, c='#74634f')
            if tuyet:
                snow_line(g, [(x - 20, 372), (x + 20, 372)], 16, key=f'trụ{x}')
        timber(g, [(1330, 420), (1738, 420)], 28, c='#7b6954')
        for x, k in ((1372, 1), (1694, -1)):
            timber(g, [(x + k * 14, 520), (x + k * 88, 430)], 14, c='#74634f')
        if tuyet:
            snow_line(g, [(1330, 407), (1738, 407)], 14, key='xà cổng')
        g.poly([(1500, 440), (1582, 440), (1582, 482), (1500, 482)], '#5d5a56', outline=False)   # bảng gỗ, vạch trừu tượng
        for y in (451, 461, 471):
            g.line([(1512, y), (1568 - (y % 3) * 6, y)], 2.4, '#b8b2a4', .7)
        for i in range(8):                                                       # cánh cổng mở, nan thưa
            x = 1716 + i * 24
            timber(g, [(x, 752 + i * 3), (x, 508 - i * 3)], 11, c='#806e59')
        for y0, y1 in ((540, 516), (716, 734)):
            timber(g, [(1700, y0), (1898, y1)], 14, c='#74634f')
        x = 1235                                                                 # chòi gác gỗ nhỏ
        contact(g, x, 764, 80, 10, .35)
        planks_v(g, x - 62, x + 62, 520, 766, 24, '#85735d', nails=False)
        g.rect(x - 34, 566, 68, 200, '#4d463f', outline=False, shade_k=0)
        fill(g, L([(x - 80, 528), (x, 452), (x + 80, 528)]), ['#676a6e', '#7c7d7c'])
        if tuyet:
            snow_line(g, [(x - 76, 520), (x, 456)], 13, key='chòi a')
            snow_line(g, [(x, 456), (x + 76, 520)], 13, key='chòi b')
        for i in range(7):
            x = 1960 + i * 88
            timber(g, [(x, 790), (x, 610)], 13, c='#7a6b58')
        for y in (636, 680, 726):
            g.line([(1900, y), (2420, y + 14)], 2.4, '#6f665b', .8)

    def fog(g):
        drift(g, 700, 90, '#f0efec', .42, 6, 11.)

    def facade(g):
        """Mặt lán gần: vách ván ngang, cửa, cửa sổ sáng đèn."""
        x1 = 742
        holes = [R(120, 470, 170, 140)]
        face = cut(R(-500, 250, x1 + 500, 566), *holes)
        fill(g, holes[0], ['#ffd488', '#f0a95a'])
        g.line([(150, 560), (188, 520), (214, 566)], 16, '#a8713c', .35, blur=5)
        planks_h(g, -500, x1, 250, 816, 34, wood, path=face)
        falloff(g, 420, 640, 900, '#1b1d26', .34, inner=.3)
        fill(g, R(-500, 250, x1 + 500, 190), [('#1b1a20', .62), ('#1b1a20', 0)])
        warm(g, 205, 560, 330, '#ffbe6b', .30)
        for q in ((120, 470, 290, 470), (120, 610, 290, 610), (120, 470, 120, 610), (290, 470, 290, 610), (205, 470, 205, 610), (120, 540, 290, 540)):
            timber(g, [q[:2], q[2:]], 12 if q[0] != 205 and q[1] != 540 else 7, c='#6d5b48')
        g.rect(430, 440, 170, 376, '#5b4c3d', outline=False)                     # cửa lán
        planks_v(g, 442, 588, 452, 812, 36, '#7d6a54')
        for y in (520, 730):
            timber(g, [(446, y), (584, y)], 16, c='#665440')
        g.ellipse(572, 636, 6, 6, '#b9b2a0', outline=False)
        timber(g, [(x1 - 8, 250), (x1 - 8, 818)], 24, c='#75634f')
        g.poly([(640, 470), (716, 470), (716, 560), (640, 560)], '#cfc7b3', outline=False)      # tờ thông báo
        for i in range(5):
            g.line([(650, 486 + i * 14), (704 - (i * 17 % 20), 486 + i * 14)], 2.4, '#77705f', .7)
        if tuyet:
            fill(g, S([(-500, 818), (-300, 792), (60, 802), (330, 806), (420, 812), (440, 818)]), ['#eef2f5', '#c9d2da'])

    def yard(g):
        ground(g, 760, '#8d8577', pebbles=70, top='#aaa498')
        P2 = Persp(1500, 520, 900)
        for X0, X1 in ((-190, -70), (70, 190)):                                  # vệt bánh xe
            g.poly([P2(X0, 0, .62), P2(X1, 0, .62), P2(X1, 0, 2.2), P2(X0, 0, 2.2)], '#6c655a', outline=False, shade_k=0, alpha=.35, blur=6)
        rnd = g.rng('băng')
        for _ in range(7):
            x, y = rnd.uniform(760, 2300), rnd.uniform(800, 1040)
            g.ellipse(x, y, rnd.uniform(60, 130), rnd.uniform(7, 15), '#c6d1da', outline=False, shade_k=0, alpha=.7)
            g.ellipse(x - 14, y - 2, rnd.uniform(24, 50), 4, '#f4f7f8', outline=False, shade_k=0, alpha=.8)
        deck = L([(-500, 764), (748, 764), (792, 934), (-500, 934)])
        fill(g, deck, ['#6d5d4a', '#9a866b'])
        with g.clip(deck):                                                       # ván chạy về cùng điểm tụ với sân
            k = (940 - 520) / (764 - 520)
            for i in range(52):
                x0, x1 = -900 + i * 40, -900 + (i + 1) * 40
                g.poly([(x0, 764), (x1, 764), (1500 + (x1 - 1500) * k, 940), (1500 + (x0 - 1500) * k, 940)], shade('#a08b70', rnd.uniform(-.16, .12)), outline=False, shade_k=0)
                g.line([(x0, 764), (1500 + (x0 - 1500) * k, 940)], 2.2, '#4b3e32', .6)
        if tuyet:                                                                # sương giá bám phía ngoài
            fill(g, L([(-500, 880), (792, 860), (792, 934), (-500, 934)]), [('#eef3f6', 0), ('#eef3f6', .55)])
        tex(g, deck, 'dat', 1.2, .22, 'Overlay')
        fill(g, L([(-500, 934), (792, 934), (792, 956), (-500, 956)]), ['#6b5a47', '#463a30'])
        g.line([(-500, 935), (792, 935)], 3, '#c7b496', .75)
        soft(g, R(-500, 956, 1300, 18), '#1a1518', .5, 8)
        fill(g, L([(-500, 764), (748, 764), (766, 834), (-500, 834)]), [('#1b1a20', .5), ('#1b1a20', 0)])
        if tuyet:
            for _ in range(12):
                x, y = rnd.uniform(800, 2400), rnd.uniform(775, 1200)
                w = lerp(50, 190, (y - 775) / 425)
                fill(g, S([(x - w, y), (x - w * .4, y - w * .11), (x + w * .5, y - w * .09), (x + w, y + 2), (x + w * .3, y + w * .08), (x - w * .5, y + w * .07)]), ['#f3f6f8', '#c5ced7'], a=.9)
            snow_line(g, [(-500, 938), (300, 938)], 11, key='mép hiên')
        falloff(g, 1300, 760, 1700, '#171a24', .42, inner=.25, sy=.5)
        pool(g, 1520, 800, 760, 90, '#fff0d0', .32)

    def porch(g):
        """Cột hiên và mái hiên chìa ra."""
        for x in (-210, 330, 762):
            contact(g, x, 934, 34, 6, .4)
            timber(g, [(x, 934), (x, 286)], 27, c='#7c6852')
            for k in (-1, 1):
                if x + k * 70 < 800:
                    timber(g, [(x, 372), (x + k * 76, 292)], 13, c='#6d5a46')
        roof = L([(-500, 40), (700, 40), (842, 292), (-500, 292)])
        fill(g, roof, ['#6d7075', '#898986'])
        with g.clip(roof):
            for x in range(-560, 860, 62):                                       # tôn lượn sóng
                g.line([(x, 40), (x * 1.12 - 6, 292)], 7, '#55585d', .5)
                g.line([(x + 12, 40), (x * 1.12 + 8, 292)], 5, '#b4b7b8', .35)
        tex(g, roof, 'dat', 1.6, .34, 'Overlay')
        for x, y in ((-90, 200), (510, 150)):
            fill(g, L([(x, y), (x + 80, y), (x + 92, y + 80), (x, y + 80)]), ['#8b6f58', '#77604e'], a=.45)
        timber(g, [(-500, 294), (842, 294)], 20, c='#6d5a46')
        if tuyet:
            fill(g, S([(-500, 40), (-500, 214), (-300, 236), (-60, 204), (120, 240), (340, 218), (520, 246), (690, 226), (800, 262), (786, 214), (700, 34), (300, 20), (-200, 24)]), ['#f5f7f9', '#ccd5de'], (0, 30), (0, 250))
            snow_line(g, [(-500, 284), (842, 284)], 13, key='diềm')
        rnd = g.rng('băng treo')
        for _ in range(26):
            x, h = rnd.uniform(-480, 836), rnd.uniform(12, 46)
            g.poly([(x - 3.4, 302), (x + 3.4, 302), (x, 302 + h)], '#dfeaf2', outline=False, shade_k=0, alpha=.85)

    def near(g):
        timber(g, [(-160, -300), (-160, 1400)], 120, c='#8d7a64')
        bare_tree(g, 2240, 330, 560, key='cành gần', c='#8b8178', w=30, spread=26, lean=-62, levels=5)
        if tuyet:
            fill(g, S([(-500, 1240), (-100, 1130), (300, 1180), (900, 1250), (1500, 1230), (2000, 1140), (2420, 1170), (2420, 1400), (-500, 1400)]), ['#ffffff', '#cfd9e2'])

    b.layer(.08, sky)
    b.layer(.2, far)
    b.layer(.4, rows)
    b.layer(.7, gate)
    b.layer(.78, fog, live=True)
    b.layer(.94, facade)
    b.layer(1., yard)
    b.layer(1.0, porch)
    b.layer(1.6, near, blur=9)
    b.light(205, 560, 300, '#ffc070', .34, flicker=.10, depth=.94)
    b.light(1560, 430, 620, '#ffdca4', .42, depth=.2)
    b.light(1560, 640, 700, '#fff0cf', .16)


def _front(c):
    """Bù độ tối lõi áp lên các lớp đứng trước nhân vật (độ sâu > 1)."""
    return tuple(min(255, round(v * 1.62)) for v in rgb(c))


@asset('HC-BG-003', 'Nhà ăn khu lán, bàn dài, hơi cháo', era='WW1', basis='nhà ăn tập thể bằng ván trong khu lán lao động thuộc địa Pháp 1916–1918, dựng khái quát', look='ww1_van_phong')
def nha_an(b, hoi=True, dong=True, bat=True):
    """Nhìn ngang gian nhà ăn: vách cửa sổ cao đổ nắng trưa chéo xuống, bếp chia cháo bên trái, hai dãy bàn dài phía sau, lối đi rộng phía trước.
    'ban' là chỗ đứng hoặc đặt HC-PRP-009; 'cua' là cửa ra sân bên phải. hoi: hơi nồi cháo; dong: có trời và sân ngoài cửa sổ; bat: bát trên bàn."""
    b.floor = 890
    b.mark('ban', 900)
    b.mark('cua', 1690)
    b.mark('bep', 190, 868)
    wood, WX = '#a58f72', (500, 780, 1060, 1340)
    door = R(1596, 420, 190, 420)

    def outside(g):
        g.vgrad(-500, -200, 2920, 1200, ['#dfe8ec', '#fbf4e0', '#efe7d2'], [0, .55, 1.])
        g.glow(960, 420, 900, '#fffbe9', .7)
        for x, h in ((620, 250), (700, 210), (1180, 260)):
            fill(g, L([(x - 13, 560), (x - 9, 560 - h), (x + 9, 560 - h), (x + 13, 560)]), ['#a2a3a8', '#b5b4b4'])
            for i in range(6):
                u = i / 5
                soft(g, O(x + 120 * u, 550 - h - 46 * u, 9 + 26 * u, 8 + 14 * u), '#9a9ba2', .4 * (1 - u * .7), 8)
        g.poly([(-500, 560), (300, 540), (900, 552), (1500, 536), (2420, 556), (2420, 1000), (-500, 1000)], '#c7c1b2', outline=False, shade_k=0)
        for x in (440, 860, 1400, 1700):
            bare_tree(g, x, 580, 210, key=f'sân{x}', c='#8d8a86', w=7, spread=17, levels=5)
        fill(g, R(1500, 640, 500, 300), ['#dcd5c4', '#b9b09c'])

    def wall(g):
        holes = [R(x - 86, 306, 172, 292) for x in WX] + [door]
        face = cut(R(-500, -300, 2920, 1220), *holes)
        planks_v(g, -500, 2420, -300, 920, 44, wood, 'vách ăn', path=face)
        fill(g, cut(R(-500, 706, 2920, 12), door), [shade(wood, .1), shade(wood, -.3)])
        for x in WX:
            for q in ([(x - 86, 300), (x - 86, 604)], [(x + 86, 300), (x + 86, 604)], [(x - 98, 302), (x + 98, 302)]):
                timber(g, q, 15, c=shade(wood, -.24))
            timber(g, [(x, 306), (x, 598)], 7, c=shade(wood, -.3))
            for y in (402, 500):
                timber(g, [(x - 86, y), (x + 86, y)], 6, c=shade(wood, -.3))
            fill(g, R(x - 106, 598, 212, 16), [shade(wood, .24), shade(wood, -.2)])
        for q in ([(1590, 850), (1590, 408)], [(1792, 850), (1792, 408)], [(1574, 412), (1808, 412)]):
            timber(g, q, 20, c=shade(wood, -.26))
        # giá treo nón, áo bên phải cửa
        timber(g, [(1850, 486), (2300, 486)], 13, c=shade(wood, -.3))
        for i, c in enumerate(('#6f7466', '#7d7460', '#626a72', '#74705e')):
            x = 1890 + i * 100
            _coat(g, x, 492, 200, c, f'áo ăn{i}')
        # bảng thực đơn chỉ có vạch
        fill(g, R(232, 330, 150, 190), ['#4b4a44', '#33332f'])
        timber(g, [(226, 330), (388, 330)], 9, c=shade(wood, -.2))
        for i in range(6):
            g.line([(252, 362 + i * 25), (252 + (96, 72, 104, 60, 88, 40)[i], 360 + i * 25)], 4, '#d8d3c2', .6)
        for x in WX:                                                              # nắng ăn vào mép ván
            warm(g, x, 610, 210, '#fff0cc', .24)
        fill(g, R(-500, 560, 2920, 260), [('#1c1713', 0), ('#1c1713', .42)])
        falloff(g, 920, 470, 1300, '#1f1a18', .66, inner=.18)
        fill(g, R(-500, -300, 2920, 560), [('#1c1713', .72), ('#1c1713', 0)])

    def roof(g):
        """Vì kèo gỗ lặp ngang gian nhà, ống khói bếp chọc mái."""
        planks_h(g, -500, 2420, -300, 106, 40, shade(wood, -.34), 'trần ăn')
        for x in (-330, 250, 920, 1590, 2210):
            timber(g, [(x - 320, 206), (x, 12)], 20, c=shade(wood, -.20))
            timber(g, [(x + 320, 206), (x, 12)], 20, c=shade(wood, -.20))
            timber(g, [(x, 14), (x, 214)], 18, c=shade(wood, -.16))
            for k in (-1, 1):
                timber(g, [(x + k * 14, 200), (x + k * 150, 100)], 12, c=shade(wood, -.24))
        timber(g, [(-500, 218), (2420, 218)], 30, c=shade(wood, -.12))
        falloff(g, 960, 420, 1500, '#17120f', .60, inner=.15, sy=.7)
        g.limb([(190, 640), (190, -300)], 44, 44, '#5b5a5a', outline=False)
        for y in (60, 260, 440):
            g.rect(162, y, 56, 13, '#77736e', outline=False, r=3)

    def far_tables(g):
        """Hai dãy bàn chạy ngang, ghế băng, bát sắt."""
        rnd = g.rng('bát xa')
        fill(g, R(-500, 780, 2920, 200), ['#8d7a62', '#77654f'])
        for y, h, c, x0, x1 in ((726, 78, '#9a8059', 450, 1490), (776, 100, '#b3925f', 390, 1540)):
            soft(g, R(x0, y + h, x1 - x0, 14), '#1a1410', .5, 9)
            for x in range(x0 + 40, x1, 250):
                timber(g, [(x - 24, y + h + 4), (x + 22, y + 12)], 11, c=shade(c, -.3))
                timber(g, [(x + 24, y + h + 4), (x - 22, y + 12)], 11, c=shade(c, -.25))
            fill(g, L([(x0 + 16, y - 16), (x1 - 16, y - 16), (x1, y + 2), (x0, y + 2)]), [shade(c, .40), shade(c, .18)])
            fill(g, R(x0, y + 1, x1 - x0, 13, 2), [shade(c, .04), shade(c, -.30)])
            g.line([(x0, y + 2), (x1, y + 2)], 2.4, '#fbe9c6', .75)
            if bat:
                for x in range(x0 + 60, x1 - 40, 96):
                    q = x + rnd.uniform(-14, 14)
                    fill(g, S([(q - 19, y - 24), (q - 11, y - 7), (q + 11, y - 7), (q + 19, y - 24)]), ['#f4f5ef', '#8f999d'])
                    g.ellipse(q, y - 24, 19, 4.4, '#e9dfc0', outline=False, shade_k=0)
            fill(g, R(x0 + 10, y + h * .55, x1 - x0 - 20, 11, 2), [shade(c, .05), shade(c, -.3)])            # ghế băng
        falloff(g, 960, 760, 1300, '#1f1a18', .45, inner=.3, sy=.7)

    def counter(g):
        """Quầy chia cháo: bếp gạch, hai nồi lớn, chồng bát."""
        contact(g, 150, 868, 330, 14, .5)
        bricks(g, -500, 420, 716, 866, '#a07662', 46, 20, 'bếp gạch')
        fill(g, R(-510, 698, 946, 24, 3), ['#c9c2b2', '#8f887a'])
        for x in (40, 320):
            fill(g, S([(x - 34, 862), (x - 36, 812), (x, 784), (x + 36, 812), (x + 34, 862)]), ['#2a1a14', '#8a3c18'])
            warm(g, x, 850, 110, '#ff8f3c', .6)
        for x, r, h in ((40, 104, 96), (296, 84, 80)):
            q = S([(x - r, 700 - h), (x - r * 1.04, 700 - h * .4), (x - r * .72, 698), (x + r * .72, 698), (x + r * 1.04, 700 - h * .4), (x + r, 700 - h)])
            fill(g, q, ['#93979a', '#5a5e62', '#33363a'], (x - r, 0), (x + r, 0))
            g.ellipse(x, 700 - h, r, r * .16, '#d8ccaa', outline='#a9adb0', width=7, shade_k=0)
            g.curve([(x - r * .8, 690 - h * .5), (x - r * .84, 690 - h * .8)], 5, '#d5dadd', .7)
        g.limb([(70, 604), (138, 500)], 7, 7, '#a98358', outline=False)
        for i in range(6):
            fill(g, S([(-150 + i, 690 - i * 9), (-144 + i, 700 - i * 9), (-86 + i, 700 - i * 9), (-80 + i, 690 - i * 9)]), ['#e6e8e2', '#9aa2a4'])
        falloff(g, 520, 700, 1000, '#1f1a18', .5, inner=.2)

    def steam_(g):
        for x, y, w, p in ((40, 600, 120, 'nồi a'), (296, 616, 96, 'nồi b')):
            steam(g, x, y, 430, w, '#fff8ea', .55, 5, .15, p, 40.)
        if bat:
            for x in (620, 1010, 1330):
                steam(g, x, 748, 130, 30, '#fff8ea', .26, 3, .24, f'bát {x}')

    def floor(g):
        floor_planks(g, 826, 1390, 960, 300, '#94805f', step=112)
        for x in WX:                                                              # ô nắng cửa sổ in xuống sàn
            q = x + 150
            for k in (0, 1):
                fill(g, L([(q + k * 116, 872), (q + 104 + k * 116, 872), (q + 210 + k * 138, 1010), (q + 86 + k * 138, 1010)]), [('#fff0c8', .40), ('#fff0c8', .12)], (0, 872), (0, 1010), blur=5)
        rnd = g.rng('sàn ăn')
        for _ in range(26):
            x, y = rnd.uniform(-400, 2300), rnd.uniform(870, 1150)
            g.ellipse(x, y, rnd.uniform(10, 40), rnd.uniform(2, 6), '#5d4a36', outline=False, shade_k=0, alpha=.22)
        falloff(g, 1000, 900, 1500, '#1b1512', .52, inner=.2, sy=.5)
        fade_top(g, 826, 870)

    kho = {}

    def rays(g):
        """Tia nắng qua cửa sổ: làm nhòe một lần rồi giữ ảnh, mỗi khung chỉ đổi độ sáng."""
        box = skia.Rect.MakeLTRB(360, 290, 1840, 1000)
        if not kho:
            surf = skia.Surface(int(box.width() / 2), int(box.height() / 2))
            q = type(g)(surf.getCanvas(), 0., g.light)
            q.c.scale(.5, .5)
            q.c.translate(-box.left(), -box.top())
            for x in WX:
                shaft(q, [(x - 80, 330), (x + 80, 330), (x + 420, 960), (x + 190, 960)], '#ffedc2', .34, 12)
            kho['ảnh'] = surf.makeImageSnapshot()
        p = skia.Paint(Alphaf=.88 + .12 * math.sin(g.t * .6))
        g.c.drawImageRect(kho['ảnh'], box, skia.SamplingOptions(skia.FilterMode.kLinear), p)

    def near(g):
        """Mép bàn gần máy với bát, bánh, mờ."""
        fill(g, L([(-600, 1096), (1180, 1070), (1240, 1400), (-600, 1400)]), [_front('#a88a62'), _front('#6e5638')])
        for x, y in ((40, 1086), (420, 1080), (820, 1074)):
            fill(g, S([(x - 88, y - 66), (x - 58, y - 8), (x + 58, y - 8), (x + 88, y - 66)]), [_front('#c9cdc8'), _front('#7c8486')])
            g.ellipse(x, y - 66, 88, 17, _front('#b5ab8c'), outline=_front('#8e979a'), width=8, shade_k=0)
        timber(g, [(2330, 1400), (2330, -300)], 130, c=_front('#7d6a50'))

    if dong:
        b.layer(.3, outside)
    b.layer(.74, wall)
    b.layer(.80, roof)
    b.layer(.88, far_tables)
    b.layer(.95, counter)
    if hoi:
        b.layer(.95, steam_, live=True)
    b.layer(1., floor)
    b.layer(1., rays, live=True)
    b.layer(1.5, near, blur=9)
    b.light(920, 470, 900, '#fff0cf', .26, depth=.74)
    b.light(1690, 640, 300, '#fff4dc', .34, depth=.74)
    b.light(100, 850, 260, '#ff8f3c', .30, flicker=.24, depth=.95)


@asset('HC-BG-004', 'Phòng kiểm duyệt thư', era='WW1', basis='dựng từ dấu kiểm duyệt mở thư ở Marseille; căn phòng là dàn cảnh hư cấu', look='ww1_van_phong')
def kiem_duyet(b, ban=True, rong=False, den=True):
    """Tường ngăn thư kín tới trần, trần thấp, một bàn lớn có đèn chụp xanh.
    Bàn ở độ sâu 1.02 nên người ngồi/đứng tại mark 'ban' được bàn che nửa thân; khách đứng ở 'tu' (x≥1420).
    rong=True: ngăn đã dọn sạch (1919); ban=False: bỏ bàn; den=False: đèn tắt."""
    b.floor = 890
    b.mark('ban', 900)
    b.mark('tu', 1520)
    oak = '#8c6d4c'
    LX, LY = 1196, 640                                                            # tâm chụp đèn

    def moods(g, a=.74):
        if den:
            warm(g, LX - 60, LY + 60, 620, '#e8d9a0', .34)
            falloff(g, LX - 80, LY + 20, 1180, '#0c0f12', a, inner=.12)
        else:
            falloff(g, 960, 500, 1700, '#0c0f12', .5)

    def shelves(g):
        g.c.drawRect(skia.Rect.MakeLTRB(-500, -300, 2420, 780), g.paint('#4a3a2b'))
        rnd = g.rng('ngăn')
        cw, ch = 104, 66
        for j in range(16):
            y = -290 + j * ch
            for i in range(28):
                x = -494 + i * cw
                fill(g, R(x + 5, y + 5, cw - 10, ch - 9), ['#241b17', '#3a2d23'])
                if rong and rnd.random() < .93:
                    if rnd.random() < .3:
                        g.poly([(x + 20, y + ch - 6), (x + 60, y + ch - 12), (x + 72, y + ch - 6)], '#b7ab8e', outline=False, shade_k=0, alpha=.6)
                    continue
                k = rnd.random()
                if k < .12:
                    continue
                n, xx = rnd.randint(5, 11), x + 9 + rnd.uniform(0, 8)
                if k < .62:                                                       # thư dựng đứng
                    for _ in range(n):
                        w, h = rnd.uniform(3.5, 7), rnd.uniform(.55, .84) * ch
                        g.poly([(xx, y + ch - 5), (xx + w, y + ch - 5), (xx + w + rnd.uniform(-3, 4), y + ch - 5 - h), (xx + rnd.uniform(-3, 4), y + ch - 5 - h)],
                               rnd.choice(('#d9cdae', '#c7b78f', '#b7a27a', '#e3dac2', '#a9b0b0', '#c9a98d')), outline=False, shade_k=0)
                        xx += w + rnd.uniform(.6, 2.4)
                        if xx > x + cw - 16:
                            break
                else:                                                             # chồng thư nằm, buộc dây
                    for q in range(rnd.randint(3, 6)):
                        g.rect(x + 12 + rnd.uniform(-3, 5), y + ch - 12 - q * 7, rnd.uniform(66, 78), 6, rnd.choice(('#d9cdae', '#c7b78f', '#b7a27a', '#e3dac2')), outline=False, shade_k=0)
                    g.line([(x + 50, y + ch - 5), (x + 50, y + ch - 46)], 2.4, '#7a4a38', .8)
            timber(g, [(-500, y), (2420, y)], 9, c=oak, grain=.15)
            for i in range(28):
                if rnd.random() < .55:                                            # nhãn ngăn, chỉ là vạch
                    g.rect(-494 + i * cw + 38, y - 4, 30, 9, '#d6caa8', outline=False, shade_k=0, alpha=.85)
        for i in range(29):
            x = -496 + i * cw
            timber(g, [(x, -300), (x, 780)], 11 if (i - 2) % 6 else 26, c=oak, grain=.2)
        moods(g)

    def ceiling(g):
        """Trần thấp có dầm, nén không gian xuống bàn; tủ hộc hai bên."""
        fill(g, R(-500, -300, 2920, 350), ['#4c4034', '#5e4f3f'])
        for x in range(-420, 2420, 330):
            timber(g, [(x - (960 - x) * -.10, 52), (x - (960 - x) * .30, -300)], 40, 64, c='#6b5540')
        timber(g, [(-500, 52), (2420, 52)], 26, c='#75603f')
        soft(g, R(-500, 62, 2920, 40), '#120d0c', .6, 16)
        for x0 in (-500, 1880):
            fill(g, R(x0, 560, 540, 420), ['#7f6245', '#5b4531'])
            for j in range(4):
                for i in range(4):
                    x, y = x0 + 14 + i * 132, 580 + j * 86
                    g.rect(x, y, 118, 72, shade('#7f6245', .06), outline=shade('#7f6245', -.5), width=3, r=2)
                    g.rect(x + 34, y + 16, 50, 18, '#d6caa8', outline=False, shade_k=0)
                    g.ellipse(x + 59, y + 50, 8, 5, '#b39a5c', outline=False)
            timber(g, [(x0, 556), (x0 + 540, 556)], 20, c=oak)
            rnd = g.rng(f'chồng{x0}')
            if not rong:
                for i in range(3):
                    for q in range(rnd.randint(7, 15)):
                        g.rect(x0 + 60 + i * 150 + rnd.uniform(-8, 8), 540 - q * 9, 104, 8, rnd.choice(('#d9cdae', '#c7b78f', '#b7a27a', '#e3dac2')), outline=False, shade_k=.1)
        moods(g)

    def ladder(g):
        x = 520                                                                   # thang trượt gác ray
        timber(g, [(-500, 128), (2420, 128)], 10, c='#a59a86', grain=0)
        timber(g, [(x, 860), (x + 74, 122)], 17, c='#8f724f')
        timber(g, [(x + 116, 860), (x + 176, 122)], 17, c='#8f724f')
        for i in range(9):
            u = (i + .6) / 9.4
            timber(g, [(lerp(x, x + 74, u), lerp(860, 122, u)), (lerp(x + 116, x + 176, u), lerp(860, 122, u))], 12, c='#a08058')
        contact(g, x + 60, 862, 100, 9, .5)
        moods(g, .62)

    def floor(g):
        floor_planks(g, 776, 1390, 960, 430, '#7a5f45', step=96)
        soft(g, R(-500, 768, 2920, 26), '#120d0c', .7, 10)
        fill(g, L([(360, 860), (1560, 860), (1720, 990), (220, 990)]), ['#6d3f36', '#5c332d'])          # thảm sờn dưới bàn
        g.poly([(384, 868), (1540, 868), (1686, 980), (252, 980)], '#8f6a4a', outline=False, shade_k=0, alpha=.22)
        tex(g, R(200, 850, 1560, 150), 'dat', 1.2, .3, 'Overlay', sx=2)
        falloff(g, LX - 80, 880, 1200, '#0c0f12', .74 if den else .3, sy=.5)
        if den:
            pool(g, 960, 900, 700, 110, '#e8dca4', .34)
        if not rong:
            for i, (x, y, k, c) in enumerate(((330, 884, .84, '#a8956f'), (214, 900, 1.06, '#bfae86'))):       # hai bao thư chưa mở, một ngả
                with g.at(x, y, scale=k, rot=(7, -3)[i]):
                    contact(g, 0, 0, 80, 9, .5)
                    fill(g, S([(-74, -4), (-76, -70), (-58, -118), (-22, -142), (-34, -170), (4, -160), (36, -172), (24, -142), (56, -120), (72, -66), (70, -4)]), [shade(c, .16), shade(c, -.34)], (-60, -170), (60, 0))
                    g.line([(-24, -143), (24, -143)], 7, '#6b4a34', .95)
                    for q in ((-30, -120, -40, -20), (10, -126, 4, -30), (38, -112, 46, -30)):
                        g.curve([(q[0], q[1]), ((q[0] + q[2]) / 2 - 4, (q[1] + q[3]) / 2), (q[2], q[3])], 2.6, shade(c, -.5), .5)

    def desk(g):
        c = _front('#7f5d40')
        contact(g, 900, 936, 560, 16, .7)
        fill(g, R(440, 742, 920, 190), [c, shade(c, -.40)])
        for x in (452, 1118):                                                     # hai khối ngăn kéo
            for j in range(3):
                g.rect(x, 764 + j * 56, 230, 48, shade(c, -.04), outline=shade(c, -.55), width=3, r=3, shade_k=.1)
                g.ellipse(x + 115, 790 + j * 56, 15, 5, _front('#a98f54'), outline=False)
        fill(g, R(694, 764, 412, 168), [shade(c, -.55), shade(c, -.70)])
        tex(g, R(440, 742, 920, 190), 'go', 1.2, .22, 'Overlay', rot=90)
        g.rect(414, 716, 972, 28, shade(c, .10), outline=shade(c, -.55), width=3, r=4, shade_k=0)
        g.poly([(414, 716), (1386, 716), (1352, 696), (450, 696)], shade(c, .22), outline=False, shade_k=0)
        if den:
            g.glow(LX, 706, 330, '#fff0b8', .75, sy=.16)
        rnd = g.rng('bàn')
        if not rong:
            for x, n, w in ((520, 17, 128), (668, 9, 118), (1296, 12, 104)):
                for q in range(n):
                    g.rect(x - w / 2 + rnd.uniform(-7, 7), 698 - q * 8, w, 7, _front(rnd.choice(('#d9cdae', '#c7b78f', '#b7a27a', '#e3dac2'))), outline=False, shade_k=0)
                    g.line([(x - w / 2, 705 - q * 8), (x + w / 2, 705 - q * 8)], 1.2, '#5a4a36', .5)
            g.line([(520, 700), (520, 562)], 3.4, '#8a5140', .9)
        # đèn chụp xanh
        g.ellipse(LX, 704, 46, 9, _front('#8d7440'), outline=shade(_front('#8d7440'), -.6), width=2.4)
        g.line([(LX, 700), (LX, 636)], 9, _front('#8d7440'))
        fill(g, S([(LX - 72, 650), (LX - 56, 614), (LX - 24, 598), (LX + 24, 598), (LX + 56, 614), (LX + 72, 650), (LX, 656)]), ['#7fe0a6', '#2f8f62'] if den else ['#5a8f76', '#2c5a47'])
        g.curve([(LX - 50, 622), (LX - 22, 607), (LX + 14, 605)], 5, '#e4ffe9', .6 if den else .25)
        if den:
            g.poly([(LX - 68, 651), (LX + 68, 651), (LX + 52, 660), (LX - 52, 660)], '#fffbe0', outline=False, shade_k=0)

    def near(g):
        for q in range(26):
            g.rect(-420 + (q * 37 % 17), 1130 - q * 16, 520, 15, shade('#e3dac2', -(q * 13 % 7) * .04), outline=False, shade_k=0)
        for q in range(18):
            g.rect(1900 + (q * 29 % 19), 1160 - q * 16, 460, 15, shade('#d9cdae', -(q * 11 % 6) * .05), outline=False, shade_k=0)

    b.layer(.62, shelves)
    b.layer(.80, ceiling)
    b.layer(.86, ladder)
    b.layer(1., floor)
    if ban:
        b.layer(1.02, desk)
    if not rong:
        b.layer(1.7, near, blur=10)
    if den:
        b.light(LX, LY + 10, 170, '#7dffb4', .50, flicker=.05, depth=1.02 if ban else 1.)
        b.light(LX - 40, LY + 60, 560, '#ffedb0', .42, flicker=.05, depth=.9)


@asset('HC-BG-005', 'Sân nhà máy, ống khói, đường goòng, sương', era='WW1', basis='nhà máy thuốc súng quốc gia Pháp 1916–1918: xưởng mái răng cưa, đường ray khổ hẹp, ống khói gạch; dựng khái quát', look='ww1_ben_cang')
def san_nha_may(b, khoi=True, suong=1., mo_cua=False):
    """Đường goòng chạy ngang dưới chân nhân vật rồi uốn vào cổng xa bên trái; xưởng răng cưa lùi dần bên phải; cầu ống bắc ngang trên cao; chuông xưởng.
    khoi: ống khói còn nhả khói; suong: 0..1; mo_cua: cửa sổ xưởng mở toang (ngày chuông mười một giờ)."""
    b.floor = 892
    b.mark('cong', 420, 838)
    b.mark('goong', 1240)
    b.mark('chuong', 850, 850)
    P = Persp(330, 600, 892)
    brick = '#a5705c'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#9fabb8', '#c5c8c6', '#efdfc4', '#e2dccf'], [0, .45, .84, 1.])
        g.glow(240, 540, 760, '#ffe6b8', .85)
        smoke_tex(g, R(-500, -300, 2920, 900), '#f4efe6', .55, 3., sx=2.6)

    def stacks(g):
        for x, h, w in ((640, 470, 40), (800, 560, 46), (930, 420, 38), (1500, 520, 44), (2050, 470, 42)):
            q = L([(x - w * .5, 640), (x - w * .33, 640 - h), (x + w * .33, 640 - h), (x + w * .5, 640)])
            fill(g, q, ['#a98d84', '#8b7470', '#9b8882'], (x - w / 2, 0), (x + w / 2, 0))
            g.c.save(); g.c.clipPath(q)
            for k in range(20):
                g.line([(x - w, 640 - h + k * 28), (x + w, 640 - h + k * 28)], 2, '#7c655f', .35)
            g.c.restore()
            g.rect(x - w * .42, 640 - h - 7, w * .84, 16, '#7c6661', outline=False, r=2)
            for k in (.30, .36):
                g.line([(x - w * .4, 640 - h * (1 - k)), (x + w * .4, 640 - h * (1 - k))], 5, '#cfc3b8', .6)
        g.poly([(-500, 640), (-500, 566), (-120, 572), (140, 560), (180, 588), (560, 584), (560, 540), (1000, 540), (1000, 580), (2420, 560), (2420, 700), (-500, 700)], '#a3a5a8', outline=False, shade_k=0)
        for x in (1080, 1240, 1390):                                              # bồn chứa tròn
            fill(g, R(x - 60, 540, 120, 110), ['#b5b3af', '#8b8b8d'], (x - 60, 0), (x + 60, 0))
            g.ellipse(x, 540, 60, 13, '#c4c2bc', outline=False, shade_k=0)
        mist(g, 640, 80, '#ece6db', .75, 'sương ống')

    def smokes(g):
        for x, h, k in ((640, 470, 0), (1500, 520, 2)):
            smoke(g, x + 4, 640 - h, 170, 62, '#77757e', .70, 8, .035, f'khói{k}', 300)

    def shops(g):
        """Dãy xưởng mái răng cưa lùi về điểm tụ bên trái."""
        fill(g, R(-500, 660, 2920, 400), ['#aaa396', '#8e8577'])
        zz = P.depth(.20, 1.02, 7)
        X = 640
        for i in range(7):
            s0, s1 = zz[i], zz[i + 1]
            a, c = P(X, 0, s0), P(X, 0, s1)
            H = 380
            wall_ = L([P(X, 0, s0), P(X, H, s0), P(X, H, s1), P(X, 0, s1)])
            fill(g, wall_, [shade(brick, .16 - .03 * i), shade(brick, -.12 - .02 * i)], (a[0], 0), (c[0], 0))
            tex(g, wall_, 'dat', 1.2, .34, 'Overlay')
            g.c.save(); g.c.clipPath(wall_, skia.ClipOp.kIntersect, True)
            for k in range(26):                                                   # mạch gạch theo phối cảnh
                g.line([P(X, k * 15, s0), P(X, k * 15, s1)], 1.4 * s1 + .3, '#6f473c', .32)
            g.c.restore()
            m = lerp(s0, s1, .42)
            tooth = [P(X, H, s0), P(X, H + 190, lerp(s0, s1, .16)), P(X, H, s1)]             # răng cưa: mặt kính dựng, mặt mái dốc
            fill(g, L(tooth), ['#8e8b8c', '#6c6a6e'])
            g.line(tooth, 7 * s1 + 1, '#57545a')
            u0, u1 = lerp(s0, s1, .24), lerp(s0, s1, .74)
            fill(g, L(P.quad(X, X, 120, 300, u0, u1)), ['#e9c98a', '#c79a5e'] if mo_cua else ['#7d8a93', '#59646e'])
            for q in (.33, .66):
                v = lerp(u0, u1, q)
                g.line([P(X, 120, v), P(X, 300, v)], 3 * s1 + .8, '#4d4a48')
            for y in (180, 240):
                g.line([P(X, y, u0), P(X, y, u1)], 3 * s1 + .6, '#4d4a48')
            g.line([P(X, 118, u0), P(X, 118, u1)], 10 * s1, '#cfc4b0')
        # nhà bốc hàng thấp bên phải: mái tôn, cột, kiện hàng
        fill(g, R(1560, 560, 900, 160), ['#5e5f66', '#75726f'])
        for i in range(9):
            x = 1590 + i * 104
            w, h = 70 + (i * 23 % 26), 44 + (i * 37 % 40)
            fill(g, R(x, 716 - h, w, h), [('#a68a63', '#8f7a5c', '#96846a')[i % 3], '#6d5b43'])
            g.line([(x, 716 - h * .5), (x + w, 716 - h * .5)], 3, '#54442f', .6)
        for x in range(1552, 2440, 148):
            timber(g, [(x, 724), (x, 556)], 13, c='#6f6458')
        fill(g, R(1520, 716, 940, 26), ['#b0a999', '#857d6e'])
        fill(g, L([(1520, 562), (1590, 492), (2460, 492), (2460, 562)]), ['#8b8e92', '#6e7075'])
        for x in range(1600, 2460, 34):
            g.line([(x, 494), (x - 14, 560)], 2, '#5b5d62', .5)
        g.line([(1518, 563), (2460, 563)], 7, '#55565b')
        # cổng xưởng xa bên trái
        for x in (196, 470):
            bricks(g, x - 22, x + 22, 520, 704, brick, 15, 8, f'trụ{x}')
            g.rect(x - 28, 508, 56, 15, '#c7bba6', outline=False)
            g.ellipse(x, 498, 11, 11, '#c7bba6', outline=False)
        for x in range(222, 330, 15):
            g.line([(x, 700), (x, 556 + abs(x - 276) * .3)], 3.4, '#5a565a')
        for i in range(6):
            g.line([(454 - i * 5, 700 + i * 5), (454 - i * 5, 560 + i * 3)], 3.4, '#5a565a')
        for y in (592, 672):
            g.line([(220, y), (330, y)], 4.4, '#5a565a')
        rubble(g, -500, 174, 588, 706, '#9b9182', 34, 'tường rào')
        g.rect(-500, 578, 676, 13, '#bdb3a0', outline=False)
        mist(g, 690, 60, '#ece6db', .62, 'sương xưởng')

    def pipes(g):
        """Cầu ống bắc ngang trên cao, cột thép, chuông xưởng treo giá."""
        steel = '#6b6a6c'
        for x in (610, 1760):
            contact(g, x, 852, 44, 8, .4)
            for k in (-26, 26):
                timber(g, [(x + k, 852), (x + k * .7, 210)], 13, c=steel, grain=0)
            for i in range(7):
                y = 830 - i * 88
                g.line([(x - 25, y), (x + 22, y - 84)], 5, shade(steel, -.2))
                g.line([(x - 24, y - 84), (x + 24, y - 84)], 5, shade(steel, -.1))
        for y, w, c in ((196, 40, '#8b8478'), (238, 26, '#a07a5c'), (158, 22, '#76797c')):
            g.limb([(-600, y + 8), (610, y), (1760, y), (2520, y + 10)], w, w, c, outline=False)
            g.line([(-600, y + 8 - w * .28), (610, y - w * .28), (1760, y - w * .28), (2520, y + 10 - w * .28)], w * .16, shade(c, .4), .6)
            for x in range(-420, 2420, 236):
                g.rect(x, y - w * .62 + 4, 14, w * 1.24, shade(c, -.22), outline=False, r=2)
        x = 850                                                                   # giá chuông
        contact(g, x, 852, 70, 8, .4)
        for k in (-46, 46):
            timber(g, [(x + k, 852), (x + k * .8, 560)], 15, c='#75614c')
        timber(g, [(x - 62, 566), (x + 62, 566)], 17, c='#806b54')
        fill(g, S([(x - 30, 636), (x - 22, 596), (x, 582), (x + 22, 596), (x + 30, 636)]), ['#d2ab62', '#7d5f30'], (x - 30, 0), (x + 30, 0))
        g.ellipse(x, 640, 6, 6, '#5b4626', outline=False)
        g.line([(x, 646), (x + 3, 730)], 3, '#bfae8a')

    def fog(g):
        drift(g, 760, 130, '#f2ece2', .52 * suong, 5, 9.)

    def yard(g):
        ground(g, 772, '#938b7d', pebbles=110, top='#a8a092')
        rnd = g.rng('đá rải')
        for _ in range(160):
            x, y = rnd.uniform(-480, 2400), rnd.uniform(846, 950)
            g.ellipse(x, y, rnd.uniform(3, 9), rnd.uniform(2, 4.6), shade('#8d8577', rnd.uniform(-.35, .3)), outline=False, shade_k=0, alpha=.8)

        def track(off):                                                           # đường cong của một thanh ray
            return [(2460, 892 + off * .55), (1500, 892 + off * .55), (1050, 890 + off * .5), (760, 868 + off * .42), (560, 822 + off * .30), (440, 766 + off * .18), (376, 712 + off * .10)]
        up, dn = track(-22), track(30)
        for i in range(56):                                                       # tà vẹt
            u = i / 55
            k = u * 6
            j = min(5, int(k))
            f = k - j
            a = (lerp(up[j][0], up[j + 1][0], f), lerp(up[j][1], up[j + 1][1], f))
            d = (lerp(dn[j][0], dn[j + 1][0], f), lerp(dn[j][1], dn[j + 1][1], f))
            w = lerp(26, 5, u ** 1.6)
            g.poly([(a[0] - w * .4, a[1] - 5), (a[0] + w * .4, a[1] - 5), (d[0] + w * .7, d[1] + 6), (d[0] - w * .5, d[1] + 6)], '#6a5642', outline=False, shade_k=0, alpha=.9)
        for q in (up, dn):
            g.curve([(x, y + 3) for x, y in q], 8, '#4a4441')
            g.curve(q, 5, '#a8a29a')
            g.curve([(x, y - 1.4) for x, y in q], 1.8, '#f0e8da', .85)
        for x, y, w in ((1700, 1000, 150), (360, 960, 120), (2100, 940, 90)):      # vũng nước
            g.ellipse(x, y, w, w * .11, '#c9d0d2', outline=False, shade_k=0, alpha=.75)
            g.ellipse(x - w * .2, y - 2, w * .5, w * .04, '#fbf3e2', outline=False, shade_k=0, alpha=.7)
        pool(g, 420, 800, 700, 80, '#ffeac2', .45)
        falloff(g, 760, 820, 1700, '#1c1f28', .46, inner=.25, sy=.5)
        fade_top(g, 772, 836)

    def near(g):
        """Ống thép có van và đống thùng gỗ sát máy."""
        fill(g, L([(-700, 1010), (90, 1040), (170, 1400), (-700, 1400)]), [_front('#8b8578'), _front('#5f594f')])
        for k in range(3):
            g.limb([(-700, 1030 + k * 62), (110 + k * 16, 1050 + k * 66)], 40, 40, _front(('#8a7f72', '#a07a5c', '#7a7c80')[k]), outline=False)
        for x, y, w, h in ((1900, 1080, 330, 330), (2130, 900, 300, 190)):
            fill(g, R(x, y, w, h), [_front('#a3845e'), _front('#6d5538')])
            for k in (.33, .66):
                g.line([(x, y + h * k), (x + w, y + h * k)], 8, _front('#4a3825'))

    b.layer(.08, sky)
    b.layer(.24, stacks)
    if khoi:
        b.layer(.24, smokes, live=True)
    b.layer(.62, shops)
    if suong > 0:
        b.layer(.70, fog, live=True)
    b.layer(.92, pipes)
    b.layer(1., yard)
    b.layer(1.55, near, blur=9)
    b.light(240, 560, 560, '#ffdca4', .46, depth=.24)
    b.light(330, 700, 620, '#fff0cf', .20)


@asset('HC-BG-006', 'Quầy bưu điện quân sự gỗ, lưới sắt', era='WW1', basis='quầy bưu vụ quân sự miễn cước thời Thế chiến I: quầy gỗ, chấn song, tủ ngăn, cân thư; dựng khái quát, không có biển hiệu thật', look='ww1_van_phong')
def quay_buu(b, den=True, mo=1, nguoi=False):
    """Quầy gỗ sồi có ba ô cửa lưới chiếm hai phần ba khung bên phải, đèn chụp trên từng ô; bên trái là khoảng chờ có ghế băng và cửa kính.
    'quay' là chỗ khách đứng trước ô giữa; 'trong' là chỗ nhân viên đứng sau lưới. mo: số thứ tự ô đang mở (0..2); nguoi: bóng nhân viên sau ô mở."""
    b.floor = 892
    b.mark('quay', 1130)
    b.mark('trong', 1330, 830)
    oak, CX = '#8f6a45', (960, 1330, 1700)

    def arch(x, w=128, top=318):
        return L([(x - w, 676), *[(x - w * math.cos(a * math.pi / 14), top + 100 - 100 * math.sin(a * math.pi / 14)) for a in range(15)], (x + w, 676)])

    def back(g):
        """Phòng sau quầy: kệ kiện hàng và tủ chia thư."""
        fill(g, R(-500, -300, 2920, 1220), ['#7d6e56', '#5d5040'])
        rnd = g.rng('kiện')
        for j in range(5):
            y = 250 + j * 122
            for x in range(640, 2420, 118):
                k = rnd.random()
                if k < .45:
                    w, h = rnd.uniform(60, 100), rnd.uniform(44, 88)
                    c = rnd.choice(('#b3936a', '#a08560', '#c2a878', '#8f8570'))
                    fill(g, R(x + 6, y - h, w, h, 2), [shade(c, .15), shade(c, -.22)])
                    g.line([(x + 6 + w * .5, y - h), (x + 6 + w * .5, y)], 3, '#5b4a34', .7)
                    g.line([(x + 6, y - h * .5), (x + 6 + w, y - h * .5)], 3, '#5b4a34', .7)
                elif k < .85:
                    n = rnd.randint(4, 10)
                    for q in range(n):
                        fill(g, R(x + 10 + rnd.uniform(-3, 3), y - 8 - q * 7.4, 84, 6.4), rnd.choice(('#e2d4b2', '#d2c198', '#ece0c2')))
            timber(g, [(620, y + 6), (2420, y + 6)], 14, c='#6e5439')
        for x in range(640, 2430, 356):
            timber(g, [(x, 120), (x, 900)], 17, c='#6e5439')
        warm(g, CX[mo], 500, 420, '#ffdf9a', .35)
        falloff(g, 1330, 520, 1100, '#120e0c', .55, inner=.2)

    def wall(g):
        """Vách khoảng chờ: cửa kính, ghế băng, bảng thông báo toàn vạch."""
        fill(g, R(-500, -300, 1180, 1220), ['#b9ab8a', '#a3936f'])
        tex(g, R(-500, -300, 1180, 1220), 'may', 2.4, .35, 'Overlay')
        planks_v(g, -500, 680, 640, 920, 40, '#86684a', 'chân tường')
        timber(g, [(-500, 638), (680, 638)], 18, c='#75593d')
        fill(g, R(-60, 330, 240, 560), ['#7d6145', '#5c4630'])                      # cửa ra phố
        fill(g, R(-32, 362, 184, 268), ['#dfe5e6', '#c5c9c4'])
        for x in (30, 90):
            g.line([(x, 362), (x, 630)], 6, '#6b523a')
        g.line([(-32, 496), (152, 496)], 6, '#6b523a')
        g.ellipse(160, 690, 9, 9, '#c9a65c', outline=False)
        for x, y, w, h, c in ((292, 380, 118, 152, '#ddd2b4'), (424, 360, 132, 98, '#cfc29e'), (428, 474, 104, 124, '#e5dbbf')):
            fill(g, R(x, y, w, h), [shade(c, .06), shade(c, -.1)])
            for i in range(int(h / 18) - 1):
                g.line([(x + 12, y + 18 + i * 17), (x + w - 14 - (i * 23 % 30), y + 18 + i * 17)], 3, '#6b604a', .6)
        g.c.drawPath(O(560, 250, 46, 46), g.paint('#e8dfc6'))                      # đồng hồ treo, không số
        g.c.drawPath(O(560, 250, 46, 46), g.stroke_paint('#5c4630', 9))
        for i in range(12):
            a = i * math.pi / 6
            g.line([(560 + 34 * math.cos(a), 250 + 34 * math.sin(a)), (560 + 39 * math.cos(a), 250 + 39 * math.sin(a))], 3, '#4a3b2a')
        g.line([(560, 250), (560, 222)], 4, '#3a2f24')
        g.line([(560, 250), (582, 262)], 4, '#3a2f24')
        fill(g, R(-500, -300, 1180, 620), [('#1c1612', .6), ('#1c1612', 0)])
        falloff(g, 640, 640, 1200, '#1a1412', .5, inner=.2)
        warm(g, 60, 500, 420, '#eef2f2', .25)

    def screen(g):
        """Khung quầy phía trên: chấn song đồng, ba ô vòm, diềm gỗ."""
        fill(g, cut(R(690, 118, 1800, 560), *[arch(x) for x in CX], R(1880, 306, 600, 372)), [shade(oak, .12), shade(oak, -.2)])
        tex(g, cut(R(690, 118, 1800, 190), R(0, 0, 1, 1)), 'go', 1.2, .35, 'Overlay', rot=90)
        planks_v(g, 676, 2490, -300, 106, 92, shade(oak, -.10), 'vách trên quầy', nails=False)
        fill(g, R(676, -300, 1814, 406), [('#17110d', .72), ('#17110d', .10)])
        for y, w in ((118, 26), (150, 10), (292, 9)):
            timber(g, [(676, y), (2480, y)], w, c=shade(oak, .08))
        for x in (690, 776, 1145, 1515, 1885):
            timber(g, [(x, 126), (x, 690)], 24, c=shade(oak, .02))
            g.ellipse(x, 208, 13, 13, shade(oak, .3), outline=False)
        for i, x in enumerate(CX):
            half = i == mo
            for k in range(-3, 4):                                                # chấn song; ô mở có khoảng trống dưới
                y0 = 418 - 100 * math.sqrt(1 - (k * 34 / 128) ** 2)
                g.line([(x + k * 34, y0), (x + k * 34, 560 if half else 676)], 5, '#b58f4c')
                g.line([(x + k * 34 - 1.4, y0 + 4), (x + k * 34 - 1.4, 556 if half else 672)], 1.6, '#f3d793', .8)
            for y in (440, 560) if half else (440, 560, 662):
                g.line([(x - 124, y), (x + 124, y)], 6, '#a07c3e')
            q = arch(x)
            g.c.drawPath(q, g.stroke_paint(shade(oak, -.35), 11))
            g.c.drawPath(q, g.stroke_paint(shade(oak, .22), 4))
            g.poly([(x - 56, 262), (x + 56, 262), (x + 56, 284), (x - 56, 284)], '#d9cba6', outline=False, shade_k=0)          # bảng tên ô chỉ là vạch
            g.line([(x - 40, 273), (x + (28, 12, 34)[i], 273)], 4, '#5b4a34', .8)
        for x in range(1920, 2440, 34):
            g.line([(x, 306), (x, 678)], 5, '#b58f4c')
        falloff(g, 1330, 540, 1100, '#120e0c', .5, inner=.2)

    def lamps(g):
        for i, x in enumerate(CX):
            r = 1.2 * math.sin(g.t * .8 + i)
            with g.at(x, 118, rot=r):
                g.line([(0, 0), (0, 96)], 4, '#3a332c')
                on = den and i == mo
                if on:
                    g.glow(0, 128, 90, '#ffdf9a', .8)
                fill(g, L([(-14, 92), (14, 92), (46, 124), (-46, 124)]), ['#4e6b58', '#2f4438'])
                if on:
                    g.ellipse(0, 125, 40, 6, '#fff1c9', outline=False, shade_k=0)

    def clerk(g):
        x = CX[mo]
        soft(g, S([(x - 70, 700), (x - 62, 610), (x - 26, 580), (x + 26, 580), (x + 62, 610), (x + 70, 700)]), '#2a221c', .85, 6)
        soft(g, O(x, 536, 33, 40), '#2a221c', .85, 5)

    def counter(g):
        """Mặt quầy và thân quầy gỗ ô pa-nô; cân thư, dấu, bó thư ở hai đầu."""
        contact(g, 1580, 890, 960, 16, .55)
        fill(g, R(672, 700, 1820, 192), [shade(oak, .02), shade(oak, -.38)])
        tex(g, R(672, 700, 1820, 192), 'go', 1.3, .4, 'Overlay')
        for x in range(700, 2440, 184):
            fill(g, R(x, 734, 152, 126, 2), [shade(oak, -.26), shade(oak, -.08)])
            fill(g, R(x + 14, 748, 124, 98, 2), [shade(oak, .08), shade(oak, -.18)])
        fill(g, R(672, 868, 1820, 24), [shade(oak, -.3), shade(oak, -.55)])
        fill(g, R(648, 676, 1860, 30, 5), [shade(oak, .34), shade(oak, -.08)])
        g.line([(652, 680), (2500, 680)], 3.4, '#ffdfae', .75)
        for x in (1010, 1290, 1650):                                              # mặt gỗ mòn chỗ tì tay
            g.ellipse(x, 690, 90, 8, '#e0b98a', outline=False, shade_k=0, alpha=.4, blur=6)
        x = 790                                                                   # cân thư đĩa đồng
        fill(g, R(x - 44, 662, 88, 16, 3), ['#6d5038', '#46331f'])
        g.limb([(x, 662), (x, 600)], 8, 6, '#b58f4c', outline=False)
        g.line([(x - 48, 606), (x + 48, 598)], 5, '#c9a65c')
        for k, y in ((-48, 606), (48, 598)):
            g.line([(x + k, y), (x + k - 16, y + 36)], 1.8, '#c9a65c')
            g.line([(x + k, y), (x + k + 16, y + 36)], 1.8, '#c9a65c')
            fill(g, S([(x + k - 22, y + 36), (x + k - 13, y + 45), (x + k + 13, y + 45), (x + k + 22, y + 36)]), ['#e6c67c', '#8a6a34'])
        _bundle(g, 1560, 678, 6, 34, 'bó quầy', '#e2d4b2')
        for q in range(5):
            fill(g, R(1880 + (q * 13 % 9), 670 - q * 7, 92, 6.6), ('#e2d4b2', '#d2c198')[q % 2])
        falloff(g, 1300, 700, 1200, '#120e0c', .5, inner=.25)
        if den:
            warm(g, CX[mo], 680, 330, '#ffd892', .5)

    def floor(g):
        floor_planks(g, 820, 1390, 780, 330, '#8b745a', step=126)
        fill(g, L([(-60, 892), (180, 892), (330, 1090), (-10, 1090)]), [('#eef0ea', .34), ('#eef0ea', 0)], (0, 892), (0, 1090), blur=8)
        if den:
            pool(g, 1250, 930, 560, 80, '#ffd892', .40)
        falloff(g, 1130, 900, 1400, '#17110e', .56, inner=.2, sy=.5)
        fade_top(g, 820, 862)

    def bench(g):
        """Ghế băng khoảng chờ, có gói giấy bỏ quên."""
        contact(g, 440, 874, 200, 9, .45)
        for x in (282, 584):
            fill(g, R(x, 806, 18, 66), ['#7a5d40', '#523d29'])
        timber(g, [(296, 846), (590, 846)], 9, c='#6e5236')
        fill(g, R(258, 786, 366, 20, 3), ['#b08a60', '#7a5c3e'])
        g.line([(262, 788), (620, 788)], 2.4, '#e0bd8c', .7)
        fill(g, R(520, 752, 72, 35, 3), ['#c2a878', '#94794f'])
        g.line([(556, 752), (556, 786)], 2.6, '#5b4a34')
        g.line([(520, 768), (592, 768)], 2.6, '#5b4a34')

    def near(g):
        """Bao thư và cột sát máy bên trái."""
        if True:
            _sack(g, -120, 1390, 620, 1., 'bao gần', _front('#a08a64'))
        fill(g, R(2290, -300, 260, 1700), [_front('#6e5236'), _front('#4a3724')])

    b.layer(.70, back)
    b.layer(.84, wall)
    if nguoi:
        b.layer(.90, clerk)
    b.layer(.94, screen)
    b.layer(.94, lamps, live=True)
    b.layer(.97, counter)
    b.layer(1., floor)
    b.layer(1., bench)
    b.layer(1.6, near, blur=10)
    if den:
        b.light(CX[mo], 250, 230, '#ffdf9a', .50, flicker=.05, depth=.94)
        b.light(CX[mo] - 60, 620, 520, '#ffd08a', .32, flicker=.05, depth=.97)
    b.light(60, 500, 420, '#eef4f4', .24, depth=.84)


@asset('HC-BG-007', 'Khoảnh nghĩa trang nhỏ ngoài tường, cọc gỗ trong sương giá', era='WW1', basis='khoảnh chôn cất nhỏ cạnh khu lao động ở Pháp mùa đông 1917; cọc gỗ trơn, không ký hiệu tôn giáo hay tên người thật', look='ww1_binh_minh')
def nghia_trang(b, suong=1., hoa=False):
    """Chân trời thấp, trời rất rộng. Tường đá chạy chéo từ phải gần vào giữa xa; các hàng cọc gỗ thấp dần trong cỏ sương giá.
    'coc' là chiếc cọc mới, đất còn sẫm. hoa: có bó cành khô đặt ở chân cọc."""
    b.floor = 896
    b.mark('coc', 1180, 880)
    b.mark('dung', 860)

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#8fa3b8', '#bcc6cc', '#ecdcc4', '#f2d9b8'], [0, .5, .86, 1.])
        g.glow(640, 600, 820, '#ffe0ac', .9)
        g.ellipse(640, 588, 34, 34, '#fff3d6', outline=False, shade_k=0)
        smoke_tex(g, R(-500, -300, 2920, 860), '#fbf3e6', .45, 3.4, sx=4.)

    def fields(g):
        g.poly([(-500, 634), (-60, 618), (420, 630), (900, 616), (1500, 632), (2420, 612), (2420, 800), (-500, 800)], '#aab0ae', outline=False, shade_k=0)
        for i in range(13):                                                       # hàng dương xa
            x = -430 + i * 92 + (i * 31 % 23)
            h = 128 + (i * 17 % 44)
            fill(g, S([(x - 5, 640), (x - 15, 640 - h * .3), (x - 10, 640 - h * .75), (x, 640 - h), (x + 10, 640 - h * .72), (x + 15, 640 - h * .3), (x + 5, 640)]), ['#a5adad', '#8e989b'], a=.8)
        for x, w in ((1700, 150), (1880, 110)):                                    # mái làng xa, tháp vuông trơn
            g.poly([(x - w, 640), (x - w, 604), (x - w * .5, 574), (x + w * .5, 574), (x + w, 604), (x + w, 640)], '#a2a6a8', outline=False, shade_k=0)
        mist(g, 644, 60, '#f2e8d8', .8, 'sương đồng')

    def wall(g):
        """Tường rào đá của khu lán, chéo sâu; vài cây trụi phía sau."""
        for x, h, k in ((1330, 380, 'a'), (1640, 460, 'b'), (2010, 560, 'c')):
            bare_tree(g, x, 700, h, key=f'sau tường{k}', c='#817c7a', w=17, spread=23, levels=6)
        q = [(1010, 664), (1010, 628), (2440, 420), (2440, 860), ]
        rubble(g, 1000, 2440, 410, 870, '#a59b8c', 58, 'tường đá', path=L(q))
        fill(g, L(q), [('#6f6a70', .30), ('#6f6a70', 0)], (1010, 0), (2300, 0))
        g.line([(1006, 628), (2440, 418)], 17, '#c2b8a6')
        g.line([(1006, 621), (2440, 406)], 8, '#f3f5f4', .95)
        falloff(g, 640, 640, 1900, '#262a36', .38, inner=.3)

    def ground_(g):
        """Nền cỏ sương giá, luống đất thấp, đường mòn."""
        fill(g, L([(-500, 668), (1010, 664), (2440, 846), (2440, 1390), (-500, 1390)]), ['#d6dbd8', '#b6b9ad', '#97967f'], (0, 664), (0, 1150))
        tex(g, R(-500, 660, 2920, 740), 'dat', 1.5, .36, 'Overlay', sx=2.2)
        fill(g, L([(470, 668), (500, 668), (590, 730), (700, 800), (960, 930), (700, 960), (520, 820), (500, 730)]), ['#b9ae97', '#978a70'], a=.7, blur=7)
        rnd = g.rng('cỏ giá')
        for j in range(9):                                                        # cỏ phủ sương
            y = 690 + j * j * 6.2
            grass(g, -480, 2420, y, 9 + j * 3.4, ('#dfe5e1', '#a9ad92')[j % 2], f'cỏ giá{j}', 170, 1.6 + j * .16, jitter=8 + j * 2)
        falloff(g, 760, 720, 1700, '#23283a', .42, inner=.25, sy=.6)

    def stakes(g):
        """Hàng cọc xa dần; mỗi cọc là một tấm ván đẽo vát đầu, khắc vài vạch."""
        rnd = g.rng('cọc')
        rows_ = ((708, .34, 8, 640, 104), (742, .46, 8, 420, 150), (792, .64, 7, 180, 222))
        for y, s, n, x0, dx in rows_:
            for i in range(n):
                x = x0 + i * dx + rnd.uniform(-8, 8)
                if 540 < x < 740 and y > 720:
                    continue
                g.ellipse(x + 44 * s, y + 4 * s, 92 * s, 15 * s, '#8d8570', outline=False, shade_k=0, alpha=.85)       # luống đất
                g.ellipse(x + 44 * s, y - 2 * s, 80 * s, 9 * s, '#dfe4e2', outline=False, shade_k=0, alpha=.7)
                self_(g, x, y, s, rnd.uniform(-5, 5), '#7d6a56')

    def self_(g, x, y, s, r, c):
        with g.at(x, y, rot=r, scale=s):
            fill(g, L([(-17, 6), (-19, -116), (-6, -138), (17, -124), (18, 6)]), [shade(c, .26), shade(c, -.12)], (-18, 0), (18, 0))
            for k in (-8, 1, 9):
                g.line([(k, -112), (k + 1, 0)], 1.8, shade(c, -.4), .5)
            for k, w in enumerate((20, 14, 18, 9)):                              # vài vạch khắc thay cho tên
                g.line([(-11, -104 + k * 13), (-11 + w, -104 + k * 13)], 3, '#33291f', .8)
            g.line([(-19, -117), (-6, -139), (17, -125)], 5, '#f4f7f7', .95)
            g.line([(-18, -112), (-17, 0)], 3, '#f4f7f7', .5)

    def fog(g):
        drift(g, 730, 80, '#f7eee0', .50 * suong, 6, 7., 'sương mộ', 460)

    def front(g):
        """Mảnh đất trước mặt với chiếc cọc mới."""
        ground(g, 800, '#a39d86', pebbles=40, top='#b3b2a2')
        for j in range(5):
            grass(g, -480, 2420, 826 + j * 62, 24 + j * 7, ('#e3e8e4', '#a5a98c')[j % 2], f'cỏ gần{j}', 120, 2.4, jitter=16)
        x, y = 1180, 880
        contact(g, x + 190, y + 26, 200, 12, .4)
        fill(g, S([(x + 4, y + 22), (x + 34, y - 10), (x + 110, y - 34), (x + 210, y - 40), (x + 310, y - 20), (x + 362, y + 20), (x + 250, y + 34), (x + 100, y + 33)]), ['#a08660', '#6d573d', '#4d3c2a'])
        rnd = g.rng('đất mới')
        for _ in range(46):
            u = rnd.uniform(-1, 1)
            v = rnd.uniform(0, 1)
            g.ellipse(x + 184 + 166 * u, y + 24 - 56 * v * (1 - u * u), rnd.uniform(5, 14), rnd.uniform(3, 7), shade('#755d40', rnd.uniform(-.34, .16)), outline=False, shade_k=0)
        pool(g, 760, 850, 800, 70, '#ffe6ba', .34)
        falloff(g, 960, 860, 1500, '#23283a', .46, inner=.25, sy=.5)
        fade_top(g, 800, 862)

    def new_stake(g):
        x, y = 1180, 880
        contact(g, x, y + 4, 30, 6, .5)
        self_(g, x, y, 1.34, -2.5, '#b08e62')
        if hoa:
            for k in range(7):
                g.curve([(x + 16, y + 6), (x + 44 + k * 5, y - 4 - k * 3), (x + 74 + k * 6, y - 10 - k * 6)], 3, '#7a6a48')
                g.ellipse(x + 75 + k * 6, y - 11 - k * 6, 5, 4, '#d8c9a8', outline=False, shade_k=0)
            g.line([(x + 34, y - 6), (x + 38, y + 5)], 5, '#a5473a')

    def near(g):
        """Cành trụi rủ góc trên và cỏ cao mờ ở mép dưới."""
        bare_tree(g, -420, 1500, 2700, key='cành trước', c=_front('#5d5552'), w=92, spread=22, lean=15, levels=6)
        for i in range(60):
            q = g.rng(f'cỏ mờ{i}')
            x = q.uniform(-500, 2420)
            g.curve([(x, 1400), (x + q.uniform(-20, 20), 1240), (x + q.uniform(-70, 70), q.uniform(1090, 1190))], 9, _front('#c5c9bd'), .8)

    b.layer(.06, sky)
    b.layer(.2, fields)
    b.layer(.62, wall)
    b.layer(.74, ground_)
    b.layer(.76, stakes)
    if suong > 0:
        b.layer(.80, fog, live=True)
    b.layer(1., front)
    b.layer(1., new_stake)
    b.layer(1.6, near, blur=11)
    b.light(640, 600, 560, '#ffd9a0', .50, depth=.12)
    b.light(700, 760, 700, '#ffecc8', .18)


@asset('HC-BG-008', 'Quán nước đầu làng dưới gốc đa', era='WW1', basis='làng ven sông Thái Bình đầu thế kỷ 20: quán lá, chõng tre, gốc đa, đê; dựng khái quát', look='ww1_binh_minh')
def quan_nuoc(b, den=False, troi='chieu'):
    """Quán lá bên trái giữa khung, thân đa lớn bên phải, đê chạy chéo ra sông.
    Chõng tre nằm ở mark 'chong' (mặt chõng cao 82). den=True thắp ngọn đèn hoa kỳ; troi: 'chieu' | 'dem' | 'sang'."""
    b.floor = 890
    b.mark('chong', 700)
    b.mark('goc', 1400)
    b.mark('de', 1880, 800)
    sky_c = dict(chieu=['#8fb0c4', '#d8d3b4', '#f7cf94', '#f2dcae'], dem=['#27375c', '#3f5480', '#7a86a0', '#8a90a4'], sang=['#a8c4d2', '#dde4dc', '#f6ead0', '#efe9d8'])[troi]
    green = '#7f9a58' if troi != 'dem' else '#5f7a58'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, sky_c, [0, .5, .82, 1.])
        smoke_tex(g, R(-500, -260, 2920, 640), '#fff6e2' if troi != 'dem' else '#8fa0c0', .55, 3., sx=3.)
        if troi == 'dem':
            g.ellipse(1560, 40, 40, 40, '#f4f0dc', outline=False, shade_k=0)
            stars(g, -500, 2420, -300, 380, 90)
        else:
            g.glow(1240, 560, 700, '#ffe0a0', .8)
        g.poly([(-500, 566), (200, 556), (900, 562), (1700, 552), (2420, 560), (2420, 700), (-500, 700)], mix(sky_c[2], '#8aa0a0', .55), outline=False, shade_k=0)

    def river(g):
        fill(g, R(-500, 572, 2920, 330), [shade(sky_c[3], .10), mix(sky_c[2], '#9fae9f', .4), '#93a48c'])
        rnd = g.rng('sóng')
        for _ in range(60):
            x, y = rnd.uniform(-500, 2420), rnd.uniform(582, 640)
            g.line([(x, y), (x + rnd.uniform(40, 170), y)], 2, '#fff7e0', rnd.uniform(.15, .5))
        for i in range(26):                                                      # bờ bên kia: tre, cau
            x = -480 + i * 114 + rnd.uniform(-30, 30)
            foliage(g, x, 560, rnd.uniform(46, 92), rnd.uniform(14, 30), mix('#7f9a6a', sky_c[2], .45), f'bờ{i}', 26, 13)
        for x, h in ((320, 88), (356, 104), (1010, 92), (1980, 110), (2030, 84)):
            g.line([(x, 566), (x + 3, 566 - h)], 3, mix('#7a7a5a', sky_c[2], .4))
            for k in range(7):
                a = -2.9 + k * .45
                g.curve([(x + 3, 566 - h), (x + 3 + 17 * math.cos(a), 566 - h + 12 * math.sin(a) - 4), (x + 3 + 30 * math.cos(a), 566 - h + 12 * math.sin(a) + 8)], 3, mix('#6f8a55', sky_c[2], .4))
        for x, s in ((1130, 1.), (1330, .62)):                                   # thuyền buồm nâu
            with g.at(x, 600, scale=s * 1.15):
                fill(g, S([(-6, -8), (-14, -86), (6, -148), (40, -110), (46, -14)]), ['#a86a48', '#8a5236'])
                for k in range(4):
                    g.curve([(-8, -24 - k * 30), (16, -30 - k * 30), (42, -26 - k * 28)], 2, '#5e3a2a', .6)
                g.poly([(-60, -10), (66, -14), (48, 6), (-44, 6)], '#6a5440', outline=False)

    def dyke(g):
        """Con đê vắt ngang khung, mặt đê là đường đất sáng; dốc xuống gốc đa; ruộng nước dưới chân đê."""
        crest = [(-520, 634), (100, 618), (700, 624), (1300, 612), (1900, 626), (2440, 618)]
        fill(g, S([*crest, (2440, 1000), (-520, 1000)]), [shade(green, .10), shade(green, -.26), shade(green, .05)], (0, 610), (0, 800), [0, .55, 1])
        g.curve([(x, y + 4) for x, y in crest], 20, '#dcc190')
        g.curve([(x, y + 12) for x, y in crest], 5, '#a98d5e', .7)
        for i in range(4):
            y = 728 + i * 20
            g.poly([(-500, y), (1000 - i * 60, y - 5), (980 - i * 80, y + 13), (-500, y + 15)], mix(sky_c[2], '#cfd8c4', .4), outline=False, shade_k=0, alpha=.8)
            grass(g, -480, 960 - i * 70, y + 13, 14, '#8fa85a', f'lúa{i}', 100, 2.2)
        g.poly([(1150, 618), (1200, 616), (1262, 700), (1420, 800), (1230, 800), (1160, 706)], '#d2b684', outline=False, smooth=True, shade_k=0)
        tex(g, R(-500, 590, 2920, 400), 'dat', 1.5, .22, 'Overlay', sx=2)
        grass(g, -480, 2400, 652, 17, green, 'cỏ đê', 190, 2.4, jitter=12)
        for x, h in ((-260, 150), (420, 120), (2060, 170)):                      # cây lẻ trên mặt đê
            g.limb([(x, 626), (x + 6, 626 - h * .5), (x - 4, 626 - h)], 9, 5, '#7d6d55', outline=False)
            foliage(g, x, 626 - h, h * .36, h * .24, '#7f9a5a', f'cây đê{x}', 40, 13)

    def hedge(g):
        """Lũy tre và mái nhà bên trái."""
        for i in range(34):
            rnd = g.rng(f'tre{i}')
            x = -480 + i * 22 + rnd.uniform(-10, 10)
            h, k = rnd.uniform(330, 520), rnd.uniform(-30, 90)
            g.curve([(x, 760), (x + k * .25, 760 - h * .6), (x + k, 760 - h), (x + k * 1.9, 760 - h * .96)], 5, shade('#8a9a58', rnd.uniform(-.3, .15)))
            for q in range(6):
                u = .45 + q * .10
                foliage(g, x + k * u ** 1.6, 760 - h * u, 32, 20, shade('#7f9a50', -.05), f'lá{i}{q}', 12, 13)
        with g.at(40, 770):                                                      # mái tranh trong lũy tre
            fill(g, R(-190, -130, 420, 130), ['#a98f66', '#8f7850'])
            thatch(g, [(-150, -250), (190, -250), (290, -108), (-250, -108)], '#a99668', 'nhà', 5, 40)
        falloff(g, 960, 600, 1700, '#22301f', .35, inner=.4)

    def banyan(g):
        """Thân đa liền rễ nổi, vươn quá mép trên khung; vẽ cùng mặt đất để rễ bám vào nền."""
        rnd = g.rng('đa')
        bark = '#8a7c6a'
        for x0, y0, x1, y1, w0, w1 in ((1540, 330, 1010, 60, 120, 40), (1700, 260, 2200, 40, 130, 50), (1520, 420, 1190, 250, 60, 22), (1760, 380, 2120, 260, 60, 24)):
            g.limb([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 34), (x1, y1)], w0, w1, shade(bark, -.16), outline=False)
        contact(g, 1610, 912, 420, 30, .5)
        body = S([(1180, 948), (1330, 890), (1412, 790), (1440, 620), (1430, 430), (1400, 200), (1380, -320), (1850, -320), (1800, 200), (1752, 420), (1758, 620), (1806, 780), (1910, 884), (2080, 940),
                  (1930, 930), (1800, 906), (1760, 962), (1700, 910), (1600, 940), (1540, 1000), (1500, 922), (1400, 924), (1320, 972), (1340, 926)])
        fill(g, body, [shade(bark, .20), shade(bark, .02), shade(bark, -.46)], (1390, 0), (1830, 0), [0, .42, 1])
        with g.clip(body):
            for i in range(30):                                                  # thớ thân xoắn, rãnh sâu tỏa xuống rễ
                u = i / 29
                x = lerp(1400, 1800, u) + rnd.uniform(-10, 10)
                g.curve([(x, -300), (x + 16, 120), (x + 6, 460), (lerp(x, 1600, .06), 700), (lerp(1400, 1820, u) + (u - .5) * 60, 820), (lerp(1240, 2010, u), 990)], rnd.uniform(4, 15), shade(bark, rnd.choice((-.52, -.44, .22))), rnd.uniform(.20, .48))
            tex(g, body, 'go', 1.6, .30, 'Overlay')
            tex(g, body, 'dat', 1.4, .24, 'Overlay')
        fill(g, body, [('#5a7050', 0), ('#5a7050', .30)], (0, 780), (0, 1000))
        for i in range(24):                                                      # rễ phụ buông
            x = rnd.choice((rnd.uniform(1150, 1390), rnd.uniform(1810, 2300)))
            down = i % 5 == 0
            y1 = 900 + rnd.uniform(-4, 24) if down else rnd.uniform(380, 720)
            w = rnd.uniform(8, 17) if down else rnd.uniform(2, 5)
            q = shade(bark, rnd.uniform(-.35, .1))
            if down:
                contact(g, x, y1, w * 2.4, 5, .4)
                g.limb([(x, 60), (x + rnd.uniform(-10, 10), 480), (x + rnd.uniform(-10, 10), y1)], w * .7, w * 1.25, q, outline=False)
            else:
                g.curve([(x, 60), (x + rnd.uniform(-12, 12), 300), (x + rnd.uniform(-14, 14), y1)], w, q, .95)
        # hốc thờ nhỏ ở gốc: bát hương, không chữ
        fill(g, S([(1540, 860), (1546, 790), (1586, 752), (1630, 788), (1640, 862), (1590, 872)]), ['#241d1a', '#43352b'])
        g.poly([(1570, 838), (1610, 838), (1604, 860), (1576, 860)], '#b0a08c', outline=False)
        for k in (-7, 0, 8):
            g.line([(1590 + k, 838), (1590 + k * 1.6, 806)], 2, '#9a5a3c')
            g.ellipse(1590 + k * 1.6, 804, 2.8, 2.8, '#ffb070', outline=False, shade_k=0)

    def crown(g):
        rnd = g.rng('tán')
        c = '#6f8a4a' if troi != 'dem' else '#55704e'
        for row, (y0, y1, n) in enumerate(((-300, -160, 15), (-190, 0, 17), (-60, 170, 19))):
            for i in range(n):
                u = (i + rnd.uniform(-.3, .3)) / n
                x = lerp(860 + row * 60, 2460, u)
                y = rnd.uniform(y0, y1) - 60 * math.sin(clamp(u) * 3.1) * (row == 2)
                if row == 2 and 1430 < x < 1760:
                    y -= 90
                foliage(g, x, y, rnd.uniform(110, 185), rnd.uniform(58, 100), shade(c, -.10 + row * .05), f'tán{row}{i}', 60, 21)

    def ground_(g):
        ground(g, 776, '#a98f66', pebbles=70, top='#b8a274')
        grass(g, -480, 420, 792, 26, green, 'cỏ a', 110, jitter=14)
        grass(g, 1760, 2400, 800, 30, green, 'cỏ b', 90, jitter=22)
        rnd = g.rng('lá rụng')
        for _ in range(60):
            x, y = rnd.uniform(900, 2300), rnd.uniform(800, 1200)
            g.ellipse(x, y, rnd.uniform(5, 10), rnd.uniform(2.4, 4.6), rnd.choice(('#a8803e', '#8a8a48', '#b89858')), outline=False, shade_k=0, rot=rnd.uniform(-50, 50), alpha=.85)
        for i in range(40):                                                      # bóng nắng lọt qua tán
            x, y = rnd.uniform(860, 2300), rnd.uniform(800, 1150)
            g.ellipse(x, y, rnd.uniform(14, 46), rnd.uniform(4, 10), '#ffe9b0', outline=False, shade_k=0, alpha=.16 if troi != 'dem' else .04)
        soft(g, S([(860, 830), (1500, 800), (2420, 830), (2420, 1200), (1500, 1080), (980, 960)]), '#20241c', .30, 34)

    def stall(g):
        """Quán lá: bốn cột tre, mái rạ một chái, phên lửng, chõng tre bày bát."""
        bam = '#b09a5e'
        for x in (430, 986):
            timber(g, [(x, 800), (x, 440)], 13, c=shade(bam, -.2))
        g.c.save()                                                               # phên nứa lửng phía sau
        g.c.clipPath(R(436, 560, 340, 238))
        fill(g, R(436, 560, 340, 238), ['#a8925e', '#8f7a4c'])
        for i in range(24):
            for j in range(18):
                g.rect(436 + i * 14.6, 560 + j * 13.4, 13.4, 12, shade('#a8925e', .05 if (i + j) % 2 else -.10), outline=False, shade_k=0, alpha=.7)
        g.c.restore()
        for x in (560, 640, 706):                                                # nón lá, chùm chuối treo
            g.line([(x, 452), (x, 520)], 1.8, '#5a4a30')
        g.poly([(530, 552), (560, 518), (590, 552)], '#d8c48c', outline=False)
        for j in range(3):                                                       # buồng chuối: ba nải quả cong
            for k in range(5):
                q = (k - 2) / 2
                g.curve([(640 + q * 7, 520 + j * 17), (640 + q * 21, 527 + j * 17), (640 + q * 23, 542 + j * 17)], 7, shade('#b8a84a', -.12 * abs(q) + .06 * j))
        g.poly([(690, 520), (722, 520), (729, 556), (706, 568), (683, 556)], '#a8764a', outline=False, smooth=True)
        g.line([(692, 526), (720, 526)], 4, '#7d5534')
        for x in (386, 1034):
            contact(g, x, 892, 24, 5, .45)
            timber(g, [(x, 892), (x, 398)], 16, c=bam)
            for y in range(440, 880, 74):
                g.line([(x - 8, y), (x + 8, y)], 2.4, shade(bam, -.5), .7)
        thatch(g, [(440, 262), (980, 262), (1104, 432), (316, 432)], '#c0a666', 'quán', 6, 64)
        g.line([(436, 260), (984, 260)], 20, '#8f7a4c')
        g.curve([(470, 262), (560, 300), (640, 262)], 3, '#8a744a', .7)
        soft(g, R(330, 436, 760, 40), '#2a2016', .35, 14)
        # chõng tre
        contact(g, 700, 894, 230, 13, .5)
        for x in (510, 890):
            timber(g, [(x, 892), (x, 806)], 13, c=bam)
        for x in (548, 852):
            timber(g, [(x, 872), (x, 806)], 10, c=shade(bam, -.25))
        timber(g, [(500, 852), (900, 852)], 7, c=shade(bam, -.15))
        for i in range(8):
            y = 788 + i * 2.8
            g.line([(506 - i * 1.6, y), (894 + i * 1.6, y)], 2.6, shade(bam, .2 if i % 2 else -.12))
        timber(g, [(490, 812), (910, 812)], 13, c=shade(bam, .1))
        # bày trên chõng: ấm giỏ, bát úp, lọ kẹo
        fill(g, S([(806, 788), (800, 754), (822, 736), (852, 736), (872, 754), (866, 788)]), ['#a8864e', '#7f6236'])
        g.ellipse(836, 736, 17, 6, '#6b5536', outline=False)
        g.poly([(870, 760), (890, 746), (893, 752), (872, 772)], '#8a8478', outline=False)
        for i, x in enumerate((764, 738, 751)):
            g.poly([(x - 14, 788 - (i == 2) * 13), (x + 14, 788 - (i == 2) * 13), (x + 8, 775 - (i == 2) * 13), (x - 8, 775 - (i == 2) * 13)], '#d6d2c2', outline=False)
        g.rect(524, 748, 26, 40, '#c9d6cc', outline=False, r=5, alpha=.75)
        g.rect(527, 764, 20, 22, '#c98a58', outline=False, r=3)
        g.rect(523, 742, 28, 9, '#8a6a44', outline=False, r=2)

    def lamp(g):
        g.rect(588, 770, 26, 18, '#9a8a52', outline=False, r=4)
        g.poly([(592, 770), (610, 770), (613, 748), (606, 730), (596, 730), (589, 748)], '#ffe9b8', outline=False, smooth=True, shade_k=0, alpha=.5)
        flame(g, 601, 768, 26)
        g.glow(601, 756, 70, '#ffd98e', .8, core=.1)

    def near(g):
        foliage(g, 2150, -160, 420, 170, '#7f9a50', 'tán gần', 60, 46)
        for x in (1960, 2210):
            g.curve([(x, -200), (x + 14, 120), (x - 6, 420)], 13, '#8a7c6a')
        grass(g, -480, 640, 1250, 190, '#8fae58', 'cỏ gần', 80, 9, 26, 40)
        grass(g, 1500, 2420, 1270, 170, '#8fae58', 'cỏ gần b', 60, 9, 26, 40)

    b.layer(.10, sky)
    b.layer(.28, river)
    b.layer(.50, dyke)
    b.layer(.74, hedge)
    b.layer(1., ground_)
    b.layer(1., banyan)
    b.layer(1.0, stall)
    b.layer(1.06, crown)
    b.layer(1.6, near, blur=11)
    if troi != 'dem':
        b.light(1240, 560, 620, '#ffcf86', .42, depth=.28)
    if den:
        b.layer(1.001, lamp, live=True)
        b.light(601, 756, 460, '#ffb85e', .62, flicker=.24)


def _tile_gate_roof(g, x0, x1, y0, y1, over, cols, rows, c='#77736b', tuyet=False, key='mái'):
    """Mái dốc trước nhìn chính diện: sống mái, ngói ống, diềm, đầu xà."""
    quad = [(x0 + over, y0), (x1 - over, y0), (x1, y1), (x0, y1)]
    tiles(g, quad, cols, rows, c, key=key)
    timber(g, [(x0 + over - 14, y0 - 6), (x1 - over + 14, y0 - 6)], 26, c=shade(c, -.08), grain=.1)
    for x, k in ((x0 + over - 14, -1), (x1 - over + 14, 1)):
        g.poly([(x, y0 + 8), (x + k * 22, y0 - 30), (x + k * 6, y0 - 34), (x - k * 18, y0 - 14)], shade(c, -.12), outline=False, smooth=True)
    if tuyet:
        rnd = g.rng(key + 'tuyết')
        n = 11
        low = [(lerp(x0 + 14, x1 - 14, i / n), y1 - (y1 - y0) * rnd.uniform(.12, .46)) for i in range(n + 1)]
        fill(g, S([(x0 + over - 10, y0 - 16), (x1 - over + 10, y0 - 16), *low[::-1]]), ['#f4f6f8', '#cdd6df'], a=.95)


@asset('HC-BG-009', 'Bến tàu Marseille bình minh, mạn tàu lớn', era='WW1', basis='cầu cảng Marseille nơi tàu chở lao động Đông Dương cập và rời 1915–1919; tàu hơi nước mạn tán đinh, dựng khái quát, không tên tàu', look='ww1_binh_minh')
def ben_tau(b, khoi=True, cau=True, hoi_huong=False):
    """Mạn tàu sẫm chiếm nửa phải và vượt khỏi mép trên; cầu thang ván dốc từ kè lên cửa mạn; bên trái là vũng cảng hứng nắng sớm, cần cẩu, đê chắn sóng.
    'cau' là chân cầu thang, 'mep' là mép kè nhìn ra nước. khoi: khói tàu xa; cau: có cầu thang; hoi_huong: nắng ấm hơn cho chuyến về."""
    b.floor = 892
    b.mark('cau', 1210, 886)
    b.mark('mep', 700, 874)
    warm_ = '#ffd08e' if hoi_huong else '#ffe2b4'

    def sky(g):
        g.vgrad(-500, -300, 2920, 900, ['#7f93b2', '#a9b4c0', '#efc99a', '#f7dcae'], [0, .48, .88, 1.])
        g.glow(420, 540, 900, warm_, .95)
        g.ellipse(420, 520, 46, 46, '#fff6dc', outline=False, shade_k=0)
        for x, y, w, h in ((-160, 250, 420, 26), (260, 330, 520, 20), (760, 210, 460, 30), (80, 410, 360, 14), (1000, 380, 380, 18)):
            soft(g, O(x, y, w, h), '#fbe2bd' if y > 300 else '#c9c8cc', .7, 14)

    def sea(g):
        fill(g, R(-500, 566, 2920, 400), ['#f3d6a6', '#b7b7ae', '#6f8798'], (0, 566), (0, 840))
        rnd = g.rng('sóng cảng')
        for _ in range(170):
            v = rnd.random() ** 1.5
            y = lerp(572, 830, v)
            x = rnd.uniform(-500, 1500)
            w = lerp(14, 120, v) * rnd.uniform(.5, 1.4)
            near_sun = clamp(1 - abs(x - 420) / 420)
            g.line([(x, y), (x + w, y + rnd.uniform(-1, 1))], lerp(1.4, 4.4, v), '#fff3d2' if rnd.random() < .35 + .5 * near_sun else '#5d7688', rnd.uniform(.25, .75))
        g.poly([(-500, 562), (120, 560), (128, 548), (152, 548), (160, 560), (760, 566), (760, 578), (-500, 580)], '#8d8f96', outline=False, shade_k=0)          # đê chắn sóng, hải đăng
        fill(g, L([(130, 548), (133, 458), (148, 458), (151, 548)]), ['#a5a3a4', '#8a8a90'])
        g.rect(128, 446, 25, 14, '#7a7a82', outline=False)
        for x, h, k in ((690, 150, 1), (820, 118, .8)):                              # cần cẩu xa
            for q in (-15, 15):
                g.line([(x + q * k, 566), (x + q * .3 * k, 566 - h * .62)], 5 * k, '#74767e')
            g.line([(x, 566 - h * .6), (x - 110 * k, 566 - h * 1.25)], 6 * k, '#74767e')
            g.line([(x, 566 - h * .6), (x + 40 * k, 566 - h * .7)], 7 * k, '#74767e')
            g.line([(x + 40 * k, 566 - h * .7), (x - 110 * k, 566 - h * 1.25)], 1.6, '#74767e')
            g.line([(x - 108 * k, 566 - h * 1.24), (x - 108 * k, 566 - h * .5)], 1.6, '#74767e')
        for x, s in ((-180, 1.), (330, .7), (560, .55)):                            # thuyền buồm hạ, tàu kéo
            with g.at(x, 600 if s > .8 else 588, scale=s):
                g.poly([(-80, -20), (92, -26), (70, 8), (-60, 8)], '#565a66', outline=False)
                g.line([(-6, -20), (-2, -170)], 5, '#5b5d68')
                g.line([(-2, -150), (62, -34)], 2, '#5b5d68')
                g.line([(-2, -150), (-66, -26)], 2, '#5b5d68')
                g.limb([(-2, -128), (54, -112)], 9, 6, '#b8a58c', outline=False)

    def glitter(g):
        rnd = g.rng('lấp lánh')
        for i in range(26):
            v = rnd.random()
            x, y, p = 420 + rnd.gauss(0, 60 + 190 * v), lerp(584, 800, v), rnd.uniform(0, 6)
            k = max(0., math.sin(g.t * rnd.uniform(1.2, 2.4) + p))
            if k > .05:
                g.line([(x - 16 - 34 * v, y), (x + 16 + 34 * v, y)], 1.6 + 2.6 * v, '#fff6dc', .8 * k)

    def tug(g):
        smoke(g, 1000, 470, 230, 24, '#8f8f98', .36, 6, .06, 'khói cảng', -190)

    def hull(g):
        """Mạn tàu: đường cong mũi bên trái, tôn tán đinh, cửa sổ tròn, dải sơn sáng, vệt gỉ."""
        body = S([(930, -420), (968, -120), (1010, 200), (1066, 520), (1130, 760), (1180, 960), (1500, 1000), (2700, 1000), (2700, -420)])
        fill(g, body, ['#5c5e68', '#474953', '#33353e'], (930, 0), (2100, 0))
        g.c.save()
        g.c.clipPath(body, skia.ClipOp.kIntersect, True)
        tex(g, body, 'xuoc', 2.2, .4, 'Overlay')
        tex(g, body, 'dat', 1.8, .3, 'Overlay')
        for j in range(12):                                                       # mí tôn ngang, hàng đinh tán
            y = -260 + j * 104
            q = [(900, y - 24), (1400, y - 6), (1900, y), (2500, y)]
            g.curve(q, 3.4, '#1e2028', .75)
            g.curve([(x, k + 4) for x, k in q], 2, '#8b8e98', .5)
            for i in range(66):
                x = 960 + i * 23
                yy = y - 22 * clamp((1500 - x) / 600) ** 1.4
                g.ellipse(x, yy - 9, 2.1, 2.1, '#8b8e98', outline=False, shade_k=0, alpha=.55)
        for i in range(9):                                                        # mí đứng
            x = 1160 + i * 170
            g.line([(x - 40, -300), (x, 1000)], 2.6, '#1e2028', .5)
        g.poly([(900, 40), (1500, 58), (2700, 60), (2700, 86), (1500, 84), (900, 66)], '#d9cfb8', outline=False, shade_k=0, alpha=.9)
        for i in range(6):                                                        # cửa sổ tròn
            x = 1290 + i * 190
            g.ellipse(x, 230, 34, 34, '#23252c', outline='#8b8478', width=8, shade_k=0)
            g.ellipse(x - 8, 222, 15, 13, '#e6b878' if i % 3 == 0 else '#5f6a78', outline=False, shade_k=0, alpha=.8)
        rnd = g.rng('gỉ')
        for _ in range(26):
            x, y, h = rnd.uniform(1040, 2400), rnd.choice((268, 60, 380, 500)), rnd.uniform(60, 220)
            fill(g, L([(x - 5, y), (x + 5, y), (x + 2, y + h), (x - 2, y + h)]), [('#a5603a', .55), ('#a5603a', 0)], (0, y), (0, y + h))
        # lỗ neo và neo
        g.ellipse(1096, 236, 24, 30, '#1b1c22', outline='#777a84', width=6, shade_k=0)
        g.limb([(1096, 250), (1106, 356)], 17, 17, '#6d6f78', outline=False)
        g.curve([(1062, 330), (1080, 376), (1108, 384), (1136, 370), (1146, 324)], 14, '#6d6f78')
        # cửa mạn mở, sáng đèn bên trong
        fill(g, R(1690, 372, 146, 240, 4), ['#e0a860', '#8a5e34'])
        for q in ([(1684, 366), (1842, 366)], [(1684, 366), (1684, 618)], [(1842, 366), (1842, 618)]):
            g.line(q, 11, '#7d808a')
        fill(g, L([(1690, 612), (1836, 612), (1836, 560), (1690, 590)]), [('#3a2a1c', .7), ('#3a2a1c', .2)])
        fill(g, R(900, 700, 1900, 320), [('#14161e', 0), ('#14161e', .75)])
        warm(g, 900, 560, 640, warm_, .42)                                          # nắng hắt lên mũi tàu
        g.c.restore()
        rope(g, (1100, 262), (566, 838), 9, '#a8946c', 70)
        rope(g, (1100, 268), (900, 842), 9, '#a8946c', 30)

    def quay(g):
        fill(g, R(-500, 812, 2920, 26), ['#c9bfa9', '#8b8270'])                      # gờ đá mép kè
        for x in range(-500, 2420, 152):
            g.line([(x, 812), (x - 6, 838)], 3, '#6c6354', .8)
        fill(g, R(-500, 836, 2920, 560), ['#a79b86', '#8a7e6a', '#6f6554'], (0, 836), (0, 1250))
        rnd = g.rng('đá lát')
        y, h = 838, 12.
        while y < 1390:                                                           # đá cuội vuông, lớn dần
            w = h * 2.5
            x = -500 - rnd.uniform(0, w)
            while x < 2420:
                g.rect(x + 1.4, y + 1, w * rnd.uniform(.86, .97), h - 2, shade('#9c907b', rnd.uniform(-.20, .20)), outline=False, r=h * .28, shade_k=0, alpha=.85)
                x += w
            y += h
            h *= 1.085
        tex(g, R(-500, 836, 2920, 560), 'dat', 1.3, .3, 'Overlay', sx=2)
        fill(g, L([(1180, 838), (2420, 838), (2420, 1390), (1560, 1390)]), [('#161a26', .55), ('#161a26', .15)])             # bóng tàu đổ
        for x, y in ((566, 862), (900, 864)):                                      # cọc bích
            contact(g, x, y + 2, 40, 7, .5)
            fill(g, S([(x - 25, y), (x - 19, y - 38), (x - 32, y - 52), (x - 24, y - 64), (x + 24, y - 64), (x + 32, y - 52), (x + 19, y - 38), (x + 25, y)]), ['#5c5e66', '#2c2d34'], (x - 30, 0), (x + 30, 0))
            for k in range(3):
                g.curve([(x - 21, y - 34 + k * 9), (x, y - 28 + k * 9), (x + 21, y - 34 + k * 9)], 7, '#b39d72')
        contact(g, 214, 972, 118, 14, .5)
        for k in range(5):                                                        # cuộn thừng trên kè
            g.c.drawPath(O(214, 962 - k * 11, 100 - k * 3, 23), g.stroke_paint(('#b39d72', '#94805a')[k % 2], 12))
        fill(g, O(214, 918, 70, 14), ['#3a3128', '#5a4d3c'])
        for x, y, w in ((470, 990, 120), (1010, 1010, 100)):
            g.ellipse(x, y, w, w * .10, '#f6dcae', outline=False, shade_k=0, alpha=.45)
        pool(g, 480, 880, 760, 70, warm_, .45)
        falloff(g, 760, 870, 1700, '#1a1e2c', .48, inner=.2, sy=.5)

    def gangway(g):
        """Cầu thang ván có lan can dây."""
        a, d = (1236, 878), (1762, 612)
        n = 17
        for s, w in ((0, 15), (-20, 11)):
            timber(g, [(a[0] + s, a[1] + s * .1), (d[0] + s, d[1] + s * .1)], w, c='#8d7350')
        for i in range(n + 1):
            u = i / n
            x, y = lerp(a[0], d[0], u), lerp(a[1], d[1], u)
            fill(g, L([(x - 26, y - 7), (x + 12, y - 7), (x + 17, y + 3), (x - 22, y + 3)]), ['#c4a578', '#8d7350'])
        for i in range(0, n + 1, 4):
            u = i / n
            x, y = lerp(a[0], d[0], u), lerp(a[1], d[1], u)
            g.line([(x, y), (x, y - 104)], 7, '#75603f')
        for k in (100, 56):
            rope(g, (a[0], a[1] - k), (d[0], d[1] - k), 5, '#cdb98e', 8)
        contact(g, a[0], a[1] + 4, 60, 8, .5)

    def near(g):
        """Hòm gỗ và mép mái kho mờ sát máy."""
        fill(g, R(-620, 1040, 420, 400), [_front('#94774f'), _front('#5f4a2e')])
        fill(g, L([(-700, -300), (560, -300), (-60, 30), (-700, 150)]), [_front('#4d4b50'), _front('#3b3a40')])

    b.layer(.07, sky)
    b.layer(.30, sea)
    b.layer(.30, glitter, live=True)
    if khoi:
        b.layer(.34, tug, live=True)
    b.layer(.86, hull)
    b.layer(1., quay)
    if cau:
        b.layer(1., gangway)
    b.layer(1.55, near, blur=10)
    b.light(420, 540, 640, warm_, .55, depth=.12)
    b.light(640, 780, 720, warm_, .22)
    b.light(1764, 480, 220, '#ffb866', .34, flicker=.05, depth=.86)


@asset('HC-BG-010', 'Cổng kho thóc phường Đông', era='CQ', basis='kiến trúc Chiến Quốc: tường đất nện, khung cột gỗ, ngói ống đầu tròn; kho phường Đông hư cấu', look='cq_ngay_gio')
def cong_kho(b, tuyet=False, mo=False, the=True):
    """Cổng kho lệch phải, bậc đất hai cấp; phố đất nện lùi về bên trái cho hàng người.
    Mark 'the' (1165, 560) là tâm thẻ treo HC-PRP-013, dây buộc vào xà hiên y≈430, nổi trên nền cánh cổng sẫm. tuyet: phủ tuyết; mo: cánh cổng mở; the=False: bỏ móc treo."""
    b.floor = 890
    b.mark('cong', 1270, 872)
    b.mark('the', 1165, 560)
    b.mark('hang', 480, 885)
    P = Persp(140, 500, 900)
    earth, wood = '#b39a72', '#7a5a40'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#9db2bd', '#cfd2c4', '#eeddb8', '#e6d6b4'] if not tuyet else ['#a9b4bf', '#ced3d6', '#e6e2d8', '#e0ddd2'], [0, .5, .85, 1.])
        smoke_tex(g, R(-500, -300, 2920, 800), '#f7efdc', .5, 3., sx=2.8)
        g.glow(200, 480, 560, '#ffeec2', .6)

    def far(g):
        """Mái nhà phường và thành xa."""
        rammed(g, L([(-500, 470), (380, 452), (900, 470), (900, 640), (-500, 640)]), '#b7a686', 'thành xa', 16)
        for x in range(-480, 900, 90):
            g.rect(x, 444, 44, 26, '#b2a182', outline=False, shade_k=0)
        for i, (x, w, y) in enumerate(((-420, 260, 560), (-120, 240, 540), (330, 260, 548), (600, 300, 520))):
            thatch(g, [(x + 40, y - 74), (x + w - 40, y - 74), (x + w, y), (x, y)], '#a79674', f'xa{i}', 4, 30)
            g.rect(x + 20, y, w - 40, 90, '#b09c7a', outline=False, shade_k=0)
            if tuyet:
                snow_line(g, [(x + 36, y - 70), (x + w - 36, y - 70)], 22, key=f'x{i}')
        mist(g, 610, 60, '#efe6d2' if not tuyet else '#eceded', .6)

    def street(g):
        """Hai dãy tường đất lùi về điểm tụ bên trái."""
        fill(g, R(-500, 560, 2920, 400), ['#c0ab84', '#ad9670'])
        for side, X in ((1, 620), (-1, -430)):
            ss = P.depth(.24, 1.05, 5)
            for i, (s0, s1) in enumerate(zip(ss, ss[1:])):
                q = P.quad(X, X, 0, 330, s0, s1)
                rammed(g, L(q), shade(earth, -.10 if side > 0 else .04), f'phố{side}{i}', 24 * s1)
                a, c = P(X, 330, s0), P(X, 330, s1)
                g.poly([(a[0] - side * 10, a[1]), (c[0] - side * 22, c[1]), (c[0] - side * 30, c[1] - 34 * s1), (a[0] - side * 12, a[1] - 34 * s0)], '#8a7f6c', outline=False)
                if tuyet:
                    snow_line(g, [(a[0] - side * 8, a[1] - 26 * s0), (c[0] - side * 22, c[1] - 26 * s1)], 15 * s1, key=f'tp{side}{i}')
            for k, s in enumerate((.36, .56)):                                   # cửa nhà nhỏ
                q = P.quad(X, X, 0, 220, s, s * 1.16)
                g.poly(q, '#4b3a2b', outline=False, shade_k=0)
                for a, c in ((q[0], q[1]), (q[3], q[2]), ((q[1][0], q[1][1]), (q[2][0], q[2][1]))):
                    timber(g, [a, c], 15 * s, c='#8a6a4c')
        for x, y, h in ((330, 560, 250), (-70, 580, 300)):
            bare_tree(g, x, y, h, key=f'cây{x}', c='#6d5c4a', w=11, spread=26, levels=5)
        warm(g, 160, 560, 700, '#fff0c4', .45)
        falloff(g, 200, 520, 1500, '#3a2a1c', .30, inner=.3)

    def granary(g):
        """Thân kho cao phía sau tường: vách đất khung gỗ, ô thông gió, mái ngói lớn."""
        rammed(g, R(900, 60, 1520, 760), shade(earth, .04), 'thân kho', 30)
        for x in (930, 1170, 1410, 1650, 1890, 2130, 2370):
            post(g, x, 60, 830, 30, '#8a694c')
        timber(g, [(900, 232), (2420, 232)], 26, c='#8a694c')
        for x in (1050, 1290, 1530, 1770, 2010, 2250):
            g.rect(x - 62, 110, 124, 82, '#33281f', outline=False, shade_k=0)
            for k in range(7):
                timber(g, [(x - 52 + k * 17.4, 110), (x - 52 + k * 17.4, 192)], 8, c='#8f7150', grain=0)
        fill(g, R(900, 60, 1520, 60), [('#1c120c', .6), ('#1c120c', 0)])
        _tile_gate_roof(g, 830, 2600, -240, 66, 110, 56, 8, '#7d776c', tuyet, 'mái kho')
        falloff(g, 700, 700, 1500, '#2a1c18', .62, inner=.2)

    def wall(g):
        """Tường rào kho và hai cánh cổng."""
        for x0, x1 in ((800, 1040), (1500, 2420)):
            rammed(g, R(x0, 440, x1 - x0, 440), earth, f'rào{x0}', 27)
            _tile_gate_roof(g, x0 - 34, x1 + 34, 382, 440, 18, max(6, (x1 - x0) // 36), 3, '#77736b', tuyet, f'nóc{x0}')
            fill(g, R(x0, 446, x1 - x0, 54), [('#1c120c', .5), ('#1c120c', 0)])
            fill(g, S([(x0 - 6, 884), (x0 + 60, 838), (lerp(x0, x1, .5), 852), (x1 - 50, 834), (x1 + 6, 884)]), [shade(earth, -.10), shade(earth, -.28)], a=.8)
        g.rect(1040, 440, 460, 430, '#231913', outline=False, shade_k=0)          # lòng cổng tối
        if mo:
            fill(g, R(1040, 440, 460, 430), ['#2a1f18', '#5b4632'])
            for s in (.0, .28, .52):                                             # cột trong kho thấy qua cửa mở
                for k in (-1, 1):
                    post(g, 1270 + k * lerp(190, 60, s), lerp(440, 520, s), lerp(866, 790, s), lerp(30, 14, s), shade('#7a5a40', -.3))
            leaves = ((1040, 1086), (1454, 1500))
        else:
            leaves = ((1044, 1268), (1272, 1496))
        for x0, x1 in leaves:
            planks_v(g, x0, x1, 452, 866, 44 if not mo else 23, wood, f'cánh{x0}', nails=False)
            for y in (500, 656, 812):
                timber(g, [(x0, y), (x1, y)], 24, c=shade(wood, -.12))
                if not mo:
                    for x in range(int(x0) + 22, int(x1), 44):
                        g.ellipse(x, y, 7, 7, '#a08a5c', outline=False)
        if not mo:
            timber(g, [(1160, 610), (1380, 610)], 26, c='#8d6b4a')               # then ngang
            for x in (1200, 1340):
                g.rect(x - 13, 584, 26, 52, '#5c4430', outline=False)
        fill(g, R(1040, 452, 460, 70), [('#150d08', .6), ('#150d08', 0)])
        soft(g, L([(1010, 440), (1660, 440), (1720, 640), (1560, 700), (1040, 640)]), '#21150f', .46, 22)       # bóng mái đổ lên cổng
        falloff(g, 900, 760, 1450, '#2a1c18', .50, inner=.25)

    def ground_(g):
        ground(g, 770, '#ab946c' if not tuyet else '#b7ad99', pebbles=90, top='#bda681' if not tuyet else '#cbc6ba')
        for i in range(7):                                                       # vệt bánh xe, lối mòn tới cổng
            g.curve([(-500, 850 + i * 6), (300, 846 + i * 4), (900, 880 + i * 5), (1260, 872 + i * 3)], 7, '#8d774f', .13, blur=3)
        fill(g, L([(984, 866), (1556, 866), (1600, 906), (940, 906)]), ['#c4ad83', '#a68e66'])      # bậc
        g.poly([(940, 906), (1600, 906), (1600, 932), (940, 932)], '#725b3c', outline=False, shade_k=0)
        g.line([(940, 907), (1600, 907)], 3, '#e2cc9e', .8)
        tex(g, R(930, 860, 680, 74), 'dat', 1.2, .22, 'Overlay')
        soft(g, L([(936, 930), (1604, 930), (1640, 952), (910, 952)]), '#2a1e14', .45, 8)
        rnd = g.rng('trấu')
        for _ in range(130):
            x = rnd.gauss(1180, 300)
            y = rnd.uniform(872, 1010)
            g.line([(x, y), (x + rnd.uniform(-9, 9), y + rnd.uniform(-2, 2))], 2.4, rnd.choice(('#d8c07c', '#c2a660')), .8)
        soft(g, L([(1010, 884), (1700, 884), (2100, 1010), (1240, 1010)]), '#2a1c18', .34, 20)                  # bóng hiên trên đất
        falloff(g, 620, 850, 1500, '#2a1c18', .46, inner=.25, sy=.5)
        if tuyet:
            for _ in range(20):
                x, y = rnd.uniform(-400, 2400), rnd.uniform(790, 1250)
                w = lerp(60, 230, (y - 790) / 460)
                fill(g, S([(x - w, y), (x - w * .4, y - w * .10), (x + w * .5, y - w * .08), (x + w, y + 2), (x + w * .3, y + w * .07), (x - w * .5, y + w * .06)]), ['#f4f6f7', '#c9d1d9'], a=.92)
            snow_line(g, [(944, 906), (1140, 906)], 12, key='bậc a')
            snow_line(g, [(1420, 906), (1598, 906)], 12, key='bậc b')

    def eave(g):
        """Hiên cổng: bốn cột tròn, xà, mái ngói chìa ra trước."""
        for x in (980, 1560):
            contact(g, x, 912, 52, 9, .45)
            post(g, x, 352, 902, 42, '#82563c', round_=True, base='#a39680')
        for x in (980, 1560):                                                    # đấu đỡ
            for k, (w, y) in enumerate(((60, 372), (98, 346))):
                g.rect(x - w / 2, y - 14, w, 22, shade('#82563c', .04 * k), outline=False)
        timber(g, [(880, 326), (1660, 326)], 34, c='#8a6044')
        timber(g, [(1000, 420), (1540, 420)], 20, c='#7a5239')
        for x in range(1046, 1540, 70):
            timber(g, [(x, 340), (x, 412)], 13, c='#7a5239')
        for x in range(872, 1690, 41):                                           # đầu rui tròn
            g.ellipse(x, 300, 12, 12, '#9a7352', outline=False)
            g.ellipse(x, 300, 6, 6, '#6f4c35', outline=False, shade_k=0)
        _tile_gate_roof(g, 800, 1740, 96, 286, 92, 30, 7, '#8d867a', tuyet, 'mái cổng')
        fill(g, R(960, 340, 620, 80), [('#1c120c', .45), ('#1c120c', 0)])
        if the:
            for x in (1135, 1195):                                               # hai vòng dây buộc trên xà để treo thẻ
                g.rect(x - 7, 406, 14, 30, '#cdb583', outline=False, r=4)

    def near(g):
        rammed(g, L([(-520, 250), (-300, 262), (-250, 1400), (-520, 1400)]), shade(earth, .12), 'góc gần', 48)
        tiles(g, [(-560, 120), (-330, 120), (-190, 268), (-560, 268)], 7, 4, '#9b9588', 'ngói gần')
        if tuyet:
            snow_line(g, [(-560, 150), (-250, 220)], 60, key='gần')

    b.layer(.08, sky)
    b.layer(.24, far)
    b.layer(.55, street)
    b.layer(.72, granary)
    b.layer(.93, wall)
    b.layer(1., ground_)
    b.layer(1., eave)
    b.layer(1.7, near, blur=9)
    b.light(180, 500, 700, '#ffe6b0', .40, depth=.24)
    b.light(520, 860, 620, '#ffe6b0', .16)


@asset('HC-BG-011', 'Lòng kho rỗng nhiều cột', era='CQ', basis='kho thóc sàn gỗ, cột tròn, ô thông gió trên cao; dựng khái quát từ mô hình kho gốm Chiến Quốc–Hán', look='cq_kho_thoc')
def long_kho(b, dem=False, bao=0, hang=5):
    """Phối cảnh một điểm tụ: rừng cột chạy sâu, tia sáng xiên từ ô thông gió bên phải.
    dem=True: không nắng, chỉ ánh trăng mờ (đặt đèn bằng đạo cụ); bao=1: hai dãy bao đứng ngay ngắn giữa kho; hang: số bao còn ở góc."""
    b.floor = 890
    b.mark('bac', 430, 890)
    b.mark('giua', 1040, 890)
    P = Persp(1040, 470, 900)
    wood, wall_c = '#8c6748', '#a88f69'
    cols = (-1500, -900, -330, 330, 900, 1500)
    rowsz = (.30, .37, .48, .66)
    ray = '#ffdf9e' if not dem else '#9db4e0'

    def tone(g, a=.50):
        falloff(g, 1040, 640, 1450, '#120a08', a if not dem else .84, inner=.16)

    def back(g):
        s = .26
        x0, x1 = P(-1700, 0, s)[0], P(1700, 0, s)[0]
        rammed(g, R(-500, -300, 2920, 900), wall_c, 'vách cuối', 14)
        for X in range(-1700, 1701, 340):
            post(g, P(X, 0, s)[0], P(0, 900, s)[1], P(0, 0, s)[1], 13, wood)
        for y in (330, 660):
            timber(g, [(x0, P(0, y, s)[1]), (x1, P(0, y, s)[1])], 9, c=wood)
        for X in (-510, -170, 170, 510):                                         # ô sáng cuối kho
            q = P.front(X - 90, X + 90, 700, 820, s)
            g.poly(q, '#fff0c8' if not dem else '#6f86b4', outline=False, shade_k=0)
            for k in range(1, 6):
                xx = lerp(q[0][0], q[1][0], k / 6)
                g.line([(xx, q[0][1]), (xx, q[2][1])], 2.4, '#6a4e36')
        g.glow(1040, 320, 380, ray, .5 if not dem else .22)
        tone(g, .5)

    def shell(g):
        """Sàn, trần và hai vách bên chạy về điểm tụ."""
        floor_planks(g, P(0, 0, .26)[1], 1390, 1040, 470, '#96724f', step=150)
        for i, (s0, s1) in enumerate(zip(P.depth(.26, 2.2, 14), P.depth(.26, 2.2, 14)[1:])):
            for X in (-1720, 1720):
                rammed(g, L(P.quad(X, X, 0, 1000, s0, s1)), shade(wall_c, -.10), f'v{X}{i}', 26 * s1)
                if i % 2 == 0:
                    q = P.quad(X, X, 560, 700, s0, s1)
                    g.poly(q, '#ffeebf' if X > 0 and not dem else '#51422f' if not dem else '#5c719c', outline=False, shade_k=0)
                    for k in (1, 2, 3):
                        s = lerp(s0, s1, k / 4)
                        g.line([P(X, 560, s), P(X, 700, s)], 7 * s, '#5f4530')
        ceil = L([P(-1720, 1000, .26), P(1720, 1000, .26), P(1720, 1000, 2.4), P(-1720, 1000, 2.4)])
        fill(g, ceil, ['#4c3626', '#2b1d15'], (0, P(0, 1000, 2.)[1]), (0, P(0, 1000, .26)[1]))
        g.c.save()
        g.c.clipPath(ceil)
        for X in range(-1700, 1701, 170):
            g.line([P(X, 1000, .26), P(X, 1000, 2.4)], 5, '#1c120d', .55)
        g.c.restore()
        # vệt trống trên sàn: dấu chồng bao cũ, bụi quét
        rnd = g.rng('dấu bao')
        for X0, X1, s0, s1 in ((-700, -420, .40, .62), (440, 760, .40, .60), (-240, 220, .36, .46)):
            g.poly(P.quad(X0, X1, 0, 0, s0, s1), '#c3a47a', outline=False, shade_k=0, alpha=.30, blur=4)
        for _ in range(170):
            X, s = rnd.uniform(-1500, 1500), rnd.uniform(.4, 1.6)
            x, y = P(X, 0, s)
            g.line([(x, y), (x + rnd.uniform(-9, 9) * s, y + rnd.uniform(-2, 2))], 2.2 * s, '#d9c07e', .55)
        tone(g)

    def shafts(g):
        """Tia sáng xiên từ các ô thông gió bên phải."""
        if dem:
            return
        for i, (x0, y0, w, x1, y1) in enumerate(((1620, 60, 70, 900, 812), (1880, -20, 96, 1080, 900), (1440, 150, 44, 860, 700))):
            shaft(g, [(x0, y0), (x0 + w, y0 + 40), (x1 + w * 2.6, y1), (x1, y1)], ray, .78 - i * .12, 11, p1=(x1, y1 + 160))
            g.poly([(x1 - 20, y1 - 12), (x1 + w * 2.8, y1 - 12), (x1 + w * 2.5, y1 + 26), (x1 - 60, y1 + 26)], ray, outline=False, shade_k=0, alpha=.45, blur=9)

    def pillars(i, s):
        def draw(g):
            for X in cols:
                x, y = P(X, 0, s)
                contact(g, x, y, 60 * s, 12 * s, .5)
                post(g, x, P(0, 1000, s)[1], y, 62 * s, shade(wood, -.04 * i), round_=True, base='#9c8d74')
                g.rect(x - 44 * s, P(0, 860, s)[1], 88 * s, 26 * s, shade(wood, -.2), outline=False)
                for yy in (240, 300):
                    g.line([(x - 31 * s, P(0, yy, s)[1]), (x + 31 * s, P(0, yy, s)[1])], 6 * s, shade(wood, -.45), .5)
            timber(g, [(P(-1700, 880, s)[0], P(0, 880, s)[1]), (P(1700, 880, s)[0], P(0, 880, s)[1])], 46 * s, c=shade(wood, -.10))
            if bao and i >= 1:                                                   # hai dãy bao cát rắc kê
                for X in (-560, 560):
                    for k in (-1, 0, 1):
                        _sack(g, *P(X + k * 104, 0, s * 1.05), 118 * s, 1., f'b{i}{X}{k}')
            falloff(g, 1040, 640, 1450, '#120a08', .52 if not dem else .84, inner=.10)
            if not dem:
                warm(g, 1300, 420, 760, ray, .30)
        draw.__name__ = f'cot{i}'
        return draw

    def front(g):
        """Bậc sàn bên trái nơi quan kho ngồi, góc còn vài bao."""
        fill(g, L([(-500, 806), (520, 806), (560, 826), (-500, 826)]), ['#a88059', '#96704c'])
        for k, (y, x1) in enumerate(((826, 560), (858, 610))):
            fill(g, L([(-500, y), (x1, y), (x1, y + 32), (-500, y + 32)]), ['#7d5c40', '#60452f'])
            g.poly([(-500, y + 32), (x1, y + 32), (x1 + 50, y + 44), (-500, y + 44)], '#a17a55', outline=False, shade_k=0) if k == 0 else None
            g.line([(-500, y + 1), (x1, y + 1)], 3, '#c69a6e', .7)
        tex(g, R(-500, 800, 1120, 100), 'go', 1.2, .22, 'Overlay', rot=90)
        soft(g, L([(-500, 890), (612, 890), (660, 912), (-500, 912)]), '#120a08', .6, 8)
        rnd = g.rng('góc bao')
        spots = ((40, 806, .96), (150, 806, .9), (96, 742, .85), (-70, 806, 1.), (10, 738, .8), (250, 806, .55), (-180, 806, 1.), (-120, 736, .9))
        for x, y, k in spots[:max(0, hang)]:
            _sack(g, x, y, 128, k, f'góc{x}')
        falloff(g, 700, 860, 1300, '#120a08', .40 if not dem else .82, inner=.3, sy=.7)

    def near(g):
        for x, w in ((-190, 150), (2090, 190)):
            post(g, x, -300, 1400, w, '#9c7450', round_=True)

    b.layer(.26, back)
    b.layer(.52, shell)
    for i, s in enumerate(rowsz):
        b.layer(.52 + .055 * i, pillars(i, s))
    b.layer(.74, shafts)

    def floor(g):
        q = R(-500, 806, 2920, 600)
        g.c.save()
        g.c.clipPath(q)
        floor_planks(g, P(0, 0, .26)[1], 1390, 1040, 470, '#96724f', step=150)
        rnd = g.rng('bụi sàn')
        for _ in range(90):
            x, y = rnd.uniform(-400, 2400), rnd.uniform(812, 1200)
            g.line([(x, y), (x + rnd.uniform(-11, 11), y + rnd.uniform(-3, 3))], 2.6, '#d9c07e', .6)
        falloff(g, 1040, 640, 1450, '#120a08', .52 if not dem else .86, inner=.12)
        if not dem:
            pool(g, 1200, 912, 440, 62, ray, .75)
        fade_top(g, 806, 880)
        g.c.restore()
    b.layer(1., floor)
    b.layer(1., front)
    b.layer(1.7, near, blur=9)
    if not dem:
        b.light(1720, 40, 760, ray, .52, depth=.74)
        b.light(1160, 860, 560, ray, .30)
    else:
        b.light(1040, 330, 420, '#8aa4dc', .20, depth=.3)


def _sack(g, x, y, w, full=1., key='bao', c='#bfa67a'):
    """Bao thóc vải gai đứng ở (x, y); full nhỏ thì xẹp."""
    rnd = g.rng(key)
    h = w * 1.02 * full
    t = rnd.uniform(-.06, .06)
    contact(g, x, y, w * .56, w * .07, .5)
    q = S([(x - w * .50, y), (x - w * .55, y - h * .35), (x - w * .40, y - h * .74), (x - w * .16, y - h * .86), (x - w * .20, y - h), (x + w * .02, y - h * .93), (x + w * .20, y - h * 1.02), (x + w * .15, y - h * .86),
           (x + w * .42, y - h * .72), (x + w * .55, y - h * .32), (x + w * .49, y)])
    fill(g, q, [shade(c, .16 + t), shade(c, t), shade(c, -.34 + t)], (x - w * .5, y - h), (x + w * .5, y), [0, .5, 1])
    g.line([(x - w * .17, y - h * .87), (x + w * .16, y - h * .87)], w * .05, shade(c, -.5), .85)
    for k in (-.26, .04, .30):
        g.curve([(x + k * w * .5, y - h * .8), (x + k * w * 1.1, y - h * .45), (x + k * w * 1.2, y - h * .06)], max(1.4, w * .018), shade(c, -.45), .4)


def _bundle(g, x, y, n, h, key, c='#dcc083'):
    """Bó thẻ tre dựng, buộc hai nút dây."""
    rnd = g.rng(key)
    w = n * 7.
    for i in range(n):
        hh = h * rnd.uniform(.86, 1.05)
        q = shade(c, rnd.uniform(-.25, .18))
        g.poly([(x - w / 2 + i * 7, y), (x - w / 2 + i * 7 + 6.4, y), (x - w / 2 + i * 7 + 6.4 + rnd.uniform(-1, 1), y - hh), (x - w / 2 + i * 7 + rnd.uniform(-1, 1), y - hh)], q, outline=False, shade_k=0)
    for k in (.3, .72):
        g.line([(x - w / 2 - 1, y - h * k), (x + w / 2, y - h * k)], 3, '#6a4a30', .85)


@asset('HC-BG-012', 'Gian khắc thẻ sau kho', era='CQ', basis='thẻ tre buộc dây, văn thư xuất thóc thời Tần; gian phòng hư cấu', look='cq_kho_thoc')
def gian_khac(b, den=True, ong=True, ghe=True):
    """Gian hẹp trần thấp: giá thẻ choán vách, cửa song nhìn đêm xanh bên trái, cửa thông sang kho bên phải.
    Đèn đĩa nằm ở mark 'ban' (đặt PRP-020 tại đó); den=False nếu cảnh tự lo ánh sáng; ong: ống tre giấu thẻ dựng góc giá;
    ghe: khúc gỗ kê ngồi cao 87 ở mark 'ban'."""
    b.floor = 890
    b.mark('ban', 860)
    b.mark('cua', 1560)
    wood, earth = '#8a6646', '#a78c65'
    LX, LY = 860, 730

    def tone(g, a=.80):
        if den:
            warm(g, LX, LY, 560, '#ffb25a', .34)
            falloff(g, LX, LY - 40, 1000, '#0b0813', a, inner=.12)
        else:
            falloff(g, LX, 500, 1300, '#0b0813', .6)

    def night(g):
        g.vgrad(-500, -300, 2920, 1300, ['#3c5488', '#6d86b8', '#4e6088'])
        g.ellipse(330, 300, 30, 30, '#f2efe0', outline=False, shade_k=0)
        stars(g, -200, 700, 100, 500, 40)
        tiles(g, [(-300, 430), (700, 430), (860, 540), (-420, 540)], 40, 4, '#59627c', 'mái ngoài', caps=False)

    def wall(g):
        win = R(196, 250, 290, 230)
        face = cut(R(-500, -300, 2920, 1080), win)
        rammed(g, face, earth, 'vách khắc', 30)
        for k in range(1, 9):                                                    # song tre chấn cửa sổ
            timber(g, [(196 + k * 32.2, 246), (196 + k * 32.2, 484)], 11, c='#7a5a3e')
        for q in ((180, 246, 502, 246), (180, 486, 502, 486), (188, 240, 188, 492), (494, 240, 494, 492)):
            timber(g, [q[:2], q[2:]], 18, c=wood)
        for x in (90, 600, 1330, 1960):
            post(g, x, -300, 790, 40, wood)
        timber(g, [(-500, 150), (2420, 150)], 34, c=wood)
        # vệt trăng trên vách cạnh cửa sổ
        g.poly([(520, 470), (586, 500), (586, 690), (520, 650)], '#8fb0f0', outline=False, shade_k=0, alpha=.16, blur=8)
        tone(g)

    def rack(g):
        """Giá thẻ: bốn tầng kệ từ x=640 tới 1290, lưng giá tối để thẻ nổi lên."""
        x0, x1 = 640, 1292
        fill(g, R(x0, 170, x1 - x0, 632), ['#3a291d', '#2b1e16'])
        tex(g, R(x0, 170, x1 - x0, 632), 'go', 1.2, .3, 'Overlay')
        for x in (x0, 860, 1078, x1):
            timber(g, [(x, 800), (x, 176)], 17, c='#7c5a3c')
        for j, y in enumerate((304, 440, 576, 712)):
            timber(g, [(x0 - 12, y), (x1 + 12, y)], 15, c='#8d6a48')
            rnd = g.rng(f'giá{j}')
            x = x0 + 34
            while x < x1 - 30:
                k = rnd.random()
                if any(abs(x - q) < 22 for q in (860, 1078)):
                    x += 26
                    continue
                if k < .58:
                    n = rnd.randint(5, 9)
                    _bundle(g, x + n * 3.5, y - 8, n, rnd.uniform(66, 98), f'bó{j}{int(x)}')
                    x += n * 7 + rnd.uniform(6, 16)
                elif k < .84:                                                    # cuộn thẻ nằm
                    for q in range(rnd.randint(2, 3)):
                        yy = y - 22 - q * 24
                        g.ellipse(x + 20, yy, 15, 13, shade('#dcc083', -.1 * q), outline=False)
                        for r in (10, 6, 3):
                            g.ellipse(x + 20, yy, r, r * .86, shade('#dcc083', -.35 if r % 4 else .1), outline=False, shade_k=0)
                    x += 46
                else:
                    x += 30
        if ong:                                                                  # ống tre có nắp, hơi khuất
            g.rect(1238, 612, 30, 92, '#a48a4e', outline=False, r=6)
            for y in (636, 676):
                g.line([(1238, y), (1268, y)], 3, '#6b5630')
        contact(g, 966, 806, 380, 14, .5)
        tone(g, .72)

    def door(g):
        """Cửa thông sang kho: khung gỗ, mành sậy vén nửa."""
        g.rect(1450, 330, 236, 480, '#17110f', outline=False, shade_k=0)
        fill(g, R(1450, 330, 236, 480), ['#1d1715', '#33271f'])
        for k, x in enumerate((1520, 1590, 1640)):                               # bóng cột kho phía trong
            post(g, x, 380, 740 - k * 14, 16 - k * 3, '#4a3626')
        for q in ((1436, 340, 1436, 812), (1700, 340, 1700, 812), (1416, 326, 1720, 326)):
            timber(g, [q[:2], q[2:]], 32, c=wood)
        for i in range(30):                                                      # mành sậy
            x = 1452 + i * 8
            y1 = 520 + 30 * math.sin(i * .19)
            g.line([(x, 344), (x - i * .4, y1)], 6, shade('#b39a62', (-.2, .05, -.08)[i % 3]), .96, cap='butt')
        for y in (392, 456):
            g.curve([(1450, y), (1560, y + 3), (1688, y)], 2.6, '#5c4428', .8)
        rammed(g, R(1716, -300, 800, 1120), shade(earth, -.08), 'vách phải', 30)
        g.rect(1840, 470, 200, 16, '#8d6a48', outline=False)                     # kệ nhỏ treo rổ và dao cạo
        fill(g, S([(1862, 470), (1856, 424), (1900, 414), (1944, 424), (1938, 470)]), ['#b0935a', '#87693c'])
        tone(g, .78)

    def beams(g):
        """Trần thấp đè xuống."""
        fill(g, R(-500, -300, 2920, 330), ['#241812', '#3a2a1e'])
        for x in range(-460, 2420, 250):
            timber(g, [(x + (x - 900) * -.02, 34), (x + (x - 900) * .22, -300)], 36, 56, c='#7a5a3e')
        timber(g, [(-500, 40), (2420, 40)], 44, c='#8a6646')
        tone(g, .74)

    def strings(g):
        """Dây thẻ treo xà, đung đưa nhẹ."""
        for i, (x, n) in enumerate(((560, 6), (1150, 8), (1370, 5), (700, 4))):
            r = 1.8 * math.sin(g.t * .8 + i * 1.7)
            with g.at(x, 60, rot=r):
                g.line([(0, 0), (0, 40 + n * 20)], 2, '#6f5233')
                for k in range(n):
                    g.rect(-15, 36 + k * 20, 30, 14, shade('#b99c60', -.18 + .06 * (k % 3) - (abs(x - LX) / 1500)), outline=False, shade_k=0)
                    g.line([(-9, 43 + k * 20), (3 + 4 * (k % 2), 43 + k * 20)], 2, '#5d4526', .7)

    def floor(g):
        ground(g, 770, '#9a7f58', pebbles=20, a=.2)
        soft(g, R(-500, 764, 2920, 26), '#120b0a', .6, 10)
        q = [(470, 852), (1290, 852), (1370, 960), (390, 960)]                    # chiếu cói
        fill(g, L(q), ['#b89f66', '#a48a54'])
        for i in range(24):
            u = i / 23
            g.line([(lerp(470, 390, u * 1.), lerp(852, 960, u)), (lerp(1290, 1370, u), lerp(852, 960, u))], 1.8, '#7f6838', .35)
        g.line([q[0], q[1]], 5, '#7a5036', .8)
        g.line([q[3], q[2]], 6, '#7a5036', .8)
        rnd = g.rng('mạt tre')
        for _ in range(110):
            x, y = rnd.gauss(LX + 60, 170), rnd.uniform(868, 966)
            g.curve([(x, y), (x + rnd.uniform(-8, 8), y - rnd.uniform(1, 7)), (x + rnd.uniform(-14, 14), y + rnd.uniform(-3, 3))], 2.2, rnd.choice(('#e6cf92', '#cdb06c')), .85)
        if den:
            falloff(g, LX, 880, 1050, '#0b0813', .82, inner=.10, sy=.5)
            pool(g, LX, 900, 620, 100, '#ffb25a', .60)
        else:
            falloff(g, LX, 880, 1300, '#0b0813', .6, sy=.5)

    def stump(g):
        """Khúc gỗ kê ngồi: vẽ sau lớp tối, có viền như đạo cụ để không chìm vào nền; ngọn đèn hắt sáng cạnh phải."""
        x, ink = LX + 2, '#1c120c'
        contact(g, x, 891, 66, 10, .7)
        body = L([(x - 48, 803), (x - 50, 836), (x - 54, 884), (x - 36, 891), (x, 894), (x + 38, 891), (x + 56, 884), (x + 51, 836), (x + 48, 803)])
        fill(g, body, ['#4e3826', '#8a6442', '#c08a55'] if den else ['#4e3826', '#7a5a3e'], (x - 53, 0), (x + 55, 0))
        tex(g, body, 'go', 1., .5, 'Overlay')
        for k in (-34, -14, 9, 31):
            g.curve([(x + k, 822), (x + k * 1.06 + 2, 850), (x + k * 1.1, 884)], 2.2, '#2e1f14', .6)
        g.c.drawPath(body, g.stroke_paint(ink, 3.4))
        top = O(x, 804, 48, 10)
        fill(g, top, ['#a67f55', '#dcb47e'] if den else '#a58460', (x - 48, 0), (x + 48, 0))
        for r in (34, 21, 9):
            g.c.drawPath(O(x, 804, r, r * .2), g.stroke_paint('#7d5c3a', 1.8, .8))
        g.c.drawPath(top, g.stroke_paint(ink, 3.))

    def near(g):
        timber(g, [(2130, -300), (2130, 1400)], 130, c='#9a7452')
        for i, x in enumerate((-190, -120, -40, 40)):
            _bundle(g, x, 1250, 9, 260 + 30 * (i % 2), f'gần{i}', '#d8ba78')

    b.layer(.25, night)
    b.layer(.70, wall)
    b.layer(.80, rack)
    b.layer(.84, door)
    b.layer(.90, beams)
    b.layer(.92, strings, live=True)
    b.layer(1., floor)
    if ghe:
        b.layer(1., stump)
    b.layer(1.6, near, blur=9)
    if den:
        b.light(LX, LY + 20, 480, '#ffb04e', .52, flicker=.26, depth=.9)
        b.light(LX, LY + 60, 260, '#ffd48a', .30, flicker=.3)
    b.light(330, 380, 260, '#7fa2ea', .20, depth=.7)


def _tower(g, wood, dem):
    """Chòi canh gỗ hai tầng, chân ở y≈830, x 60…780."""
    for x in (170, 610):
        timber(g, [(x + (18 if x < 300 else -18), 800), (x + (30 if x < 300 else -30), 20)], 24, c=shade(wood, -.25))
    # vách ván tầng dưới
    planks_v(g, 176, 604, 560, 806, 44, shade(wood, -.05), 'vách chòi')
    g.rect(330, 596, 120, 210, '#1d1512', outline=False, shade_k=0)
    for q in ((322, 806, 322, 590), (458, 806, 458, 590), (308, 590, 472, 590)):
        timber(g, [q[:2], q[2:]], 15, c=wood)
    for x in (120, 660):
        contact(g, x, 836, 44, 10, .5)
        post(g, x, 28, 830, 36, wood, round_=True, base='#8f8268')
    timber(g, [(60, 372), (720, 372)], 28, c=wood)                           # sàn chòi
    timber(g, [(84, 404), (696, 404)], 16, c=shade(wood, -.2))
    for x in range(80, 710, 42):
        timber(g, [(x, 362), (x, 268)], 9, c=wood)
    timber(g, [(60, 264), (720, 264)], 17, c=shade(wood, .08))
    for x, k in ((120, 1), (660, -1)):
        timber(g, [(x, 520), (x + k * 92, 384)], 17, c=shade(wood, -.12))
        timber(g, [(x, 560), (x + k * 1, 560)], 10, c=wood)
    timber(g, [(20, 34), (760, 34)], 28, c=wood)
    _tile_gate_roof(g, -60, 840, -210, 6, 150, 27, 6, '#77767a', False, 'mái chòi')
    # thang
    timber(g, [(716, 836), (640, 388)], 13, c='#9a7850')
    timber(g, [(772, 836), (688, 388)], 13, c='#9a7850')
    for i in range(9):
        u = (i + .5) / 9.4
        timber(g, [(lerp(716, 640, u), lerp(836, 388, u)), (lerp(772, 688, u), lerp(836, 388, u))], 9, c='#a98a5c')


@asset('HC-BG-013', 'Phố phường ban đêm, tuyết thưa, tường đất', era='CQ', basis='phường có tường đất và cổng phường kiểu Chiến Quốc–Hán; cửa sau kho phường Đông hư cấu', look='cq_dem_vay')
def pho_dem(b, den=True, tuyet=True, mo=.16):
    """Ngã phố: con phố lùi sâu bên trái tới cổng phường đóng kín; bên phải là lưng kho, cửa sau hé sáng dưới mái che, đuốc dựng trên cọc cạnh cửa.
    Phố trước mặt rộng cho đám đông x −120..1000. mo: 0..1 độ hé cửa; den=False: tắt đuốc; tuyet: tuyết đọng."""
    b.floor = 890
    b.mark('goc', 400)
    b.mark('cua', 1240)
    P = Persp(590, 620, 890)
    earth, wood, XL, XR, S1 = '#b09874', '#8a6a4a', -1150, 330, .28
    TX, TY = 1432, 566                                                            # bó đuốc

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#1c2850', '#36477a', '#66709a', '#8f8598'], [0, .45, .8, 1.])
        stars(g, -500, 2420, -300, 380, 130, a=.8)
        smoke_tex(g, R(-500, -300, 2920, 900), '#a9adc4', .46, 3., sx=3.)
        g.glow(330, 130, 360, '#dfe6ff', .55)
        g.ellipse(330, 130, 30, 30, '#f2f1e4', outline=False, shade_k=0)

    def city(g):
        """Tường thành và chòi canh lấp ló cuối phố, một đốm lửa canh."""
        rammed(g, L([(-500, 556), (2420, 540), (2420, 760), (-500, 760)]), '#5f6484', 'thành xa', 14)
        for i in range(44):
            g.rect(-500 + i * 68, 530 + (44 - i) * .3, 36, 30, '#5f6484', outline=False, shade_k=0)
        for x in (420, 500):
            g.limb([(x, 560), (x + (6 if x < 450 else -6), 420)], 9, 8, '#454a68', outline=False)
        g.poly([(392, 428), (528, 428), (520, 452), (400, 452)], '#4b506e', outline=False)
        g.poly([(420, 366), (500, 366), (548, 412), (372, 412)], '#43486a', outline=False)
        g.glow(462, 434, 30, '#ffa850', .95, core=.12)

    def street(g):
        """Hai dãy tường đất, cổng phường cuối phố và mặt phố tuyết thưa; vẽ liền một lớp để chân tường không trượt."""
        fill(g, L([P(XL, 0, S1), P(XR, 0, S1), (2600, 760), (2600, 1390), (-700, 1390), (-700, 700)]), ['#a49a94', '#8f7f6c'], (0, 690), (0, 1100))
        tex(g, R(-500, 690, 2920, 700), 'dat', 1.5, .34, 'Overlay', sx=2.4)
        gx0, gx1 = P(XL, 0, S1)[0], P(XR, 0, S1)[0]                                # cổng phường
        rammed(g, L(P.front(XL, XR, 0, 380, S1)), shade(earth, -.12), 'tường cuối', 12)
        cx = 486
        for x in (cx - 62, cx + 62):
            timber(g, [(x, 698), (x, 556)], 14, c=wood)
        fill(g, R(cx - 56, 578, 112, 120), ['#6d5038', '#4b3627'])
        for x in range(cx - 48, cx + 56, 16):
            g.line([(x, 580), (x, 697)], 1.8, '#33241a', .8)
        g.line([(cx - 56, 640), (cx + 56, 640)], 9, '#8a6a4a')
        tiles(g, [(cx - 84, 512), (cx + 84, 512), (cx + 122, 556), (cx - 122, 556)], 17, 3, '#77767c', 'cổng phường')
        if tuyet:
            fill(g, S([(cx - 88, 508), (cx + 88, 508), (cx + 104, 530), (cx + 30, 522), (cx - 40, 534), (cx - 108, 528)]), ['#f1f4f9', '#c9d2e0'])
        # dãy nhà bên trái: tường, cửa đóng, mái tranh thò
        zz = P.depth(S1, 1.8, 8)
        for i in range(8):
            s0, s1 = zz[i], zz[i + 1]
            h = (400, 420, 290, 390, 410, 280, 420, 400)[i]
            rammed(g, L(P.quad(XL, XL, 0, h, s0, s1)), shade(earth, .06 - .05 * (i % 2)), f'nhà trái{i}', 20)
            if i not in (2, 5):                                                    # nhà mái tranh nhô khỏi tường
                a, d = P(XL, h, s0), P(XL, h, s1)
                e0, e1 = P(XL + 90, h - 40, s0), P(XL + 90, h - 40, s1)
                r0, r1 = P(XL - 160, h + 190, s0), P(XL - 160, h + 190, s1)
                thatch(g, [r0, r1, e1, e0], '#b6a47c', f'mái trái{i}', 4, 30)
                if tuyet:
                    fill(g, L([r0, r1, (lerp(r1[0], e1[0], .55), lerp(r1[1], e1[1], .55)), (lerp(r0[0], e0[0], .4), lerp(r0[1], e0[1], .4))]), ['#eef2f8', '#c3ccdc'], a=.92)
                u0, u1 = lerp(s0, s1, .35), lerp(s0, s1, .62)
                fill(g, L(P.quad(XL, XL, 0, 250, u0, u1)), ['#4e3a2b', '#35271e'])
                g.line([P(XL, 250, u0), P(XL, 250, u1)], 9 * u1, '#8a6a4a')
            elif tuyet:
                g.line([P(XL, h + 4, s0), P(XL, h + 4, s1)], 13 * s1, '#e9eef6')
        # vách hông kho bên phải, chìm trong tối
        q = P.quad(XR, XR, 0, 590, S1, 1.16)
        rammed(g, L(q), shade(earth, -.34), 'hông kho', 24)
        g.line([q[1], q[2]], 12, '#8f8a90')
        if tuyet:                                                                 # tuyết đọng chân tường
            rnd = g.rng('tuyết phố')
            fill(g, S([(-500, 1180), (-500, 1020), P(XL, 0, .82), P(XL, 0, .5), P(XL, 0, S1), P(XL + 130, 0, .4), P(XL + 190, 0, .62), P(XL + 170, 0, .86), (-380, 1010)]), ['#eef2f8', '#c6cfde'], a=.92)
            for i in range(30):
                v = rnd.random() ** 1.6
                y = lerp(708, 1180, v)
                x = lerp(lerp(290, -480, v), lerp(660, 2400, v), rnd.random())
                g.ellipse(x, y, lerp(18, 120, v) * rnd.uniform(.6, 1.2), lerp(2.4, 12, v), '#dfe6f0', outline=False, shade_k=0, alpha=rnd.uniform(.35, .75))
        for k in (-60, 60):                                                        # vệt bánh xe chạy vào phố
            g.curve([P(-330 + k, 0, .3), P(-330 + k, 0, .5), P(-300 + k, 0, .8), P(-260 + k, 0, 1.4)], 5, '#5e5348', .5)
        fill(g, L([P(XR, 0, S1), P(XR, 0, 1.), (1000, 900), (700, 900), (520, 700)]), [('#141830', .10), ('#141830', .42)], (520, 0), (900, 0))
        if den:
            warm(g, 1240, 860, 760, '#ff9a48', .26, sy=.4)

    def store(g):
        """Lưng kho: tường đất nện cao, cửa ván hai cánh hé, mái che nhỏ, gờ ngói và tuyết."""
        rammed(g, R(918, 306, 1520, 588), earth, 'lưng kho', 34)
        fill(g, R(918, 306, 26, 588), [('#ffe9c0', .22), ('#ffe9c0', 0)], (918, 0), (944, 0))
        tiles(g, [(930, 236), (2440, 236), (2440, 312), (892, 312)], 74, 3, '#7c7a80', 'gờ kho')
        if tuyet:
            rnd = g.rng('tuyết gờ')
            low = [(936 + i * 40, 250 + rnd.uniform(2, 30)) for i in range(39)]
            fill(g, L([(932, 226), (2460, 226), *low[::-1]]), ['#f1f4f9', '#c6cfde'])
        for x in (1700, 2060):                                                    # cột gỗ chìm trong tường
            timber(g, [(x, 316), (x, 892)], 26, c=shade(wood, -.05))
        fill(g, R(1826, 420, 120, 54), ['#2b2220', '#1a1518'])                    # ô thông hơi
        for i in range(5):
            timber(g, [(1838 + i * 24, 418), (1838 + i * 24, 476)], 8, c=wood)
        # khung cửa
        X0, X1, Y0 = 1150, 1330, 556
        fill(g, R(X0, Y0, X1 - X0, 336), ['#ffcf86', '#e79a4c'] if den else ['#2a211d', '#191518'])
        w = (X1 - X0) / 2
        for side, k in ((0, 1.), (1, 1 - mo * 1.6)):                                # cánh phải hé
            x0 = X0 if side == 0 else X1 - w * k
            pth = L([(x0, Y0), (x0 + w * k, Y0), (x0 + w * k, 892), (x0, 892 + (8 if side else 0))])
            fill(g, pth, [shade(wood, .10), shade(wood, -.24)])
            planks_v(g, x0, x0 + w * k, Y0, 892, 24, shade(wood, -.04 - .06 * side), f'cánh{side}', path=pth)
            for y in (620, 820):
                g.rect(x0 + 3, y, w * k - 6, 13, shade(wood, .06), outline=False)
        g.c.drawPath(O(X0 + w - 16, 730, 9, 11), g.stroke_paint('#b49350', 4))
        for x in (X0 - 12, X1 + 12):
            timber(g, [(x, 892), (x, Y0 - 16)], 25, c=shade(wood, .06))
        timber(g, [(X0 - 40, Y0 - 12), (X1 + 40, Y0 - 12)], 25, c=shade(wood, .10))
        fill(g, R(X0 - 34, 884, X1 - X0 + 68, 15), ['#a39a8c', '#6f675c'])           # bậc cửa đá
        # mái che tranh trên hai con sơn
        for x in (X0 - 26, X1 + 26):
            timber(g, [(x, 536), (x + (34 if x < 1200 else -34), 470)], 12, c=wood)
        thatch(g, [(1130, 420), (1350, 420), (1424, 520), (1056, 520)], '#b6a47c', 'mái che', 4, 34)
        if tuyet:
            fill(g, S([(1126, 414), (1354, 414), (1384, 462), (1320, 450), (1240, 474), (1160, 452), (1100, 470)]), ['#f3f5fa', '#c9d2e0'])
        contact(g, 1500, 894, 60, 9, .5)                                           # chum và chồng rổ cạnh cửa
        fill(g, S([(1470, 892), (1444, 850), (1448, 806), (1470, 780), (1526, 780), (1548, 806), (1552, 850), (1528, 892)]), ['#9b8f80', '#554b42'], (1444, 0), (1552, 0))
        g.ellipse(1498, 780, 30, 7, '#3a322c', outline=False, shade_k=0)
        for i in range(4):
            fill(g, S([(1584, 892 - i * 13), (1580, 878 - i * 13), (1668, 878 - i * 13), (1664, 892 - i * 13)]), [shade('#b99a62', .1 - .05 * (i % 2)), '#7a6038'])
        fill(g, R(900, 800, 1540, 94), [('#1a1420', 0), ('#1a1420', .34)])
        if den:
            warm(g, TX, 620, 430, '#ff9a48', .72)
            falloff(g, 1330, 690, 1150, '#0a0c20', .76, inner=.16)

    def stand(g):
        """Giá đuốc dựng trên đất: cọc gỗ sẫm chạy suốt từ chậu sắt xuống bệ đá, vẽ sau lớp ánh sáng nên viền còn nguyên trong tối; cắt khung ở đâu cũng thấy lửa cắm trên cọc."""
        ink, c, lit = '#0e0908', '#4a3122', '#f0a050'
        contact(g, TX + 4, 896, 74, 11, .7)
        for x, w, h in ((TX - 30, 44, 26), (TX + 30, 48, 24), (TX, 46, 34)):       # đá chèn chân cọc
            ob_ = S([(x - w / 2, 898), (x - w * .46, 898 - h * .7), (x - w * .1, 898 - h), (x + w * .34, 898 - h * .86), (x + w / 2, 898)])
            fill(g, ob_, ['#7d6f64', '#3a322f'])
            g.c.drawPath(ob_, g.stroke_paint(ink, 3.4))
        g.line([(TX, 880), (TX, TY + 34)], 22, ink, cap='butt')
        g.line([(TX, 880), (TX, TY + 34)], 15, c, cap='butt')
        if den:
            fill(g, R(TX - 7.5, TY + 40, 5, 300), [(lit, .9), (lit, .12)])
        for y in (TY + 96, TY + 210):                                              # dây lạt quấn cọc
            g.line([(TX - 10, y), (TX + 10, y - 4)], 9, ink)
            g.line([(TX - 8, y), (TX + 8, y - 4)], 4.5, '#b98a52')
        for k in (-1, 1):                                                          # tay đỡ chậu
            g.line([(TX + k * 2, TY + 74), (TX + k * 24, TY + 36)], 10, ink)
            g.line([(TX + k * 2, TY + 74), (TX + k * 24, TY + 36)], 4.5, '#5a4a40')
        for x, y, r in ((-19, -2, -16), (-7, -10, -5), (7, -9, 6), (19, -1, 15)):   # bó củi tẩm mỡ trong chậu
            with g.at(TX + x, TY + 16, rot=r):
                g.line([(0, 8), (0, y - 6)], 11, ink)
                g.line([(0, 8), (0, y - 6)], 6, '#6a452c')
        bowl = S([(TX - 36, TY + 8), (TX - 31, TY + 28), (TX - 14, TY + 42), (TX + 14, TY + 42), (TX + 31, TY + 28), (TX + 36, TY + 8)])
        fill(g, bowl, ['#4a3a34', '#1d1614'])
        g.c.drawPath(bowl, g.stroke_paint(ink, 4.4))
        for k in (-18, 0, 18):                                                     # nan sắt
            g.line([(TX + k * 1.4, TY + 10), (TX + k * .7, TY + 38)], 3, '#8a5c3a', .8)
        g.line([(TX - 38, TY + 8), (TX + 38, TY + 8)], 10, ink)
        g.line([(TX - 36, TY + 7), (TX + 36, TY + 7)], 4.6, lit if den else '#6a5a50')

    def fire(g):
        flame(g, TX - 6, TY + 12, 44, phase=2.)
        flame(g, TX + 7, TY + 12, 38, phase=4.4, sp=11)
        flame(g, TX, TY + 14, 70, phase=.4)
        rnd = g.rng('tàn đuốc')
        for i in range(6):
            u = (g.t * .34 + i / 6) % 1.
            g.ellipse(TX + 34 * math.sin(i * 2.4 + u * 4), TY - 30 - 150 * u, 2.4 * (1 - u) + .6, 2.4 * (1 - u) + .6, '#ffb868', outline=False, shade_k=0, alpha=(1 - u) * .9)

    def floor(g):
        ground(g, 812, '#a08d76', pebbles=60, top='#a69885')
        if tuyet:
            rnd = g.rng('tuyết sàn')
            for _ in range(34):
                x, y = rnd.uniform(-480, 2400), rnd.uniform(850, 1240)
                g.ellipse(x, y, rnd.uniform(40, 190), rnd.uniform(4, 13), '#e6ecf5', outline=False, shade_k=0, alpha=rnd.uniform(.3, .7), blur=2)
            for i in range(17):                                                   # dấu chân tới cửa
                x = 300 + i * 52
                g.ellipse(x, 930 - 26 * clamp(i / 16) + (7 if i % 2 else -5), 13, 4.4, '#5b5048', outline=False, shade_k=0, alpha=.6)
        if den:
            falloff(g, 1300, 880, 1300, '#0a0c20', .72, inner=.12, sy=.42)
            pool(g, 1290, 900, 520, 74, '#ff9c4c', .62)
            fill(g, L([(1306, 896), (1332, 896), (1430, 1060), (1300, 1060)]), [('#ffce86', .55), ('#ffce86', 0)], (0, 896), (0, 1060), blur=6)
        fade_top(g, 812, 872)

    def near(g):
        """Góc mái hiên và càng xe phủ tuyết sát máy."""
        thatch(g, [(-700, -260), (150, -260), (330, 46), (-700, 150)], '#8f8262', 'hiên gần', 5, 40)
        fill(g, S([(-640, 1160), (-420, 1010), (-60, 1000), (170, 1070), (240, 1200), (200, 1400), (-640, 1400)]), ['#c3ccdc', '#8d97ad'])
        g.limb([(1890, 1220), (2200, 1010), (2560, 930)], 30, 24, '#8a6a4a', outline=False)
        g.c.drawPath(O(2140, 1230, 190, 190), g.stroke_paint('#7d6043', 34))

    b.layer(.1, sky)
    b.layer(.28, city)
    b.layer(.97, street)
    b.layer(1., floor)
    b.layer(1., store)
    b.layer(1., stand)
    if den:
        b.layer(1., fire, live=True)
        b.light(TX, TY - 26, 210, '#ffb25a', .80, flicker=.30)
        b.light(TX - 90, 700, 760, '#ff8f3a', .34, flicker=.22)
        b.light(1318, 730, 170, '#ffc673', .45, flicker=.10)
    b.light(330, 130, 120, '#eef2ff', .75, depth=.1)
    b.light(300, 620, 900, '#9db2ff', .20, depth=.9)
    b.layer(1.5, near, blur=9)


@asset('HC-BG-014', 'Mặt thành ban đêm có chòi canh', era='CQ', basis='thành đất nện Chiến Quốc có lan can răng và chòi gỗ; Hàm Đan bị vây 259–257 TCN, dựng khái quát', look='cq_dem_vay')
def mat_thanh(b, lua=True, troi='dem'):
    """Đứng trên mặt thành nhìn ra đồng tối đầy đốm lửa trại xa. Chòi canh gỗ bên trái, đường mặt thành rộng cho đám đông.
    lua=False: ngoài thành không còn lửa (quân đã rút); troi: 'dem' | 'sang'."""
    b.floor = 895
    b.mark('choi', 420)
    b.mark('lan', 1240, 870)
    earth, wood = '#a48c69', '#80603f'
    dem = troi == 'dem'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1100, ['#1e2a50', '#3a4c7e', '#6d7698', '#8d7a78'] if dem else ['#8fa6b8', '#c4cdc6', '#efdcb4', '#eed9ae'], [0, .45, .74, 1.])
        if dem:
            stars(g, -500, 2420, -300, 520, 220, a=1.)
            g.ellipse(1700, 70, 34, 34, '#f4eeda', outline=False, shade_k=0)
            g.ellipse(1686, 62, 32, 32, '#2f3f6e', outline=False, shade_k=0)
        smoke_tex(g, R(-500, -300, 2920, 900), '#8f8898' if dem else '#fff4da', .42, 3.2, sx=3.2)

    def plain(g):
        """Đồng ngoài thành, dãy núi thấp, trại vây chỉ là đốm lửa và khói."""
        g.poly([(-500, 570), (-100, 520), (300, 548), (760, 500), (1200, 544), (1650, 508), (2100, 546), (2420, 520), (2420, 700), (-500, 700)], '#4b5270' if dem else '#a9b0a4', outline=False, shade_k=0)
        fill(g, R(-500, 566, 2920, 420), ['#5a5c70', '#3f4155'] if dem else ['#b9b494', '#a59f7c'])
        tex(g, R(-500, 566, 2920, 420), 'dat', 1.6, .30, 'Overlay', sx=4)
        rnd = g.rng('lều')
        for _ in range(70):                                                      # lều trại rất nhỏ
            v = rnd.random()
            x, y, s = rnd.uniform(300, 2420), lerp(582, 650, v), lerp(5, 13, v)
            g.poly([(x - s, y), (x, y - s * .9), (x + s, y)], '#33354a' if dem else '#8d8668', outline=False, shade_k=0, alpha=.8)

    def fires(g):
        """Đốm lửa trại nhấp nháy; vị trí cố định."""
        rnd = g.rng('đốm lửa')
        for i in range(34):
            v = rnd.random()
            x, y, p = rnd.uniform(240, 2400), lerp(580, 654, v), rnd.uniform(0, 6)
            k = .72 + .28 * math.sin(g.t * (2.6 + p * .5) + p * 5)
            r = lerp(9, 24, v)
            g.glow(x, y, r, '#ff9a44', .95 * k, core=.10)
            if i % 4 == 0:
                g.glow(x, y, 1.8 + v, '#ffe9b0', 1., core=.5)

    def city_wall(g):
        """Thành chạy lùi về bên phải, có chòi thứ hai nhỏ xa."""
        rammed(g, L([(1500, 640), (2420, 600), (2420, 900), (1300, 900)]), shade(earth, -.1), 'thành xa', 16)
        for i in range(13):
            x = 1516 + i * 72
            y = 640 - (x - 1500) * .0435
            g.poly([(x, y + 4), (x + 38, y + 2), (x + 38, y - 24), (x, y - 22)], shade(earth, -.08), outline=False, shade_k=0)
        for x in (1960, 2070):
            timber(g, [(x, 620), (x + 4, 470)], 11, c=wood)
        g.rect(1950, 500, 140, 40, shade(wood, -.1), outline=False)
        tiles(g, [(1968, 430), (2068, 430), (2120, 482), (1916, 482)], 13, 3, '#6d6c70', 'chòi xa')
        falloff(g, 700, 700, 1500, '#0a0c1e', .55 if dem else .2, inner=.2)

    def tower(g):
        """Chòi canh gỗ hai tầng: bốn cột, sàn cao, lan can, mái ngói."""
        with g.at(86, 838, scale=.80):
            with g.at(0, -838):
                _tower(g, wood, dem)
        if dem:
            warm(g, 800, 700, 560, '#ff9440', .30)
            falloff(g, 760, 720, 1200, '#0a0c1e', .74, inner=.10)

    def parapet(g):
        """Lan can răng đất nện, sau lưng nhân vật."""
        rammed(g, R(-500, 742, 2920, 90), earth, 'lan can', 22)
        for i in range(17):
            x = -470 + i * 176
            rammed(g, L([(x, 744), (x + 4, 648), (x + 98, 646), (x + 104, 744)]), shade(earth, .04), f'răng{i}', 22)
            g.line([(x + 4, 648), (x + 98, 646)], 5, shade(earth, .38), .55)
            fill(g, L([(x + 98, 646), (x + 122, 660), (x + 126, 744), (x + 104, 744)]), [shade(earth, -.35), shade(earth, -.5)])
        g.line([(-500, 742), (2420, 742)], 4, shade(earth, .3), .4)
        if dem:
            warm(g, 830, 760, 520, '#ff9440', .42)
            falloff(g, 830, 760, 1300, '#0a0c1e', .72, inner=.12)

    def deck(g):
        ground(g, 806, '#a08863', pebbles=60, top='#a8906a')
        for i in range(6):
            g.line([(-500, 826 + i * i * 14), (2420, 824 + i * i * 14)], 2.4, '#6d5a3e', .30)
        rnd = g.rng('bao đá')
        for x, y in ((980, 838), (1036, 846), (1008, 806), (1880, 850), (1946, 846), (1912, 812), (2010, 850)):     # đá và bao đất xếp chân lan can
            w = rnd.uniform(34, 46)
            contact(g, x, y + 4, w, 6, .4)
            fill(g, S([(x - w, y), (x - w * .8, y - 34), (x, y - 44), (x + w * .8, y - 32), (x + w, y)]), [shade('#9a8a70', .12), shade('#9a8a70', -.3)])
        if dem:
            falloff(g, 840, 870, 1350, '#0a0c1e', .78, inner=.12, sy=.5)
            pool(g, 840, 890, 640, 100, '#ff9a44', .66)

    def brazier(g):
        """Chậu lửa ba chân ở chân chòi."""
        x, y = 838, 846
        contact(g, x, y, 60, 9, .5)
        for k in (-30, 0, 30):
            g.line([(x + k * .6, y - 70), (x + k * 1.25, y)], 7, '#3b3230')
        flame(g, x - 12, y - 72, 74, phase=1.)
        flame(g, x + 16, y - 72, 62, phase=3.4, sp=11)
        flame(g, x + 2, y - 72, 96, phase=.2, sp=8)
        g.poly([(x - 44, y - 88), (x + 44, y - 88), (x + 28, y - 58), (x - 28, y - 58)], '#4d403a', outline=False)
        g.line([(x - 44, y - 88), (x + 44, y - 88)], 5, '#c97a40')
        rnd = g.rng('tàn lửa')
        for i in range(7):
            u = (g.t * .34 + i / 7) % 1.
            g.ellipse(x + 40 * math.sin(i * 2.1 + g.t * .9) * u + 24 * u, y - 100 - 250 * u, 2.4 * (1 - u) + .8, 2.4 * (1 - u) + .8, '#ffb45c', outline=False, shade_k=0, alpha=1 - u)

    def near(g):
        rammed(g, L([(-520, 1130), (260, 1120), (280, 1400), (-520, 1400)]), '#c9ad82', 'gần', 50)
        rammed(g, L([(1700, 1140), (2440, 1120), (2440, 1400), (1680, 1400)]), '#c9ad82', 'gần b', 50)
        g.curve([(2230, -300), (2236, 300), (2224, 1100)], 26, '#a98458')

    b.layer(.05, sky)
    b.layer(.20, plain)
    if lua and dem:
        b.layer(.21, fires, live=True)
        b.light(1350, 600, 620, '#ff8a3c', .20, flicker=.12, depth=.21)
    b.layer(.52, city_wall)
    b.layer(.88, parapet)
    b.layer(.94, tower)
    b.layer(1., deck)
    if dem:
        b.layer(1.0, brazier, live=True)
        b.light(838, 740, 430, '#ff9a44', .62, flicker=.30)
        b.light(838, 700, 900, '#ff7a2a', .16, flicker=.25)
    b.layer(1.7, near, blur=9)


@asset('HC-BG-015', 'Sân giếng phường buổi sáng', era='CQ', basis='giếng thành gỗ và cần vọt (kiết cao) được sách Trang Tử nhắc tới; sân phường Hàm Đan dựng khái quát', look='cq_som_mai')
def san_gieng(b, xuan=False, suong=.8, gau=True):
    """Sân chung hình chữ U: tường đất có ngõ bên trái, giếng thành gỗ với cần vọt ở giữa trái, nhà hiên thấp mái tranh chạy hết bên phải.
    'gieng' là chỗ đứng bên phải thành giếng (giếng ở x 430..590); 'hien' là chỗ ngồi hoặc đứng trước bậc hiên. xuan: cây nảy lộc; gau: có gàu treo."""
    b.floor = 888
    b.mark('gieng', 720)
    b.mark('hien', 1500, 880)
    earth, wood = '#b7a07a', '#7d6146'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#9fb8c4', '#cdd8d2', '#f3e6c6', '#f0dfba'], [0, .5, .86, 1.])
        g.glow(60, 430, 700, '#fff0c8', .85)
        smoke_tex(g, R(-500, -300, 2920, 800), '#fdf7e6', .5, 3., sx=2.8)

    def far(g):
        """Nóc nhà phường và chòi canh thành xa."""
        rammed(g, L([(-500, 470), (2420, 440), (2420, 640), (-500, 640)]), '#c0b492', 'thành sau', 15)
        for i in range(33):
            x = -480 + i * 90
            g.rect(x, 448 - i * .9, 46, 24, '#bcb08e', outline=False, shade_k=0)
        for x in (742, 838):
            timber(g, [(x, 470), (x + (4 if x < 800 else -4), 330)], 12, c='#9c8d74')
        g.rect(728, 344, 126, 36, '#a2937a', outline=False, shade_k=0)
        tiles(g, [(752, 262), (828, 262), (884, 322), (696, 322)], 12, 3, '#9a978c', 'chòi sau')
        for i, (x, w, y) in enumerate(((-380, 300, 568), (0, 280, 552), (420, 330, 566), (880, 300, 548))):
            thatch(g, [(x + 46, y - 84), (x + w - 46, y - 84), (x + w, y), (x, y)], '#b0a07a', f'nóc{i}', 4, 30)
            g.rect(x + 22, y, w - 44, 100, '#bba985', outline=False, shade_k=0)
        mist(g, 600, 70, '#f6eeda', .75)

    def back(g):
        """Tường đất cuối sân, ngõ ra phố đón nắng, dây phơi."""
        lane = [(-10, 830), (-10, 560), (150, 560), (150, 830)]
        fill(g, L(lane), ['#fff2d0', '#e8d2a2'])
        g.poly([(-10, 830), (-10, 640), (40, 660), (40, 810)], '#cdb88e', outline=False, shade_k=0)
        rammed(g, cut(R(-500, 536, 2920, 340), L(lane)), earth, 'tường sân', 25)
        for x in (-16, 156):
            timber(g, [(x, 838), (x, 548)], 21, c=wood)
        timber(g, [(-48, 552), (188, 552)], 22, c=wood)
        thatch(g, [(-500, 486), (1580, 486), (1600, 548), (-500, 548)], '#a8946a', 'nóc tường', 3, 110)
        fill(g, R(-500, 548, 2100, 46), [('#2a1c14', .42), ('#2a1c14', 0)])
        warm(g, 70, 720, 380, '#fff0c4', .5)
        falloff(g, 260, 700, 1300, '#30241f', .40, inner=.2)
        for x, h, w in ((250, 74, 30), (324, 96, 38), (1010, 82, 34)):             # chum vại sát tường
            contact(g, x, 846, w * 1.2, 7, .4)
            fill(g, S([(x - w * .6, 844), (x - w, 844 - h * .5), (x - w * .66, 844 - h * .92), (x + w * .66, 844 - h * .92), (x + w, 844 - h * .5), (x + w * .6, 844)]), ['#9a8671', '#6c594a', '#42362e'], (x - w, 0), (x + w, 0))
            g.ellipse(x, 844 - h * .94, w * .66, 6, '#2c231d', outline='#8f7b68', width=4, shade_k=0)

    def tree(g):
        """Cây hòe già giữa sân sau giếng."""
        contact(g, 880, 856, 110, 12, .4)
        bare_tree(g, 880, 856, 740, key='hòe', c='#75614d', w=50, spread=27, levels=7, lean=-4)
        if xuan:
            rnd = g.rng('lộc')
            for _ in range(420):
                a, d = rnd.uniform(0, math.tau), rnd.random() ** .5
                g.ellipse(850 + 330 * d * math.cos(a), 330 + 210 * d * math.sin(a), rnd.uniform(3, 7), rnd.uniform(2, 4), rnd.choice(('#a9c06a', '#8fae58', '#c9d48a')), outline=False, shade_k=0, alpha=.85)

    def house(g):
        """Nhà hiên: vách trát, cửa chấn song gỗ, mái tranh chìa ra, nền cao một bậc."""
        rammed(g, R(1180, 400, 1300, 470), shade(earth, .10), 'vách nhà', 60)
        for x, w in ((1300, 150), (1660, 150), (2010, 150)):                        # cửa sổ song gỗ, cửa kéo màn cói
            y0, y1 = (560, 720) if x != 1660 else (540, 838)
            g.rect(x, y0, w, y1 - y0, '#33271f', outline=False, shade_k=0)
            if x == 1660:
                fill(g, R(x + 6, y0, w - 60, y1 - y0), ['#b89d6b', '#8d744a'])      # màn cói vén nửa
                for i in range(12):
                    g.line([(x + 6, y0 + 12 + i * 24), (x + w - 54, y0 + 14 + i * 24)], 3, '#6f5937', .5)
            else:
                for k in range(6):
                    timber(g, [(x + 14 + k * 24.4, y0), (x + 14 + k * 24.4, y1)], 9, c=shade(wood, .1), grain=0)
            for q in ([(x - 8, y0 - 6), (x + w + 8, y0 - 6)], [(x - 8, y1 + 4), (x + w + 8, y1 + 4)], [(x - 5, y0), (x - 5, y1)], [(x + w + 5, y0), (x + w + 5, y1)]):
                timber(g, q, 14, c=wood)
        for x in (1530, 1890, 2230):                                                # xâu ngũ cốc rỗng, giỏ treo vách
            g.line([(x, 520), (x, 580)], 3, '#8d744a')
            fill(g, S([(x - 30, 584), (x - 24, 632), (x + 24, 632), (x + 30, 584)]), ['#c4a872', '#8a6f42'])
            for k in range(3):
                g.line([(x - 27 + k, 596 + k * 12), (x + 27 - k, 596 + k * 12)], 2.4, '#6b5432', .6)
        fill(g, R(1180, 400, 1300, 230), [('#23170f', .78), ('#23170f', 0)])
        falloff(g, 1000, 760, 1400, '#2c201a', .52, inner=.2)
        fill(g, L([(1140, 838), (2480, 838), (2480, 872), (1112, 872)]), [shade(earth, .24), shade(earth, .02)])       # nền hiên
        fill(g, R(1112, 870, 1370, 28), [shade(earth, -.22), shade(earth, -.42)])
        g.line([(1112, 871), (2480, 871)], 3, shade(earth, .5), .7)

    def eave(g):
        for x in (1190, 1580, 1960, 2340):
            contact(g, x, 866, 32, 6, .45)
            post(g, x, 420, 862, 27, '#8a6a4c', round_=True, base='#a89a82')
        timber(g, [(1120, 424), (2480, 424)], 25, c='#7f6145')
        for x in range(1130, 2480, 58):
            timber(g, [(x, 418), (x - 22, 446)], 11, c='#94734f', grain=0)
        thatch(g, [(1230, 40), (2560, 40), (2560, 436), (1060, 436)], '#b59c68', 'mái hiên', 8, 80)
        rnd = g.rng('rủ')
        for _ in range(210):
            x = rnd.uniform(1062, 2480)
            g.line([(x, 428), (x + rnd.uniform(-5, 5), 440 + rnd.uniform(4, 22))], 2.6, shade('#b59c68', rnd.uniform(-.4, .2)), .85)
        falloff(g, 1000, 420, 1500, '#2c201a', .42, inner=.2)

    def yard(g):
        ground(g, 794, '#b19c76', pebbles=70, top='#c6b48e')
        rnd = g.rng('sân')
        for i in range(24):                                                       # đá lát quanh giếng, ướt nước
            a = i / 24 * math.tau
            x, y = 510 + 176 * math.cos(a) * rnd.uniform(.84, 1.1), 872 + 42 * math.sin(a) * rnd.uniform(.84, 1.1)
            fill(g, S([(x - 30, y), (x - 18, y - 9), (x + 18, y - 9), (x + 30, y + 1), (x + 14, y + 9), (x - 20, y + 8)]), [shade('#9c9484', .16), shade('#9c9484', -.24)])
        g.ellipse(690, 926, 120, 13, '#dfe6de', outline=False, shade_k=0, alpha=.6)
        g.ellipse(660, 924, 60, 5, '#ffffff', outline=False, shade_k=0, alpha=.5)
        fill(g, L([(-10, 830), (150, 830), (980, 1090), (420, 1160)]), [('#fff0c4', .55), ('#fff0c4', 0)], (0, 830), (300, 1130), blur=16)
        shaft(g, [(-60, 520), (150, 560), (1180, 1010), (560, 1060)], '#ffeec2', .34, 26, (20, 540), (900, 1040))
        falloff(g, 480, 850, 1650, '#2a1f1c', .48, inner=.25, sy=.5)
        fade_top(g, 794, 846)

    def well(g):
        """Thành giếng gỗ xếp lồng, cột chạc và cần vọt đối trọng đá."""
        x = 510
        contact(g, 250, 868, 44, 8, .45)
        timber(g, [(250, 868), (252, 556)], 27, 22, c='#84684a')
        for k in (-1, 1):
            timber(g, [(251, 580), (251 + k * 26, 520)], 15, c='#84684a')
        contact(g, x, 884, 118, 12, .5)
        g.poly([(x - 84, 800), (x + 84, 800), (x + 62, 782), (x - 62, 782)], '#1d1613', outline=False, shade_k=0)
        for j in range(4):                                                        # thành giếng: xà chồng so le, đầu thò ra
            y = 868 - j * 21
            timber(g, [(x - 96 - (j % 2) * 12, y), (x + 96 + (j % 2) * 12, y)], 22, c=('#8f7151', '#7c6146')[j % 2])
            for k in (-1, 1):
                g.ellipse(x + k * (72 + (j % 2) * 4), y, 9, 9, '#a98a66', outline=False)
                g.ellipse(x + k * (72 + (j % 2) * 4), y, 4, 4, '#6d5439', outline=False, shade_k=0)
        for k in (-1, 1):
            timber(g, [(x + k * 86, 806), (x + k * 60, 780)], 15, c='#7c6146')
        timber(g, [(x - 66, 781), (x + 66, 781)], 12, c='#6d5439')
        g.line([(x - 92, 794), (x + 92, 794)], 3, '#e3c79a', .7)

    def sweep(g):
        """Cần vọt nhún rất nhẹ, dây và gàu đung đưa."""
        r = .8 * math.sin(g.t * .7)
        with g.at(252, 540, rot=r):
            g.limb([(-226, 142), (0, 0), (260, -164)], 25, 11, '#94744f')
            for k in (-9, 0, 9):
                g.line([(k, -13), (k + 7, 13)], 4, '#cdb27e')
            g.ellipse(-206, 160, 40, 33, '#8d8778')
            g.line([(-232, 142), (-180, 178)], 5, '#cdb27e')
            g.line([(-180, 138), (-232, 180)], 5, '#cdb27e')
        tip = 252 + 260 * math.cos(math.radians(r)) + 164 * math.sin(math.radians(r)), 540 - 164 * math.cos(math.radians(r)) + 260 * math.sin(math.radians(r))
        if gau:
            q = 5 * math.sin(g.t * .9 + 1)
            y = tip[1] + 290
            g.line([tip, (tip[0] + q, y)], 4, '#a98f5e')
            with g.at(tip[0] + q, y, rot=q * .8):
                g.curve([(-26, 26), (0, 0), (26, 26)], 4, '#5f4a33')
                g.poly([(-30, 24), (30, 24), (22, 72), (-22, 72)], '#a27e55')
                for k in (36, 58):
                    g.line([(-27 + (k - 24) * .16, k), (27 - (k - 24) * .16, k)], 4, '#5f4a33')
                g.ellipse(0, 24, 30, 6, '#cfdcd6')

    def cloth(g):
        """Hai tấm vải gai phơi giữa cây và cột hiên."""
        a, c = (900, 606), (1186, 560)
        g.curve([a, (1040, 606), c], 2.6, '#7d6a4e')
        for u, w, h, col in ((.26, 74, 118, '#d6cbb0'), (.62, 92, 140, '#a9b0a2')):
            x, y = lerp(a[0], c[0], u), lerp(a[1], c[1], u) + 20 * 4 * u * (1 - u) * .5
            q = 6 * math.sin(g.t * 1.1 + u * 7)
            fill(g, L([(x - w / 2, y), (x, y + 3), (x + w / 2, y - 6), (x + w / 2 + q * .4, y + h * .5), (x + w / 2 + q, y + h), (x + q * .6, y + h - 7), (x - w / 2 + q, y + h + 3), (x - w / 2 + q * .4, y + h * .5)]), [shade(col, .1), shade(col, -.16)])
            g.line([(x - 6, y + 10), (x - 6 + q * .7, y + h - 10)], 3, shade(col, -.25), .6)

    def fog(g):
        drift(g, 770, 80, '#fbf5e6', .42 * suong, 6, 8.)

    def near(g):
        fill(g, L([(-700, -300), (-120, -300), (-190, 60), (-700, 120)]), [_front('#a08a5e'), _front('#7d6943')])
        g.limb([(-290, -300), (-280, 1400)], 90, 96, _front('#8a6a4c'), outline=False)
        for x, y, w, h in ((2230, 1230, 150, 330), (2010, 1330, 110, 200)):
            fill(g, S([(x - w * .6, y + h * .5), (x - w, y), (x - w * .5, y - h * .46), (x + w * .5, y - h * .46), (x + w, y), (x + w * .6, y + h * .5)]), [_front('#9a8671'), _front('#4d4036')], (x - w, 0), (x + w, 0))

    b.layer(.08, sky)
    b.layer(.26, far)
    b.layer(.74, back)
    if suong > 0:
        b.layer(.76, fog, live=True)
    b.layer(.86, tree)
    b.layer(1., yard)
    b.layer(1., house)
    b.layer(1., cloth, live=True)
    b.layer(1., eave)
    b.layer(1., well)
    b.layer(1., sweep, live=True)
    b.layer(1.55, near, blur=10)
    b.light(70, 640, 560, '#ffe4a6', .62, depth=.74)
    b.light(560, 820, 760, '#ffeabc', .30)


@asset('HC-BG-016', 'Mái hiên bếp cháo', era='CQ', basis='bếp đất đắp và nồi gốm đáy tròn thời Chiến Quốc; việc phát cháo khi thành bị vây dựng khái quát', look='cq_som_mai')
def bep_chao(b, lua=True, hoi=True, tuyet=False):
    """Đứng trong lán nhìn ra phố: mép mái rạ chạy suốt phía trên, hai cột chia khung, phố sớm mù sáng phía sau.
    Bếp đất hai nồi đứng TRƯỚC người nấu ('noi', chỉ thấy từ hông trở lên); 'hang' là đầu hàng người bên phải bếp, chỗ rộng tới x=2100."""
    b.floor = 890
    b.mark('noi', 420, 852)
    b.mark('hang', 1180)
    earth, wood = '#b39a72', '#76593f'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1300, ['#b3c0c4', '#dcdccb', '#f7ebcd', '#f3e4c2'], [0, .35, .62, 1.])
        g.glow(1420, 430, 760, '#fff4d4', .9)

    def across(g):
        """Dãy nhà bên kia phố trong mù."""
        for i, (x, w, y, t) in enumerate(((-420, 520, 470, 0), (160, 440, 500, 1), (900, 420, 486, 0), (1640, 460, 474, 1), (2130, 420, 500, 0))):
            rammed(g, R(x + 30, y, w - 60, 260), '#c4b38e', f'nhà{i}', 24)
            g.rect(x + w * .42, y + 70, 70, 190, '#8f7f66', outline=False, shade_k=0)
            for k in range(2):
                g.rect(x + w * (.18 + .5 * k), y + 84, 48, 52, '#97876d', outline=False, shade_k=0)
            q = [(x + 60, y - 120), (x + w - 60, y - 120), (x + w, y + 14), (x, y + 14)]
            tiles(g, q, 26, 5, '#a8a497', f'mái{i}') if t else thatch(g, q, '#bda97c', f'mái{i}', 5, 46)
            if tuyet:
                snow_line(g, [(x + 62, y - 100), (x + w - 62, y - 100)], 20, key=f'nóc{i}')
        for x in (700, 1420):
            bare_tree(g, x, 740, 360, key=f'phố{x}', c='#9c8d78', w=16, spread=25, levels=6)
        fill(g, R(-500, 730, 2920, 700), ['#d2c29b', '#bda984'] if not tuyet else ['#e6e6e0', '#cbc8bc'])
        mist(g, 700, 90, '#fbf4e0', .85)

    def street(g):
        """Mép phố: rãnh nước, xe cút kít dựng, sọt không."""
        fill(g, R(-500, 776, 2920, 120), ['#bfab82', '#a8946c'])
        tex(g, R(-500, 776, 2920, 120), 'dat', 1.3, .3, 'Overlay', sx=2.4)
        fill(g, R(-500, 822, 2920, 9), ['#7b6a4e', '#8f7c5a'])
        x, y = 1900, 806                                                          # xe cút kít một bánh
        contact(g, x, y + 4, 120, 9, .4)
        g.c.drawPath(O(x - 60, y - 36, 38, 38), g.stroke_paint('#6d543b', 9))
        for a in range(0, 180, 45):
            r = math.radians(a)
            g.line([(x - 60 - 34 * math.cos(r), y - 36 - 34 * math.sin(r)), (x - 60 + 34 * math.cos(r), y - 36 + 34 * math.sin(r))], 5, '#80664a')
        timber(g, [(x - 74, y - 40), (x + 128, y - 74)], 12, c='#80664a')
        timber(g, [(x + 52, y - 60), (x + 62, y)], 10, c='#80664a')
        for k in range(4):
            fill(g, S([(x - 20 + k * 3, y - 62 - k * 17), (x + 60 - k * 2, y - 72 - k * 17), (x + 58 - k * 2, y - 58 - k * 17), (x - 22 + k * 3, y - 48 - k * 17)]), ['#bfa871', '#8f7a4c'])
        falloff(g, 1300, 780, 1500, '#3a2c20', .30, inner=.3)

    def roof(g):
        """Mặt dưới mái rạ, xà, cột, đồ treo: khung tối quanh phố sáng."""
        under = L([(-500, -300), (2420, -300), (2420, 236), (-500, 236)])
        fill(g, under, ['#2c211a', '#5b4631'])
        g.c.save()
        g.c.clipPath(under)
        for x in range(-900, 2900, 104):                                          # rui chạy về điểm tụ xa
            timber(g, [(960 + (x - 960) * 1.5, -300), (x, 236)], 17, 13, c='#6d5239')
        for y in (-120, 40, 160):
            g.line([(-500, y), (2420, y)], 9, '#7d6244', .7)
        rnd = g.rng('rạ dưới')
        for _ in range(420):
            x, y = rnd.uniform(-500, 2420), rnd.uniform(-200, 236)
            g.line([(x, y), (x + rnd.uniform(-7, 7), y + rnd.uniform(14, 40))], 2.4, rnd.choice(('#8a704a', '#6d5638', '#a68a5c')), .5)
        g.c.restore()
        timber(g, [(-500, 244), (2420, 244)], 34, c=wood)
        for _ in range(460):                                                      # mép rạ rủ, bắt sáng ngược
            x, h = rnd.uniform(-500, 2420), rnd.uniform(10, 46)
            g.line([(x, 256), (x + rnd.uniform(-6, 6), 262 + h)], rnd.uniform(1.8, 3.6), rnd.choice(('#c9ad72', '#a08550', '#e6cf98')), .85)
        for x in (840, 1560, 2260, -300):
            contact(g, x, 884, 46, 8, .45)
            post(g, x, 232, 878, 36, wood, round_=True, base='#8f836e')
            for k in (-1, 1):
                timber(g, [(x, 330), (x + k * 80, 250)], 14, c=shade(wood, -.1))
        for i, x in enumerate((930, 985, 1046, 1100)):                            # muôi, rá, bó hành khô treo xà
            g.line([(x, 262), (x, 312 + i * 7)], 3, '#a08550')
            if i == 0:
                g.line([(x, 312), (x, 372)], 6, '#8d6d49')
                g.ellipse(x, 384, 17, 14, '#a5825a', outline=False)
            elif i == 2:
                fill(g, O(x, 356, 34, 32), ['#c4a872', '#8a6f42'])
                for k in range(-2, 3):
                    g.line([(x - 30, 356 + k * 11), (x + 30, 356 + k * 11)], 2, '#6b5432', .6)
            else:
                for k in range(-2, 3):
                    g.curve([(x, 318 + i * 7), (x + k * 5, 346 + i * 7), (x + k * 8, 380 + i * 7)], 5, ('#b7a26a', '#97834f')[k % 2])
        falloff(g, 1240, 560, 1450, '#1d130e', .46, inner=.3)
        warm(g, 480, 420, 520, '#ffb866', .22)

    def floor(g):
        ground(g, 836, '#a18a64', pebbles=50, top='#b9a47c')
        fill(g, L([(870, 844), (2300, 844), (1960, 1120), (640, 1120)]), [('#fff2cf', .50), ('#fff2cf', 0)], (0, 844), (0, 1110), blur=14)       # sáng phố hắt vào
        for x in (1560, 840):
            fill(g, L([(x - 22, 880), (x + 22, 880), (x - 90, 1130), (x - 170, 1130)]), [('#2a1c14', .45), ('#2a1c14', 0)], (0, 880), (0, 1130), blur=9)
        rnd = g.rng('rơm sàn')
        for _ in range(110):
            x, y = rnd.uniform(-300, 2300), rnd.uniform(868, 1130)
            g.line([(x, y), (x + rnd.uniform(-22, 22), y + rnd.uniform(-5, 5))], 2.6, rnd.choice(('#d6bd80', '#b99e63')), .7)
        falloff(g, 1300, 850, 1500, '#1f150f', .60, inner=.22, sy=.5)
        fade_top(g, 836, 872)

    def stove(g):
        """Bếp đất dài đứng trước người nấu, hai nồi gốm, chồng bát gỗ, củi."""
        contact(g, 400, 948, 440, 16, .6)
        top = L([(20, 792), (770, 792), (792, 816), (-6, 816)])
        body = L([(-2, 814), (-10, 870), (-18, 944), (812, 944), (802, 870), (788, 814)])
        fill(g, body, [_front('#8a7052'), _front('#4c3a28')])
        tex(g, body, 'dat', 1.2, .5, 'Overlay')
        fill(g, top, [_front('#9c8262'), _front('#86694a')])
        for x in (222, 560):                                                      # cửa lò
            fill(g, S([(x - 50, 944), (x - 52, 892), (x, 862), (x + 52, 892), (x + 50, 944)]), ['#2a130a', _front('#a03e12')] if lua else ['#160d09', '#2a1c14'])
            soft(g, S([(x - 40, 866), (x, 836), (x + 40, 866)]), '#17100c', .55, 9)
        for x, r, h in ((222, 104, 92), (560, 94, 84)):                            # nồi gốm vai tròn đặt lút miệng lò
            q = S([(x - r * .74, 800 - h), (x - r, 800 - h * .62), (x - r * .9, 800 - h * .16), (x - r * .5, 806), (x + r * .5, 806), (x + r * .9, 800 - h * .16), (x + r, 800 - h * .62), (x + r * .74, 800 - h)])
            fill(g, q, [_front('#a08874'), _front('#7a624f'), _front('#382a22')], (x - r, 0), (x + r, 0))
            g.curve([(x - r * .97, 800 - h * .56), (x, 800 - h * .40), (x + r * .97, 800 - h * .56)], 3, _front('#4d3c30'), .7)
            g.ellipse(x, 800 - h, r * .76, 14, _front('#9b8f74'), outline=_front('#7d6655'), width=8, shade_k=0)
        g.limb([(262, 716), (330, 620)], 9, 9, _front('#8d6d49'), outline=False)      # muôi gác trong nồi
        for i in range(7):                                                        # bát gỗ úp chồng
            y = 798 - i * 11
            fill(g, S([(690, y), (697, y - 17), (743, y - 17), (750, y)]), [_front('#96734e'), _front('#573e28')])
        rnd = g.rng('củi')
        for i in range(8):
            x, y = 344 + rnd.uniform(0, 70), 936 - (i // 4) * 15
            g.limb([(x - 40, y + rnd.uniform(-4, 4)), (x + 48, y + rnd.uniform(-4, 4))], 15, 13, _front(rnd.choice(('#7d6246', '#6a5139', '#8f7352'))), outline=False)
        if lua:
            warm(g, 222, 930, 150, '#ff8a36', .75)
            warm(g, 560, 930, 150, '#ff8a36', .75)

    def fire(g):
        for x, k in ((204, 0), (240, 2.1), (222, 3.3), (542, 4), (578, 1.2), (560, 5.1)):
            flame(g, x, 946, 58 if k in (3.3, 5.1) else 40, phase=k, sp=8 + k * .4)

    def vapor(g):
        keep, g.tint = g.tint, None                                              # lớp trước nhân vật bị lõi làm tối; hơi nước thì phải sáng
        for x, y, w, k in ((222, 700, 104, 'nồi lớn'), (560, 712, 90, 'nồi nhỏ')):
            steam(g, x, y, 470, w, '#f6ecd6', .42, 6, .13, k, 56.)
        g.tint = keep

    def near(g):
        """Mép cột và chồng sọt mờ sát máy bên phải."""
        g.limb([(2330, -300), (2340, 1400)], 150, 150, _front('#6a5039'), outline=False)
        fill(g, L([(-700, 1230), (2500, 1300), (2500, 1420), (-700, 1420)]), [_front('#5c4632'), _front('#3b2c1f')])

    b.layer(.10, sky)
    b.layer(.40, across)
    b.layer(.78, street)
    b.layer(1., floor)
    b.layer(1., roof)
    b.layer(1.02, stove)
    if lua:
        b.layer(1.02, fire, live=True)
        b.light(390, 900, 420, '#ff8f3c', .46, flicker=.24, depth=1.)
    if hoi and lua:
        b.layer(1.02, vapor, live=True)
    b.layer(1.6, near, blur=11)
    b.light(1420, 520, 760, '#fff2d0', .34, depth=.40)
    b.light(1300, 760, 700, '#fff0cc', .18)


@asset('HC-BG-017', 'Trong nhà bà Lựu, bếp nhỏ, chiếu', era='CQ', basis='nhà dân tường đất mái tranh, bếp đất, chiếu cói, mâm thấp; dựng khái quát theo mô hình nhà gốm Chiến Quốc–Hán', look='cq_dem_vay')
def nha_ba_luu(b, den=True, mam=True, ngua=False):
    """Gian nhà một mái dốc thấp dần về trái, một cửa sổ song gỗ, đèn đĩa trong hốc tường, bếp đất góc phải.
    Người ngồi bệt trên chiếu ở chieu−120 và chieu+230, giữa là mâm ba bát, một bát úp (ngua=True: bát ấy đã lật lên). mam=False: cất mâm."""
    b.floor = 890
    b.mark('chieu', 850)
    b.mark('bep', 1530)
    earth, wood = '#b39a74', '#80603f'
    NX, NY = 922, 560                                                             # đèn trong hốc tường
    W = R(462, 398, 214, 176)                                                     # cửa sổ

    def outside(g):
        g.vgrad(200, 200, 800, 560, ['#2b3b6c', '#5b6a98', '#9a90a0'])
        stars(g, 300, 860, 260, 470, 26)
        g.poly([(200, 590), (420, 566), (520, 574), (640, 548), (760, 566), (1000, 556), (1000, 760), (200, 760)], '#3c4468', outline=False, shade_k=0)
        for x in (500, 560, 640):
            g.poly([(x, 570), (x + 26, 544), (x + 54, 570)], '#343b5c', outline=False, shade_k=0)

    def haze(g):
        smoke(g, 610, 560, 210, 26, '#d5cfd6', .50, 6, .06, 'khói xa', 70)

    def wall(g):
        rammed(g, cut(R(-500, -300, 2920, 1200), W), earth, 'vách nhà', 36)
        rnd = g.rng('rơm vách')
        for _ in range(130):                                                      # rơm trộn trong vách trát
            x, y, t = rnd.uniform(-480, 2400), rnd.uniform(160, 860), rnd.uniform(-.7, .7)
            if not (440 < x < 700 and 380 < y < 590):
                g.line([(x, y), (x + 17 * math.cos(t), y + 17 * math.sin(t))], 1.8, rnd.choice(('#d9c48f', '#84694a')), .5)
        for q in ([(462, 398), (676, 398)], [(462, 574), (676, 574)], [(462, 392), (462, 580)], [(676, 392), (676, 580)]):
            timber(g, q, 17, c=shade(wood, .12))
        for i in range(5):
            timber(g, [(498 + i * 36, 398), (498 + i * 36, 574)], 9, c=wood)
        fill(g, L([(446, 582), (692, 582), (712, 600), (430, 600)]), [shade(earth, .26), shade(earth, -.1)])
        # hốc tường đặt đèn đĩa
        niche = S([(NX - 52, NY + 34), (NX - 54, NY - 38), (NX - 30, NY - 74), (NX, NY - 84), (NX + 30, NY - 74), (NX + 54, NY - 38), (NX + 52, NY + 34)])
        fill(g, niche, ['#3f2a1c', '#a06a3a'] if den else ['#3b2f27', '#57463a'])
        g.c.drawPath(niche, g.stroke_paint(shade(earth, .28), 6, .8))
        fill(g, R(NX - 62, NY + 30, 124, 11, 3), [shade(earth, .3), shade(earth, -.2)])
        if den:
            warm(g, NX, NY, 620, '#ffa24c', .78, core=.05)
        warm(g, 1560, 740, 420, '#ff8a3a', .46)
        falloff(g, 1010, 640, 1180, '#0d0a1a', .82, inner=.14, sy=.8)

    def goods(g):
        """Đồ treo và kệ: rổ, bầu khô, bó hành, áo vá, hũ; không nhiều vì nhà nghèo."""
        timber(g, [(1180, 452), (1846, 452)], 15, c=wood)                             # kệ
        for x in (1220, 1800):
            timber(g, [(x, 458), (x, 500)], 9, c=wood)
        for x, w, h, c in ((1246, 54, 66, '#8f8374'), (1322, 42, 48, '#a1886a'), (1390, 46, 40, '#7d7468')):
            fill(g, S([(x - w * .3, 446), (x - w * .52, 446 - h * .5), (x - w * .3, 446 - h), (x + w * .3, 446 - h), (x + w * .52, 446 - h * .5), (x + w * .3, 446)]), [shade(c, .2), shade(c, -.35)], (x - w / 2, 0), (x + w / 2, 0))
            g.ellipse(x, 446 - h, w * .3, 5, shade(c, -.55), outline=False, shade_k=0)
        for i in range(3):                                                        # bát chồng
            fill(g, S([(1560, 430 - i * 11), (1568, 444 - i * 11), (1604, 444 - i * 11), (1612, 430 - i * 11)]), ['#b8a283', '#7a6650'])
        g.c.drawPath(O(1090, 520, 46, 46), g.paint('#a98a55'))                          # rổ nan treo vách
        for k in range(1, 5):
            g.c.drawPath(O(1090, 520, 46 - k * 9, 46 - k * 9), g.stroke_paint('#6d5532', 2.4, .8))
        for k in range(8):
            a = k * math.pi / 8
            g.line([(1090 - 45 * math.cos(a), 520 - 45 * math.sin(a)), (1090 + 45 * math.cos(a), 520 + 45 * math.sin(a))], 2, '#7d6340', .6)
        timber(g, [(196, 398), (404, 392)], 7, c='#a98a55')                          # sào tre, áo vá
        with g.at(300, 470):
            fill(g, S([(-46, -56), (-14, -66), (14, -66), (46, -56), (78, 20), (54, 30), (44, 4), (50, 130), (-50, 130), (-44, 4), (-54, 30), (-78, 20)]), ['#7a86a0', '#525b74'])
            g.rect(4, 60, 34, 32, '#8f8a86', outline=False)
            for y in (60, 92):
                g.line([(4, y), (38, y)], 1.6, '#e0d6c0', .7)
        for i, x in enumerate((1690, 1724, 1758)):                                  # bó hành, bắp khô dưới kệ
            g.curve([(x, 458), (x + 2, 500), (x - 3, 548 - i * 8)], 9, ('#a99a62', '#c39a58', '#98a066')[i])
            g.ellipse(x - 2, 550 - i * 8, 10, 14, '#d6c08a', outline=False)

    def roof(g):
        """Mái một dốc: bên phải cao, bên trái thấp gần chạm cửa sổ."""
        y0, y1 = 322, 86                                                          # mép dưới mái ở x=-500 và x=2420
        fill(g, L([(-500, -320), (2420, -320), (2420, y1), (-500, y0)]), ['#5e4d39', '#8a734f'])
        rnd = g.rng('tranh lót')
        for i in range(210):
            x = -500 + i * 14
            yy = lerp(y0, y1, (x + 500) / 2920)
            g.line([(x + 240, -320), (x + rnd.uniform(-10, 10), yy + rnd.uniform(-8, 16))], rnd.uniform(3, 7), shade('#a48a5c', rnd.uniform(-.4, .16)), .55)
        for i in range(10):                                                       # rui
            x = -440 + i * 310
            timber(g, [(x + 330, -320), (x, lerp(y0, y1, (x + 500) / 2920) + 10)], 19, c='#7d6244')
        timber(g, [(-500, y0 + 4), (2420, y1 + 4)], 34, c=shade(wood, .06))
        timber(g, [(-500, 60), (2420, -190)], 28, c=wood)
        falloff(g, 1010, 420, 1300, '#0b0916', .74, inner=.10, sy=.6)

    def lamp(g):
        fill(g, S([(NX - 24, NY + 14), (NX - 17, NY + 29), (NX + 17, NY + 29), (NX + 24, NY + 14)]), ['#a98a62', '#5f4a34'])
        flame(g, NX + 9, NY + 14, 34, phase=1.1)

    def floor(g):
        ground(g, 826, '#9c8463', pebbles=24, top='#8f7857')
        # chiếu cói đan, nhìn chếch
        mat = [(560, 862), (1236, 862), (1330, 936), (480, 936)]
        soft(g, L([(x, y + 7) for x, y in mat]), '#120c08', .5, 8)
        fill(g, L(mat), ['#cdb377', '#b2965a'])
        with g.clip(L(mat)):
            for i in range(58):
                u = i / 57
                g.line([(lerp(560, 1236, u), 862), (lerp(480, 1330, u), 936)], 2, '#8a713f', .5)
            for i in range(10):
                y = 866 + i * 7.4
                g.line([(470, y), (1340, y)], 2, '#e2cd94' if i % 2 else '#8a713f', .5)
        for u in (0, 1):
            g.line([(lerp(560, 480, u), 862 + 74 * u), (lerp(1236, 1330, u), 862 + 74 * u)], 6, '#7d4a38', .8)
        for q in ([mat[0], mat[3]], [mat[1], mat[2]]):
            g.line(q, 6, '#7d4a38', .8)
        if den:
            falloff(g, 1010, 890, 1100, '#0d0a1a', .80, inner=.18, sy=.42)
            pool(g, 920, 896, 430, 62, '#ffac58', .55)
        pool(g, 1500, 900, 330, 46, '#ff8a3a', .50)

    def tray(g):
        """Mâm gỗ thấp chân quỳ: hai bát cháo loãng, đĩa rau, và một bát úp ở giữa phía trong."""
        x, y = 912, 893
        contact(g, x, y, 92, 8, .55)
        for k in (-66, 58):
            fill(g, S([(x + k, y - 28), (x + k + 12, y - 28), (x + k + 14, y - 2), (x + k - 4, y - 2)]), ['#6f4a34', '#452e21'])
        fill(g, S([(x - 88, y - 36), (x + 88, y - 36), (x + 82, y - 25), (x - 82, y - 25)]), ['#9a6a48', '#5e3f2b'])
        g.ellipse(x, y - 36, 90, 11, '#b98660', outline='#5e3f2b', width=2.4)
        g.ellipse(x, y - 36, 78, 7.6, '#a87650', outline=False, shade_k=0)

        def bowl(cx, cy, up):
            c = '#d9c3a0'
            if up:
                q = S([(cx - 25, cy - 23), (cx - 19, cy - 6), (cx - 9, cy), (cx + 9, cy), (cx + 19, cy - 6), (cx + 25, cy - 23)])
                fill(g, q, [c, shade(c, -.42)], (cx - 25, 0), (cx + 25, 0))
                g.c.drawPath(q, g.stroke_paint('#4d3826', 2.2))
                g.ellipse(cx, cy - 23, 25, 5.4, '#efe0c0', outline='#4d3826', width=2.2, shade_k=0)
                g.ellipse(cx, cy - 22, 19, 3.2, '#c9b48c', outline=False, shade_k=0)
            else:                                                                  # úp: miệng dưới, trôn bát lên trên
                q = S([(cx - 26, cy), (cx - 23, cy - 13), (cx - 12, cy - 23), (cx + 12, cy - 23), (cx + 23, cy - 13), (cx + 26, cy)])
                fill(g, q, [shade(c, .12), shade(c, -.40)], (cx - 25, cy - 24), (cx + 25, cy))
                g.c.drawPath(q, g.stroke_paint('#4d3826', 2.4))
                g.rect(cx - 11, cy - 29, 22, 7, shade(c, -.10), outline='#4d3826', width=2.2, r=2)
                g.curve([(cx - 17, cy - 10), (cx - 12, cy - 17), (cx - 4, cy - 20)], 2.6, '#fff3d8', .8)
        bowl(x + 2, y - 39, ngua)
        bowl(x - 50, y - 33, True)
        bowl(x + 54, y - 33, True)
        g.line([(x - 26, y - 30), (x + 24, y - 32)], 3, '#8a6a42')                       # đũa
        g.line([(x - 24, y - 27), (x + 26, y - 28)], 3, '#a07c50')

    def stove(g):
        """Bếp đất đắp góc phải, nồi gốm, củi, chum nước."""
        x, y = 1540, 892
        contact(g, x, y, 190, 14, .55)
        body = S([(x - 170, y), (x - 176, y - 84), (x - 150, y - 120), (x - 40, y - 128), (x + 120, y - 126), (x + 170, y - 104), (x + 182, y)])
        rammed(g, body, '#a07e5c', 'bếp đất', 26)
        g.c.drawPath(body, g.stroke_paint('#3b2a1e', 2.4, .6))
        g.line([(x - 150, y - 121), (x + 130, y - 126)], 5, '#d3ae7e', .6)
        fill(g, S([(x - 96, y - 4), (x - 98, y - 52), (x - 60, y - 78), (x - 22, y - 52), (x - 20, y - 4)]), ['#1d1210', '#6a2c14'])
        for i, (dx, c) in enumerate(((-86, '#7a5a3c'), (-66, '#6b4d33'), (-48, '#82623f'))):
            g.limb([(x + dx, y - 14), (x + dx - 64 + i * 6, y + 12 - i * 3)], 13, 11, c, outline=False)
        pot = S([(x - 98, y - 122), (x - 112, y - 160), (x - 90, y - 194), (x - 28, y - 194), (x - 8, y - 160), (x - 20, y - 122)])
        fill(g, pot, ['#7d6a5a', '#372c27'], (x - 112, 0), (x - 8, 0))
        fill(g, S([(x - 98, y - 194), (x - 84, y - 208), (x - 36, y - 208), (x - 20, y - 194)]), ['#93795a', '#5a4634'])
        g.rect(x - 68, y - 218, 16, 11, '#6d543c', outline=False, r=3)
        fill(g, S([(x + 46, y - 126), (x + 30, y - 152), (x + 44, y - 172), (x + 92, y - 172), (x + 106, y - 152), (x + 90, y - 126)]), ['#97836c', '#4b4037'], (x + 30, 0), (x + 106, 0))
        contact(g, 1830, 898, 84, 11, .5)                                          # chum nước, gáo
        fill(g, S([(1786, 896), (1750, 840), (1754, 780), (1790, 744), (1872, 744), (1908, 780), (1912, 840), (1874, 896)]), ['#8d8276', '#3f3833'], (1750, 0), (1912, 0))
        g.ellipse(1831, 744, 44, 9, '#2c3742', outline='#9a8f82', width=5, shade_k=0)
        falloff(g, 1180, 830, 1100, '#0d0a1a', .55, inner=.3, sy=.8)
        warm(g, x - 60, y - 40, 230, '#ff8a3a', .75)

    def ember(g):
        x, y = 1540, 892
        for dx, h, p in ((-74, 30, .2), (-56, 40, 1.7), (-40, 28, 3.1)):
            flame(g, x + dx, y - 10, h, phase=p)
        steam(g, x - 58, y - 214, 170, 44, '#f3e6d2', .22, 5, .16, 'hơi nồi', 16.)

    def near(g):
        """Cột nhà và mép vại sát máy."""
        timber(g, [(-140, 1400), (-120, -300)], 120, c='#8f7152')
        fill(g, S([(1960, 1400), (1930, 1190), (1990, 1070), (2230, 1050), (2420, 1130), (2460, 1400)]), ['#9d8f80', '#5f554c'])

    b.layer(.3, outside)
    b.layer(.35, haze, live=True)
    b.layer(.82, wall)
    if den:
        b.layer(.82, lamp, live=True)
        b.light(NX, NY + 4, 110, '#ffd08a', .42, flicker=.22, depth=.82)
        b.light(NX, 720, 640, '#ffa550', .30, flicker=.14)
    b.layer(.88, goods)
    b.layer(.90, roof)
    b.layer(1., floor)
    b.layer(1., stove)
    b.layer(1., ember, live=True)
    if mam:
        b.layer(1., tray)
    b.light(1480, 850, 330, '#ff8a3a', .62, flicker=.30)
    b.light(570, 560, 420, '#8fa8ff', .20, depth=.82)
    b.layer(1.5, near, blur=9)


@asset('HC-BG-018', 'Cổng thành sáng sau vòng vây, đường dài', era='CQ', basis='tường thành đất nện, cổng khung gỗ trần phẳng (chưa có vòm gạch) thời Chiến Quốc; Hàm Đan 257 TCN dựng khái quát', look='cq_ngay_gio')
def cong_thanh(b, mo=True, xuan=False, tan_tich=True):
    """Đứng ngoài thành: tường thành chạy chéo từ sát máy bên trái về chân trời bên phải, cổng gỗ mở ở quãng giữa trái, đường đất dài uốn ra xa trong nắng sớm.
    'cong' là trước cửa thành, 'duong' là trên đường nhìn ra xa; khoảng giữa rộng cho đám đông. mo: cánh cổng mở; xuan: cỏ non, liễu nảy lộc; tan_tich: rào gỗ, bánh xe bỏ lại."""
    b.floor = 892
    b.mark('cong', 640, 868)
    b.mark('duong', 1440)
    P = Persp(1560, 540, 900)
    earth, wood = '#b79c72', '#76573c'
    W = -1500                                                                     # mặt ngoài tường thành

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#8fb0c4', '#c3d3d0', '#f6e3b8', '#f8dda6'], [0, .46, .84, 1.])
        g.glow(1560, 510, 900, '#ffedbe', 1.)
        g.ellipse(1560, 486, 40, 40, '#fffaea', outline=False, shade_k=0)
        smoke_tex(g, R(-500, -300, 2920, 820), '#fff6e0', .5, 3.2, sx=3.6)

    def hills(g):
        g.poly([(-500, 556), (500, 540), (900, 506), (1240, 530), (1520, 516), (1880, 488), (2160, 520), (2420, 500), (2420, 640), (-500, 640)], '#b3bdb4', outline=False, shade_k=0)
        g.poly([(-500, 576), (900, 560), (1300, 548), (1900, 556), (2420, 540), (2420, 660), (-500, 660)], '#a8ad95', outline=False, shade_k=0)
        fill(g, L([(1548, 572), (1572, 572), (1640, 640), (1512, 640)]), ['#f3e2b6', '#dcc592'])
        for i in range(16):                                                       # hàng liễu xa
            x = 900 + i * 96 + (i * 29 % 40)
            if abs(x - 1560) > 70:
                soft(g, O(x, 556, 20 + (i * 7 % 12), 22 + (i * 5 % 10)), '#8f9a7c' if xuan else '#9c957f', .8, 3)
        mist(g, 590, 60, '#fff2d2', .85)

    def fields(g):
        """Đồng bỏ hoang, đường dài uốn, dấu trại cũ."""
        fill(g, L([(-500, 612), (2420, 600), (2420, 900), (-500, 900)]), ['#c2bb8c', '#a99b6c'] if xuan else ['#cfc095', '#ae9a6e'])
        tex(g, R(-500, 600, 2920, 300), 'dat', 1.5, .28, 'Overlay', sx=4)
        fill(g, S([(1500, 612), (1640, 612), (1700, 660), (1620, 706), (1560, 760), (1700, 900), (1150, 900), (1360, 760), (1500, 700), (1560, 660)]), ['#efdcae', '#cdb684'])
        rnd = g.rng('luống')
        for j in range(8):
            y = 640 + j * j * 3.2
            g.line([(1760 + j * 8, y), (2420, y - 5)], 1.6 + j * .3, '#8f8056', .5)
            g.line([(700, y), (1330 - j * 14, y - 2)], 1.6 + j * .3, '#8f8056', .4)
        for x, y, h in ((1790, 690, 210), (2090, 720, 300)):
            bare_tree(g, x, y, h, key=f'liễu{x}', c='#7d6c54', w=h * .055, spread=24, levels=6)
            if xuan:
                for _ in range(90):
                    a, d = rnd.uniform(0, math.tau), rnd.random() ** .5
                    g.ellipse(x + h * .42 * d * math.cos(a), y - h * .72 + h * .30 * d * math.sin(a), 3.4, 2.4, rnd.choice(('#a9c06a', '#c9d48a')), outline=False, shade_k=0, alpha=.85)
        if tan_tich:                                                              # nền lều cũ, cọc rào gãy
            for x, y in ((1900, 742), (2230, 700), (2330, 770)):
                g.ellipse(x, y, 60, 9, '#8d7c56', outline=False, shade_k=0, alpha=.6)
                for k in range(4):
                    timber(g, [(x - 40 + k * 26, y + 4), (x - 46 + k * 26 + rnd.uniform(-12, 12), y - rnd.uniform(20, 52))], 6, c='#7a6548', grain=0)
        falloff(g, 1560, 640, 1500, '#4a3a2c', .30, inner=.3)

    def ground_(g):
        """Mặt đất trước thành: đường từ cổng nhập vào đường lớn."""
        ground(g, 742, '#b49d72', pebbles=110, top='#c9b588')
        fill(g, L([(1500, 742), (1610, 742), (1660, 900), (1500, 1400), (240, 1400), (820, 1000), (420, 930), (300, 838), (720, 762), (1180, 800)]), [('#ecd8a8', .75), ('#c9ae78', .65)], (0, 742), (0, 1200), blur=9)
        for d in (-1, 0, 1, 2):                                                   # vệt bánh xe dài
            g.curve([(1560 + d * 9, 744), (1500 + d * 34, 850), (1260 + d * 90, 1010), (800 + d * 170, 1390)], 6 + abs(d), '#8a7148', .30, blur=2)
        rnd = g.rng('dấu chân')
        for _ in range(130):
            u = rnd.random()
            x, y = lerp(500, 1480, u) + rnd.gauss(0, 60), 880 + rnd.uniform(-20, 120)
            g.ellipse(x, y, rnd.uniform(5, 11), rnd.uniform(2, 3.4), '#7d6540', outline=False, shade_k=0, alpha=.22)
        for j in range(4):
            grass(g, 1700, 2420, 780 + j * 60, 18 + j * 7, '#a3a862' if xuan else '#b5a266', f'cỏ đường{j}', 60, 2.4)
        fill(g, L([(-500, 1390), (-500, 860), (300, 838), (700, 762), (900, 742), (760, 860), (300, 1080), (0, 1390)]), [('#3a2c26', .30), ('#3a2c26', .10)], blur=14)      # bóng tường
        pool(g, 1500, 850, 760, 90, '#ffedbe', .42)
        falloff(g, 1360, 860, 1700, '#35271f', .44, inner=.25, sy=.5)
        fade_top(g, 742, 800)

    def inside(g):
        """Phố trong thành nhìn qua lòng cổng."""
        g.vgrad(200, 300, 620, 620, ['#fff3d2', '#f2dcaa', '#d9c08a'], [0, .5, 1.])
        for x, w, y, c in ((250, 190, 560, '#b7a071'), (420, 170, 578, '#a8925f')):
            rammed(g, R(x + 14, y, w - 28, 120), '#cdb688', f'trong{x}', 18)
            g.rect(x + w * .42, y + 34, 30, 90, '#8d7853', outline=False, shade_k=0)
            thatch(g, [(x + 34, y - 66), (x + w - 34, y - 66), (x + w, y + 6), (x, y + 6)], c, f'trong mái{x}', 4, 26)
        g.poly([(200, 668), (800, 668), (800, 900), (200, 900)], '#dcc48e', outline=False, shade_k=0)
        tex(g, R(200, 668, 600, 232), 'dat', 1.2, .35, 'Overlay')
        mist(g, 650, 34, '#fff2d0', .45, 'mù phố', x0=200, x1=800)
        for x, h in ((352, 74), (384, 78), (420, 58)):                             # vài bóng người đi vào thành
            soft(g, O(x + 2, 706, 20, 4), '#5a4630', .4, 3)
            g.poly([(x - 6, 706 - h * .74), (x + 6, 706 - h * .74), (x + 11, 706), (x - 10, 706)], '#7d6748', outline=False, shade_k=0)
            g.ellipse(x, 706 - h * .87, 8, 9, '#7d6748', outline=False, shade_k=0)

    def wall(g):
        """Tường thành theo phối cảnh: gần thì vượt mép khung, xa thì chìm vào chân trời."""
        H, s0, s1 = 1250, .035, 1.75
        ga, gb, GH = .55, .86, 620                                                # cổng nằm giữa hai độ sâu này
        TH = 380                                                                  # bề dày tường
        fill(g, L([P(W, 0, s0), P(W, 0, s1), P(W + 420, 0, s1), P(W + 260, 0, s0)]), [('#3a2c26', .55), ('#3a2c26', 0)], P(W, 0, 1.), P(W + 380, 0, 1.12), blur=6)
        face = L(P.quad(W, W, 0, H, s0, s1))
        gate = L(P.quad(W, W, 0, GH, ga, gb))
        g.c.save()
        g.c.clipPath(gate, skia.ClipOp.kIntersect, True)
        inside(g)
        x0, y0 = P(W, 0, ga)
        x1, yt = P(W - TH, GH, ga)
        rammed(g, R(x1, yt, x0 - x1, y0 - yt), shade(earth, -.18), 'má cổng', 18)
        q = [(x1 + 10, y0), (x1 + 10, yt + 14), (x0 - 26, yt + 14), (x0 - 26, y0)]
        if mo:                                                                    # cánh cổng mở vào trong, gập sát má tường
            leaf_(g, q, 6)
        fill(g, R(x1, yt, x0 - x1, y0 - yt), [('#2a1c14', .55), ('#2a1c14', .12)], (x0, 0), (x1, 0))
        g.c.drawPath(L([P(W, GH, ga), P(W, GH, gb), P(W - TH, GH, gb), P(W - TH, GH, ga)]), g.paint('#38281c'))
        for s in P.depth(ga, gb, 5):                                              # xà trần lòng cổng
            timber(g, [P(W, GH, s), P(W - TH, GH, s)], 15 * s + 4, c=shade(wood, -.15))
        if not mo:
            m = (ga * gb) ** .5
            leaf_(g, P.quad(W, W, 0, GH, ga, m), 6)
            leaf_(g, P.quad(W, W, 0, GH, m, gb), 6)
        g.c.restore()
        solid = cut(face, gate)
        rammed(g, solid, earth, 'mặt thành', 34)
        g.c.save()
        g.c.clipPath(solid, skia.ClipOp.kIntersect, True)
        fill(g, face, [('#4a372a', .56), ('#4a372a', .20), ('#ffe9b8', .10), ('#ffe9b8', .55)], (0, 0), (1500, 0))
        for k in range(1, 31):                                                    # lớp nện chạy về điểm tụ
            g.line([P(W, H * k / 31, s0), P(W, H * k / 31, s1)], 2.4, '#7d6542', .30)
        for s in P.depth(.2, 1.7, 13):                                            # hàng lỗ giàn giáo
            for y in (300, 700, 1040):
                if y == 300 and ga * .9 < s < gb * 1.1:
                    continue
                g.ellipse(*P(W, y, s), 7 * s + 1, 8 * s + 1, '#4d3a28', outline=False, shade_k=0, alpha=.7)
        rnd = g.rng('sẹo')
        for _ in range(20):                                                       # vết lở sau vòng vây
            s, y = rnd.uniform(.25, 1.5), rnd.uniform(660, 1200) if rnd.random() < .7 else rnd.uniform(40, 200)
            x, yy = P(W, y, s)
            z = rnd.uniform(20, 60) * s
            fill(g, S([(x - z, yy), (x - z * .3, yy - z * .8), (x + z * .7, yy - z * .5), (x + z, yy + z * .3), (x + z * .1, yy + z * .7)]), [shade(earth, -.34), shade(earth, .08)], a=.6)
        g.c.restore()
        for s in P.depth(.05, .9, 40):                                              # răng tường
            g.poly(P.quad(W, W, H - 3, H + 96, s, 1 / (1 / s - .25)), shade(earth, .10 - .2 * clamp((s - .4) / .6)), outline=False, shade_k=0)
        for s, w in ((ga, 26), (gb, 42)):                                          # khung cổng gỗ
            a, c = P(W, 0, s), P(W, GH + 14, s)
            contact(g, a[0], a[1] + 4, w * 1.3, 6, .5)
            timber(g, [(a[0], a[1] + 4), c], w, c=wood)
        timber(g, [P(W, GH + 20, ga * .93), P(W, GH + 20, gb * 1.06)], 34, 54, c=shade(wood, .06))
        timber(g, [P(W, GH + 86, ga * .93), P(W, GH + 86, gb * 1.06)], 20, 32, c=shade(wood, -.05))
        for s in P.depth(ga, gb, 7):                                              # đầu xà tròn giữa hai thanh ngang
            x, y = P(W, GH + 54, s)
            g.ellipse(x, y, 17 * s, 17 * s, '#9c7650', outline=False)
            g.ellipse(x, y, 8 * s, 8 * s, '#5f452f', outline=False, shade_k=0)
        x, y = P(W, H, .262)                                                       # chòi canh nhỏ trên tường phía xa
        for k in (-40, 0, 40):
            timber(g, [(x + k, y + 6 + k * .55), (x + k * .92, y - 92)], 8, c='#8d7354', grain=0)
        g.poly([(x - 48, y - 46), (x + 46, y - 34), (x + 46, y - 6), (x - 48, y - 20)], '#917859', outline=False, shade_k=0)
        tiles(g, [(x - 26, y - 142), (x + 26, y - 142), (x + 68, y - 86), (x - 68, y - 86)], 13, 3, '#97917f', 'chòi xa')
        timber(g, [(x - 34, y - 145), (x + 34, y - 145)], 9, c='#8a8473')

    def leaf_(g, q, n):
        fill(g, L(q), [shade(wood, .22), shade(wood, -.12)])
        for i in range(n + 1):
            u = i / n
            g.line([(lerp(q[0][0], q[3][0], u), lerp(q[0][1], q[3][1], u)), (lerp(q[1][0], q[2][0], u), lerp(q[1][1], q[2][1], u))], 3, shade(wood, -.5), .8)
        for v in (.12, .37, .63, .88):
            a = lerp(q[0][0], q[1][0], v), lerp(q[0][1], q[1][1], v)
            c = lerp(q[3][0], q[2][0], v), lerp(q[3][1], q[2][1], v)
            timber(g, [a, c], 13, 15, c=shade(wood, -.05))
            for i in range(1, n):
                g.ellipse(lerp(a[0], c[0], i / n), lerp(a[1], c[1], i / n), 4, 4, '#c4a668', outline=False)

    def relics(g):
        """Bánh xe và cọc rào bỏ lại bên đường."""
        x, y = 1830, 852
        contact(g, x, y + 4, 90, 9, .4)
        g.c.drawPath(O(x, y - 58, 60, 62), g.stroke_paint('#6d543b', 13))
        for a in range(0, 180, 30):
            r = math.radians(a + 8)
            g.line([(x - 54 * math.cos(r), y - 58 - 56 * math.sin(r)), (x + 54 * math.cos(r), y - 58 + 56 * math.sin(r))], 6, '#80664a')
        g.ellipse(x, y - 58, 13, 13, '#8f7352', outline=False)
        for k, (dx, h) in enumerate(((120, 120), (168, 84), (214, 132))):
            timber(g, [(x + dx, y + 6), (x + dx + 30 - k * 24, y - h)], 15, 11, c='#7d6246')
        rope(g, (x + 132, y - 60), (x + 218, y - 70), 5, '#b39d72', 20)

    def dust(g):
        rnd = g.rng('bụi nắng')
        for i in range(22):
            x = (rnd.uniform(900, 2100) + g.t * rnd.uniform(6, 16)) % 2400
            y = rnd.uniform(520, 860) + 9 * math.sin(g.t * .6 + i)
            g.ellipse(x, y, 2.4, 2.4, '#fff4d0', outline=False, shade_k=0, alpha=.35 + .3 * math.sin(g.t * .9 + i * 2))

    def fog(g):
        drift(g, 680, 60, '#fff3d4', .42, 6, 8., 'sương đồng', 440)

    def near(g):
        for i in range(70):
            q = g.rng(f'cỏ gần{i}')
            x = q.choice((q.uniform(-500, 500), q.uniform(1700, 2420)))
            g.curve([(x, 1400), (x + q.uniform(-20, 20), 1230), (x + q.uniform(-80, 80), q.uniform(1040, 1160))], 11, _front('#b9b070' if xuan else '#c2ad72'), .85)

    b.layer(.06, sky)
    b.layer(.22, hills)
    b.layer(.72, fields)
    b.layer(.74, fog, live=True)
    b.layer(1., ground_)
    b.layer(1., wall)
    if tan_tich:
        b.layer(1., relics)
    b.layer(1., dust, live=True)
    b.layer(1.7, near, blur=11)
    b.light(1560, 500, 700, '#ffe3a4', .58, depth=.10)
    b.light(1400, 800, 800, '#ffedc4', .22)
