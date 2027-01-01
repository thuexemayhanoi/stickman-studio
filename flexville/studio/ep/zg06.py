"""ZG06 · What If Dad Built a Time-Traveling Treadmill?"""
from ez import *
TX = 60
def tm(w, m='walk', f='happy', x=-20, yaw=66, zip_=True, k=1.5, sp=1., **q):
    P(w, 0, TX, 0, k, t=w.t * sp)
    return A(w, 'Z', x, m, f, yaw, .94, -112, shadow=False, v=w.t * 520 * sp, gait=1, **q) if zip_ else None
def day(w, L, y=-1180):
    """a big calendar page that flips on spoken words: [(time, label, colour)]"""
    i = max([j for j, q in enumerate(L) if w.t >= T(w, q[0])] or [0]); q = w.t - T(w, L[i][0])
    with w.b.at(-330, y, -5, 1, max(.05, EASE['back'](cl(q * 7)))): w.b.r(-170, -30, 340, 260, 22, '#fff'); w.b.r(-170, -30, 340, 84, 22, L[i][2]); [w.b.r(x, -52, 20, 52, 8, '#c3cad6') for x in (-100, 80)]; w.b.t(0, 140, L[i][1], 110, INK, fit=300)
def s1(w): C(w, '40 1.0; @shoes 60 1.7 -150', sh='.25 12'); special.timetunnel(w.b, 60, -640, w.t, 820); P(w, 0, 60, 0, 1.5); A(w, 'Z', -250, 'point', 'shock', 40, .92, 20, talk=True); A(w, 'OZ', 290, 'hips; @shoes SH031', 'smile; @shoes wink', -24, .94, 40); FX(w, '@shoes twinkle -230 -10 90 ; @shoes+.1 twinkle 300 0 90')
def s2(w): C(w, '0 1.0; @settings 60 1.0; @walk 0 1.05'); u = T(w, '@settings'); P(w, 0, 150, 0, 1.5); A(w, 'D', -330, 'show; @walk thumb', 'proud; @tomorrow laugh', 28, .98, 20); P(w, 'walk or tomorrow dial', 130, -560, 1.35, 2 * S_(w.t * 3), at='@settings'); FX(w, '@tomorrow bang 260 -900 130')
def s3(w): C(w, '0 1.05; @dad -200 1.5 -720'); A(w, 'D', -260, 'arms; @dad SH017', 'flat; @grateful suspect', 30, .98); A(w, 'Z', 250, 'SH016; @dad SH049', 'think; @dad flat', -30, .96); w.t < T(w, '@dad') and P(w, lambda b: (b.t(0, 0, 'RUN', 130, '#9aa4b8', 'lucky', 12, INK), b.l([(-150, 30), (150, -30)], 22, '#e8433f')), 10, -1130, 1, at='@run'); say(w, 'D', "IT'S LABELED", -150, -1140, '@labeled', 9, 64, '#9be36a')
def s4(w):
    C(w, '0 1.25 -330', sh='@sent 14'); b = w.b; b.r(-500, -60, 1000, 60, 8, '#a8703f'); P(w, 'time toaster' if w.t < T(w, '@sent') else 'empty time toaster', -60, -60, 1.5, t=.3)
    if w.t > T(w, '@sent'): special.timetunnel(b, 220, -760, w.t, 330); q = cl((w.t - T(w, '@sent')) * 1.3); P(w, lambda b: (b.e(0, 0, 70, 68, '#d99a4a'), b.e(0, 0, 22, 21, '#7a4f2a', 5)), lerp(-60, 220, q), lerp(-420, -760, q), 1 - .75 * q, 700 * q)
    FX(w, '@middle mark 90 -500 YEAR_1066 92 #fff 2')
def s5(w): C(w, '10 1.0', sh='@stride 6;@three 6'); g = w.t > T(w, '@step') + .3; tm(w, 'idle; @step+.3 strut', 'smile; @three cocky', sp=1 + (w.t > T(w, '@three')) * 1.2) if g else (tm(w, zip_=False), A(w, 'Z', N(w, '-620 | 0 -100 .7'), 'walk', 'smile', 66, .94, N(w, '0 | .35 -112 .3 o'))); day(w, [(0, 'MON', '#e8433f'), ('@tuesday', 'TUE', '#ff8a2a'), ('@three', 'WED', '#ffb02e'), ('@more', 'THU', '#54b86a'), ('@friday', 'FRI', '#3f8fe8')])
def s6(w): C(w, '10 1.0', sh='@birthday 10'); tm(w, 'strut; @birthday SH035', 'plot; @birthday laugh', sp=2); day(w, [(0, 'FRI', '#3f8fe8'), ('@dentist', 'TEETH', '#8f62d8'), ('@land', 'MON', '#e8433f'), ('@birthday', 'B-DAY!', '#ff5dc8')]); FX(w, '@dentist mark 250 -1130 SKIP! 130 #fff ; @birthday confetti 60 -1000 70')
def s7(w):
    C(w, '60 1.1 -480; @little 90 1.9 -560; @bit -230 1.4 -700'); w.b.r(-110, -300, 400, 300, 10, '#8a5a34'); P(w, 2, 90, -300, 1.15); P(w, 0, 80, -470, .30); A(w, 'Z', -290, 'SH049; @bit SH024', 'wow; @bit suspect', 40, .94, 20); FX(w, '0 confetti 90 -1000 40')
def s8(w):
    u = T(w, '@twist'); C(w, '10 1.05; @twist 150 1.75 -560', sh='@dial 18'); tm(w, 'slow; @what SH026; @twist lean' if False else 'slow; @what SH026', 'think; @what plot; @twist strain', yaw=40, x=-60); w.t < u and say(w, 'Z', '+10 YEARS?', 230, -1150, '@ten', 9, 74); P(w, 'walk or tomorrow dial', 200, -420, .95, N(w, '0 | @dial 16 .2 back'), at='@twist'); w.t > T(w, '@dial') and vfx.speed(w.b, 150, -560, w.t, 300, 900, 40)
def s9(w):
    a, c = T(w, '@garage'), T(w, '@favorite'); C(w, '0 1.05; @garage 0 .86 -700; @favorite 0 1.0', tint=('#1a1040', .25))
    if w.t < a: special.timetunnel(w.b, 0, -700, w.t, 900); P(w, 'seasons window', 210, -560, 1.55, t=w.t * 3); tm(w, 'run', 'wow', x=-250, sp=3, wind=1.)
    elif w.t < c:
        b = w.b; g = EASE['back'](cl((w.t - a) * 2.2)); b.r(-560, -620, 1120, 620, 8, '#c8b8a4'); b.r(-240, -430, 480, 430, 8, '#8fa0b8'); [b.l([(-240, -430 + i * 86), (240, -430 + i * 86)], 6, '#6a7a92') for i in range(1, 5)]; h = 520 * g; b.r(-520, -620 - h, 1040, h + 10, 8, '#ffd9a8'); [(extras.win(b, x, -620 - h * .8, 170, h * .5 + 1)) for x in (-420, 250)]; b.p([(-620, -620 - h), (0, -930 - h), (620, -620 - h)], '#c8543a'); FX(w, '@second bang 0 -1100 200 +1_FLOOR ; @garage dust 0 -620 3')
    else:
        props.shoe2; [P(w, lambda b: props.shoe2(b, '#fff', OR), -40, -420, 4.2, 4 * S_(w.t * 4))]; P(w, lambda b: props.tag(b, 0, 0, 'RETRO!', '#ffd23f', -8, 2.6), 200, -1030, 1, at='@fashion'); P(w, lambda b: props.tag(b, 0, 0, 'RETRO AGAIN!', '#ff8ad8', 7, 2.2), -90, -160, 1, at='@twice'); vfx.ray(w.b, 0, -500, w.t, a=.18)
def s10(w):
    C(w, '20 1.0; @orange 290 1.9 -820; @same 290 1.7 -560', sh='@appears 10', tint=('#1a1040', .25)); special.timetunnel(w.b, 60, -700, w.t, 760); P(w, 0, 60, 0, 1.5); A(w, 'Z', -210, 'strut; @appears SH048', 'happy; @appears shock', 50, .9, -112, shadow=False); FX(w, '@old poof 290 -520 330 #fff2c0'); z = T(w, '@old') + .1
    w.t > z and A(w, 'OZ', 290, 'hips; @same flexR', 'smile; @same proud', -20, .94 * EASE['back'](cl((w.t - z) * 5)), 40); FX(w, '@orange twinkle 290 -950 90 ; @skinny twinkle 180 -640 70')
def s11(w):
    C(w, '0 1.02 -260; @stain 0 1.1 -250'); b = w.b; vfx.ray(b, 0, -250, w.t, a=.18)
    for x, n in ((-250, 'NOW'), (250, '+10')):
        with b.at(x, -60, 0, 2.2): props.shoe2(b, '#fff' if x < 0 else '#f3ead6', OR); b.s('M30 -62C38 -74 58 -72 62 -60C72 -56 66 -42 54 -44C42 -38 26 -48 30 -62Z', '#e0392f', 5)
        b.t(x, -470, n, 100, '#fff', 'lucky', 14, INK)
    FX(w, '@stain twinkle -150 -190 110 ; @stain twinkle 350 -190 110')
def s12(w): C(w, '20 1.05; @champion 200 1.35 -620; @statue 0 1.0'); A(w, 'Z', -250, 'SH016; @champion cheer; @statue SH016', 'happy; @champion love; @statue wow', 34, .95); A(w, 'OZ', 270, 'arms; @champion SH025; @statue shrug', 'smile; @champion think; @statue wink', -30, .95); P(w, lambda b: props.trophy(b, k=1.2), 60, -980, 1, at='@champion', till='@statue'); P(w, lambda b: [special.recolor(b, 'bronze').__enter__(), cast.draw(b, 'Zippy', special.pose('flex', 0), 0, F=cast.getface('proud'), shadow=False), b.c.restore()], 20, -900, .32, at='@statue')
def s13(w): C(w, '20 1.1; @listen 180 1.7 -760; @lean 20 1.5 -760', sh='@grabs 12', tint=('#10143a', .22)); A(w, 'OZ', N(w, '260 | @grabs 170 .2'), 'SH053', 'angry; @lean plot', -40, .96, talk=.5 if T(w, '@listen') < w.t < T(w, '@matters') + .5 else 0); A(w, 'Z', N(w, '-230 | @grabs -140 .2 | @lean -100 .4'), 'SH049; @grabs jolt; @grabs+.6 idle', 'calm; @grabs shock; @listen wow', 40, .95)
def s14(w): C(w, '200 1.5 -760', push=.35, tint=('#10143a', .35)); vfx.ray(w.b, 200, -800, w.t, a=.10, c='#ffd23f'); A(w, 'OZ', 200, 'SH018', 'worry', -12, 1., talk=True); FX(w, '@switch mark 200 -560 OFF??? 120 #ff4f5e')
def s15(w):
    C(w, '0 1.1 -520; @dad 0 1.45 -520'); b = w.b; b.r(-400, -960, 800, 800, 14, '#fff'); p = rrect(-360, -920, 720, 720, 6); b.f(p, '#9fd8ff', 8)
    with b.clip(p): b.e(0, -180, 560, 160, '#8fcf7a', 0); A(w, 'OD', 0, 'phone', 'think; @still dizzy', 0, .74, -130, shadow=False); P(w, 3, 0, -520, .95, 90 * int(w.t * 1.4) + 90 * EASE['io'](cl(((w.t * 1.4) % 1) * 3)) - 90)
    b.r(-16, -920, 32, 720, 0, '#fff', 6) if False else None; b.r(-430, -190, 860, 60, 12, '#e0c9a8'); FX(w, '@still mark 220 -980 ??? 130')
def s16(w): C(w, '0 1.1 -420; @crown 0 1.7 -470', sh='@bagel 10'); b = w.b; b.r(-560, -60, 1120, 60, 8, '#a8703f'); P(w, 'empty time toaster', 0, -60, 1.3, t=.3); q = cl((w.t - T(w, '@back')) * 2.2); q > 0 and P(w, 1, 0, lerp(-250, -420, EASE['back'](q)), 1.15, 8 * S_(w.t * 5)); vfx.ray(b, 0, -500, w.t, a=.2, c='#ffe08a'); w.t > T(w, '@crown') and P(w, lambda b: props.tag(b, 0, 0, 'KING BAGEL', '#ffd23f', -5, 1.9), 0, -780, 1, at='@crown')
EP, cover, SEO = make(6, [
 Q('That old guy has my shoes.', s1, '0 poof ; .25 gasp ; @shoes sparkle', .3, .35), Q("Dad's new treadmill has two settings. Walk and tomorrow.", s2, '0 motor .6 ; @settings pop ; @walk click ; @tomorrow shimmer 1.1'), Q('I ask what happened to run. Dad says I should be grateful he labeled anything.', s3, '@run error beep ; @labeled stamp thunk .8'),
 Q('Last week our toaster sent a bagel to the middle ages.', s4, '.2 tick ; @sent launch 1.2 ; @middle horn'), Q('I step on. One stride takes me to Tuesday. Three more get me through Friday.', s5, '@step beep ; @tuesday page riffle 1.2 ; @three page riffle ; @more page riffle ; @friday page riffle'), Q('I skip right over the dentist and land on my birthday.', s6, '@dentist whoosh ; @land page ; @birthday confetti burst 1.1'),
 Q("There's a cake in the garage with a little treadmill on top. That's a bit much.", s7, '0 cheer .4 ; @little motor .6 ; @bit wobble'), Q('Then I get curious. If I keep going for ten years, what will I look like? I twist the dial.', s8, '@ten tick clock ; @twist ratchet 1.1 ; @dial swell'), Q('The seasons spin past the window. The garage gets a second floor. My favorite sneakers come back into fashion twice.', s9, '0 whir ; @seasons wind ; @garage thud 1.2 ; @second pop ; @fashion ding ; @twice ding'),
 Q('An old guy with a white beard appears on the belt beside me. Orange headband. Same skinny arms.', s10, '@old poof 1.2 ; @orange sparkle ; @same boing .6'), Q('Even the little ketchup stain on the left shoe.', s11, '@stain plink 1.1', post=.3), Q('I ask him about our future. Do we ever become champion? Do we get a statue?', s12, '@champion fanfare .6 ; @statue shimmer'),
 Q("He grabs my shoulders. <d:Listen carefully. There's one question that matters.> I lean in.", s13, '@grabs slap ; @listen suspense'), Q('<d:Did Dad ever find the off switch?>', s14, '0 rumble .7 ; @switch thud', post=.4), Q('Through the garage window I see Dad, ten years older, still turning the instructions around.', s15, '@dad paper ; @still paper rustle ; @instructions paper'), Q('The bagel comes back wearing a crown.', s16, '@back ding 1.2 ; @back pop ; @crown fanfare', post=1.0)],
 [(0, 'big'), (1, 'main'), (7, 'sneak'), (8, 'big'), (9, 'main'), (12, 'stop'), (13, 'sneak'), (14, 'main'), (15, 'big')],
 (lambda w: (w.cam(x=20, z=1.12, fy=1600, tint=('#1a1040', .4)), special.timetunnel(w.b, 20, -640, .7, 900), A(w, 'Z', -250, 'point', 'shock', 36, 1.0), A(w, 'OZ', 270, 'hips', 'smile', -22, 1.04, 40)), 0, 'I MET', 'OLD ME!'), lambda w: A(w, 'OZ', -340, 'hips', 'smile', 16, .86, 30))
