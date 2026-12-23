"""Lồng tiếng Việt offline cho cả lô câu.

    synth([{'key','speaker','vox':'HC-VOX-002','text','tone'?}], outdir)
      -> {key: {'wav','dur','voice','vox','space','sha','lufs','cer','heard','seed','cached'}}

wav: 48 kHz đơn 24 bit, tiếng khô đã qua cao độ/tốc độ/EQ của hồ sơ, cắt lặng, cân mức từng câu.
Không gian không in vào wav; bản trộn áp theo `space`. Cạnh mỗi wav có `<wav>.align.json` cho lipsync.
Model nạp một lần cho cả lô (tiến trình phụ trong venv VieNeu), kết quả lưu đệm theo nội dung + hồ sơ.
"""
import atexit
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal

from historical.core import registry
from . import dsp, english

SR = 48000
REPO = Path(__file__).resolve().parents[2]
CACHE = Path(os.environ.get('HC_CACHE', REPO / 'out/hc_cache')) / 'tts'
HOME = Path(os.environ.get('VIENEU_TTS_HOME', Path.home() / '.vieneu-tts'))
LEVEL = -20.                    # LUFS mỗi câu trước khi trộn
REV = 6                         # đổi khi đổi cách xử lý, bộ đệm cũ tự hết hiệu lực
CER_FAIL, CER_DOUBT = .30, .15    # trên mức nghi ngờ thì đọc lại một lần rồi lấy bản rõ hơn
# Tên riêng nước ngoài: cách đọc cho model. Câu có thể ghi đè bằng khóa 'say'.
LEXICON = {'Jeanne': 'Gian', 'Marseille': 'Mác xây', 'Paris': 'Pa ri', 'Toulouse': 'Tu lu', 'Bordeaux': 'Bóc đô',
           'Bergerac': 'Béc giơ rắc', 'Saint': 'Xanh', 'Monsieur': 'Mơ xi ơ', 'Merci': 'Méc xi', 'Bonjour': 'Bông gia',
           'Annam': 'An Nam', 'Verdun': 'Véc đoong', 'Somme': 'Xom'}

# tone: nhân tốc độ, cộng nửa cung, cộng dB, nhiệt độ, nhãn cảm xúc đứng đầu câu, tỉ lệ thì thầm, EQ thêm
TONES = {
    'khẽ': dict(speed=.95, gain=-3.5, eq=[('high', 4500, -2., .7)], breath=.10),
    'thì thầm': dict(speed=.94, gain=-6., whisper=.72),
    'buồn': dict(speed=.91, pitch=-.4, gain=-1.5, temperature=-.05),
    'gấp': dict(speed=1.09, pitch=.4, gain=1.),
    'gọi to': dict(speed=.98, pitch=.9, gain=3., eq=[('peak', 2600, 3.5, .9), ('low', 200, -3., .7)]),
    'cười': dict(tag='[cười] ', temperature=.05),
    'thở dài': dict(tag='[thở dài] ', speed=.95, gain=-1.),
    'hắng giọng': dict(tag='[hắng giọng] '),
}
ALIAS = {'soft': 'khẽ', 'quiet': 'khẽ', 'whisper': 'thì thầm', 'sad': 'buồn', 'urgent': 'gấp', 'tense': 'gấp',
         'loud': 'gọi to', 'shout': 'gọi to', 'laugh': 'cười', 'sigh': 'thở dài', 'cough': 'hắng giọng',
         None: None, '': None, 'thường': None, 'neutral': None, 'normal': None}


class Worker:
    """Tiến trình VieNeu + whisper, giữ sống giữa các câu."""

    def __init__(self, precision='int8'):
        py = HOME / 'venv/bin/python'
        if not py.exists():
            raise RuntimeError(f'chưa cài VieNeu-TTS ở {HOME}')
        env = dict(os.environ, OMP_NUM_THREADS=os.environ.get('HC_AUDIO_THREADS', '2'))
        self.log = open(CACHE / 'worker.log', 'a')
        self.p = subprocess.Popen([str(py), str(Path(__file__).with_name('tts_worker.py')), precision],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.log, text=True, env=env)

    def ask(self, **job):
        self.p.stdin.write(json.dumps(job, ensure_ascii=False) + '\n')
        self.p.stdin.flush()
        line = self.p.stdout.readline()
        if not line:
            raise RuntimeError(f'tiến trình giọng chết, xem {CACHE}/worker.log')
        res = json.loads(line)
        if not res.pop('ok'):
            raise RuntimeError(res['error'])
        return res

    def close(self):
        if self.p.poll() is None:
            self.p.stdin.close()
            self.p.wait(timeout=20)
        self.log.close()


_workers = {}


def worker(precision='int8'):
    w = _workers.get(precision)
    if w is None or w.p.poll() is not None:
        CACHE.mkdir(parents=True, exist_ok=True)
        w = _workers[precision] = Worker(precision)
        atexit.register(w.close)
    return w


# ── xử lý tiếng ──────────────────────────────────────────────
def trim(x, head=.04, tail=.11, floor=-46.):
    n = int(.01 * SR)
    k = len(x) // n
    lev = 10 * np.log10(np.mean(x[:k * n].reshape(k, n) ** 2, axis=1) + 1e-12)
    on = np.flatnonzero(lev > max(floor, lev.max() - 45))
    if not len(on):
        return x
    return x[max(0, on[0] * n - int(head * SR)):min(len(x), (on[-1] + 1) * n + int(tail * SR))]


def rubber(x, tempo=1., pitch=0., formant=0.):
    """Đổi tốc độ, cao độ và cộng hưởng ống thanh độc lập (nửa cung)."""
    steps = []
    if abs(formant) > .01:
        steps.append(f'rubberband=pitch={2 ** (formant / 12):.6f}:tempo={tempo:.5f}:pitchq=quality:formant=shifted')
        tempo = 1.
    if abs(pitch - formant) > .01 or abs(tempo - 1) > .002:
        steps.append(f'rubberband=pitch={2 ** ((pitch - formant) / 12):.6f}:tempo={tempo:.5f}'
                     ':pitchq=quality:formant=preserved')
    if not steps:
        return x
    x = np.pad(x, int(.2 * SR))                             # rubberband làm mờ mép: chừa lặng, cắt lại sau
    raw = ['-f', 'f32le', '-ar', str(SR), '-ac', '1']
    p = subprocess.run(['ffmpeg', '-v', 'error', *raw, '-i', 'pipe:0', '-af', ','.join(steps), *raw, 'pipe:1'],
                       input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).astype(np.float64)


def breathy(x, amount, rng):
    """Trộn lớp hơi: giữ đường bao phổ của lời, thay nguồn rung bằng nhiễu."""
    n = 1024
    _, _, z = signal.stft(x, SR, nperseg=n, noverlap=n * 3 // 4)
    mag = signal.convolve2d(np.abs(z), np.hanning(13)[:, None] / np.hanning(13).sum(), 'same')
    f = np.fft.rfftfreq(n, 1 / SR)[:, None]
    mag = mag * np.clip((f / 1200) ** .8, .05, 1.6) * (f < 11000)
    _, air = signal.istft(mag * np.exp(2j * np.pi * rng.random(z.shape)), SR, nperseg=n, noverlap=n * 3 // 4)
    air = np.pad(air, (0, max(0, len(x) - len(air))))[:len(x)]
    air *= np.sqrt(np.mean(x ** 2) / (np.mean(air ** 2) + 1e-12))
    return x * np.cos(amount * np.pi / 2) + air * np.sin(amount * np.pi / 2) * .8


def tremble(x, amount, rng):
    """Giọng già: run chậm 4–6 Hz ở cao độ và âm lượng, không đều."""
    n = len(x)
    t = np.arange(n) / SR
    rate = 5.1 + .7 * dsp.wander(rng, n, 1.5)
    phase = 2 * np.pi * np.cumsum(rate) / SR
    deep = np.clip(.6 + .5 * dsp.wander(rng, n, 1.2), .1, 1.3) * amount
    shift = (np.sin(phase) * .00042 + dsp.wander(rng, n, 9) * .00010) * deep      # giây
    y = np.interp(t + shift, t, x)
    return y * (1 + .16 * deep * np.sin(phase + .9))


def dress(raw, prof, tone, seed):
    """Từ tiếng model trả ra tới tiếng nhân vật."""
    rng = np.random.default_rng(seed)
    x = trim(raw.astype(np.float64))
    x = rubber(x, prof['speed'] * tone.get('speed', 1.), prof['pitch'] + tone.get('pitch', 0.), prof['formant'])
    x = trim(x, .06, .13)
    if prof['age']:
        x = tremble(x, prof['age'], rng)
    air = min(1., prof['breath'] + tone.get('breath', 0.))
    if tone.get('whisper'):
        air = tone['whisper']
    if air:
        x = breathy(x, air, rng)
    x = dsp.eq(x, list(prof['eq']) + list(tone.get('eq', [])))
    x = dsp.compress(x * dsp.undb(-20 - dsp.lufs(x)), thresh=-20, ratio=2.2)
    x = trim(x)
    x *= dsp.undb(LEVEL + tone.get('gain', 0.) - dsp.lufs(x))
    top = np.max(np.abs(x))
    if top > .7:                                            # đỉnh lẻ: ghìm mềm, không cắt vuông
        x = np.where(np.abs(x) > .5, np.sign(x) * (.5 + .22 * np.tanh((np.abs(x) - .5) / .22)), x)
    return dsp.fade(x, .012, .04)


# ── kiểm và đệm ──────────────────────────────────────────────
def plain(text):
    return re.sub(r'[\W_]+', '', unicodedata.normalize('NFC', text.lower()))


def cer(ref, hyp):
    a, b = plain(ref), plain(hyp)
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1] / max(1, len(a))


def faults(x, text, prof, tone):
    """Lỗi thấy được bằng số, đủ để sinh lại."""
    if not len(x) or not np.isfinite(x).all():
        return ['rỗng hoặc NaN']
    from .lipsync import words
    n, dur = len(words(text)), len(x) / SR
    rate = n / dur / (prof['speed'] * tone.get('speed', 1.))
    out = []
    if n >= 4 and not 1.8 <= rate <= 8.5:
        out.append(f'tốc độ {rate:.1f} âm tiết/giây')
    if n < 4 and dur > 1.2 + n * 1.0:
        out.append(f'{n} chữ mà dài {dur:.1f}s')
    k = int(.02 * SR)
    lev = 10 * np.log10(np.mean(x[:len(x) // k * k].reshape(-1, k) ** 2, axis=1) + 1e-12)
    run = longest = 0
    for v in lev < lev.max() - 42:
        run = run + 1 if v else 0
        longest = max(longest, run)
    if longest * .02 > 1.5:
        out.append(f'hở giữa câu {longest * .02:.1f}s')
    return out


def spoken(line):
    text = line.get('say') or line['text']
    for a, b in LEXICON.items():
        text = re.sub(rf'\b{a}\b', b, text)
    return unicodedata.normalize('NFC', ' '.join(text.split()))


def _save(path, write):
    tmp = path.with_name(f'.{os.getpid()}-{path.name}')
    write(tmp)
    os.replace(tmp, path)


def one_en(line, *, seed=11):
    """Một câu tiếng Anh: Kokoro đọc, cùng dây xử lý tiếng, khẩu hình theo thời điểm âm vị của model. Kokoro không ngẫu nhiên nên không có đọc lại; listen_en() nghe kiểm sau."""
    prof = english.VOICES[line['vox']]
    name = ALIAS.get(line.get('tone'), line.get('tone'))
    if name is not None and name not in TONES:
        raise ValueError(f"{line['key']}: tone lạ {name!r}, có {sorted(ALIAS, key=str)}")
    tone = {k: v for k, v in TONES.get(name, {}).items() if k != 'tag'}
    text = english.spoken(line)
    sig = json.dumps(['en', REV, 2, seed, text, prof, tone], ensure_ascii=False, sort_keys=True)
    h = hashlib.sha256(sig.encode()).hexdigest()[:20]
    CACHE.mkdir(parents=True, exist_ok=True)
    wav, js = CACHE / f'{h}.wav', CACHE / f'{h}.json'
    if wav.exists() and js.exists():
        return wav, dict(json.loads(js.read_text('utf-8')), cached=True)
    if 'en' not in _workers or _workers['en'].p.poll() is not None:
        _workers['en'] = type('Kokoro', (english.Reader,), dict(ask=Worker.ask, close=Worker.close))(CACHE / 'worker_en.log')
        atexit.register(_workers['en'].close)
    raw_path = CACHE / f'.raw-{os.getpid()}.wav'
    res = _workers['en'].ask(op='tts', text=text, voice=prof['voice'], speed=1., lang=prof['lang'], out=str(raw_path))
    x, sr = sf.read(raw_path)
    src = english.voiced(x, sr)
    x = dress(signal.resample_poly(x, SR, sr), prof, tone, int(h[:6], 16))
    raw_path.unlink(missing_ok=True)
    _save(wav, lambda p: sf.write(p, x, SR, subtype='PCM_24', format='WAV'))
    dur = len(x) / SR
    meta = dict(vox=line['vox'], voice=prof['voice'], space=prof['space'], tone=name, text=text, seed=seed, dur=round(dur, 4), lufs=round(dsp.lufs(x), 2), cer=None, heard=None, issues=[])
    meta['side'] = english.sidecar(line['text'], res['phones'], english.retime(res['timing'], src, english.voiced(x, SR)), dur)
    meta['sha'] = hashlib.sha256(wav.read_bytes()).hexdigest()
    _save(js, lambda p: p.write_text(json.dumps(meta, ensure_ascii=False), 'utf-8'))
    return wav, dict(meta, cached=False)


def listen_en(wavs):
    """Whisper nghe kiểm các tệp chưa kiểm, ghép thành khối dưới 27 giây; khối lệch quá .10 thì nghe lại từng câu để chỉ đúng câu hỏng."""
    todo, blocks = [], []
    for w in dict.fromkeys(wavs):
        meta = json.loads(w.with_suffix('.json').read_text('utf-8'))
        if meta['cer'] is None:
            todo.append((w, meta))
    size = 99.
    for w, meta in todo:
        if size + meta['dur'] + .5 > 27.:
            blocks.append([])
            size = 0.
        blocks[-1].append((w, meta))
        size += meta['dur'] + .5
    raw = CACHE / f'.ear-{os.getpid()}.wav'
    while blocks:
        block = blocks.pop(0)
        x = np.concatenate([np.pad(sf.read(w)[0], (0, SR // 2)) for w, _ in block])
        sf.write(raw, x, SR, subtype='PCM_16')
        text = ' '.join(m['text'] for _, m in block)
        heard = worker('int8').ask(op='asr', wav=str(raw), text=text, lang='en', align=False)['heard']
        off = round(cer(text, english.spell(heard)), 3)
        if off > .10 and len(block) > 1:
            blocks = [[q] for q in block] + blocks
            continue
        for w, meta in block:
            meta.update(heard=heard, cer=off, issues=[f'CER {off:.2f}'] if off > CER_FAIL and len(plain(text)) > 12 else [])
            _save(w.with_suffix('.json'), lambda p: p.write_text(json.dumps(meta, ensure_ascii=False), 'utf-8'))
    raw.unlink(missing_ok=True)


def one(line, *, asr=True, precision='int8', retries=2, seed=11):
    """Một câu -> (đường dẫn wav trong bộ đệm, siêu dữ liệu)."""
    if line['vox'].startswith('EN-'):
        return one_en(line, seed=seed)
    prof = registry.get(line['vox'])()
    name = line.get('tone')
    name = ALIAS[name] if name in ALIAS else name
    if name is not None and name not in TONES:
        raise ValueError(f"{line['key']}: tone lạ {name!r}, có {sorted(TONES)}")
    tone = TONES.get(name, {})
    text = spoken(line)
    bare = re.sub(r'\[[^\]]*\]', ' ', text)              # nhãn [cười] không phải lời
    sig = json.dumps([REV, precision, seed, line.get('take', 0), text, prof, name, tone], ensure_ascii=False,
                     sort_keys=True)
    h = hashlib.sha256(sig.encode()).hexdigest()[:20]
    CACHE.mkdir(parents=True, exist_ok=True)
    wav, js = CACHE / f'{h}.wav', CACHE / f'{h}.json'
    if wav.exists() and js.exists():
        meta = json.loads(js.read_text('utf-8'))
        if not asr or meta.get('cer') is not None:
            return wav, dict(meta, cached=True)
    best = None
    eng = worker(precision)
    raw_path = CACHE / f'.raw-{os.getpid()}.wav'
    for attempt in range(retries + 1):
        s = (int(h[:6], 16) + seed * 1009 + 7919 * (attempt + 10 * line.get('take', 0))) % 2 ** 31
        eng.ask(op='tts', text=tone.get('tag', '') + text, voice=prof['voice'], seed=s, out=str(raw_path),
                temperature=prof['temperature'] + tone.get('temperature', 0.), accent=prof['accent'])
        x = dress(sf.read(raw_path)[0], prof, tone, s)
        bad = faults(x, text, prof, tone)
        meta = dict(vox=line['vox'], voice=prof['voice'], space=prof['space'], tone=name, text=text, seed=s,
                    dur=round(len(x) / SR, 4), lufs=round(dsp.lufs(x), 2), cer=None, heard=None, words=[], norm=None)
        tmp = CACHE / f'.dress-{os.getpid()}.wav'
        sf.write(tmp, x, SR, subtype='PCM_24')
        if asr and not bad:
            ear = eng.ask(op='asr', wav=str(tmp), text=bare)
            meta.update(heard=ear['heard'], cer=round(cer(ear['norm'], ear['heard_norm']), 3), words=ear['words'],
                        norm=ear['norm'])
            limit = (CER_FAIL if attempt else CER_DOUBT) + (.12 if prof['accent'] or tone.get('whisper') else 0)
            # câu một hai chữ whisper hay đoán sai, chỉ ghi lại chứ không coi là lỗi
            if meta['cer'] > limit and len(plain(text)) > 12:
                bad.append(f"CER {meta['cer']:.2f}")
        meta['issues'] = [b for b in bad if not b.startswith('CER') or meta['cer'] > CER_FAIL]
        rank = (len([b for b in bad if not b.startswith('CER')]), meta['cer'] or 0)
        if best is None or rank < best[0]:
            best = (rank, x, meta)
        if not bad:
            break
        print(f"  thử lại {line['key']}: {'; '.join(bad)}", file=sys.stderr, flush=True)
    raw_path.unlink(missing_ok=True)
    (CACHE / f'.dress-{os.getpid()}.wav').unlink(missing_ok=True)
    _, x, meta = best
    _save(wav, lambda p: sf.write(p, x, SR, subtype='PCM_24', format='WAV'))
    meta['sha'] = hashlib.sha256(wav.read_bytes()).hexdigest()
    _save(js, lambda p: p.write_text(json.dumps(meta, ensure_ascii=False), 'utf-8'))
    return wav, dict(meta, cached=False)


def synth(lines, outdir, *, asr=True, precision='int8', retries=2, seed=11):
    """Đọc cả lô. asr=False nhanh gấp đôi nhưng mất CER và mốc căn chữ (lipsync vẫn chạy được)."""
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    keys = [ln['key'] for ln in lines]
    if len(set(keys)) != len(keys):
        raise ValueError('trùng key trong lô thoại')
    res = {}
    if asr:
        listen_en([one_en(ln, seed=seed)[0] for ln in lines if ln['vox'] in english.VOICES])
    for ln in lines:
        src, meta = one(ln, asr=asr, precision=precision, retries=retries, seed=seed)
        dst = outdir / f"{ln['key']}.wav"
        shutil.copyfile(src, dst)
        side = meta.pop('side', None)
        Path(f'{dst}.align.json').write_text(
            json.dumps(dict(side, text=ln['text']) if side else {'text': ln['text'], 'norm': meta.get('norm') or meta['text'], 'words': meta['words']},
                       ensure_ascii=False), 'utf-8')
        res[ln['key']] = {'wav': str(dst), 'speaker': ln.get('speaker'),
                          **{k: v for k, v in meta.items() if k not in ('words', 'norm')}, 'text': ln['text']}
    return res
