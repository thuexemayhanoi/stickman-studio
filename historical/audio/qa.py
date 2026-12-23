"""Kiểm lô âm thanh, xuất preview và biên nhận.

    python -m historical.audio.qa vox|sfx|mus <số lô> [--no-preview]

Viết historical/previews/<nhóm>/<ID>.ogg và historical/qa/evidence/<NHÓM>-batch_NN.json.
Đây là kiểm bằng số. Không thay cho người nghe: biên nhận luôn ghi human_listen = "chưa duyệt".
"""
import argparse
import hashlib
import importlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy import signal

from historical.core import registry
from . import dsp

SR = dsp.SR
ROOT = registry.ROOT
MAX_PREVIEW = {'vox': 6., 'sfx': 6., 'mus': 15.}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(x, sr=SR):
    """Vân âm: phổ mel trung bình, độ dao động từng dải, phổ điều biến của đường bao, độ tập trung năng lượng."""
    x = dsp.mono(np.asarray(x, np.float64))
    n = 4096
    if len(x) < n * 2:
        x = np.pad(x, (0, n * 2 - len(x)))
    f, _, p = signal.spectrogram(x, sr, nperseg=n, noverlap=n // 2, scaling='spectrum')
    edges = np.geomspace(35, 16000, 41)
    mel = np.stack([p[(f >= a) & (f < max(b, a + 12))].sum(axis=0) for a, b in zip(edges, edges[1:])])
    total = mel.sum(axis=0)
    live = mel[:, total > total.max() * 1e-5]
    mean = 10 * np.log10(live.mean(axis=1) + 1e-14)
    mean = np.maximum(mean - mean.max(), -60)
    move = np.clip(np.std(10 * np.log10(live + 1e-12), axis=1), 0, 20)
    env = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')[::480] + 1e-14)
    env = env / env.max()
    spec = np.abs(np.fft.rfft(env - env.mean(), 4096)) ** 2
    rate = np.fft.rfftfreq(4096, .01)
    bands = [.1, .5, 1, 2, 4, 7, 12, 20, 45]
    mod = np.array([spec[(rate >= a) & (rate < b)].sum() for a, b in zip(bands, bands[1:])])
    mod = 10 * np.log10(mod / (len(env) ** 1.0) + 1e-6)
    crest = 20 * np.log10(1 / (np.sqrt(np.mean(env ** 2)) + 1e-9))
    return np.concatenate([mean, move, mod, [crest, 6 * np.log2(len(x) / sr)]])


def distance(a, b):
    """Khoảng cách RMS theo dB giữa hai vân âm. Dưới ~2 là gần như cùng một món."""
    return float(np.sqrt(np.mean((a - b) ** 2)))


def measure(x, sr=SR):
    x = np.asarray(x, np.float64)
    m = dsp.mono(x)
    return {'dur': round(len(x) / sr, 3), 'channels': 1 if x.ndim == 1 else x.shape[1],
            'peak_dbfs': round(float(dsp.db(np.max(np.abs(x)))), 2), 'lufs': round(dsp.lufs(x), 2),
            'rms_dbfs': round(dsp.rms_db(m), 2), 'dc': round(float(np.max(np.abs(np.mean(x, axis=0)))), 6),
            'finite': bool(np.isfinite(x).all()),
            'edge_dbfs': [round(float(dsp.db(np.max(np.abs(x[:24])))), 1), round(float(dsp.db(np.max(np.abs(x[-24:])))), 1)]}


def seam(x):
    """Chỗ nối vòng lặp: bước nhảy mẫu so với bước nhảy thường gặp, và chênh mức hai bên (dB)."""
    m = dsp.mono(np.asarray(x, np.float64))
    usual = np.percentile(np.abs(np.diff(m)), 99.5) + 1e-9
    k = int(.25 * SR)
    a, b = dsp.rms_db(m[-k:]), dsp.rms_db(m[:k])
    seg = [dsp.rms_db(m[i:i + k]) for i in range(0, len(m) - k, k)]
    return {'jump_ratio': round(float(abs(m[0] - m[-1]) / usual), 2), 'level_step_db': round(b - a, 2),
            'usual_step_db': round(float(np.percentile(np.abs(np.diff(seg)), 90)), 2)}


def preview(x, path, kind):
    cap = MAX_PREVIEW[kind]
    y = np.asarray(x, np.float64)
    if len(y) > cap * SR:
        y = dsp.fade(y[:int(cap * SR)], .01, .6 if kind == 'mus' else .3)
    top = np.max(np.abs(y))
    if top > .89:
        y = y * .89 / top
    path.parent.mkdir(parents=True, exist_ok=True)
    ch = 1 if y.ndim == 1 else 2
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', 'pipe:0',
                    '-c:a', 'libopus', '-b:a', '64k', '-map_metadata', '-1', '-fflags', '+bitexact',
                    '-metadata', 'license=' + registry.LICENSE, str(path)],
                   input=y.astype(np.float32).tobytes(), check=True)


def nearest(ids, prints):
    out = {}
    for i in ids:
        d = sorted((distance(prints[i], prints[j]), j) for j in prints if j != i)
        out[i] = {'id': d[0][1], 'db': round(d[0][0], 2)} if d else None
    return out


def judge(kind, m, meta):
    bad = []
    if not m['finite']:
        bad.append('NaN')
    if m['peak_dbfs'] > -.9:
        bad.append(f"đỉnh {m['peak_dbfs']} dBFS")
    if m['dc'] > .002:
        bad.append(f"DC {m['dc']}")
    if m['lufs'] < -45:
        bad.append(f"quá nhỏ {m['lufs']} LUFS")
    if not meta.get('loop') and max(m['edge_dbfs']) > -40:
        bad.append('đầu hoặc cuối bị cắt cụt')
    if meta.get('loop') and kind == 'sfx':
        s = m['seam']
        if s['jump_ratio'] > 3 or abs(s['level_step_db']) > max(3., 2 * s['usual_step_db']):
            bad.append(f'mối nối vòng lặp {s}')
    if m.get('nearest') and m['nearest']['db'] < 2.0:
        bad.append(f"quá giống {m['nearest']}")
    return bad


def run_vox(ids, make_preview):
    from . import lipsync, tts
    import soundfile as sf
    A = {i: registry.get(i) for i in ids}
    out = ROOT.parent / 'out/hc_cache/vox_preview'
    every = [i for i, a in registry.load_all().items() if a.kind == 'VOX']
    got = tts.synth([{'key': i, 'speaker': registry.get(i).name, 'vox': i, 'text': registry.get(i).meta['line']}
                     for i in every], out)
    eng = tts.worker()
    emb = {i: np.array(eng.ask(op='spk', wav=got[i]['wav'])['emb']) for i in every}
    rows = {}
    for i, a in A.items():
        x = sf.read(got[i]['wav'])[0]
        m = measure(x)
        lip = lipsync.score(lipsync.track(got[i]['wav'], a.meta['line']), got[i]['wav'])
        near = max((float(emb[i] @ emb[j]), j) for j in every if j != i)
        film = max((float(emb[i] @ emb[j]), j) for j in every if j != i and together(i, j))
        m.update(voice=got[i]['voice'], f0_hz=pitch_of(x), syl_per_s=round(len(lipsync.words(a.meta['line'])) / m['dur'], 2),
                 cer_whisper_small=got[i]['cer'], heard=got[i]['heard'], lipsync=lip, take_seed=got[i]['seed'],
                 speaker_nearest={'id': near[1], 'cosine': round(near[0], 3)},
                 speaker_nearest_same_film={'id': film[1], 'cosine': round(film[0], 3)}, pcm_sha256=got[i]['sha'])
        bad = judge('vox', m, a.meta) + list(got[i]['issues'])
        if film[0] > .70 or near[0] > .85:
            bad.append(f'giọng quá giống {(film if film[0] > .70 else near)[1]}')
        rows[i] = (m, bad, dsp.space(x, a()['space']))
    return rows


def together(i, j):
    """Hai giọng có thể vang cạnh nhau trong một phim."""
    a, b = registry.get(i).era, registry.get(j).era
    return a == b or 'ALL' in (a, b)


def pitch_of(x, sr=SR):
    y = signal.resample_poly(x, 1, 6)
    sr //= 6
    n, h, out = int(.08 * sr), int(.01 * sr), []
    loud = np.max(np.abs(y)) * .08
    for i in range(0, len(y) - n, h):
        w = y[i:i + n]
        if np.sqrt(np.mean(w ** 2)) < loud:
            continue
        ac = np.fft.irfft(np.abs(np.fft.rfft((w - w.mean()) * np.hanning(n), 2 * n)) ** 2)[:n]
        lo, hi = sr // 500, sr // 60
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] > .45 * ac[0]:
            out.append(sr / k)
    return round(float(np.median(out)), 0) if out else None


def run_audio(kind, ids):
    if kind == 'sfx':
        from . import sfx as lib
    else:
        from . import music as lib
    every = [i for i, a in registry.load_all().items() if a.kind == kind.upper()]
    sound = {i: lib.render(i) for i in every}
    near = nearest(ids, {i: fingerprint(x) for i, x in sound.items()})
    rows = {}
    for i in ids:
        x, a = sound[i], registry.get(i)
        m = measure(x)
        m['pcm_sha256'] = sha((np.clip(x, -1, 1) * 32767).round().astype('<i2').tobytes())
        m['nearest'] = near[i]
        if a.meta.get('loop'):
            m['loop'] = True
            m['seam'] = seam(x)
        if hasattr(lib, 'report'):
            m.update(lib.report(i))
        rows[i] = (m, judge(kind, m, a.meta), x)
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('kind', choices=('vox', 'sfx', 'mus'))
    p.add_argument('batch', type=int)
    p.add_argument('--no-preview', action='store_true')
    a = p.parse_args(argv)
    mod = importlib.import_module(f'historical.assets.{a.kind}.batch_{a.batch:02d}')
    ids = sorted(i for i, x in registry.load_all().items() if x.fn.__module__ == mod.__name__)
    rows = run_vox(ids, not a.no_preview) if a.kind == 'vox' else run_audio(a.kind, ids)
    items = {}
    for i, (m, bad, x) in rows.items():
        path = ROOT / 'previews' / a.kind / f'{i}.ogg'
        if not a.no_preview:
            preview(x, path, a.kind)
        if path.exists():
            m['preview'] = str(path.relative_to(ROOT.parent))
            m['preview_sha256'] = sha(path.read_bytes())
        items[i] = {'name': registry.get(i).name, **m, 'issues': bad, 'auto': 'đạt' if not bad else 'cần xem'}
        print(f"{'  ' if not bad else '✗ '}{i} {registry.get(i).name:28s} {m['dur']:6.2f}s {m['lufs']:6.1f} LUFS "
              f"đỉnh {m['peak_dbfs']:5.1f}  gần nhất {m.get('nearest') or m.get('speaker_nearest')}  {'; '.join(bad)}")
    report = {'kind': a.kind, 'batch': a.batch, 'source': str(Path(mod.__file__).relative_to(ROOT.parent)),
              'source_sha256': sha(Path(mod.__file__).read_bytes()), 'sample_rate': SR,
              'reproduce': f'python -m historical.audio.qa {a.kind} {a.batch}', 'human_listen': 'chưa duyệt',
              'count': len(items), 'auto_pass': sum(not v['issues'] for v in items.values()), 'items': items}
    dst = ROOT / 'qa/evidence' / f'{a.kind.upper()}-batch_{a.batch:02d}.json'
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(report, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(f"{report['auto_pass']}/{report['count']} mã qua kiểm số -> {dst.relative_to(ROOT.parent)}")
    return 0 if report['auto_pass'] == report['count'] else 2


if __name__ == '__main__':
    sys.exit(main())
