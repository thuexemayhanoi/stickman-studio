"""Đồ nghề chung của mẫu cảnh lô 02: Scene có thêm vài việc hay lặp lại (chọn dáng, đặt tay tới điểm, dựng sẵn tư thế trước nhát cắt).

`Canh` vẫn là Scene: trả về được, sửa tiếp bằng .prop/.vfx/.amb như thường, `.d` là dữ liệu thuần.
"""
import json
import re

from ...core.motion import height_of
from ...core.registry import get
from ...core.stage import Scene, backdrop

DUNG, NGHE = 'HC-MOT-016', 'HC-MOT-064'
GIAY = '#f4ead6'
NHO = dict(size=60, plate=.5, style='Italic')


def ma(chr_):
    """'HC-CHR-045/3' -> ('HC-CHR-045', '3'): sau dấu gạch chéo là số dáng của nhân vật nhiều dáng."""
    m, _, k = chr_.partition('/')
    return m, k or None


def cao(chr_, scale=1.):
    m, k = ma(chr_)
    fn = get(m).fn
    try:
        spec = fn(kieu=int(k)) if k else fn()
    except TypeError:
        spec = fn()
    return height_of(spec) * scale


class Canh(Scene):
    """Người khai bằng (khóa, mã[/dáng], vị trí[, tư thế[, {tùy chọn của cast}]])."""

    def __init__(self, id, title, bg, look, bg_opts=None, space='room', look_opts=None):
        super().__init__(id, title, bg=bg, look=look, bg_opts=bg_opts, look_opts=look_opts, space=space)
        self.nen = backdrop(bg, json.dumps(bg_opts or {}, sort_keys=True))
        self.san, self._cho = self.nen.floor, []

    def cho(self, v):
        """Vị trí ngang thành số: 'ban-120' -> 860."""
        if not isinstance(v, str):
            return float(v)
        m = re.fullmatch(r'([a-z_]+)([+-][\d.]+)?', v)
        if not m or m[1] not in self.nen.marks:
            raise KeyError(f"{self.d['id']}: bối cảnh {self.d['bg']} không có điểm {v!r}, có {sorted(self.nen.marks)}")
        return self.nen.marks[m[1]][0] + float(m[2] or 0)

    def nguoi(self, p, face=1, base=DUNG, **k):
        key, chr_, x, *con = p
        m, dang = ma(chr_)
        opt = {**k, **(con[1] if len(con) > 1 else {})}
        self.cast(key, m, x=self.cho(x), face=opt.pop('face', face), base=(con[0] if con and con[0] else base), **opt)
        if dang:
            self._cho.append((-9., key, 'set', {'kieu': dang}, dict(fade=.01)))
        return key

    def shot(self, *a, do=(), **k):
        do, self._cho = [*self._cho, *do], []
        return super().shot(*a, do=do, **k)

    def o(self, key):
        """(x, y chân, cao, hướng) của một người đã khai."""
        c = self.d['cast'][key]
        dang = next((q[3]['kieu'] for q in self._moi() if q[1] == key and q[2] == 'set' and 'kieu' in (q[3] or {})), None)
        return c['x'], (self.san if c['y'] is None else c['y']), cao(c['chr'] + (f'/{dang}' if dang else ''), c['scale']), c['face']

    def _moi(self):
        return [*self._cho, *(q for s in self.d['shots'] for q in s['do'])]

    def tay(self, key, *diem, x=None, face=None):
        """Kênh đặt tay tới điểm trên hình: tay('A', ('n', 960, 700)). x, face: chỗ đứng lúc ấy nếu người đã đi."""
        x0, y0, h, f = self.o(key)
        x0, f, out = x0 if x is None else x, f if face is None else face, {}
        for side, X, Y in diem:
            out |= {side + 'x': (X - x0) * f / h, side + 'y': (y0 - Y) / h, side + 'w': 1., side + 'k': 0.}
        return out

    def dau(self, key):
        """Điểm giữa đầu (gần đúng) để đặt khung và mắt nhìn."""
        x, y, h, f = self.o(key)
        return x + .02 * h * f, y - .86 * h


def o_man(may, depth, X, Y):
    """Điểm (X, Y) trên màn 1920x1080 ứng với tọa độ cảnh nào ở lớp sâu `depth` khi máy đặt tại may=(x, y, zoom). Trả (x, y, tỉ lệ phóng của lớp)."""
    x, y, z = may
    hw, hh = 960 / z, 540 / z
    x, y = min(max(x, -260 + hw), 2180 - hw), min(max(y, -200 + hh), 1240 - hh)
    s = z ** (.30 + .70 * min(depth, 1.) + .5 * max(0., depth - 1.))
    return (X - 960) / s + 960 + (x - 960) * depth, (Y - 540) / s + 540 + (y - 540) * (.25 + .75 * depth if depth < 1 else depth), s


def san(key, base=None, face=None, at=-.02, nhin=None, kenh=None):
    """Tư thế có sẵn ngay khung đầu sau nhát cắt: đặt lệnh ngay trước mốc cắt, không hòa dần."""
    out = []
    if base:
        out.append((at, key, 'base', base, dict(fade=.01)))
    if face:
        out.append((at, key, 'face', face))
    if nhin is not None:
        out.append((at, key, 'look', nhin))
    if kenh:
        out.append((at, key, 'set', kenh, dict(fade=.01)))
    return out


def giau(s, *keys, tru=()):
    """Ẩn người đứng lẫn trong khung cảnh chèn: dùng ở đầu cỡ máy, và hiện lại cuối cỡ máy."""
    ks = [k for k in (keys or s.d['cast']) if k not in tru]
    return [(-.02, k, 'hide') for k in ks] + [('E-.02', k, 'show') for k in ks]


def cau(q, **them):
    """Câu thoại (ai, lời[, {giọng}]) thêm tùy chọn, tùy chọn trong lời thắng."""
    who, text, *con = q
    return who, text, {**them, **(con[0] if con else {})}


def do_dai(text):
    """Ước giây đọc một câu khi chưa có tiếng thật, cùng công thức với lõi."""
    return max(.7, len(re.findall(r'\w+', text)) / 4.4)


def noi_tiep(fn, phan, **k):
    """Gọi một mẫu nhiều vế thành danh sách cảnh theo thứ tự cắt: noi_tiep(get('HC-TPL-025').fn, 'ABAB', ...)."""
    goc = k.pop('id', None)
    return [fn(phan=q, id=f"{goc or 'N'}{i}", nhat=i, **k) for i, q in enumerate(phan)]
