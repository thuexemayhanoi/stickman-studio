"""ZG01 · What If My Reflection Walked Out of the Gym Mirror?"""
from gags import *
MX = 250; GX, GY = MX, -620
SP = [(11, -620), (23, 620)]
def inside(w, m='idle', f='smirk', yaw=0, s=1., x=MX, lat=False, **k): return lambda: w.actor(MZ, x, -110, m, f, yaw=yaw, s=s, shadow=False, lat=lat, **k)
def box(w, x): b = w.b; w.shade(x + 20, -30, 150, 24); b.r(x - 110, -330, 220, 300, 10, '#e0b46c'); b.r(x - 84, -304, 168, 248, 6, sh('#e0b46c', -.08), 5); b.bolt(x, -180, 2.4, '#b9843a')
# 1 ----------------------------------------------------------------
def s1(w):
    t = w.t; w.cam(x=kf(t, (0, 40), (w.d, 10)), z=kf(t, (0, 1.06), (.5, .98), (w.d, 1.0)), shake=9 * (.42 < t < .6)); hx, hy = kf(t, (0, (GX - 20, GY)), (.30, (-52, -432), 'o'), (.46, (-52, -428)), (.95, (GX + 20, GY - 20), 'i')); out = t < .97
    rip = [(t, GX, GY), (t - .9, GX, GY)]
    def ins():
        w.actor(MZ, MX + 10, -100, [(0, 'idle'), (1., 'curl')], 'smirk', yaw=-12, s=.98, shadow=False, over=dict(hide='R') if out else None)
        if t > .95: w.grip(MZ, 'R', pink, .8)
    mirror(w, rip=rip, inside=ins, glow=.5 * (1 - ss(.9, 1.4, t))); box(w, -52)
    w.actor(Zc, -345, 0, [(0, 'flex'), (.55, 'jolt', .1), (1.0, 'point')], [(0, 'proud'), (.5, 'shock'), (1.0, 'yell')], yaw=kf(t, (0, 10), (.5, 10), (.66, 52)), talk=True, wind=.4)
    if t < .46: props.dumbbell(w.b, props.PK, 1.15, x=-52, y=-384)
    if out: bigarm(w, (GX + 40, GY - 20), (hx, hy), 70, (lambda b: props.dumbbell(b, props.PK, 1.15, y=40)) if t >= .46 else None)
    vfx.bang(w.b, t - .44, -52, -470, 120, '', dur=.35); vfx.mark(w.b, t - .58, -520, -900, '!', 170, dur=.9); w.title('WHAT IF MY REFLECTION\nWALKED OUT?', 0, 1.75, 150, 92, '#ffd23f')
# 2 ----------------------------------------------------------------
def s2(w):
    t = w.t; v = t * 560; x = -620 + v * .9; w.cam(x=x * .45 - 20, z=.93); crowd(w, [(11, -560), ('Coach Dot', 40), (23, 430)], m=['curl', 'SH019', 'press'], f=['happy', 'suspect', 'strain']); w.actor(Zc, x, 0, m='strut', gait=1, v=v, f='cocky', yaw=72, wind=.6)
    with w.b.at(*w.j[Zc]['neck']): w.b.s(f'M-36 -14Q0 10 34 -12L44 {70 + 8 * math.sin(t * 9)}L14 {76 + 8 * math.sin(t * 9)}L8 12L-10 12L-16 {90 + 8 * math.sin(t * 9)}L-46 {84 + 8 * math.sin(t * 9)}Z', '#fff')
def s3(w):
    t = w.t; u = w.at('what'); m = [(0, 'hips'), (u - .1, 'flex')]; w.cam(x=10, z=kf(t, (0, .96), (w.d, 1.10)), fy=1330); mirror(w, inside=inside(w, m, [(0, 'calm'), (u, 'smirk')], s=1.05, lat=True), k=1.42, glow=.35 * ss(u, u + .3, t)); w.actor(Zc, -290, 20, m, yaw=168, s=1.02); [vfx.twinkle(w.b, t - u - .1 - i * .18, MX + d, e, 54) for i, (d, e) in enumerate(((-230, -1050), (200, -900), (-120, -760)))]
def s4(w):
    t = w.t; a, b_, c = w.at('left'), w.at('right'), w.at('both'); i = 0 if t < b_ - .06 else 1 if t < c - .06 else 2; q = t - (0, b_ - .06, c - .06)[i]; w.flat(('#ff9a3c', '#3fb7e8', '#8f6be8')[i], rays=True); b = w.b
    with b.at(540, 1330, 0, lerp(1.18, 1.02, EASE['o'](cl(q * 4)))): w.actor(Zc, 0, 0, ('flexL', 'flexR', 'flex')[i], ('smirk', 'wink', 'cocky')[i], yaw=(-14, 14, 0)[i], t=t, wind=.3)
    w.screen(); [vfx.bang(b, q - .02 - .1 * k_, *p, 165, tx, dur=.9) for k_, (p, tx) in enumerate(((((880, 420), 'WOW'),), (((200, 420), 'BAM'),), (((170, 330), 'BOOM'), ((910, 330), 'BOOM')))[i])]; q < .07 and b.c.drawRect(skia.Rect.MakeWH(W, H), b.paint('#fff', .7 * (1 - q / .07)))
def s5(w):
    t = w.t; w.cam(x=90, z=kf(t, (0, 1.16), (.55, .95, 'o'))); k = math.sin(t * 3.1); zx = -60 + 130 * k; cx = 400 - 50 * k; mirror(w, x=-20, inside=inside(w, 'flex', 'smirk', x=-60 + 120 * k, s=1.05, lat=True))
    w.actor('Cleaner', cx, 10, '0 lean R:tip L:chongnanh ; .45 tiptoe R:press L:chongnanh ; .9 lean R:tip L:chongnanh ; lap', [(0, 'suspect'), (1.3, 'angry')], yaw=-46, s=1.); w.grip('Cleaner', 'R', lambda b: props.PR['ZG01'][2][1](b, 0), 1.15, -38 + 16 * math.sin(t * 7), dy=90, follow=0); w.actor(Zc, zx, 30, [(0, 'flex'), (1.1, 'flexL'), (2.1, 'flexR')], ['cocky', 'wink', 'proud'][int(t / 1.05) % 3], yaw=8 * k); w.actor('Coach Dot', -410, -120, 'SH023', 'flat', yaw=30, s=.78)
def s6(w):
    t = w.t; u = w.at('quit') - .05; w.cam(x=50, z=.94); mirror(w, x=120, inside=inside(w, 'arms', 'suspect', s=1.04, x=90))
    w.actor('Cleaner', 330 + ss(u + .12, w.d + .5, t) * 620, 0, [(0, 'SH042'), (u + .12, 'run', .08)], 'yell' if t < u else 'angry', yaw=-30 if t < u + .1 else 88); q = t - u + .12
    sx, sy, r = (kf(q, (0, (300, -700)), (.34, (40, -20), 'i')) + (kf(q, (0, 0), (.34, 470)),)) if q > 0 else (300, -700, 0)
    with w.b.at(sx, sy, r + 90 * (q > .34) * 0, .95): props.PR['ZG01'][2][1](w.b, 0)
    vfx.bang(w.b, q - .34, 40, -60, 110, '', dur=.35); w.actor(Zc, -270, 20, [(0, 'flex'), (u + .2, 'shrug')], [(0, 'cocky'), (u + .1, 'wow')], yaw=30)
# 3 ----------------------------------------------------------------
def s7(w):
    t = w.t; u = w.at('same') - .06; b = w.b
    if t < u: w.cam(x=MX - 30, z=kf(t, (0, 1.0), (u, 1.34)), y=-640); mirror(w, inside=inside(w, 'mostmuscular', 'plot', s=1.08), glow=.3); w.actor(Zc, -60, 120, 'point', 'wow', yaw=140, s=1.05); return
    q = t - u; k = lerp(1.3, 1, EASE['o'](cl(q * 4)))
    def half(n, x, yaw):
        with b.at(x, 860, 0, (2.05 if n == Zc else 2.33) * k): w.actor(n, 0, 845 if n == Zc else 905, 'idle', 'smirk', yaw=yaw, shadow=False, t=.4)
    split(w, lambda: half(Zc, 290, 16), lambda: half(MZ, 790, -16)); w.screen(); yy = 0; e = EASE['o'](cl(q * 2.4)); [vfx.twinkle(b, q - .2 - i * .12, x, y, 90) for i, (x, y) in enumerate(((250, 330), (800, 330), (540, 300)))]; b.t(540, 190, 'SAME HEADBAND', 104 * max(.01, EASE['back'](cl(q * 4))), '#ffd23f', 'lucky', 14, INK, fit=900)
def grin(b, x, y, k, dark=False):
    with b.at(x, y, 0, k):
        p = svg('M-330 -70Q0 30 330 -90Q270 170 0 170Q-270 170 -330 -70Z'); b.f(p, '#6b1a22', 14, .1)
        with b.clip(p):
            b.e(0, 180, 200, 90, '#f0707c', 0); [b.r(-322 + i * 92, -110, 90, 122 if i != 4 else 120, 16, '#fff', 6, .06) for i in range(7)]; b.p('46 18 142 18 142 -40 112 -20 92 -44 70 -14', '#6b1a22', 0); b.l('46 12 70 -14 92 -44 112 -20 142 -40', 7)
        b.l('M-356 -98Q-336 -60 -306 -62M356 -118Q336 -80 306 -80', 13)
def s8(w):
    t = w.t; b = w.b; w.screen(); e = EASE['o'](cl(t * 5)); sk = math.sin(t * 40) * 4 * (t < .25)
    for i, c in enumerate(('#ffb45a', '#4fa8d8')):
        with b.clip(poly([(0, 0), (W, 0), (W, 720), (0, 840)] if i == 0 else [(0, 840), (W, 720), (W, H), (0, H)])): b.c.drawRect(skia.Rect.MakeWH(W, H), b.paint('#fff' if i == 0 else '#dfe9f2')); b.soft(200, 560 + i * 900, 700, 220, c, .35, 60); grin(b, 540 + (1 - e) * (900 if i else -900), 410 + i * 700 + sk, 1.25)
    b.l([(-20, 842), (1100, 718)], 34); b.l([(-20, 842), (1100, 718)], 20, '#fff'); u = w.at('tooth') - .15
    for y in (400, 1100): vfx.twinkle(b, t - u, 668, y, 130); vfx.twinkle(b, t - u - .25, 630, y - 30, 80)
def s9(w):
    t = w.t; w.flat('#37b6c9', '#1f6f9a'); b = w.b; u = w.at('went'); g = EASE['io'](ss(u - 1.2, u + .9, t)); yr = min(10, 1 + int(t / max(.1, u) * 10))
    with b.at(540, 1330, 0, .84):
        x0 = 20; b.r(x0 - 14, -1180, 28, 1200, 12, '#dff8ff'); b.glow(x0, -600, 260, '#dff8ff', .5); w.actor(Zc, -270, 0, 'curl', 'strain', yaw=18, t=t * 1.6); w.grip(Zc, 'R', pink, .9)
        w.actor(MZ, 275, 0, [(0, 'hips'), (u + .2, 'flex')], [(0, 'calm'), (u - .3, 'smirk'), (u + .5, 'laugh')], yaw=-12, s=lerp(.62, 1.06, g))
        for i in range(12):
            q = (t * .85 + i / 12) % 1
            if t > .35: x = lerp(-200, 250, q); y = -560 - math.sin(q * math.pi) * (200 + 130 * h1(i)) + 60 * math.sin(i * 2.2); k = .55 * math.sin(math.pi * q) + .12; b.at(x, y, 20 * math.sin(t * 5 + i), k * 1.1).__enter__(); b.s('M-50 30C-56 -6 -40 -40 -16 -44C-20 -62 6 -64 8 -48C10 -36 -4 -30 -6 -22C10 -30 44 -28 48 2C48 26 20 36 -50 30Z', INK, 0); b.s('M-50 30C-56 -6 -40 -40 -16 -44C-20 -62 6 -64 8 -48C10 -36 -4 -30 -6 -22C10 -30 44 -28 48 2C48 26 20 36 -50 30Z', '#ffd23f', 5); b.c.restore()
        w.fx('hat kieu=theo h=sao n=22 m=#fff2b0 r=.45 co=.03', t % 1.2, (-200, -700), (250, -700), dur=1.2)
    w.screen(); b.r(80, 130, 330, 240, 22, '#fff'); b.r(80, 130, 330, 76, 22, '#e8433f'); b.t(245, 171, 'YEAR', 58, '#fff'); b.t(245, 294, str(yr), 138, INK); b.t(810, 240, 'WRONG\nSIDE!', 92, '#ffd23f', 'lucky', 13, INK, a=ss(u, u + .15, t))
def s10(w):
    t = w.t; u = w.at('stepping') + .12; z2 = w.at('through') + .1; sk = 26 * math.exp(-7 * max(0, t - u)) * (t > u) + 34 * math.exp(-6 * max(0, t - z2)) * (t > z2); w.cam(x=kf(t, (0, 200), (w.d, 40)), z=kf(t, (0, 1.12), (z2, .90)), fy=1390, shake=sk); g = ss(u - .35, z2, t); b = w.b
    mirror(w, rip=[(t * .9, GX, -560), (t - u, GX, -400), (t - z2, GX, -560)], glow=.9 * (1 - ss(z2, z2 + .6, t)), inside=(lambda: w.actor(MZ, MX, -110, 'walk', 'plot', yaw=-20, s=1.02, shadow=False, gait=1, v=t * 200)) if g < .05 else None)
    if g >= .05: w.fx('hao m=#ff9a2e m2=#fff0b0 h=3.2 v=3', t, (lerp(MX, 120, g), 0), dur=w.d * 1.4, k=1.25); w.actor(MZ, lerp(MX, 130, g), lerp(-90, 40, g), [(0, 'GD086'), (z2 - u + .5, 'mostmuscular')], [(0, 'plot'), (z2, 'yell')], yaw=-18, s=lerp(1.02, 1.30, g), t=max(0, t - u + .34)); w.fx('VC030', t - z2, (110, 0), k=1.1); w.fx('VC030', t - u, (200, 0), k=.7)
    w.actor(Zc, -400, 40, [(0, 'SH045'), (.9, 'scared')], [(0, 'wow'), (.5, 'shock')], yaw=46, s=.92); vfx.mark(b, t - z2, -400, -1040, '!!', 150)
# 4 ----------------------------------------------------------------
def s11(w):
    t = w.t; w.cam(x=150, z=kf(t, (0, 1.0), (w.d, 1.38)), y=kf(t, (0, -560), (w.d, -740))); mirror(w, x=420, glow=.2); w.actor(MZ, 190, 30, [(0, 'hold'), (.5, 'SH026')] and 'pinkylift', [(0, 'calm'), (w.at('between'), 'smirk')], yaw=-14, s=1.18, t=t * .6 + .5)
    w.grip(MZ, 'R', lambda b: (props.dumbbell(b, props.PK, 1.), b.eyes(0, 0, 26, 5)), .62, 0, dy=-95); vfx.twinkle(w.b, t - w.at('little'), w.j[MZ]['haR'][0] - 30, w.j[MZ]['haR'][1] - 130, 70); w.actor(Zc, -230, 130, 'SH049', 'wow', yaw=120, s=.9)
def s12(w):
    t = w.t; w.cam(x=20, z=kf(t, (0, 1.10), (w.d, 1.28)), y=-760, roll=-3, tint=('#3a1a5a', .28)); vfx.ray(w.b, 130, -800, t, a=.10, c='#ffd23f'); w.actor(MZ, 130, 0, [(0, 'hips'), (.12, 'point')], 'plot', yaw=-34, s=1.28, talk=True)
def s13(w):
    t = w.t; u = w.at('matching') - .1; w.cam(x=-250, z=kf(t, (0, 1.08), (u, 1.2), (w.d, 1.14)), y=-480, shake=4 * (t > .3)); w.actor(11, 120, -150, 'SH026', 'worry', yaw=-30, s=.78); w.actor('Coach Dot', -640, -150, 'SH023', 'flat', yaw=35, s=.78)
    J = w.actor(Zc, -250, 0, [(0, 'drop', .1), (.5, 'squat'), (u + .25, 'curl')], [(0, 'grit'), (.3, 'strain')], yaw=18 + 3 * math.sin(t * 46) * (t > .3)); 
    if t > .3: w.grip(Zc, 'R', pink, 1.05, 3 * math.sin(t * 50)); vfx.mark(w.b, t - u - .1, -40, -1120, 'HNNNG!', 110, '#fff', 1.2, 6)
    else: props.dumbbell(w.b, props.PK, 1.05, x=-310, y=-44)
    w.fx('hat kieu=no h=giot n=14 m=#7fd0ff co=.03 v=1.4 g=4', (t * 1.0) % .6, (-250, -900), dur=.6)
def s14(w):
    t = w.t; a, b_ = w.at('switch') - .08, w.at('lift') - .1; m = [(0, 'curl'), (a, 'curlL'), (b_, 'pinkylift')]; w.cam(x=-10, z=kf(t, (0, .90), (b_, .92), (w.d, 1.0)), fy=1310); mirror(w, x=20, y=-120, k=1.28); crowd(w, [(11, -560), (23, 560), (42, -420), (57, 440)], y=-170, s=.66, f=['wow', 'happy']); pair(w, m, f=[(0, 'grit'), (a, 'cocky'), (b_, 'strain')], x=(-290, 270), yaw=20, s=(1., 1.08), t=t)
    hz = 'R' if t < a or t >= b_ else 'L'; hm = 'L' if hz == 'R' else 'R'; w.grip(Zc, hz, pink, 1.0, dy=-26 if t < b_ else -84); w.grip(MZ, hm, pink, .95, dy=-34 if t < b_ else -100)
    for i, q in enumerate((.42, a + .42, b_ + .5)): vfx.bang(w.b, t - q, 0, -1010, 120, ('1-1', '2-2', '3-3')[i], '#54d07a', '#fff', '#1f7a4a', .9)
def s15(w):
    t = w.t; u = w.at("he's") - .08; b = w.b
    if t < u: w.cam(x=-250, z=kf(t, (0, 1.2), (.2, 1.75, 'back')), y=-800); w.actor(Zc, -270, 0, 'SH024', 'suspect', yaw=20); vfx.mark(b, t, -40, -1010, '?', 190, '#ffd23f', 1.); return
    q = t - u; r = w.at('shorts') - .15; f = 'strain' if t > r else 'suspect'; tw = math.sin(t * 34) * 5 * (t > r)
    def h(n, x, yaw): 
        with b.at(x + tw, 880 - 30 * ss(r, r + .2, t), 0, 2.15 if n == Zc else 2.44): w.actor(n, 0, 845 if n == Zc else 905, 'idle', f, yaw=yaw, shadow=False, t=.4)
    split(w, lambda: h(Zc, 285, 10), lambda: h(MZ, 795, -10), '#ff8a6a', '#6a7fe0'); w.screen(); t > r and b.t(540, 210, 'WEDGIE FACE', 120 * max(.01, EASE['back'](cl((t - r) * 4))), '#ffd23f', 'lucky', 15, INK, fit=900)
# 5 ----------------------------------------------------------------
def s16(w):
    t = w.t; u = w.at('he') - .02; w.cam(x=-10, z=kf(t, (0, .98), (w.d, 1.1)), y=-640); mirror(w, x=40, y=-120, k=1.28); w.actor(Zc, -290, 0, [(0, 'idle'), (.08, 'scratchnose')], 'think', yaw=24, look=(18, 0)); w.actor(MZ, 270, 0, [(0, 'idle'), (.3, 'scratchnose')], 'think', yaw=-24, s=1.08, lat=True); vfx.mark(w.b, t - u - .1, 20, -1130, '!', 170, dur=.9)
def s17(w):
    t = w.t; a = w.at('sneeze') - .30; k = w.at('ducks') - .15; v = w.at('disappears') - .05; w.cam(x=-10, z=kf(t, (0, .95), (a + .7, 1.0), (w.d, .98)), shake=14 * (0 < t - a - .74 < .25)); mirror(w, x=40, y=-120, k=1.28); b = w.b
    w.actor(Zc, -300, 0, [(0, 'idle'), (a, 'sneezefake'), (a + 1.7, 'SH031')], [(0, 'plot'), (a, 'sneeze'), (a + .7, 'achoo'), (a + 1.3, 'wink')], yaw=30); q = t - a - .74; vfx.bang(b, q, -40, -900, 200, 'ACHOO!', '#bff0ff', '#fff', '#2f8fc8', .8); w.fx('hat kieu=phun h=giot n=30 m=#8fdcff co=.03 v=2.2 xoe=.5 g=2', q, (-200, -780), (200, -700), dur=.7)
    if t < v: s = 1 - .72 * ss(k + .1, v, t); w.actor(MZ, 270, 0, [(0, 'idle'), (k - .25, 'sneezefake')], [(0, 'calm'), (k - .2, 'sneeze'), (k + .2, 'achoo')], yaw=-30, s=1.08 * max(.3, s), lat=True, t=t if t < k - .25 else t)
    else:
        z = v + .95; vfx.poof(b, t - v, 270, -420, 330); t < z and [w.fx('VC097', t - v - .1, (270, -420), k=.5), b.t(270, -430, '?', 230 + 20 * math.sin(t * 8), '#fff', 'lucky', 14, INK)]
        if t >= z: vfx.poof(b, t - z, 270, -500, 300); w.actor(MZ, 270, 0, 'jolt', [(0, 'dizzy')], yaw=-30, s=1.08 * EASE['back'](cl((t - z) * 5)), lat=True, t=t - z)
def s18(w):
    t = w.t; w.cam(x=-260, z=kf(t, (0, 1.5), (w.d, 1.85)), y=-800, tint=('#2a1a4a', .22)); vfx.ray(w.b, -260, -800, t, a=.12, c='#ffb01f'); w.actor(Zc, -260, 0, 'plot', 'plot', yaw=12, talk=True, look=(6 * math.sin(t * 5), 0)); k = EASE['back'](cl(t * 5))
    with w.b.at(-20, -1060, 8, .9 * k): w.b.glow(0, -60, 220, '#ffe08a', .9); w.b.e(0, -70, 62, 66, '#ffe04a'); w.b.r(-28, -14, 56, 46, 8, '#8d99ad'); w.b.l('M-20 -60Q-10 -90 0 -60Q10 -90 20 -60', 6)
ST = lambda w: [w.at('three') - .05 + i * .46 for i in range(3)]
def steps3(t, S_, d=150): return sum(d * EASE['io'](cl((t - q) / .36)) for q in S_)
def s19(w):
    t = w.t; S_ = ST(w); u = w.at('take') - .1; v = steps3(t, S_); w.cam(x=kf(t, (0, -40), (w.d, -420)), z=.92); mirror(w, x=430, y=-110, k=1.28); w.shade(-930, -60, 150, 24)
    with w.b.at(-930, -70): dict(sets.GYM)['water cooler'](w.b)
    w.actor(MZ, 290 + v * .32, 0, 'walk' if S_[0] < t < S_[2] + .36 else [(0, 'drop'), (1.1, 'idle')], 'calm', yaw=-40, s=1.06, gait=1, v=-v, lat=True); J = w.actor(Zc, -300 - v, 0, 'sneak' if S_[0] < t < S_[2] + .36 else [(0, 'drop'), (1.1, 'hips')], [(0, 'smile'), (u, 'plot')], yaw=52, gait=1, v=-v)
    if t < .55: w.grip(Zc, 'R', pink, 1.); w.grip(MZ, 'L', pink, .95)
    else: props.dumbbell(w.b, props.PK, 1., x=-210, y=-40); props.dumbbell(w.b, props.PK, .95, x=170, y=-36)
    for i, q in enumerate(S_): vfx.mark(w.b, t - q - .2, -300 - 150 * (i + 1), -1120, str(i + 1), 170, '#fff', .55); vfx.dust(w.b, t - q - .30, -300 - 150 * (i + 1))
def s20(w):
    t = w.t; S_ = [w.at('three') - .25 + i * .42 for i in range(3)]; v = steps3(t, S_, 120); w.cam(x=90 + v * .6, z=1.55, fy=1180); mirror(w, x=560, y=-90, k=1.5, glow=.35 + .3 * ss(S_[2], w.d, t), rip=[(t - S_[2], 500, -300)])
    for i in range(3):
        if t > S_[i] + .3: 
            with w.b.at(-20 + i * 120, 34, 0, 1, .34): w.b.e(0, 0, 62, 60, '#20406a', 0, 0, .35); w.b.e(-70, 10, 26, 40, '#20406a', 0, 0, .35)
    w.actor(MZ, 60 + v, 0, 'walk' if S_[0] < t < S_[2] + .36 else 'idle', 'calm', yaw=-55, s=1.1, gait=1, v=-v * 1.3); [(vfx.dust(w.b, t - q - .28, 60 + 120 * (i + 1), 10, 1.2), vfx.mark(w.b, t - q - .22, 60 + 120 * (i + 1) - 200, -560, str(i + 1), 170, '#ffd23f', .5)) for i, q in enumerate(S_)]
# 6 ----------------------------------------------------------------
def s21(w):
    t = w.t; u = w.at('he') - .05; w.cam(x=20, z=.90); mirror(w, x=430, y=-90, k=1.36, glow=.4 + .1 * math.sin(t * 6)); w.actor(Zc, -270, 0, [(0, 'idle'), (.35, 'wave')], [(0, 'smile'), (w.at('wave'), 'wink')], yaw=30); w.actor(MZ, 280, 0, [(0, 'idle'), (.7, 'wave')], [(0, 'calm'), (u, 'happy')], yaw=-30, s=1.08, lat=True); [vfx.twinkle(w.b, t - .5 - i * .35, -270 + d, -1080 + i * 40, 44, '#ffd23f') for i, d in enumerate((-150, 170, 120))]
def s22(w):
    t = w.t; w.cam(x=300, z=kf(t, (0, 1.45), (w.d, 1.75)), fy=1270); b = w.b; g = kf(t, (0, 0), (w.d, 1)); mirror(w, x=560, y=-70, k=1.6, glow=.9, rip=[((t * 1.3) % 1.1, 430, -130)]); w.fx('hat kieu=tu h=sao n=16 m=#dffaff r=1 co=.03', t % .9, (470, -260), dur=.9, k=.7)
    cast.shoe(b, lerp(190, 352, EASE['io'](g)), -12 - 46 * math.sin(math.pi * g), -1.3, -.35 * math.sin(math.pi * g), -1, '#fff', OR, 1.25); [b.l([(lerp(250, 400, EASE['io'](g)) + d, -190 - 46 * math.sin(math.pi * g)), (lerp(200, 300, g) + d, -900)], 2, INK, .0) for d in (0,)]; cast.muscle(b, (lerp(150, 280, g), -1150), (lerp(168, 330, EASE['io'](g)), -118 - 46 * math.sin(math.pi * g)), 74, 34, .3); cast.shoe(b, 40, -2, -1.3, 0, -1, '#fff', OR, 1.25); cast.muscle(b, (110, -1150), (26, -112), 74, 34, .3)
def s23(w):
    t = w.t; u = w.at('pop') - .03; w.cam(x=40, z=kf(t, (0, 1.05), (u, 1.1), (u + .15, .92, 'o')), shake=30 * math.exp(-6 * max(0, t - u)) * (t > u)); b = w.b; g = EASE['i'](cl((t - u + .30) / .34)); mirror(w, x=330, y=-80, k=1.4, glow=1. - .7 * ss(u + .2, w.d, t), rip=[(t - u, 330, -600), (t - u - .25, 330, -600)], inside=(lambda: w.actor(MZ, 330, -120, 'GD074', 'dizzy', yaw=0, s=1.04 * EASE['back'](cl((t - u) * 4)), shadow=False, t=.5 + (t - u) * .4)) if t > u + .06 else None)
    if t < u + .04: w.actor(MZ, lerp(200, 330, g), lerp(0, -430, g), 'sucked', 'shock', yaw=-25, s=1.08 * (1 - .84 * g), tilt=200 * g * g, sx=1 - .25 * g); w.fx('hat kieu=tu h=cham n=44 m=#dffaff r=1.5 co=.03', t, (330, -600), dur=u + .1)
    w.actor(Zc, -330, 0, [(0, 'idle'), (u, 'SH030')], [(0, 'plot'), (u, 'laugh')], yaw=28, wind=1.); vfx.poof(b, t - u, 330, -600, 560, n=12); vfx.bang(b, t - u, 330, -600, 380, 'POP!', dur=.95); q = t - u - .1; x, y = -330 + 250 * ss(0, .6, q) * 0 + lerp(330, -150, cl(q / .55)), -600 - 700 * math.sin(math.pi * cl(q / .55)) * .5 + 560 * cl(q / .55) ** 2; q > 0 and props.dumbbell(b, props.PK, 1.1, ang=q * 700 * (q < .55), x=x, y=y)
def s24(w):
    t = w.t; u = w.at('sign'); w.cam(x=40, z=kf(t, (0, .96), (w.d, 1.06)), fy=1320); mirror(w, x=300, k=1.34, inside=inside(w, 'SH033', 'cry', x=300)); x = kf(t, (0, 760), (1.0, 140, 'o')); w.actor('Cleaner', x, 0, 'walk' if t < 1. else 'holdup', [(0, 'calm'), (1., 'happy')], yaw=-80 if t < .95 else -12, gait=1, v=(760 - x)); j = w.j['Cleaner']
    with w.b.at((j['haL'][0] + j['haR'][0]) / 2, min(j['haL'][1], j['haR'][1]) + 60, 3 * math.sin(t * 7), .98): props.PR['ZG01'][3][1](w.b, t)
    w.actor(Zc, -300, 20, [(0, 'hips'), (u + .1, 'cheer')], [(0, 'smirk'), (u, 'laugh')], yaw=14); vfx.confetti(w.b, t - u, -60, -900, 60)
def s25(w):
    t = w.t; a = w.at('finger') - .35; r = w.at('best') - .1; w.cam(x=kf(t, (0, 60), (r, 110)), z=kf(t, (0, .96), (r, 1.05)), y=kf(t, (0, -500), (r, -580))); b = w.b; n = cl((t - r) / 1.0); txt = 'BEST\nOF 3?'; fx_, fy_ = lerp(130, 370, (n * 2) % 1 if n < 1 else 1), -860 + (190 if n >= .5 else 0)
    def write():
        full = [(x, y, c) for y, row in ((-850, 'BEST'), (-655, 'OF 3?')) for x, c in zip([250 + (i - (len(row) - 1) / 2) * (112 if len(row) == 4 else 96) for i in range(len(row))], row)]; [b.t(x, y, c, 176, '#2b7f9c', 'lucky') for x, y, c in full[:int(n * len(full) + .01)]]
    def ins(): w.actor(MZ, 270, -110, 'SH018', 'plot', yaw=-6, s=1.02, shadow=False)
    mirror(w, x=250, k=1.42, inside=ins, fog=.88 * ss(a - .2, a + .5, t), after=write)
    if t > a and n < 1.: k = EASE['o'](cl((t - a) * 2.5)); hx, hy = lerp(700, fx_ + 30, k), lerp(0, fy_ + 110, k); cast.muscle(b, (hx + 560, hy + 1100), (hx + 30, hy + 60), 100, 48, .12); cast.hand(b, hx + 24, hy + 50, -12, 'chi', 1, INK, 2.6)
    w.actor(Zc, -250, 70, [(0, 'cheer'), (r + .3, 'jolt'), (r + .9, 'scared')], [(0, 'laugh'), (r + .25, 'shock')], yaw=30, s=.96); e = w.t - (w.d - .62)
    props.dumbbell(b, props.PK, 1.1, x=-20, y=-24)
    if e > 0: bigarm(w, (290, -520), (lerp(260, 10, EASE['o'](cl(e / .5))), lerp(-420, -70, EASE['o'](cl(e / .5)))), 40)
F = sound
EP = Episode('ZG01', [
    Shot("Hey! That's my dumbbell!", s1, pre=.72, post=.30, fx=[(.0, 'glass plink', 1.1), (.0, F.whoosh(.35, 300, 2400), 1.), (.44, F.pop(1, 240), 1.3), (.6, F.suck(.45), .9), (.95, 'glass plink', .9)]),
    Shot('Every morning I go to Bolt Gym,', s2, post=.05, fx=[(i * .28, F.thud(150, .1, i, .9), .5) for i in range(7)]),
    Shot('face the big silver mirror and give the crowd what they came for.', s3, post=.16, fx=[('what', F.shimmer(.6), .9)]),
    Shot('Left arm. Right arm. Both arms.', s4, pre=.06, post=.38, fx=[('left', F.seq(.4, (F.thud(80), 0, 1), (F.snare(), 0, .7)), 1.5), ('right', F.seq(.4, (F.thud(90), 0, 1), (F.snare(2), 0, .7)), 1.5), ('both', F.seq(1., (F.thud(64, .7), 0, 1), (F.smash(), 0, .45)), 1.6)]),
    Shot('Usually the crowd is a guy trying to clean the mirror.', s5, post=.35, fx=[(.5, 'rubber squeak', 1.), (1.3, F.squeak(1300, .25), .9), (2.2, F.squeak(1700, .2), 1.)]),
    Shot('Today he quit.', s6, post=.55, fx=[('quit', F.seq(.6, (F.thud(140, .2), .18, 1), (F.click(1, 1500), .25, .8), (F.click(2, 1200), .34, .5)), 1.3), (('quit', .35), F.steps(4, .15), .8)]),
    Shot('See that enormous guy in there? Same orange headband.', s7, post=.12, fx=[(.1, 'bass footfall', 1.1), ('same', F.seq(.6, (F.whoosh(.25), 0, 1), (F.ding(1900), .12, .8)), 1.)]),
    Shot('Same chipped front tooth.', s8, post=.30, fx=[(0, F.whoosh(.25, 400, 2600), .9), ('tooth', F.plink(3100), 1.3), (('tooth', .22), F.plink(3900), 1.)]),
    Shot("Apparently all the muscle I've been building for ten years went to the wrong side of the glass.", s9, post=.42, fx=[(.3 + i * .32, F.pop(i, 300 + 40 * i), .5) for i in range(9)] + [('went', F.slide(True, .7), .8), ('glass', F.boing(150), .9)]),
    Shot("And now he's stepping through it.", s10, pre=.25, post=.75, fx=[(0, F.suck(.9), .9), (('stepping', .12), F.thud(50, .7), 1.9), (('through', .1), F.seq(1.2, (F.thud(46, .8), 0, 1), (F.rumble(1.), .05, .7), (F.smash(3), 0, .35)), 2.)]),
    Shot('He picks up my little pink dumbbell between two fingers.', s11, post=.2, fx=[('little', F.plink(2700), 1.1), ('between', F.squeak(2200, .12), .6)]),
    Shot('<d:Best lift wins the gym.>', s12, pre=.14, post=.2, fx=[(0, F.thud(56, .6), 1.5), (0, F.roll(.5), .4)]),
    Shot('I pick up a matching one.', s13, post=.65, fx=[(.3, F.creak(.8, 60), 1.1), ('matching', F.squeak(900, .5, 1.5), .9), (-.5, F.creak(.5, 90), .9)]),
    Shot('We curl. We switch hands. We lift them with our pinkies.', s14, pre=.12, post=.5, fx=[(.42, 'paired clicks', 1.), (('switch', .34), 'paired clicks', 1.), (('lift', .4), F.seq(.9, (F.ding(1760), 0, 1), (F.gasp(.6), .1, .8)), 1.)]),
    Shot("Wait. He's even copying the face I make when my shorts ride up.", s15, post=.45, fx=[(0, F.rewind(.3), .6), ("he's", F.whoosh(.22), .9), ('shorts', F.squeak(700, .5, 2.2), 1.2)]),
    Shot('I scratch my nose. He scratches his.', s16, post=.35, fx=[(.15, F.paper(.3, 3, 8), .9), ('he', F.paper(.3, 5, 8), .9), (('he', .1), F.pop(3, 520), 1.)]),
    Shot('I pretend to sneeze. He ducks into his elbow so hard he disappears for a second.', s17, post=.85, fx=[(('sneeze', .1), F.slide(True, .34, 500, 1100), .5), (('sneeze', .44), F.seq(.6, (F.cue('sneeze'), 0, 1.4), (F.boing(260, .4), .05, .4)), 1.6), ('disappears', F.seq(.5, (F.pop(1, 200, .16), 0, 1), (F.whoosh(.3), 0, .6)), 1.4), (('disappears', .9), F.seq(.9, (F.pop(1, 420), 0, 1), (F.boing(200), .05, .7)), 1.3)]),
    Shot('Oh, this is going to be fun.', s18, pre=.2, post=.3, fx=[(.0, F.ding(2093), .9)]),
    Shot('I put down the weight and take three steps toward the drinking fountain.', s19, post=.35, fx=[(.52, F.thud(170, .15), 1.1)] + [(('three', .25 + i * .46), F.seq(.2, (F.thud(190, .1, i), 0, 1), (F.tick(i), 0, .6)), 1.) for i in range(3)]),
    Shot('He backs up three steps toward the mirror.', s20, post=.28, fx=[(('three', .05 + i * .42), F.thud(62, .4), 1.7) for i in range(3)]),
    Shot('I give him a friendly little wave. He waves back.', s21, post=.25, fx=[('wave', F.chirp(2, 2400), .7), ('he', F.squeak(1500, .15), .7)]),
    Shot('One more step.', s22, pre=.15, post=.30, fx=[(0, F.roll(1.35), .9)]),
    Shot('Pop!', s23, pre=.34, post=1.0, fx=[(0, F.suck(.34), 1.), ('pop', F.seq(1.2, (F.pop(1, 190, .2), 0, 1.3), (F.thud(70, .5), 0, .8), (F.shimmer(.5), .1, .5)), 2.), (('pop', .66), F.jingle(), .5)]),
    Shot('The cleaner comes back with a sign. "Winner by reflection."', s24, post=.5, fx=[(i * .22, F.thud(160, .1, i), .5) for i in range(4)] + [('sign', F.fanfare(), .9), (('sign', .3), F.applause(1.4), .6)]),
    Shot('From inside the glass, a giant finger adds, <d:"Best of three?">', s25, post=.95, fx=[('inside', F.cue('steam'), .9), ('best', F.squeak(1900, .4, 1.3), .7), (('best', .5), F.squeak(2100, .4, 1.2), .7), (-.62, F.whoosh(.4, 300, 2200), 1.1), (-.1, F.thud(90), 1.3)]),
], moods=lambda e: ((0, 'big'), (e.t0[1], 'main'), (e.t0[5], 'stop'), (e.t0[6], 'main'), (e.t0[9], 'sneak'), (e.t0[10], 'main'), (e.t0[11], 'stop'), (e.t0[12], 'main'), (e.t0[15], 'sneak'), (e.t0[18], 'main'), (e.t0[21], 'stop'), (e.t0[22] + .4, 'big'), (e.t0[24], 'sneak')))
def cover(c, ep):
    b = Brush(c); w = Ctx(b, ep.id, ep.loc, ep.clips[9], .9, 1); w.cam(x=10, z=.98, fy=1640); w.b.glow(150, -700, 1100, '#bff4ff', .5); mirror(w, x=330, y=-70, k=1.5, glow=.5, rip=[(.55, 330, -640), (.3, 330, -640)]); w.fx('hao m=#ff9a2e m2=#fff0b0 h=3.2 v=3', .8, (190, 0), dur=2.2, k=1.3); w.actor(MZ, 190, 30, 'mostmuscular', 'yell', yaw=-16, s=1.3); w.actor(Zc, -330, 90, 'scared', 'shock', yaw=34, s=1.02); vignette(c); c.resetMatrix()
    with b.at(540, 250, -4): b.t(0, -60, 'MY REFLECTION', 138, '#fff', 'lucky', 20, INK, fit=980); b.t(0, 88, 'WALKED OUT!', 168, '#ffd23f', 'lucky', 22, INK, fit=980)
SEO = dict(title='What If My Reflection Walked Out of the Gym Mirror? 😳 #shorts', description="Every morning I flex for the big silver mirror at Bolt Gym. Today my reflection stepped out, stole my tiny pink dumbbell and challenged me to a lift-off.\n\nWho wins: skinny Zippy or Mirror Zip? Comment below!\nA new What If cartoon from Flexville every day. Subscribe so you don't miss the rematch.\n\nAnimated comedy. Voice made with AI.\n\n#shorts #whatif #cartoon #gymcomedy #stickman #animation",
    tags=['what if', 'what if my reflection', 'gym mirror', 'mirror comedy', 'stickman animation', 'gym comedy', 'funny cartoon', 'cartoon shorts', 'zippy', 'flexville', 'oddstick gym', 'animated shorts', 'sci fi comedy', 'gym humor'], hashtags=['#shorts', '#whatif', '#cartoon', '#gymcomedy', '#stickman'], pinned_comment='Best of three? 👀 Team Zippy or Team Mirror Zip? Vote below! 💪', made_for_kids=False)
