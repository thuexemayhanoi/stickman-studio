"""The Vase Nobody Read. English film from historical/films/WW1-04.film.txt."""
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

ANNA, LEE, FARMER, PRIEST, HUANG, TAO, WEI, BUYER, KEEPER = (f'HC-CHR-{n:03d}' for n in (94, 137, 93, 156, 158, 92, 138, 130, 124))
IRMA = LEE       # the same face: Lee is her mother's daughter (variant 0 in 1919, variant 1 later)
V = dict(ANNA='EN-17', LEE='EN-21', VICTOR='EN-06', PRIEST='EN-14', HUANG='EN-15', TAO='EN-04', WEI='EN-05', IRMA='EN-18', BUYER='EN-12', KEEPER='EN-16', WOMAN='EN-27')
VASE, BOWL = 'HC-PRP-074', 'HC-PRP-075'
CLOCK, PAGE, CROWS, TRUCK, RAIN, TENT, BIRDS, FIRE, FROGS, SPOON, TAP, ROOM, WIND, GRAVEL, DOOR, SHOVEL, HAMMER, CAFE, POUR, COIN = (
    f'HC-SFX-{n:03d}' for n in (20, 124, 80, 169, 103, 104, 112, 131, 107, 127, 147, 179, 118, 177, 163, 139, 137, 159, 130, 148))
ACCORDION, SADNEWS, LOW, HOPE, TENSE, YEARS = 'HC-MUS-039', 'HC-MUS-004', 'HC-MUS-020', 'HC-MUS-005', 'HC-MUS-019', 'HC-MUS-079'
F = 898


def kind(s, key, k):
    """One figure out of a set. Call it after the first shot."""
    s.d['shots'][0]['do'].append((-1., key, 'set', {'kieu': str(k)}, dict(fade=.01)))


def room(id, title, year=1963, hour='sang', look='ww1_van_phong'):
    return Sc(id, title, 'HC-BG-107', look, 'room', bg_opts=dict(thap_nien=year, gio=hour, ghe_trong=False))


def yard(id, title, year=1975, sky='ngay', look='ww1_van_phong'):
    return Sc(id, title, 'HC-BG-071', look, 'yard', bg_opts=dict(thoi=year, troi=sky))


def vase(s, x=960, y=640, z=-6, scale=1.15, **o):
    return s.prop(VASE, x, y, z=z, scale=scale, **o)


def s1():
    s = room('S1', 'A poem in the front room')
    vase(s, 820, 660, hoa='nhua')
    s.tell('For fifty-six years, a farming family in Belgium kept flowers in an old brass vase. There was a Chinese poem on it.', 'WS', cam=PUSH, wait=.3)
    s.shot('AT', at=(820, 590, 3.4), lines=[('KE', 'They believed it was about the moon.', dict(wait=.3))], post=.3)
    s.prop(VASE, 1500, 980, z=40, scale=5.2, xoay=2, hoa=None, t0='S2', t1='S3')
    s.shot('AT', at=(1500, 600, 1.35), lines=[('KE', 'Nobody in that house could read Chinese. And the last line was not about the moon.', dict(wait=.3))], cam=PUSH, post=.8)
    s.shot('WS', dur=6.4, cam=PULL)
    s.card('THE VASE NOBODY READ', 'A story from Flanders, 1919 and 1975', 'S3+.4', 'S3+5.9')
    s.amb(CLOCK, 0)
    s.music(ACCORDION, -2, fade_in=1.2)
    return s.cut('page')


def s2():
    s = room('S2', 'Everything has a price')
    s.who('ANNA', ANNA, 'cua+20', 1, 'HC-MOT-011', V['ANNA'])
    s.who('LEE', LEE, 'phai+60', -1, 'stand', V['LEE'])
    s.place('Near Poperinge, Belgium, 1975')
    s.tell('In March 1975 old Victor died, and the farm was for sale. His daughter Lee had put a price on everything.', 'WS', on=['ANNA', 'LEE'], cam=PUSH)
    kind(s, 'LEE', 1)
    s.talk(('LEE', 'How much did you put on the vase?', dict(emo='tired')),
           ('ANNA', 'Nothing yet. Grandfather said, never turn it to face the wall.', dict(emo='tender')),
           ('LEE', 'Your grandfather said many things. He said he was not ill.', dict(emo='tired', wait=.4)),
           ('ANNA', 'He said not to cut down the pear tree, either.', dict(wait=.3)),
           ('LEE', 'So he had two wishes. In eighty-seven years.', dict(tone='quiet', wait=.6, emo='sad')),
           ('ANNA', 'What did he say about the television?', dict(wait=.4)),
           ('LEE', 'That it was a mistake. Forty francs.', dict(wait=.3, post=.6)), wide=None, every=9)
    s.shot('MCU', on='LEE', lines=[('KE', 'Her own name was one of his ideas. There were eleven girls called Maria in her class, and one called Lee.', dict(wait=.3)), ('KE', 'When she asked him why, he went out to feed the chickens.', dict(wait=.3))], do=[(0, 'LEE', 'look', (820, 600))], post=.7)
    s.amb(CLOCK, -3)
    return s


def s3():
    s = yard('S3', 'The tree in the way')
    s.who('BUYER', BUYER, 'giua+110', -1, 'stand', V['BUYER'])
    s.who('LEE', LEE, 'giua-190', 1, 'stand', V['LEE'])
    s.who('ANNA', ANNA, 'cua-20', 1, 'HC-MOT-011', None)
    s.shot('WS', on=['LEE', 'BUYER'], cam=PUSH, lines=[('BUYER', 'That tree goes, or I do not sign. My lorry cannot drive round it.', dict(wait=.8))], do=[(0, 'BUYER', 'gesture', 'HC-MOT-030')])
    kind(s, 'LEE', 1)
    s.talk(('LEE', 'My father walked round it for fifty years.', dict(emo='firm')),
           ('BUYER', 'Your father was not a lorry.', dict(wait=.4)),
           ('LEE', 'He asked for only two things, Mister.', dict(wait=.3)),
           ('BUYER', 'Then he should have sold it himself. You have until Sunday.', dict(wait=.5, post=.4)), wide=None, every=9)
    s.shot('AT', at=(1330, 640, 1.25), lines=[('KE', 'It was true. There was a path across the yard, and at the tree it made a wide bend, around a patch of grass that nobody ever stepped on.', dict(wait=.3))], cam=PUSH, post=.8)
    s.amb(CROWS, -1).amb(TRUCK, -10)
    return s


def s4():
    s = room('S4', 'The hedgehog', 1963, 'toi', 'ww1_lan_dem')
    s.who('ANNA', ANNA, 'trai-40', 1, 'HC-MOT-011', V['ANNA'])
    s.who('LEE', LEE, 'phai+20', -1, 'stand', V['LEE'])
    s.prop(BOWL, 1060, 648, z=-6, scale=.9, goc=False, day_=0., hoi=0.)
    s.tell('That evening they were packing the plates. There was one blue bowl, with a chip in it.', 'FS', on=['ANNA', 'LEE'], cam=PUSH)
    kind(s, 'LEE', 1)
    s.talk(('ANNA', 'Every March he put soup in this and carried it out to the tree. For the hedgehog. Did you ever see the hedgehog?', dict(emo='smile')),
           ('LEE', 'I saw the cat. The cat was as round as a cushion, every spring.', dict(wait=.5, hear='smile')),
           ('ANNA', 'Then why did he take his cap off, to feed the cat?', dict(tone='quiet', emo='doubt', wait=.5, hear='worried', post=1.5)),
           ('LEE', 'Dry the spoons, Anna.', dict(tone='quiet', wait=.3, post=.9)), wide=None, every=9)
    s.amb(RAIN, -8).amb(CLOCK, -5)
    s.music(YEARS, -4, t0='S4')
    return s.cut('ripple')


def s5():
    s = room('S5', 'Cake first', 1953, 'chieu', 'med_lang_chieu')
    s.who('PRIEST', PRIEST, 'phai+70', -1, 'formal', V['PRIEST'])
    s.who('VICTOR', FARMER, 'cua', 1, 'stand', V['VICTOR'], emo='worried')
    s.who('LEE', LEE, 'cua_so+120', -1, 'stand', None)
    vase(s, 860, 662, hoa='le', xoay=1)
    s.place('1953')
    s.tell(['Somebody did read it once. In 1953, Father Hugo came for cake.', 'He had spent nine years in China, and he liked people to know it.'], 'WS', on=['VICTOR', 'PRIEST'], cam=PUSH, do=[(0, 'PRIEST', 'look', (860, 600))])
    kind(s, 'VICTOR', 1)
    kind(s, 'LEE', 1)
    s.talk(('PRIEST', 'Ah! Every child over there knows this one. Moonlight on the floor beside my bed. I took it for frost.', dict(emo='smile', act='point')),
           ('VICTOR', 'Have you read all of it, Father?', dict(tone='quiet', wait=.4)),
           ('PRIEST', 'I look up, and I see the moon. And then he looks down, and he thinks of home. They always think of home.', dict(emo='smile', wait=.3)),
           ('VICTOR', 'Read it to the end. Please.', dict(tone='quiet', emo='afraid', wait=.6)),
           ('PRIEST', 'Is that the plum cake? Cake first, my son. A poem does not get cold.', dict(emo='smile', wait=.4, post=1.3)), wide=None, every=9)
    s.amb('HC-SFX-126', -4).amb(CLOCK, -5)
    return s


def s6():
    s = room('S6', 'Not a present', 1953, 'toi', 'ww1_lan_dem')
    s.who('VICTOR', FARMER, 'trai-60', 1, 'stand', V['VICTOR'], emo='sad')
    s.who('LEE', LEE, 'phai-10', -1, 'stand', V['LEE'])
    vase(s, 900, 662, hoa='le', xoay=2)
    s.shot('FS', on=['VICTOR', 'LEE'], cam=PUSH, lines=[('LEE', 'You must have been very good to those men, if they gave you this.', dict(wait=.8))], do=[(0, 'VICTOR', 'look', (900, 590))])
    kind(s, 'VICTOR', 1)
    kind(s, 'LEE', 1)
    s.talk(('VICTOR', 'No.', dict(tone='quiet', wait=.8)),
           ('LEE', 'No what?', dict(emo='doubt', wait=.3)),
           ('VICTOR', 'It was not a present. It was left with me.', dict(tone='quiet', wait=.9, post=.9)), wide=None, every=9)
    s.tell('He turned the vase a little, so that the last line faced the room. Then he wound the clock.', 'MS', on='VICTOR', dx=120, wait=.4, do=[(.6, 'VICTOR', 'look', (900, 590))], post=1.2)
    s.amb(CLOCK, 0)
    return s.cut('ripple')


def s7():
    s = room('S7', 'Two men, two men', 1963, 'toi', 'cq_dem_vay')
    s.who('ANNA', ANNA, 'trai+30', 1, 'HC-MOT-011', V['ANNA'])
    s.who('LEE', LEE, 'phai+40', -1, 'stand', V['LEE'], hidden=True)
    s.tell("On the night after the buyer came, Anna found her grandfather's account book from 1919. He had paid somebody in cash, and he had not written down the names.", 'MS', on='ANNA', cam=PUSH, do=[(0, 'ANNA', 'look', (960, 640))], sfx=[(1., PAGE, 0)])
    kind(s, 'LEE', 1)
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S1', t1='S2', giay='thu', tay='gam', cho=.2, size=92, c='#2a1a14', speed=30., lines=['14 March.  Two men.', '15 March.  Two men.', '16 March.  Two men.', '17 March.  Two men.', '18 March.  One man.'])
    s.shot('MCU', on='ANNA', lines=[('ANNA', 'Two men. Two men.', dict(tone='quiet', wait=1.)), ('ANNA', 'Two men. Two men.', dict(tone='quiet', wait=.5)), ('ANNA', 'One man.', dict(tone='quiet', wait=1.5))], post=.9)
    s.shot('MS', on=['ANNA', 'LEE'], lines=[('LEE', 'Go to bed. The dead do not pay any more tax.', dict(wait=.5))], do=[(0, 'LEE', 'show'), (0, 'ANNA', 'look', 'LEE'), (0, 'LEE', 'look', 'ANNA'), (0, 'LEE', 'emo', 'HC-MOT-060')], post=1.)
    s.amb(CLOCK, -2)
    return s


def s8():
    s = Sc('S8', 'Not in the book', 'HC-BG-007', 'ww1_ben_cang', 'outdoor')
    s.who('ANNA', ANNA, 700, 1, 'HC-MOT-011', V['ANNA'])
    s.who('KEEPER', KEEPER, 1000, -1, 'HC-MOT-004', V['KEEPER'])
    s.tell(['In 1919, twelve thousand Chinese workers lived around this one town. They had come to clear up after the war.', 'Thirty-five of them are still here.'], 'WS', on=['ANNA', 'KEEPER'], cam=SLIDE)
    s.talk(('KEEPER', 'Everybody who died at work is in the book. Every one has a number, and the number is cut into the stone.', dict(emo='calm')),
           ('ANNA', 'And if he did not die at work? If he was helping a farmer, in the evening?', dict(emo='doubt', wait=.4)),
           ('KEEPER', 'Then he is not in the book.', dict(wait=.5)),
           ('ANNA', 'Then where is he?', dict(tone='quiet', wait=.4)),
           ('KEEPER', 'For that, miss, you would have to ask the farmer.', dict(tone='quiet', wait=.6, post=1.3)), wide=None, every=9)
    s.amb(WIND, -4).amb(GRAVEL, -10)
    return s


def cafe(id, title):
    s = Sc(id, title, 'HC-BG-073', 'ww1_van_phong', 'room')
    s.who('HUANG', HUANG, 'giua+120', -1, 'HC-MOT-001', V['HUANG'])
    s.who('ANNA', ANNA, 'giua-170', 1, 'HC-MOT-011', V['ANNA'])
    return s


def s9():
    s = cafe('S9', 'Three lines')
    s.tell('There was one Chinese restaurant in Ypres. Anna ordered noodles, and put the vase on the table.', 'WS', on=['ANNA', 'HUANG'], cam=PUSH)
    kind(s, 'HUANG', 1)
    s.d['shots'][-1]['lines'][0]['say'] = 'There was one Chinese restaurant in Eeper. Anna ordered noodles, and put the vase on the table.'
    s.talk(('HUANG', 'Oh, look at this! My mother sang me this one. Moonlight on the floor beside my bed. I took it for frost.', dict(emo='smile', hear='smile')),
           ('HUANG', 'I look up, and I see the moon. I look down, and...', dict(emo='smile', wait=.3, post=1.6)), wide=None, every=9)
    s.shot('CU', on='HUANG', dur=2.6, do=[(0, 'HUANG', 'emo', 'HC-MOT-056'), (0, 'HUANG', 'look', (780, 700))])
    s.talk(('ANNA', 'And I think of home. The priest told us.', dict(wait=.3)),
           ('HUANG', 'Your priest knew the poem too well. A man who knows a poem does not read it.', dict(tone='quiet', wait=.8, emo='sad')),
           ('ANNA', 'So what does it say?', dict(tone='quiet', wait=.4, emo='worried')),
           ('HUANG', 'Miss. Is there a pear tree at your house?', dict(tone='quiet', wait=1.2, emo='worried', hear='afraid', post=2.)), wide=None, every=9)
    s.amb(CAFE, -8, 0, 'S3')
    return s.cut('torn')


def waste(id, title, **o):
    return Sc(id, title, 'HC-BG-072', 'ww1_ben_cang', 'outdoor', bg_opts=o)


def s10():
    s = waste('S10', 'The door is still locked', nang=.8)
    s.who('IRMA', IRMA, 1380, 1, 'stand', V['IRMA'])
    s.who('VICTOR', FARMER, 1100, 1, 'tired', V['VICTOR'])
    s.place('February 1919')
    s.tell('Three months after the war ended, Victor and Irma came home. What was left of their farm was one doorstep, and one pear tree.', 'WS', on=['VICTOR', 'IRMA'], cam=CRANE_DOWN)
    kind(s, 'VICTOR', 0)
    kind(s, 'IRMA', 0)
    s.talk(('IRMA', 'The door is still locked.', dict(emo='smile', wait=.3)),
           ('VICTOR', 'What good is that? There are no walls.', dict(emo='sad')),
           ('IRMA', 'You can go in by the wall. I shall use the door.', dict(emo='smile', wait=.3)),
           ('IRMA', 'I kept this key for four years, Victor.', dict(emo='tender', tone='quiet', wait=.5)), wide=None, every=9)
    s.tell('She was expecting a child in the summer. The field behind the tree was full of iron, and he had seed for one harvest.', 'MS', on=['VICTOR', 'IRMA'], post=.9, do=[(0, 'IRMA', 'face', -1), (0, 'VICTOR', 'look', (1240, 700))])
    s.amb(WIND, -2)
    s.music(ACCORDION, -5, fade_in=2.)
    return s


def s11():
    s = Sc('S11', 'Good day, door', 'HC-BG-105', 'ww1_ben_cang', 'yard', bg_opts=dict(khan=False))
    s.who('IRMA', IRMA, 420, 1, 'stand', None)
    s.who('TAO', TAO, 1110, 1, 'HC-MOT-017', V['TAO'])
    s.crowd([TAO, WEI, TAO], 6, 640, 1040, 893, 912, ['HC-MOT-017', 'HC-MOT-018'], faces=1, seed=21, s0=.94, s1=1.02, dim=.14)
    s.tell(['The Allies had brought about 140,000 men over from China, to dig and to carry.', 'Now they were clearing the battlefields. When they walked by, the village closed its doors.'],
           'WS', on=['TAO'], cam=SLIDE, sfx=[(5.5, DOOR, 0), (7., DOOR, -4)], dx=-60)
    kind(s, 'IRMA', 0)
    s.shot('MCU', on='IRMA', dx=60, lines=[('WOMAN', 'Do not look at them. They steal chickens.', dict(wait=.3)), ('IRMA', 'There has not been a chicken in this village since 1914.', dict(wait=.4))], do=[(0, 'IRMA', 'look', (1100, 640)), ('L1', 'IRMA', 'emo', 'HC-MOT-058')], post=.5)
    s.shot('MCU', on='TAO', dx=80, lines=[('TAO', 'Good day! Good day!', dict(wait=.3)), ('TAO', 'Good day, door.', dict(wait=.9))], do=[(0, 'TAO', 'base', 'HC-MOT-003'), (0, 'TAO', 'look', (1660, 640)), (0, 'TAO', 'emo', 'HC-MOT-052'), ('L0', 'TAO', 'gesture', 'HC-MOT-196'), ('L1', 'TAO', 'emo', 'HC-MOT-053')], sfx=[('L0e+.1', DOOR, 1)], post=1.)
    s.amb('HC-SFX-011', -5)
    return s


def s12():
    s = yard('S12', 'Cash', 1919, 'chieu', 'med_lang_chieu')
    s.who('VICTOR', FARMER, 700, 1, 'stand', V['VICTOR'])
    s.who('TAO', TAO, 970, -1, 'stand', V['TAO'])
    s.who('WEI', WEI, 1180, -1, 'stand', V['WEI'])
    s.shot('WS', on=['VICTOR', 'TAO', 'WEI'], cam=PUSH, lines=[('VICTOR', 'The office says they will clear my field in August. What does my child eat until August?', dict(wait=.8))], do=[(0, 'VICTOR', 'look', 'WEI')])
    kind(s, 'VICTOR', 0)
    s.talk(('WEI', 'When a field has to wait, there is usually a reason.', dict(emo='worried', to='VICTOR')),
           ('TAO', 'He is going to have a child. I have a child. Mine learned to walk this year.', dict(emo='smile', to='WEI', wait=.3, hear='tender')),
           ('WEI', 'Then go home and walk with him.', dict(tone='quiet', to='TAO', wait=.5, emo='tender', post=.6)), wide=None, every=9, group=['TAO', 'WEI'])
    s.tell('There were old shells in the ground, and it was forbidden to hire the workers privately. Victor paid cash, after working hours, and told nobody.', 'WS', on=['VICTOR', 'TAO', 'WEI'], wait=.3, sfx=[('E-2', COIN, -4)], post=.6)
    s.amb(CROWS, -4)
    return s


def supper(id, title):
    s = yard(id, title, 1919, 'dem', 'cq_dem_vay')
    s.vfx('HC-VFX-076', 860, 904, z=6, s=.55, lua=1.)
    return s


def s13():
    s = supper('S13', 'Lee')
    s.who('VICTOR', FARMER, 430, 1, 'squat', V['VICTOR'])
    s.who('IRMA', IRMA, 650, 1, 'stand', V['IRMA'])
    s.prop(BOWL, 742, 906, z=7, scale=.8, goc=False)
    s.who('TAO', TAO, 1040, -1, 'squat', V['TAO'])
    s.who('WEI', WEI, 1250, -1, 'squat', V['WEI'])
    s.tell('They worked until it was too dark to see. Then Irma put soup into the only bowl she had, and it went round the fire.', 'WS', on=['VICTOR', 'IRMA', 'TAO', 'WEI'], cam=PUSH)
    kind(s, 'VICTOR', 0)
    kind(s, 'IRMA', 0)
    s.talk(('TAO', 'This tree. In China we say, lee.', dict(emo='smile', to='IRMA', hear='smile')),
           ('IRMA', 'Lee. That sounds like a name for a girl.', dict(emo='smile', wait=.4)),
           ('TAO', 'My family grows them, as big as this. Yours are very small. I think they are cold.', dict(emo='smile', wait=.3)),
           ('VICTOR', 'Come back in the autumn and taste them.', dict(emo='smile', wait=.4, to='TAO')),
           ('WEI', 'You must not cut a pear and share it. In our language, it sounds like saying goodbye.', dict(tone='quiet', emo='calm', to='IRMA', wait=.5)),
           ('IRMA', 'Then everybody will get a whole one.', dict(emo='tender', to='WEI', wait=.5, post=1.2)), wide=None, every=9, group=['TAO', 'IRMA', 'VICTOR', 'WEI'])
    s.amb(FIRE, -2).amb(FROGS, -10)
    s.music(ACCORDION, -5, fade_in=2.)
    return s


def bench(id, title):
    s = Sc(id, title, 'HC-BG-001', 'ww1_lan_dem', 'hut', bg_opts=dict(giuong=False, tuyet=False))
    s.prop('HC-PRP-006', 800, 890, z=-2)
    s.who('WEI', WEI, 800, 1, 'HC-MOT-093', V['WEI'])
    return s


def s14():
    s = bench('S14', 'The last line tomorrow')
    s.who('TAO', TAO, 1090, -1, 'squat', V['TAO'])
    for k, x in enumerate((1290, 1370, 1450)):
        s.prop(VASE, x, 890, z=-3, scale=.8, hoa=None, moi=1., xoay=k)
    s.prop(VASE, 868, 868, z=5, scale=.62, hoa=None, moi=1., xoay=1)
    s.tell('Back home, Wei had carved stone seals. Here he cut poems into empty shell cases, and soldiers bought them to put on the shelf.', 'WS', on=['WEI', 'TAO'], cam=PUSH)
    s.talk(('TAO', 'Make one for my son. With a pear on the front. And the poem everybody knows, so that he can read it himself.', dict(emo='smile')),
           ('WEI', 'Three lines tonight. The last one tomorrow. My eyes are tired.', dict(wait=.6)),
           ('TAO', 'You said that yesterday about the button on my coat.', dict(emo='smile', wait=.3)),
           ('TAO', 'You are just lazy. The poor man is thinking of home, and you make him wait until tomorrow.', dict(emo='smile', wait=.3, hear='smile', post=1.2)), wide=None, every=9)
    s.amb(HAMMER, -3)
    return s


def s15():
    s = yard('S15', 'The fourth day', 1919, 'ngay', 'ww1_van_phong')
    s.who('VICTOR', FARMER, 760, 1, 'stand', V['VICTOR'])
    s.who('TAO', TAO, 1090, -1, 'stand', V['TAO'])
    s.tell('By the fourth evening the field was flat. Only one corner was left, close to the tree.', 'WS', on=['VICTOR', 'TAO'], cam=PUSH)
    kind(s, 'VICTOR', 0)
    s.talk(('VICTOR', 'That is enough. I will plant flowers in that corner.', dict(emo='smile')),
           ('TAO', 'You go and get some water. One more corner, and your tree can have company.', dict(emo='smile', wait=.3)),
           ('VICTOR', 'It can wait until tomorrow.', dict(wait=.3)),
           ('TAO', 'Tomorrow I have to work for the government.', dict(emo='smile', wait=.4)),
           ('VICTOR', 'Then be careful.', dict(tone='quiet', wait=.5, emo='worried')),
           ('TAO', 'I am always careful. I have a son.', dict(emo='smile', wait=.4, post=1.1)), wide=None, every=9)
    s.amb(BIRDS, -3)
    return s


def s16():
    s = yard('S16', 'The bucket', 1919, 'ngay', 'ww1_van_phong')
    s.who('VICTOR', FARMER, 1010, -1, 'HC-MOT-007', None)
    s.vfx('HC-VFX-078', 900, 906, z=6, s=.26, nhip=(4.6, 5.0, 5.6, 6.4))
    s.shot('MS', on='VICTOR', dx=-60, dur=4.4)
    kind(s, 'VICTOR', 0)
    s.shot('AT', at=(900, 855, 6.), dur=3.2, sfx=[(.2, 'HC-SFX-063', 3), (.2, 'HC-SFX-054', -2)])
    s.shot('MS', on='VICTOR', dx=60, dur=5.2, do=[(.8, 'VICTOR', 'base', 'HC-MOT-016'), (1.2, 'VICTOR', 'face', 1), (1.4, 'VICTOR', 'look', (1500, 560)), (1.4, 'VICTOR', 'emo', 'HC-MOT-057')])
    s.shot('AT', at=(1400, 620, 1.35), dur=5., cam=PULL)
    s.amb(BIRDS, -1, 0, 4.5, fade=.3).amb(WIND, -14, 9., None)
    return s.cut('lights')


def s17():
    s = yard('S17', 'Three people know', 1919, 'dem', 'cq_dem_vay')
    s.who('VICTOR', FARMER, 820, 1, 'stand', V['VICTOR'], emo='sad')
    s.who('IRMA', IRMA, 610, 1, 'stand', V['IRMA'], emo='tears')
    s.who('WEI', WEI, 1120, -1, 'stand', V['WEI'], emo='sad')
    s.prop('HC-PRP-157', 985, 812, z=4, scale=.9, held=False)
    s.shot('WS', on=['IRMA', 'VICTOR', 'WEI'], cam=PUSH, lines=[('VICTOR', 'I will go and report it.', dict(tone='quiet', wait=1.8))])
    kind(s, 'VICTOR', 0)
    kind(s, 'IRMA', 0)
    s.talk(('WEI', 'Then you go to prison, and I go to prison. And he is still not in the book. He did not die at work.', dict(tone='quiet', wait=.4)),
           ('IRMA', 'Why do you not shout at us?', dict(tone='sad', wait=.6, to='WEI')),
           ('WEI', 'I took the money too. Four days.', dict(tone='quiet', wait=.9, to='IRMA', post=1.4)), wide=None, every=9, group=['VICTOR', 'WEI', 'IRMA'])
    s.shot('AT', at=(1400, 640, 1.3), lines=[('KE', 'They buried him under the pear tree, because it was the only living thing on that land.', dict(wait=.6)), ('KE', 'All three of them knew that it was wrong. They did it anyway.', dict(wait=.8))], cam=PUSH, post=1.8)
    s.amb(WIND, -8)
    s.music(SADNEWS, -4, t0='S3-1', fade_in=2.)
    return s


def s18():
    s = bench('S18', 'Tomorrow')
    s.prop(VASE, 868, 868, z=5, scale=.62, hoa=None, moi=1., xoay=3)
    s.tell('Before it got light, Wei cut the last line. He had promised it for tomorrow.', 'FS', on='WEI', cam=PUSH, wait=.8, post=.5)
    s.shot('CU', on='WEI', lines=[('WEI', 'Whoever reads this too quickly will think that you are homesick.', dict(tone='quiet', wait=.6)), ('WEI', 'Whoever reads it to the end will know where you are.', dict(tone='quiet', wait=.8))], do=[(0, 'WEI', 'look', (880, 760)), ('L1', 'WEI', 'emo', 'HC-MOT-055')], post=2.)
    s.amb(HAMMER, -1).amb(WIND, -14)
    return s


def s19():
    s = waste('S19', 'Until somebody asks', nang=.4)
    s.who('WEI', WEI, 1180, 1, 'stand', V['WEI'], emo='sad')
    s.who('VICTOR', FARMER, 1490, -1, 'stand', V['VICTOR'], emo='sad')
    s.prop(VASE, 1700, 884, z=2, scale=.85, hoa=None, moi=1., xoay=0)
    s.tell('A week later the workers were moved to another town. Wei put the vase on the doorstep.', 'WS', on=['WEI', 'VICTOR'], cam=SLIDE, sfx=[(.3, TRUCK, -6)])
    kind(s, 'VICTOR', 0)
    s.talk(('WEI', 'This is not a present. I am leaving it with you. Put it where people will look at it.', dict(tone='quiet')),
           ('VICTOR', 'What does it say?', dict(tone='quiet', wait=.5)),
           ('WEI', 'You know what it says. Wait until somebody asks.', dict(tone='quiet', wait=.5, emo='firm')),
           ('VICTOR', 'And if nobody asks?', dict(tone='quiet', wait=.6, emo='afraid')),
           ('WEI', 'Then you will have to look at it.', dict(tone='quiet', wait=1., post=2.)), wide=None, every=9)
    s.amb(WIND, -3)
    return s.cut('ripple')


def s20():
    s = cafe('S20', 'The fourth line')
    s.tell('In the restaurant in Ypres, everybody had stopped eating.', 'WS', on=['ANNA', 'HUANG'], cam=PUSH, wait=.4)
    kind(s, 'HUANG', 1)
    s.d['shots'][-1]['lines'][0]['say'] = 'In the restaurant in Eeper, everybody had stopped eating.'
    s.shot('CU', on='HUANG', lines=[('HUANG', 'Look down. Under the pear tree.', dict(tone='quiet', wait=1.)), ('HUANG', 'Tao Er, of Zichuan.', dict(tone='quiet', wait=1.1, say='Tao Err, of Dzuh Chwan.'))], do=[(0, 'HUANG', 'look', (780, 700)), ('L1e', 'HUANG', 'look', 'ANNA'), ('L0', 'HUANG', 'emo', 'HC-MOT-054')], post=2.2)
    s.talk(('ANNA', 'Where is that?', dict(tone='quiet', emo='tears')),
           ('HUANG', 'Half the world away from your kitchen.', dict(tone='quiet', wait=.4)),
           ('ANNA', 'He was working for my grandfather. For cash. For four days.', dict(tone='quiet', wait=.6, emo='sad')),
           ('ANNA', 'So he lied to us. All his life.', dict(tone='sad', wait=.6)),
           ('HUANG', 'He put his confession in the middle of the front room, and left it there for fifty-six years. He could not help it if none of you could read.', dict(tone='quiet', wait=.8, emo='tender', post=1.6)), wide=None, every=9)
    s.amb(ROOM, -6)
    return s


def s21():
    s = room('S21', 'To the end', 1963, 'toi', 'ww1_lan_dem')
    s.who('ANNA', ANNA, 'trai-40', 1, 'HC-MOT-011', V['ANNA'])
    s.who('LEE', LEE, 'phai+20', -1, 'stand', V['LEE'], emo='sad')
    s.prop(BOWL, 1060, 648, z=-6, scale=.9, goc=False, day_=0., hoi=0.)
    s.shot('FS', on=['ANNA', 'LEE'], cam=PUSH, lines=[('LEE', 'He begged that priest to read to the end. I was there. I was cutting the cake.', dict(tone='quiet', wait=1.))], do=[(0, 'LEE', 'look', (1060, 640))])
    kind(s, 'LEE', 1)
    s.talk(('ANNA', 'He walked round the tree so that he would not step on him.', dict(tone='quiet', wait=.4)),
           ('LEE', 'My mother was carrying me that spring. That field fed me. Do you understand what I am telling you?', dict(tone='sad', wait=.6, emo='tears', hear='sad')),
           ('ANNA', 'Mama. I asked Mr Huang how to say pear in Chinese.', dict(tone='quiet', wait=1., emo='tender')),
           ('LEE', 'How?', dict(tone='quiet', wait=.5, emo='doubt')),
           ('ANNA', 'Lee.', dict(tone='quiet', wait=1.1, emo='tears', post=1.2)), wide=None, every=9)
    s.shot('CU', on='LEE', cam=PUSH, dur=4.4, do=[(0, 'LEE', 'look', 'ANNA'), (.7, 'LEE', 'emo', 'HC-MOT-055'), (2.4, 'LEE', 'look', (1000, 900))])
    s.amb(CLOCK, -3)
    s.music(LOW, -3, t0='S5', fade_in=2.)
    return s


def s22():
    s = yard('S22', 'Sunday')
    s.who('LEE', LEE, 1370, -1, 'stand', V['LEE'], emo='firm')
    s.who('BUYER', BUYER, 1060, 1, 'stand', V['BUYER'], hold={'n': 'HC-PRP-002'})
    s.who('ANNA', ANNA, 'cua+120', 1, 'HC-MOT-011', None)
    s.tell('On Sunday the buyer came back, with the contract and a saw. Lee was standing on the grass.', 'WS', on=['BUYER', 'LEE'], cam=PUSH)
    kind(s, 'LEE', 1)
    s.talk(('BUYER', 'We had an agreement.', dict(emo='angry')),
           ('LEE', 'I know. I am breaking it.', dict(wait=.4)),
           ('BUYER', 'For an old tree?', dict(emo='surprised', wait=.2)),
           ('LEE', 'Somebody was renting this spot before you came.', dict(wait=.4, emo='firm')),
           ('BUYER', 'Renting it? Who? Did he pay?', dict(emo='doubt', wait=.3)),
           ('LEE', 'He paid. He paid far too much.', dict(tone='quiet', wait=.9, emo='sad', post=1.5)), wide=None, every=9)
    s.amb(CROWS, -3)
    return s


def s23():
    s = yard('S23', 'Like a nest', 1975, 'chieu', 'ww1_ben_cang')
    s.vfx('HC-VFX-004', screen=True, z=60, n=190, alpha=.6, ground=None)
    s.who('HUANG', HUANG, 880, 1, 'HC-MOT-001', V['HUANG'])
    s.who('LEE', LEE, 1170, -1, 'stand', V['LEE'], emo='sad')
    s.who('ANNA', ANNA, 620, 1, 'HC-MOT-011', None)
    s.tell(['The people from the cemetery came with small brushes. They found a brass button, and the ear flap of a leather cap.', 'The roots had grown around him in a ring, like a nest.'], 'WS', on=['ANNA', 'HUANG', 'LEE'], cam=PUSH, wait=.6, post=.8)
    kind(s, 'HUANG', 1)
    kind(s, 'LEE', 1)
    s.talk(('LEE', 'Fifty-six years. And it still flowers every spring.', dict(tone='quiet', wait=.4)),
           ('HUANG', 'It had somebody to hold on to.', dict(tone='quiet', wait=.6, emo='tender')),
           ('HUANG', 'And you ate the pears from this tree?', dict(tone='quiet')),
           ('LEE', 'All my life. They were the sweetest for miles.', dict(tone='quiet', wait=.5, emo='tender')),
           ('LEE', 'My father never touched one. We thought he did not like fruit.', dict(tone='quiet', wait=.7, emo='sad', post=1.8)), wide=None, every=9)
    s.amb(TENT, -4)
    return s.cut('mist')


def s24():
    s = Sc('S24', 'No more directions', 'HC-BG-007', 'med_lang_chieu', 'outdoor', bg_opts=dict(hoa=True, suong=.3))
    s.who('HUANG', HUANG, 790, 1, 'HC-MOT-001', V['HUANG'])
    s.who('ANNA', ANNA, 540, 1, 'HC-MOT-011', V['ANNA'])
    s.who('KEEPER', KEEPER, 1080, -1, 'HC-MOT-004', V['KEEPER'])
    s.place('Autumn 1975')
    s.shot('WS', on=['ANNA', 'HUANG', 'KEEPER'], cam=PUSH, lines=[('KE', 'That autumn there were thirty-six.', dict(wait=.9)), ('KEEPER', 'Which line do you want on the stone, sir?', dict(wait=.9))])
    kind(s, 'HUANG', 1)
    s.talk(('HUANG', 'The last one. The proper one.', dict(tone='quiet', wait=.5, to='KEEPER')),
           ('ANNA', 'I look down, and I think of home.', dict(tone='quiet', wait=.6, to='HUANG', emo='tender')),
           ('HUANG', 'Now we can write it. He does not have to give directions any more.', dict(tone='quiet', wait=.8, to='ANNA', emo='tender', post=2.)), wide=None, every=9, group=['HUANG', 'ANNA', 'KEEPER'])
    s.amb(BIRDS, -6).amb(WIND, -10)
    s.music(HOPE, -5, fade_in=2.)
    return s


def s25():
    s = room('S25', 'To the family of', 1963, 'chieu', 'med_lang_chieu')
    s.who('ANNA', ANNA, 'trai-60', 1, 'HC-MOT-011', V['ANNA'])
    s.who('LEE', LEE, 'phai+10', -1, 'stand', V['LEE'])
    s.prop(BOWL, 1060, 648, z=-6, scale=.9, goc=False, t1='S2')
    s.place('Spring 1976')
    s.tell('They did not sell the farm. Tomorrow the vase was going on a long journey, to an address that was mostly a guess.', 'FS', on=['ANNA', 'LEE'], cam=PUSH)
    kind(s, 'LEE', 1)
    s.talk(('ANNA', 'To the family of Mr Tao Er. His son must be nearly sixty by now.', dict(emo='tender', say='To the family of Mister Tao Err. His son must be nearly sixty by now.')),
           ('LEE', 'Ask him if he likes pears.', dict(tone='quiet', wait=.5, emo='smile', hear='smile', post=.7)),
           ('ANNA', 'Where are you going with that soup?', dict(wait=.5, emo='doubt')),
           ('LEE', 'The hedgehog is hungry.', dict(tone='quiet', wait=.8, emo='tender', post=1.6)), wide=None, every=9)
    s.amb(CLOCK, -4)
    return s


def s26():
    s = yard('S26', 'Straight across', 1953, 'dem', 'cq_dem_vay')
    s.who('LEE', LEE, 560, 1, 'stand', None, hold={'n': (BOWL, dict(goc=False))})
    s.prop(BOWL, 1440, 916, z=7, scale=.8, goc=False, t0='S1')
    s.shot('WS', on='LEE', dx=260, lines=[('KE', 'She took the soup out across the yard.', dict(wait=.8)), ('KE', 'And for the first time in fifty-six years, somebody in that family walked straight to the tree.', dict(wait=1.2))],
           do=[(.4, 'LEE', 'move', 1330, dict(gait='HC-MOT-018', dur=9.))], post=1.2)
    kind(s, 'LEE', 1)
    s.shot('WS', on='LEE', dx=-120, cam=CRANE_UP, dur=8.5, do=[(0, 'LEE', 'drop', 'n'), (0, 'LEE', 'look', (1540, 800))])
    s.text('THE END', 'E-6', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb('HC-SFX-021', -5)
    return s


def film():
    return make('WW1-04', 'The Vase Nobody Read', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)],
                voices=dict(V), names={'WOMAN': 'Neighbour', 'HUANG': 'Mr Huang', 'PRIEST': 'Father Hugo', 'KEEPER': 'Cemetery keeper'},
                score=[dict(id=ACCORDION, t0='S26', t1='S26e', gain=1, fade_in=2., fade_out=3.)],
                chapters=[('A poem in the front room', 'S1'), ('Cake first, 1953', 'S5'), ('Two men, one man', 'S7'), ('Three lines', 'S9'), ('February 1919', 'S10'), ('Four evenings', 'S12'),
                          ('The last line tomorrow', 'S14'), ('Until somebody asks', 'S19'), ('The fourth line', 'S20'), ('Straight across', 'S23')])


THUMB = dict(scene='S20', at=25.2, text='READ IT|TO THE|END', side='right', zoom=1.35, dx=-110, dy=20)
SEO = dict(
    title='The Poem on This WW1 Vase Hid a Secret for 56 Years',
    alt_titles=['The Vase Nobody Read | A First World War Story', 'Nobody in the House Could Read It: A Flanders Mystery'],
    description="""A farmhouse in Flanders, 1975. The grandfather is dead, the farm is for sale and everything has a price on it, except one old brass vase. It was made from a shell case in 1919. There is a Chinese poem on it, and nobody in the family can read it.

He left them two wishes. Never cut down the pear tree. Never turn the vase to face the wall.

A priest read three of the four lines once, and then the cake arrived. Twenty-two years later his granddaughter carries the vase to the only Chinese restaurant in Ypres and asks somebody to read it to the end.

The Vase Nobody Read is an animated short film about the Chinese workers of the First World War. About 140,000 of them worked for the Allies on the Western Front. Thousands stayed on in 1919 to clear the battlefields of Belgium, and some of them cut poems into empty shell cases to sell to soldiers. The family, the farm and this vase are fictional.

New animated history stories on this channel. Subscribe if you like quiet mysteries with a real history behind them.""",
    keywords=['ww1 story', 'chinese labour corps', 'world war 1 animation', 'trench art', 'animated short film', 'stickman animation', 'flanders 1919', 'ypres history', 'family secret story', 'forgotten history', 'history animation',
              'mystery short film', 'plot twist story', 'li bai poem'],
    hashtags=['#WW1', '#AnimatedShortFilm', '#History', '#Flanders'],
    playlist='Stickman Historical Cinema: World War I',
    pinned_comment='Victor could have told the truth on any day for fifty-six years. Was the vase a confession, or was it hiding?')
