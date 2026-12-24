"""WW2-08 One Page Is a Lie: Warsaw, 1946 to 1951. An archive dug out of the rubble, a message from a child, and a woman who sits facing the door."""
import math

from ...assets.bg import batch_06 as kb
from ...assets.chr import batch_05 as chr5
from ...core import registry as R
from ...core.registry import asset
from ..kit import CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make


@asset('HC-BG-975', 'A brick wall across a city street, with a gap at the bottom a child can fit through', era='WW2', basis='generic brick wall between town houses, 1941; no signs, no uniforms, no symbols', look='trung_tinh')
def wall_gap(b, gio='day', snow=False, lamp=True):
    """Wall from side to side, houses behind it, the gap at x=1180, a street lamp at x=560."""
    b.floor = 896
    b.mark('lamp', 640, 896)
    b.mark('gap', 1180, 896)
    night = gio == 'night'
    N = lambda c, k=.55: kb.mix(c, '#1a2444', k) if night else c

    def sky(g):
        kb.troi(g, 'dem' if night else 'tuyet' if snow else 'ngay', 700, 60, 3, 'wall')

    def houses(g):
        r = g.rng('houses')
        x = -200
        i = 0
        while x < 2200:
            w, h = r.uniform(230, 330), r.uniform(420, 620)
            c = N(('#b5a08a', '#a08a80', '#bfae96', '#94867e')[i % 4])
            kb.fill(g, kb.R(x, 860 - h, w - 8, h), [kb.shade(c, .06), kb.shade(c, -.16)])
            kb.B(g, x - 8, 846 - h, w + 8, 20, kb.shade(c, -.2) if not snow else N('#eef3f7', .3), k=.1)
            for row in range(5):
                for k in range(3):
                    X, Y = x + 30 + k * (w - 60) / 3, 896 - h + row * 96
                    lit = night and r.uniform(0, 1) < .10
                    kb.B(g, X, Y, 44, 62, '#f0b868' if lit else N('#59626c', .6), k=.15)
            x += w
            i += 1

    def wall(g):
        c = N('#a8705c', .34)
        kb.fill(g, kb.R(-500, 470, 2920, 400), [kb.shade(c, .04), kb.shade(c, -.16)])
        r = g.rng('bricks')
        for j in range(17):
            y = 478 + j * 23.4
            for i in range(-6, 38):
                x = i * 62 + (j % 2) * 31
                kb.B(g, x, y, 58, 20, kb.shade(c, r.uniform(-.20, .16)), k=.08)
        kb.B(g, -500, 450, 2920, 26, N('#b0a59a', .5) if not snow else N('#eef3f7', .3), k=.12)
        kb.fill(g, kb.S([(1106, 872), (1112, 780), (1140, 738), (1184, 726), (1226, 742), (1250, 790), (1256, 872)]), ['#14131c', '#2a2630'] if night else ['#2a2422', '#4a3f3a'])
        for x, y, w in ((1086, 860, 40), (1262, 862, 46), (1246, 836, 30), (1312, 868, 34)):
            kb.B(g, x, y, w, 18, kb.shade(c, -.05), k=.2)
        if night and lamp:
            kb.warm(g, 560, 560, 520, '#ffbf6a', .55)
        if lamp:
            kb.B(g, 554, 330, 12, 540, '#2b2d33')
            kb.B(g, 536, 852, 48, 20, '#2b2d33')
            kb.fill(g, kb.S([(530, 330), (590, 330), (578, 270), (542, 270)]), '#ffe3a0' if night else '#c9c5b5')
            kb.B(g, 534, 256, 52, 16, '#2b2d33')

    def street(g):
        c = N('#8a8580', .5) if not snow else N('#e9eef3', .42)
        kb.fill(g, kb.R(-500, 850, 2920, 560), [c, kb.shade(c, -.22)])
        r = g.rng('cobbles')
        if not snow:
            for j in range(7):
                for i in range(-6, 30):
                    y = 876 + j * (13 + j * 3)
                    kb.E(g, i * 82 + (j % 2) * 40 + r.uniform(-6, 6), y, 36, 7 + j, kb.shade(c, r.uniform(-.14, .06)), .6)
        else:
            for x, y, rx in ((200, 910, 260), (980, 1000, 320), (1700, 920, 300)):
                kb.tuyet_san(g, x, y, rx, 24, kb.shade(c, .06), f'd{x}', .8)
        if night and lamp:
            kb.warm(g, 560, 880, 420, '#ffbf6a', .5)
        kb.fade_top(g, 850, 864)

    def air(g):
        if night and lamp:
            kb.warm(g, 560, 300, 330, '#ffc878', .6)
        if snow:
            kb.tuyet_roi(g, 80, r=3.)

    b.layer(.06, sky)
    b.layer(.6, houses)
    b.layer(.94, wall)
    b.layer(1., street)
    b.layer(1.06, air)


@asset('HC-BG-976', 'A candy workshop in Montevideo: copper pan, jars, a lighthouse in the window', era='WW2', basis='generic small confectionery kitchen, around 1950; no names, no signs', look='trung_tinh')
def candy(b, gio='day'):
    """Window with sea and lighthouse left, shelves of jars right, long marble counter along the wall, stove with a copper pan at x=1420."""
    b.floor = 896
    b.mark('counter', 900, 896)

    def back(g):
        w = '#e3d6bd'
        kb.fill(g, kb.R(-500, -300, 2920, 1160), [w, kb.shade(w, -.10)])
        r = g.rng('tiles')
        for j in range(8):                                               # tiles
            for i in range(-6, 44):
                kb.B(g, i * 50, 440 + j * 50, 47, 47, kb.shade('#a9cdc9', r.uniform(-.07, .10)), r=3)
        kb.B(g, -500, 426, 2920, 14, '#6f9a98', k=.2)
        X, Y, W, H = 330, 120, 520, 470                                  # window
        kb.B(g, X - 24, Y - 24, W + 48, H + 48, '#f7f1e2', k=.12)
        with g.clip(kb.R(X, Y, W, H)):
            kb.fill(g, kb.R(X, Y, W, H), ['#a9d6ea', '#e6f3ee'])
            kb.fill(g, kb.R(X, Y + 280, W, H - 280), ['#4f94b0', '#7fbcc6'])
            for i in range(9):
                g.curve([(X, Y + 300 + i * 20), (X + 170, Y + 294 + i * 20), (X + 340, Y + 303 + i * 20), (X + W, Y + 296 + i * 20)], 2.4, '#d9f0f0', .6)
            kb.fill(g, kb.S([(X + 250, Y + 330), (X + 290, Y + 288), (X + 360, Y + 276), (X + 440, Y + 290), (X + 480, Y + 332)]), '#7d6e60')
            kb.fill(g, kb.L([(X + 336, Y + 284), (X + 344, Y + 110), (X + 392, Y + 110), (X + 400, Y + 284)]), ['#fff8ea', '#ddd0ba'])
            for y in (140, 200, 260):
                kb.fill(g, kb.L([(X + 342 - (y - 110) * .035, Y + y + 24), (X + 342 - (y - 110) * .03, Y + y), (X + 394 + (y - 110) * .03, Y + y), (X + 394 + (y - 110) * .035, Y + y + 24)]), '#c3402f')
            kb.B(g, X + 346, Y + 78, 44, 32, '#ffe09a', k=.1)
            kb.fill(g, kb.L([(X + 336, Y + 80), (X + 368, Y + 46), (X + 400, Y + 80)]), '#c3402f')
        g.line([(X + W / 2, Y), (X + W / 2, Y + H)], 11, '#f7f1e2')
        g.line([(X, Y + H * .42), (X + W, Y + H * .42)], 11, '#f7f1e2')
        cols = ('#e0913f', '#d9594a', '#e9c04a', '#7fae6a', '#c97aa0')
        for j, y in enumerate((210, 350)):                               # shelves
            kb.B(g, 1010, y + 92, 760, 18, '#8a6244', k=.2)
            for i in range(7):
                x = 1062 + i * 106
                kb.B(g, x - 36, y, 72, 92, '#f2ede0', r=10, a=.75)
                kb.B(g, x - 28, y - 14, 56, 18, '#8a6244', r=4)
                for k in range(12):
                    kb.E(g, x - 22 + (k * 15) % 48, y + 82 - (k // 4) * 17, 9, 8, kb.shade(cols[(i + j * 2) % 5], r.uniform(-.1, .15)))
        # stove and copper pan
        kb.B(g, 1300, 700, 260, 170, '#4a4c54', k=.2)
        kb.B(g, 1330, 740, 90, 80, '#2a2a30', r=6)
        kb.E(g, 1375, 790, 26, 14, '#ff9a3c')
        kb.fill(g, kb.S([(1326, 700), (1318, 628), (1540, 628), (1532, 700)]), ['#d98a52', '#8f4d2c'])
        kb.E(g, 1429, 628, 112, 16, '#e6a05e')
        kb.E(g, 1429, 630, 96, 10, '#c9702c')
        # counter
        kb.B(g, -300, 740, 1500, 26, '#f1ece0', k=.1)
        kb.B(g, -300, 766, 1480, 104, '#7a5640', k=.15)
        for i in range(9):
            kb.B(g, -270 + i * 164, 784, 140, 74, '#8a6550', r=4, k=.12)

    def steam(g):
        for i in range(5):
            g.curve([(1370 + i * 30, 610), (1360 + i * 32, 560), (1384 + i * 30, 510), (1368 + i * 34, 450)], 13, '#ffffff', .22, 8)

    def floor(g):
        for j in range(8):
            for i in range(-10, 30):
                y0, y1 = 850 + j * j * 4 + j * 22, 850 + (j + 1) ** 2 * 4 + (j + 1) * 22
                f = lambda i_, y: 960 + (i_ - 10) * (90 + (y - 850) * .42)
                kb.fill(g, kb.L([(f(i, y0), y0), (f(i + 1, y0), y0), (f(i + 1, y1), y1), (f(i, y1), y1)]), '#c9a184' if (i + j) % 2 else '#a5765a')
        kb.fade_top(g, 850, 864)

    b.layer(.88, back)
    b.layer(.92, steam)
    b.layer(1., floor)


@asset('HC-BG-977', "A child's map: courtyard, wall, and the sea right behind it", era='WW2', basis='pencil and crayon on wrapping paper; imagined', look='trung_tinh')
def childs_map(b):
    b.floor = 1000

    def paper(g):
        c = '#e6d3a6'
        kb.fill(g, kb.R(-600, -400, 3120, 1900), [c, kb.shade(c, -.10)])
        r = g.rng('stains')
        for i in range(18):
            kb.E(g, r.uniform(-200, 2100), r.uniform(-50, 1150), r.uniform(60, 190), r.uniform(30, 90), kb.shade(c, -.10), .28)
        for x in (520, 1400):
            g.line([(x, -300), (x + 14, 1400)], 3, kb.shade(c, -.22), .7)
        g.line([(-500, 560), (2400, 548)], 3, kb.shade(c, -.22), .7)
        k = '#4a4058'

        def pen(q, w=5, a=.95):
            q = [(x + r.uniform(-3, 3), y + r.uniform(-3, 3)) for x, y in q]
            g.line(q, w, k, a)

        # house and yard
        pen([(180, 760), (180, 360), (420, 360), (420, 760), (180, 760)])
        pen([(160, 366), (300, 270), (440, 366)])
        for y in (420, 520, 620):
            for x in (220, 320):
                pen([(x, y), (x + 50, y), (x + 50, y + 56), (x, y + 56), (x, y)], 4)
        pen([(280, 760), (280, 690), (326, 690), (326, 760)], 4)
        for x in (500, 540):                                              # two children in the yard
            g.ellipse(x, 666, 15, 15, c, width=4)
            pen([(x, 682), (x, 726), (x - 13, 758)], 4)
            pen([(x, 726), (x + 13, 758)], 4)
            pen([(x - 17, 700), (x + 17, 696)], 4)
        # the wall
        for j in range(9):
            for i in range(3):
                X, Y = 690 + i * 44 + (j % 2) * 14, 770 - j * 50
                pen([(X, Y), (X + 42, Y), (X + 42, Y - 46), (X, Y - 46), (X, Y)], 4)
        # the sea
        for j in range(8):
            y = 480 + j * 46
            pts = [(900 + i * 40, y + 13 * math.sin(i * 1.3 + j)) for i in range(28)]
            g.curve(pts, 7, '#4f7fa5', .85)
        g.poly([(1120, 640), (1290, 640), (1262, 694), (1146, 694)], '#c98a5a', width=5, smooth=False)
        g.poly([(1206, 630), (1206, 500), (1280, 616)], '#f4ecd6', width=5, smooth=False)
        g.poly([(1560, 640), (1600, 590), (1720, 588), (1770, 640)], '#8a7a6a', width=5, smooth=False)
        g.poly([(1620, 590), (1632, 300), (1696, 300), (1708, 590)], '#f7efe0', width=5, smooth=False)
        for y in (340, 430, 520):
            g.poly([(1630, y), (1698, y), (1702, y + 42), (1627, y + 42)], '#c9574a', width=3, smooth=False)
        g.poly([(1618, 300), (1664, 240), (1710, 300)], '#c9574a', width=5, smooth=False)
        for q in ([(1610, 290), (1470, 250)], [(1610, 310), (1470, 330)], [(1718, 290), (1860, 250)], [(1718, 310), (1860, 330)]):
            g.line(q, 6, '#e0b040', .9)
        # the way there
        i, pts = 0, [(560, 790), (640, 838), (740, 860), (850, 838), (960, 770), (1080, 716)]
        for a, q in zip(pts, pts[1:]):
            n = 5
            for m in range(n):
                t0, t1 = m / n, (m + .55) / n
                g.line([(a[0] + (q[0] - a[0]) * t0, a[1] + (q[1] - a[1]) * t0), (a[0] + (q[0] - a[0]) * t1, a[1] + (q[1] - a[1]) * t1)], 8, '#c23a2a')
        g.poly([(1112, 700), (1066, 692), (1084, 736)], '#c23a2a', width=2, smooth=False)

    b.layer(1., paper)


INKC = '#4a3568'


@asset('HC-PRP-952', 'Pieces of paper from the archive, large, with English writing', era='WW2', basis='imagined items: note on a wrapper, ration card, certificate, menu, calendar, letter', w=460, h=400)
def paper_item(g, kind='note', marks=0, desk=False):
    """Origin at the lower edge. kind: 'note' | 'ration' | 'certificate' | 'menu' | 'calendar' | 'letter' | 'david'. marks: number of red corrections on the certificate."""
    T = lambda s, x, y, size, c=INKC, style='Italic', align='left': g.text(s, x, y, size, c, 1., style, align)

    if desk:                                                             # the wood it lies on, filling the frame
        for i in range(12):
            g.rect(-900, -620 + i * 74, 1800, 74, kb.shade('#6b4c38', (.05, -.04, 0, -.08)[i % 4]), outline=False)
            g.line([(-900, -620 + i * 74), (900, -620 + i * 74)], 3, '#432e22', .7)

    def sheet(w, h, c='#e6d3a6'):
        r = g.rng(kind)
        p = [(-w / 2, 0), (w / 2, r.uniform(-4, 4)), (w / 2 + r.uniform(-4, 4), -h * .5), (w / 2, -h), (0, -h + r.uniform(-5, 5)), (-w / 2, -h), (-w / 2 + r.uniform(-5, 5), -h * .5)]
        if desk:
            g.poly([(x + 9, y + 11) for x, y in p], '#2a1c14', False, smooth=False, alpha=.4)
        g.poly(p, c, width=2.4, smooth=False)
        g.line([(-w / 2 + 6, -h * .5), (w / 2 - 6, -h * .5 + 2)], 1.6, kb.shade(c, -.2), .7)

    if kind == 'note':
        pts = []
        for i in range(8):
            pts.append((-250 + (i % 2) * 16, -i * 32))
        for i in range(8):
            pts.append((250 - (i % 2) * 16, -224 + i * 32))
        g.poly(pts, '#e9dcc0', width=2.6, smooth=False)
        for s in (-1, 1):
            for i in range(5):
                g.line([(s * 176, -200 + i * 44), (s * 232, -214 + i * 52)], 2, '#b5a684', .8)
        for i, q in enumerate(('Everything in here is true.', 'Except one page.', 'Whoever finds it', 'gets the candy.')):
            T(q, 0, -172 + i * 44, 34, align='center')
    elif kind == 'ration':
        sheet(420, 300, '#d9cba5')
        T('RATION CARD', 0, -262, 32, '#5b4a3a', 'Regular', 'center')
        for j in range(4):
            for i in range(7):
                x, y = -190 + i * 55, -236 + j * 54
                if (i + j * 7) in (18, 24, 25):
                    g.rect(x, y, 50, 48, '#efe4c6')
                    T('10 g', x + 25, y + 32, 17, '#5b4a3a', 'Regular', 'center')
                else:
                    g.rect(x, y, 50, 48, '#8f8168', outline=False)
    elif kind == 'certificate':
        sheet(440, 400)
        T('Rivka Silber', -190, -330, 46)
        g.line([(-190, -312), (60, -312)], 2.6, INKC)
        for i, q in enumerate(('17 years old', 'January 14, 1943', 'Cause: fevver', 'No family left', 'Witness: David, 13')):
            T(q, -190, -262 + i * 52, 34)
        red = '#c23a2a'
        for i, (y, q) in enumerate(((-158, 'one v!'), (-210, 'wrong'), (-140, 'also wrong'), (-332, 'correct'))[:marks]):
            if i == 0:
                g.curve([(-62, -146), (-26, -142), (22, -147)], 3.4, red)
                T(q, 60, -152, 32, red)
            elif i == 1:
                g.line([(-192, -222), (74, -220)], 3.4, red)
                T(q, 92, -212, 32, red)
            elif i == 2:
                g.line([(-192, -168), (-90, -170)], 3.4, red)
                T(q, 60, -118, 32, red)
            else:
                T(q, 84, -330, 32, red)
    elif kind == 'menu':
        sheet(380, 400, '#e9dcbc')
        T('Dinner', 0, -340, 50, align='center')
        for i, q in enumerate(('Chicken soup', 'Roast goose', 'with apples', 'White bread', 'Real coffee')):
            T(q, 0, -276 + i * 50, 34, align='center')
    elif kind == 'calendar':
        for i in range(4):
            g.rect(-150 + i * 3, -330 + i * 3, 300, 322, '#e6dcc4')
        g.rect(-150, -372, 300, 52, '#8a4a40')
        T('JANUARY 1943', 0, -336, 30, '#f4ead6', 'Regular', 'center')
        T('15', 0, -130, 150, '#4a3a34', 'Regular', 'center')
        T('Friday', 0, -52, 40, '#4a3a34', 'Regular', 'center')
        g.poly([(-146, -318), (146, -318), (120, -300), (60, -306), (10, -296), (-60, -304), (-110, -298)], '#d9cba5', width=2, smooth=False)
    elif kind == 'letter':
        sheet(430, 330, '#f1ead6')
        for i, q in enumerate(('Madam,', 'I do not know who you are.', 'Please do not write', 'to me again.')):
            T(q, -180, -262 + i * 58, 36, '#33405c')
    elif kind == 'david':
        sheet(430, 330, '#f4eedd')
        for i, q in enumerate(('David', '13 years old', 'Occupation: keeping things')):
            T(q, -186, -250 + i * 66, 46 if i == 0 else 34)


@asset('HC-PRP-953', 'A tin full of candies in cellophane, lighthouse on the lid', era='WW2', basis='generic tin of the 1950s', w=230, h=170)
def tin(g, lid=True):
    cols = ('#e0913f', '#d9594a', '#e9c04a', '#7fae6a')
    if lid:
        g.poly([(-104, -92), (-120, -176), (96, -190), (108, -96)], '#8fb8cc', width=2.8, smooth=False)
        g.poly([(-14, -104), (-9, -164), (13, -165), (18, -106)], '#fff6e6', width=2, smooth=False)
        for y in (-122, -146):
            g.poly([(-12, y), (16, y - 1), (15, y - 11), (-11, y - 10)], '#c3402f', False)
    r = g.rng('candies')
    for j in range(3):
        for i in range(7):
            x, y = -80 + i * 27 + (j % 2) * 12, -92 - j * 13
            c = cols[(i + j) % 4]
            g.poly([(x - 20, y - 7), (x - 9, y), (x - 20, y + 7)], '#d9ebea', width=1.6, smooth=False)
            g.poly([(x + 20, y - 7), (x + 9, y), (x + 20, y + 7)], '#d9ebea', width=1.6, smooth=False)
            g.ellipse(x, y, 11, 9, c, width=1.8)
    g.poly([(-106, 0), (106, 0), (110, -90), (-110, -90)], '#4f7f9a', width=2.8, smooth=False)
    g.line([(-108, -76), (108, -76)], 4, '#cfe0e4')


@asset('HC-PRP-954', 'A red rubber stamp, and a white glove with the mark on it', era='WW2', basis='generic office stamp', w=200, h=170)
def stamp(g, glove=False, size=1.):
    if glove:                                                           # on the menu, on the wood
        for i in range(12):
            g.rect(-900, -620 + i * 74, 1800, 74, kb.shade('#6b4c38', (.05, -.04, 0, -.08)[i % 4]), outline=False)
            g.line([(-900, -620 + i * 74), (900, -620 + i * 74)], 3, '#432e22', .7)
        g.poly([(-150, 40), (140, 46), (146, -212), (-146, -218)], '#e9dcbc', width=2, smooth=False)
        g.text('Dinner', 0, -190, 24, INKC, 1., 'Italic')
        g.poly([(-60, 0), (60, 0), (66, -70), (62, -150), (40, -152), (36, -96), (30, -182), (8, -184), (6, -98), (-2, -186), (-24, -184), (-24, -96), (-34, -164), (-54, -158), (-50, -80), (-86, -106), (-98, -90), (-66, -40)], '#f2ede0', width=2.8, smooth=True)
        g.poly([(-52, -30), (46, -46), (50, -20), (-48, -4)], '#f2ede0', False)
        for q in ([(-54, -34), (48, -50), (52, -14), (-50, 0), (-54, -34)],):
            g.line(q, 3.4, '#c23a2a')
        g.text('FALSE', 0, -14, 30, '#c23a2a')
    else:
        with g.at(0, 0, scale=size):
            g.poly([(-14, -60), (14, -60), (20, -120), (0, -140), (-20, -120)], '#7a4a34', width=2.8, smooth=True)
            g.poly([(-60, -30), (60, -30), (40, -62), (-40, -62)], '#8a5a3c', width=2.8, smooth=False)
            g.poly([(-62, 0), (62, 0), (62, -30), (-62, -30)], '#c23a2a', width=2.8, smooth=False)


@asset('HC-PRP-955', 'A long braid tied with a ribbon, lying on wood', era='WW2', basis='hair', w=170, h=50)
def braid(g):
    for i in range(9):
        g.ellipse(-70 + i * 16, -14 + 4 * math.sin(i * .9), 13, 10, '#4a3a34', width=2, rot=24 if i % 2 else -24)
    g.poly([(74, -22), (98, -30), (92, -8), (100, 2), (74, -6)], '#4a3a34', width=2, smooth=False)
    g.line([(70, -22), (72, -4)], 5, '#b5584a')


def _hanna(kind):
    s = chr5.hanna()
    A, K, M, P = chr5.A, chr5.K, chr5.M, chr5.P
    if kind == 'clerk':
        s['wear'] = [q for q in s['wear'] if q[1] not in (A.dat_tay, K.to_giay)]
        return s
    c, h = '#8a6258', '#4a3a34'
    s['build'] = chr5.ng(chr5.NU, h=.90, head=.118, neck=.046, shoulder=.050, arm_w=.024, leg_w=.029, jaw=.62, eye=1.14, long=1.06)
    hair = [('hair', M.toc_bup, dict(c=h, dai=.10, mai=.3))] if kind == 'cut' else [('hair_back', M.bim, dict(c=h, dai=1.5, w=.24, buoc='#b5584a')), ('hair', P.cap_hair, dict(c=h, line=46, part=0., fringe=.35))]
    s.update(sleeve=c, cuff=1.1, trouser='#6d5a52', gait='HC-MOT-017',
             wear=[*chr5.ao_khoac(c, inner='#e6dccb', dai=.24, nguc=.052, eo=.047, hong=.052, loe=.074, ve=.18, cuc='#d9c9a8', n=3, lung='#6d4a42', bung=.02), *hair])
    return s


@asset('HC-CHR-997', 'The paper dryer: grey smock, soft gloves, nothing in her hands', era='WW2', base='HC-MOT-001', basis='HC-CHR-128 without the sheet')
def hanna_free():
    return _hanna('clerk')


@asset('HC-CHR-998', 'The same face at fifteen, with a long braid', era='WW2', base='HC-MOT-001', basis='HC-CHR-128, younger')
def rivka():
    return _hanna('braid')


@asset('HC-CHR-999', 'The same face at seventeen, hair cut short', era='WW2', base='HC-MOT-001', basis='HC-CHR-128, younger')
def rivka_cut():
    return _hanna('cut')


@asset('HC-CHR-936', 'The typist: teal jacket, red scarf, round glasses', era='WW2', base='HC-MOT-001', basis='office wear around 1950')
def mira():
    c, k = '#3f7078', '#5a3428'
    return dict(build=chr5.ng(chr5.NU, h=.95, head=.120, neck=.048, shoulder=.054, arm_w=.024, leg_w=.029, jaw=.62, eye=1.12), skin='#f0c8a8', blush='#dc7a6a', lash=True, sleeve=c, cuff=1.2, trouser='#c9a98c', shoe='#4a2c28', hair_c=k, gait='HC-MOT-017',
                wear=[*chr5.ao_khoac(c, inner='#f2e8d6', dai=.26, nguc=.058, eo=.050, hong=.058, loe=.080, ve=.30, n=3, cuc='#e6cf9a'), ('collar', chr5.P.scarf, dict(c='#c9453a', tail=.22)), ('hair_back', chr5.P.bun, dict(c=k, x=-.80, y=.50, r=.46)), ('hair', chr5.P.cap_hair, dict(c=k, line=48, part=.3, fringe=.4)), ('face', chr5.M.kinh, dict(c='#3b2f2a', r=.32, lat=0))])


@asset('HC-CHR-937', 'The head of the archive: cardigan, bifocals, gloves', era='WW2', base='HC-MOT-001', basis='HC-CHR-106 without the box')
def roth():
    s = chr5.weidner()
    s['wear'] = [q for q in s['wear'] if q[1] not in (chr5.A.dat_tay, chr5.K.hop_luu)]
    return s


@asset('HC-CHR-938', 'The candy maker: white cap, white apron, grey beard', era='WW2', base='HC-MOT-001', basis='HC-CHR-039 in the clothes of around 1950')
def papa():
    s = R.get('HC-CHR-039').fn()
    s.update(skin='#e6b48c', sleeve='#d9cfbc', trouser='#5a5048', hair_c='#a59c94')
    w = []
    for q in s['wear']:
        d = dict(q[2])
        if d.get('c') == '#1f1a19':
            d['c'] = '#a59c94'
        if d.get('c') in ('#4f6d5c', '#3b5548'):
            d['c'] = '#f6f2e8' if d['c'] == '#4f6d5c' else '#cfc6b4'
        w.append((q[0], q[1], d))
    s['wear'] = w
    return s


@asset('HC-PRP-956', 'A long sorting table, bare or with walls of paper on it', era='WW2', basis='generic work table', w=640, h=420)
def sorting(g, piles=2, seed=1):
    """piles: 0..7 stacks of paper, higher toward the ends."""
    r = g.rng(f'piles{seed}')
    for i in range(piles):
        x = -270 + i * 540 / max(1, piles - 1)
        n = int(5 + 15 * abs(x) / 270 + r.uniform(0, 4))
        for j in range(n):
            w = r.uniform(72, 92)
            g.rect(x - w / 2 + r.uniform(-5, 5), -160 - j * 11, w, 11, kb.shade('#e6d3a6', r.uniform(-.18, .08)))
    g.rect(-330, -150, 660, 20, '#8a6244')
    for x in (-300, 280):
        g.rect(x, -130, 20, 130, '#6d4a34')
    g.rect(-280, -96, 560, 14, '#6d4a34')


@asset('HC-PRP-957', 'Spots of coloured light, thrown on a wall by cellophane', era='WW2', basis='light through coloured wrappers', w=900, h=500)
def spots(g):
    r = g.rng('spots')
    for i in range(46):
        c = ('#ff9a3c', '#ff5a4a', '#ffd84a', '#8fd070', '#7ac0ff', '#f08ad0')[i % 6]
        x, y, q = r.uniform(-880, 880), r.uniform(-640, 0), r.uniform(18, 46)
        g.ellipse(x, y, q * 1.8, q * 1.5, c, False, alpha=.22)
        g.ellipse(x, y, q, q * .8, c, False, alpha=.62, rot=r.uniform(-40, 40))


@asset('HC-PRP-958', 'One hard candy and its lighthouse wrapper, large, on wood', era='WW2', basis='imagined candy', w=300, h=200)
def candy_close(g, wrapper=True):
    for i in range(12):
        g.rect(-900, -620 + i * 74, 1800, 74, kb.shade('#6b4c38', (.05, -.04, 0, -.08)[i % 4]), outline=False)
        g.line([(-900, -620 + i * 74), (900, -620 + i * 74)], 3, '#432e22', .7)
    prp = R.get('HC-PRP-103').fn
    with g.at(-90 if wrapper else -30, 0, scale=2.3):
        if wrapper:
            prp(g, chi='vo', r_=0, keo=False)
    with g.at(150 if wrapper else 0, -50, scale=2.2):
        prp(g, chi='keo', r_=0)


@asset('HC-PRP-999', 'The lighthouse wrapper, small enough for a hand', era='WW2', basis='imagined candy wrapper', w=90, h=52, held=True)
def wrapper_hand(g, held=True):
    with g.at(0, 0, scale=.62):
        R.get('HC-PRP-103').fn(g, chi='vo', r_=0, keo=False)


V = dict(KE='EN-01', HANNA='EN-17', RIVKA='EN-17', DAVID='EN-29', ROTH='EN-05', ADAM='EN-02', MIRA='EN-18', PAPA='EN-14', CREW='EN-12')
CHR = dict(HANNA='HC-CHR-997', RIVKA='HC-CHR-998', CUT='HC-CHR-999', SHEET='HC-CHR-128', DAVID='HC-CHR-129', ROTH='HC-CHR-937', ADAM='HC-CHR-130', MIRA='HC-CHR-936', PAPA='HC-CHR-938')
OPEN, NOTE, LINK, LOW, BED, LIGHT, SAD, EMPTY, END, FOUR = 'HC-MUS-018', 'HC-MUS-051', 'HC-MUS-078', 'HC-MUS-067', 'HC-MUS-066', 'HC-MUS-068', 'HC-MUS-019', 'HC-MUS-069', 'HC-MUS-070', 'HC-MUS-071'
PAPERS, WIND, CLOCK, TYPE, PEN, PAGE, STAMP, ROOM, EARTH, SHOVEL = [f'HC-SFX-{n:03d}' for n in (92, 2, 20, 142, 4, 124, 7, 179, 37, 139)]
LID, FIRE, WAVES, GULLS, BOIL, TRUCK, PENCIL, SCISSORS, SNOW, FEET, CLAP, TEAR, COIN, WOOD, HAMMER = [f'HC-SFX-{n:03d}' for n in (26, 131, 110, 111, 128, 169, 145, 136, 19, 39, 151, 6, 148, 38, 138)]
WRITE, READ, POCKET, NOD, SHAKE, SIGH, POINT, GIVE, LIFT, DRY, HATOFF = 'HC-MOT-031', 'HC-MOT-036', 'HC-MOT-035', 'HC-MOT-038', 'HC-MOT-037', 'HC-MOT-041', 'HC-MOT-030', 'HC-MOT-028', 'HC-MOT-211', 'HC-MOT-117', 'HC-MOT-184'
WALK, SLOW, SNEAK, RUN, DASH, KID = 'HC-MOT-017', 'HC-MOT-018', 'HC-MOT-023', 'HC-MOT-021', 'HC-MOT-118', 'HC-MOT-022'


class S(Sc):
    def tell(self, text, *a, **k):
        out = []
        for q in ([text] if isinstance(text, str) else text):
            if len(q.split()) > 30:                             # one breath at a time: cut at the full stop nearest the middle
                cuts = [i + 2 for i in range(len(q) - 2) if q[i] in '.?!' and q[i + 1] == ' ']
                c = min(cuts, key=lambda i: abs(i - len(q) / 2))
                out += [q[:c].strip(), q[c:]]
            else:
                out.append(q)
        return super().tell(out if len(out) > 1 else out[0], *a, **k)

    def put(self, key, x, face=1, base='stand', chr=None, **k):
        return self.who(key, CHR[chr or key], x, face, base, V.get(key), **k)

    def item(self, lines, code='HC-PRP-952', kind=None, cam=None, zoom=2.1, y=900, scale=1., dy=200, dur=None, sfx=(), post=.6, **o):
        """One small thing on wood, filling the frame. lines: list of (who, text) or nothing."""
        n = len(self.d['shots'])
        o = dict(o, kind=kind, desk=True) if kind else o
        self.prop(code, 960, y, z=70, scale=scale, t0=f'S{n}', t1=f'S{n + 1}', **o)
        k = dict(dur=dur) if dur else {}
        return self.shot('AT', at=(960, y - dy, zoom), cam=cam, lines=[(w, q, dict(wait=.5 if not i else .3)) for i, (w, q) in enumerate(lines)], do=[(0, q, 'hide') for q in self.d['cast']], sfx=list(sfx), post=post, **k)

    def back(self):
        return [(0, q, 'show') for q in self.d['cast']]


def drying(id, title, look='ww1_van_phong', gio='sang', can=False, papers=True, typing=False, table=2, **o):
    """The room where the archive hangs up to dry. Table left, window behind, typewriter right."""
    s = S(id, title, 'HC-BG-100', look, 'hall', bg_opts=dict(gio=gio, binh=can, to=papers))
    if table is not None:
        s.prop('HC-PRP-956', 960, 912, z=30, piles=table, seed=int(id[1:]))
    s.amb(PAPERS, -6).amb(ROOM, -9)
    return s


def typist(s, x=1420, go=0., base='sit_table'):
    s.prop('HC-PRP-154', x - 165, 906, z=24, scale=.74, go=go)
    s.prop('HC-PRP-006', x, z=-6, scale=.86)
    return s.put('MIRA', x, -1, base)


def seated(s, key, x, face, **k):
    s.prop('HC-PRP-006', x, z=-6, scale=.86)
    return s.put(key, x, face, 'sit_table', **k)


def cellar(id, title, look='ww1_nha_may', kids=False, gio='dem', **o):
    s = S(id, title, 'HC-BG-102', look, 'room', bg_opts=dict(tre_em=kids, gio=gio))
    s.amb(ROOM, -6)
    return s


def rubble(id, title, look, nam=1950, dao=True):
    s = S(id, title, 'HC-BG-101', look, 'outdoor', bg_opts=dict(nam=nam, dao=dao, bui_=True))
    s.amb(WIND, -8)
    return s


def s1():
    s = drying('S1', 'The candy wrapper', 'ww1_van_phong', table=None)
    s.prop('HC-PRP-102', 960, 916, z=20, chi='mot', mo=1, scale=1.35)
    s.put('HANNA', 520, 1)
    s.put('ROTH', 760, 1)
    s.put('ADAM', 1170, -1)
    s.put('MIRA', 1430, -1)
    s.tell('In December 1950, four people in Warsaw opened a rusty milk can. It was full of papers that had been hidden from the Nazis.', 'WS', at=(960, 620, 1.26), cam=PUSH, sfx=[(.4, LID, -4)])
    s.item([('KE', 'On top lay a candy wrapper. And on it, in the handwriting of a child, somebody had left a message.')], kind='note', sfx=[(.4, PAGE, 0)])
    s.shot('MCU', on='ADAM', lines=[('ADAM', 'Everything in here is true. Except one page. Whoever finds it gets the candy.', dict(wait=.3))], do=[*s.back(), (0, 'ADAM', 'look', (960, 700)), (0, 'ADAM', 'emo', 'HC-MOT-059')])
    s.shot('CU', on='HANNA', lines=[('KE', 'The woman nearest the door knew that handwriting. She did not say so.', dict(wait=.4))], do=[(0, 'HANNA', 'look', (960, 700)), (.3, 'HANNA', 'emo', 'HC-MOT-059'), (3., 'HANNA', 'look', 'cam'), (3., 'HANNA', 'emo', 'HC-MOT-056')], post=.5)
    s.shot('WS', at=(960, 540, 1.06), dur=4.2)
    s.card('ONE PAGE IS A LIE', 'A story of the Second World War', 'S4+.2', 'E-.2')
    s.music(OPEN, -4, fade_in=1.)
    return s.cut('ink')


def s2():
    s = rubble('S2', 'Ten boxes', 'cq_som_mai', nam=1946)
    s.put('ROTH', 760, 1, hidden=False)
    s.put('HANNA', 1060, -1)
    s.tell(['Four years earlier, this was the middle of the city.', 'During the war, the German occupiers had built a wall around part of Warsaw and locked its Jews behind it. A secret group in there had started to collect paper.'], 'WS', at=(960, 560, 1.1), cam=PULL)
    s.tell('Not only diaries. Tram tickets. Candy wrappers. Ration cards. Invitations to concerts. They wanted somebody, one day, to know how people had lived.', 'MS', on='ROTH', do=[(0, 'ROTH', 'look', (900, 860)), (0, 'ROTH', 'emo', 'HC-MOT-060')])
    s.tell('In September 1946, ten metal boxes came out of the ruins. The water had been in them for years. So somebody had to dry the past, one sheet at a time.', 'MS', on='HANNA', do=[(0, 'HANNA', 'look', (900, 860)), (3., 'HANNA', 'gesture', LIFT)], sfx=[(.8, SHOVEL, -4)])
    s.place('Warsaw, 1946')
    s.music(BED, -5)
    return s


def s3():
    s = drying('S3', 'One ride', 'ww1_van_phong', table=2)
    s.put('HANNA', 780, 1, chr='SHEET')
    s.put('ROTH', 1160, -1)
    s.tell('Hanna was twenty-one, and she had the steadiest hands in the building. She could peel two wet pages apart as if she were putting a baby to bed.', 'WS', at=(960, 620, 1.3), do=[(1., 'HANNA', 'gesture', DRY)], cam=PUSH)
    n = len(s.d['shots'])
    s.vfx('HC-VFX-057', 960, 130, z=70, t0=f'S{n}', t1=f'S{n + 1}', w=610, h=560, kho=3.6, chu_giay=(('Tram ticket', 86, 'Regular', '#2b2350'), ('One ride', 104, 'Italic', '#8d2320'), ('No. 0417', 70, 'Regular', '#2b2350')))
    s.shot('AT', at=(960, 440, 1.35), lines=[('ROTH', 'What does it say?', dict(wait=1.2)), ('HANNA', 'It is a tram ticket. For one ride.', dict(wait=1.1))], do=[(0, 'HANNA', 'hide'), (0, 'ROTH', 'hide')])
    s.talk(('ROTH', 'Where to?', dict(emo='HC-MOT-061', to='HANNA', do=s.back())),
           ('HANNA', 'It does not say. The line is gone anyway. So is the street.', dict(emo='HC-MOT-054', to='ROTH')),
           ('ROTH', 'Hang it up. Somebody paid for that.', dict(emo='HC-MOT-051', to='HANNA', wait=.7, post=.8)), wide=None)
    s.music(NOTE, -3)
    return s


def s4():
    s = drying('S4', 'The church with the bells', 'ww1_van_phong', table=None)
    s.put('HANNA', 800, -1, 'sit_table')
    s.prop('HC-PRP-006', 800, z=-6, scale=.86)
    typist(s, 1240, go=1.)
    s.amb(TYPE, -8, 0, 'S1+1.2')
    s.tell('Mira typed the list. She was kind, and curious, and very fast, which is a dangerous mixture.', 'WS', at=(1010, 640, 1.4))
    s.talk(('MIRA', 'Where are you from, Hanna? You never say.', dict(emo='HC-MOT-052', to='HANNA', do=[(1.5, 'HANNA', 'emo', 'HC-MOT-053')])),
           ('HANNA', 'From Lublin. The house next to the church.', dict(emo='HC-MOT-051', to='MIRA', wait=.9)),
           ('MIRA', 'Which church?', dict(emo='HC-MOT-061', to='HANNA')),
           ('HANNA', 'The one with the bells.', dict(emo='HC-MOT-051', to='MIRA', wait=.8, post=.8)),
           ('MIRA', 'Hanna. They all have bells.', dict(emo='HC-MOT-061', to='HANNA', post=.7)), wide=None)
    s.tell('Hanna had an answer for everything. The answers never changed, not by a single word. And wherever she sat, she sat facing the door.', 'MCU', on='HANNA', do=[(.3, 'HANNA', 'look', (100, 500)), (.3, 'HANNA', 'emo', 'HC-MOT-056')])
    s.music(LIGHT, -5, t1='S5')
    return s


def s5():
    s = drying('S5', 'Three squares', 'cq_som_mai', table=3)
    s.put('ROTH', 780, 1)
    s.put('HANNA', 1170, -1)
    s.item([('ROTH', 'A bread card. January 1942.'), ('HANNA', 'Three squares were never cut out.')], kind='ration')
    s.talk(('HANNA', 'Maybe they lost the card.', dict(emo='HC-MOT-056', to='ROTH', do=s.back())),
           ('ROTH', 'Nobody lost a bread card, Hanna.', dict(emo='HC-MOT-054', to='HANNA', wait=.8, post=1.5)), wide=None)
    s.tell('They hung it up next to the tram ticket. That was the work. No heroes, no speeches. A few square inches of somebody.', 'WS', at=(960, 540, 1.06), cam=CRANE_UP, do=[(0, 'ROTH', 'look', (960, 300)), (0, 'HANNA', 'look', (960, 300))])
    s.music(NOTE, -4)
    return s.cut('page')


def s6():
    s = cellar('S6', 'The window', kids=True, gio='ngay')
    s.put('RIVKA', 700, 1)
    s.put('DAVID', 1010, -1)
    s.tell('One of those pages was a school essay. Spring 1941. Lessons were forbidden behind the wall, so they were held in a cellar.', 'WS', at=(940, 560, 1.12))
    s.tell('The teacher was ill that week. A girl called Rivka, fifteen years old, was doing her best.', 'MS', on='RIVKA', do=[(.5, 'RIVKA', 'emo', 'HC-MOT-063')])
    s.talk(('RIVKA', 'Write down what you see from your window.', dict(emo='HC-MOT-051', to='DAVID')),
           ('DAVID', 'Miss Rivka? This is the window. I can see feet.', dict(emo='HC-MOT-061', to='RIVKA', act='HC-MOT-196')),
           ('RIVKA', 'Then write about the feet, David.', dict(emo='HC-MOT-052', to='DAVID', wait=.7)),
           ('DAVID', 'Can I make up a better window?', dict(emo='HC-MOT-240', to='RIVKA')),
           ('RIVKA', 'You can. But if you make something up, get the details right.', dict(emo='HC-MOT-063', to='DAVID')),
           ('DAVID', 'All right. Then it has curtains.', dict(emo='HC-MOT-051', to='RIVKA', wait=.6, act=WRITE, post=.7)), wide=None)
    s.amb(PENCIL, -8).amb(FEET, -14)
    s.place('Behind the wall, 1941')
    return s


def s7():
    s = S('S7', 'The price of a page', 'HC-BG-975', 'cq_ngay_gio', 'outdoor', bg_opts=dict(gio='day'))
    s.put('DAVID', 1180, -1, y=890, hidden=True)
    s.put('RIVKA', 700, 1)
    s.tell('David was eleven, and he had a job. He ran messages for the secret group, and brought them whatever paper he found.', 'WS', at=(940, 640, 1.2), do=[(1.4, 'DAVID', 'show'), (1.5, 'DAVID', 'move', 990, dict(dur=1.6, gait=DASH))], sfx=[(1.5, 'HC-SFX-155', -6)])
    s.talk(('DAVID', 'They pay me to pick up rubbish. Grown men!', dict(emo='HC-MOT-052', to='RIVKA')),
           ('RIVKA', 'It is not rubbish.', dict(emo='HC-MOT-063', to='DAVID')),
           ('DAVID', 'I know that. That is why I am so expensive.', dict(emo='HC-MOT-232', to='RIVKA')),
           ('RIVKA', 'What do you charge?', dict(emo='HC-MOT-061', to='DAVID')),
           ('DAVID', 'One candy for a page.', dict(emo='HC-MOT-063', to='RIVKA')),
           ('RIVKA', 'David, nobody in here has any candy.', dict(emo='HC-MOT-054', to='DAVID')),
           ('DAVID', 'Then they owe me. I write it all down.', dict(emo='HC-MOT-051', to='RIVKA', wait=.6, act='HC-MOT-202', post=.8)), wide=None)
    s.amb(WIND, -9)
    s.music(LIGHT, -4)
    return s


def s8():
    s = cellar('S8', 'Two candies')
    s.prop('HC-PRP-006', 760, z=-6, scale=.86)
    s.prop('HC-PRP-006', 1060, z=-6, scale=.66)
    s.put('RIVKA', 760, 1, 'sit_table')
    s.put('DAVID', 1060, -1, 'sit_table')
    s.item([('KE', 'Rivka did have candy. Two pieces. Her father had gone overseas before the war to make candy for a living, and he had sent her a bag from there.')], 'HC-PRP-958', zoom=2.7, dy=80, y=860)
    s.talk(('RIVKA', 'When he has found a place for us, he will send for me.', dict(emo='tender', to='DAVID', do=s.back())),
           ('DAVID', 'Is there a sea?', dict(emo='HC-MOT-240', to='RIVKA')),
           ('RIVKA', 'There is a sea. And a lighthouse. Come on, we share one.', dict(emo='HC-MOT-052', to='DAVID', act=GIVE)),
           ('DAVID', 'And the other one?', dict(emo='HC-MOT-061', to='RIVKA', wait=.7)),
           ('RIVKA', 'That one is for afterwards.', dict(emo='HC-MOT-053', to='DAVID', wait=.6)),
           ('DAVID', 'Then let me have it. I am very good at keeping things.', dict(emo='HC-MOT-063', to='RIVKA', post=.9)), wide=None)
    s.music(EMPTY, -5)
    return s.cut('match')


def s9():
    s = drying('S9', 'The wrong person', 'med_lang_chieu', gio='chieu', table=None)
    s.put('HANNA', 760, 1)
    typist(s, 1290)
    s.tell('Autumn 1947. A letter came for Hanna, from very far away. She covered the stamp with her thumb.', 'WS', at=(980, 620, 1.34), do=[(1., 'HANNA', 'hold', {'n': 'HC-PRP-002'}), (2.6, 'HANNA', 'emo', 'HC-MOT-234')], sfx=[(4.2, TEAR, 0)])
    s.item([('KE', 'It was not a long letter.')], kind='letter', dur=5.2, dy=170)
    s.talk(('MIRA', 'Love letter?', dict(emo='HC-MOT-240', to='HANNA', do=[*s.back(), (0, 'HANNA', 'emo', 'HC-MOT-235')])),
           ('HANNA', 'No. I wrote to the wrong person.', dict(emo='HC-MOT-053', to='MIRA', wait=1.3, post=1.3, do=[('L0e', 'HANNA', 'gesture', POCKET), ('L0e+1', 'HANNA', 'drop')])), wide=None)
    s.tell('She put it in the pocket of her smock and went back to work. She dried nineteen pages that afternoon.', 'WS', at=(760, 620, 1.5), do=[(.6, 'HANNA', 'face', -1), (1.4, 'HANNA', 'gesture', DRY)])
    s.music(SAD, -5)
    return s


def s10():
    s = drying('S10', 'An invitation', 'cq_som_mai', table=1)
    s.put('HANNA', 800, 1)
    s.put('ROTH', 1160, -1, hold={'n': 'HC-PRP-002'})
    s.tell('Mr Roth never talked about himself. But once, a concert invitation came off the line, and he held it for a very long time.', 'WS', at=(960, 620, 1.3), do=[(.6, 'ROTH', 'gesture', READ), (3., 'HANNA', 'look', 'ROTH')])
    s.shot('MCU', on='ROTH', lines=[('ROTH', 'I was at this one.', dict(wait=.8))], do=[(0, 'ROTH', 'emo', 'HC-MOT-062'), (1.8, 'ROTH', 'look', (700, 300))], post=.9)
    s.music(FOUR, -8, fade_in=2.)
    return s


def s11():
    s = S('S11', 'Applause in gloves', 'HC-BG-079', 'ww1_nha_may', 'hall', bg_opts=dict(khach=True, dem=True))
    s.shot('WS', at=(960, 540, 1.16), cam=PUSH, lines=[('ROTH', 'It was so cold that nobody took off their coat. We clapped with our gloves on. It sounded like birds.', dict(wait=1.2))], sfx=[(5., CLAP, -9)])
    s.shot('WS', at=(960, 470, 1.7), lines=[('HANNA', 'What did they play at the end?', dict(wait=.7)), ('ROTH', 'I have no idea. I only remember that nobody wanted to be the first to stand up.', dict(wait=1.))], post=1.5)
    s.amb(ROOM, -8)
    s.music(FOUR, -1)
    return s


def s12():
    s = rubble('S12', 'It can wait', 'ww1_lan_dem', nam=1946, dao=True)
    s.put('ROTH', 1180, -1)
    s.put('HANNA', 800, 1, hold={'n': 'HC-PRP-157'})
    s.tell('There was a second part of the archive. The few who had survived were sure of it. In 1949 they dug, all through the autumn. They found bricks. Then the money ran out.', 'WS', at=(960, 600, 1.2), sfx=[(1., SHOVEL, -3), (3.4, SHOVEL, -5)])
    s.talk(('ROTH', 'Come home, Hanna. If it is down there, it can wait.', dict(emo='HC-MOT-060', to='HANNA')),
           ('HANNA', 'You go ahead. I will be right behind you.', dict(emo='HC-MOT-051', to='ROTH', post=.4)), wide=None)
    s.tell('She was not right behind him. She dug for another hour, alone, with a coal shovel, until there was no light left.', 'WS', at=(820, 640, 1.4), do=[(0, 'ROTH', 'move', 1900, dict(dur=5., gait=SLOW)), (1.2, 'HANNA', 'base', 'HC-MOT-007')], sfx=[(2., SHOVEL, -2), (4., SHOVEL, -2)])
    s.place('Warsaw, 1949')
    s.music(LOW, -6)
    return s.cut('earth')


def s13():
    s = rubble('S13', 'Milk', 'ww1_ben_cang')
    s.prop('HC-PRP-102', 930, 930, z=14, the='dat', mo=0, sang=0, scale=1.25)
    s.put('ADAM', 520, 1)
    s.crowd(['HC-CHR-010', 'HC-CHR-057', 'HC-CHR-138', 'HC-CHR-093'], 5, 1280, 1720, 846, 862, ['HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=5, s0=.9, s1=.98, dim=.1)
    s.tell('Then, on the first of December 1950, a man called Adam was digging the foundations of a new house. And his digger went clonk.', 'WS', at=(960, 560, 1.12), sfx=[(6.4, 'HC-SFX-063', 0), (6.4, LID, -2)], do=[(6.6, 'ADAM', 'emo', 'HC-MOT-059')])
    s.shot('MS', on='ADAM', lines=[('ADAM', 'Milk?', dict(wait=1.2))], do=[(0, 'ADAM', 'move', 700, dict(dur=1., gait=SNEAK)), (1.1, 'ADAM', 'look', (930, 860))], post=.7)
    s.shot('WS', at=(1130, 640, 1.45), lines=[('CREW', 'Go on, open it!', dict(wait=.3)), ('CREW', 'Maybe it is gold!', dict(wait=.3))], do=[(0, 'ADAM', 'look', (1300, 640))])
    s.shot('MCU', on='ADAM', lines=[('ADAM', 'No. Hands off. Somebody put this away.', dict(wait=.4))], do=[(0, 'ADAM', 'look', (1300, 640)), (0, 'ADAM', 'emo', 'HC-MOT-063')], post=.8)
    s.place('Warsaw, December 1950')
    s.amb(TRUCK, -12, 0, 'S0+6.4')
    s.music(LINK, -4, t0='S1')
    return s


def s14():
    s = drying('S14', 'All they need', 'ww1_van_phong', table=None)
    s.prop('HC-PRP-102', 960, 916, z=20, chi='mot', mo=1, scale=1.35)
    s.put('HANNA', 560, 1)
    s.put('ROTH', 790, 1)
    s.put('ADAM', 1160, -1)
    s.put('MIRA', 1420, -1)
    s.tell('And so we are back at the milk can, and at the four people around it.', 'WS', at=(980, 620, 1.3))
    s.talk(('MIRA', 'Who eats a candy and throws the paper in here?', dict(emo='HC-MOT-061', to='ROTH')),
           ('ADAM', 'A child. It is a game.', dict(emo='HC-MOT-052', to='ROTH')),
           ('ROTH', 'It is a disaster. One false page. That is all they need.', dict(emo='HC-MOT-056', to='ADAM')),
           ('MIRA', 'All who need?', dict(emo='HC-MOT-061', to='ROTH')),
           ('ROTH', 'Everyone who would like to say that none of it ever happened.', dict(emo='HC-MOT-058', to='MIRA', wait=.6, post=1.2)), wide=None, close=('MCU', 'MCU'))
    s.talk(('ROTH', 'We check every page. All of them.', dict(emo='HC-MOT-063', to='HANNA')),
           ('HANNA', 'He was not joking.', dict(emo='HC-MOT-054', to='ROTH', wait=.5)),
           ('ROTH', 'He? You know this child?', dict(emo='HC-MOT-061', to='HANNA', wait=.6)),
           ('HANNA', 'No. I just thought it looked like a boy.', dict(emo='HC-MOT-053', to='ROTH', wait=1., post=.9)), wide=None)
    s.music(LOW, -5, t0='S3')
    return s.cut('page')


def s15():
    s = drying('S15', 'A wall of paper', 'ww3_phong_day', table=7, can=True)
    s.put('ROTH', 530, 1)
    s.put('HANNA', 1390, -1)
    s.put('ADAM', 1840, -1, hidden=True)
    s.tell('They checked dates against weather. They checked prices against bread. They checked whether a street had really had that many houses.', 'WS', at=(960, 590, 1.2), cam=SLIDE, sfx=[(1., PAGE, -2), (3., PAGE, -2), (5., PAGE, -4)])
    s.tell('Adam had only come to deliver two milk cans. He was still there in January, carrying boxes on tiptoe.', 'WS', at=(1340, 620, 1.35), do=[(0, 'ADAM', 'show'), (.3, 'ADAM', 'move', 1640, dict(dur=5., gait=SNEAK)), (6., 'ADAM', 'emo', 'HC-MOT-052')])
    s.talk(('ADAM', 'I found it! I have got the lie!', dict(emo='HC-MOT-240', to='HANNA', do=[(0, 'ADAM', 'hold', {'n': 'HC-PRP-002'})])),
           ('ROTH', 'Not so loud. You will tear something.', dict(emo='HC-MOT-061', to='ADAM', post=.6)), wide=None)
    s.music(BED, -5)
    return s


def s16():
    s = S('S16', 'The map', 'HC-BG-977', 'trung_tinh', 'hall')
    s.shot('WS', at=(960, 540, 1.04), lines=[('ADAM', 'Look at this map. Here is the yard. Here is the wall. And right behind the wall is the sea.', dict(wait=.5))], cam=PUSH)
    s.shot('WS', at=(1380, 480, 1.5), lines=[('ADAM', 'I have dug up half of this town. There is no sea.', dict(wait=.4)), ('HANNA', 'He does not say that there is. He says that he is going.', dict(wait=.9))], post=.9)
    s.shot('WS', at=(700, 640, 1.6), lines=[('ADAM', 'So this one is true?', dict(wait=.6)), ('HANNA', 'Truer than the map you were digging with.', dict(wait=.7))], post=1.2)
    s.amb(WAVES, -9).amb(GULLS, -12)
    s.music(NOTE, -4)
    return s


def s17():
    s = drying('S17', 'The missing day', 'cq_som_mai', table=None, can=True)
    s.prop('HC-PRP-956', 480, 912, z=30, piles=1, seed=4)
    s.put('HANNA', 800, 1)
    typist(s, 1270)
    s.item([('KE', 'In February, Mira came across a calendar, the kind where you tear off a sheet every morning.')], kind='calendar', dy=190)
    s.talk(('MIRA', 'One day is missing. The fourteenth of January.', dict(emo='HC-MOT-061', to='HANNA', do=s.back())),
           ('MIRA', 'And my list has one page with exactly that date. Number six hundred and eleven. Is it over there?', dict(emo='HC-MOT-061', to='HANNA')),
           ('HANNA', 'I have it.', dict(emo='HC-MOT-059', to='MIRA', wait=1., do=[(0, 'HANNA', 'hold', {'n': 'HC-PRP-002'})])),
           ('MIRA', 'What is it?', dict(emo='HC-MOT-061', to='HANNA')),
           ('HANNA', 'Just a form. It is nothing.', dict(emo='HC-MOT-229', to='MIRA', wait=1., do=[('L0e', 'HANNA', 'face', -1)])),
           ('MIRA', 'You have gone white.', dict(emo='HC-MOT-056', to='HANNA', wait=.6)),
           ('HANNA', 'It is the light.', dict(emo='HC-MOT-057', to='MIRA', frame='CU', post=1.)), wide=None)
    s.amb(CLOCK, -6)
    s.music(LOW, -5)
    return s


def s18():
    s = drying('S18', 'Number 611', 'ww1_lan_dem', gio='dem', table=2, can=True)
    s.put('HANNA', 960, 1, hold={'n': 'HC-PRP-002'})
    s.tell('That evening she stayed until everyone had gone. She read number six hundred and eleven under the lamp.', 'WS', at=(960, 560, 1.12), do=[(1., 'HANNA', 'gesture', READ)])
    s.shot('CU', on='HANNA', lines=[('HANNA', 'You and your spelling.', dict(wait=1.4))], do=[(0, 'HANNA', 'emo', 'HC-MOT-235'), (1.2, 'HANNA', 'emo', 'HC-MOT-238')], post=1.6)
    s.tell('In four years, Hanna had never so much as folded the corner of a page. That night she put one in her pocket and took it home.', 'WS', at=(960, 620, 1.35), do=[(1.2, 'HANNA', 'gesture', POCKET), (2.4, 'HANNA', 'drop'), (6., 'HANNA', 'emo', 'HC-MOT-056'), (6.6, 'HANNA', 'move', 180, dict(dur=5., gait=SLOW))], post=1.2)
    s.amb(CLOCK, -8)
    s.music(EMPTY, -4)
    return s.cut('lights')


def s19():
    s = drying('S19', 'Roast goose', 'ww1_van_phong', table=2, can=True)
    s.put('ROTH', 770, 1)
    s.put('MIRA', 1420, -1)
    s.put('HANNA', 1090, -1)
    s.item([('MIRA', 'Mr Roth! I have it! Here is our liar!')], kind='menu', sfx=[(.2, PAGE, 0)])
    s.talk(('ROTH', 'Roast goose. Real coffee. In the winter of 1942, behind the wall?', dict(emo='HC-MOT-061', to='MIRA', do=s.back())),
           ('MIRA', 'There was not even a pigeon. It is made up, every word.', dict(emo='HC-MOT-063', to='ROTH')),
           ('ROTH', 'Then we have found it. Thank God.', dict(emo='HC-MOT-234', to='MIRA', wait=.7)), wide=None)
    s.tell('He took out a red stamp. He had ordered it specially. It said: false.', 'MS', on='ROTH', do=[(.4, 'ROTH', 'hold', {'n': ('HC-PRP-954', dict(size=.34))}), (0, 'HANNA', 'emo', 'HC-MOT-057')])
    s.shot('CU', on='HANNA', dur=2.6, do=[(0, 'HANNA', 'look', (900, 700)), (0, 'HANNA', 'emo', 'HC-MOT-057'), (1.6, 'HANNA', 'emo', 'HC-MOT-063')], sfx=[(2.4, STAMP, 0)], post=0.)
    s.item([('KE', 'It came down on a white glove. She had put her hand in between.')], 'HC-PRP-954', glove=True, zoom=3., scale=1.5, dy=130, y=860)
    s.talk(('HANNA', 'Not this one. This one is true.', dict(emo='HC-MOT-063', to='ROTH', do=s.back())),
           ('ROTH', 'Roast goose, Hanna?', dict(emo='HC-MOT-061', to='HANNA')),
           ('HANNA', 'You write a menu when you are hungry. They sat down to this dinner every single night. Out loud. With apples.', dict(emo='HC-MOT-054', to='ROTH', wait=.5, post=1.2)),
           ('MIRA', 'Then which page is the lie?', dict(emo='HC-MOT-056', to='HANNA', wait=.4)),
           ('HANNA', 'Mine.', dict(emo='HC-MOT-055', to='MIRA', frame='CU', wait=1.6, post=1.5)), wide=None, every=9)
    s.music(LOW, -4, t1='S5')
    return s


def s20():
    s = drying('S20', 'Rivka Silber', 'ww1_van_phong', table=1, can=True)
    s.put('ROTH', 760, 1)
    s.put('HANNA', 1110, -1)
    typist(s, 1500)
    s.item([('KE', 'It was a death certificate, written by hand. Rivka Silber. Seventeen years old. Cause of death: fever, with two v\'s. Witness: David, thirteen.')], kind='certificate', sfx=[(.2, PAGE, 0)], cam=PUSH)
    s.talk(('MIRA', 'Poor girl. But what is wrong with it?', dict(emo='HC-MOT-054', to='HANNA', do=s.back())),
           ('HANNA', 'I am not dead.', dict(emo='HC-MOT-055', to='MIRA', frame='CU', wait=1.4, post=2.)), wide=None)
    s.shot('WS', at=(1080, 600, 1.25), lines=[('KE', 'For the first time in four years, the typewriter had nothing to say.', dict(wait=.6))], do=[(0, 'MIRA', 'emo', 'HC-MOT-201'), (0, 'ROTH', 'emo', 'HC-MOT-059')])
    s.talk(('HANNA', 'My name is Rivka Silber. Hanna was a piece of paper that somebody bought for me.', dict(emo='HC-MOT-063', to='ROTH')),
           ('ROTH', 'Can you prove that?', dict(emo='HC-MOT-051', to='HANNA', wait=1.)),
           ('HANNA', 'I am the proof.', dict(emo='HC-MOT-063', to='ROTH', wait=.6)),
           ('ROTH', 'Good. I only asked out of habit. Sit down, my dear. Sit down.', dict(emo='tender', to='HANNA', wait=.8, post=1.2)), wide=None, every=9)
    s.music(NOTE, -4, t0='S2')
    return s


def s21():
    s = cellar('S21', 'One V', 'ww1_lan_dem')
    s.prop('HC-PRP-006', 740, z=-6, scale=.86)
    s.prop('HC-PRP-006', 1080, z=-6, scale=.66)
    s.prop('HC-PRP-955', 850, 916, z=22)
    s.put('RIVKA', 740, 1, 'sit_table', chr='CUT')
    s.put('DAVID', 1080, -1, 'HC-MOT-006')
    s.tell('January the fourteenth, 1943. That night Rivka was going to leave, with a new name and without her braids. David had come to see to the paperwork.', 'WS', at=(930, 600, 1.25), do=[(.4, 'DAVID', 'gesture', WRITE)], sfx=[(.4, SCISSORS, -2)])
    s.talk(('DAVID', 'Has fever got one V or two?', dict(emo='HC-MOT-061', to='RIVKA')),
           ('RIVKA', 'One. What are you writing?', dict(emo='HC-MOT-061', to='DAVID')),
           ('DAVID', 'You are dead.', dict(emo='HC-MOT-051', to='RIVKA', wait=.6, post=.8)),
           ('RIVKA', 'Am I?', dict(emo='HC-MOT-059', to='DAVID')),
           ('DAVID', 'Since this morning. If you are dead, nobody will count you and find one missing. Nobody will go looking.', dict(emo='HC-MOT-063', to='RIVKA')),
           ('DAVID', 'If you make something up, get the details right. You taught me that.', dict(emo='HC-MOT-232', to='RIVKA', wait=.4)),
           ('RIVKA', 'And you, David?', dict(emo='HC-MOT-056', to='DAVID', wait=1.)),
           ('DAVID', 'Me? I am small. I can get through anything.', dict(emo='HC-MOT-052', to='RIVKA', post=1.4)), wide=None, every=6)
    s.amb(PENCIL, -9)
    s.music(EMPTY, -5)
    return s.cut('snow')


def s22():
    s = S('S22', 'Whistling', 'HC-BG-975', 'cq_dem_vay', 'outdoor', bg_opts=dict(gio='night', snow=True))
    s.put('RIVKA', 820, 1, chr='CUT')
    s.put('DAVID', 620, 1)
    s.tell('He stood under the lamp and whistled until she was through, so that she could hear how far away she was.', 'WS', at=(900, 620, 1.2), do=[(.6, 'RIVKA', 'move', 1170, dict(dur=5., gait=SNEAK)), (1., 'RIVKA', 'look', 'DAVID'), (5.8, 'RIVKA', 'hide'), (2., 'DAVID', 'emo', 'HC-MOT-052')], sfx=[(1., SNOW, -3)], post=1.2)
    s.tell('Then he sat down in the snow, took out his pencil, and wrote the whole thing again. A second copy. Rivka never knew about that one.', 'MS', on='DAVID', do=[(.6, 'DAVID', 'base', 'HC-MOT-009'), (1.6, 'DAVID', 'gesture', WRITE), (1.6, 'DAVID', 'emo', 'HC-MOT-063')], sfx=[(2.4, PENCIL, -4)], post=1.)
    s.amb(WIND, -10)
    s.music(EMPTY, -5)
    return s


def s23():
    s = drying('S23', 'The bottom of the can', 'ww1_lan_dem', gio='dem', table=None)
    s.prop('HC-PRP-102', 980, 916, z=20, chi='mot', mo=1, sang=0, giay=0, scale=1.35, do=.0, t0=0, t1='S1')
    s.prop('HC-PRP-102', 980, 916, z=20, chi='mot', mo=1, sang=0, giay=0, scale=1.35, do=.8, t0='S1')
    s.put('HANNA', 700, 1)
    s.put('ADAM', 1240, -1)
    s.tell('Everyone went home. Adam did not. He had been thinking about the second half of that message.', 'WS', at=(980, 610, 1.3))
    s.shot('MS', on=['ADAM', 'HANNA'], lines=[('ADAM', 'Whoever finds it gets the candy. And a boy like that pays his debts.', dict(wait=.6))], do=[(0, 'ADAM', 'look', (980, 860)), (0, 'ADAM', 'emo', 'HC-MOT-063')], sfx=[(.2, LID, -2), (4.6, COIN, 0)])
    s.item([('KE', 'It had been under a double layer of newspaper, at the very bottom.')], 'HC-PRP-958', wrapper=False, zoom=3., dy=60, y=860)
    s.talk(('ADAM', 'You found the lie. So this is yours.', dict(emo='tender', to='HANNA', act=GIVE, do=s.back())),
           ('HANNA', 'He has kept it since 1941.', dict(emo='HC-MOT-238', to='ADAM', wait=1.)),
           ('ADAM', 'Where is he now?', dict(emo='HC-MOT-056', to='HANNA', wait=.7)),
           ('HANNA', 'He said that he could get through anything.', dict(emo='HC-MOT-055', to='ADAM', frame='CU', wait=1.6, post=2.2)), wide=None, every=9)
    s.music(NOTE, -5, t0='S2')
    return s


def s24():
    s = drying('S24', 'The next number', 'cq_som_mai', table=1, can=True)
    s.put('HANNA', 800, 1)
    s.put('ROTH', 1180, -1)
    s.tell('She went through the whole archive once more, looking for a page about David. There was none. There had been nobody left to write it. So she did.', 'WS', at=(960, 610, 1.28), do=[(2., 'HANNA', 'gesture', WRITE)], sfx=[(3., PEN, 0)])
    s.item([('HANNA', 'David. Thirteen years old. Occupation: keeping things.')], kind='david', dy=170, post=1.3)
    s.talk(('ROTH', 'Which number does it get?', dict(emo='HC-MOT-054', to='HANNA', do=s.back())),
           ('HANNA', 'The next one.', dict(emo='HC-MOT-051', to='ROTH', wait=.8, post=1.2)), wide=None)
    return s


def s25():
    s = drying('S25', 'Spelling mistakes', 'med_lang_chieu', gio='chieu', table=1, can=True)
    s.put('HANNA', 800, 1)
    s.put('ADAM', 1190, -1)
    s.talk(('ADAM', 'Does anyone out there know that you are alive?', dict(emo='HC-MOT-061', to='HANNA')),
           ('HANNA', 'I wrote to my father once, in Montevideo. He makes candy there. He told me never to write again.', dict(emo='HC-MOT-054', to='ADAM', do=[(1., 'HANNA', 'hold', {'n': 'HC-PRP-002'})])),
           ('ADAM', 'What kind of father does that?', dict(emo='HC-MOT-058', to='HANNA')),
           ('HANNA', 'I have been asking myself that for four years.', dict(emo='HC-MOT-053', to='ADAM', wait=.6, post=1.)), wide='MS')
    s.item([('KE', 'This time she did not write that she was his daughter. She copied out number six hundred and eleven, and corrected it, like a teacher.')], kind='certificate', marks=4, sfx=[(1., PEN, 0)], cam=PUSH, zoom=2.2)
    s.shot('MCU', on='HANNA', lines=[('HANNA', 'One V. Date, wrong. Cause, also wrong. Name, correct.', dict(wait=.4))], do=[*s.back(), (0, 'HANNA', 'drop'), (0, 'HANNA', 'look', (900, 800)), (0, 'HANNA', 'emo', 'HC-MOT-063')], post=.6)
    s.talk(('ADAM', 'And you are putting the candy in? What if he eats it?', dict(emo='HC-MOT-059', to='HANNA')),
           ('HANNA', 'He made it, Adam. He will not eat it. He will look at it.', dict(emo='tender', to='ADAM', wait=.5, post=.8)), wide=None)
    s.music(BED, -5)
    return s.cut('letter')


def s26():
    s = S('S26', 'The candy maker', 'HC-BG-976', 'med_lang_chieu', 'store')
    s.put('PAPA', 1010, -1)
    s.tell('Montevideo, May 1951. A candy maker opened an envelope. Then he went to the drawer under the counter, and took out a page he already had.', 'WS', at=(900, 560, 1.12), do=[(1.2, 'PAPA', 'hold', {'n': 'HC-PRP-002'}), (5., 'PAPA', 'emo', 'HC-MOT-059'), (5.6, 'PAPA', 'move', 720, dict(dur=2.4, gait=WALK))], sfx=[(1., TEAR, -2)])
    s.item([('KE', 'It was the same page. The same date. The same fever, with two v\'s. It had reached him in 1943, through three countries, with one line added at the end.')], kind='certificate', post=.8)
    s.shot('CU', on='PAPA', lines=[('DAVID', 'Dear Mr Silber. She was not in any pain. I was with her.', dict(wait=1.))], do=[*s.back(), (0, 'PAPA', 'look', (600, 800)), (0, 'PAPA', 'emo', 'HC-MOT-055')], post=1.8)
    s.tell('David had thought that a father ought to be told. He was thirteen, it was snowing, and he was in a hurry. He forgot to say that it was a lie.', 'WS', at=(840, 600, 1.35), do=[(0, 'PAPA', 'drop'), (0, 'PAPA', 'gesture', 'HC-MOT-216')], post=1.2)
    s.shot('MCU', on='PAPA', lines=[('PAPA', 'Eight years I have been selling these. I have not been able to eat a single one.', dict(wait=.8)), ('PAPA', 'Name, correct.', dict(wait=1.6))], do=[(0, 'PAPA', 'look', 'cam'), (0, 'PAPA', 'emo', 'HC-MOT-054'), ('L1', 'PAPA', 'emo', 'HC-MOT-238')], post=2.)
    s.place('Montevideo, 1951')
    s.amb(WAVES, -9).amb(GULLS, -9).amb(BOIL, -12)
    s.music(FOUR, -4, t0='S1')
    return s.cut('wave')


def s27():
    s = drying('S27', 'Every wrapper', 'med_lang_chieu', gio='chieu', table=0, can=True)
    s.prop('HC-PRP-953', 960, 762, z=34, scale=.52)
    s.prop('HC-PRP-957', 960, 760, z=-20, t0='S1')
    s.put('MIRA', 540, 1)
    s.put('HANNA', 780, 1)
    s.put('ROTH', 1160, -1)
    s.put('ADAM', 1410, -1)
    s.tell('That summer a tin arrived. It was full of candy, and inside every wrapper there was a line of writing. Eight years of things a man had wanted to say.', 'WS', at=(960, 610, 1.24), do=[(3., 'HANNA', 'emo', 'HC-MOT-059')])
    s.shot('MCU', on='HANNA', lines=[('PAPA', 'She was not in any pain. I read that line every evening. It helped.', dict(wait=.8))], do=[(0, 'HANNA', 'hold', {'n': 'HC-PRP-999'}), (0, 'HANNA', 'look', (900, 760)), (.6, 'HANNA', 'emo', 'HC-MOT-238')], post=.8)
    s.shot('MS', on=['ROTH', 'ADAM'], lines=[('PAPA', 'I called you a stranger. I have never been so happy to be wrong.', dict(wait=.4))], do=[(0, 'ROTH', 'look', 'HANNA'), (0, 'ADAM', 'look', 'HANNA'), (0, 'ROTH', 'emo', 'HC-MOT-062'), (0, 'ADAM', 'emo', 'HC-MOT-062')], post=.6)
    s.shot('MCU', on='HANNA', lines=[('PAPA', 'And this boy who wrote to me. He wrote well. Where is he? I should like to pay him.', dict(wait=.4))], do=[(3., 'HANNA', 'emo', 'HC-MOT-055')], post=1.2)
    s.shot('CU', on='HANNA', lines=[('HANNA', 'He is very expensive, Papa.', dict(wait=.8))], do=[(0, 'HANNA', 'emo', 'HC-MOT-238'), (0, 'HANNA', 'look', 'cam')], post=2.)
    s.music(SAD, -6, t1='S1')
    return s


def s28():
    s = rubble('S28', 'One page', 'med_lang_chieu', dao=False)
    s.put('HANNA', 860, 1)
    s.put('ADAM', 1190, -1)
    s.tell(['By autumn there were new houses where the wall had been. The real archive had a third part. It has never been found.', 'Of the people who had collected it, only three lived to see the peace.'], 'WS', at=(960, 550, 1.08), cam=PULL, sfx=[(1., HAMMER, -12)])
    s.tell('Before the concrete went in, Hanna pushed a candy wrapper down between two bricks.', 'MS', on='HANNA', do=[(.4, 'HANNA', 'base', 'HC-MOT-007'), (.6, 'HANNA', 'hold', {'n': 'HC-PRP-999'}), (4., 'HANNA', 'drop'), (4.6, 'HANNA', 'base', 'HC-MOT-016')])
    s.talk(('ADAM', 'What did you write on it?', dict(emo='HC-MOT-061', to='HANNA')),
           ('HANNA', 'Everything in here is true.', dict(emo='HC-MOT-051', to='ADAM', wait=.5)),
           ('ADAM', 'Except one page?', dict(emo='HC-MOT-052', to='HANNA', wait=.6)),
           ('HANNA', 'That one stays with me. I am very good at keeping things.', dict(emo='HC-MOT-238', to='ADAM', wait=.9, post=1.4)), wide=None)
    return s


def s29():
    s = S('S29', 'Behind the wall', 'HC-BG-977', 'trung_tinh', 'hall')
    s.shot('WS', at=(960, 540, 1.04), cam=PUSH, dur=8.4)
    s.text('THE END', 'E-6', 'E', y=890, size=96, spacing=8, plate=.8)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(WAVES, -8).amb(GULLS, -10)
    return s


def film():
    return make('WW2-08', 'One Page Is a Lie', [globals()[f's{n}']() for n in range(1, 30)], voices=V,
                names=dict(ROTH='Mr Roth', PAPA='The candy maker', CREW='Worker'),
                score=[dict(id=END, t0='S27', t1='S29e', gain=-1, fade_in=2., fade_out=3.)],
                chapters=[('The candy wrapper', 'S1'), ('Ten boxes', 'S2'), ('The window', 'S6'), ('The price of a page', 'S7'), ('Milk', 'S13'), ('The map', 'S16'), ('Number 611', 'S17'), ('Roast goose', 'S19'), ('Montevideo', 'S25'), ('Between two bricks', 'S28')])


THUMB = dict(scene='S18', at=9.8, text='1 PAGE|IS A LIE', side='right', zoom=1.12, dx=-60, dy=0)
SEO = dict(
    title='They Hid Everything From the Nazis. One Page Was a Lie. Warsaw, 1950',
    alt_titles=['A Child Left a Message in the Warsaw Archive | Animated WW2 Story', 'Whoever Finds the Lie Gets the Candy (Warsaw, 1950)'],
    description="""Warsaw, December 1950. Builders hit two rusty milk cans in the rubble. They are full of papers that were hidden from the Nazis during the war. On top lies a candy wrapper with a message in the handwriting of a child: everything in here is true, except one page. Whoever finds it gets the candy.

One false page could make the whole archive look like a lie. So four people check every tram ticket, every bread card and every school essay. One of them knows the handwriting, and says nothing.

One Page Is a Lie is an animated short film. Hanna, David, Mr Roth, Adam, Mira, the wrapper and the letters are fictional. The history behind them is real: in the Warsaw ghetto a secret group collected diaries, but also tram tickets, candy wrappers and ration cards, so that people would know how others had lived. Ten metal boxes were recovered in September 1946. On December 1, 1950, builders found two milk cans with the second part. The third part has never been found, and only three members of the group survived the war.

A quiet film with a dry sense of humour. No battle scenes, no blood.

New animated history stories on this channel.""",
    keywords=['warsaw ghetto archive', 'oneg shabbat archive', 'ringelblum archive', 'warsaw 1950', 'milk cans warsaw', 'holocaust history', 'ww2 story', 'world war 2 animation', 'animated short film', 'stickman animation', 'untold history', 'animated history', 'story with a twist', 'hidden archive'],
    hashtags=['#WW2', '#Warsaw', '#AnimatedShortFilm', '#History'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='Which page did you suspect first?')
