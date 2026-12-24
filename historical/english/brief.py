"""Everything a writer needs for one film: story, scenes, and the assets already made for it.

    python -m historical.english.brief WW1-01
"""
import csv
import sys

from ..core import registry
from ..core.stage import backdrop
from ..matrix import filmfmt
from ..matrix.needmap import PATH


def main(name):
    film = filmfmt.parse(filmfmt.FILMS / f'{name}.film.txt')
    for k in ('title', 'period', 'place', 'logline', 'premise', 'conflict', 'twist', 'theme', 'fiction'):
        print(f'{k}: {film.get(k)}')
    print('\nCHARACTERS')
    for c in film['characters']:
        print(f"  {c['name']} | {c['role']} | {c['desc']} | voice: {c['voice']}")
    print('\nFACTS')
    for f in film['facts']:
        print(f"  {f['claim']} [{f['source']}]")
    for s in film['sources']:
        print(f"  {s['id']}: {s['title']}, {s['publisher']}, {s['url']}")
    print('\nASSETS MADE FOR THIS FILM (code | name | use)')
    names = {r['id']: r for r in csv.DictReader(open(registry.ROOT / 'matrix/ASSET_REGISTRY.csv', encoding='utf-8-sig'))}
    rows = {}
    for r in csv.DictReader(open(PATH, encoding='utf-8-sig')):
        if r['film'] == name and r['code'] in names and r['kind'] not in ('VOX', 'CAM'):
            rows.setdefault(r['code'], r['need'])
    for code, need in sorted(rows.items()):
        extra = ''
        if '-BG-' in code:
            b = backdrop(code)
            extra = f" | floor {b.floor:.0f}, marks " + ', '.join(f'{k}={x:.0f}' for k, (x, y) in b.marks.items())
        print(f"  {code} | {names[code]['tên']} | {need}{extra}")
    print('\nSCENES (Vietnamese outline: Ý = beat, Hình = picture, Âm = sound)')
    for a in film['acts']:
        print(f"  ACT {a['n']}: {a['title']} - {a['summary']}")
    for s in film['scenes']:
        print(f"  {s['n']}. {s['title']} | {s['place']} | {s['time']}\n     {s['beat']}\n     Hình: {s['visual']}\n     Âm: {s['audio']}")
        for who, text in s['dialogue']:
            print(f'     {who}: {text}')


if __name__ == '__main__':
    main(sys.argv[1])
