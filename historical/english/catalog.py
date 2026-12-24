"""Write historical/english/CATALOG.txt: every asset on one line, places with their floor and named marks. Meant for grep.

    python -m historical.english.catalog
"""
import csv
import inspect

from ..core import registry
from ..core.look import LOOKS
from ..core.stage import backdrop


def main():
    rows = ['LOOKS: ' + ' '.join(sorted(LOOKS))]
    for r in csv.DictReader(open(registry.ROOT / 'matrix/ASSET_REGISTRY.csv', encoding='utf-8-sig')):
        i, kind, more = r['id'], r['id'][3:6].strip('-'), ''
        if kind in ('VOX', 'TPL'):
            continue
        a = registry.get(i)
        if kind == 'BG':
            b = backdrop(i)
            more = f' | floor {b.floor:.0f} | ' + ' '.join(f'{k}={x:.0f}' for k, (x, y) in b.marks.items())
        if kind in ('BG', 'PRP', 'WPN', 'VFX', 'CAM'):
            p = [q for q in list(inspect.signature(a.fn).parameters.values())[1:] if q.kind != q.VAR_KEYWORD and q.name not in ('t', 'u', 'dur', 'held', 'a', 'b')]
            more += ' | opts ' + ', '.join(f'{q.name}={q.default!r}' if q.default is not q.empty else q.name for q in p) if p else ''
        films = r['dùng_trong_phim']
        rows.append(f"{i} | {r['thời_kỳ']} | {r['tên']}{more}" + (f' | made for {films}' if films else ''))
    (registry.ROOT / 'english/CATALOG.txt').write_text('\n'.join(rows) + '\n', 'utf-8')
    print(len(rows), 'lines')


if __name__ == '__main__':
    main()
