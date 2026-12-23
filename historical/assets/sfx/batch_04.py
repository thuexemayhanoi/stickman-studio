"""Tiếng động 064–092: âm cảnh riêng của từng phim Chiến Quốc, Trung cổ, Thế chiến I và II. Tổng hợp hoàn toàn bằng mã.

Mã ghép nhiều tiếng xếp theo thứ tự trong tên; trong cue sheet, `seed: 900001`, `900002`... lấy riêng từng phần.
Biến cố chỉ là chấn động nghe rất xa. Không có tiếng vũ khí nào.
"""
import numpy as np
from scipy import signal

from historical.audio import babble, dsp
from historical.audio.foley import (bed, burst, chatter, creak, far, grit, gust, hit, lobe, metal, modal, paper_snaps,
                                    place, secs, shaped, shot, shower, step, walk, whistle, wood)
from historical.audio.foley2 import (air, bell, breath, bubble, chain, croak, curve, drops, drum, layers, loom, lap, meow, motor, paddle,
                                     pick, plane, pluck, pour, quack, rain, rolling, rope, sprinkle, squeal, sung, surf, unit, voice)

SR = dsp.SR
BABBLE = ('historical/assets/sfx/babble',)
CQ = 'vật liệu thời Chiến Quốc; âm sắc phỏng dựng'
MED = 'vật liệu và nhạc cụ Trung cổ phỏng dựng'
WW1 = 'vật dụng thời Thế chiến I phỏng dựng'
WW2 = 'vật dụng thời Thế chiến II phỏng dựng'


def reeds(rng, n, e, f=(500, 1700), rate=26):
    """Cọng khô va nhau theo gió."""
    bank = [hit(rng, .09, rng.uniform(*f) * np.array([1, 2.3, 3.7, 5.2]), [.03, .02, .012, .008], [1, .6, .4, .25], .5, 1500, 8000, .8) for _ in range(12)]
    return shower(rng, n, rate, bank, .8, .8, np.clip(e - .45, 0, None) ** 1.6 * 3)


def flame(rng, n, snaps=7., roar=.5, lo=1200):
    """Lửa gỗ: phập phù trầm và nổ tí tách."""
    e = .55 + .45 * np.clip(.5 + .5 * dsp.wander(rng, n, 3.5), 0, 1.6)
    body = np.stack([dsp.bp(dsp.noise(rng, n, -4), 60, 650) for _ in 'LR'], 1) * e[:, None]
    bank = [hit(rng, .05, rng.uniform(lo, 7500, 4), rng.uniform(.002, .012, 4), None, 1.2, 1800, 11000, .5) for _ in range(16)]
    return unit(body) * roar + shower(rng, n, snaps, bank, 1.1, .5) * 5 + unit(shower(rng, n, 90, bank[:6], .5, .6)) * .10


@shot('HC-SFX-064', 'Chuông đồng hai âm, 12 cao độ', 'CQ', -26., 'chuông đồng miệng dẹt có hai âm như loại khai quật ở Tùy Châu; cao độ và âm sắc phỏng dựng', tags=('chuông', 'nhạc khí'))
def two_tone_bell(rng):
    f = 207.65 * 2 ** (pick(rng, 12) / 12)

    def strike(ratio, third):
        n = secs(3.2)
        r, d, a = np.array([1, 1.51, 2.02, 2.63, 3.44, 4.6]) * ratio, np.array([2.0, 1.1, .85, .55, .35, .22]) * (300 / f) ** .35, [1, .42, .5, .28, .2, .12]
        x = modal(rng, n, f * r, d, a) + .5 * modal(rng, n, f * r * 1.0022, d, a) + .16 * modal(rng, n, [f * third], [1.5], [1])
        x += .10 * modal(rng, n, [f * .5], [1.1], [1])
        return hit(rng, .06, *wood(rng, 330, 5, .03), .5, 400, 3000, 2) * .22, x / np.max(np.abs(x))
    ev = []
    for t, r, o, p in ((.0, 1., 1.19, -.12), (2.15, 1.19, 1., .14)):     # gõ giữa miệng, rồi gõ mép: cao hơn một quãng ba thứ
        k, x = strike(r, o)
        ev += [(t, k, 1, p), (t, x, 1 if t == 0 else .9, p)]
    return dsp.space(place(secs(5.6), ev), 'hall', -17)


@bed('HC-SFX-065', 'Đầm nước, vịt trời, gió qua sen khô', 'CQ', -36., 'cảnh âm đầm lầy Vân Mộng cuối thu; phỏng dựng', base=22., tags=('nước', 'chim', 'gió'))
def marsh(rng, n):
    e = gust(rng, n, .28, .35)
    wind = np.stack([dsp.bp(dsp.noise(rng, n, -4), 120, 1500) for _ in 'LR'], 1) * e[:, None]

    def duck(g):
        k = g.integers(2, 6)
        f = g.uniform(195, 270)
        return dsp.mono(place(secs(.26 * k + .3), [(.26 * i + g.uniform(0, .04), quack(g, f * (1 - .02 * i)), .55 + .45 * (i == 0), 0) for i in range(k)]))
    ducks = far(sprinkle(rng, n, 7.5, duck, .85, .5), 2600, 'outdoor', -15)[:n]
    return layers(n, (wind, -6), (lap(rng, n, .55, 320, 1500), -3), (reeds(rng, n, e, (600, 1500), 18), -5), (ducks, -1))


@bed('HC-SFX-066', 'Công trường đào đất nghìn người, nghe xa và gần', 'CQ', -31., 'công trường thủy lợi nhân lực; phỏng dựng', base=24., tags=('đám đông', 'đất'), deps=BABBLE)
def earthwork(rng, n):
    pool = babble.load('murmur')
    crowd = sum(dsp.pan(dsp.lp(chatter(rng, n, pool, 1.1), 1500), p) for p in np.linspace(-.9, .9, 9))

    def dig(g):                                 # xẻng gỗ bịt sắt xắn đất, rồi hất
        k = secs(1.0)
        x = np.zeros(k)
        dsp.add(x, burst(g, secs(.2), .03, 90, 1100, .004, -3) * 1.2 + grit(g, secs(.2), 1600, 500, 4200) * lobe(secs(.2), .25) * .10, 0)
        dsp.add(x, pour(g, .45, [burst(g, secs(.04), .008, 120, 1500, .001, -3) for _ in range(6)], 170).mean(1) * .5, secs(.42))
        return x
    ev = []
    for _ in range(46):                         # nghìn nhát cuốc xa, mỗi tốp một nhịp
        p, t, pan, g = rng.uniform(1.5, 2.3), rng.uniform(0, 2), rng.uniform(-.95, .95), rng.uniform(.3, 1)
        x = burst(rng, secs(.14), .02, 70, 700, .003, -3) + .3 * hit(rng, .14, *wood(rng, rng.uniform(260, 600), 5, .05), .3)
        while t < n / SR:
            ev.append((t, x, g * rng.uniform(.6, 1.1), pan))
            t += p * rng.uniform(.93, 1.07)
    return layers(n, (dsp.space(crowd, 'outdoor', -12)[:n], -3), (far(place(n, ev), 1500)[:n], -3), (sprinkle(rng, n, 2.6, dig, .5, .25), 0), (air(rng, n), -14))


@shot('HC-SFX-067', 'Trống thăng đường và tiếng thẻ đặt xuống', 'CQ', -24., 'trống công đường và thẻ tre; phỏng dựng', tags=('trống', 'tre'))
def court_drum(rng):
    def roll():
        t, g, ev = 0., .55, []
        for k in range(9):                      # nhịp thưa rồi dồn, dừng ở một tiếng tròn
            ev.append((t, drum(rng, 84, 1.3), min(1, g), rng.uniform(-.05, .05)))
            t, g = t + (.62 * .80 ** k if k < 7 else .5), g * 1.07
        return dsp.space(place(secs(t + 1.6), ev), 'hall', -13)

    def put():
        slip = lambda: hit(rng, .12, rng.uniform(800, 1500) * np.array([1, 2.05, 2.9, 4.3]), [.045, .028, .02, .012], [1, .7, .5, .4], .6, 2000, 9000, .6)
        ev = [(0, hit(rng, .3, *wood(rng, 240, 6, .10), .5, 400, 4500, 1.5), 1, 0), *[(rng.uniform(0, .09), slip(), rng.uniform(.25, .6), rng.uniform(-.2, .2)) for _ in range(6)]]
        return dsp.space(place(secs(.7), ev), 'hall', -15)
    return chain(rng, (0, 0, roll), (4.6, -5, put))


@shot('HC-SFX-068', 'Trống chiều mười hồi và mưa trên mái cổng', 'CQ', -27., 'trống báo giờ đóng cổng, mái ngói âm dương; phỏng dựng', tags=('trống', 'mưa'))
def dusk_drum(rng):
    n = secs(21)
    wet = rain(rng, n, 'tile') * curve(n, (0, 0), (.10, 1), (.86, 1), (1, 0))[:, None]
    gutter = drops(rng, n, 26, 500, 1800, .5, .6) * curve(n, (0, 0), (.12, 1), (.86, 1), (1, 0))[:, None]
    ev = [(1.4 + 1.72 * k + rng.normal(0, .03), drum(rng, 66, 2.0, .6), .8 + .02 * k, -.25) for k in range(10)]
    return dsp.space(dsp.lp(place(n, ev), 2200) + unit(wet) * .055 + unit(gutter) * .03, 'yard', -17)


@shot('HC-SFX-069', 'Tiếng đá trườn, đá nứt và tường đổ xa', 'MED', -25., 'thành đá xây lắp khối; biến cố chỉ nghe từ rất xa, phỏng dựng', tags=('đá', 'xa'))
def stone_wall(rng):
    def slide():
        n = secs(2.7)
        r = np.interp(np.linspace(0, 1, n), [0, .25, .7, 1], [16, 34, 27, 9]) * (1 + .22 * dsp.wander(rng, n, 9))
        tr = np.zeros(n)
        at = np.flatnonzero(np.diff(np.floor(np.cumsum(r) / SR)) > 0)
        tr[at] = rng.lognormal(0, .4, len(at))
        ir = modal(rng, secs(.12), [96, 163, 271, 480, 890], [.09, .07, .05, .03, .015], [1, .9, .8, .45, .25])
        x = unit(signal.fftconvolve(tr, ir)[:n]) + .5 * unit(dsp.bp(dsp.noise(rng, n, -4), 70, 700)) + .16 * unit(grit(rng, n, 1500, 900, 5000))
        return dsp.space(x * lobe(n, .4, .7), 'yard')

    def crack():
        x = hit(rng, .3, rng.uniform(.95, 1.05) * np.array([540, 1130, 1870, 2900]), [.05, .035, .02, .012], [1, .8, .5, .3], .9, 500, 6500, 2, .6)
        ev = [(0, x, 1, -.1), (.05, x, .35, .1), (.16, x, .2, .2), *[(rng.uniform(.25, .9), hit(rng, .1, rng.uniform(700, 2600, 3), .02), rng.uniform(.05, .15), rng.uniform(-.3, .4)) for _ in range(7)]]
        return dsp.space(place(secs(1.1), ev), 'yard')

    def fall():                                 # nghe từ cách vài dặm: trầm, tròn, kéo dài, không bật
        n = secs(4.2)
        e = curve(n, (0, 0), (.10, .9), (.3, 1), (.6, .45), (1, 0))
        x = shower(rng, n, 34, [modal(rng, secs(.4), rng.uniform(.8, 1.3) * np.array([44, 71, 108]), [.32, .24, .15], [1, .8, .5]) for _ in range(8)], .8, .5, e)
        return far(unit(x) + .6 * dsp.stereo(unit(dsp.bp(dsp.noise(rng, n, -5), 35, 220)) * e), 420, 'outdoor', -9)
    return chain(rng, (0, -5, slide), (2.9, -6, crack), (4.3, 0, fall))


@bed('HC-SFX-070', 'Thành phố trống, gió qua khung cửi, mèo kêu', 'MED', -38., 'phố thợ bỏ trống; phỏng dựng', base=24., tags=('gió', 'mèo', 'gỗ'))
def empty_city(rng, n):
    e = gust(rng, n, .3, .15)
    wind = np.stack([dsp.bp(dsp.noise(rng, n, -4), 150, 1000) for _ in 'LR'], 1) * e[:, None]
    strings = sum(dsp.pan(whistle(rng, n, f * (1 + .012 * dsp.wander(rng, n, .7)), 9) * np.clip(e - .35, 0, None) ** 1.5, p) for f, p in ((330, -.4), (497, .1), (741, .45)))
    wood_ = dsp.space(sprinkle(rng, n, 5.5, lambda g: creak(g, g.uniform(.5, .9), 22, 48, g.uniform(300, 420)) * .8, .6, .4), 'yard', -14)[:n]
    cat = far(sprinkle(rng, n, 11., lambda g: meow(g, g.uniform(470, 560), g.uniform(.7, 1.0)), .8, .15), 3200, 'yard', -8)[:n]
    return layers(n, (wind, -4), (strings, -10), (wood_, -7), (cat, -3))


@bed('HC-SFX-071', 'Hơi thở nhiều người trong tối, đếm được', 'MED', -40., 'năm người nín lặng trong phòng gỗ; phỏng dựng', base=24., tags=('người', 'thở'))
def five_breaths(rng, n):
    who = ((-.8, 1250, 0, .9), (.45, 1050, .05, 1.), (-.35, 1650, .10, .75), (.85, 1850, 0, .7), (.05, 2300, 0, .6))
    ev, t = [], .3
    while t < n / SR:                           # lần lượt năm người, mỗi người một chỗ và một khoang mũi, nghe kỹ thì đếm được
        for i, (pan, body, nose, g) in enumerate(who):
            at = t + 1.18 * i + rng.normal(0, .07)
            ev += [(max(0, at - 1.25), breath(rng, .75, True, body, nose), g * .22, pan), (max(0, at), breath(rng, rng.uniform(.8, .95), False, body * .8, nose), g, pan)]
        t += 6.1
    return dsp.space(place(n, ev) + air(rng, n, -4, 60, 300) * .05, 'hut', -12)[:n]


@shot('HC-SFX-072', 'Tì bà, sáu ngón gảy và tiếng lụa ướt', 'MED', -26., 'biwa dây tơ gảy phím to; tiếng gảy rời, không phải giai điệu có sẵn; phỏng dựng', tags=('nhạc khí', 'vải'))
def biwa(rng):
    def rake():
        ev = []
        for i, (t, f) in enumerate(zip((0, .085, .165, .24, .31, .375), (110, 146.8, 164.8, 220, 164.8, 220))):
            x = pluck(rng, f, 1.9, .09, .95, .9, .02)
            ev += [(t, x, .6 + .07 * i, rng.uniform(-.1, .1)), (t, hit(rng, .15, *wood(rng, 390, 6, .05), .7, 900, 6000, 1.2), .30, 0)]
        ev.append((1.5, pluck(rng, 110, 2.4, .10, .9, 1.1, .05), 1, 0))
        ev.append((1.5, hit(rng, .2, *wood(rng, 330, 6, .07), .8, 700, 5000, 1.6), .45, 0))
        return dsp.space(place(secs(4.2), ev), 'room', -16)

    def silk():                                 # lụa sũng nước: vắt, nhỏ giọt
        n = secs(2.0)
        cloth = unit(dsp.bp(dsp.noise(rng, n, -3), 260, 2600)) * .5 + unit(grit(rng, n, 420, 700, 3800)) * .35
        x = shaped(cloth, [(0, .7, 1, .4), (.55, 1.25, .7, .5)])
        ev = [(t, bubble(rng, rng.uniform(850, 1900), rng.uniform(.03, .05), .5), rng.uniform(.5, 1.2), rng.uniform(-.2, .2)) for t in np.cumsum(rng.exponential(.10, 14)) + .5 if t < 1.9]
        return dsp.space(dsp.stereo(x) + place(n, ev), 'room', -17)
    return chain(rng, (0, 0, rake), (3.9, -7, silk))


@shot('HC-SFX-073', 'Giấy cũ, sách rơi, ngọn lửa xa', 'MED', -27., 'giấy vải lanh, bìa da; đám cháy chỉ nghe từ xa; phỏng dựng', tags=('giấy', 'lửa', 'xa'))
def old_books(rng):
    def pages():
        n, ev = secs(2.3), []
        for t in (.05, .95, 1.55):
            k = secs(.55)
            x = shower(rng, k, 900, paper_snaps(rng), .8, .3, lobe(k, .45, 1.4)).mean(1)
            ev.append((t, unit(x) + .7 * unit(dsp.bp(dsp.noise(rng, k, -3), 300, 2400)) * lobe(k, .5, 1.6), rng.uniform(.7, 1), rng.uniform(-.2, .2)))
        return dsp.space(place(n, ev), 'store', -20)

    def drop():
        ev = [(0, burst(rng, secs(.3), .035, 60, 900, .002, -3), 1.5, 0), (0, modal(rng, secs(.4), [71, 118, 190], [.18, .12, .08], [1, .8, .5]), .8, 0),
              (.0, hit(rng, .2, *wood(rng, 210, 5, .07), .5, 500, 3500, 2), .4, 0), (.10, unit(dsp.bp(dsp.noise(rng, secs(.35), -2), 400, 4200)) * lobe(secs(.35), .2, 1.6), .10, .1)]
        return dsp.space(place(secs(.7), ev), 'store', -16)

    def fire():
        n = secs(4.6)
        return far(flame(rng, n, 9, .8, 600) * lobe(n, .45, .8)[:, None], 1500, 'yard', -10)
    return chain(rng, (0, -5, pages), (2.45, 0, drop), (3.2, -7, fire))


@bed('HC-SFX-074', 'Cát hát, dây da kẽo kẹt, sa mạc im', 'MED', -40., 'cồn cát tự ngân khi trượt là hiện tượng có thật; âm sắc phỏng dựng', base=26., tags=('cát', 'da', 'im lặng'))
def singing_sand(rng, n):
    e = np.clip(.45 + .75 * dsp.wander(rng, n, .16), 0, None) ** 1.7
    hum = sum(dsp.pan(whistle(rng, n, f * (1 + .02 * dsp.wander(rng, n, .4)), w) * a, p) for f, w, a, p in ((92, 5, 1, -.2), (184, 9, .5, .2), (276, 14, .25, .4))) * (.25 + e)[:, None]
    grain = np.stack([dsp.bp(dsp.noise(rng, n, -1), 2200, 9000) for _ in 'LR'], 1) * (.25 + .75 * gust(rng, n, .5, .1))[:, None]
    leather = sprinkle(rng, n, 4.2, lambda g: creak(g, g.uniform(.35, .7), 30, 66, g.uniform(520, 700)), .3, .3)
    return layers(n, (hum, -2), (grain, -9), (leather, -4), (air(rng, n, -4, 60, 260), -14))


@bed('HC-SFX-075', 'Gió qua vách hang và giấy cuộn cọ nhau', 'MED', -37., 'hang đá sa mạc, giấy cuộn; phỏng dựng', base=22., tags=('gió', 'giấy'))
def cave_wind(rng, n):
    e = gust(rng, n, .22, .2)
    tone = sum(dsp.pan(whistle(rng, n, f * (1 + .05 * dsp.wander(rng, n, .5)) * (.94 + .12 * e), w) * a, p) for f, w, a, p in ((118, 16, 1, 0), (204, 26, .6, -.5), (395, 60, .3, .5))) * e[:, None] ** 1.3

    def roll(g):
        k = secs(g.uniform(.7, 1.3))
        x = shower(g, k, 520, paper_snaps(g), .7, .2, lobe(k, .5, 1.2)).mean(1)
        return unit(x) * .7 + unit(dsp.bp(dsp.noise(g, k, -3), 350, 3200)) * lobe(k, .5, 1.1) * (1 + .4 * dsp.wander(g, k, 11))
    return layers(n, (dsp.space(tone, 'hall', -10)[:n], 0), (np.stack([dsp.bp(dsp.noise(rng, n, -4), 200, 1300) for _ in 'LR'], 1) * e[:, None], -8), (dsp.space(sprinkle(rng, n, 4.4, roll, .4, .3), 'hut', -14)[:n], -7))


@shot('HC-SFX-076', 'Que xương trên vỏ cây, khung cửi, băng nứt', 'MED', -28., 'thư vỏ bạch dương Novgorod viết bằng que xương; phỏng dựng', tags=('viết', 'gỗ', 'băng'))
def birch_letter(rng):
    def scratch():
        n, ev, t = secs(2.6), [], .02
        while t < 2.2:
            d = rng.uniform(.08, .22)
            k = secs(d)
            x = grit(rng, k, 900, 700, 3600) * lobe(k, .5, .8) + .5 * creak(rng, d, 170, 260, 760)
            ev.append((t, x, rng.uniform(.5, 1), rng.uniform(-.1, .1)))
            t += d + rng.uniform(.05, .22)
        return dsp.space(place(n, ev), 'narrator', -19)

    def weave():
        return dsp.space(np.concatenate([loom(rng), loom(rng, .9)]), 'hut', -14)

    def ice():                                  # vết nứt chạy dưới mặt băng: vút xuống, ngân kim, vọng xa
        n = secs(2.2)
        out = np.zeros((n, 2))
        for t, f, g, p in ((0, 2400, 1, -.6), (.10, 1700, .6, .1), (.62, 2900, .4, .6)):
            k = secs(.5)
            u = np.arange(k) / SR
            x = np.sin(2 * np.pi * np.cumsum(230 + f * np.exp(-u / .035)) / SR) * np.exp(-u / .09) + .5 * burst(rng, k, .02, 300, 3500)
            dsp.add(out, dsp.pan(x * g, p), secs(t))
        return far(out, 3800, 'station', -7)
    return chain(rng, (0, -6, scratch), (2.7, 0, weave), (5.6, -5, ice))


@bed('HC-SFX-077', 'Mõ gỗ lách cách từ xa, chuông nhà nguyện', 'MED', -37., 'mõ gỗ người bệnh phong lắc báo trước và chuông nhỏ làng Anh; phỏng dựng', base=26., tags=('gỗ', 'chuông', 'xa'))
def clapper(rng, n):
    def shake(g):
        f, ev, t = g.uniform(620, 760), [], 0.
        for _ in range(g.integers(5, 9)):
            ev.append((t, hit(g, .14, *wood(g, f * g.uniform(.97, 1.03), 6, .07), .7, 900, 6000, 1), g.uniform(.6, 1), 0))
            t += g.uniform(.13, .19)
        return dsp.mono(place(secs(t + .3), ev))
    chapel = place(n, [(2.2 + 2.4 * k, bell(rng, 587, 2.6, 'tay'), .9, .45) for k in range(3)] + [(15 + 2.4 * k, bell(rng, 587, 2.6, 'tay'), .6, .45) for k in range(2)])
    grass = np.stack([dsp.bp(dsp.noise(rng, n, -3), 300, 3200) for _ in 'LR'], 1) * gust(rng, n, .3, .3)[:, None]
    return layers(n, (far(sprinkle(rng, n, 6.5, shake, .5, .25), 2600, 'yard', -10)[:n], 0), (far(chapel, 2200, 'yard', -10)[:n], -4), (grass, -10))


@shot('HC-SFX-078', 'Mõ làng, tiếng bào gỗ, trống đình', 'WW1', -26., 'mõ tre, bào tay, trống đình làng Bắc Bộ; phỏng dựng', tags=('mõ', 'gỗ', 'trống'))
def village(rng):
    def mo():
        ev, t = [], 0.
        for k in range(7):
            f, d, a = np.array([315, 640, 1010, 1690]) * rng.uniform(.99, 1.01), np.array([.11, .07, .04, .025]), [1, .55, .3, .2]
            ev.append((t, hit(rng, .3, f, d, a, .5, 500, 4000, 1.4), .75 + .06 * k, 0))
            t += (.42, .42, .42, .26, .20, .16, .14)[k]
        return far(place(secs(t + .5), ev), 4200, 'yard', -10)

    def shave():
        return dsp.space(place(secs(3.1), [(0, plane(rng, 1.15), .9, -.1), (1.55, plane(rng, 1.3), 1, .05)]), 'hut', -15)
    return chain(rng, (0, -2, mo), (2.7, -5, shave), (5.9, 0, lambda: far(place(secs(4.6), [(0, drum(rng, 61, 2.3), 1, 0), (1.25, drum(rng, 61, 2.3), .9, 0), (1.95, drum(rng, 61, 2.4), 1, 0)]), 1500, 'yard', -9)))


@bed('HC-SFX-079', 'Giày đinh trên băng, quai da kẽo kẹt, gió khe núi', 'WW1', -32., 'đường núi Alps Carnia mùa đông, gùi da; phỏng dựng', base=20., tags=('bước', 'băng', 'gió'))
def alpine(rng, n):
    def nail(g):
        x = np.zeros(secs(.4))
        for t, a in ((0, 1), (g.uniform(.06, .09), .7)):
            dsp.add(x, hit(g, .1, g.uniform(1900, 3600) * np.array([1, 1.6, 2.4]), [.018, .012, .008], [1, .7, .5], 1., 2000, 11000, .7) * a * .5, secs(t))
            dsp.add(x, shower(g, secs(.12), 900, [hit(g, .02, g.uniform(1500, 6500, 4), .004) for _ in range(5)], .7, 0, lobe(secs(.12), .2)).mean(1) * a * .5, secs(t))
            dsp.add(x, burst(g, secs(.1), .013, 70, 420, .002, -3) * a, secs(t))
        return x
    ev, t, k = [], .2, 0
    while t < n / SR - .5:
        ev += [(t, nail(rng), rng.uniform(.8, 1.1), .15 * (-1) ** k), (t + .22, creak(rng, .30, 38, 72, rng.uniform(560, 660)) * rng.uniform(.10, .22), 1, .2)]
        t, k = t + rng.uniform(.80, .92), k + 1
    e = gust(rng, n, .3, .25)
    gorge = sum(dsp.pan(whistle(rng, n, f * (.85 + .35 * e), w) * a, p) for f, w, a, p in ((410, 90, 1, -.5), (660, 130, .6, .4), (980, 200, .3, 0))) * e[:, None] ** 1.5
    return layers(n, (dsp.space(place(n, ev), 'yard', -20)[:n], 0), (gorge + np.stack([dsp.bp(dsp.noise(rng, n, -4), 120, 1800) for _ in 'LR'], 1) * e[:, None], -6))


@bed('HC-SFX-080', 'Búa nhỏ gõ đồng, quạ, gió qua cành lê', 'WW1', -35., 'xưởng đồng nhỏ ở hậu tuyến Flanders, vườn lê; phỏng dựng', base=24., tags=('kim loại', 'chim', 'gió'))
def brass_garden(rng, n):
    f, d, a = metal(rng, 1240, 7, .28)

    def tap(g):                                 # một lượt gõ: bốn đến bảy nhát đều, một nhát nghỉ
        ev, t = [], 0.
        for i in range(g.integers(4, 8)):
            ev.append((t, hit(g, .4, f * g.uniform(.995, 1.005), d, a, .6, 2500, 10000, .6), g.uniform(.6, 1), 0))
            t += g.uniform(.30, .36)
        return dsp.mono(place(secs(t + .4), ev))

    def crow(g):
        k = secs(.30)
        one = lambda: voice(g, curve(k, (0, 520), (.3, 610), (1, 430)), [(0, (900, 1650, 2700, 3900)), (1, (760, 1350, 2500, 3700))], lobe(k, .25, .7), 1., .5, .7, .06)
        m = g.integers(2, 4)
        return dsp.mono(place(secs(.48 * m + .2), [(.48 * i, one(), 1 - .15 * i, 0) for i in range(m)]))
    e = gust(rng, n, .32, .25)
    twigs = shower(rng, n, 14, [hit(rng, .06, *wood(rng, rng.uniform(700, 1700), 5, .03), .4) for _ in range(10)], .7, .8, np.clip(e - .5, 0, None) ** 1.5 * 3)
    wind = np.stack([dsp.bp(dsp.noise(rng, n, -3.5), 160, 1900) for _ in 'LR'], 1) * e[:, None]
    return layers(n, (dsp.space(sprinkle(rng, n, 4.8, tap, .15, .2), 'yard', -16)[:n], 0), (far(sprinkle(rng, n, 9, crow, .9, .3), 2300, 'outdoor', -12)[:n], -7), (wind, -7), (twigs, -12))


@shot('HC-SFX-081', 'Guốc gỗ dậm tuyết, chuông cửa tiệm, tiếng gỗ gãy sau tường', 'WW1', -26., 'phố Đức mùa đông thiếu than; phỏng dựng', tags=('bước', 'tuyết', 'chuông', 'gỗ'))
def turnip_winter(rng):
    def stamp():
        ev = []
        for i, t in enumerate((0, .42, .86, 1.24)):
            ev += [(t, step(rng, 'snow', 1.2), 1, .12 * (-1) ** i), (t, hit(rng, .2, *wood(rng, rng.uniform(330, 400), 5, .06), .3, 400, 2500, 2, 1.5), .16, .12 * (-1) ** i)]
        return dsp.space(place(secs(1.9), ev), 'yard', -20)

    def shop():                                 # chuông lò xo trên cửa: ba tiếng rung nhỏ dần
        ev = [(t, bell(rng, 1870, 1.1, 'cua', .5), g, .15 * (-1) ** i) for i, (t, g) in enumerate(((0, 1), (.13, .75), (.29, .55), (.47, .36), (.68, .2)))]
        return dsp.space(place(secs(2.2), ev), 'room', -13)

    def plank():                                # cách một bức tường: chỉ còn tiếng nứt đục
        ev = [(0, creak(rng, .5, 45, 130, 300), .5, .3), (.44, hit(rng, .3, *wood(rng, 230, 7, .10), .9, 300, 3500, 5), 1, .3), (.50, hit(rng, .25, *wood(rng, 410, 6, .06), .8, 400, 3500, 4), .5, .3),
              (.82, hit(rng, .3, *wood(rng, 190, 6, .10), .4), .35, .3)]
        return dsp.space(dsp.lp(place(secs(1.4), ev), 900), 'room', -8)
    return chain(rng, (0, 0, stamp), (2.1, -3, shop), (4.4, -4, plank))


@bed('HC-SFX-082', 'Sóng vỗ rạn, mái chèo nhỏ giọt, giọng hát vang qua nước', 'WW1', -35., 'đầm phá Samoa; câu hát không lời, giai điệu mới; phỏng dựng', base=28., tags=('biển', 'chèo', 'hát'))
def lagoon(rng, n):
    reef = dsp.lp(surf(rng, n, 9.5, .6), 1500)
    oar = place(n, [(t, paddle(rng, rng.uniform(1.0, 1.2)), rng.uniform(.7, 1), .3 * (-1) ** i) for i, t in enumerate(np.arange(.6, n / SR - 1.5, 2.9))])
    song = np.zeros((n, 2))
    for t0 in (4.0, 17.5):
        if t0 + 7 < n / SR:
            line = [(0, 1.1, 60), (1.1, .7, 62), (1.8, 1.5, 65), (3.4, .8, 64), (4.2, 1.9, 60)]
            for shift, p, g, s in ((0, -.3, 1, .95), (-5, .3, .6, 1.12)):
                dsp.add(song, dsp.pan(sung(rng, [(a + (.12 if shift else 0), b, m + shift) for a, b, m in line], 'aoeao', s), p) * g, secs(t0))
    return layers(n, (reef, 0), (oar, -4), (far(song, 1700, 'station', -9)[:n], -5))


@shot('HC-SFX-083', 'Tiếng bào dài, vồ gỗ, guốc gỗ, dây đàn lên', 'WW1', -26., 'xưởng đàn tự chế trong trại tù binh Bando; phỏng dựng', tags=('gỗ', 'bước', 'nhạc khí'))
def luthier(rng):
    def shave():
        return dsp.space(plane(rng, 2.1, 1.15), 'hut', -16)

    def mallet():
        return dsp.space(place(secs(1.5), [(t, hit(rng, .3, *wood(rng, 285, 7, .09), .4, 300, 3200, 3, .8), g, .05) for t, g in ((0, .8), (.38, 1), (.76, .9))]), 'hut', -15)

    def clogs():
        return dsp.space(walk(rng, 'clog', [0, .44, .90, 1.33], [-.5, -.3, 0, .3], dur=2.), 'hut', -16)

    def tune():                                 # vặn chốt: dây lên dần tới nốt rồi đứng lại, chốt gỗ kêu két
        out = np.zeros((secs(4.6), 2))
        for t, f, s in ((0, 262, .0), (1.05, 277, .0), (2.1, 293.7, .0)):
            x = pluck(rng, f * .985, 2.0, .18, .85)
            r = np.interp(np.arange(len(x)) / SR, [0, .35, .8], [1, 1.0, 1.03])       # siết khi dây còn ngân
            x = np.interp(np.cumsum(r) - 1, np.arange(len(x)), x)
            dsp.add(out, dsp.pan(x * .8, -.05), secs(t))
            dsp.add(out, dsp.pan(creak(rng, .28, 70, 130, 640) * .10, .15), secs(t + .42))
        return dsp.space(out, 'hut', -15)
    return chain(rng, (0, -4, shave), (2.5, 0, mallet), (4.1, -3, clogs), (6.1, -2, tune))


@bed('HC-SFX-084', 'Tiếng kim, rè, nổ lách tách, hơi thở sát loa', 'WW1', -36., 'máy ghi đĩa sáp thời đó; phỏng dựng', base=16., tags=('máy hát', 'thở'))
def wax_disc(rng, n):
    t = np.arange(n) / SR
    turn = 78 / 60 * (1 + .002 * dsp.wander(rng, n, .3))
    ph = np.cumsum(turn) / SR
    hiss = dsp.bp(dsp.noise(rng, n, -2), 500, 3800) * (1 + .28 * np.sin(2 * np.pi * ph) + .12 * np.sin(4 * np.pi * ph + 1))
    tick = [hit(rng, .02, rng.uniform(900, 4200, 4), rng.uniform(.0015, .006, 4), None, 1, 800, 5200, .4) for _ in range(12)]
    pops = shower(rng, n, 11, tick, 1.0, .05)
    for k in range(int(ph[-1]) + 1):            # vết xước quay lại đúng mỗi vòng
        i = np.searchsorted(ph, k + .37)
        if i < n:
            dsp.add(pops, dsp.stereo(tick[3]) * 2.2, int(i))
    rumble = unit(dsp.bp(dsp.noise(rng, n, -4), 30, 120))
    near = np.zeros((n, 2))
    for a in np.arange(1.2, n / SR - 2, 4.3):
        for x, dt in ((breath(rng, 1.2, True, 1500), 0), (breath(rng, 1.5, False, 1100), 1.6)):
            dsp.add(near, dsp.stereo(x), secs(a + dt))
    horn = dsp.bp(near, 420, 2600, 3)
    return layers(n, (dsp.stereo(hiss), -6), (pops, 0), (dsp.stereo(rumble), -14), (horn + .3 * dsp.stereo(whistle(rng, n, 900 + 0 * t, 40)) * np.abs(dsp.mono(horn))[:, None], 0))


@shot('HC-SFX-085', 'Gạo đổ vào nồi, mái dầm, đòn gánh nhún', 'WW2', -26., 'ghe chèo và bếp Nam Bộ; phỏng dựng', tags=('gạo', 'nước', 'tre'))
def rice_boat(rng):
    def rice():
        f, d, a = metal(rng, 720, 7, .10)
        grain = [hit(rng, .05, f * rng.uniform(.97, 1.03), d * .5, a, .9, 2500, 12000, .3) for _ in range(12)]
        k = secs(1.9)
        first = pour(rng, 1.9, grain, 900, curve(k, (0, 0), (.08, 1), (.4, .35), (1, 0)))
        soft = pour(rng, 1.9, [hit(rng, .012, rng.uniform(2200, 9000, 4), .003, None, .8, 2500, 12000, .3) for _ in range(10)], 5200, curve(k, (0, 0), (.15, .8), (.75, 1), (1, 0)))
        return dsp.space(unit(first) * .7 + unit(soft), 'hut', -18)

    def dip():
        return dsp.space(place(secs(3.9), [(0, paddle(rng, 1.1), .9, -.2), (1.85, paddle(rng, 1.2), 1, -.15)]), 'outdoor', -24)

    def pole():                                 # tre dẻo oằn theo bước chân, quai mây rên
        ev = []
        for i, t in enumerate(np.arange(0, 2.6, .52)):
            ev += [(t, creak(rng, .34, 24, 58, 410), .8, 0), (t + .05, creak(rng, .25, 60, 95, 980), .25, .3 * (-1) ** i), (t, step(rng, 'earth', .8), .35, 0)]
        return dsp.space(place(secs(3.1), ev), 'outdoor', -24)
    return chain(rng, (0, -2, rice), (2.0, -1, dip), (5.8, -2, pole))


@bed('HC-SFX-086', 'Bùn rút chân, ếch, gió mistral', 'WW2', -34., 'ruộng lúa Camargue mùa gió; phỏng dựng', base=22., tags=('bùn', 'ếch', 'gió'))
def camargue(rng, n):
    e = gust(rng, n, .55, .35)
    wind = np.stack([dsp.bp(dsp.noise(rng, n, -4), 90, 2100) for _ in 'LR'], 1) * e[:, None] ** 1.4
    moan = whistle(rng, n, 300 * (.8 + .5 * e), 60) * np.clip(e - .4, 0, None) ** 1.5
    frogs = []
    for f, p, rate in ((640, -.8, 34), (760, .5, 41), (560, .9, 30), (850, -.3, 46)):
        t = rng.uniform(0, 3)
        while t < n / SR:
            for i in range(rng.integers(3, 7)):
                frogs.append((t, croak(rng, f, rate, rng.uniform(.18, .26)), rng.uniform(.5, 1), p))
                t += rng.uniform(.36, .46)
            t += rng.uniform(2.5, 6)

    def pull(g):
        k = secs(.34)
        x = np.zeros(secs(1.0))
        dsp.add(x, step(g, 'mud'), 0)
        dsp.add(x, whistle(g, k, curve(k, (0, 190), (.6, 420), (1, 880)), 130) * lobe(k, .8, 1.8) * .5 + dsp.mono(drops(g, k, 260, 280, 1200, 0, .7, lobe(k, .6))) * .5, secs(.42))
        return x
    return layers(n, (dsp.stereo(moan) * .5 + wind, -1), (far(place(n, frogs), 2900, 'outdoor', -16)[:n], -7), (sprinkle(rng, n, 2.4, pull, .3, .2), 0))


@shot('HC-SFX-087', 'Bước chân vang phòng lớn, băng rơi từ trần, máy đếm nhịp phát thanh', 'WW2', -26., 'bảo tàng không sưởi mùa đông và máy đếm nhịp trên đài; phỏng dựng', tags=('bước', 'băng', 'máy'))
def great_hall(rng):
    def steps():
        return dsp.space(walk(rng, 'stone', [0, .66, 1.31, 1.98], [-.5, -.2, .1, .4], [.7, .85, 1, .9], 2.6), 'station', -5)

    def ice():
        n = secs(1.5)
        ev = [(0, hit(rng, .4, rng.uniform(2100, 2500) * np.array([1, 1.53, 2.31, 3.4]), [.10, .07, .05, .03], [1, .7, .5, .3], .8, 1500, 9000, 1), 1, .2)]
        ev += [(rng.exponential(.16) + .02, hit(rng, .15, rng.uniform(2400, 6500, 3), rng.uniform(.02, .05, 3), None, .4), rng.uniform(.08, .4), rng.uniform(-.2, .6)) for _ in range(16)]
        return dsp.space(place(n, ev), 'station', -7)

    def beat():                                 # nhịp gõ đều qua loa trống
        one = hit(rng, .12, *wood(rng, 880, 5, .035), .7, 900, 4000, 1.2)
        return dsp.space(dsp.stereo(np.tanh(dsp.bp(dsp.mono(place(secs(3.9), [(k * .5, one, 1 if k % 2 == 0 else .8, 0) for k in range(7)])), 380, 3100, 2) * 1.4)), 'station', -12)
    return chain(rng, (0, 0, steps), (3.1, -3, ice), (5.2, -5, beat))


@bed('HC-SFX-088', 'Tay miết giấy, còi ca, sấm xa', 'WW2', -36., 'xưởng dán giấy của nữ sinh Nhật cuối chiến tranh; phỏng dựng', base=26., tags=('giấy', 'còi', 'sấm', 'xa'))
def paper_hall(rng, n):
    ev = []
    for _ in range(9):                          # chín đôi tay, mỗi đôi một nhịp miết
        p, t, pan, g = rng.uniform(1.3, 2.0), rng.uniform(0, 1.5), rng.uniform(-.9, .9), rng.uniform(.25, 1)
        while t < n / SR:
            k = secs(rng.uniform(.45, .7))
            x = unit(dsp.bp(dsp.noise(rng, k, -2), 700, 5200)) * lobe(k, .4, 1.1) * (1 + .25 * dsp.wander(rng, k, 14))
            ev.append((t, x, g * rng.uniform(.7, 1), pan))
            t += p * rng.uniform(.92, 1.1)
    m = secs(3.4)
    whis = sum(whistle(rng, m, curve(m, (0, f * .82), (.10, f), (.85, f), (1, f * .8)), 10) for f in (392, 523)) * curve(m, (0, 0), (.06, 1), (.85, .9), (1, 0))
    k = secs(6)
    roll = sum(dsp.pan(unit(dsp.bp(dsp.noise(rng, k, -5), 30, 190)) * curve(k, (0, 0), (a, .5), (a + .08, 1), (a + .3, .4), (1, 0)), p) for a, p in ((.08, -.5), (.27, .1), (.42, .6)))
    storm = np.zeros((n, 2))
    for t, g in ((3., 1), (16.5, .7)):
        dsp.add(storm, roll * g, secs(t))
    call = np.zeros((n, 2))
    dsp.add(call, dsp.pan(whis, .4), secs(10.5))
    return layers(n, (dsp.space(place(n, ev), 'factory', -13)[:n], 0), (far(storm, 300, 'outdoor', -10)[:n], 0), (far(call, 1400, 'yard', -6)[:n], -6))


@bed('HC-SFX-089', 'Máy khâu, dép lê, tiếng rao ngõ', 'WW2', -34., 'ngõ Thượng Hải; tiếng rao không rõ lời, giai điệu mới; phỏng dựng', base=24., tags=('máy khâu', 'bước', 'rao'))
def lilong(rng, n):
    sew = np.zeros((n, 2))
    t = .4
    while t < n / SR - 1:
        d = rng.uniform(1.8, 3.4)
        k = secs(d)
        r = curve(k, (0, 3), (.2, 8.5), (.8, 8), (1, 2.5))
        at = np.flatnonzero(np.diff(np.floor(np.cumsum(r) / SR)) > 0) / SR
        for i, a in enumerate(at):
            dsp.add(sew, dsp.pan(hit(rng, .06, *metal(rng, 1500, 5, .04), .7, 1500, 7000, .8) * .5 + hit(rng, .06, *wood(rng, 330, 5, .04), .3), -.3) * rng.uniform(.7, 1), secs(t + a))
        whir = dsp.bp(dsp.noise(rng, k, -3), 250, 1500) * lobe(k, .5, .4) * (1 + .5 * np.sin(2 * np.pi * np.cumsum(r) / SR))
        dsp.add(sew, dsp.pan(whir * .05, -.3), secs(t))
        t += d + rng.uniform(1.4, 2.8)

    def slippers(g):
        ev = []
        for i in range(6):
            k = secs(.26)
            x = unit(dsp.bp(dsp.noise(g, k, -3), 350, 3400)) * lobe(k, .4, 1.2) * .3
            dsp.add(x, burst(g, secs(.05), .006, 300, 3000, .001) * .9, secs(.2))
            ev.append((i * .5, x, .5 + .5 * np.sin(np.pi * (i + .5) / 6), 0))
        return dsp.mono(place(secs(3.4), ev))

    def cry(g):
        s = g.uniform(-1, 1)
        return sung(g, [(0, .45, 57 + s), (.45, .3, 60 + s), (.75, .9, 62 + s), (1.7, .35, 60 + s), (2.05, 1.2, 55 + s)], 'aieoa', .98, .15, .25, .12)
    return layers(n, (dsp.space(sew, 'room', -16)[:n], 0), (dsp.space(sprinkle(rng, n, 9, slippers, .5, .2), 'yard', -14)[:n], -5), (far(sprinkle(rng, n, 11, cry, .7, .15), 1900, 'station', -8)[:n], -5), (air(rng, n), -16))


@shot('HC-SFX-090', 'Guốc giày trên tuyết khô, lửa nổ tí tách, chuông tay', 'WW2', -26., 'trường làng Na Uy mùa đông; phỏng dựng', tags=('bước', 'tuyết', 'lửa', 'chuông'))
def norway(rng):
    def crunch():                               # tuyết khô lạnh sâu: ken két cao
        out = walk(rng, 'snow', [0, .5, 1.02, 1.5], dur=2.2)
        for t in (0, .5, 1.02, 1.5):
            k = secs(.26)
            dsp.add(out, dsp.stereo(squeal(rng, .26, [(0, 1500), (.5, 1900), (1, 1300)], 5, .5) * .07), secs(t + .06))
        return dsp.space(out, 'outdoor')

    def fire():
        n = secs(2.8)
        return dsp.space(flame(rng, n, 13, .5) * lobe(n, .4, .7)[:, None], 'room', -18)

    def ring():
        ev = [(t, bell(rng, 1046, 1.5, 'tay'), g, .1 * (-1) ** i) for i, (t, g) in enumerate(((0, .8), (.24, 1), (.49, .9), (.73, 1), (.98, .85), (1.24, .7)))]
        return dsp.space(place(secs(3.0), ev), 'yard', -14)
    return chain(rng, (0, -2, crunch), (2.2, -5, fire), (4.9, 0, ring))


@shot('HC-SFX-091', 'Còi tàu xa, dây thừng, hành rơi lăn trên ván', 'WW2', -26., 'tàu gỗ chở hàng cứu trợ ở biển Aegea; phỏng dựng', tags=('còi', 'dây', 'gỗ', 'xa'))
def onion_ship(rng):
    def horn():
        n = secs(3.0)
        e = curve(n, (0, 0), (.07, 1), (.72, .95), (1, 0))
        t = np.arange(n) / SR
        x = sum(a * np.sin(2 * np.pi * f * t * (1 + 1e-4 * i) + .4 * np.sin(2 * np.pi * 31 * t)) for i, (f, a) in enumerate(((147, 1), (185, .8), (294, .5), (441, .25), (588, .15)))) + .4 * unit(dsp.bp(dsp.noise(rng, n, -3), 140, 900))
        return far(np.tanh(x * .7) * e, 850, 'station', -4)

    def ropes():
        return dsp.space(place(secs(2.5), [(0, rope(rng, 1.1), .9, -.2), (1.15, rope(rng, 1.2, 30, 82, 260), 1, -.1)]), 'yard', -19)

    def onion():
        ev = [(0, burst(rng, secs(.12), .012, 120, 1600, .002, -3) + .8 * hit(rng, .12, *wood(rng, 260, 6, .07), .2), 1, -.5), (.24, burst(rng, secs(.1), .010, 140, 1500, .002, -3) + .5 * hit(rng, .1, *wood(rng, 280, 6, .06), .2), .55, -.4)]
        x = rolling(rng, 1.9, 300, .055, .17)
        out = place(secs(2.4), ev)
        dsp.add(out, x[:, None] * np.stack([np.linspace(1, .4, len(x)), np.linspace(.4, 1, len(x))], 1) * .5, secs(.42))
        return dsp.space(out, 'hut', -17)
    return chain(rng, (0, -3, horn), (3.2, -5, ropes), (5.8, 0, onion))


@bed('HC-SFX-092', 'Giấy phơi lao xao, giọt nước, máy xúc xa', 'WW2', -37., 'xưởng cứu tài liệu giữa thành phố đang dọn đổ nát; phỏng dựng', base=24., tags=('giấy', 'nước', 'máy', 'xa'))
def drying_pages(rng, n):
    e = gust(rng, n, .45, .2)
    leaf = shower(rng, n, 520, paper_snaps(rng, 14), .8, .9, np.clip(e - .15, 0, None) ** 1.3) + .0
    flap = np.stack([dsp.bp(dsp.noise(rng, n, -3), 400, 3000) for _ in 'LR'], 1) * (np.clip(e - .3, 0, None) * (1 + .6 * dsp.wander(rng, n, 13)).clip(0))[:, None]
    drip = place(n, [(t, bubble(rng, rng.uniform(900, 1500), .045, .5), rng.uniform(.6, 1), p) for p in (-.5, .35) for t in np.cumsum(rng.uniform(1.4, 2.6, 24)) if t < n / SR - .2])
    dig = motor(rng, n, 15 + 5 * np.clip(dsp.wander(rng, n, .25), -.8, 1.4), ((61, .09), (104, .06), (188, .04)), .25, .4)
    clank = sprinkle(rng, n, 5.5, lambda g: hit(g, .7, *metal(g, 190, 8, .5), .4, 300, 2500, 4), .3, .4)
    return layers(n, (unit(leaf) + .5 * unit(flap), 0), (dsp.space(drip, 'hall', -11)[:n], -1), (far(dsp.stereo(dig), 380, 'outdoor', -10)[:n], -7), (far(clank, 700, 'station', -5)[:n], -9))
