"""3D skeleton for a 2D cartoon. Ported from thuexemayhanoi/hoathinh modules/wuxia (thu-vien/the.js, doc.js, hinh/dien.js,
hinh/nhan-vat/nhan-vat.js): same pose tables, same text motion library, re-proportioned for the big-headed stick cast.
Pose space is metres, facing +z, the character's left is +x. Output is joints in world units (x right, y up, z to camera)."""
import json, math, os, copy
from core import HERE, EASE, cl, lerp, ss, TAU
T = json.load(open(os.path.join(HERE, 'data/poses.json'))); LEGS, ARMS = T['legs'], T['arms']
RAD = math.pi / 180
# extra comedy poses on top of the wuxia tables (right hand; the left is mirrored)
def A(a, e=(-.45, -.25, -1), **o): return dict(a=list(a), e=list(e), **o)
ARMS.update(flex=A((-.44, .27, .05), (-1, -.5, 0), k='nam'), flexlow=A((.06, -.34, .22), (-1, .2, .1), k='nam'), shrug=A((-.34, -.02, .20), (-.3, -1, -.2), k='mo', o='ngua'),
    point=A((-.04, .04, .54), (-.5, -.9, 0), k='chi'), pointside=A((-.52, .06, .06), (0, -1, -.3), k='chi'), pointup=A((-.14, .50, .12), (-1, -.3, 0), k='chi'), pointin=A((.16, -.02, .26), (-1, -.3, 0), k='chi'),
    thumb=A((-.12, .02, .40), (-.6, -1, 0), k='like'), curlup=A((-.22, .05, .26), (-.5, -1, 0), k='nam'), curldown=A((-.08, -.42, .22), (-.5, -.2, -.8), k='nam'), press=A((-.20, .46, .06), (-1, -.2, 0), k='nam'),
    pinky=A((-.26, .24, .18), (-.8, -.9, 0), k='pinky'), face=A((.14, .24, .24), (-.8, -.9, 0), k='long'), mouth=A((.15, .14, .26), (-.8, -.9, 0), k='mo'), phone=A((.06, -.06, .34), (-.6, -1, 0), k='nam'),
    ear=A((-.02, .26, .04), (-1, -.4, 0), k='mo'), push=A((-.02, .02, .52), (-.6, -.9, 0), k='mo', o='chuong'), hangup=A((-.10, .52, .02), (-1, 0, 0), k='nam'), side=A((-.42, -.10, .10), (-.2, -1, -.4), k='mo'),
    vay=A((-.46, .36, .12), (-.6, -1, 0), k='xoe', o='truoc'), dangcao=A((-.60, .26, .08), (-.3, -1, -.2), k='xoe', o='truoc'), bamcao=A((-.34, .56, .06), (-1, -.3, 0), k='nam'), pray=A((.165, .06, .26), (-1, -.7, 0), k='mo'), cross=A((.24, -.12, .20), (-1, -.4, 0), k='long'), rub=A((.13, -.08, .28), (-1, -.5, 0), k='long'), tip=A((-.10, .34, .30), (-.8, -.7, 0), k='nam'))
LEGS.update(wide=dict(hp=[0, -.10, 0], fL=[.30, 0, 0, .5], fR=[-.30, 0, 0, -.5]), squat=dict(hp=[0, -.42, -.05], sr=[.25, 0, 0], fL=[.26, 0, .05, .6], fR=[-.26, 0, .05, -.6]), lunge=dict(hp=[0, -.22, .10], fL=[.12, 0, .48, .1], fR=[-.12, 0, -.46, -.2, .5]),
    tiptoe=dict(hp=[0, .09, .02], fL=[.07, .06, .02, .2, .7], fR=[-.07, .06, -.02, -.2, .7]), lean=dict(hp=[0, -.03, .02], hr=[.10, 0, 0], fL=[.10, 0, .08, .2], fR=[-.10, 0, -.10, -.3]))
_m = lambda v: [-v[0], *v[1:]]
def _latT(L): f = lambda v: [-v[0], v[1], v[2], -(v[3] if len(v) > 3 else 0), v[4] if len(v) > 4 else 0]; r = dict(L, fL=f(L['fR']), fR=f(L['fL']), hp=_m(L.get('hp', [0, 0, 0]))); [r.__setitem__(k, [L[k][0], -L[k][1], -L[k][2]]) for k in ('hr', 'sr') if k in L]; return r
STAND = dict(hp=[0, 0, 0], hr=[0, 0, 0], sr=[0, 0, 0], hd=[0, 0, 0], aL=[.09, -.5, .06], aR=[-.09, -.5, .06], eL=[.45, -.25, -1], eR=[-.45, -.25, -1], fL=[.1, 0, .02, .22, 0], fR=[-.1, 0, -.02, -.22, 0], kL='long', kR='long', oL='', oR='', vs=0, bay=0)
S6 = ('di', 'sang', 'cao', 'xoay', 'lon', 'nghieng')
def setarm(P, s, name):
    q = ARMS[name]; L = s == 'L'; P['a' + s] = _m(q['a']) if L else list(q['a']); e = q.get('e') or [-.45, -.25, -1]; P['e' + s] = _m(e) if L else list(e); P['k' + s] = q.get('k', 'long'); P['o' + s] = q.get('o', '')
def setleg(P, name):
    g = name.endswith('-'); L = LEGS[name[:-1] if g else name]; L = _latT(L) if g else L
    for k in ('hp', 'hr', 'sr'): P[k] = list(L.get(k) or [0, 0, 0])
    P['hd'] = [0, 0, 0]
    for k in ('fL', 'fR'): P[k] = list(L[k]) + [0] * (5 - len(L[k]))
    P['bay'] = L.get('bay', 0); return L
_num = [('tw', 'sr', 1, 1), ('hx', 'hr', 1, 1), ('gat', 'hd', 0, 1), ('qd', 'hd', 1, 1), ('nd', 'hd', 2, 1)]
def words(ws, prev=None):
    """one key pose from words: '.3 cung R:dam L:hong tw30 ng10 di.4 @nhanh !vung'"""
    r = dict(e='mem', ev=[], **{k: (prev[k] if prev else 0) for k in S6}); P = copy.deepcopy(prev['P']) if prev else dict(copy.deepcopy(STAND)); r['t'] = float(ws[0]); leg = None; hc = hn = False
    for x in ws[1:]:
        c = x[0]
        if x.startswith('cao'): hc = True
        if x.startswith('nl'): hn = True
        if c == '@': r['e'] = x[1:]
        elif c == '!': r['ev'].append(x[1:])
        elif x[:2] in ('R:', 'L:', 'B:'): [setarm(P, s, x[2:]) for s in ('RL' if c == 'B' else c)]
        else:
            n = x.lstrip('abcdefghijklmnopqrstuvwxyz'); k = x[:len(x) - len(n)]
            try: v = float(n) if n and n != '-' else None
            except ValueError: v = None
            if v is None or x in LEGS: 
                leg = setleg(P, x)
            elif k == 'ngh': P['sr'][2] += v * RAD * .7; P['hr'][2] += v * RAD * .3
            elif k == 'ng': P['sr'][0] += v * RAD * .65; P['hr'][0] += v * RAD * .35
            elif k == 'ha': P['hp'][1] -= v
            elif k == 'vs': P['vs'] = v
            elif k in ('di', 'sang', 'cao'): r[k] = v
            elif k in ('xoay', 'lon'): r[k] = v * RAD
            elif k == 'nl': r['nghieng'] = v * RAD
            else:
                for q, key, i, m in _num:
                    if k == q: P[key][i] = (P[key][i] if q in ('tw', 'hx') else 0) + v * RAD * m; break
                else: raise ValueError('unknown pose word ' + x)
    if leg is not None and not leg.get('bay'):
        if not hc: r['cao'] = 0
        if not hn: r['nghieng'] = 0
    r['P'] = P; return r
def motion(src, name=''):
    """'0 dung B:buong ; .4 thu R:dam @nhanh ; lap' -> keys"""
    K, loop = [], False
    for q in src.split(';'):
        q = q.strip()
        if not q or q == 'hai': continue
        if q == 'lap': loop = True; continue
        K.append(words(q.split(), K[-1] if K else None))
    return dict(k=K, loop=loop, dur=K[-1]['t'], name=name)
LIB = {}
for f in ('sinh-hoat', 'khinh-cong', 'giao-dau', 'binh-khi'):
    for ln in open(os.path.join(HERE, 'data', f + '.txt'), encoding='utf8'):
        c = [q.strip() for q in ln.split('|')]
        if len(c) > 4 and not ln.startswith('#'): LIB[c[0]] = (c[1], c[2], '|'.join(c[4:]))
_cache = {}
def get(m):
    if m not in _cache: _cache[m] = motion(LIB[m][2], LIB[m][0]) if m in LIB else motion(GYM[m], m) if m in GYM else motion(m)
    return _cache[m]
# gym and comedy motions written for Flexville in the same language
GYM = {
    'jolt': '0 dung B:buong ; .11 tiptoe B:dongoai cao.2 ng-14 @ra ; .26 wide B:dongoai ng-10 @vao ; .6 wide B:dongoai ng-6', 'sucked': '0 bayco B:bamcao ; .2 bayco B:dangcao ; .4 bayco B:bamcao ; lap',
    'idle': '0 dung B:buong ; 1.1 dung B:buong ngh1 qd3 ha.012 ; 2.2 dung B:buong ; lap', 'flex': '0 dung B:flex ; .45 wide B:flex ha.03 ng-4 ; .9 dung B:flex ; lap', 'flexL': '0 wide L:flex R:chongnanh tw10 ; .5 wide L:flex R:chongnanh tw14 ha.03 ; 1 wide L:flex R:chongnanh tw10 ; lap',
    'flexR': '0 wide R:flex L:chongnanh tw-10 ; .5 wide R:flex L:chongnanh tw-14 ha.03 ; 1 wide R:flex L:chongnanh tw-10 ; lap', 'mostmuscular': '0 wide B:flexlow ng10 ha.05 ; .4 wide B:flexlow ng14 ha.08 ; .8 wide B:flexlow ng10 ha.05 ; lap',
    'curl': '0 dung R:curldown L:chongnanh ; .55 dung R:curlup L:chongnanh ng-4 @ra ; .75 dung R:curlup L:chongnanh ng-5 ; 1.3 dung R:curldown L:chongnanh ; lap', 'curlL': '0 dung L:curldown R:chongnanh ; .55 dung L:curlup R:chongnanh ng-4 @ra ; .75 dung L:curlup R:chongnanh ng-5 ; 1.3 dung L:curldown R:chongnanh ; lap',
    'pinkylift': '0 dung R:curldown L:chongnanh ; .8 wide R:pinky L:chongnanh nd4 ; 1.1 wide R:pinky L:chongnanh nd-4 ha.02 ; 1.4 wide R:pinky L:chongnanh nd4 ; lap', 'press': '0 dung B:curlup ; .6 wide B:press ng-3 @ra ; .9 wide B:press ; 1.5 dung B:curlup ; lap',
    'squat': '0 wide B:cross ; .5 squat B:cross ; .7 squat B:cross ; 1.2 wide B:cross ; lap', 'sneezefake': '0 dung B:buong ; .35 dung R:face L:buong ng-16 gat-14 @mem ; .62 dung R:face L:buong ng-20 gat-20 ; .74 lunge R:mouth L:dansau ng34 gat24 !hit @nhanh ; 1.2 lunge R:mouth L:dansau ng26 gat16 ; 1.7 dung B:buong',
    'scratchnose': '0 dung R:face L:buong gat4 ; .16 dung R:face L:buong gat6 nd4 ; .32 dung R:face L:buong gat4 nd-3 ; lap', 'wave': '0 dung R:vay L:buong nd4 ; .22 dung R:dangcao L:buong nd-3 ; .44 dung R:vay L:buong nd4 ; lap', 'shrug': '0 dung B:buong ; .3 dung B:shrug vs2 nd8 @nhanh ; 1 dung B:shrug vs2 nd10 ; 1.4 dung B:buong',
    'point': '0 dung B:buong ; .22 lean R:point L:buong tw12 @nhanh ; 9 lean R:point L:buong tw12', 'pointside': '0 dung R:pointside L:chongnanh tw-8 ; 9 dung R:pointside L:chongnanh tw-8', 'aha': '0 dung B:buong ; .2 tiptoe R:pointup L:chongnanh @nhanh ; 9 dung R:pointup L:chongnanh', 'hips': '0 dung B:chongnanh ; 1.2 dung B:chongnanh ngh-2 ha.01 ; 2.4 dung B:chongnanh ; lap',
    'arms': '0 dung B:cross ; 1.4 dung B:cross ngh1.5 ; 2.8 dung B:cross ; lap', 'plot': '0 lean B:rub gat6 ; .22 lean R:rub L:pray gat8 ; .44 lean L:rub R:pray gat6 ; lap', 'squeegee': '0 dung R:tip L:chongnanh tw16 ; .6 dung R:chicao L:chongnanh tw-10 ; .7 dung R:choxem L:chongnanh tw-10 ha.04 ; 1.3 dung R:choxem L:chongnanh tw18 ha.04 ; 1.5 dung R:tip L:chongnanh tw16 ; lap',
    'hold': '0 dung R:phone L:buong ; 1.2 dung R:phone L:buong ngh1 ; 2.4 dung R:phone L:buong ; lap', 'holdup': '0 dung B:press ; 1 dung B:press ngh1 ; 2 dung B:press ; lap', 'drop': '0 lean R:phone L:buong ; .5 squat R:thaduoi L:chongnanh ng20 ; .8 squat R:thaduoi L:chongnanh ng20 ; 1.3 dung B:buong', 'cheer': '0 dung B:bamcao ; .2 tiptoe B:press cao.14 @ra ; .4 dung B:bamcao ; lap',
    'scared': '0 luisau B:dongoai ngh1 ; .07 luisau B:dongoai ngh-1 ; .14 luisau B:dongoai ngh1 ; lap', 'sit': '0 ngoighe B:dogoi ; 1.4 ngoighe B:dogoi ngh1 ; 2.8 ngoighe B:dogoi ; lap', 'sitpop': '0 ngoighe L:ombung R:khoanh ; .4 ngoighe L:ombung R:mouth ; .7 ngoighe L:ombung R:mouth ; 1.1 ngoighe L:ombung R:khoanh ; lap', 'write': '0 dung R:viet L:an gat14 ; .12 dung R:rot L:an gat14 ; .24 dung R:viet L:an gat14 ; lap',
}
# ---- posing in time ----
_L = [k for k in STAND if isinstance(STAND[k], list)]
def mixP(a, b, t):
    if t <= 0: return dict(a)
    if t >= 1: return dict(b)
    r = {k: [x + (y - x) * t for x, y in zip(a[k], b[k])] for k in _L}; r['vs'] = lerp(a['vs'], b['vs'], t); r['bay'] = a['bay'] if t < .5 else b['bay']
    q = a if t < .5 else b
    for k in ('kL', 'kR', 'oL', 'oR'): r[k] = q[k]
    return r
def mirror(P):
    r = dict(P)
    for a, b in (('aL', 'aR'), ('eL', 'eR')): r[a], r[b] = _m(P[b]), _m(P[a])
    f = lambda v: [-v[0], v[1], v[2], -v[3], v[4]]; r['fL'], r['fR'] = f(P['fR']), f(P['fL']); r['kL'], r['kR'], r['oL'], r['oR'] = P['kR'], P['kL'], P['oR'], P['oL']; r['hp'] = _m(P['hp'])
    for k in ('hr', 'sr', 'hd'): r[k] = [P[k][0], -P[k][1], -P[k][2]]
    return r
def sample(m, t, lat=False):
    K = m['k']; n = 0; D = m['dur']
    if m['loop'] and D > 0 and t > D: n = math.floor(t / D); t -= n * D
    t = cl(t, 0, D); i = 0
    while i < len(K) - 1 and K[i + 1]['t'] <= t: i += 1
    a, b = K[i], K[min(i + 1, len(K) - 1)]; u0 = 0 if a is b else cl((t - a['t']) / (b['t'] - a['t'])); u = 0 if a is b else EASE[b['e']](u0); A, B = a['P'], b['P']; P = mixP(A, B, cl(u))
    if u and (u > 1): pass
    r = {k: lerp(a[k], b[k], u) for k in S6}
    for k, h in (('aL', 1), ('aR', -1)):  # hand passes round the hip, never through the body
        if (A[k][2] - .02) * (B[k][2] - .02) < 0: P[k] = list(P[k]); P[k][0] += h * math.sin(math.pi * cl(u)) * min(.34, .12 + abs(A[k][2] - B[k][2]) * .45)
    if n: z = K[-1]; r['di'] += n * z['di']; r['sang'] += n * z['sang']; r['xoay'] += n * z['xoay']
    if not A['bay'] and not B['bay']:  # a foot that moves is lifted
        for k in ('fL', 'fR'):
            dd = math.hypot(B[k][0] - A[k][0] + b['sang'] - a['sang'], B[k][2] - A[k][2] + b['di'] - a['di']) + abs(B[k][3] - A[k][3]) * .08
            if dd > .05: P[k] = list(P[k]); P[k][1] += math.sin(math.pi * u0) * min(.13, dd * .3)
    if lat: P = mirror(P); r['sang'] *= -1; r['xoay'] *= -1; r['nghieng'] *= -1
    r['P'] = P; return r
def gait(u, dai=.62, nhac=.10, ha=.02, tay=.30, nhun=.025, ng=.03, run=False):
    P = copy.deepcopy(STAND); st = .38 if run else .58
    def f(p):
        p -= math.floor(p)
        if p < st: q = p / st; return 0, (.5 - q) * dai, ((q - .7) * 1.2 if q > .7 else 0) if run else (q - .75) * 1.8 if q > .75 else -.35 * (1 - q / .15) if q < .15 else 0
        q = (p - st) / (1 - st); e = q * q * (3 - 2 * q); return math.sin(math.pi * q) * nhac * (2.4 if run else 1), (e - .5) * dai, lerp(.9 if run else .5, -.35, e)
    L, R = f(u), f(u + .5); s, c = math.sin(u * TAU), math.cos(u * TAU); w = 1.6 if run else 1
    P['fL'] = [.075, L[0], L[1], .06, L[2]]; P['fR'] = [-.075, R[0], R[1], -.06, R[2]]; P['hp'] = [.018 * math.sin(u * TAU - .4), -ha - nhun * math.cos(u * TAU * 2), ng * .6]; P['hr'] = [ng, .10 * c * w, .03 * s]; P['sr'] = [ng, -.16 * c * w, -.03 * s]
    k = 1 if run else .4; y = -.49 + (.16 if run else .02 + .03 * abs(c)); P['aL'] = [.10 - .02 * k, y, .06 - c * tay]; P['aR'] = [-.10 + .02 * k, y, .06 + c * tay]
    if run: P['kL'] = P['kR'] = 'nam'
    return P
GAIT = dict(walk=dict(stride=1.24), slow=dict(stride=.92, dai=.46, tay=.14, nhac=.07), sneak=dict(stride=.8, dai=.5, tay=.06, nhac=.22, ha=.14, ng=.16), strut=dict(stride=1.2, tay=.42, nhac=.16, nhun=.05, ng=-.10), run=dict(stride=2.3, dai=1.15, nhac=.16, tay=.30, nhun=.055, ha=.08, ng=.24, run=True))
# ---- bones ----
def rot(rx, ry, rz):  # Ry*Rx*Rz
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    return (cy * cz + sy * sx * sz, -cy * sz + sy * sx * cz, sy * cx, cx * sz, cx * cz, -sx, -sy * cz + cy * sx * sz, sy * sz + cy * sx * cz, cy * cx)
def mm(a, b): return tuple(a[i * 3] * b[j] + a[i * 3 + 1] * b[3 + j] + a[i * 3 + 2] * b[6 + j] for i in range(3) for j in range(3))
def mv(m, v): x, y, z = v; return (m[0] * x + m[1] * y + m[2] * z, m[3] * x + m[4] * y + m[5] * z, m[6] * x + m[7] * y + m[8] * z)
def add(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def ik(A, T, l1, l2, pole):
    d = (T[0] - A[0], T[1] - A[1], T[2] - A[2]); L = math.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2) or 1e-6; d = (d[0] / L, d[1] / L, d[2] / L); L = cl(L, abs(l1 - l2) + 4, (l1 + l2) * .9985)
    C = (A[0] + d[0] * L, A[1] + d[1] * L, A[2] + d[2] * L); a = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = math.sqrt(max(0, l1 * l1 - a * a)); q = pole[0] * d[0] + pole[1] * d[1] + pole[2] * d[2]
    n = (pole[0] - d[0] * q, pole[1] - d[1] * q, pole[2] - d[2] * q); m = math.sqrt(n[0] ** 2 + n[1] ** 2 + n[2] ** 2); n = (0, 0, 1) if m < 1e-3 else (n[0] / m, n[1] / m, n[2] / m)
    return (A[0] + d[0] * a + n[0] * h, A[1] + d[1] * a + n[1] * h, A[2] + d[2] * a + n[2] * h), C
ZIP = dict(leg=(198, 196), ank=66, spine=236, arm=(172, 158), sw=16, hw=34, head=150, neck=0, ax=.56)
def bones(P, B=ZIP, yaw=0., lift=0., lr=(0, 0)):
    """joints relative to the feet point, world units at scale 1"""
    sl = sum(B['leg']) / .858; sp = B['spine'] / .483; sa = sum(B['arm']) / .547; base = B['ank'] - .085 * sl
    R = rot(0, yaw, 0); hp, hr, sr, hd = P['hp'], P['hr'], P['sr'], P['hd']
    O = (0, lift, 0)
    if lr[0] or lr[1]:  # somersault round the hips
        R = mm(R, rot(lr[0], 0, lr[1])); c = (0, .935 * sl + base, 0); q = mv(R, c); O = (-q[0], lift + c[1] - q[1], -q[2])
    w = lambda M, v, o: add(mv(M, v), o)
    hip = w(R, (hp[0] * sl, (.935 + hp[1]) * sl + base, hp[2] * sl), O); Qh = mm(R, rot(*hr)); Qc = mm(Qh, rot(*sr)); Qm = mm(Qh, rot(sr[0] / 2, sr[1] / 2, sr[2] / 2))
    chest = w(Qm, (0, .215 * sp, 0), hip); neck = w(Qc, (0, .268 * sp, 0), chest); tx = hr[1] + sr[1]; un = cl(tx, -1.1, 1.1) * ss(2.3, 1.3, abs(tx)); Qa = mm(Qc, rot(0, -un * .82, 0))
    Qd = mm(mm(Qc, rot(0, -un * .9, 0)), rot(hd[0] - cl(hr[0] + sr[0], -.7, .9) * .6, hd[1], hd[2] - (hr[2] + sr[2]) * .5)); head = w(Qd, (0, B['neck'] + B['head'] * .97, 4), neck)
    J = dict(hip=hip, chest=chest, neck=neck, head=head, Qd=Qd, Qc=Qc, Qh=Qh, R=R)
    for s, d in (('L', 1), ('R', -1)):
        a, e = P['a' + s], P['e' + s]; up = (max(0, a[1] + .1) * .1 + P['vs'] * .03) * sa; S = w(Qc, (d * B['sw'], -14 + up * .5, 0), neck); cx = d * .172 + a[0]
        Tg = w(Qa, (cx * sa * B['ax'] + d * (B['sw'] - 16) * .8, (.238 + a[1] - .268) * sa + up - 8, a[2] * sa), neck)
        v = (Tg[0] - head[0], Tg[1] - head[1], Tg[2] - head[2]); n = math.sqrt(v[0] ** 2 + v[1] ** 2 + v[2] ** 2) or 1; m = B['head'] + 26
        if n < m: Tg = add(head, tuple(q * m / n for q in v))  # hands stay out of the big head
        J['sh' + s] = S; J['el' + s], J['ha' + s] = ik(S, Tg, *B['arm'], mv(Qa, e))
        f = P['f' + s]; g = w(Qh, (d * B['hw'], -8, 0), hip); foot = w(R, (f[0] * sl + d * (B['hw'] - 34), f[1] * sl, f[2] * sl), O); pit = f[4]
        an = (foot[0], foot[1] + B['ank'], foot[2]) if not (lr[0] or lr[1]) else w(R, (0, B['ank'], 0), foot); J['hj' + s] = g; pole = mv(R, (math.sin(f[3] * .8) + d * .2, .05, 1)); J['kn' + s], an2 = ik(g, an, *B['leg'], pole); J['an' + s] = an2; J['fy' + s] = f[3] + yaw; J['fp' + s] = pit
    return J
