"""Sinh docs/QA_REPORT.md từ biên nhận. Mọi con số lấy từ file, không chép tay.

    python -m historical.qa.report

Chép benchmark của đúng MP4 vào qa/evidence/trials/ (so sha256 với QA kỹ thuật) rồi viết báo cáo.
"""
import json
import shutil

from ..core import registry
from ..pipeline.build import OUT

EVID = registry.ROOT / 'qa/evidence/trials'
TRIALS = ('WW1-01', 'CQ-01', 'WW3-01')
ITEMS = dict(ke_chuyen=('Kể chuyện và nhịp', 20), dien_xuat=('Diễn xuất', 15), nhan_vat=('Nhận ra nhân vật', 10), boi_canh=('Bối cảnh, ánh sáng, máy quay', 15),
             dien_thoai=('Bố cục điện thoại', 10), loi=('Lời và khẩu hình', 10), am=('Nhạc, tiếng động, khoảng lặng', 10), lich_su=('Nhất quán lịch sử', 10))


def over(d):
    """Mức lời cao hơn nhạc, viết cho người đọc."""
    if not isinstance(d, dict):
        return f"{d} dB"
    return f"ít nhất {vn(d['min'])} dB (đo trên {d['phrases']} đoạn có nhạc nền)"


def load(name):
    p = EVID / name
    return json.loads(p.read_text()) if p.exists() else None


def row(*cells):
    return '| ' + ' | '.join(str(c) for c in cells) + ' |'


def vn(x, n=1):
    return f'{x:.{n}f}'.replace('.', ',')


def kho():
    """Điểm chấm độc lập từng mã của kho tài sản: lượt sau đè lượt trước."""
    diem, luot = {}, {}
    for p in sorted((registry.ROOT / 'qa/evidence/cham_doc_lap').glob('*.json'), key=lambda p: json.loads(p.read_text())['luot']):
        d = json.loads(p.read_text())
        for q in d['diem']:
            diem[q['id']], luot[q['id']] = q, d['luot']
    if not diem:
        return []
    md = ['## Chấm độc lập kho tài sản mở rộng', '', 'Tác nhân không tham gia làm tài sản chấm từng mã trên khung dựng lại; mã đã sửa được chấm lại, lấy điểm lượt sau cùng. 400 mã lõi không nằm trong bảng vì đã dùng và chấm qua ba đoạn thử. Tiếng động, nhạc và giọng chưa ai nghe, chỉ có số đo máy.', '',
          row('Nhóm', 'Số mã', 'Trung bình', 'Thấp nhất', 'Dưới 70', 'Lỗi chặn', 'Chấm lại'), row(*['---'] * 7)]
    for k in sorted({i.split('-')[1] for i in diem}):
        v = [q for i, q in diem.items() if i.split('-')[1] == k]
        md.append(row(k, len(v), vn(sum(q['diem'] for q in v) / len(v)), min(q['diem'] for q in v), sum(q['diem'] < 70 for q in v), sum(q['muc'] == 'chặn' for q in v), sum(luot[q['id']] > 1 for q in v)))
    low = sorted((q for q in diem.values() if q['diem'] < 75), key=lambda q: (q['id'].split('-')[1], q['diem']))
    return md + ['', '### Mã dưới 75 điểm: dùng được nhưng nên chọn khung hoặc kèm đạo cụ', '', *[f"- {q['id']} ({q['diem']}): {q['ly_do']}" for q in low], '']


def main():
    tech, bench, review, human = {}, {}, {}, {}
    for i in TRIALS:
        tech[i] = load(f'{i}.technical.json')
        src = OUT / i / 'benchmark.json'
        if src.exists() and tech[i] and json.loads(src.read_text())['sha256'] == tech[i]['mp4_sha256']:
            shutil.copyfile(src, EVID / f'{i}.benchmark.json')
        bench[i], r, h = load(f'{i}.benchmark.json'), load(f'{i}.review.json'), load(f'{i}.human.json')
        sha = tech[i] and tech[i]['mp4_sha256']
        review[i], human[i] = (r if r and r['mp4_sha256'] == sha else None), (h if h and h['mp4_sha256'] == sha else None)
    md = ['# QA ba đoạn thử và kho tài sản', '', 'Sinh tự động bằng `python -m historical.qa.report` từ `qa/evidence/trials/`. Mỗi bảng chỉ nói về đúng file MP4 có SHA-256 ghi dưới đây.', '',
          '## Tình trạng', '', row('Đoạn', 'SHA-256', 'Dài', 'QA kỹ thuật (máy đo)', 'Tác nhân QA độc lập', 'Người duyệt'), row(*['---'] * 6)]
    for i in TRIALS:
        t, r, h = tech[i], review[i], human[i]
        md.append(row(i, f"`{t['mp4_sha256'][:16]}…`" if t else 'chưa dựng', f"{vn(t['info']['duration'])} giây" if t else '–', f"{t['passed']}/{t['total']}" if t else '–',
                      f"{r['total']}/100" + (f", {len(r['blockers'])} lỗi chặn" if r['blockers'] else ', không lỗi chặn') if r else 'chưa chấm', f"{h['total']}/100" if h else '**CHỜ NGƯỜI DUYỆT**'))
    md += ['', 'Điểm của tác nhân là máy chấm: xem khung hình và số đo âm thanh, không nghe được như người. Điểm này chỉ quyết định việc đẩy và hợp nhất mã. Chưa có người duyệt thì chưa đoạn nào được ghi "Đạt".', '']
    if any(review.values()):
        md += ['## Điểm từng mục của tác nhân QA độc lập', '', row('Mục', 'Tối đa', *TRIALS), row(*['---'] * (2 + len(TRIALS)))]
        md += [row(name, top, *[review[i]['scores'][k] if review[i] else '–' for i in TRIALS]) for k, (name, top) in ITEMS.items()] + ['']
    md += ['## Benchmark thật trên máy này', '', row('Đoạn', 'Máy', 'Tiến trình', 'Khung', 'Thời gian dựng', 'So với thời lượng phim', 'ms/khung/tiến trình', 'RAM đỉnh', 'MP4', 'Tải máy trước khi chạy'), row(*['---'] * 10)]
    sach = [(f"{p.name.split('.')[0]}, bản trước", json.loads(p.read_text())) for p in sorted((EVID / 'rounds').glob('*.benchmark.json'))]
    for i, b in [(i, bench[i]) for i in TRIALS] + sach:
        if b:
            m = b['machine']
            md.append(row(i + ('' if b['jobs'] >= 4 else ' (máy đang bận việc khác)'), f"{m['vcpu']} vCPU {m['cpu'].split('@')[-1].strip()}, {vn(m['ram_gb'])} GB, không GPU", b['jobs'], b['frames'], f"{vn(b['wall_seconds'] / 60)} phút", f"{vn(b['realtime_factor'])} lần", vn(b['ms_per_frame_per_worker'], 0),
                          f"{vn(b['peak_ram_gb'], 2)} GB", f"{vn(b['mp4_bytes'] / 1e6)} MB", vn(b['load_before'])))
        else:
            md.append(row(i, *['chưa đo'] * 9))
    md += ['', 'Số đo dựng đủ từ đầu, không dùng lại khúc cũ. Không suy từ benchmark Shorts. Lời thoại lấy từ kho đệm nên thời gian đọc giọng không nằm trong số này. Tải máy là trung bình một phút ngay trước khi chạy. Dòng ghi "máy đang bận việc khác" được dựng ở mức ưu tiên thấp trong lúc máy còn dựng và kiểm tài sản, nên chậm hơn khả năng thật; khi đó lấy dòng "bản trước" cùng phim làm số tham chiếu (đo lúc không chạy việc nặng nào khác, trên MP4 có sha256 khác).', '', '## QA kỹ thuật từng đoạn', '']
    for i in TRIALS:
        t = tech[i]
        if not t:
            continue
        n = t['info']
        md += [f'### {i}', '', f"- {n['video']}, {n['audio']}, {n['frames']} khung, {vn(n['bitrate_mbps'], 2)} Mbps, {vn(n['bytes'] / 1e6)} MB",
               f"- Độ lớn {vn(n['lufs'])} LUFS, đỉnh thật {vn(n['true_peak'])} dBTP; lời cao hơn nhạc {over(n['mix'].get('voice_over_music_db'))}",
               f"- Khẩu hình: {n['lipsync']['within_2_frames']}/{n['lipsync']['lines']} câu khớp trong ±2 khung; {n['srt_cues']} phụ đề",
               f"- Máy nghe lại lời: CER trung bình {vn((n['dialogue']['cer_mean'] or 0) * 100)}% trên {n['dialogue']['lines']} câu"]
        bad = [k for k, ok in t['checks'].items() if not ok]
        md += [f"- **Mục hỏng:** {'; '.join(bad)}" if bad else '- Mọi mục đều đạt']
        if n['dialogue']['doubtful']:
            md += ['- Câu cần tai người nghe lại: ' + '; '.join(f"{q['key']} “{q['text']}” (máy nghe: “{q['heard']}”)" for q in n['dialogue']['doubtful'])]
        md += ['']
    if any(review.values()):
        md += ['## Lỗi tác nhân QA tìm thấy', '']
        for i in TRIALS:
            r = review[i]
            if r:
                md += [f'### {i}', '', *([f'- **Lỗi chặn:** {b}' for b in r['blockers']]), *[f"- {vn(float(q['t']))} s, {q['level']}: {q['what']}" for q in r['findings']], '', f"Cách chấm: {r['method']}", '']
    md += kho()
    (registry.ROOT / 'docs/QA_REPORT.md').write_text('\n'.join(md).rstrip() + '\n')
    print('docs/QA_REPORT.md', {i: (tech[i] and f"{tech[i]['passed']}/{tech[i]['total']}", review[i] and review[i]['total'], human[i] and human[i]['total']) for i in TRIALS})


if __name__ == '__main__':
    main()
