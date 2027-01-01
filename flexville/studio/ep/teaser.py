"""Fifteen seconds of Flexville: the opening line of eight episodes, each in its own world, built on the new roles, big props and tricks."""
from gags import *
import special, extras
from special import pose
XP = extras.XP; xp = lambda w, n, x=0, y=0, k=1., rot=0, t=None: extras.put(w.b, lambda b: XP[n][1](b, w.t if t is None else t), x, y, k, rot)
def head(w, a, b_, c='#ffd23f'):
    """WHAT IF + the idea of the episode"""
    w.screen(); k = EASE['back'](cl(w.t * 6)); b = w.b
    with b.at(540, 168, -2, max(.01, k)): b.t(0, -48, a, 62, '#fff', 'lucky', 12, INK); b.t(0, 40, b_, 104, c, 'lucky', 15, INK, fit=980)
def sky(w, c1, c2, y=0):
    c = w.b.c; w.screen(); c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)], [col(c1), col(c2)])))
# 1 ZG26 -----------------------------------------------------------
def s1(w):
    t = w.t; b = w.b; sky(w, '#2f9fe8', '#d8f3ff'); b.glow(860, 300, 620, '#fff3c0', .8)
    for i in range(7): k = .7 + .8 * h1(i); props.cloud(b, (h1(i + 20) * 1500 - t * 160 * k) % 1600 - 260, 420 + i * 190 + t * 130 * k, k, '#fff', .95)
    hop = abs(S_(t * 5.2)); gy = 1385 - 36 * hop - 60 * t
    with b.at(540, gy, 3 * math.sin(t * 3.4), .74):
        for n, x, f, k in (('Zippy', 30, 'laugh', .47), ('Coach Dot', -215, 'yell', .43), ('Ruby', 260, 'happy', .45)): w.actor(n, x, -762 - 80 * abs(S_(t * 5.2 + x * .01)), 'cheer' if n != 'Coach Dot' else 'point', f, yaw=18 if x < 0 else -14, s=k, shadow=False)
        extras.flyinggym(b, t)
        with b.at(-345, -772, 0, .5): beasts.bean(b, t, 'sit')
    px = lerp(-380, 1400, ss(-.25, 1.75, t)); [b.l([(px - 240 - i * 90, 1236 + i % 2 * 16), (px - 310 - i * 90, 1236 + i % 2 * 16)], 24 - i * 2, '#fff', .8 - i * .09) for i in range(8)]
    with b.at(px, 1330, -5, .74): extras.plane(b, t)
    for i in range(3): props.cloud(b, (i * 520 - t * 420) % 1700 - 320, 1620 + 90 * (i % 2), 2.0, '#fff', .96)
    head(w, 'WHAT IF', 'MY GYM FLOATED AWAY?')
S_ = math.sin
# 2 ZG06 -----------------------------------------------------------
def s2(w):
    t = w.t; b = w.b; w.cam(x=20, z=kf(t, (0, 1.08), (w.d, .98)), ep='ZG06', loc='Garage', tint=('#1a1040', .45)); special.timetunnel(b, 60, -640, t, 820)
    with b.at(40, 0, 0, 1.55): props.PR['ZG06'][0][1](b, t)
    u = .30; w.fx('VC030', t - u, (270, 0), k=.9)
    vfx.poof(b, t - u + .05, 300, -460, 330, '#fff2c0', dur=.5)
    if t > u: w.actor('Old Zippy', 290, 60, [(0, 'hips'), (1.0, 'shrug')], [(0, 'smile'), (.9, 'wink')], yaw=-24, s=.98 * EASE['back'](cl((t - u) * 6)))
    w.actor(Zc, -210, -118, 'run' if t < u + .12 else [(0, 'point')], 'strain' if t < u + .1 else 'shock', yaw=64 if t < u else 40, s=.94, shadow=False, wind=.8, t=t if t < u + .12 else t - u - .12)
    q = t - w.at('shoes') + .08
    if q > 0: [vfx.twinkle(b, q - i * .07, x, y, 74, '#ffe04a') for i, (x, y) in enumerate(((236, -10), (372, 0), (-160, -120)))]
    vfx.mark(b, t - u - .06, 40, -1030, '!?', 150, dur=.9); head(w, 'WHAT IF', 'DAD BUILT TOMORROW?', '#7fe0ff')
# 3 ZG43 -----------------------------------------------------------
def s3(w):
    t = w.t; b = w.b; L = .30; y = kf(t, (0, -900), (.10, -900), (L, 0, 'i')); sh_ = 30 * math.exp(-7 * max(0, t - L)) * (t > L); w.cam(x=10, z=kf(t, (0, .95), (w.d, 1.0)), shake=sh_, ep='ZG43', loc='Bolt Gym')
    b.r(-130, -1330, 760, 1330, 16, '#3f5f9a'); b.r(-90, -1290, 680, 1290, 8, '#120c2c'); g = rrect(-90, -1290, 680, 1290, 8)
    with b.clip(g): special.timetunnel(b, 250, -700, t, 620, ('#8f5cff', '#54d0ff', '#ff8ad8', '#ffd23f'))
    b.p('630 -1330 860 -1250 860 60 630 0', '#54b0e8'); b.t(742, -1060, '13', 120, '#fff')
    with b.at(170, y + 30, 0, .84): extras.bigshoe(b, max(0, t - .7) * .8, t > .7)
    vfx.dust(b, t - L, -40, 20, 2.4); vfx.dust(b, t - L, 560, 20, 2.4); vfx.bang(b, t - L, -100, -640, 170, 'THUD', dur=.6)
    hop = 190 * math.sin(math.pi * cl((t - L) / .42)) if t > L else 0; w.actor(Zc, -345, 40 - hop, 'scared' if t > L else 'hold', [(0, 'think'), (L, 'shock')], yaw=34, s=.86, wind=.6)
    with b.at(440, -620 + 14 * S_(t * 5), 0, .56): beasts.boo(b, t, 'wow', arms=.8)
    head(w, 'WHAT IF', 'MY LOCKER WAS A PORTAL?', '#c8a0ff')
# 4 ZG27 -----------------------------------------------------------
def s4(w):
    t = w.t; b = w.b; st = .5; w.cam(x=20, z=kf(t, (0, .96), (w.d, 1.05)), ep='ZG27', loc='Bolt Gym', shake=12 * (0 < t - st < .18), tint=('#4a1030', .22)); b.glow(210, -520, 900, '#ff6a2a', .5)
    w.actor('Steel Mask', -310, -300, 'flex', 'happy', yaw=16, s=.74); [w.grip('Steel Mask', s, pink, .62, dy=-20) for s in 'RL']
    with b.at(215, -330, 0, 1.04): beasts.lava(b, t, talk=.3 + .3 * S_(t * 12))
    [w.fx('hat kieu=phun h=tia n=16 m=#ffb02e co=.03 v=1.6 xoe=.9 g=3', (t + i * .3) % .8, (140 + i * 150, -1010), dur=.8, k=.6) for i in range(2)]
    b.r(-560, -330, 1160, 360, 12, '#8a5a34'); b.r(-590, -372, 1220, 56, 14, '#c98a4b'); b.t(170, -160, "GRAN'S GYM", 124, '#ffe9a0', 'lucky', 12, INK)
    k = abs(math.cos((t - st) * 7)) if t > st - .22 else 1
    with b.at(330, -378 - 170 * k): b.r(-62, -44, 124, 44, 10, '#e8433f'); b.r(-20, -130, 40, 92, 14, '#8a5a34'); cast.hand(b, 0, -120, 180, 'nam', 1, '#4a3038', 1.7)
    b.r(230, -392, 200, 18, 4, '#fff'); 
    with b.at(0, -392): w.fx('hao m=#ff8a2a m2=#ffe08a h=1.3 v=3', max(0, t - st), (330, 0), dur=2.4, k=.6)
    w.actor('Gran June', -330, 60, 'wave', 'happy', yaw=14, s=.74); head(w, 'WHAT IF', 'GRAN TRAINED VILLAINS?', '#ff9a4a')
# 5 ZG14 -----------------------------------------------------------
def s5(w):
    t = w.t; b = w.b; w.cam(x=10, z=.535, fy=1470, ep='ZG14', loc='Home'); u = .16; g = EASE['back'](cl((t - u) / .42)); F2 = -1290
    b.r(-1300, -3000, 2600, 3000 + F2, 0, '#bfe3d0', 0, .1); [b.l([(x, -2900), (x, F2)], 26, '#aed8c2', .8) for x in range(-1100, 1150, 130)]; b.r(-1300, F2 - 70, 2600, 70, 0, '#fff', 6)
    with b.at(-560, F2): dict(sets.HOME)['stove'](b)
    with b.at(600, F2 - 560): dict(sets.HOME)['kitchen shelf'](b)
    b.r(-1300, F2 - 8, 2600, 56, 0, '#b5793f'); b.r(-1300, F2 + 44, 2600, 130, 0, '#e8d8c0')
    with b.at(-60, F2 + 242): b.s('M-170 -262L-120 -200L-184 -150L-130 -110L-160 -50L-60 -66L0 -44L70 -70L150 -48L128 -112L180 -150L124 -196L172 -262Z', '#2a2038')
    J = w.actor(42, 380, F2, [(0, 'hold'), (u + .25, 'jolt'), (u + .9, 'hold')], [(0, 'calm'), (u + .2, 'shock'), (u + .9, 'smile')], yaw=-34, s=.86); w.grip(42, 'R', lambda b: (b.e(0, 0, 74, 16, '#fff'), b.s('M-36 -4L-36 -46C-60 -86 60 -86 36 -46L36 -4Z', '#e0a050'), b.s('M-24 -12L-24 -44C-40 -68 40 -68 24 -44L24 -12Z', '#ffd98a', 4)), 1.2, 0, dy=-46, follow=0)
    w.actor('Pip', 400, 0, 'aha', 'wow', yaw=-30, look=(0, 30), s=.80); w.actor(Zc, -60, 0, [(0, 'squat'), (u, 'hips')], [(0, 'strain'), (u, 'wow'), (u + .5, 'happy')], yaw=10, s=1., talk=True, over=dict(neck=max(0, 860 * g), sway=20 * S_(t * 6) * g))
    for i in range(12): q = t - u - .08; a = h1(i) * 6.28; q > 0 and b.p([(-60 + math.cos(a) * 420 * q + d, F2 - 60 - 760 * q * h1(i + 9) + 1500 * q * q + e) for d, e in ((0, 0), (40, 12), (12, 38))], '#e8d8c0')
    vfx.bang(b, t - u - .05, -60, F2 - 40, 260, '', dur=.35); head(w, 'WHAT IF', 'EVERY SQUAT MADE ME TALL?', '#9be36a')
SW = '0 wide L:dangcao R:chongnanh tw6 ; .4 wide L:dangcao R:chongnanh tw10 ha.03 ; .8 wide L:dangcao R:chongnanh tw6 ; lap'
# 6 ZG32 -----------------------------------------------------------
def s6(w):
    t = w.t; b = w.b; h1_, h2_ = .42, .95; hit = max(0, 1 - abs(t - h1_) * 9) + max(0, 1 - abs(t - h2_) * 9); w.cam(x=0, z=.96, ep='ZG32', loc='Garage', shake=16 * min(1, hit), tint=('#2a1060', .30)); v = .92 - .34 * ss(h1_, h1_ + .1, t) - .36 * ss(h2_, h2_ + .1, t)
    with b.at(330, 0): b.r(-190, -270, 380, 270, 10, '#7a5230'); b.r(-162, -242, 324, 214, 6, '#a8703f', 5); b.t(0, -135, 'BOSS', 110, '#ffd23f', 'lucky', 10, INK)
    w.actor('Boss Pip', 320, -270, 'point', 'laugh', yaw=-34, s=.66, wind=.7)
    for h in (h1_, h2_):
        q = t - h + .24
        if 0 < q < .26: x, y = lerp(180, -240, q / .24), lerp(-640, -560, q / .24); b.at(x, y, q * 1500, 1.5).__enter__(); props.cushion(b, '#ff5dc8', 150, 76, 0, 36); b.c.restore()
        vfx.bang(b, t - h, -250, -560, 210, '', dur=.3); vfx.mark(b, t - h, 112, -985, '-34', 130, '#ff4f5e', .6)
    w.actor(Zc if False else 'Hero Zippy', -270 - 50 * min(1, hit), 30, [(0, SW), (h1_, 'jolt', .05), (h1_ + .34, SW), (h2_, 'jolt', .05)], [(0, 'cocky'), (h1_, 'shock'), (h2_ - .1, 'worry'), (h2_, 'cry')], yaw=30, wind=.6, t=t, s=.84); w.grip('Hero Zippy', 'L', lambda b: props.PR['ZG32'][0][1](b, t), .86, 26, dy=30, follow=0)
    with b.at(-235, -880 + 6 * S_(t * 30) * min(1, hit)): extras.healthbar(b, t, v, '', .92)
    head(w, 'WHAT IF', 'MY SISTER WAS THE BOSS?', '#ff8ad8')
# 7 ZG36 -----------------------------------------------------------
def s7(w):
    t = w.t; b = w.b; sky(w, '#ffb07a', '#ffe9c0'); g = EASE['io'](cl((t - .05) / .62)); [props.cloud(b, 540 + d, y, .8, '#fff', .9) for d, y in ((-60, 420), (70, 640))]; b.r(0, 1600, W, 400, 0, '#c8a890', 0); b.r(300, 1560, 480, 60, 0, '#7cc45a', 6)
    def block(x, c, c2):
        b.r(x - 400, 330, 800, 1700, 6, c); [b.r(x - 400 + (i % 9) * 92 + (i // 9 % 2) * 40, 380 + (i // 9) * 76, 70, 26, 4, c2, 0, 0, .6) for i in range(126) if h1(i + x) > .45]; b.r(x - 424, 300, 848, 56, 8, '#fff2e0')
        for y in (1290,): b.r(x - 190, y, 380, 300, 10, '#fff'); b.r(x - 166, y + 24, 332, 252, 6, '#8fc8e8', 5); b.l([(x, y + 24), (x, y + 276)], 9, '#fff')
    block(40, '#c8746a', '#a85a54'); block(1000, '#7a8fd0', '#5f74b4')
    def room(x, wall, fn):
        b.r(x - 236, 500, 472, 700, 14, '#fff'); p = rrect(x - 206, 530, 412, 640, 8); b.f(p, wall, 7)
        with b.clip(p): fn()
        b.r(x - 262, 1170, 524, 50, 12, '#fff2e0')
    def zip_(): w.actor(Zc, 165, 1385, 'hips', [(0, 'calm'), (.3, 'wow'), (.8, 'shock')], yaw=24, s=.86, shadow=False, over=dict(hide='L'), talk=True)
    def pike(): w.actor('Mr. Pike', 905, 1375, [(0, 'arms'), (.78, 'jolt'), (1.1, 'hips')], [(0, 'suspect'), (.76, 'shock'), (1.15, 'suspect')], yaw=-28, s=.84, shadow=False)
    room(170, '#ffd9a8', zip_); room(930, '#cfd8f6', pike); b.r(619, 930, 62, 104, 14, '#3a3d4a'); b.e(650, 982, 21, 21, '#ffd23f' if t < .72 else '#ff5d5d', 5); x0, y0 = w.j[Zc]['shL']
    full = [(x0, y0), (330, 1060), (420, 1230), (540, 1180), (575, 960), (510, 820), (440, 900), (480, 1060), (560, 1090), (640, 1006)]; n = len(full) - 1; k = max(.35, g * n); i = int(min(n - 1e-6, k)); pts = full[:i + 1] + [(lerp(full[i][0], full[i + 1][0], k - i), lerp(full[i][1], full[i + 1][1], k - i))]; len(pts) < 3 and pts.insert(1, (lerp(pts[0][0], pts[-1][0], .5), pts[0][1] + 20)); special.noodle(b, pts, ('chi', 0), 1.05)
    if t > .3:
        with b.at(500, 822 if t > .55 else 822 - 400 * (1 - ss(.3, .55, t)), 0, .66): beasts.cat(b, t, cone=True)
    q = t - .74
    if q > 0: [b.arc(650, 982, 60 + 46 * i + 160 * (q % .4), 150, 300, 12, '#fff', 1 - (q % .4) * 2.2) for i in range(3)]; vfx.bang(b, q, 860, 1075, 150, 'DING!', '#ffe04a', '#fff', '#d0342c', .9)
    head(w, 'WHAT IF', 'MY ARMS NEVER STOPPED?', '#ffd23f')
# 8 ZG45 -----------------------------------------------------------
def s8(w):
    t = w.t; b = w.b; w.cam(x=0, z=kf(t, (0, .90), (w.d, .97)), ep='ZG45', loc='Rooftop'); y = kf(t, (0, -420), (.5, -860, 'back')); wv = w.at('blew') - .1
    with b.at(0, y): beasts.moon(b, t, 'happy' if t < wv else 'yell', 0, 470)
    if t > wv - .2:
        with b.at(-20, y + 330, -14, .95): props.PR['ZG45'][0][1](b, t)
    b.r(-800, -214, 1600, 60, 8, '#8a86b0'); b.r(-800, -160, 1600, 170, 0, '#5a4a70', 6)
    if t > wv: [b.arc(40, y + 290, 150 + i * 80 + ((t - wv) * 500) % 80, 20 + i * 2, 160 - i * 2, 15, '#fff', .85 - i * .2) for i in range(4)]
    for i, (x, c) in enumerate(((-470, PK_), (-250, '#3f8fe8'), (300, '#ffd23f'), (490, PK_))):
        with b.at(x + 20 * S_(t * 2 + i), -180 - (t ** 1.3) * (260 + 90 * h1(i)) - 30 * i, t * 60 * (1 if i % 2 else -1)): props.dumbbell(b, c, 1.15)
    lift = 300 * ss(wv, w.d + .3, t); w.actor(Zc, -300, 60 - lift, 'cheer' if t > wv else 'SH049', 'wow' if t < wv else 'laugh', yaw=24, s=.74, tilt=-10 * ss(wv, w.d, t), wind=.3); w.actor('Coach Dot', 330, 60 - lift * .5, 'holdup', 'wow', yaw=-24, s=.72, tilt=10 * ss(wv, w.d, t)); head(w, 'WHAT IF', 'THE MOON TAUGHT CLASS?', '#dfe8ff')
PK_ = props.PK
# 9 ----------------------------------------------------------------
def s9(w):
    t = w.t; b = w.b; w.flat('#ff9a2e', '#d8481f', y=1000); k = lambda i: EASE['back'](cl((t - i * .035) * 5))
    b.glow(540, 760, 900, '#fff0a0', .7)
    L = (('Steel Mask', 140, 1130, .72, 'flex', 'happy'), ('Giant Champion', 940, 1130, .74, 'flex', 'laugh'), ('Dad', 365, 1120, .66, 'cheer', 'happy'), ('Mr. Pike', 715, 1120, .66, 'arms', 'suspect'), ('Old Zippy', 110, 1290, .56, 'wave', 'smile'), ('Mom', 745, 1290, .58, 'hips', 'happy'), ('Coach Dot', 965, 1290, .56, 'point', 'happy'), ('Gran June', 290, 1410, .58, 'wave', 'smile'), ('Boss Pip', 860, 1430, .50, 'cheer', 'laugh'))
    for i, (n, x, y, s, m, f) in enumerate(L):
        if t > i * .035: w.actor(n, x, y + 500 * (1 - k(i)), m, f, yaw=(540 - x) * .05, s=s, shadow=False)
    with b.at(1000, 1440 + 400 * (1 - k(9)), 0, -.42, .42): beasts.bean(b, t)
    with b.at(105, 1450 + 400 * (1 - k(10)), 0, .5): beasts.boo(b, t, 'happy', arms=.8)
    w.actor(Zc, 540, 1450 + 500 * (1 - k(5)), 'flex', 'cocky', yaw=-6, s=.86, wind=.4, shadow=False); vfx.confetti(b, t, 540, 500, 90, 1.5); w.screen()
    with b.at(540, 190, -3, max(.01, EASE['back'](cl(t * 5)))): b.t(0, 0, 'FLEXVILLE', 210, '#fff', 'lucky', 26, INK, fit=960); b.t(0, 132, 'WHERE GYM GETS WEIRD', 66, '#ffe04a', 'lucky', 13, INK, fit=860)
T_ = .40; G_ = dict(pre=.09, post=.25)
EP = Episode('TEASER', [
 Shot('We just passed a plane.', s1, fx=[(0, 'whoosh wind', .7), (.25, 'jet whoosh', .8), (.1, 'boing', .4)], **G_), Shot('That old guy has my shoes.', s2, fx=[(0, 'treadmill whir', .5), (.28, 'poof', .8), ('shoes', 'sparkle', .5)], **G_), Shot("There's a foot in my locker.", s3, fx=[(.28, 'heavy thud', 1.3), (.0, 'whoosh', .6), (.8, 'rattle', .4)], **G_),
 Shot('Gran hired a lava monster.', s4, fx=[(.5, 'stamp thump', 1.), (.54, 'sizzle', .8), (.95, 'stamp thump', .7)], **G_), Shot('Good morning, upstairs neighbors.', s5, fx=[(.16, 'boing spring', .9), (.22, 'crack', .9), (.5, 'gasp', .5)], **G_), Shot('Pip gave me a health bar.', s6, fx=[(.42, 'arcade error', .7), (.44, 'cushion', .9), (.95, 'arcade error', .8), (.97, 'cushion', .9)], **G_),
 Shot('My hand just rang next door.', s7, fx=[(.05, 'elastic', .7), (.74, 'bell ding', 1.), (.56, 'cat meow', .5)], **G_), Shot('The Moon just blew a whistle.', s8, fx=[('blew', 'whistle', .9), (0, 'glow shimmer', .6)], **G_), Shot('Welcome to Flexville.', s9, fx=[(0, 'fanfare', .9), (.1, 'confetti burst', .8), (.5, 'cheer', .7)], pre=.12, post=.9)],
 moods=lambda e: ((0, 'main'), (e.t0[3], 'big')), seed=27, info=dict(title='Welcome to Flexville', set='Bolt Gym', partner='', roles='', guest=''))
if abs(EP.dur - 15) > .02: EP.shots[-1].post += 15 - EP.dur; EP.__init__('TEASER', EP.shots, EP.moods, 27, EP.info)
def cover(c, ep): ep.shots[8].cap = False; ep.frame(c, ep.t0[8] + .9)
SEO = dict(title='Welcome to Flexville | 15-second trailer #shorts', description="Eight strange days at the gym in fifteen seconds. Original cartoon by Flexville. The narration voice is AI-generated.", tags=['gym comedy', 'sci-fi comedy', 'cartoon shorts', 'flexville', 'zippy', 'what if'])
