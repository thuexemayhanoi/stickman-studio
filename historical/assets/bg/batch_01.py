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
def lan_dem(b, den=True, giuong=True, troi='dem'):
    """Nhìn ngang lán: dãy giường sau quay chân ra lối đi, dãy trước chìm trong tối ở tiền cảnh.
    den=False bỏ đèn treo (khi đã có PRP-001); giuong=False bỏ chiếc giường ngang ở mặt diễn (khi dùng PRP-012);
    troi: 'dem' | 'ngay' | 'tuyet' là màu ngoài cửa sổ."""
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
        for x in range(-400, 2400, 240):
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
            g.line([(0, 0), (0, 86)], 2.4, '#8f8a78')
            _oil_lamp(g, 0, 136, 1.15)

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
    b.layer(.82, side)
    b.layer(.84, roof)
    b.layer(.86, frames)
    if den:
        b.layer(.87, lamp, live=True)
        b.light(1076, 420, 520, '#ffb25e', .62, flicker=.22, depth=.87)
        b.light(1076, 700, 760, '#ff9f45', .20, flicker=.18)
    b.light(1650, 760, 260, '#8fb0e8', .20)
    b.layer(1., floor)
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
        if ghe:                                                                  # khúc gỗ kê ngồi
            contact(g, LX - 4, 890, 58, 8, .6)
            fill(g, S([(LX - 50, 886), (LX - 47, 804), (LX + 40, 804), (LX + 44, 886), (LX, 894)]), ['#9a7852', '#5d442e'], (LX - 50, 0), (LX + 44, 0))
            tex(g, R(LX - 50, 804, 94, 88), 'go', 1., .4, 'Overlay')
            g.ellipse(LX - 4, 804, 44, 9, '#c4a274', outline=False)
            for r in (30, 18, 8):
                g.c.drawPath(O(LX - 4, 804, r, r * .2), g.stroke_paint('#8a6a45', 1.8, .7))
        if den:
            falloff(g, LX, 880, 1050, '#0b0813', .82, inner=.10, sy=.5)
            pool(g, LX, 900, 620, 100, '#ffb25a', .60)
        else:
            falloff(g, LX, 880, 1300, '#0b0813', .6, sy=.5)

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
    """Ngã phố: con phố lùi sâu bên trái tới cổng phường đóng kín; bên phải là lưng kho, cửa sau hé sáng dưới mái che và bó đuốc.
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
        g.limb([(TX + 2, 640), (TX - 2, TY + 6)], 9, 12, '#6b5038', outline=False)     # đuốc trong vòng sắt
        g.c.drawPath(O(TX, 622, 14, 6), g.stroke_paint('#4b443e', 5))
        contact(g, 1500, 894, 60, 9, .5)                                           # chum và chồng rổ cạnh cửa
        fill(g, S([(1470, 892), (1444, 850), (1448, 806), (1470, 780), (1526, 780), (1548, 806), (1552, 850), (1528, 892)]), ['#9b8f80', '#554b42'], (1444, 0), (1552, 0))
        g.ellipse(1498, 780, 30, 7, '#3a322c', outline=False, shade_k=0)
        for i in range(4):
            fill(g, S([(1584, 892 - i * 13), (1580, 878 - i * 13), (1668, 878 - i * 13), (1664, 892 - i * 13)]), [shade('#b99a62', .1 - .05 * (i % 2)), '#7a6038'])
        fill(g, R(900, 800, 1540, 94), [('#1a1420', 0), ('#1a1420', .34)])
        if den:
            warm(g, TX, 620, 430, '#ff9a48', .72)
            falloff(g, 1330, 690, 1150, '#0a0c20', .76, inner=.16)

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
