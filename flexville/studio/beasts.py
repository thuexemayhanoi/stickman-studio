"""Animals and impossible guests. Origin = feet, facing right unless noted."""
from core import *
from props import *
import cast
def bean(b, t=0., pose='stand', F='happy', talk=0., whistle=True, ears=0.):
    """the corgi: short legs, red whistle, tiny blue sweatband"""
    run = pose == 'run'; sit = pose == 'sit'; o, w, cr = '#f0a04b', '#fff', '#fff6ea'; bob = abs(math.sin(t * 11)) * 16 if run else math.sin(t * 3) * 2; wag = math.sin(t * (14 if pose != 'sit' else 9)) * 16
    b.soft(0, 4, 190, 22, '#0a1030', .3, 9)
    with b.at(0, -bob):
        if sit: b.s('M-120 -6C-170 -60 -130 -150 -60 -190L40 -200C70 -120 70 -40 50 0L-100 0Z', o); b.s('M0 -170C50 -150 60 -60 44 -4L0 -4Z', w, 5); b.r(20, -60, 44, 60, 18, w); b.e(-70, -20, 56, 26, sh(o, -.06)); b.e(-30, -6, 36, 14, w); hx, hy = 40, -250
        else:
            for i, x in enumerate((-120, -60, 60, 112)): a = math.sin(t * 15 + i * 1.7) * 34 if run else 0; b.tube([(x, -70), (x + a, -14)], 36, w if i % 2 else cr); b.e(x + a + 8, -9, 27, 13, w, 6)
            with b.at(-170, -150, wag - 20): b.s('M0 20C-30 0 -50 -40 -30 -60C-6 -60 20 -20 22 6Z', o)
            b.s('M-170 -110C-176 -190 -100 -196 0 -192C90 -196 150 -190 150 -110C150 -50 100 -44 0 -44C-100 -44 -160 -50 -170 -110Z', o); b.s('M70 -186C150 -180 156 -60 96 -48C50 -50 40 -150 70 -186Z', w, 5); hx, hy = 150, -240
        with b.at(hx, hy, math.sin(t * 2.3) * 2):
            for s, x in ((-1, -66), (1, 46)):
                with b.at(x, -50, s * (10 + ears * 20 + math.sin(t * 5) * 2)): b.s('M-36 20C-44 -40 -14 -92 0 -104C14 -92 44 -40 36 20Z', o); b.s('M-16 10C-20 -30 -6 -62 0 -70C6 -62 20 -30 16 10Z', '#ffb9a8', 4)
            b.s('M-100 -6C-104 -76 -50 -92 0 -92C50 -92 96 -70 96 -10C96 40 50 66 0 66C-56 66 -98 44 -100 -6Z', o); b.s('M-16 -90C-20 -50 -60 -20 -66 20C-50 72 70 72 78 18C66 -20 24 -50 20 -90Z', w, 0, .06)
            b.s('M-98 -46Q0 -96 92 -48L90 -22Q0 -70 -98 -18Z', '#3f8fe8', 6); [b.e(x, -4, 11, 15, INK, 0, 0) for x in (-30, 42)]; [b.e(x - 3, -9, 4, 5, '#fff', 0, 0) for x in (-30, 42)]; b.e(8, 18, 16, 11, INK, 0)
            m = max(talk, .5 if F == 'happy' else 0); b.s(f'M-22 30Q8 44 38 30Q34 {38 + 44 * m} 8 {40 + 44 * m}Q-18 {38 + 44 * m} -22 30Z', '#7a2230', 5); m > .2 and b.s(f'M-4 {48 + 10 * m}Q8 {42 + 10 * m} 20 {48 + 10 * m}L18 {44 + 52 * m}Q8 {52 + 56 * m} -2 {44 + 52 * m}Z', '#ff8a9a', 4)
        if whistle: b.l([(hx - 50, hy + 58), (hx - 6, hy + 92), (hx + 50, hy + 58)], 6, '#e8433f'); b.r(hx - 24, hy + 84, 34, 24, 9, '#e8433f', 5)
def boo(b, t=0., F='happy', talk=0., arms=0., solid=.80, yaw=0.):
    """the ghost next door: translucent mint with floating sneakers"""
    f = math.sin(t * 2.4) * 16; b.soft(0, 0, 130, 20, '#0a3030', .16, 10)
    with b.alpha(solid):
        with b.at(0, -130 + f): 
            wv = lambda i: math.sin(t * 4 + i * 1.4) * 12; b.glow(0, -360, 430, '#a8ffe0', .30)
            for s in (-1, 1): b.s(f'M{s * 120} -330C{s * 190} {-330 - arms * 90} {s * 230} {-270 - arms * 200} {s * 236} {-220 - arms * 260}C{s * 210} {-200 - arms * 200} {s * 160} {-230 - arms * 60} {s * 118} -240Z', '#c8ffe9')
            b.s(f'M-160 -40C-176 -300 -190 -640 0 -640C190 -640 176 -300 160 -40Q{130} {20 + wv(0)} 104 -30Q{78} {-70 + wv(1)} 52 -24Q{26} {24 + wv(2)} 0 -26Q{-26} {-70 + wv(3)} -52 -24Q{-78} {20 + wv(4)} -104 -30Q{-130} {-60 + wv(5)} -160 -40Z', '#c8ffe9', None, .10); b.s('M-120 -420C-120 -560 -60 -606 -30 -606C-90 -560 -96 -440 -90 -330Z', '#fff', 0, 0, .7)
            with b.at(0, -470): cast.drawface(b, rig_eye(yaw), 130, cast.getface(F), talk, 1 if (t * .8) % 3.6 < .12 else 0, INK, t)
    for s in (-1, 1):
        with b.at(s * 66, -8 + math.sin(t * 2.4 + 1 + s) * 9 - 20, 0, s * .82, .82): shoe2(b, '#eafff7', '#3fd0a0')
def rig_eye(y=0, p=0): import rig; return rig.rot(p, y, 0)
def pigeon(b, t=0., fly=0., tie=True, k=1., hat=False):
    with b.at(0, 0, 0, k):
        b.soft(0, 2, 90, 12, '#0a1030', .25, 7); [b.l([(x, -34), (x, -4), (x + 20, 0)], 9, '#ff8a5a') for x in (-12, 20)]; n = math.sin(t * 8) * 5 * (1 - fly)
        b.s('M-120 -60C-90 -130 0 -150 60 -120C70 -70 40 -24 -10 -28C-60 -30 -90 -40 -140 -44Z', '#8d9ab8'); w = math.sin(t * 22) * 60 * fly; b.s(f'M-60 -96C-20 {-130 - w} 30 {-110 - w} 30 -76C0 -50 -50 -54 -90 -62Z', '#6f7c9c'); b.s('M20 -130C16 -190 40 -210 66 -208C96 -206 104 -176 92 -150C84 -120 60 -104 30 -104Z', '#5f9a8f')
        with b.at(n, 0): b.e(66, -186, 40, 37, '#8d9ab8'); b.e(78, -194, 12, 12, '#fff', 4); b.e(81, -193, 5, 6, INK, 0); b.p('98 -192 134 -180 100 -172', '#ffb02e'); hat and b.r(36, -236, 60, 22, 6, '#2c3350')
        if tie:
            with b.at(58, -40, 0, .5): PR['ZG03'][3][1](b, t)
def chick(b, t=0., buff=1., k=1., napkin=False):
    with b.at(0, 0, 0, k):
        b.soft(0, 2, 90, 12, '#0a1030', .25, 7); [b.l([(x, -30), (x, 0), (x + 18, 0)], 9, '#ff8a2a') for x in (-24, 24)]; b.e(0, -92, 76 * buff, 72, '#ffe04a'); b.e(0, -182 - 10 * (buff > 1), 56, 54, '#ffe04a'); [b.l(f'M{i * 9} -232q{i * 8} -20 {i * 12} -28', 7, '#ffb02e') for i in (-1, 0, 1)]; b.eyes(0, -190, 44, 7); b.p('-14 -174 14 -174 0 -156', '#ff8a2a', 5)
        for s in (-1, 1):
            if buff > 1.15: b.tube([(s * 76, -120), (s * 128, -110), (s * 116, -170)], 32, '#ffe04a')
            else: b.s(f'M{s * 66} -116C{s * 110} {-120 + math.sin(t * 12) * 16} {s * 110} -70 {s * 62} -66Z', '#ffc933')
        if napkin: b.p('-44 -142 44 -142 0 -84', '#fff', 5); b.l('-20 -130 0 -104 20 -130', 5, '#ff6a6a')
def hamster(b, t=0., glasses=True, run=False, k=1.):
    with b.at(0, -abs(math.sin(t * 14)) * 10 * run, 0, k): b.soft(0, 2, 90, 12, '#0a1030', .25, 7); [b.e(s * 34, -8, 26, 12, '#ffb9a8') for s in (-1, 1)]; b.e(0, -84, 86, 80, '#e8a860'); b.e(0, -70, 54, 54, '#fff3df', 0); [b.e(s * 52, -172, 24, 24, '#e8a860') for s in (-1, 1)]; [b.e(s * 52, -172, 12, 12, '#ffb9a8', 0) for s in (-1, 1)]; b.e(0, -130, 70, 56, '#e8a860'); [b.e(s * 36, -112, 30, 24, '#fff3df', 0) for s in (-1, 1)]; b.eyes(0, -138, 52, 7); b.e(0, -120, 8, 6, '#ff7a8a', 3); [b.r(s * 6 - 5, -110, 10, 13, 2, '#fff', 3) for s in (-1, 1)]; glasses and [b.c.drawCircle(s * 27, -136, 22, b.paint(INK, 1, 6)) for s in (-1, 1)]; [b.e(s * 30, -74, 12, 10, '#ffb9a8', 4) for s in (-1, 1)]
def snail(b, t=0., k=1., band=True, up=1.):
    with b.at(0, 0, 0, k): b.soft(10, 2, 190, 16, '#0a1030', .28, 8); w = math.sin(t * 2) * 8; b.s(f'M-190 0C-150 -40 -60 -50 40 -50C80 -60 90 -120 {110 + w} -170C{140 + w} -210 {210 + w} -180 {196 + w} -130C180 -60 190 -10 150 0Z', '#d8b98a'); [(b.tube([(132 + d + w, -176), (130 + d * 2.1 + w, -176 - 74 * up)], 11, '#d8b98a'), b.e(130 + d * 2.1 + w, -186 - 74 * up, 20, 20, '#fff', 6), b.e(135 + d * 2.1 + w, -186 - 74 * up, 8, 10, INK, 0)) for d in (0, 30)]; b.e(-30, -130, 112, 104, '#e07a4a'); [b.arc(-30 + i * 3, -126, 84 - i * 22, 200, 530, 9, '#a8482a') for i in range(4)]; b.l(f'M{160 + w} -128q16 10 28 -2', 6); band and (b.s(f'M{104 + w} -166Q{150 + w} -206 {206 + w} -160L{204 + w} -142Q{150 + w} -182 {106 + w} -146Z', OR, 5))
def squirrel(b, t=0., k=1.):
    with b.at(0, 0, 0, k): b.soft(0, 2, 80, 10, '#0a1030', .25, 7); b.s(f'M-40 -20C-130 -40 -150 -200 -80 -240C-20 -250 {-20 + math.sin(t * 5) * 8} -170 -70 -160C-60 -100 -30 -80 -20 -40Z', '#c8743a'); b.s('M-44 0C-60 -70 -20 -120 20 -116C60 -100 60 -30 44 0Z', '#d98a4a'); b.e(14, -46, 26, 36, '#ffe9cf', 0); b.e(36, -146, 46, 40, '#d98a4a'); [b.p([(x, -176), (x + 8, -214), (x + 24, -178)], '#d98a4a') for x in (6, 38)]; b.e(48, -152, 7, 9, INK, 0, 0); b.e(80, -142, 7, 6, INK, 0); b.e(52, -74, 20, 18, '#8a5a2a')
def cat(b, t=0., k=1., cone=False, c='#8a8fa8'):
    with b.at(0, 0, 0, k): b.soft(0, 2, 120, 14, '#0a1030', .25, 7); b.tube(f'M-70 -30C-170 -30 -170 -160 {-130 + math.sin(t * 3) * 20} -190', 24, c); b.s('M-90 0C-100 -110 -40 -160 20 -160C70 -150 80 -60 70 0Z', c); b.e(20, -200, 74, 62, c); [b.p([(x - 24, -236), (x, -296), (x + 24, -240)], c) for x in (-22, 62)]; b.eyes(28, -206, 56, 9); b.e(28, -184, 7, 5, '#ff8a9a', 3); [b.l([(28 + s * 20, -180 + i * 9), (28 + s * 66, -186 + i * 14)], 3.5) for s in (-1, 1) for i in (0, 1)]; cone and b.s('M-30 -140L86 -140L160 -290L-104 -290Z', '#eef6fb', 5, .1, .55)
def ant(b, t=0., k=1., lift=None, c='#8a2f3a'):
    with b.at(0, 0, 0, k): [b.l([(x, -50), (x + math.sin(t * 18 + i) * 10, 0)], 8, c) for i, x in enumerate((-40, -14, 14, 40))]; b.e(-62, -66, 46, 36, c); b.e(0, -66, 30, 25, c); b.e(54, -88, 38, 34, c); b.eyes(62, -94, 26, 6); [b.l(f'M{44 + i * 22} -118q{i * 12 - 2} -30 {i * 20 - 4} -40', 6, c) for i in (0, 1)]; lift and lift(b)
def horse(b, t=0., k=.5): 
    with b.at(0, -abs(math.sin(t * 6)) * 14, 0, k): c = '#c98a5a'; [b.tube([(x, -130), (x + math.sin(t * 12 + i) * 24, -6)], 30, c) for i, x in enumerate((-90, -50, 50, 90))]; b.s(f'M-120 -190q-70 20 -60 100', '#5a3520'); b.e(0, -180, 140, 74, c); b.s('M70 -200L120 -330L200 -330L230 -270L190 -250L150 -160Z', c); b.s('M110 -340C80 -300 70 -240 60 -210L100 -230L136 -330Z', '#5a3520'); b.p('120 -330 128 -372 150 -334', c); b.e(170, -304, 8, 11, INK, 0, 0); b.r(-60, -262, 110, 30, 10, '#e8433f'); b.p('-60 -232 50 -232 70 -180 -80 -180', '#ffd23f')
def lava(b, t=0., F='happy', talk=0., k=1.):
    with b.at(0, 0, 0, k): b.glow(0, -330, 620, '#ff7a2a', .5); w = lambda i: math.sin(t * 5 + i) * 10; b.s(f'M-200 0C-260 -80 -230 -380 -170 -520C-130 -620 -80 {-640 + w(0)} -60 {-600 + w(1)}C-40 {-690 + w(2)} 20 {-690 + w(3)} 40 {-604 + w(4)}C80 {-660 + w(5)} 150 -600 180 -500C230 -360 250 -80 200 0Z', '#4a3038'); [b.l(d, 13, '#ff8a2a') for d in ('M-150 -60L-110 -160L-160 -240L-120 -320', 'M140 -40L110 -130L170 -210L130 -300', 'M-30 -60L10 -130L-20 -190', 'M-130 -470L-80 -520', 'M90 -540L140 -480')]; [b.l(d, 5, '#ffe08a') for d in ('M-150 -60L-110 -160L-160 -240L-120 -320', 'M140 -40L110 -130L170 -210L130 -300')]; [b.tube([(s * 190, -360), (s * 290, -290), (s * 270 + w(s), -200 - 130 * (s > 0))], 70, '#4a3038') for s in (-1, 1)]; [b.e(s * 60, -420, 34, 38, '#ffd23f', 7) for s in (-1, 1)]; [b.e(s * 60, -414, 12, 17, INK, 0) for s in (-1, 1)]; b.s(f'M-90 -330Q0 {-290} 90 -330Q70 {-250 + 40 * talk} 0 {-246 + 40 * talk}Q-70 {-250 + 40 * talk} -90 -330Z', '#ffb02e', 7); b.r(-46, -330, 26, 26, 4, '#fff', 4); b.r(20, -328, 26, 24, 4, '#fff', 4)
def moon(b, t=0., F='happy', talk=0., r=420, whistle=False):
    b.glow(0, 0, r * 1.9, '#dfe8ff', .5); b.e(0, 0, r, r, '#e9ecf5', None, .12); [b.e(x * r, y * r, q * r, q * r * .86, '#ccd3e4', 0, .1) for x, y, q in ((-.6, -.4, .17), (.56, -.52, .12), (-.3, .68, .14), (.7, .3, .16), (-.76, .24, .09), (.1, -.78, .1))]; cast.drawface(b, rig_eye(math.sin(t * .8) * .1), r * .86, cast.getface(F), talk, 1 if (t * .7) % 4 < .12 else 0, INK, t)
    if whistle: 
        with b.at(r * .1, r * .50, 0, 1.5): PR['ZG45'][0][1](b, t)
def mini(b, t, c='#25242c', k=1., case=None, i=0): 
    """a tiny tenant ab: a rounded black block with legs and a suitcase"""
    with b.at(0, -abs(math.sin(t * 9 + i)) * 8, 0, k): [b.l([(x, -30), (x + math.sin(t * 12 + i + x) * 12, 0)], 10) for x in (-18, 18)]; b.r(-50, -112, 100, 84, 28, c, None, .3); b.eyes(4, -76, 34, 8, '#fff'); [b.e(4 + s * 17, -76, 4, 5, INK, 0, 0) for s in (-1, 1)]; b.l('M-8 -52Q6 -42 20 -52', 5, '#fff'); case and (b.r(56, -60, 54, 50, 8, case), b.arc(83, -62, 11, 180, 360, 6))
def sockman(b, t, c='#8f62d8', k=1., F=None):
    with b.at(0, 0, math.sin(t * 2) * 4, k): sock(b, c, 1.3, 0, 0); b.eyes(0, -108, 34, 9, '#fff'); [b.e(s * 17, -106, 5, 6, INK, 0, 0) for s in (-1, 1)]; b.l('M-10 -78Q0 -70 12 -78', 6); b.c.drawCircle(-17, -108, 16, b.paint(INK, 1, 5)); b.c.drawCircle(17, -108, 16, b.paint(INK, 1, 5))
ALL = dict(bean=lambda b, t: bean(b, t), bean_sit=lambda b, t: bean(b, t, 'sit'), bean_run=lambda b, t: bean(b, t, 'run'), boo=lambda b, t: boo(b, t, arms=.6), pigeon=lambda b, t: pigeon(b, t), chick=lambda b, t: chick(b, t, napkin=True), chick_buff=lambda b, t: chick(b, t, 1.3), hamster=lambda b, t: hamster(b, t), snail=lambda b, t: snail(b, t), squirrel=lambda b, t: squirrel(b, t), cat=lambda b, t: cat(b, t, cone=True), ant=lambda b, t: ant(b, t), horse=lambda b, t: horse(b, t), lava=lambda b, t: lava(b, t), moon=lambda b, t: moon(b, t), planet=lambda b, t: planet(b, 0, -200, 200, '#e07a4a', '#ffb07a', False, t, True), mini=lambda b, t: mini(b, t, case='#8ad0ff'), sockman=lambda b, t: sockman(b, t))
