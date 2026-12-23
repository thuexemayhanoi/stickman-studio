"""Gói xem cho người chấm độc lập, rút từ chính MP4 (không rút từ renderer), để chấm mà không cần đọc mã.

    python -m historical.qa.reviewpack WW1-01          # ra out/historical/WW1-01/review/

shots_NN.jpg   ba khung mỗi cỡ máy (đầu, giữa, cuối) kèm giờ
motion_NN.jpg  mỗi cảnh một dải 12 khung liền ở 8 khung/giây, soi chuyển động và chỗ giật
phone_NN.jpg   khung rộng 640 px có phụ đề in sẵn, đúng cỡ xem trên điện thoại
audio.png      phổ bản trộn, độ lớn ngắn hạn, vùng có lời
heard.json     máy nghe lại từng câu từ BẢN TRỘN (có nhạc, tiếng động), so với phụ đề
index.json     sha256 của MP4, giờ từng cảnh và cỡ máy
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

from ..audio import srt, tts
from ..core import registry
from ..pipeline import film as F
from ..pipeline.build import OUT


def grab(mp4, t, w, sub=None):
    vf = f"scale={w}:-2:in_color_matrix=bt709"
    if sub:
        vf = f"subtitles={sub}:force_style='FontName=DejaVu Sans,FontSize=17,Outline=1.4,MarginV=14'," + vf
        cmd = ['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-copyts', '-i', str(mp4)]
    else:
        cmd = ['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', str(mp4)]
    h = round(w * 9 / 16 / 2) * 2
    raw = subprocess.run([*cmd, '-frames:v', '1', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 4) if len(raw) == h * w * 4 else np.zeros((h, w, 4), np.uint8)


def burst(mp4, t, n, fps, w):
    h = round(w * 9 / 16 / 2) * 2
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', str(mp4), '-frames:v', str(n), '-vf', f'fps={fps},scale={w}:-2:in_color_matrix=bt709', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8)
    return a[:len(a) // (h * w * 4) * h * w * 4].reshape(-1, h, w, 4)


def pages(cells, cols, rows, stem):
    """cells: [(ảnh rgba, nhãn)] -> các trang jpg."""
    import skia
    font = skia.Font(skia.Typeface('DejaVu Sans'), 14)
    h, w = cells[0][0].shape[:2]
    made = []
    for p in range(0, len(cells), cols * rows):
        part = cells[p:p + cols * rows]
        s = skia.Surface(cols * w, -(-len(part) // cols) * (h + 20))
        c = s.getCanvas()
        c.clear(0xff101418)
        for k, (px, label) in enumerate(part):
            x, y = k % cols * w, k // cols * (h + 20)
            c.drawImage(skia.Image.fromarray(np.ascontiguousarray(px), colorType=skia.kRGBA_8888_ColorType), x, y)
            c.drawString(label, x + 4, y + h + 15, font, skia.Paint(Color=0xffe8e4d8, AntiAlias=True))
        out = Path(f'{stem}_{p // (cols * rows) + 1:02d}.jpg')
        s.makeImageSnapshot().save(str(out), skia.kJPEG, 86)
        made.append(out.name)
    return made


def sound_page(wav, cues, out):
    a = wav.mean(axis=1)
    sr, dur = 48000, len(a) / 48000
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-lavfi', 'showspectrumpic=s=1800x420:legend=0:scale=log:fscale=log:stop=16000', '-frames:v', '1', str(out)],
                   input=a.astype('<f4').tobytes())
    import skia
    spec = skia.Image.open(str(out))
    s = skia.Surface(1800, 640)
    c = s.getCanvas()
    c.clear(0xff101418)
    c.drawImage(spec, 0, 0)
    hop = sr // 5
    lv = np.array([20 * np.log10(max(1e-5, np.sqrt(np.mean(a[i:i + hop] ** 2)))) for i in range(0, len(a) - hop, hop)])
    for q in cues:
        c.drawRect(skia.Rect.MakeLTRB(q['t0'] / dur * 1800, 424, q['t1'] / dur * 1800, 436), skia.Paint(Color=0xffe0b050))
    path = skia.Path()
    for k, v in enumerate(lv):
        x, y = k * .2 / dur * 1800, 440 + min(170., max(0., (-v - 5) * 3.2))
        path.lineTo(x, y) if k else path.moveTo(x, y)
    c.drawPath(path, skia.Paint(Color=0xff8fd0c8, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, AntiAlias=True))
    font = skia.Font(skia.Typeface('DejaVu Sans'), 13)
    for t in range(0, int(dur) + 1, 10):
        c.drawString(f'{t}s', t / dur * 1800 + 2, 632, font, skia.Paint(Color=0xffe8e4d8))
    s.makeImageSnapshot().save(str(out), skia.kPNG)


def listen(wav, cues, tmp):
    """Nhận dạng lại từng câu ngay trên bản trộn: đo xem nhạc và tiếng động có che lời không."""
    ear, rows = tts.worker(), []
    for q in cues:
        a, b = max(0., q['t0'] - .15), q['t1'] + .15
        sf.write(tmp, wav[int(a * 48000):int(b * 48000)].mean(axis=1), 48000)
        got = ear.ask(op='asr', wav=str(tmp), text=q['say'])
        rows.append(dict(t=round(q['t0'], 2), who=q['who'], text=q['text'], heard=got['heard'], cer=round(tts.cer(got['norm'], got['heard_norm']), 3)))
    tmp.unlink(missing_ok=True)
    return rows


def pack(film_id, ears=True):
    folder = OUT / film_id
    mp4, out = folder / f'{film_id}.mp4', folder / 'review'
    out.mkdir(exist_ok=True)
    for old in out.iterdir():       # thư mục này chỉ chứa thứ công cụ này sinh ra
        old.unlink()
    tl = F.Timeline(F.load(film_id), json.loads((folder / 'audio.json').read_text()))
    shots = [dict(scene=c.d['id'], n=k, size=s['frame'], t0=round(tl.starts[i] + s['t0'], 3), t1=round(tl.starts[i] + s['t1'], 3)) for i, c in enumerate(tl.comps) for k, s in enumerate(c.shots)]
    cells = [(grab(mp4, t, 480), f"{q['scene']}.{q['n']} {q['size']}  {t:.1f}s") for q in shots for t in (q['t0'] + .35, (q['t0'] + q['t1']) / 2, q['t1'] - .35)]
    made = pages(cells, 6, 6, out / 'shots')
    cells = []
    for i, c in enumerate(tl.comps):
        k = max(range(len(c.shots)), key=lambda k: len(c.shots[k]['do']) + .1 * k)
        t = tl.starts[i] + c.shots[k]['t0'] + .5
        cells += [(f, f"{c.d['id']}.{k}  {t + j / 8:.2f}s") for j, f in enumerate(burst(mp4, t, 12, 8, 320))]
    made += pages(cells, 6, 8, out / 'motion')
    lines = [dict(t0=tl.starts[i] + ln['t0'], t1=tl.starts[i] + ln['t1'], who=ln.get('who') or 'KE', text=ln['text'], say=ln.get('say') or ln['text']) for i, c in enumerate(tl.comps) for ln in c.lines]
    sub = str(folder / f'{film_id}.srt')
    made += pages([(grab(mp4, (q['t0'] + q['t1']) / 2, 640, sub), f"{q['t0']:.1f}s {q['who']}") for q in lines[::2]], 3, 5, out / 'phone')
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(mp4), '-map', 'a:0', '-ar', '48000', '-ac', '2', '-f', 'f32le', '-'], capture_output=True).stdout
    wav = np.frombuffer(raw, '<f4').reshape(-1, 2)
    sound_page(wav, lines, out / 'audio.png')
    rows = listen(wav, lines, out / 'cau.wav') if ears else []
    if rows:
        (out / 'heard.json').write_text(json.dumps(dict(cer_mean=round(float(np.mean([r['cer'] for r in rows])), 3), lines=rows), ensure_ascii=False, indent=1))
    (out / 'index.json').write_text(json.dumps(dict(film=film_id, mp4=str(mp4), mp4_sha256=hashlib.sha256(mp4.read_bytes()).hexdigest(), duration=tl.dur, srt=sub, shots=shots, files=made + ['audio.png'], heard_from_mix=bool(rows)), ensure_ascii=False, indent=1))
    print(film_id, len(shots), 'cỡ máy,', len(made) + 1, 'ảnh', f"CER trên bản trộn {np.mean([r['cer'] for r in rows]):.3f}" if rows else '')


if __name__ == '__main__':
    registry.load_all()
    for i in [a for a in sys.argv[1:] if not a.startswith('-')]:
        pack(i, ears='--no-ears' not in sys.argv)
