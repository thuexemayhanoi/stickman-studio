"""Khối dựng tiếng động bổ sung cho các lô mở rộng: giọng người và loài vật bằng nguồn rung + cộng hưởng, nước, mưa, sóng, bánh xe, bản lề.

Khóa đệm của sfx.py và music.py không tính file này. Đã có lô dùng thì chỉ thêm hàm mới, không sửa hàm cũ;
lỡ phải sửa thì xóa out/hc_cache rồi chạy lại historical.audio.qa cho mọi lô có nhập nó.
"""
import numpy as np
from scipy import signal

from . import dsp
from .foley import burst, bubble, creak, grit, gust, hit, lobe, modal, place, secs, shower, whistle, wood

SR = dsp.SR


def pick(rng, k):
    """Biến thể theo hạt giống của cue: `seed` 0..k-1 chọn đúng biến thể ấy."""
    e = rng.bit_generator.seed_seq.entropy
    return int(e[-1] if isinstance(e, (list, tuple)) else e) % k


def air(rng, n, slope=-4, lo=60, hi=600):
    """Nền không khí hai kênh, RMS = 1."""
    x = np.stack([dsp.bp(dsp.noise(rng, n, slope), lo, hi) for _ in 'LR'], 1)
    return x / (x.std() + 1e-12)


def unit(x):
    return x / (np.std(x) + 1e-12)


def curve(n, *pts):
    """Đường gấp khúc qua các mốc (tỉ lệ 0..1, giá trị), làm mượt nhẹ."""
    u, v = zip(*pts)
    y = np.interp(np.linspace(0, 1, n), u, v)
    return dsp.smooth(y, min(12., n / SR * 60))


# ── giọng: nguồn rung qua khoang cộng hưởng ──────────────────
VOWEL = {'a': (800, 1250, 2650, 3500), 'o': (480, 850, 2500, 3400), 'u': (320, 740, 2400, 3300), 'i': (300, 2250, 2950, 3600),
         'e': (520, 1850, 2600, 3500), 'ơ': (540, 1250, 2500, 3400), 'ư': (350, 1380, 2450, 3400), 'm': (250, 1050, 2150, 3200)}


def tract(x, peaks, q=(5, 7, 9, 9), g=(1., .62, .32, .18), size=1.):
    """Bốn cộng hưởng song song. size < 1: khoang ngắn, nghe nhỏ con."""
    out = np.zeros(len(x))
    for f, k, a in zip(peaks, q, g):
        b, c = signal.iirpeak(min(f / size, SR * .45), k, fs=SR)
        out += a * signal.lfilter(b, c, x)
    return out


def voice(rng, f0, vowels, env, size=1., breath=.05, rough=0., sharp=.10, q=(5, 7, 9, 9)):
    """Giọng ngân: f0 (Hz, mảng), vowels [(tỉ lệ 0..1, nguyên âm hoặc bộ 4 cộng hưởng)], env cùng độ dài."""
    n = len(f0)
    f = f0 * (1 + .006 * dsp.wander(rng, n, 35) + .5 * rough * .1 * dsp.wander(rng, n, 90))
    ph = 2 * np.pi * np.cumsum(f) / SR
    src = signal.sawtooth(ph, sharp)
    if rough:
        src = src * (1 + rough * np.sign(np.sin(ph / 2)) + .6 * rough * dsp.wander(rng, n, 70))
    src = src + breath * dsp.noise(rng, n, -1) * (1 + .6 * np.sin(ph))
    src = np.diff(src, prepend=src[0]) * 6 + .10 * src       # môi phát ra: nhấc cao tần
    at, out = [v[0] for v in vowels], np.zeros(n)
    u = np.linspace(0, 1, n)
    for i, (_, v) in enumerate(vowels):
        w = np.ones(n) if len(vowels) == 1 else np.interp(u, at, np.eye(len(vowels))[i])
        if w.any():
            out += w * tract(src * w ** .01, VOWEL[v] if isinstance(v, str) else v, q=q, size=size)
    return out / (np.max(np.abs(out)) + 1e-12) * env


def sung(rng, notes, vowels='aơ', size=1., breath=.08, vib=.35, glide=.09, gap=.03):
    """Hát ngân: notes [(giây, dài, midi)]. Một hơi liền, cao độ trượt giữa các nốt."""
    n = secs(notes[-1][0] + notes[-1][1] + .35)
    mid, e = np.full(n, float(notes[0][2])), np.zeros(n)
    t = np.arange(n) / SR
    for i, (t0, d, m) in enumerate(notes):
        if i:
            mid += (m - notes[i - 1][2]) * (.5 - .5 * np.cos(np.pi * np.clip((t - t0 + glide / 2) / glide, 0, 1)))
        a, k = secs(t0), secs(d - gap)
        e[a:a + k] = np.maximum(e[a:a + k], .85 + .15 * np.sin(np.pi * np.linspace(0, 1, k)))
        mid += vib * np.clip((t - t0 - .25) / .3, 0, 1) * (t < t0 + d) * np.sin(2 * np.pi * 5.2 * t)
    e = np.clip(dsp.smooth(e, 55), 0, None)
    vs = [(notes[i][0] * SR / n, vowels[i % len(vowels)]) for i in range(len(notes))]
    vs = [(0., vs[0][1]), *vs[1:], (1., vs[-1][1])] if len(vs) > 1 else [(0., vs[0][1])]
    return voice(rng, 440 * 2 ** ((mid - 69) / 12), vs, e, size, breath, sharp=.14)


def breath(rng, d, inward=True, body=1500., nose=0.):
    """Một luồng thở. nose: tiếng nghẹt mũi rít nhẹ."""
    k = secs(d)
    x = dsp.bp(dsp.noise(rng, k, -2), body * .45, body * 3.2) + .5 * dsp.bp(dsp.noise(rng, k, -3), 180, body * .6)
    x = unit(x) * lobe(k, .6 if inward else .28, 1.5)
    if nose:
        x += nose * whistle(rng, k, np.full(k, body * 1.35), 120) * lobe(k, .5, 2.5)
    return x


# ── loài vật ─────────────────────────────────────────────────
def bark(rng, f=430., d=.17, size=.9):
    k = secs(d)
    f0 = curve(k, (0, f * .8), (.25, f * 1.25), (1, f * .7))
    x = voice(rng, f0, [(0, (700, 1500, 2700, 3900)), (.5, (950, 1700, 2900, 4100)), (1, (600, 1200, 2500, 3600))],
              np.interp(np.linspace(0, 1, k), [0, .06, .55, 1], [0, 1, .6, 0]), size, .5, .5, .07)
    return x


def rooster(rng, f=620., g=1.):
    """Ò ó o: bốn âm, âm cuối kéo dài rồi hụt."""
    ev = []
    for t, d, a, b, c in ((0, .17, .85, 1.1, 1.), (.24, .15, 1.15, 1.32, 1.25), (.44, .30, 1.25, 1.5, 1.32), (.80, .95, 1.3, 1.42, .78)):
        k = secs(d * rng.uniform(.95, 1.05))
        f0 = f * curve(k, (0, a), (.3, b), (.7, b * .97), (1, c)) * (1 + .012 * np.sin(2 * np.pi * 27 * np.arange(k) / SR))
        x = voice(rng, f0, [(0, (900, 1800, 3000, 4300)), (.4, (1250, 2300, 3300, 4600)), (1, (850, 1700, 3000, 4200))],
                  lobe(k, .3, .8), 1., .10, .28, .06)
        ev.append((t, x, g * (.7 if t < .2 else 1), 0))
    return dsp.mono(place(secs(1.95), ev))


def quack(rng, f=235., d=.17):
    k = secs(d)
    f0 = f * curve(k, (0, 1.05), (.3, 1.15), (1, .82))
    return voice(rng, f0, [(0, (1050, 2150, 3100, 4300)), (1, (850, 1750, 2900, 4000))],
                 np.interp(np.linspace(0, 1, k), [0, .12, .6, 1], [0, 1, .8, 0]), 1., .12, .35, .04, q=(4, 6, 8, 8))


def croak(rng, f=720., rate=46., d=.30, down=.9):
    """Ếch: chuỗi xung qua túi kêu."""
    k = secs(d)
    r = rate * np.linspace(1.12, .9, k) * (1 + .03 * dsp.wander(rng, k, 20))
    tr = np.zeros(k)
    at = np.flatnonzero(np.diff(np.floor(np.cumsum(r) / SR)) > 0)
    tr[at] = rng.uniform(.75, 1, len(at))
    ir = modal(rng, secs(.05), [f, f * 1.96, f * 3.1], [.035, .022, .012], [1, .55, .22], bend=1 - down)
    x = signal.fftconvolve(tr, ir)[:k] * lobe(k, .45, .8)
    return x / (np.max(np.abs(x)) + 1e-9)


def meow(rng, f=520., d=.75):
    k = secs(d)
    f0 = f * curve(k, (0, .9), (.25, 1.28), (.6, 1.18), (1, .74)) * (1 + .008 * np.sin(2 * np.pi * 7 * np.arange(k) / SR))
    return voice(rng, f0, [(0, (500, 2500, 3500, 4600)), (.35, (1150, 1950, 3300, 4500)), (.75, (900, 1450, 3000, 4300)), (1, (450, 1000, 2700, 4000))],
                 np.interp(np.linspace(0, 1, k), [0, .12, .5, .8, 1], [0, .8, 1, .5, 0]), 1., .07, .05, .07)


def low(rng, f=128., d=1.7, size=1.9, rough=.12):
    """Bò, trâu: rống dài qua khoang lớn."""
    k = secs(d)
    f0 = f * curve(k, (0, .82), (.2, 1.), (.65, 1.12), (1, .8))
    return voice(rng, f0, [(0, 'm'), (.22, 'u'), (.6, 'o'), (1, 'u')], np.interp(np.linspace(0, 1, k), [0, .15, .7, 1], [0, .7, 1, 0]), size * .62, .10, rough, .10)


def snort(rng, d=.75, flap=26., body=700.):
    """Ngựa phì: hơi mạnh làm môi vỗ."""
    k = secs(d)
    u = np.arange(k) / SR
    r = flap * np.linspace(1.25, .8, k) * (1 + .12 * dsp.wander(rng, k, 9))
    lip = .28 + .72 * np.clip(np.sin(2 * np.pi * np.cumsum(r) / SR), 0, 1) ** 1.6
    x = unit(dsp.bp(dsp.noise(rng, k, -3), 120, body * 3)) + .5 * unit(dsp.bp(dsp.noise(rng, k, -1), body * 1.6, 5200))
    return x * lip * np.interp(u / d, [0, .07, .4, 1], [0, 1, .7, 0]) * .3


def chirp(rng, f, d=.09, sweep=.2, warble=0.):
    """Nốt chim: sin trượt."""
    k = secs(d)
    u = np.linspace(0, 1, k)
    g = f * (1 + sweep * (u - .5) + warble * np.sin(2 * np.pi * 38 * d * u))
    ph = 2 * np.pi * np.cumsum(g) / SR
    return (np.sin(ph) + .08 * np.sin(2 * ph)) * lobe(k, .35, 1.4)


# ── nước, mưa, sóng ──────────────────────────────────────────
def drops(rng, n, rate, lo, hi, width=.8, spread=.8, env=None, rise=.45):
    """Bọt nước rải: suối, máng, nước vỗ."""
    return shower(rng, n, rate, [bubble(rng, np.exp(rng.uniform(np.log(lo), np.log(hi))), rng.uniform(.012, .05), rise) for _ in range(26)], spread, width, env)


def rain(rng, n, kind='leaf', env=None):
    """Mưa theo mặt hứng: leaf lá, thatch rạ, canvas bạt, tile ngói, glass kính, mud đất ướt."""
    env = .8 + .2 * gust(rng, n, .3) if env is None else env
    bank = []
    for _ in range(22):
        if kind == 'leaf':
            x = hit(rng, .05, rng.uniform(260, 900, 4), rng.uniform(.006, .016, 4), None, .9, 900, 6500, 1.2)
        elif kind == 'thatch':
            x = burst(rng, secs(.05), rng.uniform(.004, .010), 180, 2300, .0012, -3)
        elif kind == 'canvas':
            x = modal(rng, secs(.09), rng.uniform(.8, 1.3) * np.array([120, 210, 340, 520]), [.045, .035, .022, .014], [1, .8, .5, .3]) + .7 * burst(rng, secs(.09), .003, 500, 4200)
        elif kind == 'tile':
            x = hit(rng, .06, rng.uniform(1100, 2600) * np.array([1, 1.7, 2.6, 3.7]), [.016, .011, .008, .005], [1, .7, .5, .3], .8, 1800, 9000, .6)
        elif kind == 'glass':
            x = hit(rng, .07, rng.uniform(1700, 3900) * np.array([1, 1.42, 2.2]), [.02, .013, .008], [1, .6, .4], .7, 2500, 11000, .5)
        else:
            x = burst(rng, secs(.03), rng.uniform(.0015, .004), 350, 5200, .0004, -2) + .4 * np.pad(bubble(rng, rng.uniform(700, 2300), .02), (0, secs(.03) - secs(.02)))
        bank.append(x / np.sqrt(np.sum(x ** 2)))
    near_rate, mist_rate, lo, hi, wash = {'leaf': (170, 1900, 500, 6500, .45), 'thatch': (260, 2600, 200, 2600, .75), 'canvas': (150, 1100, 110, 1400, .5),
                                          'tile': (210, 2300, 700, 7500, .5), 'glass': (75, 700, 900, 8500, .35), 'mud': (320, 3200, 300, 8500, .9)}[kind]
    a, b = shower(rng, n, near_rate, bank, .8, .95, env), shower(rng, n, mist_rate, bank[:7], .5, 1, env)
    c = air(rng, n, -3, lo, hi) * env[:, None]
    return unit(a) + .5 * unit(b) + wash * unit(c)


def surf(rng, n, period=7.5, bright=1., floor=.10):
    """Sóng: dâng, vỡ, rút qua sỏi cát. RMS chừng 1."""
    out = air(rng, n, -4, 60, 500) * floor
    at = -rng.uniform(0, period * .5)
    while at < n / SR:
        d, g, p = period * rng.uniform(.9, 1.3), rng.uniform(.6, 1.1), rng.uniform(-.5, .5)
        k = secs(d)
        rise, wash = np.interp(np.linspace(0, 1, k), [0, .30, .38, .55, 1], [0, .55, 1, .45, 0]), np.interp(np.linspace(0, 1, k), [0, .36, .5, .8, 1], [0, .1, 1, .35, 0])
        roar = unit(dsp.bp(dsp.noise(rng, k, -4), 90, 1100)) * rise ** 1.5
        foam = unit(dsp.bp(dsp.noise(rng, k, -1), 1500, 7500 * bright)) * wash ** 1.4 * .32
        fizz = unit(dsp.mono(drops(rng, k, 420, 900, 4200, 0, .7, wash ** 2))) * wash * .22 if rng.random() < .9 else 0
        x = dsp.pan(roar, p) + dsp.pan(foam + fizz, -p * .6)
        a = secs(at) if at >= 0 else 0
        dsp.add(out, x[secs(-at):] * g if at < 0 else x * g, a)
        at += d * rng.uniform(.62, .85)
    return out


def paddle(rng, d=1.1, g=1.):
    """Mái chèo: cắm, kéo xoáy, nhấc nhỏ giọt."""
    n = secs(d + .9)
    e = np.zeros(n)
    k = secs(d * .62)
    e[:k] = lobe(k, .3, 1.2)
    x = dsp.mono(drops(rng, n, 210, 260, 1500, 0, .7, e + 1e-5)) * 1.0
    x = unit(x) * .5 + unit(dsp.bp(dsp.noise(rng, n, -4), 120, 900)) * e * .8
    x[:secs(.12)] += burst(rng, secs(.12), .025, 150, 1800, .006, -3) * .5
    for j, q in enumerate(np.cumsum(rng.uniform(.05, .16, 9)) + d * .72):
        if q < d + .75:
            dsp.add(x, bubble(rng, rng.uniform(900, 2300), rng.uniform(.02, .045), .6) * .9 * .84 ** j, secs(q))
    return x * g


def lap(rng, n, rate=.8, lo=250, hi=1300):
    """Nước vỗ mạn, vỗ kè: từng cụm bọt trầm."""
    e, at = np.full(n, .03), 0.
    while at < n / SR:
        k = secs(rng.uniform(.25, .6))
        i = secs(at)
        m = min(k, n - i)
        e[i:i + m] += rng.uniform(.4, 1) * lobe(k, .3, 1.3)[:m]
        at += rng.exponential(1 / rate) + .15
    return unit(drops(rng, n, 120, lo, hi, .7, .8, e)) + .5 * unit(np.stack([dsp.bp(dsp.noise(rng, n, -4), 90, 700) for _ in 'LR'], 1) * e[:, None])


# ── cơ khí, gỗ, dây ──────────────────────────────────────────
def squeal(rng, d, pts, q=9, rough=.25):
    """Bản lề, ròng rọc, xích khô: dính–trượt ở nhịp nghe thành nốt."""
    k = secs(d)
    f0 = curve(k, *pts) * (1 + .03 * dsp.wander(rng, k, 16))
    ph = 2 * np.pi * np.cumsum(f0) / SR
    x = np.tanh(3 * np.sin(ph) + 1.5 * np.sin(2 * ph + .7)) * (1 + rough * dsp.wander(rng, k, 45))
    m = float(np.mean(f0))
    y = sum(a * signal.lfilter(*signal.iirpeak(min(m * r, 15000), q, fs=SR), x) for r, a in ((1.02, 1), (2.1, .8), (3.2, .5), (5.3, .3)))
    return y / (np.max(np.abs(y)) + 1e-9) * lobe(k, .4, .7)


def rope(rng, d, r0=26, r1=70, base=230):
    """Dây chão căng: kẽo kẹt xơ, nhiều thớ."""
    x = creak(rng, d, r0, r1, base) + .6 * creak(rng, d, r0 * 1.4, r1 * 1.3, base * 2.3)
    fibre = grit(rng, len(x), 260, 900, 5200) * lobe(len(x), .5, 1.2)
    return x * .8 + fibre * .06


def wheels(rng, n, speed=1., rut=3.2, load=1.):
    """Bánh gỗ trên đất: rung trầm theo vòng, va ổ gà, trục rên."""
    spin = speed * (1 + .10 * dsp.wander(rng, n, .5))
    ph = np.cumsum(spin) / SR
    low_ = unit(dsp.bp(dsp.noise(rng, n, -4), 45, 380)) * (.7 + .3 * np.sin(2 * np.pi * ph))
    out = dsp.stereo(low_ * .5 + unit(grit(rng, n, 420, 500, 3600)) * .10 * (1 + .4 * np.sin(2 * np.pi * ph + 1)))
    at = rng.uniform(0, .4)
    while at < n / SR - .3:
        x = hit(rng, .35, *wood(rng, rng.uniform(120, 230), 7, .14), .4, 300, 3200, 2.5) + modal(rng, secs(.35), [58, 93], [.16, .1])
        dsp.add(out, dsp.pan(x * rng.uniform(.25, 1.) * load, rng.uniform(-.3, .3)), secs(at))
        at += rng.exponential(1 / rut) + .08
    at = .1
    while at < n / SR - .5:                     # trục khô rên mỗi vòng
        d = .55 / speed * rng.uniform(.7, 1.1)
        dsp.add(out, dsp.pan(creak(rng, d, 60, 140, 520) * .28 * rng.uniform(.5, 1), .15), secs(at))
        at += 1 / speed * rng.uniform(.95, 1.06)
    return out


def loom(rng, g=1.):
    """Một nhịp cửi: đạp go, thoi trượt, dập khổ hai lần."""
    n = secs(1.25)
    k = secs(.22)
    ev = [(.0, creak(rng, .22, 40, 90, 330), .25, -.2), (.05, hit(rng, .3, *wood(rng, 210, 6, .09), .4, 400, 3500, 2), .5, -.2),
          (.30, unit(dsp.bp(dsp.noise(rng, k, -1), 1200, 5200)) * lobe(k, .4, 1.2), .05, 0), (.51, hit(rng, .15, *wood(rng, 640, 6, .05), .8, 1200, 7000, 1), .45, .45),
          (.72, hit(rng, .4, *wood(rng, 165, 7, .13), .6, 400, 4200, 2.4), 1., .05), (.72, modal(rng, secs(.3), [74, 118], [.13, .1]), .8, .05),
          (.93, hit(rng, .4, *wood(rng, 172, 7, .11), .5, 400, 4200, 2.2), .6, .05)]
    return place(n, ev) * g


def plane(rng, d=1.1, bright=1.):
    """Bào gỗ: lưỡi ăn đều, phoi cuộn, hết ván thì bật."""
    k = secs(d)
    e = np.interp(np.linspace(0, 1, k), [0, .06, .85, .95, 1], [0, .8, 1, .7, 0])
    r = np.linspace(210, 330, k) * (1 + .05 * dsp.wander(rng, k, 8))
    tr = np.zeros(k)
    at = np.flatnonzero(np.diff(np.floor(np.cumsum(r) / SR)) > 0)
    tr[at] = rng.lognormal(0, .3, len(at))
    body = signal.fftconvolve(tr, modal(rng, secs(.03), [410, 830, 1480, 2300], [.016, .012, .008, .005], [1, .9, .6, .4]))[:k]
    hiss = unit(dsp.bp(dsp.noise(rng, k, -1), 1500, 7500 * bright)) * (1 + .3 * dsp.wander(rng, k, 25))
    x = (unit(body) * .55 + hiss * .5) * e
    out = np.zeros(k + secs(.25))
    out[:k] = x * .35
    dsp.add(out, hit(rng, .2, *wood(rng, 360, 6, .06), .6) * .30, k - secs(.02))
    return out


def drum(rng, f=78., d=1.5, stick=1., bend=.9):
    """Trống da: màng tròn, dùi gỗ."""
    n = secs(d)
    x = modal(rng, n, f * np.array([1, 1.59, 2.14, 2.30, 2.65, 2.92, 3.5]), d * np.array([.58, .33, .24, .2, .16, .14, .1]), [1, .75, .5, .4, .35, .25, .2], bend=bend)
    x[:secs(.05)] += burst(rng, secs(.05), .008, 300, 2600, .001) * .9 * stick
    return x


def bell(rng, f, t60, kind='chuong', strike=1.):
    """Chuông: chuong đồng dày, tay chuông tay, cua chuông cửa tiệm."""
    r, d, a = {'chuong': ((.5, 1, 1.19, 1.5, 2, 2.6, 3.01, 4.2), (1.3, 1, .8, .6, .5, .3, .25, .15), (.6, 1, .6, .4, .8, .35, .3, .15)),
               'tay': ((1, 2.0, 2.97, 4.1, 5.45, 6.8), (1, .7, .5, .35, .22, .14), (1, .55, .5, .3, .2, .1)),
               'cua': ((1, 2.74, 5.38, 8.6), (1, .55, .3, .15), (1, .7, .4, .2))}[kind]
    x = modal(rng, secs(t60 * 1.35), f * np.array(r), t60 * np.array(d), a) + .6 * modal(rng, secs(t60 * 1.35), f * 1.0018 * np.array(r), t60 * np.array(d), a)
    x[:secs(.03)] += burst(rng, secs(.03), .003, 1500, 9000) * strike
    return x / np.max(np.abs(x))


def motor(rng, n, rate=11., cyl=((92, .05), (180, .035), (310, .025), (520, .015)), uneven=.15, rough=.5):
    """Máy nổ: mỗi kỳ nổ là một xung qua ống xả."""
    r = np.broadcast_to(np.asarray(rate, float), (n,)) * (1 + .02 * dsp.wander(rng, n, 1.3))
    at = np.flatnonzero(np.diff(np.floor(np.cumsum(r) / SR)) > 0)
    tr = np.zeros(n)
    tr[at] = rng.lognormal(0, uneven, len(at))
    f, d = zip(*cyl)
    ir = modal(rng, secs(.12), f, d, 1 / np.arange(1, len(f) + 1) ** .6) + rough * burst(rng, secs(.12), .012, 90, 1500, .002, -3)
    return unit(signal.fftconvolve(tr, ir)[:n])


def pour(rng, d, irs, rate, env=None):
    """Hạt rơi thành dòng: gạo, đậu, sỏi."""
    n = secs(d)
    env = np.interp(np.linspace(0, 1, n), [0, .06, .7, 1], [0, 1, .8, 0]) if env is None else env
    return shower(rng, n, rate, irs, .75, .4, env)


def rolling(rng, d, f=330., gap0=.05, gap1=.13, g=1.):
    """Vật tròn lăn trên ván rồi chậm lại: nẩy lóc cóc trên nền rung nhỏ dần."""
    n = secs(d)
    x, t, step_ = np.zeros(n), .0, gap0
    while t < d - .12:
        u = t / d
        dsp.add(x, hit(rng, .12, *wood(rng, f * rng.uniform(.9, 1.1), 5, .05), .3, 500, 4000, 1.2) * (1 - u) ** 1.3 * rng.uniform(.4, 1), secs(t))
        step_ = gap0 + (gap1 - gap0) * u
        t += step_ * rng.uniform(.8, 1.2)
    rub = unit(dsp.bp(dsp.noise(rng, n, -4), 120, 900)) * np.linspace(1, 0, n) ** 1.5
    return (x + rub * .05) * g


def talker(rng, n, pool, f=1., rest=.8):
    """Một người nói vu vơ rồi lọc như qua loa rè: không rõ chữ."""
    from .foley import chatter
    x = chatter(rng, n, pool, rest)
    x = dsp.bp(unit(x), 320 * f, 2600 * f, 3)
    return np.tanh(x * 1.6)


# ── ghép lớp ─────────────────────────────────────────────────
SOLO = 900000                                   # seed 900001, 900002...: chỉ lấy riêng phần thứ 1, 2... của một mã ghép


def loud(x, top=1.):
    """LUFS 400 ms: phân vị `top` (1 = lúc to nhất)."""
    x = dsp.stereo(np.asarray(x, float))
    if len(x) < secs(.45):
        x = np.pad(x, [(0, secs(.45) - len(x)), (0, 0)])
    return float(np.quantile(dsp.block_loudness(x), top))


def chain(rng, *parts):
    """Mã ghép nhiều tiếng theo thứ tự: parts [(giây, dB, hàm)]. Mỗi phần cân theo lúc to nhất rồi cộng dB."""
    e = rng.bit_generator.seed_seq.entropy
    e = int(e[-1] if isinstance(e, (list, tuple)) else e)
    if e > SOLO:
        parts = [(0., 0., parts[(e - SOLO - 1) % len(parts)][2])]
    got = [(t, x * dsp.undb(g - loud(x))) for t, g, x in ((t, g, dsp.stereo(np.asarray(f(), float))) for t, g, f in parts)]
    out = np.zeros((max(secs(t) + len(x) for t, x in got), 2))
    for t, x in got:
        dsp.add(out, x, secs(t))
    return out


def layers(n, *parts):
    """Trộn các lớp nền [(mảng, dB)]: cân theo mức lúc lớp ấy đang kêu (phân vị 98%, nên tiếng thưa không bị thổi to)."""
    out = np.zeros((n, 2))
    for x, g in parts:
        x = dsp.stereo(np.asarray(x, float))
        dsp.add(out, x * dsp.undb(g - loud(x, .98)), 0)
    return out


def sprinkle(rng, n, every, fn, width=.6, spread=.35, first=None):
    """Rải sự kiện fn(rng) cách nhau chừng `every` giây, to nhỏ và chỗ đứng khác nhau."""
    out, t = np.zeros((n, 2)), rng.uniform(.2, .6) * every if first is None else first
    while t < n / SR:
        dsp.add(out, dsp.pan(np.asarray(fn(rng), float) * rng.lognormal(0, spread), rng.uniform(-width, width)), secs(t))
        t += every * rng.uniform(.65, 1.35)
    return out


def pluck(rng, f, d=1.6, pos=.13, bright=1., buzz=0., slide=0.):
    """Dây gảy: hài theo chỗ gảy, hài cao tắt trước. buzz: dây chạm phím rè (tì bà, sitar)."""
    n = secs(d * 1.2)
    t = np.arange(n) / SR
    ph = 2 * np.pi * f * (t + slide * .05 * (1 - np.exp(-t / .05)))
    out = np.zeros(n)
    for k in range(1, int(min(40, 15000 / f))):
        a = abs(np.sin(np.pi * k * pos)) / k ** (1.15 / bright)
        t60 = d / (1 + .10 * k ** 1.25)
        env = np.exp(-6.9 * t / t60)
        if buzz and k > 4:
            env = env + buzz * .5 * np.exp(-6.9 * t / (d * .6)) * np.clip(t / .06, 0, 1)
        out += a * env * np.sin(ph * k * np.sqrt(1 + 6e-5 * k * k) + rng.uniform(0, .5))
    out *= np.clip(t / .0008, 0, 1)
    out[:secs(.02)] += burst(rng, secs(.02), .003, 900, 6500) * .35 * bright
    return out / np.max(np.abs(out))
