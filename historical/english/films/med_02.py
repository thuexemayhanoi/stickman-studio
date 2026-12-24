"""The Supper She Left Behind. English film from historical/films/MED-02.film.txt. Told backwards: every scene is earlier than the one before, until the reeds."""
from ..kit import CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from .med_01 import dress

LAM, TAM, TEO, MINH, YUN, HOK, CLERK, CALLER, MARKET = 'HC-CHR-064', 'HC-CHR-055', 'HC-CHR-153', 'HC-CHR-066', 'HC-CHR-065', 'HC-CHR-027', 'HC-CHR-056', 'HC-CHR-022', 'HC-CHR-045'
RIDERS = ['HC-CHR-072', 'HC-CHR-021', 'HC-CHR-049']
FOLK = ['HC-CHR-045', 'HC-CHR-022', 'HC-CHR-023', 'HC-CHR-026']
V = dict(LAM='EN-25', TAM='EN-17', TEO='EN-29', MINH='EN-03', YUN='EN-02', HOK='EN-06', CLERK='EN-10', CALLER='EN-08', PAL='EN-09', MAN='EN-12', MA='EN-22')
KIEU = dict(TAM='3', TEO='3', YOUNG='9', MA='10')
EMPTY, DRUM, HOOF, WASH, POUR, MEOW, FIRE, WIND, CLOTH = (f'HC-SFX-{n:03d}' for n in (70, 30, 115, 33, 130, 127, 131, 118, 40))
BUGS, CROWD, RAIN, STREAM, BOWLS, STEPS, BIRDS, BROOM, KNOCK, FLY, DOOR, BOIL, NEEDLE, BREATH = (f'HC-SFX-{n:03d}' for n in (21, 31, 103, 109, 126, 37, 112, 133, 162, 113, 165, 128, 135, 155))
SUPPER, TENSE, HEARTH, NAMES, QUIET, END, QUARREL, SAD = (f'HC-MUS-{n:03d}' for n in (29, 62, 61, 64, 20, 65, 63, 75))
SCARF = ('HC-PRP-057', dict(mo=.6))
LAMP = {'f': 'HC-PRP-159'}
TRAY, SEAT = 860, 1090


def home(id, title, look='ww1_lan_dem', tray=None, seat=True):
    """Inside the dyer's house: stove on the right, the tray on the mat, and the crate nobody else sits on."""
    s = Sc(id, title, 'HC-BG-017', look, 'hut', bg_opts=dict(mam=False))
    if tray is not None:
        s.prop('HC-PRP-056', TRAY, 912, z=12, scale=.8, **{'long_': 'dung', 'dua': 5, 'hoi': False, **tray})
    if seat:
        s.prop('HC-PRP-006', SEAT, 893, z=-4, scale=.72)
    return s


def yard(id, title, look='med_lang_chieu', **o):
    s = Sc(id, title, 'HC-BG-049', look, 'yard', bg_opts=dict(mam=False, **o))
    return s.amb(CLOTH, -10).amb(BIRDS, -8)


def street(id, title, look='ww1_ben_cang', **o):
    return Sc(id, title, 'HC-BG-050', look, 'yard', bg_opts=o)


def reeds(id, title, look='ww1_ben_cang'):
    s = Sc(id, title, 'HC-BG-037', look, 'outdoor', bg_opts=dict(mua='kho', troi='som', vit=False))
    s.vfx('HC-VFX-002', 960, 880, z=40, t1='S1').vfx('HC-VFX-010', 0, 0, screen=True, z=60)
    return s.amb(WIND, -2)


DONE = dict(up=(0, 1, 2, 3, 4), com=(0, 0, 0, 0, 0))


def s1():
    s = street('S1', 'Nobody home', guoc=True, suong=1.2)
    s.crowd(RIDERS, 7, 900, 1750, 868, 900, ['HC-MOT-010', 'HC-MOT-016'], faces=-1, seed=2, s0=.92, s1=1., dim=.12)
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.shot('WS', at=(1000, 600, 1.05), cam=SLIDE, lines=[('KE', 'In January of 1258, the Mongol army marched into the capital of Vietnam, and found nobody there.', dict(wait=.8))], sfx=[(.3, HOOF, 0)], post=.5)
    s.shot('AT', at=(1340, 640, 1.6), lines=[('KE', 'They stayed for nine days. Then they ran.', dict(wait=.4)), ('KE', 'When the people came home, most of them found their houses robbed, or burned. One woman found hers cleaned.', dict(wait=.6))], sfx=[(.2, DRUM, -6)], post=.8)
    s.amb(EMPTY, -1)
    s.music(TENSE, -5, fade_in=1.)
    return s.cut('mist')


def s2():
    s = home('S2', 'Five clean bowls', 'med_lang_chieu', DONE)
    s.who('LAM', LAM, 640, 1, 'stand', V['LAM'])
    s.who('TAM', TAM, 420, 1, 'stand', V['TAM'])
    s.who('TEO', TEO, 1210, -1, 'stand', V['TEO'])
    s.prop('HC-PRP-127', SEAT, 836, z=3, scale=.8, the='nam')
    s.place('Thang Long, February 2, 1258', .4, 4.6, y=150)
    s.shot('AT', at=(830, 660, 1.3), cam=PUSH, lines=[('TEO', 'Grandma! The enemy did our washing-up!', dict(wait=1.2))], do=[(0, 'TEO', 'emo', 'HC-MOT-059'), (0, 'TEO', 'look', 'LAM')], sfx=[(.2, DOOR, -4)], post=.4)
    s.talk(('TAM', 'Do not touch anything. Let your grandmother look.', dict(to='TEO', emo='worried')),
           ('LAM', 'Who puts bowls away like this? Upside down, and tilted, so the water runs out.', dict(emo='doubt', to='TEO', do=[('L0', 'LAM', 'look', (860, 860))], post=.4)),
           ('LAM', 'Only one person in this house does that. Minh.', dict(tone='quiet', emo='surprised', post=1.)), wide=None, every=9)
    s.tell(['Minh was her son. He had gone to war, a month before, and he had not come back.', 'The order had been: leave nothing for the enemy. Not one grain of rice. Mrs. Lam had left a cooked supper, for five.'], 'MS', on=['LAM', 'TAM'], cam=PUSH, do=[(1., 'TAM', 'emo', 'HC-MOT-054')], post=.5)
    s.tell('Somebody had eaten it. Somebody had washed the bowls. To find out who, we have to go backwards.', 'WS', at=(900, 600, 1.05), post=2.4)
    s.card('THE SUPPER SHE LEFT BEHIND', 'Vietnam, 1258', 'S5+.4', 'S5+7.4')
    s.amb('HC-SFX-179', -4)
    s.music(SUPPER, -3, t0='S3', fade_in=1.5)
    return s.cut('rewind')


def s3():
    s = home('S3', 'Two more')
    s.d['props'] = []
    s.prop('HC-PRP-006', SEAT, 893, z=-4, scale=.72)
    s.prop('HC-PRP-056', TRAY, 912, z=12, scale=.8, long_='dung', dua=5, hoi=False, up=(0, 1, 2), com=(0,) * 5)
    s.prop('HC-PRP-021', 1420, 893, z=-6, scale=.8)
    s.who('YUN', YUN, 1240, 1, 'squat', V['YUN'])
    s.who('HOK', HOK, 620, 1, 'stand', V['HOK'])
    s.place('January 29. Four days earlier', y=150)
    s.shot('AT', at=(1000, 650, 1.25), cam=PUSH, lines=[('HOK', 'There are drums on the river. The whole army is running. And you are washing up.', dict(wait=1.6))], do=[(0, 'YUN', 'gesture', 'HC-MOT-162'), (0, 'HOK', 'look', 'YUN'), (0, 'HOK', 'emo', 'HC-MOT-058')], sfx=[(.3, POUR, -4), (.6, DRUM, 2)], post=.3)
    s.talk(('YUN', 'Two more.', dict(tone='quiet', do=[(0, 'YUN', 'face', -1)])),
           ('HOK', 'You are out of your mind. Whose house is this? Do you know anybody here?', dict(emo='angry')),
           ('YUN', 'No. That is why I have to wash up.', dict(emo='firm', post=.8)), wide=None)
    s.tell('His name was Yun. He was a scout, and he was twenty-one. The Mongols had conquered his own country first, up in the mountains. Then they had given him a helmet.', 'MS', on='YUN', cam=PUSH, do=[(0, 'YUN', 'gesture', 'HC-MOT-162')], sfx=[(1., WASH, -4), (5., WASH, -6)], post=.8)
    s.amb(DRUM, -4).amb(CROWD, -10)
    s.music(TENSE, -7, fade_in=1.)
    return s.cut('rewind')


def s4():
    s = home('S4', 'That seat is taken', tray=dict(up=(4,), com=(0,) * 5))
    s.who('YUN', YUN, 1230, -1, 'stand', V['YUN'])
    s.who('HOK', HOK, 660, 1, 'cold', V['HOK'])
    s.crowd(RIDERS, 3, 330, 560, 876, 892, ['HC-MOT-009'], faces=1, seed=7, s0=.94, s1=1., dim=.25)
    s.place('January 28. One night before', y=150)
    s.tell('It was cold, and they had burned everything that was not nailed down. There was one thing left. An old wooden crate.', 'AT', at=(900, 650, 1.25), cam=PUSH, do=[(3.6, 'HOK', 'look', (SEAT, 860)), (4.6, 'YUN', 'look', 'HOK')], sfx=[(.6, 'HC-SFX-157', -4)], post=.3)
    s.talk(('HOK', 'Move over. Wood is wood.', dict(emo='tired')),
           ('YUN', 'That seat is taken.', dict(emo='firm')),
           ('HOK', 'I do not see anybody.', dict(emo='doubt')),
           ('YUN', 'No. He is late.', dict(tone='quiet', emo='sad', post=1.)), wide=None, every=9)
    s.tell('Then Yun took his own spear, broke it across his knee, and put it on the fire.', 'MS', on='YUN', do=[(.2, 'YUN', 'face', 1), (.4, 'YUN', 'move', 1330, dict(dur=1.4))], sfx=[(3.1, FIRE, 4)], post=.4)
    s.talk(('HOK', 'And what will you fight with now?', dict(emo='surprised')), ('YUN', 'I was not going to.', dict(emo='smile', do=[(0, 'YUN', 'face', -1)], post=1.2)), wide=None)
    s.amb(FIRE, -4).amb('HC-SFX-002', -5)
    return s


def s5():
    s = street('S5', 'One radish', 'cq_ngay_gio', troi='chieu', guoc=False, suong=.3)
    s.who('HOK', HOK, 740, 1, 'tired', V['HOK'])
    s.who('YUN', YUN, 1030, -1, 'squat', V['YUN'])
    s.prop('HC-PRP-022', 890, 912, z=14, scale=.62)
    s.prop('HC-PRP-021', 1390, 896, z=-6, scale=.8)
    s.prop('HC-PRP-056', 560, 916, z=14, scale=.62, long_='dung', up=(4,), com=(0,) * 5, dua=0, hoi=False)
    s.crowd(RIDERS, 5, 1300, 1800, 868, 896, ['HC-MOT-009', 'HC-MOT-007'], faces=-1, seed=11, s0=.9, s1=1., dim=.15)
    s.place('January 26')
    s.tell('An army needs to eat. This city had been emptied down to the last grain. When you looked into the rice jars, they hummed.', 'WS', on=['HOK', 'YUN'], cam=SLIDE, sfx=[(4.5, 'HC-SFX-028', -4)], post=.3)
    s.talk(('HOK', 'Six days. I have found one radish. Somebody had already stepped on it.', dict(emo='tired')),
           ('YUN', 'I found leaves. There is enough soup for four of us.', dict(emo='calm')),
           ('HOK', 'That is not soup. That is hot water with opinions.', dict(emo='tired', post=.5)),
           ('HOK', 'That is five bowls. Why is that one empty?', dict(emo='doubt')),
           ('YUN', 'It is not ours.', dict(tone='quiet')),
           ('HOK', 'Then whose? There is nobody left in this town but ghosts.', dict(emo='worried', post=.5)),
           ('YUN', 'Then he will not be hungry. But it is still his.', dict(tone='quiet', emo='sad', post=1.2)), wide=None, every=9)
    s.amb(FLY, -5).amb(EMPTY, -4)
    return s.cut('rewind')


def s6():
    s = home('S6', 'Four words', tray=dict(up=(4,), com=(0,) * 5))
    s.prop('HC-PRP-127', SEAT, 836, z=3, scale=.8, the='ngoi', flip=True)
    s.who('YUN', YUN, 1250, -1, 'kneel', V['YUN'])
    s.who('HOK', HOK, 580, 1, 'sit_floor', V['HOK'])
    s.place('January 24', y=150)
    s.tell('On the fifth day the cat came home. It walked in through the window, past the whole army, and sat down on the crate.', 'AT', at=(980, 670, 1.35), cam=PUSH, sfx=[(1.5, EMPTY, -2)], do=[(1., 'YUN', 'look', (SEAT, 800)), (1.5, 'YUN', 'emo', 'HC-MOT-052')], post=.3)
    s.shot('MCU', on='YUN', lines=[('YUN', 'So this is his place. You are waiting for him too.', dict(tone='quiet', wait=.4)), ('YUN', "I'm. Home. For. Supper.", dict(tone='quiet', wait=.9, say="I'm... home... for... supper."))], do=[(0, 'YUN', 'look', (SEAT, 800)), ('L1', 'YUN', 'emo', 'HC-MOT-054')], post=.8)
    s.talk(('HOK', 'There. That. You have been muttering that for a week. What language is it?', dict(emo='doubt')),
           ('YUN', 'Theirs.', dict(tone='quiet')),
           ('HOK', 'And what does it mean?'),
           ('YUN', 'I do not know. I only know how it sounds.', dict(emo='worried', post=.8)), wide=None, every=9)
    s.tell('He had four words of a language he did not speak. He carried them the way you carry eggs.', 'CU', on='YUN', do=[(0, 'YUN', 'look', (SEAT, 800))], post=1.2)
    s.amb(BUGS, -5).amb(FIRE, -8)
    s.music(SUPPER, -5, t0='S1', fade_in=1.5)
    return s.cut('rewind')


def s7():
    s = home('S7', 'The board under the tray', tray=dict(up=(4,), com=(0,) * 5))
    s.who('YUN', YUN, 1230, -1, 'stand', V['YUN'])
    s.who('CLERK', CLERK, 670, 1, 'stand', V['CLERK'], hold={'f': ('HC-PRP-062', dict(chi='bang'))})
    s.place('January 23', y=150)
    s.tell('Under the tray there was a board, with writing on it. Yun could not read. The army had a clerk who could.', 'AT', at=(930, 650, 1.3), cam=PUSH, do=[(3., 'CLERK', 'gesture', 'HC-MOT-236')], post=.2)
    s.talk(('CLERK', '"Eat first. Then come and find us. We have gone down the river, by boat. Mother."', dict(emo='tired', do=[(0, 'CLERK', 'look', (830, 760))], post=.5)),
           ('YUN', 'Who is it for?', dict(emo='worried')),
           ('CLERK', 'Her son. Who did you think? You?', dict(emo='doubt', hear='sad', post=1.1)),
           ('YUN', 'If I say some words to you, in their language, can you tell me what they mean?', dict(emo='worried')),
           ('CLERK', 'I read their letters. I do not talk to them.', dict(emo='tired', do=[('L0e', 'CLERK', 'move', 380)], post=.9)), wide=None, every=9)
    s.hush('CU', 'YUN', 2.6, emo='sad', do=[(0, 'YUN', 'look', (860, 860))])
    s.amb(FIRE, -5).amb(BUGS, -8)
    return s


def s8():
    s = yard('S8', 'Three fish', 'ww1_binh_minh', troi='sang')
    s.who('YUN', YUN, 700, 1, 'stand', V['YUN'], hold={'n': SCARF})
    s.d['cast']['YUN']['hold'] = {}
    s.prop('HC-PRP-057', 1010, 560, z=-8, scale=1.5, held=False, gio=.8)
    s.place('January 21. In the morning')
    s.tell('On his first morning in that house, he walked out into the yard. There was one cloth left on the line.', 'WS', on='YUN', at=(860, 610, 1.1), cam=PUSH, do=[(1., 'YUN', 'move', 830, dict(dur=3.))], post=.8)
    s.shot('AT', at=(1010, 620, 2.2), dur=2.6)
    s.shot('MCU', on='YUN', lines=[('KE', 'He knew that cloth. He had a piece of it inside his shirt.', dict(wait=1.2))], do=[(0, 'YUN', 'emo', 'HC-MOT-059'), (.6, 'YUN', 'gesture', 'HC-MOT-206'), ('L0e', 'YUN', 'hold', {'n': SCARF}), ('L0e+.2', 'YUN', 'look', (900, 860))], post=1.)
    s.shot('MS', on='YUN', lines=[('YUN', 'This house. It is this house.', dict(tone='quiet', wait=.5)), ('YUN', 'I ate it. I ate his supper.', dict(tone='sad', wait=.7))], do=[(0, 'YUN', 'hold', {'n': SCARF}), ('L1', 'YUN', 'base', 'HC-MOT-008'), ('L1', 'YUN', 'emo', 'HC-MOT-055')], sfx=[('L1', CLOTH, -2)], post=2.)
    s.music(QUIET, -2, t0='S2', fade_in=1.)
    return s.cut('rewind')


def s9():
    s = home('S9', 'Salty')
    s.prop('HC-PRP-056', TRAY, 912, z=12, scale=.8, t1='S2', long_='day', up=(4,), com=(1, 1, 1, 1, 0), dua=5, hoi=False)
    s.prop('HC-PRP-056', TRAY, 912, z=12, scale=.8, t0='S2', long_='dung', up=(4,), com=(.3, .6, .4, 1, 0), dua=4, hoi=False)
    s.who('YUN', YUN, 330, 1, 'stand', V['YUN'])
    s.place('January 20. The first night', y=150)
    s.tell(['The first night, he came in out of the dark, looking for a floor to sleep on.', 'He stepped on the doorsill, which is rude. So he went back out, and came in again.'], 'AT', at=(620, 640, 1.2), cam=SLIDE, sfx=[(.3, DOOR, -4)],
           do=[(.4, 'YUN', 'move', 480, dict(gait='HC-MOT-023')), (4.6, 'YUN', 'gesture', 'HC-MOT-044'), (6.4, 'YUN', 'move', 360, dict(dur=1.)), (8., 'YUN', 'move', 640, dict(gait='HC-MOT-023'))], post=.3)
    s.shot('MS', on='YUN', lines=[('KE', 'Under the basket was rice, and pickles, and fish cooked in salt and caramel. Five bowls. The fifth one was turned over, and tilted.', dict(wait=.5))], do=[(0, 'YUN', 'emo', 'HC-MOT-059'), (.5, 'YUN', 'base', 'HC-MOT-008')], sfx=[(1., 'HC-SFX-018', -40)], post=.3)
    s.shot('MS', on='YUN', dur=7.6, do=[(0, 'YUN', 'gesture', 'HC-MOT-079')], sfx=[(.3, BOWLS, 2)])
    s.shot('CU', on='YUN', lines=[('YUN', 'Salty.', dict(tone='quiet', wait=.8)), ('YUN', 'Just like hers.', dict(tone='sad', wait=.6))], do=[(0, 'YUN', 'emo', 'HC-MOT-055'), (0, 'YUN', 'look', (860, 860))], post=1.8)
    s.tell('He did not touch the fifth bowl.', 'AT', at=(930, 760, 1.9), post=1.)
    s.music(SUPPER, -2, t0='S2', fade_in=1.5)
    s.amb('HC-SFX-179', -5)
    return s


def s10():
    s = street('S10', 'Who sweeps?', 'cq_som_mai', guoc=True, suong=1.3)
    s.who('HOK', HOK, 1060, -1, 'stand', V['HOK'])
    s.who('YUN', YUN, 790, 1, 'stand', V['YUN'])
    s.prop('HC-PRP-124', 1330, 900, z=-6, scale=.8, flip=True)
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.place('The same day. Morning')
    s.tell('That was the day the army marched in. No dogs. No chickens. Every door was closed, and not one of them was locked.', 'WS', on=['YUN', 'HOK'], cam=PUSH, sfx=[(.4, HOOF, -2)], post=.3)
    s.talk(('HOK', 'I would rather they were standing here with sticks.', dict(emo='worried')),
           ('YUN', 'They swept the street before they left. Look.', dict(emo='surprised', do=[('L0', 'YUN', 'look', (1200, 930))])),
           ('HOK', 'Who sweeps up for an invasion?', dict(emo='doubt', post=.8)),
           ('YUN', 'Someone who is coming back.', dict(tone='quiet', post=1.1)), wide=None, every=9)
    s.amb(EMPTY, -1)
    return s.cut('mist')


def s11():
    s = Sc('S11', 'The last boat', 'HC-BG-034', 'ww1_binh_minh', 'outdoor')
    s.who('TAM', TAM, 1130, -1, 'stand', V['TAM'])
    s.who('TEO', TEO, 1290, -1, 'stand', V['TEO'], emo='tears')
    s.who('LAM', LAM, 260, 1, 'stand', V['LAM'])
    s.prop('HC-PRP-132', 1640, 905, z=-6, scale=.9)
    s.crowd(FOLK, 7, 1380, 1850, 866, 892, ['HC-MOT-010', 'HC-MOT-011'], faces=1, seed=19, s0=.9, s1=1., dim=.15)
    s.place('January 19. Before dawn')
    s.tell('And this was the day everybody left it. A whole city, in boats. Mrs. Lam was the last one on the bank, and her hands smelled of fish.', 'WS', on=['LAM', 'TAM'], at=(960, 610, 1.05), cam=SLIDE, do=[(1., 'LAM', 'move', 850, dict(dur=5.2))], sfx=[(.4, STREAM, -4)], post=.2)
    s.talk(('TAM', 'Mother! What were you doing in there?', dict(emo='worried')),
           ('LAM', 'Putting the lid on.', dict(emo='calm')),
           ('TAM', 'The order was, not one grain of rice for the enemy.', dict(emo='firm')),
           ('LAM', 'I did not leave it for the enemy.', dict(emo='firm', hear='sad', post=1.2)), wide='MS', every=9)
    s.amb(STREAM, -2).amb(CROWD, -7)
    return s


def s12():
    s = home('S12', 'Pass me the lid', seat=True)
    s.prop('HC-PRP-056', TRAY, 912, z=12, scale=.8, long_='dung', up=(4,), com=(1, 1, 1, 1, 0), dua=5, hoi=True)
    s.who('LAM', LAM, 1270, 1, 'stand', V['LAM'])
    s.who('TAM', TAM, 670, 1, 'stand', V['TAM'])
    s.vfx('HC-VFX-011', 1530, 700, z=20)
    s.place('January 18. The night before', y=150)
    s.tell(['She cooked in the dark, with the windows covered. Then she laid the table, as if everyone was coming.', 'One bowl for herself. One for Tam. One for the boy. One for her husband, who was dead, but particular.', 'And one for Minh. She turned it over and tilted it, the way he always left it.'], 'AT', at=(1060, 650, 1.25), cam=PUSH, sfx=[(.5, BOIL, -2), (6., WASH, -5), (9., WASH, -6)],
           do=[(4., 'LAM', 'face', -1), (4.2, 'LAM', 'look', (900, 860))], post=.3)
    s.talk(('TAM', 'Mother. Last night I held a lamp up to every man who came back. That was all of them.', dict(tone='quiet', emo='sad')),
           ('LAM', 'Then he will come after all of them. He was always slow.', dict(emo='firm')),
           ('TAM', 'But what if', dict(tone='quiet', emo='tears', wait=.4, post=.1)),
           ('LAM', 'Pass me the lid.', dict(emo='firm', do=[('L0e+.2', 'LAM', 'emo', 'HC-MOT-054')], post=1.6)), wide=None, every=9)
    s.amb(FIRE, -5).amb(BUGS, -9)
    s.music(SUPPER, -6, fade_in=1.5)
    return s


def s13():
    s = yard('S13', 'Somebody has to stay', 'med_lang_chieu', vai=4)
    s.who('LAM', LAM, 820, 1, 'stand', V['LAM'])
    s.who('TEO', TEO, 1080, 1, 'stand', V['TEO'])
    s.who('CALLER', CALLER, 330, 1, 'stick', V['CALLER'])
    s.prop('HC-PRP-127', 1420, 760, z=3, scale=.8, the='ngoi', flip=True)
    s.place('The same day. Sunset')
    s.shot('WS', on=['CALLER', 'TEO'], cam=PUSH, lines=[('CALLER', 'Everybody out by morning! Leave no rice! Leave no salt! Take your children!', dict(wait=.8))], sfx=[(.2, 'HC-SFX-078', -6)], do=[(0, 'CALLER', 'emo', 'HC-MOT-063'), ('L0e', 'CALLER', 'move', 40)], post=.2)
    s.shot('MS', on='TEO', dx=80, lines=[('TEO', 'Stripe! Come down! The enemy will eat you!', dict(wait=.4))], do=[(0, 'TEO', 'emo', 'HC-MOT-055'), (0, 'TEO', 'look', (1420, 720))], sfx=[(.2, EMPTY, -4)], post=.4)
    s.talk(('LAM', 'Leave the cat. Somebody has to look after the house.', dict(emo='tired')),
           ('TEO', 'And who will look after the cat?', dict(emo='worried', do=[(0, 'TEO', 'face', -1)], post=.8)),
           ('LAM', 'He is a cat. He thinks he looks after us.', dict(emo='tender', post=1.)), wide=None)
    s.amb(KNOCK, -9).amb(CROWD, -8)
    return s.cut('rewind')


def s14():
    s = street('S14', 'Every face', 'ww1_lan_dem', troi='dem', guoc=False, suong=.6)
    s.who('TAM', TAM, 800, 1, 'stand', V['TAM'], hold=LAMP)
    s.who('MAN', MINH, 1080, -1, 'tired', V['MAN'])
    s.who('LAM', LAM, 330, 1, 'stand', V['LAM'])
    s.d['cast']['MAN']['chr'] = 'HC-CHR-021'
    s.crowd(['HC-CHR-066', 'HC-CHR-021', 'HC-CHR-049'], 9, 1180, 1850, 868, 900, ['HC-MOT-001', 'HC-MOT-010'], faces=-1, seed=23, s0=.92, s1=1., dim=.1, emo='HC-MOT-060', gap=(1000, 1170))
    s.place('January 17. Late at night')
    s.tell(['That was the night the army of Vietnam came back through the gate. It had lost.', 'Tam stood there with a lamp, and lifted it to every face, and said sorry every time.'], 'WS', on=['LAM', 'MAN'], at=(960, 600, 1.05), cam=PUSH, sfx=[(.4, 'HC-SFX-011', -3)], post=.3)
    s.talk(('TAM', 'Sorry. Have you seen Minh? He wears a blue scarf on his wrist.', dict(emo='worried')),
           ('MAN', 'There were a lot of us, miss. Tonight we all look the same.', dict(emo='tired')),
           ('TAM', 'It has three fish on it.', dict(emo='worried', hear='sad', post=1.2)),
           ('MAN', 'Go home, miss. Wait for him at home.', dict(tone='quiet', emo='sad', hear='tears', post=1.8)), wide=None, every=9)
    s.tell('Mrs. Lam stood by the wall. She did not ask anybody anything. She counted.', 'MCU', on='LAM', do=[(0, 'LAM', 'look', (1200, 640)), (0, 'LAM', 'emo', 'HC-MOT-054')], post=1.)
    s.amb('HC-SFX-035', -5).amb(STEPS, -6)
    s.music(SAD, -5, fade_in=2.)
    return s.cut('rewind')


def s15():
    s = reeds('S15', 'Only water')
    s.who('YUN', YUN, 620, 1, 'stand', V['YUN'])
    s.who('MINH', MINH, 1080, -1, 'lean', V['MINH'], hidden=True)
    s.place('January 17. Afternoon')
    s.tell('A few hours earlier, the battle was over, and Yun was lost in the reeds. Then he heard someone breathing. It was not him.', 'WS', on='YUN', at=(860, 610, 1.1), cam=PUSH, do=[(1., 'YUN', 'move', 780, dict(gait='HC-MOT-023')), (6., 'YUN', 'gesture', 'HC-MOT-048')], sfx=[(5., BREATH, 0)], post=.8)
    s.shot('MCU', on='YUN', lines=[('YUN', 'I have nothing. Only water.', dict(tone='quiet', wait=.4)), ('YUN', 'Drink. Do not look at the armour. They made me wear it.', dict(tone='quiet', wait=.5))], do=[(0, 'YUN', 'base', 'HC-MOT-008'), (0, 'YUN', 'look', (1040, 900)), (0, 'YUN', 'emo', 'HC-MOT-056'), ('L1', 'YUN', 'emo', 'HC-MOT-062')], sfx=[('L0e', POUR, -4)], post=1.)
    s.tell('There was a man lying there, from the other side. Yun could have walked on. Nobody was looking.', 'AT', at=(900, 760, 1.6), cam=PULL, post=1.2)
    s.music(TENSE, -6, fade_in=1.)
    return s


def s16():
    s = Sc('S16', 'Too much salt', 'HC-BG-036', 'ww1_binh_minh', 'outdoor', bg_opts=dict(troi='chieu'))
    s.who('MINH', MINH, 830, 1, 'stand', V['MINH'], hold={'n': SCARF})
    s.who('PAL', 'HC-CHR-021', 1110, -1, 'stand', V['PAL'])
    s.crowd(['HC-CHR-066', 'HC-CHR-049'], 5, 1250, 1750, 868, 898, ['HC-MOT-010', 'HC-MOT-009'], faces=-1, seed=8, s0=.9, s1=1., dim=.15)
    s.place('January 17. Sunrise')
    s.tell('And that same morning, before the battle, there was a young man by the river who could not stop talking about fish.', 'WS', on=['MINH', 'PAL'], cam=PUSH, post=.2)
    s.talk(('MINH', 'You have no idea how much salt she puts in it. The cat has to go and lie down.', dict(emo='smile', hear='smile')),
           ('MINH', 'My mother sells cloth. But she cooks like a woman who sells salt.', dict(emo='smile', tone='laugh')),
           ('PAL', 'You are hungry.', dict(emo='smile')),
           ('MINH', 'I am starving. And the morning I left, I did not even eat it. What an idiot.', dict(emo='fading_smile', post=.6)),
           ('PAL', 'What was the hurry?', dict(emo='calm')),
           ('MINH', 'I wanted to be brave before I changed my mind.', dict(emo='fading_smile', post=.6)),
           ('PAL', 'So eat it when you get home.', dict(emo='calm')),
           ('MINH', 'I will eat the bowl.', dict(emo='smile', post=1.2)), wide=None, every=9)
    s.amb(BIRDS, -4).amb(FIRE, -8)
    s.music(HEARTH, -5, fade_in=1.5)
    return s.cut('rewind')


def s17():
    s = Sc('S17', 'I have eaten', 'HC-BG-045', 'ww2_pho_mua', 'outdoor', bg_opts=dict(troi='bao', nguoi=False))
    s.who('YOUNG', MARKET, 960, 1, 'stand', V['YUN'])
    s.who('HOK', HOK, 1230, -1, 'stand', V['HOK'])
    s.who('MA', MARKET, 330, 1, 'stand', V['MA'])
    s.crowd(RIDERS, 5, 1350, 1800, 868, 895, ['HC-MOT-010'], faces=1, seed=4, s0=.92, s1=1., dim=.15)
    s.vfx('HC-VFX-004', 0, 0, screen=True, z=70)
    s.place('Four months earlier. The mountains of Dali')
    s.tell('Far to the north-west, there was another mother, and another breakfast. The soldiers came for Yun in the rain. She ran after them with hot rice, wrapped in a leaf.', 'WS', on=['MA', 'HOK'], at=(860, 600, 1.05), cam=SLIDE, do=[(2., 'MA', 'move', 640, dict(gait='HC-MOT-021')), (2.5, 'YOUNG', 'face', -1)], post=.3)
    s.shot('MS', on=['MA', 'YOUNG'], lines=[('MA', 'Yun! Eat something! Yun!', dict(wait=.5))], do=[(0, 'MA', 'emo', 'HC-MOT-055'), (0, 'MA', 'gesture', 'HC-MOT-028'), (0, 'YOUNG', 'look', 'MA')], sfx=[('L0e', 'HC-SFX-086', -4)], post=.6)
    s.shot('CU', on='YOUNG', lines=[('YOUNG', 'Go home, Mother! I have eaten! I have already eaten!', dict(wait=.3))], do=[(0, 'YOUNG', 'look', 'MA'), (0, 'YOUNG', 'emo', 'HC-MOT-055')], post=.9)
    s.shot('MCU', on='HOK', lines=[('HOK', 'Do not look back, son. It makes the feet heavy.', dict(tone='quiet', wait=.5))], do=[(0, 'HOK', 'look', 'YOUNG'), (0, 'HOK', 'emo', 'HC-MOT-054')], post=1.4)
    s.amb(RAIN, 0)
    s.music(SAD, -4, fade_in=1.5)
    return s.cut('rewind')


def s18():
    s = yard('S18', 'The little fat one', 'ww1_binh_minh', troi='sang')
    s.who('TAM', TAM, 850, 1, 'stand', V['TAM'], hold={'n': SCARF})
    s.who('MINH', MINH, 1110, -1, 'stand', V['MINH'])
    s.who('TEO', TEO, 1300, -1, 'stand', V['TEO'])
    s.place('Early January. The day Minh left')
    s.talk(('TAM', 'Three fish. The big one is you. The middle one is me.', dict(emo='tender')),
           ('MINH', 'And the little one with the belly is Teo.', dict(emo='smile', hear='smile')),
           ('TEO', 'I do not have a belly. I have a lunch.', dict(to='MINH', emo='firm', post=.7)),
           ('MINH', 'Ow. Tam, that is tight.', dict(to='TAM', emo='surprised')),
           ('TAM', 'If you lose it, do not come home.', dict(to='MINH', emo='firm', do=[('L0e', 'TAM', 'emo', 'HC-MOT-054')])),
           ('MINH', 'Why is everybody telling me not to come home today?', dict(to='TAM', emo='fading_smile', post=1.4)), wide='FS', every=9)
    s.tell('Behind the house, somebody was sweeping. Very hard.', 'WS', on=['TAM', 'TEO'], sfx=[(.2, BROOM, 5)], do=[(0, 'MINH', 'look', (1500, 640))], post=.9)
    s.amb(BROOM, 0)
    s.music(HEARTH, -6, fade_in=1.5)
    return s


def s19():
    s = home('S19', 'Sit down and eat', 'cq_som_mai')
    s.prop('HC-PRP-056', TRAY, 912, z=12, scale=.8, long_='dung', com=(1, 1, 1, 1, 1), dua=5, hoi=True)
    s.who('LAM', LAM, 640, 1, 'stand', V['LAM'])
    s.who('MINH', MINH, 1180, -1, 'stand', V['MINH'])
    s.place('The same morning. One hour before', y=150)
    s.tell('This is as far back as we need to go. One table. Five bowls. Breakfast.', 'AT', at=(900, 650, 1.3), cam=PUSH, post=.4)
    s.talk(('LAM', 'Sit down and eat! I have been up half the night!', dict(emo='angry')),
           ('MINH', 'I will eat on the road, Mother. I am late.', dict(emo='smile')),
           ('LAM', 'You will eat here! At the table!', dict(emo='angry', do=[('L0', 'LAM', 'gesture', 'HC-MOT-050')], post=.1)), wide=None, every=9)
    s.shot('MS', on=['LAM', 'MINH'], at=None, lines=[('MINH', 'Mother, let go', dict(wait=.2))], do=[('L0', 'MINH', 'gesture', 'HC-MOT-205')], sfx=[('L0e', WASH, 8), ('L0e+.3', WASH, 4)], post=1.4)
    s.shot('CU', on='LAM', lines=[('LAM', "Then go! Go on! If you will not eat in this house, do not come back to it!", dict(wait=.2))], do=[(0, 'LAM', 'look', 'MINH'), (0, 'LAM', 'emo', 'HC-MOT-058'), ('L0e+.6', 'LAM', 'emo', 'HC-MOT-059')], post=2.6)
    s.shot('MCU', on='MINH', lines=[('MINH', "I'm off, then, Mother.", dict(tone='quiet', wait=.8))], do=[(0, 'MINH', 'look', 'LAM'), (0, 'MINH', 'emo', 'HC-MOT-053'), ('L0e+.3', 'MINH', 'gesture', 'HC-MOT-044')], post=1.9)
    return s


def s20():
    s = home('S20', 'When he is hungry', 'cq_som_mai')
    s.prop('HC-PRP-056', TRAY, 912, z=12, scale=.8, long_='dung', com=(1, 1, 1, .4, 1), dua=5, hoi=False)
    s.who('LAM', LAM, 660, 1, 'kneel', V['LAM'])
    s.who('TEO', TEO, 1210, -1, 'stand', V['TEO'])
    s.tell('She did not go to the gate. She picked up the fish, piece by piece, and put it back in his bowl.', 'AT', at=(900, 670, 1.35), cam=PUSH, do=[(0, 'LAM', 'look', (860, 870)), (0, 'LAM', 'emo', 'HC-MOT-054')], sfx=[(1.5, BOWLS, -6)], post=.8)
    s.talk(('TEO', 'Is Dad coming back?', dict(emo='worried', tone='quiet')),
           ('LAM', 'Of course he is. When he is hungry, he comes home.', dict(tone='quiet', emo='tears', post=1.8)), wide=None)
    s.tell('So that is what the supper was. It was an apology. Now we can go forwards.', 'AT', at=(930, 740, 1.6), cam=PUSH, post=1.2)
    s.amb(DRUM, -12)
    s.music(SUPPER, -4, t0='S1', fade_in=2.)
    return s.cut('ripple')


def s21():
    s = reeds('S21', 'A good accent', 'med_lang_chieu')
    s.who('YUN', YUN, 780, 1, 'kneel', V['YUN'])
    s.who('MINH', MINH, 1080, -1, 'sit_floor', V['MINH'], hold={'n': SCARF})
    s.tell('January 17. The reeds. Here is the man Yun gave his water to.', 'WS', on=['YUN', 'MINH'], at=(940, 640, 1.2), cam=PUSH, post=1.)
    s.shot('MCU', on='MINH', lines=[('MINH', 'My mother. The dye house, by the big gate. Tell her', dict(tone='quiet', wait=.8)), ('MINH', 'You do not understand a word of this, do you?', dict(tone='quiet', wait=.6))], do=[(0, 'MINH', 'look', 'YUN'), (0, 'MINH', 'emo', 'HC-MOT-060'), ('L1', 'MINH', 'emo', 'HC-MOT-052')], post=.8)
    s.shot('CU', on='YUN', lines=[('KE', 'He did not. So Minh made it short.', dict(wait=.3))], do=[(0, 'YUN', 'look', 'MINH'), (0, 'YUN', 'emo', 'HC-MOT-056')], post=.5)
    s.shot('MS', on=['YUN', 'MINH'], lines=[('MINH', "I'm home for supper.", dict(tone='quiet', wait=.6)), ('YUN', "I'm. Home.", dict(tone='quiet', wait=.8, say="I'm... home...")), ('MINH', 'For supper.', dict(tone='quiet', wait=.4)), ('YUN', 'For. Supper.', dict(tone='quiet', wait=.6, say='For... supper.'))],
           do=[(0, 'YUN', 'look', 'MINH'), (0, 'MINH', 'look', 'YUN')], post=.8)
    s.shot('CU', on='MINH', lines=[('MINH', 'Yes. That is it.', dict(tone='quiet', wait=.7)), ('MINH', 'You have a good accent.', dict(tone='quiet', wait=.8))], do=[(0, 'MINH', 'look', 'YUN'), (0, 'MINH', 'emo', 'HC-MOT-238')], post=2.)
    s.shot('MS', on='YUN', dur=5., do=[(0, 'YUN', 'hold', {'n': SCARF}), (0, 'MINH', 'drop', 'n'), (0, 'YUN', 'look', (860, 900)), (0, 'YUN', 'emo', 'HC-MOT-055')], sfx=[(.2, 'HC-SFX-061', -6)], dx=-60)
    s.music(SUPPER, -1, t0='S3', fade_in=1.5)
    return s.cut('breath')


def s22():
    s = home('S22', 'The price of a supper', tray=DONE)
    s.prop('HC-PRP-057', SEAT, 832, z=4, scale=1.1, held=False, mo=0, t0='S1')
    s.who('YUN', YUN, 1210, -1, 'stand', V['YUN'], hold={'n': SCARF})
    s.who('HOK', HOK, 560, 1, 'stand', V['HOK'])
    s.place('January 29. The last night', y=150)
    s.tell('So, on the last night, he washed five bowls, and set them down tilted, the way he had found the fifth one.', 'AT', at=(960, 660, 1.3), cam=PUSH, sfx=[(1., WASH, -4), (3., WASH, -6)], do=[(0, 'YUN', 'look', (900, 860))], post=.5)
    s.tell(['He folded the scarf, as small as it would go. He took off the armour, which was not his.', 'And he took off his coat, which was, and left it on the porch. To pay for the supper.'], 'AT', at=(1080, 680, 1.5), do=[(0, 'YUN', 'drop', 'n'), (.4, 'YUN', 'gesture', 'HC-MOT-044')], post=.6)
    s.shot('CU', on='YUN', lines=[('YUN', "I'm home for supper.", dict(tone='quiet', wait=1.))], do=[(0, 'YUN', 'look', (SEAT, 800)), (0, 'YUN', 'emo', 'HC-MOT-062')], post=1.8)
    s.shot('MCU', on='HOK', lines=[('HOK', 'Come on, son. Let us go and find our own.', dict(tone='quiet', wait=.8))], do=[(0, 'HOK', 'look', 'YUN'), (0, 'HOK', 'emo', 'HC-MOT-062')], sfx=[('L0e+.4', DOOR, -6)], post=1.4)
    s.amb(DRUM, -6)
    s.music(SUPPER, -4, fade_in=1.5)
    return s.cut('door')


def s23():
    s = home('S23', 'The whole pot', 'med_lang_chieu', DONE)
    s.prop('HC-PRP-057', SEAT, 832, z=4, scale=1.1, held=False, mo=0, t1='S1')
    s.who('LAM', LAM, 1230, -1, 'stand', V['LAM'])
    s.who('TAM', TAM, 610, 1, 'stand', V['TAM'])
    s.who('TEO', TEO, 360, 1, 'stand', V['TEO'], hidden=True)
    s.place('February 2', y=150)
    s.shot('AT', at=(1000, 660, 1.4), cam=PUSH, dur=4.4, do=[(.4, 'LAM', 'look', (SEAT, 820)), (2.6, 'LAM', 'gesture', 'HC-MOT-029')])
    s.shot('MCU', on='LAM', dur=4., do=[(0, 'LAM', 'hold', {'n': SCARF}), (0, 'LAM', 'look', (1150, 880)), (.8, 'LAM', 'emo', 'HC-MOT-059'), (2.4, 'LAM', 'emo', 'HC-MOT-055')], sfx=[(.2, CLOTH, 0)])
    s.shot('MCU', on='TAM', lines=[('TAM', 'Mother?', dict(tone='quiet', wait=.8))], do=[(0, 'TAM', 'look', 'LAM'), (0, 'TAM', 'emo', 'HC-MOT-057'), ('L0e+.8', 'TAM', 'gesture', 'HC-MOT-201'), ('L0e+1.2', 'TAM', 'emo', 'HC-MOT-055')], post=2.4)
    s.shot('CU', on='LAM', lines=[('LAM', 'He ate it.', dict(tone='quiet', wait=.8)), ('LAM', 'The whole pot. All the fish. He ate it, Tam.', dict(tone='sad', wait=.8)), ('LAM', 'He is not angry with me.', dict(tone='quiet', wait=1.))], do=[(0, 'LAM', 'look', (900, 860)), ('L2', 'LAM', 'emo', 'HC-MOT-238')], post=2.4)
    s.shot('MS', on=['TEO', 'TAM'], lines=[('TEO', 'Grandma? There is a big suit of armour on the porch. And an old coat. Somebody has mended it with pink thread.', dict(wait=.6))], do=[(0, 'TEO', 'show'), (0, 'TEO', 'look', 'LAM')], post=.5)
    s.hush('CU', 'LAM', 3.2, emo='doubt', do=[(0, 'LAM', 'look', (420, 760))])
    s.amb('HC-SFX-179', -4)
    return s


def s24():
    s = yard('S24', 'Pink thread, blue thread', 'ww1_lan_dem', troi='dem', vai=2)
    s.who('LAM', LAM, 1000, -1, 'sit_floor', V['LAM'], hold={'f': ('HC-PRP-012', dict(ao='cam'))})
    s.who('TAM', TAM, 700, 1, 'stand', V['TAM'])
    s.prop('HC-WPN-092', 1440, z=-8, scale=.8)
    s.place("February 4. New Year's Eve")
    s.tell('Some other mother had sewn that coat, in thick pink thread. Mrs. Lam finished the seam. She used blue.', 'FS', on=['TAM', 'LAM'], cam=PUSH, sfx=[(1., NEEDLE, 0), (4., NEEDLE, -2)], do=[(0, 'LAM', 'look', (930, 860))], post=.3)
    s.talk(('TAM', 'That is an enemy coat. Why are you mending it?', dict(emo='worried')),
           ('LAM', 'It belongs to the one who did the washing-up.', dict(emo='calm', hear='surprised')),
           ('LAM', 'He has a mother too. She sews worse than I do.', dict(emo='smile', post=.6)),
           ('TAM', 'You do not know anything about him.', dict(emo='doubt')),
           ('LAM', 'He is thin. He grew too fast. He carries things on the left shoulder. And somebody loves him.', dict(emo='tender', do=[('L0', 'LAM', 'look', (930, 860))], post=.7)),
           ('LAM', 'And it is cold tonight. And he went home without it.', dict(tone='quiet', emo='sad', hear='tears', post=1.6)), wide=None, every=9)
    s.tell('She hung it by the gate, where a person could find it.', 'WS', on=['TAM', 'LAM'], post=1.)
    s.music(SUPPER, -4, fade_in=2.)
    return s.cut('cloth')


def s25():
    s = home('S25', 'Six bowls', 'cq_som_mai')
    s.prop('HC-PRP-056', TRAY, 912, z=12, scale=.8, long_='dung', com=(1, 1, 1, 1, 1), dua=5, hoi=True)
    s.prop('HC-PRP-075', 985, 922, z=14, scale=.46, goc=False, hoi=.8)
    s.prop('HC-PRP-127', SEAT, 836, z=3, scale=.8, the='nam')
    s.who('LAM', LAM, 610, 1, 'kneel', V['LAM'])
    s.who('TEO', TEO, 1230, -1, 'stand', V['TEO'])
    s.place('February 5. New Year', y=150)
    s.tell('The army was gone, and the streets were full again. In the dye house, there were six bowls.', 'AT', at=(920, 660, 1.3), cam=PUSH, sfx=[(.4, BOWLS, -4)], post=.2)
    s.talk(('TEO', 'Who is this one for?', dict(emo='doubt')),
           ('LAM', 'Somebody who was passing.', dict(emo='tender')),
           ('TEO', 'But he is not here. Can I have his fish?', dict(emo='smile')),
           ('LAM', 'No.', dict(emo='firm', post=.6)),
           ('LAM', 'He was here. He washed up, and then he left.', dict(emo='smile', post=1.4)), wide=None, every=9)
    s.amb(CROWD, -10).amb(BIRDS, -6)
    return s.cut('mist')


def s26():
    s = Sc('S26', 'Home', 'HC-BG-044', 'ww1_binh_minh', 'yard', bg_opts=dict(troi='chieu', niem=False, cho=False))
    s.who('YOUNG', MARKET, 420, 1, 'stand', V['YUN'])
    s.who('MA', MARKET, 1180, 1, 'stand', V['MA'])
    s.prop('HC-PRP-022', 1620, 900, z=-4, scale=.6)
    s.tell('And far to the north-west, in the spring, a thin young man with no coat came up a mountain road.', 'WS', at=(960, 600, 1.05), do=[(.3, 'YOUNG', 'move', 850, dict(gait='HC-MOT-020', dur=6.))], post=.5)
    s.shot('MCU', on='YOUNG', lines=[('YOUNG', "I'm home for supper.", dict(tone='quiet', wait=.8))], do=[(0, 'YOUNG', 'look', 'MA'), (0, 'YOUNG', 'emo', 'HC-MOT-238')], post=.8)
    s.hush('MCU', 'MA', 2.8, emo='tears', do=[(0, 'MA', 'face', -1), (0, 'MA', 'look', 'YOUNG')])
    s.shot('WS', at=(980, 590, 1.02), cam=PULL, lines=[('KE', 'He said it in a language she had never heard. She set the table anyway.', dict(wait=1.2))], do=[(.2, 'YOUNG', 'move', 1010), (1.8, 'YOUNG', 'gesture', 'HC-MOT-189'), (1.6, 'MA', 'gesture', 'HC-MOT-189')], dur=17., post=8.)
    s.text('THE END', 'E-6.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(BIRDS, -4).amb(WIND, -8)
    return s


def film():
    scenes = dress([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)], KIEU)
    return make('MED-02', 'The Supper She Left Behind', scenes, score=[dict(id=SUPPER, t0='S25', t1='S26e', gain=1, fade_in=2., fade_out=3.)],
                chapters=[('Somebody did the washing-up', 'S1'), ('Two more bowls', 'S3'), ('Four words', 'S6'), ('The first night', 'S9'), ('Pass me the lid', 'S12'), ('Only water', 'S15'), ('Sit down and eat', 'S19'), ('Going forwards', 'S21'), ('New Year', 'S24')])


THUMB = dict(scene='S9', at=26., text='THE ENEMY|ATE HERE', side='right', zoom=1.3, dx=-280, dy=60)

SEO = dict(
    title='The Enemy Broke Into Her House and Washed the Dishes (Vietnam, 1258)',
    alt_titles=['The Supper She Left Behind: A War Story Told Backwards', 'She Left Supper on the Table. An Enemy Soldier Ate It.'],
    description="""January 1258. The Mongol army marches into Thang Long, the capital of Vietnam, and finds it completely empty. The people have left in the night, with every grain of rice they could carry. Nine days later the army is hungry, sick, and gone.

When Mrs. Lam comes home to her dye house, she expects ashes. Instead she finds the supper she left on the table. Somebody has eaten it. Somebody has washed the bowls. And somebody has put them away in a way that only one person in her family ever did.

This animated historical short film is told backwards, one day at a time, until you know who did the washing-up, and why.

The background is real. The first Mongol invasion of Vietnam came down from Yunnan, through the conquered kingdom of Dali. The Tran court emptied the capital. The history of the Yuan dynasty says that the army stayed nine days and withdrew because of the heat, and the Vietnamese struck back on the river at the end of January 1258.

Mrs. Lam, Minh, Tam, Yun and the supper are invented. The battle itself is never shown.

Who would you set a sixth bowl for? Tell us in the comments.""",
    keywords=['mongol invasion of vietnam', 'vietnam history', 'tran dynasty', 'thang long', 'mongol empire', 'historical short film', 'stickman animation', 'middle ages', 'war story', 'animated history', 'story told backwards', 'dali kingdom', 'medieval asia', 'emotional short film', '1258'],
    hashtags=['#History', '#Vietnam', '#ShortFilm', '#Animation'],
    playlist='Stickman Historical Cinema: The Middle Ages',
    pinned_comment='The film runs backwards for a reason. At which scene did you know what the four words meant to him, and at which scene did you know what they meant to her?',
)
