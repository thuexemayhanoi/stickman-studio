"""Eleven Minutes. English film from historical/films/WW3-03.film.txt. Entirely fictional: no real country, army, year or system.

Planted for the last quarter: the watch that has stopped at a quarter past two, the missing page from the capital, "six, if you count the missing page", and Mrs. Thorne never writing down the sentence that would hurt somebody.
"""
import numpy as np

from ...core.registry import asset, get
from ...trials.blocking import tay
from ..kit import PULL, PUSH, SLIDE, Sc, film as make

TAU = 2 * np.pi


def chr_(base, kieu=None, drop=(), add=(), **top):
    """A variant of an existing character without the things it always carries."""
    s = dict(get(base)() if kieu is None else get(base)(kieu=kieu))
    s['wear'] = [w for w in s['wear'] if w[1].__name__ not in drop] + list(add)
    s.update(top)
    return s


@asset('HC-CHR-960', 'Night cleaner without her mop', era='WW3', basis='HC-CHR-146; invented place')
def bly2():
    return chr_('HC-CHR-146', drop=('gay',))


@asset('HC-CHR-961', 'Night cook without his tray', era='WW3', basis='HC-CHR-148 (1); invented place')
def finch2():
    return chr_('HC-CHR-148', 1, drop=('khay_chao',))


@asset('HC-CHR-962', 'Listener with headphones, hands free', era='WW3', basis='HC-CHR-148 (2); invented place')
def nora():
    return chr_('HC-CHR-148', 2, drop=('_tap_phieu',))


@asset('HC-CHR-963', 'Desk clerk, hands free', era='WW3', basis='HC-CHR-148 (3); invented place')
def owen():
    return chr_('HC-CHR-148', 3, drop=('_tap_phieu',))


@asset('HC-CHR-964', 'Chairwoman without her files', era='WW3', basis='HC-CHR-147 (0); invented place')
def thorne2():
    s = chr_('HC-CHR-147', 0, drop=('_nghien_ho_so', '_thay', '_het'))
    return s


@asset('HC-CHR-965', 'Commission member with a briefcase', era='WW3', basis='HC-CHR-147 (1); invented place')
def sterne():
    return chr_('HC-CHR-147', 1)


@asset('HC-CHR-966', 'Commission member, hands free', era='WW3', basis='HC-CHR-147 (1); invented place')
def sterne2():
    return chr_('HC-CHR-147', 1, drop=('cap',))


@asset('HC-CHR-967', 'Shift captain', era='WW3', basis='HC-CHR-148 (0); invented place, no insignia')
def harrow():
    return chr_('HC-CHR-148', 0, drop=('_thay', '_het'))


@asset('HC-CHR-968', 'Shift captain without keys', era='WW3', basis='HC-CHR-148 (0); invented place, no insignia')
def harrow2():
    return chr_('HC-CHR-148', 0, drop=('_thay', '_het', 'chum_khoa'))


@asset('HC-CHR-969', 'Night cook in his own shop', era='WW3', basis='HC-CHR-148 (1) without uniform; invented place')
def finch3():
    s = chr_('HC-CHR-148', 1, drop=('khay_chao',))
    s['wear'] = [(a, f, dict(o, **({'c': '#b8604a'} if o.get('c') == '#8f9aa0' else {}))) for a, f, o in s['wear']]
    return dict(s, sleeve='#b8604a')


def dial(g, r, h, m, sec=None, ink='#22302f'):
    g.ellipse(0, 0, r, r, '#f5efdc', width=r * .10)
    for i in range(60):
        a = i * TAU / 60
        k = .78 if i % 5 == 0 else .90
        g.line([(r * k * np.sin(a), -r * k * np.cos(a)), (r * .95 * np.sin(a), -r * .95 * np.cos(a))], r * (.045 if i % 5 == 0 else .014), ink)
    for a, l, w in (((h % 12 + m / 60) * TAU / 12, .50, .085), (m * TAU / 60, .78, .055)):
        g.line([(-r * .12 * np.sin(a), r * .12 * np.cos(a)), (r * l * np.sin(a), -r * l * np.cos(a))], r * w, ink)
    if sec is not None:
        a = sec * TAU / 60
        g.line([(-r * .2 * np.sin(a), r * .2 * np.cos(a)), (r * .84 * np.sin(a), -r * .84 * np.cos(a))], r * .022, '#c9402f')
    g.ellipse(0, 0, r * .06, r * .06, '#c9402f', outline=False)


@asset('HC-VFX-960', 'Wristwatch on the inside of a wrist, close', era='WW3', basis='made for this film; plain dial, no maker', at=(0, 0), z=90, dur=8.)
def watch(g, dur=8., m0=15., m1=15., alive=0, back='#232a33', sleeve='#4a4458', span=8.):
    """m0..m1: minutes past two over `span` seconds. alive=0: it has stopped."""
    u = min(1., max(0., g.t / span))
    g.vgrad(-400, -300, 2800, 1700, [back, '#10141a'])
    g.glow(960, 460, 900, '#ffd9a0', .20)
    with g.at(960, 560 + 5 * np.sin(g.t * 1.3), rot=-9 + .5 * np.sin(g.t * .9)):
        g.limb([(-1200, 40), (-300, 14), (560, -10), (900, 6)], 420, 330, '#efc8a6')
        g.limb([(-1300, 44), (-560, 20)], 520, 470, sleeve)
        g.rect(-620, -232, 60, 484, '#e8e4dc', r=14)
        for x in (620, 700):
            g.curve([(x, -100), (x + 14, -10), (x, 90)], 5, '#c79a78', .7)
        g.limb([(0, -230), (0, 230)], 150, 150, '#4a3428')
        for y in (-196, 196):
            g.line([(-60, y), (60, y)], 4, '#8a6a4c')
        g.ellipse(0, 0, 214, 214, '#c9ad62')
        dial(g, 182, 2, m0 + (m1 - m0) * u, np.floor(g.t) if alive else 23)
        g.curve([(-130, -90), (-70, -146), (20, -164)], 12, '#ffffff', .35)


@asset('HC-VFX-961', 'Panel of keys, a hand and a drawing, close', era='WW3', basis='made for this film: twelve plain numbered keys, no real device', at=(0, 0), z=90, dur=12.)
def panel(g, dur=12., mode='slip', step=1.6):
    """mode 'slip': the finger finds the right key and presses its neighbour. 'hang': it stays in the air."""
    g.vgrad(-400, -300, 2800, 1700, ['#6d7a78', '#39464a'])
    with g.at(1420, 440, rot=7):
        g.rect(-290, -250, 580, 460, '#f6efdc')
        g.line([(-230, 120), (240, 120)], 7, '#6b9a55')
        for x, w, h in ((-180, 110, 90),):
            g.poly([(x - w / 2, 120), (x - w / 2, 120 - h), (x, 40 - h), (x + w / 2, 120 - h), (x + w / 2, 120)], '#e7a27a', width=6)
        g.line([(-60, 120), (-60, 20)], 10, '#8a5a34'); g.ellipse(-60, -14, 46, 44, '#8fbf6a', width=6)
        cc = ('#c8553f', '#3f6f9a', '#d9a23c', '#5f8f5a', '#8a5a8f', '#c8553f', '#3f6f9a')
        for i in range(7):
            x = 14 + 38 * i
            hh = 58 + 14 * ((i * 5) % 3)
            g.ellipse(x, 120 - hh - 12, 12, 12, '#f0cba8', width=4)
            g.line([(x, 120 - hh), (x, 104 - hh * .28)], 6, cc[i])
            g.line([(x, 104 - hh * .28), (x - 10, 120)], 5, cc[i]); g.line([(x, 104 - hh * .28), (x + 10, 120)], 5, cc[i])
            g.line([(x - 19, 120 - hh * .56), (x, 128 - hh), (x + 19, 120 - hh * .56)], 5, cc[i])
        g.ellipse(210, -180, 40, 40, '#f0b83c', width=6)
        g.rect(-60, -270, 120, 34, '#e2d9b8', outline=False, alpha=.85)
    g.rect(300, 180, 640, 760, '#3f4b50', r=26)
    keys = [(420 + 200 * (i % 3), 300 + 172 * (i // 3)) for i in range(12)]
    n, u = divmod(g.t / step, 1.) if mode == 'slip' else (0, .3 + .02 * np.sin(g.t * 5))
    seq = ((4, 5), (7, 7), (1, 2), (9, 10), (8, 8), (5, 4), (3, 3), (0, 1))
    want, got = seq[int(n) % len(seq)] if mode == 'slip' else (4, 4)
    e = lambda k: k * k * (3 - 2 * k)
    prev = seq[(int(n) - 1) % len(seq)][1] if n else 4
    a, b, c = np.array(keys[prev]), np.array(keys[want]), np.array(keys[got])
    p = a + (b - a) * e(min(1, u / .35)) if u < .5 else b + (c - b) * e(min(1, (u - .5) / .2))
    down = mode == 'slip' and .72 < u < .88
    for i, (x, y) in enumerate(keys):
        d = down and i == got
        g.rect(x - 78, y - 62 + 9 * d, 156, 124, '#e9e4d2' if not d else '#f7c95a', r=16)
        g.text(('1', '2', '3', '4', '5', '6', '7', '8', '9', '', '0', '')[i], x, y + 24 + 9 * d, 74, '#2a3236')
    x, y = p + np.array([26, 30 - 26 * (not down) + 3 * np.sin(g.t * 11) * (mode != 'slip')])
    g.limb([(x + 620, y + 760), (x + 300, y + 330), (x + 190, y + 190)], 300, 200, '#54606a')
    g.limb([(x + 235, y + 246), (x + 180, y + 180)], 214, 190, '#f2ede0')
    g.limb([(x + 196, y + 200), (x + 110, y + 104)], 180, 150, '#efc49c')
    for i, (q, w) in enumerate((((150, 26), 52), ((176, 66), 50), ((190, 112), 46))):
        g.limb([(x + 130, y + 90), (x + q[0], y + q[1])], 62, w, '#efc49c')
    g.limb([(x + 104, y + 110), (x + 56, y + 40), (x, y)], 66, 50, '#efc49c')
    g.ellipse(x + 6, y - 6, 15, 19, '#f8e2cc', width=3, rot=-30)


@asset('HC-VFX-962', 'Lines on a screen that turn back into rain on a window', era='WW3', basis='HC-VFX-063 run the other way', at=(0, 0), z=90, dur=8.)
def trace_to_rain(g, dur=8., hold=2.6, turn=2.2):
    g.vgrad(-400, -300, 2800, 1700, ['#131b22', '#0b1015'])
    k = min(1., max(0., (g.t - hold) / turn))
    a = g.t - (1 - k)
    with g.at(960, 540, scale=1.12):
        get('HC-VFX-063')(g, dur=dur, w=1500, h=860, doi=(a, a + 1.))


@asset('HC-VFX-963', 'Rain in the shop window', era='WW3', basis='covers the window of HC-BG-073', at=(0, 0), z=-60, dur=16.)
def shop_rain(g, dur=16.):
    import skia
    a = min(1., g.t / 2.5)
    with g.clip(skia.Path().addRect(skia.Rect.MakeLTRB(330, 236, 1110, 690))):
        g.rect(330, 236, 780, 454, '#5f7488', outline=False, alpha=.34 * a, shade_k=0)
        r = g.rng('shop rain')
        for _ in range(90):
            x, y, v = r.uniform(290, 1180), r.uniform(0, 1), r.uniform(.7, 1.1)
            y = 190 + 520 * ((y + g.t * v) % 1.)
            g.line([(x, y), (x - 5, y + 40)], 2.4, '#eaf3f6', .5 * a)


@asset('HC-PRP-960', 'Corridor sign on a foot', era='WW3', basis='made for this film', w=230, h=250)
def sign(g, turned=False):
    g.ellipse(0, -4, 46, 9, '#4a4440')
    g.rect(-5, -130, 10, 128, '#6b645c')
    g.rect(-112, -236, 224, 112, '#efe6cf', r=8)
    if turned:
        for x, y in ((-80, -206), (80, -206), (-80, -154), (80, -154)):
            g.ellipse(x, y, 4, 4, '#8a8272', outline=False)
    else:
        g.text('NO TALKING', 0, -168, 35, '#7a2f26', style='SemiBold')


@asset('HC-PRP-961', 'Washstand with a mirror, the basin running over', era='WW3', basis='made for this film', w=260, h=420)
def basin(g, run=1.):
    g.rect(-78, -420, 156, 190, '#8fa3a8', r=10)
    g.rect(-66, -408, 132, 166, '#c9dadd', r=6)
    g.line([(-40, -290), (20, -390)], 9, '#eef6f6', .6); g.line([(-10, -280), (44, -366)], 6, '#eef6f6', .5)
    g.limb([(0, -150), (0, 0)], 46, 62, '#dcd9cc')
    g.poly([(-104, -196), (104, -196), (82, -140), (0, -128), (-82, -140)], '#eeeade', smooth=False)
    g.ellipse(0, -196, 104, 15, '#f7f4ea')
    g.ellipse(0, -195, 90, 10, '#9cc3cc')
    g.limb([(0, -196), (0, -232), (26, -236), (30, -222)], 13, 11, '#a8adb0')
    if run:
        g.line([(30, -220), (30 + np.sin(g.t * 9), -196)], 8, '#cfe8ee', .9)
        for x, s in ((-92, 1.), (96, 1.3), (64, .8)):
            g.line([(x, -190), (x + 2 * np.sin(g.t * 6 * s), -4)], 6, '#b9dbe2', .75)
        g.ellipse(4, 2, 150 + 4 * np.sin(g.t), 14, '#9cc3cc', outline=False, alpha=.6)


@asset('HC-PRP-962', 'One key', era='WW3', basis='made for this film', w=30, h=60, held=True)
def key(g, held=True, k=1.7):
    g.c.scale(k, k)
    g.ellipse(0, -14, 11, 11, '#d9b24a')
    g.ellipse(0, -14, 5, 5, '#5a4a2a', outline=False)
    g.line([(0, -4), (0, 26)], 7, '#d9b24a')
    g.line([(0, 14), (9, 14)], 5, '#d9b24a'); g.line([(0, 23), (11, 23)], 5, '#d9b24a')


@asset('HC-PRP-963', 'Three wall sockets, one plug', era='WW3', basis='made for this film', w=230, h=70)
def sockets(g, plug=1, near=0):
    for i, x in enumerate((-78, 0, 78)):
        g.rect(x - 30, -58, 60, 56, '#ece8da', r=7)
        for k in (-9, 9):
            g.ellipse(x + k, -32, 4.4, 4.4, '#2a3030', outline=False)
        g.text(str(i + 1), x, -64, 24, '#d9d6c0')
    if plug:
        g.curve([(78, -30), (140, -6), (210, -20), (260, -160)], 8, '#2f2a2a')
        g.rect(58, -50, 40, 38, '#3a3434', r=8)
    else:
        w = 4 * np.sin(g.t * 3) * np.exp(-g.t * .2)
        g.curve([(120 + w, 6), (170, 0), (220, -20), (260, -160)], 8, '#2f2a2a')
        g.rect(92 + w, -10, 40, 30, '#3a3434', r=8)
        for y in (-3, 12):
            g.line([(92 + w, y), (78 + w, y)], 5, '#c9cdd0')


@asset('HC-PRP-964', 'The order, with or without porridge', era='WW3', basis='made for this film; the print is only lines', w=120, h=30)
def order(g, wet=0):
    g.poly([(-56, 0), (52, 0), (60, -12), (-46, -12)], '#f7f1df')
    for i in range(3):
        g.line([(-38 + 2 * i, -3 - 3 * i), (40 - 8 * i, -3 - 3 * i)], 1.6, '#5a5550')
    if wet:
        g.poly([(-64, 3), (-58, -14), (-26, -22), (8, -18), (34, -25), (62, -12), (70, 3), (58, 26), (50, 4), (-30, 5), (-40, 40), (-48, 5)], '#efe4c0', smooth=True)
        for x, y in ((-34, -10), (-6, -13), (20, -8), (44, -12), (-42, 18)):
            g.line([(x, y), (x + 7, y - 3)], 4, '#5f9a4a')
        g.poly([(4, -20), (34, -44), (48, -22), (30, -14)], '#dfe4e6')


@asset('HC-PRP-965', 'Front of the commission table, with a tape recorder', era='WW3', basis='covers the table of HC-BG-116 so that people can sit behind it', w=990, h=150)
def bench(g, rec=1., files=0, keys=0):
    f = lambda x: -132 - 34 * (1 - (x / 490) ** 2)
    xs = np.linspace(-490, 490, 21)
    g.poly([(x, f(x)) for x in xs] + [(490, -4), (-490, -4)], '#7d5338')
    for k in range(1, 12):
        x = -490 + 82 * k
        g.line([(x, f(x) + 14), (x, -8)], 4, '#4a2f20', .7)
    g.curve([(x, f(x)) for x in xs], 24, '#a97b57')
    g.curve([(x, f(x) - 8) for x in xs], 5, '#d2ab84', .8)
    with g.at(290, f(290) - 10):
        g.rect(-70, -54, 140, 54, '#5f6e6a', r=8)
        a = g.t * 2.4 * rec
        for x in (-32, 32):
            g.ellipse(x, -31, 20, 20, '#c9d0d0')
            for i in range(3):
                z = a + i * TAU / 3
                g.line([(x, -31), (x + 15 * np.cos(z), -31 + 15 * np.sin(z))], 4, '#4a5558')
        g.ellipse(56, -9, 5, 5, '#e2503c' if rec else '#5a3a36', outline=False)
        if rec:
            g.glow(56, -9, 20, '#ff6a4a', .5)
    for x in (-330, -170, 60, 410):
        y = f(x) - 8
        g.poly([(x - 38, y), (x + 42, y), (x + 36, y - 9), (x - 34, y - 9)], '#f4efdc')
    for i in range(files):
        g.poly([(-70, f(0) - 10 - 9 * i), (42, f(0) - 10 - 9 * i), (36, f(0) - 19 - 9 * i), (-64, f(0) - 19 - 9 * i)], ('#8a5a3c', '#c9a45a', '#5f7d78', '#a8604a', '#6e6482')[i % 5])
    if keys:
        with g.at(-420, f(-420) - 10):
            g.curve([(30 * np.cos(a), -9 + 11 * np.sin(a)) for a in np.linspace(0, TAU, 17)], 5, '#b98f3a')
            for i in range(5):
                x, y = 26 + 3 * i, -10 + 3 * i
                g.line([(x, y), (x + 40 + 4 * i, y - 6 + 3 * i)], 7, '#d9b24a')
                g.line([(x + 36 + 4 * i, y - 5 + 3 * i), (x + 36 + 4 * i, y + 3 + 3 * i)], 4, '#d9b24a')
                g.ellipse(x, y, 8, 6, '#c9a24a', width=2)


@asset('HC-PRP-966', 'Office chair', era='WW3', basis='seat height of HC-PRP-006', w=130, h=200)
def chair(g, flip=1):
    g.line([(-46, -88), (-54 * flip, -190)], 11, '#5f5148')
    g.rect(-66 if flip > 0 else 16, -200, 50, 56, '#8a5a44', r=8)
    g.rect(-54, -96, 108, 16, '#8a5a44', r=6)
    for x in (-44, 44):
        g.line([(x, -80), (x * 1.12, 0)], 9, '#4f4640')


@asset('HC-PRP-967', 'Biscuit', era='WW3', basis='made for this film', w=30, h=30, held=True)
def biscuit(g, k=1., held=True):
    if k > .2:
        g.poly([(-20 * k, -15), (20 * k, -15), (22 * k - 3, 0), (20 * k, 15), (-20 * k, 15)], '#d9a85a')
        for x, y in ((-10, -6), (3, 4), (-6, 8), (8, -7)):
            if abs(x) < 18 * k:
                g.ellipse(x, y, 2, 2, '#8a5a2c', outline=False)
    else:
        for x, y in ((-6, 0), (3, -3), (0, 5), (8, 3)):
            g.ellipse(x, y, 3, 3, '#d9a85a', width=1.4)


@asset('HC-PRP-968', 'Shop table with six bowls', era='WW3', basis='made for this film', w=1120, h=150)
def table(g, at=(-380, -190, 0, 140, 330, 500)):
    for x in (-500, 500):
        g.rect(x - 11, -120, 22, 120, '#7a4a34')
    g.rect(-560, -134, 1120, 26, '#f4efe2', r=5)
    g.poly([(-560, -112), (560, -112), (548, -66), (430, -78), (300, -64), (150, -78), (0, -64), (-150, -78), (-300, -64), (-430, -78), (-548, -66)], '#fbf8ee')
    for i, x in enumerate(at):
        g.poly([(x - 36, -164), (x + 36, -164), (x + 20, -134), (x - 20, -134)], '#4f84bd' if i % 2 else '#e9ecec')
        g.ellipse(x, -164, 36, 7, '#efe4c0')
        g.line([(x - 8, -166), (x + 2, -168)], 3, '#5f9a4a')
        for k in (-8, 8):
            w = 6 * np.sin(g.t * 1.4 + i + k)
            g.curve([(x + k, -174), (x + k + w, -196), (x + k - w, -220)], 4, '#ffffff', .35)


@asset('HC-PRP-969', 'Wall clock running from four minutes past to a quarter past two', era='WW3', basis='covers the clock of HC-BG-114', w=350, h=350)
def fast_clock(g, m0=4., m1=15., span=40., delay=0.):
    u = min(1., max(0., (g.t - delay) / span))
    g.ellipse(0, 0, 172, 172, '#2f3a3a')
    dial(g, 156, 2, m0 + (m1 - m0) * u, np.floor(g.t))


BLY, BLY_MOP, FINCH, FINCH_TRAY, NORA, OWEN, HARROW, HARROW2, THORNE2, STERNE, STERNE2, KETTLE = ('HC-CHR-960', 'HC-CHR-146', 'HC-CHR-961', 'HC-CHR-971', 'HC-CHR-962', 'HC-CHR-963', 'HC-CHR-967', 'HC-CHR-968', 'HC-CHR-964', 'HC-CHR-965', 'HC-CHR-966', 'HC-CHR-130')


@asset('HC-CHR-971', 'Night cook with his tray', era='WW3', basis='HC-CHR-148 (1); invented place')
def finch1():
    return chr_('HC-CHR-148', 1)


V = dict(BLY='EN-27', FINCH='EN-03', NORA='EN-22', OWEN='EN-04', HARROW='EN-07', THORNE='EN-31', STERNE='EN-05', KETTLE='EN-08', LOUD='EN-32', BOY='EN-11')
HOLD, TENSE, SOFT, LIGHT, EMPTY = 'HC-MUS-058', 'HC-MUS-076', 'HC-MUS-005', 'HC-MUS-068', 'HC-MUS-020'
TICK, RAIN, BENCH, STEP, ROOM, PEN = 'HC-SFX-020', 'HC-SFX-105', 'HC-SFX-166', 'HC-SFX-038', 'HC-SFX-179', 'HC-SFX-174'
SIT = 'HC-MOT-006'
LOUDSPEAKER = dict(space='radio')


def night(id, title, m=4, desk=True, wet=0, order=True, **o):
    """The duty room. Owen's chair is at 800, the desk with the machine to its left."""
    s = Sc(id, title, 'HC-BG-114', 'trung_tinh', 'office', bg_opts=dict(kim=(2, m), **o))
    if desk:
        s.prop('HC-PRP-155', 430, 896, z=-10, scale=1.25)
        if order:
            s.prop('HC-PRP-964', 672, 726, z=-8, wet=wet)
    return s.amb(TICK, 0).amb(RAIN, -8)


def corridor(id, title, turned=False, mua=True, gio='sang', **o):
    s = Sc(id, title, 'HC-BG-115', 'trung_tinh', 'hall', bg_opts=dict(mua=mua, gio=gio, **o))
    s.prop('HC-PRP-960', 1670, 900, z=-30, turned=turned)
    return s.amb(RAIN if mua else 'HC-SFX-053', -5).amb(ROOM, -8)


def hearing(id, title, gio='sang', rec=1., files=0, keys=0, mua=True, sterne=True):
    s = Sc(id, title, 'HC-BG-116', 'trung_tinh', 'hall', bg_opts=dict(gio=gio, mua=mua, nuoc=False))
    s.who('THORNE', THORNE2, 1500, -1, 'sit_table', V['THORNE'], y=806, z=-20)
    if sterne:
        s.who('STERNE', STERNE2, 1240, -1, 'sit_table', V['STERNE'], y=806, z=-20)
    s.prop('HC-PRP-965', 1390, 850, z=-6, rec=rec, files=files, keys=keys)
    if mua:
        s.amb(RAIN, -7)
    return s.amb(ROOM, -5)


def office(id, title, look='ww1_van_phong'):
    s = Sc(id, title, 'HC-BG-004', look, 'office')
    return s.amb(RAIN, -9).amb(TICK, -4)


def s1():
    s = night('S1', 'Confirm')
    s.who('OWEN', OWEN, 800, -1, SIT, V['OWEN'], emo='calm').prop('HC-PRP-966', 806, z=-6, flip=-1)
    s.shot('WS', on='OWEN', at=(900, 470, .94), lines=[('KE', 'At four minutes past two in the morning, Station Six received an order.', dict(wait=.9)), ('LOUD', 'Station Six. Confirm.', dict(LOUDSPEAKER, wait=.4))], do=[('L1', 'OWEN', 'emo', 'HC-MOT-059')], cam=PUSH, post=.3)
    s.shot('CU', on='OWEN', lines=[('KE', 'It had to answer at once.', dict(wait=.2)), ('KE', 'It answered eleven minutes later.', dict(wait=.6))], do=[(0, 'OWEN', 'look', (660, 700)), (0, 'OWEN', 'emo', 'HC-MOT-057')], post=.4)
    s.shot('WS', on='OWEN', at=(900, 470, .94), lines=[('KE', 'By then the order had been withdrawn. It was a mistake.', dict(wait=3.2)), ('KE', 'If Station Six had been on time, there would be nobody left to call it a mistake.', dict(wait=.4)), ('KE', 'This is a film about those eleven minutes. Almost everybody in it is lying.', dict(wait=.7))], post=.7)
    s.card('ELEVEN MINUTES', 'A place that does not exist. A war that did not start.', 'S2+.2', 'S2+4.6')
    s.music(HOLD, -4, t0='S0', fade_in=2.)
    return s


def s2():
    s = corridor('S2', 'No talking')
    X = dict(BLY=430, FINCH=690, NORA=950, OWEN=1190, HARROW=1430)
    for k, c, f in (('BLY', BLY_MOP, 1), ('FINCH', FINCH, 1), ('NORA', NORA, 1), ('OWEN', OWEN, -1), ('HARROW', HARROW, -1)):
        s.who(k, c, X[k], f, 'HC-MOT-006' if k != 'BLY' else 'HC-MOT-004', V[k])
        if k != 'BLY':
            s.prop('HC-PRP-966', X[k], z=-6, flip=f)
    s.tell(['Five people had been on duty that night.', 'They were not allowed to say one word to each other until the hearing was over.'], 'WS', on=['FINCH', 'OWEN'], cam=SLIDE, sfx=[(1.2, BENCH, -6)], post=.3)
    s.talk(('FINCH', 'Good m... Oh. Right. No talking.', dict(emo='smile', frame='MS')),
           ('BLY', "No talking to each other. I'm talking to the floor. You're very dirty, floor.", dict(emo='firm', frame='MCU', wait=.6, post=.7)), wide=None, over=False, every=9)
    s.shot('MS', on=['OWEN', 'HARROW'], lines=[('KE', 'Each of them had a secret about that night. Each of them was sure that it was the only one.', dict(wait=.4))], do=[(0, 'OWEN', 'look', (1100, 860)), (0, 'HARROW', 'look', (1900, 560)), (0, 'OWEN', 'emo', 'HC-MOT-056')], post=.6)
    return s


def s3():
    s = hearing('S3', 'One name')
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S1+.1', t1='S2', giay='thu', cho=.2, size=84, c='#2b3f63', speed=34., lines=['02:04   Order received.', '           Confirm at once.', '', '', '02:15   Correction. False alarm.'])
    s.tell('The commission had a table, a tape recorder, and a problem.', 'WS', on=['STERNE', 'THORNE'], dx=-240, cam=PUSH, sfx=[(1., PEN, -2)], post=.2)
    s.shot('MS', on='STERNE', lines=[('STERNE', 'Four minutes past two. The order arrives. Station Six must confirm.', dict(wait=.7)), ('STERNE', 'And then nothing. For eleven minutes, not one line in the book.', dict(wait=1.))], post=.5)
    s.talk(('THORNE', 'At a quarter past two, a correction. False alarm.', dict(emo='calm', wait=.4)),
           ('STERNE', "They couldn't know that. False or not, somebody in that room did not do their job.", dict(emo='angry', wait=.3)),
           ('THORNE', "Yes. Let's find out who.", dict(emo='calm', wait=.7, post=.5)), wide='MS', every=9, over=False)
    s.shot('MCU', on='STERNE', lines=[('KE', 'Mr. Sterne needed one name by Friday. He had already sharpened a pencil for it.', dict(wait=.4))], sfx=[(.3, PEN, 0), (1.1, PEN, 0), (1.9, PEN, 0)], do=[(0, 'STERNE', 'look', 'cam'), (0, 'STERNE', 'emo', 'HC-MOT-063')], post=.4)
    return s.cut('page')


def s4():
    s = hearing('S4', 'The floor')
    s.who('BLY', BLY_MOP, 830, 1, 'HC-MOT-004', V['BLY'])
    s.talk(('STERNE', 'At four minutes past two, where were you?', dict(emo='firm', wait=.4)),
           ('BLY', "On the floor. I'm always on the floor. I'm the cleaner.", dict(emo='calm', wait=.4)),
           ('STERNE', 'Did you see anything unusual?', dict(emo='firm')),
           ('BLY', 'Yes. The gentlemen had dirty boots. I have told them and told them.', dict(emo='angry', wait=.3, act='stamp', post=.4)),
           ('STERNE', 'Did anybody tell you what the order meant?', dict(emo='doubt')),
           ('BLY', "Nobody tells the cleaner anything. That's how the cleaner hears everything.", dict(emo='firm', wait=.4, post=.7)), wide='FS', every=9, over=False)
    s.shot('MS', on='BLY', at=(830, 800, 2.6), lines=[('KE', 'Under her chair, one shoe was rubbing the floor. It had not stopped since she came in.', dict(wait=.3))], do=[(.2, 'BLY', 'base', 'HC-MOT-164')], sfx=[(.4, STEP, -6, 0., 4.)], post=.5)
    s.music(LIGHT, -6, fade_in=1.)
    return s.cut('ripple')


def s5():
    s = night('S5', "Mrs. Bly's eleven minutes", m=5)
    s.who('OWEN', OWEN, 800, -1, SIT, V['OWEN'], emo='afraid').prop('HC-PRP-966', 806, z=-6, flip=-1)
    s.who('BLY', BLY_MOP, 1120, -1, 'HC-MOT-164', V['BLY'])
    s.prop('HC-PRP-963', 400, 846, z=-14, plug=1, t1='S3').prop('HC-PRP-963', 400, 846, z=-14, plug=0, t0='S3')
    s.shot('FS', on=['OWEN', 'BLY'], at=(820, 760, 1.75), cam=SLIDE, lines=[('KE', 'This is what she did not tell them.', dict(wait=.5)), ('LOUD', 'Station Six. Confirm. Station Six. Confirm.', dict(LOUDSPEAKER, wait=.4))], sfx=[(.2, 'HC-SFX-147', -8)], post=.2)
    s.talk(('BLY', 'Look at the state of this floor. This needs doing. This needs doing now.', dict(emo='worried', frame='MS')),
           ('OWEN', 'Mrs. Bly, please. Could you wait outside?', dict(emo='afraid', frame='MCU')), wide=None, over=False, every=9)
    s.shot('MS', on='OWEN', at=(560, 810, 2.3), lines=[('KE', 'Under the desk there were three sockets. She had cleaned around them for nine years, and she believed that number three was the machine.', dict(wait=.5))], do=[(0, 'BLY', 'move', 1010, dict(dur=3., gait='HC-MOT-024'))], sfx=[(7.6, 'HC-SFX-163', 0)], post=.6)
    s.shot('CU', on='BLY', lines=[('BLY', "If the sky's going to fall in, it can fall on a clean floor.", dict(emo='firm', wait=.7))], do=[(0, 'BLY', 'look', 'cam'), (0, 'BLY', 'emo', 'HC-MOT-063')], post=1.2)
    s.music(HOLD, -6, t0='S2', fade_in=1.5)
    return s


def s6():
    s = hearing('S6', 'Number three')
    s.who('BLY', BLY_MOP, 830, 1, 'HC-MOT-004', V['BLY'], emo='worried')
    s.talk(('THORNE', 'You had to plug in your floor polisher, Mrs. Bly. Which socket did you use?', dict(emo='calm', wait=.4)),
           ('BLY', "Whichever was free. I'm not an educated woman. I don't remember number three.", dict(emo='worried', wait=.5, hear='surprised', post=.6)),
           ('STERNE', "We haven't said anything about number three.", dict(emo='surprised')),
           ('BLY', "And I've just told you that I don't remember it.", dict(emo='firm', wait=.4, post=.8)), wide='FS', every=9, over=False)
    s.shot('MCU', on='THORNE', lines=[('KE', 'Mrs. Thorne poured her a glass of water. She did not write the last two sentences down.', dict(wait=.5))], do=[(0, 'THORNE', 'look', (1380, 760)), (.3, 'THORNE', 'emo', 'HC-MOT-051')], sfx=[(.4, 'HC-SFX-130', -2)], post=.7)
    return s.cut('page')


def s7():
    s = hearing('S7', 'On purpose')
    s.who('FINCH', FINCH, 830, 1, 'stand', V['FINCH'], emo='afraid')
    s.talk(('FINCH', "It was rice porridge! With onion! I put pepper in it. The captain hates pepper, I know he does, and I did it anyway!", dict(emo='afraid', wait=.2, act='shrug')),
           ('STERNE', 'Nobody has asked you anything yet.', dict(emo='tired', wait=.3)),
           ('FINCH', 'Sorry. Please ask me something.', dict(emo='worried', wait=.2)),
           ('STERNE', 'When did you enter the duty room?', dict(emo='firm', wait=.3)),
           ('FINCH', "Five past two! But I didn't go in at five past two on purpose!", dict(emo='afraid')),
           ('THORNE', 'Nobody said that you did.', dict(emo='calm', to='FINCH', wait=.4)),
           ('FINCH', "Good. Because I didn't. On purpose.", dict(emo='fading_smile', wait=.6, post=.8)), wide='FS', every=9, over=False)
    s.music(LIGHT, -6)
    return s.cut('ripple')


def s8():
    s = night('S8', "Finch's eleven minutes", m=6, order=False)
    s.who('OWEN', OWEN, 800, -1, SIT, V['OWEN'], emo='afraid').prop('HC-PRP-966', 806, z=-6, flip=-1)
    s.who('TRAY', FINCH_TRAY, 1330, -1, 'HC-MOT-011', V['FINCH'], emo='smile')
    s.who('FINCH', FINCH, 960, -1, 'stand', V['FINCH'], emo='afraid', hidden=True)
    s.prop('HC-PRP-964', 672, 726, z=-8, t1='S3').prop('HC-PRP-964', 672, 726, z=-8, wet=1, t0='S3')
    s.shot('FS', on=['OWEN', 'TRAY'], cam=PUSH, lines=[('TRAY', 'Porridge, everybody! Careful, it is very...', dict(wait=.4))], do=[(0, 'TRAY', 'move', 980, dict(dur=3.4, gait='HC-MOT-023'))], sfx=[(.2, STEP, -2, .3, 3.), (.6, 'HC-SFX-126', -4)], post=.4)
    s.shot('CU', on='TRAY', lines=[('KE', "The order was lying on the desk. Finch could read upside down. Cooks learn it from other people's menus.", dict(wait=.5)), ('KE', 'He read two words.', dict(wait=.4))], do=[(0, 'TRAY', 'look', (680, 720)), ('L1', 'TRAY', 'emo', 'HC-MOT-057')], post=1.1)
    s.shot('MS', on=['OWEN', 'TRAY'], dur=1.7, do=[(.1, 'TRAY', 'move', 900, dict(dur=.7, gait='HC-MOT-021')), (.5, 'OWEN', 'emo', 'HC-MOT-059')], sfx=[(1.1, 'HC-SFX-180', -5), (1.3, 'HC-SFX-126', 3)])
    s.shot('MS', on=['OWEN', 'FINCH'], lines=[('FINCH', "Oh no! Don't touch it! It's hot! Let me wipe it. Oh. I'm making it worse.", dict(wait=.4))], do=[(0, 'TRAY', 'hide'), (0, 'FINCH', 'show'), (0, 'FINCH', 'look', (680, 720)), (0, 'OWEN', 'look', (680, 720)), (.4, 'FINCH', 'gesture', 'HC-MOT-046')], post=.2)
    s.talk(('OWEN', "The order! Finch, that's the order!", dict(emo='afraid')),
           ('FINCH', 'It just says onion now. Should you ask them to send it again?', dict(emo='worried', wait=.5, post=1.)), wide=None, over=False, every=9)
    s.music(HOLD, -6, t0='S1', fade_in=1.5)
    return s


def s9():
    s = office('S9', 'The missing page')
    s.who('THORNE', THORNE2, 1090, -1, 'sit_table', V['THORNE'], y=815, z=-30)
    s.who('STERNE', STERNE, 800, 1, 'formal', V['STERNE'], z=-34)
    s.vfx('HC-VFX-960', 0, 0, z=90, screen=True, t0='S6')
    s.talk(('STERNE', 'The cleaner is lying. So is the cook. One of them did it.', dict(emo='firm', wait=.5)),
           ('THORNE', 'Or both of them.', dict(emo='calm', wait=.4)),
           ('STERNE', "Two people who hardly know each other, in the same five minutes? That doesn't happen.", dict(emo='doubt', wait=.3)),
           ('THORNE', "No. It doesn't sound likely.", dict(emo='calm', wait=.4, post=.4)), wide='FS', every=9, over=False)
    s.shot('MS', on=['STERNE', 'THORNE'], lines=[('STERNE', 'And the capital has lost a page. After two minutes of silence, somebody there had to call the next station. Nobody called. Who was on that line?', dict(wait=.5)), ('THORNE', 'The page is missing, Mr. Sterne.', dict(wait=.9))], do=[('L1', 'THORNE', 'emo', 'HC-MOT-051'), ('L1', 'THORNE', 'look', (900, 760))], post=.7)
    s.hush('CU', 'THORNE', 2.2, emo='tired', do=[(0, 'THORNE', 'look', (960, 800))])
    s.tell(['Her watch had stopped at a quarter past two.', "She hadn't taken it to be mended. She hadn't taken it off, either."], 'CU', on='THORNE', post=1.)
    s.music(TENSE, -7, t0='S1', fade_in=2.)
    return s.cut('ink')


def s10():
    s = hearing('S10', 'The word')
    s.who('NORA', NORA, 830, 1, 'formal', V['NORA'])
    s.talk(('STERNE', 'You have translated their radio for twelve years. Why did you need to hear this message three times?', dict(emo='firm', wait=.4)),
           ('NORA', 'May I close my eyes? I hear better.', dict(emo='calm', wait=.6, post=.3)),
           ('NORA', 'They have a word over there. Say it quickly, and it means, we are coming over. Say it slowly, and it means, we are going home.', dict(emo='listening', wait=.6, frame='CU')),
           ('STERNE', 'And which was it?', dict(emo='doubt', wait=.4)),
           ('NORA', 'That depends on whether the man is running.', dict(emo='calm', wait=.6, hear='doubt')),
           ('STERNE', 'Was he running?', dict(emo='angry')),
           ('NORA', 'No. He was sitting down. He was about eighteen.', dict(emo='tender', wait=.7)),
           ('STERNE', 'How can you hear that a man is sitting down?', dict(emo='surprised')),
           ('NORA', "How can you not?", dict(emo='calm', wait=.4, post=1.)), wide='FS', every=9, over=False)
    return s.cut('ripple')


def s11():
    s = night('S11', "Nora's eleven minutes", m=8, wet=1)
    s.who('NORA', NORA, 1190, 1, 'stand', V['NORA'], emo='listening')
    s.who('HARROW', HARROW, 1470, -1, 'formal', V['HARROW'], emo='firm')
    s.who('OWEN', OWEN, 800, -1, SIT, V['OWEN'], emo='afraid').prop('HC-PRP-966', 806, z=-6, flip=-1)
    s.shot('CU', on='NORA', cam=PUSH, lines=[('BOY', 'Hello? Hello? Do you see it too?', dict(space='phone', wait=1.2)), ('KE', 'It was a voice from the other side of the mountains. It was perfectly clear.', dict(wait=.9)), ('KE', 'It was shaking. And behind it, very quietly, something was falling on a roof.', dict(wait=.4))], do=[(0, 'NORA', 'look', (1500, 500)), ('L1', 'NORA', 'emo', 'HC-MOT-054')], sfx=[(.2, 'HC-SFX-057', -9), ('L2', 'HC-SFX-105', 2)], post=1.3)
    s.shot('MS', on=['NORA', 'HARROW'], lines=[('NORA', "It's not clear. I need to hear it again.", dict(wait=.4)), ('HARROW', 'How many times is that?', dict(wait=.4)), ('NORA', 'Once. The other two were practice.', dict(wait=.6))], do=[(0, 'NORA', 'look', 'HARROW'), (0, 'HARROW', 'look', 'NORA'), ('L0', 'NORA', 'emo', 'HC-MOT-051'), ('L0', 'NORA', 'gesture', 'HC-MOT-203')], post=.5)
    s.shot('CU', on='HARROW', lines=[('KE', 'The captain looked at her for a while. Then he looked at the clock, and let her listen.', dict(wait=.4))], do=[(0, 'HARROW', 'look', 'NORA'), (2.6, 'HARROW', 'look', (860, 200)), (0, 'HARROW', 'emo', 'HC-MOT-061')], sfx=[(2.8, TICK, 3, 0., 3.)], post=.7)
    s.music(HOLD, -6, fade_in=2.)
    return s


def s12():
    s = corridor('S12', 'Biscuit', gio='chieu')
    X = dict(BLY=430, FINCH=690, NORA=950, OWEN=1190, HARROW=1430)
    for k, c, f in (('BLY', BLY, 1), ('FINCH', FINCH, 1), ('NORA', NORA, 1), ('OWEN', OWEN, 1), ('HARROW', HARROW, -1)):
        s.who(k, c, X[k], f, SIT, V[k])
        s.prop('HC-PRP-966', X[k], z=-6, flip=f)
    s.shot('MS', on=['BLY', 'FINCH'], lines=[('BLY', 'Bench. Are you hungry, bench?', dict(wait=.6)), ('FINCH', 'The bench is starving.', dict(wait=.5))], do=[(0, 'BLY', 'hold', {'n': ('HC-PRP-967', dict(k=1.))}), (0, 'BLY', 'look', (560, 800)), ('L1', 'FINCH', 'look', (560, 800)), ('L1', 'FINCH', 'emo', 'HC-MOT-052'), ('L1e', 'BLY', 'gesture', 'HC-MOT-028'), ('L1e+.7', 'BLY', 'drop', 'n'), ('L1e+.7', 'FINCH', 'hold', {'n': ('HC-PRP-967', dict(k=.8))})], post=1.6)
    s.shot('MS', on=['NORA', 'OWEN'], dx=-40, lines=[('KE', 'One biscuit went along the bench. Everybody broke off a piece, and nobody looked at anybody.', dict(wait=.3)), ('KE', 'By the time it got to the captain, it was crumbs.', dict(wait=.5))],
           do=[(0, 'FINCH', 'hold', {'n': ('HC-PRP-967', dict(k=.8))}), (1.4, 'FINCH', 'drop', 'n'), (1.4, 'NORA', 'hold', {'n': ('HC-PRP-967', dict(k=.6))}), (3., 'NORA', 'drop', 'n'), (3., 'OWEN', 'hold', {'n': ('HC-PRP-967', dict(k=.4))}), (4.8, 'OWEN', 'drop', 'n'), (4.8, 'HARROW', 'hold', {'n': ('HC-PRP-967', dict(k=.1))})], cam=SLIDE, sfx=[(.4, 'HC-SFX-040', -8)], post=.3)
    s.shot('MCU', on='HARROW', lines=[('KE', 'He looked at them for a long time. Then he ate them, one after another, like orders.', dict(wait=.8))], do=[(0, 'HARROW', 'hold', {'n': ('HC-PRP-967', dict(k=.1))}), (0, 'HARROW', 'look', (1380, 760)), (2.6, 'HARROW', 'emo', 'HC-MOT-062')], post=1.)
    s.music(SOFT, -5, fade_in=1.5)
    return s


def s13():
    s = hearing('S13', 'Three times', gio='toi')
    s.who('OWEN', OWEN, 830, 1, 'formal', V['OWEN'], emo='afraid')
    s.talk(('STERNE', 'Owen Pike. You typed the confirmation. How many times?', dict(emo='firm', wait=.4)),
           ('OWEN', 'Three times, sir.', dict(emo='afraid', wait=.3)),
           ('STERNE', 'The first two were wrong. How often do you practise that code?', dict(emo='firm')),
           ('OWEN', 'Every day, sir.', dict(wait=.3)),
           ('STERNE', 'And every day it is right?', dict(emo='firm')),
           ('OWEN', 'Yes, sir.', dict(emo='worried', wait=.4)),
           ('STERNE', 'Except that night.', dict(emo='firm', wait=.3)),
           ('OWEN', 'Yes, sir.', dict(emo='sad', tone='quiet', wait=1.1, post=.8)), wide='FS', every=9, over=False)
    s.shot('MS', on='OWEN', at=(860, 700, 2.4), lines=[('KE', "His fingers were tapping on his leg. He didn't know it.", dict(wait=.4)), ('KE', 'Mrs. Thorne watched them. It was the code. All eleven numbers. Perfect.', dict(wait=.6))], do=[(0, 'OWEN', 'gesture', 'HC-MOT-046'), (4., 'OWEN', 'gesture', 'HC-MOT-046')], sfx=[(.3, 'HC-SFX-174', -8), (4., 'HC-SFX-174', -8)], post=.8)
    s.hush('CU', 'THORNE', 1.8, emo='tender', do=[(0, 'THORNE', 'look', (860, 780))])
    return s.cut('ripple')


def s14():
    s = night('S14', "Owen's eleven minutes", m=11, wet=1)
    s.who('OWEN', OWEN, 800, -1, SIT, V['OWEN'], emo='afraid').prop('HC-PRP-966', 806, z=-6, flip=-1)
    s.who('HARROW', HARROW, 1160, -1, 'formal', V['HARROW'], emo='firm')
    s.vfx('HC-VFX-961', 0, 0, z=90, screen=True, t0='S0', t1='S1', mode='slip').vfx('HC-VFX-961', 0, 0, z=90, screen=True, t0='S4', mode='hang')
    s.shot('CU', on='OWEN', lines=[('KE', "On his desk there was a drawing by his sister. A house, a tree, and a lot of people holding hands.", dict(wait=.8)), ('KE', 'She was seven. She did not know how to draw people one at a time.', dict(wait=.4))], sfx=[(1.1, 'HC-SFX-174', -4), (2.7, 'HC-SFX-174', -4), (4.3, 'HC-SFX-174', -4), (5.9, 'HC-SFX-174', -4), (7.5, 'HC-SFX-174', -4), (9.1, 'HC-SFX-174', -4)], post=.4)
    s.talk(('OWEN', "Sir. I... I've made a mistake.", dict(emo='afraid', wait=.4)),
           ('HARROW', 'Again.', dict(emo='firm', wait=.5, post=1.2)), wide='MS', every=9, over=False)
    s.shot('MS', on=['OWEN', 'HARROW'], lines=[('OWEN', "Sir, I've made it again.", dict(wait=.4)), ('HARROW', 'Breathe, boy. Take as long as you need.', dict(tone='quiet', wait=1.))], do=[(0, 'HARROW', 'look', 'OWEN'), (0, 'OWEN', 'look', 'HARROW'), ('L1', 'HARROW', 'emo', 'HC-MOT-062'), ('L1', 'OWEN', 'emo', 'HC-MOT-059')], post=1.2)
    s.shot('CU', on='OWEN', lines=[('KE', 'For the third time, his finger went to the first number. It stayed in the air above it.', dict(wait=.5))], sfx=[(.2, 'HC-SFX-060', -2)], post=.8)
    s.music(HOLD, -5, fade_in=1.5)
    return s


def s15():
    s = hearing('S15', 'Four minutes', keys=1)
    s.who('HARROW', HARROW2, 800, 1, 'formal', V['HARROW'], emo='firm')
    s.shot('FS', on=['HARROW', 'STERNE', 'THORNE'], lines=[('KE', 'Captain Harrow put his keys on the table. He put them down straight.', dict(wait=.5))], sfx=[(.6, 'HC-SFX-164', 0)], post=.4)
    s.talk(('HARROW', 'It was my shift, so it was my fault. Please leave the others alone.', dict(emo='firm', wait=.3)),
           ('THORNE', 'What was your fault, Captain?', dict(emo='calm', wait=.4)),
           ('HARROW', 'Slowness.', dict(emo='firm', wait=.6)),
           ('STERNE', 'The order could not go out without your key. Where was it?', dict(emo='firm')),
           ('HARROW', "I couldn't find it. I was washing my hands.", dict(emo='firm', wait=.4)),
           ('THORNE', 'For four minutes. How dirty were they?', dict(emo='calm', wait=.5, hear='worried', post=.9)),
           ('HARROW', 'They were going to be.', dict(tone='quiet', emo='sad', wait=.8, post=1.8)), wide=None, every=9, over=False)
    return s.cut('ripple')


def s16():
    s = Sc('S16', "The captain's eleven minutes", 'HC-BG-022', 'ww3_phong_day', 'room', bg_opts=dict(may=False))
    s.prop('HC-PRP-961', 1130, 896, z=-10)
    s.who('HARROW', HARROW, 930, 1, 'stand', V['HARROW'], emo='firm', hold={'n': 'HC-PRP-962'})
    s.place('The washroom of Station Six')
    s.shot('MS', on='HARROW', dx=60, cam=PUSH, lines=[('KE', "The key wasn't lost. It was in his hand.", dict(wait=1.4))], do=[(0, 'HARROW', 'look', (1130, 560))], sfx=[(0, 'HC-SFX-130', 2, 0., 6.)], post=.5)
    s.shot('CU', on='HARROW', lines=[('KE', 'He had done what he was told for twenty-six years. He looked in the mirror, to see who was going to do it this time.', dict(wait=.5))], do=[(0, 'HARROW', 'look', (1130, 600)), (3.8, 'HARROW', 'emo', 'HC-MOT-061')], post=1.1)
    s.shot('MS', on='HARROW', dx=50, lines=[('KE', 'He put the key in his inside pocket. He did up the button. And he went out to look for it.', dict(wait=.4))], do=[(.3, 'HARROW', 'gesture', 'HC-MOT-035'), (1.5, 'HARROW', 'drop', 'n'), ('L0e-1.4', 'HARROW', 'move', 560, dict(dur=2.4, gait='HC-MOT-024'))], sfx=[(1.4, 'HC-SFX-040', -4)], post=.8)
    s.amb('HC-SFX-053', -2).amb(TICK, -9)
    return s


def s17():
    s = night('S17', 'Look properly', m=13, wet=1)
    s.who('HARROW', HARROW2, 1300, -1, 'stand', V['HARROW'], emo='worried')
    s.who('FINCH', FINCH, 1010, 1, 'stand', V['FINCH'])
    s.who('OWEN', OWEN, 800, -1, SIT, V['OWEN'], emo='afraid').prop('HC-PRP-966', 806, z=-6, flip=-1)
    s.talk(('HARROW', 'My key. Has anybody seen my key?', dict(emo='worried', wait=.3, do=[(.2, 'HARROW', 'gesture', 'HC-MOT-206')])),
           ('FINCH', "I'll look, sir! I'll look in the porridge!", dict(emo='afraid', wait=.3)),
           ('HARROW', 'Yes. Do that. Look properly.', dict(emo='firm', wait=.9, post=1.1)), wide='FS', every=9, over=False)
    s.music(HOLD, -6)
    return s


def s18():
    s = office('S18', 'Six', look='ww1_lan_dem')
    s.who('STERNE', STERNE2, 760, 1, 'sit_table', V['STERNE'], y=815, z=-30, emo='tired')
    s.who('THORNE', THORNE2, 1030, -1, 'formal', V['THORNE'], z=-34)
    s.place('Thursday night')
    s.talk(('STERNE', "The minister wants one person. If it isn't a person, then it's the system. And the system can't be wrong.", dict(emo='tired', wait=.5)),
           ('THORNE', 'And if it was five people?', dict(emo='calm', wait=.5)),
           ('STERNE', "Then it's a conspiracy. That's worse.", dict(emo='worried', wait=.3)),
           ('THORNE', 'Five people who have never said a word to each other about it. A very quiet conspiracy.', dict(emo='smile', wait=.5)),
           ('STERNE', 'Six, if you count the missing page.', dict(emo='doubt', wait=.6)),
           ('THORNE', 'Yes. Six.', dict(tone='quiet', emo='calm', wait=1.2, post=1.5, do=[(0, 'THORNE', 'look', (1090, 780))])), wide='FS', every=9, over=False)
    s.music(TENSE, -7, fade_in=2.)
    return s


WIT = dict(BLY=300, FINCH=520, NORA=740, OWEN=930, HARROW=1110)


def five(s, sit=True, mop=False):
    for k, c in (('BLY', BLY), ('FINCH', FINCH), ('NORA', NORA), ('OWEN', OWEN), ('HARROW', HARROW2)):
        s.who(k, c, WIT[k] - 60, 1, SIT if sit else 'stand', V[k], y=930, z=20)
        if sit:
            s.prop('HC-PRP-966', WIT[k] - 60, 930, z=14, flip=1)
    return s


def s19():
    s = five(hearing('S19', 'The main cause', files=5))
    s.shot('WS', on=['NORA', 'STERNE'], cam=PUSH, lines=[('KE', 'On Friday, all five of them were called in together.', dict(wait=.5)), ('STERNE', 'Owen Pike. Two false entries. He is the main cause of the delay.', dict(wait=.6))], sfx=[(.4, 'HC-SFX-124', -2)], post=.4)
    s.shot('CU', on='OWEN', lines=[('OWEN', 'Yes, sir.', dict(tone='quiet', wait=1.))], do=[(0, 'OWEN', 'look', 'STERNE'), (0, 'OWEN', 'emo', 'HC-MOT-054')], post=1.1)
    s.shot('MCU', on='BLY', lines=[('BLY', 'Main cause of what? That boy was typing on a dead machine!', dict(wait=.2))], do=[(0, 'BLY', 'look', 'STERNE'), (0, 'BLY', 'emo', 'HC-MOT-058')], post=.9)
    s.shot('MS', on=['STERNE', 'THORNE'], lines=[('STERNE', 'Dead? What do you mean, dead?', dict(wait=.6))], do=[(0, 'STERNE', 'look', 'BLY'), (0, 'THORNE', 'look', 'BLY'), (0, 'STERNE', 'emo', 'HC-MOT-059')], post=.3)
    return s


def s20():
    s = five(hearing('S20', 'I thought it was only me', files=5), sit=False)
    up = lambda k: [(0, q, 'look', k) for q in WIT if q != k] + [(0, q, 'emo', 'HC-MOT-059') for q in WIT if q != k]
    s.shot('MCU', on='BLY', lines=[('BLY', 'I pulled the plug out! Number three! I remember it perfectly!', dict(wait=.2))], do=[*up('BLY'), (0, 'BLY', 'look', 'STERNE'), (0, 'BLY', 'emo', 'HC-MOT-058')], post=.2)
    s.shot('MCU', on='FINCH', lines=[('FINCH', "I spilled it! I didn't trip over anything! There was nothing there to trip over!", dict(wait=.2))], do=[*up('FINCH'), (0, 'FINCH', 'look', 'STERNE'), (0, 'FINCH', 'emo', 'HC-MOT-057')], post=.2)
    s.shot('MCU', on='NORA', lines=[('NORA', 'I understood him the first time.', dict(wait=.4))], do=[*up('NORA'), (0, 'NORA', 'look', 'THORNE'), (0, 'NORA', 'emo', 'HC-MOT-051')], post=.4)
    s.shot('MCU', on='HARROW', lines=[('HARROW', 'My key was in my pocket. This pocket.', dict(wait=.5))], do=[*up('HARROW'), (0, 'HARROW', 'look', 'THORNE'), (0, 'HARROW', 'emo', 'HC-MOT-063'), ('L0+1.4', 'HARROW', 'gesture', 'HC-MOT-035')], post=.9)
    s.shot('MCU', on='OWEN', lines=[('OWEN', 'Wait. I know that code by heart. I thought... I thought it was only me.', dict(tone='quiet', wait=.8))], do=[*up('OWEN'), (0, 'OWEN', 'look', 'HARROW'), ('L0+2.5', 'OWEN', 'look', 'BLY'), (0, 'OWEN', 'emo', 'HC-MOT-059')], post=.6)
    s.shot('FS', on=['BLY', 'HARROW'], dur=4.2, cam=PULL, do=[(.2, 'BLY', 'look', 'FINCH'), (.5, 'FINCH', 'look', 'BLY'), (.9, 'NORA', 'look', 'OWEN'), (1.3, 'HARROW', 'look', 'NORA'), (1.8, 'OWEN', 'look', 'FINCH'), (2.4, 'FINCH', 'look', 'HARROW')])
    return s


def s21():
    s = five(hearing('S21', 'Socket number three', files=5), sit=False)
    s.who('KETTLE', KETTLE, 1330, -1, 'stand', V['KETTLE'], y=930, z=22)
    s.talk(('KETTLE', 'I tested the lot this morning. Socket number three is the kettle.', dict(emo='calm', to='BLY', wait=.6, frame='MCU')),
           ('KETTLE', 'The machine has its own cable. That machine was never off. It never missed a second.', dict(emo='calm', to='BLY', wait=.4, frame='MCU', post=1.1)),
           ('BLY', 'So I... I saved the world from a kettle?', dict(emo='surprised', to='KETTLE', wait=.4, frame='CU')),
           ('FINCH', "That's why there was no hot water!", dict(emo='surprised', to='BLY', wait=.5, frame='MCU')), wide=None, every=99, over=False)
    s.shot('FS', on=['BLY', 'HARROW'], dur=4.6, do=[(.2, 'FINCH', 'gesture', 'HC-MOT-223'), (1., 'BLY', 'gesture', 'HC-MOT-223'), (1.5, 'NORA', 'emo', 'HC-MOT-052'), (1.8, 'OWEN', 'gesture', 'HC-MOT-223'), (2.4, 'HARROW', 'gesture', 'HC-MOT-228'), (0, 'FINCH', 'emo', 'HC-MOT-052'), (.8, 'BLY', 'emo', 'HC-MOT-052')], sfx=[(.2, 'HC-SFX-032', 0, -.3), (1.2, 'HC-SFX-154', 0)])
    s.shot('MS', on=['NORA', 'HARROW'], lines=[('NORA', 'So no machine stopped that night.', dict(wait=.8)), ('HARROW', 'No. Only people.', dict(wait=.9))], do=[(0, 'NORA', 'look', 'HARROW'), ('L1', 'HARROW', 'look', 'NORA'), ('L0', 'NORA', 'emo', 'HC-MOT-062'), ('L1', 'HARROW', 'emo', 'HC-MOT-051')], post=1.6)
    return s.cut('ripple')


def s22():
    s = night('S22', 'Eleven minutes', m=4, order=False)
    s.prop('HC-PRP-969', 860, 200, z=-40, scale=1.09, span=38., delay=2.)
    s.prop('HC-PRP-964', 672, 726, z=-8, t1='S2+2.9').prop('HC-PRP-964', 672, 726, z=-8, wet=1, t0='S2+2.9')
    s.prop('HC-PRP-963', 400, 846, z=-14, plug=1, t1='S1+2.4').prop('HC-PRP-963', 400, 846, z=-14, plug=0, t0='S1+2.4')
    s.who('OWEN', OWEN, 800, -1, SIT, None, emo='afraid').prop('HC-PRP-966', 806, z=-6, flip=-1)
    s.who('BLY', BLY_MOP, 1120, -1, 'HC-MOT-164', None, y=930, z=12)
    s.who('TRAY', FINCH_TRAY, 1960, -1, 'HC-MOT-011', None)
    s.who('FINCH', FINCH, 960, -1, 'stand', None, hidden=True)
    s.who('NORA', NORA, 1260, 1, 'stand', None, emo='listening')
    s.who('HARROW', HARROW, 1480, -1, 'formal', None, emo='firm')
    for text, wait, post, do, sfx in (
            ('So this is what happened in the eleven minutes.', .8, .3, [], ()),
            ('Mrs. Bly pulled the plug on a kettle.', .7, .5, [(0, 'BLY', 'move', 1000, dict(dur=1.8, gait='HC-MOT-024')), (2.1, 'BLY', 'gesture', 'HC-MOT-046')], [(2.4, 'HC-SFX-163', -1)]),
            ('When she had finished, Finch tripped over nothing.', .5, .6, [(0, 'BLY', 'move', 1130, dict(dur=1.8, gait='HC-MOT-024')), (0, 'TRAY', 'move', 940, dict(dur=2.6, gait='HC-MOT-021')), (2.9, 'TRAY', 'hide'), (2.9, 'FINCH', 'show'), (3., 'FINCH', 'gesture', 'HC-MOT-046'), (2.9, 'OWEN', 'emo', 'HC-MOT-059')], [(2.8, 'HC-SFX-126', 1), (2.7, 'HC-SFX-180', -9)]),
            ('When the paper was gone, Nora asked to hear the voice again. And again.', .5, .5, [(0, 'NORA', 'look', 'HARROW'), (.3, 'NORA', 'gesture', 'HC-MOT-203'), (3.4, 'NORA', 'gesture', 'HC-MOT-203'), (0, 'HARROW', 'look', 'NORA')], ()),
            ("When Nora had no questions left, Owen's finger slipped.", .5, .5, [(.6, 'OWEN', 'gesture', 'HC-MOT-046'), (2.8, 'OWEN', 'gesture', 'HC-MOT-037'), (0, 'OWEN', 'emo', 'HC-MOT-057')], [(1., PEN, 0), (1.8, PEN, 0)]),
            ('And when Owen could not slip any more, the captain lost his key.', .5, .5, [(.6, 'HARROW', 'gesture', 'HC-MOT-206'), (0, 'HARROW', 'emo', 'HC-MOT-056'), (1.6, 'FINCH', 'look', 'HARROW')], ()),
            ("Nobody gave a sign. Each of them only thought, somebody has to do something, and it's only me.", .8, 1.1, [(.4, 'BLY', 'look', 'HARROW')], ())):
        s.shot('WS', on='OWEN', at=(940, 474, 1.12), lines=[('KE', text, dict(wait=wait))], do=do, sfx=list(sfx), post=post)
    s.shot('MS', on='OWEN', at=(860, 660, 1.5), lines=[('LOUD', 'Station Six. Correction. False alarm. It is weather. I say again, it is only weather.', dict(LOUDSPEAKER, wait=1.2))], do=[(.6, 'OWEN', 'look', (640, 560)), ('L0+2', 'OWEN', 'emo', 'HC-MOT-059')], post=1.3)
    s.music(HOLD, 0, fade_in=2., fade_out=3.)
    return s


def s23():
    s = night('S23', 'Write that it rained', m=15, wet=1)
    s.who('OWEN', OWEN, 800, 1, SIT, V['OWEN'], emo='surprised').prop('HC-PRP-966', 806, z=-6, flip=1)
    s.who('HARROW', HARROW, 1110, -1, 'stand', V['HARROW'], emo='calm')
    s.who('NORA', NORA, 1330, -1, 'stand', None)
    s.vfx('HC-VFX-962', 0, 0, z=90, screen=True, t0='S0', t1='S1')
    s.shot('WS', on='OWEN', lines=[('KE', 'What everybody had seen on their screens, on both sides of the mountains, was this.', dict(wait=.6))], sfx=[(.2, RAIN, 4)], post=1.4)
    s.talk(('OWEN', "Sir. They say it's rain. It's only rain.", dict(emo='surprised', tone='quiet', wait=.8)),
           ('HARROW', 'Write it down.', dict(emo='calm', wait=.7)),
           ('OWEN', 'What shall I write, sir?', dict(emo='worried', wait=.3, post=.7)),
           ('HARROW', 'Write that it rained.', dict(emo='tender', tone='quiet', wait=1., post=2.)), wide='MS', every=9, over=False)
    return s


def s24():
    s = five(hearing('S24', 'Two minutes', files=5, rec=0., mua=False, sterne=False), sit=False)
    s.amb(ROOM, -3)
    s.vfx('HC-VFX-960', 0, 0, z=90, screen=True, t0='S1', t1='S2')
    s.shot('FS', on=['HARROW', 'THORNE'], lines=[('KE', 'Mr. Sterne went out to telephone the minister. Mrs. Thorne reached over and turned off the tape.', dict(wait=.4))], sfx=[(5.2, 'HC-SFX-174', 2)], post=1.)
    s.shot('CU', on='THORNE', lines=[('THORNE', 'There is a rule. When a station is silent for two minutes, the capital has to call the next one.', dict(wait=.7))], post=.3)
    s.talk(('NORA', 'And who was on the line in the capital?', dict(emo='doubt', to='THORNE', tone='quiet', wait=.8)),
           ('THORNE', 'I was.', dict(emo='calm', to='NORA', wait=1.2, post=2.)), wide=None, every=99, over=False)
    return s


def s25():
    s = Sc('S25', 'The sixth', 'HC-BG-020', 'ww3_phong_day', 'office', bg_opts=dict(ong=True, may=True))
    s.who('THORNE', THORNE2, 1235, 1, 'formal', V['THORNE'], emo='worried')
    s.vfx('HC-VFX-960', 0, 0, z=90, screen=True, t0='S1', t1='S2', m0=6., m1=7.4, alive=1)
    s.place('The capital, the same night')
    s.shot('MS', on='THORNE', dx=90, cam=PUSH, lines=[('KE', 'She had a telephone, and one number to call. Station Seven.', dict(wait=.9)), ('KE', 'Station Seven was never late.', dict(wait=.7))], do=[(0, 'THORNE', 'look', (1330, 620))], post=1.3)
    s.shot('CU', on='THORNE', lines=[('THORNE', 'I looked at my watch. Two minutes. Then three. I thought, perhaps they are busy.', dict(wait=.8))], sfx=[(0, TICK, 4, 0., 7.)], post=.8)
    s.shot('MS', on='THORNE', dx=50, lines=[('KE', 'She stood there with her hand on the telephone for nine more minutes. She did not lift it.', dict(wait=.4))], do=[(0, 'THORNE', 'set', dict(tay(THORNE2, 1235, 1, ('f', 1286, 652)), hf='flat')), (0, 'THORNE', 'look', (1330, 660)), (0, 'THORNE', 'emo', 'HC-MOT-057')], sfx=[(.1, 'HC-SFX-060', -4)], post=1.)
    s.amb(TICK, -2)
    s.music(EMPTY, -4, fade_in=1.)
    return s


def s26():
    s = five(hearing('S26', 'Busy', files=5, rec=0., mua=False, sterne=False), sit=False)
    s.amb(ROOM, -3)
    s.talk(('BLY', 'We were busy. We were doing the floor.', dict(emo='tender', to='THORNE', wait=1.)),
           ('THORNE', "I asked for this chair, Mrs. Bly. I wanted to know who I'd been waiting for.", dict(emo='tender', to='BLY', wait=.7, post=1.6)), wide=None, every=99, over=False)
    s.shot('WS', on=['BLY', 'THORNE'], dur=3.4, cam=PULL, do=[(.6, 'HARROW', 'gesture', 'HC-MOT-044')], sfx=[(.1, 'HC-SFX-112', -4)])
    return s


def s27():
    s = office('S27', 'Technical fault')
    s.d['amb'] = [q for q in s.d['amb'] if RAIN not in str(q)]
    s.amb('HC-SFX-053', -6)
    s.who('STERNE', STERNE2, 760, 1, 'sit_table', V['STERNE'], y=815, z=-30, emo='doubt')
    s.who('THORNE', THORNE2, 1030, -1, 'formal', V['THORNE'], z=-34)
    s.talk(('STERNE', "Technical fault. That's what you want me to sign? But nothing was broken.", dict(emo='doubt', wait=.5)),
           ('THORNE', 'I could write down what really happened.', dict(emo='calm', wait=.4)),
           ('STERNE', 'And how would you put that?', dict(emo='tired', wait=.5)),
           ('THORNE', "Six people didn't want to.", dict(emo='calm', wait=.9, post=1.3)),
           ('STERNE', 'Six.', dict(emo='surprised', wait=.4)),
           ('THORNE', 'Did I say six?', dict(emo='calm', wait=.6, post=1.)), wide='FS', every=9, over=False)
    s.shot('MCU', on='STERNE', lines=[('STERNE', "I didn't hear a number.", dict(tone='quiet', wait=1.2)), ('STERNE', 'Technical fault. We recommend a new kettle.', dict(wait=1.4))], do=[(0, 'STERNE', 'look', 'THORNE'), ('L0e', 'STERNE', 'look', (800, 760)), ('L0', 'STERNE', 'emo', 'HC-MOT-051'), ('L1e', 'STERNE', 'gesture', 'HC-MOT-031')], sfx=[('L1e+.2', 'HC-SFX-004', 2)], post=1.4)
    s.tell('And that made seven.', 'MS', on=['STERNE', 'THORNE'], cam=PULL, post=1.2)
    s.music(SOFT, -5, t0='S1', fade_in=2.)
    return s.cut('page')


def s28():
    s = corridor('S28', 'Talking', turned=True, mua=False, cua='mo')
    s.who('FINCH', FINCH, 1360, -1, 'stand', V['FINCH'])
    s.who('HARROW', HARROW, 1100, 1, 'stand', V['HARROW'])
    s.who('NORA', NORA, 620, 1, 'stand', V['NORA'])
    s.who('OWEN', OWEN, 870, -1, 'stand', V['OWEN'])
    s.who('BLY', BLY_MOP, 330, 1, 'HC-MOT-004', V['BLY'])
    s.tell('Finch turned the sign round. Now they were allowed to talk, and nobody could think of anything to say.', 'WS', on=['NORA', 'FINCH'], dx=-60, sfx=[(.4, 'HC-SFX-168', -9)], post=1.1)
    s.talk(('FINCH', 'Captain. Is it true that you hate pepper?', dict(emo='worried', to='HARROW')),
           ('HARROW', "I like pepper. Somebody once wrote in my file that I don't. I didn't want to make trouble.", dict(emo='calm', to='FINCH', wait=.7, hear='surprised', post=.7)), wide='MS', every=99, over=False)
    s.talk(('OWEN', 'My sister asked if anything ever happens at my work.', dict(emo='smile', to='NORA', wait=.4)),
           ('NORA', 'What did you tell her?', dict(emo='smile', to='OWEN')),
           ('OWEN', 'I said no. Nothing.', dict(emo='fading_smile', to='NORA', wait=.8, post=1.3)), wide='MS', every=99, over=False)
    s.shot('MS', on=['BLY', 'NORA'], dx=-60, lines=[('BLY', 'Captain. Your boots.', dict(wait=.4)), ('HARROW', 'Sorry, Mrs. Bly.', dict(wait=.4))], do=[(0, 'BLY', 'look', (1100, 880)), ('L0', 'BLY', 'emo', 'HC-MOT-058'), ('L1e', 'BLY', 'emo', 'HC-MOT-052')], post=.9)
    return s.cut('glow')


def s29():
    s = Sc('S29', 'Nothing', 'HC-BG-073', 'trung_tinh', 'store', bg_opts=dict(khach=2))
    X = dict(BLY=380, OWEN=570, NORA=760, HARROW=1040, THORNE=1230)
    for k, c, f in (('BLY', BLY, 1), ('OWEN', OWEN, 1), ('NORA', NORA, 1), ('HARROW', HARROW2, -1), ('THORNE', THORNE2, -1)):
        s.who(k, c, X[k], f, 'sit_table', V[k], y=850 if k == 'BLY' else 880, z=-8, emo='calm')
    s.who('FINCH', 'HC-CHR-969', 1500, -1, 'stand', V['FINCH'], emo='smile')
    s.prop('HC-PRP-968', 830, 910, z=10)
    s.place('One year later')
    s.vfx('HC-VFX-963', 0, 0, z=-60, t0='S5+.6')
    s.shot('WS', on=['BLY', 'FINCH'], cam=PUSH, lines=[('KE', 'A year later, Finch had a porridge shop at the bottom of the hill. On one morning a year he laid the long table himself.', dict(wait=.6))], sfx=[(.4, 'HC-SFX-126', -2)], post=.4)
    s.talk(('BLY', 'Six bowls. Five with pepper.', dict(emo='firm', to='HARROW', wait=.3)),
           ('HARROW', 'Six.', dict(emo='smile', to='BLY', wait=.7, post=.8)), wide='FS', every=99, over=False)
    s.shot('MS', on=['HARROW', 'THORNE'], lines=[('THORNE', "I've been sitting here for eleven minutes.", dict(wait=.9)), ('FINCH', 'And nothing has happened, Mrs. Thorne.', dict(wait=.5))], do=[(0, 'THORNE', 'look', (1180, 780)), ('L1', 'THORNE', 'look', 'FINCH')], post=.5)
    s.shot('CU', on='THORNE', lines=[('THORNE', 'No.', dict(tone='quiet', wait=1.3))], do=[(0, 'THORNE', 'look', (700, 480)), ('L0', 'THORNE', 'emo', 'HC-MOT-052')], post=1.6)
    s.shot('WS', on=['BLY', 'FINCH'], cam=PULL, lines=[('KE', 'Outside, it began to rain.', dict(wait=1.4)), ('KE', 'All over the shop, six people looked up. Then they went on eating.', dict(wait=1.))], do=[*[('L0e+.3', k, 'look', (700, 380)) for k in (*X, 'FINCH')], *[('L1e-1.', k, 'look', (X.get(k, 1210) + 60, 780)) for k in X]], sfx=[(.6, RAIN, 2, 0., 12.)], post=7.4)
    s.text('THE END', 'E-5.4', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Entirely fictional. AI-generated voices.', 'E-5', 'E', y=970, size=46, c='#efe2c8')
    return s.amb('HC-SFX-159', -14).amb('HC-SFX-126', -10)


def film():
    return make('WW3-03', 'Eleven Minutes', [f() for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, s26, s27, s28, s29)],
                voices=dict(LOUD=V['LOUD'], BOY=V['BOY'], BLY=V['BLY'], FINCH=V['FINCH'], NORA=V['NORA'], OWEN=V['OWEN'], HARROW=V['HARROW']), score=[dict(id=SOFT, t0='S29', t1='S29e', gain=0, fade_in=3., fade_out=3.)],
                chapters=[('Station Six', 'S1'), ('No talking', 'S2'), ('The cleaner', 'S4'), ('The cook', 'S7'), ('The listener', 'S10'), ('The clerk', 'S13'), ('The captain', 'S15'), ('Socket number three', 'S19'), ('Eleven minutes', 'S22'), ('Nothing happened', 'S28')])


THUMB = dict(scene='S1', at=9.8, text='11 MINUTES|OF|SILENCE', side='left', zoom=1.32, dx=290, dy=60)
SEO = dict(
    title='Five Witnesses, One Order, and 11 Minutes of Silence | WW3 Fiction',
    alt_titles=['Eleven Minutes | A Fictional World War 3 Story', 'Why Did Station Six Stay Silent for 11 Minutes?'],
    description="""A fictional World War 3 story: at four minutes past two in the morning, a small night station gets an order that it has to confirm at once. It stays silent for eleven minutes. Then the order is withdrawn. It was a mistake.

So why was nobody quick enough? A commission sits down to find the one person who failed. In front of it are a cleaner who only wants to talk about the floor, a cook who confesses to things nobody has asked, a translator who closes her eyes to answer, a clerk of twenty who types his code wrong twice, and a captain with very clean hands. All of them are lying, and all of them are lying badly.

Eleven Minutes is an animated short film about a hearing, a socket, a bowl of porridge with pepper, and a watch that has stopped.

Entirely fictional: the station, the commission, the country, the people on the other side of the mountains and the whole crisis are invented. No real state, army, system or event is shown or meant, and the film does not describe how any real system works.

New animated stories on this channel, from ancient times to wars that never happened. Subscribe if you like the small stories inside the big ones.""",
    keywords=['world war 3 story', 'fictional ww3', 'false alarm story', 'cold war style story', 'courtroom animation', 'animated short film', 'stickman animation', 'stick figure film', 'animated history', 'nuclear false alarm fiction', 'one night many witnesses',
              'anti war animation', 'mystery short film', 'storytelling'],
    hashtags=['#WW3', '#Fiction', '#AnimatedShortFilm', '#Stickman'],
    playlist='Stickman Historical Cinema: World War III (Fiction)',
    pinned_comment='Count them again. Who do you think took the biggest risk that night?')
