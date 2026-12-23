"""Diễn tập: storyboard một ảnh mỗi shot, cỡ nhỏ, chạy trong vài giây trước khi render thật.

    python -m historical.pipeline.rehearse WW1-01 [--scenes S1 S2] [--per 2] [--out file.jpg]

Tài sản chưa dựng xong được thay bằng khối tạm và liệt kê ra. Câu chưa đọc thì ước độ dài theo số tiếng.
"""
import argparse
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import skia

from ..core import registry
from ..core.stage import HGT, W, Renderer
from . import film as F
from .build import OUT

STAND_IN = dict(CHR='HC-CHR-902', MOT='HC-MOT-901', CAM='HC-CAM-901', BG='HC-BG-990')
PLACE, MISSING = {}, None


def _marks():
    for line in (registry.ROOT / 'matrix/core_400.txt').read_text().splitlines():
        m = re.match(r'(HC-BG-\d+).*mark: (.+)', line)
        if m:
            PLACE[m[1]] = [q.strip() for q in m[2].split(',')]


def soften():
    """Mã chưa có -> khối tạm. Chỉ dùng khi diễn tập, build thật vẫn báo lỗi."""
    from ..qa import batch, samples  # noqa: F401
    if MISSING is not None:
        return MISSING
    globals()['MISSING'] = missing = set()
    _marks()
    real = registry.get

    def get(i):
        try:
            return real(i)
        except KeyError:
            missing.add(i)
            kind = i.split('-')[1]
            if kind == 'BG':
                def bg(b, **k):
                    real('HC-BG-990')(b)
                    names = PLACE.get(i, [])
                    for n, name in enumerate(names):
                        b.mark(name, 1920 * (n + 1) / (len(names) + 1), 880)
                return registry.Asset(i, i, 'ALL', bg, '')
            if kind in ('PRP', 'WPN'):
                return registry.Asset(i, i, 'ALL', lambda g, **k: g.rect(-45, -80, 90, 80, '#7a6a52'), '', meta=dict(w=90, h=80))
            if kind == 'VFX':
                return registry.Asset(i, i, 'ALL', (lambda g, a, b, u, **k: g.image(b if u > .5 else a)) if 21 <= int(i[-3:]) <= 30 else (lambda g, dur, **k: None), '', tags=('transition',) if 21 <= int(i[-3:]) <= 30 else ())
            return real(STAND_IN[kind])
    for mod in [m for n, m in sys.modules.items() if n.startswith('historical.') and getattr(m, 'get', None) is real]:
        mod.get = get
    return missing


def voices(film, folder):
    path, audio = folder / 'audio.json', {}
    if path.exists():
        audio = json.loads(path.read_text())
    guess = []
    for ln in F.speech(film):
        wav = folder / 'dialogue' / f"{ln['key']}.wav"
        if ln['key'] in audio:
            continue
        if wav.exists():
            import soundfile
            audio[ln['key']] = dict(dur=soundfile.info(str(wav)).duration)
        else:
            guess.append(ln['key'])
            audio[ln['key']] = dict(dur=.35 + len(re.findall(r'\w+', ln['text'])) / 3.9)
    return audio, guess


def shots(film_id, i, per):
    missing = soften()
    film = F.load(film_id)
    audio, _ = voices(film, OUT / film_id)
    tl = F.Timeline(film, audio)
    c, r, out = tl.comps[i], Renderer(tl.comps[i], (640, 360)), []
    font = skia.Font(skia.Typeface('DejaVu Sans'), 17)
    for n, s in enumerate(c.shots):
        for k in range(per):
            t = s['t0'] + (s['t1'] - s['t0']) * (k + .55) / (per + .1)
            surf = skia.Surface(640, 384)
            g = surf.getCanvas()
            g.clear(0xff101418)
            g.drawImage(r.frame(t), 0, 0)
            said = ' / '.join(f"{ln['who']}" for ln in c.lines if s['t0'] <= ln['t0'] < s['t1'])
            g.drawString(f"{c.d['id']}.{n} {s.get('frame', '')} {tl.starts[i] + t:.1f}s ({s['t1'] - s['t0']:.1f}s) {said}", 8, 378, font, skia.Paint(Color=0xffe8dfcc, AntiAlias=True))
            out.append(surf.makeImageSnapshot().encodeToData(skia.kJPEG, 82).bytes())
    return out, sorted(missing)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('film')
    ap.add_argument('--scenes', nargs='*')
    ap.add_argument('--per', type=int, default=1)
    ap.add_argument('--cols', type=int, default=4)
    ap.add_argument('--jobs', type=int, default=3)
    ap.add_argument('--out')
    o = ap.parse_args()
    soften()
    film = F.load(o.film)
    audio, guess = voices(film, OUT / o.film)
    tl = F.Timeline(film, audio)
    for c, at in zip(tl.comps, tl.starts):
        print(f"{c.d['id']} {at:6.1f}s +{c.dur:5.1f}s {c.d['title']}")
    print(f'Tổng {tl.dur:.1f}s = {tl.dur / 60:.2f} phút, {len(guess)} câu ước độ dài', *tl.problems(), sep='\n  ')
    pick = [i for i, c in enumerate(tl.comps) if not o.scenes or c.d['id'] in o.scenes]
    with ProcessPoolExecutor(o.jobs) as pool:
        got = list(pool.map(shots, [o.film] * len(pick), pick, [o.per] * len(pick)))
    print('Còn thiếu:', ' '.join(sorted({m for _, q in got for m in q})) or 'không')
    pics = [skia.Image.MakeFromEncoded(skia.Data(b)) for q, _ in got for b in q]
    surf = skia.Surface(640 * o.cols, 384 * -(-len(pics) // o.cols))
    for n, p in enumerate(pics):
        surf.getCanvas().drawImage(p, 640 * (n % o.cols), 384 * (n // o.cols))
    path = Path(o.out or OUT / o.film / 'storyboard.jpg')
    path.parent.mkdir(parents=True, exist_ok=True)
    img = surf.makeImageSnapshot()
    if img.width() > 1920:
        img = img.resize(1920, round(img.height() * 1920 / img.width()), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    img.save(str(path), skia.kJPEG, 84)
    print(path, len(pics), 'shot')


if __name__ == '__main__':
    sys.exit(main())
