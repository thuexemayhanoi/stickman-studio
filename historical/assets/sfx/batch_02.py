"""Tiếng động 022–042: kho thóc thời Chiến Quốc, bước chân, thiên nhiên, nền ga ngầm. Tổng hợp hoàn toàn bằng mã.

Tiếng người trong đám đông trộn từ giọng tổng hợp của chính dự án (historical/audio/babble.py), không thu người thật.
"""
import numpy as np

from historical.audio import babble, dsp
from historical.audio.foley import (bed, burst, chatter, creak, crowd_walk, far, grit, gust, hit, lobe, metal, modal, paper_snaps, place,
                                    secs, shaped, shot, shower, step, walk, whistle, wood)

SR = dsp.SR
CQ = 'vật liệu thời Chiến Quốc: thẻ tre, đấu gỗ, đồ sành; âm sắc phỏng dựng'


@shot('HC-SFX-022', 'Dao khắc thẻ tre', 'CQ', -33., CQ, tags=('viết', 'tre'))
def carve(rng):
    n = secs(3.1)
    out = np.zeros((n, 2))
    t = .04
    while t < 2.75:                             # đường khía: ấn, trượt, bật dăm
        d = rng.uniform(.13, .30)
        k = secs(d)
        rate = np.linspace(rng.uniform(150, 210), rng.uniform(260, 380), k)
        ph = np.cumsum(rate) / SR
        tr = np.zeros(k)
        at = np.flatnonzero(np.diff(np.floor(ph)) > 0)
        tr[at] = rng.lognormal(0, .5, len(at))
        ir = modal(rng, secs(.03), rng.uniform(.95, 1.05) * np.array([910, 1740, 2900, 4600]), [.014, .010, .007, .005], [1, .9, .6, .4])
        x = np.convolve(tr, ir)[:k] * lobe(k, .6, 1.2)
        x += .25 * dsp.bp(dsp.noise(rng, k), 2500, 9000) * lobe(k, .6, 2)
        dsp.add(out, dsp.stereo(x * .4 * rng.uniform(.6, 1)), secs(t))
        dsp.add(out, dsp.pan(hit(rng, .06, rng.uniform(1600, 3400, 3), [.012, .009, .006], None, .8) * .28, rng.uniform(-.2, .3)), secs(t + d))
        if rng.random() < .3:                   # dăm rơi xuống bàn
            dsp.add(out, dsp.pan(hit(rng, .05, rng.uniform(2400, 5200, 3), .006) * .06, .4), secs(min(2.95, t + d + rng.uniform(.12, .2))))
        t += d + rng.uniform(.09, .30)
    return dsp.space(out, 'narrator', -19)


def slip(rng, g=1.):
    """Một thẻ tre chạm thẻ khác."""
    f = rng.uniform(780, 1650)
    return g * hit(rng, .12, f * np.array([1, 2.05, 2.9, 4.3, 5.9]), [.045, .028, .02, .012, .008], [1, .7, .55, .4, .25], .6, 2000, 9000, .6)


@shot('HC-SFX-023', 'Thẻ tre lách cách', 'CQ', -31., CQ, tags=('tre',))
def slips(rng):
    n = secs(1.6)
    ev = [(.02, slip(rng, .7), 1, -.1)]
    for c, k, w in ((.14, 7, .10), (.52, 9, .14), (1.02, 5, .07)):
        ev += [(max(0, rng.normal(c + w, w / 1.5)), slip(rng), rng.uniform(.15, .7), rng.uniform(-.4, .4)) for _ in range(k)]
    ev.append((1.22, hit(rng, .3, *wood(rng, 260, 6, .09), .4, soft=.8), .7, 0))       # đặt bó thẻ xuống bàn
    ev += [(1.22 + rng.uniform(0, .05), slip(rng), rng.uniform(.3, .6), rng.uniform(-.3, .3)) for _ in range(5)]
    cord = shaped(np.r_[dsp.bp(dsp.noise(rng, n), 1500, 6000)], [(.05, .5, .02, .5), (.6, 1.1, .015, .5)])
    return dsp.space(place(n, ev) + dsp.stereo(cord), 'narrator', -18)


@shot('HC-SFX-024', 'Thóc đổ vào đấu', 'CQ', -29., CQ, tags=('thóc',))
def pour(rng):
    n = secs(3.2)
    t = np.arange(n) / SR
    env = np.interp(t, [0, .12, .35, 2.2, 2.7, 3.1], [0, .5, 1, .95, .3, 0]) * (1 + .12 * dsp.wander(rng, n, 9))
    husk = [hit(rng, .015, rng.uniform(1800, 9000, 4), rng.uniform(.0015, .005, 4), None, .8, 2500, 12000, .3) for _ in range(12)]
    box = [hit(rng, .06, *wood(rng, rng.uniform(260, 420), 6, .035), .3, 700, 5000, .6) for _ in range(8)]
    grains = shower(rng, n, 5200, husk, .7, .5, env)
    empty = np.interp(t, [0, 1.6, 3.2], [1, .25, .1])       # đấu còn rỗng thì kêu gỗ, đầy dần thì đục
    knock = shower(rng, n, 420, box, .6, .3, env * empty)
    f = np.interp(t, [0, 2.6], [430, 1250])                 # khoang đấu ngắn lại, tiếng cao dần
    tone = whistle(rng, n, f, 260) * env
    s = grains.std()
    return dsp.space(grains + knock * 1.1 * s / knock.std() + dsp.stereo(tone) * .55 * s / tone.std(), 'store', -20)


@shot('HC-SFX-025', 'Gạt đấu', 'CQ', -30., CQ, tags=('thóc', 'gỗ'))
def strike_measure(rng):
    n = secs(1.05)
    rub = .7 * grit(rng, n, 1300, 900, 5200) + .5 * dsp.bp(dsp.noise(rng, n, -3), 300, 2200)
    x = shaped(rub, [(.10, .62, 1, .7)]) * .28
    husk = [hit(rng, .015, rng.uniform(1800, 8000, 4), .003, None, .8, 2500, 12000, .3) for _ in range(8)]
    env = np.zeros(n)
    env[secs(.45):secs(.95)] = lobe(secs(.95) - secs(.45), .3, 1.5)
    spill = shower(rng, n, 1500, husk, .8, .6, env)
    ev = [(.03, hit(rng, .3, *wood(rng, 410, 6, .08), .6), .55, -.2), (.63, hit(rng, .3, *wood(rng, 350, 6, .09), .6), .8, .25)]
    return dsp.space(dsp.stereo(x) + spill * .10 / (spill.std() + 1e-9) + place(n, ev), 'store', -19)


@shot('HC-SFX-026', 'Cửa gỗ nặng', 'CQ', -26., 'cửa kho hai cánh, ngõng gỗ', tags=('cửa', 'gỗ'))
def heavy_door(rng):
    n = secs(3.7)
    ev = [(.03, hit(rng, .5, *wood(rng, 170, 7, .16), .5, 400, 4000, 2), .7, -.2),              # nhấc then
          (.26, hit(rng, .4, *wood(rng, 240, 6, .12), .6), .5, -.1)]
    for t, d, a, b, f, g in ((.45, 1.15, 48, 150, 430, .75), (1.45, .95, 105, 230, 560, .62), (2.2, .55, 60, 120, 380, .5)):
        ev.append((t, creak(rng, d, a, b, f), g, .15))
        ev.append((t, creak(rng, d, a * 1.01, b * .99, f * 2.6), g * .35, .2))
    k = secs(2.3)
    ev.append((.45, dsp.bp(dsp.noise(rng, k, -4), 60, 420) * lobe(k, .5, 1.2), .10, 0))        # cánh cửa kéo lê
    ev += [(2.86, modal(rng, secs(.8), [46, 71, 112, 164], [.4, .33, .25, .16], [1, .8, .5, .4]), .95, 0),
           (2.86, hit(rng, .5, *wood(rng, 190, 7, .2), .6, 400, 4500, 3), .8, 0),
           (3.0, hit(rng, .4, *wood(rng, 330, 6, .1), .5), .25, -.2)]
    return dsp.space(place(n, ev), 'store', -11)


@bed('HC-SFX-027', 'Kho rỗng vang', 'CQ', -42., 'nhà kho lớn đã cạn thóc', base=16., tags=('nền', 'phòng'))
def empty_store(rng, n):
    g = gust(rng, n, .2, .5)
    out = np.stack([dsp.bp(dsp.noise(rng, n, -5), 50, 500) for _ in 'LR'], 1) * g[:, None] * .16
    for f, a in ((92, .07), (147, .06), (233, .035)):       # cột không khí của gian kho
        out += np.stack([whistle(rng, n, np.full(n, f * k), 5) for k in (1, 1.004)], 1) * g[:, None] * a
    at = rng.uniform(.5, 2)
    while at < n / SR - 1.5:
        p = rng.uniform(-.9, .9)
        u = rng.random()
        if u < .4:
            x = creak(rng, rng.uniform(.3, .8), 14, 34, rng.uniform(300, 520)) * .3
        elif u < .75:                           # vài hạt thóc rơi
            x = np.zeros(secs(.6))
            for q in np.sort(rng.uniform(0, .5, rng.integers(2, 6))):
                dsp.add(x, hit(rng, .03, rng.uniform(1900, 5000, 3), .006) * rng.uniform(.08, .2), secs(q))
        else:
            x = hit(rng, .3, *wood(rng, rng.uniform(170, 260), 6, .1), .2, soft=2) * .25
        dsp.add(out, dsp.pan(x, p), secs(at))
        at += rng.uniform(1.6, 4.2)
    return dsp.space(out, 'store', -4)[:n]


@bed('HC-SFX-028', 'Gió thành cao', 'CQ', -35., 'mặt thành đất nện, chỗ trống', base=16., tags=('gió', 'nền'))
def wall_wind(rng, n):
    g = gust(rng, n, .22, .22)
    out = np.stack([dsp.bp(dsp.noise(rng, n, -4), 90, 1100) * (.8 + .2 * dsp.wander(rng, n, 1.5)) for _ in 'LR'], 1) * g[:, None]
    out += np.stack([dsp.bp(dsp.noise(rng, n, -2), 900, 4200) for _ in 'LR'], 1) * (np.clip(g - .3, 0, None) ** 1.5)[:, None] * .5
    for base, a, p in ((330, .30, -.4), (505, .16, .5)):    # khe lỗ châu mai huýt lên
        f = base * (1 + .22 * (g - g.mean()) + .03 * dsp.wander(rng, n, 1.4))
        out += dsp.pan(whistle(rng, n, f, 45) * np.clip(g - .3, 0, None) ** 1.6 * a, p)
    return out


@shot('HC-SFX-029', 'Quạ kêu xa', 'CQ', -31., 'quạ, nghe qua khoảng trống', tags=('chim',))
def crows(rng):
    n = secs(2.9)
    ev = []
    for t, d, f0, g in ((.02, .36, 560, 1.), (.62, .33, 545, .9), (1.55, .46, 520, .75)):
        k = secs(d)
        u = np.linspace(0, 1, k)
        f = f0 * (1 + .14 * np.sin(np.pi * u ** .7) - .16 * u) * (1 + .02 * dsp.wander(rng, k, 60))
        ph = 2 * np.pi * np.cumsum(f) / SR
        rough = 1 + .75 * np.sign(np.sin(ph / 2 + .4)) * .5 + .35 * dsp.wander(rng, k, 160)    # thanh quản rè
        src = np.tanh(2.4 * np.sin(ph) + 1.1 * np.sin(2 * ph + .5)) * rough + .35 * dsp.noise(rng, k)
        x = dsp.bp(src, 900, 1700) + .8 * dsp.bp(src, 1900, 3100) + .25 * dsp.bp(src, 3300, 5200)
        ev.append((t, x * np.interp(u, [0, .06, .7, 1], [0, 1, .8, 0]), g, -.4 + .15 * t))
    return far(place(n, ev), 3600, 'outdoor', -9)


@shot('HC-SFX-030', 'Trống canh xa', 'CQ', -28., 'trống da lớn trên vọng lâu', tags=('trống',))
def watch_drum(rng):
    n = secs(4.6)
    ev = []
    for t, g in ((.02, 1), (1.15, .92), (2.3, .95), (2.72, .5), (2.98, .6)):
        skin = 78 * np.array([1, 1.59, 2.14, 2.30, 2.65, 2.92, 3.5])
        x = modal(rng, secs(1.3), skin, [.75, .42, .3, .26, .2, .18, .12], [1, .75, .5, .4, .35, .25, .2], bend=.9)
        x[:secs(.05)] += burst(rng, secs(.05), .008, 300, 2600, .001) * .9
        ev.append((t + rng.normal(0, .012), x, g * rng.uniform(.95, 1.03), .2))
    return far(place(n, ev), 1500, 'hall', -7)


@bed('HC-SFX-031', 'Đám đông rì rầm ngoài trời', 'CQ', -36., 'trộn từ giọng tổng hợp của dự án, không rõ lời', base=20.,
     deps=('historical/assets/sfx/babble',), tags=('người', 'nền'))
def crowd_yard(rng, n):
    out = np.zeros((n, 2))
    pool = babble.load('murmur')
    for i in range(26):
        loud, away = rng.lognormal(-.4, .5), rng.uniform(.15, 1)
        y = chatter(rng, n, pool, rng.uniform(.2, 1.6))
        out += dsp.pan(dsp.lp(y, 900 + 2600 * away, 2) * loud * (.4 + .6 * away), rng.uniform(-1, 1))
    feet = crowd_walk(rng, 'earth', n / SR, 4, (1.8, 3.2), .9, .3)[:n]
    air = np.stack([dsp.bp(dsp.noise(rng, n, -4), 90, 900) for _ in 'LR'], 1)
    s = out.std()
    out += feet * .5 * s / (feet.std() + 1e-9) + air * .25 * s / air.std()
    return dsp.space(out, 'yard', -10)[:n]


@shot('HC-SFX-032', 'Cười đám đông nhỏ', 'ALL', -28., 'trộn từ giọng tổng hợp của dự án', deps=('historical/assets/sfx/babble',),
      tags=('người',))
def chuckle(rng):
    n = secs(2.9)
    ev = []
    pool = babble.load('laugh')
    order = rng.permutation(len(pool))
    for i, j in enumerate(order):
        x = pool[j]
        x = x[:secs(2.2)] * np.interp(np.arange(min(len(x), secs(2.2))) / SR, [0, 1.2, 2.2], [1, .8, 0])
        ev.append((.02 if i == 0 else rng.uniform(.08, .55), dsp.lp(x, rng.uniform(3000, 6500)), rng.uniform(.5, 1), rng.uniform(-.85, .85)))
    return dsp.space(place(n, ev), 'yard', -13)


@shot('HC-SFX-033', 'Bát sành', 'CQ', -28., CQ, tags=('đồ dùng',))
def bowl(rng):
    n = secs(1.35)

    def clay(f, t):
        return hit(rng, .8, f * np.array([1, 1.52, 2.31, 3.17, 4.4]), t * np.array([1, .8, .55, .35, .2]), [1, .8, .6, .35, .2], .6, 1500, 9000, .7)
    ev = [(.02, clay(860, .16), .8, -.1), (.02, modal(rng, secs(.2), [150, 230], [.07, .05]), .5, -.1),
          (.115, clay(872, .1), .22, -.1), (.17, clay(868, .08), .12, -.1),
          (.62, clay(1130, .34), .55, .2), (.625, clay(865, .22), .4, .1), (.74, clay(1135, .2), .14, .2)]
    return dsp.space(place(n, ev), 'room', -17)


@shot('HC-SFX-034', 'Dép cỏ lê bước', 'CQ', -31., 'dép bện cỏ, sân đất', tags=('bước chân', 'người'))
def straw_shoes(rng):
    return dsp.space(crowd_walk(rng, 'straw', 4.3, 6, (.72, 1.05), .85, .06), 'outdoor', -23)


@bed('HC-SFX-035', 'Lửa đuốc', 'ALL', -37., 'đuốc tẩm dầu', tags=('lửa', 'nền'))
def torch(rng, n):
    flap = np.clip(.5 + .55 * dsp.wander(rng, n, 9), 0, None) * (.7 + .3 * dsp.wander(rng, n, .8))
    roar = np.stack([dsp.bp(dsp.noise(rng, n, -4), 80, 900) for _ in 'LR'], 1) * (.35 + flap)[:, None]
    hiss = dsp.bp(dsp.noise(rng, n, 0), 2500, 9000) * (.4 + .6 * flap)
    pops = [hit(rng, .03, rng.uniform(1200, 6000, 4), rng.uniform(.003, .012, 4), None, 1.2, 1200, 10000, .5) for _ in range(10)]
    spit = shower(rng, n, 5, pops, 1.0, .3)
    s = roar.std()
    return roar + dsp.stereo(hiss) * .10 * s / hiss.std() + spit * .5 * s / spit.std()


@bed('HC-SFX-036', 'Cờ vải phần phật', 'ALL', -35., 'vải thô trên cột gỗ', tags=('vải', 'gió', 'nền'))
def cloth_flag(rng, n):
    g = gust(rng, n, .3, .15)
    rate = 3.2 + 6.5 * g
    ph = np.cumsum(rate * (1 + .35 * dsp.wander(rng, n, 4))) / SR
    beat = np.flatnonzero(np.diff(np.floor(ph)) > 0)
    out = np.stack([dsp.bp(dsp.noise(rng, n, -4), 90, 800) for _ in 'LR'], 1) * g[:, None] * .25
    for i in beat:
        k = secs(rng.uniform(.05, .13))
        x = dsp.bp(dsp.noise(rng, k, -3), 110, 1100 + 2600 * g[i]) * lobe(k, .15, 1.4)
        dsp.add(out, dsp.pan(x * g[i] ** 1.3 * rng.uniform(.5, 1.2), rng.uniform(-.25, .25)), i)
        if g[i] > .62 and rng.random() < .3:    # vải quất
            dsp.add(out, dsp.stereo(burst(rng, secs(.04), .006, 900, 7000) * .7 * g[i]), i)
    at = rng.uniform(1, 3)
    while at < n / SR - 1:
        dsp.add(out, dsp.pan(hit(rng, .4, *wood(rng, 240, 5, .13), .3) * .14, -.2), secs(at))      # dây gõ cột
        at += rng.uniform(1.8, 5)
    return out


@shot('HC-SFX-037', 'Bước trên đất', 'ALL', -30., 'đất nện khô', tags=('bước chân',))
def steps_earth(rng):
    return dsp.space(walk(rng, 'earth', np.arange(4) * .58 + .02, dur=2.4), 'outdoor', -27)


@shot('HC-SFX-038', 'Bước trên ván gỗ', 'ALL', -28., 'sàn ván', tags=('bước chân',))
def steps_wood(rng):
    return dsp.space(walk(rng, 'wood', np.arange(4) * .58 + .02, dur=2.5), 'hut', -15)


@shot('HC-SFX-039', 'Bước trên nền đá', 'ALL', -29., 'nền đá, gạch men', tags=('bước chân',))
def steps_stone(rng):
    return dsp.space(walk(rng, 'stone', np.arange(4) * .60 + .02, dur=2.5), 'station', -13)


@shot('HC-SFX-040', 'Vải áo sột soạt', 'ALL', -36., 'vải bông, vải len', tags=('vải',))
def rustle(rng):
    n = secs(1.25)
    x = np.stack([dsp.bp(dsp.noise(rng, n, -2), 350, 5200) for _ in 'LR'], 1)
    folds = [burst(rng, secs(.03), .006, 500, 4500, .002, -1) for _ in range(8)]
    spans = [(.02, .30, .6, .5), (.22, .62, 1, .4), (.66, .92, .45, .5), (.88, 1.2, .3, .4)]
    env = shaped(np.ones(n), spans) + 1e-6
    crisp = shower(rng, n, 190, folds, .8, .5, env)
    return shaped(x, spans) + crisp * .6 * x.std() / crisp.std()


@bed('HC-SFX-041', 'Chim sớm', 'ALL', -37., 'vườn làng lúc rạng đông', base=20., tags=('chim', 'nền'))
def dawn_birds(rng, n):
    out = np.stack([dsp.bp(dsp.noise(rng, n, -4), 120, 1500) for _ in 'LR'], 1) * .004
    for _ in range(6):                          # mỗi con một câu hót riêng, lặp có xê dịch
        base, p, loud = rng.uniform(2300, 4600), rng.uniform(-.95, .95), rng.lognormal(-1.1, .5)
        motif = [(rng.uniform(.04, .16), rng.uniform(-.25, .35), rng.uniform(-.3, .3), rng.uniform(.03, .12)) for _ in range(rng.integers(2, 6))]
        at = rng.uniform(0, 4)
        while at < n / SR - 2:
            q = at
            for d, a, b, gap in motif:
                k = secs(d * rng.uniform(.9, 1.1))
                u = np.linspace(0, 1, k)
                f = base * rng.uniform(.99, 1.01) * (1 + a + b * u + .05 * np.sin(2 * np.pi * 34 * d * u))
                x = np.sin(2 * np.pi * np.cumsum(f) / SR) * lobe(k, .35, 1.5)
                dsp.add(out, dsp.pan(x * loud * .10, p), secs(q))
                q += d + gap
            at = q + rng.uniform(1.2, 5.)
    return dsp.space(out, 'outdoor', -14)[:n]


@bed('HC-SFX-042', 'Nền ga ngầm', 'WW3', -38., 'ga tàu điện ngầm hư cấu dùng làm nơi trú', base=18., tags=('nền', 'phòng'))
def station_bed(rng, n):
    t = np.arange(n) / SR
    fan = sum(a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f, a in ((74, .5), (148.3, .26), (222, .20), (296.5, .12), (445, .06)))
    fan *= 1 + .12 * np.sin(2 * np.pi * .83 * t) + .06 * dsp.wander(rng, n, 1)
    air = np.stack([dsp.bp(dsp.noise(rng, n, -4), 110, 1700) for _ in 'LR'], 1) * (.8 + .2 * dsp.wander(rng, n, .4))[:, None]
    out = dsp.stereo(fan * .026) + air * .030
    at = rng.uniform(1, 3)
    while at < n / SR - 1.5:                    # ống thép co giãn, bước chân đâu đó
        if rng.random() < .6:
            x = hit(rng, .8, *metal(rng, rng.uniform(300, 700), 7, .5), .2, soft=1.5) * .22
        else:
            x = dsp.lp(dsp.mono(walk(rng, 'stone', np.arange(rng.integers(2, 5)) * .6)), 2200) * .32
        dsp.add(out, dsp.pan(x, rng.uniform(-.9, .9)), secs(at))
        at += rng.uniform(2.2, 6)
    return dsp.space(out, 'station', -5)[:n]
