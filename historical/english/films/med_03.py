"""Twenty-Four Listeners. English film from historical/films/MED-03.film.txt. First the ghosts as a boy sees them, then the same nights as a blind man hears them."""
from ..kit import CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from .med_01 import dress

REN, KEN, HARU, TARO, ABBOT, GONZA, GRAN = 'HC-CHR-067', 'HC-CHR-153', 'HC-CHR-068', 'HC-CHR-153', 'HC-CHR-076', 'HC-CHR-069', 'HC-CHR-046'
FOLK = ['HC-CHR-045', 'HC-CHR-061']
SOLDIERS = ['HC-CHR-069', 'HC-CHR-057', 'HC-CHR-069']
V = dict(REN='EN-05', KEN='EN-29', HARU='EN-19', TARO='EN-28', ABBOT='EN-14', GONZA='EN-12', GRAN='EN-16', MAN='EN-08')
KIEU = dict(KEN='1', TARO='5')
SEA, BELL, ROPE, CROW, WIND, RAIN, COUGH, BOWL, BOIL = (f'HC-SFX-{n:03d}' for n in (110, 77, 40, 29, 28, 103, 157, 33, 128))
MANY, SILK, HEART, FIRE, STEP, BROOM, LAUGH, BIRDS, BUGS, HIT, DROP, OARS, PAGE, INK, SOBS, STRAW, KNOCK = (f'HC-SFX-{n:03d}' for n in (71, 72, 60, 35, 34, 133, 154, 41, 21, 63, 130, 109, 124, 123, 72, 34, 162))
LUTE, TENSE, SOFT, COMIC, NAMES, QUIET, LOSS, HEARTH = (f'HC-MUS-{n:03d}' for n in (30, 62, 20, 63, 64, 19, 75, 61))
BIWA = {'f': 'HC-PRP-058'}
SIT, KNEEL = 'HC-MOT-009', 'HC-MOT-008'
PLAY = 'HC-MOT-080'


def grave(id, title, look='cq_dem_vay', **o):
    return Sc(id, title, 'HC-BG-051', look, 'outdoor', bg_opts=o).amb(SEA, -9)


def porch(id, title, look='cq_dem_vay', gio='dem'):
    return Sc(id, title, 'HC-BG-093', look, 'yard', bg_opts=dict(gio=gio, mua='dong', mo_cua=False))


def ghosts(s, n=5, seed=3, **k):
    """White figures on both sides of the player, sitting very straight."""
    s.crowd([HARU], n, 250, 660, 872, 902, [KNEEL], faces=1, seed=seed, s0=.84, s1=1., dim=.05, **k)
    s.crowd([HARU], n, 1290, 1720, 872, 902, [KNEEL], faces=-1, seed=seed + 4, s0=.84, s1=1., dim=.05, **k)
    return s


def play(s, *at):
    """Keep the player's hands moving at these moments."""
    return [(t, 'REN', 'gesture', PLAY) for t in at]


def s1():
    s = Sc('S1', 'The water', 'HC-BG-052', 'ww1_binh_minh', 'outdoor', bg_opts=dict(troi='chieu', lua=0, thuyen=True))
    s.who('MAN', 'HC-CHR-155', 760, 1, 'stand', V['MAN'])
    s.shot('WS', at=(960, 560, 1.02), cam=PUSH, lines=[('KE', 'In 1185, a whole royal court drowned in this water. Lords, ladies, musicians, and an emperor who was six years old.', dict(wait=.8))], do=[(3., 'MAN', 'gesture', 'HC-MOT-044')], post=.5)
    s.shot('WS', at=(960, 500, 1.1), lines=[('KE', 'A hundred and seventy years later, people in this town said the court had started coming ashore at night.', dict(wait=.3)), ('KE', 'And that it was asking for music.', dict(wait=.5))], sfx=[('L1', SILK, -2)], post=4.)
    s.card('TWENTY-FOUR LISTENERS', 'Japan, about 1355', 'E-4.2', 'E')
    s.amb(SEA, -1)
    s.music(LUTE, -2, fade_in=.5)
    return s.cut('ripple')


def s2():
    s = porch('S2', 'Two lutes', 'med_lang_chieu', 'chieu')
    s.who('KEN', KEN, 690, 1, 'stand', V['KEN'])
    s.who('REN', REN, 1000, -1, 'stand', V['REN'])
    s.place('The temple of Amida, by the strait')
    s.tell(['The temple stood right above the water. It had one old abbot, one boy with a broom, and one guest.', 'The guest was called Ren. He was blind, and he sang the story of that battle for his supper.'], 'FS', on=['KEN', 'REN'], cam=PUSH, sfx=[(.4, BROOM, 0), (2.4, BROOM, -2)], post=.3)
    s.talk(('KEN', 'There is an entire court down there, Master Ren. All drowned.', dict(emo='afraid')),
           ('REN', 'Good. A full house.', dict(emo='calm', hear='afraid')),
           ('KEN', 'You must not joke! They can hear you!', dict(emo='afraid')),
           ('REN', 'I hope so. Hardly anybody listens these days.', dict(emo='smile', post=.7)),
           ('KEN', 'Why do you carry two lutes?', dict(emo='doubt')),
           ('REN', 'One is for the song. The other is in case somebody asks for a second song. It is nearly new.', dict(emo='smile', post=1.)), wide=None, every=9)
    s.amb(SEA, -8).amb(BIRDS, -6)
    return s


def s3():
    s = porch('S3', 'The invitation')
    s.who('REN', REN, 780, 1, KNEEL, V['REN'])
    s.who('HARU', HARU, 1130, -1, 'stand', V['HARU'], hidden=True)
    s.who('KEN', KEN, 330, 1, 'stand', V['KEN'], hidden=True)
    s.place('Midnight')
    s.shot('WS', on=['REN', 'HARU'], dur=4.6, cam=PUSH, do=[(1.8, 'HARU', 'show', None, dict(fade=1.6))], sfx=[(.4, BELL, -8)])
    s.talk(('HARU', 'My master wishes to hear the story of the battle. You will follow me.', dict(emo='firm')),
           ('REN', 'Does your master live far away?', dict(emo='calm')),
           ('HARU', 'Very far. And very near.', dict(emo='firm', post=.6)),
           ('REN', 'Your hands are cold. You should wear another layer.', dict(emo='tender', hear='surprised', post=.9)), wide=None, every=9)
    s.shot('MCU', on='KEN', lines=[('KE', 'The boy saw it all from behind the door. A woman in white, a hundred years out of fashion, whose feet made no sound.', dict(wait=.3))], do=[(0, 'KEN', 'show'), (0, 'KEN', 'emo', 'HC-MOT-057'), (0, 'KEN', 'look', (900, 600)), (4., 'KEN', 'gesture', 'HC-MOT-201')], sfx=[(.2, HEART, -4)], post=.8)
    s.shot('WS', on=['REN', 'HARU'], dur=4.2, do=[(0, 'REN', 'base', 'HC-MOT-001'), (.2, 'HARU', 'move', 1500, dict(gait='HC-MOT-024')), (.5, 'REN', 'move', 1330, dict(gait='HC-MOT-018'))])
    s.amb(BUGS, -7)
    s.music(QUIET, -4, fade_in=1.)
    return s.cut('mist')


def s4():
    s = ghosts(grave('S4', 'The audience', lua=9))
    s.who('REN', REN, 980, 1, KNEEL, V['REN'], hold=BIWA)
    s.vfx('HC-VFX-002', 960, 880, z=30, t1='S1')
    s.tell('She led him to the graveyard. And there, between the stones, they were sitting. Row after row, very straight, all in white.', 'WS', at=(980, 610, 1.02), cam=PUSH, do=play(s, 3.), sfx=[(3.9, SILK, -6)], post=.6)
    s.shot('MS', on='REN', lines=[('REN', 'The waves were white. The boats turned round and round, like leaves in autumn.', dict(tone='quiet', wait=2.6))], do=play(s, 0), post=.8)
    s.shot('MCU', on='REN', lines=[('REN', 'The grandmother took the little emperor in her arms. He asked her, where are we going?', dict(tone='quiet', wait=.5)), ('REN', 'And she said: there is a city under the waves, too.', dict(tone='quiet', wait=.9))], do=[(0, 'REN', 'emo', 'HC-MOT-054'), ('L1', 'REN', 'look', (1300, 700))], post=1.2)
    s.shot('AT', at=(1500, 690, 1.75), lines=[('KE', 'And the ghosts bowed their heads, and wept.', dict(wait=.6))], sfx=[(.3, SILK, -4)], post=1.4)
    s.music(LUTE, 0, fade_in=1.)
    return s


def s5():
    s = Sc('S5', 'With onions', 'HC-BG-016', 'cq_som_mai', 'hut')
    s.who('ABBOT', ABBOT, 900, 1, 'stand', V['ABBOT'])
    s.who('REN', REN, 1210, -1, 'stand', V['REN'])
    s.tell('In the morning, Ren was in the kitchen, asking for something.', 'FS', on=['ABBOT', 'REN'], cam=PUSH, sfx=[(.3, BOIL, 0)], post=.2)
    s.talk(('REN', 'Tonight I would like to offer the spirits some rice porridge, Father. Thick. About twenty bowls.', dict(emo='calm')),
           ('ABBOT', 'The dead take incense, Ren. They do not take porridge.', dict(emo='doubt')),
           ('REN', 'Did they tell you so themselves?', dict(emo='calm', post=.5)),
           ('REN', 'These are local spirits.', dict(emo='calm', post=.5)),
           ('REN', 'They like it with onions.', dict(emo='smile', hear='doubt', post=1.3)), wide=None, every=9)
    s.amb(BOIL, -4).amb(BIRDS, -8)
    s.music(COMIC, -6, fade_in=1.)
    return s


def s6():
    s = grave('S6', 'His Highness is dining', lua=7)
    s.crowd([HARU], 5, 250, 620, 872, 900, [KNEEL], faces=1, seed=6, s0=.84, s1=1., dim=.05)
    s.who('REN', REN, 830, 1, KNEEL, V['REN'], hold=BIWA)
    s.who('HARU', HARU, 1120, -1, KNEEL, V['HARU'])
    s.who('TARO', HARU, 1290, -1, KNEEL, V['TARO'], scale=.62, hold={'n': ('HC-PRP-075', dict(goc=False, day_=.5, hoi=.6))})
    s.who('G2', HARU, 1470, -1, KNEEL, V['HARU'])
    s.who('KEN', KEN, 1760, -1, 'stand', V['KEN'])
    s.place('The third night')
    s.tell('On the third night, the boy followed them. He was so frightened that he took the broom.', 'AT', at=(1600, 700, 1.7), do=[(0, 'KEN', 'emo', 'HC-MOT-057'), (0, 'KEN', 'look', 'TARO')], sfx=[(.2, HEART, -4)], post=.4)
    s.tell('He saw the court of the drowned emperor. It was eating porridge. It was eating it very fast.', 'AT', at=(1180, 680, 1.35), cam=PUSH, sfx=[(1., 'HC-SFX-126', 0), (3., BOWL, -4), (4.6, 'HC-SFX-126', 0)], do=play(s, 0) + [(1., 'HARU', 'gesture', 'HC-MOT-079'), (2., 'G2', 'gesture', 'HC-MOT-079')], post=.4)
    s.shot('MCU', on='TARO', lines=[('KE', 'The smallest ghost licked the bowl. Then it coughed.', dict(wait=.4))], sfx=[('L0e', COUGH, 4)], do=[('L0e', 'TARO', 'gesture', 'HC-MOT-207')], post=1.2)
    s.talk(('HARU', 'His Highness is dining.', dict(to='REN', emo='firm')),
           ('REN', 'This part is very loud! There is a storm in this part!', dict(to='HARU', emo='firm', do=[('L0e', 'REN', 'gesture', PLAY)], post=2.4)), wide=None)
    s.shot('MCU', on='KEN', dur=3., do=[(0, 'KEN', 'emo', 'HC-MOT-059'), (1.2, 'KEN', 'emo', 'HC-MOT-060'), (1.6, 'KEN', 'move', 1900)], sfx=[(1.6, HIT, 0)])
    s.amb(MANY, -8)
    s.music(LUTE, -4, t0='S4', fade_in=.5)
    return s.cut('ink')


def s7():
    s = Sc('S7', 'A hungry ghost', 'HC-BG-041', 'cq_som_mai', 'hall', bg_opts=dict(troi='rang', bong=0))
    s.who('ABBOT', ABBOT, 780, 1, KNEEL, V['ABBOT'])
    s.who('KEN', KEN, 1080, -1, 'stand', V['KEN'])
    s.talk(('KEN', 'It licked the bowl, Father! The little one! It licked the bowl right to the bottom!', dict(emo='afraid')),
           ('ABBOT', 'A hungry ghost. Poor thing.', dict(emo='sad', post=.5)),
           ('ABBOT', 'But a hungry ghost is the dangerous kind. First it takes your supper. Then it takes you.', dict(emo='worried', hear='afraid')),
           ('KEN', 'Then what do we do?', dict(emo='afraid')),
           ('ABBOT', 'They call him, and he goes. So tonight, he must not hear them call.', dict(emo='firm', post=1.)), wide='FS', every=9)
    s.amb('HC-SFX-179', -4).amb(SEA, -12)
    return s


def s8():
    s = Sc('S8', 'Like fish', 'HC-BG-065', 'cq_ngay_gio', 'yard', bg_opts=dict(troi='sang', yet=False))
    s.who('ABBOT', ABBOT, 700, 1, 'stand', V['ABBOT'])
    s.who('GONZA', GONZA, 1040, -1, 'stand', V['GONZA'])
    s.who('REN', REN, 480, 1, 'stand', V['REN'])
    s.crowd(SOLDIERS, 5, 1250, 1720, 872, 902, ['HC-MOT-010', 'HC-MOT-016'], faces=-1, seed=5, s0=.92, s1=1., dim=.12)
    s.tell('And that was the day something really dangerous came to the temple. It was called Captain Gonza, and it collected taxes.', 'WS', on=['ABBOT', 'GONZA'], cam=PUSH, sfx=[(1., CROW, -4)], post=.2)
    s.talk(('GONZA', 'A whole village is missing. Twenty-three people. They have paid no rice, and they have sent me no men.', dict(to='ABBOT', emo='angry')),
           ('ABBOT', 'We are three mouths here, Captain.', dict(to='GONZA', emo='calm')),
           ('GONZA', 'They tell me your graveyard is haunted. It was not haunted last season.', dict(to='ABBOT', emo='doubt')),
           ('REN', 'Ghosts are seasonal, Captain. Like fish.', dict(to='GONZA', emo='calm', post=.7)),
           ('ABBOT', 'People here have always been afraid of the dead, Captain.', dict(to='GONZA', emo='calm')),
           ('GONZA', 'I am not afraid of the dead. The dead have never shouted at me about rice.', dict(to='ABBOT', emo='angry', post=.5)),
           ('GONZA', 'Tomorrow night I will go in there and count them.', dict(to='REN', emo='firm', do=[('L0e', 'GONZA', 'gesture', 'HC-MOT-040')], post=1.2)), wide=None, every=9)
    s.amb(CROW, -10).amb(WIND, -6)
    s.music(TENSE, -5, fade_in=1.)
    return s.cut('ink')


def s9():
    s = Sc('S9', 'Leave me one', 'HC-BG-041', 'ww1_lan_dem', 'hall', bg_opts=dict(troi='dem', bong=0))
    s.who('REN', REN, 990, -1, KNEEL, V['REN'])
    s.who('ABBOT', ABBOT, 700, 1, KNEEL, V['ABBOT'])
    s.who('KEN', KEN, 1270, -1, 'stand', V['KEN'])
    s.tell('So the abbot took soft wax, and warmed it by the lamp. If Ren could not hear the ghosts, they could not call him.', 'FS', on=['ABBOT', 'KEN'], cam=PUSH, do=[(1., 'ABBOT', 'gesture', 'HC-MOT-178')], post=.3)
    s.talk(('ABBOT', 'When they come tonight, do not answer. Sit still, and they will go away.', dict(emo='worried')),
           ('REN', 'You want to close both of my ears, Father?', dict(emo='surprised')),
           ('ABBOT', 'I want you to be alive in the morning.', dict(emo='sad', post=.6)),
           ('REN', 'Then leave me one. I make my living with it.', dict(emo='tender', hear='tender', post=1.3)), wide=None, every=9)
    s.tell('Now. That is the story as the boy saw it. But Ren was blind. So let us tell it again, with our eyes closed.', 'MCU', on='REN', cam=PUSH, post=1.2)
    s.amb(RAIN, -6)
    return s.cut('ink')


def s10():
    s = porch('S10', 'The first night again')
    s.who('REN', REN, 780, 1, KNEEL, V['REN'])
    s.who('HARU', HARU, 1130, -1, 'stand', V['HARU'])
    s.vfx('HC-VFX-036', 0, 0, screen=True, z=90, t0=0, t1='S2', hits=tuple((.5 + 1.25 * i, 1300 - 50 * min(i, 3), 905 if i < 5 else 640) for i in range(14)), who=((780, 905, 420, 'ngoi', 1, '', 0.), (1130, 905, 560, 'nghe', -1, 'khan', 1.)), dark=.93)
    s.place('The first night', y=150)
    s.shot('WS', at=(960, 560, 1.), lines=[('KE', 'A sleeve, dragging in the grass. A bare foot, put down slowly, so that it would make no noise.', dict(wait=1.6)), ('KE', 'And then a stomach. It was growling.', dict(wait=.5))], sfx=[(.5, STEP, -4), (2., STEP, -6), ('L1', 'HC-SFX-054', -2)], post=.4)
    s.shot('WS', at=(1000, 580, 1.15), lines=[('REN', 'A ghost does not hold its breath. This one is holding hers, to stop herself shaking.', dict(tone='quiet', wait=.4, space='narrator'))], sfx=[(.2, HEART, 0)], post=.5)
    s.shot('MCU', on='HARU', lines=[('KE', 'She was a farmer. She was thirty-one, she was terrified, and the dress had come out of a temple chest.', dict(wait=.8))], do=[(0, 'HARU', 'emo', 'HC-MOT-057'), (0, 'HARU', 'look', 'REN')], post=.8)
    s.shot('CU', on='REN', lines=[('REN', 'Your hands are cold. You should wear another layer.', dict(wait=.5))], do=[(0, 'REN', 'look', 'HARU'), (0, 'REN', 'emo', 'HC-MOT-062')], post=1.4)
    return s


def s11():
    s = grave('S11', 'Counting', lua=5)
    s.who('REN', REN, 960, 1, KNEEL, V['REN'], hold=BIWA)
    s.who('HARU', HARU, 1270, -1, KNEEL, V['HARU'])
    H = ((.3, 430, 760), (1.4, 560, 760), (2.4, 700, 760), (3.4, 1230, 760), (4.3, 1370, 760), (5.2, 1500, 760), (6.2, 1630, 760), (7.2, 560, 760), (8.2, 1370, 760), (9.2, 700, 760), (10.2, 1230, 760), (11.4, 960, 760), (12.6, 1500, 760), (13.8, 430, 760), (15.2, 960, 760), (16.6, 1630, 760))
    W = ((430, 905, 420, 'ngoi', 1, 'khan', 1.), (560, 905, 440, 'ngoi', 1, 'bui', 0.), (700, 905, 400, 'ngoi', 1, 'khan', 0.), (960, 905, 430, 'ngoi', 1, '', 0.), (1230, 905, 450, 'ngoi', -1, 'khan', 1.), (1370, 905, 280, 'ngoi', -1, 'bui', 0.), (1500, 905, 430, 'ngoi', -1, 'bui', 0.), (1630, 905, 420, 'ngoi', -1, 'khan', 1.))
    s.vfx('HC-VFX-036', 0, 0, screen=True, z=90, t0=0, t1='S1', hits=H, who=W, dark=.93)
    s.shot('WS', at=(980, 560, 1.), lines=[('KE', 'And in the graveyard, he did what he always did with a new audience. He counted the breathing.', dict(wait=.5)), ('KE', 'Old lungs, young lungs, one blocked nose. Twenty-three.', dict(wait=.4)), ('KE', 'And at the edge, by the smallest stone, one that he could not hear breathing at all. Only wet silk, being folded, as somebody sat down.', dict(wait=.5))], sfx=[('L2+3.5', SILK, 4)], post=1.)
    s.talk(('REN', 'Twenty-four tonight. That is a good crowd.', dict(emo='smile')),
           ('HARU', 'Twenty-three.', dict(emo='firm', post=.8)),
           ('REN', 'Ah. Then I have counted wrong.', dict(emo='doubt', do=[('L0', 'REN', 'look', (1500, 860))], post=1.4)), wide=None)
    s.amb(MANY, 0)
    return s


def s12():
    s = grave('S12', 'Panting', 'ww1_ben_cang', lua=0, trang_=False)
    s.who('REN', REN, 800, 1, KNEEL, V['REN'])
    s.who('HARU', HARU, 1110, -1, SIT, V['HARU'])
    s.vfx('HC-VFX-002', 960, 880, z=30, t1='S1')
    s.place('Before dawn')
    s.tell('One night he left his own coat behind for her. And she sat down on the ground, which ghosts do not do.', 'FS', on=['REN', 'HARU'], cam=PUSH, post=.4)
    s.talk(('HARU', 'How long have you known?', dict(emo='tired')),
           ('REN', 'You told me you had been dead for a hundred and seventy years. You were out of breath.', dict(emo='smile', hear='fading_smile')),
           ('HARU', 'Then why did you keep coming?', dict(emo='worried')),
           ('REN', 'I have played in markets all my life. People listen, and argue about the price of fish.', dict(emo='calm')),
           ('HARU', 'We were hungry. We thought that a haunted place would be quiet.', dict(emo='fading_smile')),
           ('REN', 'You people cried in the right place.', dict(tone='quiet', emo='tender', hear='tears', post=1.6)), wide=None, every=9)
    s.amb(BIRDS, -8)
    s.music(LUTE, -7, t0='S1', fade_in=2.)
    return s


def s13():
    s = Sc('S13', 'We died first', 'HC-BG-060', 'cq_kho_thoc', 'hut', bg_opts=dict(day=0., vua='mo', dau_tay=False))
    s.who('HARU', HARU, 880, 1, KNEEL, V['HARU'])
    s.who('REN', REN, 1190, -1, KNEEL, V['REN'])
    s.who('TARO', TARO, 700, 1, SIT, V['TARO'])
    s.crowd(FOLK, 6, 260, 620, 870, 896, [SIT, KNEEL], faces=1, seed=12, s0=.88, s1=1., dim=.12)
    s.tell('Behind the graves there was a cave. In the cave there was a village.', 'WS', on=['TARO', 'REN'], cam=SLIDE, sfx=[(2.5, COUGH, -2)], post=.3)
    s.talk(('HARU', 'Japan has two emperors now. You know that. Every spring, the soldiers of one come and take our rice.', dict(emo='tired')),
           ('HARU', 'Every autumn, the soldiers of the other one come and take our men. They both say they are the real one.', dict(emo='firm')),
           ('REN', 'And if there were a third?', dict(emo='doubt')),
           ('HARU', 'There were forty of us once. We did not wait for him. We died first. The dead do not pay tax.', dict(emo='firm', hear='smile', post=1.2)), wide=None, every=9)
    s.amb(MANY, -6).amb(SEA, -12)
    return s


def s14():
    s = grave('S14', 'Lessons', 'med_lang_chieu', lua=0, trang_=False, den=False)
    s.who('REN', REN, 620, 1, SIT, V['REN'])
    s.who('GRAN', GRAN, 1130, -1, 'stand', V['GRAN'])
    s.who('HARU', HARU, 860, 1, 'stand', V['HARU'])
    s.who('TARO', TARO, 1370, -1, 'stand', V['TARO'])
    s.tell('But they were not very good ghosts. So Ren held rehearsals.', 'WS', on=['REN', 'TARO'], cam=PUSH, sfx=[(1.6, STRAW, 2), (2.4, STRAW, 2), (3.2, STRAW, 3)], do=[(.8, 'GRAN', 'move', 1040, dict(gait='HC-MOT-019'))], post=.3)
    s.talk(('REN', 'Grandfather, I have never heard a ghost with knees like that.', dict(to='GRAN', emo='doubt')),
           ('GRAN', 'I did not ask them to do it! They do it on their own!', dict(to='REN', emo='angry', post=.5)),
           ('HARU', 'Taro. What do we do when we need to cough?', dict(to='TARO', emo='firm')),
           ('TARO', 'Put my face in Grandma.', dict(to='HARU', emo='calm', post=.6)),
           ('REN', 'And who are you, if a soldier asks?', dict(to='TARO', emo='calm')),
           ('TARO', 'The emperor. I am six and a half.', dict(to='REN', emo='firm')),
           ('REN', 'Just six. A ghost does not have a half.', dict(to='TARO', emo='smile', post=.6)),
           ('GRAN', 'Sixty years I grew rice. Now I have to learn a trade.', dict(to='HARU', emo='tired')),
           ('REN', 'And nobody asks for more porridge while they are floating.', dict(to='GRAN', emo='smile', do=[('L0e', 'GRAN', 'emo', 'HC-MOT-053')], post=1.2)), wide=None, every=9)
    s.amb(BIRDS, -4)
    s.music(COMIC, -5, fade_in=1.)
    return s


def s15():
    s = Sc('S15', 'Ears have no lids', 'HC-BG-041', 'ww1_lan_dem', 'hall', bg_opts=dict(troi='dem', bong=0))
    s.who('REN', REN, 780, 1, KNEEL, V['REN'])
    s.who('KEN', KEN, 1190, -1, 'stand', V['KEN'])
    s.place('The night of the wax', y=150)
    s.tell('So now you know who was calling, on the night when Ren was told not to answer.', 'FS', on=['REN', 'KEN'], cam=PUSH, do=[(0, 'KEN', 'emo', 'HC-MOT-057')], post=.3)
    s.shot('CU', on='REN', lines=[('HARU', 'Ren? The soldiers are coming tomorrow night. Into the graves. Ren?', dict(tone='quiet', wait=.6))], do=[('L0', 'REN', 'look', (1500, 600)), ('L0', 'REN', 'emo', 'HC-MOT-056')], sfx=[(.2, KNOCK, -8)], post=.8)
    s.talk(('KEN', 'Do not answer it, Master! Merciful Buddha, merciful Buddha, do not answer it!', dict(emo='afraid')),
           ('REN', 'Kenji. Would you go out and get me some water?', dict(emo='calm')),
           ('KEN', 'I will not! It is standing right there!', dict(emo='afraid')),
           ('REN', 'Yes. Ask it in. It is thirsty as well.', dict(emo='tender', hear='surprised', post=1.4)), wide=None, every=9)
    s.amb(RAIN, -4)
    s.music(TENSE, -8, fade_in=1.)
    return s.cut('door')


def s16():
    s = porch('S16', 'One eye open')
    s.who('KEN', KEN, 760, 1, 'stand', V['KEN'])
    s.who('HARU', HARU, 1060, -1, 'stand', V['HARU'])
    s.who('TARO', TARO, 1230, -1, 'tired', V['TARO'])
    s.vfx('HC-VFX-004', 0, 0, screen=True, z=70)
    s.tell('The boy went out with his broom up and both eyes shut. Then he opened one.', 'FS', on=['KEN', 'TARO'], cam=PUSH, do=[(0, 'KEN', 'emo', 'HC-MOT-057'), ('L0e', 'KEN', 'emo', 'HC-MOT-059')], sfx=[('L0e+.4', COUGH, 0)], post=1.)
    s.shot('MCU', on=['HARU', 'TARO'], lines=[('KE', 'He saw mud up to the ankles. He saw a child asleep on its feet.', dict(wait=.6))], do=[(0, 'TARO', 'look', 'KEN')], post=.4)
    s.talk(('KEN', 'Do ghosts have to bring their children to work?', dict(emo='doubt')),
           ('HARU', 'There is nobody to leave him with, little brother.', dict(emo='tired', post=.6)),
           ('KEN', 'Is he the one who licks the bowl?', dict(emo='worried', to='TARO')),
           ('TARO', 'It was good.', dict(to='KEN', emo='worried', post=.7)),
           ('KEN', 'I will go and scrape the pot.', dict(emo='firm', do=[('L0e', 'KEN', 'move', 520, dict(gait='HC-MOT-021'))], post=1.2)), wide=None, every=9)
    s.amb(RAIN, 0)
    return s


def s17():
    s = Sc('S17', 'The temple book', 'HC-BG-065', 'ww1_lan_dem', 'hall', bg_opts=dict(troi='dem', yet=False))
    s.who('ABBOT', ABBOT, 1160, -1, 'stand', V['ABBOT'])
    s.who('HARU', HARU, 840, 1, KNEEL, V['HARU'])
    s.who('TARO', TARO, 690, 1, SIT, V['TARO'])
    s.who('KEN', KEN, 540, 1, 'stand', V['KEN'])
    s.tell('By the end of the night, all of them were kneeling in front of the abbot. He did not say anything for a long time.', 'WS', on=['KEN', 'ABBOT'], cam=PUSH, post=.9)
    s.talk(('ABBOT', 'A monk does not tell lies.', dict(to='HARU', emo='firm', hear='sad', post=.8)),
           ('HARU', 'No, Father. We will be gone before it is light.', dict(to='ABBOT', emo='sad'))
           , wide=None)
    s.shot('MCU', on='ABBOT', lines=[('KE', 'He opened the temple book, and wrote something down.', dict(wait=.3))], do=[(0, 'ABBOT', 'hold', {'f': 'HC-PRP-070'}), (.6, 'ABBOT', 'gesture', 'HC-MOT-030')], sfx=[(.8, INK, 0)], post=.4)
    s.talk(('KEN', 'What did you write, Father?', dict(to='ABBOT', emo='worried')),
           ('ABBOT', 'His name. He belongs to the temple now. They all do. Whoever wants them can come and ask me.', dict(to='KEN', emo='firm', post=.8)),
           ('ABBOT', 'And now it is not a lie.', dict(to='HARU', emo='smile', hear='tears', post=1.5)), wide=None)
    s.amb(BUGS, -8).amb(FIRE, -10)
    s.music(HEARTH, -6, fade_in=1.5)
    return s.cut('ink')


def soldiers(s, **k):
    return s.crowd(SOLDIERS, 5, 1500, 1880, 868, 898, ['HC-MOT-010', 'HC-MOT-001'], faces=-1, seed=15, s0=.92, s1=1., dim=.1, emo='HC-MOT-057', **k)


def s18():
    s = soldiers(grave('S18', 'You are just in time', lua=9))
    s.who('REN', REN, 900, 1, KNEEL, V['REN'], hold=BIWA)
    s.who('GONZA', GONZA, 1400, -1, 'stand', V['GONZA'], hold={'f': 'HC-PRP-158'})
    s.who('MAN', 'HC-CHR-057', 1480, -1, 'stand', V['MAN'])
    s.vfx('HC-VFX-002', 960, 880, z=30, t1='S1')
    s.place('The next night')
    s.tell('Eight soldiers walked into the graveyard, a good deal closer together than they needed to.', 'WS', on=['REN', 'GONZA'], cam=PUSH, do=[(.4, 'GONZA', 'move', 1230, dict(gait='HC-MOT-023'))], sfx=[(.3, FIRE, -2), (1., STRAW, -2)], post=.3)
    s.talk(('GONZA', 'Stop! Stop there! Man, or ghost?', dict(emo='afraid')),
           ('REN', 'Captain. You are just in time. We are about to begin.', dict(emo='calm')),
           ('GONZA', 'Begin what?', dict(emo='worried')),
           ('MAN', 'Captain? I make it twenty-four.', dict(to='GONZA', emo='afraid', tone='quiet')),
           ('GONZA', 'The village had twenty-three. You count like you march.', dict(to='MAN', emo='angry', tone='quiet', post=.5)),
           ('REN', 'The battle. They fight it again every night. Sit down, please. You are blocking the people behind you.', dict(emo='calm', hear='afraid', do=[('L0e', 'GONZA', 'gesture', 'HC-MOT-040')], post=1.4)), wide=None, every=9)
    s.amb(WIND, -4).amb(FIRE, -8)
    s.music(TENSE, -5, fade_in=1.)
    return s


def s19():
    s = grave('S19', 'The battle', lua=4)
    for n, x in enumerate((330, 480, 640, 1480, 1630)):
        s.who(f'G{n}', HARU, x, 1 if x < 960 else -1, KNEEL, V['HARU'], scale=.62 if x == 1480 else .97)
    s.who('REN', REN, 960, 1, KNEEL, V['REN'], hold=BIWA)
    s.who('GONZA', GONZA, 1220, -1, KNEEL, V['GONZA'])
    s.vfx('HC-VFX-037', 0, 0, z=-20)
    s.tell('And Ren played.', 'MS', on='REN', do=play(s, 1.), wait=.4, post=5.)
    s.shot('WS', at=(960, 540, 1.), cam=PULL, lines=[('KE', 'He played until the stones turned into ships, and the grass turned into water, and nobody could have told you which of them were dead.', dict(wait=1.2))], do=play(s, 0, 7.5), sfx=[(.4, SEA, 2)], post=2.4)
    s.shot('MCU', on='REN', lines=[('REN', 'Out on the water, nobody asked whose side you were on. They only asked: is it cold?', dict(wait=.5))], do=[(0, 'REN', 'emo', 'HC-MOT-063')], post=.6)
    s.shot('MCU', on='GONZA', lines=[('GONZA', 'Stop. Please. There is water under my feet.', dict(tone='quiet', wait=.4))], do=[(0, 'GONZA', 'emo', 'HC-MOT-057'), (0, 'GONZA', 'look', (1180, 940))], post=1.2)
    s.amb(SEA, 0)
    s.music(LUTE, 2, fade_in=.3)
    return s


def s20():
    s = ghosts(grave('S20', 'The cough', lua=3), 3, 9)
    s.who('REN', REN, 900, 1, KNEEL, V['REN'], hold=BIWA)
    s.who('GONZA', GONZA, 1130, 1, KNEEL, V['GONZA'])
    s.who('TARO', HARU, 1400, -1, KNEEL, V['TARO'], scale=.62)
    s.shot('MCU', on='REN', lines=[('REN', 'And he asked her, where are we going?', dict(tone='quiet', wait=.8))], do=[(0, 'REN', 'emo', 'HC-MOT-054')], post=1.6)
    s.shot('AT', at=(1280, 720, 1.7), lines=[('KE', 'He stopped there. He always stopped there. And in the silence', dict(wait=.6))], sfx=[('L0e+.5', COUGH, 6)], do=[('L0e+.5', 'TARO', 'gesture', 'HC-MOT-207'), ('L0e+1.4', 'GONZA', 'emo', 'HC-MOT-059')], post=2.4)
    s.shot('CU', on='GONZA', lines=[('GONZA', 'Ghosts cough?', dict(tone='quiet', wait=.8))], do=[(0, 'GONZA', 'look', 'TARO'), (0, 'GONZA', 'emo', 'HC-MOT-061')], sfx=[(.1, HEART, 0)], post=.8)
    s.shot('CU', on='REN', lines=[('REN', 'It was cold water, Captain. A hundred and seventy years, and it is still cold.', dict(tone='quiet', wait=.6))], do=[(0, 'REN', 'look', 'GONZA')], sfx=[('L0e+.4', SILK, 6)], post=1.)
    s.tell('Just then, very close, there was a sound like wet silk. Only two people turned round. Ren was one of them. Gonza was the other.', 'AT', at=(1010, 700, 1.7), do=[(.4, 'REN', 'look', (700, 860)), (.7, 'GONZA', 'face', -1), (.7, 'GONZA', 'look', (700, 860))], post=1.8)
    return s


def s21():
    s = ghosts(grave('S21', 'All dead', lua=3), 3, 9)
    s.who('REN', REN, 900, 1, KNEEL, V['REN'], hold=BIWA)
    s.who('GONZA', GONZA, 1180, 1, KNEEL, V['GONZA'])
    s.who('TARO', HARU, 1400, -1, KNEEL, V['TARO'], scale=.62)
    s.shot('MCU', on='GONZA', lines=[('GONZA', 'My boy coughed like that.', dict(tone='quiet', wait=.8)), ('GONZA', 'Two summers ago. We needed boats, so I took boats. He was in one of them.', dict(tone='sad', wait=.8))], do=[(0, 'GONZA', 'look', 'TARO'), ('L1', 'GONZA', 'emo', 'HC-MOT-055')], post=2.2)
    s.tell('He took the rice from his own belt, and put it down in front of the smallest ghost. He did not go any closer.', 'AT', at=(1280, 700, 1.6), cam=PUSH, do=[(1., 'GONZA', 'gesture', 'HC-MOT-028')], post=1.)
    s.shot('MCU', on='GONZA', lines=[('MAN', 'Captain? What about the list?', dict(tone='quiet', wait=.4)), ('GONZA', 'Cross them off. All twenty-three. They are dead.', dict(wait=.8)), ('GONZA', 'I have just been listening to them.', dict(tone='quiet', wait=.6))], do=[('L1', 'GONZA', 'face', -1), ('L2', 'GONZA', 'emo', 'HC-MOT-054')], post=2.)
    s.amb(SEA, -6)
    s.music(LOSS, -4, fade_in=2.)
    return s.cut('mist')


def s22():
    s = Sc('S22', 'The last ferry', 'HC-BG-052', 'ww1_binh_minh', 'outdoor', bg_opts=dict(troi='chieu', lua=0))
    s.who('REN', REN, 780, 1, 'stand', V['REN'])
    s.who('HARU', HARU, 1080, -1, 'stand', V['HARU'])
    s.who('GRAN', GRAN, 1270, 1, 'stand', V['GRAN'])
    s.who('TARO', TARO, 940, -1, 'stand', V['TARO'])
    s.prop('HC-PRP-132', 1560, 930, z=8, scale=.9)
    s.crowd(FOLK, 5, 1400, 1800, 868, 890, ['HC-MOT-010'], faces=1, seed=21, s0=.88, s1=1., dim=.12)
    s.place('Dawn')
    s.tell('There was a bay across the water that nobody had put on a tax list yet. The village left before sunrise, in the ferry.', 'WS', on=['REN', 'GRAN'], cam=SLIDE, sfx=[(.4, OARS, -4)], post=.3)
    s.talk(('HARU', 'Come with us.', dict(to='REN', emo='tender')),
           ('HARU', 'You would eat every day. Well. Most days.', dict(to='REN', emo='smile', post=.4)),
           ('REN', 'And who would play for them?', dict(to='HARU', emo='calm')),
           ('HARU', 'For who? That was us. We are all leaving.', dict(to='REN', emo='surprised', post=.8)),
           ('REN', 'So you are. How silly of me.', dict(to='HARU', emo='fading_smile', post=.9)),
           ('TARO', 'You can have my bowl.', dict(to='REN', emo='smile')),
           ('REN', 'Thank you, Your Highness.', dict(to='TARO', emo='smile', hear='smile', post=1.2)), wide=None, every=9)
    s.amb(SEA, -4)
    s.music(HEARTH, -6, fade_in=1.5)
    return s


BOWL_AT = (1330, 918)


def s23():
    s = grave('S23', 'Nobody there', lua=2)
    s.who('REN', REN, 860, 1, KNEEL, V['REN'], hold=BIWA)
    s.who('KEN', KEN, 1190, -1, 'stand', V['KEN'])
    s.prop('HC-PRP-075', *BOWL_AT, z=14, scale=.64, goc=False, day_=.85, hoi=.8, t0='S1')
    s.place('Three nights later')
    s.tell('On the third night, the boy brought porridge to the graveyard. He was halfway there before he remembered.', 'FS', on=['REN', 'KEN'], cam=PUSH, do=[(0, 'KEN', 'emo', 'HC-MOT-061')], post=.4)
    s.talk(('KEN', 'Master? They have all gone. I only made it out of habit.', dict(emo='sad')),
           ('REN', 'Put it down by the smallest stone. Then come and sit by me.', dict(emo='calm')),
           ('KEN', 'But who are you playing for?', dict(emo='doubt')),
           ('REN', 'Tonight you can do the counting.', dict(emo='tender', post=1.2)), wide=None, every=9)
    s.amb(BUGS, -8)
    return s


def s24():
    s = grave('S24', 'How many are listening?', lua=2)
    s.who('REN', REN, 860, 1, KNEEL, V['REN'], hold=BIWA)
    s.who('KEN', KEN, 1050, 1, SIT, V['KEN'])
    s.prop('HC-PRP-075', *BOWL_AT, z=14, scale=.64, goc=False, day_=.85, hoi=.8, t1='S5')
    s.prop('HC-PRP-075', *BOWL_AT, z=14, scale=.64, goc=False, day_=0., hoi=0., t0='S5')
    s.shot('MS', on=['REN', 'KEN'], lines=[('REN', 'She said: there is a city under the waves, too.', dict(tone='quiet', wait=3.4))], do=play(s, 0), post=1.)
    s.shot('AT', at=(1330, 830, 2.8), dur=4.4, sfx=[(1.2, SILK, 8)])
    s.shot('CU', on='REN', lines=[('REN', 'How many people can you hear breathing?', dict(tone='quiet', wait=.6))], do=[(0, 'REN', 'look', 'KEN')], post=.5)
    s.shot('MCU', on='KEN', lines=[('KEN', 'Two. You, and me.', dict(tone='quiet', wait=.8)), ('REN', 'And how many are listening?', dict(tone='quiet', wait=.8))], do=[(0, 'KEN', 'emo', 'HC-MOT-061'), ('L1e+.6', 'KEN', 'look', (1330, 840)), ('L1e+1.', 'KEN', 'emo', 'HC-MOT-059')], post=2.6)
    s.talk(('KEN', 'Master. How long have you known?', dict(tone='quiet', emo='afraid')),
           ('REN', 'Since the first night. Twenty-three breathing, and twenty-four listening.', dict(tone='quiet', emo='calm', post=.7)), wide=None, every=9)
    s.shot('AT', at=(1330, 830, 2.8), dur=3.4, sfx=[(.6, BOWL, -4)])
    s.shot('MCU', on=['REN', 'KEN'], lines=[('REN', 'I did not like to say so. I was afraid it would frighten the ghosts.', dict(tone='quiet', wait=.6))], do=[(0, 'REN', 'emo', 'HC-MOT-052'), (0, 'KEN', 'look', (1330, 880))], post=2.)
    s.music(LUTE, -4, t1='S0e', fade_in=.3)
    return s.cut('ripple')


def s25():
    s = Sc('S25', 'The second song', 'HC-BG-052', 'cq_dem_vay', 'outdoor', bg_opts=dict(troi='dem', lua=5))
    s.who('REN', REN, 790, 1, KNEEL, V['REN'])
    s.who('KEN', KEN, 1040, -1, KNEEL, V['KEN'], hold=BIWA)
    s.tell(['Kenji got the second lute. The one that was nearly new.', 'And across the strait, somebody lit a cooking fire. Then there were two. Then there was a village.'], 'WS', at=(960, 540, 1.05), cam=PUSH, post=.5)
    s.talk(('KEN', 'He asked her, where are we going, and she said', dict(emo='doubt')),
           ('REN', 'Slowly. It has to be slow, there.', dict(emo='calm', post=.4)),
           ('KEN', 'Why?', dict(emo='doubt')),
           ('REN', 'Because somebody is listening.', dict(tone='quiet', emo='smile', post=1.)), wide=None, every=9)
    s.shot('WS', at=(960, 560, .97), cam=PULL, lines=[('KE', 'In 1371, a blind master had the whole story written down, word for word. It is still sung. And they still slow down there.', dict(wait=1.4))], do=[(.5, 'KEN', 'gesture', PLAY), (8., 'KEN', 'gesture', PLAY)], dur=25., post=8.)
    s.text('THE END', 'E-6.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(SEA, -3)
    return s


def film():
    scenes = dress([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25)], KIEU)
    for s in scenes:                                                       # as a "ghost" the child wears a cut-down court dress, not the straw hat
        if s.d['id'] in ('S6', 'S20', 'S21'):
            s.d['shots'][0]['do'] = [d for d in s.d['shots'][0]['do'] if not (d[1] == 'TARO' and d[2] == 'set')]
    return make('MED-03', 'Twenty-Four Listeners', scenes, voices=dict(HARU=V['HARU'], MAN=V['MAN']), score=[dict(id=LUTE, t0='S25', t1='S25e', gain=1, fade_in=2., fade_out=3.)],
                chapters=[('The court under the water', 'S1'), ('An invitation at midnight', 'S3'), ('Porridge with onions', 'S5'), ('A captain who counts', 'S8'), ('The same story, eyes closed', 'S10'), ('Lessons for ghosts', 'S13'), ('The boy opens one eye', 'S15'), ('The battle in the graveyard', 'S18'), ('Dawn on the strait', 'S22')])


THUMB = dict(scene='S4', at=9.6, text='WHO IS|LISTENING?', side='left', zoom=1.2, dx=190, dy=-10)

SEO = dict(
    title='The Blind Musician Who Played for Ghosts Every Night (Japan, 1355)',
    alt_titles=['Twenty-Four Listeners: A Ghost Story From Medieval Japan', 'Ghosts Asked Him to Play in the Graveyard. He Said Yes.'],
    description="""Japan, about 1355. In a temple above the strait of Dan-no-ura lives a blind musician named Ren. A hundred and seventy years earlier, a whole royal court drowned in the water below. Ren sings the story of that battle for his supper.

Then one night a woman in white comes to the temple door. Her master, she says, wishes to hear the song. She leads Ren to the graveyard, and an audience is waiting for him between the stones.

The boy who sweeps the temple is terrified. The abbot wants to save him. A captain of soldiers wants to search the graves. And Ren keeps going back, night after night, because he has heard something that nobody else has noticed.

This animated historical short film tells the same nights twice: first as a frightened boy sees them, then as a blind man hears them.

The background is real. The battle of Dan-no-ura ended the Heike clan in 1185, and the child emperor Antoku was lost there. Blind lute players called biwa hoshi sang the story for centuries, partly to comfort the dead. The film turns around an old Japanese folk tale about a blind musician and the ghosts who call him.

Ren, Haru, Kenji, Captain Gonza and the village are invented.

How many listeners did you count? Tell us in the comments.""",
    keywords=['japanese ghost story', 'heike', 'dan no ura', 'biwa hoshi', 'medieval japan', 'tale of the heike', 'historical short film', 'stickman animation', 'middle ages', 'ghost story', 'japanese folklore', 'hoichi the earless', 'animated history', 'japanese history', 'mystery short film'],
    hashtags=['#History', '#Japan', '#GhostStory', '#Animation'],
    playlist='Stickman Historical Cinema: The Middle Ages',
    pinned_comment='Watch the smallest stone again. How many times do you hear the wet silk before the last scene?',
)
