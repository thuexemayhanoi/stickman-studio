"""Write Lot A technical QA results into QA_200 of the v2 production workbook.

Only the technical columns change: Render (F), Kỹ thuật MP4 (I), Bằng chứng (K), MP4_SHA256 (O),
Đường dẫn master (P), Thời gian render (Q). Mobile/mute (G), Hình và âm (H) and the reviewer
columns (R-T) stay as they are ("Chưa" / UNSCORED): those need a person.

    python -m pipeline.lot_a_workbook [--check]
"""
import argparse
import json
import re
import zipfile
import subprocess
import tempfile
from pathlib import Path

import openpyxl
from openpyxl.utils import get_column_letter
from xml.sax.saxutils import escape

from pipeline.lot_a import FILMS, LOT_A, ROOT

BOOK = ROOT / 'matrix/odd-gym/ODDSTICK_GYM_200_FILM_PRODUCTION_MATRIX_v2.xlsx'
COLS = dict(render=6, mobile=7, av=8, mp4=9, evidence=11, sha=15, path=16, seconds=17, score=20)


def _cell_xml(prefix, ref, style, value):
    if isinstance(value, (int, float)):
        return f'<{prefix}c r="{ref}" s="{style}" t="n"><{prefix}v>{value}</{prefix}v></{prefix}c>'
    return (f'<{prefix}c r="{ref}" s="{style}" t="inlineStr"><{prefix}is><{prefix}t>{escape(value)}'
            f'</{prefix}t></{prefix}is></{prefix}c>')


def _set_cell(xml, prefix, ref, value):
    """Replace one existing cell element, keeping its style. Every other byte stays as written."""
    pat = re.compile(rf'<{re.escape(prefix)}c r="{ref}"(?P<attrs>[^>]*?)(?:/>|>.*?</{re.escape(prefix)}c>)', re.S)
    m = pat.search(xml)
    assert m, ref
    style = re.search(r's="(\d+)"', m.group('attrs')).group(1)
    return xml[:m.start()] + _cell_xml(prefix, ref, style, value) + xml[m.end():]


def update():
    """Patch the QA_200 sheet XML in place.

    openpyxl would drop the cached formula results the generator stored (the matrix tests read them with
    data_only=True), so only the cells named in COLS are rewritten and every other zip member is copied
    unchanged.
    """
    wb = openpyxl.load_workbook(BOOK, read_only=True)
    ws = wb['QA_200']
    head = [c.value for c in next(ws.iter_rows(min_row=6, max_row=6))]
    assert head[COLS['render'] - 1] == 'Render' and head[COLS['sha'] - 1] == 'MP4_SHA256'
    rows = {row[1].value: row[1].row for row in ws.iter_rows(min_row=7) if row[1].value}
    sheet_file = 'xl/worksheets/sheet%d.xml' % (wb.sheetnames.index('QA_200') + 1)
    wb.close()
    with zipfile.ZipFile(BOOK) as z:
        members = [(i, z.read(i.filename)) for i in z.infolist()]
    xml = dict((i.filename, d) for i, d in members)[sheet_file].decode('utf-8')
    prefix = 'ns0:' if '<ns0:worksheet' in xml else ''
    done = []
    for code in FILMS:
        lot = 'out/lot-a' if code in LOT_A else 'out/lot-bc'
        qa = ROOT / lot / code / 'QA.json'
        if not qa.exists():
            continue
        rep = json.loads(qa.read_text())
        r = rows[code]
        ok = 'Đạt' if rep['technical'] == 'TECHNICAL_PASS' else 'Sửa'
        values = {'render': 'Đạt', 'mp4': ok, 'evidence': f'{lot}/{code}/QA.json',
                  'sha': rep['sha256'], 'path': f'{lot}/{code}/{code}.mp4', 'seconds': rep['render_seconds']}
        for key, value in values.items():
            xml = _set_cell(xml, prefix, f'{get_column_letter(COLS[key])}{r}', value)
        done.append(code)
    tmp = BOOK.with_suffix('.tmp')
    with zipfile.ZipFile(tmp, 'w') as out:
        for info, data in members:
            out.writestr(info, xml.encode('utf-8') if info.filename == sheet_file else data)
    tmp.replace(BOOK)
    wb = openpyxl.load_workbook(BOOK)
    for code in done:
        assert wb['QA_200'].cell(rows[code], COLS['score']).value == 'UNSCORED'
    return done


def check():
    """Recalculate in LibreOffice and look for formula errors anywhere in the workbook."""
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', tmp, str(BOOK)],
                       check=True, capture_output=True, timeout=300)
        wb = openpyxl.load_workbook(Path(tmp) / BOOK.name, data_only=True)
        errors = [(ws.title, c.coordinate, c.value) for ws in wb for row in ws.iter_rows() for c in row
                  if isinstance(c.value, str) and c.value.startswith('#') and c.value.rstrip('!?0/').upper()
                  in ('#REF', '#VALUE', '#NAME', '#DIV', '#N/A', '#NUM', '#NULL')]
        qa = wb['QA_200']
        verdicts = {qa.cell(r, 2).value: qa.cell(r, 13).value for r in range(7, qa.max_row + 1)
                    if qa.cell(r, 2).value in FILMS}
    return errors, verdicts


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    if not a.check:
        print('updated', update())
    errors, verdicts = check()
    print('formula errors:', errors)
    print('QA verdicts:', sorted(set(verdicts.values())))
