"""20 bản nhạc 021–040: bảy khúc Chiến Quốc, tám khúc Trung cổ, năm khúc Thế chiến I. Mỗi khúc là chủ đề của một phim.

Giai điệu tự viết cả, không trích hay phỏng bản có sẵn nào; tên thể loại trong phim (hò, chèo đưa linh, hát lao động) chỉ
gợi nhịp và lối xướng đáp. Các nhạc cụ thêm ở nửa đầu file là cách điệu bằng tổng hợp, không phải phục dựng nhạc cổ;
lô 3 và lô 4 dùng lại chúng.
"""
import numpy as np

from historical.assets.mus.batch_01 import GM, S
from historical.audio import dsp, music
from historical.audio.foley import hit, metal, wood
from historical.audio.foley2 import SR, secs, sung, surf, unit
from historical.core.registry import asset


def score(module, id, name, era, desc, tags, piece):
    def fn():
        return {**piece, 'desc': desc}
    fn.__module__ = module
    return asset(id, name, era=era, basis='hư cấu, giai điệu mới', source=GM, deps=('FluidR3_GM.sf2', 'historical/audio/foley2.py'),
                 qa='AUD-MUS', tags=('nhạc', *tags))(fn)


def mus(id, name, era, desc, *, tags=(), **piece):
    return score(__name__, id, name, era, desc, tags, piece)


# ── nhạc cụ thu mẫu thêm ─────────────────────────────────────
MORE = {'accordion': 21, 'harmonica': 22, 'flute': 73, 'recorder': 74, 'whistle': 78, 'viola': 41, 'fiddle': 110, 'bassoon': 70, 'tuba': 58,
        'horn': 60, 'trumpet': 56, 'pizz': 45, 'musicbox': 10, 'kalimba': 108, 'vibes': 11}
music.GM.update(MORE)
music.BOWED.update(('accordion', 'harmonica', 'flute', 'recorder', 'whistle', 'viola', 'fiddle', 'bassoon', 'tuba', 'horn', 'trumpet'))
music.TONE.update(accordion=[('hp', 90), ('high', 3800, -5, .7)], harmonica=[('hp', 150), ('high', 3800, -4, .7)], flute=[('high', 5000, -4, .7)],
                  viola=[('hp', 90), ('high', 4500, -4, .7)], fiddle=[('hp', 160), ('high', 4500, -5, .7)], tuba=[('high', 1600, -6, .7)],
                  trumpet=[('high', 3200, -9, .7)], musicbox=[('high', 6000, -3, .7)], whistle=[('high', 5500, -6, .7)])
music.PLAYERS.update({k: music.sampled for k in MORE})

# ── dây gảy ──────────────────────────────────────────────────
#          bồi âm, tắt (s), sáng, chỗ gảy, miết (s), rung, thùng đàn đáp, gảy lại khi ngân dài (nhịp/giây), hai dây lệch
DAY = {'tyba': (24, 1.7, 3900, .09, .12, .16, (190, 420), 0, 0), 'oud': (18, 1.9, 2300, .20, .09, .10, (128, 262), 0, .0022),
       'ngoni': (14, .75, 2900, .11, .06, .05, (215, 340), 0, 0), 'gusli': (20, 3.8, 4600, .27, .05, .02, (240, 510), 0, 0),
       'day': (13, 1.5, 1350, .31, .20, .26, (110, 205), 0, 0), 'nguyet': (15, 1.15, 3300, .16, .14, .24, (330, 620), 0, .0016),
       'mando': (18, 1.0, 5200, .12, .03, .03, (290, 560), 9., .0026), 'hopxiga': (12, .55, 3600, .10, .05, .06, (260, 470), 0, .006)}


def day(notes, n, rng, kind):
    """tyba tì bà, oud, ngoni, gusli, day đàn đáy, nguyet đàn nguyệt, mando, hopxiga đàn tự chế bằng hộp xì gà."""
    part, t60, bright, pos, slide, vib, box, roll, pair = DAY[kind]
    out = np.zeros((n, 2))
    for t, end, marks, v, flag in music.chains(notes, t60 * .8):
        a = int(t * SR)
        k = min(n - a, int((max(end, t + t60 * .7) - t) * SR))
        if k < 400:
            continue
        deep = 2.2 if 'v' in flag else 1
        mid = music.bend(k, [(int((q - t) * SR), m, slide) for q, m in marks], rng, vib=(vib * deep, 5.2, .22), drift=.012)
        hits = [0.] if not roll or end - t < .55 else list(np.cumsum(rng.normal(1 / roll, .008, int((end - t) * roll))) - 1 / roll)
        x = np.zeros(k)
        for j, h in enumerate(hits):            # vê: gảy lại nhiều lần trên nốt dài
            s = max(0, int(h * SR))
            if k - s < 400:
                break
            g = 1 if len(hits) == 1 else rng.uniform(.45, .7) * (1 if j else 1.4)
            for det in ((0, pair) if pair else (0,)):
                x[s:] += g * music.string(rng, k - s, mid[s:] + 12 * np.log2(1 + det), v, part=part, t60=t60, bright=bright, inh=1.2e-4, pos=pos, harm='h' in flag)
            z = min(k - s, SR // 6)
            u = np.arange(z) / SR
            tap = dsp.noise(rng, z + 64, -1.5)[:z] * np.exp(-u / .006)
            x[s:s + z] += g * v * (.06 * dsp.bp(tap, 300, 5000) + .07 * sum(np.sin(2 * np.pi * f * u) * np.exp(-u / d) for f, d in zip(box, (.045, .02))))
        x = dsp.fade(x * v ** 1.15, 0, min(.10, k / SR / 3))
        dsp.add(out, dsp.pan(x, float(np.clip((marks[0][1] - 60) / 70, -.3, .3))), a)
    return out


# ── dây kéo ──────────────────────────────────────────────────
#        cộng hưởng (Hz, bề rộng, mạnh), miết, rung, vuốt đầu nốt, tiếng vĩ
KEO = {'nhi': (((620, 260, 1.), (1350, 380, .75), (2900, 700, .45)), .13, .26, .45, .045),
       'sarangi': (((480, 220, 1.), (1050, 300, .8), (2100, 600, .4)), .20, .20, .60, .06),
       'vielle': (((400, 300, 1.), (900, 420, .7), (2400, 900, .5)), .05, .05, .10, .09)}


def keo(notes, n, rng, kind):
    """nhi đàn nhị, sarangi, vielle (đàn kéo Trung cổ có dây ù)."""
    peaks, slide, vib, scoop, rosin = KEO[kind]
    out = np.zeros(n)
    for t, end, marks, v, flag in music.chains(notes, 0):
        a, rel = int(t * SR), .13
        k = min(n - a, int((end - t + rel) * SR))
        if k < 1500:
            continue
        u = np.arange(k) / SR
        mid = music.bend(k, [(int((q - t) * SR), m, slide) for q, m in marks], rng, scoop=scoop, vib=(vib * (1.9 if 'v' in flag else 1), 5.6, .22), drift=.05)
        f = music.hz(mid)
        ph = 2 * np.pi * np.cumsum(f) / SR
        env = np.clip(u / .07, 0, 1) ** 1.2 * np.clip((k / SR - u) / rel, 0, 1) ** 1.3 * (.86 + .14 * np.sin(np.pi * u / u[-1]))
        env *= 1 + .06 * dsp.wander(rng, k, 5)
        x = np.zeros(k)
        for h in range(1, 19):
            fh = f * h
            x += (.30 / (1 + (fh / 700) ** 2) + sum(g * np.exp(-((fh - c) / w) ** 2) for c, w, g in peaks)) * np.sin(h * ph + .9 * h) / h ** .55 * (fh < 9500)
        x += rosin * dsp.bp(dsp.noise(rng, k), 1500, 6500) * (1 + .8 * np.sin(ph)) * (1 + 2.5 * np.exp(-u / .03))
        dsp.add(out, x * np.clip(env, 0, None) * v, a)
        if kind == 'sarangi':                   # dây cộng hưởng ngân theo sau
            m = min(n - a, int(2.2 * SR))
            w = np.arange(m) / SR
            tail = sum(np.sin(2 * np.pi * float(music.hz(marks[-1][1])) * r * w) * np.exp(-w / q) for r, q in ((1, .8), (2, .6), (3, .4)))
            dsp.add(out, .10 * v * tail * np.clip(w / .15, 0, 1), a)
    return dsp.stereo(out)


# ── giọng ngân không lời ─────────────────────────────────────
#        số người, khoang, hơi, rung, nguyên âm, lệch nhịp (s), lệch cao độ
GIONG = {'ho': (1, 1.12, .03, .30, 'ơaơo', 0, 0), 'ham': (1, .92, .05, .22, 'mưm', 0, 0), 'thim': (4, .92, .22, .08, 'ươưo', .030, .10),
         'dong': (7, 1.04, .05, .16, 'ơaoơ', .045, .16), 'tre': (4, .74, .05, .10, 'aơaơ', .050, .22), 'nam': (4, 1.16, .04, .12, 'oơoa', .040, .12)}


def giong(notes, n, rng, kind):
    """ho một người đàn ông, ham một người đàn bà ngân khẽ, thim nhóm nữ thì thầm, dong cả đám, tre trẻ con, nam bè trầm nam."""
    people, size, breath, vib, vowels, loose, detune = GIONG[kind]
    groups = []
    for t, d, m, v, _ in notes:                 # nghỉ quá một phần tư giây thì lấy hơi mới
        if not groups or t - (groups[-1][-1][0] + groups[-1][-1][1]) > .25:
            groups.append([])
        groups[-1].append((t, d, m, v))
    out = np.zeros((n, 2))
    for p in range(people):
        s, off, det = size * (1 + .06 * rng.uniform(-1, 1) * (people > 1)), rng.uniform(-1, 1) * loose, rng.normal(0, detune + 1e-9)
        for g in groups:
            t0 = g[0][0]
            line = [(t - t0 + max(0, rng.normal(0, loose * .3 + 1e-9)) * (i > 0), max(d, .12), m + det) for i, (t, d, m, _) in enumerate(g)]
            roll = rng.integers(len(vowels))
            x = sung(rng, line, vowels[roll:] + vowels[:roll], s, breath, vib, .12 if kind != 'thim' else .07, .03)
            at = int(max(0, t0 + off) * SR)
            if at < n - 4000:
                dsp.add(out, dsp.pan(x[:n - at] * np.mean([e[3] for e in g]), 0 if people == 1 else rng.uniform(-.7, .7)), at)
    return dsp.eq(out, [('hp', 80), ('high', 3000, -9, .7)]) / people ** .5


# ── gõ ───────────────────────────────────────────────────────
def struck(notes, n, rng, kind):
    """phach phách tre, mo mõ, trongbau trống bầu, lac lục lạc trống, chay chày giặt, ray nhịp ray, but bút chì gõ, bat bát đĩa."""
    f, d, a = metal(np.random.default_rng(7), 2600, 6, .16)
    r0 = np.random.default_rng(11)
    kit = {'phach': dict(o=lambda: hit(rng, .2, *wood(r0, 760, 5, .045), .7, 1500, 7000, .8), x=lambda: hit(rng, .15, *wood(r0, 1500, 5, .03), .9, 2000, 9000, .6), k=lambda: hit(rng, .1, *wood(r0, 2300, 4, .02), .8, 2500, 9000, .5)),
           'mo': dict(o=lambda: hit(rng, .4, np.array([410, 640, 1180]), [.12, .06, .03], [1, .4, .15], .2, 500, 3000, 1.5), x=lambda: hit(rng, .3, np.array([590, 930, 1700]), [.09, .05, .02], [1, .4, .15], .2, 500, 3500, 1.5), k=lambda: hit(rng, .1, *wood(r0, 1300, 4, .02), .5)),
           'trongbau': dict(o=lambda: hit(rng, .6, np.array([92, 168, 260]), [.32, .12, .06], [1, .4, .2], .15, 300, 2000, 2, 1.5, .5), x=lambda: hit(rng, .3, np.array([310, 520, 870]), [.10, .06, .03], None, .6, 700, 5000, 1.2), k=lambda: hit(rng, .12, *wood(r0, 980, 5, .025), .8, 1500, 7000, .8)),
           'lac': dict(o=lambda: hit(rng, .5, np.array([128, 221, 330]), [.22, .10, .06], [1, .5, .3], .25, 400, 3000, 2, 1.) + .25 * hit(rng, .5, f, d, a, .4), x=lambda: .8 * hit(rng, .5, f * rng.uniform(.98, 1.02), d, a, .9, 3000, 11000, 1.5), k=lambda: .5 * hit(rng, .3, f * 1.2, d * .5, a, .6, 3500, 11000, 1.)),
           'chay': dict(o=lambda: hit(rng, .4, *wood(r0, 150, 6, .09), .5, 200, 2200, 6, 1.) + .5 * hit(rng, .4, np.array([75, 118]), [.12, .08], None, .1), x=lambda: hit(rng, .3, *wood(r0, 230, 6, .06), .5, 300, 3000, 5, 1.), k=lambda: .5 * hit(rng, .2, *wood(r0, 420, 5, .04), .4)),
           'ray': dict(o=lambda: hit(rng, .5, np.array([66, 118, 205]), [.16, .10, .05], [1, .6, .3], .3, 250, 2000, 4, 1.5), x=lambda: hit(rng, .4, np.array([88, 160, 270]), [.12, .07, .04], [1, .6, .3], .25, 250, 2200, 3, 1.5), k=lambda: .5 * hit(rng, .2, *wood(r0, 520, 5, .03), .3)),
           'but': dict(o=lambda: hit(rng, .15, *wood(r0, 540, 6, .035), .8, 1200, 7000, .6), x=lambda: hit(rng, .12, *wood(r0, 900, 5, .025), .9, 1800, 9000, .5), k=lambda: .7 * hit(rng, .08, *wood(r0, 1700, 4, .012), .9, 2500, 10000, .4)),
           'bat': dict(o=lambda: hit(rng, .7, np.array([720, 1530, 2410, 3900]), [.30, .20, .12, .06], None, .4, 1500, 8000, .8), x=lambda: hit(rng, .5, np.array([1180, 2350, 3900]), [.22, .14, .08], None, .5, 2000, 9000, .7), k=lambda: hit(rng, .15, *wood(r0, 1500, 4, .02), .6))}[kind]
    place_ = {'o': 0., 'x': -.3, 'k': .3}
    out = np.zeros((n, 2))
    for t, _, m, v, _ in notes:
        dsp.add(out, dsp.pan(kit[m]() * v ** 1.2, place_[m]), int(t * SR))
    return out


# ── máy và biển ──────────────────────────────────────────────
def thung(notes, n, rng, kind):
    """Đàn thùng quay tay: ống gỗ nhỏ, độ to không đổi, cao độ lắc theo tay quay."""
    crank = .10 * np.sin(2 * np.pi * np.cumsum(1.15 + .12 * dsp.wander(rng, n, .5)) / SR) + .05 * dsp.wander(rng, n, 2)
    out = np.zeros(n)
    for t, d, m, _, _ in notes:
        a = int(t * SR)
        k = min(n - a, int((d * .92 + .05) * SR))
        if k < 800:
            continue
        u = np.arange(k) / SR
        ph = 2 * np.pi * np.cumsum(music.hz(m + crank[a:a + k])) / SR
        x = sum(g * np.sin(h * ph + h) for h, g in ((1, 1), (2, .28), (3, .34), (4, .08), (5, .12), (6, .04)))
        x += .10 * dsp.bp(dsp.noise(rng, k), 900, 5000) * (.25 + 2.2 * np.exp(-u / .018))
        dsp.add(out, x * np.clip(u / .012, 0, 1) * np.clip((k / SR - u) / .035, 0, 1), a)
    return dsp.stereo(out)


def bien(notes, n, rng, kind):
    """Biển làm một bè: mỗi nốt `o` là một đợt sóng dài đúng bấy nhiêu."""
    out = np.zeros((n, 2))
    for t, d, _, v, _ in notes:
        a = int(t * SR)
        k = min(n - a, secs(d + 1.5))
        if k > 8000:
            u = np.linspace(0, 1, k)
            dsp.add(out, surf(rng, k, d, .7, .06) * (np.sin(np.pi * u ** .8) ** 1.2)[:, None] * v, a)
    return out


def huyt(notes, n, rng, kind):
    """huyt huýt sáo miệng, la thổi lá: rè như dăm mỏng."""
    out = np.zeros(n)
    for t, end, marks, v, flag in music.chains(notes, 0):
        a = int(t * SR)
        k = min(n - a, int((end - t + .06) * SR))
        if k < 1500:
            continue
        u = np.arange(k) / SR
        mid = music.bend(k, [(int((q - t) * SR), m, .07) for q, m in marks], rng, scoop=.8, vib=(.22, 5.8, .25), drift=.06)
        ph = 2 * np.pi * np.cumsum(music.hz(mid)) / SR
        e = np.clip(u / .05, 0, 1) * np.clip((k / SR - u) / .07, 0, 1)
        if kind == 'huyt':
            z = dsp.lp(rng.standard_normal((k, 2)), 130, 2)
            x = np.sin(ph) + .05 * np.sin(2 * ph) + .10 * unit(z[:, 0] * np.cos(ph) + z[:, 1] * np.sin(ph))
        else:
            x = dsp.bp(np.tanh(3 * np.sin(ph) + 1.2 * np.sin(2 * ph + 1)) * (1 + .3 * dsp.wander(rng, k, 60)), 500, 4200)
        dsp.add(out, x * e * v, a)
    return dsp.stereo(out)


def sao(notes, n, rng, kind):
    """Sáo trúc: như tiêu nhưng sáng và gọn hơn."""
    return dsp.eq(music.breath(notes, n, rng, 'tieu'), [('hp', 260), ('high', 2400, 6, .7)])


music.PLAYERS.update({**{k: day for k in DAY}, **{k: keo for k in KEO}, **{k: giong for k in GIONG},
                      **{k: struck for k in ('phach', 'mo', 'trongbau', 'lac', 'chay', 'ray', 'but', 'bat')},
                      'thung': thung, 'bien': bien, 'huyt': huyt, 'la': huyt, 'sao': sao})


# ── viết nhạc ────────────────────────────────────────────────
def tokens(text):
    return [(m, float(d), tail) for m, d, tail in (music.TOKEN.match(t).groups() for t in text.replace('|', ' ').split())]


def write(toks):
    return ' '.join(f'{m}:{d:g}{tail}' for m, d, tail in toks)


def rev(text):
    """Chơi ngược: nốt cuối lên đầu. Dấu luyến chuyển sang nốt kia của cặp, để tay miết cũng đi ngược."""
    t = tokens(text)
    ties = ['~' in x[2] for x in t] + [False]
    return write([(m, d, tail.replace('~', '') + ('~' if ties[i + 1] else '')) for i, (m, d, tail) in enumerate(t)][::-1])


def late(text, wait):
    """Người đi sau: cùng câu ấy, vào chậm `wait` phách, bỏ phần dôi ở cuối."""
    t, left = tokens(text), sum(x[1] for x in tokens(text)) - wait
    out = [('r', wait, '')]
    for m, d, tail in t:
        if left > 1e-6:
            out.append((m, min(d, left), tail))
            left -= d
    return write(out)


def lacks(text, *names):
    """Cây đàn thiếu ống: nốt nào nằm trong `names` thì thành khoảng trống."""
    return write([('r', d, '') if m in names else (m, d, tail) for m, d, tail in tokens(text)])


def slow(text, k=2):
    """Giãn trường độ gấp `k`."""
    return write([(m, d * k, tail) for m, d, tail in tokens(text)])


# ── Chiến Quốc ───────────────────────────────────────────────
NAM_1 = 'A2:1 E3:1 A3:1 C4:1.5~ D4:.5 | E4:2 D4:1~ C4:1 A3:1 | G3:1 A3:.5 C4:.5~ A3:1 E3:2 | G3:1 E3:1~ D3:1 A2:2'
NAM_2 = 'E4:1 G4:1~ E4:1 D4:2 | C4:1 D4:1 A3:1~ G3:2 | A3:1 C4:1 D4:1.5~ C4:.5 A3:1 | E3:1 G3:1~ A3:3h'
CHAN = 'o:1 k:1- k:1- o:1- k:1- | ' * 3 + 'o:1 k:1- r:1 x:1- r:1'
mus('HC-MUS-021', 'Chủ đề hàng người, đàn cầm và trống da nhỏ', 'CQ', 'Nhịp năm lệch chân; đàn thứ hai chơi lại đúng câu ấy sau hai phách, như người đứng sau', tags=('chủ đề',),
    bpm=88, meter=5, natural=5, rubato=.02,
    voices={'cam': ('cam', 0, -.3, -13), 'sau': ('cam', -4, .4, -11), 'ba': ('go', -7, .1, -10), 'trong': ('trong', -7, 0, -13), 'hoi': ('hoi', -15, 0, -10)},
    intro=S(2, 'A5 A5', .6, trong='o:1 k:1- k:1- o:1- k:1- | o:1 k:1- r:1 x:1- r:1', cam='r:5 | r:2 E3:1 G3:1~ A3:1'),
    body=[S(4, 'A5 A5 G5 A5', .66, cam=NAM_1, trong=CHAN),
          S(4, 'A5 A5 G5 A5', .72, cam=NAM_1, sau=late(NAM_1, 2), trong=CHAN),
          S(4, 'A5 C5 D5 A5', .75, cam=NAM_2, sau=late(NAM_2, 2), trong=CHAN, hoi='hold'),
          S(4, 'A5 A5 G5 A5', .8, cam=NAM_1, sau=late(NAM_1, 2), ba=late(NAM_1, 4), trong=CHAN, hoi='hold'),
          S(4, 'D5 A5 G5 E5', .6, cam='D3:2 A3:3h | r:5 | G2:2 D3:3h | r:3 E3:1- E3:1-', trong='o:5- | k:1- k:1- r:3 | o:5- | r:5', hoi='hold')],
    end=S(2, 'G5 A5', .62, cam='G3:1 E3:1~ D3:1 E3:2 | A2:5', sau='r:3 G3:1 E3:1~ | r:2 A3:3h', trong='o:1 k:1- k:1- r:2 | o:5-', hoi='hold'))

NHA_1 = 'G4:1 B4:1 E4:1 G4:1 | A4:1 C5:1 G4:2'
NHA_2 = 'D4:1 F#4:1 G4:1 B4:1 | E4:1 G4:1 D4:2'
NHA_3 = 'B4:1 D5:1 A4:1 C5:1 | G4:1 B4:1 E4:2'
mus('HC-MUS-022', 'Khúc chuông về nhà, giai điệu hai tiếng', 'CQ', 'Chuông đi từng cặp quãng ba, như mỗi quả có hai tiếng; sáu câu ngắn, dày dần', tags=('chủ đề', 'ấm'),
    bpm=66, meter=4, natural=6, rubato=.03, ring=5.,
    voices={'chuong': ('chuong', 0, -.1, -9), 'khanh': ('khanh', -9, .3, -8), 'tieu': ('tieu', -4, .15, -9), 'cello': ('cello', -8, -.15, -11), 'hoi': ('hoi', -14, 0, -10)},
    intro=S(2, 'G5 G5', .6, chuong='G3:4 | r:1 B3:3-'),
    body=[S(2, 'G5 G5', .65, chuong=NHA_1), S(2, 'D5 G5', .65, chuong=NHA_2),
          S(2, 'G Em', .7, chuong=NHA_3, khanh='r:2 D5:2- | r:2 B4:2-', hoi='hold'),
          S(2, 'Em G', .75, chuong=NHA_1, tieu='B4:2v C5:1~ B4:1~ | A4:1 G4:3v', cello='E3:4 | G2:4', hoi='hold'),
          S(2, 'D C', .78, chuong=NHA_2, tieu='A4:1.5 B4:.5~ D5:2v | C5:1 B4:1~ G4:2', cello='D3:4 | C3:4', hoi='hold', khanh='r:3 A4:1- | r:4'),
          S(2, 'G Em', .85, chuong=NHA_3, tieu='D5:2 C5:1~ A4:1~ | B4:4v', cello='G2:4 | E3:4', hoi='hold', khanh='G5:2- F#5:2- | D5:2- B4:2-')],
    end=S(2, 'C G', .65, chuong='E4:1 G4:1 A4:1 C5:1 | G4:1 B4:3', tieu='G4:2 A4:1~ G4:1~ | D4:4v', cello='C3:4 | G2:4', hoi='hold'))

DI = 'o:1 k:.5- k:.5- x:1- k:1- | o:1 k:.5- k:.5- x:.5- x:.5- k:1-'
mus('HC-MUS-023', 'Khúc đi bộ bốn trăm cây số, trống tay và sáo', 'CQ', 'Trống đi đều không nghỉ, sáo thả câu dài rồi để trống chạy một mình', tags=('đi đường',),
    bpm=92, meter=4, natural=6, rubato=.012, lean=.015,
    voices={'sao': ('sao', 0, .1, -9), 'trong': ('trong', -4, -.05, -14), 'cam': ('cam', -8, -.25, -14), 'nen': ('nen', -14, 0, -10)},
    intro=S(2, 'D5 D5', .65, trong=DI),
    body=[S(3, 'D5 D5 A5', .7, trong=DI + ' | o:1 k:.5- k:.5- x:1- k:1-', sao='A4:1.5 D5:.5~ C5:1 A4:1 | G4:1 A4:.5~ G4:.5~ E4:2 | A4:4v', cam='D2:2 A2:2- | D2:2 A2:2- | A2:2 E3:2-'),
          S(3, 'G5 D5 D5', .72, trong=DI + ' | o:1 k:.5- k:.5- x:1- k:1-', sao='D4:1.5 E4:.5~ G4:1 A4:1 | C5:1 A4:1~ G4:1 E4:1~ | D4:4v', cam='G2:2 D3:2- | A2:2 E3:2- | D2:2 A2:2-'),
          S(2, 'D5 D5', .6, trong='o:1 k:.5- k:.5- x:1- k:1- | o:1 k:.5- k:.5- x:.25- x:.25- x:.5- k:1-', nen='hold'),
          S(3, 'C5 G5 D5', .8, trong=DI + ' | o:1 k:.5- x:.5- o:.5- x:.5- k:1-', sao='E5:1.5 D5:.5~ C5:1 D5:1~ | A4:1 C5:1~ D5:2v | A4:1 G4:1~ A4:2v', cam='C3:2 G3:2- | G2:2 D3:2- | D2:2 A2:2-', nen='hold'),
          S(3, 'G5 A5 D5', .75, trong=DI + ' | o:1 k:.5- k:.5- x:1- k:1-', sao='G4:1 A4:1~ C5:1.5 A4:.5~ | G4:1 E4:1~ C4:1 E4:1 | D4:4v', cam='G2:2 D3:2- | A2:2 E3:2- | D2:2 A2:2-', nen='hold'),
          S(2, 'D5 D5', .55, trong='o:1 r:1 x:1- r:1 | o:1 r:1 k:1- r:1', sao='r:2 A4:1- G4:1~ | D4:4-', nen='hold')],
    end=S(2, 'A5 D5', .6, trong='o:1 k:1- x:1- r:1 | o:4-', sao='E4:1 G4:1~ A4:1 E4:1~ | D4:4v', cam='A2:2 E3:2- | D2:4', nen='hold'))

HO_1, DAP_1 = 'E3:1 G3:1.5~ A3:.5~ G3:1 | r:4', 'r:4 | E3:1 D3:.5~ E3:.5~ B2:2'
HO_2, DAP_2 = 'B3:1 A3:.5~ B3:.5~ G3:1 A3:1~ | r:4', 'r:4 | A3:1 G3:1~ E3:2'
SOT = 'o:2 x:1- r:1 | o:2 x:1- k:1-'
UP = lambda text: write([(m[:-1] + str(int(m[-1]) + 1) if m != 'r' else m, d, t) for m, d, t in tokens(text)])
mus('HC-MUS-024', 'Bài hò chuyền sọt, dày dần theo từng đời người', 'CQ', 'Một giọng xướng, đám đông đáp trong lúc trao sọt; mỗi lượt thêm một lớp người', tags=('lao động', 'giọng người'),
    bpm=72, meter=4, natural=5, rubato=.02,
    voices={'xuong': ('ho', 0, -.1, -13), 'nam': ('nam', -5, -.2, -12), 'nu': ('ham', -4, .3, -12), 'dong': ('dong', -3, 0, -10), 'tre': ('tre', -8, .35, -11), 'dai': ('dai', -8, 0, -12), 'cello': ('cello', -10, .1, -11)},
    intro=S(2, 'E5 E5', .55, dai='o:4- | o:2- x:2-', xuong='r:4 | r:2 B2:1 D3:1~'),
    body=[S(2, 'E5 E5', .6, xuong='E3:1 G3:1.5~ A3:.5~ G3:1 | E3:1 D3:.5~ E3:.5~ B2:2', dai='o:4- | o:4-'),
          S(2, 'E5 E5', .68, xuong=HO_1, nam=DAP_1, dai=SOT),
          S(2, 'G5 E5', .74, xuong=HO_2, nam=DAP_2, nu=UP(DAP_2), dai=SOT),
          S(2, 'E5 E5', .82, xuong=HO_1, nu=UP(HO_1), dong=DAP_1, tre=UP(UP(DAP_1)), dai=SOT, cello='E2:4 | E2:4'),
          S(2, 'G5 E5', .95, xuong=HO_2, nu=UP(HO_2), dong='G3:2 D3:2 | A3:1 G3:1~ E3:2', nam=DAP_2, tre=UP(UP(DAP_2)), dai='o:1 x:1- o:1 x:1- | o:1 x:1- o:1 x:1-', cello='G2:4 | E2:4')],
    end=S(2, 'A5 E5', .7, xuong='A3:1 G3:1~ E3:1 D3:1~ | E3:4v', dong='r:2 A2:2 | B2:1 D3:1~ E3:2', dai='o:4- | o:4-', cello='A2:4 | E2:4'))

PT = 'k:.5 k:.5 o:1 k:.5 x:.5 o:1 | k:.5 k:.5 o:1 x:1 k:1'
mus('HC-MUS-025', 'Khúc hài chợ, phách tre và sáo ngắn', 'CQ', 'Sáo nói câu ngắn như mặc cả, phách tre chen vào chỗ hụt', tags=('hài', 'đám đông'),
    bpm=120, meter=4, natural=6, rubato=.01, lean=.02,
    voices={'sao': ('sao', 0, .15, -13), 'phach': ('phach', -4, -.1, -15), 'cam': ('cam', -5, -.25, -17), 'trong': ('trong', -10, .2, -15)},
    intro=S(2, dyn=.7, phach='k:.5 k:.5 o:1 r:2 | k:.5 k:.5 o:1 x:1 k:1'),
    body=[S(4, dyn=.72, phach=PT + ' | ' + PT, sao="G5:.5' E5:.5' D5:.5' E5:.5' G5:1' r:1 | A5:.5 G5:.5~ E5:1' r:2 | D5:.5' E5:.5' D5:.5' C5:.5' A4:1' r:1 | C5:.5 D5:.5~ E5:1' r:2",
            cam="C3:1' r:1 G2:1' r:1 | C3:1' r:1 G2:1' r:1 | A2:1' r:1 E3:1' r:1 | G2:1' r:1 C3:1' r:1"),
          S(4, dyn=.74, phach=PT + ' | ' + PT, sao="E5:.5' G5:.5' A5:.5' G5:.5' C6:1' r:1 | A5:.25 G5:.25 A5:.25 G5:.25 E5:1' r:2 | r:4 | D5:.5' D5:.5' E5:.5' D5:.5' C5:1' r:1",
            cam="A2:1' r:1 E3:1' r:1 | C3:1' r:1 G2:1' r:1 | D3:.5' D3:.5' r:3 | G2:1' r:1 C3:1' r:1"),
          S(2, dyn=.62, phach='k:.5- r:1.5 k:.5- r:1.5 | r:3 o:1', sao="G4:.5' r:1.5 G4:.5' r:1.5 | G4:.5' A4:.5' C5:.5' D5:.5' r:2", trong='r:4 | r:3 o:1-'),
          S(4, dyn=.8, phach=PT + ' | k:.25 k:.25 k:.5 o:1 k:.25 k:.25 k:.5 o:1 | x:1 r:1 o:1 r:1', trong='o:2- o:2- | o:2- o:2- | o:2- o:2- | o:4-',
            sao="C6:.5' A5:.5' G5:.5' E5:.5' G5:.5' E5:.5' D5:.5' C5:.5' | D5:.5' E5:.5' G5:1' E5:1' r:1 | A5:.5 C6:.5~ A5:.5' G5:.5' E5:.5' D5:.5' E5:1' | G5:1' r:1 C5:1' r:1",
            cam="C3:1' G2:1' C3:1' G2:1' | A2:1' E3:1' A2:1' E3:1' | D3:1' A2:1' D3:1' A2:1' | G2:1' r:1 C3:1' r:1")],
    end=S(2, dyn=.7, phach='k:.5 k:.5 o:1 k:.5 k:.5 o:1 | r:3 o:1!', sao="D5:.5' E5:.5' G5:.5' A5:.5' G5:1' r:1 | r:1 C5:1' r:2", cam="G2:1' r:1 G2:1' r:1 | r:1 C3:1' r:2"))

DO = 'k:1- r:1 k:.5- k:.5- r:1 | k:1- r:2 o:1-'
DT_1 = "A2:.5' r:.5 A2:.5' r:.5 C3:1 B2:1~ | A2:.5' r:.5 E3:1 D#3:1 E3:1~"
DT_2 = "A2:.5' r:.5 A2:.5' r:.5 F3:1 E3:1~ | D3:1 C3:1~ B2:2"
mus('HC-MUS-026', 'Khúc điều tra, đàn trầm và gõ gỗ', 'CQ', 'Đàn trầm dò từng bước, mõ gõ như lật thẻ; câu cuối sáng ra', tags=('dò tìm', 'nền thoại'),
    bpm=78, meter=4, natural=6, rubato=.015, lean=.02,
    voices={'cam': ('cam', 0, -.15, -15), 'mo': ('mo', -8, .3, -13), 'contra': ('pizz', -6, .05, -14), 'cla': ('bassoon', -5, .15, -11), 'nen': ('nen', -13, 0, -10)},
    intro=S(2, dyn=.6, mo=DO, cam="r:4 | r:2 E3:1- D#3:1-~"),
    body=[S(2, dyn=.66, cam=DT_1, mo=DO), S(2, dyn=.68, cam=DT_2, mo=DO, contra='A2:4 | D2:2 E2:2'),
          S(2, dyn=.7, cam=DT_1, mo=DO, cla='r:2 E3:1 F3:1~ | E3:2v r:2', contra='A2:4 | A2:4'),
          S(2, dyn=.58, mo='k:1- r:3 | r:4', cla='A3:1.5 G#3:.5~ A3:1 F3:1~ | E3:4', nen='A2+E3:4 | A2+E3:4'),
          S(2, dyn=.72, cam="D3:.5' r:.5 D3:.5' r:.5 F3:1 E3:1~ | B2:.5' r:.5 B2:1 G#2:1 B2:1~", mo=DO, contra='D2:4 | E2:4', cla='r:4 | r:2 B3:1 D4:1~'),
          S(2, dyn=.75, cam='A2:1 E3:1 A3:1 C#4:1~ | E3:1 A3:1 B3:2', nen='A2+E3+A3:4 | E3+A3+C#4:4', cla='C#4:2 B3:1~ A3:1~ | E3:4v')],
    end=S(2, dyn=.6, cam="D3:1 E3:1 F#3:1 A3:1~ | A2:2 E3:2h", mo='k:1- r:3 | r:4', nen='D3+A3:4 | A2+E3+C#4:4'))

mus('HC-MUS-027', 'Khúc chờ đợi, trống da và sáo trúc nhát gừng', 'CQ', 'Ba phách rất thưa, sáo mở miệng rồi thôi; về sau mưa hiền thì câu sáo nói hết', tags=('chờ', 'nền thoại'),
    bpm=66, meter=3, natural=6, rubato=.04,
    voices={'trong': ('trong', -5, 0, -11), 'sao': ('sao', 0, .15, -10), 'cam': ('cam', -5, -.2, -13), 'hoi': ('hoi', -13, 0, -10)},
    intro=S(4, 'E5 E5 E5 E5', .55, trong='o:3- | r:3 | o:3- | r:2 k:1-'),
    body=[S(4, 'E5 E5 E5 E5', .62, trong='o:3- | r:2 k:1- | o:3- | r:3', sao="E5:.5 D5:.5'~ r:2 | r:3 | B4:.5' D5:.5' r:2 | r:3"),
          S(4, 'E5 E5 A5 E5', .64, trong='o:3- | r:3 | o:3- | k:1- k:1- r:1', sao="G4:1 A4:.5' r:1.5 | r:3 | r:1 B4:1 A4:1'~ | r:3", cam='r:3 | E3:3h | r:3 | r:3'),
          S(4, 'C5 D5 A5 E5', .66, trong='o:3- | r:3 | o:2- x:1- | r:3', sao="D5:1 E5:1~ D5:1~ | r:3 | A4:1 B4:.5' r:1.5 | r:3", cam='C3:3 | D3:3 | A2:3 | E3:3h', hoi='hold'),
          S(4, 'E5 E5 E5 E5', .5, trong='k:1- r:2 | r:3 | k:1- r:2 | r:3', sao="r:3 | B4:.5' r:2.5 | r:3 | r:3", hoi='hold'),
          S(4, 'G D C G', .74, sao='B4:2 D5:1~ | A4:2v G4:1~ | E4:1 G4:1~ A4:1~ | B4:3v', cam='G2:1 D3:1 B3:1 | D3:1 A3:1 F#3:1 | C3:1 G3:1 E3:1 | G2:1 D3:1 B3:1', hoi='hold'),
          S(4, 'Em C D G', .76, sao='E5:1 D5:1~ B4:1~ | G4:2 A4:1~ | B4:1 A4:1~ F#4:1~ | G4:3v', cam='E3:1 B3:1 G3:1 | C3:1 G3:1 E3:1 | D3:1 A3:1 F#3:1 | G2:1 D3:1 G3:1', hoi='hold', trong='o:3- | r:3 | o:3- | r:3')],
    end=S(4, 'C D G5 G5', .6, sao='E4:1 G4:2~ | A4:2 F#4:1~ | G4:3v | r:3', cam='C3:1 G3:1 E3:1 | D3:1 A3:1 F#3:1 | G2:3 | r:1 G3:2h', trong='r:3 | r:3 | o:3- | r:3', hoi='hold'))

# ── Trung cổ ─────────────────────────────────────────────────
CHEO = 'o:1 k:1- x:1- k:1- | o:1 k:1- x:.5- x:.5- k:1-'
LINH_1 = 'D4:1 F4:.5~ G4:.5~ A4:2v | C5:1 A4:.5~ G4:.5~ F4:2~'
LINH_2 = 'G4:1 A4:.5~ G4:.5~ F4:1 D4:1~ | C4:1 D4:1~ D4:2v'
mus('HC-MUS-028', 'Khúc ma đêm chuyển thành khúc chèo đưa linh', 'MED', 'Nửa đầu chỉ có gió, dây miết và hai nốt cọ nhau; nửa sau cũng hai nốt ấy nằm yên trong nhịp mái chèo', tags=('ma đêm', 'mất mát'),
    bpm=64, meter=4, natural=7, rubato=.03,
    voices={'hoi': ('hoi', -7, 0, -8), 'bau': ('bau', -2, .2, -6), 'huyt': ('huyt', -10, -.3, -4), 'nhi': ('nhi', -1, .1, -10), 'dong': ('dong', -5, 0, -10), 'mo': ('mo', -10, .3, -12), 'trong': ('trong', -8, -.1, -12), 'cello': ('cello', -8, -.15, -11)},
    intro=S(2, dyn=.55, hoi='D3+A3:4 | D3+Ab3:4', bau='r:4 | r:2 A3:2h'),
    body=[S(2, dyn=.6, hoi='D3+Eb4:4 | D3+A3:4', bau='A3:1 Eb4:3~v | D4:1 Ab3:3~v', huyt='r:4 | r:1 A5:3-'),
          S(2, dyn=.62, hoi='Bb2+E4:4 | D3+Eb4:4', bau='r:2 D4:.5 Eb4:1.5~ | r:4', huyt='E5:3- r:1 | r:4', mo='r:3 k:1- | r:4'),
          S(2, dyn=.5, hoi='D3+A3:4 | D3+A3:4', bau='A3:4h | r:4', mo='r:2 o:1- r:1 | o:1- r:1 o:1- r:1'),
          S(2, dyn=.68, nhi=LINH_1, trong=CHEO, mo='o:2- r:2 | o:2- r:2', hoi='D3+A3:4 | F3+C4:4'),
          S(2, dyn=.75, nhi=LINH_2, dong='r:4 | G3:1 F3:.5~ G3:.5~ D3:2', trong=CHEO, mo='o:2- r:2 | o:2- r:2', cello='Bb2:4 | D3:4'),
          S(2, dyn=.85, nhi='F4:1 G4:.5~ A4:.5~ C5:2v | D5:1 C5:.5~ A4:.5~ G4:2~', dong='F3:2 C3:2 | G3:2 D3:2', trong=CHEO, mo='o:2- o:2- | o:2- o:2-', cello='F2:4 | G2:4'),
          S(2, dyn=.78, nhi=LINH_2, dong='D3:1 F3:1~ G3:1 F3:1~ | C3:1 D3:3', trong=CHEO, mo='o:2- r:2 | o:2- r:2', cello='Bb2:4 | D3:4')],
    end=S(2, dyn=.55, nhi='r:2 A4:1 G4:1~ | D4:4v', dong='C3:2 F3:2~ | D3:4', trong='o:1- k:1- x:1- k:1- | o:4-', mo='r:4 | r:2 o:2-', hoi='D3+A3:4 | D3+A3:4'))

COM = ['D3:1 F3:.5 G3:.5~ A3:2 | C4:1 A3:.5~ G3:.5~ F3:2', 'G3:1 A3:.5 C4:.5~ D4:2v | C4:.5 A3:.5~ G3:1 A3:2',
       'D4:1 C4:1~ A3:1 G3:1~ | F3:.5 G3:.5 A3:1 D3:2v', 'F3:1 D3:1~ C3:1 D3:1 | A2:1 D3:3v']
GAP = "k:1- r:1 k:.5- k:.5- r:1 | k:1- r:3"
mus('HC-MUS-029', 'Khúc bữa cơm, đàn đáy một dây, chơi ngược rồi xuôi', 'MED', 'Cả khúc được viết xuôi, đàn đi từ nốt cuối về nốt đầu, tới giữa thì quay lại; muốn nghe cả hai chiều cần cue từ 55 giây', tags=('chủ đề', 'bữa ăn'),
    bpm=80, meter=4, natural=8, rubato=.035,
    voices={'day': ('day', 0, 0, -13), 'phach': ('phach', -14, .3, -14), 'hoi': ('hoi', -15, 0, -10)},
    intro=S(2, 'D5 D5', .5, phach=GAP, day='r:4 | r:2 D3:2-'),
    body=[*(S(2, 'D5 D5', .62, day=rev(x), phach=GAP) for x in COM[::-1]), *(S(2, 'D5 D5', .74, day=x, hoi='hold') for x in COM)],
    end=S(2, 'D5 D5', .6, day='F3:1 G3:1~ F3:1~ D3:1 | D3:4v', phach='r:4 | k:1- r:3', hoi='hold'))

DON = 'A3:1 A3:.75- A3:.5- A3:.5- A3:.25 A3:.25 A3:.25 A3:.25 A3:.25'
mus('HC-MUS-030', 'Khúc Dan-no-ura cho tì bà và biển', 'MED', 'Tì bà gảy dồn rồi buông, biển trả lời dài hơn; giai điệu mới hoàn toàn, không theo bài kể Heike có thật', tags=('kể chuyện', 'biển', 'mất mát'),
    bpm=66, meter=4, natural=6, rubato=.05, lean=.09,
    voices={'tyba': ('tyba', 0, -.05, -11), 'bien': ('bien', -10, 0, -14), 'ho': ('ho', -5, .1, -11), 'dai': ('dai', -13, 0, -8)},
    intro=S(2, dyn=.6, bien='o:8', tyba='r:4 | D3+A3:1! r:3'),
    body=[S(2, dyn=.68, tyba='D3:.5 D3:.5- Eb3:1~ D3:2v | G3:.5 A3:.5 Bb3:1~ A3:2v', bien='r:4 | o:4-'),
          S(2, dyn=.82, tyba=DON + ' | D3+A3+D4:1! r:1 Bb3:.5 A3:.5~ G3:1', bien='r:4 | o:4', dai='r:4 | o:4-'),
          S(2, dyn=.6, tyba='Eb4:1 D4:1~ Bb3:1 A3:1~ | r:4', ho='r:4 | A3:1 Bb3:1~ A3:1~ G3:1~', bien='o:8-'),
          S(2, dyn=.95, tyba='D4:.25 D4:.25 D4:.25 D4:.25 Eb4:.5 D4:.5 D4:.25 D4:.25 D4:.25 D4:.25 Bb3:.5 A3:.5 | G3+D4:.5! G3+D4:.5- r:1 A3:.25 A3:.25 A3:.25 A3:.25 D3+A3:1!', dai='o:2- o:2- | o:1 r:3', bien='r:4 | o:4'),
          S(2, dyn=.58, tyba='r:4 | D3:2h A3:2h', bien='o:8', ho='D3:2v Eb3:1~ D3:1~ | r:4'),
          S(2, dyn=.66, tyba='Bb3:1 A3:.5~ G3:.5~ Eb3:1 D3:1~ | A2:1 D3:3v', bien='r:4 | o:4-', ho='r:4 | r:2 D3:2v')],
    end=S(2, dyn=.5, tyba='G3:1 Eb3:1~ D3:2v | r:3 D3:1-', bien='o:8', ho='r:4 | r:4'))

OUD_1 = 'D3:.5 F#3:.5 G3:.5 A3:.5 Bb3:1 A3:1~ | G3:.5 A3:.5~ G3:.5~ F#3:.5 Eb3:1 D3:1~'
OUD_2 = 'A3:.5 A3:.5 Bb3:.5 C4:.5 D4:1 C4:1~ | Bb3:.5 C4:.5~ Bb3:.5~ A3:.5 G3:1 A3:1'
OUD_3 = 'D4:1 Eb4:.5~ D4:.5~ C4:.5 Bb3:.5 A3:1 | G3:.5 Bb3:.5 A3:.5 G3:.5 F#3:1 D3:1'
DAP_OUD = 'o:.5 x:.5- r:.5 x:.5 o:1 x:1- | o:.5 x:.5- r:.5 x:.5 o:.5 o:.5 x:1-'
mus('HC-MUS-031', 'Khúc đàn oud cho xe sách, thêm bè theo từng cuốn', 'MED', 'Một câu oud, mỗi lần quay lại thêm một người chơi, như xe thêm một cuốn', tags=('đi đường', 'ấm'),
    bpm=98, meter=4, natural=7, rubato=.015, lean=.02,
    voices={'oud': ('oud', 0, -.1, -14), 'trong': ('trongbau', -6, .15, -14), 'keo': ('vielle', -9, .3, -11), 'tieu': ('tieu', -5, .2, -9), 'oud2': ('oud', -6, -.35, -14), 'cello': ('cello', -9, 0, -12), 'lac': ('lac', -13, .3, -13)},
    intro=S(2, dyn=.6, oud='D3:1 A3:1 D3:.5 Eb3:.5~ D3:1 | D3:1 A2:1 D3:2'),
    body=[S(2, dyn=.66, oud=OUD_1), S(2, dyn=.7, oud=OUD_2, trong=DAP_OUD),
          S(2, dyn=.74, oud=OUD_1, trong=DAP_OUD, cello='D3:4 | G2:3 D3:1'),
          S(2, dyn=.78, oud=OUD_3, trong=DAP_OUD, cello='D3:4 | G2:2 D3:2', keo='A3:4 | Bb3:2 A3:2~'),
          S(2, dyn=.82, oud=OUD_2, oud2='D3:1 r:1 D3:1 r:1 | G2:1 r:1 D3:1 r:1', trong=DAP_OUD, cello='D3:4 | G2:2 A2:2', keo='D4:4 | D4:2 C4:2~', tieu='r:4 | r:2 G4:1 A4:1~'),
          S(2, dyn=.9, oud=OUD_3, oud2='D3:1 r:1 G3:1 r:1 | G2:1 r:1 D3:1 r:1', trong=DAP_OUD, lac='r:1 x:1- r:1 x:1- | r:1 x:1- r:1 x:.5- x:.5-', cello='G2:3 D3:1 | G2:2 D3:2', tieu='D5:1.5 C5:.5~ Bb4:1 A4:1~ | G4:1 A4:1~ F#4:1 D4:1~', keo='F4:2 D4:2~ | D4:2 A3:2~'),
          S(2, dyn=.92, oud=OUD_1, oud2=UP(OUD_1), trong=DAP_OUD, lac='r:1 x:1- r:1 x:1- | r:1 x:1- r:1 x:.5- x:.5-', cello='D3:4 | G2:2 D3:2', tieu='A4:2v Bb4:1~ A4:1~ | G4:2 F#4:1~ D4:1~')],
    end=S(2, dyn=.7, oud='G3:.5 A3:.5 G3:.5 F#3:.5 Eb3:1 D3:1~ | D3:1 A2:1 D2:2', oud2='r:4 | r:1 A3:1 D3:2', trong='o:.5 x:.5- r:.5 x:.5 o:1 r:1 | o:1 x:1- o:2', cello='G2:2 A2:2 | D2:4'))

NGO_1 = 'A2:1 E3:1 A3:1 G3:1 E3:1 D3:1 | C3:1 G3:1 C4:1 A3:1 G3:1 E3:1 | '
NGO_2 = 'D3:1 A3:1 D4:1 C4:1 A3:1 G3:1 | A2:1 E3:1 G3:1 A3:2 E3:1 | '
BAU = 'o:2 x:1- o:1 x:2- | o:2 x:1- o:1 x:1- k:1- | '
mus('HC-MUS-032', 'Khúc đoàn lạc đà, đàn ngoni và trống bầu', 'MED', 'Sáu nhịp nhỏ lắc như lưng lạc đà, ngoni chạy vòng, câu hát đáp sau', tags=('đi đường', 'chủ đề'),
    bpm=172, meter=6, natural=6, rubato=.012, lean=.015,
    voices={'ngoni': ('ngoni', 0, -.15, -15), 'bau': ('trongbau', -4, .1, -14), 'ho': ('ho', -4, .15, -11), 'dong': ('dong', -5, 0, -10), 'ngoni2': ('ngoni', -6, .35, -14), 'nen': ('nen', -14, 0, -10)},
    intro=S(4, dyn=.65, bau=(BAU * 2)[:-3], ngoni='r:6 | r:6 | ' + NGO_1[:-3]),
    body=[S(4, dyn=.72, ngoni=(NGO_1 + NGO_2)[:-3], bau=(BAU * 2)[:-3]),
          S(4, dyn=.76, ngoni=(NGO_1 + NGO_2)[:-3], bau=(BAU * 2)[:-3], ho='A3:3 C4:2~ A3:1 | G3:2 E3:1~ G3:3v | r:6 | r:6', dong='r:6 | r:6 | A3:2 G3:1~ E3:3 | D3:2 E3:1~ A2:3'),
          S(4, dyn=.78, ngoni=(NGO_1 * 2)[:-3], ngoni2='r:6 | r:3 E4:1 D4:1 C4:1 | A3:3 r:3 | r:3 G3:1 A3:1 C4:1', bau=(BAU * 2)[:-3]),
          S(4, dyn=.84, ngoni=(NGO_2 + NGO_1)[:-3], bau=(BAU * 2)[:-3], ho='D4:3 C4:2~ A3:1~ | C4:2 A3:1~ G3:3v | r:6 | r:6', dong='r:6 | r:6 | G3:2 A3:1~ C4:3 | A3:2 G3:1~ E3:3', nen='D3+A3:6 | A2+E3:6 | A2+E3:6 | C3+G3:6'),
          S(2, dyn=.55, bau='o:3- o:3- | o:3- r:3', nen='A2+E3:6 | A2+E3:6', ngoni='r:3 E3:1- G3:1- A3:1- | r:6')],
    end=S(4, dyn=.66, ngoni='A2:1 E3:1 A3:1 G3:1 E3:1 D3:1 | C3:1 G3:1 E3:1 D3:3 | A2:1 E3:1 A3:4 | r:6', bau='o:2 x:1- o:1 x:2- | o:2 x:1- o:3- | o:6- | r:6', dong='C4:2 A3:1~ G3:3 | E3:2 G3:1~ E3:3 | A2:6 | r:6'))

BA = 'A4:1.5 C5:.5~ D5:2v | C5:1 A4:1~ G4:2 | A4:1 G4:.5~ E4:.5~ D4:2 | E4:1 G4:1~ A4:2v'
mus('HC-MUS-033', 'Một chủ đề, ba cách hòa âm', 'MED', 'Cùng một câu sáo: lần đầu trên quãng năm trống, lần hai trên dây giọng thứ, lần ba trên đàn hạc giọng trưởng', tags=('chủ đề', 'nền thoại'),
    bpm=66, meter=4, natural=3, rubato=.03,
    voices={'sao': ('flute', 0, .1, -9), 'khanh': ('khanh', -9, .3, -7), 'nen': ('nen', -11, 0, -10), 'day': ('strings', -7, 0, -9), 'cello': ('cello', -6, -.15, -11), 'harp': ('harp', -4, -.2, -12)},
    intro=S(2, 'A5 A5', .5, nen='A2+E3:4 | A2+E3:4', khanh='A4:4- | r:2 E5:2-'),
    body=[S(4, 'A5 A5 A5 A5', .62, sao=BA, nen='A2+E3:4 | A2+E3:4 | D3+A3:4 | A2+E3:4', khanh='A4:4- | r:4 | D5:4- | r:4'),
          S(4, 'Dm7 Em Bbmaj7 Am', .72, sao=BA, day='hold', cello='D3:4 | E3:2 C3:2~ | Bb2:4 | C3:2 A2:2~'),
          S(4, 'F C G D', .8, sao=BA, harp='arp4', cello='F2:4 | C3:4 | G2:4 | D3:4', day='hold')],
    end=S(2, 'Gsus2 D', .55, sao='E4:1 G4:1~ A4:2v | r:4', harp='thin4', cello='G2:4 | D3:4', day='hold'))

THU = 'E4:1 F#4:.5 G4:.5 B4:1 A4:1 | G4:.5 A4:.5 F#4:1 E4:2 | D4:1 E4:.5 F#4:.5 G4:1 E4:1 | F#4:.5 G4:.5 F#4:.5 D4:.5 E4:2'
mus('HC-MUS-034', 'Đàn gusli, một điệu bốn cách kể', 'MED', 'Cùng một điệu: sướt mướt, láu cá, oai vệ, rồi thật thà', tags=('chủ đề', 'hài'),
    bpm=92, meter=4, natural=4, rubato=.025,
    voices={'gusli': ('gusli', 0, 0, -13), 'dem': ('gusli', -7, -.3, -13), 'keo': ('vielle', -6, .3, -11), 'dai': ('dai', -9, 0, -12), 'bas': ('bassoon', -6, -.15, -13), 'mo': ('mo', -9, .3, -14), 'cello': ('cello', -8, .1, -11)},
    intro=S(2, 'Em Em', .6, dem='E3:1 B3:1 G3:1 B3:1 | E3:1 B3:1 E3:2', gusli='r:4 | r:2 D4:1 D#4:1'),
    body=[S(4, 'Em Am D Em', .62, gusli='E4:1.5 F#4:.25 G4:.25 B4:1.5 A4:.5 | G4:.75 A4:.25 F#4:1 E4:2 | D4:1.5 E4:.25 F#4:.25 G4:1 E4:1 | F#4:.75 G4:.25 F#4:.5 D4:.5 E4:2', dem='arp4', keo='B3:4v | C4:2 B3:2~ | A3:4v | B3:4v'),
          S(4, 'Em Am D Em', .74, gusli="E4:.5' r:.5 F#4:.5' G4:.5' B4:.5' r:.5 A4:.5' r:.5 | G4:.5' A4:.5' F#4:.5' r:.5 E4:.5' r:1.5 | D4:.5' r:.5 E4:.5' F#4:.5' G4:.5' r:.5 E4:.5' r:.5 | F#4:.25' G4:.25' F#4:.5' D4:.5' r:.5 E4:.5' r:1.5",
            bas="E2:.5' r:1.5 B2:.5' r:1.5 | A2:.5' r:1.5 E3:.5' r:1.5 | D3:.5' r:1.5 A2:.5' r:1.5 | B2:.5' r:1.5 E3:.5' r:1.5", mo='r:1 k:1- r:1 k:1- | r:1 k:1- r:1 x:1- | r:1 k:1- r:1 k:1- | r:1 k:1- x:.5- x:.5- r:1'),
          S(4, 'Em C D Em', .95, gusli='E4+B4:1! F#4:.5 G4:.5 B4+E5:1! A4:1 | G4:.5 A4:.5 F#4:1 E4+B4:2! | D4+A4:1! E4:.5 F#4:.5 G4+B4:1! E4:1 | F#4:.5 G4:.5 F#4:.5 D4:.5 E4+B4:2!', dai='o:1 x:1- o:1 x:1- | o:1 x:1- o:2 | o:1 x:1- o:1 x:1- | o:1 x:.5- x:.5- o:2',
            bas='E2:1 B2:1 E2:1 B2:1 | C3:1 G2:1 E2:2 | D3:1 A2:1 D3:1 A2:1 | B2:1 B2:1 E2:2', dem='push4'),
          S(4, 'Em Am D Em', .7, gusli=THU, cello='E3:4 | C3:4 | D3:4 | B2:2 E3:2~', dem='late4')],
    end=S(2, 'C Em', .55, gusli='G4:1 F#4:1 E4:2 | r:1 B3:1 E4:2', dem='late4', cello='C3:4 | E3:4'))

NHAY = 'A4:1 B4:.5 A4:.5 G4:1 | F4:1 E4:1 G4:1 | F4:.5 E4:.5 D4:1 C4:1 | D4:3'
NHAY_2 = "D5:1 C5:.5 B4:.5 A4:1 | C5:1 B4:.5 A4:.5 G4:1 | A4:1 F4:.5 G4:.5 E4:1 | D4:3"
mus('HC-MUS-035', 'Đàn vielle và sáo gỗ, điệu nhảy chậm thành điệu ru', 'MED', 'Điệu nhảy vòng ba phách trên dây ù; cùng giai điệu ấy giãn gấp đôi thì thành ru', tags=('chủ đề', 'ru'),
    bpm=126, meter=3, natural=6, rubato=.02,
    voices={'vielle': ('vielle', -1, -.15, -11), 'u': ('vielle', -13, -.15, -11), 'sao': ('recorder', -2, .2, -10), 'trong': ('trongbau', -8, 0, -14), 'harp': ('harp', -6, .1, -12)},
    intro=S(4, 'D5 D5 D5 D5', .6, u='D3+A3:12', trong='o:2 x:1- | o:2 x:1- | o:2 x:1- | o:1 x:1- x:1-'),
    body=[S(4, 'D5 D5 D5 D5', .7, vielle=NHAY, u='D3+A3:12', trong='o:2 x:1- | o:2 x:1- | o:2 x:1- | o:1 x:1- x:1-'),
          S(4, 'D5 D5 D5 D5', .78, sao=NHAY_2, vielle='D4:3 | E4:3 | C4:3 | D4:3', u='D3+A3:12', trong='o:2 x:1- | o:2 x:1- | o:2 x:1- | o:1 x:.5- x:.5- x:1-'),
          S(4, 'D5 D5 D5 D5', .82, sao=NHAY, vielle='F4:1 G4:.5 F4:.5 E4:1 | D4:1 C4:1 E4:1 | D4:.5 C4:.5 A3:1 A3:1 | D4:3', u='D3+A3:12', trong='o:1 x:1- x:1- | o:2 x:1- | o:1 x:1- x:1- | o:2 x:1-'),
          S(8, 'Dm Dm F C Dm Am Dm Dm', .62, sao=slow(NHAY), harp='rock3'),
          S(8, 'Dm Am C G F Am Dm Dm', .6, vielle=slow(NHAY_2), harp='rock3', sao='r:24')],
    end=S(4, 'F Am Dm Dm', .5, sao='A4:2 G4:1~ | E4:3 | D4:3v | r:3', harp='rock3', vielle='F3:3- | E3:3- | D3:3- | r:3'))

# ── Thế chiến I ──────────────────────────────────────────────
mus('HC-MUS-036', 'Kèn đám ma thổi chậm một mình, biến tấu thành bài ru', 'WW1', 'Một cây kèn, không ai đệm, khoảng lặng dài bằng câu; ba câu sau cùng nốt ấy đu nhẹ thành ru', tags=('mất mát', 'ru'),
    bpm=54, meter=4, natural=6, rubato=.06, lean=.10,
    voices={'ken': ('ken', 0, 0, -6)},
    intro=S(2, dyn=.6, ken='E4:3v r:1 | r:4'),
    body=[S(2, dyn=.72, ken='E4:.5 G4:.5~ A4:2v G4:.5~ E4:.5~ | D4:2v r:2'),
          S(2, dyn=.78, ken='A4:.5 C5:.5~ D5:1.5~v C5:.5~ A4:1~ | G4:.5 A4:.5~ E4:2v r:1'),
          S(2, dyn=.68, ken='D4:1 E4:.5~ D4:.5~ C4:1~ A3:1~ | r:4'),
          S(2, dyn=.55, ken='E4:.75- G4:.25-~ A4:1-~ G4:.75- E4:.25-~ D4:1-~ | E4:.75- G4:.25-~ A4:2-~ r:1'),
          S(2, dyn=.58, ken='A4:.75- C5:.25-~ D5:1-~ C5:.75- A4:.25-~ G4:1-~ | A4:.75- G4:.25-~ E4:2-~ r:1'),
          S(2, dyn=.52, ken='D4:.75- E4:.25-~ G4:1-~ E4:.75- D4:.25-~ C4:1-~ | D4:.75- C4:.25-~ A3:2-~v r:1')],
    end=S(2, dyn=.48, ken='E4:.75- G4:.25-~ E4:1-~ D4:.75- C4:.25-~ A3:1-~ | A3:4-v'))

mus('HC-MUS-037', 'Nhị và phách nhẹ, dí dỏm, về sau chỉ còn phách', 'WW1', 'Nhị đi nghênh ngang như người cầm thước, phách bắt bẻ; rồi nhị thôi, phách gõ một mình', tags=('hài', 'chủ đề'),
    bpm=104, meter=4, natural=5, rubato=.02, lean=.03,
    voices={'nhi': ('nhi', 0, .1, -13), 'phach': ('phach', -5, -.25, -14), 'nguyet': ('nguyet', -5, -.1, -14)},
    intro=S(2, dyn=.65, phach='o:1 k:.5- k:.5- x:1 r:1 | o:1 k:.5- k:.5- x:1 k:1-'),
    body=[S(4, dyn=.7, nhi='D4:.5 E4:.5~ G4:1 A4:.5 G4:.5~ E4:1 | D4:.5 E4:.5 D4:.5 B3:.5~ D4:2v | G4:.5 A4:.5~ B4:1 A4:.5 B4:.5~ G4:1 | E4:.5 G4:.5 E4:.5 D4:.5~ E4:2v', phach='o:1 k:.5- k:.5- x:1 k:1- | o:1 r:1 x:.5 k:.5- k:1- | o:1 k:.5- k:.5- x:1 k:1- | o:1 r:1 x:1 r:1',
            nguyet='G3:1 D3:1 G3:1 D3:1 | G3:1 D3:1 G3:1 D3:1 | E3:1 B3:1 E3:1 B3:1 | E3:1 B3:1 E3:1 D3:1'),
          S(4, dyn=.76, nhi='B4:.5 A4:.5~ G4:.5 A4:.5~ B4:1 D5:1~ | B4:.5 A4:.5~ G4:.5 E4:.5~ G4:2v | r:1 E4:.5 E4:.5 G4:.5 E4:.5~ D4:1 | r:1 B3:.5 D4:.5 E4:.5 D4:.5~ G4:1', phach='o:1 k:.5- k:.5- x:1 k:1- | o:1 r:1 x:.5 k:.5- k:1- | x:1 r:3 | x:1 r:3',
            nguyet='G3:1 D3:1 G3:1 D3:1 | E3:1 B3:1 E3:1 B3:1 | r:4 | r:3 G3:1'),
          S(2, dyn=.6, nhi='G4:3v E4:1~ | D4:4v', phach='o:1 r:1 x:1- r:1 | o:1 r:3'),
          S(4, dyn=.66, phach='o:1 k:.5- k:.5- x:1 k:1- | o:1 r:1 x:.5 k:.5- k:1- | o:1 k:.5- k:.5- x:1 r:1 | o:1 r:3', nhi='r:4 | r:4 | r:3 D4:1- | r:4'),
          S(2, dyn=.5, phach='o:1- r:1 x:1- r:1 | o:1- r:3')],
    end=S(2, dyn=.48, phach='o:1- r:3 | x:1- r:1 k:1- r:1'))

GUI_1, GUI_2 = 'E4:1 E4:.5 G4:.5~ A4:1 G4:1~ | E4:1 D4:.5~ E4:.5~ B3:2', 'B4:1 A4:.5~ B4:.5~ G4:1 E4:1~ | G4:1 A4:.5~ G4:.5~ E4:2'
mus('HC-MUS-038', 'Bài hát lao động nữ hợp xướng thì thầm, không nhạc cụ', 'WW1', 'Chỉ có giọng người thì thầm, ba bè, chuyền câu từ đầu hàng xuống cuối hàng', tags=('lao động', 'giọng người'),
    bpm=74, meter=4, natural=6, rubato=.02,
    voices={'dau': ('thim', 0, -.45, -10), 'cuoi': ('thim', -2, .45, -9), 'tram': ('ham', -5, 0, -10), 'ca': ('thim', -3, 0, -9)},
    intro=S(2, dyn=.5, dau='E4:1- E4:.5- G4:.5-~ E4:2- | r:4'),
    body=[S(2, dyn=.58, dau=GUI_1), S(2, dyn=.64, dau=GUI_1, cuoi=late(GUI_1, 2)),
          S(2, dyn=.7, dau=GUI_2, cuoi='r:4 | E4:1 D4:1~ B3:2', tram='E3:4 | E3:4'),
          S(2, dyn=.78, dau=GUI_1, cuoi='B3:1 B3:.5 D4:.5~ E4:1 D4:1~ | B3:1 B3:1~ G3:2', tram='E3:2 A3:2~ | E3:4', ca='r:4 | r:2 E5:1- D5:1-~'),
          S(2, dyn=.85, dau=GUI_2, cuoi='G4:1 E4:1~ D4:1 B3:1~ | D4:1 E4:1~ B3:2', tram='E3:2 D3:2~ | G3:2 E3:2~', ca='E4:2 D4:2~ | B3:2 E4:2~'),
          S(2, dyn=.6, dau='r:4 | r:4', cuoi='E4:1 D4:.5~ E4:.5~ B3:2 | r:4', tram='E3:4 | E3:4')],
    end=S(2, dyn=.5, dau='G4:1- A4:.5-~ G4:.5-~ E4:2- | r:4', cuoi='r:2 D4:1- B3:1-~ | E4:4-', tram='A3:2 G3:2~ | E3:4'))

CHUNG = 'D4:1 G4:1 A4:1 | B4:2 A4:1 | G4:1 E4:1 G4:1 | A4:3'
CHUNG_2 = 'B4:1 D5:1 B4:1 | A4:1 B4:.5 A4:.5 G4:1 | E4:1 G4:1 A4:1 | G4:3'
mus('HC-MUS-039', 'Phong cầm Flanders và sáo trúc cùng một giai điệu', 'WW1', 'Điệu ba phách, phong cầm kể trước, sáo kể lại, rồi cùng thổi; dừng ở nốt trước nốt cuối', tags=('chủ đề', 'ấm'),
    bpm=112, meter=3, natural=6, rubato=.03,
    voices={'phong': ('accordion', 0, -.2, -13), 'dem': ('accordion', -8, -.25, -13), 'bass': ('pizz', -8, 0, -15), 'sao': ('sao', -1, .25, -10)},
    intro=S(4, 'G D C G', .6, dem='rock3', bass='root'),
    body=[S(4, 'G Em C D', .7, phong=CHUNG, dem='rock3', bass='root'), S(4, 'G D C G', .72, phong=CHUNG_2, dem='rock3', bass='root'),
          S(4, 'G Em C D', .68, sao=CHUNG, dem='rock3'), S(4, 'Em D C G', .74, sao=CHUNG_2, phong='G4:3 | F#4:3 | E4:3 | D4:3', bass='root'),
          S(4, 'G Em C D', .85, phong=CHUNG, sao='D5:1 G5:1 A5:1 | B5:2 A5:1 | G5:1 E5:1 G5:1 | A5:3v', dem='rock3', bass='root'),
          S(4, 'C G Am D', .8, phong='E4:1 G4:1 C5:1 | B4:2 G4:1 | A4:1 C5:1 B4:1 | A4:3', sao='G5:2 E5:1~ | D5:3v | E5:1 D5:1~ B4:1~ | A4:3v', dem='rock3', bass='root')],
    end=S(4, 'C G D D', .7, phong='E4:1 G4:1 E4:1 | D4:1 G4:1 B4:1 | A4:3 | r:3', sao='G5:1 E5:1~ G5:1 | D5:2 B4:1~ | A4:3v | r:3', dem='E3+G3:1- E3+G3:1- E3+G3:1- | D3+G3:1- D3+G3:1- D3+G3:1- | D3+F#3:3- | r:3', bass='C3:3 | G2:3 | D3:3 | r:3'))

QUAY = 'C5:.5 A4:.5 F4:.5 A4:.5 C5:1 D5:1 | C5:.5 Bb4:.5 A4:.5 G4:.5 A4:1 F4:1 | Bb4:.5 G4:.5 E4:.5 G4:.5 Bb4:1 C5:1 | A4:.5 G4:.5 F4:.5 G4:.5 A4:2'
QUAY_2 = 'F5:1 E5:.5 D5:.5 C5:1 A4:1 | D5:1 C5:.5 Bb4:.5 A4:1 G4:1 | C5:.5 D5:.5 E5:.5 C5:.5 F5:1 A4:1 | G4:.5 A4:.5 G4:.5 E4:.5 F4:2'
UM = 'F3:1 A3+C4:1 C3:1 A3+C4:1 | F3:1 A3+C4:1 C3:1 A3+C4:1 | C3:1 G3+Bb3:1 E3:1 G3+Bb3:1 | F3:1 A3+C4:1 F3:1 A3+C4:1'
UM_2 = 'F3:1 A3+C4:1 C3:1 A3+C4:1 | Bb2:1 F3+Bb3:1 F3:1 A3+C4:1 | C3:1 G3+Bb3:1 F3:1 A3+C4:1 | C3:1 G3+Bb3:1 F3:1 A3+C4:1'
mus('HC-MUS-040', 'Đàn thùng quay tay chơi thiếu nốt', 'WW1', 'Điệu phố hai phách; ống nốt la và mi hỏng, cứ tới đó là hẫng, câu kết mới đủ nốt', tags=('hài', 'đường phố'),
    bpm=126, meter=4, natural=4, rubato=.02, lean=.02,
    voices={'thung': ('thung', 0, .05, -13), 'dem': ('thung', -7, -.1, -13), 'may': ('may', -19, 0, -16)},
    intro=S(2, dyn=.7, dem=lacks('F3:1 A3+C4:1 C3:1 A3+C4:1 | F3:1 A3+C4:1 C3:2', 'A3+C4'), may='k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1-'),
    body=[S(4, dyn=.7, thung=lacks(QUAY, 'A4', 'E5'), dem=UM), S(4, dyn=.7, thung=lacks(QUAY_2, 'A4', 'E5'), dem=UM_2),
          S(4, dyn=.7, thung=lacks('A4:1 A4:.5 Bb4:.5 C5:1 A4:1 | G4:1 G4:.5 A4:.5 Bb4:1 G4:1 | F4:.5 G4:.5 A4:.5 Bb4:.5 C5:.5 D5:.5 E5:.5 C5:.5 | F5:1 C5:1 A4:1 F4:1', 'A4', 'E5'), dem=UM_2.replace('Bb2:1 F3+Bb3:1 F3:1 A3+C4:1', 'C3:1 G3+Bb3:1 E3:1 G3+Bb3:1')),
          S(4, dyn=.7, thung=lacks(QUAY, 'A4', 'E5', 'C5'), dem=lacks(UM, 'C3', 'E3'), may='r:12 | k:1- k:1- k:1- k:1-')],
    end=S(4, dyn=.72, thung=QUAY_2, dem=UM_2))
