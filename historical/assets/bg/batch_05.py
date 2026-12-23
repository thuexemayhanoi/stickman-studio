"""HC-BG-055 đến HC-BG-076: Maragha, đường muối Sahara, Đôn Hoàng, Novgorod, nhà Thánh Giles; làng và tỉnh Bắc Kỳ 1916, dãy Carnia 1917, Bỉ sau chiến tranh, Berlin 1917, Tutuila 1918.
Quy ước như lô 04: ánh sáng theo look, chỗ diễn thoáng ở x 500–1500, chữ trên biển chỉ là khối trơn hoặc vạch."""
from ...core.registry import asset
from .kit_a_nha import *


# ================================================================ HC-BG-055
@asset('HC-BG-055', 'Thư viện đài thiên văn Maragha chưa có mái', era='MED', basis='đài thiên văn Maragha khởi dựng 1259 trên đồi phía tây thành, có thư viện lớn: nền tháp tròn, tường gạch, gạch men lam ngọc; thư viện thật là nhà riêng ở góc tây bắc, phòng tròn và khung vòm dở là dựng theo suy đoán; sách xếp nằm chồng trong hốc theo tranh thư viện thế kỷ XIII', look='cq_dem_vay')
def thu_vien_maragha(b, troi='dem', mai=0., den=True, sach=.75):
    """Trong lòng căn phòng tròn đang xây, tường cong quây lấy người xem, hốc sách quanh tường, sườn vòm hở ra trời sao. Mark: 'ban' cạnh bàn thấp bên trái, 'giua' giữa phòng, 'cau' cạnh khối cầu vòng.
    troi: 'dem' | 'rang' | 'ngay'; mai 0..1: phần vòm đã lợp; sach 0..1: hốc đã đầy tới đâu."""
    b.floor = 896
    b.mark('ban', 520)
    b.mark('giua', 970)
    b.mark('cau', 1430)
    dem = troi == 'dem'
    F, D, HT, HF = 934., .75, -.506, .397

    def V(th, h, r=1.):
        """Điểm trên tường trụ: th góc (rad, 0 là chính giữa), h độ cao (âm là trên)."""
        z = D + r * math.cos(th)
        return 960 + F * r * math.sin(th) / z, 600 + F * h / z

    def dome(th, phi):
        z = D + math.cos(phi) * math.cos(th)
        return 960 + F * math.cos(phi) * math.sin(th) / z, 600 + F * (HT - .92 * math.sin(phi)) / z

    def sky(g):
        g.vgrad(-500, -300, 2920, 900, ['#0a1330', '#17295a', '#36558f'] if dem else ['#6d8fc0', '#e2b49a', '#ffd58c'] if troi == 'rang' else ['#4f94c8', '#a5d0e2', '#e6f0e6'])
        if dem:
            stars(g, -500, 2420, -280, 420, 420, a=1.)
            may_dai(g, -500, -240, 2920, 520, '#9fb4e6', .34, 1.6, 3.4)
            rnd = g.rng('sao lớn')
            for i in range(14):
                x, y = rnd.uniform(250, 1700), rnd.uniform(-20, 300)
                g.glow(x, y, 26, '#dfe9ff', .8)
                E(g, x, y, 3, 3, '#ffffff')
        else:
            may_dun(g, 700, 60, 240, 40, key='maragha')

    A = np.linspace(-1.42, 1.42, 45)

    def wall(g):
        """Tường gạch cong, chín hốc vòm nhọn đựng sách, đai gạch men."""
        top, bot = [V(t, HT) for t in A], [V(t, HF) for t in A]
        fill(g, L(top + bot[::-1]), ['#8f5f42', '#b98560', '#c4906a', '#b98560', '#8f5f42'], (0, 0), (1920, 0))
        rnd = g.rng('gạch tròn')
        for j in range(40):                                                      # hàng gạch cong
            h = lerp(HT, HF, j / 40)
            g.line([V(t, h) for t in A], 2.2, '#6d4632', .34)
            for i in range(44):
                t = lerp(-1.4, 1.4, (i + .5 * (j % 2)) / 44)
                g.line([V(t, h), V(t, h + (HF - HT) / 40)], 1.8, '#6d4632', .26)
        for h0, h1, c in ((HT, HT + .07, '#c99a72'), (HT + .075, HT + .135, '#2f8f96'), (.10, .125, '#2f8f96')):
            fill(g, L([V(t, h0) for t in A] + [V(t, h1) for t in A[::-1]]), [shade(c, .15), shade(c, -.15)])
        for i in range(70):                                                      # hoa sao trên đai men
            t = lerp(-1.4, 1.4, i / 69)
            x, y = V(t, HT + .105)
            s = 9 * 1.75 / (D + math.cos(t))
            Q(g, [(x, y - s), (x + s * .7, y), (x, y + s), (x - s * .7, y)], '#e6d29a' if i % 2 else '#134f63')
        for k in range(-4, 5):                                                   # hốc sách
            tc = k * .29
            w = .105
            def edge(u):
                return tc + w * u
            arch = [V(edge(-1), .06)] + [V(edge(u), HT + .20 + .13 * abs(u) ** 1.7) for u in np.linspace(-1, 1, 13)] + [V(edge(1), .06)]
            fill(g, L(arch), ['#3a261e', '#54382a'])
            with g.clip(L(arch)):
                for r in range(4):
                    h1 = .06 - r * .10
                    fill(g, L([V(edge(-1), h1), V(edge(1), h1), V(edge(1), h1 - .014), V(edge(-1), h1 - .014)]), ['#a5764c', '#7a5236'])
                    for q in range(3):                                           # mỗi ngăn ba chồng sách nằm
                        t, dt = -.96 + q * .65 + rnd.uniform(0, .05), rnd.uniform(.50, .58)
                        n, h = rnd.choice((2, 3, 3, 4)), h1 - .014
                        co = rnd.random() < sach
                        for _ in range(n):
                            hh, d, e = rnd.uniform(.014, .021), rnd.uniform(-.03, .03), rnd.uniform(0, .07)
                            c = rnd.choice(('#8f4a34', '#a5703f', '#5f6f64', '#b98a54', '#7a3a30', '#c4a068', '#4c6a7c'))
                            mep = rnd.random() < .45                             # quay mép giấy ra ngoài
                            if not co or h - hh < h1 - .084:
                                continue
                            a, z = edge(clamp(t + d + e, -.98, .98)), edge(clamp(t + d + dt - e, -.98, .98))
                            fill(g, L([V(a, h), V(z, h), V(z, h - hh), V(a, h - hh)]), [shade(c, .24), shade(c, -.25)])
                            if mep:
                                g.line([V(a, h - hh * .5), V(z, h - hh * .5)], F * hh * .55 / (D + math.cos(a)), '#e6d6b0', .9, cap='butt')
                            g.line([V(a, h), V(z, h)], 1.4, '#2a1a14', .6)
                            h -= hh + .001
            g.line(arch, 9, '#d9ae80')
            g.line(arch, 3, '#2f8f96')
        if dem:
            falloff(g, 960, 600, 1350, '#0a1026', .44, inner=.30)
            if den:
                warm(g, 560, 700, 760, '#ffb45e', .60)
                warm(g, 1300, 640, 700, '#ffb45e', .42)

    def ribs(g):
        """Sườn vòm gỗ, giàn giáo, mảng gạch men đã lợp bên trái."""
        n = 9
        phis = np.linspace(0, 1.05, 14)
        if mai > 0:
            for i in range(n - 1):
                if i / (n - 1) < mai:
                    a, d = lerp(-1.36, 1.36, i / (n - 1)), lerp(-1.36, 1.36, (i + 1) / (n - 1))
                    fill(g, L([dome(a, p) for p in phis] + [dome(d, p) for p in phis[::-1]]), ['#4f8f94', '#8f6a4c'])
        for i in range(n):
            t = lerp(-1.36, 1.36, i / (n - 1))
            q = [dome(t, p) for p in phis]
            if i in (1, 2, 5, 7) and mai < .5:
                q = q[:8 + i % 3]                                                # sườn chưa nối tới đỉnh
            g.line(q, 22, '#6d4c34')
            g.line([(x - 5, y) for x, y in q], 5, '#a5794e', .8)
        for p in (.32, .66):
            q = [dome(t, p) for t in np.linspace(-1.36, 1.36, 40)]
            g.line(q, 12, '#7a5638')
        if dem and den:
            warm(g, 960, 300, 700, '#ffb45e', .22)

    def floor(g):
        """Nền gạch xếp vòng tròn đồng tâm."""
        ground(g, 800, '#a5785a', pebbles=10, a=.22)
        fill(g, L([V(t, HF) for t in A] + [(2420, 1400), (-500, 1400)]), ['#b58462', '#94694c', '#7a543c'], (0, 800), (0, 1200))
        for r in np.linspace(.12, 1., 12):
            pts = []
            for t in np.linspace(0, 2 * math.pi, 90):
                z = D + r * math.cos(t)
                if z > .32:
                    pts.append((960 + F * r * math.sin(t) / z, 600 + F * HF / z))
            for a, d in zip(pts, pts[1:]):
                if abs(a[0] - d[0]) < 420:
                    g.line([a, d], 3, '#5e3f2c', .4)
        for i in range(48):
            t = i / 48 * 2 * math.pi
            q = []
            for r in (.12, 1.):
                z = D + r * math.cos(t)
                if z > .34:
                    q.append((960 + F * r * math.sin(t) / z, 600 + F * HF / z))
            if len(q) == 2:
                g.line(q, 2.4, '#5e3f2c', .28)
        soft(g, L([V(t, HF - .012) for t in A] + [V(t, HF + .03) for t in A[::-1]]), '#1c1012', .5, 8)
        if dem:
            falloff(g, 960, 880, 1300, '#0a1026', .58, inner=.22, sy=.7)
            if den:
                pool(g, 420, 900, 420, 62, '#ffb45e', .55)
                pool(g, 1480, 890, 260, 40, '#ffb45e', .30)
        fade_top(g, 794, 806)

    def things(g):
        """Hai bàn thấp với sách mở và đèn, khối cầu vòng trên giá, đống gạch men chờ xây."""
        contact(g, 260, 900, 220, 13, .5)
        B(g, 70, 824, 390, 18, '#8a5f40', r=3, k=.3)
        for x in (92, 430):
            B(g, x, 842, 20, 56, '#6d4a34', k=.3)
        for x, w in ((150, 120), (300, 104)):
            fill(g, S([(x - w / 2, 824), (x - w * .40, 804), (x, 814), (x + w * .40, 803), (x + w / 2, 824)]), ['#f6e9c8', '#c9b384'])
            for i in range(4):
                g.line([(x - w * .34, 811 + i * 3), (x - 6, 816 + i * 2)], 1.4, '#6d5236', .6)
                g.line([(x + 6, 816 + i * 2), (x + w * .34, 810 + i * 3)], 1.4, '#6d5236', .6)
        den_dia(g, 404, 824, 18)
        # khối cầu vòng (dụng cụ ngắm sao cách điệu)
        x, y = 1640, 690
        contact(g, x, 898, 90, 10, .5)
        fill(g, S([(x - 78, 898), (x - 30, 850), (x - 12, 800), (x + 12, 800), (x + 30, 850), (x + 78, 898)]), ['#b58a4a', '#6d4a28'])
        for rx, ry, r in ((104, 104, 0), (104, 34, -23), (104, 30, 12), (38, 104, 18), (70, 104, -23)):
            g.c.drawPath(O(x, y, rx, ry, r), g.stroke_paint('#6d4a24', 11))
            g.c.drawPath(O(x, y - 1.5, rx, ry, r), g.stroke_paint('#e2b85e', 5))
        g.line([(x - 48, y + 104), (x + 48, y - 104)], 5, '#e2b85e')
        E(g, x, y, 15, 15, '#c9904a')
        E(g, x - 4, y - 5, 6, 5, '#ffe6a8')
        for i in range(12):                                                      # chồng gạch men
            c = ('#2f8f96', '#4fa5a8', '#1f6a78')[i % 3]
            B(g, 1836 + (i % 4) * 46 + (i // 4) * 10, 870 - (i // 4) * 26, 42, 24, c, r=2, k=.35)
        if dem:
            falloff(g, 700, 800, 1300, '#0a1026', .40, inner=.3)
            if den:
                warm(g, 404, 800, 420, '#ffb45e', .5)

    def lamps(g):
        if den:
            ngon(g, 404, 814, 34, 230, .8)

    def near(g):
        g.line([(-200, 1420), (-80, -300)], 60, truoc('#5e4430'))
        g.line([(-520, 250), (240, 180)], 40, truoc('#5e4430'))
        g.line([(2110, 1420), (2060, -300)], 56, truoc('#5e4430'))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.70, ribs)
    b.layer(.72, wall)
    b.layer(1., floor)
    b.layer(1., things)
    b.layer(1.01, lamps, live=True)
    b.layer(1.6, near, blur=11)
    if den:
        b.light(404, 806, 520, '#ffb45e', .40 if dem else .15, flicker=.12)


# ================================================================ HC-BG-056
@asset('HC-BG-056', 'Làng muối Taghaza, nhà khối muối mái da lạc đà', era='MED', basis='Taghaza giữa Sahara, giữa thế kỷ XIV, theo lời tả của Ibn Battuta năm 1352: nhà và thánh đường Hồi giáo xây bằng khối muối, mái da lạc đà, không cây cối, muối đào thành phiến dưới hố', look='cq_ngay_gio')
def taghaza(b, troi='trua', nguoi=True):
    """Trưa trắng: dãy nhà khối muối lóa bên trái chạy lùi, hố đào muối giữa nền, phiến muối dựng bên phải. Mark: 'nha' trước cửa nhà muối, 'giua', 'can' cạnh chồng phiến.
    troi: 'trua' | 'chieu' | 'dem'."""
    b.floor = 896
    b.mark('nha', 520)
    b.mark('giua', 960)
    b.mark('can', 1440)
    dem, chieu = troi == 'dem', troi == 'chieu'
    MU = '#ece6da'

    def sky(g):
        g.vgrad(-500, -300, 2920, 940, ['#2f86bc', '#6db4d6', '#c4e2e2', '#fbf4dc'] if troi == 'trua' else ['#6d84b4', '#e8b48c', '#ffc56c', '#ffd890'] if chieu else ['#0f1736', '#20335f', '#46608f', '#6a7fa5'])
        if dem:
            stars(g, -500, 2420, -280, 480, 300, a=1.)
        else:
            mat_troi(g, 640 if troi == 'trua' else 300, 60 if troi == 'trua' else 420, 58, '#ffffff', '#fff3c4', .9, 11)

    def far(g):
        """Mặt sa mạc phẳng rung nóng, cồn cát thấp, đoàn lạc đà nhỏ xíu."""
        nui(g, 596, 34, '#e8cf9c', 'cồn xa', .0022, '#f0ddb0', 660)
        fill(g, R(-500, 616, 2920, 300), ['#f6e8c4', '#ecd4a0', '#dfc088'])
        for i in range(7):
            lac_da(g, 1130 + i * 62, 640 + (i % 2) * 3, 46, '#a5835a', -1, hang='#efe9dc')
        for y in (622, 632, 648):
            g.line([(-500, y), (2420, y + 3)], 3, '#ffffff', .4, blur=3)
        if dem:
            nhuom(g)

    P = Persp(1120, 600, 896)

    def row(g):
        """Dãy nhà muối bên trái theo phối cảnh: khối to xếp hàng, vân hồng xám, mái da căng."""
        rnd = g.rng('muối')
        X = -430
        for s0, s1, h in ((.20, .30, 210), (.33, .50, 240), (.56, .86, 225), (1.0, 1.9, 260)):
            f = clamp(.9 - s1) * .5
            T = lambda c, f=f: mix(c, '#fff6dc', f)
            fill(g, L([P(X, 0, s1), P(X - 300, 0, s1), P(X - 300, h, s1), P(X, h, s1)]), [T('#fffdf4'), T('#e6dcc8')])      # mặt quay ra máy
            fill(g, L([P(X, 0, s0), P(X, 0, s1), P(X, h, s1), P(X, h, s0)]), [T('#d8cfc4'), T('#beb4ac')])                  # mặt dọc phố, khuất nắng
            for r in range(5):
                y0, y1 = h * r / 5, h * (r + 1) / 5
                t = 1 / s1
                while t < 1 / s0:
                    t2 = min(1 / s0, t + rnd.uniform(.16, .30))
                    q = [P(X, y0 + 2, 1 / t), P(X, y0 + 2, 1 / t2), P(X, y1 - 2, 1 / t2), P(X, y1 - 2, 1 / t)]
                    c = T(shade('#cfc6bc', rnd.uniform(-.10, .12)))
                    fill(g, L(q), [c, shade(c, -.08)])
                    if rnd.random() < .5:
                        v = rnd.uniform(.2, .8)
                        g.line([(lerp(q[0][0], q[3][0], v), lerp(q[0][1], q[3][1], v)), (lerp(q[1][0], q[2][0], v), lerp(q[1][1], q[2][1], v))], max(1, 5 * s1), T('#b5938c'), .45)
                    t = t2
                x = 0
                while x < 300:
                    w = rnd.uniform(54, 100)
                    q = [P(X - x, y0 + 2, s1), P(X - min(300, x + w - 4), y0 + 2, s1), P(X - min(300, x + w - 4), y1 - 2, s1), P(X - x, y1 - 2, s1)]
                    c = T(shade('#fbf6ea', rnd.uniform(-.09, .06)))
                    fill(g, L(q), [c, shade(c, -.07)])
                    if rnd.random() < .5:
                        v = rnd.uniform(.25, .75)
                        g.line([(q[0][0], lerp(q[0][1], q[3][1], v)), (q[1][0], lerp(q[0][1], q[3][1], v + .06))], max(1, 5 * s1), T('#d9b8ae'), .5)
                    x += w
            # mái da: tấm da nâu căng trên sào, võng, mép rủ
            c = T('#8a5f40')
            e = [P(X + 26, h + 4, s1), P(X - 150, h - 8, s1), P(X - 322, h + 4, s1)]
            fill(g, S([P(X + 26, h + 4, s1), P(X - 150, h - 16, s1), P(X - 322, h + 4, s1), P(X - 322, h + 34, s0 * 1.06), P(X - 140, h + 26, s0 * 1.06), P(X + 26, h + 34, s0 * 1.06)]), [shade(c, .28), shade(c, -.10)])
            g.curve(e, 13 * s1, shade(c, -.35))
            for k in range(6):
                a = P(X + 20 - k * 66, h - 2, s1)
                g.line([a, (a[0], a[1] + 26 * s1)], 9 * s1, shade(c, -.2))
            for k in range(3):                                                   # sào đỡ mái nhô ra
                a = P(X, h - 10, 1 / lerp(1 / s1, 1 / s0, .2 + k * .3))
                g.line([a, (a[0] + 30 * s1, a[1] - 4)], 9 * s1, T('#7a5638'))
            q = [P(X, 0, 1 / lerp(1 / s1, 1 / s0, u)) for u in (.34, .62)]       # cửa tối trên mặt phố
            r_ = [P(X, h * .70, 1 / lerp(1 / s1, 1 / s0, u)) for u in (.62, .34)]
            fill(g, L(q + r_), [T('#3a2a28'), T('#5a4238')])
            g.line(q + r_, max(2, 7 * s1), T('#a59a90'))
        if dem:
            nhuom(g)

    def pits(g):
        """Hố đào: bậc muối trắng khoét xuống, người xẻ phiến."""
        for x, y, w, h in ((1010, 742, 300, 58), (1500, 706, 200, 34), (840, 672, 120, 16)):
            fill(g, S([(x - w * 1.08, y), (x - w * .5, y - h * .42), (x + w * .5, y - h * .46), (x + w * 1.08, y), (x + w * .6, y + h * .9), (x - w * .6, y + h * .9)]), ['#fffdf4', '#f0e2c0'])
            for k in range(4):
                u = k * .2
                fill(g, L([(x - w * (.95 - u), y + h * u * .4), (x + w * (.95 - u), y + h * u * .4 - 2), (x + w * (.82 - u), y + h * (.30 + u * .5)), (x - w * (.82 - u), y + h * (.32 + u * .5))]), [shade('#d6d6d2', -.10 * k), shade('#f7f4ea', -.12 * k)])
            for i in range(int(w / 26)):
                g.line([(x - w * .8 + i * 44, y), (x - w * .7 + i * 40, y + h * .5)], 2, '#a59c96', .5)
        if nguoi:
            for i, (x, y, h, v) in enumerate(((880, 770, 104, 'cuoc'), (1130, 776, 108, 'cuoc'), (1010, 756, 96, 'ngoi'), (1440, 724, 78, 'cuoc'), (1560, 722, 78, 'vac'), (1300, 742, 92, 'vac'), (720, 716, 70, 'vac'), (820, 682, 50, None))):
                bong_nguoi(g, x, y, h, dan(g, i), f'muối{i}', '#6d4a34', viec=v, f=1 if i % 2 else -1)
        if dem:
            nhuom(g)

    def heat(g):
        if not dem:
            for i in range(9):
                y = 610 + i * 9
                x = 960 + 900 * math.sin(i * 2.3)
                g.curve([(x - 300 + j * 100, y + 2.6 * math.sin(g.t * 2.2 + j * 1.4 + i)) for j in range(7)], 3, '#ffffff', .22, blur=2)
            bui(g, 300, 1700, 400, 860, 26, '#ffffff', .8, 2.)

    def ground_(g):
        ground(g, 846, '#e2c994', pebbles=50, a=.24)
        rnd = g.rng('mảnh muối')
        for _ in range(90):
            x, y = rnd.uniform(-450, 2380), rnd.uniform(866, 1070)
            s = rnd.uniform(6, 20)
            Q(g, [(x, y), (x + s * .4, y - s * .5), (x + s * 1.2, y - s * .3), (x + s * 1.3, y + 2)], shade('#fffaf0', rnd.uniform(-.14, 0)))
        soft(g, L([(-500, 852), (250, 852), (330, 900), (120, 1010), (-500, 1010)]), '#8a6a5a', .36, 9)
        if dem:
            nhuom(g)
        fade_top(g, 842, 858)

    def slabs(g):
        """Phiến muối dựng thành hàng như bia trắng, dây buộc, cân treo giản lược; lạc đà nằm."""
        contact(g, 1700, 898, 220, 13, .45)
        lac_da(g, 210, 898, 260, '#b8925e', 1, nam=True, hang='#a5553a')
        if dem:
            nhuom(g)

    def chong_muoi(g):
        for i in range(7):
            x = 1560 + i * 44
            q = [(x, 898), (x + 10, 664 - (i % 3) * 9), (x + 96, 650 - (i % 3) * 9), (x + 92, 894)]
            c = shade('#fbf5e8', -.035 * (i % 3))
            fill(g, L([(x - 15, 900), (x - 4, 670 - (i % 3) * 9), (x + 10, 664 - (i % 3) * 9), (x, 898)]), ['#c4b6ac', '#a5978e'])
            fill(g, L(q), [c, shade(c, -.12)], q[1], q[3])
            for k in (.25, .52, .76):
                g.curve([(lerp(q[1][0], q[0][0], k), lerp(q[1][1], q[0][1], k)), (x + 50, lerp(656, 896, k) + 5), (lerp(q[2][0], q[3][0], k), lerp(q[2][1], q[3][1], k))], 5, '#d9b3a6', .55)
        for y in (724, 832):
            g.line([(1540, y + 4), (1930, y - 8)], 8, '#a5835a')
        if dem:
            nhuom(g)

    def near(g):
        fill(g, L([(1990, 1420), (2010, 930), (2130, 890), (2420, 900), (2420, 1420)]), ['#ffffff', truoc('#b5aaa0')])
        fill(g, S([(-520, -300), (120, -300), (60, -170), (-140, -90), (-330, -110), (-520, -40)]), [truoc('#6d4a34'), truoc('#8a5f40')])

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.24, far)
    b.layer(.70, dan_kho(pits, y1=900), live=True)
    b.layer(.72, dan_kho(row, y1=920), live=True)
    b.layer(.74, heat, live=True)
    b.layer(1., ground_)
    b.layer(1., slabs)
    b.layer(1., dan_kho(chong_muoi, y0=600, y1=920), live=True)
    b.layer(1.6, near, blur=12)
    if not dem:
        b.light(640 if troi == 'trua' else 300, 100, 1100, '#fff6d8', .34, depth=.08)


# ================================================================ HC-BG-057
@asset('HC-BG-057', 'Biển cát Sahara, đụn lớn nối nhau', era='MED', basis='sa mạc giữa Taghaza và Walata, hành trình muối giữa thế kỷ XIV: đụn cát lưỡi liềm, vân gợn, đoàn lạc đà nối dây; địa hình khái quát', look='med_lang_chieu')
def bien_cat(b, troi='chieu', trai=False, lua=False, doan=True, bao=0.):
    """Đụn cát khổng lồ sống cong chữ S chiếm nửa phải, dãy đụn lùi dần bên trái, đoàn lạc đà bé xíu trên sống cát. Mark: 'trai', 'giua', 'phai' chân đụn.
    troi: 'chieu' | 'trua' | 'dem' | 'rang'; trai: có lều thấp và lạc đà nằm; lua: đống lửa ở x 1180; bao 0..1: bụi vàng che dần."""
    b.floor = 898
    b.mark('trai', 520)
    b.mark('giua', 940)
    b.mark('phai', 1420)
    b.mark('lua', 1180)
    dem = troi == 'dem'
    C, TOI = dict(chieu=('#e8a860', '#8a4f4a'), trua=('#f0cf94', '#b98a5c'), dem=('#8f86a8', '#3f4270'), rang=('#e6b48e', '#7a5a78'))[troi]

    def sky(g):
        q = dict(chieu=['#5a6fa8', '#c98f8c', '#ffb866', '#ffd890'], trua=['#3f8fc4', '#8fc4d6', '#eef0dc', '#fff6dc'], dem=['#0a1230', '#182a5a', '#3a5490', '#6078ac'], rang=['#4f5f96', '#b48aa0', '#ffb48a', '#ffdca0'])[troi]
        g.vgrad(-500, -300, 2920, 980, q)
        if dem:
            stars(g, -500, 2420, -280, 560, 480, a=1.)
            may_dai(g, -100, -260, 1700, 700, '#a5b8ea', .36, 1.5, 3.)
            trang(g, 330, 140, 30, khuyet=.4)
        elif troi != 'trua':
            may_dai(g, -500, 140, 2920, 300, '#fff0d0', .5, 2.0, 4.6)
            mat_troi(g, 1560, 470, 62, a=.8)
        else:
            mat_troi(g, 1500, -20, 60, '#ffffff', '#fff3c4', .9, 10)

    def far(g):
        h = mix(C, dict(chieu='#ffcf90', trua='#fff0d0', dem='#6078ac', rang='#ffcfa8')[troi], .55)
        t = mix(TOI, h, .5)
        for i, (x, w, y, k) in enumerate(((-200, 620, 618, 74), (420, 560, 612, 96), (1000, 700, 616, 70), (1700, 700, 618, 90), (150, 700, 648, 88), (840, 640, 650, 74), (1500, 760, 652, 92))):
            don_cat(g, (x - w * .6, x + w * .6, 900), [(x - w * .6, y + 20), (x - w * .25, y - k * .4), (x, y - k), (x + w * .22, y - k * .45), (x + w * .6, y + 22)], [(x, y - k), (x - w * .06, y - k * .4), (x + w * .06, y), (x - w * .10, 720), (x, 900)], h if i > 3 else mix(h, '#ffffff', .15), t if i > 3 else mix(t, h, .4))

    def mid(g):
        """Đụn lớn: gờ chữ S từ đỉnh chạy xuống tận chân, mặt nắng và mặt khuất tách bạch."""
        don_cat(g, (-700, 900, 900), [(-700, 640), (-360, 610), (-60, 634), (230, 676), (560, 730), (900, 800)], [(-300, 612), (-220, 690), (-330, 780), (-250, 900)], shade(C, -.05), TOI)
        don_cat(g, (360, 2700, 900), [(360, 870), (620, 800), (880, 690), (1080, 540), (1230, 400), (1340, 316), (1450, 350), (1650, 470), (1900, 590), (2200, 660), (2700, 720)],
                [(1340, 316), (1290, 400), (1330, 500), (1230, 610), (1090, 700), (1130, 790), (960, 900)], C, TOI)
        rnd = g.rng('gân cát')
        for i in range(46):                                                      # gân gió trên mặt nắng
            x, y = rnd.uniform(1300, 2350), rnd.uniform(480, 880)
            g.curve([(x, y), (x + 60, y + 9), (x + 130, y + 6), (x + 200, y + 16)], 2.4, shade(C, -.2), .30)
        if doan:
            pts = smooth_top([(1330, 330), (1290, 400), (1330, 500), (1230, 610)])
            for i in range(9):                                                   # đoàn đi trên gờ sống cát
                q = pts[int(2 + i * 2.6)]
                h = lerp(24, 44, i / 8)
                if i % 3 == 0:
                    bong_nguoi(g, q[0], q[1] + 2, h * .8, '#3f3436', f'cát{i}', '#5e4030', f=-1)
                else:
                    lac_da(g, q[0], q[1] + 2, h, '#5e4640' if troi != 'trua' else '#7a5c40', -1, hang='#efe6d6')

    def sand(g):
        ground(g, 850, C, pebbles=0, a=.16)
        gon_cat(g, 872, 1110, C, n=90, a=.42 if troi != 'dem' else .34)
        for i in range(14):                                                      # vết chân
            E(g, 200 + i * 118, 930 + 14 * math.sin(i * .9) + (i % 2) * 16, 17, 6, TOI, .42)
            E(g, 204 + i * 118, 934 + 14 * math.sin(i * .9) + (i % 2) * 16, 14, 4, shade(C, .3), .4)
        if lua and dem:
            pool(g, 1180, 898, 460, 62, '#ff9a44', .75)
        fade_top(g, 846, 866)

    def camp(g):
        """Lều da thấp, lạc đà nằm, bầu da; chỉ hiện khi trai=True. Bụi gai khô luôn có."""
        rnd = g.rng('gai')
        for x, y, h in ((180, 896, 90), (1840, 900, 120)):
            for i in range(16):
                a = rnd.uniform(-1.2, 1.2)
                g.curve([(x, y), (x + math.sin(a) * h * .5, y - math.cos(a) * h * .6), (x + math.sin(a * 1.2) * h, y - math.cos(a) * h * .8)], 3, shade('#7a5f46', rnd.uniform(-.2, .3)))
        if trai:
            contact(g, 300, 898, 300, 14, .45)
            fill(g, S([(-20, 896), (60, 770), (180, 730), (330, 742), (470, 790), (610, 898)]), ['#8a6248', '#5a3f34'])
            fill(g, L([(170, 896), (196, 782), (306, 778), (350, 896)]), ['#2a1c1e', '#3f2c28'])
            for a, d in (((60, 770), (-60, 900)), ((470, 790), (660, 902))):
                g.line([a, d], 4, '#c4a878')
            for x, f in ((1590, 1), (1880, -1)):
                contact(g, x, 900, 130, 10, .4)
                lac_da(g, x, 900, 230, '#a5835a', f, nam=True, hang='#8f4a38')
        if lua:
            cui(g, 1180, 900, 90)
        if dem:
            nhuom(g, a=.25)
            if lua:
                warm(g, 1180, 860, 620, '#ff9a44', .5)

    def alive(g):
        for i in range(16):                                                      # cát bay sát đất
            r = g.rng(f'cát bay{i}')
            u = (g.t * r.uniform(.12, .22) + r.random()) % 1.
            x, y = lerp(-200, 2100, u), 862 + r.uniform(0, 120)
            g.curve([(x, y), (x + 70, y - 5), (x + 160, y + 3)], r.uniform(2, 5), shade(C, .4), .34 * math.sin(math.pi * u), blur=3)
        if lua:
            tu_sang(lambda q: (ngon_lua(q, 1180, 896, 74), q.glow(1180, 850, 300, '#ff9a44', .5)))(g)
            tan_lua(g, 1180, 830, 260, 60, 12)
        if bao > 0:
            c = '#c9924c' if not dem else '#4a4258'
            g.c.drawRect(skia.Rect.MakeLTRB(-600, -400, 2520, 1500), g.paint(c, .55 * bao))
            for i in range(9):
                y = -100 + i * 130
                drift(g, y, 130, shade(c, .25 if i % 2 else -.2), .6 * bao, 4, 160. + 20 * i, f'bão{i}', 620)

    def near(g):
        c = truoc(TOI, 1.75)
        fill(g, S([(-520, 1420), (-520, 1010), (-300, 960), (-60, 1010), (260, 1130), (620, 1420)]), [shade(c, .25), c])

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.22, dan_kho(far, y1=900), live=True)
    b.layer(.64, dan_kho(mid, y1=920) if troi in ('chieu', 'rang', 'dem') else mid, live=troi in ('chieu', 'rang', 'dem'))
    b.layer(1., sand)
    b.layer(1., camp)
    b.layer(1.02, alive, live=True)
    b.layer(1.6, near, blur=14)
    if lua:
        b.light(1180, 850, 520, '#ff9a44', .5, flicker=.2)
    if not dem:
        b.light(1560, 440, 1000, '#ffd896', .30, depth=.06)


# ================================================================ HC-BG-058
@asset('HC-BG-058', 'Thị trấn Walata lúc bình minh nhìn từ đỉnh đụn cát', era='MED', basis='Oualata (Walata), đầu nam đường muối Sahara thế kỷ XIV: nhà đất đỏ mái bằng chen nhau trên sườn, tháp thánh đường Hồi giáo vuông thon, cửa viền trắng, vườn chà là và giếng dưới chân; quy hoạch khái quát', look='ww1_binh_minh')
def walata(b, troi='rang', gan=False):
    """Nhìn từ trên cao xuống: thị trấn đất đỏ trải trong lòng chảo, khói bếp đứng thẳng, mặt trời vừa ló bên phải. Diễn trên gờ đụn. Mark: 'go' gờ trái, 'giua', 'doc' đầu lối xuống.
    troi: 'rang' | 'trua' | 'chieu'; gan: thêm bóng tường lớn bên trái cho cảnh ngồi nghỉ."""
    b.floor = 896
    b.mark('go', 500)
    b.mark('giua', 960)
    b.mark('doc', 1420)
    trua = troi == 'trua'
    C = '#c98a62'

    def sky(g):
        g.vgrad(-500, -300, 2920, 760, dict(rang=['#7088b8', '#c9a0a8', '#ffb98a', '#ffe0a6'], trua=['#3f94c8', '#a5d4e0', '#f0f0dc', '#fbf3da'], chieu=['#6d7ab0', '#dc9c80', '#ffbe66', '#ffd994'])[troi])
        may_dai(g, -500, 20, 2920, 260, '#ffe6cf', .55, 2.0, 4.4)
        if trua:
            mat_troi(g, 1500, -10, 56, '#ffffff', '#fff3c4', .8, 10)
        else:
            mat_troi(g, 1500, 408, 66, '#fff6d0', '#ffd08a', .9, 10)

    def far(g):
        nui(g, 436, 60, '#c99a90', 'vách xa', .0032, '#e8bd96', 520)
        nui(g, 470, 40, '#b98068', 'gò xa', .005, '#dca57c', 620)
        fill(g, R(-500, 520, 2920, 420), ['#e2ab7c', '#cf9264', '#b87a54'])
        rnd = g.rng('cát sáng')
        for _ in range(60):
            x, y = rnd.uniform(-450, 2380), rnd.uniform(530, 860)
            k = (y - 480) / 300
            g.curve([(x, y), (x + 70 * k, y - 5 * k), (x + 150 * k, y + 2)], 3 * k, shade('#e2ab7c', rnd.choice((-.25, .3))), .4)

    def town(g):
        """Nhà xếp lớp từ xa đến gần, thưa ở rìa, dày ở giữa; tháp vuông làm mốc."""
        rnd = g.rng('walata')
        rows = [(520, 34, 26, 40), (548, 46, 32, 50), (580, 58, 38, 62), (616, 74, 46, 78), (660, 92, 56, 96), (712, 116, 68, 116)]
        for j, (y, w, h, d) in enumerate(rows):
            x = 330 - j * 58 + rnd.uniform(0, 30)
            while x < 1500 + j * 60:
                ww = w * rnd.uniform(.8, 1.7)
                if rnd.random() < .84 and not (j >= 3 and 980 < x + ww / 2 < 1240):
                    c = shade(mix(C, '#f0c8a0', .30 - j * .05), rnd.uniform(-.10, .08))
                    nha_dat(g, x, y + rnd.uniform(-6, 6), ww, h * rnd.uniform(.8, 1.35), d * rnd.uniform(.8, 1.1), c, 'w', '#8a5048')
                x += ww + rnd.uniform(4, 26) * (1 + j * .3)
            if j == 2:                                                          # tháp thánh đường Hồi giáo
                x0 = 760
                fill(g, L([(x0, 590), (x0 + 12, 380), (x0 + 64, 380), (x0 + 78, 590)]), [mix(C, '#8a5048', .45), mix(C, '#8a5048', .60)])
                fill(g, L([(x0 + 78, 590), (x0 + 64, 380), (x0 + 88, 368), (x0 + 110, 576)]), [shade(C, .34), shade(C, .14)])
                fill(g, L([(x0 + 6, 382), (x0 + 24, 366), (x0 + 94, 366), (x0 + 66, 382)]), [shade(C, .34), shade(C, .1)])
                for q in (x0 + 12, x0 + 38, x0 + 62):
                    Q(g, [(q - 7, 382), (q, 354), (q + 7, 382)], shade(C, .05))
                for k in range(5):
                    for q in (22, 48):
                        E(g, x0 + q, 412 + k * 32, 3, 2.4, '#5e3830')
                B(g, x0 + 32, 400, 12, 22, '#4a2a28', r=5)
                nha_dat(g, x0 - 120, 606, 260, 44, 74, shade(C, .04), 'nguyện', '#8a5048', cua=0)
        # giếng và vườn chà là bên phải chân thị trấn
        E(g, 1110, 742, 66, 17, '#a5684a')
        E(g, 1110, 734, 54, 14, shade(C, .2))
        E(g, 1110, 734, 38, 9, '#3a3444')
        E(g, 1118, 736, 22, 4, '#e8b48c', .8)
        for a in ((1068, 734), (1152, 734)):
            g.line([a, (a[0] + (6 if a[0] < 1110 else -6), 668)], 6, '#6d4a38')
        g.line([(1068, 672), (1152, 672)], 6, '#6d4a38')
        for i, (x, y, h) in enumerate(((1330, 690, 130), (1390, 716, 160), (1470, 704, 140), (1545, 736, 180), (1640, 716, 150), (1290, 744, 150), (1740, 748, 190), (300, 690, 130), (220, 726, 160))):
            E(g, x - 40, y + 2, 60, 7, '#7a4a44', .45)
            co_cay(g, x, y, h, shade('#5f7a4a', rnd.uniform(-.1, .2)), f'w{i}', 9, '#7a5a48')
        for i, (x, y, h, v) in enumerate(((1040, 752, 34, None), (1180, 756, 36, 'ganh'), (960, 742, 32, 'ganh'), (1240, 772, 38, None))):
            bong_nguoi(g, x, y, h, dan(g, i), f'w{i}', '#6d4a38', viec=v, f=1 if i % 2 else -1)
        for i in range(5):
            lac_da(g, 1330 + i * 58, 792 + i * 3, 52, '#8a6448', -1, nam=i % 2 == 0, hang='#efe6d6')

    def path_(g):
        """Lối mòn uốn từ gờ đụn xuống giếng, sườn cát trước mặt."""
        fill(g, S([(-520, 800), (100, 790), (620, 816), (1100, 838), (1700, 812), (2440, 786), (2440, 940), (-520, 940)]), ['#d99a68', '#b0714a'], (0, 790), (0, 930))
        p = smooth_top([(1500, 900), (1390, 846), (1240, 822), (1180, 796), (1130, 770)])
        for a, d in zip(p, p[1:]):
            g.line([a, d], lerp(16, 70, clamp((a[1] - 760) / 140)), '#edbb88', .8)

    def smoke_(g):
        for x, y, h in ((560, 566, 190), (900, 640, 230), (1230, 600, 190), (430, 690, 220)):
            smoke(g, x, y, h, 15, '#efe0dc', .30, 6, .06, key=f'w{x}', wind=26)
        for i in range(6):                                                      # chim sớm
            u = (g.t * .03 + i * .17) % 1.
            x, y = lerp(200, 1800, u), 330 + 40 * math.sin(i * 2 + g.t * .5)
            f = 5 * math.sin(g.t * 9 + i)
            g.curve([(x - 11, y - f), (x, y), (x + 11, y - f)], 2.2, '#5e4654', .7)

    def dune(g):
        ground(g, 854, '#dc9a62', pebbles=0, a=.16)
        gon_cat(g, 876, 1110, '#dc9a62', n=80, a=.36)
        fade_top(g, 850, 864)
        for i in range(9):
            E(g, 1180 + i * 40, 940 - i * 6 + (i % 2) * 13, 15, 5, '#8a5040', .4)

    def shade_wall(g):
        fill(g, L([(-520, 900), (-520, -300), (330, -300), (356, 896)]), ['#a5684c', '#8a5242'])
        tex(g, L([(-520, 900), (-520, -300), (330, -300), (356, 896)]), 'dat', 1.6, .2, 'Overlay', sx=2.)
        cua_vom(g, 60, 896, 200, 460, '#f3e7d2', '#4a2a28', vien=16)

    def near(g):
        c = truoc('#7a4238', 1.75)
        fill(g, S([(1500, 1420), (1620, 1120), (1900, 1000), (2200, 960), (2440, 980), (2440, 1420)]), [shade(c, .3), c])
        co_cay(g, 2230, 1500, 1500, truoc('#4a5238'), 'gần', 9, truoc('#5e4030'))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.20, dan_kho(far, y1=920), live=True)
    b.layer(.45, dan_kho(town, y1=820), live=True)
    b.layer(.46, smoke_, live=True)
    b.layer(.72, path_)
    b.layer(1., dune)
    if gan:
        b.layer(1., shade_wall)
    b.layer(1.6, near, blur=13)
    if not trua:
        b.light(1500, 408, 1000, '#ffd596', .36, depth=.06)


# ================================================================ HC-BG-059
@asset('HC-BG-059', 'Vách hang Mạc Cao trước dòng sông cạn', era='MED', basis='hang Mạc Cao, Đôn Hoàng, đầu thế kỷ XI: vách sỏi cát dài đục mấy tầng cửa hang, hiên gỗ đời Tống áp mặt vách, lòng sông Đại Tuyền cạn, bạch dương trước cửa, cồn cát trên đỉnh; số hang và hiên giản lược', look='ww1_binh_minh')
def mac_cao(b, mau=None, troi='rang', bui_xa=.4):
    """Vách hang chạy xiên từ xa bên trái tới gần bên phải, bốn tầng cửa đen, hiên gỗ đỏ. Mark: 'san' giữa lòng sông, 'cua' trước cửa hang phải, 'duong' lối tới bên trái.
    mau: None | 'do' | 'nau' | 'xanh' để ám ba lần kể; troi: 'rang' | 'ngay' | 'dem'; bui_xa 0..1: bụi trên đường chân trời."""
    b.floor = 896
    b.mark('duong', 460)
    b.mark('san', 900)
    b.mark('cua', 1400)
    dem = troi == 'dem'
    AM = dict(do=('#a8322a', .30), nau=('#7a5230', .34), xanh=('#2f5f8a', .36))
    W = TuongXien(120, 470, 676, 2160, -250, 842)

    def am(g):
        if mau in AM:
            nhuom(g, *AM[mau])
        if dem:
            nhuom(g, '#1c2c5e', .55)

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#6f8cbc', '#d8a8a0', '#ffc48c', '#ffe4b0'] if troi == 'rang' else ['#0f1838', '#22386c', '#5a74a8', '#6d84b0'] if dem else ['#4f9ccc', '#b0d8e2', '#f3efd8'])
        if dem:
            stars(g, -500, 2420, -280, 460, 260, a=1.)
        else:
            may_dai(g, -500, 10, 2920, 300, '#fff0dc', .5, 2., 4.6)
        if troi == 'rang':
            mat_troi(g, 250, 560, 54, '#fff2c0', '#ffcf86', .9, 9)
        am(g)

    def far(g):
        nui(g, 610, 70, '#c49a8c', 'tam nguy', .004, '#e0b494', 700, gai=.4)
        fill(g, R(-500, 640, 2920, 300), ['#e6bd8e', '#cf9f70'])
        am(g)

    def cliff(g):
        """Vách: tầng sỏi ngang, bốn hàng cửa hang, lan can và hiên gỗ, cồn cát trên đỉnh."""
        top = [W(u, 1. + .03 * math.sin(u * 23) + .02 * math.sin(u * 51)) for u in np.linspace(0, 1.1, 50)]
        crest = [(x, y - 26 - 60 * k) for (x, y), k in zip(top, np.linspace(.2, 2.6, 50))]
        fill(g, L(top + crest[::-1]), ['#f3cf98', '#dcaa72'] if not dem else ['#5c5f78', '#474d69'])      # cồn cát trên đỉnh
        g.line(crest, 3, '#ffe9c0' if not dem else '#8f9cc0', .7)
        p = L(top + [W(1.1, 0), W(0, 0)])
        DA_ = '#b3967a'                                                          # đá cuội kết sỏi cát: xám vàng, thô, không vân ngang đều
        fill(g, p, ['#cdb393', DA_, '#8f745c'], (0, 0), (300, 900))
        tex(g, p, 'may', 1.9, .22, 'Overlay', rot=-14)
        tex(g, p, 'dat', 3.2, .40, 'Overlay', rot=24)
        rnd = g.rng('mạc cao')
        with g.clip(p):
            for v in (.225, .455, .66, .86):                                     # gờ đá sứt, đứt đoạn, đổ bóng xuống dưới
                w = song(rnd, 3)
                u0 = .02
                while u0 < 1.1:
                    u1 = u0 + rnd.uniform(.05, .16)
                    e = [W(u, v + .020 * w(u * 22) + rnd.uniform(-.007, .007)) for u in np.linspace(u0, u1, 9)]
                    h = W.k((u0 + u1) / 2) * rnd.uniform(.016, .034)
                    fill(g, S(e + [(x, y + h * rnd.uniform(.5, 1.3)) for x, y in e[::-1]]), [('#4f3b30', .50), ('#4f3b30', .0)])
                    g.line(e, W.k(u1) * .006, '#e6cfac', .55)
                    u0 = u1 + rnd.uniform(.01, .07)
            for i in range(74):                                                  # rãnh nước xói dọc, sống đá sáng cạnh rãnh
                u, v = .04 + 1.06 * rnd.random(), rnd.uniform(.42, 1.02)
                d, k = rnd.uniform(.10, .40), W.k(u) / 1000
                c_ = [W(u + rnd.uniform(-.004, .004) * j, v - d * j / 4) for j in range(5)]
                g.curve(c_, rnd.uniform(8, 26) * k, '#6a5040', rnd.uniform(.16, .36), blur=2 + 4 * k)
                g.curve([(x + 13 * k, y) for x, y in c_], rnd.uniform(4, 10) * k, '#ecd8b8', .26, blur=1 + 2 * k)
            for i in range(620):                                                 # cuội lẫn trong đá, méo và to nhỏ khác nhau
                u, v = rnd.uniform(.03, 1.1), rnd.uniform(.01, .99)
                q = W(u, v)
                r = W.k(u) / 1000 * rnd.uniform(2.5, 9) * (2.2 if rnd.random() < .07 else 1.)
                a0 = rnd.uniform(0, 6.28)
                fill(g, S([(q[0] + r * rnd.uniform(.7, 1.25) * math.cos(a0 + t * 1.256), q[1] + r * .74 * rnd.uniform(.7, 1.25) * math.sin(a0 + t * 1.256)) for t in range(5)]), [shade(DA_, rnd.uniform(-.42, .36))] * 2, a=.62)
        rows = ((.015, .20), (.27, .42), (.49, .62), (.70, .80))
        us = np.linspace(.10, 1.06, 30)
        for j, (v0, v1) in enumerate(rows):
            for i, u in enumerate(us):
                if rnd.random() < (.06, .10, .22, .42)[j]:
                    continue
                u = u + rnd.uniform(-.010, .010) + (j % 2) * .015
                h = (v1 - v0) * rnd.uniform(.46, .98)
                w = .0095 * rnd.uniform(.62, 1.22)
                dv = rnd.uniform(-.004, .030) if j else 0.
                if rnd.random() < .24:                                           # hốc lở: miệng méo, không vòm
                    cu, cv, k = u, v0 + dv + h * .42, W.k(u)
                    m = W(cu, cv)
                    q = [(m[0] + k * w * 1.05 * rnd.uniform(.72, 1.2) * math.cos(t * .785), m[1] + k * h * .40 * rnd.uniform(.72, 1.15) * math.sin(t * .785)) for t in range(8)]
                    fill(g, S([(x, y - k * .006) for x, y in q]), [shade(DA_, .26)] * 2, a=.7)
                    fill(g, S(q), ['#33241f', '#5a4437'])
                    continue
                a = W.vom(u, w * 1.14, v0 + dv - .003, v0 + dv + h * 1.045)
                fill(g, L(a), [shade(DA_, .24), shade(DA_, .02)], a=.75)          # mép cửa gọt vào đá
                q = W.vom(u, w, v0 + dv, v0 + dv + h)
                fill(g, L(q), ['#33241f', '#5a4437'], q[0], q[len(q) // 2])
                if rnd.random() < .5:                                            # tranh tường hé trong cửa
                    k = W.vom(u + w * .25, w * .55, v0 + dv + h * .1, v0 + dv + h * .82)
                    fill(g, L(k), [rnd.choice(('#7f9a8c', '#a5604a', '#8f8a5c')), '#5e4a3c'], a=.55)
        for v in (.245, .465):                                                   # lối gỗ chạy ngang vách
            for u0, u1 in ((.12, .40), (.46, .74), (.80, 1.1)):
                fill(g, L(W.o(u0, u1, v - .014, v)), ['#8a5a40', '#6d4432'])
                for u in np.linspace(u0, u1, 16):
                    a, d = W(u, v), W(u, v + .055)
                    g.line([a, d], max(1.4, W.k(u) * .006), '#7a4a38')
                    g.line([a, W(u, v - .05)], max(1.4, W.k(u) * .005), '#5e3a2e')
                g.line([W(u, v + .055) for u in np.linspace(u0, u1, 12)], 4, '#8f5a42')
        for uc, w, v0 in ((.63, .050, .015), (.925, .042, .27)):                 # hiên gỗ sơn đỏ nhạt có mái
            fill(g, L(W.o(uc - w, uc + w, v0, v0 + .24)), ['#5e3028', '#46241f'])
            for t in np.linspace(-1, 1, 5):
                g.line([W(uc + w * t * .94, v0), W(uc + w * t * .94, v0 + .19)], W.k(uc) * .014, '#a5503c', cap='butt')
            fill(g, L(W.o(uc - w, uc + w, v0 + .17, v0 + .20)), ['#c9805a', '#8f4a36'])
            for t in np.linspace(-.9, .9, 9):
                g.line([W(uc + w * t, v0 + .20), W(uc + w * t, v0 + .235)], W.k(uc) * .008, '#c98a5c')
            e = [W(uc - w * 1.35, v0 + .232), W(uc + w * 1.35, v0 + .232), W(uc + w * 1.05, v0 + .32), W(uc - w * 1.05, v0 + .32)]
            e[0], e[1] = (e[0][0] - 4, e[0][1] + W.k(uc) * .012), (e[1][0] + 4, e[1][1] + W.k(uc) * .012)
            fill(g, L(e), ['#5e5a58', '#847a70'], e[0], e[3])
            for t in np.linspace(0, 1, 22):
                g.line([(lerp(e[3][0], e[2][0], t), lerp(e[3][1], e[2][1], t)), (lerp(e[0][0], e[1][0], t), lerp(e[0][1], e[1][1], t))], 3, '#46403e', .6)
            g.line([e[3], e[2]], W.k(uc) * .012, '#4a4442')
        for u, v0, v1 in ((.52, .0, .245), (.78, .0, .245), (.70, .245, .465)):  # thang
            k = W.k(u) * .008
            for o in (-.006, .006):
                g.line([W(u + o + .012, v0), W(u + o, v1)], k, '#8a5f40')
            for t in np.linspace(.06, .94, 9):
                g.line([W(u - .006 + .012 * (1 - t), lerp(v0, v1, t)), W(u + .006 + .012 * (1 - t), lerp(v0, v1, t))], k * .8, '#a5774e')
        if dem:
            am(g)
            for u, v in ((.63, .10), (.86, .33), (.44, .33)):
                q = W(u, v)
                warm(g, q[0], q[1], 200, '#ffb45e', .6)
                E(g, q[0], q[1], 9, 14, '#ffe2a0')
            return
        am(g)

    def bed(g):
        """Lòng sông cạn: dải sỏi trắng, vệt nước mảnh, thềm đất trước vách."""
        fill(g, S([(-520, 690), (100, 676), (700, 716), (1500, 786), (2440, 850), (2440, 960), (-520, 960)]), ['#e2b98a', '#bd8f64'], (0, 670), (0, 920))
        for y0, c, w in ((730, '#efdcb8', 34), (772, '#d6c4a4', 46), (818, '#f0e2c4', 50)):
            fill(g, S([(-520, y0 - 26), (300, y0 - 14), (1000, y0 + 14), (1900, y0 + 62), (2440, y0 + 96), (2440, y0 + 96 + w), (1300, y0 + 34 + w), (400, y0 + w * .6), (-520, y0 + w * .2)]), [c, shade(c, -.10)], a=.75)
        g.curve([(-520, 742), (200, 752), (760, 786), (1300, 836), (1700, 900)], 9, '#a5c0cc', .9)
        g.curve([(-520, 740), (200, 750), (760, 783), (1300, 833), (1700, 897)], 3, '#f3fbff', .9)
        rnd = g.rng('sỏi sông')
        for _ in range(240):
            x, y = rnd.uniform(-480, 2400), rnd.uniform(700, 880)
            k = (y - 640) / 240
            E(g, x, y + x * .02, rnd.uniform(4, 15) * k, rnd.uniform(2, 7) * k, shade('#cdb894', rnd.uniform(-.3, .25)))
        for i, (x, h) in enumerate(((60, 330), (150, 380), (250, 350), (-90, 400), (-220, 420))):
            bach_duong(g, x, 742 + i * 4, h, shade('#c9ab4a', -.06 * (i % 3)), f'bd{i}')
        am(g)

    def dust(g):
        if bui_xa > 0:
            c = dict(do='#c4583c', nau='#b08a5c', xanh='#8fa5bc').get(mau, '#e0a878')
            for i in range(5):
                x = 330 + i * 70 + 24 * math.sin(g.t * .3 + i)
                g.glow(x, 640 - i % 2 * 14, 70 + 22 * math.sin(g.t * .5 + i * 2), c, .5 * bui_xa)

    def ground_(g):
        ground(g, 850, '#c99a6c', pebbles=80, a=.26)
        am(g)
        fade_top(g, 846, 864)

    def yard(g):
        """Đồ trát vữa bên phải: hố vữa, sàng, vò dầu, gạch mộc; ghế đá trái."""
        contact(g, 1700, 900, 210, 13, .45)
        fill(g, S([(1540, 900), (1566, 872), (1660, 862), (1760, 874), (1786, 900)]), ['#b8906c', '#8f6a4e'])
        E(g, 1662, 877, 78, 12, '#e8d6ba')
        E(g, 1650, 875, 40, 6, '#f6ecd8')
        g.line([(1700, 874), (1762, 760)], 8, '#8a6446')
        for i in range(9):
            B(g, 1816 + (i % 3) * 52 + (i // 3) * 12, 872 - (i // 3) * 30, 48, 27, shade('#b88a64', -.05 * (i % 3)), r=2, k=.3)
        chum(g, 1510, 902, 78, '#7a4a38')
        contact(g, 230, 900, 170, 11, .4)
        da_tang(g, 90, 370, 846, 898, 50, '#c4a586', 'ghế đá')
        am(g)

    def near(g):
        c = truoc('#5a4a34')
        for i, x in enumerate((-330, -200, 2010, 2120)):                         # thân cây lùi khỏi tầm người đứng ở 'duong'
            g.line([(x, 1420), (x + 20, -300)], 40, c)
            foliage(g, x + 10, 40 + 60 * (i % 2), 130, 260, truoc('#8a7430'), f'lá gần{i}', 60, 34)
        am(g)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.18, dan_kho(far, y1=920), live=True)
    b.layer(.20, dust, live=True)
    b.layer(.55, dan_kho(cliff, y1=900), live=True)
    b.layer(.74, bed)
    b.layer(1., ground_)
    b.layer(1., yard)
    b.layer(1.6, near, blur=12)
    if troi == 'rang':
        b.light(250, 560, 900, '#ffd596', .30, depth=.06)


# ================================================================ HC-BG-060
@asset('HC-BG-060', 'Căn phòng nhỏ chất giấy trong hang, cửa vữa xây dở', era='MED', basis='hang 17 (Tàng kinh động) ở Mạc Cao, bịt kín đầu thế kỷ XI, mở lại năm 1900: phòng vuông chừng ba thước, trần thấp hình chóp cụt, cuộn giấy bọc vải chất gần kín; vết tay trên vữa là hư cấu của phim', look='cq_kho_thoc')
def phong_giay(b, vua='nua', day=1., den=True, dau_tay=True):
    """Bên trong nhìn ra cửa: hai núi cuộn giấy chất tới trần ôm lấy khe cửa sáng, cửa đã xây nửa vách. Mark: 'giay' cạnh núi giấy trái, 'giua', 'cua' trước vách vữa.
    vua: 'mo' cửa trống | 'nua' xây nửa vách, vết năm ngón tay | 'kin' bịt kín, chỉ còn đèn; day 0..1: lượng cuộn giấy; den: đèn đĩa trên bệ đá."""
    b.floor = 896
    b.mark('giay', 540)
    b.mark('giua', 900)
    b.mark('cua', 1230)
    mo = vua != 'kin'
    DX, DW, DY = 1190, 250, 330

    def room(g):
        """Vách trát vữa cũ, trần chóp cụt, tranh phai trên vách."""
        g.vgrad(-500, -300, 2920, 1300, ['#8a6e50', '#a5886a', '#8f7050'])
        tex(g, R(-500, -300, 2920, 1300), 'may', 1.2, .5, 'Overlay')
        fill(g, L([(-500, -300), (2420, -300), (1690, 150), (330, 150)]), ['#6d543e', '#947656'])
        fill(g, L([(560, -10), (1440, -10), (1300, 80), (700, 80)]), ['#5a4434', '#7a5f46'])
        g.line([(-500, -300), (330, 150), (1690, 150), (2420, -300)], 9, '#c4a47c', .6)
        g.line([(330, 150), (1690, 150)], 14, '#6d4f3a', .8)
        for x, c in ((820, '#7f9484'), (1560, '#a5705a')):                       # tranh cây và người dâng quạt, chỉ là vệt màu
            g.curve([(x, 700), (x - 14, 480), (x + 20, 300), (x + 4, 210)], 22, c, .38)
            for k in range(9):
                E(g, x + 60 * math.sin(k * 2.1), 240 + k * 26, 44, 18, c, .24, rot=k * 23)
        for i in range(5):
            g.curve([(420 + i * 260, 160), (436 + i * 260, 300), (410 + i * 260, 420 + 40 * (i % 2))], 3, '#5e4634', .5)
        falloff(g, DX, 600, 1150, '#160c0a', .62, inner=.22)
        if mo:
            warm(g, DX, 480, 620, '#ffd694', .45)

    def door(g):
        """Khe cửa: sáng hành lang, gạch mộc và vữa ướt."""
        x0, x1 = DX - DW / 2, DX + DW / 2
        if mo:
            fill(g, L([(x0 - 26, 900), (x0 - 26, DY - 30), (x1 + 26, DY - 30), (x1 + 26, 900)]), ['#c9a47c', '#a07c5a'])
            fill(g, R(x0, DY, DW, 580), ['#fff8e0', '#ffe9b4', '#f2c884'])
            fill(g, L([(x0, 900), (x0, 640), (x0 + 60, 600), (x0 + 120, 620), (x1, 560), (x1, 900)]), ['#edcf9c', '#dcb67c'], a=.8)   # vách hành lang mờ
            Q(g, [(x0, DY), (x0 + 20, DY + 14), (x0 + 20, 900), (x0, 900)], '#b58d62')
            Q(g, [(x0, DY), (x1, DY), (x1 - 8, DY + 16), (x0 + 20, DY + 16)], '#8a6646')
        else:
            fill(g, R(x0 - 6, DY - 6, DW + 12, 580), ['#a58868', '#8a6c50'])
            tex(g, R(x0 - 6, DY - 6, DW + 12, 580), 'dat', 1.6, .20, 'Overlay', sx=2.2)
            g.line([(x0 - 6, 900), (x0 - 6, DY - 6), (x1 + 6, DY - 6), (x1 + 6, 900)], 4, '#6d5240', .7)
        if vua == 'nua':
            y = 560
            p = L([(x0, 900), (x0, y + 6), (x0 + 58, y + 2), (x0 + 62, y - 26), (x0 + 128, y - 28), (x0 + 130, y + 4), (x0 + 196, y), (x0 + 198, y - 24), (x1, y - 26), (x1, 900)])
            bricks(g, x0, x1, y - 30, 900, '#8f6a4c', 64, 30, 'vách mới', -.3, path=p)
            m = S([(x0, 900), (x0, y + 50), (x0 + 60, y + 34), (x0 + 130, y + 52), (x0 + 190, y + 36), (x1, y + 58), (x1, 900)])
            fill(g, m, ['#b0906e', '#8a6c50'])                                   # lớp vữa ướt trát mặt trong
            tex(g, m, 'min', 1., .4, 'Overlay')
            for i in range(9):                                                   # vệt bay trát
                g.curve([(x0 + 16 + i * 26, 690 + (i % 3) * 60), (x0 + 60 + i * 20, 672 + (i % 3) * 60), (x0 + 96 + i * 14, 696 + (i % 3) * 60)], 5, '#c9ab86', .5)
            g.line([(x0, y + 5), (x0 + 58, y + 1), (x0 + 62, y - 27), (x0 + 128, y - 29), (x0 + 130, y + 3), (x0 + 196, y - 1), (x0 + 198, y - 25), (x1, y - 27)], 6, '#fff0c4', .9)
        if dau_tay and vua != 'mo':                                              # năm vết ngón tay trẻ con
            hx, hy = DX + (8 if vua == 'nua' else 0), 700
            for dx, dy, rx, ry, rot in ((0, 24, 20, 21, 0), (-28, 20, 6.5, 15, -56), (-16, -13, 6.5, 19, -13), (-4, -22, 6.8, 23, -3), (8, -20, 6.6, 22, 7), (18, -8, 6, 17, 18)):
                E(g, hx + dx + 2.5, hy + dy + 3, rx + 2, ry + 2, '#e2c7a0', .8, rot)      # gờ vữa sáng quanh vết lõm
                E(g, hx + dx, hy + dy, rx, ry, '#5e4330', .85, rot)
                E(g, hx + dx + 1.5, hy + dy + 3, rx * .7, ry * .66, '#76573f', .8, rot)

    def stacks(g):
        """Núi cuộn giấy: hai bên cao tới trần, thoải dần về cửa; bọc vải buộc dây chen giữa."""
        h = lerp(.25, 1., day)
        def y(v):
            return 905 - (905 - v) * h
        for sg, pts, key in ((-1, [(-520, 905), (-520, y(120)), (120, y(150)), (300, y(176)), (420, y(240)), (560, y(330)), (690, y(470)), (770, y(620)), (820, y(760)), (850, 905)], 'trái'),
                             (1, [(2440, 905), (2440, y(130)), (1800, y(160)), (1640, y(230)), (1530, y(330)), (1450, y(500)), (1400, y(680)), (1372, 905)], 'phải')):
            p = S(pts)
            soft(g, S([(a + 26 * -sg, d + 10) for a, d in pts]), '#120a08', .5, 14)
            chong_cuon(g, p, (min(a for a, _ in pts), y(110), max(a for a, _ in pts), 905), 25, key)
            rnd = g.rng('bọc' + key)
            with g.clip(p):
                for i in range(9):                                               # bọc vải mười cuộn
                    x = rnd.uniform(-60, 700) if sg < 0 else rnd.uniform(1440, 2020)
                    yy = rnd.uniform(y(300), 880)
                    c = rnd.choice(('#a5583c', '#5f7a78', '#8f7440', '#7a4a52'))
                    fill(g, R(x - 74, yy - 40, 148, 80, 26), [shade(c, .24), shade(c, -.3)])
                    g.line([(x - 26, yy - 40), (x - 30, yy + 40)], 7, '#dcc48e')
                    g.line([(x + 30, yy - 40), (x + 26, yy + 40)], 7, '#dcc48e')
                fill(g, p, [('#0f0806', .62 if sg < 0 else .10), ('#0f0806', .10 if sg < 0 else .62)], (-100, 0) if sg < 0 else (1380, 0), (760, 0) if sg < 0 else (2050, 0))
        warm(g, DX, 560, 620, '#ffdc9c', .42 if mo else 0.)

    def floor(g):
        ground(g, 846, '#a5825c', pebbles=20, a=.3)
        if mo:
            soft(g, L([(DX - 90, 850), (DX + 100, 850), (DX + 60, 1100), (DX - 560, 1100)]), '#ffdc9a', .40, 16, 'Screen')
        falloff(g, DX - 100, 880, 1200, '#160c0a', .60, inner=.2, sy=.7)
        fade_top(g, 842, 858)

    def loose(g):
        """Cuộn rơi, sổ mở, giỏ khuân; bệ đá đặt đèn."""
        rnd = g.rng('rơi')
        for x, y, r, a in ((300, 906, 22, 0), (350, 902, 20, 1), (412, 908, 23, 0), (1520, 904, 21, 1), (1580, 908, 24, 0)):
            contact(g, x, y + r * .4, r * 2.4, 5, .4)
            if a:
                fill(g, R(x - 60, y - r, 120, r * 1.7, r * .8), ['#e8d3a0', '#a8895a'])
                cuon(g, x + 58, y - r * .14, r * .86)
            else:
                cuon(g, x, y - r * .4, r)
        contact(g, 1700, 904, 130, 11, .5)
        khoi_tru(g, 1610, 902, 170, 84, '#8f7050', 50, 26, -1)
        fill(g, S([(120, 912), (150, 890), (236, 884), (300, 892), (262, 916)]), ['#f3e6c4', '#cbb488'])
        for k in range(5):
            g.line([(160 + k * 22, 893), (170 + k * 22, 908)], 2, '#6d5236', .6)
        if den:
            den_dia(g, 1700, 800, 18)

    def alive(g):
        if mo:
            tu_sang(lambda q: shaft(q, [(DX - 118, DY + 40), (DX + 118, DY + 20), (DX + 60, 960), (DX - 640, 1010)], '#ffe2a6', .20 + .015 * math.sin(g.t * .8)))(g)
            tu_sang(lambda q: bui(q, DX - 560, DX - 40, 420, 880, 60, '#fff0c8', .95, 2.2))(g)
        if den:
            ngon(g, 1700, 790, 34, 240, .85)

    def near(g):
        for x, y, r in ((-40, 1120, 120), (170, 1190, 130), (-180, 960, 110), (2080, 1130, 130), (2240, 960, 120)):
            cuon(g, x, y, r, truoc('#8a6a44'))

    b.layer(.55, room)
    b.layer(.62, dan_kho(door, y0=250, y1=910), live=True)
    b.layer(.82, stacks)
    b.layer(1., floor)
    b.layer(1., loose)
    b.layer(1.02, alive, live=True)
    b.layer(1.6, near, blur=12)
    if mo:
        b.light(DX, 470, 620, '#ffdf9e', .40)
    if den:
        b.light(1700, 780, 460, '#ffb45e', .34, flicker=.12)


# ================================================================ HC-BG-061
XAM_HONG, CHI = '#a8948b', '#7f868e'                                              # vữa xám hồng lộ đá, chì lợp mái


def nha_tho_hong(g, x, y, w, h, T, tren=34):
    """Nhà thờ Novgorod khoảng 1100 nhìn xa: khối thân vuông trát vữa xám hồng, đầu tường ba cuốn thoải, năm vòm chỏm thấp lợp chì (nhìn thấy ba), không dấu hiệu. (x, y) giữa chân, h tới đầu tường."""
    a, c, ch = x - w / 2, T(XAM_HONG), T(CHI)
    dinh = y - h - w * .10                                                        # đỉnh các cuốn đầu tường
    for u, s in ((-.31, .60), (.31, .60), (0., 1.)):                              # trống vòm và chỏm thấp, chỏm giữa cao hơn
        dx, dr = x + u * w, w * .145 * s
        dy = dinh - tren * (1.15 if s == 1. else .42)
        fill(g, R(dx - dr * .86, dy, dr * 1.72, y - h - dy + 6), [shade(c, .16), c, shade(c, -.30)], (dx - dr, 0), (dx + dr, 0))
        for q in (-.5, 0., .5):                                                  # ô sáng hẹp quanh trống vòm
            B(g, dx + q * dr - dr * .07, dy + tren * .22, dr * .14, tren * .42 * (.6 + .4 * s), T('#54494a'), k=0)
        fill(g, S([(dx - dr, dy + 2), (dx - dr * .95, dy - dr * .28), (dx - dr * .60, dy - dr * .60), (dx, dy - dr * .74), (dx + dr * .60, dy - dr * .60), (dx + dr * .95, dy - dr * .28), (dx + dr, dy + 2)]), [shade(ch, .24), ch, shade(ch, -.36)], (dx - dr, 0), (dx + dr, 0))
        for q in (-.5, 0., .5):                                                  # gờ tấm chì
            g.curve([(dx + q * dr * .5, dy - dr * .66), (dx + q * dr * 1.2, dy - dr * .36), (dx + q * dr * 1.5, dy)], max(.8, dr * .035), shade(ch, -.35), .5)
        g.line([(dx - dr * 1.05, dy + 2), (dx + dr * 1.05, dy + 2)], max(1.5, dr * .12), shade(ch, -.25))
    o = ((-.5, -.20), (-.20, .20), (.20, .5))                                     # ba khoang, khoang giữa rộng hơn
    def cuon_(u0, u1, k):
        return [(x + w * lerp(u0, u1, i / 12), y - h - w * .10 * k * math.sin(math.pi * i / 12) ** .7) for i in range(13)]
    dinh_ = [p for u0, u1 in o for p in cuon_(u0, u1, 1.)]
    than = L([(a, y)] + dinh_ + [(a + w, y)])
    fill(g, than, [shade(c, .20), c, shade(c, -.20)], (a, 0), (a + w, 0))
    rnd = g.rng('vữa hồng')
    with g.clip(than):
        for i in range(int(h / 6) + 6):                                          # hàng gạch mỏng xen đá hộc
            g.line([(a, y - i * 7), (a + w, y - i * 7)], 1.4, shade(c, rnd.choice((-.2, -.1, .18))), .32)
        for _ in range(30):                                                      # đá hộc xám lộ ra dưới vữa
            E(g, rnd.uniform(a, a + w), rnd.uniform(y - h, y), rnd.uniform(.02, .045) * w, rnd.uniform(2, 4), T(rnd.choice(('#8d8a86', '#b9a69c', '#94857e'))), .5)
    g.line(dinh_, max(1.6, w * .016), shade(ch, -.05))                             # diềm chì theo cuốn
    for u in (-.5, -.20, .20, .5):                                               # trụ dẹt
        g.line([(x + u * w, y), (x + u * w, y - h)], max(2, w * .024), shade(c, -.20), .8)
    for u0, u1 in o:
        cua_vom(g, x + w * (u0 + u1) / 2, y - h * .36, w * .075, h * .40, shade(c, -.14), T('#54494a'), vien=max(1.2, w * .010))


def nha_novgorod(g, x, y, w, h, c, key, cao, sang=None):
    """Nhà gỗ tròn đầu hồi, cửa sổ là lỗ khoét ngang một khúc gỗ có tấm ván sập nhỏ, không kính."""
    m, t = max(12, h / 9) * .5, y - h + w * .135
    with g.clip(L([(-600, -400), (2500, -400), (2500, t), (x + w + m, t), (x + w + m, y + 6), (x - m, y + 6), (x - m, t), (-600, t)])):       # thớ gỗ không tràn ra ngoài vách
        nha_go(g, x, y, w, h, c, key, cao, True, None)
    s = w * .15
    for i, u in enumerate((.26, .74)):
        cx, cy = x + w * u, y - h * .56
        with g.clip(R(cx - s * .68, cy - s * .74, s * 1.36, s * 1.50)):             # vách gỗ liền lại đúng hàng cũ
            go_tron(g, x, x + w, y - h, y, max(12, h / 9), c, key, 2)
        a, d = s * .50, s * .30
        fill(g, R(cx - a, cy - d, 2 * a, 2 * d), [mix(sang, '#fff6dc', .5), sang] if sang and i == 0 else ['#1e1a1c', '#332c2c'])
        g.line([(cx - a, cy + d), (cx + a, cy + d)], s * .07, shade(c, .25))
        v = shade(c, .10)
        q = [(cx - a * 1.08, cy - d * 1.15), (cx + a * 1.08, cy - d * 1.15), (cx + a * 1.16, cy - d * .02), (cx - a * 1.16, cy - d * .02)]
        soft(g, L([(px + s * .05, py + s * .10) for px, py in q]), '#140e10', .5, s * .06)
        fill(g, L(q), [shade(v, .30), v, shade(v, -.28)])                         # ván sập chống hé
        for k in (.36, .68):
            g.line([(lerp(q[0][0], q[1][0], k), q[0][1]), (lerp(q[3][0], q[2][0], k), q[3][1])], 2, shade(v, -.5), .7)
        g.line([(cx + a * .5, cy - d * .05), (cx + a * .5, cy + d)], s * .05, '#4a3626')       # que chống


@asset('HC-BG-061', 'Phố lát gỗ Novgorod mùa bùn', era='MED', basis='Novgorod khoảng năm 1100 theo các lớp phố khai quật: mặt đường lát thân cây xẻ đặt ngang trên dầm dọc, sân rào cọc, nhà gỗ tròn đầu hồi có diềm chạm, cửa sập nhỏ không kính; lũy đất dựng tường gỗ, nhà thờ đá trát vữa xám hồng có chỏm vòm thấp lợp chì, giản lược và không dấu hiệu', look='ww1_ben_cang')
def novgorod(b, mua=1., troi='sang', thap=True):
    """Nhìn ngang qua phố: mặt ván chạy hết khung, ba nhà gỗ tròn đầu hồi nhô cao thấp, ngõ bùn giữa nhà dẫn mắt tới vòm tháp xa. Mark: 'hien' trước hiên trái, 'ngo' đầu ngõ, 'cong' trước cổng rào.
    mua 0..1; troi: 'sang' | 'chieu' | 'dem'; thap: vòm nhà thờ, lũy đất và tường gỗ xa."""
    b.floor = 896
    b.mark('hien', 520)
    b.mark('ngo', 960)
    b.mark('cong', 1440)
    dem = troi == 'dem'

    def sky(g):
        g.vgrad(-500, -300, 2920, 960, ['#7a8896', '#a5b2ba', '#cdd3d0', '#dcdcd2'] if troi == 'sang' else ['#7f8aa8', '#d0a898', '#f0c89a', '#f3dcb8'] if troi == 'chieu' else ['#10182e', '#24345a', '#46587e', '#56688c'])
        may_dai(g, -500, -260, 2920, 420, '#6f7c8a' if not dem else '#2c3a5c', .6, 2.0, 3.6)
        may_dai(g, -500, 60, 2920, 340, '#e8ebe6' if not dem else '#5a6c94', .5, 2.2, 4.4)

    def far(g):
        T = (lambda c: mix(c, '#2c3c64', .55)) if dem else (lambda c: mix(c, '#c4ccce', .34))
        nui(g, 640, 40, T('#7a8a84'), 'rừng xa', .008, T('#a5b0a8'), 760)
        for i in range(60):
            x = -480 + i * 50
            Q(g, [(x - 13, 650), (x, 588 - (i * 37 % 34)), (x + 13, 650)], T('#6a7c78'))
        if thap:
            nha_tho_hong(g, 976, 650, 250, 150, T, 44)
            go_ = T('#8a6a4c')
            go_tron(g, 566, 1414, 578, 640, 11, go_, 'tường lũy phố', 0, R(566, 570, 848, 80))           # tường gỗ trên lũy
            for i in range(53):
                x = 566 + i * 16
                Q(g, [(x, 579), (x + 8, 566), (x + 16, 579)], go_)
            for x in (600, 1372):                                                 # vọng lâu gỗ
                go_tron(g, x - 36, x + 36, 512, 640, 12, T('#7d5f44'), f'lâu phố{x}', 0, R(x - 36, 500, 72, 150))
                Q(g, [(x - 50, 516), (x, 452), (x + 50, 516)], T('#5e5148'))
                B(g, x - 11, 536, 22, 16, T('#332c2c'))
            fill(g, S([(470, 700), (540, 648), (620, 630), (980, 626), (1360, 630), (1440, 648), (1520, 700)]), [T('#9a9272'), T('#766c50')], (0, 626), (0, 700))
            rnd = g.rng('lũy đất phố')
            for _ in range(40):                                                   # cỏ úa, vệt đất lở trên mái lũy
                x, y = rnd.uniform(560, 1430), rnd.uniform(642, 684)
                g.line([(x, y), (x + rnd.uniform(-8, 8), y + rnd.uniform(6, 18))], rnd.uniform(1.5, 4), T(rnd.choice(('#6d6448', '#b3a982', '#7d5f44'))), .5)
        fill(g, R(-500, 680, 2920, 260), [T('#8f8470'), T('#6d5f4c')])
        if dem:
            nhuom(g, a=.2)

    def lane(g):
        """Ngõ giữa hai nhà: bùn, rào cọc hai bên, vệt lát gỗ nhỏ."""
        fill(g, L([(840, 700), (1130, 700), (1290, 900), (690, 900)]), ['#96754e', '#6d4c30'])
        for i in range(9):
            v = (i / 8) ** 1.6
            y = lerp(706, 880, v)
            w = lerp(36, 116, v)
            fill(g, R(985 - w, y, 2 * w, lerp(5, 19, v), 3), ['#b39670', '#7a6248'])
        for sg in (-1, 1):
            for i in range(11):
                v = (i / 10) ** 1.4
                x, y = 985 + sg * lerp(150, 330, v), lerp(706, 888, v)
                h = lerp(60, 190, v)
                w = lerp(8, 26, v)
                fill(g, L([(x - w / 2, y), (x - w / 2, y - h), (x, y - h - w), (x + w / 2, y - h), (x + w / 2, y)]), ['#a08a70', '#5e4c3c'])
        mat_nuoc(g, 800, 862, ['#a5b0b4', '#7a8488'], 'vũng ngõ', 860, 1100, 10, '#e8eeee', .5, path=S([(880, 838), (930, 816), (1050, 820), (1092, 842), (1010, 862), (910, 858)]))
        if dem:
            nhuom(g, a=.5)

    def houses(g):
        sang = '#ffc46a'
        nha_novgorod(g, 130, 866, 470, 330, '#a8753f', 'nhà trái', 250, sang)
        go_tron(g, -480, 118, 560, 866, 38, '#8f6438', 'nhà rìa', 2)
        for i in range(11):                                                      # mái dốc ngang nhà rìa
            fill(g, L([(-520, 560 - i * 22), (150 - i * 14, 560 - i * 22), (146 - i * 14, 584 - i * 22), (-520, 584 - i * 22)]), [shade('#7a6a58', .12 - .02 * i), shade('#5a4c40', 0)])
        nha_novgorod(g, 1280, 870, 420, 280, '#9c6a3c', 'nhà phải', 214, sang if dem else None)
        nha_novgorod(g, 1790, 878, 560, 400, '#925f36', 'nhà phải lớn', 300, sang if dem else None)
        # hiên cột và bậc ở nhà trái
        fill(g, L([(270, 866), (462, 866), (486, 890), (246, 890)]), ['#a88c68', '#6d5640'])
        if dem:
            nhuom(g, a=.52)
        for x, y in ((252, 682), (252, 682)):
            warm(g, x, y, 260 if dem else 150, sang, .45 if dem else .26)
        if dem:
            warm(g, 1390, 712, 240, sang, .45)
        for x, y, w, h in ((130, 866, 470, 330),) + (((1280, 870, 420, 280), (1790, 878, 560, 400)) if dem else ()):       # khe cửa sập lọt ánh đèn
            cx, cy, a, d = x + w * .26, y - h * .56, w * .075, w * .045
            fill(g, R(cx - a, cy, 2 * a, d), ['#ffd98c', '#fff3cc'])
            g.line([(cx + a * .5, cy), (cx + a * .5, cy + d)], w * .0075, '#4a3626')
            g.glow(cx, cy + d * .6, w * .16, sang, .5)

    def road(g):
        """Mặt đường: thân cây xẻ đặt ngang, chụm về xa; hai mép bùn và vũng nước."""
        fill(g, R(-500, 850, 2920, 560), ['#6d4c30', '#523822'])
        tex(g, R(-500, 850, 2920, 560), 'dat', 1., .5, 'Overlay')
        rnd = g.rng('ván phố')
        y0, y1, vx, vy = 866, 1086, 960, 560
        def X(x, y):
            return vx + (x - vx) * (y - vy) / (900 - vy)
        x = -1000
        while x < 2920:
            w = rnd.uniform(36, 56)
            a, d = rnd.uniform(-5, 6), rnd.uniform(-12, 12)
            c = shade('#b08a5c', rnd.uniform(-.22, .12))
            q = [(X(x, y0 + a), y0 + a), (X(x + w - 4, y0 + a), y0 + a), (X(x + w - 4, y1 + d), y1 + d), (X(x, y1 + d), y1 + d)]
            fill(g, L(q), [shade(c, .26), c, shade(c, -.36)], q[0], q[1])
            for k in (.3, .62):
                g.line([(lerp(q[0][0], q[1][0], k), q[0][1]), (lerp(q[3][0], q[2][0], k), q[3][1])], 2, shade(c, -.4), .4)
            fill(g, L([q[3], q[2], (q[2][0], q[2][1] + 20), (q[3][0], q[3][1] + 20)]), [shade(c, -.2), shade(c, -.6)])
            if rnd.random() < .16:                                               # bùn trồi qua khe
                yy = rnd.uniform(880, 1060)
                fill(g, S([(X(x + w, yy) - 26, yy), (X(x + w, yy), yy - 8), (X(x + w, yy) + 30, yy + 2), (X(x + w, yy), yy + 12)]), ['#6d4a2c', '#4a321e'])
            x += w
        for i, (x, y, r) in enumerate(((300, 962, 120), (1120, 1010, 150), (1660, 948, 110), (760, 930, 64))):
            fill(g, S([(x - r, y), (x - r * .4, y - r * .11), (x + r * .5, y - r * .09), (x + r, y + 2), (x + r * .3, y + r * .10), (x - r * .5, y + r * .09)]), [('#c4d0d6', .75), ('#8fa0aa', .75)] if not dem else [('#6d84b4', .7), ('#46588a', .7)])
        if dem:
            nhuom(g, a=.34)
            pool(g, 300, 930, 300, 40, '#ffc46a', .4)
        fade_top(g, 850, 864)

    def props(g):
        contact(g, 1560, 900, 120, 10, .45)
        chum(g, 1520, 900, 96, '#8a6a48', .9, trong='#a5b4bc')
        for i in range(3):
            g.c.drawArc(skia.Rect.MakeXYWH(1478, 828 + i * 26, 84, 16), 0, 180, False, g.stroke_paint('#4a3a2c', 4))
        go_tron(g, 1600, 1720, 842, 900, 29, '#94785a', 'củi', 0)
        contact(g, 100, 898, 160, 10, .4)
        fill(g, S([(-10, 898), (20, 850), (120, 836), (200, 852), (220, 898)]), ['#a89474', '#6d5a44'])      # đống vỏ bạch dương
        for i in range(12):
            g.curve([(10 + i * 17, 892 - (i % 4) * 11), (26 + i * 17, 884 - (i % 4) * 11), (44 + i * 16, 892 - (i % 4) * 11)], 7, '#e6dcc8' if i % 2 else '#c9b598')
        if dem:
            nhuom(g, a=.45)

    def alive(g):
        smoke(g, 366, 292, 260, 46, '#f0f2f0' if not dem else '#8f9cc0', .34, 9, .06, key='khói phố', wind=150)
        if mua > 0:
            rem_mua(g, 120, 612, 566, 866, '#e2ecf3', .26 * mua, 20, 'mái trái')
            hat_mua(g, int(150 * mua), c='#eef4f8', a=.40)
            giot(g, -100, 2000, 876, 1070, int(26 * mua))

    def near(g):
        go_tron(g, -520, 60, 700, 1420, 90, truoc('#5e4a38'), 'gỗ gần', 2)
        fill(g, L([(1960, 1420), (1960, 640), (2010, 570), (2060, 640), (2060, 1420)]), [truoc('#6d5640'), truoc('#4a3a2c')])
        fill(g, L([(2080, 1420), (2080, 610), (2130, 540), (2180, 610), (2180, 1420)]), [truoc('#6d5640'), truoc('#4a3a2c')])

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.22, dan_kho(far, y1=900), live=True)
    b.layer(.55, lane)
    b.layer(.72, houses)
    b.layer(1., road)
    b.layer(1., props)
    b.layer(1.03, alive, live=True)
    b.layer(1.6, near, blur=12)
    b.light(252, 690, 380, '#ffc46a', .34 if dem else .16, depth=.72, flicker=.06)


# ================================================================ HC-BG-062
@asset('HC-BG-062', 'Bến sông Volkhov ngày băng vỡ', era='MED', basis='bến sông Volkhov, Novgorod khoảng năm 1100: thuyền ván chồng mép, cầu gỗ, lũy thành đất đắp dựng tường gỗ bên kia sông, băng tan cuối tháng ba; thành và nhà thờ vữa xám hồng, chỏm vòm thấp lợp chì, giản lược và không dấu hiệu', look='trung_tinh')
def ben_volkhov(b, bang=1., troi='trua'):
    """Nhìn rộng qua sông: băng trắng trôi trên nước xanh thẫm, thành gỗ bờ xa, thuyền lớn buộc bên phải, cầu ván chạy ngang dưới chân. Mark: 'cau' trái, 'giua', 'thuyen' cạnh thuyền.
    bang 0..1: lượng băng; troi: 'trua' | 'dem'."""
    b.floor = 898
    b.mark('cau', 500)
    b.mark('giua', 940)
    b.mark('thuyen', 1400)
    dem = troi == 'dem'

    def sky(g):
        g.vgrad(-500, -300, 2920, 820, ['#6fa5cc', '#a5cbdc', '#dfe9e4', '#f0efe0'] if not dem else ['#0f1836', '#22386a', '#4a6698', '#6d86b0'])
        if dem:
            stars(g, -500, 2420, -280, 380, 260, a=1.)
            trang(g, 560, 120, 40)
        else:
            may_dai(g, -500, 160, 2920, 260, '#ffffff', .7, 2., 4.4)
            for x, y, w in ((300, 120, 150), (1180, 60, 200), (1760, 190, 140)):
                may_dun(g, x, y, w, w * .26, key='volkhov')

    def far(g):
        """Bờ xa: rừng, lũy đất dựng tường gỗ có vọng lâu, nhà thờ xám hồng chỏm thấp; còn vệt tuyết."""
        T = (lambda c: mix(c, '#22386a', .55)) if dem else (lambda c: mix(c, '#c4d4d8', .18))
        rnd = g.rng('bờ volkhov')
        for x in range(-500, 2440, 26):
            h = rnd.uniform(36, 78)
            Q(g, [(x - 15, 452), (x, 440 - h), (x + 15, 452)], T(shade('#54706a', rnd.uniform(-.1, .16))))
        fill(g, S([(-520, 470), (-200, 440), (380, 432), (520, 372), (1240, 366), (1400, 428), (1900, 440), (2440, 452), (2440, 500), (-520, 500)]), [T('#a5a07c'), T('#80785a')], (0, 366), (0, 490))
        for i in range(26):
            x = rnd.uniform(-400, 2300)
            E(g, x, rnd.uniform(446, 474), rnd.uniform(26, 90), rnd.uniform(2, 5), T('#f3f7f8'), .9)
        nha_tho_hong(g, 902, 330, 140, 82, T, 24)
        go_tron(g, 530, 1236, 312, 370, 9, T('#93755a'), 'tường lũy', 0, R(530, 300, 706, 80))
        for i in range(48):
            Q(g, [(530 + i * 15, 313), (537 + i * 15, 303), (544 + i * 15, 313)], T('#93755a'))
        for x, w, h in ((520, 60, 100), (770, 54, 88), (1010, 54, 88), (1226, 62, 104)):
            go_tron(g, x - w / 2, x + w / 2, 372 - h, 372, 10, T('#86684c'), f'lâu{x}', 0, R(x - w / 2, 360 - h, w, h + 20))
            Q(g, [(x - w * .68, 374 - h), (x, 336 - h), (x + w * .68, 374 - h)], T('#5e5148'))
            B(g, x - 8, 392 - h, 16, 13, T('#2f2a2c'))
        for x in (60, 170, 300, 1500, 1660, 1830, 2010):                         # nhà gỗ ven bờ
            B(g, x, 424, 70, 34, T('#8a6c50'), k=.2)
            Q(g, [(x - 8, 426), (x + 35, 390), (x + 78, 426)], T('#6a5a4c'))

    NUOC = ['#7fa5b8', '#5a8aa4', '#3f7290', '#2f5c78'] if not dem else ['#52699a', '#38507e', '#263a62', '#1c2c4c']

    def river(g):
        mat_nuoc(g, 478, 900, NUOC, 'volkhov', n=150, c='#cfe4ea', a=.4)
        B(g, -500, 474, 2920, 7, '#5e6a5c' if not dem else '#1c2844')
        soi_bong(g, lambda q: q.c.drawRect(skia.Rect.MakeXYWH(520, 300, 720, 176), q.paint('#4a4a44')), 480, .18, 400, 1400, 130, 6)
        lap_lanh(g, 200, 1000, 500, 800, a=.8, n=40, key='nắng sông')

    def floes(g):
        """Băng trôi chậm sang phải, to dần về gần."""
        n = int(34 * bang)
        for i in range(n):
            r = g.rng(f'trôi{i}')
            v = (i + .5) / max(1, n)
            v = v ** 1.25
            y = lerp(496, 850, v)
            k = lerp(.16, 1.0, v)
            x = (r.uniform(-600, 2500) + g.t * 13 * k + 600) % 3100 - 600
            bob = 1.6 * k * math.sin(g.t * .9 + i)
            tang_bang(g, x, y + bob, r.uniform(110, 230) * k, r.uniform(24, 40) * k, '#f6fafb' if not dem else '#a5b8dc', '#7fa9bc' if not dem else '#41588a', i, .34)

    def boats(g):
        """Bãi trái có thuyền kéo lên và người; thuyền lớn buộc bên phải."""
        fill(g, S([(-520, 640), (-100, 650), (240, 700), (420, 780), (470, 880), (-520, 900)]), ['#a08c68', '#6d5c44'])
        for x, y, rx in ((-100, 690, 120), (160, 760, 90), (330, 820, 60), (-300, 780, 130)):
            fill(g, S([(x - rx, y), (x - rx * .3, y - 9), (x + rx * .6, y - 6), (x + rx, y + 3), (x, y + 8)]), ['#fbfdfd', '#c4d6de'])
        thuyen_go(g, 60, 742, 330, 60, '#8a6a48', 'kéo1', 1)
        for x in (-60, 160):
            g.line([(x, 746), (x + 14, 690)], 7, '#5e4a36')
        for i, (x, y, h, v) in enumerate(((262, 742, 92, 'vac'), (330, 790, 104, None), (200, 790, 108, 'vac'), (384, 836, 112, 'ngoi'))):
            bong_nguoi(g, x, y, h, dan(g, i), f'vk{i}', '#c49a78', viec=v, f=1 if i % 2 else -1)
        if dem:
            nhuom(g, a=.5)

    def big(g):
        dy = 3 * math.sin(g.t * .8)
        thuyen_go(g, 1790, 868 + dy, 700, 124, '#94683f' if not dem else '#4a4460', 'lớn', -1, 720, '#e6d8b8' if not dem else '#7f86a8')
        for i in range(6):                                                       # hàng ghế và tấm chắn tròn trơn
            x = 1590 + i * 74
            E(g, x, 770 + dy - 6 * math.sin(i * .6), 26, 26, ('#a5503c', '#c9a25c', '#4f6f7a')[i % 3] if not dem else '#4a5278')
            E(g, x, 770 + dy - 6 * math.sin(i * .6), 7, 7, '#d6cdb8' if not dem else '#7f86a8')

    def pier(g):
        """Cầu ván dọc theo khung, cọc buộc, dây neo."""
        for x in range(-420, 2440, 330):
            g.line([(x, 940), (x, 1100)], 34, '#4a3a2c')
        fill(g, R(-500, 868, 2920, 88), ['#b39468', '#9a7a52'])
        planks_h(g, -500, 2420, 868, 956, 22, '#a98a62', 'cầu ván')
        B(g, -500, 954, 2920, 26, '#6d5238', k=.35)
        fill(g, R(-500, 978, 2920, 420), ['#24485a', '#142833'])
        rnd = g.rng('nước dưới cầu')
        for _ in range(70):
            x, y, w = rnd.uniform(-480, 2300), rnd.uniform(990, 1090), rnd.uniform(40, 170)
            g.curve([(x, y), (x + w / 2, y + rnd.uniform(-3, 3)), (x + w, y)], rnd.uniform(1.5, 4), rnd.choice(('#5f8ba0', '#3f6a80', '#a5c4d0')), .6)
        for i, x in enumerate((-60, 640, 1180, 1880)):
            tang_bang(g, x, 1034 + (i % 2) * 14, 130, 20, '#dfeaee', '#5f8a9c', f'dưới{i}', .4)
        for x, y in ((90, 6), (700, 0), (1240, 4), (1500, 0)):
            fill(g, S([(x - 90, 934 + y), (x - 30, 922 + y), (x + 60, 924 + y), (x + 96, 938 + y), (x, 946 + y)]), [('#eef5f7', .8), ('#c4d6de', .8)])
        for x in (1480, 330):
            contact(g, x, 902, 40, 8, .5)
            fill(g, L([(x - 20, 904), (x - 18, 796), (x + 18, 796), (x + 20, 904)]), ['#94744e', '#5a4430'], (x - 20, 0), (x + 20, 0))
            E(g, x, 796, 18, 6, '#c4a578')
            for k in range(4):
                g.curve([(x - 21, 836 + k * 8), (x, 842 + k * 8), (x + 21, 836 + k * 8)], 6, '#cdb98c')
        rope(g, (1500, 848), (1500 + 110, 800), 6, '#cdb98c', 20)
        if dem:
            nhuom(g, a=.42)

    def goods(g):
        contact(g, 150, 902, 220, 12, .45)
        bao(g, 20, 902, 120, 84, '#c4b08c')
        bao(g, 140, 902, 120, 78, '#b39c78')
        bao(g, 84, 836, 116, 70, '#cdbb98')
        go_tron(g, 214, 300, 850, 902, 26, '#8f7050', 'thùng gỗ', 0)
        contact(g, 1700, 904, 130, 10, .45)
        chum(g, 1650, 904, 92, '#8f6c48', .9)
        chum(g, 1752, 906, 98, '#86643f', .9)
        if dem:
            nhuom(g, a=.42)

    def near(g):
        g.line([(-370, 1420), (-340, 520)], 74, truoc('#5e4a36'))                  # cọc buộc nép mép trái, dây chùng thấp hơn thân người ở 'cau'
        g.curve([(-346, 900), (-160, 1000), (240, 1052), (660, 1110), (980, 1420)], 16, truoc('#a5916a'))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.20, dan_kho(far, y1=520), live=True)
    b.layer(.40, river, live=True)
    b.layer(.62, floes, live=True)
    b.layer(.72, boats)
    b.layer(.90, tu_sang(big), live=True)
    b.layer(1., pier)
    b.layer(1., goods)
    b.layer(1.6, near, blur=12)


# ================================================================ HC-BG-063
@asset('HC-BG-063', 'Nhà Thánh Giles: nhà nguyện đá lửa, nhà rạ và vườn bắp cải', era='MED', basis='nhà nuôi người bệnh ngoài thị trấn miền nam nước Anh khoảng năm 1315: nhà nguyện nhỏ xây đá lửa có gác chuông trơn, nhà dài khung gỗ mái rạ, vườn rau và rào cành đan có cổng; bố cục dựng theo suy đoán', look='cq_ngay_gio')
def nha_giles(b, troi='he', chuong=True):
    """Khu nhà nhỏ trên đồi thoải: nhà nguyện trái, nhà rạ dài phải, luống bắp cải chụm về phía cửa, rào đan chạy trước có cổng mở. Diễn trên lối đi ngoài rào. Mark: 'rao' trái, 'cong' trước cổng, 'da' cạnh tảng đá phải.
    troi: 'he' | 'suong' | 'mua' | 'tuyet' | 'dem'."""
    b.floor = 896
    b.mark('rao', 480)
    b.mark('cong', 980)
    b.mark('da', 1450)
    tuyet, mua_, dem = troi == 'tuyet', troi == 'mua', troi == 'dem'
    CO = '#e6edf2' if tuyet else '#9aa85a'

    def sky(g):
        q = dict(he=['#5fa5cc', '#a5d0dc', '#eaf0dc'], suong=['#b4c0c8', '#dcd8cc', '#f6ead0'], mua=['#6d7a88', '#98a5ae', '#bcc4c4'], tuyet=['#98a5b4', '#c4ccd4', '#e2e4e4'], dem=['#0f1838', '#263c6c', '#56709c'])[troi]
        g.vgrad(-500, -300, 2920, 920, q)
        if dem:
            stars(g, -500, 2420, -280, 480, 260, a=1.)
            trang(g, 1240, 130, 36)
        elif troi == 'he':
            for x, y, w in ((420, 40, 170), (1240, 110, 210), (1800, 20, 150), (-100, 160, 160)):
                may_dun(g, x, y, w, w * .3, key='giles')
        else:
            may_dai(g, -500, -260, 2920, 640, '#5e6a78' if mua_ else '#ffffff', .55, 2., 3.6)

    def far(g):
        T = (lambda c: mix(c, '#1f3058', .76)) if dem else (lambda c: mix(c, '#c4ccce', .45)) if troi != 'he' else (lambda c: c)
        nui(g, 560, 70, T('#8fa590' if not tuyet else '#cdd6dc'), 'đồi xa', .0032, T('#b4c09a' if not tuyet else '#e6ebee'), 660)
        nui(g, 620, 60, T('#98aa6a' if not tuyet else '#d6dde2'), 'đồi gần', .004, T('#b0b878' if not tuyet else '#eef1f3'), 900)
        rnd = g.rng('bờ giậu')
        for y, x0, x1 in ((580, 900, 2000), (612, -400, 900), (640, 1000, 2400)):
            for x in np.arange(x0, x1, 18):
                E(g, x, y + 10 * math.sin(x * .006), rnd.uniform(10, 18), rnd.uniform(6, 13), T(shade('#5f7a48' if not tuyet else '#8f9a98', rnd.uniform(-.15, .2))))
        for x, y, r in ((1080, 560, 32), (1130, 566, 26), (30, 590, 34), (1980, 610, 40)):
            foliage(g, x, y, r, r * .8, T('#6a8450' if not tuyet else '#a5b0b0'), f'c{x}', 40, 10)
        for i, x in enumerate((1240, 1268, 1290, 1330)):                         # thị trấn xa: mái và tháp
            B(g, x, 556 - (i % 2) * 5, 26, 20, T('#b09a84'))
            Q(g, [(x - 4, 557 - (i % 2) * 5), (x + 13, 542), (x + 30, 557 - (i % 2) * 5)], T('#8a5f4c'))
        B(g, 1306, 520, 16, 54, T('#a5988a'))
        Q(g, [(1303, 522), (1314, 484), (1325, 522)], T('#7a7a80'))

    def chapel(g):
        """Nhà nguyện: tường đá lửa góc đá trắng, cửa vòm nhọn, gác chuông nhỏ, mái ngói gỗ."""
        x0, x1, y0, y1 = 200, 620, 560, 806
        p = R(x0, y0, x1 - x0, y1 - y0)
        rubble(g, x0, x1, y0, y1, '#8f8f8c', 24, 'đá lửa', p, -.3)
        rnd = g.rng('đá lửa trắng')
        for _ in range(120):
            E(g, rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(3, 8), rnd.uniform(2, 5), rnd.choice(('#dcd8cc', '#5a5c62', '#c4bfb0')), .8)
        for x in (x0, x1 - 26):
            for j in range(9):
                B(g, x - (4 if j % 2 else 0) + (0 if x == x0 else -8 + (j % 2) * 8), y0 + j * 28, 34 if j % 2 else 26, 26, '#dcd4c0', k=.2)
        mai_nhin_ngang(g, x0 - 24, x1 + 24, 402, y0 + 8, 66, '#7a6a5c', 'mái gỗ', 8, 34)
        if tuyet:
            e = smooth_top([(196, 520), (260, 536), (330, 506), (410, 530), (500, 510), (560, 534), (625, 518)])
            fill(g, L([(242, 396), (578, 396)] + e[::-1]), ['#ffffff', '#d6e0ea'])
        bx = 300                                                                 # gác chuông
        B(g, bx - 34, 322, 68, 92, '#c9bfa8', k=.22)
        cua_vom(g, bx, 398, 40, 62, '#a59a84', '#2c2a30', True, 5)
        if chuong:
            fill(g, S([(bx - 13, 386), (bx - 9, 362), (bx, 356), (bx + 9, 362), (bx + 13, 386)]), ['#c9a25c', '#7a5a30'])
        Q(g, [(bx - 46, 324), (bx, 258), (bx + 46, 324)], '#6d6058', k=.2)
        g.line([(bx, 262), (bx, 236)], 5, '#4a4644')
        cua_vom(g, 396, 806, 82, 170, '#dcd4c0', '#4a3224', True, 12)
        planks_v(g, 358, 434, 660, 806, 16, '#6d4a30', 'cửa nguyện', path=L(cua_vom(g, 396, 806, 76, 162, '#dcd4c0', '#4a3224', True, 0)))
        for x in (270, 530):
            cua_vom(g, x, 720, 34, 104, '#dcd4c0', '#ffd98a' if dem else '#4a5a68', True, 7)
            g.line([(x, 720), (x, 622)], 3, '#a59a84')
        if dem:
            nhuom(g)
            for x in (270, 530):
                warm(g, x, 680, 150, '#ffc46a', .6)

    def hall(g):
        """Nhà dài khung gỗ mái rạ, ống khói đất, cửa mở hắt ấm."""
        x0, x1, y1 = 1090, 1880, 812
        fill(g, R(x0, 640, x1 - x0, y1 - 640), ['#efe2c4', '#cdb892'])
        tex(g, R(x0, 640, x1 - x0, y1 - 640), 'min', 1.4, .2, 'Overlay')
        for x in np.linspace(x0, x1, 9):
            g.line([(x, 640), (x, y1)], 15, '#5e4634', cap='butt')
        g.line([(x0, 728), (x1, 728)], 12, '#5e4634', cap='butt')
        g.line([(x0, y1 - 8), (x1, y1 - 8)], 18, '#5e4634', cap='butt')
        for i in (0, 3, 7):
            a = lerp(x0, x1, i / 8)
            g.line([(a, 640), (a + 98, 728)], 11, '#6a503c', cap='butt')
        for x in (1238, 1536, 1734):
            B(g, x - 30, 664, 60, 50, '#ffcf7a' if dem else '#3a3432', k=.2)
            g.line([(x, 664), (x, 714)], 5, '#5e4634')
        cua_vom(g, 1386, y1, 78, 142, '#5e4634', '#e2a85c' if troi != 'he' else '#4a3426', vien=12)
        B(g, 1642, 440, 50, 60, '#8a6c4c', k=.25)
        Q(g, [(1628, 444), (1667, 408), (1706, 444)], '#b89a5c', k=.2)
        mai_tranh(g, x0 - 46, x1 + 46, 652, 470, 76, '#c4a562' if not mua_ else '#94804f', 'rạ giles', 10)
        if tuyet:
            fill(g, S([(1050, 640), (1130, 486), (1180, 462), (1484, 452), (1800, 462), (1850, 490), (1920, 640), (1830, 560), (1484, 540), (1130, 566)]), ['#ffffff', '#d6e0ea'])
        if dem:
            nhuom(g)
            warm(g, 1386, 760, 260, '#ffb45e', .6)
            warm(g, 1238, 690, 150, '#ffb45e', .5)

    def garden(g):
        """Luống bắp cải chụm về phía nhà."""
        p = S([(-520, 776), (0, 770), (700, 784), (1400, 776), (2440, 792), (2440, 940), (-520, 940)])
        fill(g, p, [CO, shade(CO, -.18)])
        tex(g, p, 'dat', 1., .16, 'Overlay')
        fill(g, L([(700, 806), (1060, 806), (1120, 900), (560, 900)]), ['#a5855c', '#8a6a48'] if not tuyet else ['#dfe6ea', '#c9d3da'])
        rnd = g.rng('bắp cải')
        for y, k in ((800, .55), (820, .70), (846, .92)):
            for i in range(-13, 34):
                x = 880 + (i - 9) * 96 * k
                if 620 < x < 1140 + 40 * k or x < 100:
                    continue
                r = 27 * k
                E(g, x, y + r * .3, r * 1.3, r * .4, '#5e4a34', .6)
                for a in range(6):
                    E(g, x + r * .72 * math.cos(a * 1.05), y - r * .3 + r * .38 * math.sin(a * 1.05), r * .62, r * .42, shade('#7f9a68', rnd.uniform(-.2, .16)))
                E(g, x, y - r * .52, r * .62, r * .54, '#b4c890')
                E(g, x - r * .14, y - r * .66, r * .30, r * .22, '#d6e2b4', .8)
                if tuyet:
                    E(g, x, y - r * .72, r * .6, r * .26, '#ffffff')
        if dem:
            nhuom(g, '#1f3058', .60)

    def fence(g):
        """Rào cành đan trước vườn, cổng gỗ mở, đèn treo cọc cổng."""
        rao_dan(g, -500, 770, 880, 74, '#93754e', 'rào trái')
        rao_dan(g, 1150, 2440, 882, 74, '#8f704a', 'rào phải')
        for x in (790, 1130):
            fill(g, L([(x - 13, 890), (x - 12, 700), (x + 12, 700), (x + 13, 890)]), ['#8f6f4c', '#5e4630'], (x - 13, 0), (x + 13, 0))
            E(g, x, 698, 15, 6, '#b89668')
        for k in range(5):                                                       # cánh cổng mở hé về trái
            g.line([(700 + k * 18, 884 - k * 1.5), (700 + k * 18, 786 - k * 2)], 11, '#a5835a', cap='butt')
        g.line([(694, 812), (786, 802)], 10, '#7a5c3e')
        g.line([(694, 862), (786, 862)], 10, '#7a5c3e')
        g.line([(1130, 714), (1176, 706)], 7, '#5e4630')
        if tuyet:
            for a, d in ((-500, 770), (1150, 2440)):
                snow_line(g, [(a, 808), (d, 808)], 11)
        if dem:
            nhuom(g)

    def road(g):
        ground(g, 866, '#b59468' if not tuyet else '#e6ecf0', pebbles=60, a=.24)
        fill(g, S([(-520, 900), (500, 892), (1300, 898), (2440, 890), (2440, 1010), (1300, 1040), (400, 1020), (-520, 1030)]), [('#cdb084', .7), ('#a5865c', .5)] if not tuyet else [('#cfd9e0', .8), ('#b4c2cc', .5)])
        for i in range(5):                                                       # năm vạch sỏi cách đều, khoảng năm bước
            for k in range(7):
                E(g, 1010 + i * 120 + k * 3, 922 + k * 11, 6, 3.5, '#f0e6d0' if not tuyet else '#8f9ca8', .85)
        if mua_:
            for x, y, r in ((420, 960, 130), (1240, 990, 160), (800, 926, 80)):
                E(g, x, y, r, r * .10, '#b4c4cc', .75)
        if dem:
            nhuom(g, '#1f3058', .54)
            pool(g, 1000, 910, 380, 40, '#ffb45e', .4)
        fade_top(g, 862, 876)

    def stone(g):
        contact(g, 1700, 902, 170, 12, .45)
        fill(g, S([(1560, 904), (1552, 846), (1600, 812), (1700, 800), (1800, 816), (1846, 856), (1840, 904)]), ['#b8b0a0', '#7f786c'])
        tex(g, S([(1560, 904), (1552, 846), (1600, 812), (1700, 800), (1800, 816), (1846, 856), (1840, 904)]), 'dat', 1., .4, 'Overlay')
        g.curve([(1590, 822), (1700, 810), (1800, 826)], 6, '#e2dccc', .7)
        if tuyet:
            fill(g, S([(1562, 842), (1604, 806), (1700, 790), (1800, 808), (1842, 850), (1790, 830), (1700, 816), (1610, 830)]), ['#ffffff', '#dbe4ec'])
        grass(g, 1540, 1870, 906, 26, '#7a8f4a' if not tuyet else '#a59a78', 'cỏ đá', 60)
        grass(g, 0, 360, 902, 34, '#7a8f4a' if not tuyet else '#a59a78', 'cỏ trái', 80)
        if dem:
            nhuom(g)

    def alive(g):
        smoke(g, 1667, 420, 330, 30, '#fffaf0' if not dem else '#a5b4d4', .46, 9, .06, key='khói giles', wind=-110 if troi != 'mua' else -40)
        if mua_:
            hat_mua(g, 170, a=.42)
            giot(g, -100, 2000, 890, 1060, 26)
        if tuyet:
            tu_sang(lambda q: tuyet_roi(q, 110))(g)
        if troi == 'suong':
            drift(g, 760, 150, '#f3ece0', .5, 6, 10., 'sương giles', 520)
        if troi == 'he':
            for i in range(5):                                                   # bướm trên luống rau
                a = g.t * (.5 + i * .07) + i * 2
                x, y = 1300 + i * 110 + 40 * math.sin(a), 770 + 22 * math.sin(a * 1.7)
                w = 6 * abs(math.sin(g.t * 9 + i))
                E(g, x - w * .6, y, w, 5, '#fdf6e0')
                E(g, x + w * .6, y, w, 5, '#fdf6e0')

    def near(g):
        if tuyet:
            fill(g, S([(-520, 1420), (-520, 1080), (0, 1130), (500, 1420)]), ['#ffffff', '#c4d2de'])
        c = truoc('#25304a' if dem else '#5a7038' if not tuyet else '#6d6a60')
        for i in range(26):
            x = -420 + i * 26
            g.curve([(x, 1420), (x + 20, 1180), (x + 60 * math.sin(i), 1010 - 60 * (i % 3))], 14, shade(c, .2 * math.sin(i)))
        foliage(g, 2100, -60, 420, 260, truoc('#2a3850' if dem else '#5f7a40' if not tuyet else '#8f9a98'), 'tán gần', 120, 50)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.22, dan_kho(far, y1=900), live=True)
    b.layer(.70, chapel)
    b.layer(.71, hall)
    b.layer(.72, alive, live=True)
    b.layer(.80, garden)
    b.layer(.94, fence)
    b.layer(1., road)
    b.layer(1., stone)
    if tuyet or mua_:
        b.layer(1.04, lambda g: tu_sang(lambda q: tuyet_roi(q, 70, r=5))(g) if tuyet else hat_mua(g, 80, dai=70, key='mưa gần'), live=True)
    b.layer(1.6, near, blur=12)
    if dem:
        b.light(1386, 760, 420, '#ffb45e', .36, depth=.71, flicker=.08)


# ================================================================ HC-BG-064
@asset('HC-BG-064', 'Cổng thị trấn ngày phiên chợ, con đường ở giữa', era='MED', basis='thị trấn có tường nhỏ ở miền nam nước Anh khoảng năm 1315: cổng hai tháp tròn, đường đất, sạp chợ mái vải, tảng đá mốc ranh; tường và cổng dựng khái quát, cờ vải trơn không hiệu', look='med_lang_chieu')
def cong_tran(b, cho=True, vach=True, troi='sang'):
    """Ngoài tường thị trấn: cổng hai tháp lệch trái, đường uốn từ vòm cổng ra tới tiền cảnh, sạp chợ xếp dọc tường phải, tảng đá mốc với hàng đá năm bước. Mark: 'cong' gần cổng, 'giua' trên đường, 'da' cạnh tảng đá.
    cho: có phiên; vach: hàng đá đếm bước; troi: 'sang' | 'thu' | 'suong'."""
    b.floor = 896
    b.mark('cong', 520)
    b.mark('giua', 960)
    b.mark('da', 1420)
    DA = '#c9b594'

    def sky(g):
        g.vgrad(-500, -300, 2920, 960, dict(sang=['#5f8fc0', '#a9c4d0', '#f3deb4', '#ffe6b0'], thu=['#7f98b0', '#c4c4b8', '#f0d6a4'], suong=['#b8bcc0', '#dcd4c4', '#f6e6c4'])[troi])
        may_dai(g, -500, 60, 2920, 300, '#fff2dc', .6, 2., 4.4)
        for x, y, w in ((1200, 60, 190), (1700, 130, 150)):
            may_dun(g, x, y, w, w * .28, '#fff4dc', '#c4a59a', 'trấn')
        mat_troi(g, 1780, 300, 54, a=.7)

    def town(g):
        """Mái nhà và tháp nhà thờ ló trên tường."""
        rnd = g.rng('mái trấn')
        for i in range(24):
            x = 700 + i * 78 + rnd.uniform(-16, 16)
            h = rnd.uniform(50, 120)
            w = rnd.uniform(66, 100)
            c = rnd.choice(('#a5603f', '#b8794f', '#8f6a50', '#c49a64'))
            B(g, x, 520 - h * .4, w, 200, rnd.choice(('#eadcc0', '#dcc8a4', '#cdb490')))
            Q(g, [(x - 8, 522 - h * .4), (x + w / 2, 500 - h), (x + w + 8, 522 - h * .4)], c, k=.2)
        B(g, 1300, 260, 92, 340, '#d6c6a8', k=.2)                                 # tháp chuông vuông
        for x in range(4):
            B(g, 1298 + x * 25, 244, 16, 20, '#d6c6a8')
        cua_vom(g, 1346, 370, 34, 74, '#b8a688', '#4a4048', True, 5)
        nui(g, 600, 50, '#b8b078', 'đồi trấn', .004, '#cdbb84', 700, x1=560)
        fill(g, R(-520, 640, 1100, 280), ['#c9b87a', '#b89a62'])
        for i in range(9):
            E(g, -460 + i * 66, 668 + (i % 3) * 10, 34, 14, '#8f9a5c')

    def wall(g):
        p = L([(560, 860), (560, 520), (2440, 560), (2440, 880)])
        fill(g, p, [shade(DA, .06), shade(DA, -.16)])
        da_tang(g, 560, 2440, 520, 880, 34, DA, 'tường trấn', p, (1.2, 2.4), -.28)
        for i in range(24):
            x = 566 + i * 80
            y = lerp(520, 560, (x - 560) / 1880)
            fill(g, L([(x, y + 6), (x + 3, y - 34), (x + 50, y - 33), (x + 50, y + 7)]), [shade(DA, .14), shade(DA, -.10)])
        g.line([(560, 526), (2440, 566)], 9, shade(DA, .2))
        for x in (1180, 2060):                                                   # trụ tường
            fill(g, L([(x - 44, 880), (x - 30, 540), (x + 34, 542), (x + 52, 880)]), [shade(DA, .1), shade(DA, -.2)], (x - 44, 0), (x + 52, 0))
        for x, y in ((760, 700), (1500, 640), (1900, 760)):                      # dây leo
            foliage(g, x, y, 60, 90, '#7a8f4a', f'leo{x}', 70, 11)

    def gate(g):
        """Hai tháp tròn, vòm sâu nhìn thấy phố trong, cánh cửa gỗ mở."""
        for x0, x1, y0 in ((60, 280, 190), (500, 720, 176)):
            q = L([(x0, 878), (x0 + 6, y0), (x1 - 6, y0), (x1, 878)])
            fill(g, q, [shade(DA, -.30), shade(DA, -.02), shade(DA, .20), shade(DA, .04)], (x0, 0), (x1, 0), [0, .4, .8, 1.])
            with g.clip(q):
                rnd = g.rng(f'tháp{x0}')
                for j in range(22):
                    y = y0 + j * 32
                    g.curve([(x0, y), ((x0 + x1) / 2, y + 9), (x1, y)], 2.4, shade(DA, -.42), .5)
                    for i in range(6):
                        u = (i + .5 * (j % 2)) / 6
                        x = (x0 + x1) / 2 - (x1 - x0) / 2 * math.cos(math.pi * u)
                        g.line([(x, y + 5), (x, y + 36)], 2., shade(DA, -.42), .5)
            fill(g, L([(x0 - 14, y0 + 30), (x0 - 14, y0 - 6), (x1 + 14, y0 - 6), (x1 + 14, y0 + 30)]), [shade(DA, .1), shade(DA, -.24)])
            for i in range(5):
                B(g, x0 - 14 + i * (x1 - x0 + 28 - 34) / 4, y0 - 48, 34, 44, shade(DA, -.1 + .06 * i), k=.2)
            for y in (360, 560):
                B(g, (x0 + x1) / 2 - 6, y, 12, 66, '#3a3238', r=3)
        fill(g, L([(274, 878), (274, 250), (506, 250), (506, 878)]), [shade(DA, .02), shade(DA, -.14)])
        da_tang(g, 274, 506, 250, 878, 34, shade(DA, -.04), 'mặt cổng', None, (1.2, 2.2), -.28)
        for i in range(5):
            B(g, 276 + i * 48, 214, 32, 42, shade(DA, .04), k=.2)
        p = cua_vom(g, 390, 878, 190, 370, shade(DA, .22), ['#ffe9b8', '#f0cf94'], True, 16)
        with g.clip(L(p)):                                                       # phố trong cổng
            for x, w, h, c in ((292, 70, 210, '#c9a07a'), (430, 70, 190, '#b8886a')):
                B(g, x, 800 - h, w, h, c, k=.2)
                Q(g, [(x - 8, 802 - h), (x + w / 2, 750 - h), (x + w + 8, 802 - h)], '#8f5a42')
            fill(g, L([(360, 790), (420, 790), (500, 880), (280, 880)]), ['#dcbc8a', '#b8946a'])
            for i, (x, h) in enumerate(((376, 58), (410, 64), (350, 70))):
                bong_nguoi(g, x, 822 + i * 12, h, dan(g, i), f'trong{i}')
            fill(g, L([(290, 500), (324, 520), (324, 878), (290, 878)]), ['#6d4c34', '#8a6444'])        # cánh cửa mở
        for k in range(5):
            g.line([(300 + k * 45, 515), (300 + k * 45, 556 + (k % 2) * 6)], 7, '#4a3a34')              # răng cửa sập đã kéo lên

    def stalls(g):
        rnd = g.rng('đường chợ')
        fill(g, S([(-520, 850), (100, 846), (700, 838), (1500, 842), (2440, 850), (2440, 960), (-520, 960)]), ['#cdb07a', '#b08f5c'])
        fill(g, S([(300, 866), (480, 866), (640, 880), (900, 930), (460, 930)]), ['#e6cc9a', '#cdaa74'])
        if not cho:
            return
        # Hàng sau lùi hẳn, hàng trước chừa khoảng diễn
        for i, (x, y, w, h, v, s, k) in enumerate(((800, 846, 150, 176, '#c4583c', '#efe0c0', 'rau'), (1010, 850, 160, 184, '#4f7a86', None, 'vai'), (1220, 852, 164, 190, '#d9a84c', '#a5603c', 'banh'), (1450, 858, 180, 204, '#efe0c0', '#5f7a4a', 'bat'), (1700, 866, 200, 224, '#8f4a5a', None, 'gio'), (1960, 872, 220, 240, '#c98a3c', '#efe0c0', 'vai'))):
            bong_nguoi(g, x + w * .5, y - 6, h * .80, dan(g, i + 2), f'bán{i}')
            sap_cho(g, x, y, w, h, v, f'sạp{i}', k, s)
        for i, (x, y, h, v) in enumerate(((760, 862, 122, None), (984, 866, 126, 'ganh'), (1190, 868, 128, None), (1400, 872, 132, None), (1424, 876, 96, None), (1660, 884, 140, 'vac'), (650, 868, 118, 'vac'))):
            bong_nguoi(g, x, y, h, dan(g, i + 5), f'mua{i}', viec=v, f=1 if i % 2 else -1)

    def road(g):
        ground(g, 862, '#c4a26c', pebbles=60, a=.24)
        fill(g, S([(420, 880), (820, 880), (1300, 960), (1700, 1100), (1700, 1400), (200, 1400), (300, 1060)]), [('#e6cc98', .75), ('#c9a56e', .55)])
        for sg, x in ((-1, 520), (1, 720)):                                      # vệt bánh xe
            g.curve([(x, 880), (x + 90, 930), (x + 220 + sg * 40, 1010), (x + 380 + sg * 90, 1140)], 16, '#a5834f', .5)
        if vach:
            for i in range(6):
                E(g, 1000 + i * 84, 934 + i * 2, 15, 7, '#7a6a54', .5)
                E(g, 1000 + i * 84, 930 + i * 2, 14, 7, '#f0e6d0')
        fade_top(g, 858, 872)

    def stone(g):
        """Tảng đá mốc: mặt phẳng ngồi được; giỏ trứng, bụi cỏ; cọc buộc ngựa trái."""
        contact(g, 1690, 902, 190, 13, .45)
        p = S([(1530, 906), (1524, 836), (1560, 806), (1690, 796), (1830, 802), (1862, 840), (1856, 906)])
        fill(g, p, ['#c9bca4', '#8a7f6e'])
        tex(g, p, 'dat', 1., .4, 'Overlay')
        fill(g, S([(1546, 822), (1600, 800), (1700, 794), (1826, 800), (1850, 822), (1700, 832)]), ['#e6dcc4', '#cdc0a6'])
        grass(g, 1510, 1890, 908, 28, '#8f9a4c', 'cỏ mốc', 70)
        sot(g, 1800, 906, 84, 62, '#b08a50', 'trứng', '#f3e6cc')
        g.line([(150, 904), (150, 784)], 16, '#6d5038')
        g.line([(330, 904), (330, 788)], 16, '#6d5038')
        g.line([(132, 806), (348, 810)], 13, '#8a6646')

    def alive(g):
        for x, y, c, k in ((170, 142, '#c4583c', 1), (610, 128, '#dcaa4c', 2)):  # cờ vải trơn trên tháp
            g.line([(x, y + 50), (x, y - 60)], 6, '#5e4634')
            co_tron(g, x, y - 58, y - 14, 92, 40, c, 1., k, 'ngang')
        bui(g, 500, 1800, 560, 880, 24, '#ffeec4', .7, 2.2)
        for i in range(4):
            u = (g.t * .04 + i * .25) % 1.
            x, y = lerp(-200, 2100, u), 120 + 36 * math.sin(i * 2 + g.t * .6)
            f = 7 * math.sin(g.t * 8 + i)
            g.curve([(x - 14, y - f), (x, y), (x + 14, y - f)], 3, '#5e4a48', .7)

    def near(g):
        c = truoc('#8f4038')
        fill(g, S([(1500, -300), (2440, -300), (2440, 130), (2200, 90), (1960, 40), (1700, -70)]), [shade(c, .2), c])
        for i in range(5):
            fill(g, L([(1680 + i * 160, -300), (1760 + i * 160, -300), (1840 + i * 150, 20 + i * 22), (1770 + i * 150, -10 + i * 22)]), [truoc('#dcc8a0')] * 2, a=.85)
        g.line([(2110, 1420), (2090, 40)], 40, truoc('#5e4634'))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.30, town)
    b.layer(.55, wall)
    b.layer(.62, gate)
    b.layer(.63, alive, live=True)
    b.layer(.78, stalls)
    b.layer(1., road)
    b.layer(1., stone)
    b.layer(1.6, near, blur=12)


# ================================================================ HC-BG-065
@asset('HC-BG-065', 'Sân đình làng Bắc Kỳ, cột lim có tờ yết thị', era='WW1', basis='đình làng đồng bằng Bắc Bộ còn đứng năm 1916: năm gian hai chái, mái ngói thấp rộng bốn góc đao, cột gỗ lim kê chân đá, sàn gỗ, bậc đá, sân gạch; làng Vạc là hư cấu, không chép ngôi đình nào', look='cq_ngay_gio')
def san_dinh(b, troi='sang', yet=True, vach=False):
    """Nhìn thẳng vào đình: mái xòe hết nửa trên khung, lòng đình tối ánh son, sân gạch rộng cho cả làng. Mark: 'da' dưới gốc đa, 'giua' giữa sân, 'cot' trước cột yết thị.
    troi: 'sang' | 'chieu' | 'dem' (đèn giấy); yet: tờ giấy trên cột phải; vach: các vạch đo trên cột trái."""
    b.floor = 900
    b.mark('da', 470)
    b.mark('giua', 960)
    b.mark('cot', 1430)
    dem = troi == 'dem'
    COT = (300, 545, 800, 1120, 1375, 1620)

    def sky(g):
        g.vgrad(-500, -300, 2920, 900, dict(sang=['#79aecb', '#bcd8d4', '#f6efd2'], chieu=['#7d8cb4', '#e0ab88', '#ffd08a'], dem=['#0e1734', '#22356a', '#4a6298'])[troi])
        if dem:
            stars(g, -500, 2420, -280, 420, 240, a=1.)
            trang(g, 1770, 90, 40)
        else:
            for x, y, w in ((250, 40, 170), (1760, 90, 190)):
                may_dun(g, x, y, w, w * .28, key='đình')

    def back(g):
        """Lũy tre, cau và mái nhà rạ hai bên đình."""
        fill(g, S([(-520, 640), (-200, 560), (200, 590), (900, 600), (1650, 590), (2000, 550), (2440, 620), (2440, 900), (-520, 900)]), ['#8a9a62', '#4f5e3a'])      # nền lũy tre
        rnd = g.rng('tre đình')
        for x in list(range(-460, 330, 46)) + list(range(1640, 2440, 46)):
            tre(g, x + rnd.uniform(-14, 14), 860, rnd.uniform(420, 600), shade('#7f9a52', rnd.uniform(-.16, .14)), f'đ{x}', 7)
        for x, h in ((226, 640), (1716, 700), (1800, 620)):
            g.line([(x, 860), (x + 8, 860 - h)], 13, '#a59a84')
            for k in range(14):
                g.line([(x - 5 + 8 * k / 14, 850 - h * k / 14), (x + 6 + 8 * k / 14, 850 - h * k / 14)], 2, '#7a6f5c', .7)
            for a in np.linspace(-1.35, 1.35, 9):
                q = (x + 8 + 120 * math.sin(a), 860 - h - 84 * math.cos(a) + 46 * abs(a))
                g.curve([(x + 8, 860 - h), ((x + 8 + q[0]) / 2, 860 - h - 74 * math.cos(a) - 10), q], 13, shade('#6f8f48', .10 * math.sin(a * 3)))
        if dem:
            nhuom(g, a=.55)

    def temple(g):
        """Lòng đình tối ánh son, sàn gỗ, cột, bậc đá, rồi mái."""
        fill(g, R(250, 470, 1420, 330), ['#3a2420', '#5a3426', '#4a2c22'])
        for x in (430, 670, 1250, 1500):                                         # cột trong
            fill(g, R(x - 15, 470, 30, 290), ['#7a3a2a', '#4a241c'], (x - 15, 0), (x + 15, 0))
        # gian giữa: cửa võng thếp vàng, bệ thờ trơn, đôi đèn
        fill(g, R(840, 500, 240, 232), ['#7a2c20', '#4a1c18'])
        fill(g, S([(836, 498), (1084, 498), (1080, 560), (1040, 536), (1000, 580), (960, 544), (920, 580), (880, 536), (840, 560)]), ['#e8b852', '#a5702c'])
        for i in range(12):
            E(g, 850 + i * 20, 512 + (i % 2) * 8, 5, 4, '#fbe2a0')
        B(g, 880, 672, 160, 60, '#8f3a28', k=.3)
        B(g, 872, 664, 176, 12, '#c98f3c')
        B(g, 936, 610, 48, 56, '#c9903c', r=4, k=.3)
        for x in (900, 1020):
            g.line([(x, 664), (x, 634)], 5, '#c98f3c')
            E(g, x, 626, 5, 9, '#ffe9a8')
            warm(g, x, 626, 90, '#ffb45e', .6)
        fill(g, L([(258, 756), (1662, 756), (1690, 792), (230, 792)]), ['#a5744a', '#6d4830'])
        for i in range(24):
            g.line([(262 + i * 61, 756), (236 + i * 63, 792)], 2, '#4a3022', .6)
        B(g, 226, 790, 1468, 16, '#5e3e2a', k=.2)
        fill(g, L([(210, 806), (1710, 806), (1730, 842), (190, 842)]), ['#c9bda6', '#a0947e'])      # thềm đá
        da_tang(g, 190, 1730, 806, 842, 36, '#bdb19a', 'thềm', None, (2., 4.), -.35)
        fill(g, R(-500, 841, 2920, 50), ['#8a6248', '#a56c4c'])
        for k, (x0, x1) in enumerate(((760, 1160), (730, 1190))):                # bậc đá gian giữa
            B(g, x0, 836 + k * 20, x1 - x0, 22, shade('#cdc2ac', -.05 * k), k=.25)
        for i, x in enumerate(COT):                                              # hàng cột lim trước hiên
            q = L([(x - 21, 800), (x - 19, 440), (x + 19, 440), (x + 21, 800)])
            fill(g, q, [shade('#7a4e34', .28), '#7a4e34', shade('#7a4e34', -.5)], (x - 21, 0), (x + 21, 0))
            tex(g, q, 'go', .8, .4, 'Overlay', rot=90)
            E(g, x, 802, 33, 10, '#8a8070')
            E(g, x, 797, 30, 9, '#d0c6b0')
        for a, d in zip(COT, COT[1:]):                                           # xà và ván gió chạm vệt
            B(g, a + 19, 474, d - a - 38, 22, '#6d4430', k=.3)
            for u in np.linspace(.1, .9, 7):
                E(g, lerp(a, d, u), 485, 9, 4, '#a5744a', .8)
        if yet:
            x = COT[4]
            fill(g, L([(x - 27, 590), (x + 25, 586), (x + 28, 684), (x - 25, 688)]), ['#fbf2d6', '#e0cfa4'])
            for k in range(7):
                g.line([(x - 18, 602 + k * 10), (x + (18 if k % 3 else 8), 601 + k * 10)], 2.6, '#5e4a3a', .8)
            E(g, x + 12, 674, 7, 7, '#b8402c', .85)
        if vach:
            for k in range(6):
                g.line([(COT[1] - 18, 590 + k * 24), (COT[1] + (4 if k % 2 else 14), 590 + k * 24)], 4, '#e6d8b8')
        if dem:
            nhuom(g, '#1c2450', .30)
            for x in (425, 672, 960, 1248, 1498):
                warm(g, x, 590, 420, '#ffa94e', .55)

    def roof(g):
        """Mái lớn: diềm thấp, bốn góc đao hất, bờ nóc có hai đầu cong."""
        soft(g, L([(200, 484), (1720, 484), (1720, 540), (200, 540)]), '#1a0e0c', .5, 16)
        mai_dao(g, 60, 1860, 440, 150, 420, 1500, '#94563c', 92, 26, 74, 'mái đình', 18, '#7a5a4a')
        g.curve([(410, 146), (960, 158), (1510, 146)], 26, '#8f7562')
        g.curve([(410, 138), (960, 150), (1510, 138)], 8, '#cdb596', .8)
        for sg, x in ((1, 410), (-1, 1510)):                                     # đầu nóc cong cách điệu
            g.curve([(x + sg * 30, 140), (x - sg * 16, 128), (x - sg * 30, 92), (x - sg * 2, 72), (x + sg * 20, 90)], 15, '#8f7562')
        E(g, 960, 122, 26, 26, '#a58a70')
        E(g, 960, 120, 15, 15, '#d6bf9a')
        if dem:
            nhuom(g, a=.34)

    def lanterns(g):
        if not dem:
            return
        def ve(q):
            for i, x in enumerate((425, 672, 1248, 1498)):
                a = 4 * math.sin(q.t * .9 + i)
                q.line([(x, 496), (x + a, 530)], 2.5, '#5e3a2a')
                c = ('#ff9a4a', '#ffd06a')[i % 2]
                fill(q, S([(x + a - 17, 530), (x + a + 17, 530), (x + a + 30, 562), (x + a + 17, 594), (x + a - 17, 594), (x + a - 30, 562)]), [mix(c, '#ffffff', .4), c])
                for k in (-10, 0, 10):
                    q.curve([(x + a + k, 530), (x + a + k * 2, 562), (x + a + k, 594)], 1.8, '#a54a26', .7)
                q.glow(x + a, 562, 150, c, .45)
        tu_sang(ve)(g)

    def yard(g):
        """Sân gạch lát chéo theo phối cảnh, mép rêu, bóng tán đa loang."""
        fill(g, R(-500, 850, 2920, 560), ['#c98f6a', '#b0714f', '#8f573e'], (0, 850), (0, 1200))
        P = Persp(960, 560, 900)
        rnd = g.rng('gạch sân')
        for j in range(17):
            s0, s1 = 1 / lerp(1.17, .50, j / 17), 1 / lerp(1.17, .50, (j + 1) / 17)
            for i in range(-17, 18):
                x = i * 112 + (j % 2) * 56
                q = [P(x + 3, 0, s1), P(x + 109, 0, s1), P(x + 109, 0, s0 * 1.006), P(x + 3, 0, s0 * 1.006)]
                if q[1][0] < -520 or q[0][0] > 2440:
                    continue
                c = shade('#c4835c', rnd.uniform(-.17, .15))
                fill(g, L(q), [shade(c, .08), shade(c, -.10)])
        tex(g, R(-500, 850, 2920, 560), 'dat', 1.4, .22, 'Overlay')
        for i in range(26):
            E(g, rnd.uniform(-450, 700), rnd.uniform(880, 1080), rnd.uniform(40, 120), rnd.uniform(8, 20), '#5a3a34', .16)
        if dem:
            nhuom(g, '#1c2450', .55)
            pool(g, 960, 890, 900, 90, '#ffb45e', .7)
        fade_top(g, 846, 862)

    def tree(g):
        """Gốc đa trái với rễ buông, bệ gạch; trống đình trên giá phải."""
        contact(g, 130, 902, 260, 15, .5)
        p = S([(-120, 910), (-60, 700), (-40, 400), (-90, 120), (-160, -320), (240, -320), (190, 60), (214, 380), (230, 700), (320, 908), (220, 880), (170, 912), (90, 884), (0, 914)])
        fill(g, p, ['#8a705a', '#5a4638', '#3f3028'], (-100, 0), (260, 0))
        tex(g, p, 'go', 1.4, .5, 'Overlay', rot=90)
        for i, x in enumerate((-60, -10, 40, 92, 140, 186)):
            g.curve([(x, -300), (x + 14 * math.sin(i), 200), (x - 8, 560), (x + 10, 892)], 12, shade('#6d5444', .16 * (i % 3 - 1)))
        for i, x in enumerate((262, 296, 340)):
            g.curve([(x - 60, -300), (x, 60), (x - 4, 260 + i * 60)], 4, '#6d5444')
        contact(g, 1790, 902, 120, 11, .5)
        for a, d in (((1716, 904), (1748, 742)), ((1866, 904), (1834, 742))):
            g.line([a, d], 13, '#6d4430')
        g.line([(1722, 862), (1860, 862)], 10, '#6d4430')
        fill(g, S([(1722, 700), (1734, 646), (1791, 630), (1848, 646), (1860, 700), (1848, 756), (1791, 772), (1734, 756)]), ['#a5402c', '#6d241c'])
        E(g, 1791, 700, 54, 62, '#e8d6b0')
        E(g, 1791, 700, 34, 40, '#d6bf94')
        for k in range(16):
            a = 2 * math.pi * k / 16
            E(g, 1791 + 58 * math.cos(a), 700 + 66 * math.sin(a), 3.4, 3.4, '#e8b852')
        if dem:
            nhuom(g, a=.26)

    def alive(g):
        for i in range(7):                                                       # lá đa rơi
            u = (g.t * .07 + i * .143) % 1.
            x, y = 200 + i * 60 + 70 * math.sin(u * 7 + i), lerp(100, 900, u)
            E(g, x, y, 11, 5, '#a59a44' if not dem else '#5e6a88', .9, rot=60 * math.sin(u * 9 + i))
        smoke(g, 960, 640, 130, 9, '#efe4d6', .22, 5, .08, key='hương', wind=14)

    def near(g):
        for i, (x, y, r) in enumerate(((-60, -120, 330), (300, -210, 280), (2050, -170, 300))):
            foliage(g, x, y, r, r * .56, truoc('#5f7a3c' if not dem else '#2f4468'), f'tán{i}', 90, 52)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.45, back)
    b.layer(.86, dan_kho(temple, y1=900, k=1.) if dem else temple, live=dem)
    b.layer(.87, roof)
    b.layer(.88, lanterns, live=True)
    b.layer(1., dan_kho(yard, y0=800, y1=1400) if dem else yard, live=dem)
    b.layer(1., tree)
    b.layer(1.02, alive, live=True)
    b.layer(1.6, near, blur=12)
    if dem:
        b.light(960, 600, 760, '#ffb45e', .30, depth=.86, flicker=.06)


# ================================================================ HC-BG-066
@asset('HC-BG-066', 'Con mương ranh hai làng, cầu tre một nhịp soi bóng', era='WW1', basis='cầu tre qua mương ở đồng bằng Bắc Bộ đầu thế kỷ XX: mặt cầu mấy cây tre bó, chân chéo, tay vịn một bên; lũy tre, nhà rạ và bờ mương; hai làng hư cấu', look='med_lang_chieu')
def cau_tre(b, troi='chieu'):
    """Mương chạy dọc khung về phía mặt trời, chẻ đôi hai làng; cầu tre vắt ngang ngay trước mặt, người diễn trên mặt cầu, bóng đổ xuống nước. Mark: 'vac' đầu cầu trái, 'giua' giữa cầu, 'ha' đầu cầu phải (có y theo độ vồng).
    troi: 'chieu' | 'trua' | 'sang' (sương) | 'dem'."""
    b.floor = 806
    def yc(x):
        return 806 + 30 * ((x - 960) / 860) ** 2
    b.mark('vac', 430, yc(430))
    b.mark('giua', 960, 806)
    b.mark('ha', 1490, yc(1490))
    dem = troi == 'dem'
    TR = dict(chieu=['#6f7fb8', '#d99a8c', '#ffb86a', '#ffe0a0'], trua=['#5fa8cc', '#a5d2da', '#eaf0dc', '#f6f2dc'], sang=['#a5b8c4', '#d6d8cc', '#f3e6c4', '#fbeed0'], dem=['#0d1632', '#20346a', '#42609a', '#6b84b4'])[troi]

    def sky(g):
        g.vgrad(-500, -300, 2920, 860, TR)
        if dem:
            stars(g, -500, 2420, -280, 440, 260, a=1.)
            trang(g, 1010, 250, 46)
        else:
            may_dai(g, -500, 40, 2920, 300, '#fff0d8', .55, 2., 4.2)
            if troi != 'trua':
                mat_troi(g, 1010, 452, 58, a=.8)

    def far(g):
        """Đê xa, đồng lúa, hàng cau và mái rạ hai làng nhòa dần."""
        T = (lambda c: mix(c, '#22386a', .55)) if dem else (lambda c: mix(c, TR[2], .30))
        fill(g, R(-500, 548, 2920, 400), [T('#a9b05c'), T('#8f9a4c')])
        fill(g, S([(-520, 552), (300, 536), (960, 530), (1600, 536), (2440, 552), (2440, 566), (-520, 566)]), [T('#7f8a5c')] * 2)
        rnd = g.rng('đồng')
        for y in np.linspace(566, 720, 12):
            g.line([(-500, y), (2420, y)], rnd.uniform(1, 4), T(shade('#a9b05c', rnd.choice((-.2, .24)))), .5)
        for i in range(30):
            x = -460 + i * 98 + rnd.uniform(-20, 20)
            if 820 < x < 1180:
                continue
            h = rnd.uniform(30, 66)
            g.line([(x, 552), (x + 2, 552 - h)], 3, T('#6d6a50'))
            for a in (-1, -.4, .4, 1):
                g.curve([(x + 2, 552 - h), (x + 2 + 12 * a, 544 - h), (x + 2 + 20 * a, 556 - h)], 3.4, T('#6d8048'))

    BL = [(-520, 640), (560, 590), (860, 562), (930, 556), (900, 600), (760, 690), (440, 810), (60, 960), (-520, 1160)]
    BR = [(2440, 640), (1420, 590), (1110, 562), (1010, 556), (1050, 600), (1200, 690), (1500, 810), (1880, 960), (2440, 1160)]

    def bong(q):
        for k, (x, s) in enumerate(((300, 1), (470, .74), (620, .52), (1590, 1), (1450, .74), (1310, .52))):
            q.c.drawPath(O(x, 640 - 80 * s, 130 * s, 190 * s), q.paint('#3f5038', .8))

    def water(g):
        c = dict(chieu=['#ffe0a6', '#dcae98', '#8f95aa', '#46607e'], trua=['#d6e4dc', '#9fc0bc', '#6f9a98', '#4f7a7c'], sang=['#f0e6cc', '#c9cdc0', '#9fb0ac', '#7a9292'], dem=['#7f9acc', '#46629a', '#263c6c', '#16244a'])[troi]
        mat_nuoc(g, 552, 1400, c, 'mương', n=150, c='#fff3d8' if not dem else '#a5bce6', a=.5, stops=[0, .10, .34, .72])
        soi_bong(g, bong, 640, .42, 100, 1820, 420, 7)
        rnd = g.rng('bóng bờ')
        for p, sg in ((BL, 1), (BR, -1)):                                        # bóng bờ và lũy tre viền hai mép nước, mép răng cưa theo sóng
            e = p[3:8]
            v = [(x + sg * lerp(8, 250, i / 4), y + 6) for i, (x, y) in enumerate(e)]
            rang = []
            for (x0, y0), (x1, y1) in zip(v, v[1:]):
                for t in np.linspace(0, 1, 7)[:-1]:
                    k = (lerp(y0, y1, t) - 552) / 300
                    rang += [(lerp(x0, x1, t) + sg * rnd.uniform(-14, 34) * k, lerp(y0, y1, t))]
            fill(g, L([(x - sg * 60, y) for x, y in e] + rang[::-1]), [('#3f4f3a' if not dem else '#14204a', .62)] * 2, blur=5)

    def gon(g):
        """(sống) Vệt sóng ngang sáng tối, dày và dài dần về gần; vệt nắng hay trăng."""
        rnd = g.rng('gợn mương')
        for i in range(46):
            u = i / 45
            y = 572 + 520 * u ** 1.5
            w = lerp(16, 190, u) * rnd.uniform(.5, 1.2)
            x = 960 + rnd.uniform(-1, 1) * lerp(24, 520, u) + 7 * math.sin(g.t * .8 + i * 1.7)
            E(g, x, y, w, lerp(1., 4.6, u), ('#ffeccb' if not dem else '#b4c8f0') if i % 3 else ('#3d4f78' if troi != 'trua' else '#3f6c70'), .62 if i % 3 else .42)
        if troi != 'trua':
            g.glow(1010, 640, 200, '#ffe2a0' if not dem else '#dfe9ff', .5)
            lap_lanh(g, 940, 1090, 566, 800, '#fff3cc' if not dem else '#e6eeff', .9, 34, 'vệt trăng', 8, 90)
        else:
            lap_lanh(g, 700, 1250, 580, 1060, a=.7, n=30, key='trưa mương')

    def banks(g):
        """Hai bờ cỏ, lũy tre ngả vào mương, nhà rạ hé cửa: trái ấm, phải lạnh hơn."""
        rnd = g.rng('bờ mương')
        for sg, p, c in ((-1, BL, '#8f8a48'), (1, BR, '#7a8a54')):
            fill(g, S(p), [shade(c, .16), shade(c, -.26)], (0, 560), (0, 1100))
            g.curve(p[3:8], 9, shade(c, -.5), .6)
            with g.clip(S(p)):                                                   # vạt mạ và lối đất ven bờ
                for _ in range(150):
                    x, y = 960 + sg * rnd.uniform(60, 1400), rnd.uniform(590, 900)
                    k = (y - 540) / 260
                    g.line([(x, y), (x + rnd.uniform(-6, 6) * k, y - 15 * k)], 2.4 * k, shade(c, rnd.choice((-.3, .25, .4))), .6)
                g.curve([(a - sg * 34 * i / 3, b + 8) for i, (a, b) in enumerate(p[3:8])], 22, mix(c, '#e6c48a', .55), .55)
        for x, y, w in ((130, 700, 280), (1800, 706, 280)):                      # nhà rạ
            fill(g, R(x - w / 2, y - 92, w, 92), ['#c9a87a', '#98785a'])
            B(g, x - 26, y - 74, 52, 74, '#ffcf7a' if troi in ('chieu', 'dem') else '#4a362a', k=.1)
            mai_tranh(g, x - w / 2 - 30, x + w / 2 + 30, y - 84, y - 196, 46, '#b0925a' if x < 960 else '#9a8c64', f'rạ{x}', 4)
        for i, (x, y, h) in enumerate(((-120, 800, 640), (40, 770, 560), (330, 744, 520), (450, 708, 420), (560, 676, 340), (650, 648, 260), (720, 626, 200), (790, 604, 150))):
            for sg in (-1, 1):
                xx = 960 + sg * (960 - x) + sg * 8
                tre(g, xx, y, h * rnd.uniform(.92, 1.08), shade('#8a9a4c' if sg < 0 else '#6f8a54', rnd.uniform(-.14, .1)), f'm{i}{sg}', 9 if h > 300 else 6)
        for i, (x, y, h) in enumerate(((610, 716, 60), (1330, 724, 62), (1392, 742, 40))):
            bong_nguoi(g, x, y, h, dan(g, i), f'm{i}', viec=('ganh', None, None)[i], f=1 if i % 2 else -1)
        if dem:
            nhuom(g, a=.30)
            for x in (130, 1800):
                warm(g, x, 670, 260, '#ffb45e', .8)

    def fade(g):
        """Cỏ lau và bèo gần chân cầu, bờ đất hai đầu cầu."""
        for sg, x0 in ((-1, 250), (1, 1670)):
            q = [(960 + sg * 1480, 800), (960 + sg * 860, 826), (x0 + sg * 60, 842), (x0, 880), (x0 + sg * 90, 1000), (x0 + sg * 60, 1420), (960 + sg * 1480, 1420)]
            p = S(q)
            fill(g, p, ['#9a7c50', '#6d5638', '#4a3a2a'], (0, 810), (0, 1300))
            tex(g, p, 'dat', 1.2, .4, 'Overlay')
            grass(g, min(x0, x0 + sg * 420), max(x0, x0 + sg * 420), 846, 44, '#8f9a48', f'cỏ mương{sg}', 110)
            lau(g, min(x0, x0 + sg * 130), max(x0, x0 + sg * 130), 960, 190, '#8f9a54', f'lau{sg}', 18)
        rnd = g.rng('bèo')
        for i in range(46):
            sg = rnd.choice((-1, 1))
            x, y = 960 + sg * rnd.uniform(430, 720), rnd.uniform(930, 1090)
            E(g, x, y, rnd.uniform(14, 30), rnd.uniform(4, 8), shade('#7f9a4c', rnd.uniform(-.2, .24)))
        if dem:
            nhuom(g, a=.3)

    def cau(g, day=True):
        """Mặt cầu ba thân tre, chân chéo, tay vịn phía sau."""
        T1, T2 = '#c9a85c', '#a5854a'
        for x in (330, 640, 960, 1280, 1590):                                    # chân chéo
            y = yc(x)
            for k in (-1, 1):
                g.line([(x - k * 34, y - 128), (x + k * 48, 1000 - abs(x - 960) * .06)], 15, shade(T2, -.16 if k > 0 else .02))
                g.line([(x - k * 34 - 3, y - 128), (x + k * 48 - 3, 1000 - abs(x - 960) * .06)], 4, shade(T1, .3), .6)
        g.curve([(x, yc(x) - 104) for x in range(110, 1830, 80)], 12, T2)        # tay vịn
        g.curve([(x, yc(x) - 107) for x in range(110, 1830, 80)], 4, shade(T1, .35), .8)
        for k, c in ((-6, T2), (4, T1), (15, T2)):
            pts = [(x, yc(x) + k) for x in range(60, 1880, 70)]
            g.curve(pts, 15, shade(c, -.32))
            g.curve([(a, d - 2.5) for a, d in pts], 10, c)
            g.curve([(a, d - 5) for a, d in pts], 3, shade(c, .4), .7)
        for i in range(22):
            x = 90 + i * 82
            g.line([(x, yc(x) - 13), (x + 3, yc(x) + 23)], 5, '#6d5230')
        for x in (330, 640, 960, 1280, 1590):
            for d in (-5, 3):
                g.line([(x - 22, yc(x) + d - 104), (x + 22, yc(x) + d - 100)], 4, '#7a5c34')

    def bridge(g):
        soi_bong(g, lambda q: cau(q), 992, .72, 330, 1590, 230, 3., -.40)          # bóng cầu ép dẹt để còn nằm trong khung toàn cảnh
        soft(g, R(330, 1052, 1260, 20), '#2c2f42', .42, 8)
        cau(g)
        if dem:
            nhuom(g, a=.2)

    def alive(g):
        for i in range(6):                                                       # vòng nước quanh chân cầu
            x = (330, 640, 960, 1280, 1590, 800)[i]
            u = (g.t * .32 + i * .37) % 1.
            g.c.drawOval(skia.Rect.MakeXYWH(x - 30 - 60 * u, 996 - 5 - 9 * u, 60 + 120 * u, 10 + 18 * u), g.stroke_paint('#fff0d0' if not dem else '#b8ccf0', 2.4, .55 * (1 - u)))
        if troi == 'sang':
            drift(g, 700, 170, '#fbf3e0', .55, 6, 9., 'sương mương', 520)
        if dem:
            tu_sang(lambda q: [q.glow(300 + i * 130 + 40 * math.sin(q.t * .7 + i), 640 + 60 * math.sin(q.t * .5 + i * 2), 16, '#e6ff9a', .5 + .5 * math.sin(q.t * 2 + i * 1.7)) for i in range(11)])(g)
        elif troi != 'trua':
            for i in range(5):                                                   # cò về
                u = (g.t * .035 + i * .06) % 1.
                x, y = lerp(1900, 100, u), 300 + i * 22 + 10 * math.sin(g.t + i)
                f = 9 * math.sin(g.t * 5 + i)
                g.curve([(x - 18, y - f), (x, y), (x + 18, y - f)], 3.4, '#fbf3e6', .9)

    def near(g):
        c = truoc('#5a6a34' if not dem else '#26385c')
        for i in range(22):
            x = -460 + i * 30
            g.curve([(x, 1420), (x + 40, 1150), (x + 130 + 30 * math.sin(i), 960 + 40 * (i % 3))], 20, shade(c, .18 * math.sin(i * 2)))
        for i in range(12):
            x = 2000 + i * 36
            g.curve([(x, -300), (x - 60, -100), (x - 190 - 30 * math.sin(i), 60 + 50 * (i % 3))], 22, shade(c, .18 * math.sin(i * 2)))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.25, dan_kho(far, y1=940), live=True)
    b.layer(.60, dan_kho(water, y0=540, y1=1400), live=True)
    b.layer(.601, tu_sang(gon), live=True)
    b.layer(.72, banks)
    b.layer(.98, fade)
    b.layer(1., bridge)
    b.layer(1.02, alive, live=True)
    b.layer(1.6, near, blur=13)
    if troi in ('chieu', 'sang'):
        b.light(1010, 452, 820, '#ffd58a', .30, depth=.06)


# ================================================================ HC-BG-067
@asset('HC-BG-067', 'Trung tâm tuyển mộ trên tỉnh, sân gạch chói nắng', era='WW1', basis='công sở thuộc địa ở tỉnh Bắc Kỳ khoảng năm 1916: nhà một tầng nền cao, hiên cuốn, tường vôi vàng, cửa chớp xanh, mái ngói đỏ; bàn khám và cọc đo đặt dưới bóng cây; không quốc kỳ, không huy hiệu', look='ww1_nha_may')
def tuyen_mo(b, troi='nong', hang=True):
    """Hiên cuốn chạy xiên từ trái gần tới giữa xa, sân gạch trắng nắng, vòm cây rợp bên phải che bàn và cọc đo. Mark: 'hien' trước hiên trái, 'giua' giữa sân nắng, 'ban' cạnh bàn trong bóng cây.
    troi: 'nong' | 'chieu'; hang: hàng người chờ dọc hiên xa."""
    b.floor = 898
    b.mark('hien', 480)
    b.mark('giua', 940)
    b.mark('ban', 1400)
    V = '#e8bc62'
    W = TuongXien(1290, 470, 706, -560, -190, 990)

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#5fb0d0', '#a9dbe0', '#eef6e6', '#fbf6e0'] if troi == 'nong' else ['#7f94bc', '#e6b48c', '#ffd596'])
        may_dun(g, 1560, 150, 210, 64, key='tỉnh')
        mat_troi(g, 760, -60, 60, '#ffffff', '#fff3c4', .8, 9)

    def far(g):
        """Tường rào, cổng, mái phố và tháp nước xa."""
        for x, w, h, c in ((1180, 200, 120, '#d9b47c'), (1400, 160, 90, '#e2c894'), (1580, 230, 130, '#cfa870'), (1830, 190, 100, '#dcc090'), (2040, 260, 120, '#d0ac78')):
            B(g, x, 660 - h, w, h + 40, c, k=.12)
            fill(g, L([(x - 12, 662 - h), (x + 26, 616 - h), (x + w - 26, 616 - h), (x + w + 12, 662 - h)]), ['#c47a58', '#a55e44'])
            for k in range(int(w / 52)):
                B(g, x + 20 + k * 52, 676 - h, 20, 36, '#7f9a8c')
        for x in range(1120, 2440, 130):
            foliage(g, x, 640, 70, 44, '#7f9a5c', f'xa{x}', 50, 12)
        B(g, 1100, 664, 1400, 84, '#eed29a', k=.14)                              # tường rào
        B(g, 1100, 656, 1400, 13, '#fbe9be')
        for x in (1430, 1610):                                                   # trụ cổng
            B(g, x - 22, 612, 44, 140, '#f6deac', k=.2)
            Q(g, [(x - 30, 614), (x, 588), (x + 30, 614)], '#d9b47c')
        fill(g, R(1452, 640, 136, 110), ['#fff6da', '#f0d8a4'])
        for k in range(9):
            g.line([(1458 + k * 7, 640 + k), (1458 + k * 7, 750)], 2.4, '#4f6a64', .8)
        fill(g, R(-500, 744, 2920, 200), ['#f6e2ba', '#e8c896'])

    def house(g):
        """Mặt hiên: chân tường đá, bậc, năm cuốn vòm, cửa chớp trong bóng hiên, mái ngói."""
        ap = [W(0, 1.), W(1, 1.)]
        fill(g, L([ap[0], ap[1], (-560, -520), (1160, 330)]), ['#c4694a', '#a04c36'], (0, 470), (0, 0))      # mái chạy sâu
        for t in np.linspace(0, 1, 46):
            u = t ** 1.35
            a = W(u, 1.)
            g.line([a, (lerp(1160, -560, (1290 - a[0]) / 1850), lerp(330, -520, (1290 - a[0]) / 1850))], max(1.4, W.k(u) * .006), '#7f3a2a', .55)
        fill(g, L(W.o(0, 1, 0, 1)), [V, shade(V, .10)], (1290, 0), (-200, 0))
        tex(g, L(W.o(0, 1, 0, 1)), 'dat', 1.8, .14, 'Overlay', sx=1.6)
        fill(g, L(W.o(0, 1, .94, 1.)), ['#fff3cf', '#e6cc94'])
        fill(g, L(W.o(0, 1, .925, .945)), ['#b8904c', '#c9a05a'])
        fill(g, L(W.o(0, 1, 0, .12)), ['#c4b498', '#9c8c74'])                    # chân tường đá
        fill(g, L(W.o(0, 1, .115, .135)), ['#f3e2bc', '#dcc696'])
        us = np.linspace(.055, .90, 7)
        for i, u in enumerate(us):
            w = .046
            p = W.vom(u, w, .135, .84)
            fill(g, L(p), ['#6d5a4a', '#8f745a'], p[0], p[len(p) // 2])
            with g.clip(L(p)):                                                   # trong hiên: tường sau, cửa chớp xanh, trần tối
                d = .020
                q = W.o(u - w * .62 + d, u + w * .50 + d, .14, .64)
                fill(g, L(q), ['#5f9488', '#3f6e66'])
                for v in np.linspace(.18, .60, 13):
                    g.line([W(u - w * .56 + d, v), W(u + w * .44 + d, v)], max(1.2, W.k(u) * .004), '#2f544e', .7)
                g.line([W(u - w * .06 + d, .14), W(u - w * .06 + d, .64)], max(2, W.k(u) * .007), '#2c4c46')
                fill(g, L(W.o(u - w, u + w, .135, .16)), ['#dcc49a', '#b89a70'])
                fill(g, L(W.vom(u + w * .5, w, .135, .84)), [('#3a2a28', .28), ('#3a2a28', .10)])
            g.line(p, max(3, W.k(u) * .014), '#fff3cf')
            g.line(W.vom(u, w * 1.24, .135, .885), max(1.6, W.k(u) * .005), '#c4984c', .8)
        for u in list((us[:-1] + us[1:]) / 2) + [.0, .97]:                       # trụ ốp
            fill(g, L(W.o(u - .010, u + .010, .12, .93)), ['#f6dea0', '#d9b05c'])
            fill(g, L(W.o(u - .015, u + .015, .60, .635)), ['#fff3cf', '#e2c78c'])
        for k in range(3):                                                       # bậc lên hiên
            q = W.o(us[3] - .05, us[3] + .05, -.01 - .0 * k, .10 - .034 * k)
            fill(g, L([(x - 10 * k, y + 7 * k) for x, y in q]), [shade('#dccfb4', -.06 * k), shade('#b8a888', -.06 * k)])

    def court(g):
        """Sân gạch trắng nắng, bóng hiên hẹp chân tường, bóng cây loang lớn bên phải."""
        fill(g, S([(-520, 960), (300, 836), (1240, 706), (2440, 740), (2440, 980), (-520, 980)]), ['#fbe6bc', '#ecc896'], (0, 700), (0, 900))
        if hang:                                                                 # hàng người chờ men theo hiên
            for i in range(13):
                u = .10 + i * .034
                x, y = W(u, 0)
                bong_nguoi(g, x + 46 + W.k(u) * .10, y + 14 + W.k(u) * .03, W.k(u) * .36, ('#6d5a4a', '#8a7458', '#5a4c44', '#94826a')[i % 4], f'tm{i}', '#a5784f', viec='ngoi' if i % 5 == 4 else None)

    def yard(g):
        fill(g, R(-500, 850, 2920, 560), ['#f3cf9c', '#dca878', '#b87f5a'], (0, 850), (0, 1250))
        P = Persp(1290, 560, 898)
        rnd = g.rng('sân tỉnh')
        for j in range(16):
            s0, s1 = 1 / lerp(1.17, .50, j / 16), 1 / lerp(1.17, .50, (j + 1) / 16)
            for i in range(-22, 16):
                x = i * 92 + (j % 2) * 46
                q = [P(x + 2, 0, s1), P(x + 90, 0, s1), P(x + 90, 0, s0 * 1.006), P(x + 2, 0, s0 * 1.006)]
                if q[1][0] < -520 or q[0][0] > 2440:
                    continue
                c = shade('#e6b88a', rnd.uniform(-.13, .13))
                fill(g, L(q), [shade(c, .06), shade(c, -.08)])
        soft(g, S([(1240, 868), (1500, 852), (2440, 852), (2440, 1300), (1380, 1300), (1130, 1060), (1300, 960)]), '#5a3a4a', .52, 20)
        for i in range(34):                                                      # đốm nắng trong bóng cây
            E(g, rnd.uniform(1300, 2300), rnd.uniform(872, 1080), rnd.uniform(9, 30), rnd.uniform(3, 9), '#ffe6b4', .5)
        fade_top(g, 846, 862)

    def table(g):
        """Bàn khám trải khăn với sổ, cọc đo có con chạy, chậu nước trên giá, ghế băng; gốc cây lớn phải."""
        p = S([(1900, 910), (1940, 700), (1930, 380), (1880, 120), (1840, -320), (2140, -320), (2130, 100), (2110, 420), (2140, 720), (2220, 908), (2100, 886)])
        contact(g, 2030, 904, 210, 14, .5)
        fill(g, p, ['#a58a70', '#6d5646', '#4a3a32'], (1890, 0), (2160, 0))
        tex(g, p, 'go', 1.4, .5, 'Overlay', rot=90)
        g.curve([(1900, 180), (1700, 60), (1460, 10), (1240, 30)], 34, '#7a6252')
        contact(g, 1700, 902, 170, 11, .5)
        for x in (1580, 1812):
            B(g, x - 6, 790, 13, 112, '#6d4c36', k=.3)
        fill(g, L([(1552, 776), (1838, 776), (1846, 794), (1544, 794)]), ['#fbf6ea', '#d9cfba'])
        fill(g, S([(1548, 790), (1842, 790), (1836, 838), (1760, 826), (1690, 844), (1620, 828), (1552, 842)]), ['#f6eedc', '#c9bca4'])
        for x, c in ((1600, '#8f3f34'), (1716, '#3f5f6a')):
            fill(g, L([(x, 774), (x + 90, 774), (x + 84, 762), (x + 8, 762)]), ['#fbf3dc', '#dccfa8'])
            B(g, x - 2, 773, 94, 5, c)
        g.line([(1812, 774), (1816, 748)], 4, '#4a3a32')
        contact(g, 1506, 902, 46, 8, .5)                                         # cọc đo: vạch trơn, không số
        B(g, 1478, 888, 58, 14, '#7a5238', k=.3)
        fill(g, R(1499, 520, 17, 372), ['#d9a866', '#9c6c3c'], (1499, 0), (1516, 0))
        for k in range(24):
            g.line([(1499, 540 + k * 14), (1499 + (13 if k % 5 == 0 else 7), 540 + k * 14)], 2, '#5e3a22')
        B(g, 1452, 566, 66, 9, '#b8864c', k=.3)
        contact(g, 250, 902, 170, 10, .4)                                        # ghế băng trái
        B(g, 110, 836, 290, 14, '#9c6e48', k=.3)
        for x in (136, 360):
            B(g, x, 850, 14, 52, '#7a5238', k=.3)
        chum(g, 60, 904, 120, '#9c5f42')

    def alive(g):
        for i in range(8):                                                       # hơi nóng rung trên sân
            y = 742 + i * 9
            x = 900 + 420 * math.sin(i * 2.3)
            g.curve([(x - 240 + j * 80, y + 2.6 * math.sin(g.t * 2.4 + j * 1.4 + i)) for j in range(7)], 3, '#ffffff', .3, blur=2)
        tu_sang(lambda q: bui(q, 1250, 1900, 420, 880, 26, '#fff0c0', .8, 2.2))(g)

    def near(g):
        for i, (x, y, r) in enumerate(((1500, -190, 330), (1900, -120, 400), (2260, 40, 330), (1150, -270, 260))):
            foliage(g, x, y, r, r * .58, truoc('#7fa84a', 1.9), f'tỉnh{i}', 110, 54)

    def leaves(g):
        for i, (x, y, rx, ry) in enumerate(((1340, 0, 260, 110), (1640, 40, 320, 150), (1980, 80, 340, 190), (2280, 60, 300, 190))):
            foliage(g, x, y, rx, ry, '#8fb858', f'tán tỉnh{i}', 170, 26)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.30, dan_kho(far, y1=940), live=True)
    b.layer(.60, dan_kho(house, y1=960), live=True)
    b.layer(.66, dan_kho(court, y0=500, y1=960), live=True)
    b.layer(1., yard)
    b.layer(1., table)
    b.layer(1.01, leaves)
    b.layer(1.02, alive, live=True)
    b.layer(1.6, near, blur=13)


# ================================================================ HC-BG-068
@asset('HC-BG-068', 'Đường mòn núi tuyết Carnia ban đêm, hàng đèn leo dốc', era='WW1', basis='sườn núi phía trên Timau, vùng Carnia, cuối tháng hai năm 1917: đường mòn hẹp men vách, tuyết dày, rừng thông thưa dần theo độ cao, thung lũng có làng; lối phụ nữ gùi hàng đi đêm; địa hình khái quát', look='ww1_lan_dem')
def duong_carnia(b, troi='dem', den=True, doc=0.):
    """Sườn tuyết đổ chéo từ phải xuống trái, lối mòn chữ chi có chuỗi đèn vàng leo lên, làng nhỏ dưới đáy thung lũng; người diễn trên bậc đường sát vách. Mark: 'duoi' trái, 'giua', 'vach' sát vách đá.
    troi: 'dem' | 'rang' | 'may' (trong mây); den: chuỗi đèn trên sườn; doc: chừa cho cảnh, 0..1 làm tuyết trên lối dày hơn."""
    b.floor = 898
    b.mark('duoi', 480)
    b.mark('giua', 940)
    b.mark('vach', 1400)
    dem = troi != 'rang'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#0e1a3a', '#1f3567', '#46659c', '#7f9ac4'] if dem else ['#5a78b4', '#c99ab0', '#ffb88f', '#ffe2b8'])
        if dem:
            stars(g, -500, 2420, -280, 420, 360, a=1.)
            trang(g, 520, 150, 44)
            may_dai(g, -500, 160, 2920, 260, '#a5bce6', .30, 1.8, 4.)

    def peaks(g):
        a = nui(g, 520, 420, '#3c558c' if dem else '#a58ab4', 'alp', .0021, '#7f98c8' if dem else '#e8b4b0', 760, gai=.7, step=26)
        suon(g, a, '#2c4274' if dem else '#7f6a9c', '#d6e4fb' if dem else '#ffd6c0', 'sườn alp', 240, .8, -1)
        tuyet_dinh(g, a, 150, '#e6effd' if dem else '#fff0e4', '#9fb6e0' if dem else '#d9a5b4', 'alp')

    def valley(g):
        """Sườn đối diện phủ thông, đáy thung lũng có làng sáng đèn và con suối."""
        c = '#27406f' if dem else '#8f8ab0'
        nui(g, 700, 190, c, 'sườn đối', .0032, mix(c, '#b8cdf0', .35), 940)
        rnd = g.rng('thông xa')
        for i in range(130):
            x = rnd.uniform(-480, 1300)
            y = 640 + rnd.uniform(-40, 130) + 40 * math.sin(x * .004)
            h = rnd.uniform(26, 62)
            thong(g, x, y, h, shade('#1f3560' if dem else '#5f6a94', rnd.uniform(-.14, .16)), f'tx{i}', .36, 4, '#a9c0ea' if dem and i % 3 == 0 else None)
        fill(g, S([(-520, 800), (-100, 780), (300, 770), (620, 790), (760, 830), (400, 900), (-520, 920)]), ['#a9c0ea', '#7f9ad0'] if dem else ['#e8d6e0', '#c9b0c8'])
        for i in range(17):                                                      # làng dưới chân núi
            x, y = rnd.uniform(-120, 470), rnd.uniform(782, 846)
            w = rnd.uniform(26, 40)
            B(g, x, y - w * .6, w, w * .6, '#3a4568' if dem else '#a58a94')
            Q(g, [(x - 5, y - w * .56), (x + w / 2, y - w * 1.12), (x + w + 5, y - w * .56)], '#e6effd' if dem else '#fff3ec')
            if dem or i % 4 == 0:
                B(g, x + w * .3, y - w * .42, w * .26, w * .24, '#ffd27a')
        B(g, 214, 742, 17, 70, '#46527a' if dem else '#a58a94')                  # tháp chuông làng
        Q(g, [(209, 744), (222, 706), (236, 744)], '#e6effd' if dem else '#fff3ec')
        if dem:
            warm(g, 200, 810, 250, '#ffb45e', .34)

    DU = [(620, 866), (1050, 800), (1560, 716), (1330, 640), (960, 580), (1400, 494), (1720, 420), (1500, 350), (1290, 306), (1560, 232), (1840, 170)]

    def slope(g):
        """Sườn tuyết lớn bên phải với lối mòn chữ chi."""
        p = S([(420, 900), (560, 800), (760, 640), (1000, 470), (1200, 270), (1420, 120), (1700, -20), (2100, -200), (2440, -320), (2440, 940), (420, 940)])
        fill(g, p, ['#d9e6fb', '#a5bde6', '#6f8cc4'] if dem else ['#fff3ea', '#f0cfcc', '#b89ac0'], (900, 200), (1500, 940))
        rnd = g.rng('sườn carnia')
        with g.clip(p):
            for i in range(34):                                                  # sống tuyết và vệt gió
                x, y = rnd.uniform(700, 2300), rnd.uniform(60, 860)
                l = rnd.uniform(120, 420)
                g.curve([(x, y), (x + l * .4, y - l * .22), (x + l, y - l * .62)], rnd.uniform(8, 26), rnd.choice(('#ffffff', '#8fa9dc') if dem else ('#ffffff', '#cfa8c0')), .26, blur=5)
            for x, y, s in ((1240, 420, 1.), (1840, 560, 1.4), (1010, 700, .8), (1660, 160, .8), (2060, 260, 1.2), (1420, 590, .6)):      # mỏm đá trơ
                q = S([(x - 70 * s, y + 20 * s), (x - 40 * s, y - 24 * s), (x + 4 * s, y - 44 * s), (x + 60 * s, y - 20 * s), (x + 84 * s, y + 22 * s), (x, y + 34 * s)])
                fill(g, q, ['#4a5f8c', '#24365e'] if dem else ['#8f7f9c', '#5f5478'])
                g.curve([(x - 60 * s, y - 4 * s), (x + 4 * s, y - 46 * s), (x + 70 * s, y - 16 * s)], 9 * s, '#ffffff', .9)
            d = smooth_top(DU, 12)
            for i, (a, q) in enumerate(zip(d, d[1:])):                           # lối mòn: rãnh tối, mép sáng
                w = lerp(24, 5, i / len(d))
                g.line([(a[0], a[1] + w * .3), (q[0], q[1] + w * .3)], w, '#6079b0' if dem else '#b08ab0')
                g.line([(a[0], a[1] - w * .30), (q[0], q[1] - w * .30)], w * .34, '#ffffff', .8)
        for i, (x, y, h) in enumerate(((760, 800, 200), (850, 760, 160), (690, 850, 230), (1130, 690, 130), (1190, 700, 150), (1760, 640, 210), (1850, 660, 240), (1960, 640, 260), (1600, 560, 130), (1300, 540, 100), (2060, 480, 180), (1130, 560, 86), (1460, 420, 84), (1680, 350, 90))):
            thong(g, x, y, h, '#22385f' if dem else '#5a5f84', f'ts{i}', .36, 6, '#eaf2ff' if dem else '#fff0ec')

    def line(g):
        """Chuỗi đèn: bóng người gùi bé xíu đi theo lối, mỗi người một quầng vàng."""
        if not den:
            return
        d = smooth_top(DU, 12)
        for i in range(13):
            u = 26 + i * 5.4 + (g.t * .16) % 5.4
            k = min(len(d) - 2, int(u))
            x, y = (lerp(d[k][j], d[k + 1][j], u - k) for j in (0, 1))
            h = lerp(34, 13, i / 12)
            y += 1.2 * math.sin(g.t * 5 + i)
            E(g, x, y - h * .55, h * .16, h * .42, '#1c2742')
            E(g, x + h * .17, y - h * .66, h * .20, h * .32, '#2f2a30')
            E(g, x, y - h * 1.02, h * .13, h * .14, '#1c2742')
            tu_sang(lambda q, x=x, y=y, h=h: (q.glow(x - h * .3, y - h * .4, h * 2.3, '#ffb04a', .85), E(q, x - h * .3, y - h * .4, h * .11, h * .15, '#fff0b8')))(g)

    def ledge(g):
        """Lối diễn: tuyết giẫm chặt, mép vực trái, dấu chân, vách đá phải."""
        p = R(-500, 850, 2920, 560)
        fill(g, p, ['#e6effd', '#b8cbee', '#8099cc'] if dem else ['#fff6f0', '#f0d6d8', '#c9a8c4'], (0, 850), (0, 1200))
        tex(g, p, 'may', 1.4, .22, 'SoftLight')
        fill(g, S([(-520, 906), (300, 898), (1000, 894), (2440, 890), (2440, 966), (1000, 986), (200, 990), (-520, 1000)]), [('#8fa6d6', .55), ('#7088c0', .45)] if dem else [('#cfa8c0', .5)] * 2)
        rnd = g.rng('dấu chân')
        for i in range(60):
            x, y = rnd.uniform(-460, 2380), rnd.uniform(906, 976)
            E(g, x, y, 17, 6, '#5f78b0' if dem else '#a884a8', .6)
            E(g, x + 2, y + 3, 14, 3, '#f3f8ff', .6)
        if dem:
            pool(g, 1560, 900, 520, 52, '#ffb45e', .5)
        fade_top(g, 846, 866)

    def rock(g):
        """Vách đá phải đọng tuyết, đèn bão treo móc; cọc đánh dấu lối bên trái."""
        p = S([(1560, 912), (1590, 760), (1650, 600), (1640, 420), (1720, 260), (1760, 60), (1900, -330), (2440, -330), (2440, 920)])
        fill(g, p, ['#5a6c98', '#38486f', '#26345a'] if dem else ['#a58fa8', '#7f6c90', '#5f5478'], (1560, 0), (2200, 0))
        tex(g, p, 'dat', 1.8, .5, 'Overlay')
        rnd = g.rng('vách carnia')
        with g.clip(p):
            for i in range(26):
                x, y = rnd.uniform(1580, 2380), rnd.uniform(-200, 880)
                g.line([(x, y), (x + rnd.uniform(-30, 50), y + rnd.uniform(60, 170))], rnd.uniform(3, 8), '#1c2846' if dem else '#5a4a68', .6)
            for i in range(16):
                x, y = 1600 + rnd.uniform(0, 700), rnd.uniform(-100, 840)
                w = rnd.uniform(50, 130)
                fill(g, S([(x - w, y + 8), (x - w * .4, y - 9), (x + w * .5, y - 7), (x + w, y + 6), (x, y + 14)]), ['#ffffff', '#b8cbee'])
        g.line([(1650, 600), (1590, 760), (1560, 912)], 9, '#dfeaff', .7)
        fill(g, S([(1470, 912), (1560, 876), (1700, 862), (1900, 872), (2440, 866), (2600, 1080), (1900, 1060), (1600, 960)]), ['#ffffff', '#a5bce6'] if dem else ['#ffffff', '#e8cdd4'])
        if dem:
            warm(g, 1640, 660, 430, '#ffb45e', .62)
        g.line([(1650, 610), (1606, 598)], 8, '#2f2a30')
        den_bao(g, 1606, 664, 1.05, treo=60)
        for x, h in ((250, 170), (20, 190)):
            contact(g, x, 902, 26, 6, .4)
            g.line([(x, 904), (x + 4, 904 - h)], 13, '#6d5a4c')
            E(g, x + 4, 903 - h, 12, 7, '#ffffff')
            g.line([(x - 5, 904 - h * .6), (x + 13, 906 - h * .6)], 9, '#c9583c')

    def alive(g):
        tu_sang(lambda q: tuyet_roi(q, 90, a=.8, gio=130))(g)
        if den or dem:
            tu_sang(lambda q: q.glow(1606, 664, 190, '#ffc46a', .55 + .05 * math.sin(q.t * 7)))(g)
        if troi == 'may':
            tu_sang(lambda q: [may_dai(q, -500, -200 + i * 230, 2920, 520, '#c4d2f0', .72, 2.2, 3.2, (q.t * (26 + 9 * i), i * 300)) for i in range(4)])(g)

    def near(g):
        c = truoc('#223559' if dem else '#6d6488')
        for i, (x, y, h) in enumerate(((-360, 1500, 1500), (50, 1780, 800))):          # chừa thân người ở 'duoi'
            thong(g, x, y, h, c, f'gần{i}', .40, 7, truoc('#b8cbee' if dem else '#f3dcd8'))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.14, dan_kho(peaks, y1=900), live=True)
    b.layer(.32, dan_kho(valley, y1=940), live=True)
    b.layer(.58, dan_kho(slope, y1=940), live=True)
    b.layer(.59, line, live=True)
    b.layer(1., tu_sang(dan_kho(ledge, y0=800, y1=1400)), live=True)
    b.layer(1., dan_kho(rock, y1=1000), live=True)
    b.layer(1.03, alive, live=True)
    b.layer(1.6, near, blur=12)
    if dem:
        b.light(1606, 664, 520, '#ffb45e', .40, flicker=.08)


# ================================================================ HC-BG-069
@asset('HC-BG-069', 'Chốt núi đá xếp trên biển mây, bếp dã chiến và dây phơi len', era='WW1', basis='chốt trên đỉnh Carnia mùa đông 1916-1917: lều đá xếp khan tựa vách, mái gỗ chặn đá, bếp nồi lớn có ống khói, hầm quân y khoét sau chốt; không vẽ vũ khí, không phù hiệu', look='ww1_lan_dem')
def chot_nui(b, troi='dem', lua=True, tat=9):
    """Bậc đất hẹp trên cao, dưới là biển mây trăng; lều đá bên phải hắt đèn, bếp nồi đỏ lửa trái, dây phơi tất len vắt ngang cao trên đầu. Mark: 'bep' cạnh nồi, 'giua', 'lieu' trước cửa lều đá.
    troi: 'dem' | 'rang'; lua: bếp đỏ; tat: số chiếc tất trên dây."""
    b.floor = 898
    b.mark('bep', 560)
    b.mark('giua', 960)
    b.mark('lieu', 1420)
    dem = troi == 'dem'

    def sky(g):
        g.vgrad(-500, -300, 2920, 960, ['#0c1734', '#1c3164', '#3f5c98', '#8fa6d0'] if dem else ['#4f70b0', '#b895b8', '#ffb08a', '#ffe0ae'])
        if dem:
            stars(g, -500, 2420, -280, 500, 460, a=1.)
            may_dai(g, -500, -260, 2920, 560, '#a5b8ea', .32, 1.4, 2.6)
            trang(g, 1010, 236, 30, khuyet=.5)

    def sea(g):
        """Đỉnh xa nhô như đảo khỏi biển mây."""
        T = '#4a649e' if dem else '#b48fb0'
        a = nui(g, 566, 190, T, 'đảo đá', .0040, mix(T, '#c4d6f6', .5), 700, gai=.8, step=22)
        suon(g, a, '#334c86' if dem else '#8f7aa8', '#c9dafa' if dem else '#ffd2bc', 'đảo', 130, .7, 1)
        tuyet_dinh(g, a, 74, '#e6effd' if dem else '#fff0e4', '#9fb6e0' if dem else '#e0aeb4', 'đảo')
        for j, (y, h, c) in enumerate(((560, 150, '#b4c6ec'), (620, 170, '#cddcf8'), (690, 200, '#a9bde8'), (770, 200, '#8fa6d8')) if dem else ((560, 150, '#ffd6bc'), (620, 170, '#fff0dc'), (690, 200, '#f3c9c0'), (770, 200, '#cfa9c0'))):
            rnd = g.rng(f'biển mây{j}')
            fill(g, R(-520, y + 40, 2960, 400), [c, shade(c, -.10)])
            for i in range(40):
                x = -500 + i * 76 + rnd.uniform(-30, 30)
                r = rnd.uniform(44, 100) * (1 + j * .22)
                yy = y + 46 + rnd.uniform(-12, 12)
                fill(g, O(x, yy, r, r * .42), [shade(c, .22), c], (0, yy - r * .42), (0, yy + r * .3))
        fill(g, R(-520, 860, 2960, 100), ['#7f96cc', '#5f78b4'] if dem else ['#c9a0b8', '#a583a8'])

    def drying(g):
        """Dây phơi cao vắt từ cọc trái tới góc lều: tất, khăn, áo len."""
        a, d = (250, 330), (1470, 372)
        n = 16
        def at(u):
            return lerp(a[0], d[0], u), lerp(a[1], d[1], u) + 46 * math.sin(math.pi * u)
        g.curve([at(i / n) for i in range(n + 1)], 4, '#c9b48c')
        cs = ('#b8503c', '#e2cfa4', '#5f7f9c', '#c98f3c', '#8f9a6a', '#d6c4b0')
        for i in range(tat):
            u = (i + .7) / (tat + .4)
            x, y = at(u)
            s = 5 * math.sin(g.t * 1.3 + i * .9)
            c = cs[i % 6]
            if i % 4 == 2:                                                       # áo len nhỏ
                fill(g, L([(x - 34, y), (x + 34, y), (x + 52 + s, y + 46), (x + 34 + s, y + 52), (x + 28 + s, y + 32), (x + 27 + s, y + 84), (x - 27 + s, y + 84), (x - 28 + s, y + 32), (x - 34 + s, y + 52), (x - 52 + s, y + 46)]), [shade(c, .16), shade(c, -.22)])
                for k in range(3):
                    g.line([(x - 26 + s * k / 3, y + 40 + k * 14), (x + 26 + s * k / 3, y + 40 + k * 14)], 3, shade(c, -.25), .6)
            else:
                fill(g, S([(x - 11, y), (x + 11, y), (x + 11 + s, y + 46), (x + 32 + s, y + 58), (x + 30 + s, y + 72), (x - 4 + s, y + 70), (x - 12 + s, y + 50)]), [shade(c, .16), shade(c, -.22)])
                g.line([(x - 11, y + 9), (x + 11, y + 9)], 4, shade(c, .5), .7)
            B(g, x - 3, y - 9, 6, 15, '#d9c49a')

    def ground_(g):
        fill(g, S([(-520, 850), (300, 846), (1100, 852), (2440, 846), (2440, 1420), (-520, 1420)]), ['#e6effd', '#b4c8ee', '#7f98cc'] if dem else ['#fff3ec', '#f0d2d4', '#c4a0c0'], (0, 846), (0, 1200))
        rnd = g.rng('tuyết chốt')
        fill(g, S([(330, 900), (560, 880), (1000, 886), (1560, 878), (1760, 900), (1500, 960), (900, 978), (420, 950)]), [('#a5906f', .55), ('#7a6a60', .5)])      # nền giẫm trơ đất
        for i in range(70):
            x, y = rnd.uniform(-460, 2380), rnd.uniform(890, 1080)
            E(g, x, y, rnd.uniform(12, 20), rnd.uniform(4, 7), '#5f78b0' if dem else '#a884a8', .5)
        if lua and dem:
            pool(g, 360, 898, 480, 60, '#ff9a4a', .8)
            pool(g, 1560, 900, 420, 50, '#ffb45e', .7)
        fade_top(g, 846, 856)

    def kitchen(g):
        """Bếp dã chiến: thùng lò đá, nồi lớn, ống khói, củi, thùng gỗ làm bàn."""
        timber(g, [(250, 790), (250, 318)], 15, 12, c='#7a6048')               # cọc buộc đầu dây phơi, đứng sau bếp
        contact(g, 300, 902, 210, 13, .5)
        p = S([(130, 904), (136, 800), (180, 776), (420, 776), (464, 800), (470, 904)])
        fill(g, p, ['#8a92a8', '#4f5878'])
        rubble(g, 130, 470, 776, 904, '#8f94a4', 44, 'bếp đá', p, -.45)
        g.line([(170, 780), (164, 470), (150, 452)], 24, '#4a4e60')
        g.line([(164, 780), (158, 474)], 6, '#8f9ab4', .7)
        g.line([(134, 452), (172, 446)], 10, '#3a3e50')
        fill(g, S([(206, 780), (198, 700), (214, 676), (410, 676), (426, 700), (418, 780)]), ['#5e6274', '#2f3244'])                   # nồi lớn
        fill(g, O(312, 678, 104, 17), ['#8a90a4', '#4a4e62'])
        fill(g, O(312, 680, 88, 12), ['#c98f5a', '#8a5a3c'])
        g.line([(368, 680), (420, 590)], 8, '#a5835a')
        E(g, 366, 682, 14, 7, '#6d4c34')
        B(g, 252, 812, 116, 66, '#1c1a24', r=6)
        if lua:
            fill(g, R(258, 818, 104, 58, 5), ['#ffd27a', '#ff7a2c', '#a5341c'], (0, 878), (0, 818))
        for k in range(5):
            g.line([(260 + k * 24, 812), (260 + k * 24, 878)], 5, '#2a2632')
        go_tron(g, -40, 100, 816, 902, 29, '#8a6a4c', 'củi chốt', 0)
        hom(g, 500, 902, 130, 70, '#a07a50', 'hòm chốt')
        if dem:
            nhuom(g, a=.20)
        if lua:
            warm(g, 310, 850, 420, '#ff9a4a', .55)

    def hut(g):
        """Lều đá xếp tựa vách, mái ván chặn đá phủ tuyết, cửa chăn vén hắt đèn, ô cửa sổ con."""
        w = S([(1980, 910), (1960, 520), (2020, 240), (2140, -20), (2300, -330), (2460, -330), (2460, 920)])
        fill(g, w, ['#5f7098', '#2f3e66'] if dem else ['#a58fa8', '#6d5c80'])
        tex(g, w, 'dat', 1.8, .4, 'Overlay')
        p = L([(1470, 904), (1486, 560), (2060, 520), (2080, 904)])
        fill(g, p, ['#8a94ac', '#515c7c'])
        rubble(g, 1470, 2080, 520, 904, '#939aac', 58, 'lều đá', p, -.45)
        q = cua_vom(g, 1610, 904, 130, 262, '#6d5a4c', ['#ffd890', '#f0a24c'], False, 0)
        with g.clip(L(q)):
            B(g, 1540, 700, 150, 10, '#8a5a34')
            for k in range(4):
                B(g, 1552 + k * 32, 676, 22, 24, ('#a5603c', '#c9a25c')[k % 2])
            fill(g, S([(1540, 640), (1590, 640), (1572, 760), (1556, 910), (1530, 910)]), ['#8f7a5c', '#5e4c3a'])                    # chăn vén
        g.line([(1540, 640), (1682, 640)], 20, '#5e4834')
        for x in (1544, 1677):
            g.line([(x, 640), (x, 904)], 14, '#5e4834')
        fill(g, R(1790, 690, 74, 60), ['#ffdf9c', '#f0a850'])
        g.line([(1827, 690), (1827, 750)], 5, '#4a3a2c')
        g.line([(1784, 754), (1872, 754)], 10, '#5e4834')
        r_ = L([(1420, 590), (1440, 560), (1700, 448), (2100, 420), (2110, 520), (2090, 536)])
        fill(g, r_, ['#7a6450', '#4a3c34'])
        for k in range(7):
            g.line([(1434 + k * 100, 584 - k * 8), (1560 + k * 84, 506 - k * 12)], 4, '#3a2e2a', .6)
        fill(g, S([(1410, 578), (1440, 540), (1690, 424), (2110, 392), (2120, 470), (1760, 500), (1520, 560)]), ['#ffffff', '#b4c8ee'] if dem else ['#ffffff', '#f0d2d4'])
        for x, y in ((1560, 500), (1720, 440), (1900, 420)):
            fill(g, S([(x - 34, y + 10), (x - 20, y - 16), (x + 16, y - 20), (x + 38, y + 6), (x, y + 18)]), ['#a5aec4', '#5f6a8c'])
        g.line([(1470, 566), (1470, 520)], 9, '#6d5a4c')                         # móc dây phơi, đèn bão
        den_bao(g, 1500, 690, 1., treo=70)
        if dem:
            warm(g, 1600, 780, 460, '#ffb45e', .46)

    def alive(g):
        if lua:
            tu_sang(lambda q: (q.glow(310, 850, 240, '#ff8a3c', .42 + .06 * math.sin(q.t * 9)), q.glow(1500, 690, 170, '#ffc46a', .5)))(g)
            tu_sang(lambda q: (steam(q, 312, 668, 190, 80, '#f3f6ff', .42, 8), smoke(q, 148, 446, 260, 22, '#b8c6e8', .34, 8, .08, key='ống khói chốt', wind=90)))(g)
        tu_sang(lambda q: tuyet_roi(q, 46, a=.7, gio=150))(g)

    def near(g):
        c = truoc('#44557f' if dem else '#8f7a94')
        for x, y, r in ((-120, 1130, 230), (160, 1230, 170), (2130, 1180, 240)):
            fill(g, S([(x - r, y + r * .6), (x - r * .7, y - r * .3), (x, y - r * .6), (x + r * .8, y - r * .2), (x + r, y + r * .6)]), [shade(c, .3), c])

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.16, dan_kho(sea, y1=960), live=True)
    b.layer(.97, tu_sang(drying), live=True)
    b.layer(1., dan_kho(ground_, y0=800, y1=1400), live=True)
    b.layer(1., dan_kho(kitchen, y0=380, y1=920), live=True)
    b.layer(1., dan_kho(hut, y1=930), live=True)
    b.layer(1.03, alive, live=True)
    b.layer(1.6, near, blur=12)
    if dem:
        b.light(310, 840, 420, '#ff9a4a', .30, flicker=.16)
        b.light(1600, 770, 420, '#ffb45e', .30, flicker=.05)


# ================================================================ HC-BG-070
@asset('HC-BG-070', 'Kho hàng dưới thung lũng, dãy gùi chờ và cửa kho mở ra đêm tuyết', era='WW1', basis='kho tiếp vận trong nhà chứa cỏ khô vùng Carnia, 1917: khung gỗ thông lớn, sàn ván, bao bột, gùi đan (gerla) của phụ nữ khuân hàng, đèn bão, sổ cái; đồ bày dựng theo suy đoán', look='cq_dem_vay')
def kho_carnia(b, troi='dem', gui=12, trong=False):
    """Nhìn chéo vào lòng kho cao như con tàu úp: cửa kho đôi mở toang giữa phải ra làng tuyết xanh, dãy gùi xếp trên bục dài, bàn sổ cái có đèn bão sát trái. Mark: 'so' cạnh bàn sổ, 'giua', 'cua' trước cửa kho.
    troi: 'dem' | 'sang' (8 giờ, nắng lùa); gui: số gùi trên bục (tối đa 12); trong: kho đã trống, thu 1917."""
    b.floor = 898
    b.mark('so', 560)
    b.mark('giua', 960)
    b.mark('cua', 1370)
    dem = troi == 'dem'
    X0, X1, Y0 = 1090, 1560, 330

    def outside(g):
        """Ngoài cửa: đường làng tuyết, nhà sáng đèn, núi."""
        g.vgrad(300, 200, 1700, 500, ['#152654', '#3a5696', '#7f9ad0'] if dem else ['#8fbade', '#d6e6ea', '#fff0cc'])
        if dem:
            stars(g, 1050, 1620, 300, 480, 40, a=1.)
        a = nui(g, 600, 170, '#3c558c' if dem else '#a5b8d0', 'ngoài kho', .006, '#8fa6d8' if dem else '#e6eef6', 760, x0=300, x1=2000, gai=.7)
        tuyet_dinh(g, a, 60, '#e6effd', '#9fb6e0', 'ngoài kho')
        fill(g, R(300, 690, 1700, 240), ['#b4c8f0', '#7f98d0'] if dem else ['#ffffff', '#dbe6f0'])
        for x, y, w in ((820, 708, 74), (950, 724, 104), (1120, 716, 92), (1260, 700, 66), (1420, 706, 78), (1520, 730, 110)):
            B(g, x, y - w * .62, w, w * .62, '#4a5478' if dem else '#b09a88')
            Q(g, [(x - 10, y - w * .58), (x + w / 2, y - w * 1.12), (x + w + 10, y - w * .58)], '#eef4ff')
            B(g, x + w * .32, y - w * .42, w * .24, w * .25, '#ffd27a' if dem else '#5a6a80')
        fill(g, S([(1240, 760), (1330, 752), (1400, 790), (1560, 900), (1080, 900), (1200, 810)]), ['#8fa6dc', '#6f88c4'] if dem else ['#e2e9f2', '#c4d0de'])
        for i, (x, y, h) in enumerate(((1290, 786, 66), (1330, 800, 74), (1378, 818, 84))):
            bong_nguoi(g, x, y, h, '#26304e' if dem else '#5e5a64', f'k{i}', '#8a6a58')
            E(g, x + h * .16, y - h * .60, h * .15, h * .24, '#3f2f2c')

    P = Persp(1210, 520, 900)

    def barn(g):
        """Vách ván đứng, cửa kho hai cánh, vì kèo lớn, gác cỏ khô."""
        W0 = '#a57c50'
        p = cut(R(-500, -300, 2920, 1220), R(X0, Y0, X1 - X0, 700))
        planks_v(g, -500, 2420, -300, 910, 62, W0, 'vách kho', path=p)
        fill(g, p, [('#140c10', .10), ('#140c10', .34)], (1300, 600), (-300, 100))
        for x0, x1, k in ((X0 - 236, X0 - 6, -1), (X1 + 6, X1 + 236, 1)):        # hai cánh cửa mở ép vách
            planks_v(g, x0, x1, Y0 - 6, 896, 38, '#b88a58', f'cánh{k}')
            for y in (Y0 + 40, 820):
                B(g, x0 + 6, y, x1 - x0 - 12, 26, '#8a6238', k=.3)
            g.line([(x0 + 16, 818), (x1 - 16, Y0 + 66)], 20, '#8a6238', cap='butt')
            for y in (Y0 + 52, 832):
                for x in (x0 + 26, x1 - 26):
                    E(g, x, y, 5, 5, '#3a2c28')
        for pts in ([(X0 - 14, 900), (X0 - 14, Y0 - 20)], [(X1 + 14, 900), (X1 + 14, Y0 - 20)], [(X0 - 50, Y0 - 24), (X1 + 50, Y0 - 24)]):
            timber(g, pts, 40, 40, c='#7a5636')
        for x in (-60, 700, 1880):                                               # cột cái, xà, chống xiên
            timber(g, [(x, 906), (x, -300)], 50, 50, c='#7a5636')
            for sg in (-1, 1):
                timber(g, [(x, 300), (x + sg * 170, 116)], 26, 26, c='#7a5636')
        timber(g, [(-520, 110), (2440, 110)], 56, 56, c='#86603c')
        if not trong:                                                            # cỏ khô tràn khỏi gác
            fill(g, S([(-520, 92), (-300, 0), (100, -40), (560, -20), (880, 40), (960, 92), (860, 104), (-520, 104)]), ['#d6b05c', '#8f6c34'])
            rnd = g.rng('cỏ gác')
            for i in range(260):
                x = rnd.uniform(-500, 950)
                y = rnd.uniform(20, 100)
                g.line([(x, y), (x + rnd.uniform(-26, 26), y + rnd.uniform(8, 44))], 2.6, shade('#d6b05c', rnd.uniform(-.4, .3)), .8)
        if dem:
            falloff(g, 620, 680, 1700, '#0c0a18', .38, inner=.32)
            warm(g, 520, 660, 980, '#ffb45e', .85)
        else:
            warm(g, 1300, 600, 900, '#fff0c4', .5)

    def shelf(g):
        """Bục dài với dãy gùi; bao, hòm, cuộn len xếp vách trái."""
        contact(g, 890, 884, 190, 9, .5)
        B(g, 700, 826, 372, 18, '#94683e', k=.3)
        for x in (716, 880, 1044):
            B(g, x, 844, 18, 48, '#6d4a2c', k=.3)
        n = min(gui, 12)
        cs = ('#c4965a', '#b0824a', '#d0a468')
        for i in range(n):
            row, k = (0, i) if i < 6 else (1, i - 6)
            x = 736 + k * 58 + row * 0
            y = 826 if row == 0 else 742
            if row == 1 and k == 0:
                B(g, 700, 742, 372, 13, '#94683e', k=.3)
            if row == 1:
                y = 742
            c = cs[i % 3]
            p = S([(x - 18, y), (x - 27, y - 66), (x + 27, y - 66), (x + 18, y)])
            fill(g, p, [shade(c, .2), shade(c, -.28)], (x - 27, 0), (x + 27, 0))
            with g.clip(p):
                for j in range(7):
                    g.curve([(x - 28, y - 6 - j * 10), (x, y - 2 - j * 10), (x + 28, y - 6 - j * 10)], 3, shade(c, -.36), .6)
                for j in range(-3, 4):
                    g.line([(x + j * 7, y), (x + j * 9, y - 68)], 2.2, shade(c, .3), .6)
            E(g, x, y - 66, 27, 6, shade(c, -.45))
            if not trong:
                E(g, x - 7, y - 70, 13, 9, ('#e6cfa0', '#b8503c', '#8f9cb0')[i % 3])
                E(g, x + 9, y - 72, 11, 9, ('#c98f4c', '#e2d6bc', '#c4a47c')[i % 3])
            g.curve([(x + 20, y - 60), (x + 31, y - 34), (x + 18, y - 8)], 4, '#6d4a2c')
        if dem:
            nhuom(g, '#2a1c2c', .34)
            warm(g, 700, 760, 420, '#ffc070', .5)

    def floor(g):
        floor_planks(g, 850, 1390, 1210, 520, '#a87c50', key='sàn kho', across=False)
        if dem:
            falloff(g, 760, 880, 1500, '#0c0a18', .30, inner=.34, sy=.7)
            pool(g, 560, 906, 760, 100, '#ffb45e', .95)
            soft(g, L([(1100, 856), (1550, 856), (1760, 1120), (1010, 1120)]), '#8fb0ff', .34, 20, 'Screen')
        else:
            soft(g, L([(1100, 856), (1550, 856), (1500, 1160), (700, 1160)]), '#fff0c4', .62, 16, 'Screen')
        fill(g, S([(1086, 868), (1200, 856), (1460, 858), (1570, 870), (1500, 888), (1330, 880), (1180, 892)]), ['#ffffff', '#c4d4f0'])      # tuyết bay qua ngưỡng
        fade_top(g, 846, 858)

    def table(g):
        """Bàn sổ cái: đèn bão, sổ mở, lọ mực, chồng giấy; bao tải và hòm hai bên."""
        contact(g, 260, 904, 260, 13, .5)
        B(g, 50, 778, 410, 24, '#9c6c40', k=.3)
        for x in (72, 418):
            B(g, x, 802, 24, 102, '#7a5030', k=.3)
        B(g, 96, 846, 326, 13, '#6d482c')
        fill(g, S([(180, 778), (186, 754), (256, 744), (264, 762), (274, 744), (344, 752), (352, 778)]), ['#fbf0d0', '#cdb98c'])
        for k in range(5):
            g.line([(196, 756 + k * 4), (252, 751 + k * 4)], 1.8, '#6d5236', .7)
            g.line([(278, 751 + k * 4), (336, 757 + k * 4)], 1.8, '#6d5236', .7)
        B(g, 126, 752, 24, 26, '#2f3a4c', r=4, k=.3)
        g.line([(138, 754), (164, 706)], 3.4, '#e6dcc4')
        for k in range(4):
            B(g, 60 + k * 3, 770 - k * 6, 52, 6, '#e6d6b0' if k % 2 else '#c9b485')
        den_bao(g, 410, 778, 1.25)
        if not trong:
            bao(g, -190, 906, 170, 110, '#d0bc94')
            bao(g, -70, 906, 150, 96, '#bda57c')
            bao(g, -140, 804, 150, 92, '#dcc9a2')
            hom(g, 1660, 906, 190, 96, '#a57848', 'hòm kho', 30, 16)
            hom(g, 1690, 794, 140, 72, '#b88a54', 'hòm kho nhỏ')
            bao(g, 1850, 908, 160, 104, '#c9b388')
            for i, (x, c) in enumerate(((1704, '#b8503c'), (1746, '#e2cfa4'), (1790, '#5f7f9c'))):
                E(g, x, 714 - (i % 2) * 6, 26, 21, c)
                for k in range(4):
                    g.curve([(x - 20, 708 + k * 6), (x, 716 + k * 5), (x + 20, 706 + k * 6)], 2.4, shade(c, -.3), .7)
        if dem:
            nhuom(g, '#2a1c2c', .38)
            warm(g, 410, 740, 460, '#ffc070', .75)

    def alive(g):
        def ve(q):
            if dem:
                q.glow(410, 742, 190, '#ffcf7a', .62 + .05 * math.sin(q.t * 8))
            with q.clip(R(X0, Y0, X1 - X0, 570)):
                tuyet_roi(q, 50, 1060, 1600, 300, 900, a=.95, r=3., sp=.13)
            if not dem:
                shaft(q, [(X0, Y0), (X1, Y0), (X1 - 60, 960), (X0 - 420, 1010)], '#fff0c4', .24)
                bui(q, 700, 1500, 380, 880, 50, '#fff6da', .9, 2.2)
        tu_sang(ve)(g)

    def near(g):
        fill(g, R(1960, -300, 120, 1740), [truoc('#6d4a30'), truoc('#3f2a1e')], (1960, 0), (2080, 0))
        rope(g, (1960, 420), (2500, 700), 26, truoc('#a5834f'), 60)
        fill(g, S([(-520, 1420), (-520, 1090), (-260, 1030), (60, 1080), (160, 1420)]), [truoc('#b89c70'), truoc('#6d5840')])

    b.layer(.40, dan_kho(outside, x0=300, y0=200, x1=2000, y1=930), live=True)
    b.layer(.72, barn)
    b.layer(.90, dan_kho(shelf, 600, 600, 1200, 920, 1.2) if dem else shelf, live=dem)
    b.layer(1., floor)
    b.layer(1., dan_kho(table, y0=560, y1=940, k=1.) if dem else table, live=dem)
    b.layer(1.01, alive, live=True)
    b.layer(1.6, near, blur=13)
    if dem:
        b.light(410, 740, 640, '#ffb45e', .44, flicker=.08)


# ================================================================ HC-BG-071
@asset('HC-BG-071', 'Trại lê Flanders, cây lê già giữa sân gạch', era='WW1', basis='trại vườn vùng Poperinge, Flanders: nhà dài một tầng gạch vàng xỉn, mái ngói vảy đỏ, cửa chớp gỗ, sân gạch; nhà xây lại sau 1919; trại Verhaege và cây lê là hư cấu', look='trung_tinh')
def trai_le(b, thoi=1975, troi='ngay'):
    """Sân gạch rộng, cây lê đen lệch phải giữa một ô cỏ chữ nhật, lối mòn vòng hẳn qua nó; nhà trại dài chạy sau. Diễn trước cây. Mark: 'cua' trái gần cửa nhà, 'giua', 'le' cạnh ô cỏ.
    thoi: 1919 (chưa có nhà: bậc cửa trơ, lều bạt, hàng cọc) | 1953 (nhà mới, cây ra hoa) | 1975 (cây trụi, cột điện, ăng ten); troi: 'ngay' | 'chieu' | 'dem'."""
    b.floor = 898
    b.mark('cua', 480)
    b.mark('giua', 900)
    b.mark('le', 1240)
    dem, cu = troi == 'dem', thoi < 1950
    TX = 1500

    def sky(g):
        q = dict(ngay=['#93b0c4', '#c9d6d6', '#eeecdc', '#f6efda'], chieu=['#7f8cb4', '#dca898', '#ffc98a', '#ffe2ae'], dem=['#0e1836', '#22386c', '#4f6a9c'])[troi]
        g.vgrad(-500, -300, 2920, 960, q)
        if dem:
            stars(g, -500, 2420, -280, 480, 300, a=1.)
            trang(g, 760, 130, 38)
        else:
            may_dai(g, -500, -200, 2920, 520, '#ffffff', .6, 2., 3.6)
            may_dai(g, -500, 180, 2920, 320, '#a5aeb8' if troi == 'ngay' else '#c98f8c', .34, 2.2, 4.6)

    def far(g):
        """Đồng phẳng, hàng dương dáng cột, tháp chuông làng, dãy lê thấp."""
        T = (lambda c: mix(c, '#1c2c54', .74)) if dem else (lambda c: mix(c, '#cdd3cc', .30))
        fill(g, R(-500, 596, 2920, 360), [T('#a5a878'), T('#8f8f5c')])
        rnd = g.rng('đồng flanders')
        for k in range(46):                                                      # luống cày hội tụ về chân trời
            x = -2600 + k * 200
            g.line([(1000 + (x - 1000) * .10, 598), (x, 950)], 7, T(shade('#8f8f5c', (-.18, .16)[k % 2])), .5)
        for i in range(44):
            x = -480 + i * 68
            h = rnd.uniform(70, 130) if not cu else rnd.uniform(12, 40)
            g.line([(x, 602), (x + 4, 602 - h)], 5, T('#6d6458'))
            if not cu:
                E(g, x + 4, 602 - h * .62, 9, h * .42, T(shade('#7a7a5c', rnd.uniform(-.1, .16))))
        if not cu:
            B(g, 1130, 470, 32, 134, T('#b0937c'), k=.2)
            Q(g, [(1122, 472), (1146, 396), (1170, 472)], T('#6a6a74'))
            for x, w in ((1060, 60), (1176, 74), (1262, 60)):
                B(g, x, 570, w, 34, T('#b08a74'), k=.2)
                Q(g, [(x - 5, 572), (x + w / 2, 544), (x + w + 5, 572)], T('#a5644c'))
        for y in (626, 654, 692):                                                # hàng lê lùi xa
            for i in range(40):
                x = 940 + i * 46 * (1 + (y - 620) / 260)
                h = 26 + (y - 620) * .5
                if cu:
                    g.line([(x, y), (x, y - h * .8)], 3, T('#d9cfb0'))
                    continue
                g.line([(x, y), (x, y - h)], 3 + (y - 620) * .03, T('#5e5048'))
                for a in (-1, 1):
                    g.curve([(x, y - h * .5), (x + a * h * .36, y - h * .66), (x + a * h * .42, y - h * 1.1)], 2.2, T('#6d5e52'))
                if thoi == 1953:
                    E(g, x, y - h * .8, h * .42, h * .34, T('#fbf2ee'), .85)

    def house(g):
        """Nhà trại thấp dài: gạch, ngói đỏ, cửa chớp, cửa ra vào, kho cỏ nối bên."""
        if cu:
            fill(g, L([(150, 856), (460, 856), (470, 876), (140, 876)]), ['#c4bca8', '#8f8878'])         # bậc cửa không còn nhà
            fill(g, L([(176, 838), (434, 838), (444, 857), (166, 857)]), ['#d6cdb8', '#a59c8a'])
            bricks(g, 60, 150, 790, 868, '#a56a50', 34, 17, 'tường trơ', path=L([(60, 868), (60, 806), (92, 790), (110, 818), (134, 826), (150, 868)]))
            bricks(g, 470, 620, 760, 868, '#a56a50', 34, 17, 'tường trơ 2', path=L([(470, 868), (478, 800), (510, 760), (552, 790), (572, 836), (620, 868)]))
            leu(g, -250, 866, 330, 240, '#a59c7c', 'lều achiel', '#ffc46a' if dem else None)
            if dem:
                nhuom(g, a=.36)
            return
        x0, x1, y0, y1 = -520, 1000, 600, 852
        c = '#c98f68' if thoi == 1953 else '#b58466'
        bricks(g, x0, x1, y0, y1, c, 36, 15, 'nhà trại', -.22)
        fill(g, R(x0, 806, x1 - x0, 48), ['#5a5c60', '#44464c'])                 # chân tường quét hắc ín
        mai_nhin_ngang(g, x0 - 60, x1 + 34, 372, y0 + 12, 90, '#c0684a' if thoi == 1953 else '#a55c46', 'ngói flanders', 10, 60)
        for x in (150, 690):                                                     # ống khói
            bricks(g, x, x + 64, 300, 392, c, 22, 12, f'ok{x}', -.25)
            B(g, x - 7, 292, 78, 14, shade(c, -.2), k=.2)
        for x in (60, 760):                                                      # cửa sổ mái
            fill(g, R(x - 34, 452, 68, 64), ['#f0e6d0', '#cdbf9f'])
            B(g, x - 22, 464, 44, 48, '#ffd98a' if dem else '#4a5864')
            Q(g, [(x - 48, 456), (x, 412), (x + 48, 456)], '#8a4c3a', k=.2)
        g_c = '#5f8a7a' if thoi == 1953 else '#7f9a8c'
        for x in (-330, -110, 110, 560, 780):
            cua_so(g, x, 648, 84, 112, '#f3ead4', o=(2, 3), chop=g_c, sang='#ffd98a' if dem and x in (110, 560) else None)
        B(g, 340, 622, 118, 232, '#f3ead4', k=.2)                                # cửa vào
        planks_v(g, 354, 444, 668, 852, 22, g_c, 'cửa trại')
        B(g, 354, 634, 90, 28, '#ffd98a' if dem else '#5a6874')
        E(g, 432, 766, 5, 5, '#e2c06a')
        B(g, 326, 846, 146, 18, '#c4bcaa', k=.2)
        if thoi == 1975:
            g.line([(720, 300), (720, 196)], 5, '#4a4c52')                       # ăng ten
            for k in range(5):
                g.line([(690 + k * 3, 206 + k * 12), (750 - k * 3, 206 + k * 12)], 3.4, '#4a4c52')
            foliage(g, 250, 836, 40, 30, '#8f9a6a', 'chậu', 40, 9)
            for i in range(26):
                E(g, -480 + i * 58, 612 + (i * 7 % 5), 14, 5, '#7a8a5c', .5)     # rêu diềm mái
        if dem:
            nhuom(g, '#1f2f5e', .52)
            for x in (152, 602):
                warm(g, x, 704, 260, '#ffc46a', .6)

    def yard(g):
        """Sân gạch xếp nghiêng, ô cỏ chữ nhật quanh gốc lê, lối mòn sáng vòng tránh."""
        c = '#b08068' if not cu else '#8f7a5c'
        if cu:
            ground(g, 846, c, pebbles=120, a=.34)
            for i in range(11):                                                  # hàng cọc đánh dấu
                x = 760 + i * 128
                g.line([(x, 900 - i % 2 * 12), (x + 3, 822 - i % 2 * 12)], 8, '#dccfae')
                Q(g, [(x + 3, 826 - i % 2 * 12), (x + 34, 836 - i % 2 * 12), (x + 3, 848 - i % 2 * 12)], '#c9583c')
        else:
            fill(g, R(-500, 846, 2920, 560), [c, shade(c, -.30)], (0, 846), (0, 1200))
            P = Persp(960, 560, 898)
            rnd = g.rng('gạch trại')
            for j in range(26):
                s0, s1 = 1 / lerp(1.18, .5, j / 26), 1 / lerp(1.18, .5, (j + 1) / 26)
                for i in range(-26, 27):
                    x = i * 70 + (j % 2) * 35
                    q = [P(x + 2, 0, s1), P(x + 68, 0, s1), P(x + 68, 0, s0 * 1.004), P(x + 2, 0, s0 * 1.004)]
                    if q[1][0] < -520 or q[0][0] > 2440:
                        continue
                    k = shade(c, rnd.uniform(-.18, .15))
                    fill(g, L(q), [k, shade(k, -.08)])
        fill(g, S([(-520, 930), (300, 884), (820, 886), (1060, 930), (1180, 1010), (1500, 1046), (1900, 1010), (2440, 940), (2440, 1010), (1900, 1090), (1450, 1130), (1060, 1080), (900, 980), (720, 934), (300, 932), (-520, 1010)]), [('#e6cdb0', .55)] * 2)      # lối mòn sáng vòng tránh cây
        p = L([(1190, 868), (1830, 868), (1900, 966), (1130, 966)])
        fill(g, p, ['#9aa05a', '#6f7a40'] if thoi != 1919 else ['#8a7c58', '#6d6244'])
        tex(g, p, 'dat', 1., .3, 'Overlay')
        grass(g, 1150, 1880, 968, 26, '#8f9a4c' if not cu else '#8f8560', 'cỏ lê', 170)
        grass(g, 1190, 1830, 872, 18, '#8f9a4c' if not cu else '#8f8560', 'cỏ lê sau', 120)
        if dem:
            nhuom(g, '#1f2f5e', .54)
        fade_top(g, 842, 854)

    def tree(g):
        """Cây lê: thân xoắn đen, cành khẳng khiu; 1953 nở trắng, 1919 còn non có nụ, 1975 già."""
        h = {1919: 430, 1953: 640}.get(thoi, 720)
        w = {1919: 26, 1953: 48}.get(thoi, 66)
        soft(g, O(TX - 80, 914, 260, 20), '#1a1416', .34, 12)
        bare_tree(g, TX, 896, h, 'cây lê verhaege', '#3c322f' if not dem else '#262a3c', w=w, spread=33, levels=7)
        re_ = smooth_top([(TX - w * 1.6, 924), (TX - w * .76, 900), (TX - w * .50, 852), (TX - w * .42, 790)]) + smooth_top([(TX + w * .42, 790), (TX + w * .52, 852), (TX + w * .84, 902), (TX + w * 1.7, 922)])
        fill(g, L(re_ + [(TX + w * .5, 916), (TX, 922), (TX - w * .6, 914)]), ['#3c322f', '#2f2826'] if not dem else ['#262a3c', '#1c2032'])
        rnd = g.rng('nụ')
        for x, y in ngon_canh(g, TX, 896, h, 'cây lê verhaege', 33, 7):
            if cu:
                E(g, x, y, 4, 5.5, '#b8cf7a' if not dem else '#8fa0b8')
        grass(g, TX - w * 2.4, TX + w * 2.4, 932, 24, '#8f9a4c' if not cu else '#8f8560', 'cỏ gốc', 60)
        if dem:
            nhuom(g, a=.2)

    def bloom(g):
        """Hoa lê trắng năm 1953, đặt đúng đầu cành."""
        rnd = g.rng('hoa lê')
        for x, y in ngon_canh(g, TX, 896, 640, 'cây lê verhaege', 33, 7):
            for _ in range(4):
                E(g, x + rnd.uniform(-24, 24), y + rnd.uniform(-16, 20), rnd.uniform(6, 13), rnd.uniform(5, 10), rnd.choice(('#ffffff', '#fdf3f0', '#e9d9de', '#fff9ec')), .9)
        if dem:
            nhuom(g, a=.4)

    def props(g):
        if thoi == 1975:
            timber(g, [(1960, 906), (1960, -300)], 24, 20, c='#7a6654')          # cột điện gỗ
            g.line([(1900, 60), (2020, 60)], 13, '#6d5a4a')
            for x in (1908, 2012):
                E(g, x, 50, 7, 10, '#dfe3e6')
                g.curve([(x, 46), (1200, 210), (330, 330)] if x < 1960 else [(x, 46), (2300, 100), (2500, 40)], 2.6, '#3a3c44', .8)
            contact(g, 1770, 902, 60, 7, .35)
        if not cu:
            contact(g, 90, 902, 130, 10, .4)                                     # ghế gỗ và thúng lê bên cửa
            B(g, -20, 838, 220, 13, '#a58460', k=.3)
            for x in (0, 168):
                B(g, x, 851, 13, 50, '#86684a', k=.3)
            sot(g, 262, 904, 84, 58, '#b08a50', 'thúng lê', '#c4b85c')
            if dem:
                nhuom(g, a=.3)

    def alive(g):
        if not cu:
            smoke(g, 722, 286, 230, 22, '#eef0ee' if not dem else '#8f9cc0', .34, 8, .06, key='khói trại', wind=120)
        for i in range(4):
            u = (g.t * .04 + i * .11) % 1.
            x, y = lerp(-200, 2200, u), 170 + 30 * math.sin(i * 2 + g.t * .6)
            f = 7 * math.sin(g.t * 7 + i)
            g.curve([(x - 14, y - f), (x, y), (x + 14, y - f)], 3, '#3a3c44', .7)
        if thoi == 1953:
            for i in range(9):
                u = (g.t * .08 + i * .11) % 1.
                E(g, TX - 260 + i * 60 + 40 * math.sin(u * 8 + i), lerp(420, 900, u), 5, 3, '#ffffff', .9, rot=90 * math.sin(u * 6 + i))

    def near(g):
        c = truoc('#6d5a4c' if not dem else '#2c3044')
        fill(g, R(-520, 1010, 900, 420), [shade(c, .2), c])
        for i in range(9):
            g.line([(-470 + i * 96, 1420), (-470 + i * 96, 900)], 40, shade(c, .1 * math.sin(i)))
        g.line([(-520, 970), (360, 970)], 34, shade(c, .15))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.24, dan_kho(far, y1=950), live=True)
    b.layer(.74, house)
    b.layer(.75, alive, live=True)
    b.layer(1., yard)
    b.layer(1., tree)
    if thoi == 1953:
        b.layer(1., dan_kho(bloom, 1000, 100, 2000, 900, 1.), live=True)
    b.layer(1., props)
    b.layer(1.6, near, blur=13)


# ================================================================ HC-BG-072
@asset('HC-BG-072', 'Đồng hoang Flanders tháng hai 1919, hố nước soi trời', era='WW1', basis='vùng Ypres đầu năm 1919 khi dân trở về: đồng đất xám lỗ chỗ hố nước, gốc cây cháy, đường lát ván, bậc cửa còn lại của nhà; không vẽ khí tài hay di hài', look='ww1_ben_cang')
def dong_hoang(b, nang=.6, troi='sang'):
    """Chân trời thấp, trời chiếm hai phần ba, hố nước tròn như gương vỡ dẫn mắt tới cái cây duy nhất còn nụ. Mark: 'van' đầu đường ván, 'giua', 'bac' cạnh bậc cửa không nhà.
    nang 0..1: khe nắng sau cây; troi: 'sang' | 'chieu'."""
    b.floor = 898
    b.mark('van', 480)
    b.mark('giua', 940)
    b.mark('bac', 1430)
    chieu = troi == 'chieu'
    C1, C2 = ('#aab4be', '#dfe3de') if not chieu else ('#a58f9c', '#ffd2a0')

    def sky(g):
        g.vgrad(-500, -300, 2920, 1020, ['#5f6e80', '#8b99a6', C1, C2])
        may_dai(g, -500, -280, 2920, 520, '#4f5c6e', .85, 2.2, 3.2)
        may_dai(g, -500, 60, 2920, 420, '#c9d0d2', .7, 2., 4.6)
        may_dai(g, -500, 300, 2920, 300, '#77848f', .55, 1.8, 5.)
        if nang > 0:
            g.glow(1240, 560, 620, '#fff0c4', .75 * nang)
            for i, (a, d) in enumerate(((1000, 1100), (1180, 1290), (1380, 1520))):
                soft(g, L([(1190 + i * 40, 200), (1230 + i * 50, 200), (d, 680), (a, 680)]), '#fff6da', .55 * nang, 14)
            fill(g, O(1240, 610, 560, 20), [('#fff6d8', .8 * nang)] * 2, blur=16)

    def far(g):
        rnd = g.rng('gốc xa')
        nui(g, 640, 22, '#8f979c', 'gò flanders', .004, '#a5a89c', 700)
        for i in range(70):
            x = rnd.uniform(-480, 2400)
            h = rnd.uniform(14, 54)
            if 1180 < x < 1330:
                continue
            g.line([(x, 640), (x + rnd.uniform(-6, 6), 640 - h)], rnd.uniform(2, 5), '#6d747c')
        for x, w, h in ((420, 90, 60), (520, 40, 96), (1900, 120, 54)):          # tường làng còn trơ
            Q(g, [(x, 642), (x, 642 - h * .7), (x + w * .2, 642 - h), (x + w * .42, 642 - h * .52), (x + w * .7, 642 - h * .8), (x + w, 642 - h * .3), (x + w, 642)], '#7c838a')

    HO = ((760, 690, 150, 11), (1130, 676, 110, 7), (1560, 700, 190, 13), (330, 712, 170, 14), (1000, 742, 250, 22), (1880, 748, 230, 22), (60, 772, 230, 25), (560, 796, 250, 28), (1420, 800, 290, 32), (2160, 820, 220, 30))

    def field(g):
        """Đất bùn xám nâu, vành hố, mặt nước là một mảnh trời lật ngược."""
        g.vgrad(-500, 644, 2920, 320, ['#97968c', '#7f7a6c', '#655c50'])
        tex(g, R(-500, 644, 2920, 320), 'dat', 1.2, .4, 'Overlay', sx=2.4)
        rnd = g.rng('bùn')
        for _ in range(160):
            x, y = rnd.uniform(-480, 2400), 652 + 240 * rnd.random() ** 1.5
            k = (y - 600) / 260
            fill(g, S([(x - 60 * k, y + 4 * k), (x - 14 * k, y - 11 * k), (x + 30 * k, y - 7 * k), (x + 64 * k, y + 5 * k)]), [shade('#8a8272', rnd.uniform(-.1, .24)), '#5e564a'], a=.75)
        for i, (x, y, rx, ry) in enumerate(HO):
            fill(g, O(x, y - ry * .10, rx * 1.18, ry * 1.42), ['#a59e8c', '#6d6454'])
            fill(g, O(x, y + ry * .06, rx * 1.05, ry * 1.12), ['#4f483e', '#6d6454'])
            q = O(x, y + ry * .12, rx, ry)
            fill(g, q, ['#eef0e6', '#c4cfd6', '#8b9cab'] if not chieu else ['#ffe6c0', '#dcae9c', '#8f7f94'], (0, y - ry), (0, y + ry))
            with g.clip(q):
                may_dai(g, x - rx, y - ry, rx * 2, ry * 2.4, '#ffffff', .6, .6, 5.)
                if abs(x - 1240) < 420:
                    g.glow(1240, y, 120, '#fff6d8', .8 * nang)
            g.c.drawPath(q, g.stroke_paint('#fbfdf8', max(1.2, ry * .07), .7))
        for i, (x, y, h) in enumerate(((210, 716, 90), (480, 742, 120), (690, 736, 70), (1700, 740, 110), (1960, 712, 80), (2080, 780, 150), (-60, 800, 170), (880, 716, 50))):      # gốc cháy
            Q(g, [(x - h * .11, y), (x - h * .07, y - h * .84), (x - h * .01, y - h * .7), (x + h * .03, y - h), (x + h * .08, y - h * .6), (x + h * .12, y)], '#3a3634', k=.3)

    def tree(g):
        """Cây duy nhất còn sống, đứng trước khe nắng."""
        x, y = 1240, 764
        soft(g, O(x - 50, y + 3, 120, 8), '#1a1a1e', .35, 6)
        bare_tree(g, x, y, 400, 'cây còn nụ', '#2f2b2c', w=24, spread=30, levels=6, lean=4)
        for u, v in ngon_canh(g, x, y, 400, 'cây còn nụ', 30, 6, 4):
            E(g, u, v, 3.6, 5.4, '#c4dc80')

    def ground_(g):
        ground(g, 856, '#7d7262', pebbles=60, a=.34)
        rnd = g.rng('bùn gần')
        for _ in range(60):
            x, y = rnd.uniform(-460, 2380), rnd.uniform(880, 1080)
            fill(g, S([(x - 60, y + 5), (x - 14, y - 9), (x + 36, y - 6), (x + 70, y + 6)]), ['#968c7a', '#5e5548'], a=.7)
        for x, y, r in ((1190, 1000, 210), (260, 1030, 190)):                    # hố gần soi trời
            fill(g, O(x, y - 2, r * 1.12, r * .17), ['#9c917e', '#5e5548'])
            fill(g, O(x, y + 3, r, r * .125), ['#e6eae4', '#a5b4c0', '#7a8c9c'] if not chieu else ['#ffe0b8', '#c99a94', '#8a7a90'])
            g.c.drawPath(O(x, y + 3, r, r * .125), g.stroke_paint('#ffffff', 2.2, .6))
        for i in range(15):                                                      # đường lát ván chạy từ trái
            x = -470 + i * 72
            q = [(x, 890), (x + 60, 888), (x + 66, 938), (x - 2, 941)]
            c = shade('#a08c70', rnd.uniform(-.2, .16))
            fill(g, L(q), [shade(c, .14), shade(c, -.22)])
            fill(g, L([q[3], q[2], (q[2][0], q[2][1] + 9), (q[3][0], q[3][1] + 9)]), [shade(c, -.5)] * 2)
        fade_top(g, 852, 868)

    def step(g):
        """Bậc cửa không còn nhà, khung cửa đứng một mình, gạch vỡ, cái xô."""
        contact(g, 1690, 904, 230, 13, .5)
        fill(g, L([(1520, 872), (1860, 872), (1880, 904), (1500, 904)]), ['#c9c0ae', '#8a8172'])
        fill(g, L([(1552, 842), (1828, 842), (1844, 873), (1536, 873)]), ['#dcd3c0', '#9f9584'])
        for x0, x1, q in ((1420, 1572, [(1420, 850), (1424, 790), (1450, 770), (1462, 700), (1500, 688), (1512, 600), (1552, 584), (1572, 520), (1572, 850)]),
                          (1784, 2010, [(1784, 850), (1784, 470), (1830, 452), (1852, 520), (1890, 536), (1904, 640), (1946, 664), (1962, 760), (2004, 792), (2010, 850)])):
            bricks(g, x0, x1, 440, 850, '#a5705a', 34, 17, f'tường còn{x0}', -.3, path=L(q))      # mảng tường gạch còn dính hai bên khung cửa
            g.line(q[1:-1] if x0 < 1700 else q[1:], 5, '#6d4a40', .7)
        fill(g, L([(1592, 846), (1592, 500), (1664, 520), (1664, 872)]), ['#7a9088', '#4f645e'])                 # cánh cửa còn treo, hé vào khoảng không
        for y0, y1 in ((540, 650), (680, 810)):
            g.line([(1604, y0), (1652, y0 + 10), (1652, y1 + 12), (1604, y1), (1604, y0)], 4, '#3a4a46')
        E(g, 1654, 690, 5, 5, '#d6c48f')
        for x in (1580, 1776):
            timber(g, [(x, 846), (x, 480)], 24, 24, c='#d6cbb4', grain=.15)
        timber(g, [(1566, 484), (1790, 484)], 26, 26, c='#d6cbb4', grain=.15)
        rnd = g.rng('gạch vỡ')
        for i in range(34):
            x, y = 1880 + rnd.uniform(0, 260), 904 - rnd.uniform(0, 56) * (1 - i / 60)
            fill(g, L([(x - 20, y), (x - 17, y - 15), (x + 17, y - 18), (x + 20, y - 3)]), [shade('#a56a54', rnd.uniform(-.2, .2)), '#6d443a'])
        fill(g, L([(1470, 904), (1462, 850), (1518, 850), (1510, 904)]), ['#a5b0b4', '#5f6a70'], (1462, 0), (1518, 0))
        g.curve([(1464, 850), (1490, 806), (1516, 850)], 3.4, '#5f6a70')

    def alive(g):
        drift(g, 700, 110, '#e6eae8', .42, 6, 8., 'sương flanders', 520)
        for i in range(5):                                                       # quạ
            u = (g.t * .03 + i * .05) % 1.
            x, y = lerp(-100, 2200, u), 300 + 24 * i + 16 * math.sin(g.t * .7 + i)
            f = 9 * math.sin(g.t * 6 + i)
            g.curve([(x - 17, y - f), (x, y), (x + 17, y - f)], 4, '#2c2e34', .85)

    def near(g):
        c = truoc('#5e564c')
        fill(g, S([(-520, 1420), (-520, 1040), (-240, 990), (40, 1080), (240, 1420)]), [shade(c, .3), c])
        Q(g, [(-20, 1420), (10, 1010), (36, 1060), (60, 970), (90, 1090), (120, 1420)], truoc('#3a3634'))      # cọc gãy thấp hơn thân người ở 'van'

    b.layer(.05, dan_kho(sky, y1=720), live=True)
    b.layer(.20, dan_kho(far, y1=700), live=True)
    b.layer(.50, dan_kho(field, y0=600, y1=960), live=True)
    b.layer(.62, tree)
    b.layer(.70, alive, live=True)
    b.layer(1., ground_)
    b.layer(1., step)
    b.layer(1.6, near, blur=13)


# ================================================================ HC-BG-073
@asset('HC-BG-073', 'Quán ăn Trung Hoa nhỏ ở Ypres, ô kính nhìn ra phố hồi bậc thang', era='WW1', basis='phần vĩ thanh năm 1975 của tập Flanders; phố trung tâm Ypres xây lại sau 1919 theo dáng cũ với đầu hồi bậc thang; nội thất quán Hoa kiều châu Âu thập niên 1970: đèn lồng nhựa, khung cửa trăng, sàn vải sơn ô cờ; quán hư cấu, không biển chữ', look='trung_tinh')
def quan_ypres(b, troi='trua', khach=3):
    """Phòng ăn ấm đỏ, ô kính lớn trái giữa mở ra phố nắng, khung cửa trăng tròn bên phải dẫn vào bếp. Mark: 'kinh' trước ô kính, 'giua', 'trang' trước cửa trăng.
    troi: 'trua' | 'toi' (đèn lồng sáng, phố xanh thẫm); khach: số bóng khách ngồi bàn sau 0..4."""
    b.floor = 898
    b.mark('kinh', 560)
    b.mark('giua', 960)
    b.mark('trang', 1410)
    toi = troi == 'toi'
    X0, X1, Y0, Y1 = 330, 1110, 236, 690
    CX, CY, CR = 1440, 566, 232

    def street(g):
        g.vgrad(100, 100, 1700, 510, ['#1c2f5e', '#4a5f94', '#a58a9c'] if toi else ['#8fc0dc', '#cfe6ea', '#fbf6e2'])
        if not toi:
            may_dun(g, 960, 220, 120, 34, key='ypres')
        B(g, 838, 210, 66, 410, '#a5a08c' if not toi else '#4a557c', k=.2)       # tháp nhà hội xa
        Q(g, [(830, 214), (871, 130), (912, 214)], '#5f6a78' if not toi else '#2f3a5e')
        for k in (-1, 1):
            Q(g, [(871 + k * 34 - 7, 214), (871 + k * 34, 168), (871 + k * 34 + 7, 214)], '#5f6a78' if not toi else '#2f3a5e')
        for i, (x, w, h, c, v) in enumerate(((210, 170, 210, '#c97f5a', '#fbf0d8'), (382, 150, 240, '#e6cf9c', '#fffaf0'), (534, 164, 200, '#b8694c', '#f6e6c8'), (700, 142, 226, '#d6a06a', '#fbf0d8'), (902, 156, 216, '#c4785a', '#fff3dc'), (1060, 170, 236, '#e2c894', '#fffaf0'), (1232, 150, 204, '#b8694c', '#f6e6c8'), (1384, 164, 232, '#d9b47c', '#fffaf0'), (1550, 156, 212, '#c97f5a', '#fbf0d8'))):
            hoi_bac(g, x, 612, w, h, c, f'phố{i}', 5, 2, '#ffd98a' if toi and i % 2 else None, v)
        for x, c in ((224, '#5f8f7a'), (548, '#c9583c'), (914, '#e2b04c'), (1240, '#5f8f7a'), (1560, '#c9583c')):      # mái hiên vải
            for k in range(6):
                Q(g, [(x + k * 24, 548), (x + 24 + k * 24, 548), (x + 24 + k * 25, 572), (x + k * 25, 572)], c if k % 2 else '#fbf3e0')
        fill(g, R(100, 610, 1700, 300), ['#cfc0a4', '#a5947c'])
        rnd = g.rng('lát phố')
        for i in range(260):
            y = 614 + 90 * rnd.random() ** 1.4
            E(g, rnd.uniform(210, 1200), y, 5 + (y - 610) * .09, 2 + (y - 610) * .03, shade('#b8a88c', rnd.uniform(-.18, .2)), .7)
        for i in range(120):                                                     # phố kéo tiếp sang phải cho máy đứng ở 'kinh'
            y = 614 + 90 * rnd.random() ** 1.4
            E(g, rnd.uniform(1200, 1720), y, 5 + (y - 610) * .09, 2 + (y - 610) * .03, shade('#b8a88c', rnd.uniform(-.18, .2)), .7)
        c = '#6f9ab0'                                                            # xe con dáng tròn, không hiệu
        E(g, 498, 662, 78, 7, '#5e5448', .5)
        fill(g, S([(424, 652), (426, 630), (452, 622), (474, 598), (524, 598), (548, 622), (572, 630), (574, 652)]), [shade(c, .3), shade(c, -.2)])
        fill(g, S([(464, 622), (480, 604), (497, 604), (497, 622)]), ['#33424c', '#5e7480'])
        fill(g, S([(503, 622), (503, 604), (520, 604), (538, 622)]), ['#33424c', '#5e7480'])
        for x in (454, 546):
            E(g, x, 653, 14, 14, '#2c2c30')
            E(g, x, 653, 6, 6, '#c9ced0')
        for i, (x, h) in enumerate(((690, 82), (724, 86), (1010, 80))):
            bong_nguoi(g, x, 662, h, ('#5a5f80', '#a5604c', '#4f6a5c')[i], f'y{i}', '#8a6a4c')
        if toi:
            nhuom(g, a=.52)
            for x in (300, 620, 990, 1310, 1630):
                warm(g, x, 580, 150, '#ffc46a', .7)

    def room(g):
        """Tường giấy vàng kem, khung kính sơn son, cửa trăng, trần dầm đỏ."""
        p = cut(cut(R(-500, -300, 2920, 1170), R(X0, Y0, X1 - X0, Y1 - Y0)), O(CX, CY, CR, CR))
        fill(g, p, ['#ead09c', '#dcb880'], (0, 60), (0, 700))
        rnd = g.rng('giấy tre')
        with g.clip(p):
            for i in range(44):                                                  # giấy dán tường in cành trúc nhạt
                x, y = -480 + i * 68 + rnd.uniform(-10, 10), 150 + (i * 173 % 460)
                g.curve([(x, y + 60), (x + 6, y), (x + 20, y - 50)], 4, '#c9a266', .6)
                for k in range(4):
                    g.curve([(x + 4 + k * 3, y + 34 - k * 22), (x + 24 + k * 3, y + 28 - k * 22), (x + 38 + k * 3, y + 40 - k * 22)], 6, '#c9a266', .55)
        for a, d in ((-500, X0 - 26), (X1 + 26, CX - CR + 26), (CX + CR - 26, 2420)):      # ốp gỗ son chân tường
            B(g, a, 716, d - a, 150, '#9c3a2c', k=.25)
            B(g, a, 706, d - a, 15, '#d9a84c', k=.3)
            n = max(1, round((d - a) / 120))
            for k in range(n):
                w = (d - a) / n
                g.line([(a + k * w + 13, 738), (a + k * w + w - 13, 738), (a + k * w + w - 13, 842), (a + k * w + 13, 842), (a + k * w + 13, 738)], 4, '#6d241c')
        for k in range(2):                                                       # trần dầm sơn
            B(g, -500, -300 + k * 262, 2920, 238 - k * 130, '#8a3428', k=.2)
        B(g, -500, 66, 2920, 13, '#d9a84c', k=.3)
        for i in range(27):
            x = -480 + i * 110
            g.line([(x, 88), (x + 74, 88), (x + 74, 112), (x + 22, 112), (x + 22, 100), (x + 52, 100)], 5, '#5f8f7a')
        # khung kính
        for a, d, u, v in ((X0 - 26, Y0 - 26, X1 - X0 + 52, 28), (X0 - 26, Y1, X1 - X0 + 52, 26), (X0 - 26, Y0, 28, Y1 - Y0), (X1 - 2, Y0, 28, Y1 - Y0)):
            B(g, a, d, u, v, '#a53c2c', k=.3)
        for x in (590, 850):
            B(g, x - 6, Y0, 12, Y1 - Y0, '#a53c2c', k=.3)
        for x0 in (X0, 596, 856):                                                # ô con tiện góc kính
            w = 250
            for sg, a in ((1, x0 + 4), (-1, x0 + w - 4)):
                g.line([(a, Y0 + 62), (a + sg * 40, Y0 + 62), (a + sg * 40, Y0 + 34), (a + sg * 78, Y0 + 34), (a + sg * 78, Y0 + 2)], 6, '#a53c2c')
        B(g, X0 - 40, Y1 + 20, X1 - X0 + 80, 13, '#d9a84c', k=.3)
        # tranh sơn thủy
        for x0, w in ((-250, 420),):
            B(g, x0, 250, w, 330, '#6d2c22', r=4, k=.3)
            fill(g, R(x0 + 18, 268, w - 36, 294), ['#f6ecd0', '#dcd0ac'])
            with g.clip(R(x0 + 18, 268, w - 36, 294)):
                nui_voi(g, x0 + 130, 540, 100, 210, '#8fa59a', 'tranh a')
                nui_voi(g, x0 + 290, 560, 120, 160, '#a5b8a8', 'tranh b')
                g.curve([(x0, 540), (x0 + 160, 520), (x0 + 420, 548)], 26, '#f6ecd0', .8, blur=6)
        # vành cửa trăng
        for r, c, w in ((CR + 13, '#8a3024', 32), (CR + 13, '#c9583c', 20), (CR + 29, '#d9a84c', 5), (CR - 2, '#d9a84c', 5)):
            g.c.drawOval(skia.Rect.MakeLTRB(CX - r, CY - r, CX + r, CY + r), g.stroke_paint(c, w))
        if toi:
            nhuom(g, '#3a1c2c', .42)
        warm(g, 720, 470, 620, '#fff3d0' if not toi else '#6f8fd0', .28)

    def kitchen(g):
        """Sau cửa trăng: lối vào bếp, quầy, chồng bát, rèm hạt."""
        fill(g, R(1180, 300, 520, 620), ['#6d3428', '#8f4c34', '#4a241e'])
        B(g, 1220, 420, 250, 14, '#b87a48')
        for i in range(8):
            x = 1240 + i * 29
            fill(g, S([(x - 11, 420), (x - 13, 402), (x + 13, 402), (x + 11, 420)]), [('#eef4f6', '#8fb8c4', '#e8c46a')[i % 3], '#a5a59c'])
        B(g, 1190, 680, 330, 240, '#a5583c', k=.3)
        B(g, 1180, 666, 350, 18, '#e2b46a', k=.3)
        fill(g, S([(1250, 666), (1240, 634), (1262, 612), (1290, 612), (1312, 634), (1302, 666)]), ['#f3f6f4', '#a5b4b8'])
        g.curve([(1306, 632), (1330, 628), (1334, 606)], 7, '#c9d4d6')
        warm(g, 1500, 520, 330, '#ffc46a', .75)
        for i in range(17):                                                      # rèm hạt vén sang phải
            x = 1512 + i * 11
            for k in range(26):
                E(g, x + 10 * math.sin(k * .16) * (17 - i) / 17, 316 + k * 22, 4.6, 6.6, ('#e2b04c', '#5f8f7a', '#c9583c')[(i + k // 4) % 3], .95)

    def back_tables(g):
        """Hai bàn nhỏ sát kính, bóng khách ngồi thấp."""
        for i, x in enumerate((430, 1012)):
            for j, sg in enumerate((-1, 1)):
                if i * 2 + j < khach:
                    c = ('#4f6a80', '#a5604c', '#6d5a80', '#5f7a5c')[i * 2 + j]
                    px = x + sg * 96
                    fill(g, S([(px - 36, 850), (px - 34, 726), (px - 18, 700), (px + 18, 700), (px + 34, 726), (px + 36, 850)]), [shade(c, .12), shade(c, -.25)])
                    E(g, px, 672, 25, 28, '#5a4238')
                g.curve([(x + sg * 132, 868), (x + sg * 136, 760), (x + sg * 140, 700)], 9, '#6d2c22')
            fill(g, S([(x - 92, 772), (x + 92, 772), (x + 100, 852), (x + 50, 840), (x, 856), (x - 50, 840), (x - 100, 852)]), ['#fbf0e0', '#d6bfa4'])
            E(g, x, 770, 94, 13, '#fffaf0')
            fill(g, S([(x - 24, 768), (x - 26, 748), (x - 12, 738), (x + 8, 738), (x + 20, 748), (x + 18, 768)]), ['#6fa5b8', '#3f6a80'])
            for d in (-58, 50):
                fill(g, S([(x + d - 10, 768), (x + d - 12, 756), (x + d + 12, 756), (x + d + 10, 768)]), ['#ffffff', '#c9d0d0'])
        if toi:
            nhuom(g, '#3a1c2c', .30)

    def floor(g):
        """Vải sơn ô cờ kem và xanh rêu, vệt nắng qua kính."""
        P = Persp(760, 470, 898)
        fill(g, R(-500, 840, 2920, 560), ['#d9c49c', '#b89c74'], (0, 840), (0, 1300))
        for j in range(12):
            z0, z1 = 1.17 - j * .064, 1.17 - (j + 1) * .064
            for i in range(-18, 19):
                x = i * 118
                q = [P(x, 0, 1 / z0), P(x + 118, 0, 1 / z0), P(x + 118, 0, 1 / z1), P(x, 0, 1 / z1)]
                c = '#e8d8b4' if (i + j) % 2 else '#5f7f70'
                fill(g, L(q), [shade(c, .05), shade(c, -.10)])
        if toi:
            nhuom(g, '#3a1c2c', .36)
            pool(g, 960, 900, 800, 70, '#ff9a5e', .4)
        else:
            for a, d in ((560, 800), (850, 1090), (1140, 1380)):
                soft(g, L([(a, 850), (d, 850), (d + 190, 1130), (a + 190, 1130)]), '#fff3cc', .46, 7, 'Screen')
        fade_top(g, 846, 858)

    def tables(g):
        """Bàn tròn hai bên mặt diễn: khăn đỏ, đũa, chai, ghế khung thép bọc nhựa."""
        for x, sg in ((150, 1), (1790, -1)):
            contact(g, x, 904, 230, 13, .5)
            cx = x + sg * 214                                                    # ghế
            for a in (-34, 34):
                g.line([(cx + a, 902), (cx + a * .8, 790)], 7, '#c9ced0')
            B(g, cx - 46, 776, 92, 22, '#5f8f7a', r=9, k=.3)
            g.line([(cx + sg * 38, 780), (cx + sg * 52, 640)], 8, '#c9ced0')
            B(g, cx + sg * 48 - 13, 628, 26, 84, '#5f8f7a', r=11, k=.3)
            fill(g, S([(x - 172, 748), (x + 172, 748), (x + 190, 880), (x + 120, 860), (x + 50, 886), (x - 30, 862), (x - 110, 884), (x - 190, 868)]), ['#c94a38', '#7f241e'])
            for k in range(7):
                g.curve([(x - 150 + k * 50, 756), (x - 154 + k * 52, 810), (x - 160 + k * 54, 868)], 5, '#8f2c22', .5)
            E(g, x, 746, 174, 25, '#dc6450')
            E(g, x, 744, 78, 11, '#fbf3e4')
            for d, c in ((-108, '#f6f3ea'), (104, '#f6f3ea')):
                fill(g, S([(x + d - 20, 746), (x + d - 25, 722), (x + d + 25, 722), (x + d + 20, 746)]), [c, '#b8bcb8'])
                g.line([(x + d - 24, 727), (x + d + 24, 727)], 3, '#4f7fb0')
                g.line([(x + d - 30, 750), (x + d + 34, 758)], 4, '#6d3a24')
            fill(g, S([(x - 34, 742), (x - 38, 706), (x - 18, 692), (x + 16, 692), (x + 34, 706), (x + 30, 742)]), ['#f3f6f4', '#9fb0b4'])
            g.curve([(x - 20, 716), (x, 706), (x + 18, 718)], 5, '#4f7fb0')
            E(g, x, 690, 9, 5, '#dfe6e4')
            g.curve([(x + 30, 716), (x + 54, 712), (x + 58, 694)], 7, '#c9d4d6')
        if toi:
            nhuom(g, '#3a1c2c', .30)

    def lanterns(g):
        for i, (x, y, r) in enumerate(((470, 178, 50), (960, 150, 58), (1210, 210, 42), (1730, 170, 56), (60, 150, 54))):
            a = 5 * math.sin(g.t * .8 + i * 1.7)
            g.line([(x, 70), (x + a, y - r * .8)], 3, '#4a241c')
            fill(g, O(x + a, y, r * 1.14, r * .86), ['#ff7a5c' if toi else '#ea5a44', '#a52820'], (x - r, y - r), (x + r, y + r))
            for k in (-.74, -.40, 0., .40, .74):
                g.curve([(x + a + r * .3 * k, y - r * .84), (x + a + r * 1.14 * k, y), (x + a + r * .3 * k, y + r * .84)], 2.6, '#f3c46a', .85)
            for d in (-1, 1):
                B(g, x + a - r * .36, y + d * r * .88 - 5, r * .72, 11, '#e8b450', r=4, k=.25)
            for k in range(5):
                g.line([(x + a - 8 + k * 4, y + r * .98), (x + a * 1.5 - 9 + k * 4.5, y + r * 1.72)], 2.6, '#e8b450')
            if toi:
                g.glow(x + a, y, r * 3.4, '#ff8a4a', .5)

    def alive(g):
        def ve(q):
            steam(q, 1400, 640, 190, 90, '#fff3e0', .36, 7)
            for x in (150, 1790):
                steam(q, x, 690, 90, 24, '#fffaf0', .34, 4)
        tu_sang(ve)(g)

    def near(g):
        for x, y, r in ((1970, 120, 150),):
            fill(g, O(x, y, r * 1.1, r * .86), [truoc('#d64c3a'), truoc('#7f1e18')])
            for k in (-.6, 0, .6):
                g.curve([(x + r * .3 * k, y - r * .84), (x + r * 1.1 * k, y), (x + r * .3 * k, y + r * .84)], 9, truoc('#e8b450'))
        fill(g, S([(-520, 1420), (-520, 1000), (-300, 960), (-40, 1000), (120, 1140), (180, 1420)]), [truoc('#a53c2c'), truoc('#5e1c18')])

    b.layer(.36, dan_kho(street, 100, 100, 1740, 900, 1.), live=True)
    b.layer(.70, dan_kho(kitchen, 1150, 280, 1740, 930, 1.), live=True)
    b.layer(.80, dan_kho(room, y1=880, k=1.), live=True)
    b.layer(.90, back_tables)
    b.layer(1., floor)
    b.layer(1., tables)
    b.layer(1.01, tu_sang(lanterns), live=True)
    b.layer(1.02, alive, live=True)
    b.layer(1.6, near, blur=13)
    if toi:
        b.light(960, 170, 700, '#ff8a4a', .36)


# ================================================================ HC-BG-074
@asset('HC-BG-074', 'Mặt tiền hiệu tạp hóa Berlin-Wedding, vỉa hè tuyết có dải tan', era='WW1', basis='khu nhà thuê công nhân quận Wedding, Berlin, mùa đông 1916-1917: tầng trệt cửa hiệu, tường gạch trát ám khói, vòm vào sân sau, đèn hơi trên cột gang, cột dán giấy hình trụ; biển gỗ chỉ là khối nổi, không chữ; cửa hiệu hư cấu', look='ww1_lan_dem')
def tiem_wedding(b, troi='dem', chu=15, tan=1., tuyet=True):
    """Mặt tiền thẳng, biển gỗ khối nổi chạy suốt trên hai ô kính, đèn hơi phải, cột dán giấy trái; dọc chân tường có dải gạch ướt không đọng tuyết. Mark: 'cot' cạnh cột giấy, 'cua' trước cửa hiệu, 'den' dưới đèn hơi.
    troi: 'dem' (4 giờ sáng) | 'ngay' | 'xuan'; chu: số khối nổi còn trên biển (tối đa 15); tan 0..1: bề dài dải tuyết tan; tuyet: có tuyết."""
    b.floor = 900
    b.mark('cot', 440)
    b.mark('cua', 930)
    b.mark('den', 1440)
    dem = troi == 'dem'
    tuyet = tuyet and troi != 'xuan'
    DX = 1590

    def wall(g):
        """Tường nhà thuê ám khói, tầng trên hé cửa sổ, mặt hiệu gỗ sơn lục."""
        bricks(g, -500, 2420, -300, 870, '#a5745e' if troi != 'xuan' else '#c08a6c', 46, 17, 'wedding', -.2)
        fill(g, R(-500, -300, 2920, 470), ['#b8a48c', '#a08c76'] if troi != 'xuan' else ['#dcc6a0', '#c4ac88'])       # tầng trên trát vữa
        tex(g, R(-500, -300, 2920, 470), 'dat', 1.8, .22, 'Overlay')
        rnd = g.rng('bong vữa')
        for i in range(9):
            x, y = rnd.uniform(-450, 2350), rnd.uniform(-60, 140)
            with g.clip(S([(x - 50, y), (x - 16, y - 24), (x + 40, y - 12), (x + 56, y + 18), (x + 4, y + 30)])):
                bricks(g, x - 70, x + 70, y - 40, y + 40, '#a56a54', 40, 15, f'v{i}', -.2)
        B(g, -500, 150, 2920, 24, '#c4b498', k=.3)
        for i, x in enumerate((-330, 40, 410, 780, 1150, 1520, 1890)):           # cửa sổ tầng hai cắt ngang mép khung
            cua_so(g, x, -150, 150, 250, '#dcd0b8', o=(2, 3), sang='#ffd08a' if dem and i in (1, 5) else None)
            B(g, x - 22, 106, 194, 16, '#c4b498', k=.3)
            if tuyet:
                fill(g, S([(x - 24, 107), (x - 10, 95), (x + 76, 92), (x + 162, 95), (x + 174, 107)]), ['#ffffff', '#c9d9f2'])
        for x in (196, 1520):                                                    # ống máng
            fill(g, R(x, 170, 22, 690), ['#7a8088', '#3f454e'], (x, 0), (x + 22, 0))
            for y in (240, 520, 800):
                B(g, x - 5, y, 32, 11, '#5a6068')
        G = '#3f5f50' if troi != 'xuan' else '#5f8a70'
        B(g, 250, 186, 1240, 676, G, k=.2)                                       # khung hiệu gỗ
        for x in (250, 790, 1030, 1456):
            B(g, x, 352, 34, 510, shade(G, .12), k=.3)
        B(g, 236, 344, 1268, 18, shade(G, .22), k=.3)
        # biển gỗ: nền sẫm, khối nổi trơn, chỗ mất để lại vết nhạt
        fill(g, R(274, 204, 1192, 130, 5), ['#4a3a30', '#332822'])
        tex(g, R(274, 204, 1192, 130), 'go', .9, .5, 'Overlay')
        g.c.drawRect(skia.Rect.MakeXYWH(282, 212, 1176, 114), g.stroke_paint('#c9a25c', 4))
        x = 308
        for i in range(15):
            w = (62, 48, 70, 54, 36, 66, 58)[i % 7]
            gap = 40 if i in (6, 10) else 13
            p = R(x, 228, w, 82, 7)
            if i < chu:
                soft(g, R(x + 6, 235, w, 82), '#140c0a', .7, 4)
                fill(g, p, ['#f0cf8c', '#b8863e'])
                g.line([(x + 6, 232), (x + w - 6, 232)], 4, '#fff0c4', .8)
                g.c.drawRoundRect(skia.Rect.MakeXYWH(x + 9, 239, w - 18, 60), 5, 5, g.stroke_paint('#8a5f2c', 3, .75))
                g.line([(x + 18, 290), (x + w - 18, 248)], 5, '#8a5f2c', .45)
            else:
                fill(g, p, [('#8a7058', .55)] * 2)
                for yy in (240, 298):
                    E(g, x + w / 2, yy, 3, 3, '#140c0a')
            x += w + gap
        for x0, x1, i in ((300, 780, 0), (1074, 1446, 1)):                       # hai ô kính
            w = x1 - x0
            B(g, x0, 376, w, 356, '#d6c8a8', k=.2)
            fill(g, R(x0 + 11, 387, w - 22, 334), ['#3a4a60', '#5f7488'] if troi != 'xuan' else ['#8fa8b0', '#c4d4d0'])
            if i == 0:                                                           # kệ gần trống, vài hộp trơn
                for y in (520, 640):
                    B(g, x0 + 20, y, w - 40, 9, '#8f7a5c')
                for k, (a, hh, c) in enumerate(((40, 46, '#b8694c'), (92, 38, '#c9a25c'), (300, 50, '#6f8a80'), (348, 34, '#b8694c'))):
                    B(g, x0 + a, 520 - hh, 38, hh, c, r=3, k=.3)
                fill(g, S([(x0 + 200, 640), (x0 + 210, 588), (x0 + 250, 580), (x0 + 290, 588), (x0 + 300, 640)]), ['#e6d9bc', '#a5987c'])
                B(g, x0 + 11, 387, w - 22, 60, '#efe3c8', k=.05)
                for k in range(15):
                    E(g, x0 + 26 + k * 31, 449, 16, 9, '#efe3c8')
            else:                                                                # cửa cuốn hạ gần hết, hắt đỏ dưới khe
                for k in range(16):
                    B(g, x0 + 11, 387 + k * 18.5, w - 22, 17, '#8a7a62', k=.35)
                fill(g, R(x0 + 11, 683, w - 22, 38), ['#ff9a4a', '#ffc46a'] if troi != 'xuan' else ['#5f7488', '#7f949c'])
            for t in (0, 1):
                soft(g, L([(x0 + 60 + t * 90, 387), (x0 + 110 + t * 90, 387), (x0 + 20 + t * 90, 721), (x0 - 20 + t * 90 + 30, 721)]), '#ffffff', .13, 2)
            B(g, x0, 744, w, 112, shade(G, -.14), k=.2)
            g.line([(x0 + 20, 762), (x1 - 20, 762), (x1 - 20, 840), (x0 + 20, 840), (x0 + 20, 762)], 5, shade(G, .24))
            if tuyet:
                fill(g, S([(x0 - 6, 733), (x0 + 20, 718), (x0 + w * .5, 714), (x1 - 20, 718), (x1 + 6, 733)]), ['#ffffff', '#c9d9f2'])
        B(g, 832, 376, 190, 484, '#2f453c', k=.1)                                # cửa hiệu
        B(g, 846, 392, 162, 460, '#6d4a34', k=.3)
        fill(g, R(864, 412, 126, 220), ['#4a5a6c', '#6f8494'])
        B(g, 864, 640, 126, 16, '#c9a25c', k=.3)
        g.line([(874, 676), (980, 676), (980, 832), (874, 832), (874, 676)], 5, '#4a3022')
        fill(g, L([(892, 470), (960, 466), (964, 566), (896, 570)]), ['#fbf3dc', '#d6c8a4'])
        for k in range(6):
            g.line([(904, 484 + k * 13), (950 - (k % 3) * 9, 482 + k * 13)], 3, '#5e4a3a', .8)
        E(g, 990, 654, 7, 7, '#f0cf8c')
        B(g, 814, 852, 226, 22, '#b8ac98', k=.25)
        # vòm vào sân sau
        q = cua_vom(g, 1800, 866, 250, 560, '#8a7a68', ['#141c34', '#3a4a70'] if dem else ['#4a4a50', '#8a8a86'], False, 13)
        with g.clip(L(q)):
            fill(g, R(1700, 640, 200, 230), ['#4a5a84', '#8fa0c4'] if dem else ['#b8bcb8', '#d6d6cc'])
            cua_so(g, 1770, 670, 50, 70, '#a59a84', o=(2, 2), sang='#ffd08a' if dem else None)
        if tuyet:
            for a, d, y in ((236, 1504, 344),):                                  # tuyết đọng gờ biển
                e = smooth_top([(a - 4, y + 2), (a + 60, y - 13), (a + 500, y - 9), (a + 760, y - 15), (d - 60, y - 11), (d + 4, y + 2)])
                fill(g, L(e), ['#ffffff', '#c9d9f2'])
        if dem:
            nhuom(g, '#1c2c5c', .56)
            warm(g, DX, 380, 700, '#ffb45e', .62)
            warm(g, 1260, 712, 260, '#ff7a3c', .55)
            for x in (115, 1595):
                warm(g, x, -20, 200, '#ffc46a', .5)

    def pave(g):
        """Vỉa hè: dải ướt sẫm sát tường, thảm tuyết giẫm lối xếp hàng, bó vỉa, lòng đường."""
        c = '#8a8680'
        fill(g, R(-500, 850, 2920, 560), [c, shade(c, -.3)], (0, 850), (0, 1200))
        P = Persp(960, 520, 900)
        rnd = g.rng('lát wedding')
        for j in range(13):
            s0, s1 = 1 / lerp(1.17, .60, j / 13), 1 / lerp(1.17, .60, (j + 1) / 13)
            for i in range(-20, 21):
                x = i * 84 + (j % 2) * 42
                q = [P(x + 2, 0, s0), P(x + 82, 0, s0), P(x + 82, 0, s1 * .996), P(x + 2, 0, s1 * .996)]
                k = shade(c, rnd.uniform(-.16, .14))
                fill(g, L(q), [k, shade(k, -.08)])
        if tuyet:
            n = 26
            a0, a1 = lerp(1180, 640, tan), lerp(1180, 1520, tan)                  # đoạn chân tường ấm vì bếp lò phía trong
            e = []
            for i in range(n + 1):
                x = lerp(-520, 2440, i / n)
                k = max(0., min(1., min(x - a0, a1 - x) / 90)) if tan > .02 else 0.
                e.append((x, 846 + 44 * k + 4 * math.sin(i * 2.1)))
            if tan > .02:                                                        # gạch ướt sẫm, sạch tuyết
                soft(g, L([(a0 + 20, 838), (a1 - 20, 838), (a1 - 50, 896), (a0 + 50, 896)]), '#20232c', .72, 9)
            p = L(smooth_top(e) + [(2440, 1420), (-520, 1420)])
            fill(g, p, ['#ffffff', '#dfe9fb', '#a5b9e2'], (0, 846), (0, 1180))
            g.curve(smooth_top(e), 6, '#ffffff', .9)
            g.curve([(x, y + 7) for x, y in smooth_top(e)], 7, '#8fa4d0', .5)
            for i in range(110):                                                 # vết chân dồn dọc lối xếp hàng
                x, y = rnd.uniform(-460, 2380), rnd.gauss(926, 13)
                E(g, x, y, 15, 5, '#7f94c4', .6)
            if tan > .02:
                for i in range(20):
                    x = rnd.uniform(a0 + 90, a1 - 90)
                    E(g, x, rnd.uniform(860, 880), rnd.uniform(20, 60), 3, '#ffd6a0' if dem else '#e6eef2', .7)
        B(g, -500, 1012, 2920, 26, '#a5a09a', k=.35)
        fill(g, R(-500, 1038, 2920, 400), ['#5a5a60', '#3a3a42'] if not tuyet else ['#b4c4e4', '#7f94c4'])
        if dem:
            nhuom(g, '#1c2c5c', .40)
            pool(g, DX - 60, 904, 620, 74, '#ffb45e', .95)
            pool(g, 1260, 866, 220, 20, '#ff8a4a', .6)
        fade_top(g, 842, 850)

    def props(g):
        """Cột dán giấy trái, cột đèn hơi phải, đống tuyết và xẻng."""
        x = 96
        contact(g, x, 904, 130, 12, .5)
        fill(g, R(x - 104, 846, 208, 58, 5), ['#8a8074', '#4f4a44'], (x - 104, 0), (x + 104, 0))
        fill(g, R(x - 94, 400, 188, 450), ['#c4b496', '#e2d4b4', '#8f7f66'], (x - 94, 0), (x + 94, 0))
        rnd = g.rng('giấy dán')
        for i, (a, y, w, h, c) in enumerate(((-86, 430, 74, 110, '#d9a25c'), (-6, 420, 86, 84, '#8fa89c'), (-80, 552, 92, 92, '#f3e6c4'), (18, 516, 68, 130, '#c4644c'), (-84, 656, 64, 120, '#a5b4b8'), (-14, 660, 96, 90, '#e6cf94'), (0, 762, 84, 70, '#f3e6c4'))):
            fill(g, L([(x + a, y), (x + a + w, y + 3), (x + a + w - 2, y + h), (x + a + 2, y + h - 3)]), [shade(c, .08), shade(c, -.16)])
            for k in range(int(h / 17) - 1):
                g.line([(x + a + 9, y + 15 + k * 16), (x + a + w - (10 if k % 3 else 26), y + 16 + k * 16)], 5 if k == 0 else 3, '#4a3a30', .7)
        fill(g, R(x - 94, 400, 188, 450), [('#1a1410', .0), ('#1a1410', .42)], (x, 0), (x + 94, 0))
        B(g, x - 112, 376, 224, 30, '#5f7a6c', k=.3)
        fill(g, S([(x - 100, 378), (x - 70, 336), (x - 14, 318), (x + 14, 318), (x + 70, 336), (x + 100, 378)]), ['#7f9a8a', '#3f5a4c'])
        E(g, x, 312, 12, 14, '#c9a25c')
        if tuyet:
            fill(g, S([(x - 104, 368), (x - 72, 328), (x - 10, 306), (x + 50, 320), (x + 98, 362), (x + 40, 350), (x - 40, 352)]), ['#ffffff', '#c4d4f0'])
            fill(g, S([(-170, 906), (-90, 850), (20, 866), (70, 902)]), ['#ffffff', '#a5b8e0'])
        contact(g, DX, 904, 60, 9, .55)                                          # cột đèn hơi
        for w, y0, y1 in ((46, 868, 906), (32, 800, 870), (18, 420, 802)):
            fill(g, R(DX - w / 2, y0, w, y1 - y0, 3), ['#5a6a64', '#26302e'], (DX - w / 2, 0), (DX + w / 2, 0))
        for y in (470, 640, 790):
            B(g, DX - 15, y, 30, 11, '#4a5a54', r=4, k=.4)
        g.line([(DX - 48, 432), (DX + 48, 432)], 8, '#3a4a44')
        fill(g, L([(DX - 24, 416), (DX - 42, 312), (DX + 42, 312), (DX + 24, 416)]), ['#fff0c0', '#ffcf7a'] if dem else ['#dfe9e6', '#a5b8b8'])
        for a, d in ((-24, -42), (24, 42), (0, 0)):
            g.line([(DX + a, 416), (DX + d, 312)], 5, '#2c3834')
        fill(g, S([(DX - 52, 314), (DX - 26, 284), (DX - 12, 264), (DX + 12, 264), (DX + 26, 284), (DX + 52, 314)]), ['#4a5a54', '#26302e'])
        if tuyet:
            fill(g, S([(DX - 50, 306), (DX - 24, 276), (DX, 256), (DX + 24, 276), (DX + 50, 306), (DX, 292)]), ['#ffffff', '#c4d4f0'])
            contact(g, 2010, 902, 220, 13, .4)
            fill(g, S([(1830, 908), (1900, 852), (1990, 806), (2100, 800), (2230, 860), (2300, 910)]), ['#ffffff', '#b8c9ec', '#8fa6d8'])
            timber(g, [(1950, 846), (1880, 600)], 13, 11, c='#a5835a')
        if dem:
            nhuom(g, '#1c2c5c', .36)
            warm(g, DX, 366, 420, '#ffb45e', .55)

    def alive(g):
        def ve(q):
            if dem:
                q.glow(DX, 366, 330, '#ffc46a', .62 + .03 * math.sin(q.t * 6))
                E(q, DX, 372, 9, 17, '#fffbe6')
            if tuyet:
                tuyet_roi(q, 110, a=.9, gio=60)
        tu_sang(ve)(g)
        if tuyet and tan > .3:
            tu_sang(lambda q: [steam(q, x, 868, 130, 90, '#dfe8fb' if not dem else '#b8a4a0', .20, 5) for x in (860, 1130, 1360)])(g)

    def near(g):
        c = truoc('#4a4a56')
        for x in (-420, -300, -180, -60, 60):                                    # rào sắt mờ
            g.line([(x, 1420), (x, 930)], 24, c)
            E(g, x, 916, 20, 30, c)
        g.line([(-520, 990), (120, 990)], 22, c)
        if tuyet:
            g.curve([(-520, 972), (-200, 966), (124, 974)], 20, truoc('#c9d9f4'))

    b.layer(.90, dan_kho(wall, y1=880, k=1.), live=True)
    b.layer(1., dan_kho(pave, y0=830, y1=1400), live=True)
    b.layer(1., dan_kho(props, y1=920, k=1.), live=True)
    b.layer(1.03, alive, live=True)
    b.layer(1.6, near, blur=12)
    if dem:
        b.light(DX, 366, 760, '#ffb45e', .42, flicker=.04)


# ================================================================ HC-BG-075
@asset('HC-BG-075', 'Trong hiệu tạp hóa đã dọn sạch, vết kệ in trên giấy tường, bếp lò đỏ', era='WW1', basis='cửa hiệu tầng trệt nhà thuê Berlin mùa đông 1916-1917: giấy dán tường, sàn ván, bếp lò gang đứng sát tường phố, cửa chớp gỗ; bố trí suy đoán', look='cq_kho_thoc')
def long_tiem(b, troi='toi', lua=True, giuong=True):
    """Phòng trống nhìn từ trong ra: tường trái chạy xiên in bóng kệ đã dỡ, tường phố trước mặt có cửa chớp đóng và khe cửa lọt sáng, bếp lò gang đỏ bên phải, giường sắt sau nó. Mark: 'ke' trước vết kệ, 'khe' trong vệt sáng khe cửa, 'lo' cạnh bếp lò.
    troi: 'toi' | 'chieu' (nắng xiên qua khe chớp); lua: lò đỏ; giuong: có giường."""
    b.floor = 900
    b.mark('ke', 480)
    b.mark('khe', 960)
    b.mark('lo', 1370)
    toi = troi == 'toi'
    W = TuongXien(420, 60, 812, -640, -520, 1330)
    P = Persp(1040, 470, 900)
    SG = '#9fc0ff' if toi else '#ffe2a0'

    def giay(g, path, n0, n1, f):
        """Giấy dán tường: nền vàng nâu, sọc mảnh, hoa chấm."""
        fill(g, path, ['#c9a47a', '#b08a64'])
        tex(g, path, 'dat', 1.8, .22, 'Overlay')

    def shell(g):
        """Trần, tường phố với cửa sổ chớp đóng, cửa ra vào hé."""
        fill(g, L([(420, 62), (2440, 62), (2440, -320), (-660, -320), (-660, -540)]), ['#a5947c', '#8a7860'])
        p = R(418, 56, 2020, 830)
        giay(g, p, 0, 0, None)
        with g.clip(p):
            for i in range(46):
                x = 430 + i * 44
                g.line([(x, 60), (x, 740)], 3 if i % 2 else 9, '#a57c58', .5)
                if i % 2:
                    for y in range(100, 740, 74):
                        E(g, x + 22, y + (i % 4) * 18, 6, 8, '#8f5a48', .6)
                        E(g, x + 22, y + 13 + (i % 4) * 18, 3, 9, '#6f7a54', .6)
        B(g, 418, 52, 2020, 26, '#d9c6a0', k=.3)
        B(g, 418, 742, 2020, 78, '#7a5a42', k=.25)                               # lambri
        B(g, 418, 734, 2020, 12, '#a5805c', k=.3)
        for i in range(17):
            g.line([(440 + i * 120, 752), (440 + i * 120, 818)], 3, '#4a3426', .7)
        # cửa sổ chớp đóng
        B(g, 520, 190, 300, 452, '#8f6c4e', k=.3)
        fill(g, R(538, 208, 264, 416), [SG, mix(SG, '#ffffff', .3)])
        for k in range(2):
            for i in range(17):
                B(g, 540 + k * 133, 210 + i * 24.4, 128, 20.5, '#6d5240', k=.35)
        B(g, 664, 206, 12, 420, '#7a5c44', k=.3)
        B(g, 506, 636, 328, 20, '#a5805c', k=.3)
        # cửa ra vào hé một khe
        B(g, 916, 166, 246, 654, '#8f6c4e', k=.3)
        fill(g, R(936, 186, 206, 634), [mix(SG, '#ffffff', .5), SG])
        fill(g, L([(960, 186), (1142, 186), (1142, 820), (960, 820)]), ['#7a5a42', '#5a4030'], (960, 0), (1142, 0))
        for y, h in ((214, 230), (476, 120), (626, 160)):
            g.line([(984, y), (1118, y), (1118, y + h), (984, y + h), (984, y)], 6, '#4a3426')
        E(g, 978, 560, 8, 8, '#d9b878')
        # vết quầy và ống khói trên giấy tường
        fill(g, L([(1230, 480), (1400, 476), (1400, 734), (1230, 734)]), [('#e6c89c', .55), ('#dcb98a', .55)])
        g.line([(1230, 734), (1230, 480), (1400, 476), (1400, 734)], 5, '#5e4434', .6)

    def leftwall(g):
        """Tường kệ: ô giấy còn tươi màu đúng hình kệ, viền bụi sẫm, lỗ đinh, hàng vết lọ tròn."""
        p = L(W.o(0, 1, 0, 1))
        giay(g, p, 0, 0, None)
        for i in range(40):
            u = i / 40
            g.line([W(u, .10), W(u, .98)], max(1.5, W.k(u) * (.011 if i % 2 else .004)), '#a57c58', .45)
        for v0, v1, c in ((.96, 1., '#d9c6a0'), (0, .10, '#7a5a42'), (.10, .115, '#a5805c')):
            fill(g, L(W.o(0, 1, v0, v1)), [shade(c, .12), shade(c, -.2)])
        for u0, u1 in ((.07, .30), (.35, .66), (.71, .98)):                      # ba kệ đã dỡ
            fill(g, L(W.o(u0, u1, .15, .86)), [('#f0d6a8', .62), ('#e6c896', .62)])
            g.line(W.o(u0, u1, .15, .86) + [W(u0, .15)], max(3, W.k(u0) * .007), '#5e4434', .7)
            for v in (.29, .43, .57, .71):
                fill(g, L(W.o(u0, u1, v - .008, v + .008)), [('#6d5040', .75)] * 2)
                n = 7
                for k in range(n):                                               # vết đáy lọ còn in
                    u = lerp(u0, u1, (k + .5) / n)
                    h = W.k(u) * .042
                    x, y = W(u, v + .014)
                    fill(g, S([(x - h * .5, y), (x - h * .55, y - h * 1.3), (x + h * .55, y - h * 1.3), (x + h * .5, y)]), [('#c9a47a', .8), ('#b89068', .8)])
            for v in (.86, .15):
                for u in (u0 + .012, u1 - .012):
                    x, y = W(u, v - .02 if v > .5 else v + .02)
                    E(g, x, y, 5, 5, '#2c1e18')
        a, d = W(0, 0), W(0, 1)
        g.line([a, d], 9, '#4a3426', .55, blur=3)

    def dark(g):
        if toi:
            nhuom(g, '#1c1a3a', .46)
        else:
            nhuom(g, '#4a3040', .16)
        if lua:
            warm(g, 1560, 690, 900, '#ff7a3c', .62)

    def back(g):
        shell(g)
        leftwall(g)
        dark(g)
        soft(g, L([(936, 186), (962, 186), (962, 820), (936, 820)]), SG, .9, 10, 'Screen')

    def floor(g):
        """Sàn ván chạy dọc về phía cửa; vệt sáng khe cửa rạch thẳng tới máy."""
        a, d = (420, 812), (-640, 1330)
        with g.clip(L([(a[0] - 60, 806), (2440, 806), (2440, 1420), (d[0], 1420), (d[0], d[1])])):
            floor_planks(g, 806, 1400, 1040, 470, '#8f6c4c', key='sàn hiệu', across=False)
            soft(g, L([(1500, 806), (2100, 806), (2300, 900), (1400, 900)]), '#1a0e0c', .4, 16)
            if toi:
                g.c.drawRect(skia.Rect.MakeLTRB(-700, 800, 2440, 1420), g.paint('#141430', .42))
            if lua:
                pool(g, 1500, 910, 560, 88, '#ff7a3c', .95)
            soft(g, L([(938, 812), (962, 812), (1010, 1420), (800, 1420)]), SG, .75 if toi else .9, 9, 'Screen')
            if not toi:
                for i in range(4):
                    soft(g, L([(560 + i * 62, 850), (592 + i * 62, 850), (500 + i * 110, 1090), (440 + i * 110, 1090)]), SG, .5, 5, 'Screen')
        fade_top(g, 842, 856)

    def stove(g):
        """Bếp lò gang đứng, ống khói gập vào tường, sọt than gần rỗng, mấy khối gỗ biển hiệu chờ đốt; giường sắt."""
        x = 1560
        g.line([(x, 660), (x, 236), (x, 220)], 40, '#3a3a42')
        g.line([(x - 9, 660), (x - 9, 240)], 7, '#7a7a88', .6)
        g.line([(x, 236), (x + 200, 214)], 40, '#33333c')
        E(g, x + 214, 212, 17, 34, '#26262e')
        for y in (330, 520):
            B(g, x - 25, y, 50, 11, '#5a5a66', r=4, k=.4)
        contact(g, x, 904, 150, 13, .6)
        B(g, x - 130, 888, 260, 17, '#6a6a74', k=.3)
        for k in (-1, 1):
            g.curve([(x + k * 50, 850), (x + k * 66, 872), (x + k * 76, 892)], 13, '#26262e')
        p = S([(x - 60, 860), (x - 72, 800), (x - 60, 720), (x - 66, 672), (x - 30, 650), (x + 30, 650), (x + 66, 672), (x + 60, 720), (x + 72, 800), (x + 60, 860)])
        fill(g, p, ['#6d6d7a', '#3a3a44', '#1f1f28'], (x - 70, 0), (x + 70, 0))
        for y in (690, 724, 846):
            g.line([(x - 64, y), (x + 64, y)], 6, '#7a7a88', .6)
        E(g, x, 652, 74, 11, '#4a4a56')
        fill(g, R(x - 40, 742, 80, 58, 8), ['#ffd27a', '#ff6a2a', '#a52c18'] if lua else ['#1a1418', '#2c2024'], (0, 800), (0, 742))
        for k in range(4):
            g.line([(x - 27 + k * 18, 742), (x - 27 + k * 18, 800)], 5, '#26262e')
        g.c.drawRoundRect(skia.Rect.MakeXYWH(x - 44, 738, 88, 66), 9, 9, g.stroke_paint('#26262e', 7))
        fill(g, R(x - 26, 816, 52, 18, 4), ['#ff8a3c', '#7a2418'] if lua else ['#1a1418', '#2c2024'])
        fill(g, S([(x - 28, 650), (x - 34, 618), (x - 18, 600), (x + 16, 600), (x + 30, 618), (x + 26, 650)]), ['#7f8f9c', '#3f4a58'])         # ấm
        g.curve([(x + 26, 626), (x + 48, 618), (x + 52, 602)], 8, '#5a6874')
        g.curve([(x - 26, 606), (x, 572), (x + 22, 606)], 5, '#33333c')
        for i, (a, y, r) in enumerate(((1384, 904, -8), (1424, 906, 14), (1398, 876, 4), (1444, 878, -20))):         # khối gỗ trơn từ biển hiệu
            g.c.save()
            g.c.rotate(r, a, y)
            B(g, a - 28, y - 26, 58, 26, '#e0b86c', r=4, k=.35)
            g.c.restore()
        if giuong:
            contact(g, 1960, 902, 280, 12, .5)
            for a, h in ((1712, 230), (2230, 270)):
                for k in range(4):
                    g.line([(a + k * 5, 900 - h * (.4 if k else 0)), (a + k * 5, 900 - h)], 6, '#33333c')
                E(g, a + 8, 900 - h - 8, 11, 11, '#8a8a94')
            B(g, 1712, 780, 530, 22, '#4a4038', k=.3)
            fill(g, S([(1716, 784), (1722, 724), (1800, 706), (1980, 712), (2150, 700), (2236, 726), (2240, 784)]), ['#e6dcc4', '#a5957c'])
            fill(g, S([(1716, 836), (1712, 744), (1770, 712), (1900, 718), (2010, 706), (2030, 780), (2010, 846), (1900, 832), (1800, 850)]), ['#8f5a4c', '#4f2f2c'])
            for k in range(4):
                g.curve([(1740 + k * 76, 720), (1732 + k * 76, 780), (1744 + k * 74, 838)], 5, '#d9b878', .6)
        if toi:
            nhuom(g, '#1c1a3a', .30)
        if lua:
            warm(g, x - 10, 772, 300, '#ff7a3c', .42)

    def left(g):
        """Ghế đẩu, chồng sọt rỗng và chổi sát tường kệ."""
        contact(g, 210, 930, 150, 12, .5)
        for k in range(2):
            hom(g, 180 + k * 10, 930 - k * 76, 170, 74, '#9c764e', f'thùng rỗng{k}', 34, 16)
        g.line([(330, 928), (270, 560)], 10, '#a5835a')
        fill(g, S([(296, 930), (316, 850), (340, 848), (372, 930)]), ['#d9b468', '#8f6c34'])
        if toi:
            nhuom(g, '#1c1a3a', .40)

    def alive(g):
        def ve(q):
            if lua:
                q.glow(1560, 772, 260, '#ff7a3c', .55 + .07 * math.sin(q.t * 6.3) + .03 * math.sin(q.t * 11))
            shaft(q, [(938, 190), (962, 190), (1000, 1010), (850, 1010)], SG, .22)
            bui(q, 860, 1010, 230, 880, 30, '#eef4ff' if toi else '#fff3cc', .9, 2.2)
            if lua:
                steam(q, 1612, 598, 130, 26, '#f3d6c0', .3, 5)
        tu_sang(ve)(g)

    def near(g):
        c = truoc('#5a4434')
        fill(g, L([(1990, 1420), (1990, 1010), (2440, 990), (2440, 1420)]), [shade(c, .3), c])       # mép quầy cũ
        fill(g, L([(1960, 1012), (1970, 970), (2440, 946), (2440, 1000)]), [shade(c, .5), shade(c, .1)])

    b.layer(.86, dan_kho(back, y1=1000, k=1.), live=True)
    b.layer(1., tu_sang(floor), live=False)
    b.layer(1., dan_kho(stove, y1=930, k=1.), live=True)
    b.layer(1., dan_kho(left, y0=500, y1=950, k=1.), live=True)
    b.layer(1.02, alive, live=True)
    b.layer(1.6, near, blur=13)
    if lua:
        b.light(1560, 760, 620, '#ff7a3c', .44, flicker=.14)


# ================================================================ HC-BG-076
@asset('HC-BG-076', 'Ngoài rạn san hô Tutuila trong đêm, vệt sóng trắng và lân tinh', era='WW1', basis='mũi phía tây đảo Tutuila, Samoa thuộc Mỹ, tháng mười một 1918: đảo núi lửa sườn dựng, rạn viền bờ có sóng vỡ thành vạch, thuyền độc mộc một phao (paopao) để câu; hình đảo khái quát', look='cq_dem_vay')
def ngoai_ran(b, troi='dem', tuan=.55, suong=False, thuyen=2, den=0, cach=335):
    """Mặt biển ngang tầm mắt: đảo đen sừng sững trái, vạch sóng rạn trắng suốt khung, trăng phải đổ vệt vỡ, hai thuyền con cách nhau một khoảng nước. Người ngồi hoặc đứng trong thuyền, mạn che chân. Mark: 'trai' thuyền trái, 'nuoc' khoảng nước giữa, 'phai' thuyền phải (trước trăng).
    troi: 'dem' | 'rang'; tuan 0..1: trăng non tới gần đầy; suong: sương thấp; thuyen: 0..2; cach: nửa khoảng cách hai thuyền; den: số đèn trong làng ven bờ 0..5."""
    b.floor = 892
    b.mark('trai', 935 - cach)
    b.mark('nuoc', 935)
    b.mark('phai', 935 + cach)
    dem = troi == 'dem'
    MX, HY = 1340, 560

    def sky(g):
        g.vgrad(-500, -300, 2920, 880, ['#0c1734', '#1a3164', '#345a94', '#6f97c0'] if dem else ['#4f74a8', '#a59ac0', '#ffc09a', '#ffe6b8'])
        if dem:
            stars(g, -500, 2420, -280, 520, 520, a=1.)
            soft(g, S([(-520, 200), (200, -60), (900, -260), (1300, -300), (900, -120), (300, 120), (-520, 420)]), '#a5bce6', .20, 50)
            g.glow(MX, 236, 420, '#a5c4f0', .5)
            trang(g, MX, 236, 46, khuyet=max(0., 1. - tuan))
        else:
            mat_troi(g, 1560, 560, 60, a=.9)
        may_dai(g, -500, 300, 2920, 240, '#8fb0d6' if dem else '#fff0d8', .40, 1.8, 5.)

    C1 = '#0f1e3c' if dem else '#4a5a80'

    def island(g):
        """Đảo núi lửa: sống núi răng cưa phủ rừng, mũi đá dựng phía tây (phải)."""
        far = [(-520, 330), (-380, 260), (-250, 300), (-120, 180), (-30, 130), (40, 196), (130, 236), (230, 170), (300, 150), (380, 250), (500, 330), (620, 372), (720, 440), (830, 486), (900, 500)]
        fill(g, L(smooth_top(far) + [(960, HY), (-520, HY)]), [mix(C1, '#5f86bc' if dem else '#ffc9a8', .42), mix(C1, '#7fa4d0' if dem else '#ffd6b0', .55)], (0, 130), (0, HY))
        rid = [(-520, 420), (-360, 396), (-230, 330), (-140, 372), (0, 320), (110, 284), (200, 350), (330, 392), (440, 376), (560, 440), (690, 470), (800, 478), (900, 470), (960, 482), (985, 520), (992, HY)]
        fill(g, L(smooth_top(rid) + [(1004, HY + 4), (-520, HY + 4)]), [C1, shade(C1, -.25)], (0, 290), (0, HY))
        rnd = g.rng('rừng đảo')
        d = smooth_top(rid)
        for i in range(300):
            x, y = rnd.choice(d[:-12])
            u = rnd.random() ** 1.6
            E(g, x + rnd.uniform(-8, 8), lerp(y, HY - 6, u), rnd.uniform(9, 20), rnd.uniform(6, 12), mix(C1, '#4a74ac' if dem else '#ffb890', rnd.uniform(.02, .20)), .7)
        for i in range(26):                                                      # dừa ven bờ
            x = -460 + i * 48 + rnd.uniform(-14, 14)
            h = rnd.uniform(34, 62)
            q = (x + rnd.uniform(-12, 16), HY - h)
            g.curve([(x, HY), (x + 2, HY - h * .5), q], 3.4, shade(C1, -.3))
            for a in np.linspace(-1.3, 1.3, 6):
                g.curve([q, (q[0] + 11 * math.sin(a), q[1] - 8 * math.cos(a)), (q[0] + 21 * math.sin(a), q[1] + 5 + 6 * abs(a))], 3.4, shade(C1, -.3))
        for x, w in ((960, 40), (1016, 26), (1050, 14)):                         # đá sót ngoài mũi
            Q(g, [(x - w, HY + 6), (x - w * .5, HY - w * 1.1), (x + w * .3, HY - w * .8), (x + w, HY + 6)], shade(C1, -.2))
        for i in range(min(den, 5)):
            x = (180, 262, 330, 90, 420)[i]
            warm(g, x, HY - 14, 60, '#ffb45e', .9)
            E(g, x, HY - 13, 4, 5, '#ffe9a8')

    def sea(g):
        c = ['#5f8abc', '#2f5488', '#1a3766', '#0f2246'] if dem else ['#ffd9b0', '#c99a9c', '#7f7a9c', '#4a5480']
        mat_nuoc(g, HY, 1400, c, 'biển samoa', n=110, c='#a5c4ec' if dem else '#fff0dc', a=.36)
        if dem:
            g.glow(MX, 640, 260, '#a5c8f4', .45)
            lap_lanh(g, MX - 40, MX + 40, HY + 4, 700, '#f3f7ff', 1., 90, 'trăng vỡ', 6, 80)
            lap_lanh(g, MX - 80, MX + 80, 660, 900, '#eaf2ff', 1., 80, 'trăng vỡ gần', 14, 150)
        else:
            lap_lanh(g, 1440, 1680, HY + 6, 1000, '#fff3cc', .9, 46, 'nắng sớm biển', 9, 120)

    def reef(g):
        """Vạch sóng rạn: dải trắng dày mỏng thở theo nhịp, bụi nước hắt lên."""
        def ve(q):
            for j, (y, h, a) in enumerate(((612, 15, .95), (630, 9, .55), (650, 6, .35))):
                n = 58
                top, bot = [], []
                for i in range(n + 1):
                    x = lerp(-520, 2440, i / n)
                    k = .55 + .45 * math.sin(i * .9 + j * 2 + .7 * math.sin(i * .37 + q.t * .5)) * math.sin(i * .23 + q.t * .8 + j)
                    yy = y + 5 * math.sin(i * .31 + j)
                    top.append((x, yy - h * max(.12, k)))
                    bot.append((x, yy + h * .22))
                fill(q, L(smooth_top(top, 4) + bot[::-1]), ['#ffffff', '#c4dcf6' if dem else '#ffe6d0'], a=a)
            for i in range(9):
                u = (q.t * .28 + i * .377) % 1.
                x = -300 + (i * 733 % 2500)
                q.glow(x, 604 - 14 * u, 60 + 40 * u, '#eaf4ff', .34 * (1 - u))
        tu_sang(ve)(g)

    HULL = ((935 - cach, 1), (935 + cach, -1))[:max(0, min(2, thuyen))]

    def swell(g):
        """Sóng lừng gần, tối hơn, viền trăng."""
        cs = ('#234878', '#1b3a68', '#142c54') if dem else ('#a58a9c', '#7f7494', '#5a5c84')
        for j, (y, c) in enumerate(((770, cs[0]), (836, cs[1]), (896, cs[2]))):
            t = [(x, y + 9 * math.sin(x * .006 + j * 1.9 + g.t * .7) + 5 * math.sin(x * .015 - g.t * .5 + j)) for x in range(-520, 2461, 60)]
            fill(g, L(smooth_top(t, 3) + [(2440, 1420), (-520, 1420)]), [c, shade(c, -.18)], (0, y), (0, y + 260))
            g.curve(smooth_top(t, 3), 3, '#8fb4e0' if dem else '#ffe0c4', .55)

    def ama(g):
        """Phao và hai cần của thuyền, phía xa mạn."""
        for x, f in HULL:
            y = 866 + 3 * math.sin(g.t * 1.1 + x)
            for d in (-120, 110):
                g.curve([(x + d, y + 4), (x + d + 12, y - 30), (x + d + 26, y - 22)], 8, '#6d5a48' if dem else '#8f7058')
            g.curve([(x - 190, y - 16), (x, y - 24), (x + 214, y - 20)], 15, '#4a4a58' if dem else '#7a6050')
            g.curve([(x - 186, y - 20), (x, y - 28), (x + 210, y - 24)], 4, '#a5bce0' if dem else '#ffdcb8', .7)

    def front(g):
        """Mạn thuyền gần máy che chân người, nước ôm mạn, lân tinh theo mái chèo."""
        for x, f in HULL:
            dy = 3 * math.sin(g.t * 1.1 + x)
            g.c.save()
            g.c.translate(0, dy)
            c = '#7a6250' if dem else '#8f6c50'
            top = smooth_top([(x - f * 300, 846), (x - f * 250, 860), (x - 60 * f, 868), (x + 120 * f, 864), (x + 262 * f, 848), (x + 330 * f, 822)])
            hull = L(top + smooth_top([(x + 330 * f, 822), (x + 286 * f, 880), (x + 190 * f, 918), (x - 160 * f, 922), (x - 268 * f, 892), (x - 300 * f, 846)]))
            fill(g, hull, [shade(c, .16), shade(c, -.40)], (0, 840), (0, 922))
            tex(g, hull, 'go', 1., .4, 'Overlay')
            g.curve(top, 9, shade(c, .30))
            g.curve([(a, d - 3) for a, d in top], 3, '#c4dcff' if dem else '#ffe6c4', .75)
            for d in (-120, 110):
                g.line([(x + d - 9, 862), (x + d + 9, 862)], 13, shade(c, -.2))
            g.c.restore()
        c = '#17325e' if dem else '#6a6288'
        t = [(x, 916 + 7 * math.sin(x * .008 + g.t * .8) + 4 * math.sin(x * .019 - g.t * .6)) for x in range(-520, 2461, 50)]
        fill(g, L(smooth_top(t, 3) + [(2440, 1420), (-520, 1420)]), [c, '#0f2246' if dem else '#454a74', '#0a1836' if dem else '#33385e'], (0, 910), (0, 1200))
        g.curve(smooth_top(t, 3), 3.4, '#a5c8f0' if dem else '#ffe6cc', .7)

        def ve(q):
            lap_lanh(q, MX - 130 if dem else 1420, MX + 130 if dem else 1720, 930, 1090, '#eaf2ff' if dem else '#fff3cc', .8, 24, 'vỡ gần', 12, 150)
            if dem:                                                              # lân tinh
                rnd = q.rng('lân tinh')
                for i in range(70):
                    x0 = HULL[i % len(HULL)][0] if HULL else 960
                    x, y = x0 + rnd.gauss(0, 190), rnd.uniform(922, 1010)
                    a = max(0., math.sin(q.t * rnd.uniform(.8, 1.9) + rnd.uniform(0, 6.3)))
                    if a > .05:
                        E(q, x, y, rnd.uniform(4, 13), rnd.uniform(1.6, 3.4), '#8ffff0', .85 * a)
                for x0, f in HULL:
                    for k in range(3):
                        u = (q.t * .35 + k / 3) % 1.
                        q.glow(x0 - f * (210 + 120 * u), 934 + 8 * k, 70 + 40 * u, '#5fe6dc', .42 * (1 - u))
        tu_sang(ve)(g)
        if suong:
            tu_sang(lambda q: [drift(q, 640 + k * 90, 130, '#b8ccec' if dem else '#fff0e0', .55, 6, 12. + 6 * k, f'sương biển{k}', 560) for k in range(3)])(g)

    def near(g):
        c = truoc('#142c54' if dem else '#5a5c84')
        fill(g, S([(-520, 1420), (-520, 1080), (-200, 1050), (300, 1090), (800, 1130), (1400, 1100), (2000, 1060), (2440, 1090), (2440, 1420)]), [shade(c, .3), c])

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.18, dan_kho(island, y1=600, k=1.), live=True)
    b.layer(.34, tu_sang(sea), live=True)
    b.layer(.46, reef, live=True)
    b.layer(.92, tu_sang(swell), live=True)
    b.layer(.99, tu_sang(ama), live=True)
    b.layer(1.03, tu_sang(front), live=True)
    b.layer(1.6, near, blur=16)
