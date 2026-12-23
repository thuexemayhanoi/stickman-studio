"""Hàm dùng chung của các lô chuyển động 04–10: ghi khóa gọn, tay đặt theo điểm chạm, bước chân, run, gõ lặp.

Hai cách đặt tay:
- N(x, y), F(x, y): bàn tay gần/xa tới điểm tuyệt đối (gốc ở đất giữa hai chân, theo H). Dùng khi tay chạm đồ vật: thân cúi ngả mà tay vẫn dính.
- Nv(x, y), Fv(x, y): bàn tay đặt theo vai, nên chạy được cả khi đứng lẫn khi ngồi. Dùng cho cử chỉ nói chuyện, ăn, uống, cầm giấy.
Tham số `co` rút ngắn bắp tay khi khuỷu chĩa về phía máy (tay đưa lên mặt), `h` là dáng bàn tay.
"""
import math

from ...core.rig import REST, _ik


def k(t, *parts, **ch):
    """Một khóa: gộp các mẩu (N, F, chan...) với kênh lẻ."""
    d = {}
    for p in parts:
        d.update(p)
    d.update(ch)
    return float(t), d


def _abs(s, x, y, co, h):
    d = {s + 'x': x, s + 'y': y, s + 'w': 1., s + 'k': co}
    return {**d, 'h' + s: h} if h else d


def N(x, y, co=0., h=None):
    return _abs('n', x, y, co, h)


def F(x, y, co=0., h=None):
    return _abs('f', x, y, co, h)


def _vai(s, x, y, co, h, khuyu):
    up = .152 * (1 - co)
    el, ha = _ik((0., 0.), (x, y), up, .148, khuyu or (-1 if x >= 0 else 1))
    a1 = math.degrees(math.atan2(el[0], -el[1]))
    a2 = math.degrees(math.atan2(ha[0] - el[0], el[1] - ha[1]))
    d = {s + '1': a1, s + '2': (a2 - a1 + 180) % 360 - 180, s + 'k': co, s + 'w': 0.}
    return {**d, 'h' + s: h} if h else d


def Nv(x, y, co=0., h=None, khuyu=None):
    return _vai('n', x, y, co, h, khuyu)


def Fv(x, y, co=0., h=None, khuyu=None):
    return _vai('f', x, y, co, h, khuyu)


def chan(n=None, f=None):
    """Bàn chân: (x, y, độ nhón) hoặc (x,)."""
    d = {}
    for s, v in (('n', n), ('f', f)):
        if v is not None:
            x, y, tp = (*v, 0., 0.)[:3] if len(v) < 3 else v
            d.update({f'l{s}x': x, f'l{s}y': y, f't{s}p': tp})
    return d


def giu_nhip(keys, tre, dur=None):
    """Khóa là tư thế ĐẾN NƠI. Hai khóa cách xa nhau thì kênh nằm chờ (chỉ trôi rất nhẹ) rồi mới đi trong `tre` giây cuối.
    Không có bước này mọi kênh sẽ trôi đều suốt khoảng trống, mắt đang nhắm tự hé, tay đang giữ tự tuột."""
    keys = sorted(keys, key=lambda q: q[0])
    if not tre:
        return keys
    rail = {}
    for t, d in keys:
        for c, v in d.items():
            rail.setdefault(c, []).append((t, v))
    out = list(keys)
    for c, q in rail.items():
        if isinstance(q[0][1], str):
            continue
        if dur and len(q) > 1 and q[-1][0] < dur - 1e-6:            # vòng lặp: khóa cuối nối về khóa đầu
            q = [*q, (q[0][0] + dur, q[0][1])]
        for (t0, a), (t1, b) in zip(q, q[1:]):
            if t1 - t0 > tre * 1.35 and abs(b - a) > 1e-6:
                t = t1 - tre
                out.append((t % dur if dur else t, {c: a + .16 * (b - a)}))
    return sorted(out, key=lambda q: q[0])


def lap(dur, *keys, tre=.95, **meta):
    """Tư thế nền lặp."""
    return dict(kind='base', dur=dur, loop=True, keys=giu_nhip(keys, tre, dur), **meta)


def cu(dur, *keys, fade=.32, add=False, tre=.75):
    """Cử chỉ một lần."""
    return dict(kind='gesture', dur=dur, fade=fade, add=add, keys=giu_nhip(keys, tre))


def mat(dur, *keys, tre=.7):
    """Nét mặt có diễn tiến, giữ tới khi có nét mặt khác."""
    return dict(kind='face', dur=dur, loop=False, keys=giu_nhip(keys, tre))


def di(**g):
    return dict(kind='gait', gait=g)


def run(t0, t1, buoc=.07, **bien):
    """Run rẩy tắt dần: mỗi kênh dao động quanh giá trị (tâm, biên độ)."""
    n = max(2, int((t1 - t0) / buoc))
    return [(t0 + i * buoc, {c: tam + (bd if i % 2 else -bd) * (1 - i / n) for c, (tam, bd) in bien.items()}) for i in range(n)] + [(t1, {c: tam for c, (tam, _) in bien.items()})]


def buoc(t0, dt, tu, *di_, lift=.045, nhon=12., ry=-.008, nhun=.012):
    """Bước thật trong một cử chỉ, chân trụ dính đất: `tu` = (x chân gần, x chân xa) lúc đầu, mỗi bước = ('n' hoặc 'f', x mới).
    Hông đi giữa hai chân, không khựng ở từng bước. Hết clip thân trôi về chỗ cũ, nên đạo diễn cắt cảnh hoặc `set x` đúng lúc."""
    p = dict(n=tu[0], f=tu[1])
    out = [(t0, {**chan((p['n'],), (p['f'],)), 'rx': (p['n'] + p['f']) / 2, 'ry': ry})]
    for i, (s, x) in enumerate(di_):
        t, a, r0 = t0 + i * dt, p[s], (p['n'] + p['f']) / 2
        p[s] = x
        out += [(t + .5 * dt, {f'l{s}x': (a + x) / 2, f'l{s}y': lift, f't{s}p': nhon, 'ry': ry + nhun, 'rx': (r0 + (p['n'] + p['f']) / 2) / 2}),
                (t + dt, {**chan((p['n'],), (p['f'],)), 'rx': (p['n'] + p['f']) / 2, 'ry': ry})]
    return out


def dap(t0, t1, chuky, tam=(.06, .14), r=.060, pha=0.):
    """Hai bàn chân quay tròn trên bàn đạp, lệch nhau nửa vòng."""
    n = max(1, round((t1 - t0) / chuky * 8))
    out = []
    for i in range(n + 1):
        a = math.tau * (i / 8 + pha)
        out.append((t0 + i * chuky / 8, chan((tam[0] + r * math.sin(a), tam[1] + r * math.cos(a), 10 - 12 * math.cos(a)), (tam[0] - r * math.sin(a), tam[1] - r * math.cos(a), 10 + 12 * math.cos(a)))))
    return out


NGHI = dict(REST)
BUONG = dict(n1=-4., n2=8., f1=6., f2=8., nw=0., fw=0., hn='relax', hf='relax')     # hai tay buông xuôi
NGOI = dict(ry=-.185, lnx=.200, lfx=.262, lny=0., lfy=0., tnp=0., tfp=0.)           # mặt ghế .26 H
QUY = dict(ry=-.352, lnx=-.026, lfx=.012, lny=0., lfy=0., tnp=176., tfp=176.)       # quỳ, ngồi lên gót
BET = dict(rx=-.090, ry=-.432, lnx=.120, lfx=.165, lny=0., lfy=0.)                  # ngồi bệt co gối
KHOANH = dict(rx=-.045, ry=-.388, lnx=-.048, lfx=-.020, lny=0., lfy=0., tnp=0., tfp=0.)  # khoanh chân trên chiếu: gót nằm ngay dưới hông nên gối ngả ra trước
XOM = dict(rx=-.055, ry=-.335, lnx=.020, lfx=.075, lny=0., lfy=0.)                  # ngồi xổm
