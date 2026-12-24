"""Đo chớp sáng (người nhạy sáng): bao nhiêu phần khung đổi sáng qua lại quá 3 lần trong một giây.

    python -m historical.qa.chop VFX 31 60           # các mã 031..060
    python -m historical.qa.chop VFX 73 100 112 --only
    python -m historical.qa.chop WW1-01              # file MP4 đã dựng của một phim; qa.technical cũng gọi phép đo này

Cách đo: 24 khung/giây, độ chói tương đối (sRGB sang tuyến tính), lưới 32×18 ô. Một lượt đổi là chói lên hay xuống từ 10% trắng
trở lên, bên tối dưới 80%; hai lượt ngược chiều là một lần chớp. Cửa sổ một giây trượt từng khung, lấy giây xấu nhất.
  >3    % khung chớp quá 3 lần trong cùng một giây
  >=3   như trên, tính cả đúng 3 lần (sát ngưỡng)
  o10   phần bị quá 3 lần trong ô xấu nhất rộng 1/3 × 1/3 khung (cỡ vùng nhìn 10 độ); từ 25% là VUOT, còn lại ghi 'sat' nếu tính cả đúng 3 lần thì tới 25%
Hiệu ứng đo trong cảnh kiểm của qa.batch, chuyển cảnh đo giữa hai ảnh nguồn thật. Đây là phép đo sàng, không thay chứng nhận nhạy sáng;
không xét riêng chớp đỏ bão hòa. `do(X, fps)` nhận mảng độ chói [khung, cao, rộng] bất kỳ nên dùng được cho phim.
"""
import argparse
import subprocess
import sys

import numpy as np
import skia

from ..core import registry
from ..core.draw import Pen
from ..core.stage import HGT, W, Compiled, Renderer, Scene
from . import samples  # noqa: F401
from .batch import scene_for

FPS, LUOI, BUOC = 24, (32, 18), .10
TUYEN = np.where(np.arange(256) / 255 <= .04045, np.arange(256) / 255 / 12.92, ((np.arange(256) / 255 + .055) / 1.055) ** 2.4).astype(np.float32)
MIP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def choi(img, luoi=LUOI):
    """Ảnh skia thành lưới độ chói tương đối 0..1."""
    w, h = luoi
    if (img.width(), img.height()) != (w * 10, h * 10):
        img = img.resize(w * 10, h * 10, MIP)
    a = TUYEN[img.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]] @ np.array([.2126, .7152, .0722], np.float32)
    return a.reshape(h, 10, w, 10).mean((1, 3))


def do(X, fps=FPS):
    """X: độ chói [khung, cao, rộng]. Trả dict tỉ lệ (0..1) và giây xấu nhất."""
    X = np.asarray(X, float)
    lo, hi, d, E = X[0].copy(), X[0].copy(), np.zeros(X.shape[1:], int), np.zeros(X.shape, int)
    for i, v in enumerate(X):
        lo, hi = np.minimum(lo, v), np.maximum(hi, v)
        down, up = (d >= 0) & (hi - v >= BUOC) & (v < .8), (d <= 0) & (v - lo >= BUOC) & (lo < .8)
        E[i], d = down | up, np.where(down, -1, np.where(up, 1, d))
        lo, hi = np.where(down | up, v, lo), np.where(down | up, v, hi)
    S = np.concatenate([np.zeros((1,) + X.shape[1:], int), E.cumsum(0)])
    n = S[np.minimum(np.arange(len(X)) + fps, len(X))] - S[:-1]                # số lượt đổi trong giây bắt đầu từ mỗi khung
    bw, bh = -(-X.shape[2] // 3), X.shape[1] // 3

    def o10(m):
        c = np.pad(m.astype(float), ((0, 0), (1, 0), (1, 0))).cumsum(1).cumsum(2)
        return ((c[:, bh:, bw:] - c[:, :-bh, bw:] - c[:, bh:, :-bw] + c[:, :-bh, :-bw]) / (bw * bh)).max()
    over, near = n > 6, n >= 6
    return dict(qua=over.mean((1, 2)).max(), sat=near.mean((1, 2)).max(), o10=o10(over), o10sat=o10(near), giay=float(over.mean((1, 2)).argmax() / fps) if over.any() else float(near.mean((1, 2)).argmax() / fps), max=n.max() / 2)


def phim(path, dai=500):
    """Đo thẳng trên file MP4. Trả dict của `do`, thêm danh sách giây vượt ngưỡng."""
    w, h = LUOI
    size, X = w * h * 300, []
    with subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(path), '-vf', f'scale={w * 10}:{h * 10}:flags=area', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE) as p:
        while buf := p.stdout.read(size * dai):             # đọc từng khúc: phim 15 phút không phải nằm trọn trong RAM
            raw = np.frombuffer(buf, np.uint8).reshape(-1, h * 10, w * 10, 3)
            X.append((TUYEN[raw] @ np.array([.2126, .7152, .0722], np.float32)).reshape(-1, h, 10, w, 10).mean((2, 4)))
    if p.returncode:
        raise RuntimeError(f'ffmpeg hỏng khi đọc {path}')
    X = np.concatenate(X)
    r = {k: float(v) for k, v in do(X).items()}
    r['vuot'] = [round(i / FPS, 1) for i in range(0, len(X), FPS) if do(X[max(0, i - FPS):i + 2 * FPS])['o10'] >= .25]
    return r


def khung(a):
    """Lần lượt mọi khung 24 fps của một mã hiệu ứng, trong cảnh kiểm của qa.batch."""
    s, _ = scene_for(a)
    if 'transition' in a.tags:
        s.shot('AT', at=(960, 600, 1.1), dur=1.)
        two = Scene('QA-B', bg='HC-BG-990', look='cq_ngay_gio').cast('a', 'HC-CHR-902', x=1000, base='HC-MOT-901').shot('MS', on='a', dur=1.)
        one, two = (Renderer(Compiled(q.d)).frame(.5) for q in (s, two))
        n = round(a.meta.get('dur', 1.) * FPS)
        for i in range(-FPS // 2, n + FPS // 2):          # nửa giây ảnh tĩnh hai bên như khi ghép phim
            surf = skia.Surface(W, HGT)
            a(Pen(surf.getCanvas(), min(1., max(0., i / n))), one, two, min(1., max(0., i / n)))
            yield surf.makeImageSnapshot()
        return
    comp = Compiled(s.d)
    r = Renderer(comp, (LUOI[0] * 10, LUOI[1] * 10))
    for i in range(int(comp.dur * FPS)):
        yield r.frame(i / FPS)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('kind', help='VFX hoặc mã phim đã dựng')
    p.add_argument('so', type=int, nargs='*')
    p.add_argument('--only', action='store_true', help='các số là danh sách mã, không phải khoảng')
    o = p.parse_args()
    if o.kind != 'VFX':
        r = phim(registry.ROOT.parent / f'out/historical/{o.kind}/{o.kind}.mp4')
        print(f"{o.kind}: ô xấu nhất {r['o10']:.1%} quá 3 lần/giây (ngưỡng 25%), giây xấu nhất {r['giay']:.1f}", '| VUOT ở ' + str(r['vuot']) if r['vuot'] else '| đạt')
        sys.exit(bool(r['vuot']))
    registry._load_kind(o.kind)
    lo, hi = (o.so + [1, 999])[:2] if o.so else (1, 899)
    ids = [f'HC-{o.kind}-{n:03d}' for n in (o.so if o.only else range(lo, hi + 1))]
    bad = 0
    print('mã               >3     >=3    o10   o10>=3  lần/s  giây')
    for i in ids:
        if i not in registry._ASSETS:
            continue
        r = do(np.stack([choi(q) for q in khung(registry.get(i))]))
        note = 'VUOT' if r['o10'] >= .25 else 'sat' if r['o10sat'] >= .25 else ''
        bad += note == 'VUOT'
        print(f"{i}  {r['qua']:6.1%} {r['sat']:6.1%} {r['o10']:6.0%} {r['o10sat']:6.0%} {r['max']:6.1f} {r['giay']:6.2f}  {note}", flush=True)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
