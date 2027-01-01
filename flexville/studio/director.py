"""Shots, clock, camera, captions, mix, render. An episode is a list of Shot(say, draw, ...); the recorded voice sets every length."""
import sys, os, re, json, math, subprocess, hashlib, multiprocessing as mp, time
import numpy as np
from core import *
import rig, cast, props, beasts, sets, vfx, sound
FPS = 30; FLOOR = 1392; VOICE, SPEED = 'am_puck', 1.0
WORK = os.environ.get('FLEX_WORK', os.path.join(HERE, '..', '..', 'out', 'flexville'))
class Shot:
    """say: narration; <..> wraps words Zippy performs in another pitch: '<d:Best lift wins>' d deep, h high, r robot, w whisper
    pre/post: silent action before and after; min: shortest length; fx: [(time | 'word' | ('word', offset), cue name or array, gain)]"""
    def __init__(s, say, draw, pre=.08, post=.22, min=0., fx=(), cap=True, speed=1.): s.say, s.draw, s.pre, s.post, s.min, s.fx, s.cap, s.speed = say, draw, pre, post, min, list(fx), cap, speed
# ---------------------------------------------------------------- voice
_K = None
def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro; d = os.path.expanduser('~/.cache/kokoro'); _K = Kokoro(f'{d}/kokoro-v1.0.onnx', f'{d}/voices-v1.0.bin')
    return _K
PITCH = dict(d=.80, h=1.26, r=1.0, w=1.0, g=1.14)
def speak(txt, mode='', speed=1.):
    """one clean clip, trimmed; cached by text"""
    p = PITCH.get(mode, 1.); key = hashlib.md5(f'{VOICE}{SPEED}{speed}{mode}{txt}'.encode()).hexdigest()[:16]; f = os.path.join(WORK, 'voice', key + '.wav')
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f), exist_ok=True); t = re.sub(r'[“”"]', '', txt).replace('’', "'"); x, sr = kokoro().create(t, voice=VOICE, speed=SPEED * speed / p, lang='en-us'); x = np.asarray(x, float)
        if p != 1: n = int(len(x) / p); x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
        x = np.interp(np.arange(int(len(x) * sound.SR / sr)) * sr / sound.SR, np.arange(len(x)), x)
        if mode == 'r': x = x * (.55 + .45 * np.sign(np.sin(2 * np.pi * 58 * np.arange(len(x)) / sound.SR)))
        e = np.abs(x) > .012 * np.abs(x).max(); i, j = np.argmax(e), len(x) - np.argmax(e[::-1]); x = x[max(0, i - 600):min(len(x), j + 1500)]; x = sound.hp(x, 75); r = np.sqrt(np.mean(x[np.abs(x) > .02 * np.abs(x).max()] ** 2)); sound.save(f + '.tmp', sound.fade(np.clip(x / r * .11, -.95, .95), .004, .02)); os.replace(f + '.tmp', f)
    return sound.load(f)
def parts(say):
    """-> [(text, mode)] sentence by sentence"""
    out = []
    for m in re.finditer(r'<(\w):([^>]*)>|([^<]+)', say):
        md, t = (m[1], m[2]) if m[1] else ('', m[3]); out += [(q.strip(), md) for q in re.findall(r'[^.!?]+[.!?]+["”]?|[^.!?]+$', t) if q.strip()]
    return out
def syl(w): return max(1, len(re.findall(r'[aeiouy]+', re.sub(r'e$', '', w.lower())))) + .35 * (len(w) > 6) + (.9 if re.search(r'[,;:]$', w) else 0)
class Clip:
    """timing of one shot: words, mouth, length"""
    def __init__(s, sh):
        t = sh.pre; s.words = []; s.audio = []; G = .17
        for q, md in (parts(sh.say) if sh.say else []):
            x = speak(q, md, sh.speed); d = len(x) / sound.SR; W = q.split(); w = [syl(z) for z in W]; S_ = sum(w); u = t + .02
            for z, k in zip(W, w): e = k / S_ * (d - .07); s.words.append((z, u, u + e, md)); u += e
            s.audio.append((t, x)); t += d + G
        s.end = t - (G if s.audio else 0); s.dur = max(sh.min, s.end + sh.post); s.dur = math.ceil(s.dur * FPS) / FPS; n = int(s.dur * 60) + 2; m = np.zeros(n)
        for t0, x in s.audio:
            h = sound.SR // 60; k = len(x) // h; r = np.sqrt((x[:k * h].reshape(k, h) ** 2).mean(1)); i = int(t0 * 60); r = r[:n - i]; m[i:i + len(r)] = np.maximum(m[i:i + len(r)], r)
        s.mouth = np.clip(np.convolve(m, [.25, .5, .25], 'same') / .17, 0, 1)
    def at(s, w, d=None):
        """start time of a word (case and punctuation ignored; 'wave#2' = second one)"""
        w, _, k = w.partition('#'); k = int(k or 1); z = [q for q in s.words if re.sub(r"[^a-z0-9']", '', q[0].lower()).startswith(w.lower())]
        if len(z) < k:
            if d is None: raise KeyError(f'word {w!r} not in {[q[0] for q in s.words]}')
            return d
        return z[k - 1][1]
class Ctx:
    """what a shot's draw(w) gets: clock, camera, actors, props"""
    def __init__(w, b, ep, loc, clip, t, seed): w.b, w.ep, w.loc, w.clip, w.t, w.d, w.seed = b, ep, loc, clip, t, clip.dur, seed; w.talkv = float(clip.mouth[min(len(clip.mouth) - 1, int(t * 60))]); w.j = {}; w.z = 1; w.cx = w.cy = 0
    def at(w, word, d=None): return w.clip.at(word, d)
    def since(w, word, off=0.): return w.t - w.at(word) - off
    def cam(w, x=0, z=.95, fy=FLOOR, y=None, shake=0, roll=0, bg=True, blur=0, ep=None, loc=None, tint=None):
        """x world centre, z zoom; fy = screen row of the floor, or y = world row kept at mid-frame"""
        c = w.b.c; c.resetMatrix(); sx, sy = (shake * math.sin(w.t * 71), shake * math.cos(w.t * 57)) if shake else (0, 0); w.z, w.cx = z, x; w.fy = fy if y is None else 900 - y * z; c.translate(540 + sx, w.fy + sy); roll and c.rotate(roll); c.scale(z, z); c.translate(-x, 0)
        if bg:
            im = sets.backdrop(ep or w.ep, loc or w.loc); P = skia.Paint()
            if blur: P.setImageFilter(skia.ImageFilters.Blur(blur, blur, skia.TileMode.kClamp))
            c.drawImageRect(im, skia.Rect.MakeXYWH(0, 0, sets.BW, sets.BH), skia.Rect.MakeXYWH(sets.X0, sets.Y0, sets.BW, sets.BH), skia.SamplingOptions(skia.FilterMode.kLinear), P)
            if tint: c.drawRect(skia.Rect.MakeLTRB(-4000, -4000, 4000, 3000), w.b.paint(tint[0], tint[1]))
    def flat(w, c1='#5fc8e8', c2=None, rays=True, x=540, y=900):
        """a comic colour card instead of a set"""
        c = w.b.c; c.resetMatrix(); S = skia.GradientShader.MakeRadial(skia.Point(x, y), 1400, [col(sh(c1, .35)), col(c2 or sh(c1, -.25))]); c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=S)); rays and vfx.ray(w.b, x, y, w.t, a=.16); w.z, w.cx, w.fy = 1, 0, 0
    def screen(w): w.b.c.resetMatrix()
    def actor(w, name, x=0, y=0, m='idle', f=None, yaw=0, s=1., talk=False, look=None, lat=False, flip=False, t=None, shadow=True, over=None, gait=None, v=None, hold=None, tilt=0, sx=1., P=None, wind=0., alpha=1.):
        """m: motion name or [(t0, motion), ...] cross-faded; gait: 'walk'.. with v = distance travelled so far (world units); f: face or [(t0, face), ...]; yaw degrees (+ = screen right)"""
        t = w.t if t is None else t; seed = sum(map(ord, str(name))) * .37
        def one(q, tt):
            if q in rig.GAIT: g = dict(rig.GAIT[q]); st = g.pop('stride'); u = (v if v is not None else tt * 560 * (2.6 if q == 'run' else 1.1)) / (st * 455); return dict(P=rig.gait(u, **g), di=0, sang=0, cao=0, xoay=0, lon=0, nghieng=0)
            return rig.sample(rig.get(q), tt, lat)
        L = m if isinstance(m, list) else [(0, m)]; i = max([k for k, q in enumerate(L) if q[0] <= t] or [0]); r = one(L[i][1], t - L[i][0] + (seed % 1 if L[i][1] == 'idle' else 0)); mo = L[i][2] if len(L[i]) > 2 else .16
        if i and t - L[i][0] < mo: q = one(L[i - 1][1], t - L[i - 1][0]); u = EASE['mem']((t - L[i][0]) / mo); r = dict(P=rig.mixP(q['P'], r['P'], u), **{k: lerp(q[k] if k not in ('di', 'sang') else 0, r[k], u) for k in rig.S6})
        if P: r['P'] = P(r['P']) or r['P']
        F = f if isinstance(f, list) else [(0, f or cast.CAST.get(name, {}).get('face', 'calm'))]; k = max([q for q, z in enumerate(F) if z[0] <= t] or [0]); fa = cast.getface(F[k][1])
        if k and t - F[k][0] < .1: fa = cast.mixface(cast.getface(F[k - 1][1]), fa, (t - F[k][0]) / .1)
        if look: r['P'] = dict(r['P'], hd=[r['P']['hd'][0] - math.radians(look[1]), r['P']['hd'][1] + math.radians(look[0]), r['P']['hd'][2]])
        tk = w.talkv if talk is True else float(talk or 0); bl = 1. if (w.t * .83 + seed) % 3.4 < .11 and fa['es'] < 1.2 else 0.; ya = math.radians(yaw) + r['xoay']; X = x + math.sin(math.radians(yaw)) * r['di'] * 455 + math.cos(math.radians(yaw)) * r['sang'] * 455
        with w.b.at(X, y + math.cos(math.radians(yaw)) * r['di'] * 455 * .12, tilt, s * sx * (-1 if flip else 1), s):
            if alpha < 1: w.b.c.saveLayerAlpha(None, int(alpha * 255))
            J = cast.draw(w.b, name, r['P'], ya, r['cao'] * 455, (r['lon'], r['nghieng']), fa, tk, bl, w.t + seed, wind, shadow, over=over)
            if alpha < 1: w.b.c.restore()
        fl = -1 if flip else 1; w.j[name] = {k: (X + q[0] * s * sx * fl, y + q[1] * s) for k, q in J.items() if isinstance(q, tuple)}; w.j[name].update(angL=J['angL'] * fl, angR=J['angR'] * fl, r=J['r'] * s, yaw=J['yaw']); return w.j[name]
    def grip(w, name, s, fn, k=1., rot=0., dy=-26, follow=1.):
        """draw fn at the actor's hand"""
        j = w.j[name]; x, y = j['ha' + s]; a = j['ang' + s] * follow
        with w.b.at(x, y, a): 
            with w.b.at(0, dy * k ** .3, rot - a * (1 - follow), k): fn(w.b)
    def prop(w, e, i, x=0, y=0, k=1., rot=0, t=None):
        with w.b.at(x, y, rot, k): props.PR[e][i][1](w.b, w.t if t is None else t)
    def shade(w, x, y=0, rx=150, ry=22, a=.3): w.b.soft(x, y, rx, ry, '#0a1030', a, 10)
    def fx(w, code, t, A, B=None, k=1., dur=None): vfx.fx(w.b, code, t, A, B, k, dur)
    def title(w, txt, t0=0., d=2.2, y=300, size=118, c='#fff'):
        u = w.t - t0
        if 0 <= u <= d: 
            w.screen(); k = EASE['back'](cl(u * 5)) * (1 - ss(d - .15, d, u)); 
            with w.b.at(540, y, -3, max(.01, k)): w.b.t(0, 0, txt, size, c, 'lucky', 15, INK, fit=960)
# ---------------------------------------------------------------- captions
def caption(b, clip, t, y=1512):
    """three or four words at a time; the spoken word is orange"""
    W_ = clip.words
    if not W_: return
    G, g = [], []
    for q in W_:
        g.append(q)
        if len(g) >= 4 or re.search(r'[.!?,:]["”]?$', q[0]) or sum(len(z[0]) for z in g) > 17: G.append(g); g = []
    g and G.append(g); cur = None
    for i, g in enumerate(G):
        a, z = g[0][1] - .05, (G[i + 1][0][1] - .05 if i + 1 < len(G) and G[i + 1][0][1] - g[-1][2] < .5 else g[-1][2] + .22)
        if a <= t < z: cur = (g, a)
    if not cur: return
    g, a = cur; words = [re.sub(r'[“”"]', '', q[0]).upper() for q in g]; sz = 88; sp = sz * .30
    while sum(textw(x, sz, 'lucky') for x in words) + sp * (len(words) - 1) > 960: sz -= 4; sp = sz * .30
    tot = sum(textw(x, sz, 'lucky') for x in words) + sp * (len(words) - 1); k = lerp(.82, 1, EASE['back'](cl((t - a) * 9))); b.c.resetMatrix(); q = g[0][3]
    with b.at(540, y, 0, k):
        x = -tot / 2
        for (w0, s0, e0, md), tx in zip(g, words): ww = textw(tx, sz, 'lucky'); on = s0 - .03 <= t < e0 + .03; b.t(x + ww / 2, -5 if on else 0, tx, sz, ('#ffb01f' if on else '#fff') if not md else ('#7fe9ff' if on else '#dff8ff'), 'lucky', 12, INK); x += ww + sp
_vig = None
def vignette(c):
    global _vig
    if _vig is None: S = skia.Surface(W // 4, H // 4); q = S.getCanvas(); g = skia.GradientShader.MakeRadial(skia.Point(W / 8, H / 8.4), H / 7.4, [col('#000', 0), col('#0a0a24', .0), col('#0a0a24', .24)], [0, .62, 1]); q.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=g)); _vig = S.makeImageSnapshot()
    c.resetMatrix(); c.drawImageRect(_vig, skia.Rect.MakeWH(W, H), skia.SamplingOptions(skia.FilterMode.kLinear))
# ---------------------------------------------------------------- episode
class Episode:
    def __init__(s, id, shots, moods=None, seed=None, info=None):
        s.id, s.shots = id, shots; s.info = info or json.load(open(os.path.join(HERE, 'data/episodes.json')))[id]; s.loc = s.info['set']; s.seed = seed or int(id[2:]); s.clips = [Clip(q) for q in shots]; s.t0 = [0.]; [s.t0.append(s.t0[-1] + c.dur) for c in s.clips]; s.dur = s.t0[-1]; s.moods = moods
    def frame(s, c, t):
        i = max(0, min(len(s.shots) - 1, int(np.searchsorted(s.t0, t + 1e-6, 'right')) - 1)); b = Brush(c); w = Ctx(b, s.id, s.loc, s.clips[i], t - s.t0[i], s.seed + i); c.save(); s.shots[i].draw(w); c.restore(); c.save(); vignette(c); s.shots[i].cap and caption(b, s.clips[i], t - s.t0[i]); c.restore(); c.resetMatrix(); return i
    def still(s, t): S = skia.Surface(W, H); S.getCanvas().clear(col('#000')); s.frame(S.getCanvas(), t); return S.makeImageSnapshot()
    def sheet(s, path, times=None, cols=6, k=.28):
        ts = times or [s.t0[i] + c.dur * q for i, c in enumerate(s.clips) for q in ((.25, .8) if c.dur > 2.2 else (.55,))]; w, h = int(W * k), int(H * k); S = skia.Surface(cols * w, -(-len(ts) // cols) * h); c = S.getCanvas(); b = Brush(c)
        for n, t in enumerate(ts): c.drawImageRect(s.still(t), skia.Rect.MakeXYWH(n % cols * w, n // cols * h, w - 4, h - 4), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); b.t(n % cols * w + 40, n // cols * h + 20, f'{t:.1f}', 24, '#fff', 'fredoka', 5, INK)
        S.makeImageSnapshot().save(path, skia.kJPEG, 88)
    def mix(s, path):
        n = int(s.dur * sound.SR) + 1; V = np.zeros(n); E = np.zeros(n)
        for t0, sh_, cl_ in zip(s.t0, s.shots, s.clips):
            for t, x in cl_.audio: sound.put(V, x, t0 + t)
            for q in sh_.fx:
                t, cue, g = (*q, 1.)[:3]; t = cl_.at(t) if isinstance(t, str) else cl_.at(t[0]) + t[1] if isinstance(t, tuple) else t if t >= 0 else cl_.dur + t; x = sound.cue(cue) if isinstance(cue, str) else cue
                if x is None: raise ValueError('no sound for ' + str(cue))
                sound.put(E, x, max(0, t0 + t), .34 * g)
        M = sound.music(s.dur, s.seed, s.moods(s) if s.moods else ((0, 'main'),))[:n]; M = np.pad(M, (0, n - len(M))); e = np.abs(V); h = 480; e = np.repeat(e[:len(e) // h * h].reshape(-1, h).max(1), h); e = np.pad(e, (0, n - len(e))); g = np.convolve((e > .02).astype(float), np.ones(9600) / 9600, 'same'); M *= .37 * (1 - .52 * np.clip(g * 1.6, 0, 1)); mix = V * 1.0 + E * (1 - .25 * np.clip(g, 0, 1)) + M; s.stems = dict(voice=V, fx=E, music=M); sound.save(path + '.raw.wav', mix / max(1, np.abs(mix).max() / .95))
        # two-pass linear loudness: -14 LUFS, true peak under -1
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', path + '.raw.wav', '-af', 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=140:makeup=2,loudnorm=I=-14:TP=-1.3:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):r.rindex('}') + 1]); g = -14 - float(j['input_i'])
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path + '.raw.wav', '-af', f'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=140:makeup=2,volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=false,aresample=48000', path], check=True); os.remove(path + '.raw.wav')
    def srt(s, path):
        o, n = [], 1; f = lambda t: f'{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d},{int(t * 1000 % 1000):03d}'
        for t0, c in zip(s.t0, s.clips):
            g = []
            for i, q in enumerate(c.words):
                g.append(q)
                if re.search(r'[.!?]["”]?$', q[0]) or len(g) >= 9 or i == len(c.words) - 1: o.append(f'{n}\n{f(t0 + g[0][1])} --> {f(t0 + g[-1][2] + .12)}\n{" ".join(z[0] for z in g)}\n'); n += 1; g = []
        open(path, 'w', encoding='utf8').write('\n'.join(o))
def _seg(a):
    mod, i0, i1, path = a; import importlib; ep = importlib.import_module(mod).EP; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '1', '-f', 'mp4', path + '.part'], stdin=subprocess.PIPE); A = np.zeros((H, W, 4), np.uint8); S = skia.Surface(A, colorType=skia.kRGBA_8888_ColorType); c = S.getCanvas()
    for f in range(i0, i1): c.clear(0xff000000); ep.frame(c, f / FPS); S.flushAndSubmit() if hasattr(S, 'flushAndSubmit') else None; p.stdin.write(memoryview(A))
    p.stdin.close(); 
    if p.wait(): raise RuntimeError('ffmpeg failed')
    os.replace(path + '.part', path); return path
def render(mod, procs=2):
    import importlib; sys.path.insert(0, os.path.join(HERE, 'ep')); ep = importlib.import_module(mod).EP; d = os.path.join(WORK, ep.id); os.makedirs(d, exist_ok=True); t = time.time(); N = round(ep.dur * FPS); ix = [round(q * FPS) for q in ep.t0]; ix[-1] = N; [os.remove(os.path.join(d, q)) for q in os.listdir(d) if q.startswith('seg')]
    jobs = [(mod, a, z, os.path.join(d, f'seg{i:03d}.mp4')) for i, (a, z) in enumerate(zip(ix, ix[1:])) if z > a]; wav = os.path.join(d, 'mix.wav'); ep.mix(wav)
    with mp.get_context('fork').Pool(procs) as P: list(P.imap_unordered(_seg, sorted(jobs, key=lambda j: j[1] - j[2])))
    open(os.path.join(d, 'list.txt'), 'w').write(''.join(f"file '{os.path.basename(j[3])}'\n" for j in jobs)); out = os.path.join(d, ep.id + '.mp4'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(d, 'list.txt'), '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{N / FPS:.3f}', '-movflags', '+faststart', out], check=True); ep.srt(os.path.join(d, ep.id + '.srt')); print(f'{ep.id}: {N / FPS:.1f}s, {len(ep.shots)} shots, rendered in {time.time() - t:.0f}s -> {out}', flush=True); return out
if __name__ == '__main__': sys.path.insert(0, os.path.join(HERE, 'ep')); render(sys.argv[1])
