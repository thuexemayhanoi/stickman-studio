"""The Wrong Hand. English film from historical/films/CQ-03.film.txt."""
import math
import random

from ...assets.prp.batch_01 import _ban_tay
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


DOU, LU, BO, BABY = 'HC-CHR-048', 'HC-CHR-050', 'HC-CHR-049', 'HC-CHR-023'
MEI, PANG, JI, TAN = pick('HC-CHR-950', 'HC-CHR-055', 3), pick('HC-CHR-951', 'HC-CHR-055', 1), pick('HC-CHR-952', 'HC-CHR-057', 0), pick('HC-CHR-953', 'HC-CHR-045', 9)
CLERK, NEIGH = pick('HC-CHR-954', 'HC-CHR-054', 7), pick('HC-CHR-955', 'HC-CHR-045', 10)
MEN = [pick('HC-CHR-956', 'HC-CHR-045', 5), pick('HC-CHR-957', 'HC-CHR-057', 1), pick('HC-CHR-958', 'HC-CHR-051', 1)]
FOLK = ['HC-CHR-045', 'HC-CHR-022', 'HC-CHR-026']
V = dict(DOU='EN-03', LU='EN-25', MEI='EN-18', BO='EN-02', JI='EN-12', PANG='EN-09', CLERK='EN-10', NEIGH='EN-27', TAN='EN-11', C1='EN-26', C2='EN-13')
WOOD, TALLY, CLOTH, NEEDLE, STEP, POLE, BOWL, CROCK, COCK, DOG, SNORE, CHEW, KNOCK = (f'HC-SFX-{n:03d}' for n in (122, 23, 40, 135, 34, 38, 33, 180, 101, 102, 152, 126, 46))
MARSH, WIND, FIRE, NIGHT, BIRDS, RAIN, LOOM, CROWD, FLAGS, FROGS, DRIP, RIVER = (f'HC-SFX-{n:03d}' for n in (65, 118, 131, 28, 41, 103, 134, 31, 36, 107, 53, 147))
WALK, LOSS, LINK, LOW, CLOSE, OPEN, TIME = (f'HC-MUS-{n:03d}' for n in (23, 75, 78, 19, 80, 18, 79))
SAY = {'Dou': 'Doe', 'Lu': 'Loo', 'Mei': 'May', 'Bo': 'Boe', 'Ji': 'Jee', 'Pang': 'Pahng', 'Tan': 'Tahn', 'Qin': 'Chin', 'Chu': 'Choo', 'Anlu': 'Ahn-loo', 'Heifu': 'Hay-foo', 'Jing': 'Jing'}


@asset('HC-PRP-988', 'Hem of a shirt, very close: the slant of the stitches', era='CQ', basis='plain hemp cloth, slanted hemming stitches; full-frame insert')
def hem(g, tay=('trai',), moi=0., ngon=False, mau=('#d9cba6',)):
    """tay: 'trai' slants to the left, 'phai' to the right, 'run' right but shaky; one strip each. moi: seconds per new stitch (0 = all there). ngon: a finger follows the seam."""
    n = len(tay)
    for k in range(n):
        y0, y1 = -600 + 1200 * k / n, -600 + 1200 * (k + 1) / n
        c = mau[k % len(mau)]
        g.poly([(-1100, y0), (1100, y0), (1100, y1), (-1100, y1)], c, outline=False)
        rnd = random.Random(f'hem{k}')
        for i in range(int((y1 - y0) / 9)):
            y = y0 + i * 9
            g.line([(-1100, y), (1100, y + rnd.uniform(-3, 3))], 2., '#000000', .05)
        for i in range(120):
            x = -1100 + i * 18.5
            g.line([(x, y0), (x + rnd.uniform(-3, 3), y1)], 2., '#ffffff', .07)
        ys = (y0 + y1) / 2 + (40 if n == 1 else 20)
        g.line([(-1100, ys + 64), (1100, ys + 64)], 14, '#000000', .16)
        g.line([(-1100, ys + 54), (1100, ys + 54)], 5, '#ffffff', .22)
        lean = {'trai': -46, 'phai': 46, 'run': 40}[tay[k]]
        for i in range(19):
            if moi and g.t < .4 + i * moi:
                break
            x = (-640 if tay[k] == 'run' else -1000) + i * 112 if tay[k] != 'trai' else 1000 - i * 112
            jx, jy = (rnd.uniform(-20, 20), rnd.uniform(-24, 24)) if tay[k] == 'run' else (rnd.uniform(-3, 3), rnd.uniform(-3, 3))
            p = [(x - lean + jx, ys + 46 + jy), (x + lean, ys - 46 + jy)]
            g.line([(a + 5, b + 7) for a, b in p], 15, '#000000', .28)
            dark = c in ('#8a5342', '#7a6247')
            g.line(p, 13, '#ecdcb4' if dark else '#5b3d2c')
            g.line([(a - 1, b - 2) for a, b in p], 5, '#ffffff' if dark else '#a8765a', .8)
        if n > 1 and k:
            g.line([(-1100, y0), (1100, y0)], 22, '#1c1512')
    g.glow(-500, -420, 900, '#fff0c8', .30)
    if ngon:
        with g.at(560 - 130 * min(g.t, 7.), 330, rot=-62):
            _ban_tay(g, 150, '#c99464', '#6f5a48', 'giu', cuff=.8)


@asset('HC-PRP-989', 'A small mound of earth with a bowl of water and a needle', era='CQ', basis='plain unmarked mound')
def mound(g):
    g.ellipse(0, 4, 118, 12, '#2a1f14', outline=False)
    g.poly([(-112, 4), (-84, -34), (-30, -58), (34, -56), (86, -32), (112, 4)], '#7a5a38', smooth=True)
    for x, y in ((-50, -24), (10, -38), (52, -18), (-14, -12)):
        g.ellipse(x, y, 7, 4, '#5e4328', outline=False)
    g.poly([(88, -12), (148, -12), (138, 8), (98, 8)], '#8d8f86')
    g.ellipse(118, -12, 30, 6, '#bcd0d0')
    g.line([(14, -58), (26, -104)], 5, '#d9d4c6')
    g.curve([(26, -100), (50, -92), (44, -70), (70, -58)], 3, '#a8402e')


@asset('HC-PRP-990', 'Charcoal mark on a post', era='CQ', basis='one stroke')
def mark(g, dai=1.):
    u = min(1., g.t / .5)
    g.line([(-20, 4), (-20 + 44 * u * dai, 2)], 10, '#c79a68', .5)
    g.line([(-20, 0), (-20 + 44 * u * dai, -2)], 8, '#1d1a18', .92)


def house(id, title, look='cq_ngay_gio', lu=(985, -1, 'sit_table'), mei=(1270, -1, 'stand'), dou=None, **opts):
    s = Sc(id, title, 'HC-BG-035', look, 'hut', bg_opts=opts)
    if lu:
        s.who('LU', LU, lu[0], lu[1], lu[2], V['LU'])
        if lu[2] == 'sit_table':
            s.prop(STOOL, lu[0] - 2 * lu[1], z=-6, cao=76, w=88)
    if mei:
        s.who('MEI', MEI, mei[0], mei[1], mei[2], V['MEI'])
    if dou:
        s.who('DOU', DOU, dou[0], dou[1], dou[2] if len(dou) > 2 else 'stand', V['DOU'])
    return s


def s1():
    s = Sc('S1', 'One thing wrong', None, 'med_lang_chieu', 'room')
    s.prop('HC-PRP-044', 960, 270, z=5, scale=5., chiec=2, t1='S1')
    s.prop('HC-PRP-988', **CAN, t0='S1', tay=('trai',), ngon=True)
    s.tell('This is a soldier\'s summer shirt. Somebody sewed it by hand, in the year 224 BC, for a man four hundred kilometres away.', 'AT', at=(960, 540, 1.15), cam=PUSH, wait=.7, post=.3)
    s.tell('There is one thing wrong with it. He saw it on the very first day. And he did not say a word to anyone.', 'AT', at=(960, 540, 1.), wait=.5, post=1.1)
    s.amb(WIND, -8)
    s.music(OPEN, -3, fade_in=1.)
    return s.cut('cloth')


def camp(id, title, look='med_lang_chieu', troi='chieu', **o):
    return Sc(id, title, 'HC-BG-036', look, 'outdoor', bg_opts=dict(troi=troi, **o))


def s2():
    s = camp('S2', 'Urgent, urgent, urgent')
    s.who('CLERK', CLERK, 800, 1, 'sit_floor', None, hold={'n': 'HC-PRP-016'})
    s.who('JI', JI, 1010, -1, 'stand', V['JI'])
    s.who('BO', BO, 1250, -1, 'sit_floor', V['BO'])
    s.who('DOU', DOU, 520, 1, 'stand', V['DOU'])
    s.tell('The army of Qin, on its way to swallow the kingdom of Chu. If your shirt fell apart out here, nobody gave you a new one. You wrote to your mother.', 'WS', on=['DOU', 'BO'], cam=CRANE_DOWN, wait=.8, post=.7)
    s.card('THE WRONG HAND', 'A story from ancient China', .9, 7.6, y=240)
    s.shot('MLS', on=['CLERK', 'JI', 'BO'], lines=[('JI', 'Write this. Mother, we are nearly dead. For lack of money.', dict(wait=.3)), ('BO', 'Don\'t scare her, Ji.', dict(wait=.3))], do=[('L0', 'JI', 'gesture', 'HC-MOT-039'), (0, 'JI', 'look', 'CLERK'), ('L1', 'JI', 'look', 'BO'), (0, 'BO', 'look', 'JI')])
    s.shot('MCU', on='JI', lines=[('JI', 'If I don\'t scare her, we get nothing. Put "urgent". Twice. No. Three times.', dict(wait=.2, say='If I don\'t scare her, we get nothing. Put, urgent. Twice. No. Three times.'))], do=[(0, 'JI', 'look', 'BO'), ('L0+2.', 'JI', 'look', 'CLERK'), ('L0+2.', 'JI', 'gesture', 'HC-MOT-030')])
    s.shot('MCU', on='DOU', lines=[('DOU', 'Could you scare her in fewer words? Wood is heavy.', dict(wait=.4))], do=[(0, 'DOU', 'look', 'JI'), ('L0', 'DOU', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='BO', lines=[('BO', 'And ask her if she is well. That goes first.', dict(wait=.5))], do=[(0, 'BO', 'look', 'CLERK')])
    s.shot('MLS', on=['DOU', 'CLERK', 'JI'], lines=[('DOU', 'Does it always go first?', dict(wait=.2)), ('BO', 'It always goes first.', dict(wait=.4))], do=[(0, 'DOU', 'look', 'BO'), ('L1', 'DOU', 'gesture', 'HC-MOT-038')], post=.9)
    s.amb(CROWD, -7).amb(FIRE, -5).amb(FLAGS, -9)
    return s


def marsh(id, title, look, **o):
    return Sc(id, title, 'HC-BG-037', look, 'outdoor', bg_opts=o)


def s3():
    s = marsh('S3', 'The part in the middle', 'cq_som_mai', mua='sen', troi='som')
    s.who('DOU', DOU, 300, 1, 'HC-MOT-068', V['DOU'])
    s.tell(['The royal post was for the king. Everybody else had Dou. Seventeen years old, two loads on one pole, and not able to read a single word.', 'It was two weeks there, and two weeks back. Mostly through water.'], 'WS', at=None, on=['DOU'], wait=.7, dx=200, do=[(0, 'DOU', 'move', 900, dict(dur=15., gait='HC-MOT-068'))], post=.6)
    s.shot('MS', on='DOU', dx=60, lines=[('DOU', 'Listen, ducks. Mother, are you well? That is how it begins. They all begin like that.', dict(wait=.4))], do=[(0, 'DOU', 'move', 900, dict(dur=.1)), (0, 'DOU', 'look', (1400, 960)), ('L0', 'DOU', 'emo', 'HC-MOT-052')], sfx=[(.1, MARSH, 0)])
    s.shot('MCU', on='DOU', lines=[('DOU', 'And at the end, they want money. But the part in the middle...', dict(wait=.4)), ('DOU', 'I don\'t know what is in the middle.', dict(wait=.7, tone='quiet'))], do=[(0, 'DOU', 'look', (1400, 960)), ('L1', 'DOU', 'look', (760, 800)), ('L1', 'DOU', 'emo', 'HC-MOT-054')], post=1.)
    s.amb(MARSH, -1)
    s.music(WALK, -3, t1='S1e', fade_in=.5)
    return s.cut('ripple')


def s4():
    s = house('S4', 'A beat too late', lu=(985, 1, 'sit_table'), mei=(1290, 1, 'stand'), dou=(1610, -1))
    s.shot('MLS', on=['LU', 'DOU'], lines=[('DOU', 'Letter! From your two sons at the front!', dict(wait=.8))], do=[(0, 'DOU', 'look', 'LU'), (0, 'MEI', 'look', 'DOU'), ('L0+.3', 'LU', 'look', 'DOU')], sfx=[(.1, DOG, -9)])
    s.shot('MCU', on='MEI', lines=[('MEI', 'Give it to me. My husband\'s mother does not see very well.', dict(wait=.3))], do=[(0, 'MEI', 'look', 'DOU'), ('L0', 'MEI', 'emo', 'HC-MOT-063'), ('L0+.4', 'MEI', 'gesture', 'HC-MOT-029')], post=.4)
    s.hush('CU', 'LU', 2.4, do=[(0, 'LU', 'look', 'MEI'), (1.3, 'LU', 'look', 'DOU')])
    s.shot('CU', on='LU', lines=[('LU', 'Are they... are they well?', dict(wait=.2, tone='quiet'))], do=[(0, 'LU', 'look', 'DOU')], post=.3)
    s.shot('MCU', on='DOU', lines=[('DOU', 'Nearly dead, they say. For lack of money.', dict(wait=.4))], do=[(0, 'DOU', 'look', 'LU'), ('L0', 'DOU', 'emo', 'HC-MOT-052')], post=.3)
    s.shot('MS', on=['LU', 'MEI'], lines=[('LU', 'Then they are well.', dict(wait=.5))], do=[(0, 'LU', 'look', 'DOU'), ('L0', 'LU', 'emo', 'HC-MOT-052')], post=1.2)
    s.amb(LOOM, -8, t1='S2').amb(BIRDS, -4)
    return s


def s5():
    s = house('S5', 'Two women', 'med_lang_chieu', lu=(1000, 1, 'sit_table'), mei=(1240, 1, 'stand'))
    s.who('PANG', PANG, 1540, -1, 'stand', V['PANG'], hold={'f': ('HC-PRP-043', dict(mo=1.))})
    s.tell('Headman Pang could read. He also kept the register. In Qin, every person was one line in it, and every five houses were tied together.', 'MLS', on=['LU', 'PANG'], cam=PUSH, wait=.6, do=[(0, 'PANG', 'look', (1480, 700)), (.4, 'PANG', 'gesture', 'HC-MOT-036')], post=.2)
    s.tell('If one house hid something and the others kept quiet, all five paid for it.', 'MCU', on='MEI', wait=.3, do=[(0, 'MEI', 'look', 'PANG'), ('L0+1.', 'MEI', 'emo', 'HC-MOT-056')], post=.4)
    s.shot('MCU', on='PANG', lines=[('PANG', 'Mother, are you well? Is the new wife behaving? Has the paper with our new rank arrived?', dict(wait=.3))], do=[(0, 'PANG', 'look', (1480, 700)), ('L0+1.6', 'PANG', 'look', 'MEI')])
    s.shot('MCU', on='MEI', lines=[('MEI', 'Not yet.', dict(wait=.2)), ('MEI', 'The paper, I mean.', dict(wait=.5))], do=[(0, 'MEI', 'look', 'PANG')])
    s.shot('MS', on=['MEI', 'PANG'], lines=[('PANG', 'They want summer shirts. Urgent, urgent, urgent.', dict(wait=.3)), ('PANG', 'And this house is down for two women. One. Two. Good.', dict(wait=.9))], do=[('L1', 'PANG', 'gesture', 'HC-MOT-030'), ('L1+1.6', 'PANG', 'look', 'MEI'), ('L1+2.2', 'PANG', 'look', 'LU')], sfx=[('L1e', TALLY, -4)], post=.4)
    s.shot('CU', on='LU', lines=[('LU', 'Cloth is cheap this year. I will start tonight.', dict(wait=.5))], do=[(0, 'LU', 'look', (1000, 800)), (.2, 'LU', 'gesture', 'HC-MOT-067')], sfx=[('L0e', NEEDLE, 0)], post=1.)
    s.amb(BIRDS, -5).amb(FIRE, -6)
    return s


def s6():
    s = house('S6', 'The broad one', 'cq_som_mai', lu=(1040, 1, 'stand'), mei=None, dou=(1310, -1), troi='rang')
    s.prop('HC-PRP-044', 1175, 893, z=10, gap=2)
    s.shot('MS', on=['LU', 'DOU'], lines=[('LU', 'Which one of them has the broad shoulders?', dict(wait=1.))], do=[(0, 'LU', 'look', (1175, 860)), ('L0', 'LU', 'look', 'DOU'), (0, 'DOU', 'look', 'LU')], sfx=[(.2, COCK, -6)])
    s.talk(('DOU', 'Bo. He is as wide as two of me.', dict(emo='smile', wait=.3)),
           ('LU', 'Then this one is his. And tell him... tell him not to sleep on the bare ground. Not even in summer.', dict(emo='tender', wait=.5)),
           ('DOU', 'That is not on the wood.', dict(wait=.3)),
           ('LU', 'No. That goes in the middle.', dict(emo='smile', wait=.6, hear='surprised', post=1.2)), wide=None, every=20)
    s.shot('MLS', on=['LU', 'DOU'], cam=PULL, lines=[('KE', 'She gave him a rice ball as well. It was only later, on the road, that he thought about it.', dict(wait=.7)), ('KE', 'A mother had just asked him which of her own sons was the big one.', dict(wait=.3))],
           do=[(.2, 'LU', 'gesture', 'HC-MOT-028'), (.7, 'DOU', 'gesture', 'HC-MOT-029')], post=.9)
    s.amb(BIRDS, -2)
    return s.cut('cloth')


def s7():
    s = camp('S7', 'It fits', 'cq_ngay_gio', 'ngay')
    s.who('BO', BO, 760, 1, 'sit_floor', V['BO'])
    s.who('DOU', DOU, 1050, -1, 'stand', V['DOU'])
    s.who('JI', JI, 1330, -1, 'stand', V['JI'])
    s.prop('HC-PRP-044', 870, 893, z=10, gap=1)
    s.prop('HC-PRP-988', **CAN, t0='S2', t1='S3', tay=('trai',), ngon=True)
    s.shot('MLS', on=['BO', 'JI'], lines=[('JI', 'It fits! Look at that. She always knows!', dict(wait=.5)), ('JI', 'Did she say anything?', dict(wait=.2))], do=[('L0', 'JI', 'gesture', 'HC-MOT-073'), ('L0', 'JI', 'emo', 'HC-MOT-052'), ('L1', 'JI', 'look', 'DOU'), (0, 'DOU', 'face', 1), (0, 'DOU', 'look', 'JI'), (0, 'BO', 'look', (870, 860))])
    s.shot('MCU', on='DOU', lines=[('DOU', 'She said, do not sleep on the bare ground. Not even in summer.', dict(wait=.3))], do=[(0, 'DOU', 'face', -1), (0, 'DOU', 'look', 'BO')], post=.3)
    s.hush('AT', None, 3.6, at=(960, 540, 1.), sfx=[(.4, CLOTH, 0)])
    s.shot('CU', on='BO', lines=[('BO', 'She said that?', dict(wait=1.4, tone='quiet'))], do=[(0, 'BO', 'look', (870, 860)), ('L0-.3', 'BO', 'look', 'DOU')], post=.3)
    s.shot('MCU', on='DOU', lines=[('DOU', 'Yes. Is something wrong?', dict(wait=.4))], do=[(0, 'DOU', 'look', 'BO')], post=.6)
    s.shot('MS', on=['BO', 'DOU'], lines=[('BO', 'No. Next time, tell her it fits very well.', dict(wait=1.4, tone='quiet'))], do=[(0, 'BO', 'look', (870, 860)), ('L0', 'BO', 'look', 'DOU'), ('L0', 'BO', 'emo', 'HC-MOT-062')], post=1.3)
    s.amb(CROWD, -6, t1='S2').amb(WIND, -6)
    return s


def s8():
    s = house('S8', 'Which hand', lu=(985, 1, 'sit_table'), mei=(1560, -1, 'stand'), dou=(1240, -1))
    s.shot('MS', on=['LU', 'DOU'], lines=[('DOU', 'You sew with your left hand! That is funny. Bo does everything with his right.', dict(wait=1.2))], do=[(.1, 'LU', 'gesture', 'HC-MOT-067'), (0, 'DOU', 'look', 'LU'), ('L0', 'DOU', 'gesture', 'HC-MOT-030'), ('L0+1.6', 'LU', 'look', 'DOU'), ('L0+1.8', 'LU', 'emo', 'HC-MOT-057')], sfx=[(.4, NEEDLE, -2), ('L0e+.1', CROCK, 2)], post=1.4)
    s.shot('MCU', on='MEI', lines=[('MEI', 'So?', dict(wait=.6))], do=[(0, 'MEI', 'look', 'DOU'), (0, 'MEI', 'emo', 'HC-MOT-063')], post=.3)
    s.shot('MCU', on='DOU', lines=[('DOU', 'So nothing. I was being funny.', dict(wait=.4))], do=[(0, 'DOU', 'face', 1), (0, 'DOU', 'look', 'MEI'), ('L0', 'DOU', 'emo', 'HC-MOT-056')])
    s.shot('MCU', on='MEI', lines=[('MEI', 'Then laugh.', dict(wait=.4)), ('MEI', 'And after that, forget it.', dict(wait=.9, tone='quiet'))], do=[(0, 'MEI', 'look', 'DOU')], post=1.2)
    s.amb(BIRDS, -6, t1='S0e').amb('HC-SFX-053', -6, t0='S1')
    return s


def s9():
    s = Sc('S9', 'Behind the mulberry trees', 'HC-BG-044', 'ww1_ben_cang', 'yard', bg_opts=dict(troi='ngay', niem=False, cho=False))
    s.prop('HC-PRP-989', 690, 900, z=6)
    s.who('DOU', DOU, 440, 1, 'stand', V['DOU'])
    s.who('MEI', MEI, 1010, -1, 'stand', V['MEI'])
    s.d['cast']['MEI']['hidden'] = True
    s.vfx('HC-VFX-034', 0, 0, screen=True, z=80, ground=(1020, 1110), grow=90., n=170)
    s.shot('FS', on=['DOU'], dx=120, dur=4.4, cam=PUSH, do=[(0, 'DOU', 'look', (690, 860)), (1.6, 'DOU', 'emo', 'HC-MOT-059')])
    s.shot('AT', at=(700, 850, 3.1), dur=3.)
    s.shot('MS', on=['DOU', 'MEI'], lines=[('DOU', 'Who is this?', dict(wait=.8, tone='quiet')), ('MEI', 'My husband\'s mother. Since the second month. It was a fever. It took three days.', dict(wait=1.2, tone='quiet'))], do=[(-.3, 'MEI', 'show'), ('L0e+.4', 'DOU', 'look', 'MEI'), (0, 'MEI', 'look', (690, 860)), ('L1e-.6', 'MEI', 'look', 'DOU')], post=.7)
    s.shot('CU', on='DOU', lines=[('DOU', 'Then who is that in the house?', dict(wait=1.2, tone='quiet'))], do=[(0, 'DOU', 'look', 'MEI'), ('L0-.6', 'DOU', 'look', (1400, 600))], post=1.5)
    s.amb(RAIN, 0)
    return s.cut('mist')


def s10():
    s = Sc('S10', 'So we had a mother again', 'HC-BG-017', 'cq_dem_vay', 'hut', bg_opts=dict(mam=False))
    s.who('DOU', DOU, 'chieu-210', 1, 'sit_floor', V['DOU'], emo='worried')
    s.who('LU', LU, 'chieu+60', 1, 'sit_floor', V['LU'])
    s.who('MEI', MEI, 'chieu+330', -1, 'sit_floor', V['MEI'])
    s.shot('AT', at=(900, 740, 1.8), cam=PUSH, lines=[('MEI', 'She died, and the next day a letter came. Mother, are you well? Two sons at the front. What would you have written?', dict(wait=1.))], do=[(0, 'MEI', 'look', 'DOU'), (0, 'DOU', 'look', 'MEI'), (0, 'LU', 'look', (900, 1000))], post=.5)
    s.shot('MCU', on='MEI', lines=[('MEI', 'And a woman alone is not a house. They would have moved my line into somebody else\'s.', dict(wait=.4))], do=[(0, 'MEI', 'look', 'DOU')], post=.4)
    s.shot('CU', on='LU', lines=[('LU', 'My village is across the marsh. It was.', dict(wait=.8, tone='quiet'))], do=[(0, 'LU', 'look', (900, 1000)), ('L0', 'LU', 'emo', 'HC-MOT-054')], post=.6)
    s.shot('MCU', on='DOU', lines=[('DOU', 'You are from Chu. And our soldiers came through there.', dict(wait=.7, tone='quiet'))], do=[(0, 'DOU', 'look', 'LU')], post=.7)
    s.shot('MCU', on='LU', lines=[('LU', 'I only came in to ask for water. This girl was sitting beside the old woman. She did not know how to wash her.', dict(wait=.6, tone='quiet'))], do=[(0, 'LU', 'look', 'MEI')], post=.4)
    s.shot('MCU', on='MEI', lines=[('MEI', 'She washed her. Then she was cold, so I gave her Mother\'s coat. And so we had a mother again.', dict(wait=.4, tone='quiet'))], do=[(0, 'MEI', 'look', 'LU'), ('L0+3.', 'MEI', 'emo', 'HC-MOT-062')], post=.7)
    s.shot('MS', on=['DOU', 'MEI'], lines=[('DOU', 'And Bo and Ji? Do they know?', dict(wait=.3, tone='quiet')), ('MEI', 'How would they know? The only person who goes there is you. And you talk.', dict(wait=.4))], do=[(0, 'DOU', 'look', 'MEI'), (0, 'MEI', 'look', 'DOU')], post=.8)
    s.shot('MS', on=['DOU', 'LU'], lines=[('DOU', 'But you are sewing shirts for the men who...', dict(wait=.3)), ('LU', 'The letter said that it was hot, and they had nothing to wear. That is the only part I heard.', dict(wait=1.2, tone='quiet'))], do=[(0, 'DOU', 'look', 'LU'), ('L0', 'LU', 'look', 'DOU')], post=1.7)
    s.amb(FIRE, -4).amb(RAIN, -8)
    return s


def s11():
    s = marsh('S11', 'Two the same', 'cq_som_mai', mua='sen', troi='som')
    s.who('LU', LU, 1080, -1, 'stand', V['LU'])
    s.who('DOU', DOU, 760, 1, 'stand', V['DOU'])
    s.prop('HC-PRP-044', 960, 899, z=10, gap=2)
    s.shot('FS', on=['DOU', 'LU'], lines=[('DOU', 'There are two here. The same size. Who is the other one for?', dict(wait=1.))], do=[(0, 'DOU', 'look', (960, 860)), ('L0+1.6', 'DOU', 'look', 'LU'), (0, 'LU', 'look', (960, 860))], post=.5)
    s.talk(('LU', 'My boy, Tan. He is at the front as well.', dict(wait=.8, tone='quiet')),
           ('DOU', 'At the front... on the other side.', dict(wait=.7, tone='quiet', emo='afraid')),
           ('LU', 'I make two so that my hands stay even. That one is not going anywhere. Give it back.', dict(wait=.8, emo='firm', post=.6)), wide=None, every=20)
    s.hush('MS', ['DOU', 'LU'], 3.4, do=[(.3, 'DOU', 'gesture', 'HC-MOT-028'), (.9, 'LU', 'gesture', 'HC-MOT-029'), (2., 'LU', 'emo', 'HC-MOT-054'), (2., 'LU', 'look', (1500, 700))], sfx=[(1.1, CLOTH, -2)])
    s.amb(MARSH, -1)
    s.music(LOSS, -5, t0='S2', fade_in=1.5)
    return s


def s12():
    s = marsh('S12', 'A heavier load', 'ww1_ben_cang', mua='sen', troi='mua')
    s.who('DOU', DOU, 460, 1, 'HC-MOT-068', V['DOU'], emo='sad')
    s.crowd(FOLK, 6, 1500, 2500, 880, 898, ['HC-MOT-019'], faces=-1, seed=12, s0=.92, s1=.98, dim=.12, drift=-42., emo='HC-MOT-060')
    s.tell('The same road. The same pole. This time he did not talk to the ducks.', 'WS', at=None, on=['DOU'], dx=240, wait=.9, do=[(0, 'DOU', 'move', 800, dict(dur=8., gait='HC-MOT-068')), (5., 'DOU', 'look', (1500, 700))], post=1.6)
    s.shot('MCU', on='DOU', lines=[('DOU', 'Mother, are you well?', dict(wait=1., tone='quiet')), ('DOU', 'Nobody ever says which mother.', dict(wait=1.3, tone='quiet'))], do=[(0, 'DOU', 'look', (1500, 720)), ('L1', 'DOU', 'look', (820, 1000))], post=1.3)
    s.amb(RAIN, -3).amb(MARSH, -8).amb('HC-SFX-153', -14)
    return s


def s13():
    s = camp('S13', 'Left hand', 'ww1_ben_cang', 'chieu', vang=True)
    s.who('DOU', DOU, 420, 1, 'stand', V['DOU'], emo='afraid')
    s.prop('HC-PRP-044', 1010, 640, z=-8, chiec=5, gio=1.6)
    s.prop('HC-PRP-988', **CAN, t0='S2', t1='S3', tay=('trai',), mau=('#8a5342',))
    s.tell('When he got there, the camp was empty. There had been a battle. It had gone somewhere else, and left its things behind.', 'WS', at=None, on=['DOU'], dx=240, cam=SLIDE, wait=1., do=[(.4, 'DOU', 'move', 800, dict(dur=6.5, gait='HC-MOT-018'))], post=.8)
    s.hush('MS', 'DOU', 3.2, dx=120, do=[(0, 'DOU', 'look', (1010, 690)), (1.2, 'DOU', 'gesture', 'HC-MOT-030')], sfx=[(.3, CLOTH, 2), (2.1, CLOTH, 1)])
    s.shot('AT', at=(960, 540, 1.), lines=[('DOU', 'Left hand.', dict(wait=1.6, tone='quiet'))], post=1.2)
    s.shot('MLS', on='DOU', dx=80, lines=[('DOU', 'Tan? ... Is there anybody here called Tan?', dict(wait=.5)), ('KE', 'Nobody was. He took the shirt down, folded it, and carried it with him.', dict(wait=1.8))], do=[(0, 'DOU', 'look', (1800, 700)), ('L0+1.6', 'DOU', 'face', -1), ('L0+1.6', 'DOU', 'look', (200, 700))], post=1.6)
    s.amb(WIND, 1).amb(FLAGS, -5).amb('HC-SFX-029', -8)
    s.quiet('S2', 'S2e')
    return s


def s14():
    s = camp('S14', 'The hen', 'cq_dem_vay', 'dem')
    s.who('BO', BO, 820, 1, 'sit_floor', V['BO'])
    s.who('DOU', DOU, 1110, -1, 'sit_floor', V['DOU'], emo='worried')
    s.prop('HC-PRP-044', 960, 893, z=10, gap=1)
    s.tell('He found the brothers further down the river. Bo took the second shirt. He did not put it on.', 'FS', on=['BO', 'DOU'], cam=PUSH, wait=.6, do=[(0, 'BO', 'look', (960, 860))], sfx=[(.4, SNORE, -6), (4.5, SNORE, -7)], post=.5)
    s.talk(('BO', 'Does my mother still shout at the hen?', dict(wait=.9, tone='quiet')),
           ('DOU', 'Oh, yes. Yes. All day.', dict(wait=.6, emo='afraid')),
           ('BO', 'We never had a hen.', dict(wait=1.1, tone='quiet', post=.8)),
           ('DOU', 'It is new. They got it... yesterday. I mean, I left before the hen.', dict(wait=.6)),
           ('BO', 'Yes. It is a long way. You must be tired. Go to sleep, Dou.', dict(wait=1.2, emo='tender', tone='quiet', frame='MS', post=1.5)), wide=None, every=20)
    s.amb(FIRE, -4).amb(NIGHT, -6).amb(RIVER, -9)
    return s.cut('page')


def s15():
    s = Sc('S15', 'Teeth', 'HC-BG-015', 'cq_ngay_gio', 'yard')
    s.who('PANG', PANG, 760, 1, 'stand', V['PANG'], hold={'f': ('HC-PRP-017', dict(khia=5))})
    s.who('MEI', MEI, 1060, -1, 'stand', V['MEI'])
    s.who('NEIGH', NEIGH, 1370, -1, 'stand', V['NEIGH'])
    s.crowd(FOLK, 4, 1500, 1900, 870, 896, ['HC-MOT-010'], faces=-1, seed=8, s0=.92, s1=.98, dim=.12)
    s.tell('In autumn, the order came to check the register. Every five houses stood together, and looked at one another sideways.', 'WS', on=['PANG', 'NEIGH'], cam=SLIDE, wait=.6, do=[(2., 'NEIGH', 'look', 'MEI'), (3.4, 'MEI', 'look', 'NEIGH')], post=.4)
    s.talk(('PANG', 'Somebody tells me that your husband\'s mother has a funny accent these days.', dict(wait=.4, emo='smile')),
           ('MEI', 'She lost her teeth.', dict(wait=.5, emo='firm')),
           ('PANG', 'And without teeth, one sounds like a woman from Chu?', dict(wait=.4, emo='doubt')),
           ('MEI', 'Take yours out. Then we will see.', dict(wait=.6, post=.5)), wide='MS', every=20)
    s.shot('MCU', on='PANG', lines=[('PANG', 'Ha! ... Then I will come to supper tomorrow. And have a little talk with her.', dict(wait=.4))], do=[(0, 'PANG', 'look', 'MEI'), ('L0', 'PANG', 'emo', 'HC-MOT-052'), ('L0+1.2', 'PANG', 'emo', 'HC-MOT-061')], post=1.2)
    s.amb(CROWD, -7).amb(BIRDS, -5)
    return s


def s16():
    s = Sc('S16', 'Before it gets cold', 'HC-BG-017', 'cq_dem_vay', 'hut', bg_opts=dict(mam=False))
    s.who('LU', LU, 'chieu-60', 1, 'sit_floor', V['LU'])
    s.who('MEI', MEI, 'chieu+220', -1, 'sit_floor', V['MEI'])
    s.tell('Mei had one night to teach a stranger how to be somebody she had never met.', 'WS', on=['LU', 'MEI'], cam=PUSH, wait=.5, do=[(0, 'MEI', 'look', 'LU'), (0, 'LU', 'look', 'MEI')], post=.3)
    s.shot('AT', at=(930, 750, 2.), lines=[('MEI', 'She always said, eat, before it gets cold. If it gets cold, you will say I never looked after you.', dict(wait=.7))], do=[(0, 'MEI', 'look', 'LU'), (0, 'LU', 'look', 'MEI')], post=.2)
    s.talk(('LU', 'Eat, before it gets... gold.', dict(wait=.4)),
           ('MEI', 'Cold!', dict(emo='smile', wait=.1)),
           ('LU', 'Cold. Cold. And that was her when she was angry?', dict(emo='smile', wait=.3)),
           ('MEI', 'That was her when she was furious.', dict(emo='smile', wait=.3, post=.5)), wide=None, every=20)
    s.shot('MS', on=['LU', 'MEI'], dur=4.6, do=[(.1, 'LU', 'emo', 'HC-MOT-052'), (.2, 'MEI', 'emo', 'HC-MOT-052'), (2., 'MEI', 'emo', 'HC-MOT-055'), (2.2, 'MEI', 'look', (900, 1000)), (3., 'LU', 'look', 'MEI'), (3.2, 'LU', 'gesture', 'HC-MOT-043')], sfx=[(.2, 'HC-SFX-032', -4)])
    s.shot('CU', on='LU', lines=[('LU', 'Again. Eat, before it gets cold.', dict(wait=.8, tone='quiet'))], do=[(0, 'LU', 'look', 'MEI'), (0, 'LU', 'emo', 'HC-MOT-062')], post=1.1)
    s.amb(FIRE, -4).amb(NIGHT, -7)
    return s


def s17():
    s = Sc('S17', 'Supper', 'HC-BG-017', 'ww1_lan_dem', 'hut', bg_opts=dict(mam=False))
    s.who('LU', LU, 'chieu-170', 1, 'sit_floor', V['LU'], emo='worried')
    s.who('PANG', PANG, 'chieu+140', -1, 'sit_floor', V['PANG'])
    s.who('MEI', MEI, 'chieu+410', -1, 'sit_floor', V['MEI'], emo='afraid')
    s.prop('HC-PRP-022', 'chieu-10', 893, z=30, kieu='mam')
    s.prop('HC-PRP-988', **CAN, t0='S2', t1='S3', tay=('run',), mau=('#7a6247',), moi=.42)
    s.shot('AT', at=(900, 750, 1.9), cam=PUSH, lines=[('PANG', 'The strap on my register is coming off. Would you mind, dear?', dict(wait=1.4))], do=[(0, 'PANG', 'look', 'LU'), ('L0', 'PANG', 'gesture', 'HC-MOT-028'), (0, 'LU', 'look', 'PANG')], sfx=[(.4, CHEW, -2)], post=.6)
    s.tell('She took the needle in her right hand. It was like watching somebody walk on their ears.', 'CU', on='LU', wait=.8, do=[(0, 'LU', 'look', 'PANG'), (.4, 'LU', 'look', (850, 1000)), ('L0', 'LU', 'emo', 'HC-MOT-057')], post=.4)
    s.hush('AT', None, 4.2, at=(960, 540, 1.), sfx=[(.4, NEEDLE, 0), (2., NEEDLE, 0)])
    s.shot('MCU', on='PANG', lines=[('PANG', 'Your sewing has got worse.', dict(wait=1.2, tone='quiet'))], do=[(0, 'PANG', 'look', (850, 940)), ('L0e-.2', 'PANG', 'look', 'LU')], post=1.)
    s.shot('CU', on='LU', lines=[('LU', 'Eat. Before it gets cold. If it gets cold, you will say I never looked after you.', dict(wait=1.3))], do=[(0, 'LU', 'look', (850, 1000)), ('L0', 'LU', 'look', 'PANG'), ('L0', 'LU', 'emo', 'HC-MOT-063')], post=.4)
    s.hush('CU', 'PANG', 3.2, do=[(0, 'PANG', 'look', 'LU'), (1.6, 'PANG', 'emo', 'HC-MOT-054')])
    s.shot('MCU', on='PANG', lines=[('PANG', 'That is her. That is exactly how she said it.', dict(wait=.3, tone='quiet')), ('PANG', 'When I got married, she made my coat. Right hand. Such beautiful work.', dict(wait=1.2, tone='quiet'))], do=[(0, 'PANG', 'look', 'LU'), ('L1', 'PANG', 'look', (1100, 700))], post=.6)
    s.shot('AT', at=(900, 750, 1.9), lines=[('PANG', 'Well. It is late. I am going home.', dict(wait=.7))], do=[(0, 'PANG', 'look', 'MEI'), ('L0e', 'MEI', 'gesture', 'HC-MOT-044')], post=.9)
    s.amb(FIRE, -5).amb(NIGHT, -8)
    s.quiet('S4e', 'S5e')
    return s


def s18():
    s = Sc('S18', 'Two', 'HC-BG-044', 'cq_dem_vay', 'yard', bg_opts=dict(troi='chieu', niem=False, cho=False))
    s.who('PANG', PANG, 1160, -1, 'stand', V['PANG'], hold={'f': ('HC-PRP-017', dict(khia=5))})
    s.who('NEIGH', NEIGH, 830, 1, 'stand', V['NEIGH'])
    s.shot('MS', on=['NEIGH', 'PANG'], lines=[('NEIGH', 'Well? Is it her, or is it not?', dict(wait=.7, tone='quiet'))], do=[(0, 'NEIGH', 'look', 'PANG'), (0, 'PANG', 'look', (1000, 1000))], post=.4)
    s.hush('CU', 'PANG', 3.2, do=[(0, 'PANG', 'look', (1060, 900)), (2.2, 'PANG', 'look', 'NEIGH')], sfx=[(1., TALLY, -3)])
    s.shot('MCU', on='PANG', lines=[('PANG', 'The register says two women. I counted two women.', dict(wait=.3))], do=[(0, 'PANG', 'look', 'NEIGH')], post=.4)
    s.shot('MS', on=['NEIGH', 'PANG'], lines=[('PANG', 'If anybody can count better than me, they can have the job.', dict(wait=.6))], do=[('L0', 'PANG', 'emo', 'HC-MOT-063'), ('L0e', 'NEIGH', 'look', (700, 1000))], sfx=[('L0e+.3', KNOCK, -4)], post=1.2)
    s.amb(NIGHT, -5).amb(FROGS, -7)
    return s.cut('snow')


def s19():
    s = house('S19', 'Unpicking', 'ww1_ben_cang', lu=(1000, 1, 'sit_table'), mei=(1290, -1, 'stand'), mua='dong')
    s.prop('HC-PRP-044', 1170, 893, z=10, gap=5)
    s.tell('All winter, no letter came. The shirts piled up. Every few nights, Lu took one apart, and sewed it again.', 'FS', on=['LU', 'MEI'], cam=PUSH, wait=.8, do=[(.4, 'LU', 'gesture', 'HC-MOT-067')], sfx=[(1., NEEDLE, -2), (4.5, NEEDLE, -2)], post=.6)
    s.talk(('MEI', 'It was finished. Why do you keep taking it apart?', dict(wait=.4, tone='quiet')),
           ('LU', 'When it is finished, I have to think.', dict(wait=1.1, tone='quiet')),
           ('LU', 'While it isn\'t finished, I don\'t.', dict(wait=.9, tone='quiet', frame='CU', post=1.6)), wide=None, every=20)
    s.amb(WIND, -2).amb(FIRE, -7)
    s.music(LOSS, -6, t0='S1', fade_in=2.)
    return s


def s20():
    s = Sc('S20', 'One side of the pole', 'HC-BG-044', 'cq_som_mai', 'yard', bg_opts=dict(troi='ngay', niem=False, cho=False))
    s.who('DOU', DOU, 330, 1, 'HC-MOT-068', V['DOU'], scale=1.06)
    s.who('MEI', MEI, 1130, -1, 'stand', V['MEI'])
    s.who('LU', LU, 1420, -1, 'stand', V['LU'])
    s.d['cast']['LU']['hidden'] = True
    s.shot('WS', on=['DOU', 'MEI'], dur=5., do=[(0, 'DOU', 'move', 830, dict(dur=4.4, gait='HC-MOT-068')), (1., 'MEI', 'look', 'DOU'), (1.4, 'MEI', 'emo', 'HC-MOT-059')], sfx=[(.3, DOG, -5)])
    s.shot('MCU', on='MEI', lines=[('MEI', 'One letter? Only one?', dict(wait=.7, tone='quiet'))], do=[(0, 'MEI', 'look', (760, 760)), ('L0', 'MEI', 'look', 'DOU'), ('L0', 'MEI', 'emo', 'HC-MOT-057')], post=.4)
    s.shot('MCU', on='DOU', lines=[('DOU', 'Ji broke his leg. He is coming home. He told me to say that first, before you could think anything stupid.', dict(wait=.3))], do=[(0, 'DOU', 'base', 'HC-MOT-016'), (0, 'DOU', 'look', 'MEI')], post=.4)
    s.shot('MCU', on='MEI', lines=[('MEI', 'And Bo?', dict(wait=1.3, tone='quiet'))], do=[(0, 'MEI', 'look', 'DOU'), (.3, 'MEI', 'emo', 'HC-MOT-055')], post=.4)
    s.shot('MS', on=['DOU', 'MEI'], lines=[('DOU', 'He asked me to write this one. So I wrote it. I can write now.', dict(wait=.8))], do=[(0, 'DOU', 'look', 'MEI'), ('L0+.4', 'DOU', 'gesture', 'HC-MOT-028'), ('L0+1.', 'MEI', 'gesture', 'HC-MOT-029'), ('L0+1.6', 'MEI', 'hold', {'n': ('HC-PRP-043', dict(mo=.3))})], post=.4)
    s.shot('MCU', on='DOU', lines=[('DOU', 'It is not for you, Mei. It is for her.', dict(wait=.7, tone='quiet'))], do=[(-.3, 'LU', 'show'), (0, 'DOU', 'look', 'MEI'), ('L0+1.4', 'DOU', 'look', 'LU')], post=1.4)
    s.amb(BIRDS, -3)
    s.music(WALK, -5, t1='S1', fade_in=.5)
    return s


def s21():
    s = Sc('S21', 'What do I call you?', 'HC-BG-036', 'cq_dem_vay', 'outdoor', bg_opts=dict(troi='dem'))
    s.who('BO', BO, 900, 1, 'sit_floor', V['BO'])
    s.who('LU', LU, 2100, -1, 'stand', V['LU'])
    s.d['cast']['LU']['hidden'] = True
    s.prop('HC-PRP-044', 1010, 893, z=10, gap=1)
    s.prop('HC-PRP-988', **CAN, t0='S2', t1='S3', tay=('phai', 'trai'), mau=('#b9a884', '#e0d3b0'))
    s.shot('FS', on=['BO'], dx=120, cam=PUSH, lines=[('BO', 'To the person who makes our shirts. Are you well? I am sorry. I do not know what to call you.', dict(wait=1.2, tone='quiet'))], do=[(0, 'BO', 'look', (1010, 860))], post=.8)
    s.shot('MCU', on='BO', lines=[('BO', 'My mother was right-handed.', dict(wait=.5, tone='quiet'))], do=[(0, 'BO', 'look', (1010, 860))], post=.4)
    s.shot('AT', at=(960, 540, 1.), lines=[('BO', 'When the first shirt came, I looked at the stitches, and I knew that she was gone.', dict(wait=.6, tone='quiet'))], post=1.4)
    s.shot('CU', on='BO', lines=[('BO', 'I have not told my brother. He tells everybody that Mother\'s shirts always fit.', dict(wait=.5, tone='quiet')), ('BO', 'I don\'t think he is wrong.', dict(wait=.9, tone='quiet'))], do=[(0, 'BO', 'look', (1420, 820)), ('L1', 'BO', 'emo', 'HC-MOT-062'), ('L1', 'BO', 'look', (1010, 860))], post=1.8)
    s.shot('MCU', on='BO', lines=[('BO', 'Thank you for what you said about the ground. She would have said that too.', dict(wait=.3, tone='quiet'))], do=[(0, 'BO', 'look', (1010, 860))], post=1.6)
    s.amb(FIRE, -7).amb(SNORE, -16)
    s.music(WALK, -7, fade_in=2.)
    return s.cut('letter')


def s22():
    s = camp('S22', 'The third shirt', 'med_lang_chieu', 'chieu', vang=True)
    s.who('BO', BO, 700, 1, 'stand', V['BO'])
    s.who('TAN', TAN, 1010, -1, 'sit_floor', V['TAN'], emo='tired')
    for i, c in enumerate(MEN):
        s.who('P%d' % i, c, 1240 + 170 * i, -1 if i != 1 else 1, 'sit_floor', None, y=884 - 6 * (i % 2), z=-10, emo='sad')
    s.prop('HC-PRP-044', 860, 893, z=10, gap=1)
    s.prop('HC-PRP-988', **CAN, t0='S1', t1='S2', tay=('trai', 'trai'), mau=('#e0d3b0', '#8a5342'))
    s.shot('WS', on=['BO', 'TAN'], cam=SLIDE, lines=[('BO', 'The third shirt, I gave away. We had prisoners by the river, and one of them was cold.', dict(wait=.8, tone='quiet'))], do=[(0, 'BO', 'look', 'TAN'), (0, 'TAN', 'look', (900, 1000))], post=.3)
    s.shot('AT', at=(960, 540, 1.), lines=[('BO', 'His own shirt was in rags. But the stitches in it were yours.', dict(wait=.7, tone='quiet'))], post=1.5)
    s.shot('MS', on=['BO', 'TAN'], lines=[('BO', 'We had no language in common. So I pointed at my collar, and he pointed at his.', dict(wait=.4, tone='quiet'))], do=[(0, 'BO', 'base', 'HC-MOT-007'), ('L0+1.8', 'BO', 'gesture', 'HC-MOT-030'), ('L0+2.6', 'TAN', 'look', 'BO'), ('L0+3.6', 'TAN', 'gesture', 'HC-MOT-030')], post=.5)
    s.shot('CU', on='TAN', lines=[('TAN', 'Mother.', dict(wait=1.4, tone='quiet'))], do=[(0, 'TAN', 'look', 'BO'), ('L0', 'TAN', 'emo', 'HC-MOT-055')], post=1.)
    s.shot('MCU', on='BO', lines=[('BO', 'It turned out that we did have one word.', dict(wait=.6, tone='quiet'))], do=[(0, 'BO', 'look', 'TAN'), (.2, 'BO', 'emo', 'HC-MOT-062')], post=2.)
    s.amb(RIVER, -5).amb(WIND, -5)
    s.music(WALK, -5, fade_in=.5)
    return s.cut('letter')


def s23():
    s = house('S23', 'How tall', 'cq_som_mai', lu=(1130, 1, 'stand'), mei=(860, 1, 'stand'), dou=(1430, -1))
    s.d['cast']['DOU']['scale'] = 1.06
    s.prop('HC-PRP-990', 1536, 640, z=-2, scale=.95, t0='S5+.8')
    s.shot('CU', on='LU', lines=[('LU', 'How tall? The boy. How tall was he?', dict(wait=1.2, tone='quiet'))], do=[(0, 'LU', 'look', 'DOU'), (0, 'LU', 'emo', 'HC-MOT-055')], post=.3)
    s.shot('MS', on=['LU', 'DOU'], lines=[('DOU', 'I was there. About... this tall. Big ears.', dict(wait=.5)), ('DOU', 'He looks at his feet when he walks.', dict(wait=.5, tone='quiet'))], do=[(0, 'DOU', 'look', 'LU'), (0, 'LU', 'look', 'DOU'), ('L0+1.4', 'DOU', 'set', dict(fw=1., fx=.30, fy=.88, hf='flat'), dict(dur=2.6, fade=.4))], post=.3)
    s.shot('CU', on='LU', lines=[('LU', 'He stood on a thorn when he was four.', dict(wait=.9, tone='quiet'))], do=[(0, 'LU', 'look', 'DOU'), ('L0', 'LU', 'emo', 'HC-MOT-052')], post=1.)
    s.shot('MCU', on='DOU', lines=[('DOU', 'After that, they marched them off. I don\'t know where to. I asked.', dict(wait=.4, tone='quiet'))], do=[(0, 'DOU', 'look', 'LU')], post=.6)
    s.shot('MCU', on='LU', lines=[('LU', 'He has got a shirt. Let them march.', dict(wait=1.3, tone='quiet'))], do=[(0, 'LU', 'look', (1522, 640)), ('L0', 'LU', 'emo', 'HC-MOT-063')], post=.6)
    s.shot('AT', at=(1450, 720, 2.5), dur=5.6, do=[(0, 'DOU', 'move', 1740, dict(dur=.1)), (0, 'LU', 'move', 1400, dict(dur=.1)), (1.6, 'LU', 'gesture', 'HC-MOT-066'), (0, 'LU', 'look', (1522, 640))], sfx=[(.9, WOOD, 3)])
    s.amb(FIRE, -7).amb(BIRDS, -8)
    s.quiet('S5', 'S5e')
    return s


def s24():
    s = Sc('S24', 'Name?', 'HC-BG-015', 'cq_ngay_gio', 'yard', bg_opts=dict(xuan=True))
    s.who('PANG', PANG, 650, 1, 'stand', V['PANG'], hold={'f': ('HC-PRP-017', dict(khia=5))})
    s.who('LU', LU, 930, -1, 'stand', V['LU'], emo='worried')
    s.who('MEI', MEI, 1110, -1, 'stand', V['MEI'])
    s.who('JI', JI, 1640, -1, 'stick', V['JI'], hold={'n': 'HC-PRP-019'})
    s.who('NEIGH', NEIGH, 440, 1, 'stand', V['NEIGH'])
    s.d['cast']['JI']['hidden'] = True
    s.shot('MLS', on=['PANG', 'MEI'], lines=[('PANG', 'New year, new register. Your name, please?', dict(wait=.9))], do=[(0, 'PANG', 'look', 'LU'), (0, 'LU', 'look', 'PANG'), ('L0e', 'NEIGH', 'look', 'LU')], post=1.7)
    s.shot('MLS', on=['LU', 'JI'], lines=[('JI', 'Mother! I\'m home! I brought half the road with me in this...', dict(wait=.5))], do=[(-.2, 'JI', 'show'), (0, 'JI', 'move', 1350, dict(dur=2., gait='HC-MOT-020')), ('L0', 'LU', 'face', 1), ('L0+.4', 'MEI', 'face', 1), ('L0+.4', 'LU', 'look', 'JI'), ('L0+.4', 'MEI', 'look', 'JI'), ('L0e', 'JI', 'look', 'LU'), ('L0e+.2', 'JI', 'emo', 'HC-MOT-059')], post=1.)
    s.hush('CU', 'JI', 3.6, do=[(0, 'JI', 'look', 'LU'), (.9, 'JI', 'look', (960, 760)), (2.2, 'JI', 'look', (1350, 780))])
    s.hush('CU', 'LU', 2.6, emo='afraid', do=[(0, 'LU', 'look', 'JI')])
    s.shot('MCU', on='PANG', lines=[('PANG', 'I asked for a name.', dict(wait=.5, tone='quiet'))], do=[(0, 'PANG', 'look', 'JI')], post=.6)
    s.shot('MCU', on='JI', lines=[('JI', 'She is my mother. What kind of a question is that?', dict(wait=.8)), ('NEIGH', 'She does not sound like your mother.', dict(wait=.3))], do=[(0, 'JI', 'look', 'PANG'), ('L0', 'JI', 'emo', 'HC-MOT-063'), ('L1', 'JI', 'look', 'NEIGH')], post=.3)
    s.shot('MCU', on='JI', lines=[('JI', 'I have been in the army for two years. I don\'t sound like me either.', dict(wait=.3)), ('JI', 'Mother, I am nearly dead. For lack of food.', dict(wait=.9))], do=[(0, 'JI', 'look', 'NEIGH'), ('L1', 'JI', 'look', 'LU'), ('L1', 'JI', 'emo', 'HC-MOT-062')], post=.7)
    s.shot('MS', on=['LU', 'JI'], lines=[('LU', 'Then eat. Before it gets cold.', dict(wait=1.3))], do=[(0, 'LU', 'look', 'JI'), (.1, 'LU', 'emo', 'HC-MOT-055'), ('L0', 'LU', 'emo', 'HC-MOT-052')], post=2.)
    s.amb(CROWD, -9, t1='S2').amb(BIRDS, -4)
    s.quiet('S2', 'S3e')
    return s.cut('egrets')


def s25():
    s = marsh('S25', 'It always goes first', 'med_lang_chieu', mua='sen', troi='trua')
    s.who('DOU', DOU, 820, 1, 'sit_floor', V['DOU'], scale=1.06)
    s.who('C1', 'HC-CHR-026', 1080, -1, 'sit_floor', V['C1'])
    s.who('C2', 'HC-CHR-022', 1290, -1, 'stand', V['C2'])
    s.crowd(FOLK, 5, 1400, 1840, 874, 898, ['HC-MOT-010'], faces=-1, seed=19, s0=.93, s1=.99, dim=.08)
    s.tell('Bo came home two harvests later. Lu went on making her shirts in pairs. Now Dou carried both of them, and asked for a tall boy with big ears.', 'WS', on=['DOU', 'C2'], cam=SLIDE, wait=.6, post=.5)
    s.shot('MS', on=['DOU', 'C1'], lines=[('DOU', 'Right. What goes first?', dict(wait=.3)), ('C1', 'Are you well?', dict(wait=.4))], do=[(0, 'DOU', 'look', 'C1'), ('L0', 'DOU', 'emo', 'HC-MOT-052'), (0, 'C1', 'look', 'DOU')])
    s.shot('MCU', on='DOU', lines=[('DOU', 'I know that one. And in the middle? What do you really want to tell them?', dict(wait=.4))], do=[(0, 'DOU', 'look', 'C1'), (.1, 'DOU', 'gesture', 'HC-MOT-031')], sfx=[(.6, WOOD, 0)], post=1.2)
    s.amb(MARSH, -1)
    s.music(WALK, -4, fade_in=.8)
    return s.cut('earth')


def s26():
    s = Sc('S26', 'Kept', None, 'ww1_lan_dem', 'room')
    s.prop('HC-PRP-043', 900, 700, z=5, scale=3.4, mo=0., mat=1, t1='S1')
    s.prop('HC-PRP-043', 900, 700, z=5, scale=3.4, mo=.7, mat=2, buoc=False, t0='S1')
    s.tell(['In 1975, two real letters were found in a grave near that marsh. Ink on wood, from two brothers in the army of Qin.', 'They ask if Mother is well. They ask for money, and for summer clothes.'], 'AT', at=(960, 600, 1.35), cam=PULL, wait=.9, post=.7)
    s.tell(['Nobody knows if those two came home. But somebody kept their letters for the rest of his life.', 'And took them with him.'], 'AT', at=(960, 600, 1.15), cam=PUSH, wait=.6, post=7.4)
    s.text('THE END', 'E-5', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-4.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(MARSH, -14)
    return s


def film():
    scenes = respell([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)], SAY)
    return make('CQ-03', 'The Wrong Hand', scenes, score=[dict(id=CLOSE, t0='S26', t1='S26e', gain=-1, fade_in=2., fade_out=3.)],
                chapters=[('One thing wrong', 'S1'), ('Urgent, urgent, urgent', 'S2'), ('Two women', 'S4'), ('It fits', 'S7'), ('Behind the mulberry trees', 'S9'), ('Two the same', 'S11'), ('The hen', 'S14'), ('Supper', 'S17'),
                          ('One letter', 'S20'), ('It always goes first', 'S25')])


THUMB = dict(scene='S7', at=16.6, text='WHO IS|SHE?', side='left', zoom=1.3, dx=270, dy=60)
SEO = dict(
    title='A Soldier Looked at His Mother\'s Stitches and Said Nothing',
    alt_titles=['The Wrong Hand | A Story from Ancient China', 'She Sewed Shirts for Two Soldiers She Had Never Met', 'The Oldest Letters Home in China, and One Secret'],
    description="""224 BC. Two brothers in the army of Qin are running out of clothes. The army does not give them shirts, so they do what soldiers did: they write home to their mother, on wood, and ask for money and summer clothes.

The letters are carried by Dou, seventeen, who walks two weeks through a marsh and cannot read a word of what he carries. He brings the shirts back too. The shirts fit. The brothers are delighted. Only one of them looks at the stitches a little too long.

At home there are two women in a mud house, and a headman who counts them every time he visits. In the state of Qin, everybody is a line in a register, and five households pay for one lie.

The Wrong Hand is an animated short film set in the last years of the Warring States period. It was inspired by two real letters on wood, written by two brothers in the Qin army and found in a grave at Shuihudi in 1975. They are among the oldest private letters ever found in China. They ask if their mother is well, and they ask for summer clothes. The characters in this film are not those brothers. Dou, Lu, Mei, Bo and Ji are fiction.

A war film where you never see the war. Only what gets sent home from it.

New animated history stories on this channel. Subscribe if you like the people history forgot to write down.""",
    keywords=['ancient china story', 'warring states period', 'qin dynasty', 'qin army', 'letters from soldiers', 'shuihudi', 'animated history', 'stickman animation', 'animated short film', 'historical short film', 'emotional short film', 'plot twist story',
              'untold history', 'chinese history', 'family story', 'stick figure film'],
    hashtags=['#AncientChina', '#AnimatedShortFilm', '#History', '#Stickman'],
    playlist='Stickman Historical Cinema: Warring States China',
    pinned_comment='Would you have told Ji? Or let him keep his mother\'s shirts?')
