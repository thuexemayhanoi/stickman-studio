"""The House Outside the Walls. English film from historical/films/MED-08.film.txt. A house for people with leprosy is about to be closed, because nobody in it is ill."""
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from .med_01 import dress

JOAN, WALTER, HOUSE, HUGH, GILBERT, PETER = 'HC-CHR-082', 'HC-CHR-083', 'HC-CHR-084', 'HC-CHR-156', 'HC-CHR-078', 'HC-CHR-029'
V = dict(JOAN='EN-31', ALICE='EN-20', TOM='EN-12', HUGH='EN-14', WALTER='EN-05', GILBERT='EN-10', PETER='EN-02', MAN='EN-08', GUARD='EN-06')
KIEU = dict(TOM='0', ALICE='1', HUGH='1', R2='2', R3='3', R4='4', R5='5', R6='6', R7='7', R8='8', MAN='2', GUARD='0')
CLAP, DOG, HENS, FIRE, BOIL, RAIN, FLY, FEET, WIND, MARKET, PAGE, KEYS, DOOR, SPOON, BOWL, WATER, SNOW, WOOD, BIRDS, LAUGH, COUGH, BELL = (
    f'HC-SFX-{n:03d}' for n in (77, 102, 101, 131, 128, 103, 112, 37, 2, 158, 124, 164, 26, 126, 33, 130, 119, 38, 41, 154, 8, 77))
VIELLE, TENSE, SOFT, COMIC, QUIET, LOSS, HEARTH, NAMES = (f'HC-MUS-{n:03d}' for n in (35, 62, 20, 63, 19, 75, 61, 64))
SIT, TABLE, KNEEL, STAND, FEATHER, PRACTISE = 'HC-MOT-009', 'HC-MOT-005', 'HC-MOT-008', 'HC-MOT-016', 'HC-MOT-088', 'HC-MOT-087'
SCROLL = {'f': ('HC-PRP-068', dict(chi='cuon'))}


def giles(id, title, look, troi, **o):
    return Sc(id, title, 'HC-BG-063', look, 'outdoor', bg_opts=dict(troi=troi, **o))


def town(id, title, look, troi='sang', cho=True):
    s = Sc(id, title, 'HC-BG-064', look, 'outdoor', bg_opts=dict(troi=troi, cho=cho))
    return s.amb(MARKET, -9) if cho else s.amb(WIND, -8).amb(BIRDS, -12)


def hall(id, title, look, lua=True, cua='mo', ban=False, space='hall'):
    s = Sc(id, title, 'HC-BG-029', look, space, bg_opts=dict(lua=lua, cua=cua, ban=ban))
    return s.amb(FIRE, -8) if lua else s


def rest(s, spots, base='stand', skip=()):
    """The other seven people of the house: (number, x, face)."""
    for n, x, face in spots:
        if n not in skip:
            s.who(f'R{n}', HOUSE, x, face, base, z=-6 + n * .1)
    return s


def s1():
    s = giles('S1', 'The clapper', 'cq_som_mai', 'suong')
    s.who('ALICE', HOUSE, 420, 1, 'stand', V['ALICE'], emo='worried')
    s.who('MAN', 'HC-CHR-155', 330, 1, 'stand', V['MAN'], hidden=True)
    s.who('MAN2', 'HC-CHR-020', 170, 1, 'stand', hidden=True)
    s.prop('HC-PRP-067', 1106, 716, z=3, scale=.8, held=False, gio=1.)
    s.shot('WS', at=(960, 560, 1.), lines=[('KE', 'In the Middle Ages, when people in England heard this sound, they got off the road.', dict(wait=2.2)),
                                           ('KE', 'Alice ran towards it.', dict(wait=.6))], sfx=[(.2, CLAP, 4), (5.4, CLAP, 0)], do=[('L1', 'ALICE', 'move', 900, dict(gait='HC-MOT-021', dur=2.6))], post=1.)
    s.talk(('MAN', 'Stop! That is Saint Giles! That is the leper house!', dict(emo='afraid', to='ALICE', tone='shout', do=[(0, 'MAN', 'show'), (0, 'MAN2', 'show'), (0, 'MAN', 'move', 560, dict(gait='HC-MOT-021', dur=1.4)), (0, 'ALICE', 'face', -1)])),
           ('ALICE', 'I know. I can read the sign.', dict(emo='firm', to='MAN')),
           ('MAN', 'But if you go in there, he won’t marry you!', dict(emo='worried', to='ALICE')),
           ('ALICE', 'No. Would you tell him for me?', dict(emo='smile', to='MAN', post=.8)), wide=None, every=9)
    s.shot('WS', at=(960, 540, 1.), dur=4.6, cam=PULL, do=[(0, 'ALICE', 'move', 1010, dict(dur=1.6)), (.4, 'MAN', 'move', 380, dict(gait='HC-MOT-021', dur=1.4))])
    s.card('THE HOUSE OUTSIDE THE WALLS', 'England, about the year 1330', 'E-4.2', 'E')
    s.amb(WIND, -8).amb(BIRDS, -10)
    s.music(VIELLE, -4, t0='S1', fade_in=1.)
    return s


def s2():
    s = giles('S2', 'Two questions', 'cq_som_mai', 'suong')
    s.who('JOAN', JOAN, 1130, -1, 'stand', V['JOAN'])
    s.who('TOM', HOUSE, 1430, -1, 'stand', V['TOM'])
    s.who('ALICE', HOUSE, 760, 1, 'stand', V['ALICE'])
    s.tell('The woman at the gate was called Joan. She ran the house. She always stood exactly five steps away from everybody.', 'WS', at=(1000, 640, 1.15), cam=PUSH, sfx=[(1., KEYS, 0), (3., HENS, -8)], post=.4)
    s.talk(('JOAN', 'Can you cook?', dict(emo='firm', to='ALICE')),
           ('ALICE', 'No.', dict(emo='worried', to='JOAN')),
           ('JOAN', 'Can you keep your mouth shut?', dict(emo='firm', to='ALICE', post=2.4)),
           ('JOAN', 'Good. Come in.', dict(emo='calm', to='ALICE', post=1.)), wide=None, every=9)
    s.amb(WIND, -10)
    return s


def s3():
    s = hall('S3', 'Eight healthy people', 'med_lang_chieu')
    s.prop('HC-PRP-009', 960, 902, z=2, bat=6, up=0, noi=False)
    s.prop('HC-PRP-109', 1420, 902, z=-1, scale=1.)
    s.who('TOM', HOUSE, 1090, -1, TABLE, V['TOM'])
    s.who('ALICE', HOUSE, 800, 1, TABLE, V['ALICE'])
    rest(s, ((2, 650, 1), (3, 1270, -1)), base=TABLE)
    rest(s, ((8, 500, 1), (4, 1610, -1)))
    s.tell('Alice had expected something quite different.', 'WS', at=(960, 650, 1.15), cam=PUSH, sfx=[(.6, LAUGH, 0), (1.4, SPOON, 2)], post=.3)
    s.talk(('ALICE', 'Where are the sick people?', dict(emo='doubt', to='TOM')),
           ('TOM', 'That is us. From far away, we are terribly sick.', dict(emo='calm', to='ALICE')),
           ('ALICE', 'And from close up?', dict(emo='doubt', to='TOM')),
           ('TOM', 'From close up, I am running away from my lord. And you?', dict(emo='smile', to='ALICE')),
           ('ALICE', 'From my wedding. This is the dress. I boiled it in tree bark.', dict(emo='firm', to='TOM')),
           ('TOM', 'It is very nice.', dict(emo='calm', to='ALICE', post=.6)), wide=None, every=9)
    s.tell(['There was a farm worker, a singer with debts, two widows, and a monk who had stopped being a monk.', 'Nobody ever searches a house like that. It was the safest place in England.'], 'WS', at=(960, 690, 1.35), cam=SLIDE, post=.4)
    s.talk(('ALICE', 'Whose chair is that?', dict(emo='calm', to='TOM', do=[(0, 'ALICE', 'look', (1420, 780))])),
           ('TOM', 'Old Agnes. She was the last one who really had it. She died in the winter.', dict(emo='sad', to='ALICE', tone='quiet', post=1.)), wide=None, every=9)
    s.music(COMIC, -9, t1='S5', fade_in=.6)
    return s


def s4():
    s = hall('S4', 'The rules of the house', 'ww1_van_phong', lua=False, cua='dong')
    s.prop('HC-PRP-068', 960, 902, z=2, scale=1.1, mo=.8, chung=False)
    s.who('HUGH', HUGH, 780, 1, 'stand', V['HUGH'])
    s.who('ALICE', HOUSE, 1160, -1, 'stand', V['ALICE'])
    s.tell('In the chapel, Father Hugh showed her the rules. A rich man had written them, long ago, and he had thought of everything.', 'WS', at=(960, 660, 1.25), cam=PUSH, sfx=[(1., PAGE, 0), (3., BELL, -12)], post=.3)
    s.talk(('HUGH', 'This house shall belong to... it shall belong... to...', dict(emo='tired', to=(960, 780), post=1.2, do=[('L0e', 'HUGH', 'emo', 'HC-MOT-060')])),
           ('ALICE', 'To the sick, for as long as one sick person lives in it. Father? You are asleep.', dict(emo='doubt', to='HUGH')),
           ('HUGH', 'I was praying.', dict(emo='calm', to='ALICE', post=.3)),
           ('ALICE', 'It says how many hens they get. How many candles. How many slices of bread, and how thick!', dict(emo='surprised', to=(960, 780))),
           ('HUGH', 'He was a very careful man. He only forgot one number.', dict(emo='calm', to='ALICE', tone='quiet')),
           ('ALICE', 'Which one?', dict(emo='doubt', to='HUGH', post=1.4)),
           ('ALICE', 'Father?', dict(emo='tired', to='HUGH', post=.9)), wide=None, every=9)
    s.music(COMIC, -10, fade_in=1.)
    return s


def s5():
    s = giles('S5', 'A man who counts', 'cq_ngay_gio', 'he')
    s.who('GILBERT', GILBERT, 520, 1, 'stand', V['GILBERT'])
    s.who('JOAN', JOAN, 1090, -1, 'stand', V['JOAN'])
    s.who('TOM', HOUSE, 1380, -1, 'stand', V['TOM'])
    s.shot('WS', at=(960, 600, 1.08), lines=[('KE', 'The careful man had a great-grandson. Gilbert was careful too. He measured the whole garden with his feet.', dict(wait=.4))], do=[(.3, 'GILBERT', 'move', 830, dict(gait='HC-MOT-024', dur=5.))], sfx=[(.4, FEET, 0)], post=.3)
    s.talk(('GILBERT', 'I don’t hate anybody, madam. I just think that this is a lot of smoke for a house full of dying people.', dict(emo='calm', to='JOAN')),
           ('JOAN', 'Dying people like soup.', dict(emo='firm', to='GILBERT')),
           ('GILBERT', 'No doubt. But they don’t usually grow cabbages of that size.', dict(emo='doubt', to='JOAN', do=[(0, 'GILBERT', 'look', (1500, 830))], post=.6)),
           ('GILBERT', 'If there is nobody ill in there, the land comes back to me. A doctor will be here in two weeks.', dict(emo='firm', to='JOAN', post=1.)),
           ('TOM', 'Oh, no. I was never ill in my life.', dict(emo='worried', to='JOAN', tone='quiet', post=1.)), wide=None, every=9)
    s.amb(BIRDS, -10)
    s.music(TENSE, -9, t0='S3', fade_in=1.)
    return s


def s6():
    s = Sc('S6', 'How to be ill', 'HC-BG-088', 'med_lang_chieu', 'store')
    s.who('TOM', HOUSE, 860, 1, PRACTISE, V['TOM'])
    s.who('JOAN', JOAN, 1160, -1, 'stand', V['JOAN'])
    s.who('ALICE', HOUSE, 620, 1, 'stand', V['ALICE'])
    rest(s, ((3, 470, 1), (5, 350, 1)))
    s.tell('So Joan held lessons, in the barn. Tom went first.', 'WS', at=(860, 650, 1.18), cam=PUSH, sfx=[(1.6, LAUGH, 0)], post=.2)
    s.talk(('TOM', 'Oh! Oh, my poor legs! Oh, the pain! Oh, goodbye, legs!', dict(emo='tears', to=(1000, 300), frame='MS', hear='firm', post=.6)),
           ('JOAN', 'Stop. Nobody moans. They have got dinner to cook.', dict(emo='angry', to='TOM', do=[('L0e', 'TOM', 'base', STAND)], post=.8)),
           ('JOAN', 'It does not hurt. That is the whole trouble. You can’t feel it. So you look before you touch. You check your shoes for stones.', dict(emo='firm', to='TOM', post=.5)),
           ('ALICE', 'Then how do we act it?', dict(emo='doubt', to='JOAN')),
           ('JOAN', 'Act like somebody who doesn’t want anyone to know.', dict(emo='sad', tone='quiet', to='ALICE', post=1.8)), wide=None, every=9)
    return s


def s7():
    s = hall('S7', 'Ow', 'ww1_lan_dem', cua='dong')
    s.prop('HC-PRP-022', 1050, 902, z=-1, scale=.85, lua=0., bat=0, t0='S1')
    s.who('JOAN', JOAN, 860, -1, 'stand', V['JOAN'])
    s.who('ALICE', HOUSE, 1300, -1, 'stand', V['ALICE'])
    s.tell('That night the soup boiled over. Joan took the iron pot off the fire. She used both hands, and no cloth.', 'WS', at=(1050, 660, 1.2), cam=PUSH, sfx=[(.4, BOIL, 4)], do=[(3.4, 'JOAN', 'gesture', 'HC-MOT-211')], post=.6)
    s.shot('MS', on=['JOAN', 'ALICE'], dur=2.8, do=[(0, 'JOAN', 'face', 1), (.2, 'ALICE', 'emo', 'HC-MOT-059'), (.6, 'ALICE', 'look', (1050, 800)), (1.7, 'JOAN', 'look', 'ALICE')], sfx=[(.1, WOOD, 4)])
    s.talk(('JOAN', 'Ow.', dict(emo='calm', to='ALICE', post=1.4)),
           ('ALICE', 'That was a bit late.', dict(emo='doubt', tone='quiet', to='JOAN', post=.5)),
           ('JOAN', 'I am old. Everything about me is a bit late.', dict(emo='firm', to='ALICE', post=1.4)), wide=None, every=9)
    s.music(QUIET, -8, t0='S1', fade_in=1.)
    return s


def s8():
    s = town('S8', 'One bowl a week', 'cq_ngay_gio')
    s.prop('HC-PRP-153', 1010, 902, z=1, scale=1., quai=0.)
    s.who('PETER', PETER, 1230, -1, 'stand', V['PETER'])
    s.who('JOAN', JOAN, 780, 1, 'stand', V['JOAN'], hold={'n': 'HC-PRP-018'})
    s.tell('Every Saturday, Joan walked into town and sold eggs. Then she went to the potter, and bought one bowl. The potter was her son.', 'WS', at=(980, 640, 1.18), cam=PUSH, post=.3)
    s.talk(('PETER', 'Mother, come and live with me. If you stay in that place, one day you will really catch it.', dict(emo='worried', to='JOAN')),
           ('JOAN', 'I like it there. How much is the bowl?', dict(emo='calm', to='PETER')),
           ('PETER', 'That is the fortieth this year.', dict(emo='doubt', to='JOAN')),
           ('JOAN', 'We are a big house.', dict(emo='firm', to='PETER', post=.6)), wide=None, every=9)
    s.shot('MS', on=['JOAN', 'PETER'], lines=[('KE', 'He took her hand, as he always did. And she looked down, as she always did, to see that he was holding it.', dict(wait=.5))], do=[(0, 'PETER', 'move', 990, dict(dur=1.6)), (3.6, 'JOAN', 'look', (880, 760)), (3., 'JOAN', 'emo', 'HC-MOT-062')], post=1.6)
    s.music(VIELLE, -10, fade_in=1.)
    return s


def s9():
    s = giles('S9', 'The doctor', 'cq_ngay_gio', 'he')
    s.who('WALTER', WALTER, 760, 1, 'stand', V['WALTER'])
    s.who('GILBERT', GILBERT, 500, 1, 'stand', V['GILBERT'])
    s.who('JOAN', JOAN, 1110, -1, 'stand', V['JOAN'])
    s.who('HUGH', HUGH, 1330, -1, 'stand', V['HUGH'], emo='tired')
    s.tell('The doctor was called Walter. He was very tidy, and he never took off his left glove.', 'WS', at=(920, 640, 1.15), cam=PUSH, sfx=[(1., FLY, -6)], post=.3)
    s.talk(('WALTER', 'I will need three days, a table, and a feather.', dict(emo='calm', to='JOAN')),
           ('GILBERT', 'Three days? Can’t you just look at them?', dict(emo='surprised', to='WALTER', do=[(0, 'WALTER', 'face', -1)])),
           ('WALTER', 'People looked at the mayor of Winchester, and said that he had it. He was as healthy as a horse. It nearly cost him everything.', dict(emo='firm', to='GILBERT')),
           ('WALTER', 'One wrong word from me, and a man loses his whole life. So I look for three days.', dict(emo='calm', to='GILBERT', frame='CU', post=1.)), wide=None, every=9)
    s.amb(BIRDS, -10)
    return s


def s10():
    s = hall('S10', 'The feather', 'ww1_van_phong', lua=False)
    s.prop('HC-PRP-109', 1130, 902, z=-1, flip=True)
    s.prop('HC-PRP-109', 820, 902, z=-1)
    s.who('TOM', HOUSE, 1130, -1, TABLE, V['TOM'])
    s.who('WALTER', WALTER, 820, 1, TABLE, V['WALTER'])
    s.who('HUGH', HUGH, 1400, -1, 'stand', V['HUGH'])
    s.tell('It was a simple test. You shut your eyes. If you couldn’t feel the feather, you were ill. Tom was extremely ticklish.', 'WS', at=(1050, 670, 1.25), cam=PUSH, do=[(3., 'TOM', 'gesture', FEATHER)], post=.4)
    s.talk(('WALTER', 'Do you feel anything?', dict(emo='calm', to='TOM')),
           ('TOM', 'No! Hee. No. Nothing. Hm!', dict(emo='worried', to=(980, 700), sfx=[('L0+.6', COUGH, 4)], do=[(0, 'TOM', 'gesture', FEATHER), ('L0+.6', 'HUGH', 'gesture', 'HC-MOT-207')], post=.4)),
           ('WALTER', 'I haven’t touched you yet.', dict(emo='calm', to='TOM', post=.8)),
           ('TOM', 'Oh. Well, then that was true.', dict(emo='surprised', to='WALTER', post=1.2)), wide=None, every=9)
    s.shot('MCU', on='WALTER', lines=[('KE', 'Walter wrote something down. He did not say what.', dict(wait=.5))], do=[(0, 'WALTER', 'gesture', 'HC-MOT-031')], sfx=[(.6, PAGE, 0)], post=.6)
    s.music(COMIC, -9, fade_in=.6)
    return s


def s11():
    s = giles('S11', 'Rain', 'ww2_pho_mua', 'mua')
    s.vfx('HC-VFX-004', 0, 0, z=70, screen=True, t0='S1')
    s.who('GILBERT', GILBERT, 420, 1, 'stand', V['GILBERT'])
    s.who('HUGH', HUGH, 650, 1, 'stand', V['HUGH'])
    for n, x in ((8, 1010), (3, 1140), (2, 1260), (4, 1390), (5, 1500), (6, 1620)):
        s.who(f'R{n}', HOUSE, x, -1, 'stand', z=-4)
    s.who('TOM', HOUSE, 900, -1, 'stand', V['TOM'], z=-3)
    s.tell('On the second day, they were all out in the garden, looking very ill. They had used flour for their faces, and soot for their eyes. And then it rained.', 'WS', at=(960, 600, 1.08), cam=PUSH, sfx=[(6.6, 'HC-SFX-106', -4)], post=.6)
    s.shot('WS', at=(1050, 640, 1.18), lines=[('KE', 'So they all turned their backs, at exactly the same time, and danced off into the house like ducks.', dict(wait=.7))], do=[(.2, k, 'face', 1) for k in ('TOM', 'R8', 'R3', 'R2', 'R4', 'R5', 'R6')] + [(1. + i * .15, k, 'move', x, dict(gait='HC-MOT-018', dur=4.5)) for i, (k, x) in enumerate((('TOM', 960), ('R8', 1090), ('R3', 1220), ('R2', 1340), ('R4', 1470), ('R5', 1580), ('R6', 1700)))], sfx=[(1., FEET, 0)], post=.4)
    s.talk(('GILBERT', 'Why have they all turned their backs?', dict(emo='surprised', to='TOM')),
           ('HUGH', 'It is good manners here. We never turn our backs on a guest.', dict(emo='calm', to='GILBERT', do=[(0, 'HUGH', 'face', -1)])),
           ('GILBERT', 'But they have. I am looking at their backs.', dict(emo='doubt', to='HUGH')),
           ('HUGH', 'Are you? My eyes are not what they were.', dict(emo='calm', to='GILBERT', post=1.2)), wide=None, every=9)
    s.amb(RAIN, -3)
    s.music(VIELLE, -7, t0='S1', fade_in=.6)
    return s


def s12():
    s = hall('S12', 'Nine words', 'ww1_lan_dem', cua='dong', space='room')
    s.who('WALTER', WALTER, 1130, -1, 'write_knee', V['WALTER'])
    s.prop('HC-PRP-109', 1130, 902, z=-1, flip=True)
    s.who('ALICE', HOUSE, 830, 1, 'stand', V['ALICE'])
    s.prop('HC-PRP-153', 985, 846, z=2, scale=.7, chi='bat', men=.8)
    s.prop('HC-PRP-006', 985, 902, z=1, scale=.55)
    s.tell('That night, Alice took him some soup. His book was open. She saw nine names, and after each name, the same word. Healthy.', 'WS', at=(980, 680, 1.3), cam=PUSH, do=[(3., 'ALICE', 'look', (1090, 780)), (6., 'ALICE', 'emo', 'HC-MOT-057')], post=.5)
    s.shot('MCU', on='WALTER', lines=[('KE', 'He did not cover it. He drank the soup straight down, while it was still steaming.', dict(wait=.4))], do=[(0, 'WALTER', 'base', TABLE)], sfx=[(2.6, SPOON, 0)], post=.6)
    s.talk(('ALICE', 'Sir? That is very hot.', dict(emo='worried', to='WALTER', post=1.)),
           ('WALTER', 'Yes. So it is. Hot.', dict(emo='worried', to='ALICE', post=.8)),
           ('ALICE', 'You are the second person in this house who says that a bit late.', dict(emo='doubt', tone='quiet', to='WALTER', post=.8)),
           ('WALTER', 'You notice a great deal. Have you ever thought of becoming a doctor?', dict(emo='calm', to='ALICE', post=1.2)), wide=None, every=9)
    s.amb(RAIN, -10)
    s.music(QUIET, -8, t0='S1', fade_in=1.)
    return s


def s13():
    s = hall('S13', 'Two people who know', 'ww1_lan_dem', cua='dong', space='room')
    s.who('JOAN', JOAN, 860, 1, 'stand', V['JOAN'])
    s.who('WALTER', WALTER, 1140, -1, 'stand', V['WALTER'])
    s.shot('WS', at=(980, 670, 1.25), cam=PUSH, lines=[('KE', 'At midnight, he came down for water. The kettle slipped. Boiling water went over her hand, and over his glove.', dict(wait=.5))], sfx=[(4.4, WATER, 6)], post=1.4)
    s.shot('MS', on=['JOAN', 'WALTER'], lines=[('KE', 'Neither of them made a sound.', dict(wait=1.2))], do=[(.2, 'JOAN', 'look', (1010, 760)), (.2, 'WALTER', 'look', (990, 760)), ('L0e', 'JOAN', 'look', 'WALTER'), ('L0e+.8', 'WALTER', 'look', 'JOAN')], post=2.2)
    s.talk(('JOAN', 'How long?', dict(emo='calm', tone='quiet', to='WALTER', post=.8)),
           ('WALTER', 'Six years. And you?', dict(emo='sad', tone='quiet', to='JOAN', post=.6)),
           ('JOAN', 'Eleven. You hide yours in a glove. I hide mine in an apron.', dict(emo='calm', tone='quiet', to='WALTER', post=.8)),
           ('WALTER', 'I am the man who tells everybody else that they are healthy. Don’t you find that funny?', dict(emo='fading_smile', tone='quiet', to='JOAN', post=.4)),
           ('JOAN', 'Yes. But you go first.', dict(emo='smile', tone='quiet', to='WALTER', post=2.)), wide=None, every=9)
    return s


def s14():
    s = hall('S14', 'Tomorrow is Saturday', 'ww1_lan_dem', cua='dong', space='room')
    s.prop('HC-PRP-109', 860, 902, z=-1)
    s.prop('HC-PRP-109', 1140, 902, z=-1, flip=True)
    s.who('JOAN', JOAN, 860, 1, TABLE, V['JOAN'])
    s.who('WALTER', WALTER, 1140, -1, TABLE, V['WALTER'])
    s.shot('WS', at=(1000, 690, 1.35), dur=2.4, cam=PUSH)
    s.talk(('WALTER', 'I can’t lie for them. There are forty people out there who were called lepers, and were not. All they have is a piece of paper with my name on it.', dict(emo='sad', to='JOAN')),
           ('WALTER', 'If I sign one lie, those forty papers are worth nothing.', dict(emo='firm', to='JOAN', post=.6)),
           ('JOAN', 'Then the house is finished. Unless somebody in it is really ill.', dict(emo='calm', to='WALTER', post=1.)),
           ('WALTER', 'You are not on my list. You are the housekeeper. I only look at people on the list.', dict(emo='worried', tone='quiet', to='JOAN', post=.8)),
           ('JOAN', 'If I say it, I can never walk into that town again.', dict(emo='sad', tone='quiet', to='WALTER', frame='CU', post=.8)),
           ('WALTER', 'No.', dict(emo='sad', tone='quiet', to='JOAN', post=.8)),
           ('JOAN', 'When is the last day?', dict(emo='calm', to='WALTER')),
           ('WALTER', 'It can be Sunday. Tomorrow is Saturday. I believe that you have eggs to sell.', dict(emo='tender', to='JOAN', post=2.)), wide=None, every=9)
    s.music(LOSS, -10, t0='S4', fade_in=2.)
    return s


def s15():
    s = town('S15', 'The last market', 'med_lang_chieu')
    s.prop('HC-PRP-153', 1010, 902, z=1, scale=1., quai=0.)
    s.who('PETER', PETER, 1190, -1, TABLE, V['PETER'])
    s.prop('HC-PRP-006', 1190, 902, z=-1, scale=.7)
    s.who('JOAN', JOAN, 780, 1, 'stand', V['JOAN'], emo='tender')
    s.who('ALICE', HOUSE, 470, 1, 'stand', V['ALICE'], emo='sad')
    s.tell('That Saturday she said good morning to every single person in the market. Then she sat and watched her son work, for longer than usual.', 'WS', at=(900, 640, 1.15), cam=PUSH, do=[(4., 'JOAN', 'base', KNEEL)], sfx=[(1., WOOD, 0)], post=.6)
    s.talk(('JOAN', 'Next week, make me a bowl with handles.', dict(emo='tender', to='PETER')),
           ('PETER', 'Handles? Who puts handles on a bowl?', dict(emo='smile', to='JOAN')),
           ('JOAN', 'Some people hold a thing, and don’t know that they are holding it.', dict(emo='calm', to='PETER', post=.8)),
           ('PETER', 'You are strange today. Give me your hand, I will help you up.', dict(emo='tender', to='JOAN', post=.4)), wide=None, every=9)
    s.shot('CU', on='JOAN', lines=[('KE', 'He took her hand. This time she did not look down. She shut her eyes, and tried to remember it.', dict(wait=.5))], do=[(0, 'JOAN', 'base', STAND), (2.6, 'JOAN', 'emo', 'HC-MOT-055')], post=2.2)
    s.shot('MCU', on='ALICE', dur=2.6, do=[(0, 'ALICE', 'emo', 'HC-MOT-055')])
    s.music(VIELLE, -9, fade_in=1.5)
    return s


def s16():
    s = town('S16', 'A stone in the shoe', 'cq_ngay_gio', cho=False)
    s.who('JOAN', JOAN, 1650, -1, 'sit_table', V['JOAN'], z=4)
    s.who('ALICE', HOUSE, 1380, 1, KNEEL, V['ALICE'], z=4)
    s.tell('Halfway home there is a big stone. Joan sat down, and Alice took a pebble out of her shoe. It had been in there since the morning.', 'WS', at=(1270, 660, 1.3), cam=PUSH, post=.6)
    s.talk(('ALICE', 'Don’t do it. Just say nothing. We can all go somewhere else.', dict(emo='tears', to='JOAN')),
           ('JOAN', 'Where?', dict(emo='calm', to='ALICE', post=.8)),
           ('ALICE', 'Somewhere else.', dict(emo='sad', tone='quiet', to='JOAN', post=.8)),
           ('JOAN', 'Ten years ago, I went somewhere else. An old woman was standing at the gate. Agnes. She asked me if I could cook.', dict(emo='tender', to='ALICE', post=.3)),
           ('JOAN', 'I said no. She said, good. Come in.', dict(emo='smile', tone='quiet', to='ALICE', frame='CU', post=2.)), wide=None, every=9)
    s.music(SOFT, -8, fade_in=1.)
    return s


def s17():
    s = hall('S17', 'Healthy', 'ww1_van_phong')
    s.prop('HC-PRP-109', 1290, 902, z=-2)
    s.who('WALTER', WALTER, 760, 1, 'stand', V['WALTER'], hold={'f': ('HC-PRP-068', dict(chi='chung'))})
    s.who('GILBERT', GILBERT, 530, 1, 'stand', V['GILBERT'])
    s.who('TOM', HOUSE, 1010, -1, 'stand', V['TOM'], emo='sad')
    s.who('ALICE', HOUSE, 1430, -1, 'stand', V['ALICE'], emo='sad')
    rest(s, ((3, 1170, -1), (8, 1530, -1), (5, 1620, -1), (4, 1720, -1)))
    s.tell('On the last day, Walter read out the list. It is a strange thing to stand in a row, and be sorry that you are well.', 'WS', at=(1080, 640, 1.12), cam=PUSH, sfx=[(1., PAGE, 2)], post=.4)
    s.talk(('WALTER', 'Tom, farm worker. Healthy.', dict(emo='sad', to='TOM', post=.4)),
           ('TOM', 'I am so sorry, sir.', dict(emo='tears', to='WALTER')),
           ('WALTER', 'Nobody has ever said that to me before.', dict(emo='fading_smile', tone='quiet', to='TOM', post=.4)),
           ('WALTER', 'Alice, from nowhere. Healthy. That makes nine.', dict(emo='sad', to='ALICE', post=.8)),
           ('GILBERT', 'Then there is nobody ill in this house. The rules are quite clear. I... I had thought I would enjoy this more.', dict(emo='worried', to='TOM', post=1.4)), wide=None, every=9)
    s.music(TENSE, -10, fade_in=1.)
    return s


def s18():
    s = hall('S18', 'The empty chair', 'ww1_van_phong')
    s.prop('HC-PRP-109', 1130, 902, z=-2, flip=True)
    s.who('JOAN', JOAN, 1330, -1, 'stand', V['JOAN'])
    s.who('WALTER', WALTER, 820, 1, 'stand', V['WALTER'])
    s.who('GILBERT', GILBERT, 540, 1, 'stand', V['GILBERT'], emo='surprised')
    s.who('TOM', HOUSE, 1540, -1, 'stand', V['TOM'], emo='surprised')
    s.who('ALICE', HOUSE, 1660, -1, 'stand', V['ALICE'], emo='tears')
    s.shot('WS', at=(1060, 650, 1.15), lines=[('KE', 'Joan walked past all of them, without a word. And she sat down in the empty chair.', dict(wait=.6))], do=[(3., 'JOAN', 'move', 1130, dict(gait='HC-MOT-018', dur=2.2)), (5.6, 'JOAN', 'base', TABLE)], sfx=[(5.6, WOOD, 0)], post=1.2)
    s.talk(('JOAN', 'You have missed somebody.', dict(emo='calm', to='WALTER')),
           ('WALTER', 'You are not on the list.', dict(emo='afraid', tone='quiet', to='JOAN', post=.4)),
           ('JOAN', 'Then write it down. Joan. It starts with a J.', dict(emo='firm', to='WALTER', post=1.2)), wide=None, every=9)
    s.shot('MS', on=['WALTER', 'JOAN'], lines=[('KE', 'She shut her eyes. The doctor picked up the feather. His hand was shaking.', dict(wait=.6))], do=[(0, 'WALTER', 'base', 'HC-MOT-007'), (0, 'JOAN', 'base', TABLE), (2.4, 'JOAN', 'gesture', FEATHER)], post=1.)
    s.shot('MCU', on='JOAN', lines=[('WALTER', 'Do you feel anything?', dict(wait=.4, tone='quiet')), ('JOAN', 'No.', dict(wait=1.6, tone='quiet')), ('JOAN', 'No.', dict(wait=1.6, tone='quiet'))], do=[('L0e', 'JOAN', 'gesture', FEATHER)], post=1.4)
    s.shot('CU', on='JOAN', lines=[('JOAN', 'Have you started?', dict(wait=.8, tone='quiet'))], do=[('L0e', 'JOAN', 'emo', 'HC-MOT-054')], post=2.6)
    s.shot('MCU', on='WALTER', dur=2.4, do=[(0, 'WALTER', 'emo', 'HC-MOT-055')])
    return s


def s19():
    s = hall('S19', 'The missing number', 'ww1_van_phong')
    s.prop('HC-PRP-068', 960, 902, z=2, scale=1.15, mo=1., chung=False)
    s.who('GILBERT', GILBERT, 720, 1, 'stand', V['GILBERT'])
    s.who('ALICE', HOUSE, 1190, -1, 'stand', V['ALICE'])
    s.who('HUGH', HUGH, 1400, -1, 'stand', V['HUGH'])
    s.who('TOM', HOUSE, 1600, -1, 'stand', V['TOM'])
    s.talk(('GILBERT', 'Very well. One sick person, so the house stays. But the other nine have to go.', dict(emo='firm', to='ALICE', post=.4)),
           ('ALICE', 'Rule seven. The sick shall have people to look after them.', dict(emo='firm', to=(960, 780))),
           ('GILBERT', 'Nine people? To look after one?', dict(emo='surprised', to='ALICE', do=[(0, 'GILBERT', 'gesture', 'HC-MOT-202')], post=.4)), wide='WS', every=9)
    s.shot('MCU', on='HUGH', lines=[('HUGH', 'Your great-grandfather wrote down how many hens. He wrote down how many candles, and how much bread.', dict(wait=.4)),
                                    ('HUGH', 'He did not write down how many people. I have read those rules for forty years, waiting for somebody to ask.', dict(wait=.4))], do=[(0, 'HUGH', 'emo', 'HC-MOT-063'), ('L1', 'HUGH', 'emo', 'HC-MOT-052')], post=1.)
    s.talk(('TOM', 'Father Hugh is awake!', dict(emo='surprised', to='HUGH', post=.6)),
           ('GILBERT', 'I have been beaten by my own family.', dict(emo='tired', to='HUGH', post=1.)), wide=None, every=9)
    s.music(VIELLE, -7, t0='S3', fade_in=.8)
    return s


def s20():
    s = town('S20', 'Five steps', 'med_lang_chieu', 'thu', cho=False)
    s.who('GUARD', 'HC-CHR-159', 470, 1, 'stand', V['GUARD'], emo='sad')
    s.who('JOAN', JOAN, 740, -1, 'stand', V['JOAN'])
    s.who('PETER', PETER, 380, 1, 'stand', V['PETER'], hidden=True)
    s.tell('There was a price. At the town gate, Joan gave back her market pass. The guard had bought her eggs for ten years. He did not know where to look.', 'WS', at=(860, 620, 1.12), cam=PUSH, post=.4)
    s.shot('WS', at=(960, 620, 1.12), lines=[('KE', 'Then she turned round, and counted five steps.', dict(wait=.5))], do=[(0, 'JOAN', 'face', 1), (.6, 'JOAN', 'move', 1180, dict(gait='HC-MOT-018', dur=4.)), (4.8, 'JOAN', 'face', -1), (2.4, 'PETER', 'show'), (2.4, 'PETER', 'move', 800, dict(gait='HC-MOT-021', dur=2.))], sfx=[(.6, FEET, 2)], post=1.)
    s.talk(('PETER', 'Forty bowls a year. For ten years. That was just to...', dict(emo='tears', to='JOAN', post=.6)),
           ('JOAN', 'They are good bowls.', dict(emo='tender', to='PETER', post=.8)),
           ('PETER', 'Why didn’t you tell me?', dict(emo='tears', to='JOAN')),
           ('JOAN', 'Because then who would have let me in to buy one?', dict(emo='smile', tone='quiet', to='PETER', post=2.2)), wide=None, every=9)
    s.music(LOSS, -8, t0='S1', fade_in=1.5)
    return s


def s21():
    s = giles('S21', 'Nine people who care', 'cq_ngay_gio', 'he')
    s.prop('HC-PRP-128', 830, 902, z=1, scale=.9, chi='mai', con=2)
    s.who('JOAN', JOAN, 1080, -1, 'stand', V['JOAN'])
    s.who('TOM', HOUSE, 760, 1, 'stand', V['TOM'])
    rest(s, ((8, 1290, -1), (3, 1410, -1), (5, 1520, -1)))
    s.tell('For the next few weeks, nine people looked after Joan. They carried her chair. They blew on her soup. It nearly killed her.', 'WS', at=(1030, 630, 1.15), cam=PUSH, sfx=[(1., HENS, -6)], post=.3)
    s.talk(('JOAN', 'I am ill. I am not broken! I can carry a bucket!', dict(emo='angry', to='TOM', tone='shout')),
           ('TOM', 'The rules say we have to look after you.', dict(emo='worried', to='JOAN')),
           ('JOAN', 'The rules don’t say that you have to be so bad at it!', dict(emo='angry', to='TOM', post=.5)),
           ('TOM', 'I brought you a hen. To cheer you up. Please take it. I am terrified of hens.', dict(emo='afraid', to='JOAN', post=1.)), wide=None, every=9)
    s.tell('But on Saturdays nobody made jokes. On Saturdays she washed forty bowls, and they were already clean.', 'MCU', on=['JOAN'], do=[(0, 'JOAN', 'emo', 'HC-MOT-054'), (0, 'JOAN', 'face', 1)], sfx=[(1.4, BOWL, 0)], post=1.6)
    s.music(COMIC, -9, t1='S5', fade_in=.6)
    return s


def s22():
    s = town('S22', 'The middle of the road', 'med_lang_chieu', 'thu', cho=False)
    s.prop('HC-PRP-153', 1080, 902, z=1, scale=1., quai=.9)
    s.prop('HC-PRP-006', 900, 902, z=-1, scale=.7)
    s.who('PETER', PETER, 900, 1, TABLE, V['PETER'])
    s.who('JOAN', JOAN, 1650, -1, 'sit_table', V['JOAN'], z=4)
    s.tell(['Then one Saturday, there was something in the middle of the road. Peter had moved his shop.', 'The town could stay where it was. He had stopped exactly five steps from the stone.'], 'WS', at=(1060, 640, 1.12), cam=PUSH, sfx=[(1., WOOD, 0)], post=.8)
    s.talk(('PETER', 'Are these handles big enough?', dict(emo='tender', to=(1080, 740))),
           ('JOAN', 'Push it over here. Let me see.', dict(emo='tender', to='PETER', post=.8)),
           ('PETER', 'Have you got it? Are you holding it?', dict(emo='worried', to='JOAN')),
           ('JOAN', 'I am looking right at it. Yes. I am.', dict(emo='tears', tone='quiet', to=(1570, 790), post=1.8)), wide=None, every=9)
    s.tell('The people going to market had to walk around him. After a while, they stopped walking around him, and bought bowls.', 'WS', at=(960, 560, 1.), cam=PULL, post=1.)
    s.prop('HC-PRP-153', 1570, 826, z=6, scale=.5, chi='bat', men=1., t0='S3')
    s.music(VIELLE, -7, fade_in=1.)
    return s


def s23():
    s = town('S23', 'A bowl for Gilbert', 'cq_ngay_gio', 'thu', cho=False)
    s.who('GILBERT', GILBERT, 980, 1, 'stand', V['GILBERT'])
    s.who('ALICE', HOUSE, 1270, -1, 'stand', V['ALICE'])
    s.who('JOAN', JOAN, 1650, -1, 'sit_table', V['JOAN'], z=4)
    s.prop('HC-PRP-153', 1520, 904, z=5, scale=.6, chi='bat', men=1.)
    s.tell('Even Gilbert came. He bought one bowl, and stood there with it for some time.', 'WS', at=(1220, 640, 1.18), cam=PUSH, post=.3)
    s.talk(('GILBERT', 'I still want to wash wool in that stream. I will need workers.', dict(emo='calm', to='ALICE')),
           ('ALICE', 'We have nine healthy people. We have it in writing, from a doctor.', dict(emo='smile', to='GILBERT', post=.4)),
           ('GILBERT', 'Oh, dear. How much?', dict(emo='tired', to='ALICE')),
           ('ALICE', 'Full wages for nine. And double for Joan. She will be shouting at them.', dict(emo='firm', to='GILBERT', post=1.2)), wide=None, every=9)
    s.music(COMIC, -10, fade_in=1.)
    return s


def s24():
    s = giles('S24', 'The glove', 'ww1_ben_cang', 'tuyet')
    s.vfx('HC-VFX-003', 0, 0, z=70, screen=True)
    s.who('WALTER', WALTER, 700, 1, 'stand', V['WALTER'])
    s.who('JOAN', JOAN, 1130, -1, 'stand', V['JOAN'])
    s.prop('HC-PRP-067', 1106, 716, z=-1, scale=.8, held=False, gio=.5)
    s.shot('WS', at=(960, 620, 1.12), cam=PUSH, lines=[('KE', 'With the first snow, a man came up the road, and stopped five steps from the gate. He held out his left hand, and watched the snow land on the glove.', dict(wait=.6))], do=[(4.4, 'WALTER', 'look', (770, 760))], sfx=[(1., CLAP, -6)], post=1.2)
    s.talk(('WALTER', 'I have written my last paper. It has my own name on it.', dict(emo='sad', tone='quiet', to='JOAN', post=1.)),
           ('JOAN', 'Can you cook?', dict(emo='firm', to='WALTER', post=.4)),
           ('WALTER', 'No.', dict(emo='fading_smile', to='JOAN', post=.4)),
           ('JOAN', 'Can you keep your mouth shut?', dict(emo='calm', to='WALTER', post=1.2)),
           ('WALTER', 'I have done it for six years.', dict(emo='tears', tone='quiet', to='JOAN', post=.8)),
           ('JOAN', 'Good. Come in. Be careful with the soup. They tell me it is hot.', dict(emo='smile', to='WALTER', post=1.2)), wide=None, every=9)
    s.shot('CU', on='WALTER', lines=[('KE', 'He took off the glove at last, and hung it on the gate, next to the clapper.', dict(wait=.6))], do=[(0, 'WALTER', 'emo', 'HC-MOT-238')], post=1.8)
    s.amb(SNOW, -8)
    s.music(HEARTH, -9, t0='S3', fade_in=2.)
    return s


def s25():
    s = hall('S25', 'Eleven bowls', 'med_lang_chieu', cua='dong')
    s.prop('HC-PRP-009', 960, 902, z=2, scale=1.1, bat=0, up=0, noi=False)
    for i in range(11):
        s.prop('HC-PRP-153', 662 + i * 59.5, 740, z=3 + i * .01, scale=.36, chi='bat', men=1.)
    s.who('JOAN', JOAN, 860, 1, TABLE, emo='smile')
    s.who('WALTER', WALTER, 1060, -1, TABLE, emo='smile')
    s.who('TOM', HOUSE, 1250, -1, TABLE, emo='smile')
    s.who('ALICE', HOUSE, 660, 1, TABLE, emo='smile')
    rest(s, ((8, 480, 1), (3, 1460, -1), (5, 1580, -1), (4, 1700, -1), (6, 360, 1)))
    s.shot('WS', at=(960, 660, 1.2), cam=PUSH, lines=[('KE', 'England had at least three hundred houses like this one. Today leprosy can be cured, with a few months of tablets.', dict(wait=.8))], sfx=[(.6, SPOON, 0), (2., LAUGH, -4)], post=.6)
    s.shot('WS', at=(960, 560, .97), cam=PULL, dur=12., post=8., lines=[('KE', 'People still think that the sick were simply thrown out of town. Some were.', dict(wait=.6)), ('KE', 'But very often there was a gate, and a person standing at it, asking them if they could cook.', dict(wait=.4))])
    s.text('THE END', 'E-6.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=970, size=46, c='#efe2c8')
    return s


def film():
    scenes = dress([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25)], KIEU)
    return make('MED-08', 'The House Outside the Walls', scenes, names=dict(HUGH='FATHER HUGH'),
                score=[dict(id=VIELLE, t0='S25', t1='S25e', gain=1, fade_in=2., fade_out=3.)],
                chapters=[('The clapper', 'S1'), ('The rules of the house', 'S4'), ('How to be ill', 'S6'), ('One bowl a week', 'S8'), ('The doctor', 'S9'), ('Nine words', 'S12'), ('The last market', 'S15'), ('The last day', 'S17'), ('The middle of the road', 'S22'), ('The glove', 'S24')])


THUMB = dict(scene='S10', at=11.1, text='FAKING|LEPROSY', side='left', zoom=1.15, dx=142, dy=0)

SEO = dict(
    title='The Medieval Leper House Where Nobody Was Actually Sick',
    alt_titles=['The House Outside the Walls: A Medieval Medical Mystery', 'Nine People Faked Leprosy to Stay Alive. Then a Doctor Came.'],
    description="""England, about the year 1330. Outside the walls of a small town stands a house that nobody dares to go near. It is a home for people with leprosy. So when Alice runs away from her own wedding, that is exactly where she runs to.

Inside, she finds eight cheerful, perfectly healthy people with good reasons to hide, a priest who falls asleep in the middle of his own sentences, and Joan, the housekeeper, who has two questions for everybody who comes to the gate.

Then a man who wants the land sends for a doctor. He brings a feather. If nobody in the house is ill, the house is finished.

An animated historical short film about bad acting, big cabbages, forty bowls, and one missing number.

The background is real. England had at least three hundred houses for people with leprosy between the late eleventh century and 1350. People suspected of having the disease really were examined, by priests, doctors or juries, and a former mayor of Winchester really was accused and then found healthy. Leprosy can be cured today.

The house of Saint Giles in this film, its rules, and all of its people are invented.

What would you have said at the gate? Can you cook?""",
    keywords=['leper house', 'leprosy middle ages', 'medieval england', 'medieval hospital', 'medieval medicine', 'leprosy history', 'medieval daily life', 'history mystery', 'historical short film', 'stickman animation', 'middle ages', 'animated history', 'medieval doctor', '14th century england', 'history story'],
    hashtags=['#History', '#Medieval', '#MiddleAges', '#Animation'],
    playlist='Stickman Historical Cinema: The Middle Ages',
    pinned_comment='Two people in this film feel things a bit late. When did you notice the second one?',
)
