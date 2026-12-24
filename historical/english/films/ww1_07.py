"""The Carpenter Who Couldn't Read. English film from historical/films/WW1-07.film.txt."""
from ..kit import PULL, PUSH, SLIDE, Sc, film as make

KENZO, KARL, SUMI, HANA, MORI, WEISS, SHIN = (f'HC-CHR-{n:03d}' for n in (101, 102, 17, 18, 159, 103, 2))
V = dict(KENZO='EN-16', KARL='EN-02', SUMI='EN-26', HANA='EN-30', MORI='EN-04', WEISS='EN-12', SHIN='EN-03')
CHOIR = ['HC-CHR-103', 'HC-CHR-111', 'HC-CHR-103', 'HC-CHR-005', 'HC-CHR-115', 'HC-CHR-010']
VILLAGE = ['HC-CHR-108', 'HC-CHR-120', 'HC-CHR-089', 'HC-CHR-016', 'HC-CHR-160']
BOARD, BAG, SLIPS, FRAME, LAMP, STOOL, BASKET = 'HC-PRP-081', 'HC-PRP-082', 'HC-PRP-083', 'HC-PRP-090', 'HC-PRP-157', 'HC-PRP-109', 'HC-PRP-101'
PLANES, CLOGS, KNOCKS, PAPER, BRUSH, INK, FROGS, NIGHT, BIRDS, CROW, CROWD, WAVES, SHOVEL, WIND, RAIN, BOWLS, ROOM, CLAP, CLICK = (
    f'HC-SFX-{n:03d}' for n in (83, 10, 138, 5, 122, 123, 107, 21, 112, 29, 31, 110, 139, 2, 103, 126, 179, 151, 137))
ODE, BRIDGE, LOW, SAD, HOPE = 'HC-MUS-042', 'HC-MUS-078', 'HC-MUS-019', 'HC-MUS-020', 'HC-MUS-005'
PLANE, JOIN, CROSS, SQUAT, RAISE, LAUGH = 'HC-MOT-099', 'HC-MOT-100', 'HC-MOT-135', 'HC-MOT-007', 'HC-MOT-196', 'HC-MOT-223'


def kind(s, key, k):
    s.d['shots'][0]['do'].append((-1., key, 'set', {'kieu': str(k)}, dict(fade=.01)))


def shop(id, title, season='thu', look='cq_ngay_gio', rain=False, beam=True):
    return Sc(id, title, 'HC-BG-078', look, 'hall', bg_opts=dict(mua=season, mua_roi=rain, xa=beam))


def hall(id, title, stage='do', night=False, full=False, look=None):
    return Sc(id, title, 'HC-BG-079', look or ('ww1_lan_dem' if night else 'ww1_nha_may'), 'hall', bg_opts=dict(san_khau=stage, dem=night, khach=full))


def home(id, title, turned=False, table=True):
    return Sc(id, title, 'HC-BG-017', 'ww1_lan_dem', 'hut', bg_opts=dict(den=True, mam=table, ngua=turned))


def picture(s, x, y, size=1.25, **t):
    """The photograph of the son: a young man standing in a small frame."""
    s.prop('HC-PRP-092', x, y - 8, z=-22, scale=.01, **t)
    s.who('PHOTO', SHIN, x, 1, 'stand', None, y=y - 14, z=-20, scale=.21 * size)
    s.prop(FRAME, x, y, z=-18, scale=size, chi='nho', **t)


def s1():
    s = hall('S1', 'The right spot', stage='xong')
    s.crowd(CHOIR, 14, 610, 1310, 838, 846, ['HC-MOT-016', 'HC-MOT-002'], faces=[1, -1], seed=5, s0=.8, s1=.86, dim=.12, gap=(910, 1010))
    s.who('KARL', KARL, 960, 1, 'stand', V['KARL'], y=850, scale=.88)
    s.tell(['In 1918, in a prison camp in Japan, eighty German soldiers stood on a stage and sang Beethoven.', 'One of them had been told exactly where to stand.'], 'WS', cam=PUSH, wait=.4)
    s.shot('AT', at=(960, 830, 3.), lines=[('KE', 'The spot was marked with a small circle.', dict(wait=.3))], post=.5)
    s.shot('MCU', on='KARL', lines=[('KE', 'The carpenter who drew it told everybody that he couldn\'t read. He had a reason for that.', dict(wait=.3))], post=.8)
    s.shot('WS', dur=6.2, cam=PULL)
    s.text('THE CARPENTER', 'S3+.3', 'S3+5.8', y=300, size=100, spacing=5, plate=.7)
    s.text('WHO COULDN\'T READ', 'S3+.3', 'S3+5.8', y=410, size=100, spacing=5)
    s.text('Bando, Japan, 1917', 'S3+.3', 'S3+5.8', y=490, size=52, c='#efe2c8')
    s.text('O', 'S1+.1', 'S2-.1', x=960, y=720, size=250, c='#3a2416', fade=.3)
    s.amb(ROOM, -8)
    s.music(ODE, -4, t0=1.)
    return s


def s2():
    s = Sc('S2', 'Eggs for bread', 'HC-BG-002', 'cq_som_mai', 'yard', bg_opts=dict(tuyet=False))
    s.who('KENZO', KENZO, 1260, 1, 'stand', V['KENZO'])
    s.who('HANA', HANA, 1090, 1, 'stand', V['HANA'], scale=1.15)
    s.who('KARL', KARL, 1560, -1, 'stand', V['KARL'], y=880)
    s.crowd(VILLAGE + CHOIR[:3], 7, 930, 1840, 852, 862, ['HC-MOT-016', 'HC-MOT-002', 'HC-MOT-011'], faces=[1, -1], seed=11, s0=.84, s1=.88, dim=.2, gap=(1180, 1330))
    s.prop(BASKET, 1700, 905, z=4, scale=.85)
    s.shot('AT', at=(1390, 640, 1.85), cam=PUSH, lines=[('KE', 'Three years earlier, Japan had captured almost five thousand German soldiers in China. About a thousand of them lived in this camp.', dict(wait=.4)),
                                                        ('KE', 'It was an odd sort of prison. The villagers sold eggs to the prisoners, and bought them back as cake.', dict(wait=.4))])
    s.talk(('HANA', 'Grandpa, Mr German is saying hello to you.', dict(emo='smile', wait=.3)),
           ('KENZO', 'I can\'t hear him.', dict(emo='calm', wait=.4)),
           ('HANA', 'He is waving. You don\'t need ears for that.', dict(emo='doubt', wait=.3)),
           ('KENZO', 'Yesterday he waved at the horse.', dict(emo='calm', wait=.4, post=.5)), wide=None, every=9)
    s.shot('MCU', on='KARL', dur=2.8, do=[(.1, 'KARL', 'gesture', 'HC-MOT-199'), (1.7, 'KARL', 'emo', 'HC-MOT-053')])
    s.amb(BIRDS, -8).amb(CROWD, -12)
    s.cut('doors')
    return s


def s3():
    s = Sc('S3', 'Eighty benches', 'HC-BG-004', 'ww1_van_phong', 'office')
    s.who('MORI', MORI, 900, 1, 'HC-MOT-005', V['MORI'], y=805)
    s.who('KENZO', KENZO, 1500, -1, 'stand', V['KENZO'])
    s.shot('WS', cam=PUSH, lines=[('MORI', 'One stage and eighty benches, for the orchestra. Please sign here.', dict(wait=.6))])
    s.talk(('KENZO', 'I can\'t read.', dict(emo='calm', wait=.4)),
           ('MORI', 'Then why do you have a pen behind your ear?', dict(emo='doubt', wait=.5)),
           ('KENZO', 'For drawing on wood.', dict(emo='firm', wait=.4, post=.6)), wide=None, every=9)
    s.shot('WS', lines=[('KE', 'So he pressed his thumb into the red ink and signed with that. The young guard didn\'t ask again. He wasn\'t much of an asker.', dict(wait=.3))], cam=PULL, post=.5)
    kind(s, 'MORI', 1)
    s.amb(ROOM, -8)
    return s


def s4():
    s = shop('S4', 'Push and pull', 'thu')
    s.who('KARL', KARL, 760, 1, 'stand', V['KARL'])
    s.who('KENZO', KENZO, 1060, -1, 'stand', V['KENZO'])
    s.who('HANA', HANA, 1420, -1, 'stand', V['HANA'], scale=1.15)
    s.shot('WS', cam=PUSH, lines=[('KARL', 'Good morning. I am a baker. I want... to learn wood.', dict(wait=.8))])
    s.talk(('KENZO', 'Wood does not rise like bread.', dict(emo='calm', wait=.5, post=.4)), wide=None, every=9, group=['KENZO', 'KARL'])
    s.shot('MS', on=['KARL', 'KENZO'], lines=[('KE', 'Karl took the plane and pushed it, the way they do in Germany. It tore a long scratch into a very good board.', dict(wait=.3))], do=[(0, 'KARL', 'base', PLANE), ('L0e', 'KARL', 'emo', 'HC-MOT-057')], post=.5)
    s.shot('MCU', on='HANA', lines=[('HANA', 'Grandpa says you are holding a river the wrong way. Pull it. Don\'t push.', dict(wait=.3))], do=[(0, 'HANA', 'emo', 'HC-MOT-052')])
    s.shot('MS', on=['KARL', 'KENZO'], lines=[('KARL', 'Pull. Yes.', dict(wait=1.))], do=[(0, 'KARL', 'emo', 'HC-MOT-064'), (0, 'KENZO', 'look', 'KARL')], post=1.4)
    s.amb(PLANES, -5)
    return s


def s5():
    s = shop('S5', 'The first slip of paper', 'thu', 'med_lang_chieu')
    s.who('KARL', KARL, 830, 1, 'stand', V['KARL'])
    s.who('KENZO', KENZO, 1120, -1, 'stand', V['KENZO'])
    s.prop(SLIPS, 1360, 900, z=2, scale=.75, day_=.0, ra=0, nap=True, t0='S4')
    s.tell('In the evening, Karl held out a small piece of paper. He had written on it himself, in Japanese, with the letters children learn first.', 'WS', cam=PUSH, wait=.4)
    s.talk(('KARL', 'Read. Please.', dict(emo='worried', act='give', wait=.4)),
           ('KENZO', 'I can\'t read.', dict(emo='calm', act='shake_head', wait=.6)),
           ('KARL', 'The girl, maybe? She can read.', dict(emo='worried', wait=.4)), wide=None, every=9)
    s.shot('MS', on=['KENZO', 'KARL'], lines=[('KENZO', 'Children do not read the letters of grown men.', dict(wait=.6)), ('KE', 'So Karl put the paper into the old man\'s toolbox and closed the lid.', dict(wait=.6))], do=[(0, 'KENZO', 'emo', 'HC-MOT-063'), ('L1', 'KARL', 'gesture', 'HC-MOT-041')], post=.4)
    s.shot('MCU', on='KARL', lines=[('KE', 'He had something else in his other hand. Something small and red. He put that back in his pocket.', dict(wait=.4))],
           do=[(-.05, 'KARL', 'hold', {'n': BAG}, dict(fade=.01)), ('L0+4.6', 'KARL', 'drop', 'n'), ('L0', 'KARL', 'look', (900, 760)), (0, 'KARL', 'emo', 'HC-MOT-054')], post=.8)
    s.amb(PLANES, -9, t1=6).amb(CROW, -9)
    s.music(LOW, -5, t0='S4', fade_in=1.)
    return s


def s6():
    s = home('S6', 'The third bowl')
    s.who('KENZO', KENZO, 730, -1, CROSS, V['KENZO'])
    s.who('SUMI', SUMI, 1090, -1, CROSS, V['SUMI'])
    s.tell('At home his wife Sumi set out three bowls, as she had every evening for three years. There were only two of them.', 'WS', cam=PUSH, wait=.4)
    s.shot('AT', at=(850, 830, 2.4), dur=2.6)
    s.talk(('SUMI', 'You are not eating. What are you doing over there?', dict(emo='worried', wait=.3)),
           ('KENZO', 'Drawing on wood.', dict(emo='calm', wait=.6)),
           ('SUMI', 'What wood? We are in the kitchen.', dict(emo='doubt', wait=.5)),
           ('KENZO', 'Put out the lamp. Oil is expensive.', dict(emo='firm', wait=.8, post=.9)), wide=None, every=9, over=False)
    s.shot('WS', dur=3.2, cam=PULL)
    s.amb(NIGHT, -8).amb(PAPER, -8, t0='S2', t1='S5')
    return s


def s7():
    s = shop('S7', 'Two pieces of wood', 'thu')
    s.who('KENZO', KENZO, 1140, -1, SQUAT, V['KENZO'])
    s.who('KARL', KARL, 830, 1, SQUAT, V['KARL'])
    s.tell('In November he taught Karl how to join two pieces of wood without a single nail. Karl got it wrong five times.', 'WS', cam=PUSH, wait=.3)
    s.shot('MS', on=['KARL', 'KENZO'], lines=[('KE', 'The sixth time, there was a small click. Both of them looked up.', dict(wait=.5))], sfx=[(.3, CLICK, -4, 0.)], do=[('L0+2.4', 'KARL', 'emo', 'HC-MOT-059'), ('L0+2.4', 'KENZO', 'look', 'KARL')], post=.9)
    s.talk(('KARL', 'No nails? Really none?', dict(emo='surprised', wait=.2)),
           ('KENZO', 'Nails rust. Two pieces of wood have to want to stay together.', dict(emo='calm', wait=.4)),
           ('WEISS', 'Who is knocking out of time in there?', dict(wait=.6, gain=-4)),
           ('KENZO', 'Tell the man with the stick that the wood is right. It is him.', dict(emo='firm', wait=.4, post=.9)), wide=None, every=9)
    s.amb(PLANES, -10).amb(BIRDS, -11)
    s.cut('ink')
    return s


def s8():
    s = hall('S8', 'Think of the rat', night=True)
    s.who('WEISS', WEISS, 700, 1, 'stand', V['WEISS'])
    s.who('KARL', KARL, 1010, -1, 'stand', V['KARL'])
    s.crowd(CHOIR, 9, 1130, 1780, 878, 892, ['HC-MOT-016', 'HC-MOT-002'], faces=-1, seed=6, s0=.92, s1=.97, dim=.12)
    s.tell('The orchestra had about forty-five men and not enough instruments. What they didn\'t have, they built out of packing crates.', 'WS', cam=PUSH, wait=.3)
    s.talk(('WEISS', 'Beethoven. The Ninth. All four movements!', dict(emo='firm', wait=.4, do=[('L0', 'WEISS', 'gesture', RAISE)])),
           ('KARL', 'Sir, we have eighty singers, and not one of them is a woman.', dict(emo='worried', wait=.3)),
           ('WEISS', 'Then sing higher! Think of how you sounded when you saw the rat.', dict(emo='angry', wait=.4, hear='surprised')),
           ('KARL', 'That was you, sir.', dict(emo='calm', wait=.5, post=.9)), wide=None, every=9)
    s.shot('FS', at=None, on=['WEISS', 'KARL'], lines=[('KE', 'Three large sailors tied on headscarves, to get into the mood.', dict(wait=.3))], post=1.2)
    kind(s, 'WEISS', 3)
    s.amb(ROOM, -8).amb('HC-SFX-154', -9, t0='S4')
    s.music(ODE, -6, t0='S4', fade_in=.8)
    return s


def s9():
    s = Sc('S9', 'Three words', 'HC-BG-093', 'cq_som_mai', 'yard', bg_opts=dict(mua='dong', gio='sang', mo_cua=False))
    s.who('HANA', HANA, 860, 1, 'stand', V['HANA'], scale=1.15)
    s.who('KARL', KARL, 1150, -1, SQUAT, V['KARL'])
    s.tell('In winter, Hana taught him to write. They used a stick, and the ground in front of her grandparents\' house.', 'WS', cam=PUSH, wait=.3)
    s.talk(('HANA', 'Why do you always practice the same three words? Son. Sand. Sorry.', dict(emo='doubt', wait=.5)),
           ('KARL', 'I am writing to a man who doesn\'t read.', dict(emo='sad', wait=.5)),
           ('HANA', 'Then why write to him at all?', dict(emo='surprised', wait=.4)),
           ('KARL', 'For practice. Until I can say it.', dict(emo='tender', tone='quiet', wait=.7, post=.9)),
           ('HANA', 'You spelled sorry wrong again.', dict(emo='calm', wait=.4, post=.8)), wide=None, every=9)
    s.amb(CROW, -7).amb(CLOGS, -12, t1=6)
    return s


def s10():
    s = shop('S10', 'Not cold enough', 'dong', 'ww1_ben_cang')
    s.who('KENZO', KENZO, 1230, -1, 'stand', V['KENZO'])
    s.who('KARL', KARL, 900, 1, SQUAT, V['KARL'])
    s.prop(SLIPS, 1030, 905, z=6, scale=.8, day_=.35, ra=0.)
    s.tell('In January Karl needed a chisel, and opened the toolbox. His letters were all still there, folded, in neat rows.', 'WS', cam=PUSH, wait=.5)
    s.shot('AT', at=(1030, 850, 3.2), dur=2.4)
    s.talk(('KARL', 'You kept them.', dict(emo='surprised', wait=.3)),
           ('KENZO', 'Paper is good for lighting the stove.', dict(emo='calm', wait=.5)),
           ('KARL', 'It is very cold today. Why don\'t you light it?', dict(emo='doubt', wait=.5)),
           ('KENZO', 'It is not cold enough.', dict(emo='firm', wait=.7, post=1.)), wide=None, every=9)
    s.amb(WIND, -6)
    s.cut('snow')
    return s


def s10b():
    s = Sc('S11', 'A red thumb', 'HC-BG-002', 'cq_som_mai', 'yard', bg_opts=dict(tuyet=True))
    s.who('MORI', MORI, 1090, 1, 'stand', V['MORI'])
    s.who('KENZO', KENZO, 1370, -1, 'stand', V['KENZO'])
    s.tell('Twice a day the old man went through the gate. One morning, for once, the young guard was awake enough to look at him.', 'WS', cam=PUSH, wait=.4)
    s.talk(('MORI', 'Sir, your thumb is red.', dict(emo='doubt', wait=.4)),
           ('KENZO', 'I signed your paper with it.', dict(emo='calm', wait=.5)),
           ('MORI', 'That was in October. Now it is January.', dict(emo='doubt', wait=.5)),
           ('KENZO', 'It was very good ink.', dict(emo='firm', wait=.6, post=1.1)), wide=None, every=9)
    s.shot('MS', on='MORI', lines=[('KE', 'The guard wrote that down. It was the only strange thing he reported all winter.', dict(wait=.4))], post=.8)
    kind(s, 'MORI', 1)
    s.amb(WIND, -7).amb(CROW, -11)
    return s


def s11():
    s = Sc('S12', 'Sand', 'HC-BG-080', 'ww1_ben_cang', 'outdoor', bg_opts=dict(suong=1.4, coc=True, gio_cat=1.2))
    s.who('KARL', KARL, 1120, 1, 'kneel', V['KARL'])
    s.crowd(CHOIR, 3, 400, 760, 880, 890, ['HC-MOT-069'], faces=1, seed=2, s0=.9, s1=.94, dim=.6)
    s.shot('WS', cam=PUSH, lines=[('KE', 'What he wanted to say had happened on a beach in China, in November 1914.', dict(wait=.6)), ('KE', 'It was the night after the battle. Karl was one of five men who were ordered to bury the dead.', dict(wait=.5))])
    s.shot('MCU', on='KARL', lines=[('KE', 'One of them was a Japanese soldier of about his own age. He had a small red bag around his neck. A lucky charm, from home.', dict(wait=.4))],
           do=[('L0+4', 'KARL', 'hold', {'n': BAG}), (0, 'KARL', 'emo', 'HC-MOT-054')], post=.6)
    s.shot('CU', on='KARL', lines=[('KARL', 'There was a name inside. I couldn\'t read it.', dict(tone='quiet', wait=.8))], post=1.2)
    s.shot('WS', cam=PULL, lines=[('KE', 'He kept the bag. It took him two years, and three interpreters, to find out how to say that name.', dict(wait=.4))], post=1.4)
    s.amb(WAVES, -6).amb(SHOVEL, -9, t0=0., t1='S1')
    s.music(SAD, -4, t0=1.)
    s.cut('sand')
    return s


def s12():
    s = hall('S13', 'One more board')
    s.who('KENZO', KENZO, 870, 1, SQUAT, V['KENZO'])
    s.who('KARL', KARL, 1160, -1, 'stand', V['KARL'])
    s.tell('In February they laid the floor of the stage. In the front row the old man left a gap, one board wide. Beside it he drew a small circle.', 'WS', cam=PUSH, wait=.4)
    s.talk(('KARL', 'What kind of wood goes in there?', dict(emo='calm', wait=.4)),
           ('KENZO', 'Pine.', dict(emo='calm', wait=.3)),
           ('KARL', 'But the pine is finished. You told me so yesterday.', dict(emo='doubt', wait=.4)),
           ('KENZO', 'I have remembered one more board.', dict(emo='sad', tone='quiet', wait=.8, post=1.)), wide=None, every=9)
    s.amb(KNOCKS, -9, t1=7).amb(ROOM, -8)
    return s


def s13():
    s = hall('S14', 'The exhibition', stage='xong', look='cq_ngay_gio')
    s.crowd(VILLAGE + CHOIR, 13, 380, 1680, 866, 880, ['HC-MOT-016', 'HC-MOT-002', 'HC-MOT-011'], faces=[1, -1], seed=17, s0=.86, s1=.92, dim=.16, gap=(730, 1230))
    s.who('SUMI', SUMI, 830, 1, 'stand', V['SUMI'])
    s.who('KARL', KARL, 1130, -1, 'stand', V['KARL'])
    s.prop('HC-PRP-050', 985, 900, z=2, scale=.5)
    s.tell('In March the prisoners held an exhibition, and the whole district came. There were cakes, and paintings, and one small box without any nails.', 'WS', cam=PUSH, wait=.3)
    s.shot('MCU', on='SUMI', lines=[('KE', 'A woman picked up the box, took it apart, and put it together again. She didn\'t need to look.', dict(wait=.4))], do=[(0, 'SUMI', 'look', (985, 870)), (0, 'SUMI', 'emo', 'HC-MOT-064')], post=.6)
    s.talk(('SUMI', 'Who taught you to do this?', dict(emo='calm', wait=.3)),
           ('KARL', 'Mr Kenzo did. He says I am an idiot.', dict(emo='smile', wait=.4)),
           ('SUMI', 'He has only ever said that to one other person.', dict(emo='tender', wait=.7, post=1.)),
           ('SUMI', 'Do you like fish?', dict(emo='smile', wait=.5, post=.8, frame='CU')), wide=None, every=9)
    s.amb(CROWD, -6).amb(BIRDS, -12)
    s.music(HOPE, -6, t1='S1')
    return s


def s14():
    s = home('S15', 'He snores', turned=True)
    s.who('KENZO', KENZO, 640, 1, CROSS, V['KENZO'])
    s.who('KARL', KARL, 960, 1, 'sit_floor', V['KARL'])
    s.who('SUMI', SUMI, 1210, -1, CROSS, V['SUMI'])
    s.tell('For the first time in three years, somebody was sitting in front of the third bowl. He had already hit his head on the door, twice.', 'WS', cam=PUSH, wait=.4)
    s.talk(('KARL', 'The picture on the shelf. Who is it?', dict(emo='calm', wait=.6, to='SUMI')),
           ('SUMI', 'That is our son.', dict(emo='tender', wait=.5, to='KARL')),
           ('KARL', 'Why is it lying on its face?', dict(emo='worried', tone='quiet', wait=.6, to='SUMI')),
           ('KENZO', 'He snores.', dict(emo='calm', wait=.9, to='KARL', post=1.6)), wide=None, every=9, group=['KARL', 'SUMI', 'KENZO'], over=False)
    s.shot('MCU', on='KARL', dur=3.4, do=[(.2, 'KARL', 'emo', 'HC-MOT-055'), (.2, 'KARL', 'look', (980, 850))])
    s.amb(BOWLS, -8, t1='S3').amb(NIGHT, -11)
    return s


def s15():
    s = Sc('S16', 'Stand still', 'HC-BG-093', 'ww1_lan_dem', 'yard', bg_opts=dict(mua='xuan', gio='dem', mo_cua=True))
    s.who('KENZO', KENZO, 820, 1, 'stand', V['KENZO'])
    for n, (b, a, z) in enumerate(((0, None, 'S1'), (1, 'S1', 'S1+2'), (2, 'S1+2', 'S1+3.4'), (3, 'S1+3.4', 'S1+4.8'), (4, 'S1+4.8', 'S1+6.4'), (5, 'S1+6.4', 'S3'), (0, 'S3', None))):
        s.prop(BOARD, 1080, 900, z=1, bong=b, t0=a, t1=z)
    s.tell('That night the old man took down the frame of the back door. There were marks on one of the boards.', 'WS', cam=PUSH, wait=.4)
    s.shot('AT', at=(1040, 690, 2.05), lines=[('KE', 'Three years old. Five. Eight. Twelve. Nineteen.', dict(wait=.5))], post=2.)
    s.shot('MS', on='KENZO', dx=110, lines=[('SHIN', 'Measure it again, Father! I am taller than that!', dict(gain=-6, wait=.6)), ('KENZO', 'Stand still. Then I can measure you.', dict(tone='quiet', wait=.8))], do=[(0, 'KENZO', 'emo', 'HC-MOT-062'), (0, 'KENZO', 'look', (1090, 600))], post=1.2)
    s.shot('WS', cam=PULL, lines=[('KE', 'There was no mark after nineteen.', dict(wait=.7))], do=[(0, 'KENZO', 'emo', 'HC-MOT-054')], post=1.8)
    s.amb(NIGHT, -8)
    s.music(BRIDGE, -5, t0='S1', fade_in=1.)
    return s


def s16():
    s = home('S17', 'The first night', table=False)
    s.who('KENZO', KENZO, 760, 1, CROSS, V['KENZO'])
    s.who('SUMI', SUMI, 1170, -1, 'stand', V['SUMI'])
    s.prop(SLIPS, 915, 895, z=6, scale=.95, day_=.9, ra=1., sua=1.)
    s.tell('Sumi woke up in the middle of the night. The lamp was burning.', 'WS', cam=PUSH, wait=.5)
    s.shot('AT', at=(870, 820, 2.3), lines=[('KE', 'Her husband was sitting on the floor with all the letters around him. He had a brush and red ink, and he was correcting the spelling.', dict(wait=.4))], post=.9)
    s.talk(('SUMI', 'How long have you been able to read?', dict(emo='surprised', wait=.5)),
           ('KENZO', 'Since school.', dict(emo='calm', wait=.6)),
           ('SUMI', 'How long have you been reading those?', dict(emo='firm', wait=.4)),
           ('KENZO', 'Since the first night.', dict(emo='sad', tone='quiet', wait=.8, post=1.2)),
           ('SUMI', 'You know who he is. And you still teach him?', dict(emo='worried', wait=.6)),
           ('KENZO', 'I wanted to see his face. One lesson, no more. Then he ruined a good board, so I had to go on.', dict(emo='sad', wait=.6, post=1.)), wide=None, every=9)
    s.amb(BRUSH, -7, t1='S2').amb(NIGHT, -11)
    s.cut('letter')
    return s


def s17():
    s = home('S18', 'What the letters say', table=False)
    s.who('KENZO', KENZO, 760, 1, CROSS, V['KENZO'])
    s.who('SUMI', SUMI, 1090, -1, CROSS, V['SUMI'])
    s.prop(SLIPS, 915, 895, z=6, scale=.95, day_=.9, ra=1., sua=1.)
    s.shot('MS', on=['SUMI', 'KENZO'], lines=[('SUMI', 'Read me the first one.', dict(tone='quiet', wait=.5))], do=[(0, 'SUMI', 'look', 'KENZO')], post=1.)
    s.shot('MCU', on='KENZO', lines=[('KENZO', 'I buried your son. I covered his face.', dict(tone='quiet', wait=1.)), ('KENZO', 'I do not know if I was the one who...', dict(tone='quiet', wait=1.))], do=[(0, 'KENZO', 'look', (900, 860)), ('L1e', 'KENZO', 'emo', 'HC-MOT-055')], post=1.6)
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S1+.4', t1='S2', giay='thu', tay='lanh', cho=.35, size=96, c='#2a1a14', speed=13, lines=['I buried your son.', 'I covered his face.', 'I do not know if I was', 'the one who'])
    s.talk(('SUMI', 'The one who what?', dict(emo='tears', tone='quiet', wait=.8)),
           ('KENZO', 'The paper ends there.', dict(emo='sad', tone='quiet', wait=.7)),
           ('KENZO', 'They all end there.', dict(emo='tears', tone='quiet', wait=.9, frame='CU', post=2.4)), wide=None, every=9, over=False)
    s.amb(NIGHT, -12)
    return s


def s18():
    s = shop('S19', 'A crooked chair', 'xuan', 'cq_ngay_gio')
    s.who('KENZO', KENZO, 1160, -1, 'stand', V['KENZO'])
    s.who('KARL', KARL, 800, 1, 'stand', V['KARL'])
    s.who('MORI', MORI, 1530, -1, 'stand', V['MORI'])
    s.prop(STOOL, 985, 900, z=2, rot=4)
    s.tell('In April they had a fight. It was about a chair.', 'WS', cam=PUSH, wait=.3)
    s.talk(('KENZO', 'Idiot! One leg is too short!', dict(emo='angry', wait=.2, to='KARL')),
           ('KE', 'For the first time Karl shouted back. He did it in German.', dict(wait=.2, to='KENZO')),
           ('KARL', 'Idiot, always idiot! Do you know how many times I have written you that letter?', dict(emo='angry', wait=.2, to='KENZO')),
           ('KENZO', 'A hundred and seventeen.', dict(emo='angry', wait=.4, to='KARL', post=1.6, frame='CU')),
           ('MORI', 'Wait. You understand German?', dict(emo='surprised', wait=.3, to='KENZO')),
           ('KENZO', 'I understand a crooked chair.', dict(emo='firm', wait=.5, to='MORI', post=.9)), wide=None, every=9, group=['KENZO', 'KARL', 'MORI'], over=False)
    kind(s, 'MORI', 1)
    s.amb(PLANES, -11, t1='S1').amb(BIRDS, -9)
    s.cut('earth')
    return s


def s19():
    s = shop('S20', 'Red ink', 'xuan', 'ww1_ben_cang', rain=True)
    s.who('KARL', KARL, 850, 1, SQUAT, V['KARL'])
    s.who('HANA', HANA, 1230, -1, 'stand', V['HANA'], scale=1.15)
    s.prop(SLIPS, 1010, 905, z=6, scale=.95, day_=1., ra=1., sua=1.)
    s.tell('Karl went back to the toolbox and counted. There were one hundred and seventeen.', 'WS', cam=PUSH, wait=.5)
    s.shot('AT', at=(960, 855, 3.), lines=[('KE', 'And on every single one of them, very small, somebody had corrected his mistakes in red.', dict(wait=.4))], post=.8)
    s.shot('CU', on='KARL', lines=[('KARL', 'He fixed my spelling.', dict(tone='quiet', wait=1.))], do=[(0, 'KARL', 'emo', 'HC-MOT-055'), (0, 'KARL', 'look', (1000, 860))], post=1.4)
    s.talk(('HANA', 'That is my grandfather\'s red. I thought you knew.', dict(emo='calm', wait=.5)),
           ('KARL', 'He told me he couldn\'t read.', dict(emo='tears', wait=.5)),
           ('HANA', 'He tells everybody that. It saves a lot of time.', dict(emo='smile', wait=.4, post=1.)), wide=None, every=9)
    s.amb(RAIN, -6)
    s.music(LOW, -7, t0='S1', t1='S3')
    return s


def s20():
    s = shop('S21', 'Still some wood', 'xuan', 'cq_som_mai')
    s.who('KENZO', KENZO, 1150, -1, PLANE, V['KENZO'])
    s.who('KARL', KARL, 820, 1, PLANE, V['KARL'])
    s.tell('From that day on, both of them knew that the other one knew. Neither of them said a word about it.', 'WS', cam=PUSH, wait=.4)
    s.shot('MS', on=['KARL', 'KENZO'], lines=[('KE', 'But Hana noticed that the plane had stopped making that scratching noise.', dict(wait=.6))], post=1.2)
    s.talk(('KENZO', 'No letter today?', dict(emo='calm', wait=.4, do=[(0, 'KENZO', 'base', 'HC-MOT-016')])),
           ('KARL', 'I have run out of letters.', dict(emo='sad', wait=.6, do=[(0, 'KARL', 'base', 'HC-MOT-016')])),
           ('KENZO', 'Well. There is still some wood.', dict(emo='tender', wait=.7, post=1.2)), wide=None, every=9)
    s.amb(PLANES, -4).amb(FROGS, -12)
    s.cut('wave')
    return s


def s21():
    s = hall('S22', 'The last board', night=True)
    s.who('KENZO', KENZO, 700, 1, SQUAT, V['KENZO'])
    s.who('KARL', KARL, 1190, -1, SQUAT, V['KARL'])
    s.prop(BOARD, 945, 905, z=5, nam=True, scale=1.05, t1='S5').prop(BOARD, 945, 905, z=5, nam=True, up=True, scale=1.05, t0='S5')
    s.prop(LAMP, 560, 800, z=2, scale=.9)
    s.tell('On the last night of May they fitted the last board. Karl took the other end of it.', 'WS', cam=PUSH, wait=.4)
    s.shot('AT', at=(1010, 850, 2.6), lines=[('KE', 'He felt the marks under his fingers. Three. Five. Eight. Twelve. Nineteen.', dict(wait=.5))], cam=SLIDE, post=1.4)
    s.talk(('KARL', 'This is...', dict(emo='tears', tone='quiet', wait=.8)),
           ('KENZO', 'Old pine. It can carry a lot.', dict(emo='calm', tone='quiet', wait=.6)),
           ('KARL', 'I will stand somewhere else.', dict(emo='tears', wait=.6)),
           ('KENZO', 'You will stand on the circle. I have measured it.', dict(emo='firm', wait=.6, post=1.3)), wide=None, every=9, over=False)
    s.shot('AT', at=(945, 850, 2.4), dur=3., sfx=[(1., CLICK, -3, 0.)])
    s.amb(FROGS, -9)
    return s


def s22():
    s = hall('S23', 'The end of the sentence', night=True)
    s.who('KENZO', KENZO, 790, -1, 'sit_floor', V['KENZO'])
    s.who('KARL', KARL, 1130, 1, 'sit_floor', V['KARL'])
    s.prop(LAMP, 960, 806, z=2, scale=1.)
    s.prop(BAG, 1030, 900, z=6, held=False, scale=1.2, t0='S3')
    s.shot('WS', cam=PUSH, lines=[('KE', 'They sat down with the lamp between them. Neither looked at the other one.', dict(wait=.6))], post=.8)
    s.shot('CU', on='KARL', lines=[('KARL', 'I don\'t know if it was me. It was dark. Everybody was afraid.', dict(tone='quiet', wait=.9))], do=[(0, 'KARL', 'emo', 'HC-MOT-055'), (0, 'KARL', 'look', (1500, 700))], post=2.6)
    s.shot('CU', on='KENZO', lines=[('KENZO', 'And I never knew if I was teaching you, or guarding you.', dict(tone='quiet', wait=.8))], do=[(0, 'KENZO', 'emo', 'HC-MOT-054'), (0, 'KENZO', 'look', (400, 700))], post=1.6)
    s.shot('AT', at=(980, 850, 2.3), dur=2.8)
    s.shot('MCU', on='KARL', lines=[('KARL', 'And now?', dict(tone='quiet', wait=.6))], post=1.)
    s.shot('MCU', on='KENZO', lines=[('KENZO', 'Now you can plane a board.', dict(tone='quiet', wait=.8))], do=[('L0e', 'KENZO', 'emo', 'HC-MOT-052')], post=1.8)
    s.amb(FROGS, -7)
    return s


def s23():
    s = hall('S24', 'June 1, 1918', stage='xong', night=True, full=True)
    s.who('KENZO', KENZO, 470, 1, 'stand', V['KENZO'])
    s.who('SUMI', SUMI, 230, 1, 'stand', V['SUMI'])
    s.who('KARL', KARL, 960, 1, 'stand', V['KARL'], y=628, scale=.30, z=-40)
    s.crowd(CHOIR, 12, 740, 1180, 610, 616, ['HC-MOT-016', 'HC-MOT-002'], faces=[1, -1], seed=8, s0=.26, s1=.28, dim=.1, gap=(925, 995))
    s.shot('WS', cam=PUSH, lines=[('KE', 'On June 1, 1918, they played the whole of the Ninth. It was probably the first time that anybody had done that in Asia.', dict(wait=.6)),
                                 ('KE', 'When the big men began to sing the women\'s part, people laughed. After a while, nobody was laughing any more.', dict(wait=.6))], post=1.)
    s.talk(('SUMI', 'Come and sit down. You can\'t see his face from here.', dict(emo='tender', tone='quiet', wait=.4)),
           ('KENZO', 'I am not looking at his face. I am listening to the floor.', dict(emo='calm', tone='quiet', wait=.5)),
           ('SUMI', 'And?', dict(emo='worried', tone='quiet', wait=.5)),
           ('KENZO', 'It is not creaking. It is holding him.', dict(emo='tears', tone='quiet', wait=.8, post=1.6)), wide=None, every=9)
    s.shot('WS', cam=PULL, dur=4.5)
    s.amb(ROOM, -10).amb(CLAP, -5, t0='S5+1')
    s.music(ODE, 0, fade_in=1.)
    s.cut('lights')
    return s


def s24():
    s = home('S25', 'One line')
    s.who('KENZO', KENZO, 640, 1, CROSS, V['KENZO'])
    s.who('SUMI', SUMI, 1090, -1, CROSS, V['SUMI'])
    picture(s, 1290, 702)
    s.prop(BAG, 1395, 702, z=-16, held=False, scale=1.)
    s.tell('That night he stood the picture up again, and put the red bag beside it. Then he ground some ink and wrote a letter back.', 'WS', cam=PUSH, wait=.4)
    s.shot('AT', at=(1340, 650, 3.), dur=2.8)
    s.talk(('SUMI', 'What did you write to him?', dict(emo='tender', wait=.4)),
           ('KENZO', 'This word is spelled wrong.', dict(emo='calm', wait=.6)),
           ('SUMI', 'A hundred and seventeen letters. And he gets one line?', dict(emo='smile', wait=.5)),
           ('KENZO', 'He reads slowly.', dict(emo='tender', wait=.7, post=1.2)), wide=None, every=9, over=False)
    s.amb(INK, -7, t1='S1').amb(NIGHT, -10)
    return s


def s25():
    s = hall('S26', 'Taking it apart', look='ww1_ben_cang')
    s.who('KENZO', KENZO, 800, 1, 'stand', V['KENZO'])
    s.who('HANA', HANA, 1230, -1, 'stand', V['HANA'], scale=1.35)
    s.prop(BOARD, 1010, 900, z=2, moi=1.)
    s.shot('WS', cam=PUSH, lines=[('KE', 'In the spring of 1920 the prisoners went home. The camp was closed, and the stage was sold for its wood.', dict(wait=.5)), ('KE', 'Kenzo came for one board only.', dict(wait=.5))], post=.8)
    s.shot('AT', at=(1010, 590, 3.), lines=[('KE', 'Above the last mark there was a new one, a good hand higher than nineteen. Beside it somebody had carved a few words.', dict(wait=.5))], post=1.2)
    s.talk(('HANA', 'What did he write, Grandpa?', dict(emo='calm', wait=.5)),
           ('KENZO', 'Karl. Twenty-eight years old.', dict(emo='tears', wait=.9, post=1.)),
           ('HANA', 'So you can read?', dict(emo='surprised', wait=.4)),
           ('KENZO', 'I have just learned.', dict(emo='smile', wait=.8, post=1.2, frame='CU')),
           ('HANA', 'Is it spelled right?', dict(emo='smile', wait=.5)),
           ('KENZO', 'Every word.', dict(emo='tender', tone='quiet', wait=.8, post=1.)), wide=None, every=9)
    s.shot('WS', cam=PULL, dur=8.5, do=[(.5, 'KENZO', 'gesture', 'HC-MOT-047')])
    s.text('THE END', 'E-6.4', 'E', y=300, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=385, size=46, c='#efe2c8')
    s.amb(ROOM, -7).amb(BIRDS, -9)
    return s


def film():
    return make('WW1-07', 'The Carpenter Who Couldn\'t Read', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s10b, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25)],
                voices=dict(V), names={'SHIN': 'His son', 'WEISS': 'The conductor', 'MORI': 'The guard'},
                score=[dict(id=ODE, t0='S26+34', t1='S26e', gain=-2, fade_in=2., fade_out=3.)],
                chapters=[('The right spot', 'S1'), ('Push and pull', 'S4'), ('The first letter', 'S5'), ('Two pieces of wood', 'S7'), ('Sand', 'S12'), ('The third bowl', 'S15'), ('The first night', 'S17'),
                          ('Red ink', 'S20'), ('The last board', 'S22'), ('June 1, 1918', 'S24')])


THUMB = dict(scene='S20', at=14.2, text='117|LETTERS|NO REPLY', side='right', zoom=1.25, dx=-190, dy=0)
SEO = dict(
    title='The Prisoner Wrote Him 117 Letters. He Said He Couldn\'t Read.',
    alt_titles=['The Carpenter Who Couldn\'t Read | Japan, 1917', 'Why Would a Carpenter Pretend He Can\'t Read? (WW1 Japan)'],
    description="""Bando, Japan, 1917. A thousand German prisoners of war live in a camp among the rice fields. They bake bread, they build violins out of packing crates, and their conductor has decided to play the whole of Beethoven's Ninth Symphony.

They need a stage. The old carpenter who builds it is called Kenzo. He speaks as little as possible, and he tells everybody that he can't read.

Then a clumsy young prisoner named Karl asks to be his apprentice. Every evening Karl puts a piece of paper into the old man's toolbox. There is something he has to say, and he is learning Japanese just to say it.

The Carpenter Who Couldn't Read is an animated short film about the First World War in Asia, and about one of its strangest true stories: the camp in Bando, the instruments made by hand, the exhibition of March 1918, the men who sang the women's parts, and the concert of June 1, 1918. Kenzo, Karl, their families and the letters are invented.

New animated history stories on this channel. Subscribe if you like quiet mysteries with a real history behind them.""",
    keywords=['bando prisoner of war camp', 'beethoven ninth japan', 'ww1 japan', 'german prisoners in japan', 'ww1 story', 'animated short film', 'stickman animation', 'history animation', 'father and son story', 'forgiveness story',
              'plot twist story', 'sad animation', 'tsingtao 1914', 'forgotten history'],
    hashtags=['#WW1', '#AnimatedShortFilm', '#History', '#Japan'],
    playlist='Stickman Historical Cinema: World War I',
    pinned_comment='When did you guess what was in the letters?')
