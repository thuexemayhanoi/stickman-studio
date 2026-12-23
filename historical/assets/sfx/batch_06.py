"""Tiếng động 122–150: tay người làm việc. Viết, bếp, dệt, đục, xẻng, dấu, phấn, giếng, chợ cân. Tổng hợp hoàn toàn bằng mã."""
import numpy as np

from historical.assets.sfx.batch_04 import flame
from historical.audio import dsp
from historical.audio.foley import (bed, bubble, burst, grit, hit, lobe, metal, modal, paper_snaps, place, secs, shot, shower,
                                    whistle, wood)
from historical.audio.foley2 import SR, air, curve, drops, layers, loom, pour, rolling, rope, sprinkle, squeal, unit

HAND = 'thao tác tay với vật liệu thông thường; phỏng dựng'
CQ = 'vật liệu thời Chiến Quốc; phỏng dựng'
MED = 'vật liệu và nghề Trung cổ; phỏng dựng'


def rub(rng, d, lo, hi, slope=-2, a=.45, sharp=1.1, wob=.2):
    k = secs(d)
    return unit(dsp.bp(dsp.noise(rng, k, slope), lo, hi)) * lobe(k, a, sharp) * (1 + wob * dsp.wander(rng, k, 14))


@shot('HC-SFX-122', 'Bút lông trên thẻ gỗ', 'CQ', -35., CQ, tags=('viết', 'gỗ'))
def brush_slip(rng):
    ev, t = [], .02
    while t < 3.2:                              # nét ấn, nét lướt, nhấc bút; lông mềm nên không có tiếng cào
        d = rng.choice([.10, .16, .30, .42])
        ev.append((t, rub(rng, d, 500, 3400, -3, .3, 1.4, .35) * rng.uniform(.5, 1), 1, rng.uniform(-.08, .08)))
        ev.append((t, burst(rng, secs(.05), .008, 160, 1100, .003, -3) * .8, rng.uniform(.3, .8), 0))
        t += d + rng.uniform(.10, .28)
    ev += [(1.9, hit(rng, .1, rng.uniform(900, 1500) * np.array([1, 2.1, 3.3]), [.03, .018, .01], None, .4) * .35, 1, .3)]     # quản bút chạm nghiên
    return dsp.space(place(secs(3.6), ev), 'narrator', -19)


@shot('HC-SFX-123', 'Mài mực', 'MED', -33., 'thỏi mực mài trên nghiên đá; phỏng dựng', tags=('viết', 'đá'))
def ink_stone(rng):
    n = secs(4.2)
    ph = np.cumsum(np.full(n, 1.35) * (1 + .05 * dsp.wander(rng, n, 1))) / SR
    turn = .62 + .38 * np.sin(2 * np.pi * ph)
    stone = grit(rng, n, 5200, 900, 4800) * .55 + unit(dsp.bp(dsp.noise(rng, n, -3), 250, 1800)) * .6 + .20 * whistle(rng, n, 1050 + 140 * np.sin(2 * np.pi * ph), 260)
    pos = .22 * np.sin(2 * np.pi * ph + 1)
    x = stone * turn ** 1.5 * curve(n, (0, 0), (.05, 1), (.93, 1), (1, 0))
    return dsp.space(np.stack([x * np.cos((pos + 1) * np.pi / 4), x * np.sin((pos + 1) * np.pi / 4)], 1) + drops(rng, n, 5, 700, 1500, .2, .5) * .12, 'narrator', -18)


@shot('HC-SFX-124', 'Lật trang giấy', 'ALL', -31., HAND, tags=('giấy',))
def page_turn(rng):
    n = secs(.95)
    e = curve(n, (0, 0), (.12, .35), (.28, .15), (.58, 1), (.72, .5), (1, 0))
    x = dsp.mono(shower(rng, n, 1900, paper_snaps(rng, 14), .8, 0, e ** 1.3))
    flap = unit(dsp.bp(dsp.noise(rng, n, -3), 260, 2600)) * e ** 1.6 * (1 + .5 * dsp.wander(rng, n, 24))
    air_ = unit(dsp.bp(dsp.noise(rng, n, -1), 2200, 9000)) * e ** 2
    pos = np.linspace(-.35, .4, n)
    y = unit(x) * .7 + flap * .7 + air_ * .25
    out = np.stack([y * np.cos((pos + 1) * np.pi / 4), y * np.sin((pos + 1) * np.pi / 4)], 1)
    dsp.add(out, dsp.pan(burst(rng, secs(.12), .012, 130, 1500, .002, -3) * 2.2, .35), secs(.70))
    return dsp.space(out, 'narrator', -20)


@shot('HC-SFX-125', 'Mở cuộn giấy', 'MED', -32., 'cuộn giấy dó hoặc giấy gai có trục gỗ; phỏng dựng', tags=('giấy', 'gỗ'))
def unroll(rng):
    n = secs(3.0)
    e = curve(n, (0, 0), (.08, .5), (.40, 1), (.62, .55), (.85, .8), (1, 0))
    fibre = dsp.mono(shower(rng, n, 1100, paper_snaps(rng, 14), .9, 0, e))
    long_ = unit(dsp.bp(dsp.noise(rng, n, -2.5), 380, 3300)) * e * (1 + .35 * dsp.wander(rng, n, 9))
    ev = [(0, dsp.stereo(unit(fibre) * .7 + long_ * .8), 1, 0)]
    t = .15
    while t < 2.4:                              # trục gỗ lăn lóc cóc trên bàn
        ev.append((t, hit(rng, .12, *wood(rng, rng.uniform(380, 460), 5, .05), .3, 600, 4000, 1.4), rng.uniform(3., 7.), -.3 + .3 * t))
        t += rng.uniform(.14, .24)
    ev.append((2.55, hit(rng, .25, *wood(rng, 250, 6, .08), .4, 400, 3000, 2), 6., .4))
    return dsp.space(place(secs(3.0), ev), 'room', -19)


def clay(rng, f=950., t=.10):
    return hit(rng, .3, f * np.array([1, 1.83, 2.9, 4.2, 5.6]) * rng.uniform(.985, 1.015, 5), t * np.array([1, .7, .5, .35, .2]), [1, .7, .5, .3, .2], .5, 1500, 8000, .8)


@shot('HC-SFX-126', 'Đũa bát bữa cơm', 'CQ', -31., HAND, tags=('bữa ăn', 'sành', 'gỗ'))
def chopsticks(rng):
    stick = lambda: hit(rng, .1, rng.uniform(1300, 2100) * np.array([1, 2.4, 4.1]), [.022, .013, .008], [1, .6, .3], .6, 2000, 9000, .6)
    ev, t = [], 0.
    for _ in range(3):                          # và cơm: đũa gõ thành bát dồn nhỏ
        f, p = rng.uniform(820, 1180), rng.uniform(-.4, .4)
        for k in range(rng.integers(4, 8)):
            ev += [(t, clay(rng, f, .06), rng.uniform(.25, .6), p), (t, stick(), rng.uniform(.2, .5), p)]
            t += rng.uniform(.11, .17)
        t += rng.uniform(.18, .35)
        ev += [(t, stick(), .5, p + .1), (t + .05, stick(), .35, p + .1)]
        t += rng.uniform(.25, .45)
    ev += [(t, clay(rng, 760, .12), .9, .1), (t, hit(rng, .2, *wood(rng, 260, 5, .06), .2, soft=1), .7, .1)]
    return dsp.space(place(secs(t + .5), ev), 'room', -18)


@shot('HC-SFX-127', 'Thìa và bát sắt', 'WW2', -30., 'bát sắt tráng men, thìa nhôm; phỏng dựng', tags=('bữa ăn', 'kim loại'))
def tin_spoon(rng):
    f, d, a = metal(rng, 610, 9, .20)
    ev, t = [], 0.
    for k in range(5):
        ev.append((t, hit(rng, .4, f * rng.uniform(.99, 1.01), d, a, .7, 2000, 9000, .7), rng.uniform(.45, 1), rng.uniform(-.15, .15)))
        s = rng.uniform(.18, .32)               # vét quanh thành bát
        x = grit(rng, secs(s), 3200, 1500, 7000) * lobe(secs(s), .5, 1) * .035 + squeal(rng, s, [(0, f[1] * 1.5), (1, f[1] * 1.8)], 12, .5) * .03
        ev.append((t + .10, x, rng.uniform(.6, 1), rng.uniform(-.2, .2)))
        t += rng.uniform(.52, .85)
    return dsp.space(place(secs(t + .4), ev), 'hut', -17)


@bed('HC-SFX-128', 'Nồi sôi lục bục', 'ALL', -37., HAND, base=16., tags=('bếp', 'nước'))
def simmer(rng, n):
    e = np.clip(.8 + .3 * dsp.wander(rng, n, 1.5), .45, None)
    big = drops(rng, n, 13, 110, 330, .3, .7, e, .8)
    mid = drops(rng, n, 46, 300, 900, .4, .7, e, .6)
    lid = np.zeros((n, 2))
    f, d, a = metal(rng, 760, 6, .06)
    t = .5
    while t < n / SR - .3:                      # vung nảy từng tràng theo hơi
        for _ in range(rng.integers(3, 9)):
            dsp.add(lid, dsp.pan(hit(rng, .1, f, d, a, .3, 1200, 6000, 1) * rng.uniform(.2, 1), .15), secs(t))
            t += rng.uniform(.05, .11)
        t += rng.exponential(1.0) + .3
    steam = np.stack([dsp.bp(dsp.noise(rng, n, -2), 900, 6000) for _ in 'LR'], 1) * e[:, None]
    return layers(n, (dsp.space(big, 'hut', -18)[:n], 0), (mid, -4), (lid, -9), (steam, -17))


@shot('HC-SFX-129', 'Sáo diều trên gió', 'MED', -33., 'sáo diều tre của làng Việt; phỏng dựng, chỉ là tiếng ngân theo gió', tags=('gió', 'sáo diều', 'xa'))
def kite_flute(rng):
    n = secs(8.5)
    e = np.clip(.62 + .42 * dsp.wander(rng, n, .7), .05, None) * curve(n, (0, 0), (.14, 1), (.84, 1), (1, 0))
    out = np.zeros((n, 2))
    for f, g, p in ((174, 1, -.1), (233, .75, .05), (349, .4, .15)):          # ba ống, thổi mạnh thì cao thêm chút và ngân đục
        ff = f * (1 + .035 * (dsp.smooth(e, 90) - .6) + .003 * dsp.wander(rng, n, 7))
        ph = 2 * np.pi * np.cumsum(ff) / SR
        x = np.sin(ph) + .30 * np.sin(2 * ph) + .16 * np.sin(3 * ph) + .28 * whistle(rng, n, ff, 26)
        out += dsp.pan(x * np.clip(e - .1 * (1 - g), 0, None) ** 1.3, p) * g
    wind = np.stack([dsp.bp(dsp.noise(rng, n, -4), 150, 1400) for _ in 'LR'], 1) * e[:, None]
    return dsp.space(dsp.lp(out, 1500) + wind * .22, 'station', -9)


@shot('HC-SFX-130', 'Rót nước vào bát', 'ALL', -30., HAND, tags=('nước',))
def pour_bowl(rng):
    n = secs(2.9)
    e = curve(n, (0, 0), (.05, .8), (.12, 1), (.68, .85), (.76, .15), (.84, 0), (1, 0))
    f = curve(n, (0, 520), (.7, 1250), (1, 1300))                     # bát đầy dần, khoang ngắn lại
    fill = whistle(rng, n, f, 170) * e
    fizz = unit(dsp.bp(dsp.noise(rng, n, -2), 1200, 7500)) * e
    ev = [(0, dsp.stereo(fill * .55 + unit(dsp.mono(drops(rng, n, 380, 500, 2600, 0, .7, e + 1e-5))) * .8 + fizz * .20), 1, 0), (0, clay(rng, 900, .05) * .5, 1, 0)]
    ev += [(t, bubble(rng, f0, .05, .5), g, 0) for t, f0, g in ((2.12, 1180, 1.6), (2.36, 1320, 1.1), (2.66, 1250, .6))]
    return dsp.space(place(n, ev), 'room', -19)


@bed('HC-SFX-131', 'Bếp củi cháy', 'ALL', -38., HAND, base=20., tags=('lửa', 'bếp'))
def hearth(rng, n):
    sigh = sprinkle(rng, n, 5.5, lambda g: whistle(g, secs(.9), curve(secs(.9), (0, 900), (.4, 1500), (1, 1100)), 300) * lobe(secs(.9), .3, 1.6), .3, .4)      # nhựa củi xì hơi
    fall = sprinkle(rng, n, 11., lambda g: hit(g, .3, *wood(g, 240, 6, .06), .4, 300, 3000, 3) + .3 * np.pad(dsp.mono(pour(g, .28, [hit(g, .01, g.uniform(1500, 6000, 3), .003, None, .6) for _ in range(5)], 260)), (0, secs(.3) - secs(.28))), .3, .3)
    crack = shower(rng, n, 1.3, [hit(rng, .12, *wood(rng, rng.uniform(420, 900), 6, .035), 1., 700, 5000, 1.6) for _ in range(10)], .8, .4)         # thớ củi nứt, đục hơn tiếng than
    return layers(n, (dsp.space(flame(rng, n, 2.5, 1.2, 700), 'hut', -15)[:n], -3), (dsp.space(crack, 'hut', -15)[:n], 0), (sigh, -7), (dsp.space(fall, 'hut', -15)[:n], -3))


@shot('HC-SFX-132', 'Quẹt diêm', 'WW1', -30., HAND, tags=('lửa',))
def match(rng):
    n = secs(2.2)
    k = secs(.17)
    ev = [(0, grit(rng, k, 3800, 1500, 9000) * lobe(k, .7, .8), .8, -.05)]
    m = secs(1.9)
    e = curve(m, (0, 0), (.03, 1), (.10, .8), (.28, .22), (.6, .10), (1, 0))
    flare = unit(dsp.bp(dsp.noise(rng, m, -1.5), 700, 9500)) * e * (1 + .4 * dsp.wander(rng, m, 26)) + .7 * unit(dsp.bp(dsp.noise(rng, m, -4), 110, 900)) * e
    ev.append((.15, flare, 1.1, .05))
    ev += [(.25 + rng.exponential(.35), hit(rng, .03, rng.uniform(1800, 7000, 4), .004, None, 1.1), rng.uniform(.2, .6), .05) for _ in range(6)]
    return dsp.space(place(n, ev), 'room', -20)


@shot('HC-SFX-133', 'Chổi quét sân', 'MED', -32., 'chổi tre trên sân đất và đá; phỏng dựng', tags=('quét',))
def broom(rng):
    ev, t = [], 0.
    for i in range(6):
        d = rng.uniform(.46, .60)
        k = secs(d)
        twig = grit(rng, k, 2600, 1400, 9000) * lobe(k, .35, 1.1) * .8 + unit(dsp.bp(dsp.noise(rng, k, -2), 700, 5200)) * lobe(k, .45, 1.2) * .7
        x = np.stack([twig * np.linspace(1, .35, k), twig * np.linspace(.35, 1, k)], 1)
        ev.append((t, x if i % 2 == 0 else x[:, ::-1], rng.uniform(.75, 1), 0))
        ev.append((t + d * .7, dsp.mono(pour(rng, .3, [hit(rng, .015, rng.uniform(1200, 5200, 4), .004, None, .5) for _ in range(6)], 160)), .5, .5 if i % 2 == 0 else -.5))    # lá khô, sỏi vụn văng theo
        t += d + rng.uniform(.12, .22)
    return dsp.space(place(secs(t + .3), ev), 'yard', -18)


@bed('HC-SFX-134', 'Khung cửi dệt đều', 'MED', -33., MED, base=15.6, tags=('dệt', 'gỗ'))
def weaving(rng, n):
    out, t = np.zeros((n, 2)), .25 + .05
    while t < n / SR - .2:                      # 13 nhịp mỗi 15,6 s nên nối vòng vẫn đúng nhịp
        dsp.add(out, loom(rng, rng.uniform(.88, 1.05)), secs(t + rng.normal(0, .006)))
        t += 1.2
    return layers(n, (dsp.space(out, 'hut', -14)[:n], 0), (air(rng, n, -4, 80, 400), -24))


@shot('HC-SFX-135', 'Kim xuyên vải, kéo chỉ', 'ALL', -36., HAND, tags=('khâu', 'vải'))
def needle(rng):
    ev, t = [], 0.
    for _ in range(3):
        ev.append((t, burst(rng, secs(.06), .006, 700, 5200, .001, -2) + .4 * modal(rng, secs(.06), [260, 430], [.03, .02]), .9, -.05))       # mũi kim bục qua
        d = rng.uniform(.55, .8)
        k = secs(d)
        thread = unit(dsp.bp(dsp.noise(rng, k, -1), 1700, 7500)) * lobe(k, .7, 1.1) * .30 + whistle(rng, k, curve(k, (0, 1500), (1, 3100)), 420) * lobe(k, .75, 1.4) * .16
        cloth = rub(rng, d, 250, 1500, -4, .6) * .16
        ev.append((t + .12, thread + cloth, 1, .1))
        ev.append((t + .12 + d, modal(rng, secs(.1), [190, 340], [.04, .025], [1, .5]) * .3, 1, .1))
        t += d + rng.uniform(.38, .55)
    return dsp.space(place(secs(t + .2), ev), 'narrator', -20)


@shot('HC-SFX-136', 'Kéo cắt vải', 'WW2', -31., HAND, tags=('kim loại', 'vải'))
def scissors(rng):
    f, d, a = metal(rng, 2900, 7, .06)
    ev, t = [], 0.
    for i in range(5):
        k = secs(rng.uniform(.24, .32))
        blade = grit(rng, k, curve(k, (0, 1), (1, 1)).mean() * 1900, 2200, 9500) * lobe(k, .6, .9) * .10
        cloth = rub(rng, k / SR, 450, 3600, -3, .6, 1.) * .10
        ev += [(t, blade + cloth, 1, .05 * i), (t + k / SR - .01, hit(rng, .15, f * rng.uniform(.99, 1.01), d, a, .8, 2500, 11000, .6), .95, .05 * i)]
        t += k / SR + rng.uniform(.10, .16)
        ev.append((t - .06, hit(rng, .1, f * .82, d * .6, a, .4), .45, .05 * i))
    return dsp.space(place(secs(t + .3), ev), 'room', -20)


@shot('HC-SFX-137', 'Đục đồng gõ đều', 'CQ', -31., 'khắc chữ trên đồng bằng đục và vồ gỗ; phỏng dựng', tags=('kim loại', 'khắc'))
def chisel(rng):
    f, d, a = metal(rng, 940, 8, .55)
    ev, t = [], 0.
    for i in range(11):
        x = .55 * hit(rng, .8, f * rng.uniform(.998, 1.002), d, a, .2, 2500, 9000, .5) + .8 * hit(rng, .8, *metal(rng, 2700, 5, .05), 1., 2500, 10000, .6) + .6 * hit(rng, .8, *wood(rng, 380, 5, .05), .3)
        ev.append((t, x, rng.uniform(.65, 1) * (1.1 if i % 4 == 0 else .85), -.05))
        if rng.random() < .5:                   # dăm đồng rơi
            ev.append((t + rng.uniform(.08, .2), hit(rng, .1, rng.uniform(3500, 8000, 3), .02, None, .3), .05, rng.uniform(-.3, .3)))
        t += rng.uniform(.33, .37) if i % 4 != 3 else .62
    return dsp.space(place(secs(t + .8), ev), 'store', -17)


@shot('HC-SFX-138', 'Búa đóng đinh gỗ', 'ALL', -28., HAND, tags=('gỗ', 'kim loại'))
def nails(rng):
    ev, t = [], 0.
    for i, g in enumerate((.35, .45, .8, .9, 1., .95)):               # đinh ngập dần, tiếng cao dần rồi đục hẳn
        up = 1 + .09 * i
        x = hit(rng, .3, *wood(rng, 225 * up, 7, .09), .5, 500, 5000, 1.5) + .45 * hit(rng, .3, np.array([1850, 3300, 5200]) * up, [.05, .03, .015], [1, .6, .3], .4)
        if i == 5:
            x = hit(rng, .3, *wood(rng, 170, 7, .13), .4, 300, 3000, 2) * 1.1
        ev.append((t, x, g, .1))
        t += (.24, .40, .44, .43, .45, .5)[i]
    return dsp.space(place(secs(t + .5), ev), 'yard', -17)


@shot('HC-SFX-139', 'Xẻng xúc đất', 'WW1', -30., HAND, tags=('đất',))
def spade(rng):
    ev = []
    f, d, a = metal(rng, 1350, 6, .10)
    for t in (0, 2.0):
        k = secs(.34)
        cut = grit(rng, k, 1700, 600, 5200) * lobe(k, .3, 1.1) * .5 + unit(dsp.bp(dsp.noise(rng, k, -4), 90, 900)) * lobe(k, .35, 1.2) * .8
        ev += [(t, cut, 1, -.15), (t + .02, hit(rng, .2, f * rng.uniform(.97, 1.03), d, a, .3), .60, -.15), (t + .30, burst(rng, secs(.2), .03, 60, 500, .004, -3), 1.1, -.15)]
        clod = [burst(rng, secs(.06), rng.uniform(.006, .014), 90, 1700, .002, -3) for _ in range(9)]
        ev += [(t + .92, dsp.mono(pour(rng, .7, clod, 95)), 1.5, .45), (t + .95, dsp.mono(pour(rng, .8, [hit(rng, .012, rng.uniform(900, 5000, 4), .003, None, .5) for _ in range(6)], 420)) * .5, 1, .5)]
    return dsp.space(place(secs(3.9), ev), 'outdoor', -22)


@shot('HC-SFX-140', 'Bay trát vữa', 'MED', -31., 'vữa bùn rơm trên gạch mộc; phỏng dựng', tags=('vữa', 'gạch'))
def trowel(rng):
    f, d, a = metal(rng, 1750, 6, .09)
    ev = [(0, burst(rng, secs(.3), .035, 110, 1500, .006, -4) * 1.6 + dsp.mono(drops(rng, secs(.3), 60, 220, 700, 0, .6, lobe(secs(.3), .2))) * .5, 1, -.2)]
    for t, s in ((.42, .50), (1.05, .58), (1.72, .40)):
        k = secs(s)
        wet = unit(dsp.bp(dsp.noise(rng, k, -3), 300, 3200)) * lobe(k, .45, 1) * .6 + grit(rng, k, 1500, 1300, 6500) * lobe(k, .5, 1) * .32
        ev += [(t, wet + .10 * whistle(rng, k, curve(k, (0, f[0]), (1, f[0] * 1.12)), 90) * lobe(k, .5, 1.5), 1, -.2 + .15 * t)]
    ev += [(t, hit(rng, .3, f * rng.uniform(.98, 1.02), d, a, .5, 1800, 8000, .8) + .7 * hit(rng, .3, np.array([820, 1530, 2700]), [.05, .03, .02], None, .3), g, .15) for t, g in ((2.35, .8), (2.58, 1.), (2.80, .7))]
    return dsp.space(place(secs(3.2), ev), 'yard', -18)


@bed('HC-SFX-141', 'Bấc đèn xèo, nến lụp bụp', 'ALL', -41., HAND, base=18., tags=('đèn', 'nến', 'đêm'))
def wick(rng, n):
    def gutter(g):                              # ngọn nến chao: lụp bụp trầm
        k = secs(g.uniform(.5, 1.1))
        r = curve(k, (0, 9), (.5, 15), (1, 7)) * (1 + .3 * dsp.wander(g, k, 8))
        pulse = np.clip(np.sin(2 * np.pi * np.cumsum(r) / SR), 0, 1) ** 2
        return unit(dsp.bp(dsp.noise(g, k, -4), 70, 700)) * pulse * lobe(k, .4)
    fry = lambda g: grit(g, secs(.8), 500, 2200, 8500) * lobe(secs(.8), .25, 1.6)
    spit = shower(rng, n, 1.5, [hit(rng, .03, rng.uniform(2500, 8000, 4), rng.uniform(.002, .006, 4), None, 1.1, 2500, 11000, .4) for _ in range(9)], .9, .3)
    hiss = dsp.stereo(dsp.bp(dsp.noise(rng, n, -1), 2500, 8000)) * np.clip(.6 + .4 * dsp.wander(rng, n, 2), .1, None)[:, None]
    return layers(n, (sprinkle(rng, n, 2.6, gutter, .1, .4), 0), (sprinkle(rng, n, 5.2, fry, .1, .4), -3), (spit, -3), (hiss, -15))


@shot('HC-SFX-142', 'Máy chữ', 'WW2', -28., 'máy chữ cơ văn phòng; phỏng dựng', tags=('máy', 'văn phòng'))
def typewriter(rng):
    f, d, a = metal(rng, 1250, 7, .05)

    def key(g):
        x = hit(rng, .2, f * rng.uniform(.96, 1.04), d, a, 1., 1800, 9000, 1.) + .7 * hit(rng, .2, *wood(rng, 300, 5, .05), .4) + .5 * modal(rng, secs(.2), [140, 235], [.05, .03])
        return x * g
    ev, t = [], 0.
    for word in (4, 6, 3, 5):
        for _ in range(word):
            ev += [(t - .035 if t > .04 else t, hit(rng, .05, rng.uniform(900, 1500, 3), .01, None, .3), .18, rng.uniform(-.2, .2)), (t, key(rng.uniform(.7, 1)), 1, rng.uniform(-.12, .12))]
            t += rng.uniform(.105, .18)
        ev.append((t, hit(rng, .15, *wood(rng, 210, 5, .05), .3), .6, 0))
        t += rng.uniform(.18, .30)
    ev.append((t, hit(rng, 1.3, np.array([2093, 5630, 8800]), [1.1, .5, .25], [1, .35, .15], .1), .42, .25))      # chuông hết dòng
    k = secs(.5)                                # đẩy bàn trượt: cóc nhảy ràn rạt
    ev += [(t + .35 + i * .5 / 26, hit(rng, .03, rng.uniform(1700, 3400, 4), .006, None, .7), .35, .3 - .025 * i) for i in range(26)]
    ev += [(t + .35, unit(dsp.bp(dsp.noise(rng, k, -2), 500, 4500)) * lobe(k, .5, .7) * .06, 1, 0), (t + .88, key(1.2), 1, -.3)]
    return dsp.space(place(secs(t + 1.5), ev), 'office', -16)


@bed('HC-SFX-143', 'Dấu nện liên tục', 'WW2', -34., 'bàn giấy đóng dấu hàng loạt; phỏng dựng', base=15., tags=('dấu', 'văn phòng'))
def stamps(rng, n):
    ev = []
    for period, pan, g, base, off in ((1.25, -.25, 1, 190, .3), (1.5, .75, .28, 240, .7), (1.875, -.85, .20, 170, 1.1)):         # chia hết 15 s, nối vòng không lệch nhịp
        t = off
        while t < n / SR - .1:
            u = t + rng.normal(0, .012)
            thump = hit(rng, .3, *wood(rng, base, 6, .09), .4, 400, 3500, 2, 1.) + .7 * burst(rng, secs(.3), .012, 70, 520, .001, -3)
            pad = hit(rng, .15, *wood(rng, base * 1.7, 5, .04), .2, 300, 2500, 2, 1.5) * .35
            paper = rub(rng, .18, 1200, 6500) * .035
            ev += [(u, thump, g, pan), (u + .42, pad, g, pan + .12), (u + .66, np.pad(paper, (0, 10)), g, pan - .1)]
            t += period
    return layers(n, (dsp.space(place(n, ev), 'office', -14)[:n], 0), (air(rng, n, -4, 70, 420), -20))


@shot('HC-SFX-144', 'Phấn viết bảng', 'WW3', -30., HAND, tags=('viết', 'bảng'))
def chalk(rng):
    ev, t = [], .0
    while t < 3.0:
        d = rng.uniform(.10, .36)
        k = secs(d)
        tap = hit(rng, .12, *wood(rng, rng.uniform(430, 520), 6, .045), .7, 900, 6000, 1.)
        drag = grit(rng, k, 2300, 1500, 7000) * lobe(k, .35, .8) * .14 + .05 * unit(dsp.bp(dsp.noise(rng, k, -3), 350, 1800)) * lobe(k, .4)
        ev += [(t, tap, rng.uniform(.5, 1), -.2 + .13 * t), (t + .01, drag, rng.uniform(.6, 1), -.2 + .13 * t)]
        t += d + rng.uniform(.06, .16)
    ev += [(3.25, tap, 1.1, .2), (3.43, tap, .9, .2)]                   # gõ hai chấm
    return dsp.space(place(secs(3.8), ev), 'office', -16)


@shot('HC-SFX-145', 'Bút chì và cục tẩy', 'WW3', -34., HAND, tags=('viết', 'giấy'))
def pencil(rng):
    ev, t = [], .0
    while t < 2.0:
        d = rng.uniform(.06, .20)
        k = secs(d)
        ev.append((t, (grit(rng, k, 4200, 1300, 6000) * .5 + unit(dsp.bp(dsp.noise(rng, k, -3), 300, 1700)) * .35) * lobe(k, .4, .8), rng.uniform(.5, 1), rng.uniform(-.08, .08)))
        t += d + rng.uniform(.03, .12)
    for i in range(9):                          # tẩy: cao su miết qua lại, giấy rung theo
        k = secs(.13)
        x = unit(dsp.bp(dsp.noise(rng, k, -4), 180, 1300)) * lobe(k, .5, .8) + .35 * squeal(rng, .13, [(0, 330), (1, 410 if i % 2 else 280)], 4, .6)
        ev.append((2.4 + .15 * i, x, .9, .06 * (-1) ** i))
    ev.append((3.95, rub(rng, .22, 900, 6000, -1), .35, .2))              # phủi vụn
    return dsp.space(place(secs(4.3), ev), 'narrator', -19)


@shot('HC-SFX-146', 'Gầu nước và ròng rọc', 'CQ', -29., 'giếng có trục gỗ và gầu; phỏng dựng', tags=('nước', 'gỗ', 'dây'))
def well(rng):
    ev = [(0, rope(rng, 1.5, 22, 60, 260), .5, 0)]
    ev += [(.05 + .37 * i, squeal(rng, .24, [(0, 480), (.5, 620 + 30 * (i % 2)), (1, 440)], 7, .4), .42, .05) for i in range(4)]
    k = secs(.9)
    e = curve(k, (0, 0), (.04, 1), (.25, .4), (1, 0))
    plunge = unit(dsp.bp(dsp.noise(rng, k, -3), 160, 2600)) * e + .9 * unit(dsp.mono(drops(rng, k, 240, 170, 900, 0, .7, e + 1e-4, .7))) * e ** .3
    ev += [(1.65, dsp.space(plunge, 'station', -6), .55, 0)]
    ev += [(2.7 + .45 * i, squeal(rng, .30, [(0, 420), (.5, 540), (1, 390)], 7, .5), .5, .05) for i in range(3)]
    ev += [(2.7, rope(rng, 1.5, 18, 40, 220), .7, 0)]
    ev += [(t, dsp.space(bubble(rng, rng.uniform(700, 1500), .05, .5), 'station', -4), rng.uniform(.2, .6), 0) for t in np.cumsum(rng.exponential(.16, 14)) + 2.6 if t < 4.8]
    ev += [(4.35, hit(rng, .3, *wood(rng, 230, 6, .10), .3, 300, 3000, 3), .9, .1)]
    return dsp.space(place(secs(5.0), ev), 'yard', -20)


@shot('HC-SFX-147', 'Nước đổ vào chậu', 'ALL', -28., HAND, tags=('nước',))
def basin(rng):
    n = secs(2.8)
    e = curve(n, (0, 0), (.05, 1), (.42, .9), (.52, .25), (.8, .06), (1, 0))
    body = whistle(rng, n, curve(n, (0, 210), (.45, 380), (1, 400)), 90) * e
    x = unit(dsp.bp(dsp.noise(rng, n, -2.5), 350, 6500)) * e * .55 + unit(dsp.mono(drops(rng, n, 520, 190, 1500, 0, .8, e + 1e-4, .6))) * .9 + body * .7
    slosh = np.zeros(n)
    for t in (1.55, 2.05):
        k = secs(.45)
        dsp.add(slosh, unit(dsp.mono(drops(rng, k, 130, 260, 900, 0, .7, lobe(k, .4)))) * lobe(k, .4) * .35, secs(t))
    return dsp.space(dsp.stereo(x + slosh) + .25 * drops(rng, n, 60, 700, 2600, .7, .8, e), 'yard', -18)


@shot('HC-SFX-148', 'Đồng tiền rơi và xoay', 'ALL', -29., HAND, tags=('kim loại',))
def coin(rng):
    f, d, a = np.array([2870, 4630, 6900, 9400]), np.array([.55, .38, .22, .12]), [1, .8, .5, .3]
    ev, t, gap = [], 0., .34
    for g in (1, .7, .5, .36):                  # nảy bốn lần rồi xoay trên cạnh
        ev.append((t, hit(rng, .7, f * rng.uniform(.995, 1.005), d, a, .5, 3000, 12000, .4) + .5 * hit(rng, .7, *wood(rng, 420, 5, .04), .3), g, -.2))
        t += gap
        gap *= .62
    n = secs(2.9)
    r = 7 * (1 - np.linspace(0, 1, n) * .985) ** -.55                     # xoay nhanh dần khi nằm xuống
    at = np.flatnonzero(np.diff(np.floor(np.cumsum(r) / SR)) > 0)
    spin = np.zeros(n + secs(.3))
    for j, i in enumerate(at):
        dsp.add(spin, hit(rng, .10, f * (1 + .02 * np.sin(j)), d * .15, a, .3, 3000, 10000, .3) * (1 - .55 * i / n) * rng.uniform(.8, 1) * .38, int(i))
    e = np.ones(len(spin))
    e[secs(2.86):] = 0
    ev += [(t, spin * dsp.smooth(e, 4), 1, -.1), (t + 2.88, hit(rng, .2, f, d * .1, a, .4) * .25, 1, -.1)]
    return dsp.space(place(secs(t + 3.3), ev), 'room', -18)


@shot('HC-SFX-149', 'Đậu rơi và lăn trên ván', 'MED', -30., HAND, tags=('hạt', 'gỗ'))
def beans(rng):
    n = secs(3.4)
    bean = [hit(rng, .07, *wood(rng, rng.uniform(620, 1100), 5, .028), .6, 1200, 7000, .8) for _ in range(12)]
    out = np.zeros((n, 2))
    dsp.add(out, pour(rng, .9, bean, 95, curve(secs(.9), (0, .3), (.2, 1), (1, 0))) * 1.0, 0)
    for _ in range(9):                          # mỗi hạt nảy rồi lăn đi một hướng
        t, p, f = rng.uniform(.1, .8), rng.uniform(-.6, .6), rng.uniform(650, 1050)
        x = rolling(rng, rng.uniform(.9, 2.2), f, .035, .11, rng.uniform(.12, .42))
        q = np.linspace(p, np.clip(p * 1.8, -.95, .95), len(x))
        dsp.add(out, np.stack([x * np.cos((q + 1) * np.pi / 4), x * np.sin((q + 1) * np.pi / 4)], 1) * 1.4, secs(t))
    return dsp.space(out, 'room', -17)


@shot('HC-SFX-150', 'Cân đòn', 'WW1', -31., 'cân đĩa có quả cân; phỏng dựng', tags=('kim loại', 'chợ'))
def balance(rng):
    fp, dp, ap = metal(rng, 980, 8, .5)
    fw, dw, aw = metal(rng, 2100, 6, .16)
    ev = [(0, hit(rng, .8, fp, dp, ap, .3) * .5 + hit(rng, .8, fw, dw, aw, .6), 1, .35), (.42, hit(rng, .8, fw * 1.25, dw, aw, .6) * .8 + hit(rng, .8, fp, dp, ap, .2) * .3, .8, .35),
          (.80, hit(rng, .8, fw * 1.5, dw, aw, .5) * .6 + hit(rng, .8, fp, dp, ap, .2) * .2, .7, .35)]
    for i, t in enumerate((1.15, 1.75, 2.30, 2.80)):                     # đòn đảo chậm rồi đứng
        ev.append((t, squeal(rng, .34, [(0, 860), (.5, 1060 - 40 * i), (1, 820)], 9, .4), .17 * .78 ** i, 0))
        ev.append((t + .1, hit(rng, .2, rng.uniform(2400, 4200, 4), .03, None, .3), .10 * .8 ** i, (-1) ** i * .4))
    ev.append((3.3, hit(rng, .5, fp * .93, dp, ap, .4) * .5, .5, -.35))
    return dsp.space(place(secs(4.0), ev), 'room', -18)
