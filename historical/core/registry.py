"""Sổ tài sản phim lịch sử: mỗi mã HC-* là một hàm có mô tả, thời kỳ, nguồn và cảnh kiểm.

    @asset('HC-PRP-001', 'Thư gấp tư', era='WW1', basis='thư lính 1914–1918, hình khối chung')
    def letter(g, **o): ...

Hàm được nạp từ historical/assets/<nhóm>/batch_*.py. Mã không bao giờ đổi nghĩa.
"""
import ast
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


@lru_cache(maxsize=None)
def _pieces(path):
    """Tách một file lô: {mã: chữ của riêng hàm đó}, và phần dùng chung (import, hàm phụ, _kit cùng thư mục)."""
    text = Path(path).read_text()
    own, common = {}, []
    for node in ast.parse(text).body:
        ids = [d.args[0].value for d in getattr(node, 'decorator_list', []) if isinstance(d, ast.Call) and getattr(d.func, 'id', getattr(d.func, 'attr', '')) == 'asset'
               and d.args and isinstance(d.args[0], ast.Constant)]
        start = min([node.lineno] + [d.lineno for d in getattr(node, 'decorator_list', [])]) - 1
        part = '\n'.join(text.splitlines()[start:node.end_lineno])
        if ids:
            own.update(dict.fromkeys(ids, part))
        elif not (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)):
            common.append(part)
    common += [file_hash(q) for q in sorted(Path(path).parent.glob('_*.py')) if q.name != '__init__.py']
    common += [file_hash(q) for q in sorted(Path(path).parent.glob('kit_*.py')) if re.search(rf'\b{q.stem}\b', text)]      # bộ hình phụ chỉ tính cho lô có nhập nó
    return own, hashlib.sha256('\n'.join(common).encode()).hexdigest()


def fingerprint(ids):
    """Dấu vân tay mã nguồn từng tài sản: sửa một mã chỉ làm hết hạn cảnh dùng mã đó."""
    out = {}
    for i in sorted(ids):
        own, common = _pieces(get(i).file)
        out[i] = hashlib.sha256((own.get(i, '') + common).encode()).hexdigest()[:16]
    return out
