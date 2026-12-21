"""Lot A runner: 20 authorised shorts from beats/OG-xxx.json.

python -m pipeline.lot_a render OG-001 OG-041 [--out out/lot-a] [--jobs 2]
python -m pipeline.lot_a validate

Separate from pipeline/odd_gym.py (pilot runner, unchanged). CPU only, no
network, no paid service. Each film writes MP4, cover.jpg, contact.jpg,
captions.srt (sound captions, the films have no dialogue), metadata.json
and QA.json into out/lot-a/OG-xxx/.
"""
import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import tempfile
import time
import wave
from pathlib import Path

import numpy as np

from engine import lot_a
from assets.odd_gym_250 import polish
from assets.odd_gym_v2 import audio as v2audio

ROOT = Path(__file__).resolve().parents[1]
LOT_A = ('OG-001', 'OG-002', 'OG-021', 'OG-022', 'OG-041', 'OG-042', 'OG-061', 'OG-062',
         'OG-081', 'OG-082', 'OG-101', 'OG-102', 'OG-121', 'OG-122', 'OG-141', 'OG-142',
         'OG-161', 'OG-162', 'OG-181', 'OG-182')
LOT_BC = tuple(sorted(p.stem for p in (ROOT / 'beats/lot-bc').glob('OG-*.json')))
FILMS = LOT_A + LOT_BC
SR = 48000
TARGET_LUFS = -15.0
TARGET_TP = -1.5

# English sound-caption wording for every cue that Lot A uses (SDH style, no dialogue).
CAPTION = {
    'tap-wood': 'wooden tap', 'tap-metal': 'metal tap', 'tap-glass': 'glass tap',
    'tap-plastic': 'plastic tap', 'thud-soft': 'soft thud', 'thud-heavy': 'heavy thud',
    'clack': 'clack', 'click': 'click', 'pop': 'pop', 'boing': 'boing', 'spring': 'spring twang',
    'whoosh': 'whoosh', 'swipe': 'swipe', 'paper-rustle': 'paper rustles',
    'fabric-rustle': 'fabric rustles', 'footstep': 'footsteps', 'slide': 'sliding scrape',
    'roll': 'rolling', 'squeak': 'squeak', 'creak': 'creak', 'motor': 'motor hums',
    'gear': 'gears click', 'water-drop': 'water drips', 'water-splash': 'splash',
    'bubble': 'bubbles', 'chime': 'chime', 'bell': 'bell rings', 'ping': 'ping', 'ding': 'ding',
    'plink': 'plink', 'clap': 'clapping', 'snap': 'snap', 'drum-low': 'low drum',
    'drum-high': 'high drum', 'tick': 'tick', 'zip': 'zip', 'unzip': 'unzip', 'pluck': 'pluck',
    'rubber': 'rubbery squeak', 'bump': 'bump', 'air': 'air hiss', 'reveal': 'rising chime',
    'settle': 'soft settle', 'mirror-metal-roll': 'metal rolls softly',
    'mat-soft-fold': 'mat folds with a soft puff', 'corner-boing': 'ball boings off the corner',
    'scale-balance-chime': 'scale chimes', 'broom-brush': 'broom brushes',
    'paper-fold': 'paper folds', 'box-latch': 'latch clicks open', 'toy-wheel-snap': 'wheel snaps in',
    'drum-deform-tap': 'drum taps', 'water-leaf-tap': 'leaf taps', 'wood-call': 'wood-block rhythm',
    'drum-answer': 'drum answers', 'bench-four': 'bench rhythm', 'glass-triples': 'glass rhythm',
    'offbeat-clap': 'claps on the off-beat', 'brush-swing': 'brush rhythm',
    'gear-syncopation': 'gear rhythm', 'quiet-finale': 'quiet rhythm ends',
    'motor-hum': 'motor hums', 'running-water': 'water runs', 'wind-draft': 'draft of air',
    'treadmill-belt': 'treadmill belt whirs', 'fan-whirr': 'fan whirs', 'gear-train': 'gears turn',
    'pump-cycle': 'pump cycles', 'pulley-rotation': 'pulley turns', 'rolling-bearings': 'bearings roll',
    'bubble-stream': 'bubbles stream',
}


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


# ------------------------------------------------------------------ audio
def cue(asset_id):
    a = lot_a.asset(asset_id)
    if lot_a.is_v2(asset_id):
        pcm = v2audio.synth(a, SR)
    else:
        pcm = polish.synth(a, SR)
    x = np.asarray(pcm, dtype=np.float64) / 32768.
    peak = np.abs(x).max() or 1.
    return x / peak


def loop_to(x, n):
    reps = int(math.ceil(n / len(x)))
    return np.tile(x, reps)[:n]


def events(tl):
    """Every audible event: (time, asset_id, gain, caption)."""
    out = []
    for b in tl.beats:
        if b.get('sfx'):
            sf = b['production'].get('sound_frame')
            t = sf / 30 if sf is not None else b['t']
            out.append((t, b['sfx'], .8, CAPTION.get(lot_a.asset(b['sfx'])['name'], 'sound')))
    # footsteps, synchronised with the FOOT_LOCK planner's foot plants
    for i in range(2):
        for g in tl.gaits[i]:
            for m in range(g['steps']):
                t = g['ts'] + (m + 1) / g['steps'] * (g['te'] - g['ts'])
                out.append((t, 'OG-SFX-016', .32 if g['kind'] == 'walk' else .4, 'footsteps'))
    # impacts synchronised with prop behaviours (bounce contacts, hop landings, drum hits)
    for k, b in enumerate(tl.beats):
        span = tl.ends[k] - b['t']
        for key in b['props']:
            name = lot_a.behaviour_name(tl, k, key)
            if name == 'bounce':
                n = int(span / .62)
                for j in range(1, n + 1):
                    out.append((b['t'] + j * .62, 'OG-SFX-010', .35, 'boing'))
            elif name == 'hop' and span > .7:
                out.append((b['t'] + .67, 'OG-SFX-040', .38, 'bump'))
            elif name == 'press':
                out.append((b['t'] + .17, 'OG-SFX-008', .3, 'click'))
            elif name == 'hit':
                pulses = (0., .42, .62) if k % 2 else (0., .5)
                for c in pulses[1:]:
                    out.append((b['t'] + c + .06, 'OG-SFX-034', .5, 'drum answers'))
    return sorted(out)


def mix(tl):
    n = round(tl.duration * SR)
    bus = np.zeros(n)
    # room tone per beat
    for k, b in enumerate(tl.beats):
        a, z = round(b['t'] * SR), round(tl.ends[k] * SR)
        tone = loop_to(cue(b['production']['room_tone_id']), n)
        bus[a:z] += .05 * tone[a:z]
    # original percussion bed
    music = tl.recipe.get('music', 'OG-SFX-074')
    bed = loop_to(cue(music), n) * .16
    fade = np.ones(n)
    tail = round(1.2 * SR)
    fade[-tail:] = np.linspace(1, 0, tail)
    bus += bed * fade
    cache = {}
    for t, aid, gain, _ in events(tl):
        if aid not in cache:
            cache[aid] = cue(aid)
        x = cache[aid]
        a = round(t * SR)
        if a >= n:
            continue
        m = min(len(x), n - a)
        bus[a:a + m] += gain * x[:m]
    return bus


def write_wav(path, x):
    pcm = np.clip(x, -1, 1)
    pcm = (pcm * 32767).astype('<i2')
    with wave.open(str(path), 'wb') as w:
        w.setparams((1, 2, SR, len(pcm), 'NONE', 'not compressed'))
        w.writeframes(pcm.tobytes())


def wav_loudness(path):
    text = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-af', 'ebur128=peak=true',
                           '-f', 'null', '-'], capture_output=True, text=True, check=True).stderr
    summary = text[text.rindex('Summary:'):]
    return (float(re.search(r'I:\s+(-?[\d.]+) LUFS', summary).group(1)),
            float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', summary).group(1)))


def loudnorm(src, dst, ceiling=.75, offset=0.):
    """Gain to -15 LUFS integrated, then a true-peak-safe limiter (4x oversampled) at `ceiling`.

    Iterates the gain because limiting lowers loudness, more so on peaky mixes. `offset` shifts the
    target slightly when the AAC encode measured a little off. Returns the measurements.
    """
    target = TARGET_LUFS + offset
    lufs0, peak0 = wav_loudness(src)
    gain = target - lufs0
    history = []
    for i in range(8):
        af = (f'volume={gain:.3f}dB,aresample=192000,'
              f'alimiter=limit={ceiling:.3f}:attack=2:release=80:level=false,aresample={SR}')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-af', af, '-ac', '1', '-ar', str(SR),
                        '-c:a', 'pcm_s16le', str(dst)], check=True)
        lufs, peak = wav_loudness(dst)
        history.append(dict(gain_db=round(gain, 3), lufs=lufs, true_peak=peak, ceiling=ceiling))
        if abs(lufs - target) <= .3:
            break
        gain += (target - lufs) * (1.0 if i == 0 else 1.4)
    return dict(input_lufs=lufs0, input_true_peak=peak0, passes=history)


def mux_audio(video_src, wav, mp4):
    """Copy the video stream, encode the given mix as AAC 48 kHz."""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(video_src), '-i', str(wav), '-map', '0:v',
                    '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-movflags', '+faststart', '-shortest', str(mp4)], check=True)


def settle_audio(tl, raw, video_src, mp4, tmp):
    """Normalise, mux, then verify on the encoded file; AAC can add overs, so tighten and retry."""
    ceiling, offset, chain = .75, 0., []
    for _ in range(4):
        loud = loudnorm(raw, tmp / 'mix.wav', ceiling, offset)
        mux_audio(video_src, tmp / 'mix.wav', mp4)
        lufs, peak = measure(mp4)
        chain.append(dict(loud, encoded_lufs=lufs, encoded_true_peak=peak))
        if peak <= -1.0 and abs(lufs - TARGET_LUFS) <= .7:
            break
        if peak > -1.0:
            ceiling *= 10 ** ((-1.3 - peak) / 20)
        offset += TARGET_LUFS - lufs
    return chain


# ------------------------------------------------------------------ captions
def srt_time(t):
    ms = round(t * 1000)
    return f'{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}'


def captions(tl):
    """Sound captions (SDH). The films are wordless, so captions describe sound only."""
    cues = [(0.0, 'light percussion music')]
    last = {}
    for t, _, _, text in events(tl):
        if text == 'footsteps' and t - last.get(text, -9) < 1.5:
            last[text] = t
            continue
        last[text] = t
        cues.append((t, text))
    cues.sort()
    merged = []
    for t, text in cues:
        if merged and t - merged[-1][0] < .5:
            if text not in merged[-1][1]:
                merged[-1][1].append(text)
            continue
        merged.append([t, [text]])
    lines = []
    for j, (t, texts) in enumerate(merged):
        end = min(t + 1.6, merged[j + 1][0] - .05 if j + 1 < len(merged) else tl.duration)
        end = max(end, t + .5)
        if t >= tl.duration - .2:
            continue
        end = min(end, tl.duration)
        lines.append(f'{len(lines) + 1}\n{srt_time(t)} --> {srt_time(end)}\n[{", ".join(texts)}]\n')
    return '\n'.join(lines)


# ------------------------------------------------------------------ video
def encode(tl, mp4, wav, threads=1):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920',
           '-r', '30', '-i', 'pipe:0', '-i', str(wav), '-c:v', 'libx264', '-threads', str(threads),
           '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
           '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', str(mp4)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as p:
        try:
            for im in lot_a.frames(tl):
                p.stdin.write(im.tobytes())
        except BaseException:
            p.kill()
            raise
        finally:
            p.stdin.close()
        if p.wait():
            raise RuntimeError(f'encode failed {p.returncode}')


def measure(mp4):
    text = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(mp4), '-vn', '-af',
                           'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True,
                          check=True).stderr
    summary = text[text.rindex('Summary:'):]
    lufs = float(re.search(r'I:\s+(-?[\d.]+) LUFS', summary).group(1))
    peak = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', summary).group(1))
    return lufs, peak


def probe(mp4, duration, w=1080, h=1920):
    pr = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format',
                                             '-of', 'json', str(mp4)]))
    v = next(s for s in pr['streams'] if s['codec_type'] == 'video')
    a = [s for s in pr['streams'] if s['codec_type'] == 'audio']
    subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', str(mp4), '-f', 'null', '-'], check=True)
    lufs, peak = measure(mp4)
    checks = dict(
        resolution=(v['width'], v['height']) == (w, h),
        fps_30=v['avg_frame_rate'] == '30/1',
        h264_yuv420p=v['codec_name'] == 'h264' and v['pix_fmt'] == 'yuv420p',
        aac_48k=len(a) == 1 and a[0]['codec_name'] == 'aac' and a[0]['sample_rate'] == '48000',
        duration=abs(float(v['duration']) - duration) < .07,
        decoded_without_error=True,
        true_peak_le_minus1=peak <= -1.0,
        loudness_near_minus15=abs(lufs - TARGET_LUFS) <= 1.0,
    )
    return dict(width=v['width'], height=v['height'], fps=v['avg_frame_rate'], video_codec=v['codec_name'],
                pix_fmt=v['pix_fmt'], audio_codec=a[0]['codec_name'] if a else None,
                audio_rate=a[0]['sample_rate'] if a else None, duration=float(v['duration']),
                container_duration=float(pr['format']['duration']), bytes=os.path.getsize(mp4),
                integrated_lufs=lufs, true_peak_dbtp=peak, checks=checks,
                technical='TECHNICAL_PASS' if all(checks.values()) else 'TECHNICAL_FAIL')


def grab(mp4, t, dst, scale=None):
    vf = ['-vf', f'scale={scale}'] if scale else []
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', str(mp4), '-frames:v', '1',
                    *vf, '-q:v', '2', str(dst)], check=True)


def contact_sheet(mp4, tl, dst):
    from PIL import Image, ImageDraw
    times = sorted({.3, 1.0, 1.8, tl.duration / 2, tl.duration - .3,
                    *[min(tl.duration - .1, b['t'] + .4) for b in tl.beats]})
    idx = [round(t * 30) for t in times]
    terms = '+'.join(f'eq(n,{i})' for i in idx)
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(mp4), '-vf',
                                   f"select='{terms}',scale=216:384", '-fps_mode', 'vfr', '-f', 'rawvideo',
                                   '-pix_fmt', 'rgb24', '-'])
    stride = 216 * 384 * 3
    if len(raw) != stride * len(idx):
        raise RuntimeError(f'contact sheet decode incomplete {len(raw) // stride}/{len(idx)}')
    cols = 6
    rows = math.ceil(len(idx) / cols)
    sheet = Image.new('RGB', (cols * 216, rows * 406), '#242026')
    d = ImageDraw.Draw(sheet)
    for j, i in enumerate(idx):
        x, y = j % cols * 216, j // cols * 406
        sheet.paste(Image.frombytes('RGB', (216, 384), raw[j * stride:(j + 1) * stride]), (x, y))
        d.text((x + 6, y + 388), f'{i / 30:.2f}s', fill='white')
    sheet.save(dst, quality=88)


# ------------------------------------------------------------------ metadata
def seo_rows():
    import openpyxl
    wb = openpyxl.load_workbook(ROOT / 'matrix/odd-gym/ODDSTICK_GYM_200_SHORTS_SEO_MATRIX_v2.xlsx')
    ws = wb['Matrix_200']
    hdr = [c.value for c in ws[6]]
    rows = {}
    for r in ws.iter_rows(min_row=7, values_only=True):
        if r[1]:
            rows[r[1]] = dict(zip(hdr[1:], r[1:]))
    return rows


def metadata(ep, row):
    tags = [t.strip() for t in str(row['Tags v2']).split(',') if t.strip()]
    hashtags = [h for h in str(row['Hashtags v2']).split() if h.startswith('#')]
    return dict(
        id=ep['id'], title=row['Title tiếng Anh'], title_vi=ep['title'],
        description=row['English description'], tags=tags, hashtags=hashtags,
        seo=dict(primary_keyword=row['Từ khóa chính'], long_tail=row['long_tail_v2'],
                 secondary_keyword=row['Từ khóa phụ v2'], source_cluster=row['Cụm nguồn Tu_khoa'],
                 keyword_ids=[row['Mã từ khóa'], row['Mã nguồn Tu_khoa']],
                 long_tail_volume=row['Volume long-tail / tháng'],
                 cluster_volume=row['Volume cụm nguồn / tháng'],
                 note='Volumes are cluster-level vidIQ estimates from the matrix; CHƯA ĐO means not measured.'),
        playlist=row['Playlist / series'], pinned_comment=row['Pinned comment'],
        publish_windows=dict(IN=row['IN (giờ địa phương)'], PK=row['PK (giờ địa phương)'],
                             US=row['US (giờ địa phương)']),
        made_for_kids=row['MADE_FOR_KIDS'], language='zxx (no spoken language)',
        duration_s=ep['duration'], group=ep['group'], cover_at=ep['cover_at'],
        captions='captions.srt (English sound captions; no dialogue)',
        source='matrix/odd-gym/ODDSTICK_GYM_200_SHORTS_SEO_MATRIX_v2.xlsx · Matrix_200')


# ------------------------------------------------------------------ render one
def fingerprint(ep):
    h = hashlib.sha256(json.dumps(ep, sort_keys=True).encode())
    for p in ('engine/lot_a.py', 'engine/lot_a_recipes.py', 'engine/rig.py', 'pipeline/lot_a.py'):
        h.update((ROOT / p).read_bytes())
    h.update(json.dumps(lot_a.RECIPES.get(ep['id'], {}), sort_keys=True).encode())
    return h.hexdigest()


def render(code, out):
    ep = lot_a.load(code)
    d = out / code
    qa_path = d / 'QA.json'
    if qa_path.exists() and (d / f'{code}.mp4').exists():
        old = json.loads(qa_path.read_text())
        if old.get('technical') == 'TECHNICAL_PASS' and old.get('fingerprint') == fingerprint(ep) \
                and old.get('sha256') == sha(d / f'{code}.mp4'):
            print(code, 'verified checkpoint; skipped', flush=True)
            return old
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    tl = lot_a.Timeline(ep)
    with tempfile.TemporaryDirectory(dir=out, prefix=f'.{code}-') as tmp:
        tmp = Path(tmp)
        write_wav(tmp / 'raw.wav', mix(tl))
        loudnorm(tmp / 'raw.wav', tmp / 'mix.wav')
        mp4 = tmp / f'{code}.mp4'
        encode(tl, tmp / 'first.mp4', tmp / 'mix.wav')
        loud = settle_audio(tl, tmp / 'raw.wav', tmp / 'first.mp4', mp4, tmp)
        report = probe(mp4, ep['duration'])
        report.update(id=code, sha256=sha(mp4), fingerprint=fingerprint(ep),
                      render_seconds=round(time.time() - started, 1),
                      engine_metrics=dict(tl.metrics, moved_back_props=tl.moved_back),
                      loudness_chain=loud, visual='NOT_REVIEWED_BY_HUMAN',
                      human_score='UNSCORED', screen_text='none')
        grab(mp4, ep['cover_at'], tmp / 'cover.jpg')
        contact_sheet(mp4, tl, tmp / 'contact.jpg')
        (tmp / 'captions.srt').write_text(captions(tl), encoding='utf-8')
        (tmp / 'QA.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
        d.mkdir(exist_ok=True)
        for name in (mp4.name, 'cover.jpg', 'contact.jpg', 'captions.srt', 'QA.json'):
            os.replace(tmp / name, d / name)
    print(code, report['technical'], report['duration'], report['integrated_lufs'], report['true_peak_dbtp'],
          f"{report['render_seconds']}s", flush=True)
    return report


def remix(code, out):
    """Rebuild only the sound of a rendered short with the current audio chain; the video stream is copied."""
    ep = lot_a.load(code)
    d = out / code
    old = json.loads((d / 'QA.json').read_text())
    tl = lot_a.Timeline(ep)
    with tempfile.TemporaryDirectory(dir=out, prefix=f'.{code}-') as tmp:
        tmp = Path(tmp)
        write_wav(tmp / 'raw.wav', mix(tl))
        mp4 = tmp / f'{code}.mp4'
        loud = settle_audio(tl, tmp / 'raw.wav', d / f'{code}.mp4', mp4, tmp)
        report = probe(mp4, ep['duration'])
        keep = {k: old[k] for k in ('render_seconds', 'engine_metrics', 'visual', 'human_score', 'screen_text')}
        report.update(id=code, sha256=sha(mp4), fingerprint=fingerprint(ep), loudness_chain=loud,
                      audio_remixed=dict(previous_sha256=old['sha256'], previous_lufs=old['integrated_lufs'],
                                         previous_true_peak=old['true_peak_dbtp'],
                                         reason='post-encode loudness verification added after the batch'),
                      **keep)
        (tmp / 'QA.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
        os.replace(mp4, d / f'{code}.mp4')
        os.replace(tmp / 'QA.json', d / 'QA.json')
    print(code, report['technical'], report['integrated_lufs'], report['true_peak_dbtp'], 'remixed', flush=True)
    return report


def write_metadata(code, out):
    ep = lot_a.load(code)
    row = seo_rows()[code]
    (out / code).mkdir(parents=True, exist_ok=True)
    (out / code / 'metadata.json').write_text(json.dumps(metadata(ep, row), indent=2, ensure_ascii=False) + '\n')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('command', choices=['render', 'validate', 'metadata', 'remix'])
    p.add_argument('ids', nargs='*')
    p.add_argument('--out', type=Path, default=ROOT / 'out/lot-a')
    p.add_argument('--jobs', type=int, default=1, choices=[1, 2, 3, 4])
    a = p.parse_args()
    ids = a.ids or list(LOT_A)
    bad = [i for i in ids if i not in FILMS]
    if bad:
        raise SystemExit(f'No timeline for: {bad}')
    if a.command == 'validate':
        for code in ids:
            lot_a.Timeline(lot_a.load(code))
        print(len(ids), 'timelines validated')
        return
    if a.command == 'metadata':
        for code in ids:
            write_metadata(code, a.out)
        print(len(ids), 'metadata files written')
        return
    if a.command == 'remix':
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=a.jobs) as pool:
            list(pool.map(remix, ids, [a.out] * len(ids)))
        return
    if a.jobs == 1:
        for code in ids:
            render(code, a.out)
    else:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=a.jobs) as pool:
            list(pool.map(render, ids, [a.out] * len(ids)))


if __name__ == '__main__':
    main()
