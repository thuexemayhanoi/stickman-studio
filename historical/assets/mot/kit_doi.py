"""Cử chỉ tự mang bước chân mà người phải Ở LẠI chỗ mới khi hết clip.

Cảnh dời gốc nhân vật bằng lệnh `move`, clip trừ đúng quãng ấy khỏi hông, hai bàn chân và điểm nắm của tay. Chân trụ vẫn dính
đất như lúc viết, mà hết clip người đứng nguyên chỗ mới, không trượt lùi. Clip và lệnh `move` phải đi cùng nhau: đúng giây, đúng `dur`.
"""
from ...core import motion
from ...core.stage import _travel

DOI = ('rx', 'lnx', 'lfx', 'nx', 'fx')


def lenh(chang):
    """Meta `kem` cho đạo diễn: ((giây, 'move', quãng tính từ chỗ đứng đầu clip, dict(dur=...)), ...). Quãng nhân chiều cao nhân vật ra px, đổi dấu khi mặt quay trái."""
    return tuple((t, 'move', q, dict(dur=d)) for t, q, d in chang)


def theo(chang, clip, buoc=1 / 48):
    """`chang` = ((giây, quãng cộng dồn theo H, số giây đi), ...). Trả clip cùng hình trên đất như cũ, gốc nhân vật thì đi theo lệnh move."""
    def goc(t):
        x = 0.
        for t0, q, d in chang:
            if t > t0:
                x += (q - x) * _travel(min(1., (t - t0) / d), d)
        return x
    _, ray = motion._compile(clip)
    co = [c for c in DOI if c in ray]
    giu = [(t, {c: v for c, v in q.items() if c not in co}) for t, q in clip['keys']]
    n = round(clip['dur'] / buoc)
    day = [(i * buoc, {c: motion._at(ray[c], i * buoc, clip['dur'], False) - goc(i * buoc) for c in co}) for i in range(n + 1)]
    return {**clip, 'keys': sorted([q for q in giu if q[1]] + day, key=lambda q: q[0])}
