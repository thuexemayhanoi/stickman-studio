"""Dựng sổ tài sản 1.320 mã và ma trận 40 phim từ dữ liệu trong repo, không gõ tay con số nào.

    python -m historical.matrix.registry_csv      # ghi ASSET_REGISTRY.csv
    python -m historical.matrix.registry_csv --check

ĐÃ KIỂM  = có trong renderer và có biên nhận kỹ thuật đúng phiên bản mã nguồn hiện tại
CẦN KIỂM = có trong renderer nhưng chưa có biên nhận, biên nhận lỗi hoặc mã nguồn đã đổi sau khi kiểm
LÕI, CHỜ LÀM = nằm trong 400 mã lõi, chưa dựng
KẾ HOẠCH = chờ mở rộng sau khi anh duyệt ba đoạn thử
"""
import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from ..core import registry
from . import filmfmt

TOTAL = dict(CHR=160, MOT=240, BG=120, PRP=160, CAM=60, VFX=120, SFX=180, MUS=80, VOX=40, TPL=40, WPN=120)
CORE = dict(CHR=44, MOT=64, BG=32, PRP=40, CAM=18, VFX=30, SFX=54, MUS=20, VOX=14, TPL=12, WPN=72)
NAMES = dict(CHR='Nhân vật, rig, phục trang', MOT='Chuyển động, diễn xuất', BG='Bối cảnh', PRP='Đạo cụ, phương tiện, mô-đun', CAM='Camera', VFX='VFX', SFX='SFX, âm cảnh', MUS='Nhạc', VOX='Hồ sơ giọng', TPL='Mẫu cảnh', WPN='Đạo cụ vũ khí sân khấu')
WPN_ERA = ['WW1', 'WW2', 'WW3', 'MED', 'CQ']
PATH = registry.ROOT / 'matrix/ASSET_REGISTRY.csv'
COLS = ['id', 'nhóm', 'thời_kỳ', 'tên', 'lõi_400', 'trạng_thái', 'dùng_trong_phim', 'nguồn', 'giấy_phép', 'phụ_thuộc', 'cơ_sở', 'preview', 'cảnh_QA', 'biên_nhận', 'điểm_người_xem', 'module']


def core_names():
    out = {}
    for line in (registry.ROOT / 'matrix/core_400.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(HC-[A-Z]+-\d{3})\s*\|\s*(\S+)\s*\|\s*(.+)', line)
        if m:
            out[m[1]] = (m[2], m[3])
    return out


def receipts():
    """Biên nhận theo mã, một khuôn chung cho hình (assets, technical) và tiếng (items, auto)."""
    out = {}
    for p in sorted((registry.ROOT / 'qa/evidence').glob('*.json')):
        d = json.loads(p.read_text())
        for r in d.get('assets', []):
            out[r['id']] = dict(file=p.name, ok=r['technical'] == 'PASS', preview=r.get('preview', ''), code=r.get('code'), cmd=f"python -m historical.qa.batch {p.name.split('-')[0].lower()} {p.stem[-2:]} --only {r['id']}")
        for i, r in (d.get('items') or {}).items():
            stale = d['source_sha256'] != hashlib.sha256((registry.ROOT.parent / d['source']).read_bytes()).hexdigest()
            out[i] = dict(file=p.name, ok=r['auto'] == 'đạt' and not stale, preview=r.get('preview', ''), code=None, cmd=d['reproduce'])
    return out


def planned():
    """Mã mở rộng đã gán cho nhu cầu nào trong kịch bản (NEED_MAP.csv), và mã nào được phim nào cần."""
    from .needmap import load
    names, films = {}, defaultdict(list)
    for r in load():
        if r['code']:
            names.setdefault(r['code'], (r['film'].split('-')[0], r['need']))
            if r['film'] not in films[r['code']]:
                films[r['code']].append(r['film'])
    return names, films


def catalog():
    """Tên tiếng động và nhạc đã chốt trong historical/audio/CATALOG.md."""
    path = registry.ROOT / 'audio/CATALOG.md'
    return {m[1]: ('ALL', m[2].strip()) for m in re.finditer(r'\| (HC-(?:SFX|MUS)-\d{3}) \| ([^|]+)\|', path.read_text(encoding='utf-8'))} if path.exists() else {}


def is_core(kind, n):
    if kind == 'WPN':
        return 1 <= n <= 24 or 49 <= n <= 72 or 97 <= n <= 120
    return n <= CORE[kind]


def rows():
    have = registry.load_all()
    core, seen, (names, films) = {**catalog(), **core_names()}, receipts(), planned()
    out = []
    for kind, total in TOTAL.items():
        for n in range(1, total + 1):
            i = f'HC-{kind}-{n:03d}'
            a = have.get(i)
            row = dict.fromkeys(COLS, '')
            row.update({'id': i, 'nhóm': NAMES[kind], 'lõi_400': 'có' if is_core(kind, n) else '', 'dùng_trong_phim': ' '.join(films.get(i, ()))})
            if a:
                rec = seen.get(i) or {}
                fresh = rec.get('ok') and rec['code'] in (None, registry.fingerprint([i])[i])
                row.update({'thời_kỳ': a.era, 'tên': a.name, 'trạng_thái': 'ĐÃ KIỂM' if fresh else 'CẦN KIỂM', 'nguồn': a.source, 'giấy_phép': a.license, 'phụ_thuộc': ' '.join(a.deps), 'cơ_sở': a.basis,
                            'preview': rec.get('preview', ''), 'cảnh_QA': rec.get('cmd', ''), 'biên_nhận': rec.get('file', ''), 'điểm_người_xem': 'chưa chấm', 'module': str(Path(a.file).relative_to(registry.ROOT.parent))})
            elif i in core:
                row.update({'thời_kỳ': core[i][0], 'tên': core[i][1], 'trạng_thái': 'LÕI, CHỜ LÀM'})
            else:
                era = WPN_ERA[(n - 1) // 24] if kind == 'WPN' else ''
                q = names.get(i)
                row.update({'thời_kỳ': era or (q[0] if q else 'ALL'), 'trạng_thái': 'KẾ HOẠCH',
                            'tên': q[1] if q else (f'Gói đạo cụ sân khấu {filmfmt.ERAS[era]}' if era else 'Dành chỗ, đặt tên theo danh sách thiếu của kịch bản')})
            out.append(row)
    return out


def main():
    table = rows()
    ids = [r['id'] for r in table]
    assert len(ids) == len(set(ids)) == 1320, len(ids)
    if '--check' not in sys.argv:
        with PATH.open('w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, COLS)
            w.writeheader()
            w.writerows(table)
    state = Counter(r['trạng_thái'] for r in table)
    core = Counter(r['trạng_thái'] for r in table if r['lõi_400'])
    print('Tổng', dict(state))
    print('Lõi ', dict(core), sum(core.values()))


if __name__ == '__main__':
    main()
