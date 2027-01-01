"""Original sound: effects and music from formulas only. Clean by design: no tanh, no raw saws, one note below 200 Hz at a time (lessons from hoathinh/wuxia)."""
import numpy as np, re, math, hashlib, wave
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000
T = lambda d: np.arange(int(d * SR)) / SR
def R(s): return np.random.default_rng(int(hashlib.md5(str(s).encode()).hexdigest()[:8], 16))
def env(n, a=.004, d=.2, p=1.): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-np.maximum(t - a, 0) / d) ** p
def fade(x, a=.004, b=.012): x = x.copy(); i, j = int(a * SR), int(b * SR); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [max(20, lo), min(hi, SR * .47)], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, min(f, SR * .47), 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def sw(f): return np.sin(2 * np.pi * np.cumsum(f) / SR)
def nz(d, s): return R(s).standard_normal(int(d * SR))
def norm(x, k=.8): m = np.abs(x).max() or 1; return x / m * k
def put(b, x, t, g=1.): i = int(t * SR); j = min(len(b), i + len(x)); j > i >= 0 and b.__setitem__(slice(i, j), b[i:j] + x[:j - i] * g); return b
def seq(d, *ev): b = np.zeros(int(d * SR)); [put(b, x, t, g) for x, t, g in ev]; return b
# ---- atoms ----
def pop(s=0, f=320, d=.11): t = T(d); return norm(sw(f * (1 + 3.2 * (t / d) ** 1.4)) * env(len(t), .002, .035) + .15 * hp(nz(d, s), 3000) * env(len(t), .001, .006))
def bell(f=1200, d=1., parts=((1, 1), (2.01, .5), (2.76, .35), (4.07, .2), (5.4, .12))): t = T(d); return norm(sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * (2.2 + r * 1.4) / d * 1.4) for r, a in parts) * np.minimum(t / .002, 1))
def plink(f=2400, s=0): return bell(f, .55, ((1, 1), (1.51, .5), (2.34, .4), (3.1, .2)))
def click(s=0, f=2600, d=.045): return norm(bp(nz(d, s), f * .6, f * 1.7) * env(int(d * SR), .0006, .007) + .5 * np.sin(2 * np.pi * f * .5 * T(d)) * env(int(d * SR), .0006, .006))
def thud(f=78, d=.42, s=0, n=.3): t = T(d); return norm(sw(f * (1 + 1.3 * np.exp(-t * 34))) * env(len(t), .003, d * .32) + n * lp(nz(d, s), 900) * env(len(t), .001, .03))
def boing(f=170, d=.75): t = T(d); w = 1 + .34 * np.exp(-t * 4) * np.sin(2 * np.pi * (11 + 9 * t) * t); return norm((sw(f * 1.9 * w) + .45 * sw(f * 3.8 * w) + .2 * sw(f * 5.7 * w)) * env(len(t), .004, .26))
def squeak(f=1500, d=.2, up=1.35, s=0): t = T(d); u = t / d; w = f * (1 + (up - 1) * np.sin(np.pi * u) + .025 * np.sin(2 * np.pi * 38 * t)); return fade(norm((sw(w) + .35 * sw(w * 2.01) + .05 * bp(nz(d, s), f, f * 3)) * np.sin(np.pi * u) ** .6, .7), .01, .03)
def whoosh(d=.42, lo=300, hi=2600, s=0, up=True):
    n = int(d * SR); x = nz(d, s); o = np.zeros(n); k = 10; W = np.hanning(2 * (n // k) + 2)
    for i in range(k): u = (i + .5) / k; c = lo * (hi / lo) ** (math.sin(math.pi * u) if up is None else u if up else 1 - u); y = bp(x, c * .7, c * 1.5); w = np.clip(1 - abs(np.arange(n) / n - u) * k * .75, 0, 1); o += y * w * math.sin(math.pi * u) ** 1.2
    return fade(norm(o, .75), .01, .03)
def paper(d=.35, s=0, g=5): n = int(d * SR); x = hp(nz(d, s), 1800); e = np.zeros(n); r = R(s + 1); [put(e, env(int(.07 * SR), .004, .02), r.random() * (d - .08), .4 + .6 * r.random()) for _ in range(int(g * d * 8) + 2)]; return norm(x * e, .55)
def creak(d=.7, f=70, s=0):
    t = T(d); ph = np.cumsum(f * (1 + .5 * np.sin(2 * np.pi * 1.4 * t) + .15 * np.sin(2 * np.pi * 7 * t))) / SR; p = (np.diff(np.floor(ph), prepend=0) > 0).astype(float); h = np.sin(2 * np.pi * 740 * T(.02)) * np.exp(-T(.02) * 260) + .6 * np.sin(2 * np.pi * 1330 * T(.02)) * np.exp(-T(.02) * 300); return fade(norm(fftconvolve(p, h)[:len(t)], .6), .03, .08)
def tick(s=0, hi=True): return norm(np.sin(2 * np.pi * (3100 if hi else 2200) * T(.03)) * env(int(.03 * SR), .0005, .005) + .4 * click(s)[:int(.03 * SR)], .6)
def zipp(d=.35, s=0, up=True): n = int(d * SR); b = np.zeros(n); m = 34; [put(b, click(s + i, 1400 + 2600 * (i / m if up else 1 - i / m), .018), d * i / m * .95, .7) for i in range(m)]; return norm(b, .6)
def splash(d=.7, s=0): n = int(d * SR); x = bp(nz(d, s), 500, 5200) * env(n, .012, .16); r = R(str(s) + 's'); [put(x, pop(i, 500 + r.random() * 1100, .07), .05 + r.random() * d * .7, .25) for i in range(9)]; return norm(x, .7)
def drip(f=900): return pop(0, f, .09)
def bubbles(n=6, s=0, d=.6): r = R(s); return norm(seq(d, *[(pop(i, 260 + r.random() * 700, .08), r.random() * (d - .1), .5 + r.random() * .5) for i in range(n)]))
def motor(d=1., f=95, s=0): t = T(d); w = f * (1 + .03 * np.sin(2 * np.pi * 5 * t)); return fade(norm((sw(w * 2) + .5 * sw(w * 3) + .3 * sw(w * 5)) * (.7 + .3 * np.sin(2 * np.pi * 24 * t)) + .25 * bp(nz(d, s), 400, 1800), .5), .08, .15)
def buzz(d=.3, f=165, n=1, gap=.1): x = T(d); q = fade(norm((sw(np.full(len(x), f * 1.)) + .6 * sw(np.full(len(x), f * 2.)) + .5 * sw(np.full(len(x), f * 3.)) + .3 * sw(np.full(len(x), f * 5.))), .55), .006, .02); return seq(n * (d + gap), *[(q, i * (d + gap), 1) for i in range(n)])
def beep(f=1400, d=.12, n=1, gap=.07): t = T(d); q = fade((np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t)) * .5, .004, .01); return seq(n * (d + gap), *[(q, i * (d + gap), 1) for i in range(n)])
def whistle(d=.55, f=2350, n=1): 
    t = T(d); q = fade(norm(sw(f * (1 + .035 * np.sign(np.sin(2 * np.pi * 31 * t)))) * (.75 + .25 * np.sin(2 * np.pi * 31 * t)) + .12 * bp(nz(d, 3), 1800, 4200), .55), .01, .05); return seq(n * (d * .55 + .08) + d, *[(q, i * (d * .55 + .08), 1) for i in range(n)])
def slide(up=True, d=.6, a=380, b=1500): t = T(d); u = t / d; u = u if up else 1 - u; f = a * (b / a) ** (u ** 1.2) * (1 + .012 * np.sin(2 * np.pi * 6.5 * t)); return fade(norm(sw(f) + .18 * sw(f * 2) + .03 * bp(nz(d, 1), 800, 3500), .6), .02, .06)
def voices(d, n, f0, f1, s=0, vow=((700, 1), (1200, .6), (2600, .25))):
    r = R(s); t = T(d); o = np.zeros(len(t))
    for i in range(n): f = 130 + r.random() * 210; st = r.random() * d * .15; w = f * (f0 + (f1 - f0) * (t / d)) * (1 + .012 * np.sin(2 * np.pi * (4.5 + r.random() * 2) * t + i)); ph = 2 * np.pi * np.cumsum(w) / SR + r.random() * 6; x = sum(np.sin(k * ph) / k ** 1.1 * (0.25 + sum(a * math.exp(-((k * f - v) / 260) ** 2) for v, a in vow) * 2.2) for k in range(1, 13)); o += x * np.clip((t - st) / .05, 0, 1)
    return o
def gasp(d=.55, s=0): n = int(d * SR); return fade(norm(voices(d, 7, 1., 1.35, s, ((800, 1), (1300, .7), (2700, .3))) * np.sin(np.pi * T(d) / d) ** .7 + 1.5 * bp(nz(d, s), 900, 4200) * env(n, .05, .12), .6), .03, .12)
def cheer(d=1.5, s=0): t = T(d); return fade(norm(voices(d, 14, 1.1, 1.3, s) * (.7 + .3 * np.sin(2 * np.pi * 3.1 * t)) * .6 + 2.2 * bp(nz(d, s), 900, 3600) * (.6 + .4 * np.sin(2 * np.pi * 7.3 * t) ** 2), .6), .12, .45)
def clap(s=0): n = int(.14 * SR); x = bp(nz(.14, s), 900, 3400); e = sum(np.where(np.arange(n) >= int(q * SR), np.exp(-np.maximum(np.arange(n) / SR - q, 0) / k), 0) for q, k in ((0, .005), (.011, .005), (.022, .035))); return norm(x * e, .7)
def applause(d=1.6, s=0): r = R(s); b = np.zeros(int(d * SR)); [put(b, clap(i % 9), r.random() * (d - .15), .15 + .35 * r.random()) for i in range(int(d * 42))]; return fade(norm(b, .6), .1, .4)
def bark(s=0): t = T(.16); f = 420 * (1 + .6 * np.sin(np.pi * t / .16)); return fade(norm((sw(f) + .6 * sw(f * 2) + .4 * sw(f * 3)) * np.sin(np.pi * t / .16) + .4 * bp(nz(.16, s), 500, 2600) * env(len(t), .004, .05), .7), .004, .03)
def meow(): t = T(.6); u = t / .6; f = 520 * (1 + .5 * np.sin(np.pi * u) - .2 * u); return fade(norm((sw(f) + .5 * sw(2 * f) + .35 * sw(3 * f) * (1 - u)) * np.sin(np.pi * u) ** .5, .5), .03, .1)
def coo(): t = T(.5); return fade(norm(sw(430 * (1 + .1 * np.sin(2 * np.pi * 2 * t))) * (.5 + .5 * np.sin(2 * np.pi * 19 * t)) * np.sin(np.pi * t / .5), .5), .03, .08)
def quack(): t = T(.18); f = 330 * (1 - .25 * t / .18); return fade(norm(sum(sw(f * k) * a for k, a in ((1, .3), (2, .6), (3, 1), (4, .7), (5, .5), (7, .3))) * np.sin(np.pi * t / .18) ** .5, .6), .004, .03)
def chirp(n=2, f=3100): t = T(.09); q = fade(norm(sw(f * (1 + .35 * np.sin(np.pi * t / .09))) * np.sin(np.pi * t / .09), .5)); return seq(n * .13 + .05, *[(q, i * .13, 1) for i in range(n)])
def brass(f, d): t = T(d); v = f * (1 + .006 * np.sin(2 * np.pi * 5.5 * t)); b = np.minimum(t / .05, 1); return fade(sum(sw(v * k) * (1 / k ** 1.15) * b ** (k * .35) for k in range(1, 9)) * .3, .012, .05)
def fanfare(s=0): N = [523, 523, 523, 698, 880]; D = [0, .11, .22, .33, .55]; return norm(seq(1.35, *[(brass(f, .1 if i < 3 else .2 if i == 3 else .7) + .7 * brass(f * .75, .1 if i < 3 else .2 if i == 3 else .7), D[i], 1) for i, f in enumerate(N)]), .7)
def snare(s=0): n = int(.2 * SR); return norm(bp(nz(.2, s), 1200, 7000) * env(n, .001, .05) + .5 * np.sin(2 * np.pi * 190 * T(.2)) * env(n, .001, .03), .7)
def roll(d=.9): return fade(norm(seq(d, *[(snare(i), i * .045, .35 + .65 * i * .045 / d) for i in range(int(d / .045))]), .6), .05, .05)
def shimmer(d=1., s=0, up=True): r = R(s); N = [1319, 1568, 1760, 2093, 2637, 3136, 3520]; N = N if up else N[::-1]; return norm(seq(d + .7, *[(bell(f, .7, ((1, 1), (2.0, .3), (3.01, .15))), i * d / 7, .6) for i, f in enumerate(N)]), .5)
def crack(s=0): r = R(s); return norm(seq(.55, *[(hp(nz(.05, s + i), 2500) * env(int(.05 * SR), .0005, .009), t, g) for i, (t, g) in enumerate(((0, 1), (.03, .6), (.07, .8), (.15, .4), (.22, .3)))], (plink(3600), .01, .4), (plink(4700), .08, .25)), .7)
def smash(s=0): r = R(s); return norm(seq(1.1, (hp(nz(.25, s), 1800) * env(int(.25 * SR), .001, .06), 0, 1.3), *[(plink(2200 + r.random() * 4200), r.random() * .4, .22 + .2 * r.random()) for _ in range(14)]), .8)
def rewind(d=.6, s=0): t = T(d); f = 500 + 1500 * (t / d) + 500 * np.sin(2 * np.pi * 21 * t); return fade(norm(sw(f) * .5 + .5 * bp(nz(d, s), 900, 5000) * (.5 + .5 * np.sin(2 * np.pi * 30 * t)), .45), .02, .05)
def suck(d=.6, s=0): x = whoosh(d, 250, 3600, s, True); return norm(x + .6 * slide(True, d, 160, 1100)[:len(x)], .8)
def crunch(s=0): r = R(s); return norm(seq(.4, *[(bp(nz(.05, s + i), 700, 5200) * env(int(.05 * SR), .001, .012), i * .03 + r.random() * .02, .5 + .5 * r.random()) for i in range(9)]), .7)
def steps(n=3, gap=.26, f=150, s=0): return norm(seq(n * gap + .15, *[(thud(f, .12, i, .8), i * gap, .8) for i in range(n)]), .6)
def crickets(d=1.3): t = T(d); return fade(norm(np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 27 * t) * .5 + .5) * (np.sin(2 * np.pi * 2.3 * t) > 0), .22), .1, .2)
def rumble(d=1., s=0): return fade(norm(lp(nz(d, s), 130, 3) * np.sin(np.pi * T(d) / d) ** .6 + .2 * bp(nz(d, s + 1), 150, 500), .8), .1, .2)
def jingle(s=0): r = R(s); return norm(seq(.7, *[(bell(2500 + r.random() * 2600, .3, ((1, 1), (1.6, .5), (2.9, .3))), r.random() * .4, .5) for _ in range(9)]), .55)
def ding(f=1760): return bell(f, 1.1)
def horn(n=1, f=392): t = T(.28); q = fade(norm(sum(sw(np.full(len(t), f * k * m)) / k for k in range(1, 6) for m in (1, 1.26)), .5), .01, .04); return seq(n * .36 + .1, *[(q, i * .36, 1) for i in range(n)])
def snore(): t = T(1.); return fade(norm(bp(nz(1., 2), 180, 900) * (.5 + .5 * np.sin(2 * np.pi * 26 * t)) * np.sin(np.pi * t) ** 1.5, .5), .1, .2)
def gulp(): return seq(.3, (pop(1, 180, .12), 0, 1), (pop(2, 260, .1), .13, .8))
MAP = [(r'alarm', lambda s: beep(1900, .09, 4, .05)), (r'dig', lambda s: paper(.6, s, 12)), (r'hinge', lambda s: creak(.6, 110, s)), (r'muffled shout', lambda s: lp(gasp(.5, s), 700)), (r'skid', lambda s: squeak(1900, .35, .7, s)), (r'sizzle', lambda s: norm(hp(nz(.9, s), 4200) * np.sin(np.pi * T(.9) / .9) ** .5, .35)), (r'wobble', lambda s: boing(120, .9)),  # first match wins; covers the 228 cue names of the Matrix
 (r'glass tick|glass plink|plink|ceramic', lambda s: plink()), (r'glass rub|rubber|shoe squeak|squeaks|squeak(?!y)|squeaking|suspension|foam squeak|tiny squeak', lambda s: seq(.55, (squeak(1400 + R(s).random() * 700, .2, 1.3, 1), 0, 1), (squeak(1700 + R(s).random() * 500, .16, 1.2, 2), .26, .7))), (r'bass footfall|rumble|groan|strain', lambda s: seq(1., (thud(58, .6), 0, 1), (rumble(.9), .05, .5))),
 (r'footfall|foot|patter|shuffle|taps?$|tap\b|shoe taps|steps|paw', lambda s: steps(3)), (r'paired clicks|two clicks|relay|counting|rapid clicks|clicks|plate', lambda s: seq(.4, (click(1), 0, 1), (click(2, 3000), .14, .9), (click(3, 2600), .28, .6))), (r'pause click|decisive click|click|switch|buckle|tool clink|link', lambda s: seq(.2, (click(1, 2200), 0, 1), (click(2, 3200), .07, .6))),
 (r'sneeze', lambda s: norm(bp(nz(.35, 1), 900, 5200) * env(int(.35 * SR), .006, .08))), (r'pop', lambda s: pop()), (r'creak|scrape', lambda s: creak()), (r'whoosh|swish|flap|flutter|wind|breeze|jet', lambda s: whoosh(.5, 300, 2400, s, None)), (r'launch|suction|lift\b', lambda s: suck()), (r'cushion|slide\b|paper slide|sling|slipper', lambda s: whoosh(.35, 500, 1800, s)),
 (r'coin|jingle|clink|hook|cash|till', lambda s: jingle(s)), (r'print|printer|receipt', lambda s: seq(.7, *[(buzz(.05, 240 + 40 * (i % 3)), i * .08, .7) for i in range(7)])), (r'beep|blip|error|ping|notification|electronic|digital|arcade', lambda s: beep(1250 + 500 * R(s).random(), .1, 2)), (r'paper|page|rustle|crinkle|wrapper|bag|calendar|fold|riffle|peel|rip', lambda s: paper(.45, s)), (r'coo', lambda s: coo()), (r'magnetic|clack|clang', lambda s: seq(.6, (thud(190, .2), 0, .8), (bell(720, .5), .01, .5))),
 (r'whistle|tweet', lambda s: whistle(.5)), (r'tick|clock|crossing', lambda s: seq(.9, *[(tick(i, i % 2 == 0), i * .28, 1) for i in range(3)])), (r'ball bounce|bounce|pat\b', lambda s: seq(.7, (thud(160, .14), 0, 1), (thud(170, .12), .3, .6), (thud(180, .1), .5, .4))), (r'^claps?$|hands clap', lambda s: norm(clap(s), .55)), (r'applause', lambda s: applause()), (r'cheer|chant|crowd$', lambda s: cheer()), (r'gasp|hush|breath|murmur|whisper', lambda s: gasp(.6, s)),
 (r'drip|drop', lambda s: seq(.6, (drip(800), 0, 1), (drip(1100), .2, .8), (drip(950), .4, .7))), (r'zip|reel|ratchet|wheel spin', lambda s: zipp(.4, 2)), (r'whir|hum|motor|treadmill|starter', lambda s: motor(.9)), (r'ding|bell|chime|lift bell|till', lambda s: ding(1500 + 600 * R(s).random())), (r'brush|scrub', lambda s: whoosh(.25, 1500, 4000, s)), (r'knock|three taps', lambda s: seq(.8, *[(thud(150, .16, i, .9), i * .2, .9) for i in range(3)])), (r'stamp|thump|thunk|bang|thud|slam|slap|clunk', lambda s: thud(110, .28, 0, .9)),
 (r'snare|drum|suspense', lambda s: roll()), (r'swell|sting|pluck', lambda s: shimmer(.5)), (r'scissors|snap|crack', lambda s: crack(s)), (r'yodel|boing|spring|elastic|twang', lambda s: boing()), (r'pencil|scratch|sweep|broom|roll\b', lambda s: paper(.4, s, 9)), (r'electric|zap', lambda s: seq(.5, (buzz(.06, 320), 0, .8), (crack(4), .02, .8), (buzz(.1, 210), .12, .6))), (r'fanfare|parade|horns?', lambda s: fanfare()), (r'horn|honk', lambda s: horn(2)), (r'confetti|burst', lambda s: seq(.9, (pop(0, 220, .14), 0, 1), (shimmer(.4), .05, .6))),
 (r'birds|chirp|cluck', lambda s: chirp(3)), (r'crunch|chew|bite|cookie', lambda s: crunch(3)), (r'rattle|dryer|suitcase|wheels', lambda s: norm(seq(.7, *[(click(i, 1100), i * .055, .5 + .5 * (i % 2)) for i in range(12)]))), (r'simmer|puff|hiss|steam|air|poof', lambda s: norm(hp(nz(.55, 1), 2500) * env(int(.55 * SR), .03, .16), .5)), (r'shimmer|sparkle|glow', lambda s: shimmer(.7)), (r'splash|splat|squirt|squish|wave', lambda s: splash()), (r'snore', lambda s: snore()), (r'email|phone|buzz', lambda s: buzz(.16, 170, 2)),
 (r'camera|shutter|photo', lambda s: seq(.3, (click(1, 3400), 0, 1), (paper(.1, 1), .03, .5), (click(2, 2500), .11, .9))), (r'cricket', lambda s: crickets()), (r'radio|static|stutter', lambda s: norm(bp(nz(.5, 2), 900, 3800) * (R(5).random(int(.5 * SR)) > .2), .35)), (r'silence', lambda s: np.zeros(100)), (r'quack|duck', lambda s: seq(.5, (quack(), 0, 1), (quack(), .24, .8))), (r'meow|cat', lambda s: meow()), (r'bark|growl|sniff|dog', lambda s: seq(.5, (bark(), 0, 1), (bark(2), .24, .9))), (r'rewind|reverse|tape|rebuild', lambda s: rewind()), (r'pen|write|delete|shake', lambda s: seq(.5, *[(squeak(2100 + 200 * (i % 2), .07, 1.1), i * .1, .5) for i in range(4)])),
 (r'imprint|stone|rock', lambda s: crack(2)), (r'mug|pan|flip|pancake|kettle|clatter', lambda s: seq(.8, (bell(620, .4), 0, .8), (bell(900, .4), .12, .6), (thud(200, .1), 0, .4)))]
def cue(name):
    for p, f in MAP:
        if re.search(p, name.lower()): return f(int(hashlib.md5(name.encode()).hexdigest()[:6], 16))
    return None
# ---- music: a bouncy comedy band ----
def pluck(f, d=.34, g=1.): t = T(d); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + .22 * np.sin(6 * np.pi * f * t) * np.exp(-t * 16)) * env(len(t), .004, d * .33) * g
def marimba(f, d=.42): t = T(d); return (np.sin(2 * np.pi * f * t) + .28 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 26) + .1 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 60)) * env(len(t), .002, .11)
def pizz(f, d=.3): t = T(d); return sum(np.sin(2 * np.pi * f * k * t) / k ** 1.3 * np.exp(-t * (8 + 7 * k)) for k in range(1, 7)) * np.minimum(t / .002, 1)
def kick(): t = T(.24); return sw(52 + 110 * np.exp(-t * 42)) * env(len(t), .002, .08)
def hat(o=False, s=0): d = .16 if o else .05; return hp(nz(d, s), 7000) * env(int(d * SR), .001, .05 if o else .012) * .5
NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)
def music(dur, seed=1, moods=((0, 'main'),)):
    """moods: (time, 'main' | 'sneak' | 'big' | 'stop' | 'soft')"""
    r = R(f'm{seed}'); bpm = 112 + int(r.integers(0, 5)) * 4; bt = 60 / bpm; key = 45 + int(r.integers(0, 6)); n = int(dur * SR) + SR; L = {k: np.zeros(n) for k in ('dr', 'bs', 'ml', 'ch')}; prog = [[0, 0, 5, 7], [0, 9, 5, 7], [0, 3, 5, 5], [0, 0, 3, 7]][int(r.integers(0, 4))]; sc = [0, 3, 5, 6, 7, 10, 12, 15, 17]; mot = [[(0, 4), (.5, 5), (.75, 4), (1.5, 2), (2, 3), (3, 1)], [(0, 6), (.5, 5), (1, 4), (1.25, 3), (1.5, 2), (2.5, 4), (3, 1), (3.5, 2)], [(0, 1), (.5, 2), (1, 4), (1.5, 6), (2.25, 5), (2.5, 4), (3, 2)], [(0, 4), (.25, 4), (.5, 5), (1, 6), (2, 5), (2.25, 4), (3, 2), (3.5, 1)]]; r.shuffle(mot)
    md = lambda t: [m for q, m in moods if q <= t][-1]; bars = int(dur / (bt * 4)) + 1; K, S_, H1, H2 = kick(), clap(2), hat(False, 1), hat(True, 2)
    for b in range(bars):
        t0 = b * bt * 4; root = key + prog[b % 4]; lead = mot[(b // 2) % 2 + (2 if b % 8 > 5 else 0)] if b % 2 == 0 else mot[(b // 2) % 2][::-1] and mot[(b + 1) % 4]
        for q in range(16):
            t = t0 + q * bt / 4 + (.012 * bt if q % 2 else 0); m = md(t)
            if t > dur or m == 'stop': continue
            if m in ('main', 'big'):
                if q in (0, 7, 10) or (m == 'big' and q in (0, 4, 8, 12)): put(L['dr'], K, t, .9)
                if q in (4, 12): put(L['dr'], S_, t, .42)
                if q % 2 == 0 or (q == 15): put(L['dr'], H2 if q == 14 else H1, t, .38 if q % 4 else .25)
            elif m == 'sneak' and q in (0, 8): put(L['dr'], H1, t, .35)
            elif m == 'sneak' and q == 12: put(L['dr'], click(3, 1500), t, .22)
            if q in ((0, 3, 6, 8, 11, 14) if m in ('main', 'big') else (0, 8)) and m != 'soft': f = NOTE(root + (0 if q in (0, 8) else 7 if q in (3, 11) else 12 if q == 6 else 10)); put(L['bs'], pluck(f, .32 if m != 'sneak' else .2), t, .62)
            if q in (4, 12, 15) and m in ('main', 'big'): [put(L['ch'], pizz(NOTE(root + 24 + k), .25), t, .22) for k in (0, 4 if prog[b % 4] in (5, 7) else 3, 10)]
            if m == 'sneak' and q in (2, 6, 10, 14): put(L['ml'], pizz(NOTE(key + 24 + sc[(q // 4 + b) % 5]), .22), t, .5)
        for q, d in lead:
            t = t0 + q * bt; m = md(t)
            if t > dur or m in ('stop', 'sneak'): continue
            f = NOTE(key + 24 + sc[d]); put(L['ml'], marimba(f), t, .42); m == 'big' and put(L['ml'], .32 * brass(f, bt * .45), t, .6); m == 'soft' and put(L['ml'], marimba(f / 2), t, .2)
    x = .95 * L['dr'] + .75 * hp(L['bs'], 45) + .8 * L['ml'] + .7 * L['ch']; ir = nz(.5, 7) * np.exp(-T(.5) * 11); wet = fftconvolve(L['ml'] + L['ch'], hp(ir, 300))[:n]; x += wet / (np.abs(wet).max() + 1e-9) * .10; return fade(norm(x[:int(dur * SR)], .8), .01, .25)
def save(p, x):
    x = np.clip(x, -1, 1); x = np.stack([x, x], 1) if x.ndim == 1 else x
    with wave.open(p, 'w') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
def load(p):
    with wave.open(p) as w: x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768; c = w.getnchannels(); sr = w.getframerate()
    x = x.reshape(-1, c).mean(1); return x if sr == SR else np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
