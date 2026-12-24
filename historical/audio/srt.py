"""Phụ đề SRT từ cue sheet.

    write(cue_sheet, 'film.srt') -> danh sách vấn đề (rỗng là đạt)
    check(srt_text, duration=None) -> danh sách vấn đề

Tối đa 2 dòng, mỗi dòng dưới 42 ký tự, cố giữ 20 ký tự/giây, không chồng, cách nhau ít nhất 2 khung.
Chỉ ghi lời, không ghi tên người nói, kể cả khi người nói ở ngoài hình.
"""
import json
import re
import unicodedata
from pathlib import Path

WIDTH, LINES, CPS, SHORTEST, GAP = 41, 2, 20., 1., 2 / 24
WEAK = set('và của là mà thì với cho ở để những một các cái như trong khi nếu vì nhưng hay hoặc rồi không chưa đã'
           ' sẽ đang rất'.split())
WEAK_EN = set('and of the a an but for with to in on at from that this which who so or if because when while than as is are was were'
              ' be been not my your his her its our their'.split())


def clean(text):
    text = re.sub(r'\[[^\]]*\]', '', unicodedata.normalize('NFC', text))
    return re.sub(r'\s+([,.;:!?…])', r'\1', ' '.join(text.split()))


def wrap(text, weak=WEAK):
    """Xuống dòng ở chỗ ngắt ý gần giữa, dòng dưới dài hơn chút thì đẹp hơn."""
    if len(text) <= WIDTH:
        return text
    best = None
    for m in re.finditer(' ', text):
        a, b = text[:m.start()], text[m.end():]
        if len(a) > WIDTH or len(b) > WIDTH:
            continue
        nxt = re.match(r'\w*', b).group().lower()
        cost = abs(len(b) - len(a) - 3) - 14 * (a[-1] in ',.;:!?…') - 5 * (nxt in weak) + 6 * (a.split()[-1].lower() in weak)
        if best is None or cost < best[0]:
            best = (cost, a + '\n' + b)
    return best[1] if best else text


def pieces(text, weak=WEAK):
    """Chia lời thành các mẩu vừa một khung phụ đề, cắt ở dấu câu trước, rồi tới liên từ."""
    limit = WIDTH * LINES - 4
    out = []
    for sent in re.findall(r'[^.!?…]+[.!?…]+["”’]?|[^.!?…]+$', text):
        sent = sent.strip()
        while len(sent) > limit or (len(sent) > WIDTH and '\n' not in wrap(sent, weak)):
            cuts = [m.end() for m in re.finditer(r'[,;:] ', sent) if 14 <= m.end() <= limit and len(sent) - m.end() >= 8]
            cuts = cuts or [m.start() + 1 for m in re.finditer(r' (?:%s)\b' % '|'.join(sorted(weak)), sent)
                            if 18 <= m.start() <= limit and len(sent) - m.start() >= 10]
            cuts = cuts or [m.end() for m in re.finditer(' ', sent) if m.end() <= limit] or [limit]
            k = min(cuts, key=lambda c: abs(c - len(sent) / max(2, -(-len(sent) // limit))))
            out.append(sent[:k].strip())
            sent = sent[k:].strip()
        if sent:
            out.append(sent)
    # hai câu cụt sát nhau thì để chung một khung
    joined = []
    for p in out:
        if joined and len(joined[-1]) + len(p) + 1 <= WIDTH:
            joined[-1] += ' ' + p
        else:
            joined.append(p)
    return joined


def _times(cue, parts, base):
    """Mốc của từng mẩu: theo chữ đã căn nếu có, không thì theo số âm tiết."""
    wav = Path(cue['wav']) if cue.get('wav') else None
    if wav and not wav.is_absolute() and not wav.exists():
        wav = base / wav
    dur = cue.get('dur')
    if dur is None:
        import soundfile as sf
        dur = sf.info(str(wav)).duration
    count = [max(1, len(re.findall(r'\w+', p))) for p in parts]
    edges = [0.]
    for k in count:
        edges.append(edges[-1] + k / sum(count))
    marks = [e * dur for e in edges]
    side = Path(f'{wav}.align.json') if wav else None
    if len(parts) > 1 and side and side.exists():
        w = json.loads(side.read_text('utf-8')).get('words') or []
        if len(w) >= sum(count):
            for i in range(1, len(parts)):
                k = min(len(w) - 1, round(edges[i] * len(w)))
                marks[i] = min(max(w[k][0], marks[i - 1] + .2), dur)
    return [cue['t'] + m for m in marks]


def entries(cue_sheet, base=Path('.')):
    """[(t0, t1, chữ)] đã giãn cho đủ đọc mà không chồng."""
    rows, weak = [], WEAK_EN if cue_sheet.get('lang') == 'en' else WEAK
    for cue in sorted(cue_sheet['dialogue'], key=lambda c: c['t']):
        parts = pieces(clean(cue['text']), weak)
        marks = _times(cue, parts, base)
        mine = []
        for i, p in enumerate(parts):
            mine.append([marks[i], marks[i + 1], p])
            if len(mine) > 1:                       # mẩu cụt chớp qua không kịp đọc thì ghép với mẩu bên cạnh
                (a, b, u), (_, e, v) = mine[-2:]
                both = f'{u} {v}'
                if any(t1 - t0 < SHORTEST or len(t) > CPS * (t1 - t0) for t0, t1, t in mine[-2:]) \
                        and (len(both) <= WIDTH or '\n' in wrap(both, weak)):
                    mine[-2:] = [[a, e, both]]
        rows += mine
    end = float(cue_sheet['duration'])
    out = []
    for i, (a, b, text) in enumerate(rows):
        if out and a < out[-1][1] and out[-1][1] - a > .4 and len(out[-1][2]) <= WIDTH - 2 and len(text) <= WIDTH - 2 \
                and '\n' not in out[-1][2]:
            out[-1][2] = f'- {out[-1][2]}\n- {text}'          # hai người nói đè nhau
            out[-1][1] = max(b, out[-1][1])
            continue
        limit = rows[i + 1][0] - GAP if i + 1 < len(rows) else end
        want = max(SHORTEST, len(text) / CPS)
        b = max(b, min(a + want, limit, b + 1.5))
        if out and a - out[-1][1] < GAP:
            out[-1][1] = max(out[-1][0] + .3, a - GAP)
        out.append([a, min(b, end), text])
    for i, q in enumerate(out):                             # nói nhanh, sát câu sau: cho phụ đề hiện sớm lên một chút, thiếu nữa thì câu sau hiện muộn lại
        lack = len(q[2]) / CPS - (q[1] - q[0])
        if lack > 0:
            q[0] = max(q[0] - min(lack, .42), out[i - 1][1] + GAP if i else 0.)
            lack = len(q[2]) / CPS - (q[1] - q[0])
            if lack > 0 and i + 1 < len(out):
                n = out[i + 1]
                move = max(0., min(lack, .3, n[1] - n[0] - max(SHORTEST, len(n[2]) / CPS)))
                if n[0] - q[1] < GAP + .02:
                    q[1], n[0] = q[1] + move, n[0] + move
            lack = len(q[2]) / CPS - (q[1] - q[0])
            if lack > 0 and i and q[0] - out[i - 1][1] < GAP + .02:         # vẫn thiếu: câu trước ngắn mà còn dư giờ thì nhường một chút
                p = out[i - 1]
                move = max(0., min(lack, .3, p[1] - p[0] - max(SHORTEST, len(p[2]) / CPS)))
                p[1], q[0] = p[1] - move, q[0] - move
    return [(a, b, t if '\n' in t else wrap(t, weak)) for a, b, t in out]


def stamp(t):
    ms = max(0, round(t * 1000))
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'


def dump(rows):
    return ''.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{t}\n\n' for i, (a, b, t) in enumerate(rows, 1))


def parse(text):
    rows = []
    for block in re.split(r'\n\s*\n', text.replace('\ufeff', '').strip()):
        lines = block.split('\n')
        h = re.fullmatch(r'(\d+):(\d\d):(\d\d),(\d{3}) --> (\d+):(\d\d):(\d\d),(\d{3})', lines[1].strip())
        if not lines[0].strip().isdigit() or not h:
            raise ValueError(f'khối SRT hỏng: {block[:60]!r}')
        v = list(map(int, h.groups()))
        rows.append((v[0] * 3600 + v[1] * 60 + v[2] + v[3] / 1000, v[4] * 3600 + v[5] * 60 + v[6] + v[7] / 1000,
                     '\n'.join(lines[2:])))
    return rows


def check(text, duration=None):
    bad, rows = [], parse(text)
    if text != unicodedata.normalize('NFC', text):
        bad.append('chữ chưa ở dạng NFC')
    for i, (a, b, t) in enumerate(rows, 1):
        lines = t.split('\n')
        if not t.strip():
            bad.append(f'{i}: trống')
        if len(lines) > LINES or max(map(len, lines)) > WIDTH:
            bad.append(f'{i}: {len(lines)} dòng, dài nhất {max(map(len, lines))} ký tự')
        if b <= a:
            bad.append(f'{i}: thời gian ngược')
        elif len(t.replace('\n', ' ')) / (b - a) > CPS + .5:
            bad.append(f"{i}: nhanh {len(t.replace(chr(10), ' ')) / (b - a):.0f} ký tự/giây")
        if i > 1 and a < rows[i - 2][1] - 1e-6:
            bad.append(f'{i}: chồng lên khung trước')
    if duration and rows and rows[-1][1] > duration + .01:
        bad.append('khung cuối vượt quá phim')
    return bad


def write(cue_sheet, path):
    base = Path('.')
    if not isinstance(cue_sheet, dict):
        base = Path(cue_sheet).resolve().parent
        cue_sheet = json.loads(Path(cue_sheet).read_text('utf-8'))
    text = dump(entries(cue_sheet, base))
    Path(path).write_text(text, 'utf-8')
    return check(text, cue_sheet['duration'])
