"""Where the Water Stands. English film from historical/films/CQ-04.film.txt."""
import math
import random

from ...assets.bg.batch_04 import E, L, fill, grass, may_dun, mist, nui, tex
from ...assets.prp.kit_a_prpa import thang as upright
from ...core.registry import asset, get
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from ..seats import STOOL
from .cq_01 import CAN, respell


def pick(id, base, kieu, era='CQ'):
    """One figure out of a character set, as a character of its own, so that framing and eyelines use its real height."""
    @asset(id, f'{base} figure {kieu}', era=era, basis=f'figure {kieu} of {base}')
    def spec():
        return get(base)(kieu=kieu)
    return id


BOY, KANG2, SU, TWIN = pick('HC-CHR-960', 'HC-CHR-051', 2), pick('HC-CHR-961', 'HC-CHR-061', 3), pick('HC-CHR-962', 'HC-CHR-045', 6), pick('HC-CHR-963', 'HC-CHR-051', 0)
D1, D2, D3, D4, KID = pick('HC-CHR-964', 'HC-CHR-061', 1), pick('HC-CHR-965', 'HC-CHR-051', 1), pick('HC-CHR-966', 'HC-CHR-061', 2), pick('HC-CHR-967', 'HC-CHR-045', 0), pick('HC-CHR-968', 'HC-CHR-045', 7)
KANG, CLERK, GUO, FEI, SOLDIER = 'HC-CHR-024', 'HC-CHR-056', 'HC-CHR-060', 'HC-CHR-052', 'HC-CHR-049'
V = dict(WEN='EN-29', MAN='EN-04', KANG='EN-05', SU='EN-21', GUO='EN-13', FEI='EN-10', TONG='EN-12', BAO='EN-02', KID='EN-28')
SPADE, RULER, BOWL = 'HC-PRP-045', 'HC-PRP-046', 'HC-PRP-047'
SITE, WIND, FIRE, NIGHT, BIRDS, RAIN, RIVER, FROGS, CROWD, LOW, DRIP, SNORE = (f'HC-SFX-{n:03d}' for n in (66, 118, 131, 28, 41, 104, 147, 107, 31, 54, 53, 152))
CARVE, BREAK, POT, HORSE, HEART, DIG, SPLASH, CHEW, BRUSH, WOOD, CHISEL, SCOOP = (f'HC-SFX-{n:03d}' for n in (22, 180, 33, 115, 60, 37, 130, 126, 122, 45, 137, 128))
SONG, OPEN, LOWT, LOSS, LINK, CLOSE, EMPTY = (f'HC-MUS-{n:03d}' for n in (24, 18, 19, 75, 78, 80, 20))
SAY = {'Wen': 'Wun', 'Fei': 'Fay', 'Guo': 'Gwo', 'Zheng': 'Jung', 'Qin': 'Chin', 'Bao': 'Bow', 'Kang': 'Kahng'}


@asset('HC-BG-930', 'Salt plain that turns green, a low hill on the right', era='CQ', basis='Guanzhong plain between the Jing and Luo rivers: saline flats before the canal, fields after it')
def salt(b, xanh=False):
    b.floor = 896
    b.mark('trai', 560)
    b.mark('giua', 960)
    b.mark('go', 1560)

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#6fa0bd', '#b9d2cc', '#f2e6c0'] if xanh else ['#a9b3b0', '#d3d2c2', '#efe5cc'])
        if xanh:
            may_dun(g, 500, 150, 260, 60, '#fff6e2', '#b9c0c0', 'x')
            may_dun(g, 1420, 90, 330, 70, '#fff6e2', '#b9c0c0', 'y')

    def far(g):
        nui(g, 560, 70, '#8fa39c' if xanh else '#b6b0a0', 'salt far', .004, '#d2cfb4' if xanh else '#dcd5c2', 640, gai=.2)

    def plain(g):
        p = L([(-500, 610), (2420, 600), (2420, 1400), (-500, 1400)])
        fill(g, p, ['#a9b465', '#86993f', '#5d6f2c'] if xanh else ['#e9e4d4', '#ddd3bd', '#c2b190'], (0, 600), (0, 1100))
        tex(g, p, 'dat', 1.6, .3, 'Overlay', sx=2.6)
        r = random.Random('salt')
        if xanh:
            for i in range(13):
                y = 622 + i * i * 2.6
                g.line([(-500, y), (2420, y - 6)], 2 + i * .8, '#56692a', .5)
            fill(g, L([(820, 612), (872, 612), (640, 930), (120, 930)]), ['#a9cccb', '#4f8286'], (0, 612), (0, 930))
            g.line([(820, 612), (120, 930)], 7, '#7a6a3c', .8)
            g.line([(872, 612), (640, 930)], 7, '#7a6a3c', .8)
        else:
            for i in range(120):
                y = 625 + (r.random() ** 1.7) * 470
                k = (y - 590) / 300
                x = r.uniform(-480, 2400)
                g.line([(x, y), (x + 60 * k, y + 9 * k), (x + 110 * k, y - 5 * k), (x + 190 * k, y + 6 * k)], max(1., 3. * k), '#a4957a', .5)
            for i in range(70):
                y = 630 + (r.random() ** 1.6) * 460
                k = (y - 590) / 300
                E(g, r.uniform(-480, 2400), y, 70 * k, 8 * k, '#ffffff', .55)

    def hill(g):
        p = [(1180, 720), (1330, 660), (1470, 610), (1610, 598), (1760, 612), (1940, 660), (2200, 700), (2420, 712), (2420, 760), (1180, 760)]
        g.poly(p, '#7f8f45' if xanh else '#cdbf9f', outline=False, smooth=True)

    def near(g):
        if xanh:
            grass(g, -480, 2400, 905, 60, '#74853a', 'salt grass', 300, 3., 8)
        else:
            mist(g, 640, 40, '#fbf6e8', .5, 'salt mist', 9)

    b.layer(.04, sky)
    b.layer(.15, far)
    b.layer(.5, hill)
    b.layer(.7, plain)
    b.layer(1., near)


@asset('HC-PRP-991', 'Spade handle, very close: the carved marks', era='CQ', basis='ash handle with knife marks; full-frame insert')
def handle(g, nuoc=None, dem=0, nen='#7b6248'):
    """nuoc=(t0, t1): water rises to the middle mark between these seconds, waits a moment and moves on. dem: seconds per mark that lights up (0 = none)."""
    g.poly([(-1100, -620), (1100, -620), (1100, 620), (-1100, 620)], nen, outline=False)
    r = random.Random('bank')
    for i in range(46):
        y = -600 + i * 27
        g.line([(-1100, y + r.uniform(-6, 6)), (1100, y + r.uniform(-8, 8))], r.uniform(3, 9), '#000000' if i % 2 else '#ffffff', .06)
    g.line([(150, -620), (150, 620)], 40, '#000000', .20)
    g.poly([(-112, -640), (112, -640), (120, 640), (-120, 640)], '#b98f58')
    for i in range(9):
        x = -92 + i * 23
        g.curve([(x, -640), (x + 8, -200), (x - 6, 220), (x + 4, 640)], 3, '#7d5a30', .35)
    g.line([(-84, -640), (-90, 640)], 16, '#e8c890', .45)
    for i in range(15):
        y = -560 + i * 80
        lit = dem and g.t > .5 + i * dem
        w = 118 if i % 5 else 200
        g.line([(-104, y + 5), (-104 + w, y + 2)], 13, '#3d2812', .95)
        g.line([(-104, y + 11), (-104 + w, y + 8)], 4, '#f2d8a4', 1. if lit else .55)
        if lit:
            g.glow(-104 + w * .5, y, 70, '#ffe2a0', .22)
    if nuoc:
        a, b = nuoc
        u = max(0., min(1., (g.t - a) / max(.1, b - a)))
        u = 1 - (1 - u) ** 2
        y = 660 + (0 - 660) * u
        pts = [(x, y + 7 * math.sin(x * .012 + g.t * 2.2) + 3 * math.sin(x * .03 - g.t * 3)) for x in range(-1100, 1101, 40)]
        g.poly(pts + [(1100, 640), (-1100, 640)], '#5f8f92', outline=False, alpha=.78)
        g.line(pts, 7, '#e9f6ee', .9)
        go = max(0., g.t - b - 1.6)
        for i in range(12):
            yy = y + 50 + i * 46
            if yy < 620:
                off = (g.t * 40 + go * 260 + i * 377) % 2200 - 1100
                g.line([(off, yy), (off + 230, yy + 3)], 5, '#d5ebe4', .45)
    g.glow(-520, -420, 900, '#fff0c8', .20)


@asset('HC-PRP-992', 'Long rack of old spades, all with the same marks', era='CQ', basis='plain timber rack; handles as in HC-PRP-045')
def rack(g, n=30, w=1500, sang=None):
    """Origin on the floor, middle. sang: second at which the marks begin to catch the light, from left to right."""
    r = random.Random('rack')
    g.poly([(-w / 2 - 20, -150), (w / 2 + 20, -150), (w / 2 + 20, -136), (-w / 2 - 20, -136)], '#4d3826')
    for i in range(n):
        x = -w / 2 + w * i / (n - 1)
        top = -330 + r.uniform(-14, 26)
        c = r.choice(('#a98050', '#8f6a40', '#b98f58', '#7f5c38'))
        g.poly([(x - 8, 0), (x - 7, top + 5), (x - 4, top), (x + 4, top), (x + 7, top + 5), (x + 8, 0)], c)
        g.poly([(x - 19, -58), (x + 19, -58), (x + 21, -14), (x, 6), (x - 21, -14)], '#6f716c')
        lit = sang is not None and g.t > sang + i * .09
        for k in range(8):
            y = -292 + k * 17
            g.line([(x - 6, y), (x + 6, y)], 3.4, '#ffe0a0' if lit else '#35230f', 1. if lit else .8)
        if lit:
            g.glow(x, -235, 40, '#ffcf80', .16)
    for y in (-206, -30):
        g.poly([(-w / 2 - 34, y), (w / 2 + 34, y), (w / 2 + 34, y + 13), (-w / 2 - 34, y + 13)], '#5d4530')


@asset('HC-PRP-993', 'New stone with a short inscription', era='CQ', basis='plain stone slab, strokes only')
def stone(g):
    g.ellipse(0, 4, 150, 14, '#2a2118', outline=False)
    g.poly([(-104, 0), (-98, -330), (-60, -356), (62, -358), (100, -328), (106, 0)], '#a7a498')
    g.poly([(-86, -8), (-80, -316), (-52, -336), (54, -338), (82, -314), (88, -8)], '#b9b6a9', outline=False)
    r = random.Random('stone')
    for i in range(3):
        y = -290 + i * 74
        for j in range(5):
            a = r.choice((0, 0, 90, 60, -50)) * math.pi / 180
            x, q, d = r.uniform(-24, 24), y + r.uniform(-18, 18), r.uniform(15, 26)
            g.line([(x - d * math.cos(a), q - d * math.sin(a)), (x + d * math.cos(a), q + d * math.sin(a))], 6, '#4b4a44')


@asset('HC-PRP-994', 'The spade, held at a slant', era='CQ', basis='HC-PRP-045, leaning away from the face', w=90, h=360, held=True)
def leaning(g, held=True, mon=1, nua=False, tilt=17.):
    with upright(g, tilt, held):
        with g.at(0, 196, scale=.93):
            get(SPADE)(g, held=False, cam_dat=False, mon=mon, nua=nua)


def canal(id, title, look='cq_ngay_gio', troi='trua', **o):
    return Sc(id, title, 'HC-BG-038', look, 'yard', bg_opts=dict(troi=troi, **o))


def camp(id, title, look='cq_dem_vay', troi='dem'):
    return Sc(id, title, 'HC-BG-039', look, 'yard', bg_opts=dict(troi=troi))


def spf(mon):
    return {'f': ('HC-PRP-994', dict(mon=mon, tilt=10.))}


def sp(mon, **k):
    return {'f': ('HC-PRP-994', dict(mon=mon, tilt=10., **k))}


def s1():
    s = Sc('S1', 'Forty-one marks', None, 'ww1_lan_dem', 'room')
    s.prop('HC-PRP-991', **CAN, dem=.24)
    s.tell('This is the handle of a spade. It has forty-one marks on it. In 246 BC, in China, the man who carved them was arrested. They said it was a secret code.', 'AT', at=(960, 540, 1.), cam=PUSH, wait=.6, post=.5)
    s.tell('They were right.', 'AT', at=(960, 540, 1.7), wait=.5, post=1.2)
    s.amb(WIND, -8)
    s.music(OPEN, -3, fade_in=1.)
    return s.cut('sand')


def s2():
    s = Sc('S2', 'The white ground', 'HC-BG-930', 'cq_ngay_gio', 'outdoor')
    s.who('KANG', KANG, 860, -1, 'stand', V['KANG'], hold=sp(1))
    s.who('WEN', BOY, 610, 1, 'stand', V['WEN'])
    s.who('Z', 'HC-CHR-053', 1600, -1, 'stand', None, y=622, scale=.36, z=-60)
    s.crowd(['HC-CHR-051'], 16, 1030, 2050, 700, 770, ['HC-MOT-069'], faces=-1, seed=4, s0=.36, s1=.50, dim=.12)
    s.tell(['The state of Qin wanted a canal. More than a hundred kilometres of it, through ground so salty that even the weeds had given up.',
            'An engineer stood on a hill and pointed. And thousands of people began to dig.'], 'WS', on=['WEN', 'Z'], cam=CRANE_DOWN, wait=.8, do=[(6.2, 'Z', 'gesture', 'HC-MOT-030')], post=.8)
    s.card('WHERE THE WATER STANDS', 'A story from ancient China', 1., 8., y=230)
    s.talk(('WEN', 'When will it be finished?', dict(wait=.2)),
           ('KANG', 'How old are you?', dict(wait=.4)),
           ('WEN', 'Twelve.', dict(wait=.1)),
           ('KANG', 'Then it will be finished when you are old enough to argue with your wife.', dict(wait=.5)),
           ('WEN', 'I am not getting married.', dict(wait=.3, emo='firm')),
           ('KANG', 'Then it may take a little longer.', dict(wait=.7, post=1.3)), wide='MS', every=20)
    s.amb(WIND, -2).amb(SITE, -6)
    return s


def s3():
    s = canal('S3', 'The only thing that cannot lie')
    s.who('KANG', KANG, 1090, -1, 'stand', V['KANG'], hold=sp(1))
    s.who('WEN', BOY, 660, 1, 'stand', V['WEN'])
    s.prop(BOWL, 860, 895, z=8, chi='ca')
    s.shot('MLS', on=['WEN', 'KANG'], lines=[('KANG', 'You carry baskets all day, so today you get a lesson. Put your eye here, and look across the top.', dict(wait=.4))], do=[(0, 'KANG', 'look', 'WEN'), (0, 'WEN', 'look', 'KANG'), ('L0+2.6', 'WEN', 'look', (860, 780)), ('L0e-.5', 'WEN', 'base', 'HC-MOT-007')], post=.5)
    s.shot('MCU', on='KANG', lines=[('KANG', 'The surveyor can be wrong. I can be wrong. Water is always flat. It is the only thing here that cannot lie.', dict(wait=.4))], do=[(0, 'KANG', 'look', 'WEN'), ('L0+3.4', 'KANG', 'look', (860, 780))])
    s.shot('MS', on=['WEN', 'KANG'], lines=[('WEN', 'What are you carving?', dict(wait=2.6)), ('KANG', 'My diary. Today it was hot.', dict(wait=.4))], do=[(0, 'KANG', 'gesture', 'HC-MOT-070'), (0, 'WEN', 'base', 'HC-MOT-016'), (.5, 'WEN', 'look', 'KANG'), ('L1', 'KANG', 'look', 'WEN')], sfx=[(.6, CARVE, 0), (1.4, CARVE, -1)])
    s.shot('MCU', on='WEN', lines=[('WEN', 'It was hot, and that is only one mark?', dict(wait=.4))], do=[(0, 'WEN', 'look', 'KANG'), ('L0', 'WEN', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='KANG', lines=[('KANG', 'It was not that hot.', dict(wait=.5))], do=[(0, 'KANG', 'look', 'WEN')], post=1.)
    s.amb(SITE, -5)
    s.music(SONG, -5, t0='S2', fade_in=1.)
    return s


def s4():
    s = canal('S4', 'The ruler has lost weight', 'med_lang_chieu', 'chieu')
    s.who('FEI', FEI, 1130, -1, 'cold', V['FEI'], hold={'f': RULER})
    s.who('KANG', KANG, 800, 1, 'stand', V['KANG'], hold=sp(1))
    s.who('WEN', BOY, 520, 1, 'stand', V['WEN'])
    s.who('X', 'HC-CHR-053', 1370, -1, 'stand', None, z=-8)
    s.tell('Every evening, Surveyor Fei came along with the official ruler. He was very fast, he was very clean, and he was always pleased.', 'FS', on=['KANG', 'X'], cam=SLIDE, wait=.5, do=[(0, 'KANG', 'look', 'FEI'), (0, 'WEN', 'look', 'FEI'), (2., 'FEI', 'look', (1240, 900)), (4.6, 'FEI', 'look', 'X')], sfx=[(1., WOOD, -4), (2.2, WOOD, -4), (3.4, WOOD, -4)], post=.4)
    s.shot('MCU', on='FEI', lines=[('FEI', 'The next gang did thirty lengths today. Yours did twenty-seven.', dict(wait=.3))], do=[(0, 'FEI', 'look', 'KANG')])
    s.hush('CU', 'KANG', 2.4, do=[(0, 'KANG', 'look', (1180, 520)), (1.4, 'KANG', 'emo', 'HC-MOT-061')])
    s.shot('MS', on=['KANG', 'FEI'], lines=[('KANG', 'The ruler has lost weight.', dict(wait=.2)), ('FEI', 'I beg your pardon?', dict(wait=.5))], do=[(0, 'KANG', 'look', (1180, 520)), ('L1', 'KANG', 'look', 'FEI'), (0, 'FEI', 'look', 'KANG')], post=.4)
    s.shot('MCU', on='KANG', lines=[('KANG', 'I said you have lost weight, sir.', dict(wait=.3))], do=[(0, 'KANG', 'look', 'FEI'), ('L0', 'KANG', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('CU', on='FEI', lines=[('FEI', 'It is the walking.', dict(wait=.7))], do=[(0, 'FEI', 'look', 'KANG'), ('L0', 'FEI', 'emo', 'HC-MOT-052')], post=.7)
    s.shot('MS', on=['WEN', 'KANG'], lines=[('WEN', 'Can wood shrink?', dict(wait=.3)), ('KANG', 'Not in a straight line.', dict(wait=.6))], do=[(-.2, 'FEI', 'hide'), (-.2, 'X', 'hide'), (0, 'KANG', 'face', -1), (0, 'KANG', 'look', 'WEN'), (0, 'WEN', 'look', 'KANG')], post=1.)
    s.amb(SITE, -7).amb(BIRDS, -9)
    return s


def s5():
    s = camp('S5', 'A very expensive trick')
    s.who('SU', SU, 860, -1, 'stand', V['SU'])
    s.who('TONG', TWIN, 640, 1, 'stand', V['TONG'])
    s.who('BAO', TWIN, 440, 1, 'sit_floor', V['BAO'])
    s.who('KANG', KANG, 1200, -1, 'sit_floor', V['KANG'])
    s.who('WEN', BOY, 1400, -1, 'sit_floor', None)
    s.shot('MLS', on=['BAO', 'SU'], lines=[('TONG', 'Have you heard? The man on the hill was sent by the state of Han! It\'s a trick! We are supposed to dig until we fall over!', dict(wait=.3))], do=[(0, 'TONG', 'look', 'BAO'), ('L0', 'TONG', 'gesture', 'HC-MOT-073'), ('L0+2.', 'TONG', 'look', 'SU'), (0, 'SU', 'look', 'TONG')], post=.3)
    s.tell(['It was true. Han was small, and next door. It had sent its best engineer to sell Qin a canal so enormous that there would be no strength left for a war.',
            'When the king of Qin found out, he wanted the man dead. The man said: I came as a spy, but the water will be real.', 'The king did the sums. The digging went on. But everybody now knew that there were people from Han on the canal.'], 'AT', at=(1010, 690, 1.3), cam=PUSH, wait=.3,
           do=[(0, 'KANG', 'look', (1080, 900)), (1., 'TONG', 'look', 'KANG'), (1.4, 'SU', 'look', 'KANG'), (2., 'WEN', 'look', 'KANG'), (6., 'BAO', 'look', 'KANG')], post=.5)
    s.shot('MS', on=['BAO', 'TONG'], lines=[('BAO', 'So who... who are we digging for?', dict(wait=.4))], do=[(0, 'BAO', 'look', 'TONG'), ('L0+1.', 'BAO', 'look', 'SU')])
    s.shot('MCU', on='SU', lines=[('SU', 'For your bowl. Eat.', dict(wait=.4))], do=[(0, 'SU', 'look', 'BAO')], sfx=[(.1, POT, 2)], post=.4)
    s.shot('MCU', on='KANG', lines=[('KANG', 'I am from Han as well. If we are all supposed to fall over, I promise to go first.', dict(wait=.7))], do=[(0, 'KANG', 'look', 'TONG'), ('L0+2.', 'KANG', 'emo', 'HC-MOT-052')], post=1.)
    s.amb(FIRE, -3).amb(NIGHT, -7).amb(RIVER, -10)
    return s


def s6():
    s = Sc('S6', 'It cannot have been that hot', 'HC-BG-017', 'cq_dem_vay', 'hut', bg_opts=dict(den=False, mam=False))
    s.who('WEN', BOY, 830, 1, 'sit_floor', V['WEN'])
    s.prop(SPADE, 1060, 893, z=5, mon=5, held=False, cam_dat=False)
    s.prop('HC-PRP-991', **CAN, t0='S1', t1='S2', dem=.16, nen='#2c3550')
    s.shot('MLS', on='WEN', dx=100, dur=4., cam=PUSH, do=[(0, 'WEN', 'look', (900, 1000)), (1.4, 'WEN', 'look', (1060, 640))], sfx=[(.2, SNORE, -4), (3., SNORE, -5)])
    s.shot('AT', at=(960, 540, 1.), lines=[('WEN', 'One. Two. Three. Four...', dict(wait=.6, tone='quiet'))], post=.6)
    s.shot('CU', on='WEN', lines=[('WEN', '... Forty-one.', dict(wait=.3, tone='quiet')), ('WEN', 'It cannot have been hot that often.', dict(wait=1.1, tone='quiet'))], do=[(0, 'WEN', 'look', (1060, 640)), ('L1', 'WEN', 'emo', 'HC-MOT-057')], post=1.2)
    s.amb(NIGHT, -5).amb(HEART, -12, t0='S1')
    return s


def s7():
    s = Sc('S7', 'A bun', 'HC-BG-012', 'cq_som_mai', 'office')
    s.who('FEI', FEI, 1130, -1, 'cold', V['FEI'], hold={'f': RULER})
    s.who('WEN', BOY, 840, 1, 'stand', V['WEN'])
    s.tell('The next morning, Surveyor Fei gave the boy a steamed bun, and asked him how he was. Nobody had asked him that since spring.', 'FS', on=['WEN', 'FEI'], cam=PUSH, wait=.4, do=[(0, 'FEI', 'look', 'WEN'), (.6, 'FEI', 'gesture', 'HC-MOT-028'), (1.2, 'WEN', 'gesture', 'HC-MOT-029'), (2., 'WEN', 'look', 'FEI'), (2., 'WEN', 'emo', 'HC-MOT-052')], sfx=[(4., CHEW, -3), (6., CHEW, -3)], post=.4)
    s.talk(('FEI', 'You see everything, don\'t you? Has anybody in your gang been doing anything unusual?', dict(emo='smile', wait=.2)),
           ('WEN', 'Kang writes his diary on his spade. But it is only marks.', dict(wait=.5)),
           ('FEI', 'Are the marks all the same distance apart?', dict(wait=1.3, emo='doubt')),
           ('WEN', 'Oh, yes. Much better than on yours.', dict(wait=.3, emo='smile', hear='surprised', post=.3)), wide=None, every=20)
    s.hush('CU', 'FEI', 2.8, do=[(0, 'FEI', 'look', 'WEN'), (.9, 'FEI', 'look', (1210, 520)), (.9, 'FEI', 'emo', 'HC-MOT-056')])
    s.shot('MCU', on='FEI', lines=[('FEI', 'You are a very helpful boy. Have another bun.', dict(wait=.5, tone='quiet'))], do=[(0, 'FEI', 'look', 'WEN'), ('L0', 'FEI', 'emo', 'HC-MOT-052')], post=1.)
    s.amb(SITE, -14).amb(BIRDS, -8)
    s.quiet('S5', 'S5e')
    return s


def s8():
    s = canal('S8', 'The water you did not measure')
    s.who('KANG', KANG, 900, 1, 'stand', V['KANG'], hold=sp(5))
    s.who('FEI', FEI, 1200, -1, 'cold', V['FEI'], hold={'f': RULER})
    s.who('G1', SOLDIER, 1400, -1, 'stand', None)
    s.who('G2', SOLDIER, 1530, -1, 'stand', None, y=888, z=-5)
    s.who('WEN', BOY, 520, 1, 'stand', V['WEN'])
    s.prop(SPADE, 990, 902, z=12, mon=5, held=False, t0='S4')
    s.shot('MLS', on=['KANG', 'G1'], lines=[('FEI', 'What does the code mean?', dict(wait=.6))], do=[(0, 'KANG', 'look', 'FEI'), (0, 'FEI', 'look', (960, 700)), ('L0', 'FEI', 'look', 'KANG'), (0, 'WEN', 'look', 'FEI')], post=.3)
    s.shot('MCU', on='KANG', lines=[('KANG', 'It means where the water will stand, sir.', dict(wait=.5))], do=[(0, 'KANG', 'look', 'FEI')])
    s.shot('MCU', on='FEI', lines=[('FEI', 'What water?', dict(wait=.3))], do=[(0, 'FEI', 'look', 'KANG'), ('L0', 'FEI', 'emo', 'HC-MOT-061')])
    s.shot('CU', on='KANG', lines=[('KANG', 'The water you did not measure.', dict(wait=.5))], do=[(0, 'KANG', 'look', 'FEI')], post=.9)
    s.shot('FS', on=['WEN', 'FEI'], dur=4.4, do=[(0, 'KANG', 'drop', 'f'), (.4, 'KANG', 'face', -1), (.6, 'KANG', 'look', 'WEN'), (1., 'KANG', 'emo', 'HC-MOT-052'), (1.4, 'KANG', 'gesture', 'HC-MOT-030'), (2.6, 'WEN', 'emo', 'HC-MOT-055')], sfx=[(.1, DIG, 3)])
    s.shot('MCU', on='WEN', lines=[('WEN', 'Kang! I was only... I was only telling him about you!', dict(wait=.4))], do=[(0, 'WEN', 'look', 'KANG'), ('L0', 'WEN', 'emo', 'HC-MOT-055')], post=.6)
    s.tell('He did not answer. All around them, a thousand spades went on digging. They hadn\'t even slowed down.', 'WS', on=['WEN', 'G2'], cam=PULL, wait=1.2, do=[(0, 'KANG', 'face', 1), (.4, 'FEI', 'face', 1), (.6, 'KANG', 'move', 1330, dict(dur=6., gait='HC-MOT-018')), (.2, 'G1', 'face', 1), (.2, 'G2', 'face', 1), (.3, 'FEI', 'move', 1600, dict(dur=6., gait='HC-MOT-018')), (.2, 'G1', 'move', 1800, dict(dur=6., gait='HC-MOT-018')), (.2, 'G2', 'move', 1930, dict(dur=6., gait='HC-MOT-018'))], post=1.4)
    s.amb(SITE, -3)
    return s.cut('earth')


def s9():
    s = camp('S9', 'Your mouth')
    s.who('SU', SU, 900, -1, 'stand', V['SU'])
    s.who('TONG', TWIN, 650, 1, 'stand', V['TONG'])
    s.who('BAO', TWIN, 450, 1, 'sit_floor', V['BAO'])
    s.prop(SPADE, 990, 896, z=4, mon=5, held=False, cam_dat=False, t1='S1')
    s.tell('The spade went onto the firewood. That night, the cook picked it up. Her name was Su. She looked at the marks for a while.', 'MLS', on=['TONG', 'SU'], cam=PUSH, wait=.4, do=[(0, 'SU', 'face', 1), (0, 'SU', 'look', (990, 760)), (3., 'SU', 'gesture', 'HC-MOT-029')], post=.5)
    s.shot('MS', on=['TONG', 'SU'], lines=[('TONG', 'That is a spy code! Chop it up!', dict(wait=.2)), ('SU', 'And what will you dig with tomorrow? Your mouth?', dict(wait=.3))], do=[(0, 'SU', 'hold', sp(5)), (0, 'SU', 'face', -1), (0, 'TONG', 'look', 'SU'), (0, 'SU', 'look', 'TONG'), ('L0', 'TONG', 'gesture', 'HC-MOT-030')])
    s.shot('MCU', on='BAO', lines=[('BAO', 'He would be... quicker.', dict(wait=.6))], do=[(0, 'BAO', 'look', 'TONG'), ('L0', 'BAO', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('MCU', on='TONG', lines=[('TONG', 'But you are the cook!', dict(wait=.2))], do=[(0, 'TONG', 'look', 'SU')])
    s.shot('MCU', on='SU', lines=[('SU', 'If a gang is one short, the whole gang gets punished. So now I dig. And if you want porridge, learn to cook.', dict(wait=.3))], do=[(0, 'SU', 'look', 'TONG'), ('L0', 'SU', 'emo', 'HC-MOT-063')], post=1.)
    s.amb(FIRE, -3).amb(NIGHT, -8)
    return s


def s10():
    s = canal('S10', 'A ruler', 'ww2_pho_mua', 'mua', nuoc=.4, nguoi=False)
    s.who('SU', SU, 960, 1, 'stand', V['SU'], hold=sp(5))
    s.who('BAO', TWIN, 690, 1, 'stand', V['BAO'])
    s.prop('HC-PRP-991', **CAN, t0='S1', t1='S2', nuoc=(.2, 2.6), nen='#4b4338')
    s.tell('Then it rained for nine days. Where they had dug by the ruler, the water lay down and stayed there. Where Kang had dug, it was quietly leaving.', 'FS', on=['BAO', 'SU'], cam=PUSH, wait=.8, do=[(0, 'SU', 'look', (1300, 900)), (3., 'SU', 'look', (900, 1000)), (0, 'BAO', 'look', (400, 960))], post=.6)
    s.hush('AT', None, 4.4, at=(960, 540, 1.), sfx=[(.2, SPLASH, 0)])
    s.shot('CU', on='SU', lines=[('SU', 'You idiot.', dict(wait=.8, tone='quiet')), ('SU', 'You lovely idiot. It is a ruler. He carved a ruler.', dict(wait=.9))], do=[(0, 'SU', 'look', (1010, 800)), ('L1', 'SU', 'emo', 'HC-MOT-062')], post=.5)
    s.shot('MS', on=['BAO', 'SU'], lines=[('BAO', 'Then what is... what is the surveyor\'s ruler?', dict(wait=.3)), ('SU', 'That one is for reports.', dict(wait=.6))], do=[(0, 'BAO', 'look', 'SU'), ('L0', 'SU', 'face', -1), ('L0', 'SU', 'look', 'BAO')], post=1.2)
    s.amb(RAIN, -1).amb(DRIP, -8)
    s.quiet('S1', 'S1e')
    return s


def s11():
    s = Sc('S11', 'One joint', 'HC-BG-012', 'ww1_lan_dem', 'office')
    s.who('FEI', FEI, 960, 1, 'stand', V['FEI'], hold={'f': (RULER, dict(lung=1., khop=0.))}, emo='worried')
    s.shot('MLS', on='FEI', dx=60, dur=3.6, cam=PUSH, do=[(0, 'FEI', 'look', (1560, 620)), (1.8, 'FEI', 'look', (1040, 560))], sfx=[(.2, HORSE, -4)])
    s.shot('MCU', on='FEI', lines=[('FEI', 'Seventy this year. They want seventy, so it has to be seventy.', dict(wait=.3, tone='quiet'))], do=[(0, 'FEI', 'look', (1040, 560)), ('L0', 'FEI', 'emo', 'HC-MOT-056')], post=.4)
    s.shot('CU', on='FEI', lines=[('FEI', 'The ground cannot get any longer. But a ruler can get a little shorter.', dict(wait=.5, tone='quiet')), ('FEI', 'One joint. Who does that hurt?', dict(wait=.7, tone='quiet'))], do=[(0, 'FEI', 'look', (1100, 700)), ('L1', 'FEI', 'look', (1500, 560))], sfx=[(.1, CARVE, 0)], post=1.3)
    s.amb('HC-SFX-141', -4).amb(NIGHT, -9)
    s.music(LOWT, -6, fade_in=1.)
    return s


def s12():
    s = camp('S12', 'Everything twice')
    s.who('SU', SU, 1010, -1, 'stand', V['SU'], hold=sp(5))
    s.who('TONG', TWIN, 720, 1, 'sit_floor', V['TONG'])
    s.who('BAO', TWIN, 500, 1, 'sit_floor', V['BAO'])
    s.who('E1', D1, 1290, -1, 'sit_floor', None)
    s.who('E2', D3, 1480, -1, 'sit_floor', None)
    s.who('WEN', BOY, 1760, -1, 'stand', None, z=-12, emo='sad')
    s.tell('So they dug everything twice. In the daytime, by the ruler, for Surveyor Fei. At night, by the marks, for the water.', 'WS', on=['BAO', 'WEN'], cam=SLIDE, wait=.4, do=[(0, 'SU', 'gesture', 'HC-MOT-073'), (0, 'WEN', 'look', 'SU')], post=.3)
    s.shot('MCU', on='TONG', lines=[('TONG', 'Twice? We only get paid once!', dict(wait=.2))], do=[(0, 'TONG', 'look', 'SU')])
    s.shot('MCU', on='SU', lines=[('SU', 'In ten years, somebody will walk along this canal. Do you want them to swear at us?', dict(wait=.3))], do=[(0, 'SU', 'look', 'TONG')])
    s.shot('MCU', on='BAO', lines=[('BAO', 'In ten years... I would like somebody to walk along here, and have a drink.', dict(wait=.7))], do=[(0, 'BAO', 'look', (760, 1000)), ('L0+2.4', 'BAO', 'look', 'SU')], post=.6)
    s.shot('MS', on=['TONG', 'SU'], lines=[('SU', 'There you are. He is slow, but there is water in it.', dict(wait=.4))], do=[(0, 'SU', 'look', 'BAO'), ('L0', 'SU', 'emo', 'HC-MOT-052'), ('L0+1.4', 'TONG', 'look', 'BAO')], post=.6)
    s.hush('MCU', 'WEN', 2.8, do=[(0, 'WEN', 'look', 'SU'), (1.2, 'WEN', 'look', (1700, 1000))])
    s.amb(FIRE, -5).amb(FROGS, -9)
    s.music(SONG, -6, t0='S0', fade_in=1.)
    return s


def s13():
    s = Sc('S13', 'Until the sun is up', 'HC-BG-034', 'cq_som_mai', 'outdoor', bg_opts=dict(troi='som', lua=False))
    s.who('SU', SU, 1330, -1, 'stand', V['SU'], hold=sp(5))
    s.who('WEN', BOY, 1060, 1, 'stand', V['WEN'], emo='sad')
    s.shot('MS', on=['WEN', 'SU'], lines=[('WEN', 'It is my fault that they took him.', dict(wait=1., tone='quiet')), ('SU', 'Yes.', dict(wait=.8))], do=[(0, 'WEN', 'look', (1140, 1000)), (0, 'SU', 'look', 'WEN')], post=.8)
    s.shot('MCU', on='WEN', lines=[('WEN', 'Aren\'t you... aren\'t you going to say that it isn\'t?', dict(wait=.5, tone='quiet'))], do=[(0, 'WEN', 'look', 'SU'), ('L0', 'WEN', 'emo', 'HC-MOT-055')], post=.3)
    s.shot('MCU', on='SU', lines=[('SU', 'If it is, it is.', dict(wait=.5)), ('SU', 'Fill the bowl. Hold it so that the water does not move. When the sun is up, we will talk again.', dict(wait=.8, tone='quiet'))], do=[(0, 'SU', 'look', 'WEN'), ('L1', 'SU', 'emo', 'HC-MOT-062')], post=.5)
    s.tell(['He held it until his arms shook. She never did say that she forgave him.', 'But from then on, there was a second bowl at her fire, and nobody else was allowed to touch it.'], 'FS', on=['WEN', 'SU'], cam=PULL, wait=.7, do=[(0, 'WEN', 'base', 'HC-MOT-011'), (0, 'WEN', 'look', (1130, 700))], post=1.3)
    s.amb(RIVER, -4).amb(BIRDS, -5)
    return s


def s14():
    s = canal('S14', 'Water likes to go down', 'cq_ngay_gio', 'chieu', nguoi=False)
    s.who('GUO', GUO, 820, 1, 'HC-MOT-007', V['GUO'])
    s.who('SU', SU, 1130, -1, 'stand', V['SU'], hold=sp(5))
    s.tell('In the fifth year, a message came for Su. Her mother was ill. So she gave the spade to Old Guo, a prisoner, who used to dig wells.', 'FS', on=['GUO', 'SU'], cam=PUSH, wait=.5, do=[(0, 'GUO', 'look', (900, 1000)), (0, 'SU', 'look', 'GUO')], post=.4)
    s.shot('MCU', on='GUO', lines=[('GUO', 'Sh. I am listening. ... Yes. It is down there. It is talking.', dict(wait=.3, tone='quiet'))], do=[(0, 'GUO', 'look', (880, 1000)), ('L0', 'GUO', 'emo', 'HC-MOT-052')], sfx=[(1.5, DRIP, -2)], post=.4)
    s.shot('MS', on=['GUO', 'SU'], lines=[('GUO', 'This Kang is good. But he is greedy. Water likes to go down. It does not like to be pushed.', dict(wait=1.))], do=[(0, 'GUO', 'base', 'HC-MOT-001'), (0, 'SU', 'drop', 'f'), (0, 'GUO', 'hold', sp(5, nua=True)), ('L0', 'GUO', 'look', (900, 640)), ('L0+3.', 'GUO', 'look', 'SU')], sfx=[(.3, CARVE, 0)])
    s.shot('MCU', on='SU', lines=[('SU', 'Then correct it. You are the first person who could.', dict(wait=.4))], do=[(0, 'SU', 'look', 'GUO')])
    s.shot('MCU', on='GUO', lines=[('GUO', 'Go home. Cook for your mother. Your porridge is terrible.', dict(wait=.5)), ('GUO', 'But it was always warm.', dict(wait=.8, tone='quiet'))], do=[(0, 'GUO', 'look', 'SU'), ('L1', 'GUO', 'emo', 'HC-MOT-062')], post=.7)
    s.hush('FS', ['GUO', 'SU'], 4., do=[(0, 'SU', 'face', 1), (.3, 'SU', 'move', 1620, dict(dur=5., gait='HC-MOT-017')), (.2, 'GUO', 'look', 'SU')])
    s.amb(SITE, -10).amb(WIND, -5)
    s.music(SONG, -5, t0='S2', fade_in=1.)
    return s


def s15():
    s = canal('S15', 'Do not break the marks', 'ww1_ben_cang', 'mua', nguoi=False)
    s.who('TONG', TWIN, 690, 1, 'kneel', V['TONG'], emo='afraid')
    s.who('BAO', TWIN, 930, 1, 'kneel', V['BAO'], emo='afraid')
    s.prop(SPADE, 1090, 900, z=8, mon=6, rot=74, held=False, cam_dat=False)
    s.tell('That winter, a wall of the canal came down. Two brothers were under it, and an old man, and a spade handle that held it up. For a moment.', 'AT', at=(1300, 640, 1.5), cam=PUSH, wait=1.4, do=[(0, 'TONG', 'hide'), (0, 'BAO', 'hide')], sfx=[(.1, LOW, 5), (.3, BREAK, -6)], post=1.2)
    s.shot('MLS', on=['TONG', 'BAO'], dx=90, lines=[('BAO', 'Guo! Old Guo!', dict(wait=.5))], do=[(-.2, 'TONG', 'show'), (-.2, 'BAO', 'show'), (0, 'BAO', 'look', (1500, 800)), (0, 'TONG', 'look', (1500, 800))], post=1.8)
    s.shot('MCU', on='TONG', lines=[('TONG', 'He told us to go first. Why didn\'t you argue with him? You... I always argue.', dict(wait=.5, tone='quiet'))], do=[(0, 'TONG', 'look', 'BAO'), (0, 'TONG', 'emo', 'HC-MOT-055')], post=.5)
    s.shot('MCU', on='BAO', lines=[('BAO', 'He pushed this into my hands.', dict(wait=.7, tone='quiet')), ('BAO', 'He said, don\'t break the marks.', dict(wait=.8, tone='quiet'))], do=[(0, 'BAO', 'look', (1090, 860)), ('L1', 'BAO', 'emo', 'HC-MOT-055')], post=2.)
    s.tell('They looked for him for two days. On the third day, somebody else was given his bowl.', 'AT', at=(860, 700, 1.4), cam=PULL, wait=.4, post=1.6)
    s.amb(WIND, -6)
    s.quiet('S1', 'S3e')
    return s.cut('mist')


def s16():
    s = canal('S16', 'Anything', 'med_lang_chieu', 'chieu')
    s.who('BAO', TWIN, 1010, 1, 'stand', V['BAO'], hold=spf(6))
    s.who('TONG', TWIN, 760, -1, 'stand', V['TONG'])
    s.who('E1', D1, 1300, -1, 'stand', None, hold=sp(2))
    s.who('E2', D3, 1500, -1, 'stand', None, hold=sp(1))
    s.d['cast']['E1']['hidden'] = s.d['cast']['E2']['hidden'] = True
    s.tell('After that, the two of them changed places. Tong hardly spoke any more. Bao measured, and nodded, and dug. It went on like that for three years.', 'FS', on=['TONG', 'BAO'], cam=PUSH, wait=.5, do=[(.3, 'BAO', 'gesture', 'HC-MOT-070'), (0, 'TONG', 'look', (500, 900))], sfx=[(1., CARVE, -2)], post=.8)
    s.tell(['Sometimes the gang on the left came over and asked about the marks. Then the gang beyond them.', 'Bao never knew how to say no. He let them hold their handles against his, and copy.'], 'MLS', on=['BAO', 'E2'], wait=.4, do=[(-.2, 'E1', 'show'), (-.2, 'E2', 'show'), (0, 'E1', 'look', 'BAO'), (0, 'E2', 'look', 'BAO'), (0, 'BAO', 'look', 'E1'), (3., 'E1', 'gesture', 'HC-MOT-070')], sfx=[(4., CARVE, -3), (6., CARVE, -4)], post=.6)
    s.shot('MS', on=['TONG', 'BAO'], lines=[('TONG', 'Say something.', dict(wait=.5)), ('BAO', 'What?', dict(wait=.6)), ('TONG', 'Anything. I have run out.', dict(wait=.7, tone='quiet'))], do=[(-.2, 'E1', 'hide'), (-.2, 'E2', 'hide'), ('L0', 'TONG', 'face', 1), ('L0', 'TONG', 'look', 'BAO'), ('L1', 'BAO', 'face', -1), ('L1', 'BAO', 'look', 'TONG')], post=.6)
    s.shot('MCU', on='BAO', lines=[('BAO', 'He snored. Old Guo. In tune.', dict(wait=1.2))], do=[(0, 'BAO', 'look', 'TONG'), ('L0', 'BAO', 'emo', 'HC-MOT-062')], post=.2)
    s.hush('MCU', 'TONG', 3., do=[(0, 'TONG', 'look', 'BAO'), (.4, 'TONG', 'emo', 'HC-MOT-052'), (1.8, 'TONG', 'emo', 'HC-MOT-055')])
    s.amb(SITE, -6)
    s.music(SONG, -3, fade_in=1.)
    return s


def s17():
    s = Sc('S17', 'Stand up straight', 'HC-BG-012', 'ww1_van_phong', 'office')
    s.who('MAN', CLERK, 860, 1, 'formal', V['MAN'])
    s.who('FEI', FEI, 1160, -1, 'cold', V['FEI'], hold={'f': (RULER, dict(lung=.6))})
    s.tell('And the boy? The boy had stayed, and grown, and learnt to write. In the ninth year of the canal, Wen was twenty-one years old, and he worked for Surveyor Fei.', 'FS', on=['MAN', 'FEI'], cam=PUSH, wait=.5, do=[(0, 'MAN', 'look', 'FEI'), (0, 'FEI', 'look', 'MAN')], post=.5)
    s.shot('MCU', on='FEI', lines=[('FEI', 'You come from the mud. That is why I chose you. Mud forgets everything. A book remembers what we tell it.', dict(wait=.3))], do=[(0, 'FEI', 'look', 'MAN'), ('L0', 'FEI', 'emo', 'HC-MOT-052')], post=.3)
    s.shot('MCU', on='MAN', lines=[('MAN', 'This ruler is one joint short, sir.', dict(wait=.9, tone='quiet'))], do=[(0, 'MAN', 'look', (1090, 560)), ('L0+1.', 'MAN', 'look', 'FEI')], post=.5)
    s.shot('MCU', on='FEI', lines=[('FEI', 'Then stand up very straight, and it will not show.', dict(wait=.6))], do=[(0, 'FEI', 'look', 'MAN')], post=.6)
    s.tell('He looked at the number for a while. Then he wrote it down, exactly as he had been told.', 'CU', on='MAN', wait=.8, do=[(0, 'MAN', 'look', (900, 900)), ('L0+2.6', 'MAN', 'gesture', 'HC-MOT-031'), (0, 'MAN', 'emo', 'HC-MOT-054')], sfx=[('L0e-.6', BRUSH, 2)], post=1.4)
    s.amb('HC-SFX-023', -14).amb(BIRDS, -10)
    return s


def s18():
    s = Sc('S18', 'Burn them', 'HC-BG-011', 'cq_kho_thoc', 'store', bg_opts=dict(hang=False))
    s.prop('HC-PRP-992', 1180, 880, z=-20, t1='S3')
    s.prop('HC-PRP-992', 1180, 880, z=-20, sang=1.4, t0='S3')
    s.who('FEI', FEI, 860, -1, 'cold', V['FEI'])
    s.who('MAN', CLERK, 590, 1, 'formal', V['MAN'], hold={'f': ('HC-PRP-159', dict(mau='lua'))})
    s.shot('MS', on=['MAN', 'FEI'], lines=[('FEI', 'Important people are coming for the opening. Burn every spade that has been scribbled on.', dict(wait=.4))], do=[(0, 'FEI', 'look', 'MAN'), (0, 'MAN', 'look', 'FEI')])
    s.shot('MCU', on='MAN', lines=[('MAN', 'How many are there?', dict(wait=.4))], do=[(0, 'MAN', 'look', 'FEI')])
    s.shot('MCU', on='FEI', lines=[('FEI', 'A handful. What does a digger know about carving?', dict(wait=.3))], do=[(0, 'FEI', 'look', 'MAN')], post=.6)
    s.tell(['He turned over the first one. Then the second. Then he stopped, and held up the light.', 'Every handle. The same marks, at the same height. Hundreds of them.'], 'WS', on=['MAN'], dx=330, cam=PULL, wait=1., do=[(-.2, 'FEI', 'hide'), (0, 'MAN', 'look', (1180, 640)), (2., 'MAN', 'emo', 'HC-MOT-059'), (.4, 'MAN', 'move', 720, dict(dur=1.6))], post=.4)
    s.hush('AT', None, 3.6, at=(1240, 660, 2.4), cam=SLIDE)
    s.amb('HC-SFX-027', -3).amb('HC-SFX-035', -8)
    s.music(LINK, -4, t0='S3', fade_in=.6)
    return s


def s19():
    s = Sc('S19', 'Start with the short ones', 'HC-BG-011', 'cq_kho_thoc', 'store', bg_opts=dict(dem=True, hang=False))
    s.prop('HC-PRP-992', 1430, 878, z=-20, n=18, w=880)
    s.who('MAN', CLERK, 700, 1, 'formal', V['MAN'], hold={'f': ('HC-PRP-159', dict(mau='lua'))})
    s.who('KANG', KANG2, 1060, -1, 'sit_floor', V['KANG'])
    s.prop(SPADE, 1160, 893, z=5, mon=6, held=False, cam_dat=False, bong=.8)
    s.d['cast']['KANG']['hidden'] = True
    s.shot('MCU', on='MAN', lines=[('KANG', 'If you are going to burn them, start with the short ones. They catch faster.', dict(wait=1.))], do=[(0, 'MAN', 'look', (1000, 640)), ('L0+.6', 'MAN', 'emo', 'HC-MOT-059'), ('L0+.6', 'MAN', 'look', (1060, 720))], post=.8)
    s.shot('MLS', on=['MAN', 'KANG'], lines=[('MAN', 'Kang.', dict(wait=1.4, tone='quiet'))], do=[(-.3, 'KANG', 'show'), (0, 'KANG', 'look', 'MAN'), (0, 'MAN', 'look', 'KANG')], post=.7)
    s.shot('MCU', on='KANG', lines=[('KANG', 'They let the engineer finish his canal. After that, they could hardly hang a man for his spade. So I got the shed.', dict(wait=.4))], do=[(0, 'KANG', 'look', 'MAN')], post=.4)
    s.shot('CU', on='MAN', lines=[('MAN', 'I am the boy who told them.', dict(wait=1.4, tone='quiet'))], do=[(0, 'MAN', 'look', 'KANG'), (0, 'MAN', 'emo', 'HC-MOT-055')], post=1.)
    s.shot('CU', on='KANG', lines=[('KANG', 'I know. You were twelve.', dict(wait=.9, tone='quiet'))], do=[(0, 'KANG', 'look', 'MAN'), ('L0', 'KANG', 'emo', 'HC-MOT-062')], post=1.8)
    s.shot('MLS', on=['MAN', 'KANG'], lines=[('MAN', 'There are hundreds of them. Did you do that?', dict(wait=.3)), ('KANG', 'I was in prison. Ask the cook.', dict(wait=.6))], do=[(0, 'KANG', 'look', 'MAN'), (0, 'MAN', 'look', (1430, 660)), ('L1', 'MAN', 'look', 'KANG')], post=1.)
    s.amb('HC-SFX-035', -6).amb(NIGHT, -9)
    s.quiet('S3', 'S4e')
    return s


def s20():
    s = Sc('S20', 'Nine pieces', 'HC-BG-012', 'cq_som_mai', 'office')
    s.who('MAN', CLERK, 860, 1, 'formal', V['MAN'])
    s.who('FEI', FEI, 1160, -1, 'stand', V['FEI'], emo='worried')
    s.prop(STOOL, 1164, z=-6, cao=94, w=104)
    s.prop('HC-PRP-020', 1010, 893, z=9, den=False)
    s.shot('MS', on=['MAN', 'FEI'], lines=[('MAN', 'I went through your firewood, sir. Nine pieces of ruler. One for every year.', dict(wait=.7))], do=[(0, 'MAN', 'look', 'FEI'), (0, 'FEI', 'look', (1010, 820)), ('L0', 'MAN', 'gesture', 'HC-MOT-028')], sfx=[('L0+.6', WOOD, 0)], post=.6)
    s.shot('MCU', on='FEI', lines=[('FEI', 'If you tell anyone, they will kill us both. You wrote it down.', dict(wait=.9, tone='quiet'))], do=[(0, 'FEI', 'look', 'MAN'), ('L0', 'FEI', 'emo', 'HC-MOT-057')], post=.4)
    s.shot('MCU', on='MAN', lines=[('MAN', 'The last time I told somebody something, it went badly.', dict(wait=.6)), ('MAN', 'So I will not say a word. I will wait for the water to say it.', dict(wait=.5))], do=[(0, 'MAN', 'look', 'FEI'), ('L1', 'MAN', 'emo', 'HC-MOT-063')], post=.5)
    s.shot('MCU', on='FEI', lines=[('FEI', 'They wanted seventy. Every year, they wanted seventy.', dict(wait=.5, tone='quiet'))], do=[(0, 'FEI', 'look', (1060, 900))], post=.4)
    s.shot('MLS', on=['MAN', 'FEI'], lines=[('MAN', 'I know, sir. I wrote it down.', dict(wait=2.4, tone='quiet'))], post=1.2, cam=PULL, do=[(0, 'FEI', 'look', 'MAN'), (.8, 'FEI', 'base', 'HC-MOT-005'), (1.4, 'FEI', 'look', (1080, 1000)), (1.4, 'FEI', 'gesture', 'HC-MOT-040')], sfx=[(.8, 'HC-SFX-166', 0)])
    s.amb(CROWD, -14).amb(BIRDS, -7)
    s.music(LOWT, -6, t0='S1', fade_in=1.)
    return s


def bank(s, xs, mon=6):
    """The diggers with their own spades."""
    for i, (x, c, f) in enumerate(xs):
        s.who(f'B{i}', c, x, f, 'stand', None, hold=sp(mon), z=-4 - i % 2, y=894 - 5 * (i % 2))


def s21():
    s = Sc('S21', 'The opening', 'HC-BG-930', 'cq_som_mai', 'outdoor')
    s.who('TONG', TWIN, 640, 1, 'stand', V['TONG'], hold=spf(6))
    s.who('BAO', TWIN, 890, -1, 'stand', V['BAO'], hold=spf(6))
    s.who('Z', 'HC-CHR-022', 1600, -1, 'stand', None, y=622, scale=.40, z=-60)
    bank(s, [(330, D4, 1), (1180, D1, -1), (1370, D2, -1), (1560, D3, -1)])
    s.crowd(['HC-CHR-045', 'HC-CHR-061', 'HC-CHR-026'], 9, 1300, 2050, 856, 884, ['HC-MOT-010'], faces=-1, seed=31, s0=.88, s1=.95, dim=.14)
    s.tell(['In the tenth year, they opened it. There were flags, and drums, and a great many clean shoes.', 'On the hill stood an old man with white hair, who had once been a spy. Nobody looked at him.', 'Surveyor Fei stood close to the road, in case he had to leave quickly.'], 'WS', on=['TONG', 'Z'], cam=CRANE_DOWN, wait=.6, sfx=[(.3, 'HC-SFX-030', 0)], post=.6)
    s.shot('MS', on=['TONG', 'BAO'], lines=[('TONG', 'If it gets past the bend, it will go anywhere.', dict(wait=.4)), ('BAO', 'We dug the bend at night. I remember. It will get past.', dict(wait=.5))], do=[(0, 'TONG', 'look', 'BAO'), (0, 'BAO', 'look', 'TONG'), ('L1+1.6', 'BAO', 'face', 1), ('L1+1.6', 'BAO', 'look', (1700, 800))], post=.9)
    s.amb(CROWD, -5).amb('HC-SFX-036', -7)
    return s


def s22():
    s = canal('S22', 'The bend', 'cq_som_mai', 'trua', nguoi=False)
    s.who('MAN', CLERK, 900, 1, 'stand', V['MAN'], hold=sp(6))
    s.who('KANG', KANG2, 640, 1, 'stick', V['KANG'], hold={'n': 'HC-PRP-019'})
    s.who('FEI', FEI, 1240, -1, 'cold', V['FEI'], emo='afraid')
    s.who('TONG', TWIN, 1500, -1, 'stand', V['TONG'], hold=spf(6))
    s.vfx('HC-VFX-032', 960, 1010, screen=False, z=40, t0=.4, t1='S2', travel=9.5, mark=.52, scale=1.05)
    s.prop('HC-PRP-991', **CAN, t0='S2', t1='S4', nuoc=(.3, 5.4), nen='#6b5a40')
    s.hush('FS', ['KANG', 'FEI'], 5.6, do=[(0, 'MAN', 'look', (1700, 960)), (0, 'KANG', 'look', (1700, 960)), (0, 'FEI', 'look', (1300, 960)), (0, 'TONG', 'look', (1300, 960))], sfx=[(.4, RIVER, -3)])
    s.tell('It came round the bend. And then it slowed down. For a moment, ten years of digging stood completely still.', 'MCU', on='FEI', wait=.4, do=[(0, 'FEI', 'look', (1100, 960)), ('L0+2.', 'FEI', 'emo', 'HC-MOT-057'), (0, 'FEI', 'gesture', 'HC-MOT-040')], post=.9)
    s.shot('AT', at=(960, 540, 1.), dur=7.4)
    s.shot('AT', at=(960, 540, 1.6), dur=4., sfx=[(.6, RIVER, 2)])
    s.shot('MS', on=['KANG', 'MAN'], lines=[('MAN', 'Kang. Your secret code works.', dict(wait=.5)), ('KANG', 'I told him. It is where the water will stand. It stands there for a moment. And then it goes.', dict(wait=.8, tone='quiet'))], do=[(0, 'MAN', 'face', -1), (0, 'MAN', 'look', 'KANG'), (0, 'KANG', 'look', 'MAN'), ('L0', 'MAN', 'emo', 'HC-MOT-062'), ('L1+2.', 'KANG', 'look', (1000, 1000))], post=.9)
    s.shot('MCU', on='FEI', lines=[('FEI', 'Who... who gave you permission to carve those?', dict(wait=.5))], do=[(0, 'FEI', 'face', 1), (0, 'FEI', 'look', 'TONG')], post=.5)
    s.shot('MCU', on='TONG', lines=[('TONG', 'The cook.', dict(wait=.9))], do=[(0, 'TONG', 'look', 'FEI'), ('L0e', 'TONG', 'emo', 'HC-MOT-052')], post=1.4)
    s.amb(RIVER, -7)
    s.quiet('S1', 'S2e')
    s.music(SONG, -1, t0='S3', fade_in=1.5)
    return s


def s23():
    s = Sc('S23', 'Very inconvenient', 'HC-BG-034', 'med_lang_chieu', 'outdoor', bg_opts=dict(troi='chieu', lua=False))
    s.who('KANG', KANG2, 1050, 1, 'sit_floor', V['KANG'])
    s.who('MAN', CLERK, 1310, -1, 'sit_floor', V['MAN'])
    s.prop(BOWL, 1180, 905, z=12, chi='thuyen', noi=60)
    s.shot('MS', on=['KANG', 'MAN'], lines=[('MAN', 'Why didn\'t you just tell me it was a ruler?', dict(wait=1.2))], do=[(0, 'KANG', 'look', (1180, 900)), (0, 'MAN', 'look', (1180, 900)), ('L0', 'MAN', 'look', 'KANG')], post=.4)
    s.shot('MCU', on='KANG', lines=[('KANG', 'Because you would have told him that as well. And then they would have burnt it, ten years too early.', dict(wait=.5))], do=[(0, 'KANG', 'look', 'MAN')], post=.9)
    s.shot('CU', on='MAN', lines=[('MAN', 'I am sorry.', dict(wait=.8, tone='quiet'))], do=[(0, 'MAN', 'look', 'KANG'), (0, 'MAN', 'emo', 'HC-MOT-055')], post=.4)
    s.shot('MCU', on='KANG', lines=[('KANG', 'You were a very honest boy. It was extremely inconvenient.', dict(wait=.7, tone='quiet'))], do=[(0, 'KANG', 'look', 'MAN'), ('L0+1.6', 'KANG', 'emo', 'HC-MOT-062')], post=1.4)
    s.amb(RIVER, -4).amb(FROGS, -9)
    return s.cut('ripple')


def s24():
    s = Sc('S24', 'A waste of stone', 'HC-BG-930', 'med_lang_chieu', 'outdoor', bg_opts=dict(xanh=False))
    s.prop('HC-PRP-993', 1130, 896, z=-4)
    s.who('MAN', CLERK, 900, 1, 'stand', V['MAN'])
    s.who('BAO', TWIN, 660, 1, 'stand', V['BAO'])
    s.who('TONG', TWIN, 440, 1, 'stand', V['TONG'])
    s.shot('MLS', on=['TONG', 'MAN'], dx=60, lines=[('BAO', 'What does it say?', dict(wait=.5)), ('MAN', 'It is the name of the canal. Zheng Guo\'s Canal.', dict(wait=.4))], do=[(0, 'BAO', 'look', (1130, 700)), (0, 'TONG', 'look', (1130, 700)), (0, 'MAN', 'look', (1130, 700)), ('L1+1.', 'MAN', 'face', -1), ('L1+1.', 'MAN', 'look', 'BAO')])
    s.shot('MCU', on='TONG', lines=[('TONG', 'The spy? ... Well. All right.', dict(wait=.5)), ('TONG', 'There are too many of us, anyway. It would be a waste of stone.', dict(wait=.5))], do=[(0, 'TONG', 'look', 'MAN')], post=.5)
    s.tell('When they had gone, he knelt down behind the stone, where nobody would look. He made one small mark. It had been a hot day.', 'FS', on=['MAN'], dx=100, wait=.8, do=[(-.2, 'TONG', 'hide'), (-.2, 'BAO', 'hide'), (0, 'MAN', 'face', 1), (.2, 'MAN', 'base', 'HC-MOT-008'), (.2, 'MAN', 'look', (1100, 860)), (2., 'MAN', 'gesture', 'HC-MOT-033')], sfx=[('L0+3.4', CHISEL, -2)], post=1.3)
    s.amb(WIND, -4).amb(RIVER, -10)
    return s.cut('mist')


def s25():
    s = Sc('S25', 'A diary', 'HC-BG-930', 'med_lang_chieu', 'outdoor', bg_opts=dict(xanh=True))
    s.who('MAN', CLERK, 1010, -1, 'stand', V['MAN'])
    s.who('KID', KID, 760, 1, 'stand', V['KID'])
    s.prop(SPADE, 1180, 905, z=6, mon=6, held=False, bong=.5)
    s.tell('Same hill. Same ground.', 'WS', on=['KID', 'MAN'], cam=PUSH, wait=1.4, do=[(0, 'MAN', 'look', (1180, 700)), (0, 'MAN', 'face', 1), (0, 'KID', 'look', (1180, 700))], post=1.2)
    s.shot('MS', on=['KID', 'MAN'], lines=[('KID', 'Sir? What are all these marks?', dict(wait=.3))], do=[(0, 'KID', 'look', (1180, 700)), (.2, 'MAN', 'face', -1), ('L0', 'KID', 'look', 'MAN'), ('L0', 'MAN', 'look', 'KID')], post=.3)
    s.shot('MCU', on='MAN', lines=[('MAN', 'It\'s a diary.', dict(wait=.7)), ('MAN', 'That day it was hot.', dict(wait=.7))], do=[(0, 'MAN', 'look', 'KID'), ('L1', 'MAN', 'emo', 'HC-MOT-052'), ('L1', 'MAN', 'look', (1180, 700))], post=.7)
    s.shot('MCU', on='KID', lines=[('KID', 'All of them?', dict(wait=.5))], do=[(0, 'KID', 'look', (1180, 700)), ('L0', 'KID', 'look', 'MAN')], post=.3)
    s.shot('MS', on=['KID', 'MAN'], lines=[('MAN', 'It was a hot ten years.', dict(wait=.9))], do=[(0, 'MAN', 'look', 'KID'), (0, 'KID', 'look', 'MAN')], post=1.6)
    s.amb(FROGS, -7).amb(RIVER, -6).amb(BIRDS, -4)
    return s


def s26():
    s = Sc('S26', 'Who dug it', 'HC-BG-930', 'med_lang_chieu', 'outdoor', bg_opts=dict(xanh=True))
    s.prop(SPADE, 1180, 905, z=6, mon=6, held=False, bong=.8)
    s.tell(['The history books tell you how long the canal was, and how many fields it watered. They tell you all about the spy.', 'About the people who dug it, they do not say anything.'], 'AT', at=(1100, 700, 1.7), cam=PULL, wait=.6, post=7.6)
    s.text('THE END', 'E-5.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5', 'E', y=970, size=46, c='#fff4dc')
    s.amb(FROGS, -8).amb(RIVER, -7)
    return s


def film():
    scenes = respell([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)], SAY)
    return make('CQ-04', 'Where the Water Stands', scenes, score=[dict(id=CLOSE, t0='S25+3', t1='S26e', gain=-1, fade_in=2., fade_out=3.)],
                chapters=[('Forty-one marks', 'S1'), ('The white ground', 'S2'), ('A very expensive trick', 'S5'), ('The water you did not measure', 'S8'), ('A ruler', 'S10'), ('Until the sun is up', 'S13'), ('Water likes to go down', 'S14'),
                          ('Stand up straight', 'S17'), ('The opening', 'S21'), ('A diary', 'S25')])


THUMB = dict(scene='S8', at=3.4, text='SECRET|CODE?', side='left', zoom=1.35, dx=320, dy=50)
SEO = dict(
    title='They Arrested Him for 41 Marks on a Spade. Ancient China',
    alt_titles=['Where the Water Stands | A Story from Ancient China', 'A Spy Sold Them a Canal. They Dug It Anyway', 'The Cook, the Spade and the 100 Kilometre Canal'],
    description="""246 BC. The state of Qin starts digging a canal more than a hundred kilometres long, through ground so salty that nothing grows on it. The engineer who designed it is a spy. His job is to keep Qin so busy with a giant hole in the ground that it has no strength left for war.

That part is real. The rest of this story belongs to people the history books did not write down.

Kang digs, and carves small marks on the handle of his spade. He says it is his diary. Wen is twelve, carries baskets, and answers questions truthfully. Surveyor Fei measures every evening with the official ruler and is always pleased. And when a man is arrested and a spade is left over, it is the cook who picks it up.

Where the Water Stands is an animated short film about one spade, six pairs of hands and ten years of digging. It is set on the Zhengguo Canal, begun around 246 BC, one of the great engineering works of ancient China. The spy, the plot and the king who let him finish the job come from the Records of the Grand Historian. Kang, Su, Wen, Old Guo, the twins and the surveyor are fiction.

New animated history stories on this channel. Subscribe if you like the people history forgot to write down.""",
    keywords=['ancient china story', 'zhengguo canal', 'qin dynasty', 'warring states period', 'ancient engineering', 'spy story', 'animated history', 'stickman animation', 'animated short film', 'historical short film', 'plot twist story', 'untold history',
              'chinese history', 'ancient canal', 'stick figure film'],
    hashtags=['#AncientChina', '#AnimatedShortFilm', '#History', '#Stickman'],
    playlist='Stickman Historical Cinema: Warring States China',
    pinned_comment='Would you have written the number down, or refused? Wen was twenty-one.')
