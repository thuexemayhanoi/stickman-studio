"""Tiếng động 093–121: âm cảnh riêng của các phim Thế chiến II và III, rồi thiên nhiên và loài vật dùng chung. Tổng hợp hoàn toàn bằng mã.

Mã ghép nhiều tiếng: `seed: 900001`, `900002`... lấy riêng từng phần. Còi báo động và chấn động chỉ nghe từ rất xa.
"""
import numpy as np

from historical.assets.sfx.batch_04 import reeds
from historical.audio import babble, dsp
from historical.audio.foley import bed, burst, creak, far, grit, gust, hit, lobe, metal, modal, place, secs, shot, shower, whistle, wood
from historical.audio.foley2 import (SOLO, air, bark, chain, chirp, croak, curve, drops, lap, layers, low, motor, rain, rooster,
                                     snort, sprinkle, squeal, surf, talker, unit, voice)

SR = dsp.SR
BABBLE = ('historical/assets/sfx/babble',)
WW2 = 'vật dụng thời Thế chiến II phỏng dựng'
WW3 = 'tương lai gần giả tưởng, vật dụng dân sự; phỏng dựng'
NAT = 'âm thanh tự nhiên dựng từ mô hình vật lý; phỏng dựng'


def wind(rng, n, e, lo=120, hi=1500, slope=-4, sharp=1.):
    return np.stack([dsp.bp(dsp.noise(rng, n, slope), lo, hi) for _ in 'LR'], 1) * (e ** sharp)[:, None]


def breeze(rng, n, rate, floor):
    """Gió có dồn có lặng, hai đầu về mức giữa để mối vòng không hẫng."""
    e = gust(rng, n, rate, floor)
    w = curve(n, (0, 0), (min(.4, 2.5 * SR / n), 1), (1 - min(.4, 2.5 * SR / n), 1), (1, 0))
    return e.mean() + (e - e.mean()) * w


@shot('HC-SFX-093', 'Tiếng thở voi, xe đạp cót két, còi báo động', 'WW2', -28., 'voi con được nuôi trong sân nhà ở Belfast, xe đạp, còi dân phòng rất xa; phỏng dựng', tags=('voi', 'xe đạp', 'còi', 'xa'))
def duchess(rng):
    def elephant():                             # hơi rất dài, trầm, qua vòi: có tiếng ống và chút rung bụng
        out = np.zeros(secs(4.2))
        for t, d, up in ((0, 1.35, 1), (1.65, 2.1, 0)):
            k = secs(d)
            e = lobe(k, .55 if up else .22, 1.2)
            x = unit(dsp.bp(dsp.noise(rng, k, -4), 90, 900)) + .7 * whistle(rng, k, curve(k, (0, 260 if up else 330), (1, 340 if up else 210)), 70) + .35 * unit(dsp.bp(dsp.noise(rng, k, -2), 900, 3200))
            if not up:
                x = x * (1 + .35 * np.sin(2 * np.pi * np.cumsum(np.linspace(19, 11, k)) / SR))
            dsp.add(out, x * e * (.7 if up else 1), secs(t))
        return dsp.space(out, 'yard', -20)

    def bicycle():                              # mỗi vòng đạp hai tiếng cót két, xích và líp chạy đều
        n = secs(3.4)
        out = np.zeros((n, 2))
        for i, t in enumerate(np.arange(.05, 2.9, .46)):
            dsp.add(out, dsp.pan(squeal(rng, .19, [(0, 760), (.4, 980 - 60 * (i % 2)), (1, 700)], 8, .35), -.5 + .3 * t) * (.8 if i % 2 else 1), secs(t))
        tick = hit(rng, .03, rng.uniform(2300, 5200, 4), .006, None, .7)
        for t in np.arange(0, 3.2, .062):
            dsp.add(out, dsp.pan(tick * rng.uniform(.08, .16), -.5 + .3 * t), secs(t))
        return dsp.space(out, 'yard', -20)

    def siren():
        n = secs(6.4)
        f = curve(n, (0, 170), (.22, 395), (.5, 400), (.78, 230), (1, 165))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.sin(ph) + .35 * np.sin(2 * ph) + .22 * np.sin(1.19 * ph + 1) + .12 * np.sin(3 * ph)
        return far(x * curve(n, (0, 0), (.2, .8), (.55, 1), (1, 0)), 520, 'station', -2)
    return chain(rng, (0, 0, elephant), (4.1, -6, bicycle), (7.6, -9, siren))


@shot('HC-SFX-094', 'Ván giặt, nước dội, pháo rất xa như ai kê bàn', 'WW2', -28., 'phòng giặt tầng hầm; chấn động chỉ như tiếng kê bàn trên gác, phỏng dựng', tags=('giặt', 'nước', 'xa'))
def washboard(rng):
    def board():
        out = np.zeros((secs(2.9), 2))
        for i, t in enumerate(np.arange(0, 2.5, .43)):
            d = .30
            k = secs(d)
            r = curve(k, (0, 28), (.5, 62), (1, 34))                       # gợn ván kẽm
            tr = np.zeros(k)
            at = np.flatnonzero(np.diff(np.floor(np.cumsum(r) / SR)) > 0)
            tr[at] = rng.uniform(.6, 1, len(at))
            rib = np.convolve(tr, modal(rng, secs(.04), [480, 970, 1660, 2700], [.022, .016, .01, .006], [1, .8, .6, .35]))[:k]
            x = (unit(rib) + .35 * unit(dsp.bp(dsp.noise(rng, k, -3), 300, 3000)) + .25 * unit(dsp.mono(drops(rng, k, 200, 400, 1700, 0)))) * lobe(k, .5, .7)
            dsp.add(out, dsp.pan(x * (1 if i % 2 == 0 else .7), .1 * (-1) ** i), secs(t))
        return dsp.space(out, 'store', -17)

    def slosh():
        n = secs(2.4)
        e = curve(n, (0, 0), (.06, 1), (.35, .7), (.6, .15), (1, 0))
        x = unit(dsp.bp(dsp.noise(rng, n, -3), 250, 5500)) * e + .8 * unit(dsp.mono(drops(rng, n, 420, 280, 2200, 0, .8, e + 1e-4)))
        return dsp.space(x, 'store', -14)

    def table():                                # hai tiếng nặng, tròn, dội qua trần nhà
        ev = [(t, modal(rng, secs(.7), np.array([47, 76, 121]) * f, [.34, .22, .12], [1, .6, .3]) + burst(rng, secs(.7), .03, 60, 260, .006, -3) * .6, g, p) for t, f, g, p in ((0, 1, 1, -.2), (.82, .93, .75, .1))]
        ev.append((.95, hit(rng, .3, *metal(rng, 1500, 6, .12), .2), .02, .4))      # chén trên kệ khẽ rung
        return dsp.space(dsp.lp(place(secs(1.8), ev), 300), 'store', -12)
    return chain(rng, (0, 0, board), (3.0, -1, slosh), (5.6, -4, table))


@shot('HC-SFX-095', 'Còi tàu cảng Mersey, dao dĩa, ấm nước', 'WW2', -27., 'cảng Liverpool nghe từ trong bếp; phỏng dựng', tags=('còi', 'bữa ăn', 'nước', 'xa'))
def mersey(rng):
    def horns():
        n = secs(5.2)
        out = np.zeros((n, 2))
        for t, d, f, g, p in ((0, 2.3, 116.5, 1, -.5), (2.9, 1.9, 155.6, .55, .6)):
            k = secs(d)
            u = np.arange(k) / SR
            x = sum(a * np.sin(2 * np.pi * f * m * u + .3 * np.sin(2 * np.pi * 23 * u)) for m, a in ((1, 1), (2, .7), (3, .45), (4, .28), (5, .2))) * curve(k, (0, 0), (.09, 1), (.86, .9), (1, 0))
            dsp.add(out, dsp.pan(x + .25 * unit(dsp.bp(dsp.noise(rng, k, -3), 100, 700)) * lobe(k, .4, .6), p) * g, secs(t))
        return far(out, 700, 'station', -3)

    def cutlery():
        ev = []
        for t, f, g, p in ((0, 1, 1, -.2), (.33, 1.21, .5, -.1), (.80, .94, .8, .3), (1.05, 1.33, .45, .25), (1.62, 1.08, .9, -.15), (1.71, 1.5, .3, .1)):
            fr, d, a = metal(rng, 2350 * f, 7, .22)
            ev.append((t, hit(rng, .4, fr, d, a, .5, 3000, 12000, .5) + .8 * hit(rng, .4, np.array([1180, 2620, 4400]) * f, [.12, .08, .05], [1, .5, .3], .3), g, p))
        k = secs(.35)                           # dao miết đĩa
        ev.append((.42, unit(grit(rng, k, 2600, 2300, 8500)) * lobe(k, .5, 1.2) * .10, 1, .1))
        return dsp.space(place(secs(2.3), ev), 'room', -18)

    def kettle():                               # sôi lục bục rồi còi hơi lên dần
        n = secs(4.6)
        f = curve(n, (0, 900), (.45, 1350), (.6, 1720), (1, 1760))
        e = curve(n, (0, 0), (.35, .12), (.62, 1), (.88, .9), (1, 0))
        tone = np.sin(2 * np.pi * np.cumsum(f * (1 + .004 * dsp.wander(rng, n, 18))) / SR) * (1 + .15 * dsp.wander(rng, n, 25)) + .45 * whistle(rng, n, f * 1.01, 160)
        hiss = unit(dsp.bp(dsp.noise(rng, n, -1), 1200, 7000))
        boil = unit(dsp.mono(drops(rng, n, 70, 180, 620, 0)))
        return dsp.space(tone * e * .8 + hiss * curve(n, (0, .1), (.5, .5), (.9, .6), (1, 0)) * .35 + boil * curve(n, (0, .7), (.6, 1), (1, 0)) * .25, 'room', -18)
    return chain(rng, (0, -3, horns), (5.0, 0, cutlery), (7.1, -3, kettle))


@bed('HC-SFX-096', 'Rừng đêm, mưa trên mái lá, máy đò', 'WW2', -34., 'lán cao su Amazon ban đêm; phỏng dựng', base=26., tags=('rừng', 'mưa', 'máy', 'xa'))
def amazon(rng, n):
    t = np.arange(n) / SR
    ring = np.zeros((n, 2))
    for f, r, p, g in ((3950, 23, -.8, 1), (4720, 31, .7, .8), (5600, 14, .1, .5), (2900, 9, -.3, .5)):
        gate = np.clip(.5 + .9 * dsp.wander(rng, n, .5), 0, 1)
        ring += dsp.pan(np.sin(2 * np.pi * f * t + .8 * dsp.wander(rng, n, 5)) * np.clip(np.sin(2 * np.pi * r * t), 0, 1) ** 2 * gate, p) * g
    frogs = []
    for f, p, rate in ((410, -.7, 24), (1180, .5, 60), (560, .85, 33)):
        at = rng.uniform(0, 3)
        while at < n / SR:
            frogs.append((at, croak(rng, f, rate, rng.uniform(.15, .4)), rng.uniform(.5, 1), p))
            at += rng.uniform(.9, 3.4)
    drip = drops(rng, n, 7, 500, 1700, .8, .6)
    boat = dsp.pan(motor(rng, n, 7.5, ((88, .06), (147, .04), (232, .025)), .2, .5) * curve(n, (0, .5), (.5, 1), (1, .5)), .5)
    return layers(n, (rain(rng, n, 'thatch'), 0), (unit(ring), -13), (far(place(n, frogs), 3000, 'outdoor', -14)[:n], -7), (drip, -7), (far(boat, 420, 'station', -8)[:n], -7))


@shot('HC-SFX-097', 'Tiếng sáo miệng giả tiếng chim, sáu câu', 'WW3', -27., 'sáu câu báo hiệu bằng huýt miệng, giai điệu mới của phim; giả tưởng', tags=('sáo miệng', 'chim', 'tín hiệu'))
def lip_birds(rng):
    def phrase(notes):                          # [(giây, dài, Hz đầu, Hz cuối)]
        out = np.zeros(secs(notes[-1][0] + notes[-1][1] + .15))
        for t, d, a, b in notes:
            k = secs(d)
            f = curve(k, (0, a), (.6, b), (1, b * .985)) * (1 + .006 * dsp.wander(rng, k, 12))
            x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .06 * np.sin(4 * np.pi * np.cumsum(f) / SR) + .16 * whistle(rng, k, f, 220) + .03 * unit(dsp.bp(dsp.noise(rng, k, -1), 1500, 7000))
            dsp.add(out, x * lobe(k, .3, .7), secs(t))
        return dsp.space(out, 'yard', -15)
    six = [((0, .22, 1650, 2100), (.30, .34, 2100, 1750)),                                      # có người
           ((0, .10, 2350, 2500), (.15, .10, 2350, 2500), (.30, .10, 2350, 2500), (.45, .10, 2350, 2500)),     # nằm im
           ((0, .50, 1500, 1500), (.58, .42, 1500, 2000)),                                      # về nhà
           ((0, .16, 1900, 1400), (.22, .16, 1900, 1400), (.50, .40, 1400, 1950)),              # có đồ ăn
           ((0, .09, 2700, 2200), (.12, .09, 2500, 2050), (.24, .09, 2300, 1900), (.36, .30, 1700, 2600)),     # cẩn thận
           ((0, .28, 1580, 1780), (.34, .28, 1780, 1330), (.70, .62, 1330, 1580))]              # hết rồi, ra đi
    return chain(rng, *[(2.0 * i, 0, lambda p=p: phrase(p)) for i, p in enumerate(six)])


@bed('HC-SFX-098', 'Kim giây, mưa, giọng qua loa bàn', 'WW3', -36., WW3, base=24., tags=('đồng hồ', 'mưa', 'loa'), deps=BABBLE)
def eleven_minutes(rng, n):
    f, d, a = metal(rng, 2100, 6, .035)
    ticks = place(n, [(.45 + k, hit(rng, .1, f, d, a, .9, 2500, 9000, .6) * .6 + hit(rng, .1, *wood(rng, 520, 5, .03), .2) * .5, .85 + .15 * (k % 2), -.35) for k in range(int(n / SR))])
    speaker = dsp.bp(np.nan_to_num(talker(rng, n, babble.load('murmur'), 1., 2.4)), 380, 2900, 3) + .02 * dsp.noise(rng, n, -1)
    return layers(n, (dsp.space(ticks, 'office', -16)[:n], 0), (dsp.lp(rain(rng, n, 'glass'), 4200), -5), (dsp.space(speaker, 'office', -14)[:n] * [1.15, .8], -5))


def rails(rng, d, joint, hollow=0., g=1.):
    """Toa tàu qua mối ray: hai cặp bánh, bốn tiếng một nhịp. hollow: trên cầu sắt."""
    n = secs(d)
    roll = np.stack([dsp.bp(dsp.noise(rng, n, -5), 40, 420) for _ in 'LR'], 1) * (1 + .15 * dsp.wander(rng, n, 5))[:, None]
    out, t, gap = np.zeros((n, 2)), .1, .11 * joint
    f, q, a = metal(rng, 310, 9, .5)
    while t < d - .05:
        for dt, w, p in ((0, 1, -.25), (gap, .85, -.2), (joint * .47, .7, .25), (joint * .47 + gap, .6, .3)):
            x = modal(rng, secs(.3), [61, 104, 172], [.15, .10, .07], [1, .8, .5]) + .35 * hit(rng, .3, *metal(rng, 640, 6, .08), .5, 500, 4500, 1.5)
            if hollow:
                x = np.pad(x, (0, secs(.6) - len(x))) + hollow * hit(rng, .6, f, q, a, .2, 300, 3000, 3)
            dsp.add(out, dsp.pan(x * w * rng.uniform(.85, 1.1), p), secs(t + dt))
        t += joint * rng.uniform(.985, 1.015)
    return (unit(roll) * .35 + out) * g


@shot('HC-SFX-099', 'Nhịp bánh ray ba tốc độ và tiếng cầu sắt', 'WW3', -27., 'tàu dân sự chạy vòng; phỏng dựng', tags=('tàu', 'ray', 'cầu'))
def three_speeds(rng):
    def leg(joint, hollow=0., wet=-20):
        def f():
            x = rails(rng, 6., joint, hollow)
            return dsp.space(x * curve(len(x), (0, 0), (.08, 1), (.90, 1), (1, 0))[:, None], 'station' if hollow else 'hut', wet)
        return f
    return chain(rng, (0, -2, leg(1.55)), (5.6, -1, leg(1.02)), (11.2, 0, leg(.68)), (16.8, 0, leg(1.02, 1.1, -9)))


def harbour(rng, n, chain_=-9, crane=0):
    phao = lambda g: hit(g, 2.2, np.array([1, 2.41, 3.9]) * 505, [2.2, 1.2, .6], [1, .5, .25], .1, soft=1)      # chuông phao lắc theo sóng
    ropes = sprinkle(rng, n, 5.2, lambda g: creak(g, g.uniform(.6, 1.1), 18, 44, g.uniform(200, 280)), .5, .3)
    return [(lap(rng, n, .8, 230, 1100), 0), (far(sprinkle(rng, n, 7.5, phao, .8, .3), 1800, 'station', -8)[:n], chain_), (dsp.space(ropes, 'yard', -16)[:n], -6), (dsp.lp(surf(rng, n, 9, .5), 900), -7)]


@bed('HC-SFX-100', 'Bến cảng yên lặng khi không có tàu và khi có', 'WW3', -37., 'cảng nhỏ giả tưởng; mặc định là lúc vắng, seed 900001 là lúc có phà vào', base=26., tags=('biển', 'cảng', 'xa'), deps=BABBLE)
def quiet_port(rng, n):
    seed = rng.bit_generator.seed_seq.entropy[-1]
    parts = harbour(rng, n)
    if seed > SOLO:
        k = secs(3.2)
        u = np.arange(k) / SR
        horn = np.zeros(n)
        dsp.add(horn, sum(a * np.sin(2 * np.pi * 138.6 * m * u) for m, a in ((1, 1), (1.5, .7), (2, .4), (3, .25))) * curve(k, (0, 0), (.08, 1), (.88, .9), (1, 0)), secs(3))
        crowd = sum(dsp.pan(talker(rng, n, babble.load('murmur'), 1, 1.2), p) for p in (-.7, -.2, .3, .8))
        parts += [(far(dsp.stereo(motor(rng, n, 9, ((54, .1), (93, .07), (160, .05)), .1, .5)), 420, 'yard', -9)[:n], -3), (far(horn, 900, 'station', -4)[:n], -2), (far(crowd, 1900, 'yard', -9)[:n], -5)]
    return layers(n, *parts)


# ── loài vật và thiên nhiên dùng chung ───────────────────────
@shot('HC-SFX-101', 'Gà gáy sớm', 'ALL', -29., NAT, tags=('gà', 'sáng'))
def cock(rng):
    a, b = rooster(rng, 610), rooster(rng, 690)
    out = np.zeros((secs(6.4), 2))
    dsp.add(out, dsp.pan(dsp.lp(a, 5200), -.3), 0)
    dsp.add(out, dsp.pan(dsp.lp(b, 2100), .7) * .32, secs(2.5))          # con ở xóm bên trả lời
    dsp.add(out, dsp.pan(dsp.lp(rooster(rng, 560), 1500), -.9) * .20, secs(4.1))
    return dsp.space(out, 'yard', -13)


@shot('HC-SFX-102', 'Chó sủa xa', 'ALL', -31., NAT, tags=('chó', 'xa'))
def dogs(rng):
    ev, f = [], rng.uniform(380, 440)
    for t in (0, .33, .95, 1.27, 1.58, 2.7, 3.02):
        ev.append((t + rng.normal(0, .015), bark(rng, f * rng.uniform(.95, 1.06), rng.uniform(.15, .2)), rng.uniform(.75, 1), -.35))
    for t in (1.9, 2.25, 3.5, 3.82, 4.2):
        ev.append((t, bark(rng, f * 1.42, .12, .75), rng.uniform(.25, .4), .6))
    return far(place(secs(4.8), ev), 2300, 'station', -10)


@bed('HC-SFX-103', 'Mưa trên lá và sân đất', 'ALL', -33., NAT, base=18., tags=('mưa',))
def rain_yard(rng, n):
    return layers(n, (rain(rng, n, 'leaf'), 0), (rain(rng, n, 'mud'), -3), (drops(rng, n, 20, 450, 1600, .8, .6), -9))


@bed('HC-SFX-104', 'Mưa trên bạt vải', 'ALL', -33., NAT, base=16., tags=('mưa', 'vải'))
def rain_canvas(rng, n):
    e = .75 + .25 * gust(rng, n, .5)
    sag = np.stack([dsp.bp(dsp.noise(rng, n, -4), 40, 160) for _ in 'LR'], 1) * (np.clip(dsp.wander(rng, n, .7), 0, None) ** 2)[:, None]
    return layers(n, (dsp.space(rain(rng, n, 'canvas', e), 'hut', -14)[:n], 0), (sag, -9), (drops(rng, n, 5, 700, 1500, .7, .5), -10))


@bed('HC-SFX-105', 'Mưa đập cửa kính', 'WW3', -35., 'mưa hắt lên cửa sổ, nghe từ trong phòng; phỏng dựng', base=16., tags=('mưa', 'kính', 'trong nhà'))
def rain_glass(rng, n):
    e = .35 + .9 * gust(rng, n, .4, .1)
    trickle = drops(rng, n, 30, 900, 2600, .4, .6, np.full(n, 1.)) * .5
    outside = dsp.lp(rain(rng, n, 'mud', .7 + .3 * e), 650)
    return layers(n, (dsp.space(rain(rng, n, 'glass', e), 'office', -16)[:n], 0), (trickle, -11), (outside, -4))


@shot('HC-SFX-106', 'Sấm rền xa', 'ALL', -30., NAT, tags=('sấm', 'xa'))
def thunder(rng):
    n = secs(7.5)
    out = np.zeros((n, 2))
    for t, d, g, p in ((0, 3.4, .55, -.5), (1.3, 3.8, 1, .1), (3.1, 4.0, .6, .6)):
        k = secs(d)
        e = curve(k, (0, 0), (.16, .8), (.24, 1), (.5, .5), (1, 0)) * (1 + .35 * dsp.wander(rng, k, 6))
        dsp.add(out, dsp.pan(unit(dsp.bp(dsp.noise(rng, k, -6), 26, 230)) * e, p) * g, secs(t))
    return far(out, 330, 'outdoor', -8)


@bed('HC-SFX-107', 'Ếch nhái đồng đêm', 'ALL', -35., NAT, base=24., tags=('ếch', 'đêm'))
def frogs(rng, n):
    ev = []
    for f, rate, d, rest, p, g in ((330, 21, .42, 2.2, -.5, 1), (690, 38, .20, .52, .35, .7), (735, 41, .19, .47, .8, .55), (1500, 70, .09, .30, -.85, .35), (640, 36, .22, .60, -.2, .6), (1720, 80, .07, .26, .6, .3)):
        t = rng.uniform(0, 2)
        while t < n / SR:                       # từng con lên một tràng rồi nghỉ
            for _ in range(rng.integers(4, 14)):
                ev.append((t, croak(rng, f, rate, d * rng.uniform(.9, 1.1)), g * rng.uniform(.6, 1), p))
                t += d + rest * rng.uniform(.8, 1.2)
            t += rng.uniform(1, 5)
    return layers(n, (dsp.space(place(n, ev), 'outdoor', -18)[:n], 0), (air(rng, n, -4, 80, 700), -13), (drops(rng, n, 1.2, 500, 1100, .6), -10))


@bed('HC-SFX-108', 'Ve mùa hè', 'ALL', -38., NAT, base=22., tags=('ve', 'trưa'))
def cicadas(rng, n):
    out = np.zeros((n, 2))
    for f, r, p, g in ((4300, 118, -.7, 1), (4850, 134, .5, .8), (5500, 96, .9, .5), (3900, 150, -.2, .45)):
        t, e = rng.uniform(-3, 2), np.zeros(n)
        while t < n / SR:                       # dâng, giữ, hụt dần
            d = rng.uniform(5, 9)
            k = secs(d)
            y = curve(k, (0, 0), (.22, .8), (.7, 1), (1, 0)) ** 1.5
            dsp.add(e, y[secs(-t):] if t < 0 else y, secs(max(t, 0)))
            t += d * rng.uniform(.8, 1.2)
        u = np.cumsum(r * (1 + .05 * dsp.wander(rng, n, 2))) / SR
        pulse = np.clip(np.sin(2 * np.pi * u), 0, 1) ** 1.5 * (.7 + .3 * np.sin(2 * np.pi * u / 9))
        out += dsp.pan(whistle(rng, n, np.full(n, float(f)), 420) * pulse * e, p) * g
    return layers(n, (dsp.lp(out, 7000), 0), (air(rng, n, -3, 200, 2500), -20))


@bed('HC-SFX-109', 'Mương nước chảy', 'ALL', -36., NAT, base=18., tags=('nước', 'suối'))
def ditch(rng, n):
    e = .8 + .2 * dsp.wander(rng, n, 1.2)
    a = drops(rng, n, 330, 350, 1700, .8, .8, np.clip(e, .1, None))
    b = drops(rng, n, 90, 900, 3400, .9, .8)
    run = np.stack([dsp.bp(dsp.noise(rng, n, -3), 250, 2600) for _ in 'LR'], 1) * np.clip(e, .1, None)[:, None]
    return layers(n, (a, 0), (b, -7), (run, -5))


@bed('HC-SFX-110', 'Sóng biển vỗ bãi', 'ALL', -34., NAT, base=30., tags=('biển',))
def beach(rng, n):
    return surf(rng, n, 7.2, 1.1, .08)


@shot('HC-SFX-111', 'Chim biển', 'ALL', -31., NAT, tags=('chim', 'biển'))
def gulls(rng):
    def cry(f, d):
        k = secs(d)
        return voice(rng, f * curve(k, (0, .75), (.2, 1.25), (.5, 1.12), (1, .72)), [(0, (1300, 2700, 3900, 5200)), (.4, (1900, 3300, 4400, 5600)), (1, (1200, 2500, 3700, 5000))], lobe(k, .25, .7), 1., .10, .20, .06)
    ev = [(t, cry(f * rng.uniform(.97, 1.03), d), g, p) for t, d, f, g, p in ((0, .55, 820, .9, -.4), (.75, .38, 860, 1, -.35), (1.22, .34, 850, .85, -.3), (1.64, .33, 830, .7, -.25), (2.05, .31, 800, .55, -.2), (2.9, .6, 1010, .35, .7), (3.6, .36, 1040, .3, .75))]
    return far(place(secs(4.2), ev), 4200, 'outdoor', -12)


@bed('HC-SFX-112', 'Chim sẻ, chào mào ban ngày', 'ALL', -39., NAT, base=22., tags=('chim', 'vườn'))
def sparrows(rng, n):
    def sparrow(g):
        f = g.uniform(3600, 4700)
        k = g.integers(2, 8)
        return dsp.mono(place(secs(.17 * k + .15), [(.17 * i + g.uniform(0, .04), chirp(g, f * g.uniform(.93, 1.07), g.uniform(.045, .08), g.uniform(-.35, .1), .05), g.uniform(.5, 1), 0) for i in range(k)]))

    def bulbul(g):                              # câu bốn nốt tròn, lên rồi xuống
        s = g.uniform(.95, 1.05)
        return dsp.mono(place(secs(1.1), [(t, chirp(g, f * s, d, w), a, 0) for t, f, d, w, a in ((0, 1900, .10, .12, .7), (.17, 2450, .13, .10, 1), (.37, 2100, .11, -.10, .9), (.55, 2750, .20, -.22, .8))]))
    e = gust(rng, n, .3, .3)
    leaves = np.stack([dsp.bp(dsp.noise(rng, n, -1), 1800, 8000) for _ in 'LR'], 1) * e[:, None] ** 2
    return layers(n, (dsp.space(sprinkle(rng, n, 1.3, sparrow, .9, .5), 'yard', -18)[:n], 0), (dsp.space(sprinkle(rng, n, 5.0, bulbul, .7, .3), 'yard', -14)[:n], -1), (leaves, -14))


@bed('HC-SFX-113', 'Ruồi và muỗi vo ve', 'ALL', -41., NAT, base=20., tags=('côn trùng', 'nóng'))
def flies(rng, n):
    out = np.zeros((n, 2))

    def buzz(f0, d, g, near):
        k = secs(d)
        path = np.clip(dsp.wander(rng, k, 1.5) * .7, -1, 1)
        f = f0 * (1 + .05 * dsp.wander(rng, k, 5) + .03 * np.gradient(path) * SR / 40)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = sum(np.sin(m * ph) / m ** near for m in range(1, 9)) * (1 + .3 * dsp.wander(rng, k, 22)) * lobe(k, .5, 1.) * (.35 + .65 * np.abs(np.cos(1.3 * path)))
        return dsp.pan(x, 0) * np.stack([np.cos((path + 1) * np.pi / 4), np.sin((path + 1) * np.pi / 4)], 1) * 1.4 * g
    t = .2
    while t < n / SR - .5:
        d = rng.uniform(.6, 2.8)
        dsp.add(out, buzz(rng.uniform(165, 215), d, rng.uniform(.4, 1), .8), secs(t))
        t += d * rng.uniform(.5, 1.5) + rng.exponential(.6)
    for t in np.arange(2.5, n / SR - 3, 7.5):
        dsp.add(out, buzz(rng.uniform(540, 610), 2.6, .16, 1.3), secs(t))
    return layers(n, (dsp.hp(out, 140), 0), (air(rng, n, -4, 80, 500), -17))


@shot('HC-SFX-114', 'Bò rống xa', 'ALL', -31., NAT, tags=('bò', 'xa'))
def cattle(rng):
    ev = [(0, low(rng, 118, 2.0), 1, -.4), (2.9, low(rng, 152, 1.4, 1.6), .45, .5)]
    return far(place(secs(4.6), ev), 1500, 'station', -11)


@shot('HC-SFX-115', 'Vó ngựa đi bước một', 'MED', -28., 'ngựa không đóng móng sắt đi trên đường đất nện; phỏng dựng', tags=('ngựa', 'bước'))
def hooves(rng):
    def hoof():
        x = burst(rng, secs(.25), .014, 70, 700, .002, -3) * 1.2 + .7 * modal(rng, secs(.25), rng.uniform(.93, 1.07) * np.array([205, 390, 640]), [.06, .04, .025], [1, .7, .35])
        dsp.add(x, grit(rng, secs(.1), 900, 900, 5000) * lobe(secs(.1), .2) * .04, secs(.01))
        return x
    ev, t = [], 0.
    for i in range(18):
        ev.append((t + rng.normal(0, .008), hoof(), (1, .75, .9, .7)[i % 4] * rng.uniform(.9, 1.1), -.6 + .07 * i))
        t += (.30, .27, .31, .27)[i % 4]
    for t in (1.1, 3.4):                        # khớp yên da khẽ rên
        ev.append((t, creak(rng, .35, 32, 60, 560), .10, 0))
    return dsp.space(place(secs(5.6), ev), 'yard', -20)


@shot('HC-SFX-116', 'Ngựa phì, cựa móng', 'MED', -28., NAT, tags=('ngựa',))
def horse(rng):
    thud = lambda: burst(rng, secs(.25), .016, 60, 600, .002, -3) + .5 * modal(rng, secs(.25), [180, 340], [.06, .04], [1, .6])
    k = secs(.5)
    ev = [(0, snort(rng, .85), 1, -.1), (1.25, thud(), .8, .2), (1.62, thud(), .55, .25), (1.35, grit(rng, k, 700, 400, 3600) * lobe(k, .4) * .06, 1, .2),
          (2.35, unit(dsp.bp(dsp.noise(rng, k, -3), 200, 1600)) * lobe(k, .35, 1.3) * .10, 1, 0), (2.9, snort(rng, .5, 21, 560), .45, -.1)]
    return dsp.space(place(secs(3.7), ev), 'hut', -17)


@shot('HC-SFX-117', 'Lạc đà gầm gừ', 'MED', -29., NAT, tags=('lạc đà',))
def camel(rng):
    def groan(f, d, v):
        k = secs(d)
        x = voice(rng, f * curve(k, (0, .85), (.3, 1.1), (.6, .95), (1, .75)), v, lobe(k, .4, .6), .8, .25, .65, .08)
        return x + .35 * unit(dsp.mono(drops(rng, k, 26, 160, 420, 0))) * lobe(k, .5) * .25       # tiếng ọc trong cổ
    ev = [(0, groan(92, 1.5, [(0, 'm'), (.3, 'ơ'), (.7, 'a'), (1, 'ơ')]), 1, -.1), (1.75, groan(84, .9, [(0, 'ơ'), (.6, 'o'), (1, 'm')]), .75, -.05), (2.9, snort(rng, .7, 17, 430), .35, 0)]
    return dsp.space(dsp.lp(place(secs(3.9), ev), 2600), 'outdoor', -20)


@bed('HC-SFX-118', 'Gió đồng cỏ khô', 'CQ', -37., NAT, base=22., tags=('gió', 'cỏ'))
def steppe(rng, n):
    e = breeze(rng, n, .5, .12)
    late = np.roll(e, secs(.35))                # luống cỏ rạp sau cơn gió một nhịp
    grass = np.stack([dsp.bp(dsp.noise(rng, n, -1), 2000, 8500) * a for a in (e, late)], 1)
    return layers(n, (grass * np.stack([e, late], 1), 0), (wind(rng, n, e, 140, 800), -9), (reeds(rng, n, e, (900, 2600), 70), -4))


@bed('HC-SFX-119', 'Gió tuyết ngoài vách', 'WW1', -37., 'bão tuyết nghe từ trong nhà gỗ; phỏng dựng', base=24., tags=('gió', 'tuyết', 'trong nhà'))
def blizzard(rng, n):
    e = breeze(rng, n, .4, .25)
    howl = sum(dsp.pan(whistle(rng, n, f * (.80 + .42 * dsp.smooth(e, 300)), w) * a, p) for f, w, a, p in ((235, 14, 1, -.4), (352, 20, .7, .35), (540, 40, .35, 0)))
    flakes = shower(rng, n, 420, [hit(rng, .01, rng.uniform(2500, 9000, 3), .002, None, .8, 2500, 12000, .3) for _ in range(8)], .8, .9, np.clip(e - .3, 0, None) ** 2 * 3)
    rattle = sprinkle(rng, n, 6.5, lambda g: dsp.mono(place(secs(.7), [(t, hit(g, .15, *wood(g, 300, 5, .05), .3), g.uniform(.3, 1), 0) for t in np.sort(g.uniform(0, .5, 4))])), .6, .4)
    return layers(n, (howl * (e[:, None] ** 1.6), 0), (dsp.lp(wind(rng, n, e, 60, 500), 420), -2), (flakes, -13), (rattle, -9))


@bed('HC-SFX-120', 'Gió qua bụi tre', 'CQ', -36., NAT, base=22., tags=('gió', 'tre'))
def bamboo(rng, n):
    e = breeze(rng, n, .33, .2)
    leaves = shower(rng, n, 1500, [hit(rng, .012, rng.uniform(1800, 7500, 4), rng.uniform(.002, .005, 4), None, .6, 2000, 9000, .4) for _ in range(12)], .7, .9, e ** 2)
    knock = lambda g: hit(g, .25, g.uniform(330, 720) * np.array([1, 2.7, 4.9]), [.09, .045, .02], [1, .4, .2], .35, 700, 5000, 1.4, .5)
    knocks = shower(rng, n, 1.6, [knock(rng) for _ in range(8)], .6, .7, np.clip(e - .45, 0, None) * 3)
    bend = sprinkle(rng, n, 4.5, lambda g: creak(g, g.uniform(.7, 1.4), 14, 34, g.uniform(420, 560)), .6, .3)
    return layers(n, (leaves, 0), (dsp.space(knocks, 'yard', -17)[:n], -3), (dsp.space(bend, 'yard', -17)[:n], -7), (wind(rng, n, e, 100, 900), -9))


@shot('HC-SFX-121', 'Cành thông trút tuyết', 'WW1', -32., NAT, tags=('tuyết', 'rừng'))
def snow_bough(rng):
    n = secs(3.2)
    fall = curve(n, (0, 0), (.08, .10), (.20, 1), (.33, .30), (.55, .08), (1, 0))
    x = unit(dsp.bp(dsp.noise(rng, n, -3), 300, 3800)) * fall
    dust = unit(dsp.mono(shower(rng, n, 700, [hit(rng, .012, rng.uniform(1200, 6000, 4), .003, None, .5) for _ in range(8)], 1., 0))) * fall ** .7 * .35
    ev = [(0, creak(rng, .40, 26, 84, 520), .45, -.1), (.80, burst(rng, secs(.5), .06, 45, 360, .012, -3), 5., 0), (1.02, burst(rng, secs(.4), .05, 55, 450, .012, -3), 2.6, .2),
          (1.7, creak(rng, .55, 24, 11, 430), .16, -.1)]
    return dsp.space(dsp.stereo(x * .8 + dust) + place(n, ev), 'outdoor', -24)
