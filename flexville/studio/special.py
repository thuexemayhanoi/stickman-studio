"""Special roles and film tricks the 50 scripts ask for and the regular cast does not cover.
Importing this module adds the roles to cast.CAST; the tricks are functions that take a Brush (b) or a shot context (w)."""
import math
import skia
from core import *
import cast, props, beasts, vfx, rig
from cast import D, CAST, tuft, goggles, stache, glasses, hair_cap, hair_bun, bob, tail_hair, visor, headband, overall, apron, vest, stripes, zipdeco, plain, belt, sash, dots
S_, C_ = math.sin, math.cos
# ---------------------------------------------------------------- hats, masks, capes (head units r = 100)
def beard(c='#f6f6fb', L=150):
    def front(b, f, cy, t):
        if cy < .05: return
        u = f * .6; w = S_(t * 2.2) * 5; b.s(f'M{u - 92} 4C{u - 108} 74 {u - 66} {L - 20} {u + w} {L}C{u + 66} {L - 20} {u + 108} 74 {u + 92} 4C{u + 82} 52 {u + 48} 70 {u} 70C{u - 48} 70 {u - 82} 52 {u - 92} 4Z', c)
        [b.l([(u + x, 92), (u + x * .8 + w * .6, L - 24 - abs(x) * .4)], 4, sh(c, -.22)) for x in (-38, -12, 14, 40)]; b.s(f'M{f} 20C{f + 12} 10 {f + 40} 14 {f + 54} 30C{f + 40} 36 {f + 12} 36 {f} 28C{f - 12} 36 {f - 40} 36 {f - 54} 30C{f - 40} 14 {f - 12} 10 {f} 20Z', c, 4)
    return None, front
def beret(c='#b8433f'):
    def front(b, f, cy, t): b.s('M-112 -58C-130 -120 -60 -156 10 -150C90 -146 138 -110 116 -66C60 -84 -50 -84 -112 -58Z', c); b.l([(6, -150), (14, -170)], 9, c); b.r(-96, -74, 192, 18, 9, sh(c, -.25), 4)
    return None, front
def hardhat(c='#ffc926'):
    def front(b, f, cy, t): b.s('M-102 -40C-104 -130 -50 -152 0 -152C50 -152 104 -130 102 -40Z', c); b.r(-16, -160, 32, 112, 12, sh(c, .25), 5); b.s('M-124 -40Q0 -74 124 -40Q128 -24 112 -24Q0 -56 -112 -24Q-128 -24 -124 -40Z', c)
    return None, front
def strawhat(c='#e9c46a'):
    def front(b, f, cy, t): b.s('M-66 -62L-56 -140Q0 -160 56 -140L66 -62Z', c); b.r(-66, -92, 132, 24, 4, '#c8433f', 4); b.e(0, -60, 150, 24, c); [b.l([(-130 + i * 29, -62 + abs(i - 4.5) * 1), (-118 + i * 29, -52)], 3.5, sh(c, -.25)) for i in range(10)]
    return None, front
def shako(c='#c8322f'):
    def front(b, f, cy, t): b.s('M-78 -66L-86 -232Q0 -254 86 -232L78 -66Z', c); b.r(-80, -92, 160, 28, 6, '#22242e'); b.star(f * .5, -158, 34, '#ffd23f'); b.s(f'M-14 -240C-50 -300 {-10 + S_(t * 6) * 10} -340 20 -330C50 -310 40 -262 18 -240Z', '#fff'); cy > -.2 and b.s(f'M{f - 74} -64Q{f} -92 {f + 74} -64Q{f * 1.3} -34 {f - 74} -64Z', '#22242e')
    return None, front
def crown(c='#ffcf3a', y=-84, k=1.):
    def front(b, f, cy, t):
        with b.at(0, y, 0, k): b.s('M-74 0L-92 -96L-44 -52L0 -116L44 -52L92 -96L74 0Q0 -22 -74 0Z', c); [b.e(x, yy, 11, 11, q, 4) for x, yy, q in ((-92, -100, '#ff5d6c'), (0, -120, '#5fd0ff'), (92, -100, '#ff5d6c'))]; b.r(-74, -22, 148, 24, 8, sh(c, -.1), 4)
    return None, front
def blindfold(c='#3f7fe8'):
    def front(b, f, cy, t):
        with b.clip(oval(0, 0, 104, 104)): b.s('M-110 -26Q0 -40 110 -26L110 22Q0 30 -110 22Z', c, 5)
        b.s(f'M92 -6Q{150 + S_(t * 4) * 8} -30 168 -16L150 6Q120 6 94 8Z', c, 5); b.l([(f - 40, -4), (f - 16, 2)], 5, sh(c, -.3)); b.l([(f + 16, 2), (f + 40, -4)], 5, sh(c, -.3))
    return None, front
def steelmask(c='#b9c3d0'):
    def front(b, f, cy, t):
        p = svg('M-112 20C-118 -90 -60 -128 0 -128C60 -128 118 -90 112 20L96 92Q50 118 0 118Q-50 118 -96 92Z'); g = f * .9
        if cy > 0: w = max(.5, cy); hole = union(rrect(g - 74 * w, -34, 148 * w, 58, 22), rrect(g - 40 * w, 30, 80 * w, 52, 14)); p = skia.Op(p, hole, skia.PathOp.kDifference_PathOp) or p
        b.f(p, c, None, .24); b.s(f'M{g - 15} -128L{g + 15} -128L{g + 11} -44L{g - 11} -44Z', sh(c, -.22), 5); [b.e(x, y, 8, 8, sh(c, .4), 4) for x, y in ((-92, -24), (92, -24), (-84, 62), (84, 62), (-56, -92), (56, -92))]
        for s in (-1, 1): b.s(f'M{s * 96} -74C{s * 150} -90 {s * 168} -130 {s * 160} -176C{s * 130} -150 {s * 100} -140 {s * 66} -108Z', '#f3ead2')
    return None, front
def heavybrow(c='#3a2a22'):
    def front(b, f, cy, t): cy > 0 and [b.s(f'M{f + s * 8} -44Q{f + s * 40} -74 {f + s * 78} -46Q{f + s * 42} -42 {f + s * 10} -26Z', c, 4) for s in (-1, 1)]
    return None, front
def cape(c='#c8322f', c2=None, L=620):
    def back(b, S, J, t):
        n, w = S['neck'], lambda i: S_(t * 4 + i * 1.3) * 22; p = svg(f'M{n[0] - 60} {n[1] + 6}C{n[0] - 150} {n[1] + 120} {n[0] - 190 + w(0)} {n[1] + L * .7} {n[0] - 220 + w(1)} {n[1] + L}Q{n[0] - 120} {n[1] + L - 46 + w(2)} {n[0] - 60} {n[1] + L + 6}Q{n[0] + 20} {n[1] + L - 50 + w(3)} {n[0] + 90} {n[1] + L}Q{n[0] + 150} {n[1] + L - 40} {n[0] + 214 + w(4)} {n[1] + L - 10}C{n[0] + 190 + w(0)} {n[1] + L * .6} {n[0] + 150} {n[1] + 120} {n[0] + 60} {n[1] + 6}Z'); b.f(p, c)
        with b.clip(p): [b.l([(n[0] + x * .3, n[1]), (n[0] + x + w(x), n[1] + L)], 16, c2 or sh(c, -.22), .8) for x in (-130, -20, 96)]
    return back
def singlet(c='#2f9f6a', txt=None, c2='#fff'):
    """a vest for the muscle build"""
    def mid(b, S, J):
        n, h, L, R = S['neck'], S['hip'], S['shL'], S['shR']
        if L[0] < R[0]: L, R = R, L
        p = svg(f'M{R[0] + 6} {R[1] - 34}L{R[0] + 44} {R[1] - 44}Q{n[0]} {n[1] + 96} {L[0] - 44} {L[1] - 44}L{L[0] - 6} {L[1] - 34}C{L[0] + 4} {L[1] + 80} {h[0] + 94} {h[1] - 110} {h[0] + 80} {h[1] + 4}L{h[0] - 80} {h[1] + 4}C{h[0] - 94} {h[1] - 110} {R[0] - 4} {R[1] + 80} {R[0] + 6} {R[1] - 34}Z'); b.f(p, c); b.l([(h[0] - 76, h[1] - 16), (h[0] + 76, h[1] - 16)], 9, c2); txt and b.t((n[0] + h[0]) / 2, lerp(n[1], h[1], .56), txt, 96, c2, fit=170)
    return mid
def sweater(kind='stripe', c='#ff7a4a', c2='#fff3dc'):
    """Gran's knitwear for giants"""
    def mid(b, S, J):
        n, h, L, R = S['neck'], S['hip'], S['shL'], S['shR']
        if L[0] < R[0]: L, R = R, L
        p = svg(f'M{R[0] - 34} {R[1] - 30}Q{n[0]} {n[1] - 84} {L[0] + 34} {L[1] - 30}C{L[0] + 40} {L[1] + 90} {h[0] + 104} {h[1] - 110} {h[0] + 92} {h[1] + 18}Q{h[0]} {h[1] + 34} {h[0] - 92} {h[1] + 18}C{h[0] - 104} {h[1] - 110} {R[0] - 40} {R[1] + 90} {R[0] - 34} {R[1] - 30}Z'); b.f(p, c)
        with b.clip(p):
            if kind == 'stripe': [b.l(f'M{R[0] - 60} {n[1] + 30 + i * 62}Q{n[0]} {n[1] + 62 + i * 62} {L[0] + 60} {n[1] + 30 + i * 62}', 27, c2) for i in range(6)]
            else: [props.duck(b, k=.52, x=n[0] + x, y=n[1] + 130) for x in (-96, 0, 96)]; [b.l(f'M{R[0] - 40} {y}q20 -12 40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0', 8, '#bfe6ff') for y in (n[1] + 150, n[1] + 180)]
            b.r(h[0] - 110, h[1] - 14, 220, 40, 6, sh(c, -.2), 5)
        b.r(n[0] - 46, n[1] - 52, 92, 34, 15, sh(c, .1))
    return dict(mid=mid, arm=c)
def sleeves(c):   # short knitted or cloth sleeves on the big arms
    def front(b, S, J): [cast.muscle(b, S['sh' + s], (lerp(S['sh' + s][0], S['el' + s][0], .62), lerp(S['sh' + s][1], S['el' + s][1], .62)), 0, 0, 0) for s in '']
    return front
def refshirt(b, n, a, w): [b.l([(x, 8), (x * 1.1, n + 24)], 11, INK) for x in (-36, -12, 12, 36)]; b.l([(-14, 6), (2, n * .44), (14, 6)], 4, '#e8433f'); b.r(-10, n * .42, 26, 18, 6, '#ffd23f', 4)
def tux(b, n, a, w): b.p(f'-15 4 15 4 20 {n + 28} -20 {n + 28}', '#fff', 4); b.p('-24 14 0 24 24 14 24 36 0 26 -24 36', '#e8433f', 4); [b.e(0, n * .5 + i * 26, 4, 4, INK, 0) for i in range(3)]
def uniform(c='#c8322f'): return lambda b, n, a, w: ([b.l([(-30, 30 + i * 30), (30, 30 + i * 30)], 9, '#ffd23f') for i in range(5)], [b.e(s * 32, 30 + i * 30, 7, 7, '#ffdf7a', 3) for s in (-1, 1) for i in range(5)], b.l([(0, 6), (0, n + 26)], 4))
def suitx(t_='x40'): return lambda b, n, a, w: (b.s(f'M{-a * .7} 6L0 {n * .5}L{a * .7} 6L{a * .3} 2L-{a * .3} 2Z', '#1f5f46', 4), b.e(0, n * .56, 32, 28, '#d8ff6a', 5), b.t(0, n * .56, t_, 27))
def labcoat(b, n, a, w): b.l([(-16, 4), (0, n * .5), (0, n + 26)], 5); b.l([(16, 4), (0, n * .5)], 5); b.r(14, n * .55, 26, 24, 3, '#dfe6ef', 4); b.l([(24, n * .55), (25, n * .42)], 6, '#e8433f')
CAST.update({
 'Old Zippy': D(band=OR, bottom=('shorts', OR), wrist=OR, hd=[beard()], s=1., over=dict(front=lambda b, S, J: b.e(S['anL'][0] + 34, S['anL'][1] + 40, 15, 9, '#e0392f', 3))),
 'Old Dad': D(top='#ffe08a', deco=overall('#4a78b8'), sleeve='#ffe08a', short=1, bottom=('pants', '#4a78b8'), hd=[tuft('#eef0f6', 3), goggles('#e0b020'), beard('#eef0f6', 128)], shoe=('#8a5a34', '#3c2a1e'), s=1., w=(54, 64), face='think'),
 'Steel Mask': D(body='muscle', bottom=('shorts', '#5a3a8a'), wrist='#8a93a5', hd=[steelmask()], face='calm', over=dict(back=cape('#7a2f8f', '#5a1f6f', 700))),
 'Multi Man': D(top='#2fa86a', deco=suitx(), sleeve='#2fa86a', bottom=('pants', '#1f5f46'), hd=[hair_cap('#1f5f46', '#1f5f46', False), glasses('square', '#d8ff6a', '#1f3f30')], shoe=('#d8ff6a', '#1f5f46'), s=.94, face='smirk'),
 'Madame Volt': D(top='#3a2f6a', deco=zipdeco('#ffe04a'), sleeve='#3a2f6a', bottom=('pants', '#3a2f6a'), hd=[tail_hair('#ffe04a', 1, L=190, tie='#ff5dc8'), glasses('round', '#ff5dc8', '#ffb8ee')], shoe=('#ff5dc8', '#fff'), s=1., face='plot', over=dict(back=cape('#ff5dc8', '#c8328f', 560))),
 'Giant Champion': D(body='muscle', bottom=('shorts', '#2f5fc8'), wrist='#ffd23f', hd=[tuft('#8a4a2a', 5), heavybrow('#8a4a2a')], face='happy', over=dict(mid=singlet('#2f5fc8', 'XXL'))),
 'Stripe Giant': D(body='muscle', bottom=('shorts', '#3a3f5c'), wrist='#ff7a4a', hd=[tuft('#c8a040', 3), heavybrow('#a07a2a')], face='love', over=dict(mid=sweater()['mid'])),
 'Duck Giant': D(body='muscle', bottom=('shorts', '#2f7f8f'), wrist='#3f9fd0', hd=[heavybrow('#2b2430'), stache('#2b2430', 42)], face='love', over=dict(mid=sweater('duck', '#3f9fd0')['mid'])),
 'Judge': D(top='#fff', deco=refshirt, sleeve='#fff', short=1, bottom=('pants', '#2c2d36'), hd=[hair_cap('#5a3b28', '#2c2d36')], shoe=('#2c2d36', '#fff'), s=.96, face='suspect'),
 'Cashier': D(top='#fff', deco=apron('#e8433f'), sleeve='#fff', short=1, bottom=('pants', '#4a4f63'), hd=[bob('#d07a2a', L=46), visor('#e8433f')], shoe=('#fff', '#e8433f'), s=.95, face='flat'),
 'Sculptor': D(top='#d9cbb8', deco=apron('#9a8a78'), sleeve='#d9cbb8', bottom=('pants', '#6a5a50'), hd=[beret(), stache('#3a2a22', 44), blindfold()], shoe=('#9a8a78', '#5a4a40'), s=.98, face='smile'),
 'Bandleader': D(top='#c8322f', deco=uniform(), sleeve='#c8322f', bottom=('pants', '#fff'), hd=[shako()], shoe=('#22242e', '#22242e'), s=.9, face='proud'),
 'Pianist': D(top='#22242e', deco=tux, sleeve='#22242e', bottom=('pants', '#22242e'), hd=[tail_hair('#8d93a3', 1, L=110), glasses('round')], shoe=('#22242e', '#5a5d6a'), s=.97, face='proud'),
 'Engineer': D(top='#fff', deco=vest('#ff8a2a'), sleeve='#5b6bc0', bottom=('pants', '#3a3f5c'), hd=[hardhat(), glasses('square')], shoe=('#8a5a34', '#3c2a1e'), s=.97, face='think'),
 'Farmer': D(top='#d0463f', deco=overall('#3f6fb0'), sleeve='#d0463f', bottom=('pants', '#3f6fb0'), hd=[strawhat(), stache('#b0703a', 36)], shoe=('#5a7a3a', '#3a4a2a'), s=.99, face='tired'),
 'Dance Teacher': D(top='#ff5dc8', deco=stripes('#ffe04a', 2), bottom=('shorts', '#5b4aa8'), hd=[bob('#3a2f55', True), headband('#ffe04a')], shoe=('#fff', '#ff5dc8'), s=.98, face='happy'),
 'Driver': D(top='#9a6a3c', deco=belt('#5a3a20'), sleeve='#9a6a3c', short=1, bottom=('pants', '#7a5230'), hd=[hair_cap('#2b2430', '#7a5230')], shoe=('#22242e', '#22242e'), s=.99, w=(52, 62), face='wow'),
 'Professor': D(top='#fff', deco=labcoat, sleeve='#fff', bottom=('pants', '#56627a'), hd=[tuft('#eef0f6', 7), glasses('round', '#e07a4a')], shoe=('#56627a', '#fff'), s=.95, face='think'),
 'Hero Zippy': D(band=OR, bottom=('shorts', OR), wrist=OR, face='cocky', over=dict(back=cape('#3f7fe8', '#2f5fb8', 560))),
 'Boss Pip': D(top='#ffd23f', deco=stripes('#ff8a3a'), bottom=('shorts', '#7a4fd0'), hd=[hair_cap('#8a5230', '#7a4fd0', badge=cast.badge_star), crown(y=-112, k=.9)], shoe=('#ff6f91', '#fff'), s=.66, hr=1.18, face='plot', over=dict(back=cape('#7a4fd0', '#5a2fb0', 400))),
 'Crown Zip': D(body='muscle', band=OR, bottom=('shorts', OR), wrist=OR, hd=[crown(y=-96, k=1.)], face='smirk'),
})
ROLES = ['Old Zippy', 'Old Dad', 'Steel Mask', 'Multi Man', 'Madame Volt', 'Giant Champion', 'Stripe Giant', 'Duck Giant', 'Judge', 'Cashier', 'Sculptor', 'Bandleader', 'Pianist', 'Engineer', 'Farmer', 'Dance Teacher', 'Driver', 'Professor', 'Hero Zippy', 'Boss Pip', 'Crown Zip']
# ---------------------------------------------------------------- bodies that break the rules
def noodle(b, P, hand=('nam', 0), k=1., w=26, side=1):
    """an arm of any length through the points P, with the orange wristband and a hand"""
    p = smooth(P); b.line(p, w * k); b.line(p, w * .16 * k, '#77757f', .55); (x0, y0), (x1, y1) = P[-2], P[-1]; a = math.degrees(math.atan2(x1 - x0, -(y1 - y0))) + hand[1]
    with b.at(x1, y1, a): b.r(-31 * k, 16 * k, 62 * k, 46 * k, 13, OR, None, .14)
    cast.hand(b, x1, y1, a, hand[0], side, INK, k)
def pose(m='idle', t=0.): return rig.sample(rig.get(m), t)['P']
def longneck(b, t, L=600, m='squat', f='happy', talk=0., yaw=0.): return cast.draw(b, 'Zippy', pose(m, t), math.radians(yaw), F=cast.getface(f), talk=talk, t=t, over=dict(neck=L, sway=S_(t * 1.7) * 26))
def family(b, t, f=('wow', 'yell', 'happy', 'shock'), run=0.):
    """Dad, Mom, Pip and Zippy in one waistband on one pair of legs"""
    bob_ = abs(S_(t * 11)) * 22 * run; b.soft(0, 6, 190, 26, '#0a1030', .32, 10); hy = -470 - bob_
    for s in (-1, 1): a = S_(t * 11 + (s > 0) * math.pi) * run; fx, fy = s * 60 + a * 170, -66 - max(0, -C_(t * 11 + (s > 0) * math.pi)) * 110 * run; kx = (s * 50 + fx) / 2 + 60 * run + s * 18; cast.limb(b, ((s * 46, hy), (kx, (hy + fy) / 2 - 10), (fx, fy)), 30, INK); cast.shoe(b, fx, fy + 66, math.radians(70 if run else s * 20), 0, s)
    for n, x, fc, m in (('Dad', -300, f[0], 'scared'), ('Zippy', 300, f[3], 'scared'), ('Mom', -104, f[1], 'point'), ('Pip', 112, f[2], 'cheer')):
        k = CAST[n].get('s', 1.) * (.98 if n != 'Pip' else 1.1); hp = cast.build(n); 
        with b.at(x * .66, hy - 60 + 455 * k, x * .05, k): cast.draw(b, n, pose(m, t + x), math.radians(x * .05), F=cast.getface(fc), t=t + x, shadow=False, over=dict(nolegs=True))
    p = svg(f'M-330 {hy - 96}Q0 {hy - 44} 330 {hy - 96}L306 {hy + 20}Q150 {hy + 70} 104 {hy + 118}L14 {hy + 124}L0 {hy + 84}L-14 {hy + 124}L-104 {hy + 118}Q-150 {hy + 70} -306 {hy + 20}Z'); b.f(p, OR); b.l(f'M-324 {hy - 66}Q0 {hy - 14} 324 {hy - 66}', 12, '#fff'); [b.l([(x, hy - 80 + 40 * (1 - abs(x) / 330)), (x, hy - 58 + 40 * (1 - abs(x) / 330))], 4, sh(OR, -.35)) for x in range(-280, 281, 40)]
def minizip(b, t, kind=0, k=.24):
    """one excuse from Mom's tracker: 0 blanket, 1 alarm clock, 2 asleep, 3 umbrella"""
    with b.at(0, 0, 0, k):
        if kind == 2: b.s('M-420 0C-440 -150 -200 -190 0 -180C200 -190 420 -150 400 0Z', '#6fa8e8'); b.r(-470, -90, 220, 96, 44, '#fff')
        m = ('idle', 'holdup', 'idle', 'hold')[kind]; f = ('tired', 'yell', 'tired', 'worry')[kind]; bl = dict(front=lambda b, S, J: b.s('M-96 -706C-200 -640 -236 -240 -206 -20Q0 20 206 -20C236 -240 200 -640 96 -706Q0 -640 -96 -706Z', '#8f7fe0')) if kind == 0 else None
        if kind != 2: J = cast.draw(b, 'Zippy', pose(m, t), 0, F=cast.getface(f), t=t, over=bl)
        else:
            with b.at(-360, -120, -84): cast.headball(b, 150); cast.band(b, rig.rot(0, 0, 0), 150, OR, t=t); cast.drawface(b, rig.rot(0, 0, 0), 150, dict(cast.getface('tired'), eo=0), 0, 1)
            [b.t(-200 + i * 60, -330 - i * 70 - (t * 50) % 50, 'Z', 90 - i * 12, '#fff', 'lucky', 12, INK) for i in range(3)]
        if kind == 1: 
            with b.at(0, -960, S_(t * 40) * 6, 1.5): props.PR['ZG18'][1][1](b, t)
        if kind == 3: x, y = J['haR']; b.tube([(x, y + 40), (x, y - 420)], 14, '#8a5a34'); b.s(f'M{x - 260} {y - 400}C{x - 220} {y - 640} {x + 220} {y - 640} {x + 260} {y - 400}Q{x + 195} {y - 440} {x + 130} {y - 400}Q{x + 65} {y - 440} {x} {y - 400}Q{x - 65} {y - 440} {x - 130} {y - 400}Q{x - 195} {y - 440} {x - 260} {y - 400}Z', '#e8433f')
def monday(b, t, c='#4a6fd0', run=1., day='MON'):
    """a calendar page in running shoes"""
    a = S_(t * 12) * run; b.soft(0, 4, 120, 16, '#0a1030', .3, 8)
    for s in (-1, 1): b.l([(s * 40, -150), (s * 44 + a * s * 50, -40 - max(0, a * s) * 50)], 20); 
    for s in (-1, 1):
        with b.at(s * 44 + a * s * 50, -max(0, a * s) * 50, 0, .62): props.shoe2(b, '#fff', c)
    with b.at(0, -abs(a) * 14, S_(t * 12) * 3 * run):
        for s in (-1, 1): b.l([(s * 130, -300), (s * 186, -240), (s * 150, -190 + a * s * 40)], 20); b.e(s * 150, -186 + a * s * 40, 22, 20, INK, 0)
        b.r(-140, -430, 280, 290, 24, '#fff'); b.r(-140, -430, 280, 82, 24, c); b.t(0, -388, day, 64, '#fff'); [b.r(x, -456, 18, 52, 7, '#c3cad6') for x in (-86, 68)]; b.eyes(0, -284, 90, 14); [b.l([(s * 66, -326), (s * 26, -312)], 9) for s in (-1, 1)]; b.l('M-30 -216Q0 -234 30 -216', 9)
def abtenant(b, t, i=0, look=0):
    """a mini ab on holiday: 0 sunglasses, 1 silk robe, 2 massage"""
    c = '#25242c'; b.r(-60, -130, 120, 104, 32, c, None, .3); b.soft(-20, -104, 26, 14, '#fff', .35, 7)
    if i == 1: b.s('M-72 -84C-86 -40 -84 -10 -76 0L76 0C84 -10 86 -40 72 -84L8 -40L-8 -40Z', '#e0669a'); b.r(-78, -40, 156, 15, 6, '#a83a6a', 4)
    if i == 0: b.r(-46, -100, 42, 28, 9, '#ffb02e', 5); b.r(6, -100, 42, 28, 9, '#ffb02e', 5); b.l([(-6, -90), (8, -90)], 7, '#ffb02e'); b.r(-40, -95, 30, 18, 6, '#3a2a10', 0); b.r(12, -95, 30, 18, 6, '#3a2a10', 0)
    elif i == 2: [b.l(f'M{s * 24 - 12} -84Q{s * 24} -94 {s * 24 + 12} -84', 6, '#fff') for s in (-1, 1)]
    else: b.eyes(0, -88, 42, 9, '#fff'); [b.e(s * 21, -87, 4, 6, INK, 0, 0) for s in (-1, 1)]
    b.l('M-16 -60Q0 -46 16 -60', 6, '#fff'); [b.l([(x, -28), (x, -4)], 11) for x in (-22, 22)]
# ---------------------------------------------------------------- film tricks
class recolor:
    """everything drawn inside is mapped by brightness from colour lo to colour hi: ice, clay, bronze, hologram"""
    LOOK = dict(ice=('#2a6fa8', '#eefbff', 1.), clay=('#7a4f38', '#e6c2a0', 1.), bronze=('#3a2a14', '#f0c060', 1.), holo=('#0a6f8f', '#b8fff4', .72), night=('#0c1236', '#8fa8e8', 1.), sepia=('#3c2613', '#ffe9c0', 1.), xray=('#dffcff', '#0a2a4a', 1.))
    def __init__(s, b, look='ice', a=None): lo, hi, al = s.LOOK[look]; s.b, s.lo, s.hi, s.a = b, rgb(lo), rgb(hi), al if a is None else a
    def __enter__(s):
        m = []
        for i in range(3): d = s.hi[i] - s.lo[i]; m += [d * .30, d * .59, d * .11, 0, s.lo[i]]
        s.b.c.saveLayer(None, skia.Paint(Alphaf=s.a, ColorFilter=skia.ColorFilters.Matrix(m + [0, 0, 0, 1, 0]))); return s.b
    def __exit__(s, *_): s.b.c.restore()
class silhouette:
    """flat cut-out of whatever is drawn inside; bl = blur for frosted glass"""
    def __init__(s, b, c='#131a3c', a=.85, bl=0): P = skia.Paint(Alphaf=a, ColorFilter=skia.ColorFilters.Blend(col(c), skia.BlendMode.kSrcIn)); bl and P.setImageFilter(skia.ImageFilters.Blur(bl, bl)); s.b, s.p = b, P
    def __enter__(s): s.b.c.saveLayer(None, s.p); return s.b
    def __exit__(s, *_): s.b.c.restore()
def blackhole(b, x, y, t, r=200, pull=()):
    """a swirling hole; pull = [(draw, angle, distance)] things being dragged in"""
    b.glow(x, y, r * 2.6, '#8f5cff', .7)
    for i in range(26): a = i * 2.4 + t * (5 - i * .12); d = r * (2.3 - ((t * .8 + i * .137) % 1) * 1.7); b.c.drawPath(_arc(x, y, d, math.degrees(a), 46), b.paint(['#c8a0ff', '#ff8ad8', '#7fd8ff'][i % 3], .75, 9 * (d / r) * .5 + 2))
    for fn, a, d in pull:
        u = (t * .55 + a * .3) % 1; q = a + u * 5; R = d * (1 - u) + r * .5
        with b.at(x + C_(q) * R, y + S_(q) * R * .8, u * 500, max(.1, 1 - u)): fn(b)
    for k, c in ((1.16, '#5a2fb0'), (1.06, '#2a1060')): b.e(x, y, r * k, r * k * .94, c, 0, 0)
    b.e(x, y, r, r * .94, '#07040f', 9, 0); [b.c.drawPath(_arc(x, y, r * .8 - i * r * .22, t * 260 + i * 130, 120), b.paint('#a87aff', .6 - i * .12, 7)) for i in range(3)]
def _arc(x, y, r, a0, da): p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r * .9, x + r, y + r * .9), a0, da); return p
def timetunnel(b, x, y, t, r=900, cs=('#ffd23f', '#ff8a3a', '#7fd8ff', '#8f5cff')):
    """years rushing past: clock rings coming at the viewer"""
    for i in range(9):
        u = (t * .7 + i / 9) % 1; R = r * u ** 2.2 * 1.6 + 20; a = ss(0, .2, u) * ss(1, .8, u); c = cs[i % len(cs)]
        b.c.drawCircle(x, y, R, b.paint(c, a * .8, 10 + 34 * u)); 
        for j in range(12): q = j * math.pi / 6 + t * (1 if i % 2 else -1); b.c.drawLine(x + C_(q) * R * .88, y + S_(q) * R * .88, x + C_(q) * R * 1.0, y + S_(q) * R, b.paint('#fff', a, 6 + 12 * u))
def rewind(w, k=1.):
    """tape running backwards: bars, colour bleed and a double arrow"""
    b = w.b; w.screen(); t = w.t
    for i in range(3): y = (1 - (t * 1.5 + i * .37) % 1) * (H + 300) - 150; b.c.drawRect(skia.Rect.MakeXYWH(0, y, W, 50 + 60 * h1(i)), b.paint('#fff', .22 * k)); [b.c.drawRect(skia.Rect.MakeXYWH(h1(j + i * 9 + int(t * 20)) * W, y + 8 + j * 9, 90 + 200 * h1(j), 5), b.paint('#fff', .7 * k)) for j in range(6)]
    [b.c.drawRect(skia.Rect.MakeXYWH(0, y, W, 3), b.paint('#0a1030', .16 * k)) for y in range(0, H, 9)]; x = 860 + 8 * S_(t * 20)
    for d in (0, 86): b.p([(x + d, 190), (x + d + 84, 130), (x + d + 84, 250)], '#fff', 12)
def freeze(w, k=1.):
    """the world on hold: cold light, hanging flakes and a frosted edge"""
    b = w.b; w.screen(); b.c.drawRect(skia.Rect.MakeWH(W, H), b.paint('#8fd8ff', .20 * k)); S = skia.GradientShader.MakeRadial(skia.Point(540, 860), 1150, [col('#dff6ff', 0), col('#dff6ff', 0), col('#dff6ff', .85 * k)], [0, .62, 1]); b.c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=S)); [b.star(h1(i) * W, h1(i + 60) * H, 8 + 14 * h1(i + 30), '#fff', 6, .28, i, ol=0) for i in range(44)]
def torch(b, x, y, ang, L=900, w=210, c='#fff3b0'):
    """a flashlight beam"""
    with b.at(x, y, ang): b.c.drawPath(poly([(-16, 0), (16, 0), (w, -L), (-w, -L)]), skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, -L)], [col(c, .62), col(c, 0)])))
def clones(w, name, n, x0, x1, m, f='happy', y=-60, s=.5, **k):
    """Multi Man filling the floor, one copy popping out after another"""
    for i in range(n):
        u = w.t * 9 - i * .5
        if u > 0: r = i // 8; w.actor(name, lerp(x0, x1, ((i % 8) + .5 * (r % 2)) / 7.5), y - 150 * (n // 8 - r), m[i % len(m)] if isinstance(m, (list, tuple)) else m, f, s=s * (1 - .08 * (n // 8 - r)) * EASE['back'](cl(u)), yaw=20 * S_(i * 2.1), t=w.t + i * .31, **k)
TRICKS = dict(blackhole=lambda b, t: blackhole(b, 0, -500, t, 230, [(lambda b: props.dumbbell(b), .5, 560), (lambda b: props.sock(b, '#3f8fe8'), 2.6, 620), (lambda b: props.cushion(b, '#ffd23f'), 4.5, 590)]), timetunnel=lambda b, t: timetunnel(b, 0, -500, t, 520), ice=lambda b, t: _look(b, t, 'ice'), clay=lambda b, t: _look(b, t, 'clay', 'Mirror Zip'), bronze=lambda b, t: _look(b, t, 'bronze'), holo=lambda b, t: _look(b, t, 'holo'), shadow=lambda b, t: _sil(b, t), frosted=lambda b, t: _sil(b, t, '#3f6f8f', .8, 16), torch=lambda b, t: (b.r(-400, -1000, 800, 1000, 30, '#1a2150'), torch(b, 0, -60, S_(t) * 20)))
def _look(b, t, k, n='Zippy'):
    with recolor(b, k): cast.draw(b, n, pose('flex', t), .2, F=cast.getface('cocky'), t=t)
def _sil(b, t, c='#131a3c', a=.9, bl=0):
    with silhouette(b, c, a, bl): cast.draw(b, 'Zippy', pose('flex', t), .2, F=cast.getface('cocky'), t=t, shadow=False)
BODIES = {'long neck Zippy': lambda b, t: longneck(b, t, 420), 'four in one family': lambda b, t: family(b, t), 'excuse: blanket': lambda b, t: minizip(b, t, 0, .8), 'excuse: alarm': lambda b, t: minizip(b, t, 1, .7), 'excuse: asleep': lambda b, t: minizip(b, t, 2, .8), 'excuse: umbrella': lambda b, t: minizip(b, t, 3, .7), 'Monday runner': lambda b, t: b.at(0, 0, 0, 1.7).__enter__() and (monday(b, t), b.c.restore()), 'ab, sunglasses': lambda b, t: b.at(0, 0, 0, 3.4).__enter__() and (abtenant(b, t, 0), b.c.restore()), 'ab, silk robe': lambda b, t: b.at(0, 0, 0, 3.4).__enter__() and (abtenant(b, t, 1), b.c.restore()), 'ab, massage': lambda b, t: b.at(0, 0, 0, 3.4).__enter__() and (abtenant(b, t, 2), b.c.restore()), 'mile-long arm': lambda b, t: noodle(b, [(-420, -100), (-200, -760), (80, -300), (260, -700), (420, -520)], ('xoe', 0), 1.6)}
