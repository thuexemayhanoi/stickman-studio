"""Tiếng động 001–021: lán thợ và nhà máy Thế chiến I, cùng vài âm dùng chung. Tổng hợp hoàn toàn bằng mã."""
import numpy as np

from historical.audio import dsp
from historical.audio.foley import (bed, bubble, burst, cough, creak, crowd_walk, far, grit, gust, hit, lobe, metal, modal,
                                    paper_snaps, place, secs, shaped, shot, shower, step, walk, whistle, wood)

SR = dsp.SR


@bed('HC-SFX-001', 'Mưa trên mái tôn', 'WW1', -33., 'lán gỗ lợp tôn 1914–1918, nghe từ trong nhà', tags=('mưa', 'nền'))
def rain_tin(rng, n):
    drop = []
    for _ in range(30):                         # mỗi biến thể là một chỗ khác trên tấm tôn
        f, d, a = metal(rng, rng.uniform(380, 1900), 9, rng.uniform(.012, .038))
        x = hit(rng, .12, f, d, a, .9, 1800, 11000, .7)
        drop.append(x / np.sqrt(np.sum(x ** 2)))
    env = .75 + .25 * gust(rng, n, .25)
    near = shower(rng, n, 230, drop, .8, .95, env)
    mist = shower(rng, n, 2600, [dsp.lp(x, 5200) for x in drop[:6]], .5, 1, env)
    roar = np.stack([dsp.bp(dsp.noise(rng, n, -3), 220, 5200) for _ in 'LR'], 1) * env[:, None]
    gutter = [bubble(rng, rng.uniform(450, 1900), rng.uniform(.015, .04)) for _ in range(24)]
    run = shower(rng, n, 16, gutter, .7, .5)    # máng nước chảy một bên
    k = near.std()
    return near + mist * .55 * k / mist.std() + roar * .40 * k / roar.std() + run * .22 * k / run.std()


@bed('HC-SFX-002', 'Gió lùa khe ván', 'WW1', -35., 'vách ván ghép hở của lán tạm', tags=('gió', 'nền'))
def wind_boards(rng, n):
    g = gust(rng, n, .30, .12)
    out = np.stack([dsp.bp(dsp.noise(rng, n, -4), 70, 700) for _ in 'LR'], 1) * g[:, None] * .8
    for base, w, p, a in ((520, 38, -.6, .26), (860, 30, .5, .20), (1390, 46, .1, .10)):
        f = base * (1 + .16 * (g - g.mean()) + .025 * dsp.wander(rng, n, 2))
        out += dsp.pan(whistle(rng, n, f, w) * np.clip(g - .25, 0, None) ** 2.0 * a, p)
    for _ in range(max(1, int(n / SR / 6))):    # ván cựa mình
        dsp.add(out, dsp.pan(creak(rng, rng.uniform(.3, .6), 24, 46, 340) * .10, rng.uniform(-.8, .8)), rng.integers(0, n))
    return dsp.space(out, 'hut', -20)[:n]


@bed('HC-SFX-003', 'Bếp than lách tách', 'WW1', -38., 'bếp than bằng gang trong lán', tags=('lửa', 'nền'))
def coal_stove(rng, n):
    pops = [hit(rng, .05, rng.uniform(900, 5200, 4), rng.uniform(.004, .02, 4), None, 1.4, 900, 9000, rng.uniform(.4, 2))
            for _ in range(12)]
    act = np.clip(gust(rng, n, .8, .05) - .35, 0, None) ** 1.5 + .02
    crack = shower(rng, n, 26, pops, 1.25, .35, act / act.mean())
    breath = dsp.bp(dsp.noise(rng, n, -5), 45, 420) * (.7 + .3 * dsp.wander(rng, n, 3))
    iron = [hit(rng, .5, *metal(rng, rng.uniform(260, 420), 6, .35), .1, 500, 3000, 1) for _ in range(4)]
    tick = shower(rng, n, .5, iron, .6, .25)
    return dsp.space(crack + dsp.stereo(breath) * .35 * crack.std() / breath.std() + tick * .08, 'hut', -19)[:n]


@shot('HC-SFX-004', 'Ngòi bút cào giấy', 'WW1', -36., 'bút ngòi sắt chấm mực trên giấy thô', tags=('viết', 'giấy'))
def nib(rng):
    n = secs(3.5)
    raw = .8 * grit(rng, n, 1900, 2200, 9500) + .5 * dsp.bp(dsp.noise(rng, n, -1), 1500, 7000) + .35 * grit(rng, n, 700, 700, 2400)
    spans, t = [], .06
    ticks = []
    while t < 3.25:                             # chữ: 3–6 nét liền, rồi nhấc bút
        for _ in range(rng.integers(3, 7)):
            d = rng.uniform(.06, .17)
            spans.append((t, min(3.45, t + d), rng.uniform(.35, 1), rng.uniform(.3, .7)))
            t += d + rng.uniform(.005, .03)
            if t > 3.25:
                break
        ticks.append((min(3.4, t + rng.uniform(.08, .16)), hit(rng, .05, [700, 1500, 3100], [.02, .012, .006], None, .8, 1500, 9000, .6), .35, 0))
        t += rng.uniform(.13, .30)
    x = shaped(raw, spans) * .4
    board = dsp.bp(x, 180, 900) * 1.6           # mặt bàn rung theo
    return dsp.space(dsp.stereo(x + board) + place(n, ticks), 'narrator', -22)


@shot('HC-SFX-005', 'Gấp thư', 'WW1', -32., 'tờ giấy viết thư gấp tư', tags=('giấy',))
def fold(rng):
    n = secs(1.7)
    env = np.zeros(n)
    for t0, t1, g, a in ((.02, .50, .8, .5), (.52, .74, 1., .3), (.86, 1.28, .7, .5), (1.30, 1.55, 1., .25)):
        i, k = secs(t0), secs(t1 - t0)
        env[i:i + k] += g * lobe(k, a, 1.6)
    x = shower(rng, n, 1500, paper_snaps(rng), 1.1, .4, env)
    air = np.stack([dsp.bp(dsp.noise(rng, n, -2), 350, 6500) for _ in 'LR'], 1) * env[:, None] ** 1.4
    press = shaped(dsp.bp(dsp.noise(rng, n, -1), 1800, 8000), [(.54, .72, 1, .4), (1.32, 1.52, 1, .4)])   # miết nếp
    thumb = place(n, [(t, burst(rng, secs(.1), .012, 90, 600, .002, -3), 1, 0) for t in (.53, 1.31)])
    s = x.std()
    return x + air * .7 * s / air.std() + dsp.stereo(press) * .5 * s / press.std() + thumb * 4 * s


@shot('HC-SFX-006', 'Xé phong bì', 'WW1', -30., 'phong bì giấy thô dán hồ', tags=('giấy',))
def tear(rng):
    n = secs(1.35)
    env = np.zeros(n)
    a, b = secs(.30), secs(1.02)
    u = np.linspace(0, 1, b - a)
    env[a:b] = (.35 + .65 * u) * (.65 + .35 * np.sign(np.sin(2 * np.pi * (5 + 6 * u) * u)))   # xé từng đoạn ngắn
    env[secs(.02):secs(.24)] += .35 * lobe(secs(.24) - secs(.02), .5)
    env = np.clip(dsp.smooth(env, 5), 0, None)
    fibres = [hit(rng, .008, rng.uniform(1500, 9500, 3), rng.uniform(.001, .004, 3), None, 1, 2000, 14000, .3) for _ in range(12)]
    rip = shower(rng, n, 4200, fibres, .9, .25, env)
    body = dsp.bp(dsp.noise(rng, n, -1), 500, 3400) * env ** 1.5
    out = rip + dsp.stereo(body) * .8 * rip.std() / body.std()
    flap = shower(rng, n, 500, paper_snaps(rng), 1, .5, np.where(np.arange(n) > b, np.exp(-(np.arange(n) - b) / SR / .06), 0))
    return out + flap * 1.2


@shot('HC-SFX-007', 'Dấu cộp', 'WW1', -23., 'dấu cán gỗ mặt cao su, bàn gỗ', tags=('dấu', 'giấy'))
def stamp(rng):
    n = secs(1.25)
    f, d, a = wood(rng, 235, 7, .11)
    pad = burst(rng, secs(.12), .014, 70, 900, .003, -3) + .5 * modal(rng, secs(.12), [130, 210], .05)
    ev = [(.06, pad, .40, .15), (.20, whistle(rng, secs(.05), np.full(secs(.05), 900.), 500) * lobe(secs(.05), .3), .02, .15)]
    down = hit(rng, .5, f, d, a, .8, 700, 6500, 1.6, soft=.6)
    ev += [(.55, down, 1., 0), (.55, modal(rng, secs(.5), [63, 96, 148], [.22, .17, .12], [1, .8, .5]), 1.0, 0),
           (.552, burst(rng, secs(.08), .008, 1200, 9000), .8, 0),
           (.82, burst(rng, secs(.1), .02, 900, 6000, .006), .10, .05)]            # nhấc dấu khỏi giấy
    rattle = [(.55 + rng.uniform(.03, .12), hit(rng, .1, *metal(rng, 2300, 5, .06), .3), rng.uniform(.02, .05), rng.uniform(-.5, .5)) for _ in range(4)]
    return dsp.space(place(n, ev + rattle), 'office', -17)


@shot('HC-SFX-008', 'Ho khan', 'WW1', -25., 'ho lạnh, một người đàn ông', tags=('người',))
def dry_cough(rng):
    n = secs(1.9)
    f0 = rng.uniform(125, 160)
    ev = [(0.03, cough(rng, f0, 1.), 1., 0), (.40, cough(rng, f0 * .95, .99, .8), .75, 0), (.95, cough(rng, f0 * .9, 1.01, .7), .55, .03)]
    k = secs(.42)
    ev.append((1.36, dsp.bp(dsp.noise(rng, k, -2), 500, 3200) * lobe(k, .4, 2), .035, 0))      # hít lại
    return dsp.space(place(n, ev), 'hut', -14)


@bed('HC-SFX-009', 'Lán đêm có người ngủ', 'WW1', -39., 'lán ở tập thể ban đêm', base=20., tags=('người', 'nền'))
def dorm_night(rng, n):
    dur = n / SR
    out = np.stack([dsp.bp(dsp.noise(rng, n, -5), 40, 300) for _ in 'LR'], 1) * .004
    for p, period, f, loud in ((-.7, 4.1, 520, .9), (.55, 4.9, 430, .7), (.15, 3.6, 610, .45), (-.25, 5.3, 380, .6)):
        t = rng.uniform(0, 2)
        snore = rng.random() < .5
        while t < dur - 3:
            a, b = secs(period * .36), secs(period * .42)
            inh = dsp.bp(dsp.noise(rng, a, -2), f, f * 5) * lobe(a, .55, 1.6) * .05
            if snore:                           # ngáy nhẹ: xung chậm qua khoang mũi
                rate = 34 + 5 * dsp.wander(rng, a, 6)
                ph = np.cumsum(rate) / SR
                tr = np.zeros(a)
                tr[np.flatnonzero(np.diff(np.floor(ph)) > 0)] = 1
                rasp = np.convolve(tr, modal(rng, secs(.05), [240, 610, 1150], [.03, .02, .012], [1, .6, .25]))[:a]
                inh += rasp * lobe(a, .6, 2) * .10
            exh = dsp.bp(dsp.noise(rng, b, -3), f * .7, f * 3.2) * lobe(b, .25, 1.4) * .055
            for q, x in ((t, inh), (t + period * .42, exh)):
                dsp.add(out, dsp.pan(dsp.lp(x, 3200) * loud, p), secs(q))
            t += period * rng.uniform(.94, 1.08)
    for _ in range(max(1, int(dur / 7))):       # ván giường
        dsp.add(out, dsp.pan(creak(rng, rng.uniform(.25, .7), 18, 40, rng.uniform(260, 420)) * .05, rng.uniform(-.8, .8)), rng.integers(0, max(1, n - SR)))
    t = rng.uniform(3, 7)
    while t < dur - 2:                          # ho xa, thưa
        f0, p = rng.uniform(120, 170), rng.uniform(-.8, .8)
        for j in range(rng.integers(1, 4)):
            dsp.add(out, dsp.pan(dsp.lp(cough(rng, f0, rng.uniform(.95, 1.05)), 1700) * .5 * .8 ** j, p), secs(t + .42 * j))
        t += rng.uniform(8, 14)
    return dsp.space(out, 'hut', -10)[:n]


@shot('HC-SFX-010', 'Guốc gỗ trên ván', 'WW1', -28., 'guốc gỗ của thợ, sàn ván', tags=('bước chân', 'người'))
def clogs(rng):
    return dsp.space(crowd_walk(rng, 'clog', 4.2, 6), 'hut', -13)


@shot('HC-SFX-011', 'Tốp ủng lội bùn', 'WW1', -28., 'ủng da, sân bùn', tags=('bước chân', 'người'))
def boots_mud(rng):
    return dsp.space(crowd_walk(rng, 'mud', 4.4, 4, (.60, .74)), 'outdoor', -22)


@shot('HC-SFX-012', 'Còi tan ca xa', 'WW1', -29., 'còi hơi nhà máy đầu thế kỷ XX', tags=('nhà máy', 'còi'))
def shift_whistle(rng):
    n = secs(4.0)
    t = np.arange(n) / SR
    press = np.interp(t, [0, .25, .5, 2.7, 3.3, 4], [0, .75, 1, 1, .35, 0])
    pitch = 1 - .10 * (1 - press) + .004 * dsp.wander(rng, n, 6)
    x = np.zeros(n)
    for f, a in ((392, 1), (494, .85), (587, .75)):     # ba ống
        ph = 2 * np.pi * np.cumsum(f * pitch) / SR
        x += a * (np.sin(ph) + .35 * np.sin(2 * ph + 1) + .12 * np.sin(3 * ph))
        x += .5 * whistle(rng, n, f * pitch, 24)
    steam = dsp.bp(dsp.noise(rng, n, -1), 700, 6000)
    x = x * press ** 1.3 * .3 + steam * press * .16
    return far(np.concatenate([x, np.zeros(secs(1))]), 1500, 'hall', -7)


@bed('HC-SFX-013', 'Máy dập nhịp đều', 'WW1', -31., 'máy dập chạy dây cu-roa, một nhịp 1,5 s', base=15., tags=('nhà máy', 'nền'))
def press_loop(rng, n):
    dur, out = n / SR, np.zeros((n, 2))
    t = np.arange(n) / SR
    motor = sum(a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f, a in ((48, 1), (96, .5), (144.4, .3), (193, .15)))
    motor *= .8 + .2 * np.sin(2 * np.pi * 2 / 1.5 * t)
    out += dsp.stereo(motor * .035)
    for i in range(int(dur / 1.5) + 1):
        a = i * 1.5 + rng.normal(0, .006)
        g = rng.uniform(.9, 1.05)
        slam = modal(rng, secs(.7), [54, 83, 127, 171], [.35, .28, .2, .14], [1, .8, .6, .4], bend=.4)
        plate = hit(rng, .7, *metal(rng, 340, 10, .42), .9, 900, 8000, 2.5)
        chute = [hit(rng, .3, *metal(rng, rng.uniform(1100, 2300), 6, .16), .5) for _ in range(3)]
        ev = [(a, slam, .75 * g, 0), (a + .004, plate, .42 * g, .1),
              (a + .34, burst(rng, secs(.35), .09, 1500, 9000, .01), .20 * g, -.2),        # xả hơi
              (a + .80, hit(rng, .3, *wood(rng, 310, 6, .1), .8, 600, 5000, 2), .30 * g, -.15),
              (a + .98, hit(rng, .3, *metal(rng, 760, 6, .12), .5), .14 * g, .25)]
        ev += [(a + .45 + .09 * j + rng.uniform(0, .03), c, .06 * g, .5) for j, c in enumerate(chute)]
        ev += [(a + .11 * j, hit(rng, .06, [1900, 3300, 5200], [.02, .012, .008], None, .6), .025, -.4) for j in range(13)]
        for q, x, gg, p in ev:
            if q >= 0:
                dsp.add(out, dsp.pan(x * gg, p), secs(q))
    return dsp.space(out, 'factory', -12)[:n]


@bed('HC-SFX-014', 'Trục dây cu-roa', 'WW1', -36., 'trục truyền động trên trần xưởng', tags=('nhà máy', 'nền'))
def line_shaft(rng, n):
    t = np.arange(n) / SR
    spin = 1 + .012 * dsp.wander(rng, n, .8)
    ph = 2 * np.pi * np.cumsum(spin) / SR
    hum = sum(a * np.sin(f * ph + rng.uniform(0, 6)) * (1 + .25 * np.sin(r * ph)) for f, a, r in
              ((27, .3, 1.1), (54, .55, 2.2), (81, .6, 1.1), (109, .55, 2.2), (218, .34, 3.3), (327, .15, 1.1)))
    whirr = dsp.bp(dsp.noise(rng, n, -3), 240, 1700) * (1 + .5 * np.sin(2.35 * ph))
    out = dsp.stereo(hum * .16) + np.stack([whirr, np.roll(whirr, 700)], 1) * .20
    at = 0.
    while at < n / SR:                          # mối nối dây đập vào bánh đà
        slap = burst(rng, secs(.12), .016, 180, 2600, .001, -2) + .3 * modal(rng, secs(.12), [140, 230], .05)
        dsp.add(out, dsp.pan(slap * rng.uniform(.18, .26), -.35), secs(at))
        at += .43 * rng.uniform(.985, 1.015)
    return dsp.space(dsp.lp(out, 3200), 'factory', -9)[:n]


@shot('HC-SFX-015', 'Hơi nước xả', 'WW1', -27., 'van xả hơi', tags=('nhà máy', 'hơi'))
def steam(rng):
    n = secs(2.3)
    t = np.arange(n) / SR
    e = np.interp(t, [0, .03, .09, .5, 1.5, 2.2, 2.3], [0, .5, 1, .8, .32, .04, 0]) * (1 + .13 * dsp.wander(rng, n, 25))
    x = np.stack([dsp.bp(dsp.noise(rng, n, 0), 1300, 13000) + .6 * dsp.bp(dsp.noise(rng, n, -3), 250, 1500) for _ in 'LR'], 1) * e[:, None]
    f = np.interp(t, [0, .3, 2.3], [3200, 2500, 1500])
    x += dsp.stereo(whistle(rng, n, f, 260) * e ** 2 * .35)
    valve = hit(rng, .3, *metal(rng, 820, 7, .12), .8)
    spit = [(1.55 + .13 * j + rng.uniform(0, .05), burst(rng, secs(.06), .014, 800, 7000), .5 * .7 ** j, 0) for j in range(4)]
    return dsp.space(x * .5 + place(n, [(0, valve, .5, 0), *spit]), 'factory', -19)


@shot('HC-SFX-016', 'Đoàn tàu hơi nước qua xa', 'WW1', -32., 'tàu hơi nước, nghe từ ngoài sân ga', tags=('tàu',))
def far_train(rng):
    dur = 11.
    n = secs(dur)
    t = np.arange(n) / SR
    near = np.exp(-((t - 5.6) / 2.7) ** 2)
    out = np.zeros((n, 2))
    at, k = .1, 0
    while at < dur - .4:
        g = near[secs(at)]
        chuff = burst(rng, secs(.24), .055, 90, 700 + 2300 * g, .012, -3)
        dsp.add(out, dsp.pan(chuff * (1.25 if k % 4 == 0 else .85) * (.10 + g), np.clip((at - 5.6) / 5, -.9, .9)), secs(at))
        at += .235 * rng.uniform(.97, 1.03)
        k += 1
    for q in np.arange(.4, dur - .5, .92):      # bánh qua mối ray
        g = near[secs(q)]
        for d in (0, .11):
            x = hit(rng, .25, *metal(rng, 410, 6, .12), .6, 500, 4000, 2)
            dsp.add(out, dsp.pan(x * .28 * (.05 + g), np.clip((q - 5.6) / 5, -.9, .9)), secs(q + d))
    rumble = dsp.lp(dsp.noise(rng, n, -6), 130) * (.08 + near) * .30
    w = secs(1.3)
    wt = np.arange(w) / SR
    toot = sum(a * np.sin(2 * np.pi * f * wt * (1 + .004 * np.sin(2 * np.pi * 5 * wt))) for f, a in ((466, 1), (622, .8), (740, .5)))
    toot = (toot * .4 + .35 * dsp.bp(dsp.noise(rng, w, -1), 500, 4000)) * np.interp(wt, [0, .12, .9, 1.3], [0, 1, .9, 0])
    out += dsp.stereo(rumble)
    dsp.add(out, dsp.pan(toot * .22, -.6), secs(1.5))
    return far(dsp.fade(out, .8, 1.6), 1900, 'outdoor', -12)


@shot('HC-SFX-017', 'Chuông nhà thờ xa', 'WW1', -32., 'chuông đồng làng quê Pháp', tags=('chuông',))
def church_bell(rng):
    n = secs(9.)
    r = np.array([.5, 1, 1.183, 1.506, 2., 2.514, 2.662, 3.011, 4.166, 5.43])
    d = np.array([9, 6.5, 5, 4, 3.4, 2.2, 2, 1.7, 1.1, .7])
    a = np.array([.55, .8, .75, .5, 1, .45, .4, .35, .25, .15])
    ev = []
    for i, q in enumerate((.02, 2.6, 5.2)):
        x = modal(rng, secs(6.5), 311 * r, d, a) + modal(rng, secs(6.5), 311 * r * 1.0021, d, a * .7)     # vân chuông
        x[:secs(.02)] += burst(rng, secs(.02), .004, 900, 5000) * 1.2
        ev.append((q, x, rng.uniform(.9, 1), -.25))
    x = place(n + SR, ev)[:n] * (1 + .12 * dsp.wander(rng, n, .7))[:, None]
    return dsp.fade(far(x, 1700, 'hall', -9), .003, 2.)


@bed('HC-SFX-018', 'Dột vào chậu thiếc', 'WW1', -36., 'chậu thiếc hứng nước dột', base=16., tags=('nước', 'nền'))
def leak(rng, n):
    out = np.zeros((n, 2))
    f, d, a = metal(rng, 640, 10, .34)
    at = .2
    while at < n / SR - .6:
        g = rng.uniform(.75, 1.05)
        tin = hit(rng, .5, f * rng.uniform(.995, 1.005), d, a * rng.uniform(.6, 1.2, len(a)), .5, 1500, 9000, .5)
        ev = [(at, tin, .55 * g), (at + rng.uniform(.012, .03), bubble(rng, rng.uniform(850, 1500), .06, .5), .5 * g)]
        ev += [(at + rng.uniform(.03, .14), bubble(rng, rng.uniform(1500, 3200), .02), .10 * g) for _ in range(3)]
        if rng.random() < .22:                  # giọt đôi
            ev.append((at + .19, tin * .5, .5))
        for q, x, gg in ev:
            dsp.add(out, dsp.pan(x * gg, .2), secs(q))
        at += rng.normal(1.32, .05)
    return dsp.space(out, 'hut', -13)[:n]


@shot('HC-SFX-019', 'Tuyết dưới chân', 'WW1', -30., 'tuyết khô mùa đông 1917', tags=('bước chân', 'tuyết'))
def snow(rng):
    return dsp.space(walk(rng, 'snow', np.arange(5) * .68 + .03, dur=3.7), 'outdoor', -26)


@bed('HC-SFX-020', 'Đồng hồ treo', 'ALL', -41., 'đồng hồ quả lắc thùng gỗ', base=12., tags=('đồng hồ', 'nền'))
def wall_clock(rng, n):
    out = np.zeros((n, 2))
    box = wood(rng, 205, 6, .13)
    fa, fb = rng.uniform(2300, 5200, 4), rng.uniform(1700, 4300, 4)
    for i in range(int(n / SR) + 1):
        fr = fa if i % 2 else fb
        x = .8 * hit(rng, .1, fr, [.016, .012, .009, .007], None, 1.1, 1800, 9000, .5) + 0
        ev = [(0, x, .55), (0, hit(rng, .3, box[0] * (1.06 if i % 2 else 1), box[1], box[2], .1, soft=1), .5 if i % 2 else .38),
              (.021, x, .16)]                   # con ngựa nảy lại
        for q, y, g in ev:
            dsp.add(out, dsp.pan(y * g * rng.uniform(.95, 1.05), -.1), secs(i + q) + SR // 4)
    return dsp.space(out, 'office', -14)[:n]


@bed('HC-SFX-021', 'Côn trùng đêm', 'ALL', -37., 'đêm ruộng, dế và cào cào', base=18., tags=('đêm', 'nền'))
def insects(rng, n):
    t = np.arange(n) / SR
    out = np.stack([dsp.bp(dsp.noise(rng, n, -2), 300, 3000) for _ in 'LR'], 1) * .005
    for _ in range(7):                          # dế: chùm 3–4 xung, mỗi con một nhịp
        f, rate, pulses, p = rng.uniform(4100, 5300), rng.uniform(1.4, 2.7), rng.integers(3, 5), rng.uniform(-.95, .95)
        pr, loud = rng.uniform(24, 32), rng.lognormal(-1.2, .55)
        u = (np.cumsum(1 + .04 * dsp.wander(rng, n, 1.5)) / SR * rate + rng.random()) % 1 / rate
        k = np.floor(u * pr)
        q = (u * pr) % 1
        e = np.where(k < pulses, np.sin(np.pi * np.clip(q / .62, 0, 1)) ** 1.5 * (.6 + .4 * k / pulses), 0)
        hush = np.clip(1.2 + dsp.wander(rng, n, .16), 0, 1)
        out += dsp.pan(np.sin(2 * np.pi * f * t + .4 * np.sin(2 * np.pi * pr * t)) * e * hush * loud * .11, p)
    for f, p in ((6350, -.5), (7150, .6)):      # tiếng rền liền hơi
        out += dsp.pan(np.sin(2 * np.pi * f * t) * (.5 + .5 * np.sin(2 * np.pi * 43 * t)) ** 2 * (.6 + .3 * dsp.wander(rng, n, .3)) * .010, p)
    at = rng.uniform(1, 3)
    while at < n / SR - 1:                      # con to xa xa
        k = secs(.09)
        for j in range(rng.integers(2, 5)):
            x = np.sin(2 * np.pi * 1180 * np.arange(k) / SR) * lobe(k, .3, 2)
            dsp.add(out, dsp.pan(x * .028, .35), secs(at + .17 * j))
        at += rng.uniform(3, 6)
    return dsp.space(out, 'outdoor', -20)[:n]
