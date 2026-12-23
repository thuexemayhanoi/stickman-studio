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
        g.line([(2230, -320), (2290, 420)], 16, truoc('#5a4630'))
        fill(g, L([(2220, 400), (2360, 400), (2410, 800), (2180, 800)]), [truoc('#7a868c'), truoc('#56626a')])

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
@asset('HC-BG-079', 'Nhà gỗ dài trong trại, sân khấu dựng dở rồi hoàn chỉnh', era='WW1', basis='lán số 1 trại Bandō, Tokushima, được cải thành phòng nhạc và sân khấu: nhà gỗ một tầng dài 72,9 m rộng 7,5 m, cửa sổ kính hai vách, dãy kèo hở; rèm và phông vẽ tay do người trong trại làm', look='trung_tinh')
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
        g.vgrad(-1600, -1500, 5200, 1900, [shade('#5e4632', -.4), '#5e4632'])       # mái tối phía trên khung: máy nhìn cao không hở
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
            E(g, 960, y0 - 50, 15, 15, '#8a6a44', rot=45)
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
@asset('HC-BG-080', 'Bãi biển xám, gò cát và một cọc gỗ, trong ký ức', era='WW1', basis='bờ biển gần Thanh Đảo, tháng 11 năm 1914, dựng như ký ức: chỉ bãi, gò cát, cỏ biển và một cọc gỗ trơ; không vẽ công sự hay giao tranh', look='trung_tinh')
def bai_xam(b, coc=True, suong=1., gio_cat=1.):
    """Rất ít vật: gò cát lớn quét chéo từ trái, cọc gỗ đứng một mình bên phải, mép khung nhòa trắng như nhớ lại. Mark: 'coc' cạnh cọc, 'giua', 'mep_nuoc'.
    coc=False: chỉ còn lỗ cát; suong 0..1.5 độ nhòa mép; gio_cat 0..1.5 cát bay."""
    b.floor = 896
    for k, x in dict(giua=880, mep_nuoc=1080, coc=1290).items():
        b.mark(k, x)

    def sky(g):
        nen_troi(g, ['#566878', '#8494a0', '#b9c0c0', '#e6dcc4'], [0, .45, .8, 1], -300, 600)
        B(g, -500, 598, 2920, 310, '#c4c6c0')
        for i, (x, y, w, h) in enumerate(((300, 40, 1900, 210), (1500, 160, 2100, 190), (500, 270, 1700, 130), (1500, 400, 1800, 120))):
            may_mem(g, x, y, w, h, '#4a5a6a' if i % 2 == 0 else '#e6e0d0', .8, 1.3, 5., (i * 140, i * 77))
        g.glow(1360, 470, 420, '#f6efdc', .55, sy=.5)
        mat_nuoc(g, 566, 905, ['#6d8894', '#4f7280', '#8aa0a2'], 'biển xám', a=.3)
        g.line([(-500, 566), (2420, 566)], 3, '#dfe2de', .7)

    def surf(g):
        for i in range(4):
            y = 640 + i * 30 + 9 * math.sin(g.t * .45 + i * 1.7)
            pts = [(x, y + 7 * math.sin(x * .005 + i * 2.1) + 3 * math.sin(x * .017 + i)) for x in range(-500, 2430, 90)]
            g.curve(pts, 5 + i * 1.8, '#f2f2ea', .75)
            g.curve([(x, q + 8 + i) for x, q in pts], 3, '#7f8d94', .28)

    def flat(g):
        """Bãi ướt phẳng và gò cát lớn quét từ trái xuống."""
        fill(g, L([(-500, 760)] + [(x, 752 + 10 * math.sin(x * .004)) for x in range(-500, 2421, 60)] + [(2420, 905), (-500, 905)]), ['#8f8a7c', '#b0a68c'])
        g.curve([(x, 757 + 10 * math.sin(x * .004)) for x in range(-500, 2421, 60)], 5, '#e9e8de', .6)
        don_cat(g, (-700, 1240, 905), [(-700, 250), (-420, 262), (-60, 330), (250, 452), (560, 600), (860, 742), (1240, 872)], [(250, 452), (330, 560), (250, 680), (420, 790), (370, 905)], '#cdb98c', '#6d6a66', 1)
        r = g.rng('cỏ gò')
        for i in range(90):                                                      # cỏ biển trên sống gò, ngả theo gió
            u = r.random() ** 1.6
            x = lerp(-420, 640, u)
            y = np.interp(x, [-420, -60, 250, 560, 860], [262, 330, 452, 600, 742]) + r.uniform(0, 26)
            for k in range(4):
                g.curve([(x + k * 5, y + 5), (x + 10 + k * 6, y - 24 - 6 * k), (x + 40 + k * 8, y - 28 + 3 * k)], 3, shade('#7a8450', r.uniform(-.3, .2)), .85)

    def stake(g):
        """Cọc gỗ trơ trên gò nhỏ, dây thừng cũ quấn hờ, bóng dài."""
        fill(g, S([(1130, 905), (1210, 868), (1330, 836), (1440, 832), (1560, 860), (1720, 905)]), ['#c9b68c', '#a59674'])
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
        ground(g, 850, '#bfa97c', pebbles=26, a=.22)
        gon_cat(g, 880, 1300, '#bfa97c', 'gợn bãi', 62, .34)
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
@asset('HC-BG-081', 'Lán ghi âm có loa sừng lớn, rèm nỉ', era='WW1', basis='buổi ghi âm của Ủy ban máy hát Phổ tại Wünsdorf, 1916: máy khắc đĩa sáp nhận tiếng qua loa sừng dài, người nói đứng đúng vạch phấn, phòng lán treo nỉ cho bớt vang, đồng hồ bấm; dụng cụ vẽ khái quát', look='trung_tinh')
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
        rem(g, 2290, 2750, -300, 1420, truoc('#4c5646'), 5, 'nỉ gần', 0)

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
@asset('HC-BG-082', 'Trại lán gỗ mùa đông, hàng rào, tháp canh mờ', era='WW1', basis='trại Trăng Khuyết ở Wünsdorf, nam Berlin, mùa đông 1916: dãy lán ván một tầng mái giấy dầu trên bãi cát thông, hàng rào dây; nhà nguyện gỗ có chóp dựng tháng 7 năm 1915 chỉ hiện là bóng mờ', look='trung_tinh')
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
@asset('HC-BG-083', 'Kho lưu trữ hiện đại, tủ kéo và đèn bàn', era='WW1', basis='kho lưu trữ âm thanh ở Berlin khoảng năm 2014: phòng lạnh không cửa sổ lớn, tủ ngăn kéo thẻ bằng thép và gỗ, hộp giấy không axit, bàn đọc có đèn bàn và màn hình hiện dạng sóng; không biển hiệu, không chữ', look='trung_tinh')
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
@asset('HC-BG-084', 'Bến ghe Nam Bộ, dừa nước, lúa xanh', era='WW2', basis='bến ghe bên rạch ở Sa Đéc, tháng 5 năm 1945: rạch phù sa nâu, dừa nước mọc hai mép, cầu ván trên cọc tràm, ghe tam bản và ghe mui lá, chành lúa mái ngói thấp, ruộng xanh phẳng tới chân trời', look='trung_tinh')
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
        lua = lambda c: mix(c, '#14224e', .74) if dem else mix(c, '#b5704a', .30) if chieu else c       # lúa ăn màu giờ
        fill(g, R(-500, 556, 2920, 60), [lua('#9fc46a'), lua('#6f9c44')])         # ruộng lúa phẳng tới chân trời
        for i in range(5):
            g.line([(-500, 562 + i * i * 2.4), (2420, 562 + i * i * 2.4)], 1.6 + i * .5, lua('#d6e6a0' if i % 2 else '#4f7a34'), .6)
        r = g.rng('dừa xa')
        for i, x in enumerate((-420, -370, -290, 90, 150, 196, 560, 604, 690, 980, 1010, 1088, 1130, 1420, 1530, 1566, 1900, 1960, 2010, 2300)):
            co_cay(g, x + r.uniform(-8, 8), 566, r.uniform(64, 128), lua('#5a8a4a'), f'dx{i}', 7)
        for x, w in ((300, 110), (1700, 130)):
            mai_tranh(g, x, x + w, 556, 516, 20, lua('#a58c5c'), f'nhà{x}')
            B(g, x + 14, 556, w - 28, 22, lua('#7a5e40'))
            if dem:
                B(g, x + w * .42, 560, 16, 14, '#ffd48a', k=0)
                g.glow(x + w * .5, 566, 60, '#ffbe66', .5)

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
        la, gan = (truoc('#56783a'), truoc('#3f5a2c')) if not dem else ('#1c3450', '#14264a')
        for i, (x, h, l) in enumerate(((2090, 300, 90), (2190, 400, 20), (2290, 340, -90))):       # thấp và nép góc: không che người ở mark 'ghe'
            pts = [(x + 60, 1420), (x + 40, 1420 - h * .7), (x + 60 - l, 1420 - h * 1.05)]
            g.curve(pts, 16, gan)
            for k in range(12):
                u = .3 + .7 * k / 12
                px, py = lerp(pts[0][0], pts[2][0], u * u), lerp(1420, 1420 - h, u)
                for s in (-1, 1):
                    g.line([(px, py), (px + s * 92, py - 42)], 13, la, .95)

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


# ================================================================ HC-BG-087
@asset('HC-BG-087', 'Đồng nước Camargue bốn mùa, trời thấp, cò trắng', era='WW2', basis='đồng ngập nước ngọt Camargue nam nước Pháp, 1941 tới 1948: ruộng đắp bờ thấp, nhà chăn ngựa tường vôi trắng một đầu tròn mái sậy, ngựa trắng Camargue, cò và lau; lính thợ Đông Dương gieo lúa ở đây', look='trung_tinh')
def camargue(b, mua='he', gio='chieu', ngua_=True, lua=None, co_bay=True):
    """Đường chân trời thật thấp, nước như gương chiếm hết khoảng giữa, ngựa trắng đứng soi bóng bên phải, người đứng trên bờ ruộng. Mark: 'bo_trai', 'giua', 'bo_phai', 'coc' cạnh cọc cống.
    mua: 'xuan' | 'he' | 'thu' | 'dong'; gio: 'sang' | 'chieu' | 'dem'; lua: None theo mùa, 'ma' mạ, 'chin' lúa chín, 'khong'; ngua_, co_bay: bật tắt con vật."""
    b.floor = 896
    for k, x in dict(bo_trai=600, giua=960, bo_phai=1330, coc=430).items():
        b.mark(k, x)
    dem = gio == 'dem'
    HZ = 706
    TR = {'chieu': ['#6d86a5', '#b8a5a8', '#f0b98c', '#ffe0a8'], 'sang': ['#86a8bc', '#b9cfd2', '#e6e6d6', '#f7ecd2'], 'dem': ['#101a40', '#1c2c5a', '#34508a', '#5c78ac']}[gio]
    if mua == 'dong' and not dem:
        TR = ['#8794a0', '#aab4ba', '#c9cecb', '#ddd9cc']
    LUA = lua or {'xuan': 'ma', 'he': 'ma', 'thu': 'chin', 'dong': 'khong'}[mua]
    SAY = {'xuan': '#8fa55a', 'he': '#7f9a50', 'thu': '#c2a058', 'dong': '#a8946c'}[mua]

    def clouds(g, y0=0):
        for i, (x, y, w, h) in enumerate(((260, 150, 1500, 150), (1500, 90, 1700, 130), (900, 330, 1900, 110), (1700, 420, 1300, 70), (200, 500, 1500, 60))):
            may_mem(g, x, y, w, h, ('#fff0dc', '#6d7a90')[i % 2] if not dem else '#6d86bc', .62 if not dem else .3, 1.2, 5., (i * 130, i * 71))

    def sky(g):
        nen_troi(g, TR, [0, .42, .8, 1], -300, HZ)
        clouds(g)
        if dem:
            stars(g, -500, 2420, -290, 560, 150)
            trang(g, 1330, 300, 40)
        elif mua != 'dong':
            mat_troi(g, 560, HZ - 40, 44, '#fff6d8', '#ffc87c', .75)
        # nước gương: lật trời xuống
        nen_troi(g, TR[::-1], [0, .25, .6, 1], HZ, 930)
        for i, (x, y, w, h) in enumerate(((300, 838, 1500, 50), (1450, 790, 1700, 40), (900, 752, 1500, 24))):
            may_mem(g, x, y, w, h, ('#fff0dc', '#5f6d86')[i % 2] if not dem else '#6d86bc', .5 if not dem else .25, 1.2, 9., (i * 130, i * 71))
        if dem:
            g.glow(1330, 800, 120, '#dfe8ff', .6, sy=1.4)
        elif mua != 'dong':
            g.glow(560, HZ + 60, 240, '#ffdca0', .8, sy=.8)
        soft(g, R(-500, HZ - 8, 2920, 14), mix('#6d7a5c', TR[3], .35), .9, 4)

    c0 = lambda c, k=.3: mix(c, TR[3 if not dem else 1], k)

    def far(g):
        """Dải đất mảnh: hàng cây thưa, nhà chăn ngựa tường trắng đầu tròn, và bóng của chúng."""
        def dat(g):
            fill(g, S([(-520, HZ + 2), (-300, HZ - 8), (300, HZ - 5), (900, HZ - 9), (1500, HZ - 5), (2440, HZ - 10), (2440, HZ + 4), (-520, HZ + 4)]), c0('#6d7a50', .2))
            for i, x in enumerate((-300, -210, 60, 700, 742, 1060, 1720, 1790, 2100)):
                foliage(g, x, HZ - 26 - (i % 3) * 7, 34 + (i % 2) * 16, 22 + (i % 3) * 8, c0('#5f7348' if mua != 'dong' else '#7a7060', .28), f'cây xa{i}', 26, 9)
                g.line([(x, HZ), (x, HZ - 26)], 5, c0('#5a4a3a', .2))
            x = 260                                                              # nhà chăn ngựa
            fill(g, L([(x - 120, HZ), (x - 120, HZ - 46), (x + 96, HZ - 46), (x + 96, HZ)]), [c0('#fbf6ea', .05), c0('#cfc6b4', .1)])
            fill(g, S([(x - 142, HZ - 40), (x - 120, HZ - 72), (x - 70, HZ - 112), (x + 60, HZ - 116), (x + 108, HZ - 44), (x + 40, HZ - 42), (x - 80, HZ - 38)]), [c0('#b59f74', .08), c0('#7d6a48', .12)])
            g.line([(x - 74, HZ - 113), (x + 62, HZ - 117)], 9, c0('#f4efe2', .05))
            B(g, x + 40, HZ - 34, 20, 34, c0('#4a5a6a', .1))
            B(g, x - 40, HZ - 32, 16, 16, c0('#4a5a6a', .1))
        soi_bong(g, dat, HZ + 3, .42)
        dat(g)
        if dem:
            nhuom(g, '#0e1a48', .5)
            warm(g, 220, HZ - 24, 60, '#ffc87c', .9)

    def horse(g):
        def con(g):
            ngua(g, 1560, 800, 200, '#fbf8f0', -1, gam=False)
            ngua(g, 1812, 780, 140, '#e4dfd2', -1, gam=True, key='ngựa 2')
            lau(g, 1660, 1990, 792, 120, SAY, 'lau ngựa', 30, shade(SAY, .4))
        if ngua_:
            soi_bong(g, con, 806, .40)
            con(g)
        for i, x in enumerate((742, 1130, 1230)):
            soi_bong(g, lambda g, x=x: co_trang(g, x, 772 + (x % 3) * 5, 74, f=1 if x % 4 else -1), 772 + (x % 3) * 5, .35)
            co_trang(g, x, 772 + (x % 3) * 5, 74, f=1 if x % 4 else -1)
        if dem:
            nhuom(g, '#1a2a60', .42)

    def rice(g):
        """Hàng mạ hay lúa chín cấy thẳng trên nước, thưa để còn thấy gương trời."""
        if LUA != 'khong':
            r = g.rng('lúa cấy')
            P = Persp(1010, HZ - 6, 896)
            col = '#93bc54' if LUA == 'ma' else '#dcb552'
            for s in P.depth(.30, 1.0, 11):
                for X in range(-2600, 2700, 118):
                    x, y = P(X + r.uniform(-10, 10), 0, s)
                    if -480 < x < 2400:
                        for k in (-1, 0, 1):
                            g.curve([(x, y), (x + k * 7 * s, y - 26 * s), (x + k * 20 * s, y - (34 if LUA == 'ma' else 46) * s)], 4.4 * s, shade(col, r.uniform(-.2, .2)))
                        g.line([(x - 9 * s, y + 2), (x + 9 * s, y + 2)], 2.4 * s, '#4a4a3a', .35)
        for x0, x1, h in ((-500, 330, 230), (1900, 2420, 260)):
            lau(g, x0, x1, 880, h, SAY, f'lau{x0}', 46, shade(SAY, .42), w=4.4)
        if dem:
            nhuom(g, '#12205a', .5)

    def bank(g):
        """Bờ ruộng đắp ngang làm chỗ đứng, cống gỗ nhỏ bên trái."""
        c = {'xuan': '#8a8a58', 'he': '#94884f', 'thu': '#a5854f', 'dong': '#8a7a62'}[mua]
        fill(g, S([(-520, 868), (-100, 860), (420, 866), (960, 858), (1500, 866), (2440, 858), (2460, 1420), (-520, 1420)]), [shade(c, .10), c, shade(c, -.38)], (0, 856), (0, 1200))
        tex(g, R(-500, 872, 2920, 540), 'dat', 1.4, .35)
        r = g.rng('mép cỏ')
        for i in range(150):
            x = r.uniform(-490, 2410)
            y = r.uniform(860, 874) if i % 2 else r.uniform(960, 1200)
            if y < 900 and 640 < x < 1320:
                continue
            for k in range(4):
                g.curve([(x, y), (x + r.uniform(-8, 8), y - 14), (x + r.uniform(-18, 18), y - r.uniform(20, 38))], 3, shade(SAY, r.uniform(-.25, .2)), .95)
        for x in (404, 462):
            timber(g, [(x, 1000), (x, 742)], 20, c='#7a6450')
        timber(g, [(388, 766), (480, 762)], 16, c='#8a7258')
        B(g, 414, 800, 38, 120, '#6d5a48', k=.3)
        if dem:
            nhuom(g, '#12205a', .46)

    def alive(g):
        lap_lanh(g, 380, 760 if not dem else 1500, HZ + 16, 860, '#fff0c4' if not dem else '#dbe6ff', .7, 34)
        if co_bay and not dem:
            for i in range(5):
                u = (g.t * .022 + i * .055) % 1.
                co_trang(g, lerp(-200, 2100, u), 250 + 40 * math.sin(i * 2.) + 24 * math.sin(u * 7) + i * 14, 52, bay=(g.t * 1.1 + i * .23) % 1.)
        drift(g, HZ + 6, 60, '#fff2dc' if not dem else '#8fa8dc', .30, 4, 7., r=520)

    def near(g):
        lau(g, 1880, 2480, 1420, 760, truoc(SAY), 'lau gần', 13, truoc(shade(SAY, .3)), w=11)

    b.layer(.05, dan_kho(sky, y1=940), live=True)
    b.layer(.20, far)
    b.layer(.52, horse)
    b.layer(.74, rice)
    b.layer(.76, tu_sang(alive), live=True)
    b.layer(1., bank)
    if mua == 'dong':
        b.layer(.97, tu_sang(lambda g: hat_mua(g, 60, a=.25)), live=True)
    b.layer(1.6, near, blur=12)
    if gio == 'chieu' and mua != 'dong':
        b.light(560, 660, 700, '#ffd090', .30, depth=.06)


# ================================================================ HC-BG-088
@asset('HC-BG-088', 'Chuồng ngựa cải làm chỗ ngủ, rơm và mái dột', era='WW2', basis='nông trại vùng Camargue, 1941: lính thợ Đông Dương bị xếp ngủ trong chuồng ngựa, vách ngăn gỗ thấp giữa các ô, xà gỗ dương và mái ngói thủng, nền rải rơm; dựng theo mô tả chung về chỗ ở của lính thợ', look='trung_tinh')
def chuong_ngua(b, gio='ngay', ngua_=True, ruong_rom=False, nguoi=False, dot=True):
    """Dãy ô chuồng chạy chéo từ phải vào sâu bên trái, nắng xuyên lỗ ngói thành nhiều vệt, ngựa trắng nhìn qua vách. Mark: 'cua' gần cửa sáng, 'giua', 'o_ngua' cạnh ngựa.
    gio: 'ngay' | 'dem' chỉ còn đèn bão; ngua_: ngựa trắng; ruong_rom: thửa ruộng xếp bằng cọng rơm trên nền; nguoi: vài người ngủ trên rơm; dot: nước nhỏ xuống xô."""
    b.floor = 896
    for k, x in dict(cua=520, giua=930, o_ngua=1290).items():
        b.mark(k, x)
    dem = gio == 'dem'
    P = Persp(470, 500, 896)
    X0, X1, H = -330, 760, 520

    def room(g):
        fill(g, R(-500, -300, 2920, 700), '#3a2a1e')
        phong(g, P, X0, X1, H, .30, ('#8a7456', '#a58a66'), ('#6d5236', '#a5834f'), None, 2.2, trai='#8f795a', phai='#8a7050')
        # vách đá vôi trái, vách ván phải
        q = L(P.quad(X0, X0, 0, H, .30, 2.2))
        tex(g, q, 'xuoc', 1.4, .5)
        for s in P.depth(.30, 1.8, 14):
            g.line([P(X1, 0, s), P(X1, H, s)], 3 * s, '#4a3626', .6)
        a, d = P(-150, 0, .30), P(170, 330, .30)                                 # cửa chuồng mở ra đồng sáng
        door = R(a[0], d[1], d[0] - a[0], a[1] - d[1])
        fill(g, door, ['#e9f2f2', '#f8ecc4', '#a5b56c'] if not dem else ['#1a2a58', '#2c4278', '#26385c'], stops=[0, .62, .66])
        fill(g, R(a[0], a[1] - 24, d[0] - a[0], 24), '#9fb0a8' if not dem else '#24345c')
        g.c.drawPath(door, g.stroke_paint('#4a3626', 7))
        # mái: hai mái dốc chụm ở nóc
        N = (215, 760)
        for side, X in ((1, X0), (-1, X1)):
            fill(g, L([P(X, H, .30), P(*N, .30), P(*N, 2.2), P(X, H, 2.2)]), ['#5f4630', '#3a2a1e'], (0, 420), (0, -60))
            for s in P.depth(.30, 2., 22):
                g.line([P(X, H, s), P(*N, s)], 3.4 * s, '#8a6a48', .5)
            for u in (.25, .5, .75):
                g.line([P(lerp(X, N[0], u), lerp(H, N[1], u), .30), P(lerp(X, N[0], u), lerp(H, N[1], u), 2.2)], 5, '#2e2018', .7)
        fill(g, L([P(X0, H, .30), P(*N, .30), P(X1, H, .30)]), ['#7a6348', '#8f7552'])
        for s in P.depth(.34, 1.5, 4):                                           # vì kèo
            for p, q_ in (((X0, H), (X1, H)), ((X0, H), N), (N, (X1, H)), ((N[0], H), N)):
                timber(g, [P(*p, s), P(*q_, s)], 34 * s, c=shade('#6d5036', -.1 + .1 * s), grain=0)
        r = g.rng('lỗ mái')
        if not dem:
            for i, (u, s) in enumerate(((.62, .52), (.40, .66), (.72, .82), (.52, 1.02), (.80, 1.20))):
                X, Y = lerp(X1, N[0], u), lerp(H, N[1], u)
                w = .05
                fill(g, L([P(X - 30, Y - 14, s), P(X + 34, Y + 16, s), P(X + 30, Y + 14, s * (1 + w)), P(X - 26, Y - 12, s * (1 + w))]), '#fffbe6')

    def stalls(g):
        """Các ô chuồng bên phải: vách ngăn thấp, máng cỏ, chăn vắt."""
        for i, s in enumerate((.36, .52, .74, 1.06)):
            c = shade('#8a6442', -.12 + .06 * i)
            x0, x1 = 330, X1
            q = [P(x0, 0, s), P(x0, 190, s), P(x1, 235, s), P(x1, 0, s)]
            fill(g, L(q), [shade(c, .12), shade(c, -.22)])
            for k in range(1, 8):
                X = lerp(x0, x1, k / 8)
                g.line([P(X, 0, s), P(X, lerp(190, 235, k / 8), s)], 3 * s, shade(c, -.5), .6)
            timber(g, [P(x0 - 6, 192, s), P(x1, 238, s)], 24 * s, c=shade(c, .18), grain=0)
            post(g, P(x0, 0, s)[0], P(0, 250, s)[1], P(0, 0, s)[1], 32 * s, shade(c, .05))
            if i in (1, 2):
                x, y = P(lerp(x0, x1, .32), 214, s)
                vai_phoi(g, x, y, 100 * s, 120 * s, ('#7a8494', '#9a6a50')[i % 2], 'khan')
            x, y = P(lerp(x0, x1, .55), 0, s * 1.03)
            fill(g, S([(x - 190 * s, y + 6), (x - 160 * s, y - 46 * s), (x - 20 * s, y - 70 * s), (x + 130 * s, y - 60 * s), (x + 200 * s, y + 6)]), [shade('#dcb566', .1), '#a57f3c'])
            r = g.rng(f'rơm ô{i}')
            for _ in range(60):
                a = r.uniform(-1.2, 1.2)
                px, py = x + r.uniform(-180, 190) * s, y - r.uniform(0, 60) * s
                g.line([(px, py), (px + 34 * s * math.cos(a), py + 20 * s * math.sin(a))], 2.4 * s, r.choice(('#f0d08a', '#c99a4a', '#8a6630')), .85)
        if dem:
            falloff(g, 960, 420, 1100, '#0c0c1c', .55, .2)
        else:
            warm(g, 760, 640, 700, '#ffe6ac', .30)

    def horse(g):
        """Ngựa trắng đứng trong ô gần bên phải, thò đầu qua vách."""
        x = 1620
        if ngua_:
            dau_ngua(g, x + 70, 700, 330, '#f0ece0', -1)
        c = '#8a6442'
        fill(g, R(1470, 650, 960, 240), [shade(c, .10), shade(c, -.28)])
        for k in range(1, 16):
            g.line([(1470 + k * 62, 654), (1470 + k * 62, 888)], 5, shade(c, -.5), .6)
        timber(g, [(1450, 648), (2420, 640)], 34, c=shade(c, .2))
        post(g, 1466, 560, 890, 44, shade(c, .08))
        vai_phoi(g, 1900, 636, 190, 180, '#6d7f8c', 'khan')
        timber(g, [(1466, 890), (1466, -320)], 38, c='#6d5036')
        g.line([(1448, 420), (1390, 414)], 6, '#3a3230')
        den_bao(g, 1388, 520, 1.25, treo=98)
        if dem:
            falloff(g, 1388, 480, 1000, '#0c0c1c', .55, .2)

    def straw(g):
        fill(g, R(-500, 846, 2920, 560), ['#b08a4e', '#8a6636'])
        tex(g, R(-500, 846, 2920, 560), 'dat', 1.2, .4)
        r = g.rng('rơm nền')
        for _ in range(900):
            x, y = r.uniform(-480, 2400), 858 + 440 * r.random() ** 1.3
            if ruong_rom and 760 < x < 1180 and 905 < y < 1010:
                continue
            k = lerp(.7, 1.6, (y - 858) / 440)
            a = r.uniform(-1.4, 1.4)
            g.line([(x, y), (x + 40 * k * math.cos(a), y + 13 * k * math.sin(a))], 3 * k, r.choice(('#f0d08a', '#dcb35e', '#a87c3a', '#7d5a2c')), .9)
        if ruong_rom:                                                            # thửa ruộng xếp bằng cọng rơm
            fill(g, L([(790, 908), (1150, 908), (1200, 1004), (740, 1004)]), ['#7a5a34', '#6d4e2c'])
            for i in range(4):
                y = 908 + 96 * (i / 3) ** 1.2
                k = 50 * (i / 3) ** 1.2
                g.line([(790 - k, y), (1150 + k, y)], 6, '#f4d894')
            for i in range(6):
                u = i / 5
                g.line([(lerp(790, 1150, u), 908), (lerp(740, 1200, u), 1004)], 6, '#f4d894')
            for i in range(3):
                for j in range(5):
                    for q in range(3):
                        x, y = lerp(770, 1160, (j + .3 + q * .2) / 5), 926 + i * 30
                        g.line([(x, y), (x + 3, y - 15)], 3, '#d9b45c')
        if not dem:
            for x, w in ((560, 90), (760, 120), (1010, 130), (1250, 120)):
                pool(g, x, 930, w, 22, '#fff0b8', .75)
        else:
            falloff(g, 1300, 900, 1100, '#0c0c1c', .55, .2, .6)
            pool(g, 1330, 930, 460, 60, '#ffbe6a', .5)
        fade_top(g, 846, 864)

    def beams(g):
        if not dem:
            for i, (x0, y0, x1, w) in enumerate(((604, 206, 560, 50), (782, 108, 760, 62), (720, 30, 1010, 66), (1010, -40, 1250, 60))):
                a = .30 + .04 * math.sin(g.t * .6 + i)
                shaft(g, [(x0 - 12, y0), (x0 + 12, y0), (x1 + w, 930), (x1 - w, 930)], '#fff0bc', a, 9)
            bui(g, 480, 1320, 180, 860, 44, '#fff4cc', .8)
        else:
            ngon(g, 1388, 488, 26, 80)
            g.glow(1388, 480, 520, '#ffbe6a', .30)
        if dot:
            for i, x in enumerate((690, 1180)):
                u = (g.t * (.5 + .1 * i) + i * .4) % 1.
                y = lerp(120, 884, min(1., u * 1.6) ** 2)
                if u < .62:
                    g.line([(x, y - 16), (x, y)], 4, '#eaf4fa', .9)
                else:
                    k = (u - .62) / .38
                    g.c.drawPath(O(x, 892, 8 + 30 * k, 2 + 6 * k), g.stroke_paint('#eaf4fa', 2.4, .8 * (1 - k)))

    def sleep_(g):
        for i, (x, y, w, f) in enumerate(((330, 880, 250, 1), (90, 874, 240, 1))):
            nguoi_nam(g, x, y, w, ('#7a8494', '#8a7058')[i], f, key=f'ngủ{i}')

    def near(g):
        post(g, 2140, -320, 1420, 190, truoc('#5e4630'))

    b.layer(.80, room)
    b.layer(.84, stalls)
    b.layer(.95, horse)
    b.layer(1., straw)
    if nguoi:
        b.layer(1., sleep_)
    b.layer(.98, tu_sang(beams), live=True)
    b.layer(1.6, near, blur=12)
    if dem:
        b.light(1388, 480, 760, '#ffbe6a', .55, flicker=.06, depth=.95)
    else:
        b.light(470, 420, 640, '#fff4d0', .26, depth=.8)


# ================================================================ HC-BG-089
@asset('HC-BG-089', 'Phòng tranh lớn, khung rỗng mạ vàng, kính vỡ, tuyết trên sàn gỗ', era='WW2', basis='bảo tàng Hermitage, Leningrad, 1941 tới 1944: tranh sơ tán về phía đông, khung mạ vàng ở lại trên tường, cửa kính vỡ vì bom, tuyết lọt vào sàn gỗ ghép; phòng vẽ khái quát theo nội thất tân cổ điển Nga', look='trung_tinh')
def phong_tranh(b, canh='tuyet', khung=True, tranh=None):
    """Bức tường thẳng máy với một khung rỗng khổng lồ giữa hình (lòng khung trống cho hiệu ứng tranh hiện), cửa sổ vỡ bên trái, dãy cửa thông phòng hút sâu bên phải. Mark: 'cua_so', 'khung' giữa khung, 'giua', 'cua'.
    canh: 'tuyet' mùa đông phong tỏa | 'dem_trang' tháng 6 năm 1941 | 'hoa_binh' 1945 đã dọn; khung=False: chỉ còn vệt vuông sáng màu; tranh: màu lót tạm trong khung."""
    b.floor = 896
    for k, x in dict(cua_so=430, giua=820, khung=960, cua=1480).items():
        b.mark(k, x)
    tuyet = canh == 'tuyet'
    do = '#8f4a46' if canh != 'tuyet' else '#8a5552'
    KH = (610, 118, 700, 470)

    def sky(g):
        g.vgrad(-500, -300, 2920, 1200, {'tuyet': ['#8fa5bc', '#c9d8e4', '#eef3f6'], 'dem_trang': ['#8f9cc4', '#d6bcc4', '#f6dcb8'], 'hoa_binh': ['#9fc4dc', '#dcebee', '#fbf3dc']}[canh])
        c = mix('#7a8498', '#c9d4dc', .5)                                        # sông và nhà bờ bên kia
        for i in range(12):
            B(g, 40 + i * 48, 590 - (i * 37) % 40, 50, 120, shade(c, (i % 3) * .05))
        g.line([(330, 560), (330, 420)], 9, shade(c, .1))
        B(g, -500, 640, 1200, 260, '#dfe8ee' if tuyet else '#a8bccc')

    def wall(g):
        w = cut(R(-500, -300, 2920, 1190), R(230, 60, 260, 600), R(1530, 210, 300, 680))
        fill(g, w, [shade(do, .06), do, shade(do, -.16)], (0, -300), (0, 880))
        r = g.rng('nỉ tường')
        for x in range(-480, 2420, 74):                                          # vân lụa treo tường
            for y in range(-20, 640, 92):
                if not (230 < x + 20 < 500 or 1510 < x < 1840):
                    g.curve([(x, y), (x + 14, y + 20), (x, y + 44), (x - 14, y + 20), (x, y)], 2, shade(do, .16), .5)
        for y, h, c in ((-90, 34, '#d9c89c'), (-56, 12, '#c9a24e'), (690, 16, '#d9c89c'), (706, 184, '#cfc2a4'), (868, 22, '#b8a888')):
            fill(g, cut(R(-500, y, 2920, h), R(230, 60, 260, 600), R(1530, 210, 300, 680)), [shade(c, .12), shade(c, -.14)])
        for x in range(-480, 2420, 190):                                         # ô pa nô chân tường
            if x + 160 < 1500 or x > 1850:
                g.c.drawPath(R(x + 12, 728, 164, 126), g.stroke_paint('#b09a68', 5, .8))
        # cửa sổ lớn bên trái: khung trắng, kính vỡ
        x, y, ww, hh = 230, 60, 260, 600
        for i in range(3):
            for j in range(5):
                vo = tuyet and (i, j) in ((0, 1), (1, 1), (1, 2), (2, 3), (0, 3))
                q = R(x + i * ww / 3, y + j * hh / 5, ww / 3, hh / 5)
                if not vo:
                    fill(g, q, [('#e4eef6', .30), ('#ffffff', .12)])
                else:
                    cx, cy = x + (i + .5) * ww / 3, y + (j + .5) * hh / 5
                    for k in range(7):
                        a = 2 * math.pi * k / 7 + r.uniform(-.2, .2)
                        a2 = a + .5
                        R0 = r.uniform(24, 36)
                        g.line([(cx + R0 * math.cos(a), cy + R0 * 1.3 * math.sin(a)), (cx + 60 * math.cos(a), cy + 78 * math.sin(a))], 2, '#ffffff', .8)
                    p = cut(q, L([(cx + r.uniform(20, 38) * math.cos(2 * math.pi * k / 9), cy + r.uniform(28, 52) * math.sin(2 * math.pi * k / 9)) for k in range(9)]))
                    fill(g, p, [('#f4f9fc', .55), ('#c9dcea', .35)])
        for i in range(4):
            B(g, x + i * ww / 3 - 6, y, 12, hh, '#efe8d8', k=.12)
        for j in range(6):
            B(g, x, y + j * hh / 5 - 6, ww, 12, '#efe8d8', k=.12)
        for a in ((x - 34, y - 40, 34, hh + 60), (x + ww, y - 40, 34, hh + 60), (x - 34, y - 46, ww + 68, 40), (x - 50, y + hh, ww + 100, 30)):
            B(g, *a, '#e6dcc6', k=.2)
        if tuyet:
            snow_line(g, [(x - 46, y + hh), (x + ww + 46, y + hh)], 34)
            fill(g, S([(x, y + hh), (x, y + hh - 74), (x + 90, y + hh - 40), (x + ww, y + hh - 16), (x + ww, y + hh)]), ['#ffffff', '#d3e0ea'])
        else:
            rem(g, 170, 262, 10, 690, '#b0903f' if canh == 'hoa_binh' else '#7a6a8a', 4, 'rèm trái', 8)
            rem(g, 462, 556, 10, 690, '#b0903f' if canh == 'hoa_binh' else '#7a6a8a', 4, 'rèm phải', 8)
        # khung cửa thông phòng: khung lồng khung
        X, Y, WW, HH = 1530, 210, 300, 680
        for i in range(5):
            k = .78 ** i
            cx, by = 1680 + i * 7, 890 - (1 - k) * 330
            w0, h0 = WW * k, HH * k
            col = [shade(do, .10 - i * .02), shade(do, -.12)] if i % 2 == 0 else ['#7d9a8c', '#58756a']
            if i:
                fill(g, R(cx - w0 / 2 - 60 * k, by - h0 - 60 * k, w0 + 120 * k, h0 + 60 * k), col)
            fill(g, R(cx - w0 / 2, by - h0, w0, h0), [('#46424c', 1.), ('#6d6668', 1.)] if i < 4 else ['#f4f4ea', '#dfe8ec'])
            for a in ((cx - w0 / 2 - 22 * k, by - h0 - 26 * k, 24 * k, h0 + 26 * k), (cx + w0 / 2 - 2 * k, by - h0 - 26 * k, 24 * k, h0 + 26 * k), (cx - w0 / 2 - 34 * k, by - h0 - 44 * k, w0 + 68 * k, 34 * k)):
                B(g, *a, '#e6dcc6', k=.2)
            fill(g, L([(cx - w0 / 2, by), (cx + w0 / 2, by), (cx + w0 / 2 * .8, by - 34 * k), (cx - w0 / 2 * .8, by - 34 * k)]), '#b58a58')
        for x0 in (548, 1386, 1910):                                             # trụ ốp cẩm thạch
            B(g, x0 - 2, -60, 52, 750, '#dcd2bc', k=.12)
            for q in (10, 24, 38):
                g.line([(x0 + q, -10), (x0 + q, 640)], 3, '#b5a88c', .7)
            B(g, x0 - 14, -60, 76, 34, '#c9a24e', k=.3)
            B(g, x0 - 10, 646, 68, 44, '#cfc2a4', k=.2)

    def frames(g):
        kx, ky, kw, kh = KH
        if khung:
            soft(g, R(kx + 10, ky + 24, kw, kh), '#1c0c10', .5, 20)
            khung_vang(g, kx, ky, kw, kh, 54, trong=tranh or [shade(do, .22), shade(do, .06)])
            if not tranh:                                                        # lòng khung: mảng lụa chưa phai, thanh nẹp và dây treo
                for x in (kx + 60, kx + kw - 60):
                    E(g, x, ky + 74, 6, 6, '#d9c08a')
        else:
            fill(g, R(kx, ky, kw, kh), [shade(do, .24), shade(do, .10)])
        for x in (kx + 150, kx + kw - 150):
            g.line([(x, -56), (x, ky)], 4, '#d9c08a', .9)
        for x, y, w, h in ((-330, 170, 250, 320), (-60, 210, 200, 250), (1960, 190, 260, 330)):
            soft(g, R(x + 6, y + 14, w, h), '#1c0c10', .45, 12)
            khung_vang(g, x, y, w, h, 26, trong=[shade(do, .24), shade(do, .06)])
        if canh == 'dem_trang':
            nhuom(g, '#6d5a9a', .16)
        falloff(g, 520, 420, 1700, '#101830' if tuyet else '#2a1420', .34, .3)

    def floor(g):
        """Sàn gỗ ghép ô quả trám, bóng loáng; tuyết thổi vào theo vệt từ cửa sổ."""
        fill(g, R(-500, 850, 2920, 560), ['#b98c58', '#8a5f38'])
        F = Persp(960, 560, 896)
        S_ = F.depth(.86, 2.6, 7)
        for j in range(7):
            for i in range(-10, 11):
                X = i * 170 + (85 if j % 2 else 0)
                sm = (S_[j] * S_[j + 1]) ** .5
                q = [F(X, 0, S_[j]), F(X + 85, 0, sm), F(X, 0, S_[j + 1]), F(X - 85, 0, sm)]
                fill(g, L(q), [shade('#d2a468', .06), '#a87842'] if (i + j) % 2 else ['#94663a', '#7a5230'])
                g.line(q + q[:1], 1.6, '#4a2e1c', .5)
        fill(g, L([(180, 850), (560, 850), (980, 1100), (330, 1100)]), [('#eaf4ff', .40), ('#eaf4ff', .0)], (0, 850), (0, 1100))
        if tuyet:
            tuyet_san(g, 330, 872, 330, 30, key='tuyết 1')
            tuyet_san(g, 700, 1010, 380, 40, key='tuyết 2')
            tuyet_san(g, 1560, 980, 300, 22, key='tuyết 3', a=.8)
            r = g.rng('mảnh kính')
            for _ in range(26):
                x, y = r.uniform(180, 700), r.uniform(868, 990)
                fill(g, L([(x, y), (x + r.uniform(8, 26), y - 7), (x + r.uniform(14, 34), y + 5)]), ['#f4fbff', '#9fc0d6'], a=.9)
        fade_top(g, 850, 862)

    def alive(g):
        if tuyet:                                                                # tuyết bay chéo từ ô kính vỡ vào phòng
            r = g.rng('tuyết lọt')
            for i in range(46):
                u = (g.t * r.uniform(.07, .12) + r.random()) % 1.
                x = 380 + 760 * u + 18 * math.sin(g.t * 1.3 + i)
                y = r.uniform(180, 520) + 480 * u ** 1.4
                E(g, x, min(y, 940), 3.6, 3.6, '#ffffff', .95 * math.sin(math.pi * min(1., u * 1.05)))
        else:
            bui(g, 240, 900, 120, 860, 34, '#fff4d8', .7)
        shaft(g, [(250, 80), (480, 80), (1010, 1010), (420, 1010)], '#dcecff' if tuyet else '#ffe9c0', .20 + .02 * math.sin(g.t * .5), 26)

    b.layer(.10, sky, live=True)
    b.layer(.86, wall)
    b.layer(.88, frames)
    b.layer(1., floor)
    b.layer(.97, tu_sang(alive), live=True)
    b.light(360, 340, 760, '#e4f0ff' if tuyet else '#ffe6bc', .34, depth=.86)


# ================================================================ HC-BG-090
@asset('HC-BG-090', 'Hầm trú ẩn vòm gạch, giường san sát, đèn dầu', era='WW2', basis='hầm trú ẩn dưới các tòa nhà Hermitage, mùa đông 1941 tới 1942: tầng hầm vòm gạch chịu lực, nhân viên và gia đình ngủ san sát, đèn dầu và nến vì mất điện; vẽ khái quát', look='trung_tinh')
def ham_vom(b, nguoi=True, den=True, tranh_thu=False):
    """Nhìn thẳng dọc lòng vòm gạch, các vành vòm lồng nhau hút về một ngọn đèn cuối hầm; giường hai bên, lối đi giữa. Mark: 'giuong_trai', 'loi' giữa lối, 'giuong_phai'.
    nguoi: người ngủ trên giường; den: đèn trên cột gần; tranh_thu: vài khung bọc vải dựng vách."""
    b.floor = 896
    for k, x in dict(giuong_trai=560, loi=960, giuong_phai=1360).items():
        b.mark(k, x)
    P = Persp(985, 520, 896)
    RR, Y0 = 560, 190

    def vault(g):
        fill(g, R(-500, -300, 2920, 1190), '#5a3a2c')
        vom_gach(g, P, RR, Y0, .20, 2.9, '#b0704e', mach=40)
        fill(g, L([P(-RR, 0, .20), P(RR, 0, .20), P(RR, 0, 2.3), P(-RR, 0, 2.3)]), ['#7a5a44', '#94745a'])
        pts = [(-RR, 0), (-RR, Y0)] + [(-RR * math.cos(math.pi * i / 16), Y0 + RR * math.sin(math.pi * i / 16)) for i in range(17)] + [(RR, 0)]
        fill(g, L([P(X, Y, .20) for X, Y in pts]), ['#6d4a38', '#8a6048'])        # tường cuối
        a = P(0, 0, .20)
        cua_vom(g, a[0], a[1], 40, 76, '#5a3c2e', '#2a1c18')
        for s in (.27, .40, .62, 1.0):                                            # vành vòm nổi bằng đá sáng
            o = [P(X * 1.0, Y, s) for X, Y in pts]
            i_ = [P(X * .90, Y if Y <= Y0 else Y0 + (Y - Y0) * .90, s) for X, Y in pts]
            ring = L(o + i_[::-1])
            k = clamp(.30 - s * .32)
            fill(g, ring, [shade('#c98c66', .10 - k), shade('#7a4c38', -.05)], (0, o[8][1]), (0, o[0][1]))
            r = g.rng(f'vành{s}')
            for j in range(len(o) - 1):
                for q in (0, .5):
                    g.line([(lerp(o[j][0], o[j + 1][0], q), lerp(o[j][1], o[j + 1][1], q)), (lerp(i_[j][0], i_[j + 1][0], q), lerp(i_[j][1], i_[j + 1][1], q))], max(1.2, 3.4 * s), '#4a2c20', .7)
            g.line(i_, max(1.4, 4 * s), '#ffce94', .28)
        falloff(g, 985, 500, 1250, '#140a0c', .62, .12)

    def beds(g):
        """Giường sắt và phản gỗ xếp san sát hai bên, xa tới gần."""
        ch = ('#7a8494', '#8f6a50', '#6d7f6a', '#a58a68', '#7d6478', '#5f7484')
        for n, s in enumerate((.26, .34, .45, .60, .80)):
            for sg in (-1, 1):
                x0, x1 = sorted((P(sg * 215, 0, s)[0], P(sg * (RR - 40), 0, s)[0]))
                y = P(0, 0, s)[1]
                w = x1 - x0
                soft(g, R(x0, y - 8 * s, w, 16 * s), '#1a0e0c', .5, 6)
                for x in (x0 + 8 * s, x1 - 8 * s):
                    B(g, x - 6 * s, y - 96 * s, 12 * s, 96 * s, '#3e4448', k=.3)
                B(g, x0, y - 62 * s, w, 16 * s, '#4a5054', k=.3)
                c = ch[(n * 2 + (sg > 0)) % 6]
                fill(g, L([(x0 + 4 * s, y - 62 * s), (x0 + 10 * s, y - 86 * s), (x1 - 10 * s, y - 86 * s), (x1 - 4 * s, y - 62 * s)]), ['#d9cfb8', '#a89a80'])
                if nguoi and (n + (sg > 0)) % 4:
                    nguoi_nam(g, (x0 + x1) / 2, y - 80 * s, w * .82, c, sg, key=f'{n}{sg}')
                else:
                    fill(g, S([(x0 + w * .1, y - 80 * s), (x0 + w * .2, y - 104 * s), (x0 + w * .8, y - 100 * s), (x0 + w * .92, y - 78 * s)]), [shade(c, .1), shade(c, -.25)])
        if tranh_thu:
            for i in range(3):
                with g.at(300 + i * 40, 880, rot=-8 + i * 3):
                    B(g, -70, -230, 140, 230, '#c9b48c', k=.2)
                    g.line([(-70, -120), (70, -110)], 6, '#7a6040')
        falloff(g, 985, 640, 1000, '#140a0c', .5, .2)

    def front(g):
        """Hai trụ gần có đèn dầu treo, một rương và ấm nước."""
        for x, f in ((250, 1), (1720, -1)):
            B(g, x - 60, -300, 120, 1190, '#a5694a', k=.2)
            bricks(g, x - 60, x + 60, -300, 888, '#a5694a', 40, 18, f'trụ hầm{x}')
            B(g, x - 74, 230, 148, 34, '#c98c66', k=.3)
            g.line([(x + f * 60, 330), (x + f * 108, 322)], 8, '#3a3230')
            den_bao(g, x + f * 106, 448, 1.2, treo=118)
        hom(g, 1830, 890, 240, 120, '#6d4c34')
        falloff(g, 985, 460, 1250, '#140a0c', .40, .2)

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#94745a', '#6d523e'])
        lat_da(g, Persp(985, 520, 896), -1700, 1700, .87, 2.6, '#94785e', 170, 8, 'lát hầm')
        fill(g, L([(840, 850), (1130, 850), (1330, 1400), (620, 1400)]), [('#ffcf94', .20), ('#ffcf94', .04)])
        falloff(g, 985, 900, 1200, '#140a0c', .55, .2, .6)
        fade_top(g, 850, 866)

    def lamps(g):
        p = P(0, 330, .27)
        g.line([P(0, Y0 + RR, .27), p], 2, '#3a3230')
        g.glow(p[0], p[1], 210, '#ffc070', .9, core=.12)
        E(g, p[0], p[1], 7, 9, '#fff0c4')
        for s, sg in ((.40, -1), (.62, 1)):
            x, y = P(sg * 380, 300, s)
            flame(g, x, y, 34 * s, phase=sg)
            g.glow(x, y - 10, 130 * s + 40, '#ffb45e', .6)
        if den:
            for x in (356, 1614):
                ngon(g, x, 416, 26, 90)
                g.glow(x, 410, 380, '#ffb45e', .30)

    def near(g):
        fill(g, S([(-520, 1420), (-520, 1040), (-200, 1010), (120, 1060), (240, 1180), (260, 1420)]), [truoc('#8a7a68'), truoc('#5a4c40')])

    b.layer(.80, vault)
    b.layer(.86, beds)
    b.layer(.95, front)
    b.layer(1., floor)
    b.layer(.86, tu_sang(lamps), live=True)
    b.layer(1.6, near, blur=12)
    b.light(990, 470, 620, '#ffc070', .42, flicker=.05, depth=.8)


# ================================================================ HC-BG-091
@asset('HC-BG-091', 'Nhà thể dục trường học thành xưởng giấy, cửa sổ bịt kín', era='WW2', basis='trường nữ sinh trên đảo Shikoku, mùa thu 1944 tới đầu 1945: nhà thể dục gỗ thành xưởng dán giấy washi khổ lớn, cửa sổ bịt ván và rèm đen để giữ kín; ván phơi giấy, thùng hồ khoai konnyaku; không vẽ sản phẩm quân sự hoàn chỉnh', look='trung_tinh')
def nha_the_duc(b, bit=True, giay=True, gio='ngay'):
    """Gian nhà gỗ cao nhìn dọc, kèo gỗ vòm trên đầu, hai hàng cửa sổ cao bịt ván chỉ lọt khe sáng, những tấm giấy trắng khổng lồ dựng trên ván phơi. Mark: 'ban_trai', 'giua', 'ban_phai', 'san_khau' trước bục cuối phòng.
    bit=False: tháo ván, nắng tràn xuống sàn; giay: giấy trên ván phơi và bàn; gio: 'ngay' | 'dem' (đèn treo)."""
    b.floor = 896
    for k, x in dict(ban_trai=560, giua=930, san_khau=1080, ban_phai=1400).items():
        b.mark(k, x)
    P = Persp(1120, 470, 896)
    X0, X1, H, SB = -860, 620, 640, .30
    mo = not bit

    def room(g):
        fill(g, R(-1500, -1200, 5000, 2400), ['#33261c', '#4a3828'], (0, -500), (0, 500))                # mái kín tới tận ngoài khung khi máy lùi
        N = (X0 + X1) / 2
        for X, k in ((X0, .10), (X1, -.04)):                                     # hai mái dốc lợp ván, đòn tay chạy dọc
            fill(g, L([P(X, H, SB), P(N, H + 210, SB), P(N, H + 210, 5.), P(X, H, 5.)]), [shade('#7d6242', k - .04), shade('#5a4430', k)], (0, 330), (0, -700))
            for u in (.17, .34, .51, .68, .85):
                a = (lerp(X, N, u), H + 210 * u)
                g.line([P(*a, SB), P(*a, 5.)], 5, '#3f2e20', .55)
        phong(g, P, X0, X1, H, SB, ('#a58860', '#8f7450'), ('#a87c4c', '#c9985c'), None, 5., trai='#a08458', phai='#94784f')
        van_san(g, P, X0, X1, SB, 2.2, 74, '#5e3f24', .5)
        for c, X in (('#f4f0e2', -420), ('#f4f0e2', 200)):                       # vạch sân bóng còn trên sàn
            g.line([P(X, 0, SB), P(X, 0, 2.2)], 7, c, .55)
        g.line([P(-420, 0, .42), P(200, 0, .42)], 4, '#f4f0e2', .55)
        a, d = P(-330, 0, SB), P(230, 330, SB)                                   # bục sân khấu nhà trường
        B(g, a[0], a[1] - 34, d[0] - a[0], 34, '#7a5836')
        rem(g, a[0], d[0], d[1], a[1] - 34, '#5f4a6a', 12, 'phông bục', 3)
        B(g, a[0] - 8, d[1] - 16, d[0] - a[0] + 16, 18, '#6d4e32')
        for X in (X0, X1):                                                       # cột và cửa sổ cao hai bên
            ss = P.depth(SB, 1.8, 9)
            for i in range(9):
                s0, s1 = ss[i] * 1.02, ss[i + 1] * .965
                q = o_vach(P, X, s0, s1, 210, 520)
                if mo or i == 3:
                    cua_vach(g, P, X, s0, s1, 210, 520, '#e6d9bc', ['#fffbe8', '#dcecf0'], (3, 4), 7)
                    if i == 3 and not mo:
                        fill(g, L(o_vach(P, X, s0, s1, 210, 470)), '#5a452e')
                else:
                    fill(g, L(q), ['#4a3826', '#3a2c1e'])
                    zz = P.depth(s0, s1, 4)
                    for k in range(4):                                           # ván bịt so le, khe sáng
                        fill(g, L(o_vach(P, X, zz[k] * 1.004, zz[k + 1] * .996, 200 + (k % 2) * 8, 530 - (k % 3) * 9)), [shade('#8f7048', .06 * (k % 2)), shade('#6d5234', -.1)])
                    for k in (1, 2, 3):
                        g.line([P(X, 214, zz[k]), P(X, 512, zz[k])], 2.6 * s1, '#fff2c4', .85)
                    for Y in (270, 440):
                        g.line([P(X, Y, s0), P(X, Y + 16, s1)], 15 * s1, '#5e4730')
                g.line([P(X, 0, ss[i]), P(X, H, ss[i])], 24 * ss[i], '#6d5034')
            for Y in range(20, 200, 30):
                g.line([P(X, Y, SB), P(X, Y, 2.2)], 2.4, '#5e4326', .5)
        # kèo gỗ: thanh ngang, thanh chống, hai mái
        for s in P.depth(SB, 1.4, 6):
            for p, q in (((X0, H), (X1, H)), ((X0, H), (N, H + 210)), ((N, H + 210), (X1, H)), ((N, H), (N, H + 210)), ((N - 330, H), (N - 190, H + 130)), ((N + 330, H), (N + 190, H + 130))):
                timber(g, [P(*p, s), P(*q, s)], 26 * s, c=shade('#7a5a3a', -.12 + .12 * s), grain=0)
        falloff(g, 1090, 560, 1500, '#160e0c', .5 if bit else .2, .25)

    def boards(g):
        """Ván phơi dựng nghiêng thành hàng, giấy trắng căng trên ván; bàn dán giấy dài."""
        for n, s in enumerate((.42, .56, .76)):
            for sg, X in ((-1, -700), (1, 440)):
                for k in range(2):
                    x, y = P(X + k * 150 * (1 if sg < 0 else -1), 0, s * (1 + k * .06))
                    w, h = 150 * s, 380 * s
                    with g.at(x, y, rot=-4 * sg):
                        B(g, -w * .5, -h, w, h, '#8a6844', k=.25)
                        for z in (.34, .66):                                     # nẹp ván phơi
                            g.line([(-w * .5, -h * z), (w * .5, -h * z)], 4 * s, '#5e4328', .8)
                        if giay:                                                 # ba tờ washi ướt áp so le, mép dưới bong cong
                            for z in range(3):
                                y0, dx = -h * (.965 - z * .318), w * (.05, -.04, .03)[(z + n + k) % 3]
                                a, d, y1 = -w * .41 + dx, w * .41 + dx, y0 + h * .27
                                v = (z + n + k) % 3
                                fill(g, L([(a, y0), (d, y0 + 2 * s), (d, y1 - (h * .07 if v == 0 else 0)), (d - w * (.26 if v == 0 else .02), y1), (a + w * (.22 if v == 1 else .02), y1 + 2 * s), (a, y1 - (h * .06 if v == 1 else 0))]), ['#fffdf4', '#ddd3bc'])
                                if v < 2:                                        # góc giấy cuộn lại
                                    q = [(d, y1 - h * .07), (d - w * .26, y1), (d - w * .20, y1 - h * .075)] if v == 0 else [(a, y1 - h * .06), (a + w * .22, y1 + 2 * s), (a + w * .17, y1 - h * .065)]
                                    fill(g, L(q), ['#c9bc9c', '#e9dfc8'])
            for sg in (-1, 1):
                x0, x1 = sorted((P(-330 if sg < 0 else 40, 0, s)[0], P(-120 if sg < 0 else 240, 0, s)[0]))
                y = P(0, 0, s * 1.05)[1]
                ban(g, x0, y, x1 - x0, 118 * s, '#8a6844', 12 * s, 10 * s, 0, 10 * s)
                if giay:
                    fill(g, L([(x0 + 4, y - 122 * s), (x1 - 4, y - 122 * s), (x1 + 8 * s, y - 104 * s), (x1 + 4 * s, y - 66 * s), (x1 - 20 * s, y - 100 * s), (x0 - 4, y - 104 * s)]), ['#fffef6', '#cfc6b0'])
        falloff(g, 1090, 620, 1300, '#160e0c', .32 if bit else .1, .25)

    def front(g):
        """Tấm giấy lớn treo sào bên trái, bàn dán bên phải với chậu hồ và chổi."""
        c = '#8a6844'
        timber(g, [(90, 896), (90, 236)], 22, c=c)
        timber(g, [(486, 896), (486, 236)], 22, c=c)
        timber(g, [(50, 250), (526, 250)], 20, c=c)
        if giay:
            p = S([(112, 262), (290, 266), (464, 262), (470, 520), (460, 806), (300, 812), (108, 804), (104, 520)])
            fill(g, p, ['#fffdf2', '#ece4d0', '#d3c8b0'])
            tex(g, p, 'min', 1.2, .3)
            r = g.rng('sợi washi')
            for _ in range(46):
                x, y = r.uniform(120, 440), r.uniform(280, 780)
                g.curve([(x, y), (x + 14, y + r.uniform(-12, 12)), (x + 30, y + r.uniform(-16, 16))], 1.6, '#bfb294', .6)
            for y in (450, 632):
                g.line([(108, y), (466, y)], 3, '#bfb294', .7)
        ban(g, 1520, 890, 620, 178, '#94704a', 24, 16, 0, 20)
        if giay:
            fill(g, S([(1540, 706), (1800, 700), (2130, 706), (2150, 770), (2090, 830), (2040, 762), (1700, 728), (1546, 722)]), ['#fffef6', '#cfc6b0'])
        fill(g, S([(1560, 706), (1552, 664), (1650, 664), (1640, 706)]), ['#6d8088', '#3f4e56'])
        E(g, 1601, 664, 49, 9, '#e9e2cc')
        g.line([(1630, 664), (1676, 596)], 8, '#a57f4a')
        falloff(g, 1090, 600, 1500, '#160e0c', .26 if bit else .08, .3)

    def floor(g):
        floor_planks(g, 850, 1400, 1120, 470, '#c08e56', 120, key='sàn thể dục')
        F = Persp(1120, 470, 896)
        for X in (-420, 200):
            g.line([F(X, 0, .88), F(X, 0, 2.4)], 13, '#f4f0e2', .5)
        if mo:
            for i in range(5):
                x = 240 + i * 330
                fill(g, L([(x, 852), (x + 170, 852), (x + 60, 1100), (x - 170, 1100)]), [('#fff4cc', .75), ('#fff4cc', .15)])
        else:
            falloff(g, 1040, 900, 1300, '#160e0c', .5, .25, .5)
            for x in (380, 700, 1230, 1500):
                g.line([(x, 856), (x - 90, 1060)], 9, '#fff0bc', .5)
        fade_top(g, 850, 864)

    def light_(g):
        if mo:
            for i in range(4):
                x = 420 + i * 300
                shaft(g, [(x - 150, 150), (x, 150), (x + 230, 960), (x - 40, 960)], '#fff4cc', .22 + .02 * math.sin(g.t * .5 + i), 24)
        else:
            for i, (x, y) in enumerate(((330, 180), (520, 250), (1590, 210), (1450, 280))):
                sx = 1 if x < 960 else -1
                shaft(g, [(x, y), (x + 5, y), (x + sx * 300 + 24, 930), (x + sx * 300 - 24, 930)], '#fff0bc', .34 + .03 * math.sin(g.t * .7 + i), 5)
        bui(g, 300, 1650, 180, 860, 46, '#fff6d8', .8)
        if gio == 'dem' or bit:
            for X, s in ((-120, .5), (-120, .9)):
                x, y = P(X, 420, s)
                quang_den(g, x, y, s, '#ffd08a', .55)

    def lampbody(g):
        for X, s in ((-120, .5), (-120, .9)):
            x, y = P(X, 420, s)
            den_treo(g, x, P(X, 900, s)[1], y, s)

    b.layer(.80, room)
    b.layer(.84, boards)
    b.layer(.86, lampbody)
    b.layer(.96, front)
    b.layer(1., floor)
    b.layer(.90, tu_sang(light_), live=True)
    if mo:
        b.light(700, 200, 1100, '#fff4cc', .30, depth=.8)
    else:
        b.light(1000, 420, 760, '#ffd08a', .34, depth=.86)


# ================================================================ HC-BG-092
@asset('HC-BG-092', 'Đồng cỏ miền tây nước Mỹ mùa xuân, hàng rào gỗ', era='WW2', basis='đồng cỏ chân núi miền tây nước Mỹ, tháng 5 năm 1945: rào gỗ xẻ xếp chéo, nhà trang trại ván trắng và kho cỏ đỏ, thông và núi còn tuyết; mảnh giấy lớn nằm im trong cỏ, không vẽ vật nổ', look='cq_ngay_gio')
def dong_co(b, giay=True, gio='sang', hoa=True):
    """Đồi cỏ thoải nghiêng sang trái, rào gỗ xẻ chạy chéo chia khung từ gần bên phải ra xa bên trái, tảng giấy trắng to nằm lưng chừng dốc. Mark: 'rao' cạnh rào, 'giua', 'giay' cách mảnh giấy vài bước.
    giay: mảnh giấy trắng trong cỏ; gio: 'sang' | 'chieu'; hoa: hoa dại nở."""
    b.floor = 896
    for k, x in dict(giay=600, giua=960, rao=1330).items():
        b.mark(k, x)
    chieu = gio == 'chieu'
    KT = '#dbe6e6' if not chieu else '#ecc9a5'

    def sky(g):
        troi(g, 'ngay' if not chieu else 'chieu', 560, 0, 0)
        for i, (x, y, w, h) in enumerate(((1450, 170, 620, 200), (520, 100, 420, 130), (1000, 300, 280, 80))):
            may_dun(g, x, y, w, h, '#ffffff' if not chieu else '#ffe2c0', '#bccbd6' if not chieu else '#c98f8a', f'tây{i}', .92)
        p = nui(g, 566, 330, mix('#6d86a5', KT, .35), 'núi tuyết', .0032, mix('#8fa5ac', KT, .5), 905, gai=.28)
        suon(g, p, mix('#5a7396', KT, .3), mix('#a5b9c4', KT, .3), 'sườn tây', 150, .55)
        tuyet_dinh(g, p, 150)
        nui(g, 610, 120, mix('#55705c', KT, .32), 'đồi thông', .006, mix('#6d8a64', KT, .3), 905)
        r = g.rng('thông xa tây')
        for i in range(70):
            x = -480 + i * 42 + r.uniform(-14, 14)
            thong(g, x, 622 + 18 * math.sin(x * .004), r.uniform(50, 96), mix('#3f5f4c', KT, .22), f'tx{i}', tang=5)
        fill(g, R(-500, 616, 2920, 300), mix('#8fae5c', KT, .15))

    def hill(g):
        """Đồi cỏ xa, nhà trang trại trắng, kho đỏ, lối xe."""
        fill(g, S([(-520, 700), (0, 668), (520, 640), (1100, 622), (1700, 634), (2440, 660), (2440, 910), (-520, 910)]), ['#a5c06a', '#86a550'])
        for i in range(9):
            soft(g, O(-300 + i * 330, 700 + (i % 3) * 40, 240, 12), '#6d8f42', .3, 10)
        x, y = 1490, 636                                                          # kho cỏ
        fill(g, L([(x, y), (x, y - 70), (x + 60, y - 118), (x + 120, y - 70), (x + 120, y)]), ['#b5503e', '#8f3a30'])
        fill(g, L([(x + 120, y), (x + 120, y - 70), (x + 250, y - 74), (x + 250, y)]), ['#8f3a30', '#7a322a'])
        fill(g, L([(x + 60, y - 122), (x + 190, y - 126), (x + 262, y - 70), (x + 122, y - 66)]), ['#8a8f94', '#6d747a'])
        B(g, x + 38, y - 46, 44, 46, '#6d2c24')
        g.line([(x + 38, y - 46), (x + 82, y)], 3, '#e6dcc6')
        g.line([(x + 82, y - 46), (x + 38, y)], 3, '#e6dcc6')
        x = 1290                                                                 # nhà ván trắng
        B(g, x, y - 58, 130, 60, '#f6f2e6', k=.12)
        fill(g, L([(x - 12, y - 56), (x + 20, y - 96), (x + 112, y - 96), (x + 142, y - 56)]), ['#6d747a', '#565c64'])
        B(g, x + 92, y - 118, 14, 30, '#a5604a')
        for q in (14, 54, 98):
            B(g, x + q, y - 42, 18, 24, '#5f7684')
        for x_, h in ((1230, 150), (1250, 110), (1790, 160)):
            thong(g, x_, 644, h, '#3f5f4c', f'nhà{x_}', tang=6)
        if chieu:
            nhuom(g, '#c96a3a', .12)

    def fence(g):
        """Rào gỗ xẻ xếp chữ chi thấp dần về xa, đi chéo khung."""
        pts = []
        n = 13
        for i in range(n + 1):
            u = i / n
            s = 1.25 * (1 - u) ** 1.5 + .16
            pts.append((lerp(1960, 300, u ** .62) + (34 if i % 2 else -34) * s, lerp(905, 668, u ** .55), s))
        for i in range(n - 1, -1, -1):
            (x0, y0, s0), (x1, y1, s1) = pts[i], pts[i + 1]
            for j in range(5):
                k = 32 * j + 14 + (8 if i % 2 else 0)
                c = shade('#a58f6d', -.10 + .05 * ((i + j) % 4))
                timber(g, [(x0 + 22 * s0, y0 - k * s0), (x1 - 14 * s1, y1 - k * s1)], 19 * s0, 19 * s1, c=c, grain=1 if s0 > .5 else 0)
            for k in (-1, 1):
                timber(g, [(x0 + k * 34 * s0, y0 + 4), (x0 - k * 20 * s0, y0 - 196 * s0)], 15 * s0, c='#8a7454', grain=0)
        soft(g, L([(p[0], p[1] + 5) for p in pts] + [(p[0] - 60 * p[2], p[1] + 16 * p[2]) for p in pts[::-1]]), '#3a4a24', .35, 6)

    def meadow(g):
        fill(g, S([(-520, 838), (200, 858), (900, 868), (1500, 860), (2440, 846), (2460, 1420), (-520, 1420)]), ['#94b252', '#7a9a40', '#55702e'], (0, 850), (0, 1300))
        r = g.rng('cỏ đồng')
        for _ in range(760):
            x, y = r.uniform(-490, 2410), 862 + 430 * r.random() ** 1.5
            if 690 < x < 1250 and y < 905:
                continue
            k = lerp(.6, 1.7, (y - 862) / 430)
            c = shade('#86a848', r.uniform(-.28, .26))
            for q in (-1, 0, 1):
                g.curve([(x, y), (x + q * 5 * k + 3, y - 15 * k), (x + q * 14 * k + 8, y - 30 * k)], 3.2 * k, c, .95)
        if hoa:
            for _ in range(170):
                x, y = r.uniform(-490, 2410), 880 + 400 * r.random() ** 1.2
                k = lerp(.7, 1.7, (y - 880) / 400)
                c = r.choice(('#f4d04a', '#f6f2e6', '#8f7ac4', '#e08a4a', '#f4d04a'))
                g.line([(x, y), (x + 3, y - 26 * k)], 2.2 * k, '#5f7a34')
                for q in range(5):
                    E(g, x + 3 + 5 * k * math.cos(q * 1.257), y - 26 * k + 4 * k * math.sin(q * 1.257), 3.6 * k, 2.8 * k, c)
                E(g, x + 3, y - 26 * k, 2.4 * k, 2 * k, '#a5742c')
        fade_top(g, 842, 868)
        if chieu:
            nhuom(g, '#c96a3a', .10)

    def paper(g):
        """Tấm giấy dán lớn xẹp trong cỏ, vài sợi dây; không có gì khác."""
        if not giay:
            return
        x, y = 270, 846
        soft(g, O(x, y + 10, 270, 16), '#2c3a18', .45, 8)
        # mặt giấy gãy nếp: mỗi mảng một sắc trắng
        T_ = [(-262, 6), (-214, -34), (-138, -22), (-96, -70), (-30, -40), (34, -86), (92, -44), (150, -60), (206, -18), (262, 4)]
        D = [(-250, 14), (-180, 8), (-120, 16), (-60, 6), (-10, 18), (60, 8), (110, 18), (170, 8), (210, 16), (262, 8)]
        for i in range(9):
            q = [(x + a, y + d_) for a, d_ in (T_[i], T_[i + 1], D[i + 1], D[i])]
            m = (x + (T_[i][0] + T_[i + 1][0] + D[i][0]) / 3, y + (T_[i][1] + T_[i + 1][1] + D[i][1]) / 3)
            g.poly(q, '#ffffff', outline=False, shade_k=0)
            fill(g, L([q[0], q[1], m]), '#ffffff')
            fill(g, L([q[1], q[2], m]), ('#dde4ea', '#f4f6f6')[i % 2])
            fill(g, L([q[2], q[3], m]), ('#eef0ee', '#cfd8e0')[i % 2])
        g.line([(x + p_[0], y + p_[1]) for p_ in T_], 3, '#ffffff')
        for i in (1, 3, 5, 7):                                                   # mép dán giữa các múi
            g.line([(x + T_[i][0], y + T_[i][1]), (x + D[i][0], y + D[i][1])], 2, '#a5b0b8', .8)
        for k in range(3):
            g.curve([(x + 200, y - 10 + k * 5), (x + 290, y + 8 + k * 8), (x + 380, y - 2 + k * 9), (x + 450, y + 16 + k * 5)], 3, '#d9cfb8')
        grass(g, x - 250, x + 250, y + 22, 40, '#7a9a40', 'cỏ quanh giấy', 60, w=3.4)

    def wind(g):
        for i in range(3):                                                       # bóng mây trôi trên cỏ
            x = (g.t * 26 + i * 1000) % 3200 - 600
            g.glow(x, 720, 460, '#4f6d2c', .30, sy=.14)
        r = g.rng('bướm')
        for i in range(3):
            t = g.t * .6 + i * 2.1
            x, y = 420 + 420 * i + 60 * math.sin(t), 780 + 34 * math.sin(t * 1.7 + i)
            w = 8 * abs(math.sin(g.t * 9 + i))
            for s in (-1, 1):
                E(g, x + s * w * .6, y, w * .7 + 1.5, 8, ('#fff4c4', '#f6f2e6', '#f0b45a')[i])

    def near(g):
        r = g.rng('cỏ gần tây')
        for i in range(26):
            x = -480 + i * 34 if i < 13 else 1720 + (i - 13) * 52
            g.curve([(x, 1420), (x + r.uniform(-20, 30), 1250), (x + r.uniform(-60, 100), 1420 - r.uniform(240, 400))], 11, truoc('#6d8a3c'))

    b.layer(.05, dan_kho(sky, y1=910), live=True)
    b.layer(.34, hill)
    b.layer(.70, fence)
    b.layer(.72, wind, live=True)
    b.layer(.97, paper)
    b.layer(1., meadow)
    b.layer(1.6, near, blur=11)
    b.light(300, 100, 1100, '#fff6d4' if not chieu else '#ffc484', .24, depth=.06)


# ================================================================ HC-BG-093
@asset('HC-BG-093', 'Nhà gỗ Shikoku thập niên 1980, hiên và chậu cây', era='WW2', basis='nhà gỗ thị trấn trên đảo Shikoku, 1985 tới 1987: hiên engawa bậc đá, cửa giấy shoji và cửa kính lùa, mái ngói xám, máng nước, cây hồng sai quả mùa thu, chậu cây và sào phơi', look='med_lang_chieu')
def nha_hien(b, mua='thu', gio='chieu', mo_cua=True):
    """Nhìn từ sân vào mặt nhà: mái ngói thấp che ngang nửa trên, hiên gỗ dài ngang thắt lưng, gian phòng chiếu sáng ấm bên trong. Mark: 'bac_da' trước bậc đá, 'giua', 'cay_hong' dưới cây.
    mua: 'thu' hồng chín | 'xuan' | 'dong'; gio: 'sang' | 'chieu' | 'dem'; mo_cua: kéo mở hai cánh giữa thấy phòng trong."""
    b.floor = 896
    for k, x in dict(bac_da=720, giua=1000, cay_hong=1420).items():
        b.mark(k, x)
    dem = gio == 'dem'

    def sky(g):
        troi(g, {'sang': 'sang', 'chieu': 'hoang', 'dem': 'dem'}[gio], 520, 90, 2)
        nui(g, 420, 170, '#8a8fa0' if not dem else '#22305c', 'đồi quýt', .005, '#a5988c' if not dem else '#1c2848', 905)

    def house(g):
        """Tường, cột, cửa lùa, phòng trong, hiên."""
        xs = (170, 440, 710, 980, 1250, 1520)
        fill(g, R(-120, 190, 1750, 520), ['#6d4e38', '#8a664a'])                  # trong nhà tối ấm
        fill(g, R(440, 220, 810, 480), ['#f0d8a4', '#e6c084'] if not dem else ['#ffdf9c', '#f0b866'])
        if mo_cua:                                                               # phòng trong: tường, hốc tokonoma, bàn thấp
            B(g, 470, 236, 240, 330, '#d9b888', k=.1)
            B(g, 520, 260, 80, 260, '#f4ecd8', k=.05)
            g.curve([(560, 300), (546, 380), (570, 440)], 5, '#5a5a56', .8)
            g.curve([(566, 330), (584, 360), (580, 400)], 4, '#5a5a56', .6)
            B(g, 470, 540, 240, 24, '#6d4a32')
            fill(g, O(648, 526, 22, 26), ['#6d8a94', '#3f5a66'])
            B(g, 980, 300, 220, 400, '#a57f56', k=.15)                           # tủ gỗ và máy thu thanh
            for y in (390, 480, 570):
                g.line([(980, y), (1200, y)], 4, '#6d4a30')
                E(g, 1090, y + 40, 6, 6, '#3a2a20')
            B(g, 1010, 252, 130, 50, '#7a4a34', r=6)
            fill(g, O(1044, 277, 18, 18), ['#d9b888', '#8a664a'])
            fill(g, L([(720, 690), (980, 690), (960, 640), (740, 640)]), ['#7a4e32', '#5a3826'])
            B(g, 742, 628, 216, 14, '#8a5a3a', k=.2)
            fill(g, L([(812, 628), (816, 600), (846, 600), (850, 628)]), ['#8fa5a0', '#5a7470'])
            fill(g, R(440, 676, 810, 30), ['#c9b878', '#b5a262'])
        for i, x in enumerate(xs[:-1]):                                          # cánh giấy và cánh kính
            if mo_cua and i in (1, 2, 3):
                continue
            fill(g, R(x, 220, 270, 480), ['#fbf2dc', '#e0ceaa'] if not dem else ['#ffe2a8', '#f0c070'])
            for k in range(1, 4):
                g.line([(x + k * 67.5, 220), (x + k * 67.5, 560)], 5, '#8a6244')
            for k in range(1, 6):
                g.line([(x, 220 + k * 68), (x + 270, 220 + k * 68)], 5, '#8a6244')
            B(g, x, 562, 270, 138, '#94683f', k=.2)
            B(g, x, 214, 12, 490, '#6d482e')
            B(g, x + 258, 214, 12, 490, '#6d482e')
            soft(g, S([(x + 40, 330), (x + 120, 300), (x + 200, 350), (x + 150, 420), (x + 60, 400)]), '#a58a64', .32, 12)
        if mo_cua:                                                               # hai cánh dồn về hai bên
            for x in (440, 1190):
                fill(g, R(x, 220, 60, 480), ['#fbf2dc', '#e0ceaa'] if not dem else ['#ffe2a8', '#f0c070'])
                for k in range(1, 6):
                    g.line([(x, 220 + k * 68), (x + 60, 220 + k * 68)], 4, '#8a6244')
                B(g, x + 26, 220, 7, 480, '#8a6244')
        for x in (*xs, -100, 1610):
            post(g, x, 160, 712, 30, '#6d4a30', round_=False)
        B(g, -140, 176, 1800, 42, '#7a5236', k=.3)
        fill(g, R(1616, 190, 520, 520), ['#d9c9a8', '#b8a582'])                   # tường vữa hồi nhà
        fill(g, R(1616, 190, 900, 300), ['#d9c9a8', '#b8a582'])
        planks_v(g, 1616, 2430, 470, 850, 46, '#7a5a40', 'ốp ván')
        B(g, 1616, 850, 900, 44, '#a59c90', k=.25)
        if not dem:
            falloff(g, 860, 460, 1300, '#2a1420', .30, .35)

    def roof(g):
        mai_nhin_ngang(g, -260, 1760, -60, 176, 0, '#7a8088' if not dem else '#4a5a80', 'mái nhà gỗ', 7, 46)
        for i in range(44):                                                      # đầu ngói tròn dọc diềm
            fill(g, O(-250 + i * 46, 178, 17, 17), ['#a5abb2', '#5a6068'])
        g.line([(-260, 200), (1770, 200)], 15, '#8a9298')                        # máng nước
        g.line([(1650, 200), (1650, 760)], 11, '#8a9298')
        soft(g, R(-240, 206, 1980, 60), '#1c1016', .5, 16)

    def porch(g):
        B(g, -160, 700, 1840, 22, '#c08e5c', k=.15)                              # hiên gỗ bóng
        fill(g, R(-160, 676, 1840, 28), ['#d9aa74', '#b88450'])
        for x in range(-150, 1680, 62):
            g.line([(x, 678), (x, 702)], 2, '#7a5236', .6)
        g.line([(-160, 680), (1680, 680)], 3, '#ffe6b4', .7)
        fill(g, R(-160, 722, 1840, 168), ['#2a1c18', '#4a362a'])
        for x in range(-120, 1680, 270):
            B(g, x, 722, 26, 162, '#6d4a30', k=.3)
            B(g, x - 14, 868, 54, 22, '#a59c90', k=.2)
        fill(g, S([(520, 890), (516, 820), (560, 796), (860, 792), (906, 818), (910, 890)]), ['#b8b0a2', '#7a7268'])   # bậc đá
        for x in (640, 690):
            fill(g, O(x, 794, 18, 7), ['#a5543c', '#6d3426'])
        for i, (x, h, c, k) in enumerate(((60, 120, '#a5603f', 0), (170, 84, '#6d8086', 1), (260, 100, '#8a5a40', 2), (1130, 90, '#6d8086', 1), (1220, 124, '#a5603f', 2), (1310, 76, '#8a5a40', 0))):
            w = h * .62                                                          # hàng chậu cây trên đất
            contact(g, x, 890, w * .6, 7)
            fill(g, L([(x - w * .5, 890 - h * .62), (x + w * .5, 890 - h * .62), (x + w * .36, 890), (x - w * .36, 890)]), [shade(c, .16), shade(c, -.2)])
            B(g, x - w * .55, 890 - h * .70, w * 1.1, h * .12, shade(c, .1))
            if k == 0:
                foliage(g, x, 890 - h * 1.05, w * .8, h * .42, '#6d8a4a', f'chậu{i}', 50, 11)
                for q in range(7):
                    E(g, x - w * .5 + q * w * .17, 890 - h * (1.0 + .16 * (q % 3)), 7, 6, '#f0c040')
            elif k == 1:
                for q in range(9):
                    g.curve([(x, 890 - h * .68), (x + (q - 4) * 9, 890 - h * 1.3), (x + (q - 4) * 20, 890 - h * (1.5 - abs(q - 4) * .06))], 6, '#7a9a54')
            else:
                g.curve([(x, 890 - h * .68), (x + 8, 890 - h * 1.1), (x - 14, 890 - h * 1.35), (x + 16, 890 - h * 1.6)], 9, '#6d4e38')
                for q in ((-26, 1.32), (22, 1.62), (6, 1.12)):
                    foliage(g, x + q[0], 890 - h * q[1], 28, 16, '#4f7048', f'bon{i}{q}', 24, 8)
        g.line([(-200, 470), (150, 462)], 11, '#c9b06a')                          # sào phơi tre và khăn
        for i, c in enumerate(('#f4efe4', '#8fa5c4', '#e0a5a0')):
            vai_phoi(g, -120 + i * 92, 472, 74, 150, c, 'khan')

    def tree(g):
        """Cây hồng bên phải vươn cành ngang trước mái."""
        c = '#5a4436'
        canh(g, [(1800, 900), (1770, 640), (1810, 420), (1780, 190), (1830, -80)], 78, 34, c)
        r = g.rng('cành hồng')
        cq = [((1790, 470), (1640, 380), (1500, 372), (1400, 330)), ((1800, 330), (1700, 220), (1580, 170), (1470, 120)), ((1790, 250), (1920, 160), (2060, 150)), ((1800, 430), (1940, 350), (2080, 360))]
        for q in cq:
            canh(g, q, 28, 7, c)
        for q in cq:
            for k in range(12 if mua != 'dong' else 4):
                u = r.uniform(.25, 1.)
                i = min(len(q) - 2, int(u * (len(q) - 1)))
                v = u * (len(q) - 1) - i
                x, y = lerp(q[i][0], q[i + 1][0], v), lerp(q[i][1], q[i + 1][1], v)
                g.line([(x, y), (x + r.uniform(-34, 34), y + r.uniform(-40, 46))], 4, c)
                if mua == 'xuan' or r.random() < .6 and mua == 'thu':
                    col = r.choice(('#c96a34', '#d98f3a', '#8a8a3c')) if mua == 'thu' else '#8fb054'
                    for _ in range(3):
                        E(g, x + r.uniform(-44, 44), y + r.uniform(-44, 40), 19, 10, shade(col, r.uniform(-.15, .15)), rot=r.uniform(-60, 60))
                if mua != 'xuan' and k % 2 == 0:
                    X, Y = x + r.uniform(-30, 30), y + r.uniform(22, 56)
                    g.line([(x, y), (X, Y - 14)], 3, c)
                    fill(g, O(X, Y, 18, 16), ['#f6a24a', '#d9642a'], (X - 10, Y - 14), (X + 10, Y + 14))
                    E(g, X - 5, Y - 6, 4.5, 3, '#ffe0b0', .9)
                    fill(g, L([(X - 9, Y - 13), (X, Y - 18), (X + 9, Y - 13), (X, Y - 9)]), '#6d7a3c')

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#a58f6c', '#7d6a50'])
        tex(g, R(-500, 850, 2920, 560), 'dat', 1.2, .35)
        r = g.rng('sân')
        for i, x in enumerate((760, 940, 1130, 1330, 1540)):                     # đá bước lát rời
            y = 930 + (i % 2) * 34
            fill(g, S([(x - 80, y), (x - 60, y - 17), (x + 40, y - 20), (x + 84, y - 2), (x + 56, y + 20), (x - 48, y + 19)]), ['#b8b0a0', '#8a8274'])
        for _ in range(90 if mua == 'thu' else 20):
            x, y = r.uniform(1000, 2400), 872 + 380 * r.random()
            E(g, x, y, 15, 6, r.choice(('#c96a34', '#d98f3a', '#a5542c')), rot=r.uniform(-50, 50))
        fade_top(g, 850, 866)

    def alive(g):
        t = g.t
        if mua == 'thu':
            for i in range(4):
                r = g.rng(f'lá hồng{i}')
                u = (t * r.uniform(.10, .15) + r.random()) % 1.
                E(g, 1500 + r.uniform(-120, 340) - 160 * u + 34 * math.sin(u * 9 + i), 330 + 570 * u, 15, 6, '#d98f3a', math.sin(math.pi * u) ** .4, rot=80 * math.sin(u * 8 + i))
        x, y = 330, 250                                                          # chuông gió dưới diềm mái
        a = 5 * math.sin(t * 1.4)
        g.line([(x, 196), (x, y)], 2.4, '#4a3a30')
        fill(g, S([(x - 20, y + 24), (x - 18, y + 2), (x, y - 6), (x + 18, y + 2), (x + 20, y + 24)]), [('#e6f6f6', .85), ('#9fd0d6', .6)])
        with g.at(x, y + 10, rot=a * 2):
            g.line([(0, 0), (0, 44)], 2, '#4a3a30')
            B(g, -11, 44, 22, 62, '#e08a7a', k=.05)
        if dem:
            g.glow(845, 460, 620, '#ffc87c', .34)

    b.layer(.05, dan_kho(sky, y1=910), live=True)
    b.layer(.82, house)
    b.layer(.86, roof)
    b.layer(.92, porch)
    b.layer(.97, tree)
    b.layer(1., floor)
    b.layer(.96, alive, live=True)
    b.light(845, 470, 620, '#ffcf8a', .34 if not dem else .6, depth=.82)


# ================================================================ HC-BG-094
@asset('HC-BG-094', 'Phòng gác hai chia đôi bằng rèm, hai nửa hai màu sáng', era='WW2', basis='khu Hồng Khẩu, Thượng Hải, tháng 5 năm 1943 tới 1945: phòng gác ngõ lilong chật chia hai gia đình bằng rèm vải, cửa sổ gỗ nhìn mái ngói, bếp than nhỏ và máy khâu đạp chân; cửa kính sơn đen một nửa vì phòng không', look='trung_tinh')
def phong_rem(b, rem_='day', phan=True, trong_=False, gio='chieu'):
    """Cắt ngang căn phòng như hai trang sách: nửa trái đèn vàng, nửa phải ánh xanh cửa sổ, tấm rèm nhìn chéo ở giữa. Mark: 'trai' nhà Blum, 'rem' ngay rèm, 'phai' nhà Thẩm.
    rem_: 'day' kéo kín | 'ngan' kéo nửa | 'khong'; phan: vạch phấn trên sàn; trong_=True: phòng đã dọn đi; gio: 'chieu' | 'dem'."""
    b.floor = 896
    for k, x in dict(trai=560, giua=820, rem=960, phai=1380).items():
        b.mark(k, x)
    dem = gio == 'dem'

    def sky(g):
        troi(g, 'mua' if not dem else 'dem', 520, 20, 2)
        for i, (x, y) in enumerate(((1320, 470), (1480, 440), (1640, 480), (1790, 450), (280, 470), (440, 440))):
            mai_nhin_ngang(g, x - 100, x + 110, y - 54, y, 14, '#6d7480' if not dem else '#33426e', f'mái ngõ{i}', 4, 12)
            B(g, x - 90, y, 190, 300, '#8a8f98' if not dem else '#2c3a64')

    def shell(g):
        """Mái dốc hai bên, tường vôi ố; mỗi nửa một cửa sổ và một sắc."""
        wl, wr = R(236, 300, 210, 250), R(1386, 250, 300, 310)
        w = cut(R(-500, -300, 2920, 1190), wl, wr)
        fill(g, w, ['#d3b88c', '#d9bd8c', '#a9b4b4', '#a5b5bc'], (200, 0), (1700, 0), [0, .48, .52, 1])
        tex(g, w, 'xuoc', 1.4, .45)
        r = g.rng('vữa bong')
        for x, y, s in ((640, 380, 60), (1180, 640, 70), (60, 660, 60), (1810, 420, 80)):
            p = S([(x + s * r.uniform(.6, 1.2) * math.cos(k * .9), y + s * .6 * r.uniform(.6, 1.2) * math.sin(k * .9)) for k in range(7)])
            fill(g, p, '#a5765a')
            bricks(g, x - s * 2, x + s * 2, y - s, y + s, '#a5765a', 34, 15, f'bong{x}', path=p)
        B(g, -500, 700, 2920, 186, '#7a5a40', k=.25)                              # ốp ván chân tường
        for x in range(-480, 2420, 58):
            g.line([(x, 704), (x, 880)], 3, '#4a3426', .6)
        B(g, -500, 690, 2920, 14, '#94704e')
        fill(g, L([(-500, -300), (2420, -300), (2420, 170), (1300, -120), (620, -120), (-500, 170)]), ['#4a382c', '#6d523c'])   # trần áp mái
        for i in range(12):
            x = -460 + i * 250
            g.line([(x, -300), (x, 170 - max(0, min(1, (x + 500) / 1120 if x < 620 else 1 if x < 1300 else (2420 - x) / 1120)) * 290)], 16, '#3a2a20')
        for a, d in (((-500, 176), (620, -114)), ((620, -114), (1300, -114)), ((1300, -114), (2420, 176))):
            timber(g, [a, d], 30, c='#5e4632')
        for q, o in ((wl, (2, 3)), (wr, (3, 3))):                                # khung cửa, nửa trên sơn đen phòng không
            b_ = q.getBounds()
            x, y, ww, hh = b_.left(), b_.top(), b_.width(), b_.height()
            fill(g, R(x, y, ww, hh * .42), [('#1c2030', .92), ('#1c2030', .80)])
            g.line([(x, y + hh * .42 + 4), (x + ww * .4, y + hh * .42 - 3), (x + ww, y + hh * .42 + 5)], 6, '#1c2030', .8)
            for i in range(o[0] + 1):
                B(g, x + i * ww / o[0] - 6, y - 8, 12, hh + 16, '#6d4e38', k=.2)
            for j in range(o[1] + 1):
                B(g, x - 8, y + j * hh / o[1] - 6, ww + 16, 12, '#6d4e38', k=.2)
            B(g, x - 24, y + hh + 6, ww + 48, 20, '#7d5a40', k=.3)
        warm(g, 520, 420, 720, '#ffb45e', .34)
        fill(g, L([(1386, 560), (1686, 560), (1560, 880), (1080, 880)]), [('#cfe4f4', .30), ('#cfe4f4', 0.)])

    def left(g):
        if trong_:
            for x, y, w, h in ((60, 470, 150, 200), (560, 330, 110, 140)):       # vệt đồ đạc còn trên tường
                fill(g, R(x, y, w, h), '#e6cfa5', a=.55)
            return
        # máy khâu đạp chân
        ban(g, 330, 888, 300, 190, '#7d5236', 18, 12, 0, 0)
        for x in (356, 604):
            g.curve([(x, 706), (x - 14, 780), (x + 10, 820), (x - 10, 884)], 11, '#2e3236')
            g.line([(x - 26, 886), (x + 26, 886)], 11, '#2e3236')
        g.line([(356, 850), (604, 850)], 9, '#2e3236')
        g.c.drawPath(O(560, 800, 44, 46), g.stroke_paint('#2e3236', 8))
        fill(g, L([(392, 692), (392, 680), (584, 680), (584, 692)]), ['#3e4448', '#1c2024'])
        fill(g, S([(536, 682), (540, 640), (520, 632), (430, 634), (424, 660), (410, 660), (406, 624), (430, 612), (540, 608), (566, 626), (570, 682)]), ['#4a5054', '#1c2024'])
        g.line([(415, 656), (415, 680)], 4, '#c4ccd0')
        for x in (446, 500):
            g.line([(x, 612), (x, 594)], 5, '#c9a24e')
        g.curve([(446, 596), (470, 604), (500, 596)], 2, '#e6dcc6')
        g.c.drawPath(O(584, 640, 9, 20), g.stroke_paint('#c9a24e', 6))
        fill(g, S([(350, 690), (330, 716), (350, 780), (400, 770), (412, 690)]), ['#8f5a64', '#6d3f4a'])
        # giường và vali, giá sách
        B(g, -260, 780, 420, 104, '#6d4a34', k=.3)
        fill(g, S([(-270, 786), (-260, 734), (40, 726), (168, 744), (170, 790)]), ['#b5624a', '#8a4636'])
        B(g, 90, 690, 14, 196, '#5a3c2a')
        for j, y in enumerate((330, 430)):
            B(g, 30, y, 180, 12, '#6d4a34')
            x = 38
            r = g.rng(f'sách{j}')
            while x < 190:
                w = r.uniform(13, 24)
                h = r.uniform(50, 74)
                B(g, x, y - h, w, h, r.choice(('#7a3f3a', '#4a5f6a', '#8a7448', '#5f6a4a', '#9a6a4a')), k=.2)
                x += w + 1
        B(g, 660, 818, 130, 70, '#8a5e3c', r=5, k=.25)
        B(g, 660, 846, 130, 8, '#5a3c28')
        g.curve([(700, 818), (724, 802), (750, 818)], 6, '#4a3020')

    def right(g):
        if trong_:
            for x, y, w, h in ((1190, 420, 120, 150), (1740, 520, 130, 160)):
                fill(g, R(x, y, w, h), '#c4d0d2', a=.5)
            return
        # tủ gỗ, bàn vuông, bếp than, dây ớt và giỏ tre
        B(g, 1740, 470, 250, 416, '#6d3f30', k=.25)
        for y in (480, 610, 750):
            for x in (1752, 1868):
                B(g, x, y, 110, 118, '#7d4a38', k=.2)
                E(g, x + 55, y + 60, 9, 11, '#c9a24e')
        fill(g, S([(1790, 470), (1784, 420), (1810, 396), (1840, 420), (1834, 470)]), ['#dfe8ec', '#6d8aa8'])
        ban(g, 1420, 888, 240, 180, '#7d4e38', 18, 14, 1, 16)
        fill(g, S([(1470, 690), (1464, 662), (1500, 648), (1536, 662), (1530, 690)]), ['#e6eef0', '#8aa5b8'])
        g.curve([(1534, 668), (1556, 656)], 6, '#c4d3da')
        for x in (1582, 1614):
            fill(g, O(x, 684, 12, 9), ['#f4f8f8', '#a5bccb'])
        contact(g, 1240, 890, 70, 9)                                             # lò than đất
        fill(g, S([(1192, 886), (1184, 818), (1204, 794), (1276, 794), (1296, 818), (1288, 886)]), ['#b5765a', '#7a4a38'])
        E(g, 1240, 796, 40, 10, '#2a1a18')
        B(g, 1218, 850, 44, 22, '#2a1412')
        fill(g, S([(1200, 790), (1194, 742), (1286, 742), (1280, 790)]), ['#5a6268', '#33393e'])
        E(g, 1240, 742, 47, 9, '#6d767c')
        for i in range(7):
            E(g, 1206 + (i % 2) * 10, 330 + i * 24, 9, 16, '#b53c2e', rot=30 if i % 2 else -30)
        g.line([(1210, 180), (1210, 480)], 3, '#6d5a40')
        fill(g, S([(1100, 300), (1094, 250), (1160, 250), (1154, 300)]), ['#c9a566', '#8f7038'])

    def curtain(g):
        if rem_ == 'khong':
            g.line([(884, 60), (1036, 118)], 9, '#6d6a60')
            return
        # rèm nhìn chéo: thanh treo từ xa bên trái tới gần bên phải
        a, d = (890, 66), (1036, 20)
        g.line([a, d], 9, '#6d6a60')
        n = 11
        u1 = 1. if rem_ == 'day' else .46
        for i in range(n):
            u, v = i / n * u1, (i + 1) / n * u1
            x0, x1 = lerp(a[0], d[0], u), lerp(a[0], d[0], v)
            y0, y1 = lerp(a[1], d[1], u), lerp(a[1], d[1], v)
            b0, b1 = lerp(842, 890, u), lerp(842, 890, v)
            c = shade('#4f6a94', .12 if i % 2 else -.16)
            fill(g, L([(x0, y0 + 14), (x1, y1 + 14), (x1 + 2, b1), (x0 + 2, b0 + (8 if i % 2 else 0))]), [shade(c, .12), shade(c, -.10)])
            g.c.drawPath(O((x0 + x1) / 2, (y0 + y1) / 2 + 10, 5, 8), g.stroke_paint('#c9b07c', 3))
        for x, y, w, h, c in ((930, 420, 34, 58, '#8a5a50'), (984, 640, 30, 48, '#c9b88c')):
            if rem_ == 'day' or x < 950:
                B(g, x, y, w, h, c)
                g.c.drawPath(R(x, y, w, h), g.stroke_paint('#e6dcc6', 2, .8))

    def floor(g):
        floor_planks(g, 850, 1400, 960, 470, '#8f6a48', 110, key='sàn gác hai')
        if phan:
            g.curve([(908, 862), (940, 930), (960, 1010), (1010, 1150)], 9, '#f6f2e6', .85)
        pool(g, 480, 930, 560, 80, '#ffb45e', .34)
        fill(g, L([(1230, 852), (1560, 852), (1420, 1060), (960, 1060)]), [('#d6ecfa', .34), ('#d6ecfa', .05)])
        for x, y in ((60, 890), (330, 890)):
            contact(g, x, y, 200, 10, .3)
        fade_top(g, 850, 864)

    def lamps(g):
        if not trong_:
            x, y = 600, 250
            g.glow(x, y + 6, 420, '#ffbe6a', .46)
            E(g, x, y + 10, 14, 17, '#fff4cc')
            steam(g, 1240, 738, 190, 34, '#eef4f8', .30, 6)
            g.glow(1240, 860, 44, '#ff8a3c', .8 + .1 * math.sin(g.t * 5))
        kinh_mua(g, 1386, 384, 300, 176, 22, '#e6f2fa', .55)

    def bulb(g):
        if not trong_:
            g.line([(600, -112), (600, 236)], 4, '#2e2622')
            fill(g, L([(560, 246), (586, 214), (614, 214), (640, 246)]), ['#e6e0cc', '#a59c84'])

    b.layer(.06, sky)
    b.layer(.86, shell)
    b.layer(.92, left)
    b.layer(.92, right)
    b.layer(.93, bulb)
    b.layer(.96, curtain)
    b.layer(1., floor)
    b.layer(.93, tu_sang(lamps), live=True)
    b.light(600, 270, 640, '#ffbe6a', .46, depth=.93)
    b.light(1520, 480, 620, '#bcdcf4', .36, depth=.86)


# ================================================================ HC-BG-095
@asset('HC-BG-095', 'Ngõ nhỏ Hồng Khẩu, dây phơi chằng chịt', era='WW2', basis='ngõ lilong nhà thạch khố môn ở Hồng Khẩu, Thượng Hải, 1941 tới 1945: tường gạch xám đỏ, khung cửa đá, ban công gỗ, sào tre phơi quần áo bắc ngang ngõ; biển hiệu để trơn', look='trung_tinh')
def ngo_hong_khau(b, gio='ngay', mua=False, phoi=True):
    """Khe ngõ hẹp cao vút như giếng trời: hai dãy nhà gạch dốc về một dải trời sáng, sào phơi chồng lớp trên đầu. Mark: 'cua_da' trước khung cửa đá, 'giua', 'quan_nuoc' cạnh bếp nước.
    gio: 'ngay' | 'chieu' | 'dem'; mua: mưa, nền ướt; phoi: quần áo trên sào."""
    b.floor = 896
    for k, x in dict(cua_da=600, giua=950, quan_nuoc=1340).items():
        b.mark(k, x)
    dem = gio == 'dem'
    P = Persp(960, 610, 896)
    WX = 440

    def sky(g):
        troi(g, 'mua' if mua and not dem else {'ngay': 'sang', 'chieu': 'hoang', 'dem': 'dem'}[gio], 640, 60, 2)
        g.glow(960, 380, 420, '#fff6e0' if not dem else '#6d8ad0', .5)

    def lane(g):
        """Hai dãy nhà dốc về điểm tụ: gạch, dải đá, cửa sổ, ban công, khung cửa đá."""
        fill(g, L([P(-WX, 0, .10), P(WX, 0, .10), P(WX, 0, 1.6), P(-WX, 0, 1.6)]), ['#8a8a88', '#a59c90'])
        for sg in (-1, 1):
            ss = [.105, .15, .21, .30, .43, .62, .90, 1.5, 3.4]
            for i in range(len(ss) - 1):
                s0, s1 = ss[i], ss[i + 1]
                H = (1010, 880, 1080, 930, 1060, 960, 1120, 1120)[(i + (sg > 0) * 3) % 8]
                k = clamp(.55 - s1 * .8)
                T = lambda c: mix(c, '#d9dcd8' if not dem else '#33467c', k)
                c = T(('#94604c', '#8a7a72', '#a56a50', '#8f8478')[(i + (sg > 0)) % 4])
                p = L(o_vach(P, sg * WX, s0, s1, 0, H))
                fill(g, p, [shade(c, .08), c, shade(c, -.22)], P(sg * WX, H, min(s1, 1.5)), P(sg * WX, 0, min(s1, 1.5)))
                for Y in range(24, H, 24 if s1 > .5 else 48):
                    g.line([P(sg * WX, Y, s0), P(sg * WX, Y, s1)], max(.8, 2 * s1), shade(c, -.32), .35)
                for Y in (340, 660, H - 20):                                     # dải đá ngang tầng
                    fill(g, L(o_vach(P, sg * (WX - 8), s0, s1, Y, Y + 26)), T('#cfc4ac'))
                zz = P.depth(s0, s1, 7)
                for Y in (400, 720):                                             # cửa sổ gỗ
                    for a, d in ((1, 3), (4, 6)):
                        if Y + 200 < H:
                            sang = dem and (i * 3 + a + Y) % 5 < 2
                            cua_vach(g, P, sg * WX, zz[a], zz[d], Y, Y + 170, T('#5f4434'), ['#ffd68a', '#f0a850'] if sang else [T('#55666f'), T('#8fa5ac')], (2, 2), 9)
                            fill(g, L(o_vach(P, sg * (WX - 6), zz[a] * .99, zz[d] * 1.01, Y - 22, Y - 6)), T('#cfc4ac'))
                # khung cửa đá thạch khố môn
                a, d = zz[2], zz[5]
                fill(g, L(o_vach(P, sg * (WX - 5), a, d, 0, 300)), T('#d3c8b0'))
                fill(g, L(o_vach(P, sg * (WX - 6), zz[3] * .985, zz[4] * 1.03, 0, 246)), [T('#3a2c28'), T('#241a1a')])
                fill(g, L([P(sg * (WX - 5), 300, a), P(sg * (WX - 5), 372, (a * d) ** .5), P(sg * (WX - 5), 300, d)]), T('#c4b698'))
                g.line([P(sg * WX, 0, s1), P(sg * WX, H, s1)], 7 * s1, shade(c, -.45), .8)
                if i in (4, 5):                                                  # ban công gỗ nhô ra
                    for Y in (360,):
                        x0, x1 = sg * WX, sg * (WX - 130)
                        fill(g, L([P(x0, Y, zz[1]), P(x1, Y, zz[1]), P(x1, Y, zz[6]), P(x0, Y, zz[6])]), '#3a2a22')
                        fill(g, L(o_vach(P, x1, zz[1], zz[6], Y, Y + 22)), T('#7a5a42'))
                        for q in P.depth(zz[1], zz[6], 10):
                            g.line([P(x1, Y, q), P(x1, Y + 120, q)], 5 * q, T('#7a5a42'))
                        g.line([P(x1, Y + 120, zz[1]), P(x1, Y + 120, zz[6])], 11 * s1, T('#8a684c'))
        if dem:
            nhuom(g, '#101c48', .40)
            for x, y, r_ in ((700, 560, 160), (1230, 520, 180), (820, 600, 90)):
                warm(g, x, y, r_, '#ffb45e', .5)
        falloff(g, 960, 420, 1300, '#141426', .34, .25)

    def low(g):
        """Mặt ngõ gần: khung cửa đá trái, quầy nước nóng phải, chum, xe đẩy tre."""
        for x, f in ((250, 1),):
            B(g, x - 130, 380, 300, 506, '#c9bda2', k=.15)
            B(g, x - 82, 446, 204, 440, '#33241f')
            for k in (0, 1):
                B(g, x - 78 + k * 99, 450, 96, 436, '#2c2a2e' if not dem else '#1c2034', k=.25)
                g.c.drawPath(O(x + 6 + k * 28, 660, 10, 12), g.stroke_paint('#c9a24e', 4))
            fill(g, L([(x - 150, 384), (x + 20, 300), (x + 190, 384)]), ['#d6cbb2', '#a59a80'])
            fill(g, O(x + 20, 352, 26, 18), ['#c4b89c', '#8f846c'])
            B(g, x - 150, 868, 340, 24, '#b0a68e', k=.2)
        ban(g, 1560, 888, 340, 170, '#7a5a42', 20, 12, 0, 16)                     # quầy nước: ấm đồng, phích
        fill(g, S([(1610, 720), (1600, 660), (1640, 628), (1690, 660), (1682, 720)]), ['#d9a05a', '#8f5a2c'])
        g.curve([(1690, 676), (1724, 650), (1736, 640)], 9, '#b57c3e')
        g.c.drawPath(O(1645, 634, 22, 20), g.stroke_paint('#6d4424', 6))
        for i, c in enumerate(('#8f4a3e', '#4a6a7a', '#7a7a4a')):
            B(g, 1756 + i * 44, 640, 34, 80, c, r=8, k=.25)
            B(g, 1764 + i * 44, 626, 18, 16, '#d9ceb4', r=4)
        fill(g, L([(1500, 470), (1940, 430), (1960, 470), (1500, 520)]), ['#8a7a5c', '#5f5240'])      # mái che
        for x in (1520, 1930):
            g.line([(x, 500), (x, 888)], 13, '#5f4a38')
        chum(g, 1450, 890, 104, '#7a5a48')
        if dem:
            nhuom(g, '#101c48', .46)
            warm(g, 1690, 640, 330, '#ffb45e', .62)
            fill(g, L([(1622, 536), (1658, 536), (1666, 580), (1614, 580)]), ['#fff2c0', '#ffc466'])      # đèn treo quầy nước
            g.line([(1640, 490), (1640, 536)], 4, '#2c2226')

    def poles(g):
        """Sào tre bắc ngang ngõ, nhiều tầng, quần áo rủ đung đưa."""
        if not phoi:
            return
        mau = ('#f2efe6', '#6d86a8', '#c98a72', '#e6d3a5', '#8a5a64', '#a5b8a0', '#f2efe6', '#4a5a78')
        if dem:
            mau = tuple(mix(c, '#24386e', .42) for c in mau)
        for n, (s, Y, d) in enumerate(((.30, 720, 1), (.36, 560, -1), (.46, 760, -1), (.58, 610, 1), (.74, 700, 1), (.96, 600, -1), (1.2, 690, 1))):
            a, q = P(-WX, Y + 26 * d, s), P(WX, Y - 26 * d, s)
            day_phoi(g, a, q, 5 * s, f'sào ngõ{n}', ('ao', 'quan', 'khan', 'ga', 'vay'), mau, (120 * s, 180 * s), (70 * s, 120 * s), .80, 5. * s, '#b59a62')

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#8a857c', '#6d6860'])
        lat_da(g, Persp(960, 610, 896), -1500, 1500, .86, 2.4, '#948d82' if not mua else '#6d7078', 150, 8, 'lát ngõ')
        fill(g, L([(930, 850), (990, 850), (1030, 1400), (870, 1400)]), ['#5a564e', '#4a463e'])
        if mua or dem:
            for x, w in ((700, 160), (1180, 190), (950, 90)):
                fill(g, O(x, 940 + (x % 3) * 26, w, 13), [('#cfe0ec', .5), ('#8fa8bc', .25)])
        if dem:
            nhuom(g, '#101c48', .50)
            pool(g, 1600, 930, 420, 46, '#ffb45e', .6)
        fade_top(g, 850, 864)

    def steam_(g):
        steam(g, 1736, 636, 230, 36, '#f4f4f0', .34, 7)
        if mua:
            hat_mua(g, 120, x0=480, x1=1450, a=.38)
            giot(g, 300, 1700, 880, 1040, 22)

    b.layer(.05, sky)
    b.layer(.72, lane)
    b.layer(.76, poles, live=True)
    b.layer(.93, low)
    b.layer(1., floor)
    b.layer(.95, tu_sang(steam_), live=True)
    b.light(960, 330, 700, '#fff6e0' if not dem else '#8fa8e8', .28, depth=.3)
    if dem:
        b.light(1640, 600, 480, '#ffbe6a', .5, depth=.93)


# ================================================================ HC-BG-096
@asset('HC-BG-096', 'Lớp học gỗ, lò sưởi gang, cửa sổ đóng băng hoa', era='WW2', basis='trường làng ven biển Na Uy, tháng 2 tới tháng 5 năm 1942, khi giáo viên từ chối dạy theo lệnh chính quyền chiếm đóng: phòng ván sơn, lò gang cao có ống khói chạy ngang trần, bàn đôi, bảng đen; không biểu tượng', look='trung_tinh')
def lop_hoc_go(b, lua=True, ghe_trong=3, gio='sang'):
    """Tường ván xanh thẳng máy: ba cửa sổ phủ băng hoa sáng xanh bên trái và giữa, lò gang đỏ lửa bên phải kéo ống khói dài ngang trần, hai dãy bàn đôi thấp trước tường. Mark: 'bang' trước bảng, 'giua', 'lo' cạnh lò.
    lua: lò cháy; ghe_trong: số chỗ có cặp sách để trống người (0..3); gio: 'sang' | 'toi' trời tối sớm, thắp đèn dầu."""
    b.floor = 896
    for k, x in dict(bang=520, giua=930, lo=1420).items():
        b.mark(k, x)
    toi = gio == 'toi'
    CS = [(330, 150, 210, 360), (640, 150, 210, 360), (950, 150, 210, 360)]

    def sky(g):
        g.vgrad(-500, -300, 2920, 1200, ['#8fb4d6', '#cfe4f0', '#f7e2c8'] if not toi else ['#1a2650', '#2f4a80', '#46669c'])
        g.glow(900, 420, 460, '#fff0d4' if not toi else '#6d8fd0', .7)

    def wall(g):
        w = cut(R(-500, -300, 2920, 1190), *[R(*q) for q in CS])
        c = '#8fa89c'
        fill(g, w, [shade(c, .04), c, shade(c, -.14)], (0, -300), (0, 880))
        planks_h(g, -500, 2420, -70, 600, 46, c, 'ván ngang', path=w)
        B(g, -500, 596, 2920, 18, '#e6dcc4', k=.25)
        planks_v(g, -500, 2420, 612, 876, 52, '#6d8478', 'ván chân')
        B(g, -500, 862, 2920, 24, '#4f6258')
        fill(g, R(-500, -300, 2920, 226), ['#a59a84', '#c9bfa6'])                 # trần ván
        for i in range(24):
            x = -480 + i * 128
            g.line([(960 + (x - 960) * 1.5, -300), (x, -74)], 3, '#7a705c', .6)
        B(g, -500, -80, 2920, 20, '#e6dcc4', k=.25)
        for i, (x, y, ww, hh) in enumerate(CS):                                  # khung cửa trắng và băng hoa
            fill(g, R(x, y, ww, hh), [('#6fa0cc', .80), ('#a9cbe6', .70), ('#d9e6ec', .75)] if not toi else [('#22386c', .7), ('#3a5a94', .6)])
            for q in range(2):
                for j in range(3):
                    bang_hoa(g, x + q * ww / 2 + 5, y + j * hh / 3 + 5, ww / 2 - 10, hh / 3 - 10, f'băng{i}{q}{j}', '#ffffff', .95, 6)
            for xx in (x - 8, x + ww / 2 - 6, x + ww - 6):
                B(g, xx, y - 8, 14, hh + 16, '#f2ecdc', k=.12)
            for j in range(4):
                B(g, x - 8, y + j * hh / 3 - 6, ww + 16, 12, '#f2ecdc', k=.12)
            for e in ((x - 34, y - 30, ww + 68, 24), (x - 30, y - 10, 24, hh + 20), (x + ww + 6, y - 10, 24, hh + 20), (x - 44, y + hh + 8, ww + 88, 20)):
                B(g, *e, '#e6dcc4', k=.2)
            snow_line(g, [(x + 6, y + hh - 4), (x + ww - 6, y + hh - 4)], 13)
            fill(g, L([(x, y + hh + 30), (x + ww, y + hh + 30), (x + ww + 90, 880), (x + 60, 880)]), [('#e6f4ff', .26), ('#e6f4ff', .02)])
        bang_viet(g, -210, 170, 440, 320, '#33443c', '#a57f52', 5, 'bảng lớp Na Uy')
        B(g, 1230, 176, 180, 230, '#e6dcc0', k=.05)                               # bản đồ bờ biển vẽ khái quát
        g.c.drawPath(R(1230, 176, 180, 230), g.stroke_paint('#8a6a48', 9))
        fill(g, S([(1262, 200), (1300, 216), (1290, 262), (1322, 300), (1310, 350), (1340, 390), (1254, 392), (1248, 290)]), '#a5b884')
        for i in range(4):
            g.curve([(1330, 210 + i * 46), (1360, 218 + i * 46), (1392, 208 + i * 46)], 3, '#8fb0c4')
        warm(g, 1660, 620, 620, '#ff9c4a', .42 if lua else 0)
        if toi:
            falloff(g, 1200, 460, 1400, '#101830', .5, .2)

    def stove(g):
        """Lò gang ba tầng cao trên bệ gạch, ống khói gấp khúc chạy suốt trần."""
        bricks(g, 1700, 2420, 250, 886, '#a5694a', 44, 19, 'tường lò')
        B(g, 1684, 234, 760, 22, '#c9b896', k=.2)
        x, c = 1600, '#33383c'
        for a, d in (((x, 330), (x, 60)), ((x, 60), (700, 6)), ((700, 6), (700, -300))):   # ống khói
            g.line([a, d], 44, '#24282c', cap='butt')
            g.line([(a[0] - 8, a[1] - 9), (d[0] - 8, d[1] - 9)], 9, '#7a848a', .55)
        for p in ((x, 60), (700, 6)):
            E(g, p[0], p[1], 27, 27, '#2c3136')
        for q in (1450, 1180, 930):
            y = lerp(6, 60, (q - 700) / 900)
            g.line([(q, y - 26), (q + 2, y + 26)], 9, '#4a5258')
            g.line([(q, y - 26), (q, -80)], 3, '#3a3e42')
        B(g, x - 130, 862, 260, 30, '#8a8278', k=.25)
        for k in (-1, 1):
            g.curve([(x + k * 74, 800), (x + k * 96, 836), (x + k * 88, 866)], 17, c)
        for y, h, w in ((622, 190, 190), (470, 146, 160), (330, 134, 134)):
            fill(g, R(x - w / 2, y, w, h, 8), ['#565e64', c, '#1c2024'], (x - w / 2, 0), (x + w / 2, 0))
            B(g, x - w / 2 - 12, y - 8, w + 24, 18, '#454c52', r=5, k=.4)
            g.c.drawPath(R(x - w / 2 + 16, y + 22, w - 32, h - 40, 6), g.stroke_paint('#6d767c', 3, .8))
        for y, k in ((540, 30), (396, 24)):                                      # hoa đúc nổi
            for i in range(8):
                a = i * math.pi / 4
                g.line([(x, y), (x + k * math.cos(a), y + k * math.sin(a))], 5, '#6d767c', .8)
        fill(g, R(x - 56, 668, 112, 84, 6), ['#ffcf6a', '#ff8a34', '#c4401c'] if lua else ['#1c1a1c', '#0e0c0e'])
        for i in range(5):
            B(g, x - 50 + i * 24, 668, 8, 84, '#24282c')
        E(g, x + 74, 710, 9, 9, '#c9a24e')
        fill(g, S([(x - 46, 326), (x - 50, 292), (x + 34, 290), (x + 36, 326)]), ['#7a9ab0', '#3f5a6d'])     # ấm nước trên lò
        g.curve([(x + 34, 304), (x + 58, 296), (x + 64, 282)], 8, '#5f7f96')
        for i in range(9):                                                       # củi
            fill(g, O(1770 + (i % 5) * 50 + (i // 5) * 25, 866 - (i // 5) * 42, 24, 22), ['#e0bd8a', '#a57848'])
            g.c.drawPath(O(1770 + (i % 5) * 50 + (i // 5) * 25, 866 - (i // 5) * 42, 14, 12), g.stroke_paint('#8a6238', 2, .8))
        for i, cc in enumerate(('#b5483c', '#f2ecdc', '#4a6a8a')):               # găng len phơi trên dây
            x0 = 1290 + i * 66
            fill(g, S([(x0, 560), (x0 + 30, 558), (x0 + 32, 600), (x0 + 28, 626), (x0 + 6, 626), (x0 - 2, 600)]), [shade(cc, .12), shade(cc, -.2)])
            fill(g, O(x0 + 36, 596, 9, 17), shade(cc, -.1))
            B(g, x0 - 2, 552, 34, 12, shade(cc, -.25))
        g.line([(1262, 552), (1500, 546)], 4, '#d9ceb4')

    def desks(g):
        """Hai dãy bàn đôi: hàng xa rồi hàng gần, vài cặp sách để lại."""
        n = 0
        for y, s, xs in ((806, .74, (220, 470, 720, 970, 1220)), (884, .98, (30, 370, 710, 1050))):
            for x in xs:
                w, h = 250 * s, 128 * s
                soft(g, O(x + w / 2, y + 2, w * .55, 9 * s), '#1c1c24', .4, 6)
                for k in (12, w - 30):
                    fill(g, L([(x + k * 1., y - h), (x + k + 20 * s, y - h), (x + k + 26 * s, y), (x + k - 6 * s, y)]), ['#7a5438', '#4f3626'])
                B(g, x, y - h * .52, w, 13 * s, '#94684a', k=.25)
                fill(g, L([(x - 6 * s, y - h), (x + 14 * s, y - h - 26 * s), (x + w - 14 * s, y - h - 26 * s), (x + w + 6 * s, y - h)]), ['#d3a06c', '#b07f4e'])
                B(g, x - 6 * s, y - h, w + 12 * s, 17 * s, '#8a5f40', k=.3)
                for k in (.28, .72):
                    E(g, x + w * k, y - h - 20 * s, 8 * s, 3.4 * s, '#2a2228')
                if n in (1, 6, 7)[:ghe_trong]:
                    q = x + w * .3
                    fill(g, S([(q - 30 * s, y - h - 14 * s), (q - 28 * s, y - h - 62 * s), (q + 40 * s, y - h - 64 * s), (q + 42 * s, y - h - 12 * s)]), ['#a5623f', '#6d3f2a'])
                    fill(g, L([(q - 30 * s, y - h - 60 * s), (q + 42 * s, y - h - 62 * s), (q + 32 * s, y - h - 34 * s), (q - 20 * s, y - h - 34 * s)]), '#8a4f34')
                    E(g, q + 6 * s, y - h - 36 * s, 5 * s, 5 * s, '#d9b45c')
                elif n % 2:
                    B(g, x + w * .52, y - h - 20 * s, 56 * s, 8 * s, '#f2ead6')
                n += 1

    def floor(g):
        floor_planks(g, 850, 1400, 960, 470, '#a07c56', 126, key='sàn lớp')
        for x in (440, 760, 1080):
            fill(g, L([(x, 852), (x + 200, 852), (x + 190, 1090), (x - 70, 1090)]), [('#e6f4ff', .34), ('#e6f4ff', .03)])
        if lua:
            pool(g, 1600, 912, 460, 60, '#ff9a48', .6)
        if toi:
            falloff(g, 1300, 900, 1200, '#101830', .45, .2, .5)
        fade_top(g, 850, 864)

    def alive(g):
        if lua:
            q = .8 + .12 * math.sin(g.t * 6.1) + .08 * math.sin(g.t * 9.7)
            g.glow(1600, 712, 90, '#ffb45a', q, core=.1)
            g.glow(1600, 720, 420, '#ff8f40', .26 * q)
            steam(g, 1662, 282, 170, 30, '#f2f4f6', .34, 6)
        bui(g, 380, 1240, 200, 820, 26, '#f4fbff', .6)
        if toi:
            g.glow(1130, 90, 380, '#ffcf8a', .5)

    b.layer(.05, sky)
    b.layer(.86, wall)
    b.layer(.90, stove)
    b.layer(.95, desks)
    b.layer(1., floor)
    b.layer(.93, tu_sang(alive), live=True)
    b.light(740, 330, 820, '#dcefff', .34 if not toi else .16, depth=.86)
    if lua:
        b.light(1600, 700, 620, '#ff9c4a', .46, flicker=.07, depth=.9)


# ================================================================ HC-BG-097
@asset('HC-BG-097', 'Cầu cảng Na Uy mùa đông, đèn vàng', era='WW2', basis='cầu cảng Trondheim, đêm tháng 4 năm 1942, nơi nhóm giáo viên bị đưa lên tàu: dãy nhà kho gỗ trên cọc nhiều màu dọc nước, đèn cảng chụp kín, tàu hơi nước nhỏ; mạn tàu không tên, không cờ', look='trung_tinh')
def cau_cang_dem(b, tau_=True, roi=True, den=True, gio='dem'):
    """Mũi tàu đen sừng sững chiếm phần phải, dãy nhà kho trên cọc soi bóng bên trái, một ngọn đèn vàng đơn độc giữa cầu cảng tuyết. Mark: 'kho' phía nhà kho, 'den' dưới đèn, 'cau_tau' chân cầu ván lên tàu.
    tau_=False: bến trống sau khi tàu đi; roi: tuyết rơi; den: đèn cảng; gio: 'dem' | 'sang' bình minh xám."""
    b.floor = 896
    for k, x in dict(kho=560, den=930, cau_tau=1290).items():
        b.mark(k, x)
    sang = gio == 'sang'
    K = '#4a5f90' if not sang else '#c4cdd6'

    def sky(g):
        troi(g, 'dem' if not sang else 'xam', 640, 90, 4, 'mây cảng', '#5a6fa5' if not sang else None)
        for y, h, k, key in ((610, 250, .62, 'vịnh xa'), (640, 150, .38, 'vịnh gần')):
            p = nui(g, y, h, mix('#1c2850' if not sang else '#7f8fa0', K, k), key, .0040, mix('#26365f' if not sang else '#8f9dac', K, k), 905, gai=.18)
            tuyet_dinh(g, p, 90, '#a5b9e0' if not sang else '#f4f8fb', '#5a72a8' if not sang else '#b5c4d2', key)
        mat_nuoc(g, 640, 915, ['#3a5288', '#22356a', '#142048'] if not sang else ['#b5c4cf', '#8fa2b0', '#6d8292'], 'nước vịnh', n=80, a=.4)
        r = g.rng('đèn làng')
        for i in range(12):                                                      # làng thắp lơ thơ bên kia vịnh, đã che bớt
            x = 980 + i * 34 + r.uniform(-10, 10)
            B(g, x, 624 - (i % 3) * 7, 20, 17, mix('#3a3040', K, .3))
            if i % 4 == 0:
                B(g, x + 7, 630 - (i % 3) * 7, 5, 6, '#e0a860')

    def sheds(g):
        """Nhà kho gỗ hồi nhọn trên cọc, tuyết trên mái, bóng rung dưới nước."""
        def nha(g):
            for i, (x, w, h, c) in enumerate(((-420, 220, 330, '#8a4038'), (-190, 190, 290, '#c49a4a'), (10, 200, 340, '#5f7a5a'), (220, 180, 280, '#a5553f'), (410, 170, 310, '#d3c4a4'), (590, 150, 260, '#7a4a3a'))):
                y = 726 - i * 9
                h *= 1 - i * .07
                fill(g, L([(x, y), (x, y - h), (x + w / 2, y - h - w * .52), (x + w, y - h), (x + w, y)]), [shade(c, .06), shade(c, -.28)])
                for k in range(1, 9):
                    X = x + w * k / 9
                    t = y - h - w * .52 * (1 - abs(2 * k / 9 - 1))
                    g.line([(X, t + 8), (X, y)], 2, shade(c, -.45), .5)
                for sg in (-1, 1):
                    a, d = (x + w / 2, y - h - w * .56), (x + w / 2 + sg * w * .58, y - h + 4)
                    g.line([a, d], 17, '#dfe8f4' if sang else '#a5b9e4')
                    g.line([(a[0], a[1] + 9), (d[0], d[1] + 9)], 5, shade(c, -.5))
                B(g, x + w / 2 - 9, y - h - w * .34, 18, 40, '#1c1a24')
                g.line([(x + w / 2, y - h - w * .42), (x + w / 2 + 0, y - h - w * .58)], 9, '#3a2e30')
                for q in range(3):
                    for j in range(2):
                        X, Y = x + w * (.14 + .28 * q), y - h * (.84 - .40 * j)
                        lit = not sang and (i, q, j) in ((1, 1, 1), (3, 0, 0), (4, 2, 1))
                        fill(g, R(X, Y, w * .16, h * .17), ['#ffd68a', '#e8a04c'] if lit else ['#26304a', '#3a4a70'])
                        g.c.drawPath(R(X, Y, w * .16, h * .17), g.stroke_paint('#e6e0d0' if sang else '#8f9cc0', 3, .8))
                for q in range(5):
                    g.line([(x + 14 + q * (w - 28) / 4, y - 4), (x + 14 + q * (w - 28) / 4, y + 62)], 11, '#2a2226')
                g.line([(x, y + 2), (x + w, y + 2)], 13, '#4a3a34')
        nha_y = 790
        soi_bong(g, nha, nha_y, .34, h=300, mo=4.)
        nha(g)
        if not sang:
            nhuom(g, '#16224c', .30)
            for x, y in ((-90, 560), (264, 480), (560, 560)):
                warm(g, x, y, 90, '#ffb45e', .55)

    def ship(g):
        """Mũi tàu hơi nước nhìn chếch, cao quá khung, dây neo chùng, cầu ván."""
        if not tau_:
            return
        hull = S([(1390, 250), (1420, 420), (1470, 620), (1510, 780), (1540, 930), (2480, 960), (2480, 180), (2000, 190), (1640, 214)])
        fill(g, hull, ['#3a4258', '#1c2236', '#12172a'] if not sang else ['#5a6470', '#3a434e', '#2a323c'], (1400, 200), (2200, 900))
        with g.clip(hull):
            fill(g, R(1380, 760, 1100, 220), ['#7a3a36', '#4f2628'] if not sang else ['#a5564a', '#7a3f38'])
            g.line([(1380, 756), (2480, 742)], 9, '#c4ccd8', .55)
            for j in range(9):
                g.curve([(1390, 290 + j * 62), (1700, 262 + j * 62), (2480, 236 + j * 64)], 2.4, '#0c1020', .5)
            r = g.rng('đinh tán')
            for j in range(4):
                for i in range(34):
                    E(g, 1430 + i * 30 + j * 14, 330 + j * 118 - i * 1.4, 2.6, 2.6, '#8f9cc0', .5)
            for _ in range(14):
                x, y = r.uniform(1500, 2300), r.uniform(300, 700)
                fill(g, L([(x, y), (x + 9, y), (x + 5, y + r.uniform(40, 130))]), [('#8a4a34', .7), ('#8a4a34', 0.)])
        g.curve([(1384, 250), (1640, 210), (2000, 186), (2480, 176)], 17, '#c4d3ee' if not sang else '#ffffff')          # tuyết trên be tàu
        for x in range(1420, 2460, 90):
            g.line([(x, 236 - (x - 1420) * .05), (x, 170 - (x - 1420) * .05)], 6, '#4a5470')
        g.curve([(1400, 180), (1700, 156), (2460, 118)], 5, '#4a5470')
        E(g, 1540, 392, 30, 33, '#0c1020')                                       # lỗ neo
        fill(g, S([(1520, 392), (1526, 470), (1500, 500), (1552, 520), (1590, 486), (1560, 474), (1560, 392)]), ['#4a5470', '#1c2236'])
        for x in (1700, 1860, 2020):
            E(g, x, 400 - (x - 1700) * .02, 23, 23, '#8f9cc0')
            E(g, x, 400 - (x - 1700) * .02, 17, 17, '#ffcf7a' if x == 1860 and not sang else '#1c2236')
        timber(g, [(1700, -300), (1716, 180)], 34, c='#4a4038')
        for x in (1500, 1980):
            g.line([(1708, -120), (x, 190)], 4, '#1c2236')
        for y0, x1 in ((300, 1090), (330, 1120)):                                 # dây buộc tàu
            g.curve([(1440, y0 + 60), (1300, y0 + 330), (x1, 862)], 9, '#a59268')
        a, d = (1330, 884), (1640, 566)                                          # cầu ván
        fill(g, L([a, (1400, 890), (1690, 572), d]), ['#8a6a4a', '#5a4332'])
        for i in range(1, 9):
            u = i / 9
            g.line([(lerp(a[0], d[0], u), lerp(a[1], d[1], u)), (lerp(1400, 1690, u), lerp(890, 572, u))], 5, '#3a2a22')
        for q in ((a, d), ((1400, 890), (1690, 572))):
            g.line([(q[0][0], q[0][1] - 92), (q[1][0], q[1][1] - 92)], 5, '#a59268')
            for u in (0, .33, .66, 1.):
                x, y = lerp(q[0][0], q[1][0], u), lerp(q[0][1], q[1][1], u)
                g.line([(x, y), (x, y - 92)], 7, '#4a3a30')

    def lamp(g):
        """Cột đèn cảng, bục neo, thùng cá phủ tuyết."""
        x = 930
        post(g, x, 250, 892, 18, '#3a3f4c', round_=True)
        g.curve([(x, 262), (x + 10, 222), (x + 50, 214), (x + 84, 226)], 10, '#3a3f4c')
        fill(g, L([(x + 50, 250), (x + 68, 222), (x + 102, 222), (x + 120, 250)]), ['#5a6478', '#2a3040'])
        if den:
            fill(g, O(x + 85, 252, 30, 8), '#fff0c0')
        fill(g, S([(x + 60, 222), (x + 84, 208), (x + 110, 222)]), '#dfe8f8')
        for bx in (1100, 380):
            fill(g, S([(bx - 30, 892), (bx - 24, 850), (bx - 40, 832), (bx + 40, 832), (bx + 24, 850), (bx + 30, 892)]), ['#4a5264', '#1c2230'])
            fill(g, S([(bx - 40, 834), (bx - 20, 822), (bx + 22, 822), (bx + 40, 834)]), '#dfe8f8')
        for x_, y, w in ((60, 888, 130), (200, 888, 120), (120, 812, 124)):
            hom(g, x_, y, w, 74, '#6d5440')
            snow_line(g, [(x_ - w / 2, y - 74), (x_ + w / 2, y - 74)], 15)

    def floor(g):
        """Mặt cầu ván phủ tuyết, vết chân xới giữa."""
        fill(g, R(-500, 850, 2920, 560), ['#c9d6ec', '#9fb2d6'] if not sang else ['#f2f6f9', '#d3dee8'])
        for x in range(-2400, 4400, 170):
            g.line([(960 + (x - 960) * .8, 850), (960 + (x - 960) * 1.8, 1400)], 4, '#7a8fbc' if not sang else '#a5b5c4', .35)
        r = g.rng('ván hở')
        for _ in range(30):
            x, y = r.uniform(-480, 2400), r.uniform(880, 1200)
            fill(g, S([(x - 60, y), (x - 20, y - 8), (x + 50, y - 5), (x + 74, y + 4), (x + 10, y + 9)]), '#5a4a44', a=.55)
        for i in range(26):
            x, y = 560 + i * 34, 912 + (i % 2) * 26 + 8 * math.sin(i)
            E(g, x, y, 15, 6, '#6d7fa8', .6)
        B(g, -500, 1040, 2920, 40, '#5a4a44', k=.4)
        fill(g, R(-500, 1080, 2920, 340), ['#1c2a56', '#101838'] if not sang else ['#8fa2b0', '#6d8292'])
        if not sang:
            falloff(g, 1010, 900, 1300, '#0c1434', .52, .16, .5)
        if den:
            pool(g, 1010, 906, 420, 54, '#ffcf7a', .85)
        fade_top(g, 850, 864)

    def alive(g):
        if den:
            g.glow(1015, 262, 90, '#ffe0a0', .95, core=.18)
            g.glow(1015, 300, 420, '#ffc66e', .34)
            shaft(g, [(985, 256), (1045, 256), (1330, 900), (700, 900)], '#ffd68c', .26, 20)
        if roi:
            tuyet_roi(g, 120, gio=80, a=.95, r=4.)

    def near(g):
        fill(g, S([(-520, 1420), (-520, 1120), (-300, 1090), (-60, 1130), (60, 1230), (90, 1420)]), [truoc('#a5b5d6'), truoc('#5a6a90')])
        g.curve([(2100, -320), (2060, 300), (2130, 900), (2080, 1420)], 30, truoc('#7a6a50'))

    b.layer(.05, dan_kho(sky, y1=930), live=True)
    b.layer(.62, sheds)
    b.layer(.84, ship)
    b.layer(.95, lamp)
    b.layer(1., floor)
    b.layer(.96, tu_sang(alive), live=True)
    b.layer(1.6, near, blur=13)
    if den:
        b.light(1015, 270, 660, '#ffcb78', .62, flicker=.02, depth=.95)


# ================================================================ HC-BG-098
@asset('HC-BG-098', 'Bến cảng Piraeus mùa đông, cần cẩu im, xác tàu nghiêng xa', era='WW2', basis='cảng Piraeus, Hy Lạp, mùa đông đói 1941 tới 1942 dưới phong tỏa: kè đá, đường ray cẩu, cần cẩu cổng đứng im, xác tàu nằm nghiêng trong vũng, dãy nhà tân cổ điển trên đồi; vạch vôi xếp hàng trên kè', look='trung_tinh')
def piraeus(b, troi_='xam', khoi_tau=False, vach=True, tau_xa=False):
    """Mọi thứ nằm ngang và trống: bức tường dài bên trái chạy vào giữa, hai cần cẩu im trên nền trời xám, xác tàu nghiêng nhỏ ở chân trời. Mark: 'tuong' sát tường, 'giua', 'mep_nuoc' mép kè.
    troi_: 'xam' | 'mua' | 'hoang' một lần ló nắng; khoi_tau: vệt khói xa ngoài khơi; vach: vạch vôi xếp hàng; tau_xa: con tàu hiện ra ở chân trời."""
    b.floor = 896
    for k, x in dict(tuong=560, giua=950, mep_nuoc=1400).items():
        b.mark(k, x)
    hoang = troi_ == 'hoang'
    K = '#c4c6c4' if not hoang else '#e6bc98'

    def sky(g):
        nen_troi(g, ['#7a8590', '#a5adb2', '#cfcfc6', '#e6dfcc'] if not hoang else ['#7a6f8f', '#c48f8a', '#f0b98a', '#ffdca4'], [0, .4, .8, 1], -300, 640)
        for i in range(6):
            may_mem(g, 100 + i * 360, 40 + (i % 3) * 130, 1500, 200, '#6d7780' if i % 2 else '#f0ede2', .7, 1.4, 4.5, (i * 90, i * 61))
        if hoang:
            g.glow(1300, 600, 460, '#fff0c0', .9)
        else:
            g.glow(1330, 520, 420, '#fff6e0', .55)
        fill(g, S([(1540, 642), (1700, 616), (1900, 596), (2150, 572), (2440, 560), (2440, 644)]), mix('#7a8488', K, .5))
        mat_nuoc(g, 640, 915, ['#b9c0be', '#8f9a9c', '#66747a'] if not hoang else ['#f0c08f', '#a58082', '#5f5a72'], 'nước cảng', n=100, a=.4)
        # xác tàu hơi nước nằm nghiêng, đuôi chìm, mũi ghếch lên bãi cạn
        k = .16
        def wreck(q):
            with q.clip(R(1000, 300, 900, 362)):
                with q.at(1400, 700, rot=-11):
                    fill(q, L([(-300, 60), (-296, -58), (-150, -64), (40, -62), (170, -74), (262, -100), (236, -30), (206, 60)]), [mix('#6d5a54', K, k), mix('#3f383a', K, k)])
                    g_ = mix('#8a5a44', K, k)
                    for x, h in ((-210, 60), (-90, 44), (60, 70), (150, 40)):    # vệt gỉ chảy
                        q.line([(x, -50), (x - 3, -50 + h)], 12, g_, .5)
                    q.line([(-296, -58), (-150, -64), (40, -62), (170, -74), (262, -100)], 6, mix('#a59a8a', K, k))
                    for x in range(-130, 160, 42):
                        E(q, x, -36, 5, 5, mix('#22262c', K, k))
                    B(q, -120, -112, 150, 50, mix('#b5aa98', K, k), k=.25)
                    B(q, -100, -148, 86, 38, mix('#c4baa6', K, k), k=.25)
                    for x in range(-108, 20, 24):
                        B(q, x, -98, 13, 16, mix('#3a4248', K, k), k=0)
                    B(q, -36, -222, 38, 112, mix('#4a4448', K, k), k=.35)
                    B(q, -36, -200, 38, 20, mix('#8a4a3c', K, k), k=.3)
                    q.line([(130, -70), (126, -216)], 7, mix('#4a4448', K, k))
                    q.line([(126, -150), (196, -196)], 4, mix('#4a4448', K, k))
                    q.line([(126, -214), (258, -98)], 2, mix('#4a4448', K, .3))
                    q.line([(126, -214), (0, -214)], 2, mix('#4a4448', K, .3))
        soi_bong(g, wreck, 662, .55, h=130, mo=3.4, sy=-.62)
        wreck(g)
        for x0, x1, y, w in ((1120, 1640, 663, 5), (1090, 1230, 672, 3), (1500, 1700, 674, 3), (1240, 1460, 682, 2)):       # bọt nước quanh mạn chìm
            g.curve([(x0, y), (lerp(x0, x1, .3), y - 2), (lerp(x0, x1, .7), y + 2), (x1, y)], w, '#eef2ee', .7)
        if tau_xa:
            tau(g, 1010, 642, 150, 22, mix('#5a5f6a', K, .3), 1)

    def smoke_(g):
        if khoi_tau or tau_xa:
            smoke(g, 1000, 616, 180, 24, '#6d6a68', .5, 9, wind=170)

    def hillside(g):
        """Dãy nhà cảng tân cổ điển trên dốc phía trái, cửa đóng."""
        fill(g, S([(-520, 660), (-520, 420), (-200, 440), (200, 520), (560, 600), (800, 650), (820, 690), (-520, 700)]), mix('#8a8676', K, .35))
        r = g.rng('nhà cảng')
        for j, (y0, dx) in enumerate(((470, 0), (550, 40), (640, 10))):
            x = -500 + dx
            while x < 620 - (2 - j) * 210:
                w, h = r.uniform(70, 130), r.uniform(80, 130)
                yb = y0 + max(0, (x + 100) * .10)
                c = mix(r.choice(('#d9c4a0', '#cfa58a', '#e0d6c0', '#b5a58f', '#c9b0a0')), K, .30 - j * .08)
                B(g, x, yb - h, w, h + 40, c, k=.15)
                if r.random() < .5:
                    fill(g, L([(x - 5, yb - h), (x + w / 2, yb - h - 24), (x + w + 5, yb - h)]), shade(c, .12))
                else:
                    fill(g, L([(x - 6, yb - h), (x + 12, yb - h - 20), (x + w - 12, yb - h - 20), (x + w + 6, yb - h)]), mix('#a5644a', K, .3))
                for q in range(3):
                    for z in range(2):
                        B(g, x + w * (.13 + .29 * q), yb - h + 18 + z * 44, w * .15, 26, mix('#5a6a70', K, .3))
                x += w + r.uniform(-4, 14)

    def cranes(g):
        """Hai cần cẩu cổng đứng im trên ray, kho dài mái răng cưa phía sau tường."""
        for i in range(6):
            x = -500 + i * 170
            fill(g, L([(x, 700), (x, 560 + i * 8), (x + 60, 510 + i * 8), (x + 170, 560 + i * 8), (x + 170, 700)]), [mix('#8a8078', K, .2), mix('#6d655f', K, .15)])
        can_cau(g, 1130, 800, 560, mix('#59656c', K, .10), 1, 50, .30)
        can_cau(g, 1650, 806, 660, mix('#6d5a50', K, .06), 1, 62, .22)
        fill(g, L([(1010, 800), (2420, 806), (2420, 850), (1010, 836)]), [mix('#a59f92', K, .15), mix('#6d6a66', K, .05)])
        g.line([(1010, 800), (2420, 806)], 7, mix('#d3cdbe', K, .2))
        for x in range(1060, 2420, 150):
            E(g, x, 832, 13, 15, '#3a3e42')

    def wall(g):
        """Tường cảng dài thu nhỏ về giữa, cửa kho đóng, dây xích."""
        nen = L([(-900, 880), (300, 880), (980, 794), (1052, 798), (1500, 880), (1700, 1100), (-900, 1100)])       # mặt kè đỡ chân tường, che kín nước
        fill(g, nen, ['#9f998c', '#a59f92'], (0, 800), (0, 900))
        for u in (.25, .5, .75):
            g.line([(lerp(980, 300, u), lerp(797, 884, u)), (lerp(1080, 1420, u), lerp(806, 890, u))], 2.4, '#7a756a', .6)
        g.line([(1052, 799), (1500, 881)], 10, '#c9c2b2')
        soft(g, L([(300, 878), (980, 792), (1010, 806), (330, 912)]), '#2f2c2a', .34, 7)
        q = L([(-500, 380), (-500, 900), (300, 900), (980, 803), (980, 690), (300, 560)])
        fill(g, q, ['#c4b699', '#a59880'], (-500, 0), (980, 0))
        rubble(g, -500, 990, 372, 892, '#b5a88f', 80, 'tường cảng', q)
        tex(g, q, 'xuoc', 1.4, .4)
        g.poly([(-500, 362), (300, 545), (980, 684), (980, 700), (300, 572), (-500, 396)], '#d9cdb2')
        a = [(20, 885), (20, 560), (230, 596), (230, 890)]                       # cửa kho hai cánh đóng im
        fill(g, L([(6, 888), (6, 540), (246, 580), (246, 892)]), ['#d9cdb2', '#b5a88f'])
        fill(g, L(a), ['#4a6470', '#33464f'])
        for k in range(1, 8):
            u = k / 8
            g.line([(lerp(20, 230, u), lerp(562, 598, u)), (lerp(20, 230, u), lerp(886, 891, u))], 3 if k != 4 else 7, '#1f2c33', .8)
        g.curve([(90, 740), (126, 766), (164, 748)], 7, '#6d6a60')
        B(g, 116, 752, 22, 28, '#a58a4a', r=4)
        for x, y, w, h in ((380, 640, 70, 90), (560, 676, 50, 66), (700, 704, 36, 48)):   # vệt giấy đã bóc
            fill(g, L([(x, y), (x + w, y + 6), (x + w - 3, y + h), (x + 4, y + h - 5)]), ['#e0d8c4', '#c9beA5'], a=.8)

    def quay(g):
        """Mặt kè đá phiến, ray cẩu, vạch vôi dài và những chấm chỗ đứng."""
        fill(g, R(-500, 850, 2920, 560), ['#a59f92', '#7f7a72'])
        lat_da(g, Persp(1180, 560, 896), -2100, 1000, .86, 2.6, '#a59f92', 190, 8, 'kè Piraeus')
        for a, d in (((1010, 850), (1500, 1400)), ((1080, 850), (1720, 1400))):
            g.line([a, d], 13, '#5a5652')
            g.line([(a[0] - 3, a[1]), (d[0] - 4, d[1])], 4, '#d3d0c4')
        e = [(1530, 850), (1780, 1000), (2100, 1200), (2440, 1400)]              # mép kè
        fill(g, L(e + [(2440, 850)]), ['#7a878a', '#56646a'] if not hoang else ['#b58f86', '#6d6074'])
        g.line(e, 24, '#c9c2b2')
        g.line([(x - 10, y + 16) for x, y in e], 12, '#5a5650')
        if vach:
            g.curve([(300, 872), (640, 912), (1000, 960), (1300, 1050)], 13, '#fbf8ee', .92)
            for i in range(9):
                x = 330 + i * 78
                g.line([(x, 866 + i * 10 + 18), (x + 34, 862 + i * 10 + 12)], 7, '#fbf8ee', .75)
        for x, y, w in ((820, 1010, 130), (430, 960, 100), (1240, 922, 80)):
            fill(g, O(x, y, w, 11), [(K, .75), ('#8f9a9c', .5)])
        fade_top(g, 850, 864)

    def bollard(g):
        for x in (1556,):
            contact(g, x, 892, 50, 8)
            fill(g, S([(x - 34, 892), (x - 26, 844), (x - 44, 824), (x + 44, 824), (x + 26, 844), (x + 34, 892)]), ['#5a6066', '#2a2f34'])
        g.curve([(1580, 838), (1700, 878), (1860, 870)], 9, '#8f8464')

    def alive(g):
        lap_lanh(g, 1100, 1900, 660, 830, '#fff6e0' if not hoang else '#ffe2a8', .5, 26)
        r = g.rng('hải âu')
        for i in range(2):
            t = g.t * .10 + i * .5
            x, y = 700 + 620 * math.sin(t * 2 + i * 2), 260 + 60 * math.sin(t * 5) + i * 60
            w = 9 + 13 * abs(math.sin(g.t * 2.6 + i))
            for s in (-1, 1):
                g.curve([(x, y), (x + s * 16, y - w), (x + s * 34, y - w * .4)], 4, '#f7f6ee')
        for i in range(3):
            u = (g.t * .05 + i * .33) % 1.
            E(g, lerp(300, 1500, u), 880 + 30 * math.sin(i * 3.) + 5 * math.sin(u * 30), 13, 5, '#d9d0ba', .8 * math.sin(math.pi * u), rot=u * 700)

    b.layer(.05, dan_kho(sky, y1=930), live=True)
    b.layer(.10, tu_sang(smoke_), live=True)
    b.layer(.24, hillside)
    b.layer(.50, cranes)
    b.layer(.86, wall)
    b.layer(.96, bollard)
    b.layer(1., quay)
    b.layer(.70, tu_sang(alive), live=True)
    if troi_ == 'mua':
        b.layer(1.02, tu_sang(lambda g: (hat_mua(g, 180, a=.42), giot(g, -200, 1500, 880, 1060, 26))), live=True)
