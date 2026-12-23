"""The Village That Shrank. English film from historical/films/WW1-02.film.txt."""
from ..kit import CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

QUAN, BAO, MINH, OLD, LAN, TAM, REMY = 'HC-CHR-087', 'HC-CHR-088', 'HC-CHR-089', 'HC-CHR-160', 'HC-CHR-007', 'HC-CHR-057', 'HC-CHR-011'
MEN = ['HC-CHR-014', 'HC-CHR-049', 'HC-CHR-108', 'HC-CHR-046']
FOLK = [*MEN, 'HC-CHR-006', 'HC-CHR-064']
V = dict(QUAN='EN-05', BAO='EN-06', MINH='EN-02', OLD='EN-13', LAN='EN-18', TAM='EN-04', REMY='EN-07', CRIER='EN-12', M1='EN-09', M2='EN-03', KID='EN-29', KID2='EN-28', WOMAN='EN-27', BEE='EN-30')
DRUM, ROOSTER, DOGS, BAMBOO, WATER, BIRDS, NIGHT, CROWD, PAGE, FAN, BOLT, RAIN, MARKET, PLANE = (
    f'HC-SFX-{n:03d}' for n in (78, 101, 102, 120, 109, 112, 21, 31, 124, 172, 163, 103, 158, 78))
THEME, SAD, HOPE, LOW = 'HC-MUS-037', 'HC-MUS-004', 'HC-MUS-005', 'HC-MUS-020'
RULER, LEDGER, LAMP, CLOTH = 'HC-PRP-069', 'HC-PRP-070', 'HC-PRP-157', 'HC-PRP-057'
FAKE, TRUE = 2, 1


def ruler(s, x, ban=FAKE, muc=309., z=-5, **k):
    """The height ruler. At scale 1.15 the red line of the true one is just under the head of a grown man, the red line of the false one just above it."""
    return s.prop(RULER, x, z=z, scale=1.15, ban=ban, muc=muc, **k)


def kind(s, key, k):
    """One figure out of a set (HC-CHR-153 has eight children). Call it after the first shot."""
    s.d['shots'][0]['do'].append((-1., key, 'set', {'kieu': str(k)}, dict(fade=.01)))


def yard(id, title, look='med_lang_chieu', troi='sang', **o):
    return Sc(id, title, 'HC-BG-065', look, 'yard', bg_opts=dict(troi=troi, **o))


def shop(id, title, look='ww1_lan_dem', mua='xuan', **o):
    return Sc(id, title, 'HC-BG-078', look, 'hut', bg_opts=dict(mua=mua, **o))


def bridge(id, title, look, troi):
    return Sc(id, title, 'HC-BG-066', look, 'outdoor', bg_opts=dict(troi=troi)).amb(WATER, -2)


def s1():
    s = yard('S1', 'Too short')
    ruler(s, 905)
    s.who('QUAN', QUAN, 640, 1, 'formal', V['QUAN'])
    s.who('A', 'HC-CHR-049', 958, 1, 'HC-MOT-089', V['M1'])
    s.who('B', 'HC-CHR-014', 958, 1, 'HC-MOT-089', V['M2'], hidden=True)
    s.crowd(MEN, 7, 1240, 1760, 894, 915, ['HC-MOT-010', 'HC-MOT-016'], faces=-1, seed=6, s0=.94, s1=1.02, dim=.1, look='QUAN')
    s.tell(['Heron Village, in the north of Vietnam. Spring, 1916.', 'The army needed men for the war in France. The men had to be one metre fifty tall. A little under five feet.'], 'WS', on=['QUAN', 'A'], cam=PUSH, post=.3)
    s.shot('MS', on=['QUAN', 'A'], lines=[('QUAN', 'One metre forty-six. Too short!', dict(wait=.3)), ('A', 'I am too short! Mother, I am too short!', dict(wait=.3, tone='laugh'))],
           do=[(0, 'QUAN', 'look', 'A'), ('L1', 'A', 'emo', 'HC-MOT-240')], sfx=[('L1e', 'HC-SFX-151', -4)], post=.5)
    s.shot('MCU', on='B', lines=[('QUAN', 'One metre forty-eight. Too short. Poor man. What have you been eating?', dict(wait=.3))], do=[(0, 'A', 'hide'), (0, 'B', 'show'), ('L0+1.6', 'B', 'emo', 'HC-MOT-228')], post=.6)
    s.shot('WS', on=['QUAN', 'B'], cam=PULL, lines=[('KE', 'By noon, not one man in the village was tall enough for the war.', dict(wait=.4)), ('KE', 'The day before, they had all been taller.', dict(wait=.9))], post=2.6)
    s.card('THE VILLAGE THAT SHRANK', 'A story of the First World War', 'S3+4.6', 'S3+11')
    s.amb(BIRDS, -3).amb(CROWD, -5)
    s.music(THEME, -3, fade_in=1.5)
    return s.cut('ink')


def s2():
    s = Sc('S2', 'The crier', 'HC-BG-086', 'med_lang_chieu', 'outdoor')
    s.who('OLD', OLD, 'dong-60', 1, 'stick', V['OLD'])
    s.who('QUAN', QUAN, 'dong+210', -1, 'formal', V['QUAN'])
    s.who('CRIER', 'HC-CHR-154', 'duong+300', -1, 'stand', V['CRIER'])
    s.place('Three weeks earlier')
    s.shot('WS', on=['OLD', 'QUAN', 'CRIER'], cam=SLIDE, lines=[('CRIER', 'Every man from eighteen up! One metre fifty and over! Two hundred francs in the hand!', dict(wait=1.))],
           do=[(.3, 'CRIER', 'move', 'duong+40', dict(gait='HC-MOT-018')), (.6, 'OLD', 'look', 'CRIER'), (.6, 'QUAN', 'look', 'CRIER')], sfx=[(.3, DRUM, 0)], post=.5)
    s.talk(('OLD', 'What is a metre?', dict(emo='doubt')),
           ('QUAN', 'It is a stick, Grandfather. If your son is taller than the stick, they take him.', dict(emo='worried', hear='worried', post=.8)), wide=None)
    s.shot('MS', on='QUAN', cam=PUSH, lines=[('KE', 'Quan was the headman. His village owed the governor twelve men. If they did not volunteer, he had to deliver them.', dict(wait=.6))],
           do=[(0, 'QUAN', 'look', (1500, 700)), ('L0+4', 'QUAN', 'gesture', 'HC-MOT-041')], sfx=[('L0e', BOLT, -4)], post=1.)
    s.amb(DOGS, -2).amb(BAMBOO, -4)
    kind(s, 'CRIER', 1)
    return s


def s3():
    s = yard('S3', 'Two ways to read a poster', 'trung_tinh')
    s.who('MINH', MINH, 'cot-330', 1, 'HC-MOT-141', V['MINH'])
    s.who('QUAN', QUAN, 'cot-640', 1, 'formal', V['QUAN'])
    s.who('OLD', OLD, 'cot-60', -1, 'stick', V['OLD'])
    s.crowd(FOLK, 4, 1530, 1800, 893, 906, ['HC-MOT-010', 'HC-MOT-003'], faces=-1, seed=3, dim=.15, emo='HC-MOT-056')
    s.tell('Most people read the first line of the poster. It said France. Minh read the last line. It said two hundred francs.', 'WS', on=['MINH', 'OLD', 'QUAN'], cam=PUSH, do=[(0, 'MINH', 'look', (1385, 640))])
    s.talk(('MINH', 'Grandfather, how many buffalo is two hundred francs?', dict(emo='worried', hear='doubt')),
           ('OLD', 'My ears are bad today.', dict(emo='fading_smile', post=.6)), wide='MS', group=['MINH', 'OLD'])
    s.shot('MCU', on='QUAN', lines=[('KE', 'Quan saw a poor boy staring at that paper, with his sick little sister on his back. He was sure he knew what the boy was afraid of.', dict(wait=.3))], do=[(0, 'QUAN', 'look', 'MINH'), ('L0+3', 'QUAN', 'emo', 'HC-MOT-062')], post=.5)
    s.shot('MS', on=['QUAN', 'MINH'], lines=[('QUAN', 'Go home, Minh. Do not stand there being tall.', dict(tone='quiet', wait=.3))], do=[(0, 'MINH', 'face', -1), (0, 'MINH', 'look', 'QUAN'), (0, 'QUAN', 'look', 'MINH')], sfx=[('L0e+.2', 'HC-SFX-157', -3)], post=1.1)
    s.amb(BIRDS, -2).amb(CROWD, -8)
    return s


def s4():
    s = bridge('S4', 'Lower Village', 'trung_tinh', 'trua')
    s.who('LAN', LAN, 'giua+60', -1, 'stand', V['LAN'])
    s.who('TAM', TAM, 'giua+330', -1, 'HC-MOT-001', V['TAM'])
    s.who('QUAN', QUAN, 'giua-230', 1, 'stand', V['QUAN'])
    s.tell("On the other side of the ditch was Lower Village. Quan's daughter Lan had married a man there. He was the tallest man in both villages, and he was sorry about it.", 'WS', on=['QUAN', 'LAN', 'TAM'], cam=PUSH, do=[(0, 'QUAN', 'look', 'LAN')])
    s.talk(('QUAN', 'Tam. There is no roof out here. Why do you bend your head?', dict(emo='doubt')),
           ('TAM', 'Habit, Father. When I look up and nothing hits me, I get nervous.', dict(emo='smile', hear='smile')),
           ('LAN', 'He is greeting the ants.', dict(emo='smile', to='QUAN', post=1.)), wide=None, group=['QUAN', 'TAM', 'LAN'])
    s.shot('MS', on=['QUAN', 'LAN'], lines=[('LAN', 'They say the headman is losing sleep. Is it true?', dict(wait=.3)), ('QUAN', 'I am looking after my village.', dict(wait=.4))], do=[(0, 'QUAN', 'look', 'LAN'), (0, 'LAN', 'look', 'QUAN'), ('L1', 'QUAN', 'emo', 'HC-MOT-063')], post=.9)
    s.amb('HC-SFX-108', -8)
    s.music(THEME, -5, fade_in=1.)
    return s.cut('door')


def s5():
    s = shop('S5', 'A longer stick', 'ww1_nha_may')
    s.who('BAO', BAO, 'xa_dai-60', 1, 'stand', V['BAO'])
    s.who('QUAN', QUAN, 'xa_dai+240', -1, 'formal', V['QUAN'])
    ruler(s, 'do_nghe-40', TRUE, muc=338.)
    s.tell('He took the official ruler to Bao, the carpenter, and tried to ask for something without saying what it was.', 'WS', on=['BAO', 'QUAN'], cam=PUSH, sfx=[(.3, PLANE, -2)])
    s.talk(('QUAN', 'This ruler looks bent to me. Make the village another one. A reliable one.', dict(emo='calm', hear='doubt')),
           ('BAO', 'Reliable. Would that be longer, or shorter?', dict(emo='doubt')),
           ('QUAN', 'I did not say anything about longer.', dict(emo='worried')),
           ('BAO', 'No, sir. You said it very quietly.', dict(emo='calm', wait=.5)),
           ('QUAN', 'If the ruler is long, the man is short.', dict(tone='quiet', wait=.6, hear='smile')),
           ('BAO', 'I see. Very reliable.', dict(emo='smile', post=1.3)), wide=None)
    s.amb(BIRDS, -4).amb('HC-SFX-141', -6)
    return s


def s6():
    s = shop('S6', 'Twins', 'ww1_binh_minh')
    s.who('BAO', BAO, 'xa_dai-20', -1, 'HC-MOT-089', V['BAO'])
    s.who('QUAN', QUAN, 'xa_dai+300', -1, 'formal', V['QUAN'])
    s.prop(RULER, 'xa_dai-80', z=-5, scale=1.15, ban='ca', muc=338.)
    s.tell(['By morning there were two of them. Same wood. Same marks.', 'Only, on the new one, every mark sat a little too high. By the time you reached a grown man, it was two whole finger joints.'], 'WS', on=['BAO', 'QUAN'], cam=PUSH, sfx=[(.2, ROOSTER, -3)])
    s.shot('MCU', on='BAO', lines=[('BAO', 'I am too short on both. I like them equally.', dict(wait=.4))], do=[('L0', 'BAO', 'emo', 'HC-MOT-052')], post=.6)
    s.talk(('QUAN', 'Hide the true one. Under your bed.', dict(emo='firm')),
           ('BAO', 'There are a lot of true things under my bed.', dict(emo='calm', wait=.4, post=1.2)), wide=None)
    s.amb(BIRDS, -3)
    return s


def s7():
    s = yard('S7', 'Measure me again')
    ruler(s, 905)
    s.who('QUAN', QUAN, 640, 1, 'formal', V['QUAN'])
    s.who('A', 'HC-CHR-049', 958, 1, 'HC-MOT-089')
    s.who('MINH', MINH, 958, -1, 'HC-MOT-141', V['MINH'], hidden=True)
    s.crowd(MEN, 6, 1260, 1760, 894, 915, ['HC-MOT-010', 'HC-MOT-016'], faces=-1, seed=16, s0=.94, s1=1.02, dim=.1, emo='HC-MOT-052')
    s.tell('So that was how the village shrank. One man stood on his toes, for the honour of his family. Quan pressed him down with the umbrella.', 'FS', on=['QUAN', 'A'], cam=SLIDE, sfx=[(.4, 'HC-SFX-032', -3)], do=[(0, 'QUAN', 'look', 'A')])
    s.talk(('QUAN', 'Minh. One metre forty-nine. Too short.', dict(emo='smile', hear='surprised', do=[(0, 'A', 'hide'), (0, 'MINH', 'show')])),
           ('MINH', 'Could you measure me again?', dict(tone='quiet', emo='worried', wait=.5)),
           ('QUAN', 'A short man can be measured all day. He stays short.', dict(emo='smile', hear='sad', post=.6)), wide='MS')
    s.shot('CU', on='MINH', lines=[('KE', 'Everyone laughed. Minh did not. Quan noticed it, and thought: he is simple, poor boy. He does not see what I have done for him.', dict(wait=.4))], do=[('L0', 'MINH', 'emo', 'HC-MOT-054'), (0, 'MINH', 'look', (900, 900))], post=1.2)
    s.amb(CROWD, -4).amb(BIRDS, -5)
    s.music(THEME, -4, t1='S3', fade_in=1., fade_out=1.5)
    return s


def s8():
    s = Sc('S8', 'Fit for service: none', 'HC-BG-017', 'ww1_lan_dem', 'room', bg_opts=dict(mam=False))
    s.who('QUAN', QUAN, 'chieu-130', 1, 'HC-MOT-135', V['QUAN'], y=898)
    s.prop(LEDGER, 'chieu+110', 905, z=6, dau=False, t1='S2').prop(LEDGER, 'chieu+110', 905, z=6, dau=True, t0='S2')
    s.shot('FS', on='QUAN', cam=PUSH, lines=[('QUAN', 'Men requested: twelve. Men fit for service: none.', dict(wait=1.))], do=[(0, 'QUAN', 'look', (960, 880))], post=.3)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'Ancestors, forgive me. I am the first headman of this family who thanked heaven for a short village.', dict(tone='quiet', wait=.5))], do=[(0, 'QUAN', 'look', (1200, 500)), ('L0+3', 'QUAN', 'emo', 'HC-MOT-052')], sfx=[('E-.4', 'HC-SFX-007', 1)], post=.8)
    s.shot('MS', on='QUAN', lines=[('KE', 'That night, he slept well for the first time in a month.', dict(wait=.4))], do=[(0, 'QUAN', 'look', (960, 880)), ('L0+1', 'QUAN', 'emo', 'HC-MOT-234')], post=.8)
    s.amb(NIGHT, -2)
    return s


def s9():
    s = yard('S9', 'A feast for short men', 'ww1_lan_dem', 'dem')
    s.who('OLD', OLD, 'giua-250', 1, 'stick', V['OLD'])
    s.who('QUAN', QUAN, 'giua+40', -1, 'stand', V['QUAN'])
    s.who('MINH', MINH, 'cot+130', -1, 'HC-MOT-141', V['MINH'])
    s.crowd(FOLK, 5, 280, 640, 893, 908, ['HC-MOT-016', 'HC-MOT-010'], faces=1, seed=22, dim=.2, emo='HC-MOT-052')
    s.shot('WS', on=['OLD', 'QUAN', 'MINH'], cam=PUSH, lines=[('OLD', 'To our village! Low, and peaceful!', dict(wait=1.2, tone='laugh'))], do=[(0, 'QUAN', 'look', 'OLD'), ('L0e', 'QUAN', 'look', 'MINH')], sfx=[('L0e', 'HC-SFX-154', -4)], post=.7)
    s.talk(('QUAN', 'Minh! Come in, drink a cup with us.', dict(emo='smile')),
           ('MINH', 'No, thank you, sir. Short men get drunk quickly.', dict(emo='calm', wait=.5, hear='doubt', post=.8)), wide='FS', group=['QUAN', 'MINH'])
    s.shot('FS', on=['QUAN', 'MINH'], lines=[('KE', 'It was the best party in years. Only one man went home sober, with a child asleep on his back.', dict(wait=.4))], do=[(0, 'QUAN', 'look', 'MINH'), ('L0', 'MINH', 'move', 1900., dict(gait='HC-MOT-142', dur=7.))], post=.9)
    s.amb('HC-SFX-126', -4).amb(NIGHT, -4)
    return s.cut('page')


def office(id, title):
    s = Sc(id, title, 'HC-BG-067', 'trung_tinh', 'yard')
    s.who('REMY', REMY, 'ban+280', -1, 'stand', V['REMY'])
    s.who('QUAN', QUAN, 'ban-60', 1, 'HC-MOT-002', V['QUAN'])
    return s.amb('HC-SFX-108', -5).amb(CROWD, -7)


def s10():
    s = office('S10', 'Sour soil')
    s.place('The recruiting centre, in town')
    s.tell('Doctor Remy had the lists of two villages side by side.', 'WS', on=['QUAN', 'REMY'], cam=PUSH)
    s.talk(('REMY', 'Your village. Nobody tall.', dict(emo='tired')),
           ('QUAN', 'Sour soil, sir.', dict(emo='calm')),
           ('REMY', 'The village across the ditch. Same water. Same rice. Tall.', dict(emo='doubt', hear='worried')),
           ('QUAN', 'They eat in secret, sir.', dict(emo='worried', wait=.6)),
           ('REMY', 'And you? You are nearer the rain than I am.', dict(emo='doubt', hear='afraid', post=1.2)), wide='MS', every=9)
    s.shot('MS', on='REMY', lines=[('REMY', 'I measure men. I do not measure rulers.', dict(wait=.6)), ('REMY', 'But the province wants a number. And a number cannot be too short.', dict(wait=.6))], do=[(0, 'REMY', 'look', (1640, 760)), ('L1', 'REMY', 'look', 'QUAN')], sfx=[(.2, 'HC-SFX-004', 0)], post=.5)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'Thank you, sir.', dict(wait=.3)), ('KE', 'The pen had drawn a small arrow, from one page to the other. Quan saw it. He thought it was a flourish.', dict(wait=.7))], do=[('L0', 'QUAN', 'emo', 'HC-MOT-234'), ('L1+1', 'QUAN', 'look', (1640, 780))], post=1.)
    return s


def s11():
    s = Sc('S11', 'One metre fifty', 'HC-BG-049', 'trung_tinh', 'yard', bg_opts=dict(troi='chieu', mam=False))
    s.who('SELLER', 'HC-CHR-064', 'giua+250', -1, 'stand', 'EN-25', emo='sad')
    s.who('QUAN', QUAN, 'giua-60', 1, 'stand', V['QUAN'])
    s.shot('WS', on=['QUAN', 'SELLER'], cam=SLIDE, lines=[('KE', 'On the way home he stopped at the dyers, to buy a present for his daughter.', dict(wait=.4))])
    s.talk(('QUAN', 'That blue one, with the fish. One metre fifty.', dict(emo='smile')),
           ('SELLER', 'Everybody says that number this year.', dict(emo='tears', wait=.5, hear='surprised', tone='sad')),
           ('QUAN', 'Your son?', dict(tone='quiet', emo='worried')),
           ('SELLER', 'He is one metre fifty-two.', dict(tone='sad', wait=.7, post=1.6)), wide=None, every=9)
    s.shot('MS', on=['QUAN', 'SELLER'], lines=[('KE', 'She cut the cloth exactly to the mark. Remember that cloth.', dict(wait=.4))], do=[(0, 'QUAN', 'hold', {'n': (CLOTH, dict(mo=.35))})], sfx=[(.2, 'HC-SFX-136', 0)], post=.8)
    s.amb(MARKET, -5)
    return s


def s12():
    s = bridge('S12', 'Twelve more', 'cq_dem_vay', 'dem')
    s.who('QUAN', QUAN, 'vac+40', 1, 'stand', V['QUAN'], hold={'n': (CLOTH, dict(mo=.35))})
    s.shot('WS', on='QUAN', lines=[('CRIER', 'Lower Village! You owed twelve men! Now you owe twelve more!', dict(wait=1.8, gain=-3))], do=[(.2, 'QUAN', 'move', 'giua-40', dict(gait='HC-MOT-017')), ('L0+.4', 'QUAN', 'look', (1600, 560))], sfx=[(.6, DRUM, -2)], at=None, post=.4)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'Twelve more? What twelve?', dict(tone='quiet', wait=.4))], do=[(0, 'QUAN', 'look', (1600, 560)), (0, 'QUAN', 'emo', 'HC-MOT-061')], post=.4)
    s.shot('CU', on='QUAN', cam=PUSH, lines=[('CRIER', 'The twelve that Heron Village could not send! Because over there, the men are too short!', dict(wait=.3, gain=-3))], do=[(0, 'QUAN', 'look', (1600, 560)), ('L0+2', 'QUAN', 'emo', 'HC-MOT-057')], post=2.4)
    s.amb(NIGHT, -5)
    return s


def s12b():
    s = Sc('S12B', 'The honest ruler', 'HC-BG-086', 'cq_som_mai', 'outdoor', bg_opts=dict(mua='may'))
    ruler(s, 'dong+40', TRUE, muc=336.)
    s.who('TAM', TAM, 'dong+92', -1, 'HC-MOT-001', V['TAM'])
    s.who('CLERK', 'HC-CHR-157', 'dong-200', 1, 'formal', 'EN-08')
    s.crowd(FOLK, 7, 1010, 1560, 893, 915, ['HC-MOT-010', 'HC-MOT-003'], faces=-1, seed=52, dim=.12, emo='HC-MOT-056')
    s.tell('On that side of the water, nobody had made a new ruler.', 'FS', on=['CLERK', 'TAM'], cam=PUSH, do=[(0, 'CLERK', 'look', 'TAM')])
    s.talk(('CLERK', 'Stand up straight.', dict(emo='tired', hear='worried')),
           ('TAM', 'This is straight, sir.', dict(emo='worried', tone='quiet', wait=.5)),
           ('CLERK', 'I said straight.', dict(emo='firm', wait=.6, post=.4)), wide=None)
    s.shot('MS', on=['CLERK', 'TAM'], lines=[('KE', 'For the first time in years, Tam lifted his head as high as it would go. It went up a long way.', dict(wait=.5)), ('CLERK', 'Thank you. Next.', dict(wait=.9))],
           do=[('L0+1.5', 'TAM', 'base', 'HC-MOT-002'), ('L0+1.5', 'TAM', 'look', (640, 300)), ('L1', 'TAM', 'emo', 'HC-MOT-054')], post=1.5)
    s.amb('HC-SFX-120', -3).amb(CROWD, -7)
    return s


def s13():
    s = Sc('S13', 'The tallest man in Lower Village', 'HC-BG-035', 'ww1_lan_dem', 'hut', bg_opts=dict(troi='mua'))
    s.who('LAN', LAN, 'cua+60', 1, 'stand', V['LAN'], emo='sad')
    s.who('TAM', TAM, 'cua-210', 1, 'tired', V['TAM'], emo='sad')
    s.who('QUAN', QUAN, 'cua+370', -1, 'stand', V['QUAN'], emo='worried')
    s.tell('They would come for him in five days. In the house, nobody had lit the lamp.', 'WS', on=['TAM', 'LAN', 'QUAN'], cam=PUSH, wait=.8)
    s.talk(('LAN', 'Not one man fit in Heron Village. Does that not seem strange to you, Father?', dict(emo='doubt', hear='afraid')),
           ('QUAN', 'The soil is sour over there.', dict(tone='quiet')),
           ('LAN', 'I drank from that soil for eighteen years. I had to let my skirts down when I married.', dict(emo='angry', wait=.4)),
           wide=None, group=['LAN', 'QUAN'])
    s.shot('MCU', on='TAM', lines=[('TAM', 'Leave him, Lan. Your father is all wet.', dict(tone='quiet', wait=.5))], do=[(0, 'TAM', 'look', 'QUAN'), ('L0', 'TAM', 'emo', 'HC-MOT-062')], post=.5)
    s.hush('CU', 'QUAN', 2.6, do=[(0, 'QUAN', 'look', 'TAM'), (.8, 'QUAN', 'emo', 'HC-MOT-054')])
    s.amb(RAIN, 0)
    s.music(SAD, -5, t0='S3', fade_in=1.5)
    return s


def s14():
    s = shop('S14', 'The whole district', 'ww1_lan_dem', 'dong', mua_roi=True)
    s.who('QUAN', QUAN, 'xa_dai+240', -1, 'stand', V['QUAN'], emo='worried')
    s.who('BAO', BAO, 'xa_dai-60', 1, 'stand', V['BAO'])
    s.talk(('QUAN', 'We will lend them the ruler! Then they are short as well, and it is finished.', dict(emo='worried', hear='doubt')),
           ('BAO', 'And the number goes to Middle Village. Then to the next. Shall I carve one for the whole district?', dict(emo='calm', wait=.4)),
           ('BAO', 'It is like water. You put up a bank to keep your field dry. It does not disappear. It goes into the field next door.', dict(tone='quiet', wait=.5, hear='sad')),
           ('QUAN', 'Then what should I do?', dict(tone='quiet', emo='sad')),
           ('BAO', 'I am a carpenter. I only know rulers.', dict(wait=.6, post=1.4)), wide='MS', every=9)
    s.amb(RAIN, -3)
    return s


def s15():
    s = Sc('S15', 'A man for hire', 'HC-BG-066', 'cq_dem_vay', 'outdoor', bg_opts=dict(troi='dem'))
    s.who('QUAN', QUAN, 'vac-40', 1, 'stand', V['QUAN'], hold={'n': LAMP})
    s.who('MINH', MINH, 'giua+200', -1, 'HC-MOT-141', V['MINH'])
    s.tell('There was another way. A rich man could always pay somebody taller, or healthier, to go in his place. Quan sent word that he was looking for such a man.', 'WS', on=['QUAN', 'MINH'], cam=PUSH, do=[(3., 'MINH', 'move', 'vac+240', dict(gait='HC-MOT-142', dur=5.))])
    s.talk(('QUAN', 'You? But you were too short.', dict(emo='surprised')),
           ('MINH', 'In the temple yard, yes. On the ruler in town, I am one metre fifty-one.', dict(emo='calm', wait=.4, hear='afraid')),
           ('MINH', 'Do you know why that is, sir?', dict(tone='quiet', emo='firm', wait=.6, post=1.4)),
           ('QUAN', 'Take your sister home. She should be asleep.', dict(tone='quiet', emo='worried', wait=.5)), wide='MS', every=9)
    s.shot('CU', on='MINH', lines=[('MINH', 'She does not sleep. She coughs.', dict(tone='quiet', wait=.5))], do=[(0, 'MINH', 'look', 'QUAN'), ('L0', 'MINH', 'emo', 'HC-MOT-054')], sfx=[('L0e+.3', 'HC-SFX-157', -2)], post=1.4)
    s.amb(NIGHT, -3).amb(BAMBOO, -5).amb(WATER, -6)
    return s.cut('match')


def s16():
    s = yard('S16', 'Children can read', 'cq_som_mai', vach=True)
    s.who('K1', 'HC-CHR-153', 'da+150', -1, 'stand', V['KID'])
    s.who('K2', 'HC-CHR-153', 'da-20', 1, 'stand', V['KID2'])
    s.who('OLD', OLD, 'giua+20', -1, 'stick', V['OLD'])
    s.who('QUAN', QUAN, 'cot-60', -1, 'formal', V['QUAN'], emo='worried')
    ruler(s, 'da+260', FAKE, muc=250., z=-8)
    s.shot('MLS', on=['K1', 'K2'], lines=[('K1', 'At New Year I was up to here. Now I am only up to here!', dict(wait=.6)), ('K2', 'You are hungry. Hungry people shrink.', dict(wait=.3))], do=[('L0+.3', 'K1', 'gesture', 'HC-MOT-030'), (0, 'K2', 'look', 'K1'), ('L0', 'K1', 'emo', 'HC-MOT-059')], post=.4)
    s.shot('MS', on='OLD', lines=[('OLD', 'That pillar is three hundred years old. It never learned to lie. The other stick is younger.', dict(wait=.4))], do=[(0, 'OLD', 'look', 'K1'), ('L0e-1.', 'OLD', 'look', 'QUAN')], post=.3)
    s.hush('MCU', 'QUAN', 2.2, do=[(0, 'QUAN', 'look', 'OLD'), (.6, 'QUAN', 'emo', 'HC-MOT-231')])
    s.amb(BIRDS, 0).amb(ROOSTER, -8)
    kind(s, 'K2', 2)
    return s


def s17():
    s = Sc('S17', 'The blue cloth', 'HC-BG-035', 'trung_tinh', 'hut')
    s.who('LAN', LAN, 'cot-200', 1, 'stand', V['LAN'])
    s.who('QUAN', QUAN, 'cot-480', 1, 'stand', V['QUAN'], hold={'n': (CLOTH, dict(mo=.35))})
    ruler(s, 'cot-40', FAKE, muc=338.)
    s.tell('He took the false ruler across the ditch after all, wrapped in a mat. And he took the present.', 'WS', on=['QUAN', 'LAN'], cam=PUSH, do=[(0, 'LAN', 'face', -1), (0, 'LAN', 'look', 'QUAN')])
    s.shot('MS', on=['QUAN', 'LAN'], lines=[('QUAN', 'It is from town. One metre fifty.', dict(wait=.3)), ('LAN', 'It is beautiful. Let me see.', dict(wait=.4))], do=[(0, 'LAN', 'look', 'QUAN'), ('L0', 'QUAN', 'gesture', 'HC-MOT-028'), ('L1', 'QUAN', 'drop', 'n'), ('L1', 'LAN', 'hold', {'n': (CLOTH, dict(mo=1.))}), ('L1', 'LAN', 'emo', 'HC-MOT-052')], post=.6)
    s.shot('MLS', on='LAN', dx=-60, lines=[('KE', 'She was a careful girl. She held it up against the ruler in the corner.', dict(wait=.5))], do=[(0, 'LAN', 'face', 1), (0, 'LAN', 'move', 'cot-130'), (.3, 'LAN', 'look', (1385, 560)), ('E-.8', 'LAN', 'emo', 'HC-MOT-061')], post=.6)
    s.prop(CLOTH, 'cot-46', 604, z=4, scale=1.62, mo=1., gio=.1, t0='S3', t1='S4')
    s.shot('AT', at=('cot-60', 660, 1.75), lines=[('KE', 'The cloth stopped short of the red line. By two finger joints.', dict(wait=.8))], do=[(0, 'LAN', 'drop', 'n'), (0, 'LAN', 'look', (1385, 560)), ('E-.03', 'LAN', 'hold', {'n': (CLOTH, dict(mo=1.))})], post=1.6)
    s.shot('CU', on='LAN', lines=[('LAN', 'The shop cut this at one metre fifty. Is the cloth short, Father? Or is your ruler long?', dict(tone='quiet', wait=.4))], do=[(0, 'LAN', 'face', -1), (0, 'LAN', 'look', 'QUAN'), ('L0+3', 'LAN', 'emo', 'HC-MOT-058')], post=1.3)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'I did it to protect my people.', dict(tone='quiet', wait=.6))], do=[(0, 'QUAN', 'look', 'LAN'), ('L0', 'QUAN', 'emo', 'HC-MOT-054')], post=.6)
    s.shot('CU', on='LAN', over='QUAN', lines=[('LAN', 'Your people. And the people on this side, Father? Whose are they?', dict(tone='quiet', wait=.6))], do=[(0, 'LAN', 'look', 'QUAN'), ('L0', 'LAN', 'emo', 'HC-MOT-055')], post=2.6)
    s.amb('HC-SFX-179', -4).amb(BIRDS, -10)
    return s


def s18():
    s = Sc('S18', 'Sticks and sickles', 'HC-BG-086', 'med_lang_chieu', 'outdoor')
    s.crowd(FOLK, 11, 660, 1500, 892, 918, ['HC-MOT-016', 'HC-MOT-010', 'HC-MOT-003'], faces=1, seed=31, dim=.1, emo='HC-MOT-058')
    s.who('LAN', LAN, 'dong-60', -1, 'stand', V['LAN'], emo='sad')
    s.who('QUAN', QUAN, 'dong-330', 1, 'stand', V['QUAN'], emo='worried')
    s.shot('WS', on=['QUAN', 'LAN'], cam=SLIDE, lines=[('WOMAN', 'Give me back my son! Why does this village pay for that one?', dict(wait=.8))], sfx=[(.1, DRUM, 1)], post=.5)
    s.tell(['Lower Village had come out with sticks and sickles. That spring, it happened in many places.', 'Nobody was hit. An old woman began to cry, and after that nobody knew what the sticks were for.'], 'FS', on=['LAN', 'QUAN'], post=.4)
    s.talk(('LAN', 'They want an answer. What shall I tell them?', dict(emo='sad')),
           ('QUAN', 'Nothing. I will tell them.', dict(emo='firm', tone='quiet', wait=.7, post=1.5)), wide=None)
    s.hush('WS', ['QUAN', 'LAN'], 3., do=[(.3, 'QUAN', 'move', 'dong-120', dict(dur=2.6))])
    s.amb(CROWD, 0)
    return s


def s19():
    s = shop('S19', 'Under the bed', 'cq_som_mai')
    s.who('BAO', BAO, 'xa_dai-160', 1, 'sit_floor', V['BAO'])
    s.who('QUAN', QUAN, 'xa_dai+90', -1, 'sit_floor', V['QUAN'])
    s.prop(RULER, 'giua+80', z=-5, scale=1.15, ban=TRUE, muc=338.)
    s.talk(('BAO', 'Were you going to confess on your own?', dict(emo='doubt')),
           ('QUAN', 'You carved it because I told you to.', dict(emo='tired')),
           ('BAO', 'You told me. But I cut the marks. A man remembers every line he cuts.', dict(emo='firm', tone='quiet', wait=.5, hear='tender', post=1.5)), wide='FS')
    s.amb(ROOSTER, -8)
    s.music(LOW, -4, fade_in=1.5)
    return s.cut('ink')


def s20():
    s = yard('S20', 'Two rulers', 'trung_tinh')
    s.prop(RULER, 'giua', z=-5, scale=1.15, ban='ca', muc=338.)
    s.who('QUAN', QUAN, 'giua-150', 1, 'stand', V['QUAN'])
    s.who('BAO', BAO, 'giua-330', 1, 'formal', V['BAO'])
    s.who('MINH', MINH, 'giua+330', -1, 'HC-MOT-141', V['MINH'])
    s.crowd(FOLK, 6, 300, 520, 893, 915, ['HC-MOT-010', 'HC-MOT-016'], faces=1, seed=41, dim=.12, emo='HC-MOT-064')
    s.crowd(MEN, 6, 1420, 1790, 893, 915, ['HC-MOT-010', 'HC-MOT-016'], faces=-1, seed=42, dim=.12, emo='HC-MOT-064')
    s.tell('The next day he beat the drum himself, and called both villages to the temple yard. He put the two rulers side by side. Then he stood against them.', 'WS', on=['BAO', 'QUAN', 'MINH'], cam=PUSH, sfx=[(.2, DRUM, 0)], do=[(1.5, 'QUAN', 'move', 'giua-40')])
    s.shot('MS', on='QUAN', lines=[('QUAN', 'On this one, I am one metre sixty-five. On this one, I am one metre seventy.', dict(wait=.6)), ('QUAN', 'I have not grown. I made you shrink.', dict(wait=.8))], do=[('L0', 'QUAN', 'gesture', 'HC-MOT-030'), ('L1', 'QUAN', 'emo', 'HC-MOT-054')], post=1.4)
    s.shot('MS', on='QUAN', lines=[('QUAN', 'The twelve we did not send were taken from across the ditch. From my own daughter. Now say what you like to me.', dict(tone='quiet', wait=.5))], do=[(0, 'QUAN', 'look', (1500, 760))], post=1.6)
    s.amb(CROWD, -5, t1='S1')
    return s


def s21():
    s = yard('S21', 'Nobody asked', 'trung_tinh')
    s.prop(RULER, 'giua-60', z=-5, scale=1.15, ban='ca', muc=338.)
    s.who('QUAN', QUAN, 'giua-130', 1, 'stand', V['QUAN'], emo='sad')
    s.who('MINH', MINH, 'giua+400', -1, 'HC-MOT-141', V['MINH'], emo='firm')
    s.crowd(MEN, 6, 1500, 1800, 893, 915, ['HC-MOT-010', 'HC-MOT-016'], faces=-1, seed=42, dim=.12, look='MINH')
    s.shot('WS', on=['QUAN', 'MINH'], lines=[('KE', 'He waited for somebody to call him a cheat. Nobody did.', dict(wait=.5))], do=[('L0e-.3', 'MINH', 'move', 'giua+180', dict(gait='HC-MOT-142')), ('L0e', 'QUAN', 'look', 'MINH')], post=1.6)
    s.talk(('MINH', 'I wanted to go.', dict(tone='quiet', wait=.8, emo='firm', hear='surprised', post=.8)),
           ('QUAN', 'You could die over there, boy. Did you not know that?', dict(tone='quiet', emo='worried')),
           ('MINH', 'I can read, sir. I read the whole poster. My sister has been coughing for three months. Two hundred francs is medicine, and rice until the harvest.', dict(tone='quiet', wait=.4, hear='sad')),
           ('MINH', 'You measured me, sir. You wrote me down. You never asked me one question.', dict(emo='tears', wait=.6, hear='tears', cam=PUSH, post=1.8)),
           ('QUAN', 'I thought I was saving you.', dict(tone='sad', wait=.7)),
           ('MINH', 'You saved your ledger.', dict(tone='quiet', wait=.9, post=1.6)), wide=None, every=9)
    s.hush('CU', 'QUAN', 3., do=[(0, 'QUAN', 'look', 'MINH'), (1., 'QUAN', 'emo', 'HC-MOT-055')])
    s.amb(BAMBOO, -4)
    return s


def s22():
    s = Sc('S22', 'A new kind of question', 'HC-BG-017', 'ww1_van_phong', 'room', bg_opts=dict(mam=False))
    s.who('QUAN', QUAN, 'chieu-150', 1, 'HC-MOT-135', V['QUAN'], y=898)
    s.who('A', 'HC-CHR-049', 'chieu+230', -1, 'HC-MOT-135', V['M1'], y=898)
    s.who('B', 'HC-CHR-014', 'chieu+230', -1, 'HC-MOT-135', V['M2'], y=898, hidden=True)
    s.who('TAM', TAM, 'chieu+230', -1, 'HC-MOT-135', V['TAM'], y=898, hidden=True)
    s.prop(LEDGER, 'chieu+50', 908, z=6, dau=False)
    s.tell('For two days, he sat on a mat and asked. Every man, from both villages, one at a time.', 'FS', on=['QUAN', 'A'], cam=PUSH, sfx=[(.5, PAGE, -3)])
    s.shot('MCU', on='A', over='QUAN', lines=[('QUAN', 'Do you want to go?', dict(wait=.4)), ('A', 'No, sir.', dict(wait=.6)), ('QUAN', 'Then I will write no.', dict(wait=.4))], do=[(0, 'A', 'look', 'QUAN'), ('L2', 'A', 'emo', 'HC-MOT-234')], post=.4)
    s.shot('MCU', on='B', over='QUAN', lines=[('QUAN', 'Do you?', dict(wait=.4)), ('B', 'Yes. I have debts. And I would like to see a mountain.', dict(wait=.5))], do=[(0, 'A', 'hide'), (0, 'B', 'show'), (0, 'B', 'look', 'QUAN'), ('L1', 'B', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('MS', on=['QUAN', 'TAM'], lines=[('TAM', 'I do not want to go, Father. Is a man allowed to say that?', dict(tone='quiet', wait=.6)), ('QUAN', 'He is now.', dict(tone='quiet', wait=.7))], do=[(0, 'B', 'hide'), (0, 'TAM', 'show'), (0, 'TAM', 'look', 'QUAN'), (0, 'QUAN', 'look', 'TAM'), ('L1', 'QUAN', 'emo', 'HC-MOT-062')], post=1.6)
    s.amb('HC-SFX-179', -3).amb(BIRDS, -8)
    s.music(HOPE, -4, fade_in=1.5)
    return s


def s23():
    s = office('S23', 'Seven')
    ruler(s, 'ban-200', FAKE, muc=338.)
    s.tell('He brought back the false ruler, his wooden seal, and a list. Seven names. Every one had signed for himself.', 'WS', on=['QUAN', 'REMY'], cam=PUSH)
    s.talk(('REMY', 'Seven. I need twenty-four.', dict(emo='tired')),
           ('QUAN', 'Seven who chose. For the other seventeen, sir, write my name.', dict(emo='firm', hear='surprised', wait=.4)),
           ('REMY', 'One man does not make seventeen.', dict(wait=.4)),
           ('QUAN', 'Then measure what I have done, sir. See how tall it is.', dict(tone='quiet', wait=.6, post=1.8)), wide=None)
    s.shot('MS', on='REMY', lines=[('KE', 'The doctor took the seal. He looked at the ruler for a while. Then he tore out the page with the arrow.', dict(wait=.4))], do=[(0, 'REMY', 'look', (1640, 760)), ('L0+4', 'REMY', 'emo', 'HC-MOT-061')], sfx=[('L0e-.4', 'HC-SFX-006', 1)], post=1.2)
    return s.cut('mist')


def s24():
    s = bridge('S24', 'Leave the lamp on', 'cq_som_mai', 'sang')
    s.who('MINH', 'HC-CHR-024', 'giua+60', -1, 'stand', V['MINH'])
    s.who('SIS', 'HC-CHR-153', 'giua-330', 1, 'stand', V['BEE'])
    s.who('QUAN', QUAN, 'giua-230', 1, 'stand', V['QUAN'])
    s.who('BAO', BAO, 'giua-480', 1, 'stand', V['BAO'])
    s.tell('Seven men crossed the bridge that morning. Minh left his sister in the house of the man who was no longer headman.', 'WS', on=['BAO', 'QUAN', 'MINH'], cam=PUSH)
    s.talk(('MINH', 'She is afraid of the dark. Leave a lamp on for her.', dict(tone='quiet', emo='sad', wait=.5)),
           ('QUAN', 'All night.', dict(tone='quiet', emo='tender', wait=.5, post=1.2)), wide='MS')
    s.shot('WS', on=['BAO', 'QUAN', 'MINH'], do=[(.2, 'MINH', 'face', 1), (.3, 'MINH', 'move', 'ha+330', dict(gait='HC-MOT-017', dur=9.)), (.5, 'SIS', 'gesture', 'HC-MOT-199')], lines=[('KE', 'In March of 1916 alone, the villages of the north handed over more than twenty-two thousand men.', dict(wait=1.6))], post=.6)
    s.talk(('QUAN', 'The men up there on the dike. Which village is that?', dict(emo='worried', wait=.4)),
           ('BAO', 'One that had no carpenter.', dict(tone='quiet', wait=.8, emo='sad', post=2.4)), wide=None, group=['QUAN', 'BAO'])
    s.amb(BAMBOO, -5)
    s.music(SAD, -4, fade_in=2.)
    kind(s, 'SIS', 2)
    return s.cut('ink')


def s25():
    s = yard('S25', 'The toy', 'med_lang_chieu', vach=True)
    ruler(s, 'giua-60', FAKE, muc=250.)
    s.who('K1', 'HC-CHR-153', 'giua-10', 1, 'HC-MOT-089', V['KID'])
    s.who('K2', 'HC-CHR-153', 'giua+170', -1, 'stand', V['KID2'])
    s.who('OLD', OLD, 'giua-260', 1, 'stick', V['OLD'])
    s.who('MINH', 'HC-CHR-008', 'cot+640', -1, 'tired', V['MINH'])
    s.place('Four years later')
    s.shot('WS', on=['OLD', 'K1', 'K2'], cam=PUSH, lines=[('K1', 'One metre and nothing! I am too short!', dict(wait=1., tone='laugh')), ('KE', 'The false ruler had become a toy. The true one hung in the temple.', dict(wait=.5))], sfx=[('L0e', 'HC-SFX-056', -3)])
    s.shot('FS', on='MINH', do=[(.2, 'MINH', 'move', 'cot+40', dict(gait='HC-MOT-020', dur=6.5))], lines=[('KE', 'A man in an old French coat came across the bridge. He was limping.', dict(wait=.6))], post=1.4)
    s.amb(BIRDS, -3)
    s.music(THEME, -5, fade_in=2.)
    kind(s, 'K2', 5)
    return s


def s26():
    s = yard('S26', 'The fifth man', 'med_lang_chieu', vach=True)
    s.who('QUAN', QUAN, 'giua-20', 1, 'stand', V['QUAN'])
    s.who('MINH', 'HC-CHR-008', 'giua+270', -1, 'stand', V['MINH'])
    s.talk(('QUAN', 'Seven went. You are the fifth one home.', dict(tone='quiet', wait=.8, emo='tender')),
           ('MINH', 'The other two asked me to bring you a question.', dict(tone='quiet', emo='sad', wait=.6, hear='worried')),
           ('QUAN', 'Ask it. I have learned to listen.', dict(tone='quiet')),
           ('MINH', 'They wanted to know if they are still tall. Here at home.', dict(tone='quiet', wait=.7, emo='tears', hear='tears', post=1.2)), wide='MS', every=9)
    s.hush('CU', 'QUAN', 2.8, do=[(0, 'QUAN', 'look', 'MINH'), (.2, 'QUAN', 'emo', 'HC-MOT-055')])
    s.shot('MS', on='QUAN', lines=[('QUAN', 'Bao cut a mark for every man who went. On the true one.', dict(tone='quiet', wait=.6)), ('QUAN', 'Those two are at the top.', dict(tone='quiet', wait=.8))], do=[(0, 'QUAN', 'look', 'MINH'), ('L0', 'QUAN', 'face', -1), ('L0', 'QUAN', 'look', (620, 560))], post=2.4, cam=PUSH, dx=-190)
    s.amb(BAMBOO, -5)
    return s


def s27():
    s = yard('S27', 'May I?', 'med_lang_chieu', vach=True)
    s.who('QUAN', QUAN, 'giua-200', 1, 'stand', V['QUAN'])
    s.who('SIS', 'HC-CHR-109', 'giua+30', -1, 'stand', V['BEE'])
    s.who('MINH', 'HC-CHR-008', 'giua+270', -1, 'stand', V['MINH'])
    ruler(s, 'giua+100', TRUE, muc=338., z=-9)
    s.shot('WS', on=['QUAN', 'SIS', 'MINH'], lines=[('KE', 'His sister had grown. There had been a lamp in her window for four years.', dict(wait=.5))], do=[(.4, 'MINH', 'emo', 'HC-MOT-238'), (.4, 'SIS', 'face', 1), (.4, 'SIS', 'look', 'MINH')], post=.8)
    s.shot('MS', on=['SIS', 'MINH'], lines=[('MINH', 'You have to be measured. Quan, how tall is she?', dict(tone='quiet', wait=.4))], do=[(0, 'MINH', 'look', 'SIS'), ('L0', 'MINH', 'emo', 'HC-MOT-238'), ('L0+1.6', 'MINH', 'look', 'QUAN')], post=.5)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'I do not know. I would have to ask her first.', dict(wait=.8))], do=[(0, 'QUAN', 'look', 'SIS'), ('L0', 'QUAN', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('MS', on=['QUAN', 'SIS'], lines=[('QUAN', 'Would you like to be measured?', dict(tone='quiet', wait=.3)), ('SIS', 'No.', dict(wait=1.2))], do=[(0, 'SIS', 'face', -1), (0, 'SIS', 'look', 'QUAN'), (0, 'QUAN', 'look', 'SIS')], post=1.2)
    s.shot('MCU', on='QUAN', lines=[('QUAN', 'Then I will write no.', dict(emo=None, wait=.4))], do=[(0, 'QUAN', 'look', 'SIS'), ('L0', 'QUAN', 'emo', 'HC-MOT-062')], post=1.2)
    s.shot('WS', on=['QUAN', 'SIS', 'MINH'], cam=CRANE_UP, dur=8.5, sfx=[(.4, 'HC-SFX-032', -5)], do=[(.3, 'MINH', 'gesture', 'HC-MOT-223')])
    s.text('THE END', 'E-6', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(BIRDS, -2)
    return s


def film():
    return make('WW1-02', 'The Village That Shrank', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s12b, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26, s27)],
                voices={k: V[k] for k in ('CRIER', 'WOMAN')}, names={'CRIER': 'Town crier', 'A': 'Villager', 'B': 'Villager', 'WOMAN': 'Old woman', 'OLD': 'Old keeper', 'SIS': 'Sister'},
                score=[dict(id=THEME, t0='S27', t1='S27e', gain=0, fade_in=2., fade_out=3.)],
                chapters=[('Too short for the war', 'S1'), ('The crier', 'S2'), ('A longer ruler', 'S5'), ('A village with sour soil', 'S10'), ('Twelve more', 'S12'), ('The blue cloth', 'S17'), ('Two rulers', 'S20'),
                          ('Asking every man', 'S22'), ('Four years later', 'S25')])


THUMB = dict(scene='S1', at=19.6, text='WAR?|TOO SHORT|TO GO', side='right', zoom=1.3, dx=-190, dy=60, hide=['A', 'B'])
SEO = dict(
    title='A Whole Village Shrank Overnight to Escape World War 1',
    alt_titles=['The Village That Shrank | A WW1 Story Nobody Tells', 'He Carved a Fake Ruler to Save His Village From War'],
    description="""In 1916 the army comes to a village in northern Vietnam and measures the men. Anyone over one metre fifty goes to the war in France. So the headman asks the carpenter for a new ruler, just a little too long, and in one morning the whole village becomes too short for World War 1.

It works beautifully. The village throws a party. Then the headman crosses the bridge and hears what happened to the number he left blank.

The Village That Shrank is an animated short film about recruiting in Vietnam during the First World War: the minimum height of one metre fifty, the bonus of two hundred francs, the village chiefs who had to deliver the men, and the people who were counted, measured and written down.

A funny story that slowly stops being funny. No battlefield, just a carpenter, a daughter with sharp eyes and a piece of blue cloth. Watch who is not laughing in the first ten minutes.

New animated history stories on this channel. Subscribe if you like war stories about ordinary people.""",
    keywords=['ww1 story', 'world war 1 animation', 'animated short film', 'stickman animation', 'vietnam history', 'untold history', 'ww1 recruitment', 'historical short film', 'history animation', 'first world war', 'plot twist story',
              'indochina ww1', 'war stories', 'stick figure film'],
    hashtags=['#WW1', '#AnimatedShortFilm', '#History', '#Stickman'],
    playlist='Stickman Historical Cinema: World War I',
    pinned_comment='Quan lied to protect his own people. Would you have carved the ruler? And who would you have asked first?')
