"""Định dạng kịch bản phim dài: một file .film.txt cho mỗi phim, người đọc được và máy kiểm được.

python -m historical.matrix.filmfmt [ID ...]   # kiểm tất cả hoặc vài phim
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILMS = ROOT / 'films'
ERAS = {'WW1': 'Thế chiến I', 'WW2': 'Thế chiến II', 'WW3': 'Thế chiến III (hư cấu)', 'MED': 'Trung cổ', 'CQ': 'Chiến Quốc'}
QUOTA = {'WW1': 8, 'WW2': 12, 'WW3': 5, 'MED': 8, 'CQ': 7}
META = ('logline', 'period', 'place', 'premise', 'conflict', 'twist', 'theme', 'fiction')
KINDS = ('CHR', 'MOT', 'BG', 'PRP', 'CAM', 'VFX', 'SFX', 'MUS', 'VOX', 'TPL', 'WPN')
DIRECTIONS = {'Ý': 'beat', 'Hình': 'visual', 'Âm': 'audio', 'Shot': 'shots'}


def parse(path):
    film = {'id': None, 'characters': [], 'sources': [], 'facts': [], 'needs': [], 'acts': [], 'scenes': []}
    act = scene = None
    for number, raw in enumerate(Path(path).read_text(encoding='utf-8').splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith('//'):
            continue
        try:
            if line.startswith('### '):
                n, title, place, when, sec, move = [x.strip() for x in line[4:].split('|')]
                scene = {'n': int(n), 'act': act['n'], 'title': title, 'place': place, 'time': when,
                         'sec': int(sec.rstrip('s ')), 'transition': move, 'dialogue': []}
                film['scenes'].append(scene)
            elif line.startswith('## '):
                n, title, summary = [x.strip() for x in line[3:].split('|')]
                act, scene = {'n': int(re.sub(r'\D', '', n)), 'title': title, 'summary': summary}, None
                film['acts'].append(act)
            elif line.startswith('# '):
                film['id'], film['title'] = [x.strip() for x in line[2:].split('|')]
            elif line.startswith('@'):
                key, value = [x.strip() for x in line[1:].split(':', 1)]
                parts = [x.strip() for x in value.split('|')]
                if key == 'char':
                    film['characters'].append(dict(zip(('name', 'role', 'desc', 'voice'), parts, strict=True)))
                elif key == 'source':
                    film['sources'].append(dict(zip(('id', 'title', 'publisher', 'url', 'supports'), parts, strict=True)))
                elif key == 'fact':
                    film['facts'].append(dict(zip(('claim', 'source'), parts, strict=True)))
                elif key == 'need':
                    film['needs'].append(dict(zip(('kind', 'name'), parts, strict=True)))
                elif key in META:
                    film[key] = value
                else:
                    raise ValueError(f'trường lạ @{key}')
            else:
                who, text = [x.strip() for x in line.split(':', 1)]
                if who in DIRECTIONS:
                    scene[DIRECTIONS[who]] = [x.strip() for x in text.split(';')] if who == 'Shot' else text
                else:
                    scene['dialogue'].append((who, text))
        except (ValueError, TypeError) as error:
            raise ValueError(f'{Path(path).name}:{number}: {error}: {line[:90]}') from error
    return film


def problems(film):
    out = []
    era = (film['id'] or '').split('-')[0]
    if era not in ERAS:
        return [f"mã phim sai: {film['id']}"]
    out += [f'thiếu @{key}' for key in META if not film.get(key)]
    count, total = len(film['scenes']), sum(s['sec'] for s in film['scenes'])
    if not 24 <= count <= 40:
        out.append(f'{count} cảnh, cần 24–40')
    if not 1800 <= total <= 3600:
        out.append(f'{total / 60:.1f} phút, cần 30–60')
    if [a['n'] for a in film['acts']] != [1, 2, 3]:
        out.append('cần đúng 3 hồi')
    if [s['n'] for s in film['scenes']] != list(range(1, count + 1)):
        out.append('số cảnh không liên tục')
    names = {c['name'] for c in film['characters']} | {'KỂ', 'ĐÁM ĐÔNG', 'KHÔNG THOẠI'}
    for s in film['scenes']:
        out += [f"cảnh {s['n']}: thiếu {k}" for k in DIRECTIONS.values() if not s.get(k)]
        if not s['dialogue']:
            out.append(f"cảnh {s['n']}: chưa có thoại (ghi 'KHÔNG THOẠI: lý do' nếu cố ý)")
        out += [f"cảnh {s['n']}: người nói chưa khai báo '{w}'" for w, _ in s['dialogue'] if w not in names]
    ids = {s['id'] for s in film['sources']}
    if era == 'WW3':
        if 'giả tưởng' not in film.get('fiction', '').lower():
            out.append("WW3: @fiction phải ghi rõ 'giả tưởng'")
    else:
        if len(ids) < 3:
            out.append(f'{len(ids)} nguồn, cần ít nhất 3')
        if len(film['facts']) < 4:
            out.append(f"{len(film['facts'])} dữ kiện, cần ít nhất 4")
    out += [f"nguồn {s['id']} thiếu URL" for s in film['sources'] if not s['url'].startswith('http')]
    out += [f"dữ kiện trỏ nguồn lạ: {f['source']}" for f in film['facts'] if not set(re.split(r'[,\s]+', f['source'])) <= ids]
    out += [f"@need loại lạ: {n['kind']}" for n in film['needs'] if n['kind'] not in KINDS]
    return out


def load_all():
    return [parse(p) for p in sorted(FILMS.glob('*.film.txt'))]


if __name__ == '__main__':
    wanted, bad = set(sys.argv[1:]), 0
    for path in sorted(FILMS.glob('*.film.txt')):
        if wanted and path.name.split('.')[0] not in wanted:
            continue
        try:
            film = parse(path)
            issues = problems(film)
        except ValueError as error:
            film, issues = None, [str(error)]
        bad += bool(issues)
        detail = f"{len(film['scenes'])} cảnh, {sum(s['sec'] for s in film['scenes']) / 60:.1f} phút" if film else ''
        print('LỖI' if issues else 'ĐẠT', path.name, detail, *issues[:12], sep='\n    ' if issues else '  ')
    sys.exit(bool(bad))
