"""Borrowed Light. English film from historical/films/WW3-01.film.txt; staging of the wire rooms from historical/trials/ww3_01.py.

Entirely fictional: the cities, the war and every organisation are invented.
"""
from ...assets.bg._kit import bricks, warm
from ...assets.prp._kit import R, contact, fill, ob, shade
from ...core.registry import asset
from ..kit import CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make
from ...trials.blocking import tay


@asset('HC-PRP-911', 'House rules on a chalk board', era='WW3', basis='chalk board on two legs, drawn for this film', w=330, h=440)
def rules(g):
    for x in (-120, 120):
        contact(g, x, 0, 40, 6, .3)
        ob(g, R(x - 7, -420, 14, 420, 3), ['#8d9894', '#4f5a5d'], 2.6)
    ob(g, R(-160, -426, 320, 262, 5), ['#a67d4e', '#74532f'], 2.8)
    fill(g, R(-148, -414, 296, 238), ['#2f4a42', '#243a35'])
    g.text('HOUSE RULES', 0, -374, 34, '#f4e2a0', .95, align='center')
    g.line([(-118, -362), (116, -364)], 3, '#f0f1e6', .7)
    for i, q in enumerate(('Car 1   sleep', 'Car 2   soup', 'Car 4   arguing')):
        g.text(q, -116, -322 + i * 52, 33, '#eef0e6', .92, align='left')


@asset('HC-PRP-912', 'Bricked-up tunnel with a steel door', era='WW3', basis='brick wall across a tunnel with a small service door, drawn for this film', w=2400, h=1000)
def wall(g, mo=0., sang=0.):
    """Origin on the sill, in the middle of the door. mo: 0 shut, 1 open. sang: light from the other side."""
    W, H = 216, 452
    for a, b, y0, y1 in ((-1500, -W / 2, -1100, 0), (W / 2, 1500, -1100, 0), (-W / 2, W / 2, -1100, -H)):
        fill(g, R(a, y0, b - a, y1 - y0), ['#6f5a50', '#4d3f3a'])
        bricks(g, a, b, y0, y1, '#7b6156', w=74, h=31, key=f'wall {a}')
    fill(g, R(-W / 2, -H, W, H), [('#15171a', '#e9b76a')[sang > .5], ('#0d0e10', '#8a5f34')[sang > .5]])
    for x in (-W / 2 - 18, W / 2):
        ob(g, R(x, -H - 18, 18, H + 18, 2), ['#6c777a', '#3d4649'], 3)
    ob(g, R(-W / 2 - 18, -H - 22, W + 36, 22, 2), ['#7d888b', '#495255'], 3)
    w = W * max(.12, 1 - mo * .88)
    ob(g, R(-W / 2, -H, w, H, 2), ['#5d7a74', '#36504c'], 3.2)
    if mo < .5:
        for y in (-H + 24, -H / 2 - 10, -34):
            ob(g, R(-W / 2 + 12, y, w - 24, 10, 2), ['#6f8d86', '#425d58'], 2)
        for x in (-W / 2 + 18, W / 2 - 18):
            for y in range(-H + 60, -40, 74):
                g.ellipse(x, y, 4.5, 4.5, '#9db0aa')
        ob(g, R(W / 2 - 56, -240, 34, 54, 4), ['#b59a58', '#7a6331'], 2.6)
        g.ellipse(W / 2 - 39, -216, 5, 5, '#1a1611', outline=False)


@asset('HC-PRP-914', 'Glare of many hand lamps', era='WW3', basis='soft light, drawn for this film', w=1700, h=1000)
def glare(g, a=1.):
    for x, y, r, k in ((0, -230, 620, .55), (-40, -250, 260, .8), (50, -210, 200, .8), (-10, -300, 150, .9), (30, -150, 130, .9)):
        warm(g, x, y, r, '#fff0c8', k * a, 1., .35)


@asset('HC-PRP-913', 'Lettering of a station sign', era='WW3', basis='invented name, drawn for this film', w=290, h=100)
def sign_name(g):
    g.text('OSTREY', 0, 14, 41, '#2b3a40', .95, align='center')


WREN, BARROW, MIDGE, KAI, MARTA = (f'HC-CHR-0{n}' for n in range(31, 36))
HIKER, ADA, DOCTOR = 'HC-CHR-143', 'HC-CHR-117', 'HC-CHR-042'
OURS = ['HC-CHR-036', 'HC-CHR-040', 'HC-CHR-039', 'HC-CHR-041', 'HC-CHR-038', 'HC-CHR-037', 'HC-CHR-043', 'HC-CHR-044']
THEIRS = ['HC-CHR-144', 'HC-CHR-152', 'HC-CHR-146', 'HC-CHR-037', 'HC-CHR-044']
V = dict(WREN='EN-17', BARROW='EN-14', MIDGE='EN-28', KAI='EN-02', MARTA='EN-21', ADA='EN-26', SPEAKER='EN-20', PARROT='EN-13', MAN='EN-12', WOMAN='EN-18')
STATION, HUM, STATIC, DRIP, RUMBLE, WHISPER, GENERATOR, RAIL = (f'HC-SFX-{n:03d}' for n in (42, 44, 45, 53, 54, 55, 43, 33))
BELL, LIFT, HANG, LEVER, LAMPS_OUT, CHIME = (f'HC-SFX-{n:03d}' for n in (46, 47, 48, 49, 50, 52))
POTS, CHALK, MATCH, CLAP, LAUGH, KEYS, HINGE, STEPS, BABY = (f'HC-SFX-{n:03d}' for n in (128, 144, 132, 151, 154, 163, 165, 177, 153))
THEME, WIRE, DARK, CHILD, HOME, WOOD, COUNT = (f'HC-MUS-{n:03d}' for n in (56, 14, 15, 16, 17, 13, 76))
PHONE, SET, LIGHT, DUST, MAP, PARROT = 'HC-PRP-026', 'HC-PRP-025', 'HC-VFX-013', 'HC-VFX-016', 'HC-PRP-027', 'HC-PRP-130'
LINE = dict(space='phone')
CORD_W, CORD_K = (1312, 741), (608, 676)
AMBER = dict(ambient=(.92, .78, .58), actor=(1., .90, .77), rim='#ffc37a', keys=())
UP = tay(KAI, 800, -1, ('f', 690, 583))
DOWN = tay(KAI, 800, -1, ('f', 690, 649))


def lamps(s, *keys, **k):
    """How bright the row of emergency lamps is, over time."""
    s.vfx(LIGHT, 0, 0, screen=True, z=80, keys=list(keys) + [(90., keys[-1][1])], **k)


def station(id, title, look='ww3_ga_dem', **o):
    s = Sc(id, title, 'HC-BG-019', look, 'station', bg_opts=o or None, **(dict(look_opts=AMBER) if look == 'ww3_ga_dem' else {}))
    return s.amb(STATION, -3)


def people(s, *spans, **k):
    """The people of the station, in one or more stretches of the platform."""
    n = 0
    for i, (a, b, many) in enumerate(spans):
        s.crowd([OURS[(n + q) % 8] for q in range(many)], many, a, b, 864, 904, ['HC-MOT-010', 'HC-MOT-009', 'HC-MOT-002', 'HC-MOT-001'], seed=5 + i, s0=.9, s1=1.02, dim=.22, **k)
        n += many


def set_w(s, **k):
    return s.prop(SET, 1330, 655, z=-200, depth=1., **{**dict(ong=False, day=False, giac=1), **k})


def set_k(s, **k):
    return s.prop(SET, 590, 590, z=-200, depth=1., **{**dict(ong=False, day=False, giac=None, lat=True, c='#4c423a', can=1), **k})


def wren(id, title, call=True, phone=True):
    """The wire room of Station Nine. Wren looks to the right."""
    s = Sc(id, title, 'HC-BG-020', 'ww3_phong_day', 'room', bg_opts=dict(may=False))
    if phone:
        set_w(s)
    if call:
        s.who('WREN', WREN, 'may', 1, 'phone', V['WREN'], hold={'n': (PHONE, dict(tai=0, day_toi=CORD_W))})
    return s.amb(HUM, -7)


def kai(id, title, lever=True, sign=False, call=True):
    """The wire room at the other end. Kai looks to the left."""
    s = Sc(id, title, 'HC-BG-022', 'ww3_ga_dem', 'room', bg_opts=dict(may=False, bien=sign))
    if lever:
        set_k(s)
    s.who('KAI', KAI, 'may', -1, 'phone' if call else 'stand', V['KAI'], **(dict(hold={'n': (PHONE, dict(tai=0, day_toi=CORD_K))}) if call else {}))
    return s.amb(HUM, -9)


def s1():
    s = station('S1', 'The lamps are breathing')
    s.who('BARROW', BARROW, 1060, -1, 'formal', V['BARROW'])
    s.who('MIDGE', MIDGE, 860, 1, 'queue', V['MIDGE'], hold={'n': 'HC-PRP-035'}, z=6)
    people(s, (-60, 700, 6), (1320, 1980, 5))
    lamps(s, (0, .55), (2.5, .85), (5., .5), (7.5, .85), (10., .5), (12.5, .9))
    s.tell(['For one whole winter, a hundred and twenty people lived under a dead city, on a single row of lamps.', 'Every night at eight, somebody kept those lamps burning.'], 'WS', cam=PUSH, wait=.5)
    s.shot('MS', on=['MIDGE', 'BARROW'], dy=-50, lines=[('MIDGE', 'Who does it?', dict(wait=.5)), ('BARROW', 'Nobody knows.', dict(wait=.5))], do=[(0, 'MIDGE', 'look', 'BARROW'), (0, 'BARROW', 'look', (960, 200)), ('L1', 'BARROW', 'look', 'MIDGE')], post=.6)
    s.shot('WS', dur=6.4, cam=PULL)
    s.card('BORROWED LIGHT', 'An entirely fictional story', 'S2+.3', 'S2+6', y=300)
    s.music(THEME, -3, t0='S1+1', fade_in=2.)
    return s.cut('train')


def s2():
    s = station('S2', 'The next train', cho_tru=False)
    s.prop('HC-PRP-031', 960, 806, z=-700, dai=4, mo=1., den=.15)
    s.who('BARROW', BARROW, 1010, -1, 'formal', V['BARROW'])
    s.who('MIDGE', MIDGE, 830, 1, 'queue', V['MIDGE'], z=6)
    people(s, (-60, 660, 6), (1220, 1980, 6), emo='HC-MOT-056', look=[960, 100])
    lamps(s, (0, 1.), (2., 1.), (2.2, .62))
    s.place('The first night')
    s.tell(['The city was called Verrin. It is not on any map, and neither is its war.', 'One evening the power went, and the network with it. Everyone who was in the street ran down the nearest stairs.'], 'WS', cam=PUSH, sfx=[(2., LAMPS_OUT, 0)])
    s.shot('MLS', on=['MIDGE', 'BARROW'], dy=-70, lines=[('SPEAKER', 'The next train will arrive in two minutes. Thank you for your patience.', dict(wait=.9, space='radio'))], sfx=[(0., CHIME, -4)], do=[(.6, 'MIDGE', 'look', (960, 100)), (.7, 'BARROW', 'look', (960, 100))])
    s.shot('MS', on=['MIDGE', 'BARROW'], dy=-50, lines=[('MIDGE', 'How long is two minutes?', dict(wait=.4)), ('BARROW', 'Tonight? A little longer.', dict(wait=.6))], do=[(0, 'MIDGE', 'look', 'BARROW'), (0, 'BARROW', 'look', 'MIDGE'), ('L1', 'BARROW', 'emo', 'HC-MOT-052')], post=.5)
    s.shot('WS', dur=3.6, sfx=[(.2, RUMBLE, 4)], do=[(.5, 'MIDGE', 'gesture', 'HC-MOT-048'), (.6, 'MIDGE', 'emo', 'HC-MOT-057'), (.8, 'BARROW', 'gesture', 'HC-MOT-043')])
    s.vfx(DUST, 960, 180, z=60, t0='S3', t1='S3+3.6')
    s.amb(WHISPER, -6)
    return s


def s3():
    s = Sc('S3', 'House rules', 'HC-BG-027', 'trung_tinh', 'station')
    s.prop('HC-PRP-911', 1400, 900, z=-10)
    s.who('MARTA', MARTA, 1090, 1, 'stand', V['MARTA'])
    s.who('BARROW', BARROW, 760, -1, 'formal', V['BARROW'])
    s.who('MIDGE', MIDGE, 540, 1, 'queue', V['MIDGE'], z=6, hold={'n': 'HC-PRP-035'})
    s.place('Day three')
    s.tell('The train never came. The one that was already there became a street.', 'WS', cam=PULL)
    s.shot('MS', on='MARTA', dx=190, lines=[('MARTA', 'Car one is for sleeping. Car two is for soup. Car four is for arguing. If you must shout, go in there and close the door!', dict(wait=.3))], do=[(0, 'MARTA', 'look', (1400, 600)), ('L0', 'MARTA', 'gesture', 'HC-MOT-030'), ('L0+3', 'MARTA', 'look', (1900, 560)), ('L0', 'MARTA', 'emo', 'HC-MOT-062')], sfx=[(0, CHALK, -6)], post=.5)
    s.shot('MS', on=['MIDGE', 'BARROW'], dy=-50, lines=[('BARROW', 'Ticket, please.', dict(wait=.5)), ('MIDGE', 'I drew one. It has a cat on it.', dict(wait=.4))], do=[(0, 'MIDGE', 'look', 'BARROW'), (0, 'BARROW', 'look', 'MIDGE')])
    s.shot('MCU', on='BARROW', lines=[('BARROW', 'Cats may travel on all lines.', dict(wait=.9))], do=[(0, 'BARROW', 'look', 'MIDGE'), ('L0', 'BARROW', 'emo', 'HC-MOT-062')], post=.7)
    s.amb(POTS, -6).amb(STATION, -6)
    s.music(CHILD, -5)
    return s


def s4():
    s = wren('S4', 'A warm cable', call=False, phone=False)
    set_w(s, ong=True)
    s.who('WREN', WREN, 1100, 1, 'queue', V['WREN'])
    s.who('BARROW', BARROW, 800, 1, 'formal', V['BARROW'])
    lamps(s, (0, .6), (2.5, .95), (5., .55), (8, .95), (11, .6), (14, .95), (17, .6), (20, .95))
    s.place('Day five')
    s.tell('Wren repaired signals for the railway. On the fifth night she followed the lamp cable to find out what was feeding it.', 'WS', cam=PUSH)
    s.talk(('BARROW', 'That telephone is nearly as old as I am. The stations used to ring each other up. Mostly to ask, have you eaten?', dict(emo='tender', wait=.3)),
           ('WREN', 'This cable is warm. Someone is sending us power.', dict(emo='doubt', wait=.4)),
           ('BARROW', 'Who?', dict(wait=.3)),
           ('WREN', 'If I knew that, I would go and thank them.', dict(emo='calm', wait=.4, post=.8)), wide='MS', every=9)
    return s


def s5():
    s = wren('S5', 'Hello')
    s.vfx('HC-VFX-017', 0, 0, screen=True, z=75, t0=0, t1='S1', opts=dict(y=900.), amp=60., level=.7)
    s.shot('MS', on='WREN', dx=120, cam=PUSH, lines=[('WREN', 'Hello? Is anybody there?', dict(wait=1.)), ('KE', 'Nothing. She was about to hang up.', dict(wait=1.4))], sfx=[(.2, BELL, -5)], post=.7)
    s.shot('CU', on='WREN', lines=[('KAI', 'Hello? Who is this? I thought this thing was a decoration.', dict(LINE, wait=.6))], do=[(.6, 'WREN', 'emo', 'HC-MOT-059')])
    s.shot('MCU', on='WREN', dx=100, lines=[('WREN', 'This is Station Nine! Which station are you?', dict(wait=.3)), ('KAI', 'Mine? The sign fell off. We are a hundred and three people and one parrot.', dict(LINE, wait=.8))], do=[(0, 'WREN', 'emo', 'HC-MOT-052'), ('L1+3.2', 'WREN', 'emo', 'HC-MOT-061')])
    s.shot('CU', on='WREN', lines=[('WREN', 'A hundred and twenty. No parrot.', dict(wait=.4)), ('KAI', 'Then I win.', dict(LINE, wait=.5))], do=[('L1', 'WREN', 'emo', 'HC-MOT-052')], post=1.)
    s.amb(STATIC, -6)
    return s


def s6():
    s = kai('S6', 'A very fair cable', lever=False)
    lamps(s, (0, .8), t1='S1')
    lamps(s, (0, .8), (2.6, .8), (3., .55), t0='S1')
    set_k(s, can=1, t1='S1+2.6')
    set_k(s, can='ha', t0='S1+2.6')
    s.shot('MCU', on='KAI', dx=-90, lines=[('KAI', 'Your lamps go up and down, don\'t they? So do mine. Watch this.', dict(wait=.4))], do=[(0, 'KAI', 'emo', 'HC-MOT-052')])
    s.shot('MS', on='KAI', dx=-90, sfx=[(2.6, LEVER, -1)], lines=[('KAI', 'When I turn mine down,', dict(wait=.6)), ('KAI', 'yours come up.', dict(wait=.7)), ('WREN', 'Oh!', dict(LINE, wait=.2)), ('KAI', 'It\'s one cable. It is very fair, this cable.', dict(wait=.5))],
           do=[(0, 'KAI', 'look', (690, 580)), (-1, 'KAI', 'set', dict(UP, hf='hold'), dict(dur=9., fade=.1)), (2.2, 'KAI', 'set', dict(DOWN, hf='hold'), dict(dur=3., fade=.7)), ('L3', 'KAI', 'look', (560, 600))])
    s.shot('MCU', on='KAI', dx=-90, lines=[('WREN', 'Then we take turns. We have children here. They are afraid from eight to ten.', dict(LINE, wait=.4)), ('KAI', 'And I have an old lady who had an operation on her eyes. She needs light at five in the morning.', dict(wait=.4))], do=[('L0+1', 'KAI', 'emo', 'HC-MOT-061')])
    s.shot('CU', on='KAI', lines=[('WREN', 'Eight to ten is mine. Five is yours. Don\'t forget.', dict(LINE, wait=.4)), ('KAI', 'My diary is quite empty.', dict(wait=.5))], do=[('L1', 'KAI', 'emo', 'HC-MOT-052')], post=.9)
    s.music(WIRE, -5, t0='S1')
    return s.cut('ripple')


def s7():
    s = station('S7', 'Parrot Station')
    s.who('WREN', WREN, 1190, -1, 'stand', V['WREN'])
    s.who('MIDGE', MIDGE, 760, 1, 'queue', V['MIDGE'], hold={'n': 'HC-PRP-035'}, z=6)
    s.prop(MAP, 965, 640, z=-20, them=0., t1='S0+3.5')
    s.prop(MAP, 965, 640, z=-20, them=.6, t0='S0+3.5', t1='S0+5')
    s.prop(MAP, 965, 640, z=-20, them=1., t0='S0+5')
    people(s, (-60, 520, 5), (1420, 1980, 4))
    s.shot('MS', on=['MIDGE', 'WREN'], dy=-40, lines=[('KE', 'Midge was seven. She thought the railway map was not finished, so she finished it.', dict(wait=.5))], sfx=[(.4, 'HC-SFX-145', 0)], do=[(0, 'MIDGE', 'look', (965, 600)), (.5, 'MIDGE', 'gesture', 'HC-MOT-031'), (0, 'WREN', 'look', (965, 600))])
    s.shot('AT', at=(1000, 650, 2.6), lines=[('MIDGE', 'Kai lives here. Parrot Station.', dict(wait=.5))])
    s.talk(('WREN', 'On that side of Nine there is only Station Eight.', dict(emo='smile', wait=.3)),
           ('MIDGE', 'Eight has no parrot. I knocked on the pipe and asked.', dict(emo='firm', wait=.3)),
           ('WREN', 'Then I suppose he was joking.', dict(emo='doubt', wait=.5)), wide=None, every=9, over=False)
    s.shot('AT', at=(1010, 640, 3.4), cam=PUSH, lines=[('KE', 'Nobody looked at where she had drawn it. The red line ran straight across the river.', dict(wait=.5))], post=1.)
    return s


def s8():
    s = kai('S8', 'Salty potato')
    s.prop('HC-PRP-033', 1010, 900, z=8, lua=1., nap=.8, bat=2)
    s.prop(PARROT, 1330, 905, z=-10, noi=0.)
    s.shot('WS', cam=PUSH, lines=[('KE', 'By the tenth night they were no longer talking about the lamps.', dict(wait=.6))])
    s.shot('MCU', on='KAI', dx=-90, lines=[('KAI', 'My mother says, if the soup is too salty, put in a potato. So I did. Now I have salty soup and a salty potato.', dict(wait=.3))], do=[('L0', 'KAI', 'emo', 'HC-MOT-060')])
    s.shot('CU', on='KAI', lines=[('WREN', 'My mother says, if it is too salty, call it a stew.', dict(LINE, wait=.4)), ('KAI', 'You have just saved dinner for a hundred and three people.', dict(wait=.4, tone='laugh'))], do=[('L0e-.3', 'KAI', 'emo', 'HC-MOT-052')])
    s.shot('MS', on='KAI', dur=2.8, sfx=[(.1, RUMBLE, 3)], do=[(.3, 'KAI', 'look', (900, -500)), (.35, 'KAI', 'emo', 'HC-MOT-056')])
    s.shot('MCU', on='KAI', dx=-90, lines=[('WREN', 'Did you feel that?', dict(LINE, tone='quiet', wait=.3)), ('KAI', 'Yes. Just now. Right above our heads.', dict(tone='quiet', wait=.6)), ('WREN', 'Ours too.', dict(LINE, tone='quiet', wait=.8))], do=[('L2', 'KAI', 'emo', 'HC-MOT-061')], post=1.2)
    s.vfx(DUST, 960, 180, z=-40, t0='S3', t1='S3+2.8')
    s.amb(POTS, -8)
    s.music(WIRE, -6, t1='S3')
    return s


def s9():
    s = station('S9', 'Five in the morning')
    s.who('WREN', WREN, 820, 1, 'stand', V['WREN'])
    s.who('MARTA', MARTA, 1120, -1, 'stand', V['MARTA'])
    people(s, (-60, 600, 5), (1330, 1980, 5), emo='HC-MOT-056', look=[960, 500])
    lamps(s, (0, .9), (3.4, .9), (3.7, .42))
    s.shot('WS', on=['WREN', 'MARTA'], cam=PUSH, sfx=[(3.4, LAMPS_OUT, 1)], lines=[('KE', 'A promise is easy at eight in the evening. At five in the morning, Station Nine went dark.', dict(wait=.6))], post=.6)
    s.talk(('MARTA', 'Who turned off the lamps? People are falling over each other!', dict(emo='angry', wait=.3)),
           ('WREN', 'Ten minutes. I have lent them to somebody.', dict(emo='worried', wait=.4)),
           ('MARTA', 'Lent them? You can\'t lend light!', dict(emo='surprised', wait=.3)),
           ('WREN', 'We get it back at eight.', dict(emo='firm', wait=.6, post=1.)), wide=None, every=9)
    s.amb(WHISPER, -1).amb(BABY, -9, t0='S1')
    return s.cut('lights')


def s10():
    s = Sc('S10', 'A parcel for Station Eight', 'HC-BG-021', 'ww3_ga_dem', 'hall')
    s.who('WREN', HIKER, 760, 1, 'HC-MOT-017', V['WREN'])
    s.who('BARROW', BARROW, 520, 1, 'HC-MOT-019', V['BARROW'], hold={'n': ('HC-PRP-157', dict(sang=1.))})
    s.place('Day fourteen')
    s.tell('The doctor of Station Nine had one bottle of eye drops. Wren and old Mr Barrow set out to deliver it to Kai\'s old lady.', 'WS', cam=SLIDE, do=[(0, 'WREN', 'move', 1010), (0, 'BARROW', 'move', 770)], sfx=[(.2, STEPS, -2)])
    s.shot('WS', dur=3., sfx=[(.1, STEPS, -3)], do=[(0, 'WREN', 'move', 1090), (0, 'BARROW', 'move', 850), (2., 'WREN', 'base', 'HC-MOT-016'), (2.2, 'BARROW', 'base', 'HC-MOT-002')])
    s.talk(('BARROW', 'Well, that was Station Eight. Twenty-one people. No parrot, no telephone, no Kai.', dict(emo='tired', wait=.4)),
           ('WREN', 'Then he must be at Station Ten.', dict(emo='calm', wait=.4)),
           ('BARROW', 'Station Ten has been under water since last year, my dear.', dict(emo='tender', wait=.6)), wide=None, every=9)
    s.hush('CU', 'WREN', 3.2, emo='doubt', cam=PUSH)
    s.amb(DRIP, -1)
    return s


def s11():
    s = wren('S11', 'The first thing you see')
    s.who('MIDGE', MIDGE, 860, 1, 'sit_floor', V['MIDGE'], z=6)
    s.shot('MCU', on='WREN', dx=100, lines=[('WREN', 'Kai. When you walk up out of your station, what is the first thing you see?', dict(wait=.7))], do=[(0, 'WREN', 'emo', 'HC-MOT-061')])
    s.shot('CU', on='WREN', lines=[('KAI', 'Flame trees. A whole row of them. Well. Only stumps by now, I expect.', dict(LINE, wait=.6)), ('WREN', 'There are no flame trees in Verrin.', dict(tone='quiet', wait=1.1))], do=[('L0+1.5', 'WREN', 'emo', 'HC-MOT-056')], post=1.4)
    s.shot('MS', on=['MIDGE', 'WREN'], lines=[('PARROT', 'Up, up! Dawnmarket! Up, up! Dawnmarket!', dict(LINE, wait=.2, tone='laugh')), ('KAI', 'The parrot is hungry. I had better go.', dict(LINE, wait=.4))], do=[('L0+.5', 'MIDGE', 'emo', 'HC-MOT-052'), ('L0+.4', 'MIDGE', 'look', 'WREN')], sfx=[('L1e+.3', HANG, 1)], post=1.2)
    s.shot('CU', on='MIDGE', lines=[('MIDGE', 'Up, up! Dawnmarket!', dict(wait=.6))], do=[(0, 'MIDGE', 'look', 'WREN'), (0, 'MIDGE', 'emo', 'HC-MOT-052')], post=.4)
    s.amb(STATIC, -4)
    return s


def s12():
    s = Sc('S12', 'Dawnmarket', 'HC-BG-027', 'trung_tinh', 'station')
    s.who('MIDGE', MIDGE, 860, 1, 'queue', V['MIDGE'], z=6)
    s.who('BARROW', BARROW, 1110, -1, 'formal', V['BARROW'])
    s.who('MARTA', MARTA, 560, 1, 'stand', V['MARTA'])
    s.crowd(OURS[:2] + OURS[5:], 4, 1320, 1900, 880, 906, ['HC-MOT-016', 'HC-MOT-010'], seed=8, dim=.12, look='MIDGE', emo='HC-MOT-052')
    s.shot('WS', on=['MIDGE', 'BARROW'], lines=[('MIDGE', 'Up, up! Dawnmarket! Up, up! Dawnmarket!', dict(wait=.4, tone='laugh')), ('KE', 'By breakfast the whole station was doing the parrot. Only one man did not laugh.', dict(wait=.7))], sfx=[('L0e', LAUGH, -4)], do=[(0, 'MARTA', 'emo', 'HC-MOT-052')])
    s.talk(('BARROW', 'Dawnmarket. There is only one city in the world where they say dawnmarket.', dict(emo='worried', wait=.6, tone='quiet')),
           ('MIDGE', 'Which one?', dict(emo='calm', wait=.3)),
           ('BARROW', 'A long way away. Go and wash your hands.', dict(emo='sad', wait=.9, post=1.)), wide=None, every=9)
    s.amb(POTS, -6)
    return s


def s13():
    s = Sc('S13', 'The last stop', 'HC-BG-114', 'ww3_phong_day', 'office', bg_opts=dict(kim=(3, 40), mua=False))
    s.who('BARROW', BARROW, 760, 1, 'formal', V['BARROW'])
    s.who('WREN', WREN, 1250, -1, 'stand', V['WREN'])
    s.prop(MAP, 1005, 640, z=-20)
    s.tell('He took Midge\'s map into his office and shut the door.', 'WS', cam=PUSH)
    s.shot('MCU', on='BARROW', lines=[('BARROW', 'The trains used to run straight through. Under the river, to Ostrey. Forty minutes.', dict(wait=.4)), ('BARROW', 'I had a lady friend there. She sold honey cakes.', dict(wait=.5))], do=[(0, 'BARROW', 'look', (1010, 600)), ('L1', 'BARROW', 'emo', 'HC-MOT-062')])
    s.shot('CU', on='WREN', lines=[('WREN', 'Ostrey is... the other side.', dict(tone='quiet', wait=.7))], do=[(0, 'WREN', 'look', 'BARROW'), (0, 'WREN', 'emo', 'HC-MOT-059')], post=.8)
    s.talk(('BARROW', 'In those days we called it the last stop.', dict(emo='calm', wait=.4)),
           ('WREN', 'So for two weeks I have been talking to the enemy.', dict(emo='afraid', wait=.4)),
           ('BARROW', 'You have been talking to a boy who can\'t make soup. The rest is something you added just now.', dict(emo='tender', wait=.6, post=1.2)), wide=None, every=9, over=False)
    s.shot('AT', at=(1040, 640, 3.2), dur=3., cam=PUSH)
    s.amb('HC-SFX-020', -8)
    s.music(WOOD, -5, t0='S1')
    return s


def s14():
    s = Sc('S14', 'Car four', 'HC-BG-023', 'ww3_khan_cap', 'room')
    s.who('MARTA', MARTA, 1130, -1, 'stand', V['MARTA'])
    s.who('WREN', WREN, 860, 1, 'stand', V['WREN'])
    s.who('MAN', 'HC-CHR-041', 560, 1, 'stand', V['MAN'], emo='angry')
    s.who('WOMAN', 'HC-CHR-037', 1420, -1, 'stand', V['WOMAN'], emo='angry')
    s.crowd([OURS[1], OURS[2], OURS[7]], 3, 180, 420, 880, 900, ['HC-MOT-016', 'HC-MOT-010'], seed=4, dim=.2, look='WREN', emo='HC-MOT-058')
    s.crowd([OURS[4], OURS[0]], 2, 1580, 1760, 880, 900, ['HC-MOT-016'], seed=6, dim=.2, look='WREN', emo='HC-MOT-058')
    s.tell('That evening, the whole station fitted into car four.', 'WS', cam=PUSH)
    s.talk(('MARTA', 'Two weeks! You told them how many we are, and when our lamps go out?', dict(emo='angry', wait=.3)),
           ('WREN', 'They told me exactly the same.', dict(emo='firm', wait=.4)),
           ('MARTA', 'My son is up there. My Leo. What do you want me to think?', dict(emo='tears', wait=.5, post=.9)),
           ('WREN', 'I don\'t know. I only know that every night at eight, they give us our light back.', dict(emo='sad', tone='quiet', wait=.7)), wide=None, every=9)
    s.shot('WS', lines=[('MAN', 'Cut the line!', dict(wait=.3)), ('WOMAN', 'Cut it off! Cut it off!', dict(wait=.1))], do=[('L0', 'WREN', 'look', 'MAN'), ('L1', 'WREN', 'look', 'WOMAN'), ('L0', 'MAN', 'set', dict(f1=118., f2=34., hf='fist'), dict(dur=1.2, fade=.2)), (0, 'WREN', 'emo', 'HC-MOT-056')], post=.7)
    s.amb(WHISPER, 0)
    s.music(COUNT, -7, t0='S1')
    return s


def s15():
    s = wren('S15', 'Out of the wall', call=False, phone=False)
    s.who('MARTA', MARTA, 1080, 1, 'queue', V['MARTA'], emo='sad')
    set_w(s, ong=True, t1=2.)
    set_w(s, ong=True, giac='rut', t0=2.)
    lamps(s, (0, 1.), (2.05, 1.), (2.12, .5), (2.22, .85), (2.4, .46))
    a, b = (1180, 741), (1146, 761)
    keep = dict(nw=0., n1=-6., n2=62., hn='hold')
    s.shot('AT', at=(1190, 712, 3.), dur=4.6, sfx=[(2., LEVER, 0), (2.12, LAMPS_OUT, 3)],
           do=[(0, 'MARTA', 'look', (1200, 720)), (0, 'MARTA', 'set', dict(tay(MARTA, 1080, 1, ('f', *a)), hf='hold', lean=15., bend=9., **keep), dict(dur=2.8, fade=.5)), (2., 'MARTA', 'set', dict(tay(MARTA, 1080, 1, ('f', *b)), hf='hold', lean=10., bend=7., **keep), dict(dur=1.2, fade=.14)), (3.1, 'MARTA', 'look', (1000, 900))])
    s.d['amb'].clear()
    s.amb(HUM, -5, t1=2.1, fade=.1)
    s.quiet(2.6, 'E')
    return s


def s16():
    s = station('S16', 'Eight o\'clock')
    s.who('WREN', WREN, 1000, -1, 'sit_floor', V['WREN'], emo='sad')
    s.who('MIDGE', MIDGE, 800, 1, 'sit_floor', V['MIDGE'], z=6)
    people(s, (-60, 560, 5), (1230, 1980, 6), emo='HC-MOT-054')
    lamps(s, (0, .30), (1.5, .48), (4., .62))
    s.tell(['At eight o\'clock the next evening, no lamps came on.', 'The children didn\'t cry. That was the worst part.'], 'WS', cam=PUSH, wait=1., post=1.)
    s.shot('MCU', on=['MIDGE', 'WREN'], dy=-60, lines=[('MIDGE', 'Is Kai angry with us?', dict(tone='quiet', wait=.4)), ('WREN', 'No. We are angry with him.', dict(tone='quiet', wait=.6)), ('MIDGE', 'Why?', dict(tone='quiet', wait=.5)), ('WREN', 'Because he is so far away.', dict(tone='sad', wait=1.1))],
           do=[(0, 'MIDGE', 'look', 'WREN'), (0, 'WREN', 'look', 'MIDGE'), ('L3', 'WREN', 'emo', 'HC-MOT-055'), ('L3+.4', 'WREN', 'look', (500, 860))], post=1.8)
    s.d['amb'].clear()
    s.amb(STATION, -10)
    return s


def s17():
    s = Sc('S17', 'Half an hour', 'HC-BG-023', 'ww3_ga_dem', 'room', bg_opts=dict(den=False))
    s.who('MARTA', MARTA, 1010, 1, 'stand', V['MARTA'], emo='worried')
    s.who('WREN', WREN, 1290, -1, 'stand', V['WREN'], emo='worried')
    s.who('MAN', 'HC-CHR-041', 620, 1, 'stand', V['MAN'], emo='afraid')
    lamps(s, (0, .55), (8., .5), (20., .42))
    s.tell(['On the second dark night, a baby decided to come early.', 'Its grandfather was the man who had shouted, cut the line.'], 'WS', cam=PUSH, wait=.8)
    s.shot('MCU', on='MAN', dur=2.4, do=[(0, 'MAN', 'look', (1700, 500))])
    s.talk(('MARTA', 'How many batteries have we got?', dict(emo='worried', wait=.3)),
           ('WREN', 'Two. That is half an hour.', dict(emo='worried', wait=.4)),
           ('MARTA', 'A first child? In half an hour they have hardly said hello.', dict(emo='firm', wait=.4)), wide=None, every=9)
    s.shot('CU', on='MARTA', lines=[('MARTA', 'Can you... connect it again?', dict(tone='quiet', wait=1.6))], do=[(0, 'MARTA', 'look', (1000, 860)), ('L0', 'MARTA', 'look', 'WREN'), ('L0', 'MARTA', 'emo', 'HC-MOT-055')], post=1.2)
    s.amb('HC-SFX-155', -9)
    return s


def s18():
    s = wren('S18', 'Three thousand, four hundred', call=False, phone=False)
    s.who('WREN', WREN, 1090, 1, 'queue', V['WREN'], emo='worried')
    a, b = (1146, 761), (1180, 741)
    set_w(s, ong=True, giac='cho', t1=1.2)
    set_w(s, ong=True, giac='cam', t0=1.2, t1=4.3)
    set_w(s, ong=True, giac=1, t0=4.3, t1='S1+.9')
    set_w(s, t0='S1+.9')
    lamps(s, (0, .5), (2.4, .5), (2.5, .85), (2.62, .7), (2.8, 1.))
    s.shot('AT', at=(1190, 712, 3.), dur=4., sfx=[(2.4, LEVER, 0)],
           do=[(0, 'WREN', 'look', (1180, 720)), (-1, 'WREN', 'set', dict(tay(WREN, 1090, 1, ('n', *a)), hn='hold', lean=9., f1=-10., f2=14., fw=0.), dict(dur=4., fade=.1)), (2.2, 'WREN', 'set', dict(tay(WREN, 1090, 1, ('n', *b)), hn='hold', lean=16., f1=-10., f2=14., fw=0.), dict(dur=1., fade=.26)), (2.9, 'WREN', 'look', (1262, 640)), (3.2, 'WREN', 'move', 1170)])
    s.shot('MCU', on='WREN', dx=150, sfx=[(.85, LIFT, 1)], lines=[('KE', 'The lamps did not creep back. They came on at once, as if somebody had been leaning on them.', dict(wait=1.8))],
           do=[(.15, 'WREN', 'set', dict(tay(WREN, 1170, 1, ('n', 1262, 655)), hn='open', lean=11.), dict(dur=1.7, fade=.45)), (.9, 'WREN', 'base', 'HC-MOT-013'), (.9, 'WREN', 'hold', {'n': (PHONE, dict(tai=.6, day_toi=CORD_W, tu=(1262, 649)))}), (1.6, 'WREN', 'look', (1100, 200)), (1.7, 'WREN', 'emo', 'HC-MOT-059')])
    s.shot('CU', on='WREN', lines=[('KAI', 'Three thousand, four hundred and two. Three thousand, four hundred and three.', dict(LINE, tone='quiet', wait=.7)), ('KAI', 'Hello? Wren? Is that you?', dict(LINE, wait=.7))], do=[('L0+1', 'WREN', 'emo', 'HC-MOT-055')], post=1.)
    s.amb(HUM, -6, t0=2.4)
    s.quiet(0, 2.3)
    return s


def s19():
    s = kai('S19', 'The eight o\'clock shift', lever=False)
    set_k(s, can='ha')
    lamps(s, (0, .5))
    s.shot('MCU', on='KAI', dx=-90, lines=[('WREN', 'What are you doing?', dict(LINE, tone='quiet', wait=.4)), ('KAI', 'The eight o\'clock shift.', dict(wait=.6))], do=[(0, 'KAI', 'emo', 'HC-MOT-060'), (-1, 'KAI', 'set', dict(DOWN, hf='hold'), dict(dur=30., fade=.1))])
    s.shot('CU', on='KAI', lines=[('KAI', 'You can go away if you like. But the children\'s light is still the children\'s light.', dict(wait=.4))], do=[(0, 'KAI', 'emo', 'HC-MOT-062')], post=.5)
    s.shot('MS', on='KAI', dx=-90, lines=[('WREN', 'But it has been two nights!', dict(LINE, tone='sad', wait=.4)), ('KAI', 'Yes. My arm has noticed.', dict(wait=.8))], do=[('L1', 'KAI', 'emo', 'HC-MOT-052'), ('L1', 'KAI', 'look', (690, 620))], post=1.4)
    s.music(THEME, -4, t0='S1')
    return s


def s20():
    s = wren('S20', 'A girl')
    s.who('MARTA', MARTA, 820, 1, 'stand', V['MARTA'])
    s.shot('MS', on=['MARTA', 'WREN'], sfx=[(.5, BABY, 3)], lines=[('KE', 'At ten minutes to five, under a full row of lamps, somebody new began to complain.', dict(wait=1.6))], do=[(.8, 'WREN', 'emo', 'HC-MOT-052'), (.8, 'MARTA', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='WREN', lines=[('KAI', 'Boy or girl? My old lady wants to know. She says her eyes are fine now, and there is nothing to look at.', dict(LINE, wait=.3))], do=[('L0+3', 'WREN', 'look', 'MARTA')])
    s.shot('MCU', on='MARTA', dx=120, lines=[('MARTA', 'A girl. Two point six kilos.', dict(wait=.4)), ('KAI', 'Who said that?', dict(LINE, wait=.4)), ('MARTA', 'The woman who had your line cut.', dict(wait=.4))], do=[(0, 'MARTA', 'look', (1300, 640)), ('L2', 'MARTA', 'emo', 'HC-MOT-060')])
    s.shot('MS', on=['MARTA', 'WREN'], lines=[('KAI', 'Ah. Good morning, madam.', dict(LINE, wait=.9)), ('KE', 'And behind him, very softly, a hundred and three people clapped.', dict(wait=.5))], sfx=[('L0e+.4', CLAP, -10)], do=[('L0', 'MARTA', 'emo', 'HC-MOT-061'), ('L0e+.8', 'MARTA', 'emo', 'HC-MOT-055')], post=1.6)
    s.music(CHILD, -5, t0='S0+1')
    return s.cut('ripple')


def s21():
    s = kai('S21', 'Since the first sentence', sign=True)
    s.prop('HC-PRP-913', 1152, 378, z=-190, depth=.725)
    s.prop(PARROT, 1330, 905, z=-10, noi=0.)
    s.shot('WS', cam=PUSH, lines=[('WREN', 'How long have you known?', dict(LINE, wait=1.2, tone='quiet')), ('KAI', 'Since your first sentence.', dict(wait=.9))], do=[(0, 'KAI', 'emo', 'HC-MOT-054')], post=.5)
    s.shot('MCU', on='KAI', dx=-90, lines=[('KAI', 'You said, Station Nine. Our stations don\'t have numbers.', dict(wait=.4))], do=[(0, 'KAI', 'emo', 'HC-MOT-061')], post=.2)
    s.shot('AT', at=(1190, 352, 3.6), lines=[('KAI', 'They have names.', dict(wait=.5)), ('WREN', 'Why didn\'t you tell me?', dict(LINE, tone='quiet', wait=1.1))], post=.5)
    s.shot('CU', on='KAI', lines=[('KAI', 'I was going to. And then you said, no parrot. Nobody had talked to me about anything but the war for a year.', dict(wait=.6))], do=[('L0+1', 'KAI', 'emo', 'HC-MOT-052'), ('L0+4', 'KAI', 'emo', 'HC-MOT-054')], post=.9)
    s.shot('MCU', on='KAI', dx=-90, lines=[('WREN', 'I was going to ask which side you were on. I was afraid you would answer.', dict(LINE, tone='sad', wait=.5))], do=[('L0+3', 'KAI', 'emo', 'HC-MOT-055')], post=2.2)
    s.music(WIRE, -5, t0='S3')
    return s


def s22():
    s = wren('S22', 'Honey cakes')
    s.who('BARROW', BARROW, 830, 1, 'formal', V['BARROW'])
    lamps(s, (0, .8), (1., .4), (1.3, .7), (2., .35), (2.6, .75), (4., .4), (6, .6), (9, .45), (14, .6), (18, .42), (25, .55))
    s.place('Day thirty')
    s.tell('On the thirtieth day, the cable itself began to die. On both sides at once.', 'WS', cam=PUSH, sfx=[(.8, LAMPS_OUT, -4)])
    s.talk(('WREN', 'The fault is in the middle. Under the river.', dict(emo='worried', wait=.3)),
           ('BARROW', 'They walled that part up years ago. Our wall, and their wall.', dict(emo='tired', wait=.4)), wide=None, every=9, over=False)
    s.shot('MS', on=['BARROW', 'WREN'], lines=[('KAI', 'My old lady used to work in that tunnel. She says there is a little steel door in each wall, for the workmen.', dict(LINE, wait=.4))], do=[('L0+1.8', 'BARROW', 'emo', 'HC-MOT-059'), (0, 'BARROW', 'look', (1330, 640))])
    s.shot('CU', on='BARROW', lines=[('BARROW', 'Ask him... did she ever sell honey cakes?', dict(tone='quiet', wait=1.2))], do=[(0, 'BARROW', 'look', 'WREN'), (0, 'BARROW', 'emo', 'HC-MOT-062')], post=2.)
    return s.cut('lights')


def s23():
    s = station('S23', 'The red line')
    s.who('WREN', HIKER, 1150, 1, 'stand', V['WREN'])
    s.who('MIDGE', MIDGE, 960, 1, 'queue', V['MIDGE'], z=6)
    s.who('MARTA', MARTA, 690, 1, 'stand', V['MARTA'])
    s.who('BARROW', BARROW, 1400, 1, 'formal', V['BARROW'], hold={'n': ('HC-PRP-157', dict(sang=1.))})
    people(s, (-60, 520, 6))
    lamps(s, (0, .62), (4, .5), (9, .66), (15, .5), (22, .62))
    s.shot('MS', on=['MIDGE', 'WREN'], dy=-50, lines=[('MIDGE', 'Follow the red line. It goes all the way to Parrot Station.', dict(wait=.7)), ('WREN', 'You had it right from the start.', dict(wait=.5))], do=[(0, 'WREN', 'face', -1), (0, 'MIDGE', 'look', 'WREN'), (0, 'WREN', 'look', 'MIDGE'), ('L0', 'MIDGE', 'gesture', 'HC-MOT-030'), ('L1', 'WREN', 'emo', 'HC-MOT-062')])
    s.shot('WS', lines=[('KE', 'She had expected to go with one old man. Then she heard steps behind her.', dict(wait=.4))], sfx=[(1.6, STEPS, 0)], do=[(0, 'WREN', 'face', 1), (1.4, 'MARTA', 'base', 'HC-MOT-017'), (1.4, 'MARTA', 'move', 850), (3.4, 'MARTA', 'base', 'HC-MOT-016'), (3.2, 'WREN', 'face', -1), (3.3, 'WREN', 'look', 'MARTA')], cam=SLIDE)
    s.shot('MCU', on='MARTA', dx=90, lines=[('MARTA', 'Don\'t look at me like that. I am only coming to make sure you don\'t tell them our bedtime again.', dict(wait=.4))], do=[(0, 'MARTA', 'look', 'WREN'), (0, 'MARTA', 'emo', 'HC-MOT-062')])
    s.shot('MS', on='WREN', dur=2.4, do=[(0, 'WREN', 'look', 'MARTA'), (.3, 'WREN', 'emo', 'HC-MOT-052')])
    return s


def tunnel(id, title, mo=0., sang=0., build=True):
    s = Sc(id, title, 'HC-BG-021', 'ww3_phong_day', 'hall', bg_opts=dict(den=False))
    if build:
        s.prop('HC-PRP-912', 1060, 872, z=-700, mo=mo, sang=sang)
    return s.amb(DRIP, -1)


def s24():
    s = tunnel('S24', 'The key', build=False)
    s.prop('HC-PRP-912', 1060, 872, z=-700, t1='S2+1.6')
    s.prop('HC-PRP-912', 1060, 872, z=-700, mo=1., sang=1., t0='S2+1.6')
    s.who('BARROW', BARROW, 890, 1, 'formal', V['BARROW'])
    s.who('WREN', HIKER, 660, 1, 'stand', V['WREN'])
    s.who('MARTA', MARTA, 440, 1, 'stand', V['MARTA'])
    s.who('KAI', KAI, 1080, -1, 'stand', V['KAI'], z=-10, hidden=True)
    s.crowd([OURS[2], OURS[3], OURS[0]], 3, 60, 330, 880, 902, ['HC-MOT-016', 'HC-MOT-010'], seed=3, dim=.15, look='BARROW')
    s.shot('WS', cam=PUSH, sfx=[('L0e+.4', 'HC-SFX-162', 1)], lines=[('KE', 'Under the river, the tunnel ended in a wall. On the other side of it, someone knocked.', dict(wait=.8))], post=1.8, do=[('L0e+.6', k, 'emo', 'HC-MOT-056') for k in ('WREN', 'MARTA', 'BARROW')])
    s.shot('MCU', on='BARROW', dx=60, lines=[('BARROW', 'Thirty years I have had this key. They told me to hand it in. I said I had lost it.', dict(wait=.6, tone='quiet'))], do=[(0, 'BARROW', 'look', (1140, 660)), ('L0', 'BARROW', 'emo', 'HC-MOT-062')], sfx=[('L0e', KEYS, 0)])
    s.shot('MS', on=['BARROW', 'WREN'], dx=130, dur=5.6, sfx=[(.6, KEYS, 1), (1.5, HINGE, 3)], do=[(.3, 'BARROW', 'gesture', 'HC-MOT-028'), (1.9, 'WREN', 'emo', 'HC-MOT-059'), (1.9, 'BARROW', 'gesture', 'HC-MOT-048')])
    s.shot('WS', lines=[('KE', 'Two rows of lamps shone straight into each other. For a moment nobody could see a single face.', dict(wait=.6)), ('KE', 'Then, one after another, each of them put a hand over their own light.', dict(wait=.6))], do=[('L1+1', 'KAI', 'show', None), ('L1+1', 'KAI', 'emo', 'HC-MOT-059')], post=1.6)
    s.vfx(LIGHT, 0, 0, screen=True, z=80, t0='S3', keys=[(0, 1.), (90., 1.)])
    for k in range(6):
        s.prop('HC-PRP-914', 1060, 872, z=40, a=1. - k * .15, t0='S2+1.8' if not k else f'S3+{6.6 + k * .5}', t1=f'S3+{7.1 + k * .5}')
    s.quiet('S2+3', 'S3')
    return s


def s25():
    s = tunnel('S25', 'Shorter than I thought', 1., 1.)
    s.who('KAI', KAI, 1090, -1, 'stand', V['KAI'], z=-10)
    s.who('WREN', HIKER, 810, 1, 'stand', V['WREN'])
    s.who('BARROW', BARROW, 560, 1, 'formal', V['BARROW'])
    s.who('MARTA', MARTA, 330, 1, 'stand', V['MARTA'])
    s.hush('MS', ['WREN', 'KAI'], 3.4, do=[(0, 'WREN', 'look', 'KAI'), (0, 'KAI', 'look', 'WREN')])
    s.talk(('KAI', 'You are shorter than I thought.', dict(emo='smile', wait=.4)),
           ('WREN', 'And you look exactly like a man who can\'t make soup.', dict(emo='smile', wait=.7, post=1.6)), wide=None, every=9)
    s.music(THEME, -3, t0='S1+1')
    return s


def s26():
    s = tunnel('S26', 'A month late', 1., 1.)
    s.who('BARROW', BARROW, 870, 1, 'formal', V['BARROW'])
    s.who('ADA', ADA, 1110, -1, 'stand', V['ADA'])
    s.crowd([OURS[2], OURS[3]], 2, 380, 640, 880, 900, ['HC-MOT-016'], seed=3, dim=.15)
    s.crowd([THEIRS[0], THEIRS[1]], 2, 1420, 1700, 880, 900, ['HC-MOT-016'], seed=4, dim=.15, faces=-1)
    s.shot('MS', on=['BARROW', 'ADA'], lines=[('BARROW', 'Eye drops. They were meant for you. I\'m afraid they are two weeks late.', dict(wait=.8))], do=[(0, 'BARROW', 'look', 'ADA'), (0, 'ADA', 'look', 'BARROW'), ('L0', 'BARROW', 'gesture', 'HC-MOT-028'), ('L0', 'BARROW', 'emo', 'HC-MOT-062')])
    s.shot('CU', on='ADA', lines=[('ADA', 'You were always late, Mr Barrow.', dict(wait=.7))], do=[('L0', 'ADA', 'emo', 'HC-MOT-062')], post=.9)
    s.shot('MCU', on='BARROW', lines=[('BARROW', 'Your honey cakes were too sweet.', dict(wait=.5))], do=[('L0', 'BARROW', 'emo', 'HC-MOT-052')])
    s.shot('CU', on='ADA', lines=[('ADA', 'You bought them every day for two years.', dict(wait=.5))], do=[('L0', 'ADA', 'emo', 'HC-MOT-052')], post=.5)
    s.hush('CU', 'BARROW', 3.4, emo='tears')
    s.music(THEME, -4)
    return s


def s27():
    s = tunnel('S27', 'One cable', 1., 1.)
    s.who('KAI', KAI, 960, 1, 'squat', V['KAI'])
    s.who('WREN', HIKER, 1190, -1, 'squat', V['WREN'])
    s.who('MARTA', MARTA, 720, 1, 'stand', V['MARTA'])
    s.crowd([OURS[2], THEIRS[1], OURS[3], THEIRS[3]], 4, 140, 580, 878, 902, ['HC-MOT-016', 'HC-MOT-010'], seed=3, dim=.12, look='KAI')
    s.crowd([THEIRS[0], OURS[0], THEIRS[4], OURS[1]], 4, 1390, 1820, 878, 902, ['HC-MOT-016', 'HC-MOT-010'], seed=9, dim=.12, look='WREN')
    s.tell('They worked all night. Somebody held the lamps, somebody held the cable, somebody held an umbrella, because the river was dripping in.', 'WS', cam=PULL)
    s.talk(('MARTA', 'You, Kai. That baby. Her mother has named her Lantern.', dict(emo='firm', wait=.3)),
           ('KAI', 'That is an unusual name.', dict(emo='smile', wait=.3)),
           ('MARTA', 'I objected. Nobody listened.', dict(emo='tender', wait=.6, post=.6)), wide=None, every=9, over=False)
    s.shot('WS', sfx=[(.2, RUMBLE, 5)], lines=[('KE', 'Then the ground shook. And forty people bent down over one cable, all at the same time.', dict(wait=1.8)), ('KE', 'Nobody checked whose half of it they were covering.', dict(wait=.7))], do=[(.5, 'MARTA', 'base', 'HC-MOT-007'), (.5, 'KAI', 'emo', 'HC-MOT-056'), (.5, 'WREN', 'emo', 'HC-MOT-056')], post=1.6)
    s.vfx(DUST, 960, 120, z=60, t0='S4', t1='S4+4.5')
    return s


def s28():
    s = tunnel('S28', 'Anyone can ask that', 1., 1.)
    s.who('KAI', KAI, 1090, -1, 'stand', V['KAI'], z=-10)
    s.who('WREN', HIKER, 810, 1, 'stand', V['WREN'])
    s.who('BARROW', BARROW, 330, 1, 'formal', V['BARROW'])
    s.who('ADA', ADA, 560, -1, 'stand', V['ADA'])
    lamps(s, (0, .55), (1.4, .55), (1.55, .9), (1.7, .7), (1.9, 1.))
    s.shot('WS', sfx=[(1.4, LEVER, 2), (1.6, 'HC-SFX-156', -4)], lines=[('KE', 'Before morning the lamps came on, in two cities. It was not peace. Everyone had to go home, in two directions.', dict(wait=2.2))], do=[(1.8, k, 'look', (960, 100)) for k in ('KAI', 'WREN', 'BARROW')] + [('L0+3', 'KAI', 'look', 'WREN'), ('L0+3', 'WREN', 'look', 'KAI')])
    s.talk(('WREN', 'If we ever meet up there, better not say hello. People will ask questions.', dict(emo='sad', wait=.4)),
           ('KAI', 'Then I will just ask if you have eaten.', dict(emo='calm', wait=.5)),
           ('WREN', 'Anyone could ask that.', dict(emo='smile', wait=.4)),
           ('KAI', 'Exactly.', dict(emo='smile', wait=.7, post=1.2)), wide=None, every=9)
    s.shot('MS', on=['BARROW', 'ADA'], lines=[('KE', 'Mr Barrow was the last to leave. He did not lock the door. And he gave the key to a lady who used to sell honey cakes.', dict(wait=.6))], do=[(0, 'BARROW', 'look', 'ADA'), (0, 'ADA', 'look', 'BARROW'), ('L0+4.6', 'BARROW', 'gesture', 'HC-MOT-028'), ('L0+5', 'ADA', 'emo', 'HC-MOT-052')], post=1.4)
    s.music(WOOD, -5, t0='S1')
    return s.cut('train')


def s29():
    s = Sc('S29', 'Two real minutes', 'HC-BG-019', 'trung_tinh', 'station', bg_opts=dict(den='trang', cho_tru=False))
    s.prop('HC-PRP-031', 960, 806, z=-700, dai=4, mo=1., den=1.)
    s.who('BARROW', BARROW, 1060, -1, 'formal', V['BARROW'])
    s.who('MIDGE', MIDGE, 830, 1, 'queue', V['MIDGE'], z=6, hold={'n': 'HC-PRP-035'})
    s.who('MARTA', MARTA, 1380, -1, 'stand', V['MARTA'])
    s.prop(MAP, 480, 640, z=-20)
    people(s, (-60, 300, 3), (1560, 1980, 3))
    s.place('Many months later')
    s.tell('Then one morning the white lamps came on, and stayed on. People folded their tents. Someone wiped the rules off the board.', 'WS', cam=PULL)
    s.shot('MS', on=['MIDGE', 'BARROW'], dy=-50, sfx=[(0., CHIME, -4)], lines=[('SPEAKER', 'The next train will arrive in two minutes.', dict(wait=.9, space='radio')), ('MIDGE', 'Two real minutes?', dict(wait=.5)), ('BARROW', 'Two real ones. Ticket, please.', dict(wait=.4))], do=[(.6, 'MIDGE', 'look', (960, 100)), ('L1', 'MIDGE', 'look', 'BARROW'), (0, 'BARROW', 'look', 'MIDGE'), ('L2', 'BARROW', 'emo', 'HC-MOT-062')])
    s.shot('CU', on='MIDGE', lines=[('MIDGE', 'It still has the cat on it.', dict(wait=.6))], do=[(0, 'MIDGE', 'look', 'BARROW'), (0, 'MIDGE', 'emo', 'HC-MOT-052')], post=1.2)
    return s


def s30():
    s = wren('S30', 'Station Nine speaking', call=False, phone=False)
    s.who('WREN', WREN, 1000, 1, 'stand', V['WREN'])
    set_w(s, ong=True, t1='S1+.6')
    set_w(s, ong=True, rung=1., t0='S1+.6', t1='S2+.9')
    set_w(s, t0='S2+.9')
    s.tell('Nobody needed the old lamps any more. But every evening at eight, Wren went down and turned one row of them off. Just in case.', 'WS', cam=PUSH, wait=.8, post=.6)
    s.shot('MS', on='WREN', dx=130, dur=4.2, sfx=[(.6, BELL, 3)], do=[(.7, 'WREN', 'emo', 'HC-MOT-059'), (.7, 'WREN', 'look', (1330, 640)), (1.6, 'WREN', 'move', 1170)])
    s.shot('MCU', on='WREN', dx=130, sfx=[(.85, LIFT, 1)], lines=[('WREN', 'Station Nine.', dict(wait=2.2)), ('KAI', 'Good evening. Have you eaten?', dict(LINE, wait=.9))],
           do=[(.15, 'WREN', 'set', dict(tay(WREN, 1170, 1, ('n', 1262, 655)), hn='open', lean=11.), dict(dur=1.7, fade=.45)), (.9, 'WREN', 'base', 'HC-MOT-013'), (.9, 'WREN', 'hold', {'n': (PHONE, dict(tai=.6, day_toi=CORD_W, tu=(1262, 649)))}), ('L1e-.3', 'WREN', 'emo', 'HC-MOT-052')], post=1.6)
    s.shot('WS', dur=10.5, cam=PULL)
    s.text('THE END', 'E-7.5', 'E', x=560, y=950, size=92, spacing=8, plate=.6)
    s.text('Entirely fictional. AI-generated voices.', 'E-7', 'E', x=560, y=1020, size=42, c='#efe2c8')
    return s


def film():
    return make('WW3-01', 'Borrowed Light', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26, s27, s28, s29, s30)],
                voices=V, names=dict(KAI='Kai', WREN='Wren', SPEAKER='Station speaker', PARROT='Parrot', BARROW='Mr Barrow', MIDGE='Midge', MARTA='Marta', ADA='Ada', MAN='Man', WOMAN='Woman'),
                score=[dict(id=HOME, t0='S30', t1='S30e', gain=1, fade_in=2.5, fade_out=3.)],
                chapters=[('A row of lamps', 'S1'), ('Two minutes', 'S2'), ('Somebody answers', 'S4'), ('Parrot Station', 'S7'), ('Lending the light', 'S9'), ('Dawnmarket', 'S11'), ('Car four', 'S14'), ('The eight o\'clock shift', 'S16'), ('Under the river', 'S22'), ('The key', 'S24'), ('Two real minutes', 'S29')])


THUMB = dict(scene='S5', at=9.4, text='WHO IS|ON THE|LINE?', side='right', zoom=1.2, dx=-130)
SEO = dict(
    title='A Stranger on an Old Phone Kept Her Shelter Alive All Winter',
    alt_titles=['Borrowed Light | A World War 3 Story', 'She Lent Her Light to a Voice She Had Never Met'],
    description="""World War 3 story, entirely fictional: a hundred and twenty people live in a subway station under a dead city, on one row of emergency lamps. A young signal engineer follows the cable to find out who is feeding it. At the end of it hangs an old telephone. And somebody answers.

His name is Kai. He has a hundred and three people, a parrot and a pot of soup that went wrong. The two stations share one cable, so they share the light: eight to ten for her children, five in the morning for his old lady. It works perfectly, until somebody asks which station he is calling from.

Borrowed Light is an animated short film about a promise kept by two people who have never seen each other, a little girl who corrects a railway map, and an old station master with a key he was supposed to hand in.

This film is pure fiction. The cities, the war and all the people in it are invented. No real country, army, flag or year is shown, and nothing in it is a forecast. A quiet war story without a battlefield.

New animated war and history stories on this channel. Subscribe if you like stories about ordinary people in very strange times.""",
    keywords=['world war 3 story', 'ww3 animation', 'fictional war story', 'animated short film', 'stickman animation', 'subway shelter story', 'blackout story', 'plot twist story', 'emotional short film', 'stick figure film', 'war story animation', 'story with a twist', 'voice on the phone story', 'world war 3 fiction'],
    hashtags=['#WW3Fiction', '#AnimatedShortFilm', '#Stickman', '#PlotTwist'],
    playlist='Stickman Historical Cinema: World War III (Fiction)',
    pinned_comment='Would you have pulled the plug, like Marta, or kept lending the light? And at which line did you guess where Kai really was?')
