"""The Thirteenth Basket. English film from historical/films/WW1-03.film.txt."""
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from ..seats import ROCK

MARTA, ROSA, PINA, LUCIA, BERTO, TONIO, LUIGI, CAPT = 'HC-CHR-090', 'HC-CHR-091', 'HC-CHR-122', 'HC-CHR-012', 'HC-CHR-008', 'HC-CHR-009', 'HC-CHR-010', 'HC-CHR-013'
V = dict(MARTA='EN-25', ROSA='EN-27', PINA='EN-24', LUCIA='EN-22', BERTO='EN-03', TONIO='EN-09', CAPT='EN-06', CARRIER='EN-21', LUIGI='EN-04')
STEPS, BLIZZARD, WIND, PINE, KNOCK, BOLT, SCALE, PEN, MATCH, FIRE, BOIL, HEART, BREATH, LAMP, KNIFE, PAGE, HALL, SNOW = (
    f'HC-SFX-{n:03d}' for n in (79, 119, 2, 121, 162, 163, 150, 4, 132, 131, 128, 60, 61, 141, 176, 124, 54, 19))
SONG, NIGHT, HOPE, SAD, LOW = 'HC-MUS-038', 'HC-MUS-073', 'HC-MUS-005', 'HC-MUS-004', 'HC-MUS-020'
BOX, BASKET, BOARD, LANTERN, STOVE, CRATE = 'HC-PRP-072', 'HC-PRP-071', 'HC-PRP-073', 'HC-PRP-157', 'HC-PRP-077', 'HC-PRP-006'
REST, CLIMB, CARRY = 'HC-MOT-092', 'HC-MOT-091', 'HC-MOT-148'
F = 898


def pack(s, x, h=320., face=1, hang=('banh', 'len', 'thu'), khan=True, board=False, t0=None, t1=None):
    """A basket on the back of someone who stands still at x (a number). h: how tall that person is."""
    y = F - .69 * h
    if board:
        s.prop(BOARD, x - face * 66, y - 40, z=-3, scale=.86, rot=face * 78, chi='mot', t0=t0, t1=t1)
    s.prop(BASKET, x - face * 10, y, z=-2, scale=.8, flip=face < 0, deo=True, lop='sau', hang=hang, khan=khan, t0=t0, t1=t1)
    return s.prop(BASKET, x - face * 10, y, z=2, scale=.8, flip=face < 0, deo=True, lop='truoc', hang=(), t0=t0, t1=t1)


def snow(s, n=170, wind=.5):
    return s.vfx('HC-VFX-003', screen=True, z=60, n=n, wind=wind)


def trail(id, title, look='cq_dem_vay', troi='dem', **o):
    s = Sc(id, title, 'HC-BG-068', look, 'outdoor', bg_opts=dict(troi=troi, **o))
    return snow(s)


def depot(id, title, look='ww1_lan_dem', troi='dem', **o):
    return Sc(id, title, 'HC-BG-070', look, 'hall', bg_opts=dict(troi=troi, **o))


def post(id, title, look='cq_dem_vay', troi='dem', **o):
    return Sc(id, title, 'HC-BG-069', look, 'outdoor', bg_opts=dict(troi=troi, **o))


def cave(id, title, open_=1.):
    """The hollow in the rock where the box is opened."""
    s = trail(id, title)
    s.prop(BOX, 1010, F, z=3, vo=1., mo=open_, he=1., don=False)
    s.prop(LANTERN, 1168, F - 86, z=4, scale=.9, held=False)
    return s


def s1():
    s = trail('S1', 'The box')
    s.who('MARTA', MARTA, 884, 1, CARRY, V['MARTA'])
    s.who('BERTO', BERTO, 1236, 1, CARRY, V['BERTO'])
    s.prop(BOX, 1060, 628, z=4, treo=True)
    s.crowd([MARTA, ROSA, MARTA], 8, 60, 760, 893, 912, [CLIMB], faces=1, seed=5, s0=.92, s1=1.02, dim=.16)
    s.tell(['The Italian Alps, February 1917. The war has a front line up here, where nothing grows.', 'Tonight, twelve women and a girl are carrying a box up to it.'], 'WS', on=['MARTA', 'BERTO'], cam=SLIDE, post=.3)
    s.shot('AT', at=(1060, 760, 2.2), lines=[('KE', 'They have been told what it weighs. Nobody has told them what is inside.', dict(wait=.5))], post=.5)
    s.tell('And one of them is about to look.', 'MCU', on='MARTA', wait=.4, do=[(0, 'MARTA', 'emo', 'HC-MOT-056'), (0, 'MARTA', 'look', (1240, 800))], post=.6)
    s.shot('WS', on=['MARTA', 'BERTO'], cam=PULL, dur=6.6)
    s.card('THE THIRTEENTH BASKET', 'A story of the First World War', 'S3+.5', 'S3+6')
    s.amb(STEPS, -1).amb(BLIZZARD, -7)
    s.music(SONG, -2, fade_in=1.)
    return s.cut('snow')


def s2():
    s = depot('S2', 'Nine in the evening')
    s.who('ROSA', ROSA, 1180, -1, 'HC-MOT-002', V['ROSA'])
    s.who('MARTA', MARTA, 900, 1, 'stand', V['MARTA'])
    pack(s, 1180, 280, -1)
    s.place('Four hours earlier')
    s.tell(['The women of the valley did this for a living. Bread, wool and letters, up to the soldiers. Thirty or forty kilos, on your back.', 'Four hours up. One and a half lira a trip. The army knocked on your door, and you went.'],
           'WS', on=['MARTA', 'ROSA'], cam=PUSH, sfx=[(.2, KNOCK, 0), (1.6, BOLT, -4)], post=.4)
    s.talk(('ROSA', 'I was dreaming about my stove. I was just going to sit down.', dict(emo='tired')),
           ('MARTA', 'Bring the dream with you. But not if it is heavy.', dict(emo='calm', hear='smile', post=.4)),
           ('ROSA', 'Fifty-nine years old, and I am a mule with a number on my arm.', dict(emo='smile', wait=.4)),
           ('MARTA', 'They feed the mules, Rosa.', dict(wait=.4, post=.9)), wide='MS')
    s.amb(BLIZZARD, -6)
    return s


def s3():
    s = depot('S3', 'The book says wood')
    s.who('LUCIA', LUCIA, 'so-70', 1, 'stand', V['LUCIA'])
    s.who('MARTA', MARTA, 'so+290', -1, 'stand', V['MARTA'])
    s.prop(BOX, 1210, F, z=3)
    s.tell("Marta led the group. Her sister Lucia kept the army's books. Twelve baskets went out, all in order. Then there was the box.", 'WS', on=['LUCIA', 'MARTA'], cam=PUSH, sfx=[(.4, SCALE, -2)], do=[(5., 'MARTA', 'look', (1210, 840))])
    s.talk(('MARTA', 'What is it?', dict(emo='doubt')),
           ('LUCIA', 'Wood.', dict(emo='calm', wait=.7, tone='quiet')),
           ('MARTA', 'Forty kilos of wood. With a wax seal.', dict(emo='doubt', wait=.3)),
           ('LUCIA', 'The book says wood. I only keep the book.', dict(tone='quiet', emo='sad', wait=.4)),
           ('MARTA', 'What is that on your sleeve?', dict(emo='doubt', wait=.3, hear='worried')),
           ('LUCIA', 'Paint. I have been painting the chair.', dict(tone='quiet', wait=.9)),
           ('MARTA', 'Black?', dict(wait=.5, emo='doubt')),
           ('LUCIA', 'It is a serious chair.', dict(tone='quiet', wait=.8, emo='fading_smile', post=1.2)), wide=None, every=9)
    s.amb(LAMP, -4).amb(BLIZZARD, -10)
    return s


def s4():
    s = depot('S4', 'Number thirteen')
    s.who('MARTA', MARTA, 'cua-330', 1, 'stand', V['MARTA'])
    s.who('PINA', PINA, 'cua-60', -1, 'stand', V['PINA'], scale=1.12)
    s.who('ROSA', ROSA, 'cua-590', 1, 'HC-MOT-002', V['ROSA'])
    pack(s, 1310, 288, -1, t0='S1')
    pack(s, 780, 280, 1)
    s.tell('A box like that needs two people, and two more to change with. They were one short. One girl put up her hand.', 'WS', on=['ROSA', 'MARTA', 'PINA'], cam=PUSH, do=[(3.5, 'PINA', 'gesture', 'HC-MOT-196')])
    s.talk(('PINA', 'I am seventeen.', dict(emo='firm')),
           ('MARTA', 'Since when?', dict(emo='doubt')),
           ('PINA', 'Next year.', dict(tone='quiet', wait=.6, emo='worried', post=.7)),
           ('ROSA', 'Let her come. Thirteen is bad luck for rich people. For us it is one more back to share the load.', dict(emo='smile', to='MARTA', hear='smile')), wide=None, group=['PINA', 'MARTA'])
    s.shot('MS', on=['MARTA', 'PINA'], lines=[('MARTA', 'Whose boots are those?', dict(wait=.3)), ('PINA', "My brother's. He does not need them now.", dict(tone='quiet', wait=.5))], do=[(0, 'MARTA', 'look', (1310, 880)), ('L1', 'MARTA', 'look', 'PINA'), ('L1+1.5', 'MARTA', 'emo', 'HC-MOT-054')], post=1.4)
    s.amb(BLIZZARD, -7)
    return s.cut('snow')


def s5():
    s = trail('S5', 'Three rules')
    s.who('MARTA', MARTA, 760, 1, 'stick', V['MARTA'])
    s.who('PINA', PINA, 1040, -1, 'stand', V['PINA'], scale=1.12)
    s.who('BERTO', BERTO, 1290, -1, 'stand', V['BERTO'], hold={'n': LANTERN})
    pack(s, 1040, 288, -1, t1='S2')
    pack(s, 1040, 288, 1, t0='S2')
    s.crowd([MARTA, ROSA, MARTA], 5, 120, 560, 893, 908, ['HC-MOT-010', 'HC-MOT-003'], faces=1, seed=15, dim=.2)
    s.shot('WS', on=['MARTA', 'PINA', 'BERTO'], cam=PUSH, lines=[('MARTA', 'Three rules. Nobody sings loudly. Nobody walks alone. And nobody asks what is in a basket.', dict(wait=.8))], do=[(0, 'MARTA', 'look', 'PINA'), (0, 'PINA', 'look', 'MARTA')], sfx=[(.2, PINE, 0)])
    s.talk(('PINA', 'May I guess?', dict(emo='smile', hear='tired')),
           ('BERTO', "Guessing is free. I say it is the captain's wine. You see? It is lighter already.", dict(emo='smile', to='PINA', hear='smile', post=.5, do=[(0, 'PINA', 'face', 1)])), wide=None, group=['PINA', 'MARTA'])
    s.shot('MS', on=['PINA', 'BERTO'], lines=[('KE', 'That was Corporal Berto. The army sent one soldier with every group, to protect the women.', dict(wait=.3)), ('KE', 'He had a bad leg, he sang out of tune, and until tonight he had never carried anything.')], do=[(0, 'BERTO', 'look', 'PINA'), (0, 'PINA', 'face', 1), (0, 'PINA', 'look', 'BERTO')], post=.6)
    s.amb(BLIZZARD, -5)
    return s


def s6():
    s = trail('S6', 'The guessing game')
    s.who('ROSA', ROSA, 560, 1, CLIMB, V['ROSA'])
    s.who('PINA', PINA, 830, 1, CLIMB, V['PINA'], scale=1.12)
    s.who('MARTA', MARTA, 1090, 1, CLIMB, V['MARTA'])
    s.who('BERTO', BERTO, 1370, 1, 'HC-MOT-020', V['BERTO'], hold={'n': LANTERN})
    pack(s, 584, 262, 1)
    pack(s, 852, 300, 1)
    s.tell('So they guessed, all the way up the first slope.', 'WS', on=['ROSA', 'PINA', 'MARTA', 'BERTO'], cam=SLIDE)
    s.shot('MCU', on='ROSA', lines=[('ROSA', "Cheese. A whole one. As big as the priest's face.", dict(wait=.3))], do=[('L0', 'ROSA', 'emo', 'HC-MOT-052')], post=.3)
    s.shot('MCU', on='PINA', lines=[('PINA', 'Shoes. My size.', dict(wait=.3))], do=[('L0', 'PINA', 'emo', 'HC-MOT-240')], post=.3)
    s.shot('MCU', on='MARTA', lines=[('MARTA', 'Forty kilos. That is what is inside.', dict(wait=.3))], do=[('L0', 'MARTA', 'emo', 'HC-MOT-060')], post=.3)
    s.shot('MCU', on='BERTO', lines=[('BERTO', 'Nobody likes playing with Marta. Letters! I say it is letters. One of them is for me.', dict(wait=.4))], do=[('L0', 'BERTO', 'emo', 'HC-MOT-052')], post=.4)
    s.tell('Each of them had guessed the thing she did not have.', 'WS', on=['ROSA', 'PINA', 'MARTA', 'BERTO'], wait=.5, post=1.)
    s.amb(STEPS, 0)
    s.music(NIGHT, -4, fade_in=1.)
    return s


def s7():
    s = trail('S7', 'Signed, the cook')
    s.who('ROSA', ROSA, 1010, 1, REST, V['ROSA'])
    s.who('PINA', PINA, 1230, -1, REST, V['PINA'], scale=1.12)
    s.who('MARTA', MARTA, 1450, -1, REST, V['MARTA'])
    s.prop(ROCK, 1210, 892, z=-30, w=980, cao=300)
    pack(s, 995, 236, 1)
    pack(s, 1245, 212, -1)
    s.tell('They rested against the rock, with the baskets still on. If you take one off, nobody has the strength to help you put it back.', 'FS', on=['ROSA', 'PINA', 'MARTA'], cam=PUSH, sfx=[(.4, BREATH, 0)])
    s.talk(('PINA', 'I know the cook up there. Tonio. He cannot write, so I write to his wife for him.', dict(emo='smile', hear='smile')),
           ('ROSA', 'And what does he say?', dict(emo='doubt')),
           ('PINA', 'That the food in the mountains is excellent. Signed, the cook.', dict(emo='smile', wait=.4, hear='smile')),
           ('ROSA', 'And what does she answer?', dict(emo='smile')),
           ('PINA', 'That he should wear a scarf. It is always the scarf.', dict(emo='smile', wait=.4, post=.6)), wide=None, group=['PINA', 'ROSA'])
    s.shot('MCU', on='MARTA', lines=[('MARTA', 'Tell your cook he owes me three sacks. Every week he keeps the sack.', dict(wait=.3))], do=[(0, 'MARTA', 'look', 'PINA'), ('L0', 'MARTA', 'emo', 'HC-MOT-060')], post=.7)
    s.amb(BLIZZARD, -6)
    return s


def s8():
    s = trail('S8', 'They knew the names')
    s.who('ROSA', ROSA, 420, 1, CLIMB, V['ROSA'])
    s.who('PINA', PINA, 700, 1, CLIMB, V['PINA'], scale=1.12)
    s.who('BERTO', BERTO, 1460, -1, 'stand', V['BERTO'], hold={'n': LANTERN})
    pack(s, 444, 262, 1)
    pack(s, 722, 300, 1)
    s.tell('Nobody had ever told them the names of the soldiers. They had learned them anyway, one loaf of bread at a time.', 'WS', on=['ROSA', 'PINA', 'BERTO'], cam=SLIDE)
    s.shot('MS', on=['ROSA', 'PINA'], dx=120, lines=[('ROSA', 'Luigi is afraid of the dark. Twenty years old. He cannot sleep unless he can hear somebody snoring.', dict(wait=.4))], do=[('L0', 'ROSA', 'emo', 'HC-MOT-062')], post=.4)
    s.shot('MS', on=['PINA', 'ROSA'], dx=160, lines=[('PINA', 'And Nino collects stamps. He says when he has a hundred, the war is over.', dict(wait=.4))], do=[('L0', 'PINA', 'emo', 'HC-MOT-052')], post=.3)
    s.shot('MCU', on='BERTO', lines=[('BERTO', 'He has ninety-one.', dict(wait=.4))], do=[('L0', 'BERTO', 'emo', 'HC-MOT-052')], post=.9)
    s.amb(STEPS, -2)
    s.music(SONG, -5, fade_in=1.5)
    return s


def s9():
    s = trail('S9', 'Count!', 'cq_dem_vay', doc=1.)
    s.who('MARTA', MARTA, 700, 1, 'stand', V['MARTA'])
    s.who('BERTO', BERTO, 1250, -1, 'stand', V['BERTO'])
    s.who('PINA', PINA, 1470, -1, 'stand', V['PINA'], scale=1.12)
    s.who('ROSA', ROSA, 440, 1, 'HC-MOT-002', V['ROSA'])
    pack(s, 1470, 288, -1)
    pack(s, 440, 280, 1)
    s.prop(BOX, 980, 628, z=4, treo=True, lac=2.4, t1=1.5)
    s.prop(BOX, 970, F + 6, z=4, vo=1., he=.4, don=False, rot=-5., t0=1.5)
    s.shot('WS', on=['ROSA', 'MARTA', 'BERTO', 'PINA'], dur=3.4, do=[(1.2, 'MARTA', 'gesture', 'HC-MOT-221'), (1.2, 'BERTO', 'gesture', 'HC-MOT-221'), (1.4, 'PINA', 'gesture', 'HC-MOT-048'), (1.3, 'MARTA', 'emo', 'HC-MOT-057'), (1.3, 'BERTO', 'emo', 'HC-MOT-057')],
           sfx=[(1.3, 'HC-SFX-153', -60), (1.4, 'HC-SFX-063', 2), (1.5, 'HC-SFX-076', -2)])
    s.shot('MCU', on='MARTA', lines=[('MARTA', 'Count!', dict(wait=.1, gain=2)), ('CARRIER', 'One.', dict(wait=.2)), ('ROSA', 'Two.'), ('CARRIER', 'Three.'), ('ROSA', 'Four.')], do=[(0, 'MARTA', 'look', (300, 700)), ('L0', 'MARTA', 'emo', 'HC-MOT-056')], post=.4)
    s.shot('MCU', on='PINA', lines=[('PINA', 'Thirteen! I am here. The box is here too.', dict(wait=.5))], do=[(0, 'PINA', 'look', (970, 840)), ('L0', 'PINA', 'emo', 'HC-MOT-234')], post=.6)
    s.shot('AT', at=(970, 800, 2.2), lines=[('KE', 'Nobody had fallen. But the box had hit the ice, and the seal had cracked. A smell came out.', dict(wait=.4))], post=.5)
    s.shot('MCU', on='ROSA', lines=[('ROSA', 'What kind of cheese smells of paint?', dict(wait=.4))], do=[(0, 'ROSA', 'look', (970, 840)), ('L0', 'ROSA', 'emo', 'HC-MOT-237')], post=1.2)
    s.amb(BLIZZARD, -3)
    return s.cut('mist')


def s10():
    s = Sc('S10', 'Turn it to the wall', 'HC-BG-001', 'cq_kho_thoc', 'hut', bg_opts=dict(giuong=False))
    s.who('MARTA', MARTA, 700, 1, 'stand', V['MARTA'])
    s.who('BERTO', BERTO, 1290, -1, 'stand', V['BERTO'])
    s.who('PINA', PINA, 1530, -1, 'cold', V['PINA'], scale=1.12)
    s.prop(BOX, 990, 890, z=3, vo=1., he=.35, don=False)
    s.tell('In an old hut they put the box in the middle of the floor. Everybody looked at the crack.', 'WS', on=['MARTA', 'BERTO', 'PINA'], cam=PUSH, do=[(0, q, 'look', (990, 830)) for q in ('MARTA', 'BERTO', 'PINA')])
    s.talk(('BERTO', 'The seal is broken. If somebody opens it now, they will lock me up.', dict(emo='worried')),
           ('MARTA', 'Nobody opens it.', dict(emo='firm', wait=.2)),
           ('BERTO', 'They will ask me about the crack.', dict(emo='worried', wait=.3)),
           ('MARTA', 'Tell them the ice asked first.', dict(emo='firm', wait=.3)),
           ('PINA', 'You know what it is.', dict(emo='doubt', to='MARTA', wait=.6, hear='worried')),
           ('MARTA', 'I know we have to be up there by three.', dict(to='PINA', wait=.7, tone='quiet', post=.5)), wide=None, group=['BERTO', 'MARTA'])
    s.shot('CU', on='MARTA', cam=PUSH, lines=[('KE', "She knew that smell. She had smelled it a few hours ago, on her sister's sleeve.", dict(wait=.4))], do=[(0, 'MARTA', 'look', (990, 830)), ('L0+2', 'MARTA', 'emo', 'HC-MOT-231')], post=1.4)
    s.amb(WIND, 0)
    return s


def s11():
    s = trail('S11', 'The other shoulder')
    s.who('MARTA', MARTA, 1010, 1, CARRY, V['MARTA'], emo='tired')
    s.who('BERTO', BERTO, 1362, 1, CARRY, V['BERTO'])
    s.who('ROSA', ROSA, 750, 1, CLIMB, V['ROSA'])
    pack(s, 774, 262, 1)
    s.prop(BOX, 1186, 646, z=4, treo=True, vo=1.)
    s.talk(('ROSA', 'Change over, my girl. Nobody pays extra for being greedy.', dict(emo='tender', hear='tired')),
           ('MARTA', 'I am used to this shoulder.', dict(tone='quiet', wait=.8)),
           ('ROSA', 'That is exactly when it breaks.', dict(wait=.5, post=1.4)), wide='FS', close=('MCU', 'MCU'))
    s.amb(STEPS, -1).amb(BREATH, -2)
    s.music(NIGHT, -5, fade_in=1.)
    return s


def s12():
    s = trail('S12', 'The people coming down')
    s.who('PINA', PINA, 1420, -1, 'cold', V['PINA'], scale=1.12)
    s.who('BERTO', BERTO, 1620, -1, 'stand', V['BERTO'])
    s.who('P1', MARTA, 700, -1, CARRY, None)
    s.who('P2', MARTA, 1210, -1, CARRY, V['CARRIER'])
    s.prop('HC-PRP-141', 955, F, z=4, cao=150, chan_=1., tay=1., tuyet=.4, nhun=.6)
    pack(s, 1420, 288, -1)
    s.tell('At the narrow place, another group was coming down. Going up, they carried bread. Going down, they carried people.', 'WS', on=['P1', 'P2', 'PINA', 'BERTO'], cam=SLIDE, do=[(0, 'PINA', 'look', (900, 760)), (0, 'BERTO', 'look', (900, 760))])
    s.shot('AT', at=(940, 760, 2.9), dur=2.6)
    s.shot('MCU', on='PINA', lines=[('PINA', 'That is a stamp. Nino.', dict(tone='quiet', wait=.3))], do=[(0, 'PINA', 'look', (900, 760)), ('L0', 'PINA', 'emo', 'HC-MOT-057')], post=.5)
    s.shot('MS', on=['P2', 'PINA'], lines=[('P2', 'It is only his lungs. He is breathing. Let us past, please.', dict(wait=.3))], do=[(0, 'P2', 'emo', 'HC-MOT-060')], post=.5)
    s.shot('MCU', on='BERTO', lines=[('BERTO', 'That is number ninety-two.', dict(tone='quiet', wait=.8))], do=[(0, 'BERTO', 'look', (900, 760)), ('L0', 'BERTO', 'emo', 'HC-MOT-054')], post=1.8)
    s.amb(BLIZZARD, -2).amb(SNOW, -4)
    return s


def s13():
    s = trail('S13', 'By the light of a match')
    s.who('PINA', PINA, 810, 1, 'stand', V['PINA'], scale=1.12)
    s.who('MARTA', MARTA, 1420, -1, 'stand', V['MARTA'], hidden=True)
    s.prop(BOX, 1040, F, z=3, vo=1., he=1., don=False, t1='S1')
    s.prop(BOX, 1040, F, z=3, vo=1., mo=1., don=False, t0='S1')
    s.tell('At the last rest, Pina did not eat her chestnuts. She lit a match.', 'FS', on='PINA', dx=100, do=[(0, 'PINA', 'look', (1040, 830)), ('L0e-2.2', 'PINA', 'gesture', 'HC-MOT-218')], sfx=[('L0e-1.2', MATCH, 1)], post=1.2)
    s.shot('MCU', on='PINA', lines=[('PINA', 'Luigi.', dict(tone='quiet', wait=.5)), ('PINA', 'Nino.', dict(tone='quiet', wait=.8))], do=[(0, 'PINA', 'base', 'HC-MOT-008'), (0, 'PINA', 'look', (1040, 830)), ('L0', 'PINA', 'emo', 'HC-MOT-061'), ('L1', 'PINA', 'emo', 'HC-MOT-057')], post=.6)
    s.prop(BOARD, 1040, 700, z=20, scale=3., chi='mot', t0='S2', t1='S3')
    s.shot('AT', at=(1040, 700, 2.1), lines=[('PINA', 'Tonio.', dict(tone='quiet', wait=1.2))], post=1.2)
    s.text('TONIO', 'S2+.5', 'S3-.1', y=860, size=92, spacing=10, plate=.6)
    s.shot('MS', on=['PINA', 'MARTA'], lines=[('MARTA', 'Take your hands off that.', dict(wait=.2)), ('PINA', 'He owes you three sacks.', dict(tone='sad', wait=.6))], do=[(0, 'MARTA', 'show'), (0, 'MARTA', 'look', 'PINA'), (0, 'PINA', 'look', 'MARTA'), ('L0', 'MARTA', 'emo', 'HC-MOT-058'), ('L1', 'PINA', 'emo', 'HC-MOT-055'), ('L1e', 'MARTA', 'look', (1040, 830)), ('L1e+.3', 'MARTA', 'emo', 'HC-MOT-231')], post=1.2)
    s.shot('MCU', on='MARTA', lines=[('KE', 'Grave markers. Freshly painted, with a name on each. Thirteen names.', dict(wait=.4)), ('PINA', 'There is no date. Marta, they have left room for the date.', dict(tone='quiet', wait=.7))], do=[(0, 'MARTA', 'look', (1040, 830))], post=2.4)
    s.amb(HEART, 0).amb(BLIZZARD, -9)
    return s


def s14():
    s = cave('S14', 'Ordered in advance')
    s.who('ROSA', ROSA, 760, 1, 'HC-MOT-002', V['ROSA'])
    s.who('BERTO', BERTO, 1300, -1, 'stand', V['BERTO'])
    s.crowd([MARTA, ROSA, MARTA], 5, 260, 620, 893, 910, ['HC-MOT-010', 'HC-MOT-003'], faces=1, seed=33, dim=.2, emo='HC-MOT-054')
    s.tell('All of those men were alive. The women had given them bread on Friday, and told them to change their socks.', 'WS', on=['ROSA', 'BERTO'], cam=PUSH, wait=.8, post=.6)
    s.talk(('ROSA', 'Graves they can order in advance. I asked for boots three months ago.', dict(emo='angry', wait=.4)),
           ('BERTO', 'There is going to be an attack. Those are the men who go first. Somebody has done the arithmetic.', dict(tone='quiet', emo='sad', wait=.5, hear='sad')),
           ('ROSA', 'Is your name in there?', dict(tone='quiet', wait=.8, emo='worried')),
           ('BERTO', 'I have not looked.', dict(tone='quiet', wait=1., emo='afraid', post=2.)), wide=None, every=9)
    s.amb(BLIZZARD, -7)
    return s


def s15():
    s = depot('S15', 'Paint')
    s.who('LUCIA', LUCIA, 'so-40', -1, 'HC-MOT-031', V['LUCIA'], emo='tears')
    s.tell('Marta knew more than the smell. She knew the little hook on the letter G. It was her sister who had painted these.', 'MS', on='LUCIA', dx=-60, cam=PUSH, wait=.7, sfx=[(.5, 'HC-SFX-122', 1)], post=.5)
    s.shot('CU', on='LUCIA', lines=[('KE', 'She painted letters the way other people embroider. She had done half the wedding invitations in the valley.', dict(wait=.4)), ('MARTA', 'She has had red eyes all week. She told me it was the paint.', dict(tone='quiet', wait=.8))], do=[(0, 'LUCIA', 'look', (420, 800)), ('L0+1', 'LUCIA', 'emo', 'HC-MOT-055')], post=1.8)
    s.amb(LAMP, -4)
    s.music(SAD, -4, fade_in=1.5)
    return s


def s16():
    s = cave('S16', 'Four opinions')
    s.who('PINA', PINA, 760, 1, 'stand', V['PINA'], scale=1.12)
    s.who('ROSA', ROSA, 520, 1, 'HC-MOT-002', V['ROSA'])
    s.who('BERTO', BERTO, 1270, -1, 'stand', V['BERTO'])
    s.who('MARTA', MARTA, 1500, -1, 'stand', V['MARTA'])
    s.talk(('PINA', 'Throw them off the mountain! If there is no grave, they cannot die.', dict(emo='tears', to='BERTO')),
           ('ROSA', 'They can, child. They just die without a name. I have dug those graves myself. I know.', dict(tone='quiet', emo='sad', to='PINA', wait=.3, hear='sad')),
           ('BERTO', 'If this does not arrive, you all lose your work. And I go to a military court.', dict(emo='worried', to='PINA', wait=.3)),
           wide='WS', group=['PINA', 'ROSA', 'BERTO', 'MARTA'], every=9)
    s.shot('MCU', on='MARTA', lines=[('MARTA', 'We were paid to carry it up. So we carry it up.', dict(wait=.8)), ('BERTO', 'Thank you.', dict(tone='quiet')), ('MARTA', 'But not in a box. How many of us are there?', dict(tone='quiet', wait=.6)), ('PINA', 'Thirteen.', dict(tone='quiet', wait=.7))], do=[(0, 'MARTA', 'look', (1010, 830)), ('L2', 'MARTA', 'look', 'PINA'), ('L0', 'MARTA', 'emo', 'HC-MOT-063')], post=1.3)
    s.amb(BLIZZARD, -5)
    return s


def s17():
    s = trail('S17', 'Everybody takes a name', 'ww1_ben_cang', 'may')
    s.who('ROSA', ROSA, 520, 1, 'HC-MOT-002', V['ROSA'])
    s.who('PINA', PINA, 790, 1, 'stand', V['PINA'], scale=1.12)
    s.who('MARTA', MARTA, 1090, 1, 'stand', V['MARTA'])
    s.who('BERTO', BERTO, 1370, -1, 'stand', V['BERTO'], hold={'n': LANTERN})
    pack(s, 520, 280, 1, board=True)
    pack(s, 790, 288, 1, board=True)
    s.prop(BOARD, 1010, 604, z=-3, scale=.86, rot=78, chi='mot')
    s.shot('MCU', on='ROSA', lines=[('ROSA', 'I will take Luigi. He is afraid of the dark.', dict(tone='quiet', wait=.5))], do=[('L0', 'ROSA', 'emo', 'HC-MOT-062')], post=.4)
    s.shot('MCU', on='PINA', lines=[('PINA', 'Tonio.', dict(tone='quiet', wait=.5))], do=[('L0', 'PINA', 'emo', 'HC-MOT-063')], post=.5)
    s.talk(('MARTA', 'Berto. I have got you.', dict(tone='quiet', wait=.6, emo='tender', hear='surprised')),
           ('BERTO', 'So I am in there.', dict(tone='quiet', wait=1., emo='fading_smile', post=1.6)), wide='MS')
    s.tell('Thirteen baskets, and a white board sticking out of each. From behind, it looked like a graveyard walking uphill.', 'WS', on=['ROSA', 'PINA', 'MARTA', 'BERTO'], cam=PULL, wait=.6, post=1.8)
    s.amb(STEPS, -3)
    s.music(SONG, 0, t0='S3-1', fade_in=2., fade_out=2.)
    return s.cut('snow')


def s18():
    s = post('S18', 'Still hot')
    s.who('TONIO', TONIO, 'giua-110', 1, 'stand', V['TONIO'])
    s.who('MARTA', MARTA, 'giua+190', -1, 'stand', V['MARTA'])
    s.who('PINA', PINA, 'lieu', -1, 'stand', V['PINA'], scale=1.12)
    s.crowd([BERTO, CAPT, LUIGI], 4, 600, 800, 893, 902, ['HC-MOT-002', 'HC-MOT-009'], faces=1, seed=12, dim=.12, emo='HC-MOT-052')
    pack(s, 1420, 288, -1, board=True)
    s.tell('They reached the post at three in the morning. And the men whose names they were carrying came running out to meet them.', 'WS', on=['TONIO', 'MARTA', 'PINA'], cam=PUSH, sfx=[(.6, 'HC-SFX-151', -4)])
    s.talk(('TONIO', 'Thirteen! There is a new one! Come in, come in, the soup is hot!', dict(emo='smile', hear='sad')),
           ('MARTA', 'First I want my three sacks.', dict(emo='firm', wait=.6, hear='surprised')),
           ('TONIO', 'You climbed for four hours, in the snow, for three sacks?', dict(emo='surprised')),
           ('MARTA', 'Tonight I feel like collecting what people owe me.', dict(tone='quiet', wait=.7, emo='tender', post=1.2)), wide='MS', every=9)
    s.shot('MCU', on='TONIO', lines=[('TONIO', 'Fine, fine. Everybody is here. Only Luigi is down in the hospital, with a fever.', dict(wait=.3))], do=[(0, 'TONIO', 'look', 'MARTA'), ('L0+2', 'TONIO', 'emo', 'HC-MOT-056')], post=.5)
    s.shot('MS', on='PINA', lines=[('KE', 'The women stood with their backs against the wall. Nobody wanted to turn round.', dict(wait=.4))], do=[(0, 'PINA', 'look', 'TONIO'), ('L0+1', 'PINA', 'emo', 'HC-MOT-055')], post=1.2)
    s.amb(BOIL, -2).amb(WIND, -8)
    return s


def s19():
    s = Sc('S19', 'The captain', 'HC-BG-001', 'ww1_lan_dem', 'hut', bg_opts=dict(giuong=False))
    s.who('CAPT', CAPT, 1130, -1, 'formal', V['CAPT'], emo='tired')
    s.who('MARTA', MARTA, 830, 1, 'stand', V['MARTA'], emo='firm')
    s.prop('HC-PRP-001', 1390, 890, z=4, den=True)
    s.prop(BOX, 470, 890, z=3, vo=1., mo=1., don=False)
    s.talk(('CAPT', 'This box is empty.', dict(wait=.5)),
           ('MARTA', 'It was heavy, sir. We made it lighter.', dict(wait=.6)),
           ('CAPT', 'That is army property.', dict(wait=.4)),
           ('MARTA', 'You have a list, sir, with names on it. When do you fill in the date?', dict(wait=.5)),
           ('CAPT', 'They have not told me the date.', dict(tone='quiet', wait=.8)),
           ('MARTA', 'But they told you the names.', dict(tone='quiet', wait=.5, hear='sad', post=1.4)),
           wide='FS', every=9)
    s.shot('MCU', on='CAPT', cam=PUSH, lines=[('CAPT', 'Last time there were no markers. I wrote to thirty mothers, that I did not know where their sons were lying.', dict(tone='quiet', wait=.5)), ('CAPT', 'I ordered these myself.', dict(tone='quiet', wait=.8))],
           do=[(0, 'CAPT', 'look', (1390, 760)), ('L1', 'CAPT', 'look', 'MARTA'), ('L0+2', 'CAPT', 'emo', 'HC-MOT-054')], post=1.4)
    s.hush('CU', 'MARTA', 2.4, do=[(0, 'MARTA', 'look', 'CAPT'), (.6, 'MARTA', 'emo', 'HC-MOT-054')])
    s.amb(LAMP, -3).amb(WIND, -6)
    return s


def ward(id, title, fire):
    s = Sc(id, title, 'HC-BG-090', 'cq_dem_vay' if not fire else 'ww1_lan_dem', 'tunnel' if False else 'hall')
    s.prop(STOVE, 1000, 896, z=-4, scale=1.1, lua_=fire, cua=1., vach=False, am=False)
    return s


def s20():
    s = ward('S20', 'Dry and nicely painted', 0.)
    s.who('ROSA', ROSA, 760, 1, 'HC-MOT-002', V['ROSA'])
    s.who('LUIGI', LUIGI, 1290, -1, 'cold', V['LUIGI'], emo='worried')
    pack(s, 760, 280, 1, hang=(), khan=False, board=True)
    s.tell('Rosa went down to look for him. The hospital was a cellar, with nine sick men and one stove. The stove was cold.', 'WS', on=['ROSA', 'LUIGI'], cam=PUSH)
    s.talk(('LUIGI', 'Is somebody there? It is so dark in here.', dict(tone='quiet', emo='afraid', hear='tender')),
           ('ROSA', 'It is only me. Why is there no fire?', dict(tone='quiet', wait=.4)),
           ('LUIGI', 'There has been no firewood since Sunday, Grandmother.', dict(tone='quiet')),
           ('ROSA', 'Is that so.', dict(tone='quiet', wait=.8, emo='doubt', post=.9)),
           ('ROSA', 'Well. I have some here. It is dry, it is cut to size, and nicely painted.', dict(emo='smile', wait=.4)),
           ('LUIGI', 'There is something written on it. What does it say?', dict(tone='quiet', wait=.6, emo='tired')),
           ('ROSA', 'It says, sleep well.', dict(tone='quiet', wait=1.1, emo='tender', post=1.8)), wide=None, every=9)
    s.amb('HC-SFX-157', -6).amb(WIND, -10)
    return s.cut('match')


def s21():
    s = ward('S21', 'Berto burns well', 1.)
    s.who('MARTA', MARTA, 740, 1, 'stand', V['MARTA'])
    s.who('BERTO', BERTO, 1260, -1, 'HC-MOT-178', V['BERTO'])
    s.who('PINA', PINA, 500, 1, 'stand', V['PINA'], scale=1.12)
    s.crowd([LUIGI, TONIO, BERTO], 4, 1420, 1760, 890, 905, ['HC-MOT-003', 'HC-MOT-010'], faces=-1, seed=8, dim=.15, look='BERTO')
    s.vfx('HC-VFX-007', 1000, 800, z=30, n=34, w=70, h=420, glow=.4)
    s.tell('Then the others came down, one after the other, with their boards. Marta put Berto in, because he was the one she had carried.', 'WS', on=['PINA', 'MARTA', 'BERTO'], cam=PUSH, do=[(0, q, 'look', (1000, 800)) for q in ('PINA', 'MARTA', 'BERTO')], sfx=[(.4, 'HC-SFX-003', 2)])
    s.talk(('BERTO', 'I burn rather well, do I not?', dict(emo='smile', wait=.6, hear='smile')),
           ('MARTA', 'You are damp. You smoke.', dict(wait=.4, emo='smile')),
           ('PINA', 'Now Tonio. He is fat. He will last until breakfast.', dict(emo='smile', wait=.4, to='MARTA')),
           ('BERTO', 'And who is that, burning so quietly?', dict(emo='smile', wait=.5, to='MARTA')),
           ('MARTA', 'Nino. He was always polite.', dict(tone='quiet', wait=.5, emo='tender', to='BERTO', hear='tender')), wide=None, group=['BERTO', 'MARTA'])
    s.shot('CU', on='BERTO', cam=PUSH, lines=[('KE', 'He laughed. Then he was not laughing. Nobody looked at him, which was kind.', dict(wait=.8))], do=[(0, 'BERTO', 'look', (1000, 800)), (0, 'BERTO', 'emo', 'HC-MOT-226')], post=1.8)
    s.amb(FIRE, 0)
    s.music(HOPE, -5, fade_in=2.)
    return s


def s22():
    s = ward('S22', 'The warmest one', 1.)
    s.who('CAPT', CAPT, 1500, -1, 'formal', V['CAPT'])
    s.who('MARTA', MARTA, 740, 1, 'stand', V['MARTA'], emo='worried')
    s.who('ROSA', ROSA, 500, 1, 'HC-MOT-002', V['ROSA'], emo='worried')
    s.vfx('HC-VFX-007', 1000, 800, z=30, n=34, w=70, h=420, glow=.4)
    s.tell('Then they saw the captain in the doorway. He could have arrested every one of them.', 'WS', on=['ROSA', 'MARTA', 'CAPT'], do=[(0, 'CAPT', 'look', (1000, 800))], post=1.)
    s.shot('FS', on=['MARTA', 'CAPT'], dur=4.6, do=[(.2, 'CAPT', 'move', 1255, dict(gait='HC-MOT-018')), (2.4, 'CAPT', 'base', 'HC-MOT-178'), (2.6, 'CAPT', 'look', (1000, 800))], sfx=[(.3, 'HC-SFX-039', -4)])
    s.shot('MS', on=['MARTA', 'CAPT'], lines=[('CAPT', 'Who is that, in the stove?', dict(tone='quiet', wait=.3)), ('ROSA', 'Luigi, sir.', dict(tone='quiet', wait=.4)), ('CAPT', 'Luigi is in that bed over there.', dict(tone='quiet', wait=.5)), ('ROSA', 'Yes, sir. He is asleep. He is warm.', dict(tone='quiet', wait=.5))],
           do=[(0, 'CAPT', 'look', (1000, 800)), (0, 'MARTA', 'look', 'CAPT'), ('L2', 'CAPT', 'look', (1500, 700)), ('L3e', 'CAPT', 'look', (1000, 800))], post=1.4)
    s.shot('MCU', on='CAPT', lines=[('CAPT', 'In my report, I will write that the box fell into a ravine.', dict(tone='quiet', wait=.6))], do=[(0, 'CAPT', 'look', (1000, 800))], post=.4)
    s.shot('MCU', on='MARTA', over='CAPT', lines=[('MARTA', 'Which ravine, sir?', dict(tone='quiet', wait=.5))], do=[(0, 'MARTA', 'look', 'CAPT'), ('L0', 'MARTA', 'emo', 'HC-MOT-061')], post=.3)
    s.shot('CU', on='CAPT', lines=[('CAPT', 'The warmest one.', dict(tone='quiet', wait=1.))], do=[(0, 'CAPT', 'look', (1000, 800)), ('L0', 'CAPT', 'emo', 'HC-MOT-062')], post=2.2)
    s.amb(FIRE, 0)
    return s.cut('glow')


def s23():
    s = post('S23', 'Onions', 'ww1_binh_minh', 'rang')
    s.who('TONIO', TONIO, 'bep+150', 1, 'stand', V['TONIO'])
    s.who('PINA', PINA, 'giua+10', -1, 'stand', V['PINA'], scale=1.12)
    s.prop(CRATE, 838, F, z=3)
    s.prop('HC-PRP-081', 838, F - 90, z=4, scale=.34, nam=True)
    s.tell('At dawn there was one board left. It had no name on it. Lucia had made one too many.', 'WS', on=['TONIO', 'PINA'], cam=PUSH)
    s.talk(('TONIO', 'Good wood, this. Nobody is using it. May I have it?', dict(emo='smile', hear='sad')),
           ('PINA', 'Do you not want to know what it is for?', dict(tone='quiet', emo='sad', wait=.5)),
           ('TONIO', 'Onions! Look at you, you are crying already. It is the onions, yes?', dict(emo='smile', wait=.4, hear='tears')),
           ('PINA', 'Yes. It is the onions.', dict(tone='quiet', emo='fading_smile', wait=.9, post=1.8)), wide=None, every=9)
    s.amb(KNIFE, -3).amb(BOIL, -7)
    return s


def s24():
    s = trail('S24', 'Empty baskets', 'ww1_binh_minh', 'rang', den=False)
    s.who('ROSA', ROSA, 1030, -1, 'HC-MOT-002', V['ROSA'])
    s.who('MARTA', MARTA, 760, 1, 'stick', V['MARTA'])
    pack(s, 1030, 280, -1, hang=(), khan=False)
    s.tell('They went down with empty baskets. None of them walked straight. They were not used to weighing so little.', 'WS', on=['MARTA', 'ROSA'], cam=SLIDE, sfx=[('E-1', HALL, 0)], post=1.2)
    s.talk(('ROSA', 'The attack will still come. Will it not?', dict(tone='quiet', emo='sad')),
           ('MARTA', 'Yes.', dict(tone='quiet', wait=.8)),
           ('ROSA', 'They will just order new ones.', dict(tone='quiet', wait=.5)),
           ('MARTA', 'Yes.', dict(tone='quiet', wait=.6)),
           ('ROSA', 'Then what did we do up there?', dict(tone='quiet', wait=.6)),
           ('MARTA', 'We kept them warm for one night. The rest was never in our baskets.', dict(tone='quiet', wait=.9, emo='tender', post=1.8)), wide='MS', every=9)
    s.amb(STEPS, -6)
    s.music(SONG, -3, fade_in=2.)
    return s


def s25():
    s = depot('S25', 'Two sisters', 'ww1_van_phong', 'sang', gui=3)
    s.who('LUCIA', LUCIA, 'so-60', 1, 'stand', V['LUCIA'], emo='sad')
    s.who('MARTA', MARTA, 'so+240', -1, 'stand', V['MARTA'])
    s.talk(('MARTA', 'Is the chair finished?', dict(tone='quiet', wait=.6, hear='worried')),
           ('LUCIA', 'You opened it.', dict(tone='quiet', wait=.9, emo='tears')),
           ('MARTA', 'Why did you not tell me?', dict(tone='quiet', wait=.4)),
           ('LUCIA', 'You would still have had to carry it. It would only have been heavier.', dict(tone='sad', wait=.6, hear='sad', post=.8)),
           ('LUCIA', 'I painted them as well as I could. I thought, if somebody has to lie there, then at least let someone have taken trouble over him.', dict(tone='sad', wait=.6, cam=PUSH, post=1.2)),
           ('LUCIA', 'They want thirty more next month.', dict(tone='quiet', wait=.5, frame='MCU')),
           ('MARTA', 'And?', dict(tone='quiet', wait=.5, emo='worried')),
           ('LUCIA', 'And I am going to spell every single name wrong. They will have to send them all back.', dict(wait=.7, emo='firm', hear='smile', post=1.6)), wide='MS', every=20)
    s.amb('HC-SFX-179', -4)
    return s.cut('page')


def s26():
    s = depot('S26', 'Condition: used', 'ww1_van_phong', 'sang', trong=True)
    s.who('PINA', PINA, 'giua-80', 1, 'stand', V['PINA'], scale=1.18)
    s.who('LUCIA', LUCIA, 'so-30', 1, 'stand', V['LUCIA'])
    s.who('ROSA', ROSA, 'giua+190', -1, 'HC-MOT-002', V['ROSA'])
    s.prop('HC-PRP-081', 118, 752, z=4, scale=.5)
    s.place('October 1917')
    s.tell(['That autumn the front broke, and the valley had to leave. There was one last parcel in the depot.', 'A chopping board, full of knife marks.'], 'WS', on=['LUCIA', 'PINA', 'ROSA'], cam=PUSH)
    s.talk(('PINA', 'Who sent it?', dict(emo='doubt', to='LUCIA')),
           ('LUCIA', 'There is no name. Only a note. It says, in payment for three sacks.', dict(wait=.5, emo='smile', to='PINA', hear='surprised', post=.6)),
           ('ROSA', 'Then he is alive. Dead men never remember what they owe.', dict(wait=.7, emo='smile', to='PINA', hear='tears', post=1.2)), wide=None, group=['PINA', 'LUCIA'])
    s.shot('MS', on='LUCIA', dx=-170, cam=PUSH, lines=[('KE', "In the army's book, you can still find that night. Lucia wrote it herself.", dict(wait=.5)), ('LUCIA', 'Thirteen carriers. Goods delivered: wood.', dict(tone='quiet', wait=.7)), ('LUCIA', 'Condition: used.', dict(tone='quiet', wait=.8))],
           do=[(0, 'LUCIA', 'face', -1), (0, 'LUCIA', 'look', (300, 800)), ('L2', 'LUCIA', 'emo', 'HC-MOT-062')], sfx=[('L1', PEN, 0)], post=1.6)
    s.shot('WS', on=['LUCIA', 'PINA', 'ROSA'], cam=CRANE_UP, dur=8.5)
    s.text('THE END', 'E-6', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb('HC-SFX-179', -4)
    return s


def film():
    return make('WW1-03', 'The Thirteenth Basket', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)],
                voices={k: V[k] for k in V}, names={'CARRIER': 'Carrier', 'P2': 'Carrier', 'CAPT': 'Captain'},
                score=[dict(id=SONG, t0='S26', t1='S26e', gain=1, fade_in=2., fade_out=3.)],
                chapters=[('The box', 'S1'), ('Four hours earlier', 'S2'), ('The guessing game', 'S5'), ('A crack in the seal', 'S9'), ('By the light of a match', 'S13'), ('Everybody takes a name', 'S16'),
                          ('Three in the morning', 'S18'), ('No firewood since Sunday', 'S20'), ('Two sisters', 'S25')])


THUMB = dict(scene='S13', at=8., text="DON'T|OPEN|THE BOX", side='right', zoom=1.35, dx=20, dy=-130)
SEO = dict(
    title='13 Women Carried a Sealed Box to War. One Looked Inside',
    alt_titles=['The Thirteenth Basket | A WW1 Story From the Italian Alps', 'They Were Told Never to Ask What Was in the Box'],
    description="""February 1917, the Italian Alps. Every night the women of a mountain valley carry bread, wool and letters up to the front line on their backs. Tonight there is something extra: a long wooden box, sealed with red wax, and a clerk who will not say what is in it.

Everybody guesses. Cheese. Shoes. The captain's wine. Then the box hits the ice, the seal cracks, and a sixteen year old girl with her brother's boots and one box of matches decides to look.

The Thirteenth Basket is an animated short film about the women carriers of the Carnic Alps in the First World War. They were between fifteen and sixty years old, carried thirty to forty kilos in wicker baskets, climbed for four or five hours in the snow, and earned one and a half lira a trip. On the way down they carried the wounded.

A quiet story with dry jokes, a warm stove and a cook who never gives back the sacks.

New animated history stories on this channel. Subscribe if you like war stories about ordinary people.""",
    keywords=['ww1 story', 'world war 1 animation', 'animated short film', 'stickman animation', 'italian front', 'women in ww1', 'alps ww1', 'untold history', 'portatrici carniche', 'historical short film', 'history animation',
              'first world war', 'plot twist story', 'war stories'],
    hashtags=['#WW1', '#AnimatedShortFilm', '#History', '#WomenInHistory'],
    playlist='Stickman Historical Cinema: World War I',
    pinned_comment='Throw the box off the mountain, deliver it, or burn it? What would you have done with it at three in the morning?')
