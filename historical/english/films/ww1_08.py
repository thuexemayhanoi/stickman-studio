"""Fourteen Fairy Tales. English film from historical/films/WW1-08.film.txt."""
from .. import tales as T
from ..kit import PULL, PUSH, SLIDE, Sc, film as make

MAYA, WEBER, ELSA, KRANZ, HARKA, BIMAL, OTTO, GUARD, BROTHER, MAJOR = (f'HC-CHR-{n:03d}' for n in (139, 106, 105, 5, 104, 9, 124, 136, 10, 148))
BIMAL, OTTO, MAJOR = T.COLD, T.STOKER, T.CAPTAIN
V = dict(MAYA='EN-17', WEBER='EN-14', ELSA='EN-20', KRANZ='EN-10', HARKA='EN-03', BIMAL='EN-02', OTTO='EN-12', GUARD='EN-07', MAJOR='EN-08', OLDMAN='EN-16', GRANNY='EN-27')
PRISONERS = ['HC-CHR-092', 'HC-CHR-126', 'HC-CHR-008', 'HC-CHR-001']
HILLFOLK = [f'HC-CHR-{n:03d}' for n in (40, 36, 43, 37, 38)]      # 2015: jackets, jumpers and scarves
DISC, CARDS, FRAME, SLIPS, LAMP = 'HC-VFX-048', 'HC-PRP-085', 'HC-PRP-090', 'HC-PRP-083', 'HC-PRP-157'
NEEDLE, TYPE, WIND, SNOW, BREATH, COUGH, CLOCK, BELLS, PENCIL, PAGE, CLOTH, ROOM, RAIN, TRAIN, BIRDS, NIGHT, HEATER = (
    f'HC-SFX-{n:03d}' for n in (84, 142, 118, 119, 61, 157, 20, 17, 145, 124, 40, 179, 103, 33, 112, 21, 173))
SARANGI, LOW, SAD, HOPE, NEAR = 'HC-MUS-043', 'HC-MUS-019', 'HC-MUS-004', 'HC-MUS-005', 'HC-MUS-020'
TELL, LISTEN, COUNT, LEAN = 'HC-MOT-101', 'HC-MOT-102', 'HC-MOT-202', 'HC-MOT-212'
OLD = dict(space='phone', gain=-1)


def archive(id, title, night=True):
    return Sc(id, title, 'HC-BG-083', 'ww1_van_phong' if night else 'trung_tinh', 'office', bg_opts=dict(dem=night, song_am=True, ngan_mo=True))


def hut(id, title, snow='tan', night=False):
    return Sc(id, title, 'HC-BG-081', 'ww1_lan_dem' if night else 'ww1_van_phong', 'office', bg_opts=dict(tuyet=snow, dia=True, den=True))


def desk(id, title, night=False):
    return Sc(id, title, 'HC-BG-004', 'ww1_lan_dem' if night else 'ww1_van_phong', 'office')


def disc(s, a, b, *animals, R=400):
    """A record turning full frame, with the animal drawn in its grooves."""
    s.vfx(DISC, 960, 520, z=90, t0=a, t1=b, con=animals, R=R)


def s1():
    s = archive('S1', 'No, the fox is not dead')
    s.who('MAYA', MAYA, 1290, 1, 'stand', V['MAYA'])
    s.who('WEBER', WEBER, 980, 1, 'stand', V['WEBER'])
    s.tell('In a cellar in Berlin lay fourteen old recordings. On the label of every one of them somebody had typed two words. Fairy tale.', 'WS', cam=PUSH, wait=.4)
    s.shot('MCU', on='MAYA', lines=[('KE', 'For ninety-eight years, nobody had listened to them properly.', dict(wait=.3))], post=.3)
    s.shot('AT', at=(960, 520, 1.2), lines=[('HARKA', 'No! The fox is not dead!', dict(wait=.7, **OLD))], do=[('L0', 'MAYA', 'emo', 'HC-MOT-059')], post=1.1)
    disc(s, 'S2', 'S3', 'cao')
    s.shot('WS', dur=6.4, cam=PULL)
    s.card('FOURTEEN FAIRY TALES', 'Berlin, 2014', 'S3+.3', 'S3+6', y=965)
    s.amb(NEEDLE, -6, t0='S2-.6', t1='S3+3').amb(ROOM, -8)
    s.music(SARANGI, -4, t0='S3-.5')
    return s


def s2():
    s = archive('S2', 'One morning of work')
    s.who('MAYA', MAYA, 1180, -1, 'stand', V['MAYA'])
    s.who('WEBER', WEBER, 910, 1, 'stand', V['WEBER'])
    s.talk(('WEBER', 'They were made in a prison camp, in 1916. Fairy tales, in Nepali. You only need to tell us if the language is right.', dict(emo='calm', wait=.4)),
           ('MAYA', 'It is right. He is from the mountains. He clears his throat just like my father.', dict(emo='tender', wait=.4)),
           ('WEBER', 'Wonderful. Then we are finished.', dict(emo='smile', wait=.5)),
           ('MAYA', 'Mr Weber, who starts a fairy tale with the word no?', dict(emo='doubt', wait=.5, post=.8)), wide='WS', every=9)
    s.shot('WS', cam=PULL, lines=[('KE', 'Maya was a nurse. She had come for one morning. In the end she stayed for most of the winter.', dict(wait=.3))], post=.5)
    s.amb(ROOM, -8)
    s.cut('ripple')
    return s


def s3():
    s = hut('S3', 'Animals are nouns', 'day')
    s.who('KRANZ', KRANZ, 730, 1, 'stand', V['KRANZ'], scale=1.08)
    s.who('HARKA', HARKA, 1060, 1, 'stand', V['HARKA'])
    s.who('OTTO', OTTO, 1660, -1, 'stand', V['OTTO'])
    s.shot('WS', cam=PUSH, lines=[('KE', 'During the First World War, a German commission went from camp to camp and recorded the voices of prisoners.', dict(wait=.5)),
                                 ('KE', 'More than 2,600 recordings, in about 250 languages. All of it was secret.', dict(wait=.4))])
    s.talk(('KRANZ', 'You have two minutes. Fairy tales only! No camp, no war, no names.', dict(emo='firm', wait=.3)),
           ('HARKA', 'Fairy tales have villages in them. And animals. Is that allowed?', dict(emo='calm', wait=.4, face=-1)),
           ('KRANZ', 'Animals are excellent. Animals are nouns!', dict(emo='smile', wait=.3)),
           ('HARKA', 'Then I have plenty.', dict(emo='smile', wait=.4, post=.7)), wide=None, every=9, group=['KRANZ', 'HARKA'])
    s.d['shots'][0]['do'] += [('L1', 'HARKA', 'face', -1, {})]
    s.place('Wünsdorf camp, near Berlin, 1916')
    s.amb(ROOM, -10).amb(CLOCK, -8)
    return s


def s4():
    s = desk('S4', 'The first half of a name')
    s.who('ELSA', ELSA, 900, 1, 'HC-MOT-005', V['ELSA'], y=805)
    s.who('HARKA', HARKA, 1520, -1, 'stand', V['HARKA'])
    s.tell('Every speaker got a card. Name, age, village, trade. The cards were typed by Elsa, who was twenty-three.', 'WS', cam=PUSH, wait=.4)
    s.shot('MCU', on='ELSA', lines=[('KE', 'She was the only person in the building who asked if she had spelled it right.', dict(wait=.3))])
    s.talk(('ELSA', 'Harka. Is that correct?', dict(emo='calm', wait=.3)),
           ('HARKA', 'The first half is.', dict(emo='smile', wait=.4)),
           ('ELSA', 'And the second half?', dict(emo='doubt', wait=.3)),
           ('HARKA', 'I am keeping that for the way home.', dict(emo='tender', wait=.5, post=1.)), wide=None, every=9, over=False)
    s.amb(TYPE, -7, t1='S2').amb(ROOM, -10)
    return s


def s5():
    s = archive('S5', 'In the middle of a quarrel')
    s.who('MAYA', MAYA, 1290, -1, 'stand', V['MAYA'])
    s.who('WEBER', WEBER, 1010, 1, 'stand', V['WEBER'])
    s.tell('She listened to the second recording, and then to the third.', 'WS', cam=PUSH, wait=.3)
    s.shot('AT', at=(960, 520, 1.2), lines=[('HARKA', 'Then it must be the crow!', dict(wait=.6, **OLD)), ('BIMAL', 'Don\'t worry about the goat.', dict(wait=.9, **OLD))])
    disc(s, 'S1', 'S2', 'qua', 'de')
    s.talk(('MAYA', 'They all begin like this. As if somebody had come in during a quarrel.', dict(emo='doubt', wait=.4)),
           ('WEBER', 'Perhaps the first part is missing.', dict(emo='calm', wait=.4)),
           ('MAYA', 'Fourteen times?', dict(emo='firm', wait=.5, post=1.)), wide=None, every=9)
    s.amb(NEEDLE, -6, t0='S1', t1='S2+.5').amb(ROOM, -8)
    s.cut('snow')
    return s


def s6():
    s = Sc('S6', 'A strip of snow', 'HC-BG-082', 'ww1_ben_cang', 'yard')
    s.who('HARKA', HARKA, 560, 1, 'stand', V['HARKA'])
    s.who('BIMAL', BIMAL, 1320, -1, 'cold', V['BIMAL'])
    s.who('GUARD', GUARD, 1570, -1, 'stand', V['GUARD'])
    s.tell('Harka had a friend, Bimal, from the next valley. In November Bimal began to cough, and they moved him to the hospital hut.', 'WS', cam=PUSH, wait=.4)
    s.shot('AT', at=(960, 760, 1.35), lines=[('KE', 'Between the two huts lay a strip of snow that nobody was allowed to walk on.', dict(wait=.3))], post=.5)
    s.talk(('HARKA', 'I was just telling you about the fox!', dict(emo='worried', wait=.3)),
           ('BIMAL', 'And? What happened to him?', dict(emo='smile', wait=.3)),
           ('GUARD', 'Move along! No talking!', dict(emo='angry', wait=.15, post=.5)), wide=None, every=9, over=False)
    s.shot('MCU', on='HARKA', lines=[('KE', 'It is annoying not to know how a story ends. It is worse to be the one who does.', dict(wait=.6))], do=[(0, 'HARKA', 'emo', 'HC-MOT-054')], post=1.)
    s.amb(SNOW, -6).amb(COUGH, -10, t0='S1', t1='S2')
    return s


def s7():
    s = hut('S7', 'A man who can listen', 'day')
    s.who('KRANZ', KRANZ, 700, 1, 'stand', V['KRANZ'], scale=1.08)
    s.who('BIMAL', BIMAL, 1050, 1, 'cold', V['BIMAL'])
    s.who('ELSA', ELSA, 420, 1, 'stand', V['ELSA'])
    s.tell('A week later the doctor needed somebody to check the recordings. Elsa read out a list of names. She happened to stop at a man from the hospital hut.', 'WS', cam=PUSH, wait=.4)
    s.shot('MCU', on='BIMAL', lines=[('HARKA', 'There was a fox in the village of White Stone. He had lost his tail. Everybody thought he was dead. Is he dead?', dict(wait=.5, **OLD))],
           do=[('L0+.6', 'BIMAL', 'emo', 'HC-MOT-059'), ('L0+4', 'BIMAL', 'emo', 'HC-MOT-052')], post=.8)
    s.talk(('BIMAL', 'May I tell the rest of it?', dict(emo='smile', wait=.4)),
           ('KRANZ', 'The rest? A variant! Otto, a new disc, quickly!', dict(emo='surprised', wait=.2, post=.7)), wide=None, every=9, group=['BIMAL', 'KRANZ'])
    s.d['shots'][2]['do'] += [(0, 'BIMAL', 'face', -1, {})]
    s.amb(NEEDLE, -8, t0='S1', t1='S2').amb(ROOM, -10)
    return s


def s8():
    s = hut('S8', 'A letterbox made of wax')
    s.who('BIMAL', BIMAL, 1060, 1, TELL, V['BIMAL'])
    s.who('HARKA', HARKA, 1060, 1, TELL, V['HARKA'], hidden=True)
    s.who('OTTO', OTTO, 1630, -1, 'stand', V['OTTO'])
    s.who('KRANZ', KRANZ, 680, 1, 'stand', V['KRANZ'], scale=1.08)
    s.tell('So one week Harka told a story. The next week Bimal heard it, and told one back.', 'WS', cam=PUSH, wait=.3)
    s.shot('MCU', on='BIMAL', lines=[('BIMAL', 'No! The fox is not dead. He is only pretending, so that he doesn\'t have to eat the turnips.', dict(wait=.3))], do=[(0, 'BIMAL', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('MCU', on='HARKA', lines=[('HARKA', 'Then it must be the crow! The crow from Two Rivers. Does he still call at night?', dict(wait=.3))],
           do=[(-.05, 'BIMAL', 'hide', None), (-.05, 'HARKA', 'show', None), (0, 'HARKA', 'emo', 'HC-MOT-060')], post=.5)
    s.shot('MS', on='KRANZ', lines=[('KE', 'The doctor was delighted. He had never met so many variants.', dict(wait=.3))], do=[(0, 'KRANZ', 'emo', 'HC-MOT-052')], post=.3)
    s.shot('MCU', on='OTTO', lines=[('OTTO', 'Funny pair. Not one of their stories has an ending.', dict(wait=.4))], post=.8)
    s.amb(NEEDLE, -10).amb(ROOM, -10)
    s.music(HOPE, -6, t0=.5)
    s.cut('ripple')
    return s


def s9():
    s = archive('S9', 'Nine comes before one')
    s.who('WEBER', WEBER, 700, 1, 'stand', V['WEBER'])
    s.who('MAYA', MAYA, 1440, -1, 'stand', V['MAYA'])
    s.prop(CARDS, 1070, 905, z=5, scale=.92, xep=0., t1='S2+4').prop(CARDS, 1070, 905, z=5, scale=.92, xep=.5, t0='S2+4', t1='S2+4.6').prop(CARDS, 1070, 905, z=5, scale=.92, xep=1., t0='S2+4.6')
    s.tell('Maya wrote a card for every recording and laid them out like a game of patience.', 'WS', cam=PUSH, wait=.3)
    s.shot('MCU', on='MAYA', lines=[('MAYA', 'Listen. Number nine ends with a question. Is he dead?', dict(wait=.4))], do=[(0, 'MAYA', 'look', (1100, 800))], post=.3)
    s.shot('AT', at=(1070, 835, 3.), lines=[('MAYA', 'And number one starts with an answer. No! The fox is not dead.', dict(wait=.4))], sfx=[(4., CLOTH, -4, 0.)], post=1.3)
    s.talk(('WEBER', 'But those are two different men.', dict(emo='doubt', wait=.5)),
           ('MAYA', 'Yes. They are talking to each other.', dict(emo='surprised', tone='quiet', wait=.8, post=1.3)), wide=None, every=9, over=False)
    s.shot('WS', cam=PULL, lines=[('KE', 'Mr Weber had just made himself a cup of tea. He never drank it.', dict(wait=.4))], post=.7)
    s.amb(ROOM, -9)
    s.music(LOW, -5, t0='S2')
    return s


def s10():
    s = Sc('S10', 'Good ears', 'HC-BG-094', 'ww1_lan_dem', 'room', bg_opts=dict(rem_='khong', phan=False, gio='dem'))
    s.who('ELSA', ELSA, 640, -1, 'stand', V['ELSA'])
    s.who('PHOTO', BROTHER, 865, 1, 'stand', None, y=600, z=-20, scale=.25)
    s.prop(FRAME, 865, 612, z=-18, scale=1.25, chi='nho')
    s.shot('AT', at=(690, 590, 1.5), cam=PUSH, lines=[('KE', 'Elsa didn\'t understand a word of it. But she had good ears, and she wrote down what she heard.', dict(wait=.5)),
                                                      ('KE', 'After six weeks she noticed something. First there was always a village. Then there was always an animal.', dict(wait=.4))])
    s.shot('MCU', on='ELSA', lines=[('ELSA', 'White Stone, the fox. Two Rivers, the crow. Cotton Tree, the goat.', dict(tone='quiet', wait=.5)), ('ELSA', 'Why is it a different village every time?', dict(wait=.7))],
           do=[('L1', 'ELSA', 'emo', 'HC-MOT-060')], post=.8)
    s.shot('AT', at=(800, 580, 2.5), lines=[('KE', 'On the wall hung a picture of her brother. He was twenty, and he was at the front.', dict(wait=.4))], do=[('L0', 'ELSA', 'face', 1), ('L0', 'ELSA', 'look', (865, 560))], post=.9)
    s.amb(CLOCK, -8).amb(PENCIL, -9, t1='S1')
    return s


def s11():
    s = hut('S11', 'One good ear', 'tan')
    s.who('OTTO', OTTO, 1130, -1, 'stand', V['OTTO'])
    s.who('ELSA', ELSA, 850, 1, 'stand', V['ELSA'])
    s.talk(('ELSA', 'Otto, do these stories seem strange to you?', dict(emo='worried', wait=.4)),
           ('OTTO', 'I am deaf on one side. With this ear I hear the machine. With the other one I hear people.', dict(emo='calm', wait=.4)),
           ('ELSA', 'And what does that one hear?', dict(emo='doubt', wait=.4)),
           ('OTTO', 'Two men who miss each other.', dict(emo='tender', wait=.6, post=.9)),
           ('ELSA', 'Do we have to report it?', dict(emo='afraid', tone='quiet', wait=.4)),
           ('OTTO', 'Report what? That a fairy tale has a happy ending?', dict(emo='smile', wait=.4, post=.8)), wide='WS', every=9)
    s.amb(CLOTH, -9, t1=4).amb(ROOM, -9)
    return s


def s11b():
    s = desk('S12', 'An officer from Berlin')
    s.who('MAJOR', MAJOR, 900, 1, 'HC-MOT-005', V['MAJOR'], y=805)
    s.who('KRANZ', KRANZ, 1480, -1, 'stand', V['KRANZ'], scale=1.08)
    s.who('ELSA', ELSA, 1770, -1, 'stand', V['ELSA'])
    s.tell('Before Christmas an officer came from Berlin. He wanted to know what all the money was for.', 'WS', cam=PUSH, wait=.4)
    s.talk(('MAJOR', 'And what do the prisoners talk about?', dict(emo='firm', wait=.3)),
           ('KRANZ', 'About a fox with no tail, sir. I have seven variants!', dict(emo='smile', wait=.4)),
           ('MAJOR', 'Any complaints?', dict(emo='doubt', wait=.6)),
           ('KRANZ', 'The crow is a little sad.', dict(emo='calm', wait=.6, post=.7)),
           ('MAJOR', 'Very good. Carry on.', dict(emo='calm', wait=.4, post=.4)), wide=None, every=9, over=False)
    s.shot('MCU', on='ELSA', lines=[('KE', 'Elsa kept the minutes. She wrote down every word, and she didn\'t underline anything.', dict(wait=.4))], do=[(0, 'ELSA', 'emo', 'HC-MOT-064')], post=.9)
    s.amb(CLOCK, -8).amb(ROOM, -10)
    return s


def s12():
    s = hut('S13', 'The goat from Cotton Tree', 'day')
    s.who('BIMAL', BIMAL, 1060, 1, TELL, V['BIMAL'])
    s.who('KRANZ', KRANZ, 730, 1, 'stand', V['KRANZ'], scale=1.08)
    s.who('ELSA', ELSA, 420, 1, 'stand', V['ELSA'])
    s.shot('WS', cam=PUSH, lines=[('BIMAL', 'The goat from Cotton Tree, the one with the crooked horn. On the night of the big snow he went to sleep.', dict(wait=.6))])
    s.shot('MCU', on='BIMAL', lines=[('BIMAL', 'He has not got up yet. Somebody should tell them at home.', dict(tone='quiet', wait=.5))], do=[(0, 'BIMAL', 'emo', 'HC-MOT-054')], post=.9)
    s.shot('AT', at=(960, 520, 1.2), dur=3.6)
    disc(s, 'S2', 'S3', 'de')
    s.talk(('KRANZ', 'So many nouns! Wonderful!', dict(emo='smile', wait=.3)),
           ('ELSA', 'Yes. So many.', dict(emo='worried', tone='quiet', wait=.6, post=.6)), wide=None, every=9, group=['KRANZ', 'ELSA'], over=False)
    s.shot('CU', on='ELSA', lines=[('KE', 'She knew the name Cotton Tree. She had typed it in the autumn, on a card. Last week she had been told to draw a small cross on that card.', dict(wait=.4))],
           do=[('L0+5', 'ELSA', 'emo', 'HC-MOT-057')], post=1.4)
    s.amb(NEEDLE, -8, t1='S3').amb(SNOW, -14)
    s.cut('page')
    return s


def s13():
    s = desk('S14', 'Twelve cards', night=True)
    s.who('ELSA', ELSA, 900, 1, 'HC-MOT-005', V['ELSA'], y=805)
    s.tell('That night she took out every card with a cross on it. There were twelve. She read the villages out loud.', 'WS', cam=PUSH, wait=.4)
    s.shot('MCU', on='ELSA', lines=[('ELSA', 'Cotton Tree. Two Rivers. Steep Bank.', dict(tone='quiet', wait=.8)), ('ELSA', 'Oh.', dict(tone='quiet', wait=1.4))],
           do=[(0, 'ELSA', 'look', (960, 790)), ('L1-.6', 'ELSA', 'emo', 'HC-MOT-055')], post=1.8)
    s.shot('WS', cam=PULL, lines=[('KE', 'She put the cards back exactly as she had found them. Then she took her pencil, and drew something small in the corner of each one.', dict(wait=.5))], post=1.4)
    s.vfx(T.ROLL, screen=True, z=90, t0=3.6, t1='S1', draw=False)
    s.vfx(T.ROLL, screen=True, z=90, t0='S2+4.2', t1='E', draw=.5)
    s.amb(HEATER, -8).amb(PENCIL, -7, t0='S2+4.6')
    s.music(NEAR, -4, t0='S1')
    return s


def s14():
    s = Sc('S15', 'One word', 'HC-BG-094', 'cq_som_mai', 'room', bg_opts=dict(rem_='khong', phan=False, gio='chieu'))
    s.who('ELSA', ELSA, 640, 1, 'stand', V['ELSA'])
    s.who('PHOTO', BROTHER, 865, 1, 'stand', None, y=600, z=-20, scale=.25)
    s.prop(FRAME, 865, 612, z=-18, scale=1.25, chi='nho')
    s.shot('AT', at=(690, 590, 1.5), cam=PUSH, lines=[('KE', 'On a Sunday in February a letter came from the army. It was about her brother.', dict(wait=.6))], post=.5)
    s.shot('MCU', on='ELSA', lines=[('ELSA', 'Missing.', dict(tone='quiet', wait=.8)), ('ELSA', 'One word. They could not even spare him an animal.', dict(tone='quiet', wait=1.))],
           do=[(-.05, 'ELSA', 'hold', {'n': 'HC-PRP-002'}, dict(fade=.01)), ('L0e', 'ELSA', 'emo', 'HC-MOT-055')], post=1.8)
    s.shot('MS', on='ELSA', lines=[('KE', 'So she took a sheet of paper and gave him one herself.', dict(wait=.4))], post=5.2)
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S2+3.6', t1='E', giay='thu', tay='duyet', cho=.3, size=100, c='#2a1a14', speed=17, lines=['Once upon a time', 'there was a sparrow', 'in Linden Street.'])
    s.amb(BELLS, -8, t1='S1').amb(PENCIL, -8, t0='S2+3.6')
    return s


def s15():
    s = hut('S16', 'Nothing but breath', 'tan')
    s.who('BIMAL', BIMAL, 1050, 1, 'cold', V['BIMAL'])
    s.who('ELSA', ELSA, 760, 1, 'stand', V['ELSA'])
    s.who('OTTO', OTTO, 1650, -1, 'stand', V['OTTO'])
    s.tell('At the end of February it was Bimal\'s turn again. He had to be helped up the steps.', 'WS', cam=PUSH, wait=.4)
    s.talk(('ELSA', 'You don\'t have to tell a story today.', dict(emo='worried', tone='quiet', wait=.5)),
           ('BIMAL', 'He will know.', dict(emo='smile', tone='quiet', wait=.7, post=.6)), wide=None, every=9, group=['ELSA', 'BIMAL'])
    s.shot('MCU', on='BIMAL', dur=7.5, cam=PUSH, do=[(0, 'BIMAL', 'face', 1), (0, 'BIMAL', 'emo', 'HC-MOT-056'), (6., 'BIMAL', 'emo', 'HC-MOT-052')], sfx=[(1.4, BREATH, 0., 0.), (4., BREATH, 0., 0.), (6.1, 'HC-SFX-032', -9, 0.)])
    s.shot('WS', cam=PULL, lines=[('KE', 'For two minutes there was only his breath in the wax. And right at the end, one small laugh.', dict(wait=.4))], post=1.2)
    s.amb(NEEDLE, -9, t0='S3')
    return s


def s16():
    s = hut('S17', 'What the breath said', 'tan')
    s.who('HARKA', HARKA, 1080, 1, LEAN, V['HARKA'])
    s.who('ELSA', ELSA, 780, 1, 'stand', V['ELSA'])
    s.shot('WS', cam=PUSH, lines=[('KE', 'A week later Harka heard it. He listened to the end. He nodded, he frowned, and he laughed in the right place.', dict(wait=.6))], sfx=[(1., BREATH, -2, 0.), (5., BREATH, -2, 0.)], post=1.)
    s.talk(('ELSA', 'What does he say?', dict(emo='worried', tone='quiet', wait=.5, do=[(0, 'HARKA', 'base', 'HC-MOT-016'), ('L0', 'HARKA', 'face', -1)])),
           ('HARKA', 'He says the soup was thin today. And I still owe him the end of the story about the dog.', dict(emo='smile', wait=.7, post=.5)),
           ('ELSA', 'Do you want to record an answer?', dict(emo='tender', wait=.5)),
           ('HARKA', 'Can he still hear it?', dict(emo='sad', tone='quiet', wait=.8, post=2.6, frame='CU')), wide=None, every=9, group=['ELSA', 'HARKA'])
    s.shot('MS', on=['ELSA', 'HARKA'], dur=3., do=[(.3, 'ELSA', 'emo', 'HC-MOT-055'), (.3, 'ELSA', 'look', (760, 860))])
    s.amb(NEEDLE, -8, t1='S1+.5')
    return s


def s17():
    s = hut('S18', 'Irregular verbs', 'khong')
    s.who('KRANZ', KRANZ, 1130, -1, 'stand', V['KRANZ'], scale=1.08)
    s.who('ELSA', ELSA, 820, 1, 'stand', V['ELSA'])
    s.who('OTTO', OTTO, 1660, -1, 'stand', V['OTTO'])
    s.talk(('KRANZ', 'Always the same villages! I need irregular verbs. We will shave these discs and use them again.', dict(emo='angry', wait=.4)),
           ('ELSA', 'But Doctor, these are fairy tales. The Emperor\'s collection has hardly any fairy tales.', dict(emo='firm', wait=.4)),
           ('KRANZ', 'Are they real ones?', dict(emo='doubt', wait=.5)),
           ('ELSA', 'Very old ones. I will type the labels myself.', dict(emo='calm', wait=.5, post=1.)), wide='WS', every=9)
    s.shot('MCU', on='KRANZ', lines=[('KE', 'Dr Kranz was fond of the Emperor. He clicked his stopwatch and went to lunch.', dict(wait=.4))], post=.7)
    s.amb(CLOCK, -9).amb(ROOM, -10)
    s.music(LOW, -6, t0=1.)
    return s


def s18():
    s = desk('S19', 'Two words, fourteen times')
    s.who('ELSA', ELSA, 900, 1, 'HC-MOT-005', V['ELSA'], y=805)
    s.who('OTTO', OTTO, 1520, -1, 'stand', V['OTTO'])
    s.shot('MCU', on='ELSA', lines=[('ELSA', 'Fairy tale. Fairy tale. Fairy tale.', dict(tone='quiet', wait=.5))], do=[(0, 'ELSA', 'emo', 'HC-MOT-062')], post=.6)
    s.talk(('OTTO', 'You have got the numbers in the wrong order.', dict(emo='doubt', wait=.5)),
           ('ELSA', 'I know.', dict(emo='firm', wait=.6, post=1.)), wide=None, every=9, over=False)
    s.shot('WS', cam=PULL, lines=[('KE', 'Then she took a pencil, and under every label she made some very small dots.', dict(wait=.4))], post=.8)
    s.amb(TYPE, -4, t1='S3').amb(ROOM, -10)
    s.cut('letter')
    return s


def s19():
    s = archive('S20', 'Woodworm')
    s.who('WEBER', WEBER, 700, 1, 'stand', V['WEBER'])
    s.who('MAYA', MAYA, 1440, -1, 'stand', V['MAYA'])
    s.prop(CARDS, 1070, 905, z=5, scale=.92, cham=0., t1='S1').prop(CARDS, 1070, 905, z=5, scale=.92, cham=1., t0='S1')
    s.tell('In January Mr Weber held a lamp very low over the old labels. He was looking for damage.', 'WS', cam=PUSH, wait=.4)
    s.shot('AT', at=(1070, 835, 3.), lines=[('WEBER', 'One dot. Two dots. Three. I have had this drawer for thirty years. I thought it was woodworm.', dict(wait=.6))], post=.8)
    s.shot('CU', on='MAYA', lines=[('MAYA', 'So somebody knew. Somebody sat there, and knew all of it.', dict(tone='quiet', wait=.6))], do=[(0, 'MAYA', 'emo', 'HC-MOT-059')], post=1.2)
    s.amb(ROOM, -9)
    s.music(SARANGI, -6, t0='S1')
    return s


def s20():
    s = archive('S21', 'A weaver, twenty years old')
    s.who('MAYA', MAYA, 1200, -1, 'stand', V['MAYA'])
    s.who('WEBER', WEBER, 900, 1, 'stand', V['WEBER'])
    s.tell('The next morning they opened the box with the old cards. Twelve of them had a cross. And in the corner of each cross there was an animal.', 'WS', cam=PUSH, wait=.4)
    s.talk(('WEBER', 'Somebody has been drawing goats on government property.', dict(emo='surprised', wait=.4)),
           ('MAYA', 'This goat was twenty years old. He was a weaver. From Cotton Tree.', dict(emo='sad', tone='quiet', wait=.8, post=1.2)),
           ('MAYA', 'They were calling the roll, Mr Weber. Every animal is a man who died.', dict(emo='tears', tone='quiet', wait=.8, frame='CU', post=1.8)),
           ('WEBER', 'Then why on earth did she write fairy tale on it?', dict(emo='worried', wait=.6)),
           ('MAYA', 'Would you have destroyed a fairy tale?', dict(emo='tender', wait=.7, post=1.6)), wide=None, every=9)
    s.vfx(T.ROLL, screen=True, z=90, t0=3.4, t1='S1')
    s.vfx(T.SOLO, screen=True, z=90, t0='S2', t1='S2+4.6')
    s.amb(PAGE, -9, t1='S1').amb(ROOM, -10)
    return s


def s21():
    s = Sc('S22', 'In the right order', 'HC-BG-054', 'cq_dem_vay', 'outdoor', bg_opts=dict(troi='dem', doan=False, tuyet=.5))
    s.who('HARKA', HARKA, 560, 1, 'stand', V['HARKA'])
    s.who('BIMAL', BIMAL, 1330, -1, 'stand', V['BIMAL'])
    s.shot('WS', cam=PUSH, lines=[('KE', 'That night they played all fourteen in the order of the dots. For the first time, every question came before its answer.', dict(wait=.5))], post=.5,
           do=[('L0+2', 'HARKA', 'move', 740), ('L0+2', 'BIMAL', 'move', 1150)])
    s.talk(('HARKA', 'The buffalo from Steep Bank used to snore. Do you remember?', dict(emo='smile', wait=.5)),
           ('BIMAL', 'I remember. Now he snores on the other side of the fence. It is very quiet.', dict(emo='sad', wait=.6, post=.6)), wide=None, every=9)
    s.shot('AT', at=(960, 520, 1.2), dur=4.4)
    disc(s, 'S3', 'S4', 'trau')
    s.talk(('HARKA', 'And who is going to tell his village?', dict(emo='worried', wait=.4)),
           ('BIMAL', 'Whoever gets home first.', dict(emo='calm', wait=.7, post=.8)),
           ('BIMAL', 'You go first.', dict(emo='smile', tone='quiet', wait=.6, frame='CU', post=2.2)), wide=None, every=9)
    s.shot('WS', cam=PULL, dur=3.4)
    s.amb(WIND, -9)
    s.music(SARANGI, -3, fade_in=1.)
    return s


def s22():
    s = archive('S23', 'Not broken')
    s.who('MAYA', MAYA, 1290, -1, 'stand', V['MAYA'])
    s.who('WEBER', WEBER, 1000, 1, 'stand', V['WEBER'])
    s.talk(('WEBER', 'Number fourteen is marked as broken. There is nothing on it. Only noise.', dict(emo='calm', wait=.4)), wide='WS', every=9)
    s.shot('MCU', on='MAYA', dur=6.5, cam=PUSH, do=[(0, 'MAYA', 'face', 1), (.5, 'MAYA', 'look', (1690, 560)), (3.4, 'MAYA', 'emo', 'HC-MOT-055')], sfx=[(.8, BREATH, 0., 0.), (3.4, BREATH, 0., 0.), (5.6, 'HC-SFX-032', -10, 0.)])
    s.talk(('MAYA', 'I work on a lung ward. That is not noise. He had about ten days left.', dict(emo='tears', tone='quiet', wait=.8, do=[(0, 'MAYA', 'face', -1)])),
           ('WEBER', 'You can hear that?', dict(emo='worried', tone='quiet', wait=.6)),
           ('MAYA', 'So could his friend.', dict(emo='sad', tone='quiet', wait=.8, post=2.2)), wide=None, every=9)
    s.amb(NEEDLE, -8, t0='S1', t1='S2').amb(ROOM, -12)
    s.cut('ripple')
    return s


def s23():
    s = Sc('S24', 'The second half', 'HC-BG-002', 'ww2_pho_mua', 'yard', bg_opts=dict(tuyet=False, mua=True))
    s.crowd(PRISONERS, 7, 1000, 1800, 862, 878, ['HC-MOT-010', 'HC-MOT-011'], faces=1, seed=4, s0=.86, s1=.92, dim=.25, gap=(1010, 1240))
    s.who('ELSA', ELSA, 850, 1, 'stand', V['ELSA'])
    s.who('HARKA', HARKA, 1130, -1, 'stand', V['HARKA'])
    s.tell('In the spring of 1917 the prisoners were moved to another country.', 'WS', cam=PUSH, wait=.4)
    s.talk(('ELSA', 'I have written them down for you. All twelve villages.', dict(emo='worried', tone='quiet', wait=.4)),
           ('HARKA', 'They search paper. Nobody searches a fairy tale.', dict(emo='tender', wait=.6, post=.6)),
           ('HARKA', 'The second half of my name is Bahadur. Please spell it right.', dict(emo='smile', wait=.6, post=1., say='The second half of my name is Bahadoor. Please spell it right.')), wide=None, every=9)
    s.shot('WS', cam=PULL, lines=[('KE', 'He counted on his fingers all the way to the train. Fox, crow, goat, buffalo.', dict(wait=.4))], do=[(0, 'HARKA', 'face', 1), (0, 'HARKA', 'base', COUNT)], post=1.)
    s.amb(RAIN, -6).amb('HC-SFX-037', -12)
    return s


def s24():
    s = Sc('S25', 'Nine villages', 'HC-BG-114', 'ww3_phong_day', 'office')
    s.who('MAYA', MAYA, 470, 1, 'HC-MOT-013', V['MAYA'], hold={'n': ('HC-PRP-026', dict(tai=0, day_toi=(84, 664)))})
    s.tell('Maya spent her night shifts on the telephone. She called every office in the mountains. In the end somebody gave her the number of a very old man.', 'WS', cam=PUSH, wait=.4)
    s.shot('MCU', on='MAYA', lines=[('OLDMAN', 'My grandmother told me about him. A soldier came here on foot. He said, your goat fell asleep on the night of the big snow.', dict(wait=.5, **OLD)),
                                    ('OLDMAN', 'The children laughed. And the old people sat down and cried.', dict(wait=.6, **OLD))], do=[('L1', 'MAYA', 'emo', 'HC-MOT-055')], post=1.)
    s.shot('CU', on='MAYA', lines=[('MAYA', 'So he got there.', dict(tone='quiet', wait=.6))], do=[('L0e', 'MAYA', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('MCU', on='MAYA', lines=[('OLDMAN', 'He knew one about a dog, too, but he never told the end. He said he owed it to somebody.', dict(wait=.6, **OLD)), ('OLDMAN', 'He got to nine villages. Then his legs gave up.', dict(wait=.6, **OLD))], do=[('L1e', 'MAYA', 'emo', 'HC-MOT-054')], post=2.)
    s.amb(CLOCK, -9).amb(RAIN, -13)
    return s


def s25():
    s = Sc('S26', 'The last three', 'HC-BG-054', 'cq_ngay_gio', 'outdoor', bg_opts=dict(troi='sang', doan=False, tuyet=.3))
    s.crowd(HILLFOLK, 11, 260, 1000, 872, 890, ['HC-MOT-016', 'HC-MOT-002'], faces=1, seed=12, s0=.88, s1=.95, dim=.1)
    s.who('GRANNY', 'HC-CHR-064', 1080, 1, 'stand', V['GRANNY'])
    s.who('MAYA', MAYA, 1370, -1, 'stand', V['MAYA'])
    s.tell('In 2015 Maya carried a small loudspeaker up to the three villages that were left. The buffalo, the crow and the dog had waited long enough.', 'WS', cam=PUSH, wait=.4)
    s.talk(('MAYA', 'It is only a fairy tale. But this buffalo has a name.', dict(emo='tender', wait=.6)),
           ('GRANNY', 'What name?', dict(emo='worried', wait=.6, post=.4)),
           ('MAYA', 'Sit down first. All of you.', dict(emo='tears', tone='quiet', wait=.7, post=1.6)), wide=None, every=9)
    s.shot('WS', cam=PULL, lines=[('KE', 'She read it out. The children went on playing. An old man took off his hat, and held it for a long time.', dict(wait=.7))], post=2.2)
    s.amb(WIND, -9).amb(BIRDS, -10)
    s.music(HOPE, -5, t0='S3', fade_in=1.)
    return s


def s26():
    s = archive('S27', 'A sparrow in the corner')
    s.who('WEBER', WEBER, 910, 1, 'stand', V['WEBER'])
    s.who('MAYA', MAYA, 1190, -1, 'stand', V['MAYA'])
    s.talk(('WEBER', 'I have to write a new label. What do I put?', dict(emo='calm', wait=.4)),
           ('MAYA', 'Fairy tales. Leave it the way it is.', dict(emo='smile', wait=.6, post=.6)), wide='WS', every=9)
    s.shot('MS', on='WEBER', lines=[('KE', 'He made one more card, for somebody who had never had one. Elsa, typist, Wünsdorf. In the corner he drew a sparrow.', dict(wait=.4, say='He made one more card, for somebody who had never had one. Elsa, typist, Vuensdorf. In the corner he drew a sparrow.'))], post=1.8)
    s.talk(('MAYA', 'Why a sparrow?', dict(emo='doubt', wait=.5)),
           ('WEBER', 'There was one sheet of paper left in her desk. Once upon a time there was a sparrow in Linden Street. Nobody ever knew what it meant.', dict(emo='tender', wait=.6, post=1.2)),
           ('MAYA', 'Now you do.', dict(emo='tears', tone='quiet', wait=.9, frame='CU', post=1.8)), wide=None, every=9)
    s.shot('WS', cam=PULL, dur=11.)
    s.vfx(T.SOLO, screen=True, z=90, t0='S2+3.6', t1='S3', title='Wünsdorf', lines=('Elsa', 'Typist'), kind='sparrow', cross=False, draw=3.6)
    s.text('THE END', 'E-7', 'E', y=985, size=88, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6.6', 'E', y=1045, size=44, c='#efe2c8')
    s.amb(ROOM, -9).amb(PENCIL, -9, t0='S2', t1='S3')
    return s


def film():
    return make('WW1-08', 'Fourteen Fairy Tales', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s11b, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)],
                voices=dict(V), names={'WEBER': 'Mr Weber', 'KRANZ': 'Dr Kranz', 'OLDMAN': 'Old man', 'GRANNY': 'Old woman', 'GUARD': 'Guard', 'MAJOR': 'Officer'},
                score=[dict(id=SARANGI, t0='S27+30', t1='S27e', gain=0, fade_in=2., fade_out=3.)],
                chapters=[('No, the fox is not dead', 'S1'), ('Animals are nouns', 'S3'), ('A strip of snow', 'S6'), ('A letterbox made of wax', 'S8'), ('Good ears', 'S10'), ('Twelve cards', 'S14'), ('Nothing but breath', 'S16'),
                          ('Woodworm', 'S20'), ('In the right order', 'S22'), ('Nine villages', 'S25')])


THUMB = dict(scene='S18', at=9.5, text='SHE HID|THE|TRUTH', side='right', zoom=1.25, dx=-160, dy=0)
SEO = dict(
    title='14 Fairy Tales Recorded in a WW1 Camp. They Weren\'t Fairy Tales.',
    alt_titles=['Fourteen Fairy Tales | Berlin, 1916 and 2014', 'Nobody Listened to These Recordings for 98 Years'],
    description="""Berlin, 2014. Maya, a nurse from Nepal, is asked to do a small favour for an archive. Fourteen old recordings from a prison camp have been labelled as fairy tales, and somebody has to confirm that the language is right.

The language is right. But every one of the stories begins in the middle of a quarrel.

Wünsdorf, 1916. A professor with a stopwatch records the voices of prisoners. The rules are strict: no camp, no war, no names. Animals are allowed. A young typist named Elsa doesn't understand a word of it, but she has very good ears.

Fourteen Fairy Tales is an animated short film about one of the strangest true collections of the First World War. A German commission really did record more than 2,600 voices in the camps, in about 250 languages, and the recordings from the Himalayas really were left almost untouched for most of a century. The characters, the fourteen stories and the villages in them are invented.

New animated history stories on this channel. Subscribe if you like quiet mysteries with a real history behind them.""",
    keywords=['ww1 prisoners of war', 'berlin sound archive', 'lautarchiv', 'gurkha soldiers ww1', 'half moon camp', 'wunsdorf 1916', 'ww1 story', 'animated short film', 'stickman animation', 'history animation', 'historical mystery',
              'plot twist story', 'sad animation', 'forgotten history', 'old recordings'],
    hashtags=['#WW1', '#AnimatedShortFilm', '#History', '#Mystery'],
    playlist='Stickman Historical Cinema: World War I',
    pinned_comment='At which animal did you understand what the stories were?')
