"""The Echo Beyond the Reef. English film from historical/films/WW1-06.film.txt."""
import math

from ..kit import PULL, PUSH, SLIDE, Sc, film as make

TASI, SINA, LOSA, TOMA, CHIEF, MOTHER, OFFICER, CLERK = (f'HC-CHR-{n:03d}' for n in (98, 99, 100, 62, 60, 64, 136, 157))
V = dict(TASI='EN-02', SINA='EN-17', LOSA='EN-28', ECHO='EN-28', TOMA='EN-04', CHIEF='EN-14', MOTHER='EN-26', OFFICER='EN-08', GROWN='EN-18', CHILD='EN-30', P1='EN-12', P2='EN-21')
FOLK = ['HC-CHR-141', 'HC-CHR-023', 'HC-CHR-089', 'HC-CHR-120']
CANOE, RAFT, SLIP, LAMP, BIRDS = 'HC-PRP-079', 'HC-PRP-080', 'HC-PRP-017', 'HC-PRP-157', 'HC-PRP-133'
REEF, WAVES, GULLS, CICADA, CONCH, BABY, COUGH, NIGHT, CLOTH, PEN, CROWD, HEART, SHIP = (f'HC-SFX-{n:03d}' for n in (82, 110, 111, 108, 175, 153, 157, 21, 40, 4, 31, 60, 167))
LULLABY, SPARE, HOPE, LOW, SAD = 'HC-MUS-041', 'HC-MUS-080', 'HC-MUS-005', 'HC-MUS-019', 'HC-MUS-020'
CROSS, ROW, COUGHS, COVER, RAISE = 'HC-MOT-135', 'HC-MOT-097', 'HC-MOT-044', 'HC-MOT-042', 'HC-MOT-030'
WATER = 'HC-CAM-029'
Q, S = dict(tone='quiet'), dict(tone='sad')


def kind(s, key, k):
    s.d['shots'][0]['do'].append((-1., key, 'set', {'kieu': str(k)}, dict(fade=.01)))


def reef(id, title, moon=.5, sky='dem', look='cq_dem_vay', pair=True, toma=True, sina=True, mist=False, lamps=0, tasi=ROW):
    """Outside the reef. pair: the two canoes of the place itself, Tasi and Toma on the left, Sina on the right."""
    s = Sc(id, title, 'HC-BG-076', look, 'outdoor', bg_opts=dict(troi=sky, tuan=moon, suong=mist, thuyen=2 if pair else 0, den=lamps, cach=360))
    if pair:
        s.who('TASI', TASI, 680, 1, tasi, V['TASI'])
        if toma:
            s.who('TOMA', TOMA, 470, 1, CROSS, V['TOMA'])
        if sina:
            s.who('SINA', SINA, 'phai', -1, CROSS, V['SINA'])
    return s


def canoe(s, x, y=905, size=1.9, co=1, z=0, key=None, chr=None, face=-1, vox=None, base=CROSS, up=34, **t):
    """A loose canoe with a person sitting inside it."""
    s.prop(CANOE, x, y, z=z - 4, scale=size, co=co, nuoc=1., cheo=False, lop='sau', **t)
    if key:
        s.who(key, chr, x, face, base, vox, y=y - up, z=z)
    s.prop(CANOE, x, y, z=z + 4, scale=size, co=co, nuoc=1., cheo=False, lop='truoc', **t)


def rope(s, x0, y0, x1, y1, sag, z=-6, **t):
    n = int(abs(x1 - x0) / 17)
    p = [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n + sag * 4 * (k / n) * (1 - k / n)) for k in range(n + 1)]
    for (a, b), (c, d) in zip(p, p[1:]):
        s.prop(SLIP, (a + c) / 2, (b + d) / 2, z=z, scale=.17, rot=math.degrees(math.atan2(d - b, c - a)), khia=0, goc=0, **t)


def fale(id, title, time='sang', look='cq_ngay_gio', food=False, lamp=None):
    return Sc(id, title, 'HC-BG-077', look, 'outdoor', bg_opts=dict(gio=time, com=food, den=lamp))


def beach(id, title, look='cq_ngay_gio'):
    return Sc(id, title, 'HC-BG-080', look, 'outdoor', bg_opts=dict(suong=0, coc=False, gio_cat=.3))


def s1():
    s = reef('S1', 'Two canoes', moon=.3, toma=False)
    s.tell(['In 1918, on an island in the South Pacific, a young man sat in a canoe in the dark.', 'His job was to stop every boat that tried to land.'], 'WS', cam=PUSH, wait=.4)
    s.shot('CU', on='TASI', lines=[('KE', 'The first boat he had to stop was his own sister\'s.', dict(wait=.3))], do=[(0, 'TASI', 'look', 'SINA')], post=.5)
    s.shot('MCU', on='SINA', lines=[('KE', 'She came back every night for ten nights. And she never once asked him to let her in.', dict(wait=.3))], post=.9)
    s.shot('WS', dur=6.2, cam=PULL)
    s.card('THE ECHO BEYOND THE REEF', 'Samoa, November 1918', 'S3+.3', 'S3+5.8')
    kind(s, 'SINA', 1)
    s.amb(REEF, -4)
    s.music(LULLABY, -4, t0='S2', fade_in=1.5)
    return s


def s2():
    s = Sc('S2', 'The ship', 'HC-BG-009', 'ww1_ben_cang', 'yard', bg_opts=dict(khoi=True, cau=True, hoi_huong=False))
    s.crowd(['HC-CHR-152', 'HC-CHR-009', 'HC-CHR-129', 'HC-CHR-012'], 8, 760, 1700, 885, 899, ['HC-MOT-017', 'HC-MOT-018', 'HC-MOT-020'], faces=-1, seed=4, s0=.9, s1=1., dim=.2)
    s.shot('WS', cam=PUSH, lines=[('KE', 'Two weeks earlier, a steamship from New Zealand docked at Apia, in Western Samoa.', dict(wait=.6, say='Two weeks earlier, a steamship from New Zealand docked at Ah-pee-ah, in Western Samoa.')),
                                  ('KE', 'Some of the passengers were coughing. Nobody stopped them.', dict(wait=.5))])
    s.shot('AT', at=(1180, 720, 1.7), lines=[('KE', 'It was the flu that was travelling around the world that year.', dict(wait=.4)),
                                                 ('KE', 'In Western Samoa it killed about one person in five.', dict(wait=.5, tone='sad'))], post=1.4)
    s.amb(WAVES, -8).amb(COUGH, -9, t0='S0+7')
    s.music(LOW, -5, fade_in=1.)
    s.cut('mist')
    return s


def s3():
    s = Sc('S3', 'Paper and canoes', 'HC-BG-004', 'ww1_van_phong', 'office')
    s.who('OFFICER', OFFICER, 900, 1, 'HC-MOT-005', V['OFFICER'], y=805)
    s.who('CHIEF', CHIEF, 1520, -1, 'stand', V['CHIEF'])
    s.tell('Sixty miles to the east was American Samoa. The same language. The same families. Another government.', 'WS', cam=PUSH, wait=.3)
    s.talk(('OFFICER', 'The governor has closed the harbor. No ship may land. It is an order.', dict(emo='firm', wait=.3)),
           ('CHIEF', 'And the beaches?', dict(emo='calm', wait=.4)),
           ('OFFICER', 'I have one harbor, one small ship and forty tired sailors.', dict(emo='tired', wait=.4)),
           ('CHIEF', 'You have paper. We have canoes. Tonight we will use both.', dict(emo='firm', wait=.5, post=.8)), wide=None, every=9)
    s.amb('HC-SFX-172', -10).amb(PEN, -9, t0=0, t1=5)
    return s


def s4():
    s = fale('S4', 'Lights out', 'chieu', 'med_lang_chieu')
    s.who('CHIEF', CHIEF, 1180, -1, 'stand', V['CHIEF'])
    s.who('TOMA', TOMA, 760, 1, CROSS, V['TOMA'])
    s.who('TASI', TASI, 560, 1, CROSS, V['TASI'])
    s.who('MOTHER', MOTHER, 1500, 1, CROSS, V['MOTHER'])
    s.shot('WS', cam=PUSH, lines=[('KE', 'On the island of Tutuila the villages put out their lamps early, so that nobody at sea could steer by them.', dict(wait=.6, say='On the island of Too-too-ee-la the villages put out their lamps early, so that nobody at sea could steer by them.'))])
    s.talk(('CHIEF', 'From tonight, nobody lands. Not strangers. Not friends. Not family.', dict(emo='firm', wait=.3)),
           ('TOMA', 'And if it is your family, sir?', dict(emo='doubt', wait=.4)),
           ('CHIEF', 'Then I will cry. And then nobody lands.', dict(emo='sad', wait=.7, post=.9)), wide=None, every=9, group=['CHIEF', 'TOMA'])
    s.shot('MCU', on='MOTHER', lines=[('KE', 'Tasi\'s mother sat with her back to the meeting and her face to the sea. She had a daughter on the other island.', dict(wait=.4))], do=[(0, 'MOTHER', 'emo', 'HC-MOT-056')], post=.8)
    s.amb(WAVES, -7).amb(CONCH, -6, t0=.5, t1=7)
    return s


def s5():
    s = reef('S5', 'The first night', moon=.3)
    s.shot('MS', on=['TASI', 'TOMA'], cam=WATER, lines=[('TOMA', 'How do I know which canoes are ours?', dict(tone='quiet', wait=.8))], do=[(0, 'TOMA', 'look', 'TASI')])
    s.talk(('TASI', 'Ours point out to sea.', dict(tone='quiet', emo='calm', wait=.3)),
           ('TOMA', 'That one points out to sea.', dict(tone='quiet', emo='doubt', act='look_up', wait=.6)),
           ('TASI', 'That one is not ours.', dict(tone='quiet', emo='worried', wait=.6, post=.4)), wide=None, every=9, group=['TASI', 'TOMA'])
    s.shot('MCU', on='SINA', dur=2.6)
    kind(s, 'SINA', 1)
    s.place('First night')
    s.amb(REEF, -4)
    s.cut('wave')
    return s


def s6():
    s = reef('S6', 'I am sitting', moon=.3)
    s.shot('CU', on='TASI', lines=[('TASI', 'Go back! You can\'t come in here!', dict(wait=.3))], do=[('L0', 'TASI', 'emo', 'HC-MOT-061'), (0, 'TASI', 'base', CROSS), ('L0', 'TASI', 'gesture', RAISE)])
    s.shot('MCU', on='SINA', lines=[('SINA', 'I am not coming in. I am sitting.', dict(wait=.8))])
    s.shot('MCU', on='TASI', lines=[('TASI', 'Sina?', dict(tone='quiet', wait=.7))], do=[('L0-.3', 'TASI', 'emo', 'HC-MOT-059')], post=.5)
    s.shot('CU', on='SINA', lines=[('SINA', 'Hello, little brother. Did you grow, or did that canoe shrink?', dict(wait=.5))], do=[(0, 'SINA', 'emo', 'HC-MOT-052')], post=.8)
    s.shot('WS', lines=[('KE', 'She was seven years older than he was. She had married a man on the other island, and Tasi had not seen her since the spring.', dict(wait=.3))], cam=PUSH)
    s.d['shots'][0]['do'] += [(-1., 'SINA', 'set', {'kieu': '1'}, dict(fade=.01))]
    s.d['shots'][3]['do'] += [(-.05, 'SINA', 'set', {'kieu': '0'}, dict(fade=.01))]
    s.amb(REEF, -5)
    return s


def s7():
    s = reef('S7', 'Sixty yards', moon=.32)
    s.shot('MS', on=['TASI', 'TOMA'], lines=[('KE', 'He was already paddling before he knew it.', dict(wait=.5))], do=[(0, 'TASI', 'emo', 'HC-MOT-055')])
    s.shot('MCU', on='SINA', lines=[('SINA', 'Stop! That is close enough.', dict(wait=.2))], do=[('L0', 'SINA', 'gesture', RAISE), ('L0', 'SINA', 'emo', 'HC-MOT-063')], post=.4)
    s.talk(('SINA', 'If you can hear me, you are close enough.', dict(emo='tender', tone='quiet', wait=.5)),
           ('TASI', 'How is it over there?', dict(emo='worried', wait=.6)),
           ('SINA', 'Quiet. You don\'t want to hear that kind of quiet.', dict(emo='sad', tone='quiet', wait=.8, post=1.3)), wide=None, every=9, over=False, group=['SINA', 'TASI'])
    s.shot('WS', lines=[('KE', 'So they stayed like that, with sixty yards of black water between them. He had not chosen the distance. She had.', dict(wait=.4))], cam=PULL, post=.8)
    s.amb(REEF, -5)
    return s


def s8():
    s = reef('S8', 'The lullaby', moon=.34)
    s.shot('WS', cam=WATER, lines=[('KE', 'Around midnight she began to sing. It was the song their mother used to sing to them.', dict(wait=.6))])
    s.shot('CU', on='SINA', lines=[('SINA', 'Sleep, little wave. The shore is still there.', dict(tone='quiet', wait=1.)), ('ECHO', 'Still there.', dict(tone='quiet', gain=-8, wait=.5))], do=[(0, 'SINA', 'emo', 'HC-MOT-062')], post=.4)
    s.shot('MS', on=['TASI', 'TOMA'], lines=[('SINA', 'Sleep, little wave. The shore goes nowhere.', dict(tone='quiet', gain=-4, wait=.5)), ('ECHO', 'Goes nowhere.', dict(tone='quiet', gain=-9, wait=.5))],
           do=[(0, 'TASI', 'base', CROSS), ('L1', 'TOMA', 'gesture', 'HC-MOT-036'), ('L1', 'TOMA', 'emo', 'HC-MOT-059')], post=.5)
    s.talk(('TOMA', 'Somebody is singing with her.', dict(tone='quiet', emo='afraid', wait=.3)),
           ('TASI', 'That\'s the cliff. It has always had an echo.', dict(tone='quiet', emo='calm', wait=.5)),
           ('TOMA', 'It sounds a bit late, for an echo.', dict(tone='quiet', emo='doubt', wait=.4, post=.9)), wide=None, every=9, group=['TASI', 'TOMA'])
    s.amb(REEF, -3)
    s.music(LULLABY, -5, t0='S0+3', fade_in=2., fade_out=3.)
    return s


def s9():
    s = fale('S9', 'Breakfast', 'sang', 'cq_som_mai', food=True)
    s.who('MOTHER', MOTHER, 1130, -1, CROSS, V['MOTHER'])
    s.who('TASI', TASI, 790, 1, CROSS, V['TASI'])
    s.tell('In the morning his mother broke a breadfruit into three pieces. Then she looked at them, and pushed two of the pieces back together.', 'WS', cam=PUSH, wait=.6)
    s.talk(('MOTHER', 'The wind was singing last night.', dict(emo='calm', wait=.4)),
           ('TASI', 'I didn\'t hear anything.', dict(emo='worried', act='shake_head', wait=.5)),
           ('MOTHER', 'It was singing your sister\'s song.', dict(emo='tender', wait=.4)),
           ('TASI', 'It was the cliff, Mother.', dict(emo='sad', wait=.5)),
           ('MOTHER', 'I made up that song myself. I never taught it to a cliff.', dict(emo='firm', wait=.6, post=1.)), wide=None, every=9)
    s.amb(WAVES, -7).amb('HC-SFX-101', -9)
    s.cut('lights')
    return s


def s10():
    s = fale('S10', 'The west side', 'sang', 'cq_ngay_gio')
    s.who('CHIEF', CHIEF, 1210, -1, CROSS, V['CHIEF'])
    s.who('TASI', TASI, 900, 1, 'kneel', V['TASI'])
    s.shot('WS', lines=[('TASI', 'Please send someone else to the west side.', dict(wait=.8))], cam=PUSH)
    s.talk(('CHIEF', 'What is out there, that you are afraid to guard?', dict(emo='calm', wait=.5)),
           ('TASI', 'My sister.', dict(emo='sad', tone='quiet', wait=.9, post=1.2)),
           ('CHIEF', 'Then you will go tonight as well.', dict(emo='sad', wait=.6)),
           ('TASI', 'Sir, I might let her in.', dict(emo='tears', wait=.4)),
           ('CHIEF', 'You might. But you are the only man here who knows exactly what he is keeping out. That makes a careful guard, or a terrible one.', dict(emo='firm', wait=.5, post=.8, frame='MCU')), wide=None, every=9)
    s.amb(CICADA, -8).amb(WAVES, -11)
    return s


def s11():
    s = reef('S11', 'Two portions', moon=.4)
    s.prop(RAFT, 936, 915, z=30, scale=.72, t0='S0', t1='S2', day_=False)
    s.place('Second night')
    s.shot('WS', lines=[('KE', 'The next night he brought a small raft with coconuts and bread, gave it a push and moved away.', dict(wait=.7)), ('KE', 'She waited until he was far enough. Only then did she reach for it.', dict(wait=.4))], do=[(0, 'TASI', 'base', 'HC-MOT-098')])
    s.shot('AT', at=(960, 800, 2.1), dur=2.4)
    s.talk(('SINA', 'Thank you. Next time, send me two portions.', dict(emo='smile', wait=.4)),
           ('TASI', 'Two? You are alone in that boat.', dict(emo='doubt', wait=.4)),
           ('SINA', 'I am a married woman. I am always hungry for two.', dict(emo='smile', tone='laugh', wait=.4)),
           ('TASI', 'Where is he, then? Your husband?', dict(emo='calm', wait=.5)),
           ('SINA', 'Send two portions, Tasi.', dict(emo='fading_smile', tone='quiet', wait=.9, post=1.1)), wide=None, every=9, over=False, group=['SINA', 'TASI'])
    s.amb(REEF, -5)
    s.cut('wave')
    return s


def s12():
    s = Sc('S12', 'The big canoe', 'HC-BG-076', 'cq_dem_vay', 'outdoor', bg_opts=dict(tuan=.48, thuyen=0))
    canoe(s, 1130, 800, 1.3, co=3, z=-20)
    for i, c in enumerate(FOLK + ['HC-CHR-062']):
        s.who(f'B{i}', c, 930 + 104 * i, -1, CROSS, None, y=779, z=-20 + .1 * i, scale=.9)
    s.prop(LAMP, 895, 742, z=-15, scale=.8)
    canoe(s, 500, 905, 1.6, z=0, key='SINA', chr=SINA, face=1, vox=V['SINA'])
    s.place('Third night')
    s.shot('WS', lines=[('KE', 'On the third night a big canoe came out of the west, with a lantern and a whole family in it.', dict(wait=.6))], cam=PUSH)
    s.shot('MS', on='SINA', lines=[('KE', 'Before Tasi could shout, his sister had put her own boat in front of them.', dict(wait=.3))], dx=120, do=[('L0', 'SINA', 'gesture', RAISE)])
    s.shot('AT', at=(1140, 720, 1.75), lines=[('TOMA', 'What is she saying to them?', dict(tone='quiet', wait=.9)), ('TASI', 'I can\'t hear it from here.', dict(tone='quiet', wait=.5))], post=1.2)
    s.shot('WS', lines=[('KE', 'She spoke for a long time. She never raised her voice.', dict(wait=.5)), ('KE', 'Then the big canoe slowly turned around, and the lantern went back into the dark.', dict(wait=.8))], cam=PULL, post=.6,
           do=[('L1e', f'B{i}', 'face', 1) for i in range(5)] + [('L1', f'B{i}', 'emo', 'HC-MOT-054') for i in range(5)])
    s.amb(WAVES, -7).amb(BABY, -9, t0='S0+3')
    s.music(SAD, -4, t0='S1', fade_in=2.)
    return s


def s13():
    s = reef('S13', 'The names', moon=.48)
    s.talk(('TOMA', 'Why did they listen to her? Nobody ever listens to me.', dict(tone='quiet', emo='doubt', wait=.3, to='TASI')),
           ('TASI', 'Sina! What did you tell them?', dict(emo='worried', wait=.4, to='SINA')),
           ('SINA', 'I didn\'t send them away. I only read them a list.', dict(emo='tired', wait=.7)),
           ('TASI', 'What list?', dict(emo='doubt', wait=.3)),
           ('SINA', 'The people in my village who are gone. They turned around at the twelfth name.', dict(emo='sad', tone='quiet', wait=.8, post=.9)),
           ('TASI', 'Is your husband on it?', dict(emo='afraid', tone='quiet', wait=.8)),
           ('SINA', 'He is the first name.', dict(emo='sad', tone='quiet', wait=1.1, post=2.2, frame='CU')), wide=None, every=9, over=False, group=['SINA', 'TASI', 'TOMA'])
    s.shot('WS', dur=3.2, cam=PULL)
    s.amb(REEF, -7)
    return s


def s14():
    s = reef('S14', 'The wind turns', moon=.55)
    s.place('Fourth night')
    s.shot('MS', on=['TASI', 'TOMA'], lines=[('TOMA', 'The wind has changed. It\'s blowing from her to us.', dict(tone='quiet', wait=.9))], do=[('L0e', 'TASI', 'look', 'TOMA'), (0, 'TASI', 'base', CROSS), ('L0', 'TOMA', 'emo', 'HC-MOT-057')])
    s.shot('MS', on=['TASI', 'TOMA'], lines=[('KE', 'They both covered their mouths. Then they looked at each other, and were both ashamed.', dict(wait=.8))],
           do=[('L0+.9', 'TASI', 'gesture', COVER), ('L0+.6', 'TOMA', 'gesture', COVER), ('L0e-1', 'TASI', 'emo', 'HC-MOT-054'), ('L0e-1', 'TOMA', 'emo', 'HC-MOT-054')], post=.4)
    s.talk(('TOMA', 'We should tell the others. That is a sick boat, Tasi. They could chase it off.', dict(tone='quiet', emo='afraid', wait=.4)),
           ('TASI', 'Maybe we should.', dict(tone='quiet', emo='sad', wait=.9, post=.6)), wide=None, every=9, group=['TASI', 'TOMA'])
    s.shot('MCU', on='SINA', lines=[('KE', 'Across the water, Sina had pulled up her anchor. She was moving her canoe to the other side, so that the wind blew from them to her.', dict(wait=.5))], do=[(0, 'SINA', 'base', ROW), (0, 'SINA', 'emo', 'HC-MOT-058')], post=.5)
    s.shot('CU', on='TOMA', lines=[('TOMA', 'I won\'t tell anybody.', dict(tone='quiet', wait=.6))], do=[(0, 'TOMA', 'emo', 'HC-MOT-054'), (0, 'TOMA', 'look', 'SINA')], post=.9)
    s.amb(REEF, -7).amb(CLOTH, -8, t0='S1', t1='S2')
    s.cut('mist')
    return s


def s15():
    s = Sc('S15', 'Two voices', 'HC-BG-052', 'cq_dem_vay', 'outdoor', bg_opts=dict(troi='dem', lua=0, thuyen=False))
    s.who('MOTHER', MOTHER, 1010, 1, 'stand', V['MOTHER'])
    s.who('CHIEF', CHIEF, 700, 1, 'stand', V['CHIEF'])
    s.place('Fifth night')
    s.tell('On the fifth night his mother walked down to the landing. She did not call any names. She just sang the first line, and waited.', 'WS', cam=PUSH, wait=.5)
    s.shot('MCU', on='MOTHER', lines=[('MOTHER', 'Sleep, little wave. The shore is still there.', dict(tone='quiet', wait=.4)), ('SINA', 'Sleep, little wave. The shore goes nowhere.', dict(tone='quiet', gain=-8, wait=1.3)), ('ECHO', 'Goes nowhere.', dict(tone='quiet', gain=-11, wait=.6))],
           do=[(0, 'MOTHER', 'emo', 'HC-MOT-062'), ('L1', 'MOTHER', 'emo', 'HC-MOT-055'), ('L2', 'MOTHER', 'emo', 'HC-MOT-059')], post=.9)
    s.talk(('MOTHER', 'Two voices.', dict(tone='quiet', emo='surprised', wait=.3)),
           ('CHIEF', 'It is only the echo.', dict(tone='quiet', emo='calm', wait=.5)),
           ('MOTHER', 'I gave birth to one of those voices. So who gave birth to the other?', dict(tone='quiet', emo='firm', wait=.6, post=1.3)), wide=None, every=9)
    s.amb(WAVES, -6)
    s.music(LULLABY, -6, t0='S1', fade_in=1.5, fade_out=3.)
    return s


def s16():
    s = Sc('S16', 'The cliff in daylight', 'HC-BG-076', 'ww1_binh_minh', 'outdoor', bg_opts=dict(troi='rang', thuyen=1, cach=360))
    s.who('TASI', TASI, 680, -1, CROSS, V['TASI']).who('TOMA', TOMA, 440, 1, CROSS, V['TOMA'])
    s.shot('WS', cam=PUSH, lines=[('KE', 'At sunrise Tasi paddled over to the cliff.', dict(wait=.4)), ('TASI', 'The shore is still there!', dict(wait=.8))], do=[('L1', 'TASI', 'gesture', 'HC-MOT-036')], post=2.)
    s.shot('MCU', on='TASI', lines=[('TASI', 'The shore goes nowhere!', dict(wait=.2))], do=[(0, 'TASI', 'look', (500, 380)), ('L0e', 'TASI', 'emo', 'HC-MOT-064')], post=2.4)
    s.talk(('TOMA', 'Nothing.', dict(emo='doubt', wait=.2)),
           ('TASI', 'No. Nothing.', dict(emo='worried', tone='quiet', wait=.7, post=.6)),
           ('TOMA', 'Maybe it only works at night?', dict(emo='worried', wait=.4, post=1.)), wide=None, every=9)
    s.amb(WAVES, -9).amb(GULLS, -7)
    s.cut('lights')
    return s


def s17():
    s = reef('S17', 'What kind of net', moon=.65, toma=False, tasi=CROSS)
    rope(s, 1610, 862, 1960, 830, 26, z=-3)
    s.place('Sixth night')
    s.talk(('TASI', 'I went to the cliff today.', dict(emo='calm', wait=.5)),
           ('SINA', 'Did you? How is the cliff?', dict(emo='smile', wait=.4)),
           ('TASI', 'It has no echo.', dict(emo='firm', wait=.6, post=.9)), wide=None, every=9, over=False)
    s.shot('AT', at=(1560, 760, 1.9), lines=[('KE', 'That was when he saw the rope. It was tied to the back of her canoe, and it ran away into the dark.', dict(wait=.5))], cam=SLIDE, post=.5)
    s.talk(('TASI', 'What is that behind you?', dict(emo='doubt', wait=.3)),
           ('SINA', 'A net.', dict(emo='worried', wait=.7)),
           ('TASI', 'What kind of net sings?', dict(emo='worried', wait=.6, post=.6)),
           ('SINA', 'Stay where you are. Tasi. For me. Stay exactly where you are.', dict(emo='afraid', tone='quiet', wait=.4, post=1.3)), wide=None, every=9, over=False)
    s.amb(REEF, -7).amb(HEART, -9, t0='S3')
    return s


def s18():
    s = Sc('S18', 'The other end of the rope', 'HC-BG-076', 'cq_dem_vay', 'outdoor', bg_opts=dict(tuan=.65, thuyen=0))
    canoe(s, 420, 905, 1.9, key='SINA', chr=SINA, face=1, vox=V['SINA'])
    canoe(s, 1500, 870, 1.35, z=-1, up=48, key='LOSA', chr=LOSA, face=-1, vox=V['LOSA'])
    rope(s, 690, 850, 1330, 828, 60)
    s.shot('AT', at=(760, 800, 1.7), cam='HC-CAM-051', lines=[('KE', 'The rope was sixty yards long.', dict(wait=.7))], post=1.2)
    s.shot('MCU', on='LOSA', lines=[('KE', 'At the other end was a second canoe. A very small one.', dict(wait=.5))], do=[(0, 'LOSA', 'emo', 'HC-MOT-064')], post=.9)
    s.shot('WS', lines=[('KE', 'This was Losa. She was eight years old. She had not been allowed near her mother for more than a week.', dict(wait=.3))], cam=PUSH, post=.4)
    s.talk(('LOSA', 'Mama, how many songs tonight?', dict(emo='calm', wait=.4)),
           ('SINA', 'Three. Do you feel hot?', dict(emo='tender', wait=.4)),
           ('LOSA', 'No. Do you feel hot?', dict(emo='worried', wait=.5)),
           ('SINA', 'A little. I am sitting closer to the moon.', dict(emo='smile', tone='quiet', wait=.8, post=1.6)), wide=None, every=9, over=False)
    s.amb(REEF, -6)
    s.music(LULLABY, -6, t0='S1', fade_in=2., fade_out=3.)
    s.cut('ripple')
    return s


def s19():
    s = fale('S19', 'Counting sticks', 'dem', 'ww1_lan_dem', lamp=True)
    s.who('CHIEF', CHIEF, 960, 1, CROSS, V['CHIEF'])
    s.who('MOTHER', MOTHER, 1400, -1, CROSS, V['MOTHER'])
    s.who('P1', 'HC-CHR-141', 690, 1, CROSS, V['P1'])
    s.who('P2', 'HC-CHR-023', 1180, -1, CROSS, V['P2'])
    s.crowd(['HC-CHR-089', 'HC-CHR-120', 'HC-CHR-062'], 5, 400, 1560, 868, 876, [CROSS], faces=[1, -1], seed=8, s0=.85, s1=.9, dim=.35)
    s.place('Seventh night')
    s.tell('A secret does not last long on an island. By the seventh night the whole village knew there was a boat out there.', 'WS', cam=PUSH, wait=.3)
    s.talk(('P1', 'If one canoe comes in, ten canoes come in!', dict(emo='angry', wait=.2, to='CHIEF')),
           ('P2', 'It is Sina. She used to carry my babies.', dict(emo='sad', wait=.4, to='CHIEF')),
           ('CHIEF', 'The rule is ten days without any sickness. Then they may land. But who has been counting?', dict(emo='firm', wait=.5, to='P2')),
           ('MOTHER', 'She has.', dict(emo='calm', wait=.7, post=.5, to='CHIEF')),
           ('MOTHER', 'She sings one more verse every night. Last night it was seven.', dict(emo='tender', wait=.3, post=1.1, frame='CU', to='CHIEF')), wide=None, every=9, group=['CHIEF', 'P1', 'P2', 'MOTHER'], over=False)
    s.amb(NIGHT, -9).amb(CROWD, -12, t1=8)
    return s


def s20():
    s = reef('S20', 'A small cough', moon=.75, toma=False, tasi=CROSS)
    s.place('Eighth night')
    s.shot('MCU', on='SINA', lines=[('SINA', 'Sleep, little wave. The shore is...', dict(tone='quiet', wait=.6))], do=[(0, 'SINA', 'emo', 'HC-MOT-058'), ('L0e', 'SINA', 'gesture', COUGHS)], sfx=[('L0e+.1', 'HC-SFX-008', -3, .2)], post=2.4)
    s.shot('CU', on='TASI', lines=[('KE', 'It was only a small cough. They both heard it, and they both pretended that they had not.', dict(wait=.4)), ('ECHO', 'The shore is still there.', dict(tone='quiet', gain=-10, wait=1.))], do=[(0, 'TASI', 'emo', 'HC-MOT-057')], post=.9)
    s.talk(('TASI', 'Come in. Both of you. I will build you a hut, far away from everybody.', dict(emo='tears', wait=.3)),
           ('SINA', 'And the next boat will see that I got in. How many huts can you build?', dict(emo='tired', wait=.6)),
           ('TASI', 'You are my sister!', dict(emo='angry', wait=.4)),
           ('SINA', 'Yes. And over there I am everybody\'s sister.', dict(emo='tender', tone='quiet', wait=.8, post=1.8)), wide=None, every=9, over=False)
    s.amb(REEF, -9)
    s.cut('wave')
    return s


def s21():
    s = Sc('S21', 'The other way round', 'HC-BG-076', 'cq_dem_vay', 'outdoor', bg_opts=dict(tuan=.8, thuyen=0))
    canoe(s, 1010, 905, 1.9, key='SINA', chr=SINA, face=-1, vox=V['SINA'])
    canoe(s, 1680, 865, 1.2, z=-1, up=48, key='LOSA', chr=LOSA, face=-1, vox=V['LOSA'])
    canoe(s, 300, 905, 1.9, z=1, key='TASI', chr=TASI, face=1, vox=V['TASI'])
    rope(s, 1280, 850, 1530, 830, 30)
    s.place('Ninth night')
    s.tell('On the ninth night there was no song. They waited, one canoe on each side of her.', 'WS', cam=PUSH, wait=.9, post=1.2)
    s.shot('MCU', on='LOSA', lines=[('LOSA', 'The shore goes nowhere.', dict(tone='quiet', wait=.9))], do=[(0, 'LOSA', 'emo', 'HC-MOT-056'), (0, 'LOSA', 'look', 'SINA')], post=.5)
    s.shot('CU', on='SINA', lines=[('SINA', 'Goes nowhere.', dict(tone='quiet', wait=1.2))], do=[(0, 'SINA', 'emo', 'HC-MOT-058'), ('L0', 'SINA', 'emo', 'HC-MOT-061')], post=1.3)
    s.shot('MS', on='SINA', lines=[('KE', 'The child sang first now, and her mother was the echo.', dict(wait=.4))], post=.9)
    s.talk(('TASI', 'Tomorrow is the tenth night, isn\'t it?', dict(emo='worried', wait=.4)),
           ('SINA', 'You count so slowly, little brother. I started counting before you ever saw us.', dict(emo='smile', tone='quiet', wait=.6, post=1.2)), wide=None, every=9, over=False, group=['TASI', 'SINA'])
    s.amb(REEF, -8)
    s.music(LULLABY, -6, t0='S1', fade_in=1.5, fade_out=3.)
    return s


def s22():
    s = beach('S22', 'Three questions', 'cq_som_mai')
    s.who('CHIEF', CHIEF, 1170, -1, 'stand', V['CHIEF'])
    s.who('TASI', TASI, 860, 1, 'kneel', V['TASI'])
    s.who('MOTHER', MOTHER, 1500, -1, 'stand', V['MOTHER'])
    s.crowd(FOLK, 8, 420, 1800, 868, 884, ['HC-MOT-016', 'HC-MOT-002'], faces=[1, 1, -1], seed=12, s0=.88, s1=.94, dim=.18, gap=(760, 1580))
    s.tell('In the morning Tasi told the whole village about the child. The chief asked him only three questions.', 'WS', cam=PUSH, wait=.3)
    s.talk(('CHIEF', 'Does the child cough?', dict(emo='firm', wait=.4)),
           ('TASI', 'No. I have heard her sing every night.', dict(emo='firm', wait=.4)),
           ('CHIEF', 'Has her mother gone near her?', dict(emo='firm', wait=.6)),
           ('TASI', 'Sixty yards. Never closer.', dict(emo='sad', wait=.4)),
           ('CHIEF', 'Do you want to lie to me, Tasi?', dict(emo='calm', wait=.8)),
           ('TASI', 'Yes. Very much. But I am not lying.', dict(emo='tears', wait=.8, post=1.4, frame='CU')), wide=None, every=9)
    s.shot('MCU', on='CHIEF', lines=[('CHIEF', 'Then tonight we all go out.', dict(wait=.5))], do=[(0, 'CHIEF', 'emo', 'HC-MOT-062')], post=.8)
    s.amb(WAVES, -7).amb(GULLS, -10)
    s.cut('lights')
    return s


def s23():
    s = Sc('S23', 'The last sixty yards', 'HC-BG-076', 'cq_dem_vay', 'outdoor', bg_opts=dict(tuan=.85, thuyen=0, den=5))
    canoe(s, 1560, 905, 1.7, key='SINA', chr=SINA, face=-1, vox=V['SINA'])
    canoe(s, 250, 905, 1.7, z=1, key='TASI', chr=TASI, face=1, vox=V['TASI'])
    s.prop(CANOE, 1110, 880, z=-6, scale=1.25, co=1, nuoc=1., cheo=False, lop='sau', t1='S4').prop(CANOE, 1110, 880, z=2, scale=1.25, co=1, nuoc=1., cheo=False, lop='truoc', t1='S4')
    s.prop(CANOE, 700, 885, z=-6, scale=1.25, co=1, nuoc=1., cheo=False, lop='sau', t0='S4').prop(CANOE, 700, 885, z=2, scale=1.25, co=1, nuoc=1., cheo=False, lop='truoc', t0='S4')
    s.who('LOSA', LOSA, 1110, 1, CROSS, V['LOSA'], y=836, z=-1)
    s.who('LOSA2', LOSA, 700, -1, CROSS, None, y=841, z=-1, hidden=True)
    rope(s, 1270, 838, 1340, 848, 8, t1='S1')
    s.place('Tenth night')
    s.tell('On the tenth night Sina untied the rope.', 'WS', cam=PUSH, wait=.6, post=1.2)
    s.shot('MCU', on='LOSA', lines=[('LOSA', 'Mama, why aren\'t you coming?', dict(wait=.4))], do=[(0, 'LOSA', 'emo', 'HC-MOT-056'), (0, 'LOSA', 'look', 'SINA')], post=.4)
    s.shot('CU', on='SINA', lines=[('SINA', 'I have to keep watch. Do you see your uncle? He guards that side. I guard this side.', dict(wait=.4))], do=[(0, 'SINA', 'emo', 'HC-MOT-062'), (0, 'SINA', 'look', 'LOSA')], post=.5)
    s.shot('CU', on='LOSA', lines=[('LOSA', 'Then swap sides with him.', dict(wait=.5)), ('SINA', 'Sing, my love. Sing loudly, so that he knows where you are.', dict(tone='quiet', wait=.9))], do=[(0, 'LOSA', 'emo', 'HC-MOT-055'), (0, 'LOSA', 'look', 'SINA')], post=.9)
    s.shot('WS', cam=PULL, lines=[('LOSA', 'Sleep, little wave. The shore is still there.', dict(wait=1.)), ('KE', 'And she drifted across the water that nobody had been allowed to cross for ten nights.', dict(wait=.8))],
           do=[(-.05, 'LOSA', 'hide', None), (-.05, 'LOSA2', 'show', None), (0, 'TASI', 'emo', 'HC-MOT-055'), (0, 'SINA', 'emo', 'HC-MOT-055')], post=2.)
    s.amb(REEF, -9)
    return s


def s24():
    s = beach('S24', 'In the right order', 'cq_som_mai')
    s.who('LOSA', LOSA, 960, 1, 'stand', V['LOSA'])
    s.who('MOTHER', MOTHER, 1290, -1, 'stand', V['MOTHER'])
    s.who('TASI', TASI, 660, 1, 'stand', V['TASI'])
    s.crowd(FOLK, 7, 380, 1800, 868, 884, ['HC-MOT-016', 'HC-MOT-002', 'HC-MOT-011'], faces=[1, 1, -1], seed=21, s0=.88, s1=.94, dim=.18, gap=(560, 1400))
    s.tell('They washed her in sea water, gave her a clean dress and built her a little hut of her own. Nobody was allowed to hug her yet. Everybody wanted to.', 'WS', cam=PUSH, wait=.3)
    s.talk(('MOTHER', 'I can\'t hold you for three more days. So I am holding my own hands. For practice.', dict(emo='tears', wait=.4)),
           ('LOSA', 'You sing just like my mother.', dict(emo='surprised', wait=.5)),
           ('MOTHER', 'Your mother sings just like me. Let us get the order right.', dict(emo='smile', wait=.5, hear='smile', post=1.2)), wide=None, every=9, group=['MOTHER', 'LOSA'])
    s.amb(WAVES, -6).amb(GULLS, -9)
    s.music(HOPE, -4, fade_in=1.5)
    s.cut('lights')
    return s


def s25():
    s = reef('S25', 'Say them after me', moon=.88, toma=False, tasi=CROSS)
    s.place('Eleventh night')
    s.talk(('SINA', 'When a boat comes, don\'t shout. Just tell them the names. They will turn around by themselves.', dict(emo='tired', tone='quiet', wait=.6)),
           ('TASI', 'I don\'t know the names.', dict(emo='tears', wait=.5)),
           ('SINA', 'Then sit down and say them after me. Peter.', dict(emo='tender', tone='quiet', wait=.6)),
           ('TASI', 'Peter.', dict(emo='sad', tone='quiet', wait=.9)),
           ('SINA', 'Old Maria, who sold the fish.', dict(emo='tired', tone='quiet', wait=.8)),
           ('TASI', 'Old Maria, who sold the fish.', dict(emo='tears', tone='quiet', wait=.8, post=.8)), wide=None, every=9, over=False)
    s.shot('WS', cam=PULL, lines=[('KE', 'It took them half the night.', dict(wait=1.)), ('TASI', 'Is your name on the list?', dict(tone='quiet', wait=1.4))], post=.8)
    s.shot('CU', on='SINA', lines=[('SINA', 'Put me last. The last one is easy to remember.', dict(tone='quiet', wait=.8))], do=[(0, 'SINA', 'emo', 'HC-MOT-062')], post=2.6)
    s.amb(REEF, -11)
    return s


def s26():
    s = Sc('S26', 'The canoe that pointed out', 'HC-BG-076', 'ww1_binh_minh', 'outdoor', bg_opts=dict(troi='rang', thuyen=0))
    s.prop(CANOE, 1330, 880, z=-2, scale=1.5, co=1, nuoc=1., cheo=True)
    canoe(s, 620, 905, 1.7, key='TASI', chr=TASI, face=1, vox=V['TASI'])
    s.tell('At sunrise her canoe was still there. The paddle lay across it.', 'AT', at=(1330, 740, 1.7), cam=PUSH, wait=.8, post=1.4)
    s.shot('WS', lines=[('KE', 'It was pointing out to sea, the way our canoes do.', dict(wait=.4))], post=1.8)
    s.shot('MCU', on='TASI', lines=[('KE', 'Tasi turned his own canoe around until it pointed the same way. And then he sang, because he could not think of anything else to do.', dict(wait=.5)),
                                    ('TASI', 'Sleep, little wave. The shore is still there.', dict(tone='sad', wait=1.))], do=[(0, 'TASI', 'emo', 'HC-MOT-055'), (0, 'TASI', 'look', (1330, 800))], post=2.8)
    s.shot('CU', on='TASI', lines=[('ECHO', 'Still there.', dict(gain=-5, wait=.6))], do=[('L0', 'TASI', 'look', (100, 560)), ('L0', 'TASI', 'emo', 'HC-MOT-059'), ('L0e+.8', 'TASI', 'emo', 'HC-MOT-052')], post=1.6)
    s.shot('WS', cam=PULL, lines=[('KE', 'It came half a beat late. This time it came from the shore.', dict(wait=.5))], post=1.6)
    s.amb(WAVES, -8).amb(GULLS, -9, t0='S1')
    s.music(LULLABY, -4, t0='S3', fade_in=1.5)
    s.cut('mist')
    return s


def s27():
    s = beach('S27', 'Half a beat', 'med_lang_chieu')
    s.who('GROWN', SINA, 960, 1, CROSS, V['GROWN'])
    s.who('CHILD', LOSA, 1210, -1, CROSS, V['CHILD'])
    s.who('TASI', TASI, 670, 1, 'stand', V['TASI'])
    s.shot('WS', cam=PUSH, lines=[('KE', 'Twenty years later, Losa taught the song to her own daughter.', dict(wait=.5))])
    s.talk(('CHILD', 'Why do I have to wait before I sing my part?', dict(emo='doubt', wait=.3)),
           ('GROWN', 'So that somebody far away has time to hear it.', dict(emo='tender', wait=.6, post=.9)), wide=None, every=9, group=['GROWN', 'CHILD'])
    s.shot('WS', lines=[('KE', 'On Tutuila, not one person died of that flu.', dict(wait=.5, say='On Too-too-ee-la, not one person died of that flu.')), ('KE', 'In 2002, New Zealand apologized to Samoa for the ship.', dict(wait=.6)),
                        ('KE', 'People there still talk about the order, and about the canoes that pointed out to sea.', dict(wait=.6))], post=.4)
    s.shot('MCU', on='TASI', lines=[('TASI', 'Go on, sing. I\'ll be the echo.', dict(wait=.5))], do=[(0, 'TASI', 'look', 'CHILD'), ('L0', 'TASI', 'emo', 'HC-MOT-052')], post=.6)
    s.shot('WS', cam=PULL, dur=12., lines=[('CHILD', 'The shore goes nowhere.', dict(wait=.4)), ('TASI', 'Goes nowhere.', dict(tone='quiet', wait=.9))], do=[('L0', 'GROWN', 'emo', 'HC-MOT-052')])
    s.text('THE END', 'E-6.4', 'E', y=300, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=385, size=46, c='#efe2c8')
    s.amb(WAVES, -7).amb(GULLS, -10)
    s.cut('lights')
    return s


def film():
    return make('WW1-06', 'The Echo Beyond the Reef', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26, s27)],
                voices=dict(V), names={'ECHO': 'Echo', 'GROWN': 'Losa, grown up', 'CHILD': 'Losa\'s daughter', 'P1': 'Villager', 'P2': 'Neighbor', 'OFFICER': 'Navy officer', 'CHIEF': 'The chief', 'MOTHER': 'Tasi\'s mother'},
                score=[dict(id=LULLABY, t0='S27', t1='S27e', gain=-3, fade_in=2., fade_out=3.)],
                chapters=[('Two canoes', 'S1'), ('Lights out', 'S4'), ('The first night', 'S5'), ('The lullaby', 'S8'), ('Two portions', 'S11'), ('The names', 'S13'), ('Two voices', 'S15'),
                          ('The rope', 'S17'), ('Three questions', 'S22'), ('Say them after me', 'S25')])


THUMB = dict(scene='S13', at=20., text='HE STOPPED|HIS OWN|SISTER', side='left', zoom=1.3, dx=150, dy=0)
SEO = dict(
    title='He Had to Keep His Own Sister Out for Ten Nights (Samoa 1918)',
    alt_titles=['The Echo Beyond the Reef | Samoa, 1918', 'The Island That Turned Every Boat Away (1918 Flu)'],
    description="""Samoa, November 1918. The great flu has reached the islands by steamship. On Tutuila the villages put out their lamps, push their canoes into the water and guard the reef by night. Nobody lands. Not strangers, not friends, not family.

Tasi is on watch the first night when he meets a canoe that does not try to come in. The woman in it is his own sister. She keeps her distance, she makes jokes, and at midnight she sings an old lullaby. Something out in the dark sings the last words back to her, half a beat too late.

It must be the cliff, says Tasi. The cliff has always had an echo.

The Echo Beyond the Reef is an animated short film about the 1918 influenza in the Pacific, the quarantine that saved American Samoa, and the people who kept watch from both sides of the water. The ship, the death toll in Western Samoa, the canoe patrols and the apology of 2002 are real. Tasi, Sina, the village and the lullaby are invented.

New animated history stories on this channel. Subscribe if you like quiet mysteries with a real history behind them.""",
    keywords=['1918 flu', 'spanish flu', 'samoa 1918', 'american samoa quarantine', 'ww1 story', 'pandemic history', 'animated short film', 'stickman animation', 'history animation', 'pacific history', 'mystery short film', 'brother and sister story',
              'sad animation', 'plot twist story', 'forgotten history'],
    hashtags=['#History', '#AnimatedShortFilm', '#1918Flu', '#Samoa'],
    playlist='Stickman Historical Cinema: World War I',
    pinned_comment='When did you realize it was not the cliff?')
