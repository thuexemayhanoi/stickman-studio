"""Bộ nhiều dáng trong MỘT mã nhân vật, không sửa lõi.

Một mã CHR là hàm không tham số trả về một spec. Bộ đám đông gói thêm các dáng khác vào chính spec đó:
  - trong `Scene.crowd`, lõi gọi `revary(spec, f'{mã}{thứ tự}')` cho người thứ hai trở đi. Tỉ số `nose` mà revary sinh ra là
    số cố định theo thứ tự, nên đọc ngược được "đây là người thứ mấy" và cho mỗi người một dáng, hết lượt mới lặp lại;
  - vai đứng riêng (`cast`) chọn dáng bằng lệnh có sẵn: do=[(-1, 'KHOA', 'set', {'kieu': '3'})];
  - gọi thẳng: get('HC-CHR-045')(kieu=3).
Dáng 0 lượt đầu vẽ theo đường thường của lõi. Dáng khác: lớp `back` vẽ trọn người thay thế rồi chặn vùng vẽ, lớp `over` mở lại.
"""
import sys
from functools import lru_cache

import skia

from ...core import rig
from ...core.draw import color


@lru_cache(maxsize=64)
def _thu_tu(ma, n=240):
    from ...core.stage import revary
    return {round(revary({'build': {'nose': 1.}}, f'{ma}{i}')['build']['nose'], 9): i for i in range(1, n)}


@lru_cache(maxsize=512)
def _mau(ma, lay, k, vong):
    from ...core.stage import revary
    spec = lay(k)
    if not vong:
        return spec
    out = revary(spec, f'{ma}v{k}.{vong}')      # nhuộm lại vải; nón, khăn, tóc, râu và đồ gỗ đồ tre giữ màu thật
    out['wear'] = [cu if cu[0] in ('hat', 'hair', 'hair_back', 'face', 'back') or cu[1].__module__.endswith('kit_do') else moi for cu, moi in zip(spec['wear'], out['wear'])]
    return out


def _thay(g, S, ma, lay, n, nose, cao, ep=None):
    q, vong = S.p.get('kieu') if ep is None else ep, 0
    if q is None:
        r = round(S.b['nose'] / nose, 9)
        i = 0 if r == 1. else _thu_tu(ma).get(r, 0)
        k, vong = i % n, i // n
    else:
        k = int(q) % n
    g.c.save()
    if not k and not vong:
        return
    spec = _mau(ma, lay, k, vong)
    T = rig.solve(spec, S.p, S.x, S.y, S.f, S.h / (rig.H * cao))
    khung, d = sys._getframe(1).f_locals, g.detail           # khẩu hình và vật cầm lõi đang vẽ cho vai này
    ve = lambda: rig.draw(g, spec, T, khung.get('viseme'), khung.get('opened') or 0., khung.get('held'))
    if spec.get('bong'):
        _bong(g, S, ve, *spec['bong'])
    else:
        ve()
    g.detail = d
    g.c.clipRect(skia.Rect.MakeEmpty())


def _bong(g, S, ve, mau, ven):
    """Bóng đen có ven sáng phía sau lưng (trăng, cửa sáng): vẽ một lượt màu ven lệch ra, rồi một lượt màu bóng."""
    for c, dx, dy in ((ven, -.0065, -.0045), (mau, 0., 0.)):
        g.c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Blend(color(c), skia.BlendMode.kSrcIn)))
        g.c.save()
        g.c.translate(S.f * dx * S.h, dy * S.h)
        ve()
        g.c.restore()
        g.c.restore()


def _het(g, S):
    g.c.restore()


def bo(ma, lay, n, kieu=0):
    """lay(k) -> spec của dáng k, k = 0..n-1. Spec có khóa 'bong': (màu bóng, màu ven) thì dáng ấy hiện thành bóng đen."""
    ep = None
    if kieu:
        spec = lay(kieu % n)
        if not spec.get('bong'):
            return spec
        ep = kieu % n
    spec = dict(lay(ep or 0))
    b = spec.get('build', {})
    spec['wear'] = [('back', _thay, dict(ma=ma, lay=lay, n=n, nose=b.get('nose', 1.), cao=b.get('h', 1.), ep=ep)), *spec['wear'], ('over', _het, {})]
    return spec
