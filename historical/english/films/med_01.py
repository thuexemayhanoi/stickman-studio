"""The Eastern Wall. English film from historical/films/MED-01.film.txt."""
from ..kit import CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

QUAN, VILLAGE, BAO, BONG, SAN, TRAN, WIFE, CLERK, SOLDIER = 'HC-CHR-062', 'HC-CHR-063', 'HC-CHR-153', 'HC-CHR-029', 'HC-CHR-046', 'HC-CHR-019', 'HC-CHR-007', 'HC-CHR-056', 'HC-CHR-066'
WORKERS = ['HC-CHR-061', 'HC-CHR-051', 'HC-CHR-024']
V = dict(QUAN='EN-02', MAI='EN-27', BAO='EN-29', BONG='EN-12', SAN='EN-13', CLERK='EN-10', W1='EN-04', W2='EN-09', ELDER='EN-16', OLD='EN-14', GIRL='EN-28')
KIEU = dict(MAI='7', BAO='0', ELDER='2', GIRL='2', CARRY='0')
ROCK, KITE, BUFF, COCK, DOG, RAIN, FROG, BUGS, GRASS, CROWD, SPADE, BEAN = (f'HC-SFX-{n:03d}' for n in (69, 129, 114, 101, 102, 103, 107, 21, 118, 31, 139, 149))
SITE, BIRDS, BAMBOO, THUNDER, FIRE, STREAM, LOW, STEPS, BOWL = (f'HC-SFX-{n:03d}' for n in (66, 112, 120, 106, 131, 109, 63, 37, 33))
GHOST, QUARREL, TENSE, NAMES, HEARTH, END, QUIET, SAD = (f'HC-MUS-{n:03d}' for n in (28, 63, 62, 64, 61, 65, 20, 75))
LAMP = {'f': 'HC-PRP-159'}
WALKERS = ['HC-MOT-077', 'HC-MOT-018']


def dress(scenes, table):
    """Characters drawn in several variants: pick one variant per cast key before the first shot of each scene."""
    for s in scenes:
        s.d['shots'][0]['do'][:0] = [[-1, k, 'set', {'kieu': table[k]}, {}] for k in s.d['cast'] if k in table]
    return scenes


def wall(id, title, look='med_lang_chieu', troi='chieu', fallen=False, people=True):
    s = Sc(id, title, 'HC-BG-046', look, 'yard', bg_opts=dict(troi=troi, sap=fallen, nguoi=people))
    return s.amb(BUGS, -3).amb(DOG, -10) if troi == 'dem' else s.amb(SITE, -6).amb(GRASS, -8)


def field(id, title, fires=5, rain=False):
    s = Sc(id, title, 'HC-BG-047', 'cq_dem_vay', 'outdoor', bg_opts=dict(lua=fires, mua=rain))
    return s.amb(RAIN if rain else FROG, -2).amb(BUGS, -7)


def house(id, title):
    s = Sc(id, title, 'HC-BG-017', 'ww1_lan_dem', 'hut', bg_opts=dict(mam=False))
    return s.amb(FIRE, -5).amb(BUGS, -9)


def bridge(id, title, look='med_lang_chieu'):
    s = Sc(id, title, 'HC-BG-066', look, 'outdoor')
    return s.amb(BAMBOO, -4).amb(STREAM, -6)


def s1():
    s = wall('S1', 'The wall that lies down', 'cq_dem_vay', 'dem', people=False)
    s.who('QUAN', QUAN, 640, 1, 'stand', V['QUAN'], hold=LAMP, hidden=True)
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.vfx('HC-VFX-035', 1120, 860, z=20, t0='S1', t1='S2', tuong=False, fall=.4, strength=.9)
    s.shot('WS', at=(960, 600, 1.), cam=SLIDE, lines=[('KE', 'In 1397, the biggest stone wall in the country was going up in just three months.', dict(wait=.8))], post=.4)
    s.shot('AT', at=(1080, 640, 1.5), dur=4.6, lines=[('KE', 'And every night, the same piece of it fell down.', dict(wait=2.2))], sfx=[(.1, ROCK, 5), (.3, LOW, 0)])
    s.tell(['The guards had seen lights. They had heard crying. Then all of the guards became ill, on the same afternoon.', 'So the foreman sent the one man on the site who did not believe in ghosts. He believed in string.'], 'MS', on='QUAN', cam=PUSH,
           do=[(0, 'QUAN', 'show'), (0, 'QUAN', 'look', (1300, 640)), (6.5, 'QUAN', 'emo', 'HC-MOT-061')], post=1.2)
    s.hush('WS', 'QUAN', 5.4, do=[(.3, 'QUAN', 'move', 1010, dict(gait='HC-MOT-023'))])
    s.card('THE EASTERN WALL', 'A ghost story from old Vietnam', 'S3+.2', 'S3+5.2')
    s.music(GHOST, -2, fade_in=1.5)
    return s.cut('mist')


def s2():
    s = Sc('S2', 'The man who walks backwards', 'HC-BG-048', 'trung_tinh', 'outdoor', bg_opts=dict(troi='sang'))
    s.who('BONG', BONG, 1130, 1, 'stand', V['BONG'])
    s.who('QUAN', QUAN, 1030, 1, 'stand', V['QUAN'])
    s.who('BAO', BAO, 575, 1, 'sit_floor', V['BAO'], y=722, z=31)
    s.prop('HC-PRP-054', 1690, z=-30, scale=.62, depth=.97, flip=True)
    s.prop('HC-PRP-125', 585, y=925, z=30, scale=1., t0='S2')
    s.crowd(WORKERS, 5, 1230, 1480, 876, 900, ['HC-MOT-076'], faces=-1, seed=3, s0=.92, s1=1., dim=.1)
    s.place('Tay Do, northern Vietnam, 1397', .4, 4.8)
    s.tell('The stone came from a hill two kilometres away. Some blocks weighed twenty tons. They moved on wooden rollers, stone balls, and shouting.', 'AT', at=(1300, 620, 1.1), cam=SLIDE, do=[(0, 'QUAN', 'hide'), (0, 'BAO', 'hide')], sfx=[(.6, ROCK, -6)])
    s.shot('MCU', on='BONG', lines=[('BONG', 'Pull! Dead or alive, but on time!', dict(wait=.3))], do=[('L0', 'BONG', 'emo', 'HC-MOT-058')], post=.7)
    s.tell('Quan was twenty-seven, and he measured things. To judge a line properly, he walked away from it. Backwards.', 'AT', at=(820, 640, 1.2),
           do=[(0, 'QUAN', 'show'), (0, 'BAO', 'show'), (0, 'BONG', 'hide'), (.6, 'QUAN', 'gesture', 'HC-MOT-147'), (5.8, 'QUAN', 'set', dict(rx=-.35, lnx=-.40, lfx=-.30), dict(fade=.3, dur=1.2))], post=.4)
    s.shot('MS', on=['BAO', 'QUAN'], lines=[('QUAN', 'Excuse me, uncle.', dict(wait=.2)), ('BAO', 'That is a buffalo.', dict(wait=.5)), ('QUAN', 'Excuse me, buffalo.', dict(wait=.7))],
           do=[(0, 'QUAN', 'move', 880, dict(dur=.01)), (.02, 'QUAN', 'face', 1), ('L0e', 'QUAN', 'face', -1), ('L1', 'QUAN', 'look', 'BAO')], sfx=[(.1, BUFF, -2)], post=.4)
    s.talk(('BAO', 'He says you walk like a crab.', dict(emo='smile')), ('QUAN', 'Crabs walk sideways.'), ('BAO', 'Then you are worse than a crab.', dict(post=1.)), wide=None)
    s.amb(SITE, -5).amb(BIRDS, -6)
    return s


def s3():
    s = wall('S3', 'Stone is lazy', 'cq_som_mai', 'suong', fallen=True, people=False)
    s.who('BONG', BONG, 760, 1, 'stand', V['BONG'])
    s.who('SAN', SAN, 1330, -1, 'sit_floor', V['SAN'])
    s.who('QUAN', QUAN, 1060, -1, 'stand', V['QUAN'])
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.tell('In the morning, the eastern wall was lying in the grass again.', 'WS', on=['BONG', 'SAN'], at=(1000, 620, 1.05), cam=PUSH, post=.4)
    s.talk(('BONG', 'Three times! Three times I have built this wall!', dict(emo='angry', act='stamp', to='SAN')),
           ('SAN', 'Maybe you patted it too hard.', dict(to='BONG', emo='smile', post=.7)),
           ('QUAN', 'Stone does not fall by itself. Stone is lazy.', dict(to='BONG', emo='doubt')),
           ('BONG', 'Then who pushed it?', dict(to='QUAN', emo='worried')),
           ('SAN', 'Ask the men. So far they have counted eleven ghosts. One of them was riding a duck.', dict(to='BONG', post=1.)), wide=None, every=9)
    s.tell('Foreman Bong carried a whip, which he had never used, and seven charms against ghosts, which he used all day.', 'MS', on='BONG', do=[(0, 'BONG', 'emo', 'HC-MOT-057'), (.6, 'BONG', 'gesture', 'HC-MOT-206')], post=.8)
    s.music(QUARREL, -6, fade_in=1.)
    return s


def s4():
    s = wall('S4', 'A volunteer')
    s.who('BONG', BONG, 620, 1, 'stand', V['BONG'])
    s.who('QUAN', QUAN, 1330, -1, 'stand', V['QUAN'])
    s.crowd(WORKERS, 9, 900, 1840, 868, 905, ['HC-MOT-010', 'HC-MOT-001'], faces=-1, seed=5, s0=.9, s1=1., dim=.12, look='BONG', gap=(1210, 1450))
    s.shot('WS', on=['BONG', 'QUAN'], lines=[('BONG', 'Who here is not afraid of ghosts? Raise your hand!', dict(wait=.6))], do=[(0, 'BONG', 'emo', 'HC-MOT-063'), ('L0+1.4', 'QUAN', 'gesture', 'HC-MOT-196')], post=.8)
    s.tell('Nobody moved. Except Quan. His arm was already in the air. He was measuring the scaffold.', 'MS', on='QUAN', do=[(.2, 'QUAN', 'gesture', 'HC-MOT-196'), (0, 'QUAN', 'look', (900, 300))], post=.4)
    s.talk(('BONG', 'Excellent! We have a hero!', dict(emo='smile', hear='surprised')),
           ('QUAN', 'I was measuring the scaffold.', dict(emo='worried')),
           ('BONG', 'And tonight you will measure a ghost. In three days, an inspector comes from the court.', dict(emo='firm')),
           ('BONG', 'If that wall is lying down when he gets here, then so will I.', dict(tone='quiet', emo='afraid', post=1.1)), wide=None, every=9)
    s.amb(CROWD, -9)
    return s.cut('cloth')


def s5():
    s = wall('S5', 'One bowl')
    s.who('TRAN', TRAN, 1500, 1, 'stand', y=880, scale=.93)
    s.who('WIFE', WIFE, 1660, -1, 'stand', y=880, scale=.93)
    s.who('QUAN', QUAN, 480, 1, 'stand', V['QUAN'])
    s.who('SAN', SAN, 740, 1, 'sit_floor', V['SAN'])
    s.prop('HC-PRP-057', 1590, 890, z=6, scale=1.15, held=False, mo=0)
    s.tell(['One man on the site never shouted. He was an official, in an old blue robe, and he answered for the eastern wall.', 'He carried stones with everyone else. At noon his wife brought rice, wrapped in a blue cloth. They ate it from one bowl.'], 'AT', at=(1430, 650, 1.45), cam=PUSH,
           do=[(3.5, 'TRAN', 'gesture', 'HC-MOT-044'), (8., 'WIFE', 'gesture', 'HC-MOT-028'), (9., 'TRAN', 'gesture', 'HC-MOT-029')], post=.8)
    s.talk(('SAN', 'Kindest official I have ever worked for.', dict(do=[(0, 'QUAN', 'look', (1500, 650)), (0, 'SAN', 'look', (1500, 700))])),
           ('QUAN', 'That is good.', dict(emo='smile')),
           ('SAN', 'That is bad. When a wall falls, nobody remembers who carried the stones. They will remember that his name is Tran.', dict(emo='worried', hear='worried', say='That is bad. When a wall falls, nobody remembers who carried the stones. They will remember that his name is Trahn.', post=.7)), wide='FS')
    s.tell('Tran was the name of the royal family. That year, it was not a healthy name to have.', 'AT', at=(1500, 640, 1.7), post=.8, do=[(.5, 'TRAN', 'look', 'WIFE'), (.5, 'WIFE', 'emo', 'HC-MOT-052')])
    s.amb(BIRDS, -7)
    s.music(HEARTH, -5, fade_in=1.5)
    return s


def s6():
    s = field('S6', 'The first watch', 7)
    s.who('QUAN', QUAN, 560, 1, 'stand', V['QUAN'], hold=LAMP)
    s.vfx('HC-VFX-070', 0, 0, z=-40, opts=dict(y=800, x=(900, 1850), n=5, ruong=False))
    s.crowd([VILLAGE], 7, 1000, 1800, 806, 826, WALKERS, faces=-1, seed=8, s0=.55, s1=.6, dim=.0, drift=-26., depth=.9)
    s.vfx('HC-VFX-002', 960, 860, z=40)
    s.tell('Quan took a lamp, a ball of string, and nobody else, because nobody else would come.', 'WS', on='QUAN', at=(700, 600, 1.15), cam=PUSH, do=[(.6, 'QUAN', 'emo', 'HC-MOT-056')], post=.6)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'Marsh lights. Only marsh lights. My grandmother had them behind the house.', dict(tone='quiet', wait=.4))], do=[(0, 'QUAN', 'look', (1400, 640))], post=.8)
    s.shot('AT', at=(1330, 640, 1.65), dur=5.2, cam=SLIDE, sfx=[(.3, KITE, -5), (1.5, LOW, -4)])
    s.shot('CU', on='QUAN', lines=[('QUAN', 'Ghosts have to carry things too?', dict(tone='quiet', wait=.9))], do=[(0, 'QUAN', 'look', (1400, 640)), (0, 'QUAN', 'emo', 'HC-MOT-057'), ('L0', 'QUAN', 'emo', 'HC-MOT-061')], post=.9)
    s.tell('Then he did a very brave thing. He stood perfectly still until it was morning.', 'MS', on='QUAN', do=[(.4, 'QUAN', 'gesture', 'HC-MOT-231')], post=1.)
    s.music(GHOST, -3, fade_in=1.)
    return s.cut('mist')


def s7():
    s = wall('S7', 'A ghost with a spade', 'cq_som_mai', 'suong', fallen=True, people=False)
    s.who('QUAN', QUAN, 1010, 1, 'squat', V['QUAN'], hold={'n': 'HC-PRP-018'})
    s.who('SAN', SAN, 1290, -1, 'squat', V['SAN'])
    s.d['cast']['QUAN']['hold'] = {}
    s.prop('HC-PRP-055', 1150, 916, z=20, scale=.62, bui=.7, day_=False, phu=0.)
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.shot('FS', on=['QUAN', 'SAN'], cam=PUSH, lines=[('QUAN', 'Look at this hole. It is under the wall, and it has corners. Who ever heard of a ghost with a spade?', dict(wait=.6))], do=[(0, 'QUAN', 'look', (1150, 930)), ('L0+3', 'QUAN', 'look', 'SAN')], sfx=[(.2, COCK, -8)], post=.4)
    s.talk(('SAN', 'A carpenter, maybe. They are proud people.', dict(emo='smile')),
           ('QUAN', 'And here, a footprint. A small one. Then another, a long way off.', dict(emo='doubt', do=[('L0', 'QUAN', 'look', (900, 930))])),
           ('SAN', 'So?'),
           ('QUAN', 'So the ghost was skipping.', dict(post=.6)),
           ('SAN', 'Then I know two things about him. He is about ten, and he is having a lovely time.', dict(emo='smile', hear='doubt', post=1.)), wide=None, every=9)
    s.amb(BIRDS, -6)
    return s.cut('egrets')


def s8():
    s = bridge('S8', 'She cries best')
    s.who('BAO', BAO, 1130, -1, 'sit_floor', V['BAO'])
    s.who('QUAN', QUAN, 830, 1, 'stand', V['QUAN'])
    s.tell('There was one ten-year-old in the village who was always near the wall. And always yawning.', 'WS', on=['QUAN', 'BAO'], cam=PUSH, do=[(1.5, 'BAO', 'gesture', 'HC-MOT-236')], post=.4)
    s.talk(('QUAN', 'You look tired, Bao.', dict(emo='smile')),
           ('BAO', 'I never go to the wall at night.', dict(emo='firm', post=.4)),
           ('QUAN', 'I did not ask that.', dict(emo='doubt')),
           ('BAO', 'And I am not the one who cries, either. Granny Mai cries best.', dict(post=1.2, do=[('L0e', 'BAO', 'gesture', 'HC-MOT-231')])),
           ('QUAN', 'Who is Granny Mai?', dict(tone='quiet')),
           ('BAO', 'Nobody. She is a ghost.', dict(emo='worried')),
           ('QUAN', 'The ghost has a name. And the name is Mai.', dict(emo='doubt', post=.6)),
           ('BAO', 'I have to go and wash my buffalo.', dict(emo='worried')),
           ('QUAN', 'Your buffalo is standing in the river.', dict(post=.5)),
           ('BAO', 'He still feels dirty.', dict(emo='afraid', do=[('L0e', 'BAO', 'base', 'HC-MOT-016')], post=1.1)), wide=None, every=6)
    s.music(QUARREL, -7, fade_in=1.)
    return s


def s9():
    s = wall('S9', 'Put out that lamp', 'cq_dem_vay', 'dem', people=False)
    s.who('QUAN', QUAN, 700, 1, 'squat', V['QUAN'], hold=LAMP)
    s.who('MAI', VILLAGE, 1010, -1, 'stick', V['MAI'], hidden=True)
    s.crowd([VILLAGE], 9, 1220, 1850, 872, 905, ['HC-MOT-016', 'HC-MOT-010'], faces=-1, seed=12, s0=.9, s1=1., dim=.0, look='QUAN')
    s.prop('HC-PRP-055', 860, 918, z=20, scale=.8, phu=.5)
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.tell('The second night, Quan got into the hole himself, and waited. Around midnight, a pair of hands came down out of the dark, and gently picked up a jar.', 'AT', at=(640, 660, 1.85), cam=PUSH, do=[(0, 'QUAN', 'emo', 'HC-MOT-064'), (6.2, 'QUAN', 'gesture', 'HC-MOT-048')], sfx=[(5.8, SPADE, -6)], post=.8)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'Got you!', dict(wait=.4))], do=[(0, 'QUAN', 'base', 'HC-MOT-016'), (0, 'QUAN', 'emo', 'HC-MOT-063'), (.1, 'QUAN', 'look', 'MAI')], post=.3)
    s.shot('WS', on=['QUAN', 'MAI'], at=(1080, 600, 1.05), lines=[('MAI', 'Put out that lamp, young man. You are blinding the elders.', dict(wait=1.4))], do=[(0, 'MAI', 'show'), (0, 'QUAN', 'emo', 'HC-MOT-059')], sfx=[(.2, 'HC-SFX-071', 0)], post=.6)
    s.talk(('QUAN', 'You are people.', dict(tone='quiet', emo='surprised')),
           ('MAI', 'And you are standing on my grandfather.', dict(emo='firm', post=.8)),
           ('MAI', 'A little to the left.', dict(emo='firm', do=[(.3, 'QUAN', 'move', 640, dict(dur=1.))], post=.7)),
           ('MAI', 'That is my grandmother.', dict(emo='tired', do=[(.2, 'QUAN', 'gesture', 'HC-MOT-048')], post=1.)), wide=None, every=9)
    s.tell('There were no ghosts under the eastern wall. There were only relatives.', 'FS', on=['QUAN', 'MAI'], post=1.4)
    s.music(TENSE, -5, t0='S0', fade_in=1.)
    return s.cut('earth')


def s10():
    s = house('S10', 'Thirty-six beans')
    s.who('MAI', VILLAGE, 780, 1, 'sit_floor', V['MAI'])
    s.who('QUAN', QUAN, 1110, -1, 'sit_floor', V['QUAN'])
    s.prop('HC-PRP-056', 945, 905, z=10, scale=.62, long_=None, com=(0, 0, .5, 0, .3), dua=0, hoi=False)
    s.tell('For three hundred years, the village of An Ton had buried its dead in that field. Then somebody at court drew a line on a map.', 'AT', at=(970, 690, 1.45), cam=PUSH, sfx=[(5.8, BEAN, -4)])
    s.talk(('MAI', 'One bean for each grave. Thirty-six under the wall. We have moved twenty-one. Fifteen to go.', dict(emo='tired')),
           ('QUAN', 'Did you ask for permission?', dict(emo='worried')),
           ('MAI', 'Three times. They told me the wall must be finished in three months. For the dead, they had no date at all.', dict(emo='firm', hear='sad', post=.7)),
           ('QUAN', 'But every time you dig, it falls. One night it will fall on you.', dict(emo='worried')),
           ('MAI', 'So teach us. You measure things. Tell us how to dig so that it stays up.', dict(emo='firm')),
           ('QUAN', 'I am supposed to catch you.', dict(tone='quiet')),
           ('MAI', 'Well, you have caught us. Drink your tea.', dict(emo='tender', post=1.3)), wide=None, every=9)
    s.music(HEARTH, -6, fade_in=1.5)
    return s


def s11():
    s = wall('S11', 'The first lie', 'cq_ngay_gio')
    s.who('BONG', BONG, 700, 1, 'stand', V['BONG'])
    s.who('QUAN', QUAN, 990, -1, 'stand', V['QUAN'])
    s.who('BAO', BAO, 1480, -1, 'stand', V['BAO'], y=880, scale=.95)
    s.crowd(WORKERS, 4, 1600, 1850, 868, 890, ['HC-MOT-010'], faces=-1, seed=6, dim=.2, look='QUAN')
    s.talk(('BONG', 'Well? You were there all night. What was it?', dict(emo='afraid')), wide='FS')
    s.tell('He was going to tell the truth. He had the words ready. Then he saw the boy.', 'CU', on='QUAN', do=[(0, 'QUAN', 'look', 'BONG'), (3.4, 'QUAN', 'look', 'BAO')], post=.3)
    s.hush('MCU', 'BAO', 2.2, emo='afraid', do=[(0, 'BAO', 'look', 'QUAN')])
    s.talk(('QUAN', 'A ghost.', dict(tone='quiet', do=[(0, 'QUAN', 'emo', 'HC-MOT-057')], hear='afraid')),
           ('BONG', 'One ghost?', dict(tone='quiet', emo='afraid')),
           ('QUAN', 'Many.', dict(post=.5)),
           ('BONG', 'What do they want?', dict(emo='afraid')),
           ('QUAN', 'Three nights. With nobody near the wall. Then they will be finished.', dict(emo='firm')),
           ('BONG', 'Finished with what?', dict(emo='doubt', post=.9)),
           ('QUAN', 'Haunting.', dict(emo='worried', post=1.1)), wide=None, every=9)
    s.tell('Quan had never told a lie before. He had no idea how big they grow.', 'MS', on=['BONG', 'QUAN'], do=[(.5, 'BONG', 'gesture', 'HC-MOT-206')], post=.8)
    return s


def s12():
    s = bridge('S12', 'Lessons in haunting', 'cq_dem_vay')
    s.who('QUAN', QUAN, 640, 1, 'stand', V['QUAN'])
    s.who('MAI', VILLAGE, 940, -1, 'stick', V['MAI'])
    s.who('ELDER', VILLAGE, 1200, -1, 'stick', V['ELDER'])
    s.who('BAO', BAO, 1420, -1, 'stand', V['BAO'])
    s.shot('WS', on=['QUAN', 'BAO'], cam=PUSH, lines=[('QUAN', 'If we are going to be ghosts, we must be good ones. Cry for me, please.', dict(wait=.8)), ('ELDER', 'Ooooh. Ooooh. Oh.', dict(wait=.5, say='Ooooh! Ooooh! Oh!'))], do=[(0, 'QUAN', 'emo', 'HC-MOT-063'), ('L1', 'ELDER', 'gesture', 'HC-MOT-039')], post=.6)
    s.talk(('QUAN', 'Too fast. Nobody is afraid of a ghost in a hurry.', dict(emo='doubt', to='ELDER')),
           ('ELDER', 'I have cried like that at funerals for forty years. Nobody has complained.', dict(emo='angry', to='QUAN')),
           ('MAI', 'Nobody could. They were dead.', dict(to='ELDER', emo='calm', post=.7)),
           ('QUAN', 'And walk three paces apart. No talking. Ghosts do not discuss the price of ducks.', dict(emo='firm', to='MAI')),
           ('BAO', 'Can I fly the kite with the whistle on it?', dict(to='QUAN', emo='smile', sfx=[('L0e', KITE, -2)], post=1.)),
           ('QUAN', 'Yes. The kite is excellent. The kite is better than all of you.', dict(to='BAO', emo='smile', post=1.)), wide=None, every=9)
    s.music(QUARREL, -3, fade_in=.8)
    return s.cut('cloth')


def s13():
    s = wall('S13', 'We are moving house', 'cq_dem_vay', 'dem', people=False)
    s.who('MAI', VILLAGE, 1090, -1, 'kneel', V['MAI'])
    s.who('QUAN', QUAN, 780, 1, 'kneel', V['QUAN'])
    s.prop('HC-PRP-055', 935, 916, z=20, scale=.9, phu=.5)
    s.prop('HC-PRP-055', 1260, 890, z=-10, scale=.72, phu=1.)
    s.prop('HC-PRP-055', 1350, 890, z=-10, scale=.8, phu=1.)
    s.crowd([VILLAGE], 6, 1420, 1850, 870, 900, ['HC-MOT-016', 'HC-MOT-044'], faces=-1, seed=4, s0=.9, s1=1., dim=0., look='MAI')
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.tell('He showed them how to prop the earth, and dig from the side. That night they moved five graves, and the wall did not even notice.', 'WS', on=['QUAN', 'MAI'], at=(1080, 600, 1.05), cam=PUSH, sfx=[(1., SPADE, -5), (4., SPADE, -7)])
    s.shot('MS', on=['QUAN', 'MAI'], lines=[('MAI', 'Uncle Thor. Wake up. We are moving house.', dict(tone='quiet', wait=.5)), ('QUAN', 'Can he hear you?', dict(tone='quiet', wait=.4)), ('MAI', 'He never listened when he was alive. But one says it anyway.', dict(tone='quiet', wait=.4))],
           do=[(0, 'MAI', 'look', (935, 880)), ('L1', 'QUAN', 'look', 'MAI'), ('L2', 'MAI', 'look', 'QUAN'), ('L2', 'MAI', 'emo', 'HC-MOT-052')], post=1.2)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'This one weighs nothing at all.', dict(tone='quiet', wait=.5))], do=[(0, 'QUAN', 'look', (935, 880)), (0, 'QUAN', 'emo', 'HC-MOT-062')], post=.6)
    s.shot('CU', on='MAI', lines=[('MAI', 'She died in the hungry year. Walk softly.', dict(tone='sad', wait=.4))], do=[(0, 'MAI', 'look', (935, 880)), (0, 'MAI', 'emo', 'HC-MOT-054')], post=2.2)
    s.d['shots'][0]['sfx'].append([.2, LOW, -8])
    s.music(NAMES, -3, fade_in=1.5)
    return s.cut('glow')


def s14():
    s = wall('S14', 'What the ghosts want', 'med_lang_chieu')
    s.who('W1', 'HC-CHR-024', 640, 1, 'stand', V['W1'])
    s.who('W2', 'HC-CHR-061', 900, -1, 'stand', V['W2'])
    s.who('SAN', SAN, 1240, -1, 'sit_floor', V['SAN'])
    s.who('QUAN', QUAN, 1560, -1, 'stand', V['QUAN'])
    s.crowd(WORKERS, 6, 1000, 1850, 862, 878, ['HC-MOT-010', 'HC-MOT-001'], faces=-1, seed=15, s0=.86, s1=.92, dim=.25)
    s.shot('MS', on=['W1', 'W2'], lines=[('W1', 'The ghosts want three nights.', dict(wait=.3)), ('W2', 'I heard they want three men.', dict(wait=.3)), ('W1', 'My cousin says one man. But an important one.', dict(wait=.3))], do=[(0, 'W1', 'look', 'W2'), (0, 'W2', 'look', 'W1'), ('L2', 'W1', 'gesture', 'HC-MOT-200')], post=.5)
    s.shot('MCU', on='W2', over='W1', lines=[('W2', 'Whose piece of the wall is it, anyway?', dict(tone='quiet', wait=.4))], do=[(0, 'W2', 'look', 'W1'), (0, 'W2', 'emo', 'HC-MOT-061')], post=1.)
    s.tell(['A lie is like a cart on a hill. In the morning Quan had let go of three nights.', 'By noon it was a life. And by evening, it had a name.'], 'AT', at=(1400, 660, 1.5), cam=PUSH, do=[(0, 'QUAN', 'look', 'W1'), (1.5, 'QUAN', 'emo', 'HC-MOT-056'), (5., 'SAN', 'look', 'QUAN'), (7.5, 'QUAN', 'emo', 'HC-MOT-057')], post=1.2)
    s.amb(CROWD, -7)
    s.music(TENSE, -6, fade_in=1.)
    return s


def s15():
    s = wall('S15', 'The good half', 'med_lang_chieu', people=False)
    s.who('WIFE', WIFE, 1390, -1, 'stand')
    s.who('QUAN', QUAN, 1090, 1, 'stand', V['QUAN'])
    s.prop('HC-PRP-057', 1480, 893, z=6, scale=.8, held=False, mo=0)
    s.tell('Under the kapok tree, the wife of the official was waiting. She had heard that this was the man who watched the wall at night.', 'AT', at=(1260, 660, 1.5), cam=PUSH, do=[(0, 'QUAN', 'look', 'WIFE'), (0, 'WIFE', 'look', 'QUAN'), (4.2, 'WIFE', 'gesture', 'HC-MOT-028')], post=.4)
    s.tell('She did not say a word. She had saved him the good half of the bowl.', 'MCU', on='WIFE', do=[(0, 'WIFE', 'emo', 'HC-MOT-062')], post=.8)
    s.shot('CU', on='QUAN', lines=[('QUAN', 'Thank you. I have already eaten.', dict(tone='quiet', wait=1.))], do=[(0, 'QUAN', 'look', 'WIFE'), (0, 'QUAN', 'emo', 'HC-MOT-054'), ('L0e+.4', 'QUAN', 'look', (900, 880))], post=1.8)
    s.tell('He had not eaten since the morning before.', 'WS', on=['QUAN', 'WIFE'], do=[(.2, 'QUAN', 'face', -1), (.6, 'QUAN', 'move', 700, dict(gait='HC-MOT-018'))], post=1.)
    s.amb('HC-SFX-029', -10)
    return s


def s16():
    s = field('S16', 'Afraid of the dark', 0, True)
    s.who('QUAN', QUAN, 760, 1, 'stand', V['QUAN'])
    s.who('MAI', VILLAGE, 480, 1, 'stick', V['MAI'])
    s.who('BAO', BAO, 1060, -1, 'stand', V['BAO'])
    s.crowd([VILLAGE], 5, 80, 400, 872, 900, ['HC-MOT-016', 'HC-MOT-003'], faces=1, seed=9, s0=.9, s1=1., dim=0., look='BAO', emo='HC-MOT-056')
    s.vfx('HC-VFX-004', 0, 0, screen=True, z=70)
    s.prop('HC-PRP-055', 1140, 914, z=22, scale=.6, phu=1., t1='S3')
    s.prop('HC-PRP-055', 905, 916, z=22, scale=.6, phu=1., t0='S3')
    s.vfx('HC-VFX-035', 1330, 890, z=24, t0='S1', t1='S2', tuong=False, fall=.5, strength=.8)
    s.tell('The second night, it rained. The props began to slide. Everybody got out, and Quan counted heads, twice.', 'WS', on=['MAI', 'BAO'], at=(800, 600, 1.05), cam=PUSH, do=[(0, 'BAO', 'hide'), (2., 'QUAN', 'emo', 'HC-MOT-056')], sfx=[(.4, THUNDER, 0)], post=.2)
    s.shot('MS', on='QUAN', lines=[('QUAN', 'Bao! Leave it! Come out!', dict(tone='shout', wait=.2))], do=[(0, 'QUAN', 'emo', 'HC-MOT-057'), (0, 'QUAN', 'look', (1250, 860)), (0, 'BAO', 'show'), (0, 'BAO', 'base', 'HC-MOT-007')], sfx=[(.2, ROCK, 0)], post=.2)
    s.shot('MCU', on='BAO', lines=[('BAO', 'My little brother is in here! He is afraid of the dark!', dict(wait=.3))], do=[(0, 'BAO', 'emo', 'HC-MOT-055'), (0, 'BAO', 'look', (1140, 900))], post=.8)
    s.hush('FS', ['QUAN', 'BAO'], 3.4, do=[(0, 'BAO', 'base', 'HC-MOT-016'), (0, 'QUAN', 'base', 'HC-MOT-008'), (0, 'QUAN', 'move', 830), (.7, 'QUAN', 'gesture', 'HC-MOT-190'), (.2, 'BAO', 'move', 985)], sfx=[(.2, 'HC-SFX-155', 0)])
    s.shot('MS', on=['MAI', 'QUAN'], lines=[('MAI', 'You foolish child. You foolish, foolish child.', dict(tone='sad', wait=.4))], do=[(0, 'MAI', 'emo', 'HC-MOT-055'), (0, 'MAI', 'move', 610), (0, 'MAI', 'look', 'BAO')], post=.6)
    s.shot('CU', on='BAO', lines=[('BAO', 'He is all right, Granny. He did not even wake up.', dict(tone='quiet', wait=.4))], do=[(0, 'BAO', 'look', (905, 880)), (0, 'BAO', 'emo', 'HC-MOT-238')], post=2.2)
    s.music(TENSE, -4, t1='S3e', fade_in=.6)
    return s.cut('wave')


def s17():
    s = wall('S17', 'The inspector', 'ww1_ben_cang', 'suong', fallen=True, people=False)
    s.who('BONG', BONG, 660, 1, 'stand', V['BONG'])
    s.who('QUAN', QUAN, 930, -1, 'stand', V['QUAN'])
    s.who('CLERK', CLERK, 1560, -1, 'stand', V['CLERK'], hidden=True)
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.shot('WS', on=['BONG', 'QUAN'], at=(980, 600, 1.05), lines=[('BONG', 'Down again! All of it! No more nights! They do not want nights. They have come for somebody.', dict(wait=.8))], do=[(0, 'BONG', 'emo', 'HC-MOT-057'), ('L0', 'BONG', 'gesture', 'HC-MOT-050')], post=.4)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'It was the rain. It was only the rain.', dict(wait=.3, tone='quiet'))], do=[(0, 'QUAN', 'look', 'BONG'), (0, 'QUAN', 'emo', 'HC-MOT-056')], post=.6)
    s.tell(['The inspector arrived that same morning. He did not ask about rain, or mud, or stone.'], 'MS', on='CLERK', cam=PUSH, do=[(0, 'CLERK', 'show'), (0, 'CLERK', 'move', 1330, dict(gait='HC-MOT-024'))], post=.2)
    s.shot('CU', on='CLERK', lines=[('CLERK', 'Whose piece of the wall is this?', dict(wait=.4))], do=[(0, 'CLERK', 'look', 'BONG')], post=1.6)
    s.amb('HC-SFX-029', -8)
    s.music(TENSE, -5, t0='S2', fade_in=1.)
    return s


def s18():
    s = wall('S18', 'A kind of sum', 'cq_dem_vay', 'suong', people=False)
    s.who('TRAN', TRAN, 1290, 1, 'stand', y=868, scale=.8, z=-20)
    s.who('G1', SOLDIER, 1190, 1, 'stand', y=868, scale=.8, z=-22)
    s.who('G2', SOLDIER, 1390, 1, 'stand', y=868, scale=.8, z=-22)
    s.who('QUAN', QUAN, 830, 1, 'stand', V['QUAN'])
    s.who('SAN', SAN, 560, 1, 'sit_floor', V['SAN'])
    s.tell('They took the man in the blue robe that evening. He walked between two soldiers, and he wished them both good night.', 'AT', at=(1430, 640, 1.6), do=[(.3, k, 'move', x, dict(dur=9., gait='HC-MOT-018')) for k, x in (('G1', 1640), ('TRAN', 1740), ('G2', 1840))], post=1.)
    s.talk(('QUAN', 'The ghost was me. I made it up.', dict(tone='quiet', emo='afraid', do=[(0, k, 'hide') for k in ('G1', 'G2', 'TRAN')])),
           ('SAN', 'I know. I only have one good eye, but it is a very good one.', dict(emo='calm')),
           ('QUAN', 'Then I must tell them.', dict(emo='firm')),
           ('SAN', 'Tell them now, and a whole village goes down with him.', dict(emo='tired', hear='worried')),
           ('QUAN', 'And if I say nothing?', dict(tone='quiet')),
           ('SAN', 'Then only one man does. That is the kind of sum they do at court. I never liked it.', dict(emo='sad', tone='quiet', post=1.8)), wide='FS', every=9)
    s.music(QUIET, -2, fade_in=1.5)
    s.amb(DOG, -9)
    return s


def s19():
    s = house('S19', 'The last bean')
    s.who('MAI', VILLAGE, 780, 1, 'sit_floor', V['MAI'])
    s.who('QUAN', QUAN, 1110, -1, 'sit_floor', V['QUAN'], emo='sad')
    s.prop('HC-PRP-056', 945, 905, z=10, scale=.62, long_=None, com=(0, 0, .3, 0, 0), dua=0, hoi=False)
    s.tell('On the third night there was one bean left. It was the oldest grave, and the deepest. The first man who ever farmed that valley.', 'AT', at=(970, 690, 1.45), cam=PUSH, sfx=[(.8, BEAN, -10)], post=.3)
    s.talk(('QUAN', 'One more hour, and you will have them all.', dict(tone='quiet')),
           ('MAI', 'And the man in blue?', dict(emo='worried')),
           ('QUAN', 'At dawn. They say the wall is asking for a man. So they will wall him in.', dict(emo='tears', tone='sad', hear='afraid', post=2.))
           , wide=None, every=9)
    s.shot('CU', on='MAI', lines=[('MAI', 'Our first grandfather has been lying there alone for three hundred years. He can wait.', dict(tone='quiet', wait=.8)), ('MAI', 'That man has a wife, and she is standing outside.', dict(wait=.5))],
           do=[(0, 'MAI', 'look', (945, 860)), ('L1', 'MAI', 'look', 'QUAN'), ('L1', 'MAI', 'emo', 'HC-MOT-063')], sfx=[('L0e+.2', BEAN, -12)], post=.8)
    s.talk(('MAI', 'Get up. We are going to confess.', dict(emo='firm', do=[('L0', 'MAI', 'base', 'HC-MOT-004')])),
           ('QUAN', 'They will arrest you.', dict(emo='worried', do=[(0, 'QUAN', 'base', 'HC-MOT-016')])),
           ('MAI', 'They will have to catch me first. I am nearly sixty, with bad knees. It should not take them long.', dict(emo='calm', post=1.)), wide=None, every=9)
    s.music(NAMES, -5, t0='S0', fade_in=2.)
    return s.cut('door')


def s20():
    s = Sc('S20', 'Against the stones', 'HC-BG-048', 'ww1_binh_minh', 'outdoor', bg_opts=dict(troi='chieu', nguoi=False))
    s.who('BONG', BONG, 1010, -1, 'stand', V['BONG'])
    s.who('MAI', VILLAGE, 180, 1, 'stick', V['MAI'])
    s.who('QUAN', QUAN, -60, 1, 'stand', V['QUAN'])
    s.prop('HC-PRP-054', 1500, z=-30, scale=.62, depth=.97, flip=True)
    s.crowd(WORKERS, 5, 1080, 1290, 876, 900, ['HC-MOT-076'], faces=-1, seed=3, s0=.92, s1=1., dim=.1)
    s.tell('They ran against the stream of stone. Everybody else was going the other way.', 'WS', on=['MAI', 'BONG'], at=(760, 610, 1.05), do=[(0, 'MAI', 'move', 760, dict(gait='HC-MOT-019', dur=4.4)), (.4, 'QUAN', 'move', 540, dict(gait='HC-MOT-021', dur=4.))], sfx=[(.3, ROCK, -4)], post=.3)
    s.talk(('BONG', 'You! Where are you going? What is this?', dict(emo='angry', to='MAI')),
           ('MAI', 'I am the ghost.', dict(emo='firm', to='BONG', post=.9)),
           ('BONG', 'You are very short.', dict(emo='doubt', to='MAI', post=.5)),
           ('QUAN', 'There never was a ghost. I made it up. They were moving their graves. Please. Stop the stones!', dict(to='BONG', emo='afraid', hear='surprised', post=.5)), wide=None, every=9)
    s.tell('In fourteen years, Foreman Bong had never once been late. And nothing had ever been his fault.', 'CU', on='BONG', do=[(0, 'BONG', 'look', 'QUAN'), (0, 'BONG', 'emo', 'HC-MOT-061')], post=.4)
    s.shot('MS', on='BONG', lines=[('BONG', 'Halt! Everybody, halt!', dict(tone='shout', wait=.4)), ('BONG', 'I have never taken the blame for anything in my life. Let us go and see what it is like.', dict(wait=.9))],
           do=[('L0', 'BONG', 'face', 1), ('L0', 'BONG', 'emo', 'HC-MOT-063'), ('L1', 'BONG', 'face', -1), ('L1', 'BONG', 'look', 'MAI')], post=.6)
    s.amb(SITE, -5).amb(COCK, -8)
    s.music(TENSE, -3, fade_in=.6)
    return s


def s21():
    s = wall('S21', 'No seam', 'ww1_binh_minh', 'suong', people=False)
    s.who('CLERK', CLERK, 960, -1, 'stand', V['CLERK'])
    s.who('MAI', VILLAGE, 600, 1, 'stick', V['MAI'])
    s.who('QUAN', QUAN, 380, 1, 'stand', V['QUAN'])
    s.who('BONG', BONG, 200, 1, 'stand', V['BONG'])
    s.prop('HC-PRP-057', 790, 874, z=-6, scale=1.3, held=False, mo=0)
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.hush('WS', ['BONG', 'CLERK'], 3.6, do=[(0, 'MAI', 'look', (900, 700)), (0, 'QUAN', 'look', (900, 700)), (0, 'QUAN', 'emo', 'HC-MOT-057')], cam=PULL)
    s.tell('The wall was finished. It was straight. The stone was still wet. At the foot of it lay a blue cloth, folded very neatly.', 'AT', at=(860, 660, 1.8), do=[(0, k, 'hide') for k in ('CLERK', 'MAI', 'QUAN', 'BONG')], post=1.4)
    s.shot('MS', on=['MAI', 'CLERK'], lines=[('MAI', 'Open it! It was me! I did the digging! I did it!', dict(tone='sad', wait=.4))], do=[*[(0, k, 'show') for k in ('CLERK', 'MAI', 'QUAN', 'BONG')], (0, 'MAI', 'emo', 'HC-MOT-055'), (0, 'MAI', 'move', 690), (0, 'CLERK', 'look', 'MAI')], post=.6)
    s.talk(('CLERK', 'Go home, grandmother. The wall is standing.', dict(tone='quiet')),
           ('QUAN', 'But now you know why it fell.', dict(to='CLERK', emo='tears')),
           ('CLERK', 'It is standing. Nobody needs to know why any more.', dict(to='QUAN', post=2.4)), wide=None, every=9)
    s.amb('HC-SFX-028', -4)
    s.music(SAD, -4, t0='S1', fade_in=1.5)
    return s.cut('ink')


def s22():
    s = wall('S22', 'This time it is not us', 'cq_dem_vay', 'dem', people=False)
    s.who('WIFE', WIFE, 1500, 1, 'kneel', y=876, scale=.92)
    s.who('BAO', BAO, 640, 1, 'stand', V['BAO'])
    s.who('MAI', VILLAGE, 420, 1, 'stick', V['MAI'])
    s.prop('HC-PRP-054', 1690, y=884, z=-8, scale=.6, keo=False, lan=False, bi=False)
    s.tell('His wife came that evening, and laid her head against the stone. She came the next night, and the next.', 'AT', at=(1470, 680, 1.5), cam=PUSH, do=[(0, 'WIFE', 'emo', 'HC-MOT-055')], post=.8)
    s.tell('People say she stayed until there were two hollows in the rock, and the hollows filled with water.', 'WS', on=['MAI', 'WIFE'], at=(960, 600, 1.), post=.6)
    s.shot('MS', on=['MAI', 'BAO'], lines=[('BAO', 'Granny, who is crying? We did not go out tonight.', dict(tone='quiet', wait=.6))], do=[(0, 'BAO', 'look', (1500, 700)), ('L0', 'BAO', 'look', 'MAI'), ('L0', 'BAO', 'face', -1), (0, 'MAI', 'look', (1500, 700))], post=1.)
    s.shot('CU', on='MAI', lines=[('MAI', 'No. This time it is not us.', dict(tone='sad', wait=.6))], do=[(0, 'MAI', 'look', (1500, 700)), (0, 'MAI', 'emo', 'HC-MOT-054')], post=2.6)
    s.music(NAMES, -2, fade_in=2.)
    return s.cut('glow')


def s23():
    s = Sc('S23', 'Nobody has to own up', 'HC-BG-039', 'ww1_lan_dem', 'outdoor')
    s.who('QUAN', QUAN, 700, 1, 'stand', V['QUAN'])
    s.who('W1', 'HC-CHR-024', 1010, -1, 'squat', V['W1'])
    s.who('W2', 'HC-CHR-061', 1230, -1, 'squat', V['W2'])
    s.who('SAN', SAN, 440, 1, 'sit_floor', V['SAN'])
    s.tell('Quan told the truth. He told it at the cooking fires, to everyone who would listen.', 'WS', on=['SAN', 'W2'], cam=PUSH, do=[(0, 'W1', 'look', 'QUAN'), (0, 'W2', 'look', 'QUAN')], post=.3)
    s.talk(('QUAN', 'There were no ghosts. They were people, moving their graves. I lied to you.', dict(to='W1', emo='sad')),
           ('W1', 'But I saw them. Eleven.', dict(to='QUAN', emo='doubt')),
           ('W2', 'One had no head.', dict(to='QUAN', emo='afraid')),
           ('QUAN', 'He was an old man, carrying a jar!', dict(to='W2', emo='angry')),
           ('W2', 'That is exactly what a ghost would want you to think.', dict(to='QUAN', post=.8)), wide=None, every=9)
    s.shot('MS', on=['SAN', 'QUAN'], lines=[('SAN', 'Leave it, son. With a ghost, nobody has to own up.', dict(wait=.5)), ('QUAN', 'I am owning up.', dict(wait=.4)), ('SAN', 'I know. That is why nobody is listening.', dict(tone='quiet', wait=.5))],
           do=[(0, 'QUAN', 'face', -1), (0, 'QUAN', 'look', 'SAN'), (0, 'SAN', 'look', 'QUAN'), (0, 'QUAN', 'emo', 'HC-MOT-054')], post=1.8)
    s.amb(FIRE, -3).amb(CROWD, -10)
    s.music(HEARTH, -7, fade_in=1.5)
    return s


def s24():
    s = Sc('S24', 'A stone with no name', 'HC-BG-087', 'med_lang_chieu', 'outdoor', bg_opts=dict(ngua_=False))
    s.who('MAI', VILLAGE, 1010, 1, 'stand', V['MAI'])
    s.who('BONG', BONG, 620, 1, 'stand', V['BONG'])
    s.who('QUAN', QUAN, 800, 1, 'stand', V['QUAN'])
    for x, k in ((1220, .7), (1330, .8), (1440, .66), (1545, .76)):
        s.prop('HC-PRP-055', x, 893, z=2, scale=k, phu=0., day_=False, bui=.4)
    s.tell(['More than a hundred villages sent bricks for the citadel, each stamped with its own name. On the brick from An Ton, while it was still wet, Quan pressed one more thing.', 'A bowl. One bowl, for two people.'], 'MS', on='QUAN', cam=PUSH, do=[(0, 'QUAN', 'look', (900, 860)), (6., 'QUAN', 'gesture', 'HC-MOT-046')])
    s.tell('Granny Mai set a stone among her own ancestors, with no name on it. She swept it on the same days as the others.', 'FS', on=['QUAN', 'MAI'], at=(1130, 640, 1.2), do=[(0, 'MAI', 'look', (1330, 870)), (2.5, 'MAI', 'gesture', 'HC-MOT-044')], post=.6)
    s.tell('Foreman Bong came too. He had brought all seven of his charms, and he left them there.', 'WS', on=['BONG', 'MAI'], do=[(0, 'BONG', 'emo', 'HC-MOT-054'), (1.5, 'BONG', 'gesture', 'HC-MOT-044')], post=1.6)
    s.amb(BIRDS, -5).amb(GRASS, -6)
    s.music(HEARTH, -4, fade_in=1.5)
    return s.cut('page')


def s25():
    s = wall('S25', 'Village ghosts', 'med_lang_chieu', people=False)
    s.who('OLD', 'HC-CHR-160', 860, 1, 'stick', V['OLD'])
    s.who('GIRL', BAO, 1130, -1, 'stand', V['GIRL'])
    s.place('Sixty years later')
    s.talk(('GIRL', 'Grandpa Bao, are there really ghosts in the wall?', dict(emo='worried')),
           ('OLD', 'Oh, yes. Village ghosts. Very gentle. One of them could fly a kite.', dict(emo='smile', hear='smile')),
           ('GIRL', 'Then why did somebody get hurt?', dict(emo='doubt', post=.7)),
           ('OLD', 'Because they had one fault. They were too shy to tell the truth in time.', dict(tone='quiet', emo='sad', post=2.)), wide='FS', every=9)
    s.shot('WS', at=(960, 560, .97), cam=PULL, lines=[('KE', 'The wall is still standing, more than six hundred years later. People there say that an innocent man was built into it, and that a woman wept until the stone wore away.', dict(wait=.5)),
           ('KE', 'The first part, nobody can prove. The second part, I believe.', dict(wait=.8))], do=[(1., 'OLD', 'look', (1500, 640)), (1., 'GIRL', 'face', 1)], dur=24., post=8.)
    s.text('THE END', 'E-6.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(BIRDS, -5)
    return s


def film():
    scenes = dress([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25)], KIEU)
    return make('MED-01', 'The Eastern Wall', scenes, score=[dict(id=END, t0='S25', t1='S25e', gain=1, fade_in=2., fade_out=3.)],
                chapters=[('The wall that falls every night', 'S1'), ('A volunteer', 'S4'), ('The first watch', 'S6'), ('Put out that lamp', 'S9'), ('Lessons in haunting', 'S12'), ('What the ghosts want', 'S14'), ('The inspector', 'S17'), ('Against the stones', 'S20'), ('Many years later', 'S24')])


THUMB = dict(scene='S6', at=16.2, text='WHO MOVES|THE WALL?', side='right', zoom=1.36, dx=-340, dy=120)

SEO = dict(
    title='The Wall That Fell Down Every Night: A Ghost Story of Old Vietnam',
    alt_titles=['They Sent One Man to Catch a Ghost. He Caught a Village.', 'The Eastern Wall: A Vietnamese Ghost Story with No Ghosts (1397)'],
    description="""Vietnam, 1397. The biggest stone wall in the country is going up in just three months. Every night, the same piece of it falls down. The guards have seen lights in the fields and heard crying in the dark, and now all of the guards are ill.

So the foreman sends Quan, a stone measurer who does not believe in ghosts. He believes in string. What he finds under the eastern wall has a name, a temper, and a very good reason to be there.

This is an animated historical short film, funny at the start and less funny later, told with stick figures. It is about a lie told for a kind reason, and about where a lie goes when you let go of it.

The setting is real. The stone citadel of Tay Do, also called the Citadel of the Ho Dynasty, was built in 1397 from huge limestone blocks brought from a nearby quarry on rollers and stone balls. More than a hundred villages sent bricks stamped with their names. It is a World Heritage Site today. The legend of the wall that kept falling, of the official who was blamed for it, and of his wife who wept at the stone, is still told there.

Quan, Granny Mai, Bao and the foreman are invented, and so is their explanation of the legend.

What would you have told the foreman? Tell us in the comments.""",
    keywords=['vietnam history', 'ho dynasty citadel', 'tay do citadel', 'vietnamese legend', 'historical short film', 'stickman animation', 'medieval vietnam', 'ghost story', 'middle ages asia', 'animated history', 'world heritage vietnam', 'folk tale', 'asian history', 'story with a twist', 'history animation'],
    hashtags=['#History', '#Vietnam', '#ShortFilm', '#Animation'],
    playlist='Stickman Historical Cinema: The Middle Ages',
    pinned_comment='Quan had one honest second to answer the foreman, and he looked at the boy instead. Would you have told the truth? And when would it have been too late?',
)
