"""The Rice Experts. English film from historical/films/WW2-02.film.txt. A comedy with a cost: the lie is theirs, the job title was given to them."""
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

CHR = {k: f'HC-CHR-{n:03d}' for k, n in dict(TAN=110, VINH=10, BAY=138, LAN=148, HAI=9, HAY=92, BLANC=111, ODILE=95, VICENTE=112, OFFICER=11, PAPER=5, OFFICIAL=157, FARMER=93, INSPECTOR=136).items()}
V = dict(TAN='EN-03', VINH='EN-04', BAY='EN-12', LAN='EN-10', BLANC='EN-09', ODILE='EN-25', VICENTE='EN-02', OFFICER='EN-08', PAPER='EN-05', OFFICIAL='EN-15', FARMER='EN-16', INSPECTOR='EN-06')
BOARD, SEEDLING, HORSE = 'HC-PRP-089', 'HC-PRP-088', 'HC-PRP-124'
MUDDY, PLANT, MARCH, HAIRCUT, SALUTE, SWEAT, LAUGH = (f'HC-MOT-{n}' for n in (105, 106, 155, 182, 193, 231, 223))
MUD, FROGS, WIND, BIRDS, DRIP, SNORT, CLINK, STAMP, NIGHT, WATER, FIRE = (f'HC-SFX-{n:03d}' for n in (86, 107, 2, 112, 18, 116, 126, 7, 21, 109, 131))
SQUEEZE, QUIET, SNEAK, EMPTY, LIGHT, END = 'HC-MUS-045', 'HC-MUS-066', 'HC-MUS-067', 'HC-MUS-069', 'HC-MUS-068', 'HC-MUS-070'
SPAIN = ['HC-CHR-093', 'HC-CHR-126', 'HC-CHR-097', 'HC-CHR-102', 'HC-CHR-130']


class S(Sc):
    """Lan is one figure of a set: the first shot of every scene picks him."""
    def shot(self, *a, do=(), **k):
        if 'LAN' in self.d['cast'] and not getattr(self, 'picked', False):
            self.picked = True
            do = [(-1, 'LAN', 'set', {'kieu': '3'}, dict(fade=.01)), *do]
        return super().shot(*a, do=do, **k)

    def put(self, key, x, face=1, base='stand', **k):
        return self.who(key, CHR[key], x, face, base, V.get(key), **k)


def field(id, title, look='cq_som_mai', season='xuan', time='sang', horse=False, **o):
    return S(id, title, 'HC-BG-087', look, 'outdoor', bg_opts=dict(mua=season, gio=time, ngua_=horse, **o))


def stable(id, title, look='ww1_lan_dem', time='dem', **o):
    return S(id, title, 'HC-BG-088', look, 'hut', bg_opts=dict(gio=time, **o))


def kitchen(id, title, look='ww1_lan_dem'):
    return S(id, title, 'HC-BG-031', look, 'room', bg_opts=dict(hoc=False, meo=False))


def s1():
    s = S('S1', 'Who knows rice', 'HC-BG-002', 'ww1_ben_cang', 'yard', bg_opts=dict(tuyet=False))
    s.put('OFFICER', 520, 1)
    for k, x in (('TAN', 850), ('VINH', 1060), ('BAY', 1270), ('HAI', 1440), ('HAY', 1590), ('LAN', 1760)):
        s.put(k, x, -1, 'cold')
    s.tell('In the autumn of 1941, in a labour camp near Marseille, an officer asked a simple question.', 'WS', on=['OFFICER', 'LAN'], cam=PUSH)
    s.shot('MCU', on='OFFICER', lines=[('OFFICER', 'Who here knows how to grow rice? There is food. There is straw to sleep on.', dict(wait=.3))], do=[(0, 'OFFICER', 'look', 'TAN')], post=.3)
    s.hush('MS', ['VINH', 'BAY'], 2.2, do=[(.3, 'VINH', 'look', 'TAN'), (.3, 'BAY', 'look', 'TAN')])
    s.shot('MCU', on='TAN', lines=[('TAN', 'Me! Three generations in rice!', dict(wait=.3))], do=[(0, 'TAN', 'base', 'HC-MOT-016'), (0, 'TAN', 'gesture', 'HC-MOT-196'), ('L0', 'TAN', 'emo', 'HC-MOT-063')], post=.2)
    s.talk(('VINH', "You're a barber.", dict(tone='quiet', emo='doubt', do=[(0, 'TAN', 'face', 1)])),
           ('TAN', "Hair, rice. When it's long, you cut it.", dict(tone='quiet', emo='smile', post=.6)), wide=None, group=['VINH', 'TAN'])
    s.tell(['Six hands went up. Not one of those men had ever planted rice in his life.', 'By the next summer, half of the officials in the south of France would be taking notes.'], 'WS', on=['OFFICER', 'LAN'], do=[(.3, k, 'gesture', 'HC-MOT-196') for k in ('VINH', 'BAY', 'HAI', 'HAY', 'LAN')], post=1.6)
    s.card('THE RICE EXPERTS', 'A story of the Second World War', 'S6+1.2', 'E-.3')
    s.amb('HC-SFX-002', -2).amb('HC-SFX-031', -9)
    s.music(SQUEEZE, -4, t0='S3', fade_in=1.)
    return s.cut('page')


def s2():
    s = S('S2', 'Occupation', 'HC-BG-004', 'ww1_van_phong', 'office')
    s.put('OFFICER', 860, 1, 'sit_table', y=805)
    s.put('LAN', 1730, -1)
    s.put('VINH', 1480, -1)
    s.put('BAY', 1480, -1, hidden=True)
    s.put('TAN', 1480, -1, hidden=True)
    s.tell(['Twenty thousand men had been shipped from Indochina to work in France when the war began. Then France lost, and nobody shipped them back.', 'Now the country was hungry, and somebody in an office had an idea. They are from Vietnam. They must know rice.'], 'WS', on=['OFFICER', 'LAN'], cam=PUSH, sfx=[(7., STAMP, -4)])
    s.tell('Lan was the interpreter. His French was perfect. He used it to lie.', 'MCU', on='LAN', do=[(0, 'LAN', 'look', 'OFFICER')], post=.3)
    s.shot('MS', on=['VINH', 'LAN'], lines=[('VINH', 'I make suits.', dict(wait=.3)), ('LAN', 'He repairs the banks of the fields. He is very good with a seam.', dict(wait=.5))], do=[(0, 'VINH', 'look', 'OFFICER'), ('L1', 'VINH', 'look', 'LAN'), ('L1+1', 'VINH', 'emo', 'HC-MOT-059')], sfx=[('L1e+.2', STAMP, 0)], post=.6)
    s.shot('MS', on=['BAY', 'LAN'], lines=[('BAY', 'I catch fish.', dict(wait=.3)), ('LAN', 'This gentleman is in charge of water.', dict(wait=.5))], do=[(-.4, 'VINH', 'hide'), (-.4, 'BAY', 'show'), (0, 'BAY', 'look', 'OFFICER')], sfx=[('L1e+.2', STAMP, 0)], post=.6)
    s.shot('MS', on=['TAN', 'LAN'], lines=[('TAN', 'I cut hair.', dict(wait=.3)), ('LAN', 'And he is the professor.', dict(wait=.9))], do=[(-.4, 'BAY', 'hide'), (-.4, 'TAN', 'show'), (0, 'TAN', 'look', 'OFFICER'), ('L1e', 'TAN', 'emo', 'HC-MOT-052')], sfx=[('L1e+.3', STAMP, 2)], post=1.)
    s.amb('HC-SFX-020', -3)
    return s.cut('curtain')


def s3():
    s = field('S3', 'It is in your blood', 'cq_ngay_gio', 'thu', 'sang', lua='khong')
    s.put('BLANC', 1100, -1)
    s.put('ODILE', 1420, -1)
    for k, x in (('TAN', 780), ('VINH', 560), ('LAN', 380), ('BAY', 190), ('HAI', 40)):
        s.put(k, x, 1)
    s.tell('Monsieur Blanc owned seventy-five acres of salt and mud in the Camargue. He had read one book about rice, and he was in love.', 'WS', on=['LAN', 'ODILE'], cam=SLIDE, do=[(0, 'BLANC', 'emo', 'HC-MOT-052')])
    s.talk(('BLANC', 'Gentlemen! My experts! Rice is in your blood!', dict(emo='smile', act='give')),
           ('VINH', "The only thing in my blood is soup.", dict(emo='tired', tone='quiet', to='LAN')),
           ('LAN', 'He says he is honoured.', dict(emo='calm', to='BLANC', post=.5)), wide=None, group=['BLANC', 'LAN'])
    s.tell('His wife said nothing. She read the file, looked at each man, looked at his hands, and closed the file.', 'MCU', on='ODILE', do=[(0, 'ODILE', 'look', (560, 760)), (2.5, 'ODILE', 'look', (780, 820)), (4.5, 'ODILE', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='ODILE', lines=[('ODILE', 'Which one is good with a seam? My husband has a hole under his arm.', dict(wait=.4))], do=[(0, 'ODILE', 'look', 'VINH')], post=.4)
    s.hush('CU', 'VINH', 1.8, emo=SWEAT)
    s.amb(WIND, -4).amb(BIRDS, -4)
    s.music(SQUEEZE, -3, fade_in=1.)
    return s


def s4():
    s = stable('S4', 'The horse was not asked')
    s.put('VICENTE', 1130, 1)
    s.put('BAY', 420, 1, 'sit_floor')
    s.put('LAN', 640, 1)
    s.put('VINH', 860, -1)
    s.prop('HC-PRP-157', 1185, 700, z=8, sang=1.)
    s.tell(['They were to sleep in the stable. The horse was not asked.', 'The man who looked after her hung up a lamp, left them a dry blanket, and walked out in his rope shoes without making a sound.'], 'WS', on=['BAY', 'VICENTE'], cam=PUSH, do=[(5.5, 'VICENTE', 'move', 1980, dict(dur=5., gait='HC-MOT-023'))], post=.4)
    s.talk(('BAY', 'Is he mute?', dict(emo='doubt')),
           ('LAN', 'The lady of the house says so.'),
           ('VINH', 'Lucky man. Nobody can ask him what he does for a living.', dict(emo='tired', post=.5)),
           ('LAN', 'His name is Vicente. She says he does not understand much, either.', dict(emo='calm')),
           ('BAY', 'Then why did he hang the lamp exactly where the roof does not leak?', dict(emo='doubt', post=.9)), wide=None, group=['BAY', 'LAN', 'VINH'])
    s.amb(DRIP, -3).amb(SNORT, -5)
    return s


def s5():
    s = stable('S5', 'What do we know', ruong_rom=True)
    s.put('TAN', 700, 1)
    s.put('VINH', 960, -1)
    s.put('BAY', 1200, -1)
    s.put('LAN', 460, 1)
    s.tell('That night they made a small rice field out of straw, and put together everything they knew.', 'WS', on=['LAN', 'BAY'], cam=PUSH, do=[(0, 'TAN', 'look', (900, 880))])
    s.talk(('TAN', 'First, water. Second, manure. Third, hard work. Fourth, good seed. That is the proverb. What comes next?', dict(emo='firm', act='HC-MOT-202')),
           ('VINH', 'Nothing. That was all of it.', dict(emo='worried')),
           ('BAY', "That's plenty. I'll do water.", dict(emo='smile', frame='MCU')),
           ('LAN', 'I once read a whole book about a rice field.', dict(emo='calm', to='TAN', frame='MCU')),
           ('TAN', 'Good! What does it say?', dict(emo='smile', to='LAN', frame='CU')),
           ('LAN', 'They get married in the end.', dict(to='TAN', frame='CU', hear='fading_smile', post=1.)), wide=None, group=['TAN', 'VINH', 'BAY', 'LAN'])
    s.amb(NIGHT, -5).amb(SNORT, -8)
    s.music(LIGHT, -5, fade_in=1.)
    return s.cut('rice')


def s6():
    s = field('S6', 'Testing the soil', 'cq_ngay_gio', 'xuan', 'sang')
    s.put('BLANC', 1390, -1)
    s.put('PAPER', 1610, -1, hold={'n': 'HC-PRP-002'})
    s.put('LAN', 1180, -1)
    for k, x in (('TAN', 680), ('BAY', 500), ('HAI', 320), ('VINH', 140)):
        s.put(k, x, 1, y=822, scale=.9, z=-20)
    s.tell(['Spring, 1942. Monsieur Blanc invited a reporter to watch the experts sow.', 'They came in step, like a parade. It was beautiful. Everything about it was wrong.'], 'WS', at=(960, 640, 1.12), cam=SLIDE,
           do=[(0, k, 'move', x, dict(dur=9., gait=MARCH)) for k, x in (('TAN', 1000), ('BAY', 860), ('HAI', 720), ('VINH', 440))], sfx=[(.5, MUD, 0)])
    s.shot('MS', at=(520, 640, 2.1), dur=3.6, sfx=[(.6, MUD, 3)], do=[(.1, 'VINH', 'base', MUDDY), (2.6, 'VINH', 'emo', 'HC-MOT-059')])
    s.talk(('PAPER', 'What is that one doing?', dict(emo='doubt', to='LAN')),
           ('LAN', 'Testing the soil.', dict(to='PAPER')),
           ('PAPER', 'With his... behind?', dict(emo='surprised', to='LAN')),
           ('LAN', 'It is more precise.', dict(emo='firm', to='PAPER', post=.2)), wide='MS', group=['LAN', 'PAPER'])
    s.shot('CU', on='BLANC', lines=[('BLANC', 'Write that down! Write that down!', dict(wait=.2))], do=[(0, 'BLANC', 'face', 1), (0, 'BLANC', 'look', 'PAPER'), (0, 'BLANC', 'emo', 'HC-MOT-240')], post=.9)
    s.amb(BIRDS, -4).amb(FROGS, -7)
    s.music(SQUEEZE, -3, fade_in=.6)
    return s


def s7():
    s = field('S7', 'As flat as a mirror', 'ww1_binh_minh', 'xuan', 'sang', lua='khong')
    s.put('TAN', 700, 1)
    s.put('BAY', 960, -1)
    s.put('VINH', 1220, -1)
    s.tell(['The newspaper said that the Orient had a wisdom of its own. The field said something else. It looked as if cows had been fighting in it.', 'In the morning it was as flat as a mirror, and the water was exactly one hand deep.'], 'WS', at=(960, 600, 1.05), cam=PUSH, post=.7)
    s.talk(('TAN', 'Who got up in the night?', dict(emo='doubt')),
           ('BAY', 'I did. I had to pee.', dict(emo='calm')),
           ('TAN', 'You pee, and a whole field goes flat?', dict(emo='doubt')),
           ('VINH', 'Maybe it was our ancestors.', dict(emo='afraid', to='TAN')),
           ('TAN', 'My ancestors were barbers.', dict(emo='firm', to='VINH')),
           ('VINH', 'Then maybe it was his ancestors.', dict(emo='doubt', to='BAY', post=.8)), wide='MS', group=['TAN', 'BAY'])
    s.amb(FROGS, -4).amb(BIRDS, -6)
    s.music(SNEAK, -6, fade_in=1.5)
    return s


def s8():
    s = field('S8', 'Size forty-one', 'cq_som_mai', 'xuan', 'sang', horse=True)
    s.put('VINH', 760, 1, 'squat')
    s.put('TAN', 1040, -1)
    s.put('BAY', 1290, -1)
    s.tell('And the morning after that, it happened again. This time somebody had left footprints on the bank. Vinh measured them properly.', 'WS', at=(1060, 680, 1.35), cam=PUSH, do=[(0, 'VINH', 'look', (900, 900)), (0, 'TAN', 'look', (900, 900))])
    s.talk(('VINH', 'Size forty-one. Rope soles. This ghost wears shoes.', dict(emo='surprised')),
           ('TAN', 'Then it is a French ghost. Ours never had any.', dict(emo='doubt')),
           ('BAY', 'And it understands water. That puts it ahead of us.', dict(emo='smile', to='TAN')),
           ('TAN', 'Nobody tells the boss. If he asks, we get up early.', dict(emo='firm', to='VINH', post=.5)), wide=None, group=['VINH', 'TAN'])
    s.tell('The white horse stopped chewing, and looked towards the stable.', 'WS', at=(1330, 700, 1.7), post=1.)
    s.amb(BIRDS, -4).amb(SNORT, -4, 'S4')
    return s


def s9():
    s = field('S9', 'Rice or grass', 'cq_ngay_gio', 'he', 'sang')
    s.put('TAN', 820, 1, hold={'n': (SEEDLING, dict(chi='ma'))})
    s.put('VINH', 560, 1)
    s.put('VICENTE', 1950, -1)
    s.tell('By May everything was green. The rice was coming up. So was the grass. Nobody could tell which was which.', 'WS', at=(760, 690, 1.45), cam=PUSH)
    s.shot('MS', on=['VINH', 'TAN'], lines=[('VINH', 'Tan, is this rice, or is it grass?', dict(wait=.2)), ('TAN', 'Grass. Obviously.', dict(wait=.3))], do=[(0, 'VINH', 'look', (870, 700)), (0, 'TAN', 'face', -1), ('L1', 'TAN', 'emo', 'HC-MOT-063')], post=.2)
    s.shot('WS', at=(960, 690, 1.45), dur=4.4, do=[(0, 'TAN', 'face', 1), (0, 'VICENTE', 'move', 1240, dict(dur=2.6)), (1., 'TAN', 'look', 'VICENTE'), (2.7, 'VICENTE', 'look', 'TAN'), (2.8, 'VICENTE', 'gesture', 'HC-MOT-037')], sfx=[(1., SNORT, -6)])
    s.shot('MCU', on='TAN', dur=1.8, do=[(.1, 'TAN', 'emo', SWEAT)])
    s.shot('MS', on=['VINH', 'TAN'], lines=[('TAN', "Watch the mute fellow's face. If he winces, it was rice.", dict(wait=.3, tone='quiet'))], do=[(0, 'TAN', 'drop', 'n'), (0, 'TAN', 'face', -1), (0, 'TAN', 'look', 'VINH')], post=.8)
    s.amb(BIRDS, -4).amb(FROGS, -8)
    s.music(LIGHT, -5, fade_in=1.)
    return s.cut('egrets')


def s10():
    s = field('S10', 'Do not cut at night', 'cq_ngay_gio', 'he', 'sang')
    s.put('TAN', 760, 1)
    s.put('LAN', 1010, 1)
    s.put('OFFICIAL', 1300, -1)
    s.put('OFFICER', 1500, -1)
    s.put('PAPER', 1690, -1, hold={'n': 'HC-PRP-002'})
    s.put('BLANC', 500, 1)
    s.tell('In June, a delegation came to learn. Tan spoke for ten minutes about the only thing he knew.', 'WS', at=(1090, 680, 1.4), cam=PUSH)
    s.shot('MS', on=['TAN', 'LAN'], lines=[('TAN', 'First, look at the shape of the head. Where it is thick, you thin it. Where it is thin, leave it alone.', dict(wait=.3)), ('LAN', 'He is speaking about the density of the plants.', dict(wait=.4))], do=[(0, 'TAN', 'look', 'OFFICIAL'), ('L0', 'TAN', 'gesture', 'HC-MOT-030'), ('L1', 'LAN', 'look', 'OFFICIAL')], post=.3)
    s.shot('MCU', on='OFFICIAL', dur=1.7, do=[(0, 'OFFICIAL', 'look', 'TAN'), (.2, 'OFFICIAL', 'gesture', 'HC-MOT-038')])
    s.shot('MS', on=['TAN', 'LAN'], lines=[('TAN', 'And never cut when the customer is falling asleep.', dict(wait=.3)), ('LAN', 'Never drain the field at night.', dict(wait=.6))], do=[('L0', 'TAN', 'emo', 'HC-MOT-063'), ('L1', 'LAN', 'look', 'OFFICIAL')], post=.3)
    s.shot('MS', on=['LAN', 'OFFICIAL'], lines=[('OFFICIAL', 'And what is the little instrument in his pocket?', dict(wait=.2)), ('LAN', 'The comb? That is for the young plants, sir. Each one is done by hand.', dict(wait=.6))], do=[(0, 'OFFICIAL', 'look', 'LAN'), (0, 'LAN', 'look', 'OFFICIAL')], post=.4)
    s.shot('MCU', on='OFFICIAL', lines=[('OFFICIAL', 'How profound.', dict(wait=.6))], do=[(0, 'OFFICIAL', 'look', 'TAN'), ('L0', 'OFFICIAL', 'emo', 'HC-MOT-062')], sfx=[('L0e+.2', 'HC-SFX-151', -2)], post=1.4)
    s.amb(BIRDS, -5)
    s.music(SQUEEZE, -2, fade_in=1.)
    return s


def s11():
    s = field('S11', 'Catching a ghost', 'cq_dem_vay', 'he', 'dem')
    s.put('VICENTE', 1190, 1, 'squat', y=842, z=-16)
    for k, x in (('TAN', 640), ('VINH', 420), ('BAY', 230)):
        s.put(k, x, 1, 'squat')
    s.tell('They had to know. So one night in July, the rice experts lay down in the reeds to catch a ghost.', 'WS', at=(720, 690, 1.45), cam=PUSH, post=.3)
    s.tell('He was quick. He mended the bank with his hands, in the dark, and hardly touched the water.', 'MS', on='VICENTE', do=[(0, 'VICENTE', 'look', (1290, 900))], post=.6)
    s.shot('MS', on=['TAN', 'VICENTE'], dur=2.2, do=[(0, 'TAN', 'move', 890, dict(dur=1.4)), (0, 'TAN', 'base', 'HC-MOT-016'), (.3, 'VINH', 'move', 640, dict(dur=1.6)), (.3, 'VINH', 'base', 'HC-MOT-016'), (.4, 'BAY', 'base', 'HC-MOT-016'), (1., 'VICENTE', 'base', 'HC-MOT-016'), (1., 'VICENTE', 'face', -1), (1.2, 'VICENTE', 'look', 'TAN')], sfx=[(.4, MUD, 0)])
    s.shot('CU', on='VICENTE', lines=[('VICENTE', 'You are too loud. The rice is trying to sleep.', dict(wait=1.4, tone='quiet'))], do=[(0, 'VICENTE', 'look', 'TAN')], post=.8)
    s.shot('MCU', on='VINH', lines=[('VINH', 'The ghost can talk!', dict(wait=.1))], do=[(0, 'VINH', 'emo', 'HC-MOT-059')], post=.4)
    s.talk(('VICENTE', 'Tell me something. Has any one of you ever grown rice?', dict(emo='doubt')),
           ('TAN', 'I have.', dict(emo='firm')),
           ('VICENTE', 'Apart from you.', dict(emo='calm', wait=.6, post=1.)),
           ('TAN', 'Then no.', dict(emo=SWEAT, tone='quiet', post=.9)), wide=None, group=['VICENTE', 'TAN'])
    s.amb(FROGS, -1).amb(NIGHT, -4)
    s.music(SNEAK, -4, t1='S3', fade_in=1.5)
    return s.cut('match')


def s12():
    s = stable('S12', 'A trade for a quiet man')
    s.put('VICENTE', 1060, -1)
    s.put('LAN', 780, 1)
    s.put('TAN', 540, 1)
    s.put('BAY', 1330, -1, 'sit_floor')
    s.prop('HC-PRP-157', 925, 896, z=6, sang=1.)
    s.shot('MS', on=['LAN', 'VICENTE'], cam=PUSH, lines=[('VICENTE', 'I have not talked this much in three years. My jaw hurts.', dict(wait=.6))], do=[(0, 'VICENTE', 'look', 'LAN'), (0, 'LAN', 'look', 'VICENTE'), ('L0e-1', 'VICENTE', 'emo', 'HC-MOT-052')], post=.4)
    s.tell(['His name was Vicente. His family had grown rice for ever, beside a lagoon near Valencia. Then Spain had its own war, and he ran.', 'In France, any foreign man with papers could be put into a labour company. A mute with no papers was just part of the horse.'], 'MCU', on='VICENTE', do=[(0, 'VICENTE', 'emo', 'HC-MOT-054'), (6., 'VICENTE', 'look', (1300, 700))], post=.4)
    s.talk(('LAN', 'Then why take the risk? Why help us?', dict(emo='doubt')),
           ('TAN', "We could have told somebody.", dict(emo='worried', to='VICENTE')),
           ('VICENTE', 'Who? You would have to explain what you were doing in the reeds.', dict(emo='smile', to='TAN')),
           ('LAN', 'I mean it. Why?', dict(emo='firm', to='VICENTE')),
           ('VICENTE', "I'm not helping you. I'm helping the rice.", dict(emo='calm', frame='CU', wait=.6)),
           ('VICENTE', 'It never did anything to anybody.', dict(emo='tender', frame='CU', post=1.2)), wide=None, group=['LAN', 'VICENTE'])
    s.amb(NIGHT, -4).amb(SNORT, -6).amb(DRIP, -7)
    s.music(QUIET, -3, fade_in=2.)
    return s


def s13():
    s = field('S13', 'Night school', 'cq_dem_vay', 'he', 'dem')
    s.put('VICENTE', 1220, -1)
    s.put('VINH', 960, 1, PLANT, y=846, z=-14)
    s.put('TAN', 700, 1, PLANT, y=842, z=-16)
    s.put('BAY', 510, 1)
    s.tell('So there was a second school. At night, Vicente taught the experts.', 'WS', at=(850, 690, 1.45), cam=PUSH)
    s.talk(('VICENTE', 'Back low. Light hands. The tailor is the best of you.', dict(emo='firm', to='VINH')),
           ('VINH', "It's only stitching. The mud is the cloth.", dict(emo='smile', to='VICENTE')),
           ('BAY', 'And me?', dict(emo='smile', to='VICENTE')),
           ('VICENTE', 'You stand still. The water copies you.', dict(emo='smile', to='BAY', post=.6)), wide='MS', group=['VICENTE', 'VINH'])
    s.amb(FROGS, -3).amb(WATER, -6)
    s.music(SQUEEZE, -6, fade_in=1.5)
    return s


def s13b():
    s = field('S13B', 'Day school', 'cq_ngay_gio', 'he', 'sang')
    s.put('BLANC', 1220, -1)
    s.put('VINH', 960, 1, PLANT, y=846, z=-14)
    s.put('TAN', 700, 1)
    s.put('BAY', 510, 1)
    s.put('VICENTE', 1650, -1)
    s.tell(['By day, the experts taught Monsieur Blanc.', 'And somewhere in that summer, without anyone noticing the day, it stopped being a lie.'], 'WS', at=(1080, 690, 1.35), do=[(1., 'BLANC', 'gesture', 'HC-MOT-038')])
    s.shot('MCU', on='TAN', lines=[('TAN', 'Back low. Light hands.', dict(wait=.4))], do=[(0, 'TAN', 'look', 'BLANC'), (0, 'TAN', 'emo', 'HC-MOT-063')], post=.2)
    s.hush('MCU', 'VICENTE', 2.4, emo='smile', do=[(0, 'VICENTE', 'look', 'TAN')])
    s.amb(BIRDS, -4)
    s.music(SQUEEZE, -3)
    return s.cut('page')


def s14():
    s = kitchen('S14', 'Fifty francs')
    s.put('TAN', 700, 1)
    s.put('BLANC', 960, -1)
    s.put('ODILE', 1440, -1)
    s.tell('Monsieur Blanc was proud of one thing above all. He paid fifty francs a day for every man.', 'WS', on=['TAN', 'ODILE'], cam=PUSH)
    s.tell('He paid it to the labour office. One evening, Tan showed him how much of it had arrived.', 'MS', on=['TAN', 'BLANC'], do=[(1.5, 'TAN', 'gesture', 'HC-MOT-028'), (3.5, 'BLANC', 'look', (800, 780)), (4.2, 'BLANC', 'emo', 'HC-MOT-053')], sfx=[(4.6, 'HC-SFX-148', 0)], post=1.2)
    s.talk(('BLANC', 'But I signed the paper! Fifty!', dict(emo='surprised')),
           ('TAN', 'Yes, sir. The paper is very well fed.', dict(emo='calm', post=.7)), wide=None)
    s.shot('MCU', on='ODILE', lines=[('ODILE', 'From tomorrow, they eat at this table. That does not need a signature.', dict(wait=.7))], do=[(0, 'ODILE', 'look', 'BLANC'), ('L0', 'ODILE', 'emo', 'HC-MOT-063')], post=.9)
    s.amb('HC-SFX-020', -4).amb(FIRE, -8)
    return s


def s15():
    s = field('S15', 'High or low, sir', 'med_lang_chieu', 'thu', 'chieu', lua='chin')
    s.put('TAN', 900, 1)
    s.put('VINH', 690, 1)
    s.put('BAY', 530, 1)
    s.put('VICENTE', 1320, -1)
    s.put('LAN', 330, 1)
    s.tell(['September, 1942. It was gold, all the way to the sky.', 'They stood on the bank with their sickles, and looked at it. Nobody dared to go first. So Tan put his sickle down, and took out his scissors.'], 'WS', at=(860, 640, 1.25), cam=CRANE_DOWN, post=.6)
    s.shot('MCU', on='TAN', lines=[('TAN', 'And how would sir like it? High, or low?', dict(wait=1.3))], do=[(0, 'TAN', 'gesture', HAIRCUT), (0, 'TAN', 'look', (1010, 790)), ('L0', 'TAN', 'emo', 'HC-MOT-238')], sfx=[(.3, 'HC-SFX-136', 0)], post=.8)
    s.shot('MCU', on='VINH', lines=[('VINH', "I'm crying because of the dust. Is that clear?", dict(wait=.3))], do=[(0, 'VINH', 'emo', 'HC-MOT-055')], post=.5)
    s.shot('MCU', on='BAY', lines=[('BAY', "There'll be rice tonight. White rice. Real rice.", dict(wait=.3, tone='quiet'))], do=[(0, 'BAY', 'emo', 'HC-MOT-238')], post=1.)
    s.amb('HC-SFX-118', -4).amb(BIRDS, -6)
    s.music(QUIET, -2, fade_in=2.)
    return s


def s16():
    s = kitchen('S16', 'The bowl')
    s.put('VINH', 640, 1, 'sit_floor')
    s.put('VICENTE', 1040, -1, 'sit_floor')
    s.put('ODILE', 1480, -1)
    s.put('BLANC', 1250, -1, 'sit_floor')
    s.prop('HC-PRP-056', 840, 905, z=8, long_=None)
    s.tell(['The first bowl of rice in three years. Vicente put garlic in his. Monsieur Blanc tried chopsticks.', 'For once, nobody made a joke.'], 'WS', at=(1030, 660, 1.4), cam=PUSH, sfx=[(1., CLINK, -2)], post=1.4)
    s.talk(('VINH', 'It smells of my house.', dict(emo='tears', frame='CU', tone='quiet', wait=.8)),
           ('VICENTE', 'It smells of my house.', dict(emo='tears', frame='CU', tone='quiet', wait=.8, post=.8)), wide=None)
    s.shot('MCU', on='ODILE', lines=[('ODILE', "Then it is both. Eat, before it gets cold.", dict(wait=.5))], do=[(0, 'ODILE', 'look', (820, 760)), ('L0', 'ODILE', 'emo', 'HC-MOT-062')], post=1.4)
    s.amb(CLINK, -8).amb(FIRE, -7)
    s.music(EMPTY, -4, t0='S1', fade_in=2.)
    return s.cut('glow')


def s17():
    s = stable('S17', 'Just a customer', 'ww1_van_phong', 'ngay')
    s.prop('HC-PRP-006', 1062, z=-30)
    s.put('VICENTE', 1040, -1, 'sit_table', z=-20)
    s.put('TAN', 800, 1, HAIRCUT, z=10)
    s.put('LAN', 570, 1)
    s.put('INSPECTOR', 90, 1)
    s.tell(['That winter the inspectors came, looking for foreigners without papers.', 'There was no time to hide him. So Tan sat him on a box, took him by the nose, and began to shave.'], 'WS', at=(700, 660, 1.35), cam=PUSH, do=[(5., 'INSPECTOR', 'move', 290, dict(dur=2.6))], sfx=[(5., 'HC-SFX-039', 0)])
    s.shot('MCU', on='INSPECTOR', lines=[('INSPECTOR', 'Who is that?', dict(wait=.4))], do=[(0, 'INSPECTOR', 'look', 'TAN'), (0, 'INSPECTOR', 'emo', 'HC-MOT-061')])
    s.shot('MS', on=['TAN', 'VICENTE'], lines=[('TAN', 'A customer.', dict(wait=.6))], do=[(0, 'TAN', 'look', 'INSPECTOR')], post=.5)
    s.talk(('INSPECTOR', 'Are there any Spaniards on this farm?', dict(emo='firm')),
           ('LAN', 'One horse. She is extremely stubborn.', dict(emo='calm', do=[(0, 'LAN', 'face', -1)])),
           ('INSPECTOR', 'You find this funny.', dict(emo='angry', frame='CU', wait=.7, post=.5)),
           ('LAN', 'No, sir.', dict(emo='firm', frame='CU', wait=.8, post=1.1)), wide=None, group=['INSPECTOR', 'LAN'])
    s.amb(SNORT, -4).amb(WIND, -6)
    s.music(SNEAK, -2, fade_in=1.)
    return s.cut('door')


def s18():
    s = stable('S18', 'Dry shoes')
    s.put('VINH', 620, 1)
    s.put('TAN', 900, -1)
    s.put('VICENTE', 1190, -1)
    s.prop('HC-PRP-012', 330, z=6, giay='duoi')
    s.tell(['They did not take Vicente. They took Lan, for his tone of voice, and sent him back to the camp.', 'He had always kept his shoes dry. That week he had finally gone into the mud with the others. He had left the shoes behind.'], 'WS', at=(730, 670, 1.4), cam=PULL, post=.8)
    s.talk(('VINH', 'He said that somebody had to go, or they would keep on asking.', dict(emo='sad')),
           ('TAN', 'He never could leave a sentence alone.', dict(emo='fading_smile')),
           ('VICENTE', 'It should have been me.', dict(emo='sad', frame='CU', to='TAN')),
           ('TAN', "You're mute. How would you have talked back?", dict(emo='tender', frame='CU', to='VICENTE', do=[(0, 'TAN', 'face', 1)], post=1.4)), wide=None, group=['VINH', 'VICENTE', 'TAN'])
    s.amb(DRIP, -1).amb(NIGHT, -7)
    s.music(EMPTY, -3, fade_in=2.)
    return s


def s19():
    s = field('S19', 'Two years', 'cq_som_mai', 'he', 'sang')
    s.put('TAN', 860, 1)
    s.put('FARMER', 1160, -1)
    s.tell(['The next year other farms wanted rice too, and then others. They sent for the professor.', 'He did not wave his comb about any more. He bent down, picked up some earth, and smelled it.'], 'WS', at=(980, 670, 1.4), cam=SLIDE, do=[(7.5, 'TAN', 'gesture', 'HC-MOT-211')])
    s.talk(('TAN', 'This soil is salty. Fill it and drain it, twice. Then plant.', dict(emo='firm')),
           ('FARMER', 'Your family has been in rice for three generations, they tell me.', dict(emo='smile')),
           ('TAN', 'No. Two years.', dict(emo='smile', frame='CU', wait=.8, post=1.1)), wide=None)
    s.amb(WATER, -5).amb(BIRDS, -4)
    s.music(QUIET, -4, fade_in=1.5)
    return s.cut('match')


def s20():
    s = S('S20', 'The form', 'HC-BG-006', 'ww1_van_phong', 'office', bg_opts=dict(nguoi=False))
    s.put('BAY', 'quay-60', 1)
    s.put('VINH', 'quay-300', 1)
    s.put('TAN', 'quay-520', 1)
    s.put('HAI', 'quay-720', 1)
    s.put('OFFICER', 'trong', -1, y=800, z=-40)
    s.tell('May, 1945. The war in Europe was over. Outside, all of France was dancing. Inside, four men were asking for a ship.', 'WS', at=(1010, 600, 1.25), cam=PUSH, sfx=[(.2, 'HC-SFX-017', 0)])
    s.talk(('BAY', 'When can we go home?', dict(emo='smile')),
           ('OFFICER', 'Fill in this form.'),
           ('BAY', 'And then?', dict(emo='worried', frame='CU')),
           ('OFFICER', 'Then there is another form. We have run out of that one.', dict(post=.7)), wide=None, group=['BAY', 'OFFICER'])
    s.shot('MCU', on='VINH', lines=[('VINH', "I sewed flags for their parade all week. You'd think they could stitch me a ticket.", dict(wait=.4))], do=[(0, 'VINH', 'look', 'TAN'), (0, 'VINH', 'face', -1), ('L0', 'VINH', 'emo', 'HC-MOT-060')], post=.8)
    s.amb('HC-SFX-151', -9).amb('HC-SFX-179', -8)
    return s


def s21():
    s = kitchen('S21', 'By order', 'ww1_van_phong')
    s.put('BLANC', 960, -1, hold={'n': 'HC-PRP-002'})
    s.put('TAN', 700, 1)
    s.put('VINH', 480, 1)
    s.put('ODILE', 1220, -1)
    s.put('VICENTE', 1500, -1)
    s.tell('No ship came. An order came instead. Monsieur Blanc read it aloud, standing up.', 'WS', on=['VINH', 'VICENTE'], cam=PUSH)
    s.shot('MCU', on='BLANC', lines=[('BLANC', '"The experts from Indochina will now teach the growing of rice... to Spanish workers."', dict(wait=.4))], do=[(0, 'BLANC', 'gesture', 'HC-MOT-036'), (0, 'BLANC', 'emo', 'HC-MOT-063')], post=.5)
    s.shot('MS', on=['VINH', 'TAN'], dur=2.6, do=[(.2, 'TAN', 'look', 'VINH'), (.2, 'VINH', 'look', 'TAN'), (1.3, 'TAN', 'look', 'VICENTE'), (1.4, 'VINH', 'look', 'VICENTE')])
    s.shot('MCU', on='VICENTE', dur=2.6, do=[(0, 'VICENTE', 'gesture', 'HC-MOT-079'), (1.2, 'VICENTE', 'emo', SWEAT)])
    s.shot('CU', on='VICENTE', lines=[('VICENTE', 'Do I need to bring a notebook?', dict(wait=.8))], do=[(0, 'VICENTE', 'look', 'TAN'), ('L0', 'VICENTE', 'emo', 'HC-MOT-228')], post=1.3)
    s.amb('HC-SFX-020', -3)
    s.music(SQUEEZE, -4, t0='S2', fade_in=.5)
    return s


def s22():
    s = stable('S22', 'Pupil number one', 'ww1_van_phong', 'ngay')
    s.prop(BOARD, 460, z=-20, viet=.9, scale=1.1)
    s.put('TAN', 700, 1)
    s.put('VICENTE', 1010, -1)
    s.crowd(SPAIN, 7, 1190, 1860, 872, 905, ['HC-MOT-009', 'HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=7, emo=['HC-MOT-064', 'HC-MOT-061'], dim=.1)
    s.tell('Twelve Spaniards came to class. The first one through the door was Vicente. He sat at the front, and he put up his hand.', 'WS', on=['TAN', 'VICENTE'], cam=PUSH, do=[(4.5, 'VICENTE', 'gesture', 'HC-MOT-196')])
    s.talk(('TAN', 'Pupil Vicente. How do we test the soil?', dict(emo='firm')),
           ('VICENTE', 'With the behind, sir.', dict(emo='firm', wait=.6)),
           ('TAN', 'Because?', dict(emo='HC-MOT-228')),
           ('VICENTE', 'It is more precise.', dict(emo='HC-MOT-228', post=.3)), wide='MS')
    s.shot('MS', on=['TAN', 'VICENTE'], lines=[('TAN', 'Excellent. You pass.', dict(wait=.3))], do=[('L0e', 'TAN', 'gesture', LAUGH), ('L0e+.2', 'VICENTE', 'gesture', LAUGH)], sfx=[('L0e', 'HC-SFX-154', -4)], post=2.2)
    s.amb('HC-SFX-160', -6)
    s.music(SQUEEZE, -4, fade_in=1.)
    return s.cut('chalk')


def s23():
    s = kitchen('S23', 'The drawer')
    s.put('ODILE', 1010, -1)
    s.put('TAN', 720, 1)
    s.tell('On the last night of the course, Madame Odile opened a drawer, and took out the file from 1941.', 'WS', at=(900, 640, 1.4), cam=PUSH, sfx=[(3.4, 'HC-SFX-124', 0)])
    s.shot('MS', on=['TAN', 'ODILE'], lines=[('KE', 'There were two lists. One was in her handwriting. Farmer. Farmer. Farmer. The other list was older.', dict(wait=.3))], do=[(0, 'ODILE', 'gesture', 'HC-MOT-028'), (1., 'TAN', 'gesture', 'HC-MOT-036')], post=.2)
    s.shot('CU', on='TAN', lines=[('TAN', '"Barber. Tailor. Fisherman." You knew. From the first day.', dict(wait=.5))], do=[(0, 'TAN', 'look', (790, 700)), ('L0+2', 'TAN', 'look', 'ODILE'), ('L0+2', 'TAN', 'emo', 'HC-MOT-225')], post=.4)
    s.talk(('ODILE', "They wrote to warn me. I wrote back that they were mistaken.", dict(emo='calm')),
           ('TAN', 'But why?', dict(emo='doubt', tone='quiet')),
           ('ODILE', 'My husband needed experts. I needed men who were willing to learn.', dict(emo='tender', frame='CU', post=.6)),
           ('TAN', 'We ruined his first field.', dict(emo='worried')),
           ('ODILE', 'I know. I watched it from the kitchen. I have not laughed like that since the war began.', dict(emo='smile', post=.6)),
           ('TAN', 'And Vicente?', dict(emo='tender')),
           ('ODILE', 'He told me his trade the day he came. I told him mute was safer.', dict(emo='smile', frame='CU', post=1.4)), wide=None, group=['TAN', 'ODILE'])
    s.amb('HC-SFX-020', -2).amb(FIRE, -8)
    s.music(EMPTY, -5, t0='S1', fade_in=2.)
    return s.cut('mist')


def s24():
    s = S('S24', 'The last ship', 'HC-BG-009', 'ww1_ben_cang', 'outdoor', bg_opts=dict(hoi_huong=True))
    s.put('TAN', 1010, 1)
    s.put('LAN', 1290, -1)
    s.tell('For some of those men, the ship home took seven more years. Tan sailed in 1952. Somebody was waiting for him at the foot of the stairs.', 'WS', at=(1180, 620, 1.35), cam=PUSH)
    s.hush('CU', 'TAN', 1.8, emo='surprised', do=[(0, 'TAN', 'look', 'LAN')])
    s.talk(('LAN', 'You owe me a pair of dry shoes.', dict(emo='smile')),
           ('TAN', 'You should see what we did with them. We planted them.', dict(emo='HC-MOT-238')),
           ('LAN', 'I read about you in the camp. "The great professor of rice." I laughed until the guard came in.', dict(emo='smile')),
           ('TAN', 'You translated me very well.', dict(emo='smile')),
           ('LAN', 'What will you do at home?', dict(emo='smile')),
           ('TAN', 'Open a barber shop. And if they ask where I learned my trade, I will tell them. In a field.', dict(emo='smile')),
           ('LAN', "They'll say you are lying.", dict(emo='smile')),
           ('TAN', 'This time I am not.', dict(emo='tender', frame='CU', post=1.2)), wide='MS')
    s.amb('HC-SFX-110', -5).amb('HC-SFX-111', -6)
    s.music(QUIET, -4, fade_in=1.5)
    return s


def s25():
    s = S('S25', 'The rice is asleep', 'HC-BG-009', 'med_lang_chieu', 'outdoor', bg_opts=dict(cau=False))
    s.put('VICENTE', 640, 1, hold={'n': (SEEDLING, dict(chi='ma'))})
    s.put('VINH', 420, 1)
    s.tell('Vinh stayed, and opened a tailor shop. Vicente stayed with the rice. They came to wave, with the only flag they had.', 'WS', at=(760, 640, 1.4), cam=PUSH, do=[(1., 'VINH', 'gesture', 'HC-MOT-199')], sfx=[(.6, 'HC-SFX-012', -2)])
    s.shot('MCU', on='VICENTE', lines=[('VICENTE', "And don't drain it at night! The rice is asleep!", dict(wait=.4))], do=[(0, 'VICENTE', 'look', (1500, 500)), ('L0', 'VICENTE', 'emo', 'HC-MOT-238')], post=1.6)
    s.amb('HC-SFX-110', -5).amb('HC-SFX-111', -6)
    s.music(SQUEEZE, -3, fade_in=1.5)
    return s.cut('wave')


def s26():
    s = field('S26', 'It still grows there', 'med_lang_chieu', 'he', 'chieu', horse=True)
    s.put('VICENTE', 760, 1)
    s.tell(['Nearly all the rice that France grows today still comes from the Camargue.', 'It was started by men who were told they were experts, and had nobody to tell that they were not.'], 'WS', at=(980, 560, 1.05), cam=CRANE_UP, wait=.8, post=6.8)
    s.text('THE END', 'E-5', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-4.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(FROGS, -4).amb(BIRDS, -6)
    return s


def film():
    return make('WW2-02', 'The Rice Experts', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s13b, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)],
                score=[dict(id=END, t0='S26', t1='S26e', gain=0, fade_in=1.5, fade_out=3.)],
                chapters=[('Who knows how to grow rice?', 'S1'), ('Rice is in your blood', 'S3'), ('Testing the soil', 'S6'), ('A ghost in rope shoes', 'S8'), ('Six men in the reeds', 'S11'), ('The first harvest', 'S15'), ('The inspectors', 'S17'), ('By order', 'S21'), ('The drawer', 'S23')])


THUMB = dict(scene='S7', at=24.9, text='WHO FIXED|OUR FIELD?', side='left', zoom=1.1, dx=215, dy=30)
SEO = dict(
    title='They Lied About Knowing Rice. Someone Fixed It Every Night.',
    alt_titles=['The Rice Experts | An Animated WW2 Comedy That Really Happened (Almost)', 'A Barber, a Tailor and a Fisherman Fool the South of France'],
    description="""In 1941, a hungry barber in a French labour camp says he knows how to grow rice. He does not. Neither do the five men who raise their hands after him, and now a farmer in the Camargue has invited the newspapers to watch his experts at work.

They march into the mud and do everything wrong. But every morning, somebody has put the field right.

The Rice Experts is an animated short film about a strange true chapter of World War II: the Vietnamese workers who were shipped to France, left there after the defeat, and sent into the Camargue to bring back rice, because an office somewhere decided that they must know how.

The farm and the people in this film are fictional. The twenty thousand workers, the wages that never reached them, the first harvest of 1942 and the years they waited for a ship home are real.

A warm, funny story about a job nobody asked for, a ghost in rope shoes, and a friendship learned by hand.

New animated history stories on this channel. Subscribe if you like war stories about ordinary people.""",
    keywords=['ww2 story', 'world war 2 animation', 'animated short film', 'stickman animation', 'funny history', 'untold history', 'camargue rice', 'vietnamese workers in france', 'historical short film', 'wartime france',
              'animated history', 'stick figure film', 'true story ww2', 'second world war'],
    hashtags=['#WW2', '#AnimatedShortFilm', '#History', '#Stickman'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='What is the biggest thing you ever pretended to know, and then had to learn? Tell me below.')
