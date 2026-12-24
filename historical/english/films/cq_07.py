"""The Gatekeeper in the Rain. English film from historical/films/CQ-07.film.txt."""
import math
import random

from ...core.registry import asset, get
from ..kit import CRANE_DOWN, PULL, PUSH, SLIDE, Sc, film as make
from .cq_01 import CAN, respell


def pick(id, base, kieu, drop=(), era='CQ'):
    """One figure out of a character set, as a character of its own. drop: names of the parts to leave out."""
    @asset(id, f'{base} figure {kieu}', era=era, basis=f'figure {kieu} of {base}')
    def spec():
        d = dict(get(base)(kieu=kieu))
        d['wear'] = [w for w in d['wear'] if getattr(w[1], '__name__', '') not in drop]
        return d
    return id


def _belt(g, S, c='#4f6f73'):
    """A long woven belt, tied at the front."""
    a, b = S.trunk(.12, -.060), S.trunk(.12, .062 + S.b['belly'] * .8)
    g.line([a, b], S.h * .042 + g.width * 1.3, '#1d1712')
    g.line([a, b], S.h * .042, c)
    x, y = S.trunk(.11, .036)
    for d in (-.010, .014):
        g.line([(x, y), (x + S.h * d, y + S.h * .075)], S.h * .017 + g.width, '#1d1712')
        g.line([(x, y), (x + S.h * d, y + S.h * .075)], S.h * .017, c)


@asset('HC-CHR-992', 'The walker on the way out: still wearing his belt', era='CQ', basis='HC-CHR-060 with a woven belt in place of the straw rope')
def walker_belt():
    d = dict(get('HC-CHR-060')())
    d['wear'] = [(w[0], _belt, {}) if getattr(w[1], '__name__', '') == '_day_rom' else w for w in d['wear']]
    return d


GIRL, PICKLE, REN = pick('HC-CHR-994', 'HC-CHR-153', 2), pick('HC-CHR-995', 'HC-CHR-045', 10), pick('HC-CHR-996', 'HC-CHR-061', 3)
MILL, HOE = pick('HC-CHR-997', 'HC-CHR-055', 1), pick('HC-CHR-998', 'HC-CHR-045', 5)
CREW = [pick(f'HC-CHR-94{i}', 'HC-CHR-061', k) for i, k in enumerate((0, 1, 2, 4, 5))]
FOLK = [pick(f'HC-CHR-94{5 + i}', 'HC-CHR-045', k) for i, k in enumerate((0, 1, 2, 6, 9))]
MIX = [FOLK[1], CREW[2], FOLK[2], CREW[1], FOLK[0], FOLK[3], CREW[4], FOLK[4]]
PENG, LIN, OLD, RUN, WALK = 'HC-CHR-059', 'HC-CHR-049', 'HC-CHR-060', 'HC-CHR-030', 'HC-CHR-992'
V = dict(PENG='EN-09', GIRL='EN-28', PICKLE='EN-27', REN='EN-02', LIN='EN-04', RUN='EN-03', MILL='EN-12', HOE='EN-16', COUSIN='EN-08')
COW, BOLT, JAR, STONES, BOARD, CITY, ROOF, CAPE, STEPS, TOKEN = 'HC-PRP-134', 'HC-PRP-052', 'HC-PRP-021', 'HC-PRP-952', 'HC-PRP-953', 'HC-PRP-954', 'HC-PRP-955', 'HC-PRP-956', 'HC-PRP-957', 'HC-PRP-958'
WIND, CROWD, LAMP, BARE, DRUM, FARDRUM, BIRDS, FROGS, THUNDER, RAIN, DRIP, OX, NIGHT, MARKET, BREATH, SNORE, ROOM = (f'HC-SFX-{n:03d}' for n in (118, 31, 35, 37, 68, 30, 112, 107, 106, 103, 53, 114, 28, 158, 155, 152, 179))
KNOCK, CLACK, BAR, GATE, CLOTH, PEBBLE, CLAP, CHOP, WATER, CROCK, DOG = (f'HC-SFX-{n:03d}' for n in (46, 45, 163, 26, 40, 177, 151, 176, 147, 180, 102))
WAIT, QUIET, LOSS, LINK, CLOSE, LOWT, FUN = (f'HC-MUS-{n:03d}' for n in (27, 20, 75, 78, 80, 19, 74))
SAY = {'Peng': 'Pung', 'Lin': 'Lin', 'Ren': 'Wren', 'Song': 'Soong', 'Chu': 'Choo', 'Mozi': 'Maw-dzuh'}
DOWNPOUR = dict(screen=True, z=80, ground=(1020, 1110), grow=90., n=130, alpha=.7)
INDOORS = {**DOWNPOUR, 'alpha': .28}


def _marks(g, r, x, y, n, c='#2a1c10', w=9, a=.9, k=1., step=74):
    for i in range(n):
        yy = y + i * step * k
        for _ in range(4):
            t = r.choice((0, 0, 90, 58, -48)) * math.pi / 180
            q, z, d = x + r.uniform(-14, 14) * k, yy + r.uniform(-20, 20) * k, r.uniform(12, 24) * k
            g.line([(q - d * math.cos(t), z - d * math.sin(t)), (q + d * math.cos(t), z + d * math.sin(t))], w, c, a)


@asset('HC-PRP-952', 'A city wall made of pebbles, one pebble outside', era='CQ', basis='child play')
def stones(g, vao=False):
    """Origin on the ground in the middle of the ring. vao: the last pebble is inside too."""
    r = random.Random('pebbles')
    P = []
    for i in range(17):
        t = i / 17 * 2 * math.pi
        P.append((74 * math.cos(t), -10 + 17 * math.sin(t), r.uniform(9, 13), r.choice(('#8f8577', '#a59a88', '#756c60', '#b3a58c'))))
    for x, y in ((-26, -12), (6, -16), (26, -6)):
        P.append((x, y, 8, '#c7b795'))
    P.append((-2, -4, 11, '#c96f4a') if vao else (128, 0, 11, '#c96f4a'))
    for x, y, d, c in sorted(P, key=lambda q: q[1]):
        g.ellipse(x, y - d * .6, d, d * .74, c)


# 'no token, no entry': four signs, written by an unpractised hand (strokes in a box from -1 to 1)
RULE = ([((-.5, -1.), (-.95, -.55)), ((-.7, -.7), (.8, -.75)), ((-.95, -.2), (.95, -.25)), ((-.8, .3), (.8, .25)), ((-.55, -.7), (-.55, .28)), ((-.1, -.7), (-.1, .28)), ((.4, -.72), (.4, .26)),
         ((-.8, .6), (-.95, .95)), ((-.35, .6), (-.3, .9)), ((.15, .6), (.25, .9)), ((.65, .55), (.9, .92))],
        [((-.6, -1.), (-.9, -.6)), ((-.7, -.8), (-.15, -.82)), ((.3, -1.), (.05, -.6)), ((.2, -.8), (.9, -.84)), ((-.4, -.45), (-.95, .2)), ((-.65, -.05), (-.65, .95)), ((-.25, -.1), (.95, -.14)), ((.5, -.5), (.52, .3), (.5, .85), (.2, .8)), ((-.05, .25), (.15, .5))],
        [((-.9, -.75), (.9, -.8)), ((.1, -.75), (-.3, -.2), (-.95, .3)), ((.02, -.35), (.02, .95)), ((.3, -.1), (.9, .3))],
        [((-.25, -.85), (.05, -.8)), ((.05, -.8), (-.2, .2), (-.95, .85)), ((.02, -.5), (.35, .3), (.95, .85))])


@asset('HC-PRP-953', 'The rule on a wooden board', era='CQ', basis='wooden board with one column of invented signs in ink')
def board(g, can=False):
    """can=False: hangs on two cords, origin at the middle. can=True: full-frame insert."""
    if can:
        g.poly([(-1100, -620), (1100, -620), (1100, 620), (-1100, 620)], '#3a2c20', outline=False)
        for i in range(9):
            g.line([(-1100, -560 + i * 140), (1100, -552 + i * 140)], 8, '#241a12', .7)
        g.glow(-200, -200, 900, '#ffdf9a', .16)
    k = 5.4 if can else 1.
    with g.at(0, 0, -1.5, 1.):
        for x in (-22, 22):
            g.line([(x * k, -150 * k if can else -92), (x * k, -58 * k)], 4 * k, '#8d6a42')
        g.poly([(-46 * k, -62 * k), (44 * k, -64 * k), (47 * k, 62 * k), (-44 * k, 64 * k)], '#b08a56')
        for i in range(5):
            x = (-36 + i * 18) * k
            g.curve([(x, -58 * k), (x + 3 * k, 0), (x - 2 * k, 58 * k)], 1.2 * k, '#7a5a34', .5)
        for (x, y), sign in zip(((20, -30), (20, 27), (-20, -30), (-20, 27)), RULE):
            for st in sign:
                g.curve([((x + a * 15) * k, (y + b * 22) * k) for a, b in st], 3.3 * k, '#1c120b', .95) if len(st) > 2 else g.line([((x + a * 15) * k, (y + b * 22) * k) for a, b in st], 3.3 * k, '#1c120b', .95)


@asset('HC-PRP-954', 'The city made of a belt: nine attacks', era='CQ', basis='Mozi, chapter Gongshu: a belt as a city wall, bits of wood as machines')
def belt_city(g, cho=1.2, nhip=1.15):
    """The nine attacks follow one another in time: each comes close, touches, and goes back. cho: second of the first one; nhip: seconds for one."""
    u = (g.t - cho) / nhip
    if u < 0:
        a = dict(buoc=0)
    elif u >= 9:
        a = dict(buoc=9, lui=min(1., (u - 9) * .8))
    else:
        i, f = int(u), u - int(u)
        a = dict(buoc=i + 1, lui=0. if f < .6 else math.sin((f - .6) / .4 * math.pi) * .5)
    get('HC-PRP-053')(g, **a)


@asset('HC-PRP-955', 'A roof outside the gate: four posts, straw, a bench', era='CQ', basis='plain post-and-thatch shelter, made for this film')
def shelter(g, dai=True, lop=1.):
    """Origin on the ground in the middle. dai: a new belt hangs on the post. lop: 0..1 how much of the straw is on."""
    for x in (-190, 178):
        g.poly([(x - 9, -330), (x + 9, -330), (x + 10, -6), (x - 10, -6)], '#5b4330')
    g.poly([(-150, -74), (140, -74), (140, -58), (-150, -58)], '#8a6843')
    for x in (-128, 118):
        g.poly([(x - 8, -58), (x + 8, -58), (x + 9, 2), (x - 9, 2)], '#6b4f35')
    for x in (-226, 214):
        g.poly([(x - 11, -300), (x + 11, -300), (x + 12, 8), (x - 12, 8)], '#77583c')
    g.line([(-250, -304), (240, -304)], 18, '#4e3927')
    if lop > 0:
        n = max(2, int(24 * lop))
        r = random.Random('straw')
        g.poly([(-300, -286), (-196, -424), (196 if lop >= 1 else -196 + 392 * lop, -424), (292 if lop >= 1 else -300 + 592 * lop, -286)], '#b99852')
        for i in range(n):
            x = -290 + i * 24.6
            top = -196 + (x + 290) / 582 * 392
            g.line([(top, -420), (x + r.uniform(-5, 5), -276 + r.uniform(-8, 10))], 7, r.choice(('#d4b46a', '#a5833f', '#c6a45a')), .8)
        g.line([(-196, -424), (196 if lop >= 1 else -196 + 392 * lop, -424)], 13, '#7c6030')
    if dai:
        w = 5 * math.sin(g.t * 1.4)
        g.curve([(226, -272), (242, -262), (240, -210), (244 + w, -142)], 17, '#1d1712')
        g.curve([(226, -272), (242, -262), (240, -210), (244 + w, -142)], 12, '#4f6f73')
        g.curve([(214, -272), (208, -250), (212, -206), (208 + w * .7, -168)], 17, '#1d1712')
        g.curve([(214, -272), (208, -250), (212, -206), (208 + w * .7, -168)], 12, '#5d8186')
        g.line([(204, -272), (238, -272)], 15, '#1d1712')
        g.line([(204, -272), (238, -272)], 10, '#4f6f73')


@asset('HC-PRP-956', 'A straw rain cape, folded on a step', era='CQ', basis='folded straw cape')
def cape(g):
    g.poly([(-96, 0), (96, 0), (88, -26), (-88, -26)], '#8f7a5a')
    r = random.Random('cape')
    for k, (w, y) in enumerate(((64, -30), (60, -46), (54, -61))):
        g.poly([(-w, y), (w, y), (w - 3, y - 15), (-w + 3, y - 15)], ('#a88a4c', '#bb9b58', '#caa965')[k])
        for i in range(12):
            x = -w + 8 + i * (2 * w - 16) / 11
            g.line([(x, y - 2), (x + r.uniform(-4, 4), y - 13)], 2.4, '#6f5828', .6)


@asset('HC-PRP-957', 'Footprints full of rain', era='CQ', basis='bare wrapped feet in mud, sky in the water')
def steps(g, n=7, xa=True):
    """Origin at the nearest print; the row goes away to the right and gets smaller."""
    for i in range(n - 1, -1, -1):
        k = .86 ** i if xa else 1.
        x = sum(120 * (.86 ** j if xa else 1.) for j in range(i))
        y = -(1 - k) * 90 + (12 if i % 2 else -12) * k
        g.ellipse(x, y, 40 * k, 13 * k, '#3f3022', outline=False)
        g.ellipse(x + 1, y + 1, 33 * k, 9.5 * k, '#bcd6df', outline=False)
        g.ellipse(x - 8 * k, y - 1, 13 * k, 3.4 * k, '#f3fbfd', outline=False)


@asset('HC-PRP-958', 'Two halves of a token, very close: they come together', era='CQ', basis='HC-PRP-052, full-frame insert')
def token_can(g, khop=1.4):
    """khop: second at which the halves meet."""
    g.poly([(-1100, -620), (1100, -620), (1100, 620), (-1100, 620)], '#2d241c', outline=False)
    for i in range(12):
        g.line([(-1100, -600 + i * 106), (1100, -596 + i * 106)], 4, '#17110c', .6)
    g.glow(-160, -160, 820, '#ffd488', .26)
    u = max(0., min(1., (g.t - khop + .7) / .7))
    with g.at(0, 0, 0, 6.5):
        get('HC-PRP-052')(g, chi='phu', khop=u * u)


@asset('HC-PRP-959', 'The bolt of the gate: lifted three times, put back three times', era='CQ', basis='HC-PRP-052')
def bolt3(g, luc=()):
    """luc: seconds at which it is lifted by a finger's width."""
    h = 0.
    for t in luc:
        v = g.t - t
        if 0 < v < 1.9:
            h = max(h, math.sin(min(1., v / .8) * math.pi / 2) if v < 1.5 else 1 - (v - 1.5) / .4)
    get('HC-PRP-052')(g, nang=h * .55)


def inside(id, title, look='cq_ngay_gio', **o):
    """Behind the gate, inside the city."""
    s = Sc(id, title, 'HC-BG-010', look, 'yard', bg_opts=o or None)
    return s


def outside(id, title, look='cq_ngay_gio', mo=False, **o):
    """In front of the wall: the gate on the left, the road on the right."""
    return Sc(id, title, 'HC-BG-018', look, 'yard', bg_opts=dict(mo=mo, tan_tich=False, **o))


def wall(id, title, look='cq_dem_vay', troi='dem'):
    return Sc(id, title, 'HC-BG-014', look, 'outdoor', bg_opts=dict(troi=troi, lua=False))


def road(id, title, look='cq_som_mai', troi='som', nguoi=False, di=.35):
    return Sc(id, title, 'HC-BG-045', look, 'outdoor', bg_opts=dict(troi=troi, nguoi=nguoi, di=di))


def s1():
    s = wall('S1', 'The enemy is late', 'cq_som_mai', 'sang')
    s.who('PENG', PENG, 1010, 1, 'stand', V['PENG'])
    s.who('GIRL', GIRL, 800, 1, 'stand', V['GIRL'])
    s.who('LIN', LIN, 1290, 1, 'HC-MOT-001', None)
    s.crowd(MIX, 9, 640, 1800, 838, 846, ['HC-MOT-016', 'HC-MOT-010'], faces=1, seed=4, s0=.84, s1=.88, dim=.14, look=(2000, 600))
    s.tell(['China, about 2,450 years ago. A whole city is standing on its wall, and waiting for the enemy.', 'The enemy is late.'], 'WS', on=['PENG', 'LIN'], cam=CRANE_DOWN, wait=.8, do=[(0, k, 'look', (2000, 620)) for k in ('PENG', 'GIRL', 'LIN')], post=.6)
    s.shot('MS', on=['GIRL', 'PENG'], lines=[('GIRL', 'Maybe they got lost, Father. Should we go down and show them the way?', dict(wait=.4)), ('PENG', 'Shh.', dict(wait=.3))], do=[(0, 'GIRL', 'look', 'PENG'), (0, 'PENG', 'look', (2000, 620)), ('L1', 'PENG', 'look', 'GIRL'), ('L1', 'PENG', 'gesture', 'HC-MOT-042')], post=.3)
    s.tell('They never came. Nobody was hurt, and not one arrow was shot. And only one person in the city wanted to know why.', 'FS', on=['GIRL', 'LIN'], cam=PUSH, wait=.3, do=[(0, 'PENG', 'look', (2000, 620)), (0, 'LIN', 'look', (2000, 620)), (0, 'GIRL', 'look', (2000, 620)), (5.4, 'GIRL', 'look', 'PENG')], post=2.2)
    s.text('THE GATEKEEPER IN THE RAIN', 'S2+5.', 'E', y=790, size=84, spacing=6, plate=.6)
    s.text('A story from ancient China', 'S2+5.4', 'E', y=870, size=42, c='#fff4dc')
    s.amb(WIND, -6).amb(BIRDS, -12)
    s.music(LOWT, -8, t1='S1', fade_in=1.)
    return s.cut('rewind')


def s2():
    s = inside('S2', 'News runs faster than people', mo=True)
    s.who('RUN', RUN, 250, 1, 'stand', V['RUN'])
    s.who('PICKLE', PICKLE, 760, -1, 'HC-MOT-001', V['PICKLE'])
    s.who('LIN', LIN, 1100, -1, 'stand', V['LIN'])
    s.who('PENG', PENG, 1350, -1, 'stand', V['PENG'])
    s.prop(JAR, 905, 890, z=-3, scale=1.)
    s.tell('Ten days earlier, the news came in through one gate and left again through the other, still running.', 'FS', on=['RUN', 'PENG'], cam=SLIDE, wait=.3, do=[(0, 'RUN', 'move', 560, dict(dur=3.4, gait='HC-MOT-022')), (0, 'PICKLE', 'look', 'RUN'), (0, 'LIN', 'look', 'RUN'), (0, 'PENG', 'look', 'RUN')], sfx=[(1., DOG, -4)])
    s.shot('MS', on=['RUN', 'PICKLE'], lines=[('RUN', 'Chu is coming! With ladders as high as the clouds!', dict(wait=.1, tone='shout')), ('PICKLE', 'As high as the clouds? Then let them climb into the clouds. What do they want here?', dict(wait=.3))], do=[(0, 'RUN', 'look', 'PICKLE'), ('L0', 'RUN', 'gesture', 'HC-MOT-039'), (0, 'PICKLE', 'look', 'RUN')])
    s.shot('MS', on=['LIN', 'PENG'], lines=[('LIN', 'Shall I close the gate, Uncle Peng?', dict(wait=.2)), ('PENG', 'Yes! Close it! No... wait. Auntie Pickle\'s cow is still outside.', dict(wait=.2))], do=[(0, 'LIN', 'face', 1), (0, 'LIN', 'look', 'PENG'), (0, 'PENG', 'look', 'LIN'), ('L1', 'PENG', 'emo', 'HC-MOT-056'), ('L1+2.', 'PENG', 'look', (1200, 500))], post=.4)
    s.tell(['Peng had been guarding the gate for eleven years. He was afraid of the dark, of strangers, and of decisions.', 'Over his head, there was a loose tile. When it rained, it dripped on his hat.'], 'MCU', on='PENG', wait=.3, do=[(0, 'PENG', 'look', (700, 700)), (4., 'PENG', 'emo', 'HC-MOT-056')], post=.5)
    s.amb(CROWD, -4).amb(WIND, -10)
    s.music(WAIT, -7, t0='S1', fade_in=1.)
    return s


def s3():
    s = inside('S3', 'Three hundred strangers', 'med_lang_chieu', mo=True)
    s.who('REN', REN, 980, 1, 'stand', V['REN'])
    s.who('PENG', PENG, 1240, -1, 'stand', V['PENG'])
    s.who('PICKLE', PICKLE, 1500, -1, 'HC-MOT-001', V['PICKLE'])
    s.prop(JAR, 1610, 896, z=6, scale=1.1)
    s.crowd(CREW, 12, -160, 860, 842, 850, ['HC-MOT-016', 'HC-MOT-010'], faces=1, seed=9, s0=.82, s1=.90, dim=.08)
    s.tell('That afternoon, three hundred strangers walked in. They wore rough clothes and no shoes. They were carrying wood, and nobody said a word.', 'WS', on=['REN'], wait=.5, do=[(0, 'PENG', 'look', 'REN'), (0, 'PICKLE', 'look', 'REN'), (0, 'REN', 'look', (1270, 600))], sfx=[(.3, BARE, 0)], post=.3)
    s.shot('MS', on=['REN', 'PENG'], lines=[('PENG', 'What... what country are you from?', dict(wait=.3)), ('REN', 'Several. This bolt is rotten.', dict(wait=.4)), ('PENG', 'And how much do you charge?', dict(wait=.3)), ('REN', 'A little rice. It can be plain.', dict(wait=.3))], do=[(0, 'PENG', 'look', 'REN'), (0, 'REN', 'look', (1300, 620)), ('L1e', 'REN', 'look', 'PENG')], sfx=[('L0e+.1', KNOCK, 0)])
    s.shot('MCU', on='PICKLE', lines=[('PICKLE', 'Plain? What\'s he got against my pickles?', dict(wait=.4))], do=[(0, 'PICKLE', 'look', 'REN'), (0, 'PICKLE', 'emo', 'HC-MOT-058')], post=.5)
    s.amb(CROWD, -11).amb(WIND, -9)
    return s


def s4():
    s = inside('S4', 'One rule', 'ww1_lan_dem')
    s.who('REN', REN, 800, 1, 'stand', V['REN'])
    s.who('PENG', PENG, 1060, -1, 'stand', V['PENG'])
    s.prop('HC-PRP-159', 640, 896, z=5, mau='lua')
    s.prop(BOARD, 925, 600, z=-6, scale=.95)
    s.prop(TOKEN, **CAN, t0='S0', t1='S1', khop=2.6)
    s.prop(BOARD, **CAN, t0='S4', t1='E', can=True)
    s.shot('AT', at=(960, 540, 1.), cam=PUSH, lines=[('REN', 'Two halves of the same piece of wood. If they fit, you open the gate. No token, no entry.', dict(wait=.5))], sfx=[(2.6, CLACK, 1)])
    s.shot('MS', on=['REN', 'PENG'], lines=[('PENG', 'And if I know him?', dict(wait=.3)), ('REN', 'No token, no entry.', dict(wait=.2)), ('PENG', 'And if it\'s raining?', dict(wait=.4)), ('REN', 'The rain hasn\'t got a token, either.', dict(wait=.4))], do=[(0, 'PENG', 'look', 'REN'), (0, 'REN', 'look', 'PENG'), ('L2', 'PENG', 'look', (1000, 300))])
    s.shot('MCU', on='PENG', lines=[('PENG', 'Last year, I opened it once. For an old man, who was crying. There were three thieves behind him.', dict(wait=.6, tone='quiet'))], do=[(0, 'PENG', 'look', (900, 860)), (0, 'PENG', 'emo', 'HC-MOT-054')])
    s.shot('MS', on=['REN', 'PENG'], lines=[('REN', 'And what happened to you?', dict(wait=.4, tone='quiet')), ('PENG', 'Ask my back. It remembers, whenever the weather changes.', dict(wait=.6, tone='quiet'))], do=[(0, 'REN', 'look', 'PENG'), (0, 'PENG', 'look', 'REN')], post=.6)
    s.tell('So the rule was hung up beside the gate, on a wooden board. The handwriting was old, and ugly, and very sure of itself.', 'AT', at=(960, 540, 1.), cam=PUSH, wait=.3, post=.8)
    s.amb(NIGHT, -8).amb(LAMP, -9)
    return s.cut('mist')


def s5():
    s = road('S5', 'Somebody is walking', di=.12, nguoi=True)
    s.who('W', WALK, 500, 1, 'HC-MOT-001', None, hidden=True)
    s.tell('And far away, in the north, somebody was walking.', 'WS', cam=PUSH, wait=1.2, post=1.)
    s.hush('AT', None, 4.4, at=(1010, 885, 3.), do=[(-.1, 'W', 'show'), (0, 'W', 'move', 1560, dict(dur=9., gait='HC-MOT-074'))], sfx=[(.3, BARE, -2)])
    s.tell('He wasn\'t fast. He just didn\'t stop.', 'AT', at=(1330, 885, 3.), wait=.4, post=1.2)
    s.amb(WIND, -5).amb(BIRDS, -10)
    s.music(WAIT, -5, fade_in=1.5)
    return s


def s6():
    s = Sc('S6', 'The city goes shopping', 'HC-BG-040', 'cq_ngay_gio', 'yard', bg_opts=dict(manh=False, hom=False))
    s.who('MILL', MILL, 700, 1, 'stand', V['MILL'])
    s.who('PICKLE', PICKLE, 1010, -1, 'HC-MOT-001', V['PICKLE'])
    s.who('LIN', LIN, 1330, -1, 'stand', V['LIN'])
    s.prop(JAR, 900, 898, z=6, scale=1.1)
    s.crowd(MIX, 9, 180, 1700, 838, 846, ['HC-MOT-016', 'HC-MOT-010', 'HC-MOT-011'], faces=None, seed=21, s0=.84, s1=.88, dim=.12)
    s.tell('On the second day, the whole city went shopping. One man bought three millstones. He couldn\'t say why.', 'WS', on=['MILL', 'LIN'], cam=CRANE_DOWN, wait=.4, do=[(0, 'MILL', 'look', 'PICKLE'), (0, 'PICKLE', 'look', 'MILL'), (0, 'LIN', 'look', 'PICKLE')])
    s.shot('MS', on=['MILL', 'PICKLE'], lines=[('MILL', 'Yesterday, this got me a whole jar! And today, half a cucumber?', dict(wait=.2)), ('PICKLE', 'Yesterday, there was no enemy.', dict(wait=.4))], do=[(0, 'MILL', 'look', 'PICKLE'), ('L0', 'MILL', 'gesture', 'HC-MOT-073'), (0, 'PICKLE', 'look', 'MILL')])
    s.shot('MS', on=['PICKLE', 'LIN'], lines=[('LIN', 'Why are you looking at me, Auntie? I\'m not buying anything.', dict(wait=.3)), ('PICKLE', 'I\'m looking at your armour. You\'ve got it on back to front.', dict(wait=.3))], do=[(0, 'PICKLE', 'face', 1), (0, 'PICKLE', 'look', 'LIN'), (0, 'LIN', 'look', 'PICKLE')])
    s.shot('MCU', on='LIN', lines=[('LIN', '... Everybody said that it looked good.', dict(wait=.7))], do=[(0, 'LIN', 'look', (1330, 860)), ('L0', 'LIN', 'look', 'PICKLE'), (0, 'LIN', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='PICKLE', lines=[('PICKLE', 'It does. If you\'re planning to run away.', dict(wait=.3))], do=[(0, 'PICKLE', 'face', 1), (0, 'PICKLE', 'look', 'LIN')], post=.5)
    s.amb(MARKET, -4)
    s.music(FUN, -7, fade_in=.6)
    return s


def s7():
    s = inside('S7', 'What does the enemy look like?', 'med_lang_chieu')
    s.who('GIRL', GIRL, 860, 1, 'squat', V['GIRL'])
    s.who('PENG', PENG, 1190, -1, 'stand', V['PENG'])
    s.prop(STONES, 960, 902, z=6, scale=.9)
    s.prop(BOARD, 1040, 600, z=-6, scale=.95)
    s.tell('Peng had a daughter. She was nine, and she was called Sparrow. She had pockets full of stones, and one question after another.', 'FS', on=['GIRL', 'PENG'], wait=.5, do=[(0, 'GIRL', 'look', (960, 890)), (0, 'PENG', 'look', 'GIRL')], sfx=[(1., PEBBLE, -3), (3., PEBBLE, -4)])
    s.shot('MS', on=['GIRL', 'PENG'], lines=[('GIRL', 'Father, what does the enemy look like?', dict(wait=.3)), ('PENG', 'Well... fierce.', dict(wait=.5)), ('GIRL', 'Has he got children?', dict(wait=.4)), ('PENG', 'Don\'t ask me that. How am I supposed to guard a gate?', dict(wait=.6))], do=[(0, 'GIRL', 'look', 'PENG'), (0, 'PENG', 'look', 'GIRL'), ('L3', 'PENG', 'look', (1500, 500)), ('L3', 'PENG', 'emo', 'HC-MOT-054')])
    s.shot('MCU', on='GIRL', dy=20, lines=[('GIRL', 'This one is still outside. And it\'s getting dark. Can it come in?', dict(wait=.5))], do=[(0, 'GIRL', 'look', (1080, 890)), ('L0+3.', 'GIRL', 'look', 'PENG')])
    s.shot('MS', on=['GIRL', 'PENG'], lines=[('PENG', 'Has it got a token?', dict(wait=.5)), ('GIRL', 'It\'s a stone, Father.', dict(wait=.6))], do=[(0, 'PENG', 'look', (1080, 890)), (0, 'GIRL', 'look', 'PENG'), ('L1', 'PENG', 'look', 'GIRL')], post=.8)
    s.amb(DRUM, -7, t1='S1').amb(BIRDS, -9)
    return s


def s8():
    s = inside('S8', 'The cousin', 'ww1_lan_dem')
    s.who('PENG', PENG, 1130, 1, 'stand', V['PENG'])
    s.who('REN', REN, 700, 1, 'stand', V['REN'], hidden=True)
    s.who('COUSIN', 'HC-CHR-020', 1290, -1, 'stand', V['COUSIN'], hidden=True)
    s.prop('HC-PRP-159', 1370, 892, z=-3, mau='lua')
    s.prop(BOARD, 925, 600, z=-6, scale=.95)
    s.tell('On the third night, it was his cousin. The cousin was drunk, and he knew all the family songs.', 'FS', on=['PENG'], wait=.5, do=[(0, 'PENG', 'look', (1290, 700))], sfx=[(.2, KNOCK, 0)])
    s.shot('MS', on='PENG', dx=60, lines=[('COUSIN', 'Peng! It\'s me! Open up! It\'s cold, and I\'ve only got one shoe!', dict(wait=.2, tone='quiet')), ('PENG', '... Only a crack. Quickly.', dict(wait=.8, tone='quiet'))], do=[(0, 'PENG', 'look', (1290, 700)), (3.6, 'PENG', 'look', (500, 700)), ('L1', 'PENG', 'look', (1290, 760))], sfx=[(.1, KNOCK, -2), ('L1e', BAR, 0), ('L1e+.6', GATE, -6)], post=1.3)
    s.shot('MLS', on=['REN', 'PENG'], lines=[('PENG', 'It was my cousin! I know his voice!', dict(wait=1.2))], do=[(-.1, 'REN', 'show'), (0, 'REN', 'look', 'PENG'), (.7, 'PENG', 'face', -1), (.7, 'PENG', 'look', 'REN'), (.7, 'PENG', 'emo', 'HC-MOT-056')], sfx=[(.3, GATE, -4)])
    s.shot('MCU', on='REN', lines=[('REN', 'Yes. Tonight, it really was your cousin.', dict(wait=.6))], do=[(0, 'REN', 'look', 'PENG')], post=.3)
    s.shot('MCU', on='PENG', lines=[('PENG', 'Go on, then. Punish me.', dict(wait=.6, tone='quiet'))], do=[(0, 'PENG', 'face', -1), (0, 'PENG', 'look', 'REN'), (0, 'PENG', 'emo', 'HC-MOT-054')])
    s.shot('MS', on=['REN', 'PENG'], lines=[('REN', 'There are seven thousand people in this city. They can sleep, because they think that somebody here is awake.', dict(wait=.8, tone='quiet'))], do=[(0, 'REN', 'look', 'PENG'), (0, 'PENG', 'look', 'REN'), ('L0e', 'PENG', 'look', (1000, 900))], post=1.2)
    s.shot('CU', on='PENG', lines=[('PENG', 'I\'ll never open it again. Not for anybody. Not even for my own father.', dict(wait=.6, tone='quiet')), ('REN', 'Where is your father?', dict(wait=.5)), ('PENG', 'He\'s dead.', dict(wait=.4))], do=[(0, 'PENG', 'look', (1000, 880)), ('L0+1.', 'PENG', 'look', 'REN'), (0, 'PENG', 'emo', 'HC-MOT-057')], post=.4)
    s.shot('MCU', on='REN', lines=[('REN', 'Then I think that you\'ll manage.', dict(wait=.6))], do=[(0, 'REN', 'look', 'PENG'), (0, 'REN', 'emo', 'HC-MOT-062')], post=.6)
    s.amb(NIGHT, -7).amb(LAMP, -9)
    return s


def s9():
    s = wall('S9', 'It has got horns')
    s.who('LIN', LIN, 980, 1, 'stand', V['LIN'])
    s.who('PENG', PENG, 1210, 1, 'stand', V['PENG'])
    s.who('PICKLE', PICKLE, 1470, -1, 'stand', V['PICKLE'], hidden=True)
    s.crowd(MIX, 5, 600, 1130, 838, 846, ['HC-MOT-016', 'HC-MOT-011'], faces=1, seed=31, s0=.84, s1=.88, dim=.2, look=(1900, 800))
    s.shot('MS', on=['LIN', 'PENG'], lines=[('LIN', 'There\'s something out there! It\'s big! It\'s... it\'s got horns!', dict(wait=.3)), ('PENG', 'T-token! Have you got a token?', dict(wait=.2, tone='shout'))], do=[(0, 'LIN', 'look', (1900, 800)), (0, 'PENG', 'look', (1900, 800)), (0, 'LIN', 'emo', 'HC-MOT-056'), (0, 'PENG', 'emo', 'HC-MOT-056')], sfx=[('L0e', FARDRUM, 2)])
    s.tell('The drums woke up the whole city. Seven thousand people ran to the wall. And then the enemy spoke.', 'WS', on=['LIN', 'PENG'], wait=.2, do=[(0, 'LIN', 'look', (1900, 800)), (0, 'PENG', 'look', (1900, 800))], sfx=[(.1, FARDRUM, 2), ('L0e+.6', OX, 3)], post=2.4)
    s.shot('MS', on=['PENG', 'PICKLE'], lines=[('PICKLE', 'That\'s my Butter! She\'s been gone for two days!', dict(wait=.3)), ('PENG', 'No token... no entry.', dict(wait=.6)), ('PICKLE', 'She\'s a cow!', dict(wait=.2)), ('PENG', 'Then she can wait, like everybody else.', dict(wait=.5))], do=[(-.1, 'PICKLE', 'show'), (0, 'PICKLE', 'look', (1900, 800)), ('L1', 'PICKLE', 'look', 'PENG'), (0, 'PENG', 'look', 'PICKLE'), ('L1', 'PENG', 'emo', 'HC-MOT-057')], post=.6)
    s.amb(NIGHT, -6).amb(LAMP, -8)
    return s.cut('ripple')


def s10():
    s = outside('S10', 'Yesterday plus one', 'cq_ngay_gio')
    s.who('LIN', LIN, 940, 1, 'HC-MOT-075', V['LIN'])
    s.who('PENG', PENG, 690, 1, 'stand', V['PENG'])
    s.who('PICKLE', PICKLE, 1210, -1, 'sit_floor', V['PICKLE'])
    s.prop(JAR, 1330, 898, z=6, scale=1.1)
    s.prop(COW, 1640, 900, z=4, cui=0., flip=True)
    s.tell('Day six. Nothing happened. In the evening, nothing happened again.', 'WS', on=['PENG', 'PICKLE'], wait=.8, do=[(0, 'PENG', 'look', (1900, 700)), (0, 'PICKLE', 'look', (1900, 800))], post=1.)
    s.shot('MLS', on=['PENG', 'PICKLE'], lines=[('LIN', 'Uncle Peng... what day is it?', dict(wait=.4)), ('PENG', 'Yesterday, plus one.', dict(wait=.6)), ('LIN', 'And when are they going to attack?', dict(wait=.5)), ('PICKLE', 'When the pickles are ready.', dict(wait=.4)), ('LIN', 'My feet have gone to sleep.', dict(wait=.7)), ('PENG', 'Good. Then somebody has.', dict(wait=.4))], do=[(-.1, 'LIN', 'base', 'HC-MOT-016'), (0, 'LIN', 'face', -1), (0, 'LIN', 'look', 'PENG'), (0, 'PENG', 'look', (1900, 700)), ('L2', 'LIN', 'look', 'PENG'), ('L3', 'LIN', 'face', 1), ('L3', 'LIN', 'look', 'PICKLE'), (0, 'PICKLE', 'look', 'LIN')], post=.4)
    s.tell('Waiting is hard work. You can\'t see anybody doing it, and nobody pays you for it.', 'AT', at=(1150, 640, 1.3), wait=.4, do=[(0, 'LIN', 'look', (1900, 700)), (0, 'PENG', 'look', (1900, 700)), (0, 'PICKLE', 'look', (1640, 800))], sfx=[('L0e+.3', OX, -4)], post=1.6)
    s.amb(WIND, -6).amb(BIRDS, -10)
    s.music(WAIT, -7, fade_in=1.)
    return s


def s11():
    s = Sc('S11', 'The coat gets shorter', 'HC-BG-037', 'cq_som_mai', 'outdoor', bg_opts=dict(mua='kho', troi='som', vit=False))
    s.who('W', WALK, 620, 1, 'HC-MOT-001', None)
    s.tell('The man on the road had come to the rivers. At every river, he tore another strip off his coat, and wrapped it around his feet.', 'WS', on=['W'], dx=200, cam=SLIDE, wait=.6, do=[(0, 'W', 'move', 1090, dict(dur=9., gait='HC-MOT-074'))], sfx=[('L0e-1.', CLOTH, 2)], post=.6)
    s.tell('A ferryman looked at those feet, and forgot to ask for the money.', 'AT', at=(1040, 885, 3.), wait=.5, do=[(0, 'W', 'move', 1300, dict(dur=6., gait='HC-MOT-074'))], sfx=[(.2, BARE, -4), (3., WATER, -4)], post=1.4)
    s.amb('HC-SFX-065', -7).amb(WIND, -10)
    return s


def s12():
    s = Sc('S12', 'Everybody tells the truth', 'HC-BG-013', 'cq_dem_vay', 'yard', bg_opts=dict(tuyet=False, mo=0.))
    s.who('HOE', HOE, 560, 1, 'stand', V['HOE'])
    s.who('MILL', MILL, 800, -1, 'stand', V['MILL'])
    s.who('PICKLE', PICKLE, 1040, -1, 'stand', V['PICKLE'], hidden=True)
    s.who('LIN', LIN, 1080, 1, 'stand', V['LIN'], hidden=True)
    s.who('GIRL', GIRL, 640, 1, 'sit_floor', V['GIRL'], hidden=True)
    s.who('PENG', PENG, 850, -1, 'sit_floor', V['PENG'], hidden=True)
    s.tell('On the eighth night, everybody was sure that they would die in the morning. So they started to tell the truth.', 'WS', on=['HOE', 'MILL'], wait=.5, do=[(0, 'HOE', 'look', 'MILL'), (0, 'MILL', 'look', 'HOE')])
    s.shot('MS', on=['HOE', 'MILL'], lines=[('HOE', 'That hoe you lost two years ago... I\'ve got it.', dict(wait=.4, tone='quiet'))], do=[(0, 'HOE', 'look', (640, 900)), (0, 'MILL', 'look', 'HOE'), ('L0e', 'MILL', 'emo', 'HC-MOT-061')], post=.4)
    s.shot('MS', on=['MILL', 'PICKLE'], lines=[('PICKLE', 'And I\'ve been putting water in your pickles for thirty years. So. Now I\'ve said it, and I\'m going to bed.', dict(wait=.4))], do=[(-.1, 'HOE', 'hide'), (-.1, 'PICKLE', 'show'), (0, 'MILL', 'face', 1), (0, 'MILL', 'look', 'PICKLE'), (0, 'PICKLE', 'look', 'MILL')], post=.4)
    s.shot('MS', on='LIN', dx=60, lines=[('LIN', 'If I die tomorrow... would you... no. Never mind. Good night, door.', dict(wait=1., tone='quiet'))], do=[(-.1, 'MILL', 'hide'), (-.1, 'PICKLE', 'hide'), (-.1, 'LIN', 'show'), (0, 'LIN', 'look', (1240, 700)), (.2, 'LIN', 'gesture', 'HC-MOT-028'), (0, 'LIN', 'emo', 'HC-MOT-054')], post=.7)
    s.shot('MS', on=['GIRL', 'PENG'], lines=[('GIRL', 'Father, why is everybody so nice, now that the enemy is coming?', dict(wait=.4)), ('PENG', '... Go to sleep, Sparrow.', dict(wait=1.))], do=[(-.1, 'LIN', 'hide'), (-.1, 'GIRL', 'show'), (-.1, 'PENG', 'show'), (0, 'GIRL', 'look', 'PENG'), (0, 'PENG', 'look', (640, 500)), ('L1', 'PENG', 'look', 'GIRL')], post=1.)
    s.amb(NIGHT, -7).amb(LAMP, -11)
    s.music(LINK, -5, fade_in=1.)
    return s


def s13():
    s = wall('S13', 'He is walking')
    s.who('REN', REN, 1010, 1, 'sit_floor', V['REN'])
    s.who('PENG', PENG, 1270, -1, 'sit_floor', V['PENG'])
    s.tell('Master Ren was afraid, too. You could only see it from the wood. He had carved the same peg three times.', 'FS', on=['REN', 'PENG'], wait=.5, do=[(0, 'REN', 'look', (1060, 860)), (0, 'PENG', 'look', 'REN')], sfx=[(.4, 'HC-SFX-022', -2), (3., 'HC-SFX-022', -4)])
    s.shot('MS', on=['REN', 'PENG'], lines=[('REN', 'My teacher has gone to see the king of Chu. He wants to ask him not to do it.', dict(wait=.4)), ('PENG', 'How many soldiers did he take?', dict(wait=.5)), ('REN', 'None.', dict(wait=.3)), ('PENG', 'Then he\'s got a fast horse.', dict(wait=.4)), ('REN', 'He\'s walking. He thinks that horses are a waste.', dict(wait=.5))], do=[(0, 'REN', 'look', (1800, 640)), ('L1', 'REN', 'look', 'PENG'), (0, 'PENG', 'look', 'REN'), ('L4e', 'PENG', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='PENG', lines=[('PENG', '... I think that I\'ll close the gate very carefully, Master Ren.', dict(wait=1.))], do=[(0, 'PENG', 'look', 'REN')], post=.2)
    s.shot('MCU', on='REN', lines=[('REN', 'Yes. Please do that.', dict(wait=.5))], do=[(0, 'REN', 'look', 'PENG'), ('L0e', 'REN', 'look', (1800, 640))], post=1.)
    s.amb(NIGHT, -6).amb(LAMP, -8)
    return s


def s14():
    s = wall('S14', 'The tenth morning', 'ww1_ben_cang', 'sang')
    s.who('PENG', PENG, 1090, 1, 'stand', V['PENG'])
    s.who('LIN', LIN, 1340, 1, 'HC-MOT-001', V['LIN'])
    s.who('GIRL', GIRL, 900, 1, 'stand', None)
    s.who('REN', REN, 1560, 1, 'stand', None)
    s.crowd(MIX, 9, 640, 1800, 838, 846, ['HC-MOT-016', 'HC-MOT-010'], faces=1, seed=4, s0=.84, s1=.88, dim=.14, look=(2000, 600))
    s.tell('Then came the tenth morning. This was the day. Everybody had worked it out, and everybody was on the wall.', 'WS', on=['GIRL', 'REN'], cam=PUSH, wait=.6, do=[(0, k, 'look', (2000, 620)) for k in ('PENG', 'LIN', 'GIRL', 'REN')], post=1.4)
    s.shot('MS', on=['PENG', 'LIN'], lines=[('LIN', 'They\'re not here yet.', dict(wait=.6, tone='quiet')), ('PENG', 'Maybe... maybe they got up late.', dict(wait=.6, tone='quiet'))], do=[(0, 'PENG', 'look', (2000, 620)), (0, 'LIN', 'look', (2000, 620)), ('L1', 'PENG', 'look', 'LIN')], post=.6)
    s.quiet('S0', 'S1')
    s.amb(BIRDS, -11, t0='S1')
    s.amb(WIND, -9)
    return s.cut('mist')


def s14b():
    s = road('S14B', 'A field', 'ww1_binh_minh')
    s.tell('Slowly, the fog went up. And behind it, there was... a field.', 'WS', cam=PULL, wait=1.2, post=2.4)
    s.amb(BIRDS, -4)
    return s


def s15():
    s = Sc('S15', 'Nine times', 'HC-BG-041', 'ww1_lan_dem', 'hall', bg_opts=dict(troi='dem', bong=2))
    s.prop(CITY, 940, 905, z=6, scale=2., t0='S1', cho=.6, nhip=1.1)
    s.prop('HC-PRP-053', 940, 905, z=6, scale=2., t0='S0+8.2', t1='S1', buoc=0)
    s.tell(['On that same day, far away in the palace of Chu, two men were kneeling on a floor. One of them built ladders for the king.', 'The other one took off his belt, and laid it on the floor in a ring. This is a city, he said. Attack it.'], 'WS', cam=PUSH, wait=.5, post=.6)
    s.hush('AT', None, 10.8, at=(960, 830, 1.9), sfx=[(.6 + 1.1 * i, CLACK, -3 + i * .3) for i in range(9)])
    s.tell('Nine times, the little ladders came. Nine times, they had to go back. And behind the curtain, somebody sighed. It sounded like a king.', 'AT', at=(1000, 640, 1.25), cam=PULL, wait=.4, sfx=[(6.6, BREATH, -9)], post=1.3)
    s.amb(ROOM, -7).amb(LAMP, -12)
    s.music(QUIET, -5, fade_in=1.)
    return s


def s16():
    s = Sc('S16', 'Angry about the peace', 'HC-BG-015', 'cq_ngay_gio', 'yard', bg_opts=dict(suong=0.))
    s.who('MILL', MILL, 800, 1, 'stand', V['MILL'])
    s.who('HOE', HOE, 1080, -1, 'stand', V['HOE'])
    s.who('PICKLE', PICKLE, 1330, -1, 'stand', V['PICKLE'])
    s.who('REN', REN, 1580, -1, 'HC-MOT-001', V['REN'])
    s.crowd(MIX, 8, 640, 1800, 838, 846, ['HC-MOT-016', 'HC-MOT-011'], faces=None, seed=41, s0=.84, s1=.88, dim=.12)
    s.tell('Five days later, nobody was afraid any more. Now they were angry.', 'FS', on=['MILL', 'REN'], wait=.3, do=[(0, 'MILL', 'look', 'HOE'), (0, 'HOE', 'look', 'MILL'), (0, 'PICKLE', 'look', 'MILL'), (0, 'REN', 'look', 'MILL')])
    s.shot('MS', on=['MILL', 'HOE'], lines=[('MILL', 'So where is the enemy? I\'ve bought three millstones! And I want my hoe back!', dict(wait=.1, tone='shout')), ('HOE', 'I only told you because I thought that I was going to die!', dict(wait=.2))], do=[(0, 'MILL', 'look', 'HOE'), ('L0', 'MILL', 'gesture', 'HC-MOT-073'), (0, 'HOE', 'look', 'MILL'), ('L1', 'HOE', 'emo', 'HC-MOT-058')])
    s.shot('MCU', on='PICKLE', lines=[('PICKLE', 'I told you. Kindness doesn\'t keep. Pickles keep.', dict(wait=.4))], do=[(0, 'PICKLE', 'look', 'HOE')], post=.2)
    s.shot('MCU', on='REN', lines=[('REN', 'There\'s no enemy. So now they\'re angry with me. That\'s all right. It\'s much better this way round.', dict(wait=.5))], do=[(0, 'REN', 'look', 'MILL'), ('L0+2.5', 'REN', 'emo', 'HC-MOT-062')], post=.6)
    s.amb(CROWD, -2)
    s.music(FUN, -8, fade_in=.6)
    return s


def s17():
    s = inside('S17', 'The best gatekeeper', 'cq_ngay_gio')
    s.who('PENG', PENG, 1130, -1, 'HC-MOT-001', V['PENG'])
    s.who('REN', REN, 860, 1, 'stand', V['REN'])
    s.who('GIRL', GIRL, 1420, -1, 'stand', V['GIRL'])
    s.who('PICKLE', PICKLE, 580, 1, 'stand', V['PICKLE'])
    s.prop(BOARD, 980, 600, z=-6, scale=.95)
    s.crowd(FOLK, 6, 120, 760, 842, 848, ['HC-MOT-016', 'HC-MOT-010'], faces=1, seed=52, s0=.84, s1=.88, dim=.12)
    s.shot('MS', on=['REN', 'PENG'], lines=[('REN', 'Good morning, Peng. I left my token on the table.', dict(wait=.3)), ('PENG', 'No token, no entry!', dict(wait=.3))], do=[(0, 'REN', 'look', 'PENG'), (0, 'PENG', 'look', 'REN'), ('L1', 'PENG', 'emo', 'HC-MOT-057'), ('L1e', 'REN', 'emo', 'HC-MOT-062'), ('L1e', 'REN', 'gesture', 'HC-MOT-044')], post=.7)
    s.shot('FS', on=['PICKLE', 'PENG'], lines=[('PICKLE', 'With Peng on the gate, even a fly needs a token!', dict(wait=.3))], do=[(0, 'PICKLE', 'look', 'PENG'), (0, 'REN', 'look', 'PENG')], sfx=[('L0e', CLAP, 0)], post=.8)
    s.tell('Eighteen days without a mistake. For the first time in his life, Peng was somebody.', 'MCU', on='PENG', cam=PUSH, wait=.3, do=[(0, 'PENG', 'look', (600, 640)), (0, 'PENG', 'emo', 'HC-MOT-051')])
    s.shot('MS', on=['PENG', 'GIRL'], lines=[('GIRL', 'Father? You sounded like somebody else.', dict(wait=.5))], do=[(0, 'GIRL', 'look', 'PENG'), (0, 'PENG', 'look', (600, 640)), ('L0', 'PENG', 'face', 1), ('L0+.5', 'PENG', 'look', 'GIRL'), ('L0e', 'PENG', 'emo', 'HC-MOT-061')], post=.9)
    s.amb(CROWD, -9).amb(BIRDS, -11)
    return s


def s18():
    s = road('S18', 'From the south', 'ww2_pho_mua', 'bao')
    s.who('OLD', OLD, 420, 1, 'HC-MOT-001', None)
    s.tell('That same evening, a man came up the road from the south.', 'FS', on=['OLD'], dx=300, wait=.6, do=[(0, 'OLD', 'move', 900, dict(dur=8., gait='HC-MOT-074')), (0, 'OLD', 'look', (1800, 700))], sfx=[(.2, BARE, -3)], post=1.)
    s.tell('There wasn\'t much left of his coat. It was held together by a piece of straw rope.', 'AT', at=(990, 700, 2.4), wait=.4, do=[(0, 'OLD', 'move', 1060, dict(dur=5., gait='HC-MOT-074'))], post=.4)
    s.tell('He saw the city, with all its people in it. And he smiled. Then it began to rain.', 'MCU', on='OLD', cam=PUSH, wait=.6, do=[(-.1, 'OLD', 'base', 'HC-MOT-001'), (0, 'OLD', 'look', (1800, 640)), (3., 'OLD', 'emo', 'HC-MOT-052')], sfx=[('L0e-.8', THUNDER, 0)], post=1.2)
    s.amb(WIND, -4)
    s.music(WAIT, -6, fade_in=1.)
    return s


def s19():
    s = outside('S19', 'No token', 'ww2_pho_mua')
    s.who('PENG', PENG, 800, 1, 'stand', V['PENG'])
    s.who('LIN', LIN, 570, 1, 'stand', V['LIN'])
    s.who('OLD', OLD, 1110, -1, 'HC-MOT-001', None)
    s.prop(BOARD, 455, 640, z=-6, scale=.8)
    s.vfx('HC-VFX-034', 0, 0, **DOWNPOUR)
    s.shot('MS', on=['PENG', 'OLD'], lines=[('PENG', 'Token! Have you got a token?', dict(wait=.3, tone='shout'))], do=[(0, 'PENG', 'look', 'OLD'), (0, 'OLD', 'look', 'PENG')], post=.3)
    s.tell('The old man pointed at the little roof over the gate. He pointed at the sky. Then he held out his hands. They were empty.', 'FS', on=['LIN', 'OLD'], wait=.3, do=[(0, 'OLD', 'look', (560, 440)), (.4, 'OLD', 'gesture', 'HC-MOT-030'), (3., 'OLD', 'look', (1200, 200)), (5.4, 'OLD', 'look', 'PENG'), (5.4, 'OLD', 'gesture', 'HC-MOT-028'), (0, 'PENG', 'look', 'OLD'), (0, 'LIN', 'look', 'OLD')], post=.4)
    s.shot('MCU', on='PENG', lines=[('PENG', 'Then you can\'t come in! And you can\'t stand under there! The roof belongs to the gate!', dict(wait=.3, tone='shout'))], do=[(0, 'PENG', 'look', 'OLD'), (0, 'PENG', 'emo', 'HC-MOT-056')])
    s.shot('MS', on=['LIN', 'PENG'], lines=[('LIN', 'Uncle Peng. He\'s very old.', dict(wait=.4)), ('PENG', 'Last year\'s was very old, too.', dict(wait=.7, tone='quiet'))], do=[(0, 'LIN', 'look', 'PENG'), (0, 'PENG', 'look', 'OLD'), ('L1', 'PENG', 'look', (860, 900)), ('L1', 'PENG', 'emo', 'HC-MOT-054')], post=.4)
    s.shot('MCU', on='PENG', lines=[('PENG', 'Don\'t smile! It\'s the rule! If I open this gate, seven thousand people can\'t sleep!', dict(wait=.2, tone='shout'))], do=[(0, 'PENG', 'look', 'OLD'), (0, 'PENG', 'emo', 'HC-MOT-057')])
    s.tell('The old man looked at the board with the rule for a very long time. Then he nodded. He looked almost pleased.', 'CU', on='OLD', wait=1., do=[(0, 'OLD', 'look', (455, 620)), (0, 'OLD', 'emo', 'HC-MOT-061'), (4.8, 'OLD', 'gesture', 'HC-MOT-038'), (5.4, 'OLD', 'emo', 'HC-MOT-052')], post=1.4)
    s.amb('HC-SFX-104', -5).amb(THUNDER, -10, t1='S1')
    return s


def s20():
    s = inside('S20', 'Half a piece of bread', 'cq_dem_vay')
    s.who('GIRL', GIRL, 1190, 1, 'squat', V['GIRL'])
    s.who('PENG', PENG, 830, 1, 'stand', V['PENG'], hidden=True)
    s.prop('HC-PRP-159', 1010, 896, z=5, mau='lua')
    s.vfx('HC-VFX-034', 0, 0, **INDOORS)
    s.shot('MS', on='GIRL', dx=40, lines=[('GIRL', 'Here. It\'s very hard. But you can dip it in the rain.', dict(wait=.7, tone='quiet'))], do=[(0, 'GIRL', 'look', (1300, 880)), ('L0', 'GIRL', 'gesture', 'HC-MOT-028')], sfx=[(.2, CLOTH, -6)], post=.3)
    s.tell('Under the gate, a hand took the bread. It broke it in two. And it pushed one half back in again.', 'MCU', on='GIRL', dx=40, cam=PUSH, wait=.3, do=[(0, 'GIRL', 'look', (1300, 890)), (5.4, 'GIRL', 'emo', 'HC-MOT-052')], post=.7)
    s.shot('MCU', on='GIRL', lines=[('GIRL', 'Why have you got straw around you? Haven\'t you got a belt?', dict(wait=.4, tone='quiet'))], do=[(0, 'GIRL', 'look', (1300, 880))], post=.9)
    s.shot('MS', on=['PENG', 'GIRL'], lines=[('GIRL', 'Father, he only smiles. He doesn\'t say anything. And he\'s lost his belt.', dict(wait=.5)), ('PENG', 'Come away from there. Don\'t... don\'t make it hard for me.', dict(wait=.6, tone='quiet'))], do=[(-.1, 'PENG', 'show'), (0, 'GIRL', 'face', -1), (0, 'GIRL', 'look', 'PENG'), (0, 'PENG', 'look', 'GIRL'), ('L1', 'PENG', 'emo', 'HC-MOT-054'), ('L1', 'PENG', 'look', (1290, 700))], post=.9)
    s.amb('HC-SFX-104', -8).amb(DRIP, -5)
    return s


def s21():
    s = inside('S21', 'A finger\'s width', 'cq_dem_vay')
    s.who('PENG', PENG, 1000, 1, 'stand', V['PENG'])
    s.who('GIRL', GIRL, 740, 1, 'sit_floor', V['GIRL'])
    s.prop('HC-PRP-159', 880, 890, z=-3, mau='lua')
    s.prop('HC-PRP-959', 1310, 886, z=-4, scale=.95, luc=(1.6, 4.6, 7.6))
    s.vfx('HC-VFX-034', 0, 0, **INDOORS)
    s.tell('Three times that night, he put his hand on the bolt. Three times, he lifted it by the width of a finger. And three times, he put it back.', 'MLS', on=['PENG'], dx=90, cam=PUSH, wait=.8, do=[(0, 'PENG', 'look', (1290, 640)), (1.2, 'PENG', 'gesture', 'HC-MOT-028'), (4.3, 'PENG', 'gesture', 'HC-MOT-028'), (7.3, 'PENG', 'gesture', 'HC-MOT-028'), (0, 'GIRL', 'look', 'PENG')], sfx=[(1.6, BAR, -4), (4.6, BAR, -5), (7.6, BAR, -6)], post=1.)
    s.shot('MCU', on='PENG', lines=[('PENG', 'Are you still there? ... Here, take my rain cape. A cape doesn\'t need a token.', dict(wait=.6, tone='quiet'))], do=[(0, 'PENG', 'look', (1300, 880)), ('L0+2.', 'PENG', 'gesture', 'HC-MOT-028')], sfx=[('L0e', CLOTH, 0)], post=.7)
    s.shot('MS', on=['GIRL', 'PENG'], lines=[('GIRL', 'Just open it, Father.', dict(wait=.4, tone='quiet')), ('PENG', 'I know. I know that I should. But last year, I knew it, too.', dict(wait=1.1, tone='quiet'))], do=[(0, 'GIRL', 'look', 'PENG'), (0, 'PENG', 'look', (1290, 700)), ('L1', 'PENG', 'look', (1160, 900)), ('L1', 'PENG', 'emo', 'HC-MOT-055')], post=2.)
    s.amb(RAIN, -4).amb(DRIP, -8)
    s.music(QUIET, -6, t0='S1', fade_in=1.5)
    return s


def s22():
    s = outside('S22', 'News comes late', 'cq_som_mai', mo=True)
    s.who('PENG', PENG, 860, 1, 'stand', V['PENG'])
    s.who('GIRL', GIRL, 560, 1, 'squat', V['GIRL'])
    s.who('RUN', RUN, 2050, -1, 'stand', V['RUN'], hidden=True)
    s.who('REN', REN, 330, 1, 'stand', None, hidden=True)
    s.prop(CAPE, 1010, 902, z=6)
    s.tell('In the morning, there was nobody there. The cape was lying on the driest step. It was folded. And over the gate, somebody had pushed the loose tile back into its place.', 'MLS', on=['GIRL', 'PENG'], dx=60, cam=PUSH, wait=.8, do=[(0, 'PENG', 'look', (1010, 870)), (0, 'GIRL', 'look', (1010, 870))], post=1.1)
    s.shot('FS', on=['GIRL', 'RUN'], dx=-160, lines=[('RUN', 'I\'ve got a token! I\'ve got a token! There\'s no war! Chu has called it off!', dict(wait=.8, tone='shout'))], do=[(-.1, 'RUN', 'show'), (-.1, 'REN', 'show'), (0, 'RUN', 'move', 1200, dict(dur=3.6, gait='HC-MOT-022')), (.6, 'PENG', 'look', 'RUN'), (.6, 'GIRL', 'look', 'RUN'), (0, 'RUN', 'look', 'PENG'), ('L0e', 'PENG', 'emo', 'HC-MOT-059')], sfx=[('L0e', CROWD, 3), ('L0e+.2', CLAP, 1)], post=.6)
    s.shot('MS', on=['PENG', 'RUN'], lines=[('RUN', 'An old man went to see the king! On foot! Ten days and ten nights!', dict(wait=.3)), ('RUN', 'He took off his belt, and made a city out of it! Nine attacks, and it didn\'t fall!', dict(wait=.2)), ('RUN', 'And then he went home, and he forgot his belt!', dict(wait=.2))], do=[(0, 'RUN', 'look', 'PENG'), (0, 'PENG', 'look', 'RUN'), ('L0', 'RUN', 'gesture', 'HC-MOT-073'), ('L2', 'PENG', 'emo', 'HC-MOT-052')], post=.3)
    s.hush('CU', 'GIRL', 2.8, dx=-70, do=[(0, 'GIRL', 'look', 'RUN'), (.6, 'GIRL', 'look', (1010, 870)), (.8, 'GIRL', 'emo', 'HC-MOT-061')])
    s.shot('CU', on='GIRL', dx=-70, lines=[('GIRL', 'Father. The man last night hadn\'t got a belt.', dict(wait=.3, tone='quiet'))], do=[(0, 'GIRL', 'look', 'PENG')], post=.6)
    s.hush('CU', 'PENG', 3.6, do=[(0, 'PENG', 'look', 'GIRL'), (.5, 'PENG', 'emo', 'HC-MOT-056'), (1.6, 'PENG', 'look', (1010, 870)), (2.4, 'PENG', 'look', (1900, 700))])
    s.amb(BIRDS, -8, t1='S2e').amb(CROWD, -5, t0='S1', t1='S2e')
    s.quiet('S2e', 'S5e')
    return s


def s23():
    s = outside('S23', 'You can come in now', 'cq_ngay_gio', mo=True)
    s.who('PENG', PENG, 660, 1, 'stand', V['PENG'])
    s.prop(STEPS, 1080, 940, z=8, scale=1.1)
    s.prop(COW, 1740, 880, z=2, cui=1., scale=.8, flip=True)
    s.shot('FS', on=['PENG'], dx=330, lines=[('PENG', 'Wait! You can come in! You can come in now!', dict(wait=.4, tone='shout'))], do=[(0, 'PENG', 'move', 1180, dict(dur=4.6, gait='HC-MOT-022')), (0, 'PENG', 'look', (1900, 700))], sfx=[(0, GATE, 0)], post=.8)
    s.tell('There were two rows of footprints in the mud. They were full of rain, and there was a small piece of sky in every one. Then came the grass, and they stopped.', 'AT', at=(1330, 815, 1.85), cam=SLIDE, wait=.6, post=.8)
    s.shot('MCU', on='PENG', lines=[('PENG', '... I\'ve opened it. It\'s open.', dict(wait=1.4, tone='quiet'))], do=[(-.1, 'PENG', 'base', 'HC-MOT-016'), (0, 'PENG', 'look', (1900, 680)), (0, 'PENG', 'emo', 'HC-MOT-055')], post=1.4)
    s.tell('Only Butter had seen which way he went. She went on eating.', 'WS', on=['PENG'], dx=220, cam=PULL, wait=.4, do=[(0, 'PENG', 'look', (1900, 700))], sfx=[('L0e+.4', OX, -3)], post=1.8)
    s.amb(FROGS, -6).amb(WIND, -9)
    s.music(LOSS, -5, t0='S1', fade_in=1.5)
    return s


def s24():
    s = inside('S24', 'The handwriting', 'med_lang_chieu')
    s.who('PENG', PENG, 1130, -1, 'kneel', V['PENG'])
    s.who('REN', REN, 850, 1, 'stand', V['REN'])
    s.prop(BOARD, 980, 600, z=-6, scale=.95)
    s.prop(BOARD, **CAN, t0='S2', t1='S3', can=True)
    s.shot('MLS', on=['REN', 'PENG'], lines=[('PENG', 'It was him. I sent him away. He stood in the rain the whole night.', dict(wait=.8, tone='quiet'))], do=[(0, 'PENG', 'look', (1000, 900)), (0, 'REN', 'look', 'PENG'), ('L0e', 'REN', 'emo', 'HC-MOT-052')], post=.3)
    s.tell('Master Ren started to laugh. He laughed until the tears came, and then they were real ones.', 'MCU', on='REN', cam=PUSH, wait=.4, do=[(0, 'REN', 'look', 'PENG'), (0, 'REN', 'emo', 'HC-MOT-051'), (3.6, 'REN', 'emo', 'HC-MOT-055'), (3.6, 'REN', 'gesture', 'HC-MOT-045')], sfx=[(.2, 'HC-SFX-032', -2)], post=.8)
    s.shot('AT', at=(960, 540, 1.), cam=PUSH, lines=[('REN', 'No token, no entry. Do you know who wrote that?', dict(wait=.5, tone='quiet'))], post=.8)
    s.shot('MS', on=['REN', 'PENG'], lines=[('PENG', '... No.', dict(wait=.4, tone='quiet')), ('REN', 'My teacher did. If you had opened that gate, he would have been furious.', dict(wait=1., tone='quiet'))], do=[(0, 'REN', 'look', 'PENG'), (0, 'PENG', 'look', 'REN'), ('L1+1.', 'PENG', 'emo', 'HC-MOT-059'), ('L1', 'REN', 'emo', 'HC-MOT-062')], post=1.)
    s.shot('CU', on='PENG', lines=[('PENG', 'So that\'s why he nodded.', dict(wait=1.2, tone='quiet'))], do=[(0, 'PENG', 'look', (980, 600)), ('L0', 'PENG', 'emo', 'HC-MOT-062')], post=1.6)
    s.amb(BIRDS, -10).amb(WIND, -11)
    return s


def s25():
    s = outside('S25', 'A roof outside the rules', 'ww1_binh_minh', xuan=True)
    s.who('PENG', PENG, 1120, 1, 'stand', V['PENG'])
    s.who('PICKLE', PICKLE, 870, 1, 'stand', V['PICKLE'])
    s.who('GIRL', GIRL, 1390, -1, 'sit_table', V['GIRL'], z=2)
    s.prop(ROOF, 1330, 902, z=-2)
    s.prop(JAR, 1500, 900, z=6, scale=.8)
    s.tell('People forgot. They wanted their money back for the millstones. But before the next rains came, Peng built a second roof. It stood ten steps in front of the gate.', 'WS', on=['PICKLE', 'GIRL'], cam=CRANE_DOWN, wait=.6, do=[(0, 'PENG', 'look', (1330, 480)), (0, 'PICKLE', 'look', (1330, 480)), (0, 'GIRL', 'look', 'PENG')], sfx=[(.4, 'HC-SFX-138', -4)], post=.4)
    s.shot('MS', on=['PICKLE', 'PENG'], lines=[('PICKLE', 'This one\'s outside the gate. So which rule does it belong to?', dict(wait=.3)), ('PENG', 'None. That\'s why I built it here.', dict(wait=.6))], do=[(0, 'PENG', 'face', -1), (0, 'PICKLE', 'look', 'PENG'), (0, 'PENG', 'look', 'PICKLE'), ('L1', 'PENG', 'emo', 'HC-MOT-051')], post=.3)
    s.tell('There was a bench, and there was a jar. And on the post, there was a new belt.', 'AT', at=(1480, 690, 2.), cam=SLIDE, wait=.4, post=.6)
    s.shot('MS', on=['PENG', 'GIRL'], lines=[('GIRL', 'Is he coming back, Father?', dict(wait=.4)), ('PENG', 'I don\'t know. Leave him some pickles.', dict(wait=.8))], do=[(0, 'PENG', 'face', 1), (0, 'PENG', 'look', 'GIRL'), (0, 'GIRL', 'look', 'PENG'), ('L1e', 'PENG', 'look', (1900, 700))], post=1.4)
    s.amb(BIRDS, -7).amb(WIND, -9)
    return s


def s26():
    s = outside('S26', 'Nobody knows', 'ww2_pho_mua', xuan=True)
    s.who('X', FOLK[0], 2050, -1, 'stand', None)
    s.prop(ROOF, 1330, 902, z=-2)
    s.prop(JAR, 1500, 900, z=6, scale=.8)
    s.vfx('HC-VFX-034', 0, 0, **DOWNPOUR)
    s.tell('This story is in a very old book. The book is called Mozi, after the man who walked. Maybe it happened. Maybe it didn\'t.', 'WS', cam=PUSH, wait=1., do=[(1., 'X', 'move', 1330, dict(dur=6., gait='HC-MOT-022'))], sfx=[(1., BARE, -3)], post=.8)
    s.tell('It ends like this. If you stop the trouble before it begins, nobody will know what you did. If you fight it in the daylight, everybody will know your name.', 'AT', at=(1330, 640, 1.7), wait=.6, do=[(-.1, 'X', 'base', 'HC-MOT-016'), (0, 'X', 'look', (1300, 300))], post=1.2)
    s.hush('WS', None, 8.6, cam=PULL, do=[(0, 'X', 'look', (1900, 700))])
    s.text('THE END', 'E-6.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=970, size=46, c='#fff4dc')
    s.amb('HC-SFX-104', -7).amb(RAIN, -10)
    return s


def film():
    scenes = respell([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s14b, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)], SAY)
    return make('CQ-07', 'The Gatekeeper in the Rain', scenes, score=[dict(id=CLOSE, t0='S25+22', t1='S26e', gain=-2, fade_in=2., fade_out=3.)],
                chapters=[('The enemy is late', 'S1'), ('One rule', 'S4'), ('The city goes shopping', 'S6'), ('It has got horns', 'S9'), ('Everybody tells the truth', 'S12'), ('The tenth morning', 'S14'), ('The best gatekeeper', 'S17'),
                          ('No token', 'S19'), ('News comes late', 'S22'), ('A roof outside the rules', 'S25')])


THUMB = dict(scene='S19', at=1.5, text='STAY|OUT', side='left', zoom=1.35, dx=290, dy=40)
SEO = dict(
    title='They Waited 18 Days for an Army. Nobody Asked Why It Never Came',
    alt_titles=['The Gatekeeper in the Rain | A Story from Ancient China', 'He Followed the Rule and Left an Old Man in the Rain', 'The War That Never Happened. Ancient China'],
    description="""China, in the fifth century BC. The great kingdom of Chu has built ladders as high as the clouds, and it is coming for the small city of Song. Seven thousand people buy pickles and millstones, stand on the wall, and wait.

Peng guards the gate. He is afraid of the dark, of strangers, and of decisions, and he has been given exactly one rule. No token, no entry. Not for a drunken cousin. Not for a cow. And not for a very old man with wrapped feet, who comes up the road one evening in the pouring rain.

The Gatekeeper in the Rain is an animated short film about waiting, about rules, and about a war that did not happen. It is based on a famous chapter of the Mozi, a book from the Warring States period: ten days and ten nights on foot, a belt on a palace floor, and a gatekeeper who did his job. Whether it really happened, nobody knows. Peng, his daughter Sparrow, Auntie Pickle, Lin and Master Ren are invented.

New animated history stories on this channel. Subscribe if you like the people history forgot to write down.""",
    keywords=['ancient china story', 'mozi', 'warring states period', 'mohism', 'chinese philosophy', 'animated history', 'stickman animation', 'animated short film', 'historical short film', 'story with a twist', 'war that never happened', 'chinese history',
              'father and daughter story', 'stick figure film', 'emotional animated story'],
    hashtags=['#AncientChina', '#AnimatedShortFilm', '#History', '#Stickman'],
    playlist='Stickman Historical Cinema: Warring States China',
    pinned_comment='Would you have opened the gate? And did you see what the old man was wearing around his waist?')
