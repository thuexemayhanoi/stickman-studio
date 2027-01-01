"""ZG05 · What If Mom Could Pause My Workout?"""
from ez import *
FZ = .62
def frozen(w, x=-60, f='worry', s=1., y=0, tw=0, sock=True, dumb=True, yaw=14):
    """Zippy stuck mid-curl; tw = nose twitch"""
    b = w.b; b.glow(x, -520 * s + y, 620 * s, '#7fd8ff', .22); j = A(w, 'Z', x + 3 * tw * S_(w.t * 60), 'curl', f, yaw, s, y, t=FZ); dumb and w.grip('Zippy', 'R', pink, .95 * s)
    if sock: X, Y = j['haL']; P(w, 1, X, Y + 210 * s, .8 * s, 5 * S_(w.t * 2.2)); [b.s(f'M{X + d} {Y + 230 * s + ((w.t * 260 + k * 90) % 260)}c8 14 8 24 0 24c-8 0 -8 -10 0 -24Z', '#5fc0e8', 3) for k, d in enumerate((-30, 24))]
    return j
def pausemark(w, a=1.): w.screen(); [w.b.r(x, 300, 62, 190, 16, '#fff', 12, a=a) for x in (60, 154)]
def mom(w, x=330, m='hips', f='calm', yaw=-24, s=.94, **k): return A(w, 'O', x, m, f, yaw, s, **k)
def s1(w): C(w, '-60 1.25 -560; @nose -60 2.5 -870', sh='@nose 5'); frozen(w, -60, 'worry', tw=w.t > T(w, '@nose'), yaw=8); w.t > T(w, '@nose') and FX(w, '@nose mark 84 -985 ITCH 44 #ff4f5e'); w.t < T(w, '@nose') and pausemark(w)
def s2(w): u = T(w, '@pointed'); C(w, '0 1.0; @pointed 300 1.5 -640; @remote 0 1.0', sh='@remote+.2 8'); w.t < T(w, '@remote') + .15 and (A(w, 'Z', -250, 'curl', 'strain', 18), w.grip('Zippy', 'R', pink, .95)) or frozen(w, -250, 'shock', sock=False); mom(w, 320, 'idle; @pointed point', 'calm; @pointed flat'); w.t > u and HD(w, 'O', 'R', 0, .7, 70, 0); w.t > T(w, '@remote') + .15 and ([w.b.arc(160, -560, 50 + 50 * i, 150, 210, 12, '#7fd8ff', .8) for i in range(3)], pausemark(w))
def s3(w): C(w, '-60 1.1 -520; @nose -60 2.2 -880; @pair 60 1.5 -420', tint=('#8fd0ff', .14)); frozen(w, -60, 'worry', tw=T(w, '@nose') < w.t < T(w, '@pair')); w.t < T(w, '@nose') and (w.b.l([(-190, -640), (-190, -420), (30, -420)], 9, '#ff4f5e'), w.b.r(-190, -470, 50, 50, 0, None, 7), w.b.t(-330, -400, '90°', 110, '#ff4f5e', 'lucky', 12, '#fff')); FX(w, '@pair twinkle 120 -200 70')
def s4(w): C(w, '0 1.0; @oh 260 1.35 -560'); frozen(w, -240, 'sad'); mom(w, '820 | 0 300 1.1 o', 'walk; 1.1 both', 'calm; @oh happy'); j = w.j['Mom']; P(w, 3, (j['haL'][0] + j['haR'][0]) / 2, max(j['haL'][1], j['haR'][1]) + 120, 1.0)
def s5(w): C(w, '-60 1.5 -760'); frozen(w, -60, 'flat', sock=True); w.screen(); k = EASE['back'](cl(w.t * 5)); b = w.b; b.r(90, 200, 900, 420, 50, '#fff'); b.p('420 610 540 610 500 720', '#fff'); b.r(426, 600, 110, 18, 0, '#fff', 0); b.t(540, 270, 'MY PRIORITIES', 74, OR, fit=800); [b.t(150, 370 + i * 84, q, 64, INK, 'fredoka', al='l') for i, q in enumerate(('1. leave', '2. leave faster', '3. scratch nose')) if w.t > .5 + i * .7]
def s6(w):
    C(w, '-60 2.1 -860; @left -30 3.0 -880'); up = w.t > T(w, '@eyebrow') - .1 and S_(w.t * 15) > 0; frozen(w, -60, 'browup' if up else 'flat', yaw=0, sock=False); x, y = w.j['Zippy']['head']; b = w.b
    if up: [b.l([(x + 190 + d * 8, y - 60 + d * 34), (x + 222 + d * 6, y - 74 + d * 44)], 9, '#ff4f5e') for d in (-1, 0, 1)]
def s7(w): C(w, '-60 1.1 -430; @one -120 2.2 -860; @two -60 1.1 -430'); frozen(w, -200, 'flat; @one wink .06; @help flat; @two wink .06; @remote flat', yaw=30); BE(w, 'bean', 290, 20, 1.15, True, pose='sit', ears=.8); k = (T(w, '@one') < w.t < T(w, '@help') + .3) + 2 * (w.t > T(w, '@two')); k and say(w, 'Z', ('HELP', 'REMOTE')[k - 1], -70 if k == 1 else 60, -1110, '@one' if k == 1 else '@two', 9, 90, '#ffe04a')
def s8(w):
    L = ((2, '@slipper', -.0), (lambda b: (b.s('M-90 -40C-30 -74 60 -70 90 -30C60 10 -30 14 -90 -10Z', '#ff8a2a'), b.l('M-84 -26l-40 -30m40 34l-46 0', 11, '#4fae4a')), '@half', 0), (0, '@finally', 0)); C(w, '60 1.05; @finally 180 1.4 -300'); frozen(w, -260, 'flat; @slipper sad; @half flat; @finally happy', yaw=34); i = sum(w.t > T(w, a) - .25 for _, a, _ in L) - 1
    for j, (n, a, _) in enumerate(L):
        if w.t > T(w, a): P(w, n, -60 + j * 130, 30 - j * 10, .9 if j != 2 else .8, 0 if j < 2 else 60, at=a)
    u = T(w, L[max(0, i)][1]) - .25; q = cl((w.t - u) / .5); BE(w, 'bean', lerp(760, 330, EASE['o'](q)), 30, 1.1, True, pose='run' if q < 1 else 'stand'); FX(w, '@damp mark 300 -420 EW 130 #7fd8ff')
def s9(w): u = T(w, '@hits'); C(w, '0 1.0; @catch -200 1.35 -520', sh='@hits 12'); mom(w, 330, 'point; @catch hips', 'smile'); HD(w, 'O', 'R', 0, .7, 70, 0) if w.t < T(w, '@catch') else None; frozen(w, -230, 'flat', sock=w.t < u) if w.t < u else A(w, 'Z', -230, 'jolt; @catch hold', 'shock; @catch happy', 30); w.t > T(w, '@catch') and HD(w, 'Z', 'R', 0, .8, 10, 40); FX(w, '@hits bang -60 -760 150 PLAY')
def s10(w):
    C(w, '-40 1.25 -620'); u = T(w, '@imagine'); A(w, 'Z', -60, 'phone; @imagine plot', 'plot', 14); w.t < u and HD(w, 'Z', 'R', 0, .9, 10, 40)
    if w.t > u: w.screen(); [(w.b.r(90 + (i % 4) * 232, 200 + (i // 4) * 170, 206, 148, 20, ('#ff8a5a', '#ffd23f', '#9be36a', '#6fb7ff', '#b28bff', '#ff8ad0', '#ffb02e')[i]), w.b.t(193 + (i % 4) * 232, 274 + (i // 4) * 170, 'MTWTFSS'[i], 96, '#fff')) for i in range(7) if w.t > u + .2 + i * .16]; w.t > T(w, '@four') and w.b.t(540, 1090, '= 4 SECONDS', 110 * EASE['back'](cl((w.t - T(w, '@four')) * 5)) + .1, '#fff', 'lucky', 16, INK)
def s11(w):
    C(w, '0 1.05 -520', sh='.2 20'); u = .3; b = w.b
    if w.t < u: A(w, 'Z', 0, 'hold', 'plot', 0); HD(w, 'Z', 'R', 0, .9, 0, 40); return
    vfx.speed(b, 0, -560, w.t, 560, 1300, 50); A(w, 'Z', 0, 'curl', 'laugh', 0, over=dict(hide='LR'), t=w.t * 9); [(b.c.drawPath(oval(s * 190, -560, 200 - i * 26, 210 - i * 28), b.paint((OR, '#ffb45a', INK, OR, '#ffd9a0')[i], .8, 30 - i * 3))) for s in (-1, 1) for i in range(5)]; [b.arc(s * 190, -560, 170, w.t * 1400 + k * 120, w.t * 1400 + k * 120 + 60, 22, '#fff', .7) for s in (-1, 1) for k in range(3)]
def s12(w):
    C(w, '0 1.0; @dishes 0 1.0'); b = w.b; u = T(w, '@dishes')
    if w.t < u: [P(w, lambda b, c=c: b.r(-130, -64, 260, 64, 18, c), -250 + 20 * S_(i), N(w, f'-1300 | {.1 + i * .17:.2f} {-60 - i * 66} .22 i'), 1) for i, c in enumerate(('#ff8a5a', '#5fb7e8', '#ffd23f', '#9be36a', '#e0669a', '#8f62d8'))]; P(w, 3, 300, 0, 1.3, 6 * S_(w.t * 20)); [vfx.twinkle(b, (w.t - i * .2) % .8, -250 + 130 * S_(i * 2), -300 - i * 60, 60) for i in range(4)]
    else: P(w, 'sparkling dish stack', 0, 0, 2.3, t=w.t); vfx.ray(b, 0, -400, w.t, a=.2); FX(w, '@sparkle twinkle -200 -500 120 ; @sparkle+.15 twinkle 230 -420 120 ; @sparkle+.3 twinkle 0 -640 120')
def s13(w):
    a, c = T(w, '@three'), w.d; i = min(2, int(max(0, w.t - a) / max(.1, (c - a) / 3))); w.cam(x=0, z=1.0, ep='ZG34', loc='Park'); x = -430 + ((w.t * 620) % 560); vfx.speed(w.b, 0, -400, w.t, 620, 1400, 40, a=.6)
    hat = [None, lambda b, S, J: (b.s('M-120 -120L-90 -260Q0 -290 90 -260L120 -120Z', '#22242e'), b.r(-190, -140, 380, 34, 14, '#22242e')), lambda b, S, J: b.s('M-150 -60C-170 -260 170 -260 150 -60Z', '#e0669a')][i]; over = dict(front=(lambda b, S, J: (b.c.save(), b.c.translate(*S['head']), hat(b, S, J), b.c.restore()))) if hat else None
    P(w, lambda b: dict(sets.GAR)['lawn mower'](b), x + 330, 30, .8); A(w, 'Z', x, 'run', ('strain', 'cocky', 'laugh')[i], 66, .92, 20, v=w.t * 1300, over=over); w.b.r(-900, 60, 900 + x, 22, 8, '#9be36a', 0)
def s14(w): C(w, '0 1.0; @mom 120 1.25 -520'); A(w, 'Z', -250, 'SH089; @mom SH056', 'dizzy; @mom smile', 30, .96); mom(w, 300, 'both', 'proud'); P(w, lambda b: (b.r(-120, -60, 240, 60, 20, '#fff'), b.r(-120, -40, 240, 16, 0, '#5fb7e8', 0)), 60, -470, 1, at='@fresh'); [vfx.twinkle(w.b, (w.t - i * .3) % 1.3, -400 + i * 260, -1000 + 120 * (i % 2), 60) for i in range(4)]; FX(w, '0 poof 0 -300 260')
def s15(w): u = T(w, '@my'); C(w, '20 1.0; @my -40 1.9 -130', sh='@my 8'); mirror(w, x=270, y=-60, k=1.25, inside=lambda: A(w, 'Z', 270, 'flex; @enormous SH040', 'cocky; @enormous flat', 0, .92, -90, shadow=False), glow=.3); A(w, 'Z', -270, 'flex; @enormous SH040', 'proud; @enormous flat', 150, .96, 20); props.dumbbell(w.b, props.PK, 1.1, x=-60, y=-20); w.t > u and say(w, 'Z', 'STILL HERE', -40, -260, '@exactly', 9, 50, '#ffb8d8')
def s16(w):
    u = T(w, "@there's"); 
    if w.t < u: C(w, '-20 1.4 -680'); A(w, 'Z', -40, 'phone', 'suspect', 12); HD(w, 'Z', 'R', 0, .9, N(w, '0 | @turn 180 .5'), 40); return
    w.flat('#8f6be8', '#4a2fa0', rays=w.t > T(w, '@chores')); k = 1 + .9 * ss(T(w, '@chores') - .1, T(w, '@chores') + .1, w.t); 
    with w.b.at(540, 1080 + 40 * (k - 1), 3 * S_(w.t * 3), 1.5 + .75 * (k - 1)): extras.XP['chores only switch'][1](w.b, w.t)
    if w.t > T(w, '@chores') + .55: 
        A(w, 'O', 540, 'thumb', 'wink', 0, .78, 1960, shadow=False)
EP, cover, SEO = make(5, [
 Q('Mom, please unpause my nose.', s1, '0 pause click 1.2 ; @nose rubber squeak', .35, .4), Q('I was halfway through a curl when Mom pointed the TV remote at me.', s2, '0 creak .5 ; @pointed whoosh ; @remote+.15 pause click 1.3'), Q('Now my arm is locked at a perfect right angle, my nose itches, and a pair of wet socks is hanging from my wrist.', s3, '@locked magnetic clack ; @nose tiny squeak ; @pair drip ; @socks squish ; @hanging drip'),
 Q("She comes back with another basket. <h:Oh good, you're still here.>", s4, '0 steps ; @basket cushion'), Q('I would love to explain that leaving was high on my list of priorities.', s5, '.5 pencil ; 1.2 pencil ; 1.9 pencil'), Q('Unfortunately, the only part of me still working is my left eyebrow.', s6, '@eyebrow tiny squeak ; @eyebrow+.3 tiny squeak', post=.35),
 Q('I use it to signal Bean. One blink for help. Two for the remote.', s7, '@one blip ; @two blip ; @two+.2 blip'), Q('He brings me a slipper, half a carrot and finally the remote, slightly damp.', s8, '0 paw taps ; @slipper slap ; @half crunch ; @finally thunk ; @damp squish'), Q('Mom hits play just in time for me to catch it.', s9, '@hits click 1.2 ; @hits whoosh ; @catch slap', post=.3),
 Q("I spot the fast-forward button. Imagine squeezing an entire week's training into four seconds.", s10, '@spot sparkle ; @imagine pop ; @entire tick clock ; @four ding'), Q('I press it. My arms turn into orange circles.', s11, '.3 click 1.2 ; .35 whir 1.2 ; @orange whoosh', post=.35), Q('The laundry folds itself. The dishes sparkle.', s12, '.1 flap ; .4 flap ; .7 flap ; @dishes glass plink ; @sparkle sparkle', post=.25),
 Q('I see myself mowing the lawn in three different outfits.', s13, '0 motor ; @three pop ; @outfits pop', post=.35), Q('Time slows down. The house is spotless. Mom hands me a fresh towel.', s14, '0 wobble ; @spotless sparkle ; @fresh cushion .8'), Q('I check the mirror, ready to see enormous muscles. My dumbbell is still exactly where I left it.', s15, '0 sparkle .7 ; @enormous wobble ; @my thud ; @exactly tick'),
 Q("I turn the remote over. There's a little switch on the back. <r:Chores only.>", s16, "@turn paper slide ; @there's suspense .8 ; @chores thud 1.4 ; @only ding", post=1.1)],
 [(0, 'stop'), (1, 'main'), (2, 'sneak'), (6, 'main'), (9, 'sneak'), (10, 'big'), (13, 'soft'), (14, 'main'), (15, 'sneak')],
 (lambda w: (w.cam(x=10, z=1.25, fy=1780), frozen(w, -130, 'shock', yaw=16), mom(w, 330, 'point', 'flat', s=.9), HD(w, 'O', 'R', 0, .9, 70, 0), [w.b.arc(150, -560, 50 + 50 * i, 150, 210, 14, '#7fd8ff', .9) for i in range(3)]), 0, 'MOM', 'PAUSED ME!'), lambda w: A(w, 'O', -330, 'thumb', 'wink', 16, .9, 30))
