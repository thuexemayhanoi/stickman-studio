"""Whose Hand Is This? English film from historical/films/WW2-04.film.txt. Told backwards; the audience sees the pencil circle three times before it learns what a circle means."""
import math
import re

from ...assets.prp.batch_04 import _dau_tay, thang
from ...core import registry
from ...core.registry import asset
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

SET = dict(KENJI=(148, '3'), SATO=(137, '2'), SATOY=(149, '10'), FUMI=(139, '1'), FMUM=(139, '2'), CHIYO3=(139, '0'))
CHR = {k: f'HC-CHR-{n:03d}' for k, n in dict(CHIYO=117, CHIYOG=116, OKADA=5, HELEN=102, HELENK=118, HMUM=12, **{k: v[0] for k, v in SET.items()}).items()}
V = dict(CHIYO='EN-27', CHIYOG='EN-33', KENJI='EN-04', SATO='EN-26', SATOY='EN-32', FUMI='EN-24', FMUM='EN-22', OKADA='EN-06', HELEN='EN-25', HELENK='EN-28', HMUM='EN-18')
SAY = {'Chiyo': 'Cheeyo', 'Fumi': 'Foomee', 'Sato': 'Sahtoe', 'Kenji': 'Kenjee'}
GIRL, HAND, CRANES, BED = 'HC-CHR-116', 'HC-PRP-092', 'HC-PRP-093', 'HC-PRP-012'
FIT, RUB = 'HC-MOT-109', 'HC-MOT-110'
RUBBING, WIND, PAPER, CLOCK, PENCIL, RAIN, BIRDS, FIRE, STEPS, STONE, CICADA, INSECT, COUGH, STOVE, WATER, MURMUR, GRASS, KNIFE = (
    'HC-SFX-088', *(f'HC-SFX-{n:03d}' for n in (2, 5, 20, 145, 105, 112, 131, 38, 39, 108, 21, 157, 128, 147, 31, 118, 6)))
SONG, LOW, BED_, SAD, WARM, LIGHT, TIME, END = 'HC-MUS-047', 'HC-MUS-067', 'HC-MUS-066', 'HC-MUS-069', 'HC-MUS-020', 'HC-MUS-068', 'HC-MUS-079', 'HC-MUS-070'


@asset('HC-PRP-971', 'Print of a left hand, no paper', era='WW2', basis='the print of HC-PRP-092 by itself, for the big wet sheet')
def print_only(g, c='#7a5a30', a=.55, giay='#efe4c8'):
    _dau_tay(g, 1., c, a, giay)


@asset('HC-PRP-972', 'The other half of the sheet: no hand, a small pencil circle in the corner', era='WW2', basis='HC-PRP-092 without the print; a circle is the mark for a correct answer in Japanese schools', w=130, h=160, held=True)
def other_half(g, held=True, gio=.3, vong=1., dau=0.):
    """vong: 0..1, how much of the circle has been drawn."""
    registry.get(HAND).fn(g, held=held, gio=gio, dau=dau)
    pts = [(28 + 15 * math.cos(a / 24 * 6.4 - 1.4), -30 + 14 * math.sin(a / 24 * 6.4 - 1.4)) for a in range(int(24 * vong) + 1)]
    with thang(g, 9 if held else 0, held):
        if held:
            g.c.translate(62, 44)
        if len(pts) > 1:
            g.curve(pts, 3.6, '#2c2620', .9)


class S(Sc):
    """Some of the people are one figure of a set: the first shot of every scene picks the right one."""
    def shot(self, *a, do=(), **k):
        if k.get('on') == 'FUMI' and a[0] == 'CU':                    # she is shorter than the figure the framing expects
            k['dy'] = k.get('dy') or 130
        if not getattr(self, 'picked', False):
            self.picked = True
            do = [*((-1, q, 'set', {'kieu': SET[q][1]}, dict(fade=.01)) for q in self.d['cast'] if q in SET), *do]
        return super().shot(*a, do=do, **k)

    def put(self, key, x, face=1, base='stand', **k):
        if key == 'FUMI':
            k.setdefault('scale', 1.2)
        return self.who(key, CHR[key], x, face, base, V.get(key), **k)


def house(id, title, look, mua='thu', gio='dem', door=True):
    return S(id, title, 'HC-BG-093', look, 'yard', bg_opts=dict(mua=mua, gio=gio, mo_cua=door))


def hall(id, title, look='ww1_nha_may', **o):
    return S(id, title, 'HC-BG-091', look, 'hall', bg_opts=o)


def kitchen(id, title, look):
    return S(id, title, 'HC-BG-031', look, 'room', bg_opts=dict(hoc=False, den=True))


def meadow(id, title, look, **o):
    return S(id, title, 'HC-BG-092', look, 'outdoor', bg_opts=o)


def yard(id, title, look):
    return S(id, title, 'HC-BG-015', look, 'yard', bg_opts=dict(gau=True))


def store(id, title):
    return S(id, title, 'HC-BG-041', 'ww1_lan_dem', 'store', bg_opts=dict(troi='dem', bong=0)).prop('HC-PRP-001', 620, z=-8, den=True, chong=5)


def upsnow(s, n=190):
    """The film runs backwards, so the snow goes up."""
    return s.vfx('HC-VFX-003', 0, 0, n=n, speed=-.8, wind=.1)


def s1():
    s = house('S1', 'A parcel from America', 'ww1_lan_dem')
    s.put('KENJI', 860, 1, hold={'n': (HAND, dict(gio=.2))})
    s.put('CHIYO', 1190, -1)
    s.tell('In the autumn of 1987, a parcel came from America to a small house in Japan. There was one thing in it. An old piece of paper, with a hand on it.', 'WS', at=(1010, 640, 1.45), cam=PUSH)
    s.tell('And a question. Whose hand is this?', 'AT', at=(940, 715, 4.6), post=.8)
    s.tell(['The woman it was sent to looked at it for a long time. Then she said it was not hers.', 'That was true. It was just a very small part of the truth.'], 'CU', on='CHIYO', do=[(0, 'CHIYO', 'look', (980, 700)), (3., 'CHIYO', 'emo', 'HC-MOT-053')], post=.8)
    s.shot('WS', at=(1010, 600, 1.2), dur=4.4)
    s.card('WHOSE HAND IS THIS?', 'A story of the Second World War, told backwards', 'S3+.2', 'E-.2')
    s.amb(INSECT, -5).amb(CLOCK, -9)
    s.music(SONG, -3, fade_in=1.5)
    return s


def s2():
    s = house('S2', 'Not mine', 'ww1_lan_dem')
    s.put('KENJI', 860, 1, hold={'n': (HAND, dict(gio=.2))})
    s.put('CHIYO', 1190, -1)
    s.talk(('KENJI', 'So whose is it, Grandma?', dict(emo='smile')),
           ('CHIYO', 'Not mine.', dict(emo='firm')),
           ('KENJI', 'You have said that four times.', dict(emo='doubt')),
           ('CHIYO', 'The other times I was telling you. This time I was telling the paper.', dict(emo='firm')),
           ('KENJI', 'Look. The little finger is bent.', dict(emo='worried', do=[(0, 'CHIYO', 'look', (980, 700))])),
           ('CHIYO', 'I can see that. I have eyes.', dict(emo='sad', tone='quiet', post=1.2)))
    s.tell(['This is nearly the last day of the story. If you want to know whose hand it is, you have to go the other way.', 'So hold on to something.'], 'WS', at=(1010, 600, 1.3), cam=PULL, post=.7)
    s.amb(INSECT, -5).amb(CLOCK, -9)
    return s.cut('rewind')


def s3():
    s = S('S3', 'One short', 'HC-BG-079', 'cq_som_mai', 'hall', bg_opts=dict(ghe_=False))
    s.put('CHIYO', 1230, -1)
    s.put('SATO', 900, 1, hold={'n': (CRANES, dict(chi='hac'))})
    s.prop(CRANES, 620, z=-12, scale=1.25)
    s.crowd(['HC-CHR-117', 'HC-CHR-095', 'HC-CHR-128'], 5, 1420, 1840, 850, 890, ['HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=4, emo=['HC-MOT-052'], dim=.15)
    s.place('One week earlier')
    s.tell(['That year, a group of Japanese women folded a thousand paper cranes and posted them to America. That part really happened.',
            'They had been schoolgirls together in the war. There were six families over there that they wanted to say something to.'], 'WS', at=(1010, 610, 1.25), cam=SLIDE)
    s.talk(('SATO', 'You could fold one, Chiyo. We are one short.', dict(emo='smile')),
           ('CHIYO', 'I make it nine hundred and ninety-nine. That is a good number.', dict(emo='calm')),
           ('SATO', 'They need a thousand.', dict(emo='doubt')),
           ('CHIYO', "They didn't ask for any.", dict(emo='firm')),
           ('SATO', 'You have counted them every day for a week, and you have not touched one of them.', dict(emo='tender')),
           ('CHIYO', 'Somebody has to count.', dict(emo='fading_smile', post=1.)), wide=None)
    s.amb(MURMUR, -8).amb(PAPER, -4, 'S0+2', 'S0+5')
    s.music(WARM, -5, fade_in=1.5)
    return s.cut('rewind')


def s4():
    s = house('S4', 'Translated kindly', 'cq_dem_vay')
    s.put('KENJI', 850, 1, 'phone')
    s.put('CHIYO', 1190, -1)
    s.place('Two weeks earlier')
    s.tell(['Kenji rang the lady in America. His grandmother refused to talk to a machine, so he translated.', 'He was a kind boy. He translated kindly, and that is not the same as translating well.'], 'WS', at=(1010, 640, 1.5), cam=PUSH)
    far = dict(space='phone')
    s.shot('MCU', on='KENJI', lines=[('HELEN', 'Ask her if I have upset her.', dict(wait=.3, **far)), ('KENJI', 'She asks if you are well.', dict(wait=.5))], do=[('L0e', 'KENJI', 'emo', 'HC-MOT-056'), ('L1', 'KENJI', 'look', 'CHIYO')])
    s.shot('CU', on='CHIYO', over='KENJI', lines=[('CHIYO', 'Ask her if anybody died because of that paper.', dict(wait=.4))], do=[(0, 'CHIYO', 'look', 'KENJI'), ('L0', 'CHIYO', 'emo', 'HC-MOT-063')], post=.7)
    s.shot('CU', on='KENJI', lines=[('KENJI', 'My grandmother asks if the paper is in good condition.', dict(wait=.7)), ('HELEN', 'The paper is fine. I sent her the half with the hand. I kept the half with the name on it.', dict(wait=.4, **far))],
           do=[(0, 'KENJI', 'emo', 'HC-MOT-057'), ('L0', 'KENJI', 'look', (400, 600)), ('L1+3', 'KENJI', 'emo', 'HC-MOT-059')], post=.5)
    s.talk(('CHIYO', 'What does she say?', dict(emo='worried')),
           ('KENJI', 'She says she kept half of it.', dict(emo='worried', wait=.6)),
           ('CHIYO', 'Good. She can keep both.', dict(emo='firm', post=.5)), wide=None)
    s.tell('A name. He had heard it perfectly well. He thought it could wait for a better day.', 'CU', on='KENJI', do=[(0, 'KENJI', 'look', None), (1., 'KENJI', 'emo', 'HC-MOT-056')], post=.7)
    s.amb(INSECT, -4)
    s.music(LIGHT, -6, t1='S4', fade_in=1.)
    return s


def s5():
    s = kitchen('S5', 'Olive', 'cq_som_mai')
    s.put('HELEN', 960, 1, hold={'n': 'HC-PRP-972'})
    s.place('Montana, the same moment')
    s.tell(['In Montana it was breakfast time.', 'Helen took her half off the kitchen wall. There was no hand on this one. Only a mark in the corner, in pencil.'], 'WS', at=(1000, 610, 1.3), cam=PUSH)
    s.shot('AT', at=(1050, 676, 3.6), dur=2.8)
    s.shot('CU', on='HELEN', lines=[('HELEN', 'Well, Olive. I think they are being polite to me.', dict(wait=.4))], do=[(0, 'HELEN', 'look', (1120, 680)), ('L0', 'HELEN', 'emo', 'HC-MOT-053')], post=1.)
    s.amb(CLOCK, -5).amb(BIRDS, -7)
    return s.cut('rewind')


def s6():
    s = house('S6', 'Wet hands', 'med_lang_chieu', gio='chieu')
    s.put('KENJI', 850, 1, hold={'n': (HAND, dict(gio=.1))})
    s.put('CHIYO', 1200, -1)
    s.place('Four weeks earlier')
    s.talk(('KENJI', 'It is from a lady called Helen. She has had it since she was a child. She wants to know if anybody here knows whose hand it is.', dict(emo='smile')),
           ('CHIYO', 'It is old paper. Put it away.', dict(emo='calm')),
           ('KENJI', "Don't you want to hold it?", dict(emo='doubt')),
           ('CHIYO', 'My hands are wet.', dict(emo='firm', post=.8)))
    s.tell(['Her hands were not wet. They were in her pockets.', 'They were nearly always in her pockets. He had known her for twenty years, and had never thought to ask.'], 'MS', on='CHIYO', cam=PUSH, do=[(0, 'CHIYO', 'emo', 'HC-MOT-056'), (2.4, 'KENJI', 'look', (1200, 760))], post=.9)
    s.amb(BIRDS, -4).amb(KNIFE, -3, 0., 2.)
    s.music(SONG, -6, t0='S4', fade_in=1.5)
    return s.cut('rewind')


def s7():
    s = house('S7', 'One sentence', 'cq_dem_vay', mua='dong', door=True)
    s.put('CHIYO3', 960, 1, hold={'n': 'HC-PRP-112'})
    s.prop('HC-PRP-001', 1200, z=-4, den=True, chong=2)
    s.place('1957')
    s.tell(['In 1957, she found out from a newspaper what the paper had been for.', 'It was for balloons. More than nine thousand of them, sent up into the wind, to drift all the way across the ocean. And they were carrying bombs.'], 'WS', at=(1050, 650, 1.5), cam=PUSH)
    s.tell('In the spring of 1945, some people on a picnic in Oregon had found one in the woods. Six of them died. Five were children.', 'CU', on='CHIYO3', wait=.5, do=[(0, 'CHIYO3', 'look', (1050, 720)), (1.5, 'CHIYO3', 'emo', 'HC-MOT-057'), (6., 'CHIYO3', 'emo', 'HC-MOT-055')], post=1.5)
    s.shot('AT', at=(1200, 720, 2.6), lines=[('KE', 'She sat down to write a letter. She got as far as one sentence.', dict(wait=.5)), ('KE', 'We were not told what it was for.', dict(wait=.8))], sfx=[(1.6, PENCIL, 2)], post=.6)
    s.tell('That was true. There was a second sentence, and that one she knew by heart. She put the letter in the stove.', 'MCU', on='CHIYO3', do=[(0, 'CHIYO3', 'drop'), (0, 'CHIYO3', 'emo', 'HC-MOT-054'), (4., 'CHIYO3', 'gesture', 'HC-MOT-041')], post=1.)
    s.amb(CLOCK, -3).amb(WIND, -9)
    s.music(LOW, -5, fade_in=1.5)
    return s.cut('rewind')


def s8():
    s = kitchen('S8', 'It fits', 'med_lang_chieu')
    s.put('HELENK', 900, 1, scale=1.18, hold={'n': (HAND, dict(gio=.2))})
    s.put('HMUM', 1220, -1)
    s.prop('HC-PRP-972', 420, 560, z=-20, scale=.9, held=False, gio=0.)
    s.place('Montana, 1950')
    s.talk(('HELENK', 'Look, Mom. It fits me.', dict(emo='smile', do=[(.2, 'HELENK', 'gesture', FIT)])),
           ('HMUM', "Put it down, honey. We don't know whose it is.", dict(emo='worried')),
           ('HELENK', "It's Olive's.", dict(emo='calm')),
           ('HMUM', 'Who is Olive?', dict(emo='doubt')),
           ('HELENK', 'Her name starts with O. She wrote it in the corner, see?', dict(emo='smile')),
           ('HMUM', 'Maybe it is a zero.', dict(emo='smile')),
           ('HELENK', 'Nobody is called Zero, Mom.', dict(emo='firm', post=.7)))
    s.shot('AT', at=(420, 500, 3.2), dur=2.2)
    s.tell(['That year, the hand on the paper was exactly the same size as hers.', 'The next year, it was smaller. Helen went on growing. The hand stayed sixteen.'], 'CU', on='HELENK', do=[(0, 'HELENK', 'look', (1010, 720)), (3.5, 'HELENK', 'emo', 'HC-MOT-053')], post=1.1)
    s.amb(BIRDS, -5).amb(CLOCK, -8)
    s.music(WARM, -4, fade_in=1.)
    return s.cut('rewind')


def s9():
    s = house('S9', 'The careful one', 'cq_som_mai', mua='dong', gio='sang', door=False)
    s.put('CHIYOG', 860, 1)
    s.put('FMUM', 1180, -1)
    s.place('1946')
    s.talk(('FMUM', 'Fumi talked about you all the time. She said you were the most careful girl in the whole factory.', dict(emo='tender')),
           ('CHIYOG', "Yes, ma'am. I am very careful.", dict(emo='sad', wait=.6)),
           ('FMUM', 'I am so glad that she had one careful friend.', dict(emo='HC-MOT-238', post=1.2)))
    s.tell(["Fumi's sandals were still on the step. Nobody had moved them for a year.", 'Chiyo had come to tell her mother something. She looked down at her hands instead.', 'And then she put them in her pockets. That was the first time.'], 'MCU', on='CHIYOG', cam=PUSH,
           do=[(0, 'CHIYOG', 'look', (740, 860)), (4.5, 'CHIYOG', 'look', (880, 800)), (8., 'CHIYOG', 'emo', 'HC-MOT-055')], post=1.4)
    s.amb(WIND, -7).amb('HC-SFX-041', -6)
    s.music(SAD, -4, t0='S2', fade_in=2.)
    return s.cut('rewind')


def s10():
    s = S('S10', 'Burning the paperwork', 'HC-BG-042', 'med_lang_chieu', 'yard', bg_opts=dict(troi='tanh', kho=False))
    s.vfx('HC-VFX-076', 1240, 900, z=4, lua=1.1, s=1.3)
    s.vfx('HC-VFX-007', 1240, 860, z=5, h=420)
    s.put('CHIYOG', 1010, 1)
    s.put('OKADA', 1530, -1)
    s.place('August 1945')
    s.tell('The war had just ended, and all over Japan people were burning their paperwork. The school was burning everything that had ever happened in the gymnasium.', 'WS', at=(1240, 610, 1.25), cam=SLIDE)
    s.talk(('OKADA', 'What are you looking for?', dict(emo='tired')),
           ('CHIYOG', 'A sheet of paper, Mr Okada. I gave it to you in January.', dict(emo='worried')),
           ('OKADA', 'It is not here.', dict(emo='calm')),
           ('CHIYOG', 'Then it has already been burned.', dict(emo='sad', wait=.5, post=.9)), wide=None, over=False)
    s.tell('He looked at her. He very nearly said something. He took off his glasses, and cleaned them, and put them on again.', 'CU', on='OKADA', do=[(0, 'OKADA', 'look', 'CHIYOG'), (2.6, 'OKADA', 'emo', 'HC-MOT-062'), (4., 'OKADA', 'look', (1400, 800))], post=.4)
    s.shot('MCU', on='OKADA', lines=[('OKADA', 'Go home, Chiyo.', dict(tone='quiet', wait=.4))], do=[('L0', 'OKADA', 'emo', 'HC-MOT-060')], post=1.)
    s.amb(FIRE, -1).amb(CICADA, -5)
    s.music(LOW, -6, fade_in=1.5, t1='S5')
    return s.cut('rewind')


def s11():
    s = meadow('S11', 'It waved first', 'cq_som_mai', gio='sang')
    s.put('HELENK', 830, 1)
    s.put('HMUM', 300, 1)
    s.prop(HAND, 1190, 700, z=-4, scale=1.7, held=False, gio=1.)
    s.place('Montana, spring 1945')
    s.tell(['And that same spring, on the other side of the ocean, something came down out of the sky onto a fence.', 'It was only paper. There was nothing else with it. This one never hurt anybody.'], 'WS', at=(960, 600, 1.12), cam=CRANE_DOWN, sfx=[(1., PAPER, 2)])
    s.shot('MCU', on='HELENK', lines=[('HELENK', 'Mom! It is waving at me!', dict(wait=.3))], do=[(0, 'HELENK', 'look', (1190, 600)), ('L0', 'HELENK', 'emo', 'HC-MOT-059')])
    s.shot('AT', at=(1190, 600, 2.7), dur=2.2)
    s.shot('MCU', on='HMUM', lines=[('HMUM', 'Helen! Stand still! Do not touch that!', dict(wait=.2))], do=[(0, 'HMUM', 'look', 'HELENK'), (0, 'HMUM', 'emo', 'HC-MOT-057'), ('L0', 'HMUM', 'move', 560, dict(dur=1.6, gait='HC-MOT-021'))], post=.3)
    s.shot('CU', on='HELENK', lines=[('HELENK', 'But it said hello first.', dict(wait=.4))], do=[(0, 'HELENK', 'look', (1190, 600)), ('L0', 'HELENK', 'emo', 'HC-MOT-052'), ('L0e', 'HELENK', 'gesture', 'HC-MOT-199')], post=1.4)
    s.amb(GRASS, -2).amb(BIRDS, -5)
    s.music(SONG, -4, t0='S2', fade_in=1.)
    return s.cut('rewind')


def s12():
    s = hall('S12', 'The gap', 'ww1_nha_may')
    s.crowd([GIRL], 5, 90, 640, 852, 885, [RUB], faces=1, seed=3, dim=.15, s0=.9)
    s.crowd([GIRL], 4, 1330, 1880, 852, 885, [RUB], faces=-1, seed=6, dim=.15, s0=.9)
    s.put('CHIYOG', 760, 1, RUB)
    s.put('SATOY', 1220, -1, RUB)
    s.put('OKADA', 1500, -1, y=846, z=-20, scale=.92)
    s.place('Japan, March 1945')
    s.tell(['The other end of the wind. A school gymnasium with boards over the windows. The girls glued paper here, twelve hours a day.', 'Nobody had told them what it was for. It was forbidden to ask.'], 'WS', at=(980, 620, 1.18), cam=PUSH)
    s.tell('In one of the rows there was a gap. It was as wide as one girl.', 'AT', at=(990, 780, 2.), post=.8)
    s.talk(('SATOY', 'Move up. He will shout at us.', dict(emo='afraid', tone='quiet')),
           ('CHIYOG', "He isn't shouting.", dict(emo='sad', tone='quiet', post=.5)), wide=None, over=False)
    s.tell('He was not. He was standing by the wall, and he was looking at the gap as well.', 'MCU', on='OKADA', do=[(0, 'OKADA', 'look', (990, 860)), (0, 'OKADA', 'emo', 'HC-MOT-054')], post=1.1)
    s.amb(RUBBING, 0)
    s.music(SAD, -6, t0='S1', fade_in=1.5)
    return s.cut('rewind')


def s13():
    s = S('S13', 'A cold', 'HC-BG-051', 'cq_dem_vay', 'yard', bg_opts=dict(lua=0, trang_=False))
    upsnow(s)
    s.put('CHIYOG', 880, 1)
    s.put('SATOY', 1130, 1)
    s.put('OKADA', 1450, -1)
    s.crowd([GIRL], 8, 200, 800, 850, 892, ['HC-MOT-002', 'HC-MOT-003'], faces=1, seed=11, emo=['HC-MOT-054'], dim=.18, s0=.9)
    s.place('February 1945')
    s.tell('In February the whole class went to the temple. Mr Okada told them what to say.', 'WS', at=(1010, 620, 1.22), cam=SLIDE)
    s.talk(('OKADA', 'If anybody asks you, it was a cold.', dict(emo='tired', to='SATOY')),
           ('SATOY', 'She had been coughing since the day she was punished, sir.', dict(emo='angry', to='OKADA')),
           ('OKADA', 'It was a cold.', dict(emo='sad', to='SATOY', tone='quiet', post=.6)),
           ('SATOY', 'So who told on her?', dict(emo='angry', to='CHIYOG', wait=.6, post=.8)), wide=None, over=False)
    s.tell('Twenty girls shook their heads. Chiyo shook hers a little late.', 'CU', on='CHIYOG', do=[(0, 'CHIYOG', 'look', (1300, 700)), (3.2, 'CHIYOG', 'gesture', 'HC-MOT-037'), (0, 'CHIYOG', 'emo', 'HC-MOT-057')], post=1.3)
    s.amb(WIND, -4).amb('HC-SFX-017', -5)
    s.music(LOW, -4, t0='S1', fade_in=1.5)
    return s.cut('snow')


def s14():
    s = S('S14', 'Let her worry', 'HC-BG-096', 'ww1_van_phong', 'room', bg_opts=dict(ghe_trong=0, lua=False))
    s.prop(BED, 1010, 900, z=-6, scale=1.1, giay=None)
    s.put('FUMI', 980, -1, 'sit_table', y=850, z=2)
    s.prop('HC-PRP-006', 690, z=-5)
    s.put('CHIYOG', 690, 1, 'sit_table')
    s.place('Three days before that')
    s.tell('Fumi. Sixteen. The only girl who had lost her headband on the first morning. She said it was better off without her.', 'WS', at=(860, 640, 1.4), cam=PUSH, sfx=[(4.5, COUGH, -6)])
    s.talk(('FUMI', 'I would love to know how far it has got.', dict(emo='smile')),
           ('CHIYOG', 'What?', dict(emo='worried')),
           ('FUMI', 'My paper.', dict(emo='smile')),
           ('CHIYOG', 'Fumi, they burned it.', dict(emo='sad')),
           ('FUMI', "You don't know that. I wonder who told on me.", dict(emo='doubt')),
           ('CHIYOG', 'Yes.', dict(emo='afraid', tone='quiet', wait=.9, frame='CU', post=.9)), wide=None)
    s.shot('CU', on='FUMI', lines=[('FUMI', 'She was probably scared. I was scared too.', dict(wait=.4)), ('FUMI', "Don't tell her I'm not cross, though. Let her worry for a bit.", dict(wait=.7))], do=[(0, 'FUMI', 'look', 'CHIYOG'), ('L0', 'FUMI', 'emo', 'HC-MOT-062'), ('L1', 'FUMI', 'emo', 'HC-MOT-052')], post=.8)
    s.shot('CU', on='CHIYOG', lines=[('CHIYOG', 'All right.', dict(tone='quiet', wait=.8))], do=[(0, 'CHIYOG', 'look', 'FUMI'), ('L0', 'CHIYOG', 'emo', 'HC-MOT-055')], post=1.)
    s.tell('Did she know who she was talking to? Chiyo has been working on that question for forty-two years.', 'MS', on=['CHIYOG', 'FUMI'], cam=PULL, post=1.2)
    s.amb(WIND, -8)
    s.music(SONG, -5, t0='S5', fade_in=2.)
    return s.cut('rewind')


def s15():
    s = store('S15', 'Orders')
    s.put('OKADA', 880, 1, hold={'n': (HAND, dict(gio=.1, soi=.5))})
    s.place('January 1945, late at night')
    s.tell(['This is Mr Okada, alone in the store, with a sheet of paper that has a hand on it.', 'A sheet with a mark on it was spoiled. His orders were to burn it.'], 'WS', at=(880, 620, 1.35), cam=PUSH)
    s.shot('CU', on='OKADA', lines=[('OKADA', 'My daughter has a little finger like that.', dict(tone='quiet', wait=.9))], do=[(0, 'OKADA', 'look', (1000, 690)), ('L0', 'OKADA', 'emo', 'HC-MOT-062')], post=1.2)
    s.tell('He stood there until the lamp was nearly out. We will leave him there for now.', 'MS', on='OKADA', post=1.)
    s.amb('HC-SFX-141', -2).amb(WIND, -8)
    s.music(LOW, -6, fade_in=1.5)
    return s.cut('rewind')


def s16():
    s = yard('S16', 'One afternoon', 'cq_dem_vay')
    upsnow(s, 260)
    s.put('FUMI', 700, -1)
    s.put('CHIYOG', 1290, -1)
    s.put('SATOY', 1520, -1)
    s.crowd([GIRL], 4, 1600, 1900, 860, 892, ['HC-MOT-003', 'HC-MOT-010'], faces=-1, seed=2, emo=['HC-MOT-056'], dim=.2)
    s.place('That afternoon')
    s.tell('The punishment was to wash the drying frames, outside, on her own, until it got dark. It was four degrees below zero.', 'WS', at=(1090, 610, 1.18), cam=PUSH, do=[(0, 'FUMI', 'gesture', 'HC-MOT-167'), (5., 'FUMI', 'gesture', 'HC-MOT-167')], sfx=[(1., WATER, 0), (5., WATER, -1)])
    s.shot('MCU', on='FUMI', lines=[('FUMI', "I can't feel my hands any more! It's wonderful!", dict(tone='laugh', wait=.3))], do=[(0, 'FUMI', 'face', 1), ('L0', 'FUMI', 'emo', 'HC-MOT-052'), ('L0', 'FUMI', 'gesture', 'HC-MOT-199')], post=.6)
    s.talk(('SATOY', 'Somebody should ask him to let her come in.', dict(emo='angry', to='CHIYOG')),
           ('CHIYOG', 'It is only one afternoon.', dict(emo='worried', to='SATOY')),
           ('SATOY', 'I hope whoever told is watching.', dict(emo='angry', to='CHIYOG', post=.5)), wide=None)
    s.tell('She was. She watched longer than anyone.', 'CU', on='CHIYOG', do=[(0, 'CHIYOG', 'look', 'FUMI'), (0, 'CHIYOG', 'emo', 'HC-MOT-054')], post=1.3)
    s.amb(WIND, -1)
    s.music(SAD, -5, t0='S3', fade_in=1.5)
    return s.cut('rewind')


def s17():
    s = S('S17', 'A name', 'HC-BG-114', 'ww1_ben_cang', 'office', bg_opts=dict(mua=False, nuoc=False, gio='rang', kim=(7, 50)))
    s.put('OKADA', 640, 1, hold={'n': (HAND, dict(gio=.1))})
    s.put('CHIYOG', 980, -1)
    s.place('That morning')
    s.tell('Ten to eight that morning. There was a third person in the office, in the corner, from the military police. He did not say anything. His boots did it for him.', 'WS', at=(860, 580, 1.22), cam=PUSH, do=[(5., 'CHIYOG', 'look', (1800, 600))], sfx=[(4.6, STEPS, 2), (7.4, STEPS, 1)])
    s.talk(('OKADA', 'You found this. So you know whose hand it is.', dict(emo='tired')),
           ('CHIYOG', 'No, sir.', dict(emo='afraid', do=[(.2, 'CHIYOG', 'look', (1800, 600))])),
           ('OKADA', 'If nobody knows, the whole row will be punished. Do you understand me?', dict(emo='worried', post=.4)), wide='MS', over=False)
    s.shot('CU', on='CHIYOG', dur=2.6, do=[(0, 'CHIYOG', 'look', (1800, 600)), (0, 'CHIYOG', 'emo', 'HC-MOT-057'), (1.6, 'CHIYOG', 'look', (900, 840))], sfx=[(1., STEPS, 3)])
    s.shot('ECU', on='CHIYOG', lines=[('CHIYOG', 'Fumi, sir.', dict(tone='quiet', wait=.4))], do=[(0, 'CHIYOG', 'emo', 'HC-MOT-055')], post=2.)
    s.amb(CLOCK, 0)
    s.music(LOW, -5, t1='S5', fade_in=1.)
    return s.cut('rewind')


def s18():
    s = S('S18', 'The corridor', 'HC-BG-115', 'ww1_ben_cang', 'hall', bg_opts=dict(mua=False, o_=False, cua='he'))
    s.put('CHIYOG', 1330, 1, hold={'n': (HAND, dict(gio=.2))})
    s.place('Ten minutes before that')
    s.tell(['She carried it down the corridor herself. Nobody made her.', 'If you run it backwards, she is walking away from that door. She has been running it backwards all her life.'], 'WS', at=(1010, 600, 1.2), do=[(.6, 'CHIYOG', 'move', 640, dict(dur=10., gait='HC-MOT-018')), (.6, 'CHIYOG', 'face', 1)], sfx=[(1., STONE, 0)])
    s.shot('CU', on='CHIYOG', lines=[('CHIYOG', 'If they find it themselves, all of us will be in trouble.', dict(tone='quiet', wait=.3)), ('CHIYOG', 'I was only being careful.', dict(tone='quiet', wait=.8))], do=[(0, 'CHIYOG', 'emo', 'HC-MOT-057'), ('L1', 'CHIYOG', 'emo', 'HC-MOT-054')], post=1.2)
    s.amb('HC-SFX-179', -4).amb('HC-SFX-060', -4)
    return s.cut('rewind')


def s19():
    s = hall('S19', 'You idiot', 'ww1_lan_dem', gio='dem')
    s.put('CHIYOG', 900, 1, hold={'n': (HAND, dict(gio=.1))})
    s.prop('HC-PRP-157', 1130, z=-4)
    s.place('December 1944')
    s.tell('It was her job to check the dry sheets at night. She turned one over.', 'WS', at=(960, 620, 1.3), cam=PUSH, sfx=[(2.4, PAPER, 2)])
    s.shot('AT', at=(1020, 690, 3.4), dur=2.2)
    s.shot('CU', on='CHIYOG', lines=[('CHIYOG', 'Oh, Fumi. You idiot.', dict(tone='laugh', wait=.3))], do=[(0, 'CHIYOG', 'look', (1010, 690)), (0, 'CHIYOG', 'emo', 'HC-MOT-059'), ('L0', 'CHIYOG', 'emo', 'HC-MOT-052')], post=.6)
    s.tell(['Her own hand was a little bit bigger. She stood there in the lamplight, and laughed out loud.', 'Then there were boots in the corridor, and she stopped.'], 'MCU', on='CHIYOG', do=[(.4, 'CHIYOG', 'gesture', FIT), (5.6, 'CHIYOG', 'emo', 'HC-MOT-057'), (5.8, 'CHIYOG', 'look', (1900, 600))], sfx=[(5.4, STEPS, 3)], post=1.2)
    s.amb('HC-SFX-141', -3)
    s.music(SONG, -5, t1='S3+5', fade_in=1.5, fade_out=.4)
    return s.cut('rewind')


def s20():
    s = S('S20', 'What is it for', 'HC-BG-096', 'cq_dem_vay', 'room', bg_opts=dict(gio='toi', ghe_trong=0, lua=False))
    s.put('CHIYOG', 700, 1, 'sit_floor')
    s.put('FUMI', 960, 1, 'sit_floor')
    s.put('SATOY', 1240, -1, 'sit_floor')
    s.prop('HC-PRP-157', 1100, z=6)
    s.crowd([GIRL], 5, 1370, 1860, 870, 900, ['HC-MOT-009', 'HC-MOT-137'], faces=-1, seed=5, dim=.25, s0=.95)
    s.tell('At night, under the blankets, they did what they had been told not to do. They guessed.', 'WS', at=(980, 660, 1.35), cam=PUSH)
    s.talk(('SATOY', 'It is a tent. For soldiers.', dict(emo='firm', tone='quiet', to='FUMI')),
           ('FUMI', 'It is a lantern. The biggest lantern in the world.', dict(emo='smile', to='SATOY')),
           ('FUMI', 'They will let it go, and everybody will look up at the same time. And then nobody will want to have a war any more.', dict(emo='HC-MOT-240', to='CHIYOG', post=.5)),
           ('CHIYOG', "Don't guess.", dict(emo='worried', to='FUMI')),
           ('FUMI', 'Why not?', dict(emo='smile', to='CHIYOG')),
           ('CHIYOG', "Because if you are wrong, it doesn't matter. And if you are right, it does.", dict(emo='afraid', to='FUMI', tone='quiet', post=1.1)), wide=None, group=['CHIYOG', 'FUMI', 'SATOY'])
    s.amb(WIND, -8).amb('HC-SFX-058', -6, 0., 3.)
    s.music(WARM, -5, fade_in=1.5)
    return s.cut('rewind')


def s21():
    s = hall('S21', 'Pine bark', 'ww1_nha_may')
    s.crowd([GIRL], 5, 80, 560, 855, 885, [RUB], faces=1, seed=9, dim=.15, s0=.9)
    s.put('CHIYOG', 780, 1)
    s.put('FUMI', 1060, -1)
    s.put('OKADA', 1500, -1, hold={'n': ('HC-PRP-972', dict(gio=.1))})
    s.place('November 1944')
    s.tell('All day long they rubbed the paper flat with their bare hands. By November everybody had cracks in them.', 'WS', at=(1010, 620, 1.2), cam=SLIDE)
    s.talk(('FUMI', 'Chiyo wins! Your hands look like a pine tree!', dict(emo='smile', tone='laugh')),
           ('CHIYOG', 'How are yours still so nice?', dict(emo='smile')),
           ('FUMI', 'I have a secret. I think about something else.', dict(emo='HC-MOT-240', post=.6)), wide='MS')
    s.tell(['Mr Okada had taught mathematics. Now he checked paper.', 'He did it the way he had always marked homework. A cross on the bad ones.', 'And on the good ones, in pencil, the same thing that he used to put next to a right answer.'], 'MCU', on='OKADA',
           do=[(0, 'OKADA', 'look', (1390, 700)), (3., 'OKADA', 'gesture', 'HC-MOT-031')], sfx=[(9., PENCIL, 0)], post=1.)
    s.amb(RUBBING, -1)
    s.music(LIGHT, -6, t1='S4', fade_in=1.)
    return s.cut('rewind')


def s22():
    s = hall('S22', 'Tell the paper', 'cq_som_mai', bit=False)
    s.put('OKADA', 1330, -1)
    s.put('FUMI', 930, 1)
    s.put('CHIYOG', 680, 1)
    s.crowd([GIRL], 6, 90, 600, 852, 890, ['HC-MOT-002', 'HC-MOT-016'], faces=1, seed=12, dim=.15, s0=.9)
    s.place('October 1944, the first day')
    s.tell('The first morning. The windows were still windows. The girls were rather pleased, because it meant no more mathematics.', 'WS', at=(960, 620, 1.18), cam=PUSH)
    s.talk(('OKADA', 'You will not ask. You will not tell. Not even your mothers.', dict(emo='firm', to='FUMI')),
           ('FUMI', 'Can I tell the paper, sir?', dict(emo='smile', to='OKADA', post=.4)),
           ('CHIYOG', 'Fumi!', dict(emo='afraid', to='FUMI', tone='quiet')),
           ('OKADA', 'The paper. Yes. You can tell the paper.', dict(emo='HC-MOT-228', to='FUMI', wait=.7, post=1.)), wide=None, over=False)
    s.amb(BIRDS, -4).amb(MURMUR, -9)
    s.music(WARM, -5, fade_in=1.)
    return s.cut('rewind')


def s23():
    s = house('S23', 'A long way to go', 'med_lang_chieu', gio='chieu')
    s.put('FUMI', 1240, -1, 'sit_floor')
    s.put('CHIYOG', 960, 1, 'sit_floor')
    s.place('A week before that')
    s.tell("There was a persimmon tree at Fumi's house. She had once fallen out of it, on to her left hand.", 'WS', at=(1120, 640, 1.35), cam=PUSH)
    s.talk(('FUMI', 'When I am grown up, I am going somewhere really far. Where nobody has ever heard of us.', dict(emo='HC-MOT-240')),
           ('CHIYOG', 'What for?', dict(emo='doubt')),
           ('FUMI', 'To say hello.', dict(emo='smile')),
           ('CHIYOG', 'And then?', dict(emo='doubt')),
           ('FUMI', 'Then I would come home.', dict(emo='smile')),
           ('CHIYOG', 'That is a long way to go to say hello.', dict(emo='smile', post=1.3)), wide=None)
    s.amb(BIRDS, -2)
    s.music(SONG, -4, t0='S1', fade_in=2.)
    return s.cut('glow')


def s24():
    s = house('S24', 'Do not make it nicer', 'ww1_lan_dem')
    s.put('KENJI', 860, 1, hold={'n': (HAND, dict(gio=.2))})
    s.put('CHIYO', 1190, -1)
    s.place('1987')
    s.tell('And now we can go forwards.', 'WS', at=(1010, 600, 1.3), cam=PUSH, do=[(1.2, 'CHIYO', 'gesture', FIT)], post=.9)
    s.talk(('CHIYO', 'Fumi. She was sixteen. She fell out of a tree, and her finger never went straight again.', dict(emo='tender', tone='quiet', wait=.6)),
           ('KENJI', 'Was she a friend of yours?', dict(emo='tender')),
           ('CHIYO', 'I am the one who told on her.', dict(emo='tears', frame='CU', wait=.9, post=1.6)),
           ('CHIYO', 'Write to the lady. Put that in as well. And Kenji. Do not make it nicer.', dict(emo='firm', to='KENJI', frame='MCU')),
           ('KENJI', 'Grandma. There was something that I made nicer.', dict(emo='worried', wait=.7, frame='CU')),
           ('KENJI', 'She still has the other half. She says that there is a name on it.', dict(emo='worried', frame='MCU', post=.6)), wide=None)
    s.shot('CU', on='CHIYO', dur=2.6, do=[(0, 'CHIYO', 'look', 'KENJI'), (.4, 'CHIYO', 'emo', 'HC-MOT-059')])
    s.amb(INSECT, -5)
    s.music(SAD, -5, t0='S3', fade_in=2.)
    return s.cut('letter')


def s25():
    s = house('S25', 'The other half', 'cq_som_mai', mua='dong', gio='sang')
    s.put('KENJI', 860, 1, hold={'n': ('HC-PRP-972', dict(gio=.2))})
    s.put('CHIYO', 1190, -1)
    s.place('Three weeks later')
    far = dict(space='narrator')
    s.shot('WS', at=(1010, 600, 1.25), cam=PUSH, lines=[('HELEN', 'Dear Chiyo. I was eight years old. She waved at me, so I waved back.', dict(wait=.6, **far)), ('HELEN', 'After that I could never be properly afraid of the people on the other side of the ocean. I had met one.', dict(wait=.5, **far))], post=.5)
    s.shot('MCU', on='CHIYO', lines=[('HELEN', 'I always called her Olive, because of the letter O. Now I know better. Here is the rest of her. She should be with you.', dict(wait=.3, **far))], do=[(0, 'CHIYO', 'look', (980, 700)), (3., 'CHIYO', 'emo', 'HC-MOT-062')], post=.7)
    s.talk(('KENJI', 'It is just an O.', dict(emo='doubt', to='CHIYO')), wide=None)
    s.shot('AT', at=(945, 745, 5.), dur=2.4)
    s.shot('CU', on='CHIYO', lines=[('CHIYO', 'That is not an O.', dict(tone='quiet', wait=1.)), ('CHIYO', 'That is Mr Okada.', dict(tone='quiet', wait=1.))], do=[(0, 'CHIYO', 'look', (980, 700)), (0, 'CHIYO', 'emo', 'HC-MOT-059'), ('L1', 'CHIYO', 'emo', 'HC-MOT-055')], post=1.2)
    s.shot('MCU', on='KENJI', lines=[('KENJI', 'What does it mean?', dict(wait=.3))], do=[(0, 'KENJI', 'look', 'CHIYO'), (0, 'KENJI', 'emo', 'HC-MOT-061')], post=.4)
    s.shot('CU', on='CHIYO', lines=[('CHIYO', 'It means: correct.', dict(wait=1.))], do=[(0, 'CHIYO', 'look', 'KENJI'), ('L0', 'CHIYO', 'emo', 'HC-MOT-238')], post=1.8)
    s.amb('HC-SFX-041', -5).amb(PAPER, -2, 'S0', 'S0+2')
    s.music(SONG, -4, t0='S5', fade_in=2.)
    return s.cut('glow')


def s26():
    s = store('S26', 'Correct')
    s.put('OKADA', 880, 1, hold={'n': ('HC-PRP-972', dict(gio=.1, vong=0., dau=1.))})
    s.place('January 1945, late at night')
    s.tell(['We left Mr Okada standing in the store. His orders were to burn it.', 'He got out his pencil.'], 'WS', at=(880, 620, 1.35), cam=PUSH, do=[('L1', 'OKADA', 'gesture', 'HC-MOT-031')], post=.3)
    s.shot('AT', at=(975, 710, 4.6), dur=2.8, do=[(1.2, 'OKADA', 'hold', {'n': ('HC-PRP-972', dict(gio=.1, vong=1., dau=1.))})], sfx=[(.6, PENCIL, 3)])
    s.shot('CU', on='OKADA', lines=[('OKADA', 'Go on, then.', dict(tone='quiet', wait=.6))], do=[(0, 'OKADA', 'look', (1000, 690)), ('L0', 'OKADA', 'emo', 'HC-MOT-062')], post=.8)
    s.tell('He rolled it up in the middle of the good ones. He never told anybody, not even Chiyo. He must have thought there would be time.', 'MS', on='OKADA', do=[(.4, 'OKADA', 'drop'), (.4, 'OKADA', 'move', 1060, dict(dur=2.5, gait='HC-MOT-018'))], sfx=[(1., PAPER, 2)], post=1.2)
    s.amb('HC-SFX-141', -2).amb(WIND, -8)
    s.music(WARM, -5, fade_in=1.5)
    return s


def s27():
    s = house('S27', 'A thousand', 'med_lang_chieu', mua='dong', gio='chieu')
    s.put('KENJI', 860, 1)
    s.put('CHIYO', 1190, -1)
    s.talk(('CHIYO', 'Pass me some of that red paper.', dict(emo='calm')),
           ('KENJI', 'I thought your hands were wet.', dict(emo='smile')),
           ('CHIYO', 'They have dried.', dict(emo='smile', frame='CU', wait=.6, post=.7)))
    s.shot('AT', at=(1130, 700, 3.4), lines=[('KE', 'And that made a thousand.', dict(wait=.9))], do=[(0, 'CHIYO', 'hold', {'n': (CRANES, dict(chi='hac'))}), (0, 'CHIYO', 'gesture', 'HC-MOT-028')], sfx=[(.2, PAPER, 2)], post=1.2)
    s.amb(BIRDS, -4)
    return s.cut('glow')


def s28():
    s = hall('S28', 'Say hello first', 'med_lang_chieu', bit=False)
    s.prop('HC-PRP-971', 366, 712, z=-5, scale=1.15, t0='S1+1.4')
    s.put('FUMI', 480, -1)
    s.put('CHIYOG', 800, -1)
    s.tell('And this is the first thing that happened.', 'WS', at=(620, 620, 1.3), cam=PUSH, post=.6)
    s.shot('AT', at=(400, 640, 2.4), dur=3.4, do=[(.4, 'FUMI', 'gesture', 'HC-MOT-109')], sfx=[(1.2, PAPER, 2)])
    s.talk(('CHIYOG', 'What are you doing? You have ruined it!', dict(emo='afraid', to='FUMI', do=[('L0', 'FUMI', 'face', 1)])),
           ('FUMI', "I haven't. If somebody finds it, they will know that somebody made it.", dict(emo='smile', to='CHIYOG')),
           ('CHIYOG', 'Who is ever going to find it?', dict(emo='doubt', to='FUMI')), wide=None)
    s.shot('MCU', on='FUMI', lines=[('FUMI', 'Say hello first. Then we will see.', dict(wait=.6))], do=[(0, 'FUMI', 'look', 'cam'), ('L0', 'FUMI', 'emo', 'HC-MOT-052'), ('L0e', 'FUMI', 'gesture', 'HC-MOT-199')], post=1.2)
    s.shot('WS', at=(620, 600, 1.2), dur=6.6, cam=CRANE_UP, do=[(0, 'FUMI', 'look', 'CHIYOG'), (0, 'CHIYOG', 'emo', 'HC-MOT-052')])
    s.text('THE END', 'E-6.2', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5.8', 'E', y=970, size=46, c='#efe2c8')
    s.amb(BIRDS, -4)
    return s


def respell(scenes):
    """Give the voice a readable spelling of the Japanese names; the text on record keeps the usual one."""
    pat = re.compile(r'\b(' + '|'.join(SAY) + r')\b')
    for s in scenes:
        for shot in s.d['shots']:
            for q in shot['lines']:
                new = pat.sub(lambda m: SAY[m[1]], q.get('say', q['text']))
                if new != q['text']:
                    q['say'] = new
    return scenes


def film():
    return make('WW2-04', 'Whose Hand Is This?', respell([globals()[f's{n}']() for n in range(1, 29)]), voices=V, names=dict(CHIYOG='Chiyo', SATOY='Sato', HELENK='Helen', HMUM='Mother', FMUM="Fumi's mother"),
                score=[dict(id=END, t0='S28', t1='S28e', gain=0, fade_in=1.5, fade_out=3.)],
                chapters=[('A parcel from America', 'S1'), ('One crane short', 'S3'), ('A kind translation', 'S4'), ('A letter in the stove', 'S7'), ('It waved first', 'S11'), ('The gap in the row', 'S12'), ('A mark in the paper', 'S15'), ('The first day', 'S22'), ('The other half', 'S25')])


THUMB = dict(scene='S17', at=25., text='WHOSE|HAND?', side='left', zoom=1.12, dx=190, dy=20)
SEO = dict(
    title='A Paper Hand Crossed the Pacific in 1945. One Woman Knew Whose.',
    alt_titles=['Whose Hand Is This? | A WW2 Story Told Backwards', 'The Schoolgirls Who Made the Paper Balloons (Animated Story)'],
    description="""In 1987, a parcel from Montana arrives at a small house in Japan. It holds one old piece of paper with the print of a left hand on it, and one question: whose hand is this? Chiyo says it is not hers. That is true. It is just a very small part of the truth.

So this film runs backwards: from 1987 to 1957, to 1946, to the last winter of the Second World War, and into a school gymnasium with boards over the windows, where girls of sixteen glued paper all day and were forbidden to ask what it was for.

Whose Hand Is This? is an animated short film. Chiyo, Fumi, Mr Okada, Kenji, Helen and the hand are fictional. The history behind them is real: Japanese schoolgirls were put to work on paper for the balloons that were sent across the Pacific from November 1944, more than nine thousand of them. Six people died in Oregon in May 1945. In 1987 a group of the women folded a thousand paper cranes and sent them, with letters, to the families.

No battle scenes, no blood. A story about two friends, a mistake, and a small mark in pencil.

New animated history stories on this channel. Subscribe if you like war stories about ordinary people.""",
    keywords=['ww2 japan', 'japanese balloon', 'paper balloon ww2', 'thousand paper cranes', 'ww2 story', 'world war 2 animation', 'animated short film', 'stickman animation', 'story told backwards', 'emotional short film', 'historical short film', 'untold history', 'japan 1944', 'animated history'],
    hashtags=['#WW2', '#Japan', '#AnimatedShortFilm', '#History'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='Do you think Fumi knew who she was talking to in the sick room?')
