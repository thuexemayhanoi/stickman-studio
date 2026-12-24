"""QA kỹ thuật trên đúng file MP4 giao. Không chấm thẩm mỹ, không thay người duyệt.

    python -m historical.qa.technical WW1-01

Ghi historical/qa/evidence/trials/<ID>.technical.json (gắn sha256 của MP4) và hai bảng ảnh:
<ID>.sheet.jpg (toàn phim) và <ID>.phone.jpg (cỡ hiển thị trên điện thoại).
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

from ..core import registry
from ..core.stage import FPS, HGT, W
from ..pipeline import film as F
from ..pipeline.build import OUT
from . import chop

TRIALS, ENGLISH = registry.ROOT / 'qa/evidence/trials', registry.ROOT / 'qa/evidence/english'


def sh(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.stdout, p.stderr


def frame_at(path, t, size=(480, 270)):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.4f}', '-i', str(path), '-frames:v', '1', '-vf', f'scale={size[0]}:{size[1]}:in_color_matrix=bt709', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(size[1], size[0], 3).astype(np.float32) if raw else None


def psnr(a, b):
    return float(10 * np.log10(255 ** 2 / max(1e-6, ((a - b) ** 2).mean())))


def sync_picture(tl, path, count=6):
    """Khung giải mã từ MP4 tại t phải giống khung renderer tại t hơn khung lệch ±1 và ±3: chứng minh hình không trôi so với bảng thời gian.
    ffmpeg tua tới mốc x rồi trả khung đầu tiên có pts >= x, nên phải tua sớm nửa khung mới ra đúng khung t."""
    from ..core.stage import Renderer
    import skia
    rows = []
    talk = [(i, ln) for i, c in enumerate(tl.comps) for ln in c.lines if ln['who'] in c.actors and ln['t1'] - ln['t0'] > .8]
    for i, ln in talk[::max(1, len(talk) // count)][:count]:
        t = round((ln['t0'] + ln['t1']) / 2 * FPS) / FPS
        c = tl.comps[i]
        r = Renderer(c)
        shot = c.shot_at(t)
        if tl.film.luat == 3 and r.still(shot) and round((t - shot['t0']) * FPS) % 2:       # hình giữ hai khung: chọn khung đầu của cặp
            t -= 1 / FPS
        got = frame_at(path, tl.starts[i] + t - .5 / FPS)

        def compare(warm):
            if warm:                             # lớp tĩnh được nướng một lần ở khung đầu cú máy, nên vẽ lần lượt từ đầu cú máy như lúc dựng
                for f in range(round((t - shot['t0']) * FPS) % 2, round((t - shot['t0']) * FPS), 2):
                    r.frame(shot['t0'] + f / FPS)
            small = {k: r.frame(t + k / FPS).resize(480, 270, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)).toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32) for k in (-3, -1, 0, 1, 3)}
            return {k: psnr(got, v) for k, v in small.items()}

        def fits(s):
            return s[0] >= max(s.values()) - .3 and s[0] > 33
        s = compare(False)
        if not fits(s):
            r = Renderer(c)
            s = compare(True)
        rows.append(dict(line=ln['key'], t=round(tl.starts[i] + t, 3), psnr={str(k): round(v, 1) for k, v in s.items()}, ok=fits(s)))
    return rows


def lipsync(tl, stems):
    """Độ mở miệng đang vẽ so với năng lượng stem thoại đã trộn, tính độ trễ tốt nhất theo khung."""
    x, sr = sf.read(stems / 'dialogue.wav', dtype='float32')
    x = x.mean(axis=1)
    hop = sr // FPS
    env = np.sqrt([np.mean(x[i:i + hop] ** 2) if i + hop <= len(x) else 0 for i in range(0, len(x), hop)])
    rows = []
    for i, c in enumerate(tl.comps):
        for ln in c.lines:
            if not ln['track'] or ln['who'] not in c.actors:
                continue
            o = np.array([f['open'] for f in ln['track']['frames']])
            a = round((tl.starts[i] + ln['t0']) * FPS)
            best = []
            for lag in range(-5, 6):
                e = env[max(0, a + lag):a + lag + len(o)]
                n = min(len(e), len(o))
                if n > 5 and e[:n].std() > 1e-6 and o[:n].std() > 1e-6:
                    best.append((float(np.corrcoef(np.sqrt(e[:n]), o[:n])[0, 1]), lag))
            if best:
                r0 = next(r for r, lag in best if lag == 0)
                r, lag = max(best)
                rows.append(dict(line=ln['key'], r_at_zero=round(r0, 2), best_lag_frames=lag, r_best=round(r, 2)))
    return rows


def passed_receipts():
    """Mã có biên nhận đạt, và mã nguồn của nó chưa đổi từ lúc kiểm."""
    from ..matrix.registry_csv import receipts
    got = receipts()
    now = registry.fingerprint([i for i, r in got.items() if r['code'] and i in registry.load_all()])
    return {i for i, r in got.items() if r['ok'] and (not r['code'] or r['code'] == now.get(i))}


def text_clash(tl, cues):
    """Chữ dựng trong hình nằm vào vùng phụ đề đúng lúc phụ đề hiện. Phụ đề cỡ điện thoại chiếm từ y≈966 (một dòng) hoặc y≈900 (hai dòng)."""
    out = []
    for i, c in enumerate(tl.comps):
        for q in c.d['titles']:
            t0, t1 = tl.starts[i] + c.when(q['t0']), tl.starts[i] + c.when(q['t1'])
            for a, b, text in cues:
                if min(t1, b) - max(t0, a) > .2 and q['y'] + .28 * q['size'] > (960 if '\n' not in text else 895):
                    out.append(dict(scene=c.d['id'], title=q['s'], y=q['y'], subtitle=text, at=round(max(t0, a), 2)))
    return out


def in_sync(r):
    """Khớp khi tương quan rõ và đỉnh nằm trong ±2 khung, hoặc đỉnh bằng phẳng mà tại 0 vẫn rất cao."""
    return r['r_best'] >= .35 and (abs(r['best_lag_frames']) <= 2 or r['r_at_zero'] >= max(.6, r['r_best'] - .05))


def check(film_id):
    from ..audio import srt
    folder = OUT / film_id
    mp4 = folder / f'{film_id}.mp4'
    film = F.load(film_id)
    tl = F.Timeline(film, json.loads((folder / 'audio.json').read_text()))
    sha = hashlib.sha256(mp4.read_bytes()).hexdigest()
    checks, info = {}, {}
    probe = json.loads(sh(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(mp4)])[0])
    v = next(s for s in probe['streams'] if s['codec_type'] == 'video')
    a = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
    info.update(duration=round(float(probe['format']['duration']), 3), planned=round(tl.dur, 3), frames=int(v['nb_frames']), planned_frames=tl.frames, bitrate_mbps=round(int(probe['format']['bit_rate']) / 1e6, 2),
                bytes=mp4.stat().st_size, video=f"{v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']} {v['pix_fmt']} {v.get('color_space')}", audio=f"{a['codec_name']} {a['sample_rate']} {a['channels']}ch")
    checks['1920×1080, 24 fps, H.264, yuv420p'] = (v['width'], v['height'], v['r_frame_rate'], v['codec_name'], v['pix_fmt']) == (W, HGT, '24/1', 'h264', 'yuv420p')
    checks['đủ số khung theo bảng thời gian'] = info['frames'] == tl.frames
    if film_id.startswith('EN-'):
        checks['thời lượng 12–15 phút'] = 720 <= info['duration'] <= 900
    elif not film_id.startswith('KIEM'):      # phim kiểm vài giây: không áp mục này, cũng không tính là đạt
        checks['thời lượng 3–5 phút'] = 180 <= info['duration'] <= 300
    checks['tiếng và hình dài bằng nhau'] = abs(float(a['duration']) - float(v['duration'])) < .1
    _, err = sh(['ffmpeg', '-hide_banner', '-nostats', '-i', str(mp4), '-vf', 'scale=480:-2,blackdetect=d=0.6:pix_th=0.06,freezedetect=n=0.0004:d=2.5', '-af', 'ebur128=peak=true', '-f', 'null', '-'])
    info['black'] = [dict(start=float(x), duration=float(y)) for x, y in re.findall(r'black_start:([\d.]+).*?black_duration:([\d.]+)', err)]
    info['freeze'] = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', err)]
    tail = err[err.rfind('Integrated loudness'):]
    info['lufs'], info['true_peak'] = float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail)[1]), float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', tail)[1])
    checks['không khung đen ngoài ý'] = not info['black']
    checks['không đứng hình quá 2,5 giây'] = not info['freeze']
    info['flash'] = chop.phim(mp4)          # đo sàng cho người nhạy sáng, không thay chứng nhận
    checks['không chớp sáng quá 3 lần/giây trên 25% một vùng nhìn'] = info['flash']['o10'] < .25
    checks['giải mã sạch'] = not re.search(r'(?i)error|corrupt|invalid', re.sub(r'(?m)^.*(ebur128|Parsed_|Stream|Metadata|title|comment).*$', '', err))
    checks['âm lượng −15 ±0,7 LUFS, đỉnh ≤ −1 dBTP'] = abs(info['lufs'] + 15) <= .7 and info['true_peak'] <= -1.
    rep = json.loads((folder / 'stems/report.json').read_text())
    info['mix'] = {k: rep.get(k) for k in ('lufs', 'true_peak_dbtp', 'voice_over_music_db', 'stem_sum_error_db', 'quiet', 'warnings')}
    checks['ba stem cộng lại đúng bản trộn'] = rep['stem_sum_error_db'] < -60
    checks['bản trộn đạt mốc tự kiểm'] = bool(rep['ok'])
    text = (folder / f'{film_id}.srt').read_bytes().decode('utf-8')
    issues = srt.check(text, tl.dur)
    info['srt_issues'], info['srt_cues'] = issues, len(srt.parse(text))
    checks['SRT UTF-8 đúng khuôn'] = not issues
    info['text_clash'] = text_clash(tl, srt.parse(text))
    checks['chữ trên hình không đè phụ đề'] = not info['text_clash']
    heard = json.loads((folder / 'dialogue.json').read_text())
    cer = [w['cer'] for w in heard.values() if w.get('cer') is not None]
    info['dialogue'] = dict(lines=len(heard), cer_mean=round(float(np.mean(cer)), 3) if cer else None, doubtful=[dict(key=k, text=w['text'], heard=w['heard'], cer=w['cer']) for k, w in heard.items() if (w.get('cer') or 0) > .2])
    checks['máy nhận dạng lại lời: CER trung bình dưới 0,15'] = bool(cer) and float(np.mean(cer)) < .15
    lips = lipsync(tl, folder / 'stems')
    good = [r for r in lips if in_sync(r)]
    info['lipsync'] = dict(lines=len(lips), within_2_frames=len(good), median_r=round(float(np.median([r['r_at_zero'] for r in lips])), 2) if lips else None, worst=sorted(lips, key=lambda r: r['r_at_zero'])[:5])
    checks['khẩu hình khớp tiếng trong ±2 khung ở ít nhất 90% câu'] = bool(lips) and len(good) >= .9 * len(lips)
    pics = sync_picture(tl, mp4)
    info['picture_sync'] = pics
    checks['khung trong MP4 trùng bảng thời gian'] = all(p['ok'] for p in pics)
    used = tl.assets()
    info['assets'] = used
    receipts = passed_receipts()
    info['assets_without_receipt'] = [i for i in used if i not in receipts and int(i[-3:]) < 900]
    checks['mọi mã tài sản có biên nhận kiểm'] = not info['assets_without_receipt']
    EVID = ENGLISH if film_id.startswith('EN-') else TRIALS
    EVID.mkdir(parents=True, exist_ok=True)
    n = 30
    step = info['duration'] / n
    for name, w, cols, count in (('sheet', 384, 5, n), ('phone', 640, 3, 9)):
        sh(['ffmpeg', '-v', 'error', '-y', '-i', str(mp4), '-vf', f"fps=1/{info['duration'] / count:.4f}:start_time=0:round=down,scale={w}:-2,tile={cols}x{-(-count // cols)}:padding=4", '-frames:v', '1', '-q:v', '4', str(EVID / f'{film_id}.{name}.jpg')])
    out = dict(film=film_id, mp4_sha256=sha, passed=sum(checks.values()), total=len(checks), ok=all(checks.values()), checks=checks, info=info, visual_audio_score=None, human_review='CHỜ NGƯỜI DUYỆT')
    (EVID / f'{film_id}.technical.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    for k, ok in checks.items():
        print('ĐẠT ' if ok else 'HỎNG', k)
    print(f"{out['passed']}/{out['total']} mục kỹ thuật, sha256 {sha[:16]}…, {info['duration']} giây, {info['bytes'] / 1e6:.1f} MB")
    return out


if __name__ == '__main__':
    sys.exit(not all([check(i)['ok'] for i in sys.argv[1:]]))
