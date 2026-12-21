"""Odd Gym supporting cast: three original side characters for the long compilation only.

Not used by any Lot A short. Each role has a silhouette that differs from
Copper (A) and Slate (B): 8 expressions, front/side/back views, 6 closed
motion loops in the shared 11-channel rig format
(dx, dy, lean, left hand x/y, right hand x/y, left foot x/y, right foot x/y).
"""
from math import sin, cos, pi, tau

from PIL import Image, ImageDraw

from assets.odd_gym_250 import INK, CREAM, MINT, GOLD, BLUE, TAN, DARK, polish

EXPRESSIONS = ('neutral', 'happy', 'laugh', 'surprise', 'confused', 'sad', 'angry', 'tired')
VIEWS = ('front', 'side', 'back')
NEUTRAL = [0, 0, 0, -30, 5, 30, 5, -22, 0, 22, 0]

ROLES = {
    'coach': dict(name='Coach Juniper', source=None, torso=72, leg=46, arm=34, hip_w=10,
                  body='#3f6b4a', suit='#5f9a68', accent='#f4d06f', skin='#f1cfa6',
                  head=(22, 20), height_note='tallest; broad trapezoid torso, cap, whistle'),
    'pip': dict(name='Pip', source=None, torso=30, leg=24, arm=20, hip_w=5,
                body='#7b5aa6', suit='#a98ad0', accent='#ffd25e', skin='#f6dcb8',
                head=(30, 29), height_note='smallest; oversized round head, stubby limbs, sprout tuft'),
    'robot': dict(name='Bolt-114', source='OG-PROP-114', torso=50, leg=36, arm=30, hip_w=14,
                  body=TAN, suit=GOLD, accent='#7fd0c6', skin='#d9d2c4',
                  head=(30, 22), height_note='boxy head with antenna bulb, piston limbs, block feet'),
}


def _track(*keys):
    """Closed loop: neutral at 0 and 1, authored keys between."""
    times = [i / (len(keys) + 1) for i in range(1, len(keys) + 1)]
    return [[0, NEUTRAL[:]], *[[round(t, 3), list(k)] for t, k in zip(times, keys)], [1, NEUTRAL[:]]]


MOTIONS = {
    'coach': {
        'whistle-call': (1.4, _track([0, 0, -4, -6, -46, 30, 5, -22, 0, 22, 0],
                                     [0, -3, -8, -4, -48, 34, 0, -22, 0, 22, 0],
                                     [0, 0, -4, -6, -46, 30, 5, -22, 0, 22, 0])),
        'clipboard-check': (1.8, _track([0, 2, 8, -14, -4, 10, -14, -22, 0, 22, 0],
                                        [0, 3, 12, -12, -2, 6, -10, -22, 0, 22, 0],
                                        [0, 1, 6, -16, -6, 14, -18, -22, 0, 22, 0])),
        'point-ahead': (1.2, _track([4, 0, 6, -28, 8, 70, -22, -24, 0, 26, 0],
                                    [6, -1, 8, -26, 8, 74, -26, -24, 0, 26, 0])),
        'encourage-clap': (1.0, _track([0, 2, 2, -6, -18, 6, -18, -22, 0, 22, 0],
                                       [0, 0, 0, -26, -14, 26, -14, -22, 0, 22, 0],
                                       [0, 2, 2, -6, -18, 6, -18, -22, 0, 22, 0])),
        'stretch-reach': (2.2, _track([0, -4, 0, -20, -70, 20, -70, -24, 0, 24, 0],
                                      [6, -2, 14, 10, -62, 40, -60, -24, 0, 24, 0],
                                      [-6, -2, -14, -40, -60, -10, -62, -24, 0, 24, 0])),
        'march-in-place': (1.0, _track([0, -3, 0, -36, 10, 30, -10, -22, -14, 22, 0],
                                       [0, 0, 0, -30, 5, 30, 5, -22, 0, 22, 0],
                                       [0, -3, 0, -30, -10, 36, 10, -22, 0, 22, -14])),
    },
    'pip': {
        'excited-hop': (.8, _track([0, 8, 4, -24, 0, 24, 0, -20, 0, 20, 0],
                                   [0, -26, 0, -34, -30, 34, -30, -16, -22, 16, -22],
                                   [0, 6, 4, -24, 0, 24, 0, -20, 0, 20, 0])),
        'big-wave': (1.2, _track([0, 0, -3, -28, 6, 34, -50, -20, 0, 20, 0],
                                 [0, 0, -5, -28, 6, 50, -46, -20, 0, 20, 0],
                                 [0, 0, -3, -28, 6, 30, -54, -20, 0, 20, 0])),
        'peek-out': (1.6, _track([-10, 6, -18, -30, 2, 18, -6, -24, 0, 18, 0],
                                 [-14, 8, -24, -32, 0, 20, -8, -24, 0, 18, 0])),
        'twirl': (1.3, _track([0, -2, 6, -40, -8, 40, -8, -18, 0, 26, -6],
                              [0, -4, 0, -44, -14, 44, -14, -22, -4, 22, 0],
                              [0, -2, -6, -40, -8, 40, -8, -26, -6, 18, 0])),
        'cheer-jump': (1.0, _track([0, 10, 6, -20, 4, 20, 4, -20, 0, 20, 0],
                                   [0, -30, 0, -26, -58, 26, -58, -18, -26, 18, -26],
                                   [0, 8, 6, -22, 4, 22, 4, -20, 0, 20, 0])),
        'tiptoe': (1.4, _track([0, -6, 6, -24, -6, 24, -6, -14, -8, 14, -4],
                               [3, -7, 8, -22, -8, 26, -8, -12, -4, 16, -8],
                               [0, -6, 6, -24, -6, 24, -6, -14, -8, 14, -4])),
    },
    'robot': {
        'antenna-scan': (2.0, _track([0, 0, 8, -30, 5, 30, 5, -22, 0, 22, 0],
                                     [0, 0, -8, -30, 5, 30, 5, -22, 0, 22, 0])),
        'arm-wave': (1.2, _track([0, 0, 0, -30, 5, 40, -50, -22, 0, 22, 0],
                                 [0, 0, 0, -30, 5, 54, -40, -22, 0, 22, 0],
                                 [0, 0, 0, -30, 5, 36, -56, -22, 0, 22, 0])),
        'beep-bounce': (.9, _track([0, 6, 0, -32, 8, 32, 8, -22, 0, 22, 0],
                                   [0, -10, 0, -30, -4, 30, -4, -22, 0, 22, 0])),
        'glide-turn': (1.8, _track([10, 0, 6, -24, 5, 36, 5, -14, 0, 30, 0],
                                   [0, 0, 0, -30, 5, 30, 5, -22, 0, 22, 0],
                                   [-10, 0, -6, -36, 5, 24, 5, -30, 0, 14, 0])),
        'power-down': (2.0, _track([0, 10, 14, -24, 22, 24, 22, -22, 0, 22, 0],
                                   [0, 16, 20, -20, 28, 20, 28, -22, 0, 22, 0])),
        'head-tilt': (1.4, _track([0, 0, 12, -30, 5, 30, -6, -22, 0, 22, 0],
                                  [0, 0, -12, -30, -6, 30, 5, -22, 0, 22, 0])),
    },
}


def catalog():
    rows = []
    n = {'character': 0, 'motion': 0}

    def add(kind, name, params):
        n[kind] += 1
        prefix = 'CHAR' if kind == 'character' else 'MOT'
        rows.append(dict(id=f'OG-CAST-{prefix}-{n[kind]:03}', kind=kind, name=name, params=params,
                         license='LicenseRef-StudioOriginal',
                         source='Odd Gym supporting cast, original procedural drawing',
                         usage='long compilation only; not used in Lot A shorts'))
    for role, spec in ROLES.items():
        for view in VIEWS:
            exprs = EXPRESSIONS if view != 'back' else ('neutral',)
            for e in exprs:
                add('character', f"{spec['name']} / {view} / {e}",
                    dict(role=role, view=view, expression=e, derived_from=spec['source']))
            if view == 'side':
                # side view carries all 8 expressions too, so each role has 8 per readable view
                pass
    for role, motions in MOTIONS.items():
        for name, (duration, tracks) in motions.items():
            add('motion', f"{ROLES[role]['name']} / {name}", dict(role=role, duration=duration, tracks=tracks))
    return rows


def pose(motion, t):
    return polish.pose({'params': {'tracks': motion['params']['tracks']}}, t % 1)


def _limb(d, pts, col, w):
    d.line(pts, fill=col, width=round(w), joint='curve')
    for x, y in (pts[0], pts[-1]):
        d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=col)


def face(d, role, x, y, expression, profile, s=1.):
    """Role-specific faces: robot uses LED shapes, others ink features."""
    if role == 'robot':
        col = '#2f8f86'
        d.rounded_rectangle((x - 20 * s, y - 11 * s, x + 20 * s, y + 13 * s), radius=4 * s, fill='#1f2b36')
        eyes = ((x,) if profile else (x - 9 * s, x + 9 * s))
        for q in eyes:
            if expression == 'laugh' or expression == 'happy':
                d.arc((q - 4 * s, y - 6 * s, q + 4 * s, y + 2 * s), 180, 360, fill=col, width=round(2 * s))
            elif expression == 'surprise':
                d.ellipse((q - 4 * s, y - 7 * s, q + 4 * s, y + 1 * s), outline=col, width=round(2 * s))
            elif expression == 'tired':
                d.line((q - 4 * s, y - 2 * s, q + 4 * s, y - 2 * s), fill=col, width=round(2 * s))
            elif expression == 'angry':
                d.polygon([(q - 4 * s, y - 6 * s), (q + 4 * s, y - 3 * s), (q + 4 * s, y + 1 * s),
                           (q - 4 * s, y + 1 * s)], fill=col)
            elif expression == 'sad':
                d.polygon([(q - 4 * s, y - 3 * s), (q + 4 * s, y - 6 * s), (q + 4 * s, y + 1 * s),
                           (q - 4 * s, y + 1 * s)], fill=col)
            elif expression == 'confused':
                d.rectangle((q - 3 * s, y - 5 * s - (2 * s if q > x else 0), q + 3 * s, y - (2 * s if q > x else 0)),
                            fill=col)
            else:
                d.rectangle((q - 3 * s, y - 5 * s, q + 3 * s, y), fill=col)
        mouth = {'happy': 'smile', 'laugh': 'open', 'surprise': 'o', 'sad': 'frown', 'angry': 'flat',
                 'tired': 'wave', 'confused': 'tilt'}.get(expression, 'flat')
        my = y + 7 * s
        if mouth == 'smile':
            d.arc((x - 7 * s, my - 5 * s, x + 7 * s, my + 3 * s), 0, 180, fill=col, width=round(2 * s))
        elif mouth == 'open':
            d.rectangle((x - 6 * s, my - 2 * s, x + 6 * s, my + 3 * s), fill=col)
        elif mouth == 'o':
            d.ellipse((x - 3 * s, my - 3 * s, x + 3 * s, my + 3 * s), outline=col, width=round(2 * s))
        elif mouth == 'frown':
            d.arc((x - 7 * s, my - 1 * s, x + 7 * s, my + 7 * s), 180, 360, fill=col, width=round(2 * s))
        elif mouth == 'wave':
            d.line([(x - 7 * s, my), (x - 3 * s, my - 2 * s), (x + 1 * s, my), (x + 5 * s, my - 2 * s)],
                   fill=col, width=round(2 * s))
        elif mouth == 'tilt':
            d.line((x - 6 * s, my - 1 * s, x + 6 * s, my + 2 * s), fill=col, width=round(2 * s))
        else:
            d.line((x - 6 * s, my, x + 6 * s, my), fill=col, width=round(2 * s))
        return
    big = 1.35 if role == 'pip' else 1.0
    eyes = (x,) if profile else (x - 8 * s * big, x + 8 * s * big)
    for i, q in enumerate(eyes):
        r = 2.6 * s * big
        if expression == 'laugh':
            d.arc((q - 4 * s, y - 6 * s, q + 4 * s, y + 1 * s), 180, 360, fill=INK, width=round(2 * s))
        elif expression == 'tired':
            d.line((q - 4 * s, y - 2 * s, q + 4 * s, y - 1 * s), fill=INK, width=round(2 * s))
        else:
            rr = r * (1.4 if expression == 'surprise' else 1)
            d.ellipse((q - rr, y - 3 * s - rr, q + rr, y - 3 * s + rr), fill=INK)
            if role == 'pip':
                d.ellipse((q - rr * .3, y - 3 * s - rr * .7, q + rr * .25, y - 3 * s - rr * .15), fill='white')
        sign = -1 if i == 0 else 1
        tilt = {'angry': sign * 3, 'sad': -sign * 2.5, 'confused': 3 * sign}.get(expression, 0)
        bw = 3 if role == 'coach' else 2
        if tilt or role == 'coach':
            by = y - 11 * s
            d.line((q - 5 * s, by - tilt * s, q + 5 * s, by + tilt * s), fill=INK, width=round(bw * s))
    if expression in ('happy',):
        d.arc((x - 7 * s, y, x + 7 * s, y + 9 * s), 0, 180, fill=INK, width=round(2 * s))
    elif expression in ('sad', 'angry'):
        d.arc((x - 6 * s, y + 5 * s, x + 6 * s, y + 13 * s), 180, 360, fill=INK, width=round(2 * s))
    elif expression in ('laugh', 'surprise', 'tired'):
        w, h = {'laugh': (8, 8), 'surprise': (4, 8), 'tired': (5, 4)}[expression]
        d.ellipse((x - w * s, y + 4 * s, x + w * s, y + (4 + h) * s), fill=INK)
    elif expression == 'confused':
        d.line([(x - 6 * s, y + 7 * s), (x - 2 * s, y + 5 * s), (x + 2 * s, y + 8 * s), (x + 6 * s, y + 6 * s)],
               fill=INK, width=round(2 * s))
    else:
        d.line((x - 5 * s, y + 6 * s, x + 5 * s, y + 6 * s), fill=INK, width=round(2 * s))


def character(role, channels=None, size=256, *, view='front', expression='neutral', look=1):
    """Draw a cast member on a transparent 256x256 canvas (feet baseline y=226), resized to size."""
    spec = ROLES[role]
    s = 2  # draw at 512 and downsample for clean lines
    im = Image.new('RGBA', (256 * s, 256 * s))
    d = ImageDraw.Draw(im)
    dx, dy, lean, lx, ly, rx, ry, fx, fy, gx, gy = channels or NEUTRAL
    base = 226
    legsum = spec['leg'] * 2
    hip = (128 + look * dx, base - legsum * .92 + dy)
    chest = (hip[0] + look * lean, hip[1] - spec['torso'])
    profile = view == 'side'
    hw, hh = spec['head']
    head = (chest[0] + (look * 4 if profile else 0), chest[1] - hh - (4 if role != 'pip' else 0))
    P = lambda p: (p[0] * s, p[1] * s)
    feet = ((128 + look * fx * (spec['leg'] / 33), base + fy * .8), (128 + look * gx * (spec['leg'] / 33), base + gy * .8))
    arm_scale = spec['arm'] / 27
    limb_w = {'coach': 12, 'pip': 7, 'robot': 9}[role]
    shoulder = 6 if profile else {'coach': 22, 'pip': 9, 'robot': 18}[role]
    from engine.rig import solve
    order = (0, 1) if view != 'back' else (1, 0)
    for j in order:
        sign = -1 if j == 0 else 1
        col = spec['body'] if j == 0 else spec['suit']
        origin = (hip[0] + sign * spec['hip_w'] * (0.3 if profile else 1), hip[1])
        knee, end = solve(origin, feet[j], spec['leg'], spec['leg'], -look)
        if role == 'robot':
            _limb(d, [P(origin), P(knee), P(end)], INK, limb_w * s)
            d.rounded_rectangle((*P((end[0] - 10, end[1] - 5)), *P((end[0] + 12 * look if look > 0 else end[0] + 10, end[1] + 4))),
                                radius=3 * s, fill=DARK, outline=INK, width=2 * s)
        else:
            _limb(d, [P(origin), P(knee), P(end)], col, limb_w * s)
            shoe = '#f7f1e3' if role == 'coach' else spec['accent']
            _limb(d, [P(end), P((end[0] + look * (13 if role == 'coach' else 9), end[1]))], shoe, limb_w * .9 * s)
    # torso
    if role == 'coach':
        top_w, bot_w = 26, 14
        d.polygon([P((chest[0] - top_w, chest[1])), P((chest[0] + top_w, chest[1])),
                   P((hip[0] + bot_w, hip[1])), P((hip[0] - bot_w, hip[1]))] if not profile else
                  [P((chest[0] - 9, chest[1])), P((chest[0] + 11, chest[1])), P((hip[0] + 8, hip[1])),
                   P((hip[0] - 8, hip[1]))], fill=spec['suit'], outline=INK, width=2 * s)
        if view != 'back':
            d.line([P((chest[0] - 10, chest[1] + 2)), P((chest[0], chest[1] + 26)), P((chest[0] + 10, chest[1] + 2))],
                   fill=spec['accent'], width=2 * s)
            d.ellipse((*P((chest[0] - 4, chest[1] + 24)), *P((chest[0] + 6, chest[1] + 32))), fill='#c9ccd2',
                      outline=INK, width=s)
        else:
            d.rectangle((*P((chest[0] - 14, chest[1] + 10)), *P((chest[0] + 14, chest[1] + 16))), fill=spec['accent'])
    elif role == 'pip':
        d.ellipse((*P((chest[0] - 15, chest[1] - 2)), *P((hip[0] + 15, hip[1] + 6))), fill=spec['suit'],
                  outline=INK, width=2 * s)
        if view != 'back':
            d.ellipse((*P((chest[0] - 4, chest[1] + 10)), *P((chest[0] + 4, chest[1] + 18))), fill=spec['accent'])
    else:
        d.rounded_rectangle((*P((chest[0] - (22 if not profile else 12), chest[1])),
                             *P((hip[0] + (22 if not profile else 12), hip[1] + 4))),
                            radius=8 * s, fill=spec['body'], outline=INK, width=3 * s)
        if view != 'back':
            d.rounded_rectangle((*P((chest[0] - 10, chest[1] + 12)), *P((chest[0] + 10, chest[1] + 30))),
                                radius=3 * s, fill='#1f2b36')
            for k in range(3):
                d.ellipse((*P((chest[0] - 7 + k * 6, chest[1] + 19)), *P((chest[0] - 3 + k * 6, chest[1] + 23))),
                          fill=(spec['accent'], GOLD, '#e86f5a')[k])
        else:
            d.rectangle((*P((chest[0] - 12, chest[1] + 10)), *P((chest[0] + 12, chest[1] + 34))), fill=DARK)
    # arms
    for j in (0, 1):
        sign = -1 if j == 0 else 1
        sh = (chest[0] + sign * shoulder * (1 if not profile else .5), chest[1] + 6)
        hand = (chest[0] + look * (lx if j == 0 else rx) * arm_scale,
                chest[1] + ((ly if j == 0 else ry) + 22) * arm_scale)
        elbow, end = solve(sh, hand, spec['arm'], spec['arm'], -sign * look)
        col = INK if role == 'robot' else (spec['body'] if j == 0 else spec['suit'])
        _limb(d, [P(sh), P(elbow), P(end)], col, limb_w * .85 * s)
        r = {'coach': 6, 'pip': 5, 'robot': 6}[role]
        if role == 'robot':
            d.arc((*P((end[0] - r, end[1] - r)), *P((end[0] + r, end[1] + r))), 30, 330, fill=DARK, width=3 * s)
        else:
            d.ellipse((*P((end[0] - r, end[1] - r)), *P((end[0] + r, end[1] + r))), fill=spec['skin'],
                      outline=INK, width=s)
    if role == 'coach' and view != 'back':
        # whistle cord already drawn; clipboard in the left hand for the coach silhouette
        hand = (chest[0] + look * lx * arm_scale, chest[1] + (ly + 22) * arm_scale)
        d.rounded_rectangle((*P((hand[0] - 9, hand[1] - 2)), *P((hand[0] + 9, hand[1] + 20))), radius=2 * s,
                            fill='#e6d2a8', outline=INK, width=2 * s)
    # head
    hx, hy = head
    if profile:
        hw = int(hw * .78)
    box = (*P((hx - hw, hy - hh)), *P((hx + hw, hy + hh)))
    if role == 'coach':
        d.rounded_rectangle(box, radius=10 * s, fill=spec['skin'], outline=INK, width=2 * s)
        # cap with brim (brim points along the look direction in profile)
        d.chord((*P((hx - hw - 1, hy - hh - 10)), *P((hx + hw + 1, hy - hh + 14))), 180, 360, fill=spec['body'],
                outline=INK, width=2 * s)
        bx0 = hx + (look * hw - (0 if profile else hw)) if profile else hx - hw - 6
        bx1 = bx0 + (22 if profile else 2 * hw + 12)
        if profile and look < 0:
            bx0, bx1 = hx - hw - 22, hx - hw + 2
        if view != 'back':
            d.rounded_rectangle((*P((min(bx0, bx1), hy - hh + 1)), *P((max(bx0, bx1), hy - hh + 6))), radius=2 * s,
                                fill=spec['body'], outline=INK, width=s)
    elif role == 'pip':
        d.ellipse(box, fill=spec['skin'], outline=INK, width=2 * s)
        tuft = [P((hx - 2, hy - hh)), P((hx - 8, hy - hh - 14)), P((hx + 2, hy - hh - 6)), P((hx + 10, hy - hh - 16)),
                P((hx + 6, hy - hh))]
        d.polygon(tuft, fill='#6ea85a', outline=INK, width=s)
        if view == 'back':
            d.ellipse((*P((hx - hw + 6, hy - hh + 6)), *P((hx + hw - 6, hy + 2))), fill='#c5a27a')
    else:
        d.rounded_rectangle(box, radius=6 * s, fill=spec['suit'], outline=INK, width=3 * s)
        d.line([P((hx, hy - hh)), P((hx, hy - hh - 16))], fill=INK, width=4 * s)
        d.ellipse((*P((hx - 6, hy - hh - 24)), *P((hx + 6, hy - hh - 12))), fill=GOLD, outline=INK, width=2 * s)
        if view == 'back':
            for k in range(3):
                d.line([P((hx - 14, hy - 8 + k * 8)), P((hx + 14, hy - 8 + k * 8))], fill=DARK, width=2 * s)
    if view != 'back':
        fxc = hx + (look * 6 if profile else 0)
        fy_ = hy + (4 if role == 'pip' else 2)
        face(_Scaled(d, s), role, fxc, fy_, expression, profile)
    return im.resize((size, size), Image.Resampling.LANCZOS)


class _Scaled:
    """ImageDraw proxy that multiplies coordinates by s (faces are authored in 256 units)."""

    def __init__(self, d, s):
        self.d, self.s = d, s

    def _c(self, v):
        if isinstance(v, (list, tuple)):
            return [self._c(x) for x in v] if v and isinstance(v[0], (list, tuple)) else [x * self.s for x in v]
        return v * self.s

    def __getattr__(self, name):
        fn = getattr(self.d, name)

        def call(xy, *a, **kw):
            return fn(self._c(xy), *a, **kw)
        return call


def silhouette(im):
    """Width, height and filled area of the alpha silhouette."""
    alpha = im.getchannel('A').point(lambda p: 255 if p > 40 else 0)
    box = alpha.getbbox()
    area = sum(1 for p in alpha.tobytes() if p)
    return box[2] - box[0], box[3] - box[1], area
