"""Bối cảnh lô 06: HC-BG-077 đến HC-BG-098. Samoa, Bandō, Wünsdorf, kho lưu trữ, Việt Nam 1945, Camargue, Leningrad, Shikoku, Hồng Khẩu, Na Uy, Piraeus.
Bộ vẽ: _kit, kit_a_canh, kit_a_nha và kit_b_nen. Phông vẽ màu trung tính; `look` đổi giờ và không khí."""
from ...core.registry import asset
from .kit_b_nen import *


# ================================================================ HC-BG-077
@asset('HC-BG-077', 'Nhà fale mở vách, cột tròn, chiếu, nhìn thẳng ra biển', era='WW1', basis='fale tele ở Tutuila, Samoa thuộc Mỹ, 1918: nhà không vách, cột tròn quanh nền sỏi san hô, mái tranh vòm trên khung cong buộc dây dừa, mành lá pola cuốn dưới diềm, chiếu lá dứa', look='cq_som_mai')
def nha_fale(b, gio='sang', den=None, mua=False, manh=True, com=False):
    """Trong nhà không vách nhìn thẳng ra đầm và rạn san hô; bóng cột kẻ sọc trên chiếu. Mark: 'bien' giữa chiếu, 'trai', 'phai', 'cot' tựa cột phải.
    gio: 'sang' | 'chieu' | 'dem'; den: đèn bão treo (tự bật khi tối); mua=True: màn mưa ngoài diềm; manh: mành lá buông một ô; com=True: mâm lá chuối giữa chiếu."""
    b.floor = 896
    for k, x in dict(trai=600, bien=960, phai=1300, cot=1420).items():
        b.mark(k, x)
    dem, chieu = gio == 'dem', gio == 'chieu'
    den = (dem or chieu) if den is None else den
    N = [['#2f8fa8', '#4db3b8', '#8fd6c8'], ['#5a6a9c', '#a8808e', '#e0a884'], ['#14254c', '#223c70', '#3a5a90']][1 if chieu else 2 if dem else 0]

    def sky(g):
        troi(g, 'mua' if mua else {'sang': 'sang', 'chieu': 'hoang', 'dem': 'dem'}[gio], 520, 120, 3)
        if not mua and not dem:
            mat_troi(g, 1010, 330 if gio == 'sang' else 452, 62, '#fffbe6' if gio == 'sang' else '#ffd9a0', '#ffe9b8' if gio == 'sang' else '#ff9a5a', .55)
        elif dem and not mua:
            trang(g, 1030, 430, 34)
        c = mix('#5a8a78', TROI['sang'][2], .35) if gio == 'sang' else '#4a4668' if chieu else '#1c2c50'
        p = mui_dat(g, -520, 700, 503, 210, c, 'Tutuila', 1, shade(c, .12))
        if gio == 'sang':
            suon(g, p, shade(c, -.2), shade(c, .16), 'sườn Tutuila', 70, .45)
        mat_nuoc(g, 500, 905, N, 'đầm', stops=[0, .30, 1], a=.35)
        for i, (y, a) in enumerate(((536, .95), (543, .6))):                     # rạn san hô: vệt trắng dài
            r = g.rng(f'rạn{i}')
            x = -500
            while x < 2420:
                w = r.uniform(60, 260)
                g.line([(x, y + r.uniform(-2, 2)), (x + w, y + r.uniform(-2, 2))], r.uniform(3, 7), '#ffffff' if not dem else '#9fb8e0', a)
                x += w + r.uniform(10, 60)
        if gio != 'sang':
            g.glow(1010 if chieu else 1030, 590, 260, '#ffc27a' if chieu else '#a8c4f0', .45, sy=.7)

    def sheen(g):
        lap_lanh(g, 780, 1260, 556, 690, '#fff6d8' if not dem else '#cfe0ff', .8, 34)
        for i in range(3):
            y = 700 + i * 24 + 6 * math.sin(g.t * .5 + i)
            g.curve([(x, y + 5 * math.sin(x * .006 + i * 2 + g.t * .4)) for x in range(-500, 2430, 140)], 4, '#ffffff' if not dem else '#9fb8e0', .5)

    def beach(g):
        y = lambda x: 770 + 10 * math.sin(x * .004)
        fill(g, L([(x, y(x)) for x in range(-500, 2421, 80)] + [(2420, 905), (-500, 905)]), ['#f0e2c0', '#d8c49a'])
        tex(g, R(-500, 760, 2920, 150), 'min', 1., .3)
        co_cay(g, 350, 800, 330, '#4a7f42', 'dừa trái', 12, gio=.4)
        co_cay(g, 1300, 790, 370, '#437a3e', 'dừa phải', 13, gio=.5)
        co_cay(g, 1640, 806, 380, '#437a3e', 'dừa phải 2', 12, gio=.5)
        x, y0 = 1180, 822                                                       # thuyền paopao có phao cạnh
        fill(g, S([(x - 190, y0 - 34), (x + 200, y0 - 38), (x + 160, y0), (x - 150, y0)]), ['#94582e', '#4e2f1c'])
        for k in (-80, 70):
            g.curve([(x + k, y0 - 34), (x + k + 20, y0 - 52), (x + k + 34, y0 + 14)], 6, '#7a5638')
        g.line([(x - 130, y0 + 16), (x + 170, y0 + 16)], 11, '#8a6040')
        if dem or chieu:
            nhuom(g, '#1a2c60' if dem else '#5a3a68', .46 if dem else .22)

    def rain(g):
        rem_mua(g, -200, 2120, 300, 860, '#eaf4fa', .55, 70)

    def frame(g):
        """Cột tròn, đà vòm, mái tranh vòm nhìn từ bên trong, mành pola cuốn."""
        c = '#7d5a3c'
        for x in (-180, 170, 520, 1400, 1750, 2100):
            post(g, x, 230, 880, 40, c, round_=True, base='#cfc6b2')
        for i, (x0, x1) in enumerate(((190, 500), (540, 1380), (1420, 1730), (1770, 2080), (-160, 150))):
            y = 330
            if manh and i == 2:                                                 # một ô buông mành lá dừa đan
                fill(g, R(x0, y, x1 - x0, 400), ['#b59a62', '#8d7446'])
                for j in range(20):
                    for k in range(10):
                        g.line([(x0 + k * 31, y + j * 20 + 18), (x0 + k * 31 + 31, y + j * 20 + 2)], 5, shade('#a58a56', .25 if (j + k) % 2 else -.28), .7)
                B(g, x0, y + 398, x1 - x0, 10, '#6d5232')
            else:
                for k in range(3):
                    g.line([(x0, y + k * 11), (x1, y + k * 11)], 13, shade('#a58a56', .15 - k * .18), cap='round')
                for x in np.arange(x0 + 40, x1, 90):
                    g.line([(x, y - 14), (x, y + 32)], 4, '#e6d2a0')
        dome = L([(-500, -300), (2420, -300), (2420, 372), (2100, 336)] + [(960 + 1160 * math.cos(math.pi * i / 24), 336 - 60 * math.sin(math.pi * i / 24)) for i in range(25)] + [(-180, 336), (-500, 372)])
        fill(g, dome, ['#4a3420', '#8a6a42'], (0, -300), (0, 330))
        with g.clip(dome):
            for i in range(64):                                                 # rui mái tỏa từ nóc
                u = (i + .5) / 64
                g.line([(960 + (u - .5) * 900, -330), (lerp(-900, 2820, u), 372)], 9, shade('#7a5a36', .2 if i % 2 else -.1), .75)
            for j in range(9):                                                  # đòn tay cong, nút buộc dây dừa
                v = j / 8
                y, rx = lerp(-230, 330, v ** .8), lerp(560, 1500, v)
                pts = [(960 + rx * math.cos(math.pi * k / 20), y - 46 * (1 - .3 * v) * math.sin(math.pi * k / 20) + 14) for k in range(21)]
                g.curve(pts, 13, '#5e4226')
                g.curve([(p, q - 4) for p, q in pts], 3, '#c9a56c', .6)
                for p, q in pts[::2]:
                    g.line([(p - 5, q - 9), (p + 5, q + 9)], 6, '#e0c890', .8)
            falloff(g, 960, 380, 900, '#120a08', .42, .30)
        r = g.rng('rua mái')
        for i in range(230):
            x = lerp(-500, 2420, i / 230)
            u = clamp((x - 960) / 1160, -1, 1)
            y = 336 - 60 * math.sqrt(max(0, 1 - u * u)) if abs(x - 960) < 1160 else 350
            g.line([(x, y - 4), (x + r.uniform(-6, 6), y + r.uniform(14, 34))], 4, shade('#a5834f', r.uniform(-.4, .2)), .9)
        if den:
            den_bao(g, 700, 520, 1.1, treo=200)
        if dem or chieu:
            nhuom(g, '#141c44' if dem else '#40264c', .40 if dem else .22)

    def mats(g):
        """Nền sỏi san hô trải chiếu chồng mép, diềm len đỏ."""
        P = Persp(960, 500, 896)
        ground(g, 852, '#c9bfa8', pebbles=160, a=.3)
        for i, (X0, X1, s0, s1, c) in enumerate(((-1500, -560, .90, 1.16, '#c9ab72'), (-620, 330, .91, 1.22, '#d6bc86'), (300, 1080, .90, 1.18, '#c4a468'), (1040, 1900, .92, 1.24, '#d2b67c'), (-1100, 20, 1.20, 1.9, '#d9c08c'), (-30, 1300, 1.16, 1.86, '#cbae76'))):
            q = [P(X0, 0, s0), P(X1, 0, s0), P(X1, 0, s1), P(X0, 0, s1)]
            soft(g, L([(x, y + 6) for x, y in q]), '#2a1c12', .4, 6)
            fill(g, L(q), [shade(c, .10), shade(c, -.10)])
            with g.clip(L(q)):
                for k in range(26):
                    X = lerp(X0, X1, k / 26)
                    g.line([P(X, 0, s0), P(X, 0, s1)], 5, shade(c, .22 if k % 2 else -.16), .45)
                for s in P.depth(s0, s1, 16):
                    g.line([P(X0, 0, s), P(X1, 0, s)], 2.4, shade(c, -.3), .45)
            for X in (X0, X1):
                a, d = P(X, 0, s0), P(X, 0, s1)
                for k in range(12):
                    p = (lerp(a[0], d[0], k / 12), lerp(a[1], d[1], k / 12))
                    g.line([p, (p[0] + (14 if X == X1 else -14), p[1] + 5)], 5, '#b8443a' if k % 3 else '#d9a04a')
        for x in (170, 520, 1400, 1750):                                        # bóng cột đổ về phía máy
            a = x + (x - 960) * .02
            soft(g, L([(a - 22, 880), (a + 22, 880), (a + (x - 960) * .55 + 46, 1330), (a + (x - 960) * .55 - 46, 1330)]), '#2a1a1c', .34 if not dem else .5, 9)
        if com:
            fill(g, S([(820, 930), (960, 918), (1120, 930), (1080, 960), (860, 960)]), ['#7f9f56', '#557a3c'])
            for x, r, c in ((890, 18, '#b88a5a'), (930, 16, '#a57a4c'), (985, 20, '#e6d9c0'), (1040, 17, '#c98f6a')):
                E(g, x, 936, r, r * .6, c)
        if dem or chieu:
            nhuom(g, '#141c44' if dem else '#40264c', .40 if dem else .16)
            if den:
                pool(g, 700, 920, 420, 70, '#ffb45e', .5)
        fade_top(g, 850, 870)

    def lamp(g):
        ngon(g, 700, 508, 20, 210, .9)
        g.glow(700, 500, 480, '#ffb45e', .22)

    def near(g):
        timber(g, [(-330, -320), (-330, 1420)], 210, c=truoc('#4a3422'))
        fill(g, S([(1700, 1400), (1720, 1210), (1900, 1170), (2420, 1180), (2420, 1400)]), [truoc('#6d5638'), truoc('#3a2c1c')])

    b.layer(.04, dan_kho(sky, y1=910), live=True)
    b.layer(.10, tu_sang(sheen), live=True)
    b.layer(.34, beach)
    if mua:
        b.layer(.80, tu_sang(rain), live=True)
    b.layer(.86, frame)
    b.layer(1., mats)
    if den:
        b.layer(.86, lamp, live=True)
        b.light(700, 500, 460, '#ffb45e', .40, flicker=.05, depth=.86)
    b.layer(1.6, near, blur=12)
    if gio == 'sang' and not mua:
        b.light(1000, 420, 760, '#fff0cc', .22, depth=.1)


# ================================================================ HC-BG-078
@asset('HC-BG-078', 'Xưởng mộc mở vách nhìn ra ruộng lúa', era='WW1', basis='xưởng mộc ở Bandō (nay thuộc Naruto, Tokushima), 1917 đến 1920: nhà khung gỗ Nhật, vách ván và cửa lùa đẩy hết sang bên, giá cưa bào, xà dài trên mễ; ruộng lúa và nhà mái rạ ngoài hiên', look='cq_ngay_gio')
def xuong_moc(b, mua='he', mua_roi=False, xa=True):
    """Trong xưởng nhìn chéo ra ruộng: vách đồ nghề bên trái chạy sâu, bên phải mở hết ra ruộng. Mark: 'xa_dai' đầu cây xà, 'giua', 'hien' mép hiên, 'do_nghe'.
    mua: 'he' lúa xanh | 'thu' lúa vàng | 'dong' ruộng trơ, sương | 'xuan' ruộng nước; mua_roi: mưa; xa=False: cất cây xà."""
    b.floor = 896
    for k, x in dict(do_nghe=520, xa_dai=820, giua=1060, hien=1500).items():
        b.mark(k, x)
    P = Persp(1240, 520, 896)
    LUA = dict(he=('#7fa64e', '#5f8a3e'), thu=('#d9b04e', '#b5863a'), dong=('#b0a488', '#8d8268'), xuan=('#a9c8d0', '#84a8b4'))[mua]

    def out(g):
        troi(g, 'mua' if mua_roi else 'tuyet' if mua == 'dong' else 'sang', 560, 0, 3)
        for y, h, c, k in ((520, 130, '#9fb4bc', 'xa'), (548, 90, '#7f9c94', 'giữa')):
            nui(g, y, h, c, 'Asan' + k, .005, shade(c, .2), 600)
        for i, s in enumerate((.20, .27, .37, .52, .74, 1.05)):                  # từng thửa ruộng, bờ thẳng
            y0, y1 = 520 + 376 * s * .55 + 6, 520 + 376 * (.20, .27, .37, .52, .74, 1.05, 1.5)[i + 1] * .55 + 6
            fill(g, R(-500, y0, 2920, y1 - y0 + 1), [shade(LUA[0], .12 - .03 * i), LUA[1]])
            if mua == 'xuan':
                g.line([(-500, y0 + 8), (2420, y0 + 8)], 3, '#ffffff', .5)
            n = int(210 / (1 + i))
            r = g.rng(f'lúa{i}')
            for _ in range(n):
                x, y = r.uniform(500, 2100), r.uniform(y0, y1)
                g.line([(x, y), (x + r.uniform(-4, 4) * s, y - 26 * s)], 5 * s + .8, shade(LUA[1 if mua != 'xuan' else 0], r.uniform(-.25, .3)) if mua != 'xuan' else '#7fa64e', .7)
            g.line([(-500, y0), (2420, y0 + 1)], 5 + 7 * s, '#8d7a52', .9)
        for x, w in ((1010, 150), (1560, 210)):                                 # nhà nông mái rạ
            B(g, x + 14, 556, w - 28, 44, '#d9ccb0', k=.2)
            for k in range(4):
                B(g, x + 24 + k * (w - 40) / 4, 562, (w - 60) / 5, 38, '#7a5e44')
            mai_tranh(g, x, x + w, 560, 500, 26, '#a58c5c', f'rạ{x}')
        for x, h in ((1250, 90), (1290, 120), (1810, 130)):
            thong(g, x, 600, h, '#4f6f50', f'th{x}')
        for i in range(3):
            bong_nguoi(g, 1370 + i * 46, 640 + i * 6, 46, dan(g, i), viec='cuoc' if i % 2 else None)

    def rain(g):
        rem_mua(g, 980, 2300, 214, 850, '#eaf2f6', .55, 46)

    def room(g):
        """Khung nhà: vách trái chạy sâu có giá đồ nghề, trần kèo, cột cửa mở bên phải."""
        c = '#8f6d4a'
        X0, sb = -1560, .52
        a = P(X0, 0, sb)
        fill(g, L([(-500, -300), (2420, -300), (2420, 204), (850, 204), (850, 700), (-500, 700)]), ['#4a3526', '#6d4f36'], (0, -300), (0, 200))
        for i in range(22):                                                     # rui và ván mái
            x = lerp(420, 2300, i / 21)
            g.line([(x, 150), (lerp(-1500, 3400, i / 21), -320)], 9, '#3a281c', .8)
        fill(g, L([P(X0, 0, 1.9), P(X0, 0, sb), P(X0, 760, sb), P(X0, 760, 1.9)]), [shade(c, .12), shade(c, -.28)], (a[0], 0), (-500, 0))
        for s in P.depth(sb, 1.9, 17):                                          # mạch ván vách trái
            g.line([P(X0, 0, s), P(X0, 760, s)], 3 * s, shade(c, -.45), .7)
        xw = P(X0, 0, sb)[0]
        planks_v(g, xw, 850, 122, 716, 46, shade(c, -.06), 'vách sau xưởng')
        for x in (xw + 6, 850):
            timber(g, [(x, 90), (x, 716)], 26, c=shade(c, -.25))
        for y in (250, 392):                                                    # giá đồ nghề trên vách sau
            B(g, xw + 26, y + 96, 850 - xw - 56, 12, shade(c, .18), k=.3)
        r = g.rng('đồ nghề')
        x = xw + 60
        while x < 800:                                                          # cưa kéo, đục, bào
            k = r.random()
            if k < .38:
                g.line([(x, 262), (x, 300)], 9, '#c9a56c')
                fill(g, L([(x - 5, 300), (x + 5, 300), (x + 17, 342), (x - 15, 342)]), ['#cfd6d8', '#8a969c'])
                x += 46
            elif k < .72:
                g.line([(x, 272), (x, 312)], 8, '#b58a54')
                g.line([(x, 312), (x, 340)], 5, '#aab4b8')
                x += 26
            else:
                B(g, x - 10, 326, 54, 20, '#d9b67c', r=3, k=.3)
                g.line([(x + 14, 322), (x + 22, 340)], 6, '#5a666c')
                x += 76
        for i in range(9):
            x = xw + 60 + i * 46
            B(g, x, 440 + (i % 3) * 4, 30, 48 - (i % 3) * 4, ('#a5764c', '#c9a56c', '#7d5a3c')[i % 3], r=4, k=.3)
        for s in (1.62, 1.18, .86, .64):                                        # xà ngang và kèo cong
            y = P(0, 740, s)[1]
            g.curve([P(X0, 716, s), P(-300, 768, s), P(900, 730, s)], 44 * s, shade(c, -.22))
            g.curve([P(X0, 728, s), P(-300, 780, s), P(900, 742, s)], 8 * s, shade(c, .25), .6)
        xr = 2050
        B(g, 850, 96, 2420 - 850, 92, shade(c, -.12), k=.3)                     # xà trên cửa mở
        B(g, 850, 186, 2420 - 850, 18, shade(c, .22))
        for x in (878, 1838):
            timber(g, [(x, 188), (x, 812)], 42, c=shade(c, -.05))
        for i in range(3):                                                      # cánh cửa lùa giấy dồn về phải
            B(g, 1866 + i * 34, 206, 210, 606, '#e9dfc8', k=.12)
            for k in range(4):
                g.line([(1866 + i * 34 + 52 * k, 206), (1866 + i * 34 + 52 * k, 812)], 5, '#7d5c40')
            for k in range(8):
                g.line([(1866 + i * 34, 206 + 76 * k), (2076 + i * 34, 206 + 76 * k)], 5, '#7d5c40')
        fill(g, L([(850, 716), (850, 812), (2420, 812), (2420, 790), (900, 790)]), ['#b08a5c', '#8a6640'])
        B(g, 850, 806, 1570, 26, '#a57f54', k=.3)                                # thềm hiên
        fill(g, L([(-500, 1200), (xw, 716), (850, 716), (850, 832), (2420, 832), (2420, 1200)]), ['#7d6244', '#9a7a54'], (0, 716), (0, 900))
        falloff(g, 1300, 560, 1500, '#120b0c', .5, .32)
        fill(g, L([(xw, 716), (850, 716), (850, 700), (xw, 700)]), [('#1a1010', .35)] * 2, blur=6)

    def beam(g):
        """Cây xà dài đang bào, kê trên hai con mễ; chồng ván bên trái."""
        for x in (930, 1560):
            for k in (-1, 1):
                timber(g, [(x, 786), (x + k * 46, 884)], 16, c='#7d5a3c')
            B(g, x - 62, 772, 124, 18, '#8a6644', k=.3)
        fill(g, R(640, 716, 1150, 58, 3), ['#e6c48c', '#b5864e'])
        tex(g, R(640, 716, 1150, 58), 'go', 1.4, .5, rot=90)
        fill(g, R(640, 712, 1150, 14, 3), ['#f6deb0', '#e6c48c'])
        B(g, 628, 714, 16, 60, '#d6aa6c', k=.2)
        B(g, 1500, 690, 92, 26, '#c9a064', r=3, k=.3)                            # cái bào nằm trên xà
        g.line([(1540, 676), (1552, 700)], 10, '#7f8a90')
        r = g.rng('vỏ bào xà')
        for i in range(16):
            x = 1330 + i * 14
            g.curve([(x, 712), (x + 8, 690 - r.uniform(0, 16)), (x + 20, 704), (x + 10, 711)], 4, shade('#ecd09a', r.uniform(-.1, .15)))

    def stack(g):
        for j in range(6):
            B(g, -120 + j * 14, 858 - j * 26, 560 - j * 12, 25, shade('#c9a064', -.1 + .06 * (j % 3)), k=.3)
            for i in range(5):
                E(g, 420 + j * 2 - 6, 870 - j * 26, 4, 8, '#8a6238')
        contact(g, 160, 888, 340, 14, .4)

    def floor(g):
        ground(g, 850, '#8f7552', pebbles=20, a=.25)
        r = g.rng('vỏ bào')
        for i in range(210):                                                    # vỏ bào cuộn vàng rải theo cây xà
            x, y = r.gauss(1100, 420), r.uniform(872, 1070)
            k = lerp(.7, 1.7, (y - 872) / 200)
            c = shade(r.choice(('#ecd09a', '#dcb878', '#f3dfb4')), r.uniform(-.15, .1))
            a = r.uniform(0, 6.28)
            g.curve([(x + 13 * k * math.cos(a + t) * (1 - t * .11), y + 6 * k * math.sin(a + t) * (1 - t * .11)) for t in np.arange(0, 5.4, .9)], 3.4 * k, c, .95)
        for x in (1080, 1420, 1760):                                            # nắng lọt giữa cột
            fill(g, L([(x - 60, 850), (x + 190, 850), (x - 80, 1150), (x - 430, 1150)]), [('#fff0c8', .34), ('#fff0c8', .06)], (0, 850), (0, 1150), mode='Screen', blur=9)
        fade_top(g, 848, 872)

    def sun(g):
        for x in (1120, 1500):
            shaft(g, [(x, 210), (x + 260, 210), (x - 260, 900), (x - 640, 900)], '#fff0c4', .15, 26)
        bui(g, 560, 1700, 260, 860, 46, '#fff0c8', .75, 2.4)

    def near(g):
        g.line([(1980, -320), (2040, 420)], 16, truoc('#5a4630'))
        fill(g, L([(1970, 400), (2110, 400), (2160, 800), (1930, 800)]), [truoc('#7a868c'), truoc('#56626a')])

    b.layer(.08, dan_kho(out, y1=1000), live=True)
    if mua_roi:
        b.layer(.76, tu_sang(rain), live=True)
    b.layer(.82, room)
    b.layer(.92, stack)
    if xa:
        b.layer(.94, beam)
    b.layer(1., floor)
    if not mua_roi:
        b.layer(.98, tu_sang(sun), live=True)
        b.light(1500, 420, 900, '#fff0c8', .26, depth=.5)
    b.layer(1.6, near, blur=12)


# ================================================================ HC-BG-079
@asset('HC-BG-079', 'Nhà gỗ dài trong trại, sân khấu dựng dở rồi hoàn chỉnh', era='WW1', basis='lán số 1 trại Bandō, Tokushima, được cải thành phòng nhạc và sân khấu: nhà gỗ một tầng dài 72,9 m rộng 7,5 m, cửa sổ kính hai vách, dãy kèo hở; rèm và phông vẽ tay do người trong trại làm', look='ww1_van_phong')
def lan_san_khau(b, san_khau='xong', dem=False, khach=False, ghe_=True):
    """Nhìn dọc lán về phía sân khấu, dãy kèo lùi dần dồn mắt vào khung rèm. Mark: 'giua', 'trai', 'phai', 'mep_san' (chân sân khấu, xa).
    san_khau: 'do' khung sườn, ván, thang | 'xong' đủ rèm và phông; dem: đèn dầu chân sân khấu sáng, cửa sổ tối; khach: kín người xem nhìn từ sau lưng; ghe_: dãy ghế băng."""
    b.floor = 896
    for k, x in dict(trai=600, giua=960, phai=1320).items():
        b.mark(k, x)
    b.mark('mep_san', 960, 800)
    P = Persp(960, 610, 896)
    W, H, sb = 960, 640, .40
    c = '#a08260'
    xong = san_khau == 'xong'

    def hall(g):
        phong(g, P, -W, W, H, sb, shade(c, -.1), '#8d6e4c', '#5e4632')
        van_san(g, P, -W, W, sb, 1.05, 120)
        for sg in (-1, 1):
            for Y in (90, 190, 480, 560):                                       # ván ngang
                g.line([P(sg * W, Y, sb), P(sg * W, Y, 1.9)], 3, shade(c, -.4), .5)
            for i, (s0, s1) in enumerate(((.43, .50), (.545, .655), (.73, .93), (1.07, 1.52))):
                cua_vach(g, P, sg * W, s0, s1, 200, 460, '#d9ccb0', ['#1c2a4c', '#33466e'] if dem else ['#f6f2e2', '#dce6e2'], (3, 3), 11)
        for s in (.415, .52, .69, 1.0, 1.62):                                   # khung kèo: cột, xà, thanh chống
            d = 34 * s
            T = lambda p, q, k=1.: timber(g, [P(*p, s), P(*q, s)], d * k, c=shade(c, -.30 + .1 * s), grain=0)
            for sg in (-1, 1):
                T((sg * W * .985, 0), (sg * W * .985, H))
                T((sg * W, H * .74), (sg * W * .74, H), .7)
                T((sg * W, H), (0, H + 330), .8)
            T((-W, H), (W, H), 1.1)
            T((0, H), (0, H + 330), .7)

    def stage(g):
        q = lambda X, Y, s=.42: P(X, Y, s)
        T = lambda a, b_, w=20, k=0.: timber(g, [q(*a), q(*b_)], w * .42, c=shade('#8a6644', k), grain=0)
        X, Ys = 760, 118
        if not xong:                                                             # khung sườn, sàn ván lát nửa chừng, thang, ngựa cưa
            fill(g, L([q(-X, 0), q(X, 0), q(X, Ys), q(-X, Ys)]), ['#2c2220', '#1c1616'])
            for i in range(9):
                T((-X + i * 190, 0), (-X + i * 190, Ys), 34)
            T((-X, Ys), (X, Ys), 40, .15)
            T((-X, Ys * .5), (X, Ys * .5), 18)
            fill(g, L([P(-X, Ys, .42), P(120, Ys, .42), P(120, Ys, .405), P(-X, Ys, .405)]), ['#d9b67c', '#c49a5c'])
            for x in (-700, -240, 240, 700):
                T((x, Ys), (x, 560), 30, .05)
            T((-720, 560), (720, 560), 34, .1)
            T((-700, 150), (-240, 540), 18)
            T((700, 150), (240, 540), 18)
            fill(g, L([q(-690, 556), q(-250, 556), q(-250, 330), q(-690, 330)]), ['#cbbd9c', '#b5a582'])   # một tấm phông căng thử
            for a in ((330, 0, 420, 500), (410, 0, 500, 500)):                   # thang dựa
                T(a[:2], a[2:], 16, .3)
            for k in range(9):
                T((336 + k * 10, 30 + k * 54), (418 + k * 10, 30 + k * 54), 11, .3)
        else:
            fill(g, L([q(-X, 0), q(X, 0), q(X, Ys), q(-X, Ys)]), ['#7a5a40', '#5e4430'])
            for i in range(13):
                g.line([q(-X + i * 127, 4), q(-X + i * 127, Ys)], 2, '#3a2a20', .6)
            a, b_ = q(-640, 540), q(640, Ys)
            fill(g, L([q(-640, Ys), q(640, Ys), q(640, 540), q(-640, 540)]), ['#cfe0dc', '#f0dcae'])      # phông trời
            nui(g, q(0, 330)[1], 46, '#8fa8a0', 'phông núi', .03, '#a9bda8', q(0, 230)[1], int(a[0]) - 6, int(b_[0]) + 20)
            nui(g, q(0, 250)[1], 26, '#7f9c62', 'phông đồi', .02, '#8fa86c', b_[1], int(a[0]) - 6, int(b_[0]) + 20)
            for x, h in ((-430, 260), (-330, 200), (380, 280)):
                thong(g, *q(x, Ys + 10), h * .42, '#4a6a4e', f'phông{x}')
            fill(g, L([q(140, Ys + 6), q(300, Ys + 6), q(300, 230), q(220, 300), q(140, 230)]), ['#e6d2ae', '#cbb088'])   # nhà vẽ trên phông
            for sg in (-1, 1):
                x0, x1 = sorted((q(sg * 700, 0)[0], q(sg * 430, 0)[0]))
                rem(g, x0, x1, q(0, 548)[1], q(0, Ys + 4)[1], '#a5463c', 8, f'rèm sân khấu{sg}', 4)
                g.curve([q(sg * 440, 330), q(sg * 520, 300), q(sg * 700, 322)], 5, '#e0b860')
            x0, x1 = q(-740, 0)[0], q(740, 0)[0]
            y0 = q(0, 620)[1]
            for i in range(9):                                                  # diềm rèm trên võng cánh cung
                xa, xb = lerp(x0, x1, i / 9), lerp(x0, x1, (i + 1) / 9)
                fill(g, S([(xa, y0), (xb, y0), (xb, y0 + 26), ((xa + xb) / 2, y0 + 48), (xa, y0 + 26)]), ['#8f3630', '#b8584a'])
                g.curve([(xa, y0 + 27), ((xa + xb) / 2, y0 + 49), (xb, y0 + 27)], 3, '#e6c06c')
            for sg in (-1, 1):
                B(g, q(sg * 730, 0)[0] - 17, y0 - 8, 34, q(0, Ys)[1] - y0 + 8, '#c9b48a', k=.25)
            B(g, x0 - 20, y0 - 34, x1 - x0 + 40, 32, '#c9b48a', k=.25)
            fill(g, S([(x0 + 160, y0 - 32), (960, y0 - 86), (x1 - 160, y0 - 32)]), ['#d9c49a', '#b59c70'])
            E(g, 960, y0 - 50, 16, 14, '#a5463c')
            T((-X, Ys), (X, Ys), 30, .35)
            for i in range(9):                                                  # hàng đèn chân sân khấu
                B(g, q(-560 + i * 140, 0)[0] - 7, q(0, Ys + 20)[1], 14, 11, '#8f9a94', r=3)

    def lamps(g):
        for i in range(9):
            x = P(-560 + i * 140, 0, .42)[0]
            g.glow(x, P(0, 140, .42)[1], 46, '#ffd48a', .75 + .1 * math.sin(g.t * 6 + i))
        g.glow(960, 640, 420, '#ffc470', .34)
        for s, sg in ((.62, -1), (.62, 1)):
            x, y = P(sg * 620, 470, s)
            quang_den(g, x, y, .55)

    def crowd(g):
        """Người xem ngồi kín, nhìn từ sau lưng."""
        r = g.rng('khán giả')
        for s in (.47, .52, .58, .655, .75):
            n = int(15 + 4 / s)
            for i in range(n):
                X = lerp(-820, 820, (i + r.uniform(.2, .8)) / n)
                if abs(X) < 60:
                    continue
                x, y = P(X, r.uniform(215, 260), s)
                k = s * 1.0
                co = r.choice(('#4a4e52', '#5a5448', '#3e4652', '#6a5c4a', '#57564e'))
                fill(g, S([(x - 62 * k, y + 190 * k), (x - 58 * k, y + 60 * k), (x, y + 34 * k), (x + 58 * k, y + 60 * k), (x + 62 * k, y + 190 * k)]), [shade(co, .14), shade(co, -.3)])
                E(g, x, y, 30 * k, 36 * k, '#b98f6c')
                E(g, x, y - 7 * k, 32 * k, 32 * k, r.choice(('#3a2f28', '#5a4632', '#2a2624', '#7a6040')))

    def benches(g):
        for s in (.50, .58, .68):
            for sg in (-1, 1):
                a, d = P(sg * 130, 78, s), P(sg * 800, 78, s)
                g.line([a, d], 22 * s, '#a5825a')
                g.line([(a[0], a[1] + 14 * s), (d[0], d[1] + 14 * s)], 8 * s, '#5e4430')
                for X in (170, 460, 760):
                    g.line([P(sg * X, 70, s), P(sg * X, 0, s)], 16 * s, '#6d5038')
        for sg in (-1, 1):
            den_treo(g, *(lambda p: (p[0], P(0, H, .62)[1], p[1]))(P(sg * 620, 470, .62)), .6)

    def work(g):
        """Dựng dở: chồng ván, mễ và dụng cụ hai bên."""
        for j in range(5):
            B(g, 1480 + j * 8, 856 - j * 22, 520, 21, shade('#cfa86c', (j % 3) * .08 - .1), k=.3)
        for x in (300, 520):
            for k in (-1, 1):
                timber(g, [(x, 760), (x + k * 40, 886)], 14, c='#7d5a3c')
        B(g, 210, 742, 410, 20, '#dcb87c', k=.3)
        g.line([(480, 740), (620, 700)], 10, '#b0bac0')
        contact(g, 1740, 880, 300, 12)

    def floor(g):
        floor_planks(g, 850, 1390, 960, 610, '#8d6e4c', 118, key='sàn lán')
        if not dem:
            for sg in (-1, 1):
                for a, d in ((560, 860), (980, 1400)):
                    fill(g, L([(960 + sg * a, 860), (960 + sg * d, 860), (960 + sg * d * 1.35 - sg * 200, 1190), (960 + sg * a * 1.35 - sg * 200, 1190)]), [('#fff2cf', .22), ('#fff2cf', .03)], mode='Screen', blur=10)
        if not xong:
            r = g.rng('mùn cưa')
            for _ in range(130):
                E(g, r.uniform(-300, 2200), r.uniform(880, 1060), r.uniform(4, 14), r.uniform(2, 4), '#ecd09a', .8, rot=r.uniform(-30, 30))
        fade_top(g, 850, 872)

    def near(g):
        for x in (-560, 2010):
            timber(g, [(x + 130, -320), (x + 130, 1420)], 150, c=truoc('#4a3828'))

    b.layer(.84, hall)
    b.layer(.85, stage)
    if ghe_ and not khach and xong:
        b.layer(.87, benches)
    if khach:
        b.layer(.88, crowd)
    if not xong:
        b.layer(.94, work)
    b.layer(1., floor)
    if dem:
        b.layer(.86, tu_sang(lamps), live=True)
        b.light(960, 640, 620, '#ffc470', .40, flicker=.04, depth=.85)
    else:
        b.layer(.99, tu_sang(lambda g: bui(g, 300, 1650, 200, 860, 34, '#fff2cf', .6)), live=True)
        b.light(960, 560, 700, '#fff2d4', .20, depth=.85)
    b.layer(1.6, near, blur=12)


# ================================================================ HC-BG-080
@asset('HC-BG-080', 'Bãi biển xám, gò cát và một cọc gỗ, trong ký ức', era='WW1', basis='bờ biển gần Thanh Đảo, tháng 11 năm 1914, dựng như ký ức: chỉ bãi, gò cát, cỏ biển và một cọc gỗ trơ; không vẽ công sự hay giao tranh', look='ww1_ben_cang')
def bai_xam(b, coc=True, suong=1., gio_cat=1.):
    """Rất ít vật: gò cát lớn quét chéo từ trái, cọc gỗ đứng một mình bên phải, mép khung nhòa trắng như nhớ lại. Mark: 'coc' cạnh cọc, 'giua', 'mep_nuoc'.
    coc=False: chỉ còn lỗ cát; suong 0..1.5 độ nhòa mép; gio_cat 0..1.5 cát bay."""
    b.floor = 896
    for k, x in dict(giua=880, mep_nuoc=1080, coc=1290).items():
        b.mark(k, x)

    def sky(g):
        nen_troi(g, ['#8c97a3', '#aab2b8', '#c9cbc8', '#dcd8cc'], [0, .45, .8, 1], -300, 600)
        B(g, -500, 598, 2920, 310, '#c4c6c0')
        for i, (x, y, w, h) in enumerate(((300, 40, 1900, 210), (1500, 160, 2100, 190), (500, 270, 1700, 130), (1500, 400, 1800, 120))):
            may_mem(g, x, y, w, h, '#76828f' if i % 2 == 0 else '#f0ece0', .8, 1.3, 5., (i * 140, i * 77))
        g.glow(1360, 470, 420, '#f6efdc', .55, sy=.5)
        mat_nuoc(g, 566, 905, ['#a9b2b6', '#94a2a8', '#b5bab6'], 'biển xám', a=.3)
        g.line([(-500, 566), (2420, 566)], 3, '#dfe2de', .7)

    def surf(g):
        for i in range(4):
            y = 640 + i * 30 + 9 * math.sin(g.t * .45 + i * 1.7)
            pts = [(x, y + 7 * math.sin(x * .005 + i * 2.1) + 3 * math.sin(x * .017 + i)) for x in range(-500, 2430, 90)]
            g.curve(pts, 5 + i * 1.8, '#f2f2ea', .75)
            g.curve([(x, q + 8 + i) for x, q in pts], 3, '#7f8d94', .28)

    def flat(g):
        """Bãi ướt phẳng và gò cát lớn quét từ trái xuống."""
        fill(g, L([(-500, 760)] + [(x, 752 + 10 * math.sin(x * .004)) for x in range(-500, 2421, 60)] + [(2420, 905), (-500, 905)]), ['#b0ab9c', '#c2baa4'])
        g.curve([(x, 757 + 10 * math.sin(x * .004)) for x in range(-500, 2421, 60)], 5, '#e9e8de', .6)
        don_cat(g, (-700, 1240, 905), [(-700, 250), (-420, 262), (-60, 330), (250, 452), (560, 600), (860, 742), (1240, 872)], [(250, 452), (330, 560), (250, 680), (420, 790), (370, 905)], '#d2c7aa', '#8d897e', 1)
        r = g.rng('cỏ gò')
        for i in range(90):                                                      # cỏ biển trên sống gò, ngả theo gió
            u = r.random() ** 1.6
            x = lerp(-420, 640, u)
            y = np.interp(x, [-420, -60, 250, 560, 860], [262, 330, 452, 600, 742]) + r.uniform(0, 26)
            for k in range(4):
                g.curve([(x + k * 5, y + 5), (x + 10 + k * 6, y - 24 - 6 * k), (x + 40 + k * 8, y - 28 + 3 * k)], 3, shade('#8a8a68', r.uniform(-.3, .2)), .85)

    def stake(g):
        """Cọc gỗ trơ trên gò nhỏ, dây thừng cũ quấn hờ, bóng dài."""
        fill(g, S([(1130, 905), (1210, 868), (1330, 836), (1440, 832), (1560, 860), (1720, 905)]), ['#cfc5aa', '#b5ac94'])
        if coc:
            soft(g, L([(1398, 842), (1432, 842), (1240, 900), (1120, 904)]), '#4a4a50', .4, 6)
            with g.at(1414, 846, rot=3):
                timber(g, [(0, 0), (0, -356)], 40, 34, c='#7d7062')
                fill(g, L([(-17, -356), (17, -356), (10, -372), (-12, -366)]), ['#a5988a', '#8a7d6e'])
                for q in ((-6, -330, -4, -190), (7, -250, 8, -60)):
                    g.line([q[:2], q[2:]], 3, '#463e38', .8)
                for k in range(3):
                    g.curve([(-20, -206 + k * 9), (0, -199 + k * 9), (20, -207 + k * 9)], 7, '#b8aa8c')
                g.curve([(18, -194), (34, -150), (26, -110)], 6, '#b8aa8c')
        else:
            E(g, 1414, 846, 28, 9, '#7a7468')
        for k in range(16):
            r = g.rng(f'chân cọc{k}')
            x = 1330 + r.uniform(0, 180)
            g.curve([(x, 850), (x + 12, 826 - r.uniform(0, 20)), (x + 38, 818)], 3, '#8a8a68', .8)

    def sand(g):
        ground(g, 850, '#c6bca2', pebbles=26, a=.22)
        gon_cat(g, 880, 1300, '#c6bca2', 'gợn bãi', 62, .34)
        for x, y, w in ((300, 1010, 1.), (1700, 940, .7)):                       # rong khô, vỏ sò
            g.curve([(x, y), (x + 70 * w, y - 12), (x + 150 * w, y + 6), (x + 230 * w, y - 6)], 7 * w, '#6d6a58', .7)
            E(g, x + 40 * w, y + 14, 9, 6, '#efe9da')
        fade_top(g, 850, 872)

    def blow(g):
        for i in range(44):                                                     # cát bay là là
            r = g.rng(f'cát{i}')
            u = (g.t * r.uniform(.16, .34) + r.random()) % 1.
            x, y = lerp(-400, 2300, u), r.uniform(720, 960) - 26 * math.sin(u * 7 + i)
            w = r.uniform(70, 230)
            g.line([(x, y), (x + w, y - w * .05)], r.uniform(1.4, 3.4), '#f3ead2', .42 * gio_cat * math.sin(math.pi * u))
        for i in range(3):
            y = 850 + i * 30
            g.glow((g.t * 60 + i * 900) % 2900 - 500, y, 420, '#eee6d2', .20 * gio_cat, sy=.13)

    def memory(g):
        """Mép khung nhòa trắng."""
        for x, y, r in ((-120, 200, 760), (2060, 120, 760), (-80, 1060, 620), (2020, 1080, 640), (960, -260, 620)):
            g.glow(x, y, r, '#eef0ee', .55 * suong)

    b.layer(.05, dan_kho(sky, y1=910), live=True)
    b.layer(.14, tu_sang(surf), live=True)
    b.layer(.46, flat)
    b.layer(.92, stake)
    b.layer(1., sand)
    b.layer(1.02, tu_sang(blow), live=True)
    b.layer(1.10, tu_sang(memory), live=True)


# ================================================================ HC-BG-081
@asset('HC-BG-081', 'Lán ghi âm có loa sừng lớn, rèm nỉ', era='WW1', basis='buổi ghi âm của Ủy ban máy hát Phổ tại Wünsdorf, 1916: máy khắc đĩa sáp nhận tiếng qua loa sừng dài, người nói đứng đúng vạch phấn, phòng lán treo nỉ cho bớt vang, đồng hồ bấm; dụng cụ vẽ khái quát', look='ww1_van_phong')
def lan_ghi_am(b, tuyet='tan', dia=True, den=True):
    """Phòng lán treo nỉ kín, miệng loa sừng to như miệng cá thò ngang vào từ bên phải, cửa sổ nhỏ bên trái có tuyết. Mark: 'vach' vạch phấn trước loa, 'giua', 'cua_so', 'may' cạnh máy ghi.
    tuyet: 'day' tuyết đọng kín bệ | 'tan' đang nhỏ giọt | 'khong'; dia: đĩa sáp quay; den: đèn bàn máy sáng."""
    b.floor = 896
    for k, x in dict(cua_so=520, giua=860, vach=1090, may=1560).items():
        b.mark(k, x)

    def outside(g):
        nen_troi(g, ['#c9d6e0', '#e6ebec', '#f3efe4'], None, -300, 700)
        thong(g, 250, 640, 260, '#6d8480', 'ngoài cửa', tuyet='#f3f7fa')
        B(g, -300, 560, 1100, 200, '#eef2f4')
        B(g, 330, 500, 240, 80, '#8a7f74', k=.2)
        Q(g, [(318, 504), (582, 504), (556, 470), (340, 470)], '#f0f4f6')

    def wall(g):
        c = '#8a7256'
        w = cut(R(-500, -300, 2920, 1190), R(236, 300, 250, 262))
        fill(g, w, [shade(c, -.2), c, shade(c, -.14)], (0, -300), (0, 880))
        planks_v(g, -500, 720, -300, 880, 58, c, 'vách lán ghi', path=w)
        B(g, 218, 282, 286, 18, '#c9b896', k=.2)
        B(g, 218, 562, 300, 20, '#c9b896', k=.3)
        for x in (218, 486):
            B(g, x, 282, 18, 296, '#c9b896', k=.2)
        B(g, 356, 300, 10, 262, '#c9b896')
        B(g, 236, 424, 250, 9, '#c9b896')
        if tuyet != 'khong':
            snow_line(g, [(222, 566), (506, 566)], 26 if tuyet == 'day' else 13)
            fill(g, S([(236, 562), (236, 520 if tuyet == 'day' else 546), (300, 548), (356, 556), (356, 562)]), ['#f6f9fb', '#d6e0ea'])
        timber(g, [(-500, -40), (2420, -40)], 60, c='#5e4a36')
        rem(g, 640, 2420, 6, 872, '#64705e', 25, 'nỉ xanh', 9)                    # rèm nỉ treo kín
        rem(g, 536, 700, 6, 866, '#5a6656', 4, 'nỉ xanh mép', 9)
        rem(g, -500, 170, 6, 868, '#5a6656', 10, 'nỉ trái', 9)
        g.line([(-500, 8), (2420, 8)], 11, '#3a342c')
        for x in range(-480, 2420, 74):
            g.c.drawPath(O(x, 14, 9, 12), g.stroke_paint('#b59a5c', 3.6, .9))
        B(g, 206, 636, 320, 120, '#6d5a44', k=.25)                               # lò sưởi thấp dưới cửa sổ
        for i in range(8):
            B(g, 218 + i * 38, 646, 24, 100, '#8a7860', k=.4)
        contact(g, 366, 760, 180, 10)
        falloff(g, 700, 520, 1300, '#120c0a', .5, .30)

    def machine(g):
        """Bàn máy ghi: hộp gỗ, đĩa sáp, tay kim; loa sừng gác trên giá sắt."""
        ban(g, 1500, 884, 460, 210, '#6d4c34', 22, 18, 2, 22)
        B(g, 1560, 560, 340, 112, '#8a5e3c', r=6, k=.35)
        for x in (1574, 1880):
            E(g, x, 648, 6, 6, '#d9b45c')
        B(g, 1570, 548, 320, 16, '#a5764c', k=.2)
        fill(g, O(1730, 536, 128, 22), ['#e0c48a', '#a5803e'])
        E(g, 1730, 532, 120, 17, '#d2ae66')
        for k in (.8, .6, .4):
            g.c.drawPath(O(1730, 532, 120 * k, 17 * k), g.stroke_paint('#8f6c34', 1.6, .7))
        E(g, 1730, 531, 14, 4, '#7a5a2c')
        g.line([(1905, 600), (1950, 640), (1950, 670)], 9, '#5a5f60')            # tay quay
        # loa sừng: ống nhiều múi loe dần về miệng bên trái
        cx, cy, R0 = 1290, 508, 196
        axis = [(cx, cy), (1370, 500), (1450, 488), (1540, 474), (1630, 462), (1700, 470), (1736, 510)]
        rad = [R0, 122, 82, 56, 38, 25, 13]
        up = [(p[0], p[1] - r) for p, r in zip(axis, rad)]
        dn = [(p[0], p[1] + r) for p, r in zip(axis, rad)]
        up[0], dn[0] = (cx + 8, cy - R0), (cx + 8, cy + R0)
        body = L(smooth_top(up) + smooth_top(dn)[::-1])
        soft(g, L([(x + 10, y + 30) for x, y in smooth_top(up) + smooth_top(dn)[::-1]]), '#100a08', .4, 22)
        fill(g, body, ['#f3dc9a', '#c99a48', '#7a5626', '#a57f3c'], (0, cy - R0), (0, cy + R0), [0, .35, .78, 1])
        with g.clip(body):
            for k in range(-4, 5):
                pts = [(p[0], p[1] + r * math.sin(k / 4.6 * 1.57)) for p, r in zip(axis, rad)]
                g.curve(pts, 2.6, '#6d4a1e', .65)
                g.curve([(x, y + 3) for x, y in pts], 1.6, '#f6e2a8', .5)
        for r_, col in ((1., '#e6c67c'), (.93, '#9a7434')):                       # vành miệng loa
            fill(g, O(cx, cy, 70 * r_, R0 * r_), [shade(col, .3), shade(col, -.25)])
        fill(g, O(cx + 5, cy, 60, R0 * .87), ['#7a5628', '#2a1a10', '#4a3218'], (cx - 50, 0), (cx + 66, 0))
        for k in range(10):                                                       # múi trong lòng loa hút vào tối
            a = 2 * math.pi * k / 10
            g.line([(cx + 5 + 58 * math.cos(a), cy + R0 * .85 * math.sin(a)), (cx + 26 + 12 * math.cos(a), cy + 32 * math.sin(a))], 3, '#b58c48', .5)
        E(g, cx + 26, cy, 14, 36, '#0e0808')
        g.curve([(cx - 52, cy - 120), (cx - 66, cy), (cx - 50, cy + 124)], 7, '#fff0c0', .8)
        for x0, y0 in ((1424, 584), (1600, 502)):                                 # giá sắt chữ U
            g.line([(x0, y0), (x0, 880)], 13, '#3a3e40')
            g.line([(x0, 700), (x0 - 46, 884)], 9, '#3a3e40')
            g.line([(x0, 700), (x0 + 46, 884)], 9, '#3a3e40')
            g.curve([(x0 - 30, y0 - 18), (x0, y0 + 6), (x0 + 30, y0 - 22)], 11, '#3a3e40')
        if den:
            g.line([(1910, 548), (1930, 470), (1890, 420)], 9, '#6d6a5a')
            fill(g, L([(1850, 446), (1868, 400), (1912, 396), (1934, 438)]), ['#4f7a64', '#355446'])

    def small(g):
        """Ghế để giấy, đồng hồ bấm; bục đứng thấp trước loa."""
        B(g, 640, 700, 160, 16, '#8a6644', k=.3)
        for x in (656, 784):
            timber(g, [(x, 714), (x, 884)], 14, c='#6d4e36')
        B(g, 660, 690, 92, 9, '#efe6d0')
        E(g, 776, 688, 13, 12, '#d9dcd8')
        E(g, 776, 688, 9, 8, '#f6f4ea')
        contact(g, 720, 886, 100, 8)

    def floor(g):
        floor_planks(g, 850, 1390, 760, 470, '#7d6248', 110, key='sàn lán ghi')
        for x in (1060, 1112):                                                   # vạch phấn chỗ đứng: hai dấu bàn chân, một vạch chắn
            g.c.drawPath(O(x, 922, 20, 8, rot=-8), g.stroke_paint('#f4f0e4', 4, .8))
        g.line([(1188, 896), (1230, 946)], 7, '#f4f0e4', .9)
        fill(g, L([(300, 852), (560, 852), (820, 1110), (420, 1110)]), [('#f2f6ff', .34), ('#f2f6ff', .04)], mode='Screen', blur=10)
        if den:
            pool(g, 1720, 910, 460, 60, '#ffcf8a', .34)
        fade_top(g, 848, 868)

    def alive(g):
        if den:
            g.glow(1880, 470, 190, '#ffd79a', .85)
            g.glow(1800, 520, 420, '#ffcf8a', .22)
        if tuyet == 'tan':
            for i in range(4):
                r = g.rng(f'tan{i}')
                u = (g.t * .7 + r.random()) % 1.
                E(g, 250 + i * 66, 300 + 250 * u * u, 2.6, 5, '#f3fafd', .9 * (1 - u * .4))
        shaft(g, [(240, 306), (484, 306), (900, 880), (430, 880)], '#eef4ff', .16, 18)
        bui(g, 260, 860, 330, 840, 22, '#f4f8ff', .6)

    def spin(g):
        a = g.t * 7.8
        g.line([(1730 + 26 * math.cos(a), 532 + 4 * math.sin(a)), (1730 + 116 * math.cos(a), 532 + 16.5 * math.sin(a))], 3.4, '#fff2c0', .8)
        g.line([(1640, 480), (1690, 522)], 7, '#5a5f60')

    def near(g):
        rem(g, 1960, 2420, -300, 1420, truoc('#4c5646'), 5, 'nỉ gần', 0)

    b.layer(.10, dan_kho(outside), live=True)
    b.layer(.80, wall)
    b.layer(.92, small)
    b.layer(.93, machine)
    if dia:
        b.layer(.93, spin, live=True)
    b.layer(1., floor)
    b.layer(.95, tu_sang(alive), live=True)
    b.layer(1.6, near, blur=12)
    if den:
        b.light(1870, 470, 420, '#ffcf8a', .34, flicker=.03, depth=.93)
    b.light(360, 430, 460, '#eaf2ff', .24, depth=.80)


# ================================================================ HC-BG-082
@asset('HC-BG-082', 'Trại lán gỗ mùa đông, hàng rào, tháp canh mờ', era='WW1', basis='trại Trăng Khuyết ở Wünsdorf, nam Berlin, mùa đông 1916: dãy lán ván một tầng mái giấy dầu trên bãi cát thông, hàng rào dây; nhà nguyện gỗ có chóp dựng tháng 7 năm 1915 chỉ hiện là bóng mờ', look='ww1_ben_cang')
def trai_dong(b, dai_tuyet=True, roi=True, gio='ngay', dau_chan=False):
    """Đứng ở đầu lối giữa hai lán, dải tuyết nguyên giữa sân chạy hút về hàng rào và tháp canh chìm trong sương. Mark: 'lan_trai', 'dai_tuyet' mép dải tuyết, 'lan_phai'.
    dai_tuyet=False: tuyết đã xới bẩn; dau_chan: một hàng dấu chân trên dải tuyết; roi: tuyết rơi; gio: 'ngay' | 'dem' cửa sổ lán sáng đèn."""
    b.floor = 896
    for k, x in dict(lan_trai=580, dai_tuyet=960, lan_phai=1360).items():
        b.mark(k, x)
    P = Persp(1010, 560, 896)
    dem = gio == 'dem'
    SUONG = '#c6ced6' if not dem else '#33456e'

    def sky(g):
        nen_troi(g, ['#97a5b4', '#b9c4cc', '#dadfe0', '#ebe6da'] if not dem else TROI['dem'], [0, .4, .8, 1], -300, 640)
        B(g, -500, 638, 2920, 268, '#e4e6e4' if not dem else '#42588a')
        for i in range(4):
            may_mem(g, 200 + i * 520, 40 + i * 90, 1700, 170, '#8795a4' if i % 2 else '#f4f2ea', .6 if not dem else .2, 1.2, 5., (i * 90, i * 50))
        if not dem:
            g.glow(1240, 470, 380, '#fff4dc', .7)
            fill(g, O(1240, 462, 26, 26), ['#fffdf4', '#fff4dc'])
        else:
            stars(g, -500, 2420, -290, 300, 70)

    def far(g):
        """Rừng thông mờ, chóp nhà nguyện gỗ, tháp canh trên bốn chân, rào dây."""
        T = lambda c, k: mix(c, SUONG, k)
        r = g.rng('thông xa')
        for i in range(60):
            x = -480 + i * 50 + r.uniform(-16, 16)
            h = r.uniform(80, 150)
            g.line([(x, 640), (x, 640 - h)], 7, T('#5a5a58', .55))
            E(g, x, 640 - h, r.uniform(26, 44), r.uniform(24, 40), T('#5f7470', .58))
        c = T('#8a7a6c', .50)                                                    # nhà nguyện: thân bát giác, mái vòm nhỏ, tháp thanh
        B(g, 760, 520, 120, 120, c)
        fill(g, S([(772, 522), (780, 486), (820, 462), (860, 486), (868, 522)]), [T('#7d8a8a', .45), c])
        B(g, 728, 430, 22, 210, c)
        Q(g, [(724, 432), (739, 396), (754, 432)], T('#6d7a7a', .45))
        c = T('#5a5048', .34)
        for k in (-1, 1):                                                        # tháp canh
            g.line([(1236 + k * 26, 470), (1236 + k * 44, 660)], 9, c)
        g.line([(1200, 640), (1262, 520)], 5, c)
        g.line([(1272, 640), (1210, 520)], 5, c)
        B(g, 1196, 424, 80, 50, c, k=.15)
        B(g, 1206, 430, 60, 20, T('#2e2c2c', .3))
        Q(g, [(1184, 426), (1236, 392), (1288, 426)], T('#4a4440', .3))
        fill(g, R(1186, 418, 100, 8, 3), ['#f2f5f6', '#dfe6ea'] if not dem else ['#6f88bc', '#5a74aa'])
        for x in range(-480, 2420, 62):                                          # rào dây
            g.line([(x, 676), (x, 606)], 6, T('#5a5048', .25))
        for y in (614, 630, 646, 662):
            g.line([(-500, y), (2420, y)], 2, T('#4a4a4c', .25), .8)

    def huts(g):
        """Hai dãy lán ván theo phối cảnh: vách, cửa sổ, mái phủ tuyết, ống khói."""
        W0 = 560
        for sg in (-1, 1):
            zs = ((.30, .43), (.50, .80), (.95, 1.75))
            for i, (s0, s1) in enumerate(zs):
                k = clamp(.62 - s1 * .55) * 1.
                T = lambda c: mix(c, SUONG, k)
                w = T(('#8f7558', '#84694e', '#7a6048')[i])
                hv, hr = 250, 372
                q = o_vach(P, sg * W0, s0, s1, 0, hv)
                fill(g, L(q), [shade(w, .10), shade(w, -.16)])
                for Y in range(28, hv, 28):
                    g.line([P(sg * W0, Y, s0), P(sg * W0, Y, s1)], 2.6 * s1, shade(w, -.35), .55)
                for s in P.depth(s0, s1, 5):
                    g.line([P(sg * W0, 0, s), P(sg * W0, hv, s)], 7 * s, shade(w, -.25), .7)
                zz = P.depth(s0, s1, 9)
                for j in (1, 4, 7):
                    if j == 4:
                        fill(g, L(o_vach(P, sg * W0, zz[j], zz[j + 1], 0, 190)), [T('#4f3d30'), T('#3a2c24')])
                    else:
                        cua_vach(g, P, sg * W0, zz[j], zz[j + 1], 92, 196, T('#d9cfb8'), ['#ffd88a', '#f0a850'] if dem and (i + j) % 3 else [T('#55636e'), T('#8496a2')], (2, 2), 8)
                # hồi nhà gần quay về máy: chỉ thấy ở đầu xa của lán gần
                e0, e1, r1, r0 = P(sg * (W0 - 34), hv - 8, s0), P(sg * (W0 - 34), hv - 8, s1), P(sg * (W0 + 300), hr, s1), P(sg * (W0 + 300), hr, s0)
                fill(g, L([e0, e1, r1, r0]), ['#f4f7fa', '#c9d6e4'] if not dem else ['#8ea6d8', '#5a74b0'], r1, e1)
                g.line([e0, e1], 13 * s1, '#ffffff' if not dem else '#a8bce8')
                g.line([(e0[0], e0[1] + 9 * s0), (e1[0], e1[1] + 9 * s1)], 6 * s1, shade(w, -.5), .7)
                r = g.rng(f'băng nhũ{sg}{i}')
                for _ in range(16):
                    s = 1 / r.uniform(1 / s1, 1 / s0)
                    p = P(sg * (W0 - 34), hv - 14, s)
                    g.line([p, (p[0], p[1] + r.uniform(14, 40) * s)], 5 * s, '#eaf2f8', .85)
                s = zz[6]
                p = P(sg * (W0 + 130), 300, s)
                B(g, p[0] - 13 * s, p[1] - 90 * s, 26 * s, 96 * s, T('#4a4a4c'), k=.3)
                soft(g, L([P(sg * W0, 0, s0), P(sg * W0, 0, s1), P(sg * (W0 - 90), 0, s1), P(sg * (W0 - 70), 0, s0)]), '#5a6c8a', .28, 8)
        if dem:
            nhuom(g, '#16224c', .42)
            for sg, s in ((-1, .62), (1, .62), (-1, 1.2), (1, 1.2)):
                warm(g, *P(sg * 560, 150, s), 170 * s, '#ffb45e', .5)

    def yard(g):
        """Sân tuyết: hai lối xới bẩn hai bên, dải trắng nguyên ở giữa."""
        fill(g, L([P(-620, 0, .24), P(620, 0, .24), P(620, 0, 1.05), P(-620, 0, 1.05)]), ['#dfe4e6', '#cdd4d8'])
        for sg in (-1, 1):
            fill(g, L([P(sg * 170, 0, .24), P(sg * 520, 0, .24), P(sg * 520, 0, 1.05), P(sg * 170, 0, 1.05)]), ['#c2c0b8', '#a8a294'])
        if dai_tuyet:
            fill(g, L([P(-150, 0, .24), P(150, 0, .24), P(150, 0, 1.05), P(-150, 0, 1.05)]), ['#f2f6f9', '#fafcfd'])
        if dem:
            nhuom(g, '#1c2c60', .42)

    def ground_(g):
        fill(g, R(-500, 846, 2920, 560), ['#b8b4a8', '#9c968a'])
        tex(g, R(-500, 846, 2920, 560), 'dat', 1.4, .35)
        r = g.rng('lối bẩn')
        for _ in range(170):                                                     # tuyết xới lẫn cát ở hai lối
            x, y = r.uniform(-480, 2400), r.uniform(860, 1300)
            k = lerp(.6, 2., (y - 860) / 440)
            E(g, x, y, r.uniform(14, 44) * k, r.uniform(4, 9) * k, r.choice(('#eef2f5', '#dde3e8', '#8a8478')), r.uniform(.4, .85))
        if dai_tuyet:                                                            # dải tuyết không ai được giẫm
            a = [P(-150 + 5 * math.sin(i * 1.9), 0, s) for i, s in enumerate(P.depth(.86, 2.4, 12))]
            d = [P(150 + 5 * math.sin(i * 1.3 + 2), 0, s) for i, s in enumerate(P.depth(.86, 2.4, 12))]
            soft(g, L([(x, y + 7) for x, y in a + d[::-1]]), '#5a6a86', .45, 8)
            p = L(a + d[::-1])
            fill(g, p, ['#ffffff', '#eef4fa'])
            with g.clip(p):
                for i in range(30):
                    E(g, r.uniform(500, 1500), r.uniform(860, 1300), r.uniform(20, 70), 4, '#c9d8ea', .5)
            for q in (a, d):
                g.line(q, 5, '#b8c6d8', .8)
            if dau_chan:
                for i, s in enumerate(P.depth(.9, 1.5, 9)):
                    x, y = P(-26 if i % 2 else 26, 0, s)
                    E(g, x, y, 14 * s, 7 * s, '#a5b6cc', .95)
        if dem:
            nhuom(g, '#1c2c60', .44)
        fade_top(g, 846, 866)

    def haze(g):
        for i in range(4):
            g.glow((g.t * 9 + i * 760) % 3000 - 500, 640, 520, '#eef1f0' if not dem else '#7088c0', .34, sy=.22)

    def snow(g):
        tuyet_roi(g, 90, gio=46, a=.9)

    def near(g):
        timber(g, [(2090, -320), (2090, 1420)], 130, c=truoc('#54463a'))

    b.layer(.05, dan_kho(sky, y1=910), live=True)
    b.layer(.20, dan_kho(far, y1=910), live=True)
    b.layer(.62, yard)
    b.layer(.64, huts)
    b.layer(.45, tu_sang(haze), live=True)
    b.layer(1., ground_)
    if roi:
        b.layer(.97, tu_sang(snow), live=True)
    b.layer(1.6, near, blur=10)
    if not dem:
        b.light(1240, 470, 640, '#fff4dc', .24, depth=.06)


# ================================================================ HC-BG-083
@asset('HC-BG-083', 'Kho lưu trữ hiện đại, tủ kéo và đèn bàn', era='WW1', basis='kho lưu trữ âm thanh ở Berlin khoảng năm 2014: phòng lạnh không cửa sổ lớn, tủ ngăn kéo thẻ bằng thép và gỗ, hộp giấy không axit, bàn đọc có đèn bàn và màn hình hiện dạng sóng; không biển hiệu, không chữ', look='ww3_phong_day')
def kho_luu_tru(b, dem=True, song_am=True, ngan_mo=True):
    """Bức tường ngăn kéo đều tăm tắp phủ kín khung, một ngăn kéo mở, bàn đọc có đèn vàng giữa phòng lạnh. Mark: 'ngan_keo' trước ngăn mở, 'giua', 'ban' cạnh bàn, 'loi' lối vào giữa các kệ.
    dem=False: đèn trần bật sáng, tông trắng; song_am: màn hình chạy dạng sóng; ngan_mo: kéo mở một ngăn."""
    b.floor = 896
    for k, x in dict(loi=560, ngan_keo=820, giua=1060, ban=1400).items():
        b.mark(k, x)
    P = Persp(260, 520, 896)

    def aisle(g):
        """Lối giữa các kệ hộp giấy chạy sâu về bên trái."""
        fill(g, R(-500, -300, 1300, 1190), ['#46525a', '#5f6c74', '#3a444a'])
        phong(g, P, -420, 420, 560, .16, '#8a979c', '#8f9698', '#56626a')
        for sg in (-1, 1):
            for s0, s1 in ((.17, .30), (.32, .58), (.62, 1.2)):
                fill(g, L(o_vach(P, sg * 300, s0, s1, 0, 520)), ['#4a565c', '#3a4448'])
                for j in range(6):
                    Y = 20 + j * 84
                    zz = P.depth(s0, s1, 7)
                    for i in range(7):
                        c = ('#c9bfa8', '#b8ae98', '#a5b0b0', '#cfc6b2')[(i * 3 + j) % 4]
                        fill(g, L(o_vach(P, sg * 300, zz[i] * 1.012, zz[i + 1] * .988, Y, Y + 62)), [shade(c, .05), shade(c, -.2)])
                        p = P(sg * 300, Y + 30, (zz[i] + zz[i + 1]) / 2)
                        E(g, *p, 3.4 * s1, 5 * s1, '#5a5a56')
                    g.line([P(sg * 300, Y - 6, s0), P(sg * 300, Y - 6, s1)], 8 * s1, '#6d7a80')
        for s in P.depth(.18, 1.1, 5):
            a, d = P(-70, 556, s), P(70, 556, s)
            fill(g, L([a, d, P(70, 556, s * .86), P(-70, 556, s * .86)]), ['#f4fbff', '#dcf0fa'] if not dem else ['#8fb0bc', '#6d8c98'])
        if dem:
            nhuom(g, '#0c1c34', .40)

    def drawers(g):
        """Tường tủ ngăn kéo thẻ: gỗ sồi và thép, nhãn trơn, tay nắm đồng."""
        x0, y0, w, h, nx, ny = 700, -60, 130, 78, 14, 12
        fill(g, R(x0 - 26, -300, 1800, 1184), ['#5a4838', '#4a3a2e'])
        r = g.rng('ngăn kéo')
        for j in range(ny):
            for i in range(nx):
                x, y = x0 + i * w, y0 + j * h
                c = shade('#a5825c', r.uniform(-.10, .10))
                fill(g, R(x + 4, y + 4, w - 8, h - 8, 3), [shade(c, .14), shade(c, -.16)])
                g.line([(x + 7, y + 7), (x + w - 8, y + 7)], 2, shade(c, .4), .6)
                B(g, x + w / 2 - 34, y + 15, 68, 22, '#efe8d6', r=2, k=.08)       # nhãn: chỉ vạch
                for q in range(2):
                    g.line([(x + w / 2 - 26, y + 22 + q * 8), (x + w / 2 - 26 + r.uniform(20, 50), y + 22 + q * 8)], 2, '#6d665a', .7)
                g.curve([(x + w / 2 - 15, y + 50), (x + w / 2, y + 60), (x + w / 2 + 15, y + 50)], 5, '#d0ae66')
        for i in range(0, nx + 1, 4):
            B(g, x0 + i * w - 7, -300, 14, 1184, '#6d543e', k=.3)
        B(g, x0 - 34, 868, 1860, 20, '#3a2e26')
        if ngan_mo:
            x, y = x0 + 0 * w, y0 + 7 * h
            soft(g, R(x - 6, y + h, w + 14, 70), '#120c0a', .55, 16)
            fill(g, L([(x + 6, y + 6), (x + w - 6, y + 6), (x + w + 6, y + 30), (x - 6, y + 30)]), ['#2c221c', '#4a3a2c'])
            for k in range(13):                                                  # thẻ nhãn dựng trong ngăn
                B(g, x + 2 + k * 9.4, y - 5 + (k % 3) * 3, 7, 34, shade('#f0e8d2', -.06 * (k % 3)))
            fill(g, R(x - 10, y + 28, w + 20, h - 4, 4), ['#c9a274', '#96704a'])
            B(g, x + w / 2 - 38, y + 40, 76, 24, '#f4eedc', r=2)
            g.curve([(x + w / 2 - 18, y + 78), (x + w / 2, y + 90), (x + w / 2 + 18, y + 78)], 6, '#e6c47c')
        falloff(g, 1450, 600, 1150, '#0a0c16', .62 if dem else .20, .22)

    def desk(g):
        """Bàn đọc: màn hình dạng sóng, thẻ nhãn, đèn bàn, tai nghe."""
        ban(g, 1330, 888, 640, 190, '#8a9296', 26, 14, 0, 18)
        B(g, 1500, 470, 300, 190, '#23292d', r=8, k=.2)                           # màn hình
        fill(g, R(1511, 481, 278, 168, 3), ['#0e2a36', '#123a48'])
        B(g, 1636, 658, 28, 24, '#2c3236')
        B(g, 1590, 676, 120, 9, '#2c3236', r=3)
        r = g.rng('thẻ bàn')
        for i in range(7):
            with g.at(1366 + i * 21, 684, rot=r.uniform(-14, 14)):
                B(g, -24, -8, 48, 9, '#f2ead6', k=.05)
        g.curve([(1850, 684), (1860, 640), (1890, 640), (1902, 684)], 9, '#2c3236')
        for x in (1850, 1902):
            E(g, x, 676, 12, 15, '#3a4246')
        g.line([(1452, 676), (1436, 560), (1480, 486)], 9, '#3a4a44')             # đèn bàn khớp
        E(g, 1452, 678, 34, 9, '#3a4a44')
        E(g, 1436, 560, 8, 8, '#5a6a62')
        fill(g, S([(1462, 474), (1486, 456), (1520, 476), (1512, 512), (1452, 520), (1440, 504)]), ['#5f8a74', '#35564a'])
        ghe(g, 1290, 888, 210, '#4a5458', 1)

    def wave(g):
        if song_am:
            with g.clip(R(1511, 481, 278, 168)):
                for i in range(68):
                    x = 1514 + i * 4.1
                    q = i * .33 + g.t * 2.2
                    h = 8 + 58 * abs(math.sin(q) * math.sin(q * .37 + 1) * math.sin(q * 1.9))
                    g.line([(x, 565 - h), (x, 565 + h)], 2.4, '#7fe0d8', .95)
                g.line([(1511 + (g.t * 40) % 278, 484), (1511 + (g.t * 40) % 278, 646)], 2, '#f4fbff', .7)
            g.glow(1650, 565, 230, '#5fd0d0', .30)
        g.glow(1478, 530, 190, '#ffd592', .85, core=.12)
        g.glow(1478, 610, 460, '#ffc676', .24)

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#6d7678', '#8f9696'])
        tex(g, R(-500, 850, 2920, 560), 'min', 1., .3)
        F = Persp(700, 520, 896)
        for X in range(-2800, 3000, 300):
            g.line([F(X, 0, .9), F(X, 0, 2.4)], 3, '#4a5254', .5)
        for s in F.depth(.92, 2.4, 6):
            g.line([(-500, F(0, 0, s)[1]), (2420, F(0, 0, s)[1])], 3, '#4a5254', .5)
        if dem:
            falloff(g, 1440, 920, 1300, '#0a1020', .55, .18, .5)
        pool(g, 1440, 930, 520, 66, '#ffcf8a', .45)
        for x in (740, 1000, 1260):
            fill(g, L([(x, 852), (x + 120, 852), (x + 110, 990), (x + 10, 990)]), [('#c9a87c', .16), ('#c9a87c', 0.)])
        fade_top(g, 850, 864)

    def near(g):
        fill(g, R(-520, -320, 240, 1760), [truoc('#46525a'), truoc('#2e383e')])
        for j in range(9):
            B(g, -400, -200 + j * 170, 104, 120, truoc(('#a89c84', '#8f9a9a')[j % 2]))

    b.layer(.80, aisle)
    b.layer(.86, drawers)
    b.layer(.94, desk)
    b.layer(1., floor)
    b.layer(.94, tu_sang(wave), live=True)
    b.layer(1.6, near, blur=12)
    b.light(1478, 540, 560, '#ffc97e', .42, flicker=.0, depth=.94)
    if not dem:
        b.light(900, -100, 1200, '#eef8ff', .40, depth=.86)


# ================================================================ HC-BG-084
@asset('HC-BG-084', 'Bến ghe Nam Bộ, dừa nước, lúa xanh', era='WW2', basis='bến ghe bên rạch ở Sa Đéc, tháng 5 năm 1945: rạch phù sa nâu, dừa nước mọc hai mép, cầu ván trên cọc tràm, ghe tam bản và ghe mui lá, chành lúa mái ngói thấp, ruộng xanh phẳng tới chân trời', look='cq_ngay_gio')
def ben_ghe(b, gio='sang', bao_gao=True, ghe_mui=True, mua=False):
    """Từ cầu ván nhìn ngang con rạch rộng: dừa nước ôm hai bên, ghe mui lá đậu giữa, lúa xanh và hàng dừa sau lưng. Mark: 'cau' đầu cầu ván, 'giua', 'bao_gao', 'ghe' mép nước cạnh ghe.
    gio: 'sang' | 'chieu' | 'dem'; bao_gao: chồng bao gạo; ghe_mui: ghe lớn đậu; mua: mưa rào."""
    b.floor = 892
    for k, x in dict(bao_gao=560, cau=820, giua=1040, ghe=1380).items():
        b.mark(k, x)
    dem, chieu = gio == 'dem', gio == 'chieu'
    NUOC = ['#c9a878', '#a8804e', '#7d5a38'] if gio == 'sang' else ['#e0a070', '#a56e58', '#5e4450'] if chieu else ['#2c4070', '#1e2c54', '#141f40']

    def sky(g):
        troi(g, 'mua' if mua else {'sang': 'ngay', 'chieu': 'chieu', 'dem': 'dem'}[gio], 560, 110, 0)
        if not mua and not dem:
            for i, (x, y, w, h) in enumerate(((330, 330, 330, 150), (1560, 250, 460, 210), (980, 430, 240, 90))):
                may_dun(g, x, y, w, h, '#fffaf0', '#b9c4cc' if not chieu else '#c98f8a', f'đùn{i}', .95)
        if dem:
            trang(g, 1240, 170, 36)
        fill(g, R(-500, 556, 2920, 60), ['#9fc46a', '#6f9c44'])                   # ruộng lúa phẳng tới chân trời
        for i in range(5):
            g.line([(-500, 562 + i * i * 2.4), (2420, 562 + i * i * 2.4)], 1.6 + i * .5, '#d6e6a0' if i % 2 else '#4f7a34', .6)
        r = g.rng('dừa xa')
        for i, x in enumerate((-420, -370, -290, 90, 150, 196, 560, 604, 690, 980, 1010, 1088, 1130, 1420, 1530, 1566, 1900, 1960, 2010, 2300)):
            co_cay(g, x + r.uniform(-8, 8), 566, r.uniform(64, 128), '#5a8a4a', f'dx{i}', 7)
        for x, w in ((300, 110), (1700, 130)):
            mai_tranh(g, x, x + w, 556, 516, 20, '#a58c5c', f'nhà{x}')
            B(g, x + 14, 556, w - 28, 22, '#7a5e40')
        if dem:
            nhuom(g, '#101c44', .45)

    def water(g):
        mat_nuoc(g, 612, 905, NUOC, 'rạch', n=90, a=.42)
        soft(g, R(-500, 606, 2920, 20), '#4a3a24', .4, 8)
        for i in range(8):                                                       # bóng mây trên rạch
            g.glow(300 + i * 220, 720 + (i % 3) * 40, 200, '#fff2d6' if not dem else '#7f9cd8', .16, sy=.12)

    def shimmer(g):
        lap_lanh(g, 420, 1500, 630, 840, '#fff6dc' if not dem else '#c9dcff', .65, 44)

    def nipa(g):
        """Dừa nước: tàu lá lớn mọc thẳng từ bùn, chụm hai mép rạch."""
        r = g.rng('dừa nước')
        for x0, x1, y in ((-460, 470, 700), (1560, 2400, 706)):
            fill(g, S([(x0 - 60, y + 210), (x0 - 40, y + 8), ((x0 + x1) / 2, y - 6), (x1 - 30, y + 14), (x1 + 60, y + 60), (x1 - 40, y + 210)]), ['#6d5a3c', '#4f3f2a'])
            for i in range(15):
                x = lerp(x0, x1, (i + r.uniform(.1, .9)) / 15)
                dua_nuoc(g, x, y + r.uniform(-4, 40), r.uniform(230, 420), r.uniform(-190, 190), shade('#5f8f42', r.uniform(-.22, .16)), f'{x0}{i}')
        if dem or chieu:
            nhuom(g, '#0e1c50' if dem else '#5a2c3c', .68 if dem else .22)

    def boats(g):
        if ghe_mui:
            x, y = 1230, 800                                                     # ghe mui lá
            soft(g, O(x, y + 14, 380, 16), '#3a2818', .5, 8)
            thuyen_go(g, x, y + 6, 760, 74, '#7a4e30', 'ghe mui', 1, 0., trong=False)
            m = [(x - 170, y - 56), (x - 150, y - 150), (x - 40, y - 176), (x + 120, y - 170), (x + 190, y - 140), (x + 200, y - 58)]
            fill(g, S(m), ['#c9ac70', '#7d6238'])
            with g.clip(S(m)):
                for i in range(15):
                    g.curve([(x - 170 + i * 27, y - 50), (x - 160 + i * 27, y - 130), (x - 130 + i * 24, y - 180)], 4, '#6d5230', .55)
                for i in range(5):
                    g.line([(x - 190, y - 70 - i * 24), (x + 210, y - 70 - i * 24)], 3, '#e6d09a', .5)
            fill(g, S([(x + 176, y - 58), (x + 180, y - 132), (x + 196, y - 128), (x + 202, y - 58)]), ['#241a14', '#3a2a1c'])
            g.line([(x - 330, y - 170), (x - 360, y + 20)], 8, '#8a6440')        # sào cắm
            for k, c in enumerate(('#e2d6bc', '#d3c4a4', '#eadfc6')):
                bao(g, x - 250 + k * 30, y - 58 - (k == 1) * 18, 46, 34, c)
            E(g, x + 300, y - 92, 9, 10, '#d0a84a')
        thuyen_go(g, 700, 762, 330, 34, '#6d5038', 'tam bản', -1, 0.)             # tam bản nhỏ xa hơn
        bong_nguoi(g, 620, 740, 92, '#54606a', viec=None)
        fill(g, L([(596, 660), (620, 644), (644, 660)]), ['#e6d2a0', '#b59a62'])  # nón lá
        g.line([(640, 670), (586, 790)], 5, '#8a6440')
        if dem or chieu:
            nhuom(g, '#0e1c50' if dem else '#5a2c3c', .62 if dem else .16)

    def pier(g):
        """Cầu ván rộng trên cọc tràm chính là mặt diễn."""
        fill(g, R(-500, 1000, 2920, 400), [NUOC[2], shade(NUOC[2], -.3)])
        for x in range(-420, 2400, 210):                                         # cọc
            g.line([(x, 960), (x, 1300)], 30, '#5a4430')
            g.line([(x - 7, 960), (x - 7, 1300)], 7, '#8a6c4c', .7)
        floor_planks(g, 858, 1004, 960, 560, '#b08c60', 130, key='cầu ván', across=False)
        B(g, -500, 1002, 2920, 28, '#7d5f3f', k=.35)
        soft(g, R(-500, 1030, 2920, 30), '#1c120c', .5, 10)
        r = g.rng('đinh cầu')
        for i in range(24):
            g.line([(r.uniform(-450, 2380), 880 + r.uniform(0, 90)) for _ in range(1)] * 2, 5, '#5a4430', .6)
        if dem or chieu:
            nhuom(g, '#0e1c50' if dem else '#5a2c3c', .58 if dem else .14)
        fade_top(g, 856, 870)

    def sacks(g):
        if bao_gao:
            contact(g, 330, 890, 250, 14, .45)
            for x, y, w, h, rt in ((140, 890, 200, 74, 0), (346, 892, 206, 76, 0), (546, 890, 180, 70, 1), (236, 822, 200, 72, 2), (438, 820, 196, 72, -2), (340, 752, 196, 70, 3), (300, 688, 176, 66, -4)):
                bao_hang(g, x, y, w, h, shade('#e0cfaa', .04 if y < 850 else -.05), rt)
        post(g, 130, 560, 890, 26, '#6d5238', round_=True)                       # cọc cột dây ghe
        for k in range(3):
            g.curve([(114, 700 + k * 10), (130, 706 + k * 10), (147, 699 + k * 10)], 8, '#c9b07c')
        rope(g, (146, 706), (860, 786), 6, '#c9b07c', 46)
        if dem or chieu:
            nhuom(g, '#0e1c50' if dem else '#5a2c3c', .58 if dem else .14)

    def near(g):
        for i, (x, h, l) in enumerate(((1830, 560, 240), (1960, 700, 60), (2080, 600, -160))):
            pts = [(x + 60, 1420), (x + 40, 1420 - h * .7), (x + 60 - l, 1420 - h * 1.05)]
            g.curve(pts, 16, truoc('#3f5a2c'))
            for k in range(12):
                u = .3 + .7 * k / 12
                px, py = lerp(pts[0][0], pts[2][0], u * u), lerp(1420, 1420 - h, u)
                for s in (-1, 1):
                    g.line([(px, py), (px + s * 130, py - 60)], 15, truoc('#56783a'), .95)

    b.layer(.05, dan_kho(sky, y1=910), live=True)
    b.layer(.20, dan_kho(water, y1=910), live=True)
    b.layer(.24, tu_sang(shimmer), live=True)
    b.layer(.52, nipa)
    b.layer(.72, boats)
    b.layer(.98, sacks)
    b.layer(1., pier)
    if mua:
        b.layer(1.02, tu_sang(lambda g: hat_mua(g, 170, a=.42)), live=True)
    b.layer(1.6, near, blur=11)
    if gio != 'dem' and not mua:
        b.light(1500, 260, 900, '#fff4d0', .20, depth=.06)


# ================================================================ HC-BG-085
@asset('HC-BG-085', 'Đường sắt gãy trên khe nước miền Trung, dãy người gồng gánh', era='WW2', basis='tuyến xuyên Đông Dương đoạn miền Trung, giữa năm 1945, cầu đã gãy nhịp nên hàng phải chuyển vai qua khe; đường khổ một mét, mố đá hộc, nhịp dầm thép đổ, cầu tre tạm dưới lòng khe', look='med_lang_chieu')
def duong_sat_gay(b, gio='chieu', nguoi=True, nuoc=1.):
    """Đứng trên nền đường ray cụt: ray vươn ra khoảng không bên phải, bên kia khe mố đá chờ, dưới sâu người gánh qua cầu tre. Mark: 'ray' giữa đường ray, 'giua', 'mep' đầu ray cụt.
    gio: 'sang' | 'chieu' | 'mua'; nguoi: dãy gồng gánh dưới khe; nuoc: độ sáng mặt nước."""
    b.floor = 884
    for k, x in dict(ray=700, giua=940, mep=1230).items():
        b.mark(k, x)
    chieu = gio == 'chieu'
    H = '#e8b48c' if chieu else '#c9d6d6' if gio == 'sang' else '#a5b0b4'

    def sky(g):
        troi(g, gio if gio in TROI else 'sang', 620, 0, 3, 'mây khe')
        if chieu:
            mat_troi(g, 1500, 420, 58, '#fff2c4', '#ffc070', .7)
        for i, (y, h, k) in enumerate(((560, 230, .72), (610, 200, .52))):        # Trường Sơn lớp lớp
            p = nui(g, y, h, mix('#4f6a78', H, k), f'Trường Sơn{i}', .0045, mix('#6d8478', H, k * .9), 905, gai=.2)
            suon(g, p, mix('#3f5868', H, k), mix('#8a9c8c', H, k), f'sườn TS{i}', 130, .5)

    def gorge(g):
        """Khe sâu: hai vách rừng, dòng nước loáng nắng, bờ bên kia với mố cầu."""
        c = mix('#5a7a48', H, .26)
        fill(g, L([(1180, 905), (1230, 700), (1500, 640), (1640, 660), (1640, 905)]), [mix('#7a9068', H, .3), mix('#5a6e4a', H, .1)])
        # vách phải: nền đường bên kia
        fill(g, S([(1560, 905), (1590, 760), (1610, 640), (1650, 560), (1760, 520), (2420, 480), (2460, 905)]), [shade(c, .12), shade(c, -.28)])
        r = g.rng('rừng khe')
        for i in range(70):
            x = r.uniform(1620, 2400)
            y = lerp(560, 500, (x - 1620) / 780) + r.uniform(0, 330) ** 1.0
            foliage(g, x, y, r.uniform(34, 70), r.uniform(24, 46), shade(c, r.uniform(-.2, .2)), f'bụi{i}', 22, 11)
        w = L([(1150, 905), (1270, 800), (1330, 742), (1420, 706), (1540, 700), (1560, 760), (1590, 905)])
        fill(g, w, ['#fbe0a8' if chieu else '#d6e6e6', '#8fa8a5' if not chieu else '#c98a6a'])
        g.line([(1330, 742), (1420, 706), (1540, 700)], 3, shade(H, .3), .8)

    def deep(g):
        """Lòng khe dưới chân mố, sâu và mát, để đầu ray có khoảng không thật."""
        fill(g, R(1000, 840, 1500, 580), [mix('#7d8a68', H, .25), '#4a5a4c', '#2f3e40'])
        fill(g, L([(1330, 850), (1600, 850), (1720, 1000), (1700, 1160), (1840, 1420), (1180, 1420), (1290, 1160), (1250, 1000)]), ['#e0a47c' if chieu else '#b9cfd0', '#8f7a72' if chieu else '#7f9a9c', '#4f5a60'])
        r = g.rng('đá lòng khe')
        for i in range(34):
            x, y = r.choice((r.uniform(1130, 1330), r.uniform(1640, 2300))), r.uniform(870, 1300)
            fill(g, S([(x - 46, y + 18), (x - 34, y - 16), (x + 6, y - 28), (x + 44, y - 8), (x + 50, y + 18)]), ['#a5947c', '#5a5450'])
        for i in range(26):
            x, y = r.uniform(1740, 2400), r.uniform(900, 1300)
            foliage(g, x, y, r.uniform(60, 110), r.uniform(34, 60), shade('#5a7044', r.uniform(-.2, .1)), f'bụi sâu{i}', 26, 15)
        for i in range(9):
            g.line([(1330 + i * 20, 900 + i * 48), (1450 + i * 22, 896 + i * 48)], 3, '#ffe8c0', .5)

    def shine(g):
        lap_lanh(g, 1250, 1560, 720, 880, '#fff4cc', .9 * nuoc, 30, 'khe', 8, 40)

    def bridge(g):
        """Mố đá bên kia, dầm thép đổ gục xuống khe, cầu tre tạm có dãy người."""
        c = mix('#9a8c7a', H, .18)
        q = L([(1640, 905), (1648, 566), (1790, 560), (1810, 905)])
        fill(g, q, [shade(c, .12), shade(c, -.25)])
        rubble(g, 1636, 1812, 556, 905, c, 46, 'mố', q)
        B(g, 1626, 548, 190, 22, shade(c, .2), k=.3)
        for y in (536, 542):                                                     # ray bên kia chạy vào núi
            g.line([(1610, y), (2420, y - 26)], 6, '#4a3c38')
        for x in range(1630, 2420, 44):
            g.line([(x, 552 - (x - 1630) * .032), (x, 538 - (x - 1630) * .032)], 14, '#5e4636')
        gian_thep(g, (1622, 590), (1398, 838), 74, 7, mix('#6d5a52', H, .12), 9, False)       # nhịp thép gục
        a, d = (1190, 806), (1650, 770)                                          # cầu tre tạm
        for i in range(12):
            u = i / 11
            x, y = lerp(a[0], d[0], u), lerp(a[1], d[1], u) + 26 * math.sin(math.pi * u)
            for k in (-1, 1):
                g.line([(x, y - 14), (x + k * 13, y + 74)], 5, '#8a6c40')
        pts = [(lerp(a[0], d[0], u), lerp(a[1], d[1], u) + 26 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 13)]
        g.curve(pts, 11, '#b5935a')
        g.curve([(x, y - 30) for x, y in pts], 4, '#a5834c')
        if nguoi:
            r = g.rng('gánh khe')
            for i in range(9):
                u = (i + r.uniform(.2, .8)) / 9
                x, y = lerp(a[0], d[0], u), lerp(a[1], d[1], u) + 26 * math.sin(math.pi * u)
                bong_nguoi(g, x, y - 5, 62, dan(g, i), 'k', viec='ganh')
                fill(g, L([(x - 14, y - 58), (x, y - 70), (x + 14, y - 58)]), ['#ecd9a5', '#b59a62'])

    def porters(g):
        """Dãy người leo dốc phía ta để xuống khe."""
        fill(g, R(-500, 860, 1720, 150), mix('#6d6240', H, .1))
        if not nguoi:
            return
        fill(g, S([(-500, 905), (-500, 720), (-200, 712), (180, 740), (520, 800), (900, 850), (1120, 905)]), [mix('#8a7a52', H, .2), mix('#6d6240', H, .08)])
        grass(g, -500, 1000, 800, 22, '#7d8a4c', 'cỏ dốc', 80)
        r = g.rng('dãy gánh')
        x = -430.
        i = 0
        while x < 960:
            y = np.interp(x, [-500, -200, 180, 520, 900, 1120], [724, 714, 742, 802, 852, 905])
            bong_nguoi(g, x, y + 6, r.uniform(92, 104), dan(g, i), 'd', viec='ganh' if i % 5 else 'vac')
            if i % 3:
                fill(g, L([(x - 20, y - 84), (x, y - 102), (x + 20, y - 84)]), ['#ecd9a5', '#b59a62'])
            x += r.uniform(74, 150)
            i += 1

    def track(g):
        """Nền ray: đá dăm, tà vẹt, hai thanh ray nhìn ngang; đầu ray cong gục, vươn ra khe."""
        e = 1330
        bank = L([(-500, 868), (e - 60, 868), (e - 10, 900), (e - 60, 980), (e + 10, 1090), (e - 40, 1250), (e + 20, 1420), (-500, 1420)])
        fill(g, bank, ['#a5937a', '#7a6650'])
        tex(g, bank, 'dat', 1.2, .4)
        rubble(g, -500, e + 30, 1010, 1420, '#8f8170', 78, 'kè đá', L([(-500, 1020), (e - 40, 1020), (e + 10, 1090), (e - 40, 1250), (e + 20, 1420), (-500, 1420)]))
        r = g.rng('đá dăm')
        for _ in range(420):
            x, y = r.uniform(-480, e - 60), r.uniform(878, 1000)
            E(g, x, y, r.uniform(6, 13), r.uniform(4, 8), shade('#a59a8c', r.uniform(-.35, .25)))
        for x in range(-470, e + 130, 96):                                       # tà vẹt
            y = 900 if x < e - 40 else 902 + (x - e + 40) * .10
            fill(g, L([(x, y), (x + 46, y), (x + 34, y + 72), (x - 22, y + 72)]), ['#6d4e38', '#4a3426'])
        up = [(-500, 902), (400, 902), (900, 902), (e - 60, 902), (e + 60, 907), (e + 170, 922), (e + 262, 950)]
        lo = [(-500, 960), (400, 960), (900, 960), (e - 60, 960), (e + 50, 966), (e + 150, 984), (e + 224, 1010)]
        for pts, w in ((up, 13), (lo, 17)):
            g.curve([(x, y + 7) for x, y in pts], w, '#33262a')
            g.curve(pts, w * .72, '#7d6a66')
            g.curve([(x, y - w * .22) for x, y in pts], w * .24, '#ffe2b0' if chieu else '#eef2f2', .95)
        fade_top(g, 862, 876)

    def near(g):
        for i in range(5):
            x = 1700 + i * 130
            g.curve([(x, 1420), (x - 30, 1220 - i * 20), (x - 150, 1080 - i * 26)], 12, truoc('#3f4a28'))
            g.curve([(x, 1420), (x + 30, 1240), (x + 120, 1140)], 11, truoc('#4f5a30'))
        foliage(g, -330, 1230, 300, 190, truoc('#4a5a30'), 'bụi gần', 120, 34)

    b.layer(.05, dan_kho(sky, y1=910), live=True)
    b.layer(.34, dan_kho(gorge, y1=910), live=True)
    b.layer(.35, tu_sang(shine), live=True)
    b.layer(.42, deep)
    b.layer(.44, bridge)
    b.layer(.72, porters)
    b.layer(1., track)
    b.layer(1.6, near, blur=12)
    if gio == 'mua':
        b.layer(1.02, tu_sang(lambda g: hat_mua(g, 170, a=.4)), live=True)
    if chieu:
        b.light(1500, 420, 760, '#ffd08a', .34, depth=.06)


# ================================================================ HC-BG-086
@asset('HC-BG-086', 'Cổng làng Bắc Bộ vắng, đồng nứt chờ mưa', era='WW2', basis='cổng làng đồng bằng Bắc Bộ, Thái Bình, cuối tháng 6 năm 1945: cổng gạch hai tầng một lối vòm, câu đối để trơn, lũy tre bao làng, giếng và đường đất, ruộng khô nứt chân chim', look='cq_ngay_gio')
def cong_lang(b, mua=None, la_bay=True, xanh=False):
    """Khung rất rộng: đồng nứt trải hết nửa dưới, cổng làng nhỏ và cô độc lệch phải, lũy tre dài thành một vạch. Mark: 'dong' giữa đồng, 'giua', 'duong' đường vào cổng.
    mua: None | 'may' mây đen kéo tới | 'mua' mưa trút, đất sẫm; xanh=True: lúa non đã cấy."""
    b.floor = 896
    for k, x in dict(dong=620, giua=960, duong=1330).items():
        b.mark(k, x)
    P = Persp(1290, 600, 896)
    uot = mua == 'mua'

    def sky(g):
        if mua:
            nen_troi(g, ['#3e4a5a', '#5a6876', '#8d989c', '#c9c4ac'], [0, .4, .8, 1], -300, 640)
            for i in range(6):
                may_dun(g, 100 + i * 360, 60 + (i % 3) * 70, 620, 260, '#8a94a0', '#38424f', f'giông{i}', .9)
        else:
            nen_troi(g, ['#a9c0c8', '#d3d6c6', '#f0e4c0', '#f8ecc8'], [0, .4, .8, 1], -300, 640)
            g.glow(520, 190, 700, '#fff6d6', .8)
            fill(g, O(520, 190, 46, 46), ['#ffffff', '#fff6d6'])
        B(g, -500, 636, 2920, 270, '#c9b083')
        r = g.rng('làng xa')
        for i in range(24):
            x = -500 + i * 128
            foliage(g, x, 634, r.uniform(50, 90), r.uniform(10, 22), mix('#7a8a5c', '#e6dcb8', .5), f'xa{i}', 18, 8)

    def village(g):
        """Lũy tre và cổng: một khối gạch đứng riêng giữa khoảng trống."""
        r = g.rng('lũy')
        for i in range(26):
            x = -480 + i * 116 + r.uniform(-20, 20)
            if 1090 < x < 1490:
                continue
            tre(g, x, 700, r.uniform(190, 300), shade('#8a9455' if not mua else '#6d8050', r.uniform(-.15, .12)), f'lũy{i}', 8)
        for x in (1500, 1620, 1760):
            mai_tranh(g, x, x + 130, 650, 604, 24, '#a58c5c', f'nhà trong{x}')
        c = '#b5836a'
        fill(g, R(1130, 690, 330, 20), ['#8a7a5c', '#a5916a'])
        for x in (1140, 1416):                                                    # trụ và tường thấp hai bên
            bricks(g, x, x + 60, 560, 700, c, 26, 12, f'trụ{x}')
            fill(g, R(x, 560, 60, 140), [('#f0dcb8', .28), ('#5a3a2c', .22)])
            B(g, x - 8, 548, 76, 14, shade(c, .2), k=.3)
            E(g, x + 30, 538, 13, 14, shade(c, .1))
        body = R(1196, 420, 224, 284)
        arch = L([(1258, 706), (1258, 580)] + [(1308 - 50 * math.cos(math.pi * i / 12), 580 - 52 * math.sin(math.pi * i / 12)) for i in range(13)] + [(1358, 706)])
        w = cut(body, arch)
        fill(g, w, ['#d9c49c', '#b59a78'])
        bricks(g, 1196, 1420, 560, 704, c, 28, 12, 'cổng', path=cut(R(1196, 560, 224, 146), arch))
        tex(g, w, 'xuoc', 1.2, .45)
        g.line([(1258, 700), (1258, 580)] + [(1308 - 50 * math.cos(math.pi * i / 12), 580 - 52 * math.sin(math.pi * i / 12)) for i in range(13)] + [(1358, 700)], 9, '#e6d6b4')
        for x in (1212, 1376):                                                   # ô câu đối để trơn
            B(g, x, 470, 28, 216, '#c98f6a', k=.15)
            B(g, x + 4, 476, 20, 204, '#dcc49c')
        B(g, 1250, 474, 116, 34, '#c98f6a')
        B(g, 1255, 479, 106, 24, '#e6d6b4')
        mai_dao(g, 1170, 1446, 430, 396, 1206, 1410, '#8a5642', 10, 5, 20, 'mái cổng', 9, '#6d4232')
        B(g, 1236, 330, 144, 70, '#cdb48c', k=.15)
        for x in (1262, 1308, 1354):
            cua_vom(g, x, 398, 26, 46, '#e6d6b4', '#5a4036', vien=4)
        mai_dao(g, 1212, 1404, 338, 296, 1246, 1370, '#8a5642', 9, 5, 18, 'mái trên', 9, '#6d4232')
        # cây gạo trụi lá cạnh cổng
        bare_tree(g, 1066, 700, 330, 'gạo', '#6d5a48', 20, 26, 6)
        fill(g, L(arch_pts(1308, 704)), ['#f3e6bc' if not uot else '#8f9c94', '#d9c08a' if not uot else '#6d7a70'])
        if uot:
            nhuom(g, '#28384a', .28)

    def field(g):
        """Ruộng khô xa tới chân lũy và con đường đắp cao vào cổng."""
        fill(g, R(-500, 690, 2920, 216), ['#cdb488', '#b89a6c'] if not uot else ['#7d6a50', '#6d5a44'])
        for s in P.depth(.34, .98, 7):
            y = P(0, 0, s)[1]
            g.line([(-500, y), (2420, y)], 6 * s, shade('#a5854f', .1), .7)
            g.line([(-500, y + 5 * s), (2420, y + 5 * s)], 4 * s, '#7d6240', .5)
        dat_nut(g, Persp(960, 600, 896), -3000, 3000, .40, 1.02, 105, 11, 'nứt xa', a=.42 if not uot else .25, d=4.5)
        if xanh:
            r = g.rng('mạ')
            for _ in range(900):
                x, y = r.uniform(-480, 2400), r.uniform(700, 890)
                s = (y - 640) / 250
                g.line([(x, y), (x + r.uniform(-4, 4), y - 26 * s)], 3 * s + .6, shade('#8fb84a', r.uniform(-.2, .2)))
        fill(g, L([P(-50, 0, .30), P(60, 0, .30), P(210, 0, 1.04), P(-160, 0, 1.04)]), ['#e2cfa2', '#cdb484'] if not uot else ['#9a8464', '#8a7454'])

    def ground_(g):
        ground(g, 850, '#c2a270' if not uot else '#6d5a46', pebbles=0, a=.3)
        x0, x1 = 1130, 1510                                                      # chân đường đắp
        dat_nut(g, Persp(960, 600, 896), -1900, 1900, .90, 2.6, 118, 12, 'nứt gần', a=.88 if not uot else .5, d=7.)
        fill(g, L([(x0, 850), (x1, 850), (x1 + 420, 1400), (x0 - 520, 1400)]), ['#d9c294', '#bfa270'] if not uot else ['#8a7456', '#77624a'])
        for a, d in ((1210, 1000), (1410, 1560)):
            g.curve([(a, 852), (lerp(a, d, .4), 1000), (d, 1400)], 20, '#a5854f' if not uot else '#5e4c38', .5)
        if xanh:
            r = g.rng('mạ gần')
            for _ in range(420):
                x, y = r.uniform(-480, 2400), r.uniform(880, 1300)
                if x0 - (y - 850) * .95 < x < x1 + (y - 850) * .78:
                    continue
                s = (y - 640) / 250
                for k in (-1, 0, 1):
                    g.line([(x, y), (x + k * 9 * s, y - 34 * s)], 3.4 * s, shade('#8fb84a', r.uniform(-.2, .2)))
        fade_top(g, 848, 868)

    def wind(g):
        for i in range(9):                                                       # rác lá tre bay qua cổng
            r = g.rng(f'lá tre{i}')
            u = (g.t * r.uniform(.05, .09) + r.random()) % 1.
            x, y = lerp(1700, 200, u), 820 - 120 * math.sin(u * 5 + i) + r.uniform(-40, 40)
            E(g, x, y, 13, 3, '#c9b45c', .9 * math.sin(math.pi * u), rot=60 * math.sin(g.t * 2 + i))
        for i in range(3):
            g.glow((-g.t * 34 + i * 900) % 2900 - 400, 836, 320, '#f0dcb0', .20, sy=.16)

    def near(g):
        for i in range(9):
            x = -420 + i * 60
            g.curve([(x, 1420), (x + 30, 1260 - (i % 3) * 40), (x + 120 + i * 6, 1170 - (i % 4) * 34)], 12, truoc('#a58c54'), .95)

    b.layer(.05, dan_kho(sky, y1=910), live=True)
    b.layer(.40, village)
    b.layer(.55, field)
    b.layer(1., ground_)
    if uot:
        b.layer(1.02, tu_sang(lambda g: (hat_mua(g, 220, a=.5), giot(g, -200, 2100, 880, 1060, 34))), live=True)
    elif la_bay:
        b.layer(.97, tu_sang(wind), live=True)
    b.layer(1.6, near, blur=11)
    if not mua:
        b.light(520, 190, 900, '#fff4d0', .26, depth=.05)


def arch_pts(x, y, r=50, h=126):
    """Lòng vòm cổng nhìn xuyên sang bên kia."""
    return [(x - r + 6, y), (x - r + 6, y - h)] + [(x - (r - 6) * math.cos(math.pi * i / 12), y - h - (r - 4) * math.sin(math.pi * i / 12)) for i in range(13)] + [(x + r - 6, y)]
