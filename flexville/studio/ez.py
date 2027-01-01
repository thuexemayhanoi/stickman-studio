"""Staging shorthand, so an episode file reads like a shot list.
Times: '1.2' seconds, '@word' when that word is spoken ('@word#2' = second time), '@word+.3', 'e-.5' = before the end.
Numbers over time: '0 | @jump -300 .4 back | 1.9 0 .3 i' = start value, then (when, value, how long, ease).
States over time: 'idle; @wave cheer; 1.2 flex'."""
from gags import *
import special, extras, seo
S_, C_ = math.sin, math.cos; EASE.setdefault('l', lambda u: u)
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
rig.GYM.update({'lean': '0 lean B:dongoai ng12 ; .5 lean B:dongoai ng14 ; 1 lean B:dongoai ng12 ; lap', 'down': '0 squat B:cross ; .6 squat B:cross ha.01 ; 1.2 squat B:cross ; lap', 'toes': '0 tiptoe B:buong ; .5 tiptoe B:buong ngh2 ; 1 tiptoe B:buong ngh-2 ; lap', 'hang': '0 dung B:bamcao ; .7 dung B:bamcao ngh2 ; 1.4 dung B:bamcao ngh-2 ; lap', 'bow': '0 dung B:buong ; .35 dung R:chongnanh L:dongoai ng48 gat20 ; 1.1 dung R:chongnanh L:dongoai ng48 gat20 ; 1.5 dung B:buong'})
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
