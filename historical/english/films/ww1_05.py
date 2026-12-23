"""The Shop With Nothing to Sell. English film from historical/films/WW1-05.film.txt."""
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

VOGEL, EMIL, JAKOB, POHL, LANGE, GRETA, KRAUSE, CLERK = (f'HC-CHR-{n:03d}' for n in (95, 96, 97, 157, 12, 38, 148, 125))
V = dict(VOGEL='EN-27', EMIL='EN-29', JAKOB='EN-03', POHL='EN-15', LANGE='EN-31', GRETA='EN-17', KRAUSE='EN-06', CLERK='EN-08', P1='EN-12', P2='EN-25', BAND='EN-07')
PEOPLE = ['HC-CHR-009', 'HC-CHR-008', 'HC-CHR-129', 'HC-CHR-004', 'HC-CHR-105', 'HC-CHR-117']
SIGN, CART, STICK = 'HC-PRP-076', 'HC-PRP-078', 'HC-PRP-019'
CLOGS, BOLT, DOOR, STAMP, WINDY, STOVE, SCRATCH, NAIL, SCALE, HEART, CROWD, ROOM, SPARROWS, SNORE, SPLIT, BELL = (
    f'HC-SFX-{n:03d}' for n in (81, 163, 165, 95, 119, 3, 145, 138, 150, 60, 31, 179, 112, 152, 136, 17))
ORGAN, SPARE, SAD, LOW, HOPE, NAMES = 'HC-MUS-040', 'HC-MUS-072', 'HC-MUS-004', 'HC-MUS-020', 'HC-MUS-005', 'HC-MUS-080'
FRONT = (1040, 575, 1.14)      # the whole shop front, sign and pavement
LEAN, STAMPING = 'HC-MOT-096', 'HC-MOT-095'


def sign(s, con=13, vogel=5, **t):
    """KOLONIALWAREN above VOGEL in loose wooden letters. con: letters left of the long word; vogel: 5 the whole name, 1 only the crooked L."""
    for k, c in enumerate('KOLONIALWAREN'[:con]):
        s.prop(SIGN, 390 + 80 * k, 238, z=-60, scale=1.05, chi=c, **t)
    for k, c in enumerate('VOGEL'):
        if vogel == 5 or c == 'L':
            s.prop(SIGN, 750 + 60 * k, 296, z=-60, scale=.74, chi=c, rot=9 if c == 'L' else 0, **t)


def street(id, title, con=13, vogel=5, sky='dem', look='cq_dem_vay', melt=1., snow=True, t=None, queue=None, crowd=None, seed=3):
    """The twelve metres in front of the shop. con/vogel: letters left on the sign."""
    s = Sc(id, title, 'HC-BG-074', look, 'yard', bg_opts=dict(chu=0, troi=sky, tan=melt, tuyet=snow))
    if con is not None:
        sign(s, con, vogel)
    if crowd:
        s.crowd(PEOPLE, crowd, 330, 1490, 893, 899, [LEAN, STAMPING, 'HC-MOT-014'], faces=0, seed=seed, s0=.95, s1=1., dim=.22, gap=queue)
    return s


def shop(id, title, light='toi', look='ww1_lan_dem', fire=True):
    return Sc(id, title, 'HC-BG-075', look, 'hall', bg_opts=dict(troi=light, lua=fire, giuong=False))


def s1():
    s = street('S1', 'Four in the morning', crowd=11, queue=(860, 1010))
    s.tell('In the winter of 1917, forty people lined up every night outside a shop in Berlin that had nothing to sell.', 'WS', cam=PUSH, wait=.4)
    s.shot('AT', at=(640, 700, 1.9), lines=[('KE', 'They knew it had nothing to sell. They came anyway.', dict(wait=.3))], post=.4)
    s.shot('AT', at=(1230, 720, 2.1), lines=[('KE', 'And in a city without coal, nobody could explain the wall.', dict(wait=.3))], cam=PUSH, post=1.)
    s.shot('WS', dur=6.4, cam=PULL)
    s.card('THE SHOP WITH NOTHING TO SELL', 'Berlin, February 1917', 'S3+.4', 'S3+5.9')
    s.amb(CLOGS, -6).amb(WINDY, -10)
    s.music(ORGAN, -3, t0='S2', fade_in=1.5)
    return s


def s2():
    s = street('S2', 'Number nine for rent', crowd=8, queue=(820, 1340), seed=5)
    s.who('EMIL', EMIL, 1240, -1, STAMPING, V['EMIL'])
    s.who('GRETA', GRETA, 940, 1, 'baby', V['GRETA'], emo='tired')
    s.shot('AT', at=FRONT, cam=PUSH, lines=[('EMIL', 'Number nine for rent! Ten pfennigs an hour. Right by the lamp!', dict(wait=.6))], do=[(0, 'EMIL', 'gesture', 'HC-MOT-196')])
    s.talk(('GRETA', 'What are they selling today?', dict(emo='tired')),
           ('EMIL', 'Nobody knows. If I knew, it would be twenty.', dict(emo='smile', wait=.3)),
           ('GRETA', 'And with a baby?', dict(wait=.4)),
           ('EMIL', 'Under one year old, a baby is half a place. That is the rule.', dict(emo='firm')),
           ('GRETA', 'Who made the rules?', dict(emo='doubt', wait=.2)),
           ('EMIL', 'I did.', dict(emo='calm', wait=.5, post=.7)), wide=None, every=9)
    s.tell('Emil was ten. He stood in line for people who had no time to stand in line. He was the richest boy in the street.', 'MS', on='EMIL', post=.5, do=[(0, 'EMIL', 'look', (700, 640))])
    s.amb(CLOGS, -8)
    return s.cut('page')


def s3():
    s = Sc('S3', 'Made with turnips', 'HC-BG-006', 'ww1_van_phong', 'office', bg_opts=dict(nguoi=False))
    s.who('GRETA', GRETA, 1080, 1, 'baby', V['GRETA'], emo='tired')
    s.who('CLERK', CLERK, 1370, -1, 'stand', V['CLERK'])
    s.tell('The potato harvest had failed. In Berlin people were living on less than a thousand calories a day.', 'WS', on=['GRETA', 'CLERK'], cam=PUSH)
    s.talk(('GRETA', 'Potatoes?', dict(wait=.3)),
           ('CLERK', 'Turnips.', dict(emo='calm', wait=.4)),
           ('GRETA', 'Butter?', dict(wait=.4)),
           ('CLERK', 'Turnips.', dict(emo='calm', wait=.4)),
           ('GRETA', 'Bread?', dict(wait=.4, emo='doubt')),
           ('CLERK', 'Yes. Made with turnips.', dict(emo='calm', wait=.6)),
           ('GRETA', 'And coal?', dict(wait=.4)),
           ('CLERK', 'Coal is for the factories, madam.', dict(emo='calm', wait=.4)),
           ('GRETA', 'So what do we burn?', dict(wait=.3, emo='angry')),
           ('CLERK', 'I tried a turnip. It does not work.', dict(tone='quiet', wait=.8, emo='sad', post=1.)), wide=None, every=9, over=False)
    s.amb(CROWD, -12).amb('HC-SFX-020', -6)
    return s


def s4():
    s = street('S4', 'Goods tomorrow', crowd=8, queue=(780, 1300), seed=8)
    s.who('VOGEL', VOGEL, 'cua', 1, 'stand', V['VOGEL'], emo='firm')
    s.who('POHL', POHL, 1190, -1, 'stand', V['POHL'])
    s.tell('At six o\'clock the door opened, as it did every day, and Mrs Vogel came out to say the same two words.', 'AT', at=FRONT, cam=PUSH, sfx=[(.4, DOOR, 0)])
    s.talk(('VOGEL', 'Goods tomorrow.', dict(emo='firm', wait=.4)),
           ('POHL', 'Yesterday you also said tomorrow.', dict(emo='doubt')),
           ('VOGEL', 'That was yesterday\'s tomorrow. This is a new one.', dict(wait=.4, emo='firm', post=.4)), wide=None, every=9)
    s.shot('MS', on='POHL', do=[(0, 'VOGEL', 'hide'), (.8, 'POHL', 'gesture', 'HC-MOT-030')], sfx=[(.2, DOOR, -2), (.7, BOLT, 0)],
           lines=[('POHL', 'Day seventeen. Her grammar is correct.', dict(wait=1.4))], post=.6)
    s.tell('Mr Pohl had been a teacher for forty years. He wrote everything down.', 'MS', on='POHL', wait=.2, post=.4)
    s.amb(CLOGS, -9).amb(WINDY, -12)
    return s


def s5():
    s = street('S5', 'The wall', sky='ngay', look='ww1_ben_cang', crowd=6, queue=(900, 1500), seed=11)
    s.who('GRETA', GRETA, 1080, 1, 'baby', V['GRETA'], emo='tired')
    s.who('LANGE', LANGE, 1350, -1, 'stand', V['LANGE'])
    s.shot('AT', at=FRONT, cam=PUSH, lines=[('KE', 'There was nothing to buy. So why did nobody go home?', dict(wait=.5))], sfx=[(0., 'HC-SFX-157', -9)], post=.3)
    s.shot('MS', on='GRETA', lines=[('KE', 'Greta stepped back, to get her baby out of the wind. And the baby stopped crying.', dict(wait=.2))],
           do=[('L0+1.', 'GRETA', 'move', 1130, dict(dur=1.)), ('L0e', 'GRETA', 'emo', 'HC-MOT-059')], post=1.2)
    s.talk(('GRETA', 'It is warm.', dict(tone='quiet', emo='surprised', wait=.3)),
           ('LANGE', 'What is warm?', dict(emo='doubt')),
           ('GRETA', 'The wall. Put your hand here. No, take the glove off.', dict(emo='surprised', wait=.3)),
           ('LANGE', 'Good Lord.', dict(emo='surprised', wait=1.4, act='tap')),
           ('LANGE', 'She tells us goods tomorrow, every single day. And that woman has coal.', dict(tone='quiet', emo='angry', wait=.6, post=1.)), wide=None, every=9)
    s.amb(WINDY, -6)
    s.music(LOW, -3, t0='S1', fade_in=2.)
    return s


def s6():
    s = street('S6', 'The pig', sky='ngay', look='ww1_ben_cang', crowd=9, queue=(860, 1280), seed=14)
    s.who('JAKOB', JAKOB, 1180, -1, LEAN, V['JAKOB'])
    s.who('EMIL', EMIL, 930, 1, STAMPING, V['EMIL'])
    s.tell('The news went down the line, and at every place it put on weight.', 'WS', cam=SLIDE)
    s.shot('AT', at=(480, 690, 2.2), lines=[('P1', 'She has coal in there.', dict(tone='quiet', wait=.2)), ('P2', 'Coal and butter.', dict(tone='quiet', wait=.2))])
    s.shot('AT', at=(720, 690, 2.2), lines=[('P1', 'Coal, butter, and hams hanging from the ceiling!', dict(tone='quiet', wait=.2))])
    s.talk(('JAKOB', 'And a live pig. At night it leans on this wall, to keep warm.', dict(emo='calm', to='EMIL', hear='surprised')),
           ('EMIL', 'Is that true?', dict(emo='surprised', wait=.2)),
           ('JAKOB', 'I stand here every night, young man. I heard it snore.', dict(tone='quiet', wait=.5, emo='smile', post=.8)), wide=None, every=9)
    s.tell('By noon the pig had a name.', 'WS', wait=.2, post=.8)
    s.amb(CROWD, -8).amb(CLOGS, -12)
    return s


def s7():
    s = street('S7', 'The end of the line', sky='ngay', look='med_lang_chieu', crowd=5, queue=(930, 1500), seed=17)
    s.who('POHL', POHL, 1060, 1, 'stand', V['POHL'])
    s.who('JAKOB', JAKOB, 1340, -1, 'stand', V['JAKOB'])
    s.tell('Jakob had left his arm in the war. Each time he came near the door, he let somebody pass, and went back to the end.', 'AT', at=FRONT, cam=PUSH)
    s.talk(('POHL', 'Do you know that you have never once reached the door?', dict(emo='doubt')),
           ('JAKOB', 'If I reach the door, I have to go home.', dict(emo='smile', wait=.3)),
           ('POHL', 'And who is at home?', dict(wait=.3)),
           ('JAKOB', 'A clock. It is not a good listener.', dict(tone='quiet', wait=.7, emo='sad', post=.8)),
           ('POHL', 'This is a very unusual line. There is a man in it who wants to be further back.', dict(tone='quiet', wait=.3, emo='tender', post=1.)), wide=None, every=9)
    s.amb(CLOGS, -12)
    s.music(ORGAN, -8, fade_in=1.)
    return s


def s8():
    s = street('S8', 'The letter N', con=12, sky='ngay', look='ww1_binh_minh', crowd=6, queue=(840, 1340), seed=20)
    s.who('KRAUSE', KRAUSE, 960, 1, 'stand', V['KRAUSE'], emo='doubt')
    s.who('EMIL', EMIL, 1230, -1, STAMPING, V['EMIL'])
    s.shot('AT', at=(1000, 260, 1.5), lines=[('KE', 'Then, one morning, a letter was missing. The long word on the sign only means groceries. Now the N was gone from the end.', dict(wait=.4))], cam=SLIDE, post=.3)
    s.shot('AT', at=FRONT, lines=[('KRAUSE', 'Who on earth steals the letter N?', dict(wait=.4))], do=[(0, 'KRAUSE', 'look', (1360, 200)), (0, 'EMIL', 'look', (1360, 200)), ('L0e', 'EMIL', 'look', 'KRAUSE')])
    s.talk(('EMIL', 'Somebody who needs firewood.', dict(emo='calm')),
           ('KRAUSE', 'It is only three sticks!', dict(emo='doubt')),
           ('EMIL', 'That is why tomorrow it will be the E. That has four.', dict(emo='calm', wait=.4)),
           ('KRAUSE', 'Are you making fun of the police?', dict(emo='angry', wait=.4)),
           ('EMIL', 'No, sir. I am doing arithmetic. Mr Pohl says I should practise.', dict(emo='calm', wait=.2, post=.8)), wide=None, every=9)
    s.amb(WINDY, -6).amb('HC-SFX-029', -10)
    return s


def s9():
    s = street('S9', 'Open for one hour', con=11, sky='ngay', look='ww1_ben_cang', crowd=6, queue=(560, 1330), seed=23)
    s.who('VOGEL', VOGEL, 'cua', 1, 'stand', V['VOGEL'], emo='firm')
    s.who('GRETA', GRETA, 1210, -1, 'baby', V['GRETA'])
    s.prop(CART, 690, 902, z=4, scale=1.1)
    s.tell('On the twentieth day the shop really did open. One cart of turnips. It was over in an hour.', 'AT', at=FRONT, cam=PUSH, sfx=[('E-2.', SCALE, 0)])
    s.talk(('GRETA', 'What are you hiding behind you?', dict(emo='doubt')),
           ('VOGEL', 'A wall.', dict(emo='firm', wait=.3)),
           ('GRETA', 'Your wall is very warm, Mrs Vogel.', dict(emo='doubt', wait=.3)),
           ('VOGEL', 'It has been a mild winter. Two kilos, one hundred. Next!', dict(emo='firm', wait=.6, post=.6)), wide=None, every=9)
    s.tell('It was the coldest winter in years. And she stood in that doorway so that nobody could see past her.', 'MS', on='VOGEL', wait=.2, post=.6)
    s.amb(CROWD, -11)
    return s


def s10():
    s = street('S10', 'Like books on a shelf', con=10, look='cq_dem_vay', crowd=9, queue=(1060, 1390), seed=26)
    s.who('JAKOB', JAKOB, 1110, 1, LEAN, V['JAKOB'])
    s.who('EMIL', EMIL, 1220, 1, LEAN, V['EMIL'])
    s.who('POHL', POHL, 1330, -1, LEAN, V['POHL'])
    s.vfx('HC-VFX-003', screen=True, z=70)
    s.tell('Then came the coldest night of all. Nobody went home to sleep. They slept here, on their feet, side by side, like books on a shelf.', 'WS', cam=CRANE_DOWN, wait=.8)
    s.shot('MCU', on=['EMIL', 'POHL'], lines=[('EMIL', 'There is somebody in the wall. They are breaking wood.', dict(tone='quiet', wait=2.2)), ('POHL', 'Go to sleep. In every house in Berlin, somebody is breaking something.', dict(tone='quiet', wait=.8))],
           do=[(0, 'JAKOB', 'emo', 'HC-MOT-051'), (.9, 'EMIL', 'look', (1180, 640)), ('L0', 'EMIL', 'emo', 'HC-MOT-056')], sfx=[(.9, SPLIT, -4)], post=1.8)
    s.amb(SNORE, -8).amb(WINDY, -8)
    return s.cut('snow')


def s11():
    s = street('S11', 'Respectfully', con=9, sky='ngay', look='ww1_ben_cang', crowd=6, queue=(820, 1500), seed=29)
    s.who('LANGE', LANGE, 1180, -1, 'stand', V['LANGE'], hold={'n': 'HC-PRP-002'})
    s.who('GRETA', GRETA, 910, 1, 'baby', V['GRETA'])
    s.who('JAKOB', JAKOB, 1390, -1, LEAN, V['JAKOB'])
    s.shot('AT', at=FRONT, cam=PUSH, lines=[('LANGE', 'I have nothing against her. I only want things to be fair.', dict(wait=.6))])
    s.talk(('JAKOB', 'Fair. How much is that by the kilo?', dict(emo='smile', to='LANGE', wait=.3)),
           ('GRETA', 'My baby is warm because of her.', dict(emo='worried', to='LANGE')),
           ('LANGE', 'Your baby is warm because of our coal.', dict(emo='firm', to='GRETA', wait=.3, hear='doubt', post=.5)), wide=None, every=9, group=['LANGE', 'GRETA', 'JAKOB'])
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S4', t1='S5', giay='thu', tay='gam', cho=.2, size=96, c='#2a1a14', speed=17., lines=['Respectfully, to the police.', 'The shopkeeper Vogel', 'is hiding goods', 'from all of us.'])
    s.shot('MS', on='LANGE', lines=[('KE', 'There is no table in a street. So they held the paper against the warm wall, and signed it there, one after another.', dict(wait=.8))], sfx=[(.5, SCRATCH, 0)], post=.5)
    s.tell('Forty-one names.', 'AT', at=FRONT, wait=.4, post=1.2)
    s.amb(CLOGS, -12)
    s.music(LOW, -4, t0='S4', fade_in=1.5)
    return s


def s12():
    s = street('S12', 'A piece of a shelf', con=9, sky='ngay', look='ww1_ben_cang', crowd=6, queue=(860, 1340), seed=32)
    s.who('EMIL', EMIL, 960, 1, 'stand', V['EMIL'], hold={'n': STICK})
    s.who('LANGE', LANGE, 1220, -1, 'stand', V['LANGE'])
    s.shot('AT', at=FRONT, cam=PUSH, lines=[('LANGE', 'Emil. You have not signed.', dict(wait=.5))])
    s.talk(('EMIL', 'I cannot write yet. And I found this. It came out of the drain behind her house.', dict(emo='calm')),
           ('LANGE', 'It is a bit of wood.', dict(emo='doubt')),
           ('EMIL', 'It is a bit of a shelf. A shop shelf. Nobody burns the shelf while there is something on it.', dict(emo='doubt', wait=.4)),
           ('LANGE', 'And what does a child know about business?', dict(emo='firm', wait=.4)),
           ('EMIL', 'I sell empty places, Mrs Lange. I know a lot about nothing.', dict(emo='calm', wait=.5, post=1.1)), wide=None, every=9)
    s.amb('HC-SFX-147', -10).amb(WINDY, -10)
    return s


def s13():
    s = street('S13', 'One step inside', con=8, look='cq_dem_vay')
    s.who('VOGEL', VOGEL, 'cua-10', 1, 'stand', V['VOGEL'], emo='firm')
    s.who('GRETA', GRETA, 1190, -1, 'baby', V['GRETA'], emo='afraid')

    s.tell('Two nights later the baby had a fever. At midnight Greta knocked at the shop. The door opened, just wide enough for one old woman.', 'AT', at=FRONT, cam=PUSH, sfx=[(1.4, 'HC-SFX-162', 0), (4.6, BOLT, 0)])
    s.talk(('VOGEL', 'Wrap the child in this coat. It was my husband\'s. He does not need it any more.', dict(tone='quiet', emo='tender', act='give', space='hall')),
           ('GRETA', 'Why does your house echo so much?', dict(tone='quiet', emo='doubt', wait=.5)),
           ('VOGEL', 'Old houses echo.', dict(tone='quiet', wait=.5, emo='firm', space='hall')),
           ('GRETA', 'Mrs Vogel. I signed a paper.', dict(tone='sad', wait=.9, emo='sad')),
           ('VOGEL', 'I know. You held it against my wall. I could hear every name.', dict(tone='quiet', wait=.9, emo='sad', space='hall', post=1.8)), wide=None, every=9)
    s.amb(WINDY, -8)
    return s


def s14():
    s = street('S14', 'Since Christmas', con=8, sky='ngay', look='ww1_ben_cang', crowd=5, queue=(900, 1400), seed=35)
    s.who('GRETA', GRETA, 1010, 1, 'baby', V['GRETA'], emo='firm')
    s.who('LANGE', LANGE, 1290, -1, 'HC-MOT-003', V['LANGE'])
    s.shot('AT', at=FRONT, cam=PUSH, lines=[('GRETA', 'Take my name off that paper.', dict(wait=.6))])
    s.talk(('LANGE', 'It went to the police yesterday. They said it was very neatly written.', dict(emo='calm')),
           ('GRETA', 'You are not wearing your gloves. You always lean here now.', dict(tone='quiet', emo='doubt', wait=.5, hear='afraid')),
           ('GRETA', 'How long have you had no coal at home?', dict(tone='quiet', wait=.7, emo='tender')),
           ('LANGE', 'Since Christmas. My husband works for the ministry. Please do not tell anybody.', dict(tone='quiet', wait=1., emo='sad')),
           ('GRETA', 'Then why did you write it?', dict(tone='quiet', wait=.4)),
           ('LANGE', 'Because somebody had to be guilty of this winter.', dict(tone='sad', wait=.9, emo='tears', post=1.5)), wide=None, every=9)
    s.amb(CLOGS, -13)
    return s


def s15():
    s = street('S15', 'One more season', con=7, sky='ngay', look='ww1_binh_minh', crowd=6, queue=(860, 1330), seed=38)
    s.who('POHL', POHL, 960, 1, 'stand', V['POHL'])
    s.who('JAKOB', JAKOB, 1230, -1, 'stand', V['JAKOB'])
    s.vfx('HC-VFX-088', 0, 0, z=-30, n=9, gio=1.)
    s.tell('In March a brass band marched past, to cheer everybody up. The trumpets were short of breath. The band was hungry too.', 'AT', at=FRONT, cam=SLIDE)
    s.shot('MS', on=['POHL', 'JAKOB'], lines=[('BAND', 'Citizens of Berlin! Hold on for one more season!', dict(wait=.2, space='yard'))], do=[(0, 'POHL', 'look', (300, 500)), (0, 'JAKOB', 'look', (300, 500))])
    s.talk(('POHL', 'Which season? They did not say which season.', dict(emo='doubt')),
           ('JAKOB', 'I have already given one arm. I think it is somebody else\'s turn.', dict(emo='smile', wait=.4, post=1.)), wide=None, every=9)
    s.amb('HC-SFX-023', -6)
    s.music(ORGAN, -3, fade_in=.5)
    return s


def s16():
    s = street('S16', 'Eleven letters', con=None, sky='ngay', look='ww1_ben_cang', crowd=5, queue=(860, 1330), seed=41)
    for a, b, con in ((0, 'S0+2.6', 6), ('S0+2.6', 'S0+5.2', 4), ('S0+5.2', None, 2)):
        sign(s, con, t0=a, **({'t1': b} if b else {}))
    s.who('EMIL', EMIL, 1220, -1, STAMPING, V['EMIL'])
    s.who('POHL', POHL, 950, 1, 'stand', V['POHL'])
    s.shot('AT', at=(870, 330, 1.35), lines=[('KE', 'All through March the letters went, one by one. The word got shorter, and the wall stayed warm.', dict(wait=.6))], sfx=[(2.5, SPLIT, -2), (5.1, SPLIT, -2)], post=.6)
    s.talk(('EMIL', 'Eleven letters gone. One letter, one warm night.', dict(emo='calm', wait=.4)),
           ('POHL', 'What did you just say?', dict(emo='surprised', wait=.6)),
           ('EMIL', 'I am only counting. You are the one who told me to practise.', dict(emo='calm', wait=.3, post=.5)), wide=None, every=9)
    s.shot('MCU', on='POHL', dur=4.2, do=[(0, 'POHL', 'look', (900, 200)), (1.8, 'POHL', 'look', (1240, 760)), (2.4, 'POHL', 'emo', 'HC-MOT-056')])
    s.amb(WINDY, -8)
    return s


def s17():
    s = street('S17', 'Forty-one names', con=2, sky='ngay', look='ww1_ben_cang', crowd=7, queue=(840, 1330), seed=44)
    s.who('KRAUSE', KRAUSE, 960, 1, 'stand', V['KRAUSE'], hold={'n': 'HC-PRP-002'})
    s.who('GRETA', GRETA, 1230, -1, 'baby', V['GRETA'])
    s.shot('AT', at=FRONT, cam=PUSH, lines=[('KE', 'On the last Friday in March, Constable Krause came with a search warrant.', dict(wait=.3)), ('KE', 'And for the first time that winter, all the feet stood still.', dict(wait=.5))], post=1.)
    s.shot('MCU', on='KRAUSE', dx=80, lines=[('KRAUSE', 'Open up, Mrs Vogel! I have a complaint here, with forty-one names on it.', dict(wait=.4))], do=[(0, 'KRAUSE', 'look', (930, 520))])
    s.talk(('GRETA', 'Forty. I am taking mine back.', dict(emo='firm', wait=.3)),
           ('KRAUSE', 'It is still forty-one. My wife signed as well.', dict(tone='quiet', wait=.7, emo='tired', post=.7)), wide=None, every=9)
    s.tell('Everybody wanted to see what was inside. And everybody wanted to go home.', 'AT', at=FRONT, wait=.3, post=.8, sfx=[('E-1.4', BOLT, 0), ('E-.7', DOOR, 0)])
    s.amb(CLOGS, -8, 0, 4.6, fade=.6).amb(WINDY, -14, 4., None)
    return s.cut('doors')


def s18():
    s = shop('S18', 'The other side of the wall', 'chieu')
    s.who('KRAUSE', KRAUSE, 'khe-110', 1, 'stand', V['KRAUSE'], hidden=True)
    s.who('VOGEL', VOGEL, 'lo-160', -1, 'stand', V['VOGEL'], hidden=True)
    s.shot('WS', dur=5., cam=PULL)
    s.shot('WS', on=['KRAUSE', 'VOGEL'], do=[(0, 'KRAUSE', 'show'), (0, 'VOGEL', 'show'), (.3, 'KRAUSE', 'look', (480, 500)), (2., 'KRAUSE', 'look', 'VOGEL')], lines=[('KRAUSE', 'Where are the goods?', dict(wait=2.3))])
    s.talk(('VOGEL', 'They are standing outside. You walked right past them.', dict(emo='firm', wait=.4)),
           ('KRAUSE', 'Where are the shelves? Where is the counter?', dict(emo='surprised', wait=.3)),
           ('VOGEL', 'That was January. And February.', dict(emo='calm', wait=.4)),
           ('KRAUSE', 'And your bed?', dict(tone='quiet', wait=.5, emo='worried')),
           ('VOGEL', 'Good oak. Three nights.', dict(tone='quiet', wait=.5, emo='calm', post=.7)), wide=None, every=9)
    s.shot('MS', on=['KRAUSE', 'VOGEL'], lines=[('KRAUSE', 'But this stove is in the wrong place. It is right up against the front wall. Mrs Vogel, you are heating the street.', dict(wait=.8))], do=[(0, 'KRAUSE', 'look', (1540, 700)), ('L0e-1.2', 'KRAUSE', 'look', 'VOGEL')], post=.6)
    s.shot('CU', on='VOGEL', lines=[('VOGEL', 'Yes.', dict(tone='quiet', wait=1.2))], post=2.4)
    s.amb(STOVE, -4)
    return s


def s19():
    s = street('S19', 'Nothing at all', con=2, sky='ngay', look='ww1_ben_cang', crowd=5, queue=(800, 1460), seed=47)
    s.who('KRAUSE', KRAUSE, 'cua-30', 1, 'stand', V['KRAUSE'], emo='sad')
    s.who('LANGE', LANGE, 1170, -1, 'stand', V['LANGE'])
    s.who('POHL', POHL, 1390, -1, 'stand', V['POHL'])
    s.shot('AT', at=FRONT, cam=PUSH, lines=[('KRAUSE', 'There is nothing. I have searched the whole shop. There is nothing at all.', dict(tone='quiet', wait=1.))])
    s.talk(('LANGE', 'But every day she says, goods tomorrow!', dict(emo='surprised', to='KRAUSE')),
           ('POHL', 'Because if she had said it was finished, we would all have gone home.', dict(tone='quiet', wait=.8, to='LANGE', emo='sad')),
           ('POHL', 'And it is cold at home.', dict(tone='quiet', wait=.8, to='LANGE', hear='sad', post=1.4)), wide=None, every=9, group=['LANGE', 'POHL', 'KRAUSE'])
    s.tell('They looked in, one at a time. You could still see where the shelves had been. Mrs Lange stood there the longest.', 'MS', on='LANGE', wait=.3, post=1.2, do=[(0, 'LANGE', 'look', (930, 600)), (1., 'LANGE', 'emo', 'HC-MOT-054')])
    s.amb(WINDY, -12)
    s.music(SAD, -5, t0='S3', fade_in=2.)
    return s


def s20():
    s = shop('S20', 'A bit too much')
    s.who('LANGE', LANGE, 'khe-60', 1, 'stand', V['LANGE'], emo='sad')
    s.who('VOGEL', VOGEL, 'lo-190', -1, 'stand', V['VOGEL'])
    s.shot('WS', on=['LANGE', 'VOGEL'], cam=PUSH, lines=[('LANGE', 'It was me. I wrote that letter.', dict(tone='quiet', wait=1.))])
    s.talk(('VOGEL', 'Beautiful handwriting. But "respectfully" was a bit too much.', dict(emo='calm', wait=.6)),
           ('LANGE', 'How long have you been doing this?', dict(tone='quiet', wait=.5, emo='sad')),
           ('VOGEL', 'Since the morning that baby stopped crying. Before that I only wanted to be warm myself.', dict(tone='quiet', wait=.7, emo='tender')),
           ('LANGE', 'I would like you to have my gloves.', dict(tone='quiet', wait=.8, emo='tender', act='give')),
           ('VOGEL', 'They are terrible gloves.', dict(wait=.7, emo='doubt')),
           ('LANGE', 'They are from London.', dict(tone='quiet', wait=.4, emo='afraid')),
           ('VOGEL', 'Then we had better burn those too.', dict(wait=.6, emo='smile', hear='smile', post=1.4)), wide=None, every=9)
    s.amb(STOVE, -2).amb(CLOGS, -16)
    return s


def s21():
    s = street('S21', 'Leave the L', con=0, vogel=1, look='ww1_lan_dem', snow=False)
    s.prop('HC-PRP-139', 1160, 902, z=-8, scale=1., kieu='go', cao=600, nghieng=-6.)
    s.who('EMIL', EMIL, 1330, -1, 'stand', V['EMIL'], hold={'n': (SIGN, dict(chi='E'))})
    s.who('JAKOB', JAKOB, 1210, -1, 'HC-MOT-031', V['JAKOB'])
    s.who('VOGEL', VOGEL, 880, 1, 'stand', V['VOGEL'])
    s.tell('By April only the name was left. Emil climbed the ladder. Jakob held it, with the arm he had.', 'AT', at=FRONT, cam=PUSH, sfx=[(1.5, NAIL, -5)])
    s.talk(('EMIL', 'This is your name, Mrs Vogel. Are you sure?', dict(emo='worried', to='VOGEL')),
           ('VOGEL', 'It is his name. He always said that this house was too dark. So let him make some light.', dict(tone='quiet', wait=.6, to='EMIL', emo='tender')),
           ('JAKOB', 'Only the L is left.', dict(tone='quiet', wait=.8, to='VOGEL')),
           ('VOGEL', 'Leave the L. He hung it crooked. For thirty years I told him to fix it.', dict(tone='quiet', wait=.8, to='JAKOB', emo='tears')),
           ('VOGEL', 'Leave it crooked.', dict(tone='quiet', wait=.8, emo='tender', to='JAKOB', post=1.)), wide=None, every=9, group=['VOGEL', 'JAKOB', 'EMIL'])
    s.shot('AT', at=(990, 300, 3.), dur=3.6, cam=PUSH)
    s.amb(WINDY, -14)
    s.music(HOPE, -7, t0='S4', fade_in=2.)
    return s


def s22():
    s = Sc('S22', 'The thief', 'HC-BG-096', 'cq_dem_vay', 'hall', bg_opts=dict(lua=False, gio='sang', ghe_trong=0))
    s.who('POHL', POHL, 700, -1, 'stand', V['POHL'], hold={'f': STICK})
    s.who('KRAUSE', KRAUSE, 1050, -1, 'stand', V['KRAUSE'], hidden=True)
    s.tell('Now there was nothing left to burn. That night somebody broke into the old school. It had been closed since January. No coal.', 'WS', on='POHL', cam=PUSH, dx=120)
    s.shot('MS', on=['POHL', 'KRAUSE'], do=[(0, 'KRAUSE', 'show'), ('L0', 'POHL', 'face', 1), ('L0', 'POHL', 'emo', 'HC-MOT-059')], lines=[('KRAUSE', 'Police! Who is there?', dict(wait=.4))])
    s.talk(('POHL', 'A thief, Constable. I am stealing my own ruler.', dict(emo='calm', wait=.4)),
           ('KRAUSE', 'Mr Pohl? I remember that ruler. You hit me with it. Twice.', dict(emo='surprised', wait=.4)),
           ('POHL', 'You could not spell "respectfully".', dict(emo='firm', wait=.4)),
           ('KRAUSE', 'I still cannot. I had to copy it off that letter.', dict(tone='quiet', wait=.4, emo='sad')),
           ('KRAUSE', 'Is there anything else in here that is made of wood?', dict(tone='quiet', wait=1., emo='doubt', post=1.)), wide=None, every=9)
    s.amb(WINDY, -10)
    return s


def s23():
    s = street('S23', 'Places are free today', con=0, vogel=1, look='cq_dem_vay', snow=False, crowd=5, queue=(560, 1500), seed=50)
    s.who('VOGEL', VOGEL, 'cua', 1, 'stand', V['VOGEL'])
    s.who('GRETA', GRETA, 1160, -1, 'baby', V['GRETA'])
    s.who('LANGE', LANGE, 1300, -1, 'stand', V['LANGE'], hold={'n': ('HC-PRP-090', dict(chi='nho'))})
    s.who('POHL', POHL, 1450, -1, 'stand', V['POHL'], hold={'f': STICK})
    s.who('EMIL', EMIL, 650, 1, 'stand', V['EMIL'])
    s.prop('HC-PRP-109', 780, 902, z=5, scale=1.)
    s.shot('AT', at=FRONT, cam=PUSH, lines=[('KE', 'There was nothing to sell, and nothing to burn. At four in the morning, they came anyway. And everybody had something under their coat.', dict(wait=.4))])
    s.shot('MCU', on='EMIL', dx=70, lines=[('EMIL', 'Places are free today! If you brought wood.', dict(wait=.3))])
    s.shot('MCU', on='POHL', dx=-60, lines=[('POHL', 'For twenty years this ruler has hit children. Let it do one good thing.', dict(wait=.3))])
    s.shot('MCU', on='LANGE', lines=[('LANGE', 'A picture frame. My mother-in-law was in it.', dict(wait=.3))], post=.5)
    s.talk(('VOGEL', 'Goods tomorrow.', dict(tone='quiet', wait=1., emo='tears')),
           ('GRETA', 'What goods, Mrs Vogel?', dict(wait=.4, emo='smile')),
           ('VOGEL', 'You.', dict(tone='quiet', wait=.7, emo='tender', post=1.8)), wide=None, every=9, group=['VOGEL', 'GRETA'])
    s.amb(CLOGS, -8)
    s.music(ORGAN, -5, t0='S4', fade_in=2.)
    return s


def s24():
    s = Sc('S24', 'Quantity: none', 'HC-BG-004', 'ww1_van_phong', 'office')
    s.who('KRAUSE', KRAUSE, 'ban', 1, 'HC-MOT-005', V['KRAUSE'], y=805)
    s.tell('At the station, Constable Krause wrote his report.', 'MS', on='KRAUSE', cam=PUSH, wait=.4, do=[(0, 'KRAUSE', 'look', (980, 720))])
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S1', t1='S2', giay='thu', tay='gam', cho=.3, size=100, c='#2a1a14', speed=15., lines=['Goods found:  none.', 'Persons involved:', 'the whole street.'])
    s.shot('MS', on='KRAUSE', lines=[('KRAUSE', 'Goods found. None. Persons involved...', dict(tone='quiet', wait=.8)), ('KRAUSE', 'The whole street.', dict(tone='quiet', wait=.9))], sfx=[(.4, SCRATCH, 0)], post=.7)
    s.tell('Then he broke a leg off his office chair, put on his cap, and went to stand in line.', 'MCU', on='KRAUSE', wait=.3, post=.9, sfx=[('L0+1.2', SPLIT, 0)], do=[(0, 'KRAUSE', 'emo', 'HC-MOT-052')])
    s.amb('HC-SFX-020', -5)
    return s


def s25():
    s = Sc('S25', 'A different kind of line', 'HC-BG-005', 'ww1_binh_minh', 'yard')
    s.who('GRETA', GRETA, 820, 1, 'baby', V['GRETA'])
    s.who('POHL', POHL, 1110, -1, 'stand', V['POHL'])
    s.who('EMIL', EMIL, 660, 1, 'stand', V['EMIL'])
    s.crowd(['HC-CHR-012', 'HC-CHR-009', 'HC-CHR-008', 'HC-CHR-004', 'HC-CHR-129'], 8, 1180, 1800, 860, 885, ['HC-MOT-017', 'HC-MOT-018'], faces=1, seed=53, s0=.8, s1=.9, dim=.2)
    s.tell(['On April 16, 1917, the bread ration in Berlin was cut to 1,350 grams. That was for a week.', 'The same morning, the factories emptied. Thousands of workers put down their tools and walked into the city.'], 'WS', on=['EMIL', 'GRETA', 'POHL'], cam=SLIDE)
    s.talk(('GRETA', 'We are all walking out. Are you coming, Mr Pohl?', dict(emo='firm', to='POHL')),
           ('POHL', 'What number would I be?', dict(emo='worried', wait=.4, to='GRETA')),
           ('GRETA', 'I do not think it is that kind of line.', dict(emo='smile', wait=.4, to='POHL')),
           ('EMIL', 'The baby is one year old today. That is a whole place now.', dict(emo='firm', wait=.4, to='GRETA', hear='smile', post=1.)), wide=None, every=9, group=['GRETA', 'POHL', 'EMIL'])
    s.amb('HC-SFX-037', -6).amb(CROWD, -10)
    return s


def s26():
    s = street('S26', 'No numbers today', con=0, vogel=1, sky='xuan', look='ww1_binh_minh', melt=0., snow=False, crowd=5, queue=(930, 1420), seed=56)
    s.who('EMIL', EMIL, 1130, 1, 'stand', V['EMIL'])
    s.who('GRETA', GRETA, 1000, 1, 'baby', V['GRETA'])
    s.who('POHL', POHL, 1390, -1, 'stand', V['POHL'])
    s.who('JAKOB', JAKOB, 1260, -1, 'stand', V['JAKOB'])
    s.shot('AT', at=FRONT, cam=PUSH, lines=[('KE', 'On the last Friday in April the door did not open. Nobody came out to say tomorrow.', dict(wait=1.)), ('KE', 'They waited until it was light. Then they understood.', dict(wait=1.))], post=1.8)
    s.shot('CU', on='EMIL', lines=[('EMIL', 'It is cold.', dict(tone='quiet', wait=1.6))], do=[(.3, 'EMIL', 'gesture', 'HC-MOT-044'), (.3, 'EMIL', 'look', (1200, 700)), ('L0', 'EMIL', 'emo', 'HC-MOT-054')], post=1.)
    s.shot('MCU', on=['GRETA', 'EMIL'], lines=[('GRETA', 'Come here. Lean on it. It will get warm.', dict(tone='quiet', wait=.8))], do=[(0, 'GRETA', 'look', 'EMIL'), (0, 'EMIL', 'look', 'GRETA'), (0, 'EMIL', 'face', -1), ('L0e', 'EMIL', 'base', LEAN), (0, 'GRETA', 'emo', 'HC-MOT-061')], post=.8)
    s.shot('MCU', on=['JAKOB', 'POHL'], lines=[('POHL', 'From the point of view of physics, that is correct. It only needs enough people.', dict(tone='quiet', wait=.4)), ('JAKOB', 'What number am I?', dict(tone='quiet', wait=.8))], do=[(0, 'JAKOB', 'look', 'EMIL'), (0, 'POHL', 'base', LEAN), (0, 'POHL', 'emo', 'HC-MOT-061')])
    s.shot('CU', on='EMIL', lines=[('EMIL', 'No numbers today. Just stand.', dict(tone='quiet', wait=.6))], do=[(0, 'EMIL', 'look', 'JAKOB'), (0, 'JAKOB', 'base', LEAN)], post=1.2)
    s.shot('WS', cam=PULL, dur=12.5, lines=[('KE', 'Forty-one people stood against that wall until noon.', dict(wait=1.)), ('KE', 'And Mr Pohl wrote down that it was warm.', dict(wait=.8))], do=[(0, 'JAKOB', 'emo', 'HC-MOT-051'), (0, 'EMIL', 'look', (1300, 900))], sfx=[(10., BELL, -12)])
    s.text('THE END', 'E-5.4', 'E', y=780, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5', 'E', y=860, size=46, c='#efe2c8')
    s.amb(SPARROWS, -8)
    return s


def film():
    return make('WW1-05', 'The Shop With Nothing to Sell', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)],
                voices=dict(V), names={'P1': 'Man in line', 'P2': 'Woman in line', 'BAND': 'Marching officer'},
                score=[dict(id=ORGAN, t0='S26+6', t1='S26e', gain=-2, fade_in=3., fade_out=3.)],
                chapters=[('Four in the morning', 'S1'), ('Goods tomorrow', 'S4'), ('The wall', 'S5'), ('The letter N', 'S8'), ('Respectfully', 'S11'), ('One step inside', 'S13'), ('Eleven letters', 'S16'),
                          ('Forty-one names', 'S17'), ('Places are free today', 'S23'), ('No numbers today', 'S26')])


THUMB = dict(scene='S5', at=24., text='WHY IS IT|WARM?', side='left', zoom=1.3, dx=200, dy=0)
SEO = dict(
    title='They Queued All Winter at a Shop That Sold Nothing (WW1)',
    alt_titles=['The Shop With Nothing to Sell | Berlin, 1917', 'Why Was This Wall Warm? A Story From the Turnip Winter'],
    description="""Berlin, February 1917. There are no potatoes, no butter and no coal. Every night at four in the morning, forty people line up outside a small grocery that has nothing to sell. The owner comes out, says "goods tomorrow", and bolts the door.

They come back every night. Because the wall of that shop is warm, and nobody can explain why.

First there is a rumour, then a rumour about a pig, and then a letter to the police with forty-one names on it. And somebody is stealing the letters off the sign, one by one.

The Shop With Nothing to Sell is an animated short film about the Turnip Winter in Germany: the failed potato harvest, the queues that began before dawn, less than a thousand calories a day, and the cut in the bread ration on April 16, 1917. That part is real. The shop, the wall and the people in the line are fictional.

New animated history stories on this channel. Subscribe if you like quiet mysteries with a real history behind them.""",
    keywords=['turnip winter', 'berlin 1917', 'ww1 story', 'home front ww1', 'germany world war 1', 'animated short film', 'stickman animation', 'history animation', 'ww1 food shortage', 'rationing history', 'mystery short film',
              'plot twist story', 'forgotten history'],
    hashtags=['#WW1', '#AnimatedShortFilm', '#History', '#Berlin'],
    playlist='Stickman Historical Cinema: World War I',
    pinned_comment='Forty-one people signed that letter. Would you have signed it?')
