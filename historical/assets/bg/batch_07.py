"""Bối cảnh lô 07: HC-BG-099 đến HC-BG-120. Ayvalık, Warsaw, Belfast, Franken, Liverpool, Amazon và các nơi hư cấu của phần tương lai.
Bộ vẽ: _kit, kit_a_canh, kit_a_nha và kit_b_nen. Phông vẽ màu trung tính; `look` đổi giờ và không khí."""
import numpy as np

from ...core.registry import asset
from .kit_b_nen import *


# ================================================================ HC-BG-099
@asset('HC-BG-099', 'Ngôi nhà Ayvalık có cây lựu, tưởng tượng và thật', era='WW2', basis='nhà đá tân cổ điển của cộng đồng Hy Lạp cũ ở Ayvalık, bờ Aegean Thổ Nhĩ Kỳ: mặt tiền hẹp, góc nhà và khung cửa đá sarımsak hồng, đầu hồi tam giác, mái ngói, cửa gỗ xanh; phố dốc nhìn xuống vịnh và đảo', look='trung_tinh')
def nha_ayvalik(b, tuong=False, gio='chieu', luu=True, cua_mo=False):
    """Ngôi nhà hẹp đứng một mình bên phải khung, phố dốc thả mắt xuống vịnh bên trái, cây lựu vươn cành đỏ ngang giữa. Mark: 'cay_luu', 'giua', 'cua' trước cửa xanh.
    tuong=True: bản tưởng tượng, nhà nhạt như giấy, viền loang, chỉ cửa và quả lựu còn màu; gio: 'chieu' | 'trua' | 'dem'; cua_mo: cửa hé, ánh vàng trong nhà."""
    b.floor = 896
    for k, x in dict(cay_luu=560, giua=950, cua=1330).items():
        b.mark(k, x)
    dem = gio == 'dem'

    def sky(g):
        troi(g, {'chieu': 'chieu', 'trua': 'ngay', 'dem': 'dem'}[gio], 600, 110, 2)
        if gio == 'chieu':
            mat_troi(g, 380, 470, 42, '#fff4cc', '#ffc070', .75)
        K = '#f0c49c' if gio == 'chieu' else '#d0e2e8' if not dem else '#31487c'
        for x0, x1, h, k in ((-500, 260, 120, .5), (240, 720, 80, .42), (640, 1160, 110, .56)):       # đảo ngoài vịnh
            fill(g, S([(x0, 600), (lerp(x0, x1, .2), 600 - h * .7), (lerp(x0, x1, .45), 600 - h), (lerp(x0, x1, .75), 600 - h * .55), (x1, 602)]), mix('#5a7a7a', K, k))
        mat_nuoc(g, 598, 1190, ['#e6b48c', '#8fa2ae', '#5f8294'] if gio == 'chieu' else ['#8fc4d6', '#4f9ab8', '#3a7fa0'] if not dem else ['#2c447e', '#1c2f62', '#142250'], 'vịnh Ayvalık', n=70, a=.4)
        for x, s in ((420, 1.), (690, .7)):                                      # thuyền nhỏ
            fill(g, L([(x - 34 * s, 640), (x + 38 * s, 640), (x + 28 * s, 653), (x - 26 * s, 653)]), '#f4ecd8')
            g.line([(x, 640), (x, 590 + 20 * (1 - s))], 3, '#6d5a48')
            fill(g, L([(x + 3, 594), (x + 3, 634), (x + 30 * s, 634)]), '#fbf6e6')

    def town(g):
        """Mái ngói đỏ xếp bậc xuống vịnh."""
        r = g.rng('mái dưới')
        for j, (y, x1) in enumerate(((676, 760), (736, 660), (800, 560))):
            x = -500 + j * 30
            while x < x1:
                w = r.uniform(110, 190)
                c = r.choice(('#e6d3ac', '#d9b89a', '#a5bcc4', '#e6c48c', '#cfa598'))
                hh = r.uniform(50, 86)
                B(g, x, y - hh * .5, w, 200, c, k=.18)
                fill(g, L([(x - 8, y - hh * .5), (x + 26, y - hh), (x + w - 26, y - hh), (x + w + 8, y - hh * .5)]), ['#c9704a', '#a5543a'])
                for q in range(3):
                    B(g, x + w * (.14 + .3 * q), y - hh * .5 + 18, w * .13, 30, '#5a6a74')
                x += w + r.uniform(-6, 16)
        for x, h in ((330, 150), (610, 180)):                                    # bách nhọn
            bach_duong(g, x, 790, h, '#4f6d4a', f'bách{x}', w=.15)
        if dem:
            nhuom(g, '#101c48', .5)

    def house(g):
        """Mặt tiền đá hai tầng: góc nhà đá hồng, đầu hồi tam giác, cửa xanh thấp ba bậc."""
        x, w, y = 1170, 460, 888
        da, ho = '#e0cfa8', '#c98a74'
        fill(g, R(x + w, 200, 900, 700), ['#cbb58e', '#a58f6c'])                  # nhà bên trong bóng
        rubble(g, x + w, 2420, 200, 888, '#c4ae88', 52, 'nhà bên')
        for q in range(2):
            cua_so(g, x + w + 130 + q * 260, 330, 110, 170, '#e6dcc4', ('#4a5a64', '#6d808a'), (2, 3), '#7a8f5a')
        body = R(x, 190, w, y - 190)
        fill(g, body, [shade(da, .10), da, shade(da, -.10)], (x, 0), (x + w, 0))
        rubble(g, x, x + w, 190, y, da, 58, 'đá mặt tiền', body)
        for i in range(12):                                                      # đá góc so le
            for sg in (0, 1):
                ww = 62 if i % 2 else 42
                B(g, x + (0 if not sg else w - ww), 196 + i * 58, ww, 52, shade(ho, .05 * (i % 2)), k=.18)
        for yy, h in ((520, 26), (186, 34)):
            B(g, x - 14, yy, w + 28, h, shade(ho, .16), k=.25)
        ap = (x + w / 2, 36)                                                     # đầu hồi
        fill(g, L([(x - 26, 190), (x + w + 26, 190), ap]), [shade(da, .14), shade(da, -.06)])
        for a in ((x - 34, 192), (x + w + 34, 192)):
            g.line([a, ap], 26, shade(ho, .10))
            g.line([(a[0], a[1] - 15), (ap[0], ap[1] - 15)], 13, '#b5623f')
        g.line([(x - 30, 192), (x + w + 30, 192)], 18, shade(ho, .10))
        fill(g, O(x + w / 2, 132, 26, 26), ['#4a5a64', '#6d808a'])
        g.c.drawPath(O(x + w / 2, 132, 26, 26), g.stroke_paint(shade(ho, .2), 9))
        for X in (x + 90, x + w - 200):                                          # hai cửa sổ tầng trên, chớp xanh
            B(g, X - 18, 256, 146, 226, shade(ho, .12), k=.15)
            cua_so(g, X, 274, 110, 196, '#f0e8d4', ('#4a5a64', '#7a909a'), (2, 3), '#4f86a0', '#ffd68a' if dem else None)
        for k in range(7):                                                       # lan can sắt nhỏ
            g.curve([(x + 60 + k * 26, 482), (x + 70 + k * 26, 452), (x + 80 + k * 26, 482)], 4, '#3a3e42')
        g.line([(x + 54, 450), (x + 250, 450)], 6, '#3a3e42')
        X = x + 58                                                               # cửa ra vào thấp, sơn xanh
        B(g, X - 26, 588, 190, 306, shade(ho, .14), k=.15)
        fill(g, L([(X - 38, 590), (X + 70, 546), (X + 178, 590)]), [shade(ho, .22), shade(ho, -.02)])
        fill(g, R(X, 616, 140, 262), ['#ffdf9a', '#e6a85c'] if cua_mo else ['#2f6d96', '#245478'])
        for k in ((0, 1) if not cua_mo else (1,)):
            cua_go(g, X + k * 70, 616, 70, 262, '#3f86b0', (1, 3), 1 - k, '#3f86b0', 0)
        for k in range(3):
            B(g, X - 50 - k * 18, 860 + k * 12, 240 + k * 36, 14, '#e0d3b8', k=.25)
        cua_so(g, x + 270, 640, 110, 150, '#f0e8d4', ('#4a5a64', '#7a909a'), (2, 2), '#4f86a0', '#ffd68a' if dem else None)
        contact(g, x + w / 2, 890, w * .6, 9)
        chum(g, x + 250, 892, 74, '#b56a48')
        foliage(g, x + 250, 800, 44, 32, '#6d8f4c', 'chậu cửa', 50, 11)
        for i in range(8):
            E(g, x + 220 + i * 9, 786 + (i % 3) * 13, 7, 6, '#e0506a')
        if dem:
            nhuom(g, '#101c48', .44)
            warm(g, x + 300, 720, 330, '#ffb45e', .42)
        if tuong:                                                                # nhạt như giấy, rìa loang
            nhuom(g, '#fdf8ec', .60)
            fill(g, R(X, 616, 140, 262), [('#3f8fc4', .85), ('#2f6d96', .85)])
            g.line([(X + 70, 616), (X + 70, 878)], 4, '#fdf8ec')

    def tree(g):
        """Cây lựu thân vặn bên trái, cành vươn ngang trên đầu người, quả đỏ."""
        if not luu:
            return
        c = '#7a624c'
        canh(g, [(360, 900), (390, 760), (340, 620), (400, 470), (430, 330)], 62, 30, c)
        cs = (((392, 480), (520, 380), (690, 340), (860, 300), (1000, 300)), ((350, 600), (230, 470), (90, 400), (-40, 380)), ((425, 340), (520, 220), (640, 150), (760, 120)), ((425, 350), (340, 220), (200, 140)), ((560, 366), (640, 260), (760, 220)))
        for q in cs:
            canh(g, q, 26, 7, c, van=False)
        r = g.rng('lá lựu')
        for q in cs:
            for k in range(26):
                u = r.uniform(.15, 1.) * (len(q) - 1)
                i = min(len(q) - 2, int(u))
                x, y = lerp(q[i][0], q[i + 1][0], u - i), lerp(q[i][1], q[i + 1][1], u - i)
                for _ in range(6):
                    E(g, x + r.uniform(-58, 58), y + r.uniform(-52, 40), 20, 6.5, shade(r.choice(('#6d9448', '#7fa552', '#55803f')), r.uniform(-.16, .18)), rot=r.uniform(-70, 70))
            for k in range(4):
                u = r.uniform(.3, 1.) * (len(q) - 1)
                i = min(len(q) - 2, int(u))
                x, y = lerp(q[i][0], q[i + 1][0], u - i) + r.uniform(-20, 20), lerp(q[i][1], q[i + 1][1], u - i) + r.uniform(40, 66)
                g.line([(x, y - 40), (x, y - 18)], 4, c)
                fill(g, O(x, y, 25, 24), ['#ef6a52', '#c42f38', '#8f1f30'], (x - 14, y - 18), (x + 12, y + 22))
                fill(g, L([(x - 9, y + 20), (x - 12, y + 34), (x - 3, y + 27), (x, y + 36), (x + 4, y + 27), (x + 12, y + 34), (x + 9, y + 20)]), '#b5403a')
                E(g, x - 8, y - 9, 7, 5, '#ffd0b8', .8)
        if dem:
            nhuom(g, '#101c48', .42)
        if tuong:
            nhuom(g, '#fdf0e0', .26)

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#d3c3a0', '#a5946f'])
        lat_da(g, Persp(620, 560, 896), -900, 2600, .86, 2.6, '#cfc0a0', 104, 11, 'phố dốc')
        fill(g, L([(560, 852), (1100, 852), (900, 1010), (120, 1010)]), [('#5a4a50', .28), ('#5a4a50', .04)])
        r = g.rng('hoa rụng')
        for _ in range(26):
            E(g, r.uniform(120, 1050), r.uniform(870, 1010), 8, 4, '#d9503a', .85)
        if dem:
            nhuom(g, '#101c48', .44)
        if tuong:
            nhuom(g, '#fdf8ec', .45)
        fade_top(g, 850, 864)

    def alive(g):
        lap_lanh(g, 100, 700, 614, 760, '#fff0c8' if not dem else '#cfe0ff', .7, 24)
        for i in range(4):
            r = g.rng(f'lá{i}')
            u = (g.t * r.uniform(.08, .12) + r.random()) % 1.
            E(g, 700 + r.uniform(-200, 240) + 40 * math.sin(u * 9 + i), 380 + 500 * u, 10, 4, '#e0563e', math.sin(math.pi * u) ** .5, rot=u * 500)
        if tuong:
            for i in range(5):
                g.glow((g.t * 12 + i * 600) % 3000 - 500, 820 - (i % 2) * 460, 420, '#fffaf0', .50, sy=.34)

    b.layer(.05, dan_kho(sky, y1=1190), live=True)
    b.layer(.42, town)
    b.layer(.92, house)
    b.layer(.96, tree)
    b.layer(1., floor)
    b.layer(.70, tu_sang(alive), live=True)
    if gio == 'chieu':
        b.light(380, 470, 900, '#ffd08a', .30, depth=.05)
    if dem:
        b.light(1400, 700, 520, '#ffbe6a', .5, depth=.92)


# ================================================================ HC-BG-100
@asset('HC-BG-100', 'Phòng sấy giấy, dây phơi hàng trăm tờ, cửa sổ lớn', era='WW2', basis='phòng phục hồi hồ sơ ở Warsaw, 1946 tới 1951, sau khi đào được hòm tôn và bình sữa của nhóm lưu trữ khu Do Thái: tờ giấy ướt kẹp dây phơi, bàn dài lót giấy thấm; chữ trên giấy chỉ là vạch', look='trung_tinh')
def phong_say(b, gio='sang', to=True, binh=True):
    """Ánh sáng ngược: cửa sổ công xưởng choán hết tường sau, hàng trăm tờ giấy ngả vàng treo trên dây hút từ hai bên vào giữa như cánh buồm. Mark: 'ban' đầu bàn dài bên trái, 'giua', 'binh_sua' cạnh bình sữa.
    gio: 'sang' | 'chieu' | 'dem' (đèn treo); to: giấy trên dây; binh: bình sữa và hòm tôn."""
    b.floor = 896
    for k, x in dict(ban=560, giua=960, binh_sua=1400).items():
        b.mark(k, x)
    dem = gio == 'dem'
    P = Persp(960, 500, 896)

    def sky(g):
        g.vgrad(-500, -300, 2920, 1200, {'sang': ['#cfe2ec', '#f4f4ea', '#fbeccc'], 'chieu': ['#c99a94', '#f4bc88', '#ffe0a4'], 'dem': ['#16224a', '#26386c', '#3a5088']}[gio])
        r = g.rng('nhà đổ xa')
        K = {'sang': '#e6e4d6', 'chieu': '#f0c090', 'dem': '#2c4078'}[gio]
        x = 380
        while x < 1560:                                                          # tường nhà cháy và giàn giáo mới ngoài cửa sổ
            w, h = r.uniform(60, 110), r.uniform(80, 220)
            p = [(x, 700), (x, 700 - h)]
            for k in range(5):
                p.append((x + w * (k + 1) / 6, 700 - h + r.uniform(-24, 40)))
            fill(g, L(p + [(x + w, 700 - h * .8), (x + w, 700)]), mix('#a58f84', K, .58))
            for q in range(2):
                for z in range(int(h / 60)):
                    B(g, x + 14 + q * 30, 700 - h + 34 + z * 52, 14, 24, mix('#7a6a68', K, .45))
            x += w + r.uniform(4, 40)
        for k in range(4):
            g.line([(1290 + k * 34, 700), (1290 + k * 34, 480)], 4, mix('#8a7058', K, .4))
        for k in range(5):
            g.line([(1280, 500 + k * 46), (1400, 500 + k * 46)], 4, mix('#8a7058', K, .4))

    def room(g):
        wn = R(430, 60, 1060, 620)
        w = cut(R(-500, -300, 2920, 1190), wn)
        c = '#cdbfa2'
        fill(g, w, [shade(c, -.22), shade(c, .02), shade(c, -.20)], (-200, 0), (2100, 0))
        tex(g, w, 'xuoc', 1.4, .35)
        for sg, X in ((-1, 430), (1, 1490)):                                     # hai vách bên chạy ra trước
            xo = -500 if sg < 0 else 2420
            fill(g, L([(X - sg * -110, -20), (X - sg * -110, 760), (xo, 1250), (xo, -300)]), [shade(c, -.10), shade(c, -.34)], (X, 0), (xo, 0))
            g.line([(X + sg * 110, -20), (X + sg * 110, 760)], 5, shade(c, -.4), .6)
            g.line([(X + sg * 110, 640), (xo, 960)], 12, shade(c, -.36), .7)
        fill(g, L([(320, -20), (1600, -20), (2420, -300), (-500, -300)]), [shade(c, -.05), shade(c, -.3)])
        for i in range(6):                                                       # cửa sổ công xưởng nan thép
            B(g, 430 + i * 212 - 8, 60, 16, 620, '#5a6468', k=.2)
        for i in range(25):
            g.line([(430 + i * 42.4, 60), (430 + i * 42.4, 680)], 3, '#6d777a', .9)
        for j in range(7):
            B(g, 430, 60 + j * 103 - 4, 1060, 8, '#5a6468', k=.2)
        B(g, 400, 676, 1120, 26, '#a59880', k=.3)
        for i in range(10):                                                      # lò sưởi nước dưới cửa sổ
            for k in range(8):
                if i in (1, 4, 8):
                    B(g, 460 + i * 104 + k * 13, 720, 10, 110, '#b5aa94', r=4, k=.35)
        if dem:
            falloff(g, 960, 380, 1300, '#101834', .5, .25)

    def lines(g):
        """Dây phơi: 7 hàng so le theo chiều sâu, giấy ngả nhiều sắc, có nét mực."""
        if not to:
            return
        r = g.rng('tờ giấy')
        for n, s in enumerate((.30, .38, .48, .60, .75, .94, 1.18)):
            Y = (640, 590, 640, 600, 640, 610, 650)[n]
            a, d = P(-900, Y, s), P(900, Y, s)
            x0 = max(a[0], -480)
            x1 = min(d[0], 2400)
            sag = 26 * s
            f = lambda x: a[1] + sag * (1 - ((x - 960) / (d[0] - 960)) ** 2)
            g.curve([(x0 + (x1 - x0) * k / 8, f(x0 + (x1 - x0) * k / 8)) for k in range(9)], max(1.4, 3 * s), '#5a4c40')
            x = x0
            while x < x1:
                w, h = r.uniform(62, 88) * s, r.uniform(96, 130) * s
                if s > .7 and 700 < x < 1220 and r.random() < .55:
                    x += w * 1.2
                    continue
                c = r.choice(('#fbf3dc', '#f4e6c0', '#ead3a0', '#fbf6e8', '#e6c890', '#dcc4a0'))
                y = f(x + w / 2)
                sk = r.uniform(-5, 5) * s
                p = L([(x, y), (x + w, y + r.uniform(-2, 2)), (x + w + sk, y + h), (x + w * .5 + sk, y + h + r.uniform(-6, 6) * s), (x + sk, y + h - 3 * s)])
                fill(g, p, [(c, .96), (shade(c, -.08), .92)])
                for k in range(5):
                    g.line([(x + w * .14 + sk * .3, y + h * (.18 + .15 * k)), (x + w * (r.uniform(.5, .88)) + sk * .3, y + h * (.18 + .15 * k))], max(.8, 1.8 * s), '#7a6a5a', .55)
                if r.random() < .3:
                    E(g, x + w * r.uniform(.2, .8), y + h * r.uniform(.3, .8), w * .22, h * .12, '#b58a50', .30)
                for q in (.2, .8):
                    B(g, x + w * q - 2.4 * s, y - 7 * s, 5 * s, 15 * s, '#a5764a')
                x += w * r.uniform(1.03, 1.22)
        if dem:
            falloff(g, 960, 420, 1300, '#101834', .42, .3)

    def table(g):
        """Bàn dài lót giấy thấm bên trái, bình sữa và hòm tôn bên phải."""
        ban(g, -300, 890, 740, 172, '#8a6a4a', 30, 16, 0, 20)
        fill(g, L([(-280, 700), (420, 700), (436, 718), (-300, 718)]), ['#fbf6e8', '#dccfae'])
        r = g.rng('chồng giấy')
        for x in (-170, 0, 150, 300):
            for k in range(5):
                with g.at(x + r.uniform(-8, 8), 704 - k * 5, rot=r.uniform(-7, 7)):
                    B(g, -46, -7, 92, 7, shade('#f0deb4', r.uniform(-.1, .1)), k=.1)
        fill(g, S([(60, 700), (54, 664), (118, 664), (112, 700)]), ['#dfe8ea', '#8fa5ad'])
        for k in range(4):
            g.line([(74 + k * 9, 668), (66 + k * 15, 610 + k * 5)], 4, ('#8a5a3a', '#c9a050')[k % 2])
        if binh:
            x, y = 1610, 890                                                     # bình sữa nhôm hoen gỉ
            contact(g, x, y, 80, 10)
            fill(g, S([(x - 62, y), (x - 66, y - 60), (x - 66, y - 170), (x - 40, y - 214), (x - 36, y - 246), (x + 36, y - 246), (x + 40, y - 214), (x + 66, y - 170), (x + 66, y - 60), (x + 62, y)]), ['#d6dadb', '#9aa3a6', '#5f686c'], (x - 60, 0), (x + 66, 0))
            for yy in (y - 24, y - 150, y - 206):
                g.curve([(x - 62, yy), (x, yy + 9), (x + 62, yy)], 5, '#6d767a', .8)
            B(g, x - 48, y - 262, 96, 22, '#aeb6b8', r=6, k=.35)
            for k in (-1, 1):
                g.curve([(x + k * 62, y - 176), (x + k * 92, y - 160), (x + k * 66, y - 128)], 8, '#7a8488')
            rr = g.rng('gỉ')
            for _ in range(12):
                E(g, x + rr.uniform(-50, 50), y - rr.uniform(10, 190), rr.uniform(4, 13), rr.uniform(4, 16), '#a5603a', .5)
            hom(g, 1810, 890, 220, 110, '#8f8f88')
        if dem:
            falloff(g, 960, 500, 1300, '#101834', .4, .3)

    def floor(g):
        floor_planks(g, 850, 1400, 960, 500, '#b5946a', 120, key='sàn sấy')
        for i in range(5):                                                       # nắng cửa sổ đổ về phía máy
            x = 470 + i * 212
            fill(g, L([(x, 850), (x + 180, 850), (960 + (x + 180 - 960) * 1.9, 1240), (960 + (x - 960) * 1.9, 1240)]), [('#fff4d4' if not dem else '#6d8ad0', .55 if not dem else .2), ('#fff4d4', .05)])
        if dem:
            falloff(g, 960, 920, 1100, '#101834', .5, .2, .5)
            pool(g, 960, 930, 520, 60, '#ffce84', .5)
        fade_top(g, 850, 862)

    def alive(g):
        for i in range(5):                                                       # giọt nước nhỏ và một hàng tờ gần đung đưa
            u = (g.t * .45 + i * .23) % 1.
            x = 520 + i * 230
            if u < .7:
                E(g, x, 330 + 550 * (u / .7) ** 2, 2.6, 6, '#eaf6fa', .9)
        g.glow(960, 360, 800, '#fff6dc' if not dem else '#4a64a8', .30 if not dem else .05, sy=.7)
        bui(g, 460, 1460, 180, 860, 40, '#fffbe8', .8)
        if dem:
            quang_den(g, 960, 250, 1.3, '#ffd08a', .7)

    def front(g):
        """Một hàng tờ lớn sát máy, đung đưa rất nhẹ (chỉ ở mép trên khung)."""
        if to:
            for i, x in enumerate((-60, 90, 1690, 1850)):
                a = 1.6 * math.sin(g.t * .9 + i)
                with g.at(x, -20, rot=a):
                    p = L([(0, 0), (130, 0), (126, 206), (64, 212), (4, 204)])
                    fill(g, p, ['#fffaf0', '#f0dcb0'])
                    for k in range(7):
                        g.line([(18, 34 + k * 24), (110 - (k * 17) % 40, 34 + k * 24)], 3, '#7a6a5a', .5)

    b.layer(.06, sky)
    b.layer(.82, room)
    b.layer(.84, lines)
    if dem:
        b.layer(.86, lambda g: den_treo(g, 960, -300, 250, 1.3))
    b.layer(.94, table)
    b.layer(1., floor)
    b.layer(.90, tu_sang(alive), live=True)
    b.layer(.99, tu_sang(front), live=True)
    b.light(960, 360, 1000, '#fff2d0' if not dem else '#ffd08a', .36, depth=.82)


# ================================================================ HC-BG-101
@asset('HC-BG-101', 'Bãi gạch vụn Muranów, móng nhà mới, máy xúc', era='WW2', basis='khu Muranów, Warsaw, 1949 tới 1951: khu mới dựng trên nền gạch vụn của khu Do Thái bị san phẳng, bờ đất gạch cao vài mét, tường gạch đúc từ gạch vụn, tháp nhà thờ thánh Augustine đứng trơ; máy xúc gàu cáp và giàn giáo gỗ', look='med_lang_chieu')
def muranow(b, nam=1950, bui_=True, dao=True):
    """Đồi gạch vụn chiếm nửa dưới nghiêng từ trái cao xuống phải, tháp nhà thờ mảnh đơn độc trên trời, tường nhà mới mọc lên phía phải. Mark: 'ho_dao' mép hố đào, 'giua', 'mong' cạnh móng mới.
    nam: 1946 chỉ có gạch vụn | 1950 máy xúc, móng, giàn giáo; bui_: bụi đỏ; dao: hố đào có hòm tôn lộ một góc."""
    b.floor = 896
    for k, x in dict(ho_dao=600, giua=960, mong=1360).items():
        b.mark(k, x)
    moi = nam >= 1949
    K = '#ecd3b4'

    def sky(g):
        nen_troi(g, ['#9db2bd', '#c9cfc6', '#ecdabc', '#f4dfba'], [0, .4, .8, 1], -300, 660)
        for i in range(5):
            may_mem(g, 200 + i * 400, 60 + (i % 3) * 110, 1500, 170, '#fff8e8' if i % 2 else '#a5a9a6', .6, 1.2, 5., (i * 80, i * 57))
        r = g.rng('chân trời Warsaw')
        fill(g, R(-500, 630, 2920, 560), [mix('#a5806a', K, .45), mix('#a5684f', K, .2)])
        for _ in range(260):
            x, y = r.uniform(-500, 2420), 640 + 250 * r.random()
            B(g, x, y, r.uniform(8, 30), r.uniform(3, 7), mix(r.choice(('#b57a62', '#d9b8a0', '#8f6a5a')), K, .35), a=.7)
        for i in range(40):                                                      # tường cháy thấp thưa tít xa
            x = -480 + i * 74 + r.uniform(-20, 20)
            h = r.uniform(10, 60)
            fill(g, L([(x, 634), (x, 634 - h), (x + 16, 634 - h * r.uniform(.6, 1.2)), (x + 40, 634 - h * .5), (x + 46, 634)]), mix('#9a7a6c', K, .5))
        x, c = 690, mix('#8f6a5a', K, .26)                                       # tháp nhà thờ đơn độc
        B(g, x - 28, 250, 56, 390, c, k=.2)
        fill(g, L([(x - 34, 252), (x, 128), (x + 34, 252)]), mix('#5a6a6a', K, .26))
        for y in (280, 360, 450):
            fill(g, L([(x - 9, y + 46), (x - 9, y + 14), (x, y), (x + 9, y + 14), (x + 9, y + 46)]), mix('#4a4044', K, .25))
        for y in (264, 344, 434):
            B(g, x - 33, y, 66, 7, shade(c, .15))
        fill(g, L([(x + 28, 640), (x + 28, 510), (x + 110, 470), (x + 190, 512), (x + 190, 640)]), c)

    def newtown(g):
        """Khối nhà ba tầng đang xây, giàn giáo gỗ, cần trục."""
        if not moi:
            r = g.rng('tường đổ')
            for x, h in ((1240, 170), (1420, 260), (1640, 200), (1860, 300)):
                p = [(x, 860), (x, 860 - h * .8), (x + 30, 860 - h), (x + 70, 860 - h * .72), (x + 120, 860 - h * .9), (x + 170, 860 - h * .4), (x + 180, 860)]
                fill(g, L(p), ['#b5806a', '#8a5c4c'])
                bricks(g, x, x + 180, 860 - h, 860, '#a5705c', 26, 12, f'đổ{x}', path=L(p))
                B(g, x + 48, 860 - h * .62, 34, 54, '#e6cfb0')
            return
        x, y = 1300, 850
        c = '#c98f76'
        for i, (w, h) in enumerate(((300, 330), (300, 250), (400, 150))):
            X = x + (0, 300, 600)[i]
            q = R(X, y - h, w, h + 60)
            fill(g, q, [shade(c, .10), shade(c, -.14)])
            bricks(g, X, X + w, y - h, y + 60, c, 32, 15, f'tường mới{i}', path=q)
            for z in range(int(h / 104)):
                for k in range(3):
                    B(g, X + 34 + k * 88, y - h + 30 + z * 104, 46, 62, '#5a4a48')
                    B(g, X + 28 + k * 88, y - h + 22 + z * 104, 58, 10, '#e6dcc6')
        g.line([(x, y - 330), (x + 300, y - 330)], 11, '#e6dcc6')
        for k in range(8):                                                       # giàn giáo gỗ
            X = x - 34 + k * 92
            g.line([(X, y + 40), (X, y - 380 + (k // 4) * 80)], 9, '#a5855c')
        for z in range(4):
            g.line([(x - 50, y - 60 - z * 92), (x + 330 + (z < 3) * 270, y - 60 - z * 92)], 11, '#c4a272')
            if z < 3:
                g.line([(x - 34 + z * 92, y - 60 - z * 92), (x + 58 + z * 92, y - 152 - z * 92)], 6, '#a5855c')
        for X, Y in ((x + 60, y - 244), (x + 210, y - 336), (x + 430, y - 152)):
            bong_nguoi(g, X, Y, 66, '#5a6470', f'thợ{X}')
        X = 1840                                                                 # cần trục tháp
        gian_thep(g, (X, y), (X, 70), 30, 16, '#6d6358', 4)
        gian_thep(g, (X + 200, 96), (X - 520, 84), 24, 20, '#6d6358', 4)
        g.line([(X, 10), (X - 500, 84)], 3, '#5a5048')
        g.line([(X, 10), (X + 190, 90)], 3, '#5a5048')
        g.line([(X, 70), (X, 10)], 9, '#6d6358')
        g.line([(X - 380, 96), (X - 380, 360)], 3, '#5a5048')
        B(g, X - 420, 360, 80, 34, '#a5644a', k=.3)

    def hill(g):
        """Sườn gạch vụn lớp lớp, hố đào có thang và dây."""
        p = [(-520, 560), (-260, 590), (0, 640), (250, 700), (520, 770), (800, 822), (1080, 850), (1500, 862), (2440, 866), (2440, 1100), (-520, 1100)]
        fill(g, S(p), ['#c98a6d', '#a5684f', '#8a5442'], (0, 560), (0, 900))
        r = g.rng('gạch vụn')
        top = lambda x: np.interp(x, [q[0] for q in p[:9]], [q[1] for q in p[:9]])
        for _ in range(900):
            x = r.uniform(-500, 2420)
            t = top(x)
            y = t + 4 + (900 - t) * r.random() ** .8
            k = .5 + (y - 560) / 420
            with g.at(x, y, rot=r.uniform(-50, 50)):
                c = r.choice(('#c97f62', '#b56a50', '#d9a586', '#a5604a', '#cfc0ac', '#8f5442'))
                fill(g, R(-10 * k, -4.6 * k, 20 * k, 9 * k), [shade(c, .16), shade(c, -.18)])
        for x, y, l, a in ((60, 700, 210, -24), (330, 780, 160, 14), (-180, 660, 190, 32), (560, 806, 120, -34)):
            with g.at(x, y, rot=a):                                              # dầm sắt cong thò ra
                g.curve([(-l / 2, 0), (0, -9), (l / 2, 6)], 9, '#5a4a48')
        if moi:                                                                  # máy xúc gàu cáp đứng trên sườn
            x, y = 300, 716
            for k in range(2):
                fill(g, S([(x - 96, y + 26), (x - 86, y - 6), (x + 86, y - 6), (x + 98, y + 26), (x + 84, y + 44), (x - 84, y + 44)]), ['#5a5450', '#2f2b2c'])
            for k in range(6):
                E(g, x - 70 + k * 28, y + 20, 11, 11, '#8a8078')
            B(g, x - 96, y - 118, 170, 108, '#c9a044', r=5, k=.28)
            B(g, x + 14, y - 104, 48, 54, '#4a5a62', k=.2)
            fill(g, L([(x - 100, y - 116), (x - 84, y - 138), (x + 66, y - 138), (x + 82, y - 116)]), '#8f7030')
            B(g, x - 74, y - 176, 17, 44, '#4a4040')
            gian_thep(g, (x + 60, y - 40), (x + 270, y - 250), 26, 8, '#8f7030', 5)
            g.line([(x + 166, y - 146), (x + 300, y - 60)], 17, '#a5823a')
            fill(g, L([(x + 282, y - 84), (x + 336, y - 64), (x + 330, y - 10), (x + 280, y - 24)]), ['#7a7068', '#3f3a3a'])
            for q in ((x + 264, y - 252), (x + 276, y - 246)):
                g.line([(x - 40, y - 138), q, (x + 308, y - 72)], 2.4, '#3a3432')
        if dao:                                                                  # hố đào
            x, y = 760, 858
            fill(g, S([(x - 130, y), (x - 96, y - 30), (x + 60, y - 34), (x + 130, y - 6), (x + 96, y + 24), (x - 90, y + 26)]), ['#4f2f28', '#2f1c1c'])
            with g.at(x + 10, y + 8, rot=-9):
                B(g, -44, -34, 88, 36, '#a5aaa6', k=.35)
                g.line([(-44, -24), (44, -24)], 3, '#6d7270')

    def floor(g):
        fill(g, R(-500, 846, 2920, 560), ['#b57a60', '#8f5d48'])
        tex(g, R(-500, 846, 2920, 560), 'dat', 1.3, .35)
        r = g.rng('gạch gần')
        for _ in range(420):
            x, y = r.uniform(-490, 2410), 866 + 440 * r.random() ** 1.2
            if 660 < x < 1260 and 886 < y < 936:
                continue
            k = lerp(.8, 2.1, (y - 866) / 440)
            with g.at(x, y, rot=r.uniform(-40, 40)):
                c = r.choice(('#c97f62', '#b56a50', '#d9a586', '#a5604a', '#d3c4b0'))
                w = r.uniform(10, 17)
                fill(g, R(-w * k, -6 * k, 2 * w * k, 12 * k), [shade(c, .20), shade(c, -.10)])
                fill(g, R(-w * k, 4 * k, 2 * w * k, 5 * k), shade(c, -.38))
        fill(g, S([(620, 890), (960, 880), (1330, 892), (1360, 930), (980, 946), (600, 932)]), [('#d3a88c', .7), ('#c4977a', .6)])
        fade_top(g, 846, 866)

    def found(g):
        """Móng mới: thành bê tông thấp, sắt chờ, cọc giăng dây."""
        if not moi:
            return
        x = 1450
        fill(g, L([(x, 896), (x, 812), (2420, 800), (2420, 896)]), ['#d6d0c2', '#a59e90'])
        fill(g, L([(x, 812), (x + 34, 792), (2420, 780), (2420, 800)]), '#e6e0d3')
        for i in range(12):
            X = x + 34 + i * 74
            g.curve([(X, 796), (X + 3, 730), (X - 4, 690 + (i % 3) * 14)], 6, '#8a4a34')
        for X in (1260, 1420):
            g.line([(X, 896), (X, 826)], 10, '#c4a272')
        g.line([(1260, 838), (1420, 834)], 3, '#f4ecd8')

    def dust(g):
        if bui_:
            for i in range(6):
                x = (g.t * 20 + i * 520) % 3000 - 500
                g.glow(x, 800 - (i % 3) * 60, 380, '#ecc4a4', .24, sy=.22)
            bui(g, 200, 1700, 560, 890, 34, '#f4d8bc', .7)
        if moi:
            smoke(g, 234, 546, 150, 18, '#8f8a86', .30, 6)

    b.layer(.05, dan_kho(sky, y1=1190), live=True)
    b.layer(.56, newtown)
    b.layer(.80, hill)
    b.layer(.94, found)
    b.layer(1., floor)
    b.layer(.86, tu_sang(dust), live=True)
    b.light(300, 160, 1100, '#ffe6b8', .22, depth=.06)


# ================================================================ HC-BG-102
@asset('HC-BG-102', 'Phòng học lén dưới tầng hầm', era='WW2', basis='lớp học bí mật trong khu Do Thái Warsaw, xuân 1941, khi việc dạy học bị cấm: tầng hầm nhà gạch, trần thấp có ống nước, cửa sổ con ngang mặt phố, một ngọn đèn dầu, thùng gỗ làm bàn', look='trung_tinh')
def hoc_len(b, tre_em=False, gio='dem', den=True):
    """Trần thấp đè xuống, cầu thang gỗ chạy chéo từ phải lên cánh cửa hé, vòng đèn dầu nhỏ giữa mấy thùng gỗ, ô cửa sổ con sát trần có bóng chân đi ngang. Mark: 'cua_so' dưới ô cửa, 'den' cạnh vòng đèn, 'cau_thang'.
    tre_em: vài em nhỏ ngồi nền trong bóng tối; gio: 'dem' | 'ngay' sáng lọt qua cửa con; den: đèn dầu."""
    b.floor = 896
    for k, x in dict(cua_so=540, den=930, cau_thang=1330).items():
        b.mark(k, x)
    ngay = gio == 'ngay'

    def street(g):
        g.vgrad(-500, -300, 2920, 900, ['#c4d3de', '#eef0e8'] if ngay else ['#31467c', '#5a74ac'])
        B(g, 300, 300, 400, 90, '#8a8680' if ngay else '#2a3a68')

    def feet(g):
        """Bóng chân người qua phố, chỉ thấy tới đầu gối."""
        for i in range(2):
            u = (g.t * .07 + i * .55) % 1.
            x = lerp(300, 700, u)
            for k in (0, 1):
                q = 15 * math.sin(g.t * 4 + k * math.pi + i)
                g.line([(x + q * .4, 210), (x + q, 300)], 15, '#20283e')
                E(g, x + q + 7, 304, 14, 6, '#20283e')

    def wall(g):
        wn = R(380, 206, 230, 104)
        w = cut(R(-500, -300, 2920, 1190), wn)
        c = '#a5735a'
        fill(g, w, [shade(c, -.28), c, shade(c, -.20)], (0, 100), (0, 880))
        bricks(g, -500, 2420, 150, 886, c, 58, 24, 'tường hầm', path=w)
        p = L([(-500, 420), (-120, 392), (60, 404), (96, 448), (190, 440), (236, 500), (216, 548), (286, 590), (262, 660), (180, 676), (150, 742), (20, 736), (-40, 780), (-500, 800)])
        fill(g, p, [shade('#cfc0a4', -.05), shade('#cfc0a4', -.22)])             # mảng vữa còn sót
        tex(g, p, 'xuoc', 1.3, .4)
        B(g, 352, 186, 286, 24, '#6d6258', k=.3)
        B(g, 346, 306, 298, 26, '#8a7d6c', k=.3)
        fill(g, wn, [('#e6eef0', .25), ('#c9d6dc', .15)])
        for i in range(5):
            B(g, 402 + i * 46, 206, 9, 104, '#2c2c30')
        # trần xà gỗ thấp và ống nước
        fill(g, R(-500, -300, 2920, 440), ['#2a1e1a', '#4a362a'])
        for x in range(-460, 2420, 250):
            fill(g, L([(960 + (x - 960) * 1.6, -300), (960 + (x + 70 - 960) * 1.6, -300), (x + 70, 150), (x, 150)]), ['#5a4030', '#7a5a42'])
        B(g, -500, 136, 2920, 34, '#6d4f3a', k=.3)
        for y, wd in ((196, 20), (232, 12)):
            g.line([(700, y), (2420, y + 10)], wd, '#6d6a62')
            g.line([(700, y - wd * .25), (2420, y + 10 - wd * .25)], wd * .25, '#b5b0a2', .7)
        g.line([(700, 196), (700, 890)], 20, '#6d6a62')
        for y in (330, 640):
            B(g, 684, y, 32, 18, '#8a867a', k=.3)
        falloff(g, 930, 700, 1080, '#0e0a12', .62, .16)

    def stairs(g):
        """Cầu thang gỗ chéo bên phải, cửa hé ở đầu cầu thang."""
        X0, Y0, X1, Y1 = 1390, 892, 1770, 452
        falloff(g, 930, 760, 1080, '#0e0a12', .30, .2)
        B(g, X1 - 30, 436, 760, 22, '#8a6444', k=.3)                             # chiếu nghỉ trước cửa
        fill(g, R(X1 - 30, 458, 760, 440), ['#4a342a', '#2c201c'])
        planks_v(g, X1 - 30, X1 + 730, 458, 892, 52, '#5f4534', key='vách gầm')
        x = 1716
        fill(g, R(x - 18, 166, 202, 272), ['#5a4030', '#4a3428'])
        fill(g, R(x, 182, 166, 256), ['#ffe2a0', '#e6ac60'] if not ngay else ['#f4f8f2', '#d3dedc'])
        fill(g, L([(x + 46, 182), (x + 166, 182), (x + 166, 438), (x + 46, 452)]), ['#8a6446', '#6d4c36'])
        for k in (76, 106, 136):
            g.line([(x + k, 184), (x + k, 442)], 3, '#4f3626')
        E(g, x + 62, 318, 7, 7, '#e0b85e')
        n = 9
        for i in range(n):
            u, v = i / n, (i + 1) / n
            x0, x1 = lerp(X0, X1, u), lerp(X0, X1, v)
            y1 = lerp(Y0, Y1, v)
            B(g, x0 - 6, y1, x1 - x0 + 24, 15, '#a5794e', k=.3)
            B(g, x0 + 2, y1 + 15, 9, (Y0 - Y1) / n - 8, '#5a3f2c')
        g.line([(X0 + 34, Y0 + 4), (X1 + 34, Y1 + 10)], 26, '#6d4c34', cap='butt')
        for u in (.0, .25, .5, .75, 1.):
            x, y = lerp(X0, X1, u), lerp(Y0, Y1, u)
            g.line([(x, y - 4), (x, y - 128)], 12, '#7a5638')
        g.line([(X0, Y0 - 126), (X1, Y1 - 126)], 15, '#94694a')
        fill(g, S([(1690, 892), (1720, 830), (1800, 790), (1900, 810), (1980, 850), (2020, 892)]), ['#2c2a30', '#141318'])   # đống than cạnh cầu thang
        r = g.rng('than')
        for _ in range(40):
            E(g, r.uniform(1720, 1980), r.uniform(824, 886), r.uniform(8, 18), r.uniform(6, 11), r.choice(('#3a3842', '#1a181e', '#4f4c58')))
        falloff(g, 1100, 700, 1100, '#0e0a12', .30, .2)

    def school(g):
        """Vòng thùng gỗ thấp quanh đèn, bảng đá con, vài quyển vở; giá củ quả bên trái."""
        B(g, -200, 470, 380, 16, '#6d4c34')
        B(g, -200, 640, 380, 16, '#6d4c34')
        for x in (-196, 166):
            B(g, x, 440, 15, 450, '#5a3e2c', k=.2)
        for i in range(7):
            chum(g, -160 + i * 52, 470, 44, ('#8a7a5c', '#6d8088', '#a5764a')[i % 3])
        for i in range(8):
            E(g, -170 + i * 46, 628, 20, 15, ('#a5804e', '#8f6a42')[i % 2])
        bang_viet(g, 742, 470, 210, 140, '#2f3c3a', '#8a6444', 3, 'bảng con')
        for x, w, h in ((420, 128, 70), (590, 110, 62), (1130, 124, 66), (1290, 104, 60)):
            hom(g, x, 890, w, h, '#5a3e2a')
        for x, y, c in ((400, 818, '#b5624a'), (594, 826, '#5f7a8a'), (1130, 822, '#c9a050'), (1290, 828, '#7a8a5a')):
            with g.at(x, y, rot=-5):
                B(g, -30, -8, 60, 9, c)
                B(g, -27, -12, 54, 5, '#f4ecd6')
        hom(g, 800, 890, 150, 112, '#5f422c')
        if den:
            x, y = 862, 776
            fill(g, S([(x - 22, y), (x - 26, y - 20), (x + 26, y - 20), (x + 22, y)]), ['#c9a050', '#7a5a2c'])
            B(g, x - 9, y - 30, 18, 11, '#8a7a4a')
        falloff(g, 900, 760, 1000, '#0e0a12', .30, .24)

    def kids(g):
        if tre_em:
            for i, (x, f) in enumerate(((330, 1), (500, 1), (690, 1), (1060, -1), (1210, -1))):
                c = ('#6d5a64', '#5a6a5c', '#7a624a', '#4f5f74', '#7a4f4a')[i]
                y = 890 - (i % 2) * 10
                fill(g, S([(x - 44, y), (x - 40, y - 60), (x - 14, y - 96), (x + 14, y - 96), (x + 40, y - 58), (x + 46, y)]), [shade(c, .10), shade(c, -.25)])
                E(g, x + f * 5, y - 126, 31, 33, '#b58f70')
                fill(g, S([(x - 30, y - 126), (x - 26, y - 156), (x + 4, y - 166), (x + 32, y - 152), (x + 34, y - 134), (x, y - 146)]), ('#3a2a24', '#5a4030', '#2a2226')[i % 3])
            falloff(g, 880, 760, 640, '#0e0a12', .5, .2)

    def floor(g):
        ground(g, 850, '#8f7058', pebbles=60, a=.4)
        r = g.rng('nền hầm')
        for _ in range(26):
            x, y = r.uniform(-400, 2300), r.uniform(880, 1200)
            g.curve([(x, y), (x + 60, y + r.uniform(-9, 9)), (x + 130, y + r.uniform(-14, 14))], 3, '#3f2e26', .5)
        falloff(g, 900, 910, 1000, '#0e0a12', .52, .20, .42)
        if den:
            pool(g, 870, 916, 460, 60, '#ffbe6a', .7)
        if ngay:
            fill(g, L([(420, 852), (600, 852), (740, 1040), (460, 1040)]), [('#e6f0f4', .4), ('#e6f0f4', .05)])
        fade_top(g, 850, 866)

    def alive(g):
        if den:
            flame(g, 862, 746, 30)
            g.glow(862, 736, 60, '#ffe0a0', .85)
            g.glow(862, 736, 400 + 12 * math.sin(g.t * 3.1), '#ffb45e', .20)
        c = '#e6f0f4' if ngay else '#8fa8e6'
        shaft(g, [(384, 214), (606, 214), (840, 880), (470, 880)], c, .26 if ngay else .15, 22)
        shaft(g, [(1718, 186), (1760, 186), (1600, 700), (1440, 640)], '#ffd68c' if not ngay else '#f0f4ee', .22, 14)

    b.layer(.40, street)
    b.layer(.42, feet, live=True)
    b.layer(.84, wall)
    b.layer(.90, stairs)
    if tre_em:
        b.layer(.93, kids)
    b.layer(.95, school)
    b.layer(1., floor)
    b.layer(.96, tu_sang(alive), live=True)
    if den:
        b.light(862, 740, 640, '#ffb45e', .50, flicker=.05, depth=.95)
    if ngay:
        b.light(495, 260, 620, '#dceaf2', .32, depth=.84)


# ================================================================ HC-BG-103
@asset('HC-BG-103', 'Phố nhà gạch Belfast ban đêm, cửa sổ bịt đen, đồi phía sau', era='WW2', basis='phố nhà gạch đỏ liền kề ở Belfast, tháng 4 và 5 năm 1941: hai tầng, bậc cửa cọ trắng, ống khói đôi, vòng gạch vàng trên cửa, cửa sổ che đen; hầm trú gạch nóc bê tông xây ngay lòng phố, mép vỉa sơn vạch trắng, bao cát chân đèn; dãy đồi phía tây bắc; không vẽ cảnh trúng bom', look='trung_tinh')
def pho_belfast(b, canh='dem', den_tay=False, cua_xe=True):
    """Một dãy nhà duy nhất bên phải đổ chéo xuống giữa khung, bên trái mở ra mái thấp và quả đồi đen to như lưng thú dưới trời sao. Mark: 'doi' phía nhìn đồi, 'giua', 'cua' trước bậc cửa, 'ga_ra'.
    canh: 'dem' che đèn | 'do' trời đỏ rực sau đồi mái | 'sang1945' đèn đường và cửa sổ sáng lại | 'ngay'; den_tay: vệt đèn pin nhỏ; cua_xe: cửa kho xe gỗ đầu dãy."""
    b.floor = 896
    for k, x in dict(doi=560, giua=940, cua=1290, ga_ra=1560).items():
        b.mark(k, x)
    dem = canh != 'ngay'
    P = Persp(470, 600, 896)

    def sky(g):
        if canh == 'do':
            nen_troi(g, ['#1c1a3a', '#4a2a4a', '#a5483a', '#f0894a'], [0, .4, .75, 1], -300, 660)
        elif canh == 'ngay':
            troi(g, 'xam', 660, 0, 5)
        else:
            nen_troi(g, ['#101a42', '#1c2c5e', '#34508c', '#5674aa'], [0, .4, .8, 1], -300, 660)
        if canh in ('dem', 'sang1945'):
            stars(g, -500, 2420, -290, 480, 130)
            trang(g, 300, 150, 34)
        for i in range(4):
            may_mem(g, 200 + i * 500, 80 + (i % 2) * 190, 1500, 120, '#8fa5d6' if canh != 'do' else '#e08a5a', .35, 1.2, 5., (i * 70, i * 50))
        # đồi lớn
        c = {'dem': '#1c2a58', 'sang1945': '#26386c', 'do': '#2c1c34', 'ngay': '#7a8f7a'}[canh]
        fill(g, S([(-520, 660), (-520, 420), (-300, 372), (-60, 330), (120, 300), (250, 322), (330, 400), (460, 452), (640, 500), (900, 560), (1200, 620), (1300, 670)]), [shade(c, .14), c])
        for a in (((-300, 400), (-100, 420), (60, 400), (240, 430)), ((-420, 500), (-100, 520), (200, 500), (480, 540))):
            g.curve(a, 5, shade(c, .22), .6)
        fill(g, R(-500, 650, 2920, 540), shade(c, -.1))

    def roofs(g):
        """Mái thấp, ống khói nhà máy, cẩu xưởng đóng tàu mờ phía trái."""
        c = {'dem': '#26356a', 'sang1945': '#33457c', 'do': '#3a2438', 'ngay': '#8f8a8a'}[canh]
        r = g.rng('mái Belfast')
        for j, y in enumerate((700, 770)):
            x = -500 + j * 60
            while x < 760 - j * 160:
                w, h = r.uniform(110, 170), r.uniform(46, 70)
                fill(g, L([(x, y + 130), (x, y - h * .3), (x + w / 2, y - h), (x + w, y - h * .3), (x + w, y + 130)]), [shade(c, .08 - j * .05), shade(c, -.14)])
                B(g, x + w * .7, y - h * 1.35, 20, h * .8, shade(c, -.1), k=.2)
                if canh in ('sang1945', 'ngay'):
                    B(g, x + w * .3, y - h * .1, 22, 26, '#ffd68a' if dem else '#5a6470')
                x += w * .98
        for x, h in ((150, 210), (330, 170)):
            B(g, x, 700 - h, 22, h + 40, shade(c, .04), k=.3)

    def row(g):
        """Dãy nhà gạch hai tầng theo phối cảnh: vách ở mặt phẳng X cố định."""
        X = 830
        ss = P.depth(.20, 2.9, 11)
        H = 520
        fill(g, L([P(-760, 0, .20), P(570, 0, .20), P(570, 0, 1.6), P(-760, 0, 1.6)]), ['#5a5866', '#74717e'])
        fill(g, L([P(-760, 0, .20), P(-760, 96, .20), P(-760, 96, 1.6), P(-760, 0, 1.6)]), ['#6d4a44', '#8a5a4c'])
        g.line([P(-760, 98, .20), P(-760, 98, 1.6)], 9, '#a59a94')     # lòng phố và vỉa hè chạy xa
        fill(g, L([P(570, 0, .20), P(X, 0, .20), P(X, 0, 1.6), P(570, 0, 1.6)]), ['#8a8682', '#a5a09c'])
        for s in P.depth(.22, 1.4, 14):
            g.line([P(570, 0, s), P(X, 0, s)], 1.8 * s, '#6d6a6a', .7)
            g.line([P(-750, 0, s), P(560, 0, s)], 1.6 * s, '#4a4854', .5)
        fill(g, L([P(-150, 0, .20), P(120, 0, .20), P(60, 0, 1.6), P(-420, 0, 1.6)]), [('#c4d0f0', .10), ('#c4d0f0', .34)], (0, 660), (0, 896))
        g.line([P(568, 4, .20), P(568, 4, 1.6)], 9, '#c4beb4')
        # hầm trú công cộng giữa lòng phố: khối gạch thấp, nóc bê tông phẳng, cửa có tường chắn
        for a, d in ((.27, .36), (.50, .80)):
            xa, xb, h = -640, -300, 176
            fill(g, L([P(xa - 30, 0, d * 1.03), P(xb + 60, 0, d * 1.03), P(xb + 60, 0, a), P(xa, 0, a)]), [('#22222e', .10), ('#22222e', .42)], P(0, 0, a), P(0, 0, d))
            fill(g, L(P.quad(xb, xb, 0, h, a, d)), ['#8a5648', '#a5685a'], P(xb, 0, a), P(xb, 0, d))
            fill(g, L([P(xa, 0, d), P(xb, 0, d), P(xb, h, d), P(xa, h, d)]), ['#b5705c', '#94584a'])
            for Y in range(16, h, 16):
                g.line([P(xa, Y, d), P(xb, Y, d)], 1.8 * d, '#6d4038', .5)
                g.line([P(xb, Y, d), P(xb, Y, a)], 1.8 * d, '#5a342e', .5)
            for k in range(8):                                                   # ô thoáng nhỏ dọc hông
                s = P.depth(a, d, 9)[k + 1]
                if k % 3 == 1:
                    fill(g, L([P(xb, 128, s * .985), P(xb, 150, s * .985), P(xb, 150, s * 1.02), P(xb, 128, s * 1.02)]), '#2a2428')
            fill(g, L([P(-520, 0, d), P(-430, 0, d), P(-430, 138, d), P(-520, 138, d)]), '#22222c')
            fill(g, L([P(-552, 0, d * 1.05), P(-472, 0, d * 1.05), P(-472, 150, d * 1.05), P(-552, 150, d * 1.05)]), ['#c07c66', '#9a5f50'])
            for Y in range(16, 150, 16):
                g.line([P(-552, Y, d * 1.05), P(-472, Y, d * 1.05)], 1.8 * d, '#6d4038', .5)
            g.line([P(-552, 6, d * 1.05), P(-472, 6, d * 1.05)], 12 * d, '#eee8da')
            fill(g, L([P(xa - 22, h, d * 1.02), P(xb + 22, h, d * 1.02), P(xb + 22, h + 26, d * 1.02), P(xa - 22, h + 26, d * 1.02)]), ['#c4c0b8', '#a5a29c'])
            fill(g, L([P(xb + 22, h, a), P(xb + 22, h + 26, a), P(xb + 22, h + 26, d * 1.02), P(xb + 22, h, d * 1.02)]), ['#8f8c88', '#9f9c96'])
        for s in P.depth(.24, .98, 15)[::2]:                                     # vạch trắng sơn mép vỉa cho đêm tối đèn
            g.line([P(568, 5, s), P(568, 5, s * 1.05)], 11 * s, '#f6f2e8')
        for i in range(11):
            s0, s1 = ss[i], ss[i + 1]
            c = shade(('#a5563f', '#9a4f3c', '#ad6046')[i % 3], -.04 * (i % 2))
            q = L(o_vach(P, X, s0, s1, 0, H))
            fill(g, q, [shade(c, .06), shade(c, -.14)], P(X, H, min(s1, 1.4)), P(X, 0, min(s1, 1.4)))
            for Y in range(20, H, 20 if s1 > .55 else 40):
                g.line([P(X, Y, s0), P(X, Y, s1)], max(.7, 1.8 * s1), shade(c, -.34), .4)
            zz = P.depth(s0, s1, 12)
            for Y in (252, 270):
                fill(g, L(o_vach(P, X - 3, s0, s1, Y, Y + 11)), '#d9b06a')
            sang = canh == 'sang1945'
            kin = ['#1a1c2a', '#23263a'] if canh in ('dem', 'do') else (['#ffe0a0', '#f0b45e'] if sang else ['#5f6f7a', '#94a5ad'])
            ga = cua_xe and i == 9
            if ga:                                                               # cửa kho xe hai cánh gỗ
                a, d = zz[1], zz[11]
                fill(g, L(o_vach(P, X - 4, a, d, 0, 236)), '#d9c9a4')
                fill(g, L(o_vach(P, X - 5, zz[2], zz[10], 0, 216)), ['#4f7a5f', '#355446'])
                for k in range(2, 11):
                    g.line([P(X - 6, 4, zz[k]), P(X - 6, 212, zz[k])], (3 if k != 6 else 8) * zz[k], '#22382e')
                for Y in (60, 160):
                    g.line([P(X - 6, Y, zz[2]), P(X - 6, Y, zz[10])], 10 * zz[6], '#2a4538')
            else:
                a, d = zz[1], zz[4]                                              # cửa ra vào có bậc trắng
                cd = ('#2f5a4a', '#6d2c34', '#2c4668', '#7a5a2c')[i % 4]
                fill(g, L(o_vach(P, X - 4, a * .985, d * 1.015, 0, 226)), '#e0cfaa')
                fill(g, L(o_vach(P, X - 5, a, d, 0, 176)), [shade(cd, .08), shade(cd, -.2)])
                fill(g, L(o_vach(P, X - 5, a, d, 184, 214)), kin)
                g.line([P(X - 6, 90, d * .985), P(X - 6, 98, d * .985)], 7 * d, '#d9b45c')
                fill(g, L([P(X, 0, a * .98), P(X, 0, d * 1.02), P(X - 60, 0, d * 1.02), P(X - 60, 0, a * .98)]), '#f2ecdc')
                fill(g, L(o_vach(P, X - 60, a * .98, d * 1.02, 0, 14)), '#f2ecdc')
                cua_vach(g, P, X - 4, zz[6], zz[10], 66, 214, '#e8e0cc', kin, (2, 2), 8)
                fill(g, L(o_vach(P, X - 14, zz[6] * .985, zz[10] * 1.015, 54, 66)), '#d9cdb0')
            for a, d in ((1, 4), (6, 10)):                                       # cửa sổ tầng trên
                cua_vach(g, P, X - 4, zz[a], zz[d], 322, 456, '#e8e0cc', kin, (2, 2), 8)
                fill(g, L(o_vach(P, X - 12, zz[a] * .985, zz[d] * 1.015, 310, 322)), '#d9cdb0')
            e = 640                                                              # mái ngói đá phiến và ống khói
            fill(g, L([P(X - 26, H, s0), P(X - 26, H, s1), P(X + 190, e, s1), P(X + 190, e, s0)]), ['#5f6880', '#454d64'])
            for k in range(1, 5):
                u = k / 5
                g.line([P(lerp(X - 26, X + 190, u), lerp(H, e, u), s0), P(lerp(X - 26, X + 190, u), lerp(H, e, u), s1)], 1.6 * s1, '#2f3648', .6)
            g.line([P(X - 28, H, s0), P(X - 28, H, s1)], 10 * s1, '#3a3f4c')
            s = zz[11]
            p, q_ = P(X + 120, e - 30, s), P(X + 120, e + 110, s)
            ww = 86 * s
            B(g, p[0] - ww / 2, q_[1], ww, p[1] - q_[1], shade(c, -.06), k=.3)
            for k in range(3):
                B(g, p[0] - ww * .4 + k * ww * .3, q_[1] - 26 * s, ww * .2, 28 * s, '#c98a5c', k=.3)
        if canh in ('dem', 'do'):
            nhuom(g, '#1c2858' if canh == 'dem' else '#3a1a3a', .34)
            if canh == 'do':
                warm(g, 520, 560, 900, '#ff7a3a', .30)
        elif canh == 'sang1945':
            nhuom(g, '#1a2450', .08)

    def lamp(g):
        x = 690
        post(g, x, 330, 892, 17, '#2c3240', round_=True)
        g.line([(x - 40, 372), (x + 40, 372)], 7, '#2c3240')
        fill(g, L([(x - 28, 330), (x - 20, 268), (x + 20, 268), (x + 28, 330)]), ['#fff0c0', '#ffd68a'] if canh == 'sang1945' else ['#3a4260', '#2c3450'])
        fill(g, L([(x - 28, 268), (x, 236), (x + 28, 268)]), '#2c3240')
        for k in (-28, 28, 0):
            g.line([(x + k, 330), (x + k * .7, 268)], 4, '#2c3240')
        for y0, y1, w in ((660, 686, 20), (712, 738, 20), (764, 790, 20)):       # vòng sơn trắng trên cột
            B(g, x - 9, y0, 18, y1 - y0, '#e6e2d6', k=.3)
        r = g.rng('bao cát chân đèn')
        for j in range(3):                                                       # bao cát và xô cát chữa cháy
            for i in range(4 - j):
                xx, yy = x - 66 + i * 44 + j * 22, 868 - j * 19
                c = shade('#b5a27c', r.uniform(-.10, .10))
                fill(g, S([(xx - 23, yy - 4), (xx - 20, yy - 19), (xx, yy - 23), (xx + 20, yy - 19), (xx + 23, yy - 4), (xx, yy + 1)]), [shade(c, .16), shade(c, -.26)])
        fill(g, L([(x - 150, 818), (x - 108, 818), (x - 115, 866), (x - 143, 866)]), ['#c95a48', '#8a3a32'], (x - 150, 0), (x - 108, 0))
        fill(g, O(x - 129, 818, 21, 6), '#d9c08a')
        g.curve([(x - 150, 818), (x - 129, 790), (x - 108, 818)], 4, '#3a3f4c')
        if canh in ('dem', 'do'):
            nhuom(g, '#1c2858' if canh == 'dem' else '#3a1a3a', .34)

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#6d6a74', '#55525c'])
        F = Persp(470, 600, 896)
        r = g.rng('đá lát phố')
        S_ = F.depth(.86, 2.6, 15)
        for j in range(15):
            y0, y1 = F(0, 0, S_[j])[1], F(0, 0, S_[j + 1])[1]
            X = -1100 - r.uniform(0, 80)
            while X < 560:
                w = 64
                a, d = F(X, 0, S_[j]), F(X + w, 0, S_[j])
                e, f = F(X + w, 0, S_[j + 1]), F(X, 0, S_[j + 1])
                c = shade('#7a7682', r.uniform(-.14, .14))
                fill(g, S([(a[0] + 3, a[1] + 2), (d[0] - 3, d[1] + 2), (e[0] - 3, e[1] - 2), (f[0] + 3, f[1] - 2)]), [shade(c, .14), shade(c, -.10)])
                X += w
        q = [F(560, 0, .86), F(700, 0, .86), F(700, 0, 2.6), F(560, 0, 2.6)]     # vỉa hè
        fill(g, L([F(560, 0, .86), F(2600, 0, .86), F(2600, 0, 2.6), F(560, 0, 2.6)]), ['#a5a09c', '#8a8682'])
        for s in F.depth(.88, 2.5, 9):
            g.line([F(570, 0, s), F(2500, 0, s)], 3, '#6d6a6a', .6)
        g.line([F(560, 0, .86), F(560, 0, 2.6)], 15, '#c4beb4')
        ks = F.depth(.88, 2.5, 13)
        for a, d in zip(ks[::2], ks[1::2]):                                      # mép vỉa sơn vạch trắng, rãnh nước, nắp cống
            g.line([F(560, 0, a), F(560, 0, d)], 15 * a, '#fbf7ec', cap='butt')
        g.line([F(520, 0, .86), F(520, 0, 2.6)], 6, '#4a4854', .7)
        fill(g, O(250, 950, 74, 15), ['#4f4e5a', '#3a3a46'])
        g.c.drawPath(O(250, 950, 58, 11), g.stroke_paint('#8a8894', 3))
        for k in (-30, 0, 30):
            g.line([(250 + k - 8, 942), (250 + k + 8, 958)], 3, '#8a8894', .8)
        if canh == 'dem':
            nhuom(g, '#1c2858', .26)
        elif canh == 'do':
            nhuom(g, '#3a1a3a', .36)
        for x, y, w in ((620, 940, 150), (330, 1000, 190), (930, 1010, 130)):    # vũng nước giữ sắc trời
            fill(g, O(x, y, w, 12), [({'do': '#ff9a5a', 'ngay': '#dfe6ea', 'sang1945': '#ffd68a'}.get(canh, '#8fa8e6'), .55), ('#8fa8e6', .15)])
        if canh == 'sang1945':
            pool(g, 710, 910, 460, 60, '#ffd68a', .8)
        fade_top(g, 850, 862)

    def alive(g):
        if canh == 'sang1945':
            g.glow(690, 300, 80, '#fff0c0', .9)
            g.glow(690, 300, 420, '#ffc470', .22)
        if canh == 'do':
            q = .5 + .08 * math.sin(g.t * 2.3) + .05 * math.sin(g.t * 5.1)
            g.glow(560, 600, 620, '#ff8a48', q * .7, sy=.5)
            smoke(g, 330, 560, 420, 90, '#3a2434', .4, 7, wind=160)
        smoke(g, 1310, 60, 180, 22, '#a5b0cc' if dem else '#c4c4c4', .24, 6)
        if den_tay:
            x = 900 + 40 * math.sin(g.t * .8)
            g.glow(x, 880, 130, '#ffe6a8', .6, sy=.25)

    b.layer(.05, dan_kho(sky, y1=1190), live=True)
    b.layer(.36, roofs)
    b.layer(.84, row)
    b.layer(.95, lamp)
    b.layer(1., floor)
    b.layer(.90, tu_sang(alive), live=True)
    if canh == 'do':
        b.light(560, 560, 1000, '#ff8a48', .44, flicker=.05, depth=.3)
    elif canh == 'sang1945':
        b.light(690, 300, 760, '#ffd68a', .5, depth=.95)
    elif canh == 'dem':
        b.light(300, 150, 1100, '#a5bcf4', .30, depth=.06)


# ================================================================ HC-BG-104
@asset('HC-BG-104', 'Sườn đồi cỏ đầy người ngủ dưới trời', era='WW2', basis='người Belfast bỏ phố lên sườn đồi ngủ ngoài trời các đêm sau trận tháng 4 năm 1941: chăn, xe nôi, tường đá khô, bãi cỏ dốc nhìn xuống thành phố tắt đèn và vịnh', look='trung_tinh')
def doi_ngu(b, gio='dem', nguoi=True, lua=False):
    """Sườn đồi chéo từ góc trái cao xuống phải, từng cụm chăn nối nhau tới tận đường chân dốc, thành phố thấp mờ dưới xa bên phải, trời sao chiếm nửa trên. Mark: 'doc' lưng dốc, 'giua', 'tuong_da' cạnh tường đá.
    gio: 'dem' | 'rang' rạng đông | 'do' chân trời đỏ; nguoi: người nằm ngủ; lua: vài đốm đèn che."""
    b.floor = 896
    for k, x in dict(doc=580, giua=950, tuong_da=1390).items():
        b.mark(k, x)
    C = {'dem': '#3a5288', 'rang': '#8f8aa0', 'do': '#5a3444'}[gio]
    top = lambda x: float(np.interp(x, [-520, -200, 200, 700, 1200, 1700, 2440], [330, 392, 480, 600, 706, 770, 806]))

    def sky(g):
        nen_troi(g, {'dem': ['#0e183e', '#1a2a5c', '#2f4a86', '#6a86ba'], 'rang': ['#3a4a80', '#8f86a5', '#e6a98f', '#ffd9a0'], 'do': ['#141a40', '#33264c', '#8a3c40', '#e0784a']}[gio], [0, .4, .78, 1], -300, 700)
        if gio != 'rang':
            stars(g, -500, 2420, -290, 600, 230)
            for i in range(7):                                                   # dải Ngân Hà mờ
                g.glow(500 + i * 220, -120 + i * 74, 200, '#a5b9ec', .20, sy=.45)
        else:
            stars(g, -500, 2420, -290, 200, 40)
        may_mem(g, 1500, 560, 1400, 70, '#c4d0ec' if gio == 'dem' else '#ffd0b0', .4)
        fill(g, S([(-500, 690), (100, 684), (700, 676), (1000, 660), (1300, 640), (1700, 650), (2100, 628), (2440, 640), (2440, 1190), (-500, 1190)]), mix('#22346a' if gio != 'rang' else '#7a7a94', C, .3))
        fill(g, S([(1180, 720), (1500, 700), (1900, 694), (2440, 700), (2440, 746), (1300, 760)]), {'dem': ['#8fa8dc', '#4a66a5'], 'rang': ['#ffd9b0', '#c99a9a'], 'do': ['#e0885a', '#7a3c4a']}[gio])      # vịnh loáng
        r = g.rng('phố dưới')
        nha = '#26345f' if gio != 'rang' else '#6d6a80'
        for y, x, w, h, dam in sorted((764 + r.random() ** 1.4 * 120, r.uniform(1080, 2430), r.uniform(26, 58), r.uniform(9, 19), r.uniform(-.16, .12)) for i in range(190)):      # thành phố tắt đèn: nhà một hai tầng mái dốc, xa vẽ trước
            m = shade(nha, dam)
            fill(g, L([(x, y), (x, y - h), (x + w, y - h), (x + w, y)]), [m, mix(m, C, .35)])
            fill(g, L([(x - 3, y - h), (x + w * .2, y - h - h * .7), (x + w * .8, y - h - h * .7), (x + w + 3, y - h)]), shade(m, -.16))
        for x, h in ((1420, 62), (1610, 48), (1890, 70)):                        # ống khói nhà máy
            g.poly([(x - 5, 782), (x - 3, 782 - h), (x + 3, 782 - h), (x + 5, 782)], '#1e2a50' if gio != 'rang' else '#5a566c', outline=False, shade_k=0)
        g.glow(1650, 760, 520, {'dem': '#8fa8e6', 'rang': '#ffcf9a', 'do': '#ff7a40'}[gio], .34 if gio != 'do' else .7, sy=.28)

    def hill(g):
        c = {'dem': '#4a6a6c', 'rang': '#7a8a5c', 'do': '#4a4650'}[gio]
        xs = list(range(-520, 2441, 80))
        p = L([(x, top(x) + 5 * math.sin(x * .02)) for x in xs] + [(2440, 1000), (-520, 1000)])
        fill(g, p, [shade(c, .20), c, shade(c, -.20)], (0, 330), (300, 940))
        tex(g, p, 'dat', 1.6, .22)
        r = g.rng('cỏ đồi')
        for _ in range(620):
            x = r.uniform(-500, 2420)
            t = top(x)
            y = t + (905 - t) * r.random()
            k = .4 + .8 * (y - 330) / 570
            for q in (-1, 0, 1):
                g.line([(x, y), (x + q * 7 * k + 3, y - 18 * k)], 2.2 * k, shade(c, r.uniform(-.24, .28)), .85)
        # tường đá khô vắt ngang sườn
        for i in range(56):
            x = 1180 + i * 23
            y = 868 - i * 1.2
            for j in range(3):
                fill(g, S([(x - 13, y - j * 19), (x - 11, y - 17 - j * 19), (x + 10, y - 18 - j * 19), (x + 13, y - 2 - j * 19)]), [shade('#8a93a0' if gio != 'rang' else '#a59c90', r.uniform(-.1, .2)), shade('#5a6474', r.uniform(-.1, .1))])
        if gio == 'dem':
            nhuom(g, '#16224c', .16)

    def sleepers(g):
        """Người ngủ thành cụm gia đình, nhỏ dần lên lưng đồi."""
        if not nguoi:
            return
        r = g.rng('người ngủ')
        cols = ('#8f9cb8', '#b5705c', '#7a9a7c', '#c9b27a', '#8a74a5', '#5f86b0', '#d3c8b4')
        ds = []
        for j in range(5):
            v = j / 4
            w = lerp(104, 262, v)
            x = -480 + r.uniform(0, w)
            while x < lerp(760, 1500, v ** .8):
                t = top(x)
                y = lerp(t + 34, 858, v) + r.uniform(-8, 6)
                if v < .99 or not 1010 < x < 1180:
                    ds.append((y, x, w * r.uniform(.9, 1.1), r.choice(cols), 'ngồi' if r.random() < .13 else 'nằm'))
                x += w * r.uniform(1.34, 1.95)
        for y, x, w, c, k in sorted(ds):
            f = r.choice((-1, 1, 1))
            if k == 'ngồi':                                                      # mẹ ngồi quấn chăn ôm con
                w = min(w, 200) * .92
                h, R_ = w * .74, w * .105
                hx, hy = x + f * w * .05, y - h * .90
                contact(g, x, y, w * .40, w * .07, .45)
                fill(g, S([(x - f * w * .30, y), (x - f * w * .29, y - h * .34), (x - f * w * .20, y - h * .66), (x - f * w * .02, y - h * .74), (x + f * w * .13, y - h * .62), (x + f * w * .20, y - h * .44), (x + f * w * .38, y - h * .40), (x + f * w * .47, y - h * .14), (x + f * w * .46, y)]), [shade(c, .24), c, shade(c, -.40)], (x, y - h), (x, y))       # lưng còng, gối co
                g.curve([(x + f * w * .19, y - h * .42), (x + f * w * .10, y - h * .20), (x + f * w * .16, y)], w * .014, shade(c, -.42), .7)
                g.curve([(x - f * w * .25, y - h * .50), (x - f * w * .02, y - h * .56), (x + f * w * .16, y - h * .50)], w * .035, shade(c, .42), .8)      # viền khăn choàng
                E(g, hx, hy, R_, R_ * 1.05, '#d3ac88')
                fill(g, S([(hx - f * R_ * .9, hy + R_ * .85), (hx - f * R_ * 1.15, hy - R_ * .10), (hx - f * R_ * .55, hy - R_ * 1.10), (hx + f * R_ * .55, hy - R_ * 1.02), (hx + f * R_ * .95, hy - R_ * .40), (hx + f * R_ * .20, hy - R_ * .42), (hx - f * R_ * .45, hy + R_ * .10)]), r.choice(('#4a3428', '#2f2624', '#8a8078')))
                g.curve([(hx + f * R_ * .30, hy + R_ * .02), (hx + f * R_ * .50, hy + R_ * .12), (hx + f * R_ * .72, hy + R_ * .02)], max(1.6, w * .010), '#3a2a26')
                bx, by = x + f * w * .22, y - h * .53                            # con nhỏ quấn chăn trong lòng
                fill(g, S([(bx - f * w * .16, by + w * .02), (bx - f * w * .06, by - w * .05), (bx + f * w * .10, by + w * .01), (bx + f * w * .14, by + w * .09), (bx - f * w * .06, by + w * .10)]), ['#f2e8d2', '#c4b592'])
                E(g, bx - f * w * .10, by - w * .035, w * .062, w * .060, '#dcb896')
                E(g, bx - f * w * .115, by - w * .070, w * .055, w * .032, '#6d4a30')
                g.curve([(x - f * w * .02, y - h * .50), (x + f * w * .10, y - h * .34), (bx + f * w * .06, by + w * .07)], w * .055, shade(c, .10))
                E(g, bx + f * w * .07, by + w * .065, w * .030, w * .028, '#d3ac88')
            else:
                nguoi_ngu(g, x, y, w, c, f, '#d3ac88', f'{x:.0f}')
                if w > 130 and r.random() < .4:
                    nguoi_ngu(g, x + f * w * .10, y + w * .06, w * .62, r.choice(cols), f, '#dcb896', f'con{x:.0f}')
        for x, y, s in ((205, 640, .62), (1420, 850, .9)):                         # xe nôi và bọc đồ
            fill(g, S([(x - 40 * s, y - 40 * s), (x - 36 * s, y - 84 * s), (x + 4 * s, y - 92 * s), (x + 6 * s, y - 62 * s), (x + 46 * s, y - 60 * s), (x + 38 * s, y - 26 * s), (x - 28 * s, y - 24 * s)]), ['#4a5a7a', '#2a3450'])
            for k in (-24, 26):
                g.c.drawPath(O(x + k * s, y - 12 * s, 15 * s, 15 * s), g.stroke_paint('#a5b0c4', 4 * s))
            g.curve([(x + 44 * s, y - 60 * s), (x + 66 * s, y - 84 * s), (x + 74 * s, y - 80 * s)], 5 * s, '#a5b0c4')
        if gio == 'dem':
            nhuom(g, '#24367a', .12)
        elif gio == 'do':
            nhuom(g, '#4a1c34', .26)

    def floor(g):
        c = {'dem': '#5a7a70', 'rang': '#8a9a5c', 'do': '#54504e'}[gio]
        fill(g, S([(-520, 846), (300, 852), (1000, 864), (1700, 872), (2440, 876), (2460, 1420), (-520, 1420)]), [shade(c, .10), c, shade(c, -.40)], (0, 850), (0, 1300))
        r = g.rng('cỏ gần đồi')
        for _ in range(620):
            x, y = r.uniform(-490, 2410), 866 + 420 * r.random() ** 1.4
            if 700 < x < 1200 and y < 905:
                continue
            k = lerp(.7, 1.9, (y - 866) / 420)
            q = shade(c, r.uniform(-.3, .32))
            for z in (-1, 0, 1):
                g.curve([(x, y), (x + z * 5 * k, y - 14 * k), (x + z * 13 * k + 6, y - 28 * k)], 3 * k, q, .95)
        if gio == 'dem':
            nhuom(g, '#16224c', .20)
        fade_top(g, 846, 868)

    def alive(g):
        if gio == 'dem':                                                         # một vệt sao băng thưa, hơi thở lên thành khói mỏng
            u = (g.t / 6.5) % 1.
            if u < .10:
                k = u / .10
                x, y = 1300 + 260 * k, 60 + 130 * k
                g.line([(x - 90, y - 45), (x, y)], 3, '#ffffff', 1 - k)
        for i, (x, y) in enumerate(((240, 760), (640, 830), (1120, 850), (20, 640))):
            u = (g.t * .25 + i * .27) % 1.
            g.glow(x + 16 * u, y - 60 - 34 * u, 16 + 26 * u, '#dfe8ff', .34 * math.sin(math.pi * u))
        drift(g, 800, 60, '#a5b9e6' if gio == 'dem' else '#ffe0c0', .22, 4, 6., r=560)
        if lua:
            for i, (x, y) in enumerate(((330, 690), (790, 800), (1240, 840))):
                g.glow(x, y - 20, 60, '#ffbe6a', .7 + .08 * math.sin(g.t * 5 + i))

    b.layer(.04, dan_kho(sky, y1=1190), live=True)
    b.layer(.70, hill)
    b.layer(.72, sleepers)
    b.layer(1., floor)
    b.layer(.74, tu_sang(alive), live=True)
    b.light(1600, 640, 1100, {'dem': '#a5bcf4', 'rang': '#ffcf9a', 'do': '#ff8a50'}[gio], .30, depth=.05)


# ================================================================ HC-BG-105
@asset('HC-BG-105', 'Quảng trường làng Franken chằng chịt dây phơi trắng', era='WW2', basis='làng miền Franken, tháng 4 năm 1945, dân treo vải trắng xin hàng: nhà khung gỗ hồi quay ra quảng trường, tháp chuông vuông mái nhọn, giếng đá, sân lát đá cuội; làng hư cấu, không biểu tượng', look='trung_tinh')
def lang_franken(b, khan=True, gio='sang', nguoi=False):
    """Dây phơi tỏa như nan quạt từ cửa sổ tháp chuông bên trái qua hết quảng trường tới đầu hồi tiệm bánh bên phải, ga trắng lấp nửa trời. Mark: 'thap' chân tháp, 'gieng' cạnh giếng, 'giua', 'banh' trước tiệm bánh.
    khan: có hoặc chưa có ga trên dây (False còn dây trơ); gio: 'sang' | 'chieu' | 'dem'; nguoi: vài bóng người nền."""
    b.floor = 896
    for k, x in dict(thap=560, gieng=760, giua=1000, banh=1400).items():
        b.mark(k, x)
    dem = gio == 'dem'

    def sky(g):
        troi(g, {'sang': 'sang', 'chieu': 'chieu', 'dem': 'dem'}[gio], 700, 120, 4)
        K = {'sang': '#cfdfe6', 'chieu': '#f0c8a0', 'dem': '#2c4078'}[gio]
        nui(g, 610, 90, mix('#6d8a6a', K, .45 if not dem else .8), 'đồi Franken', .0035, y1=1190)
        nui(g, 660, 60, mix('#7a9a5c', K, .25 if not dem else .72), 'vườn nho', .005, y1=1190)

    def far(g):
        """Dãy nhà cuối quảng trường, hồi nhọn so le."""
        for x, w, h, c, m, ng in ((640, 190, 210, '#e6d9bc', '#a5583e', False), (835, 230, 180, '#efe0c0', '#94503c', True), (1070, 180, 230, '#dccbb0', '#a5644a', False), (1255, 200, 190, '#ecdcc0', '#8f4f3e', False)):
            nha_khung(g, x, 850, w, h, c, '#6b4a34', m, f'nhà{x}', cao=150, sang='#ffce7a' if dem else None, ngang=ng)
        for x in (700, 1160):
            B(g, x, 850 - 440, 24, 60, '#8a5c4a', k=.2)
        fill(g, R(-500, 846, 2920, 80), '#a59c8a')
        if dem:
            nhuom(g, '#101c48', .42)

    def tower(g):
        """Tháp chuông đá vuông bên trái và tiệm bánh bên phải ôm khung."""
        x, w = 130, 330
        q = R(x, 60, w, 840)
        fill(g, q, ['#cfc2a4', '#b5a588', '#8f8068'], (x, 0), (x + w, 0))
        rubble(g, x, x + w, 60, 900, '#b8aa8c', 48, 'tháp chuông', q)
        for i in range(15):
            for sg in (0, 1):
                ww = 56 if i % 2 else 38
                B(g, x + (0 if not sg else w - ww), 64 + i * 56, ww, 50, '#d9ccae', k=.18)
        fill(g, L([(x - 30, 66), (x + w + 30, 66), (x + w * .5, -290)]), ['#a5563c', '#7a3c2c'])
        B(g, x - 34, 58, w + 68, 18, '#8a7a60', k=.3)
        cua_vom(g, x + 96, 330, 138, 200, '#d9ccae', '#2c2a34' if not dem else '#4a3a2a', True)
        fill(g, S([(x + 128, 300), (x + 142, 236), (x + 165, 214), (x + 188, 236), (x + 202, 300), (x + 214, 312), (x + 116, 312)]), ['#d9ae5a', '#8a6430'])       # chuông
        E(g, x + 165, 316, 12, 12, '#6d4c24')
        fill(g, O(x + w / 2, 456, 58, 58), ['#f4ead0', '#dccdaa'])               # đồng hồ
        g.c.drawPath(O(x + w / 2, 456, 58, 58), g.stroke_paint('#6d5a44', 9))
        for i in range(12):
            a = i * math.pi / 6
            g.line([(x + w / 2 + 44 * math.sin(a), 456 - 44 * math.cos(a)), (x + w / 2 + 52 * math.sin(a), 456 - 52 * math.cos(a))], 5, '#4a3c30')
        g.line([(x + w / 2, 456), (x + w / 2 + 14, 422)], 7, '#3a2e28')
        g.line([(x + w / 2, 456), (x + w / 2 - 34, 440)], 5, '#3a2e28')
        cua_vom(g, x + 104, 892, 124, 230, '#d9ccae', ('#5a4030', '#3a2a22'), True)
        nha_khung(g, -500, 894, 560, 470, '#e6d4ae', '#5f4230', '#8a4a38', 'nhà trái', cao=360, sang='#ffce7a' if dem else None)
        # tiệm bánh
        nha_khung(g, 1500, 894, 440, 500, '#f2dfb4', '#6b4430', '#a5503a', 'tiệm bánh', cao=330, sang='#ffce7a' if dem else None)
        x = 1470
        g.line([(1500, 470), (1404, 470)], 9, '#3a3432')                         # biển bánh vòng treo
        g.line([(1500, 520), (1424, 474)], 5, '#3a3432')
        for k in (-1, 1):
            g.c.drawPath(O(1430 + k * 19, 520, 20, 18), g.stroke_paint('#c98a44', 11))
        g.curve([(1398, 512), (1430, 552), (1462, 512)], 11, '#b57836')
        g.line([(1430, 472), (1430, 502)], 3, '#3a3432')
        nha_khung(g, 1960, 894, 420, 440, '#dcc8a4', '#5f4230', '#8f4c3a', 'nhà phải', cao=300)
        for k in range(3):                                                       # khay bánh trước cửa
            B(g, 1530, 828 - k * 22, 120, 9, '#8a6444')
            for i in range(4):
                E(g, 1546 + i * 29, 820 - k * 22, 13, 9, '#d99a50')
        if dem:
            nhuom(g, '#101c48', .42)
            warm(g, 1720, 760, 300, '#ffb45e', .4)

    def well(g):
        x, y = 700, 880                                                          # giếng đá thấp, mái che nhỏ lệch trái
        contact(g, x, y + 6, 100, 12)
        for k in (-1, 1):
            timber(g, [(x + k * 62, y - 60), (x + k * 62, y - 190)], 13, 11, c='#6d4c36')
        fill(g, L([(x - 96, y - 182), (x, y - 244), (x + 96, y - 182)]), ['#b5644a', '#8a4838'])
        g.line([(x - 60, y - 158), (x + 60, y - 158)], 11, '#8a6646')
        g.line([(x, y - 158), (x, y - 96)], 3, '#5a4a3a')
        chum(g, x, y - 72, 30, '#8a6a48')
        fill(g, S([(x - 84, y - 66), (x + 84, y - 66), (x + 80, y + 4), (x - 80, y + 4)]), ['#c9bfa8', '#8f8674'])
        rubble(g, x - 84, x + 84, y - 62, y + 4, '#b0a590', 28, 'giếng', S([(x - 84, y - 66), (x + 84, y - 66), (x + 80, y + 4), (x - 80, y + 4)]))
        fill(g, O(x, y - 68, 88, 14), ['#e0d6be', '#a59c88'])
        fill(g, O(x, y - 68, 66, 9), '#2c343c')
        if dem:
            nhuom(g, '#101c48', .42)

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#b5aa94', '#8f8571'])
        P = Persp(960, 560, 896)
        r = g.rng('đá cuội')
        Z = P.depth(.86, 2.5, 18)
        for j in range(18):
            y0, y1 = P(0, 0, Z[j])[1], P(0, 0, Z[j + 1])[1]
            s = Z[j]
            x = -500 + r.uniform(0, 40)
            while x < 2420:
                w = 40 * s * r.uniform(.8, 1.2)
                E(g, x + w / 2, (y0 + y1) / 2, w * .47, (y1 - y0) * .46, shade('#b0a68f', r.uniform(-.14, .16)))
                x += w
        if khan:                                                                 # bóng ga đổ mềm
            for x in (360, 720, 1120, 1480):
                soft(g, L([(x, 880), (x + 180, 880), (x + 120, 960), (x - 80, 960)]), '#3a3448', .18, 18)
        if dem:
            nhuom(g, '#101c48', .42)
        fade_top(g, 846, 862)

    ANH = ('#fffdf6', '#f6f2e8', '#eef2f6', '#fbf6ea')

    def lines_far(g):
        for i, (a, d, sg) in enumerate((((420, 400), (1280, 470), 20), ((430, 350), (1090, 440), 18))):
            if khan:
                day_phoi(g, a, d, sg, f'xa{i}', ('ga', 'ga', 'khan'), ANH, (54, 84), (50, 84), .9, 0, t=0)
            else:
                g.curve([a, ((a[0] + d[0]) / 2, (a[1] + d[1]) / 2 + sg), d], 2.5, '#6a5c4c')
        if dem:
            nhuom(g, '#101c48', .34)

    def lines(g):
        """Dây chính tỏa từ cửa sổ tháp, ga lớn bay nhẹ, gấu ga trên tầm đầu người."""
        q = (((330, 250), (1560, 110), 30, (150, 210), (120, 190)), ((330, 290), (1540, 330), 44, (120, 170), (100, 160)), ((330, 200), (2300, -190), 60, (170, 240), (150, 230)), ((-500, 210), (300, 270), 40, (150, 220), (130, 200)))
        for i, (a, d, sg, h, w) in enumerate(q):
            if khan:
                day_phoi(g, a, d, sg, f'gần{i}', ('ga', 'ga', 'ga', 'khan'), ANH if not dem else ('#a5b4dc', '#b5c0e0', '#97a8d4'), h, w, .92, 13)
            else:
                g.curve([a, ((a[0] + d[0]) / 2, (a[1] + d[1]) / 2 + sg), d], 4, '#6a5c4c')

    def folk(g):
        for x, y, h, f in ((610, 868, 108, 1), (880, 862, 96, -1), (1210, 866, 104, -1), (1290, 862, 92, 1)):
            bong_nguoi(g, x, y, h, ('#6d7a8a', '#8a5a4a', '#5a6a5a', '#7a6a80')[x % 4], f'dân{x}', f=f)

    b.layer(.05, dan_kho(sky, y1=1190), live=True)
    b.layer(.60, far)
    b.layer(.66, lines_far)
    if nguoi:
        b.layer(.72, folk)
    b.layer(.88, tower)
    b.layer(.93, well)
    b.layer(1., floor)
    b.layer(.92, tu_sang(lines), live=True)
    if dem:
        b.light(1700, 740, 480, '#ffbe6a', .5, depth=.88)
    else:
        b.light(1200, 60, 1300, '#fff4d8' if gio == 'sang' else '#ffcf94', .22, depth=.06)


# ================================================================ HC-BG-106
@asset('HC-BG-106', 'Nhà giặt chung có hơi nước, chậu gỗ', era='WW2', basis='nhà giặt chung của làng Đức nửa đầu thế kỷ 20: vì kèo gỗ hở, nồi đồng đặt trong bếp xây gạch, bể đá dài có vòi, thùng gỗ đai sắt, ván chà, cửa sổ con sát mái', look='trung_tinh')
def nha_giat(b, gio='sang', hoi=True, ga=True):
    """Kèo gỗ chữ A lặp dần vào sâu, nồi đồng to trên bếp lửa bên trái, bể đá dài chạy chéo từ phải trước vào giữa sau, hơi nước cắt nắng thành vạt. Mark: 'noi' cạnh nồi đồng, 'giua', 'be' cạnh bể, 'chau' chậu gỗ.
    gio: 'sang' | 'dem' đèn bão; hoi: hơi nước; ga: ga trắng ngâm và vắt trên sào."""
    b.floor = 896
    for k, x in dict(noi=560, giua=880, be=1180, chau=1430).items():
        b.mark(k, x)
    dem = gio == 'dem'
    P = Persp(820, 470, 896)
    C = '#cbb898'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1500, ['#dcecf0', '#fbf4da'] if not dem else ['#1a2a5c', '#3a5490'])

    def room(g):
        S0 = .34
        XL, XR, H = -900, 1500, 620
        a, d = P(XL, 0, S0), P(XR, 0, S0)
        t = P(0, H, S0)[1]
        ap = (P(300, 0, S0)[0], P(0, 1240, S0)[1])
        q = L([a, (a[0], t), ap, (d[0], t), d])
        fill(g, cut(R(-500, -300, 2920, 1190), q), '#4a382a')
        fill(g, L([P(XL, 0, S0), P(XR, 0, S0), P(XR, 0, 1.2), P(XL, 0, 1.2)]), ['#8a7f6a', '#a59a84'], (0, a[1]), (0, 896))
        lat_da(g, P, XL, XR, S0, 1.1, '#a89d86', 150, 9, 'nền trong', .7)
        fill(g, L([P(60, 0, S0), P(500, 0, S0), P(420, 0, .8), P(-220, 0, .8)]), [('#fff6d8' if not dem else '#7a98d8', .6), ('#fff6d8', .04)], (0, a[1]), (0, P(0, 0, .8)[1]))
        # hồi sau: hai cửa sổ nhỏ và cửa ra sáng
        wn = [R(P(X, 0, S0)[0], P(0, Y, S0)[1], 300 * S0, 330 * S0) for X, Y in ((-620, 780), (920, 780))]
        cv = R(P(60, 0, S0)[0], P(0, 560, S0)[1], 440 * S0, 560 * S0)
        fill(g, cut(q, *wn, cv), [shade(C, -.06), shade(C, -.26)])
        rubble(g, a[0], d[0], ap[1], a[1], shade(C, -.12), 26, 'hồi sau', cut(q, *wn, cv))
        for w in wn:
            r_ = w.getBounds()
            g.c.drawPath(w, g.stroke_paint('#6d5440', 7))
            g.line([(r_.centerX(), r_.top()), (r_.centerX(), r_.bottom())], 4, '#6d5440')
            g.line([(r_.left(), r_.centerY()), (r_.right(), r_.centerY())], 4, '#6d5440')
        g.c.drawPath(cv, g.stroke_paint('#6d5440', 10))
        # tường bên và mái
        for sg, X in ((-1, XL), (1, XR)):
            w = L(o_vach(P, X, S0, 3.2, 0, H))
            fill(g, w, [shade(C, -.20), shade(C, .02)], P(X, 0, S0), P(X, 0, 1.6))
            for s in P.depth(S0, 2.4, 9):
                g.line([P(X, 0, s), P(X, H, s)], 1.6 * s, shade(C, -.4), .3)
            for Y in range(0, H, 62):
                g.line([P(X, Y, S0), P(X, Y, 3.2)], 2, shade(C, -.4), .32)
            m = L([P(X, H, S0), P(X, H, 3.2), P(300, 1240, 3.2), P(300, 1240, S0)])
            fill(g, m, ['#5f4630', '#3f2e22'], P(X, H, 1.), P(300, 1240, 1.))
            for k in range(1, 9):
                X_, Y_ = lerp(X, 300, k / 9), lerp(H, 1240, k / 9)
                g.line([P(X_, Y_, S0), P(X_, Y_, 3.2)], 3, '#2f2219', .7)
        for s0, s1 in ((.62, .84), (1.0, 1.24)):                                 # cửa sổ con bên phải
            fill(g, L(o_vach(P, XR, s0, s1, 330, 560)), ['#f6f4de', '#fffbe8'] if not dem else ['#2c4078', '#3a5490'])
            for Y in (330, 445, 560):
                g.line([P(XR, Y, s0), P(XR, Y, s1)], 8 * s0, '#6d5440')
            for s in (s0, (s0 + s1) / 2, s1):
                g.line([P(XR, 330, s), P(XR, 560, s)], 8 * s, '#6d5440')
        for s in (.42, .54, .72, .98, 1.34):                                     # vì kèo
            c = shade('#8a6444', -.06 + .1 * s)
            w = 30 * s
            p0, p1, p2 = P(XL, H, s), P(XR, H, s), P(300, 1240, s)
            g.line([p0, p1], w, c, cap='butt')
            g.line([(p0[0], p0[1] - w * .35), (p1[0], p1[1] - w * .35)], w * .2, shade(c, .3), .6)
            for p in (p0, p1):
                g.line([p, p2], w, shade(c, -.08))
            g.line([((p0[0] + p1[0]) / 2, p0[1]), p2], w * .8, shade(c, -.12))
        falloff(g, 860, 420, 1500, '#2c1c14' if not dem else '#0c1230', .5 if not dem else .62, .3)

    def boiler(g):
        """Bếp xây gạch, nồi đồng lớn nắp gỗ, ống khói."""
        x, y = 190, 890
        B(g, x - 14, -300, 74, 760, '#8a6656', k=.2)
        q = L([(x - 230, y), (x - 224, y - 262), (x - 200, y - 280), (x + 200, y - 280), (x + 224, y - 262), (x + 230, y)])
        fill(g, q, ['#c98468', '#8a5442'])
        bricks(g, x - 230, x + 230, y - 280, y, '#b06e55', 40, 19, 'bếp giặt', path=q)
        B(g, x - 236, y - 292, 472, 26, '#cfc0a4', k=.3)
        fill(g, S([(x - 176, y - 290), (x - 190, y - 372), (x - 160, y - 408), (x + 160, y - 408), (x + 190, y - 372), (x + 176, y - 290)]), ['#f4b078', '#c97444', '#7a3c26'], (x - 180, 0), (x + 190, 0))
        g.curve([(x - 184, y - 392), (x, y - 372), (x + 184, y - 392)], 12, '#ffcf9c')
        g.curve([(x - 130, y - 300), (x - 146, y - 350), (x - 134, y - 390)], 12, '#ffe0b8', .7)
        fill(g, O(x, y - 404, 172, 24), '#5a4a44')
        fill(g, O(x, y - 402, 156, 18), ['#e6f0f0', '#b5c9cc'])
        for k in (-60, 34, 90):                                                  # vải trồi lên trong nồi
            fill(g, S([(x + k - 36, y - 402), (x + k - 16, y - 424), (x + k + 14, y - 420), (x + k + 34, y - 400)]), '#fbf8ee')
        timber(g, [(x + 70, y - 400), (x + 160, y - 590)], 15, 13, c='#b58c5c')
        fill(g, S([(x - 66, y - 34), (x - 66, y - 118), (x, y - 150), (x + 66, y - 118), (x + 66, y - 34)]), '#241412')
        g.c.drawPath(S([(x - 66, y - 34), (x - 66, y - 118), (x, y - 150), (x + 66, y - 118), (x + 66, y - 34)]), g.stroke_paint('#5a4038', 10))
        for i in range(5):
            with g.at(x - 330 + i * 4, y - 14 - (i % 3) * 26, rot=(-4, 5, 2, -7, 3)[i]):
                timber(g, [(-60, 0), (60, 0)], 24, 22, c='#8a6646')

    def basin(g):
        """Bể đá dài chạy chéo, ván chà, thùng gỗ, ga vắt sào."""
        q = Persp(820, 470, 896)
        X0, X1 = 420, 760
        s0, s1 = .56, 1.
        top = L([q(X0, 175, s0), q(X1, 175, s0), q(X1, 175, s1), q(X0, 175, s1)])
        fill(g, L([q(X0, 0, s0), q(X0, 175, s0), q(X0, 175, s1), q(X0, 0, s1)]), ['#8f8874', '#b8b09a'], q(X0, 0, s0), q(X0, 0, s1))
        fill(g, L([q(X0, 0, s1), q(X0, 175, s1), q(X1, 175, s1), q(X1, 0, s1)]), ['#cfc7b0', '#9a927c'])
        for k in (.33, .66):
            s = lerp(s0, s1, k)
            g.line([q(X0, 0, s), q(X0, 175, s)], 3, '#6d6654', .6)
        g.line([q(X0, 88, s1), q(X1, 88, s1)], 3, '#6d6654', .6)
        fill(g, top, '#ddd5be')
        fill(g, L([q(X0 + 34, 175, s0 + .02), q(X1 - 34, 175, s0 + .02), q(X1 - 34, 175, s1 - .04), q(X0 + 34, 175, s1 - .04)]), ['#5f98a5', '#a5d0d4'])
        for k in range(5):
            s = lerp(s0 + .06, s1 - .08, k / 4)
            g.line([q(X0 + 60, 175, s), q(X1 - 90 - k * 20, 175, s)], 3 * s, '#e6f6f6', .7)
        a = q(X1 + 20, 175, .72)                                                  # vòi đồng trên cột đá
        B(g, a[0], a[1] - 170, 40, 172, '#b5ac96', k=.25)
        g.curve([(a[0] + 4, a[1] - 130), (a[0] - 46, a[1] - 138), (a[0] - 58, a[1] - 108)], 11, '#b58044')
        # thùng gỗ đai sắt bên phải
        for x, y, w, h in ((1690, 892, 190, 150), (1880, 892, 150, 118), (1560, 896, 130, 92)):
            contact(g, x, y, w * .55, 11)
            t = L([(x - w * .52, y - h), (x + w * .52, y - h), (x + w * .43, y), (x - w * .43, y)])
            fill(g, t, ['#c99c68', '#a57848', '#6d4c30'], (x - w / 2, 0), (x + w / 2, 0))
            for i in range(1, 8):
                g.line([(x - w * .52 + w * 1.04 * i / 8, y - h), (x - w * .43 + w * .86 * i / 8, y)], 2, '#5f4028', .7)
            for u in (.2, .74):
                g.line([(x - w * lerp(.52, .43, u), y - h * (1 - u)), (x + w * lerp(.52, .43, u), y - h * (1 - u))], 8, '#5a5e60')
            fill(g, O(x, y - h, w * .52, 15), '#7a5638')
            fill(g, O(x, y - h, w * .47, 11), ['#dff0f0', '#a5c4c8'])
        fill(g, S([(1620, 744), (1650, 700), (1700, 690), (1750, 712), (1772, 744), (1780, 800), (1756, 812), (1740, 752)]), ['#fffdf4', '#d9d3c4'])
        with g.at(1880, 780, rot=12):                                            # ván chà
            B(g, -44, -140, 88, 170, '#b58a58', k=.2)
            for i in range(8):
                g.line([(-32, -116 + i * 15), (32, -116 + i * 15)], 6, '#d9dcd8')

    def cloth(g):
        """Ga vắt trên sào ngang trần, gần như yên."""
        if ga:
            g.line([(1010, 250), (1980, 206)], 12, '#8a6846')
            for i, (x, w, h) in enumerate(((1120, 150, 230), (1310, 170, 280), (1500, 150, 240), (1700, 180, 300), (1880, 130, 250))):
                vai_phoi(g, x, 250 - (x - 1010) * .045, w, h, ('#fdfaf0', '#f0ece0')[i % 2] if not dem else '#a5b0d0', 'ga', 5 * math.sin(g.t * .8 + i))

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#a59a84', '#7d735f'])
        lat_da(g, P, -1300, 1900, .86, 2.6, '#a89d86', 150, 9, 'nền giặt', .8)
        fill(g, L([P(330, 0, .86), P(390, 0, .86), P(390, 0, 2.6), P(330, 0, 2.6)]), ['#5f5a4c', '#6d7c7c'])           # rãnh nước
        for x, y, w in ((640, 950, 170), (1230, 930, 130), (1500, 1000, 220)):
            fill(g, O(x, y, w, 15), [('#fff6da' if not dem else '#7a98d8', .6), ('#fff6da', .12)])
        pool(g, 210, 905, 330, 46, '#ff9a4a', .65)
        if dem:
            nhuom(g, '#141c44', .36)
        fade_top(g, 850, 862)

    def alive(g):
        for k, h in ((-26, 58), (4, 78), (30, 50)):
            flame(g, 190 + k, 856, h, phase=k)
        g.glow(190, 830, 230, '#ff9a4a', .42 + .05 * math.sin(g.t * 6))
        if hoi:
            for i in range(9):
                u = (g.t * .07 + i / 9) % 1.
                g.glow(190 + 60 * math.sin(i * 2.1) + 330 * u, 480 - 420 * u, 80 + 240 * u, '#ffffff', .44 * math.sin(math.pi * u))
            for i in range(5):
                u = (g.t * .05 + i / 5) % 1.
                g.glow(1240 + 120 * math.sin(i * 1.7), 700 - 300 * u, 70 + 150 * u, '#ffffff', .26 * math.sin(math.pi * u))
        if not dem:
            for q in (((1560, 150), (1640, 60), (1180, 880), (820, 880)), ((1750, 60), (1880, -40), (1540, 900), (1260, 900))):
                shaft(g, list(q), '#fff2cc', .22, 26)
        u = (g.t * 1.3) % 1.
        E(g, 1174, 640 + 120 * u, 4, 9, '#e6f8f8', .9)

    b.layer(.10, sky)
    b.layer(.82, room)
    b.layer(.86, tu_sang(cloth), live=True)
    b.layer(.93, boiler)
    b.layer(.95, basin)
    b.layer(1., floor)
    b.layer(.96, tu_sang(alive), live=True)
    b.light(190, 820, 460, '#ff9a4a', .5, flicker=.06, depth=.93)
    b.light(1500, 200, 1000, '#fff0c8' if not dem else '#7a98e0', .28, depth=.82)


# ================================================================ HC-BG-107
@asset('HC-BG-107', 'Phòng ăn nhà gạch, giấy dán tường đổi theo thập niên', era='WW2', basis='phòng ăn nhà gạch liền kề ở Liverpool từ 1944 tới 2022: lò sưởi gạch men, gờ treo tranh, giấy dán tường đổi theo thời; ghế trống của người cha thủy thủ người Hoa không trở về; máy quay đứng yên một chỗ', look='trung_tinh')
def phong_an(b, thap_nien=1944, ban_=None, gio='sang', ghe_trong=True):
    """Góc máy cố định, đối xứng: đầu bàn trải khăn trắng chạy thẳng vào sâu tới chiếc ghế trống dưới khung ảnh, cửa hé bên trái, nắng cửa sổ phải trải dọc khăn. Mark: 'cua' cạnh cửa, 'trai', 'phai', 'cua_so'.
    thap_nien: 1944 | 1953 | 1963 | 1987 | 2022 đổi giấy dán, đèn, đồ trên tủ; ban_='gan': thêm bàn tiền cảnh để người ngồi quanh; gio: 'sang' | 'chieu' | 'toi'; ghe_trong: ghế trống cuối bàn."""
    b.floor = 896
    for k, x in dict(cua=520, trai=700, phai=1240, cua_so=1450).items():
        b.mark(k, x)
    N = min((1944, 1953, 1963, 1987, 2022), key=lambda v: abs(v - thap_nien))
    toi = gio == 'toi'
    P = Persp(960, 430, 896)
    nen, hoa, go, san = {1944: ('#b5a880', '#7d6a4a', '#5f4230', '#7a5a40'), 1953: ('#f0d8cc', '#c97a7c', '#f0e8d8', '#8a6a4c'), 1963: ('#e6dcb4', '#e08a3c', '#f4f0e4', '#a5845c'), 1987: ('#e0cdb8', '#a5788a', '#fbf6ec', '#a59080'), 2022: ('#cfdad8', '#b8c6c4', '#ffffff', '#c9b496')}[N]

    def paper(g, path, x0, x1, y0, y1, k=1.):
        """Hoa văn giấy dán theo thời."""
        with g.clip(path):
            r = g.rng('giấy dán')
            if N in (1944, 1953):
                st = (74 if N == 1944 else 92) * k
                for j, y in enumerate(np.arange(y0, y1, st * .86)):
                    for x in np.arange(x0 + (j % 2) * st / 2, x1 + st, st):
                        for q in range(5):
                            a = q * 1.2566
                            E(g, x + st * .13 * math.cos(a), y + st * .13 * math.sin(a), st * .10, st * .10, shade(hoa, .12 * (q % 2)), .72)
                        E(g, x, y, st * .07, st * .07, shade(hoa, .5), .8)
                        for sg in (-1, 1):
                            E(g, x + sg * st * .26, y + st * .20, st * .12, st * .045, '#7a8a5c', .7, rot=sg * 34)
            elif N == 1963:
                st = 118 * k
                for j, y in enumerate(np.arange(y0, y1, st * .7)):
                    for i, x in enumerate(np.arange(x0 + (j % 2) * st / 2, x1 + st, st)):
                        c = (hoa, '#4f8a8c', '#c9503c')[(i + j) % 3]
                        for a in range(0, 180, 45):
                            q = math.radians(a)
                            g.line([(x - st * .24 * math.cos(q), y - st * .24 * math.sin(q)), (x + st * .24 * math.cos(q), y + st * .24 * math.sin(q))], 3.4 * k, c, .85)
                        E(g, x, y, st * .06, st * .06, shade(c, .3))
            elif N == 1987:
                for x in np.arange(x0, x1, 44 * k):
                    g.line([(x, y0), (x, y1)], 9 * k, hoa, .30)
                    g.line([(x + 12 * k, y0), (x + 12 * k, y1)], 2 * k, hoa, .45)

    def room(g):
        S0, XL, XR, H = .60, -1050, 1050, 720
        a, d = P(XL, 0, S0), P(XR, H, S0)
        fill(g, R(-500, -300, 2920, 1190), shade(nen, -.3))
        fill(g, L([P(XL, H, S0), P(XR, H, S0), P(XR, H, 3.), P(XL, H, 3.)]), [shade('#f0e8d8', -.02), shade('#f0e8d8', -.2)])   # trần
        for sg, X in ((-1, XL), (1, XR)):
            w = L(o_vach(P, X, S0, 3., 0, H))
            fill(g, w, [shade(nen, -.10 if sg < 0 else -.24), shade(nen, -.02 if sg < 0 else -.32)], P(X, 0, S0), P(X, 0, 1.6))
            paper(g, w, min(P(X, 0, S0)[0], P(X, 0, 3.)[0]), max(P(X, 0, S0)[0], P(X, 0, 3.)[0]), -300, 900, 1.25)
            for Y, t in ((0, 40), (560, 12), (H - 26, 26)):
                fill(g, L(o_vach(P, X, S0, 3., Y, Y + t)), shade(go, -.05 if sg < 0 else -.2))
        q = R(a[0], d[1], d[0] - a[0], a[1] - d[1])
        fill(g, q, [shade(nen, .06), shade(nen, -.08)])
        paper(g, q, a[0], d[0], d[1], a[1])
        for Y, t in ((0, 46), (560, 14), (H - 28, 28)):
            B(g, a[0], P(0, Y + t, S0)[1], d[0] - a[0], t * S0, shade(go, -.02), k=.25)
        fill(g, L([P(XL, 0, S0), P(XR, 0, S0), P(XR, 0, 1.1), P(XL, 0, 1.1)]), [shade(san, -.18), shade(san, -.04)], (0, a[1]), (0, 896))
        for X in range(-1000, 1050, 95):
            g.line([P(X, 0, S0), P(X, 0, 1.1)], 2.4, shade(san, -.38), .7)
        # cửa hé bên trái trên tường sau
        x, y = P(-880, 0, S0)
        w, h = 300 * S0, 540 * S0
        B(g, x - 12, y - h - 12, w + 24, h + 12, go, k=.2)
        fill(g, R(x, y - h, w, h), ['#ffedc0', '#e6c48c'] if not toi else ['#5a4a44', '#3a3034'])
        fill(g, L([(x + w * .30, y - h), (x + w, y - h), (x + w, y), (x + w * .30, y + 10)]), [shade(go, -.05), shade(go, -.24)])
        for yy, hh in ((.08, .36), (.52, .38)):
            fill(g, L([(x + w * .40, y - h * (1 - yy)), (x + w * .92, y - h * (1 - yy)), (x + w * .92, y - h * (1 - yy - hh)), (x + w * .40, y - h * (1 - yy - hh))]), shade(go, -.17))
        E(g, x + w * .40, y - h * .46, 6, 6, '#c9a24e')
        # lò sưởi và gờ lò bên phải trên tường sau
        x, y = P(560, 0, S0)
        w = 380 * S0
        B(g, x - 14, y - 330 * S0, w + 28, 26, shade(go, .04), k=.3)
        B(g, x, y - 300 * S0, w, 300 * S0, '#6d8a7a' if N < 1980 else '#b5846c' if N < 2000 else '#eef0ec', k=.2)
        B(g, x + w * .24, y - 200 * S0, w * .52, 200 * S0, '#221c1c')
        if N < 2000:
            for i in range(5):
                E(g, x + w * (.32 + .09 * i), y - 16, 11, 10, '#e8743c')
        for i, c in enumerate(('#c9a24e', '#5f7f94', '#b5644a')):
            E(g, x + 26 + i * w * .36, y - 344 * S0, 9, 13, c)
        cloc = (x + w * .5, y - 380 * S0)
        fill(g, O(cloc[0], cloc[1] - 6, 26, 26), ['#f4ecd8', '#d9ccac'])
        g.c.drawPath(O(cloc[0], cloc[1] - 6, 26, 26), g.stroke_paint('#6d4c34', 6))
        # ảnh khung: thêm dần theo thời
        n = {1944: 1, 1953: 2, 1963: 3, 1987: 4, 2022: 6}[N]
        khung_vang(g, 960 - 46, P(0, 640, S0)[1] - 6, 92, 116, 9, ['#cfc0a0', '#8f7f66'], '#6d4c34')
        E(g, 960, P(0, 640, S0)[1] + 42, 17, 20, '#6d5c4c')
        fill(g, S([(930, P(0, 640, S0)[1] + 100), (938, P(0, 640, S0)[1] + 72), (960, P(0, 640, S0)[1] + 64), (982, P(0, 640, S0)[1] + 72), (990, P(0, 640, S0)[1] + 100)]), '#5a4c42')
        for i in range(1, n):
            X = 960 + (-1) ** i * (74 + 50 * ((i - 1) // 2) + 16)
            khung_vang(g, X - 26, P(0, 610, S0)[1] + (i % 3) * 14, 52, 64, 6, ['#dcd0b4', '#a5957a'], ('#8a6444', '#2f3438', '#c9a24e')[i % 3])
            E(g, X, P(0, 610, S0)[1] + (i % 3) * 14 + 26, 8, 9, '#6d5c4c')
        # cửa sổ trên vách phải
        s0, s1 = .74, 1.16
        kc = ['#fffbe8', '#dfeef4'] if not toi else ['#26386c', '#1a2850']
        fill(g, L(o_vach(P, XR - 4, s0 - .03, s1 + .04, 196, 640)), go)
        fill(g, L(o_vach(P, XR - 6, s0, s1, 220, 616)), kc)
        for Y in (418,):
            g.line([P(XR - 8, Y, s0), P(XR - 8, Y, s1)], 10, go)
        g.line([P(XR - 8, 220, (s0 + s1) / 2), P(XR - 8, 616, (s0 + s1) / 2)], 9, go)
        c = {1944: '#2c3036', 1953: '#c9605c', 1963: '#e0a040', 1987: '#a5788a', 2022: '#f4f4f0'}[N]
        for a_, d_ in ((s0 - .05, s0 + .05), (s1 - .07, s1 + .09)):              # rèm
            fill(g, L(o_vach(P, XR - 12, a_, d_, 130, 664)), [shade(c, .14), shade(c, -.2)], P(XR, 0, a_), P(XR, 0, d_))
            for u in (.3, .65):
                g.line([P(XR - 13, 134, lerp(a_, d_, u)), P(XR - 13, 660, lerp(a_, d_, u))], 3, shade(c, -.3), .6)
        if toi:
            falloff(g, 960, 420, 1300, '#141430', .48, .22)

    def cabinet(g):
        """Tủ bát bên trái: đồ trên mặt tủ kể thập niên."""
        c = {1944: '#6d4a32', 1953: '#7a5236', 1963: '#a5703c', 1987: '#8a5c3c', 2022: '#e0dccf'}[N]
        x, y = -60, 890
        B(g, x, y - 230, 420, 214, c, r=5, k=.25)
        B(g, x - 10, y - 246, 440, 20, shade(c, .10), k=.3)
        for i in range(3):
            B(g, x + 14 + i * 134, y - 214, 124, 56, shade(c, .06), k=.2)
            E(g, x + 76 + i * 134, y - 186, 7, 6, '#d9b45c')
            B(g, x + 14 + i * 134, y - 148, 124, 122, shade(c, -.04), k=.2)
        for k in (0, 1):
            B(g, x + 12 + k * 380, y - 18, 18, 18, shade(c, -.3))
        t = y - 246
        if N == 1944:                                                            # đài gỗ vòm
            fill(g, S([(x + 60, t), (x + 60, t - 90), (x + 130, t - 142), (x + 200, t - 90), (x + 200, t)]), ['#a5703f', '#5f3c24'])
            fill(g, O(x + 130, t - 84, 40, 36), '#d9b884')
            for k in (-22, 0, 22):
                g.line([(x + 130 + k, t - 116), (x + 130 + k, t - 52)], 6, '#6d4428')
            for k in (-30, 30):
                E(g, x + 130 + k, t - 20, 9, 9, '#2f221a')
        elif N in (1953, 1963):                                                  # máy thu hình tủ gỗ
            B(g, x + 50, t - 150, 190, 150, '#7a5234', r=9, k=.3)
            fill(g, R(x + 66, t - 134, 116, 108, 24), ['#5a7074', '#2c383c'])
            for k in range(3):
                E(g, x + 212, t - 110 + k * 34, 10, 10, '#d9c08a')
            if N == 1963:
                for k in (-1, 1):
                    g.line([(x + 145, t - 150), (x + 145 + k * 62, t - 250)], 4, '#a5a8a8')
        elif N == 1987:
            B(g, x + 40, t - 146, 210, 146, '#2c2c30', r=7, k=.3)
            fill(g, R(x + 56, t - 132, 150, 116, 12), ['#4a5a68', '#252c34'])
            B(g, x + 60, t - 180, 160, 32, '#3a3a40', k=.3)
        else:
            B(g, x + 20, t - 158, 268, 150, '#202428', r=5, k=.1)
            B(g, x + 130, t - 10, 50, 10, '#202428')
        chum(g, x + 344, t, 66, ('#6d8aa0', '#c97a7c', '#4f8a8c', '#a5788a', '#e6e2d6')[(1944, 1953, 1963, 1987, 2022).index(N)])
        for i in range(6):
            a = -60 + i * 24
            q = (x + 344 + 70 * math.sin(math.radians(a)), t - 66 - 70 * math.cos(math.radians(a)))
            g.line([(x + 344, t - 60), q], 4, '#5f7a4a')
            E(g, q[0], q[1], 13, 12, ('#f0d060', '#f4f0e6', '#e07a6a')[i % 3])
        if toi:
            nhuom(g, '#141430', .3)

    def table(g):
        """Bàn dài nhìn từ đầu bàn, khăn trắng; ghế hai bên; ghế trống cuối bàn."""
        Y = 205
        if ghe_trong:
            x, y = P(0, 0, .66)
            c = '#7a4f34'
            for k in (-1, 1):
                timber(g, [(x + k * 44, y), (x + k * 40, y - 280)], 12, 10, c=c)
            for u in (.62, .76, .92):
                g.line([(x - 42, y - 280 * u), (x + 42, y - 280 * u)], 15 if u > .9 else 9, shade(c, .08))
            fill(g, R(x - 50, y - 152, 100, 16, 4), shade(c, .16))
        for sg in (-1, 1):
            for s in (.70, .80):
                x, y = P(sg * 400, 0, s)
                ghe(g, x, y, 300 * s, '#7a4f34', -sg)
        a, d = .68, .92
        fill(g, L([P(-300, Y, a), P(300, Y, a), P(300, Y, d), P(-300, Y, d)]), ['#fffdf4', '#efe8d8'], P(0, Y, a), P(0, Y, d))
        fill(g, L([P(-300, Y, d), P(300, Y, d), P(304, Y - 78, d), P(-304, Y - 78, d)]), ['#f0e9da', '#c9c0ae'])
        for k in range(9):
            X = -270 + k * 67
            g.line([P(X, Y, d), P(X + 4, Y - 74, d)], 4, '#b5ab98', .5)
        for sg in (-1, 1):
            timber(g, [P(sg * 262, Y - 70, d), P(sg * 262, 0, d)], 22, 17, c='#6d4a32')
        for X, s in ((-190, .76), (190, .76), (-200, .85), (200, .85), (0, .71)):  # đĩa và chén
            x, y = P(X, Y, s)
            fill(g, O(x, y, 44 * s, 11 * s), ['#ffffff', '#cfd6d8'])
            fill(g, O(x, y - 1, 28 * s, 6 * s), '#e6ecec')
        if ban_ != 'gan':
            x, y = P(20, Y, .80)
            fill(g, S([(x - 30, y), (x - 36, y - 26), (x - 20, y - 46), (x + 20, y - 46), (x + 36, y - 26), (x + 30, y)]), ['#5f86a8', '#33506c'])
            g.curve([(x + 34, y - 34), (x + 54, y - 40), (x + 58, y - 52)], 8, '#4f7494')
            E(g, x, y - 50, 9, 6, '#7aa0c0')
        if toi:
            nhuom(g, '#5a3a24', .12)

    def lamp(g):
        c = {1944: '#c9b98c', 1953: '#e8a5a0', 1963: '#e08a3c', 1987: '#d9c0a0', 2022: '#2c3034'}[N]
        g.line([(960, -300), (960, 88)], 5, '#4a4440')
        if N == 1963:
            fill(g, O(960, 126, 88, 44), [shade(c, .25), shade(c, -.2)])
        else:
            fill(g, S([(890, 166), (920, 88), (1000, 88), (1030, 166)]), [shade(c, .2), shade(c, -.2)])
        fill(g, O(960, 164, 66, 9), '#fff2cc')

    def floor(g):
        floor_planks(g, 850, 1400, 960, 430, san, 110, key='sàn nhà gạch')
        c = {1944: '#7a3f38', 1953: '#8a5a50', 1963: '#4f7a7c', 1987: '#b58a94', 2022: '#d9d3c6'}[N]
        q = L([P(-620, 0, .86), P(620, 0, .86), P(620, 0, 1.22), P(-620, 0, 1.22)])
        fill(g, q, [shade(c, .06), shade(c, -.12)])                              # thảm
        g.c.drawPath(L([P(-570, 0, .90), P(570, 0, .90), P(570, 0, 1.16), P(-570, 0, 1.16)]), g.stroke_paint(shade(c, .34), 7))
        if not toi:
            fill(g, L([(1330, 850), (1560, 850), (1230, 1010), (900, 1010)]), [('#fff4cc', .42), ('#fff4cc', .06)])
        else:
            falloff(g, 960, 910, 1000, '#141430', .5, .2, .5)
        fade_top(g, 850, 862)

    def alive(g):
        if not toi:
            shaft(g, [(1530, 250), (1640, 220), (1260, 850), (820, 760)], '#fff0c4', .24, 24)
            bui(g, 900, 1560, 260, 820, 26, '#fff4d8', .8)
        else:
            g.glow(960, 170, 90, '#fff2cc', .8)
            g.glow(960, 260, 560, '#ffcf8a', .34)
        if N < 2000:
            g.glow(P(750, 0, .6)[0], P(0, 0, .6)[1] - 20, 90, '#ff8a4a', .4 + .06 * math.sin(g.t * 5))

    def near(g):
        """Bàn tiền cảnh cho cảnh ngồi quanh bàn."""
        fill(g, L([(300, 905), (1620, 905), (1980, 1390), (-60, 1390)]), ['#fffdf4', '#e6decb'])
        for x, y, s in ((560, 990, 1.), (1360, 990, 1.), (960, 960, .8)):
            fill(g, O(x, y, 104 * s, 25 * s), ['#ffffff', '#cfd6d8'])
            fill(g, O(x, y - 3, 68 * s, 15 * s), '#e6ecec')
        for x in range(380, 1700, 130):                                          # nếp ủi khăn
            g.line([(x, 912), (960 + (x - 960) * 1.7, 1390)], 3, '#cfc4ae', .5)
        fill(g, S([(890, 936), (878, 890), (904, 852), (1000, 852), (1024, 890), (1012, 936), (950, 946)]), ['#7aa0c0', '#33506c'], (880, 0), (1024, 0))
        g.curve([(1016, 880), (1060, 872), (1070, 850)], 14, '#5f86a8')
        E(g, 952, 850, 40, 8, '#8ab0cc')
        E(g, 952, 838, 9, 8, '#5f86a8')

    b.layer(.84, room)
    b.layer(.86, lamp)
    b.layer(.92, table)
    b.layer(.95, cabinet)
    b.layer(1., floor)
    b.layer(.93, tu_sang(alive), live=True)
    if ban_ == 'gan':
        b.layer(1.001, tu_sang(near), live=True)
    if toi:
        b.light(960, 200, 900, '#ffcf8a', .5, depth=.86)
    else:
        b.light(1560, 380, 1000, '#fff0c4' if gio == 'sang' else '#ffc98a', .34, depth=.84)


# ================================================================ HC-BG-108
@asset('HC-BG-108', 'Phố người Hoa Liverpool 1940, đèn quán trà trong sương', era='WW2', basis='khu người Hoa cũ quanh Pitt Street và Cleveland Square, Liverpool, gần bến tàu, những năm 1940: nhà gạch George ba tầng, quán trà và nhà trọ thủy thủ tầng trệt, đường lát đá, sương sông Mersey; biển hiệu chỉ có nét vạch', look='trung_tinh')
def pho_hoa(b, gio='dem', suong=True, den=True, dong=False):
    """Góc nhà gạch nhọn như mũi tàu bên phải rẽ khung thành hai phố, cửa quán trà sáng vàng ở đúng góc, phố trái chìm vào sương có cột buồm. Mark: 'suong' phía phố sương, 'giua', 'cua_quan' trước cửa sáng.
    gio: 'dem' | 'sang' sương sớm; suong; den: quán sáng đèn (False: cửa đóng, tối, dùng cho năm 1946); dong: vài bóng thủy thủ."""
    b.floor = 896
    for k, x in dict(suong=560, giua=900, cua_quan=1250).items():
        b.mark(k, x)
    dem = gio == 'dem'
    VL, VR, HY = (-260, 640), (2900, 640), 640
    XC, YB = 1330, 888
    F = {'dem': ('#22356c', '#3f5a94', '#7a94c4'), 'sang': ('#a5b4bc', '#c9d2d2', '#ece6d8')}[gio]

    def f(sg, t, Y):
        """Điểm trên mặt nhà: sg −1 trái / 1 phải, t khoảng cách từ góc, Y độ cao px tại góc."""
        k = t / (t + 900.)
        v = VL if sg < 0 else VR
        return lerp(XC, v[0], k), lerp(YB - Y, v[1], k)

    def quad(sg, t0, t1, Y0, Y1):
        return L([f(sg, t0, Y0), f(sg, t0, Y1), f(sg, t1, Y1), f(sg, t1, Y0)])

    def sky(g):
        nen_troi(g, list(F), [0, .5, 1], -300, 700)
        fill(g, R(-500, 690, 2920, 500), F[2])
        c = mix('#2a3a66' if dem else '#7a8a94', F[2], .45)
        for x, h in ((40, 330), (120, 390), (330, 280), (400, 350)):             # cột buồm, cẩu bến
            g.line([(x, 700), (x, 700 - h)], 7, c)
            g.line([(x - 46, 700 - h * .74), (x + 46, 700 - h * .74)], 4, c)
            for k in (-1, 1):
                g.line([(x, 700 - h), (x + k * 60, 700)], 2, c, .7)
        for i in range(4):
            may_mem(g, 200 + i * 420, 560 - (i % 2) * 90, 1300, 170, F[2], .7, 1.2, 4., (i * 60, i * 40))

    def left(g):
        """Dãy nhà bên kia phố trái, chìm trong sương."""
        for j, (c, xs, k) in enumerate((('#5a5470', ((-500, 330, 520), (-180, 280, 470), (90, 210, 400)), .30), )):
            for x, w, h in xs:
                cc = mix(c if dem else '#a58a80', F[2], k)
                B(g, x, 880 - h, w, h + 40, cc, k=.12)
                B(g, x - 6, 880 - h - 12, w + 12, 16, shade(cc, .14))
                for a in range(int(w / 78)):
                    for z in range(3):
                        s = dem and (a * 3 + z * 5 + x) % 7 == 1
                        B(g, x + 24 + a * 76, 880 - h + 40 + z * 120, 38, 66, '#e8c07a' if s else shade(cc, -.22), k=.1)
                for q in (.2, .7):
                    B(g, x + w * q, 880 - h - 60, 40, 52, shade(cc, -.1), k=.2)
        x = 370                                                                  # đèn phố xa mờ
        g.line([(x, 880), (x, 560)], 9, mix('#2a3050', F[2], .3))

    def corner(g):
        c = '#a3614c'
        H = 860
        for sg in (-1, 1):                                                       # vỉa hè và lòng phố chạy theo chân nhà
            fill(g, L([f(sg, 0, 4), f(sg, 6000, 4), (-500 if sg < 0 else 2420, 780), (-500 if sg < 0 else 2420, 920), (XC, 920)]), ['#4a5478' if dem else '#98a0a2', '#5f6a86' if dem else '#a5a8a8'], (0, 700), (0, 890))
            fill(g, L([f(sg, 0, 4), f(sg, 2600, 4), f(sg, 2600, -34), f(sg, 0, -34)]), ['#8a90a5' if dem else '#c4c4bc', '#7a809a' if dem else '#b0b2ac'])
            g.line([f(sg, 0, -34), f(sg, 2600, -34)], 5, '#c4c8d4' if dem else '#dcdcd4', .8)
        for sg in (-1, 1):
            T = 2600
            m = quad(sg, 0, T, 0, H)
            a, d = f(sg, 0, H), f(sg, 1500, H)
            fill(g, m, [shade(c, .06 if sg < 0 else -.16), shade(c, -.14 if sg < 0 else -.36)], (a[0], 0), (d[0], 0))
            with g.clip(m):
                for Y in range(0, H, 17):
                    g.line([f(sg, 0, Y), f(sg, T, Y)], 1.8, shade(c, -.36), .42)
                r = g.rng(f'gạch góc{sg}')
                for _ in range(160):
                    t, Y = r.uniform(0, 1200), r.randrange(0, H // 17) * 17
                    fill(g, quad(sg, t, t + 40, Y + 1, Y + 16), shade(c, r.uniform(-.24, .16)), a=.6)
            for Y, h in ((300, 22), (H - 30, 34)):
                fill(g, quad(sg, 0, T, Y, Y + h), shade('#cfc0a4', .05 if sg < 0 else -.14))
            for i in range(7):                                                   # cửa sổ kéo tầng trên
                t0 = 90 + i * 210
                for Y0, Y1 in ((380, 560), (640, 790)):
                    sangd = den and dem and (i + Y0 // 100) % 4 == 1
                    fill(g, quad(sg, t0 - 14, t0 + 114, Y0 - 16, Y1 + 20), '#d9cbb0' if sg < 0 else '#b0a48e')
                    fill(g, quad(sg, t0, t0 + 100, Y0, Y1), ['#ffe0a0', '#e6a85c'] if sangd else ['#2c3654', '#465274'] if dem else ['#7a8a94', '#aab8bc'])
                    g.line([f(sg, t0, (Y0 + Y1) / 2), f(sg, t0 + 100, (Y0 + Y1) / 2)], 7, '#e6dcc8')
                    g.line([f(sg, t0 + 50, Y0), f(sg, t0 + 50, Y1)], 5, '#e6dcc8')
            # mặt quán tầng trệt: khung gỗ đỏ sẫm, kính lớn
            for t0, t1 in ((70, 330), (380, 640)) if sg < 0 else ((90, 420),):
                fill(g, quad(sg, t0 - 26, t1 + 26, 0, 276), '#7a2f2c' if sg < 0 else '#5f2424')
                fill(g, quad(sg, t0, t1, 84, 236), (['#ffedb8', '#f4b860'] if den else ['#262c44', '#343c58']))
                for k in range(1, 4):
                    g.line([f(sg, lerp(t0, t1, k / 4), 84), f(sg, lerp(t0, t1, k / 4), 236)], 6, '#5a2420')
                g.line([f(sg, t0, 200), f(sg, t1, 200)], 5, '#5a2420')
                if den:                                                          # bóng ấm chén, người ngồi sau kính
                    for u in (.18, .42, .70, .86):
                        p = f(sg, lerp(t0, t1, u), 84)
                        E(g, p[0], p[1] - 14, 13, 16, '#a5603a', .8)
                    p = f(sg, lerp(t0, t1, .56), 90)
                    fill(g, S([(p[0] - 24, p[1]), (p[0] - 20, p[1] - 46), (p[0], p[1] - 58), (p[0] + 20, p[1] - 46), (p[0] + 24, p[1])]), '#8a4f34', a=.75)
                    E(g, p[0], p[1] - 72, 15, 17, '#8a4f34', .75)
                fill(g, quad(sg, t0 - 26, t1 + 26, 276, 330), ['#8f3630', '#6d2826'])
                r = g.rng(f'biển{sg}{t0}')
                for u in np.linspace(.16, .84, 5):                               # nét vạch, không phải chữ
                    p = f(sg, lerp(t0, t1, u), 303)
                    for k in range(4):
                        g.line([(p[0] + r.uniform(-13, 13), p[1] + r.uniform(-13, 13)), (p[0] + r.uniform(-13, 13), p[1] + r.uniform(-13, 13))], 3.4, '#e6c06a')
        # cửa quán ở đúng góc, vát phẳng
        B(g, XC - 66, YB - 288, 132, 290, '#7a2f2c', k=.2)
        fill(g, R(XC - 48, YB - 238, 96, 236), ['#fff0c0', '#f0b05a'] if den else ['#4a2a28', '#3a2024'])
        if den:
            g.line([(XC, YB - 238), (XC, YB)], 6, '#6d2826')
            for k in (-1, 1):
                B(g, XC + k * 25 - 19, YB - 72, 38, 66, '#8a3a30', k=.2)
        else:
            for i in range(4):
                B(g, XC - 54, YB - 214 + i * 56, 108, 20, '#8a6a4c', k=.2)
        for i in range(17):                                                      # đá góc nhà
            B(g, XC - (22 if i % 2 else 15), YB - 344 - i * 31, 44 if i % 2 else 30, 27, '#cfc0a4', k=.22)
        B(g, XC - 90, YB - 6, 180, 14, '#b5a994', k=.3)
        if dem:
            nhuom(g, '#1a2656', .26)
            if den:
                for sg, t0, t1 in ((-1, 70, 330), (-1, 380, 640), (1, 90, 420)):
                    fill(g, quad(sg, t0, t1, 84, 236), [('#ffe4a4', .50), ('#f4b860', .42)])
                fill(g, R(XC - 48, YB - 238, 96, 166), [('#fff0c4', .7), ('#ffd48a', .5)])
                warm(g, XC - 60, 780, 420, '#ffb050', .30)

    def lantern(g):
        """Đèn lồng tròn giấy đỏ treo tay sắt ở góc, đung đưa nhẹ."""
        x, y = XC - 116, YB - 372
        g.line([(XC, y - 30), (x, y - 30)], 7, '#22242e')
        a = 3 * math.sin(g.t * 1.1)
        with g.at(x, y - 30, rot=a):
            g.line([(0, 0), (0, 26)], 3, '#22242e')
            fill(g, O(0, 66, 44, 40), ['#ff9a5a', '#e0503a', '#a52f2c'] if den else ['#8a3a34', '#5a2428'], (0, 26), (0, 106))
            for k in (-.6, -.2, .2, .6):
                g.curve([(44 * k * .6, 28), (44 * k * 1.3, 66), (44 * k * .6, 104)], 2, '#8a2a24', .7)
            B(g, -16, 22, 32, 8, '#3a2420')
            B(g, -16, 102, 32, 8, '#3a2420')
            for k in (-6, 0, 6):
                g.line([(k, 110), (k * 1.3, 140)], 3, '#e0a040')
        if den:
            g.glow(x, y + 36, 90, '#ffd08a', .7)
            g.glow(x, y + 36, 330, '#ff9a4a', .34)

    def folk(g):
        for x, h, q in ((250, 190, 0), (330, 176, 1), (470, 214, 2)):
            c = mix('#2a3050', F[2], .22)
            fill(g, S([(x - h * .11, 884), (x - h * .13, 884 - h * .62), (x, 884 - h * .82), (x + h * .13, 884 - h * .62), (x + h * .11, 884)]), c)
            E(g, x, 884 - h * .90, h * .07, h * .08, c)
            B(g, x - h * .09, 884 - h * .99, h * .18, h * .06, c)
            fill(g, O(x + h * .20, 884 - h * .40, h * .07, h * .13), c)

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#5f6a86', '#3a425e'] if dem else ['#a5a8a8', '#7f8488'])
        P = Persp(300, 600, 896)
        r = g.rng('đá phố Hoa')
        Z = P.depth(.86, 2.6, 17)
        for j in range(17):
            X = -1700 - r.uniform(0, 70)
            y0, y1 = P(0, 0, Z[j])[1], P(0, 0, Z[j + 1])[1]
            while X < 2600:
                x0, x1 = P(X, 0, Z[j])[0], P(X + 68, 0, Z[j])[0]
                if x1 > -500 and x0 < 2420:
                    c = shade('#6d7896' if dem else '#a8aaa8', r.uniform(-.14, .14))
                    fill(g, S([(x0 + 3, y0 + 2), (x1 - 3, y0 + 2), (x1 - 1, y1 - 2), (x0 + 1, y1 - 2)]), [shade(c, .14), shade(c, -.14)])
                X += 70
        if den:                                                                  # ánh cửa quán loang trên đá ướt
            pool(g, XC - 90, 900, 760, 90, '#ffb860', .55)
            for x, w, a in ((XC, 60, .8), (XC - 210, 100, .45), (XC - 440, 70, .3), (XC + 270, 110, .34)):
                soft(g, L([(x - w, 850), (x + w, 850), (x + w * .7, 1130), (x - w * .7, 1130)]), '#ffd08a', a, 26)
        for x, y, w in ((300, 930, 200), (760, 980, 240)):
            fill(g, O(x, y, w, 13), [(F[2], .6), (F[1], .15)])
        fade_top(g, 850, 862)

    def fog(g):
        if den:
            g.glow(XC, 740, 330, '#ffcf80', .34)
        g.glow(370, 552, 40, '#fff0c4', .8)
        g.glow(370, 552, 230, '#ffe0a0', .34)
        if suong:
            for i in range(7):
                x = (g.t * (10 + i % 3 * 4) + i * 470) % 3100 - 600
                g.glow(x, 850 - (i % 3) * 70, 430, F[2], .30, sy=.26)

    b.layer(.05, dan_kho(sky, y1=1190), live=True)
    b.layer(.36, left)
    if dong:
        b.layer(.62, folk)
    b.layer(.88, corner)
    b.layer(1., floor)
    b.layer(.86, tu_sang(fog), live=True)
    b.layer(.90, tu_sang(lantern), live=True)
    if den:
        b.light(XC - 30, 720, 620, '#ffb85e', .5, flicker=.02, depth=.88)


# ================================================================ HC-BG-109
@asset('HC-BG-109', 'Kho hàng nhà sàn bên sông, đèn dầu, võng', era='WW2', basis='barracão, kho kiêm cửa hàng của chủ rừng cao su Amazon thời lính cao su 1943 tới 1945: nhà gỗ trên cọc, mái lá cọ, sàn nẹp paxiúba, quầy hàng và sổ nợ, bánh cao su hun khói hình bầu, võng mắc sát nhau, mũ rơm treo thành hàng', look='trung_tinh')
def kho_song(b, gio='toi', mu=8, vong=True, nguoi=False):
    """Mái lá đổ xiên từ trên trái xuống phải, quầy hàng và kệ đầy ắp trong vùng đèn dầu bên trái, bên phải mở ra hiên treo võng và con sông rộng còn vệt sáng cuối ngày. Mark: 'quay' trước quầy, 'giua', 'hien' bên lan can.
    gio: 'toi' chạng vạng | 'dem' | 'sang'; mu: số mũ rơm trên hàng móc; vong: võng; nguoi: có người nằm võng."""
    b.floor = 896
    for k, x in dict(quay=560, giua=940, hien=1400).items():
        b.mark(k, x)
    sang = gio == 'sang'
    T = {'toi': ['#33305f', '#7a4f7c', '#e08a62', '#ffc77a'], 'dem': ['#0f1a42', '#1c2f66', '#36558f', '#5a7cb4'], 'sang': ['#8fbcd0', '#c4dcd8', '#f4ecc8', '#fff4d4']}[gio]

    def sky(g):
        nen_troi(g, T, [0, .45, .82, 1], -300, 640)
        if gio == 'dem':
            stars(g, -500, 2420, -290, 460, 120)
            trang(g, 1500, 250, 40)
        for i in range(4):
            may_mem(g, 700 + i * 380, 300 + (i % 3) * 90, 1100, 80, T[3], .5, 1.2, 5., (i * 70, i * 50))
        c = {'toi': '#3f3350', 'dem': '#16244e', 'sang': '#5f8468'}[gio]
        r = g.rng('rừng bờ kia')
        p = [(-500, 700)]
        for x in range(-500, 2430, 38):
            p.append((x, 610 - r.uniform(0, 40) - (34 if r.random() < .12 else 0)))
        fill(g, S(p + [(2430, 700)]), [shade(c, .10), shade(c, -.1)])
        for x, h in ((1180, 120), (1630, 150), (1890, 110)):                     # cọ vượt tán
            g.line([(x, 620), (x + 8, 620 - h)], 5, c)
            for a in range(0, 360, 40):
                q = math.radians(a)
                g.curve([(x + 8, 620 - h), (x + 8 + 26 * math.cos(q), 612 - h + 14 * math.sin(q)), (x + 8 + 44 * math.cos(q), 628 - h + 18 * math.sin(q))], 4, c)
        mat_nuoc(g, 640, 1190, [T[3], T[2], T[1]], 'sông Amazon', n=90, a=.35)

    def river(g):
        lap_lanh(g, 900, 1900, 654, 850, '#ffe6b4' if gio == 'toi' else '#dfeaff', .7, 34)
        x = 1760 - (g.t * 5) % 60                                                # thuyền độc mộc buộc bến
        fill(g, S([(x - 90, 776), (x - 60, 790), (x + 70, 790), (x + 104, 772), (x + 60, 780), (x - 50, 780)]), '#2f2430' if not sang else '#6d4c38')

    def wall(g):
        """Mái lá xiên, vách ván trái, kệ hàng, cột nhà, lan can hiên."""
        c = '#8a6446'
        fill(g, L([(-500, -300), (620, -300), (620, 890), (-500, 890)]), [shade(c, -.18), shade(c, -.30)])
        planks_v(g, -500, 620, -300, 890, 74, shade(c, -.12), key='vách kho')
        r = g.rng('kệ hàng')
        for j, y in enumerate((300, 436, 572)):                                  # ba tầng kệ
            B(g, -480, y, 1010, 16, shade(c, .16), k=.3)
            x = -460
            while x < 490:
                k = r.random()
                if k < .34:                                                      # hộp sắt
                    w = r.uniform(34, 48)
                    q = r.choice(('#c97a4a', '#d9b45c', '#5f8a8c', '#b5504a', '#dcd3bc'))
                    for z in range(r.choice((1, 2))):
                        B(g, x, y - 48 - z * 48, w, 47, q, r=4, k=.35)
                        B(g, x, y - 34 - z * 48, w, 16, shade(q, .34))
                elif k < .62:                                                    # chai
                    w = 26
                    q = r.choice(('#5f8a6a', '#8a5a34', '#a5c4c0'))
                    fill(g, S([(x, y), (x, y - 58), (x + 8, y - 74), (x + 8, y - 94), (x + 18, y - 94), (x + 18, y - 74), (x + 26, y - 58), (x + 26, y)]), [shade(q, .3), shade(q, -.2)])
                elif k < .82:                                                    # bao nhỏ
                    w = r.uniform(54, 74)
                    bao(g, x + w / 2, y, w, 64, '#cbb58c')
                else:                                                            # cuộn vải
                    w = 78
                    for z in range(3):
                        B(g, x, y - 22 - z * 21, w, 20, ('#a5503f', '#4f6d8a', '#d9a54c')[z], r=9, k=.3)
                x += w + r.uniform(5, 18)
        g.line([(-480, 660), (610, 660)], 12, shade(c, .10))                      # hàng móc mũ rơm chạy trên quầy
        timber(g, [(620, -300), (620, 890)], 44, 44, c='#7a5638')
        timber(g, [(1500, -300), (1500, 890)], 34, 34, c='#6d4c34')
        timber(g, [(2040, -300), (2040, 890)], 34, 34, c='#6d4c34')
        for y in (742, 806):                                                     # lan can
            g.line([(620, y), (2420, y)], 13, '#7a5a3e')
        for i in range(9):
            g.line([(1520 + i * 104, 742), (1520 + i * 104, 890)], 10, '#7a5a3e')
        # mái lá xiên
        q = L([(-500, -300), (2420, -300), (2420, 214), (1500, 120), (620, 30), (-500, -90)])
        fill(g, q, ['#6d5238', '#8f6f48'])
        with g.clip(q):
            for j in range(9):
                y0 = 270 - j * 62
                for x in range(-520, 2440, 26):
                    y = y0 + (x - 2420) * .102
                    g.line([(x, y), (x + r.uniform(-9, 9), y - r.uniform(52, 86))], 10, shade('#a5814f', r.uniform(-.3, .16)), .85)
        for x in range(-500, 2430, 15):
            y = 214 + (x - 2420) * .102
            g.line([(x, y - 12), (x + r.uniform(-7, 7), y + r.uniform(12, 44))], 6, shade('#a5814f', r.uniform(-.34, .10)))
        if not sang:
            nhuom(g, '#2a1c3a' if gio == 'toi' else '#101a44', .30)
            warm(g, 330, 560, 620, '#ffb45e', .56)

    def hats(g):
        for i in range(mu):
            x, y = -40 + i * 82, 658
            g.line([(x, y), (x, y + 14)], 6, '#3a2a20')
            fill(g, O(x, y + 34, 38, 34), ['#e6c98a', '#b5924c'])
            fill(g, O(x, y + 34, 20, 19), ['#f4dfa8', '#c9a55c'])
            g.c.drawPath(O(x, y + 34, 21, 20), g.stroke_paint('#7a4a34', 5))
        if not sang:
            nhuom(g, '#2a1c3a', .16)

    def hammocks(g):
        if not vong:
            return
        for i, (a, d, sg, c) in enumerate((((640, 420), (1484, 440), 210, '#d9c49a'), ((1516, 430), (2030, 440), 190, '#c98a6a'), ((660, 380), (1484, 380), 130, '#8fa5a0'))):
            n = 16
            pt = lambda u, o=0: (lerp(a[0], d[0], u), lerp(a[1], d[1], u) + (sg + o) * 4 * u * (1 - u))
            top, bot = [pt(.16 + .68 * k / n) for k in range(n + 1)], [pt(.16 + .68 * k / n, 58 * math.sin(math.pi * k / n)) for k in range(n + 1)]
            for e, q in ((a, top[0]), (d, top[-1])):
                for o in (-8, 0, 8):
                    g.line([e, (q[0], q[1] + o)], 2.4, '#cbb890')
            if nguoi and i < 2:
                m = pt(.5)
                fill(g, S([(m[0] - 130, m[1] - 4), (m[0] - 60, m[1] - 34), (m[0] + 60, m[1] - 26), (m[0] + 150, m[1] - 20), (m[0] + 150, m[1] + 20), (m[0] - 130, m[1] + 20)]), '#7a6a5a')
                E(g, m[0] - 158, m[1] - 34, 27, 28, '#a5774f')
                E(g, m[0] - 166, m[1] - 48, 27, 18, '#2a2220')
            fill(g, S(top + bot[::-1]), [shade(c, .16), shade(c, -.26)])
            for k in (4, 8, 12):
                g.line([top[k], bot[k]], 3, shade(c, -.3), .6)
            g.curve(top, 5, shade(c, .3))
        if not sang:
            nhuom(g, '#2a1c3a' if gio == 'toi' else '#101a44', .30)

    def counter(g):
        """Quầy, sổ nợ, cân treo, bánh cao su hun khói chất đống."""
        x0, x1, y = -500, 440, 890
        planks_v(g, x0, x1, y - 170, y, 62, '#94694a', key='quầy')
        B(g, x0, y - 190, x1 - x0 + 24, 24, '#b5895c', k=.35)
        with g.at(230, y - 194, rot=-3):                                         # sổ nợ mở
            fill(g, L([(-78, 0), (0, -5), (78, 0), (78, -10), (0, -16), (-78, -10)]), ['#f8eed2', '#cdbd94'])
            for k in range(3):
                g.line([(-66 + k * 6, -9 - k), (-10, -13 + k)], 2, '#6d5a44', .7)
                g.line([(10, -13 + k), (66 - k * 6, -9 - k)], 2, '#6d5a44', .7)
        x = 20                                                                   # cân đĩa
        g.line([(x, y - 190), (x, y - 300)], 8, '#8a6a34')
        g.line([(x - 74, y - 292), (x + 74, y - 304)], 6, '#c9a24e')
        for k, yy in ((-74, y - 292), (74, y - 304)):
            for q in (-26, 26):
                g.line([(x + k, yy), (x + k + q, yy + 56)], 2, '#8a6a34')
            fill(g, L([(x + k - 32, yy + 56), (x + k + 32, yy + 56), (x + k + 18, yy + 68), (x + k - 18, yy + 68)]), '#d9b45c')
        for x, yy, w in ((1620, 892, 150), (1780, 892, 160), (1950, 892, 150), (1700, 812, 150), (1862, 810, 156)):   # bánh cao su
            contact(g, x, yy, w * .5, 8, .3)
            fill(g, S([(x - w * .5, yy - 38), (x - w * .34, yy - 78), (x, yy - 88), (x + w * .34, yy - 78), (x + w * .5, yy - 38), (x + w * .32, yy - 4), (x - w * .32, yy - 4)]), ['#6d5444', '#3a2c28', '#1f1a1c'], (x - w * .3, yy - 88), (x + w * .3, yy))
            fill(g, O(x + w * .30, yy - 42, w * .10, w * .15), '#4f3c34')
            g.curve([(x - w * .34, yy - 64), (x - w * .1, yy - 78), (x + w * .16, yy - 76)], 5, '#a58a74', .6)
        if not sang:
            warm(g, 330, 700, 420, '#ffb45e', .30)

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#7a5a40', '#5f4532'])
        P = Persp(1050, 540, 896)
        r = g.rng('nẹp paxiúba')
        X = -2600
        while X < 2600:                                                          # nẹp cọ chạy vào sâu, khe hở tối
            w = r.uniform(58, 84)
            c = shade('#a5794f', r.uniform(-.16, .12))
            fill(g, L([P(X, 0, .86), P(X + w - 8, 0, .86), P(X + w - 8, 0, 2.6), P(X, 0, 2.6)]), [shade(c, -.10), shade(c, .06)], (0, 850), (0, 1200))
            g.line([P(X + w - 5, 0, .86), P(X + w - 5, 0, 2.6)], 5, '#2c1f1a')
            X += w
        if not sang:
            nhuom(g, '#2a1c3a' if gio == 'toi' else '#101a44', .26)
            pool(g, 420, 930, 560, 80, '#ffb45e', .7)
            fill(g, L([(1060, 852), (1700, 852), (1900, 1060), (1100, 1060)]), [(T[3], .34), (T[3], .02)])
        fade_top(g, 850, 862)

    def lamps(g):
        for x, y, s in ((370, 640, 1.5), (1060, 300, 1.)):
            if x > 1000:
                g.line([(x, 90), (x, y - 40)], 3, '#2a2220')
            den_bao(g, x, y, s)
            if not sang:
                flame(g, x, y - 16 * s, 14 * s)
                g.glow(x, y - 24 * s, 46 * s, '#ffe6b0', .9)
                g.glow(x, y - 24 * s, 330 * s, '#ffb45e', .17)
        if not sang:                                                             # thiêu thân quanh đèn
            for i in range(5):
                a = g.t * (1.6 + i * .3) + i * 1.9
                E(g, 370 + (46 + i * 13) * math.cos(a), 600 + (30 + i * 8) * math.sin(a * 1.4), 3.4, 2.4, '#fff0cc', .8)

    b.layer(.05, dan_kho(sky, y1=1190), live=True)
    b.layer(.30, river, live=True)
    b.layer(.86, wall)
    b.layer(.88, hats)
    b.layer(.89, hammocks)
    b.layer(.95, counter)
    b.layer(1., floor)
    b.layer(.94, tu_sang(lamps), live=True)
    if not sang:
        b.light(370, 610, 700, '#ffb45e', .52, flicker=.04, depth=.94)
    b.light(1500, 560, 900, T[3], .22, depth=.05)


# ================================================================ HC-BG-110
@asset('HC-BG-110', 'Rừng cao su trước bình minh, sương và đốm đèn đội đầu', era='WW2', basis='rừng Amazon thời lính cao su 1943 tới 1945: cây cao su mọc hoang rải rác trong rừng già, lối mòn vòng gọi là estrada, vết cạo chéo hình chữ V, cốc thiếc nhỏ, đèn dầu đội trán đi cạo trước bình minh', look='trung_tinh')
def rung_cao_su(b, gio='truoc_sang', den=6, mua=False, vet=True):
    """Thân cây khổng lồ làm cột hai bên, lối mòn uốn vào khe sáng xanh đục ở giữa, đốm đèn vàng rải từ gần tới xa trong sương. Mark: 'cay' cạnh cây cạo bên trái, 'giua', 'loi_mon', 'cay_phai'.
    gio: 'truoc_sang' | 'sang' nắng xuyên tán; den: số đốm đèn trong rừng (0 là tắt hết); mua; vet: vết cạo và cốc mủ."""
    b.floor = 896
    for k, x in dict(cay=560, giua=920, loi_mon=1080, cay_phai=1400).items():
        b.mark(k, x)
    sang = gio == 'sang'
    F = ['#0c2232', '#173c4c', '#3f7478', '#86b3a6'] if not sang else ['#5a8a5c', '#a5c47c', '#eae6a4', '#fff4c4']
    K = '#467c7e' if not sang else '#d9dc9c'

    def than(g, x, y, w, h, c, key, re=1., cong=.06):
        """Thân cây có bạnh gốc, vỏ sọc nhẹ."""
        r = g.rng(f'thân{key}')
        ng = r.uniform(-1, 1) * cong * h
        p = [(x - w * (.5 + .9 * re), y), (x - w * .62, y - h * .10), (x - w * .46, y - h * .28), (x - w * .40 + ng, y - h), (x + w * .40 + ng, y - h), (x + w * .46, y - h * .28), (x + w * .64, y - h * .09), (x + w * (.5 + .8 * re), y)]
        q = S(p[:3] + [(p[3][0] - ng * .4, y - h * .6), p[3], p[4], (p[4][0] - ng * .4, y - h * .6)] + p[5:])
        fill(g, q, [shade(c, .20), c, shade(c, -.38)], (x - w * .5, 0), (x + w * .55, 0))
        with g.clip(q):
            for _ in range(int(h / 26)):
                yy, xx = y - r.uniform(0, h), x + r.uniform(-.45, .45) * w
                g.curve([(xx, yy), (xx + r.uniform(-4, 4), yy - 30), (xx + r.uniform(-6, 6), yy - 66)], max(1.2, w * .02), shade(c, r.choice((-.3, .24))), .5)
        return ng

    def sky(g):
        nen_troi(g, F[:2] + F[2:3] + F[3:], [0, .35, .75, 1], -300, 720)
        fill(g, R(-500, 716, 2920, 480), F[3])
        g.glow(1060, 560, 520, '#cfeedd' if not sang else '#fffbe0', .42 if not sang else .7, sy=1.1)
        r = g.rng('thân xa')
        for i in range(46):
            x = -480 + i * 63 + r.uniform(-26, 26)
            w = r.uniform(9, 26)
            k = .66 + r.uniform(-.1, .1)
            fill(g, L([(x - w * .6, 860), (x - w * .4, -300), (x + w * .4, -300), (x + w * .6, 860)]), mix('#12303a' if not sang else '#4f6d3c', K, k))
        for i in range(60):                                                      # tán xa
            x, y = r.uniform(-500, 2420), r.uniform(-300, 130)
            E(g, x, y, r.uniform(70, 150), r.uniform(28, 60), mix('#12303a' if not sang else '#3f6a34', K, r.uniform(.4, .7)), .8)

    def mid(g):
        r = g.rng('thân giữa')
        c = '#16343c' if not sang else '#5f6a44'
        for x, w in ((-330, 54), (-120, 40), (110, 66), (400, 36), (690, 44), (1290, 40), (1500, 58), (1760, 44), (2010, 64), (2260, 50)):
            than(g, x + r.uniform(-20, 20), 868, w, 1200, mix(c, K, .34), f'giữa{x}', .5)
        for x, y, h in ((560, 850, 210), (1390, 856, 240), (1880, 856, 280), (-40, 856, 300)):           # cọ bụi
            for a in range(-70, 71, 20):
                q = math.radians(a)
                e = (x + h * .9 * math.sin(q), y - h * math.cos(q) * .9)
                g.curve([(x, y), ((x + e[0]) / 2, (y + e[1]) / 2 - h * .16), e], 5, mix(c, K, .22))
                for u in np.linspace(.3, 1, 9):
                    px, py = lerp(x, e[0], u), lerp(y, e[1], u) - h * .30 * u * (1 - u)
                    g.line([(px, py), (px + 20 * math.cos(q) + 8, py + 30)], 4, mix(c, K, .22))
        for x0, x1, y in ((130, 420, 330), (760, 1290, 60), (1500, 1980, 260)):                             # dây leo
            g.curve([(x0, y - 300), (lerp(x0, x1, .3), y + 60), (lerp(x0, x1, .7), y + 80), (x1, y - 280)], 7, mix(c, K, .2))

    def near(g):
        """Hai cây cao su lớn: trái có vết cạo và cốc, phải là gốc bạnh khổng lồ."""
        c = '#8a9488' if not sang else '#a5a088'
        ng = than(g, 330, 892, 170, 1250, c, 'cao su', .35, .02)
        r = g.rng('đốm vỏ')
        for _ in range(16):                                                      # đốm địa y
            E(g, 330 + r.uniform(-70, 60), 892 - r.uniform(60, 900), r.uniform(8, 22), r.uniform(6, 14), shade(c, .26), .5)
        if vet:
            for j in range(6):                                                   # vết cạo chéo hai cánh
                y = 470 + j * 34
                for sg in (-1, 1):
                    g.line([(330 + sg * 66, y - 40), (330, y)], 8, '#5a3a2c')
                    g.line([(330 + sg * 66, y - 36), (330, y + 4)], 3, '#f4ecdc', .9)
            g.line([(330, 474), (330, 700)], 6, '#fbf6ea')
            fill(g, L([(302, 704), (358, 704), (350, 756), (310, 756)]), ['#d9dcd8', '#8a9294'])
            fill(g, O(330, 704, 28, 7), '#fffdf4')
        than(g, 1720, 900, 270, 1250, '#5f6a5c' if not sang else '#8f8464', 'bạnh gốc', .95, .02)
        for k in (-1, 1):                                                        # bạnh vè
            fill(g, S([(1720 + k * 70, 560), (1720 + k * 130, 760), (1720 + k * 330, 900), (1720 + k * 60, 900)]), ['#7a8472' if not sang else '#a59a78', '#36423c' if not sang else '#6d6448'], (1720 + k * 60, 0), (1720 + k * 330, 0))
        than(g, -190, 900, 210, 1250, '#4a5a54' if not sang else '#7a7450', 'mép trái', .5, .02)
        g.curve([(1590, -300), (1510, 60), (1560, 330), (1640, 470), (1660, 640)], 15, '#4a5a48')
        g.curve([(1810, -300), (1850, 100), (1790, 420), (1850, 700)], 11, '#56664e')
        for i in range(11):                                                      # dương xỉ bám
            a = -100 + i * 20
            q = math.radians(a)
            g.curve([(1640, 420), (1640 + 60 * math.sin(q), 400 - 60 * math.cos(q)), (1640 + 110 * math.sin(q), 440 - 60 * math.cos(q))], 9, '#5f8a5c' if not sang else '#7fa552')
        if not sang:
            nhuom(g, '#0f2c3c', .36)
            warm(g, 420, 640, 260, '#ffb45e', .26)

    def floor(g):
        c = '#4a5a44' if not sang else '#7a7a44'
        fill(g, S([(-520, 846), (500, 854), (1100, 850), (2440, 846), (2460, 1420), (-520, 1420)]), [shade(c, .14), c, shade(c, -.40)], (0, 846), (0, 1280))
        fill(g, S([(1010, 850), (1110, 850), (1190, 890), (1330, 960), (1500, 1100), (1640, 1400), (560, 1400), (640, 1100), (760, 960), (900, 890)]), ['#8a7a5c' if not sang else '#c4a874', '#5f5240' if not sang else '#8a7450'])
        r = g.rng('lá mục')
        for _ in range(900):
            x, y = r.uniform(-490, 2410), 856 + 440 * r.random() ** 1.3
            k = lerp(.6, 2., (y - 856) / 440)
            E(g, x, y, 11 * k, 4.4 * k, shade(r.choice(('#7a6a44', '#5f7048', '#8a5f3c', '#4a5f44')), r.uniform(-.24, .22)), .9, rot=r.uniform(-40, 40))
        if not sang:
            nhuom(g, '#0f2c3c', .34)
            pool(g, 960, 900, 520, 52, '#b5d6c0', .34)
        fade_top(g, 846, 866)

    def lights(g):
        """Đốm đèn đội trán lắc theo bước đi, sương trôi, giọt sương rơi."""
        for i in range(5):
            x = (g.t * (7 + 2 * (i % 3)) + i * 620) % 3100 - 600
            g.glow(x, 800 - (i % 3) * 90, 460, F[3], .34 if not sang else .24, sy=.24)
        ps = ((1150, .36), (640, .84), (1330, .62), (880, .50), (1010, .26), (1240, .42), (760, .32), (1450, .38))
        for i, (x, s) in enumerate(ps[:den]):                                    # người cạo mủ đi dọc lối, đèn đội trán
            f = -1 if i % 2 else 1
            xx, yy = x + 30 * s * math.sin(g.t * .35 + i * 2.1), 868 - (.84 - s) * 70
            h = 300 * s
            bong_nguoi(g, xx, yy, h, '#1c3a40', f'cạo{i}', da='#3f5a58', a=.86, f=f)
            q = (xx + f * h * .05, yy - h * .97 - 3 * s * abs(math.sin(g.t * 2.4 + i)))
            shaft(g, [(q[0], q[1] - 5 * s), (q[0], q[1] + 5 * s), (q[0] + f * 300 * s, q[1] + 170 * s), (q[0] + f * 320 * s, q[1] + 10 * s)], '#ffc870', .30, 9)
            g.glow(*q, 190 * s, '#ff9f3a', .62)
            g.glow(*q, 40 * s, '#fff0c4', 1.)
        if vet and den:
            u = (g.t * .5) % 1.
            E(g, 330, 700 - 10 * (1 - u), 4, 5, '#fffdf4', .9)
        if sang:
            for x in (700, 980, 1280):
                shaft(g, [(x, -200), (x + 90, -200), (x - 160, 900), (x - 360, 900)], '#fff4c0', .22, 24)
            bui(g, 500, 1500, 200, 860, 30, '#fff8d8', .8)
        if mua:
            hat_mua(g, 90, a=.3)

    def front(g):
        for x, f in ((-210, 1), (2010, -1)):
            for i in range(8):
                a = math.radians(-20 + i * 16)
                g.curve([(x, 1120), (x + f * 200 * math.sin(a), 1010 - 160 * math.cos(a)), (x + f * 420 * math.sin(a), 1080 - 120 * math.cos(a))], 26, truoc('#2c4a3c'))

    b.layer(.05, dan_kho(sky, y1=1190), live=True)
    b.layer(.45, mid)
    b.layer(.90, near)
    b.layer(1., floor)
    b.layer(.62, tu_sang(lights), live=True)
    b.layer(1.6, front, blur=12)
    b.light(1060, 560, 900, F[3], .30, depth=.05)
    if den:
        b.light(640, 640, 420, '#ffb95e', .34, flicker=.03, depth=.62)


# ================================================================ HC-BG-111
@asset('HC-BG-111', 'Phòng Bản đồ với bàn đèn hộp và tủ ngăn kéo cao', era='WW3', basis='phòng bản đồ giấy của một nước hư cấu, tương lai gần: bàn soi có mặt kính sáng từ dưới, tủ ngăn kéo dẹt cao kịch trần có thang trượt, ống đựng bản đồ; đường nét trên bản đồ là địa hình bịa', look='trung_tinh')
def phong_ban_do(b, den='het', gio='dem', mua=False, trong_=False):
    """Đêm, nguồn sáng hắt ngược từ dưới lên: hai hàng bàn soi sáng trắng xanh chạy sâu vào bàn lớn cuối phòng, vách tủ ngăn kéo dựng đứng hai bên như hẻm núi. Mark: 'ban' cạnh bàn soi trái, 'giua' lối giữa, 'thang' cạnh thang trượt.
    den: 'het' mọi bàn sáng | 'mot' chỉ bàn cuối | 'tat' còn đèn khẩn; gio: 'dem' | 'ngay'; mua: mưa trên giếng trời; trong_: ngăn kéo rút rỗng."""
    b.floor = 896
    for k, x in dict(ban=560, giua=960, thang=1400).items():
        b.mark(k, x)
    P = Persp(960, 470, 896)
    ngay = gio == 'ngay'
    D = '#1c3440'
    ON = {'het': 1., 'mot': 0., 'tat': 0.}[den]

    def room(g):
        S0, X, H = .30, 1010, 1150
        fill(g, R(-500, -300, 2920, 1190), '#0f1e28')
        a, d = P(-X, 0, S0), P(X, H, S0)
        fill(g, R(a[0], d[1], d[0] - a[0], a[1] - d[1]), [shade(D, .16), shade(D, .02)])
        fill(g, L([P(-X, 0, S0), P(X, 0, S0), P(X, 0, 1.2), P(-X, 0, 1.2)]), ['#2f4c58', '#3f5f6c'], (0, a[1]), (0, 896))
        for s in P.depth(S0, 1.1, 9):
            g.line([P(-X, 0, s), P(X, 0, s)], 1.6 * s, '#1c3440', .8)
        for x in range(-900, 1000, 180):
            g.line([P(x, 0, S0), P(x, 0, 1.2)], 1.6, '#1c3440', .8)
        fill(g, L([P(-X, H, S0), P(X, H, S0), P(X, H, 3.), P(-X, H, 3.)]), ['#1a2c38', '#0f1c26'])
        k0, k1 = .40, .62                                                        # giếng trời
        fill(g, L([P(-260, H, k0), P(260, H, k0), P(260, H, k1), P(-260, H, k1)]), ['#3a5a90', '#5f84b4'] if not ngay else ['#dff0f4', '#ffffff'])
        for x in (-260, -87, 87, 260):
            g.line([P(x, H, k0), P(x, H, k1)], 5, '#10202a')
        # vách cuối: bàn đứng gắn bản đồ địa hình lớn
        x0, y0, x1, y1 = P(-420, 900, S0)[0], P(0, 900, S0)[1], P(420, 0, S0)[0], P(0, 330, S0)[1]
        m = R(x0, y0, x1 - x0, y1 - y0)
        fill(g, m, ['#e6f4f0', '#a5d0d0'] if den != 'tat' else ['#3f5a64', '#2c444e'])
        with g.clip(m):
            r = g.rng('đồng mức')
            for cx, cy, n in ((x0 + 70, y0 + 60, 5), (x0 + 180, y0 + 110, 6), (x1 - 30, y0 + 50, 4)):
                for k in range(n):
                    g.c.drawPath(S([(cx + (12 + 13 * k) * math.cos(t) * r.uniform(.86, 1.14), cy + (8 + 9 * k) * math.sin(t) * r.uniform(.86, 1.14)) for t in np.linspace(0, 5.6, 9)]), g.stroke_paint('#4f8a8c', 1.6))
            g.curve([(x0, y1 - 40), (x0 + 90, y1 - 70), (x0 + 160, y1 - 30), (x1, y1 - 60)], 4, '#4f7fb4')
        g.c.drawPath(m, g.stroke_paint('#7a6448', 7))
        for sg in (-1, 1):                                                       # vách tủ ngăn kéo dẹt
            w = L(o_vach(P, sg * X, S0, 3., 0, H))
            c = '#4f6a6c' if sg < 0 else '#456064'
            fill(g, w, [shade(c, -.20), shade(c, .04)], P(sg * X, 0, S0), P(sg * X, 0, 1.6))
            ss = P.depth(S0, 2.6, 13)
            r = g.rng(f'ngăn{sg}')
            for i in range(13):
                for j in range(19):
                    Y = 40 + j * 58
                    p = o_vach(P, sg * X, lerp(ss[i], ss[i + 1], .06), lerp(ss[i], ss[i + 1], .94), Y, Y + 50)
                    mo = trong_ and r.random() < .3
                    fill(g, L(p), shade(c, r.uniform(-.05, .12)) if not mo else '#0c1820')
                    m0, m1 = P(sg * X, Y + 25, lerp(ss[i], ss[i + 1], .40)), P(sg * X, Y + 25, lerp(ss[i], ss[i + 1], .60))
                    if ss[i] > .38:
                        g.line([m0, m1], max(1.6, 5 * ss[i]), '#d9b45c')
                g.line([P(sg * X, 0, ss[i]), P(sg * X, H, ss[i])], max(2, 9 * ss[i]), shade(c, -.36))
        falloff(g, 960, 470, 1400, '#08121c', .62, .22)

    def ladder(g):
        """Thang trượt dựa vách tủ bên phải."""
        a, d = P(700, 0, .86), P(985, 1010, .86)
        e = P(700, 0, .98), P(985, 1010, .98)
        for p, q in ((a, d), e):
            timber(g, [p, q], 15, 12, c='#a57a4a')
        for k in range(1, 13):
            u = k / 13
            g.line([(lerp(a[0], d[0], u), lerp(a[1], d[1], u)), (lerp(e[0][0], e[1][0], u), lerp(e[0][1], e[1][1], u))], 9, '#c4965c')
        g.line([P(990, 1000, .5), P(990, 1000, 1.9)], 10, '#d9b45c')

    def tables(g):
        """Hai hàng bàn soi và bàn lớn cuối phòng."""
        r = g.rng('bản đồ trên bàn')
        rows = [(s, sg) for s in (.42, .54, .70, .92) for sg in (-1, 1)] + [(.36, 0)]
        for s, sg in sorted(rows):
            Y, dz = 205, .84
            X0, X1 = (300, 700) if sg > 0 else (-700, -300) if sg < 0 else (-230, 230)
            on = ON if sg else (den != 'tat')
            s1, s0 = s, s * dz
            c = '#36505c'
            fill(g, L([P(X0, 0, s1), P(X0, Y, s1), P(X1, Y, s1), P(X1, 0, s1)]), [shade(c, .06), shade(c, -.36)])
            xi = X1 if sg < 0 else X0
            if sg:
                fill(g, L([P(xi, 0, s1), P(xi, Y, s1), P(xi, Y, s0), P(xi, 0, s0)]), [shade(c, .16), shade(c, -.24)])
            for k in (.33, .66):
                g.line([P(lerp(X0, X1, k), 0, s1), P(lerp(X0, X1, k), Y - 40, s1)], 3 * s, '#142630')
            fill(g, L([P(X0, Y - 40, s1), P(X1, Y - 40, s1), P(X1, Y, s1), P(X0, Y, s1)]), '#7a6448')
            t = L([P(X0, Y, s0), P(X1, Y, s0), P(X1, Y, s1), P(X0, Y, s1)])
            fill(g, t, ['#dff6f4', '#ffffff'] if on else ['#4f6c78', '#6d8a94'])
            with g.clip(t):
                for k in range(7):
                    u, v = r.uniform(.05, .8), r.uniform(.2, .9)
                    q = [P(lerp(X0, X1, u + .10 * i), Y, lerp(s0, s1, min(1, max(0, v + r.uniform(-.25, .25))))) for i in range(4)]
                    g.curve(q, max(1.2, 3.4 * s), r.choice(('#4f9a8c', '#c97a4a', '#4f7fb4')), .8)
            g.c.drawPath(t, g.stroke_paint('#a58a5c', 5 * s))
            if s > .5 and sg:                                                    # ống bản đồ, thước, kính lúp
                p = P(lerp(X0, X1, .24 if sg < 0 else .76), Y, lerp(s0, s1, .35))
                for k in range(3):
                    B(g, p[0] - 60 * s, p[1] - (12 + 17 * k) * s, 120 * s, 16 * s, ('#c9a878', '#8f5a44', '#dccba4')[k], r=6 * s, k=.35)
        falloff(g, 960, 640, 1500, '#08121c', .30, .4)

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#466874', '#2c4450'])
        lat_da(g, P, -1500, 1500, .86, 2.6, '#4f717c', 180, 8, 'gạch phòng bản đồ', .9)
        if den == 'het':                                                         # bóng bàn sáng soi xuống nền
            for x in (330, 1590):
                soft(g, L([(x - 200, 850), (x + 200, 850), (x + 250, 1050), (x - 250, 1050)]), '#d9f6f4', .40, 30)
        soft(g, L([(860, 850), (1060, 850), (1160, 1130), (760, 1130)]), '#d9f6f4', .20 if den != 'tat' else .05, 30)
        falloff(g, 960, 910, 1200, '#08121c', .55, .3, .5)
        fade_top(g, 850, 862)

    def alive(g):
        """Ánh hắt từ mặt bàn, bụi giấy lơ lửng, mưa trên giếng trời."""
        w = 1 + .015 * math.sin(g.t * 9)
        if ON:
            for s, sg in ((.92, -1), (.92, 1), (.70, -1), (.70, 1), (.54, -1), (.54, 1)):
                p = P(sg * 500, 205, s * .92)
                g.glow(p[0], p[1] - 30 * s, 400 * s * w, '#c4f4f4', .30, sy=.8)
                shaft(g, [P(sg * 700, 210, s * .92), P(sg * 300, 210, s * .92), P(sg * 240, 760, s * .92), P(sg * 800, 760, s * .92)], '#d9fafa', .10, 26)
        if den != 'tat':
            g.glow(960, 330, 360, '#d9f8f4', .42)
        else:
            g.glow(960, 200, 360, '#ff7a5a', .22 + .10 * math.sin(g.t * 2.4))
        bui(g, 400, 1520, 260, 860, 34, '#eafcfa', .7)
        if mua:
            with g.clip(L([P(-260, 1150, .40), P(260, 1150, .40), P(260, 1150, .62), P(-260, 1150, .62)])):
                hat_mua(g, 40, x0=700, x1=1220, a=.6)

    b.layer(.82, room)
    b.layer(.90, ladder)
    b.layer(.94, tables)
    b.layer(1., floor)
    b.layer(.95, tu_sang(alive), live=True)
    if den == 'het':
        b.light(420, 720, 620, '#c9f4f4', .42, depth=.94)
        b.light(1500, 720, 620, '#c9f4f4', .42, depth=.94)
    b.light(960, 340, 720, '#d9f8f4' if den != 'tat' else '#ff7a5a', .34, depth=.82)


# ================================================================ HC-BG-112
@asset('HC-BG-112', 'Làng trong thung lũng sương, mái phủ lá ngụy trang', era='WW3', basis='làng miền núi của một nước hư cấu, tương lai gần: nhà sàn gỗ mái dốc phủ lưới và cành lá, sân phơi dưới tán, bồn nước, vài tấm pin mặt trời trùm vải; địa hình bịa, không chỉ nơi có thật', look='trung_tinh')
def lang_suong(b, gio='sang', den='tat', suong=True, phoi=True):
    """Đứng trên bờ sân cao nhìn xuống: các mái phủ lá trôi như đảo trong biển sương, hai triền núi khép chữ V, cây mít sai quả đóng khung bên phải. Mark: 'bo_san' mép sân nhìn xuống, 'giua', 'goc_mit' dưới cây mít.
    gio: 'sang' | 'dem' | 'chieu'; den: 'tat' | 'mot' một nhà sáng | 'het' cả làng thắp đèn; suong: biển sương; phoi: dây phơi dưới tán cây."""
    b.floor = 896
    for k, x in dict(bo_san=600, giua=940, goc_mit=1390).items():
        b.mark(k, x)
    dem = gio == 'dem'
    F = {'sang': ['#8fb4c4', '#d3e2dc', '#fbf0d4'], 'dem': ['#0f1a44', '#243a74', '#5674ac'], 'chieu': ['#8a7a9c', '#e8a986', '#ffdca0']}[gio]
    K = {'sang': '#dfe8e0', 'dem': '#3f5a94', 'chieu': '#f0c4a0'}[gio]
    N = [(560, 560, .34), (800, 540, .30), (1010, 566, .36), (380, 610, .46), (680, 624, .50), (930, 640, .52), (1190, 612, .46), (180, 676, .62), (500, 704, .68), (1080, 716, .70), (1330, 690, .60), (800, 726, .74), (-60, 742, .80), (270, 786, .86)]

    def sky(g):
        nen_troi(g, F, [0, .55, 1], -300, 560)
        if dem:
            stars(g, -500, 2420, -290, 300, 150)
            trang(g, 1180, 40, 40)
        nui(g, 420, 210, mix('#4f7a78', K, .72), 'dãy xa', .0045, y1=1190, gai=.35)
        nui(g, 480, 170, mix('#4a7468', K, .52), 'dãy giữa', .006, y1=1190, gai=.2)
        for i in range(3):
            may_mem(g, 500 + i * 460, 470, 1300, 80, F[2], .8, 1.2, 5., (i * 80, i * 60))

    def valley(g):
        """Hai triền khép chữ V, ruộng bậc thang nhỏ."""
        c = '#5a8260'
        for sg, k in ((-1, .34), (1, .26)):
            X = (lambda v: 850 + sg * v)
            p = [(X(0), 620), (X(180), 560), (X(420), 470), (X(700), 350), (X(1000), 200), (X(1400), 60), (X(1700), 40), (X(1700), 1190), (X(0), 1190)]
            fill(g, S(p), [shade(mix(c, K, k), .10), shade(mix(c, K, k * .3), -.20)], (0, 200), (0, 900))
            r = g.rng(f'triền{sg}')
            for _ in range(260):                                                 # rừng trên triền
                v = r.uniform(120, 1600)
                y0 = float(np.interp(v, [0, 180, 420, 700, 1000, 1400, 1700], [620, 560, 470, 350, 200, 60, 40]))
                y = y0 + r.random() ** 1.3 * (880 - y0)
                E(g, X(v), y, r.uniform(20, 46), r.uniform(14, 28), shade(mix('#4a7452', K, k * .8 * (1 - (y - 40) / 900)), r.uniform(-.18, .16)))
        for j in range(7):                                                       # bậc ruộng trong lòng thung
            y = 610 + j * 34
            g.curve([(520 - j * 60, y + 10), (760, y - 8 + j * 2), (960, y + 6), (1220 + j * 50, y - 6)], 12 + j * 2, mix('#a5b86a', K, .4 - j * .04), .8)
        if dem:
            nhuom(g, '#101c4a', .40)

    def roof(g, x, y, s, key, sang_):
        """Mái dốc nhìn từ trên chếch xuống, phủ lưới và cành lá."""
        r = g.rng(f'mái lá{key}')
        w, h = 260 * s, 104 * s
        c = '#7a6048'
        B(g, x - w * .42, y, w * .84, 78 * s, '#8a6a4c', k=.2)
        for k in range(4):
            B(g, x - w * .32 + k * w * .18, y + 20 * s, w * .10, 34 * s, '#ffd68a' if sang_ else '#2f2a2a', k=.1)
        p = L([(x - w * .58, y + 12 * s), (x - w * .40, y - h), (x + w * .40, y - h), (x + w * .58, y + 12 * s)])
        fill(g, p, [shade(c, .10), shade(c, -.20)])
        g.line([(x - w * .41, y - h), (x + w * .41, y - h)], 9 * s, shade(c, .24))
        for k in range(1, 6):
            g.line([(lerp(x - w * .40, x + w * .40, k / 6), y - h), (lerp(x - w * .58, x + w * .58, k / 6), y + 12 * s)], 2.4 * s, shade(c, -.3), .7)
        for _ in range(int(70 * min(1, s + .35))):                               # cành lá phủ mái
            u, v = r.uniform(-1, 1), r.random() ** .8
            xx, yy = x + u * w * lerp(.40, .57, v), y - h + (h + 14 * s) * v
            for q in range(3):
                E(g, xx + r.uniform(-14, 14) * s, yy + r.uniform(-9, 9) * s, 21 * s, 9 * s, shade(r.choice(('#5f8a4c', '#79a058', '#4a7444', '#93a85c')), r.uniform(-.14, .16)), rot=r.uniform(-60, 60))

    def houses(g):
        for i, (x, y, s) in enumerate(sorted(N, key=lambda q: q[1])):
            on = den == 'het' or (den == 'mot' and i == 7)
            roof(g, x, y, s, i, on)
        if dem:
            nhuom(g, '#101c4a', .44)
        for i, (x, y, s) in enumerate(sorted(N, key=lambda q: q[1])):
            if den == 'het' or (den == 'mot' and i == 7):
                for k in range(4):
                    B(g, x - 260 * s * .32 + k * 260 * s * .18, y + 20 * s, 26 * s, 34 * s, '#ffdc94', k=.05)

    def mist(g):
        if suong:
            for i in range(9):
                y = 590 + (i % 5) * 62
                x = (g.t * (6 + i % 4 * 3) + i * 390) % 3000 - 540
                g.glow(x, y, 330 + 40 * (i % 3), F[2] if not dem else '#a5bcec', .50 if not dem else .30, sy=.17)
        if den != 'tat':
            for i, (x, y, s) in enumerate(sorted(N, key=lambda q: q[1])):
                if den == 'het' or i == 7:
                    g.glow(x, y + 30 * s, 170 * s, '#ffc060', .5)
        for i in range(2):                                                       # khói bếp mảnh
            x, y = ((690, 600), (190, 650))[i]
            smoke(g, x, y, 130, 14, '#f4f4ee' if not dem else '#8fa5d6', .22, 5, wind=30, key=f'bếp{i}')

    def tree(g):
        """Cây mít bên phải: thân to, quả bám thân, tán lá dày; dây phơi dưới tán."""
        c = '#6d5a48'
        canh(g, [(1640, 910), (1626, 700), (1650, 480), (1610, 240), (1640, -40)], 118, 74, c)
        for q in (((1636, 430), (1760, 280), (1960, 180), (2240, 150)), ((1620, 300), (1480, 190), (1300, 130), (1130, 120)), ((1640, 160), (1740, 20), (1900, -80))):
            canh(g, q, 50, 16, c)
        for x, y, s in ((1590, 600, 1.), (1672, 690, 1.16), (1606, 772, .8), (1690, 520, .8), (1470, 236, .7), (1840, 300, .9)):    # quả mít
            g.line([(x, y - 74 * s), (x, y - 50 * s)], 9 * s, '#6d6a3c')
            fill(g, O(x, y, 40 * s, 58 * s), ['#c4bc58', '#8a963c', '#56682c'], (x - 26 * s, y - 40 * s), (x + 30 * s, y + 50 * s))
            for j in range(7):
                for i in range(5):
                    xx, yy = x + (i - 2 + .5 * (j % 2)) * 13 * s, y - 44 * s + j * 14.6 * s
                    if ((xx - x) / (36 * s)) ** 2 + ((yy - y) / (54 * s)) ** 2 < 1:
                        E(g, xx, yy, 3.6 * s, 3.6 * s, '#5f6d2c', .8)
        r = g.rng('lá mít')
        for cx, cy, rx, ry, n in ((1230, 60, 200, 100, 70), (1500, 20, 260, 130, 90), (1820, 20, 300, 170, 110), (2150, 110, 260, 150, 80), (1640, -120, 420, 120, 80)):
            for _ in range(n):
                a, q = r.uniform(0, 6.28), r.random() ** .5
                x, y = cx + rx * q * math.cos(a), cy + ry * q * math.sin(a)
                E(g, x, y, 34, 17, shade(r.choice(('#3f7a44', '#54904c', '#2f6440', '#6d9f50')), r.uniform(-.14, .14) - .1 * (y - cy) / ry), rot=r.uniform(-50, 50))
                g.line([(x - 20, y), (x + 20, y)], 1.6, '#a5c47c', .3)
        chum(g, 1840, 896, 120, '#8a5f44', trong='#9ac0c4')
        if dem:
            nhuom(g, '#101c4a', .46)

    def wash(g):
        if phoi:
            day_phoi(g, (1200, 132), (1606, 250), 34, 'phơi dưới tán', ('ao', 'khan', 'quan', 'ao'), ('#c97a5a', '#5f8a94', '#e6d8b4', '#8a7a9c') if not dem else ('#4a4a74', '#36507c', '#7a86ac', '#4a4a7c'), (88, 120), (56, 78), .95, 6)

    def ledge(g):
        """Bờ sân kè đá thấp, lan can tre mảnh ở mép trái."""
        rubble(g, -500, 1500, 846, 896, '#9a9484', 34, 'kè sân')
        for x in range(-460, 520, 150):
            g.line([(x, 858), (x, 752)], 12, '#a58f5c')
        for y in (768, 812):
            g.line([(-500, y), (470, y + 4)], 9, '#b89f68')
        if dem:
            nhuom(g, '#101c4a', .44)

    def floor(g):
        ground(g, 862, '#a58f6c' if not dem else '#4f5a7c', pebbles=120, a=.3)
        r = g.rng('lá sân')
        for _ in range(60):
            x, y = r.uniform(-400, 2380), r.uniform(880, 1180)
            E(g, x, y, 13, 6, r.choice(('#8a9a4c', '#c9a04c', '#6d7f44')) if not dem else '#4a628a', .85, rot=r.uniform(-40, 40))
        fade_top(g, 858, 872)

    b.layer(.04, dan_kho(sky, y1=1190), live=True)
    b.layer(.24, valley)
    b.layer(.40, houses)
    b.layer(.42, tu_sang(mist), live=True)
    b.layer(.90, ledge)
    b.layer(.93, tree)
    b.layer(.94, tu_sang(wash), live=True)
    b.layer(1., floor)
    b.light(700, 380, 1100, F[2], .26, depth=.04)
    if den == 'het':
        b.light(700, 680, 700, '#ffc060', .30, depth=.4)


# ================================================================ HC-BG-113
@asset('HC-BG-113', 'Đường núi mất biển chỉ dẫn, cột trơ', era='WW3', basis='đường đèo hẹp của một nước hư cấu, tương lai gần: vách taluy đá, cọc tiêu thấp quét vôi hai màu, cột biển báo đã tháo mặt biển còn lỗ bu lông; địa hình bịa', look='trung_tinh')
def duong_tru(b, gio='chieu', suong=True, bien=False, cot=6):
    """Vách đá dựng cao kịch khung bên trái, mặt đường ôm vách lượn khuất bên phải, hàng cột biển trơ nhỏ dần men mép vực, dưới là biển sương. Mark: 'vach' sát vách đá, 'giua', 'mep' mép vực cạnh cột gần.
    gio: 'chieu' | 'sang' | 'dem'; suong: sương thung lũng; bien=True: thời còn biển (mặt biển trơn, chỉ mũi tên vạch); cot: số cột."""
    b.floor = 896
    for k, x in dict(vach=560, giua=940, mep=1330).items():
        b.mark(k, x)
    dem = gio == 'dem'
    F = {'chieu': ['#6d7fa0', '#c99a94', '#f4c48c', '#ffe4b4'], 'sang': ['#7fb0cc', '#b9d8e0', '#e6efe6', '#fbf6e6'], 'dem': ['#0c1640', '#1c2f66', '#3a5490', '#7a94c8']}[gio]

    def sky(g):
        nen_troi(g, F, [0, .45, .82, 1], -300, 620)
        if dem:
            stars(g, -500, 2420, -290, 420, 200)
            trang(g, 1500, 120, 40)
        elif gio == 'chieu':
            mat_troi(g, 1590, 420, 46, '#fff6d8', '#ffc88a', .8)
        for i in range(3):
            may_mem(g, 900 + i * 440, 150 + (i % 2) * 140, 1300, 90, F[3], .5, 1.2, 5., (i * 80, i * 50))
        for y, h, k, f in ((560, 230, .70, .004), (610, 170, .52, .0055), (680, 130, .34, .007)):
            nui(g, y, h, mix('#4f6a86' if not dem else '#1c2f60', F[3], k), f'núi{y}', f, y1=1190, gai=.3)

    def fog(g):
        if suong:
            for i in range(7):
                x = (g.t * (8 + i % 3 * 3) + i * 380) % 2700 + -300
                g.glow(x, 760 + (i % 3) * 50, 420, F[3], .55 if not dem else .30, sy=.20)
        for i in range(2):                                                       # chim lượn rất xa
            a = g.t * .22 + i * 2.6
            x, y = 1350 + 170 * math.cos(a), 330 + 40 * math.sin(a)
            w = 8 + 3 * math.sin(g.t * 3 + i)
            g.curve([(x - 17, y - w * .5), (x - 6, y - w), (x, y), (x + 6, y - w), (x + 17, y - w * .5)], 3, '#3a3a48')

    # mép ngoài đường: từ gần phải lượn vào xa rồi khuất sau vách
    N = [(2200, 1130, 2.6), (1800, 960, 1.6), (1560, 884, 1.12), (1400, 826, .82), (1290, 780, .60), (1200, 746, .45), (1100, 722, .35), (990, 708, .28)]
    T = [(700, 1130), (740, 960), (770, 884), (790, 826), (806, 780), (822, 746), (842, 722), (880, 708)]

    def road(g):
        c = '#a59a94'
        q = S([(x, y) for x, y, _ in N] + T[::-1])
        fill(g, S([(x, y) for x, y, _ in N] + [(990, 716), (1010, 1190), (2420, 1190)]), ['#7a705c' if not dem else '#3a4468', '#5a5044'])      # taluy âm
        fill(g, q, [shade(c, .22), c, shade(c, -.10)], (0, 708), (0, 960))
        for k in (.5,):                                                          # vạch giữa đứt đoạn, phai
            for i in range(len(N) - 1):
                a = (lerp(T[i][0], N[i][0], k), N[i][1])
                d = (lerp(T[i + 1][0], N[i + 1][0], k), N[i + 1][1])
                g.line([(lerp(a[0], d[0], .2), lerp(a[1], d[1], .2)), (lerp(a[0], d[0], .65), lerp(a[1], d[1], .65))], 13 * N[i][2] * .7, '#e6dcc8', .55)
        g.curve([(x - 26 * s, y) for x, y, s in N], 5, '#e6dcc8', .7)
        for i in range(len(N) - 1):                                              # cọc tiêu
            for u in (.0, .5):
                x, y, s = (lerp(N[i][j], N[i + 1][j], u) for j in range(3))
                if s < 1.5:
                    B(g, x - 8 * s, y - 64 * s, 16 * s, 66 * s, '#f4eee0', k=.25)
                    B(g, x - 8 * s, y - 64 * s, 16 * s, 20 * s, '#c9503c', k=.25)
        if dem:
            nhuom(g, '#101c4a', .40)

    def cliff(g):
        """Vách đá thớ chéo choán mép trái, rễ cây và cỏ bám."""
        p = [(-520, -320), (640, -320), (600, -120), (660, 60), (610, 240), (680, 400), (720, 560), (800, 640), (880, 712), (800, 800), (770, 880), (770, 920), (-520, 920)]
        q = L(p)
        c = '#8a7668'
        fill(g, q, [shade(c, -.26), shade(c, .04), shade(c, .20)], (-300, 0), (760, 0))
        r = g.rng('thớ đá')
        with g.clip(q):
            for i in range(17):                                                  # phiến đá lớn, mặt sáng về phía mặt trời
                x, y = r.uniform(-480, 720), r.uniform(-300, 860)
                w, h = r.uniform(90, 240), r.uniform(80, 190)
                m = L([(x, y), (x + w * .7, y - h * .35), (x + w, y + h * .2), (x + w * .8, y + h), (x + w * .1, y + h * .8)])
                fill(g, m, [shade(c, r.uniform(.02, .30)), shade(c, r.uniform(-.26, .02))], (x + w, y), (x, y + h))
            for i in range(26):
                x, y = r.uniform(-500, 700), r.uniform(-300, 880)
                g.line([(x, y), (x + 60, y + 34), (x + 90, y + 100)], r.uniform(3, 7), shade(c, -.42), .55)
            tex(g, q, 'min', 1.6, .3)
        for x, y, h in ((640, 90, 60), (690, 420, 54), (610, -60, 70), (806, 640, 40), (420, 300, 46)):    # bụi cỏ bám
            for k in range(-4, 5):
                g.curve([(x, y), (x + k * 9, y - h * .7), (x + k * 17 + 10, y - h * .5 + abs(k) * 5)], 5, '#8a9a54' if k % 2 else '#6d7f48')
        g.curve([(520, 60), (590, 150), (560, 260), (630, 340)], 12, '#5a4434')
        for x, y, s in ((640, 880, 1.), (560, 892, 1.3), (430, 890, .9), (728, 868, .6)):                # đá rơi chân vách
            fill(g, L([(x - 44 * s, y), (x - 34 * s, y - 34 * s), (x + 4 * s, y - 48 * s), (x + 40 * s, y - 20 * s), (x + 46 * s, y)]), [shade(c, .24), shade(c, -.28)])
        if dem:
            nhuom(g, '#101c4a', .46)

    def poles(g):
        """Cột biển đã tháo: ống thép xám, hai lỗ bu lông, vệt rỉ; một cột gần đứng riêng."""
        qs = [(1546, 884, 1.12), (1392, 826, .82), (1286, 780, .60), (1198, 746, .45), (1098, 722, .35), (1000, 709, .28)][:cot]
        for i, (x, y, s) in enumerate(qs[::-1]):
            h = 430 * s
            c = '#b5babc'
            rot = (-3, 2, -2, 4, -1, 3)[i]
            with g.at(x, y, rot=rot):
                fill(g, R(-9 * s, -h, 18 * s, h), [shade(c, .30), c, shade(c, -.40)], (-9 * s, 0), (9 * s, 0))
                fill(g, O(0, -h, 9 * s, 4 * s), '#5f686c')
                for u in (.93, .74):                                             # đai kẹp còn lại
                    B(g, -15 * s, -h * u, 30 * s, 11 * s, '#7a8286', k=.3)
                    for k in (-1, 1):
                        E(g, k * 11 * s, -h * u + 5 * s, 2.6 * s, 2.6 * s, '#22262a')
                if bien:
                    B(g, -92 * s, -h * .98, 184 * s, 104 * s, '#3f7a9a', r=6 * s, k=.12)
                    g.line([(-60 * s, -h * .86), (44 * s, -h * .86)], 9 * s, '#f4f4ee')
                    g.line([(20 * s, -h * .86 - 18 * s), (46 * s, -h * .86), (20 * s, -h * .86 + 18 * s)], 9 * s, '#f4f4ee')
                    g.line([(-60 * s, -h * .80), (0, -h * .80)], 6 * s, '#f4f4ee', .8)
                else:                                                            # khung thép rỗng, mặt biển đã tháo
                    if i % 2 or len(qs) - 1 == i:
                        g.c.drawPath(R(-96 * s, -h * .985, 192 * s, 112 * s, 5 * s), g.stroke_paint('#8a9296', 8 * s))
                        g.line([(-96 * s, -h * .985 + 3 * s), (96 * s, -h * .985 + 3 * s)], 3 * s, '#dfe3e2', .8)
                        for q in ((-84, 12), (84, 12), (-84, 100), (84, 100)):
                            E(g, q[0] * s, -h * .985 + q[1] * s, 5 * s, 5 * s, '#2c3236')
                    g.line([(2 * s, -h * .70), (3 * s, -h * .46)], 3 * s, '#a5603a', .7)
                E(g, 0, 2, 22 * s, 6 * s, '#8a8478')
        if dem:
            nhuom(g, '#101c4a', .40)

    def floor(g):
        fill(g, R(-500, 868, 2920, 540), ['#b0a59e', '#8f857f'])
        tex(g, R(-500, 868, 2920, 540), 'min', 1.6, .35)
        r = g.rng('nhựa đường')
        for _ in range(14):                                                      # vết vá, nứt
            x, y = r.uniform(-300, 2000), r.uniform(900, 1200)
            g.curve([(x, y), (x + 70, y + r.uniform(-14, 14)), (x + 160, y + r.uniform(-20, 20)), (x + 230, y + r.uniform(-10, 24))], 4, '#6d6460', .7)
        for _ in range(120):
            E(g, r.uniform(-480, 2400), r.uniform(880, 1250), r.uniform(3, 8), r.uniform(2, 4), shade('#8f857c', r.uniform(-.2, .3)))
        if gio == 'chieu':                                                       # bóng cột dài đổ ngang mặt đường
            for x, w in ((1480, 16), (1130, 11)):
                soft(g, L([(x, 872), (x + w * 2, 872), (x - 900, 1040), (x - 960, 1040)]), '#4a3a4a', .30, 5)
        if dem:
            nhuom(g, '#101c4a', .42)
        fade_top(g, 866, 884)

    b.layer(.05, dan_kho(sky, y1=1190), live=True)
    b.layer(.20, tu_sang(fog), live=True)
    b.layer(.90, road)
    b.layer(.91, cliff)
    b.layer(.92, poles)
    b.layer(1., floor)
    b.light(1590, 400, 1200, F[3], .32, depth=.05)


# ================================================================ HC-BG-114
@asset('HC-BG-114', 'Phòng trực đêm một cái bàn, một cái đèn, một đồng hồ lớn', era='WW3', basis='phòng trực của một trạm hư cấu, tương lai gần: tường sơn hai màu, đồng hồ kim to không chữ số, bàn sắt, điện thoại bàn, sổ trực giấy, ổ cắm chân tường, sàn xi măng lau ướt; không phù hiệu', look='trung_tinh')
def phong_truc(b, kim=(2, 14), den=True, mua=True, nuoc=True, gio='dem'):
    """Bức tường trống gần như trơn, một đồng hồ rất to ở giữa cao, một bàn một đèn dồn hết về trái, cửa sổ tối bên phải nhìn ra đồi có một đốm sáng. Mark: 'ban' cạnh bàn, 'giua' dưới đồng hồ, 'cua_so'.
    kim: (giờ, phút) trên đồng hồ; den: đèn bàn bật; mua: mưa trên kính; nuoc: vũng nước sàn; gio: 'dem' | 'rang' trời hửng."""
    b.floor = 896
    for k, x in dict(ban=570, giua=960, cua_so=1390).items():
        b.mark(k, x)
    rang = gio == 'rang'
    W = (1500, 250, 330, 380)

    def sky(g):
        nen_troi(g, ['#0f1a40', '#21356c', '#3f5a94'] if not rang else ['#5a6a9c', '#e0a594', '#ffdca4'], [0, .6, 1], 100, 620)
        fill(g, S([(1300, 560), (1480, 500), (1640, 430), (1780, 470), (1960, 540), (1960, 700), (1300, 700)]), '#0c1634' if not rang else '#3f4664')
        fill(g, S([(1300, 610), (1500, 570), (1700, 590), (1960, 560), (1960, 700), (1300, 700)]), '#081028' if not rang else '#2f3654')

    def room(g):
        wn = R(*W)
        w = cut(R(-500, -300, 2920, 1190), wn)
        t, d = '#9fb0a4', '#5f7d78'
        fill(g, w, [shade(t, -.06), shade(t, .04)], (0, -100), (0, 560))
        lo = cut(R(-500, 560, 2920, 330), wn)
        fill(g, lo, [shade(d, .04), shade(d, -.16)], (0, 560), (0, 890))
        g.line([(-500, 560), (1500, 560)], 9, '#d9d6c0')
        g.line([(1830, 560), (2420, 560)], 9, '#d9d6c0')
        tex(g, w, 'xuoc', 1.6, .20)
        B(g, -500, 858, 2920, 32, '#3f524f', k=.2)
        x, y, ww, hh = W
        for q in (R(x - 22, y - 22, ww + 44, 22), R(x - 22, y, 22, hh), R(x + ww, y, 22, hh), R(x - 40, y + hh, ww + 80, 26)):
            fill(g, q, ['#dcdccc', '#a5aa9c'])
        B(g, x + ww / 2 - 7, y, 14, hh, '#cfd2c4', k=.2)
        B(g, x, y + hh * .36, ww, 12, '#cfd2c4', k=.2)
        for i in range(9):                                                       # lò sưởi dưới cửa sổ
            B(g, x + 24 + i * 32, 700, 24, 150, '#b5bdb0', r=9, k=.35)
        g.line([(x + 20, 838), (x - 90, 838), (x - 90, -300)], 11, '#8a968c')    # ống nước chạy dọc
        B(g, 470, 806, 40, 34, '#e6e6da', r=5, k=.2)                             # ổ cắm chân tường
        for k in (-8, 8):
            E(g, 490 + k, 823, 3.4, 3.4, '#2a3030')
        for i, (xx, c) in enumerate(((1120, '#8a7a5c'), (1184, '#4f6474'))):      # hai áo mưa trên móc
            g.line([(xx, 372), (xx, 396)], 8, '#3a4444')
            for sg in (-1, 1):
                fill(g, L([(xx + sg * 20, 430), (xx + sg * 38, 446), (xx + sg * 46, 566), (xx + sg * 26, 568)]), [shade(c, .04), shade(c, -.32)])
            fill(g, L([(xx - 16, 422), (xx + 16, 422), (xx + 34, 440), (xx + 42, 640), (xx + 14, 634), (xx - 12, 642), (xx - 42, 636), (xx - 34, 440)]), [shade(c, .18), shade(c, -.24)])
            fill(g, S([(xx - 18, 432), (xx - 15, 400), (xx, 390), (xx + 15, 400), (xx + 18, 432), (xx, 444)]), [shade(c, .24), shade(c, -.1)])
            E(g, xx, 420, 10, 14, shade(c, -.45))
            g.line([(xx, 444), (xx + 2, 634)], 3, shade(c, -.4))
            for yy in (480, 530, 580):
                E(g, xx + 7, yy, 3, 3, '#d9d6c0')
        if not rang:
            falloff(g, 520, 560, 1500, '#0a1424', .74 if den else .84, .10 if den else .0)

    def clock(g):
        x, y, R_ = 860, 200, 158
        soft(g, O(x + 16, y + 26, R_ + 8, R_ + 8), '#10201f', .5, 14)
        fill(g, O(x, y, R_ + 14, R_ + 14), ['#4a5656', '#1f2828'], (x - R_, y - R_), (x + R_, y + R_))
        fill(g, O(x, y, R_, R_), ['#fbf8ea', '#dcd9c4'], (x - R_ * .5, y - R_), (x + R_ * .5, y + R_))
        for i in range(60):
            a = i * math.pi / 30
            L0 = .80 if i % 5 == 0 else .91
            g.line([(x + R_ * L0 * math.sin(a), y - R_ * L0 * math.cos(a)), (x + R_ * .96 * math.sin(a), y - R_ * .96 * math.cos(a))], 11 if i % 5 == 0 else 3.4, '#22302f')
        if not rang:
            nhuom(g, '#0f1c34', .22)

    def hands(g):
        x, y, R_ = 860, 200, 158
        h, m = kim
        a, d = (h % 12 + m / 60) * math.pi / 6, m * math.pi / 30
        for q, l, w in ((a, .50, 17), (d, .80, 11)):
            g.line([(x - R_ * .14 * math.sin(q), y + R_ * .14 * math.cos(q)), (x + R_ * l * math.sin(q), y - R_ * l * math.cos(q))], w, '#1c2828', cap='butt')
        s = math.floor(g.t * 1.) + min(1, (g.t % 1) * 9)                         # kim giây nhảy từng nấc
        q = s * math.pi / 30
        g.line([(x - R_ * .2 * math.sin(q), y + R_ * .2 * math.cos(q)), (x + R_ * .86 * math.sin(q), y - R_ * .86 * math.cos(q))], 4, '#c9402f')
        E(g, x, y, 13, 13, '#c9402f')

    def desk(g):
        x, y = -40, 890
        c = '#6d7a78'
        contact(g, x + 230, y, 260, 12)
        B(g, x, y - 178, 170, 178, c, k=.2)
        for i in range(3):
            B(g, x + 12, y - 168 + i * 56, 146, 48, shade(c, .08), k=.2)
            B(g, x + 62, y - 148 + i * 56, 46, 9, '#cfd4cc', k=.2)
        B(g, x + 440, y - 178, 18, 178, shade(c, -.1), k=.2)
        B(g, x - 14, y - 200, 490, 24, '#a58a62', k=.35)
        t = y - 200
        with g.at(x + 250, t - 2, rot=-2):                                       # sổ trực mở
            fill(g, L([(-86, 0), (0, -5), (86, 0), (86, -11), (0, -17), (-86, -11)]), ['#fbf6e4', '#d3cbb0'])
            g.line([(-70, -10), (-14, -14)], 2, '#5a6470', .7)
            g.line([(14, -14), (70, -10)], 2, '#5a6470', .7)
        fill(g, S([(x + 30, t), (x + 36, t - 34), (x + 62, t - 48), (x + 102, t - 48), (x + 128, t - 34), (x + 134, t)]), ['#3f4a4c', '#1c2426'])     # điện thoại bàn
        g.curve([(x + 34, t - 50), (x + 48, t - 66), (x + 116, t - 66), (x + 130, t - 50)], 17, '#2a3436')
        E(g, x + 82, t - 24, 15, 13, '#8a9694')
        B(g, x + 372, t - 40, 34, 40, '#e6e0d0', r=4, k=.3)                      # cốc
        g.c.drawPath(O(x + 410, t - 20, 10, 11), g.stroke_paint('#d3ccba', 6))
        g.curve([(x + 440, y - 170), (x + 480, y - 110), (x + 520, y - 80)], 4, '#22282a')
        # đèn bàn cổ cong
        X = x + 340
        fill(g, O(X, t - 4, 36, 10), '#2c4a44')
        g.curve([(X, t - 6), (X - 14, t - 90), (X + 10, t - 156), (X + 44, t - 170)], 9, '#2c4a44')
        with g.at(X + 40, t - 172, rot=24):
            fill(g, S([(-20, -22), (20, -22), (52, 34), (-52, 34)]), ['#4f8a78', '#24453e'])
            fill(g, O(0, 34, 50, 9), '#fff2c4' if den else '#5a6a64')
        ghe(g, 520, 892, 236, '#5a4a3c', -1)
        if not rang:
            falloff(g, 330, 640, 700, '#0a1424', .5, .3)

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#7d8c8a', '#5a6866'])
        tex(g, R(-500, 850, 2920, 560), 'min', 1.5, .3)
        for y in (884, 960, 1080):
            g.line([(-500, y), (2420, y)], 3, '#4a5856', .5)
        for x in (-200, 420, 960, 1500, 2120):
            g.line([(960 + (x - 960) * .92, 852), (960 + (x - 960) * 1.9, 1390)], 3, '#4a5856', .5)
        if nuoc:
            for x, y, w in ((700, 936, 230), (1240, 970, 260), (1010, 896, 120)):
                fill(g, S([(x - w, y), (x - w * .6, y - 17), (x + w * .1, y - 13), (x + w * .7, y - 20), (x + w, y + 2), (x + w * .5, y + 20), (x - w * .3, y + 15)]), [('#cfe0dc', .55), ('#a5bcc0', .25)])
        if not rang:
            falloff(g, 640, 900, 1200, '#0a1424', .62 if den else .7, .16, .5)
        fade_top(g, 850, 862)

    def alive(g):
        if den:
            X, y = 344, 700
            g.glow(X, 530, 60, '#fff4cc', .9)
            shaft(g, [(300, 540), (392, 512), (720, 700), (120, 700)], '#ffe2a0', .36, 16)
            g.glow(400, 640, 460, '#ffcf80', .30)
        E(g, 1700, 520, 4, 4, '#ffe0a0')
        g.glow(1700, 520, 34, '#ffd080', .7 + .1 * math.sin(g.t * 2))
        if mua:
            with g.clip(R(*W)):
                hat_mua(g, 26, x0=1500, x1=1830, a=.3)
            kinh_mua(g, *W, 26, '#cfe0f4', .55)
        shaft(g, [(1520, 270), (1810, 270), (1500, 890), (1100, 890)], '#8fb0ec' if not rang else '#ffd0a0', .15, 26)
        if nuoc:
            u = (g.t * .6) % 1.
            if u < .4:
                E(g, 1410, 838 + 60 * (u / .4) ** 2, 3, 6, '#dff0f4', .9)

    b.layer(.12, sky)
    b.layer(.86, room)
    b.layer(.87, clock)
    b.layer(.875, hands, live=True)
    b.layer(.93, desk)
    b.layer(1., floor)
    b.layer(.94, tu_sang(alive), live=True)
    if not rang:
        b.light(400, 620, 900, '#ffcf80', .30, depth=.93)
    b.light(1660, 420, 700, '#8fb0ec' if not rang else '#ffd0a0', .24, depth=.12)


# ================================================================ HC-BG-115
@asset('HC-BG-115', 'Hành lang ghế dài trước phòng điều trần', era='WW3', basis='hành lang công sở cũ của một nước hư cấu, tương lai gần: lambri gỗ, ghế dài gỗ uốn, bảng tên trống, cửa đôi cao ở cuối; không quốc huy, không chữ', look='trung_tinh')
def hanh_lang(b, mua=True, cua='he', gio='sang', o_=True):
    """Điểm tụ lệch hẳn sang phải: hàng ghế dài và lambri chạy chéo từ mép trái vào cửa đôi cao cuối hành lang, ô sáng cửa sổ mưa in lên tường và sàn bóng. Mark: 'ghe' trước ghế gần, 'giua', 'cua' phía cửa phòng.
    mua: mưa và bóng giọt trôi trên tường; cua: 'dong' | 'he' | 'mo'; gio: 'sang' | 'chieu'; o_: hai chiếc ô dựng ướt sàn."""
    b.floor = 896
    for k, x in dict(ghe=580, giua=960, cua=1380).items():
        b.mark(k, x)
    P = Persp(1500, 560, 896)
    XL, XR, S0, H = -1500, 560, .30, 980
    chieu = gio == 'chieu'
    A = '#dfeaf0' if not chieu else '#ffe2b4'

    def tuong(s0, s1, Y0, Y1, dx=0):
        return L(o_vach(P, XL + dx, s0, s1, Y0, Y1))

    def room(g):
        c = '#d3d6c8'
        fill(g, R(-500, -300, 2920, 1190), shade(c, -.3))
        fill(g, L([P(XL, H, S0), P(XR, H, S0), P(XR, H, 3.4), P(XL, H, 3.4)]), [shade(c, .10), shade(c, -.12)])
        fill(g, L([P(XL, 0, S0), P(XR, 0, S0), P(XR, 0, 1.2), P(XL, 0, 1.2)]), ['#a5a08c', '#8f8b7a'], (0, P(0, 0, S0)[1]), (0, 896))
        for s in P.depth(S0, 1.1, 12):
            g.line([P(XL, 0, s), P(XR, 0, s)], 1.8 * s, '#6d6a5c', .5)
        for X in range(XL, XR, 206):
            g.line([P(X, 0, S0), P(X, 0, 1.2)], 1.6, '#6d6a5c', .5)
        a, d = P(XL, 0, S0), P(XR, H, S0)
        fill(g, R(a[0], d[1], d[0] - a[0], a[1] - d[1]), [shade(c, .04), shade(c, -.10)])
        # vách trái: trên sơn, dưới lambri
        fill(g, tuong(S0, 3.4, 0, H), [shade(c, -.12), shade(c, .08), shade(c, -.06)], P(XL, 0, S0), P(XL, 0, 1.3))
        w = '#7a543a'
        fill(g, tuong(S0, 3.4, 0, 330), [shade(w, -.14), shade(w, .10)], P(XL, 0, S0), P(XL, 0, 1.2))
        ss = P.depth(S0, 2.6, 17)
        for i in range(17):
            m = lerp(ss[i], ss[i + 1], .5)
            fill(g, tuong(lerp(ss[i], ss[i + 1], .14), lerp(ss[i], ss[i + 1], .86), 70, 290), shade(w, .18))
            fill(g, tuong(lerp(ss[i], ss[i + 1], .20), lerp(ss[i], ss[i + 1], .80), 86, 274), [shade(w, .02), shade(w, -.12)])
        for Y, t, k in ((0, 44, -.2), (326, 24, .22), (H - 40, 40, .3)):
            fill(g, tuong(S0, 3.4, Y, Y + t, 4), shade(w if Y < 400 else c, k))
        for s0, s1 in ((.40, .47), (.60, .72), (.94, 1.14)):                     # bảng thông báo trống viền gỗ
            fill(g, tuong(s0, s1, 480, 760, 6), shade(w, .10))
            fill(g, tuong(lerp(s0, s1, .07), lerp(s0, s1, .93), 502, 738, 8), ['#e6ddc4', '#cfc4a6'])
        # vách phải: dãy cửa sổ cao
        fill(g, L(o_vach(P, XR, S0, 3.4, 0, H)), [shade(c, -.20), shade(c, -.30)], P(XR, 0, S0), P(XR, 0, 1.2))
        fill(g, L(o_vach(P, XR, S0, 3.4, 0, 300)), shade(w, -.16))
        for s0, s1 in ((.34, .42), (.48, .60), (.70, .92)):
            cua_vach(g, P, XR - 4, s0, s1, 330, 860, '#e6e2d3', [A, '#a9c0ce' if not chieu else '#f0b880'], (2, 4), 9)
        # cửa đôi cao cuối hành lang
        x0, x1 = P(-430, 0, S0)[0], P(250, 0, S0)[0]
        y0, y1 = P(0, 800, S0)[1], P(0, 0, S0)[1]
        B(g, x0 - 16, y0 - 26, x1 - x0 + 32, y1 - y0 + 26, '#5f3f2b', k=.2)
        B(g, x0 - 24, y0 - 38, x1 - x0 + 48, 16, '#8a6244', k=.3)
        fill(g, R(x0, y0, x1 - x0, y1 - y0), ['#fff2cc', '#ffdf9c'])
        mm = (x0 + x1) / 2
        hg = {'dong': 0, 'he': 9, 'mo': (x1 - x0) * .32}[cua]
        for k, (a, d) in enumerate(((x0, mm - hg), (mm + hg, x1))):
            fill(g, R(a, y0, d - a, y1 - y0), [shade('#8a5c3e', .06), shade('#8a5c3e', -.18)])
            for u, v in ((.06, .40), (.50, .42)):
                B(g, a + (d - a) * .16, y0 + (y1 - y0) * u, (d - a) * .68, (y1 - y0) * v, '#7a4f35', k=.22)
            E(g, (d - 9) if k == 0 else (a + 9), y0 + (y1 - y0) * .52, 4.5, 6, '#e0bc62')
        for i in range(4):                                                       # đèn cầu trần
            p = P(-470, H, (.34, .48, .72, 1.12)[i])
            s = (.34, .48, .72, 1.12)[i]
            g.line([p, (p[0], p[1] + 90 * s)], 5 * s, '#6d6454')
            fill(g, O(p[0], p[1] + 126 * s, 44 * s, 42 * s), ['#ffffff', '#e0dcc8'])

    def benches(g):
        """Ghế dài gỗ uốn sát vách trái, nối nhau theo phối cảnh."""
        c = '#a5703f'
        for s0, s1 in ((.36, .46), (.50, .66), (.72, 1.0), (1.10, 1.70)):
            X0, X1 = XL + 26, XL + 190
            for s in (lerp(s0, s1, .06), lerp(s0, s1, .94)):                     # chân gang
                for X in (X0 + 10, X1 - 8):
                    g.line([P(X, 130, s), P(X, 0, s)], 14 * s, '#3a3230')
            fill(g, L([P(X0, 300, s0), P(X0, 300, s1), P(X0 + 14, 170, s1), P(X0 + 14, 170, s0)]), [shade(c, .10), shade(c, -.12)])
            for Y in (210, 250):
                g.line([P(X0 + 10, Y, s0), P(X0 + 10, Y, s1)], 4 * s1, shade(c, -.36), .7)
            g.line([P(X0, 302, s0), P(X0, 302, s1)], 13 * s1, shade(c, .28))
            fill(g, L([P(X0, 146, s0), P(X1, 146, s0), P(X1, 146, s1), P(X0, 146, s1)]), [shade(c, .26), shade(c, .04)])
            for k in (.33, .66):
                g.line([P(lerp(X0, X1, k), 147, s0), P(lerp(X0, X1, k), 147, s1)], 3 * s1, shade(c, -.36), .6)
            fill(g, L([P(X1, 146, s0), P(X1, 146, s1), P(X1, 124, s1), P(X1, 124, s0)]), shade(c, -.16))
            fill(g, L([P(X0, 146, s1), P(X1, 146, s1), P(X1, 124, s1), P(X0, 124, s1)]), shade(c, -.06))
        p = P(XL + 110, 148, .80)                                                # mũ và tập giấy để quên
        fill(g, L([(p[0] - 40, p[1]), (p[0] + 44, p[1]), (p[0] + 38, p[1] - 9), (p[0] - 34, p[1] - 9)]), '#f4efdc')
        fill(g, L([(p[0] - 34, p[1] - 9), (p[0] + 34, p[1] - 9), (p[0] + 28, p[1] - 17), (p[0] - 28, p[1] - 17)]), '#c9b58a')
        if o_:
            for s, q in ((.66, '#3f5a78'), (.90, '#8a3f3a')):
                a, d = P(XL + 210, 0, s), P(XL + 60, 300, s)
                g.line([a, d], 7 * s, '#2a2626')
                g.line([(lerp(a[0], d[0], .10), lerp(a[1], d[1], .10)), (lerp(a[0], d[0], .78), lerp(a[1], d[1], .78))], 32 * s, q)
                g.line([(lerp(a[0], d[0], .10) - 6 * s, lerp(a[1], d[1], .10)), (lerp(a[0], d[0], .74) - 6 * s, lerp(a[1], d[1], .74))], 6 * s, shade(q, .3), .7)
                g.curve([d, (d[0] - 6 * s, d[1] - 26 * s), (d[0] + 18 * s, d[1] - 32 * s), (d[0] + 22 * s, d[1] - 14 * s)], 9 * s, '#6d4a2c')

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#a5a08c', '#7d796a'])
        for j in range(7):                                                       # gạch bàn cờ dịu
            s0, s1 = P.depth(.86, 2.6, 7)[j], P.depth(.86, 2.6, 7)[j + 1]
            for i, X in enumerate(range(-2300, 1700, 206)):
                if (i + j) % 2:
                    fill(g, L([P(X, 0, s0), P(X + 206, 0, s0), P(X + 206, 0, s1), P(X, 0, s1)]), '#b9b4a0' if not chieu else '#c9b594')
        for x, w in ((560, 190), (1010, 170), (1420, 150)):                      # ô sáng cửa sổ in trên sàn
            fill(g, L([(x, 852), (x + w, 852), (x + w - 210, 1060), (x - 290, 1060)]), [(A, .50), (A, .06)])
        if o_:
            for x, y, w in ((590, 925, 90), (330, 975, 130)):
                fill(g, O(x, y, w, 11), [('#eef6f8', .7), ('#cfe0e6', .2)])
        fade_top(g, 850, 862)

    def alive(g):
        """Ô sáng trên tường có bóng giọt mưa trượt."""
        for s0, s1 in ((.44, .56), (.66, .88), (1.06, 1.42)):
            q = [P(XL + 10, 350, s0), P(XL + 10, 760, s0 * 1.02), P(XL + 10, 800, s1), P(XL + 10, 330, s1)]
            fill(g, L(q), A, a=.30)
            g.line([((q[0][0] + q[3][0]) / 2, (q[0][1] + q[3][1]) / 2), ((q[1][0] + q[2][0]) / 2, (q[1][1] + q[2][1]) / 2)], 9 * s1, '#8a8c80', .35)
            for v in (.33, .66):
                g.line([(lerp(q[0][0], q[1][0], v), lerp(q[0][1], q[1][1], v)), (lerp(q[3][0], q[2][0], v), lerp(q[3][1], q[2][1], v))], 6 * s1, '#8a8c80', .35)
            if mua:
                with g.clip(L(q)):
                    r = g.rng(f'bóng mưa{s0}')
                    for i in range(12):
                        u, v0, sp = r.random(), r.random(), r.uniform(.05, .13)
                        x = lerp(q[0][0], q[3][0], u)
                        yt, yb = lerp(q[1][1], q[2][1], u), lerp(q[0][1], q[3][1], u)
                        y = lerp(yt, yb, (v0 + g.t * sp) % 1.)
                        g.line([(x, y - 60 * s1), (x + 3, y)], 3. * s1, '#6d7c84', .26)
                        E(g, x + 3, y, 3.2 * s1, 5 * s1, '#5f7078', .34)
        for x0 in (1230, 1520):
            shaft(g, [(1690, 330), (1720, 640), (x0 - 330, 900), (x0 - 620, 900)], A, .12, 26)
        if cua != 'dong':
            x = P(-90, 0, S0)[0]
            g.glow(x, 580, 190, '#ffe2a0', .5)

    b.layer(.84, room)
    b.layer(.90, benches)
    b.layer(1., floor)
    b.layer(.86, tu_sang(alive), live=True)
    b.light(1700, 420, 1100, A, .32, depth=.84)


# ================================================================ HC-BG-116
@asset('HC-BG-116', 'Phòng điều trần cao trần, một cửa sổ mưa', era='WW3', basis='phòng điều trần của một nước hư cấu, tương lai gần: trần rất cao, một ô cửa sổ kính dọc, vách gỗ nẹp đứng, bàn ủy ban trên bục thấp, năm ghế kê vòng cung; không quốc huy, không cờ', look='trung_tinh')
def phong_dieu_tran(b, mua=True, gio='sang', ghe_ngoi=None, nuoc=True):
    """Người nhỏ dưới một bức tường gỗ sẫm rất cao; đúng một ô cửa sổ dọc bên trái đổ vệt sáng lạnh chéo xuống sàn trống, bục ủy ban lùi về phải. Mark: 'cua_so' trong vệt sáng, 'nhan_chung' giữa sàn, 'ban' trước bục.
    mua; gio: 'sang' | 'toi' đèn bục; ghe_ngoi: số ghế có bóng người (0 tới 5); nuoc: cốc nước và bình trên bàn."""
    b.floor = 896
    for k, x in dict(cua_so=560, nhan_chung=900, ban=1360).items():
        b.mark(k, x)
    toi = gio == 'toi'
    W = (150, -230, 270, 830)

    def sky(g):
        g.vgrad(-500, -300, 2920, 1100, ['#8fa9ba', '#c9d8dc', '#e6ebe4'] if not toi else ['#16244e', '#2f4880', '#4f6ca4'])
        c = '#8a9ca4' if not toi else '#1c2c58'
        for x, h in ((100, 260), (190, 330), (300, 210), (390, 290)):            # mái nhà ướt xa
            fill(g, L([(x - 60, 700), (x - 60, 700 - h * .8), (x, 700 - h), (x + 60, 700 - h * .8), (x + 60, 700)]), shade(c, (x % 3) * .06))

    def wall(g):
        wn = R(*W)
        w = cut(R(-500, -300, 2920, 1190), wn)
        c = '#6d4c38'
        fill(g, w, [shade(c, -.10), shade(c, .06), shade(c, -.26)], (-100, 0), (2200, 0))
        r = g.rng('nẹp gỗ')
        with g.clip(w):
            x = -500
            while x < 2420:                                                      # nẹp đứng cao suốt
                ww = 58
                fill(g, R(x, -300, ww - 6, 1190), [(shade(c, r.uniform(-.06, .14)), .8), (shade(c, r.uniform(-.24, -.08)), .8)], (x, 0), (x + ww, 0))
                g.line([(x + ww - 3, -300), (x + ww - 3, 890)], 6, shade(c, -.5))
                x += ww
        for y, t in ((640, 20), (846, 44)):
            fill(g, cut(R(-500, y, 2920, t), wn), [shade(c, .22), shade(c, -.2)])
        x, y, ww, hh = W
        for q in (R(x - 28, y, 28, hh + 28), R(x + ww, y, 28, hh + 28), R(x - 46, y + hh, ww + 92, 30)):
            fill(g, q, ['#cfc4ac', '#8f8570'])
        for k in (1, 2):
            B(g, x + ww * k / 3 - 5, y, 10, hh, '#b5ab94', k=.2)
        for k in range(1, 7):
            B(g, x, y + hh * k / 7 - 4, ww, 8, '#b5ab94', k=.2)
        fill(g, L([(x + ww + 28, y), (x + ww + 28, y + hh), (x + ww + 130, y + hh + 90), (x + ww + 330, y + hh), (x + ww + 240, y)]), [('#dfeaf0' if not toi else '#5f7cb4', .16), ('#dfeaf0', .0)], (x + ww, 0), (x + ww + 300, 0))
        # đèn chùm giản dị treo rất sâu từ trên
        for xx in (960, 1560):
            g.line([(xx, -300), (xx, 40)], 5, '#2a201c')
            fill(g, O(xx, 74, 58, 38), ['#fff8e0', '#d9cdaa'] if toi else ['#dcd8c8', '#9a9484'])
            B(g, xx - 20, 32, 40, 12, '#3a2c24', k=.3)
        falloff(g, 380, 420, 1900, '#120f18', .60, .20)

    def dais(g):
        """Bục thấp, bàn dài cong nhẹ, năm lưng ghế cao thành vòng cung phía sau."""
        c = '#8a5c3e'
        xs = (1010, 1190, 1390, 1590, 1770)
        ys = (648, 622, 612, 622, 648)
        for i, (x, y) in enumerate(zip(xs, ys)):
            fill(g, S([(x - 50, y + 150), (x - 54, y + 20), (x - 40, y - 14), (x, y - 26), (x + 40, y - 14), (x + 54, y + 20), (x + 50, y + 150)]), ['#7a4038', '#4a2424'])
            g.c.drawPath(S([(x - 50, y + 150), (x - 54, y + 20), (x - 40, y - 14), (x, y - 26), (x + 40, y - 14), (x + 54, y + 20), (x + 50, y + 150)]), g.stroke_paint('#a5794e', 8))
            if ghe_ngoi and i in (2, 1, 3, 0, 4)[:ghe_ngoi]:
                q = ('#3f4a5c', '#5a4a44', '#3a4a48', '#4f4454', '#4a4a4a')[i]
                fill(g, S([(x - 58, y + 150), (x - 52, y + 66), (x - 20, y + 40), (x + 20, y + 40), (x + 52, y + 66), (x + 58, y + 150)]), [shade(q, .14), shade(q, -.2)])
                E(g, x, y + 4, 31, 35, '#b58f70')
                fill(g, S([(x - 32, y), (x - 28, y - 30), (x, y - 40), (x + 28, y - 30), (x + 32, y), (x, y - 16)]), ('#8a8a8a', '#3a2c26', '#c9c4bc', '#4a3a30', '#6d6d70')[i])
        cong = lambda x: 748 - 34 * (1 - ((x - 1390) / 490) ** 2)
        top = [(x, cong(x)) for x in range(900, 1881, 49)]
        fr = L(top + [(x, y + 102) for x, y in top[::-1]])
        fill(g, L([(890, 846), (1890, 846), (1950, 890), (830, 890)]), ['#5a3c2a', '#3f2a1e'])
        fill(g, L([(870, 836), (1910, 836), (1910, 856), (870, 856)]), shade(c, -.2))
        fill(g, fr, [shade(c, .04), shade(c, -.30)], (0, 720), (0, 846))
        with g.clip(fr):
            for k in range(1, 12):
                x = 900 + k * 82
                g.line([(x, 700), (x, 860)], 4, shade(c, -.42), .7)
        g.curve(top, 24, shade(c, .30))
        g.curve([(x, y - 9) for x, y in top], 5, shade(c, .55), .7)
        if nuoc:
            for x, y in ((1090, 710), (1300, 700), (1500, 700), (1710, 712)):
                fill(g, L([(x - 9, y), (x - 12, y - 32), (x + 12, y - 32), (x + 9, y)]), [('#eaf6f8', .8), ('#a5c4cc', .7)])
                fill(g, L([(x + 24, y + 2), (x + 90, y - 1), (x + 84, y - 9), (x + 28, y - 7)]), '#f4efdc')
        falloff(g, 900, 640, 1500, '#120f18', .30, .3)

    def seat(g):
        """Bàn nhân chứng nhỏ lệch trái và ghế trống, đứng ngoài vệt sáng."""
        ban(g, 40, 892, 250, 150, '#7a5238', 14, 14, 0, 14)
        ghe(g, 380, 892, 250, '#6d4a34', -1)
        fill(g, L([(110, 728), (190, 726), (184, 716), (116, 718)]), '#f4efdc')

    def floor(g):
        c = '#7a5a44'
        fill(g, R(-500, 850, 2920, 560), [shade(c, .06), shade(c, -.3)])
        r = g.rng('sàn xương cá')
        P = Persp(960, 560, 896)
        Z = P.depth(.86, 2.7, 9)
        for j in range(9):
            for i, X in enumerate(range(-2200, 2300, 88)):
                sg = 1 if (i % 2) else -1
                q = shade(c, r.uniform(-.12, .14))
                fill(g, L([P(X, 0, Z[j]), P(X + 88, 0, Z[j]), P(X + 88 + sg * 44, 0, Z[j + 1]), P(X + sg * 44, 0, Z[j + 1])]), q)
                g.line([P(X, 0, Z[j]), P(X + sg * 44, 0, Z[j + 1])], 2, shade(c, -.4), .6)
        A = '#e6f0f2' if not toi else '#7a98d8'
        fill(g, L([(430, 850), (740, 850), (1090, 1130), (560, 1130)]), [(A, .60), (A, .10)], (0, 850), (0, 1130))
        for k in (1, 2):
            g.line([(430 + 310 * k / 3, 850), (560 + 530 * k / 3, 1130)], 11, '#5a4032', .35)
        for v in (.2, .5):
            g.line([(lerp(430, 560, v), 850 + 280 * v), (lerp(740, 1090, v), 850 + 280 * v)], 9, '#5a4032', .35)
        falloff(g, 760, 920, 1300, '#120f18', .52, .25, .5)
        fade_top(g, 850, 862)

    def alive(g):
        A = '#dfeaf0' if not toi else '#6d8ccc'
        x, y, ww, hh = W
        shaft(g, [(x, y), (x + ww, y), (1000, 900), (430, 900)], A, .24, 24)
        bui(g, 300, 940, 100, 860, 34, '#f4fafa', .7)
        if mua:
            with g.clip(R(*W)):
                hat_mua(g, 26, x0=x, x1=x + ww, a=.35)
            kinh_mua(g, x, 0, ww, y + hh, 26, '#f4fafc', .6)
        if toi:
            for xx in (960, 1560):
                g.glow(xx, 76, 90, '#fff0c4', .8)
                g.glow(xx, 160, 620, '#ffcf8a', .26)

    b.layer(.08, sky)
    b.layer(.84, wall)
    b.layer(.88, dais)
    b.layer(.95, seat)
    b.layer(1., floor)
    b.layer(.90, tu_sang(alive), live=True)
    b.light(300, 200, 1200, '#dfeaf0' if not toi else '#6d8ccc', .34, depth=.84)
    if toi:
        b.light(1300, 300, 900, '#ffcf8a', .4, depth=.88)


# ================================================================ HC-BG-117
@asset('HC-BG-117', 'Cầu sắt ba nhịp qua sông, bốn mùa', era='WW3', basis='cầu đường sắt giàn thép ba nhịp dạng vòm kiểu Parker trên trụ đá, sông đồng bằng của một nước hư cấu, tương lai gần; bản mã đinh tán, thanh chéo, đường ray đơn', look='trung_tinh')
def cau_sat(b, mua='xuan', gio='sang', tau_=False, thieu_thanh=False, vai_do=False):
    """Nhìn ngang tuyệt đối: ba cung giàn thép nối nhau suốt bề rộng khung, in bóng xuống sông phẳng, bờ cỏ ở trước. Mark: 'bo' sát mép nước, 'giua', 'mo_cau' phía mố phải.
    mua: 'xuan' | 'ha' | 'thu' | 'dong'; gio: 'sang' | 'chieu' | 'dem'; tau_: đoàn tàu trắng chạy qua (vòng lặp); thieu_thanh: nhịp giữa mất một thanh chéo; vai_do: dải vải đỏ buộc vào chỗ thiếu."""
    b.floor = 896
    for k, x in dict(bo=560, giua=940, mo_cau=1400).items():
        b.mark(k, x)
    dem = gio == 'dem'
    C = {'xuan': dict(t=['#8fc0dc', '#cfe4e6', '#f6eee0'], c='#8fb56a', x='#a5c47c', n=['#cfe0dc', '#7faab0', '#4f8494']),
         'ha': dict(t=['#4f9ad0', '#a5d3ea', '#eef4e6'], c='#5f9a4c', x='#4f8a48', n=['#cfe6ea', '#5fa0b8', '#35789a']),
         'thu': dict(t=['#8a9ab4', '#dcc4a8', '#fbdca4'], c='#c99a44', x='#d08a3c', n=['#f0d4a8', '#a58f84', '#6d7480']),
         'dong': dict(t=['#8a9cb0', '#bccad4', '#e6eaea'], c='#e6ecf0', x='#c9d3da', n=['#d9e2e6', '#9ab0bc', '#6d8898'])}[mua]
    T = {'chieu': ['#7a7aa5', '#e8a084', '#ffdc9c'], 'dem': ['#0e1a44', '#22397a', '#6482b8']}.get(gio, C['t'])
    X, Yr = (-560, 280, 1120, 1960, 2800), 560                                   # trụ và cao độ ray

    def sky(g):
        nen_troi(g, T, [0, .6, 1], -300, 640)
        if dem:
            stars(g, -500, 2420, -290, 420, 170)
            trang(g, 700, 60, 42)
        elif gio == 'chieu':
            mat_troi(g, 700, 440, 48, '#fff4cc', '#ffbe78', .8)
        for i in range(4):
            may_dun(g, 80 + i * 560 + 90 * (i % 2), 150 + (i % 3) * 70, 420, 110, mix('#ffffff', T[2], .3), mix(T[1], T[0], .3), f'mây cầu{i}', .85 if not dem else .22)
        K = T[2]
        nui(g, 640, 90, mix(C['x'], K, .72 if not dem else .4), 'đồi sông', .003, y1=700)
        r = g.rng('bờ kia')
        for i in range(54):                                                      # rặng cây bờ kia
            x = -490 + i * 56 + r.uniform(-20, 20)
            h = r.uniform(30, 74)
            c = mix(C['x'], K, .36)
            if dem:
                c = mix('#16244e', C['x'], .12)
            if mua == 'dong':
                g.line([(x, 652), (x, 652 - h * 1.1)], 4, mix('#6d6a70', K, .3))
                for q in (-1, 1):
                    g.line([(x, 652 - h * .5), (x + q * h * .3, 652 - h)], 2.6, mix('#6d6a70', K, .3))
            else:
                E(g, x, 652 - h * .5, h * .62, h * .56, shade(c, r.uniform(-.1, .12)))
        mat_nuoc(g, 650, 1190, C['n'] if gio == 'sang' else [T[2], T[1], T[0]] if not dem else ['#3f5c98', '#22397a', '#14265a'], 'sông cầu', n=80, a=.35)

    def truss(g, bong=False):
        """Ba nhịp giàn vòm kiểu Parker trên trụ đá."""
        c = '#8f4a3c' if not dem else '#3f3a5c'
        n = 8
        for k in range(4):
            x0, x1 = X[k], X[k + 1]
            w = (x1 - x0) / n
            top = [(x0 + w * i, Yr - (0 if i in (0, n) else 210 + 70 * math.sin(math.pi * i / n))) for i in range(n + 1)]
            for i in range(1, n):
                g.line([(x0 + w * i, Yr), top[i]], 12, shade(c, -.06), cap='butt')
            for i in range(1, n - 1):                                            # thanh chéo chữ X ở giữa, chéo đơn ở biên
                a, d = ((x0 + w * i, Yr), top[i + 1]) if i < n / 2 else (top[i], (x0 + w * (i + 1), Yr))
                if not (thieu_thanh and k == 1 and i == 3):
                    g.line([a, d], 9, shade(c, -.14))
                if i in (3, 4):
                    a, d = (top[i], (x0 + w * (i + 1), Yr)) if i < n / 2 else ((x0 + w * i, Yr), top[i + 1])
                    g.line([a, d], 7, shade(c, -.20))
            g.line(top, 22, c)
            g.line([(x, y - 7) for x, y in top], 5, shade(c, .36), .8)
            for i in range(n + 1):                                               # bản mã
                if 0 < i < n:
                    B(g, top[i][0] - 17, top[i][1] - 13, 34, 28, shade(c, .10), k=.2)
                B(g, x0 + w * i - 15, Yr - 13, 30, 26, shade(c, .06), k=.2)
        B(g, -560, Yr - 4, 3400, 24, c, k=.3)
        for x in range(-560, 2840, 26):
            B(g, x, Yr - 12, 15, 9, '#4a3c38')
        g.line([(-560, Yr - 16), (2840, Yr - 16)], 5, '#cfd3d6')
        if not bong:
            for x in X[1:4]:                                                     # trụ đá mũi nhọn
                q = L([(x - 54, Yr + 20), (x + 54, Yr + 20), (x + 66, 742), (x - 66, 742)])
                fill(g, q, ['#d9d0bc', '#a59c88', '#7a7264'], (x - 60, 0), (x + 66, 0))
                da_tang(g, x - 66, x + 66, Yr + 40, 742, 34, '#b5ac98' if not dem else '#4a5478', f'trụ{x}', path=q)
                B(g, x - 66, Yr + 16, 132, 24, '#d9d0bc' if not dem else '#5f6a90', k=.3)
                if mua == 'dong':
                    g.line([(x - 60, Yr + 15), (x + 60, Yr + 15)], 9, '#f6fafc')
        if mua == 'dong' and not bong:
            for k in range(4):
                w = (X[k + 1] - X[k]) / n
                g.line([(X[k] + w * i, Yr - 12 - (0 if i in (0, n) else 210 + 70 * math.sin(math.pi * i / n))) for i in range(n + 1)], 9, '#f6fafc')

    def bridge(g):
        soi_bong(g, lambda q: truss(q, True), 700, .34, h=440, mo=3.2, sy=-.62)
        for x in X[1:4]:
            fill(g, L([(x - 70, 742), (x + 70, 742), (x + 50, 860), (x - 50, 860)]), [('#5a5a58', .45), ('#5a5a58', .05)])
        truss(g)

    def train(g):
        if tau_:
            x = 2500 - (g.t * 330) % 4300
            for i in range(5):
                xx = x + i * 330
                q = R(xx, Yr - 126, 318, 104, 12) if i else S([(xx + 6, Yr - 24), (xx + 10, Yr - 62), (xx + 86, Yr - 124), (xx + 318, Yr - 126), (xx + 318, Yr - 22)])
                fill(g, q, ['#ffffff', '#cfd9de'])
                B(g, xx + (0 if i else 60), Yr - 52, 318 - (0 if i else 60), 10, '#4f8aa5')
                for k in range(6 if i else 4):
                    B(g, xx + (22 if i else 106) + k * 49, Yr - 106, 34, 34, '#2f4654' if not dem else '#ffdc94', r=5, k=.2)
                for k in (50, 90, 230, 270):
                    E(g, xx + k, Yr - 18, 12, 12, '#3a4044')
        if vai_do:                                                               # dải vải đỏ buộc ở chỗ thiếu thanh
            w = (X[2] - X[1]) / 8
            x, y = X[1] + w * 3, Yr - 24
            p = [(x + i * 17, y + 9 * math.sin(g.t * 3.2 - i * .7) * i / 7 + i * 5) for i in range(9)]
            fill(g, S(p + [(a + 2, d + 26) for a, d in p[::-1]]), ['#f05a48', '#b52f34'])
            B(g, x - 12, y - 6, 22, 32, '#c9382f', r=6, k=.3)

    def bank(g):
        """Sậy và một cây khung bên phải theo mùa."""
        c = C['c'] if not dem else '#3a5478'
        r = g.rng('bờ gần')
        fill(g, S([(-520, 846), (-100, 822), (300, 846), (900, 862), (1500, 842), (2000, 812), (2440, 806), (2440, 920), (-520, 920)]), [shade(c, .08), shade(c, -.18)])
        x, y = 1810, 880
        than = '#6d5444' if not dem else '#2f3560'
        canh(g, [(x, y), (x - 16, 700), (x + 14, 520), (x - 20, 330), (x + 10, 160)], 56, 22, than)
        tips = []
        for q in (((x - 6, 560), (x - 150, 420), (x - 260, 360)), ((x + 4, 480), (x + 150, 330), (x + 290, 280)), ((x - 16, 360), (x - 130, 200), (x - 200, 90)), ((x, 280), (x + 120, 120), (x + 220, 40)), ((x + 6, 180), (x - 30, 40), (x - 10, -90))):
            canh(g, q, 20, 6, than, van=False)
            for u in np.linspace(.25, 1, 9):
                i = min(1, int(u * 2))
                tips.append((lerp(q[i][0], q[i + 1][0], u * 2 - i), lerp(q[i][1], q[i + 1][1], u * 2 - i)))
        la = {'xuan': ('#f4c4d0', '#fbdde2', '#eaa5b8', '#ffffff'), 'ha': ('#4f8f44', '#6daa50', '#3f7a3c', '#86bc5c'), 'thu': ('#e0803a', '#d9a03c', '#c4562e', '#f0bc54'), 'dong': ()}[mua]
        for tx, ty in tips:
            for _ in range(15 if la else 0):
                a, q = r.uniform(0, 6.28), 62 * r.random() ** .5
                E(g, tx + q * math.cos(a), ty + q * math.sin(a), r.uniform(12, 20), r.uniform(8, 13), shade(r.choice(la), r.uniform(-.12, .10)) if not dem else shade(mix(la[0], '#22397a', .65), r.uniform(-.1, .1)), rot=r.uniform(-60, 60))
            if mua == 'dong':
                for _ in range(3):
                    g.line([(tx, ty), (tx + r.uniform(-50, 50), ty - r.uniform(20, 60))], 3, than)
                E(g, tx, ty - 6, 15, 5, '#f6fafc')
        for i in range(60):                                                      # sậy bờ trái
            xx = -480 + i * 15 + r.uniform(-6, 6)
            h = r.uniform(70, 190) * (1 if xx < 260 else .55)
            q = r.uniform(-16, 26)
            cc = shade({'xuan': '#a5b56a', 'ha': '#6d9a4a', 'thu': '#c9a054', 'dong': '#b5a07a'}[mua] if not dem else '#4a628a', r.uniform(-.16, .16))
            g.curve([(xx, 886), (xx + q * .4, 886 - h * .6), (xx + q, 886 - h)], 5, cc)
            if i % 3 == 0:
                E(g, xx + q, 886 - h, 5, 20, shade(cc, .2), rot=q * .6)

    def floor(g):
        c = C['c'] if not dem else '#3f5a80'
        fill(g, R(-500, 856, 2920, 550), [shade(c, .06), shade(c, -.34)], (0, 856), (0, 1300))
        r = g.rng('cỏ bờ sông')
        if mua != 'dong':
            fill(g, S([(-520, 900), (300, 884), (960, 892), (1600, 880), (2440, 890), (2440, 950), (1500, 940), (800, 956), (-520, 960)]), ['#c9b088', '#a58c68'] if not dem else ['#5a6a90', '#46557c'])
        for _ in range(420):
            x, y = r.uniform(-490, 2410), 872 + 400 * r.random() ** 1.3
            if 884 < y < 956 and mua != 'dong':
                continue
            k = lerp(.6, 1.8, (y - 872) / 400)
            for z in (-1, 0, 1):
                g.line([(x, y), (x + z * 6 * k + 3, y - 20 * k)], 2.6 * k, shade(c if mua != 'dong' else '#b5a888', r.uniform(-.24, .24)), .9 if mua != 'dong' else .5)
        if mua in ('xuan', 'thu'):
            for _ in range(130):
                E(g, r.uniform(1100, 2400) if mua == 'xuan' else r.uniform(-400, 2400), r.uniform(870, 1160), 8, 4, r.choice(('#fbdde2', '#f4c4d0') if mua == 'xuan' else ('#e0803a', '#d9a03c', '#c4562e')), .9)
        if mua == 'dong':
            for x in (610, 700, 800, 905, 1010, 1120):                           # vết chân
                E(g, x, 930 + (x % 3) * 7, 13, 5, '#a5b8c8', .8)
        fade_top(g, 854, 872)

    def alive(g):
        lap_lanh(g, 0, 1900, 662, 850, '#ffffff' if gio == 'sang' else '#ffe6b0' if not dem else '#cfdcff', .6, 30)
        if mua in ('xuan', 'thu'):
            for i in range(11):
                r = g.rng(f'rơi{i}')
                u = (g.t * r.uniform(.07, .12) + r.random()) % 1.
                E(g, 1900 - 1100 * u * r.uniform(.4, 1) + 40 * math.sin(u * 10 + i), 200 + 690 * u, 9, 5, '#fbdde2' if mua == 'xuan' else '#e08a3c', math.sin(math.pi * u) ** .4, rot=u * 600)
        if mua == 'dong':
            tuyet_roi(g, 60)

    b.layer(.05, dan_kho(sky, y1=1190), live=True)
    b.layer(.50, bridge)
    if tau_ or vai_do:
        b.layer(.501, tu_sang(train), live=True)
    b.layer(.92, bank)
    b.layer(1., floor)
    b.layer(.60, tu_sang(alive), live=True)
    b.light(700, 300, 1300, T[2], .24, depth=.05)


# ================================================================ HC-BG-118
@asset('HC-BG-118', 'Cánh đồng, nhà ga trống, bốn đoạn đường vẫy tay', era='WW3', basis='tuyến đường sắt nhỏ qua đồng bằng của một nước hư cấu, tương lai gần: ga xép mái che cột gỗ, bờ ruộng có cây đứng một mình, chòi gác chắn, đống rơm và tháp nước cũ', look='trung_tinh')
def canh_dong(b, doan=1, gio='sang', tau_=False, mua='ha'):
    """Đường chân trời thật thấp, trời chiếm hai phần ba, đường ray chạy ngang sau lưng người; mỗi đoạn một vật mốc đứng lẻ giữa đồng. Mark: 'trai', 'giua', 'phai', 'moc' cạnh vật mốc.
    doan: 1 ga trống | 2 bờ ruộng cây lẻ | 3 chòi gác chắn | 4 đống rơm và tháp nước; gio: 'sang' | 'chieu'; tau_: tàu trắng chạy ngang; mua: 'ha' lúa xanh | 'thu' lúa vàng."""
    b.floor = 896
    for k, x in dict(trai=600, giua=940, phai=1260, moc=1420).items():
        b.mark(k, x)
    chieu = gio == 'chieu'
    T = ['#4f94c4', '#9ccbe0', '#f0f0dc'] if not chieu else ['#6a72a5', '#e09a86', '#ffd998']
    F = '#8fb554' if mua == 'ha' else '#dcb04c'

    def sky(g):
        nen_troi(g, T, [0, .6, 1], -300, 690)
        W_ = {1: ((250, 330, 620, 210), (1240, 210, 760, 250), (1950, 420, 520, 150)), 2: ((900, 260, 980, 290), (60, 430, 420, 110)), 3: ((420, 180, 560, 160), (900, 400, 640, 130), (1760, 200, 700, 260)), 4: ((1500, 330, 900, 270), (200, 200, 520, 140))}[doan]
        for i, (x, y, w, h) in enumerate(W_):
            may_dun(g, x, y, w, h, mix('#ffffff', T[2], .25), mix(T[1], T[0], .30), f'mây đồng{doan}{i}', .95)
        nui(g, 690, 60, mix('#6d8fa0', T[2], .5), f'chân trời{doan}', .003, y1=760)
        r = g.rng(f'lũy{doan}')
        for i in range(60):
            x = -490 + i * 50 + r.uniform(-20, 20)
            if r.random() < .7:
                E(g, x, 692, r.uniform(16, 40), r.uniform(8, 24), mix('#5f8a5c', T[2], .34))
        P = Persp(960, 690, 896)
        for i in range(-14, 15):                                                 # luống lúa tụ về chân trời
            q = L([P(i * 300, 0, .0), P(i * 300 + 300, 0, .0), P(i * 300 + 300, 0, 1.3), P(i * 300, 0, 1.3)])
            fill(g, q, [mix(shade(F, .10 * (i % 2)), T[2], .4), shade(F, -.06 + .10 * (i % 2))], (0, 690), (0, 900))
        for i in range(-28, 30):
            g.line([P(i * 150, 0, .02), P(i * 150, 0, 1.3)], 2.4, shade(F, -.24), .35)

    def rice(g):
        """Sóng gió chạy trên lúa: vệt sáng dài lướt ngang."""
        for i in range(6):
            x = (g.t * 90 + i * 540) % 3300 - 700
            y = 720 + (i % 3) * 34
            g.glow(x, y, 330, shade(F, .55), .46, sy=.07)

    def rail(g):
        fill(g, L([(-500, 792), (2420, 792), (2420, 856), (-500, 856)]), ['#b5a892', '#8f8370'])
        r = g.rng('đá ba lát')
        for _ in range(420):
            E(g, r.uniform(-500, 2420), r.uniform(808, 856), r.uniform(4, 9), r.uniform(3, 5), shade('#a59a86', r.uniform(-.26, .24)))
        for x in range(-490, 2430, 52):
            B(g, x, 794, 30, 13, '#6d5444', k=.3)
        for y in (790, 798):
            g.line([(-500, y), (2420, y)], 5, '#d3d8da' if y < 795 else '#7a6458')
        cot = [-860, -260, 340, 940, *([1540] if doan == 4 else []), 2140, 2740]
        for x, x2 in zip(cot, cot[1:]):                                          # cột dây thông tin, chừa chỗ vật mốc
            g.line([(x, 792), (x, 420)], 11, '#7a6450')
            for y in (440, 470):
                g.line([(x - 46, y), (x + 46, y)], 8, '#7a6450')
            for y in (434, 464):
                for k in (-40, 40):
                    g.curve([(x + k, y), ((x + x2) / 2 + k, y + (x2 - x) * .08), (x2 + k, y)], 1.8, '#4a4440', .7)

    def landmark(g):
        if doan == 1:                                                            # ga xép: sân ga, mái che, ghế trống, đồng hồ không số
            fill(g, R(1000, 742, 1100, 54), ['#dcd2bc', '#a59a84'])
            B(g, 990, 734, 1130, 14, '#efe6d0', k=.3)
            w, y = '#e6d3a4', 736
            B(g, 1500, y - 280, 420, 282, w, k=.12)
            for x in (1540, 1790):
                cua_so(g, x, y - 220, 80, 120, '#5f8a7a', ('#5a6f78', '#8aa0a5'), (2, 3), '#5f8a7a')
            cua_go(g, 1660, y - 200, 92, 200, '#5f8a7a', (2, 2), 1, '#f4ead0', 10)
            mai_nhin_ngang(g, 1470, 1950, y - 370, y - 270, 40, '#b5603f', 'mái ga', 5, 24)
            for x in (1080, 1240, 1400):                                         # mái che
                timber(g, [(x, y), (x, y - 220)], 15, 15, c='#6d8a7c')
                for k in (-1, 1):
                    g.line([(x, y - 160), (x + k * 48, y - 212)], 8, '#6d8a7c')
            fill(g, L([(1020, y - 214), (1520, y - 214), (1500, y - 254), (1040, y - 254)]), ['#c9704a', '#8f4a34'])
            B(g, 1016, y - 218, 508, 13, '#efe6d0', k=.2)
            for x in (1130, 1300):                                               # ghế trống
                B(g, x, y - 52, 110, 10, '#8a6444')
                B(g, x, y - 92, 110, 9, '#8a6444')
                for k in (8, 98):
                    g.line([(x + k, y), (x + k, y - 92)], 7, '#4a4644')
            g.line([(1455, y - 250), (1455, y - 196)], 5, '#3a3a3a')
            fill(g, O(1455, y - 172, 27, 27), '#fbf6e6')
            g.c.drawPath(O(1455, y - 172, 27, 27), g.stroke_paint('#3a4a48', 7))
            g.line([(1455, y - 172), (1455, y - 190)], 4, '#22302f')
            g.line([(1455, y - 172), (1468, y - 164)], 4, '#22302f')
            B(g, 1090, y - 206, 130, 40, '#4f7a8c', k=.15)                       # biển tên trống
        elif doan == 2:                                                          # cây lẻ trên bờ ruộng
            fill(g, S([(700, 796), (1100, 772), (1500, 742), (1900, 762), (2420, 790), (2420, 800), (700, 800)]), [shade(F, -.1), shade(F, -.34)])
            canh(g, [(1510, 760), (1496, 640), (1530, 520), (1500, 400)], 60, 28, '#6d5644')
            for q in (((1510, 600), (1400, 500), (1290, 460)), ((1520, 540), (1640, 440), (1760, 420)), ((1510, 450), (1440, 340), (1400, 260)), ((1506, 430), (1590, 300), (1640, 220))):
                canh(g, q, 24, 8, '#6d5644', van=False)
            r = g.rng('tán cây lẻ')
            for cx, cy, rr in ((1300, 440, 120), (1420, 300, 140), (1560, 230, 150), (1700, 360, 150), (1500, 380, 150), (1620, 330, 120)):
                for _ in range(70):
                    a, q = r.uniform(0, 6.28), rr * r.random() ** .5
                    E(g, cx + q * math.cos(a), cy + .74 * q * math.sin(a), 22, 13, shade('#5f8f44', .26 * (-.74 * q * math.sin(a) / rr) + r.uniform(-.14, .12)), rot=r.uniform(-50, 50))
        elif doan == 3:                                                          # chòi gác chắn, thanh chắn nhấc
            x, y = 1500, 794
            fill(g, L([(1180, 794), (1400, 794), (1660, 900), (900, 900)]), ['#cbb490', '#b59c78'])
            B(g, x, y - 230, 190, 232, '#dfe6d3', k=.12)
            planks_v(g, x, x + 190, y - 230, y, 24, '#cfd9c0', key='ván chòi')
            fill(g, L([(x - 26, y - 228), (x + 216, y - 228), (x + 170, y - 296), (x + 20, y - 296)]), ['#5f8a7a', '#3f6358'])
            cua_so(g, x + 24, y - 190, 80, 90, '#fbf6e6', ('#5a6f78', '#8aa0a5'), (2, 2))
            cua_go(g, x + 122, y - 170, 56, 170, '#5f8a7a', (1, 2), 1, '#fbf6e6', 6)
            chum(g, x + 60, y, 40, '#b5644a')
            foliage(g, x + 60, y - 50, 32, 26, '#6d9a4c', 'chậu chòi', 40, 9)
            B(g, 1430, y - 112, 32, 114, '#e6e6dc', k=.25)
            g.line([(1446, y - 96), (1130, y - 470)], 15, '#fbf6ec')
            for u in (.08, .28, .48, .68, .88):
                a = (lerp(1446, 1130, u), lerp(y - 96, y - 470, u))
                g.line([a, (a[0] - 32, a[1] - 38)], 15, '#d3483a', cap='butt')
            E(g, 1446, y - 96, 16, 16, '#4a5054')
        else:                                                                    # đống rơm và tháp nước
            for x, y, s in ((1180, 790, .74), (1380, 794, 1.), (1010, 776, .5)):
                contact(g, x, y, 100 * s, 9)
                q = S([(x - 100 * s, y), (x - 106 * s, y - 70 * s), (x - 60 * s, y - 160 * s), (x, y - 220 * s), (x + 60 * s, y - 160 * s), (x + 106 * s, y - 70 * s), (x + 100 * s, y)])
                fill(g, q, ['#f0cc74', '#cf9f48', '#94692e'], (x - 90 * s, 0), (x + 100 * s, 0))
                r = g.rng(f'rơm{x}')
                with g.clip(q):
                    for _ in range(130):
                        xx, yy = x + r.uniform(-100, 100) * s, y - r.uniform(0, 210) * s
                        g.line([(xx, yy), (xx + (xx - x) * .18, yy + 30 * s)], 2.4, shade('#d9ac54', r.uniform(-.3, .3)), .8)
                timber(g, [(x, y - 210 * s), (x + 3, y - 262 * s)], 8 * s, 6 * s, c='#7a5a3c')
            x, y = 1720, 794                                                     # tháp nước
            for k in (-1, -.34, .34, 1):
                g.line([(x + k * 92, y), (x + k * 66, y - 330)], 13, '#6d5a50')
            for v in (.3, .64):
                g.line([(x - 84 + 22 * v, y - 330 * v), (x + 84 - 22 * v, y - 330 * v)], 9, '#6d5a50')
            for v in (0, .34):
                g.line([(x - 88 + 16 * v, y - 330 * v), (x + 74, y - 330 * (v + .32))], 6, '#6d5a50')
            fill(g, R(x - 104, y - 520, 208, 194, 6), ['#a5725a', '#c99070', '#7a4c3c'], (x - 104, 0), (x + 104, 0))
            for k in range(1, 9):
                g.line([(x - 104 + k * 23, y - 520), (x - 104 + k * 23, y - 328)], 2.6, '#5f3a2e', .7)
            for v in (y - 498, y - 424, y - 350):
                g.line([(x - 106, v), (x + 106, v)], 8, '#4a4a4c')
            fill(g, L([(x - 122, y - 516), (x, y - 598), (x + 122, y - 516)]), ['#7a8a8c', '#4f5c60'])
            g.line([(x - 106, y - 350), (x - 190, y - 330), (x - 190, y - 250)], 13, '#5f686c')

    def train(g):
        if tau_:
            x = 2700 - (g.t * 520) % 5200
            for i in range(6):
                xx = x + i * 372
                q = R(xx, 612, 360, 166, 16) if i else S([(xx + 6, 776), (xx + 10, 716), (xx + 104, 616), (xx + 360, 612), (xx + 360, 778)])
                fill(g, q, ['#ffffff', '#c9d6dc'])
                B(g, xx + (0 if i else 66), 730, 360 - (0 if i else 66), 14, '#4f8aa5')
                for k in range(6 if i else 4):
                    B(g, xx + (26 if i else 130) + k * 55, 642, 40, 52, '#2f4654', r=7, k=.2)
                for k in (60, 106, 260, 306):
                    E(g, xx + k, 780, 15, 15, '#3a4044')

    def floor(g):
        fill(g, R(-500, 850, 2920, 560), ['#c4b07f', '#9a8658'])
        tex(g, R(-500, 850, 2920, 560), 'dat', 1.5, .3)
        for y, w in ((905, 34), (985, 60)):                                      # vệt bánh xe
            g.curve([(-500, y + 8), (400, y - 4), (1200, y + 6), (2420, y - 6)], w, '#b09a6c', .55)
        r = g.rng(f'cỏ đường{doan}')
        for _ in range(560):
            x = r.uniform(-490, 2410)
            y = r.choice((r.uniform(862, 884), r.uniform(1010, 1200), r.uniform(1010, 1200)))
            k = lerp(.7, 2.2, max(0, (y - 862) / 340))
            for z in (-1, 0, 1):
                g.curve([(x, y), (x + z * 5 * k, y - 15 * k), (x + z * 12 * k + 5, y - 29 * k)], 3 * k, shade(F if mua == 'ha' else '#b5a04c', r.uniform(-.34, .12)), .95)
            if r.random() < .10:
                E(g, x + 5, y - 32 * k, 5 * k, 5 * k, r.choice(('#fbf6e6', '#e8604c', '#f4cc4c')))
        fade_top(g, 848, 866)

    def birds(g):
        for i in range(4):
            a = g.t * .5 + i * .8
            x, y = 520 + 60 * i + 60 * math.sin(a * .4), 300 + 26 * i + 16 * math.cos(a * .6)
            w = 9 * math.sin(g.t * 7 + i * 1.7)
            g.curve([(x - 20, y - w), (x - 8, y - abs(w) * .4 - 3), (x, y), (x + 8, y - abs(w) * .4 - 3), (x + 20, y - w)], 3.4, '#3a4450')

    b.layer(.06, dan_kho(sky, y1=1190), live=True)
    b.layer(.20, tu_sang(rice), live=True)
    b.layer(.22, tu_sang(birds), live=True)
    b.layer(.72, landmark)
    b.layer(.76, rail)
    if tau_:
        b.layer(.75, tu_sang(train), live=True)
    b.layer(1., floor)
    b.light(300, 60, 1500, '#fff4d4' if not chieu else '#ffcf90', .22, depth=.06)


# ================================================================ HC-BG-119
@asset('HC-BG-119', 'Bến cảng Sậy có dốc, nhà xếp tầng, biển trống tàu', era='WW3', basis='bến cảng trên một hòn đảo hư cấu, tương lai gần: nhà trát vôi xếp bậc trên dốc, bậc thang đá, cầu tàu, bảng tàu cập bến để trống, sậy mọc sát nước; không chỉ nơi có thật', look='trung_tinh')
def cang_say(b, mo='khe', tau_=False, gio='xam', nguoi=False):
    """Nhìn từ mép nước ngược lên: nhà xếp tầng như khán đài lấp hai phần ba khung bên phải, bậc thang đá xẻ dốc, bên trái là biển xám không một con tàu và cầu tàu trơ. Mark: 'bien' đầu cầu tàu, 'bang' cạnh bảng tàu, 'giua', 'bac' chân bậc thang.
    mo: cửa chớp 'khe' hé một vạch | 'dong' | 'mo' mở toang; tau_: tàu hàng vào cảng; gio: 'xam' | 'nang' | 'dem'; nguoi: bóng người trên bậc và ban công."""
    b.floor = 896
    for k, x in dict(bien=520, bang=800, giua=1000, bac=1330).items():
        b.mark(k, x)
    dem, nang = gio == 'dem', gio == 'nang'
    T = {'xam': ['#8b98a0', '#b9c2c2', '#dadbd1'], 'nang': ['#5aa5d0', '#aad8e6', '#f8f2d8'], 'dem': ['#0e1a42', '#22397a', '#5674ac']}[gio]

    def sky(g):
        nen_troi(g, T, [0, .6, 1], -300, 560)
        if dem:
            stars(g, -500, 1200, -290, 420, 120)
        for i in range(5):
            may_mem(g, 60 + i * 300, 40 + (i % 3) * 150, 1300, 150, mix('#ffffff', T[2], .4) if i % 2 else shade(T[0], -.05), .6, 1.2, 4., (i * 90, i * 60))
        mat_nuoc(g, 560, 1190, {'xam': ['#c9cfca', '#8fa0a4', '#647a82'], 'nang': ['#cfeef0', '#4fa5c0', '#2f7fa0'], 'dem': ['#4a66a4', '#22397a', '#14265a']}[gio], 'biển Sậy', n=90, a=.35)
        g.line([(-500, 560), (2420, 560)], 2.5, shade(T[2], .2), .6)

    def ship(g):
        if tau_:
            x = 150 + 60 * math.sin(g.t * .05)
            tau(g, x, 596, 330, 46, '#3f5a70', 1, '#b5503f', '#f4efe0', 1, '#ffdc94' if dem else None)
            smoke(g, x - 40, 470, 150, 20, '#8f9498', .3, 6, wind=-90)

    def town(g):
        """Nhà xếp tầng trên dốc, từ xa tới gần, cửa chớp hé."""
        r = g.rng('nhà Sậy')
        slope = lambda x: float(np.interp(x, [560, 760, 1000, 1300, 1700, 2420], [640, 560, 420, 250, 90, -40]))
        fill(g, S([(560, 900), (600, 640), (760, 560), (1000, 420), (1300, 250), (1700, 90), (2440, -40), (2440, 900)]), ['#8a8f78' if not dem else '#33456e', '#6d7360' if not dem else '#26375f'])
        VOI = ('#eee6d3', '#e6d0ac', '#d3dcd6', '#e8c4b0', '#f0e2bc', '#c9d4da', '#dcb8a5')
        CHOP = ('#5f8a8c', '#7a9a6c', '#a5604c', '#5a7294', '#8a7a5a')
        rows = []
        for j in range(6):
            v = j / 5
            base = lerp(330, 868, v)
            x = 0.
            while x < 2500:
                w = r.uniform(120, 176) * lerp(.72, 1.12, v)
                h = r.uniform(120, 170) * lerp(.72, 1.18, v)
                xx = 540 + x + (j % 2) * 50
                if slope(xx + w * .5) + 30 < base - h * .5 and not (abs((xx + w / 2) - (1390 + (868 - base) * .34)) < w * .5 + 34) and xx + w * .5 > 690 + (868 - base) * .55:
                    rows.append((base, xx, w, h, r.choice(VOI), r.choice(CHOP), r.random()))
                x += w * r.uniform(1.0, 1.10)
        khe = []
        for n, (y, x, w, h, c, cc, q) in enumerate(rows):
            K = lerp(.34, .0, (y - 330) / 540)
            c = mix(c, T[2], K)
            B(g, x, y - h, w, h + 70, c, k=.12)
            tex(g, R(x, y - h, w, h), 'dat', 1.2, .16)
            if q < .5:
                fill(g, L([(x - 7, y - h + 2), (x + w + 7, y - h + 2), (x + w - 14, y - h - 34), (x + 14, y - h - 34)]), [mix('#b5674a', T[2], K), mix('#8a4a38', T[2], K)])
            else:
                B(g, x - 5, y - h - 9, w + 10, 13, mix('#cfc4ae', T[2], K), k=.3)
                if q > .8:
                    B(g, x + w * .6, y - h - 40, 34, 32, mix('#8a9a9c', T[2], K), r=4, k=.3)
            nn = 2 if w < 150 else 3
            e = {'khe': .42, 'dong': .5, 'mo': 0.}[mo]
            for i in range(nn):
                ww, hh = w * .15, h * .40
                xx, yy = x + w * (i + .5) / nn - ww / 2, y - h * .80
                B(g, xx - 4, yy - 4, ww + 8, hh + 8, mix('#f6f0e0', T[2], K), k=.1)
                fill(g, R(xx, yy, ww, hh), '#22282c')
                khe.append((xx + ww * e, yy, ww * (.5 - e) if mo != 'mo' else ww, hh, x))
                s = mix(cc, T[2], K)
                if mo == 'mo':
                    for sg in (-1, 1):
                        B(g, xx + (ww + 4 if sg > 0 else -ww * .62 - 4), yy, ww * .62, hh, s, k=.15)
                else:
                    B(g, xx, yy, ww * e, hh, s, k=.15)
                    B(g, xx + ww * (1 - .5), yy, ww * .5, hh, s, k=.15)
                    for z in range(1, 6):
                        g.line([(xx + 2, yy + hh * z / 6), (xx + ww * e - 1, yy + hh * z / 6)], 1.6, shade(s, -.3), .7)
                        g.line([(xx + ww * .52, yy + hh * z / 6), (xx + ww - 2, yy + hh * z / 6)], 1.6, shade(s, -.3), .7)
        # bậc thang đá xẻ dốc
        for i in range(32):
            v = i / 31
            y = 884 - 560 * v ** .92
            w = lerp(150, 50, v)
            x = 1390 + (884 - y) * .34
            B(g, x - w / 2, y - 14, w, 19, mix('#d3cab4', T[2], v * .34), k=.32)
        for sg in (-1, 1):
            g.line([(1390 + sg * 82, 880), (1390 + 560 * .34 + sg * 28, 326)], 10, mix('#a59c86', T[2], .1))
        if nguoi:
            for v, f in ((.12, 1), (.34, -1), (.58, 1)):
                y = 884 - 560 * v ** .92
                bong_nguoi(g, 1390 + (884 - y) * .34, y, lerp(170, 70, v), ('#8a5a4a', '#4f6a80', '#6d7a4f')[int(v * 5) % 3], f'bậc{v}', f=f)
        if dem:
            nhuom(g, '#101c4a', .42)
            for i, (x, y, w, h, nha) in enumerate(khe):                          # sau khe cửa chớp có đèn
                if w > .5 and int(nha) % 5 != 0:
                    fill(g, R(x, y, w + 1.5, h), '#ffdc94')
                    g.glow(x + w / 2, y + h / 2, 34, '#ffbe66', .42)

    def pier(g):
        """Cầu tàu gỗ chạy ra biển trống, bảng tàu để trống, cọc buộc thuyền."""
        q = Persp(-300, 560, 896)
        c = '#94806a'
        X0, X1, Y0, s0, s1 = 560, 830, 46, .36, 1.03
        N = {'xam': '#4f656e', 'nang': '#2f7f98', 'dem': '#13224e'}[gio]
        soft(g, L([q(X0 - 30, -96, s0), q(X1, -96, s0), q(X1, -96, s1), q(X0 - 30, -96, s1)]), N, .62, 9)                 # bóng cầu trên nước
        ss = q.depth(s0, s1, 7)
        for k, X in enumerate((X1 - 16, X0 + 14)):                               # hai hàng cọc cắm nước, hàng xa mờ hơn
            for s in ss:
                p, d = q(X, Y0, s), q(X, -96, s)
                cc = shade(c, -.46 if k == 0 else -.26)
                g.line([p, d], (15 if k == 0 else 22) * s, cc, cap='butt')
                if k:
                    g.line([(d[0], d[1]), (d[0] + 4, d[1] + 46 * s)], 17 * s, shade(N, -.2), .45)
                    g.c.drawPath(O(d[0], d[1], 30 * s, 7 * s), g.stroke_paint(shade(T[2], .3), 2.6 * s, .85))
        for a, d in zip(ss[:-1], ss[1:]):                                        # giằng chéo giữa cọc
            g.line([q(X0 + 14, 10, a), q(X0 + 14, -78, d)], 7 * a, shade(c, -.40))
        fill(g, L([q(X0, Y0, s0), q(X1, Y0, s0), q(X1, Y0, s1), q(X0, Y0, s1)]), [shade(c, .34), shade(c, .12)])
        for s in q.depth(s0, s1, 26):
            g.line([q(X0, Y0, s), q(X1, Y0, s)], 2.4 * s, shade(c, -.30), .7)
        fill(g, L([q(X0, Y0, s0), q(X0, Y0, s1), q(X0, Y0 - 24, s1), q(X0, Y0 - 24, s0)]), [shade(c, -.14), shade(c, -.32)])
        fill(g, L([q(X0, Y0, s0), q(X1, Y0, s0), q(X1, Y0 - 24, s0), q(X0, Y0 - 24, s0)]), shade(c, -.36))
        for s in (.42, .56, .74, .95):                                           # cọc buộc thuyền dọc mép xa, dây chùng nối nhau
            p = q(X1 - 18, Y0, s)
            B(g, p[0] - 12 * s, p[1] - 88 * s, 25 * s, 90 * s, '#5a4c44', r=6 * s, k=.35)
            B(g, p[0] - 14 * s, p[1] - 92 * s, 29 * s, 14 * s, '#d9d3c2', r=5 * s, k=.2)
        for a, d in ((.42, .56), (.56, .74), (.74, .95)):
            p, e = q(X1 - 18, Y0 + 66, a), q(X1 - 18, Y0 + 66, d)
            g.curve([p, ((p[0] + e[0]) / 2, (p[1] + e[1]) / 2 + 24 * d), e], 4 * d, '#c9b58a')
        p = q(X0 + 40, Y0, .40)                                                  # đèn đầu cầu
        g.line([p, (p[0], p[1] - 104)], 6, '#4a5558')
        B(g, p[0] - 9, p[1] - 126, 18, 24, '#e8a04a', r=5, k=.25)
        p = q(X0 + 30, Y0, .80)                                                  # phao cứu sinh treo cọc
        g.line([p, (p[0], p[1] - 84)], 9, '#6d5a48')
        g.c.drawPath(O(p[0], p[1] - 62, 19, 19), g.stroke_paint('#e06a4a', 9))
        g.c.drawPath(skia.Path().addArc(skia.Rect.MakeXYWH(p[0] - 19, p[1] - 81, 38, 38), -30, 60), g.stroke_paint('#f6f0e0', 9))
        x, y = 490, 884                                                          # bảng tàu: sáu khe trống
        for k in (0, 250):
            timber(g, [(x + k, y), (x + k, y - 420)], 17, 15, c='#6d5a48')
        fill(g, L([(x - 34, y - 412), (x + 284, y - 412), (x + 262, y - 446), (x - 12, y - 446)]), ['#5f7f80', '#3f5a5c'])
        B(g, x - 16, y - 408, 282, 226, '#3f5054', k=.15)
        for j in range(5):
            B(g, x, y - 396 + j * 42, 250, 33, '#5a6d70' if not nang else '#6d8488', k=.12)
            for xx in (x + 8, x + 236):
                g.line([(xx, y - 392 + j * 42), (xx, y - 368 + j * 42)], 3, '#2c383a')
        if tau_:
            B(g, x + 14, y - 393, 216, 26, '#f4ecd6', k=.1)
            g.line([(x + 30, y - 380), (x + 150, y - 380)], 6, '#4a5458')
            E(g, x + 200, y - 380, 9, 9, '#5fa060')
        if dem:
            nhuom(g, '#101c4a', .40)
            p = q(X0 + 40, Y0, .40)
            E(g, p[0], p[1] - 114, 8, 11, '#ffd48a')
            g.glow(p[0], p[1] - 114, 90, '#ffbe66', .7)

    def reeds(g):
        """(sống) Sậy bờ nước lay nhẹ, đúng tên cảng."""
        r = g.rng('sậy cảng')
        for i in range(54):
            x = -480 + i * 17 + r.uniform(-7, 7)
            h = r.uniform(130, 290) * (1. if x < -60 else .40 if x < 120 else .28)       # sậy thấp trước cầu tàu để hở cọc và nước
            if x > -60 and i % 3 == 1:
                continue
            q = r.uniform(4, 34) + 9 * math.sin(g.t * .9 + i * .35)
            c = shade({'xam': '#a59c74', 'nang': '#a5b05c', 'dem': '#4a5f94'}[gio], r.uniform(-.18, .14))
            g.curve([(x, 900), (x + q * .3, 900 - h * .55), (x + q, 900 - h)], 5, c)
            g.curve([(x + q * .2, 900 - h * .4), (x + q * .2 + 26, 900 - h * .56), (x + q * .2 + 50, 900 - h * .46)], 4, shade(c, -.1))
            for z in range(4):
                E(g, x + q + z * 5 * min(1, h / 130), 900 - h + (z * 9 - 10) * min(1, h / 130), 8 * min(1, .25 + h / 170), 15 * min(1, .25 + h / 170), shade(c, .26 - z * .04), .9, rot=24)

    def floor(g):
        c = {'xam': '#a5a294', 'nang': '#d3c49c', 'dem': '#50608c'}[gio]
        fill(g, R(-500, 850, 2920, 560), [shade(c, .06), shade(c, -.26)])
        P = Persp(1390, 560, 896)
        lat_da(g, P, -2600, 1500, .86, 2.6, c, 120, 10, 'bến Sậy', .85)
        for x, y, w in ((760, 950, 160), (1240, 985, 210)):
            fill(g, O(x, y, w, 12), [(T[2], .5), (T[2], .1)])
        for k in range(4):                                                       # cuộn dây neo
            g.c.drawPath(O(330, 936 - k * 7, 62 - k * 5, 15 - k), g.stroke_paint(shade('#c9b58a' if not dem else '#6d7ca8', -.16 + k * .08), 9))
        fade_top(g, 850, 864)

    def alive(g):
        lap_lanh(g, -300, 640, 574, 830, '#ffffff', .5 if not nang else .8, 26)
        for i in range(0 if dem else 3):                                         # hải âu
            a = g.t * .3 + i * 2.1
            x, y = 330 + 190 * math.cos(a), 250 + 50 * math.sin(a * 1.3) + i * 46
            w = 11 * math.sin(g.t * 4 + i)
            g.curve([(x - 26, y - w), (x - 9, y - 7), (x, y), (x + 9, y - 7), (x + 26, y - w)], 4, '#f6f8f8')
        if gio == 'xam':
            for i in range(4):
                g.glow((g.t * 9 + i * 700) % 2900 - 400, 520 + (i % 2) * 60, 520, T[2], .28, sy=.2)

    b.layer(.05, dan_kho(sky, y1=1190), live=True)
    b.layer(.12, tu_sang(ship), live=True)
    b.layer(.40, town)
    b.layer(.42, tu_sang(alive), live=True)
    b.layer(.90, pier)
    b.layer(.95, tu_sang(reeds), live=True)
    b.layer(1., floor)
    b.light(300, 200, 1300, T[2], .24, depth=.05)


# ================================================================ HC-BG-120
@asset('HC-BG-120', 'Cửa trường tiểu học treo sổ, bảng đen và ghế nhỏ', era='WW3', basis='trường tiểu học nhỏ trên đảo hư cấu, tương lai gần: hiên trát vôi, cửa gỗ hai cánh, bảng đen và ghế thấp cho trẻ, sổ giấy treo dây bên cửa để ai cũng ghi được; chữ chỉ là vạch', look='trung_tinh')
def cua_truong(b, bao_gao=10, so_dai=False, gio='sang', cua='he', den=False):
    """Mặt hiên trường nhìn thẳng, tầm mắt thấp như trẻ con: quyển sổ to treo dây cạnh cửa đôi xanh là tâm điểm, túi gạo nhỏ xếp trên bậc bên dưới, bảng đen và hàng ghế tí hon bên trái. Mark: 'bang' trước bảng đen, 'giua', 'so' cạnh sổ, 'cua'.
    bao_gao: 0 tới 20 túi; so_dai: dải giấy ghép dài chạm đất đầy đầu việc; gio: 'sang' | 'chieu' | 'dem'; cua: 'dong' | 'he' | 'mo' thấy lớp học; den: dây đèn nhỏ dưới hiên."""
    b.floor = 896
    for k, x in dict(bang=580, giua=900, so=1090, cua=1400).items():
        b.mark(k, x)
    dem = gio == 'dem'
    V = '#f0d9a0' if not dem else '#8aa5cc'                                       # đêm: tường ngả xanh trước khi nhuộm

    def wall(g):
        """Tường hiên vàng nhạt, chân tường xanh, mái ngói hiên, cửa đôi mở vào lớp."""
        fill(g, R(-500, -300, 2920, 1190), [shade(V, -.16), shade(V, .12), shade(V, -.06)], (0, -100), (0, 890))
        tex(g, R(-500, -300, 2920, 1190), 'dat', 1.8, .25)
        fill(g, R(-500, 700, 2920, 190), ['#7fb0a8', '#5f938c'])
        g.line([(-500, 700), (2420, 700)], 11, '#fbf6e6')
        r = g.rng('hình trẻ vẽ')                                                 # hoa, cá, mặt trời vẽ phấn trên chân tường
        for i, x in enumerate((-300, -150, 80, 250, 430, 610, 790, 960, 1720, 1880, 2060)):
            y = 790 + r.uniform(-22, 22)
            c = ('#fff4d0', '#f4b0a0', '#fbe08a', '#dff0f0')[i % 4]
            if i % 3 == 0:
                for a in range(0, 360, 60):
                    q = math.radians(a)
                    E(g, x + 17 * math.cos(q), y + 17 * math.sin(q), 10, 10, c, .85)
                E(g, x, y, 9, 9, '#e8924a')
            elif i % 3 == 1:
                fill(g, S([(x - 30, y), (x - 6, y - 17), (x + 20, y), (x + 40, y - 14), (x + 40, y + 14), (x + 20, y), (x - 6, y + 17)]), c, a=.85)
                E(g, x - 16, y - 4, 3, 3, '#3a5a5a')
            else:
                g.c.drawPath(O(x, y, 17, 17), g.stroke_paint(c, 6))
                for a in range(0, 360, 45):
                    q = math.radians(a)
                    g.line([(x + 25 * math.cos(q), y + 25 * math.sin(q)), (x + 35 * math.cos(q), y + 35 * math.sin(q))], 5, c)
        # ô cửa lớn và lớp học bên trong
        x, y, w, h = 1210, 866, 380, 600
        B(g, x - 30, y - h - 30, w + 60, h + 34, '#fbf6e6', k=.12)
        fill(g, R(x, y - h, w, h), ['#cfe0d6', '#e6ead8'] if not dem else ['#ffdf9c', '#f4bc6c'])
        with g.clip(R(x, y - h, w, h)):
            B(g, x, y - 130, w, 140, '#b58f64', k=.2)
            bang_viet(g, x + 90, y - 430, 210, 130, '#33544a', '#a5764a', 4, 'bảng lớp')
            for j, (yy, s) in enumerate(((y - 90, .7), (y - 22, 1.))):
                for i in range(4):
                    xx = x + 40 + i * 104 * (.86 + .14 * s) + j * 12
                    c = ('#d9603f', '#e6b03c', '#4f94a5', '#7aa04c')[(i + j) % 4]
                    B(g, xx - 24 * s, yy - 78 * s, 48 * s, 34 * s, c, r=5, k=.2)
                    B(g, xx - 26 * s, yy - 40 * s, 52 * s, 9 * s, shade(c, .14))
                    for k in (-22, 22):
                        g.line([(xx + k * s, yy - 40 * s), (xx + k * s, yy)], 6 * s, shade(c, -.3))
        c = '#4f8f8a'
        if cua == 'mo':
            for sg in (-1, 1):
                cua_go(g, x - 178 if sg < 0 else x + w + 8, y - h, 170, h, c, (1, 3), 1 if sg < 0 else -1, c, 0)
        else:
            cua_go(g, x + w / 2 if cua == 'dong' else x + w * .72, y - h, w / 2 if cua == 'dong' else w * .28, h, c, (1, 3), -1, c, 0)
            if cua == 'dong':
                cua_go(g, x, y - h, w / 2, h, c, (1, 3), 1, c, 0)
            else:                                                                # cánh trái hé vào trong
                fill(g, L([(x, y - h), (x + 96, y - h + 40), (x + 96, y - 14), (x, y)]), [shade(c, -.10), shade(c, -.34)], (x, 0), (x + 96, 0))
                for v0, v1 in ((.08, .34), (.40, .66), (.72, .94)):
                    g.c.drawPath(L([(x + 18, y - h + h * v0 + 8), (x + 78, y - h + h * v0 + 30), (x + 78, y - h + h * v1 - 4), (x + 18, y - h + h * v1)]), g.stroke_paint(shade(c, -.46), 5))
        # bậc thềm
        B(g, x - 330, 862, w + 420, 30, '#d9ccb0', k=.3)
        # cột hiên và mái ngói
        for xx in (-250, 700, 1740):
            B(g, xx, 40, 56, 850, '#fbf3dc', k=.16)
            B(g, xx - 12, 40, 80, 34, '#efe4c6', k=.3)
            B(g, xx - 9, 846, 74, 44, '#c9bfa4', k=.3)
        B(g, -500, 20, 2920, 34, '#a5764c', k=.3)
        for xx in range(-480, 2420, 104):
            B(g, xx, -20, 30, 48, '#8a6040', k=.3)
        mai_nhin_ngang(g, -520, 2440, -260, 0, 0, '#b8603f', 'mái trường', 6, 74)
        if dem:
            nhuom(g, '#12265c', .60)
            warm(g, 1400, 600, 400, '#ffc470', .46)

    def board(g):
        """Bảng đen hiên trường, ghế tí hon kê hàng, chậu cây."""
        bang_viet(g, 60, 330, 480, 290, '#2f4f46', '#a5764a', 5, 'bảng hiên')
        for i, c in enumerate(('#f4a5a0', '#fbe08a', '#a5d8d8')):
            E(g, 120 + i * 34, 632, 11, 5, c)
        for i in range(6):                                                       # ghế nhỏ cao chưa tới gối người lớn
            x = 40 + i * 92 + (i % 2) * 7
            c = ('#d9603f', '#e6b03c', '#4f94a5', '#7aa04c', '#c97aa0', '#e08a4a')[i]
            contact(g, x, 890, 36, 6, .35)
            for k in (-22, 22):
                g.line([(x + k, 846), (x + k * 1.2, 890)], 8, shade(c, -.3))
            g.line([(x - 22, 846), (x - 25, 786)], 8, shade(c, -.1))
            g.line([(x + 22, 846), (x + 25, 786)], 8, shade(c, -.1))
            B(g, x - 30, 782, 60, 24, c, r=6, k=.25)
            B(g, x - 29, 840, 58, 11, shade(c, .16), r=3, k=.25)
        for x, s in ((1880, 1.), (2010, .8)):
            chum(g, x, 890, 110 * s, '#c97a50')
            foliage(g, x, 750 + 20 * (1 - s), 74 * s, 66 * s, '#5f9a50', f'chậu{x}', 70, 15)
        if dem:
            nhuom(g, '#12265c', .56)

    def rice(g):
        """Túi gạo nhỏ xếp so le trên bậc, cổ buộc dây, mỗi túi một màu vải vụn."""
        r = g.rng('túi gạo')
        n = max(0, min(20, bao_gao))
        ps, d = [], 46 if n > 10 else 54
        for j, k in enumerate((7, 6, 5, 2) if n > 10 else (6, 4)):               # xếp chồng lên nhau, không lấn cửa
            ps += [(890 + (j + (0 if j < 3 else 1)) * d / 2 + i * d, 866 - j * 42) for i in range(min(k, n - len(ps)))]
        for i, (x, y) in enumerate(ps):
            c = r.choice(('#e6d3a4', '#c9d4c4', '#e0b09a', '#b5c4d0', '#f0e6cc', '#d3c08a'))
            x += r.uniform(-4, 4)
            w = 27
            fill(g, S([(x - w, y - 4), (x - w * 1.04, y - 26), (x - 9, y - 46), (x + 9, y - 46), (x + w * 1.04, y - 26), (x + w, y - 4), (x, y)]), [shade(c, .14), c, shade(c, -.24)], (x - w, 0), (x + w, 0))
            fill(g, L([(x - 8, y - 46), (x - 15, y - 62), (x - 3, y - 57), (x + 5, y - 64), (x + 14, y - 60), (x + 8, y - 46)]), shade(c, .06))
            g.line([(x - 10, y - 46), (x + 10, y - 46)], 5, ('#c9503c', '#4f7a94', '#5f8a4c')[i % 3])
        if dem:
            nhuom(g, '#141f4c', .34)

    def book(g):
        """(sống) Quyển sổ treo dây, trang giấy khẽ lật; bản dài là dải giấy ghép chạm đất."""
        x, y = 1090, 440
        a = 1.6 * math.sin(g.t * .9)
        E(g, x, y - 128, 8, 8, '#5a5a58')
        with g.at(x, y - 128, rot=a):
            g.line([(0, 0), (-48, 104)], 4, '#a5764a')
            g.line([(0, 0), (48, 104)], 4, '#a5764a')
            soft(g, R(-70, 112, 156, 206), '#5a4a2c', .30, 10)
            B(g, -80, 100, 160, 210, '#b5483c', r=6, k=.12)
            fill(g, R(-70, 108, 140, 194), ['#fffdf2', '#f0e6cc'])
            for k in range(8):
                B(g, -66 + k * 18, 94, 6, 22, '#8a9294', r=3, k=.3)
            for k in range(7):
                g.c.drawPath(R(-58, 128 + k * 24, 12, 12), g.stroke_paint('#6d7a80', 2.6))
                g.line([(-36, 135 + k * 24), (-36 + 40 + (k * 37) % 54, 135 + k * 24)], 4, '#5a6470', .85)
                if k < 4:
                    g.line([(-57, 134 + k * 24), (-52, 140 + k * 24), (-42, 126 + k * 24)], 3.4, '#4f9a5c')
            u = 9 + 7 * math.sin(g.t * 1.7)
            fill(g, L([(70, 302), (70 - 26 - u, 302), (70, 276 - u)]), '#dccfae')
            g.line([(84, 104), (92, 214)], 3, '#a5764a')                         # bút chì buộc dây
            with g.at(92, 214, rot=8):
                fill(g, L([(-5, 0), (5, 0), (5, 50), (0, 64), (-5, 50)]), '#e6b03c')
            if so_dai:
                w = 116
                q = [(0, 300), (4, 380), (-6, 450), (8, 520), (30, 566)]
                fill(g, S([(px - w / 2, py) for px, py in q] + [(px + w / 2, py) for px, py in q[::-1]]), ['#fffdf2', '#efe4c8'])
                for k in range(11):
                    yy = 316 + k * 22
                    xx = float(np.interp(yy, [p[1] for p in q], [p[0] for p in q]))
                    g.c.drawPath(R(xx - 46, yy, 10, 10), g.stroke_paint('#6d7a80', 2.4))
                    g.line([(xx - 28, yy + 6), (xx - 28 + 30 + (k * 29) % 46, yy + 6)], 3.6, '#5a6470', .85)

    def floor(g):
        fill(g, R(-500, 866, 2920, 540), ['#dcc9a0', '#b89f74'])
        P = Persp(1100, 600, 896)
        lat_da(g, P, -2400, 2400, .90, 2.6, '#d3b98c', 130, 9, 'sân trường', .8)
        if gio != 'dem':                                                         # bóng mái hiên và nắng chéo
            fill(g, L([(-500, 866), (2420, 866), (2420, 884), (-500, 900)]), [('#6d5a5a', .34), ('#6d5a5a', .10)])
        for x, y, c in ((250, 990, '#f4a5a0'), (330, 990, '#fbf6e6'), (410, 990, '#a5d8d8'), (330, 948, '#fbe08a'), (330, 1040, '#fbf6e6')):       # ô nhảy lò cò
            g.c.drawPath(L([(x - 38, y - 18), (x + 34, y - 18), (x + 40, y + 20), (x - 40, y + 20)]), g.stroke_paint(c, 4))
        if dem:
            nhuom(g, '#12265c', .66)
            pool(g, 1360, 910, 460, 50, '#ffc470', .7)
        fade_top(g, 866, 880)

    def alive(g):
        if den or dem:
            for i in range(17):
                x = -260 + i * 126
                y = 92 + 30 * math.sin(math.pi * ((i % 8) / 8))
                E(g, x, y, 8, 10, ('#ffd070', '#ff9a70', '#a5e0d8')[i % 3])
                g.glow(x, y, 40, '#ffd48a', .55 + .15 * math.sin(g.t * 2 + i * 1.3))
        if not dem:
            shaft(g, [(560, -100), (900, -100), (1420, 890), (960, 890)], '#fff4cc', .16, 30)
            bui(g, 700, 1500, 200, 850, 24, '#fffbe8', .8)

    b.layer(.86, wall)
    b.layer(.94, board)
    if bao_gao:
        b.layer(.95, rice)
    b.layer(.93, tu_sang(book), live=True)
    b.layer(1., floor)
    b.layer(.96, tu_sang(alive), live=True)
    if dem:
        b.light(1400, 560, 700, '#ffc470', .5, depth=.86)
    else:
        b.light(900, 60, 1300, '#fff4cc' if gio == 'sang' else '#ffc98a', .28, depth=.86)
