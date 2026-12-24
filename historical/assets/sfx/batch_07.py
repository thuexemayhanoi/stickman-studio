"""Tiếng động 151–180: con người và nhà cửa. Cười, thở, chợ, lớp học, cửa khóa, xe, nhà ga đêm, tù và, đồ vỡ. Tổng hợp hoàn toàn bằng mã.

Tiếng người trong các mã đám đông trộn từ các luồng giọng tổng hợp có sẵn của dự án (`sfx/babble`), không rõ lời."""
import numpy as np

from historical.audio import babble, dsp
from historical.audio.foley import (bed, burst, chatter, cough, creak, far, grit, hit, lobe, metal, modal, place, secs, shot, shower, step,
                                    walk, whistle, wood)
from historical.audio.foley2 import SR, VOWEL, air, breath, curve, drops, lap, layers, motor, pour, sprinkle, squeal, sung, talker, unit, voice, wheels

HAND = 'vật dụng và thao tác thông thường; phỏng dựng'
MIX = 'trộn từ giọng tổng hợp của dự án, không rõ lời'
VOICES = ('historical/assets/sfx/babble',)
MED = 'vật liệu và nghề Trung cổ; phỏng dựng'


def people(rng, n, count, rest, lo=2200, hi=6500, width=.9, pool='murmur'):
    """`count` người nói vu vơ, mỗi người một chỗ, một độ xa."""
    p, out = babble.load(pool), np.zeros((n, 2))
    for _ in range(count):
        near = rng.uniform(0, 1)
        out += dsp.pan(dsp.lp(chatter(rng, n, p, rest), lo + (hi - lo) * near), rng.uniform(-width, width)) * (.35 + .65 * near)
    return out


def clap(rng, f):
    return burst(rng, secs(.06), rng.uniform(.006, .012), f * .55, f * 2.6, .0006, -1) + .35 * burst(rng, secs(.06), .004, 2500, 8500, .0004)


@shot('HC-SFX-151', 'Vỗ tay và reo hò nhỏ', 'ALL', -27., MIX, deps=VOICES, tags=('người',))
def applause(rng):
    n = secs(5.2)
    ev = []
    for i in range(16):                         # mười sáu người, vào lệch nhau, ngừng lệch nhau
        t, end = rng.uniform(.0, .9), rng.uniform(3.2, 4.8)
        gap, f, p, g = rng.uniform(.19, .27), rng.uniform(750, 1700), rng.uniform(-.9, .9), rng.uniform(.9, 3)
        while t < end:
            ev.append((t, clap(rng, f), g * rng.uniform(.7, 1), p))
            t += gap * rng.uniform(.93, 1.08) * (1 + .5 * max(0, (t - end + .8)))
    for i, x in enumerate(babble.load('laugh')[:3]):
        ev.append((.25 + .5 * i, dsp.lp(x[:secs(1.6)], 3500) * np.linspace(1, 0, len(x[:secs(1.6)])), .35, (-.5, .4, 0)[i]))
    for f0, p in ((210, -.5), (290, .45), (165, .1)):                     # tiếng "ê" reo ngắn, không lời
        k = secs(rng.uniform(.7, 1.))
        ev.append((rng.uniform(.3, 1.1), voice(rng, f0 * curve(k, (0, .9), (.3, 1.18), (1, .95)), [(0, 'e'), (1, 'ơ')], lobe(k, .25, .8), breath=.25, rough=.1), .22, p))
    return dsp.space(place(n, ev), 'yard', -14)


@shot('HC-SFX-152', 'Ngáy hai người', 'ALL', -32., HAND, tags=('người', 'đêm'))
def snores(rng):
    def snore(f, rate, d, nose):
        k = secs(d)
        r = curve(k, (0, rate * .7), (.6, rate), (1, rate * .8)) * (1 + .06 * dsp.wander(rng, k, 6))
        tr = np.zeros(k)
        tr[np.flatnonzero(np.diff(np.floor(np.cumsum(r) / SR)) > 0)] = 1
        rasp = np.convolve(tr, modal(rng, secs(.06), np.array([1, 2.6, 4.7]) * f, [.035, .02, .012], [1, .6, .3]))[:k]
        x = unit(rasp) * lobe(k, .6, 1.4) + .30 * unit(dsp.bp(dsp.noise(rng, k, -2), f * 2, f * 7)) * lobe(k, .5, 1.2)
        out = place(secs(d + 1.7), [(0, x, 1, 0), (d + .25, breath(rng, 1.2, False, 700, nose), .32, 0)])
        return out[:, 0]
    ev = [(0, snore(230, 27, 1.35, 0), 1, -.5), (3.7, snore(222, 28, 1.45, 0), .95, -.5), (1.9, snore(390, 41, .95, .5), .55, .55), (5.3, snore(400, 39, 1.0, .5), .6, .55)]
    return dsp.space(place(secs(8.0), ev), 'hut', -15)


@shot('HC-SFX-153', 'Em bé khóc xa', 'ALL', -35., 'giọng tổng hợp bằng mã, nghe qua một dãy nhà', tags=('người', 'xa'))
def baby(rng):
    ev, t = [], .05
    for d in (.85, 1.05, .70, 1.15):
        k = secs(d)
        f0 = rng.uniform(410, 450) * curve(k, (0, .88), (.18, 1.18), (.7, 1.08), (1, .78)) * (1 + .012 * np.sin(2 * np.pi * 6.5 * np.arange(k) / SR))
        ev.append((t, voice(rng, f0, [(0, 'e'), (.4, 'a'), (1, 'ơ')], curve(k, (0, 0), (.10, 1), (.75, .8), (1, 0)), size=.68, breath=.10, rough=.12), rng.uniform(.75, 1), .2))
        ev.append((t + d + .06, breath(rng, .26, True, 1900), .05, .2))
        t += d + rng.uniform(.42, .6)
    return far(place(secs(t + .3), ev), 1900, 'station', -5)


@shot('HC-SFX-154', 'Cười rộ cả phòng', 'ALL', -27., MIX, deps=VOICES, tags=('người',))
def roar(rng):
    pool = babble.load('laugh')
    ev = []
    for i in range(13):                         # một người bật trước, cả phòng theo, rồi lắng dần từng người
        x = pool[(i * 3 + i // 5) % len(pool)]
        s = rng.uniform(.88, 1.13)
        x = np.interp(np.arange(0, len(x) - 1, s), np.arange(len(x)), x)[:secs(rng.uniform(1.6, 3.4))]
        ev.append((0 if i == 0 else .22 + rng.exponential(.28), dsp.lp(x, rng.uniform(2600, 7000)) * curve(len(x), (0, 1), (.55, .9), (1, 0)), 1 if i == 0 else rng.uniform(.35, .9), rng.uniform(-.95, .95)))
    ev += [(rng.uniform(.6, 2.), hit(rng, .2, *wood(rng, rng.uniform(150, 210), 6, .07), .4, 300, 2500, 3), .8, rng.uniform(-.6, .6)) for _ in range(3)]      # vỗ bàn
    return dsp.space(place(secs(4.6), ev), 'room', -10)


@shot('HC-SFX-155', 'Thở dốc rồi lắng', 'ALL', -30., 'một người vừa chạy tới, dần lại hơi', tags=('người',))
def panting(rng):
    ev, t, gap, g = [], 0., .30, 1.
    for i in range(9):
        ev += [(t, breath(rng, gap * 1.05, True, 1900 - 60 * i), .55 * g, 0), (t + gap * 1.2, breath(rng, gap * 1.35, False, 1250 - 40 * i), g, 0)]
        t += gap * 2.75
        gap *= 1.07
        g *= .84
    return dsp.space(place(secs(t + .3), ev), 'narrator', -20)


@shot('HC-SFX-156', 'Cả phòng thở phào', 'WW3', -31., 'nhiều người cùng thở ra, vai áo sột soạt', tags=('người',))
def relief(rng):
    ev = []
    for _ in range(12):
        d = rng.uniform(.9, 1.7)
        ev.append((rng.gamma(2, .12), breath(rng, d, False, rng.uniform(800, 1700)), rng.uniform(.4, 1), rng.uniform(-.9, .9)))
    for f0, p in ((118, -.4), (205, .5), (142, .1)):                      # vài tiếng "hà" có thanh rất khẽ
        k = secs(.9)
        ev.append((rng.uniform(.15, .5), voice(rng, f0 * curve(k, (0, 1.1), (1, .74)), [(0, 'ơ'), (1, 'a')], curve(k, (0, 0), (.12, 1), (1, 0)), breath=.5, rough=.05), .45, p))
    for _ in range(7):
        k = secs(rng.uniform(.18, .4))
        ev.append((rng.uniform(.7, 2.3), unit(dsp.bp(dsp.noise(rng, k, -2.5), 400, 3800)) * lobe(k, .4) * (1 + .5 * dsp.wander(rng, k, 22)), rng.uniform(.03, .08), rng.uniform(-.9, .9)))
    ev += [(rng.uniform(1.2, 2.4), creak(rng, .3, 30, 14, 330), .10, rng.uniform(-.6, .6)) for _ in range(2)]
    return dsp.space(place(secs(3.4), ev), 'office', -13)


@shot('HC-SFX-157', 'Ho sau vách', 'ALL', -34., 'người lớn tuổi ho, nghe qua vách gỗ', tags=('người', 'xa'))
def cough_wall(rng):
    f0 = rng.uniform(100, 118)
    ev = [(.02, cough(rng, f0, 1.08), .9, 0), (.44, cough(rng, f0 * .94, 1.08, .8), .7, 0), (.80, cough(rng, f0 * .9, 1.1, .9), .8, 0), (1.32, breath(rng, .5, True, 900), .04, 0),
          (2.05, cough(rng, f0 * .92, 1.08, .6), .45, 0), (2.6, creak(rng, .5, 28, 12, 260), .16, .2)]                                                  # trở mình, giường kêu
    x = place(secs(3.3), ev)
    return dsp.space(dsp.lp(dsp.lp(x, 620), 900) + .5 * dsp.bp(x, 180, 380), 'hut', -11)


def fit(x, n):
    """Đúng n mẫu: tiếng dài thì cắt, ngắn thì thêm khoảng lặng."""
    return np.pad(x[:n], (0, max(0, n - len(x))))


@bed('HC-SFX-158', 'Chợ sớm', 'ALL', -36., MIX, base=26., deps=VOICES, tags=('người', 'nền', 'chợ'))
def market(rng, n):
    crowd = dsp.space(people(rng, n, 9, 2.0, 1800, 6000), 'outdoor', -17)[:n]

    def cry(g):                                 # tiếng rao ngân hai nốt, không lời
        m = g.uniform(55, 67)
        return far(sung(g, [(0, .5, m), (.52, g.uniform(.7, 1.1), m + g.choice([3, 4, 5, -2]))], [VOWEL['a'], VOWEL['ơ']], g.uniform(.85, 1.05), .12, .2), 3200, 'outdoor')
    crate = lambda g: hit(g, .4, *wood(g, g.uniform(170, 300), 7, .09), .4, 300, 3500, 3) + .4 * np.pad(creak(g, .3, 40, 18, 420), (0, secs(.4) - secs(.3)))
    foot = lambda g: dsp.mono(walk(g, 'earth', np.cumsum(g.uniform(.45, .55, 4)) - .4))
    basket = lambda g: dsp.mono(pour(g, .6, [hit(g, .02, g.uniform(700, 3200, 4), .006, None, .4) for _ in range(8)], 130))
    return layers(n, (crowd, 0), (sprinkle(rng, n, 4.8, cry, .9, .4), 0), (sprinkle(rng, n, 2.8, crate, .9, .5), -3), (sprinkle(rng, n, 2.2, foot, .8, .4), -8),
                  (sprinkle(rng, n, 5., basket, .9, .4), -6), (air(rng, n, -4, 80, 700), -22))


@bed('HC-SFX-159', 'Quán đông người', 'WW2', -36., MIX, base=24., deps=VOICES, tags=('người', 'nền', 'quán'))
def canteen(rng, n):
    f, d, a = metal(rng, 2300, 6, .12)
    tin = lambda g: hit(g, .25, f * g.uniform(.8, 1.2), d, a, .6, 2000, 9000, .8)
    cup = lambda g: hit(g, .3, np.array([1450, 2600, 4100, 6300]) * g.uniform(.85, 1.2), [.09, .06, .04, .02], [1, .7, .4, .2], .5)
    chair = lambda g: unit(dsp.bp(dsp.noise(g, secs(.4), -3), 180, 1600)) * lobe(secs(.4), .5, 1) * (1 + .6 * dsp.wander(g, secs(.4), 30))
    laugh = lambda g: dsp.lp(fit(babble.load('laugh')[g.integers(5)], secs(1.4)), 2600) * curve(secs(1.4), (0, 1), (.6, .8), (1, 0))
    return layers(n, (dsp.space(people(rng, n, 13, .7, 1500, 5200), 'office', -7)[:n], 0), (dsp.space(sprinkle(rng, n, .9, tin, .9, .6), 'office', -10)[:n], -8),
                  (dsp.space(sprinkle(rng, n, 1.7, cup, .9, .5), 'office', -10)[:n], -8), (sprinkle(rng, n, 6., chair, .8, .4), -11), (dsp.space(sprinkle(rng, n, 9., laugh, .8, .3), 'office', -8)[:n], -6))


@bed('HC-SFX-160', 'Lớp học rì rầm', 'WW3', -37., MIX, base=22., deps=VOICES, tags=('người', 'nền', 'trẻ em'))
def classroom(rng, n):
    pool = babble.load('kid') + babble.load('murmur')[:5]

    def child(g):                               # kéo cao độ và khoang lên thành giọng trẻ con
        s, x = g.uniform(1.22, 1.42), chatter(g, secs(n / SR * 1.5), pool, 1.3)
        return np.interp(np.arange(n) * s, np.arange(len(x)), x)
    out = np.zeros((n, 2))
    for _ in range(11):
        out += dsp.pan(dsp.lp(child(rng), rng.uniform(2200, 5600)), rng.uniform(-.95, .95)) * rng.lognormal(-.3, .35)
    paper = lambda g: dsp.mono(shower(g, secs(.5), 700, [hit(g, .01, g.uniform(1500, 6000, 3), .003, None, .5) for _ in range(6)], 1., 0, lobe(secs(.5), .5)))
    desk = lambda g: hit(g, .25, *wood(g, g.uniform(230, 380), 6, .06), .4, 400, 3500, 2)
    giggle = lambda g: dsp.lp(fit(babble.load('kid')[g.integers(3)], secs(1.1)), 3800) * curve(secs(1.1), (0, 1), (.6, .8), (1, 0))
    return layers(n, (dsp.space(out, 'office', -8)[:n], 0), (sprinkle(rng, n, 2.8, paper, .9, .4), -11), (dsp.space(sprinkle(rng, n, 2.6, desk, .9, .5), 'office', -9)[:n], -8), (dsp.space(sprinkle(rng, n, 7., giggle, .8, .3), 'office', -8)[:n], -5))


@bed('HC-SFX-161', 'Loa phóng thanh ngoài phố', 'ALL', -37., MIX + '; loa hư cấu', base=22., deps=VOICES, tags=('loa', 'nền', 'xa'))
def street_horn(rng, n):
    x = talker(rng, n, babble.load('murmur')[2:4], 1., .9)
    x = np.tanh(2.2 * dsp.bp(x / (np.abs(x).max() + 1e-9), 480, 2700))
    echo = np.zeros((n, 2))
    for t, g, p, c in ((0, 1, -.1, 2600), (.29, .55, .65, 1700), (.52, .38, -.75, 1300), (.93, .2, .3, 900)):              # dội vào từng dãy nhà
        dsp.add(echo, dsp.pan(dsp.lp(x, c), p) * g, secs(t))
    hum = dsp.stereo(.02 * np.sin(2 * np.pi * 100 * np.arange(n) / SR) + .012 * np.sin(2 * np.pi * 300 * np.arange(n) / SR))
    return layers(n, (dsp.space(echo[:n], 'station', -8)[:n], 0), (hum, -30), (air(rng, n, -4, 60, 700), -19))


@shot('HC-SFX-162', 'Gõ cửa ba tiếng', 'ALL', -28., HAND, tags=('gỗ', 'cửa'))
def knock(rng):
    f, d, a = wood(rng, 178, 8, .10)
    ev = [(t, hit(rng, .4, f * rng.uniform(.99, 1.01), d, a, .5, 500, 3500, 1.5, .8) + .5 * hit(rng, .4, *wood(rng, 640, 5, .03), .3), g, 0) for t, g in ((0, .8), (.33, 1), (.67, .9))]
    ev += [(.68, hit(rng, .3, rng.uniform(1500, 3200, 4), .05, None, .2), .05, .2)]            # then cửa rung theo
    return dsp.space(place(secs(1.5), ev), 'room', -14)


@shot('HC-SFX-163', 'Then cửa gỗ', 'ALL', -29., HAND, tags=('gỗ', 'cửa'))
def bar(rng):
    k = secs(.62)
    slide = grit(rng, k, 900, 260, 3200) * lobe(k, .45, .9) * .5 + unit(dsp.bp(dsp.noise(rng, k, -4), 110, 900)) * lobe(k, .5, .9) * .5
    ev = [(0, hit(rng, .2, *wood(rng, 420, 5, .04), .3), .35, -.1), (.04, slide, .22, 0), (.10, creak(rng, .5, 34, 60, 380), .10, 0),
          (.66, hit(rng, .5, *wood(rng, 135, 8, .13), .5, 300, 3000, 2.5, .6), 1.5, .1), (.74, hit(rng, .3, *wood(rng, 260, 6, .06), .3), .4, .1)]
    return dsp.space(place(secs(1.4), ev), 'hut', -15)


@shot('HC-SFX-164', 'Chìa xoay trong ổ khóa', 'ALL', -31., 'ổ khóa cơ cũ; phỏng dựng', tags=('kim loại', 'cửa'))
def key(rng):
    tick = lambda f, t60: hit(rng, .15, np.array([1, 1.62, 2.37, 3.6, 5.1]) * f, np.array([1, .7, .5, .35, .2]) * t60, [1, .8, .6, .4, .2], .7, 1800, 9000, .8)
    k = secs(.22)
    scrape = grit(rng, k, 1900, 1600, 7500) * lobe(k, .5, 1)
    ev = [(0, tick(1900, .03), .4, .1), (.05, scrape, .16, .05), (.12, tick(2300, .02), .25, 0), (.20, tick(1700, .02), .22, 0)]
    ev += [(.62, grit(rng, secs(.3), 700, 700, 4200) * lobe(secs(.3), .6, 1), .06, 0), (.90, tick(980, .05) + .8 * hit(rng, .15, *wood(rng, 260, 6, .05), .2), 1.1, 0),
           (1.35, grit(rng, secs(.28), 700, 700, 4200) * lobe(secs(.28), .6, 1), .05, 0), (1.60, tick(930, .06) + .9 * hit(rng, .15, *wood(rng, 240, 6, .05), .2), 1.25, 0)]
    ev += [(1.95 + .07 * i, tick(rng.uniform(2400, 3600), .05), .16 * .75 ** i, .15) for i in range(4)]                                                  # chùm chìa lắc
    return dsp.space(place(secs(2.6), ev), 'room', -17)


@shot('HC-SFX-165', 'Cửa gỗ mở, bản lề kêu', 'ALL', -30., HAND, tags=('gỗ', 'cửa'))
def hinge(rng):
    ev = [(0, hit(rng, .25, np.array([760, 1420, 2500, 3900]), [.05, .035, .02, .01], None, .5) + .6 * hit(rng, .25, *wood(rng, 210, 6, .05), .2), .6, -.2),
          (.22, squeal(rng, .85, [(0, 330), (.3, 420), (.7, 560), (1, 470)], 10, .35), .32, 0), (1.12, squeal(rng, .55, [(0, 480), (.6, 690), (1, 610)], 11, .4), .22, .1),
          (.2, creak(rng, 1.5, 16, 38, 240), .55, .05), (1.85, hit(rng, .4, *wood(rng, 120, 7, .12), .2, 200, 1800, 4, 1.5), .55, .3)]
    return dsp.space(place(secs(2.5), ev), 'room', -14)


@shot('HC-SFX-166', 'Ghế kéo trên sàn gỗ', 'ALL', -29., HAND, tags=('gỗ',))
def chair(rng):
    k = secs(.62)
    judder = np.clip(np.sin(2 * np.pi * np.cumsum(curve(k, (0, 38), (.5, 62), (1, 30)) * (1 + .15 * dsp.wander(rng, k, 9))) / SR), 0, 1) ** 3
    exc = judder * dsp.noise(rng, k, -1)
    x = np.convolve(exc, modal(rng, secs(.08), [165, 290, 455, 760, 1180, 1900], [.05, .045, .03, .02, .015, .01], [1, .9, .8, .6, .4, .2]))[:k]
    x = unit(x) * lobe(k, .45, .8) + .18 * unit(dsp.bp(dsp.noise(rng, k, -2), 500, 3500)) * lobe(k, .5)
    ev = [(0, x, .22, -.1), (.66, hit(rng, .3, *wood(rng, 190, 7, .07), .4, 300, 3500, 2), 1.3, 0), (.73, hit(rng, .3, *wood(rng, 230, 7, .06), .4, 300, 3500, 2), .8, .1), (1.15, creak(rng, .35, 34, 16, 480), .30, 0)]
    return dsp.space(place(secs(1.8), ev), 'room', -15)


@bed('HC-SFX-167', 'Cảng đông khi tàu vào', 'WW3', -35., MIX, base=26., deps=VOICES, tags=('nền', 'cảng', 'người'))
def docking(rng, n):
    rumble = dsp.stereo(motor(rng, n, 5.2, ((48, .09), (96, .07), (170, .04)), .08, .25))
    f, d, a = metal(rng, 310, 9, .7)
    clank = lambda g: far(hit(g, 1.2, f * g.uniform(.9, 1.15), d, a, .3, 500, 4000, 2), 2600, 'outdoor')
    chain_ = lambda g: far(place(secs(1.8), [(t, hit(g, .2, g.uniform(900, 2600, 5), .05, None, .4), g.uniform(.4, 1), 0) for t in np.arange(0, 1.4, .085)]), 3200, 'outdoor')
    cart = lambda g: dsp.mono(wheels(g, secs(3.), 1.5, 2.)) * lobe(secs(3.), .5, 1)
    horn = lambda g: far(dsp.lp(sum(np.sin(2 * np.pi * h * 116 * np.arange(secs(1.7)) / SR) / h ** 1.2 for h in (1, 2, 3, 4, 5)) * curve(secs(1.7), (0, 0), (.12, 1), (.8, 1), (1, 0)), 700), 600, 'outdoor', -6)
    return layers(n, (dsp.space(people(rng, n, 12, .9, 1400, 4800), 'outdoor', -14)[:n], 0), (rumble, -6), (lap(rng, n, 1.0), -7), (sprinkle(rng, n, 5.5, clank, .9, .4), -8),
                  (sprinkle(rng, n, 11., chain_, .8, .3), -10), (sprinkle(rng, n, 9., cart, .7, .3), -9), (sprinkle(rng, n, 17., horn, .3, .1, 7.), -8), (air(rng, n, -4, 60, 700), -17))


@bed('HC-SFX-168', 'Bánh xe gỗ lăn', 'ALL', -33., 'xe kéo bánh gỗ trên đường đất đá; phỏng dựng', base=16., tags=('xe', 'gỗ', 'nền'))
def cartwheel(rng, n):
    axle = lambda g: squeal(g, .38, [(0, 250), (.5, 330), (1, 240)], 7, .5)
    out, t = np.zeros((n, 2)), .4
    while t < n / SR - .5:                      # trục khô kêu một tiếng mỗi vòng quay
        dsp.add(out, dsp.pan(axle(rng), -.1) * rng.uniform(.6, 1), secs(t))
        t += 1.6
    gravel = shower(rng, n, 60, [hit(rng, .02, rng.uniform(700, 4200, 5), .005, None, .6) for _ in range(16)], .9, .7, .6 + .4 * np.clip(dsp.wander(rng, n, 2), 0, 1))
    return layers(n, (dsp.space(wheels(rng, n, 1., 3.2, 1.15), 'outdoor', -24)[:n], 0), (out, -11), (gravel, -6))


@bed('HC-SFX-169', 'Xe tải nổ máy chờ', 'ALL', -34., 'xe tải máy xăng đời cũ, nghe từ thùng xe hoặc bên đường', base=14., tags=('xe', 'máy', 'nền'))
def truck(rng, n):
    lope = 13.5 * (1 + .035 * dsp.wander(rng, n, .8))
    eng = motor(rng, n, lope, ((62, .07), (118, .05), (205, .035), (390, .02), (760, .01)), .22, .45)
    k = secs(.12)
    tappet = shower(rng, n, 27, [hit(rng, .03, rng.uniform(2200, 5200, 4), .005, None, .6) for _ in range(8)], .3, .1)
    plate = dsp.bp(dsp.noise(rng, n, -2), 260, 1100) * np.clip(dsp.wander(rng, n, 5), 0, None) * np.clip(np.sin(2 * np.pi * np.cumsum(lope) / SR), 0, 1) ** 2
    return layers(n, (dsp.stereo(eng), 0), (tappet, -15), (dsp.stereo(plate), -10), (dsp.stereo(dsp.bp(dsp.noise(rng, n, -3), 120, 900)), -14))


@bed('HC-SFX-170', 'Trong toa tàu đêm', 'ALL', -35., 'toa gỗ thép, đường ray có mối nối; phỏng dựng', base=19.2, tags=('tàu', 'nền', 'đêm'))
def carriage(rng, n):
    ev, t = [], .3
    thump = lambda g, p: (hit(rng, .35, np.array([68, 112, 190, 330]), [.16, .10, .06, .04], [1, .8, .5, .3], .25, 200, 2200, 3, 1.2) * g, p)
    while t < n / SR - .9:                      # 12 nhịp, mỗi nhịp hai cặp bánh qua mối nối
        for dt, g, p in ((0, 1, -.2), (.17, .85, -.2), (.72, .55, .35), (.89, .48, .35)):
            x, q = thump(g * rng.uniform(.85, 1.1), p)
            ev.append((t + dt, x, 1, q))
        t += 1.6
    roll = np.stack([dsp.bp(dsp.noise(rng, n, -4), 45, 520) for _ in 'LR'], 1) * (1 + .25 * dsp.wander(rng, n, 1.5))[:, None]
    body = lambda g: creak(g, g.uniform(.3, .7), g.uniform(14, 26), g.uniform(20, 44), g.uniform(230, 520))
    rattle = lambda g: dsp.mono(place(secs(.5), [(t, hit(g, .08, g.uniform(1800, 3600, 4), .02, None, .4), g.uniform(.3, 1), 0) for t in np.arange(0, .4, .045)]))
    return layers(n, (dsp.space(place(n, ev), 'hut', -14)[:n], 0), (roll, -5), (sprinkle(rng, n, 1.9, body, .9, .5), -10), (sprinkle(rng, n, 4.4, rattle, .8, .4), -15), (air(rng, n, -2, 700, 3200), -26))


@shot('HC-SFX-171', 'Đồng hồ quả lắc điểm giờ', 'ALL', -31., 'đồng hồ cây, điểm ba tiếng', tags=('đồng hồ', 'kim loại'))
def strike_clock(rng):
    k = secs(.7)
    whirr = grit(rng, k, 1500, 1300, 5200) * curve(k, (0, 0), (.2, 1), (.9, .8), (1, 0)) * .035 + squeal(rng, .7, [(0, 900), (1, 1150)], 6, .6) * .04       # cót nhả trước khi điểm
    gong = lambda: hit(rng, 3.4, np.array([196, 392.6, 540, 786, 1015, 1390, 2100]), [3.2, 2.1, 1.7, 1.1, .8, .5, .25], [1, .75, .6, .45, .3, .2, .1], .12, 600, 3000, 2, .7)
    tick = lambda f: hit(rng, .12, *wood(rng, f, 6, .035), .5, 1200, 6000, .8)
    ev = [(0, tick(520), .28, 0), (.25, whirr, 1, 0)] + [(1.0 + 1.9 * i, gong(), 1, .05) for i in range(3)]
    ev += [(1.0 * i, tick(520 if i % 2 else 430), .22, 0) for i in range(1, 9)]
    return dsp.space(place(secs(8.6), ev), 'room', -14)


@bed('HC-SFX-172', 'Quạt trần cọt kẹt', 'ALL', -38., 'quạt trần cũ, trục lệch', base=14.4, tags=('máy', 'nền'))
def fan(rng, n):
    t = np.arange(n) / SR
    turn = 1 / .9                               # 16 vòng mỗi 14,4 s
    blade = (.6 + .4 * np.sin(2 * np.pi * 4 * turn * t)) * (.85 + .15 * np.sin(2 * np.pi * turn * t))
    air_ = np.stack([dsp.bp(dsp.noise(rng, n, -4), 70, 900) for _ in 'LR'], 1) * blade[:, None]
    hum = dsp.stereo(np.sin(2 * np.pi * 100 * t) + .4 * np.sin(2 * np.pi * 200 * t + 1))
    ev, u = [], .3
    while u < n / SR - .3:
        ev += [(u, creak(rng, .22, 40, 26, 610), rng.uniform(.6, 1), .1), (u + .43, creak(rng, .13, 34, 40, 880), rng.uniform(.25, .5), .1)]
        u += .9
    return layers(n, (air_, 0), (hum, -13), (dsp.space(place(n, ev), 'office', -12)[:n], -5))


@bed('HC-SFX-173', 'Ống sưởi lách cách', 'ALL', -39., 'lò sưởi hơi nước, ống sắt giãn', base=20., tags=('nền', 'kim loại', 'đêm'))
def radiator(rng, n):
    f, d, a = metal(rng, 520, 9, .22)
    out, t = np.zeros((n, 2)), .5
    while t < n / SR - 1.6:                     # từng tràng gõ thưa dần, rồi im
        gap, p = rng.uniform(.09, .2), rng.uniform(-.5, .2)
        for i in range(rng.integers(3, 8)):
            dsp.add(out, dsp.pan(hit(rng, .5, f * rng.uniform(.99, 1.01), d, a, .3, 900, 5000, 1.2) * rng.uniform(.3, 1), p), secs(t))
            t += gap * rng.uniform(.8, 1.25)
            gap *= 1.16
        t += rng.uniform(1.4, 3.4)
    hiss = dsp.stereo(dsp.bp(dsp.noise(rng, n, -1), 1800, 7500)) * np.clip(.35 + .5 * dsp.wander(rng, n, .8), .05, None)[:, None]
    gurgle = drops(rng, n, 7, 140, 420, .3, .6, np.clip(dsp.wander(rng, n, .7), .02, None), .7)
    return layers(n, (dsp.space(out, 'room', -12)[:n], 0), (hiss, -14), (gurgle, -7), (air(rng, n, -4, 60, 400), -18))


@shot('HC-SFX-174', 'Bút bấm và công tắc', 'WW3', -32., HAND, tags=('văn phòng',))
def clicks(rng):
    def pen(f):
        return hit(rng, .06, np.array([f, f * 1.7, f * 2.6, f * 4]), [.010, .007, .005, .003], [1, .7, .5, .3], .9, 2500, 11000, .5)
    sw = hit(rng, .18, *wood(rng, 610, 6, .025), .9, 1200, 7000, .8) + .5 * hit(rng, .18, np.array([190, 320]), [.04, .03], None, .1)
    ev = []
    for t, g in ((0, 1), (.30, .8), (.62, .95), (.90, .75)):
        ev += [(t, pen(2300), .5 * g, -.2), (t + .085, pen(2900), .38 * g, -.2)]
    ev += [(1.75, sw, 1, .35), (2.75, sw * .9, .9, .35)]
    return dsp.space(place(secs(3.3), ev), 'office', -17)


@shot('HC-SFX-175', 'Tù và gọi xa', 'ALL', -31., 'sừng thổi, hai nốt tự đặt; không theo hiệu lệnh có thật', tags=('kèn', 'xa'))
def far_horn(rng):
    ev = []
    for t, d, f, g in ((0, 1.5, 146, .8), (1.55, 2.6, 146 * 1.498, 1)):
        k = secs(d)
        f0 = f * curve(k, (0, .93), (.10, 1), (.85, 1.005), (1, .95)) * (1 + .004 * np.sin(2 * np.pi * 4.6 * np.arange(k) / SR) + .003 * dsp.wander(rng, k, 5))
        ph, e = 2 * np.pi * np.cumsum(f0) / SR, curve(k, (0, 0), (.13, .9), (.5, 1), (.86, .8), (1, 0))
        x = sum(np.sin(h * ph + h) * e ** (1 + .45 * h) / h ** .55 for h in range(1, 10))                       # thổi mạnh thì sáng tiếng hơn
        x = dsp.bp(x, 110, 1900) + .10 * whistle(rng, k, f0 * 3, 240) * e
        ev.append((t, x, g, .15))
    return far(place(secs(4.5), ev), 1500, 'station', -4)


@shot('HC-SFX-176', 'Dao thái trên thớt', 'ALL', -30., HAND, tags=('bếp', 'gỗ'))
def chopping(rng):
    f, d, a = wood(rng, 285, 7, .05)
    ev, t = [], 0.
    for i in range(15):
        crisp = burst(rng, secs(.05), .008, 900, 6500, .001, -1.5) * .7                                         # lưỡi qua rau
        ev += [(max(t - .03, 0), crisp, rng.uniform(.4, .8), -.05), (t, hit(rng, .2, f * rng.uniform(.98, 1.02), d, a, .5, 900, 6000, 1.1) + .06 * hit(rng, .2, np.array([3900, 6100]), [.05, .03], None, 0), rng.uniform(.7, 1), 0)]
        t += rng.uniform(.17, .21) if i != 8 else .45
    k = secs(.35)
    ev.append((t + .12, (grit(rng, k, 1700, 700, 5200) + .5 * unit(dsp.bp(dsp.noise(rng, k, -2), 500, 3000))) * lobe(k, .4, 1) * .28, 1, .15))       # gạt sang bên
    return dsp.space(place(secs(t + .8), ev), 'room', -18)


@shot('HC-SFX-177', 'Bước trên sỏi', 'ALL', -30., 'sỏi, đá vụn ven đường; phỏng dựng', tags=('bước chân',))
def gravel_steps(rng):
    def crunch(g):
        n = secs(.42)
        stones = [hit(rng, .03, rng.uniform(900, 5200, 5), rng.uniform(.003, .009, 5), None, .5) for _ in range(20)]
        e = curve(n, (0, 0), (.04, 1), (.22, .45), (.42, .95), (.7, .3), (1, 0))
        return (unit(dsp.mono(shower(rng, n, 420, stones, 1., 0, e + 1e-4))) * e ** .4 * .8 + .45 * unit(dsp.bp(dsp.noise(rng, n, -2), 500, 4200)) * e + np.pad(burst(rng, secs(.15), .02, 60, 330, .003, -3), (0, n - secs(.15))) * 1.4) * g
    ev = [(.56 * i + rng.uniform(-.015, .015) * (i > 0), crunch(rng.uniform(.8, 1)), 1, .12 * (-1) ** i) for i in range(6)]
    return dsp.space(place(secs(3.6), ev), 'outdoor', -24)


@shot('HC-SFX-178', 'Tốp người chạy trong hầm', 'WW3', -29., 'chạy tránh lên sân ga, giày mềm trên nền xi măng', tags=('bước chân', 'người'))
def runners(rng):
    ev = []
    for i in range(5):
        t, gap, p = rng.uniform(0, .5), rng.uniform(.29, .35), rng.uniform(-.9, .5)
        while t < 4.2:
            e = np.interp(t, [0, 1.6, 4.4], [.45, 1, .30])                                                  # tới gần rồi xa dần
            x = dsp.mono(step(rng, 'stone', 1.1))[:secs(.3)]
            ev.append((t, dsp.lp(x, 1600 + 3600 * e), e * rng.uniform(.6, 1), np.clip(p + .16 * t, -1, 1)))
            t += gap * rng.uniform(.95, 1.05)
        if i < 3:
            ev += [(u, breath(rng, .22, j % 2 == 0, 1500), .025, p) for j, u in enumerate(np.arange(.8 + .1 * i, 3.2, .36))]
    return dsp.space(place(secs(5.0), ev), 'station', -12)


@bed('HC-SFX-179', 'Hơi phòng lặng', 'ALL', -52., 'phòng đóng cửa, gần như không có gì', base=18., tags=('nền', 'im lặng'))
def room_tone(rng, n):
    settle = lambda g: hit(g, .2, *wood(g, g.uniform(300, 700), 5, .03), .2, 500, 3000, 2)
    return layers(n, (air(rng, n, -5, 40, 260), 0), (air(rng, n, -2.5, 260, 3500), -14), (sprinkle(rng, n, 7., settle, .9, .4), -12))


@shot('HC-SFX-180', 'Chậu sành vỡ', 'ALL', -26., 'sành đất nung rơi trên nền; phỏng dựng', tags=('sành', 'vỡ'))
def shatter(rng):
    sherd = lambda f: hit(rng, .25, f * np.array([1, 1.71, 2.63, 3.9]) * rng.uniform(.96, 1.04, 4), np.array([.06, .04, .025, .015]) * rng.uniform(.6, 1.3), [1, .7, .45, .25], .5, 1500, 8000, .8)
    ev = [(0, hit(rng, .5, np.array([310, 520, 880, 1330, 2100]), [.05, .05, .04, .03, .02], None, .9, 400, 6000, 3) + .9 * burst(rng, secs(.5), .035, 250, 5200, .0008, -2), 1.3, 0)]
    for _ in range(34):                         # mảnh văng, nảy, rồi nằm yên
        t, f, g, p = rng.exponential(.16) + .02, rng.uniform(700, 2600), rng.lognormal(-1., .5), rng.uniform(-.9, .9)
        gap = rng.uniform(.06, .16)
        for _ in range(rng.integers(1, 5)):
            ev.append((t, sherd(f), g, p))
            t, gap, g = t + gap, gap * .62, g * .55
    t, gap = .55, .13
    while gap > .022:                           # một mảnh tròn lắc lư rồi đứng
        ev.append((t, sherd(1150), .32 * (gap / .13) ** .5, .4))
        t, gap = t + gap, gap * .90
    return dsp.space(place(secs(2.6), ev), 'room', -17)
