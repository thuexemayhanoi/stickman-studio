"""Đặt tay nhân vật vào một điểm trên hình, dùng chung cho các đoạn thử."""
from ..core.motion import height_of
from ..core.registry import get


def tay(ma, x, face, *diem):
    """Kênh đặt tay tới một điểm trên hình: (tay, X, Y). ma: nhân vật, x: chỗ đứng, face: hướng."""
    h, out = height_of(get(ma)()), {}
    for side, X, Y in diem:
        out |= {side + 'x': (X - x) * face / h, side + 'y': (900 - Y) / h, side + 'w': 1., side + 'k': 0.}
    return out
