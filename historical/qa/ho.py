"""Dò chỗ hở của bối cảnh: tô nền lót bằng màu hồng rồi đếm phần khung lộ hồng ở nhiều thế máy.

    python -m historical.qa.ho 1 120

Thế máy: khung toàn, máy lùi (z .8), máy nhìn cao và thấp ở giữa và hai bên, rồi MS cả hai hướng ở mark ngoài cùng.
Chỉ chạy tùy chọn mặc định. Báo khi hở quá 0,1% khung, và báo "lót đè" khi lớp lót tự động (core/underlay.py) đổi điểm ảnh ở chỗ vốn không hở.
"""
import sys

import numpy as np
import skia

from ..core import registry
from ..core.stage import Compiled, Renderer, Scene
from . import samples  # noqa: F401

MAY = [(960, 540, 1.), (960, 500, .8), (960, 300, 1.3), (300, 300, 1.3), (1620, 300, 1.3), (300, 800, 1.3), (1620, 800, 1.3), (960, 150, 1.6), (960, 1000, 1.6)]
CO = (320, 180)


def quet(ma):
    look = registry.get(ma).meta.get('look', 'trung_tinh')
    marks = sorted(Compiled(Scene('HO', bg=ma, look=look).cast('a', 'HC-CHR-901', x=960).shot('MS', 'a', dur=1.).d).bg.marks.items(), key=lambda q: q[1][0])
    canh = [(f'máy {x},{y} z{z}', dict(at=(x, y, z)), 960, 1) for x, y, z in MAY] + [(f"MS '{m}' mặt {f:+d}", None, m, f) for m in dict.fromkeys(q[0] for q in (marks[:1] + marks[-1:])) for f in (1, -1)]
    out = []
    for ten, at, x, f in canh:
        s = Scene('HO', bg=ma, look=look).cast('a', 'HC-CHR-901', x=x, face=f, base='HC-MOT-901', hidden=at is not None)
        s = s.shot('AT', dur=2., **at) if at else s.shot('MS', 'a', dur=2.)
        c = Compiled(s.d)
        a, giu = [], c.bg.sky
        for mau in ('#ff00ff', '#00ff00'):              # điểm nào đổi theo màu lót là điểm hở
            c.bg.sky = mau
            a.append(Renderer(c, size=CO).frame(.8).toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(int))
        ho = np.abs(a[0] - a[1]).max(-1) > 60
        lot, c.bg.lot = c.bg.lot, []                    # lần ba không lót: soi lớp lót có đè lên hình thật không
        c.bg.sky = '#ff00ff'
        khong = Renderer(c, size=CO).frame(.8).toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(int)
        c.bg.sky = '#00ff00'
        kin = np.abs(khong - Renderer(c, size=CO).frame(.8).toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(int)).max(-1) < 4
        c.bg.sky, c.bg.lot = giu, lot
        de = kin & (np.abs(khong - a[0]).max(-1) > 24)
        if de.mean() > .015:            # dưới mức này chỉ là một vệt mảnh đúng mép chân lớp, mắt không thấy
            ys, xs = np.nonzero(de)
            out.append((ten + ' LÓT ĐÈ', float(de.mean()), tuple(int(q * 6) for q in (xs.min(), ys.min(), xs.max(), ys.max()))))
        if ho.mean() > .001:
            ys, xs = np.nonzero(ho)
            out.append((ten, float(ho.mean()), tuple(int(q * 6) for q in (xs.min(), ys.min(), xs.max(), ys.max()))))
    return out


if __name__ == '__main__':
    bad = 0
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        for ten, k, o in quet(f'HC-BG-{n:03d}'):
            bad += 1
            print(f'HC-BG-{n:03d} {ten}: hở {k:.1%} khung, ô {o}', flush=True)
    print(f'{bad} chỗ hở')
    sys.exit(bool(bad))
