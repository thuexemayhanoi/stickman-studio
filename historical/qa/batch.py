"""Kiểm một lô tài sản hình: dựng mỗi mã trong cảnh thật, đo dáng, ghi ảnh mẫu và biên nhận.

    python -m historical.qa.batch prp 01            # historical/assets/prp/batch_01.py
    python -m historical.qa.batch wpn 02 --only HC-WPN-031,HC-WPN-032
    python -m historical.qa.batch chr 01 --sheet /đường/dẫn.jpg   # thêm bảng ảnh ghép để xem một lượt

Ảnh mẫu: historical/previews/<loại>/<ID>.webp. Biên nhận: historical/qa/evidence/<LOẠI>-batch_NN.json.
Máy chỉ kiểm được kỹ thuật (có hình, không lỗi, không trùng dáng, đủ tương phản cỡ điện thoại); điểm thẩm mỹ để trống.
"""
import argparse
import hashlib
import importlib
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import skia

from ..core import motion, registry, rig
from ..core.draw import Pen, color
from ..core.look import LOOKS
from ..core.stage import HGT, W, Backdrop, Compiled, Renderer, Scene

ROOT = registry.ROOT
PV = (800, 450)
LOOK = {'WW1': 'ww1_van_phong', 'WW2': 'ww2_pho_mua', 'WW3': 'ww3_ga_dem', 'MED': 'med_lang_chieu', 'CQ': 'cq_ngay_gio', 'ALL': 'trung_tinh'}
SAME = {'PRP': .90, 'WPN': .90, 'CHR': .965}


@registry.asset('HC-BG-990', 'Phông kiểm trơn', era='ALL', basis='phông kỹ thuật, không tính vào tổng')
def plain(b, c='#a39a8b'):
    def back(g):
        g.vgrad(-6000, -5000, 14000, 4702, [c, c])                     # phủ rộng cho vật rất lớn: máy lùi xa vẫn không hở phông
        g.vgrad(-6000, -300, 14000, 1190, [c, '#c9c0ae'])

    def floor(g):
        g.vgrad(-6000, 880, 14000, 520, ['#8a8072', '#6d6458'])
        g.vgrad(-6000, 1398, 14000, 4000, ['#6d6458', '#6d6458'])
    b.layer(.5, back)
    b.layer(1., floor)


def arr(img):
    return img.toarray(colorType=skia.kRGBA_8888_ColorType)


def shrink(img, size=PV):
    return img.resize(*size, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))


def panels(images, cols):
    """Ghép ảnh cùng cỡ vào khung mẫu 800×450."""
    rows = -(-len(images) // cols)
    s = skia.Surface(*PV)
    c = s.getCanvas()
    c.clear(color('#16161a'))
    w, h = PV[0] / cols, PV[1] / rows
    for i, im in enumerate(images):
        k = max(w / im.width(), h / im.height())
        x, y = (i % cols) * w, (i // cols) * h
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(x + 1, y + 1, w - 2, h - 2))
        iw, ih = im.width() * k, im.height() * k
        c.drawImageRect(im, skia.Rect.MakeXYWH(x + (w - iw) / 2, y + (h - ih) / 2, iw, ih),
                        skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint())
        c.restore()
    return s.makeImageSnapshot()


def silhouette(draw, size=360, scale=1., ground=.78):
    """Bóng dáng chuẩn hóa: (mặt nạ 64×64 bám khung hình, tỉ lệ khung, diện tích px, số màu)."""
    s = skia.Surface(size * 4, size * 4)
    c = s.getCanvas()
    c.translate(size * 2, size * 4 * ground)
    c.scale(scale, scale)
    draw(Pen(c, .4))
    a = arr(s.makeImageSnapshot())
    m = a[..., 3] > 90
    if not m.any():
        return None
    ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    crop = m[y0:y1, x0:x1]
    side = max(crop.shape)
    pad = np.zeros((side, side), bool)
    oy, ox = (side - crop.shape[0]) // 2, (side - crop.shape[1]) // 2
    pad[oy:oy + crop.shape[0], ox:ox + crop.shape[1]] = crop
    idx = (np.arange(64) * side / 64).astype(int)
    edge = x0 == 0 or y0 == 0 or x1 == size * 4 or y1 == size * 4
    return dict(mask=pad[np.ix_(idx, idx)], w=int(x1 - x0), h=int(y1 - y0), area=int(m.sum()), clipped=bool(edge))


def iou(a, b):
    return float((a & b).sum() / max(1, (a | b).sum()))


def scene_for(a):
    """Cảnh kiểm tự động cho một mã, chạy bằng đúng renderer sản xuất. Trả (Scene, [mốc giây])."""
    k, look = a.kind, a.meta.get('look') or LOOK[a.era]
    s = Scene(f'QA-{a.id}', a.name, bg='HC-BG-990', look=look)
    who = a.meta.get('who', 'HC-CHR-901')
    stand = 'HC-MOT-901'
    if k == 'CHR':
        s.cast('a', a.id, x=760, face=1, base=a.meta.get('base') or stand).cast('b', a.id, x=1800, face=-1, base=stand)
        s.shot('AT', at=(960, 700, 1.9), dur=2., do=[(.0, 'a', 'move', 1050)])
        s.shot('CU', on='b', dur=1.5, do=[(0, 'b', 'look', 'cam')])
        return s, [1.1, 3.]
    if k == 'MOT':
        clip = a()
        s.cast('a', who, x=960, face=1, base=a.id if clip['kind'] == 'base' else a.meta.get('base') or stand)
        if clip['kind'] == 'gait' and clip['gait'].get('cuoi'):      # dáng đổi dần theo quãng đường: đi hết quãng để ảnh kiểm có cả lúc đầu lẫn lúc cuối
            xa = clip['gait']['cuoi'][0] * 330
            lau = xa / (clip['gait'].get('speed', .62) * 330)
            s.d['cast']['a']['x'] = 960 - xa / 2
            s.shot('AT', at=(960, 700, 1.15), dur=lau + .8, do=[(.2, 'a', 'move', 960 + xa / 2, dict(gait=a.id))])
            return s, [.2 + lau * q for q in (.08, .36, .64, .92)]
        if clip['kind'] == 'gait':
            s.d['cast']['a']['x'] = 700
            s.shot('AT', at=(960, 720, 2.1), dur=3., do=[(.2, 'a', 'move', 1300, dict(gait=a.id)), *((t, 'a', *lenh) for t, *lenh in a.meta.get('kem', ()))])
            return s, [.6, 1., 1.4, 1.8]
        cao = motion.height_of(registry.get(who)())
        x0 = s.d['cast']['a']['x'] = 960 - cao / 2 * next((q[2] for q in reversed(a.meta.get('kem', ())) if q[1] == 'move'), 0.)      # đi kèm lệnh move: canh cho quãng đi nằm giữa khung
        d = clip.get('dur', 1.)
        frame = 'MCU' if clip['kind'] == 'face' else 'AT'
        cue = [] if clip['kind'] == 'base' else [(.0, 'a', 'emo' if clip['kind'] == 'face' else 'gesture', a.id)]
        cue += [(t, 'a', 'move', x0 + lenh[1] * cao, *lenh[2:]) if lenh[0] == 'move' else (t, 'a', *lenh) for t, *lenh in a.meta.get('kem', ())]      # lệnh đạo diễn luôn đi kèm mã này: kem=((giây, 'face', -1),); quãng 'move' tính từ chỗ đứng đầu clip, theo chiều cao nhân vật
        for ma, dx, opts in a.meta.get('canh', ()):          # đạo cụ bày sẵn mà clip chạm tới: (mã, lệch x theo chiều cao nhân vật, tham số của s.prop, có thể kèm t0/t1)
            s.prop(ma, x0 + dx * cao, **opts)
        for v, dx, dy, t0, t1 in a.meta.get('vfx', ()):      # hiệu ứng luôn đi kèm: (mã, lệch x, lệch y so với gót chân, từ giây, tới giây)
            s.vfx(v, 960 + dx, 880 + dy, t0=t0, t1=t1)
        s.shot(frame, on='a', at=(960, 720, 2.3), dur=max(1.2, d) + .4, do=cue)
        return s, [d * q + .02 for q in (.12, .38, .62, .88)] if clip['kind'] != 'face' else [.05, .3, .7, 1.1]
    if k == 'BG':
        s.d['bg'] = a.id
        s.cast('a', who, x=820, face=1, base=stand).cast('b', 'HC-CHR-902', x=1080, face=-1, base=stand)
        s.shot('WS', at=(960, 540, 1.), dur=2.)
        s.shot('MCU', on='a', dur=2.)
        s.d['shots'][0]['frame'] = 'AT'
        return s, [.8, 3.]
    if k in ('PRP', 'WPN'):
        size = max(a.meta.get('w', 200), a.meta.get('h', 200))
        s.cast('a', who, x=960 - min(520, size / 2 + 110), face=1, base=stand)
        if a.meta.get('held'):
            s.d['cast']['a'].update(hold={'n': a.id}, x=900)
            s.shot('AT', at=(960, 700, 1.7), dur=2., do=[(0, 'a', 'set', dict(n1=42, n2=48, hn='hold'))])
        else:
            s.prop(a.id, 960, z=20)
            z = min(1.7, 620 / max(330, size))
            s.shot('AT', at=(960, 880 - 300 / max(z, .6) * .62, z), dur=2.)
        return s, [1.]
    if k == 'CAM':
        s.d['bg'] = a.meta.get('bg', 'HC-BG-901')
        if a.meta.get('vat'):                              # cú máy quanh một vật: (mã, x, y, tham số, độ phóng khung)
            vat, x, y, opts, z = a.meta['vat']
            s.prop(vat, x, y=y, **opts)
            s.shot('AT', at=(x, y - 95, z), dur=4., cam=a.id)
            return s, [.1, 1.3, 2.7, 3.9]
        if a.meta.get('luot'):                             # cú máy đứng yên mà đời trôi: mỗi quãng một tốp người, giữa hai quãng là mối nối phim
            moc = (0., *(u * 4. for u in a.meta['nam']), None)
            for i, (top, t0, t1) in enumerate(zip(a.meta['luot'], moc, moc[1:])):
                for j, (chr, x, face, base) in enumerate(top):
                    s.cast(f'q{i}{j}', chr, x=x, face=face, base=base, hidden=i > 0)
            s.shot('AT', at=a.meta['khung'], dur=4., cam=a.id, do=[(t, f'q{i + n}{j}', viec) for i, t in enumerate(moc[1:-1]) for n, viec in ((0, 'hide'), (1, 'show')) for j in range(len(a.meta['luot'][i + n]))])
            for t in moc[1:-1]:
                s.vfx(a.meta['noi'][0], screen=True, t0=t, t1=t + a.meta['noi'][1], opts=a.meta['noi'][2])
            return s, [.1, *(t + .15 for t in moc[1:-1]), 3.9]
        s.cast('a', who, x=880, face=1, base=stand).cast('b', 'HC-CHR-902', x=1160, face=-1, base=stand)
        s.shot('MS', on=['a', 'b'], dur=4., cam=a.id)
        return s, [.1, 2., 3.9]
    if k == 'VFX':
        s.d['bg'] = a.meta.get('bg', 'HC-BG-901')
        s.cast('a', who, x=780, face=1, base=stand)
        d = a.meta.get('dur', 3.)
        if 'transition' in a.tags:
            return s, []
        s.vfx(a.id, *a.meta.get('at', (1100, 880)), screen=a.meta.get('screen', False), z=a.meta.get('z', 60), t1=d)
        s.shot('AT', at=(960, 600, 1.15), dur=d)
        return s, [d * .15, d * .5, d * .85]
    raise ValueError(k)


def check(module, asset_id):
    from . import samples  # noqa: F401  mẫu 9xx dùng làm người mẫu
    importlib.import_module(module)
    a, t0, notes = registry.get(asset_id), time.time(), []
    out = dict(id=a.id, name=a.name, era=a.era, basis=a.basis, tags=list(a.tags), deps=list(a.deps), license=a.license, source=a.source, source_file=str(Path(a.file).relative_to(ROOT.parent)),
               code=registry.fingerprint([a.id])[a.id])
    try:
        if a.kind == 'TPL':
            s, times = a.fn(**a.meta.get('demo', {})), a.meta.get('times')
            comp = Compiled(s.d)
            times = times or [comp.dur * q for q in (.1, .4, .65, .92)]
            r = Renderer(comp)
            shots = [r.frame(t) for t in times]
            out['uses'] = sorted(__import__('historical.core.stage', fromlist=['x']).asset_ids(s.d))
        else:
            s, times = scene_for(a)
            if times:
                comp = Compiled(s.d)
                r = Renderer(comp)
                shots = [r.frame(t) for t in times]
            else:       # chuyển cảnh: hai ảnh nguồn thật
                s.shot('AT', at=(960, 600, 1.1), dur=1.)
                one = Renderer(Compiled(s.d)).frame(.5)
                s2 = Scene('QA-B', bg='HC-BG-990', look='cq_ngay_gio').cast('a', 'HC-CHR-902', x=1000, base='HC-MOT-901')
                two = Renderer(Compiled(s2.shot('MS', on='a', dur=1.).d)).frame(.5)
                shots = []
                for u in (0., .3, .55, .8, 1.):
                    surf = skia.Surface(W, HGT)
                    a(Pen(surf.getCanvas(), u), one, two, u)
                    shots.append(surf.makeImageSnapshot())
                ends = [float(np.abs(arr(shots[i]).astype(int) - arr(q).astype(int)).mean()) for i, q in ((0, one), (-1, two))]
                out['transition_end_error'] = [round(e, 2) for e in ends]
                if max(ends) > 1.5:
                    notes.append(f'đầu/cuối chuyển cảnh chưa trùng ảnh nguồn {ends}')
                shots = shots[1:4]
        cols = 1 if len(shots) == 1 else 2
        sheet = panels(shots, cols)
        folder = ROOT / 'previews' / a.kind.lower()
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f'{a.id}.webp'
        sheet.save(str(path), skia.kWEBP, 72)
        out['preview'], out['preview_sha256'] = str(path.relative_to(ROOT.parent)), hashlib.sha256(path.read_bytes()).hexdigest()
        lum = [arr(shrink(q, (160, 90)))[..., :3].mean(axis=2) for q in shots]
        out['contrast'] = round(float(np.mean([q.std() for q in lum])), 1)
        if len(lum) > 1:
            out['change'] = round(float(np.mean([np.abs(p - q).mean() for p, q in zip(lum, lum[1:])])), 2)
        if a.kind in ('PRP', 'WPN'):
            sil = silhouette(a, scale=min(1., 1100 / max(a.meta.get('w', 300), a.meta.get('h', 300))))
            if sil is None:
                notes.append('không vẽ ra gì')
            else:
                out['size_px'], out['_mask'] = [sil['w'], sil['h']], np.packbits(sil['mask']).tobytes().hex()
                if sil['clipped']:
                    notes.append('tràn khỏi vùng đo, xem lại meta w/h')
        if a.kind == 'CHR':
            spec = a()
            sil = silhouette(lambda g: rig.draw(g, spec, rig.solve(spec, motion.sample('HC-MOT-901', 0), 0, 0)))
            out['size_px'], out['_mask'] = [sil['w'], sil['h']], np.packbits(sil['mask']).tobytes().hex()
        if a.kind == 'VFX' and 'transition' not in a.tags:
            clean = Scene('QA-0', bg=s.d['bg'], look=s.d['look']).shot('AT', at=(960, 600, 1.15), dur=1.)
            clean.d['cast'] = s.d['cast']
            comp0 = Compiled({**s.d, 'vfx': []})
            base = arr(Renderer(comp0).frame(times[1])).astype(int)
            out['effect_delta'] = round(float(np.abs(arr(shots[1]).astype(int) - base)[..., :3].mean()), 2)
            if out['effect_delta'] < .10:
                notes.append('hiệu ứng gần như không thấy')
        if a.kind == 'MOT' and out.get('change', 1) < .05:
            notes.append('chuyển động gần như đứng yên')
    except Exception as error:     # noqa: BLE001  ghi lỗi vào biên nhận thay vì dừng cả lô
        import traceback
        notes.append(f'{type(error).__name__}: {error}')
        print(a.id, traceback.format_exc(limit=-4), file=sys.stderr)
    out['notes'], out['seconds'] = notes, round(time.time() - t0, 2)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('kind')
    ap.add_argument('batch')
    ap.add_argument('--only', default='')
    ap.add_argument('--sheet')
    ap.add_argument('--jobs', type=int, default=2)
    o = ap.parse_args()
    kind = o.kind.upper()
    module = f'historical.assets.{o.kind.lower()}.batch_{o.batch}'
    before = set(registry._ASSETS)
    importlib.import_module(module)
    ids = sorted(i for i, a in registry._ASSETS.items() if i not in before and a.fn.__module__ == module)
    only = set(filter(None, o.only.split(',')))
    with ProcessPoolExecutor(o.jobs) as pool:
        rows = list(pool.map(check, [module] * len(ids), [i for i in ids if not only or i in only]))
    path = ROOT / 'qa/evidence' / f'{kind}-batch_{o.batch}.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    old = {r['id']: r for r in json.loads(path.read_text())['assets']} if path.exists() and only else {}
    old.update({r['id']: r for r in rows})
    rows = [old[i] for i in sorted(old)]
    # trùng dáng: so với mọi biên nhận cùng loại
    pool_ = {r['id']: r for p in path.parent.glob(f'{kind}-batch_*.json') if p != path for r in json.loads(p.read_text())['assets']}
    pool_.update({r['id']: r for r in rows})
    masks = {i: np.unpackbits(np.frombuffer(bytes.fromhex(r['_mask']), np.uint8)).astype(bool) for i, r in pool_.items() if r.get('_mask')}
    for r in rows:
        if r['id'] in masks and len(masks) > 1:
            near, score = max(((j, iou(masks[r['id']], m)) for j, m in masks.items() if j != r['id']), key=lambda q: q[1])
            r['nearest'], r['nearest_iou'] = near, round(score, 3)
            r['notes'] = [n for n in r['notes'] if not n.startswith('dáng quá giống')]
            if score > SAME[kind]:
                r['notes'].append(f'dáng quá giống {near} ({score:.2f})')
        r['technical'] = 'FAIL' if r['notes'] else 'PASS'
        r['human_visual_score'] = None
    path.write_text(json.dumps(dict(batch=f'{kind}-{o.batch}', count=len(rows), assets=rows), ensure_ascii=False, indent=1) + '\n')
    for r in rows:
        print(r['technical'], r['id'], r['name'], '|', r.get('size_px', ''), r.get('nearest_iou', ''), *r['notes'])
    if o.sheet:
        shown = [r for r in rows if r.get('preview')]
        images = [skia.Image.open(str(ROOT.parent / r['preview'])) for r in shown]
        cols, w, h = 5, 384, 216
        surf = skia.Surface(cols * w, -(-len(images) // cols) * (h + 22))
        c = surf.getCanvas()
        c.clear(color('#101014'))
        for n, (im, r) in enumerate(zip(images, shown)):
            x, y = (n % cols) * w, (n // cols) * (h + 22)
            c.drawImageRect(im, skia.Rect.MakeXYWH(x + 2, y + 2, w - 4, h - 4), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint())
            Pen(c).text(f"{r['id'][3:]}  {r['name']}"[:46], x + 6, y + h + 15, 16, align='left')
        surf.makeImageSnapshot().save(o.sheet, skia.kJPEG, 86)
    bad = sum(r['technical'] == 'FAIL' for r in rows)
    print(f'{len(rows) - bad}/{len(rows)} đạt kỹ thuật → {path.relative_to(ROOT.parent)}')
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
