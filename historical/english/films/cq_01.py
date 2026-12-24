"""Three Thousand Sacks. English film from historical/films/CQ-01.film.txt. Gate, store and carving scenes reuse the staging of the reviewed trial."""
import re

from ...core.registry import asset
from ...trials.blocking import tay
from ...trials.cq_01 import CAN, DAT_TAY, THE_CU, THE_MOI
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

MO, LIU, ZAO, XU, QUAN, DU = (f'HC-CHR-0{n}' for n in range(16, 22))
FOLK = ['HC-CHR-022', 'HC-CHR-025', 'HC-CHR-026', 'HC-CHR-027', 'HC-CHR-030']
LADY, COOK = 'HC-CHR-028', 'HC-CHR-029'
V = dict(MO='EN-02', LIU='EN-27', ZAO='EN-28', XU='EN-06', QUAN='EN-12', DU='EN-09', NAM='EN-08', NU='EN-21', LADY='EN-19')
CARVE, TALLY, GRAIN, DOOR, LAUGH, STEP, HORN, STICK = (f'HC-SFX-{n:03d}' for n in (22, 23, 24, 26, 32, 39, 175, 138))
HOLLOW, NIGHT, CROWD, BIRDS, WIND, WICK, FIRE = (f'HC-SFX-{n:03d}' for n in (27, 28, 31, 41, 118, 141, 131))
QIN, SIEGE, QUEUE, TRUTH, FULL, THEME, LINK = (f'HC-MUS-{n:03d}' for n in (7, 9, 10, 11, 12, 21, 78))
STAND = ('HC-MOT-010', 'HC-MOT-003', 'HC-MOT-001')
SAY = {'Handan': 'Hahn-dahn', 'Zhao': 'Jow', 'Qin': 'Chin', 'Changping': 'Chahng-ping', 'Xu': 'Shoo', 'Quan': 'Chwahn', 'Zao': 'Zow', 'Liu': 'Lew', 'Du': 'Doo', 'Mo': 'Moe', 'Wei': 'Way', 'Chu': 'Choo',
       'Pingyuan': 'Ping-ywen', 'Li Tong': 'Lee Tong'}


def respell(scenes, table):
    """Give the voice a readable spelling of the Chinese names; the text on record keeps the pinyin."""
    pat = re.compile(r'\b(' + '|'.join(sorted(table, key=len, reverse=True)) + r')\b')
    for s in scenes:
        for shot in s.d['shots']:
            for q in shot['lines']:
                old = q.get('say', q['text'])
                new = pat.sub(lambda m: table[m.group(1)], old)
                if new != old:
                    q['say'] = new
    return scenes


@asset('HC-PRP-981', 'Wooden spoon with a notch cut backwards', era='CQ', basis='fiction: plain carved spoon, generic shape', held=True)
def spoon(g, held=True, big=1.):
    """Origin at the grip, bowl towards +x."""
    if big > 2:                                                       # insert shot: the spoon lies in an open palm, against cloth
        g.poly([(-1400, -900), (1400, -900), (1400, 900), (-1400, 900)], '#55604f', outline=False)
        for i in range(9):
            g.curve([(-1400 + i * 330, -900), (-1330 + i * 330, 0), (-1420 + i * 330, 900)], 26, '#465142', .5, 8)
        g.glow(200, -300, 1100, '#ffe2a8', .35)
        with g.at(-40, 120, rot=-6):
            _long_ban_tay(g)
        with g.at(-40, 20, rot=-14):
            _spoon(g, big)
        with g.at(-40, 120, rot=-6):                                      # the thumb closes over the handle
            g.limb([(-250, 40), (-150, -120), (-20, -170)], 104, 74, '#c99464', shade_k=.12)
            g.ellipse(-22, -172, 25, 19, '#e3b78c', outline='#8a5f3e', shade_k=0)
        return
    with g.at(0, 0, rot=-18, scale=big):
        _spoon(g, 1.)


def _spoon(g, k):
    g.limb([(-26 * k, 0), (10 * k, -k), (46 * k, 0)], 7 * k, 6 * k, '#a9794a')
    g.ellipse(60 * k, k, 19 * k, 11 * k, '#b98a56')
    g.ellipse(61 * k, -k, 13 * k, 6.5 * k, '#8a5f38', outline=False)
    g.poly([(-10 * k, -3.6 * k), (-3 * k, -3.6 * k), (-9 * k, 2.2 * k)], '#4e3218', outline=False)
    g.line([(-24 * k, -1.4 * k), (40 * k, -1.8 * k)], 1.4 * k, '#d8ab74', .7)


def _long_ban_tay(g, skin='#c99464', sleeve='#6f6a58'):
    # an open palm from the left, close: four fingers to the right
    g.limb([(-1500, 90), (-700, 60), (-420, 40)], 360, 250, sleeve)
    g.limb([(-470, 40), (-330, 34), (-230, 30)], 196, 230, skin)
    for i, (y, n) in enumerate(((-96, 300), (-22, 350), (52, 330), (120, 262))):
        g.limb([(-60, 20 + y * .8), (n * .55, 30 + y * 1.05), (n, 6 + y * 1.05)], 88, 62, skin, shade_k=.10)
        g.curve([(n * .50, 4 + y * 1.05), (n * .53, 30 + y * 1.05), (n * .50, 54 + y * 1.05)], 4, '#8f6440', .7)
    g.ellipse(-130, 34, 196, 158, skin, shade_k=.10)
    g.ellipse(-60, 34, 150, 130, skin, outline=False, shade_k=0)
    g.curve([(-250, -60), (-120, 0), (-90, 120)], 5, '#8f6440', .7)
    g.curve([(-170, -96), (-20, -40), (60, -52)], 5, '#8f6440', .7)


def gate(id, title, look='cq_som_mai', tally=THE_CU, n=6, seed=3, snow=False, quan=False, nu=True, emo='HC-MOT-060', x1=430, folk=FOLK, liu='cong-330', zao='cong-205', mo='cong+110', opts=None):
    s = Sc(id, title, 'HC-BG-010', look, 'yard', bg_opts={**(dict(tuyet=True) if snow else {}), **(opts or {})})
    if liu:
        s.who('LIU', LIU, liu, 1, 'queue', V['LIU'])
        s.who('ZAO', ZAO, zao, 1, 'queue', V['ZAO'], hold={'n': 'HC-PRP-019'}, z=6)
    if mo:
        s.who('MO', MO, mo, -1, 'formal', V['MO'], emo='worried')
    if nu:
        s.who('NU', 'HC-CHR-023', 'cong-470', 1, 'queue', V['NU'], z=-4)
        s.who('NAM', 'HC-CHR-024', 'cong-630', 1, 'queue', V['NAM'], z=-6)
    if tally:
        s.prop('HC-PRP-013', 'the', 560, z=-20, **tally)
    if n:
        s.crowd(folk, n, -80, x1, 868, 902, list(STAND), faces=1, seed=seed, s0=.94, s1=1.02, dim=.14, emo=emo)
    if snow:
        s.vfx('HC-VFX-003', 0, 0, screen=True, z=70)
    return s


def carving(id, title, xu='ban+440', tally=dict(khia=3, goc=-2.), knife=True, base='write_knee'):
    s = Sc(id, title, 'HC-BG-012', 'cq_dem_vay', 'room')
    hold = {'f': ('HC-PRP-017', tally)} if tally else {}
    if knife:
        hold['n'] = ('HC-PRP-016', dict(goc=78.))
    s.who('MO', MO, 'ban', 1, base, V['MO'], hold=hold)
    if xu:
        s.who('XU', XU, xu, -1, 'formal', V['XU'], emo='tired')
    s.prop('HC-PRP-020', 'ban+140', z=14)
    return s.amb(NIGHT, -3).amb(WICK, -6)


def s1():
    s = gate('S1', 'The number on the gate', 'cq_ngay_gio', THE_MOI, n=7, seed=8)
    s.shot('AT', at=('the', 620, 2.6), cam=PULL, lines=[('KE', 'This number hung on a granary gate, in a city under siege. It told people how much food was left.', dict(wait=.7))], sfx=[(.2, TALLY, 2)], do=[(0, 'MO', 'hide'), ('E', 'MO', 'show')], post=.3)
    s.shot('MCU', on='MO', lines=[('KE', 'It was a lie. This is the boy who told it.', dict(wait=.4))], do=[(0, 'MO', 'look', 'LIU'), ('L0e-.4', 'MO', 'look', (900, 1000))], post=.6)
    s.tell('And every morning, two hundred people got out of bed because of it.', 'WS', on=['LIU', 'MO'], cam=SLIDE, post=.9)
    s.amb(CROWD, -4).amb(WIND, -6)
    s.music(THEME, -3, fade_in=1.)
    return s.cut('doors')


def s2():
    s = Sc('S2', 'Not stars', 'HC-BG-014', 'cq_dem_vay', 'yard')
    s.who('DU', DU, 'lan-150', 1, 'cold', V['DU'])
    s.who('MO', MO, 'lan+130', -1, 'carry', V['MO'], emo='worried')
    s.tell(['Handan, capital of the kingdom of Zhao. The winter of 259 BC.', 'Those are not stars. They are the campfires of the army of Qin.'], 'EWS', on=['DU', 'MO'], cam=CRANE_DOWN, wait=1., post=1.4)
    s.card('THREE THOUSAND SACKS', 'A story from ancient China', 'S0+1.', 'S0+8.', y=250)
    s.talk(('DU', 'You are the grain clerk. East Gate.', dict(wait=.3)),
           ('MO', 'Yes.', dict(tone='quiet')),
           ('DU', 'They say you can count anything.'),
           ('MO', 'It is the only thing I can do.', dict(act='shrug')),
           ('DU', 'Then do me a favour. Do not count those.', dict(do=[('L0+1.', 'DU', 'look', (2000, 700)), ('L0+1.2', 'DU', 'gesture', 'HC-MOT-030')], emo='smile', hear='afraid', post=1.4)), every=20)
    s.amb(NIGHT, -1).amb('HC-SFX-030', -4)
    s.music(SIEGE, -4, t0='S0', t1='S1', fade_in=1.)
    return s.cut('mist')


def s3():
    s = gate('S3', 'The queue', mo='cong+190', n=5)
    s.d['cast']['MO']['hidden'] = True
    s.vfx('HC-VFX-002', 960, 890, z=40)
    s.shot('MS', on=['NAM', 'NU'], dx=-70, lines=[('NAM', 'Why is he so late? Is it finished? Is there nothing left?', dict(wait=.5)), ('NU', 'Yesterday they said it was finished. They say that every day.', dict(wait=.3))],
           do=[(.1, 'NAM', 'gesture', 'HC-MOT-039'), ('L0+.9', 'NU', 'face', -1), ('L0+1.2', 'NU', 'look', 'NAM'), ('L1', 'NU', 'gesture', 'HC-MOT-037')])
    s.shot('MS', on=['LIU', 'ZAO'], lines=[('ZAO', 'Granny Liu, the number on the gate is how much grain. So where is the number for how many people?', dict(wait=.3))],
           do=[(0, 'NU', 'face', 1), (0, 'ZAO', 'look', (1300, 520)), ('L0+.3', 'ZAO', 'gesture', 'HC-MOT-030'), ('L0+2.6', 'ZAO', 'face', -1), ('L0+2.6', 'ZAO', 'look', 'LIU')])
    s.shot('MCU', on='LIU', lines=[('LIU', 'Nobody writes that one down. Turn round and count.', dict(wait=.4))], do=[(0, 'LIU', 'look', 'ZAO'), ('L0', 'LIU', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='ZAO', lines=[('ZAO', 'Two hundred and... They keep moving.', dict(wait=1.2))], do=[(0, 'ZAO', 'look', (400, 700)), (.4, 'ZAO', 'gesture', 'HC-MOT-030'), ('L0e-.6', 'ZAO', 'look', 'LIU')])
    s.shot('MCU', on='LIU', lines=[('LIU', 'Good. That is how you know.', dict(wait=.3))], do=[(0, 'LIU', 'look', 'ZAO')], post=.7)
    s.shot('MLS', on='MO', lines=[('MO', 'Please... one step back. We are opening now.', dict(wait=.8))], do=[(0, 'MO', 'show'), (0, 'MO', 'move', 'cong+60'), ('L0', 'MO', 'gesture', 'HC-MOT-044')], sfx=[(.1, DOOR, -2)], post=.8)
    s.amb(BIRDS, -1).amb(CROWD, -4)
    return s.cut('door')


def s4():
    s = Sc('S4', 'The echo', 'HC-BG-011', 'cq_kho_thoc', 'store')
    s.who('XU', XU, 'bac', 1, 'formal', V['XU'], emo='tired')
    s.who('MO', MO, 'giua+620', -1, 'carry', V['MO'], emo='worried')
    s.prop('HC-PRP-015', 'giua+470', z=-30, scale=.95)
    s.vfx('HC-VFX-001', 1180, 890, z=-30, strength=.45)
    s.shot('WS', on=['XU', 'MO'], dur=5.6, do=[(.3, 'MO', 'move', 'bac+320', dict(dur=4.8)), (1.2, 'XU', 'look', 'MO')], sfx=[(1.0, STEP, 2), (2.2, STEP, 1), (3.4, STEP, 1)])
    s.talk(('XU', 'What do you hear?', dict(wait=.6)),
           ('MO', 'My own feet, Master Xu.', dict(tone='quiet', wait=.5)),
           ('XU', 'I hear three hundred sacks. Last month, there was no echo in here.', dict(act='shake_head', hear='afraid', wait=.6)),
           ('MO', 'Three hundred, for the whole East Gate. That is a month. If nobody is hungry.', dict(post=.5)),
           ('MO', 'They are all looking at that gate, sir. What do I hang on it?', dict(frame='MS', emo='worried')),
           ('XU', 'The order from above says, keep the people calm. It does not say what with.', dict(act='sigh', wait=.8, post=1.3)), wide=None, every=20)
    s.amb(HOLLOW, 1)
    return s.cut('ink')


def s5():
    s = carving('S5', 'One notch too deep')
    s.prop('HC-PRP-013', **CAN, t0='S4', t1='S5', can=[.6, 1.4], sau=1.)
    s.vfx('HC-VFX-009', 'ban+133', 764, z=30, scale=.45, t0=.7, t1='S1')
    s.shot('AT', at=(935, 742, 2.7), cam=PUSH, lines=[('KE', 'You did not write a number on a tally. You cut it, so that a finger could read it in the dark.', dict(wait=.5))],
           do=[(0, 'MO', 'set', dict(fx=.232, fy=.335), dict(fade=.01)), (.3, 'MO', 'gesture', 'HC-MOT-033'), (2.8, 'MO', 'gesture', 'HC-MOT-033')], sfx=[(.7, CARVE, 0), (3., CARVE, 0)])
    s.shot('MS', on=['MO', 'XU'], lines=[('KE', 'Three notches here meant three hundred. A fourth one meant three thousand.', dict(wait=.3))], do=[(0, 'MO', 'look', (1000, 800)), (.5, 'MO', 'gesture', 'HC-MOT-033')], sfx=[(1., CARVE, -3)], post=.6)
    s.shot('MCU', on='MO', lines=[('MO', 'Three hundred and three thousand, sir. It is only one notch.', dict(tone='quiet', wait=.3))], do=[(0, 'MO', 'look', (1000, 800)), ('L0+1.8', 'MO', 'look', 'XU')])
    s.shot('MCU', on='XU', lines=[('XU', 'And one day, what will you pay for it with?', dict(wait=.5))], do=[(0, 'XU', 'look', 'MO')], post=1.2)
    s.shot('AT', at=(960, 540, 1.), dur=2.9, sfx=[(.6, CARVE, -2), (1.36, CARVE, 6), (1.4, TALLY, 1)])
    s.shot('MCU', on='MO', lines=[('MO', 'Too deep. The knife slipped.', dict(tone='quiet', wait=1.1))],
           do=[(-1., 'MO', 'hold', {'f': ('HC-PRP-017', dict(khia=3, sau=1., goc=-2.))}), (-1., 'MO', 'emo', 'HC-MOT-057'), (0, 'MO', 'look', (1010, 770)), ('L0', 'MO', 'look', 'XU')])
    s.shot('MCU', on='XU', lines=[('XU', 'Leave it. It is a big lie. It may as well have a big notch.', dict(wait=.8))], do=[(0, 'XU', 'look', 'MO'), ('L0+.4', 'XU', 'gesture', 'HC-MOT-041')], post=1.2)
    s.quiet('S3e', 'S5+1.')
    return s.into('HC-VFX-023', 1.6)


def s6():
    s = gate('S6', 'Three thousand', 'cq_ngay_gio', THE_MOI, n=5, seed=8, x1=380, mo='cong+90')
    s.shot('AT', at=('the', 630, 2.75), dur=2.4, do=[(0, 'NU', 'hide'), (0, 'MO', 'hide'), ('E', 'MO', 'show'), ('E', 'NU', 'show')], sfx=[(.2, TALLY, 2)])
    s.shot('MS', on=['NAM', 'NU'], dx=-50, lines=[('NU', 'Three thousand! There are still three thousand!', dict(wait=.6))],
           do=[(.1, 'NU', 'look', (1250, 480)), (.15, 'NU', 'base', 'HC-MOT-016', dict(fade=.8)), ('L0', 'NU', 'emo', 'HC-MOT-052'), ('L0', 'NU', 'gesture', 'HC-MOT-030'), ('L0+.6', 'NAM', 'gesture', 'HC-MOT-039'), ('L0+.9', 'NAM', 'emo', 'HC-MOT-052')], sfx=[('L0e', LAUGH, -5)], post=.3)
    s.tell('You could watch it travel. One by one, all the way down the street, their backs straightened.', 'WS', on=['NAM', 'LIU'], cam=SLIDE, wait=.3, do=[(.5, 'NAM', 'base', 'HC-MOT-016', dict(fade=.8)), (1.2, 'LIU', 'look', (1165, 600))], post=.6)
    s.shot('MS', on=['ZAO', 'MO'], lines=[('ZAO', 'Master Mo, how much is three thousand?', dict(wait=.3)), ('MO', 'It is... You could count until spring, and not get to the end.', dict(wait=.6))],
           do=[(0, 'ZAO', 'look', 'MO'), (0, 'MO', 'look', 'ZAO'), ('L1-.2', 'MO', 'gesture', 'HC-MOT-027'), ('L1e-.6', 'MO', 'look', (900, 1000))])
    s.shot('MCU', on='LIU', lines=[('LIU', 'Nicely cut.', dict(wait=.8)), ('LIU', 'The last notch is a little deep.', dict(wait=1.))],
           do=[(0, 'LIU', 'look', (1165, 600)), ('L1', 'LIU', 'set', dict(fw=1., fx=.44, fy=.80, hf='point', lean=4.), dict(dur=2., fade=.45)), ('L1e-.3', 'LIU', 'look', 'MO')])
    s.hush('CU', 'MO', 2.4, emo='afraid', do=[(0, 'MO', 'look', 'LIU'), (1.2, 'MO', 'look', (900, 1000))])
    s.amb(CROWD, -2).amb(BIRDS, -4)
    s.music(QUEUE, -4, t0='S1', t1='S4e', fade_in=.8, fade_out=1.5)
    return s


def s7():
    s = Sc('S7', 'The third bowl', 'HC-BG-017', 'cq_dem_vay', 'hut', bg_opts=dict(mam=False))
    s.who('LIU', LIU, 'chieu-120', 1, 'sit_floor', V['LIU'])
    s.who('ZAO', ZAO, 'chieu+212', -1, 'sit_floor', V['ZAO'])
    s.prop('HC-PRP-022', 'chieu+62', 893, z=30, kieu='mam')
    s.tell('Granny Liu had found the girl in the first month of the siege. Neither of them had anybody else. She laid the table for three.', 'AT', at=(960, 690, 1.65), cam=PUSH, do=[(.5, 'LIU', 'gesture', 'HC-MOT-028')])
    s.shot('AT', at=(905, 765, 2.7), lines=[('ZAO', 'Whose bowl is that? Why is it upside down?', dict(wait=.5))], do=[(0, 'ZAO', 'look', (912, 900)), ('L0', 'ZAO', 'gesture', 'HC-MOT-030'), ('L0e-.7', 'ZAO', 'look', 'LIU'), (0, 'LIU', 'look', 'ZAO'), ('L0e-.3', 'LIU', 'look', (912, 900))], post=.5)
    s.shot('CU', on='LIU', lines=[('LIU', 'My son. We called him Stone, because of his head. He went to Changping.', dict(tone='quiet', wait=.4))], do=[(0, 'LIU', 'emo', 'HC-MOT-054'), (0, 'LIU', 'look', (1100, 1000)), ('L0+1.', 'LIU', 'look', 'ZAO')], post=.8)
    s.shot('MCU', on='ZAO', lines=[('ZAO', 'When is he coming back?', dict(tone='quiet', wait=.3))], do=[(0, 'ZAO', 'look', 'LIU')], post=.5)
    s.shot('AT', at=(900, 770, 2.9), lines=[('LIU', 'He is late. When somebody is late, you turn the bowl over. It keeps the dust out.', dict(wait=1.2)), ('LIU', 'Now eat. And stop talking to the bowl.', dict(wait=.5))], post=1.6,
           do=[(0, 'LIU', 'look', (912, 900)), ('L0+.9', 'LIU', 'look', 'ZAO'), ('L0+1.', 'LIU', 'emo', 'HC-MOT-062'), ('L1', 'LIU', 'gesture', 'HC-MOT-028'), ('L1e', 'ZAO', 'gesture', 'HC-MOT-038'), ('L1e+.5', 'LIU', 'look', (912, 900))])
    s.amb(NIGHT, -4).amb(FIRE, -4)
    return s.cut('mist')


BOY9 = [(-1, 'BOY', 'set', {'kieu': '9'}), (-1, 'BOY', 'set', dict(fw=1., fx=.12, fy=.62, hf='fist', nw=1., nx=.10, ny=.60, hn='fist', neck=14, head=10))]


def s8():
    s = Sc('S8', 'Two hundred and forty', 'HC-BG-015', 'trung_tinh', 'yard')
    s.who('BOY', 'HC-CHR-045', 'hien+60', -1, 'cold', None, emo='sad')
    s.who('DU', DU, 'hien-120', -1, 'tired', V['DU'])
    s.who('LIU', LIU, 'hien-760', 1, 'queue', V['LIU'], hold={'n': 'HC-PRP-018'})
    s.shot('MS', on='BOY', cam=PUSH, do=BOY9 + [(0, 'BOY', 'look', (1300, 1000))], lines=[('KE', 'Changping was a battle, the year before. The histories say Zhao lost four hundred and fifty thousand men.', dict(wait=.7)),
                                                                                   ('KE', 'Two hundred and forty were sent home. The youngest ones. So that somebody could tell the story.', dict(wait=.4)), ('KE', 'This was one of them. He had not said a word.', dict(wait=.5))], post=.7)
    s.shot('FS', on=['LIU', 'DU', 'BOY'], do=[(0, 'LIU', 'move', 'hien-400', dict(dur=2.6)), (.5, 'DU', 'look', 'LIU')], lines=[('DU', 'Do not ask him, Granny Liu. Everybody asks. None of the two hundred and forty can answer.', dict(wait=1.6))])
    s.shot('MCU', on='LIU', over='DU', lines=[('LIU', 'Did I ask? I brought him a bun.', dict(wait=.3))], do=[(0, 'LIU', 'look', 'DU')])
    s.shot('MCU', on='DU', lines=[('DU', 'He is holding something. He will not open that hand for anyone. He has no hand free for a bun.', dict(wait=.3))], do=[(0, 'DU', 'look', 'LIU'), ('L0+.4', 'DU', 'look', 'BOY'), ('L0e-1.', 'DU', 'look', 'LIU')])
    s.hush('CU', 'BOY', 2.2, do=[(0, 'BOY', 'look', (1300, 1000))])
    s.shot('MCU', on='LIU', lines=[('LIU', 'Then I will bring one tomorrow. A bun is not in a hurry.', dict(wait=.4))], do=[(0, 'LIU', 'look', 'BOY'), ('L0', 'LIU', 'emo', 'HC-MOT-062')], post=1.2)
    s.amb('HC-SFX-029', -5).amb(WIND, -4)
    return s


def s9():
    s = gate('S9', 'A light hand', 'cq_som_mai', THE_MOI, n=5, seed=21, nu=False, liu='cong-190', zao='cong-330', mo='cong+130', x1=600, opts=dict(mo=True))
    s.prop('HC-PRP-014', 'cong-30', z=10, day=.9)
    s.tell('Half a measure each. Mo learned to make it look like more. A lighter hand. A softer scrape. A little chaff.', 'MLS', on=['LIU', 'MO'], cam=PUSH, do=[(0, 'MO', 'look', (1240, 900)), (.4, 'MO', 'gesture', 'HC-MOT-049'), (3.4, 'MO', 'gesture', 'HC-MOT-049')], sfx=[(.8, GRAIN, 0), (3.8, 'HC-SFX-025', 0)])
    s.talk(('LIU', 'The grain smells good this year.', dict(wait=.4, do=[(0, 'LIU', 'look', (1240, 880))])),
           ('MO', 'It is... it is last year\'s, Granny Liu.', dict(wait=.4)),
           ('LIU', 'Then it is not the grain. It is the hand. You have a light hand. Grain grows in it.', dict(emo='smile', hear='afraid', post=1.3)), wide=None)
    s.amb(CROWD, -5).amb(BIRDS, -3)
    return s


def s10():
    s = Sc('S10', 'The layer on top', 'HC-BG-011', 'cq_kho_thoc', 'store', bg_opts=dict(bao=1, hang=0))
    s.who('XU', XU, 'giua-330', 1, 'formal', V['XU'])
    s.who('DU', DU, 'giua+20', -1, 'tired', V['DU'])
    s.who('MO', MO, 'giua+420', -1, 'formal', V['MO'], emo='afraid')
    s.who('OLD', 'HC-CHR-027', 'giua+190', -1, 'tired', None, z=-6)
    s.tell('One noon, the men from the wall came to see for themselves. Two neat rows of sacks were waiting for them. Millet on the top. Sand underneath.', 'WS', on=['XU', 'DU', 'MO'], cam=SLIDE, wait=.8)
    s.talk(('DU', 'On the wall they say this place is empty. Give us one look, and we sleep better.', dict(to='XU', wait=.3)),
           ('XU', 'Look all you like. But no digging. If you dig, I must write a tally. If I write a tally, we are all here until supper.', dict(to='DU')), wide='MS')
    s.shot('MCU', on='DU', lines=[('DU', 'Ha! If I had this much, I would sleep in here.', dict(wait=.8))], do=[(0, 'DU', 'face', 1), (0, 'DU', 'look', (1900, 650)), ('L0', 'DU', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='MO', lines=[('MO', 'I would not. There are... a lot of rats.', dict(wait=.8))], do=[(0, 'MO', 'look', 'DU'), ('L0+1.', 'MO', 'look', (900, 1000))], sfx=[(.3, 'HC-SFX-060', 0)], post=.4)
    s.shot('MS', on=['DU', 'MO'], lines=[('DU', 'With all this? Fat ones, then.', dict(wait=.4))], do=[(0, 'DU', 'look', 'MO'), ('L0e', 'DU', 'gesture', 'HC-MOT-038')], post=1.2)
    s.amb(HOLLOW, -2)
    return s.cut('ink')


def s11():
    s = carving('S11', 'How to divide a lie', tally=dict(khia=2, goc=-2.), knife=False)
    s.shot('MS', on=['MO', 'XU'], lines=[('MO', 'A lie has to be divided properly, sir. Forty sacks fewer today. Thirty eight tomorrow. If it is too neat, they will smell it.', dict(wait=.6)), ('XU', 'You are getting good at this. I am sorry to see it.', dict(wait=.4))],
           do=[(0, 'MO', 'look', (980, 800)), (0, 'XU', 'look', (980, 800)), ('L0+1.7', 'MO', 'gesture', 'HC-MOT-046'), ('L1-.3', 'XU', 'look', 'MO'), ('L1+.2', 'MO', 'look', 'XU')])
    s.shot('MCU', on='XU', lines=[('XU', 'And the real number?', dict(wait=.5))], do=[(0, 'XU', 'look', 'MO')])
    s.shot('MCU', on='MO', lines=[('MO', 'That is the strange part. By the real number, we ran out ten days ago.', dict(tone='quiet', wait=.5))], do=[(0, 'MO', 'emo', 'HC-MOT-061'), ('L0', 'MO', 'look', 'XU'), ('L0+1.4', 'MO', 'gesture', 'HC-MOT-037')])
    s.shot('MCU', on='XU', lines=[('XU', 'You handed out grain this morning.', dict(wait=.4)), ('MO', 'I know, sir. I was there.', dict(wait=.3))], do=[(0, 'XU', 'look', 'MO')])
    s.shot('MCU', on='XU', lines=[('XU', 'Then perhaps the rats are bringing it in.', dict(wait=1.3))], do=[(0, 'XU', 'emo', 'HC-MOT-061'), ('L0e', 'XU', 'emo', 'HC-MOT-052'), (.1, 'XU', 'gesture', 'HC-MOT-039'), ('L0e-.3', 'XU', 'look', 'MO')], post=1.5)
    s.music('HC-MUS-008', -5, fade_in=1.5)
    return s


def s12():
    s = Sc('S12', 'Better than a drum', 'HC-BG-013', 'med_lang_chieu', 'yard', bg_opts=dict(den=False, tuyet=False, mo=0.))
    s.who('ZAO', ZAO, 'cua+180', 1, 'stand', V['ZAO'], hold={'n': 'HC-PRP-019'})
    s.who('MO', MO, 'cua-420', 1, 'carry', V['MO'], emo='worried')
    tap = [(q, 'ZAO', 'gesture', 'HC-MOT-046') for q in (.3, 1.7)]
    s.shot('MS', on='ZAO', dur=3.4, dx=60, do=tap, sfx=[(.6, STICK, -2), (1.1, STICK, -2), (2., STICK, 0), (2.5, STICK, 0)])
    s.shot('FS', on=['MO', 'ZAO'], lines=[('ZAO', 'Your granary sounds better than a drum, Master Mo.', dict(wait=1.2))], do=[(0, 'MO', 'move', 'cua-90', dict(gait='HC-MOT-021')), (1., 'ZAO', 'face', -1), (1., 'ZAO', 'look', 'MO')])
    s.talk(('MO', 'Do not tap it. If you tap it... the grain gets a fright.', dict(tone='quiet', act='hush')),
           ('ZAO', 'Does it? Where is it? I will say sorry.', dict(emo='worried')),
           ('MO', 'It is asleep. You can say it quietly.', dict(emo='tender')),
           ('ZAO', 'Sorry, grain.', dict(tone='whisper', wait=.8, do=[(0, 'ZAO', 'face', 1), (0, 'ZAO', 'look', (1600, 700))])), wide=None, every=20)
    s.shot('AT', at=('cua+150', 700, 1.9), lines=[('KE', 'Her stick had found something else. Low down in the wall, there was a crack just wide enough for a hand.', dict(wait=.6))], cam=PUSH, do=[(0, 'ZAO', 'base', 'HC-MOT-007'), (0, 'ZAO', 'look', (1560, 850)), (0, 'MO', 'look', (900, 700))], post=1.)
    s.amb(WIND, -4).amb(CROWD, -10)
    return s


def s13():
    s = Sc('S13', 'Good at counting', 'HC-BG-016', 'cq_dem_vay', 'yard', bg_opts=dict(lua=False, hoi=False))
    s.who('LIU', LIU, 'hang-60', 1, 'squat', V['LIU'], emo='firm')
    s.who('ZAO', ZAO, 'hang+170', -1, 'squat', V['ZAO'], emo='afraid')
    s.crowd(FOLK + ['HC-CHR-023'], 7, 1450, 2120, 872, 905, ['HC-MOT-007', 'HC-MOT-009'], faces=-1, seed=12, dim=.25, emo='HC-MOT-057')
    s.vfx('HC-VFX-016', 1200, 60, z=60, hits=[.8, 3.6, 7.4], h=830, t1='S1')
    s.tell('Some nights, the noise came over the wall. There was nothing to see. You sat under a roof and you waited for it to stop.', 'WS', on=['LIU', 'ZAO'], wait=1.4, sfx=[(.8, 'HC-SFX-054', 4), (3.6, 'HC-SFX-054', 3), (7.4, 'HC-SFX-054', 4)])
    s.talk(('ZAO', 'Granny, when will they stop?', dict(tone='quiet')),
           ('LIU', 'Count for me. If you get to a hundred and it has not stopped, start again.', dict(act='tap')),
           ('ZAO', 'And if it still has not stopped?', dict(emo='worried')),
           ('LIU', 'Then you will be very good at counting.', dict(emo='tender', post=.8)), wide='MCU')
    s.shot('MS', on=['LIU', 'ZAO'], lines=[('ZAO', 'One. Two. Three. Four.', dict(tone='quiet', wait=.8))], do=[(.3, 'LIU', 'gesture', 'HC-MOT-046'), (1.8, 'LIU', 'gesture', 'HC-MOT-046'), (3.2, 'LIU', 'gesture', 'HC-MOT-046')], sfx=[(.6, STICK, -8), (1.4, STICK, -8), (2.2, STICK, -8), (3., STICK, -8)], post=1.6)
    s.amb(NIGHT, -2)
    s.music(SIEGE, -5, fade_in=2.)
    return s.cut('ink')


def s14():
    s = Sc('S14', 'The wagons', 'HC-BG-011', 'cq_dem_vay', 'store', bg_opts=dict(dem=True, hang=2))
    s.who('XU', XU, 'giua-160', 1, 'formal', V['XU'], emo='tired')
    s.who('MO', MO, 'giua+190', -1, 'formal', V['MO'])
    s.prop('HC-PRP-018', 'giua+20', z=20, kieu='thung', thoc=.4, roi=[1.], cao=60.)
    s.prop('HC-PRP-020', 'giua-420', z=-10)
    s.prop('HC-WPN-112', 960, 712, z=-60, scale=1.1, t0='S3', t1='S4')
    s.shot('MLS', on=['XU', 'MO'], lines=[('MO', 'Sir, that is your own rice. That is your family\'s share.', dict(wait=1.8))], do=[(.2, 'XU', 'gesture', 'HC-MOT-028'), (0, 'XU', 'look', (1060, 850)), (0, 'MO', 'look', (1060, 850)), ('L0', 'MO', 'look', 'XU')], sfx=[(1.1, GRAIN, 0)], post=.8)
    s.shot('MCU', on='XU', lines=[('XU', 'Two years ago I signed a tally for a supply train. To Changping. The tally said, full.', dict(wait=.6))], do=[(0, 'XU', 'look', (1500, 700))], post=.4)
    s.shot('MCU', on='MO', over='XU', lines=[('MO', 'And the wagons?', dict(tone='quiet', wait=.4))], do=[(0, 'MO', 'look', 'XU')])
    s.shot('WS', on=['XU', 'MO'], lines=[('XU', 'They never arrived. I do not know where they are. I know where the tally is.', dict(wait=.6))], do=[(0, 'XU', 'look', (1000, 640))], sfx=[(.2, 'HC-SFX-168', -4)], post=.6)
    s.shot('CU', on='XU', lines=[('XU', 'Forty six days, those boys had nothing to eat. You cannot eat a tally, Mo.', dict(tone='quiet', wait=.6))], do=[('L0', 'XU', 'emo', 'HC-MOT-054'), ('L0e-1.2', 'XU', 'look', 'MO'), ('L0', 'MO', 'emo', 'HC-MOT-054')], post=2.)
    s.amb(HOLLOW, -2).amb(NIGHT, -8)
    return s


def s15():
    s = gate('S15', 'Is a clerk a post?', 'cq_som_mai', THE_MOI, n=0, nu=False, liu=None, mo='cong+40')
    s.d['cast']['MO']['base'] = 'HC-MOT-009'
    s.who('LIU', LIU, 'cong-230', 1, 'kneel', V['LIU'])
    s.vfx('HC-VFX-002', 960, 890, z=40)
    s.tell('One morning she found him on the step. He had not been eating. It was in the number, too, if you knew where to look.', 'MLS', on=['LIU', 'MO'], cam=PUSH, do=[(0, 'MO', 'set', dict(neck=22, head=14), dict(dur=5.5)), (1.5, 'LIU', 'gesture', 'HC-MOT-028')], sfx=[(2.2, 'HC-SFX-033', -4)])
    s.talk(('MO', 'I cannot eat the people\'s share.', dict(tone='quiet', act='shake_head')),
           ('LIU', 'And what is a clerk? Is he not a person? Is he a post?', dict(emo='firm')),
           ('MO', 'Have you eaten?', dict(tone='quiet')),
           ('LIU', 'I have eaten.', dict(wait=.9, do=[('L0', 'LIU', 'look', (1300, 1000)), ('L0e+.2', 'LIU', 'look', 'MO')], post=.6)),
           ('LIU', 'You cut your notches backwards. My husband did that. The whole timber yard laughed at him for thirty years.', dict(emo='smile', frame='MS', do=[('L0', 'LIU', 'gesture', 'HC-MOT-030')])),
           ('LIU', 'He said, cut it backwards, and it does not slip in the hand.', dict(emo='tender', hear='smile', post=1.4)), wide=None, every=20)
    s.amb(BIRDS, -1)
    s.music(THEME, -5, t0='S1', fade_in=2.)
    return s.cut('curtain')


def s16():
    s = Sc('S16', 'The end of the queue', 'HC-BG-016', 'cq_ngay_gio', 'yard')
    s.who('LIU', LIU, 'hang-90', 1, 'queue', V['LIU'], hold={'n': 'HC-PRP-018'})
    s.who('QUAN', QUAN, 'hang+200', -1, 'cold', V['QUAN'], emo='angry')
    s.who('DU', DU, 'hang+480', -1, 'tired', V['DU'])
    s.who('LADY', LADY, 2300, -1, 'carry', V['LADY'], hidden=True)
    s.who('COOK', COOK, 'noi', 1, 'stand', None, z=-6)
    s.tell('Handan had rich houses too. All winter, there was flute music behind their walls. Then one day the music stopped, and the gates opened.', 'WS', on=['LIU', 'QUAN', 'DU'], cam=SLIDE, wait=.8)
    s.talk(('QUAN', 'Yesterday they were playing the flute in there. Today they are cooking for us. Why?', dict(to='LIU')),
           ('LIU', 'Do you want the reason, Quan, or do you want the soup?', dict(to='QUAN', emo='smile')),
           ('QUAN', 'Both. Who talked them into it?', dict(emo='doubt', to='DU')),
           ('DU', 'The innkeeper\'s son. Li Tong. He told Lord Pingyuan to his face: people are splitting firewood for weapons, and your ladies wear silk.', dict(to='QUAN')),
           ('DU', 'And his lordship listened. I would not have believed it either.', dict(to='QUAN', act='shrug')), wide='MS', every=20)
    s.shot('FS', on=['QUAN', 'DU', 'LADY'], do=[(0, 'LADY', 'show'), (0, 'LADY', 'move', 'hang+700', dict(dur=2.2)), (1., 'DU', 'face', 1), (1., 'DU', 'look', 'LADY'), (1., 'QUAN', 'face', 1), (1., 'QUAN', 'look', 'LADY')], lines=[('LADY', 'Excuse me. Where does one stand?', dict(wait=2.3))], dx=60)
    s.shot('MCU', on='LIU', lines=[('LIU', 'At the end, dear. Everybody starts at the end.', dict(wait=.5))], do=[(0, 'LIU', 'look', 'LADY'), ('L0', 'LIU', 'emo', 'HC-MOT-052')], post=1.2)
    s.amb(CROWD, -4).amb('HC-SFX-128', -6)
    return s


def s17():
    s = gate('S17', 'Empty', 'cq_ngay_gio', THE_MOI, n=5, seed=9, snow=True, liu='cong-360', zao='cong-500', mo='cong+225', nu=False, x1=540)
    s.who('QUAN', QUAN, 'cong-215', 1, 'cold', V['QUAN'], z=12, emo='angry')
    s.shot('MLS', on='QUAN', lead=0., dx=-60, lines=[('QUAN', 'This place is empty! I sleep against that wall. I can hear it!', dict(tone='shout', wait=.4))],
           do=[(0, 'QUAN', 'base', 'HC-MOT-016'), (.1, 'QUAN', 'move', 'cong-70'), ('L0+.3', 'QUAN', 'gesture', 'HC-MOT-030'), ('L0+2.1', 'QUAN', 'face', -1), ('L0+2.1', 'QUAN', 'look', 'LIU')])
    s.shot('MCU', on='QUAN', dx=80, lines=[('QUAN', 'Three thousand? This boy has made fools of the whole street!', dict(tone='shout'))], do=[(0, 'QUAN', 'face', 1), (0, 'QUAN', 'look', 'MO'), ('L0', 'QUAN', 'gesture', 'HC-MOT-030')], post=.2)
    s.shot('WS', on=['LIU', 'MO'], dur=4.6, do=[(0, 'MO', 'emo', 'HC-MOT-057'), (.2, 'MO', 'gesture', 'HC-MOT-048'), (1., 'ZAO', 'look', 'LIU'), (2.2, 'LIU', 'gesture', 'HC-MOT-039'), (2.8, 'MO', 'look', (900, 1000))])
    s.shot('MCU', on='LIU', dx=200, lines=[('LIU', 'Empty, is it? Then why do you get up at dawn every day to stand in front of it? Do you like the view?', dict(wait=.4))], do=[(0, 'QUAN', 'face', -1), (0, 'LIU', 'look', 'QUAN'), ('L0+2.4', 'LIU', 'gesture', 'HC-MOT-027')], post=.5)
    s.shot('MCU', on='QUAN', dx=60, lines=[('QUAN', 'I... I stand here to keep warm.', dict(tone='quiet', wait=.8))], do=[(0, 'QUAN', 'look', (900, 1000)), (0, 'QUAN', 'base', 'HC-MOT-011'), (0, 'QUAN', 'set', dict(shrug=.75, bend=9., head=6.), dict(dur=30., fade=.4)), ('L0', 'QUAN', 'emo', 'HC-MOT-056'), ('L0+1.', 'QUAN', 'look', 'LIU')])
    s.shot('MS', on=['LIU', 'QUAN'], dx=60, lines=[('LIU', 'So do we all. Move up, then. Leave some warm for the others.', dict(wait=.5))],
           do=[('L0+1.', 'LIU', 'gesture', 'HC-MOT-028'), ('L0e-.6', 'QUAN', 'move', 'cong-160'), ('L0e+.5', 'QUAN', 'face', 1)], sfx=[('L0e+.2', LAUGH, -2)], post=1.8)
    s.shot('CU', on='MO', lines=[('KE', 'The clerk did not laugh. He was wondering why she had helped him.', dict(wait=.5))], do=[(0, 'MO', 'look', 'LIU'), (0, 'MO', 'emo', 'HC-MOT-061')], post=.9)
    s.amb(CROWD, -3, t1='S2').amb(WIND, -5)
    s.quiet('S2', 'S3')
    return s.into('HC-VFX-029', 1.8)


def s18():
    s = Sc('S18', 'The last handful', 'HC-BG-011', 'cq_dem_vay', 'store', bg_opts=dict(dem=True, hang=0))
    s.who('XU', XU, 'giua-190', 1, 'formal', V['XU'], emo='tired')
    s.who('MO', MO, 'giua+110', -1, 'formal', V['MO'], emo='sad')
    s.prop('HC-PRP-014', 'giua+330', z=-6, day=.04)
    s.prop('HC-PRP-020', 'giua-430', z=-10)
    s.tell('In the third winter, there was nothing left to divide. They swept the floor, and got one handful.', 'WS', on=['XU', 'MO'], cam=PULL, do=[(0, 'MO', 'face', 1), (.3, 'MO', 'gesture', 'HC-MOT-165')], sfx=[(.6, 'HC-SFX-133', 0)], post=.6)
    s.talk(('XU', 'Tomorrow you tell them the truth, or you leave. This pass will get you through the west gate.', dict(act='give', do=[(0, 'MO', 'face', -1), (0, 'XU', 'hold', {'f': ('HC-PRP-017', dict(khia=0))})])),
           ('MO', 'And you, sir? Where will you go?', dict(tone='quiet')),
           ('XU', 'I am old. I will stay here and be shouted at.', dict(emo='fading_smile', wait=.5)),
           ('MO', 'If they are going to shout, sir, they should shout at the right man.', dict(emo='firm', wait=.9, hear='tender', post=1.6)), wide='MS', every=20)
    s.amb(HOLLOW, 0)
    s.music('HC-MUS-075', -5, fade_in=2.)
    return s


def s19():
    s = carving('S19', 'A blank tally', xu=None, tally=dict(khia=0, goc=-2.))
    s.shot('AT', at=(935, 742, 2.5), lines=[('KE', 'He tried to cut the true number. He cut a notch, and scraped it off. He cut it again, and scraped it off again.', dict(wait=.6))],
           do=[(0, 'MO', 'set', dict(fx=.232, fy=.335), dict(fade=.01)), (.3, 'MO', 'gesture', 'HC-MOT-033'), (2.9, 'MO', 'gesture', 'HC-MOT-034'), (5., 'MO', 'gesture', 'HC-MOT-033')], sfx=[(.7, CARVE, 0), (3., CARVE, -4), (5.3, CARVE, -8)])
    s.shot('MCU', on='MO', lines=[('MO', 'Nothing. How do you cut nothing?', dict(tone='quiet', wait=.8))], do=[(0, 'MO', 'look', (1010, 770)), (0, 'MO', 'emo', 'HC-MOT-054')], post=.9)
    s.shot('CU', on='MO', cam=PUSH, lines=[('MO', 'A little deep, she said. The first day.', dict(tone='quiet', wait=.8)), ('MO', 'No. She cannot have...', dict(tone='quiet', wait=1.))], do=[(0, 'MO', 'look', (1010, 770)), ('L0', 'MO', 'emo', 'HC-MOT-061'), ('L0', 'MO', 'look', (1300, 500))], post=1.8)
    return s.cut('snow')


def s20():
    s = gate('S20', 'The longest queue', 'cq_som_mai', None, n=9, seed=15, snow=True, nu=False, zao='cong-470', mo='cong+190', x1=640, emo='HC-MOT-062', opts=dict(the=False))
    s.tell('It snowed that night. In the morning, the queue was longer than it had ever been. And everybody was holding something inside their coat.', 'WS', on=['LIU', 'ZAO'], cam=SLIDE, wait=.8, do=[(0, 'MO', 'hide'), (0, 'LIU', 'set', dict(nw=1., nx=.10, ny=.60, hn='fist'), dict(dur=9.))], post=.5)
    s.shot('FS', on=['LIU', 'MO'], dur=4.6, do=[(0, 'MO', 'show'), (0, 'MO', 'hold', {'n': ('HC-PRP-017', THE_MOI)}), (.2, 'MO', 'move', 'cong+30', dict(dur=1.6)), (2.1, 'MO', 'base', 'HC-MOT-008', dict(fade=.9))], sfx=[(.1, DOOR, -3), (2.5, TALLY, -2)])
    s.shot('MLS', on=['MO', 'LIU'], lines=[('MO', 'It is gone. The grain is all gone.', dict(tone='sad', wait=.8))], post=.6)
    s.shot('MCU', on='MO', lines=[('MO', 'The numbers on the gate, I made them up. Three thousand was never true. Not for one day.', dict(tone='sad', wait=.4)), ('MO', 'Shout at me. Not at Master Xu.', dict(tone='quiet', wait=.8))],
           do=[(0, 'MO', 'look', (900, 950)), ('L0e-.5', 'MO', 'emo', 'HC-MOT-055'), ('L1e+.1', 'MO', 'set', dict(neck=16, head=9, shrug=.55), dict(dur=6., fade=.7))], post=.8)
    s.hush('WS', ['LIU', 'MO'], 6.5)
    s.amb('HC-SFX-029', -8, t1='S4')
    s.quiet('S4', 'S4e')
    return s


def s21():
    s = gate('S21', 'Since when', 'cq_som_mai', None, n=5, seed=15, snow=True, zao='cong-205', mo='cong+40', x1=330, emo='HC-MOT-062', opts=dict(the=False))
    s.d['cast']['MO'].update(base='HC-MOT-008', hold={'n': ('HC-PRP-017', THE_MOI)}, emo='HC-MOT-055')
    s.who('QUAN', QUAN, 'cong-560', 1, 'cold', V['QUAN'], z=10, hidden=True)
    s.d['cast']['ZAO']['x'] = 'cong-330'
    s.shot('MS', on=['LIU', 'MO'], lines=[('LIU', 'We know, child.', dict(wait=2.6, tone='quiet')), ('LIU', 'We have known since the first day. The last notch was a little deep.', dict(wait=.8))],
           do=[(0, 'NU', 'hide'), (0, 'LIU', 'move', 'cong-126', dict(dur=1.75)), (1.8, 'LIU', 'base', 'HC-MOT-008', dict(fade=1.2)), ('L0+.3', 'LIU', 'set', dict(DAT_TAY), dict(fade=.6)), ('L0+.6', 'MO', 'look', 'LIU'), ('L1e-.2', 'MO', 'emo', 'HC-MOT-059')], post=1.6)
    s.shot('MCU', on='NU', lines=[('NU', 'I have known since there was chaff in it.', dict(wait=.4))], do=[(0, 'NU', 'show'), (0, 'NU', 'look', 'MO')], post=.2)
    s.shot('MCU', on='ZAO', lines=[('ZAO', 'I have known since the wall. It was not asleep.', dict(wait=.4))], do=[(0, 'ZAO', 'look', 'MO')], post=.2)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'I was the last. That is why I shouted. Then she pinched me.', dict(wait=.4))], do=[(0, 'QUAN', 'show'), (0, 'NU', 'hide'), (0, 'NAM', 'hide'), (0, 'QUAN', 'look', (900, 1000)), ('L0', 'QUAN', 'emo', 'HC-MOT-056')], sfx=[('L0e+.1', LAUGH, -8)], post=.5)
    s.shot('MCU', on='MO', lines=[('MO', 'Then why... why did you come? Every morning, all of you?', dict(tone='quiet', wait=.6))], do=[(0, 'MO', 'look', 'LIU')])
    s.shot('MCU', on=['LIU', 'MO'], lines=[('LIU', 'I open my eyes, and I think, no, not today. And then I think, get up.', dict(wait=.6)), ('LIU', 'Or that boy will be standing at the gate all by himself.', dict(wait=.7, tone='quiet'))],
           do=[(0, 'QUAN', 'hide'), (0, 'LIU', 'look', 'MO'), (0, 'LIU', 'emo', 'HC-MOT-062'), ('L1', 'LIU', 'set', dict(DAT_TAY), dict(fade=.6)), ('L1e-.6', 'MO', 'emo', 'HC-MOT-055'), ('L1e-.4', 'MO', 'look', (900, 1000))], post=2.6)
    s.amb(BIRDS, -4)
    s.music(TRUTH, -2, t0='S5', fade_in=2.5)
    return s.into('HC-VFX-021', 1.8)


def s22():
    s = Sc('S22', 'What the rats brought', 'HC-BG-013', 'cq_dem_vay', 'yard')
    s.who('LIU', LIU, 'cua-300', 1, 'carry', V['LIU'], hold={'n': 'HC-PRP-018'})
    s.who('ZAO', ZAO, 'cua-430', 1, 'queue', V['ZAO'], hold={'n': 'HC-PRP-019'}, z=6)
    s.crowd(FOLK, 6, -120, 640, 870, 902, ['HC-MOT-011', 'HC-MOT-010'], faces=1, seed=33, s0=.93, s1=1., dim=.2)
    s.vfx('HC-VFX-003', 0, 0, screen=True, z=70, t1='S1')
    s.prop('HC-PRP-018', **CAN, t0='S1', t1='S2', can=[[.15, 'luu'], [1.75, 'khuyen'], [3.35, 'tao']], thoc=.25)
    s.tell(['And the sums that would not add up? Every morning, they took half a measure.', 'Every night, whoever could spare it came round to the back and returned a handful.'], 'WS', on=['LIU', 'ZAO'], wait=.8, do=[(.8, 'LIU', 'move', 'cua-130'), (1.1, 'ZAO', 'move', 'cua-250')], post=.4)
    s.shot('AT', at=(960, 540, 1.), dur=6.2, sfx=[(.95, GRAIN, 9), (2.55, GRAIN, 8), (4.1, GRAIN, 5)])
    s.shot('MS', on=['ZAO', 'LIU'], dx=-185, lines=[('ZAO', 'Granny, we give it back, and then we fetch it again. What is it for?', dict(tone='quiet'))], do=[(0, 'ZAO', 'look', 'LIU'), ('L0+1.6', 'ZAO', 'gesture', 'HC-MOT-027'), ('L0e-1.', 'LIU', 'face', -1), ('L0e-.9', 'LIU', 'look', 'ZAO')])
    s.shot('MCU', on='LIU', dy=40, lines=[('LIU', 'So that there is something to fetch.', dict(tone='quiet', wait=.9))], do=[(0, 'LIU', 'look', 'ZAO'), ('L0', 'LIU', 'emo', 'HC-MOT-052')], post=1.4)
    s.amb(NIGHT, -2)
    s.music(FULL, -1, fade_in=.5, fade_out=1.5)
    s.quiet('S1+.4', 'S2-.3')
    return s.cut('glow')


def s23():
    s = carving('S23', 'A rat', xu=None, tally=None, knife=False, base='asleep')
    s.who('ZAO', ZAO, 'ban+740', -1, 'queue', V['ZAO'], emo='smile')
    s.prop('HC-PRP-018', 'ban+395', z=24, kieu='thung', thoc=.45, roi=[3.8], cao=38.)
    s.shot('AT', at=('ban+230', 742, 2.05), dur=9.5,
           do=[(0, 'MO', 'set', dict(lean=14, bend=17, neck=30, head=16), dict(fade=.01)), (.3, 'ZAO', 'move', 'ban+452', dict(gait='HC-MOT-023', dur=2.5)), (0, 'ZAO', 'look', 'MO'), (2.9, 'ZAO', 'look', (1255, 830)),
               (2.7, 'ZAO', 'set', dict(nw=1., nx=.30, ny=.60, hn='fist', bend=9), dict(dur=2.3, fade=.5)), (3.75, 'ZAO', 'set', dict(nw=1., nx=.30, ny=.585, hn='open', bend=10), dict(dur=1.1, fade=.2)), (5., 'ZAO', 'look', 'cam'), (5.1, 'ZAO', 'gesture', 'HC-MOT-042'), (7.4, 'ZAO', 'look', 'MO')], sfx=[(3.9, GRAIN, 8)])
    s.music(FULL, -2, t0=4.6, fade_in=.3, fade_out=2.)
    return s


def s24():
    s = gate('S24', 'One pot', 'cq_ngay_gio', None, n=5, seed=27, snow=True, nu=False, liu='cong-420', zao='cong-560', mo='cong+130', x1=420, emo='HC-MOT-052', opts=dict(the=False, mo=True))
    s.who('QUAN', QUAN, 'cong-230', 1, 'stand', V['QUAN'], z=4)
    s.who('XU', XU, 'cong+330', -1, 'formal', V['XU'], z=-8, hidden=True)
    s.prop('HC-PRP-022', 'cong-50', z=-6, bat=0)
    s.vfx('HC-VFX-011', 'cong-50', 700, z=8)
    s.tell('Then they opened their coats. Bark. Dry beans. Half a bun made of husks. It all went into one pot.', 'WS', on=['LIU', 'QUAN', 'MO'], cam=PUSH, do=[(1.5, 'QUAN', 'gesture', 'HC-MOT-028')])
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'I have been hiding this fish since autumn. Do not ask where.', dict(wait=.4))], do=[(0, 'QUAN', 'look', 'MO')], sfx=[('L0e+.1', LAUGH, -4)], post=.7)
    s.shot('FS', on=['LIU', 'MO', 'XU'], dur=4., do=[(0, 'XU', 'show'), (0, 'QUAN', 'look', 'XU'), (0, 'MO', 'move', 'cong+190', dict(dur=.5)), (.2, 'XU', 'move', 'cong+90', dict(dur=1.4)), (1.8, 'XU', 'gesture', 'HC-MOT-044')])
    s.shot('MCU', on='XU', lines=[('XU', 'I have signed a great many tallies. Not one of them ever weighed as much as this bowl.', dict(wait=.4))], do=[(0, 'XU', 'look', 'LIU'), ('L0', 'XU', 'emo', 'HC-MOT-055')], post=.9)
    s.shot('MS', on=['ZAO', 'LIU'], lines=[('ZAO', 'Master Mo, what is the number today?', dict(wait=.3))], do=[(0, 'ZAO', 'look', 'MO')], post=.2)
    s.shot('MCU', on='MO', lines=[('MO', 'Today... let me count the pots first.', dict(wait=.4))], do=[(0, 'MO', 'look', 'ZAO'), ('L0', 'MO', 'emo', 'HC-MOT-052')], post=1.)
    s.amb('HC-SFX-128', -2).amb(CROWD, -5)
    s.music(THEME, -3, fade_in=1.5)
    return s


def s25():
    s = Sc('S25', 'Somebody else\'s horn', 'HC-BG-014', 'cq_som_mai', 'yard', bg_opts=dict(lua=False, troi='sang'))
    s.who('DU', DU, 'lan+230', 1, 'stand', V['DU'])
    s.who('QUAN', QUAN, 'lan-60', 1, 'stand', V['QUAN'])
    s.who('LIU', LIU, 'lan-330', 1, 'queue', V['LIU'])
    s.crowd(FOLK, 6, 60, 700, 872, 905, ['HC-MOT-016'], faces=1, seed=5, dim=.15, look=[1900, 600])
    s.tell('That same month, before dawn, everybody woke at once. It was too quiet. Then somebody blew a horn.', 'WS', on=['LIU', 'QUAN', 'DU'], cam=SLIDE, wait=.8, sfx=[(.4, HORN, -3), (7.4, HORN, 0)])
    s.talk(('QUAN', 'Whose horn is that? That is not one of ours.', dict(to='DU', emo='worried')),
           ('DU', 'That is the army of Wei. And that one is Chu.', dict(to='QUAN', wait=.8, do=[(0, 'DU', 'look', (2100, 650)), ('L0e-.8', 'DU', 'face', -1)])),
           ('DU', 'They came. They really came.', dict(tone='quiet', emo='tears', wait=.5, do=[('L0', 'DU', 'base', 'HC-MOT-007', dict(fade=1.2))], frame='MS', post=.8)), wide=None, every=20)
    s.shot('MCU', on='LIU', lines=[('LIU', 'So what time does the granary open tomorrow?', dict(wait=.6))], do=[(0, 'LIU', 'look', 'DU')])
    s.shot('MCU', on='DU', lines=[('DU', 'Granny Liu! The siege is over!', dict(tone='laugh', wait=.2))], do=[(0, 'DU', 'look', 'LIU'), (0, 'DU', 'emo', 'HC-MOT-052')], dx=-40)
    s.shot('MCU', on='LIU', lines=[('LIU', 'Good. That is not what I asked.', dict(wait=.6))], do=[(0, 'LIU', 'look', 'DU'), ('L0e', 'LIU', 'emo', 'HC-MOT-052')], post=1.4)
    s.amb(WIND, -3)
    s.music(QIN, -5, t0='S1', fade_in=2.)
    return s.cut('egrets')


def s26():
    s = Sc('S26', 'The spoon', 'HC-BG-015', 'cq_som_mai', 'yard', bg_opts=dict(xuan=True, suong=.3))
    s.who('BOY', 'HC-CHR-045', 'hien+60', -1, 'cold', None, emo='sad')
    s.who('LIU', LIU, 'hien-270', 1, 'queue', V['LIU'], hold={'n': 'HC-PRP-018'})
    s.who('ZAO', ZAO, 'hien-100', 1, 'stand', V['ZAO'], z=-8)
    s.prop('HC-PRP-981', 962, 560, z=80, depth=2., t0='S2', t1='S3', big=9., held=False)
    s.tell('The snow went. She had taken him a bun every day for a year. That morning, he opened his hand.', 'FS', on=['LIU', 'BOY'], cam=PUSH, wait=.8, do=[*BOY9, (0, 'BOY', 'look', (1350, 1000)), (0, 'LIU', 'look', 'BOY'), (0, 'ZAO', 'look', 'BOY'), ('L0+2.2', 'LIU', 'gesture', 'HC-MOT-028')], post=.4)
    s.shot('MCU', on='BOY', dur=3., do=[(0, 'BOY', 'look', 'LIU'), (.3, 'BOY', 'set', dict(fw=1., fx=.30, fy=.66, hf='open', neck=4, head=2)), (.3, 'BOY', 'hold', {'f': 'HC-PRP-981'})])
    s.shot('AT', at=(960, 560, 1.25), cam=PUSH, dur=3.2, do=[(0, 'LIU', 'hide'), (0, 'ZAO', 'hide'), (0, 'BOY', 'hide'), ('E', 'LIU', 'show'), ('E', 'ZAO', 'show'), ('E', 'BOY', 'show')])
    s.shot('CU', on='LIU', dur=3.4, do=[(0, 'LIU', 'look', (1420, 760)), (.6, 'LIU', 'emo', 'HC-MOT-059'), (2.2, 'LIU', 'emo', 'HC-MOT-054')])
    s.shot('MS', on=['ZAO', 'BOY'], lines=[('ZAO', 'He is talking! He is very quiet. He says, this was Stone\'s spoon.', dict(tone='quiet', wait=.8)), ('ZAO', 'He says Stone told him: they only let the small ones go. You are small. Bend down, and be smaller.', dict(tone='quiet', wait=.7))],
           do=[(0, 'ZAO', 'look', 'BOY'), (0, 'BOY', 'look', 'ZAO'), (.1, 'ZAO', 'set', dict(lean=10, neck=8)), ('L1', 'ZAO', 'face', -1), ('L1', 'ZAO', 'look', 'LIU')], post=.4)
    s.shot('MCU', on='ZAO', lines=[('ZAO', 'And he gave him the spoon, and said, you go home first.', dict(tone='quiet', wait=.4))], do=[(0, 'ZAO', 'look', 'LIU')], post=1.8)
    s.shot('CU', on='LIU', lines=[('LIU', 'Yes. That is him. He always let the others go first.', dict(tone='quiet', wait=1.))], do=[(0, 'LIU', 'look', 'BOY'), (.2, 'ZAO', 'move', 'hien-430', dict(dur=2.)), ('L0', 'LIU', 'emo', 'HC-MOT-055')], post=1.6)
    s.shot('MS', on=['LIU', 'BOY'], lines=[('LIU', 'Keep it. Eat with it. It is cut backwards, so it does not slip in the hand.', dict(tone='quiet', wait=.6))], do=[(0, 'ZAO', 'face', 1), (0, 'ZAO', 'look', 'BOY'), (0, 'LIU', 'look', 'BOY'), (0, 'BOY', 'look', 'LIU'), ('L0', 'LIU', 'emo', 'HC-MOT-062'), ('L0+.6', 'LIU', 'gesture', 'HC-MOT-028')], post=2.6)
    s.amb('HC-SFX-053', -6).amb(BIRDS, -4)
    s.music('HC-MUS-075', -6, t0='S6', fade_in=3.)
    return s.cut('rice')


def s27():
    s = gate('S27', 'The new tally', 'cq_ngay_gio', dict(khia=4, sau=.8), n=6, seed=41, nu=False, mo='cong+100', x1=560, emo='HC-MOT-052', opts=dict(mo=True))
    s.who('BOY', 'HC-CHR-045', 'cong-490', 1, 'queue', None, z=-4)
    s.shot('MS', on=['ZAO', 'MO'], lines=[('ZAO', 'Two hundred and fourteen. Two hundred and fourteen sacks?', dict(wait=.7)), ('MO', 'No. People. You asked me once where that number was.', dict(wait=.5))],
           do=[(-1, 'BOY', 'set', {'kieu': '9'}), (0, 'ZAO', 'look', (1165, 560)), ('L0+2.', 'ZAO', 'look', 'MO'), (0, 'MO', 'look', 'ZAO'), ('L1', 'MO', 'emo', 'HC-MOT-052')], post=.6)
    s.shot('MCU', on='MO', lines=[('MO', 'This morning, East Gate still has two hundred and fourteen people.', dict(wait=.4))], do=[(0, 'MO', 'look', 'ZAO')], post=.8)
    s.shot('MS', on=['LIU', 'MO'], lines=[('LIU', 'The last notch is still too deep.', dict(wait=1.2))], do=[(0, 'LIU', 'look', (1165, 600)), ('L0e', 'LIU', 'look', 'MO'), ('L0e', 'LIU', 'emo', 'HC-MOT-052'), (0, 'MO', 'look', 'LIU'), ('L0e+.4', 'MO', 'emo', 'HC-MOT-052')], post=1.4)
    s.tell(['Handan held. The histories have the names of the men who rode out for help.', 'They do not have the names of the people who stood in the queue.'], 'WS', on=['LIU', 'MO'], cam=CRANE_UP, wait=.8, post=6.8, sfx=[('L1e+1.5', TALLY, 0)])
    s.text('THE END', 'E-5', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-4.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(BIRDS, -2).amb(CROWD, -7)
    return s


def film():
    scenes = respell([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26, s27)], SAY)
    return make('CQ-01', 'Three Thousand Sacks', scenes, voices={}, score=[dict(id=THEME, t0='S27', t1='S27e', gain=1, fade_in=2., fade_out=3.)],
                chapters=[('The number on the gate', 'S1'), ('An empty granary', 'S4'), ('Three thousand', 'S6'), ('The sums that do not add up', 'S11'), ('The clerk on the step', 'S15'), ('Empty!', 'S17'), ('The longest queue', 'S20'),
                          ('Somebody else\'s horn', 'S25'), ('The spoon', 'S26'), ('The new tally', 'S27')])


THUMB = dict(scene='S1', at=9., text='HIS LIE|FED A CITY', side='left', zoom=1.12, dx=70, dy=60, hide=['ZAO'])
SEO = dict(
    title='He Lied About the Food in a Starving City. For Two Years.',
    alt_titles=['Three Thousand Sacks | A Story from the Siege of Handan', 'The Clerk Who Lied to a Starving City', 'An Empty Granary, a Fake Number and a Queue That Never Left'],
    description="""259 BC. The army of Qin has surrounded Handan, capital of the kingdom of Zhao. Inside the walls, a young grain clerk hangs a number on the granary gate every morning: how many sacks are left.

The number is a lie. He cut it himself, one notch too deep.

It works. The street stands up a little straighter. So he has to do it again the next day, and the next, while the real grain runs down. Then his sums stop making sense. By his own count, the granary should have been empty ten days ago. Somebody is putting grain back in at night.

Three Thousand Sacks is an animated short film set in the Warring States period of ancient China. The siege of Handan, the disaster at Changping, the 240 boys who were sent home and the forty six days without food all come from the ancient histories. The clerk, the old woman at the front of the queue and the girl with the stick are fiction.

A war story with no battle in it. Only a gate, a number and a queue. Watch to the end, then go back and listen to what the old woman says on the first morning.

New animated history stories on this channel. Subscribe if you like the people history forgot to write down.""",
    keywords=['ancient china story', 'warring states period', 'siege of handan', 'battle of changping', 'animated history', 'stickman animation', 'animated short film', 'historical short film', 'emotional short film', 'plot twist story',
              'untold history', 'chinese history', 'qin dynasty', 'survival story', 'stick figure film', 'ancient history'],
    hashtags=['#AncientChina', '#AnimatedShortFilm', '#History', '#Stickman'],
    playlist='Stickman Historical Cinema: Warring States China',
    pinned_comment='When did you work out who the rats were? And would you have told him?')
