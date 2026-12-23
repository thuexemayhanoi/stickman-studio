"""The Hired Letter Writer. English film from historical/films/WW1-01.film.txt. Desk scenes reuse the staging of the reviewed trial."""
from ...trials.ww1_01 import AO_GAP, BUT_BAN, BUT_GOI, PHONG, THO, ban_viet, ngoi_doi, viet
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

LANH, THIEN, HORN, JEANNE, CENSOR, MOTHER, GAM, POST = (f'HC-CHR-{n:03d}' for n in (1, 2, 3, 4, 5, 6, 7, 14))
LANH_HOME = 'HC-CHR-085'
V = dict(LANH='EN-02', THIEN='EN-03', HORN='EN-13', JEANNE='EN-18', CENSOR='EN-05', MOTHER='EN-26', GAM='EN-20', POST='EN-09', MAN='EN-12', BOY='EN-28')
PEN, PAPER, STAMP, NIGHT, WIND, FACTORY, CLOCK, CROWD, BIRDS = (f'HC-SFX-{n:03d}' for n in (4, 5, 7, 9, 2, 14, 20, 31, 41))
LULLABY, BUNK, SAD, HOPE, HOMEWARD, FUNERAL = 'HC-MUS-001', 'HC-MUS-002', 'HC-MUS-004', 'HC-MUS-005', 'HC-MUS-006', 'HC-MUS-036'
NO_SNOW = dict(treo=64, tuyet=False)


def hut(id, title, look='ww1_lan_dem', coat=None, pile=4, snow=True, hold=BUT_BAN, emo=None):
    """Barracks at night, Lanh at the writing table facing left."""
    s = Sc(id, title, 'HC-BG-001', look, 'hut', bg_opts=dict(treo=64) if snow else NO_SNOW)
    s.who('LANH', LANH, 'ban', -1, 'sit_table', V['LANH'], hold=hold, emo=emo)
    ban_viet(s, ao=coat, chong=pile, toi=1300.)
    s.amb(NIGHT, -2)
    return s


def porch(id, title, look='ww1_ben_cang'):
    s = Sc(id, title, 'HC-BG-002', look, 'yard')
    s.who('LANH', LANH, 'thung', 1, 'write_knee', V['LANH'], hold=BUT_GOI)
    return s.prop('HC-PRP-006', 'thung', z=-6)


def s1():
    s = porch('S1', 'The queue')
    s.who('HORN', HORN, 'thung+250', -1, 'tired', V['HORN'])
    s.crowd(THO, 9, 850, 1800, 872, 905, ['HC-MOT-010', 'HC-MOT-003', 'HC-MOT-001'], faces=-1, seed=4, s0=.93, s1=1.02, dim=.12, drift=-3.)
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.shot('AT', at=(1080, 650, 1.7), cam=SLIDE, lines=[('KE', 'Every morning, before the whistle, there was a queue.', dict(wait=.8)), ('KE', 'They were not waiting for food.', dict(wait=.5))], post=.6)
    s.shot('CU', on='LANH', lines=[('KE', 'They were waiting for words.', dict(wait=.4))], do=[*viet('LANH_GOI', 3.)], sfx=[(.2, PEN, 0)], post=1.)
    s.tell(['January, 1917. A camp for Vietnamese workers, beside the powder works at Angouleme, in France.', 'Most of them could not read. One of them could.'], 'WS', on=['HORN', 'LANH'], cam=PUSH,
           do=[*viet('LANH_GOI', 9.)], post=1.)
    s.card('THE HIRED LETTER WRITER', 'A story of the First World War', 'S2+.5', 'S2+6.5')
    s.talk(('LANH', 'One penny a letter. Crying costs extra. It smudges the paper.', dict(do=viet('LANH_GOI', 1.))),
           ('HORN', 'Then is it cheaper if I laugh?', dict(emo='smile')),
           ('LANH', 'Uncle Horn, you have never once laughed.', dict(emo='smile', post=1.2)))
    s.amb('HC-SFX-014', -4).amb(WIND, -6).amb(CROWD, -6)
    s.music(LULLABY, -2, fade_in=2.)
    return s.cut('ink')


def s2():
    s = hut('S2', 'Meat three times a day')
    s.who('THIEN', THIEN, 'ban-390', 1, 'stand', V['THIEN'], hold={'n': ('HC-PRP-012', dict(ao='cam'))})
    ngoi_doi(s, 12)
    s.tell('Thien, from hut seven, paid for a letter every Sunday. He never sat down to dictate. He performed.', 'FS', on=['THIEN', 'LANH'], cam=PUSH, do=[*viet('LANH', 5.), (.4, 'THIEN', 'move', 'ban-335'), (2., 'THIEN', 'gesture', 'HC-MOT-027')])
    s.talk(('THIEN', 'Write: Mother, I eat three times a day. With meat.', dict(emo='smile', act='shrug')),
           ('LANH', 'Meat? Which day was that?', dict(emo='doubt')),
           ('THIEN', 'The day she asks. On that day, there is meat.', dict(emo='smile')),
           ('THIEN', 'And write: the blankets here are so warm, I have to kick them off.', dict(tone='laugh')),
           ('LANH', "Thien, your blanket has a hole in it. I can see your knee.", dict(hear='fading_smile')),
           ('THIEN', 'Then write it from the side without the hole.', dict(emo='tender', post=1.3)))
    s.music(BUNK, -4, fade_in=1.5)
    return s.cut('letter')


def s2b():
    s = hut('S21A', 'Everybody lies', pile=6)
    s.who('A', 'HC-CHR-008', 'ban-330', 1, 'stand', 'EN-08')
    s.who('B', 'HC-CHR-009', 'ban-330', 1, 'stand', 'EN-16', hidden=True)
    s.who('C', 'HC-CHR-010', 'ban-330', 1, 'stand', 'EN-11', hidden=True)
    s.tell('Within a month he knew the private life of the whole camp.', 'FS', on=['A', 'LANH'], cam=PUSH, do=[*viet('LANH', 3.)])
    s.shot('MCU', on='A', over='LANH', lines=[('A', 'Tell my wife I do not drink.', dict(wait=.3)), ('LANH', 'You are drunk now.', dict(wait=.3)), ('A', 'Then write it quickly.', dict(wait=.3))], do=[(0, 'A', 'look', 'LANH')], post=.4)
    s.shot('MCU', on='B', over='LANH', lines=[('B', 'Tell my brother he can sell the pig. No. Tell him to wait. No. Ask the pig.', dict(wait=.3))], do=[(0, 'A', 'hide'), (0, 'B', 'show'), (0, 'B', 'look', 'LANH'), ('L0', 'B', 'emo', 'HC-MOT-061')], post=.4)
    s.shot('MCU', on='C', over='LANH', lines=[('C', 'Tell my mother I am eighteen.', dict(wait=.3)), ('LANH', 'She was there when you were born. She knows how old you are.', dict(wait=.4)), ('C', 'Then tell her the army thinks I am eighteen.', dict(wait=.5))],
           do=[(0, 'B', 'hide'), (0, 'C', 'show'), (0, 'C', 'look', 'LANH'), ('L2', 'C', 'emo', 'HC-MOT-062')], post=1.)
    s.shot('MS', on='LANH', lines=[('KE', 'He wrote it all down, and he made it kinder. Nobody asked him to do that part.', dict(wait=.5))], do=[*viet('LANH', 4.)], post=.8)
    return s


def s3():
    s = Sc('S3', 'The green lamp', 'HC-BG-004', 'ww1_van_phong', 'office')
    s.who('CENSOR', CENSOR, 'ban-40', 1, 'sit_table', V['CENSOR'], y=805, hold={'f': 'HC-PRP-002'})
    s.prop('HC-PRP-004', 'ban+150', 706, z=14, depth=1.03)
    s.place('The censor\'s office, Marseille')
    s.tell("Every letter had a first reader, and it was not the mother.", 'WS', on='CENSOR', cam=PUSH, do=[(0, 'CENSOR', 'look', (980, 760))], wait=1.4, post=1.)
    s.shot('MCU', on='CENSOR', lines=[('CENSOR', '"Yellow smoke in the factory." No.', dict(wait=.6))], do=[(0, 'CENSOR', 'look', (980, 760))], sfx=[('L0e+.1', PEN, 0)], post=1.2)
    s.shot('CU', on='CENSOR', lines=[('CENSOR', '"The blankets are so warm, I have to kick them off."', dict(wait=.5)), ('CENSOR', 'Hm. A lie.', dict(wait=.7)), ('CENSOR', 'Lying is not forbidden.', dict(wait=.5))],
           do=[(0, 'CENSOR', 'look', (980, 760)), ('L1', 'CENSOR', 'emo', 'HC-MOT-061'), ('L2', 'CENSOR', 'emo', 'HC-MOT-062')], post=.6)
    s.shot('MS', on='CENSOR', dur=2.6, sfx=[(.9, STAMP, 2)], do=[(.4, 'CENSOR', 'gesture', 'HC-MOT-050')])
    s.amb(CLOCK, 2).amb('HC-SFX-027', 0)
    return s.cut('page')


def s4():
    s = Sc('S4', 'A trade with no complaints', 'HC-BG-003', 'ww1_van_phong', 'hut')
    s.who('HORN', HORN, 'ban-210', 1, 'stand', V['HORN'])
    s.who('THIEN', THIEN, 'ban+190', -1, 'stand', V['THIEN'])
    s.who('JEANNE', JEANNE, 1900, -1, 'stand', V['JEANNE'], hidden=True)
    s.crowd(THO, 5, 1380, 1800, 880, 902, ['HC-MOT-001', 'HC-MOT-010'], faces=-1, seed=9, dim=.3)
    s.place('Dinner: rice water')
    s.talk(('HORN', 'At home I played the horn at funerals. A fine trade. The customers never complain.', dict(emo='calm', hear='smile')),
           ('THIEN', 'And here, uncle? What do you blow on here?', dict(emo='smile')),
           ('HORN', 'My soup.', dict(post=1.1)), wide='FS')
    s.shot('FS', on=['HORN', 'THIEN', 'JEANNE'], do=[(0, 'JEANNE', 'show'), (0, 'JEANNE', 'move', 'ban+430', dict(dur=1.8)), (.8, 'HORN', 'look', 'JEANNE'), (.8, 'THIEN', 'look', 'JEANNE'), (2., 'THIEN', 'face', 1)],
           lines=[('JEANNE', 'Here. It is cheese. It only smells dead.', dict(wait=2.))], post=.6)
    s.shot('MCU', on='HORN', lines=[('HORN', 'Then I should play for it.', dict(wait=.4))], do=[(0, 'HORN', 'look', 'JEANNE'), ('L0', 'HORN', 'emo', 'HC-MOT-052')], post=1.2)
    s.amb('HC-SFX-127', -4).amb(CROWD, -8)
    return s


def s5():
    s = Sc('S5', 'Gently', 'HC-BG-005', 'ww1_nha_may', 'yard')
    s.who('JEANNE', JEANNE, 'cong+330', 1, 'stand', V['JEANNE'])
    s.who('THIEN', THIEN, 'goong-130', -1, 'stand', V['THIEN'])
    s.who('LANH', LANH, 'goong+90', -1, 'stand', V['LANH'])
    s.vfx('HC-VFX-002', 960, 885, z=40)
    s.tell('Jeanne had worked in the powder rooms for two years. She taught the new men one word of French.', 'WS', on=['JEANNE', 'THIEN', 'LANH'], cam=PUSH)
    s.talk(('JEANNE', 'Doucement. Gently. If you learn only one word, learn that one.', dict(emo='firm', say='Doo-se-mahn. Gently. If you learn only one word, learn that one.')),
           ('THIEN', 'At home we only walk like this when we carry a baby.', dict(emo='smile')),
           ('JEANNE', 'Good. Then carry the baby.', dict(emo='smile', post=1.)), wide=None)
    s.shot('MCU', on='THIEN', lines=[('THIEN', 'Lanh, my hands are turning yellow. Do not put that in the letter.', dict(tone='quiet', wait=.5))], do=[(0, 'THIEN', 'face', 1), (0, 'THIEN', 'look', 'LANH'), ('L0', 'THIEN', 'emo', 'HC-MOT-053')], post=1.4)
    s.amb(FACTORY, -2).amb(WIND, -8)
    return s.cut('mist')


def s6():
    s = hut('S6', 'Mother answers', pile=7, hold={'n': 'HC-PRP-002'})
    s.who('THIEN', THIEN, 'ban-330', 1, 'stand', V['THIEN'], y=862, z=-28, scale=.95)
    ngoi_doi(s, 3516)
    s.place('March. A letter from home', y=170)
    s.shot('MS', on=['THIEN', 'LANH'], cam=PUSH, lines=[('MOTHER', 'You say you kick off your blanket. You slept beside me for twenty years, and you never kicked a blanket in your life.', dict(space='narrator', wait=1.6))],
           do=[(0, 'LANH', 'gesture', 'HC-MOT-036'), (0, 'THIEN', 'look', 'LANH'), (0, 'THIEN', 'emo', 'HC-MOT-064'), ('L0e-1', 'THIEN', 'emo', 'HC-MOT-059')], sfx=[(.6, PAPER, -3)])
    s.shot('CU', on='THIEN', over='LANH', lines=[('THIEN', 'There! You see? Try hiding anything from that woman!', dict(tone='laugh', wait=.2))], do=[('L0', 'THIEN', 'emo', 'HC-MOT-052')], post=.8)
    s.shot('MCU', on='LANH', lines=[('MOTHER', 'The moon was very round last night. I sat and looked at it till late.', dict(space='narrator', wait=.4))], do=[(0, 'LANH', 'look', (820, 740)), ('L0+1', 'LANH', 'emo', 'HC-MOT-062')], post=.5)
    s.shot('CU', on='THIEN', lines=[('THIEN', 'The moon? Her eyes must be better. When I left, she waved goodbye to the buffalo.', dict(wait=.3))], do=[(0, 'THIEN', 'look', 'LANH'), ('L0', 'THIEN', 'emo', 'HC-MOT-061'), ('L0e', 'THIEN', 'emo', 'HC-MOT-052')], post=1.4)
    s.music(LULLABY, -3, fade_in=1.5)
    return s


def s7():
    s = hut('S7', 'One word', pile=5)
    s.who('THIEN', THIEN, 'ban-330', 1, 'stand', V['THIEN'])
    s.tell('That night Thien asked for something new. He did not want a letter. He wanted to write one word, with his own hand.', 'FS', on=['THIEN', 'LANH'], cam=PUSH, do=[(0, 'THIEN', 'look', 'LANH'), (0, 'LANH', 'look', 'THIEN')])
    s.talk(('THIEN', 'Mother. Teach me how to write mother.', dict(emo='firm')),
           ('LANH', 'Hold the pencil. It is not a shovel.', dict(emo='smile')),
           ('THIEN', 'It weighs more than a shovel.', dict(emo='worried', post=.9)), wide=None)
    s.shot('MS', on='LANH', dur=4.6, sfx=[(.6, PEN, 0)])
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S4', t1='S5', giay='thu', cho=.5, size=190, c='#2a1a14', speed=3., lines=['Mother'])
    s.shot('MCU', on='THIEN', over='LANH', lines=[('THIEN', "Look at it. It's falling over.", dict(wait=.3)), ('THIEN', "Don't send it yet. Not till I can make it stand up straight.", dict(tone='quiet', wait=.6))],
           do=[(0, 'THIEN', 'look', 'LANH'), ('L1', 'THIEN', 'emo', 'HC-MOT-062')], post=1.5)
    return s


def s8():
    s = Sc('S8', 'The shift', 'HC-BG-001', 'ww1_lan_dem', 'hut', bg_opts=dict(treo=64))
    s.who('LANH', LANH, 'ban', -1, 'sit_table', V['LANH'], hold=BUT_BAN)
    s.who('THIEN', THIEN, 'ban-330', 1, 'stand', V['THIEN'], y=862, z=-28, scale=.95, hold={'n': ('HC-PRP-012', dict(ao='cam'))})
    ban_viet(s, chong=7, toi=1300.)
    s.prop('HC-PRP-012', 'ban-22', 697, z=1, flip=True, t0='S4-.01', ao='phu')
    s.shot('MS', on='LANH', dx=40, lines=[('LANH', 'Fourteen letters left. And the night shift is calling me.', dict(wait=1.))], do=[*viet('LANH', 1.6), (.1, 'LANH', 'emo', 'HC-MOT-060'), ('L0', 'LANH', 'look', 'THIEN'), ('L0+1.3', 'THIEN', 'move', 'ban+112', dict(dur=2.7))],
           sfx=[(.2, 'HC-SFX-012', -2)], post=1.)
    s.shot('MCU', on='THIEN', dx=-60, lines=[('THIEN', 'Keep writing. I will take your shift.', dict(wait=.4))], do=[(0, 'THIEN', 'face', -1), (0, 'THIEN', 'look', 'LANH')], post=.5)
    s.shot('MCU', on='LANH', lines=[('LANH', 'You are coughing.', dict(wait=.3))], do=[(0, 'LANH', 'look', 'THIEN'), (0, 'LANH', 'emo', 'HC-MOT-056')])
    s.shot('MCU', on='THIEN', lines=[('THIEN', 'Fourteen mothers are waiting. I have only the one.', dict(wait=.4))], do=[(0, 'THIEN', 'drop', 'n'), (0, 'THIEN', 'look', 'LANH'), ('L0', 'THIEN', 'emo', 'HC-MOT-052')], sfx=[(.05, 'HC-SFX-040', -3)], post=.5)
    s.shot('MS', on=['LANH', 'THIEN'], lines=[('LANH', 'And your coat?', dict(wait=.4)), ('THIEN', 'You know me. I kick off my blankets.', dict(wait=.5))], do=[(0, 'LANH', 'look', 'THIEN'), ('L1', 'THIEN', 'emo', 'HC-MOT-052')], post=.8)
    s.shot('AT', at=(1395, 640, 1.3), dur=6., do=[(.15, 'THIEN', 'face', 1), (.2, 'THIEN', 'move', 2060), (.9, 'LANH', 'look', 'THIEN'), (4.6, 'LANH', 'look', (820, 740))], sfx=[(2.6, 'HC-SFX-026', 0, .4)])
    s.amb(NIGHT, -2).amb(WIND, -3)
    return s.cut('snow')


def s9():
    s = Sc('S9', 'A folded blanket', 'HC-BG-001', 'ww1_van_phong', 'hut', bg_opts=dict(treo=64))
    s.who('LANH', LANH, 'giuong+430', -1, 'carry', V['LANH'], hold={'f': AO_GAP}, emo='sad')
    s.who('HORN', HORN, 'giuong+585', -1, 'tired', V['HORN'], emo='sad', z=8)
    s.prop('HC-PRP-012', 'giuong', z=4)
    s.crowd(THO, 6, 1310, 1870, 868, 896, ['HC-MOT-001', 'HC-MOT-010'], faces=-1, seed=21, s0=.92, s1=1., dim=.25, emo='HC-MOT-054')
    s.vfx('HC-VFX-015', 820, 905, z=35, strength=.3)
    s.hush('WS', 'LANH', 5., cam=PUSH, do=[(1., 'LANH', 'move', 'giuong+325', dict(gait='HC-MOT-018')), (1.6, 'HORN', 'move', 'giuong+530', dict(gait='HC-MOT-019')), (3., 'LANH', 'look', (420, 880))])
    s.shot('MCU', on='HORN', dx=70, dy=-70, lines=[('HORN', 'They say it was his lungs. He went when the rooster crowed.', dict(tone='quiet', wait=.5)), ('HORN', 'But there are no roosters here.', dict(tone='sad', wait=.8))],
           do=[(0, 'HORN', 'look', 'LANH'), ('L1', 'HORN', 'look', (300, 940))], post=1.1)
    s.shot('MCU', on='LANH', dx=100, lines=[('LANH', 'That was my shift.', dict(tone='sad', wait=1.2))], do=[(0, 'LANH', 'look', (700, 880)), ('L0e', 'LANH', 'emo', 'HC-MOT-055')], post=2.)
    s.shot('MS', on=['LANH', 'HORN'], lines=[('HORN', 'Yes. But who will you say that to now?', dict(tone='quiet', wait=.5))], do=[(0, 'HORN', 'move', 'giuong+490'), ('L0+.4', 'HORN', 'gesture', 'HC-MOT-043'), ('L0e+.5', 'LANH', 'gesture', 'HC-MOT-041')], post=2.4)
    s.amb(WIND, -4).amb('HC-SFX-027', -6)
    return s


def s10():
    s = hut('S10', 'Two pieces of paper', coat='khoac', pile=2, emo='sad')
    s.tell(['The camp office gave Lanh a form. He filled in the name of his friend, in the finest handwriting of his life.', 'Then he took a clean sheet.'], 'MS', on='LANH', cam=PUSH, do=[*viet('LANH', 7.)], sfx=[(.6, PEN, -2), (4., PEN, -3)], post=1.)
    s.shot('CU', on='LANH', lines=[('KE', 'The form would travel by government: province, district, village chief. The letter would travel by post. Nobody could say which one would arrive first.', dict(wait=.3))], do=[(0, 'LANH', 'look', (820, 740))], post=.8)
    s.shot('MS', on='LANH', dur=10.5, lines=[('LANH', 'Mother, I am still well.', dict(tone='quiet', wait=1., gain=2.5)), ('LANH', 'I am learning to write. My letters are ugly. Please do not laugh.', dict(tone='quiet', wait=.9, gain=2.))], sfx=[(.3, PEN, -1)])
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S2', giay='thu', tay='lanh', cho=.35, size=104, c='#2a1a14', speed=11.5, lines=['Mother, I am still well.', 'I am learning to write.', 'Please do not laugh.'])
    s.music(SAD, -4, t0='S1', fade_in=2.)
    return s.cut('ink')


def s11():
    s = porch('S11', 'The horn stays silent', 'ww1_lan_dem')
    s.who('HORN', HORN, 'thung+300', -1, 'lean', V['HORN'], emo='sad')
    s.prop('HC-PRP-012', 'thung+30', 708, z=1, ao='khoac')
    s.vfx('HC-VFX-003', 0, 0, screen=True, z=70)
    s.talk(('HORN', 'For thirty years I played for the dead.', dict(wait=.8, hear='worried')),
           ('HORN', 'No one ever hired me to play for a dead man pretending to be alive.', dict(emo='doubt')),
           ('LANH', 'He is all she has.', dict(tone='quiet', wait=.6)),
           ('HORN', 'And when will you let her stop having him?', dict(emo='sad', wait=.5)),
           ('LANH', 'When the war ends.', dict(tone='sad', wait=1., post=2.)), wide='FS', every=9)
    s.amb(WIND, 0).amb('HC-SFX-012', -10)
    return s


def s12():
    s = Sc('S12', 'The same name twice', 'HC-BG-004', 'ww1_van_phong', 'office')
    s.who('CENSOR', CENSOR, 'ban-40', 1, 'sit_table', V['CENSOR'], y=805, hold={'f': 'HC-PRP-002'})
    s.prop('HC-PRP-004', 'ban+150', 706, z=14, depth=1.03)
    s.tell('In Marseille, the man with the green lamp had two papers on his desk. A list of the dead. And a letter. The same name was on both.', 'WS', on='CENSOR', cam=PUSH, do=[(1.2, 'CENSOR', 'look', (980, 760))])
    s.shot('CU', on='CENSOR', lines=[('CENSOR', 'Died on the twenty-fourth. Wrote to his mother on the twenty-ninth.', dict(wait=.7))], do=[(0, 'CENSOR', 'look', (980, 760)), ('L0+2', 'CENSOR', 'emo', 'HC-MOT-061')], post=1.6)
    s.shot('MCU', on='CENSOR', lines=[('CENSOR', 'It gives away no military secrets. It does not insult the government.', dict(wait=.4))], do=[(0, 'CENSOR', 'look', (980, 760))], post=1.)
    s.shot('MS', on='CENSOR', lines=[('CENSOR', 'So. Let it pass.', dict(tone='quiet', wait=.8))], do=[('L0', 'CENSOR', 'emo', 'HC-MOT-062'), ('L0e+.3', 'CENSOR', 'gesture', 'HC-MOT-050')], sfx=[('L0e+.75', STAMP, 0)], post=2.6)
    s.amb(CLOCK, 3).amb('HC-SFX-027', 0)
    return s.cut('letter')


def s13():
    s = hut('S13', 'You write differently now', coat='khoac', pile=5, snow=False, hold={'n': 'HC-PRP-002'})
    s.place('Three months later', y=170)
    s.shot('MLS', on='LANH', dx=-70, cam=PUSH, lines=[('MOTHER', 'You write differently now. Before, you only boasted about meat. Now you ask if I am cold.', dict(space='narrator', wait=1.6))], do=[(0, 'LANH', 'gesture', 'HC-MOT-036')], sfx=[(.2, PAPER, -2)])
    s.shot('CU', on='LANH', lines=[('MOTHER', 'I like this son better. But do not tell the old one.', dict(space='narrator', wait=.3)), ('LANH', 'The old one is listening, Mother.', dict(tone='quiet', wait=1.3))],
           do=[('L0', 'LANH', 'emo', 'HC-MOT-052'), ('L0e+.2', 'LANH', 'emo', 'HC-MOT-055'), (0, 'LANH', 'look', (850, 800)), ('L1', 'LANH', 'look', (430, 700))], post=2.)
    s.music(LULLABY, -1, fade_in=2.)
    return s


def s14():
    s = Sc('S14', 'Blue curtains', 'HC-BG-005', 'ww1_binh_minh', 'yard')
    s.who('JEANNE', JEANNE, 'goong-120', 1, 'stand', V['JEANNE'], hold={'n': PHONG})
    s.who('LANH', LANH, 'goong+130', -1, 'stand', V['LANH'])
    s.talk(('JEANNE', 'My fiancé. The telegram came on a Monday. His letter came on Thursday.', dict(emo='sad', hear='sad', say='My fee-on-say. The telegram came on a Monday. His letter came on Thursday.')),
           ('JEANNE', 'He was asking what colour I wanted for the curtains.', dict(emo='fading_smile', wait=.5)),
           ('LANH', 'Were you angry with the letter?', dict(tone='quiet')),
           ('JEANNE', 'I answered it. Blue.', dict(wait=.6, post=1.)),
           ('JEANNE', 'If somebody had gone on writing to me, I would have read them all. I would have known. And I would have read them.', dict(tone='quiet', wait=.4, emo='tender', hear='tears', post=1.8, cam=PUSH)), wide='MS', every=9)
    s.amb(FACTORY, -8).amb(BIRDS, -4)
    return s


def s15():
    s = hut('S15', 'Four seasons', coat='khoac', pile=9, snow=False)
    s.tell('So he went on writing. A year of it. They told each other very small things.', 'MS', on='LANH', cam=PUSH, do=[*viet('LANH', 6.)], sfx=[(.4, PEN, -4)])
    s.shot('MCU', on='LANH', lines=[('LANH', 'Mother, do your legs still hurt?', dict(tone='quiet', wait=.4)), ('MOTHER', 'My legs are fine. It is my back. I sit all day, selling tea.', dict(space='narrator', wait=.5))], do=[*viet('LANH', 2.), ('L1', 'LANH', 'emo', 'HC-MOT-064')])
    s.shot('CU', on='LANH', lines=[('LANH', 'Since when do you sell tea?', dict(wait=.3, tone='quiet')), ('MOTHER', 'Since you left. If I sit with nothing to do, I miss you.', dict(space='narrator', wait=.5))], do=[('L0', 'LANH', 'emo', 'HC-MOT-059'), ('L1+1', 'LANH', 'emo', 'HC-MOT-062')], post=1.)
    s.shot('MCU', on='LANH', lines=[('LANH', 'Mother, it is spring here. The trees do not know there is a war.', dict(tone='quiet', wait=.5)), ('MOTHER', 'Trees are like men. You have to tell them everything twice.', dict(space='narrator', wait=.6))], do=[(0, 'LANH', 'look', (820, 740)), ('L1+1', 'LANH', 'emo', 'HC-MOT-052')], post=.6)
    s.shot('CU', on='LANH', lines=[('MOTHER', 'I saved you a place by the fire. It is only a place. But I look at it.', dict(space='narrator', wait=.6))], do=[(0, 'LANH', 'look', (820, 740)), ('L0+2', 'LANH', 'emo', 'HC-MOT-055')], post=1.6)
    s.tell('Lanh had no family of his own. Every month, he folded his wages into the envelope.', 'MS', on='LANH', do=[(0, 'LANH', 'gesture', 'HC-MOT-035')], post=1.2)
    s.music(HOPE, -2, fade_in=1.5)
    return s.cut('page')


def s16():
    s = porch('S16', 'The man who writes to ghosts')
    s.crowd(THO, 7, 1000, 1800, 872, 905, ['HC-MOT-010', 'HC-MOT-003'], faces=-1, seed=14, s0=.93, s1=1.02, dim=.12, look='LANH', emo='HC-MOT-061')
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.place('Autumn, 1918')
    s.tell("Then an envelope slipped from his bag, in front of everyone. It had Thien's name on it.", 'WS', on='LANH', cam=PULL, do=[(1.5, 'LANH', 'emo', 'HC-MOT-057')], sfx=[(2., PAPER, 0)])
    s.shot('AT', at=(1330, 640, 1.9), lines=[('MAN', 'Thien has been dead more than a year.', dict(wait=.4)), ('MAN', 'Do not give him your letters. Whatever he writes sticks to you.', dict(wait=.4))])
    s.shot('CU', on='LANH', lines=[('LANH', 'I am only keeping his place.', dict(tone='quiet', wait=.8))], do=[(0, 'LANH', 'look', (1200, 640)), (0, 'LANH', 'emo', 'HC-MOT-054')], post=.8)
    s.amb(WIND, 0)
    return s


def s16b():
    s = porch('S161', 'No queue')
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.tell('The next morning, there was no queue.', 'WS', on='LANH', cam=PULL, wait=1.2, do=[(0, 'LANH', 'look', (1300, 700)), (0, 'LANH', 'emo', 'HC-MOT-054')], post=2.)
    s.amb(WIND, 1)
    return s


def s17():
    s = porch('S17', 'The last customer', 'ww2_pho_mua')
    s.who('HORN', HORN, 'thung+640', -1, 'stand', V['HORN'])
    s.vfx('HC-VFX-003', 0, 0, screen=True, z=70)
    s.shot('WS', on=['LANH', 'HORN'], cam=PUSH, dur=4.2, do=[(.5, 'HORN', 'move', 'thung+250', dict(gait='HC-MOT-019')), (1.5, 'LANH', 'look', 'HORN')])
    s.talk(('HORN', 'Write me a letter.', dict(emo='firm', post=.4)), ('LANH', 'Who is it to?', dict(emo='surprised')),
           ('HORN', 'To me. I am sixty years old and I have never had one.', dict(emo='calm', hear='tender', sfx=[('L0e+.3', 'HC-SFX-148', -2)])),
           ('LANH', 'What should it say?', dict(tone='quiet')),
           ('HORN', 'Dear Horn, do not worry. If nobody pays you to play, play anyway.', dict(emo='smile', post=1.8)), wide=None)
    s.amb('HC-SFX-001', 0)
    s.music(BUNK, -4, fade_in=2.)
    return s


def s18():
    s = hut('S18', 'Do not hurry home', coat='khoac', pile=8, hold={'n': 'HC-PRP-002'})
    s.who('HORN', HORN, 'ban-330', 1, 'tired', V['HORN'])
    s.shot('MCU', on='LANH', cam=PUSH, lines=[('MOTHER', 'When the war is over, stay a while and earn a little more. Do not hurry home. The house is in a mess.', dict(space='narrator', wait=1.))],
           do=[(0, 'LANH', 'look', (820, 740)), ('L0+3', 'LANH', 'emo', 'HC-MOT-061')], sfx=[(.2, PAPER, -2)], post=.8)
    s.talk(('LANH', 'What mother tells her son not to come home?', dict(emo='doubt')),
           ('HORN', 'One who is afraid of what he will see.', dict(tone='quiet', emo='worried', wait=.5, post=1.8)), wide=None)
    return s.cut('match')


def s19():
    s = Sc('S19', 'Pay it in person', 'HC-BG-001', 'ww1_van_phong', 'hut', bg_opts=dict(treo=64))
    s.who('HORN', HORN, 'giuong+10', 1, 'sit_floor', V['HORN'], emo='tired', y=812, z=2)
    s.who('LANH', LANH, 'giuong+330', -1, 'kneel', V['LANH'], emo='worried')
    s.place('The influenza winter')
    s.talk(('HORN', 'Listen. A debt made of words has to be paid in person.', dict(tone='quiet', wait=.8)),
           ('HORN', 'Every new letter is only more interest.', dict(tone='quiet', emo='fading_smile')),
           ('LANH', 'Get well first. Then come home with me.', dict(emo='tender')),
           ('HORN', 'If I get well, I am leaving before you. You walk too slowly.', dict(emo='smile', wait=.4)),
           ('HORN', 'Take the horn. It has never been to a happy house.', dict(tone='quiet', emo='tender', wait=.7, hear='tears', post=2.6)), wide='MS', every=9)
    s.amb('HC-SFX-157', -8).amb(WIND, -5)
    return s


def s20():
    s = Sc('S20', 'Eleven o\'clock', 'HC-BG-005', 'ww1_binh_minh', 'yard')
    s.who('JEANNE', JEANNE, 'goong-120', 1, 'stand', V['JEANNE'])
    s.who('LANH', LANH, 'goong+130', -1, 'stand', V['LANH'])
    s.crowd([*THO, 'HC-CHR-012'], 6, 300, 900, 874, 900, ['HC-MOT-001', 'HC-MOT-016'], seed=5, dim=.2, emo='HC-MOT-059')
    s.tell(['On the eleventh of November, at eleven in the morning, the machines stopped.', 'Nobody knew what to do with their hands.'], 'WS', on=['JEANNE', 'LANH'], cam=CRANE_DOWN, sfx=[(.2, 'HC-SFX-017', 2)], post=1.4)
    s.talk(('JEANNE', 'Half a bottle of ink. Write something true with it.', dict(emo='tender')),
           ('LANH', 'Half a bottle is not enough to say sorry.', dict(emo='sad')),
           ('JEANNE', 'Then say it. Talking uses no ink.', dict(emo='smile', post=1.6)), wide=None)
    s.amb(BIRDS, 0)
    return s


def s21():
    s = Sc('S21', 'One question', 'HC-BG-004', 'ww1_van_phong', 'office')
    s.who('CENSOR', CENSOR, 'tu-190', 1, 'stand', V['CENSOR'])
    s.who('LANH', LANH, 'tu+100', -1, 'stand', V['LANH'])
    s.place('Marseille, 1919. Before the ship')
    s.tell('He went to meet the man who had read every word.', 'WS', on=['CENSOR', 'LANH'], cam=PUSH, wait=1.2)
    s.talk(('CENSOR', 'Who were you writing to, all this time?', dict(emo='calm')),
           ('LANH', "My friend's mother.", dict(emo='sad')),
           ('CENSOR', 'And did you never ask yourself who was writing to you?', dict(emo='doubt', wait=.6)),
           ('LANH', 'His mother.', dict(emo='worried')),
           ('CENSOR', 'I am allowed to cross words out. I am not allowed to add any. Have a safe voyage.', dict(emo='tender', wait=.8, hear='doubt', post=1.6)), wide=None, every=9)
    s.amb(CLOCK, 0).amb('HC-SFX-027', 0)
    return s.cut('wave')


def s22():
    s = Sc('S22', 'Practising', 'HC-BG-009', 'ww1_lan_dem', 'outdoor')
    s.who('LANH', LANH_HOME, 'mep-60', 1, 'sit_floor', V['LANH'])
    s.tell('He would be six weeks at sea. Every night, he practised one sentence. He practised it on the horn, as if it were a person.', 'MLS', on='LANH', cam=PUSH)
    s.shot('MCU', on='LANH', lines=[('LANH', 'Mother, I am not your son.', dict(wait=.8)), ('LANH', 'No. That sounds drunk.', dict(wait=.9))], do=[('L0', 'LANH', 'emo', 'HC-MOT-063'), ('L1', 'LANH', 'gesture', 'HC-MOT-037'), ('L1', 'LANH', 'emo', 'HC-MOT-060')])
    s.shot('CU', on='LANH', lines=[('LANH', 'Mother, your son... your son was a good man.', dict(tone='sad', wait=.7))], do=[('L0', 'LANH', 'emo', 'HC-MOT-055'), ('L0e', 'LANH', 'look', (1500, 400))], post=2.2)
    s.amb('HC-SFX-110', -2)
    s.music(FUNERAL, -3, t0='S1', fade_in=2.)
    return s.cut('ripple')


def s22b():
    s = Sc('S221', 'The postman', 'HC-BG-086', 'med_lang_chieu', 'outdoor')
    s.who('POST', POST, 'giua+170', -1, 'stand', V['POST'])
    s.who('LANH', LANH_HOME, 'giua-420', 1, 'stand', V['LANH'])
    s.place('Thai Binh, Vietnam')
    s.shot('WS', on=['LANH', 'POST'], cam=PUSH, dur=4., do=[(.4, 'LANH', 'move', 'giua-110', dict(gait='HC-MOT-018'))])
    s.talk(('LANH', 'I am looking for the mother of a man called Thien.', dict(emo='worried', hear='surprised')),
           ('POST', 'Thien. The one who writes so much.', dict(emo='doubt')),
           ('LANH', 'You carried the letters?', dict(tone='quiet')),
           ('POST', 'Every one. I never carried them to her house.', dict(emo='worried', hear='doubt', wait=.6)),
           ('LANH', 'Then where?', dict(tone='quiet')),
           ('POST', 'Go to the field first. Then have some tea.', dict(emo='tender', wait=.8, post=1.8)), wide='MS', every=9)
    s.amb('HC-SFX-107', -3)
    return s


def s23():
    s = Sc('S23', 'The year of the dragon', 'HC-BG-066', 'med_lang_chieu', 'outdoor')
    s.who('LANH', LANH_HOME, 'giua-520', 1, 'stand', V['LANH'])
    s.shot('WS', on='LANH', cam=SLIDE, dur=6., lines=[('KE', 'The field was across the water, where the graves are.', dict(wait=.8))], do=[(.3, 'LANH', 'move', 'giua-330', dict(gait='HC-MOT-018'))], post=.8)
    s.shot('MCU', on='LANH', lines=[('LANH', 'The third month. The year of the dragon.', dict(tone='quiet', wait=.8)), ('LANH', 'Dragon. Snake. Horse.', dict(tone='quiet', wait=1.))], do=[(0, 'LANH', 'look', (1300, 900)), ('L1', 'LANH', 'emo', 'HC-MOT-059')], post=1.)
    s.shot('CU', on='LANH', cam=PUSH, lines=[('KE', 'She had died in the spring of 1916.', dict(wait=.6)), ('KE', 'Before the first letter.', dict(wait=.9)), ('LANH', 'Then who told me about the moon?', dict(tone='quiet', wait=1.8))], do=[('L0', 'LANH', 'emo', 'HC-MOT-057'), ('L2', 'LANH', 'emo', 'HC-MOT-055')], post=2.6)
    s.amb('HC-SFX-107', -2)
    return s


HOM = 'chong+190'


def stall(id, title, look):
    s = Sc(id, title, 'HC-BG-008', look, 'outdoor')
    s.who('GAM', GAM, 'chong', 1, 'write_knee', V['GAM'], hold=BUT_GOI, z=2)
    return s.prop('HC-PRP-006', 'chong', z=-6).prop('HC-PRP-005', HOM, z=-3)


def s24():
    s = stall('S24', 'The tea stall', 'med_lang_chieu')
    s.who('LANH', LANH_HOME, 'chong+900', -1, 'stand', V['LANH'])
    s.tell('At the edge of the village, under the old tree, a young woman was selling tea, and writing down what people owed her.', 'WS', on=['GAM', 'LANH'], cam=PUSH, do=[*viet('GAM', 7.), (2.5, 'LANH', 'move', 'chong+430', dict(gait='HC-MOT-018'))])
    s.shot('MS', on='GAM', dur=4.2, sfx=[(.4, PEN, 0)])
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S1', t1='S2', giay='thu', tay='gam', cho=.4, size=112, c='#2b2038', speed=8.5, lines=['Tea, two cups.'])
    s.shot('CU', on='LANH', lines=[('KE', 'He knew that handwriting. He had two years of it in his bag.', dict(wait=.4))], do=[(0, 'LANH', 'look', 'GAM'), ('L0+1.2', 'LANH', 'emo', 'HC-MOT-059')], post=1.2)
    s.talk(('GAM', 'What will you drink?', dict(emo='calm', hear='surprised')),
           ('LANH', 'Does your back still hurt?', dict(tone='quiet', wait=1., hear='surprised', post=1.6)),
           ('GAM', 'You are not Thien.', dict(tone='quiet', wait=.6)),
           ('LANH', 'You are not his mother.', dict(tone='quiet', wait=.6, post=1.4)),
           ('GAM', 'Sit down. There is only green tea. No meat.', dict(emo='smile', hear='smile', wait=.5, post=2.)), wide=None, every=9)
    s.amb('HC-SFX-021', -4)
    return s.cut('glow')


def s25():
    s = stall('S25', 'Two hired writers', 'ww1_lan_dem')
    s.who('LANH', LANH_HOME, 'chong+400', -1, 'stand', V['LANH'])
    s.talk(('GAM', 'She paid me a bunch of areca nuts to write three letters. She was already sick. She did not want him to come home to an empty house.', dict(wait=.8, emo='sad', hear='listening')),
           ('GAM', 'Three letters. I wrote rather more than that.', dict(emo='fading_smile', wait=.3)),
           ('LANH', 'When did you know he was dead?', dict(tone='quiet')),
           ('GAM', 'That summer. The village chief brought me a French paper to read aloud. It was his name. And the next morning, there was a letter from him.', dict(tone='quiet', emo='sad', hear='tears')),
           ('GAM', 'So I knew. On your side, there was somebody like me.', dict(tone='quiet', emo='tender', wait=.7, cam=PUSH, post=1.2)),
           ('LANH', 'You knew. Why did you go on writing?', dict(tone='quiet', wait=.6)),
           ('GAM', 'You went on writing.', dict(tone='quiet', wait=.8, post=1.8)), wide='MS', every=20)
    s.shot('CU', on='LANH', over='GAM', lines=[('LANH', '"I like this son better." Did she tell you to say that?', dict(tone='quiet', wait=.5))], do=[(0, 'LANH', 'look', 'GAM'), ('L0', 'LANH', 'emo', 'HC-MOT-062')], post=.6)
    s.shot('CU', on='GAM', cam=PUSH, lines=[('GAM', 'No. Nobody told me to say that.', dict(tone='quiet', wait=1.4))], do=[(0, 'GAM', 'look', (820, 850)), ('L0', 'GAM', 'look', 'LANH'), ('L0e', 'GAM', 'emo', 'HC-MOT-052')], post=3.)
    s.amb('HC-SFX-021', -6)
    s.music(LULLABY, -4, fade_in=3.)
    return s.cut('ink')


def s26():
    s = stall('S26', 'The last letter', 'ww1_binh_minh')
    s.who('LANH', LANH_HOME, 'chong+400', -1, 'stand', V['LANH'])
    s.who('BOY', 'HC-CHR-109', 'chong+1250', -1, 'stand', V['BOY'], hold={'n': PHONG}, hidden=True)
    s.talk(('GAM', 'One more, for him. What shall we say?', dict(emo='tender', wait=.8)),
           ('LANH', 'Say that his mother saw the word he wrote. Say it is standing up straight.', dict(tone='quiet', emo='smile', hear='tears', wait=.4, post=1.8)), wide='MS')
    s.shot('WS', on=['GAM', 'LANH'], do=[(0, 'BOY', 'show'), (0, 'BOY', 'move', 'chong+640', dict(gait='HC-MOT-022')), (1.2, 'GAM', 'look', 'BOY'), (1.2, 'LANH', 'face', 1), (1.2, 'LANH', 'look', 'BOY')], lines=[('BOY', 'Miss Gam! My granny needs a letter written!', dict(wait=1.2))], post=.4)
    s.shot('MCU', on='GAM', lines=[('GAM', 'Ask him. His writing is better than mine. One penny a letter.', dict(wait=.3))], do=[(0, 'GAM', 'look', 'BOY'), ('L0', 'GAM', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('MCU', on='LANH', lines=[('LANH', 'And crying is free now.', dict(wait=.6))], do=[(0, 'LANH', 'look', 'BOY'), ('L0', 'LANH', 'emo', 'HC-MOT-052')], post=1.4)
    s.tell(['Two hired writers, at two ends of the sea. Neither one knew the face of the other.', 'But every letter had somebody to read it.'], 'WS', on=['GAM', 'LANH'], cam=CRANE_UP, wait=.8, post=6.5)
    s.text('THE END', 'E-5', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-4.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(BIRDS, 0)
    return s


def film():
    return make('WW1-01', 'The Hired Letter Writer', [f() for f in (s1, s2, s2b, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s16b, s17, s18, s19, s20, s21, s22, s22b, s23, s24, s25, s26)],
                voices={'MOTHER': V['MOTHER'], 'MAN': V['MAN']}, score=[dict(id=HOMEWARD, t0='S26', t1='S26e', gain=2, fade_in=2., fade_out=3.)],
                chapters=[('The queue', 'S1'), ('Meat three times a day', 'S2'), ('The night shift', 'S8'), ('A dead man writes home', 'S10'), ('You write differently now', 'S13'), ('The man who writes to ghosts', 'S16'),
                          ('The war ends', 'S20'), ('The voyage home', 'S22'), ('The tea stall', 'S24'), ('The last letter', 'S26')])


THUMB = dict(scene='S13', at=9., text='HE WROTE FOR|A DEAD MAN', side='left', zoom=1.0, dx=250, dy=0)
SEO = dict(
    title='He Wrote Letters for a Dead Man. Then His Mother Answered.',
    alt_titles=['The Hired Letter Writer | A WW1 Story Nobody Tells', 'A Dead Soldier Kept Writing Home. This Is Why.'],
    description="""In 1917, a young Vietnamese worker in a French gunpowder factory writes letters home for men who cannot write. When his best friend dies on a shift that should have been his, he has to choose: tell the mother, or keep writing.

He keeps writing. And she keeps answering. But something in her letters is not quite right.

The Hired Letter Writer is an animated short film about the nearly 49,000 Vietnamese workers who served in France during the First World War, the letters that crossed the sea, the censor who read every one of them, and two strangers who told the same lie for the same reason.

A quiet war story without a battlefield. Watch to the end: the last scenes change everything that came before.

New animated history stories on this channel. Subscribe if you like war stories about ordinary people.""",
    keywords=['ww1 story', 'world war 1 animation', 'animated short film', 'stickman animation', 'sad war story', 'untold history', 'vietnamese workers in france', 'letters from the front', 'emotional short film', 'historical short film',
              'war letters', 'plot twist story', 'first world war', 'animated history', 'stick figure film'],
    hashtags=['#WW1', '#AnimatedShortFilm', '#History', '#Stickman'],
    playlist='Stickman Historical Cinema: World War I',
    pinned_comment='If you were Lanh, would you have told her the truth in the first letter? Tell me why.')
