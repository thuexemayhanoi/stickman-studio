"""48 kHz original two-layer cues and circular PCM beds."""
import math
import random
import struct
import wave

SAMPLE_RATE = 48_000
PEAK_LIMIT = 10 ** (-1 / 20)
# Fundamental, modulation rate and relative grit for ambient loops.
MACHINES = {
    'motor-hum': (96, 7, .18), 'running-water': (430, 11, .85),
    'wind-draft': (84, 2, .68), 'treadmill-belt': (59, 5, .46),
    'fan-whirr': (124, 9, .32), 'gear-train': (158, 13, .5),
    'pump-cycle': (52, 3, .28), 'pulley-rotation': (183, 4, .34),
    'rolling-bearings': (211, 14, .62), 'bubble-stream': (318, 6, .52),
}
ROOMS = ((73, 3, .26), (106, 4, .17), (57, 2, .32), (48, 1, .4),
         (83, 2, .56), (92, 8, .34), (61, 3, .12), (101, 5, .2),
         (69, 4, .29), (43, 2, .42))
RHYTHMS = (
    ('wood-call', 100, 'w.w...h.'), ('drum-answer', 96, 'k.hh..k.'),
    ('bench-four', 108, 'kwthkwth'), ('glass-triples', 90, 't.tt.tt.tt..'),
    ('offbeat-clap', 112, 'k.c.ck.c'), ('brush-swing', 88, 'h..ch.c.h..c'),
    ('gear-syncopation', 120, 'k.t..t.h'), ('quiet-finale', 80, 'w...t.h.'),
)
HITS = {'w': (320, .12, .44), 'h': (224, .17, .32), 'k': (109, .23, .20),
        't': (962, .15, .17), 'c': (146, .09, .95)}
CUES = {
    'mirror-metal-roll': (312, .40, .52), 'mat-soft-fold': (125, .33, .62),
    'corner-boing': (273, .32, .12), 'scale-balance-chime': (879, .38, .16),
    'broom-brush': (427, .27, .93), 'paper-fold': (615, .23, .88),
    'box-latch': (270, .17, .54), 'toy-wheel-snap': (199, .23, .40),
    'drum-deform-tap': (133, .24, .25), 'water-leaf-tap': (459, .22, .46),
}
MACHINE_ALIASES = ('motor', 'nước chảy', 'gió', 'băng chạy', 'quạt',
                   'bánh răng', 'máy bơm', 'ròng rọc', 'bi lăn', 'bọt khí')
CUE_ALIASES = ('lăn kim loại', 'thảm phập', 'bật góc', 'chuông cân bằng',
               'quét nhịp', 'soạt gấp', 'click mở', 'khớp bánh',
               'gõ trống', 'lá nhẹ')


def specs():
    for (name, config), alias in zip(CUES.items(), CUE_ALIASES):
        frequency, duration, grit = config
        yield name, dict(mode='cue', duration=duration, frequency=frequency,
                         grit=grit, loop=False, layers=['transient', 'body/tail']), [alias]
    for (name, config), alias in zip(MACHINES.items(), MACHINE_ALIASES):
        yield name, bed('ambient', config), [alias]
    for index, config in enumerate(ROOMS, 1):
        yield f'room-tone-{index:02}', bed('room-tone', config,
                                          bg_id=f'OG-BG-{index + 10:03}'), []
    for name, tempo, pattern in RHYTHMS:
        yield name, dict(mode='rhythm', duration=len(pattern)*30/tempo, loop=True,
                         pattern=pattern, bpm=tempo, layers=['transient', 'body/tail']), []


def bed(mode, config, **metadata):
    frequency, rate, grit = config
    return dict(mode=mode, frequency=frequency, rate=rate, grit=grit, duration=2,
                loop=True, layers=['body', 'air/mechanical texture'], **metadata)


def hit(length, frequency, grit, rate, rng):
    smooth_noise = 0
    for i in range(length):
        t = i / rate
        x = i / max(1, length - 1)
        smooth_noise = .72 * smooth_noise + .28 * rng.uniform(-1, 1)
        attack = min(t / .003, 1) ** 2
        transient = grit * smooth_noise * math.exp(-t * 100)
        phase = math.tau * frequency * t * (1 - .26*x)
        body = (.66 * math.sin(phase) + .19 * math.sin(2.13*phase)) * (1 - x)**2
        yield (transient * (1 - x) + body) * attack


def synth(asset, sr=SAMPLE_RATE):
    p = asset['params']
    rng = random.Random(48000 + int(asset['id'].rsplit('-', 1)[1]))
    n = round(p['duration'] * sr)
    mode = p['mode']
    if mode == 'cue':
        signal = list(hit(n, p['frequency'], p['grit'], sr, rng))
    elif mode == 'rhythm':
        signal = [0.] * n
        for index, voice in enumerate(p['pattern']):
            if voice == '.':
                continue
            frequency, length, grit = HITS[voice]
            start = round(n * index / len(p['pattern']))
            for j, value in enumerate(hit(round(length*sr), frequency, grit, sr, rng)):
                signal[(start + j) % n] += value * (1 if index % 4 == 0 else .72)
    else:
        # Every oscillator uses an integer number of periods over the full
        # buffer, including modulation and upper texture partials.
        f, m, grit = p['frequency']*2, p['rate']*2, p['grit']
        partials = [(round(f*(2+i*.39)), rng.uniform(0, math.tau)) for i in range(8)]
        signal = []
        for i in range(n):
            angle = math.tau * i / n
            body = (.65*math.sin(f*angle) + .24*math.sin(2*f*angle+.6))
            body *= .72 + .28*math.cos(m*angle)
            texture = sum(math.sin(k*angle+phase) for k, phase in partials) / 8
            signal.append(body * (1-.6*grit) + texture*grit*(.68+.32*math.sin(m*angle)))
    gain = {'cue': .55, 'ambient': .30, 'room-tone': .105, 'rhythm': .62}[mode]
    return [round(32767 * gain * x) for x in signal]


def write_wav(asset, path, sr=SAMPLE_RATE):
    pcm = synth(asset, sr)
    with wave.open(str(path), 'wb') as wav:
        wav.setparams((1, 2, sr, len(pcm), 'NONE', 'not compressed'))
        wav.writeframes(struct.pack(f'<{len(pcm)}h', *pcm))


def loop_seam(pcm):
    # Compare the wrapping step and change in slope with ordinary interior
    # steps. Also cap the absolute step with ~-37 dBFS headroom for clicks.
    seam = pcm[0] - pcm[-1]
    before, after = pcm[-1] - pcm[-2], pcm[1] - pcm[0]
    interior = sorted(abs(b-a) for a, b in zip(pcm, pcm[1:]))
    typical = interior[int(len(interior)*.99)]
    return abs(seam) <= min(460, max(16, typical*2)) and max(
        abs(seam-before), abs(after-seam)) <= max(12, typical)
