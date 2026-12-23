"""WW2-07 The Short Column: Piraeus, October 1941 to February 1942. A clerk counts, a porter carries, and each believes the other understands nothing."""
import math
import re

from ...assets.bg import batch_06 as kb
from ...assets.chr import batch_05 as chr5
from ...core.registry import asset
from ..kit import CRANE_UP, PUSH, Sc, film as make


@asset('HC-BG-973', 'A poor room above the harbour of Piraeus: whitewashed walls, small hearth, window on the masts', era='WW2', basis='generic working-class room in a Greek port, early 1940s: limewashed plaster, beams, corner hearth, stone sink, wooden shutters; no signs, no icons', look='ww1_lan_dem')
def harbour_room(b, gio='night', lua=1., rain=False, shadow=0.):
    """Hearth right, window in the middle, door left. gio: 'day' | 'night'. lua: 0..1 fire. shadow: 0..1 shadow of a tree with fruit on the wall."""
    b.floor = 896
    b.mark('door', 330, 896)
    b.mark('table', 960, 896)
    b.mark('hearth', 1400, 896)
    night = gio == 'night'
    wall = '#b5a894' if night else '#cfc8b8'

    def back(g):
        kb.fill(g, kb.R(-500, -300, 2920, 1160), [kb.shade(wall, .05), kb.shade(wall, -.14)])
        r = g.rng('plaster')
        for i in range(46):
            x, y = r.uniform(-300, 2200), r.uniform(40, 800)
            kb.E(g, x, y, r.uniform(40, 150), r.uniform(14, 46), kb.shade(wall, r.uniform(-.10, .10)), .30)
        for i in range(8):                                               # beams
            kb.B(g, -300 + i * 330, -40, 74, 120, kb.shade('#5d4636', -.15 if night else .08), k=.25)
        kb.B(g, -500, 66, 2920, 30, kb.shade('#4d392c', -.1 if night else .1), k=.3)
        # door
        kb.B(g, 214, 330, 232, 530, '#4a3629', k=.2)
        kb.B(g, 232, 348, 196, 512, '#6f5240', k=.25)
        for i in range(1, 4):
            g.line([(232 + i * 49, 350), (232 + i * 49, 858)], 3, '#3a2a20', .8)
        for y in (440, 700):
            kb.B(g, 236, y, 188, 18, '#4a3629', k=.2)
        kb.E(g, 404, 610, 9, 9, '#c9a45a')
        # window with shutters
        X, Y, W, H = 800, 260, 300, 250
        kb.B(g, X - 22, Y - 22, W + 44, H + 44, '#5f7f8a' if not night else '#3f5a6a', k=.15)
        kb.fill(g, kb.R(X, Y, W, H), ['#141d40', '#2c3a68'] if night else ['#a9b6be', '#d6d9d4'])
        kb.fill(g, kb.R(X, Y + 176, W, H - 176), ['#1c2a52', '#101a3a'] if night else ['#8398a2', '#6f8490'])
        m = '#0c1330' if night else '#5a666e'
        for x, h in ((X + 60, 150), (X + 120, 116), (X + 226, 164)):
            g.line([(x, Y + 182), (x, Y + 182 - h)], 5, m)
            g.line([(x - 26, Y + 182 - h * .7), (x + 26, Y + 182 - h * .66)], 3.4, m)
            g.line([(x, Y + 182 - h), (x + 40, Y + 180)], 1.8, m)
            kb.fill(g, kb.S([(x - 40, Y + 176), (x + 42, Y + 172), (x + 30, Y + 192), (x - 30, Y + 192)]), m)
        if night:
            kb.E(g, X + 250, Y + 46, 15, 15, '#f1ecd2')
        if rain:
            kb.giot(g, X + 6, X + W - 6, Y + 6, Y + H - 6, 22)
        for q in ([(X + W / 2, Y), (X + W / 2, Y + H)], [(X, Y + H / 2), (X + W, Y + H / 2)]):
            g.line(q, 9, '#5f7f8a' if not night else '#3f5a6a')
        for sx in (X - 132, X + W + 28):
            c = '#4a7a8c' if not night else '#33526a'
            kb.B(g, sx, Y - 14, 104, H + 28, c, k=.2)
            for i in range(9):
                g.line([(sx + 12, Y + 12 + i * 28), (sx + 92, Y + 12 + i * 28)], 5, kb.shade(c, -.25))
        kb.B(g, X - 40, Y + H + 20, W + 80, 24, kb.shade(wall, .16), k=.2)
        # shelf with a jar and two plates
        kb.B(g, 540, 470, 180, 14, '#5d4636', k=.2)
        kb.chum(g, 582, 470, 70, '#a5654a')
        for i, x in enumerate((640, 684)):
            kb.E(g, x, 446, 25, 25, '#d9d2c0' if not night else '#a5a3a5')
            kb.E(g, x, 446, 15, 15, '#b8b8b0' if not night else '#8a8a92')
        # corner hearth
        kb.fill(g, kb.L([(1360, 860), (1360, 560), (1420, 500), (1470, 100), (1720, 100), (1770, 500), (1830, 560), (1830, 860)]), [kb.shade(wall, .16), kb.shade(wall, -.02)])
        kb.B(g, 1340, 548, 510, 26, '#5d4636', k=.25)
        kb.fill(g, kb.S([(1450, 860), (1450, 700), (1500, 640), (1595, 620), (1690, 640), (1740, 700), (1740, 860)]), ['#1c1412', '#2c1c16'])
        kb.cui(g, 1595, 852, 190)
        if lua:
            kb.ngon_lua(g, 1595, 846, 150 * lua, 1.)
        if shadow:                                                       # the tree they are waiting for
            k, a = '#3a2c2e', .34 * shadow
            g.line([(560, 850), (570, 640), (520, 470), (450, 360)], 26, k, a)
            for q in ([(566, 640), (650, 480), (760, 380)], [(530, 500), (600, 360), (640, 250)], [(500, 440), (400, 420), (330, 330)]):
                g.line(q, 14, k, a)
            rr = g.rng('leaves')
            for i in range(120):
                an, d = rr.uniform(0, 6.28), rr.uniform(0, 1) ** .6
                kb.E(g, 560 + 330 * d * math.cos(an), 320 + 190 * d * math.sin(an), 26, 11, k, a * .75, rot=rr.uniform(0, 180))
            for x, y in ((390, 420), (520, 300), (640, 430), (760, 330), (700, 230), (460, 230)):
                kb.E(g, x, y, 25, 25, k, min(1., a * 1.5))

    def floor(g):
        c = '#6f6258' if not night else '#6a5a50'
        kb.fill(g, kb.R(-500, 850, 2920, 560), [kb.shade(c, .06), kb.shade(c, -.22)])
        for i in range(7):
            y = 866 + i * i * 5 + i * 14
            g.line([(-500, y), (2420, y)], 2.4, kb.shade(c, -.32), .5)
        for i in range(-9, 26):
            g.line([(960 + (i - 8) * 96, 850), (960 + (i - 8) * 176, 1200)], 2.2, kb.shade(c, -.32), .42)
        kb.fade_top(g, 850, 864)

    def light(g):
        if lua:
            kb.warm(g, 1595, 790, 900 * lua, '#ff9a4a', .50)
            kb.warm(g, 940, 700, 620, '#ffb060', .34 if night else .10)
        kb.falloff(g, 1300 if lua else 960, 760, 1500, '#2a1c20' if night else '#3a3430', .26 if night else .20, .4, .5)

    b.layer(.86, back)
    b.layer(1., floor)
    b.layer(1.04, light)


@asset('HC-BG-974', 'An olive grove in Crete with a donkey, thought of on a dark quay', era='WW2', basis='generic Cretan olive terraces', look='med_lang_chieu')
def crete(b, donkey=True):
    """One old olive tree left, dry stone terraces, mountains, a donkey looking at the viewer."""
    b.floor = 896

    def sky(g):
        kb.nen_troi(g, ['#f0b98a', '#f7d9a8', '#fbeccb'])
        kb.mat_troi(g, 1450, 330, 60)
        kb.nui(g, 640, 300, '#b59aa0', 'c1', .0036)
        kb.nui(g, 700, 190, '#a08a7a', 'c2', .0050)

    def terraces(g):
        for i, (y, c) in enumerate(((700, '#b9a56a'), (770, '#c2ab68'), (836, '#c9b070'))):
            kb.fill(g, kb.R(-500, y, 2920, 200), [c, kb.shade(c, -.12)])
            kb.da_tang(g, -500, 2420, y, y + 26, 26, '#b8ab96', f't{i}')
            for j in range(9):
                x = -160 + j * 270 + i * 90
                if 380 < x < 900 and i == 2:
                    continue
                s = .5 + i * .18
                g.line([(x, y), (x + 6, y - 60 * s)], 16 * s, '#6d5a4a')
                kb.E(g, x + 4, y - 104 * s, 82 * s, 54 * s, '#7f9270', .95)
                kb.E(g, x - 16, y - 122 * s, 50 * s, 32 * s, '#9aab88', .8)

    def tree(g):
        kb.fill(g, kb.R(-500, 860, 2920, 560), ['#cdb475', '#b2965a'])
        kb.fade_top(g, 850, 868)

    def olive(g):
        kb.fill(g, kb.S([(520, 900), (560, 780), (530, 660), (470, 560), (520, 540), (590, 620), (640, 520), (690, 530), (660, 650), (690, 780), (740, 900)]), ['#8a7258', '#5f4c3c'])
        for i in range(5):
            g.curve([(566 + i * 24, 890), (590 + i * 16, 760), (572 + i * 20, 640)], 3, '#4a3a2e', .6)
        r = g.rng('olive')
        for i in range(210):
            a, d = r.uniform(0, 6.28), r.uniform(0, 1) ** .55
            kb.E(g, 590 + 370 * d * math.cos(a), 400 + 200 * d * math.sin(a), 38, 13, kb.shade('#7f9270', r.uniform(-.25, .25)), .92, rot=r.uniform(0, 180))
        for i in range(34):
            a, d = r.uniform(0, 6.28), r.uniform(.2, 1)
            kb.E(g, 590 + 340 * d * math.cos(a), 410 + 180 * d * math.sin(a), 8, 10, '#4a4456')
        if donkey:
            c, k = '#9a8f8a', '#3a3230'
            x, y = 1200, 900
            kb.contact(g, x, y, 170, 14, .3)
            for dx in (-96, -64, 62, 92):
                kb.B(g, x + dx, y - 120, 22, 120, kb.shade(c, -.12 if dx in (-64, 62) else 0), r=6)
                kb.B(g, x + dx - 1, y - 14, 25, 14, k, r=3)
            g.poly([(x - 130, y - 210), (x - 60, y - 236), (x + 60, y - 226), (x + 122, y - 240), (x + 128, y - 130), (x + 40, y - 96), (x - 70, y - 98), (x - 134, y - 130)], c, width=3)
            g.line([(x - 128, y - 200), (x - 156, y - 120)], 7, c)
            kb.E(g, x - 158, y - 108, 9, 18, k)
            g.poly([(x + 70, y - 226), (x + 118, y - 306), (x + 176, y - 290), (x + 168, y - 210), (x + 126, y - 140)], c, width=3)
            for i in range(7):
                g.line([(x + 78 + i * 8, y - 236 - i * 13), (x + 66 + i * 8, y - 250 - i * 13)], 6, k)
            for ex, t in ((122, -26), (170, 12)):
                g.poly([(x + ex - 12, y - 330), (x + ex + t - 6, y - 414), (x + ex + t + 9, y - 412), (x + ex + 14, y - 334)], c, width=3)
            g.poly([(x + 104, y - 338), (x + 184, y - 342), (x + 196, y - 290), (x + 194, y - 214), (x + 172, y - 190), (x + 138, y - 190), (x + 120, y - 212), (x + 106, y - 288)], c, width=3)
            kb.E(g, x + 157, y - 212, 36, 26, '#d9d0c4')
            for ex in (143, 171):
                kb.E(g, x + ex, y - 218, 4, 7, k)
            for ex in (128, 176):
                kb.E(g, x + ex, y - 296, 11, 12, '#f7f2e6')
                kb.E(g, x + ex, y - 294, 6, 7, k)
                g.line([(x + ex - 14, y - 306), (x + ex + 13, y - 304)], 5, k)
            g.line([(x + 142, y - 200), (x + 172, y - 200)], 3, k)

    b.layer(.06, sky)
    b.layer(.6, terraces)
    b.layer(1., tree)
    b.layer(1., olive)


def _coat(g, x, y, s=1., full=0, show=()):
    """A wide grey coat hanging from (x, y). show: what sticks out of the pockets."""
    c, d, l = '#8d9096', '#6c7078', '#a9acb2'
    P = lambda q: [(x + a * s, y + b * s) for a, b in q]
    g.poly(P([(-30, 6), (30, 6), (62, 30), (56, 130), (84, 300), (-84, 300), (-56, 130), (-62, 30)]), c, width=2.8, smooth=False)
    g.poly(P([(-60, 28), (-84, 60), (-92, 210), (-64, 216), (-50, 100)]), d, width=2.8, smooth=False)
    g.poly(P([(60, 28), (84, 60), (92, 210), (64, 216), (50, 100)]), d, width=2.8, smooth=False)
    g.poly(P([(-30, 6), (0, 76), (30, 6), (12, -4), (-12, -4)]), '#4a4c54', width=2.4, smooth=False)
    g.poly(P([(-30, 6), (-46, 46), (0, 100), (-4, 76)]), l, width=2.2, smooth=False)
    g.poly(P([(30, 6), (46, 46), (0, 100), (4, 76)]), l, width=2.2, smooth=False)
    g.line(P([(0, 100), (2, 298)]), 2.4 * s, d)
    for v in (126, 166):
        g.ellipse(x + 10 * s, y + v * s, 5 * s, 5 * s, '#4a4c54')
    for sx in (-44, 46):
        n = 26 if full else 20
        for i, q in enumerate(show):
            if (i % 2 == 0) == (sx < 0):
                q_x, q_y = x + (sx - 9 + (i // 2) * 17) * s, y + (188 - (i // 2) * 5) * s
                if q == 'potato':
                    g.ellipse(q_x, q_y, 14 * s, 11 * s, '#c9a468', width=2)
                else:
                    g.ellipse(q_x, q_y, 13 * s, 12 * s, '#c9803f', width=2)
                    g.line([(q_x, q_y - 11 * s), (q_x + 5 * s, q_y - 25 * s)], 3 * s, '#7f9a5a')
        g.poly(P([(sx - n, 190), (sx + n, 190), (sx + n + (3 if full else 0), 240), (sx, 250 + 6 * full), (sx - n - (3 if full else 0), 240)]), l, width=2.4, smooth=False)
        g.poly(P([(sx - n - 2, 186), (sx + n + 2, 186), (sx + n, 202), (sx - n, 202)]), d, width=2, smooth=False)


@asset('HC-PRP-977', 'A wide grey coat on a nail in a wooden post', era='WW2', basis='the coat of HC-CHR-125', w=200, h=480)
def coat_post(g, coat=1, full=0, show=()):
    """Origin at the foot of the post. coat=0: the bare nail."""
    g.poly([(-17, 0), (-15, -462), (15, -462), (17, 0)], '#7a5d45', width=2.8, smooth=False)
    g.line([(-5, -20), (-3, -440)], 2, '#5a4333')
    g.poly([(-15, -462), (0, -480), (15, -462)], '#8d6e54', width=2.6, smooth=False)
    if coat:
        _coat(g, 0, -418, 1., full, show)
    g.line([(0, -418), (0, -432)], 7, '#33302e')


@asset('HC-PRP-978', 'A wide grey coat laid over a table, seen from above', era='WW2', basis='the coat of HC-CHR-125', w=300, h=420)
def coat_flat(g, show=()):
    _coat(g, 0, -310, 1., 1, show)


@asset('HC-PRP-979', 'A plain table with whatever there is to eat', era='WW2', basis='generic kitchen table', w=380, h=170)
def table(g, food='beans', n=3, lamp=True, w=360):
    """Origin on the floor under the middle. food: 'beans' (one bowl), 'potatoes', 'onions', 'pot' (flower pot), ''. n: how many."""
    h = w / 2
    for x in (-h + 26, h - 26):
        g.poly([(x - 9, 0), (x - 11, -128), (x + 11, -128), (x + 9, 0)], '#5d4535', width=2.6, smooth=False)
    g.poly([(-h, -128), (h, -128), (h + 8, -146), (-h - 8, -146)], '#8a6a4e', width=2.8, smooth=False)
    g.poly([(-h + 12, -128), (h - 12, -128), (h - 16, -110), (-h + 16, -110)], '#6d523e', width=2.2, smooth=False)
    if lamp:
        x = -h + 46
        g.poly([(x - 20, -146), (x + 20, -146), (x + 13, -162), (x - 13, -162)], '#a5803f', width=2.2)
        g.poly([(x - 11, -162), (x + 11, -162), (x + 16, -186), (x + 7, -214), (x - 7, -214), (x - 16, -186)], '#f7e3b0', width=2)
        g.poly([(x - 5, -166), (x + 5, -166), (x + 1, -192)], '#ff9a3c', False)
    if food == 'beans':
        g.poly([(-40, -176), (40, -176), (24, -146), (-24, -146)], '#d9d2c0', width=2.6)
        g.ellipse(0, -176, 40, 9, '#8a5a3c', width=2.4)
        for i in range(n * 4):
            g.ellipse(-28 + (i * 17) % 58, -178 + (i % 3) * 3, 5, 3.4, '#c98a5a')
    elif food in ('potatoes', 'onions'):
        for i in range(n):
            x = -30 + i * 36
            if food == 'potatoes':
                g.ellipse(x, -158, 19, 13, '#c9a468', width=2.4)
                g.ellipse(x - 5, -161, 2, 2, '#8a6a3c')
            else:
                g.ellipse(x, -160, 17, 15, '#c9803f', width=2.4)
                g.line([(x, -174), (x + 5, -190)], 3.4, '#7f9a5a')
    elif food == 'pot':
        g.poly([(-42, -210), (42, -210), (30, -146), (-30, -146)], '#b8694a', width=2.8, smooth=False)
        g.poly([(-47, -224), (47, -224), (45, -206), (-45, -206)], '#c97a5a', width=2.6, smooth=False)
        g.poly([(20, -224), (34, -224), (28, -204), (22, -212)], '#6d3a2a', width=1.6, smooth=False)
        g.ellipse(0, -222, 38, 6, '#4a3428', width=1.6)


@asset('HC-PRP-980', 'Chalk line across a quay, with a pot sitting on it or not', era='WW2', basis='chalk on stone', w=760, h=120)
def chalk(g, a=1., pot=False):
    """Origin in the middle of the line. a: how much is left of it."""
    r = g.rng('chalk')
    for i in range(38):
        if r.uniform(0, 1) > a:
            continue
        x, y = 34 - i * 2.2, -70 + i * 4.
        g.line([(x, y), (x - 2.6, y + 4.8)], 9 + i * .16, '#f4f1e6')
        g.ellipse(x + r.uniform(-12, 12), y + r.uniform(-6, 6), 3, 2, '#f4f1e6', False)
    if pot:
        g.poly([(-46, -58), (46, -58), (40, -4), (-40, -4)], '#4a4c54', width=2.8)
        g.ellipse(0, -58, 47, 10, '#8a5a3c', width=2.6)
        for i in range(9):
            g.ellipse(-32 + i * 8, -59 + (i % 3) * 3, 5, 3.4, '#c98a5a')
        g.curve([(-46, -50), (-70, -44), (-46, -34)], 5, '#33302e')
        g.curve([(46, -50), (70, -44), (46, -34)], 5, '#33302e')


@asset('HC-PRP-959', 'The tally book, open, seen from above', era='WW2', basis='generic ruled account book', w=640, h=400)
def tally(g, rows=6, short=(4, 2, 3), last=False, head='SHORT'):
    """Origin at the lower edge. rows: written rows; short: numbers in the red column; last: a line without a number."""
    g.poly([(-330, 0), (330, 0), (322, -388), (-322, -388)], '#4a3a30', width=3, smooth=False)
    g.poly([(-314, -12), (-4, -8), (-4, -380), (-308, -376)], '#f1e9d3', width=2, smooth=False)
    g.poly([(314, -12), (4, -8), (4, -380), (308, -376)], '#f4edd9', width=2, smooth=False)
    for i in range(9):
        y = -330 + i * 36
        g.line([(-296, y), (-14, y)], 1.6, '#b8b0a0')
        g.line([(14, y), (298, y)], 1.6, '#b8b0a0')
    for x in (-200, -110):
        g.line([(x, -366), (x, -18)], 1.8, '#b8b0a0')
    g.line([(168, -366), (168, -18)], 3, '#c0453a')
    r = g.rng('ink')
    for i in range(rows):
        y = -340 + i * 36
        for x0, x1 in ((-290, -214), (-190, -124), (-98, -26), (24, 150)):
            k = x0
            while k < x1 - 8:
                w = r.uniform(12, 30)
                g.curve([(k, y), (k + w * .3, y - r.uniform(5, 13)), (k + w * .6, y + 3), (min(k + w, x1), y - 4)], 2.8, '#33405c')
                k += w + 7
    g.text(head, 236, -346, 30, '#c0453a')
    for i, q in enumerate(short):
        g.text(str(q), 236, -340 + (i + 1) * 36 + 2, 32, '#c0453a')


def _stavros(coat, key=True):
    s = chr5.thanasis()
    if not coat:
        P, D, K, M = chr5.P, chr5.D, chr5.K, chr5.M
        v = '#5a5f6c'
        neck = [('collar', D.chia_co, {})] if key else []
        s.update(sleeve='#e8e2d4', cuff=1.2, wear=[*chr5.hai_quan('#5b5a60', b=1.94, w0=1.5, w1=1.7), ('trunk', P.torso, dict(c='#e8e2d4', chest=.060, waist=.056, hip=.060)), ('trunk', P.open_front, dict(c=v, inner='#e8e2d4', w=.034, lo=.02)), *neck, ('hair', P.comb_over, dict(c='#3a3232')), ('hair', P.bald_fringe, dict(c='#3a3232')), ('face', M.ria, dict(c='#3a3232', w=.9, day=.12))])
    return s


@asset('HC-CHR-990', 'The harbour clerk in his shirt sleeves, key around the neck', era='WW2', base='HC-MOT-001', basis='HC-CHR-125 without the coat and the book')
def clerk_shirt():
    return _stavros(False)


@asset('HC-CHR-996', 'The harbour clerk in his shirt sleeves, without the key', era='WW2', base='HC-MOT-001', basis='HC-CHR-125 without the coat and the book')
def clerk_no_key():
    return _stavros(False, False)


@asset('HC-CHR-991', 'The harbour clerk in his coat, without the book', era='WW2', base='HC-MOT-001', basis='HC-CHR-125')
def clerk_coat():
    s = _stavros(True)
    s['wear'] = [q for q in s['wear'] if q[1] is not chr5._so_kiem]
    return s


def _tache(g, S, c='#4f4742'):
    """A moustache you could hide a pound of beans in."""
    F = lambda a, lat: S.face(a, lat, 1.05)[0]
    top = [F(-34, -44), F(-24, -30), F(-10, -21), F(0, -23), F(10, -21), F(24, -30), F(34, -44)]
    low = [F(24, -44), F(12, -39), F(0, -36), F(-12, -39), F(-24, -44)]
    g.poly(top + low, c, width=2.2, smooth=True)
    for a in (-20, -9, 9, 20):
        g.line([F(a, -28), F(a * 1.12, -36)], 1.8, '#9a938a')


def _hasan(tache, sack=False):
    s = chr5.hasan()
    s['wear'] = [q for q in s['wear'] if (sack or q[1] is not chr5.D.bao_vai) and q[1] not in (chr5.P.moustache, chr5.P.stubble)]
    if tache:
        s['wear'].append(('face', _tache, {}))
    if not sack:
        s['gait'] = 'HC-MOT-017'
    return s


@asset('HC-CHR-995', 'The porter with a sack on his shoulder', era='WW2', base='HC-MOT-001', basis='HC-CHR-126 with a larger moustache')
def porter_sack():
    return _hasan(True, True)


@asset('HC-CHR-992', 'The porter without his sack', era='WW2', base='HC-MOT-001', basis='HC-CHR-126')
def porter():
    return _hasan(True)


@asset('HC-CHR-993', 'The porter without his moustache', era='WW2', base='HC-MOT-001', basis='HC-CHR-126')
def porter_shaved():
    return _hasan(False)


@asset('HC-CHR-994', 'The clerk\'s wife: black headscarf, dark dress, grey apron', era='WW2', base='HC-MOT-001', basis='women of the Greek ports in the early 1940s')
def wife():
    c, k = '#4d4f63', '#2b2830'
    return dict(build=chr5.ng(chr5.NU, h=.96, head=.118, neck=.030, shoulder=.058, hip=.060, hunch=5, jaw=.66, eye=1.1, nose=1.2, age=.4), skin='#dfb088', blush='#c9785c', lash=True, sleeve=c, cuff=1.3, trouser='#4a4248', shoe='#26222a', hair_c='#3a2f30', gait='HC-MOT-018',
                wear=[('skirt', chr5.A.vay, dict(c=c, dai=.36, eo=.056, hong=.064, loe=.096, nep=4)), ('trunk', chr5.P.torso, dict(c=c, chest=.062, waist=.054, hip=.062)), ('collar', chr5.P.lapel, dict(c='#8a8790', inner='#8a8790', depth=.10)), ('skirt', chr5.A.tap_de, dict(c='#a5a29a', dai=.28, hong=.064, loe=.080, vien='#7d7a76')),
                      ('hair', chr5.P.cap_hair, dict(c='#3a2f30', line=50, part=0.)), ('hair', chr5.M.khan_vuong, dict(c=k, nut='gay'))])


CHR = {k: f'HC-CHR-{n:03d}' for k, n in dict(STAV=990, COAT=991, NOKEY=996, HASAN=992, SACK=995, SHAVED=993, ELENI=994, DAPHNE=127, ALI=114, KELLER=157, MATE=138, P1=108, P2=57).items()}
V = dict(STAV='EN-05', HASAN='EN-06', ELENI='EN-25', DAPHNE='EN-28', ALI='EN-04', KELLER='EN-10')
SAY = {'Ayvalik': 'Eye-vah-lick', 'Piraeus': 'Pie-ree-us', 'Hasan': 'Hassan'}
OPEN, SONG, LINK, LOW, DEEP, LIGHT, SAD, EMPTY, END = 'HC-MUS-018', 'HC-MUS-050', 'HC-MUS-078', 'HC-MUS-067', 'HC-MUS-066', 'HC-MUS-068', 'HC-MUS-019', 'HC-MUS-069', 'HC-MUS-070'
WAVES, GULLS, PORT, WIND, HORN, RAIN, FIRE, CLOCK, BEANS, PEN, SPOON, TARP, ROOM, HEART, DOOR, KEY = [f'HC-SFX-{n:03d}' for n in (110, 111, 167, 2, 91, 103, 131, 20, 149, 4, 127, 104, 179, 60, 26, 164)]
STEPS, CLOTH, CHAIR, NIGHT, PAPER = 'HC-SFX-039', 'HC-SFX-040', 'HC-SFX-166', 'HC-SFX-021', 'HC-SFX-124'
CARRY, POINT, WRITE, NOD, SHAKE, SIGH = 'HC-MOT-115', 'HC-MOT-030', 'HC-MOT-031', 'HC-MOT-038', 'HC-MOT-037', 'HC-MOT-041'
LOAD, WALK, SLOW, DUCK = 'HC-MOT-025', 'HC-MOT-017', 'HC-MOT-018', 'HC-MOT-044'
WALL = ['HC-CHR-012', 'HC-CHR-040', 'HC-CHR-097', 'HC-CHR-105', 'HC-CHR-057', 'HC-CHR-010', 'HC-CHR-094']
SIT = ['HC-MOT-009', 'HC-MOT-009', 'HC-MOT-001']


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


def wall(id, title, look, troi='xam', crowd=6, seed=3, coat=1, ship=False, x1=900, **o):
    """The long wall of the harbour: the same angle for every ship."""
    s = S(id, title, 'HC-BG-098', look, 'outdoor', bg_opts=dict(troi_=troi, tau_xa=ship, khoi_tau=ship, **o))
    if crowd:
        s.crowd(WALL, crowd, 300, x1, 838, 858, SIT, faces=1, seed=seed, emo=['HC-MOT-060', 'HC-MOT-054'], dim=.18, s0=.84, s1=.92)
    s.amb(WAVES, -9).amb(GULLS, -7)
    return s


def ship(id, title, look='ww1_ben_cang', coat=1, line=1., full=0, show=(), post=True):
    """Beside the ship: chalk line in the middle, the clerk's coat on its nail."""
    s = S(id, title, 'HC-BG-009', look, 'outdoor', bg_opts=dict(khoi=False))
    if line:
        s.prop('HC-PRP-980', 880, 960, z=-8, a=line, scale=1.25)
    if post:
        s.prop('HC-PRP-977', 430, 880, z=-9, coat=coat, full=full, show=show, scale=.92)
    s.amb(PORT, -7).amb(WAVES, -10)
    return s


def home(id, title, look='ww1_nha_may', food='beans', n=3, table=True, **o):
    s = S(id, title, 'HC-BG-973', look, 'room', bg_opts=o)
    if table:
        s.prop('HC-PRP-979', 960, 912, z=30, food=food, n=n)
    s.amb(FIRE, -6)
    return s


def seated(s, key, x, face, **k):
    s.prop('HC-PRP-006', x, z=-6, scale=.86)
    return s.put(key, x, face, 'sit_table', **k)


def office(id, title, look='ww1_van_phong'):
    s = S(id, title, 'HC-BG-006', look, 'office', bg_opts=dict(mo=1))
    s.amb(CLOCK, -5).amb(ROOM, -8)
    return s


def s1():
    s = ship('S1', 'Two languages')
    s.put('STAV', 700, 1)
    s.put('HASAN', 1180, -1, chr='SACK')
    s.tell('In the hungry winter of 1941, two men unloaded ships together in the harbour of Piraeus. One carried the food. The other one counted it.', 'WS', at=(900, 590, 1.2), cam=PUSH, do=[(1.2, 'HASAN', 'move', 1010, dict(dur=3., gait=LOAD)), (2., 'STAV', 'gesture', WRITE)])
    s.shot('MCU', on='STAV', lines=[('KE', 'They insulted each other all day long. Each in his own language, and each quite sure that the other one did not understand a word.', dict(wait=.2))], do=[(1., 'STAV', 'look', 'HASAN'), (1.4, 'STAV', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='HASAN', lines=[('KE', 'And after every ship, something was missing.', dict(wait=.3))], do=[(0, 'HASAN', 'look', 'STAV'), (1.8, 'HASAN', 'look', 'cam')], post=.5)
    s.shot('WS', at=(960, 540, 1.06), dur=4.2)
    s.card('THE SHORT COLUMN', 'A story of the Second World War', 'S3+.2', 'E-.2')
    s.music(OPEN, -4, fade_in=1.)
    return s.cut('ink')


def s2():
    s = wall('S2', 'Ship one', 'cq_ngay_gio', crowd=6, seed=3, ship=True)
    s.put('STAV', 1180, 1, chr='COAT')
    s.put('DAPHNE', 1000, 1)
    s.place('Ship one. October 1941')
    s.tell(['When the smoke came up on the horizon, nobody on the quay cheered. Cheering takes strength.', 'That autumn there was almost nothing left to eat in Athens and its harbour.', 'And then Turkey, the old enemy across the water, sent a ship full of food.'], 'WS', at=(900, 600, 1.2), cam=PUSH, sfx=[(.4, HORN, 0)])
    s.talk(('DAPHNE', 'Whose ship is that, Papa?', dict(emo='HC-MOT-240', to='STAV')),
           ('STAV', 'A Turkish one.', dict(emo='HC-MOT-061', to='DAPHNE')),
           ('DAPHNE', 'And what is in it?', dict(emo='HC-MOT-240', to='STAV')),
           ('STAV', 'Ask me when I have counted it.', dict(emo='calm', to='DAPHNE', post=.8)), wide=None)
    s.music(OPEN, -7, t1='S1', fade_out=3.)
    return s.cut('page')


def s3():
    s = ship('S3', 'The rules', 'cq_som_mai', coat=0)
    s.put('KELLER', 900, 1)
    s.put('STAV', 660, 1, chr='COAT')
    s.put('HASAN', 1190, -1, chr='SACK')
    s.put('ALI', 1380, -1)
    s.tell('Mr Keller from the relief committee had drawn a line in chalk. He also had the only polished shoes in the harbour.', 'WS', at=(980, 600, 1.25), do=[(1., 'KELLER', 'gesture', POINT)])
    s.talk(('KELLER', 'Greeks on this side of the line. Turks on that side. No talking and no presents. If you must, point.', dict(emo='firm', to='HASAN')),
           ('KELLER', 'And if anything goes missing, the next ship brings less.', dict(emo='firm', to='STAV')),
           ('STAV', 'Do I count the rotten onions too?', dict(emo='calm', to='KELLER')),
           ('KELLER', 'Especially the rotten ones.', dict(emo='HC-MOT-232', to='STAV', post=.7)), wide=None)
    return s


def s4():
    s = ship('S4', 'Muttering', 'cq_som_mai')
    s.put('STAV', 700, 1)
    s.put('HASAN', 1250, -1, chr='SACK')
    s.put('P1', 1560, -1)
    s.tell(['Stavros, the clerk, had become so thin that the sleeves of his coat wiped the ink off the page.', 'So whenever he counted, he hung it on a nail behind him.'], 'WS', at=(840, 600, 1.3), do=[(3., 'STAV', 'face', -1), (4.6, 'STAV', 'face', 1), (5., 'STAV', 'gesture', WRITE), (.6, 'HASAN', 'move', 1060, dict(dur=3.4, gait=LOAD))])
    s.shot('MCU', on='STAV', lines=[('STAV', 'Sack forty-one. He walks like a wardrobe going downstairs.', dict(wait=.3))], do=[(0, 'STAV', 'look', (640, 700)), (0, 'STAV', 'emo', 'HC-MOT-061')], sfx=[(.1, PEN, 0)])
    s.shot('MCU', on='HASAN', lines=[('HASAN', 'Look how much he writes. Perhaps he eats the ink.', dict(wait=.3))], do=[(0, 'HASAN', 'look', (1500, 500)), (0, 'HASAN', 'emo', 'HC-MOT-051')])
    s.shot('CU', on='STAV', lines=[('STAV', 'You could hide a pound of beans in that moustache.', dict(wait=.3))], do=[(0, 'STAV', 'look', (640, 700))])
    s.shot('CU', on='HASAN', lines=[('HASAN', 'Poor man. That coat has better shoulders than he has.', dict(wait=.3))], do=[(0, 'HASAN', 'look', (430, 600))])
    s.tell('Greek on the left, Turkish on the right. Two completely empty faces. Nobody blinked.', 'MS', at=(890, 640, 1.7), do=[(0, 'STAV', 'look', 'HASAN'), (0, 'HASAN', 'look', 'STAV')], post=.8)
    s.music(LIGHT, -5, fade_in=1.)
    return s


def s5():
    s = ship('S5', 'One onion', 'cq_som_mai')
    s.put('STAV', 660, 1)
    s.put('DAPHNE', 830, 1)
    s.put('HASAN', 1130, -1)
    s.prop('HC-PRP-101', 960, 918, z=20, chi='cu', scale=1.3)
    s.tell('An onion rolled across the line and stopped at Daphne\'s foot. She did not touch it. She only looked at it, the way other children look at a puppy.', 'WS', at=(900, 660, 1.5), do=[(0, 'DAPHNE', 'look', (950, 910)), (.6, 'DAPHNE', 'emo', 'HC-MOT-240'), (4., 'HASAN', 'look', 'DAPHNE')], sfx=[(.2, HORN, -8)])
    s.shot('MS', on='HASAN', lines=[('KE', 'The porter saw it. Then he turned around, and bent down to tie his boots. It took him a very long time.', dict(wait=.3))], do=[(2., 'HASAN', 'face', 1), (3., 'HASAN', 'base', 'HC-MOT-007')])
    s.talk(('DAPHNE', 'Papa, what is he doing?', dict(emo='HC-MOT-061', to='STAV', tone='quiet')),
           ('STAV', 'Tying his laces.', dict(emo='calm', to='DAPHNE', tone='quiet')),
           ('DAPHNE', 'Those boots have no laces.', dict(emo='HC-MOT-061', to='STAV', tone='quiet')),
           ('STAV', 'Then it will take a while. Pick it up.', dict(emo='tender', to='DAPHNE', tone='quiet', wait=.6, post=.6)), wide=None)
    s.shot('MCU', on='STAV', lines=[('STAV', 'Short: one onion. Rotten.', dict(wait=.4)), ('KE', 'It was the first lie in the book. But by the evening, five of them were missing.', dict(wait=.5))], do=[(0, 'STAV', 'look', (640, 720)), (3.6, 'STAV', 'emo', 'HC-MOT-061')], sfx=[(.2, PEN, 0)], post=.9)
    s.music(LINK, -7, fade_in=1.5)
    return s.cut('page')


def s6():
    s = home('S6', 'Ordinary soup')
    seated(s, 'STAV', 730, 1)
    seated(s, 'ELENI', 1200, -1)
    s.put('DAPHNE', 975, 1, y=872, z=8)
    s.tell(['At home that night, there was onion soup. Stavros looked at the soup.', 'Then he looked at his wife\'s hand, to see if the ring was still there.'], 'WS', at=(960, 640, 1.4), cam=PUSH, do=[(0, 'STAV', 'look', (960, 730)), (4.4, 'STAV', 'look', (1140, 760)), (5., 'STAV', 'emo', 'HC-MOT-061')], sfx=[(.4, SPOON, -2)])
    s.talk(('ELENI', 'Was it a hard day?', dict(emo='HC-MOT-061', to='STAV')),
           ('STAV', 'Ordinary. Did you go out at all?', dict(emo='HC-MOT-061', to='ELENI', wait=.6)),
           ('ELENI', 'Ordinary.', dict(emo='calm', to='STAV', wait=.8)),
           ('DAPHNE', 'It is very good, for ordinary soup.', dict(emo='smile', to='cam', wait=.6)), wide=None)
    s.tell('He thought that she had sold something. She thought that he had stolen something. And they were both far too polite to ask.', 'WS', at=(960, 640, 1.4), do=[(.6, 'STAV', 'look', 'ELENI'), (2.6, 'ELENI', 'look', 'STAV'), (5., 'STAV', 'look', (960, 730)), (5.2, 'ELENI', 'look', (960, 730))], post=1.)
    s.music(DEEP, -6, fade_in=1.)
    return s.cut('wave')


def s7():
    s = wall('S7', 'Ship two', 'ww1_ben_cang', crowd=9, seed=7, ship=True)
    s.put('HASAN', 1210, -1)
    s.put('ALI', 1440, -1)
    s.place('Ship two. November')
    s.tell('More people sat along the wall now. And some of them did not get up when the ship came in.', 'WS', at=(840, 600, 1.2), cam=PUSH, sfx=[(.4, HORN, -2)], post=.8)
    s.talk(('ALI', 'It must have been a lively place before the war.', dict(emo='calm', to='HASAN')),
           ('HASAN', 'How should I know? I have never been here.', dict(emo='HC-MOT-061', to='ALI')),
           ('ALI', 'You look at those hills as if you were coming home.', dict(emo='HC-MOT-061', to='HASAN')),
           ('HASAN', 'Carry your sack, Ali.', dict(emo='sad', to=(500, 500), wait=.8, post=1.)), wide=None)
    s.music(SAD, -6, fade_in=1.)
    return s


def s8():
    s = ship('S8', 'A song', 'cq_ngay_gio')
    s.put('STAV', 700, 1)
    s.put('HASAN', 1330, -1, chr='SACK')
    s.tell('Hasan sang while he worked. One day at noon it was an old song from the island of Crete. And the words were Greek.', 'WS', at=(960, 600, 1.25), do=[(.4, 'HASAN', 'move', 1020, dict(dur=5.6, gait=LOAD)), (0, 'STAV', 'gesture', WRITE), (6.6, 'STAV', 'look', 'HASAN'), (6.8, 'STAV', 'emo', 'HC-MOT-059')])
    s.shot('CU', on='STAV', lines=[('KE', "The clerk's pen stopped.", dict(wait=.3))], do=[(0, 'STAV', 'look', 'HASAN'), (0, 'STAV', 'emo', 'HC-MOT-061')], post=.4)
    s.shot('CU', on='HASAN', lines=[('KE', 'The song went on at once, but now without any words.', dict(wait=.2))], do=[(.2, 'HASAN', 'emo', 'HC-MOT-231'), (1., 'HASAN', 'look', (1500, 400))])
    s.shot('MCU', on='STAV', lines=[('STAV', 'I am so hungry that I can hear porters singing in Greek.', dict(wait=.4))], do=[(0, 'STAV', 'look', (640, 720)), (0, 'STAV', 'gesture', SHAKE)])
    s.shot('MCU', on='HASAN', lines=[('HASAN', 'Careful, old man.', dict(wait=.4, tone='quiet'))], do=[(0, 'HASAN', 'look', (1200, 900))], post=.8)
    s.music(SONG, -1, fade_in=.6)
    return s


def s9():
    s = ship('S9', 'The key', 'cq_ngay_gio')
    s.put('STAV', 740, 1)
    s.put('HASAN', 1080, -1, chr='SACK')
    s.put('KELLER', 1420, -1, hidden=True)
    s.tell('That afternoon Stavros bent down for his pencil, and something slid out of his shirt.', 'WS', at=(910, 660, 1.5), do=[(1.2, 'STAV', 'gesture', DUCK), (0, 'HASAN', 'look', 'STAV')])
    s.prop('HC-PRP-099', 960, 330, z=60, scale=4.2, chi='chia', t0='S1', t1='S2')
    s.tell('An old iron key, on a string, with a flower cut into the handle.', 'AT', at=(960, 560, 1.75), do=[(0, q, 'hide') for q in ('STAV', 'HASAN')], sfx=[(.2, KEY, 0)])
    s.shot('MCU', on='HASAN', dur=2.4, do=[(0, 'HASAN', 'show'), (0, 'STAV', 'show'), (.2, 'HASAN', 'emo', 'HC-MOT-059'), (.2, 'HASAN', 'look', (780, 640)), (1.2, 'HASAN', 'gesture', 'HC-MOT-048')], sfx=[(1.5, BEANS, 3)])
    s.prop('HC-PRP-101', 1010, 930, z=12, chi='bao', do=1., t0='S3', scale=1.1)
    s.shot('MS', on='STAV', lines=[('STAV', 'God in heaven! What is wrong with your hands?', dict(wait=.3)), ('KE', 'Hasan was not looking at the beans. He was still looking at the key.', dict(wait=.6))], do=[(0, 'STAV', 'emo', 'HC-MOT-058'), (0, 'HASAN', 'look', 'STAV')], sfx=[(.1, BEANS, 0)], post=.4)
    s.talk(('KELLER', 'How many are missing?', dict(emo='firm', to='STAV', do=[(0, 'KELLER', 'show')])),
           ('STAV', 'I will tell you when I have counted them.', dict(emo='tired', to='KELLER')),
           ('KELLER', 'The sacks?', dict(emo='HC-MOT-061', to='STAV')),
           ('STAV', 'The beans.', dict(emo='tired', to='KELLER', wait=.7, post=.8)), wide=None)
    s.music(LOW, -5, t0='S2', fade_in=.8)
    return s.cut('page')


def s10():
    s = wall('S10', 'Ship three', 'ww2_pho_mua', troi='mua', crowd=8, seed=11)
    s.put('STAV', 1120, 1)
    s.put('HASAN', 1400, -1)
    s.amb(RAIN, -5)
    s.place('Ship three. The end of November')
    s.tell('Stavros had a suspicion by now. And he was a man who checked things.', 'WS', at=(1060, 620, 1.25), do=[(2., 'STAV', 'look', 'HASAN')])
    s.shot('MCU', on='STAV', lines=[('STAV', 'There is a scorpion on your collar.', dict(wait=.6))], do=[(0, 'STAV', 'look', (1090, 740)), (2., 'STAV', 'look', 'HASAN')], post=.3)
    s.shot('CU', on='HASAN', dur=2.6, do=[(0, 'HASAN', 'look', (900, 300)), (0, 'HASAN', 'emo', 'HC-MOT-051')])
    s.shot('MCU', on='HASAN', lines=[('HASAN', 'This rain is going to ruin the onions.', dict(wait=.2))], do=[(0, 'HASAN', 'look', (1000, 200))])
    s.shot('MCU', on='STAV', lines=[('STAV', 'He did not even look at me. A man who understands nothing would have looked at me.', dict(wait=.5, tone='quiet'))], do=[(0, 'STAV', 'emo', 'HC-MOT-061'), (0, 'STAV', 'look', 'HASAN')], post=.6)
    s.music(LIGHT, -6, fade_in=1.)
    return s.cut('ripple')


def s11():
    s = S('S11', 'A house in the rain', 'HC-BG-099', 'med_lang_chieu', 'narrator', bg_opts=dict(tuong=True))
    s.tell('So he tried something else. He turned to the rain, and told it about a house.', 'WS', at=(1000, 540, 1.06), cam=PUSH)
    s.shot('AT', at=(1250, 600, 1.7), lines=[('STAV', 'It is in Ayvalik, just across the water. I was born there. It has a blue door, and the third step is broken.', dict(wait=.3))])
    s.shot('AT', at=(560, 420, 1.55), lines=[('STAV', 'My mother planted a pomegranate tree in front of it. In 1922 we had one hour to pack. I took the key.', dict(wait=.4))], post=.9)
    s.amb(RAIN, -10)
    s.music(SONG, -5, fade_in=1.2)
    return s.cut('ripple')


def s12():
    s = wall('S12', 'The low door', 'ww2_pho_mua', troi='mua', crowd=0)
    s.put('STAV', 900, 1)
    s.put('HASAN', 1640, -1, chr='SACK')
    s.amb(RAIN, -5)
    s.shot('MS', at=(1130, 640, 1.5), lines=[('STAV', 'And the door is very low. Strangers always bang their heads on it.', dict(wait=.4))], do=[(0, 'STAV', 'look', (700, 300)), (.2, 'HASAN', 'move', 1290, dict(dur=3.6, gait=LOAD)), (4., 'HASAN', 'gesture', DUCK), (5.6, 'STAV', 'look', 'HASAN')], post=1.2)
    s.shot('MCU', on='STAV', lines=[('STAV', 'What did you just duck under?', dict(wait=.4))], do=[(0, 'STAV', 'emo', 'HC-MOT-059'), (0, 'STAV', 'look', 'HASAN')])
    s.shot('MCU', on='HASAN', lines=[('HASAN', 'My back. My poor old back.', dict(wait=.5))], do=[(0, 'HASAN', 'emo', 'HC-MOT-229'), (0, 'HASAN', 'gesture', 'HC-MOT-041')])
    s.tell('There was nothing above him except the rain.', 'WS', at=(1080, 560, 1.1), do=[(0, 'STAV', 'look', (1290, 420))], post=.9)
    s.music(LIGHT, -7, t0='S2', fade_in=1.)
    return s


def s13():
    s = S('S13', 'Telling the sea', 'HC-BG-052', 'cq_dem_vay', 'outdoor', bg_opts=dict(lua=0))
    s.put('HASAN', 1150, 1)
    s.put('STAV', 760, -1, chr='COAT')
    s.tell("In the evening it was Hasan's turn. He stood at the end of the pier with his back to the clerk, and spoke to the sea.", 'WS', at=(960, 600, 1.2), cam=PUSH)
    s.shot('MCU', on='HASAN', lines=[('HASAN', 'When I was thirty, they told us: you pray like Turks, so go home to Turkey.', dict(wait=.3)), ('HASAN', 'I asked them how to say home in Turkish. Nobody in our village knew.', dict(wait=.5))], do=[(0, 'HASAN', 'emo', 'HC-MOT-054'), (0, 'HASAN', 'look', (1700, 500))], post=.8)
    s.amb(WAVES, -5)
    s.music(EMPTY, -6, t0='S1', fade_in=1.5)
    return s


def s14():
    s = S('S14', 'A donkey called Captain', 'HC-BG-974', 'med_lang_chieu', 'narrator')
    s.tell('In 1923, two governments had agreed to exchange their unwanted neighbours. More than a million people were sent across this sea, in both directions. Nobody asked them.', 'WS', at=(960, 560, 1.08), cam=PUSH)
    s.shot('AT', at=(1260, 640, 2.), lines=[('HASAN', 'We had olive trees in Crete. And a donkey called Captain. I left him with the neighbour. He did not even say goodbye.', dict(wait=.4))], post=.9)
    s.amb('HC-SFX-108', -8)
    s.music(EMPTY, -6, fade_out=2.)
    return s


def s15():
    s = S('S15', 'Two backs', 'HC-BG-052', 'cq_dem_vay', 'outdoor', bg_opts=dict(lua=0))
    s.put('HASAN', 1150, 1)
    s.put('STAV', 760, -1, chr='COAT')
    s.shot('MCU', on='HASAN', lines=[('HASAN', 'And over there, they call me the Greek.', dict(wait=.4))], do=[(0, 'HASAN', 'look', (1700, 500)), (0, 'HASAN', 'emo', 'HC-MOT-054')], post=.6)
    s.shot('MCU', on='STAV', lines=[('STAV', 'And over here, they called us the Turks.', dict(wait=.8, tone='quiet'))], do=[(0, 'STAV', 'look', (560, 720)), (0, 'STAV', 'emo', 'HC-MOT-054')], post=1.1)
    s.shot('WS', at=(960, 620, 1.3), lines=[('HASAN', 'The wind is talkative tonight.', dict(wait=.6))], do=[(.2, 'HASAN', 'emo', 'HC-MOT-052')], post=1.4)
    s.amb(WAVES, -5).amb(WIND, -8)
    return s.cut('page')


def s16():
    s = office('S16', 'The last column')
    s.put('KELLER', 1180, -1)
    s.put('STAV', 880, 1, chr='COAT')
    s.prop('HC-PRP-959', 960, 860, z=70, scale=1.7, rows=8, short=(5, 2, 3), t0=0, t1='S1')
    s.tell('Mr Keller had put his finger on the last column.', 'AT', at=(1090, 520, 1.5), do=[(0, q, 'hide') for q in ('KELLER', 'STAV')], sfx=[(.4, PAPER, 0)])
    s.talk(('KELLER', 'Five onions. Two cups of chickpeas. Three eggs. After every ship, and always on the shift of the man with the moustache.', dict(emo='firm', to='STAV', do=[(0, 'KELLER', 'show'), (0, 'STAV', 'show')])),
           ('STAV', 'Perhaps I made a mistake.', dict(emo='worried', to='KELLER')),
           ('KELLER', 'You counted the chickpeas one by one. You gave me a number.', dict(emo='HC-MOT-061', to='STAV')),
           ('KELLER', 'Now I want a name. Or the next ship brings less, for everybody.', dict(emo='firm', to='STAV', wait=.6, post=.9)), wide='MS')
    s.music(LOW, -6, fade_in=1.)
    return s


def s17():
    s = home('S17', 'The coat', food='')
    s.put('STAV', 720, 1)
    s.put('ELENI', 1200, -1)
    s.put('DAPHNE', 970, 1, y=872, z=8)
    s.prop('HC-PRP-978', 985, 800, z=34, scale=.42, rot=90)
    s.tell('And so, after six weeks, the two of them finally had to talk about dinner.', 'WS', at=(960, 640, 1.4))
    s.talk(('ELENI', 'Where do you get it?', dict(emo='firm', to='STAV')),
           ('STAV', 'Where do I get what? I thought that you got it.', dict(emo='HC-MOT-059', to='ELENI')),
           ('ELENI', 'Stavros, it was in your pockets. I took it out every night. I thought you were ashamed, so I said nothing.', dict(emo='tender', to='STAV', wait=.5)),
           ('STAV', 'In my pockets?', dict(emo='HC-MOT-059', to='ELENI', wait=.6)),
           ('DAPHNE', 'I thought it was the coat.', dict(emo='HC-MOT-240', to='STAV', wait=.5)), wide='MS')
    s.tell('They looked at the coat. In one pocket they found some onion skin. In the other, two chickpeas, and a very small piece of eggshell.', 'AT', at=(960, 740, 2.6), do=[(0, q, 'look', (980, 770)) for q in ('STAV', 'ELENI', 'DAPHNE')], sfx=[(.4, CLOTH, 2)], post=.9)
    s.music(DEEP, -5, fade_in=1.)
    return s.cut('cloth')


def s18():
    s = ship('S18', 'Ship four', 'cq_som_mai', coat=0, post=False)
    s.prop('HC-PRP-977', 760, 880, z=-9, coat=1, scale=.96, t1='S3')
    s.prop('HC-PRP-977', 760, 880, z=-9, coat=1, full=1, show=('potato',) * 4, scale=.96, t0='S3')
    s.prop('HC-PRP-006', 420, 905, z=30, scale=1.5)
    s.prop('HC-PRP-006', 560, 910, z=31, scale=1.4)
    s.prop('HC-PRP-006', 470, 780, z=30, scale=1.2)
    s.put('STAV', 430, 1, 'squat', y=880)
    s.put('HASAN', 1300, -1)
    s.place('Ship four. The middle of December')
    s.tell('Stavros hung his coat on the nail as usual. Then he hid behind some crates, and for the first time in his life he did not count them.', 'WS', at=(840, 620, 1.3), do=[(5., 'HASAN', 'move', 930, dict(dur=3., gait=WALK))], sfx=[(5., STEPS, -3)])
    s.shot('MS', on='HASAN', lines=[('HASAN', 'Good big pockets. You could fit a whole village in there.', dict(wait=.3))], do=[(0, 'HASAN', 'look', (770, 640)), (.4, 'HASAN', 'gesture', 'HC-MOT-028')], sfx=[(1.6, CLOTH, 1), (2.4, CLOTH, 1)])
    s.shot('CU', on='HASAN', lines=[('HASAN', 'One, two, three, four. The little one likes potatoes better.', dict(wait=.4))], do=[(0, 'HASAN', 'emo', 'HC-MOT-062'), (0, 'HASAN', 'look', (770, 640))])
    s.shot('AT', at=(770, 640, 2.8), lines=[('KE', 'He patted the pockets flat, so that nobody would notice.', dict(wait=.3))], sfx=[(.6, CLOTH, 1)])
    s.shot('MS', at=(610, 720, 1.9), dur=3.2, do=[(0, 'HASAN', 'face', 1), (0, 'HASAN', 'move', 1300, dict(dur=3., gait=WALK)), (0, 'STAV', 'gesture', 'HC-MOT-201'), (0, 'STAV', 'emo', 'HC-MOT-059'), (1.8, 'STAV', 'emo', 'HC-MOT-055')], post=.4)
    s.music(SONG, -2, fade_in=1.)
    return s


def s19():
    s = office('S19', 'One word')
    s.put('KELLER', 1130, -1)
    s.put('STAV', 850, 1, chr='COAT')
    s.put('HASAN', 330, 1, hidden=True)
    s.prop('HC-PRP-979', 990, 905, z=20, food='potatoes', n=4, lamp=False, w=230, scale=.9)
    s.tell('That same evening, Mr Keller asked Stavros to turn out his pockets.', 'WS', at=(950, 620, 1.3))
    s.talk(('KELLER', 'Four potatoes. In your own coat. Was it you, or was it him?', dict(emo='firm', to='STAV', post=.4)), wide=None, close=('MCU',))
    s.shot('CU', on='STAV', lines=[('KE', 'One word would have been enough. Stavros opened his mouth, and found that he did not have it.', dict(wait=.3))], do=[(0, 'STAV', 'emo', 'HC-MOT-056'), (3.4, 'STAV', 'look', (990, 740))], post=.7)
    s.shot('WS', at=(720, 620, 1.35), lines=[('HASAN', 'The potatoes are mine.', dict(wait=1.2))], do=[(.3, 'HASAN', 'show'), (.3, 'HASAN', 'gesture', DUCK), (1.4, 'KELLER', 'look', 'HASAN'), (1.5, 'STAV', 'face', -1), (1.6, 'STAV', 'emo', 'HC-MOT-059')], sfx=[(.1, DOOR, 0)], post=.4)
    s.tell('He said it in Greek. Beautiful Greek, with the whole of Crete in it.', 'MCU', on='HASAN', do=[(0, 'HASAN', 'emo', 'HC-MOT-063')], post=.4)
    s.talk(('KELLER', 'You speak Greek?', dict(emo='HC-MOT-059', to='HASAN')),
           ('HASAN', 'It is the only language I speak properly.', dict(emo='calm', to='KELLER')),
           ('HASAN', 'The crew is fed from the cargo. That was my dinner. What I do not eat, I can give away.', dict(emo='firm', to='KELLER')),
           ('KELLER', 'Then why did you not sign for it?', dict(emo='HC-MOT-061', to='HASAN')),
           ('HASAN', 'The list is in Turkish. I cannot write Turkish.', dict(emo='HC-MOT-227', to='KELLER', wait=.7, post=1.)), wide=None)
    s.music(DEEP, -5, t0='S3', fade_in=1.5)
    return s


def s20():
    s = office('S20', 'The interpreter')
    s.put('KELLER', 1330, -1)
    s.put('STAV', 1130, -1, chr='COAT')
    s.put('HASAN', 850, 1)
    s.put('MATE', 640, 1)
    s.put('ALI', 470, 1)
    s.tell("Then the ship's first mate came in, and wanted to know what was going on. He spoke only Turkish. Mr Keller did not. Everybody waited for somebody else.", 'WS', at=(920, 620, 1.25), do=[(5., 'KELLER', 'look', 'MATE'), (6., 'MATE', 'look', 'KELLER')])
    s.shot('MCU', on='STAV', lines=[('STAV', 'He says that the potatoes were his own dinner, sir. And that he is an idiot. The second part is from me.', dict(wait=.9))], do=[(0, 'STAV', 'gesture', SIGH), (1., 'STAV', 'look', 'MATE')])
    s.tell('That was Turkish. Quick, perfect, Ayvalik Turkish.', 'CU', on='HASAN', do=[(0, 'HASAN', 'look', 'STAV'), (.4, 'HASAN', 'emo', 'HC-MOT-059')], post=.4)
    s.shot('MS', at=(990, 640, 1.8), lines=[('KE', 'It was quiet for a very long time. Two men were going back over everything they had said since October.', dict(wait=.6))], do=[(0, 'HASAN', 'look', 'STAV'), (0, 'STAV', 'look', 'HASAN'), (4., 'STAV', 'emo', 'HC-MOT-227'), (4.4, 'HASAN', 'emo', 'HC-MOT-227')], post=1.6)
    s.vfx('HC-VFX-056', 0, -750, t0='S3+1.', t1='S4-.1', screen=True, a='He walks like a wardrobe going downstairs.', b='That coat has better shoulders than he has.', size=50)
    s.talk(('HASAN', 'A wardrobe?', dict(emo='HC-MOT-061', to='STAV')),
           ('STAV', 'I eat the ink?', dict(emo='HC-MOT-061', to='HASAN')),
           ('HASAN', 'There was no scorpion.', dict(emo='HC-MOT-061', to='STAV', wait=.7)),
           ('ALI', 'Two months! You were rude to each other in two languages for two months, and you never needed an interpreter!', dict(emo='HC-MOT-226', act='HC-MOT-223', to='HASAN', tone='laugh', post=.9)), wide=None)
    s.music(LIGHT, -5, t0='S4', fade_in=.6)
    return s.cut('ink')


def s21():
    s = S('S21', 'Supper on the line', 'HC-BG-009', 'cq_dem_vay', 'outdoor', bg_opts=dict(khoi=False))
    s.prop('HC-PRP-980', 890, 946, z=6, a=.6, pot=True, scale=1.25)
    s.put('STAV', 660, 1, 'sit_floor', chr='COAT')
    s.put('HASAN', 1120, -1, 'sit_floor')
    s.prop('HC-PRP-157', 1000, 900, z=-3)
    s.amb(WAVES, -6)
    s.tell('That night they ate together, one on each side of the chalk line, so that no rule was broken. They talked about everything, except one thing.', 'WS', at=(890, 690, 1.45), cam=PUSH, sfx=[(1., SPOON, -4)])
    s.talk(('STAV', 'Which street do you live in, over there?', dict(emo='calm', to='HASAN')),
           ('HASAN', 'Near the sea.', dict(emo='worried', to=(890, 860), wait=.7)),
           ('STAV', 'In Ayvalik, every street is near the sea.', dict(emo='HC-MOT-052', to='HASAN')),
           ('HASAN', 'This one is very near.', dict(emo='worried', to=(890, 860), wait=.7)), wide=None)
    s.tell('Three times Hasan began to say something. Three times he asked for the salt. There was no salt.', 'WS', at=(890, 690, 1.45), do=[(1., 'HASAN', 'look', 'STAV'), (3., 'HASAN', 'look', (890, 860))], post=1.)
    s.music(SONG, -3, fade_in=1.5)
    return s.cut('wave')


def s22():
    s = wall('S22', 'Ship five', 'cq_som_mai', crowd=2, seed=5, ship=True)
    s.put('DAPHNE', 1090, 1)
    s.put('HASAN', 1660, -1)
    s.place('Ship five. January 1942')
    s.tell('There was plenty of room along the wall now. Nobody on the quay said why.', 'WS', at=(880, 600, 1.15), cam=PUSH, sfx=[(.4, HORN, -4)], post=1.3)
    s.shot('MS', at=(1230, 690, 1.7), lines=[('DAPHNE', 'Papa is ill. He says that I must count for him today.', dict(wait=2.))], do=[(0, 'HASAN', 'move', 1350, dict(dur=2., gait=WALK)), (2.1, 'HASAN', 'base', 'HC-MOT-007'), (0, 'DAPHNE', 'look', 'HASAN')])
    s.talk(('HASAN', 'How far can you count?', dict(emo='tender', to='DAPHNE')),
           ('DAPHNE', 'Until it stops.', dict(emo='firm', to='HASAN', wait=.6, post=1.)), wide=None)
    s.music(SAD, -6, fade_in=1.)
    return s


def s23():
    s = home('S23', 'Branches to the ground', table=False, lua=.7)
    s.prop('HC-PRP-012', 960, 900, z=-6, giay=None)
    s.put('STAV', 1000, 1, 'sit_table', chr='NOKEY', y=890, z=4)
    s.put('HASAN', 1290, -1)
    s.put('ELENI', 480, 1)
    s.tell('That evening Hasan carried the beans up to them himself. Stavros was sitting on his bed, and holding out the key.', 'WS', at=(930, 640, 1.35), cam=PUSH, do=[(0, 'STAV', 'hold', {'n': ('HC-PRP-099', dict(chi='chia'))}), (0, 'HASAN', 'look', 'STAV')])
    s.talk(('STAV', 'When you are home again, go and look at it for me. The blue door. The third step is broken.', dict(emo='tired', to='HASAN', tone='quiet')),
           ('HASAN', 'The third one, yes. I fall over it every night.', dict(emo='HC-MOT-052', to='STAV', post=.5)),
           ('STAV', 'You do what?', dict(emo='HC-MOT-061', to='HASAN', tone='quiet', wait=.5)),
           ('HASAN', 'Your tree is still there! Full of pomegranates. The branches hang down to the ground. The children steal them all summer.', dict(emo='HC-MOT-231', to='STAV', wait=.4)),
           ('STAV', 'So many?', dict(emo='HC-MOT-059', to='HASAN', tone='quiet', wait=.6)),
           ('HASAN', 'So many. And you keep your key. I know what it looks like.', dict(emo='worried', to='STAV', wait=.5, post=.6)), wide=None)
    s.shot('MCU', on='ELENI', lines=[('KE', 'Eleni was standing by the door. She had needed only half of that sentence.', dict(wait=.4))], do=[(0, 'ELENI', 'look', 'HASAN'), (1., 'ELENI', 'emo', 'HC-MOT-059'), (3., 'ELENI', 'emo', 'HC-MOT-062')], post=.9)
    s.music(DEEP, -6, fade_in=1.5)
    return s


def s24():
    s = S('S24', 'On the steps', 'HC-BG-119', 'cq_dem_vay', 'outdoor', bg_opts=dict(gio='dem', mo='dong'))
    s.prop('HC-PRP-006', 1500, 896, z=-6)
    s.put('HASAN', 1500, -1, 'sit_table')
    s.put('ELENI', 1230, 1)
    s.prop('HC-PRP-157', 1370, 800, z=3)
    s.amb(NIGHT, -8).amb(WAVES, -9)
    s.shot('WS', at=(1370, 640, 1.45), lines=[('ELENI', 'You live in our house.', dict(wait=.8))], do=[(0, 'HASAN', 'look', (1400, 900)), (0, 'ELENI', 'look', 'HASAN')], cam=PUSH, post=.8)
    s.talk(('HASAN', 'Eighteen years. They gave me a number, and the number was on that door.', dict(emo='sad', to='ELENI')),
           ('HASAN', 'I have never put one nail in the wall. It is not my wall. What if you came back, and did not like the place?', dict(emo='sad', to='ELENI', wait=.5, post=.6)),
           ('ELENI', 'And the tree?', dict(emo='tender', to='HASAN', wait=.4)),
           ('HASAN', 'It froze in the winter of 1929. I had to cut it down. I cried like a child.', dict(emo='tears', to=(1370, 900), wait=.7, post=.8)),
           ('ELENI', 'Do not tell him.', dict(emo='firm', to='HASAN', tone='quiet')),
           ('HASAN', 'I have just told him that the branches hang down to the ground.', dict(emo='worried', to='ELENI', wait=.5)),
           ('ELENI', 'Yes. That was very good.', dict(emo='HC-MOT-238', to='HASAN', tone='quiet', wait=.7, post=1.2)), wide='MS')
    s.music(EMPTY, -5, fade_in=1.5)
    return s.cut('wave')


def s25():
    s = ship('S25', 'Across the water', 'cq_ngay_gio', line=.3, post=False)
    s.put('STAV', 640, 1, chr='COAT')
    s.put('DAPHNE', 500, 1)
    s.put('KELLER', 1010, -1)
    s.put('HASAN', 1745, -1, y=618, z=2, scale=.9)
    s.tell('Two days later Stavros could stand again. He shouted in Turkish. Hasan shouted back in Greek. And Mr Keller studied his clipboard as hard as he could.', 'WS', at=(1080, 560, 1.12), sfx=[(.3, HORN, 0)], do=[(1.5, 'STAV', 'gesture', 'HC-MOT-199'), (3.6, 'HASAN', 'gesture', 'HC-MOT-199'), (5., 'KELLER', 'gesture', 'HC-MOT-036')])
    s.shot('MCU', on='STAV', lines=[('STAV', 'Next time, bring me a pomegranate!', dict(wait=.2))], do=[(0, 'STAV', 'look', (1700, 400)), (0, 'STAV', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='HASAN', lines=[('HASAN', 'In January?', dict(wait=.3))], do=[(0, 'HASAN', 'look', (640, 700)), (0, 'HASAN', 'emo', 'HC-MOT-059')])
    s.shot('MCU', on='STAV', lines=[('STAV', 'Then bring me one seed!', dict(wait=.3))], do=[(0, 'STAV', 'look', (1700, 400)), (0, 'STAV', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='HASAN', dur=2.8, do=[(0, 'HASAN', 'look', (640, 700)), (0, 'HASAN', 'emo', 'HC-MOT-053'), (1.2, 'HASAN', 'emo', 'HC-MOT-054')], post=.4)
    s.music(SONG, -3, fade_in=1.)
    return s.cut('mist')


def s26():
    s = wall('S26', 'Ship six', 'ww1_ben_cang', crowd=3, seed=9)
    s.put('STAV', 1050, 1, chr='COAT')
    s.put('KELLER', 1340, -1)
    s.place('Ship six')
    s.tell('At the end of January, there was no smoke.', 'WS', at=(960, 560, 1.1), cam=PUSH, do=[(0, 'STAV', 'look', (1500, 500)), (0, 'KELLER', 'gesture', 'HC-MOT-036')], post=1.4)
    s.talk(('KELLER', 'She ran onto the rocks in the Sea of Marmara. 1,800 tons of food. Everything is lost.', dict(emo='sad', to='STAV')),
           ('STAV', 'I am asking about the men.', dict(emo='worried', to='KELLER', wait=.6)),
           ('KELLER', 'The telegram does not mention them.', dict(emo='sad', to='STAV', wait=.8)),
           ('STAV', 'Then go and count again.', dict(emo='HC-MOT-054', to='KELLER', wait=.8, post=1.)), wide=None)
    s.prop('HC-PRP-959', 960, 860, z=70, scale=1.7, rows=9, short=(5, 2, 3, 4, 0), t0='S5')
    s.tell('He opened his book and wrote: ship six. Then he came to the red column, and did not know what to write.', 'AT', at=(1130, 610, 1.6), do=[(0, q, 'hide') for q in ('STAV', 'KELLER')], sfx=[(.6, PEN, 0)], post=1.5)
    s.music(EMPTY, -5, t0='S1', fade_in=2.)
    return s


def s27():
    s = wall('S27', 'Another ship', 'cq_som_mai', crowd=4, seed=12, ship=True, x1=740)
    s.put('STAV', 960, 1, chr='COAT')
    s.put('ALI', 1500, -1)
    s.put('P1', 1700, -1)
    s.put('P2', 1850, -1)
    s.put('HASAN', 2130, -1, chr='SHAVED')
    s.place('February 25, 1942')
    s.tell(['Then another ship came in, a different one. Stavros did not count the sacks.', 'He looked at every man who came past, and at every moustache.'], 'WS', at=(1240, 600, 1.2), do=[(3., 'ALI', 'move', 1240, dict(dur=2.4, gait=WALK)), (4., 'P1', 'move', 1420, dict(dur=2.6, gait=WALK)), (5., 'P2', 'move', 1560, dict(dur=2.6, gait=WALK)), (4.5, 'STAV', 'look', 'ALI'), (6.4, 'STAV', 'look', 'P1')], sfx=[(.3, HORN, 0)])
    s.tell('The last one had no moustache at all. He was walking across the open quay. And he ducked, under a low door that was not there.', 'MLS', at=(1250, 640, 1.45), do=[(0, 'ALI', 'hide'), (0, 'P1', 'hide'), (0, 'P2', 'hide'), (.2, 'HASAN', 'move', 1300, dict(dur=5., gait=WALK)), (5.6, 'HASAN', 'gesture', DUCK), (6.6, 'STAV', 'emo', 'HC-MOT-059')], post=.9)
    s.talk(('STAV', 'Where is the moustache?', dict(emo='HC-MOT-238', to='HASAN', wait=.4)),
           ('HASAN', 'The sea took it. It did not want the rest of us.', dict(emo='HC-MOT-052', to='STAV', post=.5)), wide=None)
    s.prop('HC-PRP-099', 960, 800, z=60, scale=4.4, chi='o', hat=1., t0='S4', t1='S5')
    s.tell('He opened his hand. In it was the lock of a blue door. And in the keyhole there was one red seed.', 'AT', at=(960, 560, 1.7), do=[(0, q, 'hide') for q in ('STAV', 'HASAN')], sfx=[(3., KEY, 0)], post=1.)
    s.talk(('HASAN', 'Now my house cannot be locked. You can come in any time you like.', dict(emo='tender', to='STAV', do=[(0, 'STAV', 'show'), (0, 'HASAN', 'show')], post=1.)), wide=None)
    s.shot('MS', at=(1130, 650, 1.8), dur=3.2, do=[(0, 'STAV', 'emo', 'HC-MOT-055'), (.4, 'STAV', 'move', 1190, dict(dur=1., gait=WALK)), (1.4, 'STAV', 'gesture', 'HC-MOT-189'), (1.4, 'HASAN', 'emo', 'HC-MOT-238')])
    s.music(SONG, -2, t0='S1', fade_in=2.)
    return s.cut('door')


def evening(s):
    seated(s, 'STAV', 720, 1, chr='COAT')
    s.put('HASAN', 1300, -1, chr='SHAVED')
    s.put('DAPHNE', 1085, 1, y=872, z=8)
    s.put('ELENI', 1450, -1)


def s28():
    s = home('S28', 'One seed', 'med_lang_chieu', food='pot')
    evening(s)
    s.tell('That evening they planted it in a broken pot.', 'WS', at=(1040, 630, 1.35))
    s.talk(('STAV', 'One seed. From a tree with branches down to the ground?', dict(emo='HC-MOT-061', to='HASAN', post=.6, do=[('L0e', 'HASAN', 'look', 'ELENI')])),
           ('STAV', 'That tree stood there for twenty years, and never gave us one single pomegranate. My mother shouted at it every morning.', dict(emo='HC-MOT-052', to='HASAN')),
           ('HASAN', 'You knew? Then why did you say nothing?', dict(emo='HC-MOT-059', to='STAV', wait=.5)),
           ('STAV', 'You lied so beautifully. I wanted to hear more.', dict(emo='tender', to='HASAN', wait=.5, post=.9)),
           ('DAPHNE', 'So which tree is this seed from?', dict(emo='HC-MOT-061', to='HASAN')),
           ('HASAN', 'From the market.', dict(emo='HC-MOT-227', to='DAPHNE', wait=.9, post=.8)), wide=None)
    return s


def s29():
    s = home('S29', 'The red column', 'med_lang_chieu', food='pot', shadow=1.)
    evening(s)
    s.tell('Stavros opened his book one last time. Received: one seed. And in the red column he wrote: nothing.', 'WS', at=(980, 590, 1.14), cam=CRANE_UP, wait=.6, do=[(0, 'STAV', 'gesture', WRITE), (5., 'HASAN', 'emo', 'HC-MOT-052'), (5., 'ELENI', 'emo', 'HC-MOT-052')], sfx=[(1., PEN, 0)], post=7.2)
    s.text('THE END', 'E-5', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-4.6', 'E', y=970, size=46, c='#efe2c8')
    return s


def respell(scenes):
    """Readable spelling of the place names for the voice; the text on record keeps the usual one."""
    pat = re.compile(r'\b(' + '|'.join(SAY) + r')\b')
    for s in scenes:
        for shot in s.d['shots']:
            for q in shot['lines']:
                new = pat.sub(lambda m: SAY[m[1]], q.get('say', q['text']))
                if new != q['text']:
                    q['say'] = new
    return scenes


def film():
    return make('WW2-07', 'The Short Column', respell([globals()[f's{n}']() for n in range(1, 30)]), voices=V,
                names=dict(STAV='Stavros', KELLER='Mr Keller'),
                score=[dict(id=END, t0='S28', t1='S29e', gain=0, fade_in=1.5, fade_out=3.)],
                chapters=[('Two men on a quay', 'S1'), ('Ship one', 'S2'), ('Ordinary soup', 'S6'), ('Ship two', 'S7'), ('Ship three', 'S10'), ('Talking to the sea', 'S13'), ('Ship four', 'S18'), ('Ship five', 'S22'), ('Ship six', 'S26'), ('Another ship', 'S27')])


THUMB = dict(scene='S4', at=24.6, text='WHO TOOK|THE FOOD?', side='left', zoom=1.22, dx=200, dy=20)
SEO = dict(
    title='He Counted Every Bean. Someone Still Took Five Onions. Greece, 1941',
    alt_titles=['Two Men Who Insulted Each Other for Months | Animated WW2 Story', 'The Clerk, the Porter and the Missing Onions (Piraeus, 1941)'],
    description="""Piraeus, Greece, in the hungry winter of 1941. A ship full of food comes in from Turkey, and a thin clerk called Stavros counts everything that comes off it, bean by bean. After every ship, something is missing, and always on the shift of the same porter.

Talking is forbidden. So the two men mutter insults, each in his own language, each quite sure that the other one does not understand a word.

The Short Column is an animated short film. Stavros, Hasan, their families, the house and the key are fictional. The history behind them is real: during the great famine in occupied Greece, the steamship Kurtulus brought food from Istanbul to Piraeus on five voyages between October 1941 and January 1942. On the sixth she ran aground in the Sea of Marmara and sank with 1,800 tons of food. Her crew came home, and another ship, the Dumlupinar, reached Piraeus in February. Many people on both sides of that sea had already lost a home there once, in the population exchange of 1923.

A warm film with a dry sense of humour. No battle scenes, no blood.

New animated history stories on this channel.""",
    keywords=['greek famine 1941', 'ss kurtulus', 'piraeus ww2', 'greece ww2', 'turkey greece history', 'population exchange 1923', 'ayvalik', 'crete', 'ww2 story', 'world war 2 animation', 'animated short film', 'stickman animation', 'untold history', 'animated history', 'story with a twist'],
    hashtags=['#WW2', '#Greece', '#AnimatedShortFilm', '#History'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='When did you first suspect that they understood each other?')
