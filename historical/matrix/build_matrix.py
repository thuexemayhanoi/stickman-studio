"""Ghi historical/matrix/HISTORICAL_40_MASTER_MATRIX.xlsx từ kịch bản, sổ tài sản và biên nhận QA.

    python -m historical.matrix.build_matrix

Số đếm trong bảng là công thức, sửa trạng thái một mã ở tờ 'Tài sản' thì mọi tờ khác đổi theo.
"""
import csv
import json
import re

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

from ..core import registry
from . import filmfmt, needmap, registry_csv

OUT = registry.ROOT / 'matrix/HISTORICAL_40_MASTER_MATRIX.xlsx'
FONT = 'Arial'
HEAD, SOFT = PatternFill('solid', fgColor='23303B'), PatternFill('solid', fgColor='F1ECE2')
LINE = Border(bottom=Side('thin', color='D9D2C4'))
ERA_FILL = dict(WW1='E9E2D3', WW2='DDE4E8', WW3='E3DDEA', MED='E2E8DA', CQ='EFDFD3')
STATES = ['ĐÃ KIỂM', 'CẦN KIỂM', 'LÕI, CHỜ LÀM', 'KẾ HOẠCH']


def sheet(wb, name, cols, rows, wrap=(), freeze='B2', height=None, links=()):
    ws = wb.create_sheet(name)
    ws.append([c for c, _ in cols])
    for r in rows:
        ws.append(r)
    for k, (_, w) in enumerate(cols, 1):
        ws.column_dimensions[L(k)].width = w
        c = ws.cell(1, k)
        c.font, c.fill, c.alignment = Font(name=FONT, size=10, bold=True, color='FFFFFF'), HEAD, Alignment(wrap_text=True, vertical='center')
    names = [c for c, _ in cols]
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.font, c.border = Font(name=FONT, size=10), LINE
            c.alignment = Alignment(wrap_text=names[c.column - 1] in wrap, vertical='top')
            if names[c.column - 1] in links and str(c.value).startswith('http'):
                c.hyperlink, c.font = c.value, Font(name=FONT, size=10, color='1F5FA8', underline='single')
    ws.row_dimensions[1].height = 30
    if height:
        for i in range(2, ws.max_row + 1):
            ws.row_dimensions[i].height = height
    ws.freeze_panes, ws.auto_filter.ref = freeze, ws.dimensions
    ws.sheet_view.showGridLines = False
    return ws


def join(items, sep='\n'):
    return sep.join(items)


def trial(film_id):
    path = registry.ROOT / f'qa/evidence/trials/{film_id}.technical.json'
    return json.loads(path.read_text()) if path.exists() else None


def review(film_id):
    path = registry.ROOT / f'qa/evidence/trials/{film_id}.review.json'
    return json.loads(path.read_text()) if path.exists() else None


def english():
    """Phim tiếng Anh đã giao, đọc từ sổ giao hàng."""
    out = {}
    for line in (registry.ROOT / 'docs/ENGLISH_DELIVERY.md').read_text().splitlines():
        c = [x.strip() for x in line.strip('|').split('|')]
        if c[0].isdigit():
            out[c[1]] = f'ĐÃ GIAO {c[6]}, {c[3]}, máy kiểm {c[4]}, chờ người duyệt. {c[2]}'
    return out


def main():
    done = english()
    films = {f['id']: f for f in filmfmt.load_all()}
    assets = registry_csv.rows()
    where = {a['id']: a for a in assets}
    needs = needmap.load()
    wb = Workbook()
    wb.remove(wb.active)
    top = wb.create_sheet('Tổng quan')

    slots = [(e, f'{e}-{n:02d}') for e in filmfmt.ERAS for n in range(1, filmfmt.QUOTA[e] + 1)]
    rows = []
    for k, (era, i) in enumerate(slots, 2):
        f = films.get(i)
        got = [n for n in needs if n['film'] == i and n['code']]
        codes = sorted({n['code'] for n in got})
        ready, short = [c for c in codes if where[c]['trạng_thái'] == 'ĐÃ KIỂM'], [c for c in codes if where[c]['trạng_thái'] != 'ĐÃ KIỂM']
        t = trial(i)
        state = 'CHƯA CÓ KỊCH BẢN' if not f else 'ĐOẠN THỬ, CHỜ NGƯỜI DUYỆT' if t else 'KỊCH BẢN XONG, CHƯA RENDER'
        rows.append([i, filmfmt.ERAS[era], f['title'] if f else '', *([f[c] for c in ('logline', 'premise', 'period', 'place')] if f else [''] * 4),
                     join(f"{c['name']}: {c['role']}. Dáng: {c['desc']}" for c in f['characters']) if f else '', *([f['conflict'], f['twist'], f['theme'], f['fiction']] if f else [''] * 4),
                     join(f"Hồi {a['n']}. {a['title']}: {a['summary']}" for a in f['acts']) if f else '',
                     join(f"{s['id']}. {s['title']} ({s['publisher']}) {s['url']}" for s in f['sources']) if f and f['sources'] else ('Hư cấu hoàn toàn' if f else ''),
                     f'=COUNTIF(Cảnh!$A:$A,A{k})', f'=SUMIF(Cảnh!$A:$A,A{k},Cảnh!$G:$G)/60', f"=COUNTIFS('Nhu cầu'!$A:$A,A{k},'Nhu cầu'!$F:$F,\"ĐÃ KIỂM\")",
                     f"=COUNTIF('Nhu cầu'!$A:$A,A{k})-Q{k}", join(ready, ' '), join(short, ' '), state, f'../films/storyboard/{i}.webp' if (registry.ROOT / f'films/storyboard/{i}.webp').exists() else '', done.get(i, 'CHƯA GIAO')])
    ws = sheet(wb, '40 phim', [('Mã', 9), ('Thời kỳ', 15), ('Tên phim', 24), ('Tóm một câu', 42), ('Tiền đề', 42), ('Thời gian', 18), ('Địa điểm', 22), ('Nhân vật', 52), ('Xung đột', 42), ('Cú chuyển', 42), ('Chủ đề', 32), ('Thật và hư cấu', 46),
                               ('Ba hồi', 46), ('Nguồn', 52), ('Số cảnh', 9), ('Thời lượng dự kiến (phút)', 12), ('Nhu cầu đã đủ mã', 11), ('Nhu cầu còn thiếu', 11), ('Mã đã đủ', 34), ('Mã còn thiếu', 40), ('Trạng thái', 26), ('Storyboard phác', 34), ('Bản tiếng Anh', 44)],
               rows, wrap=('Tên phim', 'Tóm một câu', 'Tiền đề', 'Thời gian', 'Địa điểm', 'Nhân vật', 'Xung đột', 'Cú chuyển', 'Chủ đề', 'Thật và hư cấu', 'Ba hồi', 'Nguồn', 'Mã đã đủ', 'Mã còn thiếu', 'Trạng thái', 'Bản tiếng Anh'), links=('Storyboard phác',), freeze='D2', height=190)
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 16).number_format = '0.0'
        ws.cell(r, 1).fill = ws.cell(r, 2).fill = PatternFill('solid', fgColor=ERA_FILL[ws.cell(r, 1).value.split('-')[0]])
        ws.cell(r, 3).font = Font(name=FONT, size=11, bold=True)

    order = [films[i] for _, i in slots if i in films]
    sheet(wb, 'Cảnh', [('Phim', 9), ('Cảnh', 7), ('Hồi', 6), ('Tên cảnh', 26), ('Nơi', 26), ('Lúc', 20), ('Giây', 7), ('Ý kịch', 38), ('Storyboard: hình', 52), ('Âm', 42), ('Shot list', 44), ('Chuyển cảnh', 26), ('Thoại', 70)],
          [[f['id'], s['n'], s['act'], s['title'], s['place'], s['time'], s['sec'], s['beat'], s['visual'], s['audio'], join(f'{n}. {q}' for n, q in enumerate(s['shots'], 1)), s['transition'], join(f'{w}: {t}' for w, t in s['dialogue'])] for f in order for s in f['scenes']],
          wrap=('Tên cảnh', 'Nơi', 'Lúc', 'Ý kịch', 'Storyboard: hình', 'Âm', 'Shot list', 'Chuyển cảnh', 'Thoại'), freeze='E2')
    sheet(wb, 'Nguồn và dữ kiện', [('Phim', 9), ('Loại', 10), ('Mã nguồn', 10), ('Nội dung', 70), ('Nơi công bố', 34), ('Liên kết', 60), ('Dùng để đối chiếu', 60)],
          [r for f in order for r in ([[f['id'], 'Nguồn', s['id'], s['title'], s['publisher'], s['url'], s['supports']] for s in f['sources']] + [[f['id'], 'Dữ kiện', q['source'], q['claim'], '', '', ''] for q in f['facts']] + [[f['id'], 'Hư cấu', '', f['fiction'], '', '', '']])],
          wrap=('Nội dung', 'Nơi công bố', 'Dùng để đối chiếu', 'Liên kết'), links=('Liên kết',))
    last = len(assets) + 1
    sheet(wb, 'Nhu cầu', [('Phim', 9), ('Nhóm', 8), ('Cần gì', 66), ('Mã', 13), ('Cách nối', 13), ('Trạng thái mã', 18)],
          [[n['film'], n['kind'], n['need'], n['code'], n['cách_nối'], f"=IFERROR(INDEX('Tài sản'!$F$2:$F${last},MATCH(D{k},'Tài sản'!$A$2:$A${last},0)),\"chưa có mã\")"] for k, n in enumerate(needs, 2)], wrap=('Cần gì',))
    ws = sheet(wb, 'Tài sản', [('Mã', 13), ('Nhóm', 24), ('Thời kỳ', 9), ('Tên', 60), ('Lõi 400', 8), ('Trạng thái', 16), ('Phim cần', 26), ('Nguồn', 30), ('Giấy phép', 26), ('Phụ thuộc', 28), ('Căn cứ', 50), ('Preview', 40), ('Lệnh cảnh QA', 48), ('Biên nhận', 24), ('Điểm người xem', 14)],
               [[a[c] for c in ('id', 'nhóm', 'thời_kỳ', 'tên', 'lõi_400', 'trạng_thái', 'dùng_trong_phim', 'nguồn', 'giấy_phép', 'phụ_thuộc', 'cơ_sở', 'preview', 'cảnh_QA', 'biên_nhận', 'điểm_người_xem')] for a in assets], wrap=('Tên', 'Căn cứ'))

    qa = []
    for _, i in slots:
        t, v = trial(i), review(i)
        if t:
            x = t['info']
            qa.append([i, films[i]['title'], x['duration'] / 60, f"{t['passed']}/{t['total']}", 'ĐẠT' if t['ok'] else 'CÒN LỖI', v['total'] if v and v['mp4_sha256'] == t['mp4_sha256'] else None, v['reviewer'] if v else '', None, 'CHỜ NGƯỜI DUYỆT', x['bytes'] / 1e6, t['mp4_sha256']])
    ws = sheet(wb, 'QA đoạn thử', [('Phim', 9), ('Tên', 26), ('Phút', 8), ('Mục kỹ thuật đạt', 12), ('Kỹ thuật', 12), ('Điểm máy chấm hình và tiếng /100', 16), ('Ai chấm', 34), ('Điểm người duyệt /100', 14), ('Kết luận người duyệt', 22), ('MB', 9), ('SHA-256 của MP4', 68)], qa, wrap=('Ai chấm',))
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 3).number_format = ws.cell(r, 10).number_format = '0.0'

    def put(ref, v, size=10, bold=False, fill=None, color='000000', fmt=None):
        c = top[ref]
        c.value, c.font, c.alignment = v, Font(name=FONT, size=size, bold=bold, color=color), Alignment(vertical='center', wrap_text=False)
        if fill:
            c.fill = fill
        if fmt:
            c.number_format = fmt
    top.sheet_view.showGridLines = False
    for col, w in zip('ABCDEFGHI', (30, 13, 13, 13, 13, 13, 13, 13, 13)):
        top.column_dimensions[col].width = w
    put('A1', 'STICKMAN HISTORICAL CINEMA', 18, True)
    put('A2', 'Ma trận 40 phim dài và 1.320 mã tài sản. Số liệu lấy từ kịch bản và biên nhận trong repo.', 10, color='555555')
    for j, h in enumerate(['Thời kỳ', 'Phim mục tiêu', 'Đã có kịch bản', 'Số cảnh', 'Phút dự kiến', 'Đoạn thử'], 1):
        put(f'{L(j)}4', h, 10, True, HEAD, 'FFFFFF')
    for k, (e, name) in enumerate(filmfmt.ERAS.items(), 5):
        put(f'A{k}', name)
        put(f'B{k}', f"=COUNTIF('40 phim'!$B:$B,A{k})")
        put(f'C{k}', f"=COUNTIFS('40 phim'!$B:$B,A{k},'40 phim'!$O:$O,\">0\")")
        put(f'D{k}', f"=SUMIF('40 phim'!$B:$B,A{k},'40 phim'!$O:$O)")
        put(f'E{k}', f"=SUMIF('40 phim'!$B:$B,A{k},'40 phim'!$P:$P)", fmt='#,##0')
        put(f'F{k}', f"=COUNTIFS('40 phim'!$B:$B,A{k},'40 phim'!$U:$U,\"ĐOẠN THỬ*\")")
    put('A10', 'Tổng', 10, True, SOFT)
    for c in 'BCDEF':
        put(f'{c}10', f'=SUM({c}5:{c}9)', 10, True, SOFT, fmt='#,##0')
    for j, h in enumerate(['Nhóm tài sản', 'Mục tiêu', 'Lõi', *STATES], 1):
        put(f'{L(j)}13', h, 10, True, HEAD, 'FFFFFF')
    for k, name in enumerate(registry_csv.NAMES.values(), 14):
        put(f'A{k}', name)
        put(f'B{k}', f"=COUNTIF('Tài sản'!$B:$B,A{k})")
        put(f'C{k}', f"=COUNTIFS('Tài sản'!$B:$B,A{k},'Tài sản'!$E:$E,\"có\")")
        for c, st in zip('DEFG', STATES):
            put(f'{c}{k}', f"=COUNTIFS('Tài sản'!$B:$B,$A{k},'Tài sản'!$F:$F,{c}$13)")
    end = 13 + len(registry_csv.NAMES)
    put(f'A{end + 1}', 'Tổng', 10, True, SOFT)
    for c in 'BCDEFG':
        put(f'{c}{end + 1}', f'=SUM({c}14:{c}{end})', 10, True, SOFT, fmt='#,##0')
    notes = ['ĐÃ KIỂM: dùng được trong renderer, có preview và biên nhận kỹ thuật đúng phiên bản mã nguồn. Đây là máy kiểm, chưa phải người chấm đẹp hay xấu.',
             'CẦN KIỂM: đã dựng nhưng biên nhận thiếu, lỗi hoặc cũ hơn mã nguồn. LÕI, CHỜ LÀM: thuộc 400 mã lõi, chưa dựng. KẾ HOẠCH: chờ mở rộng sau khi duyệt ba đoạn thử.',
             'Thế chiến III là giả tưởng: thời gian, địa danh, cuộc chiến và tổ chức đều hư cấu.',
             'Thời lượng là dự kiến trong kịch bản, chưa phải số đo. Chưa phim dài nào được render.',
             'Nguồn lịch sử phần lớn được đối chiếu qua trích đoạn, chưa đọc toàn văn. Cần người am hiểu lịch sử duyệt trước khi làm phim dài.',
             'Storyboard phác được vẽ tự động từ shot list để dàn cảnh, không phải hình của phim.',
             'Mã đạo cụ vũ khí là đạo cụ sân khấu cách điệu, không vận hành và không mô phỏng cơ cấu thật.']
    for k, n in enumerate(notes, end + 4):
        put(f'A{k}', n, 10, color='444444')
    put(f'A{end + 3}', 'Cách đọc', 11, True)
    wb.move_sheet('Tổng quan', -(len(wb.sheetnames) - 1)) if wb.sheetnames[0] != 'Tổng quan' else None
    wb.save(OUT)
    print(OUT, len(films), 'phim', sum(len(f['scenes']) for f in films.values()), 'cảnh', len(needs), 'nhu cầu')


if __name__ == '__main__':
    main()
