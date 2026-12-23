"""Trộn một cảnh, một chương hay một đoạn thử từ cue sheet (khuôn ở historical/docs/CONTRACT.md).

    build(cue_sheet, outdir) -> báo cáo, kèm đường dẫn 'mix', 'dialogue', 'music', 'effects'

Ghi dialogue.wav music.wav effects.wav mix.wav report.json. Tiếng động có `bed: true` kéo dài đủ `dur` giây,
vào ra theo `fade`, và lùi dưới lời; tiếng rời giữ nguyên.
Mọi `gain` tính bằng dB và 0 là mức đã cân sẵn: thoại -20 LUFS, nhạc nền -27, mỗi tiếng động theo `level`
của mã. Nhạc và nền tự lùi dưới lời nói theo cụm thoại, không thở theo từng chữ. Trong `quiet` nhạc tắt
hẳn, nền lùi 12 dB (còn hơi phòng, để không tưởng mất tiếng), tiếng rời đặt bên trong khoảng lặng vẫn giữ nguyên.
Cả bản nhắm -15 LUFS nhưng lời không vượt -13; cảnh quá ít lời sẽ nhỏ hơn mốc, `ok` thành false và có cảnh báo.
Ba stem cộng lại đúng bằng bản trộn trước limiter.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import soundfile as sf

from historical.core import registry
from . import dsp

SR = dsp.SR
TARGET, CEILING = -15., -1.7            # LUFS, dBTP (chừa 0,2 dB dưới mốc -1,5)
MUSIC_LEVEL, GAP, BED_GAP = -27., 14., 10.
HUSH = 12.                              # dB, nền lùi trong khoảng lặng
LOUDEST_VOICE = 2.                      # lời không to hơn mốc cả bản quá chừng này
CTRL = 100                              # Hz, nhịp của các đường gain


def _path(p, base):
    p = Path(p)
    return p if p.is_absolute() or p.exists() else base / p


def _mix_in(bus, x, t):
    dsp.add(bus, x.astype(np.float32), int(round(t * SR)))


def _ramp(n, spans, before, after):
    """Đường 0..1 ở nhịp CTRL: 1 trong các khoảng, lên/xuống hình sin."""
    y = np.zeros(n)
    t = np.arange(n) / CTRL
    for a, b in spans:
        up = np.clip((t - (a - before)) / max(before, 1e-3), 0, 1)
        down = np.clip((b + after - t) / max(after, 1e-3), 0, 1)
        y = np.maximum(y, .5 - .5 * np.cos(np.pi * np.minimum(up, down)))
    return y


def _apply(bus, curve_db):
    """Nhân bus với đường gain dB (nhịp CTRL), nội suy theo khúc để đỡ RAM."""
    at = np.arange(len(curve_db)) * SR / CTRL
    for a in range(0, len(bus), SR * 20):
        b = min(len(bus), a + SR * 20)
        bus[a:b] *= dsp.undb(np.interp(np.arange(a, b), at, curve_db))[:, None].astype(np.float32)


def _phrases(cues, join=1.4):
    """Gộp các câu sát nhau thành cụm để nhạc không nhấp nhô giữa hai câu."""
    out = []
    for a, b in sorted(cues):
        if out and a - out[-1][1] < join:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def _part_lufs(bus, a, b):
    return dsp.lufs(bus[max(0, int(a * SR)):max(1, int(b * SR))])


def _duck(voice, bed, phrases, n, gap, least, most, before, after):
    """Đường hạ mức (dB, <= 0) sao cho lời hơn nền ít nhất `gap` trong từng cụm thoại."""
    curve = np.zeros(n)
    for a, b in phrases:
        need = np.clip(gap - (_part_lufs(voice, a, b) - _part_lufs(bed, a, b)), least, most)
        curve = np.minimum(curve, -need * _ramp(n, [(a, b)], before, after))
    return curve


def _seat(x):
    """Hạ đỉnh từng câu trước khi trộn, giữ nguyên độ to, để bộ chặn đỉnh tổng gần như không phải làm việc."""
    was = dsp.lufs(x)
    y = dsp.compress(x, was + 2, 2.)
    y = dsp.limiter(y * dsp.undb(was - dsp.lufs(y)), was + 11.5)[0]
    return y * dsp.undb(was - dsp.lufs(y))


def _sound(sfx, s, bed):
    """Một tiếng động đúng độ dài cần. Mã không lặp mà dùng làm nền thì nối nhiều lượt khác hạt giống."""
    seed, dur = s.get('seed', int(s['t'] * 10)), s.get('dur')
    x = np.array(sfx.render(s['id'], SR, seed=seed, dur=dur), np.float64)
    if not dur:
        return x
    want = int(dur * SR)
    while bed and len(x) < want:
        seed += 1
        y = np.array(sfx.render(s['id'], SR, seed=seed, dur=dur), np.float64)
        k = min(int(.08 * SR), len(y) // 4)
        x, y = dsp.fade(x, 0, k / SR), dsp.fade(y, k / SR, 0)
        x = np.concatenate([x[:-k], x[-k:] + y[:k], y[k:]])
    return x[:want]


def build(cue_sheet, outdir, *, target=TARGET):
    from . import sfx
    base = Path('.')
    if not isinstance(cue_sheet, dict):
        base = Path(cue_sheet).resolve().parent
        cue_sheet = json.loads(Path(cue_sheet).read_text('utf-8'))
    c = cue_sheet
    dur = float(c['duration'])
    total, n = int(round(dur * SR)), int(np.ceil(dur * CTRL)) + 1
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    warn = []
    D, M, B, E = (np.zeros((total, 2), np.float32) for _ in range(4))    # thoại, nhạc, nền lặp, tiếng rời

    spans = []
    for d in c.get('dialogue', []):
        x, sr = sf.read(_path(d['wav'], base), dtype='float64')
        if sr != SR:
            raise ValueError(f"{d['key']}: wav {sr} Hz, cần {SR}")
        x = dsp.mono(x)
        end = d['t'] + len(x) / SR
        if end > dur + .01:
            warn.append(f"thoại {d['key']} tràn quá cuối {end - dur:.2f}s")
        y = dsp.space(_seat(x) * dsp.undb(d.get('gain') or 0), d.get('space', 'room'))
        _mix_in(D, dsp.pan(y, d.get('pan') or 0), d['t'])
        spans.append((d['t'], min(end, dur)))
    for a, b in zip(sorted(spans), sorted(spans)[1:]):
        if b[0] < a[1] - .05:
            warn.append(f'hai câu đè nhau quanh {b[0]:.2f}s')

    if c.get('music'):
        from . import music as mus
    for m in c.get('music', []):
        t0, t1 = max(0., m['t0']), min(dur, m['t1'])
        x = np.array(mus.render(m['id'], SR, dur=t1 - t0), np.float64)[:int((t1 - t0) * SR)]
        x *= dsp.undb(MUSIC_LEVEL + (m.get('gain') or 0) - dsp.lufs(x))
        _mix_in(M, dsp.fade(x, m.get('fade_in') or .02, m.get('fade_out') or .4), t0)

    for s in c.get('sfx', []):
        loop = bool(registry.get(s['id']).meta.get('loop') or s.get('bed'))
        x = _sound(sfx, s, loop)
        x *= dsp.undb(sfx.trim(s['id']) + (s.get('gain') or 0))
        if loop:
            fade = s['fade'] if s.get('fade') is not None else .7            # một số, hoặc [vào, ra]
            x = dsp.fade(x, *np.minimum(np.broadcast_to(fade, 2), len(x) / SR / 2))
        else:
            x = dsp.limiter(dsp.fade(x, .001, .08) if s.get('dur') else x, -9.)[0]     # va chạm gọn lại, không ép cả bản trộn
        if s.get('space'):
            x = dsp.space(x, s['space'])
        _mix_in(B if loop else E, dsp.pan(x, s.get('pan') or 0), s['t'])

    phrases = _phrases(spans)
    if phrases:
        _apply(M, _duck(D, M, phrases, n, GAP, 5., 24., .45, 1.1))
        _apply(B, _duck(D, B, phrases, n, BED_GAP, 2., 14., .35, .8))
    quiet = [tuple(q) for q in c.get('quiet', [])]
    if quiet:
        hush = _ramp(n, quiet, .5, .7)
        _apply(M, np.where(hush > .985, -120., 20 * np.log10(np.maximum(1 - hush, 1e-6))))
        _apply(B, -HUSH * hush)
    E += B
    del B

    pre = D + M + E
    if dsp.lufs(pre) < -90:
        raise ValueError('cue sheet không có tiếng nào')
    top = target + LOUDEST_VOICE - dsp.lufs(D) if spans else 99.   # cảnh ít lời thì chịu nhỏ hơn, không ép lời to lên
    want = min(target - dsp.lufs(pre), top)
    for _ in range(6):
        gain = want
        out, red = dsp.limiter(pre * dsp.undb(gain).astype(np.float32), CEILING)
        miss = target - dsp.lufs(out)
        want = min(gain + miss, top)
        if abs(want - gain) < .1:
            break
    g = np.float32(dsp.undb(gain))
    stems = {'dialogue': D, 'music': M, 'effects': E}
    for k, x in stems.items():
        x *= g
        top = float(np.max(np.abs(x))) if len(x) else 0
        if top >= 1:
            warn.append(f'stem {k} đỉnh {dsp.db(top):.1f} dBFS, đã ghi bằng float')
    kind = 'FLOAT' if any(np.max(np.abs(x)) >= 1 for x in stems.values()) else 'PCM_24'
    files = {}
    for k, x in [*stems.items(), ('mix', out.astype(np.float32))]:
        sf.write(outdir / f'{k}.wav', x, SR, subtype='PCM_24' if k == 'mix' else kind)
        files[k] = hashlib.sha256((outdir / f'{k}.wav').read_bytes()).hexdigest()

    rep = check(outdir, phrases, quiet)
    rep.update(duration=dur, target_lufs=target, static_gain_db=round(float(gain), 2),
               limiter={'max_db': round(float(-dsp.db(red.min())), 2),
                        'over_1db_pct': round(float(np.mean(red < .891) * 100), 2)},
               counts={k: len(c.get(k, [])) for k in ('dialogue', 'music', 'sfx', 'quiet')},
               warnings=warn, sha256=files, human_listen='chưa duyệt')
    if rep['lufs'] < target - .7:
        warn.append(f"cảnh ít lời: cả bản {rep['lufs']} LUFS, giữ lời ở {target + LOUDEST_VOICE:g} LUFS thay vì ép to")
    rep['ok'] = (abs(rep['lufs'] - target) <= .7 and rep['true_peak_dbtp'] <= -1.5
                 and rep['stem_sum_error_db'] < -60 and (rep['voice_over_music_db'] or {}).get('min', 99) >= 12
                 and all(q['mix_lufs'] <= rep['lufs'] - 18 or q['has_event'] for q in rep['quiet']))
    (outdir / 'report.json').write_text(json.dumps(rep, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    return {**rep, **{k: str(outdir / f'{k}.wav') for k in files}}


def check(outdir, phrases=(), quiet=()):
    """Đo lại từ file đã ghi, không dùng số trong lúc trộn."""
    f = {k: sf.read(Path(outdir) / f'{k}.wav', dtype='float32')[0] for k in ('dialogue', 'music', 'effects', 'mix')}
    if len({len(x) for x in f.values()}) != 1:
        raise ValueError('các stem không cùng độ dài')
    total = f['dialogue'] + f['music'] + f['effects']
    # chỗ limiter không chạm vào thì bản trộn phải trùng với tổng stem
    lim, red = dsp.limiter(total, CEILING)
    err = float(dsp.db(np.max(np.abs(lim - f['mix']))))
    gaps = [_part_lufs(f['dialogue'], a, b) - _part_lufs(f['music'], a, b) for a, b in phrases
            if _part_lufs(f['music'], a, b) > -90]
    beds = [_part_lufs(f['dialogue'], a, b) - _part_lufs(f['effects'], a, b) for a, b in phrases
            if _part_lufs(f['effects'], a, b) > -90]
    short = dsp.block_loudness(f['mix'], 3., 1.)
    live = short[short > -70]
    mom = dsp.block_loudness(f['mix'])

    def stat(v):
        return {'median': round(float(np.median(v)), 1), 'min': round(float(np.min(v)), 1), 'phrases': len(v)} if v else None
    return {'lufs': round(dsp.lufs(f['mix']), 2), 'true_peak_dbtp': round(dsp.true_peak(f['mix']), 2),
            'lra_lu': round(float(np.percentile(live, 95) - np.percentile(live, 10)), 1) if len(live) > 3 else None,
            'stem_sum_error_db': round(err, 1), 'voice_over_music_db': stat(gaps), 'voice_over_effects_db': stat(beds),
            'quiet': [{'t0': a, 't1': b, 'mix_lufs': round(_part_lufs(f['mix'], a + .5, b), 1),
                       'music_dbfs': round(dsp.rms_db(f['music'][int((a + .1) * SR):int(b * SR)]), 1),
                       'has_event': bool(any(p < b and q > a for p, q in phrases)
                                         or np.max(np.abs(f['effects'][int(a * SR):int(b * SR)]), initial=0) > .05)}
                      for a, b in quiet],
            'time_below_-45_lufs_s': round(float(np.sum(mom < -45) * .1), 1)}
