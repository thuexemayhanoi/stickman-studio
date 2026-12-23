"""Quét tiền cảnh che người: đặt một người ở từng mark của bối cảnh, khung MS, hai hướng mặt, đo phần thân bị lớp tiền cảnh phủ.

    python -m historical.qa.che 33 76

Báo khi quá 10% cả thân hoặc 6% nửa trên. Chỉ chạy tùy chọn mặc định của bối cảnh. Có thể là chủ ý (người đứng sau bàn, sau bếp):
HC-BG-004 'ban', HC-BG-016 'noi'. HC-BG-020 'ong', 'day' có dây điện tiền cảnh lướt qua người khi quay mặt sang phải.
"""
import sys

import numpy as np

from ..core import registry
from ..core.stage import Compiled, Renderer, Scene
from . import samples  # noqa: F401

CO = (320, 180)


def anh(c):
    return np.asarray(Renderer(c, size=CO).frame(.8).toarray(), dtype=np.int16)[..., :3]


def quet(ma):
    """Danh sách (mark, hướng mặt, phần cả thân, phần nửa trên) bị che quá ngưỡng."""
    def canh(x, mat):
        s = Scene('CHE', bg=ma, look=registry.get(ma).meta.get('look', 'trung_tinh')).cast('a', 'HC-CHR-901', x=x, face=mat, base='HC-MOT-901')
        return Compiled(s.shot('MS', 'a', dur=2.).d)
    out = []
    for mark in list(canh(960, 1).bg.marks):
        for mat in (1, -1):
            c = canh(mark, mat)
            du, giu = anh(c), c.bg.layers
            c.bg.layers = [q for q in giu if q.depth <= 1.0005 or q.live and q.depth < 1.3]
            khac = np.abs(du - anh(c)).max(-1) > 14
            c.bg.layers = giu               # bối cảnh dùng chung trong bộ nhớ: trả lại nguyên vẹn
            x0 = .345 if mat == 1 else .555
            than = khac[int(CO[1] * .24):int(CO[1] * .97), int(CO[0] * x0):int(CO[0] * (x0 + .105))]
            tren = than[:int(len(than) * .55)]
            if than.mean() > .10 or tren.mean() > .06:
                out.append((mark, mat, round(float(than.mean()), 2), round(float(tren.mean()), 2)))
    return out


if __name__ == '__main__':
    bad = 0
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        for mark, mat, a, b in quet(f'HC-BG-{n:03d}'):
            bad += 1
            print(f'HC-BG-{n:03d} {mark!r} mặt {mat:+d}: che {a:.0%} cả thân, {b:.0%} nửa trên', flush=True)
    print(f'{bad} chỗ bị che')
    sys.exit(bool(bad))
