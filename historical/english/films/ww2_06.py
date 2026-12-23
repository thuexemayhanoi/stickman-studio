"""Burn This One First. English film from historical/films/WW2-06.film.txt. Told as a school timetable; each scene is a lesson."""
import math

from ...assets.bg import batch_06 as kb
from ...core.registry import asset
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make


@asset('HC-BG-972', 'Norwegian village in snow: school yard, church or a street of wooden houses', era='WW2', basis='generic coastal village in Trondelag, 1942: painted board houses with white trim, woodshed, pines and low mountains; no signs, no flags', look='trung_tinh')
def village(b, nha='school', gio='day', cui=0., winter=True, lit=0, snow=True, key=''):
    """nha: 'school' (school left, woodshed right), 'church' or 'street'. gio: 'day' | 'dusk' | 'night'. cui: 0..1 size of the log pile by the steps. lit: number of lit windows at night."""
    b.floor = 896
    night, dusk = gio == 'night', gio == 'dusk'
    haze = '#4a5f90' if night else '#8a86a8' if dusk else '#c4cdd6'
    white = '#c9d6ec' if night else '#e6dfe8' if dusk else '#f4f8fb'
    if not winter:
        white, haze = '#8fae6a', '#a9c3c9'
    M = kb.mix

    def sky(g):
        kb.troi(g, 'dem' if night else 'hoang' if dusk else 'ngay' if not winter else 'tuyet', 700, 90, 4, 'clouds')
        for y, h, k, q in ((640, 260, .60, 'far' + nha), (700, 170, .36, 'near' + nha)):
            c = '#1c2850' if night else '#5a5a80' if dusk else '#7f8fa0' if winter else '#6f8f86'
            p = kb.nui(g, y, h, M(c, haze, k), q, .0040, M(kb.shade(c, .1), haze, k), 905, gai=.18)
            if winter:
                kb.tuyet_dinh(g, p, 90, M('#ffffff', haze, .25), M('#b5c4d2', haze, .4), q)

    def pines(g):
        kb.fill(g, kb.R(-500, 742, 2920, 200), [kb.shade(white, -.10), white])
        r = g.rng('pines' + nha)
        for i in range(34):
            x = -300 + i * 76 + r.uniform(-24, 24)
            if nha != 'street' and 1180 < x < 1300:
                continue
            c = '#24345a' if night else '#3f4d5c' if dusk else '#3f5a50'
            kb.thong(g, x, 800 + r.uniform(-14, 16), r.uniform(200, 380), M(c, haze, .22), f'p{i}', tuyet=white if winter else None)

    def window(g, x, y, w, h, on):
        kb.B(g, x - 9, y - 9, w + 18, h + 18, M('#f4f1e6', '#5a6fa5', .5 if night else 0))
        kb.fill(g, kb.R(x, y, w, h), ['#ffe0a0', '#f0a850'] if on else ['#33405c', '#1c2540'] if night else ['#6d8296', '#a9bccb'])
        for q in ([(x + w / 2, y), (x + w / 2, y + h)], [(x, y + h / 2), (x + w, y + h / 2)]):
            g.line(q, 5, M('#f4f1e6', '#5a6fa5', .5 if night else 0))
        if on:
            kb.warm(g, x + w / 2, y + h / 2, w * 2.4, '#ffb45e', .5)

    def house(g, x, y, w, h, c, roof=.42, wins=3, door=.5, on=(), rows=1):
        """Gable side seen square on: boards, white corner posts, snow on a long roof."""
        c = M(c, '#1c2a5a', .5) if night else M(c, '#7a6a90', .22) if dusk else c
        trim = M('#f4f1e6', '#5a6fa5', .5 if night else 0)
        kb.fill(g, kb.R(x, y - h, w, h), [kb.shade(c, .06), kb.shade(c, -.16)])
        for i in range(1, int(h / 17)):
            g.line([(x, y - i * 17), (x + w, y - i * 17)], 2, kb.shade(c, -.38), .5)
        for X in (x, x + w - 14):
            kb.B(g, X, y - h, 14, h, trim)
        rh = h * roof
        q = [(x - 34, y - h + 8), (x + 34, y - h - rh), (x + w - 34, y - h - rh), (x + w + 34, y - h + 8)]
        kb.fill(g, kb.L(q), [kb.shade(white, .02), kb.shade(white, -.12)] if winter else ['#7a5a50', '#5a4038'])
        g.line([q[0], q[3]], 11, trim)
        kb.B(g, x + w * .74, y - h - rh - 54, 40, 70, M('#a5604a', '#1c2a5a', .4 if night else 0), k=.2)
        if winter:
            kb.B(g, x + w * .74 - 5, y - h - rh - 62, 50, 14, white, r=6)
        for j in range(rows):
            for i in range(wins):
                X = x + w * (i + .5) / wins - 32
                if j == 0 and door is not None and abs(X + 32 - (x + w * door)) < 74:
                    continue
                window(g, X, y - h * (.72 if rows == 1 else .46) - j * h * .42, 64, 86, (i, j) in on)
        if door is not None:
            X = x + w * door
            kb.B(g, X - 48, y - 176, 96, 176, trim)
            kb.B(g, X - 38, y - 166, 76, 166, M('#5a3c34', '#1c2a5a', .35 if night else 0), k=.2)
            kb.E(g, X + 26, y - 84, 5, 5, '#c9a24e')
            for i in range(3):
                kb.B(g, X - 66 - i * 12, y - 18 + i * 14, 132 + i * 24, 14, kb.shade(white, -.04 * i) if winter else '#a59a8a', k=.2)

    def build(g):
        if nha == 'school':
            house(g, 150, 864, 760, 330, '#a8483c', .40, 5, .5, {(0, 0), (4, 0)} if lit else ())
            kb.B(g, 500, 372, 60, 60, '#e6e0d0')                       # little bell turret
            kb.fill(g, kb.L([(484, 376), (530, 316), (576, 376)]), white if winter else '#7a5a50')
            kb.fill(g, kb.S([(516, 414), (522, 392), (538, 392), (544, 414)]), '#c9a24e')
            house(g, 1420, 872, 330, 200, '#7a5a44', .36, 1, None)
            kb.B(g, 1530, 716, 110, 156, '#3a2a26' if night else '#4a3830', k=.3)
        elif nha == 'church':
            c = '#e9e6da'
            house(g, 760, 864, 640, 320, c, .56, 4, None, {(0, 0), (1, 0), (2, 0), (3, 0)} if lit else ())
            cc = M(c, '#1c2a5a', .5) if night else M(c, '#7a6a90', .2) if dusk else c
            kb.fill(g, kb.R(600, 330, 190, 534), [cc, kb.shade(cc, -.12)])
            for i in range(1, 30):
                g.line([(600, 864 - i * 18), (790, 864 - i * 18)], 2, kb.shade(cc, -.25), .5)
            kb.fill(g, kb.L([(584, 336), (695, 40), (806, 336)]), [kb.shade(white, -.02), kb.shade(white, -.18)] if winter else ['#5a6a70', '#3a464c'])
            kb.fill(g, kb.S([(664, 470), (664, 420), (695, 392), (726, 420), (726, 470)]), '#3a4050')
            kb.B(g, 648, 690, 94, 174, '#5a3c34', k=.2)
        else:
            cols = ('#c49a4a', '#a8483c', '#e0d6bc', '#5f7a6a', '#a5653f')
            for i, c in enumerate(cols):
                house(g, -200 + i * 480, 856 + (i % 2) * 8, 390, 380 - (i % 2) * 60, c, .36, 3, .5, {(0, 1), (2, 0)} if i < lit else (), 2)

    def yard(g):
        kb.fill(g, kb.R(-500, 850, 2920, 560), [white, kb.shade(white, -.16)] if winter else ['#9fae78', '#7d8f5c'])
        if winter:
            for i, (x, y, rx) in enumerate(((150, 900, 260), (1160, 1010, 330), (1760, 930, 280), (620, 1050, 240))):
                kb.tuyet_san(g, x, y, rx, 26, kb.shade(white, .05), f'd{i}{nha}', .45)
            for i in range(30):
                x, y = 440 + i * 36, 936 + (i % 2) * 22 + 10 * math.sin(i * .7)
                kb.E(g, x, y, 13, 5, kb.shade(white, -.30), .55)
        if night:
            kb.falloff(g, 960, 880, 1400, '#0c1434', .45, .2, .5)
        kb.fade_top(g, 850, 864)

    def pile(g):
        if cui:
            r = g.rng('logs')
            n = int(5 + 4 * cui)
            for row in range(n):
                for i in range(n - row):
                    x, y = 1040 + (i + row / 2) * 40 - n * 6, 876 - row * 33
                    kb.contact(g, x, 896, 20, 4, .2) if row == 0 else None
                    kb.E(g, x, y, 20, 19, kb.shade('#6d4e38', r.uniform(-.15, .2)))
                    kb.E(g, x + 1, y - 1, 15, 14, kb.shade('#d9b98a', r.uniform(-.12, .1)))
                    g.c.drawPath(kb.O(x + 1, y - 1, 8, 7), g.stroke_paint('#a5825a', 2))

    def flakes(g):
        if winter and snow:
            kb.tuyet_roi(g, 60, r=3.)

    b.layer(.06, sky)
    b.layer(.55, pines)
    b.layer(.92, build)
    b.layer(1., yard)
    b.layer(1., pile)
    b.layer(1.08, flakes)


@asset('HC-PRP-974', 'A small brown suitcase', era='WW2', basis='generic cardboard suitcase of the 1940s', w=130, h=110, held=True)
def suitcase(g, held=False):
    """Standing on the floor: origin at the middle of the bottom edge. In a hand: origin at the handle."""
    dy = 96 if held else 0
    P = lambda *q: [(x, y + dy) for x, y in q]
    g.line(P((-16, -80), (-14, -96), (14, -96), (16, -80)), 6, '#3a2a22')
    g.poly(P((-58, 0), (58, 0), (58, -78), (-58, -78)), '#8a5f3e', width=3, smooth=False)
    g.line(P((-58, -52), (58, -52)), 3, '#5a3a26')
    for x in (-36, 30):
        g.poly(P((x, -78), (x + 9, -78), (x + 9, 0), (x, 0)), '#5a3a26', outline=False, smooth=False)
        g.poly(P((x - 1, -58), (x + 10, -58), (x + 10, -46), (x - 1, -46)), '#c9a24e', width=1.6, smooth=False)


@asset('HC-PRP-975', "A child's pencil drawing of a house", era='WW2', basis='generic school drawing paper', w=150, h=110, held=True)
def drawing(g, held=False, door=0, desk=0):
    """Origin at the lower edge of the sheet; door=1 adds the door; desk=1 is another drawing, a child in front of an empty desk."""
    k = '#5a5560'
    g.poly([(-70, 0), (70, 4), (72, -98), (-68, -102)], '#f1ead6', width=2.4, smooth=False)
    if desk:
        g.line([(-58, -34), (58, -32)], 2, k)
        g.line([(8, -34), (8, -58), (48, -58), (48, -34)], 3, k)
        g.line([(4, -58), (52, -58)], 3.4, k)
        g.line([(-8, -66), (-8, -92), (56, -92), (56, -66), (-8, -66)], 2.4, k)
        g.ellipse(-38, -56, 8, 8, '#f1ead6', width=2.6)
        g.line([(-38, -48), (-38, -30), (-26, -30), (-26, -16)], 3, k)
        g.line([(-38, -42), (-26, -38)], 2.6, k)
        g.line([(-46, -30), (-30, -30)], 3, k)
        return
    g.line([(-34, -16), (-34, -56), (0, -86), (34, -56), (34, -16), (-34, -16)], 3, k)
    g.line([(-42, -50), (0, -88), (42, -50)], 3, k)
    for x in (-24, 10):
        g.line([(x, -40), (x, -52), (x + 14, -52), (x + 14, -40), (x, -40)], 2.4, k)
    g.line([(18, -72), (18, -90), (26, -90), (26, -64)], 2.4, k)
    g.line([(-60, -14), (62, -12)], 2, k)
    if door:
        g.poly([(-7, -16), (-7, -38), (7, -38), (7, -16)], '#c9574a', width=2.4, smooth=False)
        g.ellipse(3.5, -27, 1.6, 1.6, k)


@asset('HC-PRP-976', 'A potato with one long wavy strip of peel', era='WW2', basis='kitchen potato', w=110, h=130, held=True)
def potato(g, held=False):
    g.ellipse(0, -4, 26, 19, '#d9b878', width=2.6)
    g.poly([(-26, -6), (-14, -22), (4, -23), (-6, -10), (-8, 8), (-20, 6)], '#8a6a44', width=2)
    g.line([(20, 4), (34, 20), (18, 36), (36, 54), (16, 70), (30, 90), (20, 104)], 9, '#8a6a44')
    g.line([(20, 4), (34, 20), (18, 36), (36, 54), (16, 70), (30, 90), (20, 104)], 5, '#a5845a')


CHR = {k: f'HC-CHR-{n:03d}' for k, n in dict(HOLM=123, JONAS=124, INGRID=122, GRETA=149, NILS=96, LARS=129, BERG=104, DAHL=147, CLERK=125, CLERK2=151, KID1=149, KID2=149, T3=57, T4=40).items()}
V = dict(HOLM='EN-06', JONAS='EN-16', INGRID='EN-30', GRETA='EN-33', NILS='EN-29', BERG='EN-04', DAHL='EN-10', CLERK='EN-08', CLERK2='EN-25')
SET = dict(GRETA='8', DAHL='1', CLERK2='5', KID1='6', KID2='3')
LOG, SHUT, OPEN = 'HC-PRP-097', ('HC-PRP-097', dict(mo=0., bun=1.)), ('HC-PRP-097', dict(mo=1.))
SHOULDER, TURN = 'HC-MOT-113', 'HC-MOT-114'
SNOWSTEP, FIRE, WIND, CLOCK, CHALK, PENCIL, TYPE, HAMMER, CHISEL, KNOCK, KNIFE, STAMP, PEN, LOCK, DOOR, BELL, STEPS, TRUCK, SEA, BUZZ, PAPER, WINTER = (
    'HC-SFX-019', 'HC-SFX-131', *(f'HC-SFX-{n:03d}' for n in (2, 20, 144, 145, 142, 138, 138, 162, 136, 7, 4, 164, 165, 17, 38, 169, 110, 63, 5, 90)))
HYMN, LOW, BED, SAD, WARM, LIGHT, END, CLUE = 'HC-MUS-049', 'HC-MUS-067', 'HC-MUS-066', 'HC-MUS-069', 'HC-MUS-020', 'HC-MUS-068', 'HC-MUS-070', 'HC-MUS-019'


class S(Sc):
    def shot(self, *a, do=(), **k):
        if not getattr(self, 'picked', False):
            self.picked = True
            do = [*((-1, q, 'set', {'kieu': SET[q]}, dict(fade=.01)) for q in self.d['cast'] if q in SET), *do]
        return super().shot(*a, do=do, **k)

    def tell(self, text, *a, **k):
        out = []
        for q in ([text] if isinstance(text, str) else text):
            if len(q.split()) > 30:                             # one breath at a time: cut at the full stop nearest the middle
                cuts = [i + 2 for i in range(len(q) - 2) if q[i] in '.?!' and q[i + 1] == ' ']
                c = min(cuts, key=lambda i: abs(i - len(q) / 2))
                out += [q[:c].strip(), q[c:]]
            else:
                out.append(q)
        return super().tell(out if len(out) > 1 else out[0], *a, **k)

    def put(self, key, x, face=1, base='stand', **k):
        return self.who(key, CHR[key], x, face, base, V.get(key), **k)

    def seat(self, key, x, face=-1, **k):
        self.prop('HC-PRP-006', x, z=-6, scale=.8)
        return self.put(key, x, face, 'sit_table', **k)


def village(id, title, look, space='outdoor', **o):
    return S(id, title, 'HC-BG-972', look, space, bg_opts=o)


def school(id, title, look, gio='sang', lua=True):
    return S(id, title, 'HC-BG-096', look, 'room', bg_opts=dict(gio=gio, lua=lua, ghe_trong=0))


def class_(s, holm=430):
    """Mr Holm at the board, three pupils on the left benches, three empty seats, Ingrid by the stove."""
    if holm:
        s.put('HOLM', holm, 1)
    for k, x in (('NILS', 740), ('GRETA', 900), ('LARS', 1050)):
        s.seat(k, x)
    for x in (1180, 1290):
        s.prop('HC-PRP-006', x, z=-6, scale=.8)
    s.seat('INGRID', 1430)
    return s


def s1():
    s = village('S1', 'One log', 'cq_som_mai', nha='school', cui=.6)
    s.put('INGRID', 1330, -1, hold={'n': SHUT})
    s.put('GRETA', 870, 1)
    s.put('NILS', 720, 1)
    s.put('LARS', 590, 1)
    s.tell('In February 1942, in occupied Norway, a girl of twelve brought a log to school.', 'WS', at=(1000, 620, 1.3), cam=PUSH)
    s.shot('CU', on='INGRID', lines=[('INGRID', 'This one has to be burned first.', dict(wait=.4))], do=[(0, 'INGRID', 'look', 'GRETA'), ('L0', 'INGRID', 'emo', 'HC-MOT-056')], post=.6)
    s.tell('Nobody burned it. It took the other children a month to find out why she had said that. It took them nine months to find out the rest.', 'WS', at=(900, 640, 1.4),
           do=[(1., 'GRETA', 'gesture', 'HC-MOT-037'), (3., 'GRETA', 'base', TURN), (3.2, 'NILS', 'base', TURN), (3.4, 'LARS', 'base', TURN)], post=.8)
    s.shot('WS', at=(960, 560, 1.08), dur=4.2)
    s.card('BURN THIS ONE FIRST', 'A story of the Second World War', 'S3+.2', 'E-.2')
    s.amb(WIND, -4).amb(SNOWSTEP, -9)
    s.music(HYMN, -4, fade_in=1.)
    return s.cut('snow')


def s2():
    s = class_(school('S2', 'Reading', 'ww1_van_phong'))
    s.place('Reading')
    s.tell(['Three weeks earlier. A new law said that every teacher in Norway had to join a new organisation, and teach what it told them to teach.', 'Mr Holm brought the letter to class, and used it for reading practice.'], 'WS', at=(930, 600, 1.15), cam=PUSH, do=[(0, 'HOLM', 'hold', {'f': 'HC-PRP-002'}), (.5, 'HOLM', 'base', 'HC-MOT-036')])
    s.talk(('HOLM', 'Nils. What is the most important word on this page?', dict(emo='calm', to='NILS')),
           ('NILS', "'Must', sir.", dict(emo='doubt', to='HOLM')),
           ('HOLM', "And how many times does it say 'please'?", dict(emo='calm', to='NILS')),
           ('NILS', "It doesn't, sir.", dict(emo='doubt', to='HOLM')),
           ('HOLM', 'Well read. Sit up straight.', dict(emo='firm', to='NILS', post=.6)), wide=None)
    s.tell("At the back sat Ingrid Dahl, with nobody next to her. Her father worked for the new government. In that town, you didn't need to know anything else about a person.", 'MCU', on='INGRID', do=[(0, 'INGRID', 'look', (700, 600)), (3., 'INGRID', 'look', (1430, 900)), (3., 'INGRID', 'emo', 'HC-MOT-054')], post=.8)
    s.amb(FIRE, -4)
    s.music(HYMN, -7, t0='S6', fade_in=1.)
    return s.cut('chalk')


def s3():
    s = school('S3', 'Writing', 'ww1_lan_dem', 'toi')
    s.prop('HC-PRP-001', 960, z=4)
    for k, x, f in (('T3', 600, 1), ('HOLM', 780, 1), ('BERG', 1140, -1), ('T4', 1320, -1)):
        s.put(k, x, f, 'write_knee' if k in ('T3', 'T4') else 'stand')
    s.place('Writing')
    s.tell('That night, the teachers wrote back. All over the country thousands of them were copying out the same short letter. It said no.', 'WS', at=(960, 620, 1.3), cam=PUSH, sfx=[(1., PEN, 2), (3., PEN, 2)])
    s.talk(('BERG', 'And what happens when we have signed it?', dict(emo='worried', to='HOLM')),
           ('HOLM', 'Then we shall need more ink.', dict(emo='calm', to='BERG')),
           ('BERG', 'They will come here and shout at us.', dict(emo='afraid', to='HOLM')),
           ('HOLM', 'We are schoolteachers. We have been shouted at by experts.', dict(emo='calm', to='BERG', wait=.4, post=.5)),
           ('BERG', 'I have got a baby. She is eleven weeks old.', dict(emo='afraid', to='HOLM', post=.5)),
           ('HOLM', 'Then do it in your best handwriting. One day she will want to copy it.', dict(emo='tender', to='BERG', wait=.5, post=.9)), wide=None)
    s.amb(CLOCK, -4).amb(PEN, -7)
    s.music(WARM, -6, fade_in=1.5)
    return s.cut('ink')


def s4():
    s = S('S4', 'Drawing', 'HC-BG-107', 'ww1_lan_dem', 'room', bg_opts=dict(thap_nien=1944, gio='dem'))
    s.prop('HC-PRP-154', 1250, z=4, scale=.8, go=1.)
    s.put('DAHL', 1410, -1)
    s.put('INGRID', 830, 1, 'sit_floor')
    s.prop('HC-PRP-975', 960, 925, z=8, scale=1.1)
    s.place('Drawing')
    s.tell('Ingrid did her homework on the floor. Her father did his at the typewriter. When her pencil stopped, the typewriter stopped.', 'WS', at=(1080, 620, 1.35), cam=PUSH, sfx=[(1., TYPE, 0)])
    s.shot('AT', at=(960, 860, 4.2), dur=2.2, sfx=[(.2, PENCIL, 0)])
    s.talk(('DAHL', 'What kind of house has no door?', dict(emo='doubt', to='INGRID')),
           ('INGRID', 'Ours.', dict(emo='sad', to='DAHL', wait=.6, post=.6)),
           ('DAHL', 'Then draw one.', dict(emo='worried', to='INGRID')),
           ('INGRID', "I don't know which way it opens.", dict(emo='doubt', to='DAHL', wait=.6, post=1.2)), wide=None)
    s.amb(CLOCK, -5).amb(FIRE, -8)
    s.music(CLUE, -7, t0='S3', fade_in=1.)
    return s.cut('page')


def s5():
    s = class_(school('S5', 'Mental arithmetic', 'ww1_van_phong', lua=False))
    s.place('Mental arithmetic')
    s.tell(['On the 26th of February, a notice was nailed to the school door. All schools would be closed for a month. The reason was a shortage of fuel.', 'Outside the window there was a forest. It went on for about a thousand miles.'], 'WS', at=(930, 600, 1.15), cam=SLIDE, sfx=[(1.2, HAMMER, 2), (1.8, HAMMER, 2)],
           do=[(8., 'NILS', 'look', (800, 300)), (8., 'GRETA', 'look', (800, 300)), (8., 'LARS', 'look', (800, 300)), (8., 'INGRID', 'look', (900, 300))])
    s.talk(('HOLM', 'One stove. One month. How much wood does this school need?', dict(emo='calm', to='GRETA')),
           ('GRETA', 'Thirty logs, sir.', dict(emo='firm', to='HOLM')),
           ('HOLM', 'And how many trees are there out there? Nils?', dict(emo='calm', to='NILS')),
           ('NILS', "I haven't finished, sir. I got to a thousand, and then I was called in for supper.", dict(emo='tired', to='HOLM', post=.9)), wide=None)
    s.amb(WIND, -6)
    s.music(LIGHT, -6, fade_in=1.)
    return s.cut('snow')


def s6():
    s = S('S6', 'Handicraft', 'HC-BG-011', 'cq_dem_vay', 'store')
    s.put('INGRID', 900, 1, 'squat')
    s.prop('HC-PRP-097', 1010, 896, z=6, scale=1.2, held=False, mo=.55, bun=0.)
    s.prop('HC-PRP-157', 760, z=-3)
    s.place('Handicraft')
    s.tell('At five the next morning, Ingrid was in the woodshed at home, with a chisel and a birch log. She was making a plug of wood to fit the end of it. She rubbed it with mud until you could not see the join.', 'WS', at=(930, 680, 1.6), cam=PUSH, sfx=[(2., CHISEL, -8), (3.2, CHISEL, -8), (4.4, CHISEL, -8)], do=[(1., 'INGRID', 'gesture', 'HC-MOT-033'), (6., 'INGRID', 'gesture', 'HC-MOT-034')])
    s.shot('CU', on='INGRID', lines=[('DAHL', 'Ingrid? Is that you down there?', dict(wait=.4, space='hall'))], do=[(.6, 'INGRID', 'emo', 'HC-MOT-057'), (.6, 'INGRID', 'look', (1300, 200))], sfx=[(.2, STEPS, 0)], post=.2)
    s.shot('CU', on='INGRID', lines=[('INGRID', 'I am only getting some wood.', dict(wait=.7))], do=[(0, 'INGRID', 'look', (1300, 200)), (0, 'INGRID', 'emo', 'HC-MOT-057')], post=1.)
    s.amb(WIND, -4)
    s.music(LOW, -7, fade_in=1.)
    return s.cut('lights')


def s7():
    s = village('S7', 'Physical education', 'cq_som_mai', nha='street')
    s.prop('HC-PRP-138', 900, 896, z=-2, scale=1.05, keo=1., co_=False)
    s.put('GRETA', 1150, 1, 'HC-MOT-025')
    s.put('NILS', 640, 1, SHOULDER, hold={'n': SHUT})
    s.put('LARS', 420, 1, SHOULDER, hold={'n': SHUT})
    s.put('KID1', 240, 1, SHOULDER, hold={'n': SHUT})
    s.crowd(['HC-CHR-012', 'HC-CHR-040', 'HC-CHR-097', 'HC-CHR-105'], 5, 1380, 1880, 846, 862, ['HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=8, emo=['HC-MOT-062', 'HC-MOT-052'], dim=.15, s0=.86)
    s.place('Physical education')
    s.tell('The government said that there was no wood. So the children brought some. One log each, all the way down the main street. The grown-ups came out on the steps, and took their hats off.', 'WS', at=(960, 620, 1.12), cam=SLIDE, post=.4)
    s.talk(('NILS', 'Mine weighs more than my whole family.', dict(emo='tired', to='GRETA')),
           ('GRETA', 'Stand up straight. One log each. I am writing it all down.', dict(emo='firm', to='NILS', post=.8)), wide=None, over=False)
    s.amb(SNOWSTEP, -1).amb(WINTER, -5)
    s.music(HYMN, -4, fade_in=1.)
    return s.cut('snow')


def s8():
    s = village('S8', 'Register', 'cq_ngay_gio', nha='school', cui=1.)
    s.put('INGRID', 1360, -1, SHOULDER, hold={'n': SHUT})
    s.put('GRETA', 1010, 1)
    s.put('NILS', 840, 1)
    s.put('LARS', 700, 1)
    s.put('KID1', 580, 1)
    s.place('Register')
    s.tell('Ingrid came last. She had carried hers for two miles.', 'WS', at=(1040, 640, 1.35), cam=PUSH)
    s.talk(('INGRID', 'This one has to be burned first.', dict(emo='worried', to='GRETA')),
           ('GRETA', 'Your family can burn its own wood.', dict(emo='firm', to='INGRID')),
           ('INGRID', 'Greta. First. Please.', dict(emo='afraid', to='GRETA', wait=.5)),
           ('GRETA', 'Who said that you could call me Greta?', dict(emo='angry', to='INGRID', post=.8)), wide=None)
    s.tell('Greta was the head of the class. She took the log, and she threw it behind the shed. It landed in the snow with a funny, empty sort of sound. Nobody noticed.', 'WS', at=(1240, 640, 1.35), sfx=[(3.6, 'HC-SFX-063', -4)],
           do=[(0, 'INGRID', 'drop'), (0, 'INGRID', 'base', 'HC-MOT-016'), (0, 'GRETA', 'hold', {'n': SHUT}), (1.4, 'GRETA', 'move', 1580, dict(dur=1.8, gait='HC-MOT-017')), (3.5, 'GRETA', 'drop'), (0, 'INGRID', 'look', 'GRETA'), (4.6, 'INGRID', 'look', (1360, 900)), (4.6, 'INGRID', 'emo', 'HC-MOT-054')], post=.4)
    s.tell('Then the whole class turned its back. And Greta wrote every name in the register, except one.', 'WS', at=(1000, 640, 1.3), do=[(-1, 'GRETA', 'move', 1010, dict(dur=.05)), (.4, 'NILS', 'base', TURN), (.4, 'LARS', 'base', TURN), (.4, 'KID1', 'base', TURN), (.5, 'GRETA', 'base', TURN)], post=1.2)
    s.amb(WIND, -3)
    s.music(SAD, -5, t0='S5', fade_in=1.5)
    return s


def s9():
    s = school('S9', 'Stove duty', 'med_lang_chieu')
    s.put('JONAS', 1350, 1)
    s.put('GRETA', 1130, 1, 'HC-MOT-178')
    s.put('NILS', 980, 1, 'HC-MOT-178')
    s.put('LARS', 840, 1)
    s.put('HOLM', 480, 1)
    s.place('Stove duty')
    s.tell('Old Jonas, the caretaker, lit the stove. The school was open again. It stayed open for three hours, and then some men came with a padlock.', 'WS', at=(1080, 610, 1.25), cam=PUSH, sfx=[(8., LOCK, 3)])
    s.talk(('JONAS', 'There is one more log. Out behind the shed.', dict(emo='calm', to='GRETA', do=[(0, 'JONAS', 'face', -1)])),
           ('GRETA', "That one won't burn.", dict(emo='firm', to='JONAS')),
           ('JONAS', "There is no such thing. There are only people who won't pick it up.", dict(emo='doubt', to='GRETA', wait=.5, post=1.)), wide=None)
    s.amb(FIRE, -2)
    s.music(WARM, -7, fade_in=1.)
    return s.cut('match')


def kitchen(id, title, look, **o):
    return S(id, title, 'HC-BG-031', look, 'room', bg_opts=o)


def s10():
    s = kitchen('S10', 'Cookery', 'ww1_lan_dem')
    s.put('HOLM', 930, 1, hold={'f': 'HC-PRP-002'})
    s.put('GRETA', 1330, -1)
    s.put('NILS', 1190, -1)
    s.put('LARS', 1480, -1)
    s.put('KID1', 700, 1)
    s.place('Cookery')
    s.tell('So school moved into the kitchens. If somebody knocked, the books went under the sink, and it became a cookery lesson. It took them three seconds.', 'WS', at=(1050, 620, 1.25), cam=PUSH, sfx=[(4., KNOCK, 4)], do=[(4.4, 'HOLM', 'drop'), (4.5, 'HOLM', 'hold', {'n': 'HC-PRP-976'}), (4.4, 'NILS', 'gesture', 'HC-MOT-210'), (5.2, 'HOLM', 'base', 'HC-MOT-173'), (5.2, 'NILS', 'base', 'HC-MOT-173'), (5.4, 'LARS', 'base', 'HC-MOT-173')])
    s.talk(('NILS', "You're very bad at peeling potatoes, sir.", dict(emo='doubt', to='HOLM', tone='quiet')),
           ('HOLM', 'I teach geography. This is the coast of Norway.', dict(emo='calm', to='NILS', tone='quiet', wait=.4)),
           ('NILS', 'It has got a big lump in the middle, sir.', dict(emo='doubt', to='HOLM', tone='quiet')),
           ('HOLM', 'That is a mountain. We shall come to that on Thursday.', dict(emo='firm', to='NILS', tone='quiet')),
           ('GRETA', "It's only the neighbour. She wants some salt.", dict(emo='HC-MOT-234', to='HOLM', post=.8)), wide=None)
    s.amb(KNIFE, -8).amb(FIRE, -6)
    s.music(LIGHT, -5)
    return s


def s11():
    s = S('S11', 'Letter writing', 'HC-BG-006', 'ww1_van_phong', 'hall', bg_opts=dict(mo=1))
    s.put('CLERK', 1130, -1)
    s.put('CLERK2', 830, 1)
    for x, y, z in ((560, 900, 3), (1330, 902, 3), (1480, 900, 2), (400, 896, 1)):
        s.prop('HC-PRP-007', x, y, z=z, scale=1.15)
    s.place('Letter writing')
    s.tell('Meanwhile the parents wrote letters. Two hundred thousand of them, to one office in Oslo.', 'WS', at=(960, 620, 1.25), cam=SLIDE, sfx=[(1., STAMP, 2), (2., STAMP, 2), (3., STAMP, 2), (4., STAMP, 2)])
    s.talk(('CLERK', 'They all say the same thing.', dict(emo='tired', to='CLERK2')),
           ('CLERK2', 'Then why do we have to stamp every one of them?', dict(emo='doubt', to='CLERK')),
           ('CLERK', 'Because the stamps are different.', dict(emo='calm', to='CLERK2', post=.6)), wide=None)
    s.tell("Nils's mother had never learned to write. She sent a drawing. It was a child sitting in front of an empty desk.", 'AT', at=(830, 700, 3.2), do=[(0, 'CLERK2', 'hide')], post=1.2)
    s.prop('HC-PRP-975', 830, 800, z=40, scale=2.1, desk=1, t0='S4')
    s.amb(STAMP, -7).amb(PAPER, -7)
    return s.cut('letter')


def s12():
    s = village('S12', 'Geography', 'cq_ngay_gio', nha='street')
    s.put('INGRID', 860, -1)
    s.put('HOLM', 470, 1)
    s.put('GRETA', 330, 1)
    s.place('Geography')
    s.tell("Ingrid was not invited. So she stood outside the window, and listened. One morning Mr Holm came out onto the steps for some air. He went on with the lesson out there, and he made it a good deal louder.", 'WS', at=(640, 640, 1.4), cam=PUSH)
    s.vfx('HC-VFX-055', 510, 560, z=20, t0='S1', t1='S2', phep='1 + 1', cues=(.05, 1.2), size=200)
    s.shot('AT', at=(760, 580, 1.8), lines=[('HOLM', 'Our country is long, and it is narrow! So nobody is ever very far from a door!', dict(wait=.4))], do=[(0, 'HOLM', 'look', (1000, 500)), (0, 'INGRID', 'look', 'HOLM'), (2., 'INGRID', 'emo', 'HC-MOT-062')], post=.4)
    s.talk(('GRETA', 'It is cold out here, sir.', dict(emo='firm', to='HOLM')),
           ('HOLM', 'Yes. It is very cold out here.', dict(emo='sad', to='INGRID', wait=.6, post=1.1)), wide=None, over=False)
    s.amb(WIND, -4)
    s.music(HYMN, -6, t0='S1', fade_in=1.5)
    return s.cut('breath')


def s13():
    s = village('S13', 'Nature study', 'cq_dem_vay', nha='school', gio='dusk')
    s.put('INGRID', 1300, 1)
    s.prop('HC-PRP-097', 1480, 900, z=6, scale=1.1, held=False, mo=0., tuyet=.7, bun=1.)
    s.place('Nature study')
    s.tell('On the 19th of March she went back to the school yard. Her log was still behind the shed, under the snow. Nobody had burned it. So nobody had read it.', 'WS', at=(1330, 650, 1.4), cam=PUSH, do=[(1., 'INGRID', 'move', 1390, dict(dur=1., gait='HC-MOT-018')), (4.4, 'INGRID', 'base', 'HC-MOT-007')], sfx=[(4., BELL, 2)])
    s.shot('CU', on='INGRID', lines=[('INGRID', 'I said burn it first.', dict(wait=.8, tone='quiet')), ('INGRID', 'It is tomorrow.', dict(wait=.9, tone='quiet'))], do=[(0, 'INGRID', 'look', (1480, 880)), ('L0', 'INGRID', 'emo', 'HC-MOT-054'), ('L1', 'INGRID', 'emo', 'HC-MOT-057'), ('L1', 'INGRID', 'look', (900, 500))], post=1.3)
    s.amb(WIND, -2)
    s.music(LOW, -5, fade_in=1.)
    return s


def s14():
    s = kitchen('S14', 'Homework', 'cq_dem_vay', hoc=False)
    s.put('HOLM', 1010, 1)
    s.prop('HC-PRP-974', 1210, z=3)
    s.place('Homework')
    s.tell(["That night there was a light on in Mr Holm's kitchen. He packed a small suitcase, and then he unpacked it. He took out the thin socks, and put in the thick ones.", 'Then he sat down, and marked the rest of the homework.'], 'WS', at=(1060, 640, 1.4), cam=PUSH, do=[(1., 'HOLM', 'gesture', 'HC-MOT-028'), (5., 'HOLM', 'gesture', 'HC-MOT-032')])
    s.shot('MCU', on='HOLM', lines=[('HOLM', "Nils, Nils. There is only one L in 'please'.", dict(wait=.6))], do=[(0, 'HOLM', 'hold', {'f': 'HC-PRP-002'}), (0, 'HOLM', 'look', (1100, 700))], post=.4)
    s.tell('Something small went away from the back door. He did not look up.', 'WS', at=(1060, 640, 1.4), sfx=[(1., STEPS, -4)], post=.2)
    s.shot('CU', on='HOLM', lines=[('HOLM', 'Mind how you go, cat.', dict(wait=.6, tone='quiet'))], do=[(0, 'HOLM', 'look', (1200, 700)), ('L0', 'HOLM', 'emo', 'HC-MOT-062')], post=1.2)
    s.amb(CLOCK, -4).amb(FIRE, -8)
    s.music(SAD, -7, fade_in=1.5)
    return s.cut('lights')


def s15():
    s = village('S15', 'Assembly', 'cq_dem_vay', nha='street', gio='night', lit=4)
    s.put('HOLM', 620, 1, hold={'n': 'HC-PRP-974'})
    s.put('JONAS', 950, -1)
    s.place('Assembly')
    s.tell(['On the 20th of March, before it was light, lorries stopped in front of certain houses. One window lit up, and then another. You could tell from the windows where the teachers lived.', 'They took more than a thousand of them that day, all over Norway.'], 'WS', at=(900, 580, 1.08), cam=SLIDE, sfx=[(1., TRUCK, 0)])
    s.talk(('JONAS', 'You have forgotten your hat.', dict(emo='worried', to='HOLM')),
           ('HOLM', 'You keep it. Then I shall have to come back for it.', dict(emo='calm', to='JONAS', wait=.6, post=1.3)), wide=None)
    s.amb(TRUCK, -4).amb(WIND, -6)
    s.music(LOW, -5, fade_in=1.)
    return s.cut('lights')


def s16():
    s = kitchen('S16', 'Absent', 'cq_som_mai')
    s.put('GRETA', 900, 1)
    s.put('NILS', 1160, -1)
    s.put('LARS', 1330, -1)
    s.put('KID1', 1470, -1)
    s.place('Absence')
    s.tell('In the kitchen that morning, nobody was peeling anything. Greta called the register, because it was a school day.', 'WS', at=(1100, 640, 1.35), cam=PUSH)
    s.talk(('GRETA', 'Mr Holm.', dict(emo='firm', to='NILS')),
           ('NILS', 'Absent.', dict(emo='sad', to='GRETA', wait=.8)),
           ('GRETA', 'Has he got a note?', dict(emo='tears', to='NILS', wait=.7, post=.8)),
           ('NILS', "It's her. That Ingrid. Her father typed the list. Everybody says so.", dict(emo='angry', to='GRETA', post=1.)), wide=None)
    s.amb(CLOCK, -3)
    s.music(SAD, -6, t0='S2', fade_in=1.)
    return s


def s17():
    s = village('S17', 'Religious education', 'ww1_ben_cang', nha='church')
    s.put('INGRID', 860, 1)
    s.put('DAHL', 660, 1)
    s.put('GRETA', 1160, -1)
    s.put('NILS', 1330, -1)
    s.put('LARS', 1470, -1)
    s.crowd(['HC-CHR-012', 'HC-CHR-040', 'HC-CHR-097', 'HC-CHR-105', 'HC-CHR-057'], 6, 1560, 1920, 850, 890, ['HC-MOT-016', 'HC-MOT-002'], faces=-1, seed=3, emo=['HC-MOT-063', 'HC-MOT-061'], dim=.15, s0=.9)
    s.place('Religious education')
    s.prop('HC-PRP-098', 1080, 830, z=60, scale=2.4, t0=0, t1='S1')
    s.tell('That winter, people wore a paper clip on their coats. It meant: we are holding together.', 'AT', at=(1080, 610, 2.7), sfx=[(.5, BELL, 0)], do=[(0, q, 'hide') for q in ('GRETA', 'INGRID')])
    s.tell('It was a joke, and it was not a joke. On Sunday, Ingrid came to church with one on her coat too.', 'WS', at=(1080, 620, 1.2), cam=PUSH, do=[(0, q, 'show') for q in ('GRETA', 'INGRID')])
    s.talk(('GRETA', 'Take that off. It is not jewellery.', dict(emo='angry', to='INGRID')),
           ('INGRID', 'I know what it is for.', dict(emo='sad', to='GRETA', wait=.5)),
           ('GRETA', 'You know an awful lot, you do.', dict(emo='angry', to='INGRID', post=.4)), wide=None)
    s.tell('She did know an awful lot. That was the worst of it. She could have cleared her name with one sentence. She put the paper clip in her pocket.', 'CU', on='INGRID', do=[(2., 'INGRID', 'emo', 'HC-MOT-055'), (6., 'INGRID', 'look', (860, 900)), (6.4, 'INGRID', 'gesture', 'HC-MOT-035')], post=1.2)
    s.amb(WIND, -5)
    s.music(HYMN, -5, t0='S2', fade_in=2.)
    return s


def s18():
    s = kitchen('S18', 'General science', 'ww1_lan_dem', hoc=False)
    s.put('JONAS', 760, 1)
    s.put('GRETA', 1010, -1)
    s.put('NILS', 1160, -1, hold={'n': SHUT})
    s.put('LARS', 1310, -1)
    s.place('General science')
    s.tell("At the end of March it turned cold again, and there was no wood left. Jonas sent Nils to fetch the last log, the one behind the shed.", 'WS', at=(1000, 640, 1.35), cam=PUSH)
    s.talk(('NILS', "It's too light. Listen. It's got something in it.", dict(emo='surprised', to='JONAS', post=.5)), wide=None)
    s.shot('AT', at=(1100, 750, 4.), dur=2., do=[(.6, 'NILS', 'hold', {'n': OPEN})], sfx=[(.6, CHISEL, 0)])
    s.shot('MCU', on='GRETA', lines=[('GRETA', "It's a list. Mr Holm. Mr Berg. Seven names.", dict(wait=.5)), ('GRETA', "They are coming for the teachers. Tell them not to sleep at home.", dict(wait=.6, tone='quiet'))], do=[(0, 'GRETA', 'hold', {'n': 'HC-PRP-002'}), (0, 'GRETA', 'look', (980, 720)), ('L1', 'GRETA', 'emo', 'HC-MOT-059')], post=.9)
    s.shot('MCU', on='JONAS', lines=[('JONAS', 'She has put the date on it. The 27th of February. Three weeks before they came.', dict(wait=.5))], do=[(0, 'JONAS', 'look', 'GRETA'), ('L0', 'JONAS', 'emo', 'HC-MOT-054')], post=.7)
    s.shot('CU', on='GRETA', lines=[('GRETA', 'She told me to burn it first.', dict(wait=.8, tone='quiet'))], do=[(0, 'GRETA', 'emo', 'HC-MOT-055'), (0, 'GRETA', 'look', None)], post=.8)
    s.shot('MCU', on='JONAS', lines=[('JONAS', 'To burn it, you have to pick it up. And when you pick it up, you feel that it is hollow. She had thought of everything.', dict(wait=.4)), ('JONAS', 'Everything except us.', dict(wait=.6))], do=[(0, 'JONAS', 'look', (1160, 700)), ('L1', 'JONAS', 'look', 'GRETA')], post=1.4)
    s.amb(FIRE, -5)
    s.music(SAD, -4, t0='S3', fade_in=1.5)
    return s


def s19():
    s = village('S19', 'Handing in', 'ww1_ben_cang', nha='street')
    s.put('DAHL', 760, 1)
    s.put('GRETA', 1080, -1, hold={'n': SHUT})
    s.put('NILS', 1230, -1)
    s.put('LARS', 1360, -1)
    s.put('KID2', 1490, -1)
    s.place('Handing in')
    s.tell("They went to Ingrid's house to say sorry. They got as far as the step. Then they saw that they couldn't say it. If they said it out loud, she would be the next name on a list.", 'WS', at=(1060, 620, 1.25), cam=PUSH)
    s.talk(('GRETA', 'We have... brought back your log, sir.', dict(emo='afraid', to='DAHL')),
           ('DAHL', 'What log? I have never seen a log like that.', dict(emo='firm', to='GRETA', wait=.7, post=.6)),
           ('DAHL', 'Burn it. And do not let anybody see that it is hollow.', dict(emo='worried', to='GRETA', wait=.6, tone='quiet', frame='CU', post=1.3)), wide=None)
    s.amb(WIND, -4).amb(TYPE, -12, t1='S1')
    s.music(LOW, -7, t0='S1', fade_in=1.)
    return s.cut('match')


def quay(id, title, look, **o):
    return S(id, title, 'HC-BG-097', look, 'yard', bg_opts=o)


def s20():
    s = quay('S20', 'History', 'cq_dem_vay')
    s.put('HOLM', 1420, -1, y=800, z=-3, hold={'n': 'HC-PRP-974'})
    s.put('GRETA', 640, 1)
    s.put('NILS', 800, 1)
    s.put('LARS', 930, 1)
    s.put('INGRID', 170, 1)
    s.crowd(['HC-CHR-012', 'HC-CHR-040', 'HC-CHR-097', 'HC-CHR-105', 'HC-CHR-057', 'HC-CHR-010'], 8, 600, 1080, 846, 872, ['HC-MOT-016', 'HC-MOT-003'], faces=1, seed=12, emo=['HC-MOT-054', 'HC-MOT-063'], dim=.3, s0=.88)
    s.place('History')
    s.tell(['In April about six hundred and fifty of the teachers were sent north by ship, to do hard labour beyond the Arctic Circle.', 'The people on the quay were not allowed to shout. So they sang.'], 'WS', at=(960, 560, 1.05), cam=SLIDE)
    s.talk(('HOLM', 'Who is that singing flat, in the third row?', dict(emo='firm', to='NILS')),
           ('NILS', 'Me, sir!', dict(emo='tears', to='HOLM')),
           ('HOLM', 'Keep it up. I shall need something to find my way home by.', dict(emo='HC-MOT-238', to='NILS', post=.8)), wide=None, over=False)
    s.tell('Greta saw Ingrid, standing on her own behind the crates. She started to walk towards her. Ingrid shook her head. Her father was watching.', 'WS', at=(450, 650, 1.6), do=[(0, 'GRETA', 'face', -1), (1.6, 'GRETA', 'move', 420, dict(dur=1.8, gait='HC-MOT-018')), (4.4, 'INGRID', 'gesture', 'HC-MOT-037'), (0, 'INGRID', 'look', 'GRETA')], post=1.)
    s.amb(SEA, -4).amb('HC-SFX-031', -8)
    s.music(HYMN, -1, fade_in=1.5)
    return s.cut('wave')


def s21():
    s = school('S21', 'Private study', 'cq_ngay_gio', lua=False)
    s.seat('GRETA', 760)
    s.seat('NILS', 900)
    s.seat('LARS', 1040)
    s.seat('INGRID', 1430)
    s.prop('HC-PRP-006', 1285, 898, z=3, scale=1.25)
    for i, (x, y) in enumerate(((1250, 788), (1322, 788), (1286, 768))):
        s.prop('HC-PRP-097', x, y, z=4 + i, scale=.33, held=False, mo=0., bun=0.)
    s.place('Private study')
    s.tell(["School opened again without the men, and the children taught each other. They still could not be seen talking to Ingrid. But every morning there was something on her desk.", 'It was a small log, sanded smooth. Nobody ever said whose it was. By June she had a whole row of them.'], 'WS', at=(1080, 610, 1.2), cam=PUSH, do=[(5., 'INGRID', 'look', (1285, 780)), (6., 'INGRID', 'emo', 'HC-MOT-052')])
    s.talk(('NILS', 'It is boiling hot. Who would give somebody firewood in the summer?', dict(emo='doubt', to='GRETA')),
           ('GRETA', 'Be quiet, Nils.', dict(emo='firm', to='NILS')),
           ('INGRID', 'It will keep.', dict(emo='HC-MOT-238', to='GRETA', wait=.7, post=1.)), wide=None, over=False)
    s.amb('HC-SFX-112', -4)
    s.music(HYMN, -6, t0='S1', fade_in=1.5)
    return s.cut('page')


def s22():
    s = S('S22', 'Dictation', 'HC-BG-107', 'med_lang_chieu', 'room', bg_opts=dict(thap_nien=1944, gio='sang'))
    s.prop('HC-PRP-154', 1250, z=4, scale=.8, go=0.)
    s.put('DAHL', 1410, -1)
    s.put('INGRID', 860, 1)
    s.place('Dictation')
    s.tell('In the autumn, Ingrid\'s father asked her a question. He asked it without looking at her.', 'WS', at=(1100, 620, 1.35), cam=PUSH, do=[(0, 'DAHL', 'look', (1250, 700))])
    s.talk(('DAHL', 'That list. Where did you find it?', dict(emo='worried', to='INGRID', tone='quiet', do=[(0, 'DAHL', 'look', (1250, 700))])),
           ('INGRID', 'On the table. Where you left it.', dict(emo='worried', to='DAHL')),
           ('DAHL', 'I must have forgotten to lock it away.', dict(emo='sad', to='INGRID', wait=.6)),
           ('INGRID', 'You never forget to lock things away.', dict(emo='doubt', to='DAHL', wait=.8, post=.8)),
           ('DAHL', 'No. I never do.', dict(emo='HC-MOT-238', to='INGRID', frame='CU', wait=.8, post=1.5)), wide=None)
    s.prop('HC-PRP-975', 860, 880, z=40, scale=2.4, door=1, t0='S6')
    s.tell('That evening she took out her drawing of the house, and gave it a door.', 'AT', at=(860, 755, 2.9), do=[(0, 'INGRID', 'hide')], sfx=[(2.4, PENCIL, 2)], post=1.4)
    s.amb(CLOCK, -5)
    s.music(SAD, -4, t0='S3', fade_in=2.)
    return s.cut('page')


def s23():
    s = quay('S23', 'Counting', 'ww1_binh_minh', gio='sang')
    s.put('HOLM', 1230, -1, hold={'n': 'HC-PRP-974'})
    s.put('JONAS', 880, 1)
    s.put('BERG', 1500, -1)
    s.put('NILS', 700, 1)
    s.crowd(['HC-CHR-012', 'HC-CHR-040', 'HC-CHR-097', 'HC-CHR-105', 'HC-CHR-057'], 6, 200, 620, 850, 886, ['HC-MOT-016'], faces=1, seed=21, emo=['HC-MOT-053', 'HC-MOT-062'], dim=.2, s0=.9)
    s.place('Counting')
    s.tell(["They had not given in. In November, the government did. It sent the teachers home, and nobody ever mentioned the new organisation again.", 'The children stood on the quay and counted them as they came off. They got as far as the hat.'], 'WS', at=(980, 600, 1.15), cam=CRANE_DOWN)
    s.talk(('JONAS', "Here's your hat. I have been wearing it. It's too big.", dict(emo='HC-MOT-238', to='HOLM')),
           ('HOLM', 'I teach geography. There is a great deal to fit in.', dict(emo='smile', to='JONAS', wait=.4, post=.6)),
           ('BERG', 'My baby is standing up! She was eleven weeks old! Who taught her to stand up?', dict(emo='HC-MOT-238', to='JONAS')),
           ('JONAS', 'You have been away for eight months, sir. She got bored with waiting.', dict(emo='tender', to='BERG', wait=.4, post=.9)), wide=None, over=False)
    s.amb(SEA, -5).amb('HC-SFX-111', -5)
    s.music(HYMN, -3, fade_in=1.5)
    return s.cut('wave')


def s24():
    s = class_(school('S24', 'Corrections', 'ww1_van_phong'))
    s.place('Corrections')
    s.tell('On his first morning back, Greta stood up in front of everybody.', 'WS', at=(930, 600, 1.15), cam=PUSH, do=[(1.4, 'GRETA', 'base', 'HC-MOT-002')])
    s.talk(('GRETA', 'It was my fault, sir. There was a warning, and I threw it behind the shed. If I had opened it, you could have run away.', dict(emo='tears', to='HOLM', post=.8)),
           ('HOLM', 'I had been warned already.', dict(emo='tender', to='GRETA', wait=.8)),
           ('GRETA', 'Who by?', dict(emo='surprised', to='HOLM', wait=.4, post=.4)),
           ('HOLM', 'By a cat. In very large boots.', dict(emo='HC-MOT-238', to='INGRID', wait=.7, post=1.2)), wide=None)
    s.amb(FIRE, -4)
    s.music(CLUE, -7, t0='S3', fade_in=1.)
    return s.cut('ripple')


def s25():
    s = kitchen('S25', 'The night before', 'cq_dem_vay', hoc=False)
    s.put('HOLM', 1230, -1)
    s.put('INGRID', 920, 1)
    s.prop('HC-PRP-974', 1400, z=-3)
    s.tell('The 19th of March again. When nobody had read her letter, she had walked across town in the dark, to say it herself.', 'WS', at=(1080, 640, 1.4), cam=PUSH, sfx=[(.3, KNOCK, 0)])
    s.talk(('INGRID', 'They are coming tomorrow. You have to go. Now.', dict(emo='afraid', to='HOLM', tone='quiet')),
           ('HOLM', 'How many names are there?', dict(emo='calm', to='INGRID', tone='quiet', wait=.5)),
           ('INGRID', 'Seven.', dict(emo='worried', to='HOLM', tone='quiet')),
           ('HOLM', 'Then they will want seven men. If I am not here, they will find somebody else to be me.', dict(emo='sad', to='INGRID', wait=.7, post=.9)),
           ('HOLM', 'You must not tell anybody that you came. Not even your friends.', dict(emo='worried', to='INGRID')),
           ('INGRID', "I haven't got any friends.", dict(emo='sad', to='HOLM', wait=.6, post=1.)),
           ('HOLM', 'You will have. It may take them a little while. They are not quick readers.', dict(emo='tender', to='INGRID', wait=.7, post=1.3)), wide=None)
    s.amb(CLOCK, -5).amb(WIND, -7)
    s.music(SAD, -4, fade_in=2.)
    return s.cut('ripple')


def s26():
    s = class_(school('S26', 'Comprehension', 'ww1_van_phong'))
    s.place('Comprehension')
    s.tell('For eight months the whole town had thought that she was on the other side. She had let them think it.', 'CU', on='INGRID', do=[(0, 'INGRID', 'look', (1430, 900)), (3., 'INGRID', 'look', 'GRETA')], post=.5)
    s.talk(('NILS', 'But she never said anything!', dict(emo='surprised', to='HOLM')),
           ('HOLM', 'Did any of you ask her?', dict(emo='calm', to='NILS', wait=.5)),
           ('NILS', 'No, sir.', dict(emo='HC-MOT-227', to='HOLM', wait=1., post=.4)),
           ('HOLM', 'Then she has not told you a lie. You have just not done your homework.', dict(emo='tender', to='NILS', wait=.5, post=1.)), wide=None)
    s.amb(FIRE, -4)
    return s


def s27():
    s = class_(school('S27', 'Register', 'med_lang_chieu'))
    s.place('Register')
    s.tell('Greta opened her register, and turned back to a page from the winter. She read the whole thing out again.', 'WS', at=(930, 600, 1.15), cam=PUSH, do=[(0, 'GRETA', 'base', 'HC-MOT-002'), (.6, 'GRETA', 'hold', {'n': 'HC-PRP-002'})])
    s.shot('MCU', on='GRETA', lines=[('GRETA', '27th of February. Firewood. Lars, one. Nils, one.', dict(wait=.3)), ('GRETA', 'Ingrid Dahl.', dict(wait=1.1))], do=[(0, 'GRETA', 'look', (860, 740)), ('L1', 'GRETA', 'emo', 'HC-MOT-055'), ('L1', 'GRETA', 'face', 1), ('L1', 'GRETA', 'look', 'INGRID')], post=.7)
    s.shot('CU', on='INGRID', lines=[('INGRID', 'Here.', dict(wait=1., tone='quiet')), ('INGRID', 'One. It has to be burned first.', dict(wait=.8))], do=[(0, 'INGRID', 'look', 'GRETA'), (0, 'INGRID', 'emo', 'HC-MOT-055'), ('L1', 'INGRID', 'emo', 'HC-MOT-238')], post=1.4)
    s.amb(FIRE, -4)
    s.music(HYMN, -4, t0='S1', fade_in=2.)
    return s.cut('match')


def s28():
    s = school('S28', 'Home time', 'med_lang_chieu')
    s.put('JONAS', 1450, 1, 'HC-MOT-159')
    s.seat('INGRID', 1170, -1)
    s.seat('GRETA', 1010, 1)
    s.seat('NILS', 1310, -1)
    s.seat('LARS', 860, 1)
    s.put('HOLM', 560, 1)
    s.talk(('NILS', 'Can I sit here? And can I carry the next one? Is it heavy?', dict(emo='smile', to='INGRID')),
           ('INGRID', 'This time it is solid.', dict(emo='smile', to='NILS', wait=.6, post=.9)), wide='MS')
    s.tell('Nobody made a speech. The three empty places next to Ingrid were simply not empty any more. Old Jonas put a small log in the stove, sanded smooth. And they went on with geography.', 'WS', at=(960, 590, 1.1), cam=CRANE_UP, wait=.6, do=[(6., 'JONAS', 'gesture', 'HC-MOT-028')], post=7.2)
    s.text('THE END', 'E-5', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-4.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb(FIRE, -4)
    return s


def film():
    return make('WW2-06', 'Burn This One First', [globals()[f's{n}']() for n in range(1, 29)], voices=V,
                names=dict(HOLM='Mr Holm', BERG='Mr Berg', JONAS='Old Jonas', DAHL='Mr Dahl', CLERK='Clerk', CLERK2='Clerk'),
                score=[dict(id=END, t0='S28', t1='S28e', gain=0, fade_in=1.5, fade_out=3.)],
                chapters=[('One log', 'S1'), ('A letter that says no', 'S2'), ('A shortage of fuel', 'S5'), ('One log each', 'S7'), ('School in the kitchen', 'S10'), ('The 20th of March', 'S15'), ('The last log', 'S18'), ('A song on the quay', 'S20'), ('Corrections', 'S24')])


THUMB = dict(scene='S1', at=7.9, text='BURN|IT FIRST', side='left', zoom=1.15, dx=140, dy=0)
SEO = dict(
    title='She Told the Class to Burn Her Log First. Nobody Did. Norway, 1942',
    alt_titles=['The Teachers Said No | An Animated Story from Occupied Norway', 'Her Father Typed the List. She Brought One Log to School.'],
    description="""Norway, February 1942. The new government closes every school in the country because of a shortage of fuel, in a land that is mostly forest. So the children bring the fuel themselves, one log each. The last girl in the line asks for only one thing: burn mine first.

Nobody listens to Ingrid Dahl. Everybody knows who her father works for.

Burn This One First is an animated short film about the winter when Norway's teachers said no. It is told as a school timetable, from Reading to Home Time. The town, the children, the log and the list are fictional. The history is real: teachers were ordered into a new organisation in February 1942, and thousands refused in writing. Schools were closed for a month with a shortage of fuel as the reason. About two hundred thousand parents sent letters of protest, and lessons went on in private houses. On the 20th of March about eleven hundred teachers were arrested, and some six hundred and fifty were sent to forced labour in the far north. They were home again by November. People really did wear paper clips.

A quiet film with a dry sense of humour. No battle scenes, no blood.

New animated history stories on this channel.""",
    keywords=['norway ww2', 'norwegian teachers 1942', 'norwegian resistance', 'occupied norway', 'kirkenes', 'ww2 story', 'world war 2 animation', 'animated short film', 'stickman animation', 'emotional short film', 'untold history', 'animated history', 'story with a twist'],
    hashtags=['#WW2', '#Norway', '#AnimatedShortFilm', '#History'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='When did you first guess what was special about the log?')
