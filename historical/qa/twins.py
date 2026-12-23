"""Dò mã trùng nhau trong một nhóm: đổi màu, đổi tên hay đổi biên độ của mã cũ không được tính là mã mới.

    python -m historical.qa.twins MOT                # cặp gần nhất của mọi mã
    python -m historical.qa.twins MOT 65 89          # chỉ xét các mã trong khoảng, so với cả nhóm
    python -m historical.qa.twins BG --floor         # in khoảng cách nhỏ nhất đang có, dùng để đặt ngưỡng

PRP, WPN, CHR đã có đo bóng dáng trong historical.qa.batch. Công cụ này lo MOT, CAM, BG, VFX.
Khoảng cách 0 là giống hệt. Dưới NGUONG là trùng; máy chỉ bắt được trùng thô, người xem ảnh vẫn phải soát.
"""
import argparse
import math
import sys

import numpy as np
import skia

from ..core import motion, registry, rig
from ..core.draw import Pen
from . import samples  # noqa: F401

NGUONG = dict(MOT=.040, CAM=.10, BG=.22, VFX=.15)
JOINTS = ('pelvis', 'chest', 'head', 'el_n', 'el_f', 'ha_n', 'ha_f', 'kn_n', 'kn_f', 'an_n', 'an_f')
FACE = dict(brow=1., wry=1., sad=1., lid=1.2, smile=1., mouth=1.2, lookx=.8, looky=.8, tear=1., head=1 / 14, roll=1.2, shrug=.6, lean=1 / 14, neck=1 / 18)


def norm(v):
    v = np.asarray(v, float).ravel()
    return v / (np.linalg.norm(v) + 1e-9)


def mot(a):
    clip, spec = a(), registry.get('HC-CHR-901')()
    kind, dur, out = clip['kind'], clip.get('dur', 1.), []
    base = motion.sample('HC-MOT-901', 0)
    for u in np.linspace(0, 1, 13)[:-1]:
        if kind == 'gait':
            p = {**base, **motion.gait(clip['gait'], u * {**motion.GAIT, **clip['gait']}['stride'] * rig.H, rig.H)}
        else:
            c = motion.sample(a.id, u * dur)
            p = {**base, **({k: rig.REST[k] * 0 + base.get(k, rig.REST[k]) + v - rig.REST[k] for k, v in c.items() if k in rig.REST} if clip.get('add') else {k: v for k, v in c.items() if k in rig.REST})}
        if kind == 'face':
            out.append([p.get(k, rig.REST[k]) * w for k, w in FACE.items()])
        else:
            S = rig.solve(spec, p, 0, 0)
            out.append([q / rig.H for j in JOINTS for q in S.pts[j]] + [p.get(k, rig.REST[k]) * w for k, w in {**FACE, 'yaw': 1.2, 'breath': .4}.items()])
    return kind, np.array(out)


def mot_gap(p, q):
    if p[0] != q[0]:
        return 9.
    d = p[1] - q[1]
    if p[0] == 'face':
        return float(np.sqrt((d ** 2).mean()))
    joint = np.sqrt((d[:, :22].reshape(12, 11, 2) ** 2).sum(axis=2))      # ba khớp lệch nhiều nhất ở mỗi mốc, trung bình theo thời gian
    small = np.sort(np.abs(d[:, 22:]), axis=1)[:, -3:].mean()             # gật, liếc, thở: khớp gần như yên, khác ở đầu và mặt
    return float(np.sort(joint, axis=1)[:, -3:].mean() + .12 * small)


def cam(a, dur=5.):
    v = np.array([[(r := {**dict(dx=0, dy=0, zoom=1, rot=0, truot=0), **a(u, u * dur)})['dx'] / 300, r['dy'] / 300, (r['zoom'] - 1) * 2, r['rot'] / 8, r['truot'] / 300] for u in np.linspace(0, 1, 41)])
    return v


def cam_gap(p, q):
    if min(np.abs(p).max(), np.abs(q).max()) < 1e-4:
        return 9.
    dp, dq = np.diff(p, axis=0), np.diff(q, axis=0)             # chỉ khác biên độ thì hướng véc-tơ trùng nhau; vận tốc tách cú đẩy đều khỏi cú đẩy có nhịp
    return float(1 - (np.dot(norm(p), norm(q)) + np.dot(norm(dp), norm(dq))) / 2)


def blur(m, n=1):
    for _ in range(n):
        m = (m + np.roll(m, 1, 0) + np.roll(m, -1, 0) + np.roll(m, 1, 1) + np.roll(m, -1, 1)) / 5
    return m


def bg(a):
    img = skia.Image.open(str(registry.ROOT / f'previews/bg/{a.id}.webp')).resize(160, 90, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    m = img.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(float).mean(axis=2)
    m = m[2:88, 2:78] if m.shape[1] > 100 else m
    gy, gx = np.gradient(blur(m, 1))
    e = blur(np.hypot(gx, gy), 2)[::2, ::2]
    return e - e.mean()


def vfx(a):
    if 'transition' in a.tags:
        img = skia.Image.open(str(registry.ROOT / f'previews/vfx/{a.id}.webp')).resize(96, 54, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
        m = img.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(float).mean(axis=2)
        o = [m[1:26, 1:47], m[1:26, 49:95], m[28:53, 1:47]]         # ô thứ tư của ảnh xem trước để trống, tính vào là báo trùng giả
        return 'chuyển', np.array([q - q.mean() for q in o])
    dur, out = a.meta.get('dur', 3.), []
    for u in (.2, .5, .8):
        s = skia.Surface(480, 270)
        c = s.getCanvas()
        c.clear(skia.Color(118, 118, 118))
        c.scale(.25, .25)
        if not a.meta.get('screen'):
            c.translate(*a.meta.get('at', (1100, 880)))
        a(Pen(c, u * dur))
        m = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(float).mean(axis=2) - 118
        out.append(blur(np.abs(m), 2)[::4, ::4])
    out = np.array(out)
    return 'hiệu ứng', out - .8 * out.mean(axis=(1, 2), keepdims=True)      # lớp phủ kín khung: so chỗ đậm nhạt, giữ lại chút nền để hai màu phẳng vẫn tính là giống


def corr_gap(p, q):
    if isinstance(p, tuple):
        return corr_gap(p[1], q[1]) if p[0] == q[0] else 9.
    return float(1 - np.dot(norm(p), norm(q)))


KIND = dict(MOT=(mot, mot_gap), CAM=(cam, cam_gap), BG=(bg, corr_gap), VFX=(vfx, corr_gap))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('kind', type=str.upper, choices=KIND)
    ap.add_argument('lo', type=int, nargs='?', default=1)
    ap.add_argument('hi', type=int, nargs='?', default=899)
    ap.add_argument('--floor', action='store_true')
    o = ap.parse_args()
    registry._load_kind(o.kind)
    sign, gap = KIND[o.kind]
    have, marks = {i: a for i, a in sorted(registry._ASSETS.items()) if a.kind == o.kind and int(i[-3:]) < 900}, {}
    for i, a in have.items():
        try:
            marks[i] = sign(a)
        except Exception as e:      # noqa: BLE001
            print('không đo được', i, type(e).__name__, e)
    near = {i: min(((gap(marks[i], marks[j]), j) for j in marks if j != i), default=(9., '')) for i in marks if o.lo <= int(i[-3:]) <= o.hi}
    if o.floor:
        v = sorted((d, i, j) for i, (d, j) in near.items())
        print('nhỏ nhất:', [(round(d, 3), i, j) for d, i, j in v[:12]], 'trung vị', round(float(np.median([d for d, *_ in v])), 3))
        return
    bad = [i for i, (d, j) in near.items() if d < NGUONG[o.kind]]
    for i, (d, j) in near.items():
        print('TRÙNG' if i in bad else '  ok ', i, have[i].name[:44], '| gần nhất', j, have[j].name[:34] if j else '', round(d, 3))
    print(f'{len(near) - len(bad)}/{len(near)} khác hẳn, ngưỡng {NGUONG[o.kind]}')
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
