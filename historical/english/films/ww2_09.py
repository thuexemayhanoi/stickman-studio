"""The Elephant on Larch Street. English film from historical/films/WW2-09.film.txt.

The clue is on screen from the first letter: NOSIES. And in the doorstep scene the boy asks what counts as a reason to come, and is told: a report.
"""
import numpy as np
import skia

from ...assets.chr.kit_mu import kinh
from ...audio import dsp
from ...audio.foley import lobe, secs, shot
from ...audio.foley2 import chain, curve, squeal, unit
from ...core.draw import smooth_path
from ...core.registry import asset, get
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from ..seats import STOOL


def tape(g, S):
    """Sticking plaster on the bridge of the glasses."""
    x, y = S.face(0, 6, 1.09)[0]
    with g.at(x, y, rot=S.roll - 14):
        g.rect(-S.r * .13, -S.r * .09, S.r * .26, S.r * .18, '#f3ead6', r=3., width=g.width * .6)


def _boy(k):
    s = dict(get('HC-CHR-043')())
    s['build'] = dict(s['build'], h=(.68, .74, .82)[k], head=(.17, .158, .145)[k])
    s['wear'] = [w for w in s['wear'] if w[1].__name__ != 'muffler'] + [('face', kinh, dict(r=.30, lat=2)), ('face', tape, {})]
    return s


@asset('HC-CHR-930', 'Boy with taped glasses, nine', era='WW2', basis='Belfast schoolboy, spring 1941: jumper, repaired glasses')
def boy9():
    return _boy(0)


@asset('HC-CHR-931', 'Boy with taped glasses, eleven', era='WW2', basis='the same boy two years later')
def boy11():
    return _boy(1)


@asset('HC-CHR-932', 'Boy with taped glasses, thirteen', era='WW2', basis='the same boy in 1945')
def boy13():
    return _boy(2)


@asset('HC-CHR-933', 'Air raid warden without his bicycle', era='WW2', basis='HC-CHR-131 indoors')
def warden():
    s = dict(get('HC-CHR-131')())
    s['wear'] = [w for w in s['wear'] if w[1].__name__ != 'xe_dap']
    return s


@asset('HC-CHR-934', 'Linen mill worker, night shift', era='WW2', basis='HC-CHR-134 with a red headscarf: Belfast mill workers of the 1940s')
def mill_worker():
    s = dict(get('HC-CHR-134')())
    s['wear'] = [(a, f, dict(o, c='#a8503f') if o.get('c') == '#c9a24a' else o) for a, f, o in s['wear']]
    return s


@asset('HC-PRP-930', 'A piano under a sheet', era='WW2', basis='a young elephant lying down under a dust sheet; drawn for this film', w=760, h=430)
def piano(g, trunk=0., breath=1.):
    b = 9 * breath * np.sin(g.t * 1.5)
    c = '#d9d2c2'
    if trunk > .02:
        k = trunk
        g.limb([(-318, -120), (-392, -126), (-430 - 40 * k, -150 - 30 * k), (-470 - 60 * k, -176 - 24 * k)], 30, 15, '#8d8f9c')
        g.ellipse(-472 - 60 * k, -178 - 24 * k, 9, 7, '#c99a9a', outline=False)
    pts = [(-372, 0), (-356, -96), (-332, -214 - b * .4), (-268, -286 - b * .6), (-196, -274 - b * .7), (-120, -326 - b), (20, -356 - b * 1.2), (170, -338 - b), (282, -262 - b * .7), (344, -138), (372, 0)]
    g.path(smooth_path(pts, True), c)
    for x, y, u, v in ((-300, -250, -336, -20), (-206, -262, -214, -14), (-60, -330, -96, -18), (70, -342, 60, -22), (196, -318, 214, -16), (290, -236, 330, -24)):
        g.curve([(x, y - b * .5), ((x + u) / 2 + 12, (y + v) / 2), (u, v)], 3.4, '#a59d8b', .85)
    hem = [(-372, 0)] + [(-372 + 62 * i + 31 * j, -(12 if j else 0)) for i in range(12) for j in (0, 1)] + [(372, 0)]
    g.curve(hem, 4., '#8b8372', .8)
    for x in (-250, 240):
        g.rect(x - 24, -14, 48, 14, '#8d8f9c', r=6.)


@asset('HC-PRP-931', 'Row of zoo cages', era='WW2', basis='brick and iron animal houses of a 1930s British zoo, simplified; no animal harmed or shown', w=1500, h=600)
def cages(g, animals=1., night=0.):
    brick, dark = '#a5674f', '#2b2a30'
    g.rect(-760, -560, 1520, 560, brick)
    g.rect(-780, -590, 1560, 40, '#d9c9a4')
    r = g.rng('brick')
    for _ in range(70):
        x, y = r.uniform(-740, 720), r.uniform(-530, -20)
        g.rect(x, y, 34, 12, '#8f5542', outline=False, alpha=.5)
    for i, x in enumerate((-500, 0, 500)):
        p = skia.Path()
        p.moveTo(x - 190, -40); p.lineTo(x - 190, -330); p.arcTo(skia.Rect.MakeLTRB(x - 190, -500, x + 190, -160), 180, 180, False); p.lineTo(x + 190, -40); p.close()
        g.path(p, dark)
        if animals > .5:
            e = '#ffe29a'
            blink = 0 if (g.t * .31 + i * .37) % 1 < .05 else 1
            if i == 0:                                              # bear
                g.ellipse(x + 10, -150, 120, 112, '#6a4a34'); g.ellipse(x - 10, -262, 70, 62, '#7a563c')
                for s in (-1, 1): g.ellipse(x - 10 + s * 48, -314, 20, 20, '#6a4a34')
                g.ellipse(x - 26, -246, 32, 24, '#a88460'); g.ellipse(x - 36, -256, 9, 7, '#211a18', outline=False)
            elif i == 1:                                            # lion
                g.ellipse(x + 40, -110, 130, 70, '#d0a052'); g.ellipse(x - 50, -190, 92, 90, '#8c5a2c'); g.ellipse(x - 56, -186, 58, 56, '#d9ad62')
                g.ellipse(x - 72, -166, 26, 18, '#ecd09a'); g.ellipse(x - 78, -176, 8, 6, '#211a18', outline=False)
            else:                                                   # wolf
                g.ellipse(x + 50, -130, 104, 58, '#7d7f86'); g.ellipse(x - 50, -200, 58, 50, '#8d9097')
                for s in (-1, 1): g.poly([(x - 50 + s * 18, -236), (x - 50 + s * 34, -290), (x - 50 + s * 52, -226)], '#7d7f86')
                g.poly([(x - 100, -196), (x - 60, -218), (x - 56, -172)], '#a9abb2'); g.ellipse(x - 98, -196, 8, 6, '#211a18', outline=False)
            cx, cy = ((x - 20, -272), (x - 64, -202), (x - 58, -212))[i]
            for s in (-1, 1):
                if blink:
                    g.ellipse(cx + s * 20, cy, 8, 9, '#fffaf0', width=2.); g.ellipse(cx + s * 20 - 2, cy + 1, 4, 5, '#1b1715', outline=False)
                else:
                    g.line([(cx + s * 20 - 8, cy), (cx + s * 20 + 8, cy)], 3)
        for k in range(9):
            q = x - 172 + 43 * k
            top = -330 - 168 * np.sqrt(max(0., 1 - ((q - x) / 190.) ** 2))
            g.line([(q, -40), (q, top)], 8, '#4b4f57')
        g.line([(x - 190, -210), (x + 190, -210)], 7, '#4b4f57')
        g.rect(x - 200, -44, 400, 22, '#c9b98f')
        g.ellipse(x + 90, -24, 52, 15, '#a9b2b8'); g.ellipse(x + 90, -28, 42, 9, '#6fa0b8' if animals < .5 else '#8fb6c6', outline=False)


@asset('HC-PRP-932', 'A fence with a round hole', era='WW2', basis='garden fence, Belfast terrace; drawn for this film', w=640, h=230)
def fence(g):
    for i in range(13):
        x = -312 + 48 * i
        if 4 <= i <= 8:
            h = (0, 74, 40, 30, 46, 80)[i - 3]
            g.poly([(x, 0), (x, -h), (x + 14, -h - 16), (x + 24, -h + 6), (x + 38, -h - 10), (x + 38, 0)], '#b99a6a')
        else:
            g.poly([(x, 0), (x, -186), (x + 19, -208), (x + 38, -186), (x + 38, 0)], '#c4a573')
    for a, b in ((-316, -126), (112, 316)):
        g.rect(a, -150, b - a, 16, '#a9895a'); g.rect(a, -58, b - a, 16, '#a9895a')
    for x, y, r in ((-70, 6, 18), (40, 14, -30), (120, 10, 8)):
        with g.at(x, y, rot=r):
            g.rect(-60, -10, 120, 20, '#b99a6a')


@shot('HC-SFX-930', 'Young elephant trumpets, once', 'WW2', -23., 'brass-like call built from rising harmonics and breath noise; made for this film')
def trumpet(rng):
    n = secs(1.7)
    f = curve(n, (0, 300), (.18, 620), (.45, 760), (.75, 700), (1, 380)) * (1 + .02 * dsp.wander(rng, n, 18))
    ph = 2 * np.pi * np.cumsum(f) / dsp.SR
    x = sum(np.sin(k * ph + k * .7) / k ** .8 for k in range(1, 9)) * (1 + .3 * np.sin(2 * np.pi * 38 * np.arange(n) / dsp.SR))
    x = unit(x) + .25 * unit(dsp.bp(dsp.noise(rng, n, -1), 700, 5200))
    return dsp.space(x * lobe(n, .22, .8), 'yard', -9)


@shot('HC-SFX-931', 'Old bicycle, squeaking twice a turn', 'WW2', -31., 'dry chain and pedals; made for this film')
def bicycle(rng):
    out = np.zeros((secs(3.4), 2))
    for i, t in enumerate(np.arange(.05, 2.9, .46)):
        dsp.add(out, dsp.pan(squeal(rng, .19, [(0, 760), (.4, 980 - 60 * (i % 2)), (1, 700)], 8, .35), -.4 + .25 * t) * (.8 if i % 2 else 1), secs(t))
    return dsp.space(out, 'yard', -20)


@asset('HC-PRP-933', 'Lined letter, hand size', era='WW2', basis='HC-PRP-104, smaller so that it does not hide the face', w=80, h=110, held=True)
def letter(g, held=True):
    with g.at(0, 0, scale=.5):
        get('HC-PRP-104')(g, chi='thu', held=held)


@asset('HC-PRP-934', "Warden's log, hand size", era='WW2', basis='HC-PRP-105, smaller so that it does not hide the face', w=90, h=70, held=True)
def log(g, held=True):
    with g.at(0, 0, scale=.5):
        get('HC-PRP-105')(g, held=held)


BIKE, KIRK, NORA, DUCHESS, AGNEW, BOYD, PIKE = 'HC-CHR-131', 'HC-CHR-933', 'HC-CHR-132', 'HC-CHR-133', 'HC-CHR-117', 'HC-CHR-934', 'HC-CHR-157'
TOMMY, DUNN, BAKER = 'HC-CHR-930', 'HC-CHR-130', 'HC-CHR-125'
V = dict(KIRK='EN-07', NORA='EN-18', TOMMY='EN-29', AGNEW='EN-27', BOYD='EN-21', PIKE='EN-08', DUNN='EN-12', BAKER='EN-16', CHIEF='EN-13')
STREET = ['HC-CHR-124', 'HC-CHR-130', 'HC-CHR-115', 'HC-CHR-123', 'HC-CHR-128', 'HC-CHR-122']
TUBA, SOFT, BREATH, SQUEAK, TRUMPET, SIREN = 'HC-MUS-052', 'HC-MUS-066', 'HC-SFX-093', 'HC-SFX-931', 'HC-SFX-930', 'HC-SFX-093'
WIND, CLOCK, ROOM = 'HC-SFX-002', 'HC-SFX-020', 'HC-SFX-179'
LOG = {'n': 'HC-PRP-934'}
LETTER = {'n': 'HC-PRP-933'}


def street(id, title, canh='dem', **o):
    s = Sc(id, title, 'HC-BG-103', dict(dem='ww3_ga_dem', do='ww3_khan_cap', sang1945='ww1_binh_minh', ngay='trung_tinh')[canh], 'outdoor', bg_opts=dict(canh=canh, **o))
    return s.amb(WIND, -8).amb('HC-SFX-102' if canh != 'ngay' else 'HC-SFX-112', -12)


def post(id, title):
    s = Sc(id, title, 'HC-BG-102', 'cq_dem_vay', 'room')
    return s.amb(CLOCK, -6).amb(ROOM, -2)


def note(s, lines, t0, t1, size=84, y=0, speed=16.):
    s.vfx('HC-VFX-019', screen=True, z=90, t0=t0, t1=t1, giay='thu', cho=.2, size=size, c='#2b3f63', speed=speed, lines=lines)


def s1():
    s = street('S1', 'It was the wind', 'dem')
    s.who('KIRK', BIKE, 'giua-250', 1, 'stand', V['KIRK'])
    s.vfx('HC-VFX-058', screen=True, z=80, t0=0, t1='S1')
    s.shot('WS', on='KIRK', dur=9.4, lines=[('KIRK', "Warden's log. Twenty-two hundred hours. Larch Street is quiet.", dict(wait=.6)), ('KIRK', 'Quiet, except for some breathing. Checked. It was the wind.', dict(wait=1.5))], sfx=[(.2, BREATH, 3, .3, 4.), (5.2, BREATH, 2, .4, 4.)], post=.3)
    s.tell(['In the spring of 1941, in Belfast, an elephant was living on Larch Street.', 'Everybody on the street knew it. Only one man had to write it down.', 'And somebody, who never signed a name, kept writing to him about it.'], 'WS', on='KIRK', dx=170, cam=PUSH, do=[(.4, 'KIRK', 'gesture', 'HC-MOT-040'), ('L1', 'KIRK', 'move', 'giua-60', dict(dur=2.6)), ('L2', 'KIRK', 'look', (1500, 600))], sfx=[('L1', SQUEAK, -2)], post=1.2)
    s.card('THE ELEPHANT ON LARCH STREET', 'Belfast, 1941', 'S1+.8', 'S1+8.')
    s.music(TUBA, -4, t0='S1', fade_in=1.5)
    return s.cut('letter')


def s2():
    s = post('S2', 'The first letter')
    s.who('KIRK', KIRK, 'den-90', 1, 'stand', V['KIRK'], hold=LETTER)
    s.who('DUNN', DUNN, 'den+190', -1, 'stand', V['DUNN'])
    s.place("The wardens' post, in a cellar")
    s.shot('WS', on=['KIRK', 'DUNN'], cam=PUSH, dur=2.6)
    s.shot('MS', on='KIRK', lines=[('KIRK', 'There are strange nosies at number fourteen, Larch Street. Please come at night.', dict(wait=.4))], do=[(0, 'KIRK', 'gesture', 'HC-MOT-036')], post=.5)
    note(s, ['There are strange NOSIES', 'at number 14, Larch Street.', 'Please come at night.'], 'S1+.1', 'S2', 92, speed=26.)
    s.talk(('DUNN', 'Nosies?', dict(emo='doubt', wait=.4)),
           ('KIRK', 'Either a spelling mistake, or a family.', dict(emo='firm', wait=.6)),
           ('DUNN', 'Maybe it means noses.', dict(emo='doubt', wait=.4)),
           ('KIRK', 'Strange noses. Then I shall need a witness.', dict(emo='firm', wait=.5)),
           ('DUNN', 'Who is it from?', dict(emo='calm')),
           ('KIRK', "It doesn't say. Good paper, though. It has lines on it.", dict(emo='doubt', post=.9)), wide=None, every=9)
    return s


def s3():
    s = street('S3', 'A cold in the garage', 'dem', cua_xe=True)
    s.who('KIRK', KIRK, 'cua-60', 1, 'stand', V['KIRK'], hold=LOG)
    s.who('NORA', NORA, 'cua+190', -1, 'stand', V['NORA'])
    s.who('DUCHESS', DUCHESS, 'ga_ra+345', -1, 'stand', None, z=-20)
    s.tell('Number fourteen was Nora Quinn. She worked at the zoo, and she was a terrible liar.', 'FS', on=['KIRK', 'NORA'], dx=60, cam=PUSH, do=[(0, 'DUCHESS', 'hide')])
    s.shot('MS', on=['KIRK', 'NORA'], dur=2.4, do=[(0, 'DUCHESS', 'show'), (0, 'KIRK', 'look', 'NORA'), (.5, 'NORA', 'emo', 'HC-MOT-057'), (.6, 'KIRK', 'look', (1700, 600))], sfx=[(.3, 'HC-SFX-116', 4, .5, 1.3)])
    s.talk(('KIRK', 'What was that?', dict(emo='surprised', wait=.3)),
           ('NORA', 'I have a cold.', dict(emo='afraid', wait=.3)),
           ('KIRK', 'You have a cold in the garage?', dict(emo='doubt')),
           ('NORA', "It's catching. I keep it in there.", dict(emo='smile', wait=.7)),
           ('KIRK', 'And the bread in your pockets?', dict(emo='doubt', wait=.4)),
           ('NORA', 'That is for the cold.', dict(emo='worried', wait=.5, post=.6)), wide=None, every=9)
    s.shot('FS', on=['KIRK', 'NORA', 'DUCHESS'], lines=[('KIRK', 'Number fourteen. Checked. One sneeze. Large.', dict(wait=.8))], do=[(0, 'KIRK', 'gesture', 'HC-MOT-031'), (0, 'NORA', 'look', 'DUCHESS')], sfx=[(.3, 'HC-SFX-004', 0)], post=1.)
    return s


def s4():
    s = street('S4', 'Four feet', 'ngay')
    s.who('KIRK', BIKE, 'giua-90', 1, 'stand', V['KIRK'])
    s.who('AGNEW', AGNEW, 'giua+200', -1, 'stand', V['AGNEW'])
    s.prop('HC-PRP-932', 'cua+215', 900, z=-8, scale=.86)
    s.crowd(STREET, 5, 1560, 1900, 868, 898, ['HC-MOT-016', 'HC-MOT-010'], faces=-1, seed=4, dim=.12, s0=.9, s1=1.)
    s.shot('WS', on=['KIRK', 'AGNEW'], cam=SLIDE, dx=60, dur=2.6, sfx=[(.1, SQUEAK, -2, -.3, 2.)])
    s.talk(('KIRK', 'Mrs. Agnew. Did you hear anything last night?', dict(emo='calm')),
           ('AGNEW', 'Not a thing.', dict(emo='firm')),
           ('KIRK', 'Something has walked through your fence.', dict(emo='doubt', act='point')),
           ('AGNEW', 'That was the wind.', dict(emo='calm', wait=.4)),
           ('KIRK', 'Does the wind have feet?', dict(emo='doubt')),
           ('AGNEW', "Four. But I didn't see a thing.", dict(emo='firm', wait=.4, post=.8)), wide=None, every=9)
    s.tell('He knocked at eleven doors. Nobody had seen an elephant. Four of them asked him what it liked to eat.', 'WS', on=['KIRK', 'AGNEW'], dx=170, cam=PULL, do=[(0, 'KIRK', 'gesture', 'HC-MOT-031')], sfx=[(.2, 'HC-SFX-162', -4)], post=.5)
    s.shot('CU', on='KIRK', lines=[('KE', 'He had not mentioned an elephant.', dict(wait=.4))], do=[(0, 'KIRK', 'look', (1400, 660)), (.3, 'KIRK', 'emo', 'HC-MOT-061')], post=1.2)
    s.music(TUBA, -5, t0='S7', fade_in=1.)
    return s


STEP = 'cua-10'


def step(id, title, boy=TOMMY, canh='dem', **o):
    s = street(id, title, canh, **o)
    s.who('TOMMY', boy, STEP, -1, 'HC-MOT-006', V['TOMMY'])
    s.prop('HC-PRP-006', STEP, z=-6, scale=.74)
    return s


def s5():
    s = step('S5', 'What counts as a reason', canh='do')
    s.d['look'] = 'med_lang_chieu'
    s.who('BOYD', BOYD, 'cua+190', -1, 'stand', V['BOYD'])
    s.who('KIRK', BIKE, 'cua-330', 1, 'stand', V['KIRK'], hidden=True)
    s.shot('MS', on=['TOMMY', 'BOYD'], cam=PUSH, lines=[('BOYD', "Lock the door, lights out, and don't open to anybody!", dict(wait=.5)), ('TOMMY', 'Does the warden count as anybody?', dict(wait=.3))], do=[(0, 'TOMMY', 'face', 1), (0, 'TOMMY', 'look', 'BOYD'), (0, 'BOYD', 'look', 'TOMMY'), (0, 'BOYD', 'emo', 'HC-MOT-056')], sfx=[(.1, 'HC-SFX-012', -2)])
    s.shot('FS', on=['TOMMY', 'BOYD'], lines=[('BOYD', 'Yes!', dict(wait=.5))], do=[(0, 'BOYD', 'face', 1), (0, 'BOYD', 'move', 'cua+900', dict(dur=2.2, gait='HC-MOT-020')), (0, 'TOMMY', 'look', 'BOYD')], sfx=[(.1, 'HC-SFX-037', 0, .4, 2.)], post=.9)
    s.tell("Tommy Boyd was nine. His father was at sea, and his mother made linen at the mill. All night.", 'MS', on='TOMMY', do=[(0, 'BOYD', 'hide'), (0, 'TOMMY', 'emo', 'HC-MOT-054'), (.2, 'TOMMY', 'look', (1700, 700)), ('L0e-1', 'KIRK', 'show'), ('L0e-1', 'TOMMY', 'face', -1)], sfx=[('L0e-1.6', SQUEAK, -5, -.5, 2.)], post=.4)
    s.talk(('TOMMY', 'What time do you come down our street?', dict(emo='calm', wait=.9)),
           ('KIRK', 'When there is a reason.', dict(emo='firm')),
           ('TOMMY', 'What counts as a reason?', dict(emo='listening', wait=.4)),
           ('KIRK', 'A report.', dict(wait=.5, post=.8)),
           ('TOMMY', 'I see.', dict(emo='calm', wait=.4, post=1.3)), wide=None, every=9)
    return s


def s6():
    s = step('S6', 'A well organised person', canh='dem')
    s.who('KIRK', BIKE, 'cua-300', 1, 'stand', V['KIRK'])
    s.tell('In the next three weeks there were three more letters.', 'WS', on=['KIRK', 'TOMMY'], cam=PUSH, sfx=[(.1, SQUEAK, 0)], do=[(0, 'KIRK', 'look', 'TOMMY'), (0, 'TOMMY', 'look', 'KIRK')], post=.2)
    s.shot('MS', on='KIRK', lines=[('KIRK', 'The nosies are loudest at half past nine. The best place to hear them is next to number twelve. Please bring bread.', dict(wait=.3))], do=[(0, 'KIRK', 'gesture', 'HC-MOT-036')], post=.4)
    note(s, ['The NOSIES are loudest', 'at half past nine.', 'The best place to hear them', 'is next to number 12.', 'Please bring bread.'], 'S1+.1', 'S2', 74, speed=30.)
    s.shot('MCU', on='KIRK', lines=[('KIRK', 'This person is very well organised.', dict(wait=.5))], do=[(0, 'KIRK', 'look', (1400, 500)), (0, 'KIRK', 'emo', 'HC-MOT-061')], post=.5)
    s.talk(('TOMMY', 'Do wardens ever get scared?', dict(emo='worried', wait=.4)),
           ('KIRK', "There is no box for that on the form.", dict(emo='firm', wait=.5, hear='listening')),
           ('TOMMY', 'What do you do when you are scared?', dict(emo='listening', wait=.4)),
           ('KIRK', 'I fill in the form.', dict(emo='tender', wait=.7, post=.9)), wide='MS', every=9)
    return s


def s6b():
    s = step('S61', 'Four hundred and twelve', canh='dem')
    s.d['look'] = 'ww1_lan_dem'
    s.who('KIRK', BIKE, 'cua-300', 1, 'stand', V['KIRK'])
    s.talk(('TOMMY', 'I counted the stars. There are more of them since they turned the lamps off.', dict(emo='smile', to=(900, 120), wait=.8)),
           ('KIRK', 'How many?', dict(emo='calm')),
           ('TOMMY', 'Four hundred and twelve. Then I fell asleep.', dict(emo='calm')),
           ('KIRK', 'Out here? On the step?', dict(emo='worried', wait=.4)),
           ('TOMMY', "It's better than inside. It's very quiet inside.", dict(tone='quiet', emo='sad', wait=.6, hear='sad', post=1.2)),
           ('TOMMY', "Would you like to sit down? I've swept it.", dict(emo='smile', wait=.5, post=.8)), wide='WS', every=9)
    s.shot('MS', on='KIRK', lines=[('KIRK', 'Not on duty. Perhaps for one minute.', dict(wait=.9))], do=[(0, 'KIRK', 'look', 'TOMMY'), ('L0', 'KIRK', 'emo', 'HC-MOT-062')], post=1.4)
    s.music(SOFT, -5, t0='S3', fade_in=2.)
    return s.cut('page')


def s7():
    s = Sc('S7', 'The queue', 'HC-BG-030', 'cq_som_mai', 'outdoor', bg_opts=dict(mua=False, he=False))
    s.who('BAKER', BAKER, 'hieu-160', 1, 'stand', V['BAKER'])
    s.who('KIRK', KIRK, 'hieu+110', -1, 'stand', V['KIRK'])
    s.who('DUCHESS', DUCHESS, 'hieu+560', -1, 'stand', None, z=-4)
    s.who('NORA', NORA, 'hieu+990', -1, 'stand', V['NORA'])
    s.place('Twenty to six in the morning')
    s.tell("Every morning, before the street was awake, Nora walked the elephant back to the zoo. On the way, they stopped for yesterday's bread.", 'WS', on=['BAKER', 'KIRK', 'DUCHESS', 'NORA'], cam=PUSH, sfx=[(.4, BREATH, -4, .2, 4.)], do=[(0, 'KIRK', 'look', (500, 690)), (0, 'NORA', 'look', 'DUCHESS')], post=.6)
    s.shot('MS', on=['BAKER', 'KIRK'], lines=[('BAKER', 'Next! And who is that behind you?', dict(wait=.3)), ('KIRK', "I haven't looked.", dict(wait=.6)), ('BAKER', 'The same as yesterday, then.', dict(wait=.5))], do=[(0, 'BAKER', 'look', 'KIRK'), (0, 'KIRK', 'look', 'BAKER'), ('L0+.8', 'BAKER', 'look', 'DUCHESS')], post=.4)
    s.shot('MS', on='KIRK', dx=150, lines=[('KIRK', 'Log. Five forty. One piece of bread is missing from my pocket. No suspects.', dict(wait=1.4))], do=[(0, 'KIRK', 'look', (500, 690)), (.8, 'KIRK', 'emo', 'HC-MOT-059'), ('L0', 'KIRK', 'emo', 'HC-MOT-063')], sfx=[(.5, 'HC-SFX-040', 0, .2, 1.)], post=.6)
    s.shot('MCU', on='NORA', lines=[('NORA', 'Would you like to turn around, Mr. Kirk?', dict(wait=.3))], do=[(0, 'NORA', 'look', 'KIRK'), (0, 'NORA', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='KIRK', dx=70, lines=[('KIRK', 'Miss Quinn, if I turn around, I have to write it down.', dict(wait=.6))], do=[(0, 'KIRK', 'look', (500, 690))], post=1.2)
    s.amb('HC-SFX-041', -4).amb(WIND, -10)
    s.music(TUBA, -4, fade_in=1.)
    return s


def s8():
    s = street('S8', 'Nobody, sir', 'do')
    s.who('KIRK', KIRK, 'cua-110', 1, 'stand', V['KIRK'], emo='worried')
    s.place('April 1941')
    s.tell('In April the first planes came. Larch Street saw only a red sky, a long way off. And one lamp, in the wrong window.', 'WS', on='KIRK', dx=-140, cam=PUSH, sfx=[(.2, 'HC-SFX-054', 0), (1.2, 'HC-SFX-106', -6)], do=[(0, 'KIRK', 'look', (600, 300)), ('L0e-1.4', 'KIRK', 'look', (1340, 600))], post=.3)
    s.shot('MS', on='KIRK', dx=60, lines=[('KIRK', "Put that light out! Who's in there?", dict(wait=1.2)), ('TOMMY', 'Nobody, sir.', dict(tone='quiet', wait=.7, space='room', gain=-4))], sfx=[(.2, 'HC-SFX-162', 2)], do=[(0, 'KIRK', 'look', (1340, 640)), ('L1', 'KIRK', 'emo', 'HC-MOT-061')], post=1.)
    s.shot('CU', on='KIRK', lines=[('KIRK', 'Then nobody should sit on the floor, away from the window. I will stand here until the siren stops.', dict(tone='quiet', wait=.3)), ('TOMMY', 'The whole siren?', dict(tone='quiet', wait=.6, space='room', gain=-4)), ('KIRK', 'The whole siren.', dict(tone='quiet', wait=.5))], do=[(0, 'KIRK', 'look', (1340, 640)), (0, 'KIRK', 'emo', 'HC-MOT-062')], post=1.4)
    s.shot('WS', on='KIRK', dx=-140, cam=PULL, dur=3.6, do=[(0, 'KIRK', 'face', -1), (0, 'KIRK', 'look', (600, 300))])
    s.music('HC-MUS-067', -6, fade_in=2.)
    return s


def s9():
    s = post('S9', 'A complicated street')
    s.who('KIRK', KIRK, 'den-60', 1, 'stand', V['KIRK'])
    s.prop('HC-PRP-104', 'den+230', z=6, so_=8, mo=0.)
    s.tell('Letter seven. Letter eight. The nosies were getting louder. Could he come earlier, and leave later?', 'FS', on='KIRK', dx=110, cam=PUSH, do=[(0, 'KIRK', 'look', (1180, 820))], post=.4)
    s.shot('MCU', on='KIRK', lines=[('CHIEF', 'Kirk. You have forty streets. Why are you always on Larch Street?', dict(space='phone', wait=.7)), ('KIRK', "It's a complicated street, sir.", dict(wait=.4)), ('CHIEF', 'Complicated how?', dict(space='phone', wait=.3)), ('KIRK', 'I am looking into it.', dict(wait=.9))], do=[(.1, 'KIRK', 'gesture', 'HC-MOT-047'), ('L0', 'KIRK', 'look', 'cam'), ('L2e', 'KIRK', 'emo', 'HC-MOT-061')], sfx=[(.0, 'HC-SFX-046', -4, 0., .7)], post=.8)
    return s


def s10():
    s = post('S10', 'The ninth letter')
    s.who('KIRK', KIRK, 'den-90', 1, 'stand', V['KIRK'], hold=LETTER)
    s.who('DUNN', DUNN, 'den+190', -1, 'stand', V['DUNN'])
    s.place('Easter Tuesday, 15 April 1941')
    s.shot('MS', on='KIRK', lines=[('KIRK', 'Please come tonight. Even if there are no nosies.', dict(wait=1.))], do=[(0, 'KIRK', 'gesture', 'HC-MOT-036')], post=1.2)
    note(s, ['Please come tonight.', 'Even if there are', 'no NOSIES.'], .2, 'S1', 100, speed=20.)
    s.talk(('KIRK', "That's a strange report. It says please.", dict(emo='doubt', wait=.3)),
           ('DUNN', "You're down at the docks tonight.", dict(emo='calm')),
           ('KIRK', 'I was. Now you are.', dict(emo='firm', wait=.6, act='write')),
           ('DUNN', "But there's nothing on Larch Street tonight!", dict(emo='surprised', wait=.3)),
           ('KIRK', "Yes. That's what it says here.", dict(emo='doubt', wait=.6, post=1.3)), wide=None, every=9)
    s.amb('HC-SFX-103', -10)
    return s.cut('match')


def s11():
    s = street('S11', 'Up the hill', 'do')
    s.who('KIRK', KIRK, 'cua-110', 1, 'stand', V['KIRK'], emo='worried')
    s.who('TOMMY', TOMMY, 'cua+60', -1, 'stand', V['TOMMY'], hidden=True)
    s.who('NORA', NORA, 'giua-180', 1, 'stand', V['NORA'], emo='afraid')
    s.who('DUCHESS', DUCHESS, 'giua-560', 1, 'stand', None, z=-6)
    s.who('AGNEW', AGNEW, 'cua+260', -1, 'stand', V['AGNEW'], hidden=True)
    s.place('Twenty to eleven')
    s.shot('MS', on='KIRK', dx=90, lines=[('KIRK', 'Tommy! Open up! I am somebody!', dict(wait=1.4))], sfx=[(.0, 'HC-SFX-162', 4), (.4, 'HC-SFX-106', -2)], do=[(0, 'KIRK', 'look', (1360, 640))], post=.1)
    s.shot('FS', on=['KIRK', 'TOMMY', 'NORA'], dur=1.9, sfx=[(.1, 'HC-SFX-165', 2, .3, 1.), (.2, 'HC-SFX-178', -4, 0., 3.)], do=[(.3, 'TOMMY', 'show'), (.3, 'TOMMY', 'emo', 'HC-MOT-057'), (.5, 'TOMMY', 'look', 'KIRK'), (.6, 'AGNEW', 'show'), (1., 'KIRK', 'face', -1)])
    s.talk(('NORA', "She won't go in the shelter! She doesn't fit!", dict(emo='afraid', to='KIRK')),
           ('KIRK', "Who doesn't fit?", dict(emo='firm', to='NORA', wait=.4)),
           ('NORA', 'Mr. Kirk!', dict(emo='angry', to='KIRK', wait=.3)), wide=None, over=False)
    s.shot('CU', on='KIRK', lines=[('KIRK', 'All right. I can see her.', dict(wait=1.))], do=[(0, 'KIRK', 'look', (520, 560)), (.3, 'KIRK', 'emo', 'HC-MOT-059'), ('L0', 'KIRK', 'emo', 'HC-MOT-062')], post=.4)
    s.shot('WS', on=['KIRK', 'NORA', 'DUCHESS', 'TOMMY'], cam=PULL, lines=[('KIRK', 'Up the hill! All of you!', dict(wait=.2))], sfx=[(.2, 'HC-SFX-106', 0)], do=[(0, 'KIRK', 'gesture', 'HC-MOT-030'), (0, 'NORA', 'look', 'KIRK')], post=.9)
    s.music('HC-MUS-019', -4, fade_in=.6)
    s.amb('HC-SFX-054', -10)
    return s.cut('cloth')


def s12():
    s = Sc('S12', 'Holding the tail', 'HC-BG-104', 'ww3_khan_cap', 'outdoor', bg_opts=dict(gio='do', nguoi=False))
    walk = dict(dur=11., gait='HC-MOT-018')
    s.who('NORA', NORA, 1240, 1, 'stand', V['NORA'])
    s.who('DUCHESS', DUCHESS, 930, 1, 'stand', None, z=-4)
    s.who('TOMMY', TOMMY, 700, 1, 'stand', V['TOMMY'])
    s.who('AGNEW', AGNEW, 560, 1, 'stand', V['AGNEW'])
    s.crowd(STREET, 5, 40, 380, 872, 900, ['HC-MOT-017', 'HC-MOT-018'], faces=1, seed=9, dim=.2, drift=26., s0=.92, s1=1.)
    keys = [('NORA', 1240), ('DUCHESS', 930), ('TOMMY', 700), ('AGNEW', 560)]
    s.shot('WS', on=['NORA', 'DUCHESS', 'TOMMY', 'AGNEW'], dx=-60, lines=[('KE', 'In the dark, nobody could see the path. But everybody could see the elephant.', dict(wait=.8))], do=[(0, k, 'move', x + 110, dict(dur=7., gait='HC-MOT-018')) for k, x in keys], sfx=[(.2, 'HC-SFX-037', -6), (3.2, 'HC-SFX-037', -6)], post=.8)
    s.shot('MS', on=['TOMMY', 'AGNEW'], lines=[('AGNEW', "I still don't see an elephant.", dict(wait=.4)), ('TOMMY', "You're holding my hand, and I'm holding its tail.", dict(wait=.5)), ('AGNEW', "Then don't let go of it.", dict(wait=.7))], do=[(0, 'AGNEW', 'look', 'TOMMY'), (0, 'TOMMY', 'set', dict(fw=1., fx=.31, fy=.60)), (0, 'AGNEW', 'set', dict(fw=1., fx=.17, fy=.42)), (0, 'TOMMY', 'look', 'DUCHESS'), ('L1', 'TOMMY', 'look', 'AGNEW'), ('L2', 'AGNEW', 'emo', 'HC-MOT-062')], post=.6)
    s.tell('People from other streets joined the end of the line. They did not ask what was at the front.', 'WS', on=['NORA', 'DUCHESS', 'TOMMY', 'AGNEW'], dx=-140, cam=PULL, sfx=[(.2, 'HC-SFX-037', -6)], post=1.2)
    s.amb('HC-SFX-054', -8).amb('HC-SFX-118', -6)
    s.music(SOFT, -4, fade_in=2.)
    return s


def s13():
    s = Sc('S13', 'The dark part', 'HC-BG-104', 'ww3_ga_dem', 'outdoor', bg_opts=dict(gio='do', nguoi=True))
    s.who('DUCHESS', DUCHESS, 600, 1, 'stand', None, z=-8)
    s.who('KIRK', KIRK, 1000, 1, 'sit_floor', V['KIRK'])
    s.who('NORA', NORA, 800, 1, 'stand', V['NORA'], emo='tired', hidden=True)
    s.who('TOMMY', TOMMY, 1190, 1, 'sit_floor', V['TOMMY'])
    s.shot('WS', on=['DUCHESS', 'KIRK', 'TOMMY'], cam=PUSH, lines=[('KE', 'There were hundreds of people on that hill. The elephant stood where the wind came from.', dict(wait=1.4))], do=[(0, 'KIRK', 'look', (1800, 760)), (0, 'TOMMY', 'look', (1800, 760))], post=.8)
    s.talk(('TOMMY', 'Is the mill in the bright part, or in the dark part?', dict(tone='quiet', emo='afraid', to=(1800, 760), wait=.8)),
           ('KIRK', 'In the dark part.', dict(tone='quiet', emo='tender', wait=1.)),
           ('TOMMY', 'Are you sure?', dict(tone='quiet', emo='worried', wait=.4)),
           ('KIRK', "Tomorrow I'll check it.", dict(tone='quiet', emo='sad', wait=1.1, post=1.8)), wide=None, over=False)
    s.shot('MS', on=['NORA', 'KIRK'], lines=[('NORA', 'Are you going to write her down now, Mr. Kirk?', dict(tone='quiet', wait=.6)), ('KIRK', "It's too dark to write, Miss Quinn.", dict(tone='quiet', wait=.8))], do=[(0, 'NORA', 'show'), (0, 'NORA', 'look', 'KIRK'), (0, 'KIRK', 'look', (1800, 700)), ('L0e', 'KIRK', 'look', 'NORA')], post=1.4)
    s.amb('HC-SFX-118', -6).amb('HC-SFX-054', -14)
    return s


def s14():
    s = street('S14', 'Up here', 'ngay')
    s.d['look'] = 'cq_som_mai'
    s.who('BOYD', BOYD, 'giua+120', -1, 'stand', V['BOYD'], emo='afraid')
    s.who('KIRK', KIRK, 'giua+380', -1, 'stand', V['KIRK'], hidden=True)
    s.who('DUCHESS', DUCHESS, 'doi-60', 1, 'stand', None, z=-6, hidden=True)
    s.who('TOMMY', TOMMY, 'doi+10', 1, 'sit_floor', V['TOMMY'], y=664, z=-5, hidden=True)
    s.crowd(STREET, 4, 1480, 1860, 868, 898, ['HC-MOT-011', 'HC-MOT-010'], faces=-1, seed=14, dim=.2, emo='HC-MOT-054', s0=.9, s1=1.)
    s.tell('In the morning, Mrs. Boyd ran all the way home from the mill. This end of Larch Street was still there. Number twelve was at the other end.', 'WS', on='BOYD', cam=PUSH, wait=1.2, do=[(0, 'BOYD', 'face', 1), (0, 'BOYD', 'look', (1300, 400))], post=.6)
    s.shot('MCU', on='BOYD', lines=[('BOYD', 'Tommy!', dict(wait=.4)), ('BOYD', 'Tommy!', dict(wait=1.2))], do=[(0, 'BOYD', 'look', (1300, 400)), ('L1-.4', 'BOYD', 'face', -1)], post=1.4)
    s.shot('WS', on=['BOYD', 'DUCHESS'], lines=[('TOMMY', 'Up here!', dict(wait=1.))], do=[(0, 'DUCHESS', 'show'), (0, 'TOMMY', 'show'), (0, 'TOMMY', 'look', 'BOYD'), ('L0+.2', 'BOYD', 'look', 'TOMMY'), ('L0+.5', 'BOYD', 'emo', 'HC-MOT-059')], post=2.2)
    s.shot('MS', on='TOMMY', lines=[('TOMMY', "Mum, I opened the door to somebody. I'm sorry.", dict(wait=.4))], do=[(0, 'TOMMY', 'look', 'BOYD'), (0, 'TOMMY', 'emo', 'HC-MOT-054')], post=.4)
    s.shot('CU', on='BOYD', dur=3.2, do=[(0, 'BOYD', 'look', 'TOMMY'), (.3, 'BOYD', 'emo', 'HC-MOT-055')])
    s.shot('FS', on=['BOYD', 'KIRK'], lines=[('BOYD', 'You were at our door before the siren had even stopped. Why?', dict(tone='quiet', wait=1.)), ('KIRK', 'There was a report, Mrs. Boyd. About a noise.', dict(tone='quiet', wait=.6))], do=[(0, 'KIRK', 'show'), (0, 'BOYD', 'face', 1), (0, 'BOYD', 'look', 'KIRK'), (0, 'KIRK', 'look', 'BOYD'), (0, 'KIRK', 'emo', 'HC-MOT-060')], post=1.4)
    return s


def s15():
    s = post('S15', 'Somebody called')
    s.who('KIRK', KIRK, 'den-60', 1, 'stand', V['KIRK'], hold=LOG)
    s.tell('The raids that spring killed nearly a thousand people in Belfast. On Larch Street, that night, nobody died. The form wanted to know why.', 'FS', on='KIRK', cam=PUSH, wait=1., post=.8)
    s.shot('MCU', on='KIRK', lines=[('KIRK', 'Reason. Somebody called.', dict(tone='quiet', wait=.9)), ('KIRK', 'Who? Not yet known.', dict(tone='quiet', wait=1.4))], sfx=[(.1, 'HC-SFX-145', -2, 0., 3.)], do=[(0, 'KIRK', 'gesture', 'HC-MOT-031'), ('L0', 'KIRK', 'emo', 'HC-MOT-060'), ('L1', 'KIRK', 'emo', 'HC-MOT-061')], post=1.6)
    return s


def zoo(id, title, animals, look):
    s = Sc(id, title, 'HC-BG-092', look, 'outdoor', bg_opts=dict(giay=False, gio='sang'))
    s.prop('HC-PRP-931', 900, 880, z=-40, depth=.96, animals=animals)
    return s


def s16():
    s = zoo('S16', 'Thirty-three names', 1., 'trung_tinh')
    s.who('NORA', NORA, 640, 1, 'stand', V['NORA'])
    s.place('Belfast Zoo, 19 April 1941')
    s.shot('WS', on='NORA', dx=150, dy=-40, lines=[('NORA', 'Morning, Bruno. Morning, Felix. Morning, Lady.', dict(wait=.8))], do=[(.2, 'NORA', 'move', 1180, dict(dur=5., gait='HC-MOT-017')), (0, 'NORA', 'emo', 'HC-MOT-062')], post=.9)
    s.shot('MS', on='NORA', cam=PUSH, lines=[('KE', 'Four days after the raid, an order came to the zoo. If a bomb broke the cages, dangerous animals could get out.', dict(wait=.4)), ('KE', 'So there was a list. It had thirty-three names on it.', dict(wait=.5))], do=[(0, 'NORA', 'look', (1300, 640)), ('L0+4', 'NORA', 'emo', 'HC-MOT-057')], post=1.)
    s.amb('HC-SFX-112', 0).amb('HC-SFX-114', -10)
    return s


def s16b():
    s = zoo('S161', 'That evening', 0., 'ww1_lan_dem')
    s.who('DUCHESS', DUCHESS, 560, 1, 'stand', None)
    s.who('NORA', NORA, 1180, 1, 'stand', V['NORA'], emo='sad')
    s.shot('WS', on=['DUCHESS', 'NORA'], dy=-40, cam=PULL, dur=6.5, do=[(0, 'NORA', 'look', (1400, 700)), (0, 'DUCHESS', 'look', (1000, 700))])
    s.shot('CU', on='NORA', dur=3.6, do=[(0, 'NORA', 'look', (1400, 760)), (.6, 'NORA', 'emo', 'HC-MOT-055')])
    s.amb(WIND, -10)
    return s


def s16c():
    s = zoo('S162', 'I hear there are letters', 0., 'cq_som_mai')
    s.who('NORA', NORA, 1090, -1, 'stand', V['NORA'], emo='sad')
    s.who('PIKE', PIKE, 830, 1, 'stand', V['PIKE'])
    s.shot('FS', on=['PIKE', 'NORA'], cam=PUSH, lines=[('PIKE', 'Pike. From the Ministry.', dict(wait=.7))], do=[(0, 'PIKE', 'look', 'NORA'), (0, 'NORA', 'look', 'PIKE')])
    s.talk(('PIKE', 'There was no elephant on my list. But I hear that one goes for a walk at night.', dict(emo='calm')),
           ('NORA', 'What elephant?', dict(emo='afraid', wait=.5)),
           ('PIKE', 'I hear there are letters.', dict(emo='firm', wait=.5, hear='afraid', post=1.4)), wide=None, every=9)
    s.amb(WIND, -8)
    return s.cut('letter')


def s17():
    s = post('S17', 'A windy street')
    s.who('KIRK', KIRK, 'den-250', 1, 'formal', V['KIRK'])
    s.who('PIKE', PIKE, 'den+270', -1, 'stand', V['PIKE'])
    s.prop('HC-PRP-104', 'den+20', z=6, so_=9, mo=0.)
    s.shot('WS', on=['KIRK', 'PIKE'], cam=PUSH, dur=2.4)
    s.talk(('PIKE', 'Nine letters, Mr. Kirk. And nine times you wrote that it was the wind.', dict(emo='firm')),
           ('KIRK', "It's a windy street.", dict(emo='firm', wait=.5)),
           ('PIKE', 'How heavy was this wind?', dict(emo='doubt', wait=.4)),
           ('KIRK', "I didn't weigh it.", dict(emo='worried', wait=.7)),
           ('PIKE', 'You were not curious?', dict(emo='doubt', wait=.3)),
           ('KIRK', "I'm a warden, Mr. Pike. I am only curious about lamps.", dict(emo='firm', wait=.4)),
           ('PIKE', 'I shall see it for myself. Tomorrow, at three. And I shall see who wrote these.', dict(emo='firm', wait=.4, post=1.)), wide=None, every=9)
    return s


def s18():
    s = Sc('S18', "Tommy's homework", 'HC-BG-031', 'ww1_van_phong', 'room', bg_opts=dict(den=True, meo=True, hoc=True))
    s.who('AGNEW', AGNEW, 'chan+90', -1, 'stand', V['AGNEW'])
    s.who('KIRK', KIRK, 'ban-40', 1, 'stand', V['KIRK'])
    s.who('TOMMY', TOMMY, 'bep-330', 1, 'HC-MOT-012', V['TOMMY'])
    s.prop(STOOL, 308, z=-6, cao=50, w=84)
    s.tell('The Boyds were staying with Mrs. Agnew now. Mr. Kirk came to ask her about the handwriting. He did not get that far.', 'WS', on=['TOMMY', 'KIRK', 'AGNEW'], cam=PUSH, do=[(0, 'KIRK', 'look', 'AGNEW'), ('L0e-2', 'KIRK', 'look', (1160, 760)), ('L0e-1', 'KIRK', 'emo', 'HC-MOT-061')], post=.5)
    s.shot('MCU', on='KIRK', lines=[('KIRK', "My dad's ship makes a very loud nosie.", dict(tone='quiet', wait=1.8))], do=[(0, 'KIRK', 'look', (1160, 760)), (.4, 'KIRK', 'emo', 'HC-MOT-059')], sfx=[(.2, 'HC-SFX-124', -2)], post=1.6)
    note(s, ['My Dad. By Tommy Boyd.', "My dad's ship makes", 'a very loud NOSIE.'], 'S1+.1', 'S2', 92, speed=34.)
    s.shot('MS', on='TOMMY', dur=2.8, do=[])
    return s


def flash(id, title, canh, look=None):
    s = step(id, title, canh=canh)
    if look:
        s.d['look'] = look
    return s


def s18b():
    s = flash('S181', 'Every night', 'dem')
    s.shot('WS', on='TOMMY', dx=-170, dur=2.8, do=[(0, 'TOMMY', 'look', (500, 700))], sfx=[(.2, SQUEAK, -8, -.8, 2.4)])
    s.shot('MCU', on='TOMMY', dur=2.6, do=[(0, 'TOMMY', 'look', (500, 700)), (.7, 'TOMMY', 'emo', 'HC-MOT-052')], sfx=[(.0, SQUEAK, -3, -.5, 2.4)])
    return s


def s18c():
    s = Sc('S182', 'How to order a man with a lamp', 'HC-BG-031', 'ww1_van_phong', 'room', bg_opts=dict(den=True, meo=True, hoc=True))
    s.who('AGNEW', AGNEW, 'chan+90', -1, 'stand', V['AGNEW'])
    s.who('KIRK', KIRK, 'ban+10', 1, 'stand', V['KIRK'], emo='sad')
    s.who('TOMMY', TOMMY, 'bep-330', 1, 'HC-MOT-012', V['TOMMY'])
    s.prop(STOOL, 308, z=-6, cao=50, w=84)
    s.talk(('AGNEW', 'Nine letters, and you only know it now?', dict(tone='quiet', emo='doubt', wait=.4)),
           ('KIRK', 'You knew?', dict(tone='quiet', emo='surprised', wait=.3)),
           ('AGNEW', 'Who do you think sold him the stamps? He paid with his lunch money.', dict(tone='quiet', emo='firm', wait=.4, hear='sad', post=.9)),
           ('AGNEW', 'His father is at sea. His mother works all night. How does a boy get a grown man with a lamp to walk past his door?', dict(tone='quiet', emo='tender', wait=.4)),
           ('KIRK', 'He sends a report.', dict(tone='quiet', emo='sad', wait=1.2, post=1.2)),
           ('AGNEW', 'The first letter was about the elephant. The other eight were about you.', dict(tone='quiet', emo='tender', wait=.5, hear='tears', post=3.)), wide=None, every=20)
    s.amb(ROOM, 0).amb('HC-SFX-131', -12)
    s.music('HC-MUS-069', -5, t0='S3', fade_in=2.5)
    return s


def garage(id, title):
    s = Sc(id, title, 'HC-BG-088', 'trung_tinh', 'room', bg_opts=dict(ngua_=False, dot=False))
    return s.amb(ROOM, -2)


def s19():
    s = garage('S19', 'Out of tune')
    s.prop('HC-PRP-930', 1130, 900, z=-6, scale=.94, t1='S6+.2')
    s.prop('HC-PRP-930', 1130, 900, z=-6, scale=.94, t0='S6+.2', t1='S7+.6', trunk=1.)
    s.prop('HC-PRP-930', 1130, 900, z=-6, scale=.94, t0='S7+.6')
    s.who('PIKE', PIKE, 600, 1, 'stand', V['PIKE'])
    s.who('NORA', NORA, 860, -1, 'stand', V['NORA'])
    s.who('AGNEW', AGNEW, 1560, -1, 'HC-MOT-169', V['AGNEW'])
    s.prop('HC-PRP-006', 1560, z=-8)
    s.who('KIRK', KIRK, 400, 1, 'stand', V['KIRK'])
    s.crowd(STREET, 5, 1660, 1960, 868, 900, ['HC-MOT-010', 'HC-MOT-016'], faces=-1, seed=19, dim=.12, look='PIKE', s0=.92, s1=1.)
    s.place("Miss Quinn's garage, three o'clock")
    s.tell('At three, the whole street was having tea in the garage, around something very large.', 'WS', on=['KIRK', 'PIKE', 'NORA', 'AGNEW'], cam=PUSH, wait=1., sfx=[(.3, 'HC-SFX-059', -4), (1.6, 'HC-SFX-032', -8)], post=.6)
    s.talk(('PIKE', 'What is under there?', dict(emo='firm', act='point')),
           ('NORA', 'A piano.', dict(emo='smile', wait=.7, post=.5)), wide=None, over=False)
    s.shot('FS', on=['PIKE', 'NORA'], dx=240, lines=[('PIKE', 'Does it play?', dict(wait=2.2))], sfx=[(.2, BREATH, 3, .3, 4.)], do=[(0, 'PIKE', 'look', (1100, 640)), (0, 'NORA', 'look', (1100, 640))])
    s.shot('MS', on='NORA', lines=[('NORA', "It's out of tune.", dict(wait=.4))], do=[(0, 'NORA', 'look', 'PIKE'), (0, 'NORA', 'emo', 'HC-MOT-057')])
    s.shot('MCU', on='AGNEW', lines=[('AGNEW', "It's the damp. All pianos do that.", dict(wait=.4))], do=[(0, 'AGNEW', 'look', 'PIKE')], post=.4)
    s.shot('MS', on=['PIKE', 'NORA'], dx=60, lines=[('PIKE', 'This piano has toes.', dict(wait=.9)), ('NORA', "It's a very good piano.", dict(wait=.6))], do=[(0, 'PIKE', 'look', (900, 880)), ('L1', 'PIKE', 'look', 'NORA'), (0, 'NORA', 'look', 'PIKE'), ('L0', 'PIKE', 'emo', 'HC-MOT-061')], post=.4)
    s.shot('MS', on=['KIRK', 'PIKE'], lines=[('PIKE', 'My biscuit has gone.', dict(wait=.8)), ('KIRK', 'The wind.', dict(wait=.7))], do=[(0, 'PIKE', 'look', (760, 800)), (0, 'KIRK', 'look', 'PIKE'), ('L0', 'PIKE', 'emo', 'HC-MOT-059')], post=1.2)
    s.music(TUBA, -6, t1='S7', fade_in=1.)
    return s


def s20():
    s = garage('S20', 'I wrote them')
    s.prop('HC-PRP-930', 1190, 890, z=-60, scale=.94)
    s.who('PIKE', PIKE, 560, 1, 'stand', V['PIKE'], hold=LETTER)
    s.who('KIRK', KIRK, 330, 1, 'stand', V['KIRK'])
    s.who('TOMMY', TOMMY, 1240, -1, 'HC-MOT-006', V['TOMMY'], emo='worried')
    s.prop('HC-PRP-006', 1240, z=-8, scale=.74)
    for key, chr, x in (('AGNEW', AGNEW, 1040), ('BOYD', BOYD, 1420), ('BAKER', BAKER, 1620)):
        s.who(key, chr, x, -1, 'HC-MOT-006', V[key])
        s.prop('HC-PRP-006', x, z=-8)
    s.shot('MS', on='PIKE', lines=[('PIKE', 'Nine letters. Will the person who wrote them please stand up? Then we are finished here.', dict(wait=.4))], do=[(0, 'PIKE', 'look', (1240, 700))], post=.6)
    s.shot('CU', on='TOMMY', dur=2.8, do=[(0, 'TOMMY', 'look', 'PIKE'), (.4, 'TOMMY', 'emo', 'HC-MOT-057')])
    up = 'HC-MOT-016'
    s.shot('FS', on=['AGNEW', 'TOMMY', 'BOYD'], lines=[('AGNEW', "I wrote them. I'm old. I hear things.", dict(wait=1.1))], sfx=[(.4, 'HC-SFX-166', 0, -.1, 1.)], do=[(.5, 'AGNEW', 'base', up), (.5, 'AGNEW', 'look', 'PIKE'), ('L0', 'TOMMY', 'look', 'AGNEW'), ('L0', 'TOMMY', 'emo', 'HC-MOT-059')], post=.4)
    s.shot('FS', on=['TOMMY', 'BOYD', 'BAKER'], lines=[('BOYD', "I wrote them. I work nights. I don't sleep.", dict(wait=.9)), ('BAKER', "I wrote them. I'm a baker. I'm always up.", dict(wait=.9))], sfx=[(.2, 'HC-SFX-166', 0, .2, 1.), ('L0e+.2', 'HC-SFX-166', 0, .4, 1.)], do=[(.3, 'BOYD', 'base', up), (.3, 'BOYD', 'look', 'PIKE'), ('L1-.6', 'BAKER', 'base', up), ('L1-.6', 'BAKER', 'look', 'PIKE'), ('L0', 'TOMMY', 'look', 'BOYD')], post=.5)
    s.shot('WS', on=['KIRK', 'PIKE', 'AGNEW', 'TOMMY', 'BOYD', 'BAKER'], cam=PULL, lines=[('PIKE', 'And all of you spell noises in the same way?', dict(wait=.8))], do=[(0, 'PIKE', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='KIRK', lines=[('KIRK', "It's the local school.", dict(wait=.9))], do=[(0, 'KIRK', 'look', 'PIKE'), (0, 'KIRK', 'emo', 'HC-MOT-063')], post=.8)
    s.shot('CU', on='TOMMY', dur=2.6, do=[(0, 'TOMMY', 'look', (400, 640)), (.3, 'TOMMY', 'emo', 'HC-MOT-055')])
    s.music('HC-MUS-070', -6, t0='S2', fade_in=2.)
    return s


def s21():
    s = post('S21', 'One piano')
    s.who('PIKE', PIKE, 'den+170', -1, 'stand', V['PIKE'], hold=LOG, emo='tired')
    s.who('KIRK', KIRK, 'den-130', 1, 'stand', V['KIRK'])
    s.talk(('PIKE', 'One piano.', dict(tone='quiet', emo='tired', act='write', wait=1.4, post=.5)),
           ('PIKE', 'A piano needs somebody to look after it. At night. Whose name do I put?', dict(tone='quiet', wait=.3)),
           ('KIRK', 'Put the whole street.', dict(tone='quiet', emo='tender', wait=.6)),
           ('PIKE', 'And its condition?', dict(tone='quiet', emo='calm', act='write', wait=.5)),
           ('KIRK', 'A little damp.', dict(tone='quiet', emo='calm', wait=.5, post=.8)), wide='FS', every=9)
    s.shot('MCU', on='PIKE', cam=PUSH, lines=[('KE', "Mr. Pike had lost his own house on that same Tuesday. He hadn't told anybody.", dict(wait=.4))], do=[(0, 'PIKE', 'look', (1000, 800)), (0, 'PIKE', 'emo', 'HC-MOT-054')], post=.8)
    s.shot('MS', on=['KIRK', 'PIKE'], lines=[('KIRK', "There's room on the hill, Mr. Pike. Bring a blanket.", dict(tone='quiet', wait=.5))], do=[(0, 'KIRK', 'look', 'PIKE'), ('L0', 'PIKE', 'look', 'KIRK'), ('L0e', 'PIKE', 'emo', 'HC-MOT-062')], post=1.8)
    return s.cut('page')


def s22():
    s = step('S22', 'A letter for Mr. Boyd', canh='do')
    s.d['look'] = 'med_lang_chieu'
    s.d['cast']['TOMMY']['hold'] = LETTER
    s.who('KIRK', BIKE, 'cua-640', 1, 'stand', V['KIRK'])
    s.place('May 1941')
    s.tell('In May, Tommy got a letter. Nobody had signed it.', 'FS', on='TOMMY', cam=PUSH, do=[(0, 'KIRK', 'hide'), (0, 'TOMMY', 'gesture', 'HC-MOT-036')], post=.4)
    s.shot('MCU', on='TOMMY', lines=[('KIRK', 'Dear Mr. Boyd. About the strange nosies. We must check them every evening. The officer will bring bread.', dict(space='narrator', wait=.4))], do=[(0, 'KIRK', 'hide'), (0, 'TOMMY', 'emo', 'HC-MOT-062')], post=.8)
    note(s, ['Dear Mr. Boyd,', 'About the strange NOSIES.', 'We must check them every evening.', 'The officer will bring bread.'], 'S1+.1', 'S2', 78, speed=28.)
    s.shot('MCU', on='TOMMY', dur=2.6, do=[(.2, 'TOMMY', 'drop', 'n'), (0, 'TOMMY', 'look', (500, 700)), (.6, 'TOMMY', 'emo', 'HC-MOT-052')], sfx=[(.1, SQUEAK, -4, -.6, 2.4)])
    s.shot('FS', on=['KIRK', 'TOMMY'], dur=3., do=[(0, 'KIRK', 'show'), (0, 'KIRK', 'move', 'cua-270', dict(dur=2.4)), (0, 'TOMMY', 'look', 'KIRK')], sfx=[(.0, SQUEAK, 0, -.3, 2.4)])
    s.talk(('TOMMY', 'Mr. Kirk? In noises, the I comes before the S.', dict(emo='calm', wait=.5)),
           ('KIRK', 'Does it?', dict(emo='surprised', wait=.6)),
           ('KIRK', 'I went to the local school.', dict(emo='smile', wait=.7, hear='smile', post=1.6)), wide=None, every=9)
    s.music(SOFT, -5, fade_in=2.)
    return s


def s23():
    s = step('S23', 'No conclusion yet', boy='HC-CHR-931', canh='ngay')
    s.who('KIRK', BIKE, 'cua-280', 1, 'stand', V['KIRK'])
    s.who('BOYD', BOYD, 'cua+190', -1, 'stand', V['BOYD'])
    s.place('1943')
    s.tell('He came every evening, that year, and the next year, and the year after that. The elephant grew. They had to make the garage bigger.', 'WS', on=['KIRK', 'TOMMY', 'BOYD'], cam=PUSH, post=.4)
    s.talk(('BOYD', "I'm on days now, Mr. Kirk. You don't have to come any more.", dict(emo='tender', to='KIRK')),
           ('KIRK', "I haven't reached a conclusion yet, Mrs. Boyd.", dict(emo='firm', to='BOYD', wait=.5, hear='smile', post=.6)),
           ('TOMMY', "My dad's written! His ship is all right! And he spells nosies the same as me!", dict(emo='smile', to='KIRK', tone='laugh', wait=.4, post=1.2)), wide=None, over=False)
    s.music('HC-MUS-079', -5)
    return s


def s23b():
    s = step('S231', 'He would get bread', boy='HC-CHR-932', canh='dem')
    s.who('KIRK', KIRK, 'cua-290', 1, 'HC-MOT-006', V['KIRK'])
    s.prop('HC-PRP-006', 'cua-290', z=-6)
    s.place('1944')
    s.talk(('TOMMY', 'Mr. Kirk, did you ever find out who wrote those letters?', dict(tone='quiet', emo='calm', wait=1.)),
           ('KIRK', 'No. The evidence was very badly spelled.', dict(tone='quiet', emo='calm', wait=.7)),
           ('TOMMY', 'Would he get into trouble?', dict(tone='quiet', emo='worried', wait=.6)),
           ('KIRK', 'He would get bread.', dict(tone='quiet', emo='tender', wait=.7, hear='smile', post=1.8)), wide='MS', over=False, every=9)
    s.music(SOFT, -5, fade_in=2.)
    return s.cut('lights')


def s24():
    s = street('S24', 'One elephant', 'sang1945')
    s.who('KIRK', KIRK, 'giua-330', 1, 'stand', V['KIRK'], hold=LETTER)
    s.who('TOMMY', 'HC-CHR-932', 'giua-90', -1, 'stand', V['TOMMY'])
    s.who('DUCHESS', DUCHESS, 'giua+330', -1, 'stand', None, z=-10, scale=1.3)
    s.who('NORA', NORA, 'giua+700', -1, 'stand', V['NORA'])
    s.who('PIKE', PIKE, 'giua+930', -1, 'stand', V['PIKE'])
    s.crowd([AGNEW, BOYD, BAKER, *STREET], 5, 2010, 2200, 866, 900, ['HC-MOT-016', 'HC-MOT-003'], faces=-1, seed=24, dim=.08, emo='HC-MOT-052', s0=.9, s1=1.)
    s.place('May 1945')
    s.tell('In May 1945 they switched the street lights on again. That week, the tenth letter came.', 'WS', on=['KIRK', 'TOMMY', 'DUCHESS', 'NORA'], cam=PUSH, wait=1., post=.4)
    s.shot('MCU', on='KIRK', lines=[('TOMMY', 'There are no more strange noises. But please keep coming.', dict(space='narrator', wait=.8))], do=[(0, 'KIRK', 'gesture', 'HC-MOT-036'), ('L0e', 'KIRK', 'emo', 'HC-MOT-062')], post=1.2)
    note(s, ['There are no more', 'strange NOISES.', 'But please keep coming.'], 'S1+.2', 'S2', 96, speed=44.)
    s.shot('MS', on='KIRK', dx=160, lines=[('KIRK', "Warden's log. Twenty-one hundred hours. Larch Street.", dict(wait=.8)), ('KIRK', 'One elephant.', dict(wait=1.1))], do=[(0, 'KIRK', 'hold', LOG), (0, 'KIRK', 'look', (1000, 600)), ('L1', 'KIRK', 'emo', 'HC-MOT-052')], post=.5)
    s.shot('MS', on=['NORA', 'PIKE'], lines=[('PIKE', 'Good evening, Miss Quinn. How is the piano?', dict(wait=.6)), ('NORA', 'Somebody tuned it.', dict(wait=.6))], do=[(0, 'NORA', 'face', 1), (0, 'NORA', 'look', 'PIKE'), ('L0', 'PIKE', 'gesture', 'HC-MOT-044'), ('L1', 'NORA', 'emo', 'HC-MOT-052')], post=.2)
    s.shot('WS', on=['KIRK', 'TOMMY', 'DUCHESS', 'NORA'], dur=3., sfx=[(.3, TRUMPET, 2, .2)], do=[(.4, 'TOMMY', 'gesture', 'HC-MOT-048'), (.5, 'TOMMY', 'look', 'DUCHESS')])
    s.shot('MS', on=['KIRK', 'TOMMY'], lines=[('KIRK', 'One boy. Some noise.', dict(wait=.5)), ('TOMMY', "You've left something out. One warden.", dict(wait=.6))], do=[(0, 'TOMMY', 'look', 'KIRK'), (0, 'KIRK', 'look', 'TOMMY'), ('L1', 'TOMMY', 'emo', 'HC-MOT-052')], post=.3)
    s.shot('WS', on=['KIRK', 'TOMMY', 'DUCHESS', 'NORA'], dy=-30, cam=CRANE_UP, lines=[('KIRK', "That hasn't been checked.", dict(wait=.9))], do=[(0, 'KIRK', 'look', 'TOMMY'), (1.2, 'KIRK', 'emo', 'HC-MOT-052')], post=7.2)
    s.text('THE END', 'E-5.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5', 'E', y=970, size=46, c='#efe2c8')
    return s


def film():
    return make('WW2-09', 'The Elephant on Larch Street', [f() for f in (s1, s2, s3, s4, s5, s6, s6b, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s16b, s16c, s17, s18, s18b, s18c, s19, s20, s21, s22, s23, s23b, s24)],
                voices=dict(TOMMY=V['TOMMY'], CHIEF=V['CHIEF']), score=[dict(id=TUBA, t0='S24', t1='S24e', gain=0, fade_in=2., fade_out=3.)],
                chapters=[('It was the wind', 'S1'), ('A cold in the garage', 'S3'), ('What counts as a reason', 'S5'), ('The queue for bread', 'S7'), ('The ninth letter', 'S10'), ('Up the hill', 'S11'),
                          ('Belfast Zoo, 19 April 1941', 'S16'), ("Tommy's homework", 'S18'), ('Out of tune', 'S19'), ('May 1945', 'S24')])


THUMB = dict(scene='S24', at=15., text='NO|ELEPHANT|HERE', side='left', zoom=1.5, dx=-430, dy=60, hide=['TOMMY', 'KIRK', 'NORA', 'PIKE'])
SEO = dict(
    title='An Elephant Hid on This Street During the Belfast Blitz',
    alt_titles=['The Elephant on Larch Street | A World War 2 Story', 'Nine Secret Letters and One Elephant: Belfast, 1941'],
    description="""World War 2 story from the Belfast Blitz: in the spring of 1941, an elephant is living in a garage on Larch Street. Everybody knows it. Only one man, the air raid warden, has to write it down.

Night after night he gets another letter without a name about strange noises at number fourteen. Night after night he comes, looks around, and writes in his log that it was the wind. Then the planes arrive, the zoo receives a list, and an inspector asks how heavy that wind was.

The Elephant on Larch Street is an animated short film with a warden who is careful not to turn around, a zoo keeper who cannot lie, a boy with taped glasses who asks a lot of questions, and a very large piano.

The history behind it: during the Belfast Blitz of April and May 1941, nearly a thousand people were killed, and tens of thousands slept in the fields and hills outside the city. On 19 April 1941, thirty-three animals at Belfast Zoo were killed by order, in case bombs opened their cages. And one zoo keeper really did take a young elephant home at night. Larch Street and everybody in this film are invented.

New animated history stories on this channel. Subscribe if you like the small stories inside the big ones.""",
    keywords=['belfast blitz', 'world war 2 story', 'ww2 animation', 'belfast zoo elephant', 'animated history', 'stickman history', 'air raid warden', 'ww2 home front', 'northern ireland history', 'animated short film', 'stick figure film', 'elephant story',
              'true history ww2', 'emotional short film', 'history storytelling'],
    hashtags=['#WW2', '#Belfast', '#AnimatedHistory', '#Stickman'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='What would you have written in the log on Larch Street? And when did you guess who was sending the letters?')
