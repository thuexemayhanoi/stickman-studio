"""The Empty Frames. English film from historical/films/WW2-03.film.txt. The late turn is who the girl is; from there the question is whether anybody will tell."""
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

CHR = {k: f'HC-CHR-{n:03d}' for k, n in dict(CHIEF=106, VERA=113, MISHA=114, STEPAN=115, ZOYA=144, CADET=92, GIRL=149, WOMAN=134, MAN=97, KID=135, MUM=23, MATE=138, MATE2=9).items()}
V = dict(CHIEF='EN-06', VERA='EN-31', MISHA='EN-04', STEPAN='EN-16', ZOYA='EN-18', CADET='EN-11', WOMAN='EN-22', MAN='EN-02', KID='EN-28', MUM='EN-20', MATE='EN-12')
CADETS = ['HC-CHR-092', 'HC-CHR-097', 'HC-CHR-138']
CITY = ['HC-CHR-093', 'HC-CHR-097', 'HC-CHR-134', 'HC-CHR-102', 'HC-CHR-128', 'HC-CHR-015']
FRAMES, PEAR, TRAIN, LEDGER = 'HC-PRP-090', 'HC-PRP-091', 'HC-PRP-136', 'HC-PRP-105'
COUNT, PAINT = 'HC-MOT-107', 'HC-MOT-108'
HALL, WIND, METRO, HAMMER, PENCIL, GLASS, PAPER, SHOVEL, MURMUR, LAMP, TRAINS, SEA = ('HC-SFX-087', *(f'HC-SFX-{n:03d}' for n in (2, 171, 138, 145, 126, 5, 139, 31, 141, 170, 110)))
THEME, LOW, BED, SAD, WARM, LINK, END = 'HC-MUS-046', 'HC-MUS-067', 'HC-MUS-066', 'HC-MUS-069', 'HC-MUS-020', 'HC-MUS-078', 'HC-MUS-070'
AWAY = (2400, 560)                                   # Vera's eyes rest far off, never on the thing in front of her
FULL = ((-9., .66, .40), (-9., .18, .50), (-9., .66, .66), (-9., .45, .85))


class S(Sc):
    """The girl is one figure of a set: the first shot of every scene picks her yellow coat."""
    def shot(self, *a, do=(), **k):
        if 'GIRL' in self.d['cast'] and not getattr(self, 'picked', False):
            self.picked = True
            do = [(-1, 'GIRL', 'set', {'kieu': '3'}, dict(fade=.01)), *do]
        return super().shot(*a, do=do, **k)

    def put(self, key, x, face=1, base='stand', **k):
        return self.who(key, CHR[key], x, face, base, V.get(key), **k)

    def picture(self, loi=FULL, tan=999., t0=0., t1='E', ship=None):
        """The Garden by the Sea, painted inside the big frame of the gallery. The asset hides its boat behind the pear tree, so the ship is a small prop."""
        self.prop('HC-PRP-135', 950, 362, z=-35, scale=.13, rot=-3, khoi=.35, nuoc=False, den_=0., t0=ship or t0, t1=f'{t0}+.9' if tan < 99 else t1)
        return self.vfx('HC-VFX-051', 968, 353, z=-40, t0=t0, t1=t1, w=716, h=477, khung=False, loi=loi, tan=tan)

    def girl(self, x=812, y=578, hidden=True, t0=0., t1='E'):
        self.prop(PEAR, x + 37, y - 62, z=-29, scale=.33, held=True, t0=t0, t1=t1)
        return self.who('GIRL', CHR['GIRL'], x, 1, y=y, z=-30, scale=.62, hidden=hidden)

    def eyes(self, t0, t1, near=(900, 520), r0=1150., r1=300., hep=5.):
        return self.vfx('HC-VFX-052', 0, 0, t0=t0, t1=t1, nhin=near, r0=r0, r1=r1, hep=hep)


def gallery(id, title, look='ww1_van_phong', when='tuyet'):
    return S(id, title, 'HC-BG-089', look, 'hall', bg_opts=dict(canh=when))


def cellar(id, title, look='ww1_lan_dem', **o):
    return S(id, title, 'HC-BG-090', look, 'hut', bg_opts=o)


def s1():
    s = gallery('S1', 'Two problems')
    s.put('VERA', 470, 1)
    s.put('MISHA', 1390, -1)
    s.crowd(CADETS, 7, 1480, 1900, 868, 905, ['HC-MOT-016', 'HC-MOT-001', 'HC-MOT-003'], faces=-1, seed=5, emo=['HC-MOT-061', 'HC-MOT-064'], dim=.1)
    s.tell('In April 1942, in a starving city, a woman showed some soldiers round a museum.', 'WS', at=(980, 560, 1.05), cam=PUSH, do=[(0, 'VERA', 'look', AWAY)])
    s.tell('She described every painting to them. The light. The faces. The food on the tables. The soldiers could almost smell it.', 'MCU', on='VERA', do=[(0, 'VERA', 'gesture', PAINT), (0, 'VERA', 'look', AWAY)])
    s.tell('There was one problem. There were no paintings.', 'AT', at=(968, 353, 2.1), cam=PULL, post=1.)
    s.tell('And there was a second problem. That one, nobody noticed.', 'CU', on='VERA', do=[(0, 'VERA', 'look', AWAY), (2.4, 'VERA', 'emo', 'HC-MOT-052')], post=.8)
    s.shot('WS', at=(980, 560, 1.05), dur=4.2)
    s.card('THE EMPTY FRAMES', 'A story of the Second World War', 'S4+.2', 'E-.2')
    s.amb(HALL, -4).amb(WIND, -8)
    s.music(THEME, -3, fade_in=1.5)
    return s.cut('snow')


def s2():
    s = gallery('S2', 'Seven days', 'cq_som_mai', 'dem_trang')
    s.put('VERA', 700, 1)
    s.put('ZOYA', 980, -1)
    s.put('STEPAN', 1240, -1)
    s.prop(FRAMES, 1530, z=-10, nap=.8)
    s.tell(['Ten months earlier. Leningrad, June 1941. At that time of year it hardly gets dark, which was useful, because nobody at the Hermitage was going to bed.',
            'More than a million objects had to be wrapped, boxed and put on a train.'], 'WS', at=(1060, 580, 1.2), cam=SLIDE, sfx=[(2., HAMMER, -2), (6., HAMMER, -3), (9., PAPER, 0)])
    s.talk(('ZOYA', 'What do we do with the frames?', dict(emo='worried', to='VERA')),
           ('VERA', 'Leave them on the wall. When the pictures come home, they will need to know where they live.', dict(emo='firm')),
           ('STEPAN', 'I have made each one a box like a bed. With a mattress. Nobody ever made me one like that.', dict(emo='tired', to='ZOYA', frame='MCU', post=.6)), wide=None, group=['VERA', 'ZOYA', 'STEPAN'])
    s.amb(HALL, -4)
    s.music(LOW, -5, fade_in=1.)
    return s


def s3():
    s = gallery('S3', 'A mistake', 'cq_som_mai', 'dem_trang')
    s.put('VERA', 780, 1)
    s.put('ZOYA', 1130, -1)
    s.tell(['The last one she took down herself. The Garden by the Sea. She carried it out as if she were taking a child across the road.',
            'Then she came back, and wrote its name in pencil on the bare wall. She wrote one more word under it. She looked at that. She rubbed it out.'], 'WS', at=(960, 620, 1.35), cam=PUSH, do=[(8.5, 'VERA', 'gesture', 'HC-MOT-031')], sfx=[(9., PENCIL, 2)])
    s.talk(('ZOYA', 'What was the other word?', dict(emo='doubt')),
           ('VERA', 'A mistake.', dict(emo='calm')),
           ('ZOYA', 'I have worked with you for two years.', dict(emo='doubt')),
           ('ZOYA', 'You never make mistakes.', dict(emo='doubt')),
           ('VERA', 'Then I was due one.', dict(emo='fading_smile', post=1.)), wide=None)
    s.amb(HALL, -5)
    s.music(THEME, -6, fade_in=2.)
    return s.cut('train')


def s4():
    s = S('S4', 'Which way', 'HC-BG-118', 'cq_som_mai', 'station', bg_opts=dict(tau_=False, gio='sang'))
    s.prop(TRAIN, 1000, 790, z=-20, scale=2.1, toa=2, tay=.9)
    s.put('VERA', 720, 1)
    s.prop(PEAR, 805, 634, z=3, scale=.55, held=True)
    s.put('STEPAN', 1010, -1)
    s.tell('They loaded the trains at night, and nobody blew a whistle. One was for the paintings. Another, from the same station, was for children.', 'WS', at=(960, 560, 1.1), cam=SLIDE, do=[(0, 'VERA', 'look', (1500, 600)), ], sfx=[(.4, TRAINS, 1)])
    s.talk(('STEPAN', 'Where have they sent the pictures?', dict(emo='worried')),
           ('VERA', "They wouldn't say.", dict(emo='calm')),
           ('STEPAN', 'And your Katya?', dict(emo='tender')),
           ('VERA', 'They did say.', dict(emo='worried', frame='CU', post=1.)), wide='MS')
    s.shot('MCU', on='VERA', lines=[('VERA', 'She gave me this. It is made of wax. She took the real one.', dict(wait=.5))], do=[(0, 'VERA', 'look', (850, 760)), ('L0', 'VERA', 'emo', 'HC-MOT-053')], post=1.2)
    s.amb(WIND, -7)
    s.music(SAD, -5, t0='S1', fade_in=2.)
    return s.cut('ink')


def s5():
    s = cellar('S5', 'The Low Countries')
    s.put('VERA', 980, -1)
    s.put('ZOYA', 720, 1)
    s.put('STEPAN', 480, 1, 'sit_floor')
    s.crowd(CITY, 9, 1180, 1880, 850, 900, ['HC-MOT-009', 'HC-MOT-133', 'HC-MOT-009'], faces=-1, seed=8, dim=.2)
    s.tell(['By autumn the city was surrounded. Two thousand people moved into the museum cellars. Professors slept next to the men who fed the boilers.',
            'Every evening somebody gave a lecture. It took your mind off your stomach.'], 'WS', at=(1040, 640, 1.3), cam=PUSH)
    s.talk(('ZOYA', 'What is it tomorrow?', dict(emo='smile')),
           ('VERA', 'The use of light in the art of the Low Countries.', dict(emo='firm')),
           ('STEPAN', "I'd like some light. As for low countries, I think we're in one.", dict(emo='tired', to='VERA', post=.8)), wide=None, group=['STEPAN', 'ZOYA', 'VERA'])
    s.amb(METRO, -7).amb(MURMUR, -9)
    return s


def s6():
    s = gallery('S6', 'Forty-two', 'cq_dem_vay')
    s.put('VERA', 420, 1)
    s.put('ZOYA', 1430, -1)
    s.tell('She checked the rooms every night. That December, she began to count.', 'WS', at=(900, 580, 1.08), do=[(.3, 'VERA', 'move', 1130, dict(dur=8., gait='HC-MOT-018'))], sfx=[(1., HALL, 0)], post=.2)
    s.shot('MS', on='VERA', lines=[('VERA', 'Forty-one. Forty-two. Door. Nine. Step.', dict(wait=.2, tone='quiet'))], do=[(0, 'VERA', 'look', AWAY)], post=.3)
    s.talk(('ZOYA', 'What are you counting?', dict(emo='worried')),
           ('VERA', 'It keeps me warm.', dict(emo='calm')),
           ('ZOYA', 'Does it?', dict(emo='doubt')),
           ('VERA', 'No.', dict(emo='fading_smile', post=.8)), wide=None)
    s.amb(HALL, -3).amb(WIND, -5)
    s.music(LOW, -6, fade_in=1.5)
    return s


def s7():
    s = cellar('S7', 'Still life')
    s.put('STEPAN', 760, 1, 'sit_floor')
    s.put('ZOYA', 1090, -1, 'sit_floor')
    s.put('VERA', 1360, -1, 'sit_floor')
    s.prop(FRAMES, 925, 905, z=6, chi='nho', scale=1.2, rot=0)
    s.tell('In midwinter the bread was a slice a day, and there was more than flour in it. Nobody complained. They only talked more quietly.', 'WS', at=(1040, 690, 1.5), cam=PUSH)
    s.talk(('STEPAN', 'Still life. Bread, in a gold frame. The Hungry School.', dict(emo='tired')),
           ('VERA', 'The Dutch would have added a lemon. To show that they could afford one.', dict(emo='calm', to='STEPAN')),
           ('ZOYA', 'I would like some ham in it.', dict(emo='smile', tone='quiet')),
           ('STEPAN', "With ham, it's mythology.", dict(emo='fading_smile', post=1.)), wide=None, group=['STEPAN', 'ZOYA'])
    s.amb(METRO, -4).amb(LAMP, -7)
    return s


def s8():
    s = gallery('S8', 'Nothing in it', 'cq_dem_vay')
    s.put('VERA', 700, 1)
    s.put('ZOYA', 1250, -1)
    s.vfx('HC-VFX-016', 960, 0, t0=0, t1='S2')
    s.shot('WS', at=(960, 560, 1.05), dur=2.6, sfx=[(.2, 'HC-SFX-063', 4), (.6, GLASS, 2)], do=[(.2, 'VERA', 'emo', 'HC-MOT-057'), (.3, 'ZOYA', 'gesture', 'HC-MOT-048')])
    s.tell('A shell landed in the yard. The windows came in, and the snow came in after them. Not one frame fell. There was nothing in them to pull them down.', 'WS', at=(960, 560, 1.12), cam=PUSH, do=[(0, 'VERA', 'gesture', 'HC-MOT-196'), (0, 'VERA', 'look', (900, 400))])
    s.talk(('ZOYA', 'Let go of it! Come downstairs! There is nothing in it!', dict(emo='afraid')),
           ('VERA', 'Yes, there is.', dict(emo='firm', frame='CU', wait=.7, post=1.2)), wide=None)
    s.amb(WIND, -1).amb(HALL, -7)
    s.music(LOW, -3, t0='S1', fade_in=1.)
    return s.cut('lights')


def s9():
    s = cellar('S9', 'Upside down')
    s.put('VERA', 960, 1, 'sit_floor', hold={'n': 'HC-PRP-002'})
    s.put('ZOYA', 1240, -1)
    s.eyes(0, 'S1', (960, 420), r0=950., r1=210., hep=4.5)
    s.tell('In February, there were rings round the lamps. Then the rings ate the lamps.', 'AT', at=(960, 480, 1.25), cam=PUSH, wait=1., post=.5)
    s.tell('She learned everybody by their voice. She told no one.', 'MCU', on='VERA', do=[(0, 'VERA', 'look', AWAY)], post=.4)
    s.talk(('ZOYA', 'You are holding the book upside down.', dict(emo='doubt')),
           ('VERA', 'I wanted to see if you would notice.', dict(emo='calm', do=[(0, 'VERA', 'emo', 'HC-MOT-231')])),
           ('ZOYA', 'I noticed.', dict(emo='worried', frame='CU', post=1.1)), wide=None)
    s.amb(METRO, -3).amb(MURMUR, -9)
    s.music(SAD, -6, fade_in=2.)
    return s


def s10():
    s = gallery('S10', 'Two by two')
    s.put('MISHA', 1040, -1)
    s.put('CADET', 1330, -1)
    s.put('ZOYA', 740, 1)
    s.put('VERA', 480, 1)
    s.crowd(CADETS, 5, 1480, 1880, 866, 905, ['HC-MOT-165', 'HC-MOT-016', 'HC-MOT-165'], seed=3, faces=0, dim=.12)
    s.tell('In April, some cadets and sailors were sent to shovel the snow out of the throne rooms. One of them walked into a frame, and apologised to it.', 'WS', at=(1040, 580, 1.1), cam=SLIDE, sfx=[(.6, SHOVEL, -2), (3., SHOVEL, -3)], do=[(5.2, 'MISHA', 'face', 1), (5.6, 'MISHA', 'gesture', 'HC-MOT-044'), (7.4, 'MISHA', 'face', -1)])
    s.talk(('MISHA', "We've finished, miss. Can we see the paintings now?", dict(emo='smile', to='ZOYA')),
           ('ZOYA', 'There are no paintings. They have all gone.', dict(emo='sad', to='MISHA')),
           ('MISHA', 'Oh. We could look at the frames. They are very nice frames.', dict(emo='worried', to='ZOYA', post=.5)), wide='MS', group=['ZOYA', 'MISHA'])
    s.shot('MCU', on='VERA', lines=[('VERA', 'Who told you that? Two by two, please. And wipe your feet.', dict(wait=.6))], do=[(0, 'VERA', 'look', AWAY), ('L0', 'VERA', 'emo', 'HC-MOT-063')], post=.8)
    s.amb(HALL, -3).amb(MURMUR, -10)
    s.music(BED, -6, fade_in=1.5)
    return s


def tour(id, title):
    s = gallery(id, title)
    s.put('VERA', 470, 1)
    s.put('ZOYA', 250, 1)
    s.put('MISHA', 1420, -1)
    s.put('CADET', 1640, -1)
    s.crowd(CADETS, 5, 1560, 1920, 862, 880, ['HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=5, emo=['HC-MOT-061', 'HC-MOT-064'], dim=.15)
    return s


def s11():
    s = tour('S11', 'The ship')
    s.picture(((.6, .70, .34), (4., .49, .46), (99., .45, .85)), t0='S1', ship='S1+4.4')
    s.shot('MS', on='VERA', lines=[('VERA', 'The Garden by the Sea. Come closer. It does not bite.', dict(wait=.5))], do=[(0, 'VERA', 'look', AWAY)], post=.3)
    s.shot('WS', at=(960, 540, 1.02), lines=[('VERA', 'It is evening. The sun is low, there, on the water.', dict(wait=.5)), ('VERA', 'And that is a ship. Look how she leans.', dict(wait=.5))], do=[(0, 'VERA', 'gesture', PAINT), (0, 'VERA', 'look', AWAY), ('L1', 'VERA', 'gesture', 'HC-MOT-030')], post=1.)
    s.tell('Somebody giggled. Then nobody did. A man in the second row moved his boots back from the water.', 'MCU', on='CADET', do=[(0, 'CADET', 'look', (968, 353)), (3.5, 'CADET', 'look', (1560, 890)), (3.5, 'CADET', 'emo', 'HC-MOT-059')])
    s.talk(('CADET', 'Is there going to be a storm?', dict(emo='worried', to='VERA')),
           ('VERA', 'Soon. That is why the captain is not looking at you. He is busy.', dict(emo='calm', post=.8)), wide=None, over=False)
    s.amb(HALL, -6).amb(SEA, -9, 'S1')
    s.music(THEME, -1, t0='S1', fade_in=1.5)
    return s


def s12():
    s = tour('S12', 'A stupid question')
    s.picture()
    s.shot('MCU', on='MISHA', lines=[('MISHA', 'Does she get there?', dict(wait=.6))], do=[(0, 'MISHA', 'look', (850, 340))], post=.3)
    s.hush('MS', ['MISHA', 'CADET'], 2., do=[(.2, 'CADET', 'look', 'MISHA'), (1.2, 'CADET', 'look', 'VERA')])
    s.talk(('VERA', 'In sixty years, nobody has asked that.', dict(emo='surprised', to='MISHA')),
           ('MISHA', "So she doesn't.", dict(emo='sad', to='VERA')),
           ('VERA', 'So she is still sailing.', dict(emo='tender', to='MISHA', frame='CU', wait=.7, post=1.2)), wide=None, over=False)
    s.amb(HALL, -5).amb(SEA, -9)
    s.music(THEME, -4)
    return s


def s13():
    s = tour('S13', 'The girl with the pear')
    s.picture(t1='S2')
    s.picture((*FULL[:3], (1.2, .29, .76)), t0='S2', t1='S6')
    s.picture(tan=.8, t0='S6')
    s.girl(t0='S2+1.5', t1='S6+1.2')
    s.shot('MCU', on='VERA', lines=[('VERA', 'Now look left. A pear tree. The pears are ripe. There is a table, and bread, and an old lady asleep in her chair, just out of the picture.', dict(wait=.4))], do=[(0, 'VERA', 'gesture', PAINT), (0, 'VERA', 'look', AWAY)], post=.2)
    s.tell('They had eaten one slice of bread that day. Every one of them was looking for the table.', 'MS', on=['MISHA', 'CADET'], do=[(0, 'MISHA', 'look', (700, 420)), (0, 'CADET', 'look', (700, 420))])
    s.shot('AT', at=(900, 420, 1.55), cam=PUSH, lines=[('VERA', 'And under the tree stands a girl. A yellow coat. She has been holding that pear for quite a while.', dict(wait=1.2)), ('VERA', 'She has been told to wait until everybody is at the table.', dict(wait=.3))], do=[(1.5, 'GIRL', 'show')], post=.6)
    s.talk(('MISHA', "Who's she waiting for?", dict(emo='tender', to='VERA')),
           ('VERA', 'For you. Sit down.', dict(emo='smile', to='MISHA', frame='CU')), wide=None, over=False)
    s.shot('MS', on=['MISHA', 'CADET'], lines=[('CADET', 'For heaven\'s sake, lads, sit down!', dict(wait=.2))], do=[(0, 'CADET', 'look', 'MISHA'), ('L0+.8', 'MISHA', 'base', 'HC-MOT-009'), ('L0+1', 'CADET', 'base', 'HC-MOT-009')], post=1.2)
    s.shot('WS', at=(960, 540, 1.02), dur=4.2, do=[(1.2, 'GIRL', 'hide')])
    s.amb(HALL, -7).amb('HC-SFX-112', -8, 'S0', 'S5')
    s.music(THEME, 0, fade_out=3.)
    return s


def s14():
    s = gallery('S14', 'How many fingers')
    s.put('VERA', 1120, -1)
    s.put('ZOYA', 830, 1)
    s.tell('Halfway down the stairs, the soldiers were still arguing about the pear. Zoya waited until they had gone.', 'WS', at=(980, 580, 1.25), cam=PUSH, do=[(0, 'VERA', 'look', (-400, 560))], sfx=[(.3, 'HC-SFX-039', -4)])
    s.talk(('ZOYA', "I packed that picture. I don't remember a girl.", dict(emo='doubt')),
           ('VERA', 'Then you were looking at the ship. Everybody does.', dict(emo='calm', post=.4)), wide=None)
    s.shot('MS', on=['ZOYA', 'VERA'], lines=[('ZOYA', 'Vera. How many fingers am I holding up?', dict(wait=.9, tone='quiet'))], do=[(.1, 'ZOYA', 'gesture', 'HC-MOT-203'), (0, 'VERA', 'look', (-400, 560))], post=.9)
    s.talk(('VERA', 'You are waving your hand in my face. It is rude.', dict(emo='firm', frame='CU')),
           ('ZOYA', 'So you can see it?', dict(emo='worried', frame='CU')),
           ('VERA', 'I can feel the draught.', dict(emo='sad', frame='CU', wait=.8, post=1.5)), wide=None)
    s.amb(HALL, -3)
    s.music(SAD, -5, t0='S3', fade_in=1.5)
    return s.cut('mist')


def s15():
    s = cellar('S15', 'Light and dark', tranh_thu=True, nguoi=False)
    s.put('VERA', 1080, -1, 'sit_floor')
    s.put('ZOYA', 800, 1, 'sit_floor')
    s.prop(FRAMES, 560, z=-10)
    s.talk(('ZOYA', 'Since when?', dict(emo='sad')),
           ('VERA', 'Since February. Now I have light, and I have dark. The doctor blames the hunger. If I eat, some of it may come back.', dict(emo='tired')),
           ('ZOYA', 'How much of it?', dict(emo='worried')),
           ('VERA', "Don't ask questions like a sailor.", dict(emo='fading_smile', post=.6)), wide='MS')
    s.tell(['A guide who worked got a worker\'s bread. A blind woman got less. A lot less.', 'So Zoya said nothing to anybody. She only asked for one thing in return.'], 'WS', at=(900, 640, 1.35), cam=PULL)
    s.talk(('ZOYA', 'Next time, you tell me about the girl first. So I can look as if I knew.', dict(emo='tender')),
           ('VERA', 'Agreed.', dict(emo='tender', tone='quiet', post=1.)), wide=None)
    s.amb(METRO, -5).amb(LAMP, -7)
    s.music(BED, -6, fade_in=2.)
    return s


def s16():
    s = gallery('S16', 'Drying the frames', 'cq_ngay_gio', 'dem_trang')
    s.put('STEPAN', 1130, -1)
    s.put('VERA', 780, 1)
    s.prop(FRAMES, 1560, z=-12)
    s.tell('That summer, the museum carpenter hammered a line of nails along the wall, through eleven rooms, and tied a string to them.', 'WS', at=(980, 580, 1.15), cam=SLIDE, sfx=[(1.5, HAMMER, 1), (4., HAMMER, 0)])
    s.talk(('VERA', 'Stepan, what is this string for?', dict(emo='doubt')),
           ('STEPAN', 'Drying the frames. They get damp.', dict(emo='calm')),
           ('VERA', 'It is exactly as high as my hand.', dict(emo='smile')),
           ('STEPAN', "Is it? That's because I'm short.", dict(emo='calm', to=None)),
           ('VERA', 'Thank you.', dict(emo='tender', frame='CU', wait=.7)),
           ('STEPAN', "For what? It's for the frames.", dict(emo='tender', post=.9)), wide=None)
    s.amb(HALL, -5).amb('HC-SFX-112', -8)
    s.music(WARM, -4, fade_in=1.5)
    return s


def s16b():
    s = cellar('S16B', 'A notice to all staff', 'ww1_van_phong')
    s.put('CHIEF', 700, 1)
    s.put('VERA', 1010, -1)
    s.put('ZOYA', 1300, -1)
    s.crowd(CITY, 7, 1420, 1900, 852, 900, ['HC-MOT-016', 'HC-MOT-003', 'HC-MOT-009'], faces=-1, seed=15, dim=.18)
    s.tell('It nearly went wrong once. In September the director put a sheet of paper in her hand, and asked her to read it out to the staff.', 'WS', at=(1040, 640, 1.3), cam=PUSH, do=[(3.5, 'CHIEF', 'gesture', 'HC-MOT-028'), (4.6, 'VERA', 'hold', {'n': 'HC-PRP-002'}), (5.4, 'ZOYA', 'emo', 'HC-MOT-057')])
    s.shot('MCU', on='VERA', lines=[('VERA', '"To all staff. Your work this summer has been excellent. The director is proud of every one of you."', dict(wait=1.4))], do=[(0, 'VERA', 'gesture', 'HC-MOT-036'), (0, 'VERA', 'emo', 'HC-MOT-057'), ('L0', 'VERA', 'emo', 'HC-MOT-063')], post=.4)
    s.talk(('CHIEF', 'It says that there will be no coal.', dict(emo='doubt', tone='quiet')),
           ('VERA', 'I know what I read.', dict(emo='firm', wait=.8, post=.6)), wide=None)
    s.shot('CU', on='CHIEF', dur=2.6, do=[(0, 'CHIEF', 'look', 'VERA'), (1.2, 'CHIEF', 'emo', 'HC-MOT-062')])
    s.talk(('CHIEF', 'Yours is better. From now on, you will read all of them.', dict(emo='tender', post=1.1)), wide='MS', group=['CHIEF', 'VERA'])
    s.amb(METRO, -6).amb(MURMUR, -10)
    s.music(LOW, -5, t1='S4', fade_in=1.5)
    return s


def s17():
    s = gallery('S17', 'Everybody knew her', 'cq_ngay_gio', 'dem_trang')
    s.picture()
    s.girl(hidden=False)
    s.put('VERA', 470, 1)
    s.put('WOMAN', 1400, -1)
    s.put('MAN', 1600, -1)
    s.put('KID', 1500, -1, y=930, z=12)
    s.crowd(CITY, 6, 1540, 1920, 860, 880, ['HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=12, emo=['HC-MOT-062', 'HC-MOT-064'], dim=.15)
    s.tell('Word got round. Nurses came, and boiler men, and children. They all found the ship. But they all stayed for the girl.', 'WS', at=(960, 540, 1.02), cam=PUSH, do=[(0, 'VERA', 'gesture', PAINT)])
    s.shot('MCU', on='WOMAN', lines=[('WOMAN', 'She looks like my sister.', dict(wait=.3, tone='quiet'))], do=[(0, 'WOMAN', 'look', (812, 480)), ('L0', 'WOMAN', 'emo', 'HC-MOT-062')], post=.2)
    s.shot('MCU', on='MAN', lines=[('MAN', 'No. She looks like the little one from the flat downstairs.', dict(wait=.3))], do=[(0, 'MAN', 'look', (812, 480)), ('L0', 'MAN', 'emo', 'HC-MOT-054')], post=.2)
    s.shot('MCU', on='KID', lines=[('KID', "She looks hungry. Why doesn't she just eat it?", dict(wait=.3))], do=[(0, 'KID', 'look', (812, 480))], post=.3)
    s.shot('CU', on='VERA', lines=[('VERA', 'Because we are not all here yet.', dict(wait=.8, tone='quiet'))], do=[(0, 'VERA', 'look', AWAY), ('L0', 'VERA', 'emo', 'HC-MOT-062')], post=1.3)
    s.amb(HALL, -6).amb(MURMUR, -10)
    s.music(THEME, -1, fade_in=1.)
    return s.cut('page')


def s18():
    s = S('S18', 'One bite', 'HC-BG-097', 'cq_dem_vay', 'outdoor')
    s.put('MISHA', 860, 1)
    s.put('MATE', 1130, -1)
    s.put('MATE2', 1350, -1, 'cold')
    s.tell(['Misha took the picture back to his ship. In the coldest part of the winter, he described it to the whole crew.', 'He did the sun. He did the captain. He did the girl.'], 'WS', at=(1080, 620, 1.3), cam=PUSH, do=[(1., 'MISHA', 'gesture', PAINT), (6., 'MISHA', 'gesture', PAINT)])
    s.talk(('MATE', 'Could I have a bite of that pear?', dict(emo='tired')),
           ('MISHA', "No. We're waiting for everybody.", dict(emo='tender')),
           ('MATE', "Who's everybody?", dict(emo='doubt', frame='CU')),
           ('MISHA', 'I should have asked her that.', dict(emo='doubt', frame='CU', post=1.)), wide='MS')
    s.amb(SEA, -5).amb(WIND, -2)
    s.music(THEME, -5, fade_in=1.5)
    return s.cut('ripple')


def s19():
    s = cellar('S19', 'A letter')
    s.put('ZOYA', 820, 1, hold={'n': 'HC-PRP-002'})
    s.put('VERA', 1110, -1, 'sit_floor')
    s.prop(PEAR, 1000, 898, z=5, scale=.6, held=False)
    s.tell('A letter came. It had been looking for her for two years. She asked Zoya to read it. Her eyes were tired, she said.', 'WS', at=(960, 660, 1.4), cam=PUSH)
    s.shot('MCU', on='ZOYA', lines=[('ZOYA', '"To the mother of Katya, aged eight. The train of the fifth of July..."', dict(wait=.6)), ('ZOYA', '"We regret..."', dict(wait=1., tone='quiet'))], do=[(0, 'ZOYA', 'gesture', 'HC-MOT-036'), ('L0e', 'ZOYA', 'emo', 'HC-MOT-057'), ('L1', 'ZOYA', 'emo', 'HC-MOT-055')], post=1.8)
    s.shot('CU', on='VERA', dur=2.8, do=[(0, 'VERA', 'look', (900, 860)), (.8, 'VERA', 'emo', 'HC-MOT-053')])
    s.talk(('VERA', 'Slower. When you read for visitors, always read slowly.', dict(tone='quiet', emo='sad', frame='CU', wait=.4)),
           ('ZOYA', 'Vera.', dict(tone='sad', emo='tears', wait=.5, post=.7)),
           ('VERA', 'I made her a yellow coat for the journey. So that nobody could lose her.', dict(tone='sad', emo='tears', frame='CU', wait=1., post=2.4)), wide=None)
    s.amb(METRO, -1)
    s.music(SAD, -2, t0='S1', fade_in=2.)
    return s.cut('glow')


def s20():
    s = gallery('S20', 'Word for word', 'cq_dem_vay')
    s.put('MISHA', 1110, -1)
    s.put('VERA', 800, 1)
    s.tell('In January 1944, after almost nine hundred days, the ring round the city broke. There were rockets. Misha came back, on a stick, and asked if he could hear the picture again.', 'WS', at=(960, 560, 1.12), cam=PUSH, sfx=[(.6, 'HC-SFX-063', 0), (2.8, 'HC-SFX-063', -2), (5., 'HC-SFX-063', -3)])
    s.talk(('VERA', 'You tell it. I have a cold.', dict(emo='calm')),
           ('MISHA', "It is evening. The sun is low, on the water. That's a ship. Look how she leans.", dict(emo='smile')),
           ('VERA', 'You left out the captain.', dict(emo='smile')),
           ('MISHA', "He's busy. And there's a girl under the tree. I know her better than my own sister.", dict(emo='tender', frame='CU')),
           ('MISHA', 'The crew have been asking what she is called.', dict(emo='smile', frame='MCU')),
           ('VERA', 'Katya.', dict(emo='HC-MOT-238', frame='CU', tone='quiet', wait=1.)),
           ('MISHA', 'Does it say so on the picture?', dict(emo='doubt')),
           ('VERA', 'No. Somebody forgot to write it down.', dict(emo='tender', frame='CU', tone='quiet', wait=.5, post=1.5)), wide=None)
    s.amb(HALL, -5).amb(WIND, -7)
    s.music(THEME, -3, t0='S1', fade_in=1.5)
    return s


def s21():
    s = S('S21', 'Box ninety-one', 'HC-BG-118', 'ww1_ben_cang', 'station', bg_opts=dict(tau_=False, gio='sang'))
    s.prop(TRAIN, 1150, 790, z=-20, scale=2.1, toa=2, khoi=.4)
    s.put('STEPAN', 1040, -1)
    s.put('ZOYA', 1290, -1)
    s.put('VERA', 720, 1)
    s.prop('HC-PRP-006', 1165, z=6, scale=1.4)
    s.tell('October 1945. The paintings came home. Stepan opened the boxes he had closed himself, four years before.', 'WS', at=(1000, 600, 1.25), cam=PUSH, sfx=[(4., HAMMER, -2)])
    s.talk(('STEPAN', "All here. One or two have put on weight. That's the damp.", dict(emo='smile', to='VERA')),
           ('VERA', 'And the garden?', dict(emo='worried', to='ZOYA')),
           ('ZOYA', 'Box ninety-one. Shall we open it?', dict(emo='smile', to='VERA')),
           ('VERA', 'Not yet. Let me be afraid a little longer.', dict(emo='afraid', to='ZOYA', frame='CU', tone='quiet', post=1.1)), wide=None, group=['VERA', 'STEPAN', 'ZOYA'])
    s.amb(WIND, -6).amb(TRAINS, -9)
    s.music(LINK, -5, fade_in=1.)
    return s


def s22():
    s = S('S22', 'Reason for leaving', 'HC-BG-004', 'ww1_van_phong', 'office')
    s.put('ZOYA', 940, 1, 'sit_table', y=805)
    s.put('VERA', 1470, -1)
    s.tell('The next day, Vera came to resign. She needed somebody to write the letter for her.', 'WS', on=['ZOYA', 'VERA'], cam=PUSH)
    s.talk(('VERA', 'The visitors will have pictures now. They can look for themselves.', dict(emo='calm')),
           ('ZOYA', 'I have to put a reason.', dict(emo='sad')),
           ('VERA', 'Put: the paintings are back.', dict(emo='fading_smile')),
           ('ZOYA', 'Some of us will miss the old ones.', dict(emo='tender', tone='quiet', post=1.2)), wide=None)
    s.amb('HC-SFX-020', -3).amb(PENCIL, -8, 'S2')
    return s


def s23():
    s = gallery('S23', 'The same as ever', 'ww1_lan_dem', 'hoa_binh')
    s.put('VERA', 480, 1)
    s.put('ZOYA', 800, 1)
    s.put('STEPAN', 1080, -1)
    s.tell('The night before the museum opened, they hung the last picture in its frame. It went in with one small click.', 'MS', on=['ZOYA', 'STEPAN'], do=[(0, 'ZOYA', 'look', (960, 330)), (0, 'STEPAN', 'look', (960, 330))], sfx=[(6., 'HC-SFX-163', -2)], post=.4)
    s.shot('CU', on='ZOYA', dur=3., do=[(0, 'ZOYA', 'look', (900, 420)), (1., 'ZOYA', 'emo', 'HC-MOT-061'), (2., 'ZOYA', 'emo', 'HC-MOT-059')])
    s.shot('CU', on='STEPAN', dur=2.2, do=[(0, 'STEPAN', 'look', (900, 420)), (.8, 'STEPAN', 'emo', 'HC-MOT-054'), (1.4, 'STEPAN', 'look', 'VERA')])
    s.talk(('VERA', 'Well? How is she?', dict(emo='smile', to='ZOYA')),
           ('STEPAN', 'The same as ever.', dict(emo='sad', to='VERA')),
           ('VERA', 'She is still there, under the tree?', dict(emo='tender', to='STEPAN')),
           ('STEPAN', "I'm an old man. My eyes are bad. Ask somebody young.", dict(emo='worried', to='ZOYA', post=.7)),
           ('ZOYA', 'The same as ever.', dict(emo='tears', to='VERA', frame='CU', tone='quiet', wait=1., post=1.4)), wide=None, over=False)
    s.amb('HC-SFX-020', -5)
    s.music(LOW, -7, t0='S1', fade_in=1.5)
    return s


def s24():
    s = gallery('S24', 'Opening day', 'med_lang_chieu', 'hoa_binh')
    s.picture()
    s.put('KID', 1330, -1, y=925, z=12)
    s.put('MUM', 1480, -1)
    s.put('MAN', 560, 1)
    s.put('VERA', 210, 1)
    s.crowd(CITY, 9, 1480, 1920, 862, 890, ['HC-MOT-016', 'HC-MOT-001', 'HC-MOT-204'], faces=-1, seed=21, emo=['HC-MOT-061', 'HC-MOT-059', 'HC-MOT-061'], dim=.12)
    s.tell('On the eighth of November, sixty-nine rooms opened again. A lot of people walked straight past everything else, to one picture.', 'WS', at=(960, 540, 1.02), cam=PUSH)
    s.tell('The ship was there. The sun was there. The pears were ripe.', 'AT', at=(880, 380, 1.75), cam=SLIDE, post=1.6)
    s.shot('MCU', on='KID', lines=[('KID', "Where's the girl? There was a girl!", dict(wait=.3))], do=[(0, 'KID', 'look', (812, 480)), ('L0', 'KID', 'emo', 'HC-MOT-059')], post=.1)
    s.shot('MCU', on='MUM', lines=[('MUM', 'Shh. She is standing over there.', dict(wait=.2, tone='quiet'))], do=[(0, 'MUM', 'look', 'VERA'), ('L0', 'MUM', 'emo', 'HC-MOT-057')], post=.7)
    s.hush('MS', 'VERA', 2.6, emo='smile', do=[(0, 'VERA', 'look', AWAY)])
    s.amb(MURMUR, -5).amb(HALL, -7)
    s.music(THEME, -5, fade_in=1.5)
    return s


def s25():
    s = gallery('S25', 'What is really there', 'med_lang_chieu', 'hoa_binh')
    s.picture(t1='S5')
    s.picture((*FULL[:3], (.6, .56, .80)), t0='S5')
    s.girl(985, 582, t0='S5+.9')
    s.put('VERA', 470, 1)
    s.put('ZOYA', 230, 1)
    s.put('MISHA', 1420, -1)
    s.put('MUM', 1650, -1)
    s.put('STEPAN', 1820, -1)
    s.shot('MS', on=['ZOYA', 'VERA'], lines=[('VERA', 'Misha? I know those boots. Come and read it to me. I have a cold.', dict(wait=.6))], do=[(0, 'VERA', 'look', AWAY), ('L0', 'VERA', 'emo', 'HC-MOT-052')], post=.2)
    s.shot('MCU', on='MISHA', lines=[('MISHA', "The ship's there. The captain is busy. There's a well. You never told us about a well.", dict(wait=.5))], do=[(0, 'MISHA', 'look', (900, 360)), (0, 'MISHA', 'emo', 'HC-MOT-052')], post=.2)
    s.shot('CU', on='VERA', lines=[('VERA', 'It is not important. And under the tree?', dict(wait=.4))], do=[(0, 'VERA', 'look', AWAY)], post=.2)
    s.shot('CU', on='MISHA', cam=PUSH, lines=[('MISHA', 'Under the tree...', dict(wait=.5, tone='quiet'))], do=[(0, 'MISHA', 'look', (812, 480)), ('L0e', 'MISHA', 'emo', 'HC-MOT-059'), ('L0e+1.8', 'MISHA', 'look', 'VERA'), ('L0e+2.4', 'MISHA', 'emo', 'HC-MOT-225')], post=4.2)
    s.shot('MCU', on='ZOYA', dur=2.2, do=[(0, 'ZOYA', 'look', 'MISHA'), (0, 'ZOYA', 'emo', 'HC-MOT-057'), (1., 'ZOYA', 'gesture', 'HC-MOT-037')])
    s.shot('AT', at=(960, 420, 1.55), cam=PUSH, lines=[('MISHA', "She's not under the tree any more. She got tired of waiting. She's walked over to the well. A yellow coat.", dict(wait=1.))], do=[(.9, 'GIRL', 'show')], post=.5)
    s.talk(('VERA', 'Has she still got the pear?', dict(emo='tears', to='MISHA', frame='CU', tone='quiet', wait=.8)),
           ('MISHA', "She's taken a bite.", dict(emo='HC-MOT-238', to='VERA', frame='CU', wait=.9, post=1.2)), wide=None, over=False)
    s.hush('CU', 'VERA', 3.6, emo='tears')
    s.amb(HALL, -7).amb('HC-SFX-112', -9, 'S5')
    s.music(THEME, 0, t0='S5', fade_in=1.5, fade_out=2.5)
    return s


def s26():
    s = gallery('S26', 'The other word', 'ww1_lan_dem', 'hoa_binh')
    s.picture()
    s.put('VERA', 720, 1)
    s.put('MISHA', 1390, -1)
    s.put('ZOYA', 1640, -1)
    s.tell('When everybody had gone, she put her hand behind the frame, and found the place on the wall. You can feel pencil, if you know where it was.', 'MS', on='VERA', cam=PUSH, do=[(.5, 'VERA', 'gesture', 'HC-MOT-216'), (0, 'VERA', 'look', (900, 420)), (5., 'VERA', 'emo', 'HC-MOT-062')], post=.5)
    s.tell('Five letters. K, A, T, Y, A.', 'CU', on='VERA', wait=.4, do=[(0, 'VERA', 'look', (900, 420)), (.8, 'VERA', 'emo', 'HC-MOT-055')], post=1.6)
    s.talk(('VERA', 'That was a very poor description, Misha.', dict(emo='firm', to='MISHA')),
           ('MISHA', 'Yes, ma\'am.', dict(emo='worried', to='VERA')),
           ('VERA', 'You do not put a child next to a well.', dict(emo='firm', to='MISHA', frame='CU', wait=.6)),
           ('MISHA', "No, ma'am.", dict(emo='HC-MOT-238', to='VERA')),
           ('VERA', 'Tomorrow, put her back under the tree.', dict(emo='tender', to='MISHA', frame='CU', tone='quiet', post=1.6)), wide=None, over=False)
    s.shot('MS', on=['MISHA', 'ZOYA'], lines=[('ZOYA', 'Shall I tear up your letter?', dict(wait=.4))], do=[(0, 'ZOYA', 'look', 'VERA'), ('L0', 'ZOYA', 'emo', 'HC-MOT-052')], post=.2)
    s.shot('MCU', on='VERA', lines=[('VERA', 'Use the back of it. What time is the first group?', dict(wait=.5))], do=[('L0', 'VERA', 'emo', 'HC-MOT-052')], post=1.)
    s.amb('HC-SFX-020', -5)
    s.music(WARM, -4, t0='S1', fade_in=2.)
    return s.cut('letter')


def s27():
    s = gallery('S27', 'Eyes closed', 'cq_som_mai', 'hoa_binh')
    s.picture()
    s.girl(hidden=False)
    s.put('VERA', 470, 1)
    s.put('MISHA', 1420, -1)
    s.crowd(CITY, 7, 1520, 1900, 862, 895, ['HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=9, emo=['HC-MOT-052', 'HC-MOT-062'], dim=.12)
    s.tell(['She worked there for many more years. Her tours were for the blind, and for anyone who was willing to close their eyes.',
            'People often said that hers was the only version of the picture with everything in it.'], 'WS', at=(960, 545, 1.04), cam=CRANE_UP, wait=.8, do=[(1., 'VERA', 'gesture', PAINT)], post=6.8)
    s.text('THE END', 'E-5', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-4.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(HALL, -7)
    return s


def film():
    return make('WW2-03', 'The Empty Frames', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s16b, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26, s27)],
                score=[dict(id=END, t0='S27', t1='S27e', gain=0, fade_in=1.5, fade_out=3.)],
                chapters=[('A museum with no paintings', 'S1'), ('Seven days to pack', 'S2'), ('The city is surrounded', 'S5'), ('Can we see the paintings?', 'S10'), ('The girl with the pear', 'S13'), ('How many fingers?', 'S14'), ('A letter', 'S19'), ('Box ninety-one', 'S21'), ('Opening day', 'S24')])


THUMB = dict(scene='S1', at=19.4, text='THE FRAMES|ARE EMPTY', side='right', zoom=1.15, dx=-250, dy=30)
SEO = dict(
    title='She Gave Tours of a Museum With No Paintings. Leningrad, 1942.',
    alt_titles=['The Empty Frames | An Animated Story from the Siege of Leningrad', 'The Guide Who Described Paintings That Were Not There'],
    description="""In April 1942, in the middle of the siege of Leningrad, a museum guide leads a group of young soldiers through the Hermitage and describes the paintings one by one. The frames on the walls are empty. The soldiers sit down on the floor to listen.

The pictures had left on two trains the summer before. The frames stayed behind, so that every painting would know where it lived. And in the corner of one picture that nobody can see, there is a girl in a yellow coat who is waiting with a pear in her hand.

The Empty Frames is an animated short film set in the Second World War. Vera, Misha, Zoya, Stepan and the painting are fictional. The evacuation of more than a million objects, the empty frames, the people who lived in the museum cellars, the tour for cadets in the spring of 1942 and the opening of sixty-nine rooms in November 1945 are real.

A quiet film about what survives because somebody keeps telling it. No battles, no blood.

New animated history stories on this channel. Subscribe if you like war stories about ordinary people.""",
    keywords=['siege of leningrad', 'hermitage museum', 'ww2 story', 'world war 2 animation', 'empty frames', 'animated short film', 'stickman animation', 'emotional short film', 'historical short film', 'untold history', 'leningrad 1942', 'animated history', 'sad animated story'],
    hashtags=['#WW2', '#Leningrad', '#AnimatedShortFilm', '#History'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='If you were Misha, standing in front of that picture, what would you have said?')
