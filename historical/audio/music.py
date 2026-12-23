"""Nhạc nguyên bản: bản nhạc viết bằng chữ trong historical/assets/mus, dựng bằng nhạc cụ tự tổng hợp và FluidR3_GM (MIT).

    render('HC-MUS-001', 48000, dur=None) -> float32 (n, 2)

Có `dur` thì bản nhạc tự chọn số câu giữa và co giãn nhịp để câu kết rơi đúng cuối, không cắt ngang và không lặp y nguyên.

Bản nhạc là dict: bpm, meter, room, voices {bè: (nhạc cụ, dB, pan, vang dB)}, intro, body [câu...], end.
Mỗi câu: bars, chords (một hợp âm mỗi ô), parts {bè: chuỗi nốt hoặc tên mẫu đệm}, dyn 0..1.
Nốt: `A4:1.5` cao độ:số phách, `D3+A3:4` nhiều nốt, `r:1` nghỉ, `|` vạch ô nhịp. Đuôi: `~` luyến từ nốt trước, `v` rung sâu,
`h` bồi âm, `!` nhấn, `-` khẽ, `'` ngắt tiếng. Trống: `o` giữa mặt, `x` gần vành, `k` gõ tang.
"""
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

from historical.core import registry
from . import dsp

SR = dsp.SR
SF2 = Path('/usr/share/sounds/sf2/FluidR3_GM.sf2')
CACHE = Path(os.environ.get('HC_CACHE', registry.ROOT.parent / 'out/hc_cache')) / 'mus'
TOOLS = b''.join(hashlib.sha256(Path(__file__).with_name(t).read_bytes()).digest() for t in ('music.py', 'dsp.py'))
SEMI = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
QUAL = {'': (0, 4, 7), 'm': (0, 3, 7), '5': (0, 7, 12), 'sus2': (0, 2, 7), 'sus4': (0, 5, 7), 'm7': (0, 3, 7, 10),
        'maj7': (0, 4, 7, 11), 'add9': (0, 4, 7, 14), 'madd9': (0, 3, 7, 14), '6': (0, 4, 7, 9), '7': (0, 4, 7, 10)}
TOKEN = re.compile(r"((?:[A-G][#b]?\d)(?:\+[A-G][#b]?\d)*|[roxk]):([\d.]+)([~vh!'\-]*)$")
# mẫu đệm: (phách, vai, lực, dài). Vai: b bè trầm, c cả hợp âm, 1 2 3 từng nốt, 5 quãng năm trên bè trầm
PATTERNS = {
    'hold': [(0, 'c', .8, 9)], 'root': [(0, 'b', .8, 9)], 'fifth': [(0, 'b', .8, 9), (0, '5', .6, 9)],
    'rock3': [(0, 'b', .9, 2.6), (1, 'c', .52, 1), (2, 'c', .44, 1)],
    'arp3': [(0, 'b', .9, 3), (.5, '1', .5, 2), (1, '2', .6, 2), (1.5, '3', .62, 1.5), (2, '2', .5, 1), (2.5, '1', .42, .6)],
    'arp4': [(0, 'b', .9, 4), (1, '1', .5, 2), (1.5, '2', .55, 2), (2, '3', .66, 2), (3, '2', .5, 1), (3.5, '1', .4, .7)],
    'thin4': [(0, 'b', .8, 4), (1.5, '2', .45, 2.4), (2.5, '3', .5, 1.6)],
    'late4': [(0, 'b', .75, 4), (2, 'c', .42, 2)],
    'push4': [(0, 'b', .9, 1), (1, 'b', .5, .8), (2, 'b', .72, 1), (3, 'b', .5, .8)],
    'tick8': [(i / 2, 'b', .85 if i % 4 == 0 else .5 if i % 2 == 0 else .36, .45) for i in range(8)],
}
GM = {'piano': 0, 'celesta': 8, 'marimba': 12, 'reed': 20, 'guitar': 24, 'bass': 32, 'violin': 40, 'cello': 42, 'contra': 43,
      'harp': 46, 'strings': 49, 'choir': 52, 'oboe': 68, 'clarinet': 71}
BOWED = {'reed', 'violin', 'cello', 'contra', 'strings', 'choir', 'oboe', 'clarinet'}
TONE = {'piano': [('hp', 45), ('high', 2600, -9, .7)], 'strings': [('hp', 60), ('high', 5000, -4, .7)], 'reed': [('hp', 70), ('high', 2200, -8, .7)],
        'marimba': [('high', 3000, -4, .7)], 'cello': [('hp', 50), ('high', 4500, -3, .7)], 'celesta': [('high', 4000, -5, .7)],
        'violin': [('hp', 160), ('high', 5000, -5, .7)], 'clarinet': [('high', 4500, -4, .7)], 'oboe': [('high', 4000, -4, .7)]}


# ── đọc bản nhạc ─────────────────────────────────────────────
def midi(name):
    m = re.match(r'([A-G])([#b]?)(\d)$', name)
    return 12 * (int(m[3]) + 1) + SEMI[m[1]] + {'#': 1, 'b': -1, '': 0}[m[2]]


def chord(name):
    top, _, bass = name.partition('/')
    m = re.match(r'([A-G][#b]?)(.*)$', top)
    root = midi(m[1] + '0') % 12
    return root, [(root + i) % 12 for i in QUAL[m[2]]], midi((bass or m[1]) + '0') % 12


def read(text, beats, where=''):
    """Chuỗi nốt -> [(phách, dài, [cao độ] hoặc ký hiệu trống, cờ)]."""
    out, t = [], 0.
    for tok in text.replace('|', ' ').split():
        m = TOKEN.match(tok)
        if not m:
            raise ValueError(f'{where}: không đọc được "{tok}"')
        d = float(m[2])
        if m[1] != 'r':
            out.append((t, d, m[1] if m[1] in 'oxk' else [midi(p) for p in m[1].split('+')], m[3]))
        t += d
    if abs(t - beats) > 1e-6:
        raise ValueError(f'{where}: {t} phách, cần {beats}')
    return out


def comp(names, pattern, meter, low=43, center=60):
    """Đệm theo hợp âm: bè trầm quanh `low`, các nốt trên đi gần nhau nhất."""
    out, prev = [], center
    for bar, name in enumerate(names):
        root, tones, bass = chord(name)
        b = low + (bass - low) % 12
        up = sorted((p for pc in tones for p in range(center - 9, center + 12) if p % 12 == pc and p > b + 4), key=lambda p: abs(p - prev))[:3]
        up.sort()
        prev = np.mean(up)
        for at, what, v, d in PATTERNS[pattern] if isinstance(pattern, str) else pattern:
            if at >= meter:
                continue
            ps = {'b': [b], '5': [b + 7], 'c': up}.get(what) or [up[min(int(what), len(up)) - 1]]
            out.append((bar * meter + at, min(d, meter - at), ps, '', v))
    return out


def plan(p, dur):
    """Chọn dãy câu và tỉ lệ nhịp cho vừa `dur`. Trả (các câu, tỉ lệ nhịp, có câu kết hay không)."""
    beat = 60 / p['bpm']
    size = lambda s: s['bars'] * p['meter'] * beat
    body, ring = p['body'], p.get('ring', 3.5)
    if dur is None:
        return [p['intro'], *(body[i % len(body)] for i in range(p.get('natural', len(body)))), p['end']], 1., True
    for low, high in ((.84, 1.18), (.72, 1.36)):    # cue lỡ cỡ thì cho co giãn nhiều hơn một chút
        best = None
        for intro in (True, False):
            for k in range(0, 200):
                seq = ([p['intro']] if intro else []) + [body[i % len(body)] for i in range(k)] + [p['end']]
                t = sum(map(size, seq))
                r = (dur - min(ring, .18 * dur)) / t
                cost = abs(np.log(r)) + (0 if intro else .08) + (.25 if k == 0 else 0)
                if low <= r <= high and (best is None or cost < best[0]):
                    best = (cost, seq, r)
                if t > dur * 1.5:
                    break
        if best:
            return best[1], best[2], True
    seq = [p['intro'], *body]
    return seq, 1., False                       # cue quá ngắn: chơi từ đầu rồi buông


def echo(ev, rng):
    """Câu trở lại thì tay đàn nhắc khẽ một vài nốt, để lần sau không y như lần trước."""
    out = []
    for t, d, m, flag, v in ev:
        if d >= 1 and '~' not in flag and 'h' not in flag and rng.random() < .22:
            out += [(t, d / 2, m, flag, v), (t + d / 2, d / 2, m, flag.replace('!', '') + '-', v)]
        else:
            out.append((t, d, m, flag, v))
    return out


def schedule(p, dur, rng):
    """-> {bè: [(t, dài, cao độ, lực, cờ)]} tính bằng giây, và thời điểm hết nốt."""
    seq, ratio, closed = plan(p, dur)
    meter, base = p['meter'], 60 / p['bpm'] * ratio
    beats = [s['bars'] * meter for s in seq]
    total = sum(beats)
    # nhịp thở: trôi chậm, mỗi câu hơi dồn giữa và chùng cuối, câu kết chậm hẳn
    grid = np.arange(0, total + .25, .25)
    knots = rng.normal(0, 1, len(grid) // 8 + 4)
    slow = 1 + p.get('rubato', .035) * np.interp(np.arange(len(grid)) / 8, np.arange(len(knots)), knots)
    start = 0
    for s, b in zip(seq, beats):
        u = (grid - start) / b
        inside = (u >= 0) & (u < 1)
        slow[inside] *= 1 - .025 * np.sin(np.pi * u[inside]) + p.get('lean', .06) * np.clip(u[inside] - .86, 0, 1) / .14
        start += b
    if closed:
        last = min(beats[-1], 8)
        slow *= 1 + .30 * np.clip((grid - (total - last)) / last, 0, 1) ** 2
    clock = np.concatenate([[0], np.cumsum(slow[:-1] * .25 * base)])
    if closed and dur is not None:
        clock *= (dur - min(p.get('ring', 3.5), .18 * dur)) / clock[-1]

    def when(b):
        return float(np.interp(b, grid, clock))
    parts, at = {k: [] for k in p['voices']}, 0
    for i, (s, b) in enumerate(zip(seq, beats)):
        names = s.get('chords', '').split()
        turn = sum(q is s for q in seq[:i])     # lần thứ mấy câu này trở lại
        for who, what in s['parts'].items():
            where = f"{p.get('id', '')} câu {i} bè {who}"
            if isinstance(what, str) and ':' in what:
                ev = [(*e, None) for e in read(what, b, where)]
                if turn and p['voices'][who][0] in ('cam', 'go', 'bau', 'celesta', 'piano'):
                    ev = echo(ev, rng)
            else:
                if len(names) != s['bars']:
                    raise ValueError(f'{where}: {len(names)} hợp âm cho {s["bars"]} ô')
                ev = comp(names, what, meter, *p.get('registers', {}).get(who, (43, 60)))
            for t, d, pitch, flag, v in ev:
                arc = .70 + .30 * np.sin(np.pi * min(1, (t + .5) / b))
                pulse = 1. if t % meter < .01 else .90 if t % 1 < .01 else .82
                vel = (v or .78) * arc * pulse * s.get('dyn', .7) * (1 - .07 * min(turn, 2)) * rng.lognormal(0, .07)
                vel *= (1.25 if '!' in flag else 1) * (.62 if '-' in flag else 1)
                if turn and v and rng.random() < .10:
                    continue                    # lần trở lại bỏ bớt vài nốt đệm
                t0, t1 = when(at + t), when(at + t + d)
                jit = rng.normal(0, .011) + p.get('lag', {}).get(who, 0)
                for j, x in enumerate(pitch if isinstance(pitch, list) else [pitch]):
                    parts[who].append((max(0, t0 + jit + j * rng.uniform(.006, .022)), t1 - t0, x, float(np.clip(vel, .05, 1.2)), flag))
        at += b
    for v in parts.values():
        v.sort(key=lambda e: e[0])
    return parts, float(clock[-1]), closed


# ── nhạc cụ tự tổng hợp ──────────────────────────────────────
def hz(m):
    return 440 * 2 ** ((np.asarray(m, float) - 69) / 12)


def bend(n, marks, rng, scoop=0., vib=(.2, 5., .3), drift=.03):
    """Đường cao độ (midi) từ các mốc [(mẫu, cao độ, giây trượt)]; rung vào dần sau `vib[2]` giây mỗi nốt."""
    y = np.full(n, float(marks[0][1]))
    depth = np.zeros(n)
    t = np.arange(n) / SR
    for i, (a, m, g) in enumerate(marks):
        if i:
            k = max(2, int(g * SR))
            s = max(0, a - k // 2)
            y += (m - marks[i - 1][1]) * (.5 - .5 * np.cos(np.pi * np.clip((np.arange(n) - s) / k, 0, 1)))
        e = marks[i + 1][0] if i + 1 < len(marks) else n
        depth[a:e] = np.clip((t[a:e] - a / SR - vib[2]) / .35, 0, 1)
    if scoop:
        y -= scoop * np.exp(-t / .045)
    depth = np.clip(dsp.smooth(depth, 60), 0, 1)
    rate = vib[1] * (1 + .10 * dsp.wander(rng, n, .7))
    y += vib[0] * depth * np.sin(2 * np.pi * np.cumsum(rate) / SR)
    return y + drift * dsp.wander(rng, n, 1.1)


def chains(notes, hold):
    """Gộp nốt luyến `~` vào dây đang ngân. -> [(t, hết, [(t, cao độ)], lực, cờ)]"""
    out = []
    for t, d, m, v, flag in notes:
        if '~' in flag and out:
            out[-1][2].append((t, m))
            out[-1][1] = t + max(d, hold * .6)
        else:
            out.append([t, t + (d + .10 if "'" in flag else max(d, hold)), [(t, m)], v, flag])
    return out


def string(rng, n, mid, vel, *, part, t60, bright, inh, pos, harm=False):
    """Dây gảy bằng cộng bồi âm: mỗi bồi âm tắt một tốc độ, gảy mạnh thì sáng hơn."""
    f = hz(mid)
    ph = 2 * np.pi * np.cumsum(f) / SR
    t = np.arange(n) / SR
    f0 = float(f[0])
    out = np.zeros(n)
    cut = bright * (.55 + .75 * vel)
    for k in range(1, part + 1):
        fk = f0 * k * np.sqrt(1 + inh * k * k)
        if fk > 14000 or (harm and k % 2):
            continue
        a = np.sin(np.pi * k * pos) / k ** .9 / np.sqrt(1 + (fk / cut) ** 3)
        d = t60 * (110 / f0) ** .35 / (1 + .16 * (k - 1) ** 1.25)
        m = min(n, int(d * 1.15 * SR))
        out[:m] += a * np.sin(ph[:m] * k * np.sqrt(1 + inh * k * k) + rng.uniform(-.3, .3)) * np.exp(-6.9 * t[:m] / d)
    return out * np.clip(t / .0015, 0, 1)


def plucked(notes, n, rng, kind):
    """cam: đàn cầm. bau: đàn một dây. go: đàn thùng gỗ dây mềm."""
    cfg = {'cam': dict(part=26, t60=5.2, bright=2300, inh=1.4e-4, pos=.13), 'bau': dict(part=9, t60=4.6, bright=1500, inh=0, pos=.38),
           'go': dict(part=22, t60=3.2, bright=2700, inh=2.4e-4, pos=.21)}[kind]
    vib = {'cam': (.13, 4.6, .35), 'bau': (.34, 5.1, .30), 'go': (.03, 5, .5)}[kind]
    slide = {'cam': .20, 'bau': .26, 'go': .10}[kind]
    out = np.zeros((n, 2))
    runs = chains(notes, {'cam': 4.2, 'bau': 3.4, 'go': 2.8}[kind])
    for i, (t, end, marks, v, flag) in enumerate(runs):
        if kind == 'bau' and i + 1 < len(runs):
            end = min(end, runs[i + 1][0] + .05)
        a = int(t * SR)
        k = min(n - a, int((end - t) * SR))
        if k < 400:
            continue
        depth = vib if 'v' not in flag else (vib[0] * 2.4, vib[1], .16)
        mid = bend(k, [(int((q - t) * SR), m, slide) for q, m in marks], rng, vib=depth, drift=.015)
        x = string(rng, k, mid, v, harm='h' in flag, **cfg) * v ** 1.2
        if kind != 'bau':                       # ngón tay chạm dây và thùng đàn đáp lại
            z = min(k, SR // 5)
            u = np.arange(z) / SR
            tap = dsp.noise(rng, z + 64, -2)[:z] * np.exp(-u / .010)
            box = ((104, 1, .05), (212, .6, .035), (395, .3, .02)) if kind == 'go' else ((86, 1, .06), (171, .6, .04), (318, .3, .02))
            x[:z] += (.035 * dsp.lp(tap, 2600) + .06 * sum(g * np.sin(2 * np.pi * f * u) * np.exp(-u / d) for f, g, d in box)) * v
        if kind == 'cam':                       # tiếng miết trên dây tơ
            for q, _ in marks[1:]:
                s, w = int((q - t - .10) * SR), int(.22 * SR)
                if 0 <= s < k - w:
                    x[s:s + w] += dsp.bp(dsp.noise(rng, w, -1), 1400, 5200) * np.hanning(w) * .016 * v
        x = dsp.fade(x, 0, min(.12, k / SR / 3))
        dsp.add(out, dsp.pan(x, float(np.clip((marks[0][1] - 60) / 60, -.35, .35)) if kind != 'bau' else 0), a)
    return out


def breath(notes, n, rng, kind):
    """Hơi liền: kèn (dăm kép) và tiêu. Cả câu là một đường cao độ liên tục."""
    out, group, groups = np.zeros(n), [], []
    notes = [(e[0], e[1] - (.26 if e[1] > 1.4 and i + 1 < len(notes) and '~' not in notes[i + 1][4] else 0), *e[2:])
             for i, e in enumerate(notes)]      # nốt dài thì nhả sớm để lấy hơi
    for e in notes:
        if group and e[0] - (group[-1][0] + group[-1][1]) > .10:
            groups.append(group)
            group = []
        group.append(e)
    if group:
        groups.append(group)
    ken = kind == 'ken'
    for g in groups:
        t0 = g[0][0]
        rel = .22 if ken else .30
        k = min(int((g[-1][0] + g[-1][1] - t0 + rel) * SR), n - int(t0 * SR))
        if k < 4000:
            continue
        t = np.arange(k) / SR
        marks = [(int((e[0] - t0) * SR), e[2], .19 if '~' in e[4] else .045 if ken else .06) for e in g]
        deep = any('v' in e[4] for e in g)
        mid = bend(k, marks, rng, scoop=.7 if ken else .25,
                   vib=((.30 if deep else .20), 5.4, .28) if ken else ((.22 if deep else .13), 4.5, .40), drift=.05)
        env = np.zeros(k)
        for i, e in enumerate(g):
            a = marks[i][0]
            b = marks[i + 1][0] if i + 1 < len(g) else k
            u = np.arange(max(0, b - a)) / max(1, b - a)
            env[a:b] = e[3] * (.84 + .16 * np.sin(np.pi * u ** .8))
        env = np.clip(dsp.smooth(env, 70), 0, None)
        for i, e in enumerate(g[1:], 1):        # lấy lưỡi giữa hai nốt không luyến
            if '~' not in e[4]:
                env *= 1 - (.40 if ken else .28) * np.exp(-((t - marks[i][0] / SR) / .022) ** 2)
        env *= np.clip(t / (.055 if ken else .11), 0, 1) ** 1.3 * np.clip((k / SR - t) / rel, 0, 1) ** 1.5
        env = np.clip(env * (1 + .05 * dsp.wander(rng, k, 3)), 0, None)
        f = hz(mid)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.zeros(k)
        if ken:
            for h in range(1, 17):
                fh = f * h
                tone = .55 / (1 + (fh / 900) ** 2) + np.exp(-((fh - 1180) / 420) ** 2) + .55 * np.exp(-((fh - 2750) / 650) ** 2)
                x += tone * np.sin(h * ph + .7 * h) * env ** (1 + .07 * h) / h ** .35 * (fh < 9000)
            x += .05 * dsp.bp(dsp.noise(rng, k), 1200, 5500) * env * (1 + .8 * np.sin(ph))
        else:
            for h, a in enumerate((1, .40, .17, .07, .035), 1):
                x += a * np.sin(h * ph + .4 * h) * env ** (.9 + .35 * h)
            air = dsp.bp(dsp.noise(rng, k, -1), 700, 5200)
            x += air * (.030 * env ** .7 + .06 * np.exp(-t / .05) * g[0][3]) * np.clip(t / .01, 0, 1)
            z = dsp.lp(rng.standard_normal((k, 2)), 70, 2)
            narrow = z[:, 0] * np.cos(ph) + z[:, 1] * np.sin(ph)
            x += narrow / (np.std(narrow) + 1e-9) * env * .055
        dsp.add(out, x, int(t0 * SR))
    return dsp.stereo(out)


BELLS = {'chuong': ((.5, .45, 7), (1, 1, 5.5), (1.19, .55, 4), (1.51, .35, 3), (2.0, .7, 2.6), (2.53, .3, 1.8), (3.02, .22, 1.3), (4.17, .12, .8)),
         'tau': ((1, 1, 3.6), (1.52, .4, 2.4), (2.03, .55, 2.), (2.74, .35, 1.3), (3.9, .18, .8), (5.3, .10, .5)),
         'khanh': ((1, 1, 1.9), (2.71, .35, .9), (4.95, .16, .45), (7.6, .07, .2))}


def struck(notes, n, rng, kind):
    """trong: trống da nhỏ. dai: trống lớn. chuong: chuông đồng. tau: chuông tàu. khanh: khánh đá. may: nhịp máy."""
    out = np.zeros((n, 2))
    for t, d, m, v, flag in notes:
        a = int(t * SR)
        if kind in ('trong', 'dai'):
            f0 = (112 if kind == 'trong' else 58) * (1. if m == 'o' else 1.18)
            k = SR if kind == 'trong' else int(1.8 * SR)
            u = np.arange(k) / SR
            if m == 'k':
                x = sum(g * np.sin(2 * np.pi * f * u) * np.exp(-u / q) for f, g, q in ((610, 1, .018), (1130, .7, .012), (1900, .4, .008)))
                x = .55 * (x + .5 * dsp.noise(rng, k) * np.exp(-u / .002))
            else:
                w, low = u + .0105 * (1 - np.exp(-u / .03)), 1. if m == 'o' else .45
                x = sum(g * np.sin(2 * np.pi * f0 * r * w + rng.uniform(-.3, .3)) * np.exp(-u / q) for r, g, q in
                        ((1, low, .17), (1.59, .75, .10), (2.14, .6, .075), (2.65, .4, .055), (3.16, .3, .04), (4.1, .2, .025)))
                x = x * np.clip(u / (.0012 + .004 * (1 - min(v, 1))), 0, 1)
                x += dsp.bp(dsp.noise(rng, k), 250, 1400 + 3200 * v) * np.exp(-u / .007) * .5 * v
            p = .12
        elif kind == 'may':
            k = SR // 2
            u = np.arange(k) / SR
            f = {'o': 190, 'x': 420, 'k': 1650}[m]
            x = sum(g * np.sin(2 * np.pi * f * r * u + rng.uniform(0, 6)) * np.exp(-u / q) for r, g, q in ((1, 1, .05), (1.53, .7, .035), (2.71, .5, .02), (4.2, .3, .012)))
            x += .35 * dsp.bp(dsp.noise(rng, k), 900, 6000) * np.exp(-u / .006)
            p = {'o': 0, 'x': -.35, 'k': .4}[m]
        else:
            k = min(n - a, int(1.25 * BELLS[kind][0][2] * SR))
            if k < 100:
                continue
            u = np.arange(k) / SR
            x = sum(g * v ** (.25 * i) * np.sin(2 * np.pi * float(hz(m)) * r * (1 + det) * u + rng.uniform(0, 6)) * np.exp(-6.9 * u / q) * .6
                    for i, (r, g, q) in enumerate(BELLS[kind]) for det in (0, .0011 * rng.uniform(.6, 1.3)))
            x = x * np.clip(u / .003, 0, 1)
            x += dsp.bp(dsp.noise(rng, k), 1500, 6000) * np.exp(-u / .004) * .10
            p = {'chuong': -.1, 'tau': .3, 'khanh': .2}[kind]
        dsp.add(out, dsp.pan(x * v ** 1.3, p + rng.uniform(-.04, .04)), a)
    return out


def pad(notes, n, rng, kind):
    """nen: nền ấm phồng xẹp chậm. hoi: nền gần như chỉ có hơi."""
    out = np.zeros((n, 2))
    for t, d, m, v, _ in notes:
        a = int(t * SR)
        k = min(int((d + 1.6) * SR), n - a)
        if k < 4000:
            continue
        u = np.arange(k) / SR
        env = np.clip(u / min(1.8, d * .45 + .3), 0, 1) ** 1.4 * np.clip((k / SR - u) / 1.9, 0, 1) ** 1.4
        env = env * (1 + .16 * dsp.wander(rng, k, .35))
        x = np.zeros((k, 2))
        f = float(hz(m))
        for side in (0, 1):
            for det in (-.0035, .0008, .0041):
                f1 = f * (1 + det * (1.2 if side else .9))
                ph = 2 * np.pi * np.cumsum(f1 * (1 + .0012 * dsp.wander(rng, k, .8))) / SR
                for h in range(1, 7):
                    if f1 * h < 3000:
                        x[:, side] += np.sin(h * ph + rng.uniform(0, 6)) / h ** (2.1 if kind == 'nen' else 3)
            if kind == 'hoi':
                z = dsp.lp(rng.standard_normal((k, 2)), 14, 2)
                w = z[:, 0] * np.cos(4 * np.pi * f * u) + z[:, 1] * np.sin(4 * np.pi * f * u)
                x[:, side] = .45 * x[:, side] + .9 * w / (w.std() + 1e-9)
        dsp.add(out, x * env[:, None] * v, a)
    return out


# ── nhạc cụ thu mẫu FluidR3_GM ───────────────────────────────
def _var(x):
    out = [x & 127]
    while x > 127:
        x >>= 7
        out.append(x & 127 | 128)
    return bytes(out[::-1])


def smf(events):
    """[(giây, bytes)] -> tệp MIDI một rãnh, 1920 tick mỗi giây."""
    body, last = b'\x00\xff\x51\x03\x07\xa1\x20', 0
    for t, msg in sorted(events, key=lambda e: e[0]):
        tick = max(last, int(round(t * 1920)))
        body += _var(tick - last) + msg
        last = tick
    body += b'\x00\xff\x2f\x00'
    return b'MThd\x00\x00\x00\x06\x00\x00\x00\x01\x03\xc0' + b'MTrk' + len(body).to_bytes(4, 'big') + body


def sampled(notes, n, rng, kind):
    """Qua fluidsynth, tắt vang và chorus của nó. Bè kéo và thổi có nắn hơi (CC11) và luyến (pitch bend)."""
    bow, ev, runs = kind in BOWED, [], []
    for e in notes:                             # nốt luyến không gảy lại mà uốn từ nốt đang ngân
        if '~' in e[4] and runs and abs(e[2] - runs[-1][0][2]) <= 11 and e[0] - (runs[-1][-1][0] + runs[-1][-1][1]) < .3:
            runs[-1].append(e)
        else:
            runs.append([e])
    for c in range(8):
        ev += [(0, bytes([0xC0 | c, GM[kind]])), *((0, bytes([0xB0 | c, k, v])) for k, v in ((101, 0), (100, 0), (6, 12), (7, 100)))]
    for i, run in enumerate(runs):
        c, (t, d, m, v, _) = i % 8, run[0]      # mỗi câu một kênh, để đuôi ngân câu trước không bị uốn theo
        end = run[-1][0] + (run[-1][1] + .05 if bow else max(run[-1][1], .3) * 1.02)
        ev += [(t, bytes([0xE0 | c, 0, 64])), (t + .001, bytes([0x90 | c, int(m), int(np.clip(28 + 78 * v, 12, 118))])), (end, bytes([0x80 | c, int(m), 40]))]
        for old, (q, _, x, _, _) in zip(run, run[1:]):
            for j in range(13):
                at = old[2] + (x - old[2]) * (.5 - .5 * np.cos(np.pi * j / 12)) - m
                val = int(np.clip(8192 + at / 12 * 8191, 0, 16383))
                ev.append((q - .05 + .15 * j / 12, bytes([0xE0 | c, val & 127, val >> 7])))
        if bow and kind != 'reed':
            for q, w, _, u, _ in run:
                k = max(3, int(w * 16))
                for j in range(k):
                    e = .60 + .40 * np.sin(np.pi * (j / (k - 1)) ** .75) if w > .8 and len(run) == 1 else .92
                    ev.append((q + j / (k - 1) * w, bytes([0xB0 | c, 11, int(np.clip(127 * e * (.75 + .3 * u), 1, 127))])))
    ev = [(q + .02, msg) for q, msg in ev]
    with tempfile.TemporaryDirectory() as tmp:
        mid, wav = Path(tmp) / 'a.mid', Path(tmp) / 'a.wav'
        mid.write_bytes(smf(ev))
        subprocess.run(['fluidsynth', '-ni', '-q', '-r', str(SR), '-R', '0', '-C', '0', '-g', '0.5', '-O', 'float', '-T', 'wav',
                        '-F', str(wav), str(SF2), str(mid)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        x = sf.read(wav, always_2d=True)[0]
    x = x[:n]
    x = np.pad(x, ((0, n - len(x)), (0, 0)))
    return dsp.eq(x, TONE[kind]) if kind in TONE else x


PLAYERS = {**{k: plucked for k in ('cam', 'bau', 'go')}, **{k: breath for k in ('ken', 'tieu')},
           **{k: struck for k in ('trong', 'dai', 'chuong', 'tau', 'khanh', 'may')}, 'nen': pad, 'hoi': pad, **{k: sampled for k in GM}}


# ── dựng ─────────────────────────────────────────────────────
def perform(p, dur=None, seed=0, parts=False):
    rng = np.random.default_rng([int(p.get('id', '0')[-3:]), seed])
    score, stop, closed = schedule(p, dur, rng)
    n = int((dur if dur is not None else stop + p.get('ring', 3.5)) * SR)
    whole, stems = np.zeros((n, 2)), {}
    for who, notes in score.items():
        notes = [e for e in notes if e[0] * SR < n - 4000]
        if not notes:
            continue
        inst, gain, pan, wet = p['voices'][who]
        x = PLAYERS[inst](notes, n, rng, inst)
        x = dsp.pan(x, pan) if pan else x
        loud = np.max(dsp.block_loudness(x))
        if loud < -90:
            continue
        x = dsp.space(x * dsp.undb(-20 + gain - loud), p.get('room', 'hall'), wet)[:n]
        whole[:len(x)] += x
        if parts:
            stems[who] = x
    whole = dsp.eq(whole, [('hp', 32), ('low', 110, p.get('low', -1.), .7), ('peak', 320, -1.5, .8), ('high', 8000, -1.5, .7)])
    whole = dsp.fade(whole, .01, min(1.2, n / SR / 6) if closed else min(3., n / SR / 3))
    whole = (whole * .8 / np.max(np.abs(whole))).astype(np.float32)
    return (whole, stems, score) if parts else whole


def render(id, sr=SR, dur=None, seed=0):
    if sr != SR:
        raise ValueError('nhạc dựng ở 48 kHz')
    a = registry.get(id)
    h = hashlib.sha256(Path(a.file).read_bytes() + TOOLS)
    want = None if dur is None else round(float(dur), 3)
    path = CACHE / f'{id}-{hashlib.sha256(json.dumps([h.hexdigest(), want, seed]).encode()).hexdigest()[:20]}.npy'
    if path.exists():
        return np.load(path)
    x = perform({**a.fn(), 'id': id}, want, seed)
    CACHE.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f'.{os.getpid()}-{path.name}')
    np.save(tmp, x)
    os.replace(tmp, path)
    return x
