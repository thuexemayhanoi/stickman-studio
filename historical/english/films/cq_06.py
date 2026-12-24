"""The Box Nobody Wanted to Win. English film from historical/films/CQ-06.film.txt."""
import math
import random

from ...core.registry import asset, get
from ..kit import CRANE_DOWN, PULL, PUSH, SLIDE, Sc, film as make
from .cq_01 import CAN, respell


def pick(id, base, kieu, era='CQ'):
    """One figure out of a character set, as a character of its own, so that framing and eyelines use its real height."""
    @asset(id, f'{base} figure {kieu}', era=era, basis=f'figure {kieu} of {base}')
    def spec():
        return get(base)(kieu=kieu)
    return id


MU, CHAI, TAN, MOTHER = pick('HC-CHR-986', 'HC-CHR-057', 0), pick('HC-CHR-987', 'HC-CHR-057', 1), pick('HC-CHR-988', 'HC-CHR-045', 9), pick('HC-CHR-989', 'HC-CHR-045', 1)
WIFE, CARTER = pick('HC-CHR-990', 'HC-CHR-055', 0), pick('HC-CHR-991', 'HC-CHR-055', 1)
FU, BA, JIU, SOLD1, SOLD2 = 'HC-CHR-056', 'HC-CHR-058', 'HC-CHR-021', 'HC-CHR-049', 'HC-CHR-027'
V = dict(FU='EN-10', CHAI='EN-12', MU='EN-06', MOTHER='EN-26', JIU='EN-09', BA='EN-16', TAN='EN-04', WIFE='EN-21', CARTER='EN-03')
BOX, DOG, BOWL, THINGS = 'HC-PRP-050', 'HC-PRP-126', 'HC-PRP-047', 'HC-PRP-051'
RAIN, DRIP, NIGHT, BIRDS, WIND, LEAVES, CROWD, LAMP, MUD, DRUM, SNORE, COCK = (f'HC-SFX-{n:03d}' for n in (103, 53, 28, 112, 118, 120, 31, 141, 34, 67, 152, 101))
BRUSH, TALLY, COINS, WOOD, POT, CLOTH, KNIFE, SNAP, BREATH, BARK, STONE, ROOM = (f'HC-SFX-{n:03d}' for n in (122, 23, 148, 45, 33, 40, 22, 163, 156, 102, 39, 179))
CASE, EMPTY, LOSS, LINK, OPEN, CLOSE, LOWT = (f'HC-MUS-{n:03d}' for n in (26, 20, 75, 78, 18, 80, 19))
SAY = {'Chai': 'Chigh', 'Mu': 'Moo', 'Tan': 'Tahn', 'Jiu': 'Jyoh', 'Ba': 'Bah', 'Qin': 'Chin', 'Xi': 'Shee', 'Fu': 'Foo'}


def _marks(g, r, x, y, n, c='#2a1c10', w=9, a=.85, k=1.):
    """n signs under each other, strokes only."""
    for i in range(n):
        yy = y + i * 74 * k
        for _ in range(4):
            t = r.choice((0, 0, 90, 58, -48)) * math.pi / 180
            q, z, d = x + r.uniform(-14, 14) * k, yy + r.uniform(-20, 20) * k, r.uniform(12, 24) * k
            g.line([(q - d * math.cos(t), z - d * math.sin(t)), (q + d * math.cos(t), z + d * math.sin(t))], w, c, a)


@asset('HC-PRP-935', 'Army list on bamboo, very close: three names side by side', era='CQ', basis='bamboo slips with invented strokes; full-frame insert')
def ledger(g, moi=True, cao=None, sang=None):
    """moi: the fresh, blacker sign under the third name. cao: second at which a knife scrapes it off and a new one is written. sang: second at which the three names catch the light, one after another."""
    g.poly([(-1100, -620), (1100, -620), (1100, 620), (-1100, 620)], '#33241a', outline=False)
    r = random.Random('list')
    for i in range(-5, 6):
        x = i * 204
        lit = sang is not None and i in (-1, 0, 1) and g.t > sang + (i + 1) * .7
        g.poly([(x - 94, -640), (x + 94, -640), (x + 92, 640), (x - 95, 640)], '#d9bb78' if lit else '#b3935a' if i in (-1, 0, 1) else '#947749')
        g.line([(x - 74, -640), (x - 77, 640)], 9, '#f2dfa4', .4)
        _marks(g, r, x, -200, 2, a=.95 if i in (-1, 0, 1) else .5, w=11, k=1.35)
        if i != 1:
            _marks(g, r, x, 180, 1, a=.35, w=7)
        if lit:
            g.glow(x, -140, 190, '#ffe2a0', .22)
    x = 204
    if cao is None:
        if moi:
            _marks(g, random.Random('ran3'), x, 190, 1, '#0d0806', 12, 1., 2.)
    else:
        u = max(0., min(1., (g.t - cao) / 1.6))
        if u < 1:
            _marks(g, random.Random('ran3'), x, 190, 1, '#0d0806', 12, 1 - u, 2.)
        if u > 0:
            g.ellipse(x, 192, 64 * u, 74 * u, '#ecd9a4', outline=False, alpha=.75)
            rr = random.Random('curl')
            for _ in range(int(16 * u)):
                a, d = rr.uniform(.2, 2.9), rr.uniform(70, 190)
                g.curve([(x + d * math.cos(a), 220 + d * math.sin(a)), (x + d * math.cos(a) + 12, 212 + d * math.sin(a)), (x + d * math.cos(a) + 20, 226 + d * math.sin(a))], 5, '#e2c98c', .9)
        if g.t > cao + 2.1:
            _marks(g, random.Random('ill'), x, 190, 1, '#2a1c10', 12, min(1., (g.t - cao - 2.1) / .5), 1.3)
    for y in (-420, 420):
        g.line([(-1100, y - 6), (1100, y + 6)], 18, '#6e4a30', .95)
        g.line([(-1100, y - 10), (1100, y + 2)], 5, '#b98f62', .7)
    g.glow(-300, -350, 900, '#fff0c0', .18)


@asset('HC-PRP-936', 'Plain cloth ground for a full-frame insert', era='CQ', basis='hemp cloth')
def ground(g, c='#6a5a48', c2='#fff0cc'):
    g.poly([(-1100, -620), (1100, -620), (1100, 620), (-1100, 620)], c, outline=False)
    for i in range(60):
        g.line([(-1100, -610 + i * 21), (1100, -606 + i * 21)], 3, '#000000' if i % 2 else '#ffffff', .05)
    for i in range(90):
        g.line([(-1090 + i * 25, -620), (-1086 + i * 25, 620)], 2, '#000000', .045)
    g.glow(-200, -260, 1000, c2, .30)


@asset('HC-PRP-937', 'String of coins: one after another falls', era='CQ', basis='round coins with a square hole on a cord')
def coins(g, t0=0., cao=300., n=7):
    """Origin on the floor; the coins drop from height cao."""
    r = random.Random('coin')
    for i in range(n):
        u = g.t - t0 - i * .34
        x = r.uniform(-46, 46)
        if u < 0:
            continue
        T = .42
        y = -cao * (1 - min(1., u / T) ** 2)
        if u > T:
            v = u - T
            y = -max(0., 34 * math.sin(min(math.pi, v * 9))) * (1 if v < .35 else 0)
            x += min(v, .5) * 60 * r.choice((-1, 1))
        k = 1. if u < T + .3 else .35
        g.ellipse(x, y - 4, 15, 15 * k, '#a58a4e')
        g.poly([(x - 4, y - 4 - 4 * k), (x + 4, y - 4 - 4 * k), (x + 4, y - 4 + 4 * k), (x - 4, y - 4 + 4 * k)], '#3a2c18', outline=False)


@asset('HC-PRP-938', 'Bamboo strips under the ground', era='CQ', basis='slips found in the grave of a Qin clerk; mud rises, two thousand years later a light comes on')
def buried(g, bun=1., den=6., luoc=True):
    """bun: second at which the mud begins to rise. den: second at which the light comes on."""
    g.poly([(-1100, -620), (1100, -620), (1100, 620), (-1100, 620)], '#2a2018', outline=False)
    r = random.Random('grave')
    u = max(0., min(1., (g.t - bun) / 3.4))
    v = max(0., min(1., (g.t - den) / 1.8))
    for i in range(15):
        x = -760 + i * 108 + r.uniform(-8, 8)
        a = r.uniform(-2.5, 2.5)
        with g.at(x, 30, a):
            g.poly([(-44, -330), (44, -332), (43, 330), (-45, 328)], '#cda86a' if v < .5 else '#b98f58')
            _marks(g, r, 0, -240, 6, a=.8, w=6, k=1.)
    if u > 0 and v < 1:
        top = 620 - 1300 * u
        pts = [(x, top + 26 * math.sin(x * .006 + 1.3) + 12 * math.sin(x * .021)) for x in range(-1100, 1101, 50)]
        g.poly([*pts, (1100, 640), (-1100, 640)], '#4a3a2a', outline=False, alpha=1 - v)
        rr = random.Random('stones')
        for _ in range(46):
            x, y = rr.uniform(-1080, 1080), rr.uniform(-600, 620)
            if y > top + 40:
                g.ellipse(x, y, rr.uniform(8, 26), rr.uniform(6, 16), rr.choice(('#5f4c38', '#3a2c20', '#6d5a44')), outline=False, alpha=1 - v)
    if v > 0:
        g.poly([(-1100, -620), (1100, -620), (1100, 620), (-1100, 620)], '#dfeaf0', outline=False, alpha=.07 * v)
    g.glow(0, -500, 1300, '#fff3d6', .42 * v)
    if luoc and v > 0:
        g.curve([(-34, -262), (-20, -284), (0, -291), (20, -284), (34, -262)], 9, '#241208', v)
        g.line([(-36, -261), (36, -261)], 8, '#241208', v)
        for j in range(9):
            if j not in (4, 5):
                g.line([(-34 + j * 8.5, -261), (-34 + j * 8.5, -238)], 4, '#241208', v)


def court(id, title, look='ww2_pho_mua', troi='mua', **o):
    return Sc(id, title, 'HC-BG-042', look, 'yard', bg_opts=dict(troi=troi, **o))


def office(id, title, look='ww1_van_phong'):
    return Sc(id, title, 'HC-BG-012', look, 'office')


def jail(id, title, look='cq_dem_vay', troi='dem', bat=1):
    return Sc(id, title, 'HC-BG-043', look, 'room', bg_opts=dict(troi=troi, bat=bat))


UP = dict(y=742, scale=.84)


def bench(s, chai=680, mu=970, jiu=None):
    """The hearing under the roof."""
    s.who('BA', BA, 390, 1, 'HC-MOT-001', V['BA'], **UP)
    s.who('FU', FU, 120, 1, 'formal', V['FU'], z=-4, **UP)
    s.who('CHAI', CHAI, chai, -1, 'stand', V['CHAI'], **UP)
    s.who('MU', MU, mu, -1, 'tired', V['MU'], **UP)
    if jiu:
        s.who('JIU', JIU, jiu, -1, 'stand', V['JIU'], **UP)


def s1():
    s = court('S1', 'Four days in step')
    s.who('CHAI', CHAI, 1500, -1, 'HC-MOT-001', V['CHAI'])
    s.who('MU', MU, 1800, -1, 'HC-MOT-001', V['MU'])
    s.who('FU', FU, 660, 1, 'formal', V['FU'])
    s.prop(BOX, 1080, 906, z=10, t0='S1-.05')
    s.tell(['Southern China, 227 BC. In the army of Qin, one proof of courage took you one step up in rank.', 'So proof came back from the war in boxes. With a seal on them.',
            'Nobody liked to open them.'], 'WS', on=['FU', 'CHAI'], cam=CRANE_DOWN, wait=.6,
           do=[(0, 'CHAI', 'move', 960, dict(dur=11.5, gait='HC-MOT-018')), (0, 'MU', 'move', 1210, dict(dur=11.5, gait='HC-MOT-018')), (0, 'CHAI', 'look', 'FU'), (0, 'MU', 'look', 'CHAI')], sfx=[(1., MUD, -2)], post=.8)
    s.shot('MLS', on=['CHAI', 'MU'], lines=[('CHAI', 'It\'s mine! I had it first!', dict(wait=.3, tone='shout')), ('MU', 'It\'s mine. He was only holding it.', dict(wait=.2)), ('CHAI', 'For four days? Who holds something for four days?', dict(wait=.1, tone='shout'))],
           do=[(0, 'CHAI', 'face', 1), (0, 'CHAI', 'look', 'MU'), (0, 'MU', 'look', 'CHAI'), ('L0', 'CHAI', 'gesture', 'HC-MOT-073'), ('L2', 'CHAI', 'gesture', 'HC-MOT-037')])
    s.shot('MCU', on='FU', lines=[('FU', 'Wipe your feet, please.', dict(wait=.7))], do=[(0, 'FU', 'look', (1080, 900)), ('L0', 'FU', 'look', 'CHAI')], post=.5)
    s.tell('Fu was the court clerk. He had written down four hundred cases. This was the only one in which both sides were afraid of winning.', 'FS', on=['FU', 'MU'], cam=PUSH, wait=.3, do=[(0, 'CHAI', 'face', -1), (0, 'CHAI', 'look', 'FU'), (0, 'MU', 'look', 'FU'), (0, 'FU', 'look', (1080, 860))], post=1.)
    s.text('THE CASE OF THE LIGHT BOX', 'S3+5.', 'E', y=790, size=84, spacing=6, plate=.6)
    s.text('A story from ancient China', 'S3+5.4', 'E', y=870, size=42, c='#fff4dc')
    s.amb(RAIN, -2).amb(DRIP, -9)
    return s.cut('ripple')


def s2():
    s = office('S2', 'Everybody concerned')
    s.who('FU', FU, 1180, -1, 'formal', V['FU'])
    s.who('CHAI', CHAI, 800, 1, 'stand', V['CHAI'])
    s.who('MU', MU, 600, 1, 'tired', V['MU'])
    s.prop(BOX, 1000, 896, z=6)
    s.shot('MS', on=['MU', 'FU'], lines=[('FU', 'There is one claim. There is another claim. So there is a case. And until the case is closed, nobody opens this box.', dict(wait=.4))], do=[(0, 'FU', 'look', 'CHAI'), (0, 'CHAI', 'look', 'FU'), (0, 'MU', 'look', 'FU'), ('L0+5.', 'FU', 'look', (1000, 860))], sfx=[('L0e', TALLY, 0)], post=.4)
    s.tell('For one second, both of them breathed out. Then they remembered to look angry.', 'MCU', on=['MU', 'CHAI'], wait=.3, do=[(.2, 'CHAI', 'gesture', 'HC-MOT-041'), (.2, 'MU', 'emo', 'HC-MOT-052'), (.2, 'CHAI', 'emo', 'HC-MOT-052'), (3., 'CHAI', 'emo', 'HC-MOT-058'), (3.3, 'MU', 'emo', 'HC-MOT-058'), (3., 'CHAI', 'face', -1), (3., 'CHAI', 'look', 'MU'), (3.3, 'MU', 'look', 'CHAI')], sfx=[(.2, BREATH, -4)], post=.7)
    s.shot('MS', on=['CHAI', 'FU'], lines=[('CHAI', 'And when does it get opened?', dict(wait=.2)), ('FU', 'When everybody concerned is here.', dict(wait=.3)), ('CHAI', 'Everybody? Who\'s everybody?', dict(wait=.3))], do=[(0, 'CHAI', 'face', 1), (0, 'CHAI', 'look', 'FU'), (0, 'FU', 'look', 'CHAI'), ('L2e', 'FU', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='MU', lines=[('MU', 'He\'s only asking. He asks a lot.', dict(wait=.7))], do=[(0, 'MU', 'look', 'FU')], post=.6)
    s.amb(RAIN, -11).amb(ROOM, -9)
    s.music(CASE, -6, t0='S1', fade_in=1.)
    return s


def s3():
    s = office('S3', 'On the other side of Stream', 'ww1_lan_dem')
    s.who('CHAI', CHAI, 560, 1, 'stand', V['CHAI'])
    s.who('FU', FU, 300, 1, 'formal', V['FU'])
    s.vfx('HC-VFX-033', 1230, 880, doi=(.94, .98))
    s.tell('Chai made his statement first. He made it with both arms.', 'WS', on=['FU'], dx=530, cam=PUSH, wait=.4, do=[(0, 'CHAI', 'look', (1200, 600)), (0, 'FU', 'look', 'CHAI')], post=.2)
    s.shot('AT', at=(1115, 590, 1.5), lines=[('CHAI', 'The moon was as bright as day! I jumped over the stream! And then the bush moved!', dict(wait=.2, tone='shout'))], do=[(0, 'CHAI', 'look', (1200, 600)), ('L0', 'CHAI', 'gesture', 'HC-MOT-073')])
    s.shot('MS', on=['FU', 'CHAI'], lines=[('FU', 'What was the stream called?', dict(wait=.4)), ('CHAI', 'It was called... Stream.', dict(wait=.6))], do=[(0, 'CHAI', 'face', -1), (0, 'CHAI', 'look', 'FU'), (0, 'FU', 'look', 'CHAI'), ('L1', 'CHAI', 'look', (400, 300))])
    s.shot('MCU', on='FU', lines=[('FU', 'And where did you get what is in the box?', dict(wait=.4))], do=[(0, 'FU', 'look', 'CHAI')])
    s.shot('MCU', on='CHAI', lines=[('CHAI', 'On the other side of Stream.', dict(wait=.6))], do=[(0, 'CHAI', 'face', -1), (0, 'CHAI', 'look', 'FU'), ('L0', 'CHAI', 'emo', 'HC-MOT-063')], post=.8)
    s.amb(RAIN, -13).amb(LAMP, -8)
    return s


def s4():
    s = office('S4', 'An arm\'s length', 'ww1_lan_dem')
    s.who('MU', MU, 560, 1, 'tired', V['MU'])
    s.who('FU', FU, 300, 1, 'formal', V['FU'])
    s.vfx('HC-VFX-033', 1230, 880, doi=(.03, .97))
    s.tell('Then it was Mu\'s turn. He did not move at all.', 'WS', on=['FU'], dx=530, wait=.5, do=[(0, 'MU', 'look', (1200, 600)), (0, 'FU', 'look', 'MU')], post=.3)
    s.shot('AT', at=(1115, 590, 1.5), lines=[('MU', 'It was raining. There was no moon. There was a bridge.', dict(wait=.3))], do=[(0, 'MU', 'look', (1200, 600))])
    s.shot('MS', on=['FU', 'MU'], lines=[('FU', 'Chai says there was a moon.', dict(wait=.4)), ('MU', 'Does he? Then I must have been standing in the rain.', dict(wait=.7))], do=[(0, 'MU', 'face', -1), (0, 'MU', 'look', 'FU'), (0, 'FU', 'look', 'MU')])
    s.shot('MCU', on='FU', lines=[('FU', 'How far away from each other were you?', dict(wait=.6))], do=[(0, 'FU', 'look', 'MU'), (0, 'FU', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='MU', lines=[('MU', 'About an arm\'s length.', dict(wait=.8))], do=[(0, 'MU', 'face', -1), (0, 'MU', 'look', 'FU')], post=.9)
    s.amb(RAIN, -7).amb(LAMP, -9)
    s.music(CASE, -7, t0='S1', fade_in=1.)
    return s


def s5():
    s = court('S5', 'Nobody wants to win')
    bench(s)
    s.shot('AT', at=(590, 560, 1.62), lines=[('BA', 'I have a bad foot, and forty more cases. The credit goes to the short one. Go home.', dict(wait=.5))], do=[(0, 'BA', 'look', 'CHAI'), (0, 'CHAI', 'look', 'BA'), (0, 'MU', 'look', 'BA'), (0, 'FU', 'look', 'BA')])
    s.shot('MCU', on='CHAI', lines=[('CHAI', 'No! You can\'t! The thin one doesn\'t agree yet!', dict(wait=.2))], do=[(0, 'CHAI', 'look', 'BA'), ('L0', 'CHAI', 'emo', 'HC-MOT-056')])
    s.shot('MCU', on='BA', lines=[('BA', 'Then it goes to the thin one!', dict(wait=.3))], do=[(0, 'BA', 'look', 'MU')])
    s.shot('MCU', on='MU', lines=[('MU', 'He is still arguing, sir.', dict(wait=.6))], do=[(0, 'MU', 'look', 'BA'), ('L0+.8', 'MU', 'look', 'CHAI')], post=.3)
    s.shot('MCU', on='BA', lines=[('BA', 'Sixteen years I have been sitting here. I have never seen anybody so unhappy about winning.', dict(wait=.5))], do=[(0, 'BA', 'look', 'CHAI'), ('L0', 'BA', 'gesture', 'HC-MOT-041')], post=.5)
    s.amb(RAIN, -4).amb(DRUM, -10, t1='S1')
    return s


def s6():
    s = jail('S6', 'Three bowls')
    s.who('CHAI', CHAI, 620, 1, 'sit_floor', V['CHAI'])
    s.who('MU', MU, 1290, -1, 'sit_floor', V['MU'])
    s.who('FU', FU, 1790, -1, 'formal', None, z=8)
    s.tell('They were locked up in separate cells, so that they would not kill each other. All day long, they shouted at the wall.', 'WS', on=['CHAI', 'MU'], cam=PUSH, wait=.5, do=[(0, 'FU', 'hide'), (0, 'CHAI', 'look', (960, 600)), (0, 'MU', 'look', (960, 600))])
    s.shot('MS', on='CHAI', dx=90, lines=[('CHAI', 'Long legs! Tomorrow I\'m going to argue you into the ground!', dict(wait=.1, tone='shout'))], do=[(0, 'CHAI', 'look', (960, 640)), ('L0', 'CHAI', 'gesture', 'HC-MOT-030')])
    s.shot('MS', on='MU', dx=-90, lines=[('MU', 'Eat something. You\'ll need your strength.', dict(wait=.6))], do=[(0, 'MU', 'look', (960, 800))], sfx=[(.2, POT, 0)], post=.5)
    s.shot('MCU', on='CHAI', lines=[('CHAI', '... Did you leave some for him?', dict(wait=1., tone='quiet'))], do=[(0, 'CHAI', 'look', (960, 800)), (0, 'CHAI', 'emo', 'HC-MOT-054')], post=.2)
    s.shot('MCU', on='MU', lines=[('MU', 'I did.', dict(wait=.8, tone='quiet'))], do=[(0, 'MU', 'look', (960, 800)), (0, 'MU', 'emo', 'HC-MOT-054')], post=.7)
    s.tell('On his rounds that night, Fu counted two prisoners, and three bowls. He counted again.', 'FS', on=['CHAI', 'FU'], cam=PULL, wait=.4, do=[(-.1, 'FU', 'show'), (0, 'FU', 'look', (960, 790)), (0, 'FU', 'emo', 'HC-MOT-061')], post=1.2)
    s.prop(BOWL, 760, 893, z=4, scale=.8, chi='bat')
    s.prop(BOWL, 1170, 893, z=4, scale=.8, chi='bat')
    s.amb(DRIP, -4).amb(NIGHT, -9)
    return s


def s7():
    s = court('S7', 'The dry stone', 'ww1_ben_cang')
    s.who('MOTHER', MOTHER, 1610, -1, 'stick', V['MOTHER'])
    s.who('FU', FU, 1330, 1, 'formal', V['FU'])
    s.who('G', SOLD2, 1830, -1, 'stand', None, z=-8, y=890)
    s.tell('Every morning, an old woman stood at the gate. She had been standing on the same stone for so long that it was the only dry one in the yard.', 'FS', on=['FU', 'MOTHER'], cam=PUSH, wait=.5, do=[(0, 'FU', 'look', 'MOTHER'), (0, 'MOTHER', 'look', (1100, 700)), (4., 'MOTHER', 'look', 'FU')], post=.3)
    s.talk(('MOTHER', 'I am asking about my son. They say that he ran away from the army.', dict(wait=.3)),
           ('FU', 'Is there anybody you would like to accuse, ma\'am?', dict(wait=.4)),
           ('MOTHER', 'Who would I accuse? Him?', dict(wait=.7)),
           ('FU', 'If nobody is accused, there is no case.', dict(wait=.5, tone='quiet')),
           ('MOTHER', 'The clerk before you said that, too. And the one before him.', dict(wait=.8, emo='sad', post=1.3)), wide='MS', every=20)
    s.amb(RAIN, -6).amb(DRIP, -8)
    return s


def s8():
    s = office('S8', 'The third name', 'ww1_lan_dem')
    s.who('FU', FU, 900, 1, 'write_knee', V['FU'])
    s.prop('HC-PRP-020', 1060, 896, z=6)
    s.prop('HC-PRP-935', **CAN, t0='S1', t1='S3', sang=.5)
    s.tell('He could not sleep. So he took down the army lists.', 'MLS', on='FU', dx=90, cam=PUSH, wait=.6, do=[(0, 'FU', 'look', (1060, 820))], sfx=[(.3, TALLY, 0)], post=.5)
    s.shot('AT', at=(960, 540, 1.), cam=PUSH, lines=[('FU', 'Chai. Mu. Tan. Three names in a row. So they shared one sleeping mat.', dict(wait=.4, tone='quiet'))])
    s.tell('Next to the third name, somebody had written one word. Deserted. The ink was newer than all the rest.', 'AT', at=(1130, 690, 1.9), cam=PUSH, wait=.4, post=.6)
    s.shot('CU', on='FU', lines=[('FU', 'You two never stop talking. So why have you never told me about him?', dict(wait=.8, tone='quiet'))], do=[(0, 'FU', 'look', (1060, 860)), ('L0+2.', 'FU', 'look', (1500, 560))], post=1.1)
    s.amb(NIGHT, -8).amb(LAMP, -6).amb(DRIP, -12)
    s.music(CASE, -7, t0='S1', fade_in=1.)
    return s


def s9():
    s = court('S9', 'A horse that can swim')
    bench(s)
    s.shot('AT', at=(590, 560, 1.62), lines=[('BA', 'Wait. Yesterday there was no horse.', dict(wait=.4)), ('CHAI', 'I forgot about it. It was standing behind me.', dict(wait=.4))], do=[(0, 'BA', 'look', 'CHAI'), (0, 'CHAI', 'look', 'BA'), (0, 'MU', 'look', 'CHAI')])
    s.shot('MCU', on='MU', lines=[('MU', 'There were two. One of them was mine.', dict(wait=.5))], do=[(0, 'MU', 'look', 'BA')])
    s.shot('MCU', on='CHAI', lines=[('CHAI', 'His can\'t swim. Mine can.', dict(wait=.3))], do=[(0, 'CHAI', 'look', 'BA'), ('L0', 'CHAI', 'emo', 'HC-MOT-063')], post=.3)
    s.shot('MS', on=['BA', 'CHAI'], lines=[('BA', 'A stream, a bridge, a moon, the rain, and two horses! Was that a battle, or a holiday?', dict(wait=.4))], do=[(0, 'BA', 'look', 'CHAI'), ('L0', 'BA', 'emo', 'HC-MOT-058')], post=.4)
    s.tell('Fu had begun to notice something. Every time the magistrate was about to finish, one of them remembered another animal.', 'MCU', on='FU', cam=PUSH, wait=.3, do=[(0, 'FU', 'look', 'CHAI'), (3., 'FU', 'look', 'MU'), (4.6, 'FU', 'emo', 'HC-MOT-061')], post=.8)
    s.amb(RAIN, -5)
    s.music(CASE, -5, fade_in=.6)
    return s


def s9b():
    s = Sc('S9B', 'The moon party', 'HC-BG-040', 'cq_ngay_gio', 'yard', bg_opts=dict(manh=False, hom=False))
    s.who('WIFE', WIFE, 800, 1, 'stand', V['WIFE'])
    s.who('CARTER', CARTER, 1090, -1, 'stand', V['CARTER'])
    s.who('FU', FU, 1560, -1, 'formal', None, z=-6)
    s.crowd(['HC-CHR-061', 'HC-CHR-045'], 7, 260, 1500, 838, 846, ['HC-MOT-016', 'HC-MOT-001'], faces=None, seed=11, s0=.84, s1=.88, dim=.12)
    s.tell('By the end of the week, the whole town had taken sides. There was a moon party, and there was a rain party.', 'WS', on=['WIFE', 'CARTER'], cam=SLIDE, wait=.4, do=[(0, 'WIFE', 'look', 'CARTER'), (0, 'CARTER', 'look', 'WIFE'), (0, 'FU', 'look', 'WIFE')])
    s.talk(('WIFE', 'Five eggs on the short one! He\'s got an honest face!', dict(wait=.2)),
           ('CARTER', 'He\'s got a loud face. Two ducks on the rain.', dict(wait=.3)),
           ('WIFE', 'So what do you think is in the box?', dict(wait=.3)),
           ('CARTER', 'A general\'s helmet. My cousin carried it for a bit. As heavy as a horse, he says.', dict(wait=.3)), wide='MS', every=20)
    s.tell('Nobody\'s cousin had carried it. But everybody in town was quite sure that the box was heavy.', 'MCU', on='FU', cam=PUSH, wait=.3, do=[(0, 'FU', 'look', 'CARTER'), (4.2, 'FU', 'emo', 'HC-MOT-061'), (4.2, 'FU', 'look', (1300, 860))], post=.7)
    s.amb('HC-SFX-158', -5).amb(BIRDS, -12)
    s.music(CASE, -7, t0='S0', fade_in=.8)
    return s.cut('cloth')


def s10():
    s = office('S10', 'Too light')
    s.who('FU', FU, 880, 1, 'formal', V['FU'])
    s.prop(BOX, 1080, 896, z=6, bui=.8)
    s.tell('You were not allowed to open a sealed box. But nobody had ever said that you could not pick one up.', 'FS', on='FU', dx=120, wait=.5, do=[(0, 'FU', 'look', (1500, 700)), (2.4, 'FU', 'look', (200, 700)), (4.6, 'FU', 'look', (1080, 860))], post=.4)
    s.hush('MS', 'FU', 3.6, dx=70, do=[(.2, 'FU', 'base', 'HC-MOT-007'), (.2, 'FU', 'look', (1080, 860)), (1.8, 'FU', 'emo', 'HC-MOT-059')], sfx=[(1.4, WOOD, -4), (2., WOOD, -6), (2.3, WOOD, -7)])
    s.shot('CU', on='FU', lines=[('FU', 'It\'s too light.', dict(wait=.4, tone='quiet')), ('FU', 'Nobody fights a war over something as light as this.', dict(wait=1., tone='quiet'))], do=[(-.1, 'FU', 'base', 'HC-MOT-007'), (0, 'FU', 'look', (1080, 860)), ('L1', 'FU', 'look', (1500, 600))], post=1.)
    s.amb(ROOM, -7).amb(DRIP, -12)
    return s


def s11():
    s = court('S11', 'Complete', 'cq_ngay_gio', 'tanh')
    bench(s, 930, 1050, jiu=680)
    s.tell('Then their captain arrived. Captain Jiu had a clean coat, and he always started laughing a moment before he spoke.', 'AT', at=(600, 560, 1.6), cam=SLIDE, wait=.4, do=[(0, 'JIU', 'look', 'BA'), (0, 'BA', 'look', 'JIU'), (0, 'CHAI', 'look', 'JIU'), (0, 'MU', 'look', 'JIU'), (2., 'JIU', 'emo', 'HC-MOT-052')])
    s.shot('MS', on=['BA', 'JIU'], lines=[('JIU', 'My boys love a joke, sir! I\'ll take them home with me. And the box.', dict(wait=.3)), ('BA', 'Wonderful. Take them. Take everything.', dict(wait=.2))], do=[(0, 'JIU', 'look', 'BA'), (0, 'BA', 'look', 'JIU'), (0, 'JIU', 'emo', 'HC-MOT-051')])
    s.shot('MCU', on=['CHAI', 'MU'], lines=[('CHAI', 'We\'re not going! Not until the whole company has been counted!', dict(wait=.1))], do=[(0, 'CHAI', 'look', 'BA'), (0, 'CHAI', 'emo', 'HC-MOT-057'), (0, 'MU', 'look', 'CHAI')])
    s.shot('MCU', on='JIU', lines=[('JIU', 'Counted? What for? My company is complete.', dict(wait=.4))], do=[(0, 'JIU', 'face', 1), (0, 'JIU', 'look', 'CHAI'), (0, 'JIU', 'emo', 'HC-MOT-051'), ('L0e', 'JIU', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='MU', lines=[('MU', '... Complete.', dict(wait=1.2, tone='quiet'))], do=[(0, 'MU', 'look', 'JIU'), (0, 'MU', 'emo', 'HC-MOT-054')], post=1.)
    s.tell('It was the first time Fu had seen those two stand next to each other.', 'AT', at=(660, 560, 1.45), wait=.2, do=[(0, 'FU', 'look', 'CHAI')], post=.8)
    s.amb(BIRDS, -8).amb(CROWD, -15)
    return s.cut('page')


def s12():
    s = Sc('S12', 'One male dog', 'HC-BG-044', 'cq_ngay_gio', 'yard', bg_opts=dict(cho=False))
    s.who('FU', FU, 1130, -1, 'formal', V['FU'])
    s.who('MOTHER', MOTHER, 800, 1, 'stick', V['MOTHER'])
    s.who('G', SOLD2, 1660, -1, 'stand', None, z=-6)
    s.prop(DOG, 650, 900, z=5, the='ngoi', mau='ven')
    s.tell('The law said that a deserter\'s family had to pay for him. So they took his mother\'s house. And somebody had to write the list.', 'FS', on=['MOTHER', 'G'], cam=PUSH, wait=.5, do=[(0, 'FU', 'look', (1300, 700)), (0, 'MOTHER', 'look', 'FU')], post=.3)
    s.shot('MS', on=['MOTHER', 'FU'], lines=[('FU', 'One house, with a straw roof. Ten mulberry trees. One male dog.', dict(wait=.3)), ('MOTHER', 'His name is Stripe. Put that down as well. He would like that.', dict(wait=.6))], do=[(0, 'FU', 'look', (1300, 600)), ('L0+4.', 'FU', 'look', (650, 850)), ('L1', 'FU', 'look', 'MOTHER'), (0, 'MOTHER', 'look', 'FU')], sfx=[('L1e', BARK, -6)])
    s.shot('MCU', on='FU', lines=[('FU', '... One male dog. Stripe.', dict(wait=.8)), ('FU', 'The neighbours will guard the house until further notice.', dict(wait=.6))], do=[(0, 'FU', 'look', (1040, 860)), (0, 'FU', 'gesture', 'HC-MOT-031'), ('L1', 'FU', 'emo', 'HC-MOT-054')], sfx=[(.4, BRUSH, 0)])
    s.shot('CU', on='MOTHER', lines=[('MOTHER', 'And me? Am I on the list, too?', dict(wait=.7, tone='quiet'))], do=[(0, 'MOTHER', 'look', 'FU')], post=1.6)
    s.amb(LEAVES, -6).amb(BIRDS, -9)
    return s


def s12b():
    s = office('S12B', 'A very stupid quarrel', 'ww1_lan_dem')
    s.who('BA', BA, 1160, -1, 'HC-MOT-001', V['BA'])
    s.who('FU', FU, 880, 1, 'formal', V['FU'])
    s.shot('MS', on=['FU', 'BA'], lines=[('FU', 'Sir, what happens if a soldier is missing, and nobody asks about him?', dict(wait=.4)), ('BA', 'Then he isn\'t missing. He\'s only not there.', dict(wait=.6))], do=[(0, 'FU', 'look', 'BA'), (0, 'BA', 'look', (900, 880)), ('L1', 'BA', 'look', 'FU')])
    s.shot('MCU', on='FU', lines=[('FU', 'Is there a difference?', dict(wait=.4))], do=[(0, 'FU', 'look', 'BA')])
    s.shot('MCU', on='BA', lines=[('BA', 'About six pages. Fu, I have one good foot, and one good clerk. I would like to keep them both.', dict(wait=.5))], do=[(0, 'BA', 'look', 'FU')], post=.3)
    s.shot('MCU', on='FU', lines=[('FU', 'What would it take to have a whole company counted?', dict(wait=.6))], do=[(0, 'FU', 'look', 'BA'), (0, 'FU', 'emo', 'HC-MOT-061')])
    s.shot('MS', on=['FU', 'BA'], lines=[('BA', 'In this county? A very stupid quarrel.', dict(wait=.6))], do=[(0, 'BA', 'look', 'FU'), (0, 'FU', 'look', 'BA'), ('L0', 'BA', 'gesture', 'HC-MOT-041')], post=1.3)
    s.amb(LAMP, -5).amb(NIGHT, -10)
    return s


def s13():
    s = Sc('S13', 'The cow came up', 'HC-BG-018', 'med_lang_chieu', 'yard')
    s.who('TAN', TAN, 960, 1, 'stand', V['TAN'])
    s.who('CHAI', CHAI, 1240, -1, 'stand', V['CHAI'])
    s.who('MU', MU, 700, 1, 'tired', V['MU'])
    s.tell('There had been three of them. Tan was twenty-four. He was no good at carrying. But whenever somebody else was tired, he carried double.', 'FS', on=['MU', 'CHAI'], cam=PUSH, wait=.5, do=[(0, 'MU', 'look', 'TAN'), (0, 'CHAI', 'look', 'TAN'), (.6, 'TAN', 'emo', 'HC-MOT-052')], post=.3)
    s.shot('MS', on=['MU', 'TAN'], lines=[('TAN', 'And the cow came up behind the hill...', dict(wait=.2)), ('MU', 'It\'s the moon. The moon came up.', dict(wait=.3)), ('TAN', 'Cows have to come up as well.', dict(wait=.3))], do=[(0, 'TAN', 'look', (1400, 300)), ('L1', 'TAN', 'face', -1), ('L1', 'TAN', 'look', 'MU'), (0, 'MU', 'look', 'TAN'), ('L2', 'TAN', 'emo', 'HC-MOT-052')])
    s.shot('MS', on=['TAN', 'CHAI'], lines=[('CHAI', 'We\'re marching to a war! Who are you combing your hair for?', dict(wait=.3)), ('TAN', 'My mother. If they send us home today, at least that\'s done.', dict(wait=.4))], do=[(0, 'TAN', 'face', 1), (0, 'TAN', 'look', 'CHAI'), (0, 'CHAI', 'look', 'TAN'), (0, 'TAN', 'hold', {'f': (THINGS, dict(chi='luoc'))})])
    s.tell('He combed it every morning, with a comb that she had given him. Chai laughed at him every morning. And then he borrowed the comb.', 'MCU', on='CHAI', dx=130, cam=PUSH, wait=.3, do=[(0, 'CHAI', 'look', 'TAN'), (0, 'CHAI', 'emo', 'HC-MOT-051'), (4.6, 'CHAI', 'look', (1160, 860)), (4.6, 'CHAI', 'emo', 'HC-MOT-053')], post=1.)
    s.amb(BIRDS, -6).amb(WIND, -9)
    s.music(OPEN, -5, fade_in=1.5)
    return s.cut('mist')


def s14():
    s = jail('S14', 'The burnt bit', bat=0)
    s.who('CHAI', CHAI, 620, 1, 'sit_floor', V['CHAI'])
    s.who('MU', MU, 1290, -1, 'sit_floor', V['MU'])
    s.who('FU', FU, 1530, -1, 'squat', V['FU'], z=8)
    s.prop(BOWL, 1420, 895, z=9, scale=.9, chi='bat')
    s.shot('MS', on=['MU', 'FU'], lines=[('FU', 'Whose bowl is this?', dict(wait=1.))], do=[(0, 'FU', 'look', (1420, 860)), ('L0', 'FU', 'look', 'MU'), (0, 'MU', 'face', 1), (0, 'MU', 'look', (1420, 860))], sfx=[(.4, POT, 0)], post=.4)
    s.shot('MCU', on='CHAI', lines=[('CHAI', 'Mine! It\'s mine! I eat two!', dict(wait=.3))], do=[(0, 'CHAI', 'look', (1200, 700)), ('L0', 'CHAI', 'emo', 'HC-MOT-056')])
    s.shot('MS', on=['MU', 'FU'], lines=[('FU', 'How long have you known each other?', dict(wait=.4)), ('MU', 'We don\'t know each other. We\'re in court.', dict(wait=.6))], do=[(0, 'FU', 'look', 'MU'), (0, 'MU', 'look', (1360, 900)), ('L1', 'MU', 'look', 'FU')])
    s.shot('MCU', on='FU', lines=[('FU', 'You don\'t know him. But every evening, you give him the burnt bit from the bottom of the pot.', dict(wait=.6))], do=[(0, 'FU', 'look', 'MU')], post=.4)
    s.shot('CU', on='MU', lines=[('MU', '... He likes it.', dict(wait=1.4, tone='quiet'))], do=[(0, 'MU', 'look', 'FU'), (.8, 'MU', 'look', (1330, 900)), (.8, 'MU', 'emo', 'HC-MOT-053')], post=1.2)
    s.amb(DRIP, -3).amb(NIGHT, -11)
    return s


def s15():
    s = court('S15', 'Did you just agree?', 'cq_ngay_gio', 'tanh')
    bench(s)
    s.shot('MS', on=['BA', 'CHAI'], lines=[('BA', 'Enough! Tomorrow we open the box. And whoever has lied loses his rank. Finished!', dict(wait=.3))], do=[(0, 'BA', 'look', 'CHAI'), (0, 'BA', 'emo', 'HC-MOT-058'), (0, 'CHAI', 'look', 'BA')], sfx=[('L0e-.3', WOOD, 2)])
    s.shot('MCU', on='CHAI', lines=[('CHAI', 'Call the whole company first!', dict(wait=.05))], do=[(0, 'CHAI', 'look', 'BA'), (0, 'CHAI', 'emo', 'HC-MOT-057')])
    s.shot('MCU', on='MU', lines=[('MU', 'Call the whole company first!', dict(wait=.05))], do=[(0, 'MU', 'look', 'BA'), (0, 'MU', 'emo', 'HC-MOT-057')], post=.2)
    s.hush('AT', None, 3., at=(590, 560, 1.62), do=[(0, 'FU', 'look', 'CHAI'), (.4, 'CHAI', 'look', 'MU'), (.4, 'CHAI', 'face', 1), (.5, 'MU', 'look', 'CHAI'), (1.6, 'BA', 'look', 'MU'), (.8, 'BA', 'look', 'CHAI')])
    s.shot('MCU', on='BA', lines=[('BA', 'Did you two just... agree with each other?', dict(wait=.4))], do=[(0, 'BA', 'look', 'CHAI'), (0, 'BA', 'emo', 'HC-MOT-061')], post=.8)
    s.amb(BIRDS, -9)
    s.quiet('S3', 'S4')
    return s


def s16():
    s = office('S16', 'A small rule', 'ww1_lan_dem')
    s.who('FU', FU, 900, 1, 'write_knee', V['FU'])
    s.prop('HC-PRP-020', 1060, 896, z=6)
    s.tell('He read the law all night. It was in the chapter about soldiers who quarrel over the credit. It was not in any other chapter.', 'MLS', on='FU', dx=90, cam=PUSH, wait=.5, do=[(0, 'FU', 'look', (1060, 820)), (5., 'FU', 'emo', 'HC-MOT-059')], sfx=[(.5, TALLY, -2), (3., TALLY, -4)], post=.3)
    s.shot('MCU', on='FU', lines=[('FU', 'If any unit has a man missing... it must be called, and it must be counted.', dict(wait=.4, tone='quiet'))], do=[(0, 'FU', 'look', (1060, 860))], post=1.)
    s.shot('CU', on='FU', lines=[('FU', 'You idiots.', dict(wait=.8, tone='quiet')), ('FU', 'You wonderful idiots.', dict(wait=.8, tone='quiet'))], do=[(0, 'FU', 'look', (1500, 600)), ('L1', 'FU', 'emo', 'HC-MOT-062')], post=.5)
    s.tell('He wrote the order before it was light. For the first time that week, his hand was not shaking.', 'MS', on='FU', dx=80, wait=.3, do=[(0, 'FU', 'look', (1040, 850)), (0, 'FU', 'gesture', 'HC-MOT-031'), (0, 'FU', 'emo', 'HC-MOT-063')], sfx=[(.5, BRUSH, 1), (3., BRUSH, 0)], post=1.)
    s.amb(LAMP, -6).amb(NIGHT, -11, t1='S3').amb(COCK, -11, t0='S3')
    s.music(LINK, -4, t0='S2', fade_in=.8)
    return s


def s17():
    s = court('S17', 'Tidy', 'cq_dem_vay', 'dem')
    s.who('JIU', JIU, 1330, -1, 'stand', V['JIU'])
    s.who('FU', FU, 1050, 1, 'formal', V['FU'])
    s.prop('HC-PRP-937', 1120, 912, z=12, t0='S4+.3', cao=250.)
    s.shot('MS', on=['FU', 'JIU'], lines=[('JIU', 'If a man dies on the road, you have to explain it. How he died. Who left him there. But a deserter is only one word.', dict(wait=.5, tone='quiet'))], do=[(0, 'JIU', 'look', 'FU'), (0, 'FU', 'look', 'JIU'), (0, 'JIU', 'emo', 'HC-MOT-051')])
    s.shot('MCU', on='JIU', lines=[('JIU', 'You keep the books. You like things to be tidy.', dict(wait=.4, tone='quiet'))], do=[(0, 'JIU', 'look', 'FU'), ('L0', 'JIU', 'gesture', 'HC-MOT-028'), ('L0', 'JIU', 'emo', 'HC-MOT-052')], sfx=[('L0+.6', COINS, 0)], post=.3)
    s.shot('MCU', on='FU', lines=[('FU', 'I do. I like things to be very tidy.', dict(wait=.8))], do=[(0, 'FU', 'look', (1160, 780)), ('L0', 'FU', 'look', 'JIU')])
    s.shot('MCU', on='JIU', lines=[('JIU', 'Well, then.', dict(wait=.3))], do=[(0, 'JIU', 'look', 'FU'), (0, 'JIU', 'emo', 'HC-MOT-052')])
    s.shot('MLS', on=['FU', 'JIU'], lines=[('FU', 'That is why I can\'t stand a list with a man missing.', dict(wait=2.8))], do=[(0, 'FU', 'look', 'JIU'), (.2, 'FU', 'gesture', 'HC-MOT-028'), (.8, 'JIU', 'look', (1120, 900)), (.8, 'JIU', 'emo', 'HC-MOT-061'), ('L0', 'JIU', 'look', 'FU'), ('L0e', 'JIU', 'emo', 'HC-MOT-058')], sfx=[(.7, COINS, 0), (1.6, COINS, -3)], post=1.2)
    s.amb(NIGHT, -4).amb(DRIP, -9)
    s.music(LOWT, -7, fade_in=1.)
    return s


def s18():
    s = court('S18', 'A gap in the line', 'cq_som_mai', 'tanh')
    s.who('FU', FU, 470, 1, 'formal', V['FU'])
    s.who('BA', BA, 270, 1, 'HC-MOT-001', None, z=-4)
    s.who('CHAI', CHAI, 780, -1, 'stand', V['CHAI'])
    s.who('MU', MU, 920, -1, 'tired', V['MU'])
    for i, (c, x) in enumerate(((SOLD1, 1220), (SOLD2, 1350), (JIU, 1480))):
        s.who(f'X{i}', c, x, -1, 'HC-MOT-001', None)
    s.who('MOTHER', MOTHER, 1700, -1, 'stick', V['MOTHER'], z=-10, y=884)
    s.crowd([SOLD1, SOLD2], 4, 690, 960, 846, 850, ['HC-MOT-001', 'HC-MOT-016'], faces=-1, seed=5, s0=.88, s1=.90, dim=.14)
    s.crowd([SOLD2, SOLD1], 5, 1190, 1540, 846, 850, ['HC-MOT-001', 'HC-MOT-016'], faces=-1, seed=8, s0=.88, s1=.90, dim=.14)
    s.tell('So the whole company stood in the yard. Nobody had told them to leave a gap. They left it anyway, out of habit.', 'WS', on=['FU', 'X2'], cam=CRANE_DOWN, wait=.7, do=[(0, 'CHAI', 'look', 'FU'), (0, 'MU', 'look', 'FU'), (0, 'FU', 'look', (900, 500))], sfx=[(.2, DRUM, 0)], post=.7)
    s.shot('MCU', on='FU', lines=[('FU', 'Chai.', dict(wait=.4))], do=[(0, 'FU', 'look', (540, 800)), ('L0', 'FU', 'look', 'CHAI')])
    s.shot('MCU', on='CHAI', lines=[('CHAI', 'Here.', dict(wait=.2)), ('FU', 'Mu.', dict(wait=.4)), ('MU', 'Here.', dict(wait=.3))], do=[(0, 'CHAI', 'look', 'FU'), ('L2e', 'CHAI', 'look', 'MU')], post=.3)
    s.shot('MCU', on='FU', lines=[('FU', 'Tan.', dict(wait=.8))], do=[(0, 'FU', 'look', (540, 800)), ('L0', 'FU', 'look', (1070, 560))], post=.4)
    s.hush('MLS', ['MU', 'X0'], 3.4, do=[(0, 'MU', 'look', (1070, 700)), (.6, 'X0', 'look', (1070, 700)), (1.4, 'MU', 'emo', 'HC-MOT-054')])
    s.shot('MCU', on='FU', lines=[('FU', 'Tan.', dict(wait=.3))], do=[(0, 'FU', 'look', (1070, 560))], post=.9)
    s.shot('MS', on='MOTHER', lines=[('MOTHER', '... Here.', dict(wait=.9)), ('MOTHER', 'I\'m his mother.', dict(wait=.8, tone='quiet'))], do=[(0, 'MOTHER', 'look', 'FU'), (0, 'MOTHER', 'emo', 'HC-MOT-055')], post=1.6)
    s.amb(BIRDS, -10, t1='S3')
    s.quiet('S3e', 'S6')
    return s


def s19():
    s = court('S19', 'The box', 'cq_som_mai', 'tanh')
    s.who('FU', FU, 860, 1, 'squat', V['FU'])
    s.who('BA', BA, 600, 1, 'HC-MOT-001', V['BA'])
    s.who('CHAI', CHAI, 1230, -1, 'stand', None)
    s.who('MU', MU, 1370, -1, 'tired', None, z=-5)
    s.who('MOTHER', MOTHER, 1700, -1, 'stick', V['MOTHER'], z=-10)
    s.prop(BOX, 1020, 900, z=6, t1='S1')
    s.prop(BOX, 1020, 900, z=6, t0='S2', t1='S4', vo=1., mo=1., do_=('dep', 'luoc'))
    s.prop('HC-PRP-936', **CAN, t0='S1', t1='S2')
    s.prop(THINGS, 960, 700, scale=5.2, z=80, depth=2.01, t0='S1', t1='S2', nam_dat=True)
    s.tell('The magistrate held his sleeve in front of his nose. Everybody took one step back. And Fu broke the seal.', 'FS', on=['BA', 'MU'], cam=PUSH, wait=.6, do=[(0, 'FU', 'look', (1020, 860)), (0, 'BA', 'look', (1020, 860)), (.4, 'BA', 'gesture', 'HC-MOT-034'), (2., 'CHAI', 'move', 1270, dict(dur=1.)), (2., 'MU', 'move', 1420, dict(dur=1.)), (0, 'CHAI', 'look', (1020, 860)), (0, 'MU', 'look', (1020, 860))], sfx=[('L0e-.2', SNAP, 1)], post=1.)
    s.hush('AT', None, 5.6, at=(960, 620, 1.05), cam=PUSH, sfx=[(.5, WOOD, -4)])
    s.shot('MS', on=['BA', 'FU'], lines=[('BA', 'Sandals? You two went to court over a pair of old sandals?', dict(wait=.5))], do=[(0, 'BA', 'look', (1020, 840)), ('L0', 'BA', 'look', 'CHAI'), (0, 'FU', 'look', (1020, 840)), (0, 'BA', 'emo', 'HC-MOT-061')], post=.3)
    s.tell('In four months, nobody had ever asked her to come in. She came in.', 'FS', on=['FU', 'MOTHER'], wait=.4, do=[(0, 'MOTHER', 'move', 1150, dict(dur=7., gait='HC-MOT-020')), (.4, 'CHAI', 'look', 'MOTHER'), (.4, 'MU', 'look', 'MOTHER'), (1., 'FU', 'look', 'MOTHER'), (1.4, 'BA', 'look', 'MOTHER'), (0, 'MOTHER', 'look', (1020, 860))], sfx=[(1., STONE, -4)], post=2.6)
    s.shot('MCU', on='MOTHER', lines=[('MOTHER', 'Two teeth are missing from this comb.', dict(wait=1., tone='quiet')), ('MOTHER', 'He was seven. He used it to play the drum.', dict(wait=1., tone='quiet'))], do=[(-.1, 'MOTHER', 'hold', {'f': (THINGS, dict(chi='luoc'))}), (0, 'MOTHER', 'look', (1040, 780)), ('L1', 'MOTHER', 'emo', 'HC-MOT-062'), ('L1e', 'MOTHER', 'emo', 'HC-MOT-055')], post=1.6)
    s.amb(BIRDS, -13, t1='S1')
    s.music(EMPTY, -5, t0='S1', fade_in=1.)
    return s.cut('mist')


def s20():
    s = Sc('S20', 'Four days', 'HC-BG-037', 'ww1_ben_cang', 'yard', bg_opts=dict(mua='kho', vit=False))
    s.who('TAN', TAN, 960, 1, 'sit_floor', V['TAN'], emo='tired')
    s.who('CHAI', CHAI, 1210, -1, 'sit_floor', V['CHAI'])
    s.who('MU', MU, 740, 1, 'sit_floor', V['MU'])
    s.tell('There was no moon, and no rain. There was no bridge, and no horse. There were three men on a long road, and one of them had a fever.', 'WS', on=['MU', 'CHAI'], cam=PUSH, wait=.8, do=[(0, 'CHAI', 'look', 'TAN'), (0, 'MU', 'look', 'TAN'), (0, 'TAN', 'look', (1240, 800))], post=.6)
    s.shot('MS', on=['TAN', 'CHAI'], lines=[('TAN', 'Have the others gone?', dict(wait=.4, tone='quiet')), ('CHAI', 'They\'re very slow. We\'ll catch them up easily.', dict(wait=.6))], do=[(0, 'TAN', 'look', (1700, 700)), (0, 'CHAI', 'look', 'TAN'), ('L1', 'TAN', 'look', 'CHAI'), ('L1e', 'CHAI', 'look', (1200, 900))])
    s.shot('MCU', on='TAN', lines=[('TAN', 'You are both such terrible liars. Promise me that you\'ll never do it again.', dict(wait=.6, tone='quiet'))], do=[(0, 'TAN', 'look', 'CHAI'), ('L0', 'TAN', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='MU', lines=[('MU', 'We promise.', dict(wait=.8, tone='quiet'))], do=[(0, 'MU', 'look', 'TAN'), (0, 'MU', 'emo', 'HC-MOT-054')], post=.4)
    s.shot('MS', on=['MU', 'TAN'], lines=[('TAN', 'Is my hair all right?', dict(wait=.6, tone='quiet')), ('MU', 'It\'s fine.', dict(wait=.7, tone='quiet')), ('TAN', 'Tell my mother that it was fine.', dict(wait=.8, tone='quiet'))], do=[(0, 'TAN', 'face', -1), (0, 'TAN', 'look', 'MU'), (0, 'MU', 'look', 'TAN'), (0, 'MU', 'hold', {'f': (THINGS, dict(chi='luoc'))}), ('L2', 'TAN', 'look', (300, 500))], post=.9)
    s.hush('WS', ['MU', 'CHAI'], 6., cam=PULL, do=[(-.1, 'TAN', 'hide'), (0, 'MU', 'look', (960, 890)), (0, 'CHAI', 'look', (960, 890)), (0, 'CHAI', 'emo', 'HC-MOT-055'), (0, 'MU', 'emo', 'HC-MOT-054'), (3., 'MU', 'look', (1800, 700))])
    s.amb(WIND, -3)
    s.music(LOSS, -5, t0='S1', t1='S5', fade_in=1.5, fade_out=2.)
    return s.cut('mist')


def s21():
    s = court('S21', 'Somebody to look at him', 'cq_som_mai', 'tanh')
    s.who('FU', FU, 780, 1, 'squat', V['FU'])
    s.who('CHAI', CHAI, 1040, -1, 'kneel', V['CHAI'])
    s.who('MU', MU, 1230, -1, 'kneel', V['MU'])
    s.who('JIU', JIU, 1560, -1, 'stand', None, z=-8)
    s.shot('MLS', on=['FU', 'JIU'], lines=[('FU', 'Why didn\'t you just tell somebody?', dict(wait=.8, tone='quiet'))], do=[(0, 'FU', 'look', 'CHAI'), (0, 'CHAI', 'look', (960, 900)), (0, 'MU', 'look', (1100, 900)), (0, 'JIU', 'look', (1700, 900))], post=.4)
    s.shot('MCU', on='CHAI', lines=[('CHAI', 'We did. Three times. They all asked us the same thing. Who are you accusing?', dict(wait=.7, tone='quiet'))], do=[(0, 'CHAI', 'look', 'FU')])
    s.shot('MCU', on='MU', lines=[('MU', 'If nobody is accused, there is no case. If there is no case, nobody counts. But if two men fight over the credit, they have to count.', dict(wait=.6))], do=[(0, 'MU', 'look', 'FU')], post=.3)
    s.shot('MS', on=['CHAI', 'MU'], lines=[('CHAI', 'So we accused each other.', dict(wait=.6, tone='quiet')), ('CHAI', 'We only wanted somebody to look at him. Just once.', dict(wait=1.1, tone='quiet'))], do=[(0, 'CHAI', 'look', 'FU'), (0, 'MU', 'look', 'CHAI'), ('L1', 'CHAI', 'look', (960, 900)), ('L1', 'CHAI', 'emo', 'HC-MOT-055')], post=2.)
    s.quiet('S0', 'E')
    s.amb(BIRDS, -16)
    return s


def s22():
    s = court('S22', 'Happy to lose', 'cq_ngay_gio', 'tanh')
    s.who('BA', BA, 700, 1, 'HC-MOT-001', V['BA'])
    s.who('FU', FU, 440, 1, 'formal', None, z=-4)
    s.who('CHAI', CHAI, 990, -1, 'stand', V['CHAI'])
    s.who('MU', MU, 1130, -1, 'tired', V['MU'], z=-4)
    s.who('MOTHER', MOTHER, 1330, -1, 'stick', None)
    s.who('JIU', JIU, 1610, -1, 'stand', None, z=-8)
    s.prop('HC-PRP-935', **CAN, t0='S3', t1='S4', cao=.7)
    s.tell('The magistrate stood up. Nobody had ever seen him do that before.', 'FS', on=['FU', 'JIU'], cam=PUSH, wait=.5, do=[(0, 'CHAI', 'look', 'BA'), (0, 'MU', 'look', 'BA'), (0, 'MOTHER', 'look', 'BA'), (0, 'BA', 'look', 'CHAI')])
    s.shot('MS', on=['BA', 'CHAI'], lines=[('BA', 'You both lied about a soldier\'s merit. You both lose one rank. Do you accept that?', dict(wait=.5))], do=[(0, 'BA', 'look', 'CHAI'), (0, 'CHAI', 'look', 'BA')])
    s.shot('MCU', on=['CHAI', 'MU'], lines=[('CHAI', 'Yes!', dict(wait=.0)), ('MU', 'Yes.', dict(wait=.3))], do=[(0, 'CHAI', 'look', 'BA'), (0, 'MU', 'look', 'BA'), (0, 'CHAI', 'emo', 'HC-MOT-052'), ('L1', 'MU', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('AT', at=(1040, 620, 1.35), lines=[('BA', 'Soldier Tan fell ill, and died on the road. He did nothing wrong. His mother gets her house back.', dict(wait=.6))], sfx=[(.8, KNIFE, 0), (1.6, KNIFE, -1)], post=.6)
    s.shot('MS', on=['MOTHER', 'JIU'], lines=[('BA', 'Captain Jiu stays here. We are going to have a very long talk.', dict(wait=.3))], do=[(0, 'JIU', 'look', 'BA'), ('L0', 'JIU', 'emo', 'HC-MOT-056'), ('L0+1.', 'MOTHER', 'look', (1200, 900))], post=.3)
    s.shot('MCU', on='BA', lines=[('BA', 'Sixteen years. And I have never seen anybody so happy to lose.', dict(wait=.5))], do=[(0, 'BA', 'look', 'CHAI'), ('L0', 'BA', 'emo', 'HC-MOT-062')], post=.8)
    s.amb(BIRDS, -9).amb(CROWD, -15)
    return s.cut('curtain')


def s23():
    s = Sc('S23', 'I taught it to him wrong', 'HC-BG-044', 'med_lang_chieu', 'yard', bg_opts=dict(troi='chieu', niem=False, cho=False))
    s.who('CHAI', CHAI, 700, 1, 'sit_floor', V['CHAI'])
    s.who('MU', MU, 960, -1, 'sit_floor', V['MU'])
    s.who('MOTHER', MOTHER, 1230, -1, 'stick', V['MOTHER'])
    s.who('FU', FU, 460, 1, 'sit_floor', None)
    s.prop(DOG, 1100, 902, z=8, the='nam', mau='ven')
    for x in (560, 790, 880, 1160):
        s.prop(BOWL, x, 905, z=9, scale=.7, chi='bat')
    s.tell('That evening, she put three bowls on the ground. Then she looked at Fu, and went back in, and fetched one more.', 'WS', on=['FU', 'MOTHER'], cam=CRANE_DOWN, wait=.6, do=[(0, 'FU', 'look', 'MOTHER'), (0, 'CHAI', 'look', 'MOTHER'), (0, 'MU', 'look', 'MOTHER'), (3., 'MOTHER', 'look', 'FU')], sfx=[(1., POT, 0), (4.6, POT, 0)], post=.4)
    s.shot('MS', on=['CHAI', 'MU'], lines=[('CHAI', 'Why did you have to say that it was raining?', dict(wait=.2)), ('MU', 'Your horse could swim.', dict(wait=.5))], do=[(0, 'CHAI', 'look', 'MU'), (0, 'MU', 'look', 'CHAI'), (0, 'CHAI', 'emo', 'HC-MOT-058'), ('L1e', 'CHAI', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('MCU', on='MOTHER', lines=[('MOTHER', 'That song my boy used to sing. Do you remember it?', dict(wait=.6))], do=[(0, 'MOTHER', 'look', 'MU')])
    s.shot('MS', on=['CHAI', 'MU'], lines=[('CHAI', 'And the cow came up... behind the hill.', dict(wait=1.1, tone='quiet'))], do=[(0, 'CHAI', 'look', 'MOTHER'), (0, 'MU', 'look', 'CHAI'), (0, 'CHAI', 'emo', 'HC-MOT-054'), ('L0+2.', 'MU', 'emo', 'HC-MOT-062')], post=.3)
    s.shot('CU', on='MOTHER', lines=[('MOTHER', 'Yes. That\'s it.', dict(wait=.7, tone='quiet')), ('MOTHER', 'I taught it to him wrong.', dict(wait=1.2, tone='quiet'))], do=[(0, 'MOTHER', 'look', (900, 700)), ('L1', 'MOTHER', 'emo', 'HC-MOT-062')], post=1.6)
    s.amb(LEAVES, -7).amb(BIRDS, -8)
    s.music(OPEN, -6, t0='S2', fade_in=1.5)
    return s


def s24():
    s = office('S24', 'A and B', 'ww1_lan_dem')
    s.who('FU', FU, 900, 1, 'write_knee', V['FU'])
    s.prop('HC-PRP-020', 1060, 896, z=6)
    s.tell('Later, Fu copied out the case, so that other clerks could learn from it. The rules said that a model case should be short.', 'MLS', on='FU', dx=90, cam=PUSH, wait=.5, do=[(0, 'FU', 'look', (1060, 820)), (0, 'FU', 'gesture', 'HC-MOT-031')], sfx=[(.6, BRUSH, 0)])
    s.shot('MCU', on='FU', lines=[('FU', 'Two soldiers, A and B, claim the same credit.', dict(wait=.4)), ('FU', 'That will do. The names, I can remember.', dict(wait=1., tone='quiet'))], do=[(0, 'FU', 'look', (1060, 860)), ('L1', 'FU', 'look', (1500, 600)), ('L1', 'FU', 'emo', 'HC-MOT-062')], post=.6)
    s.tell('And then, very small, in the margin, he drew a comb.', 'CU', on='FU', wait=.4, do=[(0, 'FU', 'look', (1060, 860)), (0, 'FU', 'emo', 'HC-MOT-052')], sfx=[(1.4, BRUSH, -2)], post=1.2)
    s.amb(LAMP, -5).amb(NIGHT, -10)
    return s


def s25():
    s = Sc('S25', 'More than a thousand strips', None, 'trung_tinh', 'room')
    s.prop('HC-PRP-938', **CAN, bun=1.2, den=6.4)
    s.tell(['In 1975, the grave of a Qin clerk was opened. Around him lay more than a thousand strips of bamboo.',
            'One of them is a real model case. Two soldiers are fighting over the same credit.', 'It says that if a man is missing, his unit must be called, to come and look.'], 'AT', at=(960, 540, 1.), cam=PUSH, wait=4.6, post=.6)
    s.tell('It does not say whether anybody came.', 'AT', at=(960, 400, 2.3), cam=PUSH, wait=.6, post=7.6)
    s.text('THE END', 'E-5.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5', 'E', y=970, size=46, c='#fff4dc')
    s.amb(DRIP, -10).amb(ROOM, -10)
    return s


def film():
    scenes = respell([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s9b, s10, s11, s12, s12b, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25)], SAY)
    return make('CQ-06', 'The Case of the Light Box', scenes, score=[dict(id=CLOSE, t0='S24+2', t1='S25e', gain=-1, fade_in=2., fade_out=3.)],
                chapters=[('Four days in step', 'S1'), ('On the other side of Stream', 'S3'), ('Three bowls', 'S6'), ('The third name', 'S8'), ('One male dog', 'S12'), ('Did you just agree?', 'S15'), ('A gap in the line', 'S18'),
                          ('Four days', 'S20'), ('Happy to lose', 'S22'), ('A and B', 'S24')])


THUMB = dict(scene='S10', at=9., text='TOO|LIGHT', side='left', zoom=1.3, dx=250, dy=0)
SEO = dict(
    title='Two Soldiers Went to Court. Neither of Them Wanted to Win',
    alt_titles=['The Case of the Light Box | A Story from Ancient China', 'What Was in the Box? A Court Case from 227 BC', 'The Strangest Trial in Ancient China'],
    description="""227 BC, a county court in the state of Qin. Two muddy soldiers arrive in the rain, holding the same sealed box. Each of them swears that it is his. In the army of Qin, a proof of courage in a box like this means promotion, a house, a better life.

So why do they both look frightened when the magistrate lets one of them win?

Fu, the court clerk, likes things to be tidy. This case is not. The moon was shining and it was raining. There was a stream and there was a bridge. There are two horses, and one of them can swim. In the cells there are two prisoners and three bowls. And at the gate, on the only dry stone in the yard, an old woman is asking about her son.

The Case of the Light Box is an animated short film based on a real document. In 1975, archaeologists found more than a thousand bamboo strips in the grave of a Qin official at Shuihudi. Among them is a model case for clerks: two soldiers who fight over the same credit. Fu, Chai, Mu, Tan, his mother and the captain are fiction, and the punishments are simplified.

New animated history stories on this channel. Subscribe if you like the people history forgot to write down.""",
    keywords=['ancient china story', 'qin dynasty', 'ancient law', 'court case', 'shuihudi', 'warring states period', 'mystery story', 'animated history', 'stickman animation', 'animated short film', 'historical short film', 'plot twist story',
              'chinese history', 'emotional animated story', 'stick figure film'],
    hashtags=['#AncientChina', '#AnimatedShortFilm', '#History', '#Stickman'],
    playlist='Stickman Historical Cinema: Warring States China',
    pinned_comment='When did you guess what was in the box? And did you notice the third bowl before Fu did?')
