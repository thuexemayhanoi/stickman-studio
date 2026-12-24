"""Add a finished film to docs/ENGLISH_DELIVERY.md and print what the hand-over needs.

    python -m historical.english.deliver WW1-01
"""
import datetime
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIST = ROOT / 'historical/docs/ENGLISH_DELIVERY.md'


def main(name):
    folder = ROOT / 'out/english' / name
    seo = json.loads(next(folder.glob('*.json')).read_text())
    qa = json.loads((ROOT / f'historical/qa/evidence/english/EN-{name}.technical.json').read_text())
    sums = {p.suffix[1:]: (hashlib.sha256(p.read_bytes()).hexdigest(), p) for p in sorted(folder.iterdir())}
    if not sums['mp4'][0] == qa['mp4_sha256'] == seo['video_sha256']:
        raise SystemExit(f'{name}: the MP4, its metadata and its technical check do not belong together')
    rows = [q for q in LIST.read_text().splitlines() if f'| {name} |' not in q]
    day = datetime.date.today().isoformat()
    rows.append(f"| 0 | {name} | {seo['title'].replace('|', '/')} | {seo['duration']} | {qa['passed']}/{qa['total']} | `{sums['mp4'][0][:16]}…` | {day} | {day} |")
    n = 0
    for i, q in enumerate(rows):                             # one running number, also after a film is replaced
        if q[2:3].isdigit():
            n += 1
            rows[i] = f'| {n} |' + q.split('|', 2)[2]
    LIST.write_text('\n'.join(rows) + '\n')
    print(rows[-1], [k for k, v in qa['checks'].items() if not v], qa['info']['dialogue']['doubtful'], qa['info']['flash']['o10'])
    for k in ('mp4', 'jpg', 'json', 'srt'):
        print(k, f'{sums[k][1].stat().st_size / 1e6:.1f} MB', f'sha256:{sums[k][0]}:{sums[k][1]}')


if __name__ == '__main__':
    main(sys.argv[1])
