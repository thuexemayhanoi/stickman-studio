"""One More Day. English film from historical/films/MED-05.film.txt. A blind guide who has never lost anybody gets a salt caravan lost, and the dune behind the camp never changes."""
from ..costumes import BOWL, DUNE, ELDER, GIRL, GUIDE, HEM, LAKE, MERCHANT, PLAIN, SEAT, SHAWL, SHEET, SLAB, SLOPE, TRADER
from ..kit import CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from .med_01 import dress

MUSA, MINER, TARIQ, OMAR, BUYER = GUIDE, 'HC-CHR-074', MERCHANT, 'HC-CHR-160', TRADER
V = dict(MUSA='EN-13', ZINA='EN-30', TARIQ='EN-05', BAKO='EN-02', OMAR='EN-15', OLD='EN-14', MAN='EN-09', WOMAN='EN-21', BUYER='EN-03')
KIEU = dict(BAKO='7', BAKO2='7', OLD='2', RIDER='5', MAN='9', WOMAN='11', M1='4', M2='8', M3='0', M4='10')
FLIES, PICK, CAMEL, GRASS, FIRE, SAND, ROCK, HIT, HEART, BREATH = (f'HC-SFX-{n:03d}' for n in (113, 66, 117, 118, 131, 74, 39, 63, 60, 61))
SIP, CLOTH, PAPER, ROOST, CROWD, GULP, MARKET, WIND, LAUGH, WRITE, PANT, COUGH = (f'HC-SFX-{n:03d}' for n in (130, 40, 73, 101, 71, 130, 158, 28, 154, 76, 155, 8))
NGONI, TENSE, SOFT, COMIC, QUIET, LOSS, HEARTH, NAMES = (f'HC-MUS-{n:03d}' for n in (32, 62, 20, 63, 19, 75, 61, 64))
SIT, KNEEL, DOWN, WADE = 'HC-MOT-009', 'HC-MOT-008', 'HC-MOT-137', 'HC-MOT-082'
SKIN = lambda d=.8: {'n': ('HC-PRP-062', dict(chi='bau', day_=d))}
LID = {'n': ('HC-PRP-062', dict(chi='nap'))}
CUP = {'n': (BOWL, {})}
CLOTH_IN_HAND = {'f': (SHAWL, dict(way='hand'))}


def lid(s, x, t0=0, t1='E', y=826, k=1.75):
    s.prop('HC-PRP-062', x, y, z=6, scale=k, chi='nap', t0=t0, t1=t1)


def sit(s, x, f=1, t0=0, t1='E'):
    """Musa sits on a rolled blanket."""
    s.prop(SEAT, x - 34 * f, 904, z=-1, t0=t0, t1=t1)


BOARD = {'f': ('HC-PRP-062', dict(chi='bang', cot=.6))}


def salt(id, title, look, troi, **o):
    return Sc(id, title, 'HC-BG-056', look, 'outdoor', bg_opts=dict(troi=troi, **o))


def dunes(id, title, look, troi, **o):
    return Sc(id, title, DUNE, look, 'outdoor', bg_opts=dict(troi=troi, **{'doan': False, **o}))


def early(id, title, look, troi, **o):
    """Before the storm the caravan is somewhere else: no big dune yet."""
    return Sc(id, title, PLAIN, look, 'outdoor', bg_opts=dict(troi=troi, **{'doan': False, **o}))


def camp(id, title, look='ww1_lan_dem', **o):
    return dunes(id, title, look, 'dem', trai=True, lua=True, **o).amb(FIRE, -8).amb(SAND, -8)


def walata(id, title, look, troi, **o):
    return Sc(id, title, 'HC-BG-058', look, 'outdoor', bg_opts=dict(troi=troi, **o))


def men(s, n, x0, x1, bases=(SIT, KNEEL), seed=5, y=(866, 892), **k):
    return s.crowd([MINER], n, x0, x1, *y, list(bases), seed=seed, s0=.86, s1=.98, dim=.1, **k)


def sleepers(s, *xs):
    """Men lying asleep side by side, never across one another."""
    for n, x in enumerate(xs):
        s.who(f'M{n + 1}', MINER, x, 1, DOWN)


def s1():
    s = salt('S1', 'A town of salt', 'cq_ngay_gio', 'trua')
    s.shot('WS', at=(960, 560, 1.02), cam=PUSH, lines=[('KE', 'In the middle of the Sahara, there was a town built out of salt. Salt walls. Salt floors. Even the mosque was made of salt.', dict(wait=.7))], sfx=[(1., PICK, -6)], post=.4)
    s.who('MUSA', MUSA, 1010, 1, 'HC-MOT-004', V['MUSA'], hidden=True)
    s.shot('MS', on='MUSA', cam=PUSH, lines=[('KE', 'And there was a guide who had crossed that desert sixty times. He was blind, and he had never lost anybody.', dict(wait=.3))], do=[(0, 'MUSA', 'show')])
    s.shot('WS', at=(1080, 560, 1.22), lines=[('KE', 'This is the story of the time he got lost.', dict(wait=.6))], post=4.2)
    s.card('ONE MORE DAY', 'The Sahara, about 1352', 'E-4.2', 'E')
    s.amb(WIND, -5).amb(FLIES, -10)
    s.music(NGONI, -2, fade_in=.5)
    return s


def s2():
    s = salt('S2', 'Eating the wall', 'cq_ngay_gio', 'trua', nguoi=False)
    s.crowd([MINER], 4, 1310, 1700, 800, 846, ['HC-MOT-010', 'HC-MOT-016'], faces=-1, seed=4, s0=.50, s1=.62, dim=.30)
    s.who('OLD', MINER, 760, 1, SIT, V['OLD'])
    s.who('BAKO', MINER, 1120, -1, 'stand', V['BAKO'])
    s.place('Taghaza, the salt mines')
    s.tell(['The only people who lived there were slaves, who dug the salt. The water was bad, and the food came by camel, when it came. Only the flies were doing well.', 'Salt was cheap in that town. People were cheaper.'], 'WS', at=(930, 650, 1.15), cam=PUSH, sfx=[(.6, PICK, -4), (3.4, PICK, -6)], post=.4)
    s.talk(('OLD', 'Is there any water left, Bako?', dict(emo='tired')),
           ('BAKO', 'No. There is salt. You could lick the wall, grandfather.', dict(emo='tender', post=.5)),
           ('OLD', 'And when I have eaten the house, where do I sleep?', dict(emo='smile', hear='smile', post=1.)), wide=None, every=9)
    s.amb(FLIES, -4).amb(WIND, -9)
    return s


def s3():
    s = salt('S3', 'Names or numbers', 'med_lang_chieu', 'chieu', nguoi=False)
    men(s, 11, 1330, 1800, ('HC-MOT-010', 'HC-MOT-016'), seed=3, faces=-1)
    s.who('OMAR', OMAR, 640, 1, 'stand', V['OMAR'], hold=BOARD)
    s.who('TARIQ', TARIQ, 930, -1, 'stand', V['TARIQ'])
    s.who('BAKO', MINER, 1240, -1, 'stand', V['BAKO'])
    s.tell('Tariq was a merchant. He bought two things that day, and he counted them in the same voice.', 'WS', at=(1000, 640, 1.12), cam=PUSH, sfx=[(.6, CAMEL, -8)], do=[(1., 'TARIQ', 'face', 1), (4., 'TARIQ', 'gesture', 'HC-MOT-030')], post=.2)
    s.talk(('TARIQ', 'Forty slabs of salt. Twelve men.', dict(emo='calm', to='OMAR', do=[(0, 'TARIQ', 'face', -1)])),
           ('OMAR', 'The men, sir. Do I write names, or numbers?', dict(emo='doubt', to='TARIQ', sfx=[(.2, WRITE, 0)])),
           ('TARIQ', 'Numbers. It is quicker.', dict(emo='firm', to='OMAR', post=.6)),
           ('OMAR', 'Even the slabs of salt have their own marks, sir.', dict(emo='calm', to='TARIQ', post=.9)),
           ('TARIQ', 'Numbers.', dict(emo='firm', to='OMAR', post=.4)), wide=None, every=9)
    s.hush('MCU', 'BAKO', 2.6, emo='firm', do=[(0, 'BAKO', 'look', 'TARIQ')])
    s.amb(WIND, -8).amb(CAMEL, -14)
    return s


def s4():
    s = salt('S4', 'Half price', 'med_lang_chieu', 'chieu', nguoi=False)
    s.who('MUSA', MUSA, 960, 1, 'HC-MOT-004', V['MUSA'])
    s.who('ZINA', GIRL, 760, 1, 'stand', V['ZINA'])
    s.who('TARIQ', TARIQ, 1260, -1, 'stand', V['TARIQ'])
    s.tell('Musa had one dead eye and one cloudy one. He was led by his granddaughter, Zina, who was a very good pair of eyes, and a very bad liar.', 'WS', at=(1000, 650, 1.18), cam=PUSH, sfx=[(.4, SAND, -4)], post=.3)
    s.talk(('MUSA', 'You are waving your hand in front of my face, sir. Please stop.', dict(emo='calm', to='TARIQ', do=[(0, 'TARIQ', 'gesture', 'HC-MOT-199')], hear='surprised', post=.5)),
           ('TARIQ', 'I am paying a hundred pieces of gold for a blind man?', dict(emo='surprised', to='MUSA')),
           ('MUSA', 'My eyes have been across this sand sixty times. They are worn out. My nose is fine.', dict(emo='calm', to='TARIQ', post=.4)),
           ('TARIQ', 'And if you get lost?', dict(emo='worried', to='MUSA')),
           ('MUSA', 'You have two good eyes, sir. You lead. I will come along for half price.', dict(emo='smile', to='TARIQ', hear='doubt', post=1.1)), wide=None, every=9)
    s.shot('MCU', on='ZINA', dur=2., do=[(0, 'ZINA', 'emo', 'HC-MOT-052'), (.6, 'ZINA', 'gesture', 'HC-MOT-228')])
    s.amb(WIND, -8)
    s.music(NGONI, -7, fade_in=1.)
    return s.cut('sand')


def s5():
    s = early('S5', 'The lid', 'ww1_lan_dem', 'dem', trai=False).amb(FIRE, -8)
    s.vfx('HC-VFX-076', 800, 902, z=-2, scale=.42)
    s.prop('HC-PRP-062', 1100, 902, z=1, scale=.8, chi='ca')
    men(s, 4, 60, 270, seed=8, faces=1)
    s.who('BAKO', MINER, 370, 1, SIT, V['BAKO'])
    s.who('OLD', MINER, 210, 1, SIT, V['OLD'], z=3)
    s.who('ZINA', GIRL, 500, 1, SIT, V['ZINA'])
    sit(s, 610, 1)
    s.who('MUSA', MUSA, 610, 1, SIT, V['MUSA'])
    s.who('TARIQ', TARIQ, 955, -1, 'stand', V['TARIQ'], hold=CUP)
    s.who('OMAR', OMAR, 1330, -1, SIT, V['OMAR'])
    s.place('The first night')
    s.tell(['Ahead of them were ten nights without a well. So the water was measured in the lid of a gourd.', 'First the merchant. Then the clerk, then the guide. The twelve men drank last.'], 'WS', at=(700, 690, 1.30), cam=PUSH, sfx=[(4., SIP, -4), (7., SIP, -6)], do=[(4.6, 'TARIQ', 'gesture', 'HC-MOT-083'), ('E', 'TARIQ', 'drop'), ('E', 'BAKO', 'hold', CUP), ('E-.6', 'BAKO', 'gesture', 'HC-MOT-083')], post=.4)
    s.talk(('ZINA', 'Why do the thirstiest people drink last?', dict(emo='doubt', to='TARIQ')),
           ('TARIQ', 'They are used to it.', dict(emo='calm', to='ZINA', post=.6)),
           ('MUSA', 'Nobody gets used to being thirsty. People get used to not mentioning it.', dict(emo='calm', to='TARIQ', post=.8)), wide=None, every=9)
    s.shot('AT', at=(500, 700, 1.75), dur=4., do=[(0, 'BAKO', 'hold', CUP), (0, 'BAKO', 'look', 'OLD'), (0, 'BAKO', 'face', -1), (.4, 'BAKO', 'gesture', 'HC-MOT-028'), (-1.4, 'OLD', 'gesture', 'HC-MOT-083'), (1.5, 'BAKO', 'drop'), (1.5, 'OLD', 'hold', CUP)], sfx=[(1.2, SIP, -4)])
    s.music(QUIET, -6, fade_in=1.)
    return s


def s6():
    s = early('S6', 'The man with no wife', 'ww1_binh_minh', 'rang')
    s.prop('HC-PRP-061', 330, 902, z=1, so=1, muoi=0.)
    s.who('RIDER', MINER, 610, 1, 'stand')
    s.who('TARIQ', TARIQ, 900, -1, 'stand', V['TARIQ'])
    s.who('MUSA', MUSA, 760, -1, 'HC-MOT-004', V['MUSA'], hidden=True)
    s.who('ZINA', GIRL, 1000, -1, 'stand', V['ZINA'], hidden=True)
    s.tell(['There was a custom on that road. One rider went ahead with a letter, so that the people of Walata would come out to meet the caravan with water.', 'If he got lost, nobody came.'], 'WS', at=(640, 640, 1.3), cam=PUSH, sfx=[(.6, CAMEL, -4)], post=.2)
    s.shot('MCU', on='TARIQ', lines=[('TARIQ', 'Four days out! Tell them to come four days out! And to bring a lot of it!', dict(wait=.3))], do=[(0, 'TARIQ', 'look', 'RIDER'), (0, 'TARIQ', 'emo', 'HC-MOT-063'), (.6, 'TARIQ', 'gesture', 'HC-MOT-030')], post=.4)
    s.shot('MS', on=['RIDER', 'MUSA'], lines=[('KE', 'Then Musa put his mouth to the rider’s ear, and said something short. The wind took it.', dict(wait=.6))], do=[(0, 'TARIQ', 'hide'), (0, 'MUSA', 'show'), (.4, 'MUSA', 'gesture', 'HC-MOT-200'), (3.4, 'RIDER', 'emo', 'HC-MOT-059'), (4.8, 'RIDER', 'gesture', 'HC-MOT-038')], sfx=[(1., WIND, 4)], post=.8)
    s.talk(('ZINA', 'What did you say to him?', dict(emo='doubt', to='MUSA', do=[(0, 'ZINA', 'show'), (0, 'RIDER', 'hide'), (0, 'MUSA', 'face', 1)])),
           ('MUSA', 'I asked about his wife.', dict(emo='calm', to='ZINA')),
           ('ZINA', 'He hasn’t got a wife.', dict(emo='doubt', to='MUSA', post=.4)),
           ('MUSA', 'Then it was a short conversation.', dict(emo='smile', to='ZINA', post=1.)), wide=None, every=9)
    s.amb(WIND, -6)
    s.music(NGONI, -5, fade_in=1.)
    return s


def s7():
    s = early('S7', 'One mile', 'ww1_lan_dem', 'dem', trai=False).amb(FIRE, -4)
    s.vfx('HC-VFX-076', 645, 902, z=-2, scale=.42)
    sit(s, 440, 1)
    s.who('MUSA', MUSA, 440, 1, SIT, V['MUSA'])
    s.who('BAKO', MINER, 850, -1, SIT, V['BAKO'])
    s.who('ZINA', GIRL, 215, 1, DOWN, V['ZINA'])
    s.place('The third night')
    s.shot('WS', at=(600, 710, 1.45), dur=3.6, cam=PUSH, sfx=[(.6, COUGH, -14)])
    s.talk(('BAKO', 'The girl. Where is her mother?', dict(emo='calm', tone='quiet', post=.8)),
           ('MUSA', 'She crossed with another caravan. She got weak. The owner said, it is still far. Leave her here.', dict(emo='sad', tone='quiet', post=.8)),
           ('MUSA', 'We found her under a bush. She was facing the well.', dict(emo='sad', tone='quiet', frame='CU', post=1.4)),
           ('BAKO', 'How far was it?', dict(emo='sad', tone='quiet')),
           ('MUSA', 'One mile.', dict(emo='calm', tone='quiet', post=2.2)),
           ('BAKO', 'And the owner?', dict(emo='firm')),
           ('MUSA', 'Rich. A guide can know every grain of this sand. It helps nobody, if the man who holds the water is not afraid.', dict(emo='firm', tone='quiet', post=1.4)), wide=None, every=9)
    return s


def s8():
    s = early('S8', 'Hold hands', 'med_lang_chieu', 'chieu', bao=.75)
    s.prop('HC-PRP-061', 1420, 902, z=1, so=2, nam=1.)
    men(s, 5, 330, 640, (KNEEL,), seed=11, faces=1)
    s.who('OMAR', OMAR, 780, 1, KNEEL, V['OMAR'])
    s.who('TARIQ', TARIQ, 1000, -1, KNEEL, V['TARIQ'])
    s.who('BAKO', MINER, 620, 1, KNEEL, V['BAKO'], z=3)
    s.who('MUSA', MUSA, 160, 1, KNEEL, V['MUSA'])
    s.who('ZINA', GIRL, 265, 1, KNEEL, V['ZINA'])
    s.vfx('HC-VFX-039', 0, 0, screen=True, z=70, t0='S3', t1='E', opts=dict(storm=(-2.2, 13.), glim=False, horizon=240))
    s.tell('On the fourth night, the sky turned yellow. Then brown.', 'WS', at=(960, 620, 1.1), do=[(0, 'OMAR', 'emo', 'HC-MOT-057'), (0, 'BAKO', 'emo', 'HC-MOT-057')], sfx=[(.2, WIND, 8), (1., CLOTH, 4)], post=.2)
    s.talk(('OMAR', 'The water! Sir! The water!', dict(emo='afraid', tone='shout', to='TARIQ', sfx=[(0, WIND, 8)])),
           ('TARIQ', 'The papers! Hold on to the papers!', dict(emo='afraid', tone='shout', to='OMAR', sfx=[(0, CLOTH, 6)], post=.3)),
           ('BAKO', 'Hold hands! If you can’t find a hand, take a foot!', dict(emo='firm', tone='shout', to='TARIQ', sfx=[(0, WIND, 8)], do=[(.5, k, 'set', dict(nw=1., nx=.34, ny=.30, hn='fist')) for k in ('MUSA', 'ZINA', 'BAKO', 'OMAR', 'TARIQ')], post=1.)), wide=None, every=9)
    s.shot('WS', at=(960, 560, 1.), dur=2.4, sfx=[(0, WIND, 2)])
    s.amb(WIND, 2).amb(SAND, -2)
    s.music(TENSE, -4, fade_in=.5)
    return s


def s9():
    s = dunes('S9', 'Strange sand', 'cq_som_mai', 'rang')
    s.who('MUSA', MUSA, 880, 1, KNEEL, V['MUSA'])
    s.who('ZINA', GIRL, 745, 1, 'stand', V['ZINA'])
    s.who('TARIQ', TARIQ, 1190, -1, 'stand', V['TARIQ'])
    s.shot('WS', at=(960, 600, 1.05), cam=PUSH, lines=[('KE', 'In the morning, two skins of water were gone. All the papers were safe.', dict(wait=.8)), ('KE', 'The desert was brand new. There was not a track on it. Musa picked up some sand, and smelled it.', dict(wait=.7))], do=[('L1', 'MUSA', 'gesture', 'HC-MOT-211')], sfx=[('L1+1', SAND, 0)], post=1.)
    s.talk(('TARIQ', 'Well?', dict(emo='worried', to='MUSA', post=.4)),
           ('MUSA', 'This is strange sand.', dict(emo='worried', to='TARIQ')),
           ('TARIQ', 'What does that mean?', dict(emo='afraid', to='MUSA')),
           ('TARIQ', 'Are we lost?', dict(emo='afraid', to='MUSA', frame='CU')),
           ('MUSA', 'You said lost, sir. I said strange.', dict(emo='calm', to='TARIQ', post=.6)),
           ('MUSA', 'It means, drink slowly.', dict(emo='firm', to='TARIQ', post=.8)), wide=None, every=9)
    s.shot('MS', on=['ZINA', 'MUSA'], lines=[('KE', 'Zina looked around, and opened her mouth. Her grandfather squeezed her hand. She closed it again.', dict(wait=.5))], do=[(.3, 'ZINA', 'emo', 'HC-MOT-059'), (2.6, 'MUSA', 'face', -1), (2.8, 'MUSA', 'gesture', 'HC-MOT-028'), (2.9, 'ZINA', 'gesture', 'HC-MOT-028'), (3.2, 'ZINA', 'look', 'MUSA'), (4.4, 'ZINA', 'emo', 'HC-MOT-056')], post=.8)
    s.amb(SAND, -4)
    return s


def s10():
    s = dunes('S10', 'Sand behind the sand', 'cq_ngay_gio', 'trua')
    s.who('ZINA', GIRL, 1290, -1, 'stand', V['ZINA'], y=560, scale=.5)
    s.who('MUSA', MUSA, 760, 1, 'HC-MOT-004', V['MUSA'])
    s.who('TARIQ', TARIQ, 520, 1, 'stand', V['TARIQ'])
    s.who('BAKO', MINER, 1010, 1, 'stand', V['BAKO'])
    s.tell('He sent her up the big dune, to look. She looked for a long time.', 'WS', at=(960, 560, 1.02), sfx=[(1., WIND, 0)], do=[(0, 'ZINA', 'face', 1), (4.6, 'ZINA', 'face', -1)], post=.4)
    s.shot('AT', at=(1290, 500, 3.), lines=[('MUSA', 'What do you see?', dict(wait=.3)), ('ZINA', 'Sand.', dict(wait=1.2)), ('MUSA', 'And behind the sand?', dict(wait=.4)), ('ZINA', 'More... sand.', dict(wait=1.3))], do=[(0, 'ZINA', 'emo', 'HC-MOT-056'), (0, 'BAKO', 'hide')], sfx=[('L2e', HEART, -2)], post=.4)
    s.shot('MCU', on='TARIQ', lines=[('TARIQ', 'Useless! Both of them!', dict(wait=.3))], do=[(0, 'TARIQ', 'emo', 'HC-MOT-058'), (0, 'BAKO', 'show')], post=.4)
    s.shot('MS', on='ZINA', lines=[('KE', 'While she said it, she was twisting the end of her scarf.', dict(wait=.3))], do=[(0, 'BAKO', 'hide'), (0, 'ZINA', 'set', dict(kieu='1', nw=1., nx=.15, ny=.50, hn='fist', fw=1., fx=.17, fy=.42, hf='fist'), dict(fade=.01)), *[(.6 + .7 * n, 'ZINA', 'set', dict(nx=.15 + .025 * (n % 2), ny=.50 - .02 * (n % 2), fx=.17 - .025 * (n % 2), fy=.42 + .015 * (n % 2)), dict(fade=.5)) for n in range(5)], (.2, 'ZINA', 'emo', 'HC-MOT-056')], sfx=[(.6, CLOTH, -6)], post=.3)
    s.tell('Bako noticed the scarf.', 'CU', on='BAKO', wait=.5, do=[(0, 'BAKO', 'show'), (0, 'BAKO', 'look', (1290, 400)), (1.2, 'BAKO', 'emo', 'HC-MOT-061')], post=1.4)
    s.amb(WIND, -5)
    s.music(NGONI, -7, t0='S1', fade_in=1.)
    return s


def s11():
    s = dunes('S11', 'One thing', 'cq_ngay_gio', 'trua')
    s.prop('HC-PRP-061', 1330, 902, z=1, so=1, t0=0, t1='S3+.7')
    s.prop('HC-PRP-061', 1330, 902, z=1, so=1, roi=True, t0='S3+1.')
    s.prop('HC-PRP-061', 1330, 902, z=1, so=1, muoi=0., t0='S3+.7', t1='S3+1.')
    for n in range(7):
        s.prop(SLAB, 1318 - n, 806 + 96 * ((n + 1) / 7) ** 2, z=2, scale=.8, rot=-1.2 * n, t0=f'S3+{.7 + n / 24:.3f}', t1=f'S3+{.7 + (n + 1) / 24:.3f}' if n < 6 else 'S3+1.')
        s.prop(SHAWL, 1490 + 3 * n, 800 + 100 * ((n + 1) / 7) ** 2, z=2, scale=.62, way='over', c='#8f2f22', t0=f'S3+{.7 + n / 24:.3f}', t1=f'S3+{.7 + (n + 1) / 24:.3f}' if n < 6 else 'E')
    s.who('OLD', MINER, 520, 1, 'HC-MOT-133', V['OLD'])
    s.who('BAKO', MINER, 735, -1, 'squat', V['BAKO'])
    s.who('TARIQ', TARIQ, 900, -1, 'stand', V['TARIQ'])
    s.who('MUSA', MUSA, 1120, -1, 'HC-MOT-004', V['MUSA'])
    s.place('The sixth day')
    s.tell('On the sixth day, the old man fell down. Tariq looked at him. Then he looked at the salt. You could see him counting.', 'WS', at=(960, 640, 1.1), cam=PUSH, sfx=[(1., HIT, -4)], do=[(3.6, 'TARIQ', 'face', 1), (5.6, 'TARIQ', 'gesture', 'HC-MOT-202')], post=.5)
    s.shot('MCU', on='BAKO', lines=[('BAKO', 'He weighs less than your salt, sir.', dict(wait=.6))], do=[(0, 'BAKO', 'emo', 'HC-MOT-058'), (0, 'BAKO', 'look', 'TARIQ')], post=1.)
    s.shot('MCU', on='MUSA', lines=[('MUSA', 'This is my camel. It can carry one thing.', dict(wait=.3))], do=[(0, 'MUSA', 'face', 1), (0, 'MUSA', 'emo', 'HC-MOT-063')], post=.6)
    s.shot('WS', at=(1150, 700, 1.4), dur=3., do=[(0, 'MUSA', 'face', 1), (.35, 'MUSA', 'gesture', 'HC-MOT-028'), (.8, 'TARIQ', 'emo', 'HC-MOT-059')], sfx=[(.9, ROCK, 6), (1., HIT, 2)])
    s.talk(('TARIQ', 'That was thirty pieces of gold! That comes out of your wages!', dict(emo='angry', to='MUSA', act='point', do=[(0, 'MUSA', 'face', -1)])),
           ('MUSA', 'Take it out. I am keeping a bill for you as well.', dict(emo='calm', to='TARIQ', post=1.)), wide=None, every=9)
    s.amb(WIND, -6).amb(SAND, -8)
    return s


def s12():
    s = dunes('S12', 'The lake', 'cq_ngay_gio', 'trua')
    s.who('TARIQ', TARIQ, 560, 1, 'stand', V['TARIQ'])
    s.who('MUSA', MUSA, 330, 1, 'HC-MOT-004', V['MUSA'])
    s.who('BAKO', MINER, 300, 1, 'stand', V['BAKO'], hidden=True)
    s.vfx(LAKE, 0, 0, z=-60, t0='S2', t1='S3')
    s.place('The seventh day')
    s.shot('MS', on=['MUSA', 'TARIQ'], lines=[('TARIQ', 'That dune. We saw that dune yesterday!', dict(wait=.5))], do=[(0, 'TARIQ', 'emo', 'HC-MOT-061'), (.4, 'TARIQ', 'gesture', 'HC-MOT-030')], post=.2)
    s.shot('MCU', on='MUSA', lines=[('MUSA', 'They all look alike, sir. It is one big family.', dict(wait=.3))], do=[(0, 'MUSA', 'look', 'TARIQ')], post=.8)
    s.shot('WS', at=(960, 540, 1.), lines=[('KE', 'And then, that afternoon, he saw a lake.', dict(wait=.6))], do=[(1.6, 'TARIQ', 'move', 900, dict(gait='HC-MOT-021')), (0, 'MUSA', 'hide')], sfx=[(1., 'HC-SFX-109', 0)], post=2.)
    s.shot('MCU', on='TARIQ', lines=[('TARIQ', 'It is so cold. Drink! Everybody, drink!', dict(tone='laugh', wait=.8))], do=[(0, 'TARIQ', 'base', KNEEL), (0, 'TARIQ', 'emo', 'HC-MOT-052'), (.3, 'TARIQ', 'gesture', 'HC-MOT-211'), (0, 'BAKO', 'show'), (0, 'BAKO', 'move', 780, dict(gait='HC-MOT-021', dur=2.4))], sfx=[(.4, SAND, 4)], post=.6)
    s.talk(('BAKO', 'Get up. That is sand.', dict(emo='firm', to='TARIQ', post=1.2)),
           ('TARIQ', 'Why didn’t you leave me here?', dict(emo='tired', to='BAKO', tone='quiet', post=.5)),
           ('BAKO', 'I was asking myself the same thing.', dict(emo='firm', to='TARIQ', post=1.2)), wide=None, every=9)
    s.amb(WIND, -7)
    s.music(NGONI, -6, t0='S2', t1='S3', fade_in=1.)
    return s


def s13():
    s = camp('S13', 'Eleven others')
    sleepers(s, 200, 420, 640)
    sit(s, 1010, 1)
    s.who('MUSA', MUSA, 1010, 1, SIT, V['MUSA'])
    s.who('BAKO', MINER, 1320, -1, 'stand', V['BAKO'])
    s.place('That night')
    s.shot('WS', at=(980, 660, 1.18), dur=3.2, cam=PUSH, sfx=[(.4, BREATH, -4)])
    s.talk(('BAKO', 'You are lying to us, old man.', dict(emo='firm', tone='quiet', post=.7)),
           ('MUSA', 'Yes.', dict(emo='calm', tone='quiet', hear='surprised', post=1.2)),
           ('BAKO', 'Why would anybody lie to thirsty men?', dict(emo='angry', tone='quiet')),
           ('MUSA', 'I am not lying to them. I am lying to him.', dict(emo='firm', tone='quiet', post=1.)),
           ('BAKO', 'I am still strong. Show me the direction, and I could walk out of here tonight.', dict(emo='firm', tone='quiet')),
           ('MUSA', 'You could. And the other eleven?', dict(emo='calm', tone='quiet', post=1.6)),
           ('BAKO', 'What are you waiting for?', dict(emo='worried', tone='quiet', do=[(0, 'BAKO', 'base', SIT)])),
           ('MUSA', 'For one man to get properly frightened.', dict(emo='firm', tone='quiet', post=1.4)), wide=None, every=9)
    s.music(TENSE, -9, t0='S2', fade_in=2.)
    return s


def s14():
    s = camp('S14', 'A small well')
    s.who('TARIQ', TARIQ, 900, 1, KNEEL, V['TARIQ'])
    s.who('OMAR', OMAR, 1330, -1, SIT, V['OMAR'])
    s.prop('HC-PRP-062', 1455, 880, z=-1, chi='bang', cot=.6)
    s.tell('That was the night Tariq started to bargain with heaven. He began low.', 'WS', at=(1080, 700, 1.35), cam=PUSH, do=[(.4, 'TARIQ', 'gesture', 'HC-MOT-194')], post=.3)
    s.talk(('TARIQ', 'I will repair a well. A small well.', dict(emo='worried', to='OMAR', post=.4, sfx=[('L0e', WRITE, -2)])),
           ('TARIQ', 'I will stop mixing sand into the grain. Except in bad years.', dict(emo='worried', to='OMAR', frame='CU', post=.3)),
           ('OMAR', 'I think heaven can hear the exceptions, sir.', dict(emo='doubt', to='TARIQ', post=.7)),
           ('TARIQ', 'I will be polite to my wife’s brother.', dict(emo='worried', to='OMAR', post=.3)),
           ('OMAR', 'I do not believe heaven asked for that.', dict(emo='doubt', to='TARIQ')),
           ('TARIQ', 'Heaven has not met him.', dict(emo='firm', to='OMAR', post=.8)),
           ('TARIQ', 'A camel, then! I will give away a camel!', dict(emo='afraid', to='OMAR', post=1.1)),
           ('TARIQ', 'An old camel.', dict(emo='worried', to='OMAR', frame='CU', post=.6)),
           ('OMAR', 'Old... camel.', dict(emo='calm', to='TARIQ', sfx=[(.2, WRITE, 0)], post=1.)), wide=None, every=9)
    s.music(COMIC, -7, fade_in=1.)
    return s


def s15():
    s = dunes('S15', 'The last lid', 'med_lang_chieu', 'chieu')
    s.who('TARIQ', TARIQ, 1390, -1, SIT, V['TARIQ'], hold=CUP)
    s.who('ZINA', GIRL, 1225, 1, SIT, V['ZINA'])
    s.who('OLD', MINER, 960, 1, SIT, V['OLD'])
    s.who('BAKO', MINER, 750, 1, SIT, V['BAKO'])
    sit(s, 540, 1)
    s.who('MUSA', MUSA, 540, 1, SIT, V['MUSA'])
    s.place('The eighth evening')
    s.tell('On the eighth evening there was one lid of water left. By the rule, it was his. He looked at it.', 'WS', at=(980, 690, 1.18), cam=PUSH, do=[(5., 'TARIQ', 'look', (1300, 860))], sfx=[(1., SIP, -4)], post=.3)
    s.shot('AT', at=(1300, 780, 2.2), lines=[('KE', 'And then he gave it to the girl.', dict(wait=.3))], do=[(.1, 'TARIQ', 'set', dict(nw=1., nx=.38, ny=.22), dict(fade=.7)), (.7, 'ZINA', 'gesture', 'HC-MOT-028'), (1.55, 'TARIQ', 'drop'), (1.55, 'ZINA', 'hold', CUP), (1.7, 'TARIQ', 'set', dict(nw=0.), dict(fade=.6))], post=.9)
    s.shot('MCU', on='ZINA', dur=2.8, do=[(.2, 'ZINA', 'look', 'OLD'), (-.35, 'ZINA', 'face', -1), ('E', 'ZINA', 'drop'), ('E', 'OLD', 'hold', CUP)])
    s.shot('MCU', on='OLD', dur=2.8, do=[(.2, 'OLD', 'look', 'BAKO'), (-.35, 'OLD', 'face', -1), ('E', 'OLD', 'drop'), ('E', 'TARIQ', 'hold', CUP)])
    s.tell('It went all the way around the circle. When it came back to Tariq, it was still full.', 'MCU', on='TARIQ', do=[(3., 'TARIQ', 'emo', 'HC-MOT-059')], post=.8)
    s.talk(('TARIQ', 'Why has nobody taken any?', dict(emo='surprised', tone='quiet', to='BAKO')),
           ('BAKO', 'The thirstiest goes first. That is the rule now.', dict(emo='calm', to='TARIQ')),
           ('TARIQ', 'Then who is the thirstiest?', dict(emo='sad', tone='quiet', to='BAKO', post=.4)),
           ('MUSA', 'That is what we have all been asking each other.', dict(emo='tender', to='TARIQ', post=1.6)), wide=None, every=9)
    s.shot('CU', on='TARIQ', lines=[('KE', 'Tariq began to cry. Nobody told him it was a waste of water.', dict(wait=1.))], do=[(0, 'TARIQ', 'emo', 'HC-MOT-055')], post=1.4)
    s.amb(SAND, -5)
    s.music(SOFT, -5, t0='S1', fade_in=1.5)
    return s


def s16():
    s = camp('S16', 'An old rule')
    s.who('OMAR', OMAR, 1000, 1, SIT, V['OMAR'])
    s.prop('HC-PRP-062', 880, 880, z=-1, chi='bang', cot=1.)
    s.who('TARIQ', TARIQ, 1330, -1, SIT, V['TARIQ'])
    s.talk(('OMAR', 'There is a way to put things right, sir. It is an old rule.', dict(emo='calm', tone='quiet')),
           ('TARIQ', 'How much?', dict(emo='worried', post=.6)),
           ('OMAR', 'You set somebody free.', dict(emo='firm', post=1.4)),
           ('TARIQ', 'Somebody. One?', dict(emo='worried')),
           ('OMAR', 'You have twelve, sir.', dict(emo='calm', post=1.)),
           ('OMAR', 'I have copied that line forty times in my life. I have never seen anybody do it.', dict(emo='sad', tone='quiet', frame='CU', post=.4)),
           ('TARIQ', 'Those twelve men are everything I own.', dict(emo='afraid', tone='quiet')),
           ('OMAR', 'Yes, sir. I expect heaven knows the price.', dict(emo='calm', post=1.6)), wide='MS', every=9)
    s.hush('CU', 'TARIQ', 2.8, emo='worried', do=[(.8, 'TARIQ', 'look', (400, 860))])
    s.music(QUIET, -6, fade_in=2.)
    return s


def s17():
    s = dunes('S17', 'Donkey sand', 'ww1_lan_dem', 'dem', trai=True).amb(FIRE, -8).amb(SAND, -8)
    s.vfx('HC-VFX-076', 1530, 902, z=-2, scale=.42)
    sleepers(s, 160, 380)
    s.who('ZINA', GIRL, 1240, -1, SIT, V['ZINA'])
    s.who('MUSA', MUSA, 1665, 1, 'HC-MOT-004', V['MUSA'])
    s.who('TARIQ', TARIQ, 860, 1, SIT, V['TARIQ'], z=2)
    s.who('BAKO', MINER, 600, 1, DOWN, V['BAKO'])
    s.prop(SHAWL, 660, 898, z=1, way='over', t1='S7+.55')
    s.prop(HEM, 970, 780, z=6, drops=True, t0='S6+.9', t1='S7')
    s.prop(SHAWL, 603, 806, z=1, scale=.74, flip=True, t0='S7+.55')
    s.place('The ninth night')
    s.tell('Close to midnight, Musa went behind the big dune to pray. He was gone for a very long time.', 'WS', at=(1060, 600, 1.08), do=[(1., 'MUSA', 'move', 1900, dict(gait='HC-MOT-018'))], sfx=[(5.6, 'HC-SFX-114', -4)], post=1.)
    s.talk(('TARIQ', 'What was that?', dict(emo='surprised', to='ZINA')),
           ('ZINA', 'The sand.', dict(emo='worried', to='TARIQ')),
           ('TARIQ', 'It sounded like a donkey.', dict(emo='doubt', to='ZINA', post=.4)),
           ('ZINA', 'It is... donkey sand.', dict(emo='afraid', to='TARIQ', post=1.3)), wide=None, every=9)
    s.shot('WS', at=(960, 680, 1.25), lines=[('KE', 'When he came back, the hem of his robe was wet.', dict(wait=.4))], do=[(0, 'TARIQ', 'base', DOWN, dict(fade=.01)), (0, 'ZINA', 'face', 1), (0, 'ZINA', 'base', DOWN, dict(fade=.01)), (0, 'ZINA', 'set', dict(lid=0.), dict(fade=.01)), (-.3, 'MUSA', 'move', 1166, dict(dur=.1)), (0, 'MUSA', 'face', -1), (.1, 'MUSA', 'move', 1062, dict(gait='HC-MOT-018', dur=2.2))], post=.3)
    s.shot('AT', at=(1120, 745, 2.3), lines=[('KE', 'He went from one sleeping man to the next, and squeezed it over their lips.', dict(wait=.3))], do=[(0, 'MUSA', 'base', KNEEL), (0, 'MUSA', 'hold', {'n': (HEM, {})}), (0, 'MUSA', 'look', (970, 870)), (0, 'ZINA', 'set', dict(lid=0.)), (0, 'MUSA', 'set', dict(kieu='1', nw=1., nx=.30, ny=.36, hn='fist'))], sfx=[(1.4, SIP, -6), (3.2, SIP, -8)], post=.5)
    s.tell('Only one of them was awake to see it.', 'AT', at=(700, 730, 1.55), do=[(0, 'MUSA', 'hide'), (.5, 'BAKO', 'base', SIT), (.5, 'BAKO', 'emo', 'HC-MOT-059'), (.6, 'BAKO', 'face', -1), (2., 'BAKO', 'emo', 'HC-MOT-061')], post=1.2)
    s.music(COMIC, -9, t0='S1', t1='S5', fade_in=.6)
    return s


def s18():
    s = dunes('S18', 'One more day', 'ww3_ga_dem', 'dem')
    sleepers(s, 110)
    s.who('OLD', MINER, 340, 1, DOWN, V['OLD'])
    s.who('ZINA', GIRL, 760, 1, SIT, V['ZINA'])
    s.who('BAKO', MINER, 640, 1, SIT, V['BAKO'], z=2)
    s.prop(SHAWL, 637, 806, z=3, scale=.74)
    s.who('OMAR', OMAR, 1480, -1, SIT, V['OMAR'])
    sit(s, 950, 1)
    s.who('MUSA', MUSA, 950, 1, SIT, V['MUSA'])
    s.who('TARIQ', TARIQ, 1250, -1, 'HC-MOT-133', V['TARIQ'])
    s.shot('WS', at=(960, 600, 1.05), cam=PUSH, lines=[('KE', 'The water was gone. The fire was gone. Nobody had the strength to put the salt back on the camels.', dict(wait=.8))], sfx=[(1., BREATH, 0), (4., BREATH, 0)], post=.8)
    s.talk(('TARIQ', 'How far is it?', dict(emo='tired', tone='quiet', post=.6)),
           ('MUSA', 'One more day.', dict(emo='sad', tone='quiet', post=1.)),
           ('TARIQ', 'You said that yesterday.', dict(emo='tired', tone='quiet')),
           ('MUSA', 'Yesterday you were a different man.', dict(emo='tender', tone='quiet', post=1.)),
           ('TARIQ', 'We have not got one more day.', dict(emo='afraid', tone='quiet', post=.6)),
           ('MUSA', 'No.', dict(emo='sad', tone='quiet', post=2.2)), wide=None, every=9)
    s.amb(SAND, -4).amb(BREATH, -8)
    return s


def s19():
    s = dunes('S19', 'With witnesses', 'ww3_ga_dem', 'dem')
    men(s, 6, 230, 560, (SIT, KNEEL), seed=19, faces=1)
    s.who('BAKO', MINER, 740, 1, SIT, V['BAKO'])
    s.prop(SHAWL, 737, 806, z=1, scale=.74)
    s.who('OLD', MINER, 600, 1, SIT, V['OLD'], z=2)
    s.who('TARIQ', TARIQ, 1060, -1, 'stand', V['TARIQ'], hold={'f': 'HC-PRP-002'})
    s.who('OMAR', OMAR, 1340, -1, SIT, V['OMAR'])
    s.talk(('TARIQ', 'Omar. What do I have to do, to do it properly?', dict(emo='tired', to='OMAR', do=[(0, 'TARIQ', 'face', 1)])),
           ('OMAR', 'Say it out loud, sir. Man by man. And there must be witnesses.', dict(emo='surprised', to='TARIQ', post=.8)), wide='MS', every=9)
    s.talk(('TARIQ', 'You. What is your name? Your real one.', dict(emo='worried', to='BAKO', do=[(0, 'TARIQ', 'face', -1)])),
           ('BAKO', 'Bako.', dict(emo='firm', to='TARIQ', post=1.)),
           ('TARIQ', 'I, Tariq, before God, and before everyone here, give Bako back to Bako.', dict(emo='firm', to='BAKO', sfx=[('L0e+.4', PAPER, 4)], post=1.8)), wide=None, every=9)
    s.shot('MS', on='TARIQ', lines=[('KE', 'Twelve times he asked for a name. Twelve times he tore up a piece of paper.', dict(wait=.5))],
           do=[(0, 'TARIQ', 'drop'), (0, 'TARIQ', 'hold', {'f': (SHEET, {})}), (.5, 'TARIQ', 'gesture', 'HC-MOT-220'), (2.3, 'TARIQ', 'hold', {'f': (SHEET, dict(half=1)), 'n': (SHEET, dict(half=-1))})], sfx=[(2., PAPER, 0), (3.4, PAPER, -1), (4.8, PAPER, -2)], post=.3)
    s.shot('MCU', on='OLD', lines=[('KE', 'The old man had to think about his. It was a long time since anybody had wanted to know.', dict(wait=.4))], do=[(0, 'TARIQ', 'drop'), (0, 'OLD', 'emo', 'HC-MOT-055'), (1.2, 'OLD', 'gesture', 'HC-MOT-045')], post=.6)
    s.talk(('OMAR', 'Louder, sir. The witnesses have to hear it.', dict(emo='calm', to='TARIQ', do=[(0, 'TARIQ', 'face', 1)])),
           ('TARIQ', 'There are fifteen people here! Who else is going to hear me?', dict(emo='angry', tone='shout', to='OMAR', post=1.8)), wide=None, every=9)
    s.shot('WS', at=(1000, 520, 1.), dur=3.4, sfx=[(1.4, 'HC-SFX-157', -10)])
    s.amb(SAND, -5)
    s.music(NAMES, -5, t0='S2', t1='S6', fade_in=1.5)
    return s


def s20():
    s = dunes('S20', 'Tomorrow', 'ww3_ga_dem', 'dem')
    s.who('TARIQ', TARIQ, 1010, -1, SIT, V['TARIQ'])
    s.who('BAKO', MINER, 760, 1, SIT, V['BAKO'])
    sit(s, 1330, -1)
    s.who('MUSA', MUSA, 1330, -1, SIT, V['MUSA'])
    s.prop(SHAWL, 757, 806, z=1, scale=.74, t1='S6')
    s.who('BAKO2', MINER, 905, 1, 'HC-MOT-016', hidden=True, hold={'n': (SHAWL, dict(way='hand'))})
    s.prop(SHAWL, 1008, 806, z=1, scale=.80, t0='S6+3.55')
    s.shot('WS', at=(980, 700, 1.3), dur=2.8, cam=PUSH)
    s.talk(('TARIQ', 'Do you forgive me?', dict(emo='tears', tone='quiet', to='BAKO', post=1.4)),
           ('BAKO', 'No.', dict(emo='firm', tone='quiet', to='TARIQ', post=1.2)),
           ('BAKO', 'Go to sleep. We will talk about it tomorrow.', dict(emo='calm', tone='quiet', to='TARIQ', post=.6)),
           ('TARIQ', 'There isn’t going to be a tomorrow.', dict(emo='sad', tone='quiet', to='BAKO', post=1.)), wide=None, every=9)
    s.shot('MCU', on='BAKO', lines=[('KE', 'Bako looked at the guide. He could have said it then.', dict(wait=.6))], do=[(0, 'BAKO', 'look', 'MUSA')], post=.5)
    s.shot('MS', on=['BAKO2', 'TARIQ'], lines=[('KE', 'Instead he took the cloth off his own shoulders, and put it over the merchant.', dict(wait=.4))],
           do=[(0, 'BAKO', 'hide'), (0, 'BAKO2', 'show'), (0, 'TARIQ', 'face', 1), (1.6, 'BAKO2', 'gesture', 'HC-MOT-183'), (3.55, 'BAKO2', 'drop'), (4.8, 'TARIQ', 'set', dict(lid=0., head=16, neck=12))], sfx=[(3.5, CLOTH, 0)], post=2.2)
    s.amb(SAND, -6)
    s.music(LOSS, -7, fade_in=2.)
    return s


def s21():
    s = dunes('S21', 'A rooster', 'ww1_binh_minh', 'rang')
    sleepers(s, 180, 385, 590)
    s.who('TARIQ', TARIQ, 900, 1, DOWN, V['TARIQ'])
    s.shot('WS', at=(960, 620, 1.1), dur=3.4, sfx=[(1.2, ROOST, 2)])
    s.prop(SHAWL, 960, 898, z=1, way='over', t1='S1')
    s.prop(SHAWL, 898, 806, z=1, scale=.80, t0='S1', t1='S2')
    s.shot('MCU', on='TARIQ', lines=[('TARIQ', 'A rooster.', dict(tone='quiet', wait=.8)), ('TARIQ', 'A rooster?', dict(wait=1.4))], do=[(0, 'TARIQ', 'base', SIT), (0, 'TARIQ', 'emo', 'HC-MOT-060'), ('L1', 'TARIQ', 'emo', 'HC-MOT-059')], sfx=[('L0e+.4', ROOST, 0)], post=.8)
    s.shot('WS', at=(1100, 560, 1.1), lines=[('KE', 'He was surprised to be awake at all. And he had not expected to find poultry in heaven.', dict(wait=.4))], do=[(0, 'TARIQ', 'base', 'HC-MOT-001'), (0, 'TARIQ', 'hold', CLOTH_IN_HAND), (.1, 'TARIQ', 'move', 1340, dict(gait='HC-MOT-082'))], sfx=[(.4, PANT, 0)])
    s.amb(SAND, -6)
    return s


def s22():
    s = walata('S22', 'Two hundred witnesses', 'ww1_binh_minh', 'rang')
    s.prop(SLOPE, 200, 890, z=-120)
    s.crowd([MINER, 'HC-CHR-070'], 46, 640, 1900, 786, 842, [SIT, KNEEL], faces=-1, seed=52, s0=.50, s1=.70, dim=.34)
    s.crowd([MINER, 'HC-CHR-070'], 26, 700, 1880, 850, 884, [SIT, KNEEL], faces=-1, seed=41, s0=.74, s1=.84, dim=.22)
    s.crowd([MINER, 'HC-CHR-070'], 13, 690, 1880, 896, 960, [SIT, KNEEL], faces=-1, seed=22, s0=.9, s1=1.1, dim=.06, gap=(860, 1060))
    s.who('TARIQ', TARIQ, 540, 1, 'stand', V['TARIQ'], y=905)
    s.who('MAN', MINER, 860, -1, SIT, V['MAN'], y=905, hold=LID)
    s.prop('HC-PRP-062', 752, 812, z=5, chi='bau', day_=.75, scale=.68)
    s.who('WOMAN', MINER, 1050, -1, KNEEL, V['WOMAN'], y=912)
    s.shot('WS', at=(960, 460, 1.), lines=[('KE', 'Behind the dune was the town of Walata.', dict(wait=1.2)), ('KE', 'And along the far side of the sand, shoulder to shoulder, sat two hundred people with water in their laps. They had been there all night.', dict(wait=.8))], sfx=[(.6, 'HC-SFX-041', 0)], post=1.2)
    s.talk(('MAN', 'Good morning, sir. Water?', dict(emo='smile', to='TARIQ', hear='surprised', post=1.1)),
           ('TARIQ', 'How long have you people been sitting here?', dict(emo='surprised', to='MAN', post=.4)),
           ('WOMAN', 'Since you asked how far it was. We nearly told you!', dict(emo='smile', to='TARIQ', post=1.)), wide=None, every=9)
    s.tell('A small boy sneezed. He had been holding it in since midnight.', 'WS', at=(1060, 640, 1.2), sfx=[(.2, 'HC-SFX-157', 0), ('L0e', LAUGH, 0)], post=1.2)
    s.amb(ROOST, -14).amb(CROWD, -8)
    s.music(NGONI, -2, fade_in=.6)
    return s


def s23():
    s = walata('S23', 'Which word', 'cq_som_mai', 'rang')
    s.crowd([MINER], 5, 1470, 1800, 880, 910, ['HC-MOT-016', 'HC-MOT-010'], faces=-1, seed=23, s0=.9, s1=1., dim=.08)
    s.who('TARIQ', TARIQ, 860, 1, 'stand', V['TARIQ'])
    s.who('MUSA', MUSA, 560, 1, 'HC-MOT-004', V['MUSA'])
    s.who('OMAR', OMAR, 1180, -1, 'stand', V['OMAR'], hold=BOARD)
    s.who('OLD', ELDER, 1330, -1, 'stand', V['OLD'], hold=CUP)
    s.shot('MCU', on='OLD', lines=[('KE', 'The thirstiest drank first.', dict(wait=.3))], do=[(-1.6, 'OLD', 'gesture', 'HC-MOT-083'), ('E', 'OLD', 'drop'), ('E', 'TARIQ', 'hold', CUP)], sfx=[(1., GULP, 0)], post=.7)
    s.tell('Tariq drank last. And when he had finished, he started to count again.', 'WS', at=(1050, 670, 1.34), cam=PUSH, sfx=[(1., GULP, -2)], do=[(-2.2, 'TARIQ', 'gesture', 'HC-MOT-083'), (4., 'TARIQ', 'emo', 'HC-MOT-061'), ('E', 'TARIQ', 'drop')], post=.3)
    s.talk(('TARIQ', 'It was the same dune! Four nights! It was the same dune!', dict(emo='angry', to='MUSA', act='point')),
           ('MUSA', 'I told you, sir. One big family.', dict(emo='calm', to='TARIQ', post=.7)),
           ('TARIQ', 'It was a trick! A man will swear anything when he is dying, and I was not dying!', dict(emo='angry', to='OMAR')),
           ('OMAR', 'Did you mean it, sir? If you did, it stands. If you did not, two hundred people heard you swear falsely.', dict(emo='firm', to='TARIQ', post=.3)),
           ('OMAR', 'Tell me which word to write.', dict(emo='calm', to='TARIQ', frame='CU', post=2.)),
           ('TARIQ', 'Meant.', dict(emo='firm', tone='quiet', to='OMAR', post=1.2)),
           ('TARIQ', 'But that guide gets nothing! Not one coin!', dict(emo='angry', to='MUSA')),
           ('MUSA', 'I know, sir. It was on the bill.', dict(emo='smile', to='TARIQ', post=1.)), wide=None, every=20)
    s.amb(MARKET, -12).amb('HC-SFX-041', -8)
    return s


def s24():
    s = walata('S24', 'Frightened for a mile', 'cq_ngay_gio', 'trua', gan=True)
    sit(s, 420, 1)
    s.who('MUSA', MUSA, 420, 1, SIT, V['MUSA'])
    s.who('BAKO', MINER, 720, -1, SIT, V['BAKO'])
    s.who('ZINA', GIRL, 220, 1, DOWN, V['ZINA'])
    s.tell('In the shade of the town wall, Zina was asleep. It is hard work, being a bad liar for four days.', 'WS', at=(600, 660, 1.35), cam=PUSH, post=.3)
    s.talk(('BAKO', 'How did you know that he would do it?', dict(emo='calm')),
           ('MUSA', 'I didn’t. My daughter died a mile from water, because one man was not afraid.', dict(emo='sad', tone='quiet', post=.6)),
           ('MUSA', 'I wanted to see what happens if you frighten one for a mile.', dict(emo='calm', tone='quiet', frame='CU', post=1.4)),
           ('BAKO', 'And if he had said nothing?', dict(emo='doubt')),
           ('MUSA', 'Then you would have had your water at sunrise all the same. And next year I would get lost again.', dict(emo='calm', post=.8)),
           ('BAKO', 'The girl is a terrible liar.', dict(emo='smile')),
           ('MUSA', 'The worst. If she were any good at it, he would have stopped worrying.', dict(emo='smile', post=.8)),
           ('BAKO', 'Next time you get lost, bring us more water.', dict(emo='smile', hear='smile', post=1.2)), wide=None, every=9)
    s.amb(MARKET, -10)
    s.music(HEARTH, -6, fade_in=1.5)
    return s


def s25():
    s = walata('S25', 'The line', 'med_lang_chieu', 'chieu', gan=True)
    for n, k in enumerate(('M1', 'M2', 'M3', 'M4')):
        s.who(k, MINER, 1230 + 130 * n, -1, 'HC-MOT-010')
    men(s, 6, 1170, 1720, ('HC-MOT-010', 'HC-MOT-016'), seed=8, faces=-1, y=(862, 872))
    s.who('BAKO', MINER, 940, -1, 'stand', V['BAKO'])
    s.who('OLD', MINER, 1090, -1, 'stand', V['OLD'])
    s.who('TARIQ', TARIQ, 600, 1, 'stand', V['TARIQ'], hidden=True, hold=CLOTH_IN_HAND)
    s.tell(['The free men stood at the gate in a line. Nobody had told them to. But nobody had ever told them they could stop.', 'Then Bako stepped out of the line. And turned around, to give the old man his arm.'], 'WS', at=(1080, 640, 1.1), cam=PUSH, do=[(7.4, 'BAKO', 'move', 820), (9.6, 'BAKO', 'face', 1), (10.4, 'BAKO', 'gesture', 'HC-MOT-028'), (11.2, 'OLD', 'move', 960, dict(gait='HC-MOT-019'))], post=1.2)
    s.tell('Tariq sold his salt for a very good price that week. He did not seem to enjoy it.', 'MCU', on='TARIQ', do=[(0, 'TARIQ', 'show'), (0, 'TARIQ', 'emo', 'HC-MOT-053')], post=.4)
    s.talk(('TARIQ', 'Your cloth. I had it washed. I am not charging you for it.', dict(emo='worried', to='BAKO', do=[(0, 'TARIQ', 'show'), (0, 'BAKO', 'face', -1)], post=1.)),
           ('BAKO', 'There are still people in that salt town, Tariq.', dict(emo='firm', to='TARIQ')),
           ('TARIQ', 'Do not ask me to get lost again.', dict(emo='afraid', to='BAKO', post=.4)),
           ('BAKO', 'I am not asking you. I am looking for a guide.', dict(emo='smile', to='TARIQ', post=1.2)), wide=None, every=9)
    s.amb(MARKET, -9).amb(WIND, -12)
    return s.cut('sand')


def s26():
    s = dunes('S26', 'More sand', 'med_lang_chieu', 'chieu')
    s.prop('HC-PRP-061', 1430, 902, z=1, so=2)
    s.who('ZINA', GIRL, 760, 1, 'stand', V['ZINA'], scale=1.08)
    s.who('MUSA', MUSA, 580, 1, 'HC-MOT-004', V['MUSA'])
    s.who('BUYER', BUYER, 320, 1, 'stand', V['BUYER'])
    s.who('TARIQ', TARIQ, 80, 1, 'stand', V['TARIQ'])
    s.who('BAKO', MINER, 990, 1, 'stand', V['BAKO'], z=3)
    s.place('A year later')
    s.tell(['The next year there was another caravan. It had another merchant, and the same guide.', 'And at the back walked an older man in a very good coat, who sighed a lot.'], 'WS', at=(960, 640, 1.08), cam=SLIDE, sfx=[(.6, CAMEL, 0)], post=.2,
           do=[(0, 'ZINA', 'move', 1010), (0, 'MUSA', 'move', 840), (0, 'BUYER', 'move', 620), (0, 'TARIQ', 'move', 380, dict(gait='HC-MOT-018')), (0, 'BAKO', 'move', 1290), ('E-.6', 'BAKO', 'face', -1)])
    s.talk(('BUYER', 'Guide! How far is it now?', dict(emo='worried', to='MUSA')),
           ('MUSA', 'Zina. What do you see?', dict(emo='calm', to='ZINA', post=.3)),
           ('ZINA', 'Sand.', dict(emo='calm', to='MUSA', post=.8)),
           ('TARIQ', 'Oh, no. That is what she told me, the time I nearly died.', dict(emo='afraid', to='BUYER', hear='afraid', post=.7)), wide=None, every=9)
    s.shot('MCU', on='BAKO', dur=2., do=[(0, 'BAKO', 'emo', 'HC-MOT-052'), (.4, 'BAKO', 'gesture', 'HC-MOT-228')])
    s.shot('WS', at=(960, 560, .97), cam=PULL, dur=11., post=8., lines=[('MUSA', 'One more day.', dict(wait=1.2))], sfx=[(3.2, 'HC-SFX-114', -8)])
    s.text('THE END', 'E-6.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(WIND, -5).amb(SAND, -8)
    return s


def film():
    scenes = dress([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)], KIEU)
    return make('MED-05', 'One More Day', scenes, names=dict(OLD='OLD MINER', MAN='TOWNSMAN', WOMAN='TOWNSWOMAN', BUYER='NEW MERCHANT'), score=[dict(id=NGONI, t0='S26', t1='S26e', gain=1, fade_in=1., fade_out=3.)],
                chapters=[('A town built of salt', 'S1'), ('The blind guide', 'S4'), ('A letter goes ahead', 'S6'), ('The sandstorm', 'S8'), ('Sand behind the sand', 'S10'), ('A small well', 'S14'), ('The last lid of water', 'S15'), ('The ninth night', 'S17'), ('Say it out loud', 'S19'), ('Sunrise', 'S21')])


THUMB = dict(scene='S18', at=16., text='ONE MORE|DAY?', side='right', zoom=1.2, dx=-190, dy=0)

SEO = dict(
    title='A Blind Guide, a Salt Caravan and Ten Nights Without Water (1352)',
    alt_titles=['One More Day: Lost in the Sahara With a Blind Guide', 'He Crossed the Sahara 60 Times. Then He Got Lost.'],
    description="""The Sahara, about 1352. In the middle of the desert there is a town where the houses are made of salt. The people who dig the salt are slaves, and everything they eat arrives by camel.

A merchant named Tariq leaves that town with forty slabs of salt, twelve men he has bought, and a guide named Musa. The guide has one dead eye and one cloudy one. He has crossed the desert sixty times, and he has never lost anybody.

Then a sandstorm wipes out every track. The water is running low. And every evening, when Tariq asks how far it is, he gets the same answer.

An animated historical short film about thirst, bargaining with heaven, and a girl who is very bad at lying.

The background is real. The traveller Ibn Battuta crossed this desert in 1352. He described the salt houses of Taghaza, ten nights without water on the road south, a rider who went ahead so that the people of Walata could bring water, and a guide who was blind in one eye and sick in the other, and who knew the road better than anyone. Freeing a slave to make up for a wrong is part of Islamic law.

Musa, Zina, Tariq, Bako, Omar and this journey are invented.

When did you stop believing the guide? Tell us in the comments.""",
    keywords=['sahara desert', 'salt caravan', 'taghaza', 'ibn battuta', 'walata', 'medieval africa', 'mali empire', 'trans saharan trade', 'historical short film', 'stickman animation', 'middle ages', 'animated history', 'african history', 'desert survival story', 'history story'],
    hashtags=['#History', '#Sahara', '#Africa', '#Animation'],
    playlist='Stickman Historical Cinema: The Middle Ages',
    pinned_comment='Look at the dune behind the camp after the storm. When did you notice it?',
)
