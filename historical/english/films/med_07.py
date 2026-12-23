"""The Letter in the Mud. English film from historical/films/MED-07.film.txt. Two children put a torn birch-bark letter together, and with every piece it becomes a different kind of story."""
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from .med_01 import dress

KID, MARFA, VERA, FYODOR, FERRY, CROWD = 'HC-CHR-079', 'HC-CHR-080', 'HC-CHR-082', 'HC-CHR-081', 'HC-CHR-155', 'HC-CHR-084'
V = dict(LADA='EN-28', OLEG='EN-29', MARFA='EN-27', VERA='EN-18', FYODOR='EN-07', FERRYMAN='EN-13', COOPER='EN-09', FISH='EN-21', DAD='EN-16')
KIEU = dict(LADA='0', OLEG='1', FERRYMAN='0', FISH='8', DAD='0', WIT='6', PUPIL='5')
RAIN, ICE, LOOM, FIRE, PIG, SCRATCH, SPLASH, FEET, WIND, KNOCK, GASP, LAUGH, COIN, HORSE, SPOON, PAPER, LID, GEESE = (f'HC-SFX-{n:03d}' for n in (103, 76, 134, 131, 114, 76, 130, 37, 2, 162, 156, 154, 164, 115, 126, 73, 38, 112))
GUSLI, TENSE, SOFT, COMIC, QUIET, LOSS, HEARTH, NAMES = (f'HC-MUS-{n:03d}' for n in (34, 62, 20, 63, 19, 75, 61, 64))
SIT, KNEEL, CARVE, WEAVE = 'HC-MOT-009', 'HC-MOT-008', 'HC-MOT-085', 'HC-MOT-086'


def bit(n, side='f'):
    return {side: ('HC-PRP-065', dict(chi=n))}


def street(id, title, look, troi, mua=0., **o):
    return Sc(id, title, 'HC-BG-061', look, 'outdoor', bg_opts=dict(troi=troi, mua=mua, **o))


def home(id, title, look='ww1_lan_dem', loom=True, det=1., at=390):
    s = Sc(id, title, 'HC-BG-017', look, 'room', bg_opts=dict(mam=False)).amb(FIRE, -8)
    if loom:
        s.prop('HC-PRP-152', at, 892, z=-1, scale=.95, det=det)
    return s


def scraps(s):
    for n, x, y, r in ((1, 700, 905, -14), (2, 838, 925, 9), (3, 968, 900, 21), (4, 1092, 928, -7), (5, 1215, 904, 13), (6, 1010, 962, -24)):
        s.prop('HC-PRP-065', x, y, z=2, scale=.8, rot=r, chi=n)


def pier(id, title, look, troi='trua', **o):
    return Sc(id, title, 'HC-BG-062', look, 'outdoor', bg_opts=dict(troi=troi, **o)).amb(ICE, -8).amb(WIND, -8)


def stable(id, title, look='ww1_lan_dem'):
    return Sc(id, title, 'HC-BG-088', look, 'store')


def store(id, title, look='cq_som_mai'):
    s = Sc(id, title, 'HC-BG-011', look, 'store')
    s.prop('HC-PRP-006', 1330, 902, z=-1, scale=.9)
    s.prop('HC-PRP-018', 1470, 902, z=-1, scale=1.)
    return s


def folk(s, n, x0, x1, seed=5, y=(872, 894), bases=('HC-MOT-016', 'HC-MOT-010'), **k):
    return s.crowd([CROWD], n, x0, x1, *y, list(bases), seed=seed, s0=.88, s1=.98, dim=.1, **k)


def s1():
    s = street('S1', 'A letter in the mud', 'cq_som_mai', 'sang', 1.)
    scraps(s)
    s.shot('WS', at=(960, 800, 1.6), cam=PULL, lines=[('KE', 'Nine hundred years ago, somebody wrote a love letter on a piece of tree bark. Somebody else tore it up, and threw it in the mud.', dict(wait=.7)),
                                                      ('KE', 'It is a real letter. It was dug up in the Russian city of Novgorod, in pieces.', dict(wait=.4))], sfx=[(5., TEAR, 4)], post=.4)
    s.shot('WS', at=(960, 560, 1.), lines=[('KE', 'So this is a story about a different letter, in the same mud. And about who tore it, and why.', dict(wait=.3))], post=4.2)
    s.card('THE LETTER IN THE MUD', 'Novgorod, about the year 1100', 'E-4.2', 'E')
    s.amb(RAIN, -4)
    s.music(GUSLI, -3, fade_in=.6)
    return s


TEAR = 'HC-SFX-124'


def s2():
    s = street('S2', 'Three times he came', 'cq_som_mai', 'sang', .6)
    s.who('LADA', KID, 800, 1, 'squat', V['LADA'])
    s.who('OLEG', KID, 1080, -1, 'stand', V['OLEG'], hold=bit(1))
    s.tell('Lada was eight. Oleg was ten. They were looking for some bark to make a boat.', 'WS', at=(960, 660, 1.2), cam=PUSH, sfx=[(1., SPLASH, -2)], post=.3)
    s.talk(('OLEG', 'Three. Times. He. Came. To. The. Door.', dict(emo='surprised', to='LADA', post=.5)),
           ('LADA', 'Is that what it says, or are you doing a voice?', dict(emo='doubt', to='OLEG')),
           ('OLEG', 'I am reading it with feeling.', dict(emo='firm', to='LADA')),
           ('LADA', 'Who came? What door?', dict(emo='doubt', to='OLEG', do=[(0, 'LADA', 'base', 'HC-MOT-016')])),
           ('OLEG', 'It is torn. But if it was three times, then it is love.', dict(emo='firm', to='LADA', post=.3)),
           ('LADA', 'Your father goes to Fyodor’s door seven times a month.', dict(emo='doubt', to='OLEG')),
           ('OLEG', 'That is debt. This has a different feeling.', dict(emo='calm', to='LADA', post=1.)), wide=None, every=9)
    s.amb(RAIN, -8)
    s.music(GUSLI, -8, fade_in=1.)
    return s


def s3():
    s = home('S3', 'Tell your mother', 'med_lang_chieu')
    s.who('VERA', VERA, 640, -1, 'sit_table', V['VERA'])
    s.who('LADA', KID, 910, 1, SIT, V['LADA'])
    s.who('MARFA', MARFA, 1210, -1, 'sit_table', V['MARFA'])
    s.prop('HC-PRP-006', 640, 902, z=-1, scale=.7)
    s.prop('HC-PRP-006', 1210, 902, z=-1, scale=.7)
    s.tell('In Lada’s house there were three people, and two of them were not speaking. They had not spoken for nine years. Luckily, they had Lada.', 'WS', at=(930, 660, 1.2), cam=PUSH, sfx=[(1., LOOM, 0)], post=.3)
    s.talk(('MARFA', 'Lada. Tell your mother that the soup is salty.', dict(emo='firm', to='LADA')),
           ('LADA', 'Mama, the soup is salty.', dict(emo='tired', to='VERA', do=[(0, 'LADA', 'face', -1)])),
           ('VERA', 'Tell your grandmother that she salted it.', dict(emo='firm', to='LADA', do=[(0, 'VERA', 'face', 1)])),
           ('LADA', 'Grandma, you... Grandma, you can hear her! She is right there!', dict(emo='angry', to='MARFA', do=[(0, 'LADA', 'face', 1)])),
           ('MARFA', 'Hear who? I am old. My ears are bad.', dict(emo='calm', to='LADA', post=1.)), wide=None, every=9)
    s.amb(LOOM, -10)
    s.music(COMIC, -9, t0='S1', fade_in=.6)
    return s


def s4():
    s = street('S4', 'A letter with a limp', 'med_lang_chieu', 'chieu')
    folk(s, 6, 170, 740, seed=4, bases=(SIT, KNEEL), faces=1)
    s.who('MARFA', MARFA, 1180, -1, 'stand', V['MARFA'])
    s.who('COOPER', 'HC-CHR-029', 860, 1, SIT, V['COOPER'])
    s.who('OLEG', KID, 1010, 1, SIT, V['OLEG'])
    s.who('VERA', VERA, 1700, -1, 'stand', V['VERA'], hidden=True, hold={'n': 'HC-PRP-018'})
    s.tell('Marfa taught the whole street to write. That is why the whole street had the same handwriting, with one letter that had a bad leg.', 'WS', at=(900, 640, 1.12), cam=PUSH, sfx=[(1., SCRATCH, 2), (3.6, SCRATCH, 0)], post=.4)
    s.talk(('MARFA', 'That leg is not meant to be crooked. I broke my finger once, that is all. Write it straight.', dict(emo='firm', to='COOPER')),
           ('COOPER', 'We tried, Marfa. It looks wrong.', dict(emo='worried', to='MARFA', post=.5)),
           ('OLEG', 'Did you teach Lada’s mother too?', dict(emo='doubt', to='MARFA', do=[(0, 'OLEG', 'gesture', 'HC-MOT-196')])),
           ('MARFA', 'I have taught everybody on this street, except her. She would never even pick up the pen.', dict(emo='sad', to='OLEG', tone='quiet', post=.6)), wide=None, every=9)
    s.shot('MS', on='VERA', dur=3.2, do=[(0, 'VERA', 'show'), (0, 'VERA', 'move', 1420, dict(dur=3.)), (0, 'VERA', 'look', (900, 860))], sfx=[(.2, FEET, -4)])
    s.music(GUSLI, -9, fade_in=1.)
    return s


def s5():
    s = stable('S5', 'A list of people in love')
    s.who('LADA', KID, 800, 1, SIT, V['LADA'])
    s.who('OLEG', KID, 1090, -1, SIT, V['OLEG'])
    s.prop('HC-PRP-065', 945, 902, z=2, scale=.42, ghep=1)
    s.tell('That evening they held a meeting, and made a list of everybody who might be in love.', 'WS', at=(945, 700, 1.35), cam=PUSH, sfx=[(1., HORSE, -6)], post=.3)
    s.talk(('LADA', 'The barrel maker, and the fish lady?', dict(emo='doubt')),
           ('OLEG', 'She hates him. She threw a carp at him.', dict(emo='surprised', post=.3)),
           ('LADA', 'Well, that is why it took him three times.', dict(emo='calm', post=.4)),
           ('OLEG', 'That makes sense. Put them down.', dict(emo='firm', post=.4)),
           ('OLEG', 'Fyodor?', dict(emo='doubt')),
           ('LADA', 'Fyodor only loves money.', dict(emo='firm')),
           ('OLEG', 'Does the money love him back?', dict(emo='calm', post=.6)),
           ('LADA', 'My grandma?', dict(emo='doubt')),
           ('OLEG', 'Be serious.', dict(emo='firm', post=1.)), wide=None, every=9)
    s.music(COMIC, -8, fade_in=1.)
    return s


def s6():
    s = street('S6', 'A town made of wood', 'cq_ngay_gio', 'sang')
    s.prop('HC-PRP-129', 480, 902, z=1)
    s.who('OLEG', KID, 1050, -1, 'stand', V['OLEG'], hold=bit(2))
    s.who('LADA', KID, 780, 1, 'stand', V['LADA'])
    s.tell('A pig found the second piece.', 'WS', at=(820, 660, 1.2), cam=PUSH, sfx=[(.3, PIG, -4)], post=.4)
    s.talk(('OLEG', 'Three times he came to the door. I... burned... every... one.', dict(emo='afraid', to='LADA', post=.8)),
           ('LADA', 'Every one of what?', dict(emo='worried', to='OLEG')),
           ('OLEG', 'Every one! It just says every one!', dict(emo='afraid', to='LADA', post=.4)),
           ('LADA', 'Oleg. This whole town is made of wood.', dict(emo='afraid', to='OLEG', tone='quiet')),
           ('OLEG', 'I know what it is made of!', dict(emo='afraid', to='LADA', post=.4)),
           ('LADA', 'The houses, the walls, the street. We are standing on wood!', dict(emo='afraid', to='OLEG', post=.8)), wide=None, every=9)
    s.shot('WS', at=(960, 520, 1.), lines=[('KE', 'So it was not a love letter at all. It was a confession.', dict(wait=.6))], sfx=[(.3, FIRE, 4)], post=.8)
    s.music(TENSE, -5, t0='S1', fade_in=.6)
    return s


def s7():
    s = street('S7', 'The fire', 'cq_dem_vay', 'dem')
    s.vfx('HC-VFX-076', 1000, 902, z=-1, scale=.4, t0=0, t1='S2')
    s.who('FYODOR', FYODOR, 1170, -1, 'squat', V['FYODOR'])
    s.who('LADA', KID, 640, 1, 'stand', V['LADA'], hidden=True, hold={'n': 'HC-PRP-018'})
    s.who('OLEG', KID, 480, 1, 'stand', V['OLEG'], hidden=True)
    s.tell('So they watched. And on the second night, behind his own house, Fyodor the leather merchant was burning little pieces of bark.', 'WS', at=(960, 660, 1.2), cam=PUSH, sfx=[(1., FIRE, 0)], do=[(3., 'FYODOR', 'face', 1), (4., 'FYODOR', 'face', -1)], post=.4)
    s.shot('MS', on=['LADA', 'OLEG'], lines=[('LADA', 'Stop! In the name of the street!', dict(wait=.2, tone='shout'))], do=[(0, 'LADA', 'show'), (0, 'OLEG', 'show'), (0, 'LADA', 'move', 800, dict(gait='HC-MOT-021')), (0, 'OLEG', 'move', 640, dict(gait='HC-MOT-021')), (.2, 'LADA', 'emo', 'HC-MOT-063')], sfx=[('L0e', SPLASH, 8)], post=.8)
    s.talk(('FYODOR', 'Quiet! Shh! I am burning... my homework.', dict(emo='worried', to='LADA', tone='quiet', do=[(0, 'FYODOR', 'base', 'HC-MOT-001')], post=.7)),
           ('OLEG', 'You are fifty-two.', dict(emo='surprised', to='FYODOR')),
           ('LADA', 'You collect letters. You have a whole bag of them.', dict(emo='doubt', to='FYODOR')),
           ('FYODOR', 'I count them. Nobody ever said I read them.', dict(emo='worried', to='LADA', post=.5)),
           ('FYODOR', 'Everybody here can write, except me. I got my own name wrong. Twice, and differently.', dict(emo='sad', to='OLEG', post=.5)),
           ('FYODOR', 'If you tell anybody, I will charge you interest.', dict(emo='firm', to='LADA', post=1.)), wide=None, every=9)
    s.amb('HC-SFX-021', -10)
    s.music(COMIC, -8, t0='S1', fade_in=.6)
    return s


def s8():
    s = store('S8', 'That debt')
    s.who('FYODOR', FYODOR, 1010, -1, 'stand', V['FYODOR'], hold=bit(3))
    s.who('OLEG', KID, 730, 1, 'stand', V['OLEG'])
    s.who('LADA', KID, 560, 1, 'stand', V['LADA'])
    s.tell('The third piece was stuck to the bottom of Fyodor’s boot. He read it slowly, and with great pride.', 'WS', at=(840, 670, 1.25), cam=PUSH, post=.3)
    s.talk(('FYODOR', 'I. Never. Paid. That. Debt. Ha! I read that! Did you hear me?', dict(emo='smile', to='OLEG', post=.5)),
           ('FYODOR', 'Wait. Debt? Look at that crooked leg. That is our street’s writing. And who on our street owes me money?', dict(emo='firm', to='OLEG', post=.5)),
           ('LADA', 'Everybody, Fyodor. Everybody owes you money.', dict(emo='calm', to='FYODOR')),
           ('FYODOR', 'His father owes me the most.', dict(emo='firm', to='OLEG')),
           ('OLEG', 'My father paid you! He said so.', dict(emo='worried', to='FYODOR')),
           ('FYODOR', 'Then who wrote this?', dict(emo='firm', to='OLEG', sfx=[('L0e', COIN, 0)], post=1.2)), wide=None, every=9)
    s.music(TENSE, -8, t0='S2', fade_in=1.)
    return s


def s9():
    s = street('S9', 'Everybody did it', 'med_lang_chieu', 'chieu')
    folk(s, 5, 1330, 1780, seed=14, faces=-1)
    s.who('LADA', KID, 860, 1, 'stand', V['LADA'], hold=bit(1))
    s.who('COOPER', 'HC-CHR-029', 1130, -1, 'stand', V['COOPER'])
    s.who('FISH', CROWD, 580, 1, 'stand', V['FISH'])
    s.tell('News travels fast on a wooden street. By the afternoon, everybody had heard about a letter. And everybody was sure that it was about them.', 'WS', at=(960, 640, 1.12), cam=PUSH, sfx=[(1., KNOCK, -2), (3., FEET, 0)], post=.3)
    s.talk(('COOPER', 'All right! I took the planks! It was me!', dict(emo='worried', to='LADA')),
           ('LADA', 'I didn’t ask you anything.', dict(emo='surprised', to='COOPER')),
           ('FISH', 'My scales are a little bit heavy. They have been for years. Don’t look at me like that!', dict(emo='worried', to='LADA', do=[(0, 'LADA', 'face', -1)])),
           ('LADA', 'I only said good morning.', dict(emo='worried', to='FISH', post=.3)),
           ('FISH', 'And last winter, on fire watch, I fell asleep. Twice!', dict(emo='tears', to='LADA')),
           ('LADA', 'Please, everybody, go home.', dict(emo='tired', to='FISH', post=.3)),
           ('COOPER', 'And the chicken! The chicken was also me!', dict(emo='tears', to='LADA', do=[(0, 'LADA', 'face', 1)], post=1.)), wide=None, every=9)
    s.amb('HC-SFX-031', -12)
    s.music(COMIC, -6, fade_in=.6)
    return s


def s10():
    s = home('S10', 'Somebody in a hurry')
    s.who('VERA', VERA, 640, -1, 'sit_table', V['VERA'])
    s.prop('HC-PRP-006', 640, 902, z=-1, scale=.7)
    s.who('LADA', KID, 900, 1, 'stand', V['LADA'])
    s.who('MARFA', MARFA, 1170, -1, 'stand', V['MARFA'])
    s.shot('WS', at=(900, 670, 1.25), dur=2.6, cam=PUSH, sfx=[(.3, LOOM, 2)])
    s.talk(('LADA', 'Grandma, whose writing is this?', dict(emo='doubt', to='MARFA', do=[(0, 'LADA', 'hold', bit(2)), (.4, 'LADA', 'gesture', 'HC-MOT-028')], post=1.3)),
           ('MARFA', 'Somebody in a hurry.', dict(emo='worried', to='LADA', do=[(0, 'LADA', 'drop', 'f'), (0, 'MARFA', 'hold', bit(2))])),
           ('LADA', 'You always say you can tell anybody by their writing.', dict(emo='doubt', to='MARFA', post=.5)),
           ('MARFA', 'If a person tears up a letter, they do not want it read. Throw it away.', dict(emo='firm', tone='quiet', to='LADA', post=.5)), wide=None, every=9)
    s.shot('MS', on='VERA', lines=[('KE', 'Behind them, the loom missed one beat. Then it went on.', dict(wait=.8))], do=[(1., 'VERA', 'face', 1), (3., 'VERA', 'face', -1)], sfx=[('L0e', LOOM, 2)], post=1.2)
    s.music(QUIET, -8, fade_in=1.)
    return s


def s11():
    s = street('S11', 'Forty suspects', 'cq_ngay_gio', 'sang')
    folk(s, 6, 150, 660, seed=11, faces=1)
    s.who('FYODOR', FYODOR, 1130, -1, 'stand', V['FYODOR'], hold=bit(4))
    s.who('FISH', CROWD, 830, 1, 'stand', V['FISH'])
    s.who('OLEG', KID, 1330, -1, 'stand', V['OLEG'])
    s.who('VERA', VERA, 1580, -1, 'stand', V['VERA'], hold={'n': 'HC-PRP-018'})
    s.tell('Fyodor made the whole street write out the same sentence. Then he compared all forty.', 'WS', at=(960, 640, 1.1), cam=PUSH, sfx=[(1., SCRATCH, 2), (2.6, SCRATCH, 2)], post=.3)
    s.talk(('FYODOR', 'One of these is going to match exactly, and... oh.', dict(emo='firm', to='FISH', hear='calm', post=.5, do=[('L0e', 'FYODOR', 'emo', 'HC-MOT-059')])),
           ('FISH', 'That one is different. That is terrible. Who did that one?', dict(emo='doubt', to='FYODOR')),
           ('FYODOR', 'Never mind that one! That one is... an example.', dict(emo='worried', to='FISH', post=.8)),
           ('OLEG', 'Excuse me. Lada’s mother hasn’t written hers.', dict(emo='calm', to='VERA', do=[(0, 'OLEG', 'face', 1), (0, 'OLEG', 'gesture', 'HC-MOT-196')])),
           ('VERA', 'I can’t read. I can’t write. Everybody knows that.', dict(emo='firm', to='OLEG', post=1.2)), wide=None, every=9)
    s.music(COMIC, -9, t1='S5', fade_in=.6)
    return s


def s12():
    s = home('S12', 'Twelve', 'cq_som_mai')
    s.who('VERA', VERA, 700, 1, 'stand', V['VERA'])
    s.who('LADA', KID, 980, -1, 'stand', V['LADA'])
    s.prop('HC-PRP-018', 1210, 902, z=1, scale=1.1)
    s.prop('HC-PRP-065', 1212, 862, z=3, scale=.5, rot=-8, chi=4)
    s.tell('Some wool was delivered. There was a label on the basket. Lada happened to be watching her mother’s eyes.', 'WS', at=(930, 670, 1.25), cam=PUSH, do=[(1.6, 'VERA', 'look', (1190, 860)), (4., 'VERA', 'look', (1240, 880))], post=.5)
    s.talk(('VERA', 'It says twelve. There are eleven.', dict(emo='calm', to='LADA', post=.8)),
           ('LADA', 'Mama? You read that.', dict(emo='surprised', to='VERA')),
           ('VERA', 'I looked in the basket.', dict(emo='firm', to='LADA', post=.3)),
           ('LADA', 'It is still tied shut, with string.', dict(emo='doubt', to='VERA', post=1.)),
           ('VERA', 'Eat your soup.', dict(emo='worried', to='LADA', post=1.2)), wide=None, every=9)
    s.amb(LOOM, -14)
    return s


def s13():
    s = pier('S13', 'Before the ice breaks', 'ww1_ben_cang')
    s.who('OLEG', KID, 800, 1, 'stand', V['OLEG'], hold=bit(4))
    s.who('LADA', KID, 1060, -1, 'stand', V['LADA'])
    s.shot('WS', at=(930, 620, 1.1), cam=PUSH, lines=[('KE', 'The fourth piece was in a horse brush, down by the river. And it turned everything around again.', dict(wait=.6))], sfx=[(1., ICE, 4)], post=.3)
    s.talk(('OLEG', 'He will be back, before the ice breaks.', dict(emo='surprised', to='LADA', post=.8)),
           ('LADA', 'Oleg! He wrote that! It was letters! Somebody burned his letters!', dict(emo='surprised', to='OLEG', post=.5)),
           ('OLEG', 'So nobody burned a town.', dict(emo='calm', to='LADA', post=.5)),
           ('LADA', 'No.', dict(emo='sad', to='OLEG', tone='quiet', post=.5)),
           ('OLEG', 'We should be happy about that.', dict(emo='doubt', to='LADA', tone='quiet', post=.6)),
           ('OLEG', 'I think this is worse.', dict(emo='sad', to='LADA', tone='quiet', post=1.6)), wide=None, every=9)
    s.music(GUSLI, -6, fade_in=1.)
    return s


def s14():
    s = pier('S14', 'The ferryman remembers', 'cq_ngay_gio')
    s.who('FERRYMAN', FERRY, 1130, -1, 'stand', V['FERRYMAN'])
    s.who('LADA', KID, 850, 1, 'stand', V['LADA'])
    s.who('OLEG', KID, 690, 1, 'stand', V['OLEG'])
    s.tell('The old ferryman remembered. Ferrymen remember everybody. They have nothing else to do.', 'WS', at=(930, 640, 1.18), cam=PUSH, sfx=[(1., ICE, 2)], post=.3)
    s.talk(('FERRYMAN', 'Ilya. Had his own boat. Eleven years ago, it was, just when the ice was going.', dict(emo='calm', to='LADA')),
           ('FERRYMAN', 'Three times that boy walked up to the street with the leather shops. And three times he walked back.', dict(emo='sad', to='LADA', frame='CU', post=.5)),
           ('LADA', 'Where the leather shops are? That is our street.', dict(emo='surprised', to='FERRYMAN')),
           ('FERRYMAN', 'He had a girl’s bone hairpin in his hand. Kept turning it over, like it might say something.', dict(emo='sad', to='LADA', post=.5)),
           ('LADA', 'What did they tell him?', dict(emo='worried', to='FERRYMAN')),
           ('FERRYMAN', 'That she was not at home. He said it was a funny thing. He could hear her loom.', dict(emo='sad', to='LADA', tone='quiet', post=1.8)), wide=None, every=9)
    s.music(LOSS, -9, t0='S2', fade_in=1.5)
    return s


def s15():
    s = store('S15', 'Into whose hand', 'cq_kho_thoc')
    s.who('FYODOR', FYODOR, 1060, -1, 'stand', V['FYODOR'])
    s.who('LADA', KID, 780, 1, 'stand', V['LADA'])
    s.shot('WS', at=(920, 670, 1.25), cam=PUSH, lines=[('LADA', 'Fyodor. Did you use to carry letters?', dict(wait=.6))], do=[(0, 'LADA', 'emo', 'HC-MOT-063')], post=.4)
    s.talk(('FYODOR', 'When I was poor. I could not read a word. To me they were all the same letter.', dict(emo='calm', to='LADA')),
           ('LADA', 'And the ones from Ilya, with the boat?', dict(emo='worried', to='FYODOR', post=.4)),
           ('FYODOR', 'There were four. I put them straight into her hand.', dict(emo='firm', to='LADA')),
           ('LADA', 'Into my mama’s hand?', dict(emo='worried', to='FYODOR', post=.6)),
           ('FYODOR', 'No. Your grandmother’s. She said, the girl can’t read. I will read them to her.', dict(emo='calm', to='LADA', do=[('L0e+.2', 'FYODOR', 'emo', 'HC-MOT-056')], post=2.)), wide=None, every=9)
    return s


def s16():
    s = home('S16', 'People who cannot read', det=0.)
    s.who('LADA', KID, 840, 1, 'stand', V['LADA'])
    s.who('MARFA', MARFA, 1150, -1, 'sit_table', V['MARFA'])
    s.prop('HC-PRP-006', 1150, 902, z=-1, scale=.7)
    s.prop('HC-PRP-065', 985, 902, z=2, scale=.5, ghep=4)
    s.shot('WS', at=(960, 680, 1.3), dur=3., cam=PUSH)
    s.talk(('LADA', 'It is your writing. The leg is crooked because of your finger. Everybody else just copied it.', dict(emo='firm', to='MARFA', post=1.)),
           ('MARFA', 'I had to put it down somewhere. So I wrote it, and I hid it in your mother’s wool.', dict(emo='sad', tone='quiet', to='LADA', post=.4)),
           ('MARFA', 'It was quite safe. She can’t read.', dict(emo='sad', tone='quiet', to='LADA', frame='CU', post=.8)),
           ('LADA', 'Then who tore it up?', dict(emo='doubt', to='MARFA', post=.6)),
           ('MARFA', 'The wind. A dog. Or...', dict(emo='worried', to='LADA', post=1.2)),
           ('LADA', 'Grandma. People who can’t read don’t tear up letters.', dict(emo='firm', tone='quiet', to='MARFA', post=2.4)), wide=None, every=9)
    s.shot('MCU', on='MARFA', dur=2.8, do=[(0, 'MARFA', 'emo', 'HC-MOT-057'), (.6, 'MARFA', 'look', (390, 700))])
    return s


def s17():
    s = home('S17', 'What it said', 'cq_kho_thoc', det=0.)
    s.who('VERA', VERA, 800, 1, 'stand', V['VERA'], emo='smile')
    s.who('MARFA', MARFA, 1110, -1, 'stand', V['MARFA'], hold=bit(4))
    s.place('Eleven years earlier', y=150)
    s.shot('WS', at=(950, 660, 1.25), cam=PUSH, lines=[('KE', 'Vera was nineteen. She held out a letter, and asked her mother to read it to her.', dict(wait=.6))], post=.4)
    s.shot('CU', on='MARFA', lines=[('KE', 'The letter said, I will be back before the ice breaks. Wait for me.', dict(wait=.4))], do=[(0, 'MARFA', 'emo', 'HC-MOT-056'), (.4, 'MARFA', 'look', (1000, 820)), ('L0e', 'MARFA', 'look', 'VERA')], post=1.)
    s.talk(('MARFA', 'He says... he says not to wait.', dict(emo='worried', to='VERA', post=1.)),
           ('VERA', 'Read it again. It is so long. Is that all it says?', dict(emo='sad', to='MARFA', post=.6)),
           ('MARFA', 'People write a lot, when they only have one thing to say.', dict(emo='firm', tone='quiet', to='VERA', post=1.2)), wide=None, every=9)
    s.shot('MCU', on='VERA', dur=3.4, do=[(0, 'VERA', 'emo', 'HC-MOT-055'), (0, 'MARFA', 'drop', 'f')], sfx=[(.4, FIRE, 6)])
    s.music(LOSS, -7, t0='S1', fade_in=1.5)
    return s


def s18():
    s = Sc('S18', 'The other side of the table', 'HC-BG-012', 'cq_kho_thoc', 'room')
    s.who('MARFA', MARFA, 1300, -1, 'stand', V['MARFA'])
    s.who('COOPER', 'HC-CHR-029', 1010, 1, SIT, V['COOPER'])
    s.who('PUPIL', CROWD, 860, 1, SIT)
    s.who('VERA', VERA, 520, 1, 'sit_table', V['VERA'])
    s.prop('HC-PRP-066', 660, 902, z=2, scale=.8, chi='khung', det=.4)
    s.tell(['She did not say anything. She sat down at the far end of the schoolroom table, with her weaving. For two years.', 'From there, all the letters were upside down.'], 'WS', at=(940, 650, 1.12), cam=PUSH, sfx=[(1., SCRATCH, 0), (2.4, LOOM, -2), (4., SCRATCH, 0), (5.4, LOOM, -2)], post=.8)
    s.shot('MCU', on='VERA', lines=[('KE', 'She learned them like that. One night she went through the old ashes under the stove, and found a corner that had not burned.', dict(wait=.5))], do=[(0, 'VERA', 'look', (1100, 850)), (5., 'VERA', 'hold', bit(4))], post=.5)
    s.shot('CU', on='VERA', lines=[('VERA', 'Wait... for... me.', dict(tone='quiet', wait=.8))], do=[(0, 'VERA', 'emo', 'HC-MOT-059'), ('L0e', 'VERA', 'emo', 'HC-MOT-054')], post=1.8)
    s.tell('That was the night she stopped talking to her mother. Marfa always thought it was about the soup.', 'MS', on=['MARFA'], do=[(0, 'VERA', 'hide')], post=1.2)
    s.music(GUSLI, -8, fade_in=1.5)
    return s


def s19():
    s = street('S19', 'Every single word', 'cq_som_mai', 'sang', .8)
    s.who('FYODOR', FYODOR, 960, 1, 'stand', V['FYODOR'], hold=bit(3))
    s.who('WIT', CROWD, 760, 1, 'stand')
    s.who('OLEG', KID, 1230, -1, 'stand', V['OLEG'])
    s.who('DAD', CROWD, 1450, -1, 'stand', V['DAD'], emo='sad')
    s.tell('Meanwhile, Fyodor had taken his piece of the letter to a judge. By noon tomorrow, he would own Oleg’s house.', 'WS', at=(1080, 650, 1.18), cam=PUSH, sfx=[(1.4, KNOCK, 0)], post=.4)
    s.talk(('OLEG', 'That is not about money! You have only read a bit of it!', dict(emo='angry', to='FYODOR', tone='shout')),
           ('FYODOR', 'I read every single word! It is the first sentence I ever got right!', dict(emo='angry', to='OLEG', post=.5)),
           ('OLEG', 'You got all the words right! And you got it wrong!', dict(emo='tears', to='FYODOR', tone='shout', post=.8)),
           ('DAD', 'Leave it, son. I paid him in the spring. I didn’t get it in writing.', dict(emo='tired', to='OLEG', do=[(0, 'OLEG', 'face', 1)], post=.6)),
           ('OLEG', 'Everybody on this street writes everything down!', dict(emo='sad', to='DAD')),
           ('DAD', 'I know. I was busy that day.', dict(emo='sad', to='OLEG', tone='quiet', post=1.4)), wide=None, every=9)
    s.amb(RAIN, -8)
    s.music(TENSE, -8, fade_in=1.)
    return s


def s20():
    s = home('S20', 'Lada resigns')
    s.who('VERA', VERA, 640, 1, 'sit_table', V['VERA'])
    s.who('LADA', KID, 910, 1, SIT, V['LADA'])
    s.who('MARFA', MARFA, 1210, -1, 'sit_table', V['MARFA'])
    s.prop('HC-PRP-006', 640, 902, z=-1, scale=.7)
    s.prop('HC-PRP-006', 1210, 902, z=-1, scale=.7)
    s.shot('WS', at=(930, 660, 1.2), dur=2.4, cam=PUSH, sfx=[(.5, SPOON, 0)])
    s.talk(('MARFA', 'Lada. Tell your mother...', dict(emo='worried', to='LADA')),
           ('LADA', 'No.', dict(emo='firm', to='MARFA', post=.6)),
           ('VERA', 'Lada, tell your grandmother...', dict(emo='worried', to='LADA')),
           ('LADA', 'I have carried every word in this house since I could talk. I have stopped.', dict(emo='firm', to='VERA', do=[(0, 'LADA', 'face', -1)], post=.8)), wide=None, every=9)
    s.shot('WS', at=(930, 680, 1.3), lines=[('LADA', 'There is a gap here now. You can talk through that. Oleg loses his house tomorrow, because nobody in mine can say a sentence.', dict(wait=.8))], do=[(.2, 'LADA', 'base', 'HC-MOT-016'), (.8, 'LADA', 'move', 1700, dict(dur=6.))], sfx=[(1., FEET, 0)], post=1.)
    s.shot('MS', on=['VERA', 'MARFA'], dur=4.6, do=[(0, 'LADA', 'hide'), (.8, 'VERA', 'look', 'MARFA'), (1.6, 'MARFA', 'look', 'VERA'), (3.2, 'VERA', 'look', (640, 1000))])
    return s


def s21():
    s = street('S21', 'Out loud', 'med_lang_chieu', 'sang')
    folk(s, 6, 130, 560, seed=21, faces=1)
    folk(s, 4, 1480, 1800, seed=22, faces=-1)
    s.who('FYODOR', FYODOR, 700, 1, 'stand', V['FYODOR'])
    s.who('MARFA', MARFA, 1010, -1, 'stand', V['MARFA'])
    s.who('LADA', KID, 1230, -1, 'stand', V['LADA'])
    s.who('OLEG', KID, 1370, -1, 'stand', V['OLEG'], hold=bit(5))
    s.who('VERA', VERA, 1640, -1, 'stand', V['VERA'], z=4, hidden=True)
    s.prop('HC-PRP-065', 1120, 902, z=3, scale=.5, ghep=5, khit=1.)
    s.tell('Oleg had found the fifth piece in a sparrow’s nest. Marfa put them all together, in front of the whole street. She could have read out anything she liked.', 'WS', at=(960, 640, 1.1), cam=PUSH, sfx=[(1., GEESE, -4)], do=[(4., 'MARFA', 'look', (1120, 830))], post=1.2)
    s.shot('MCU', on='MARFA', lines=[('MARFA', 'Vera. Three times he came to the door, and I told him you were out.', dict(wait=.8)), ('MARFA', 'He sent you letters. I burned every one.', dict(wait=.8))], do=[(0, 'MARFA', 'emo', 'HC-MOT-054'), (0, 'MARFA', 'look', (1120, 830))], post=.8)
    s.shot('MS', on=['FYODOR'], lines=[('MARFA', 'He wrote that he would be back before the ice breaks. That was yours, and I took it. I never paid that debt.', dict(wait=.5))], do=[(5., 'FYODOR', 'emo', 'HC-MOT-059'), (6.4, 'FYODOR', 'gesture', 'HC-MOT-227')], post=1.)
    s.shot('CU', on='MARFA', lines=[('MARFA', 'I can only write this because you can’t read it. You don’t have to forgive me. I am...', dict(wait=.5, tone='quiet'))], do=[(0, 'MARFA', 'emo', 'HC-MOT-055')], post=2.4)
    s.talk(('FYODOR', 'You are what? There is a piece missing!', dict(emo='worried', to='MARFA', post=1.2)), wide=None, every=9)
    s.music(NAMES, -8, t0='S1', t1='S4', fade_in=1.5)
    return s


def s22():
    s = street('S22', 'The last piece', 'med_lang_chieu', 'sang')
    folk(s, 6, 130, 560, seed=21, faces=1)
    s.who('FYODOR', FYODOR, 700, 1, 'stand', V['FYODOR'])
    s.who('MARFA', MARFA, 980, 1, 'stand', V['MARFA'])
    s.who('VERA', VERA, 1700, -1, 'stand', V['VERA'], hold=bit(6))
    s.who('LADA', KID, 1480, -1, 'stand', V['LADA'])
    s.who('OLEG', KID, 1620, -1, 'stand', V['OLEG'])
    s.shot('WS', at=(1080, 640, 1.1), lines=[('KE', 'Vera had the last piece. She had kept it in the box with her shuttles.', dict(wait=1.))], do=[(.4, 'VERA', 'move', 1270, dict(gait='HC-MOT-018', dur=4.))], sfx=[(.6, FEET, -2), (4.4, LID, 0)], post=.8)
    s.talk(('VERA', 'Sorry.', dict(emo='calm', tone='quiet', to='MARFA', post=1.6)),
           ('VERA', 'It says, sorry.', dict(emo='sad', tone='quiet', to='MARFA', frame='CU', post=1.4)),
           ('MARFA', 'You are holding it upside down.', dict(emo='tears', tone='quiet', to='VERA', post=1.2)),
           ('VERA', 'I was on the other side of the table.', dict(emo='tears', tone='quiet', to='MARFA', post=2.4)), wide=None, every=9)
    s.shot('MCU', on='FYODOR', lines=[('FYODOR', 'So the debt is... an apology. I don’t know how to charge for that.', dict(wait=.6)), ('OLEG', 'And our house?', dict(wait=.4)), ('FYODOR', 'What house? I can’t even read.', dict(wait=.5))], do=[(0, 'FYODOR', 'emo', 'HC-MOT-056'), (4., 'FYODOR', 'gesture', 'HC-MOT-027')], post=1.)
    return s


def s23():
    s = home('S23', 'Nine belts', loom=False)
    s.who('MARFA', MARFA, 1130, -1, KNEEL, V['MARFA'])
    s.who('LADA', KID, 760, 1, KNEEL, V['LADA'])
    s.prop('HC-PRP-066', 945, 902, z=2, scale=1., chi='khung', soi=1., det=1., t1='S5')
    s.prop('HC-PRP-066', 1360, 902, z=1, scale=.9, chi='ruong')
    s.tell('Every year, Vera had woven her mother a new belt. She always tied it on without a word. That night, Lada saw one of them reflected in the washing water.', 'WS', at=(970, 660, 1.25), cam=PUSH, sfx=[(1., SPLASH, -4)], post=.5)
    s.talk(('LADA', 'Grandma. It is not a pattern. It is letters. They are just upside down.', dict(emo='surprised', to='MARFA', post=1.)),
           ('MARFA', 'What does it say?', dict(emo='afraid', tone='quiet', to='LADA', post=.8)),
           ('LADA', 'You read it wrong. I am waiting for you to say so.', dict(emo='sad', tone='quiet', to='MARFA', post=2.)),
           ('MARFA', 'All nine of them?', dict(emo='tears', tone='quiet', to='LADA', post=.8)), wide=None, every=9)
    s.shot('CU', on='MARFA', lines=[('MARFA', 'I taught this whole street to read. And I have been to market for nine years with that around my middle.', dict(wait=.6))], do=[(0, 'MARFA', 'emo', 'HC-MOT-238')], post=1.8)
    s.music(GUSLI, -7, t0='S1', fade_in=1.5)
    return s


def s24():
    s = home('S24', 'The same side', det=0.)
    s.who('VERA', VERA, 720, 1, 'sit_table', V['VERA'])
    s.who('MARFA', MARFA, 990, -1, 'sit_table', V['MARFA'])
    s.prop('HC-PRP-006', 720, 902, z=-1, scale=.7)
    s.prop('HC-PRP-006', 990, 902, z=-1, scale=.7)
    s.shot('WS', at=(860, 680, 1.35), dur=2.8, cam=PUSH)
    s.talk(('VERA', 'Fyodor says he is alive. He has a wife, and four children, up the river. The boat is called Vera.', dict(emo='calm', tone='quiet', to='MARFA', post=.6)),
           ('VERA', 'His wife thinks it was his grandmother’s name.', dict(emo='smile', tone='quiet', to='MARFA', post=.8)),
           ('MARFA', 'Fyodor told you this?', dict(emo='surprised', tone='quiet', to='VERA')),
           ('VERA', 'He has always known. He thought I knew. Nobody on this street ever asks. They only confess.', dict(emo='calm', tone='quiet', to='MARFA', post=.6)),
           ('MARFA', 'Are you sorry?', dict(emo='worried', tone='quiet', to='VERA', post=.8)),
           ('VERA', 'Not about the man I married. He was good. I am sorry that nobody let me choose.', dict(emo='sad', tone='quiet', to='MARFA', post=1.4)),
           ('MARFA', 'If I say anything now, I will only read it wrong.', dict(emo='sad', tone='quiet', to='VERA', post=2.)), wide=None, every=9)
    s.music(HEARTH, -9, t0='S1', fade_in=2.)
    return s


def s25():
    s = street('S25', 'Who would pick that up', 'med_lang_chieu', 'chieu')
    s.who('VERA', VERA, 800, 1, 'stand', V['VERA'], hold=bit(1))
    s.who('MARFA', MARFA, 1090, -1, 'stand', V['MARFA'])
    s.who('LADA', KID, 560, 1, 'stand', V['LADA'])
    s.who('OLEG', KID, 1400, -1, 'stand', V['OLEG'])
    s.who('FYODOR', FYODOR, 1610, -1, 'stand', V['FYODOR'])
    s.tell(['In the summer, half of the street went to school with Vera. All of her pupils wrote upside down.', 'Fyodor learned to spell his name, and showed it to people who had not asked.'], 'WS', at=(1060, 630, 1.1), cam=PUSH, sfx=[(1., 'HC-SFX-041', 0)], post=.4)
    s.talk(('MARFA', 'The soup was salty.', dict(emo='firm', to='VERA')),
           ('VERA', 'Then salt it yourself.', dict(emo='firm', to='MARFA', post=.4)),
           ('MARFA', 'I would, if somebody would pass it to me.', dict(emo='firm', to='VERA')),
           ('VERA', 'You have got two arms.', dict(emo='smile', to='MARFA', post=.5)),
           ('LADA', 'Oh, that is lovely. Listen to them.', dict(emo='smile', to='OLEG', post=.8)),
           ('OLEG', 'Are you really throwing the letter away? What if somebody finds it?', dict(emo='worried', to='VERA', do=[(0, 'VERA', 'face', 1)])),
           ('VERA', 'It is a bit of bark, Oleg. It will be gone by the next rain. Who would ever pick that up?', dict(emo='smile', to='OLEG', do=[('L0e', 'VERA', 'drop', 'f')], sfx=[('L0e+.4', SPLASH, -2)], post=1.4)), wide=None, every=9)
    s.music(GUSLI, -8, fade_in=1.)
    return s


def s26():
    s = street('S26', 'Under the boards', 'cq_som_mai', 'sang', 1.)
    scraps(s)
    s.shot('WS', at=(960, 800, 1.6), cam=PUSH, lines=[('KE', 'They have found more than a thousand letters in that mud. Shopping lists. Lawsuits. A boy’s homework. And one love letter, in strips.', dict(wait=1.))], post=.8)
    s.shot('WS', at=(960, 560, .97), cam=PULL, dur=11., post=8., lines=[('KE', 'Nobody knows who tore it. But whoever it was, they could read.', dict(wait=.6))])
    s.text('THE END', 'E-6.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(RAIN, -4)
    return s


def film():
    scenes = dress([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)], KIEU)
    return make('MED-07', 'The Letter in the Mud', scenes, names=dict(COOPER='BARREL MAKER', FISH='FISH SELLER'),
                score=[dict(id=GUSLI, t0='S26', t1='S26e', gain=1, fade_in=1.5, fade_out=3.)],
                chapters=[('A letter in the mud', 'S1'), ('Tell your mother', 'S3'), ('A town made of wood', 'S6'), ('Everybody did it', 'S9'), ('Forty suspects', 'S11'), ('Before the ice breaks', 'S13'), ('People who cannot read', 'S16'), ('Every single word', 'S19'), ('Out loud', 'S21'), ('Nine belts', 'S23')])


THUMB = dict(scene='S6', at=5., text='WHO TORE|IT UP?', side='left', zoom=1.15, dx=142, dy=0)

SEO = dict(
    title='A 900-Year-Old Love Letter, Torn Up and Thrown in the Mud',
    alt_titles=['The Letter in the Mud: A Birch Bark Mystery From Novgorod', 'Two Kids, Six Scraps of Bark and a 900-Year-Old Secret'],
    description="""Novgorod, about the year 1100. The streets are made of wood, the mud is deep, and everybody writes to everybody else, by scratching letters into birch bark.

Lada is eight and Oleg is ten. They find a torn scrap of a letter in the mud. It says: three times he came to the door. Obviously, it is a love letter. Then they find the second piece, and it is something else entirely.

An animated historical short film about gossip, homework, salty soup, and two women who have not spoken to each other for nine years.

The background is real. More than a thousand birch bark letters have been dug out of the wet clay of Novgorod. Ordinary people wrote them, women and children among them, about debts, lawsuits, shopping and family quarrels. One set is the schoolwork of a boy called Onfim. And one is a love letter, about nine hundred years old, that somebody tore into strips and threw away.

The letter in this film is invented, and so are Lada, Oleg, Marfa, Vera, Fyodor and Ilya.

At which piece did you guess who wrote it? Tell us in the comments.""",
    keywords=['novgorod', 'birch bark letters', 'birch bark manuscript', 'medieval russia', 'kievan rus', 'medieval love letter', 'onfim', 'medieval daily life', 'history mystery', 'historical short film', 'stickman animation', 'middle ages', 'animated history', 'medieval letters', 'history story'],
    hashtags=['#History', '#Medieval', '#Novgorod', '#Animation'],
    playlist='Stickman Historical Cinema: The Middle Ages',
    pinned_comment='Look at the belts. They were in the film from the start. Did you notice anything odd about the pattern?',
)
