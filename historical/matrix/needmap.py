"""Nối nhu cầu trong kịch bản (@need) với mã tài sản, ghi lại một lần rồi giữ nguyên để mã luôn ổn định.

    python -m historical.matrix.needmap           # thêm nhu cầu mới vào NEED_MAP.csv, không đổi dòng cũ
    python -m historical.matrix.needmap --review  # in các dòng nối tự động vào mã lõi để người soát

Cột `cách_nối`: 'lõi' = mã lõi đã đủ dùng, 'mở rộng' = mã mới dành cho nhu cầu này,
'nối tay' = dùng chung mã lõi theo quyết định trong HAND, 'soát' = nối tự động theo chữ, đã đọc lại một lượt.
"""
import csv
import re
import sys
from collections import Counter

from ..core import registry
from . import filmfmt

PATH = registry.ROOT / 'matrix/NEED_MAP.csv'
EXTRA = registry.ROOT / 'matrix/extra'          # <NHÓM>.csv: nhu cầu đọc thêm từ hình/shot/âm từng cảnh, mỗi nhóm một file để nhiều người ghi không đè nhau
COLS = ['kind', 'need', 'film', 'code', 'cách_nối']
TRIALS = ('WW1-01', 'CQ-01', 'WW3-01')      # mã lõi được làm theo ba phim này
# Quyết định nối tay sau khi soát; None = trùng chữ nhưng khác việc, phải làm mã mới.
HAND = {
    ('WW2-09', 'Voi đi rón rén qua phố đêm'): None,                                     # dáng voi, không dùng dáng người
    ('MED-01', 'Gánh hũ cốt rón rén qua ruộng đêm'): None,                           # hai người gánh chung một đòn
    ('CQ-07', 'Cổng thành đất nện có mái hiên hẹp, vọng lâu gỗ'): 'HC-BG-018',
    ('WW2-06', 'Bếp nhà dân thành lớp học lén'): 'HC-BG-031',
    ('WW3-04', 'Khoang toa ngủ trẻ em có dây phơi và tranh dán'): 'HC-BG-023',
    ('CQ-05', 'Kích nghi lễ của lính gác hòm, cán quấn vải'): 'HC-WPN-097',
    ('CQ-06', 'Giá giáo trước huyện đình, chỉ làm nền'): 'HC-WPN-105',
    ('CQ-07', 'Mộc gỗ xếp chân tường, giáo dựng hàng, không ai dùng'): 'HC-WPN-098',
}
STOP = set('và của là có cho với trong trên dưới một hai ba bốn các bộ mẫu cảnh chủ đề tiếng cái kiểu máy đèn người nhỏ lớn cũ mới dáng áo mũ tay để khi về ra vào không theo từ đến'.split())


def words(s):
    return set(re.findall(r'\w+', s.lower())) - STOP


def likeness(a, b):
    a, b = words(a), words(b)
    return len(a & b) / max(1, min(len(a), len(b))) if len(a & b) > 1 else 0.


def _read(path):
    if not path.exists():
        return []
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def extra():
    return [{**r, 'cách_nối': 'bổ sung'} for p in sorted(EXTRA.glob('*.csv')) for r in _read(p)]


def load():
    return _read(PATH) + extra()


def update():
    from .registry_csv import TOTAL, core_names, is_core
    rows, made = _read(PATH), registry.load_all()
    core = {**core_names(), **{i: (a.era, a.name) for i, a in made.items() if int(i[-3:]) < 900}}      # mã đã làm ngoài lõi cũng được nối, không bị cấp lại
    done = {(r['kind'], r['need'], r['film']) for r in rows}
    used = {r['code'] for r in load()}
    free = {k: [f'HC-{k}-{n:03d}' for n in range(1, total + 1) if not is_core(k, n) and f'HC-{k}-{n:03d}' not in used and f'HC-{k}-{n:03d}' not in made] for k, total in TOTAL.items()}
    for film in filmfmt.load_all():
        era = film['id'].split('-')[0]
        for n in film['needs']:
            k = n['kind']
            if (k, n['name'], film['id']) in done:
                continue
            twin = next((r for r in rows if r['kind'] == k and likeness(r['need'], n['name']) > .8), None)
            near = max(((likeness(n['name'], name), i) for i, (e, name) in core.items() if i.split('-')[1] == k and e in (era, 'ALL')), default=(0, ''))
            hand = HAND.get((film['id'], n['name']), '')
            if hand:
                code, how = hand, 'nối tay'
            elif twin and hand is not None:
                code, how = twin['code'], twin['cách_nối']
            elif hand is not None and near[0] >= (.5 if film['id'] in TRIALS else .8):
                code, how = near[1], 'soát'
            elif k == 'WPN' and era in ('WW1', 'WW3', 'CQ'):
                pack = [i for i, (e, _) in core.items() if i.split('-')[1] == 'WPN' and e == era]
                code = max(pack, key=lambda i: (len(words(core[i][1]) & words(n['name'])), i not in used))
                code, how = (code, 'soát') if len(words(core[code][1]) & words(n['name'])) > 1 else ('', 'chọn tay')      # không đủ chữ chung thì bỏ trống cho người chọn, đừng đoán: đã từng gán hàng khiên cho 'kích nghi lễ'
                used.add(code)
            else:
                pool = [c for c in free[k] if k != 'WPN' or (int(c[-3:]) - 1) // 24 == ['WW1', 'WW2', 'WW3', 'MED', 'CQ'].index(era)]
                code, how = (pool[0], 'mở rộng') if pool else ('', 'hết mã trống')
                if pool:
                    free[k].remove(code)
            rows.append({'kind': k, 'need': n['name'], 'film': film['id'], 'code': code, 'cách_nối': how})
    with PATH.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        w.writerows(rows)
    return rows


if __name__ == '__main__':
    from .registry_csv import core_names
    table = load() if '--review' in sys.argv else update()
    print(len(table), 'nhu cầu', dict(Counter(r['cách_nối'] for r in table)))
    if '--review' in sys.argv:
        names = {**core_names(), **{i: (a.era, a.name) for i, a in registry.load_all().items()}}
        for r in table:
            if r['cách_nối'] == 'soát':
                print(r['film'], r['need'], '->', r['code'], names[r['code']][1])
