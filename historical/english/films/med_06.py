"""The Hand in the Wall. English film from historical/films/MED-06.film.txt. One room full of paper is bricked up; the same day is told three times, for three different reasons, by somebody who was seven."""
from ..kit import CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from ..seats import STOOL
from .med_01 import dress

SHEN, LAN, VANDAK, MEI, LI, GRAN, BOY, FOLK = 'HC-CHR-076', 'HC-CHR-077', 'HC-CHR-078', 'HC-CHR-018', 'HC-CHR-026', 'HC-CHR-017', 'HC-CHR-153', 'HC-CHR-045'
V = dict(SHEN='EN-06', LAN='EN-21', VANDAK='EN-10', MEI='EN-28', LI='EN-31', GRAN='EN-27', BOY='EN-29', FINDER='EN-08', SOLDIER='EN-12', YOUNG='EN-04', WOMAN='EN-22', MONK='EN-02')
KIEU = dict(BOY='0', WOMAN='7', M1='4', M2='6', M3='9', M4='2', WIFE='6')
CAVE, PAPER, TEAR, TROWEL, STIR, DRUM, HEART, WIND, SANDY = (f'HC-SFX-{n:03d}' for n in (75, 73, 124, 140, 139, 30, 60, 2, 74))
CLAP, BELL, POT, FIRE, COUGH, GULP, CAMEL, FEET, KNOCK, SIGH, CROWD, CLOTH, CRY, LAUGH, SCROLL, BRUSH = (f'HC-SFX-{n:03d}' for n in (77, 77, 128, 131, 8, 130, 117, 37, 162, 156, 31, 40, 61, 154, 125, 123))
THREE, TENSE, SOFT, COMIC, QUIET, LOSS, HEARTH, NAMES = (f'HC-MUS-{n:03d}' for n in (33, 62, 20, 63, 19, 75, 61, 64))
SIT, KNEEL, DOWN, PLASTER = 'HC-MOT-009', 'HC-MOT-008', 'HC-MOT-137', 'HC-MOT-084'
ROLL = {'n': ('HC-PRP-063', dict(chi='cuon', mo=0.))}
SHEET = {'f': ('HC-PRP-063', dict(chi='bai'))}
TROWELS = {'n': ('HC-PRP-064', dict(chi='bay'))}
TINT = dict(do='med_lang_chieu', nau='cq_kho_thoc', xanh='cq_som_mai')


def cliff(id, title, mau, troi='rang', look=None, **o):
    return Sc(id, title, 'HC-BG-059', look or TINT[mau], 'outdoor', bg_opts=dict(mau=mau, troi=troi, **{'bui_xa': 0., **o})).amb(CAVE, -6)


def room(id, title, look, vua, **o):
    return Sc(id, title, 'HC-BG-060', look, 'store', bg_opts=dict(vua=vua, **o)).amb(CAVE, -12)


def morning(id, title, mau, lan, **o):
    """The same morning, the same marks, the same four lines. Only the light and the faces change."""
    s = cliff(id, title, mau, look={'do': 'ww1_binh_minh', 'nau': 'cq_som_mai', 'xanh': 'cq_som_mai'}[mau], **o)
    s.who('SHEN', SHEN, 700, 1, 'stand', V['SHEN'], emo=lan[0])
    s.who('MEI', MEI, 960, 1, 'stand', V['MEI'])
    s.who('LAN', LAN, 1190, -1, 'stand', V['LAN'], emo=lan[1])
    s.prop('HC-PRP-064', 1420, 902, z=1, chi='ca')
    return s


def wall(id, title, mau, **o):
    """In front of the freshly plastered doorway at the foot of the cliff."""
    s = cliff(id, title, mau, 'ngay', **o)
    s.prop('HC-PRP-064', 1310, 750, z=-3, scale=1.6, chi='mang', uot=.35, tay=0., t0=0, t1='S3')
    s.prop('HC-PRP-064', 1310, 750, z=-3, scale=1.6, chi='mang', uot=.35, tay=1., t0='S3')
    s.prop('HC-PRP-064', 780, 902, z=-1, scale=.85, chi='ca')
    s.who('MEI', MEI, 1190, 1, 'stand', V['MEI'])
    s.who('LAN', LAN, 1470, -1, 'stand', V['LAN'], hold=TROWELS)
    s.who('SHEN', SHEN, 960, 1, 'stand', V['SHEN'])
    return s


def s1():
    s = room('S1', 'A hollow wall', 'cq_dem_vay', 'kin', den=False)
    s.shot('WS', at=(1100, 620, 1.1), cam=PUSH, dur=4.6, sfx=[(1., KNOCK, 4), (2.8, KNOCK, 4)])
    s.shot('WS', at=(1190, 660, 1.5), lines=[('FINDER', 'It is hollow. There is a room back there.', dict(wait=.3, space='store'))], sfx=[('L0e+.2', ROCKS, 0)], post=.5)
    s.shot('WS', at=(960, 560, 1.), cam=PULL, lines=[('KE', 'In 1900, a man who looked after some old caves in the Chinese desert found this. Fifty thousand pieces of paper, walled in for nine hundred years.', dict(wait=.4)),
                                                    ('KE', 'And on the inside of the wall, a small handprint.', dict(wait=.5))], post=.5)
    s.shot('WS', at=(1190, 700, 1.7), cam=PUSH, lines=[('KE', 'Who closes up a room like that? And why? There are three answers. You are going to get all three.', dict(wait=.3))], post=4.2)
    s.card('THE HAND IN THE WALL', 'Dunhuang, on the Silk Road, about the year 1006', 'E-4.2', 'E')
    s.music(THREE, -4, t0='S2', fade_in=1.5)
    return s.cut('sand')


ROCKS = 'HC-SFX-039'


def s2():
    s = morning('S2', 'The first answer', 'do', ('worried', 'afraid'), bui_xa=1.)
    s.prop('HC-WPN-076', 250, 690, z=-5, scale=.24)
    s.vfx('HC-VFX-035', 300, 700, z=-4, scale=.6)
    s.text('The first answer', .3, 'S1', y=150, size=64, c='#ffd9c0')
    s.shot('WS', at=(960, 600, 1.05), cam=PUSH, lines=[('KE', 'It is morning. A monk, a woman who plasters walls, and her daughter, Mei, who is seven. There is dust on the road.', dict(wait=1.))], sfx=[(.5, DRUM, -2), (3., STIR, -4)], post=.5)
    s.talk(('SHEN', 'It has to be finished by sunset.', dict(emo='afraid', to='LAN', do=[(.2, 'SHEN', 'look', (200, 650))])),
           ('LAN', 'The plaster will be. I am not so sure about the people.', dict(emo='worried', to='SHEN', post=.4)),
           ('MEI', 'Why does it have to be today?', dict(emo='doubt', to='SHEN', do=[(0, 'MEI', 'face', -1)])),
           ('SHEN', 'Because tomorrow does not belong to us.', dict(emo='afraid', to='MEI', sfx=[('L0e', DRUM, 2)], post=1.3)), wide=None, every=9)
    s.amb(DRUM, -10)
    s.music(TENSE, -7, fade_in=1.)
    return s


def s3():
    s = cliff('S3', 'Three bowls of water', 'do', 'ngay', bui_xa=1.)
    s.prop('HC-PRP-061', 420, 902, z=-1, so=1, muoi=0.)
    s.prop('HC-PRP-021', 1100, 902, z=1, nuoc=1.)
    s.who('VANDAK', VANDAK, 800, 1, 'stand', V['VANDAK'], emo='tired')
    s.who('LI', LI, 1290, -1, 'stand', V['LI'])
    s.who('SHEN', SHEN, 1530, -1, 'stand', V['SHEN'])
    s.who('MEI', MEI, 980, -1, 'stand', V['MEI'])
    s.tell('A merchant called Vandak came in from the west. He drank three bowls of water before he could speak.', 'WS', at=(1010, 640, 1.12), cam=PUSH, sfx=[(1., CAMEL, 0), (3., GULP, 0), (4.4, GULP, -2)], post=.4)
    s.tell('He drew the lost cities in the sand, one after another. Mrs. Li wiped them out with her foot, one after another.', 'MS', on=['VANDAK', 'LI'], do=[(.3, 'VANDAK', 'base', 'HC-MOT-007'), (5.4, 'VANDAK', 'base', 'HC-MOT-001')], sfx=[(1., SANDY, 0), (4., SANDY, 2)], post=.3)
    s.talk(('VANDAK', 'The temples in the west are gone. Burned. They used the books to light the kitchen fires.', dict(emo='afraid', to='LI')),
           ('LI', 'Keep your voice down. There is a child listening.', dict(emo='firm', to='VANDAK')),
           ('VANDAK', 'If I whisper, madam, does the fire get smaller?', dict(emo='tired', to='LI', post=1.)),
           ('SHEN', 'How many days behind you?', dict(emo='worried', to='VANDAK')),
           ('VANDAK', 'I did not stop to count. I had something behind me.', dict(emo='afraid', to='SHEN', post=.8)), wide=None, every=9)
    s.amb(DRUM, -12)
    return s


def s4():
    s = room('S4', 'Everything goes in', 'med_lang_chieu', 'mo', day=.4)
    s.crowd([FOLK], 6, 160, 760, 872, 894, ['HC-MOT-011', 'HC-MOT-016'], faces=1, seed=4, s0=.9, s1=1., dim=.1)
    s.who('SHEN', SHEN, 1270, -1, 'stand', V['SHEN'], hold=ROLL)
    s.who('MEI', MEI, 1010, 1, 'stand', V['MEI'], hold=SHEET)
    s.prop('HC-PRP-063', 1560, 900, z=-1, scale=.9, chi='dong')
    s.tell('The whole street made a line, and passed the library from hand to hand. Holy books. Receipts. Letters. Homework.', 'WS', at=(960, 640, 1.1), cam=PUSH, sfx=[(.4, PAPER, 2), (2.4, FEET, -4), (4., PAPER, 2)], post=.4)
    s.talk(('MEI', 'Master Shen, this one just says, my teacher is a donkey. Thirty times.', dict(emo='doubt', to='SHEN', post=.3)),
           ('SHEN', 'Put it in.', dict(emo='firm', to='MEI')),
           ('MEI', 'Are we hiding this as well?', dict(emo='surprised', to='SHEN')),
           ('SHEN', 'They will not read before they burn. So we will not read before we hide.', dict(emo='firm', to='MEI', post=.5)),
           ('SHEN', 'Besides, I remember the boy. It was a fair description.', dict(emo='smile', to='MEI', frame='CU', post=1.)), wide=None, every=9)
    s.amb(PAPER, -8)
    s.music(TENSE, -9, fade_in=1.)
    return s


def s5():
    s = room('S5', 'For a cow', 'ww1_lan_dem', 'mo', day=.8)
    s.who('SHEN', SHEN, 1010, -1, SIT, V['SHEN'])
    s.who('MEI', MEI, 740, 1, SIT, V['MEI'])
    s.prop('HC-PRP-063', 870, 800, z=8, scale=.62, chi='cuon', mo=1.)
    s.tell('Then he stopped, at one small book. The writing was shaky. It had been copied out by an old man of more than eighty.', 'WS', at=(900, 700, 1.4), cam=PUSH, sfx=[(1., SCROLL, 0)], post=.4)
    s.talk(('MEI', 'What does it say at the end?', dict(emo='doubt')),
           ('SHEN', 'It says, please be kind to my cow, in her next life.', dict(emo='tender', post=.6)),
           ('MEI', 'He wrote a whole holy book for a cow?', dict(emo='surprised')),
           ('SHEN', 'She pulled his plough for him all her life. He did not know how else to thank her.', dict(emo='tender', post=1.)),
           ('MEI', 'Do the bad soldiers know how to say thank you?', dict(emo='worried', tone='quiet')),
           ('SHEN', 'Probably. To their own cows.', dict(emo='sad', tone='quiet', post=1.4)), wide=None, every=9)
    s.shot('MCU', on='SHEN', lines=[('KE', 'He nearly put it inside his robe. Then he laid it on the very top.', dict(wait=.5))], do=[(0, 'SHEN', 'gesture', 'HC-MOT-195')], sfx=[(3., PAPER, 0)], post=.6)
    s.music(THREE, -8, t0='S1', fade_in=1.5)
    return s


def s6():
    s = room('S6', 'The man inside', 'ww1_lan_dem', 'nua', day=1., dau_tay=False)
    s.who('SHEN', SHEN, 850, 1, SIT, V['SHEN'])
    s.who('LAN', LAN, 1190, -1, 'stand', V['LAN'], y=770, z=1)
    s.prop('HC-PRP-064', 1190, 715, z=3, scale=1.9, chi='mang', tay=0., uot=0.)
    s.shot('WS', at=(1020, 640, 1.2), cam=PUSH, lines=[('KE', 'By late afternoon the wall was half built. Then Lan looked over it, and put down her trowel.', dict(wait=.6))], sfx=[(.4, TROWEL, 0), (2., TROWEL, 0)], post=.4)
    s.talk(('LAN', 'Come out of there.', dict(emo='worried', post=.5)),
           ('SHEN', 'Somebody has to look after it.', dict(emo='calm')),
           ('LAN', 'It will be sealed. Nobody can steal it. Nobody can read it either. What exactly would you be doing?', dict(emo='angry', post=.5)),
           ('SHEN', 'Being here.', dict(emo='sad', tone='quiet', post=.9)),
           ('LAN', 'I build walls, Master Shen. I do not bury people. If I finish this one, I will never get my hands clean.', dict(emo='sad', tone='quiet', post=1.8)),
           ('SHEN', 'You will have to help me up. My leg has gone to sleep.', dict(emo='tired', post=.6)),
           ('LAN', 'You would have made a terrible ghost.', dict(emo='smile', post=1.)), wide=None, every=9)
    s.music(LOSS, -9, t0='S3', fade_in=1.5)
    return s


def s7():
    s = wall('S7', 'So I can find it', 'do', look='med_lang_chieu', bui_xa=1.)
    s.shot('WS', at=(1200, 650, 1.2), cam=PUSH, lines=[('KE', 'At sunset there was one hole left. Mei put her arm through it, and pressed her hand against the wet wall, from the inside.', dict(wait=.5))], do=[(3., 'MEI', 'gesture', 'HC-MOT-030')], sfx=[(1., TROWEL, 0), (5., TROWEL, 2)], post=.5)
    s.shot('MCU', on='MEI', lines=[('MEI', 'I am leaving a mark. So it is easy to find.', dict(wait=.3))], do=[(0, 'MEI', 'emo', 'HC-MOT-063')], post=.3)
    s.shot('MCU', on='SHEN', lines=[('SHEN', 'Easy for whom?', dict(wait=.2))], do=[(0, 'SHEN', 'look', 'MEI'), (0, 'SHEN', 'emo', 'HC-MOT-056')], post=.3)
    s.shot('MS', on=['MEI', 'LAN'], lines=[('MEI', 'For me. When we have finished being afraid, I am going to open it.', dict(wait=.3))], do=[(0, 'MEI', 'face', -1), (0, 'MEI', 'look', 'SHEN')], sfx=[('L0e', DRUM, 0)], post=1.4)
    s.amb(DRUM, -10)
    s.music(TENSE, -7, fade_in=1.)
    return s


def s8():
    s = cliff('S8', 'What came out of the dust', None, 'dem', look='cq_dem_vay')
    s.who('SHEN', SHEN, 1180, -1, 'stand', V['SHEN'])
    s.who('LAN', LAN, 1330, -1, 'stand', V['LAN'])
    s.who('MEI', MEI, 1040, -1, 'stand', V['MEI'])
    s.prop('HC-PRP-061', 430, 902, z=1, so=2, t0='S1')
    s.who('MAN', FOLK, 860, 1, 'stand', 'EN-09', hidden=True)
    s.shot('WS', at=(960, 600, 1.05), dur=3.6, cam=PUSH, sfx=[(.4, DRUM, 4), (1.6, DRUM, 4), (2.6, DRUM, 4)])
    s.tell('That night the drums came right up to the gate. They were feet. Forty camels, and a man who sold salt.', 'WS', at=(800, 620, 1.12), do=[(0, 'MAN', 'show')], sfx=[(.4, CAMEL, 2), (3.4, CAMEL, 0)], post=.6)
    s.talk(('MAN', 'Evening. Why has everybody gone so pale?', dict(emo='smile', to='SHEN', hear='surprised', post=.9)),
           ('LAN', 'We have just bricked up a library. Because of you.', dict(emo='tired', to='MAN', post=.5)),
           ('MAN', 'I could come back tomorrow.', dict(emo='worried', to='LAN', post=1.2)), wide=None, every=9)
    return s


def s9():
    s = Sc('S9', 'What soldiers like', 'HC-BG-016', 'med_lang_chieu', 'hut')
    s.who('GRAN', GRAN, 1530, -1, SIT, V['GRAN'])
    s.who('SOLDIER', 'HC-CHR-049', 1240, 1, SIT, V['SOLDIER'])
    s.who('YOUNG', 'HC-CHR-021', 1050, 1, SIT, V['YOUNG'])
    s.place('Many years later', y=150)
    s.shot('WS', at=(1270, 690, 1.35), cam=PUSH, lines=[('GRAN', 'So there you are. That is why we did it. We were afraid.', dict(wait=1.))], do=[(0, 'GRAN', 'emo', 'HC-MOT-051')], post=.4)
    s.talk(('SOLDIER', 'Quite right too! The enemy is coming, you hide the valuables!', dict(emo='smile', to='GRAN')),
           ('YOUNG', 'It is good tactics, that is.', dict(emo='smile', to='GRAN')),
           ('GRAN', 'I did say that the enemy never came.', dict(emo='doubt', to='SOLDIER')),
           ('SOLDIER', 'Because you hid it so well!', dict(emo='firm', to='GRAN', post=.7)),
           ('GRAN', 'Soldiers. Give them a war, and they are as happy as children.', dict(emo='calm', to=(1800, 700), tone='quiet', frame='CU', post=1.2)), wide=None, every=9)
    s.amb(FIRE, -6).amb(POT, -12)
    return s.cut('page')


def s10():
    s = morning('S10', 'The second answer', 'nau', ('sad', 'calm'))
    s.text('The second answer', .3, 'S1', y=150, size=64, c='#f3e2bd')
    s.shot('WS', at=(960, 600, 1.05), cam=PUSH, lines=[('KE', 'It is morning. The same monk. The same bucket. There is no dust on the road at all.', dict(wait=1.))], sfx=[(.5, CLAP, 0), (2.5, CLAP, 0), (4.5, CLAP, 0)], post=.5)
    s.talk(('SHEN', 'It has to be finished by sunset.', dict(emo='sad', tone='quiet', to='LAN')),
           ('LAN', 'The plaster will be. I am not so sure about the people.', dict(emo='calm', tone='quiet', to='SHEN', post=.4)),
           ('MEI', 'Why does it have to be today?', dict(emo='calm', to='SHEN', do=[(0, 'MEI', 'face', -1)])),
           ('SHEN', 'Because tomorrow does not belong to us.', dict(emo='tender', tone='quiet', to='MEI', post=1.4)), wide=None, every=9)
    s.music(THREE, -7, fade_in=1.)
    return s


def s11():
    s = Sc('S11', 'Old paper', 'HC-BG-041', 'cq_kho_thoc', 'hall')
    s.who('SHEN', SHEN, 1060, -1, 'write_knee', V['SHEN'])
    s.prop(STOOL, 1064, z=-6, cao=93, w=100)
    s.who('MEI', MEI, 790, 1, SIT, V['MEI'])
    s.prop('HC-PRP-063', 1330, 902, z=1, scale=.8, chi='dong', cao=.6)
    s.prop('HC-PRP-063', 940, 880, z=6, scale=1.1, chi='bai')
    s.shot('WS', at=(960, 680, 1.3), cam=PUSH, lines=[('KE', 'In this one, nobody is coming. The books are just old. The mice had been in. Shen was mending a page that he had already mended six times.', dict(wait=.5))], sfx=[(1., PAPER, 0), (4., BRUSH, -2)], post=.4)
    s.talk(('SHEN', 'There is more of me in it now than of the book.', dict(emo='tired', post=.6)),
           ('MEI', 'If it is broken, why don’t you throw it away?', dict(emo='doubt')),
           ('SHEN', 'When your grandmother was ill, did you throw her away?', dict(emo='calm', post=.4)),
           ('MEI', 'No. But she could feel things.', dict(emo='doubt', post=.5)),
           ('SHEN', 'Write your name on a piece of paper. Now tear it in half.', dict(emo='calm', post=1.6)),
           ('MEI', 'I don’t want to.', dict(emo='worried', tone='quiet', post=.7)),
           ('SHEN', 'No. Nor do I.', dict(emo='tender', tone='quiet', post=1.2)), wide=None, every=9)
    s.amb('HC-SFX-179', -8)
    return s


def s12():
    s = cliff('S12', 'Good for shoes', 'nau', 'ngay')
    s.who('VANDAK', VANDAK, 830, 1, 'stand', V['VANDAK'], hold=SHEET)
    s.who('SHEN', SHEN, 1130, -1, 'stand', V['SHEN'])
    s.who('MEI', MEI, 1310, -1, 'stand', V['MEI'])
    s.prop('HC-PRP-063', 620, 902, z=1, scale=.55, chi='dong', cao=.5)
    s.shot('WS', at=(960, 640, 1.15), cam=PUSH, lines=[('KE', 'Vandak was there as well. This time he was not running from anything. He was shopping.', dict(wait=.5))], sfx=[(1., PAPER, 0)], post=.4)
    s.talk(('VANDAK', 'Excellent paper. I put some in my shoes, look. It will last me all the way to the capital.', dict(emo='smile', to='SHEN', hear='surprised', post=.6)),
           ('SHEN', 'It is not for sale.', dict(emo='firm', to='VANDAK')),
           ('VANDAK', 'My friend, everything old is for sale. That is what old means.', dict(emo='smile', to='SHEN', post=.5)),
           ('SHEN', 'Somebody wrote that when her son was ill. You are walking on it.', dict(emo='sad', to='VANDAK', post=1.2)),
           ('VANDAK', 'Ah. I did wonder why my feet were so heavy.', dict(emo='worried', to='SHEN', post=.7)), wide=None, every=9)
    s.shot('MS', on=['VANDAK', 'SHEN'], lines=[('KE', 'He sat down in the road, and took off his shoes.', dict(wait=.6))], do=[(.8, 'VANDAK', 'base', SIT), (1., 'VANDAK', 'drop', 'f'), (1.4, 'SHEN', 'base', KNEEL)], sfx=[(1.6, CLOTH, 0)], post=1.2)
    s.music(COMIC, -9, t0='S1', t1='S3', fade_in=.6)
    return s


def s13():
    s = Sc('S13', 'Who died', 'HC-BG-016', 'cq_som_mai', 'hut')
    s.who('LI', LI, 1030, 1, 'stand', V['LI'], hold={'n': 'HC-PRP-018'})
    s.who('WIFE', FOLK, 1320, -1, 'stand', 'EN-18')
    s.who('M1', FOLK, 1540, -1, 'stand')
    s.shot('WS', at=(1130, 660, 1.2), cam=PUSH, lines=[('KE', 'You cannot have a funeral without food. So Mrs. Li, who organised everything in that town, went from door to door.', dict(wait=.5))], sfx=[(.5, POT, 0), (3.6, KNOCK, -4)], post=.3)
    s.talk(('WIFE', 'Oh, Mrs. Li. I am so sorry. Who died?', dict(emo='sad', to='LI')),
           ('LI', 'Some paper.', dict(emo='calm', to='WIFE', hear='doubt', post=1.2)),
           ('WIFE', 'Was it... old?', dict(emo='doubt', to='LI')),
           ('LI', 'Three hundred.', dict(emo='firm', to='WIFE')),
           ('WIFE', 'Well. That is a good age.', dict(emo='calm', to='LI', post=.6)),
           ('LI', 'It is. Are you giving dumplings, or money?', dict(emo='firm', to='WIFE', post=1.)), wide=None, every=9)
    s.amb(FIRE, -7)
    s.music(COMIC, -7, fade_in=1.)
    return s


def s14():
    s = cliff('S14', 'Not a holy book', 'nau', 'ngay')
    s.crowd([FOLK], 6, 130, 640, 876, 896, ['HC-MOT-016', 'HC-MOT-010'], faces=1, seed=14, s0=.9, s1=1., dim=.06)
    s.who('WOMAN', FOLK, 850, 1, 'stand', V['WOMAN'], hold=SHEET)
    s.who('SHEN', SHEN, 1130, -1, 'stand', V['SHEN'])
    s.who('MEI', MEI, 1290, -1, 'stand', V['MEI'])
    s.who('LAN', LAN, 1540, -1, 'stand', V['LAN'], hold=SHEET)
    s.shot('WS', at=(960, 620, 1.08), cam=SLIDE, lines=[('KE', 'With every dumpling came a piece of paper. Old debts, paid. Old letters. Somebody brought the homework of a boy who had not grown up.', dict(wait=.6))], sfx=[(1., PAPER, 0), (3.4, PAPER, 0), (6., PAPER, 0)], post=.7)
    s.talk(('WOMAN', 'It is not a holy book, sir. It is only a letter. But I cannot throw it away.', dict(emo='sad', to='SHEN', post=.4)),
           ('SHEN', 'Put it in here. Nobody will ask it for its papers.', dict(emo='tender', to='WOMAN', post=1.1)), wide=None, every=9)
    s.talk(('MEI', 'What are you putting in, Mama?', dict(emo='doubt', to='LAN', do=[(0, 'MEI', 'face', 1)])),
           ('LAN', 'Paper.', dict(emo='firm', to='MEI', tone='quiet', post=.8)),
           ('MEI', 'What kind of paper?', dict(emo='doubt', to='LAN')),
           ('LAN', 'The kind that goes in there.', dict(emo='worried', to='MEI', tone='quiet', post=1.6)), wide=None, every=9)
    s.music(NAMES, -7, fade_in=1.)
    return s


def s15():
    s = room('S15', 'The funeral', 'med_lang_chieu', 'mo', day=.9)
    s.crowd([FOLK], 5, 180, 640, 872, 892, [KNEEL, 'HC-MOT-016'], faces=1, seed=15, s0=.9, s1=1., dim=.12)
    s.who('VANDAK', VANDAK, 820, 1, 'stand', V['VANDAK'], hold=ROLL)
    s.who('LI', LI, 1080, -1, 'stand', V['LI'])
    s.who('SHEN', SHEN, 1400, -1, 'formal', V['SHEN'])
    s.prop('HC-PRP-063', 1580, 900, z=-1, scale=.7, chi='dong')
    s.shot('WS', at=(960, 640, 1.1), cam=PUSH, lines=[('KE', 'They carried each book in with both arms, the way you carry somebody very old. Vandak did it barefoot.', dict(wait=1.))], sfx=[(.6, CLAP, -2), (2.6, CLAP, -2), (4.6, CLAP, -2)], post=.7)
    s.talk(('VANDAK', 'Where I come from, there are people who bury old books too. In a proper graveyard.', dict(emo='calm', tone='quiet', to='LI')),
           ('LI', 'Do they? How civilised.', dict(emo='surprised', tone='quiet', to='VANDAK', post=.4)),
           ('VANDAK', 'We also put them in our shoes. It is a large country.', dict(emo='calm', tone='quiet', to='LI', post=1.2)), wide=None, every=9)
    s.amb(CLAP, -12)
    s.music(NAMES, -7, fade_in=1.)
    return s


def s16():
    s = wall('S16', 'Afraid of the dark', 'nau', look='med_lang_chieu')
    s.shot('WS', at=(1200, 650, 1.2), cam=PUSH, lines=[('KE', 'At sunset there was one hole left. And Mei put her arm through it, and pressed her hand against the wet wall, from the inside.', dict(wait=.5))], do=[(3., 'MEI', 'gesture', 'HC-MOT-030')], sfx=[(1., TROWEL, -2), (5., TROWEL, 0)], post=.5)
    s.shot('MCU', on='MEI', lines=[('MEI', 'I am leaving a hand. So the paper is not scared of the dark.', dict(wait=.3))], do=[(0, 'MEI', 'emo', 'HC-MOT-062')], post=.4)
    s.shot('MCU', on='SHEN', lines=[('SHEN', 'Yes. That is what children do. They are frightened on behalf of other people.', dict(wait=.3))], do=[(0, 'SHEN', 'look', 'MEI'), (0, 'SHEN', 'emo', 'HC-MOT-062')], post=.6)
    s.shot('MCU', on='LAN', lines=[('LAN', 'Are you finished? The plaster is drying.', dict(wait=.3))], do=[(0, 'LAN', 'emo', 'HC-MOT-056'), (0, 'LAN', 'look', (900, 700))], post=1.2)
    s.music(THREE, -6, fade_in=1.)
    return s


def s17():
    s = cliff('S17', 'What monks like', None, 'ngay', look='med_lang_chieu')
    s.who('GRAN', GRAN, 1130, -1, SIT, V['GRAN'])
    s.who('MONK', SHEN, 850, 1, KNEEL, V['MONK'])
    s.who('MONKB', SHEN, 660, 1, KNEEL)
    s.who('MONKC', SHEN, 480, 1, KNEEL)
    s.place('Some years after that')
    s.shot('WS', at=(860, 670, 1.25), cam=PUSH, lines=[('GRAN', 'So there you are. That is why we did it. Out of respect.', dict(wait=1.))], do=[(0, 'GRAN', 'emo', 'HC-MOT-051')], post=.5)
    s.talk(('MONK', 'That is the most beautiful thing I have ever heard.', dict(emo='tears', to='GRAN')),
           ('GRAN', 'Isn’t it? I nearly cried myself, and I was making it up as I... as I remember it.', dict(emo='smile', to='MONK', hear='doubt', post=.8)),
           ('MONK', 'And what should we learn from it?', dict(emo='calm', to='GRAN')),
           ('GRAN', 'Buy proper shoes.', dict(emo='calm', to='MONK', post=1.)), wide=None, every=9)
    s.shot('CU', on='GRAN', lines=[('GRAN', 'There is just one thing it does not explain. If it was a funeral, why were my mother’s hands shaking?', dict(wait=.8, tone='quiet'))], do=[(0, 'GRAN', 'look', (1000, 860)), (0, 'GRAN', 'emo', 'HC-MOT-061')], post=1.8)
    return s.cut('page')


def s18():
    s = morning('S18', 'The third answer', 'xanh', ('worried', 'afraid'))
    s.who('LI', LI, 1700, -1, 'stand', V['LI'], hidden=True)
    s.text('The third answer', .3, 'S1', y=150, size=64, c='#cfe4ee')
    s.shot('WS', at=(960, 600, 1.05), cam=PUSH, lines=[('KE', 'It is morning. The same bucket. This time, do not watch the monk. Watch the plasterer.', dict(wait=1.))], do=[(3., 'LAN', 'face', 1), (4.4, 'LAN', 'face', -1)], sfx=[(.8, STIR, -2), (3., STIR, -2)], post=.5)
    s.shot('MCU', on='LAN', lines=[('SHEN', 'It has to be finished by sunset.', dict(wait=.3)), ('LAN', 'The plaster will be. I am not so sure about the people.', dict(wait=.8, tone='quiet'))], do=[(0, 'LAN', 'emo', 'HC-MOT-057'), (.3, 'LAN', 'look', (300, 600))], sfx=[(.6, HEART, -4)], post=.6)
    s.shot('MS', on=['LAN', 'LI'], lines=[('LI', 'He is on the road. Keep mixing, girl.', dict(wait=.8, tone='quiet'))], do=[(0, 'MEI', 'hide'), (0, 'LI', 'show'), (0, 'LI', 'move', 1440), (.4, 'LAN', 'face', 1), (0, 'LI', 'emo', 'HC-MOT-063')], sfx=[(.2, FEET, 0)], post=1.2)
    s.music(TENSE, -8, fade_in=1.)
    return s


def s19():
    s = Sc('S19', 'Fifteen women', 'HC-BG-017', 'ww1_lan_dem', 'hut', bg_opts=dict(mam=False))
    s.who('LAN', LAN, 1030, -1, SIT, V['LAN'])
    s.who('LI', LI, 740, 1, SIT, V['LI'])
    s.who('MEI', MEI, 1240, -1, DOWN, V['MEI'])
    s.prop('HC-PRP-063', 885, 884, z=6, chi='bai')
    s.place('Three nights earlier', y=150)
    s.shot('WS', at=(960, 700, 1.35), cam=PUSH, lines=[('KE', 'When Lan’s husband died, he left some debts. His family paid them with a piece of paper. The piece of paper sold Mei.', dict(wait=.8))], do=[(0, 'LAN', 'emo', 'HC-MOT-054')], post=1.3)
    s.talk(('LI', 'Burn it.', dict(emo='firm', tone='quiet')),
           ('LAN', 'If I burn it, that is a crime, and they take her anyway. If nobody has it, nobody can prove anything.', dict(emo='worried', tone='quiet', post=.6)),
           ('LAN', 'It has to be lost. Paper gets lost.', dict(emo='firm', tone='quiet', frame='CU', post=.7)),
           ('LI', 'The women’s club has fifteen members. We swore to help each other with weddings, and with funerals.', dict(emo='doubt', tone='quiet')),
           ('LAN', 'Which one is this?', dict(emo='sad', tone='quiet', post=.7)),
           ('LI', 'I think fifteen women can lose one piece of paper.', dict(emo='firm', tone='quiet', post=1.4)), wide=None, every=9)
    s.amb(FIRE, -7).amb(POT, -12)
    s.music(QUIET, -7, fade_in=1.5)
    return s


def s20():
    s = Sc('S20', 'Where to hide a leaf', 'HC-BG-041', 'cq_dem_vay', 'hall')
    s.who('SHEN', SHEN, 1120, -1, SIT, V['SHEN'])
    s.who('LI', LI, 830, 1, KNEEL, V['LI'])
    s.who('LAN', LAN, 610, 1, KNEEL, V['LAN'])
    s.vfx('HC-VFX-084', 975, 896, z=2, scale=.22)
    s.prop('HC-PRP-063', 1420, 902, z=-1, scale=.8, chi='dong')
    s.shot('WS', at=(960, 690, 1.3), dur=2.6, cam=PUSH)
    s.talk(('SHEN', 'You want me to wall up an entire library. For one piece of paper.', dict(emo='surprised', to='LI', post=.5)),
           ('LI', 'For one little girl, sir.', dict(emo='firm', to='SHEN', post=1.4)),
           ('SHEN', 'I have been meaning to put the old books away. For years.', dict(emo='doubt', tone='quiet', to='LI', post=.6)),
           ('SHEN', 'Every one of them says the same thing, you know. Look after each other. It would be embarrassing to have read them all.', dict(emo='tired', tone='quiet', to='LI', frame='CU', post=1.)),
           ('SHEN', 'Tomorrow. Bring a bucket.', dict(emo='firm', to='LAN', post=1.3)), wide=None, every=9)
    s.music(THREE, -9, t0='S3', fade_in=1.5)
    return s


def s21():
    s = cliff('S21', 'A river of paper', 'xanh', 'ngay')
    s.crowd([FOLK], 5, 180, 560, 872, 892, ['HC-MOT-011', 'HC-MOT-016'], faces=1, seed=21, s0=.9, s1=1., dim=.08)
    s.who('VANDAK', VANDAK, 800, 1, 'stand', V['VANDAK'], hold=SHEET)
    s.who('SHEN', SHEN, 1090, -1, 'stand', V['SHEN'])
    s.who('LI', LI, 1290, -1, 'stand', V['LI'])
    s.who('LAN', LAN, 1470, 1, 'stand', V['LAN'], hold=TROWELS)
    s.shot('WS', at=(960, 620, 1.08), cam=PUSH, lines=[('KE', 'And this time, Vandak was not running, and he was not shopping. He had been hired to collect a girl.', dict(wait=.6))], sfx=[(1., PAPER, 0), (4., HEART, 0)], post=.6)
    s.talk(('VANDAK', 'I have the copy. I need the original, with the seal. I was told that the temple keeps the contracts.', dict(emo='firm', to='SHEN')),
           ('LI', 'What bad luck. They are tidying up today.', dict(emo='calm', to='VANDAK', post=.5)),
           ('VANDAK', 'I only want one sheet.', dict(emo='firm', to='SHEN')),
           ('SHEN', 'Of course. It is in there. Please, have a look.', dict(emo='calm', to='VANDAK', post=.4)),
           ('VANDAK', 'How many sheets are there?', dict(emo='worried', to='SHEN')),
           ('SHEN', 'Forty or fifty thousand. I close at sunset.', dict(emo='calm', to='VANDAK', post=.4)),
           ('VANDAK', 'Then I will come back tomorrow.', dict(emo='firm', to='SHEN')),
           ('SHEN', 'Tomorrow does not belong to us.', dict(emo='calm', to='VANDAK', post=1.4)), wide=None, every=9)
    s.shot('MCU', on='LAN', dur=2.4, do=[(0, 'LAN', 'emo', 'HC-MOT-057')], sfx=[(.2, HEART, 2), (1.2, HEART, 2)])
    s.amb(PAPER, -6)
    return s


def s22():
    s = room('S22', 'Seven', 'cq_kho_thoc', 'mo', day=1.)
    s.who('VANDAK', VANDAK, 800, -1, KNEEL, V['VANDAK'])
    s.who('MEI', MEI, 1130, -1, 'stand', V['MEI'])
    s.prop('HC-PRP-063', 640, 800, z=8, scale=.62, chi='cuon', mo=1., t0='S1', t1='S9')
    s.shot('WS', at=(960, 650, 1.15), cam=PUSH, lines=[('KE', 'He looked all afternoon. He was a careful man.', dict(wait=.6))], sfx=[(.5, PAPER, 0), (2.2, PAPER, 0)], post=.4)
    s.shot('WS', at=(740, 740, 1.7), lines=[('KE', 'Near the top, there was a small book in shaky writing. A book for a cow. There was something folded inside it.', dict(wait=.5))], do=[(5., 'VANDAK', 'emo', 'HC-MOT-059')], sfx=[(1., SCROLL, 0), (6., PAPER, 0)], post=1.)
    s.shot('MCU', on='MEI', dur=2.2, do=[(0, 'MEI', 'emo', 'HC-MOT-056')])
    s.talk(('MEI', 'Are you the man who has come for me?', dict(emo='afraid', tone='quiet', to='VANDAK', do=[(0, 'VANDAK', 'face', 1)], post=.9)),
           ('VANDAK', 'I am a man who is looking for some paper.', dict(emo='worried', to='MEI', post=.6)),
           ('VANDAK', 'How old are you?', dict(emo='calm', tone='quiet', to='MEI', do=[(0, 'VANDAK', 'face', 1)], post=.4)),
           ('MEI', 'Seven.', dict(emo='worried', to='VANDAK', post=.9)),
           ('VANDAK', 'I have a daughter who is seven.', dict(emo='tender', tone='quiet', to='MEI', post=.5)),
           ('VANDAK', 'She was seven when I left. She must be... I have been away for a long time.', dict(emo='sad', tone='quiet', to='MEI', frame='CU', post=1.5)),
           ('MEI', 'Did you find it?', dict(emo='worried', to='VANDAK', post=1.6)),
           ('VANDAK', 'No. There is too much paper.', dict(emo='smile', tone='quiet', to='MEI', post=.8)), wide=None, every=9)
    s.shot('WS', at=(820, 660, 1.25), lines=[('KE', 'He rolled the little book up tight. And he put it back, as deep as his arm would go.', dict(wait=.4))], do=[(0, 'VANDAK', 'face', -1), (1., 'VANDAK', 'gesture', 'HC-MOT-219')], sfx=[(1.4, SCROLL, 0), (4., PAPER, 2)], post=1.4)
    return s


def s23():
    s = room('S23', 'From the inside', 'cq_dem_vay', 'nua', day=1., den=False, dau_tay=True)
    s.shot('WS', at=(1140, 620, 1.2), cam=PUSH, lines=[('KE', 'At sunset, there was one hole left.', dict(wait=.8)), ('MEI', 'Why are you holding my arm so tight?', dict(wait=1.6)), ('LAN', 'It is slippery. The plaster. It is very slippery.', dict(wait=.7, tone='sad'))], sfx=[('L0e+.4', TROWEL, 0)], post=1.2)
    s.shot('WS', at=(1190, 700, 1.6), lines=[('MEI', 'Master Shen? What is my hand for?', dict(wait=.4)), ('SHEN', 'So that there is one place in there where it is written down properly. That you belong to you.', dict(wait=.6, tone='quiet'))], post=1.8)
    s.music(THREE, -6, fade_in=1.5)
    return s


def s24():
    s = room('S24', 'Dark', 'cq_dem_vay', 'kin', day=1., den=False, dau_tay=True)
    s.shot('WS', at=(1140, 640, 1.2), cam=PULL, dur=5.6, sfx=[(.2, TROWEL, 4), (1.2, TROWEL, -2), (3., CRY, -6)])
    return s


def s25():
    s = Sc('S25', 'So which one is true', 'HC-BG-017', 'ww1_lan_dem', 'hut', bg_opts=dict(mam=False))
    s.who('GRAN', GRAN, 1060, -1, SIT, V['GRAN'])
    s.who('BOY', BOY, 780, 1, SIT, V['BOY'])
    s.place('Sixty-seven years later', y=150)
    s.shot('WS', at=(940, 690, 1.35), dur=3., cam=PUSH, sfx=[(.5, FIRE, 0)])
    s.talk(('BOY', 'Grandma. Which one is true?', dict(emo='doubt', to='GRAN', post=.8)),
           ('GRAN', 'Soldiers ask me, so I tell them about the enemy. Monks ask me, so I tell them about the books.', dict(emo='calm', to='BOY', post=.4)),
           ('BOY', 'And the one about the contract?', dict(emo='doubt', to='GRAN')),
           ('GRAN', 'I told that one to your mother. She was little. She had asked me if my mama loved me.', dict(emo='tender', tone='quiet', to='BOY', post=1.4)),
           ('BOY', 'That is not an answer. That is three answers.', dict(emo='firm', to='GRAN', post=.7)),
           ('GRAN', 'You are going to be a judge, and nobody will invite you to dinner.', dict(emo='smile', to='BOY', post=.6)),
           ('BOY', 'So it is all made up.', dict(emo='angry', to='GRAN')),
           ('GRAN', 'It is all true. I am just not sure that it happened.', dict(emo='calm', to='BOY', post=.7)),
           ('BOY', 'But you were there! Why did they do it?', dict(emo='worried', to='GRAN', post=.9)),
           ('GRAN', 'I was seven. Nobody tells you anything when you are seven. They were all in a hurry, and somebody was crying, and I did not ask who.', dict(emo='sad', tone='quiet', to='BOY', post=1.2)),
           ('GRAN', 'Do you know what I really remember? Give me your hand.', dict(emo='tender', tone='quiet', to='BOY', act='take', post=1.4)),
           ('GRAN', 'It was cold. The plaster. It was a hot day, and it was lovely and cold.', dict(emo='smile', tone='quiet', to='BOY', frame='CU', post=2.4)), wide=None, every=20)
    s.amb(FIRE, -5)
    s.music(HEARTH, -8, t0='S4', fade_in=2.)
    return s


def s26():
    s = room('S26', 'The inside of the wall', 'cq_dem_vay', 'kin', day=1., den=False, dau_tay=True)
    s.vfx('HC-VFX-015', 0, 0, screen=True, z=20, t0='S2', scale=1.)
    s.shot('WS', at=(700, 640, 1.2), cam=SLIDE, lines=[('KE', 'The room is real. The paper is real. The prayer for the cow is real, and so is the women’s club, and so is some very bad homework.', dict(wait=1.4))], sfx=[(2., SANDY, -6)], post=.7)
    s.shot('WS', at=(960, 600, 1.05), lines=[('KE', 'Afraid of an army, or sorry for old books, or something else entirely. The experts are still arguing, and they are enjoying it very much.', dict(wait=.5))], sfx=[(4., PAPER, -6)], post=.8)
    s.shot('WS', at=(1190, 690, 1.6), lines=[('KE', 'The hand is not real. I put that in.', dict(wait=.6))], sfx=[(.2, KNOCK, 2)], post=1.6)
    s.shot('WS', at=(1100, 580, 1.02), cam=PULL, dur=13., post=8., lines=[('KE', 'But somebody shut that door. And I think there was probably a child there, asking why.', dict(wait=.6))])
    s.text('THE END', 'E-6.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=970, size=46, c='#efe2c8')
    return s


def film():
    scenes = dress([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)], KIEU)
    return make('MED-06', 'The Hand in the Wall', scenes, voices=dict(FINDER=V['FINDER'], MEI=V['MEI'], LAN=V['LAN'], SHEN=V['SHEN']),
                names=dict(FINDER='VOICE BEHIND THE WALL', MAN='SALT SELLER', YOUNG='YOUNG SOLDIER', WIFE='NEIGHBOUR', LI='MRS. LI', GRAN='OLD MEI', BOY='GRANDSON'),
                score=[dict(id=THREE, t0='S26', t1='S26e', gain=-1, fade_in=2., fade_out=3.)],
                chapters=[('A hollow wall', 'S1'), ('The first answer', 'S2'), ('A book for a cow', 'S5'), ('What came out of the dust', 'S8'), ('The second answer', 'S10'), ('Who died?', 'S13'), ('The third answer', 'S18'), ('Too much paper', 'S21'), ('Which one is true?', 'S25')])


THUMB = dict(scene='S7', at=10., text='WHO SEALED|THIS?', side='right', zoom=1.15, dx=-190, dy=0)

SEO = dict(
    title='Why Did They Seal 50,000 Papers in a Cave? Three Answers',
    alt_titles=['The Hand in the Wall: The Sealed Library of Dunhuang', 'A Room Full of Paper, Hidden for 900 Years'],
    description="""In 1900, a man who looked after the Mogao caves near Dunhuang, in the Chinese desert, found a wall that sounded hollow. Behind it was a small room, filled almost to the ceiling with paper. It had been closed for about nine hundred years.

Who walls up a library? And why?

This film tells the same day three times. The same monk, the same plasterer, the same merchant, the same bucket. Every line means something different when you know the reason.

An animated historical short film about fear, respect, a prayer for a cow, and some very bad homework.

The background is real. The room is now known as the Library Cave. It was sealed in the early eleventh century, and it held about fifty thousand documents: holy books, contracts, letters, school exercises, a book copied by a man in his eighties for his dead cow, and the rules of a women's mutual aid club from the year 959. Scholars have several theories about why it was closed: fear of an invasion, a resting place for worn-out sacred texts, or a temple store. Nobody knows for certain.

The monk Shen, Lan, Mei, Mrs. Li, Vandak and the third reason are invented.

Which answer do you believe? Tell us in the comments.""",
    keywords=['dunhuang', 'mogao caves', 'library cave', 'silk road', 'dunhuang manuscripts', 'medieval china', 'song dynasty', 'lost library', 'history mystery', 'historical short film', 'stickman animation', 'middle ages', 'animated history', 'ancient manuscripts', 'history story'],
    hashtags=['#History', '#SilkRoad', '#Dunhuang', '#Animation'],
    playlist='Stickman Historical Cinema: The Middle Ages',
    pinned_comment='Four lines are repeated word for word in all three versions. Which version made you hear them differently?',
)
