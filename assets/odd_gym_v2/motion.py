"""Closed pose tracks in the original 11-channel rig coordinates."""
from math import sin, cos, pi, tau

from assets.odd_gym_250 import pose as interpolate

NEUTRAL = [0, 0, 0, -30, 5, 30, 5, -22, 0, 22, 0]
GAITS = {
    'walk-cycle': (1.0, 54, .62, 14, 21, 4),
    'run-cycle': (.62, 98, .40, 23, 35, 13),
    'chase': (.51, 112, .36, 28, 42, 21),
}
# Each accent gives root x/y, lean, both hands and both feet. Grounded
# accents retain the neutral foot coordinates. Negative y is up.
ACCENTS = {
    'jump': (.90, [
        (0, 23, 9, -36, 24, 36, 24, -22, 0, 22, 0),
        (0, -34, -3, -45, -31, 45, -31, -17, -37, 17, -37),
        (0, 18, 10, -49, -10, 49, -10, -22, 0, 22, 0),
    ]),
    'fall-land': (1.15, [
        (0, -35, -18, -54, -25, 54, -25, -21, -39, 21, -41),
        (4, 29, 28, -40, 12, 44, 16, -22, 0, 22, 0),
        (1, 11, 12, -32, 14, 31, 10, -22, 0, 22, 0),
    ]),
    'throw': (.85, [
        (-7, 5, -14, -23, 7, -49, -30, -22, 0, 22, 0),
        (11, -3, 18, -27, 17, 64, -22, -22, 0, 22, 0),
        (7, 4, 14, -33, 19, 47, 24, -22, 0, 22, 0),
    ]),
    'catch': (.8, [
        (3, -2, 7, 4, -33, 56, -27, -22, 0, 22, 0),
        (-5, 18, -12, 2, 7, 28, 6, -22, 0, 22, 0),
        (0, 6, 1, -11, 10, 24, 10, -22, 0, 22, 0),
    ]),
    'turn-around': (1.2, [
        (-3, 0, 8, -14, 4, 25, 9, -22, 0, 15, -9),
        (1, 4, -4, 7, 8, -11, 8, -22, 0, 22, 0),
        (3, 0, -8, -25, 9, 14, 4, -15, -9, 22, 0),
    ]),
    'look-around': (1.6, [
        (3, -1, 15, -27, 9, 23, -11, -22, 0, 22, 0),
        (-4, -2, -14, -28, -12, 25, 6, -22, 0, 22, 0),
        (1, 1, 7, -28, 9, 32, 10, -22, 0, 22, 0),
    ]),
    'sad': (1.8, [
        (0, 5, 8, -24, 13, 23, 12, -22, 0, 22, 0),
        (0, 13, 18, -20, 22, 19, 23, -22, 0, 22, 0),
        (1, 8, 12, -19, 17, 24, 19, -22, 0, 22, 0),
    ]),
    'push-heavy': (1.65, [
        (-8, 12, 4, 10, 1, 41, -2, -22, 0, 22, 0),
        (12, 9, 26, 32, -13, 56, -15, -22, 0, 22, 0),
        (6, 16, 25, 34, -5, 55, -6, -22, 0, 22, 0),
    ]),
}
PULSES = {'idle-breathe': (2.3, 1, 4, 1), 'laugh': (1.4, 3, 9, 8),
          'tired-pant': (1.2, 2, 7, 17)}
NAMES = ('walk-cycle', 'run-cycle', 'jump', 'fall-land', 'throw', 'catch',
         'turn-around', 'idle-breathe', 'look-around', 'laugh', 'sad',
         'tired-pant', 'chase', 'push-heavy')
ALIASES = ('đi bộ', 'chạy', 'nhảy', 'ngã đáp', 'ném', 'bắt lấy', 'quay lại',
           'thở nhẹ', 'nhìn quanh', 'cười', 'buồn', 'thở dốc', 'đuổi theo', 'đẩy nặng')


def specs():
    for name, alias in zip(NAMES, ALIASES):
        if name in GAITS:
            duration, distance, stance, lift, swing, lean = GAITS[name]
            params = dict(duration=duration, stride=distance, stance=stance,
                          lift=lift, swing=swing, lean=lean)
        elif name in PULSES:
            duration, count, height, lean = PULSES[name]
            params = dict(duration=duration, count=count, height=height, lean=lean)
        else:
            duration, accents = ACCENTS[name]
            params = dict(duration=duration, tracks=[
                [t, list(channels)] for t, channels in zip(
                    (0,.19,.47,.72,1), (NEUTRAL,*accents,NEUTRAL))])
        yield name, params, [alias]


def stride_distance(asset, t):
    """Unwrapped travel for a caller placing this cycle on a floor."""
    return asset['params'].get('stride', 0) * t


def foot_contact(asset, t):
    params = asset['params']
    if 'stance' in params:
        return tuple((t + phase) % 1 < params['stance'] for phase in (0, .5))
    channels = pose(asset, t)
    return channels[8] == 0, channels[10] == 0


def view_at(asset, t):
    if asset['name'] != 'turn-around':
        return 'front'
    return 'side' if .17 <= t % 1 < .34 or .66 <= t % 1 < .83 else (
        'back' if .34 <= t % 1 < .66 else 'front')


def pose(asset, t):
    params = asset['params']
    t %= 1
    if 'stride' in params:
        distance, stance = params['stride'], params['stance']
        feet = []
        for offset, phase in ((-9, t), (9, (t + .5) % 1)):
            travel = offset + distance * (stance / 2 - phase)
            lift = 0
            if phase >= stance:
                swing = (phase - stance) / (1 - stance)
                travel += distance * (swing - sin(tau * swing) / tau)
                lift = -params['lift'] * sin(pi * swing) ** 2
            feet.extend((travel, lift))
        arm = params['swing'] * cos(tau * (t - stance / 2))
        return [0, -6 * sin(tau * t) ** 2, params['lean'],
                -27 + arm, 4, 27 - arm, 4, *feet]
    if 'tracks' in params:
        return interpolate(asset, t)
    q = sin(pi * params['count'] * t) ** 2
    return [0, params['height'] * q, params['lean'] * q, -30 + 9*q, 5 - 14*q,
            30 - 9*q, 5 - 14*q, -22, 0, 22, 0]
