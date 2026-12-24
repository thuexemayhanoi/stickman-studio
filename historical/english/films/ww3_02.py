"""The Village That Wasn't There. English film from historical/films/WW3-02.film.txt.

Two threads, cut as if they ran side by side. They do not: every village day we see (902 to 940) comes after the war has ended (month sixteen, about day 485). The captions say so, for anyone who counts.
"""
import numpy as np
import skia

from ...assets.prp.kit_a_prpa import thang as upright
from ...audio import dsp
from ...audio.foley import lobe, secs, shot, whistle
from ...audio.foley2 import curve
from ...core.registry import asset, get
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make


def pick(id, base, kieu, era='WW3'):
    """One figure out of a character set, as a character of its own, so that framing and eyelines use its real height."""
    @asset(id, f'{base} figure {kieu}', era=era, basis=f'figure {kieu} of {base}')
    def spec():
        return get(base)(kieu=kieu)
    return id


@asset('HC-PRP-921', 'Tea mug', era='WW3', basis='plain enamel mug, drawn for this film', w=40, h=44, held=True)
def mug(g, held=True, tilt=0., steam=1.):
    with upright(g, tilt, held):
        g.path(_ring(17, -8, 11), '#d8d2c0', outline=True)
        g.rect(-18, -26, 34, 38, '#e9e3d2', r=5.)
        g.rect(-18, -26, 34, 6, '#5a7f8a', r=3.)
        g.ellipse(-1, -25, 14, 3.4, '#8a5a30', outline=False)
        for k in range(2 if steam else 0):
            x = -7 + 12 * k + 3 * np.sin(g.t * 1.7 + k * 2)
            g.curve([(x, -32), (x + 5, -44), (x - 3, -56), (x + 3, -68)], 3.2, '#f4f0e6', .32 * steam)


def _ring(x, y, r):
    p = skia.Path()
    p.addCircle(x, y, r)
    p.addCircle(x, y, r * .5)
    p.setFillType(skia.PathFillType.kEvenOdd)
    return p


DARA, LUM, BRAM, DORN = 'HC-CHR-144', 'HC-CHR-145', 'HC-CHR-036', 'HC-CHR-005'
HANA, PIP, OLD, MUM = (pick(f'HC-CHR-{920 + k}', 'HC-CHR-145', k) for k in (1, 2, 3, 4))
CLERK, SENDER = pick('HC-CHR-925', 'HC-CHR-148', 3), pick('HC-CHR-926', 'HC-CHR-147', 0)
NAN, CARTER = 'HC-CHR-026', 'HC-CHR-040'
V = dict(DARA='EN-19', HANA='EN-27', LUM='EN-04', PIP='EN-28', BRAM='EN-03', DORN='EN-08', NAN='EN-26', CLERK='EN-10', SENDER='EN-31', CARTER='EN-16', OLD='EN-13')
VILLAGE = [OLD, MUM, 'HC-CHR-026', 'HC-CHR-023', 'HC-CHR-020']
MAPS, FLUTE = 'HC-MUS-057', 'HC-MUS-077'
WIND, INSECTS, BIRDS, ROOM, QUIET, PENCIL, RADIATOR = 'HC-SFX-002', 'HC-SFX-021', 'HC-SFX-112', 'HC-SFX-027', 'HC-SFX-179', 'HC-SFX-145', 'HC-SFX-173'
STRING = {'n': ('HC-PRP-116', dict(chi='cam'))}
HIDE = 'HC-MOT-127'


# Hana's supper tune: five notes. Dara always left out the last one.
def _tune(rng, notes):
    out = np.zeros(secs(notes[-1][0] + notes[-1][1] + .3))
    for t, d, a, b in notes:
        k = secs(d)
        f = curve(k, (0, a), (.6, b), (1, b * .985)) * (1 + .006 * dsp.wander(rng, k, 12))
        x = np.sin(2 * np.pi * np.cumsum(f) / dsp.SR) + .06 * np.sin(4 * np.pi * np.cumsum(f) / dsp.SR) + .14 * whistle(rng, k, f, 220)
        dsp.add(out, x * lobe(k, .3, .7), secs(t))
    return dsp.space(out, 'yard', -15)


@shot('HC-SFX-901', 'Supper tune, four notes', 'WW3', -27., 'melody written for this film')
def four_notes(rng):
    return _tune(rng, [(0, .34, 1320, 1480), (.44, .34, 1480, 1760), (.90, .34, 1760, 1480), (1.36, .52, 1480, 1980)])


@shot('HC-SFX-902', 'Supper tune, the last note', 'WW3', -27., 'melody written for this film')
def last_note(rng):
    return _tune(rng, [(0, .85, 1980, 1320)])


def village(id, title, gio='sang', look=None, **o):
    s = Sc(id, title, 'HC-BG-112', look or dict(sang='trung_tinh', chieu='med_lang_chieu', dem='ww3_ga_dem')[gio], 'outdoor', bg_opts=dict(gio=gio, **o))
    return s.amb(INSECTS if gio == 'dem' else BIRDS, -4).amb(WIND, -8)


def office(id, title, gio='dem', den='het', **o):
    s = Sc(id, title, 'HC-BG-111', 'trung_tinh', 'office', bg_opts=dict(gio=gio, den=den, **o))
    return s.amb(RADIATOR, -4).amb(QUIET, -2)


def s1():
    s = village('S1', 'Ten heartbeats', 'dem')
    s.who('PIP', PIP, 'giua-60', 1, 'squat', V['PIP'], emo='worried')
    s.who('HANA', HANA, 'giua+190', -1, 'squat', V['HANA'])
    s.who('LUM', LUM, 'bo_san-260', 1, 'squat', V['LUM'])
    s.prop('HC-PRP-140', 250, 700, z=-300, depth=.6, scale=.42, t0=0, t1=3.2, cao=330., nghieng=-2.)
    s.prop('HC-PRP-140', 760, 640, z=-300, depth=.6, scale=.42, t0=3.2, t1='S1', cao=330., nghieng=-2., day_nhay=.4)
    s.shot('AT', at=(900, 560, 1.12), cam=PULL, lines=[('KE', 'One night, a pilot looked down, and saw a mountain, some trees, and nothing else.', dict(wait=1.)), ('KE', 'That was exactly the idea.', dict(wait=.8))], sfx=[(.1, 'HC-SFX-169', -7, -.5, 9.)],
           do=[(0, 'PIP', 'hide'), (0, 'HANA', 'hide'), (0, 'LUM', 'hide')], post=1.)
    s.shot('MS', on=['PIP', 'HANA'], lines=[('PIP', 'Can I breathe now?', dict(tone='quiet', wait=.8)), ('HANA', 'Not yet.', dict(tone='quiet', wait=.4)), ('PIP', 'Now?', dict(tone='quiet', wait=1.6)), ('HANA', 'Yes. But do it quietly.', dict(tone='quiet', wait=.4))],
           do=[(0, 'PIP', 'show'), (0, 'HANA', 'show'), (0, 'LUM', 'show'), (0, 'PIP', 'look', (1500, 200)), (0, 'HANA', 'look', (1500, 200)), ('L0', 'PIP', 'look', 'HANA'), ('L1', 'HANA', 'look', 'PIP'), ('L3', 'PIP', 'emo', 'HC-MOT-052')], post=1.)
    s.tell(['Forty people lived in Larkfold. All forty could disappear in ten heartbeats.', 'They had done it for nine hundred and two nights, because of the war.', 'And there was one thing about the war that nobody had told them.'], 'WS', on=['LUM', 'PIP', 'HANA'], cam=PUSH,
           do=[(.6, 'LUM', 'base', 'HC-MOT-016'), (1., 'HANA', 'base', 'HC-MOT-016'), (1.4, 'PIP', 'base', 'HC-MOT-016'), (1.6, 'LUM', 'look', (1500, 200))], post=1.4)
    s.card("THE VILLAGE THAT WASN'T THERE", 'An entirely fictional story', 'S2+.6', 'S2+7.')
    s.music(MAPS, -4, t0='S2', fade_in=2.)
    return s.cut('cloth')


def s2():
    s = village('S2', 'A firefly that is not afraid', 'sang')
    s.who('PIP', PIP, 'goc_mit-330', 1, 'stand', V['PIP'])
    s.who('LUM', LUM, 'goc_mit-600', 1, 'stand', V['LUM'])
    s.who('HANA', HANA, 'goc_mit-90', -1, 'HC-MOT-166', V['HANA'], hold=STRING)
    s.prop('HC-PRP-006', 'goc_mit-90', z=-6)
    s.crowd(VILLAGE, 5, 330, 720, 872, 900, ['HC-MOT-016', 'HC-MOT-010'], seed=3, dim=.15, s0=.92, s1=1.)
    s.place('Larkfold. Day 902')
    s.tell(['The rules were simple. No smoke by day, no light by night, and no shouting, ever.', 'So the children learned to whistle like birds. Birds are allowed to be loud.'], 'WS', on=['LUM', 'PIP', 'HANA'], cam=PUSH, sfx=[('L1e-1.8', 'HC-SFX-097', -2, -.4, 5.8)], post=.9)
    s.talk(('PIP', 'The plane winked at us last night. Red, green. Red, green.', dict(emo='smile', to='LUM', act='look_up')),
           ('LUM', "Don't wink back.", dict(emo='worried', to='PIP', post=.7)),
           ('PIP', 'What does a lamp look like? I forgot.', dict(emo='doubt', to='HANA')),
           ('HANA', "Like a firefly that isn't afraid of anybody.", dict(emo='tender', to='PIP', wait=.7)),
           ('PIP', 'I only know the other kind.', dict(emo='fading_smile', to='HANA', wait=.5, post=1.2)), wide=None, every=9)
    s.shot('MS', on='HANA', lines=[('KE', 'Hana, the head of the village, tied one knot in a string for every day. The string was now longer than the street.', dict(wait=.4))], do=[(0, 'HANA', 'look', (1200, 700))], post=1.)
    return s.cut('chalk')


def s3():
    s = office('S3', 'Darken the faint dots')
    s.who('DORN', DORN, 'giua+30', -1, 'formal', V['DORN'])
    s.who('DARA', DARA, 'ban+120', 1, 'stand', V['DARA'])
    s.who('BRAM', BRAM, 'ban-80', 1, 'stand', V['BRAM'], hold={'n': 'HC-PRP-921'})
    s.place('The Map Office. Third month of the war')
    s.tell('In the capital, the war was made of paper.', 'WS', on=['BRAM', 'DARA', 'DORN'], cam=PUSH, wait=1.2, post=.6)
    s.talk(('DORN', 'Sixty names. These villages are drawn too faintly. Make the dots darker by morning.', dict(emo='firm', to='DARA')),
           ('BRAM', "Sixty dots. That's a lot of ink for one night.", dict(emo='doubt', to='DORN')),
           ('DARA', 'Who is looking for them, sir?', dict(emo='worried', to='DORN')),
           ('DORN', 'We draw. Another office looks.', dict(to='DARA', wait=.5)),
           ('BRAM', 'And after the other office has looked?', dict(emo='doubt', to='DORN')),
           ('DORN', 'Then it no longer needs the dot.', dict(to='BRAM', wait=.7, post=2.)), wide=None, every=9)
    return s


def s4():
    s = office('S4', 'Number forty-one', den='mot')
    s.who('DARA', DARA, 'ban-190', 1, 'stand', V['DARA'], emo='worried')
    s.prop('HC-PRP-114', 'ban+50', z=8, tay=0., tra_=0., den_=.6, t1='S3')
    s.prop('HC-PRP-114', 'ban+50', z=8, tay=.5, tra_=0., den_=.6, t0='S3', t1='S4')
    s.prop('HC-PRP-114', 'ban+50', z=8, tay=1., tra_=0., den_=.7, t0='S4')
    s.tell('Sixty names. The forty-first was Larkfold. It was a small place. The only thing it had ever made was her.', 'FS', on='DARA', cam=PUSH, do=[(0, 'DARA', 'look', (700, 720))])
    s.hush('CU', 'DARA', 2.6, emo='afraid', do=[(0, 'DARA', 'look', (700, 760))])
    s.shot('CU', on='DARA', lines=[('KE', 'She did not pick up the pen. She picked up the eraser.', dict(wait=.3))], do=[(0, 'DARA', 'look', (700, 760)), ('L0e', 'DARA', 'emo', 'HC-MOT-063')], post=.5)
    s.shot('AT', at=(645, 742, 4.1), dur=4.4, lines=[('KE', 'First the dot. Then the stream.', dict(wait=.5))], sfx=[(.2, PENCIL, 0)])
    s.shot('AT', at=(645, 742, 4.4), lines=[('KE', 'Then the only road in. Then the name.', dict(wait=.5))], sfx=[(.1, PENCIL, 0)], post=1.)
    s.shot('MS', on='DARA', cam=PULL, lines=[('DARA', "Mother, I'm sending you away for a while.", dict(tone='quiet', wait=1.))], do=[(0, 'DARA', 'look', (700, 720)), ('L0', 'DARA', 'emo', 'HC-MOT-055')], post=2.4)
    s.music(MAPS, -4, fade_in=2.)
    return s


def s5():
    s = office('S5', 'A lake', gio='ngay')
    s.who('BRAM', BRAM, 'ban-190', 1, 'stand', V['BRAM'], hold={'n': 'HC-PRP-921'})
    s.who('DARA', DARA, 'ban+300', -1, 'stand', V['DARA'], emo='worried')
    s.who('DORN', DORN, 'giua+420', -1, 'formal', V['DORN'])
    s.prop('HC-PRP-114', 'ban+50', z=8, tay=1., tra_=0., den_=.4, t1='S6')
    s.prop('HC-PRP-114', 'ban+50', z=8, tay=1., tra_=1., den_=.4, t0='S6')
    s.talk(('BRAM', 'This sheet is lighter than it was yesterday.', dict(emo='doubt', wait=.8)),
           ('DARA', 'Paper dries.', dict(emo='calm', wait=.5)),
           ('BRAM', 'It dried by about forty roofs.', dict(tone='quiet', hear='afraid', wait=.5, post=1.2)), wide='FS')
    s.shot('MS', on='DORN', lines=[('DORN', 'What is that white patch?', dict(wait=1.2))], do=[(0, 'DORN', 'move', 'giua+170', dict(dur=1.4)), (0, 'DORN', 'look', (640, 740)), ('L0', 'DORN', 'emo', 'HC-MOT-061')], sfx=[(.1, 'HC-SFX-039', -4, .3, 1.5)])
    s.shot('MCU', on='DARA', dur=2.2, do=[(0, 'DARA', 'look', 'DORN'), (.2, 'DARA', 'emo', 'HC-MOT-057')])
    s.shot('MS', on='BRAM', dur=1.9, do=[(.2, 'BRAM', 'gesture', 'HC-MOT-028')], sfx=[(.8, 'HC-SFX-130', 2, 0., 1.4)])
    s.shot('AT', at=(640, 740, 3.4), lines=[('BRAM', "That's a lake, sir. I am so sorry. I have made a lake.", dict(wait=.7))], post=.5)
    s.shot('MCU', on='DORN', lines=[('DORN', 'Tea. In my office.', dict(wait=.5)), ('DORN', 'There is no time to draw it again. Print from this one.', dict(wait=.6))], do=[(0, 'DORN', 'look', 'BRAM'), ('L0', 'DORN', 'emo', 'HC-MOT-058'), ('L1', 'DORN', 'emo', 'HC-MOT-060')], post=.7)
    s.shot('MS', on=['BRAM', 'DARA'], lines=[('BRAM', 'You owe me a cup of tea.', dict(tone='quiet', wait=.8))], do=[(0, 'DORN', 'hide'), (0, 'BRAM', 'look', 'DARA'), (0, 'DARA', 'look', 'BRAM'), ('L0', 'BRAM', 'emo', 'HC-MOT-052'), ('L0+.8', 'DARA', 'emo', 'HC-MOT-053')], post=1.3)
    return s


def s5b():
    s = Sc('S51', 'The old tracing', 'HC-BG-030', 'ww2_pho_mua', 'outdoor', bg_opts=dict(mua=False))
    s.who('DARA', DARA, 'hieu+60', 1, 'stand', V['DARA'], emo='sad')
    s.vfx('HC-VFX-099', 'hieu+250', 890, z=40, huong=1.)
    s.tell('That night she burned the old tracing too. From now on, the road to Larkfold existed in one place. Behind her glasses.', 'MLS', on='DARA', dx=90, cam=PUSH, do=[(0, 'DARA', 'look', (1300, 780)), ('L0e-1', 'DARA', 'look', (1500, 300))], sfx=[(.1, 'HC-SFX-132', 0)], post=2.)
    s.amb('HC-SFX-131', -8).amb(WIND, -6)
    return s.cut('earth')


def s6():
    s = village('S6', 'It rattles', 'sang', phoi=False)
    s.prop('HC-PRP-115', 'goc_mit+20', z=-3, the='mit')
    s.who('OLD', OLD, 'goc_mit-190', 1, 'stand', V['OLD'])
    s.who('LUM', LUM, 'goc_mit-420', 1, 'stand', V['LUM'])
    s.who('PIP', PIP, 'goc_mit-560', 1, 'stand', V['PIP'])
    s.who('HANA', HANA, 'goc_mit-720', 1, 'stand', V['HANA'], emo='firm')
    s.crowd(VILLAGE[1:], 5, 250, 600, 870, 900, ['HC-MOT-010', 'HC-MOT-003'], faces=1, seed=8, dim=.15, look=None, emo='HC-MOT-056', s0=.92, s1=1.)
    s.place('Day 910')
    s.tell('On day nine hundred and ten, something fell out of the sky, and did not explode.', 'WS', on=['HANA', 'PIP', 'LUM', 'OLD'], cam=SLIDE, wait=1., post=1.)
    s.shot('MCU', on='LUM', lines=[('LUM', 'There is writing on the side.', dict(tone='quiet', wait=.4))], do=[(0, 'LUM', 'look', (1420, 560)), (0, 'LUM', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='HANA', lines=[('HANA', "We don't read what falls from the sky.", dict(wait=.4))], do=[(0, 'HANA', 'look', 'LUM')], post=.5)
    s.shot('MS', on='OLD', dx=60, lines=[('OLD', 'It rattles.', dict(wait=1.4))], do=[(0, 'OLD', 'look', (1420, 600)), (.3, 'OLD', 'gesture', 'HC-MOT-046'), ('L0', 'OLD', 'emo', 'HC-MOT-057')], sfx=[(.7, 'HC-SFX-149', -4, .3, 1.2)])
    s.shot('MCU', on='LUM', over='PIP', lines=[('LUM', 'Dangerous things always rattle.', dict(wait=.4)), ('PIP', 'So does Grandpa.', dict(wait=.5))], do=[(0, 'LUM', 'face', -1), (0, 'LUM', 'look', 'PIP'), (0, 'PIP', 'look', 'LUM')], post=.8)
    s.shot('MS', on='HANA', lines=[('HANA', 'Bury it. Under the big tree. And plant potatoes on top.', dict(wait=.5))], do=[(0, 'HANA', 'look', 'LUM'), ('L0', 'HANA', 'gesture', 'HC-MOT-030')], post=.8)
    return s.cut('earth')


def s6b():
    s = village('S61', 'Potatoes', 'chieu', phoi=False)
    s.prop('HC-PRP-115', 'goc_mit-20', z=12, the='dat', chon=1., scale=.8, depth=1.02)
    s.who('LUM', LUM, 'goc_mit-300', 1, 'HC-MOT-069', V['LUM'], hold={'n': 'HC-PRP-045'})
    s.who('HANA', HANA, 'goc_mit-560', 1, 'stand', V['HANA'], hold=STRING)
    s.tell('They dug all afternoon. That night nobody in Larkfold slept well. The potatoes did.', 'FS', on=['HANA', 'LUM'], dx=200, cam=PUSH, do=[(0, 'HANA', 'look', 'LUM')], sfx=[(.4, 'HC-SFX-139', -2), (3.4, 'HC-SFX-139', -5)], post=1.6)
    s.music('HC-MUS-078', -4)
    return s.cut('page')


def s7():
    s = Sc('S7', 'An empty area', 'HC-BG-083', 'trung_tinh', 'office', bg_opts=dict(dem=False, song_am=False))
    s.who('CLERK', CLERK, 'giua+240', -1, 'stand', V['CLERK'], hold={'n': 'HC-PRP-003'})
    s.who('DARA', DARA, 'giua-300', 1, 'stand', V['DARA'])
    s.prop('HC-PRP-114', 'giua-30', z=-8, tay=1., tra_=1., den_=.3)
    s.place('Supplies. Eighth month of the war')
    s.tell('A white patch on a map has one weakness. It works on everybody.', 'WS', on=['DARA', 'CLERK'], cam=PUSH, wait=1.)
    s.talk(('CLERK', 'Rice. Salt. Medicine. One box for every village.', dict(emo='calm')),
           ('DARA', 'And here?', dict(emo='worried', act='point')),
           ('CLERK', 'Nothing for there. Nobody lives there.', dict(wait=.5)),
           ('DARA', 'Somebody might.', dict(tone='quiet')),
           ('CLERK', "Not according to the map, and it's a very good map. Who drew it?", dict(emo='doubt')),
           ('DARA', 'I did.', dict(wait=.8, tone='quiet', emo='sad')),
           ('CLERK', 'Then you would know.', dict(emo='smile', wait=.5, hear='sad', post=2.2)), wide=None, every=9)
    s.amb(ROOM, -2).amb('HC-SFX-044', -6)
    return s


def hut(id, title, den):
    s = Sc(id, title, 'HC-BG-017', 'ww3_ga_dem' if not den else 'cq_dem_vay', 'hut', bg_opts=dict(den=den, mam=False))
    s.who('NAN', NAN, 'chieu+150', -1, 'HC-MOT-135', V['NAN'], emo='tired')
    s.prop('HC-PRP-015', 1650, 930, z=30, scale=1.5)      # stands in front of the stove: there is no fire in this village
    return s.amb(INSECTS, -8).amb(QUIET, 0)


def s8():
    s = hut('S8', 'One day I was ill', False)
    s.who('HANA', HANA, 'chieu-130', 1, 'kneel', V['HANA'])
    s.who('LUM', LUM, 'chieu-380', 1, 'stand', V['LUM'])
    s.place('Day 915')
    s.tell('In Larkfold, old Nan had a cough, and the medicine tin had an echo.', 'FS', on=['LUM', 'HANA', 'NAN'], cam=PUSH, sfx=[(.4, 'HC-SFX-157', -4)], post=.7)
    s.talk(('LUM', "There'll be post this month. With medicine. I can feel it.", dict(emo='smile', to='NAN')),
           ('NAN', 'You have felt it nine hundred and fifteen times.', dict(emo='fading_smile', to='LUM')),
           ('LUM', 'Nine hundred and fourteen. One day I was ill.', dict(emo='doubt', to='NAN', hear='smile', post=.9)),
           ('NAN', "When I'm well, I want to see all your faces again. In the light. I've forgotten who is ugly.", dict(emo='smile', to='HANA', wait=.6)),
           ('HANA', 'Lum is.', dict(to='NAN', wait=.5)),
           ('LUM', 'I am standing right here.', dict(emo='doubt', to='HANA', wait=.6, post=1.4)), wide=None, every=9)
    return s.cut('page')


def s9():
    s = Sc('S9', 'Seven stamps', 'HC-BG-006', 'ww1_van_phong', 'hall')
    s.who('DARA', DARA, 'quay', 1, 'stand', V['DARA'])
    s.who('SENDER', SENDER, 'quay+250', -1, 'stand', V['SENDER'])
    s.place('City registry. Ninth month of the war')
    s.tell('Then the new map was printed, and it had seven stamps on it. After seven stamps, a thing is true.', 'WS', on=['DARA', 'SENDER'], cam=PUSH, sfx=[(1., 'HC-SFX-143', -2)], post=.4)
    s.talk(('SENDER', 'Place of birth?'), ('DARA', 'Larkfold.', dict(wait=.5)),
           ('SENDER', 'There is no Larkfold.', dict(emo='doubt', wait=.9)),
           ('DARA', 'I was born there.', dict(emo='worried')),
           ('SENDER', 'According to this, you were born halfway up a mountain, with nobody in it.', dict(wait=.5)),
           ('DARA', 'That must have been hard for my mother.', dict(emo='sad', tone='quiet', wait=1., hear='surprised', post=1.6)), wide=None, every=9)
    s.amb('HC-SFX-031', -10).amb('HC-SFX-020', -4)
    return s.cut('letter')


def s10():
    s = village('S10', 'The postman writes', 'chieu')
    s.who('HANA', HANA, 'goc_mit-90', -1, 'HC-MOT-166', V['HANA'], hold=STRING)
    s.prop('HC-PRP-006', 'goc_mit-90', z=-6)
    s.who('LUM', LUM, 'goc_mit-370', 1, 'stand', V['LUM'], hold={'n': 'HC-PRP-002'})
    s.who('OLD', OLD, 'goc_mit+150', -1, 'stand', V['OLD'])
    s.place('Day 918')
    s.tell('Since there was no post to deliver, the postman had started to write some.', 'FS', on=['LUM', 'HANA', 'OLD'], cam=PUSH, wait=1.)
    s.shot('MCU', on='LUM', lines=[('LUM', '"Dear Mother, I am well. Every Sunday I eat chicken."', dict(wait=.4))], do=[(0, 'LUM', 'gesture', 'HC-MOT-036'), ('L0e', 'LUM', 'look', 'HANA'), ('L0e', 'LUM', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='HANA', lines=[('HANA', 'Chicken. How nice for her.', dict(wait=.5))], do=[(0, 'HANA', 'look', 'LUM'), ('L0', 'HANA', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('FS', on=['LUM', 'HANA', 'OLD'], dur=2.6, do=[(0, 'LUM', 'face', -1), (.1, 'LUM', 'move', 'goc_mit-1000', dict(dur=2.8))])
    s.shot('MCU', on='OLD', lines=[('OLD', 'So Dara is well!', dict(wait=.2))], do=[(0, 'LUM', 'hide'), (0, 'OLD', 'look', 'HANA'), (0, 'HANA', 'face', 1), ('L0', 'OLD', 'emo', 'HC-MOT-052')])
    s.shot('CU', on='HANA', lines=[('HANA', "My Dara hasn't touched chicken since she was four. One of them was her friend.", dict(wait=.5)), ('HANA', 'Leave it. I want him to read it to me again tomorrow.', dict(tone='quiet', wait=1.))], do=[(0, 'HANA', 'look', 'OLD'), ('L0', 'HANA', 'emo', 'HC-MOT-053'), ('L1', 'HANA', 'emo', 'HC-MOT-062')], post=1.8)
    s.music(FLUTE, -5, fade_in=2.)
    return s


def s11():
    s = office('S11', 'Lying on the lake', den='tat', trong_=True)
    s.who('BRAM', BRAM, 'giua-60', 1, 'HC-MOT-133', V['BRAM'], emo='tired')
    s.who('DARA', DARA, 'giua+190', -1, 'kneel', V['DARA'], emo='worried')
    s.vfx('HC-VFX-016', 960, 120, z=60)
    s.vfx('HC-VFX-088', 0, 0, z=20, gio=.5, het=4., n=18)
    s.place('The Map Office. Twelfth month of the war')
    s.tell('In the twelfth month, the war came to see the people who were drawing it.', 'WS', on=['BRAM', 'DARA'], cam=PULL, wait=1.4, sfx=[(.05, 'HC-SFX-054', 3), (.3, 'HC-SFX-063', 2)], post=.8)
    s.talk(('BRAM', 'Is my tea safe?', dict(emo='worried', tone='quiet')),
           ('DARA', "Your tea is fine. Your leg isn't. Lie still.", dict(emo='firm')),
           ('BRAM', "I am lying on the lake. It's not very deep.", dict(emo='fading_smile', wait=.5)),
           ('BRAM', "There's a village under here, isn't there?", dict(tone='quiet', wait=.7, hear='afraid')),
           ('DARA', 'There was.', dict(tone='quiet', wait=.7)),
           ('BRAM', 'You always press too hard, Dara. With pencils. With everything.', dict(tone='quiet', emo='tender', wait=.6, hear='tears', post=2.)), wide=None, every=9)
    return s


def s12():
    s = village('S12', 'Too good at this', 'chieu')
    s.who('PIP', PIP, 'goc_mit+70', -1, 'squat', V['PIP'], emo='smile')
    s.who('LUM', LUM, 'goc_mit-760', 1, 'stand', V['LUM'])
    s.place('Day 920')
    s.tell(['The children of Larkfold had only one game, and all of them were too good at it.', 'By supper time, six children had stopped looking for Pip, and gone home.'], 'WS', on=['LUM', 'PIP'], cam=PUSH, do=[(0, 'PIP', 'look', (900, 700)), ('L1', 'PIP', 'emo', 'HC-MOT-053')], sfx=[(.3, 'HC-SFX-097', -5, .5, 1.6)], post=.7)
    s.shot('MCU', on='PIP', lines=[('PIP', 'Did I win?', dict(tone='quiet', wait=1.))], do=[(0, 'PIP', 'look', (900, 700)), ('L0', 'PIP', 'emo', 'HC-MOT-056')], post=.9)
    s.shot('FS', on=['LUM', 'PIP'], lines=[('LUM', 'Oh! I walked past you twice.', dict(wait=2.))], do=[(0, 'LUM', 'move', 'goc_mit-190', dict(dur=1.9)), ('L0-.2', 'LUM', 'look', 'PIP'), ('L0', 'LUM', 'emo', 'HC-MOT-059'), ('L0+.3', 'PIP', 'look', 'LUM')])
    s.talk(('PIP', 'Being this good is very sad.', dict(emo='sad', wait=.5, frame='CU', dy=20)),
           ('LUM', "I know. I'm a postman.", dict(emo='tender', wait=.8, post=1.8)), wide=None, over=False)
    s.music(FLUTE, -5, fade_in=1.5)
    return s.cut('lights')


def s13():
    s = Sc('S13', 'Which road?', 'HC-BG-095', 'cq_som_mai', 'outdoor', bg_opts=dict(gio='ngay', phoi=True))
    s.who('BRAM', BRAM, 'giua-160', 1, 'stick', V['BRAM'])
    s.who('DARA', DARA, 'giua+110', -1, 'stand', V['DARA'])
    s.crowd(['HC-CHR-035', 'HC-CHR-037', 'HC-CHR-039', 'HC-CHR-041', 'HC-CHR-042', 'HC-CHR-034', 'HC-CHR-040'], 11, 160, 1780, 866, 900, ['HC-MOT-016', 'HC-MOT-010'], seed=6, dim=.12, emo='HC-MOT-052', gap=(640, 1240), drift=6., s0=.88, s1=1.)
    s.place('The capital. Sixteenth month of the war')
    s.tell('And then, one morning, every bell in the capital rang at once.', 'WS', on=['BRAM', 'DARA'], cam=CRANE_DOWN, sfx=[(.1, 'HC-SFX-017', 4), (3., 'HC-SFX-151', -4)], wait=1.4, post=.8)
    s.talk(('BRAM', "It's over. Dara, it's over! Go home!", dict(emo='smile', tone='laugh', hear='smile')),
           ('DARA', 'Yes. Yes!', dict(emo='smile', wait=.5, post=.9)), wide=None, over=False)
    s.shot('CU', on='DARA', lines=[('DARA', 'Which road?', dict(tone='quiet', wait=1.6))], do=[(0, 'DARA', 'look', 'BRAM'), ('L0-1.', 'DARA', 'emo', 'HC-MOT-053'), ('L0', 'DARA', 'emo', 'HC-MOT-057')], post=1.4)
    s.tell('She had hidden the village from the whole world. She was part of the world.', 'MS', on=['BRAM', 'DARA'], cam=PULL, do=[(0, 'BRAM', 'emo', 'HC-MOT-054'), (0, 'DARA', 'emo', 'HC-MOT-054')], post=1.6)
    s.amb('HC-SFX-031', -6)
    s.music('HC-MUS-005', -4, t1='S3', fade_out=1.2)
    return s


def s14():
    s = village('S14', 'Doing it right', 'dem')
    s.who('LUM', LUM, 'bo_san+40', 1, 'stand', V['LUM'])
    s.who('HANA', HANA, 'bo_san+300', -1, 'stand', V['HANA'], hold=STRING)
    s.place('Day 930')
    s.tell('The good news was sent to every place on the map.', 'WS', on=['LUM', 'HANA'], wait=1.2, post=.8)
    s.talk(('LUM', 'I could walk down, and ask somebody.', dict(emo='worried', wait=.4)),
           ('HANA', 'Five people walked down to ask somebody. Did one of them come back?', dict(emo='firm', wait=.4)),
           ('LUM', 'Maybe they did come back.', dict(tone='quiet', wait=.9)),
           ('LUM', "Maybe they couldn't find us.", dict(tone='quiet', emo='afraid', wait=.7, hear='worried', post=1.8)),
           ('HANA', 'Then we are doing it right.', dict(tone='quiet', emo='firm', wait=.6, post=1.)), wide=None, every=9)
    s.shot('CU', on='HANA', dur=3., do=[(0, 'HANA', 'look', (300, 700)), (.4, 'HANA', 'emo', 'HC-MOT-054')])
    return s.cut('mist')


def s15():
    s = Sc('S15', 'Under the tea', 'HC-BG-116', 'trung_tinh', 'hall', bg_opts=dict(mua=False))
    s.who('SENDER', SENDER, 'ban-60', -1, 'stand', V['SENDER'])
    s.who('DARA', DARA, 'ban-330', 1, 'stand', V['DARA'])
    s.prop('HC-PRP-114', 'ban+190', z=-8, tay=1., tra_=1., den_=.2)
    s.place('The Office for Going Home')
    s.tell('There was an office that could send anybody home. All it needed was a place to send them.', 'WS', on=['DARA', 'SENDER'], cam=PUSH, wait=1.1)
    s.talk(('SENDER', "That isn't a place. That's a tea stain.", dict(emo='doubt', act='point')),
           ('DARA', "It's under the tea.", dict(emo='firm', wait=.4)),
           ('SENDER', 'Then somebody who lives there must sign the form.', dict(emo='firm')),
           ('DARA', 'They would have to know that there is a form.', dict(emo='tired', wait=.4)),
           ('SENDER', 'Our planes have been over it twenty times. No smoke. No lights. Nobody.', dict(emo='calm')),
           ('DARA', "They're very good at that.", dict(emo='fading_smile', tone='quiet')),
           ('SENDER', 'At what?', dict(emo='surprised')),
           ('DARA', 'At nobody.', dict(tone='quiet', wait=.6, emo='sad', post=1.5)), wide=None, every=9)
    s.shot('WS', on=['DARA', 'SENDER'], cam=PULL, lines=[('KE', 'She came back the next week, and the week after. To find the road, she needed a map. To correct the map, she needed a road.', dict(wait=.3))], do=[(0, 'SENDER', 'gesture', 'HC-MOT-037')], post=1.)
    s.amb('HC-SFX-020', -2).amb(ROOM, -2)
    return s.cut('match')


def s16():
    s = hut('S16', 'Eleven seconds', False)
    s.who('PIP', PIP, 'chieu-90', 1, 'kneel', V['PIP'])
    s.place('Day 938')
    s.talk(('NAN', "Is that Pip? I can't tell. It's so long since I saw a face after supper.", dict(tone='quiet', emo='tired', wait=1.)),
           ('PIP', "It's me. I've got something. It was in Grandpa's box. He is saving it for the end of the war.", dict(tone='quiet', emo='worried', wait=.5, post=1.)), wide='MS')
    return s


def s16b():
    s = hut('S161', 'A face', True)
    s.who('PIP', PIP, 'chieu-90', 1, 'kneel', V['PIP'], emo='smile', hold={'n': ('HC-PRP-157', dict(dua=.2))})
    s.who('HANA', HANA, 'chieu-820', 1, 'stand', V['HANA'], hidden=True)
    s.shot('MS', on=['PIP', 'NAN'], dur=3.2, sfx=[(.02, 'HC-SFX-132', 0)], do=[(0, 'NAN', 'look', 'PIP'), (0, 'PIP', 'look', 'NAN'), (.6, 'NAN', 'emo', 'HC-MOT-059')])
    s.shot('CU', on='NAN', cam=PUSH, lines=[('NAN', 'Oh. There you are.', dict(tone='quiet', wait=.5)), ('NAN', 'Freckles! Why did nobody tell me about the freckles?', dict(tone='quiet', wait=.7))], do=[(0, 'NAN', 'look', 'PIP'), ('L0', 'NAN', 'emo', 'HC-MOT-062'), ('L1', 'NAN', 'emo', 'HC-MOT-052')], post=.5)
    s.shot('CU', on='PIP', dur=1.8, do=[(0, 'PIP', 'look', 'NAN'), (.2, 'PIP', 'emo', 'HC-MOT-052')])
    s.shot('FS', on=['PIP', 'NAN'], lines=[('HANA', 'Put it out! Put it out!', dict(tone='quiet', wait=.3))], do=[(0, 'HANA', 'show'), (0, 'HANA', 'move', 'chieu-300', dict(dur=1.1)), (0, 'HANA', 'emo', 'HC-MOT-057'), (.4, 'PIP', 'emo', 'HC-MOT-057'), (.5, 'PIP', 'look', 'HANA')], post=.1)
    s.music(FLUTE, -5, t1='S3', fade_in=1., fade_out=.8)
    return s


def s16c():
    s = hut('S162', 'Before morning', False)
    s.who('PIP', PIP, 'chieu-90', 1, 'kneel', V['PIP'], emo='sad')
    s.who('HANA', HANA, 'chieu-330', 1, 'stand', V['HANA'], emo='sad')
    s.d['cast']['NAN']['base'] = 'HC-MOT-137'
    s.tell(['The lamp had burned for eleven seconds. It was the first light in Larkfold in two and a half years.', 'Nan died before morning.'], 'WS', on=['HANA', 'PIP', 'NAN'], cam=PULL, wait=1.6, do=[(0, 'PIP', 'look', 'NAN'), (0, 'HANA', 'look', 'NAN')], post=2.6)
    s.d['shots'][0]['lines'][1]['wait'] = 1.4
    return s


def s17():
    s = Sc('S17', 'What the paper kept', 'HC-BG-083', 'trung_tinh', 'office', bg_opts=dict(dem=True, song_am=False))
    s.who('BRAM', BRAM, 'ban-330', 1, 'stand', V['BRAM'], hold={'n': 'HC-PRP-921'})
    s.who('DARA', DARA, 'ban-60', -1, 'stand', V['DARA'])
    s.prop('HC-PRP-114', 'ban+150', z=8, tay=1., tra_=0., den_=.3, chi_=0., t1='S5')
    s.prop('HC-PRP-114', 'ban+150', z=8, tay=1., tra_=0., den_=.5, chi_=.5, t0='S5', t1='S6')
    s.prop('HC-PRP-114', 'ban+150', z=8, tay=1., tra_=0., den_=.6, chi_=1., t0='S6')
    s.talk(('BRAM', 'I found your backing sheet. The one from under the map.', dict(emo='smile', wait=1.)),
           ('DARA', "It's blank.", dict(emo='tired')),
           ('BRAM', 'You always pressed too hard. I did mention it.', dict(emo='tender', wait=.5, hear='surprised')),
           ('BRAM', 'Take a soft pencil. And for once, be gentle.', dict(tone='quiet', wait=.4, hear='listening')), wide='MS')
    s.shot('MS', on='DARA', dur=2.6, do=[(0, 'DARA', 'face', 1), (0, 'DARA', 'base', 'HC-MOT-016'), (.2, 'DARA', 'gesture', 'HC-MOT-031'), (0, 'DARA', 'look', (1500, 740))], sfx=[(.3, PENCIL, 1)])
    s.shot('AT', at=(1555, 742, 4.), dur=2.8, sfx=[(.1, PENCIL, 2)])
    s.shot('AT', at=(1555, 742, 4.4), lines=[('DARA', "The stream. That's our stream. And the road.", dict(tone='quiet', wait=.5))], post=.8)
    s.shot('CU', on='DARA', cam=PUSH, lines=[('KE', 'An eraser takes away the pencil. It cannot take away the hand.', dict(wait=.6))], do=[(0, 'DARA', 'look', (1450, 760)), (0, 'DARA', 'emo', 'HC-MOT-055'), ('L0e', 'DARA', 'emo', 'HC-MOT-052')], post=1.6)
    s.amb(QUIET, 0)
    s.music(MAPS, -3, t0='S4', fade_in=1.)
    return s.cut('chalk')


def s18():
    s = Sc('S18', 'Only birds', 'HC-BG-113', 'trung_tinh', 'outdoor', bg_opts=dict(gio='sang'))
    s.who('DARA', DARA, 'giua-420', 1, 'stand', V['DARA'])
    s.who('CARTER', CARTER, 'giua+170', -1, 'stick', V['CARTER'])
    s.shot('WS', on=['DARA', 'CARTER'], cam=PUSH, dur=3.6, do=[(.2, 'DARA', 'move', 'giua-110', dict(dur=2.8, gait='HC-MOT-017'))])
    s.talk(('DARA', 'Is there a village up there?', dict(emo='worried')),
           ('CARTER', 'Look at the map. Nobody lives up there.', dict(emo='calm')),
           ('DARA', 'I drew the map.', dict(emo='tired')),
           ('CARTER', 'Then you would know. There are only birds. Very polite birds. They sing one at a time.', dict(emo='smile', hear='surprised', wait=.5)),
           ('CARTER', 'And at supper time there is one that sounds just like a woman shouting at a child.', dict(emo='doubt', wait=.4, hear='tears', post=.8)), wide=None, every=9)
    s.shot('CU', on='DARA', lines=[('DARA', "Yes. That's my mother.", dict(tone='quiet', wait=.8))], do=[(0, 'DARA', 'look', 'CARTER'), ('L0', 'DARA', 'emo', 'HC-MOT-052')], post=1.4)
    s.amb(WIND, -2).amb(BIRDS, -8)
    return s.cut('mist')


def s19():
    s = village('S19', 'Nobody home', 'sang')
    s.who('DARA', DARA, 'bo_san-330', 1, 'stand', V['DARA'])
    s.prop('HC-PRP-148', 'giua+60', z=-10, scale=.8, dua=.9)
    s.place('Day 940')
    s.shot('WS', on='DARA', at=None, dx=330, lines=[('KE', 'She found the road, and at the end of it, the houses. There was nobody in them.', dict(wait=.8))], do=[(.2, 'DARA', 'move', 'bo_san-30', dict(dur=3.4, gait='HC-MOT-018')), (3.8, 'DARA', 'look', (1300, 700))], cam=PUSH, post=.5)
    s.shot('AT', at=(1010, 690, 2.1), lines=[('KE', 'But the soup was warm. And a cradle was still rocking.', dict(wait=.4))], sfx=[(.4, 'HC-SFX-168', -10, 0., 3.)], post=1.)
    s.shot('MCU', on='DARA', lines=[('DARA', 'Mother?', dict(wait=.6))], do=[(0, 'DARA', 'look', (1300, 600)), (0, 'DARA', 'emo', 'HC-MOT-056')], post=1.2)
    return s


def s19b():
    s = village('S191', 'Behind the tree', 'sang', phoi=False)
    s.who('PIP', PIP, 'goc_mit-110', -1, 'squat', V['PIP'], emo='worried')
    s.who('HANA', HANA, 'goc_mit+60', -1, 'squat', V['HANA'], emo='firm')
    s.who('LUM', LUM, 'goc_mit+260', -1, 'squat', V['LUM'], emo='afraid')
    s.shot('MS', on=['PIP', 'HANA', 'LUM'], lines=[('PIP', 'It sounds just like Dara.', dict(tone='quiet', wait=.6)), ('LUM', "It even looks like Dara.", dict(tone='quiet', wait=.4)), ('HANA', 'Yes. They are very good at imitating.', dict(tone='quiet', wait=.8))],
           do=[(0, k, 'look', (700, 700)) for k in ('PIP', 'HANA', 'LUM')] + [('L2-.4', 'HANA', 'emo', 'HC-MOT-061')], post=1.2)
    return s


def s20():
    s = village('S20', 'The last note', 'sang')
    s.who('DARA', DARA, 'bo_san+40', 1, 'stand', V['DARA'], emo='sad')
    s.who('PIP', PIP, 'goc_mit+60', -1, 'squat', V['PIP'], hidden=True)
    s.who('HANA', HANA, 'goc_mit-40', -1, 'stand', V['HANA'], hidden=True)
    s.shot('MS', on='DARA', lines=[('KE', 'When Dara was a child, her mother had a tune to call her in for supper. It had five notes.', dict(wait=.5)), ('KE', 'Dara whistled four of them.', dict(wait=.4))], do=[(0, 'DARA', 'look', (1300, 500)), ('L0e', 'DARA', 'emo', 'HC-MOT-062')], post=.3)
    s.shot('CU', on='DARA', dur=5.2, sfx=[(.4, 'HC-SFX-901', 2)], do=[(0, 'DARA', 'look', (1300, 500)), (.35, 'DARA', 'set', dict(mouth=.22)), (2.3, 'DARA', 'set', dict(mouth=0.))])
    s.shot('AT', at=(1180, 640, 1.3), dur=5.4, sfx=[(3., 'HC-SFX-902', 1, .5)], do=[(3.2, 'DARA', 'emo', 'HC-MOT-059')])
    s.shot('MS', on='PIP', lines=[('PIP', "Sorry. It wasn't finished.", dict(tone='quiet', wait=.8))], do=[(0, 'PIP', 'show'), (0, 'PIP', 'look', 'DARA'), (.2, 'PIP', 'base', 'HC-MOT-016'), (0, 'PIP', 'emo', 'HC-MOT-056')], post=.7)
    s.shot('MCU', on='HANA', cam=PUSH, lines=[('HANA', 'Only one child ever left out the last note.', dict(tone='quiet', wait=.8)), ('HANA', 'She was always late for supper.', dict(tone='quiet', wait=.8))], do=[(0, 'HANA', 'show'), (0, 'PIP', 'move', 'goc_mit+170', dict(dur=.5)), (0, 'HANA', 'look', 'DARA'), ('L0', 'HANA', 'emo', 'HC-MOT-059'), ('L1', 'HANA', 'emo', 'HC-MOT-055')], post=2.2)
    s.d['amb'][0]['gain'] = -14
    return s


def s21():
    s = village('S21', 'Speak softly', 'sang')
    s.who('HANA', HANA, 'giua+120', -1, 'stand', V['HANA'])
    s.who('DARA', DARA, 'giua-130', 1, 'stand', V['DARA'])
    s.who('LUM', LUM, 'giua+330', -1, 'stand', V['LUM'])
    s.who('PIP', PIP, 'giua+480', -1, 'stand', V['PIP'])
    s.crowd(VILLAGE, 7, 1330, 1800, 868, 902, ['HC-MOT-016', 'HC-MOT-003'], faces=-1, seed=12, dim=.12, look='DARA', s0=.9, s1=1.)
    s.shot('MS', on=['DARA', 'HANA'], dur=2.6, do=[(0, 'DARA', 'look', 'HANA'), (0, 'HANA', 'look', 'DARA'), (.2, 'HANA', 'gesture', 'HC-MOT-043'), (0, 'DARA', 'emo', 'HC-MOT-055')])
    s.talk(('HANA', 'Speak softly, child. The planes.', dict(tone='quiet', emo='worried')),
           ('DARA', 'Mother, the planes are looking for you. To bring you home.', dict(emo='tender', hear='doubt')),
           ('HANA', 'There is a war.', dict(tone='quiet', emo='firm', wait=.6)),
           ('DARA', 'No. The war is over.', dict(tone='quiet', wait=.9, hear='surprised', post=1.2)), wide=None, every=9)
    s.shot('MS', on=['LUM', 'PIP'], lines=[('LUM', 'Over? Since this morning?', dict(wait=.5))], do=[(0, 'LUM', 'look', 'DARA'), (0, 'PIP', 'look', 'DARA'), ('L0', 'LUM', 'emo', 'HC-MOT-059')], post=.4)
    s.shot('CU', on='DARA', lines=[('DARA', 'Since fifteen months ago.', dict(tone='quiet', wait=1.))], do=[(0, 'DARA', 'look', 'LUM'), (0, 'DARA', 'emo', 'HC-MOT-054')], post=2.4)
    s.shot('WS', on=['DARA', 'HANA', 'LUM', 'PIP'], cam=PULL, dur=3.4)
    s.shot('CU', on='PIP', lines=[('PIP', 'Then what was I hiding from last night?', dict(tone='quiet', wait=.6))], do=[(0, 'PIP', 'look', 'DARA'), (0, 'PIP', 'emo', 'HC-MOT-056')], post=3.)
    s.d['amb'][0]['gain'] = -12
    return s


def s22():
    s = village('S22', 'What was in the box', 'chieu', phoi=False)
    s.prop('HC-PRP-115', 'goc_mit-120', z=-3, the='dat', mo=1., scale=.9)
    s.who('LUM', LUM, 'goc_mit-420', 1, 'stand', V['LUM'], hold={'n': 'HC-PRP-002'})
    s.who('OLD', OLD, 'goc_mit+200', -1, 'stand', V['OLD'])
    s.who('HANA', HANA, 'goc_mit-690', 1, 'stand', V['HANA'])
    s.who('DARA', DARA, 'goc_mit-880', 1, 'stand', V['DARA'])
    s.crowd(VILLAGE[1:], 4, 200, 480, 870, 898, ['HC-MOT-016', 'HC-MOT-003'], faces=1, seed=15, dim=.18, emo='HC-MOT-054', s0=.9, s1=1.)
    s.tell('They dug up the box. There were sweets in it, and lamps. The thing that rattled was a music box.', 'WS', on=['DARA', 'HANA', 'LUM', 'OLD'], cam=PUSH, sfx=[(.2, 'HC-SFX-139', -2)], wait=1., post=.5)
    s.shot('MCU', on='LUM', lines=[('LUM', '"Peace has come. If you are there, light one fire, and we will find you."', dict(wait=.9))], do=[(0, 'LUM', 'gesture', 'HC-MOT-036'), ('L0e-.8', 'LUM', 'emo', 'HC-MOT-054')], sfx=[(.2, 'HC-SFX-005', -2)], post=1.4)
    s.shot('MS', on='LUM', lines=[('LUM', 'My first real letter in two years. And I delivered it into the ground.', dict(tone='quiet', wait=.4))], do=[(0, 'LUM', 'look', 'HANA')], post=.6)
    s.shot('MCU', on='OLD', lines=[('OLD', 'We buried the peace.', dict(tone='quiet', wait=.5)), ('OLD', 'And put potatoes on it.', dict(tone='quiet', wait=.8))], do=[(0, 'OLD', 'look', (1300, 880)), (0, 'OLD', 'emo', 'HC-MOT-054')], post=1.6)
    s.shot('CU', on='HANA', cam=PUSH, lines=[('KE', 'At the bottom was a small brown bottle. For coughs. Two spoons, morning and night.', dict(wait=1.)), ('KE', 'It had been there since day nine hundred and ten.', dict(wait=1.2))], do=[(0, 'HANA', 'look', (1200, 860)), ('L0+2', 'HANA', 'emo', 'HC-MOT-054'), ('L1', 'HANA', 'emo', 'HC-MOT-055')], post=3.2)
    return s


def s23():
    s = Sc('S23', "Don't subtract", 'HC-BG-092', 'med_lang_chieu', 'outdoor')
    s.who('HANA', HANA, 850, 1, 'stand', V['HANA'], hold=STRING)
    s.who('DARA', DARA, 1110, -1, 'stand', V['DARA'])
    s.prop('HC-PRP-073', 985, 905, z=-8, scale=.8, so_=0, chong=0)
    s.vfx('HC-VFX-002', 960, 900, z=40)
    s.shot('WS', on=['HANA', 'DARA'], cam=PUSH, dur=3.4, do=[(0, 'HANA', 'look', (960, 900)), (0, 'DARA', 'look', (960, 900))])
    s.talk(('DARA', "Mother, it was me. I rubbed you off the map. The rice never came, the medicine never came, because of me.", dict(tone='quiet', emo='tears', wait=.4, hear='surprised', post=1.)),
           ('HANA', 'Were there other villages on your list?', dict(tone='quiet', wait=.8)),
           ('DARA', 'Sixty.', dict(tone='quiet')),
           ('HANA', 'And the two just below us?', dict(tone='quiet')),
           ('DARA', 'They are fields now.', dict(tone='quiet', emo='sad', wait=.7, post=1.4)),
           ('HANA', 'Then you kept forty people. And you lost Nan.', dict(tone='quiet', emo='tender', wait=.6)),
           ('HANA', "Don't try to subtract one from the other. I have tried all night. It doesn't come out.", dict(tone='quiet', wait=.7, hear='tears', post=1.4)),
           ('HANA', 'The first half of this string is yours. The other half is mine. Nobody made me hide from a box of sweets.', dict(tone='quiet', emo='sad', wait=.5, cam=PUSH, post=2.6)), wide=None, every=20)
    s.amb('HC-SFX-118', -4)
    s.music('HC-MUS-020', -4, t0='S5', fade_in=3.)
    return s.cut('match')


def s24():
    s = village('S24', 'One dot', 'dem', den='mot')
    s.who('DARA', DARA, 'giua-250', 1, 'stand', V['DARA'])
    s.who('LUM', LUM, 'giua+280', -1, 'stand', V['LUM'])
    s.prop('HC-PRP-114', 'giua', z=8, tay=1., tra_=0., den_=.8, chi_=1.)
    s.tell('That evening she took out the map, and a pen. Not a pencil.', 'FS', on=['DARA', 'LUM'], cam=PUSH, do=[(0, 'DARA', 'look', (940, 740)), (0, 'LUM', 'look', (940, 740)), (2.6, 'DARA', 'gesture', 'HC-MOT-031')], sfx=[('L0e', 'HC-SFX-004', 2)], post=1.2)
    s.talk(('LUM', 'Which office has to approve that?', dict(emo='smile', wait=.3)), ('DARA', 'This one.', dict(emo='smile', wait=.4, post=1.3)), wide=None, over=False)
    return s


def s25():
    s = village('S25', 'Is anybody there?', 'dem', den='mot')
    s.who('PIP', PIP, 'giua-60', 1, 'stand', V['PIP'], hold={'n': ('HC-PRP-157', dict(sang=1.))})
    s.who('HANA', HANA, 'giua+160', -1, 'stand', V['HANA'], hold={'n': ('HC-PRP-157', dict(sang=1.))})
    s.who('DARA', DARA, 'giua+370', -1, 'stand', V['DARA'])
    s.who('LUM', LUM, 'giua-330', 1, 'stand', V['LUM'], hold={'n': ('HC-PRP-157', dict(sang=1.))})
    s.crowd(VILLAGE, 4, 230, 520, 868, 900, ['HC-MOT-016', 'HC-MOT-010'], faces=1, seed=22, dim=.1, s0=.9, s1=1.)
    s.prop('HC-PRP-140', 420, 470, z=-300, depth=.6, scale=.42, t0=0, t1='S1', cao=330., nghieng=-2.)
    s.tell('The plane came over at nine, as it always did. Forty people flinched.', 'WS', on=['LUM', 'PIP', 'HANA', 'DARA'], dy=-60, sfx=[(.1, 'HC-SFX-169', -8, -.4, 7.)], do=[(1.2, k, 'look', (700, 200)) for k in ('PIP', 'HANA', 'DARA', 'LUM')] + [('L0e-1.', k, 'gesture', 'HC-MOT-048') for k in ('PIP', 'HANA', 'LUM')], post=.4)
    s.shot('MS', on=['PIP', 'HANA'], lines=[('KE', 'Nobody hid.', dict(wait=.5)), ('PIP', "It's winking. Can I wink back?", dict(tone='quiet', wait=.8)), ('HANA', 'Yes. Loudly.', dict(wait=.8))], do=[(0, 'PIP', 'look', (700, 200)), ('L1+1', 'PIP', 'look', 'HANA'), (0, 'HANA', 'look', (700, 200)), ('L1', 'HANA', 'look', 'PIP'), ('L2', 'HANA', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('MCU', on='PIP', lines=[('PIP', 'HELLO! IS ANYBODY THERE?', dict(wait=.8, tone='laugh'))], do=[(0, 'PIP', 'look', (800, 250)), ('L0', 'PIP', 'emo', 'HC-MOT-052')], post=1.)
    s.music(MAPS, -3, t0='S1', fade_in=3.)
    return s.cut('lights')


def s26():
    s = village('S26', 'About forty lights', 'dem', den='het')
    s.who('DARA', DARA, 'bo_san+20', 1, 'stand', V['DARA'])
    s.who('HANA', HANA, 'bo_san+170', -1, 'stand', V['HANA'])
    s.who('PIP', PIP, 'bo_san+290', -1, 'stand', V['PIP'], hold={'n': ('HC-PRP-157', dict(sang=1.))})
    s.prop('HC-PRP-140', 1300, 620, z=-300, depth=.6, scale=.42, cao=330., nghieng=-4.)
    s.tell(['The pilot wrote one line in his log. "Lights. About forty. And somebody shouting."', 'If you ever see a map of that country, look at the mountains. One dot is darker than all the others.', 'She pressed too hard.'], 'WS', on=['DARA', 'HANA', 'PIP'], dx=260, dy=-40, cam=CRANE_UP, wait=1., do=[(0, k, 'look', (1300, 260)) for k in ('DARA', 'HANA', 'PIP')], post=7.)
    s.d['shots'][0]['lines'][2]['wait'] = .9
    s.text('THE END', 'E-5.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Entirely fictional. AI-generated voices.', 'E-5', 'E', y=970, size=46, c='#efe2c8')
    return s


def film():
    return make('WW3-02', "The Village That Wasn't There", [f() for f in (s1, s2, s3, s4, s5, s5b, s6, s6b, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s16b, s16c, s17, s18, s19, s19b, s20, s21, s22, s23, s24, s25, s26)],
                score=[dict(id='HC-MUS-017', t0='S26', t1='S26e', gain=1, fade_in=2., fade_out=3.)],
                chapters=[('Ten heartbeats', 'S1'), ('The Map Office', 'S3'), ('Something falls from the sky', 'S6'), ('Nobody lives there', 'S7'), ('The postman writes', 'S10'), ('Which road?', 'S13'),
                          ('Eleven seconds', 'S16'), ('What the paper kept', 'S17'), ('Nobody home', 'S19'), ('What was in the box', 'S22')])


THUMB = dict(scene='S5', at=14.6, text='SHE ERASED|HER OWN|VILLAGE', side='left', zoom=1.35, dx=130, dy=60)
SEO = dict(
    title='She Erased Her Own Village From the Map to Save It',
    alt_titles=["The Village That Wasn't There | A World War 3 Story", 'Forty People Hid So Well That Nobody Could Find Them'],
    description="""World War 3 story, entirely fictional: a mapmaker is ordered to darken sixty faint dots on a map. The forty-first is the village where she was born. So she picks up the eraser.

High in the mountains, forty people learn to live without smoke, without lamps and without raising their voices. They hide from every plane. They bury whatever falls from the sky. And they become so good at not being there that not even their own daughter can find them.

The Village That Wasn't There is an animated short film about a mapmaker who presses too hard, a postman with no post, a little girl who has forgotten what a lamp looks like, and the price of a very good hiding place.

This film is pure fiction. The country, the village, the war and all the people in it are invented. No real country, army, flag or year is shown, and nothing in it is a forecast.

A quiet war story without a battlefield. Keep an eye on the numbers: the film tells you its secret long before the characters find out.

New animated war and history stories on this channel. Subscribe if you like stories about ordinary people in very strange times.""",
    keywords=['world war 3 story', 'ww3 animation', 'fictional war story', 'animated short film', 'stickman animation', 'village hidden from war', 'plot twist story', 'emotional short film', 'stick figure film', 'mapmaker story', 'war story animation',
              'sad animated story', 'story with a twist', 'world war 3 fiction'],
    hashtags=['#WW3Fiction', '#AnimatedShortFilm', '#Stickman', '#PlotTwist'],
    playlist='Stickman Historical Cinema: World War III (Fiction)',
    pinned_comment='When did you work out what the village did not know? Tell me the scene, or the number that gave it away.')
