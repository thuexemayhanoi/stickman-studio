"""The Dirtiest Book in Baghdad. English film from historical/films/MED-04.film.txt. A porter who cannot read picks one cart of books by running his thumb along the edges."""
from ..kit import CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from .med_01 import dress

YUSUF, IDRIS, MARY, ZAYN, BATU, CHIEF, LIBR = 'HC-CHR-070', 'HC-CHR-071', 'HC-CHR-153', 'HC-CHR-075', 'HC-CHR-072', 'HC-CHR-081', 'HC-CHR-160'
SCHOLARS = ['HC-CHR-053', 'HC-CHR-075', 'HC-CHR-025', 'HC-CHR-071', 'HC-CHR-078']
FOLK = ['HC-CHR-061', 'HC-CHR-155']
V = dict(YUSUF='EN-09', IDRIS='EN-15', MARY='EN-28', ZAYN='EN-04', BATU='EN-02', CHIEF='EN-12', LIBR='EN-16', COOK1='EN-26', COOK2='EN-27', COOK3='EN-25')
KIEU = dict(MARY='2')
FIRE, PAPER, WIND, SNOWW, GRASS, BOIL, WATER, CART, HORSE, HOOF, BIRDS, BUGS = (f'HC-SFX-{n:03d}' for n in (35, 73, 28, 119, 118, 128, 109, 168, 115, 116, 41, 21))
PAGE, BOOKFALL, COUGH, DOOR, BABY, SHOVEL, CHEER, LAUGH, WOOD, CROWD, HIT, HEART, BOWL, INK, CANDLE, STEP, HUM = (f'HC-SFX-{n:03d}' for n in (124, 73, 8, 26, 153, 139, 31, 154, 38, 156, 63, 60, 33, 123, 141, 34, 156))
OUD, TENSE, SOFT, COMIC, QUIET, LOSS, HEARTH, ENDING = (f'HC-MUS-{n:03d}' for n in (31, 62, 20, 63, 19, 75, 61, 65))
THUMB_MOT, SIT, KNEEL, HUG = 'HC-MOT-081', 'HC-MOT-009', 'HC-MOT-008', 'HC-MOT-011'
OLD = {'f': ('HC-PRP-105', dict(mo=0.))}                                # the pillow book, tied up with string
SHUT = lambda n: {'f': ('HC-PRP-070', dict(chi='so'))}


def store(id, title, look='ww1_lan_dem', **o):
    return Sc(id, title, 'HC-BG-053', look, 'hall', bg_opts=dict(troi='lua', tro=.5, **o)).amb(FIRE, -10)


def road(id, title, look, **o):
    return Sc(id, title, 'HC-BG-045', look, 'outdoor', bg_opts=dict(nguoi=False, **o))


def cart(s, x=640, y=900, **o):
    return s.prop('HC-PRP-059', x, y, z=4, **o)


def s1():
    s = Sc('S1', 'Warm snow', 'HC-BG-058', 'ww1_binh_minh', 'outdoor', bg_opts=dict(troi='chieu'))
    s.vfx('HC-VFX-010', 960, 760, z=30)
    s.shot('WS', at=(960, 560, 1.02), cam=PUSH, lines=[('KE', 'In February of 1258, the city of Baghdad fell. For days afterwards, it seemed to be snowing. The snow was warm.', dict(wait=.8))], post=.5)
    s.shot('WS', at=(900, 500, 1.25), lines=[('KE', 'A blind scholar was allowed to save one cart of books. One cart, in one night.', dict(wait=.3)), ('KE', 'And the man who chose them could not read.', dict(wait=.5))], sfx=[('L1', PAPER, 0)], post=4.)
    s.card('THE DIRTIEST BOOK IN BAGHDAD', 'Baghdad, 1258', 'E-4.2', 'E')
    s.amb(WIND, -5).amb(FIRE, -8)
    s.music(OUD, -2, fade_in=.5)
    return s


def s2():
    s = store('S2', 'Last month')
    s.who('YUSUF', YUSUF, 760, 1, 'stand', V['YUSUF'])
    s.who('MARY', MARY, 1030, -1, 'stand', V['MARY'])
    s.place('A book warehouse, that evening')
    s.shot('WS', on=['YUSUF', 'MARY'], dur=3.6, cam=PUSH, sfx=[(.4, DOOR, -2), (1.6, STEP, 0)])
    s.talk(('MARY', 'Papa, this snow tastes of paper.', dict(emo='doubt', act='look_up')),
           ('YUSUF', 'Then keep your mouth shut when you look up.', dict(emo='worried', post=.4)),
           ('MARY', 'Everybody is leaving. Why are we coming here?', dict(emo='worried')),
           ('YUSUF', 'To see if it is still standing. They owe me for last month.', dict(emo='calm', post=.9)), wide=None, every=9)
    s.tell('Yusuf was a porter. For nineteen years he had carried books into this warehouse, and out again. He had never opened one.', 'MCU', on='YUSUF', do=[(0, 'YUSUF', 'gesture', 'HC-MOT-039')], post=.4)
    return s


def s3():
    s = Sc('S3', 'Two words', 'HC-BG-058', 'med_lang_chieu', 'outdoor', bg_opts=dict(troi='chieu'))
    s.vfx('HC-VFX-010', 960, 760, z=30)
    s.prop('HC-PRP-124', 1430, 902, z=5, flip=True)
    s.who('BATU', BATU, 1430, -1, 'sit_table', V['BATU'], y=725, z=6)
    s.who('IDRIS', IDRIS, 700, 1, 'HC-MOT-004', V['IDRIS'])
    s.who('ZAYN', ZAYN, 970, -1, 'stand', V['ZAYN'])
    s.tell(['Master Idris had taught in this city for forty years. The smoke had taken his eyes in two days.', 'What he had left was one student, and one piece of paper.'], 'WS', at=(1040, 640, 1.12), cam=PUSH, sfx=[(.6, HORSE, -6)], post=.3)
    s.talk(('ZAYN', 'One cart, Master. We leave at sunrise. There are ten thousand books in there!', dict(emo='afraid', act='read')),
           ('IDRIS', 'Then we had better choose well. You read me the titles. I will decide.', dict(emo='firm')),
           ('BATU', 'Sunrise. Go.', dict(to='IDRIS', frame='MCU', post=.8)),
           ('IDRIS', 'Two words, and he can frighten a whole city.', dict(to='ZAYN', emo='firm', post=.7)), wide=None, every=9)
    s.amb(WIND, -7).amb(FIRE, -9)
    return s


def s4():
    s = store('S4', 'Fragile')
    s.who('ZAYN', ZAYN, 940, -1, 'stand', V['ZAYN'])
    s.who('IDRIS', IDRIS, 640, 1, 'HC-MOT-004', V['IDRIS'])
    s.who('YUSUF', YUSUF, 1280, -1, 'stand', V['YUSUF'])
    s.who('MARY', MARY, 1480, -1, 'stand', V['MARY'])
    s.shot('MS', on=['IDRIS', 'ZAYN'], lines=[('ZAYN', 'The Movement of the Stars. Gold letters. Then, The Movement of the... of the...', dict(wait=.5))], do=[(0, 'ZAYN', 'gesture', 'HC-MOT-036'), ('L0e-1.6', 'ZAYN', 'gesture', 'HC-MOT-207')], post=.3)
    s.shot('MS', on=['IDRIS', 'ZAYN'], dur=2.4, do=[(.1, 'ZAYN', 'base', 'HC-MOT-133')], sfx=[(.5, HIT, 0), (.7, PAPER, 3)])
    s.talk(('IDRIS', 'The movement of the what? Zayn?', dict(to='YUSUF', emo='worried')),
           ('YUSUF', 'He is asleep, sir. It was quite sudden.', dict(emo='worried', post=.5)),
           ('IDRIS', 'And who are you?', dict(emo='doubt')),
           ('YUSUF', 'Yusuf, sir. I carry things.', dict(emo='calm')),
           ('IDRIS', 'Can you read?', dict(emo='firm')),
           ('YUSUF', 'One word, sir. Fragile. They paint it on the boxes.', dict(emo='calm', post=1.2))
           , wide=None, every=9)
    s.shot('MCU', on='MARY', lines=[('IDRIS', 'God help us. Then take whatever is beautiful. Jewels. Gold letters. Red leather.', dict(wait=.4))], do=[(0, 'MARY', 'look', 'YUSUF'), (.3, 'MARY', 'gesture', 'HC-MOT-196'), (1.6, 'YUSUF', 'gesture', 'HC-MOT-037'), (3., 'MARY', 'emo', 'HC-MOT-053')], post=.4)
    s.shot('MCU', on='YUSUF', lines=[('YUSUF', 'Whatever is beautiful. Yes, sir.', dict(wait=.3))], do=[(0, 'YUSUF', 'look', (900, 300))], post=.8)
    return s.cut('page')


def s5():
    s = store('S5', 'The thumb', trong=.2)
    s.who('YUSUF', YUSUF, 860, 1, 'HC-MOT-010', V['YUSUF'], hold=SHUT(4))
    s.who('MARY', MARY, 1150, -1, 'stand', V['MARY'])
    s.prop('HC-PRP-060', 1420, 900, z=2)
    s.shot('MS', on='YUSUF', lines=[('KE', 'So he opened the finest book in the house. The pages were as white as milk. Some of them had never been separated.', dict(wait=.4))], do=[(1., 'YUSUF', 'gesture', THUMB_MOT)], sfx=[(.8, PAGE, 0), (3., PAGE, 0)], post=.2)
    s.shot('MCU', on='YUSUF', lines=[('YUSUF', 'It is beautiful. And it is cold. I have dusted this one for nineteen years.', dict(wait=.3))], do=[(0, 'YUSUF', 'emo', 'HC-MOT-061')], post=.6)
    s.tell('He put it back. Then he went along the shelves, and ran his thumb down the edges. If the edge was clean, he walked on. If it was black, he stopped.', 'WS', on=['YUSUF', 'MARY'], cam=SLIDE,
           do=[(0, 'YUSUF', 'hold', SHUT(5)), (.3, 'YUSUF', 'gesture', THUMB_MOT)], sfx=[(1.4, PAPER, 0), (4., PAPER, 0), (6.4, PAPER, 0)], post=.3)
    s.talk(('MARY', 'Papa, this one is horrible! It has a dead fly in it!', dict(emo='surprised')),
           ('YUSUF', 'If even the flies like it, we take it.', dict(emo='smile', post=.8)), wide=None, every=9)
    s.shot('CU', on='YUSUF', lines=[('KE', 'At the end of the last shelf he found the dirtiest book in Baghdad. He held it for a long time. Then he took that one, too.', dict(wait=.6))], do=[(0, 'YUSUF', 'hold', OLD), (.4, 'YUSUF', 'emo', 'HC-MOT-062')], post=1.2)
    s.music(OUD, -3, fade_in=1.5)
    return s


def s6():
    s = Sc('S6', 'A rare one', 'HC-BG-058', 'cq_som_mai', 'outdoor', bg_opts=dict(troi='rang'))
    cart(s, 760, lat=1.)
    s.who('MARY', MARY, 532, -1, KNEEL, V['MARY'], y=805, z=3)
    s.who('BATU', BATU, 300, 1, 'stand', V['BATU'])
    s.who('YUSUF', YUSUF, 1330, -1, 'stand', V['YUSUF'])
    s.place('Sunrise')
    s.tell('At sunrise, the soldier counted the books. He lifted a corner of the cover.', 'WS', at=(800, 640, 1.15), cam=PUSH, sfx=[(.4, 'HC-SFX-114', -2), (2.5, WOOD, 0)], post=.2)
    s.talk(('BATU', 'Books. Many.', dict(emo='calm', post=.4)),
           ('YUSUF', 'Yes. Many books.', dict(emo='worried', post=.5)),
           ('BATU', 'This book has hair.', dict(emo='doubt', post=1.)), wide=None, every=9)
    s.shot('AT', at=(540, 660, 3.2), dur=3., do=[(0, 'MARY', 'emo', 'HC-MOT-057'), (1., 'MARY', 'look', 'BATU'), (1.9, 'MARY', 'emo', 'HC-MOT-052')], sfx=[(.2, HEART, 0)])
    s.talk(('YUSUF', 'That one is... very rare, sir.', dict(emo='afraid', to='BATU', post=1.2)),
           ('BATU', 'Rare. Hm. Go.', dict(emo='smile', to='YUSUF', post=.8)), wide=None, every=9)
    s.amb(WIND, -8).amb(HORSE, -14)
    s.music(COMIC, -7, fade_in=1.)
    return s


def s7():
    s = road('S7', 'The second fire', 'cq_ngay_gio')
    cart(s, 560, lat=1., day_=1.)
    s.who('YUSUF', YUSUF, 1560, -1, 'stand', V['YUSUF'])
    s.who('IDRIS', IDRIS, 1270, -1, 'HC-MOT-004', V['IDRIS'])
    s.who('ZAYN', ZAYN, 1000, 1, 'stand', V['ZAYN'], hold=SHUT(1))
    s.place('The next day')
    s.shot('WS', at=(1000, 650, 1.12), lines=[('KE', 'By noon the student was awake again. He pulled back the cover, to describe the treasure to his master.', dict(wait=.4))], cam=PUSH, sfx=[(3., PAPER, 2)], do=[(5., 'ZAYN', 'gesture', THUMB_MOT)], post=.3)
    s.talk(('ZAYN', 'Master. This one has... I think it is mutton.', dict(emo='afraid', hear='doubt', post=.5)),
           ('IDRIS', 'Where is the one with the jewels?', dict(emo='firm', to='YUSUF')),
           ('YUSUF', 'On the shelf, sir. It was as good as new. Nobody had ever used it.', dict(emo='calm', hear='surprised')),
           ('IDRIS', 'And the gold letters?', dict(emo='angry')),
           ('YUSUF', 'Also as good as new.', dict(emo='worried', post=.6)),
           ('ZAYN', 'This one has been walked on by a cat.', dict(emo='sad', to='IDRIS', post=1.)), wide=None, every=9)
    s.shot('CU', on='IDRIS', lines=[('IDRIS', 'The army burned Baghdad once. You have just burned it again.', dict(tone='sad', wait=.5))], do=[(0, 'IDRIS', 'emo', 'HC-MOT-058'), (0, 'IDRIS', 'look', 'YUSUF')], post=1.6)
    s.hush('MCU', 'YUSUF', 2.8, emo='sad', do=[(.6, 'YUSUF', 'look', (1500, 900))])
    s.amb(GRASS, -5).amb(BIRDS, -10)
    s.music(COMIC, -7, t1='S1', fade_in=.8)
    return s


def s8():
    s = road('S8', 'The good coat', 'cq_dem_vay', troi='dem')
    s.who('IDRIS', IDRIS, 760, 1, SIT, V['IDRIS'])
    s.who('YUSUF', YUSUF, 1090, -1, SIT, V['YUSUF'])
    s.who('MARY', MARY, 1330, -1, 'HC-MOT-137', V['MARY'])
    s.prop('HC-PRP-060', 1262, 903, z=-1, scale=.6, vet=1, bia=True, rot=88)
    s.vfx('HC-VFX-076', 925, 902, z=-2, scale=.55)
    s.shot('WS', at=(1040, 680, 1.25), dur=3.4, cam=PUSH, sfx=[(.5, 'HC-SFX-102', -14)])
    s.talk(('YUSUF', 'Sir? Which coat do you wear the most?', dict(emo='calm', tone='quiet')),
           ('IDRIS', 'This one.', dict(emo='firm')),
           ('YUSUF', 'It has a hole in the elbow. Why not wear the good one?', dict(emo='calm', tone='quiet', post=1.4)),
           ('IDRIS', 'A coat is a coat. A book is a book. Go to sleep.', dict(emo='firm', post=1.)), wide=None, every=9)
    s.tell('Yusuf had put the dirtiest book under his daughter’s head. It made a very good pillow.', 'AT', at=(1330, 800, 1.9), sfx=[(.4, HUM, -6)], post=.8)
    s.amb(BUGS, -5).amb('HC-SFX-131', -8)
    s.music(QUIET, -5, fade_in=1.)
    return s


def s9():
    s = Sc('S9', 'Three cooks', 'HC-BG-036', 'med_lang_chieu', 'outdoor', bg_opts=dict(troi='chieu', vang=True))
    s.who('ZAYN', ZAYN, 800, 1, 'squat', V['ZAYN'])
    s.who('IDRIS', IDRIS, 1080, -1, SIT, V['IDRIS'])
    s.who('MARY', MARY, 930, 1, KNEEL, V['MARY'], z=-1, y=880)
    s.who('BATU', BATU, 1320, -1, SIT, V['BATU'], hold={'n': ('HC-PRP-075', dict(goc=False, day_=.6, hoi=.6))})
    s.vfx('HC-VFX-076', 400, 898, z=-3, scale=.4)
    s.place('The fifth day')
    s.tell(['On the fifth day the food ran out. All they had was a sack of very old beans.', 'But the book with the mutton on it was a cookbook. And people had been writing in its margins for years.'], 'WS', at=(900, 660, 1.2), cam=PUSH, sfx=[(.4, BOIL, 0)], post=.3)
    s.vfx('HC-VFX-038', 1240, 1010, z=60, t0='S1', t1='S2', opts=dict(loi=('Add cinnamon.', 'Ignore her!'), start=(.6, 2.)))
    s.shot('WS', lines=[('COOK1', 'Add cinnamon.', dict(space='narrator', wait=.8)), ('COOK2', 'Do not listen to this woman!', dict(space='narrator', wait=.5)), ('COOK3', 'I tried it. Listen to her.', dict(space='narrator', wait=.7))], sfx=[(.3, INK, 0), (2., INK, 0)], post=1.2)
    s.talk(('MARY', 'The third lady wins.', dict(emo='smile', to='ZAYN', post=.5)),
           ('ZAYN', 'We have no cinnamon. I found some in the binding of the book.', dict(emo='smile', to='MARY', post=.9)),
           ('IDRIS', 'These beans... are not bad.', dict(emo='surprised', to='BATU', post=.6)),
           ('BATU', 'More.', dict(emo='smile', to='IDRIS', post=1.)), wide=None, every=9)
    s.amb(BOIL, -5).amb(BIRDS, -9)
    s.music(OUD, -5, fade_in=1.5)
    return s


def s10():
    s = Sc('S10', 'Wrapping paper', 'HC-BG-036', 'cq_ngay_gio', 'outdoor', bg_opts=dict(troi='ngay', vang=True))
    s.who('MARY', MARY, 1080, -1, 'stand', V['MARY'], hold={'n': ('HC-PRP-063', dict(chi='bai'))})
    s.who('YUSUF', YUSUF, 760, 1, 'stand', V['YUSUF'])
    s.tell('The next morning Maryam’s pocket tore. It was full of paper: labels, bills, pieces of poems. She ran after them, and read each one out loud, the way other children count stones.', 'WS', on=['MARY', 'YUSUF'], cam=PUSH, sfx=[(.6, 'HC-SFX-040', 0), (1.4, PAPER, 0)], post=.2)
    s.talk(('MARY', 'Two jars of vinegar, paid. For coughs, not for drinking!', dict(emo='smile', do=[(0, 'YUSUF', 'emo', 'HC-MOT-059')])),
           ('YUSUF', 'You can read?', dict(emo='surprised', hear='afraid', post=.6)),
           ('MARY', 'You brought it home, Papa. The paper around the fish.', dict(emo='worried')),
           ('YUSUF', 'Why did you never tell me?', dict(emo='sad')),
           ('MARY', 'I thought it would make you sad. Because you can’t.', dict(emo='sad', tone='sad', post=2.)),
           ('YUSUF', 'What does that one say?', dict(emo='tender')),
           ('MARY', 'Fragile.', dict(emo='smile', post=.4)),
           ('YUSUF', 'That one, I know.', dict(emo='smile', post=1.1)), wide=None, every=6)
    s.amb(WATER, -6).amb(BIRDS, -8)
    s.music(SOFT, -5, t0='S4', fade_in=1.)
    return s


def s11():
    s = Sc('S11', 'The candle', 'HC-BG-029', 'ww1_lan_dem', 'hall', bg_opts=dict(cua='dong', ban=False))
    s.prop('HC-PRP-060', 900, 905, z=6, scale=.8, vet=2, hinh=0.)
    s.who('MARY', MARY, 1060, -1, KNEEL, V['MARY'])
    s.who('IDRIS', IDRIS, 700, 1, SIT, V['IDRIS'])
    s.who('ZAYN', ZAYN, 1420, -1, 'stand', V['ZAYN'], hidden=True)
    s.place('An inn on a mountain pass. The ninth night', y=150)
    s.tell(['On the ninth night, in an inn on a windy pass, the landlord’s wife went into labour. The nearest midwife was two days away.', 'But the second dirty book had belonged to midwives. It was covered in candle wax.'], 'WS', at=(960, 640, 1.12), cam=PUSH, sfx=[(.4, WIND, 2), (6., 'HC-SFX-157', -4)], post=.3)
    s.talk(('MARY', 'Here it says: stay calm. The first time, my hands shook as well.', dict(emo='worried', tone='quiet')),
           ('IDRIS', 'That is not the author.', dict(emo='doubt', post=.4)),
           ('MARY', 'No. It is whoever was holding the candle.', dict(emo='calm', hear='surprised', post=1.4)),
           ('IDRIS', 'Then read me what the candle says.', dict(emo='tender', tone='quiet', post=1.)), wide=None, every=9)
    s.talk(('ZAYN', 'I have broken the second water jug! What do I do?', dict(emo='afraid', to='MARY', do=[(0, 'ZAYN', 'show')])),
           ('MARY', 'It says: send the young man outside.', dict(emo='firm', to='ZAYN', post=1.)), wide=None, every=9)
    s.shot('WS', at=(960, 640, 1.12), lines=[('KE', 'Just before morning, there was a new voice in the house.', dict(wait=1.8))], do=[(0, 'ZAYN', 'hide'), (1., 'MARY', 'emo', 'HC-MOT-052'), (1.4, 'IDRIS', 'emo', 'HC-MOT-238')], sfx=[(.4, BABY, 2)], post=1.4)
    s.amb(WIND, -8).amb('HC-SFX-131', -7)
    s.music(TENSE, -7, t1='S7', fade_in=1.5)
    return s.cut('glow')


def s12():
    s = Sc('S12', 'Letters to a river', 'HC-BG-038', 'cq_ngay_gio', 'outdoor', bg_opts=dict(troi='trua', nguoi=False))
    s.crowd(FOLK, 5, 1330, 1760, 850, 890, ['HC-MOT-001', 'HC-MOT-016'], faces=-1, seed=12, s0=.8, s1=.92, dim=.1)
    s.who('BATU', BATU, 780, 1, 'stand', V['BATU'])
    s.who('YUSUF', YUSUF, 1090, -1, 'stand', V['YUSUF'])
    s.place('The thirteenth day')
    s.tell(['The third book was stained with mud. It had belonged to a man who looked after canals: which gate to open, and in which month.', 'So a village got its water back. The soldier got off his horse, and dug with the rest.'], 'WS', at=(980, 620, 1.08), cam=PUSH, sfx=[(.5, SHOVEL, 0), (3., SHOVEL, 0), (6.6, SHOVEL, 0)], do=[(.3, 'BATU', 'gesture', 'HC-MOT-160'), (5., 'BATU', 'gesture', 'HC-MOT-160')], post=.2)
    s.talk(('BATU', 'At home, the river goes where it likes. No book.', dict(emo='calm')),
           ('YUSUF', 'And when it goes away?', dict(emo='doubt')),
           ('BATU', 'We go after it.', dict(emo='calm', post=.7)),
           ('YUSUF', 'Here, when a river goes away, people write to it, and ask it to come home.', dict(emo='smile', hear='doubt', post=.5)),
           ('BATU', 'And it comes?', dict(emo='doubt', do=[('L0e+.3', 'BATU', 'look', (1300, 860))], sfx=[('L0e+.2', WATER, 6), ('L0e+.8', CHEER, 2)], post=2.4)), wide=None, every=9)
    s.shot('WS', at=(980, 620, 1.08), dur=3.6, do=[(0, 'BATU', 'emo', 'HC-MOT-052'), (.2, 'YUSUF', 'gesture', 'HC-MOT-027')], sfx=[(0, WATER, 5), (0, CHEER, 0)])
    s.amb(GRASS, -7)
    s.music(OUD, -5, t0='S5', fade_in=.8)
    return s


def s13():
    s = road('S13', 'Heavier', 'med_lang_chieu')
    cart(s, 600, day_=1.)
    s.who('IDRIS', IDRIS, 1080, 1, SIT, V['IDRIS'], hold=SHUT(3))
    s.who('YUSUF', YUSUF, 1370, -1, SIT, V['YUSUF'])
    s.place('Autumn')
    s.tell(['It should have taken a month. It took a year. There were armies on the road, and floods, and sick villages.', 'And every one of those villages seemed to need a dirty book.'], 'WS', at=(960, 620, 1.08), cam=PUSH, sfx=[(.4, CART, -2)], post=.3)
    s.shot('MCU', on='IDRIS', lines=[('KE', 'One evening, Master Idris ran his own thumb down the edges.', dict(wait=.3))], do=[(.2, 'IDRIS', 'gesture', THUMB_MOT)], sfx=[(3.4, PAPER, 0)], post=1.)
    s.talk(('IDRIS', 'How did you choose them? And do not tell me it was the flies.', dict(emo='calm')),
           ('YUSUF', 'I carry them out, sir, and I carry them back. The ones people borrow come back heavier.', dict(emo='calm', hear='doubt')),
           ('IDRIS', 'A book cannot get heavier.', dict(emo='doubt')),
           ('YUSUF', 'Sweat. Oil. Crumbs. People leave a bit of themselves in there. I thought, those are the ones worth the trip.', dict(emo='tender', post=1.4)),
           ('IDRIS', 'There is a thick one you never hand me.', dict(emo='doubt', hear='worried')),
           ('YUSUF', 'That is Maryam’s pillow, sir.', dict(emo='worried', post=1.)), wide=None, every=9)
    s.amb(GRASS, -5).amb('HC-SFX-029', -14)
    s.music(OUD, -4, fade_in=2.)
    return s


def s14():
    s = Sc('S14', 'Forty more years', 'HC-BG-036', 'ww1_lan_dem', 'outdoor', bg_opts=dict(troi='dem', vang=True))
    s.vfx('HC-VFX-076', 1200, 902, z=-2, scale=.55)
    s.who('ZAYN', ZAYN, 800, 1, SIT, V['ZAYN'], hold=SHUT(4))
    s.who('MARY', MARY, 1060, -1, SIT, V['MARY'])
    s.who('BATU', BATU, 1340, -1, SIT, V['BATU'])
    s.shot('WS', at=(960, 680, 1.25), lines=[('KE', 'The fourth book was poetry. Somebody had put a wine glass on it. Several times.', dict(wait=.4))], cam=PUSH, sfx=[(.6, HUM, -4)], post=.3)
    s.talk(('ZAYN', 'The poet writes: without her, I shall die.', dict(emo='tender', to='MARY')),
           ('ZAYN', 'And in the margin somebody wrote: he lived another forty years.', dict(emo='smile', to='MARY', sfx=[('L0e', LAUGH, -4)], post=1.)),
           ('MARY', 'Who wrote that?', dict(emo='smile', to='ZAYN')),
           ('ZAYN', 'A woman, I think. She is much cleverer than he is.', dict(emo='tender', to='MARY', post=.4)),
           ('MARY', 'You are blushing.', dict(emo='smile', to='ZAYN', post=.4)),
           ('ZAYN', 'It is a hundred years old! She might at least have been born a little later.', dict(emo='sad', to='MARY', post=.9)),
           ('BATU', 'Poor man.', dict(emo='calm', to='ZAYN', post=1.)), wide=None, every=9)
    s.amb('HC-SFX-131', -5).amb(BUGS, -7)
    s.music(HEARTH, -5, fade_in=1.5)
    return s


def s15():
    s = road('S15', 'Rubbish', 'ww1_ben_cang', troi='bao')
    s.vfx('HC-VFX-003', 0, 0, z=70, screen=True)
    cart(s, 470, lat=1.)
    s.who('CHIEF', CHIEF, 940, 1, 'stand', V['CHIEF'])
    s.who('YUSUF', YUSUF, 1230, -1, 'stand', V['YUSUF'])
    s.who('IDRIS', IDRIS, 1500, -1, 'HC-MOT-004', V['IDRIS'])
    s.place('A guard post in the mountains. Winter')
    s.shot('WS', at=(960, 640, 1.08), cam=PUSH, lines=[('CHIEF', 'Halt! What is in the cart? Firewood?', dict(wait=.8)), ('IDRIS', 'Books.', dict(wait=.3)), ('CHIEF', 'Same thing. We are freezing up here.', dict(wait=.5))], do=[('L0', 'CHIEF', 'look', 'YUSUF'), ('L1', 'IDRIS', 'emo', 'HC-MOT-057')], post=.7)
    s.shot('MCU', on='CHIEF', dur=2.6, do=[(0, 'CHIEF', 'hold', SHUT(6)), (.2, 'CHIEF', 'gesture', THUMB_MOT), (1.4, 'CHIEF', 'emo', 'HC-MOT-061')], sfx=[(.6, PAGE, 0)])
    s.talk(('YUSUF', 'It is rubbish, sir! Nothing but rubbish! That one has mutton in it! My master cried the whole way!', dict(emo='firm', act='point', hear='surprised', post=.4)),
           ('CHIEF', 'Ugh. If I burn that, it will stink for a week. Take it away!', dict(emo='angry', act='shake_head', to='YUSUF', post=1.)), wide=None, every=9)
    s.talk(('IDRIS', 'And if you had brought the ones with the jewels?', dict(emo='doubt', to='YUSUF', tone='quiet', do=[(0, 'CHIEF', 'hide')])),
           ('YUSUF', 'Then we would be carrying nothing, sir.', dict(emo='calm', to='IDRIS', post=1.)),
           ('IDRIS', 'I did not cry the whole way.', dict(emo='firm', to='YUSUF')),
           ('YUSUF', 'No, sir. Only the first part.', dict(emo='smile', to='IDRIS', post=1.)), wide=None, every=9)
    s.amb(SNOWW, -5)
    s.music(COMIC, -6, t0='S2', t1='S5', fade_in=.6)
    return s.cut('snow')


def s16():
    s = Sc('S16', 'The first job', 'HC-BG-017', 'cq_dem_vay', 'hut', bg_opts=dict(mam=False))
    s.who('MARY', MARY, 660, 1, 'HC-MOT-137', V['MARY'])
    s.who('IDRIS', IDRIS, 880, 1, SIT, V['IDRIS'])
    s.who('YUSUF', YUSUF, 1210, -1, KNEEL, V['YUSUF'], hold=OLD)
    s.who('ZAYN', ZAYN, 460, 1, SIT, V['ZAYN'])
    s.place('An empty hut, close to the pass', y=150)
    s.tell('That night the storm caught them. They found an empty hut, with one armful of wood in it. And Maryam had a fever.', 'WS', at=(960, 640, 1.12), cam=PUSH, sfx=[(.2, SNOWW, 4)], do=[(0, 'YUSUF', 'emo', 'HC-MOT-056'), (0, 'ZAYN', 'emo', 'HC-MOT-056')], post=.4)
    s.talk(('IDRIS', 'The thick one. Her pillow. Can anybody still read it?', dict(emo='firm', to='ZAYN')),
           ('ZAYN', 'No, Master. It is stuck shut. With grease.', dict(emo='sad', to='IDRIS')),
           ('IDRIS', 'Then burn it. The child matters more than any book.', dict(emo='firm', to='YUSUF', post=1.2)), wide=None, every=9)
    s.shot('MCU', on='YUSUF', dur=4.2, do=[(0, 'YUSUF', 'look', (1500, 800)), (.4, 'YUSUF', 'emo', 'HC-MOT-054'), (2.6, 'YUSUF', 'gesture', 'HC-MOT-219')], sfx=[(.2, 'HC-SFX-131', 4), (1., HEART, -4)])
    s.talk(('YUSUF', 'I have carried this one before, sir. It was my very first job.', dict(emo='sad', tone='quiet', to='IDRIS')),
           ('IDRIS', 'And so?', dict(emo='doubt', to='YUSUF', post=.4)),
           ('YUSUF', 'The man who sold it was crying.', dict(emo='sad', tone='quiet', to='IDRIS', post=1.9)), wide=None, every=9)
    s.shot('WS', at=(960, 640, 1.12), lines=[('KE', 'He put the book back under her head. Then he went out into the storm, and came back in with the cart. In pieces.', dict(wait=.5))], do=[(0, 'YUSUF', 'drop', 'f'), (.4, 'YUSUF', 'base', 'HC-MOT-001'), (.8, 'YUSUF', 'move', 1700)], sfx=[(1.6, 'HC-SFX-165', 0), (3.4, WOOD, 4), (5., WOOD, 4)], post=.6)
    s.shot('MCU', on='IDRIS', lines=[('IDRIS', 'And how do we carry the books now?', dict(tone='quiet', wait=.4)), ('YUSUF', 'The way they came to Baghdad, sir. On somebody’s back.', dict(wait=.6))], do=[(0, 'IDRIS', 'emo', 'HC-MOT-061'), ('L1e', 'IDRIS', 'emo', 'HC-MOT-062')], post=1.4)
    s.amb(SNOWW, -3)
    s.music(LOSS, -6, t0='S4', fade_in=2.)
    return s


def s17():
    s = Sc('S17', 'Porters', 'HC-BG-054', 'cq_som_mai', 'outdoor', bg_opts=dict(troi='sang', doan=False, tuyet=.8))
    s.prop('HC-PRP-124', 1500, 902, z=5, yen='sach')
    s.who('BATU', BATU, 1230, 1, 'stand', V['BATU'])
    s.who('YUSUF', YUSUF, 1000, 1, 'HC-MOT-091', V['YUSUF'])
    s.who('IDRIS', IDRIS, 740, 1, 'HC-MOT-091', V['IDRIS'])
    s.who('ZAYN', ZAYN, 500, 1, 'HC-MOT-091', V['ZAYN'])
    s.tell(['In the morning the fever was gone. So was the cart. From there on, everybody was a porter.', 'Zayn’s robe was no longer white. The books rode the horse, and the soldier walked.'], 'WS', at=(1000, 620, 1.05), cam=SLIDE, sfx=[(.4, 'HC-SFX-155', -4), (2., HOOF, -6), (5., STEP, 0)], post=.4)
    s.talk(('IDRIS', 'Are books always as heavy as this?', dict(emo='tired', to='YUSUF')),
           ('YUSUF', 'Yes, sir. For nineteen years I have been meaning to mention it.', dict(emo='smile', to='IDRIS', post=1.2)), wide=None, every=9)
    s.shot('WS', at=(1000, 560, 1.), dur=4.4, do=[(0, 'YUSUF', 'move', 1140, dict(gait='HC-MOT-025')), (0, 'IDRIS', 'move', 880, dict(gait='HC-MOT-019')), (0, 'ZAYN', 'move', 640, dict(gait='HC-MOT-025')), (0, 'BATU', 'move', 1330, dict(gait='HC-MOT-018'))], sfx=[(.2, HOOF, -4)])
    s.amb(WIND, -6).amb(BIRDS, -10)
    s.music(OUD, -2, fade_in=1.)
    return s


def s18():
    s = Sc('S18', 'Decent books', 'HC-BG-055', 'med_lang_chieu', 'hall', bg_opts=dict(troi='rang', mai=0., sach=.15))
    s.who('LIBR', LIBR, 700, 1, 'stand', V['LIBR'])
    s.who('IDRIS', IDRIS, 1010, -1, 'HC-MOT-004', V['IDRIS'])
    s.who('YUSUF', YUSUF, 1270, -1, 'HC-MOT-011', V['YUSUF'], hold=SHUT(3))
    s.place('Maragha, in Persia. Spring, 1259')
    s.tell('On a hill in Persia, people from half the world were building a house for the stars. It had no roof yet. It already had a library.', 'WS', at=(960, 540, 1.02), cam=PUSH, sfx=[(.6, 'HC-SFX-066', -4)], post=.4)
    s.talk(('LIBR', 'Firewood goes around the back.', dict(emo='firm', to='IDRIS', hear='surprised', post=.5)),
           ('IDRIS', 'These are books.', dict(emo='firm', to='LIBR')),
           ('LIBR', 'The shelves are for decent books. Those are filthy!', dict(emo='angry', to='IDRIS', post=.7)),
           ('IDRIS', 'A year ago, I said exactly the same thing.', dict(emo='calm', to='LIBR', post=.6)),
           ('IDRIS', 'Open the one on top. No, do not read the page. Read the edge of the page.', dict(emo='firm', to='LIBR', post=1.2)), wide=None, every=9)
    s.amb('HC-SFX-066', -10).amb(WIND, -10)
    return s.cut('page')


def s19():
    s = Sc('S19', 'Arguing with the dead', 'HC-BG-055', 'ww1_lan_dem', 'hall', bg_opts=dict(troi='dem', mai=0., sach=.3))
    s.crowd(SCHOLARS, 4, 260, 620, 860, 896, ['HC-MOT-016', 'HC-MOT-001'], faces=1, seed=19, s0=.86, s1=.96, dim=.12)
    s.crowd(SCHOLARS, 4, 1360, 1720, 860, 896, ['HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=23, s0=.86, s1=.96, dim=.12)
    s.prop('HC-PRP-060', 960, 902, z=6, scale=.9, vet=5, hinh=1.)
    s.who('LIBR', LIBR, 770, 1, 'stand', V['LIBR'])
    s.who('BATU', BATU, 1190, -1, 'stand', V['BATU'])
    s.who('MARY', MARY, 1060, -1, 'stand', V['MARY'], y=880, z=-1)
    s.shot('WS', at=(960, 600, 1.1), cam=PUSH, lines=[('KE', 'Nobody looked at the stars that night.', dict(wait=.6)), ('LIBR', 'Here is a mistake! And here is a man who corrects it! And here is a woman who corrects the man!', dict(wait=.4))], do=[('L1', 'LIBR', 'gesture', 'HC-MOT-030')], sfx=[('L1e', LAUGH, -2)], post=.6)
    s.vfx('HC-VFX-038', 960, 1010, z=60, t0='S1', t1='S2', opts=dict(loi=('You are wrong.', 'So are you!'), start=(.5, 1.7)))
    s.shot('WS', at=(960, 540, 1.), lines=[('KE', 'Cooks, midwives, and a man who opened gates. Four generations on one page, and none of them polite.', dict(wait=.6))], sfx=[(.3, INK, 0), (1.6, INK, 0)], post=.9)
    s.talk(('BATU', 'They are all dead. And they are still arguing?', dict(emo='doubt', to='MARY')),
           ('MARY', 'That is what a book is.', dict(emo='smile', to='BATU', post=1.4)), wide=None, every=9)
    s.tell('Around midnight, an astronomer from China laughed at something a cook had said about cinnamon. He picked up a pen, and answered her.', 'WS', at=(960, 600, 1.1), sfx=[(3., LAUGH, -6), (6., 'HC-SFX-076', 0)], post=.8)
    s.amb(CROWD, -8).amb(BUGS, -10)
    s.music(OUD, -3, fade_in=1.)
    return s


def s20():
    s = Sc('S20', 'Better than his teacher', 'HC-BG-055', 'ww1_lan_dem', 'hall', bg_opts=dict(troi='dem', mai=0., sach=.5))
    s.who('MARY', MARY, 780, 1, 'stand', V['MARY'], hold=OLD)
    s.who('IDRIS', IDRIS, 1070, -1, 'HC-MOT-004', V['IDRIS'])
    s.who('YUSUF', YUSUF, 1390, -1, 'stand', V['YUSUF'])
    s.tell('There was one book left. The pillow. The librarian warmed a knife, and the greasy cover came loose at last.', 'WS', at=(1060, 690, 1.35), cam=PUSH, sfx=[(5.4, PAPER, 0)], post=.3)
    s.talk(('MARY', 'It is somebody’s school notebook. Today my teacher explained the moon like a camel chewing.', dict(emo='smile', to='IDRIS')),
           ('MARY', 'Signed, Idris, aged sixteen, who will be better than his teacher.', dict(emo='smile', to='IDRIS', do=[('L0e-1.5', 'IDRIS', 'emo', 'HC-MOT-059')], post=2.)), wide=None, every=9)
    s.shot('CU', on='IDRIS', lines=[('IDRIS', 'Who will be better than his teacher. If he can stay awake.', dict(tone='quiet', wait=.8))], do=[(0, 'IDRIS', 'emo', 'HC-MOT-054'), ('L0e', 'IDRIS', 'emo', 'HC-MOT-238')], post=1.2)
    s.shot('MCU', on='MARY', lines=[('MARY', 'I have not read that part yet.', dict(tone='quiet', wait=.3))], do=[(0, 'MARY', 'emo', 'HC-MOT-059')], post=1.6)
    s.shot('MCU', on='IDRIS', lines=[('KE', 'Twenty years earlier he had lost his post, and sold his books to pay his debts. He had kept this one until last.', dict(wait=.4)), ('IDRIS', 'I sold it in the street. There was a boy. A young porter.', dict(tone='sad', wait=.7))], do=[('L1', 'IDRIS', 'look', 'YUSUF')], post=.8)
    s.shot('MCU', on='YUSUF', lines=[('YUSUF', 'You said to me: be careful with it. I am in there.', dict(tone='quiet', wait=.4)), ('YUSUF', 'So I was careful.', dict(tone='quiet', wait=.9))], do=[(0, 'YUSUF', 'emo', 'HC-MOT-062'), (0, 'YUSUF', 'look', 'IDRIS')], post=2.2)
    s.talk(('IDRIS', 'I told you to burn it.', dict(emo='tears', tone='sad', to='YUSUF', post=.5)),
           ('YUSUF', 'You did, sir.', dict(emo='tender', to='IDRIS', post=1.8)), wide=None, every=9)
    s.amb('HC-SFX-179', -4)
    s.music(SOFT, -4, t0='S3', fade_in=2.)
    return s


def s21():
    s = Sc('S21', 'The man who could not write', 'HC-BG-055', 'cq_dem_vay', 'hall', bg_opts=dict(troi='rang', mai=0., sach=.6))
    for n, v in enumerate((3, 2, 5, 4)):
        s.prop('HC-PRP-060', 690 + 190 * n, 890, z=8, scale=1.3, t0=0, t1='S1', vet=v, bia=True)
    s.prop('HC-PRP-060', 960, 902, z=2, t0='S1')
    s.who('ZAYN', ZAYN, 520, 1, 'stand', V['ZAYN'])
    s.who('IDRIS', IDRIS, 1150, 1, 'HC-MOT-004', V['IDRIS'])
    s.who('YUSUF', YUSUF, 1440, -1, 'stand', V['YUSUF'])
    s.shot('AT', at=(975, 790, 2.35), cam=PUSH, lines=[('ZAYN', 'Master. There is something on the back of this one. And this one. All of them.', dict(wait=.6)), ('KE', 'A thumbprint, in lamp oil. Some were fresh. The oldest had been fading for nineteen years.', dict(wait=.5))], sfx=[(.4, WOOD, -6), (1.8, WOOD, -6), (3., WOOD, -6)], post=.6)
    s.talk(('ZAYN', 'Somebody has left a note in every book. And he cannot write.', dict(emo='surprised', to='YUSUF', do=[('L0e', 'YUSUF', 'emo', 'HC-MOT-056')], post=1.)),
           ('YUSUF', 'I am sorry. Porter’s hands. I did wipe them.', dict(emo='worried', to='IDRIS')),
           ('IDRIS', 'Do not wipe them.', dict(emo='firm', to='YUSUF', post=.8)),
           ('IDRIS', 'I have been writing books for forty years, Yusuf. I am not in half as many as you are.', dict(emo='tender', tone='quiet', to='YUSUF', post=.4)), wide=None, every=9)
    s.hush('CU', 'YUSUF', 3.2, emo='tears')
    s.amb('HC-SFX-179', -4).amb(BIRDS, -14)
    s.music(OUD, -5, t0='S1', fade_in=2.)
    return s


def s22():
    s = Sc('S22', 'The third stroke', 'HC-BG-054', 'cq_som_mai', 'outdoor', bg_opts=dict(troi='sang', doan=False, tuyet=1.))
    s.who('MARY', MARY, 720, 1, 'stand', V['MARY'])
    s.who('YUSUF', YUSUF, 980, -1, 'squat', V['YUSUF'])
    s.who('IDRIS', IDRIS, 1290, -1, SIT, V['IDRIS'])
    s.shot('WS', at=(980, 650, 1.15), cam=PUSH, lines=[('KE', 'In the last of the snow, Yusuf had his first lesson. His teacher was eleven.', dict(wait=.5))], do=[(1., 'YUSUF', 'gesture', 'HC-MOT-031')], sfx=[(1.4, 'HC-SFX-076', 0), (3.4, 'HC-SFX-076', 0)], post=.5)
    s.talk(('YUSUF', 'What does it say?', dict(emo='doubt', to='MARY')),
           ('MARY', 'That is your name, Papa.', dict(emo='tender', to='YUSUF', hear='surprised', post=1.)),
           ('YUSUF', 'Is that all? I have carried it around my whole life, and I never knew it was so small.', dict(emo='tender', to='MARY', post=.8)),
           ('IDRIS', 'The third stroke shook.', dict(emo='firm', to='YUSUF')),
           ('YUSUF', 'Sir, you cannot see it.', dict(emo='surprised', to='IDRIS')),
           ('IDRIS', 'I heard it. Again.', dict(emo='smile', to='YUSUF', post=1.)), wide=None, every=9)
    s.amb(BIRDS, -4).amb(WIND, -12)
    s.music(HEARTH, -6, fade_in=1.5)
    return s


def s23():
    s = Sc('S23', 'A book for a river', 'HC-BG-054', 'cq_ngay_gio', 'outdoor', bg_opts=dict(troi='sang', doan=False, tuyet=0.))
    s.prop('HC-PRP-124', 1420, 902, z=2, cui=.6)
    s.who('BATU', BATU, 1080, -1, 'stand', V['BATU'])
    s.who('YUSUF', YUSUF, 790, 1, 'stand', V['YUSUF'])
    s.place('Summer')
    s.tell('In summer, the soldier was called away. He asked for one thing.', 'WS', at=(1040, 620, 1.1), cam=PUSH, sfx=[(1., HORSE, -4)], post=.2)
    s.talk(('BATU', 'A book. With nothing in it.', dict(emo='calm', to='YUSUF')),
           ('YUSUF', 'What will you put in it?', dict(emo='smile', to='BATU')),
           ('BATU', 'My river. When it moves, I draw it. So it can find us.', dict(emo='tender', to='YUSUF', post=.8)),
           ('YUSUF', 'Use it a lot. Get it dirty.', dict(emo='smile', to='BATU', do=[('L0e', 'BATU', 'hold', SHUT(2))], post=.5)),
           ('BATU', 'Dirty. Good.', dict(emo='smile', to='YUSUF', post=.8)), wide=None, every=9)
    s.tell('He pressed his thumb into the corner of the cover. Then he rode home, humming.', 'MCU', on='BATU', do=[(0, 'BATU', 'hold', SHUT(2)), (.4, 'BATU', 'gesture', THUMB_MOT)], sfx=[(5., HOOF, -2)], post=.8)
    s.amb(GRASS, -5).amb(BIRDS, -8)
    s.music(OUD, -5, fade_in=1.5)
    return s


def s24():
    s = Sc('S24', 'In the margin', 'HC-BG-055', 'ww1_van_phong', 'hall', bg_opts=dict(troi='ngay', mai=1., sach=1.))
    s.who('IDRIS', IDRIS, 760, 1, SIT, V['IDRIS'])
    s.who('YUSUF', YUSUF, 1080, -1, KNEEL, V['YUSUF'])
    s.prop('HC-PRP-060', 920, 904, z=6, scale=.8, vet=3)
    s.place('Years later')
    s.shot('WS', at=(930, 620, 1.2), dur=3.6, cam=PUSH, sfx=[(.6, PAGE, 0)])
    s.talk(('IDRIS', 'Go on, Yusuf. Write something in the margin. Anything you like.', dict(emo='smile', to='YUSUF')),
           ('YUSUF', 'I only know a few words, sir.', dict(emo='worried', to='IDRIS')),
           ('IDRIS', 'Then write a few words.', dict(emo='smile', to='YUSUF', post=.8)), wide=None, every=9)
    s.shot('MCU', on='YUSUF', dur=4., do=[(.2, 'YUSUF', 'gesture', 'HC-MOT-031'), (.2, 'YUSUF', 'emo', 'HC-MOT-062')], sfx=[(.6, 'HC-SFX-076', 2), (2., 'HC-SFX-076', 2)])
    s.tell('In time the roof fell in. The scholars went away, and the books went too, under one arm after another.', 'WS', at=(930, 560, 1.05), do=[(0, 'YUSUF', 'hide'), (0, 'IDRIS', 'hide')], sfx=[(1., WIND, 0), (4., PAGE, 0), (5.4, PAGE, 0)], post=.8)
    s.amb('HC-SFX-179', -6)
    return s.cut('page')


def s25():
    s = Sc('S25', 'White gloves', 'HC-BG-004', 'ww1_van_phong', 'room', bg_opts=dict(ban=False))
    s.who('ARCH', 'HC-CHR-106', 860, 1, 'stand')
    s.prop('HC-PRP-060', 1120, 890, z=3, scale=1., t1='S1', vet=3)
    s.prop('HC-PRP-060', 1120, 890, z=3, scale=1., t0='S2', vet=3)
    s.place('A reading room, far away. Today')
    s.shot('WS', at=(980, 620, 1.12), cam=PUSH, lines=[('KE', 'There are still books with notes in the margins that nobody ever signed. Now and then, a person in white gloves turns one over.', dict(wait=.6))], sfx=[(5.4, PAGE, 0)], post=.4)
    s.prop('HC-PRP-060', 975, 905, z=30, t0='S1', t1='S2', scale=2.8, vet=3, bia=True)
    s.shot('AT', at=(930, 800, 2.6), lines=[('KE', 'And finds a thumb.', dict(wait=1.))], sfx=[(.2, HEART, -6)], post=1.6)
    s.shot('MCU', on='ARCH', dur=4.2, do=[(0, 'ARCH', 'emo', 'HC-MOT-059'), (1.8, 'ARCH', 'emo', 'HC-MOT-062')])
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S3', t1='S4', giay='thu', cho=.4, size=110, c='#2a1a14', speed=8., lines=['Carried this one.', 'Heavy.', 'Worth it.'])
    s.shot('WS', lines=[('YUSUF', 'Carried this one. Heavy. Worth it.', dict(space='narrator', tone='quiet', wait=1.2))], sfx=[(.4, 'HC-SFX-076', 0)], post=2.4)
    s.shot('WS', at=(980, 560, 1.), cam=PULL, dur=9., post=8., lines=[('KE', 'The gloves came off. Just for a moment.', dict(wait=1.))], do=[(.6, 'ARCH', 'gesture', 'HC-MOT-029')])
    s.text('THE END', 'E-6.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=970, size=46, c='#efe2c8')
    s.amb('HC-SFX-179', -4)
    return s


def film():
    scenes = dress([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25)], KIEU)
    return make('MED-04', 'The Dirtiest Book in Baghdad', scenes, voices={k: V[k] for k in ('COOK1', 'COOK2', 'COOK3', 'YUSUF', 'IDRIS')}, names=dict(MARY='MARYAM', LIBR='LIBRARIAN', CHIEF='GUARD', COOK1='FIRST COOK', COOK2='SECOND COOK', COOK3='THIRD COOK'),
                score=[dict(id=OUD, t0='S25', t1='S25e', gain=1, fade_in=2., fade_out=3.)],
                chapters=[('Warm snow', 'S1'), ('Choosing by thumb', 'S5'), ('A book that smells of mutton', 'S7'), ('Three cooks in a margin', 'S9'), ('What the candle says', 'S11'), ('Why books get heavier', 'S13'), ('The guard post', 'S15'), ('One book left to burn', 'S16'), ('A library with no roof', 'S18'), ('The last cover', 'S20')])


THUMB = dict(scene='S5', at=34., text='HE CAN’T|READ IT', side='right', zoom=1.08, dx=-260, dy=-20)

SEO = dict(
    title='He Could Not Read. He Had One Night to Save the Books of Baghdad',
    alt_titles=['The Dirtiest Book in Baghdad: An Animated Story From 1258', 'Baghdad, 1258: One Cart, One Night, and a Porter Who Cannot Read'],
    description="""Baghdad, February 1258. The city has fallen, and ash is coming down like warm snow. A blind scholar named Idris has permission to save one single cart of books before sunrise. Then his only student faints from the smoke.

The man who is left to choose is Yusuf, a porter. He has carried books in and out of this warehouse for nineteen years, and he cannot read any of them. So he chooses in his own way: he runs his thumb along the edges.

When the scholar finds out what is on the cart, he says the city has been burned a second time. But the road to the mountains is long, and one after another the dirty books begin to be useful.

An animated historical short film about cooks, midwives, a soldier of very few words, and the notes that people leave in the margins.

The background is real. Baghdad fell to the Mongol army in early 1258. From 1259 an observatory was built at Maragha, in Persia, with a library that collected books from many places, Baghdad among them. Historians today think that many of the city's books survived. Notes in the margins of old Arabic manuscripts tell us how people really used them, and a cookbook copied in Baghdad in 1226 still exists.

Yusuf, Idris, Maryam, Zayn, Batu and their cart are invented.

What is the dirtiest book you own? Tell us in the comments.""",
    keywords=['baghdad 1258', 'house of wisdom', 'maragha observatory', 'medieval baghdad', 'history of books', 'islamic golden age', 'historical short film', 'stickman animation', 'middle ages', 'mongol empire', 'old manuscripts', 'animated history', 'history story', 'library history', 'marginalia'],
    hashtags=['#History', '#Baghdad', '#Books', '#Animation'],
    playlist='Stickman Historical Cinema: The Middle Ages',
    pinned_comment='Which book would you have put on the cart, the one with the jewels or the one with the mutton?',
)
