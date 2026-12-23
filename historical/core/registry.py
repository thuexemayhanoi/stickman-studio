"""Sổ tài sản phim lịch sử: mỗi mã HC-* là một hàm có mô tả, thời kỳ, nguồn và cảnh kiểm.

    @asset('HC-PRP-001', 'Thư gấp tư', era='WW1', basis='thư lính 1914–1918, hình khối chung')
    def letter(g, **o): ...

Hàm được nạp từ historical/assets/<nhóm>/batch_*.py. Mã không bao giờ đổi nghĩa.
"""
import hashlib
import importlib
import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LICENSE = 'LicenseRef-StudioOriginal'
KINDS = {  # mã: (tên, mục tiêu tổng, mốc lõi)
    'CHR': ('Nhân vật, rig, phục trang', 160, 44),
    'MOT': ('Chuyển động, diễn xuất', 240, 64),
    'BG': ('Bối cảnh', 120, 32),
    'PRP': ('Đạo cụ, phương tiện, mô-đun cảnh trí', 160, 40),
    'CAM': ('Camera', 60, 18),
    'VFX': ('Hiệu ứng hình', 120, 30),
    'SFX': ('Tiếng động, âm cảnh', 180, 54),
    'MUS': ('Nhạc', 80, 20),
    'VOX': ('Hồ sơ giọng', 40, 14),
    'TPL': ('Mẫu cảnh', 40, 12),
    'WPN': ('Đạo cụ vũ khí sân khấu', 120, 72),
}
ERAS = ('WW1', 'WW2', 'WW3', 'MED', 'CQ', 'ALL')
ID = re.compile(r'^HC-(%s)-(\d{3})$' % '|'.join(KINDS))


@dataclass(frozen=True)
class Asset:
    id: str
    name: str
    era: str
    fn: object
    basis: str                 # căn cứ hình dáng/lịch sử, hoặc "hư cấu"
    tags: tuple = ()
    deps: tuple = ()           # mã HC-* hoặc công cụ (vd. FluidR3_GM MIT)
    license: str = LICENSE
    source: str = 'Tự dựng bằng mã trong repo'
    qa: str = ''               # tên cảnh kiểm trong historical/qa/scenes.py
    meta: dict = field(default_factory=dict)

    @property
    def kind(self):
        return self.id.split('-')[1]

    @property
    def file(self):
        return sys.modules[self.fn.__module__].__file__

    def __call__(self, *a, **k):
        return self.fn(*a, **k)


_ASSETS: dict[str, Asset] = {}


def asset(id, name, *, era, basis, **extra):
    if not ID.match(id):
        raise ValueError(f'mã sai khuôn: {id}')
    if era not in ERAS:
        raise ValueError(f'{id}: thời kỳ lạ {era}')
    known = {k: extra.pop(k) for k in ('tags', 'deps', 'license', 'source', 'qa') if k in extra}

    def wrap(fn):
        old = _ASSETS.get(id)
        if old and old.fn.__module__ != fn.__module__:
            raise ValueError(f'trùng mã {id}: {old.fn.__module__} và {fn.__module__}')
        _ASSETS[id] = Asset(id, name, era, fn, basis, **known, meta=extra)
        fn.asset_id = id
        return fn
    return wrap


def batches(kind=None):
    folder = ROOT / 'assets'
    for path in sorted(folder.glob('*/batch_*.py')):
        if kind is None or path.parent.name == kind.lower():
            yield f'historical.assets.{path.parent.name}.{path.stem}'


@lru_cache(maxsize=None)
def _load_kind(kind):
    for name in batches(kind):
        importlib.import_module(name)


def get(id) -> Asset:
    if id not in _ASSETS:
        _load_kind(id.split('-')[1])
    try:
        return _ASSETS[id]
    except KeyError:
        raise KeyError(f'chưa có tài sản {id}') from None


def load_all():
    for kind in KINDS:
        _load_kind(kind)
    return dict(sorted(_ASSETS.items()))


@lru_cache(maxsize=None)
def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:16]


def fingerprint(ids):
    """Dấu vân tay mã nguồn của các tài sản một cảnh dùng tới."""
    return {i: file_hash(get(i).file) for i in sorted(ids)}
