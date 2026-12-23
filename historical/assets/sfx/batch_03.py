"""Tiếng động 043–063: ga trú ẩn trong phim giả tưởng, đồ dùng, cơ thể, nhấn dựng. Tổng hợp hoàn toàn bằng mã."""
import numpy as np
from scipy import signal

from historical.audio import babble, dsp
from historical.audio.foley import (bed, bubble, burst, chatter, far, grit, gust, hit, lobe, metal, modal, place, secs, shaped,
                                    shot, shower, whistle, wood)

SR = dsp.SR
SUB = 'ga ngầm hư cấu dùng làm nơi trú; âm sắc phỏng dựng'
MURMUR = ('historical/assets/sfx/babble',)


def mains(rng, n, parts, drift=.0015):
    """Ù điện lưới 50 Hz và các bội."""
    ph = 2 * np.pi * np.cumsum(50 * (1 + drift * dsp.wander(rng, n, .5))) / SR
    return sum(a * np.sin(h * ph + rng.uniform(0, 6)) for h, a in parts)


@bed('HC-SFX-043', 'Máy phát điện', 'WW3', -35., SUB, base=14., tags=('máy', 'nền'))
def generator(rng, n):
    rate = 25 * (1 + .012 * dsp.wander(rng, n, 1.2))
    ph = np.cumsum(rate) / SR
    fire = np.flatnonzero(np.diff(np.floor(ph)) > 0)
    tr = np.zeros(n)
    tr[fire] = np.where(np.arange(len(fire)) % 2, .82, 1) * rng.uniform(.85, 1.1, len(fire))
    thump = burst(rng, secs(.09), .012, 60, 900, .0015, -3)
    pipe = modal(rng, secs(.09), [88, 176, 262, 410, 690], [.06, .05, .04, .03, .02], [1, .8, .6, .4, .25])
    x = signal.fftconvolve(tr, thump * 1.5 + pipe)[:n]
    tappet = signal.fftconvolve(np.roll(tr, 500) * rng.uniform(.3, 1, n), hit(rng, .02, [2100, 3400, 5200], [.008, .006, .004]))[:n]
    x = x / x.std() + .12 * tappet / tappet.std() + .22 * mains(rng, n, ((2, 1), (4, .5), (6, .3)))
    return dsp.space(dsp.lp(x, 2600), 'station', -8)[:n]


@bed('HC-SFX-044', 'Đèn huỳnh quang ù', 'WW3', -43., SUB, base=14., tags=('điện', 'nền'))
def tube_hum(rng, n):
    x = mains(rng, n, ((2, 1), (4, .55), (6, .5), (8, .28), (12, .2), (16, .12), (24, .07)))
    pulse = np.abs(np.sin(np.pi * 100 * np.arange(n) / SR)) ** 14
    buzz = dsp.bp(dsp.noise(rng, n), 2200, 8000) * pulse
    env = np.ones(n)
    at = rng.uniform(2, 5)
    clicks = np.zeros(n)
    while at < n / SR - 1:                      # chập: tắt vài phần trăm giây rồi bật
        for _ in range(rng.integers(1, 4)):
            i, k = secs(at), secs(rng.uniform(.03, .09))
            env[i:i + k] = .08
            dsp.add(clicks, hit(rng, .05, [1700, 3900, 6100], [.02, .012, .008], None, .9) * rng.uniform(.4, 1), i + k)
            at += rng.uniform(.08, .22)
        at += rng.uniform(3.5, 8)
    y = x * dsp.smooth(env, 3) + .35 * buzz / buzz.std() * dsp.smooth(env, 3) + 1.4 * clicks
    return dsp.space(y, 'station', -14)[:n]


@bed('HC-SFX-045', 'Nhiễu đường dây', 'WW3', -42., 'đường dây điện thoại tương tự', base=12., tags=('điện thoại', 'nền'))
def line_noise(rng, n):
    hiss = dsp.bp(dsp.noise(rng, n, -1), 300, 3400) * (.8 + .25 * dsp.wander(rng, n, 1.2))
    crack = [burst(rng, secs(.012), rng.uniform(.0006, .003), 400, 3300, .0002) for _ in range(8)]
    act = np.clip(dsp.wander(rng, n, .9), 0, None) ** 2 + .04
    pops = dsp.mono(shower(rng, n, 13, crack, 1.1, 0, act / act.mean()))
    hum = mains(rng, n, ((2, 1), (3, .6), (6, .3)))
    far_talk = dsp.bp(chatter(rng, n, babble.load('murmur'), 2.2), 500, 2100)      # xuyên âm đường khác
    x = hiss / hiss.std() + .5 * hum + .55 * pops / pops.std() + .28 * far_talk / far_talk.std()
    return dsp.stereo(np.tanh(dsp.bp(x, 280, 3500) * .5))


@shot('HC-SFX-046', 'Chuông máy thoại quay tay', 'WW3', -25., 'máy thoại có tay quay, hai chuông đồng nhỏ', tags=('điện thoại', 'chuông'))
def crank_phone(rng):
    n = secs(3.5)
    a = [metal(rng, 1480, 7, .9), metal(rng, 1795, 7, .8)]
    ev = []
    for t0, t1 in ((.02, 1.05), (1.75, 2.80)):
        t, i = t0, 0
        while t < t1:                           # búa gõ qua lại, tay quay nhanh dần
            u = (t - t0) / (t1 - t0)
            f, d, g = a[i % 2]
            ev.append((t, hit(rng, .7, f, d, g, .5, 2500, 11000, .4), (.55 + .45 * np.sin(np.pi * min(1, u * 1.6 + .15) * .6)) * rng.uniform(.85, 1.05), .12 if i % 2 else -.12))
            t += 1 / (17 + 6 * np.sin(np.pi * u)) * rng.uniform(.96, 1.04)
            i += 1
    x = place(n, ev)
    crank = shaped(grit(rng, n, 160, 500, 3000), [(.0, 1.1, 1, .5), (1.72, 2.85, 1, .5)])
    return dsp.space(x + dsp.stereo(crank) * .05 * np.abs(x).max(), 'station', -13)


def bakelite(rng, f=620):
    return hit(rng, .15, f * np.array([1, 1.7, 2.6, 3.9, 5.5]), [.035, .025, .018, .012, .008], [1, .8, .6, .4, .3], .7, 1200, 8000, .8)


@shot('HC-SFX-047', 'Nhấc ống nghe', 'WW3', -31., 'ống nghe nhựa cứng', tags=('điện thoại',))
def pick_up(rng):
    n = secs(.75)
    spring = hit(rng, .4, [1230, 2470, 3810], [.12, .08, .05], [1, .5, .3], .2)
    ev = [(.02, bakelite(rng), .5, 0), (.07, bakelite(rng, 780), .8, .05), (.10, spring, .25, 0), (.115, bakelite(rng, 900), .35, 0),
          (.30, burst(rng, secs(.2), .05, 300, 2500, .03, -1), .10, .1)]                       # dây xoắn, tay áo
    return dsp.space(place(n, ev), 'office', -19)


@shot('HC-SFX-048', 'Gác ống nghe', 'WW3', -28., 'ống nghe nhựa cứng', tags=('điện thoại',))
def hang_up(rng):
    n = secs(.85)
    bell = hit(rng, .6, *metal(rng, 1480, 6, .45), .1)
    ev = [(.02, bakelite(rng, 560), .7, -.05), (.085, bakelite(rng, 500), 1., .05), (.085, modal(rng, secs(.2), [140, 215], [.07, .05]), .7, 0),
          (.10, bell, .12, 0), (.16, bakelite(rng, 700), .22, 0)]
    return dsp.space(place(n, ev), 'office', -18)


@shot('HC-SFX-049', 'Gạt cầu dao', 'WW3', -26., 'cầu dao cán lớn', tags=('điện',))
def knife_switch(rng):
    n = secs(1.05)
    k = secs(.10)
    ev = [(.02, shaped(grit(rng, k, 900, 600, 4500), [(0, .1, 1, .8)]) * .3, .5, 0),
          (.13, hit(rng, .5, *metal(rng, 560, 8, .22), .9, 900, 8000, 1.5), 1., 0),
          (.13, modal(rng, secs(.4), [72, 118, 190], [.2, .15, .1], [1, .7, .5]), .9, 0),
          (.165, hit(rng, .3, *metal(rng, 880, 6, .12), .6), .35, .1),
          (.14, dsp.bp(dsp.noise(rng, secs(.09)), 2500, 12000) * np.abs(np.sin(np.pi * 100 * np.arange(secs(.09)) / SR)) ** 6 * np.linspace(1, 0, secs(.09)), .35, 0)]
    return dsp.space(place(n, ev), 'station', -13)


@shot('HC-SFX-050', 'Đèn tắt từng dãy', 'WW3', -26., SUB, tags=('điện', 'đèn'))
def rows_out(rng):
    n = secs(3.4)
    ev = []
    for i in range(5):
        t, near = .02 + .55 * i, .80 ** i
        relay = .9 * modal(rng, secs(.4), [88, 131, 205, 330], [.22, .18, .12, .08], [1, .8, .5, .4]) + hit(rng, .4, *metal(rng, 610, 7, .16), .9, 900, 7000, 1.5)
        k = secs(.35)
        u = np.arange(k) / SR
        sag = np.sin(2 * np.pi * np.cumsum(200 * np.exp(-u * 3.5)) / SR) * np.exp(-u / .09) * .5         # đèn tụt sáng
        ev += [(t, dsp.lp(relay, 1200 + 7000 * near ** 2), near, -.5 + .28 * i), (t, sag, .5 * near, -.5 + .28 * i),
               (t + .07, hit(rng, .1, [2900, 4700], [.03, .02], None, .4), .12 * near, -.4 + .28 * i)]
    return dsp.space(place(n, ev), 'station', -8)


@shot('HC-SFX-051', 'Mất điện tụt', 'WW3', -27., SUB, tags=('điện',))
def power_down(rng):
    n = secs(3.4)
    t = np.arange(n) / SR
    fall = np.exp(-t / 1.05)
    ph = 2 * np.pi * np.cumsum(148 * fall) / SR
    fan = sum(a * np.sin(h * ph) for h, a in ((1, 1), (2, .6), (3, .45), (5, .25), (8, .12))) * fall ** .6
    air = dsp.bp(dsp.noise(rng, n, -3), 150, 2400) * fall ** 1.5
    whine = np.sin(2 * np.pi * np.cumsum(2300 * np.exp(-t / .55)) / SR) * np.exp(-t / .5) * .22
    x = fan * .5 + air * .45 + whine
    trip = place(n, [(.02, hit(rng, .5, *metal(rng, 480, 8, .2), .9), .9, 0), (.02, modal(rng, secs(.5), [58, 91, 140], [.3, .2, .14]), .8, 0)])
    return dsp.space(dsp.stereo(x * np.clip(t / .015, 0, 1)) + trip, 'station', -8)


@shot('HC-SFX-052', 'Loa ga chuông báo', 'WW3', -26., 'giai điệu bốn nốt tự đặt, không theo ga nào có thật', tags=('chuông', 'loa'))
def chime(rng):
    n = secs(3.4)
    ev = []
    for t, f in ((.05, 659.3), (.50, 554.4), (.95, 440.0), (1.55, 493.9)):
        x = modal(rng, secs(1.7), f * np.array([1, 2.0, 2.76, 4.07, 5.4]), [1.3, .8, .5, .3, .2], [1, .28, .34, .14, .08])
        ev.append((t, x * np.clip(np.arange(len(x)) / SR / .004, 0, 1), 1, 0))
    x = dsp.mono(place(n, ev))
    x = np.tanh(dsp.bp(x, 340, 4200, 2) * 1.6) / 1.6      # loa nén nhỏ
    x[:secs(.03)] += burst(rng, secs(.03), .006, 400, 3500) * .4                           # bật micro
    y = dsp.stereo(x)
    for d, g, p in ((.083, .5, -.7), (.171, .35, .75), (.262, .22, -.3)):                   # nhiều loa dọc sân ga
        dsp.add(y, dsp.pan(dsp.lp(x, 2600) * g, p)[:n - secs(d)], secs(d))
    return dsp.space(y, 'station', -7)


@bed('HC-SFX-053', 'Giọt nước trong hầm', 'WW3', -43., SUB, base=18., tags=('nước', 'nền'))
def tunnel_drip(rng, n):
    out = np.stack([dsp.bp(dsp.noise(rng, n, -5), 60, 500) for _ in 'LR'], 1) * .006
    for base, gap, p, g in ((980, 2.9, -.5, 1), (1420, 4.3, .6, .6), (720, 6.7, .1, .7)):
        at = rng.uniform(.2, gap)
        while at < n / SR - .5:
            f = base * rng.uniform(.97, 1.03)
            dsp.add(out, dsp.pan(bubble(rng, f, .07, .6) * g * rng.uniform(.5, .8), p), secs(at))
            dsp.add(out, dsp.pan(burst(rng, secs(.02), .003, 1500, 8000, .0003) * .10 * g, p), secs(at))
            if rng.random() < .5:
                dsp.add(out, dsp.pan(bubble(rng, f * 1.7, .03, .4) * .18 * g, p), secs(at + rng.uniform(.06, .12)))
            at += gap * rng.uniform(.75, 1.3)
    return dsp.space(out, 'station', -3)[:n]


@shot('HC-SFX-054', 'Rung trầm từ xa', 'WW3', -27., 'rung truyền qua đất; không mô phỏng vụ việc nào', tags=('trầm',))
def far_rumble(rng):
    n = secs(6.2)
    t = np.arange(n) / SR
    env = np.interp(t, [0, .25, .9, 2.4, 6.2], [0, .7, 1, .45, 0]) * (1 + .3 * dsp.wander(rng, n, 5))
    ground = np.stack([dsp.bp(dsp.noise(rng, n, -4), 28, 160) for _ in 'LR'], 1)
    body = np.stack([dsp.bp(dsp.noise(rng, n, -3), 120, 420) for _ in 'LR'], 1)          # loa điện thoại cũng nghe được
    x = (ground / ground.std() + .55 * body / body.std()) * env[:, None] * .2
    late = np.interp(t, [0, .5, 1.3, 4.5, 6], [0, .3, 1, .3, 0])
    tick = [hit(rng, .06, *metal(rng, rng.uniform(1500, 4200), 5, .035), .4) for _ in range(9)]
    x += shower(rng, n, 24, tick, .8, .9, late * (1 + dsp.wander(rng, n, 6)).clip(0)) * .028              # đồ đạc run
    dust = np.stack([dsp.bp(dsp.noise(rng, n), 2500, 9000) for _ in 'LR'], 1) * late[:, None] ** 2
    grains = shower(rng, n, 130, [burst(rng, secs(.01), .0015, 2500, 11000) for _ in range(8)], .9, .8, late ** 1.5)
    return dsp.space(x + dust * .006 + grains * .02, 'station', -14)


@bed('HC-SFX-055', 'Thì thầm trong hầm', 'WW3', -41., 'trộn từ giọng tổng hợp của dự án, không rõ lời', base=18., deps=MURMUR, tags=('người', 'nền'))
def tunnel_whispers(rng, n):
    out = np.zeros((n, 2))
    pool = babble.load('murmur')
    for _ in range(9):
        y = chatter(rng, n, pool, 1.6)
        e = np.sqrt(np.clip(dsp.lp(y ** 2, 28), 0, None))       # bỏ thanh, giữ hơi: nhiễu chạy theo bao của lời
        whisper = dsp.bp(dsp.noise(rng, n, -1), 700, 5200) * e
        soft = dsp.lp(y, 520)
        x = .55 * whisper / whisper.std() + .55 * soft / soft.std()
        out += dsp.pan(dsp.lp(x, rng.uniform(1800, 4200)) * rng.lognormal(-.3, .4), rng.uniform(-1, 1))
    return dsp.space(out, 'station', -3)[:n]


@shot('HC-SFX-056', 'Trẻ cười xa', 'WW3', -31., 'trộn từ giọng tổng hợp của dự án', deps=MURMUR, tags=('người',))
def kids_far(rng):
    n = secs(2.8)
    a, b, c = babble.load('kid')
    return far(place(n, [(.02, a, 1, -.35), (1.05, b[:secs(1.6)], .75, .2), (.62, c, .55, -.1)]), 2400, 'station', -3)


@shot('HC-SFX-057', 'Dò đài radio', 'WW3', -28., 'máy thu cầm tay; đài hư cấu', deps=MURMUR, tags=('radio',))
def dial(rng):
    n = secs(4.2)
    t = np.arange(n) / SR
    stat = dsp.bp(dsp.noise(rng, n), 250, 5000)
    stat = stat / stat.std() * (.8 + .2 * dsp.wander(rng, n, 8))
    voice = chatter(rng, n, babble.load('murmur')[7:9], .1)
    tune = np.zeros(n)
    for k, f in enumerate((392, 440, 523, 440, 392, 330)):      # sáu nốt tự đặt
        dsp.add(tune, modal(rng, secs(.5), f * np.array([1, 2, 3.01]), [.5, .3, .2], [1, .5, .3]), secs(2.35 + .17 * k))
    het = np.interp(t, [0, .5, .9, 1.3, 1.9, 2.2, 2.6, 3.1, 3.5, 4.2], [2600, 900, 150, 700, 2100, 900, 90, 1300, 3000, 400])
    hum = np.sin(2 * np.pi * np.cumsum(het) / SR)
    near_v, near_m = np.exp(-((t - 1.1) / .30) ** 2), np.exp(-((t - 2.85) / .42) ** 2)
    x = stat * .30 * (1 - .8 * np.maximum(near_v, near_m)) + hum * .16 * (1 - .8 * np.maximum(near_v, near_m))
    x += voice * .40 * near_v + tune / np.abs(tune).max() * .9 * near_m
    x[:secs(.03)] += hit(rng, .03, [1500, 3300], [.01, .008], None, .8) * 1.2              # nút bật
    off = hit(rng, .06, [1300, 2900, 4600], [.015, .01, .006], None, .8) * .8
    x = dsp.fade(dsp.bp(x, 320, 3800, 2), 0, .02)
    dsp.add(x, off, n - secs(.07))
    return dsp.space(np.tanh(x * 1.2), 'room', -20)


@shot('HC-SFX-058', 'Kéo chăn', 'ALL', -35., 'chăn len dày', tags=('vải',))
def blanket(rng):
    n = secs(1.7)
    x = np.stack([dsp.bp(dsp.noise(rng, n, -4), 130, 2300) for _ in 'LR'], 1)
    out = shaped(x, [(.02, .55, .8, .7), (.42, .98, 1, .3), (1.0, 1.4, .5, .4), (1.25, 1.65, .25, .4)])
    flop = burst(rng, secs(.3), .06, 60, 480, .02, -3)
    scratch = shaped(grit(rng, n, 420, 600, 3400), [(.02, .5, 1, .6), (.45, .95, .7, .4)])
    return out + place(n, [(.62, flop, 3.2 * out.std() / flop.std() * .5, 0)]) + dsp.stereo(scratch) * .25 * out.std()


@shot('HC-SFX-059', 'Cốc thiếc', 'ALL', -29., 'cốc sắt tráng men', tags=('đồ dùng',))
def tin_cup(rng):
    n = secs(1.1)
    f, d, a = metal(rng, 1240, 9, .26)
    low = modal(rng, secs(.2), [165, 260], [.06, .05])
    ev = [(.02, hit(rng, .7, f, d, a, .6, 1500, 9000, .8), .8, -.05), (.02, low, .5, 0), (.075, hit(rng, .5, f * 1.01, d * .7, a, .5), .25, 0),
          (.12, hit(rng, .4, f * .995, d * .5, a, .5), .12, 0), (.44, hit(rng, .7, f * 1.19, d * 1.2, a[::-1], .4), .4, .2)]
    return dsp.space(place(n, ev), 'room', -18)


@bed('HC-SFX-060', 'Tim đập', 'ALL', -34., 'nhịp 62, cách điệu', base=11.6, tags=('cơ thể', 'nền'))
def heartbeat(rng, n):
    out, at = np.zeros(n), .1
    while at < n / SR:
        for d, g, f in ((0, 1, 48), (.29, .68, 58)):
            x = modal(rng, secs(.3), [f, f * 1.9, f * 3.1, f * 4.6], [.15, .10, .07, .05], [1, .75, .42, .2], bend=.7)
            x = dsp.lp(x * np.clip(np.arange(len(x)) / SR / .007, 0, 1), 420)
            dsp.add(out, x * g * rng.uniform(.92, 1.05), secs(at + d))
        at += 60 / 62 * rng.uniform(.98, 1.02)
    flow = dsp.bp(dsp.noise(rng, n, -3), 60, 240)
    return dsp.stereo(out + flow * .012 / flow.std() * np.abs(out).max())


@shot('HC-SFX-061', 'Hơi thở trong lạnh', 'ALL', -36., 'một người thở gần', tags=('cơ thể', 'người'))
def cold_breath(rng):
    n = secs(5.)
    x = np.zeros(n)
    for t, d, mouth, g in ((.02, 1.0, 1500, .55), (1.18, 1.35, 820, 1.), (2.72, .85, 1600, .5), (3.68, 1.25, 780, .85)):
        k = secs(d)
        src = dsp.noise(rng, k, -1) * lobe(k, .45 if mouth > 1000 else .22, 1.6)
        y = sum(a * signal.lfilter(*signal.iirpeak(f, q, fs=SR), src) for f, q, a in
                ((mouth, 2.2, 1.), (mouth * 2.1, 3, .55), (mouth * 3.6, 3, .30)))
        shiver = 1 - .30 * np.clip(np.sin(2 * np.pi * 8.5 * np.arange(k) / SR), 0, 1) * (mouth > 1000)       # run vì lạnh
        dsp.add(x, y * shiver * g, secs(t))
    return dsp.space(x, 'narrator', -24)


@shot('HC-SFX-062', 'Lướt chuyển cảnh', 'ALL', -28., 'âm dựng, không thuộc bối cảnh', tags=('dựng',))
def whoosh(rng):
    n = secs(1.3)
    u = np.arange(n) / SR
    e = np.where(u < .7, (u / .7) ** 2.6, np.exp(-(u - .7) / .13))
    f = np.interp(u, [0, .7, 1.3], [260, 1900, 500])
    x = np.zeros((n, 2))
    for k, w, g in ((1, 220, 1), (2.1, 420, .5), (.5, 110, .7)):
        z = whistle(rng, n, f * k, w) * e * g
        p = np.interp(u, [0, 1.3], [-.8, .8])
        x += np.stack([z * np.cos((p + 1) * np.pi / 4), z * np.sin((p + 1) * np.pi / 4)], 1)
    return dsp.space(x, 'hall', -17)


@shot('HC-SFX-063', 'Trầm nhấn', 'ALL', -25., 'âm dựng, không thuộc bối cảnh', tags=('dựng', 'trầm'))
def low_hit(rng):
    n = secs(3.2)
    t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(55 * (1 + .5 * np.exp(-t / .05))) / SR
    x = np.sin(ph) * np.exp(-t / .75) + .5 * np.sin(2.01 * ph) * np.exp(-t / .5) + .30 * np.sin(3.98 * ph) * np.exp(-t / .32)
    x = x * np.clip(t / .012, 0, 1)
    skin = dsp.bp(dsp.noise(rng, n, -2), 180, 1400) * np.exp(-t / .045)
    return dsp.space(dsp.fade(np.tanh(x * 1.3) / 1.3 + .35 * skin, 0, 1.2), 'hall', -10)
