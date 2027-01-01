"""ZG02 · What If Grandma Benched My Entire Family?"""
from ez import *
def rug(w): w.b.e(0, 20, 620, 66, '#e0669a'); w.b.e(0, 20, 540, 50, '#ffd1e2', 5)
def couch(w, h, d='sit', z='sit', p='sit', fd='happy', fz='wow', fp='happy', dx=-250, tilt=0, gran=True, fg='grit', bean=False, pop=True, zx=10, talk=False, fan=True, yz=0):
    """the sofa h units up, three people on it, Gran pressing it from the rug"""
    h = N(w, h); rug(w); fan and P(w, 'ceiling fan', 0, -1080, 1.25)
    w.b.soft(0, 20, 420 - h * .2, 30, '#0a1030', .35, 12)
    if gran: lie(w, 'G', 560, -128, f=fg, s=.8, press=(h - 250) / 190)
    with w.b.at(0, -h, N(w, tilt)):
        P(w, 0, 0, 0, 1.75); A(w, 'D', dx, d, fd, 12, .66, 14, shadow=False); A(w, 'P', 262, p, fp, -14, .56, 14, shadow=False); A(w, 'Z', zx, z, fz, yz, .70, 20, shadow=False, talk=talk)
        if pop: P(w, 1, 250, -190, .62)
        if bean: BE(w, 'bean', 120, -430, .55, pose='sit')
bob = lambda w, a=300, b=440, f=3.2: lerp(a, b, .5 - .5 * C_(w.t * f))
def s1(w): C(w, '0 1.0 -860; @sofa 0 1.22 -930'); couch(w, bob(w, 560, 680, 4), fd='shock', fz='shock', fp='laugh', gran=False, tilt=3 * S_(w.t * 4), talk=True); pass
def s2(w): C(w, '0 .92; @dad -230 1.75 -330; @pip 230 1.75 -330'); couch(w, 0, gran=False, fz='smile', fan=False); HD(w, 'D', 'R', 'ZG05:0', .55)
def s3(w): C(w, '10 1.5 -380; @policy 10 1.9 -400'); couch(w, 0, z='SH063', fz='smile; @firm proud', gran=False, pop=True); P(w, lambda b: props.cushion(b, '#ffd23f', 230, 90), 10, -70, 1.1); FX(w, '@credits twinkle 120 -560 70')
def s4(w): C(w, '0 .95; @ceiling 0 1.2 -1000', sh='@ceiling 16'); couch(w, '0 | .3 700 1.9 io', fz='calm; .6 wow; @ceiling shock', fd='calm; .8 wow', gran=False, pop=True); FX(w, '@ceiling bang 20 -1240 130 ; @ceiling+.1 poof 60 -1270 110 #ffb45a ; @parts mark 260 -1330 BZZT 110 #fff')
def s5(w): C(w, '0 1.35 -820'); couch(w, bob(w, 500, 540), z='SH095', fz='suspect; .7 shock', gran=False, yz=20); FX(w, '.7 mark 210 -1180 ? 190')
def s6(w): C(w, '0 1.5 -820; .45 20 .92'); couch(w, bob(w), fd='worry', fz='shock'); FX(w, '@pressing mark 420 -760 HNGH 100 #fff')
def s7(w): C(w, '-60 1.7 -250'); couch(w, bob(w), fg='calm', fan=False); say(w, 'G', 'A LITTLE LEFT?', -60, -640, .3, 9, 60)
def s8(w): x = N(w, '-250 | @slides -90 .5 | @other -330 .4'); C(w, '0 .98; @gran -60 1.7 -230; @other -60 1.05'); couch(w, bob(w), dx=x, fd='think; @other shock', tilt='0 | @slides 7 .5 | @other -7 .4', fg='flat; @other smile', fz='worry'); FX(w, '@other mark -60 -1120 LEFT! 130')
def s9(w): C(w, '230 1.6 -720; @selling 40 .98'); couch(w, bob(w), p='holdL', fp='plot; @selling laugh', fd='suspect', fz='flat', pop=False); P(w, 'ZG07:0', 420, -760, .6, at='@selling'); say(w, 'P', 'BALCONY\n$3 A SEAT', -250, -1180, '@tickets', 9, 62, '#ffe04a'); FX(w, '.3 twinkle 300 -1000 60')
def s10(w): C(w, '60 1.2 -780; @dad -200 1.2 -760'); couch(w, bob(w, 330, 420), bean=w.t > .7, fp='happy', fz='smile; @dad worry', tilt='0 | @climbs 8 .3 | @dad -4 .4', dx=N(w, '-250 | @shifts -330 .4'), pop=False); w.t < .7 and BE(w, 'bean', N(w, '760 | 0 420 .7'), N(w, '0 | .2 -880 .5 o'), .55, flip=True, pose='run'); FX(w, '.72 dust 120 -860 1 ; @cracker mark 330 -1130 CRUNCH 90')
def s11(w):
    C(w, '0 1.25 -560; @so 0 .95', sh='@takes 14;@so 20')
    if w.t < T(w, '@so') - .02: w.b.r(-900, -1700, 1800, 2000, 0, '#141a40', 0); P(w, 'space movie tv', 0, -230, 1.5, t=w.t * 2); w.b.glow(0, -560, 800, '#7fb0ff', .35); [A(w, n, x, 'sit', 'wow', 180, .6, 60, shadow=False) for n, x in (('D', -270), ('Z', 0), ('P', 260))]
    else: couch(w, f'300 | @so 760 .7 o', fz='laugh', fd='shock', fp='laugh', tilt='0 | @so 6 .6'); w.fx('hao m=#ff9a2e m2=#fff0b0 h=1.4 v=4', w.since('so'), (0, 0), dur=1.6, k=.7)
def s12(w): C(w, '60 1.25 -720; @she -60 1.7 -230; @check 0 1.3 -560'); couch(w, bob(w), z='SH095; @she idle; @check SH026', fz='think', fg='calm; @she smile', pop=False, yz=-14); FX(w, '@middle twinkle 10 -560 90 ; @cushion twinkle 60 -520 60')
def s13(w):
    w.flat('#ff9a4a', '#c8501f'); b = w.b
    with b.at(540, 980, 0, 2.3): props.cushion(b, '#ff8a2e', 420, 150, 0, 90 - 0); props.cushion(b, '#ffb45a', 400, 130, 0, -60 - 60 * ss(0, .3, w.t), -8)
    for i, (x, y, at) in enumerate(((250, 560, '@two'), (430, 480, '@coins'))): P(w, lambda b: (b.e(0, 0, 76, 76, GDC), b.e(0, 0, 54, 54, sh(GDC, .3), 5), b.t(0, 0, '$', 84, '#9a6a10')), x, y, 1, 12 * S_(w.t * 3 + i), at=at)
    for i, c in enumerate(('#3f8fe8', '#54d07a', '#e0669a')): P(w, lambda b, c=c: props.sock(b, c, 1.7), 620 + i * 130, 640 - i * 60, 1, 16 * S_(w.t * 3 + i), at=f'@three+{i * .14:.2f}')
    P(w, lambda b: props.paper(b, 260, 320, '#fff6b8', 5), 300, 1290, 1, -8, at='@note'); A(w, 'Z', 800, 'SH049', 'think', -30, .0)
GDC = '#ffcb2f'
def s14(w):
    w.flat('#37b6c9', '#1f6f9a'); b = w.b
    with b.at(540, 1010, -4, EASE['back'](cl(w.t * 5))): b.r(-400, -560, 800, 760, 16, '#fff6b8'); [b.l([(-340, -400 + i * 130), (340, -400 + i * 130)], 5, '#d8c878') for i in range(5)]; b.t(0, -330, 'REMEMBER TO RETURN', 74, INK, fit=700); b.t(0, -200, "GRAN'S KNITTING", 92, '#d0342c', fit=700); b.t(0, -70, 'NEEDLE', 150, '#d0342c', fit=700); b.t(200, 110, '- me', 76, '#3f5fc8', 'fredoka')
    if w.t > T(w, '@interesting') - .05: w.screen(); k = EASE['back'](cl((w.t - T(w, '@interesting') + .05) * 6)); b.at(820, 1560, 0, k).__enter__(); A(w, 'Z', 0, 'SH026', 'think', -20, 1.15, 500, shadow=False); b.c.restore()
def s15(w): C(w, '40 1.15 -560; @gran 0 .95; @pulls 0 1.3 -300', sh='@parks 12'); couch(w, N(w, '400 | @parks 150 .5 o'), z='point', fz='aha' if False else 'wow; @parks smile', fg='calm; @pulls wow', pop=False, yz=-30); FX(w, '.4 twinkle 430 20 120 ; 1.1 twinkle 430 20 90'); P(w, 2, '430 | @pulls 120 .4 back', '30 | @pulls -400 .4 back', .9, '80 | @pulls 20 .4', at=.3)
def s16(w): C(w, '-120 1.25 -560; @dad 30 1.12 -560'); P(w, 0, 420, 0, 1.5); A(w, 'G', -210, 'holdR; @dad hips', 'happy; @dad calm', 14, .88); w.t < T(w, '@dad') and HD(w, 'G', 'R', 2, .8, 0, 60); A(w, 'D', 250, 'SH017', 'think', -24, .98, 20); FX(w, '0 twinkle -330 -900 120 ; .2 twinkle -400 -820 70')
def s17(w):
    u = T(w, '@who') - .05; C(w, '-120 1.35 -560; @warm -140 1.6 -680; @who 40 .78 -850', sh='@who+.5 24')
    if w.t < u:
        A(w, 'G', -140, 'twist; @warm hips', 'smirk; @warm cocky', 10, .9, 10); [HD(w, 'G', s, 2, .7, r, 40) for s, r in (('R', 24), ('L', -24)) if w.t < T(w, '@warm')]; FX(w, '.25 bang -140 -560 90 ; .6 bang -140 -560 90'); return
    h = N(w, '0 | @who+.45 900 .35 back') + 10 * S_(w.t * 9); up = w.t > T(w, '@who+.45'); A(w, 'G', 190, 'hips; @who+.4 holdup .08', 'smirk; @who+.4 laugh', 0, .92, 20)
    with w.b.at(190, -h, 2 * S_(w.t * 7)): P(w, 3, 0, 0, 1.25); A(w, 'Pianist', 20, 'sit', 'calm; @who+.45 shock', -18, .74, -450, shadow=False)
    A(w, 'Z', -350, 'SH049; @sitting scared', 'wow; @sitting shock', 34, .84, 60); FX(w, '@who+.5 dust 190 20 2.4 ; @sitting+.3 mark -330 -1050 NOPE 150 #fff')
EP, cover, SEO = make(2, [
 Q('Why is the sofa airborne?', s1, '0 creak 1 ; .3 boing ; @sofa whoosh .8', .25, .25), Q("It's family movie night. Dad has the remote. Pip has the popcorn.", s2, '@dad click ; @pip crunch'), Q("I've got the good cushion and a firm policy against moving until the credits.", s3, '.1 cushion ; @credits sparkle .6'),
 Q('Then my feet leave the floor and the ceiling fan parts my hair.', s4, '.3 creak ; .3 launch .6 ; @ceiling whoosh flutter 1.2 ; @parts snap', post=.35), Q('I look over the edge.', s5, '.7 gasp', post=.3), Q('Gran June is lying on the rug, pressing the whole sofa up and down.', s6, '.45 thud 1.2 ; @pressing creak ; @up creak', post=.25),
 Q('<h:Could somebody move a little to the left?>', s7), Q('Dad slides over. Gran shakes her head. <h:Your other left, sweetheart.>', s8, '@slides cushion slide ; @other rubber squeak', post=.25), Q('Pip smells a business opportunity. She starts selling tickets for the upstairs seats.', s9, '.3 sparkle .7 ; @selling coin jingle ; @tickets cash drawer'),
 Q('Bean climbs aboard for a single cracker. Dad shifts again to balance the load.', s10, '.1 paw taps ; .7 cushion ; @cracker crunch ; @shifts cushion slide'), Q('On the screen, a spaceship takes off. So do we.', s11, '@takes rumble ; @so launch 1.4 ; @so cheer .5', post=.55),
 Q("I ask Gran how many reps she's got left. She asks me to check under the middle cushion.", s12, '@check creak .7 ; @middle sparkle .5'), Q('I find two coins, three socks and a little note in my handwriting', s13, '@two coin jingle ; @coins coin clink ; @three pop ; @socks pop ; @note paper rustle', post=.05), Q("that says, Remember to return Gran's knitting needle. Interesting.", s14, '0 paper snap ; @interesting boing .7', post=.35),
 Q('I point to a glint under the rug. Gran parks us neatly on the sofa legs and pulls out the needle.', s15, '.4 glass plink ; @parks thump 1.2 ; @pulls whoosh'), Q('<h:There you are!> Dad asks if that was her workout.', s16, '0 ding'),
 Q("She clicks her needles together. <h:That was the warm-up. Who's sitting on the piano?>", s17, '.2 two clicks ; .55 two clicks ; @who suspense .8 ; @who+.5 rumble 1.3 ; @sitting gasp', post=1.0)],
 [(0, 'big'), (1, 'main'), (4, 'stop'), (5, 'big'), (6, 'main'), (11, 'sneak'), (14, 'main'), (16, 'big')],
 (lambda w: (C(w, '0 1.02', fy=1660) if False else w.cam(x=0, z=1.0, fy=1640), couch(w, 330, fd='shock', fz='shock', fp='laugh', fg='grit', fan=False)), 0, 'GRANDMA', 'BENCHED US!'), lambda w: A(w, 'G', -340, 'flex', 'cocky', 16, .78, 30))
