"""Đếm số lần khuỷu lật bên trong một khung (cẳng tay giật) của từng mã MOT, bước 1/24 giây, có nối vòng.

    python3 -m historical.qa.khuyu [từ đến]        # chỉ in mã có lật: {tay: (số lần, quãng nhảy lớn nhất theo H)}
Chữa: khóa phía gập bằng kênh nb/fb (−1 ra sau, +1 ra trước) trong khóa của động tác."""
import math
import sys

from ..core import motion, registry, rig


def dem(clip_id, nguong=.03, chay=2.2):
    c = motion.info(clip_id)
    if c['kind'] not in ('base', 'gesture', 'gait'):
        return {}
    gait = c['kind'] == 'gait'
    dur = c.get('dur', 1.)
    n = 72 if gait else int(dur * 24) + (24 if c.get('loop', c['kind'] == 'base') else 0)
    out = {}
    for s in 'nf':
        prev, pe, k, mx = None, None, 0, 0.
        for f in range(n):
            ch = motion.gait(c['gait'], f / 24 * c['gait'].get('stride', .56) * rig.H, rig.H) if gait else motion.sample(clip_id, f / 24)
            S = rig.solve({}, {**rig.REST, **ch}, 0, 0)
            a, e, h = (S.pts[q + s] for q in ('sh_', 'el_', 'ha_'))
            gap = ((e[0] - a[0]) * (h[1] - e[1]) - (e[1] - a[1]) * (h[0] - e[0])) / S.h ** 2
            if prev is not None and gap * prev < 0 and math.dist(e, pe) / S.h > nguong:
                k, mx = k + 1, max(mx, math.dist(e, pe) / S.h)
            prev, pe = gap, e
        if k:
            out[s] = (k, round(mx, 3))
    return out


def main():
    registry.load_all()
    lo, hi = (int(v) for v in sys.argv[1:3]) if len(sys.argv) > 2 else (1, 240)
    xau = {i: r for i in (f'HC-MOT-{n:03d}' for n in range(lo, hi + 1)) if i in registry._ASSETS and (r := dem(i))}
    for i, r in xau.items():
        print(i, r)
    print(f'{len(xau)} mã có khuỷu lật')


if __name__ == '__main__':
    main()
