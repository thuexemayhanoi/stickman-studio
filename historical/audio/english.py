"""Lồng tiếng Anh offline (Kokoro) và khẩu hình tiếng Anh. Phim tiếng Anh dùng mã giọng EN-xx, không tính vào 1.320 mã HC.

Câu -> Kokoro đọc và báo thời điểm từng âm vị -> dress() của tts.py (cao độ, tuổi, hơi, EQ) -> khẩu hình đặt đúng thời điểm ấy.
Whisper nghe lại từng khối gần 27 giây để tính sai lệch; khối nào lệch nhiều thì nghe lại từng câu.
"""
import difflib
import os
import re
import subprocess
from pathlib import Path

import numpy as np

from ..english.numbers import spell

VENV = Path(os.environ.get('KOKORO_HOME', Path.home() / '.kokoro')) / 'venv/bin/python'
US, GB = 'en-us', 'en-gb'
OLD = (('low', 220, -3., .7), ('peak', 1100, 2.5, 1.), ('peak', 2700, 2., 1.))
KID = (('hp', 170), ('low', 260, -3., .7))


def _v(voice, desc, lang=GB, speed=1., pitch=0., formant=0., age=0., breath=0., eq=(('hp', 80),), space='room'):
    return dict(voice=voice, desc=desc, lang=lang, speed=speed, pitch=pitch, formant=formant, age=age, breath=breath, eq=list(eq), space=space)


VOICES = {
    'EN-01': _v('bm_george', 'NARRATOR of every film. Male, British, calm, warm. Never give it to a character.', speed=.96),
    'EN-02': _v('am_michael', 'Man, about 25-35, plain, thoughtful', US, .97),
    'EN-03': _v('am_fenrir', 'Man, about 30, lively, bold, jokes', US, 1.02),
    'EN-04': _v('am_puck', 'Man, about 20, quick, hopeful', US, 1.03, pitch=.6),
    'EN-05': _v('bm_fable', 'Man, about 40, educated, dry', GB, .98),
    'EN-06': _v('bm_lewis', 'Man, about 45, deep, tired, careful', GB, .96),
    'EN-07': _v('am_onyx', 'Man, about 50, very deep, slow, authority', US, .95),
    'EN-08': _v('am_echo', 'Man, about 35, flat, official', US, 1.),
    'EN-09': _v('am_eric', 'Man, about 40, friendly, practical', US, .99),
    'EN-10': _v('bm_daniel', 'Man, about 30, precise, formal', GB, 1.),
    'EN-11': _v('am_liam', 'Boy, about 16, eager', US, 1.03, pitch=1.6, formant=1.2),
    'EN-12': _v('am_adam', 'Man, about 35, rough, blunt', US, .98),
    'EN-13': _v('bm_lewis', 'Old man, 70+, hoarse, sly humour', GB, .90, pitch=1.2, formant=.8, age=.55, breath=.18, eq=OLD),
    'EN-14': _v('am_santa', 'Old man, 65+, deep, gentle', US, .95, age=.35, breath=.10, eq=OLD),
    'EN-15': _v('bm_fable', 'Old man, 65+, sharp, scholarly', GB, .92, pitch=1.6, formant=1.8, age=.45, breath=.08, eq=OLD),
    'EN-16': _v('am_eric', 'Old man, 60+, grumbling, kind underneath', US, .92, pitch=-1.6, formant=-1., age=.45, breath=.16, eq=OLD),
    'EN-17': _v('af_heart', 'Woman, about 25-30, warm, clear. Best quality voice', US, .97),
    'EN-18': _v('af_bella', 'Woman, about 30, strong, quick', US, .98),
    'EN-19': _v('bf_emma', 'Woman, about 35, British, composed', GB, .97),
    'EN-20': _v('bf_isabella', 'Woman, about 25, British, light', GB, .98),
    'EN-21': _v('af_kore', 'Woman, about 40, firm, practical', US, .96),
    'EN-22': _v('af_sarah', 'Woman, about 30, soft, sad', US, .94),
    'EN-23': _v('af_nicole', 'Woman, whispering, close, secretive', US, 1.02),
    'EN-24': _v('af_aoede', 'Woman, about 20, bright', US, 1.),
    'EN-25': _v('af_nova', 'Woman, about 45, low, dry humour', US, .97, pitch=-1.4, formant=-.8),
    'EN-26': _v('bf_emma', 'Old woman, 70+, gentle, small laugh in the voice', GB, .90, pitch=.8, formant=.6, age=.50, breath=.20, eq=OLD),
    'EN-27': _v('af_kore', 'Old woman, 60+, sharp tongue, soft heart', US, .94, pitch=-1.8, formant=-1., age=.45, breath=.10, eq=OLD),
    'EN-28': _v('af_sky', 'Girl, about 9, curious', US, 1.02, pitch=2.6, formant=2.2, eq=KID),
    'EN-29': _v('af_jessica', 'Boy, about 9, talks like a lawyer', US, 1.04, pitch=1.6, formant=1.8, eq=KID),
    'EN-30': _v('af_alloy', 'Girl, about 13, serious', US, 1., pitch=1.8, formant=1.4, eq=KID),
    'EN-31': _v('bf_lily', 'Woman, about 50, British, brisk', GB, 1., pitch=-1.6, formant=-1.),
    'EN-32': _v('af_river', 'Woman or youth, neutral, low key', US, .98),
    'EN-33': _v('bf_alice', 'Girl or young woman, 16, British, polite', GB, 1., pitch=1., formant=.8),
}


class Reader:
    """Tiến trình Kokoro giữ sống giữa các câu; cùng giao diện ask() với tts.Worker."""

    def __init__(self, log):
        if not VENV.exists():
            raise RuntimeError(f'chưa cài Kokoro ở {VENV}, xem docs/ENGLISH.md')
        self.log = open(log, 'a')
        env = dict(os.environ, OMP_NUM_THREADS=os.environ.get('HC_AUDIO_THREADS', '2'))
        self.p = subprocess.Popen([str(VENV), str(Path(__file__).with_name('tts_worker_en.py'))], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.log, text=True, env=env)


# ── khẩu hình ────────────────────────────────────────────────
SHAPE = {**dict.fromkeys('mbp', 'M'), **dict.fromkeys('fv', 'F'), **dict.fromkeys('θðlntdɾT', 'L'), **dict.fromkeys('szʃʒʧʤkɡgŋhɹrjʔçx', 'K'), 'w': 'U',
         **dict.fromkeys('iɪeɛæᵻyø', 'E'), **dict.fromkeys('ɑaʌɐAI', 'A'), **dict.fromkeys('ɔɒoOWY', 'O'), **dict.fromkeys('uʊ', 'U'), **dict.fromkeys('əɚɜᵊ', 'K')}


def voiced(x, sr, floor=-46.):
    """Lúc bắt đầu và lúc dứt tiếng, giây."""
    n = int(.01 * sr)
    k = len(x) // n
    lev = 10 * np.log10(np.mean(np.asarray(x[:k * n], float).reshape(k, n) ** 2, axis=1) + 1e-12)
    on = np.flatnonzero(lev > max(floor, lev.max() - 45))
    return (on[0] * .01, (on[-1] + 1) * .01) if len(on) else (0., len(x) / sr)


def retime(timing, src, dst):
    """Thời điểm âm vị trong tiếng gốc -> trong tiếng đã xử lý (cắt mép, đổi tốc độ): nối hai điểm đầu và cuối tiếng."""
    r = (dst[1] - dst[0]) / max(.05, src[1] - src[0])
    return [[p, dst[0] + (a - src[0]) * r, dst[0] + (b - src[0]) * r] for p, a, b in timing]


def shapes(timing):
    """[[t0, t1, hình miệng]] từ dãy âm vị. Dấu nhấn và ː nhập vào âm bên cạnh, dấu câu và khoảng nghỉ là im."""
    out, lead = [], None
    for p, a, b in timing:
        if p in 'ˈˌ':
            lead = a if lead is None else lead
        elif p == 'ː' and out:
            out[-1][1] = b
        elif p in SHAPE:
            s = SHAPE[p]
            a, lead = lead if lead is not None else a, None
            if out and out[-1][2] == s and a - out[-1][1] < .02:
                out[-1][1] = b
            else:
                out.append([a, b, s])
        elif p == ' ' and out and b - a < .12:              # nối chữ trong một hơi: miệng không ngậm lại
            out[-1][1] = b
    return [[round(max(0., a), 3), round(b, 3), s] for a, b, s in out if b - a > .004]


def bare(w):
    return re.sub(r'[^a-z0-9]', '', w.lower())


def spans(phones, timing, dur):
    """Mốc từng chữ: dò âm vị đọc rời của từng chữ trên dãy âm vị đọc liền (espeak hay nối "in the" thành một cụm)."""
    said = [(p, a, b) for p, a, b in timing if p in SHAPE]
    want, owner = [], []
    for n, (_, ph) in enumerate(phones):
        for c in ph:
            if c in SHAPE:
                want.append(c)
                owner.append(n)
    marks = [None] * len(phones)
    for i, j, size in difflib.SequenceMatcher(None, want, [p for p, _, _ in said], autojunk=False).get_matching_blocks():
        for q in range(size):
            _, a, b = said[j + q]
            m = marks[owner[i + q]]
            marks[owner[i + q]] = [a, b] if m is None else [min(m[0], a), max(m[1], b)]
    n = 0
    while n < len(marks):                                   # chữ không dò được: chia đều chỗ trống giữa hai chữ bên cạnh
        if marks[n]:
            n += 1
            continue
        e = n
        while e < len(marks) and not marks[e]:
            e += 1
        a, b = marks[n - 1][1] if n else .02, marks[e][0] if e < len(marks) else dur - .05
        step = max(.04, (b - a) / (e - n))
        for q in range(n, e):
            marks[q] = [a + step * (q - n), a + step * (q - n + 1)]
        n = e
    for p, q in zip(marks, marks[1:]):
        q[0] = max(q[0], p[0] + .03)
        p[1] = max(min(p[1], q[0]), p[0] + .03)
        q[1] = max(q[1], q[0] + .03)
    return [[round(max(0., a), 3), round(min(dur, b), 3), w] for (a, b), (w, _) in zip(marks, phones)]


TITLES = {'Mr.': 'Mister', 'Mrs.': 'Missus', 'Dr.': 'Doctor', 'St.': 'Saint'}


def spoken(line):
    """Lời đưa cho máy đọc: số thành chữ, phụ đề vẫn giữ số."""
    text = line.get('say') or line['text']
    for a, b in TITLES.items():
        text = text.replace(a, b)
    text = text.replace('’', "'").replace('…', '...').replace('—', ', ').replace('–', ', ')
    return spell(' '.join(text.split()))


def sidecar(text, phones, timing, dur):
    words = spans(phones, timing, dur)
    return dict(lang='en', text=text, norm=None, words=words, spans=words, shapes=shapes(timing))
