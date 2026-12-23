"""The Second Note. English film from historical/films/CQ-02.film.txt."""
from ...assets.prp.batch_03 import _chuong, chuong_xe_bo
from ...core.registry import asset
from ...core.stage import _do
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from .cq_01 import CAN, respell

SHENG, TONG, GIRL, HAN = 'HC-CHR-025', 'HC-CHR-046', 'HC-CHR-047', 'HC-CHR-054'
V = dict(SHENG='EN-04', TONG='EN-16', WEI='EN-17', YAN='EN-30', HAN='EN-05', SERV='EN-11', M1='EN-12', M2='EN-08', DAD='EN-09', OLD='EN-26', KID='EN-29')
CARVE, TALLY, KNOCK, STEP, MUD, CLOTH, BELL, CLAY, FIRE, CHISEL, SWEEP = (f'HC-SFX-{n:03d}' for n in (22, 23, 46, 38, 37, 40, 64, 180, 131, 137, 133))
RIVER, BIRDS, WIND, NIGHT, ROOM, RAIN, MARSH, WHEEL, CROWD, WICK, FROGS = (f'HC-SFX-{n:03d}' for n in (147, 41, 118, 28, 179, 103, 65, 168, 31, 141, 107))
HOME, PALM, LOSS, CLOSE, LOW, LINK, OPEN = (f'HC-MUS-{n:03d}' for n in (22, 74, 75, 80, 19, 78, 18))
SAY = {'Zeng': 'Dzung', 'Yi': 'Yee', 'Sheng': 'Shung', 'Yan': 'Yen', 'Wei': 'Way', 'Tong': 'Tohng', 'Chu': 'Choo', 'Geng': 'Gung', 'Lan': 'Lahn'}
BA = '#7f8159'


@asset('HC-PRP-982', 'Big bell on the ox cart, rolling', era='CQ', basis='HC-PRP-042 with travel')
def rolling(g, v=80., stop=60., kieu='dung', he=0., go=None):
    x = v * min(g.t, stop)
    with g.at(x, 0):
        chuong_xe_bo(g, di=x, kieu=kieu, he=he, go=go)


@asset('HC-PRP-983', 'Timber-lined opening in the ground, closed plank by plank', era='CQ', basis='abstract: a lit opening seen from above, no contents shown')
def opening(g, nhip=(2., 2.4), n=7):
    """Origin: centre of the opening on the ground. nhip: (first plank at, seconds per plank)."""
    w0, w1, h = 330., 450., 150.
    g.poly([(-w0 - 46, -h - 22), (w0 + 46, -h - 22), (w1 + 62, h + 30), (-w1 - 62, h + 30)], '#6b5136')
    g.poly([(-w0, -h), (w0, -h), (w1, h), (-w1, h)], '#120d0a')
    shut = max(0., min(1., (g.t - nhip[0]) / (nhip[1] * n)))
    for k in range(6):
        q = k / 5
        g.poly([(-w0 * (.94 - .5 * q), -h * (.92 - .5 * q)), (w0 * (.94 - .5 * q), -h * (.92 - .5 * q)), (w1 * (.94 - .5 * q), h * (.94 - .5 * q)), (-w1 * (.94 - .5 * q), h * (.94 - .5 * q))],
               ('#3a2413', '#5a3517', '#7d4a1c', '#a56322', '#c98030', '#e8a748')[k], outline=False)
    if shut < 1:
        g.glow(0, 0, 520, '#ffb255', .42 * (1 - shut))
    for i in range(n):
        t = g.t - nhip[0] - i * nhip[1]
        if t < 0:
            continue
        a, b = i / n, (i + 1) / n
        lift = max(0., 1 - t / .5) ** 2 * 260
        def at(u, v):
            w = w0 + (w1 - w0) * v
            return -w - 20 + (2 * w + 40) * u, -h - 6 + (2 * h + 12) * v
        g.poly([(at(a, 0)[0], at(a, 0)[1] - lift), (at(b, 0)[0], at(b, 0)[1] - lift), (at(b, 1)[0], at(b, 1)[1] - lift), (at(a, 1)[0], at(a, 1)[1] - lift)], ('#8a6440', '#7c5836', '#936c47')[i % 3])
        g.line([(at((a + b) / 2, 0)[0], at(0, 0)[1] - lift + 10), (at((a + b) / 2, 1)[0], at(0, 1)[1] - lift - 10)], 3, '#5c3f27', .5)


@asset('HC-PRP-984', 'Bronze wall of a bell with names being cut into it', era='CQ', basis='strokes only, no readable writing')
def names(g, tu=0, so=5, nhip=(1., 1.6), tay_=True):
    """Full-frame insert. tu: names already there; so: names added; nhip: (start, seconds per name)."""
    g.poly([(-1200, -800), (1200, -800), (1200, 800), (-1200, 800)], '#4d5236', outline=False)
    for i in range(7):
        g.curve([(-1200, -620 + i * 215), (0, -560 + i * 215), (1200, -620 + i * 215)], 120, '#59603f', .45, 30)
    g.glow(-260, -260, 900, '#ffd98c', .34)
    import random
    done = tu + max(0., (g.t - nhip[0]) / nhip[1])
    tip = None
    for i in range(min(tu + so, 21)):
        col, row = i % 7, i // 7
        x, y = -690 + col * 230, -300 + row * 290
        rnd, q = random.Random(f'ten{i}'), max(0., min(1., done - i))
        if q <= 0:
            continue
        strokes = [[(x + rnd.uniform(-58, -20), y + k * 30 - 70 + rnd.uniform(-6, 6)), (x + rnd.uniform(16, 58), y + k * 30 - 70 + rnd.uniform(-12, 12))] for k in range(4)] + \
                  [[(x + rnd.uniform(-24, 24), y - 92), (x + rnd.uniform(-34, 34), y + 78)], [(x + rnd.uniform(-50, -10), y + 20), (x + rnd.uniform(-66, -40), y + 88)]]
        for k, (p0, p1) in enumerate(strokes):
            u = max(0., min(1., q * len(strokes) - k))
            if u > 0:
                p = (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u)
                deep = 1.7 if i == 20 else 1.
                g.line([(p0[0] + 3, p0[1] + 4), (p[0] + 3, p[1] + 4)], 13 * deep, '#23260f', .9)
                g.line([p0, p], 8 * deep, '#e6c063')
                tip = p if u < 1 else tip
    if tay_ and tip:
        g.line([(tip[0] + 10, tip[1] - 8), (tip[0] + 260, tip[1] - 330)], 30, '#2a2118')
        g.line([(tip[0] + 10, tip[1] - 8), (tip[0] + 260, tip[1] - 330)], 20, '#8f9489')
        g.line([(tip[0] + 150, tip[1] - 190), (tip[0] + 290, tip[1] - 370)], 40, '#6b4527')


@asset('HC-PRP-985', 'The big bell standing on the ground, mouth down', era='CQ', basis='large long-handled bell, about waist high')
def ground_bell(g, h=330, go=(), lau=False, nghieng=0.):
    import math
    r = sum(1.4 * math.exp(-1.6 * (g.t - t)) * math.sin((g.t - t) * 16) for t in go if g.t > t)
    g.ellipse(0, 2, h * .36, 12, '#1d1710', outline=False)
    _chuong(g, 0, -h, h, BA, 'dung', rot=r + nghieng)
    if lau:
        for i in range(9):
            x = -170 + i * 42 + (13 if i % 2 else -9)
            g.curve([(x, 14), (x + 6, -60 - (i % 3) * 22), (x + 16 + 4 * math.sin(g.t + i), -120 - (i % 4) * 20)], 6, '#5e6a35', .95)


@asset('HC-PRP-987', 'Small bronze brazier with embers', era='CQ', basis='generic three-legged bronze bowl')
def brazier(g):
    import math
    g.glow(0, -120, 230, '#ffb255', .30)
    for x in (-52, 0, 52):
        g.line([(x * .8, -60), (x, 0)], 13, '#3c3a26')
    for i in range(5):
        x, h = -42 + i * 21, 62 + 26 * math.sin(g.t * (5 + i) + i * 2) + (18 if i == 2 else 0)
        g.poly([(x - 15, -88), (x - 9, -88 - h * .5), (x + 3 * math.sin(g.t * 6 + i), -88 - h), (x + 10, -88 - h * .5), (x + 15, -88)], ('#f08a2c', '#ffc451')[i % 2], outline=False, smooth=True)
    g.poly([(-82, -96), (82, -96), (58, -46), (-58, -46)], BA)
    g.line([(-86, -96), (86, -96)], 11, '#5d5f40')


def K(**q):
    """Choose variants of multi-variant characters, in the first shot of a scene."""
    return [(-1, k, 'set', {'kieu': str(v)}) for k, v in q.items()]


def crew(s, girls, base='stand', **k):
    """The other players, never the small one. girls: (x, face, variant). Call after the shots exist."""
    for n, (x, face, kind) in enumerate(girls):
        s.who(f'G{n}', GIRL, x, face, base, None, z=-12 - n % 3, **k)
        s.d['shots'][0]['do'].append(_do((-1, f'G{n}', 'set', {'kieu': str(kind)})))
    return s


def hall(id, title, look='cq_ngay_gio', **opts):
    return Sc(id, title, 'HC-BG-033', look, 'hall', bg_opts=opts)


@asset('HC-PRP-986', 'Rack of new silk dresses, two rows of eleven', era='CQ', basis='generic long-sleeved robes on a pole')
def rack(g):
    for row, (y, k) in enumerate(((-420, .86), (-330, 1.))):
        for x in (-520, 520):
            g.line([(x, y - 18), (x, 0)], 13, '#3d2a1c')
        for i in range(11):
            x, c = -450 + i * 90 + row * 14, ('#efe3cf', '#d9c7a6', '#e6d3bd')[(i + row) % 3]
            w, h = 40 * k, 250 * k
            g.poly([(x - w, y + 8), (x + w, y + 8), (x + w * 1.2, y + 112), (x + w * .62, y + 104), (x + w * .8, y + h), (x - w * .8, y + h), (x - w * .62, y + 104), (x - w * 1.2, y + 112)], c)
            g.poly([(x - w * .66, y + 92), (x + w * .66, y + 92), (x + w * .66, y + 108), (x - w * .66, y + 108)], '#a8402e', outline=False)
            g.line([(x - 13, y + 8), (x + 5, y + 90)], 5, '#a8402e')
            g.line([(x - w * .76, y + h - 7), (x + w * .76, y + h - 7)], 8, '#a8402e')
        g.line([(-560, y), (560, y)], 14, '#5b3f29')


def s1():
    s = Sc('S1', 'The stranger in the middle', None, 'cq_dem_vay', 'store')
    s.prop('HC-PRP-041', 960, 900, scale=1.12)
    s.tell('Sixty-five bronze bells hung in the dark, under a hill in China, for two thousand four hundred years.', 'AT', at=(1000, 600, 1.35), cam=PULL, wait=1.2, post=.3)
    s.tell('When people finally found them, sixty-four of the bells were one family. The one in the middle was a stranger.', 'AT', at=(860, 730, 3.1), cam=PUSH, wait=.3, post=.3)
    s.tell('It had taken somebody\'s place.', 'AT', at=(1060, 740, 2.6), wait=.5, post=1.2, sfx=[('L0e+.2', BELL, -4)])
    s.vfx('HC-VFX-031', 1255, 830, z=40, t0='S2+2.2', hits=[(.2, 0)], chuong=False, strength=.8)
    s.amb('HC-SFX-053', -4)
    s.music(OPEN, -4, fade_in=1.5)
    return s.cut('earth')


def s2():
    s = Sc('S2', 'Two notes', 'HC-BG-034', 'cq_som_mai', 'yard')
    s.who('SHENG', SHENG, 905, 1, 'cold', V['SHENG'])
    s.who('TONG', TONG, 1320, -1, 'stand', V['TONG'])
    s.prop('HC-PRP-985', 1110, 893, z=-8, go=(7.6, 9.4))
    s.vfx('HC-VFX-031', 1110, 760, z=40, t0='S1', hits=[(.9, 0), (2.7, 1)], chuong=False, reach=420.)
    s.tell('The state of Zeng, around 435 BC. You pour the bronze into clay. You wait all night. Then you break the clay, and find out if you are any good.', 'WS', on=['SHENG', 'TONG'], cam=CRANE_DOWN, wait=.6, sfx=[(5.6, CLAY, -2)], post=.6,
           do=[(0, 'SHENG', 'look', (1110, 700)), (0, 'TONG', 'look', (1110, 700)), (4.6, 'TONG', 'gesture', 'HC-MOT-046')])
    s.card('THE SECOND NOTE', 'A story from ancient China', .8, 7.2, y=230)
    s.shot('MS', on=['SHENG', 'TONG'], dur=4.6, do=[(.1, 'SHENG', 'gesture', 'HC-MOT-065'), (2.9, 'SHENG', 'emo', 'HC-MOT-059')], sfx=[(.85, BELL, 0)])
    s.talk(('SHENG', 'It rang twice! I hit it here, and it sang. I hit it there, and it sang something else.', dict(wait=.1, act='point')),
           ('TONG', 'They all do. Every bell has two notes in it.', dict(act='hand_on_shoulder', do=[('L0', 'TONG', 'gesture', 'HC-MOT-066')])),
           ('TONG', 'One is for everybody. The other one is for keeping.', dict(tone='quiet', wait=.4)),
           ('SHENG', 'For keeping? Who for?', dict(emo='doubt')),
           ('TONG', 'For whoever hits it in the wrong place. Today, that is you.', dict(emo='smile', hear='smile', post=1.1)), wide=None, every=20)
    s.amb(RIVER, -4).amb(BIRDS, -4)
    return s


def s3():
    s = hall('S3', 'Third dragon, under the beard')
    s.who('YAN', GIRL, 'goc-95', 1, 'stand', V['YAN'])
    s.who('WEI', GIRL, 'goc+150', -1, 'stand', V['WEI'])
    s.who('SHENG', SHENG, 'goc+430', -1, 'formal', V['SHENG'])
    s.vfx('HC-VFX-031', 'goc-10', 760, z=40, hits=[(1.2, 0), (3.1, 1), (5.4, 0)], chuong=False, reach=360., t1='S1')
    s.tell('Sixty-five of his bells hung in the music hall of Marquis Yi. Twenty-two girls played them. They moved like one person.', 'WS', on=['YAN', 'SHENG'], cam=SLIDE, wait=1., post=.6,
           do=K(YAN=1, WEI=4) + [(.4, 'YAN', 'gesture', 'HC-MOT-065'), (.4, 'WEI', 'gesture', 'HC-MOT-065'), (0, 'SHENG', 'look', 'WEI')])
    s.talk(('SHENG', 'How do you know where to hit?', dict(to='WEI', wait=.3)),
           ('WEI', 'My hands know.', dict(wait=.3)),
           ('YAN', 'I count dragons! Third dragon, under the beard, one finger down. That is the low one.', dict(to='SHENG', act='point', emo='smile', over=False)),
           ('SHENG', 'And nobody ever wrote that down?', dict(to='WEI')),
           ('WEI', 'If somebody wrote it down, what would they need us for?', dict(emo='smile', hear='smile', wait=.4, post=.8)), every=20)
    s.shot('MS', on='YAN', dx=60, lines=[('YAN', 'Mine is the biggest. When the wind is right, my father can hear it across the river.', dict(wait=.4))], do=[(0, 'YAN', 'look', 'SHENG'), ('L0+2.', 'YAN', 'emo', 'HC-MOT-052')], post=.7)
    s.amb(ROOM, -3)
    s.music(HOME, -3, t0='S0', t1='S2', fade_in=.6, fade_out=2.)
    crew(s, [(300, 1, 2), (430, 1, 5), (1330, -1, 0), (1460, -1, 2), (1590, -1, 3), (1720, -1, 5)])
    return s.cut('curtain')


def s4():
    s = hall('S4', 'A full set')
    s.who('HAN', HAN, 'gian+20', -1, 'formal', V['HAN'], hold={'f': ('HC-PRP-017', dict(khia=5))})
    s.who('WEI', GIRL, 'goc+110', 1, 'stand', V['WEI'], emo='doubt')
    s.who('YAN', GIRL, 'goc-90', 1, 'stand', V['YAN'], emo='worried')
    s.who('SERV', 'HC-CHR-053', 'gian+290', -1, 'formal', V['SERV'])
    s.shot('MLS', on=['WEI', 'SERV'], do=K(WEI=4, YAN=1, HAN=0) + [(.4, 'HAN', 'gesture', 'HC-MOT-031')], sfx=[(.9, TALLY, -2)],
           lines=[('HAN', 'Sixty-five bells. Twenty-two players. One stone chime, cracked.', dict(wait=1.2))], post=.3)
    s.talk(('HAN', 'Who used to play the cracked one?', dict(to='SERV', wait=.2, do=[(0, 'HAN', 'face', 1)])),
           ('SERV', 'Old Geng, sir.', {}),
           ('HAN', 'Then strike off the stone, and strike off Old Geng. No bell, no player. He can go home.', dict(to='SERV', act='nod', post=.5)), wide=None, every=20)
    s.shot('MCU', on='WEI', lines=[('WEI', 'Sir. We have names.', dict(wait=.6))], do=[(0, 'HAN', 'face', -1), (0, 'WEI', 'look', 'HAN'), ('L0', 'WEI', 'emo', 'HC-MOT-063')], post=.3)
    s.shot('MCU', on='HAN', lines=[('HAN', 'Naturally. I could not write you down without one. What is yours?', dict(wait=.7))], do=[(0, 'HAN', 'look', 'WEI'), ('L0', 'HAN', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='WEI', lines=[('WEI', 'Wei.', dict(tone='quiet', wait=.4))], do=[(0, 'WEI', 'look', 'HAN')])
    s.shot('MS', on=['WEI', 'HAN'], lines=[('HAN', 'Thank you, Wei. You are line fourteen.', dict(wait=.6))], do=[('L0+.2', 'HAN', 'gesture', 'HC-MOT-031')], sfx=[('L0+1.', CARVE, -6)], post=1.2)
    s.amb(ROOM, -2)
    crew(s, [(290, 1, 3), (420, 1, 0), (1540, -1, 5), (1660, -1, 2), (1780, -1, 3)])
    return s


def s5():
    s = Sc('S5', 'Listening by hand', 'HC-BG-034', 'med_lang_chieu', 'yard', bg_opts=dict(troi='chieu', lua=False))
    s.who('TONG', TONG, 1130, -1, 'stand', V['TONG'])
    s.who('SHENG', SHENG, 1640, -1, 'stand', V['SHENG'])
    s.prop('HC-PRP-985', 985, 893, z=-8, go=(20.,))
    s.shot('FS', on=['TONG', 'SHENG'], lines=[('SHENG', 'Master! ... Master! ... MASTER!', dict(wait=.4, say='Master! Master! Maaaster!'))], do=[(0, 'TONG', 'look', (985, 700)), ('L0', 'SHENG', 'gesture', 'HC-MOT-039'), ('L0e+.1', 'SHENG', 'move', 1395, dict(dur=1.6))], post=1.7, sfx=[('L0e+.4', STEP, -5)])
    s.shot('MS', on=['TONG', 'SHENG'], lines=[('TONG', 'I heard you. I was deciding whether to answer.', dict(wait=.7)), ('SHENG', 'I called three times.', dict(wait=.2)), ('TONG', 'I decided three times.', dict(wait=.3))],
           do=[(.1, 'TONG', 'gesture', 'HC-MOT-048'), (.5, 'TONG', 'face', 1), (.5, 'TONG', 'look', 'SHENG'), (0, 'SHENG', 'look', 'TONG')], post=.4)
    s.tell('Old Tong was the best bell maker in Zeng. He was also going deaf, and he hid it badly. He had learned to listen with his hands.', 'MLS', on=['TONG', 'SHENG'], cam=PUSH, wait=.3,
           do=[(0, 'TONG', 'face', -1), (.6, 'TONG', 'gesture', 'HC-MOT-066')])
    s.shot('MCU', on='TONG', lines=[('TONG', 'Ears are for the audience. Put your hand here. Feel that?', dict(wait=.4))], do=[(0, 'TONG', 'look', (985, 700)), ('L0+1.4', 'TONG', 'face', 1), ('L0+1.4', 'TONG', 'look', 'SHENG')], sfx=[('L0+2.', BELL, -8)])
    s.shot('MCU', on='SHENG', lines=[('SHENG', 'It feels like a cat.', dict(wait=.8))], do=[(0, 'SHENG', 'look', (1000, 700)), ('L0', 'SHENG', 'emo', 'HC-MOT-052')])
    s.shot('MS', on=['TONG', 'SHENG'], lines=[('TONG', 'Good. Then you will never be deaf.', dict(wait=.5))], do=[(0, 'TONG', 'look', 'SHENG'), (0, 'SHENG', 'look', 'TONG')], post=1.1)
    s.amb(RIVER, -4).amb(FROGS, -8)
    return s.cut('ripple')


def s6():
    s = Sc('S6', 'Nineteen birds', 'HC-BG-037', 'med_lang_chieu', 'outdoor', bg_opts=dict(mua='sen', troi='trua'))
    s.who('YAN', GIRL, 860, 1, 'sit_floor', V['YAN'])
    s.who('SHENG', SHENG, 560, 1, 'stand', V['SHENG'])
    s.who('DAD', 'HC-CHR-045', 1560, -1, 'stand', None, y=742, z=-60, scale=.62)
    s.prop('HC-PRP-132', 1560, 760, z=-58, scale=.62)
    s.tell('Once a month, a boat came past. It was not allowed to stop. So Yan\'s father threw.', 'WS', on=['YAN', 'DAD'], wait=.8, do=K(YAN=1, DAD=0) + [(0, 'YAN', 'look', 'DAD'), (3.6, 'DAD', 'gesture', 'HC-MOT-028'), (4.8, 'YAN', 'gesture', 'HC-MOT-029')], sfx=[(5., CLOTH, 0)], post=.4)
    s.shot('MS', on=['SHENG', 'YAN'], dx=30, lines=[('YAN', 'Chestnuts. And a bird. He carves one every month. I have nineteen.', dict(wait=.4))],
           do=[(0, 'YAN', 'face', -1), (0, 'DAD', 'hide'), (0, 'SHENG', 'base', 'HC-MOT-007'), ('L0', 'YAN', 'look', 'SHENG'), ('L0', 'YAN', 'emo', 'HC-MOT-052')])
    s.talk(('SHENG', 'When do you go home?', dict(wait=.2)),
           ('YAN', 'When somebody can take my place. But nobody else knows about the dragons.', dict(emo='fading_smile')),
           ('SHENG', 'Then I will write it on the bell! One word, right where you hit it. Anybody could play.', dict(emo='smile', wait=.7, act='point')),
           ('YAN', 'Anybody?', dict(emo='surprised', wait=.3)),
           ('SHENG', 'Anybody. And you can all go home.', dict(emo='smile', hear='smile', frame='MS', post=1.4)), wide=None, every=20)
    s.amb(MARSH, -2)
    s.music(HOME, -5, t0='S2', fade_in=1.5)
    return s


def office(id, title, look='cq_dem_vay', dawn=False):
    s = Sc(id, title, 'HC-BG-012', look, 'office')
    s.who('HAN', HAN, 'ban+30', 1, 'sit_floor', V['HAN'], hold={'f': ('HC-PRP-017', dict(khia=5))})
    s.prop('HC-PRP-020', 'ban+160', z=14)
    return s.amb(WICK, -5).amb(BIRDS if dawn else NIGHT, -8 if dawn else -4)


def s7():
    s = office('S7', 'A very good sentence')
    s.who('SHENG', SHENG, 'ban+400', -1, 'stand', V['SHENG'], emo='smile')
    s.shot('MLS', on=['HAN', 'SHENG'], cam=PUSH, do=K(HAN=0) + [(.4, 'SHENG', 'gesture', 'HC-MOT-073')], lines=[('SHENG', 'Two words on every bell, sir. Hit here. Hit there. Anybody who can read can play!', dict(wait=.5))])
    s.talk(('HAN', 'So the bells would speak for themselves.', dict(wait=.6, tone='quiet')),
           ('SHENG', 'Exactly!', dict(emo='smile')),
           ('HAN', 'And nobody would have to remember things for them any more.', dict(wait=.5, tone='quiet')),
           ('SHENG', 'Exactly, sir! Nobody!', dict(act='nod')),
           ('HAN', 'That is a very good sentence. Do you know how good it is?', dict(emo='smile', wait=1., hear='smile', post=.5)), wide=None, every=20)
    s.shot('MS', on=['HAN', 'SHENG'], dur=3., do=[(.2, 'HAN', 'gesture', 'HC-MOT-031'), (.2, 'SHENG', 'gesture', 'HC-MOT-044')], sfx=[(1., CARVE, -4), (2.2, TALLY, 2)])
    return s.cut('ink')


def s8():
    s = hall('S8', 'Gold', chu=1.)
    s.who('WEI', GIRL, 'goc+90', -1, 'stand', V['WEI'])
    s.who('SHENG', SHENG, 'goc+345', -1, 'stand', V['SHENG'], hold={'n': 'HC-PRP-016'})
    s.who('TONG', TONG, 'quan-60', -1, 'stand', V['TONG'])
    s.vfx('HC-VFX-031', 'goc+10', 720, z=40, hits=[(.9, 0), (2.8, 1)], chuong=False, reach=360., t1='S1')
    s.tell(['It took a year. Every bell got its words, cut into the bronze and filled with gold.', 'Hit here, and you will hear this. Hit there, and you will hear that. Three thousand, seven hundred and fifty-five characters.'], 'AT', at=(780, 640, 1.75), cam=SLIDE, wait=.6, post=.3,
           do=K(WEI=4) + [(.1, 'WEI', 'gesture', 'HC-MOT-065'), (0, 'SHENG', 'look', (660, 650)), (4.7, 'SHENG', 'gesture', 'HC-MOT-033')], sfx=[(4.8, CHISEL, -6)])
    s.talk(('WEI', 'What does this one say?', dict(act='point', wait=.3)),
           ('SHENG', 'It says where you just hit it.', dict(emo='smile')),
           ('WEI', 'Then I do not need to remember it any more.', dict(emo='smile', wait=.5)),
           ('SHENG', 'That is the whole idea.', dict(emo='smile', tone='quiet', hear='fading_smile', post=.7)), every=20)
    s.shot('MCU', on='TONG', lines=[('TONG', 'Beautiful. That is going to hurt somebody.', dict(wait=.8, tone='quiet'))], do=[(0, 'TONG', 'look', (660, 600)), ('L0+1.4', 'TONG', 'gesture', 'HC-MOT-037')], post=1.3)
    s.music(HOME, -4, t1='S5', fade_in=1.)
    s.amb(ROOM, -4)
    return s


def s9():
    s = Sc('S9', 'Not tonight', 'HC-BG-042', 'cq_dem_vay', 'yard', bg_opts=dict(troi='mua', den=1))
    s.who('HAN', HAN, 560, 1, 'formal', V['HAN'], y=742, scale=.86, hold={'f': ('HC-PRP-017', dict(khia=5))})
    s.who('WEI', GIRL, 830, -1, 'stand', V['WEI'], y=742, scale=.86)
    s.who('LAMP', 'HC-CHR-154', 1500, -1, 'stand', None)
    s.tell('Then Marquis Yi fell ill. For nine nights, the whole house listened to him cough.', 'WS', on=['HAN', 'LAMP'], cam=PUSH, wait=.8, do=K(WEI=4, HAN=0) + [(.2, 'LAMP', 'move', 1130, dict(dur=6.))], sfx=[(.3, 'HC-SFX-157', -10), (6.6, 'HC-SFX-157', -11)], post=.4)
    s.talk(('HAN', 'He always liked to hear the bells before he slept.', dict(wait=.4, tone='quiet')),
           ('WEI', 'Yes, sir. Which piece would he like tonight?', {}),
           ('HAN', 'Not tonight.', dict(wait=.9, tone='quiet')),
           ('HAN', 'I was thinking about afterwards.', dict(frame='CU', wait=.7, hear='afraid', post=.6)), every=20)
    s.hush('CU', 'WEI', 3.2, emo='afraid', do=[(0, 'WEI', 'look', 'HAN'), (1.3, 'WEI', 'look', (560, 900))])
    s.amb(RAIN, 0, t1='S4e').amb('HC-SFX-053', -4)
    return s


def s10():
    s = Sc('S10', 'Twenty-two dresses', 'HC-BG-041', 'cq_som_mai', 'room', bg_opts=dict(bong=0))
    s.who('YAN', GIRL, 470, 1, 'stand', V['YAN'], emo='smile')
    s.who('WEI', GIRL, 755, -1, 'stand', V['WEI'])
    s.prop('HC-PRP-986', 1330, 893, z=-40, scale=.78)
    s.tell('In the morning there were new clothes. Silk. The best any of them had ever touched.', 'AT', at=(1010, 690, 1.25), cam=SLIDE, do=K(YAN=1, WEI=4) + [(0, 'YAN', 'look', (1300, 650)), (.8, 'YAN', 'gesture', 'HC-MOT-030'), (0, 'WEI', 'face', 1), (0, 'WEI', 'look', (1300, 650)), ('E', 'WEI', 'face', -1)], sfx=[(.8, CLOTH, 0), (2.2, CLOTH, 0), ('L0e', 'HC-SFX-032', -6)], post=.3)
    s.talk(('YAN', 'A dress like this must be for going home!', dict(emo='smile', wait=.2)),
           ('WEI', 'Mm. You will have to lift the hem, or you will fall over it.', dict(emo='tender')),
           ('YAN', 'Don\'t you like yours?', dict(wait=.3)),
           ('WEI', 'There is no loop for the mallet.', dict(wait=.9, tone='quiet', post=.8)), every=20)
    s.tell('Twenty-two dresses. Wei had counted them twice.', 'CU', on='WEI', wait=.5, do=[(0, 'WEI', 'face', 1), (0, 'WEI', 'look', (1300, 600)), ('L0e-.6', 'WEI', 'emo', 'HC-MOT-057')], post=1.4)
    s.amb(BIRDS, -4)
    s.quiet('S5', 'S5e')
    crew(s, [(300, 1, 5), (960, 1, 0), (1790, -1, 2)], emo='smile')
    return s.cut('cloth')


def s11():
    s = hall('S11', 'You write beautifully', 'cq_dem_vay', troi='dem', chu=1.)
    s.who('WEI', GIRL, 'goc+640', -1, 'stand', V['WEI'])
    s.who('SHENG', SHENG, 'goc+340', 1, 'stand', V['SHENG'])
    s.shot('MLS', on=['SHENG', 'WEI'], cam=PUSH, do=K(WEI=4) + [(0, 'WEI', 'look', 'SHENG'), (0, 'SHENG', 'look', 'WEI')], lines=[('WEI', 'He died this evening. They will say it tomorrow.', dict(wait=1.6, tone='quiet'))], post=.5)
    s.talk(('SHENG', 'I am sorry. But then... then it is over. The bells have their words now. You can all go home.', dict(wait=.4)),
           ('WEI', 'The bells have their words. So his son can teach new girls in a month.', dict(wait=1., tone='quiet')),
           ('WEI', 'And the old girls can go with his father.', dict(wait=1.2, frame='CU', tone='quiet', post=.7)),
           ('SHENG', 'Go with him? Go where?', dict(wait=.7, emo='doubt', post=2.4, do=[('L0e+1.', 'SHENG', 'emo', 'HC-MOT-057')])),
           ('WEI', 'You write beautifully, Sheng. I mean it.', dict(emo='smile', wait=.3, tone='quiet', hear='tears')), wide=None, every=20)
    s.hush('CU', 'SHENG', 3., emo='tears', do=[(0, 'SHENG', 'look', 'WEI'), (1.2, 'SHENG', 'look', (700, 650))])
    s.amb(NIGHT, -6).amb(WICK, -6)
    s.quiet('S5', 'S5e')
    return s


def s12():
    s = office('S12', 'You cannot unwrite', 'cq_som_mai', dawn=True)
    s.who('SHENG', SHENG, 'ban+390', -1, 'kneel', V['SHENG'], emo='afraid')
    s.tell('It was an old custom, and by then a rare one. A great lord did not travel into the dark alone.', 'MLS', on=['HAN', 'SHENG'], cam=PUSH, wait=.6, do=K(HAN=0), sfx=[(.2, 'HC-SFX-030', -6)], post=.3)
    s.talk(('SHENG', 'I will grind it off. Every word. Then they have to remember it, and nobody can replace them!', dict(emo='afraid', wait=.2)),
           ('HAN', 'You cannot unwrite a thing. Believe me. It is my profession.', dict(wait=.6, tone='quiet')),
           ('SHENG', 'Other states have stopped doing this!', dict(emo='angry')),
           ('HAN', 'Other states do not have these bells.', dict(wait=.5, tone='quiet')),
           ('HAN', 'It is not cruelty, Sheng. It is a set. Sixty-five bells, twenty-two players. A set goes complete.', dict(frame='MS', wait=.8, hear='tears', act='shake_head', post=1.4)), wide=None, every=20)
    return s.cut('ink')


def s13():
    s = Sc('S13', 'A present from Chu', 'HC-BG-040', 'cq_ngay_gio', 'yard', bg_opts=dict(manh=False, hom=False))
    s.prop('HC-PRP-982', 380, 893, z=-10, kieu='bac', v=110., stop=4.4, t1='S2')
    s.prop('HC-PRP-982', 864, 893, z=-10, kieu='bac', v=0., t0='S2')
    s.who('HAN', HAN, 1420, -1, 'formal', V['HAN'], hold={'f': ('HC-PRP-017', dict(khia=5))})
    s.who('M1', HAN, 1590, -1, 'stand', V['M1'])
    s.who('M2', HAN, 1725, -1, 'stand', V['M2'])
    s.who('TONG', TONG, 470, 1, 'stand', V['TONG'])
    s.who('SHENG', SHENG, 330, 1, 'cold', V['SHENG'], emo='sad')
    s.tell('Then a present arrived. The king of Chu, the most powerful man in the south, had sent a bell of his own.', 'WS', on=['TONG', 'M1'], cam=SLIDE, wait=.6, do=K(HAN=0, M1=1, M2=5) + [('L0e-.6', 'HAN', 'gesture', 'HC-MOT-044'), ('L0e-.3', 'M1', 'gesture', 'HC-MOT-044')], sfx=[(5., 'HC-SFX-114', -4)], post=.7)
    s.shot('MS', on=['HAN', 'M2'], lines=[('HAN', 'The king\'s bell hangs in the middle, where everybody can see it.', dict(wait=.3))], do=[(0, 'HAN', 'face', 1), (0, 'HAN', 'look', 'M1'), (0, 'M1', 'look', 'HAN')])
    s.shot('MS', on=['HAN', 'M2'], lines=[('M1', 'There is no room! If one goes in, one must come out.', dict(wait=.2)), ('M2', 'Which one? Who is going to choose?', dict(wait=.2))], do=[('L0', 'M1', 'gesture', 'HC-MOT-039'), ('L1', 'M2', 'gesture', 'HC-MOT-027')])
    s.shot('MCU', on='HAN', lines=[('HAN', 'Ask the man who made them.', dict(wait=.6))], do=[(0, 'HAN', 'face', -1), (0, 'HAN', 'look', 'TONG')], post=.6)
    s.shot('MCU', on='TONG', lines=[('TONG', 'What? Who is coming out?', dict(wait=.8))], do=[(0, 'TONG', 'look', 'HAN'), ('L0', 'TONG', 'set', dict(nw=1., nx=.06, ny=.93, hn='open'), dict(dur=2., fade=.3))], post=1.)
    s.amb(CROWD, -4).amb(WIND, -6)
    s.amb(WHEEL, -4, t1='S1')
    return s


def s14():
    s = Sc('S14', 'Cold fingers', 'HC-BG-034', 'cq_dem_vay', 'yard', bg_opts=dict(troi='dem'))
    s.who('SHENG', SHENG, 900, 1, 'sit_floor', V['SHENG'], emo='tears')
    s.who('TONG', TONG, 1190, -1, 'sit_floor', V['TONG'], emo='tired')
    s.prop('HC-PRP-985', 1420, 893, z=-8)
    s.shot('FS', on=['SHENG', 'TONG'], cam=PUSH, lines=[('SHENG', 'I killed them. With a knife this small.', dict(wait=1.2, tone='quiet'))], do=[(0, 'SHENG', 'look', (900, 1000)), (0, 'TONG', 'look', 'SHENG')], post=.6)
    s.talk(('TONG', 'Louder. My ears.', dict(wait=.3)),
           ('SHENG', 'I said I am an idiot!', dict(emo='angry', tone='shout')),
           ('TONG', 'That one I heard.', dict(wait=.7)),
           ('TONG', 'Read me the list of the girls. Slowly. I want to see your mouth.', dict(frame='MS', wait=.8, tone='quiet', post=.4)), wide=None, every=20)
    s.shot('AT', at=(1060, 800, 2.4), lines=[('SHENG', 'Lan. Min. Wei... and Yan, on the big one at the corner. She is line twenty-two.', dict(wait=.6, tone='quiet'))],
           do=[(0, 'TONG', 'look', 'SHENG'), (0, 'SHENG', 'look', 'TONG'), ('L0+.4', 'TONG', 'gesture', 'HC-MOT-046'), ('L0+3.2', 'TONG', 'gesture', 'HC-MOT-046')], post=.6)
    s.shot('MCU', on='SHENG', lines=[('SHENG', 'What are you tapping?', dict(wait=.7))], do=[(0, 'SHENG', 'look', 'TONG')])
    s.shot('MS', on=['SHENG', 'TONG'], lines=[('TONG', 'Nothing. My fingers are cold.', dict(wait=.6)), ('TONG', 'Tomorrow I choose a bell. Whatever I say, do not argue with me in front of people.', dict(wait=1.1))], do=[(0, 'TONG', 'look', (1010, 1000)), ('L1', 'TONG', 'look', 'SHENG'), ('L1', 'TONG', 'emo', 'HC-MOT-063')], post=1.2)
    s.amb(RIVER, -5).amb(FIRE, -4)
    s.music(PALM, -5, t0='S4', t1='S6', fade_in=.8)
    return s.cut('mist')


def s15():
    s = hall('S15', 'The best one', chu=1.)
    s.who('TONG', TONG, 'gian+260', -1, 'stand', V['TONG'])
    s.who('YAN', GIRL, 'goc-150', 1, 'stand', V['YAN'], emo='worried')
    s.who('HAN', HAN, 'quan-20', -1, 'formal', V['HAN'], hold={'f': ('HC-PRP-017', dict(khia=5))})
    s.who('M1', HAN, 'quan+130', -1, 'stand', V['M1'])
    s.who('M2', HAN, 'quan+260', -1, 'stand', V['M2'])
    s.who('SHENG', SHENG, 'goc+420', -1, 'stand', V['SHENG'], z=-6)
    s.d['cast']['SHENG']['hidden'] = True
    s.tell('He went along the row with one hand out. He stopped at every bell. He shook his head at every bell.', 'WS', on=['YAN', 'M1'], cam=SLIDE, wait=.5,
           do=K(YAN=1, HAN=0, M1=1, M2=5) + [(.3, 'TONG', 'gesture', 'HC-MOT-066'), (4.2, 'TONG', 'move', 'gian-60', dict(dur=2.4))], sfx=[(1.2, BELL, -9), (5., BELL, -9)], post=1.)
    s.shot('MS', on=['YAN', 'TONG'], do=[(0, 'TONG', 'move', 'goc+110', dict(dur=2.2)), (2.4, 'TONG', 'gesture', 'HC-MOT-066'), (0, 'YAN', 'look', 'TONG')], sfx=[(3.2, BELL, 0)], lines=[('TONG', 'This one. Out.', dict(wait=5.2))], post=.6)
    s.vfx('HC-VFX-031', 'goc+5', 740, z=40, t0='S1+3.1', t1='S2', hits=[(.1, 0)], chuong=False, life=3.5)
    s.shot('MS', on=['HAN', 'M2'], lines=[('M1', 'That is the best bell in the whole set!', dict(wait=.3)), ('M2', 'The old man really is deaf!', dict(wait=.1))], do=[('L0', 'M1', 'gesture', 'HC-MOT-039'), ('L1', 'M2', 'emo', 'HC-MOT-052'), ('L1e', 'M1', 'emo', 'HC-MOT-052')], sfx=[('L1e-.2', 'HC-SFX-154', -4)], post=1.)
    s.shot('MS', on=['TONG', 'SHENG'], lines=[('SHENG', 'Master, that bell is...', dict(wait=.3))], do=[(-.5, 'SHENG', 'show'), (0, 'SHENG', 'look', 'TONG'), (0, 'TONG', 'face', 1), ('L0+.5', 'TONG', 'look', 'SHENG')])
    s.shot('MCU', on='TONG', lines=[('TONG', 'I may be deaf, but I made it. It is too loud. Next to this one, the king\'s bell will sound like a soup pot.', dict(wait=.2))], do=[(0, 'TONG', 'look', 'HAN')], post=.2)
    s.shot('MCU', on='TONG', dx=30, lines=[('TONG', 'Would you like to explain that to the king?', dict(wait=.3))], do=[(0, 'TONG', 'look', 'HAN')], post=.3)
    s.hush('MCU', 'HAN', 2.4, emo='doubt', do=[(0, 'HAN', 'look', 'TONG')])
    s.shot('MCU', on='HAN', lines=[('HAN', 'I would not. Take it out.', dict(wait=.1))], post=.7)
    s.amb(ROOM, -2)
    return s


def s16():
    s = hall('S16', 'Line twenty-two', chu=1., goc=False)
    s.prop('HC-PRP-985', 'goc+10', 893, z=-30, h=310)
    s.who('YAN', GIRL, 'goc-150', 1, 'stand', V['YAN'], emo='worried')
    s.who('TONG', TONG, 'goc+190', -1, 'stand', V['TONG'])
    s.who('HAN', HAN, 'goc+480', -1, 'formal', V['HAN'], hold={'f': ('HC-PRP-017', dict(khia=5))})
    s.who('SHENG', SHENG, 'goc+760', -1, 'stand', V['SHENG'], emo='sad')
    s.shot('FS', on=['YAN', 'HAN'], do=K(YAN=1, HAN=0) + [(0, 'YAN', 'look', (670, 600)), ('L0', 'YAN', 'look', 'HAN')], sfx=[(.3, 'HC-SFX-146', -2), (1.4, 'HC-SFX-054', -8)], lines=[('YAN', 'So which one do I play now?', dict(wait=2.2))], post=1.2)
    s.shot('MCU', on='HAN', lines=[('HAN', 'No bell, no player.', dict(wait=1., tone='quiet'))], do=[(0, 'HAN', 'look', (900, 800)), ('L0e+.3', 'HAN', 'gesture', 'HC-MOT-031')], sfx=[('L0e+.8', CARVE, 2)], post=1.6)
    s.shot('CU', on='HAN', lines=[('HAN', 'Line twenty-two. Struck off.', dict(wait=1.4, tone='quiet'))], do=[(0, 'HAN', 'look', (900, 800)), (.7, 'HAN', 'look', 'TONG'), ('L0', 'HAN', 'look', (900, 800))], post=.7)
    s.shot('MS', on=['YAN', 'TONG'], lines=[('YAN', 'What did I do wrong?', dict(wait=.3)), ('TONG', 'You stood in front of the wrong bell. Now you are in my way. Go and wait by the cart.', dict(wait=.7))],
           do=[(0, 'YAN', 'look', 'TONG'), ('L0', 'YAN', 'emo', 'HC-MOT-055'), (0, 'TONG', 'look', (670, 700)), ('L1', 'TONG', 'look', 'YAN'), ('L1+3.', 'TONG', 'gesture', 'HC-MOT-030')], post=.9)
    s.shot('MCU', on='SHENG', lines=[('SHENG', 'He took her bell. And then he shouted at her.', dict(wait=.4, tone='quiet'))], do=[(0, 'SHENG', 'look', 'TONG'), ('L0', 'SHENG', 'emo', 'HC-MOT-058')], post=1.)
    s.amb(ROOM, -2)
    return s


def s17():
    s = Sc('S17', 'Not so loud', 'HC-BG-042', 'med_lang_chieu', 'yard', bg_opts=dict(troi='tanh'))
    s.who('TONG', TONG, 760, 1, 'stand', V['TONG'], emo='tired')
    s.who('WEI', GIRL, 1040, -1, 'stand', V['WEI'])
    s.who('SHENG', SHENG, 1750, -1, 'stand', V['SHENG'], emo='angry')
    s.shot('FS', on=['TONG', 'WEI'], dur=4.2, do=K(WEI=4) + [(0, 'SHENG', 'hide'), (0, 'WEI', 'look', 'TONG'), (.9, 'WEI', 'gesture', 'HC-MOT-044'), (0, 'TONG', 'look', (900, 1000)), (3., 'TONG', 'look', 'WEI')])
    s.talk(('WEI', 'That was the best one of the sixty-five.', dict(wait=.3, tone='quiet')),
           ('TONG', 'I know. I made it.', dict(wait=.5)),
           ('WEI', 'So you can hear it.', dict(wait=.4, emo='smile')),
           ('TONG', 'With my hand. Please, not so loud. My pupil has an honest face. If he knows, everybody knows.', dict(wait=.7, tone='quiet', post=.7)), wide=None, every=20)
    s.shot('MLS', on=['TONG', 'SHENG'], do=[(-.4, 'SHENG', 'show'), (0, 'SHENG', 'move', 1330, dict(dur=1.9)), (0, 'WEI', 'face', 1), ('L0', 'TONG', 'look', 'SHENG'), ('L0', 'WEI', 'look', 'SHENG')], lines=[('SHENG', 'They laughed at you. And you gave them your best bell for nothing!', dict(wait=1.5))], post=.4)
    s.shot('MCU', on='TONG', lines=[('TONG', 'For nothing. Yes. Go and load the cart.', dict(wait=.7))], do=[(0, 'TONG', 'look', 'SHENG')], post=1.3)
    s.amb(SWEEP, -7).amb(BIRDS, -6)
    return s.cut('curtain')


def s18():
    s = Sc('S18', 'Count people', 'HC-BG-041', 'cq_dem_vay', 'room', bg_opts=dict(troi='dem', bong=0))
    s.who('YAN', GIRL, 900, 1, 'sit_floor', V['YAN'])
    s.who('WEI', GIRL, 1150, -1, 'sit_floor', V['WEI'])
    s.prop('HC-PRP-020', 1030, 900, z=20, scale=.8)
    s.tell('On the last night, twenty-one girls taught the whole of the music to one. They had no bells in the room. They tapped it into the palm of her hand.', 'AT', at=(1030, 720, 1.4), cam=PUSH, wait=.8, do=K(YAN=1, WEI=4) + [(1.2, 'WEI', 'gesture', 'HC-MOT-046'), (5., 'WEI', 'gesture', 'HC-MOT-046'), (0, 'YAN', 'look', (1020, 800))], post=.8)
    s.talk(('YAN', 'Why all of it tonight? You can teach me the rest next time.', dict(wait=.3)),
           ('WEI', 'I forget things. Keep it for me.', dict(emo='smile', wait=.8, tone='quiet')),
           ('YAN', 'I won\'t forget. I will count the dragons.', dict(emo='firm')),
           ('WEI', 'Not dragons, this time. Count people. This line is Lan. This one is Min.', dict(wait=.6, tone='quiet', act='tap')), wide=None, every=20)
    s.shot('MS', on=['YAN', 'WEI'], lines=[('YAN', 'And this one?', dict(wait=1.2, tone='quiet')), ('WEI', 'That one is me.', dict(wait=1.1, tone='quiet'))], do=[(.1, 'WEI', 'gesture', 'HC-MOT-046'), ('L0', 'YAN', 'look', 'WEI'), ('L1', 'WEI', 'emo', 'HC-MOT-052')], post=2.2)
    s.music(PALM, -1, fade_in=1.)
    s.amb(WICK, -8)
    crew(s, [(300, 1, 0), (450, 1, 2), (600, 1, 3), (740, 1, 5), (1330, -1, 3), (1480, -1, 5), (1630, -1, 0), (1770, -1, 2)], 'sit_floor', emo='tender')
    return s


def s19():
    s = Sc('S19', 'Behind their own bells', 'HC-BG-045', 'ww1_ben_cang', 'outdoor', bg_opts=dict(troi='bao', nguoi=0))
    s.prop('HC-PRP-982', 1290, 880, z=-30, kieu='dung', v=26., scale=.9)
    s.who('WEI', GIRL, 560, 1, 'stand', V['WEI'], z=20, emo='firm')
    s.who('SHENG', SHENG, 60, 1, 'stand', V['SHENG'], z=22, emo='tears')
    s.who('GUARD', 'HC-CHR-057', 330, -1, 'formal', V['M2'], z=24)
    s.d['cast']['GUARD']['hidden'] = True
    s.tell('They walked behind their own bells.', 'WS', at=None, on=['WEI'], wait=1.6, do=K(WEI=4, GUARD=0) + [(0, 'SHENG', 'hide'), (0, 'WEI', 'move', 760, dict(dur=6., gait='HC-MOT-018'))], sfx=[(.4, 'HC-SFX-030', -2)], post=1.8)
    s.shot('MLS', on=['SHENG', 'WEI'], lines=[('SHENG', 'Wei! I can do it again! I can cut it all again!', dict(wait=1.2, tone='shout'))], do=[(-.3, 'SHENG', 'show'), (-.3, 'GUARD', 'show'), (0, 'SHENG', 'move', 200, dict(dur=1.4, gait='HC-MOT-021')), (0, 'WEI', 'move', 620, dict(dur=.1)), ('L0+1.', 'WEI', 'face', -1), ('L0+1.', 'WEI', 'look', 'SHENG'), (0, 'GUARD', 'look', 'SHENG')], post=.6)
    s.shot('MCU', on='WEI', lines=[('WEI', 'Keep the knife, Sheng.', dict(wait=.8, tone='quiet')), ('WEI', 'But next time, write down the people first. Then the notes.', dict(wait=.9, tone='quiet'))], do=[(0, 'WEI', 'look', 'SHENG'), ('L1', 'WEI', 'emo', 'HC-MOT-052')], post=1.1)
    s.hush('CU', 'SHENG', 3., emo='tears', do=[(0, 'SHENG', 'look', 'WEI')])
    s.amb(WIND, -1).amb(WHEEL, -9)
    s.music(LOSS, -4, t0='S1', fade_in=2.)
    xs = [(470, 1, 5), (650, 1, 2), (740, 1, 0), (830, 1, 3), (920, 1, 5), (1010, 1, 2), (1100, 1, 0)]
    crew(s, xs, emo='firm')
    s.d['shots'][0]['do'] += [_do((0, f'G{n}', 'move', x + 700, dict(dur=27., gait='HC-MOT-018'))) for n, (x, *_) in enumerate(xs)]
    return s


def s20():
    s = Sc('S20', 'What they could hear', 'HC-BG-045', 'cq_dem_vay', 'outdoor', bg_opts=dict(troi='dem', nguoi=0))
    s.prop('HC-PRP-983', 960, 960, z=-60, scale=.80, nhip=(7.5, 1.9), n=7)
    s.who('SHENG', SHENG, 360, 1, 'sit_floor', None, emo='tears')
    s.who('HAN', HAN, 1560, -1, 'formal', None, emo='sad')
    s.who('G1', 'HC-CHR-057', 1720, -1, 'formal', None)
    s.who('G2', 'HC-CHR-057', 200, 1, 'formal', None, z=-10)
    s.hush('WS', ['SHENG', 'HAN'], 7.2, cam=PUSH, do=K(HAN=0, G1=1, G2=0) + [(0, k, 'look', (960, 960)) for k in ('SHENG', 'HAN', 'G1', 'G2')])
    s.hush('AT', None, 6.6, at=(960, 930, 1.9), sfx=[(.8, KNOCK, 2), (2.7, KNOCK, 1), (4.6, KNOCK, 0)])
    s.hush('CU', 'HAN', 4., do=[(0, 'HAN', 'look', (960, 960)), (2.6, 'HAN', 'look', (1500, 1100))], sfx=[(1.2, KNOCK, -1), (3.1, KNOCK, -2)])
    s.hush('CU', 'SHENG', 4., sfx=[(1., KNOCK, -4), (2.9, KNOCK, -5)], do=[(0, 'SHENG', 'look', (960, 960)), (3.3, 'SHENG', 'gesture', 'HC-MOT-045')])
    s.hush('WS', ['SHENG', 'HAN'], 6.5)
    s.music(HOME, -7, t0=.3, t1='S3+2.8', fade_in=1.5, fade_out=4.)
    s.amb(WIND, -7, t1='S3')
    s.quiet('S4', 'S4e')
    return s


def s21():
    s = office('S21', 'What is missing?')
    s.who('SERV', 'HC-CHR-053', 'ban+400', -1, 'formal', V['SERV'], emo='worried')
    s.prop('HC-PRP-987', 'ban-200', 893, z=-10)
    s.shot('MLS', on=['HAN', 'SERV'], cam=PUSH, do=K(HAN=0) + [(0, 'HAN', 'look', (900, 850))], lines=[('SERV', 'Sir. The old list says twenty-two. The new one says twenty-one.', dict(wait=1.4)), ('SERV', 'Somebody is missing. Shall we send riders?', dict(wait=.5))], post=.6)
    s.hush('CU', 'HAN', 3.4, do=[(0, 'HAN', 'look', (900, 850)), (2.4, 'HAN', 'look', 'SERV')])
    s.talk(('HAN', 'How many bells?', dict(wait=.2, tone='quiet')),
           ('SERV', 'Sixty-five, sir.', {}),
           ('HAN', 'Then what is missing? It is a full set.', dict(wait=.8, tone='quiet', post=.5)), wide=None, every=20)
    s.shot('MS', on=['HAN', 'SERV'], lines=[('HAN', 'That old bell maker is losing his mind. And I am not so young myself.', dict(wait=2.4))], do=[(.4, 'HAN', 'face', -1), (.7, 'HAN', 'gesture', 'HC-MOT-028'), (1.4, 'HAN', 'drop', 'f'), ('L0', 'HAN', 'face', 1), ('L0', 'HAN', 'look', 'SERV')], sfx=[(1.5, TALLY, 0), (1.8, FIRE, 2)], post=1.6)
    s.amb(FIRE, -5)
    return s.cut('breath')


def s22():
    s = Sc('S22', 'Only one bell', 'HC-BG-045', 'ww1_binh_minh', 'outdoor', bg_opts=dict(troi='som', nguoi=0))
    s.prop('HC-PRP-982', 760, 885, z=-10, kieu='dung', v=44., stop=5.5, t1='S1')
    s.prop('HC-PRP-982', 1002, 885, z=-10, kieu='dung', v=0., go=5.6, t0='S1')
    s.who('SHENG', SHENG, 300, 1, 'stand', V['SHENG'], emo='sad')
    s.who('TONG', TONG, 1290, -1, 'stand', V['TONG'], z=14)
    s.who('YAN', GIRL, 1010, -1, 'stand', V['YAN'], y=812, z=-22, scale=.94)
    s.d['cast']['YAN']['hidden'] = True
    s.shot('WS', on=['SHENG', 'TONG'], dur=5.6, do=K(YAN=1) + [(0, 'SHENG', 'move', 560, dict(dur=5.2, gait='HC-MOT-018')), (0, 'TONG', 'face', 1), (0, 'TONG', 'move', 1530, dict(dur=5.2, gait='HC-MOT-019'))])
    s.shot('MS', on='SHENG', lines=[('SHENG', 'Twenty-one of them, Master. And you saved a bell.', dict(wait=.9, tone='quiet'))], do=[(0, 'SHENG', 'look', (1000, 700)), (0, 'TONG', 'face', -1), (0, 'TONG', 'move', 1330, dict(dur=.1)), ('L0+1.8', 'SHENG', 'emo', 'HC-MOT-058')], post=1.2)
    s.shot('AT', at=(900, 660, 2.1), dur=3., sfx=[(.6, KNOCK, -4), (1.1, KNOCK, -4), (1.9, KNOCK, -4)])
    s.shot('MLS', on=['SHENG', 'TONG'], lines=[('YAN', 'It is very loud in here. Even when I breathe.', dict(wait=.4))], do=[(-.2, 'SHENG', 'move', 640, dict(dur=.1)), ('L0+.4', 'YAN', 'show'), (0, 'SHENG', 'look', (900, 640)), ('L0+.2', 'SHENG', 'gesture', 'HC-MOT-048'), ('L0+.2', 'SHENG', 'emo', 'HC-MOT-059'), ('L0+.4', 'YAN', 'look', 'SHENG')], post=.7)
    s.shot('MCU', on='TONG', lines=[('TONG', 'Then breathe quieter. We are not across the border yet.', dict(wait=.4))], do=[(0, 'TONG', 'look', 'YAN')], post=.5)
    s.shot('CU', on='SHENG', lines=[('SHENG', 'You did not choose the bell.', dict(wait=1.2, tone='quiet'))], do=[(0, 'SHENG', 'look', 'YAN'), ('L0-.4', 'SHENG', 'look', 'TONG'), ('L0', 'SHENG', 'emo', 'HC-MOT-055')], post=.7)
    s.shot('MCU', on='TONG', lines=[('TONG', 'I know all my bells. I also know who was standing in front of them.', dict(wait=.5, tone='quiet'))], do=[(0, 'TONG', 'look', 'SHENG')], post=.4)
    s.shot('MCU', on='SHENG', lines=[('SHENG', 'You are not deaf at all!', dict(wait=.2))], do=[(0, 'SHENG', 'look', 'TONG'), ('L0', 'SHENG', 'emo', 'HC-MOT-059')])
    s.shot('MCU', on='TONG', dx=20, lines=[('TONG', 'Very deaf. Not blind.', dict(wait=.4))], do=[(0, 'TONG', 'look', 'SHENG')], post=.6)
    s.shot('CU', on='SHENG', lines=[('SHENG', 'Then why only one?', dict(wait=1.2, tone='quiet'))], do=[(0, 'SHENG', 'look', 'TONG'), ('L0', 'SHENG', 'emo', 'HC-MOT-054')], post=1.)
    s.shot('CU', on='TONG', lines=[('TONG', 'Because the king of Chu only sent one bell.', dict(wait=1.2, tone='quiet'))], do=[(0, 'TONG', 'look', 'SHENG'), ('L0-.6', 'TONG', 'look', (1200, 1100)), ('L0', 'TONG', 'emo', 'HC-MOT-054')], post=3.)
    s.amb(WHEEL, -5, t1='S1').amb(WIND, -5)
    s.music(HOME, -4, t0='S5', fade_in=2.)
    return s.cut('egrets')


def s23():
    s = Sc('S23', 'The feet', 'HC-BG-037', 'cq_som_mai', 'outdoor', bg_opts=dict(mua='sen', troi='som'))
    s.who('DAD', 'HC-CHR-045', 1260, -1, 'stand', V['DAD'])
    s.who('YAN', GIRL, 560, 1, 'stand', V['YAN'])
    s.who('TONG', TONG, 330, 1, 'stand', V['TONG'])
    s.who('SHENG', SHENG, 170, 1, 'stand', V['SHENG'])
    s.prop('HC-PRP-132', 1560, 846, z=-40, scale=.8)
    s.shot('WS', on=['TONG', 'DAD'], cam=SLIDE, dur=4.6, do=K(YAN=1, DAD=0) + [(.6, 'YAN', 'move', 960, dict(dur=3.4, gait='HC-MOT-022')), (0, 'DAD', 'look', 'YAN'), (.5, 'DAD', 'emo', 'HC-MOT-059')])
    s.shot('MS', on=['YAN', 'DAD'], lines=[('YAN', 'Father. They let me go. Somebody can take my place now.', dict(wait=.5))], do=[(0, 'YAN', 'look', 'DAD'), (0, 'DAD', 'look', 'YAN')], post=.5)
    s.shot('MCU', on='SHENG', lines=[('SHENG', 'No. Nobody can.', dict(wait=.7, tone='quiet'))], do=[(0, 'SHENG', 'look', 'YAN')], post=.8)
    s.shot('MCU', on='DAD', lines=[('DAD', 'This month\'s bird is not finished. It has... it has no feet yet.', dict(wait=1.4, tone='quiet'))], do=[(0, 'DAD', 'look', 'YAN'), (0, 'DAD', 'emo', 'HC-MOT-055')], post=.4)
    s.hush('MS', ['YAN', 'DAD'], 3.2, do=[(.2, 'YAN', 'move', 1130, dict(dur=1.)), (1.3, 'DAD', 'gesture', 'HC-MOT-043'), (1., 'YAN', 'emo', 'HC-MOT-055')])
    s.shot('MS', on=['TONG', 'SHENG'], lines=[('TONG', 'If anybody asks, the bell is cracked. Nobody looks twice at a cracked bell.', dict(wait=.4))], do=[(0, 'TONG', 'look', (900, 700)), ('L0+2.', 'TONG', 'gesture', 'HC-MOT-045')], post=1.)
    s.amb(MARSH, 0)
    s.music(HOME, -4, t1='S5', fade_in=.5)
    return s


def s24():
    s = Sc('S24', 'People first', 'HC-BG-037', 'med_lang_chieu', 'outdoor', bg_opts=dict(mua='kho', troi='trua'))
    s.prop('HC-PRP-984', **CAN, t0='S1', t1='S2', tu=0, so=9, nhip=(.4, .75))
    s.prop('HC-PRP-984', **CAN, t0='S4', tu=20, so=1, nhip=(.4, 3.))
    s.prop('HC-PRP-985', 960, 893, z=-8, lau=True)
    s.who('SHENG', SHENG, 760, 1, 'squat', V['SHENG'], hold={'n': 'HC-PRP-016'})
    s.who('YAN', GIRL, 1190, -1, 'stand', V['YAN'])
    s.tell('Sheng kept the knife. It was some years before he could use it again.', 'MLS', on=['SHENG', 'YAN'], cam=PUSH, wait=.8, do=K(YAN=3) + [(0, 'SHENG', 'look', (960, 700)), (0, 'YAN', 'look', (960, 700)), (2.4, 'SHENG', 'gesture', 'HC-MOT-033')], sfx=[(2.8, CARVE, 0)], post=.6)
    s.shot('AT', at=(960, 540, 1.), lines=[('YAN', 'Lan. Min. Hua. Ping. Xiu.', dict(wait=.7, say='Lahn. Min. Hwah. Ping. Shoo.'))], sfx=[(.3, CHISEL, -3)], post=1.4)
    s.talk(('YAN', 'Can Wei be bigger than the others?', dict(wait=.4)),
           ('SHENG', 'She would not like that.', dict(emo='smile', wait=.5)), wide='MS', every=20)
    s.shot('AT', at=(960, 540, 1.), lines=[('YAN', 'Then make it deeper.', dict(wait=.2))], sfx=[(1., CARVE, 0), (1.8, CARVE, 1), (2.6, CARVE, 2), (3.3, CARVE, 3)], post=2.4)
    s.amb(MARSH, -3).amb(WIND, -6)
    s.music(PALM, -4, fade_in=1.)
    return s


def s25():
    s = Sc('S25', 'For keeping', 'HC-BG-037', 'med_lang_chieu', 'outdoor', bg_opts=dict(mua='sen', troi='trua'))
    s.who('OLD', 'HC-CHR-050', 820, 1, 'sit_floor', V['OLD'])
    s.who('KID', 'HC-CHR-153', 1050, -1, 'sit_floor', V['KID'])
    s.crowd(['HC-CHR-153'], 5, 1170, 1560, 874, 896, ['HC-MOT-009'], faces=-1, seed=6, s0=.94, s1=1., dim=.05, look=(900, 760), emo='HC-MOT-052')
    s.tell('Yan grew old by the water. She taught the music to every child in the village. She never told them where it came from, until they asked.', 'FS', on=['OLD', 'KID'], cam=SLIDE, wait=.5, do=K(KID=0) + [(1., 'OLD', 'gesture', 'HC-MOT-046'), (4.4, 'OLD', 'gesture', 'HC-MOT-046'), (0, 'KID', 'look', (930, 800))], post=.4)
    s.talk(('KID', 'Who is Lan?', dict(wait=.3)),
           ('OLD', 'A girl who always came in too early. Listen. Like this.', dict(emo='smile', wait=.4, act='tap', post=.8)),
           ('OLD', 'Every bell has two notes. One is for everybody. The other one is for keeping.', dict(wait=.5, tone='quiet')),
           ('KID', 'For keeping? Who for?', {}),
           ('OLD', 'For you. Give me your hand.', dict(emo='tender', wait=.8, tone='quiet', frame='MS', post=1.8)), wide=None, every=20)
    s.amb(MARSH, -2)
    s.music(HOME, -4, t0='S1', fade_in=1.5)
    return s.cut('ripple')


def s26():
    s = Sc('S26', 'Not one word', None, 'ww1_lan_dem', 'hall')
    s.prop('HC-PRP-041', 960, 880, scale=1.12, go=((5, 12.5),))
    s.who('KID', 'HC-CHR-153', 700, 1, 'stand', None, z=30)
    s.vfx('HC-VFX-031', 905, 790, z=40, t0='S1+6.', hits=[(.2, 0), (2.4, 1)], chuong=False, strength=.8, reach=330.)
    s.tell('In 1978, somebody opened the hill. They counted sixty-five bells. Three thousand, seven hundred and fifty-five characters. And in the same tomb, twenty-one young women.', 'AT', at=(1000, 640, 1.4), cam=PULL, wait=1., do=K(KID=2) + [(0, 'KID', 'hide')], post=.7)
    s.tell(['The writing explains every note. Where to hit. What you will hear.', 'About the twenty-one, it does not say one word.'], 'AT', at=(960, 670, 1.22), cam=PUSH, wait=.6, do=[(-.2, 'KID', 'show'), (0, 'KID', 'look', (900, 640)), ('L1e+.6', 'KID', 'gesture', 'HC-MOT-066')], post=8., sfx=[('L1e+1.6', BELL, 0)])
    s.text('THE END', 'E-5', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-4.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb('HC-SFX-053', -9)
    return s


def film():
    scenes = respell([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)], SAY)
    return make('CQ-02', 'The Second Note', scenes, score=[dict(id=CLOSE, t0='S26', t1='S26e', gain=-2, fade_in=2., fade_out=3.)],
                chapters=[('The stranger in the middle', 'S1'), ('Third dragon, under the beard', 'S3'), ('Nineteen birds', 'S6'), ('A very good sentence', 'S7'), ('Twenty-two dresses', 'S10'), ('A present from Chu', 'S13'),
                          ('The best bell', 'S15'), ('Count people', 'S18'), ('On the ox cart', 'S22'), ('For keeping', 'S25')])


THUMB = dict(scene='S16', at=16., text='NO BELL,|NO PLAYER', side='right', zoom=1.35, dx=-350, dy=-10, hide=['TONG', 'HAN', 'SHENG'])
SEO = dict(
    title='65 Bells Were Buried With Him. One Did Not Belong.',
    alt_titles=['The Second Note | A Story from Ancient China', 'The Deaf Bell Maker Who Chose the Wrong Bell on Purpose', 'He Wrote Down the Music. Then Nobody Needed the Musicians.'],
    description="""Around 435 BC, in the small state of Zeng, a set of sixty-five bronze bells hangs in the music hall of a ruler. Every bell has two notes inside it. Only the girls who play them know where to strike.

A young apprentice wants to help them go home. So he writes the notes on the bells, in gold, for anybody to read. It is a kind idea. It is also the most dangerous thing he has ever done, because now the bells can speak for themselves.

Then the king of a powerful neighbour sends a bell as a present. There is no room for it. One bell must come out, and an old bell maker who is going deaf has to choose.

The Second Note is an animated short film set in the Warring States period of ancient China. The bells are real. The tomb of Marquis Yi of Zeng was opened in 1978, with sixty-five bells that still play two notes each, 3,755 characters of writing about music, and a bell given by King Hui of Chu hanging in the middle. Twenty-one young women were buried there too. Nobody knows their names, and nobody knows if they were the ones who played. The people and the conversations in this film are fiction.

New animated history stories on this channel. Subscribe if you like the people history forgot to write down.""",
    keywords=['ancient china story', 'warring states period', 'marquis yi of zeng', 'bianzhong bells', 'ancient chinese music', 'animated history', 'stickman animation', 'animated short film', 'historical short film', 'emotional short film', 'plot twist story',
              'untold history', 'chinese history', 'bronze bells', 'archaeology story', 'stick figure film'],
    hashtags=['#AncientChina', '#AnimatedShortFilm', '#History', '#Stickman'],
    playlist='Stickman Historical Cinema: Warring States China',
    pinned_comment='When did you understand what the old man was really choosing?')
