"""Twelve Sacks. English film from historical/films/WW2-01.film.txt. The letter stays closed until the last sack is opened."""
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from ..seats import STUMP

SIX, HOI, SPARROW, ELDER = 'HC-CHR-107', 'HC-CHR-108', 'HC-CHR-109', 'HC-CHR-160'
TAM, MINH = 'HC-CHR-155', 'HC-CHR-140'
V = dict(SIX='EN-27', TAM='EN-03', MINH='EN-10', HOI='EN-06', SPARROW='EN-28', ELDER='EN-14', WOMAN='EN-22', BOY='EN-11')
CHR = dict(SIX=SIX, TAM=TAM, MINH=MINH, HOI=HOI, SPARROW=SPARROW, ELDER=ELDER)
SACKS, POT, SEED = 'HC-PRP-086', 'HC-PRP-087', 'HC-MOT-104'
STIR, SERVE, FAN, WINNOW, CURLED = (f'HC-MOT-{n}' for n in (160, 161, 159, 176, 137))
POUR, NIGHT, CICADA, WATER, STREAM, BIRDS, BAMBOO, PENCIL, SPOONS, FIRE, WIND, STEPS, RAIN, THUNDER, FROGS = (
    f'HC-SFX-{n:03d}' for n in (85, 21, 108, 110, 109, 112, 120, 145, 127, 131, 118, 37, 103, 106, 107))
SONG, QUIET, TENSE, EMPTY, LIGHT, LAST = 'HC-MUS-044', 'HC-MUS-066', 'HC-MUS-067', 'HC-MUS-069', 'HC-MUS-068', 'HC-MUS-070'
FOLK = ['HC-CHR-006', 'HC-CHR-014', 'HC-CHR-007', 'HC-CHR-063', 'HC-CHR-051']


class S(Sc):
    """Some codes hold a whole set of figures: the first shot of every scene picks the right one for Tam and the children."""
    PICK = dict(TAM='1', GIRL='2', CHILD='6')

    def shot(self, *a, do=(), **k):
        if not getattr(self, 'picked', False):
            self.picked = True
            do = [*((-1, q, 'set', {'kieu': n}, dict(fade=.01)) for q, n in self.PICK.items() if q in self.d['cast']), *do]
        return super().shot(*a, do=do, **k)

    def put(self, key, x, face=1, base='stand', **k):
        return self.who(key, CHR[key], x, face, base, V[key], **k)


def s1():
    s = S('S1', 'Eleven, and one more', 'HC-BG-084', 'cq_som_mai', 'outdoor', bg_opts=dict(gio='sang', bao_gao=False))
    s.prop(SACKS, 500, z=-20, con=12)
    s.put('SIX', 1000, -1)
    s.put('MINH', 760, 1)
    s.put('TAM', 1420, -1)
    s.tell(['In May of 1945, twelve sacks of rice were waiting beside a river in the south of Vietnam.', 'The woman who owned the boat said there were eleven.'], 'WS', on=['MINH', 'TAM'], cam=PUSH, post=.4)
    s.talk(('MINH', 'Twelve sacks of rice, madam. Please sign.'),
           ('SIX', 'Eleven sacks of rice. And one more.', dict(emo='firm', hear='doubt')),
           ('MINH', 'That makes twelve.', dict(emo='doubt')),
           ('SIX', 'Count it how you like. Just put nothing on top of it.', dict(act='point', post=.8)), wide=None)
    s.tell(['A thousand miles north, people were starving. These sacks were going to them.', 'On the way, all but one would be opened. Nobody could find out why she was guarding the last.'], 'WS', on=['MINH', 'TAM'], cam=PULL,
           do=[(0, 'SIX', 'face', -1), (.4, 'SIX', 'look', (560, 760))], post=2.6)
    s.card('TWELVE SACKS', 'A story of the Second World War', 'S5+1', 'E-.4')
    s.amb(STREAM, -4).amb(BIRDS, -4)
    s.music(SONG, -3, fade_in=2.)
    return s.cut('rice')


def s2():
    s = S('S2', 'Get in', 'HC-BG-084', 'cq_ngay_gio', 'outdoor', bg_opts=dict(gio='sang', bao_gao=False))
    s.put('SIX', 1120, -1)
    s.put('TAM', 1420, -1)
    s.put('MINH', 1720, -1)
    s.put('HOI', 500, 1, hidden=True)
    s.tell(['In the south, people were called by the order they were born in. So she was Auntie Six.', 'Tam rowed for her. He took that oar everywhere, even to weddings.'], 'WS', on=['SIX', 'MINH'], do=[(0, 'SIX', 'look', 'cam'), (5., 'TAM', 'look', 'cam'), (5.4, 'TAM', 'emo', 'HC-MOT-052')])
    s.tell('And Minh was a student from a relief society, sent along with a ledger, to make sure nobody was too generous.', 'MS', on=['TAM', 'MINH'], do=[(.5, 'MINH', 'gesture', 'HC-MOT-032')])
    s.shot('WS', on=['HOI', 'SIX'], lines=[('KE', 'An hour before they left, a man was standing on the bank.', dict(wait=.6))], do=[(0, 'HOI', 'show'), (0, 'HOI', 'move', 800, dict(dur=2.6)), (1., 'SIX', 'look', 'HOI')], post=.3)
    s.talk(('HOI', 'That village on your paper is mine. I know the road. I can carry.', dict(emo='worried')),
           ('SIX', 'Who have you got at home?', dict(emo='doubt')),
           ('HOI', 'A wife. Two children. One buffalo. They will have sold the buffalo.', dict(emo='tender')),
           ('SIX', 'Get in.', dict(emo='calm', wait=1.)),
           ('SIX', 'Sit far away from number twelve.', dict(emo='firm', frame='CU', post=.9)), wide=None, group=['HOI', 'SIX'])
    s.amb(STREAM, -4).amb(BIRDS, -6)
    return s.cut('wave')


def s3():
    s = S('S3', 'The broken road', 'HC-BG-052', 'ww1_binh_minh', 'outdoor', bg_opts=dict(troi='chieu', lua=0, thuyen=False))
    s.prop('HC-PRP-132', 960, 868, z=-10, scale=1.3, mui=0., khach=0, hang=3, sao=False, cheo=True)
    s.put('TAM', 1210, -1, y=828, z=-14)
    s.put('MINH', 930, 1, y=828, z=-14)
    s.tell(['Three years before, the south had sent the north more than a hundred and twenty-six thousand tons of rice.', 'In 1944 it was less than seven thousand.'], 'WS', at=(980, 520, 1.42), cam=SLIDE)
    s.tell('The rice was still growing. But the war had cut the railway into pieces, and food cannot jump.', 'WS', at=(980, 560, 1.75))
    s.talk(('MINH', 'There are more than twenty relief societies in the south now. All of them sending rice.', dict(emo='firm')),
           ('TAM', 'Twenty societies. And they gave us one boat, one old lady, and you.', dict(emo='smile', hear='surprised', post=1.)), wide=None)
    s.amb(WATER, -4).amb('HC-SFX-111', -8)
    s.music(QUIET, -4, fade_in=1.5)
    return s


def s4():
    s = S('S4', 'Sack one', 'HC-BG-080', 'cq_dem_vay', 'outdoor', bg_opts=dict(coc=False, suong=.6, gio_cat=0.))
    s.crowd(FOLK, 11, 120, 860, 862, 905, ['HC-MOT-009', 'HC-MOT-133', 'HC-MOT-007'], faces=1, seed=4, emo=['HC-MOT-235', 'HC-MOT-060'], drift=0., dim=.2)
    s.put('TAM', 1190, -1)
    s.put('SIX', 1520, -1, hidden=True)
    s.prop(SACKS, 1330, z=-20, chi=1, t1='S3')
    s.prop(POT, 1010, z=12, scale=.9, lua_=1., muc=.8, bat=3, t0='S7')
    s.tell(['On the sixth evening they pulled up on a beach, halfway up the coast.', 'There were people sitting on the sand. Nobody begged. Nobody spoke. They looked at the sacks.'], 'WS', at=(900, 660, 1.15), cam=PUSH, post=1.)
    s.hush('MCU', 'TAM', 2.4, emo='sad', do=[(0, 'TAM', 'look', (700, 760)), (1.4, 'TAM', 'look', (1330, 830))])
    s.shot('MS', on='TAM', dur=2.2, do=[(0, 'TAM', 'face', 1), (0, 'TAM', 'base', 'HC-MOT-007')], sfx=[(.5, POUR, 0)])
    s.shot('MS', on=['TAM', 'SIX'], lines=[('SIX', 'Who told you to open that?', dict(wait=.9))], do=[(0, 'TAM', 'base', 'HC-MOT-016'), (0, 'SIX', 'show'), (0, 'SIX', 'look', 'TAM'), (0, 'TAM', 'face', 1), ('L0', 'TAM', 'emo', 'HC-MOT-231')])
    s.talk(('TAM', 'My hand slipped.', dict(emo='doubt')),
           ('SIX', 'It slipped, and untied a knot?', dict(emo='doubt', frame='CU')),
           ('TAM', 'It slipped a few times.', dict(emo='sad', frame='CU', post=1.)), wide=None)
    s.shot('WS', at=(1050, 660, 1.35), lines=[('SIX', 'Then cook it thin. They have been hungry too long. A thick meal would kill them.', dict(wait=.5)), ('SIX', 'And one sack. Only one!', dict(wait=.5))], do=[(0, 'SIX', 'look', (700, 760)), (0, 'TAM', 'look', 'SIX')], post=1.)
    s.amb(WATER, -5).amb(FIRE, -8, 'S6')
    s.music(EMPTY, -4, t0='S1', fade_in=2.)
    return s.cut('match')


def s5():
    s = S('S5', 'Many rats', 'HC-BG-052', 'cq_dem_vay', 'outdoor', bg_opts=dict(troi='dem', lua=0, thuyen=False))
    s.prop('HC-PRP-132', 960, 868, z=-10, scale=1.3, mui=0., khach=0, hang=3, sao=False, cheo=False)
    s.prop('HC-PRP-157', 1075, 740, z=6, sang=1.)
    s.put('MINH', 900, 1, y=828, z=-14)
    s.put('SIX', 1230, -1, y=828, z=-14)
    s.talk(('MINH', 'The form has four columns. Lost. Damp. Rats. Other. Which one is this?', dict(emo='worried')),
           ('SIX', 'Rats.', dict(emo='calm', wait=.8)),
           ('MINH', 'Rats ate a whole sack in one night?', dict(emo='doubt')),
           ('SIX', 'Many rats.', dict(emo='firm', wait=.7, post=.7)))
    s.hush('MCU', 'MINH', 5., act='write', sfx=[(.4, PENCIL, 0)])
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S4+.6', t1='E', giay='thu', cho=.3, size=120, c='#2a1a14', speed=14., lines=['Sack one: rats.', 'Many rats.'])
    s.amb(WATER, -6).amb('HC-SFX-113', -10)
    return s


def s6():
    s = S('S6', 'Afraid of the damp', 'HC-BG-109', 'cq_som_mai', 'outdoor', bg_opts=dict(gio='sang', nguoi=False, vong=False))
    s.put('SIX', 1230, 1)
    s.put('TAM', 950, 1)
    s.prop(SACKS, 1440, z=-14, chi=12, t0='S1')
    s.vfx('HC-VFX-049', 560, 890, z=20, t0=0., t1='S1', scale=.55, so=('2', '3', '12'), start=2.4, het=6.4)
    s.tell(['Sack two hired an ox cart. Sack three went to a man at a checkpoint, so that he would not ask questions.'], 'WS', at=(820, 690, 1.45))
    s.tell('Sack twelve got a morning in the sun.', 'MS', on='SIX', dx=110, do=[(0, 'SIX', 'look', (1440, 800)), (.4, 'SIX', 'emo', 'HC-MOT-062')], post=.5)
    s.talk(('TAM', 'Why do you keep airing that one?', dict(emo='doubt', do=[(0, 'SIX', 'face', -1)])),
           ('SIX', "It's afraid of the damp."),
           ('TAM', "And the others aren't?", dict(emo='smile')),
           ('SIX', "The others won't be with us long enough to worry.", dict(emo='sad', post=1.1)), wide=None)
    s.amb(STREAM, -6).amb('HC-SFX-101', -9, 0, 5).amb(BIRDS, -5)
    s.music(LIGHT, -5, fade_in=1.)
    return s.cut('train')


def s7():
    s = S('S7', 'Waiting for the train', 'HC-BG-085', 'med_lang_chieu', 'outdoor', bg_opts=dict(gio='chieu'))
    s.put('SPARROW', 'mep-10', 1, 'sit_floor')
    s.put('HOI', 620, 1)
    s.put('SIX', 380, 1)
    s.tell(['The railway ended in the air. The bridge was at the bottom of the valley.', 'A girl was sitting at the very end of the track, keeping an eye on a bundle.'], 'WS', at=(960, 560, 1.), cam=PUSH, post=.6)
    s.shot('MS', on=['HOI', 'SPARROW'], lines=[('HOI', 'Who are you waiting for?', dict(wait=2.))], do=[(0, 'HOI', 'move', 'mep-290', dict(dur=1.8)), ('L0', 'HOI', 'emo', 'HC-MOT-062'), (1., 'SPARROW', 'face', -1), (1., 'SPARROW', 'look', 'HOI')])
    s.talk(('SPARROW', 'The train.', dict(emo='calm')),
           ('HOI', "The train can't cross here, little one.", dict(emo='sad')),
           ('SPARROW', 'Mother said that too. She said, wait here for somebody who knows where there is rice.', dict(emo='calm', frame='CU', hear='sad', post=1.5)), wide=None, group=['HOI', 'SPARROW'])
    s.tell('The bundle was a grown woman\'s jacket. Nobody asked the girl how long she had been waiting.', 'MS', on=['HOI', 'SPARROW'], do=[(0, 'HOI', 'look', (1180, 860))], post=.8)
    s.shot('MS', on=['SIX', 'HOI', 'SPARROW'], lines=[('SIX', 'Give me your hand. Come on. Any more questions and it will be dark.', dict(wait=1.6))], do=[(0, 'SIX', 'move', 'mep-150', dict(dur=1.5)), (0, 'HOI', 'move', 'mep-430', dict(dur=1.2)), ('L0', 'SIX', 'gesture', 'HC-MOT-028'), (1.2, 'SPARROW', 'look', 'SIX')], post=.4)
    s.tell('Her name meant Bird. She was so thin that everyone called her Sparrow.', 'CU', on='SPARROW', do=[(.4, 'SPARROW', 'emo', 'HC-MOT-059')], post=.6)
    s.amb(CICADA, -6).amb(WIND, -5)
    s.music(SONG, -4, t0='S1', fade_in=2.)
    return s


def s8():
    s = S('S8', 'Sack four', 'HC-BG-066', 'med_lang_chieu', 'outdoor', bg_opts=dict(troi='chieu'))
    s.crowd(FOLK, 7, 140, 760, 858, 890, ['HC-MOT-011', 'HC-MOT-010'], faces=1, seed=8, drift=9., dim=.15)
    s.put('TAM', 'giua+250', 1)
    s.put('MINH', 'giua-60', 1)
    s.put('SIX', 'ha+60', -1)
    s.prop(SACKS, 'giua+120', z=-6, chi=4, t1=3.2)
    s.tell(['Hundreds of people were carrying their goods across the gap, on foot, over whatever would hold them.', 'Sack four did not make it.'], 'WS', at=(960, 560, 1.05), cam=SLIDE, sfx=[('L1', 'HC-SFX-147', 0)], post=.6)
    s.shot('MCU', on='MINH', lines=[('MINH', "That's the society's rice! It belongs to the famine relief!", dict(wait=.3))], do=[(0, 'MINH', 'emo', 'HC-MOT-057'), (0, 'MINH', 'look', (900, 980))], post=.2)
    s.tell('Down in the water, a hundred hands were already scooping it up. In hats. In shirts. Nobody fought.', 'WS', at=(900, 760, 1.35), post=.3)
    s.shot('MCU', on='SIX', lines=[('SIX', 'Well, it is relieving the famine. Walk.', dict(wait=.6))], do=[(0, 'SIX', 'look', 'MINH'), ('L0', 'SIX', 'emo', 'HC-MOT-063')], post=.8)
    s.amb(STREAM, 0).amb('HC-SFX-031', -6)
    return s.cut('ripple')


def s9():
    s = S('S9', 'It sounds different', 'HC-BG-039', 'ww1_lan_dem', 'outdoor', bg_opts=dict(troi='dem', lua=True))
    s.put('SIX', 1500, -1, 'asleep')
    s.prop(STUMP, 1502, z=-4, cao=70)
    s.prop(SACKS, 1640, z=-12, chi=12)
    s.put('TAM', 660, 1)
    s.put('MINH', 960, -1)
    s.put('SPARROW', 1200, -1, 'sit_floor')
    s.tell('That night Auntie Six slept sitting up, with her fingers through the knot of number twelve.', 'MS', on='SIX', dx=60, cam=PUSH, post=.5)
    s.talk(('TAM', 'Eight years I have worked for her. I never saw her hold on to anything like that. Not even money.', dict(emo='doubt', tone='quiet')),
           ('MINH', "Maybe it isn't rice.", dict(emo='doubt', tone='quiet')),
           ('TAM', 'What else would you put in a rice sack?', dict(tone='quiet', hear='worried')), group=['TAM', 'MINH'])
    s.shot('CU', on='SPARROW', lines=[('SPARROW', 'It sounds different.', dict(wait=.5)), ('SPARROW', 'I slept next to it. The others go: shhh. That one rustles.', dict(wait=.4))], do=[(0, 'SPARROW', 'look', 'MINH')], post=.6)
    s.hush('MS', ['TAM', 'MINH'], 2.4, emo='surprised', do=[(.3, 'TAM', 'look', 'SIX'), (.3, 'MINH', 'face', 1), (.5, 'MINH', 'look', 'SIX')])
    s.amb(NIGHT, -2).amb(FIRE, -4)
    s.music(TENSE, -5, t0='S1', fade_in=2.)
    return s.cut('mist')


def s10():
    s = S('S10', 'The quiet queue', 'HC-BG-050', 'ww1_ben_cang', 'outdoor', bg_opts=dict(troi='som'))
    s.crowd(FOLK, 12, 900, 1840, 872, 905, ['HC-MOT-010', 'HC-MOT-001'], faces=-1, seed=6, emo=['HC-MOT-235', 'HC-MOT-060'], drift=-3., dim=.12)
    s.prop('HC-PRP-142', 170, z=-30, scale=.8, mo=0., tuong=False, sang=0., khoa=False)
    s.prop('HC-PRP-142', 330, z=-28, scale=.74, mo=0., tuong=False, sang=0., khoa=False, kieu='pano')
    s.prop(POT, 800, z=14, scale=.9, muc=.7, bat=2)
    s.put('SIX', 660, 1, SERVE)
    s.put('HOI', 330, 1, hidden=True)
    s.put('MINH', 520, -1, hidden=True)
    s.tell(['In June they came to a market that sold only pieces of houses. Doors. Beams. The bowl from the family altar.', 'They cooked sack five right there.'], 'WS', at=(900, 640, 1.08), cam=SLIDE)
    s.tell('And the people made a queue. Very straight. Very quiet.', 'WS', at=(1230, 700, 1.5), post=1.2)
    s.shot('MS', on=['HOI', 'MINH'], lines=[('MINH', "Why doesn't anybody push?", dict(wait=.5, tone='quiet')), ('HOI', 'Pushing takes strength.', dict(wait=1.))], do=[(0, 'HOI', 'show'), (0, 'MINH', 'show'), (0, 'MINH', 'look', 'HOI'), (0, 'HOI', 'look', (1200, 700)), ('L1', 'MINH', 'emo', 'HC-MOT-054')], post=1.5)
    s.amb(SPOONS, -7).amb(WIND, -4)
    return s


def s11():
    s = S('S11', 'A white shirt', 'HC-BG-015', 'cq_ngay_gio', 'yard', bg_opts=dict(suong=0., xuan=True))
    s.put('MINH', 'gieng+190', 1)
    s.put('TAM', 'gieng+490', -1)
    s.tell('Minh had one shirt. It had been white. He washed it at a well for an hour, and then he gave up.', 'WS', at=(960, 640, 1.2), sfx=[(.5, 'HC-SFX-146', -2)], do=[(1., 'MINH', 'gesture', 'HC-MOT-041')])
    s.shot('MCU', on='MINH', lines=[('KE', 'He gave up on the four columns too. He started writing down the name of every village that had eaten.', dict(wait=.3))], do=[(0, 'MINH', 'gesture', 'HC-MOT-031')], sfx=[(1., PENCIL, 0)], post=.3)
    s.talk(('TAM', 'If the society sees that book, they will throw you out.', dict(emo='smile')),
           ('MINH', 'One day somebody will ask where the rice went.', dict(emo='firm')),
           ('TAM', "Nobody's asking.", dict(emo='doubt')),
           ('MINH', "Then I'm asking.", dict(emo='firm', frame='CU', post=1.1)), wide=None)
    s.amb(BIRDS, -4).amb(CICADA, -8)
    s.music(QUIET, -4, fade_in=1.5)
    return s


def s12():
    s = S('S12', 'Sack six', 'HC-BG-045', 'med_lang_chieu', 'outdoor', bg_opts=dict())
    s.put('SIX', 880, 1)
    s.who('WOMAN', 'HC-CHR-023', 1330, -1, 'tired', V['WOMAN'])
    s.who('KID', 'HC-CHR-153', 1210, -1, 'stand')
    s.prop(SACKS, 1080, z=8, chi=6, t0='S4+.9')
    s.tell('On the great road, a woman stopped them. She did not ask for food.', 'WS', on=['SIX', 'WOMAN'], cam=PUSH)
    s.shot('MCU', on='WOMAN', lines=[('WOMAN', 'Take the older one. He can mind a buffalo. He eats very little.', dict(wait=.5))], do=[(0, 'WOMAN', 'look', 'SIX'), (0, 'WOMAN', 'emo', 'HC-MOT-054')], post=1.4)
    s.hush('CU', 'KID', 2.2, do=[(0, 'KID', 'look', 'SIX')])
    s.shot('CU', on='SIX', lines=[('SIX', "I haven't got a buffalo.", dict(wait=.8))], do=[(0, 'SIX', 'look', 'KID'), ('L0', 'SIX', 'emo', 'HC-MOT-058')], post=.4)
    s.shot('WS', on=['SIX', 'WOMAN'], lines=[('SIX', "Number six. That one's mine anyway. Take it. And don't follow us, we're slow.", dict(wait=1.6))], sfx=[(.9, 'HC-SFX-063', 2)], do=[(0, 'SIX', 'gesture', 'HC-MOT-028'), (1.1, 'WOMAN', 'look', (1080, 840)), (1.2, 'WOMAN', 'emo', 'HC-MOT-059'), ('L0e-.8', 'SIX', 'face', -1), ('L0e-.6', 'SIX', 'move', 700, dict(dur=1.4))], post=.9)
    s.shot('MCU', on='SIX', lines=[('SIX', 'What are you standing there for? Hide it in the bushes, silly girl, before somebody sees!', dict(wait=.5))], do=[(0, 'SIX', 'look', (400, 700)), ('L0', 'SIX', 'emo', 'HC-MOT-055')], post=.6)
    s.tell('She shouted it with her back turned, and she kept her back turned for a long time.', 'WS', on=['SIX', 'WOMAN'], cam=PULL, do=[(0, 'WOMAN', 'base', 'HC-MOT-008')], post=1.2)
    s.amb(WIND, -3).amb(CICADA, -9)
    s.music(EMPTY, -3, t0='S4', fade_in=2.)
    return s.cut('earth')


def s13():
    s = S('S13', 'Everybody was right', 'HC-BG-110', 'cq_dem_vay', 'outdoor', bg_opts=dict(gio='truoc_sang', den=0))
    s.prop(SACKS, 960, z=-16, con=6, rong=False)
    s.put('HOI', 560, 1)
    s.put('TAM', 1390, -1)
    s.put('SIX', 1660, -1)
    s.vfx('HC-VFX-076', 1190, 890, z=10, s=.8)
    s.tell('Six sacks left. That night Hoi took off his hat, laid it on one of them, and would not pick it up.', 'WS', at=(1080, 640, 1.12), cam=PUSH, do=[(0, 'HOI', 'look', (900, 780))])
    s.talk(('HOI', 'This one is for my children.', dict(emo='firm')),
           ('TAM', 'Uncle Hoi, we said we would...', dict(emo='worried')),
           ('HOI', "You are being kind with my children's rice.", dict(emo='angry', frame='CU', post=1.)),
           ('TAM', "Other people's children were sitting right in front of us!", dict(emo='angry')),
           ('HOI', 'I know. I walked past them. Do you think I dared to look?', dict(emo='sad', frame='CU', post=1.5)), wide=None, group=['HOI', 'TAM'])
    s.tell('They were all right. That was the trouble with it.', 'WS', at=(1080, 640, 1.12), post=.3)
    s.shot('MCU', on='SIX', lines=[('SIX', 'We leave early. Open what has to be opened. Not the last one.', dict(wait=.5))], do=[(0, 'SIX', 'look', (900, 780)), ('L0', 'SIX', 'emo', 'HC-MOT-060')], post=.8)
    s.amb(NIGHT, -3).amb(THUNDER, -8)
    return s


def s14():
    s = S('S14', 'People still laugh here', 'HC-BG-065', 'cq_ngay_gio', 'outdoor', bg_opts=dict(troi='sang', yet=False))
    s.crowd(['HC-CHR-153'], 7, 1080, 1800, 866, 905, ['HC-MOT-016', 'HC-MOT-009', 'HC-MOT-007'], seed=5, emo=['HC-MOT-052', 'HC-MOT-240'], dim=.1)
    s.prop(POT, 760, z=12, scale=.95, muc=.95, bat=4, phen=False)
    s.put('SIX', 610, 1, STIR)
    s.put('SPARROW', 1000, -1)
    for x, d in ((300, .9), (1500, .8), (1840, .7)):
        s.vfx('HC-VFX-005', x, 470, z=-40, scale=.5)
    s.tell(['The next village still had some luck. Its young men brought firewood and wild greens, and sack seven went twice as far.', 'For the first time in weeks, there was smoke from more than one kitchen.'], 'WS', at=(960, 600, 1.05), cam=CRANE_DOWN, sfx=[(.4, 'HC-SFX-056', -4)])
    s.talk(('SPARROW', 'Auntie, people still laugh here!', dict(emo='smile')),
           ('SIX', 'Eat first. Laugh after.', dict(emo='smile', post=1.)), wide='MS')
    s.amb(SPOONS, -7).amb(BIRDS, -5).amb('HC-SFX-031', -8)
    s.music(LIGHT, -4, fade_in=1.)
    return s


def s15():
    s = S('S15', 'A fast boy', 'HC-BG-047', 'cq_dem_vay', 'outdoor', bg_opts=dict(suong=1.2, lua=0))
    s.who('BOY', 'HC-CHR-010', 1130, -1, 'tired', V['BOY'])
    s.put('TAM', 820, 1)
    s.prop(SACKS, 1290, z=-8, chi=8)
    s.tell('At the next river, somebody stole sack eight. Tam ran after him. It was not a long chase.', 'WS', on=['TAM', 'BOY'], cam=PUSH, sfx=[(.6, 'HC-SFX-155', -3)])
    s.talk(('BOY', 'Are you going to hit me? Then do it first, and take it back after.', dict(emo='afraid')),
           ('TAM', 'How old are you?', dict(emo='surprised')),
           ('BOY', 'Fourteen.', dict(emo='sad')),
           ('TAM', "You're carrying it wrong. You'll break your back. Give it here. Where's your house?", dict(emo='tender', post=1.2)), wide=None)
    s.amb(FROGS, -3).amb(NIGHT, -6)
    return s


def s15b():
    s = S('S15B', 'Lime on his shoulder', 'HC-BG-066', 'cq_som_mai', 'outdoor', bg_opts=dict(troi='sang'))
    s.put('SIX', 1120, -1)
    s.put('TAM', 430, 1)
    s.tell('He came back at dawn with nothing.', 'WS', on=['TAM', 'SIX'], do=[(0, 'TAM', 'move', 800, dict(dur=2.8)), (.6, 'SIX', 'look', 'TAM')])
    s.talk(('TAM', "Couldn't catch him. Fast, that boy.", dict(emo='fading_smile')),
           ('SIX', 'Then why have you got the number eight on your shoulder?', dict(emo='doubt', post=.4)), wide=None)
    s.hush('MCU', 'TAM', 2.4, emo='HC-MOT-231', do=[(.5, 'TAM', 'look', (700, 700))])
    s.amb('HC-SFX-041', -3).amb('HC-SFX-101', -8, 0, 6)
    return s.cut('page')


def hut(id, title, **k):
    s = S(id, title, 'HC-BG-017', 'cq_kho_thoc', 'hut', bg_opts=dict(den=False, mam=False))
    s.who('CHILD', 'HC-CHR-153', 620, 1, CURLED)
    s.put('SIX', 1080, -1)
    s.put('SPARROW', 400, 1)
    s.prop(SACKS, 1270, z=-8, chi=12)
    s.amb(CICADA, -2)
    return s


def s16():
    s = hut('S16', 'Do not touch it')
    s.put('TAM', 830, 1)
    s.tell('In the worst heat of June, a child fell down in front of them. They carried it into an empty hut.', 'WS', at=(880, 660, 1.2), cam=PUSH)
    s.shot('MCU', on='TAM', lines=[('TAM', "It isn't waking up. The other sacks are back on the road. This one is here.", dict(wait=.4))], do=[(0, 'TAM', 'look', (620, 850)), ('L0', 'TAM', 'emo', 'HC-MOT-057'), ('L0+3', 'TAM', 'look', (1270, 830))], post=.3)
    s.shot('MS', on=['TAM', 'SIX'], dur=1.9, do=[(0, 'TAM', 'move', 960, dict(dur=.8)), (.3, 'SIX', 'move', 1210, dict(dur=.6)), (.3, 'SIX', 'emo', 'HC-MOT-057'), (1.1, 'SIX', 'face', -1)], sfx=[(.4, STEPS, 0)])
    s.talk(('SIX', "Don't touch it!", dict(emo='angry', frame='CU')),
           ('TAM', 'Who are you saving it for? Are you going to sell it?', dict(emo='angry')),
           ('SIX', 'Open this, and you kill a whole village.', dict(emo='firm', frame='CU')),
           ('TAM', 'What village? There is a child on the floor!', dict(emo='angry', frame='CU', post=.5)), wide=None, group=['TAM', 'SIX'])
    s.shot('MS', on='SIX', lines=[('SIX', "Number nine is on the cart. Run. I'll keep it cool. Run!", dict(wait=.8))], do=[(0, 'SIX', 'look', 'TAM'), ('L0', 'SIX', 'emo', 'HC-MOT-055'), ('L0', 'SIX', 'gesture', 'HC-MOT-030')], post=.4)
    s.music(TENSE, -2, t0='S1', fade_in=1.)
    return s


def s17():
    s = S('S17', 'Run', 'HC-BG-045', 'cq_ngay_gio', 'outdoor')
    s.put('TAM', 240, 1)
    s.tell('He ran. It was two miles there, and two miles back with a sack on his shoulder.', 'WS', at=(960, 660, 1.35), do=[(0, 'TAM', 'move', 1680, dict(dur=6.4, gait='HC-MOT-021'))], sfx=[(.2, 'HC-SFX-155', -2)], post=.2)
    s.amb(CICADA, 0).amb(STEPS, -2)
    s.music(TENSE, -2)
    return s


def s17b():
    s = hut('S17B', 'Swallow')
    s.put('TAM', 1500, -1, 'squat')
    s.shot('MS', on=['SIX', 'CHILD'], lines=[('SIX', 'Swallow. Good. And again.', dict(wait=1.2, tone='quiet'))], do=[(-1, 'SIX', 'move', 800, dict(dur=.1)), (0, 'SIX', 'base', 'HC-MOT-007'), (0, 'SIX', 'look', (640, 860)), (0, 'SIX', 'emo', 'HC-MOT-062'), ('L0e', 'CHILD', 'base', 'HC-MOT-009')], post=1.)
    s.shot('MCU', on='SPARROW', lines=[('SPARROW', 'Auntie, are you crying?', dict(wait=.5))], do=[(0, 'SPARROW', 'look', 'SIX')])
    s.shot('CU', on='SIX', lines=[('SIX', "It's sweat. In this heat.", dict(wait=.7))], do=[(0, 'SIX', 'look', 'SPARROW'), (0, 'SIX', 'emo', 'HC-MOT-055')], post=1.2)
    s.tell('Tam and Auntie Six did not speak to each other for two days.', 'WS', at=(1050, 680, 1.25), do=[(0, 'TAM', 'look', (1900, 700)), (0, 'TAM', 'emo', 'HC-MOT-058')], post=.8)
    s.music(EMPTY, -4, fade_in=2.)
    return s.cut('lights')


def s18():
    s = S('S18', 'The letter', 'HC-BG-109', 'ww1_lan_dem', 'outdoor', bg_opts=dict(gio='dem', nguoi=False, vong=False))
    s.put('SIX', 1290, -1, 'asleep')
    s.prop(STUMP, 1292, z=-4, cao=70)
    s.prop(SACKS, 1430, z=-12, chi=12)
    s.put('MINH', 960, 1)
    s.tell(['On the third night, a paper slipped out of her jacket while she slept.', 'Minh only meant to put it back.'], 'WS', on=['MINH', 'SIX'], cam=PUSH, do=[(.5, 'MINH', 'look', (1240, 860)), (3.4, 'MINH', 'gesture', 'HC-MOT-211')])
    s.shot('MCU', on='MINH', lines=[('KE', 'He read it. Then he read it again.', dict(wait=1.4))], do=[(0, 'MINH', 'gesture', 'HC-MOT-036'), (0, 'MINH', 'emo', 'HC-MOT-064'), ('L0e', 'MINH', 'emo', 'HC-MOT-225')], sfx=[(.4, 'HC-SFX-005', 0)], post=1.4)
    s.shot('CU', on='SIX', lines=[('SIX', 'Finished, student?', dict(wait=.9, tone='quiet'))], do=[(.4, 'SIX', 'set', dict(lid=1., head=2, neck=6, looky=0.)), (.4, 'SIX', 'look', 'MINH')], post=.4)
    s.talk(('MINH', 'You knew this before we even left.', dict(emo='sad', tone='quiet')),
           ('SIX', 'And if I had said it out loud? Who would have carried?', dict(emo='tired', tone='quiet', post=1.)), wide=None)
    s.tell('Minh was a man who wrote everything down. That night, for the first time, he did not write anything.', 'WS', on=['MINH', 'SIX'], cam=PULL, do=[(1., 'MINH', 'gesture', 'HC-MOT-035')], post=.8)
    s.amb(NIGHT, -3).amb(STREAM, -7)
    s.music(TENSE, -5, t0='S1', fade_in=2.)
    return s


def s19():
    s = S('S19', 'Counted short', 'HC-BG-037', 'cq_som_mai', 'outdoor')
    s.put('SIX', 900, 1)
    s.put('MINH', 620, 1)
    s.put('HOI', 1500, 1)
    s.tell('In the morning there were two of them keeping the secret. Up ahead, Hoi was walking faster and faster. He could smell home.', 'WS', at=(1000, 600, 1.05), cam=SLIDE,
           do=[(0, 'HOI', 'move', 1980, dict(dur=8.)), (0, 'SIX', 'move', 1080, dict(dur=8.)), (0, 'MINH', 'move', 790, dict(dur=8.))], sfx=[(.2, STEPS, -4)])
    s.talk(('MINH', 'You complained nine times. And nine times, you gave.', dict(emo='tender', do=[(0, 'SIX', 'face', -1)])),
           ('SIX', 'That rice belonged to the road. I had it all counted before we left.', dict(emo='tired', frame='CU')),
           ('SIX', 'I counted short.', dict(emo='sad', frame='CU', wait=.9, post=1.4)), wide=None)
    s.amb('HC-SFX-065', -3).amb(BIRDS, -6)
    return s.cut('wave')


def s20():
    s = S('S20', 'Sack ten', 'HC-BG-080', 'med_lang_chieu', 'outdoor', bg_opts=dict(coc=False, suong=.2, gio_cat=0.))
    s.crowd(FOLK, 9, 1160, 1860, 868, 905, ['HC-MOT-009', 'HC-MOT-010', 'HC-MOT-001'], faces=-1, seed=11, emo=['HC-MOT-060', 'HC-MOT-062'], dim=.15)
    s.prop(POT, 960, z=12, scale=.92, muc=.85, bat=4, phen=False)
    s.put('SIX', 820, 1, STIR)
    s.put('TAM', 500, 1)
    s.put('HOI', 260, 1)
    s.tell('At the last big river, Auntie Six opened sack ten herself, before anyone could ask.', 'WS', at=(960, 640, 1.1), cam=PUSH, sfx=[(1., POUR, -2)])
    s.talk(('TAM', "We've got two sacks left, and you open one?", dict(emo='surprised')),
           ('SIX', "We're nearly there. What's the use of saving it now?", dict(emo='calm', post=.4)), wide=None, group=['TAM', 'SIX'])
    s.shot('MCU', on='HOI', lines=[('HOI', 'What do you mean, what is the use?', dict(wait=.6))], do=[(0, 'HOI', 'look', 'SIX'), ('L0', 'HOI', 'emo', 'HC-MOT-056')], post=.4)
    s.hush('CU', 'SIX', 3., emo='sad', do=[(0, 'SIX', 'look', (980, 800))])
    s.amb(STREAM, -5).amb(SPOONS, -9)
    return s


def s21():
    s = S('S21', 'Fast or slow', 'HC-BG-008', 'ww1_lan_dem', 'outdoor', bg_opts=dict(den=True, troi='dem'))
    s.put('HOI', 560, 1)
    s.put('SIX', 1130, -1)
    s.put('SPARROW', 850, -1)
    s.prop('HC-PRP-125', 655, 806, z=8, scale=.17)
    s.prop('HC-PRP-125', 745, 806, z=8, scale=.17)
    s.tell('Hoi had been carving all the way north. Two little buffaloes, out of driftwood. One for each child.', 'MS', on=['HOI', 'SPARROW'], cam=PUSH, do=[(0, 'HOI', 'look', (700, 790)), (0, 'SPARROW', 'look', (700, 790)), (1., 'SPARROW', 'emo', 'HC-MOT-240')])
    s.talk(('HOI', 'I have one question. Then I will leave you alone.', dict(emo='tired')),
           ('HOI', 'When we get there tomorrow, should I walk fast? Or should I walk slowly?', dict(emo='sad', frame='CU', hear='sad', post=1.5)),
           ('SIX', 'Walk steady.', dict(emo='tears', frame='CU', post=1.)),
           ('HOI', 'Yes. I understand.', dict(emo='tears', frame='CU', post=1.6)), wide=None, group=['HOI', 'SIX'])
    s.amb(NIGHT, -4)
    s.music(EMPTY, -3, t0='S2', fade_in=2.)
    return s.cut('glow')


def s22():
    s = S('S22', 'The gate', 'HC-BG-086', 'ww1_ben_cang', 'outdoor')
    s.put('ELDER', 'duong-10', -1)
    s.crowd(['HC-CHR-153'], 6, 1450, 1860, 872, 900, ['HC-MOT-016', 'HC-MOT-009'], faces=-1, seed=3, emo=['HC-MOT-235'], dim=.1)
    s.put('HOI', 420, 1)
    s.put('SIX', 160, 1)
    s.tell(['At the end of June, they reached the village. The gate was still there. The bamboo was still there.', 'One old man was waiting, and seven children. No dogs. No chickens.'], 'WS', at=(960, 560, 1.), cam=PUSH, do=[(0, 'HOI', 'move', 1010, dict(dur=11.))], wait=1., post=1.)
    s.talk(('ELDER', 'Hoi? Is that you?', dict(emo='tender')),
           ('HOI', "It's me, sir. My house...", dict(emo='afraid')),
           ('ELDER', 'The well is still there. Your girl is with her aunt, in the next village. She is alive.', dict(emo='tender')),
           ('HOI', 'And?', dict(emo='worried', frame='CU', wait=.7)),
           ('ELDER', 'No. Not the other two.', dict(emo='sad', frame='CU', wait=.9, post=1.6)), wide='MS')
    s.shot('CU', on='HOI', lines=[('HOI', 'One.', dict(wait=1.))], do=[(0, 'HOI', 'emo', 'HC-MOT-055'), (0, 'HOI', 'look', (1200, 860))], post=1.)
    s.shot('MS', on=['HOI', 'ELDER'], lines=[('ELDER', 'One. Sit down first.', dict(wait=.5))], do=[('L0', 'ELDER', 'gesture', 'HC-MOT-043'), ('L0e', 'HOI', 'base', 'HC-MOT-133')], post=2.)
    s.amb(BAMBOO, -2).amb(WIND, -5)
    s.music(SONG, -6, t0='S6', fade_in=2.)
    return s


def s23():
    s = S('S23', 'The last sack', 'HC-BG-086', 'trung_tinh', 'outdoor', bg_opts=dict(mua='may'))
    s.prop(SACKS, 960, z=6, chi=12, scale=1.15)
    s.put('TAM', 1180, -1)
    s.put('SIX', 730, 1)
    s.put('ELDER', 1500, -1)
    s.put('MINH', 460, 1)
    s.put('HOI', 200, 1)
    s.put('SPARROW', 1330, -1)
    s.tell('At noon, Auntie Six took her fingers out of the knot.', 'WS', at=(960, 620, 1.12), cam=PUSH)
    s.shot('MS', on=['SIX', 'TAM'], lines=[('SIX', 'Go on, then. You have wanted to for six weeks.', dict(wait=.5))], do=[(0, 'SIX', 'look', 'TAM'), ('L0e', 'TAM', 'gesture', SEED)], sfx=[('L0e+.6', 'HC-SFX-024', 0)], post=1.6)
    s.shot('MCU', on='TAM', lines=[('TAM', "This isn't rice. It's still in the husk.", dict(wait=.6)), ('TAM', "It's seed.", dict(wait=1.2))], do=[(0, 'TAM', 'look', (1010, 800)), (.5, 'TAM', 'gesture', SEED), (0, 'TAM', 'emo', 'HC-MOT-061'), ('L1', 'TAM', 'emo', 'HC-MOT-225')], post=1.2)
    s.shot('MCU', on='MINH', lines=[('MINH', '"To the relief society. Please do not send our village any rice."', dict(wait=.5))], do=[(0, 'MINH', 'gesture', 'HC-MOT-036'), (0, 'MINH', 'look', (560, 720))], sfx=[(.2, 'HC-SFX-005', 0)], post=.5)
    s.shot('MCU', on='ELDER', cam=PUSH, lines=[('ELDER', '"There are not many of us left to eat it. If you feel for us, send seed."', dict(wait=.6)), ('ELDER', '"We still have the land, and a few children. That is still a village."', dict(wait=.6))], do=[(0, 'ELDER', 'look', 'MINH'), (0, 'ELDER', 'emo', 'HC-MOT-062')], post=1.5)
    s.shot('CU', on='HOI', lines=[('HOI', 'You knew. When I got into your boat, you knew.', dict(wait=.5))], do=[(0, 'HOI', 'look', 'SIX'), ('L0', 'HOI', 'emo', 'HC-MOT-055')], post=.7)
    s.shot('CU', on='SIX', lines=[('SIX', 'If I had told you, could you have carried it?', dict(wait=.6))], do=[(0, 'SIX', 'face', -1), (0, 'SIX', 'look', 'HOI'), ('L0', 'SIX', 'emo', 'HC-MOT-055')], post=1.2)
    s.shot('CU', on='HOI', lines=[('HOI', 'No.', dict(wait=.6))], do=[(0, 'HOI', 'look', 'SIX')], post=1.4)
    s.amb(BAMBOO, -4).amb(THUNDER, -7)
    s.music(LAST, -4, t0='S2', fade_in=3.)
    return s


def s23b():
    s = S('S23B', 'You ran', 'HC-BG-086', 'trung_tinh', 'outdoor', bg_opts=dict(mua='may'))
    s.prop(SACKS, 1010, z=6, chi=12, scale=1.15)
    s.put('SIX', 760, 1)
    s.put('TAM', 1190, -1)
    s.put('ELDER', 1470, -1)
    s.put('SPARROW', 1660, -1)
    s.talk(('TAM', 'Auntie. In that hut. I had my hands on the knot.', dict(emo='sad')),
           ('SIX', 'You did. And then you ran.', dict(emo='tender')),
           ('SIX', "That's the part I remember.", dict(emo='smile', frame='CU', hear='tears', post=1.3)), wide=None, group=['TAM', 'SIX'])
    s.shot('MS', on=['ELDER', 'SPARROW'], lines=[('ELDER', 'It is very dry, this seed. Somebody took good care of it.', dict(wait=.4)), ('SPARROW', 'She slept sitting up.', dict(wait=.5))], do=[(0, 'ELDER', 'gesture', SEED), ('L1', 'ELDER', 'look', 'SPARROW')], post=.8)
    s.tell('The hungry children looked at the golden grain, and not one of them asked to eat it. They were farmers.', 'MCU', on='SPARROW', do=[(0, 'SPARROW', 'look', (1010, 820))], post=.9)
    s.amb(BAMBOO, -4)
    s.music(LAST, -5)
    return s.cut('rice')


def s24():
    s = S('S24', 'Forty packets', 'HC-BG-035', 'med_lang_chieu', 'room')
    s.put('SIX', 1150, -1)
    s.put('SPARROW', 850, 1)
    s.put('MINH', 560, 1)
    s.prop(SACKS, 1320, z=-10, chi=11)
    s.tell('Sack eleven was the only one that village ate. She divided it into forty packets of leaves, one for each day until the greens came up.', 'WS', at=(960, 640, 1.15), cam=PUSH)
    s.talk(('SPARROW', 'Forty. And what happens after forty?', dict(emo='worried', do=[(0, 'SPARROW', 'gesture', 'HC-MOT-202')])),
           ('SIX', 'Then there are vegetables.', dict(emo='calm')),
           ('SPARROW', 'And after the vegetables?', dict(emo='doubt')),
           ('SIX', 'Then there is rice. And stop counting so far ahead.', dict(emo='smile', post=.9)), wide=None)
    s.amb('HC-SFX-040', -4).amb(BIRDS, -6)
    return s.cut('mist')


def s25():
    s = S('S25', 'What ducks', 'HC-BG-086', 'ww2_pho_mua', 'outdoor', bg_opts=dict(mua='mua'))
    s.crowd(['HC-CHR-153'], 6, 1180, 1800, 872, 905, ['HC-MOT-016', 'HC-MOT-007'], seed=9, emo=['HC-MOT-052', 'HC-MOT-240'], dim=.1)
    s.put('TAM', 560, 1)
    s.put('ELDER', 860, -1)
    s.put('HOI', 1200, 1)
    s.who('GIRL', 'HC-CHR-153', 1900, -1, 'stand', hidden=True)
    s.tell('In July, the rain came. South and north went out to sow together, and argued about it all day.', 'WS', at=(960, 580, 1.02), cam=CRANE_DOWN, do=[(.6, 'TAM', 'gesture', WINNOW)])
    s.talk(('TAM', "Where I come from, we throw it like this!", dict(emo='smile', do=[('L0', 'TAM', 'gesture', 'HC-MOT-028')])),
           ('ELDER', 'Throw it like that, and the ducks will eat it.', dict(emo='firm')),
           ('TAM', 'What ducks?', dict(emo='doubt', wait=.6)),
           ('ELDER', 'True. Throw it.', dict(emo='smile', wait=.9, post=.7)), wide='MS', group=['TAM', 'ELDER'])
    s.amb(RAIN, -2).amb(THUNDER, -9)
    s.music(SONG, -3, fade_in=1.5)
    return s


def s25b():
    s = S('S25B', 'It is yours', 'HC-BG-086', 'ww2_pho_mua', 'outdoor', bg_opts=dict(mua='mua'))
    s.put('HOI', 800, 1)
    s.who('GIRL', 'HC-CHR-153', 1130, -1, 'stand')
    s.prop('HC-PRP-125', 965, 850, z=8, scale=.2, t0='S2')
    s.tell('And on the road by the gate, somebody was watching them.', 'WS', on=['HOI', 'GIRL'], do=[(0, 'HOI', 'face', -1), (2.2, 'HOI', 'face', 1), (2.4, 'HOI', 'look', 'GIRL')], post=.6)
    s.hush('CU', 'GIRL', 2.4, emo='surprised', do=[(0, 'GIRL', 'look', 'HOI')])
    s.shot('MS', on=['HOI', 'GIRL'], lines=[('HOI', "It's Father. That buffalo is yours.", dict(wait=1.4))], do=[(0, 'HOI', 'base', 'HC-MOT-007'), (0, 'HOI', 'look', 'GIRL'), ('L0', 'HOI', 'emo', 'HC-MOT-238'), ('L0e', 'GIRL', 'emo', 'HC-MOT-238')], post=1.4)
    s.tell('He had carved two. He gave the second one to Sparrow. Nobody asked him why.', 'MCU', on='HOI', do=[(0, 'HOI', 'emo', 'HC-MOT-062')], post=1.2)
    s.amb(RAIN, -4)
    s.music(SONG, -3)
    return s.cut('page')


def s26():
    s = S('S26', 'Not finished', 'HC-BG-035', 'cq_som_mai', 'room')
    s.put('MINH', 760, 1)
    s.put('SIX', 1080, -1)
    s.put('TAM', 1380, -1)
    s.tell('Before they went home, Minh read her the ledger. Twelve sacks, twelve lines. The word lost was not in it.', 'WS', on=['MINH', 'TAM'], cam=PUSH, sfx=[(.5, 'HC-SFX-124', 0)])
    s.shot('MS', on='MINH', lines=[('MINH', 'Sack one. A beach. Many rats.', dict(wait=.4)), ('MINH', 'Sack four. A stream. Everyone had a share.', dict(wait=.5)), ('MINH', 'Sack six. A mother. Sack eight. A fast boy.', dict(wait=.5))], do=[(0, 'MINH', 'gesture', 'HC-MOT-036')], post=.4)
    s.hush('MS', ['SIX', 'TAM'], 2.2, emo='smile', do=[(.4, 'SIX', 'face', 1), (.5, 'SIX', 'look', 'TAM'), (.8, 'TAM', 'emo', 'HC-MOT-227')])
    s.shot('MCU', on='SIX', lines=[('SIX', 'And twelve? What did you write for twelve?', dict(wait=.4))], do=[(0, 'SIX', 'face', -1), (0, 'SIX', 'look', 'MINH')])
    s.shot('MCU', on='MINH', lines=[('MINH', 'Sack twelve. Not finished.', dict(wait=.6))], do=[(0, 'MINH', 'look', 'SIX'), ('L0', 'MINH', 'emo', 'HC-MOT-052')], post=1.6)
    s.amb(BIRDS, -5).amb(WIND, -8)
    s.music(QUIET, -4, fade_in=2.)
    return s.cut('rice')


def s27():
    s = S('S27', 'Up to my belly', 'HC-BG-086', 'med_lang_chieu', 'outdoor', bg_opts=dict(xanh=True))
    s.put('SPARROW', 1050, -1)
    s.put('SIX', 640, 1)
    for row, (y, k) in enumerate(((890, 1.35), (928, 1.45), (975, 1.6), (1030, 1.75), (1096, 1.95))):
        for n in range(12):
            s.prop('HC-PRP-088', 830 + 104 * n + 50 * (row % 2) - 34 * row, y, z=10 + row, scale=k, flip=(n + row) % 2 == 0, chi='ma')
    s.shot('WS', at=(980, 690, 1.4), cam=PUSH, lines=[('KE', 'Autumn, 1945.', dict(wait=.8)), ('SPARROW', "Auntie! It's up to my belly!", dict(wait=.8))], do=[('L1', 'SPARROW', 'gesture', 'HC-MOT-028'), (0, 'SPARROW', 'look', 'SIX'), (.4, 'SPARROW', 'emo', 'HC-MOT-240')], post=.6)
    s.shot('MCU', on='SIX', lines=[('SIX', 'Then get out of its way, and let it grow.', dict(wait=.4))], do=[(0, 'SIX', 'look', 'SPARROW'), ('L0', 'SIX', 'emo', 'HC-MOT-238')], post=1.4)
    s.tell(['Historians still argue about how many people died in that famine. They may never agree.', 'But that summer, somebody planted.'], 'WS', at=(980, 640, 1.2), cam=CRANE_UP, wait=.8, do=[(0, 'SIX', 'look', (1100, 700))], post=6.8)
    s.text('THE END', 'E-5', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-4.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(BAMBOO, -3).amb(BIRDS, -5)
    return s


def film():
    return make('WW2-01', 'Twelve Sacks', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s15b, s16, s17, s17b, s18, s19, s20, s21, s22, s23, s23b, s24, s25, s25b, s26, s27)],
                score=[dict(id=SONG, t0='S27', t1='S27e', gain=1, fade_in=2., fade_out=3.)],
                chapters=[('Eleven, and one more', 'S1'), ('Sack one', 'S4'), ('The end of the railway', 'S7'), ('It sounds different', 'S9'), ('The woman on the road', 'S12'), ('Do not touch it', 'S16'), ('A paper in the night', 'S18'), ('The village gate', 'S22'), ('The rain', 'S25')])


THUMB = dict(scene='S16', at=16., text="DON'T OPEN|SACK TWELVE", side='left', zoom=1.3, dx=170, dy=60, hide=['TAM'])
SEO = dict(
    title='She Fed Everyone on the Road. But Never From Sack Twelve.',
    alt_titles=['Twelve Sacks | An Animated WW2 Story From Vietnam', 'Five Strangers, Twelve Sacks of Rice, and One She Would Not Open'],
    description="""In May 1945, an old boat owner sets out to carry twelve sacks of rice a thousand miles north, into the Vietnamese famine of World War II. She will open eleven of them for strangers. She will not let anyone touch the last one.

Five people make the journey: a boat woman who complains every time she gives, an oarsman who cannot walk past anyone hungry, a student with a ledger that has no column for kindness, a father going home, and a little girl who was waiting for a train that could not come.

Twelve Sacks is an animated short film about a part of the Second World War that few people outside Vietnam have heard of: the famine of 1944 and 1945, the broken railway that kept rice in the south from reaching the north, and the relief societies that tried anyway.

The people in this film are fictional. The famine, the cut railway and the rice boats are real. Historians still disagree about how many people died, so the film does not give a number.

No battles. One road, twelve sacks, and a secret that only makes sense at the end.

New animated history stories on this channel. Subscribe if you like war stories about ordinary people.""",
    keywords=['ww2 story', 'world war 2 animation', 'animated short film', 'stickman animation', 'vietnam famine 1945', 'untold history', 'vietnam history', 'emotional short film', 'historical short film', 'plot twist story',
              'animated history', 'stick figure film', 'sad war story', 'second world war'],
    hashtags=['#WW2', '#AnimatedShortFilm', '#History', '#Vietnam'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='If you had carried those sacks, which one would you have refused to open? Tell me why.')
