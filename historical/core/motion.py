"""Chuyển động: clip khung khóa, dáng đi khóa chân, và lớp "sự sống" (thở, chớp mắt, đảo mắt).

Tài sản MOT là hàm trả về dict clip:
    dict(kind='base'|'gesture'|'face'|'gait', dur=giây, loop=True/False,
         keys=[(t, {kênh: giá trị, ..., 'hn': 'open'}), ...])
 - base: tư thế nền cả người (đứng, ngồi, quỳ, nằm nghiêng...). Kênh thiếu lấy ở rig.REST.
 - gesture: chỉ chạm tới các kênh có khóa, tự vào/ra mượt bằng `fade` (mặc định .22 s). add=True: cộng (giá trị − REST) lên
   tư thế nền thay vì thay thế, dùng cho gật, lắc, thở dài, viết, khắc: chạy được trên mọi tư thế ngồi/đứng.
 - face: biểu cảm giữ lại tới khi có biểu cảm khác.
 - gait: dict(kind='gait', gait=dict(stride, lift, bounce, sway, lean, arm, bend, head, limp, ...)), dáng đi khóa bàn chân (xem GAIT).
Kênh nào không có khóa ở t=0 thì giữ giá trị khóa gần nhất.
"""
import math
import random
from functools import lru_cache

from .draw import clamp, ease, lerp
from .rig import REST, H

HANDS = ('hn', 'hf')
LEGS = ('lnx', 'lny', 'lfx', 'lfy', 'tnp', 'tfp')


@lru_cache(maxsize=1024)
def _tracks(clip_id):
    from .registry import get
    return _compile(get(clip_id)())


def _compile(clip):
    tracks = {}
    for t, values in clip.get('keys', ()):
        for k, v in values.items():
            if k not in REST and k not in HANDS:
                raise ValueError(f'kênh lạ {k}')
            tracks.setdefault(k, []).append((float(t), v))
    return clip, tracks


def _at(keys, t, dur, loop):
    if len(keys) == 1:
        return keys[0][1]
    if isinstance(keys[0][1], str):
        value = keys[-1][1] if loop and t < keys[0][0] else keys[0][1]
        for kt, v in keys:
            if kt <= t + 1e-6:
                value = v
        return value
    if loop:
        if keys[-1][0] < dur - 1e-6:
            keys = [*keys, (keys[0][0] + dur, keys[0][1])]
        if t < keys[0][0]:
            t += dur
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(a, b, ease((t - t0) / max(1e-6, t1 - t0)))
    return keys[-1][1]


def sample(clip_id, t):
    """Giá trị các kênh của clip tại t giây tính từ lúc bắt đầu."""
    clip, tracks = _tracks(clip_id) if isinstance(clip_id, str) else _compile(clip_id)
    dur = clip.get('dur', 1.)
    loop = clip.get('loop', clip['kind'] == 'base')
    tt = t % dur if loop else clamp(t, 0, dur)
    return {k: _at(keys, tt, dur, loop) for k, keys in tracks.items()}


def info(clip_id):
    return _tracks(clip_id)[0]


def blend(a, b, w):
    """a, b là dict kênh; w là trọng số của b, chỉ áp cho kênh có trong b."""
    if w <= 0:
        return a
    out = dict(a)
    for k, v in b.items():
        out[k] = (v if w > .5 else a.get(k, 'relax')) if isinstance(v, str) else lerp(a.get(k, REST[k]), v, w)
    return out


# crouch: hạ hông cố định; kick: hất gót khi thu chân; dip: lệch pha nhún (vòng); toe: đi trên mũi chân (độ);
# pose: kênh giữ nguyên suốt dáng đi (tay che mặt, tay đỡ vai...)
GAIT = dict(stride=.56, lift=.050, bounce=.012, sway=.0, lean=3., arm=24., bend=0., head=0., limp=0., elbow=18., duty=.60,
            crouch=.012, kick=0., dip=0., toe=0., pose=None)


def gait(params, distance, height):
    """Kênh cho dáng đi theo quãng đường đã đi (px): bàn chân trụ đứng yên trên mặt đất."""
    g = {**GAIT, **params}
    if g.get('cuoi'):       # dáng đổi dần theo đường dài: (quãng tính theo H, {thông số lúc cuối}); bước (stride) phải giữ nguyên để chân trụ không trượt
        u, end = clamp(distance / (g['cuoi'][0] * height)), g['cuoi'][1]
        g.update({c: lerp(g[c], v, u) for c, v in end.items() if c != 'pose'}, pose={**(g['pose'] or {}), **{c: lerp((g['pose'] or {}).get(c, 0.), v, u) for c, v in end.get('pose', {}).items()}})
    stride = g['stride'] * height
    cycle = distance / stride
    out = {}
    for side, offset in (('n', 0.), ('f', .5)):
        ph = (cycle + offset) % 1.
        d = g['duty'] + g['limp'] * (-.10 if side == 'n' else .08)      # chân đau chỉ dám chạm đất ngắn
        if ph < d:
            x = g['stride'] * (d / 2 - ph)
            y, pitch = 0., 26. * clamp((ph - d * .72) / (d * .28)) ** 2 * (1 if ph > d * .72 else 0)
        else:
            q = (ph - d) / (1 - d)
            x = g['stride'] * lerp(-d / 2, d / 2, ease(q))
            limp = 1 - g['limp'] * (.65 if side == 'n' else 0.)
            y = g['lift'] * math.sin(math.pi * q) * limp
            pitch = lerp(26., -12., q)
            back = math.sin(math.pi * min(1., q * 1.35)) * (1 - q)
            y, pitch = y + g['kick'] * back, pitch + g['kick'] * 420 * back
        out[f'l{side}x'], out[f'l{side}y'], out[f't{side}p'] = x, y, pitch + g['toe']
    a = math.tau * cycle
    swing = math.cos(a)
    out['ry'] = -g['bounce'] * (1 + math.cos(2 * (a - math.tau * g['dip']))) - g['crouch'] - g['limp'] * .012 * (1 + math.cos(a))
    out['rx'] = 0.
    out['lean'] = g['lean'] + 1.2 * math.sin(2 * a) + g['limp'] * 3 * math.cos(a)
    out['bend'] = g['bend'] + 2.
    out['n1'], out['f1'] = -swing * g['arm'], swing * g['arm']
    out['n2'] = g['elbow'] + 10 * max(0., -swing)
    out['f2'] = g['elbow'] + 10 * max(0., swing)
    out['head'] = g['head'] + 1.5 * math.sin(2 * a + .6)
    out['roll'] = g['sway'] * math.sin(a)
    out.update(g['pose'] or {})
    return out


@lru_cache(maxsize=512)
def _blinks(seed, until=4000):
    rnd, t, out = random.Random(f'blink{seed}'), 0., []
    while t < until:
        t += rnd.uniform(1.9, 5.4)
        out.append(t)
        if rnd.random() < .14:
            t += .26
            out.append(t)
    return out


def blink(seed, t):
    """Hệ số mí mắt 0..1."""
    from bisect import bisect_left
    marks = _blinks(seed)
    i = bisect_left(marks, t)
    k = 1.
    for m in marks[max(0, i - 1):i + 1]:
        d = abs(t - m)
        if d < .095:
            k = min(k, clamp((d - .025) / .07))
    return k


def noise(seed, t, speed=1.):
    """Nhiễu trơn −1..1."""
    x = t * speed
    i = math.floor(x)

    def v(n):
        return random.Random(f'{seed}:{n}').uniform(-1, 1)
    return lerp(v(i), v(i + 1), ease(x - i))


def life(seed, t, calm=1.):
    """Thở, lắc nhẹ, đảo mắt rất nhỏ: cộng thêm vào tư thế."""
    rate = .235 + (hash_unit(seed) - .5) * .05
    br = math.sin(math.tau * rate * t + hash_unit(seed) * 6.28)
    hold = math.floor(t * .9 + hash_unit(seed) * 7)
    rnd = random.Random(f'sac{seed}{hold}')
    return dict(breath=br, bend=.7 * br * calm, lean=.55 * noise(f'l{seed}', t, .31) * calm, head=.9 * noise(f'h{seed}', t, .47) * calm,
                roll=.10 * noise(f'r{seed}', t, .23) * calm, lookx=.10 * rnd.uniform(-1, 1), looky=.08 * rnd.uniform(-1, 1),
                n1=1.1 * br * calm, f1=.9 * br * calm)


@lru_cache(maxsize=512)
def hash_unit(seed):
    return random.Random(f'u{seed}').random()


def height_of(spec):
    return H * spec.get('build', {}).get('h', 1.)
