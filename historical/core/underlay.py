"""Lớp lót tự động cho bối cảnh: kéo màu ở chân mỗi lớp xa xuống phía sau lớp gần.

Lớp sâu trượt chậm hơn lớp gần, nên khi máy nhìn cao hay lùi xa thì giữa chân lớp xa và mép trên lớp gần hở ra một dải nền đen.
Lớp lót nằm cùng độ sâu, ngay sau lớp sinh ra nó, nên chỉ lộ đúng ở dải hở; khung nào vốn kín thì không đổi.
Chỉ nhận lớp chạy suốt bề ngang và có chân bị lớp gần che ở khung chuẩn (loại xà nhà, hàng rào, vật treo).
"""
import numpy as np
import skia

from .draw import Light, Pen

K, X0, Y0, X1, Y1 = 8, -480, -320, 2400, 1440         # một ô mẫu 8 px; vùng mẫu theo tọa độ sân khấu
WN, HN = (X1 - X0) // K, (Y1 - Y0) // K
KHUNG = (slice(-Y0 // K, (1080 - Y0) // K), slice(-X0 // K, (1920 - X0) // K))       # phần thấy ở khung chuẩn


def raster(layer, i):
    s = skia.Surface(WN, HN)
    c = s.getCanvas()
    c.scale(1 / K, 1 / K)
    c.translate(-X0, -Y0)
    layer.fn(Pen(c, 0., Light(), seed=i, outline=2.2))
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)


def smooth(v, r=10):
    p = np.pad(v, ((r, r), (0, 0)), mode='edge').cumsum(0)
    p = np.vstack([np.zeros((1, v.shape[1]), p.dtype), p])
    return (p[2 * r + 1:] - p[:-2 * r - 1]) / (2 * r + 1)


def build(b):
    """[(độ sâu, ảnh skia, skia.Rect)] cho một Backdrop."""
    far = [(q.depth, i, raster(q, i)) for i, q in enumerate(b.layers) if q.depth <= 1.0005]
    out = []
    rows = np.arange(HN)[:, None]
    for n, (d, i, a) in enumerate(far):
        if d >= 1:
            break
        dac = a[..., 3] > 235
        day = np.where(dac.any(0), HN - 1 - dac[::-1].argmax(0), -1)               # hàng đục thấp nhất từng cột
        if (day[KHUNG[1]] >= 0).mean() < .985 or np.median(day[KHUNG[1]]) >= HN - 3:
            continue
        day = np.where(day < 0, int(np.median(day[day >= 0])), day)
        lot = rows > day[None, :] - 1
        gan = np.zeros((HN, WN), bool)
        for _, _, q in far[n + 1:]:
            gan |= q[..., 3] > 235
        xa = dac.copy()
        for _, _, q in far[:n]:
            xa |= q[..., 3] > 20
        if ((rows > day[None, :] + 1) & ~gan & xa)[KHUNG].mean() > .0006:           # chân lớp để hở cảnh xa hơn (rào, xà, vật treo): không lót
            continue
        mau = np.stack([a[np.clip(day - k, 0, HN - 1), np.arange(WN), :3] for k in (1, 2, 3)]).mean(0)
        mau = smooth(mau)
        img = np.zeros((HN, WN, 4), np.uint8)
        img[..., :3] = np.clip(mau[None], 0, 255)
        img[..., 3] = lot * 255
        img[~lot] = 0
        out.append((d, skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType), skia.Rect.MakeLTRB(X0, Y0, X1, Y1)))
    return out
