"""Khối dựng tiếng động: vật rung theo mode, mưa hạt, ma sát, bước chân, đặt sự kiện vào không gian đôi."""
import numpy as np
from scipy import signal

from historical.core.registry import asset
from . import dsp

SR = dsp.SR


# ── đăng ký ──────────────────────────────────────────────────
def shot(id, name, era, level, basis, **k):
    """Tiếng rời: thân hàm (rng) -> mảng. `level` là LUFS lúc to nhất khi gain 0 (thoại ở -20)."""
    def wrap(fn):
        def run(rng, sr):
            if sr != SR:
                raise ValueError('SFX dựng ở 48 kHz')
            return tidy(fn(rng))
        run.__name__, run.__module__ = fn.__name__, fn.__module__
        return asset(id, name, era=era, basis=basis, level=level, qa='AUD-SFX', **k)(run)
    return wrap


def bed(id, name, era, level, basis, base=14., **k):
    """Âm nền: thân hàm (rng, n) -> mảng n mẫu, tự nối vòng liền mạch. `level` là LUFS cả đoạn."""
    def wrap(fn):
        def run(rng, sr, dur=base):
            if sr != SR:
                raise ValueError('SFX dựng ở 48 kHz')
            xf = .8
            x = dsp.hp(fn(rng, int((dur + xf) * SR) + SR // 4), 22)[SR // 4:]
            x = dsp.loop_seam(x, xf)
            return x / (np.max(np.abs(x)) + 1e-9) * .7
        run.__name__, run.__module__ = fn.__name__, fn.__module__
        return asset(id, name, era=era, basis=basis, level=level, loop=True, qa='AUD-SFX', **k)(run)
    return wrap


def tidy(x, peak=.8, tail=-62.):
    """Khử DC, cắt đuôi đã tắt, vuốt hai đầu, đưa đỉnh về `peak`."""
    x = dsp.hp(np.asarray(x, float), 22)
    m = np.max(np.abs(x), axis=1) if x.ndim > 1 else np.abs(x)
    on = np.flatnonzero(m > m.max() * dsp.undb(tail))
    x = x[:min(len(x), on[-1] + SR // 50)]
    x = np.pad(x, [(SR // 1000, 0)] + [(0, 0)] * (x.ndim - 1))      # 1 ms im trước va chạm
    x = dsp.fade(x, .002, min(.12, len(x) / SR / 4))
    return x / np.max(np.abs(x)) * peak


# ── hạt cơ bản ───────────────────────────────────────────────
def secs(t):
    return int(round(t * SR))


def modal(rng, n, freqs, t60, amps=None, bend=0.):
    """Tổng các mode tắt dần. t60 là số hoặc dãy theo mode; bend: cao độ tụt lúc đầu (tỉ lệ)."""
    t = np.arange(n) / SR
    freqs = np.asarray(freqs, float)
    t60 = np.broadcast_to(np.asarray(t60, float), freqs.shape)
    amps = np.ones(len(freqs)) if amps is None else np.asarray(amps, float)
    out = np.zeros(n)
    warp = t + (bend * .03 * (1 - np.exp(-t / .03)) if bend else 0)
    for f, d, a in zip(freqs, t60, amps):
        if f < SR * .45:
            k = min(n, int(d * 1.3 * SR) + 64)
            out[:k] += a * np.exp(-6.9 * t[:k] / d) * np.sin(2 * np.pi * f * warp[:k] + rng.uniform(-.4, .4))
    return out


def burst(rng, n, decay, lo, hi, attack=.0004, slope=0.):
    """Cụm nhiễu tắt dần trong dải lo–hi."""
    t = np.arange(n) / SR
    x = dsp.noise(rng, n + 256, slope)[:n] * np.exp(-t / decay) * np.clip(t / attack, 0, 1)
    return dsp.bp(x, lo, hi)


def hit(rng, dur, freqs, t60, amps=None, click=.3, lo=800, hi=9000, click_ms=1.2, soft=0., bend=0.):
    """Va chạm: mode của vật + tiếng chạm. soft (ms) làm mềm đầu va chạm."""
    n = secs(dur)
    body = modal(rng, n, freqs, t60, amps, bend)
    body /= np.max(np.abs(body)) + 1e-9
    c = burst(rng, n, click_ms / 1000, lo, hi)
    x = body + click * c / (np.max(np.abs(c)) + 1e-9)
    if soft:
        k = signal.windows.hann(max(3, int(soft / 1000 * SR)))
        x = signal.fftconvolve(x, k / k.sum(), 'full')[:n]
    return x


def bubble(rng, f, dur=.05, rise=.35):
    """Bọt nước: sin tắt dần, cao độ vút lên."""
    n = secs(dur)
    t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(f * (1 + rise * t / dur)) / SR
    return np.sin(ph) * np.exp(-5 * t / dur) * np.clip(t / .0008, 0, 1)


def shower(rng, n, rate, irs, spread=.9, width=.9, env=None):
    """Mưa hạt: rải ngẫu nhiên các biến thể `irs` với `rate` hạt mỗi giây, độ to phân bố lệch, pan rộng."""
    out = np.zeros((n, 2))
    for ir in irs:
        k = rng.poisson(rate / len(irs) * n / SR)
        if env is None:
            at = rng.integers(0, n, k)
        else:
            c = np.cumsum(np.maximum(env, 0))
            at = np.searchsorted(c, rng.random(rng.poisson(rate / len(irs) * c[-1] / SR)) * c[-1])
        train = np.zeros(n)
        np.add.at(train, np.minimum(at, n - 1), rng.lognormal(0, spread, len(at)) * rng.choice([-1, 1], len(at)))
        y = signal.fftconvolve(train, ir)[:n]
        out += dsp.pan(y, rng.uniform(-width, width))
    return out


def place(n, events, width=None):
    """events: [(giây, mảng, gain, pan)] -> đôi."""
    out = np.zeros((n, 2))
    for t, x, g, p in events:
        dsp.add(out, dsp.pan(x * g, p), secs(t))
    return out


def gust(rng, n, rate=.35, floor=.25):
    """Đường bao gió: dương, có lúc lặng có lúc dồn."""
    e = np.clip(.5 + .42 * dsp.wander(rng, n, rate) + .14 * dsp.wander(rng, n, rate * 5), 0, None)
    return floor + (1 - floor) * e ** 1.4


def whistle(rng, n, freq, width):
    """Nhiễu dải hẹp chạy theo đường tần số `freq` (Hz, mảng), bề rộng `width` Hz."""
    z = dsp.lp(rng.standard_normal((n, 2)), width, 2)
    ph = 2 * np.pi * np.cumsum(freq) / SR
    y = z[:, 0] * np.cos(ph) + z[:, 1] * np.sin(ph)
    return y / (np.std(y) + 1e-9)


def grit(rng, n, rate, lo, hi):
    """Ma sát có hạt: nhiễu dải lo–hi nhân với xung thưa dày thất thường, nghe sần chứ không xì."""
    train = np.zeros(n)
    k = rng.poisson(rate * n / SR)
    np.add.at(train, rng.integers(0, n, k), rng.lognormal(0, .7, k))
    env = signal.fftconvolve(train, np.exp(-np.arange(secs(.012)) / SR / .0022))[:n]
    x = dsp.bp(dsp.noise(rng, n), lo, hi) * env
    return x / (np.std(x) + 1e-9)


def lobe(n, a=.3, sharp=1.5):
    """Bao hình đồi, đỉnh ở tỉ lệ a."""
    u = np.linspace(0, 1, n)
    y = np.where(u < a, u / a, (1 - u) / (1 - a))
    return np.sin(np.clip(y, 0, 1) * np.pi / 2) ** sharp


def shaped(x, spans):
    """Nhân x với các đồi [(t0, t1, gain, đỉnh)]."""
    e = np.zeros(len(x))
    for t0, t1, g, a in spans:
        i, k = secs(t0), secs(t1 - t0)
        k = min(k, len(x) - i)
        e[i:i + k] = np.maximum(e[i:i + k], g * lobe(k, a))
    return x * (e[:, None] if x.ndim > 1 else e)


# ── nhóm hạt có sẵn ──────────────────────────────────────────
def paper_snaps(rng, k=10):
    """Tiếng tách cực nhỏ của sợi giấy."""
    return [hit(rng, .012, rng.uniform(900, 8500, 4), rng.uniform(.002, .007, 4), rng.uniform(.3, 1, 4), click=.8,
                lo=1500, hi=12000, click_ms=.4) for _ in range(k)]


def wood(rng, base, n_modes=7, t=.08):
    """Bộ mode gỗ tắt nhanh quanh tần số `base`."""
    r = np.array([1, 1.62, 2.41, 3.3, 4.6, 6.1, 8.0, 10.3])[:n_modes] * rng.uniform(.94, 1.06, n_modes)
    return base * r, t / r ** .55, 1 / r ** .75


def metal(rng, base, n_modes=9, t=.5):
    """Bộ mode kim loại mỏng: lệch hài, ngân lâu."""
    r = np.sort(np.concatenate([[1], 1 + rng.uniform(.3, 7.5, n_modes - 1)]))
    return base * r, t / r ** .4, rng.uniform(.35, 1, n_modes) / r ** .4


def step(rng, kind, weight=1.):
    """Một bước chân gần: gót rồi mũi."""
    n = secs(.55)
    gap = rng.uniform(.055, .10)
    out = np.zeros(n)

    def put(x, t, g):
        dsp.add(out, x * g, secs(t))
    if kind == 'earth':
        for t, g in ((0, 1), (gap, .55)):
            put(burst(rng, secs(.16), .018, 60, 420, .003, -3), t, 1.3 * g)
            put(modal(rng, secs(.2), [58, 92, 140], [.09, .07, .05], [1, .6, .3]), t, .9 * g * weight)
            put(dsp.bp(grit(rng, secs(.14), 900, 700, 5200) * lobe(secs(.14), .2), 700, 5200), t + .006, .05 * g)
    elif kind == 'wood':
        for t, g in ((0, 1), (gap, .6)):
            f, d, a = wood(rng, rng.uniform(190, 260), 6, .10)
            put(hit(rng, .3, f, d, a, .35, 500, 5000, 1.5, soft=1.2), t, .8 * g)
            put(modal(rng, secs(.3), [72, 118], [.16, .11], [1, .6]), t, .8 * g * weight)
        if rng.random() < .5:                                  # ván kêu
            put(creak(rng, .28, 55, 80, 520) * .10, gap + .05, 1)
    elif kind == 'stone':
        for t, g in ((0, 1), (gap, .65)):
            f = rng.uniform(850, 1500)
            put(hit(rng, .12, [f, f * 1.9, f * 3.1, f * 4.4], [.03, .02, .014, .01], [1, .7, .5, .4], .9, 1200, 9000, 1.0), t, .5 * g)
            put(burst(rng, secs(.1), .010, 80, 700, .001, -2), t, .8 * g * weight)
            put(grit(rng, secs(.09), 1500, 2000, 9000) * lobe(secs(.09), .15), t + .01, .025 * g)
    elif kind == 'clog':
        for t, g in ((0, 1), (rng.uniform(.025, .05), .7)):
            f, d, a = wood(rng, rng.uniform(420, 720), 7, .07)
            put(hit(rng, .2, f, d, a, .8, 1200, 8000, 1.0), t, .9 * g)
            put(modal(rng, secs(.3), [84, 131, 205], [.18, .13, .09], [1, .7, .5]), t, .7 * g)
    elif kind == 'snow':
        k = secs(.40)
        crush = [hit(rng, .02, rng.uniform(700, 5200, 5), rng.uniform(.004, .014, 5), None, .5, 800, 7000, .8) for _ in range(6)]
        env = np.zeros(n)
        for t, w, g in ((0, .26, 1), (rng.uniform(.10, .14), .28, .75)):
            env[secs(t):secs(t) + secs(w)] += g * lobe(secs(w), .22, 1.8)
        put(dsp.mono(shower(rng, n, 2600, crush, .8, 0, env)), 0, .16)
        put(dsp.bp(dsp.noise(rng, n, -2), 500, 3800) * env, 0, .12)
        put(whistle(rng, k, np.linspace(1250, 850, k) * rng.uniform(.9, 1.1), 90) * lobe(k, .5, 3), 0, .035)
        put(burst(rng, secs(.12), .02, 50, 260, .004, -3), 0, .7 * weight)
    elif kind == 'mud':
        for t, g in ((0, 1), (gap, .5)):
            put(burst(rng, secs(.2), .035, 110, 950, .006, -4), t, 1.4 * g)
            put(modal(rng, secs(.2), [52, 81], [.09, .06], [1, .6]), t, .8 * g * weight)
        for _ in range(rng.integers(5, 10)):
            put(bubble(rng, rng.uniform(320, 1300), rng.uniform(.02, .05), rng.uniform(.3, 1)), rng.uniform(.02, .2), rng.uniform(.05, .2))
        k = secs(.13)                                           # bùn nhả chân ra
        put(whistle(rng, k, np.linspace(260, 780, k), 160) * lobe(k, .7, 2), rng.uniform(.26, .34), .16)
    elif kind == 'straw':
        k = secs(rng.uniform(.18, .30))
        put(dsp.bp(dsp.noise(rng, k, -3), 350, 4200) * lobe(k, .45, 1.3), 0, .28)
        put(grit(rng, k, 700, 1500, 7500) * lobe(k, .4, 1.5), 0, .10)
        put(burst(rng, secs(.1), .016, 60, 330, .005, -3), .02, .45 * weight)
    else:
        raise ValueError(kind)
    return out


def walk(rng, kind, times, pans=None, gains=None, dur=None):
    n = secs(dur or times[-1] + .7)
    ev = []
    for i, t in enumerate(times):
        ev.append((t + rng.normal(0, .008), step(rng, kind, rng.uniform(.8, 1.1)),
                   (gains[i] if gains is not None else 1) * rng.uniform(.8, 1.1),
                   (pans[i] if pans is not None else 0) + (.12 if i % 2 else -.12)))
    return place(n, ev)


def crowd_walk(rng, kind, dur, people, period=(.5, .64), width=.85, ragged=.03):
    """Nhiều người, mỗi người một nhịp, một chỗ đứng, một khoảng cách."""
    ev = []
    for _ in range(people):
        p, t, pan, far = rng.uniform(*period), rng.uniform(0, .6), rng.uniform(-width, width), rng.uniform(.35, 1)
        drift = rng.uniform(-.12, .12)
        while t < dur - .5:
            x = step(rng, kind, rng.uniform(.7, 1.1))
            ev.append((max(0, t), dsp.lp(x, 2500 + 9000 * far) if far < .8 else x, far * rng.uniform(.6, 1.1),
                       np.clip(pan + drift * t, -1, 1)))
            t += p + rng.normal(0, ragged)
    return place(secs(dur), ev)


def creak(rng, dur, r0, r1, base, wet=1.):
    """Kẽo kẹt: xung dính–trượt tăng giảm nhịp kích các mode gỗ."""
    n = secs(dur)
    rate = np.interp(np.linspace(0, 1, n), [0, .35, .7, 1], [r0, r1, r1 * .8, r0 * .7]) * (1 + .10 * dsp.wander(rng, n, 14))
    ph = np.cumsum(rate) / SR
    train = np.zeros(n)
    at = np.flatnonzero(np.diff(np.floor(ph)) > 0)
    train[at] = rng.uniform(.5, 1, len(at))
    f = base * np.array([1, 1.47, 2.2, 3.1, 4.7]) * rng.uniform(.95, 1.05, 5)
    ir = modal(rng, secs(.08), f, [.035, .03, .022, .016, .01], [1, .8, .7, .4, .25])
    x = signal.fftconvolve(train, ir)[:n] * lobe(n, .4, .8)
    return x / (np.max(np.abs(x)) + 1e-9)


def cough(rng, f0=150., tract=1., hard=1.):
    """Một tiếng ho: bật hơi, luồng hơi, rồi đoạn thanh đới rung ngắn."""
    n = secs(.42)
    t = np.arange(n) / SR
    air = dsp.noise(rng, n, -2)
    pop = np.exp(-t / .028) * np.clip(t / .0025, 0, 1)
    flow = .42 * np.exp(-((t - .10) / .07) ** 2)
    pitch = f0 * (1.25 - .9 * t) * (1 + .03 * dsp.wander(rng, n, 30))
    ph = np.cumsum(pitch) / SR
    pulse = signal.sawtooth(2 * np.pi * ph, .12) * np.exp(-((t - .20) / .065) ** 2)
    src = air * (pop * 1.5 * hard + flow) + .55 * pulse * (1 + .5 * air * .4)
    out = .12 * dsp.bp(src, 200, 7500)
    for f, q, g in ((560, 4, 1.), (1350, 6, .75), (2550, 7, .5), (3600, 7, .22)):
        b, a = signal.iirpeak(f * tract, q, fs=SR)
        out += g * signal.lfilter(b, a, src)
    return out


def chatter(rng, n, pool, rest=.8):
    """Một người nói vu vơ: mẩu câu ngắn lấy ngẫu nhiên từ `pool`, lệch cao độ, nghỉ chừng `rest` giây."""
    out, at, k = np.zeros(n), -rng.integers(0, SR), rng.uniform(.92, 1.08)
    while at < n:
        x = pool[int(rng.integers(len(pool)))]
        a = int(rng.uniform(0, .6) * len(x))
        x = x[a:a + secs(rng.uniform(.7, 2.6))]
        x = np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x)
        x = dsp.fade(x, .05, .08) * rng.uniform(.6, 1.1)
        if at < 0:
            x, at = x[-at:], 0
        dsp.add(out, x, at)
        at += len(x) + secs(rng.exponential(rest) + .1)
    return out


def far(x, cutoff, space='outdoor', wet=None):
    """Đẩy ra xa: mất cao tần, thêm vọng."""
    return dsp.space(dsp.lp(x, cutoff, 2), space, wet)
