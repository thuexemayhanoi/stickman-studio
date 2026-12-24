"""Dựng một phim theo cảnh, có checkpoint: dừng giữa chừng rồi chạy lại cùng lệnh là tiếp tục.

    python -m historical.pipeline.build WW1-01                      # đủ mọi bước
    python -m historical.pipeline.build WW1-01 --scenes S3 --draft  # xem nháp vài cảnh, 960×540
    python -m historical.pipeline.build WW1-01 --stage audio        # chỉ thoại, khẩu hình, bản trộn

Ra ở out/historical/<ID>/: <ID>.mp4, <ID>.srt, stems/, chapters/, segments/, checkpoint.json, benchmark.json.
"""
import argparse
import hashlib
import json
import multiprocessing as mp
import os
import platform
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
from pathlib import Path

from ..core import registry
from ..core.stage import FPS, HGT, Renderer, W, pixels, scene_hash
from . import film as F

REPO = registry.ROOT.parent
OUT = REPO / 'out/historical'
X264 = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-profile:v', 'high', '-level', '4.1', '-bf', '0', '-g', '48', '-keyint_min', '24', '-pix_fmt', 'yuv420p',
        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-video_track_timescale', '24000']
PART = 9.       # giây, cỡ khúc để chia việc trong một cảnh (cắt ở ranh giới cỡ máy)
PIPE = 'v3'     # đổi khi đổi thông số mã hóa


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"{' '.join(map(str, cmd[:6]))}…\n{p.stderr[-2000:]}")
    return p.stdout


# ================================================================ đo máy
class Meter(threading.Thread):
    """RAM đỉnh của cả cây tiến trình (PSS, không đếm trùng trang dùng chung) và CPU đã dùng."""

    def __init__(self, every=.7):
        super().__init__(daemon=True)
        self.every, self.peak, self.stage, self.by, self.on = every, 0, '', {}, True

    @staticmethod
    def tree():
        kids = {}
        for d in os.listdir('/proc'):
            if d.isdigit():
                try:
                    kids.setdefault(int(Path(f'/proc/{d}/stat').read_text().rsplit(')', 1)[1].split()[1]), []).append(int(d))
                except OSError:
                    pass
        todo, seen = [os.getpid()], []
        while todo:
            p = todo.pop()
            seen.append(p)
            todo += kids.get(p, [])
        return seen

    def run(self):
        while self.on:
            total = 0
            for p in self.tree():
                try:
                    total += next(int(ln.split()[1]) for ln in Path(f'/proc/{p}/smaps_rollup').read_text().splitlines() if ln.startswith('Pss:'))
                except (OSError, StopIteration):
                    pass
            self.peak = max(self.peak, total)
            self.by[self.stage] = max(self.by.get(self.stage, 0), total)
            time.sleep(self.every)


def machine():
    cpu = next((ln.split(':')[1].strip() for ln in Path('/proc/cpuinfo').read_text().splitlines() if ln.startswith('model name')), platform.processor())
    mem = int(Path('/proc/meminfo').read_text().split()[1]) / 1048576
    return dict(cpu=cpu, vcpu=os.cpu_count(), ram_gb=round(mem, 1), python=platform.python_version(), ffmpeg=run(['ffmpeg', '-version']).split()[2], gpu=False)


# ================================================================ dựng hình
_JOB = {}


def _open(film_id, audio, size):
    key = (film_id, size)
    if key not in _JOB:
        _JOB.clear()
        _JOB[key] = F.Timeline(F.load(film_id), audio)
    return _JOB[key]


@lru_cache(maxsize=2)
def _renderer(film_id, i, size):
    return Renderer(_JOB[(film_id, size)].comps[i], size)


def _encoder(path, size, grain, seed, fast=False):
    codec = X264
    if fast:                        # phim dài: hạt đứng yên (chống vằn màu, ít tốn dung lượng), mã hóa nhanh
        codec = [{'medium': 'veryfast', '19': '22'}.get(q, q) for q in X264] + ['-tune', 'animation']
        vf = f'noise=alls=3:all_seed={seed},'
    else:
        vf = f'noise=alls={grain}:allf=t:all_seed={seed},' if grain else ''
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{size[0]}x{size[1]}', '-r', str(FPS), '-i', '-',
                             '-vf', vf + 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-threads', '1', *codec, '-an', '-f', 'mp4', str(path)], stdin=subprocess.PIPE)


def render_part(job):
    """Một khúc hình -> một file mp4. Ghi tạm rồi đổi tên nên không bao giờ có khúc dở dang."""
    import skia
    from ..core.draw import Pen
    t_start = time.time()
    path, size = Path(job['path']), tuple(job['size'])
    tl = _open(job['film'], json.loads(Path(job['audio']).read_text()), size)
    tmp = path.with_suffix(f'.{os.getpid()}.tmp')
    n = round((job['t1'] - job['t0']) * FPS)
    grain = round(tl.comps[job['i']].look.grain * 34) if job['grain'] else 0
    enc = _encoder(tmp, size, grain, int(job['hash'][:6], 16) % 100000, fast=tl.film.luat == 3)
    held = None
    try:
        for f in range(n):
            t = job['t0'] + f / FPS
            if job['kind'] == 'scene':
                r = _renderer(job['film'], job['i'], size)
                if tl.film.luat == 3:                       # máy đứng yên: giữ mỗi hình hai khung, đếm từ nhát cắt
                    shot = r.s.shot_at(min(t, r.s.dur - 1e-4))
                    k = round((t - shot['t0']) * FPS)
                    if held and held[0] == shot['t0'] and k % 2 and r.still(shot):
                        enc.stdin.write(held[1])
                        continue
                    held = (shot['t0'], pixels(r.frame(t)))
                    enc.stdin.write(held[1])
                    continue
                img = r.frame(t)
            else:
                a = _renderer(job['film'], job['i'], size).frame(tl.comps[job['i']].dur - job['dur'] + t)
                b = _renderer(job['film'], job['i'] + 1, size).frame(t)
                surf = skia.Surface(*size)
                c = surf.getCanvas()
                c.scale(size[0] / W, size[1] / HGT)
                u = t / max(1e-6, job['dur'] - 1 / FPS)
                registry.get(job['fx'])(Pen(c, t), _full(a, size), _full(b, size), min(1., u))
                img = surf.makeImageSnapshot()
            enc.stdin.write(pixels(img))
        enc.stdin.close()
        if enc.wait():
            raise RuntimeError(f'ffmpeg hỏng ở {path.name}')
    except BaseException:
        enc.kill()
        tmp.unlink(missing_ok=True)
        raise
    os.replace(tmp, path)
    return dict(path=str(path), frames=n, seconds=round(time.time() - t_start, 2))


def _full(img, size):
    """Chuyển cảnh viết theo tọa độ 1920×1080, bản nháp phóng lên cho khớp."""
    import skia
    return img if size == (W, HGT) else img.resize(W, HGT, skia.SamplingOptions(skia.FilterMode.kLinear))


def plan(film_id, tl, audio, folder, size, grain, only=None):
    """Danh sách khúc hình kèm khóa băm. Khúc nào đã có file đúng khóa thì bỏ qua."""
    hashes = [hashlib.sha256((scene_hash(c.d, audio) + PIPE + str(size) + str(grain)).encode()).hexdigest() for c in tl.comps]
    jobs = []
    for s in tl.segments:
        sid = tl.comps[s['i']].d['id']
        if only and not any(sid.endswith(o) for o in only):
            continue
        if s['kind'] == 'into':
            h = hashlib.sha256((hashes[s['i']] + hashes[s['i'] + 1] + json.dumps(registry.fingerprint([s['fx']])) + str(s['dur'])).encode()).hexdigest()
            jobs.append(dict(film=film_id, kind='into', i=s['i'], scene=sid, fx=s['fx'], dur=s['dur'], t0=0., t1=s['dur'], hash=h, path=str(folder / f'{sid}_into_{h[:12]}.mp4')))
            continue
        h = hashlib.sha256((hashes[s['i']] + f"{s['t0']:.4f}{s['t1']:.4f}").encode()).hexdigest()
        cuts, t = [s['t0']], s['t0']
        for shot in tl.comps[s['i']].shots:
            if shot['t1'] - t >= PART * .6 and s['t1'] - shot['t1'] > 1.5:
                cuts.append(shot['t1'])
                t = shot['t1']
        cuts.append(s['t1'])
        for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
            jobs.append(dict(film=film_id, kind='scene', i=s['i'], scene=sid, t0=a, t1=b, hash=h, path=str(folder / f'{sid}_{h[:12]}_{k:02d}.mp4')))
    for j in jobs:
        j.update(size=size, grain=grain)
    return jobs


def true_peak(path):
    """Đỉnh thật (dBTP) của tiếng trong một tệp."""
    log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-vn', '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', log)[-1])


def concat(paths, out, extra=()):
    lst = out.with_suffix('.txt')
    lst.write_text(''.join(f"file '{Path(p).resolve()}'\n" for p in paths))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', *extra, str(out)])
    lst.unlink()
    return out


# ================================================================ điều phối
def audio_stage(film, folder, asr=True):
    from ..audio import lipsync, tts
    lines = F.speech(film)
    wavs = tts.synth(lines, folder / 'dialogue', asr=asr)
    audio = {}
    for ln in lines:
        w = wavs[ln['key']]
        side = folder / 'dialogue' / f"{ln['key']}.{w['sha'][:10]}.{registry.file_hash(lipsync.__file__)[:6]}.track.json"
        if not side.exists():
            side.write_text(json.dumps(lipsync.track(w['wav'], ln['text'])))
        audio[ln['key']] = dict(dur=w['dur'], track=json.loads(side.read_text()))
    tl = F.Timeline(film, audio)
    (folder / 'audio.json').write_text(json.dumps(audio))
    (folder / 'dialogue.json').write_text(json.dumps(wavs, ensure_ascii=False, indent=1))
    return tl, audio, wavs


def mix_stage(tl, wavs, folder):
    from ..audio import mix, srt
    cues = tl.cues(wavs)
    (folder / 'cues.json').write_text(json.dumps(cues, ensure_ascii=False, indent=1))
    sheet, note = json.dumps(cues, ensure_ascii=False, sort_keys=True), folder / 'stems/mixed.json'
    sig = hashlib.sha256((sheet + ''.join(q['sha'] for _, q in sorted(wavs.items())) + ''.join(registry.file_hash(str(f)) for f in sorted(Path(mix.__file__).parent.glob('*.py')))).encode()).hexdigest()
    old = json.loads(note.read_text()) if note.exists() else {}
    if old.get('sig') == sig and Path(old['result']['mix']).exists():
        result = old['result']                              # hàng đợi đã trộn trước trong lúc dựng phim kế trên
    else:
        result = mix.build(cues, folder / 'stems')
        note.write_text(json.dumps(dict(sig=sig, result=result), ensure_ascii=False))
    srt.write(cues, folder / f'{tl.film.id}.srt')
    return cues, result


def build(film_id, jobs=4, stage='all', only=None, draft=False, asr=True):
    t0, meter = time.time(), Meter()
    meter.start()
    film = F.load(film_id)
    folder = OUT / film_id
    seg = folder / ('draft' if draft else 'segments')
    seg.mkdir(parents=True, exist_ok=True)
    marks = {}

    def lap(name):
        now = time.time()
        marks[meter.stage] = round(now - lap.t, 1)
        lap.t, meter.stage = now, name
        print(f'[{now - t0:7.1f}s] {name}', flush=True)
    lap.t, meter.stage = t0, 'nạp'
    lap('thoại và khẩu hình')
    tl, audio, wavs = audio_stage(film, folder, asr)
    for p in tl.problems():
        print('  LƯU Ý', p)
    print(f'  {len(audio)} câu, {len(tl.comps)} cảnh, {tl.dur:.1f} giây')
    mixed = None
    if stage in ('all', 'audio'):
        lap('trộn âm')
        cues, mixed = mix_stage(tl, wavs, folder)
    if stage == 'audio':
        lap('xong')
        return tl
    lap('dựng hình')
    size = (W // 2, HGT // 2) if draft else (W, HGT)
    todo = plan(film_id, tl, audio, seg, size, not draft, only)
    need = [j for j in todo if not Path(j['path']).exists()]
    print(f'  {len(todo)} khúc, đã có {len(todo) - len(need)}, cần dựng {len(need)}')
    done = []
    need.sort(key=lambda j: j['t0'] - j['t1'])
    for j in need:
        j['audio'] = str(folder / 'audio.json')
    ck = folder / 'checkpoint.json'
    if need:
        with ProcessPoolExecutor(jobs, mp_context=mp.get_context('spawn')) as pool:
            futures = {pool.submit(render_part, j): j for j in need}
            for n, fu in enumerate(as_completed(futures), 1):
                r = fu.result()
                done.append(r)
                ck.write_text(json.dumps(dict(film=film_id, draft=draft, total=len(todo), ready=len(todo) - len(need) + n, resume=f'python -m historical.pipeline.build {film_id}',
                                              segments=[dict(scene=j['scene'], kind=j['kind'], file=Path(j['path']).name, ready=Path(j['path']).exists()) for j in todo]), ensure_ascii=False, indent=1))
                print(f"  [{time.time() - t0:6.0f}s] {n}/{len(need)} {Path(r['path']).name} {r['frames']} khung, {r['seconds'] / max(1, r['frames']) * 1000:.0f} ms/khung", flush=True)
    lap('ghép')
    if only or draft:
        out = concat([j['path'] for j in todo], folder / f'{film_id}.nhap.mp4')
        if not only:
            wav = Path(folder / 'stems').glob('*mix*.wav')
            wav = next(iter(sorted(wav)), None)
            if wav:
                run(['ffmpeg', '-v', 'error', '-y', '-i', str(out), '-i', str(wav), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', str(folder / f'{film_id}.nhap_tieng.mp4')])
        print(' ', out)
        lap('xong')
        return tl
    if mixed is None:
        cues, mixed = mix_stage(tl, wavs, folder)
    (folder / 'chapters').mkdir(exist_ok=True)
    chapters = film.chapters or [(film.title, [c.d['id'] for c in tl.comps])]
    parts = []
    for n, (name, ids) in enumerate(chapters, 1):
        sig = hashlib.sha256('|'.join(Path(j['path']).name for j in todo if j['scene'] in ids).encode()).hexdigest()[:10]
        path = folder / 'chapters' / f'chuong_{n:02d}_{sig}.mp4'
        if not path.exists():
            concat([j['path'] for j in todo if j['scene'] in ids], path)
        parts.append(path)
    silent = concat(parts, folder / 'picture.mp4')
    master = folder / f'{film_id}.mp4'
    tongue, credit = ('eng', 'AI-generated voices (Kokoro TTS).') if film.lang == 'en' else ('vie', 'Giọng đọc do máy tạo (VieNeu-TTS v3 Turbo).')
    cut = 0.
    for _ in range(3):                                      # AAC có thể vọt đỉnh quá mốc của bản trộn: đo lại, hạ vừa đủ rồi ghi lại
        run(['ffmpeg', '-v', 'error', '-y', '-i', str(silent), '-i', str(mixed['mix']), '-i', str(folder / f'{film_id}.srt'), '-map', '0:v', '-map', '1:a', '-map', '2:s',
             '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', *(['-af', f'volume={-cut:.2f}dB'] if cut else []), '-c:s', 'mov_text', '-metadata:s:s:0', f'language={tongue}', '-metadata:s:a:0', f'language={tongue}', '-disposition:s:0', '0',
             '-metadata', f'title={film.title}', '-metadata', 'comment=' + ' '.join(q for q in (credit, film.notice) if q), '-movflags', '+faststart', str(master)])
        peak = true_peak(master)
        if peak <= -1.05:
            break
        cut += peak + 1.15
    silent.unlink()
    lap('xong')
    meter.on = False
    frames = sum(d['frames'] for d in done)
    bench = dict(film=film_id, machine=machine(), jobs=jobs, size=[W, HGT], fps=FPS, seconds_film=round(tl.dur, 2), frames=tl.frames, frames_rendered_now=frames, reused_segments=len(todo) - len(need),
                 wall_seconds=round(time.time() - t0, 1), stage_seconds={k: v for k, v in marks.items() if k}, realtime_factor=round((time.time() - t0) / tl.dur, 2),
                 ms_per_frame_per_worker=round(1000 * sum(d['seconds'] for d in done) / frames, 1) if frames else None,
                 peak_ram_gb=round(meter.peak / 1048576, 2), peak_ram_by_stage_gb={k: round(v / 1048576, 2) for k, v in meter.by.items() if k}, mp4_bytes=master.stat().st_size,
                 sha256=hashlib.sha256(master.read_bytes()).hexdigest(), load_before=os.getloadavg()[2])
    name = 'benchmark.json' if not bench['reused_segments'] else 'benchmark_rebuild.json'
    (folder / name).write_text(json.dumps(bench, ensure_ascii=False, indent=1))
    print(json.dumps(bench, ensure_ascii=False))
    return tl


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('film')
    ap.add_argument('--jobs', type=int, default=os.cpu_count() or 4)
    ap.add_argument('--stage', choices=('all', 'audio', 'video'), default='all')
    ap.add_argument('--scenes', nargs='*')
    ap.add_argument('--draft', action='store_true')
    ap.add_argument('--no-asr', action='store_true')
    o = ap.parse_args()
    sys.exit(0 if build(o.film, o.jobs, o.stage, o.scenes, o.draft, not o.no_asr) else 1)
