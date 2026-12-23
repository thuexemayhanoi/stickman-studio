"""Hàm chung cho cú máy có nhiều chặng (lô 02, 03).

chang(x, (x0, dict), (x1, dict[, kiểu]), …)  đi qua từng mốc, đứng hẳn ở mỗi mốc; kênh không ghi thì giữ giá trị mốc trước.
bat(t, t0, d)      0→1 thật nhanh từ giây t0 trong d giây (vào gấp, ra êm).
rung(s, f, tan)    dao động tắt dần, 0 khi s <= 0.
giay(u, t)         độ dài cỡ máy tính bằng giây.
Quy ước của cả hai lô: zoom luôn >= 1, nên khung rộng nhất chính là cỡ máy đạo diễn đặt và không bao giờ lộ mép bối cảnh.
"""
import math

from .batch_01 import TAU, glide, hand, hump, length, soft  # noqa: F401  dùng chung với các lô sau

giay = length


def chang(x, *moc):
    cur, tai = {}, []
    for q in moc:
        cur = {**cur, **q[1]}
        tai.append((q[0], cur, q[2] if len(q) > 2 else glide))
    if x <= tai[0][0]:
        return dict(tai[0][1])
    for (x0, a, _), (x1, b, em) in zip(tai, tai[1:]):
        if x < x1:
            p = em((x - x0) / (x1 - x0))
            return {k: a.get(k, b[k]) + (b[k] - a.get(k, b[k])) * p for k in b}
    return dict(tai[-1][1])


def gap(x):
    """Vào gấp, ra êm: cho cú liếc, cú giật."""
    return glide(x, .22, .55)


def ro(x):
    """Rơi: vào chậm theo trọng lực, tới nơi còn nguyên tốc độ."""
    return min(1., max(0., x)) ** 2


def bat(t, t0, d):
    return gap((t - t0) / d)


def rung(s, f, tan):
    return 0. if s <= 0 else math.exp(-tan * s) * math.sin(TAU * f * s)
