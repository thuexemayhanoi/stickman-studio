"""Sân khấu: khai báo cảnh, biên dịch thời gian, dựng từng khung.

Bối cảnh (HC-BG) là hàm `fn(b, **o)` nhận `Backdrop`:
    b.floor = 880                              # y mặt sàn nơi nhân vật đứng (tùy chọn)
    b.mark('ban', 640, 880)                    # điểm đặt người/đạo cụ có tên
    b.layer(.15, sky)                          # lớp tĩnh; độ sâu 0 xa vô cực … 1 mặt phẳng diễn … >1 tiền cảnh
    b.layer(.7, wall); b.layer(1., floor)      # `sky(g)` vẽ theo tọa độ thế giới, phủ x −500…2420, y −300…1380
    b.layer(1.7, posts, blur=6)                # tiền cảnh mờ
    b.layer(.8, lamps, live=True)              # vẽ lại mỗi khung vì có chuyển động theo g.t
    b.light(960, 300, 520, '#ffb25e', .5, flicker=.2)   # nguồn sáng thật trong cảnh

Đạo cụ/vũ khí (HC-PRP, HC-WPN): `fn(g, **o)`, gốc (0,0) ở điểm chạm sàn hoặc điểm cầm, y âm là lên trên.
VFX: `fn(g, **o)`; g.t là thời gian từ lúc bật, o có `dur`. VFX tag 'transition': `fn(g, a, b, u)` với a, b là skia.Image.
Camera (HC-CAM): `fn(u, t, **o) -> dict(dx, dy, zoom, rot)`; dx, dy là px màn hình, zoom là hệ số nhân, rot độ, u 0..1.
"""
import hashlib
import json
import math
import re
from bisect import bisect_right
from dataclasses import dataclass, field
from functools import lru_cache

import skia

from . import motion, rig, underlay
from .draw import Pen, clamp, color, ease, lerp, rgb
from .look import LOOKS
from .registry import file_hash, fingerprint, get

W, HGT, FPS = 1920, 1080, 24
FRAMING = {  # phần chiều cao khung mà đầu nhân vật chiếm; điểm nhìn thấp hơn tâm đầu (theo H)
    'ECU': (.62, .02), 'CU': (.40, .035), 'MCU': (.27, .10), 'MS': (.175, .20), 'MLS': (.120, .30),
    'FS': (.088, .40), 'WS': (.069, .44), 'EWS': (.055, .46),
}


@dataclass
class Layer:
    depth: float
    fn: object
    blur: float = 0.
    live: bool = False
    name: str = ''


@dataclass
class Backdrop:
    floor: float = 880.
    layers: list = field(default_factory=list)
    marks: dict = field(default_factory=dict)
    lights: list = field(default_factory=list)
    sky: str = '#20242c'
    lot: list = field(default_factory=list)         # lớp lót tự động dưới chân các lớp xa, xem underlay.py

    def layer(self, depth, fn, blur=0., live=False):
        self.layers.append(Layer(depth, fn, blur, live, getattr(fn, '__name__', '')))

    def mark(self, name, x, y=None):
        self.marks[name] = (x, self.floor if y is None else y)

    def light(self, x, y, r, c, a=.5, flicker=0., depth=1.):
        self.lights.append((x, y, r, c, a, flicker, depth))


@lru_cache(maxsize=64)
def backdrop(bg_id, opts='{}'):
    b = Backdrop()
    get(bg_id)(b, **json.loads(opts))
    b.layers.sort(key=lambda q: q.depth)
    b.lot = underlay.build(b)
    return b


# ================================================================ khai báo cảnh
class Scene:
    """Cảnh khai báo bằng dữ liệu thuần (to_json được) để băm và chỉ dựng lại phần thay đổi."""

    def __init__(self, id, title='', bg=None, look='trung_tinh', bg_opts=None, look_opts=None, space='room'):
        """space: không gian vang của thoại (xem historical.audio.dsp.SPACES)."""
        self.d = dict(id=id, title=title, space=space, bg=bg, bg_opts=bg_opts or {}, look=look, look_opts=look_opts or {},
                      cast={}, props=[], vfx=[], crowds=[], shots=[], amb=[], music=[], sfx=[], quiet=[], titles=[], into=None)

    def cast(self, key, chr, x, y=None, face=1, base=None, z=0., scale=1., hold=None, emo=None, vox=None, name=None, hidden=False):
        """hold: {'n': 'HC-PRP-..', 'f': ...} vật cầm tay, hoặc ('HC-PRP-..', dict(tham số)); vox: mã giọng.

        Hai tham số do lõi lo: day_toi=(x, y) hoặc tên mốc: dây của vật nối tới điểm đó trong cảnh; tai=0: ống nghe áp tai, đi theo đầu, tay đi theo ống (số giây chờ trước khi áp)."""
        self.d['cast'][key] = dict(chr=chr, x=x, y=y, face=face, base=base, z=z, scale=scale, hold=hold or {}, emo=emo, vox=vox, name=name or key, hidden=hidden)
        return self

    def prop(self, id, x, y=None, z=0., scale=1., rot=0., flip=False, depth=1., t0=None, t1=None, **opts):
        self.d['props'].append(dict(id=id, x=x, y=y, z=z, scale=scale, rot=rot, flip=flip, depth=depth, t0=t0, t1=t1, opts=opts))
        return self

    def vfx(self, id, x=0., y=0., z=50., depth=1., t0=None, t1=None, scale=1., screen=False, opts=None, **more):
        """t0/t1 là mốc cảnh ('S2', 'S2+.4', giây). screen=True: tọa độ màn hình 1920×1080, đè lên mọi thứ."""
        self.d['vfx'].append(dict(id=id, x=x, y=y, z=z, depth=depth, t0=t0, t1=t1, scale=scale, screen=screen, opts={**(opts or {}), **more}))
        return self

    def crowd(self, chars, n, x0, x1, y0, y1, bases, faces=None, seed=1, depth=1., s0=.80, s1=1., look=None, emo=None, gap=None, drift=0., dim=.25):
        """Đám đông: n người rải trong khung chữ nhật mặt đất, hàng xa nhỏ và nhạt hơn. gap: khoảng trống (x0, x1) cho vai chính."""
        faces, emo = ([q] if isinstance(q, (int, str)) else q for q in (faces, emo))
        self.d['crowds'].append(dict(chars=list(chars), n=n, x0=x0, x1=x1, y0=y0, y1=y1, bases=list(bases), faces=faces, seed=seed, depth=depth,
                                     s0=s0, s1=s1, look=look, emo=emo, gap=gap, drift=drift, dim=dim))
        return self

    def shot(self, frame, on=None, dur=None, lines=(), cam=None, cam_opts=None, pre=.35, post=.55, gap=.30, at=None, do=(), sfx=(), follow=False,
             lead=.10, dy=0., dx=0., look=None, over=None, note=''):
        """frame: ECU CU MCU MS MLS FS WS EWS hoặc 'AT' với at=(x, y, zoom). on: khóa nhân vật hoặc danh sách.
        lines: [(khóa hoặc 'KE', 'thoại', {tone,...})]. do: [(mốc, khóa, lệnh, giá trị, {tùy chọn})].
        Mốc: giây từ đầu cỡ máy, 'L0' đầu câu 0, 'L0e' cuối câu, 'E' cuối cỡ máy, cộng trừ: 'L0+.4', 'E-1'.
        Lệnh: gesture, base, emo, look, face, move, hold, drop, show, hide, set (đặt kênh), yaw."""
        self.d['shots'].append(dict(frame=frame, on=[on] if isinstance(on, str) else list(on or []), dur=dur, lines=[_line(q) for q in lines], cam=cam,
                                    cam_opts=cam_opts or {}, pre=pre, post=post, gap=gap, at=at, do=[_do(q) for q in do], sfx=[list(q) for q in sfx],
                                    follow=follow, lead=lead, dy=dy, dx=dx, look=look, over=over, note=note))
        return self

    def amb(self, id, gain=0., t0=None, t1=None, fade=1.2):
        self.d['amb'].append(dict(id=id, gain=gain, t0=t0, t1=t1, fade=fade))
        return self

    def music(self, id, gain=0., t0=None, t1=None, fade_in=1.5, fade_out=2.5):
        self.d['music'].append(dict(id=id, gain=gain, t0=t0, t1=t1, fade_in=fade_in, fade_out=fade_out))
        return self

    def quiet(self, t0, t1):
        self.d['quiet'].append([t0, t1])
        return self

    def text(self, s, t0, t1, x=960, y=960, size=46, c='#f4ead6', align='center', style='Regular', fade=.6, spacing=0., plate=0.):
        self.d['titles'].append(dict(s=s, t0=t0, t1=t1, x=x, y=y, size=size, c=c, align=align, style=style, fade=fade, spacing=spacing, plate=plate))
        return self

    def into(self, fx, dur=1.):
        """Chuyển sang cảnh sau bằng VFX tag 'transition'."""
        self.d['into'] = dict(id=fx, dur=dur)
        return self


def _line(q):
    who, text, *rest = q
    return dict(who=who, text=text, **(rest[0] if rest else {}))


def _do(q):
    at, who, act, *rest = q
    return [at, who, act, rest[0] if rest else None, rest[1] if len(rest) > 1 else {}]


def line_key(scene_id, shot_i, line_i):
    return f'{scene_id}.{shot_i:02d}.{line_i}'


def asset_ids(d):
    """Mọi mã tài sản một cảnh dùng tới (quét chuỗi trong khai báo)."""
    return set(re.findall(r'HC-[A-Z]{2,3}-\d{3}', json.dumps(d, ensure_ascii=False)))


def syllables(text):
    return len(re.findall(r'\w+', text))


# ================================================================ biên dịch
class Compiled:
    """Cảnh + thời lượng thoại thật → mốc thời gian tuyệt đối trong cảnh."""

    def __init__(self, d, audio=None):
        self.d, self.audio = d, audio or {}
        self.look = LOOKS[d['look']].but(**{k: tuple(v) if isinstance(v, list) else v for k, v in d['look_opts'].items()})
        self.bg = backdrop(d['bg'], json.dumps(d['bg_opts'], sort_keys=True)) if d['bg'] else Backdrop()
        self.d = d = self.placed(d)
        self.shots, self.lines, t = [], [], 0.
        for i, s in enumerate(d['shots']):
            cursor, spans = s['pre'], []
            for j, ln in enumerate(s['lines']):
                key = line_key(d['id'], i, j)
                info = self.audio.get(key) or {}
                dur = info.get('dur') or max(.7, syllables(ln['text']) / 4.4)
                cursor += ln.get('wait', 0.)
                spans.append((cursor, cursor + dur))
                self.lines.append(dict(ln, key=key, t0=t + cursor, t1=t + cursor + dur, track=info.get('track'), shot=i))
                cursor += dur + s['gap']
            need = (spans[-1][1] + s['post']) if spans else 0.
            dur = max(s['dur'] or 0., need) or 3.
            dur = round(dur * FPS) / FPS
            self.shots.append(dict(s, t0=t, t1=t + dur, spans=spans))
            t += dur
        self.dur = t
        self.starts = [s['t0'] for s in self.shots]
        self.actors = {k: Actor(self, k, c) for k, c in d['cast'].items()}
        for s in self.shots:
            for at, who, act, val, opt in s['do']:
                if who not in self.actors:
                    raise KeyError(f"{d['id']}: không có nhân vật {who}")
                t = self.when(at, s)
                if d.get('luat') == 1:
                    pass
                elif act == 'look' and abs(t - s['t0']) < 1e-6:
                    t -= .5                                # đặt đúng nhát cắt: vào cỡ máy mới là đã nhìn sang rồi
                elif act in ('set', 'yaw') and opt.get('fade', .4) <= .02:
                    t -= .02                               # lệnh 'đặt ngay' phải xong trước khung đầu, không để lọt một khung dáng cũ
                self.actors[who].cue(t, act, val, opt)
        for a in self.actors.values():
            a.freeze()
        self.sfx = [dict(id=q[1], t=self.when(q[0], s), gain=q[2] if len(q) > 2 else 0., pan=q[3] if len(q) > 3 else 0., dur=q[4] if len(q) > 4 else None)
                    for s in self.shots for q in s['sfx']]

    def spot(self, x):
        """Vị trí ngang: số, hoặc điểm đặt có tên của bối cảnh ('ban', 'cua+80')."""
        if not isinstance(x, str):
            return x
        m = re.fullmatch(r'([a-z_]+)([+-][\d.]+)?', x)
        if not m or m[1] not in self.bg.marks:
            raise KeyError(f"{self.d['id']}: bối cảnh {self.d['bg']} không có điểm {x!r}, có {sorted(self.bg.marks)}")
        return self.bg.marks[m[1]][0] + float(m[2] or 0)

    def placed(self, d):
        d = json.loads(json.dumps(d))
        for q in [*d['cast'].values(), *d['props'], *(v for v in d['vfx'] if not v['screen'])]:
            q['x'] = self.spot(q['x'])
        for s in d['shots']:
            if s['at']:
                s['at'][0] = self.spot(s['at'][0])
            for q in s['do']:
                if q[2] == 'move':
                    q[3] = self.spot(q[3])
        return d

    def when(self, at, shot=None):
        """Mốc -> giây trong cảnh. 'S3+.5' = đầu cỡ máy số 3 (đếm từ 0) cộng .5."""
        if isinstance(at, (int, float)):
            return at + (shot['t0'] if shot else 0.)
        m = re.fullmatch(r'(S\d+e?|L\d+e?|E)([+-][\d.]+)?', at.replace(' ', ''))
        if not m:
            raise ValueError(f'mốc sai: {at}')
        base, off = m[1], float(m[2] or 0)
        if re.fullmatch(r'S\d+e', base):                    # hết cỡ máy ấy
            return self.shots[int(base[1:-1])]['t1'] + off
        if base[0] == 'S':
            return self.shots[int(base[1:])]['t0'] + off
        if base == 'E':
            return (shot['t1'] if shot else self.dur) + off
        n = int(re.sub(r'\D', '', base))
        return shot['t0'] + shot['spans'][n][1 if base.endswith('e') else 0] + off

    def shot_at(self, t):
        return self.shots[max(0, bisect_right(self.starts, t + 1e-6) - 1)]


class Actor:
    """Trạng thái diễn xuất của một nhân vật theo thời gian."""

    def __init__(self, scene, key, c):
        self.scene, self.key, self.c = scene, key, c
        self.spec = get(c['chr'])()
        self.y = scene.bg.floor if c['y'] is None else c['y']
        self.scale = c['scale']
        self.h = motion.height_of(self.spec) * c['scale']
        self.bases = [(-9., c['base'], {})] if c['base'] else [(-9., None, {})]
        self.emos = [(-9., c['emo'], 1.)] if c['emo'] else []
        self.gestures, self.moves, self.faces, self.looks, self.sets, self.vis = [], [], [(-9., c['face'])], [], [], [(-9., not c['hidden'])]
        self.holds = [(-9., dict(c['hold']))]
        self.talk = [q for q in scene.lines if q['who'] == key]

    def cue(self, t, act, val, opt):
        if act == 'gesture':
            self.gestures.append((t, val, opt))
        elif act == 'base':
            self.bases.append((t, val, opt))
        elif act == 'emo':
            self.emos.append((t, val, opt.get('amp', 1.)))
        elif act == 'look':
            self.looks.append((t, val))
        elif act == 'face':
            self.faces.append((t, val))
        elif act == 'move':
            self.moves.append((t, float(val), opt))
        elif act in ('hold', 'drop'):
            now = dict(self.holds[-1][1])
            now.update(val) if act == 'hold' else [now.pop(k, None) for k in (val or 'nf')]
            self.holds.append((t, now))
        elif act in ('show', 'hide'):
            self.vis.append((t, act == 'show'))
        elif act == 'set':
            self.sets.append((t, val, opt))
        elif act == 'yaw':
            self.sets.append((t, {'yaw': val}, opt))
        else:
            raise ValueError(f'lệnh lạ {act}')

    def freeze(self):
        for q in (self.bases, self.emos, self.gestures, self.moves, self.faces, self.looks, self.sets, self.vis, self.holds):
            q.sort(key=lambda e: e[0])
        # (t0, t1, x0, x1, gait)
        x, legs = self.c['x'], []
        for t, to, opt in self.moves:
            gait_id = opt.get('gait') or self.spec.get('gait')
            params = motion.info(gait_id)['gait'] if gait_id else {}
            speed = opt.get('speed', params.get('speed', .62)) * self.h
            dur = opt.get('dur') or max(.4, abs(to - x) / speed)
            legs.append((t, t + dur, x, to, params))
            x = to
        self.legs = legs

    @staticmethod
    def last(track, t, default=None):
        out = default
        for q in track:
            if q[0] <= t + 1e-6:
                out = q[1]
        return out

    def x_at(self, t):
        x = self.c['x']
        for t0, t1, a, b, _ in self.legs:
            if t < t0:
                break
            x = lerp(a, b, _travel(clamp((t - t0) / (t1 - t0)), t1 - t0))
        return x

    def facing(self, t):
        f = self.last(self.faces, t, 1)
        for t0, t1, a, b, _ in self.legs:
            if t0 <= t < t1 and abs(b - a) > 4:
                f = 1 if b > a else -1
            elif t >= t1 and abs(b - a) > 4 and not any(t0 < ft <= t + 1e-6 for ft, _ in self.faces):
                f = 1 if b > a else -1
        return f

    def pose(self, t):
        seed = f"{self.scene.d['id']}{self.key}"
        p = {}
        for i, (t0, clip, opt) in enumerate(self.bases):
            if t0 > t:
                break
            new = motion.sample(clip, t - max(t0, 0.) + (motion.hash_unit(seed) * 3 if i == 0 else 0)) if clip else {}
            full = {**rig.REST, **new}
            p = full if i == 0 else motion.blend(p, full, ease((t - t0) / opt.get('fade', .55)))
        emo = {}
        for t0, clip, amp in self.emos:
            if t0 > t:
                break
            emo = motion.blend(emo or {k: rig.REST[k] for k in motion.sample(clip, 0) if k in rig.REST}, motion.sample(clip, t - t0), amp * ease((t - t0) / .45))
        for k, v in emo.items():
            p[k] = v if isinstance(v, str) else p.get(k, rig.REST[k]) + v - rig.REST[k]
        for t0, t1, a, b, g in self.legs:
            if t0 - .2 < t < t1 + .3:
                x = self.x_at(t)
                w = ease((t - t0 + .2) / .25) * ease((t1 + .3 - t) / .35)
                walk = motion.gait(g, abs(x - a), self.h)
                hold = self.last(self.holds, t, {})
                for side in 'nf':
                    if hold.get(side) or p.get(side + 'w', 0) > .5:
                        walk.pop(side + '1'), walk.pop(side + '2')
                p = motion.blend(p, walk, w)
        for t0, clip, opt in self.gestures:
            inf = motion.info(clip)
            dur = opt.get('dur', inf['dur'])
            if t0 <= t < t0 + dur:
                fade = inf.get('fade', .22)
                q = (t - t0) * inf['dur'] / dur
                w = ease((t - t0) / fade) * ease((t0 + dur - t) / fade) * opt.get('amp', 1.)
                chans = motion.sample(clip, q)
                if inf.get('add'):
                    chans = {k: v if isinstance(v, str) else p.get(k, rig.REST[k]) + v - rig.REST[k] for k, v in chans.items()}
                p = motion.blend(p, chans, w)
        for t0, chans, opt in self.sets:
            t1 = t0 + opt['dur'] if 'dur' in opt else 1e9
            if t0 <= t < t1:
                p = motion.blend(p, chans, ease((t - t0) / opt.get('fade', .4)) * ease((t1 - t) / .4))
        # nhìn theo mục tiêu
        f = self.facing(t)
        goc = {k: p.get(k, d) for k, d in (('lookx', 0.), ('looky', 0.), ('yaw', .36))}
        cu = self.scene.d.get('luat') == 1                 # phim đã chấm theo bản lõi trước: chỉ tính hướng nhìn cuối
        looks = [q for q in self.looks if q[0] <= t + 1e-6][-1:] if cu else self.looks
        if cu:
            p['mieng_cu'] = 1.
            looks = [q for q in looks if q[1] is not None]
        for t0, target in looks:                           # nối tiếp từng hướng nhìn: hướng mới đi từ hướng đang nhìn, không giật về dáng gốc
            if t0 > t + 1e-6:
                break
            if target is None:                             # thôi nhìn: về hướng của dáng gốc
                for k, v in goc.items():
                    p[k] = lerp(p.get(k, v), v, ease((t - t0) / .4))
                continue
            if isinstance(target, str) and target in self.scene.actors:
                other = self.scene.actors[target]
                dx, dy = other.x_at(t) - self.x_at(t), (other.y - other.h) - (self.y - self.h)
            elif target == 'cam':
                dx, dy = 0., 0.
            else:
                dx, dy = target[0] - self.x_at(t), target[1] - (self.y - self.h * .9)
            k = ease((t - t0) / .22)
            ahead = clamp(dx * f / 260., -1.1, 1.1)
            p['lookx'] = lerp(p.get('lookx', 0.), ahead, k)
            p['looky'] = lerp(p.get('looky', 0.), clamp(-dy / 420., -.9, .9), k)
            p['yaw'] = lerp(p.get('yaw', .36), .5 if ahead > .5 else .05 if ahead > -.5 else -.35, ease((t - t0 - .06) / .4))
        self.react(p, t, seed)
        alive = motion.life(seed, t)
        for k, v in alive.items():
            p[k] = p.get(k, rig.REST[k]) + v
        # nói: gật theo nhấn, mày theo lời
        env, vis, opened = 0., None, 0.
        for q in self.talk:
            if q['t0'] - .05 <= t <= q['t1'] + .1:
                vis, opened, env = mouth(q, t)
        p['head'] += 2.6 * env
        p['neck'] = p.get('neck', 6.) + 1.6 * env
        p['brow'] = p.get('brow', 0.) + .22 * env * (1 if p.get('brow', 0) >= 0 else -.4)
        p['shrug'] = p.get('shrug', 0.) + .12 * env
        p['lid'] = p.get('lid', 1.) * motion.blink(seed, t)
        for side in self.last(self.holds, t, {}):
            S = rig.solve(self.spec, p, 0, 0, 1, self.scale)
            got = self.at_ear(S, side, t)
            if got:
                (x, y), _, k = got
                p[side + 'x'], p[side + 'y'], p[side + 'w'] = lerp(p[side + 'x'], x / S.h, k), lerp(p[side + 'y'], -y / S.h, k), lerp(p[side + 'w'], 1., k)
                reach = math.dist((x, y), S.pts['sh_' + side]) / S.h          # tai ở sát vai: rút ngắn bắp tay theo phối cảnh để bàn tay vẫn tới ống
                up, fore = S.b['upper'], S.b['fore']
                p[side + 'k'] = lerp(p[side + 'k'], 1 - clamp(up * (1 - p[side + 'k']), fore - reach * .92, fore + reach * .92) / up, k)
        return p, vis, opened

    def react(self, p, t, seed):
        """Lớp diễn tự nhiên cộng thêm vào tư thế: người nói đưa thân và tay rảnh theo nhịp câu, người nghe ngả tới rồi gật nhẹ khi câu sắp hết."""
        def pulse(t0, dur):
            u = (t - t0) / dur
            return math.sin(math.pi * u) ** 1.4 if 0 < u < 1 else 0.
        if p.get('lid', 1.) < .3 or any(a - .2 < t < b + .3 for a, b, *_ in self.legs):
            return                                                          # đang ngủ, đang đi: giữ nguyên
        p['rx'] = p.get('rx', 0.) + .006 * motion.noise(f'w{seed}', t, .21)
        busy = any(t0 <= t < t0 + o.get('dur', motion.info(c)['dur']) for t0, c, o in self.gestures)
        held = self.last(self.holds, t, {})
        for q in self.talk:
            if not q['t0'] - .1 < t < q['t1'] + 1.:
                continue
            n = max(1, round((q['t1'] - q['t0']) / 1.45))
            for i in range(n):
                r = motion.hash_unit(f"{seed}{q['t0']:.2f}{i}")
                b = pulse(q['t0'] + (i + .25 * r) * (q['t1'] - q['t0']) / n, 1.) * (.6 + .4 * r)
                p['lean'] += 2.3 * b
                p['roll'] = p.get('roll', 0.) + 2.2 * b * (1 if r > .5 else -1)
                for side in 'nf':
                    if not busy and not held.get(side) and p.get(side + 'w', 0.) < .5 and (n > 1 or side == 'f'):
                        k = b if (side == 'n') == (i % 2 == 0) else .35 * b
                        p[side + '1'] += 8. * k
                        p[side + '2'] += 17. * k
        for other in self.scene.actors.values():
            if other is self:
                continue
            for q in other.talk:
                if not q['t0'] < t < q['t1'] + .6:
                    continue
                p['lean'] += 1.3 * ease((t - q['t0'] - .2) / .5) * ease((q['t1'] + .5 - t) / .5)
                if q['t1'] - q['t0'] > .9 and motion.hash_unit(f"g{seed}{q['t0']:.2f}") < .65:
                    p['head'] += 5. * (pulse(q['t1'] - .35, .42) + .6 * pulse(q['t1'] + .02, .36))

    def at_ear(self, S, side, t):
        """(điểm nắm, góc xoay, độ khóa 0..1) của ống nghe áp tai: ống theo đầu, tay theo ống. Khóa dần sau `tai` giây kể từ lúc cầm."""
        t0, items = next(((q, v) for q, v in reversed(self.holds) if q <= t + 1e-6), (0., {}))
        item = items.get(side)
        wait = None if not item or isinstance(item, str) else item[1].get('tai')
        if wait is None:
            return None
        lock = 1. if t0 < 0 else ease((t - t0 - wait) / .4)
        ear, rot = S.face(-90., -4., 1.13)[0], S.roll - 116. * S.f
        u = S.f * math.cos(math.radians(rot)), S.f * math.sin(math.radians(rot))        # từ ống nói lên loa tai
        dip = .55 * S.h * lock * (1 - lock) if lock < 1 else 0.                          # đưa ống vòng dưới cằm lên tai, không quét ngang mắt
        return (ear[0] - 27 * u[0], ear[1] - 27 * u[1] + dip), rot, lock

    def skeleton(self, t):
        p, vis, opened = self.pose(t)
        return rig.solve(self.spec, p, self.x_at(t), self.y, self.facing(t), self.scale), vis, opened


def _travel(u, dur):
    """Quãng đường 0..1: vào/ra đà ngắn, giữa đều."""
    r = min(.45, .35 / max(dur, .01))
    v = 1 / (1 - r)
    if u < r:
        return v * u * u / (2 * r)
    if u > 1 - r:
        return 1 - v * (1 - u) ** 2 / (2 * r)
    return v * (u - r / 2)


def mouth(line, t):
    """(khẩu hình, độ mở, năng lượng nhấn) tại t."""
    track = line.get('track')
    q = t - line['t0']
    if track:
        fr = track['frames']
        i = int(round(q * track['fps']))
        if not 0 <= i < len(fr):
            return 'X', 0., 0.
        near = fr[max(0, i - 3):i + 4]
        return fr[i]['v'], fr[i]['open'], sum(x['open'] for x in near) / len(near)
    n = syllables(line['text'])
    u = clamp(q / (line['t1'] - line['t0']))
    k = u * n
    if u <= 0 or u >= 1:
        return 'X', 0., 0.
    o = abs(math.sin(math.pi * k))
    return ('M' if o < .16 else 'AEOKUL'[int(k) * 7 % 6]), o, .5


# ================================================================ dựng khung
class Renderer:
    def __init__(self, compiled, size=(W, HGT)):
        self.s, self.size = compiled, size
        self.k = size[0] / W
        self.cache = {}

    # ---- camera
    def framing(self, shot, t):
        s = self.s
        if shot['frame'] == 'AT' or not shot['on']:
            x, y, z = shot['at'] or (960, 540, 1.)
            return x, y, z
        frac, drop = FRAMING[shot['frame']]
        when = t if shot['follow'] else (shot['t0'] + shot['t1']) / 2
        xs, tops, sizes, faces, hs = [], [], [], [], []
        for key in shot['on']:
            a = s.actors[key]
            if shot['follow']:
                x = sum(a.x_at(when + q) for q in (-.4, -.2, 0, .2, .4)) / 5
            else:
                x = a.x_at(when)
            S = rig.solve(a.spec, {k: v for k, v in a.pose(shot['t0'] + .6 if not shot['follow'] else shot['t0'])[0].items()}, x, a.y, a.facing(when), a.scale)
            xs.append(S.pts['head'][0]), tops.append(S.pts['head'][1]), sizes.append(S.r * 2.1), faces.append(S.f), hs.append(S.h)
        z = frac * HGT / (sum(sizes) / len(sizes))
        n = len(xs)
        if n > 1:
            room = max(xs) - min(xs) + 1.5 * max(sizes) * (1.6 if frac > .2 else 2.4)
            z = min(z, W * .94 / room)
        x = sum(xs) / n if n > 2 else (min(xs) + max(xs)) / 2
        if n == 1:
            x += faces[0] * shot['lead'] * W / z
        y = sum(tops) / n + drop * max(hs)
        y += .06 * HGT / z if frac >= .27 else 0.
        return x + shot['dx'] / z, y + shot['dy'] / z, z

    def camera(self, shot, t):
        key = ('fr', shot['t0'])
        if shot['follow']:
            x, y, z = self.framing(shot, t)
        else:
            if key not in self.cache:
                self.cache[key] = self.framing(shot, t)
            x, y, z = self.cache[key]
        u = clamp((t - shot['t0']) / (shot['t1'] - shot['t0']))
        rot = 0.
        if shot['cam']:
            m = get(shot['cam'])(u, t - shot['t0'], **shot['cam_opts'])
            z *= m.get('zoom', 1.)
            x += m.get('dx', 0.) / z
            y += m.get('dy', 0.) / z
            rot = m.get('rot', 0.)
        # giữ mép khung trong phạm vi bối cảnh
        hw, hh = W / 2 / z, HGT / 2 / z
        x = clamp(x, -260 + hw, 2180 - hw) if hw * 2 < 2440 else 960
        y = clamp(y, -200 + hh, 1240 - hh) if hh * 2 < 1440 else 540
        return x, y, z, rot

    def orbit(self, shot, t):
        """(xoay, truot) của cú máy đi vòng quanh một vật: vật đứng yên giữa khung và tự xoay (tham số ghi 'cam' nhận `xoay`), nền trượt ngang phía sau, lớp xa nhất trượt `truot` px. Chỉ mã máy có meta vong=True."""
        if not shot['cam'] or not get(shot['cam']).meta.get('vong'):
            return 0., 0.
        m = get(shot['cam'])(clamp((t - shot['t0']) / (shot['t1'] - shot['t0'])), t - shot['t0'], **shot['cam_opts'])
        return m.get('xoay', 0.), m.get('truot', 0.) / max(.02, 1 - min((q.depth for q in self.s.bg.layers), default=0.))

    @staticmethod
    def layer_matrix(cam, depth, truot=0.):
        """Lớp sâu trượt và phóng chậm hơn mặt phẳng diễn."""
        x, y, z, rot = cam
        s = z ** (.30 + .70 * min(depth, 1.) + .5 * max(0., depth - 1.))
        m = skia.Matrix()
        m.preTranslate(W / 2, HGT / 2)
        if rot:
            m.preRotate(rot)
        m.preScale(s, s)
        m.preTranslate(-(W / 2 + (x - W / 2) * depth + truot * (1 - depth)), -(HGT / 2 + (y - HGT / 2) * (.25 + .75 * depth if depth < 1 else depth)))
        return m, s

    def static_layer(self, idx, layer, shot):
        """Raster lớp tĩnh một lần cho cả cỡ máy, đúng vùng máy quét qua, kèm mờ tiêu cự."""
        key = (idx, shot['t0'])
        if key in self.cache:
            return self.cache[key]
        n = 13
        box, smax, zmax = None, 0., 1.
        for i in range(n):
            t = lerp(shot['t0'], shot['t1'], i / (n - 1))
            cam = self.camera(shot, t)
            m, s = self.layer_matrix(cam, layer.depth, self.orbit(shot, t)[1])
            inv = skia.Matrix()
            m.invert(inv)
            r = inv.mapRect(skia.Rect.MakeWH(W, HGT))
            box = r if box is None else skia.Rect.MakeLTRB(min(box.left(), r.left()), min(box.top(), r.top()), max(box.right(), r.right()), max(box.bottom(), r.bottom()))
            smax, zmax = max(smax, s), max(zmax, cam[2])
        focus = max(0., zmax - 1.25)
        blur = layer.blur * smax + (clamp(focus * 1.5, 0, 11) * clamp(abs(1 - layer.depth) * 2.2 + .10) if layer.depth != 1. else clamp(focus * .55, 0, 2.6))
        res = smax * self.k / (1 + blur * .10)
        box.outset(24, 24)
        w, h = max(8, math.ceil(box.width() * res)), max(8, math.ceil(box.height() * res))
        if w * h > 14e6:
            f = math.sqrt(14e6 / (w * h))
            w, h, res = int(w * f), int(h * f), res * f
        surf = skia.Surface(w, h)
        c = surf.getCanvas()
        c.scale(res, res)
        c.translate(-box.left(), -box.top())
        paint = skia.Paint(ColorFilter=self.air(layer.depth))
        if blur > .4:
            paint.setImageFilter(skia.ImageFilters.Blur(blur * res / smax, blur * res / smax, skia.TileMode.kClamp))
        c.saveLayer(None, paint)
        layer.fn(Pen(c, 0., self.s.look.light(), seed=idx, outline=2.2))
        c.restore()
        self.cache = {k: v for k, v in self.cache.items() if not (isinstance(k[0], int) and k[1] != shot['t0'])}
        self.cache[key] = surf.makeImageSnapshot(), box, res
        return self.cache[key]

    def still(self, shot):
        """Máy đứng yên suốt cỡ này: nền gộp dán đúng điểm ảnh, người diễn 12 hình/giây (mỗi hình giữ hai khung)."""
        key = ('yen', shot['t0'])
        if key not in self.cache:
            cams = [self.camera(shot, lerp(shot['t0'], shot['t1'] - 1e-3, i / 6)) for i in range(7)]
            self.cache[key] = not any(self.orbit(shot, shot['t0'])) and all(abs(a - b) < 1e-4 for q in cams for a, b in zip(q, cams[0]))
        return self.cache[key]

    def flatten(self, items, shot, slack=14.):
        """Gộp các lớp tĩnh nằm liền nhau thành một ảnh cho cả cỡ máy. Lớp chỉ được vào chung ảnh khi suốt cỡ máy nó lệch khỏi lớp chuẩn dưới `slack` điểm ảnh, nên cú máy dài vẫn giữ thị sai."""
        key = ('gop', shot['t0'])
        if key not in self.cache:
            times = [lerp(shot['t0'], shot['t1'] - 1e-3, i / 6) for i in range(7)]
            views = [(self.camera(shot, t), self.orbit(shot, t)[1]) for t in times]
            pts = [skia.Point(x, y) for x in (0, W) for y in (0, HGT)]

            def mats(depth):
                return [self.layer_matrix(cam, depth, tr)[0] for cam, tr in views]

            def drift(a, b):
                ia, ib, worst = skia.Matrix(), skia.Matrix(), 0.
                a[3].invert(ia), b[3].invert(ib)
                for p, q in zip(a, b):
                    for u, v in zip(p.mapPoints(ia.mapPoints(pts)), q.mapPoints(ib.mapPoints(pts))):
                        worst = max(worst, abs(u.x() - v.x()), abs(u.y() - v.y()))
                return worst
            groups, now = [], None
            for q in items:
                if q[2] == 'lot' or (q[2] == 'layer' and not q[4].live):
                    m = mats(q[0])
                    if now and drift(now['m'], m) < (.4 if q[0] == 1. or now['depth'] == 1. else slack):       # mặt phẳng diễn phải khớp tuyệt đối với chân người
                        now['q'].append(q)
                    else:
                        now = dict(m=m, q=[q], depth=q[0])
                        groups.append((q[2], q[3], now))
                else:
                    now = None
            self.cache[key] = {(k, i): self.bake(g, shot) for k, i, g in groups}, {(q[2], q[3]) for *_, g in groups for q in g['q']}
        baked, gone = self.cache[key]
        out = []
        for q in items:
            if (q[2], q[3]) in baked:
                out.append((q[0], q[1], 'gop', q[3], baked[q[2], q[3]]))
            elif (q[2], q[3]) not in gone:
                out.append(q)
        return out

    def bake(self, g, shot):
        """(ảnh, khung phủ hoặc None nếu dán thẳng lên màn hình, độ sâu)."""
        yen = self.still(shot)
        if yen:
            ref, res = skia.Matrix(), self.k
            box = skia.Rect.MakeWH(W, HGT)
        else:
            box, res = None, 0.
            for m in g['m']:
                inv = skia.Matrix()
                m.invert(inv)
                r = inv.mapRect(skia.Rect.MakeWH(W, HGT))
                box = r if box is None else skia.Rect.MakeLTRB(min(box.left(), r.left()), min(box.top(), r.top()), max(box.right(), r.right()), max(box.bottom(), r.bottom()))
                res = max(res, math.hypot(m.getScaleX(), m.getSkewY()) * self.k)
            box.outset(8, 8)
            ref = skia.Matrix()
            g['m'][3].invert(ref)
        w, h = (self.size if yen else (math.ceil(box.width() * res), math.ceil(box.height() * res)))
        if w * h > 9e6:
            f = math.sqrt(9e6 / (w * h))
            w, h, res = int(w * f), int(h * f), res * f
        surf = skia.Surface(w, h)
        c = surf.getCanvas()
        c.scale(res, res)
        c.translate(-box.left(), -box.top())
        c.concat(ref)
        t = lerp(shot['t0'], shot['t1'] - 1e-3, .5)
        cam, truot = self.camera(shot, t), self.orbit(shot, t)[1]
        for depth, _, kind, i, q in g['q']:
            c.save()
            c.concat(self.layer_matrix(cam, depth, truot)[0])
            if kind == 'lot':
                c.drawImageRect(q[1], q[2], skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(ColorFilter=self.air(depth)))
            else:
                img, at, _ = self.static_layer(i, q, shot)
                c.drawImageRect(img, at, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())
                self.cache.pop((i, shot['t0']), None)
            c.restore()
        return surf.makeImageSnapshot(), None if yen else box, g['depth']

    def draw_flat(self, c, q, cam, truot):
        img, box, depth = q
        c.save()
        if box is None:
            c.resetMatrix()
            c.drawImage(img, 0, 0)
        else:
            c.concat(self.layer_matrix(cam, depth, truot)[0])
            c.drawImageRect(img, box, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())
        c.restore()

    def air(self, depth):
        a0, a1, a2, h0, h1, h2 = self.air_tint(depth)
        return skia.ColorFilters.Matrix([a0, 0, 0, h0 / 255, 0, 0, a1, 0, h1 / 255, 0, 0, 0, a2, h2 / 255, 0, 0, 0, 0, 1, 0])

    def air_tint(self, depth):
        """Màu môi trường + phối cảnh không khí theo độ sâu."""
        L = self.s.look
        k = L.haze_k * clamp(1 - depth) ** 1.1
        h = rgb(L.haze)
        a = [L.ambient[i] * (1 - k) for i in range(3)]
        if depth > 1:
            a, k = [v * .55 for v in a], 0.
        return (*a, *(v * k for v in h))

    # ---- phần tử
    def crowd_members(self, i, q):
        key = ('crowd', i)
        if key in self.cache:
            return self.cache[key]
        import random
        rnd, out = random.Random(f"{self.s.d['id']}{q['seed']}"), []
        rows = max(1, round(math.sqrt(q['n'] * 1.0 * max(40., q['y1'] - q['y0']) / max(200., q['x1'] - q['x0']) * 3)))
        per = math.ceil(q['n'] / rows)
        for j in range(q['n']):
            row, col = divmod(j, per)
            v = row / max(1, rows - 1) if rows > 1 else 1.
            x = lerp(q['x0'], q['x1'], (col + .5 + (row % 2) * .5 - .25 + rnd.uniform(-.26, .26)) / per)
            if q['gap'] and q['gap'][0] < x < q['gap'][1] and v > .3:
                side = -1 if x - q['gap'][0] < q['gap'][1] - x else 1
                x = (q['gap'][0] if side < 0 else q['gap'][1]) + side * rnd.uniform(10, 90)
            face = rnd.choice(q['faces']) if q['faces'] else rnd.choice((-1, 1))
            out.append(dict(x=x, tall=rnd.uniform(.94, 1.05), y=lerp(q['y0'], q['y1'], v) + rnd.uniform(-4, 4), scale=lerp(q['s0'], q['s1'], v), v=v,
                            base=rnd.choice(q['bases']), face=face, seed=f"{q['seed']}{j}", off=rnd.uniform(0, 9), emo=rnd.choice(q['emo']) if q['emo'] else None))
        if abs(q['drift']) < 12.:
            spread(out, q)
        # chia mẫu người theo thứ tự trái sang phải, hết một lượt mới lặp lại: không ai đứng cạnh bản sao của mình
        deck, last, seen = [], [], {}
        for m in sorted(out, key=lambda m: m['x']):
            if not deck:
                deck = rnd.sample(q['chars'], len(q['chars']))
            pick = next((c for c in deck if c not in last), deck[0])
            deck.remove(pick)
            last = [*last, pick][-min(2, len(set(q['chars'])) - 1):] if len(set(q['chars'])) > 1 else []
            spec, seen[pick] = dict(get(pick)()), seen.get(pick, -1) + 1
            if seen[pick]:
                spec = revary(spec, f"{pick}{seen[pick]}")
            spec['build'] = {**spec.get('build', {}), 'h': spec.get('build', {}).get('h', 1.) * m['tall']}
            m.update(spec=spec, chr=pick)
        out.sort(key=lambda m: m['y'])
        self.cache[key] = out
        return out

    def draw_crowd(self, g, i, q, t):
        zoom, rows = abs(g.c.getTotalMatrix().getScaleX()), {}
        for m in self.crowd_members(i, q):
            p = {**rig.REST, **motion.sample(m['base'], t + m['off'])}
            if m['emo']:
                for k, v in motion.sample(m['emo'], t).items():
                    p[k] = v if isinstance(v, str) else p[k] + v - rig.REST[k]
            for k, v in motion.life(m['seed'], t, .8).items():
                p[k] += v
            p['lid'] *= motion.blink(m['seed'], t)
            x, f = m['x'], m['face']
            if q['drift']:
                d = q['drift'] * t
                f = 1 if q['drift'] > 0 else -1
                x = m['x'] + d if abs(q['drift']) < 12. else q['x0'] + (m['x'] + d - q['x0']) % (q['x1'] - q['x0'])     # hàng nhích từng bước: không ai vòng lại, không ai biến mất giữa hình
                p = motion.blend(p, motion.gait(motion.info(m['spec']['gait'])['gait'] if m['spec'].get('gait') else {}, abs(d) + m['off'] * 40, motion.height_of(m['spec']) * m['scale']), 1.)
            if q['look']:
                tx = self.s.actors[q['look']].x_at(t) if isinstance(q['look'], str) else q['look'][0]
                p['lookx'] = clamp((tx - x) * f / 260, -1, 1)
                f = f if q['faces'] else (1 if tx > x else -1)
            if self.s.d.get('luat') == 1:
                p['mieng_cu'] = 1.
            S = rig.solve(m['spec'], p, x, m['y'], f, m['scale'])
            if not g.c.quickReject(rig.bounds(S)):
                rows.setdefault(round(m['v'] * 8), []).append((m, S))
        light, soft = g.light, clamp((zoom / self.k - 1.7) * 2.2, 0., 9.) * self.k
        for _, members in sorted(rows.items()):
            k = 1 - q['dim'] * (1 - members[0][0]['v'])
            g.light = type(light)(light.dx, light.dy, light.rim, light.rim_strength * k, tuple(a * k for a in light.ambient), light.shade, light.shade_strength)
            boxes = [rig.bounds(S) for _, S in members]
            box = skia.Rect.MakeLTRB(min(b.left() for b in boxes), min(b.top() for b in boxes), max(b.right() for b in boxes), max(b.bottom() for b in boxes))
            tallest = max(members, key=lambda e: e[1].h)[1]

            def row(pen, members=members):
                for m, S in members:
                    rig.draw(pen, m['spec'], S)
            for m, S in members:
                rig.ground_shadow(g, S, .26)
            if soft > .8:       # máy vào gần: đám đông ra ngoài vùng nét, dựng nhỏ rồi phóng cho nhanh
                self.soft_group(g, box, tallest, row, soft)
            else:
                rig.lit_group(g, box, tallest.h, ((box.left() + box.right()) / 2, tallest.pts['chest'][1]), row)
        g.light = light

    def soft_group(self, g, box, S, row, blur):
        c, m = g.c, g.c.getTotalMatrix()
        q = .5 if blur < 4 else .34
        w, h = int(self.size[0] * q), int(self.size[1] * q)
        small = skia.Surface(w, h)
        sc = small.getCanvas()
        sc.scale(q, q)
        sc.concat(m)
        pen = Pen(sc, g.t, g.light, g.seed, g.width)
        rig.lit_group(pen, box, S.h, ((box.left() + box.right()) / 2, S.pts['chest'][1]), row)
        out = skia.Surface(w, h)
        out.getCanvas().drawImage(small.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur * q, blur * q)))
        c.save()
        c.resetMatrix()
        c.drawImageRect(out.makeImageSnapshot(), skia.Rect.MakeWH(*self.size), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())
        c.restore()

    def active(self, q, t):
        a = self.s.when(q['t0']) if q['t0'] is not None else 0.
        b = self.s.when(q['t1']) if q['t1'] is not None else self.s.dur + 9
        return a, b, a - 1e-6 <= t < b

    def frame(self, t):
        """skia.Image của khung tại t giây trong cảnh."""
        s, d = self.s, self.s.d
        t = clamp(t, 0., s.dur - 1e-4)
        shot = s.shot_at(t)
        cam = self.camera(shot, t)
        self.xoay, truot = self.orbit(shot, t)
        surf = skia.Surface(*self.size)
        c = surf.getCanvas()
        c.clear(color(s.bg.sky))
        c.scale(self.k, self.k)
        L = s.look
        items = [(q.depth, 0, 'layer', i, q) for i, q in enumerate(s.bg.layers)]
        items += [(q[0], -.5, 'lot', i, q) for i, q in enumerate(s.bg.lot)]
        act = 1.0
        items += [(q['depth'] if q['depth'] != 1. else act, 1 + (q['z'] + 500) / 1000, 'prop', i, q) for i, q in enumerate(d['props'])]
        items += [(q['depth'], 1.2, 'crowd', i, q) for i, q in enumerate(d['crowds'])]
        items += [(act, 1 + (a.c['z'] + 500.5) / 1000, 'actor', k, a) for k, a in s.actors.items()]
        items += [(q['depth'], 1 + (q['z'] + 500) / 1000, 'vfx', i, q) for i, q in enumerate(d['vfx']) if not q['screen']]
        lamps = [(*q, f'l{i}') for i, q in enumerate(s.bg.lights)] + [(*q, 1., f'k{i}') for i, q in enumerate(L.keys)]
        items += [(q[6], .2, 'lamp', i, (q, .8)) for i, q in enumerate(lamps)]     # quầng sáng nằm sau người, chỉ một phần nhỏ phủ lên trước
        if d.get('luat') != 3:
            items += [(q[6], 9., 'lamp', i, (q, .22)) for i, q in enumerate(lamps)]
        items.sort(key=lambda q: (q[0], q[1]))
        z = cam[2]
        light = L.light()
        hide = s.actors[shot['over']] if shot['over'] else None     # người nghe đã thành bóng vai tiền cảnh
        if d.get('luat') == 3:
            items = self.flatten(items, shot)
        baked = d.get('luat') == 3 and self.still(shot)
        for depth, _, kind, i, q in items:
            if baked and kind == 'lamp':                    # máy đứng yên: quầng sáng là ảnh làm sẵn đúng cỡ khung, chỉ đổi độ sáng theo nhịp lập lòe
                (x, y, r, col, al, fl, _d, seed), k = q
                key = ('quang', shot['t0'], depth, i, k)
                if key not in self.cache:
                    self.cache[key] = self.bake_glow(x, y, r, col, al * k, cam, depth, truot)
                img, x0, y0 = self.cache[key]
                if img:
                    c.save()
                    c.resetMatrix()
                    c.drawImage(img, x0, y0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kScreen, Alphaf=clamp(self.flicker(seed, t, fl))))
                    c.restore()
                continue
            if kind == 'gop':
                self.draw_flat(c, q, cam, truot)
                continue
            m, scale = self.layer_matrix(cam, depth, truot)
            c.save()
            c.concat(m)
            if kind == 'layer':
                if q.live:
                    pen = Pen(c, t, light, seed=i, outline=2.2)
                    pen.tint = self.air_tint(q.depth)
                    q.fn(pen)
                else:
                    img, box, _res = self.static_layer(i, q, shot)
                    c.drawImageRect(img, box, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())
            elif kind == 'lot':
                c.drawImageRect(q[1], q[2], skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(ColorFilter=self.air(depth)))
            else:
                g = Pen(c, t, light, seed=i, outline=2.7 / max(1., z) ** .38)
                if kind == 'prop':
                    a, b, on = self.active(q, t)
                    if on:
                        self.draw_prop(g, q, t, a)
                elif kind == 'vfx':
                    a, b, on = self.active(q, t)
                    if on:
                        g.t = t - a
                        with g.at(q['x'], q['y'], scale=q['scale']):
                            get(q['id'])(g, dur=min(b, s.dur) - a, **q['opts'])
                elif kind == 'crowd':
                    self.draw_crowd(g, i, q, t)
                elif kind == 'actor':
                    if q is not hide:
                        self.draw_actor(g, q, t)
                elif kind == 'lamp':
                    (x, y, r, col, al, fl, _d, seed), k = q
                    g.glow(x, y, r, col, al * k * self.flicker(seed, t, fl))
            c.restore()
        if shot['over']:
            self.draw_over(c, shot, t, cam)
        self.finish(c, t, cam)
        return surf.makeImageSnapshot()

    def bake_glow(self, x, y, r, col, a, cam, depth, truot):
        m, _ = self.layer_matrix(cam, depth, truot)
        full = skia.Matrix.Scale(self.k, self.k)
        full.preConcat(m)
        box = full.mapRect(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r))
        x0, y0, x1, y1 = max(0, math.floor(box.left())), max(0, math.floor(box.top())), min(self.size[0], math.ceil(box.right())), min(self.size[1], math.ceil(box.bottom()))
        if x1 - x0 < 1 or y1 - y0 < 1:
            return None, 0, 0
        surf = skia.Surface(x1 - x0, y1 - y0)
        c = surf.getCanvas()
        c.translate(-x0, -y0)
        c.concat(full)
        Pen(c, 0., self.s.look.light()).glow(x, y, r, col, a, mode='SrcOver')
        return surf.makeImageSnapshot(), x0, y0

    @staticmethod
    def flicker(seed, t, k):
        return 1 - k * (.5 + .5 * motion.noise(f'fl{seed}', t, 7.)) * .8 - k * .2 * (.5 + .5 * motion.noise(f'fm{seed}', t, 17.)) if k else 1.

    def draw_prop(self, g, q, t, a):
        y = self.s.bg.floor if q['y'] is None else q['y']
        g.t = t - a
        g.tint = (*self.s.look.actor, 0, 0, 0)
        with g.at(q['x'], y, rot=q['rot'], scale=q['scale'] * (-1 if q['flip'] else 1), sy=q['scale']):
            if q['flip']:
                g.light.dx *= -1
            get(q['id'])(g, **{k: self.xoay if isinstance(v, str) and v == 'cam' else v for k, v in q['opts'].items()})
            if q['flip']:
                g.light.dx *= -1

    def draw_actor(self, g, a, t):
        if not a.last(a.vis, t, True):
            return
        S, vis, opened = a.skeleton(t)
        rig.ground_shadow(g, S)
        hold = {side: _held(item, *self.tether(a, item, S, side, t)) for side, item in a.last(a.holds, t, {}).items() if item}
        rig.draw_lit(g, a.spec, S, viseme=vis, opened=opened, held=hold)

    def tether(self, a, item, S, side, t):
        """(tham số thêm, phép dời) cho vật cầm: ống nghe áp tai, và điểm cuối dây so với chỗ nắm (x về trước mặt) để dây chạm đúng chỗ trên bối cảnh."""
        ha, el = S.pts['ha_' + side], S.pts['el_' + side]
        rot = math.degrees(math.atan2(ha[1] - el[1], (ha[0] - el[0]) * S.f)) * S.f
        at, turn, move, size = ha, rot, None, 1.
        ear = a.at_ear(S, side, t)
        if ear:
            (x, y), to_rot, k = ear
            q = math.radians(to_rot)
            ex, ey = x + 27 * S.f * math.cos(q), y + 27 * S.f * math.sin(q)
            far = math.hypot(ex - ha[0], ey - ha[1])
            if k > .99 and far > 1e-6:                   # tay chưa tới đúng chỗ nắm: xoay ống cho thân ống đi qua lòng bàn tay, không bao giờ rời tay
                off = (math.degrees(math.atan2((ey - ha[1]) * S.f, (ex - ha[0]) * S.f)) - to_rot + 180) % 360 - 180
                to_rot += off * (1 - ease((abs(off) - 30) / 60))              # tay sát tai thì hướng tay-tai vô nghĩa: trả dần về góc áp tai, không lộn ngược ống
                q = math.radians(to_rot)
                ux, uy = S.f * math.cos(q), S.f * math.sin(q)
                s = clamp((ex - ha[0]) * ux + (ey - ha[1]) * uy, 6., 60.)     # khoảng từ lòng tay lên loa tai, đo dọc thân ống
                x, y = ha[0] + (s - 27) * ux, ha[1] + (s - 27) * uy
            at = lerp(ha[0], x, k), lerp(ha[1], y, k)
            turn = rot + ((to_rot - rot + 180) % 360 - 180) * k
            hung = item[1].get('tu')
            if hung:                                    # vừa nhấc khỏi máy: ống từ chỗ treo dọc theo vào tay
                q = ease((t - max(v for v, _ in a.holds if v <= t + 1e-6)) / .4)
                size = lerp(TREO, 1., q)
                at = lerp(hung[0], at[0], q), lerp(hung[1], at[1], q)
                turn = lerp(-90. * S.f, turn - 360 * round((turn + 90. * S.f) / 360), q)
            move = ha, rot, at, turn, S.f, size
        to = None if isinstance(item, str) else item[1].get('day_toi')
        if to is None:
            return {}, move
        if isinstance(to, str):
            to = self.s.bg.marks[to]
        S.pts['day_' + side] = to       # để khung vẽ nhân vật (rig.bounds) phủ hết dây, dây không bị cắt cụt
        return dict(day=((to[0] - at[0]) * S.f / size, (to[1] - at[1]) / size)), move

    def draw_over(self, c, shot, t, cam):
        """Bóng vai người nghe ở tiền cảnh, mờ và tối: cỡ máy qua vai."""
        a = self.s.actors[shot['over']]
        target = self.s.actors[shot['on'][0]]
        side = 1 if a.x_at(t) > target.x_at(t) else -1
        p, _, _ = a.pose(t)
        S = rig.solve(a.spec, {**p, 'yaw': 1.}, 0, 0, a.facing(t), a.scale)
        hx, hy = S.pts['head']
        key = ('over', shot['t0'])
        if key not in self.cache:
            q = .25
            small = skia.Surface(int(W * q), int(HGT * q))
            sc, z = small.getCanvas(), .66 * HGT / (S.r * 2) * q
            sc.translate(W * q * .5, HGT * q * .56)
            sc.scale(z, z)
            sc.translate(-hx, -hy)
            pen = Pen(sc, t, self.s.look.light(), outline=1.)
            pen.tint = (.13, .13, .15, 3, 3, 6)
            rig.draw(pen, a.spec, S)
            soft = skia.Surface(int(W * q), int(HGT * q))
            soft.getCanvas().drawImage(small.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(3., 3.)))
            self.cache[key] = soft.makeImageSnapshot()
        dx, dy = 7 * motion.noise('ov', t, .5), 5 * math.sin(t * 1.4)
        c.drawImageRect(self.cache[key], skia.Rect.MakeXYWH(side * W * .47 + dx, dy, W, HGT), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())

    # ---- hoàn thiện khung
    def finish(self, c, t, cam):
        L, d = self.s.look, self.s.d
        full = skia.Rect.MakeWH(W, HGT)
        g = Pen(c, t, L.light(), outline=3.)
        for q in d['vfx']:
            if q['screen']:
                a, b, on = self.active(q, t)
                if on:
                    g.t = t - a
                    with g.at(q['x'], q['y'], scale=q['scale']):
                        get(q['id'])(g, dur=min(b, self.s.dur) - a, **q['opts'])
        for col, al, mode in L.wash:
            c.drawRect(full, g.paint(col, al, mode=mode))
        if L.vignette:
            c.save()
            c.resetMatrix()
            c.drawImage(vignette(self.size, L.vignette_c, L.vignette), 0, 0)
            c.restore()
        for q in d['titles']:
            t0, t1 = self.s.when(q['t0']), self.s.when(q['t1'])
            if t0 <= t < t1:
                a = ease((t - t0) / q['fade']) * ease((t1 - t) / q['fade'])
                if q['plate']:
                    top, tall, k = q['y'] - q['size'] * 2.4, q['size'] * 4.6, q['plate'] * a * .55      # nền tối tan dần hai mép, không để lại vạch
                    shade = skia.GradientShader.MakeLinear([(0, top), (0, top + tall)], [color('#000000', v * k) for v in (0., .8, 1., .8, 0.)], [0., .32, .5, .68, 1.])
                    c.drawRect(skia.Rect.MakeXYWH(0, top, W, tall), skia.Paint(Shader=shade, AntiAlias=True))
                g.text(q['s'], q['x'] + 2, q['y'] + 3, q['size'], '#000000', a * .55, q['style'], q['align'], q['spacing'])
                g.text(q['s'], q['x'], q['y'], q['size'], q['c'], a, q['style'], q['align'], q['spacing'])


def spread(members, q, least=116.):
    """Giãn người trong đám đông theo chiều ngang để không ai úp mặt vào ai. Giữ thứ tự và giữ khoảng trống của vai chính."""
    lo, hi = q['gap'] or (q['x1'], q['x1'])
    zones = ((q['x0'], lo - 10), (lo, hi), (hi + 10, q['x1'])) if q['gap'] else ((q['x0'], q['x1']),)
    for a, b in zones:
        row = sorted((m for m in members if a <= m['x'] <= b or (a == q['x0'] and m['x'] < a) or (b == q['x1'] and m['x'] > b)), key=lambda m: m['x'])
        for m in row:
            m['x'] = min(max(m['x'], a), b)
        if len(row) < 2:
            continue
        gap = min(least * (q['s0'] + q['s1']) / 2, (b - a) / (len(row) - 1))
        for p, m in zip(row, row[1:]):
            m['x'] = max(m['x'], p['x'] + gap)
        if row[-1]['x'] > b:
            row[-1]['x'] = b
            for p, m in zip(row[-2::-1], row[:0:-1]):
                p['x'] = min(p['x'], m['x'] - gap)


HAIRY = ('hair', 'shaggy', 'beard', 'stache', 'brow', 'bald', 'bun', 'braid', 'wig')


def revary(spec, seed):
    """Người thứ hai cùng mẫu trong một đám đông: đổi màu vải và tóc, đầu và thân khác chút. Chỉ để đám đông bớt trùng, không phải tài sản mới."""
    import colorsys
    import random
    rnd = random.Random(seed)
    turn, lum, sat = rnd.choice((-1, 1)) * rnd.uniform(.05, .13), rnd.uniform(.74, 1.22), rnd.uniform(.7, 1.05)

    def dye(c):
        r, g, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
        h, li, s = colorsys.rgb_to_hls(r, g, b)
        if s < .10 or li > .86 or li < .12:
            return c
        h += turn * (3. if s > .38 else 1.)              # vải nhuộm đậm đổi hẳn màu, vải thô chỉ ngả sắc
        if .68 < h % 1 < .94:                            # tím, hồng tươi là thuốc nhuộm đắt: người thường mặc bản xỉn
            s *= .32
        return '#%02x%02x%02x' % tuple(round(255 * clamp(v)) for v in colorsys.hls_to_rgb(h % 1, clamp(li * lum, .1, .8), clamp(s * sat)))

    def walk(v):
        if isinstance(v, str):
            return dye(v) if re.fullmatch('#[0-9a-fA-F]{6}', v) else v
        if isinstance(v, dict):
            return {k: walk(x) for k, x in v.items()}
        return type(v)(walk(x) for x in v) if isinstance(v, (list, tuple)) else v
    out = dict(spec)
    for k in ('sleeve', 'trouser'):
        if k in out:
            out[k] = walk(out[k])
    out['wear'] = [(slot, fn, opt if any(w in fn.__name__ for w in HAIRY) else walk(opt)) for slot, fn, opt in spec.get('wear', ())]
    b = spec.get('build', {})
    out['build'] = {**b, 'head': b.get('head', .113) * rnd.uniform(.95, 1.05), 'wide': b.get('wide', .95) * rnd.uniform(.93, 1.06), 'nose': b.get('nose', 1.) * rnd.uniform(.8, 1.2)}
    return out


TREO = 1.4      # ống nghe trên máy vẽ to chừng này so với lúc cầm: vừa nhấc thì nhỏ dần về cỡ cầm tay


def _held(item, more, move=None):
    pid, opts = (item, {}) if isinstance(item, str) else item
    opts = {k: v for k, v in opts.items() if k not in ('day_toi', 'tai', 'tu')} | more

    def fn(g):
        g.c.save()
        if move:                                   # bỏ hệ tọa độ bàn tay, sang hệ của tai
            ha, rot, at, turn, f, size = move
            g.c.scale(f, 1)
            g.c.rotate(-rot)
            g.c.translate(at[0] - ha[0], at[1] - ha[1])
            g.c.rotate(turn)
            g.c.scale(f * size, size)
        get(pid)(g, held=True, **opts) if get(pid).meta.get('held') else get(pid)(g, **opts)
        g.c.restore()
    return fn


@lru_cache(maxsize=16)
def vignette(size, c, k):
    surf = skia.Surface(*size)
    w, h = size
    sh = skia.GradientShader.MakeRadial((w / 2, h * .48), w * .66, [color(c, 0), color(c, 0), color(c, k)], [0, .42, 1.])
    surf.getCanvas().drawRect(skia.Rect.MakeWH(w, h), skia.Paint(Shader=sh, Dither=True))
    return surf.makeImageSnapshot()


def pixels(img):
    """bytes BGRA của khung."""
    return img.toarray(colorType=skia.kBGRA_8888_ColorType).tobytes()


CORE_FILES = ('draw', 'rig', 'parts', 'motion', 'look', 'stage', 'underlay')


def scene_hash(d, audio=None):
    """Dấu vân tay đầy đủ: khai báo, thời lượng và khẩu hình thoại, mã lõi, mã tài sản dùng tới."""
    from .registry import ROOT
    ids = asset_ids(d)
    extra = set()
    for i in ids:
        if i.split('-')[1] == 'CHR':
            spec = get(i)()
            extra |= {v for v in (spec.get('gait'),) if v}
    core = {n: file_hash(ROOT / 'core' / f'{n}.py') for n in CORE_FILES}
    lines = {k: dict(dur=v['dur'], track=v.get('track')) for k, v in (audio or {}).items() if k.startswith(d['id'] + '.')}
    d = {k: v for k, v in d.items() if k not in ('amb', 'music', 'sfx', 'quiet', 'space', 'title', 'into')}
    d['shots'] = [{k: v for k, v in q.items() if k not in ('sfx', 'note')} for q in d['shots']]
    visual = {i for i in ids | extra if i.split('-')[1] not in ('SFX', 'MUS', 'VOX')}
    blob = json.dumps([d, core, fingerprint(visual), lines], ensure_ascii=False, sort_keys=True, default=str)
    return hashlib.sha256(blob.encode()).hexdigest()
