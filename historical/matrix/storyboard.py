"""Storyboard phác từ shot list trong kịch bản: mỗi shot một khung, mỗi nhân vật giữ một dáng suốt phim.

    python -m historical.matrix.storyboard [ID ...] [--jobs 3]   # ghi historical/films/storyboard/<ID>.webp

Đây là phác bố cục để dàn cảnh (cỡ máy, ai trong khung, hướng máy, ngày hay đêm), không phải hình của phim.
"""
import argparse
import hashlib
import re
import sys
from concurrent.futures import ProcessPoolExecutor

import skia

from ..core import motion, parts as P, registry, rig
from ..core.draw import Pen, color
from . import filmfmt

OUT = registry.ROOT / 'films/storyboard'
PW, PH, CAP, SCALE = 1920, 1080, 250, 1 / 6
ZOOM = dict(ELS=.6, EWS=.6, LS=.9, WS=.95, FS=1.55, MLS=2., MS=2.4, OTS=3.2, POV=1., MCU=4., CU=5.6, ECU=7., INSERT=5., LOW=2.4)
MOVES = [(r'đẩy|dolly in|vào gần', 'in'), (r'lùi|kéo ra|rút ra', 'out'), (r'trượt|lia|đi dọc|theo hàng|pan|track', 'side'), (r'cẩu|crane|lên cao|ngước', 'up'), (r'hạ|xuống', 'down')]
THINGS = [(r'thư|giấy|sổ|trang|bản đồ|ảnh|tranh|chữ|nét|danh sách|tờ|vé', 'paper'), (r'đèn|nến|diêm|lửa|tia sáng|bếp', 'lamp'), (r'bát|nồi|đấu|cốc|cháo|canh|thìa|giỏ|nước', 'bowl'),
          (r'cửa|cổng|khe|song|tủ|hộp|hòm', 'door'), (r'tay|ngón|nắm', 'hand'), (r'thẻ|dao|bút|gậy|thanh|cán|gỗ|que|thước|dấu', 'stick')]
INK, PAPER = '#2c2a28', '#f3eee3'
TINTS = ['#a8b7c4', '#c9a98f', '#a9b894', '#c7b783', '#b7a3bd', '#9fbdb6', '#cf9f9a', '#b3aca0']


def person(name, desc, n):
    """Dáng suy từ mô tả: trẻ em nhỏ, người già còng, người to vai rộng. Màu áo chỉ để theo dõi ai là ai."""
    q = (name + ' ' + desc).lower()
    h = .62 if re.search(r'\bbé\b|trẻ em|đứa|\b[5-9] tuổi|1[0-2] tuổi', q) else 1.08 if 'cao' in q else .9 if re.search(r'thấp|nhỏ người', q) else 1.
    old = bool(re.search(r'\bcụ\b|già|lưng còng|bà lão|ông lão|6\d tuổi|7\d tuổi', q))
    c = TINTS[n % len(TINTS)]
    woman = bool(re.search(r'\bbà\b|\bcô\b|\bchị\b|\bmẹ\b|\bnữ\b|góa|\bbé gái\b', q))
    wear = [('trunk', P.torso, dict(c=c)), ('skirt', P.skirt, dict(c=c, length=.40 if woman else .12, flare=.07)), ('hair', P.cap_hair, dict(c='#8d8a86' if old else '#3b3836'))]
    if woman:
        wear.append(('hair', P.bun, dict(c='#8d8a86' if old else '#3b3836', x=-.75, y=.55, r=.30)))
    return dict(build=dict(h=h, hunch=13 if old else 0), skin='#efe6d6', sleeve=c, trouser='#8f8a83', shoe='#5a5652', hair_c='#3b3836', wear=wear)


def cast_of(text, people, last):
    low = text.lower()
    found = [k for k in people if k.lower() in low or k.split()[-1].lower() in re.findall(r'\w+', low)]
    if not found and re.search(r'hai người|hai bóng|hai lưng|hai bên', low):
        found = (last + [k for k in people if k not in last])[:2]
    return found


def panel(c, text, scene, people, last, seed):
    m = re.search(r'\b(ECU|CU|MCU|MS|MLS|FS|WS|EWS|ELS|LS|OTS|POV|INSERT|LOW)\b', text)
    size = m[1] if m else 'MS'
    night = bool(re.search(r'đêm|tối|khuya|canh', scene['time'].lower()))
    inside = bool(re.search(r'phòng|lán|nhà|kho|gian|buồng|toa|hầm|bếp|quán|điện|chùa|lều|xưởng|văn phòng|ga\b', scene['place'].lower()))
    who = cast_of(text, people, last)
    mob = re.search(r'hàng người|đám đông|cả phố|cả làng|cả lán|mọi người|đoàn|tốp|dân phu|hàng ghế|dãy người', text.lower())
    p = Pen(c, 0., None, seed=seed, outline=3.)
    p.outline = 7.
    sky, land = ('#8b919c', '#6d7078') if night else ('#e4dfd3', '#cfc8b8')
    p.vgrad(0, 0, PW, PH, [sky, PAPER if not night else '#a3a7ae'])
    z = ZOOM[size]
    face = size in ('CU', 'ECU', 'MCU', 'OTS', 'LOW')
    eye = 610 - (z - 1) * 28
    ground = eye + 250 * z
    if ground < PH + 200:
        p.rect(0, min(ground - 40 * z, PH), PW, PH, land, outline=False)
    off = (seed % 5 - 2) * 60
    if inside:
        for x in (180 + off, 960 + off, 1740 + off):
            p.line([(960 + (x - 960) * z, -20), (960 + (x - 960) * z, min(PH, ground - 40 * z))], 5, '#8f897d')
        p.line([(0, 170 - 60 * z), (PW, 170 - 60 * z)], 5, '#8f897d')
    else:
        for x in range(-1, 5):
            p.line([(x * 480 + off, 470), (x * 480 + 240 + off, 400 - (x * 37 + seed) % 60), (x * 480 + 480 + off, 470)], 4, '#8f897d')
    pose = {**rig.REST, 'lean': 2, 'n1': 8, 'n2': 18}
    if mob:
        for j in range(11):
            s = person('x', '', 7)
            with p.at(120 + j * 170 + (j * 53 + seed) % 40, ground - 18, scale=z * .92):
                rig.draw(p, s, rig.solve(s, pose, 0, 0, 1 if j % 3 else -1, 1.))
    if not who and not mob and size in ('MCU', 'MS', 'FS', 'MLS') and last:
        who = last[:1]
    if not who and not mob and size in ('WS', 'ELS', 'EWS', 'LS') and not re.search(r'trống|vắng|không người|không có ai', text.lower()):
        who = [k for k in dict.fromkeys(w for w, _ in scene['dialogue']) if k in people][:2]
    who = who[:3]
    if who:
        gap = {1: 0, 2: 210, 3: 230}[len(who)] if not face else 0
        for j, k in enumerate(who if not face else who[:1]):
            s = person(k, people[k][0], people[k][1])
            tall = 330 * s['build']['h']
            y = eye + tall * .86 * z if face or z > 2 else ground
            side = 1 if (seed + j) % 2 == 0 or (len(who) > 1 and j == 0) else -1
            with p.at(960 + (j - (len(who) - 1) / 2) * gap * z + (-150 * side if len(who) == 1 else 0), y, scale=z):
                rig.draw(p, s, rig.solve(s, {**pose, 'lookx': .5}, 0, 0, side, 1.))
        if size == 'OTS' and len(who) > 1:
            p.ellipse(1700, 760, 330, 420, '#4d4a47')
    elif not mob:
        kind = next((k for q, k in THINGS if re.search(q, text.lower())), None) if size not in ('WS', 'ELS', 'EWS', 'LS') else None
        if kind == 'paper':
            p.poly([(560, 260), (1330, 210), (1400, 860), (620, 900)], '#fbf7ec')
            for j in range(6):
                p.line([(680, 360 + j * 80), (1240 - (j * 97) % 260, 325 + j * 80)], 6, '#a39d92')
        elif kind == 'lamp':
            p.glow(960, 500, 520, '#ffd98a', .8)
            p.ellipse(960, 520, 90, 130, '#fff3cf')
            p.rect(880, 650, 160, 70, '#9b9488')
        elif kind == 'bowl':
            p.poly([(620, 480), (1300, 480), (1150, 800), (770, 800)], '#d8cfbd')
            p.ellipse(960, 480, 340, 70, '#efe8d8')
        elif kind == 'door':
            p.rect(640, 160, 640, 760, '#c0b5a2')
            p.line([(960, 160), (960, 920)], 6, INK)
        elif kind == 'hand':
            p.line([(200, 980), (820, 620)], 150, '#efe6d6')
            for j in range(4):
                p.line([(800, 600 + j * 34), (1120 - j * 26, 500 + j * 62)], 48, '#efe6d6')
        elif kind == 'stick':
            p.line([(520, 820), (1400, 300)], 90, '#b9a582')
            p.line([(700, 760), (760, 660)], 7, INK)
    move = next((k for q, k in MOVES if re.search(q, text.lower())), None)
    if move:
        ends = dict(side=[(560, 990), (1360, 990)], up=[(1780, 860), (1780, 330)], down=[(1780, 330), (1780, 860)])
        lines = [ends[move]] if move in ends else [[(120, 110), (330, 230)], [(1800, 110), (1590, 230)]] if move == 'in' else [[(330, 230), (120, 110)], [(1590, 230), (1800, 110)]]
        for a, b in lines:
            p.line([a, b], 14, '#b4452f')
            p.ellipse(*b, 26, 26, '#b4452f', outline=False)
    return who or last


def board(film_id):
    film = next(f for f in filmfmt.load_all() if f['id'] == film_id)
    people = {q['name']: (q['desc'], n) for n, q in enumerate(film['characters'])}
    n = max(len(s['shots']) for s in film['scenes'])
    cell_w, cell_h = int(PW * SCALE), int((PH + CAP) * SCALE)
    per_row = 2 if n > 2 else 3            # số cảnh trên một hàng
    col_w = cell_w * n + 16
    rows = -(-len(film['scenes']) // per_row)
    head, title = 34, 64
    surf = skia.Surface(col_w * per_row, title + rows * (cell_h + head + 12))
    c = surf.getCanvas()
    c.clear(color(PAPER))
    font, small, big = (skia.Font(skia.Typeface('DejaVu Sans', st), s) for st, s in ((skia.FontStyle.Bold(), 14), (skia.FontStyle.Normal(), 11.5), (skia.FontStyle.Bold(), 24)))
    ink = skia.Paint(Color=color(INK), AntiAlias=True)
    c.drawString(f"{film['id']}  {film['title']}", 14, 40, big, ink)
    c.drawString('Phác dàn cảnh từ shot list, không phải hình của phim' + (' · TRUYỆN GIẢ TƯỞNG' if film_id.startswith('WW3') else ''), 14, 58, small, ink)
    for i, s in enumerate(film['scenes']):
        x0, y0, last = (i % per_row) * col_w + 6, title + (i // per_row) * (cell_h + head + 12), []
        c.drawString(f"{s['n']}. {s['title']} · {s['place']} · {s['time']}"[:int(col_w / 7.6)], x0, y0 + 24, font, ink)
        for j, text in enumerate(s['shots']):
            x, y = x0 + j * cell_w, y0 + head
            seed = int(hashlib.sha256(f"{film_id}{i}{j}".encode()).hexdigest()[:6], 16) % 997
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(x, y, cell_w - 6, PH * SCALE))
            c.translate(x, y)
            c.scale(SCALE, SCALE)
            last = panel(c, text, s, people, last, seed)
            c.restore()
            c.drawRect(skia.Rect.MakeXYWH(x, y, cell_w - 6, PH * SCALE), skia.Paint(Color=color(INK), Style=skia.Paint.kStroke_Style, StrokeWidth=1.4, AntiAlias=True))
            words, line, yy = text.split(), '', y + PH * SCALE + 14
            for w in words + ['']:
                if not w or small.measureText(f'{line} {w}') > cell_w - 12:
                    c.drawString(line, x, yy, small, ink)
                    line, yy = w, yy + 14
                else:
                    line = f'{line} {w}'.strip()
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f'{film_id}.webp'
    surf.makeImageSnapshot().save(str(path), skia.kWEBP, 62)
    return film_id, sum(len(s['shots']) for s in film['scenes']), path.stat().st_size


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('films', nargs='*')
    ap.add_argument('--jobs', type=int, default=3)
    o = ap.parse_args()
    ids = o.films or [f['id'] for f in filmfmt.load_all()]
    with ProcessPoolExecutor(o.jobs) as pool:
        for i, n, b in pool.map(board, ids):
            print(i, n, 'khung', f'{b / 1000:.0f} KB')


if __name__ == '__main__':
    sys.exit(main())
