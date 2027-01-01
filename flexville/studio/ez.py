"""Staging shorthand, so an episode file reads like a shot list.
Times: '1.2' seconds, '@word' when that word is spoken ('@word#2' = second time), '@word+.3', 'e-.5' = before the end.
Numbers over time: '0 | @jump -300 .4 back | 1.9 0 .3 i' = start value, then (when, value, how long, ease).
States over time: 'idle; @wave cheer; 1.2 flex'."""
from gags import *
import special, extras, seo
GD, ST, WD, DK, PK = props.GD, props.ST, props.WD, props.DK, props.PK; S_, C_ = math.sin, math.cos; EASE.setdefault('l', lambda u: u)
WHO = dict(Z='Zippy', M='Mirror Zip', G='Gran June', D='Dad', O='Mom', P='Pip', K='Mr. Pike', C='Coach Dot', W='Mayor Watt', L='Luna', R='Ruby', I='Mia', B='Bella', V='Nova', A='Zara', OZ='Old Zippy', OD='Old Dad', SM='Steel Mask', MM='Multi Man', MV='Madame Volt', GC='Giant Champion')
who = lambda n: WHO.get(n, n) if isinstance(n, str) else n
def T(w, s):
    if not isinstance(s, str): return float(s)
    m = re.match(r'^(@[^+\-]+|e)?([+\-]?[\d.]+)?$', s)
    if not m: raise ValueError('time? ' + s)
    o = float(m[2] or 0); return o + (w.at(m[1][1:]) if m[1] and m[1][0] == '@' else w.d if m[1] else 0)
def N(w, s, t=None):
    """a number, or a small timeline"""
    if s is None or not isinstance(s, str): return s
    t = w.t if t is None else t; L = [q.split() for q in s.split('|')]; v = float(L[0][0])
    for q in L[1:]:
        a = T(w, q[0]); d = float(q[2]) if len(q) > 2 else .3; u = cl((t - a) / max(d, 1e-3)); v = lerp(v, float(q[1]), EASE[q[3] if len(q) > 3 else 'io'](u) if 0 < u < 1 else u)
    return v
def SQ(w, s):
    if not isinstance(s, str) or ';' not in s: return s
    o = []
    for q in s.split(';'):
        q = q.split(); o.append((0., q[0]) if len(q) == 1 else (T(w, q[0]), q[1], *([float(q[2])] if len(q) > 2 else [])))
    return o
def C(w, cuts='0 .95', push=.05, sh=None, y=None, roll=0, **k):
    """camera cuts 'x z [midrow] ; @word x z [midrow]'; midrow = world row kept at mid-frame, none = floor at the bottom. Each framing creeps in by push"""
    L = [q.split() for q in cuts.split(';')]; R = []
    for i, q in enumerate(L):
        a = 0. if i == 0 else T(w, q[0]); q = q if i == 0 else q[1:]; R.append((a, *[float(z) for z in q]))
    i = max(j for j, q in enumerate(R) if j == 0 or q[0] <= w.t); a, x, z = R[i][:3]; e = R[i + 1][0] if i + 1 < len(R) else w.d; u = cl((w.t - a) / max(e - a, .1)); z *= 1 + push * u; s = 0
    for q in (sh or '').split(';'):
        if q.strip(): p = q.split(); d = w.t - T(w, p[0]); s += float(p[1]) * math.exp(-6 * d) if d > 0 else 0
    w.cam(x=x, z=z, **({} if len(R[i]) < 4 else dict(y=R[i][3])), shake=s, roll=roll, **k)
def A(w, n, x=0, m='idle', f=None, yaw=0, s=1, y=0, **k):
    """an actor; x, y, s, yaw, tilt take timelines; walking follows x"""
    X = N(w, x); g = {q: N(w, k.pop(q)) for q in ('tilt', 'sx', 'alpha') if q in k}; S = N(w, s); m = SQ(w, m)
    if 'v' not in k and isinstance(x, str): k['v'] = abs(X - N(w, x, 0)) / max(.2, S); k.setdefault('gait', 1)
    if S <= .01: return None
    return w.actor(who(n), X, N(w, y), m, SQ(w, f), yaw=N(w, yaw), s=S, **g, **k)
BY = None
def thing(w, n):
    """find a drawing by name: 0..3 = this episode's props, 'ZG43:0', or any named prop, set piece, creature or odd body"""
    global BY
    if callable(n): return lambda b, t: n(b)
    if isinstance(n, int): return props.PR[w.ep][n][1]
    if re.match(r'^ZG\d\d:\d$', n): return props.PR[n[:4]][int(n[5])][1]
    if BY is None: BY = {q: f for p in sets.POOL.values() for q, f in p}; BY = {q: (lambda b, t, f=f: f(b)) for q, f in BY.items()}; BY.update({q: f for v in props.PR.values() for q, f in v}); BY.update({q: v[1] for q, v in extras.XP.items()}); BY.update(special.BODIES); BY.update(beasts.ALL)
    return BY[n]
def P(w, n, x=0, y=0, k=1, rot=0, at=None, till=None, t=None, sx=None, a=None):
    """put a thing; at = pops in then, till = gone after"""
    z = 1.
    if at is not None:
        q = w.t - T(w, at)
        if q < 0: return
        z = EASE['back'](cl(q * 5))
    if till is not None and w.t > T(w, till): return
    k = N(w, k) * z; f = thing(w, n)
    if k > .01:
        with w.b.at(N(w, x), N(w, y), N(w, rot), k * (sx or 1), k):
            if a is not None:
                with w.b.alpha(N(w, a)): f(w.b, w.t if t is None else t)
            else: f(w.b, w.t if t is None else t)
def BE(w, fn, x=0, y=0, k=1, flip=False, **kw):
    """a creature with its own options: BE(w, 'bean', x, y, pose='run')"""
    kw = {q: (N(w, v) if isinstance(v, str) and '|' in v else v) for q, v in kw.items()}; K = N(w, k)
    with w.b.at(N(w, x), N(w, y), 0, -K if flip else K, K): getattr(beasts, fn)(w.b, w.t, **kw)
def HD(w, n, side, what, k=1, rot=0, dy=-26, follow=1.):
    """put a thing in a hand"""
    f = thing(w, what); w.grip(who(n), side, lambda b: f(b, w.t), k, N(w, rot), dy, follow)
def FX(w, s):
    """'@word bang x y r TEXT ; 0 mark x y TEXT size color ; .4 poof x y r ; dust x y k ; twinkle x y r ; confetti x y n ; CODE x y k' ; _ in text = space"""
    b = w.b
    for q in s.split(';'):
        q = q.split(); t = w.t - T(w, q[0]); n = q[1]; z = q[2:]; x, y = float(z[0]), float(z[1]); tx = z[3].replace('_', ' ') if len(z) > 3 else ''
        if t < 0: continue
        if n == 'bang': vfx.bang(b, t, x, y, float(z[2]), tx, dur=.8 if tx else .35)
        elif n == 'mark': vfx.mark(b, t, x, y, z[2].replace('_', ' '), float(z[3]) if len(z) > 3 else 150, z[4] if len(z) > 4 else '#ffd23f', float(z[5]) if len(z) > 5 else 1.1)
        elif n == 'poof': vfx.poof(b, t, x, y, float(z[2]), z[3] if len(z) > 3 else '#fff')
        elif n == 'dust': vfx.dust(b, t, x, y, float(z[2]) if len(z) > 2 else 1.)
        elif n == 'twinkle': vfx.twinkle(b, t, x, y, float(z[2]) if len(z) > 2 else 50)
        elif n == 'confetti': vfx.confetti(b, t, x, y, int(z[2]) if len(z) > 2 else 60)
        else: 
            with b.at(0, y): w.fx(n, t, (x, 0), k=float(z[2]) if len(z) > 2 else 1.)
def say(w, n, txt, x, y, t0=0, d=9, size=60, c='#fff', tc=INK, k=1.):
    """a speech or thought card next to someone"""
    q = w.t - T(w, t0)
    if 0 <= q <= d:
        e = EASE['back'](cl(q * 6)); W_ = max(textw(z, size, 'lucky') for z in txt.split('\n')) + 70; H_ = size * 1.05 * (txt.count('\n') + 1) + 50
        with w.b.at(x, y, 0, max(.01, e * k)): w.b.r(-W_ / 2, -H_ / 2, W_, H_, 34, c); w.b.t(0, 0, txt, size, tc, 'lucky')
def lie(w, n, x, y=0, m='idle', f=None, s=1, flip=False, press=None, **k):
    """on the back, face up and turned to us; head to the left (to the right when flip); press 0..1 = pushing something up"""
    if press is not None:
        u = cl(N(w, press)); z = lerp(.16, .56, u)
        def pose(Q):
            Q = dict(Q)
            for q, d in (('L', 1), ('R', -1)): Q['a' + q] = [d * .06, -.04, z]; Q['e' + q] = [d * .9, -.5, -.3]; Q['k' + q] = 'mo'
            return Q
        k['P'] = pose; m = 'dung'
    d = -1 if flip else 1; k.setdefault('look', (-52 * d, 0)); return A(w, n, x, m, f, 90 * d, s, y, tilt=-90 * d, shadow=False, **k)
def pushup(w, n, x, y=0, u=0., f='strain', s=1, ceil=False, flip=False, hands=None, **k):
    """side-on push-up, toes at x, head to the right; u 0 = nose at the floor, 1 = arms straight; ceil = hanging from y"""
    u = N(w, u); z = lerp(.10, .47, u)
    def pose(Q):
        Q = dict(Q); 
        for q, d in (('L', 1), ('R', -1)): Q['a' + q] = [d * .02, lerp(.02, -.17, u), z]; Q['e' + q] = [d * .5, -.9 if u > .5 else -.6, -.5]; Q['k' + q] = 'mo'
        Q['hd'] = [-.35, 0, 0]; return Q
    b = w.b; b.soft(x + 380 * s * (-1 if flip else 1), y + (4 if not ceil else -4), 420 * s, 20, '#0a1030', .28, 9); X = -1 if flip else 1
    tl = lerp(81, 64, u); k['over'] = dict(k.get('over') or {}, hrot=-tl + 6 * S_(w.t * 2), hM=rig.rot(.10, .55, 0))
    with b.at(x, y, 0, X, -1 if ceil else 1):
        j = A(w, n, 0, 'dung', f, 90, s, -30 * s, tilt=tl, shadow=False, P=pose, **k)
    w.j[who(n)] = {q: ((x + X * v[0], y + (-1 if ceil else 1) * v[1]) if isinstance(v, tuple) else v) for q, v in j.items()}; return w.j[who(n)]
rig.GYM.update({'dung': '0 dung B:buong ; 1 dung B:buong', 'holdR': '0 wide L:chongnanh R:dangcao tw6 ; .4 wide L:chongnanh R:dangcao tw10 ha.02 ; .8 wide L:chongnanh R:dangcao tw6 ; lap', 'holdL': '0 wide L:dangcao R:chongnanh tw-6 ; .4 wide L:dangcao R:chongnanh tw-10 ha.02 ; .8 wide L:dangcao R:chongnanh tw-6 ; lap',
    'show': '0 dung R:trao L:buong ; .6 dung R:trao L:buong ng2 ; 1.2 dung R:trao L:buong ; lap', 'both': '0 dung B:trao ; .6 dung B:trao ng2 ; 1.2 dung B:trao ; lap', 'pray': '0 dung B:pray gat8 ; .5 dung B:pray gat12 ; 1 dung B:pray gat8 ; lap', 'thumb': '0 dung R:thumb L:chongnanh ; .5 dung R:thumb L:chongnanh nd4 ; 1 dung R:thumb L:chongnanh ; lap', 'phone': '0 dung R:phone L:chongnanh gat14 ; .6 dung R:phone L:chongnanh gat17 ; 1.2 dung R:phone L:chongnanh gat14 ; lap', 'call': '0 dung R:ear L:buong nd-4 ; .6 dung R:ear L:buong nd-7 ; 1.2 dung R:ear L:buong nd-4 ; lap', 'twist': '0 dung B:flexlow tw-26 ; .22 dung B:flexlow tw26 ha.05 ; .44 dung B:flexlow tw-26 ; lap', 'dance': '0 wide R:dangcao L:chongnanh ngh6 ; .28 wide L:dangcao R:chongnanh ngh-6 ha.05 ; .56 wide R:dangcao L:chongnanh ngh6 ; lap'})
# ---------------------------------------------------------------- audio list, call to action, cover
def snd(s):
    """'0 whoosh .8 ; @word+.2 pop ; e-.4 thud' -> Shot fx"""
    o = []
    for q in filter(None, (z.strip() for z in s.split(';'))):
        q = q.split(); g = 1.
        if re.match(r'^[\d.]+$', q[-1]) and len(q) > 2: g = float(q.pop())
        m = re.match(r'^(@[^+\-]+|e)?([+\-]?[\d.]+)?$', q[0]); of = float(m[2] or 0); t = ((m[1][1:], of) if of else m[1][1:]) if m[1] and m[1][0] == '@' else of if not m[1] or of < 0 else -.01; o.append((t, ' '.join(q[1:]), g))
    return o
def Q(text, draw, fx='', pre=.06, post=.2, **k): return Shot(text, draw, pre=pre, post=post, fx=snd(fx), **k)
CTA = ('Subscribe. It counts as cardio.', 'Subscribe. Your thumb needs the workout.', "Subscribe. That's one rep, done.", 'Subscribe. Tomorrow gets weirder.', 'Subscribe. Lift that finger.')
def cta(n, buddy=None, mood='happy'):
    """the last beat of every film: Zippy presses a giant SUBSCRIBE button like a barbell"""
    def draw(w):
        t = w.t; b = w.b; w.flat(('#ff9a2e', '#37b6c9', '#8f6be8', '#54b86a', '#ff6f91')[n % 5], rays=True, y=1000); hit = .62; up = EASE['back'](cl((t - .1) * 4)); pr = math.exp(-7 * max(0, t - hit)) if t > hit else 0
        with b.at(540, 1400, 0, 1.0):
            if buddy: buddy(w)
            A(w, 'Z', 0, 'holdup', f'strain; {hit} laugh', 0, 1., wind=.3); j = w.j['Zippy']; y = min(j['haL'][1], j['haR'][1]) - 60
            with b.at(0, y, 3 * S_(t * 9), up * (1 + .12 * pr)): b.r(-430, -120, 860, 190, 50, '#8a1420'); b.r(-430, -150 + 26 * pr, 860, 190, 50, '#ff2f3f'); b.p([(-366, -100 + 26 * pr), (-366, -12 + 26 * pr), (-286, -56 + 26 * pr)], '#fff', 0); b.t(50, -54 + 26 * pr, 'SUBSCRIBE', 128, '#fff', 'lucky', fit=620)
        w.screen(); vfx.confetti(b, t - hit, 540, 420, 80, 1.4); q = t - hit
        if q > 0: [b.l([(540 + C_(a) * (470 + 260 * q), 430 + S_(a) * (190 + 200 * q)), (540 + C_(a) * (540 + 330 * q), 430 + S_(a) * (240 + 250 * q))], 16, '#fff', cl(1 - q * 1.6)) for a in [i * .5236 for i in range(12)]]
    return Shot(CTA[n % 5], draw, pre=.12, post=.42, fx=[(0, 'whoosh', .6), (.62, 'ding bell', .9), (.64, 'confetti burst', .5)])
def title_card(b, top, big, c='#ffd23f'):
    """cover words: small line over a huge one, both short"""
    b.c.resetMatrix()
    with b.at(540, 250, -4): b.t(0, -78, top, 150, '#fff', 'lucky', 24, INK, fit=960); b.t(0, 96, big, 215, c, 'lucky', 28, INK, fit=990)
def make(n, shots, moods=None, cover=None, buddy=None):
    """Episode, cover function and SEO in one go. cover = (draw(w), time, 'small words', 'BIG WORDS'[, colour])"""
    d0 = shots[0].draw; tt = seo.ROW[n][0].upper().split(); h = (len(tt) + 1) // 2
    def first(w): d0(w); w.title(' '.join(tt[:h]) + '\n' + ' '.join(tt[h:]), 0, min(2.1, w.d), 190, 104, '#ffd23f')
    shots[0].draw = first; e = f'ZG{n:02d}'; EP = Episode(e, shots + [cta(n, buddy)], moods=(lambda ep: [(ep.t0[i], m) for i, m in moods]) if moods else None)
    def cov(c, ep):
        b = Brush(c); i = cover[1] if isinstance(cover[1], int) else 0; w = Ctx(b, ep.id, ep.loc, ep.clips[i], .45, 1); cover[0](w); vignette(c); title_card(b, *cover[2:])
    return EP, cov, seo.meta(n)
# ---------------------------------------------------------------- shared staging, grown episode by episode
rig.GYM.update({'lotus': '0 ngoi B:dogoi ; .9 ngoi B:dogoi ha.01 ; 1.8 ngoi B:dogoi ; lap', 'lean': '0 lean B:dongoai ng12 ; .5 lean B:dongoai ng14 ; 1 lean B:dongoai ng12 ; lap', 'down': '0 squat B:cross ; .6 squat B:cross ha.01 ; 1.2 squat B:cross ; lap', 'toes': '0 tiptoe B:buong ; .5 tiptoe B:buong ngh2 ; 1 tiptoe B:buong ngh-2 ; lap', 'hang': '0 dung B:bamcao ; .7 dung B:bamcao ngh2 ; 1.4 dung B:bamcao ngh-2 ; lap', 'bow': '0 dung B:buong ; .35 dung R:chongnanh L:dongoai ng48 gat20 ; 1.1 dung R:chongnanh L:dongoai ng48 gat20 ; 1.5 dung B:buong'})
cast.CAST['Barefoot Zippy'] = cast.D(band=OR, bottom=('shorts', OR), wrist=OR, shoe=(INK, INK)); WHO['BZ'] = 'Barefoot Zippy'
def mob(w, m='idle', f='happy', n=12, x0=-620, x1=620, y=-60, s=.6, rows=2, seed=0, yaw=0, sync=True, dy=-150, **k):
    """a crowd of townspeople; sync = everybody moves on the same beat"""
    c = -(-n // rows)
    for r in range(rows):
        for i in range(c): q = r * c + i; A(w, seed + q * 3 + 1, lerp(x0, x1, (i + .5 * (r % 2)) / max(1, c - .5)), m[q % len(m)] if isinstance(m, (list, tuple)) else m, f[q % len(f)] if isinstance(f, (list, tuple)) else f, yaw, s * (1 - .10 * (rows - 1 - r)), y + dy * (rows - 1 - r), t=w.t if sync else w.t + q * .23, **k)
def pull(w, n, x=0, d=0, f='strain', bar=-1130, s=1., m='dung', **k):
    """hanging from a bar at height bar; d = how far the body has climbed (about 430 puts the chin over it)"""
    d = N(w, d)
    def pose(Q):
        Q = dict(Q)
        for q, e in (('L', 1), ('R', -1)): Q['a' + q] = [e * .30, .60 - d / 603, .05 if d < 250 else .16]; Q['e' + q] = [e * 1., -.5, -.2]; Q['k' + q] = 'nam'
        return Q
    return A(w, n, x, m, f, 0, s, bar + (1005 - 0) * s - d * s, P=pose, shadow=False, **k)
def shirt(c='#fff', bumps=0, txt=None):
    """a T-shirt for Zippy; bumps = little abs showing through"""
    def mid(b, S, J):
        cast.torso(b, (S['neck'][0], S['neck'][1] + 4), (S['hip'][0], S['hip'][1] - 6), c, 46, 52); n, h = S['neck'], S['hip']
        for i in range(bumps): b.e(lerp(n[0], h[0], .5) + (-1 if i % 2 else 1) * 21, lerp(n[1], h[1], .42 + .22 * (i // 2)), 17, 15, c, 5)
        txt and b.t((n[0] + h[0]) / 2, lerp(n[1], h[1], .5), txt, 40, INK, fit=84)
    return dict(mid=mid)
def dark(w, a=.72, c='#060a24', holes=()):
    """lights out; holes = (x, y, r) pools of light in world units"""
    b = w.b; b.c.saveLayer(None, None); b.c.drawRect(skia.Rect.MakeLTRB(-4000, -5000, 4000, 3000), b.paint(c, a))
    for x, y, r in holes: S = skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col('#000', 1), col('#000', .85), col('#000', 0)], [0, .55, 1]); b.c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=S, BlendMode=skia.BlendMode.kDstOut))
    b.c.restore()
def storeys(w, F2=-1290, wall='#bfe3d0', hole=None, items=(('stove', -560, 0, 1),), x0=-1300):
    """a second room above this one, floor at F2; hole = x of a broken gap in the ceiling"""
    b = w.b; b.r(x0, F2 - 2200, 2600, 2200, 0, wall, 0, .1); [b.l([(x, F2 - 2200), (x, F2)], 26, sh(wall, -.06), .8) for x in range(x0 + 200, -x0, 130)]; b.r(x0, F2 - 70, 2600, 70, 0, '#fff', 6)
    for n, x, y, k in items: P(w, n, x, F2 + y, k)
    b.r(x0, F2 - 8, 2600, 56, 0, '#b5793f'); b.r(x0, F2 + 44, 2600, 130, 0, '#e8d8c0')
    if hole is not None:
        with b.at(hole, F2 + 242): b.s('M-170 -262L-120 -200L-184 -150L-130 -110L-160 -50L-60 -66L0 -44L70 -70L150 -48L128 -112L180 -150L124 -196L172 -262Z', '#2a2038')
def shad(w, x, m='idle', y=0, s=.95, yaw=0, c='#1b2452', a=.9, eyes='calm', **k):
    """Zippy's shadow as its own person: a flat cut-out with two pale eyes"""
    with special.silhouette(w.b, c, a): j = A(w, 'Z', x, m, 'flat', yaw, s, y, shadow=False, **k)
    hx, hy = j['head']; d = 26 * S_(j['yaw']) * s
    if eyes: [(w.b.e(hx + d + e * 34 * s, hy + 6, 11 * s, 20 * s * (.35 if eyes == 'sleepy' else 1), '#dfe6ff', 0, 0) if (w.t * .7) % 2.6 > .12 else None) for e in (-1, 1)]
    return j
def reach(R=None, L=None, kind='nam'):
    """pose tweak: put a hand where you want it, in units of 603 px from the shoulder line: (out to the side, up, forward)"""
    def pose(Q):
        Q = dict(Q)
        for q, v, d in (('R', R, -1), ('L', L, 1)):
            if v: Q['a' + q] = [d * v[0], v[1], v[2]]; Q['e' + q] = [d * .8, -.8, -.2]; Q['k' + q] = kind
        return Q
    return pose
def robo(w, x, y=0, k=1.5, talk=0., on=True, rot=0, finger=0, flash=False):
    """the stand-in Coach robot with a working mouth, a pointing arm and its battery light"""
    def f(b):
        props.robot(b, w.t, on)
        if talk: m = talk * abs(S_(w.t * 15)); b.r(-34, -434, 68, 12 + 34 * m, 10, '#7dffe0', 5)
        if flash and w.t * 5 % 1 < .5: b.r(-54, -310, 108, 74, 14, '#e8433f', 5); b.t(0, -273, 'LOW', 42, '#fff')
        if finger: b.tube([(92, -310), (170, -380), (150, -380 - 190 * finger)], 26, '#aab6c8'); b.l([(150, -400 - 190 * finger), (150, -450 - 190 * finger)], 16)
    P(w, f, x, y, k, rot)
def counter(w, x=0, y=0, W_=620, H_=430, c='#7fc6b4'):
    """a kitchen counter; things go on top at y - H_"""
    b = w.b; b.r(x - W_ / 2, y - H_ + 30, W_, H_ - 30, 10, c); n = max(1, round(W_ / 210)); g = W_ / n; [(b.r(x - W_ / 2 + i * g + 16, y - H_ + 64, g - 32, H_ - 110, 10, sh(c, .16), 6), b.e(x - W_ / 2 + i * g + g - 44, y - H_ + 120, 11, 11, GD, 4)) for i in range(n)]; b.r(x - W_ / 2 - 20, y - H_, W_ + 40, 44, 12, '#fff3dc')
def CH(w, x, y, k=1., buff=1., rot=0, sx=1, **kw): P(w, lambda b: beasts.chick(b, w.t, buff, 1., **kw), x, y, k, rot, sx=sx)
def sunny(w, x=0, wall='#ffe9a8'):
    """a bright room with the sun in the window: somebody else's stolen Sunday"""
    b = w.b; b.r(x - 1400, -2600, 2800, 2600, 0, wall, 0, .08); [b.l([(x - 1300 + i * 170, -2600), (x - 1300 + i * 170, 0)], 30, sh(wall, .25), .7) for i in range(16)]; b.r(x - 1400, -40, 2800, 900, 0, '#c98a4b', 0); b.r(x - 1400, -60, 2800, 40, 0, '#fff', 5)
def window(w, x, y, W_=420, H_=420, sky='#8fdcff', sun=True, open_=False):
    b = w.b; b.r(x - W_ / 2 - 26, y - H_ / 2 - 26, W_ + 52, H_ + 52, 14, '#fff'); p = rrect(x - W_ / 2, y - H_ / 2, W_, H_, 6); b.f(p, sky, 7)
    with b.clip(p): sun and (b.glow(x + 60, y - 50, 300, '#fff3a0', .9), b.e(x + 60, y - 50, 74, 74, '#ffd23f'), [b.l([(x + 60 + C_(a + w.t * .3) * 96, y - 50 + S_(a + w.t * .3) * 96), (x + 60 + C_(a + w.t * .3) * 126, y - 50 + S_(a + w.t * .3) * 126)], 12, '#ffd23f') for a in [i * .785 for i in range(8)]]); b.s(f'M{x - W_} {y + H_ / 2}Q{x - 60} {y + H_ * .1} {x + W_} {y + H_ / 2}Z', '#7ccf6a', 5)
    not open_ and (b.r(x - 8, y - H_ / 2, 16, H_, 0, '#fff', 4), b.r(x - W_ / 2, y - 8, W_, 16, 0, '#fff', 4)); b.r(x - W_ / 2 - 46, y + H_ / 2 + 20, W_ + 92, 34, 8, '#fff')
def onearm(w, n, x, f=None, s=.92, y=50, up=.74, m='hips', yaw=0, **k):
    """one straight arm overhead; returns where the hand is"""
    return A(w, n, x, m, f, yaw, s, y, P=reach(R=(.26, up, .1)), **k)['haR']
def melon(b, r=70):
    b.e(0, 0, r, r * .92, '#4cae52'); [b.l(f'M{x * r} {-.86 * r * (1 - abs(x) * .3)}Q{x * 1.5 * r} 0 {x * r} {.86 * r * (1 - abs(x) * .3)}', max(3, r * .11), '#2c7a37') for x in (-.6, -.2, .2, .6)]; b.c.drawOval(skia.Rect.MakeLTRB(-r, -r * .92, r, r * .92), b.paint(INK, 1, 7))
def glass(w, x, y, W_=420, H_=900, c='#dff1fb', frame='#c9d3e0', fill=None):
    """a standing mirror or a sheet of glass; fill() draws what is in it"""
    b = w.b; b.r(x - W_ / 2 - 24, y - H_ - 24, W_ + 48, H_ + 48, 34, frame); p = rrect(x - W_ / 2, y - H_, W_, H_, 22); b.f(p, c, 6)
    with b.clip(p):
        fill and fill(); [b.p([(x + a * W_, y - H_), (x + (a + .10) * W_, y - H_), (x + (a - .35) * W_, y), (x + (a - .45) * W_, y)], '#fff', 0) if False else b.c.drawPath(poly([(x + a * W_, y - H_), (x + (a + .10) * W_, y - H_), (x + (a - .35) * W_, y), (x + (a - .45) * W_, y)]), b.paint('#fff', .35)) for a in (.15, .32)]
def hop(w, x=0, rate=1.25, f='happy', s=.9, y=60, H_=100, n='Z', c=None, rope=True, two=False, t=None, m='SH004'):
    """skipping rope: returns the jump phase, 0..1 (top of the jump at .25)"""
    t = w.t if t is None else t; u = (t * rate) % 1; up = max(0, S_(2 * math.pi * u)); a = 2 * math.pi * u * (2 if two else 1); b = w.b
    def rp():
        J = w.j[who(n)]; L, R = J['haL'], J['haR']; d = S_(a); cy = (y + 90) if d > 0 else -1180 * s; my = lerp((L[1] + R[1]) / 2, cy, abs(d) * 1.32); wd = 330 * s * (1 - .25 * abs(C_(a)))
        q = f'M{L[0]} {L[1]}C{x + wd} {my} {x + wd * .4} {my} {x} {my}C{x - wd * .4} {my} {x - wd} {my} {R[0]} {R[1]}'; b.l(q, 20); b.l(q, 11, c or GD)
    front = C_(a) < 0; J = A(w, n, x, m, f, 0, s, y - H_ * up, shadow=False, P=reach(R=(.52, -.22 + .05 * S_(a), .12), L=(.52, -.22 + .05 * S_(a), .12))); rope and rp(); b.soft(x, y + 4, 130 * (1 - .4 * up), 16, '#0a1030', .3, 8); return u
def lamp3(w, x, y, k=1., on='r'):
    """a traffic light showing r, y or g"""
    b = w.b
    with b.at(x, y, 0, k):
        b.r(-12, -250, 24, 250, 6, '#56627a'); b.r(-58, -440, 116, 260, 26, '#2b3148')
        for i, (q, c) in enumerate((('r', '#ff4f4f'), ('y', '#ffd23f'), ('g', '#4be07a'))): on == q and b.glow(0, -398 + i * 88, 110, c, .8); b.e(0, -398 + i * 88, 32, 32, c if on == q else sh(c, -.62), 5)
def bus(w, x, y=0, k=1., rot=0, sq=0, c='#e8433f', txt='DOWNTOWN', riders=True, flip=False, face=None):
    """a city bus that can squash (sq) and hop"""
    b = w.b
    with b.at(x, y, rot, -k if flip else k, k):
        with b.at(0, 0, 0, 1 + .10 * sq, 1 - .16 * sq):
            b.r(-500, -500, 1000, 440, 56, c); b.r(-500, -190, 1000, 34, 0, '#ffd23f', 5); b.r(-460, -450, 760, 210, 20, '#bfeaff'); b.r(330, -450, 140, 340, 16, '#bfeaff')
            for i in range(5):
                X = -388 + i * 152
                if riders: b.e(X, -300, 50, 50, '#fff', 6); b.e(X - 14 + 6, -304, 6, 9, INK, 0, 0); b.e(X + 20, -304, 6, 9, INK, 0, 0); b.s(f'M{X - 50} -312C{X - 50} -366 {X + 50} -366 {X + 50} -312Q{X} -340 {X - 50} -312Z', ('#7a4a2a', '#ffb02e', '#25242c', '#e8433f', '#6f4fd0')[i], 5); face == 'happy' and b.s(f'M{X - 14} -284Q{X + 4} -256 {X + 24} -284Z', '#7a2230', 4)
                i and b.r(X - 82, -450, 12, 210, 0, c, 4)
            with b.at(-120, -520, 0, -1 if flip else 1, 1): b.r(-130, -26, 260, 52, 12, '#25242c'); b.t(0, 2, txt, 38, '#ffd23f', fit=230)
            b.e(480, -130, 20, 20, '#fff3a0', 5)
        for X in (-300, 300): props.wheel(b, X, -50 + 16 * (sq < 0) * -sq, 66, '#25242c', '#c3cad6', w.t * 200)
def chat(w, x, y, k, title, sub, L, c='#5b4aa8', W_=620, H_=1060):
    """a phone showing a group chat; L = (time, side 'l'|'r', sender, text)"""
    b = w.b; on = [q for q in L if w.t >= T(w, q[0])]
    with b.at(x, y, 0, k):
        b.r(-W_ / 2 - 26, -H_ - 30, W_ + 52, H_ + 60, 60, '#25242c'); p = rrect(-W_ / 2, -H_, W_, H_, 38); b.f(p, '#eef0fb', 0)
        with b.clip(p):
            hs = [150 if len(q[3]) > 20 else 104 for q in on]; tot = sum(hs) + 26 * len(hs); Y = min(-H_ + 170, -40 - tot)
            for q, h_ in zip(on, hs):
                e = EASE['back'](cl((w.t - T(w, q[0])) * 6 + .02)); wd = min(W_ - 90, max(textw(z, 46, 'fredoka') for z in q[3].split('\n')) + 60); r = q[1] == 'r'; X = W_ / 2 - 24 - wd / 2 if r else -W_ / 2 + 24 + wd / 2
                with b.at(X, Y + h_ / 2, 0, max(.01, e)): b.r(-wd / 2, -h_ / 2 + 30, wd, h_ - 34, 26, '#9be36a' if r else '#fff', 5); b.t(0, 13, q[3], 46, INK, 'fredoka', fit=wd - 34); b.t((wd / 2 - 14) * (1 if r else -1), -h_ / 2 + 14, q[2], 27, '#6b6f80', 'fredoka', al='r' if r else 'l')
                Y += h_ + 26
            b.r(-W_ / 2, -H_, W_, 140, 0, c, 0); b.t(0, -H_ + 56, title, 56, '#fff', fit=W_ - 60); b.t(0, -H_ + 108, sub, 32, '#d9d2ff', 'fredoka')
def inside(w, tilt=0, wall='#7a5a4a'):
    """inside the garage while somebody carries it: everything leans"""
    b = w.b; w.cam(x=0, z=1.0, y=-620, roll=tilt); b.r(-1600, -2200, 3200, 2400, 0, wall, 0, .1); [b.l([(x, -2200), (x, 0)], 20, sh(wall, -.1), .8) for x in range(-1500, 1600, 200)]; b.r(-1600, -20, 3200, 900, 0, '#8d8a94', 7); b.p([(-1600, -1500), (0, -1900), (1600, -1500), (1600, -1440), (0, -1830), (-1600, -1440)], '#a8503a'); [b.r(x, -1460, 44, 1440, 4, '#a8703f') for x in (-620, 580)]
def sky(w, c1='#6fc3f5', c2='#d6f1ff', n=7, v=0, rise=0):
    """open sky with drifting clouds, drawn in world units over the set; v = sideways speed, rise = how fast we go up"""
    b = w.b; c = b.c; S = skia.GradientShader.MakeLinear([skia.Point(0, -2400), skia.Point(0, 800)], [col(c1), col(c2)]); c.drawRect(skia.Rect.MakeLTRB(-4000, -5000, 4000, 3000), skia.Paint(Shader=S))
    for i in range(n):
        X = (h1(i + 3) * 2600 + w.t * v * (.5 + h1(i))) % 2600 - 1300; Y = (h1(i + 40) * 2600 + w.t * rise * (.5 + h1(i + 8))) % 2600 - 1900; props.cloud(b, X, Y, .7 + h1(i + 70) * .9)
def deck(w, rail=True, c='#c9a27a', y=0):
    """the gym roof: planks and a yellow rail"""
    b = w.b; rail and [P(w, 'ZG26:2', x, y - 30, 1.25) for x in (-780, 0, 780)]; b.r(-1600, y - 34, 3200, 1200, 0, c, 7); [b.l([(x, y - 30), (x * 1.5, y + 900)], 5, sh(c, -.2)) for x in range(-1400, 1500, 160)]
def gymbox(w, x, y, k=1., fly=True): P(w, 'flying Bolt Gym', x, y, k)
def worn(w, n, what, k=1., dy=30, rot=0):
    """hang a thing round a neck"""
    j = w.j[who(n)]; x = lerp(j['neck'][0], j['chest'][0], .5); P(w, what, x, j['neck'][1] + dy + 190 * k, k, rot)
GOLD = lambda b: props.medal(b, GD, '#3f7fe8', 1., '1')
def tongue(w, n='Z', k=1.):
    """a dog's idea of a human face"""
    j = w.j[who(n)]; r = j['r']; x = j['head'][0] + 30 * S_(j['yaw']) * k; y = j['head'][1] + r * .52; w.b.s(f'M{x - 20 * k} {y - 8}L{x + 20 * k} {y - 8}L{x + 20 * k} {y + (40 + 10 * S_(w.t * 14)) * k}Q{x} {y + (64 + 12 * S_(w.t * 14)) * k} {x - 20 * k} {y + (40 + 10 * S_(w.t * 14)) * k}Z', '#ff8a9a', 6)
def gallop(w, n, x, y=0, s=.8, f='happy', v=None, lick=True, flip=False):
    """a person running on hands and feet"""
    q = w.t * 9; j = pushup(w, n, x, y - 30 * abs(S_(q)), .92 + .08 * S_(q), f, s, flip=flip); return j
def hbar(w, x, y, k=1., v=1., name='ZIPPY', legs=False, c='#e8433f'):
    """a game health bar, ten pieces; legs = it is leaving"""
    b = w.b
    with b.at(x, y, 0, k):
        if legs: a = S_(w.t * 12); [b.l([(d * 60, 36), (d * 60 + 26 * a * d, 100 - 16 * max(0, a * d))], 12) for d in (-1, 1)]; b.r(230, 10, 110, 84, 12, '#a8703f'); b.arc(285, 10, 22, 180, 360, 9); b.l([(190, 20), (256, 16)], 11)
        b.r(-230, -34, 460, 68, 20, '#25242c'); [b.r(-212 + i * 43, -20, 36, 40, 6, c if i < round(v * 10) else '#4a3038', 0) for i in range(10)]; b.s('M-262 30C-330 -20 -310 -70 -262 -40C-214 -70 -194 -20 -262 30Z', '#ff5d6e')
        if legs: b.e(-24, -4, 15, 17, '#fff', 4); b.e(24, -4, 15, 17, '#fff', 4); b.e(-22, -2, 5, 7, INK, 0, 0); b.e(26, -2, 5, 7, INK, 0, 0)
        else: b.t(0, -64, name, 46, '#fff', 'lucky', 8, INK)
def bed(w, x, y=0, k=1., c='#6fa8e8', lump=False):
    b = w.b
    with b.at(x, y, 0, k): b.r(-420, -520, 60, 530, 16, '#a8703f'); b.r(-400, -170, 800, 90, 16, '#a8703f'); [b.r(q, -90, 44, 96, 8, '#7a4a2a') for q in (-380, 340)]; b.r(-380, -270, 770, 120, 44, '#fff'); b.r(-350, -340, 220, 100, 44, '#fff'); b.r(-130, -290, 530, 150, 40, c); lump and b.s('M-60 -270C0 -380 260 -380 330 -270Z', c)
def exc(w, i, x, y, k=1., rot=0, flip=False, t0=0): P(w, lambda b: special.minizip(b, w.t + t0, i, .24), x, y, k, rot, sx=-1 if flip else 1)
def mill4(w, x, y, k=1.5, run=1., face='smile', basket=False, wheels=False, flip=False, screen_=None, rot=0):
    """the treadmill that wanted to see the world"""
    b = w.b; t = w.t
    with b.at(x, y - 20 * k * abs(S_(t * 9)) * run, rot, -k if flip else k, k):
        if wheels: [props.wheel(b, X, -30, 34, rot=t * 400 * run) for X in (-180, 170)]
        else: [(b.l([(X, -60), (X + 40 * S_(t * 11 + i * 1.6) * run, -24)], 16), b.r(X - 30 + 40 * S_(t * 11 + i * 1.6) * run, -26, 74, 26, 12, '#fff', 6)) for i, X in enumerate((-190, -90, 60, 160))]
        b.s('M-250 -66L210 -66L230 -118L-250 -118Z', DK); b.s('M-236 -118L216 -118L206 -134L-226 -134Z', '#22232b'); b.tube([(190, -116), (236, -486)], 24, ST); b.tube([(228, -416), (110 + 14 * S_(t * 7) * (face == 'no'), -428)], 16, ST); b.s('M150 -560L330 -526L316 -420L140 -452Z', OR)
        if screen_: b.s('M168 -540L310 -512L300 -438L158 -464Z', '#b9f6ff', 4); screen_(b)
        else: b.s('M168 -540L310 -512L300 -438L158 -464Z', '#b9f6ff', 4); bl = (t * .8) % 2.3 < .1; [b.e(X, Y, 9, 2 if bl else 13, INK, 0, 0) for X, Y in ((210, -498), (262, -488))]; b.l({'smile': 'M206 -468Q232 -446 262 -458', 'sad': 'M208 -456Q234 -478 260 -446', 'no': 'M210 -464L260 -454'}[face], 7)
        if basket: P(w, 'ZG34:2', -170, -130, .8); b.e(150, -150, 30, 24, GD); b.r(120, -146, 60, 10, 4, GD, 4)
class frosted:
    """everything drawn inside becomes a soft shape behind frosted glass"""
    def __init__(s, b, c='#4f6f9a', bl=11, a=.85): s.b, s.c, s.bl, s.a = b, c, bl, a
    def __enter__(s): s.b.c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(s.bl, s.bl), ColorFilter=skia.ColorFilters.Blend(col(s.c, s.a), skia.BlendMode.kSrcIn)))
    def __exit__(s, *a): s.b.c.restore()
def curve(pts, u=1., n=14):
    """points along a smooth line through pts, only the first u of its length"""
    Q = [pts[0], *pts, pts[-1]]; o = []
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1:i + 3]
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * p1[q] + (p2[q] - p0[q]) * t + (2 * p0[q] - 5 * p1[q] + 4 * p2[q] - p3[q]) * t * t + (3 * p1[q] - p0[q] - 3 * p2[q] + p3[q]) * t ** 3) for q in (0, 1)))
    o.append(pts[-1]); L = [0.]; [L.append(L[-1] + math.dist(a, b_)) for a, b_ in zip(o, o[1:])]; T_ = L[-1] * cl(u); r = [o[0]]
    for a, b_, l0, l1 in zip(o, o[1:], L, L[1:]):
        if l1 <= T_: r.append(b_)
        else: q = (T_ - l0) / max(1e-6, l1 - l0); r.append((lerp(a[0], b_[0], q), lerp(a[1], b_[1], q))); break
    return r if len(r) > 2 and math.dist(r[-1], r[-2]) > 1e-3 else [*r[:-1], r[-1], (r[-1][0] + .5, r[-1][1] + .1)] if len(r) > 1 else [r[0], (r[0][0] + 1, r[0][1]), (r[0][0] + 2, r[0][1])]
def longarm(w, pts, u=1., hand='long', k=1., side=1):
    """Zippy's arm, as long as you like; returns where the hand is"""
    q = curve(pts, u); special.noodle(w.b, q[::3] + [q[-1]] if len(q) > 9 else q, (hand, 0), k, 24, side); return q[-1]
def cold(w, a=.20, c='#5f9fe8'): w.b.c.drawRect(skia.Rect.MakeLTRB(-4000, -5000, 4000, 3000), w.b.paint(c, a))
def stopw(w, x, y, k=1., on=True, glow_=0.): glow_ and w.b.glow(x, y - 120 * k, 260 * k, '#ff8a2e', glow_); P(w, 'ZG37:0', x, y, k)
def fam(w, x, y=0, k=.9, f=('wow', 'yell', 'happy', 'shock'), run=0., rot=0, sx=1):
    """Dad, Mom, Pip and Zippy on one pair of legs; f = their faces in that order"""
    P(w, lambda b: special.family(b, w.t, f, run), x, y, k, rot, sx=sx)
# ---- city blocks seen from above the street
def town(w, y, k=1.): b = w.b; [(b.r(x, y - h1(i) * 420 * k - 160, 190 * k, 1900, 0, ('#8aa8c8', '#7c98ba', '#9bb6d2')[i % 3], 6), [b.r(x + 30 * k + (j % 2) * 80 * k, y - h1(i) * 420 * k - 110 + (j // 2) * 90, 44 * k, 50, 4, '#ffe9a0', 0) for j in range(6)]) for i, x in enumerate(range(-1400, 1500, int(200 * k)))]
