"""Automatic QA and contact sheet for the Odd Gym supporting cast.

Auto checks only. Human visual scores stay UNSCORED and are recorded separately.

    python -m assets.odd_gym_cast.qa [--sheet out/odd-gym-cast/contact-sheet.png] [--json qa/odd-gym-cast/summary.json]
"""
import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

from assets import odd_gym_v2
from assets.odd_gym_v2 import art, motion as v2_motion
from . import EXPRESSIONS, MOTIONS, NEUTRAL, ROLES, VIEWS, catalog, character, pose, silhouette

ROOT = Path(__file__).resolve().parents[2]
CANVAS = (246, 241, 230, 255)


def mask(im):
    return im.getchannel('A').point(lambda p: 255 if p > 40 else 0)


def normalised(im, size=96):
    """Silhouette cropped to its box and scaled to a fixed height, centred on a square."""
    m = mask(im)
    box = m.getbbox()
    m = m.crop(box)
    w, h = m.size
    m = m.resize((max(1, round(w * size / h)), size))
    out = Image.new('L', (size * 2, size))
    out.paste(m, ((size * 2 - m.width) // 2, 0))
    return out


def iou(a, b):
    inter = ImageChops.multiply(a, b).getbbox()
    ab, bb = a.tobytes(), b.tobytes()
    pa = sum(1 for p in ab if p)
    pb = sum(1 for p in bb if p)
    both = sum(1 for x, y in zip(ab, bb) if x and y)
    return 0.0 if inter is None else both / (pa + pb - both)


def diff(a, b):
    """Share of pixels that differ between two RGBA renders."""
    d = ImageChops.difference(a.convert('RGBA'), b.convert('RGBA')).convert('L').point(lambda p: 255 if p > 24 else 0)
    return sum(1 for p in d.tobytes() if p) / (a.width * a.height)


def main_cast():
    rows = {a['params']['rig']: a for a in odd_gym_v2.catalog()
            if a['kind'] == 'character' and a['params']['view'] == 'front' and a['params']['expression'] == 'neutral'}
    return {'A': art.character(rows['A']), 'B': art.character(rows['B'])}


def run():
    cat = catalog()
    checks, details = {}, {}
    ab = main_cast()
    ab_shape = {k: silhouette(v) for k, v in ab.items()}
    ab_norm = {k: normalised(v) for k, v in ab.items()}

    fronts = {r: character(r) for r in ROLES}
    norm = {r: normalised(im) for r, im in fronts.items()}
    for role, im in fronts.items():
        w, h, area = silhouette(im)
        sims = {k: round(iou(norm[role], ab_norm[k]), 3) for k in ab_norm}
        size_gap = {k: round(abs(h - ab_shape[k][1]) / ab_shape[k][1] + abs(area - ab_shape[k][2]) / ab_shape[k][2], 3)
                    for k in ab_shape}
        # different from A and B: either the outline differs, or the size class does
        distinct = all(sims[k] < .72 or size_gap[k] > .35 for k in sims)
        details[role] = dict(width=w, height=h, area=area, iou_vs=sims, size_gap_vs=size_gap)
        checks[f'{role}_silhouette_distinct_from_A_B'] = distinct
    for a, b in combinations(ROLES, 2):
        v = round(iou(norm[a], norm[b]), 3)
        details[f'iou_{a}_{b}'] = v
        checks[f'{a}_vs_{b}_distinct'] = v < .8 or abs(details[a]['height'] - details[b]['height']) > 30

    for role in ROLES:
        faces = {e: character(role, expression=e) for e in EXPRESSIONS}
        pairs = [diff(faces[x], faces[y]) for x, y in combinations(EXPRESSIONS, 2)]
        details[f'{role}_expression_min_diff'] = round(min(pairs), 5)
        checks[f'{role}_8_expressions_distinct'] = len(faces) == 8 and min(pairs) > 0.0004
        views = {v: character(role, view=v) for v in VIEWS}
        vpairs = [diff(views[x], views[y]) for x, y in combinations(VIEWS, 2)]
        details[f'{role}_view_min_diff'] = round(min(vpairs), 5)
        checks[f'{role}_front_side_back_distinct'] = min(vpairs) > .002

    mots = [a for a in cat if a['kind'] == 'motion']
    by_role = {r: [m for m in mots if m['params']['role'] == r] for r in ROLES}
    v2_tracks = [json.dumps(a['params'].get('tracks')) for a in odd_gym_v2.catalog() if a['kind'] == 'motion']
    for role, ms in by_role.items():
        checks[f'{role}_has_6_motions'] = len(ms) == 6
        closed = all(m['params']['tracks'][0][1] == NEUTRAL and m['params']['tracks'][-1][1] == NEUTRAL for m in ms)
        checks[f'{role}_motions_closed_loops'] = closed
        sampled = []
        for m in ms:
            frames = [pose(m, i / 24) for i in range(24)]
            jump = max(max(abs(a - b) for a, b in zip(frames[i], frames[i + 1])) for i in range(23))
            sampled.append((m['name'], round(jump, 2)))
        details[f'{role}_max_channel_step_per_24th'] = sampled
        checks[f'{role}_motions_no_pops'] = all(j < 22 for _, j in sampled)
        sigs = {json.dumps(m['params']['tracks']) for m in ms}
        checks[f'{role}_motions_unique'] = len(sigs) == 6 and not sigs & set(v2_tracks)

    char_rows = [a for a in cat if a['kind'] == 'character']
    checks['every_asset_original_license'] = all(a['license'] == 'LicenseRef-StudioOriginal' for a in cat)
    checks['robot_derived_from_OG_PROP_114'] = ROLES['robot']['source'] == 'OG-PROP-114'
    checks['not_used_in_lot_a'] = all('long compilation only' in a['usage'] for a in cat)
    counts = dict(characters=len(char_rows), motions=len(mots))
    return dict(module='assets.odd_gym_cast', counts=counts, checks=checks, details=details,
                auto_qa='PASS' if all(checks.values()) else 'FAIL',
                human_visual_score='UNSCORED', human_reviewer=None,
                note='Automatic checks only; a person must still review the contact sheet.')


def contact_sheet(path):
    cell, pad = 150, 8
    cols = len(EXPRESSIONS) + 2 + 6
    rows_per_role = 2
    W = cols * cell + pad * 2
    H = len(ROLES) * rows_per_role * cell + pad * 2 + 20
    sheet = Image.new('RGBA', (W, H), CANVAS)
    d = ImageDraw.Draw(sheet)
    cat = catalog()
    y = pad
    for role in ROLES:
        x = pad
        for e in EXPRESSIONS:
            sheet.alpha_composite(character(role, size=cell, expression=e), (x, y)); x += cell
        for v in ('side', 'back'):
            sheet.alpha_composite(character(role, size=cell, view=v), (x, y)); x += cell
        for m in [a for a in cat if a['kind'] == 'motion' and a['params']['role'] == role]:
            sheet.alpha_composite(character(role, pose(m, .5), size=cell), (x, y)); x += cell
        y += cell
        x = pad
        ms = [a for a in cat if a['kind'] == 'motion' and a['params']['role'] == role]
        for m in ms[:2]:
            for t in (.2, .35, .5, .65, .8):
                sheet.alpha_composite(character(role, pose(m, t), size=cell, view='side'), (x, y)); x += cell
        for m in ms[2:3]:
            for t in (.25, .5, .75):
                sheet.alpha_composite(character(role, pose(m, t), size=cell), (x, y)); x += cell
        y += cell
        d.line([(pad, y - 2), (W - pad, y - 2)], fill=(200, 190, 170, 255), width=2)
    path.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert('RGB').save(path)
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--sheet', type=Path, default=ROOT / 'out/odd-gym-cast/contact-sheet.png')
    p.add_argument('--json', type=Path, default=ROOT / 'qa/odd-gym-cast/summary.json')
    a = p.parse_args()
    report = run()
    report['contact_sheet'] = str(a.sheet.relative_to(ROOT)) if a.sheet.is_relative_to(ROOT) else str(a.sheet)
    report['contact_sheet_sha256'] = contact_sheet(a.sheet)
    a.json.parent.mkdir(parents=True, exist_ok=True)
    a.json.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    (a.json.parent / 'catalog.json').write_text(json.dumps(catalog(), indent=2, ensure_ascii=False) + '\n')
    print(report['auto_qa'], report['counts'], [k for k, v in report['checks'].items() if not v])


if __name__ == '__main__':
    main()
