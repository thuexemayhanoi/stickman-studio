"""Lot A adapter: renders beats/OG-xxx.json (schema v2 + production) at 1080x1920.

Separate from engine/odd_gym.py, which stays the locked pilot renderer.
Engine features implemented here (see assets/odd_gym_v2/ENGINE_GAPS.md):
PARALLAX, FOOT_LOCK, SQUASH_STRETCH, MESH_MORPH, OCCLUSION_HIDE, REFLECTION,
PROP_RIG, SPAWN_SNAP, plus faces/expressions and walk/run gait cycles.
"""
import json
from bisect import bisect_right
from functools import lru_cache
from math import ceil, cos, pi, sin, tau, hypot, copysign
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

from assets import odd_gym_250 as v1
from assets import odd_gym_v2 as v2
from assets.odd_gym_250 import polish
from assets.odd_gym_v2 import art, motion as v2motion
from assets.odd_gym_250 import _ScaledDraw
from .rig import solve
from .lot_a_recipes import RECIPES as LOT_A_RECIPES

ROOT = Path(__file__).resolve().parents[1]
BEAT_DIRS = (ROOT / 'beats', ROOT / 'beats' / 'lot-bc')   # Lot A (hand-authored), Lots B+C (Claude-authored)
_BC = ROOT / 'engine' / 'lot_bc_recipes.json'
RECIPES = {**(json.loads(_BC.read_text()) if _BC.exists() else {}), **LOT_A_RECIPES}
W, H = 1080, 1920          # output pixels
S = 2.0                    # output px per logical unit (logical stage 540x960)
FLOOR = 716                # logical floor line for performers
FPS = 30
K = 1.32                   # logical units per rig unit
INK = v1.INK
LAYER_DEPTH = {'back': .18, 'mid': .44, 'floor': .75, 'foreground': 1.0}
ACTOR_DEPTH = LAYER_DEPTH['floor']   # performers and props stand on the floor plane


def clamp(x, a=0., b=1.):
    return a if x < a else b if x > b else x


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out_back(x, s=1.7):
    x = clamp(x) - 1
    return 1 + x * x * ((s + 1) * x + s)


def lerp(a, b, u):
    return a + (b - a) * u


# ---------------------------------------------------------------- catalog
@lru_cache(maxsize=1)
def catalog():
    rows = v1.catalog() + v2.catalog()
    return {r['id']: r for r in rows}


def asset(asset_id):
    return catalog()[asset_id]


def is_v2(asset_id):
    return asset(asset_id)['source'].startswith('Odd Gym Matrix v2')


# ---------------------------------------------------------------- loading
def beat_path(code):
    for d in BEAT_DIRS:
        if (d / f'{code}.json').exists():
            return d / f'{code}.json'
    raise FileNotFoundError(f'no beat file for {code}')


def load(code):
    ep = json.loads(beat_path(code).read_text())
    if ep['id'] != code:
        raise ValueError(f'identity mismatch {code}')
    beats = ep['beats']
    if beats[0]['t'] != 0 or not any(0 < b['t'] <= 2 for b in beats):
        raise ValueError(f'{code}: hook must open at frame 0 and change within 2 s')
    if any(a['t'] >= b['t'] for a, b in zip(beats, beats[1:])):
        raise ValueError(f'{code}: non-increasing beats')
    if beats[-1]['t'] >= ep['duration']:
        raise ValueError(f'{code}: beat past end')
    cat = catalog()
    for b in beats:
        if b['production'].get('screen_text'):
            raise ValueError(f'{code}: on-screen text is not allowed')
        for a in b['actors']:
            if a[2] not in cat or a[1] not in (-1, 1):
                raise ValueError(f'{code}: bad actor {a}')
        for v in b['props'].values():
            if v[0] not in cat:
                raise ValueError(f'{code}: unknown prop {v[0]}')
        if b.get('sfx') and b['sfx'] not in cat:
            raise ValueError(f'{code}: unknown sfx {b["sfx"]}')
        if b.get('fx') and b['fx'][0] not in cat:
            raise ValueError(f'{code}: unknown vfx {b["fx"][0]}')
    return ep


STAGE_SQUEEZE = .8     # bring the pair closer so a portrait camera can frame them tightly
PROP_GROW = 1.5        # authored prop scales read too small next to the rigs


def stage_beat(b):
    b = json.loads(json.dumps(b))
    b['actors'] = [[270 + (a[0] - 270) * STAGE_SQUEEZE, *a[1:]] for a in b['actors']]
    for key, v in b['props'].items():
        grow = 1.15 if key.startswith('dress') else PROP_GROW
        b['props'][key] = [v[0], 270 + (v[1] - 270) * STAGE_SQUEEZE, v[2], v[3] * grow, v[4], v[5]]
    if b.get('fx'):
        b['fx'] = [b['fx'][0], 270 + (b['fx'][1] - 270) * STAGE_SQUEEZE, b['fx'][2]]
    return b


class Timeline:
    """Precomputed per-film state; frame(t) is pure given the timeline."""

    def __init__(self, ep):
        self.ep = ep
        self.code = ep['id']
        self.recipe = RECIPES.get(self.code, {})
        self.beats = [stage_beat(b) for b in ep['beats']]
        self.duration = ep['duration']
        self.times = [b['t'] for b in self.beats]
        self.ends = self.times[1:] + [self.duration]
        self._clear_props()
        self._apply_approach()
        self._clear_hero()
        self.gaits = [plan_gaits(self, i) for i in range(2)]
        self.cameras = [camera_key(self, k) for k in range(len(self.beats))]
        self.metrics = dict(out_of_frame=0, foot_slide=0., overlap_frames=0, frames=0)

    def _clear_props(self):
        """Props that would stand inside a performer's silhouette move back in depth."""
        ax = [sum(b['actors'][i][0] for b in self.beats) / len(self.beats) for i in range(2)]
        hero = self.recipe.get('hero', 'p1')
        moved = set()
        for b in self.beats:
            for key, v in b['props'].items():
                if key == hero or key.startswith('dress'):
                    continue
                half = 60 * v[3]
                if min(abs(v[1] - x) for x in ax) < half + 34 and v[2] > FLOOR - 70:
                    moved.add(key)
        for b in self.beats:
            for key in moved & set(b['props']):
                v = b['props'][key]
                b['props'][key] = [v[0], v[1], v[2] - 46, v[3] * .86, v[4], v[5]]
        self.moved_back = sorted(moved)

    def _apply_approach(self):
        """Recipe 'approach': performers walk to meet for the ending stage."""
        rule = self.recipe.get('approach')
        if not rule:
            return
        purpose, gap = rule
        first = next((i for i, b in enumerate(self.beats)
                      if b['production']['purpose'] == purpose), None)
        if first is None:
            return
        mid = sum(a[0] for a in self.beats[first]['actors']) / 2
        for b in self.beats[first:]:
            actors = [list(a) for a in b['actors']]
            actors[0][0] = mid - gap / 2
            actors[1][0] = mid + gap / 2
            actors[0][1], actors[1][1] = 1, -1
            b['actors'] = actors

    def _clear_hero(self):
        """Recipe 'clear_hero' (Lots B+C): performers keep out of the hero prop's footprint.

        The hero prop stays where the plan puts it; a performer standing inside its span (plus the
        sideways travel of its behaviours) steps out to the near side, so limbs no longer pass through it.
        Beats in an 'approach' ending keep the authored meeting point."""
        if not self.recipe.get('clear_hero'):
            return
        hero = self.recipe.get('hero', 'p1')
        names = set(self.recipe.get('props', {}).get(hero, {}).values())
        travel = 46 if names & {'roll', 'slide'} else 24 if names & {'bounce', 'hide'} else 8
        approach = (self.recipe.get('approach') or [None])[0]
        self.cleared = 0
        for b in self.beats:
            if b['production']['purpose'] == approach or hero not in b['props']:
                continue
            hx, scale = b['props'][hero][1], b['props'][hero][3]
            reach = 60 * scale + travel + 45
            actors = [list(a) for a in b['actors']]
            for i, a in enumerate(actors):
                if abs(a[0] - hx) < reach:
                    side = -1 if (a[0] < hx or (a[0] == hx and i == 0)) else 1
                    a[0] = min(500., max(40., hx + side * reach))
                    self.cleared += 1
            if abs(actors[0][0] - actors[1][0]) < 70:      # both on one side: keep them apart
                first, second = sorted(actors, key=lambda a: abs(a[0] - hx))
                other = hx - reach if first[0] > hx else hx + reach      # the free side of the hero
                if 40. <= other <= 500.:
                    second[0] = other
                else:                                                   # step further from the hero
                    away = 1 if first[0] > hx else -1
                    second[0] = min(500., max(40., first[0] + away * 70))
            if self.recipe.get('wide_frame'):
                self._fit_stage(actors, hx)
            b['actors'] = actors

    @staticmethod
    def _fit_stage(actors, hx):
        """Recipe 'wide_frame': keep both performers inside the widest frame (x 80-460, at most 370 apart)."""
        for a in actors:
            a[0] = min(460., max(80., a[0]))
        lo, hi = sorted(actors, key=lambda a: a[0])
        if hi[0] - lo[0] > 370:
            far = hi if abs(hi[0] - hx) > abs(lo[0] - hx) else lo
            near = lo if far is hi else hi
            far[0] = near[0] + (370 if far is hi else -370)

    def index(self, t):
        return max(0, bisect_right(self.times, t) - 1)


# ---------------------------------------------------------------- motion
ONE_SHOT_HOLD = {f'OG-MOT-{i:03}' for i in range(1, 26)}       # v1 gesture poses
LOOPING = {'OG-MOT-033', 'OG-MOT-034', 'OG-MOT-035', 'OG-MOT-037'}
GAIT = {'OG-MOT-026': 'walk', 'OG-MOT-027': 'run', 'OG-MOT-038': 'run'}
NEUTRAL = list(v2motion.NEUTRAL)


def motion_channels(mot_id, local, span):
    """11 rig channels for a motion asset at local time inside a beat of length span."""
    a = asset(mot_id)
    p = a['params']
    dur = max(.3, p.get('duration', 1.))
    if mot_id in ONE_SHOT_HOLD:
        # Reach the key pose (.53) and hold it; recover over the last part of the beat.
        rec = min(.42, span * .3)
        if local < span - rec:
            phase = .53 * ease(local / min(.55, dur * .6))
        else:
            phase = .53 + .47 * ease((local - (span - rec)) / rec)
        return polish.pose(a, phase)
    if mot_id in GAIT:
        return NEUTRAL[:]          # gait feet are produced by the planner
    if mot_id in LOOPING or 'count' in p:
        return v2motion.pose(a, (local / dur) % 1)
    # v2 accent tracks: play once, then hold neutral.
    return v2motion.pose(a, min(.999, local / dur))


def blended_channels(tl, i, t):
    k = tl.index(t)
    b = tl.beats[k]
    local, span = t - b['t'], tl.ends[k] - b['t']
    cur = motion_channels(b['actors'][i][2], local, span)
    if k and local < .24:
        pb = tl.beats[k - 1]
        prev = motion_channels(pb['actors'][i][2], b['t'] - pb['t'], b['t'] - pb['t'])
        w = ease(local / .24)
        cur = [lerp(x, y, w) for x, y in zip(prev, cur)]
    return cur


# ---------------------------------------------------------------- FOOT_LOCK gait planner
STEP = 26 * K    # logical distance a foot travels per step (half stride)


def plan_gaits(tl, i):
    """Segments where performer i travels or runs; feet are planted between swings."""
    segs = []
    for k, b in enumerate(tl.beats):
        x0, look0 = b['actors'][i][0], b['actors'][i][1]
        nxt = tl.beats[k + 1] if k + 1 < len(tl.beats) else None
        x1 = nxt['actors'][i][0] if nxt else x0
        look1 = nxt['actors'][i][1] if nxt else look0
        mot = b['actors'][i][2]
        span = tl.ends[k] - b['t']
        travel = x1 - x0
        if abs(travel) < .5 and mot not in GAIT:
            continue
        ts = b['t'] + .12 * span
        te = b['t'] + .9 * span
        kind = GAIT.get(mot, 'walk')
        stance0 = feet_stance(x0, look0)
        stance1 = feet_stance(x1, look1)
        dist = max(abs(stance1[0] - stance0[0]), abs(stance1[1] - stance0[1]))
        steps = max(2, 2 * ceil(dist / STEP / 2) * (1 if abs(travel) > .5 else 0) or 2)
        if kind == 'run' and abs(travel) < .5:
            steps = max(4, 2 * round((te - ts) / .36))   # jog in place, still planted
        segs.append(dict(ts=ts, te=te, x0=x0, x1=x1, steps=steps, kind=kind,
                         f0=stance0, f1=stance1,
                         face=copysign(1, travel) if abs(travel) > .5 else look0))
    return segs


def feet_stance(x, look):
    return (x + look * -22 * K, x + look * 22 * K)


def gait_state(tl, i, t):
    """Returns (body_x, feet[(x,lift)], facing, walking) or None outside gait segments."""
    for g in tl.gaits[i]:
        if g['ts'] <= t <= g['te']:
            u = (t - g['ts']) / (g['te'] - g['ts'])
            n = g['steps']
            pos = u * n
            m = min(n - 1, int(pos))
            frac = pos - m
            feet = []
            for j in (0, 1):
                moves_before = sum(1 for q in range(m) if q % 2 == j)
                total = sum(1 for q in range(n) if q % 2 == j)
                base = lerp(g['f0'][j], g['f1'][j], moves_before / max(1, total))
                lift = 0.
                if m % 2 == j:
                    target = lerp(g['f0'][j], g['f1'][j], (moves_before + 1) / max(1, total))
                    s = ease(frac)
                    base = lerp(base, target, s)
                    h = (11 if g['kind'] == 'walk' else 19) * K
                    lift = h * sin(pi * frac)
                feet.append((base, lift))
            bx = lerp(g['x0'], g['x1'], ease(u))
            bob = (4 if g['kind'] == 'run' else 2) * abs(sin(pi * pos))
            return bx, feet, g['face'], g['kind'], bob
    return None


def actor_x(tl, i, t):
    k = tl.index(t)
    b = tl.beats[k]
    st = gait_state(tl, i, t)
    if st:
        return st[0]
    x0 = b['actors'][i][0]
    if k + 1 < len(tl.beats):
        x1 = tl.beats[k + 1]['actors'][i][0]
        span = tl.ends[k] - b['t']
        if t >= b['t'] + .9 * span:
            return x1
    return x0


# ---------------------------------------------------------------- props (PROP_RIG etc.)
def prop_state(tl, key, t):
    """Authored placement for prop slot `key` at t: kind, x, y, scale, rot, opacity, appear."""
    k = tl.index(t)
    a = tl.beats[k]['props'].get(key)
    nb = tl.beats[k + 1]['props'].get(key) if k + 1 < len(tl.beats) else None
    span = tl.ends[k] - tl.times[k]
    u = (t - tl.times[k]) / max(.001, span)
    if a is None and nb is None:
        return None
    if a is None:
        a = [*nb[:5], 0]
    if nb is None:
        # slot disappears in the next beat -> fade; at the final beat the props simply hold
        nb = a if k + 1 == len(tl.beats) else [*a[:5], 0]
    if nb[0] != a[0]:
        nb = a
    snap = tl.recipe.get('snap')
    e = ease_out_back((u - .15) / .7, 1.4) if snap else ease((u - .12) / .78)
    x = lerp(a[1], nb[1], e)
    y = lerp(a[2], nb[2], e)
    s = max(.07, lerp(a[3], nb[3], clamp(e)))
    if not key.startswith('dress'):
        # depth scale: a prop standing behind the performers' floor line is drawn smaller, so props on the
        # back floor read as further away instead of floating at waist height (auto QA flag, OG-082/141)
        s *= clamp(1 - (FLOOR - lerp(a[2], nb[2], e)) / 220, .62, 1.)
    r = lerp(a[4], nb[4], e)
    o = clamp(lerp(a[5], nb[5], clamp(e)))
    appear = 1.
    if a[5] < .05 <= nb[5]:          # SPAWN_SNAP: pop in with overshoot
        appear = ease_out_back((u - .15) / .5, 2.2)
        o = clamp(appear * 3)
    elif nb[5] < .05 <= a[5]:
        appear = 1 - ease((u - .5) / .4)
    return a[0], x, y, s, r, o, max(0., appear)


def behaviour_name(tl, k, key):
    b = tl.beats[k]
    slot = b['props'].get(key)
    if not slot or slot[0] not in b['production'].get('focus_props', []):
        return None
    rule = tl.recipe.get('props', {}).get(key, {})
    return rule.get(b['production']['purpose'])


def behaviour(name, local, span, ctx):
    """Offsets (dx, dy, rot, sx, sy, morph) for a prop behaviour at local time."""
    dx = dy = rot = 0.
    sx = sy = 1.
    morph = None
    q = clamp(local / max(.01, span))
    r = ctx['radius']
    if name == 'hide':
        dist = ctx.get('hide_dx', -60)
        dx = dist * ease(local / .7)
        dy = ctx.get('hide_dy', 0) * ease(local / .7)
        rot = dx / r * 57.3
        if local > 1.:
            dx -= copysign(10, dist) * (.5 - .5 * cos(tau * (local - 1.) / 1.4))
    elif name == 'roll':
        dx = 46 * sin(pi * ease(q)) * (1 if ctx['slot_index'] % 2 else -1)
        rot = dx / r * 57.3
    elif name == 'bounce':
        period = .62
        ph = (local % period) / period
        h = 70 * (1 - .25 * min(3, local // period)) * ctx['scale']
        dy = -h * 4 * ph * (1 - ph)
        dx = 22 * sin(tau * local / (period * 4))
        impact = max(0., 1 - min(ph, 1 - ph) / .1)
        sy = 1 - .3 * impact
        sx = 1 / sy
        stretch = .12 * (1 - impact) * abs(.5 - ph) * 2
        if not impact:
            sy, sx = 1 + stretch, 1 / (1 + stretch)
    elif name == 'hop':
        hop_t = .55
        ph = clamp((local - .12) / hop_t)
        dy = -48 * ctx['scale'] * 4 * ph * (1 - ph)
        pre = max(0., 1 - abs(local - .08) / .1)
        land = max(0., 1 - abs(local - .12 - hop_t) / .12)
        sy = 1 - .22 * max(pre, land) + (.1 if 0 < ph < 1 else 0) * sin(pi * ph)
        sx = 1 / sy
        rot = 8 * sin(pi * ph)
    elif name == 'tilt':
        rot = 14 * sin(tau * local / 1.3) * (1 - .45 * q)
    elif name == 'tip':
        rot = 18 * ease(local / .5) - 8 * ease((local - span + .5) / .5)
        rot += 3 * sin(tau * local / .4) * max(0, 1 - local / 1.2)
    elif name == 'bow':
        rot = 28 * sin(pi * clamp(local / min(span, 1.4)))
        sy = 1 - .06 * sin(pi * clamp(local / min(span, 1.4)))
        morph = ('bend', .5 * sin(pi * clamp(local / min(span, 1.4))))
    elif name == 'sway':
        rot = 16 * sin(tau * local / 1.1)
        dx = 30 * sin(tau * local / 2.2)
        morph = ('bend', .6 * sin(tau * local / 1.1))
    elif name == 'spin':
        rot = 360 * ease(local / min(span, 1.2))
    elif name == 'press':
        p = max(0., sin(pi * clamp(local / .35)))
        sy = 1 - .28 * p
        sx = 1 + .12 * p
    elif name == 'glow':
        sx = sy = 1 + .06 * sin(tau * local / .8)
        ctx['glow'] = .5 + .5 * sin(tau * local / .8)
    elif name == 'grow':
        g = ease(local / min(span, 1.5))
        sy = .72 + .28 * g
        morph = ('bend', .35 * sin(tau * local / 2))
    elif name == 'ripple':
        morph = ('wave', local)
    elif name == 'fold':
        f = ease(local / min(span, 1.2))
        sx = 1 - .35 * f
        morph = ('fold', f)
    elif name == 'shrink':
        s = ease(local / .9)
        sx = sy = 1 - .3 * s
    elif name == 'slide':
        dx = 40 * sin(pi * ease(q)) * (1 if ctx['slot_index'] % 2 else -1)
        rot = 2 * sin(tau * local * 3) * sin(pi * q)
    elif name == 'hit':
        pulses = (0., .42, .62) if ctx['beat_index'] % 2 else (0., .5)
        p = max([max(0., 1 - abs(local - c - .06) / .09) for c in pulses] + [0.])
        sy = 1 - .3 * p
        sx = 1 + .18 * p
    elif name == 'float':
        dy = -10 * sin(tau * local / 1.6) - 6
        dx = 7 * sin(tau * local / 2.3)
        rot = 9 * sin(tau * local / 1.9)
    elif name == 'wobble':
        rot = 7 * sin(tau * local / .45) * max(0., 1 - local / 1.4)
    elif name == 'stretch':
        # ROPE_SPLINE stand-in: the prop pulls long like a band, waves, and springs back
        g = sin(pi * clamp(local / min(span, 1.6)))
        sx = 1 + .38 * g
        sy = 1 - .12 * g
        morph = ('wave', local * .6)
    elif name == 'spill':
        # LIQUID_MASK stand-in: the prop tips, then settles flat and wide like a puddle
        tipping = ease(local / .5)
        flat = ease((local - .45) / .6)
        rot = 22 * tipping * (1 - flat)
        sy = 1 - .42 * flat
        sx = 1 + .3 * flat
        morph = ('wave', local) if flat > 0 else None
    return dx, dy, rot, sx, sy, morph


def prop_offsets(tl, key, t, ctx):
    """Behaviour offsets, cross-faded at beat changes so nothing pops."""
    k = tl.index(t)
    local = t - tl.times[k]
    span = tl.ends[k] - tl.times[k]
    cur = (0., 0., 0., 1., 1., None)
    name = behaviour_name(tl, k, key)
    ctx['beat_index'] = k
    if name:
        cur = behaviour(name, local, span, ctx)
    if k and local < .32:
        pname = behaviour_name(tl, k - 1, key)
        pspan = tl.times[k] - tl.times[k - 1]
        prev = behaviour(pname, pspan, pspan, ctx) if pname else (0., 0., 0., 1., 1., None)
        if pname == name and name in ('ripple', 'bounce', 'float', 'sway', 'glow', 'tilt'):
            return cur
        w = ease(local / .32)
        mixed = [lerp(a, b, w) for a, b in zip(prev[:5], cur[:5])]
        return (*mixed, cur[5] if w > .5 else prev[5])
    return cur


@lru_cache(maxsize=256)
def prop_texture(asset_id, px):
    a = asset(asset_id)
    if is_v2(asset_id):
        im = art.prop(a, 256)
    else:
        im = v1.prop(a, 256)
    return im.resize((px, px), Image.Resampling.LANCZOS)


def warp(im, morph):
    """MESH_MORPH: deform a sprite with a 6x6 mesh (wave / bend / fold)."""
    kind, val = morph
    w, h = im.size
    n = 6

    def src(x, y):
        u, v = x / w, y / h
        if kind == 'wave':
            return x, y + h * .045 * sin(tau * (u * 1.6 - val * 1.4)) * (.4 + .6 * v)
        if kind == 'bend':
            return x - w * .18 * val * (1 - v) ** 2, y
        if kind == 'fold':
            off = val * .5 * abs(u - .5) * 2
            return x, y + h * off * (u - .5) * .6
        return x, y

    mesh = []
    for i in range(n):
        for j in range(n):
            x0, x1 = w * i / n, w * (i + 1) / n
            y0, y1 = h * j / n, h * (j + 1) / n
            quad = (*src(x0, y0), *src(x0, y1), *src(x1, y1), *src(x1, y0))
            mesh.append(((round(x0), round(y0), round(x1), round(y1)), quad))
    return im.transform(im.size, Image.Transform.MESH, mesh, Image.Resampling.BILINEAR)


def placed_sprite(asset_id, scale, rot, sx, sy, morph, opacity, tint=None):
    """Sprite with rotation about its base contact point and area-preserving squash.

    Returns (image, anchor_x, anchor_y) where anchor is the contact point in the image.
    """
    px = max(16, int(round(170 * scale * S / 4)) * 4)
    im = prop_texture(asset_id, px)
    if morph:
        im = warp(im, morph)
    if abs(sx - 1) > .01 or abs(sy - 1) > .01:
        im = im.resize((max(4, round(px * sx)), max(4, round(px * sy))), Image.Resampling.BILINEAR)
    w, h = im.size
    box = im.getchannel('A').point(lambda p: 255 if p > 60 else 0).getbbox()
    ax, ay = w / 2, (box[3] - 1 if box else h * .86)
    pad = round(max(w, h) * .9)
    canvas = Image.new('RGBA', (pad * 2, pad * 2))
    canvas.paste(im, (round(pad - ax), round(pad - ay)))
    if abs(rot) > .3:
        canvas = canvas.rotate(-rot, resample=Image.Resampling.BICUBIC, center=(pad, pad))
    if tint is not None or opacity < .99:
        alpha = canvas.getchannel('A')
        if opacity < .99:
            alpha = alpha.point(lambda p: round(p * opacity))
        if tint is not None:
            canvas = Image.new('RGBA', canvas.size, tint)
        canvas.putalpha(alpha)
    return canvas, pad, pad


# ---------------------------------------------------------------- camera (+PARALLAX)
CAMERA_ZOOM = {'MEDIUM_WIDE': 1.34, 'MEDIUM_3Q': 1.56, 'CLOSE_REVEAL': 1.85, 'MATCH CUT': 1.34}
CLOSE_END = 1.45


def camera_key(tl, k):
    b = tl.beats[k]
    cam = b['production']['camera'].split('/')[0].strip()
    z = CAMERA_ZOOM.get(cam, 1.)
    ax = [a[0] for a in b['actors']]
    focus = [v for key, v in b['props'].items()
             if v[0] in b['production'].get('focus_props', []) and not key.startswith('dress')]
    fx = sum(v[1] for v in focus) / len(focus) if focus else sum(ax) / 2
    cx = lerp(sum(ax) / 2, fx, .45 if cam != 'MEDIUM_WIDE' else .2)
    cy = 560 + (40 if cam == 'MEDIUM_3Q' else 25 if cam == 'CLOSE_REVEAL' else 0)
    return dict(kind=cam, z=z, cx=cx, cy=cy)


def frame_limits(z, cx, cy, actors_x, spans=(), allow=.85, cap=None, margin=58):
    """Clamp so the whole stage window stays in the 540x960 world and both performers stay in.

    `spans` are (lo, hi) extents of focus props: kept in frame too when that costs at most
    15% of the zoom, so a hero prop is not cut by the frame edge on close shots.
    """
    vw, vh = 540 / z, 960 / z
    lo, hi = min(actors_x) - margin, max(actors_x) + margin
    if spans:
        slo, shi = min(lo, *(a for a, _ in spans)), max(hi, *(b for _, b in spans))
        limit = 540 / (z * allow) if cap is None else min(540 / (z * allow), cap)
        if shi - slo <= limit - 10:
            lo, hi = slo, shi
    if hi - lo > vw - 10:
        z = max(1., 540 / (hi - lo + 10))
        vw, vh = 540 / z, 960 / z
    cx = clamp(cx, hi - vw / 2, lo + vw / 2) if hi - lo < vw else (lo + hi) / 2
    cx = clamp(cx, vw / 2, 540 - vw / 2)
    cy = clamp(cy, vh / 2, 960 - vh / 2)
    return z, cx, cy


def camera(tl, t):
    k = tl.index(t)
    key = tl.cameras[k]
    local = t - tl.times[k]
    span = tl.ends[k] - tl.times[k]
    z, cx, cy = key['z'], key['cx'], key['cy']
    if key['kind'] == 'CLOSE_REVEAL':
        z = lerp(key['z'], CLOSE_END, ease(local / max(.5, span)))       # pull back reveal
    elif key['kind'] == 'MEDIUM_WIDE':
        z += .02 * ease(local / max(.5, span))                    # slow push
    if k and key['kind'] != 'MATCH CUT' and local < .45:
        prev = tl.cameras[k - 1]
        pz = prev['z'] if prev['kind'] != 'CLOSE_REVEAL' else CLOSE_END
        w = ease(local / .45)
        z, cx, cy = lerp(pz, z, w), lerp(prev['cx'], cx, w), lerp(prev['cy'], cy, w)
    ax = [actor_x(tl, i, t) for i in range(2)]
    b = tl.beats[k]
    spans = []
    keep_hero = tl.recipe.get('clear_hero') and tl.recipe.get('hero', 'p1')   # Lots B+C: hero always framed
    for slot, v in b['props'].items():
        if slot.startswith('dress') or (v[0] not in b['production'].get('focus_props', []) and slot != keep_hero):
            continue
        st = prop_state(tl, slot, t)
        if st and st[5] > .2:
            half = 85 * st[3] + 8
            spans.append((st[1] - half, st[1] + half))
    # Lots B+C: the hero span is only added when the performers still fit at the widest zoom
    if keep_hero and tl.recipe.get('wide_frame'):          # wider margin for wide arm poses
        return frame_limits(z, cx, cy, ax, spans, allow=.6, cap=530, margin=76)
    return frame_limits(z, cx, cy, ax, spans, allow=.6) if keep_hero else frame_limits(z, cx, cy, ax, spans)


# ---------------------------------------------------------------- backgrounds
@lru_cache(maxsize=12)
def bg_layers(bg_id):
    a = asset(bg_id)
    base = art.layers(a, 1920)                       # 1080x1920 RGBA each
    out = {}
    for name, im in base.items():
        if name in ('back', 'mid'):                  # oversize for parallax travel
            f = 1.2 if name == 'back' else 1.1
            big = im.resize((round(1080 * f), round(1920 * f)), Image.Resampling.LANCZOS)
            out[name] = (big, (round(1080 * (f - 1) / 2), round(1920 * (f - 1) / 2)))
        else:
            out[name] = (im, (0, 0))
    return out


def paste_layer(canvas, layer, shift):
    im, (ox, oy) = layer
    canvas.alpha_composite(im, (round(-ox + shift[0]), round(-oy + shift[1])))


# ---------------------------------------------------------------- performers
RIG = {
    0: dict(rig='A', body='#783d35', suit='#b65742', accent='#f2a253', torso=54, head=(23, 21)),
    1: dict(rig='B', body='#294657', suit='#3c677b', accent='#91ccbf', torso=64, head=(19, 24)),
}


def P(x, y):
    return (x * S, y * S)


def capsule(d, pts, col, w):
    w = max(1, round(w))
    d.line([P(*p) for p in pts], fill=col, width=w, joint='curve')
    r = w / 2
    for x, y in (pts[0], pts[-1]):
        X, Y = P(x, y)
        d.ellipse((X - r, Y - r, X + r, Y + r), fill=col)


def draw_actor(im, d, tl, i, t, reach_target=None):
    """Draw performer i; returns bounding box (logical) and hand position."""
    rig = RIG[i]
    k = tl.index(t)
    b = tl.beats[k]
    raw = b['actors'][i]
    look = raw[1]
    lift = raw[3] if len(raw) > 3 else 0
    ch = blended_channels(tl, i, t)
    dx, dy, lean, lx, ly, rx, ry, fx, fy, gx, gy = ch
    gait = gait_state(tl, i, t)
    faces = b['production'].get('faces', [])
    face = faces[i] if i < len(faces) else {'expression': 'neutral', 'view': 'front'}
    expression = {'tired': 'tired'}.get(face['expression'], face['expression'])
    view = face.get('view', 'front')
    floor = FLOOR - lift
    if gait:
        x, feet, look, kind, bob = gait
        view = 'side'
        lean = (9 if kind == 'run' else 4)
        dy = -bob
        lx, ly, rx, ry = -24 + 14 * sin(t * 9), 6, 24 - 14 * sin(t * 9), 6
        feet_world = [(fx_, floor - lf) for fx_, lf in feet]
    else:
        x = actor_x(tl, i, t)
        feet_world = [(x + look * fx * K, floor + fy * K), (x + look * gx * K, floor + gy * K)]
    hip = (x + look * dx * K, floor - 60 * K + dy * K)
    chest = (hip[0] + look * lean * K, hip[1] - rig['torso'] * K)
    head = (chest[0] + look * (3 if view == 'side' else 0), chest[1] - 24 * K)
    profile = view == 'side'
    shoulder_w = (5 if profile else (13 if rig['rig'] == 'A' else 18)) * K

    hands = [(chest[0] + look * lx * K * .85, chest[1] + (ly + 30) * K),
             (chest[0] + look * rx * K * .85, chest[1] + (ry + 30) * K)]
    if reach_target is not None:
        tx, ty, w = reach_target
        hands[1] = (lerp(hands[1][0], tx, w), lerp(hands[1][1], ty, w))
    # contact shadow
    sh = S * (34 - min(30, lift * .3))
    X, Y = P(x, FLOOR + 4)
    d.ellipse((X - sh * 1.15, Y - 6 * S / 2, X + sh * 1.15, Y + 6 * S / 2), fill=(70, 55, 60, 70))
    limb_w = (10 if rig['rig'] == 'A' else 9) * K * S * .62
    order = (1, 0)
    for j in order:
        sign = -1 if j == 0 else 1
        col = rig['body'] if j == 0 else rig['suit']
        origin = (hip[0] + look * sign * 4 * K, hip[1])
        foot = feet_world[j]
        knee, end = solve(origin, foot, 33 * K, 33 * K, -look)
        capsule(d, (origin, knee, end), col, limb_w)
        toe = (end[0] + look * 12 * K, end[1])
        capsule(d, (end, toe), rig['body'], limb_w * .85)
    arm_pts = []
    for j in (0, 1):
        sign = -1 if j == 0 else 1
        sh_pt = (chest[0] + look * sign * shoulder_w, chest[1] + 4 * K)
        elbow, hand = solve(sh_pt, hands[j], 27 * K, 27 * K, -sign * look)
        arm_pts.append((sh_pt, elbow, hand))
    # far arm behind torso
    capsule(d, arm_pts[0], rig['suit'], limb_w * .9)
    tw = ((19 if rig['rig'] == 'A' else 25) if not profile else 14) * K * S * .62
    capsule(d, (hip, chest), rig['suit'], tw)
    capsule(d, ((chest[0] - shoulder_w, chest[1] + 4 * K), (chest[0] + shoulder_w, chest[1] + 4 * K)),
            rig['suit'], 12 * K * S * .55)
    if rig['rig'] == 'A':
        capsule(d, ((chest[0] - 10 * K, chest[1] + 9 * K), (chest[0] + 10 * K, chest[1] + 12 * K)),
                rig['accent'], 5 * K * S * .55)
    else:
        for off in ((-6, 6) if not profile else (2,)):
            capsule(d, ((chest[0] + off * K, chest[1] + 12 * K), (hip[0] + off * K, hip[1] - 5 * K)),
                    rig['accent'], 3 * K * S * .55)
    capsule(d, arm_pts[1], rig['body'], limb_w * .9)
    for pts in arm_pts:
        hx, hy = P(*pts[2])
        r = 4.5 * K * S * .6
        d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=rig['accent'], outline=INK, width=2)
    # head and face (reuses the v2 face drawing at scale)
    hw, hh = rig['head']
    if profile:
        hw = 16 if rig['rig'] == 'A' else 15
    scale = K * S * .62
    sd = _ScaledDraw(im, scale)
    cx, cy = head[0] * S / scale, head[1] * S / scale
    box = (cx - hw, cy - hh, cx + hw, cy + hh)
    if rig['rig'] == 'A':
        sd.ellipse(box, fill=rig['body'], outline=INK, width=2)
    else:
        sd.rounded_rectangle(box, radius=8, fill=rig['body'], outline=INK, width=2)
    if view == 'back':
        sd.arc((cx - hw + 4, cy - hh + 4, cx + hw - 4, cy + hh - 4), 194, 340, fill=rig['accent'], width=3)
    else:
        sd.rounded_rectangle((cx - hw + 4, cy - 12, cx + hw - 3, cy + 13),
                             radius=10 if rig['rig'] == 'A' else 5, fill=v1.CREAM)
        fxc = cx + (4 * look if profile else 0)
        art.face(sd, fxc, cy, expression, profile)
        if profile:
            nx = cx + look * (hw - 1)
            sd.polygon([(nx, cy - 4), (nx + look * 6, cy), (nx, cy + 4)], fill=v1.CREAM)
    top = head[1] - hh * scale / S
    bbox = (min(x - 30 * K, *[f[0] for f in feet_world]) - 6, top,
            max(x + 30 * K, *[f[0] for f in feet_world]) + 6, FLOOR + 6)
    return bbox, arm_pts[1][2], feet_world


# ---------------------------------------------------------------- VFX
def draw_vfx(canvas, vfx_id, x, y, u):
    a = asset(vfx_id)
    size = round(120 * S)
    im = art.fx(a, u, size) if is_v2(vfx_id) else polish.vfx(a, u, size)
    if vfx_id == 'OG-VFX-016':
        # the "shadow" effect is a standing silhouette; upright it reads as a ghost figure (auto QA flag,
        # OG-022). Lay it flat on the floor so it reads as a shadow.
        im = im.resize((size, max(4, round(size * .26))), Image.Resampling.LANCZOS)
        canvas.alpha_composite(im, (round(x * S - size / 2), round((y + 20) * S - im.height / 2)))
        return
    canvas.alpha_composite(im, (round(x * S - size / 2), round(y * S - size / 2)))


# ---------------------------------------------------------------- frame
def frame(tl, t, *, record=True):
    k = tl.index(t)
    b = tl.beats[k]
    bg_id = b['production']['bg_id']
    layers = bg_layers(bg_id)
    z, cx, cy = camera(tl, t)
    # Camera offset from the neutral (540, 480) frame, in output px, at performer depth.
    off = ((cx - 270) * S, (cy - 480) * S)
    rel = lambda name: (1 - LAYER_DEPTH[name] / ACTOR_DEPTH)   # PARALLAX differential
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    paste_layer(canvas, layers['back'], (off[0] * rel('back'), off[1] * rel('back') * .5))
    paste_layer(canvas, layers['mid'], (off[0] * rel('mid'), off[1] * rel('mid') * .5))
    paste_layer(canvas, layers['floor'], (0, 0))
    d = ImageDraw.Draw(canvas, 'RGBA')

    # ---- props with behaviours
    keys = list(dict.fromkeys([*b['props'], *(tl.beats[k + 1]['props'] if k + 1 < len(tl.beats) else {})]))
    items = []
    positions = {}
    for idx, key in enumerate(keys):
        st = prop_state(tl, key, t)
        if st is None:
            continue
        kind, x, y, s, r, o, appear = st
        positions[key] = (x, y, s)
    for idx, key in enumerate(keys):
        st = prop_state(tl, key, t)
        if st is None or st[5] < .01:
            continue
        kind, x, y, s, r, o, appear = st
        ctx = dict(radius=max(8, 60 * s), scale=s, slot_index=idx)
        target = tl.recipe.get('hide_target', {}).get(key)
        if target and target in positions:
            ctx['hide_dx'] = positions[target][0] - x + 14
            ctx['hide_dy'] = positions[target][1] - y - 4
        dx, dy, rot, sx, sy, morph = prop_offsets(tl, key, t, ctx)
        if appear != 1.:
            sx *= max(.05, appear)
            sy *= max(.05, appear)
        depth = y + dy + tl.recipe.get('depth', {}).get(key, 0) * (1 if abs(dx) > 8 else 0)
        if key.startswith('dress'):
            depth = y + 200
        items.append(dict(key=key, kind=kind, x=x + dx, y=y + dy, base_y=y, s=s, rot=r + rot,
                          sx=sx, sy=sy, morph=morph, o=o, depth=depth, glow=ctx.get('glow')))
    items.sort(key=lambda it: it['depth'])

    # contact shadows (OCCLUSION shadow mask: drawn under every object)
    for it in items:
        lift = max(0., it['base_y'] - it['y'])
        w = 52 * it['s'] * it['sx'] * max(.3, 1 - lift / 160)
        X, Y = P(it['x'], it['base_y'] + 3)
        d.ellipse((X - w * S, Y - 5 * S * .6, X + w * S, Y + 5 * S * .6),
                  fill=(60, 45, 55, round(60 * it['o'] * max(.3, 1 - lift / 160))))

    sprites = {}
    for it in items:
        spr, ax, ay = placed_sprite(it['kind'], it['s'], it['rot'], it['sx'], it['sy'], it['morph'], it['o'])
        sprites[it['key']] = (spr, ax, ay, it)

    # cast shadow onto another prop (story shadows in OG-022 / OG-122)
    cs = tl.recipe.get('cast_shadow')
    if cs and cs[0] in sprites:
        # story shadow: the prop's silhouette laid flat on the floor beside the target prop
        spr, ax, ay, it = sprites[cs[0]]
        shadow, sax, say = placed_sprite(it['kind'], it['s'], 0, it['sx'] * 1.15, it['sy'] * .32,
                                         None, .30 * it['o'], tint=(52, 40, 60, 255))
        dest = positions.get(cs[1], (it['x'] + 40, it['base_y'], it['s']))
        canvas.alpha_composite(shadow, (round((dest[0] + 26) * S - sax), round((dest[1] + 2) * S - say)))

    actors_depth = FLOOR
    behind = [it for it in items if it['depth'] < actors_depth]
    front = [it for it in items if it['depth'] >= actors_depth]
    mirror = tl.recipe.get('mirror')

    def paste_item(it):
        spr, ax, ay, _ = sprites[it['key']]
        canvas.alpha_composite(spr, (round(it['x'] * S - ax), round(it['y'] * S - ay)))
        if it.get('glow') is not None:
            g = it['glow']
            X, Y = P(it['x'], it['y'] - 60 * it['s'])
            rr = (40 + 20 * g) * it['s'] * S
            d.ellipse((X - rr, Y - rr, X + rr, Y + rr), outline=(255, 214, 120, round(120 + 100 * g)), width=6)
        if mirror and it['key'] == mirror[0]:
            reflect(canvas, it, [sprites[k2][3] for k2 in mirror[1] if k2 in sprites])

    for it in behind:
        paste_item(it)

    # ---- performers (FOOT_LOCK gait + reach IK toward focus prop)
    boxes = []
    focus_ids = b['production'].get('focus_props', [])
    for i in range(2):
        reach = None
        mot = b['actors'][i][2]
        name = asset(mot)['name']
        if name in ('reach', 'pull', 'push', 'lift', 'carry', 'point') and not gait_state(tl, i, t):
            ax_ = actor_x(tl, i, t)
            cands = [it for it in items if it['kind'] in focus_ids and not it['key'].startswith('dress')]
            if cands:
                tgt = min(cands, key=lambda it: abs(it['x'] - ax_))
                dist = abs(tgt['x'] - ax_)
                if dist < 120:
                    local = t - tl.times[k]
                    span = tl.ends[k] - tl.times[k]
                    w = ease(local / .5) * (1 - ease((local - span + .4) / .4))
                    ty = tgt['y'] - 70 * tgt['s']
                    reach = (lerp(ax_, tgt['x'], .8), max(ty, FLOOR - 120), .75 * w)
        bbox, hand, feet = draw_actor(canvas, d, tl, i, t, reach)
        boxes.append(bbox)
    if tl.recipe.get('hands_meet') == b['production']['purpose']:
        pass  # approach + facing already brings the front hands together in the ending stage

    for it in front:
        paste_item(it)

    # ---- VFX (one-beat instructions)
    fx = b.get('fx')
    if fx:
        local = t - tl.times[k]
        if local < .9:
            draw_vfx(canvas, fx[0], fx[1], fx[2] - 10, local / .9)
    if tl.recipe.get('dust') and behaviour_name(tl, k, tl.recipe['dust']) == 'sway':
        it = next((it for it in items if it['key'] == tl.recipe['dust']), None)
        if it:
            local = t - tl.times[k]
            u = (local % .9) / .9
            draw_vfx(canvas, 'OG-VFX-003', it['x'] + 30, it['base_y'] - 8, u)

    # foreground layer (OCCLUSION over everything)
    paste_layer(canvas, layers['foreground'], (-off[0] * (LAYER_DEPTH['foreground'] / ACTOR_DEPTH - 1), 0))

    # ---- camera crop
    vw, vh = W / z, H / z
    x0 = cx * S - vw / 2
    y0 = cy * S - vh / 2
    if record:
        tl.metrics['frames'] += 1
        for bx in boxes:
            if bx[0] * S < x0 + 4 or bx[2] * S > x0 + vw - 4 or bx[1] * S < y0 + 4:
                tl.metrics['out_of_frame'] += 1
                break
    if z > 1.001:
        out = canvas.resize((W, H), Image.Resampling.BILINEAR, box=(x0, y0, x0 + vw, y0 + vh))
    else:
        out = canvas.crop((round(x0), round(y0), round(x0) + W, round(y0) + H))
    return out.convert('RGB')


def reflect(canvas, mirror_it, targets):
    """REFLECTION: flipped, tinted copy of nearby targets clipped to the mirror glass."""
    spr, ax, ay = placed_sprite(mirror_it['kind'], mirror_it['s'], mirror_it['rot'], mirror_it['sx'],
                                mirror_it['sy'], None, 1.)
    size = max(16, int(round(170 * mirror_it['s'] * S / 4)) * 4)
    glass = Image.new('L', spr.size, 0)
    gd = ImageDraw.Draw(glass)
    # inner glass rect of the v1 'frame' prop: (45..155, 37..163)/200 of the sprite
    gx0 = ax - size / 2 + size * 47 / 200
    gx1 = ax - size / 2 + size * 153 / 200
    gy0 = ay - size * .86 + size * 39 / 200
    gy1 = ay - size * .86 + size * 161 / 200
    gd.rectangle((gx0, gy0, gx1, gy1), fill=255)
    if abs(mirror_it['rot']) > .3:
        glass = glass.rotate(-mirror_it['rot'], resample=Image.Resampling.BILINEAR, center=(ax, ay))
    layer = Image.new('RGBA', spr.size)
    for tg in targets:
        t_spr, tax, tay = placed_sprite(tg['kind'], tg['s'] * .62, -tg['rot'], tg['sx'], tg['sy'], None, .75)
        t_spr = t_spr.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        rel = (mirror_it['x'] - tg['x']) * .35
        px = ax + rel * S - t_spr.width / 2
        py = ay - size * .3 - tay + (tg['y'] - tg['base_y']) * .6 * S
        layer.alpha_composite(t_spr, (round(px), round(py)))
    tint = Image.new('RGBA', spr.size, (200, 225, 235, 255))
    layer = Image.blend(layer, Image.composite(tint, layer, layer.getchannel('A')), .3)
    alpha = ImageChops.multiply(layer.getchannel('A'), glass)
    layer.putalpha(alpha)
    canvas.alpha_composite(layer, (round(mirror_it['x'] * S - ax), round(mirror_it['y'] * S - ay)))


def frames(tl, fps=FPS):
    n = round(tl.duration * fps)
    for f in range(n):
        yield frame(tl, f / fps)
