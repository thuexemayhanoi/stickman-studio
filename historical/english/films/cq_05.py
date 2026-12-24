"""One Word Wrong. English film from historical/films/CQ-05.film.txt."""
import math
import random

from ...assets.prp.kit_a_prpa import thang as upright
from ...core.registry import asset, get
from ..kit import CRANE_DOWN, PULL, PUSH, SLIDE, Sc, film as make
from .cq_01 import CAN, respell


def pick(id, base, kieu, drop=(), era='CQ'):
    """One figure out of a character set, as a character of its own. drop: names of the parts to leave out (a mallet, a raised hand)."""
    @asset(id, f'{base} figure {kieu}', era=era, basis=f'figure {kieu} of {base}')
    def spec():
        d = dict(get(base)(kieu=kieu))
        d['wear'] = [w for w in d['wear'] if getattr(w[1], '__name__', '') not in drop]
        return d
    return id


LAD, GIRL, MIAN = pick('HC-CHR-970', 'HC-CHR-153', 0), pick('HC-CHR-971', 'HC-CHR-047', 1, ('gay', 'dat_tay')), pick('HC-CHR-972', 'HC-CHR-047', 4, ('vo_go', 'dat_tay'))
GUO, NIU_S, NIU, NIU_F = pick('HC-CHR-973', 'HC-CHR-054', 0), pick('HC-CHR-974', 'HC-CHR-159', 0), pick('HC-CHR-975', 'HC-CHR-159', 0, ('ngu_dung',)), pick('HC-CHR-976', 'HC-CHR-159', 0, ('ngu_dung', 'dat_tay', 'gay'))
YIN, DUCK, DOT = pick('HC-CHR-977', 'HC-CHR-055', 0), pick('HC-CHR-978', 'HC-CHR-055', 2), pick('HC-CHR-979', 'HC-CHR-055', 5)
SCH1, SCH2, SCH3 = pick('HC-CHR-980', 'HC-CHR-054', 4), pick('HC-CHR-981', 'HC-CHR-054', 3), pick('HC-CHR-982', 'HC-CHR-054', 6)
FARMER, MUSIC, WIFE, FATHER = pick('HC-CHR-983', 'HC-CHR-061', 1), 'HC-CHR-046', pick('HC-CHR-984', 'HC-CHR-045', 10), pick('HC-CHR-985', 'HC-CHR-045', 5)
JI, BUTCHER, MUM, CLERK, GUARD = 'HC-CHR-053', 'HC-CHR-020', 'HC-CHR-023', 'HC-CHR-056', 'HC-CHR-049'
V = dict(JI='EN-02', LAD='EN-29', MIAN='EN-17', GIRL='EN-33', GUO='EN-05', NIU='EN-06', YIN='EN-27', DOT='EN-28', MUM='EN-21', FARMER='EN-09', MUSIC='EN-14', BUTCHER='EN-12', DUCK='EN-16', SCH1='EN-10', SCH2='EN-15', CLERK='EN-08', WIFE='EN-31')
TALLY, WIND, NIGHT, CROWD, MARKET, LAUGH, FROGS, BIRDS, ROOM, LAMP, BRUSH, INK = (f'HC-SFX-{n:03d}' for n in (23, 36, 28, 31, 158, 154, 107, 41, 179, 141, 122, 123))
CLOTH, KNOCK, HEART, STEPS, WHEELS, COINS, SIGH, DUCKS, HOLLOW, WOOD, POT, COUGH = (f'HC-SFX-{n:03d}' for n in (40, 46, 60, 38, 168, 148, 156, 131, 27, 45, 33, 157))
FUN, LOWT, EMPTY, LINK, LOSS, CLOSE, OPEN = (f'HC-MUS-{n:03d}' for n in (25, 19, 20, 78, 75, 80, 18))
SAY = {'Ji': 'Jee', 'Mian': 'Myen', 'Guo': 'Gwo', 'Niu': 'Nyoh', 'Qin': 'Chin', 'Lu Buwei': 'Loo Boo-way', 'Xianyang': 'Shen-yahng'}

GLYPH = [[(-14, -150), (10, -128)], [(-128, -74), (-120, -104), (118, -108), (108, -66)], [(-150, -4), (146, -14)], [(30, -92), (-18, 20), (-122, 138)], [(-66, 26), (0, 74), (62, 118), (112, 134)]]
TAIL = [(112, 134), (156, 140), (186, 118), (184, 84), (158, 72), (138, 88), (146, 106)]
OTHER = [[(-10, -150), (12, -126)], [(-126, -76), (-118, -106), (116, -108), (106, -70)], [(-96, -20), (92, -26)], [(-2, -60), (-6, 128)], [(-140, 60), (138, 50)], [(-70, 130), (74, 122)]]


def _part(p, u):
    """First part u (0..1) of a polyline."""
    if u >= 1:
        return p
    n = [math.dist(a, b) for a, b in zip(p, p[1:])]
    left, out = sum(n) * max(0., u), [p[0]]
    for a, b, d in zip(p, p[1:], n):
        if left <= d:
            k = left / d if d else 0
            return out + [(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)]
        out.append(b)
        left -= d
    return out


def _word(g, x, y, k, c, w, strokes=GLYPH, t0=None, dt=.32, tail=1., alpha=1.):
    """An invented word. t0: second at which writing begins (None = already there). tail: how much of the curl is there."""
    todo = [*strokes] + ([TAIL] if strokes is GLYPH else [])
    for i, p in enumerate(todo):
        u = 1. if t0 is None else (g.t - t0) / dt - i
        if p is TAIL:
            u = min(u, tail)
        if u > 0:
            q = [(x + a * k, y + b * k) for a, b in _part(p, min(1., u))]
            if len(q) > 1:
                g.curve(q, w * (.8 if p is TAIL else 1.), c, alpha)


@asset('HC-PRP-995', 'The word, very close: on bamboo, in sand, on a palm', era='CQ', basis='invented strokes, no real character; full-frame insert')
def word(g, nen='tre', t0=None, dot=False, fix=None, wipe=None):
    """nen: tre | cat | tay. t0: second at which it is written. dot: red mark beside it. fix: second at which the tail is pulled round. wipe: second at which the first word is rubbed out (sand)."""
    r = random.Random(nen)
    if nen == 'tre':
        g.poly([(-1100, -620), (1100, -620), (1100, 620), (-1100, 620)], '#3a2a18', outline=False)
        for i in range(-3, 4):
            x = i * 318
            c = '#d8b870' if i == 0 else '#b1904f'
            g.poly([(x - 148, -640), (x + 148, -640), (x + 145, 640), (x - 150, 640)], c)
            g.line([(x - 118, -640), (x - 122, 640)], 12, '#f2dfa4', .45 if i == 0 else .2)
            for j in range(4):
                xx = x + r.uniform(-120, 120)
                g.curve([(xx, -640), (xx + 6, -100), (xx - 4, 640)], 2.4, '#7a5a28', .35)
            if i:
                for y in (-430, 0, 430):
                    for _ in range(4):
                        a = r.choice((0, 90, 55, -50)) * math.pi / 180
                        q, z, d = x + r.uniform(-40, 40), y + r.uniform(-90, 90), r.uniform(40, 80)
                        g.line([(q - d * math.cos(a), z - d * math.sin(a)), (q + d * math.cos(a), z + d * math.sin(a))], 15, '#2a1c10', .34)
        g.glow(0, 0, 620, '#ffe2a0', .30)
        for y in (-300, 300):
            g.line([(-1100, y - 6), (1100, y + 6)], 20, '#7a3426', .95)
            g.line([(-1100, y - 11), (1100, y + 1)], 5, '#c06a4c', .7)
        _word(g, -14, 0, .72, '#20150c', 21, t0=t0)
        if dot:
            u = max(0., min(1., (g.t - dot) / .2))
            if u > 0:
                g.ellipse(98, -168, 20 * u, 18 * u, '#c23a26', outline=False)
    elif nen == 'cat':
        g.poly([(-1100, -620), (1100, -620), (1100, 620), (-1100, 620)], '#c9a56c', outline=False)
        for _ in range(420):
            x, y = r.uniform(-1080, 1080), r.uniform(-600, 600)
            g.ellipse(x, y, r.uniform(2, 6), r.uniform(1.5, 4), r.choice(('#8f6d3e', '#f0d59c', '#6f532f')), outline=False, alpha=.5)
        g.glow(-300, -300, 900, '#fff0c0', .35)
        if wipe is None or g.t < wipe + .5:
            a = 1. if wipe is None else max(0., 1 - (g.t - wipe) / .5)
            _word(g, 6, 8, 1.9, '#f3dcaa', 40, OTHER, None if wipe is None else .2, .28, alpha=.7 * a)
            _word(g, 0, 0, 1.9, '#6d4c26', 34, OTHER, None if wipe is None else .2, .28, alpha=a)
        if wipe is not None and g.t > wipe:
            for i in range(9):
                y = -330 + i * 80
                g.curve([(-420, y), (-60, y - 26), (400, y + 8)], 26, '#d9b87e', .35)
            _word(g, 6, 8, 1.9, '#f3dcaa', 40, t0=wipe + .8, dt=.42, alpha=.7)
            _word(g, 0, 0, 1.9, '#6d4c26', 34, t0=wipe + .8, dt=.42)
    else:
        g.poly([(-1100, -620), (1100, -620), (1100, 620), (-1100, 620)], '#3b2a20', outline=False)
        g.glow(0, 0, 1000, '#c98a4a', .25)
        for x, y, w0, w1, a in ((-250, -640, 92, 104, -8), (-86, -700, 98, 110, -2), (88, -690, 96, 108, 3), (244, -610, 82, 96, 9)):
            g.limb([(x + a * 9, y), (x * .9, -190)], w0 * 1.5, w1 * 1.55, '#e3b488')
        g.limb([(-640, -60), (-430, 70), (-230, 250)], 120, 210, '#e3b488')
        g.poly([(-330, -230), (-120, -262), (120, -262), (322, -226), (360, 60), (300, 330), (210, 640), (-230, 640), (-330, 330), (-372, 40)], '#e3b488', smooth=True)
        for p in ([(-300, -90), (-60, -150), (200, -130), (330, -160)], [(-330, 30), (-60, -30), (190, 40), (300, 110)], [(-190, -20), (-240, 180), (-150, 420)]):
            g.curve(p, 8, '#a8714a', .55)
        f = fix is not None
        u = 0. if not f else max(0., min(1., (g.t - fix) / 1.3))
        _word(g, 0, 90, 1.25, '#241a14', 27, t0=t0, tail=(.24 + .76 * u) if f else 1., alpha=.92)
        if t0 is None and not f:
            g.line([(-120, 230), (-40, 262)], 30, '#241a14', .14)


@asset('HC-PRP-996', 'Ball of red cord that rolls', era='CQ', basis='cord for binding bamboo slips')
def ball(g, x1=0., t0=0., dur=3.):
    """Rolls from the origin to x1, leaving its cord on the floor."""
    u = max(0., min(1., (g.t - t0) / dur)) if x1 else 0.
    u = 1 - (1 - u) ** 2
    x = x1 * u
    if u > 0:
        n = 14
        g.curve([(x * i / n, 1 + 4 * math.sin(i * 1.7)) for i in range(n + 1)], 3.6, '#8f2f22', .95)
    g.ellipse(x, 2, 26, 6, '#1a120c', outline=False, alpha=.35)
    with g.at(x, -22, math.degrees(x / 22.), 1.):
        g.ellipse(0, 0, 23, 22, '#b5432f')
        for a in range(0, 180, 30):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            g.curve([(-20 * c, -20 * s), (7 * s, -7 * c), (20 * c, 20 * s)], 2.6, '#6e2318', .8)


@asset('HC-PRP-997', 'The gold chest, hanging from one hand', era='CQ', basis='HC-PRP-049 set down, with a rope sling', w=216, h=240, held=True)
def slung(g, held=True):
    with upright(g, 0., held):
        for x in (-70, 70):
            g.line([(0, 0), (x, 58)], 6, '#c9a86a')
        with g.at(0, 158, scale=.92):
            get('HC-PRP-049')(g, treo=False)


@asset('HC-PRP-998', 'Ladder leaning on the wall', era='CQ', basis='two poles and tied rungs')
def ladder(g, h=430., nga=46.):
    for x in (-34, 34):
        g.limb([(x, 0), (x + nga, -h)], 13, 11, '#9a7444')
    for i in range(1, 9):
        y = -h * i / 9.
        k = nga * i / 9.
        g.line([(-42 + k, y), (42 + k, y - 2)], 9, '#7d5a32')


def gate(id, title, look='cq_som_mai', troi='sang', **o):
    return Sc(id, title, 'HC-BG-040', look, 'yard', bg_opts=dict(troi=troi, **o))


def screen(id, title, look='cq_ngay_gio', troi='chieu', bong=1, **o):
    return Sc(id, title, 'HC-BG-041', look, 'room', bg_opts=dict(troi=troi, bong=bong, **o))


def s1():
    s = gate('S1', 'A thousand pieces of gold')
    s.who('GUO', GUO, 960, -1, 'HC-MOT-024', V['GUO'])
    s.who('NIU', NIU_S, 1500, -1, 'stand', None)
    s.who('YIN', YIN, 620, 1, 'stand', V['YIN'])
    s.who('BUTCHER', BUTCHER, 400, 1, 'stand', None, z=-6)
    s.who('WIFE', WIFE, 230, 1, 'stand', None, z=-8)
    s.tell(['Xianyang, the capital of Qin, 239 BC. The most powerful man in the country has just hung a book on the market gate.', 'Next to it, he has hung a thousand pieces of gold.'], 'WS', on=['YIN', 'NIU'], cam=CRANE_DOWN, wait=.5, do=[(0, 'YIN', 'look', (1120, 420)), (3., 'YIN', 'look', (1620, 240)), (.5, 'GUO', 'look', (1120, 420))], sfx=[(.1, TALLY, 3)], post=.3)
    s.shot('MLS', on=['YIN', 'GUO'], lines=[('GUO', 'Two hundred thousand words! Whoever can add one, or take one away, may have the gold!', dict(wait=.3, tone='shout'))], do=[(0, 'GUO', 'look', 'YIN'), ('L0', 'GUO', 'gesture', 'HC-MOT-073')])
    s.shot('MCU', on='YIN', lines=[('YIN', 'And if you can\'t read? Are you allowed to look at it?', dict(wait=.2))], do=[(0, 'YIN', 'look', 'GUO')])
    s.shot('MCU', on='GUO', lines=[('GUO', '... You may look.', dict(wait=.6))], do=[(0, 'GUO', 'look', 'YIN'), ('L0', 'GUO', 'emo', 'HC-MOT-061')], post=.5)
    s.tell(['Everybody in the market looked. Everybody in the market found a mistake. And for forty days, nobody said a word.', 'This is the story of one word. And of the only person who did not want it corrected.'], 'WS', on=['WIFE', 'NIU'], cam=PULL, wait=.3, do=[(0, 'GUO', 'move', 1150, dict(dur=3., gait='HC-MOT-024')), (0, 'YIN', 'look', (1120, 420)), (0, 'WIFE', 'look', (1120, 420)), (0, 'BUTCHER', 'look', (1120, 420))], post=1.)
    s.text('ONE WORD WRONG', 'S4+6.2', 'E', y=790, size=100, spacing=8, plate=.6)
    s.text('A story from ancient China', 'S4+6.6', 'E', y=870, size=46, c='#fff4dc')
    s.amb(MARKET, -5).amb(TALLY, -12)
    s.music(FUN, -5, t0='S1', fade_in=1.)
    return s.cut('rice')


def s2():
    s = gate('S2', 'At rest')
    s.who('JI', JI, 560, -1, 'stand', V['JI'])
    s.who('MUM', MUM, 300, 1, 'stand', V['MUM'])
    s.who('YIN', YIN, 850, -1, 'stand', V['YIN'])
    s.shot('MS', on=['MUM', 'YIN'], lines=[('MUM', 'Write to my son. Say that everybody at home is at peace.', dict(wait=.6))], do=[(0, 'MUM', 'look', 'JI'), (0, 'JI', 'look', 'MUM'), (0, 'YIN', 'look', 'JI')])
    s.shot('MCU', on='JI', lines=[('JI', 'Everybody at home... is at rest. Done.', dict(wait=.5))], do=[(0, 'JI', 'look', (500, 760)), ('L0e', 'JI', 'look', 'MUM'), (0, 'JI', 'gesture', 'HC-MOT-031')], sfx=[(.4, BRUSH, 2)])
    s.shot('MCU', on='MUM', lines=[('MUM', 'At rest? He\'ll think we\'re dead!', dict(wait=.2))], do=[(0, 'MUM', 'look', 'JI'), ('L0', 'MUM', 'emo', 'HC-MOT-059')])
    s.shot('MS', on=['JI', 'YIN'], lines=[('YIN', 'Leave him, dear. Ten years he\'s been doing that. He can\'t write peace. If he tries, he sneezes.', dict(wait=.4))], do=[(0, 'YIN', 'look', 'MUM'), (0, 'JI', 'look', 'YIN'), ('L0+3.', 'JI', 'look', 'MUM'), ('L0+3.', 'JI', 'emo', 'HC-MOT-052')], post=.6)
    s.tell('Ji was nineteen. He wrote other people\'s letters for a living, two coins each. Nobody had ever sent one to him.', 'MCU', on='JI', cam=PUSH, wait=.3, do=[(0, 'YIN', 'hide'), (0, 'JI', 'look', (440, 780)), (3.6, 'JI', 'emo', 'HC-MOT-053')], sfx=[(2., COINS, -3)], post=.9)
    s.amb(MARKET, -7)
    return s


def s3():
    s = screen('S3', 'Three thousand teachers', bong=0)
    s.who('GUO', GUO, 960, -1, 'HC-MOT-024', V['GUO'])
    s.who('SCH1', SCH1, 520, 1, 'stand', V['SCH1'])
    s.who('SCH2', SCH2, 740, -1, 'stand', V['SCH2'])
    s.who('SCH3', SCH3, 330, 1, 'stand', None, z=-6)
    s.who('MIAN', MIAN, 1420, -1, 'HC-MOT-163', V['MIAN'])
    s.prop('HC-PRP-018', 1310, 895, z=4)
    s.d['cast']['MIAN']['hidden'] = True
    s.tell('Chancellor Lu Buwei had not written the book himself, of course. He had three thousand scholars for that. They lived in his house, ate at his table, and agreed about nothing.', 'FS', on=['SCH3', 'GUO'], cam=SLIDE, wait=.4, do=[(0, 'GUO', 'hide'), (.2, 'SCH1', 'gesture', 'HC-MOT-073'), (1.6, 'SCH2', 'gesture', 'HC-MOT-036'), (3., 'SCH1', 'gesture', 'HC-MOT-030'), (0, 'SCH1', 'look', 'SCH2'), (0, 'SCH2', 'look', 'SCH1')])
    s.shot('MS', on=['SCH1', 'SCH2'], lines=[('SCH1', 'The chapter on silkworms is mine!', dict(wait=.1)), ('SCH2', 'You have never met a silkworm! You borrowed my brush!', dict(wait=.0))], do=[(0, 'SCH1', 'look', 'SCH2'), (0, 'SCH2', 'look', 'SCH1'), (0, 'SCH1', 'emo', 'HC-MOT-058'), ('L1', 'SCH2', 'emo', 'HC-MOT-058')])
    s.shot('MLS', on=['SCH1', 'GUO'], lines=[('GUO', 'Gentlemen! The people out there believe that this book was written by heaven. Would you please keep your voices down?', dict(wait=.3))], do=[(-.1, 'GUO', 'show'), (0, 'GUO', 'look', 'SCH1'), ('L0', 'GUO', 'gesture', 'HC-MOT-042'), (.4, 'SCH1', 'look', 'GUO'), (.4, 'SCH2', 'face', 1), (.4, 'SCH2', 'look', 'GUO')])
    s.shot('MCU', on='MIAN', lines=[('MIAN', 'We are out of cord, sir.', dict(wait=1.1, tone='quiet'))], do=[(-.1, 'MIAN', 'show'), (0, 'MIAN', 'look', (1360, 860)), ('L0', 'MIAN', 'look', 'GUO')], post=1.)
    s.amb(CROWD, -9).amb(TALLY, -13)
    return s


def s4():
    s = gate('S4', 'Nobody sees anything', 'cq_ngay_gio')
    s.who('NIU', NIU_S, 1560, -1, 'stand', None)
    s.who('FARMER', FARMER, 940, 1, 'stand', V['FARMER'])
    s.who('DOT', DOT, 1170, -1, 'stand', V['DOT'])
    s.who('MUSIC', MUSIC, 940, 1, 'stand', V['MUSIC'])
    s.who('BUTCHER', BUTCHER, 940, 1, 'stand', V['BUTCHER'])
    s.who('YIN', YIN, 560, 1, 'stand', V['YIN'])
    for k in ('MUSIC', 'BUTCHER'):
        s.d['cast'][k]['hidden'] = True
    s.shot('MLS', on=['FARMER', 'NIU'], lines=[('FARMER', 'Sow the millet in that month, and it will rot! ... Oh. Lovely handwriting, though.', dict(wait=.8))], do=[(0, 'FARMER', 'look', (1120, 420)), (0, 'DOT', 'look', 'FARMER'), ('L0+2.4', 'FARMER', 'look', 'NIU'), ('L0+2.6', 'FARMER', 'emo', 'HC-MOT-056')])
    s.shot('MLS', on=['FARMER', 'DOT'], lines=[('DOT', 'Is it wrong, mister?', dict(wait=.2))], do=[(0, 'DOT', 'look', 'FARMER')])
    s.shot('MCU', on='FARMER', lines=[('FARMER', 'Wrong? No, no. I was talking about my shoe.', dict(wait=.3))], do=[(0, 'FARMER', 'look', 'DOT')], post=.3)
    s.shot('MCU', on='MUSIC', lines=[('MUSIC', 'Nobody could ever tune a bell that... My shoe hurts.', dict(wait=.5))], do=[(-.1, 'FARMER', 'hide'), (-.1, 'MUSIC', 'show'), (0, 'MUSIC', 'look', (1120, 420)), ('L0+2.', 'MUSIC', 'look', 'NIU')], post=.3)
    s.shot('MCU', on='BUTCHER', lines=[('BUTCHER', 'An ox does not have a bone there! It... Ow. My foot.', dict(wait=.4))], do=[(-.1, 'MUSIC', 'hide'), (-.1, 'BUTCHER', 'show'), (0, 'BUTCHER', 'look', (1120, 420)), ('L0+2.', 'BUTCHER', 'look', 'NIU')], post=.4)
    s.shot('MS', on=['YIN'], dx=100, lines=[('YIN', 'I have been selling cakes here for forty years. I never knew how many people had bad shoes.', dict(wait=.4))], do=[(0, 'YIN', 'look', (940, 700))], post=.9)
    s.amb(MARKET, -7).amb(TALLY, -12)
    s.music(FUN, -4, fade_in=.8)
    return s


def s5():
    s = gate('S5', 'The word', 'med_lang_chieu', 'chieu')
    s.who('JI', JI, 500, 1, 'stand', V['JI'])
    s.who('DOT', DOT, 1300, -1, 'stand', V['DOT'])
    s.d['cast']['DOT']['hidden'] = True
    s.tell('Ji only meant to walk past.', 'FS', on=['JI'], dx=330, wait=.5, do=[(0, 'JI', 'move', 1080, dict(dur=6.4, gait='HC-MOT-017')), (3.4, 'JI', 'look', (1120, 420))], post=3.6)
    s.hush('CU', 'JI', 4., do=[(-.1, 'DOT', 'show'), (0, 'JI', 'look', (1160, 420)), (1.6, 'JI', 'emo', 'HC-MOT-059'), (3., 'JI', 'emo', 'HC-MOT-055')])
    s.shot('MS', on=['JI', 'DOT'], lines=[('DOT', 'Ji. Ji! You\'ve dropped your cake.', dict(wait=.3)), ('JI', 'Mm.', dict(wait=.5)), ('DOT', 'You really have. Can I eat it?', dict(wait=.3))], do=[(0, 'JI', 'look', (1160, 420)), (0, 'DOT', 'look', 'JI'), ('L2', 'DOT', 'look', (1160, 890))])
    s.shot('CU', on='JI', lines=[('JI', 'This word... is wrong.', dict(wait=1.2, tone='quiet'))], do=[(0, 'JI', 'look', (1160, 420)), ('L0', 'JI', 'emo', 'HC-MOT-062')], post=1.2)
    s.amb(MARKET, -11, t1='S1').amb(TALLY, -7)
    s.music(EMPTY, -5, t0='S1', fade_in=1.)
    return s


def s6():
    s = Sc('S6', 'News travels', 'HC-BG-013', 'med_lang_chieu', 'yard', bg_opts=dict(den=False, tuyet=False, mo=0.))
    s.who('DOT', DOT, 420, 1, 'stand', V['DOT'])
    s.who('YIN', YIN, 660, -1, 'stand', V['YIN'])
    s.who('DUCK', DUCK, 960, -1, 'stand', V['DUCK'])
    s.who('WIFE', WIFE, 1240, -1, 'stand', V['WIFE'])
    s.who('JI', JI, 1560, -1, 'stand', V['JI'])
    s.d['cast']['JI']['hidden'] = True
    s.shot('MCU', on=['DOT', 'YIN'], lines=[('DOT', 'Ji has found a mistake in the book!', dict(wait=.2, tone='quiet'))], do=[(0, 'DOT', 'look', 'YIN'), (0, 'YIN', 'look', 'DOT'), ('L0e-.2', 'YIN', 'emo', 'HC-MOT-059')])
    s.shot('MCU', on=['YIN', 'DUCK'], lines=[('YIN', 'Ji has found five mistakes!', dict(wait=.1, tone='quiet'))], do=[(0, 'YIN', 'face', 1), (0, 'YIN', 'look', 'DUCK'), (0, 'DUCK', 'look', 'YIN'), ('L0e-.2', 'DUCK', 'emo', 'HC-MOT-059')])
    s.shot('MCU', on=['DUCK', 'WIFE'], lines=[('DUCK', 'Ji has found twenty mistakes, and he can fly!', dict(wait=.1, tone='quiet'))], do=[(0, 'DUCK', 'face', 1), (0, 'DUCK', 'look', 'WIFE'), (0, 'WIFE', 'look', 'DUCK'), ('L0e-.2', 'WIFE', 'emo', 'HC-MOT-061')], post=.5)
    s.shot('MS', on=['YIN', 'DUCK'], lines=[('YIN', 'I bet a month of cakes that the boy will speak up.', dict(wait=.2)), ('DUCK', 'I bet my duck that he won\'t. She lays, you know.', dict(wait=.2))], do=[(0, 'YIN', 'look', 'DUCK'), (0, 'DUCK', 'face', -1), (0, 'DUCK', 'look', 'YIN')], sfx=[('L1e', DUCKS, 0)])
    s.shot('MLS', on=['DUCK', 'JI'], lines=[('JI', 'What are you all betting on?', dict(wait=.6)), ('YIN', 'Nothing, dear. Go to bed early.', dict(wait=.5))], do=[(-.1, 'JI', 'show'), (0, 'JI', 'look', 'DUCK'), ('L0e-.4', 'WIFE', 'face', 1), ('L0e-.3', 'DUCK', 'face', 1), ('L0e-.2', 'YIN', 'look', 'JI'), ('L0e', 'WIFE', 'look', (1300, 200)), ('L0e', 'DUCK', 'look', 'JI')], post=.8)
    s.amb(CROWD, -9).amb(BIRDS, -9)
    s.music(FUN, -4, fade_in=.6)
    return s.cut('page')


def s7():
    s = Sc('S7', 'A passer-by', 'HC-BG-013', 'cq_dem_vay', 'yard', bg_opts=dict(tuyet=False))
    s.who('JI', JI, 860, 1, 'stand', V['JI'])
    s.who('GUO', GUO, 1600, -1, 'HC-MOT-023', V['GUO'])
    s.tell('That night, Master Guo came to see him. In disguise.', 'FS', on=['JI', 'GUO'], wait=.4, do=[(0, 'GUO', 'move', 1140, dict(dur=4.4, gait='HC-MOT-023')), (1., 'JI', 'look', 'GUO'), (0, 'GUO', 'look', (600, 400)), (4.4, 'GUO', 'base', 'HC-MOT-016')], post=1.4)
    s.talk(('GUO', 'I am a... passer-by.', dict(wait=.3, tone='quiet')),
           ('JI', 'Good evening, Master Guo.', dict(wait=.3, emo='smile')),
           ('GUO', 'How did you know?', dict(wait=.5, emo='surprised')),
           ('JI', 'It\'s the hat, sir.', dict(wait=.3, post=.4)),
           ('GUO', 'Which word is it? No! Don\'t tell me. I do not want to know. Take this gold, and go and visit your relatives. Far away.', dict(wait=.5, sfx=[(2.6, COINS, 0)], do=[('L0+5.', 'GUO', 'gesture', 'HC-MOT-028')])),
           ('JI', 'I haven\'t got any relatives far away.', dict(wait=.4)),
           ('GUO', 'Near ones, then.', dict(wait=.3)),
           ('JI', 'I haven\'t got any near ones, either.', dict(wait=.9, emo='fading_smile', tone='quiet', post=1.3)), wide='MS', every=20)
    s.amb(NIGHT, -5).amb(FROGS, -10)
    return s


def s8():
    s = gate('S8', 'A recipe for soup', 'cq_dem_vay', 'dem')
    s.who('NIU', NIU, 1170, -1, 'stand', V['NIU'])
    s.who('JI', JI, 880, 1, 'sit_floor', V['JI'])
    s.tell(['He could not sleep. So he went and sat down under the book.', 'The guard\'s name was Niu. He was as big as a door, and he could sleep standing up. But not that night.'], 'WS', on=['JI', 'NIU'], cam=PUSH, wait=.5, do=[(0, 'JI', 'look', (1120, 420)), (5., 'NIU', 'look', 'JI')], post=.3)
    s.shot('MS', on=['JI', 'NIU'], lines=[('NIU', 'I have guarded this thing for two months, and I don\'t know what it says. It\'s like guarding somebody else\'s wife.', dict(wait=.2))], do=[(0, 'NIU', 'look', (1160, 420)), ('L0+4.', 'NIU', 'look', 'JI'), (0, 'JI', 'look', 'NIU')])
    s.shot('MCU', on='JI', lines=[('JI', 'This bit is about how to make soup.', dict(wait=.6))], do=[(0, 'JI', 'look', (1120, 420)), ('L0+1.4', 'JI', 'look', 'NIU')])
    s.shot('MCU', on='NIU', lines=[('NIU', 'The chancellor put soup in it?', dict(wait=.5))], do=[(0, 'NIU', 'look', 'JI'), ('L0', 'NIU', 'emo', 'HC-MOT-059')])
    s.shot('MS', on=['JI', 'NIU'], lines=[('JI', 'He put everything in it. No wonder everybody who reads it looks hungry.', dict(wait=.4))], do=[(0, 'JI', 'look', 'NIU'), (0, 'NIU', 'look', 'JI')], post=.5)
    s.tell('He read to him until the lamp went out. The soup. The stars. The weather. He did not read him the line with the word in it.', 'WS', on=['JI', 'NIU'], cam=PULL, wait=.3, do=[(0, 'JI', 'look', (1120, 420)), (0, 'NIU', 'look', (1160, 420))], post=1.2)
    s.amb(NIGHT, -6).amb(TALLY, -7)
    return s


def s9():
    s = Sc('S9', 'Free advice', 'HC-BG-015', 'cq_som_mai', 'yard')
    s.who('JI', JI, 1010, -1, 'stand', V['JI'])
    s.who('YIN', YIN, 740, 1, 'stand', V['YIN'])
    s.who('BUTCHER', BUTCHER, 480, 1, 'stand', V['BUTCHER'], z=-4)
    s.who('WIFE', WIFE, 280, 1, 'stand', V['WIFE'], z=-6)
    s.who('FARMER', FARMER, 90, 1, 'stand', None, z=-8)
    s.tell('In the morning there was a queue at the well. Nobody had brought a bucket. They had all brought advice.', 'WS', on=['FARMER', 'JI'], cam=SLIDE, wait=.4, do=[(0, 'JI', 'look', 'YIN')], post=.2)
    s.shot('MS', on=['WIFE', 'BUTCHER'], lines=[('BUTCHER', 'That gold is there to be looked at. It isn\'t there to be taken.', dict(wait=.2)), ('WIFE', 'He\'s the chancellor! He could sell you your own feet!', dict(wait=.2))], do=[(0, 'BUTCHER', 'look', 'JI'), (0, 'WIFE', 'look', 'JI')])
    s.talk(('YIN', 'If you prove a great man wrong, tomorrow you have a thousand pieces of gold. And the day after tomorrow? What do you have then?', dict(wait=.3)),
           ('JI', 'I don\'t want the gold, Auntie.', dict(wait=.5)),
           ('YIN', 'Oh dear. Then we really are in trouble. You can\'t give advice to a man who doesn\'t want money.', dict(wait=.7, emo='worried', post=.6)), wide='MS', every=20)
    s.shot('MCU', on='JI', lines=[('YIN', 'What is it with you and that word?', dict(wait=.4, tone='quiet'))], do=[(0, 'JI', 'look', 'YIN'), ('L0e+.2', 'JI', 'look', (900, 900)), ('L0e+.4', 'JI', 'emo', 'HC-MOT-053')], post=2.)
    s.amb(BIRDS, -4).amb(CROWD, -11)
    return s


def s10():
    s = Sc('S10', 'Our father\'s name', 'HC-BG-017', 'med_lang_chieu', 'hut', bg_opts=dict(den=False, mam=False))
    s.who('GIRL', GIRL, 860, 1, 'squat', V['GIRL'])
    s.who('LAD', LAD, 1080, -1, 'squat', V['LAD'])
    s.who('FATHER', FATHER, 1400, -1, 'sit_floor', None, z=-6)
    s.prop('HC-PRP-995', **CAN, nen='cat', wipe=2.6, t0='S1', t1='S2')
    s.tell('Ten years earlier, in a house with a floor made of sand, there were three of them. Father copied letters. His name was An. And An means peace.', 'FS', on=['GIRL', 'FATHER'], cam=PUSH, wait=.5, do=[(0, 'GIRL', 'look', (970, 900)), (0, 'LAD', 'look', (970, 900)), (0, 'FATHER', 'look', 'LAD'), (0, 'FATHER', 'emo', 'HC-MOT-052')], sfx=[(5., COUGH, -6)], post=.3)
    s.shot('AT', at=(960, 540, 1.), lines=[('GIRL', 'Children don\'t write their father\'s name. So we don\'t write peace. We write: rest.', dict(wait=1.4))], sfx=[(.3, BRUSH, 0), (3.6, BRUSH, 0)], post=1.)
    s.shot('MS', on=['GIRL', 'LAD'], lines=[('LAD', 'And if people say it\'s wrong?', dict(wait=.3)), ('GIRL', 'Then you know that they aren\'t family.', dict(wait=.5))], do=[(0, 'LAD', 'look', 'GIRL'), (0, 'GIRL', 'look', (970, 900)), ('L1', 'GIRL', 'look', 'LAD'), ('L1', 'GIRL', 'emo', 'HC-MOT-052')], post=.4)
    s.shot('MCU', on='GIRL', lines=[('GIRL', 'The tail has to curl. No, Ji, more. More! It isn\'t a stick, it\'s a tail.', dict(wait=.4))], do=[(0, 'GIRL', 'look', (980, 900)), ('L0+1.6', 'GIRL', 'look', 'LAD')], post=.3)
    s.hush('MLS', ['LAD', 'FATHER'], 3.2, do=[(0, 'FATHER', 'look', 'LAD'), (.2, 'FATHER', 'emo', 'HC-MOT-052'), (.8, 'LAD', 'look', 'FATHER'), (1., 'LAD', 'emo', 'HC-MOT-052')], sfx=[(.4, 'HC-SFX-032', -1)])
    s.amb(BIRDS, -8)
    s.music(OPEN, -5, fade_in=1.5)
    return s.cut('sand')


def s11():
    s = gate('S11', 'My sister\'s', 'cq_dem_vay', 'dem', hom=False)
    s.who('NIU', NIU_F, 1210, -1, 'stand', V['NIU'], hold={'f': 'HC-PRP-997'})
    s.who('JI', JI, 890, 1, 'stand', V['JI'])
    s.shot('MS', on=['JI', 'NIU'], lines=[('NIU', 'You\'ll never reach it from there. Stand on this.', dict(wait=.5))], do=[(0, 'JI', 'look', (1160, 420)), (.4, 'JI', 'look', 'NIU'), (0, 'NIU', 'look', 'JI')], post=.2)
    s.hush('MS', ['JI', 'NIU'], 3., do=[(0, 'JI', 'look', (1110, 860)), (1., 'NIU', 'look', (1110, 860)), (2.1, 'JI', 'look', 'NIU'), (2.1, 'NIU', 'look', 'JI')])
    s.shot('MLS', on=['JI', 'NIU'], lines=[('JI', 'You\'re holding a thousand pieces of gold. In one hand.', dict(wait=.5)), ('NIU', 'I\'m very strong.', dict(wait=.8)), ('JI', 'Have you ever looked inside?', dict(wait=.6)), ('NIU', 'I can\'t read. That doesn\'t mean I can\'t be scared.', dict(wait=.5))], do=[(0, 'JI', 'look', 'NIU'), (0, 'NIU', 'look', 'JI'), ('L1', 'NIU', 'look', (1700, 500)), ('L3', 'NIU', 'look', 'JI')], post=.6)
    s.amb(NIGHT, -6).amb(TALLY, -9)
    return s


def s11b():
    s = gate('S11B', 'The word up close', 'cq_dem_vay', 'dem', hom=False)
    s.who('NIU', NIU_F, 1290, -1, 'stand', V['NIU'])
    s.who('JI', JI, 1010, 1, 'stand', V['JI'], y=796, z=6)
    s.prop('HC-PRP-049', 1010, 897, z=3, treo=False)
    s.prop('HC-PRP-995', **CAN, nen='tre', t0='S1', t1='S2')
    s.hush('MLS', ['JI', 'NIU'], 2.6, do=[(0, 'JI', 'look', (1120, 420)), (.5, 'JI', 'gesture', 'HC-MOT-071'), (0, 'NIU', 'look', 'JI')], sfx=[(.1, HOLLOW, 0)])
    s.shot('AT', at=(960, 540, 1.), dur=5., cam=PUSH, sfx=[(.3, TALLY, -4)])
    s.shot('MCU', on='JI', lines=[('NIU', 'You touch that word as if it had a face. Whose is it?', dict(wait=.4)), ('JI', 'My sister\'s.', dict(wait=1.4, tone='quiet'))], do=[(0, 'JI', 'look', (1120, 420)), ('L1', 'JI', 'emo', 'HC-MOT-055')], post=.8)
    s.shot('MS', on=['JI', 'NIU'], lines=[('NIU', 'Is she in there? In the chancellor\'s house?', dict(wait=.3)), ('JI', 'I don\'t know. I haven\'t known where she is for ten years.', dict(wait=.7, tone='quiet'))], do=[(0, 'JI', 'look', (1120, 420)), (0, 'NIU', 'look', 'JI'), ('L1', 'JI', 'look', 'NIU')], post=1.2)
    s.amb(NIGHT, -6).amb(TALLY, -9).amb(HEART, -10, t0='S1', t1='S2')
    s.music(EMPTY, -5, t0='S1', fade_in=.8)
    return s


def s12():
    s = Sc('S12', 'Two lists', 'HC-BG-018', 'ww1_ben_cang', 'yard')
    s.who('CLERK', CLERK, 960, 1, 'formal', V['CLERK'], z=-5)
    s.who('GIRL', GIRL, 1130, -1, 'stand', V['GIRL'], emo='afraid')
    s.who('LAD', LAD, 860, 1, 'stand', V['LAD'], emo='afraid')
    s.who('G1', GUARD, 1330, -1, 'stand', None, z=-6)
    s.prop('HC-PRP-995', **CAN, nen='tay', t0='S2', t1='S3')
    s.tell('A neighbour broke the law. In Qin, that was enough: the whole row of houses paid for it. Father did not come back. And the children were put on two different lists.', 'WS', on=['LAD', 'G1'], cam=PUSH, wait=.5, do=[(0, 'LAD', 'look', 'CLERK'), (0, 'GIRL', 'look', 'LAD')], post=.3)
    s.shot('MLS', on=['LAD', 'G1'], lines=[('CLERK', 'Mian, fourteen. State workshops. Ji, nine. He stays. Next.', dict(wait=.3))], do=[(0, 'CLERK', 'look', (900, 700)), ('L0e-.6', 'LAD', 'look', 'GIRL'), ('L0e-.6', 'GIRL', 'look', 'LAD')])
    s.shot('AT', at=(960, 540, 1.), lines=[('GIRL', 'Give me your hand. Quick! Look at it!', dict(wait=.3))], sfx=[(.2, BRUSH, 1)], cam=PUSH, post=.6)
    s.shot('MS', on=['LAD', 'GIRL'], lines=[('LAD', 'Mian! Where are they taking you?', dict(wait=.2)), ('GIRL', 'Does the tail curl?', dict(wait=.3)), ('LAD', 'Yes!', dict(wait=.3)), ('GIRL', 'Then we can\'t lose each other!', dict(wait=.3))], do=[(0, 'LAD', 'look', 'GIRL'), (0, 'GIRL', 'look', 'LAD'), ('L1', 'GIRL', 'move', 1190, dict(dur=1.6, gait='HC-MOT-018'))], post=.5)
    s.shot('FS', on=['LAD', 'G1'], dur=4.6, cam=PULL, do=[(0, 'GIRL', 'face', 1), (0, 'GIRL', 'move', 1700, dict(dur=5.2, gait='HC-MOT-017')), (0, 'G1', 'face', 1), (0, 'G1', 'move', 1840, dict(dur=5.2, gait='HC-MOT-017')), (1.6, 'GIRL', 'look', 'LAD'), (0, 'LAD', 'look', 'GIRL'), (2., 'LAD', 'look', (900, 780)), (2., 'LAD', 'emo', 'HC-MOT-054')])
    s.amb('HC-SFX-118', -5).amb(WHEELS, -9)
    s.music(LOSS, -5, t0='S2', fade_in=1.)
    return s.cut('mist')


def s13():
    s = Sc('S13', 'Very black', 'HC-BG-010', 'cq_ngay_gio', 'yard')
    s.who('GUO', GUO, 1330, -1, 'HC-MOT-024', V['GUO'])
    s.who('JI', JI, 1050, 1, 'stand', V['JI'])
    s.who('DOT', DOT, 820, 1, 'stand', V['DOT'])
    s.tell('Ten years later, Ji knocked on the chancellor\'s back door, and said that he was the best ink grinder in the city. He had brought a satisfied customer.', 'FS', on=['DOT', 'GUO'], cam=PUSH, wait=.4, do=[(0, 'JI', 'look', 'GUO'), (0, 'DOT', 'look', 'GUO'), (0, 'GUO', 'look', 'JI')], sfx=[(.3, KNOCK, 0)], post=.2)
    s.shot('MCU', on='DOT', lines=[('DOT', 'Oh, his ink! It is so black! I bought some for my whole family!', dict(wait=.3))], do=[(0, 'DOT', 'look', 'GUO')])
    s.hush('MCU', 'GUO', 1.8, do=[(0, 'GUO', 'look', 'DOT'), (.7, 'GUO', 'look', 'JI'), (.7, 'GUO', 'emo', 'HC-MOT-061')])
    s.shot('MS', on=['JI', 'GUO'], lines=[('GUO', 'Come in. A man who knows about a mistake is much safer inside the house.', dict(wait=.3)), ('JI', 'Who copied out the last part of the book, sir?', dict(wait=.4))], do=[(0, 'GUO', 'look', 'JI'), (0, 'JI', 'look', 'GUO')])
    s.shot('MCU', on='GUO', lines=[('GUO', 'If it is good, three thousand people copied it. If there is a mistake in it, nobody did.', dict(wait=.5))], do=[(0, 'GUO', 'look', 'JI')], post=.8)
    s.amb(BIRDS, -7).amb(MARKET, -14)
    s.music(FUN, -6, fade_in=.6)
    return s


def s14():
    s = screen('S14', 'The other side')
    s.who('JI', JI, 620, 1, 'HC-MOT-007', V['JI'])
    s.who('MIAN', MIAN, 1180, -1, 'stand', V['MIAN'])
    s.d['cast']['MIAN']['hidden'] = True
    s.prop('HC-PRP-996', 1060, 893, z=6, x1=-300, dur=2.4, t0='S1')
    s.tell('They put him in the room where the slips were threaded. There was a silk screen down the middle. On the other side, somebody was working.', 'FS', on=['JI'], dx=280, cam=PUSH, wait=.5, do=[(0, 'JI', 'look', (560, 800)), (4., 'JI', 'look', (1180, 640))], sfx=[(.4, INK, 0)], post=.4)
    s.shot('MLS', on=['JI'], dx=230, lines=[('MIAN', 'Oh. Sorry. My cord.', dict(wait=1.6, tone='quiet')), ('JI', 'Here.', dict(wait=.9))], do=[(.8, 'JI', 'look', (780, 890)), ('L1', 'JI', 'gesture', 'HC-MOT-028')], sfx=[(.1, CLOTH, -2)], post=.3)
    s.shot('AT', at=(1190, 660, 2.), lines=[('MIAN', 'Thank you. Are you new?', dict(wait=.3, tone='quiet'))])
    s.shot('MCU', on='JI', lines=[('JI', 'Yes. Have you worked here long?', dict(wait=.4))], do=[(0, 'JI', 'look', (1180, 640))])
    s.shot('AT', at=(1190, 660, 2.), lines=[('MIAN', 'Long enough not to ask that question.', dict(wait=.7, tone='quiet'))], post=1.)
    s.amb(INK, -6).amb(TALLY, -14)
    return s


def s15():
    s = screen('S15', 'The same rhythm', 'cq_dem_vay', 'dem', bong=2)
    s.tell(['For eleven days they sat on either side of the same piece of silk. He ground the ink. She threaded the cord. After a while, they even fell into the same rhythm.', 'On the ninth day, she pushed a rice cake under the screen. He pushed half of it back.'], 'AT', at=(960, 560, 1.15), cam=PUSH, wait=.8, post=.4)
    s.tell('Neither of them noticed.', 'AT', at=(960, 560, 1.5), wait=.4, post=1.4)
    s.amb(INK, -3).amb(TALLY, -11).amb(LAMP, -8)
    s.music(LINK, -4, fade_in=1.)
    return s


def s16():
    s = Sc('S16', 'One red dot', 'HC-BG-012', 'ww1_lan_dem', 'office')
    s.who('GUO', GUO, 900, 1, 'HC-MOT-007', V['GUO'], emo='worried')
    s.prop('HC-PRP-048', 1170, 896, z=-10, the=9, scale=.8)
    s.prop('HC-PRP-995', **CAN, nen='tre', dot=1.6, t0='S1', t1='S2')
    s.tell('Master Guo could not sleep either. He took out the copies and read the whole book again. All two hundred thousand words of it.', 'MLS', on='GUO', dx=130, cam=PUSH, wait=.4, do=[(0, 'GUO', 'look', (1080, 860)), (2.5, 'GUO', 'look', (1170, 700)), (5., 'GUO', 'look', (1180, 640))], post=.4)
    s.shot('AT', at=(960, 540, 1.), lines=[('GUO', 'It ought to say peace. It says rest.', dict(wait=.4, tone='quiet'))], post=.9)
    s.shot('CU', on='GUO', lines=[('GUO', 'One word. A thousand pieces of gold. And my head.', dict(wait=.5, tone='quiet')), ('GUO', 'Change it tomorrow night. Then find whoever wrote it, and send them a very long way away.', dict(wait=.8, tone='quiet'))], do=[(0, 'GUO', 'look', (1180, 640)), (0, 'GUO', 'emo', 'HC-MOT-057'), ('L1', 'GUO', 'look', (1700, 600))], post=.8)
    s.amb(NIGHT, -8).amb(LAMP, -5)
    s.music(LOWT, -6, fade_in=1.)
    return s


def s17():
    s = gate('S17', 'Up north', 'cq_dem_vay', 'dem')
    s.who('NIU', NIU, 1190, -1, 'stand', V['NIU'])
    s.who('JI', JI, 920, 1, 'stand', V['JI'])
    s.shot('MS', on=['JI', 'NIU'], lines=[('NIU', 'They\'re putting up a new strip tomorrow night. Instead of yours. The one with the face.', dict(wait=.5, tone='quiet'))], do=[(0, 'NIU', 'look', 'JI'), (0, 'JI', 'look', 'NIU')])
    s.shot('MCU', on='JI', lines=[('JI', 'And the person who wrote it?', dict(wait=.8, tone='quiet'))], do=[(0, 'JI', 'look', 'NIU'), (.2, 'JI', 'emo', 'HC-MOT-057')], post=.3)
    s.shot('MCU', on='NIU', lines=[('NIU', 'Up north. Building walls. That\'s what I heard.', dict(wait=.7, tone='quiet')), ('NIU', 'Nobody ever comes back from the walls, Ji.', dict(wait=.8, tone='quiet')), ('JI', 'Then I have one day.', dict(wait=.9, tone='quiet'))], do=[(0, 'NIU', 'look', 'JI'), (0, 'NIU', 'emo', 'HC-MOT-053'), ('L2', 'NIU', 'emo', 'HC-MOT-056')], post=1.4)
    s.amb(NIGHT, -4).amb(TALLY, -9)
    return s


def s18():
    s = screen('S18', 'A tail that curls', 'cq_som_mai', 'rang', bong=0)
    s.who('MIAN', MIAN, 1180, -1, 'stand', V['MIAN'])
    s.who('G', GUARD, 1500, -1, 'cold', None)
    s.who('JI', JI, 700, 1, 'stand', V['JI'])
    s.d['cast']['JI']['hidden'] = True
    s.shot('MLS', on=['MIAN', 'G'], lines=[('JI', 'Are you there? I\'m looking for somebody. Somebody who writes with a curl on the tail.', dict(wait=1., tone='quiet'))], do=[(0, 'MIAN', 'look', (1080, 860)), ('L0', 'MIAN', 'look', (960, 640)), (0, 'G', 'look', (1300, 800)), ('L0+2.6', 'G', 'look', 'MIAN')], sfx=[(.2, KNOCK, -4)], post=.2)
    s.hush('CU', 'MIAN', 3.2, do=[(0, 'MIAN', 'look', (960, 640)), (.8, 'MIAN', 'emo', 'HC-MOT-059'), (1.8, 'MIAN', 'look', 'G'), (2.2, 'MIAN', 'emo', 'HC-MOT-056')])
    s.shot('MS', on=['MIAN', 'G'], lines=[('MIAN', '... I don\'t know anybody like that.', dict(wait=.3))], do=[(0, 'G', 'look', 'MIAN'), (0, 'MIAN', 'look', 'G'), ('L0', 'MIAN', 'look', (960, 640))], post=.4)
    s.shot('MCU', on='MIAN', lines=[('JI', 'Please. I have to find her before tonight.', dict(wait=.4, tone='quiet')), ('MIAN', 'Everybody is looking for her. Go home. Stop looking.', dict(wait=.8))], do=[(0, 'MIAN', 'look', (960, 640)), ('L1', 'MIAN', 'emo', 'HC-MOT-063')], post=.4)
    s.tell('She thought it was a trap. In that house, she was usually right.', 'MLS', on=['MIAN', 'G'], cam=PULL, wait=.5, do=[(0, 'MIAN', 'look', (1080, 880)), (0, 'MIAN', 'emo', 'HC-MOT-054'), (0, 'G', 'look', (1700, 700))], post=1.)
    s.amb(ROOM, -8).amb(STEPS, -14)
    s.music(LOWT, -7, fade_in=1.)
    return s


def s19():
    s = gate('S19', 'Just one word')
    s.who('JI', JI, 760, 1, 'stand', V['JI'])
    s.who('GUO', GUO, 1330, -1, 'HC-MOT-024', V['GUO'])
    s.who('NIU', NIU, 1580, -1, 'stand', None)
    s.who('YIN', YIN, 520, 1, 'stand', V['YIN'])
    s.who('DUCK', DUCK, 290, 1, 'stand', V['DUCK'], z=-4)
    s.who('WIFE', WIFE, 90, 1, 'stand', None, z=-6)
    s.prop('HC-PRP-998', 1130, 880, z=-20)
    s.who('MAN', FARMER, 1150, 1, 'stand', None, y=720, z=-15, scale=.94)
    s.tell('They did not wait until night. At sunrise, there was already a man on the ladder.', 'WS', on=['WIFE', 'NIU'], cam=CRANE_DOWN, wait=.5, do=[(0, 'MAN', 'look', (1160, 420)), (0, 'GUO', 'look', 'MAN'), (0, 'JI', 'look', (1160, 420))], post=.3)
    s.shot('MCU', on='JI', lines=[('JI', 'I would like to talk about one word!', dict(wait=.7, tone='shout'))], do=[(0, 'JI', 'look', 'GUO'), (0, 'JI', 'emo', 'HC-MOT-063')], post=.3)
    s.shot('MLS', on=['JI', 'NIU'], dur=2.8, do=[(0, 'GUO', 'look', 'JI'), (.1, 'NIU', 'look', 'JI'), (.2, 'MAN', 'look', 'JI'), (.3, 'GUO', 'emo', 'HC-MOT-059')], sfx=[(1.2, DUCKS, 2)])
    s.shot('MS', on=['DUCK', 'YIN'], lines=[('DUCK', 'He\'s talking! He is actually talking!', dict(wait=.0)), ('YIN', 'Get that duck ready.', dict(wait=.2))], do=[(0, 'DUCK', 'look', 'JI'), (0, 'YIN', 'look', 'JI'), ('L1', 'YIN', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='GUO', lines=[('GUO', 'Down. Get down from the ladder! We have... visitors.', dict(wait=.2))], do=[(0, 'GUO', 'look', 'MAN'), ('L0e-.8', 'GUO', 'look', 'JI')], post=.3)
    s.amb(MARKET, -8, t1='S1').amb(TALLY, -10)
    return s


def s20():
    s = gate('S20', 'It has always been at rest')
    s.who('JI', JI, 860, 1, 'stand', V['JI'])
    s.who('GUO', GUO, 1180, -1, 'HC-MOT-024', V['GUO'])
    s.who('NIU', NIU, 1540, -1, 'stand', None)
    s.who('YIN', YIN, 590, 1, 'stand', V['YIN'])
    s.who('BUTCHER', BUTCHER, 380, 1, 'stand', V['BUTCHER'], z=-4)
    s.who('WIFE', WIFE, 190, 1, 'stand', V['WIFE'], z=-6)
    s.shot('MS', on=['JI', 'GUO'], lines=[('JI', 'A country is like a house. If the people at the top are fair, then the people at the bottom are...', dict(wait=.7)), ('JI', '... at rest.', dict(wait=.5))], do=[(0, 'JI', 'look', (1140, 420)), (0, 'GUO', 'look', 'JI'), ('L1', 'JI', 'look', 'GUO')], post=.3)
    s.shot('MLS', on=['WIFE', 'YIN'], lines=[('BUTCHER', 'At rest? That\'s a graveyard!', dict(wait=.2)), ('WIFE', 'It should be at peace!', dict(wait=.6))], do=[(0, 'BUTCHER', 'look', 'JI'), (0, 'WIFE', 'look', 'JI'), (0, 'BUTCHER', 'emo', 'HC-MOT-052'), ('L1', 'WIFE', 'emo', 'HC-MOT-052')], sfx=[('L0e-.2', LAUGH, 2)])
    s.shot('MCU', on='GUO', lines=[('GUO', 'Of course it should be at peace! Who on earth would write at...', dict(wait=.1))], do=[(0, 'GUO', 'look', (400, 700)), (0, 'GUO', 'emo', 'HC-MOT-058'), ('L0e-.3', 'GUO', 'emo', 'HC-MOT-059')], post=1.6)
    s.shot('MCU', on='JI', lines=[('JI', 'The book says at rest, Master Guo. Are you telling us that there is a mistake in it?', dict(wait=.4))], do=[(0, 'JI', 'look', 'GUO')], post=.3)
    s.hush('WS', ['WIFE', 'NIU'], 2.6, do=[(0, 'YIN', 'look', 'GUO'), (0, 'BUTCHER', 'look', 'GUO'), (0, 'WIFE', 'look', 'GUO'), (.8, 'GUO', 'look', (1620, 240)), (1.6, 'NIU', 'look', 'GUO')])
    s.shot('CU', on='GUO', lines=[('GUO', 'No. ... No! Who said mistake? At rest is at rest! It has always been at rest!', dict(wait=1.))], do=[(0, 'GUO', 'look', (1620, 240)), ('L0', 'GUO', 'look', 'JI'), (0, 'GUO', 'emo', 'HC-MOT-057')], post=.6)
    s.amb(TALLY, -8).amb(CROWD, -9, t1='S2')
    s.quiet('S2e-1.2', 'S3')
    return s


def s21():
    s = Sc('S21', 'Read it again', 'HC-BG-010', 'cq_som_mai', 'yard')
    s.who('MIAN', MIAN, 1250, 1, 'stand', V['MIAN'])
    s.who('JI', JI, 300, 1, 'stand', V['JI'])
    s.d['cast']['JI']['hidden'] = True
    s.prop('HC-PRP-996', 1290, 902, z=8, t0='S1', x1=560, dur=3.4)
    s.tell('Behind the wall, somebody had stopped work.', 'FS', on='MIAN', cam=PUSH, wait=.7, do=[(0, 'MIAN', 'look', (1500, 640))], post=.2)
    s.shot('MLS', on='MIAN', dx=140, lines=[('JI', '... the people at the bottom are at rest.', dict(wait=.5, tone='quiet'))], do=[(0, 'MIAN', 'look', (1500, 640)), ('L0e-.4', 'MIAN', 'emo', 'HC-MOT-059')], post=1.8)
    s.shot('CU', on='MIAN', lines=[('MIAN', 'Read it again.', dict(wait=.8, tone='quiet')), ('MIAN', 'Please. Just once more.', dict(wait=1., tone='quiet'))], do=[(0, 'MIAN', 'look', (1500, 640)), (0, 'MIAN', 'emo', 'HC-MOT-055')], post=1.4)
    s.amb(CROWD, -15).amb(TALLY, -14)
    s.music(OPEN, -6, t0='S1', fade_in=1.)
    return s


def s22():
    s = gate('S22', 'Nothing to add', hom=True)
    s.who('JI', JI, 900, 1, 'stand', V['JI'])
    s.who('GUO', GUO, 1210, -1, 'HC-MOT-024', V['GUO'])
    s.who('NIU', NIU, 1540, -1, 'stand', None)
    s.who('YIN', YIN, 630, 1, 'stand', V['YIN'])
    s.who('DUCK', DUCK, 390, 1, 'stand', V['DUCK'], z=-4)
    s.shot('MS', on=['JI', 'GUO'], lines=[('GUO', 'There is not one wrong word in this book! Has everybody heard that?', dict(wait=.3)), ('JI', 'I have heard it, sir. That word is right. I have nothing to add. And nothing to take away.', dict(wait=.8))], do=[(0, 'GUO', 'look', (400, 700)), ('L1', 'GUO', 'look', 'JI'), (0, 'JI', 'look', 'GUO'), ('L1+3.6', 'JI', 'gesture', 'HC-MOT-044')], post=.4)
    s.shot('WS', on=['DUCK', 'NIU'], dur=3.4, do=[(0, 'YIN', 'look', (1620, 240)), (0, 'DUCK', 'look', (1620, 240)), (0, 'NIU', 'look', (1620, 240)), (0, 'GUO', 'look', (1620, 240)), (0, 'JI', 'look', (1140, 420))], sfx=[(.6, SIGH, 1)])
    s.shot('MS', on=['DUCK', 'YIN'], lines=[('DUCK', 'So who gets my duck?', dict(wait=.4)), ('YIN', 'He did speak up. And he said nothing was wrong. We\'ll share the eggs.', dict(wait=.6))], do=[(0, 'DUCK', 'look', 'YIN'), (0, 'YIN', 'face', -1), (0, 'YIN', 'look', 'DUCK')], sfx=[('L1e', DUCKS, 0)], post=.8)
    s.amb(MARKET, -11).amb(TALLY, -10)
    s.music(FUN, -5, t0='S1', fade_in=1.)
    return s.cut('page')


def s23():
    s = gate('S23', 'Forty days', 'med_lang_chieu', 'chieu')
    s.who('JI', JI, 900, -1, 'sit_floor', V['JI'])
    s.who('MIAN', MIAN, 1560, -1, 'stand', V['MIAN'])
    s.prop('HC-PRP-996', 1330, 900, z=7, x1=-300, dur=3.6)
    s.prop('HC-PRP-995', **CAN, nen='tay', t0='S2', t1='S3', fix=2.8)
    s.tell('When the market had closed, a ball of red cord came rolling across the empty square.', 'FS', on=['JI', 'MIAN'], wait=.3, do=[(1.4, 'JI', 'look', (1040, 890)), (2.6, 'JI', 'face', 1), (3., 'JI', 'look', 'MIAN'), (2.4, 'MIAN', 'move', 1170, dict(dur=4.6, gait='HC-MOT-018')), (0, 'MIAN', 'look', (1040, 890)), (5.4, 'JI', 'base', 'HC-MOT-016')], post=2.4)
    s.hush('MS', ['JI', 'MIAN'], 4.2, do=[(0, 'JI', 'look', 'MIAN'), (0, 'MIAN', 'look', 'JI'), (1.2, 'JI', 'look', (960, 780)), (1.2, 'JI', 'gesture', 'HC-MOT-031'), (3.2, 'JI', 'look', 'MIAN'), (3., 'MIAN', 'look', (1010, 780))], sfx=[(1.4, BRUSH, 0)])
    s.shot('AT', at=(960, 540, 1.), cam=PUSH, lines=[('MIAN', 'The tail doesn\'t curl enough.', dict(wait=1., tone='quiet'))], sfx=[(2.8, BRUSH, -2)], post=1.6)
    s.shot('CU', on='JI', lines=[('JI', 'Nobody has marked my work for ten years.', dict(wait=.6, tone='quiet'))], do=[(0, 'JI', 'look', 'MIAN'), (0, 'JI', 'emo', 'HC-MOT-055'), ('L0', 'JI', 'emo', 'HC-MOT-062')], post=.9)
    s.shot('MS', on=['JI', 'MIAN'], lines=[('JI', 'You wrote it wrong on purpose.', dict(wait=.6)), ('MIAN', 'They were going to hang it up where the whole world would see it. I thought: the world is big. You must be in it somewhere.', dict(wait=.8))], do=[(0, 'JI', 'look', 'MIAN'), (0, 'MIAN', 'look', 'JI'), ('L1', 'MIAN', 'look', (1120, 420)), ('L1+4.', 'MIAN', 'look', 'JI')], post=.5)
    s.shot('MCU', on='JI', lines=[('JI', 'And if somebody else had pointed it out first?', dict(wait=.4))], do=[(0, 'JI', 'look', 'MIAN'), ('L0', 'JI', 'emo', 'HC-MOT-057')])
    s.shot('CU', on='MIAN', lines=[('MIAN', 'Then I would have gone north. But they were all so afraid. My letter to you hung there for forty days.', dict(wait=.6)), ('MIAN', 'I counted.', dict(wait=1.2, tone='quiet'))], do=[(0, 'MIAN', 'look', 'JI'), ('L0', 'MIAN', 'emo', 'HC-MOT-062'), ('L1', 'MIAN', 'emo', 'HC-MOT-055')], post=2.)
    s.amb(TALLY, -12).amb(BIRDS, -10, t1='S1')
    s.music(LINK, -5, t0='S4', fade_in=2.)
    return s


def s24():
    s = screen('S24', 'Very deep', bong=0)
    s.who('GUO', GUO, 960, -1, 'HC-MOT-024', V['GUO'])
    s.who('SCH1', SCH1, 520, 1, 'stand', V['SCH1'])
    s.who('SCH2', SCH2, 720, 1, 'stand', V['SCH2'], z=-4)
    s.who('SCH3', SCH3, 330, 1, 'stand', None, z=-6)
    s.who('MIAN', MIAN, 1240, -1, 'stand', V['MIAN'])
    s.tell('Now Master Guo had a problem. He had told a thousand people that the word was right. So it had to be right everywhere.', 'FS', on=['SCH3', 'MIAN'], cam=SLIDE, wait=.4, do=[(0, 'GUO', 'look', 'SCH1'), (0, 'SCH1', 'look', 'GUO'), (0, 'SCH2', 'look', 'GUO'), (0, 'SCH3', 'look', 'GUO')])
    s.shot('MS', on=['SCH1', 'GUO'], lines=[('GUO', 'From today, we write at rest! It is... very deep!', dict(wait=.3)), ('SCH1', 'How deep, sir?', dict(wait=.3)), ('GUO', 'So deep that I get angry if you ask!', dict(wait=.3))], do=[(0, 'GUO', 'look', 'SCH1'), (0, 'SCH1', 'look', 'GUO'), ('L2', 'GUO', 'emo', 'HC-MOT-058')])
    s.shot('MCU', on='MIAN', lines=[('MIAN', 'The tail goes to the right, gentlemen. No. Gently. That is my father\'s name you\'re not writing.', dict(wait=.5))], do=[(0, 'MIAN', 'look', 'SCH2'), ('L0', 'MIAN', 'emo', 'HC-MOT-052')], post=.3)
    s.shot('MCU', on='GUO', lines=[('GUO', 'Your... whose name?', dict(wait=.7))], do=[(0, 'GUO', 'face', 1), (0, 'GUO', 'look', 'MIAN'), ('L0', 'GUO', 'emo', 'HC-MOT-059')], post=1.2)
    s.amb(TALLY, -11).amb(BRUSH, -8)
    s.music(FUN, -5, fade_in=.8)
    return s


def s25():
    s = gate('S25', 'Two desks', manh=False, hom=False)
    s.who('JI', JI, 660, -1, 'stand', V['JI'])
    s.who('MIAN', MIAN, 860, -1, 'stand', V['MIAN'])
    s.who('MUM', MUM, 390, 1, 'stand', V['MUM'])
    s.prop('HC-PRP-049', 1300, 897, z=3, treo=False)
    s.who('NIU', NIU_F, 1350, -1, 'sit_table', V['NIU'], z=5)
    s.who('DOT', DOT, 1080, 1, 'stand', V['DOT'])
    s.tell('A year later the book was gone from the gate. There were a few nail holes left. And a chest that nobody had come to collect.', 'WS', on=['MUM', 'NIU'], cam=CRANE_DOWN, wait=.5, do=[(0, 'DOT', 'look', 'NIU'), (0, 'NIU', 'look', 'DOT'), (0, 'JI', 'look', 'MUM')], post=.4)
    s.shot('MS', on=['DOT', 'NIU'], lines=[('DOT', 'A thousand pieces of gold! Isn\'t he sorry?', dict(wait=.3)), ('NIU', 'I sit on it every day. I can tell you something about that gold. It creaks.', dict(wait=.6))], do=[(0, 'DOT', 'look', 'NIU'), (0, 'NIU', 'look', 'DOT'), ('L1+3.4', 'NIU', 'look', (1300, 860))], sfx=[('L1e', HOLLOW, 0)], post=.7)
    s.shot('MS', on=['MUM', 'JI'], lines=[('MUM', 'Write to my son. Say that everybody at home is at peace.', dict(wait=.3))], do=[(0, 'MUM', 'look', 'JI'), (0, 'JI', 'look', 'MUM'), (0, 'MIAN', 'look', 'MUM')])
    s.shot('MS', on=['JI', 'MIAN'], lines=[('JI', 'At rest.', dict(wait=.6)), ('MIAN', 'At rest. With a curl.', dict(wait=.5))], do=[(0, 'JI', 'look', (600, 760)), (0, 'JI', 'gesture', 'HC-MOT-031'), (0, 'MIAN', 'look', (640, 770)), ('L1e', 'JI', 'face', 1), ('L1e', 'JI', 'look', 'MIAN'), ('L1e', 'JI', 'emo', 'HC-MOT-052'), ('L1e', 'MIAN', 'look', 'JI'), ('L1e', 'MIAN', 'emo', 'HC-MOT-052')], sfx=[(.3, BRUSH, 1)], post=1.5)
    s.amb(MARKET, -7).amb(BIRDS, -7)
    return s


def s26():
    s = gate('S26', 'Nobody found one', 'med_lang_chieu', 'chieu', manh=False, hom=False)
    s.prop('HC-PRP-049', 1300, 897, z=3, treo=False)
    s.tell(['The book still exists. You can buy it in a shop. The histories say that nobody ever claimed the gold.', 'They do not say that nobody ever found a mistake.'], 'AT', at=(1180, 660, 1.5), cam=PULL, wait=.6, post=7.6)
    s.text('THE END', 'E-5.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-5', 'E', y=970, size=46, c='#fff4dc')
    s.amb(BIRDS, -10).amb(WIND, -12)
    return s


def film():
    scenes = respell([f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s11b, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26)], SAY)
    return make('CQ-05', 'One Word Wrong', scenes, score=[dict(id=CLOSE, t0='S25+4', t1='S26e', gain=-1, fade_in=2., fade_out=3.)],
                chapters=[('A thousand pieces of gold', 'S1'), ('Nobody sees anything', 'S4'), ('A passer-by', 'S7'), ('Our father\'s name', 'S10'), ('Two lists', 'S12'), ('The other side', 'S14'), ('One red dot', 'S16'),
                          ('Just one word', 'S19'), ('Forty days', 'S23'), ('Two desks', 'S25')])


THUMB = dict(scene='S5', at=8.6, text='1 WORD|= GOLD', side='right', zoom=1.3, dx=-230, dy=40, hide=['DOT'])
SEO = dict(
    title='1,000 Pieces of Gold for One Mistake. Nobody Said a Word',
    alt_titles=['One Word Wrong | A Story from Ancient China', 'He Found the Mistake and Refused the Gold', 'The Book That Offered a Fortune for a Single Error'],
    description="""239 BC, the capital of Qin. Chancellor Lu Buwei hangs a book of two hundred thousand words on the market gate, and beside it a thousand pieces of gold. Whoever can add one word, or take one away, may have it all.

That offer is real history. In Chinese, people still say one word is worth a thousand pieces of gold.

This story is about what the market made of it. The farmer sees a mistake. So does the musician. So does the butcher. All of them suddenly start talking about their shoes. And then a nineteen-year-old who writes letters for two coins each looks up at the book, finds one wrong word, and is the only person in the city who does not want it corrected.

One Word Wrong is an animated short film about a book that everybody can see and nobody dares to read, a guard who cannot read at all, and a very light chest of gold. The book, the reward and the three thousand scholars come from the Records of the Grand Historian. Ji, Mian, Master Guo, Niu, Auntie Yin and Dot are fiction, and so is the sentence with the word in it.

New animated history stories on this channel. Subscribe if you like the people history forgot to write down.""",
    keywords=['ancient china story', 'lu buwei', 'lushi chunqiu', 'qin dynasty', 'warring states period', 'one word a thousand gold', 'animated history', 'stickman animation', 'animated short film', 'historical short film', 'plot twist story',
              'chinese history', 'emotional animated story', 'brother and sister story', 'stick figure film'],
    hashtags=['#AncientChina', '#AnimatedShortFilm', '#History', '#Stickman'],
    playlist='Stickman Historical Cinema: Warring States China',
    pinned_comment='Everybody in the market saw a mistake. Would you have said something, or would your shoe have started to hurt?')
