"""Lô 01 máy quay: HC-CAM-001..018, mỗi mã một ý đồ kể chuyện.

Mỗi hàm nhận u (0..1 trong cỡ máy) và t (giây từ đầu cỡ máy), trả dict(dx, dy, zoom, rot):
    dx dương: máy sang phải (hình trôi trái); dy dương: máy hạ thấp; zoom nhân thêm vào cỡ máy; rot độ, dương là nghiêng theo chiều kim đồng hồ.
Quy ước chung: `amount` là độ mạnh, 0 là đứng yên. Chuyển động có đích đều vào và ra bằng tốc độ 0 nên chỗ cắt không giật.
Tay cầm và rung dùng tổng sóng trơn, tiền định theo t, nhỏ hơn lề an toàn của lớp nền tĩnh (24 đơn vị).
"""
import math

from ...core.draw import clamp, lerp
from ...core.registry import asset

TAU = math.tau


def soft(x):
    """0→1, tốc độ và gia tốc bằng 0 ở hai đầu."""
    x = clamp(x)
    return x * x * x * (x * (x * 6 - 15) + 10)


def glide(u, a=.3, b=None):
    """0→1 kiểu xe ray: lấy đà trong a, chạy đều, hãm trong b."""
    u, b = clamp(u), a if b is None else b
    v = 1 / (1 - (a + b) / 2)

    def ramp(x):                    # tích phân của đoạn tăng tốc trơn 0→1
        return x * x * x - x ** 4 / 2
    if u < a:
        return v * a * ramp(u / a)
    if u > 1 - b:
        return 1 - v * b * ramp((1 - u) / b)
    return v * (a / 2 + u - a)


def hump(u):
    """0→1→0, êm ở cả ba chỗ."""
    return math.sin(math.pi * clamp(u)) ** 2


def hand(t, seed, f=1.):
    """Nhiễu trơn quanh 0, biên khoảng ±1; f là nhịp chính (Hz)."""
    p = (math.sin(seed * 12.9898) * 43758.5453) % 1. * TAU
    return (.52 * math.sin(TAU * f * t + p) + .30 * math.sin(TAU * f * 1.618 * t + p * 2.3 + 1.1) + .18 * math.sin(TAU * f * 2.41 * t + p * 3.7 + 2.6)
            + .24 * math.sin(TAU * f * .37 * t + p * 1.7 + .4)) / 1.05


def length(u, t):
    """Độ dài cỡ máy (giây), suy từ u và t."""
    return t / u if u > 1e-6 else 1e9


@asset('HC-CAM-001', 'Đẩy vào chậm theo nhịp thở', era='ALL', basis='ngôn ngữ máy: lại gần để nghe')
def push_breath(u, t, amount=.11, breath=3.8):
    """Lại gần nhân vật; độ đẩy phập phồng rất nhẹ theo một nhịp thở (breath giây)."""
    live = hump(u) * .055 * math.sin(TAU * t / breath)
    p = glide(u, .32) + live
    return dict(zoom=1 + amount * p, dy=-34 * amount * hump(u) * math.sin(TAU * t / breath + .9))


@asset('HC-CAM-002', 'Kéo ra, bỏ nhân vật lại một mình', era='ALL', basis='ngôn ngữ máy: khoảng trống mở quanh người ở lại')
def pull_alone(u, t, amount=.34, sink=95.):
    """Lùi nhanh lúc đầu rồi kéo dài mãi; người nhỏ dần và lún thấp trong khung, phía trên là khoảng trống."""
    p = 1 - (1 - soft(u * .92 + .08 * u * u)) ** 1.55
    return dict(zoom=1 + amount * (1 - p), dy=-sink * p * min(1., amount / .34))


@asset('HC-CAM-003', 'Trượt ngang dọc hàng người', era='ALL', basis='ngôn ngữ máy: xe ray đi dọc hàng')
def dolly_line(u, t, amount=190., dir=1, zoom=1.05):
    """Xe ray chạy đều qua hàng người; dir=1 sang phải, -1 sang trái. Khung giữa cỡ máy đúng bằng khung gốc."""
    return dict(dx=dir * amount * (2 * glide(u, .24) - 1), dy=1.6 * hand(t, 3.1, .8) * hump(u), zoom=zoom)


@asset('HC-CAM-004', 'Cẩu lên cao dần', era='ALL', basis='ngôn ngữ máy: thấy rộng ra, người bé lại')
def crane_up(u, t, amount=210., zoom=.20):
    """Bắt đầu gần và thấp, nhấc lên rồi nới rộng; kết ở cỡ máy gốc nhìn từ trên."""
    lift, wide = glide(u, .42, .30), soft((u - .10) / .90)
    return dict(dy=-amount * lift, zoom=1 + zoom * (1 - wide), rot=-.5 * hump(u))


@asset('HC-CAM-005', 'Cẩu hạ xuống, đáp ngang mắt', era='ALL', basis='ngôn ngữ máy: từ cảnh về với một người')
def crane_down(u, t, amount=240., zoom=.14, land=.80):
    """Từ trên hạ xuống, chạm ngang mắt ở `land`, nhún một nhịp nhỏ rồi yên."""
    p = glide(u / land, .30, .46)
    give = 0. if u < land - .08 else hump((u - land + .08) / (1.08 - land))
    return dict(dy=-amount * (1 - p) + 9 * give, zoom=1 + zoom * p - .008 * give)


@asset('HC-CAM-006', 'Cầm tay nhẹ', era='ALL', basis='ngôn ngữ máy: có người đang nhìn')
def hand_soft(u, t, amount=1., zoom=1.035):
    """Người cầm máy đứng yên và thở: trôi chậm quanh khung, không rung."""
    return dict(dx=amount * 8.5 * hand(t, 1.3, .34), dy=amount * (6 * hand(t, 2.7, .41) + 2.2 * math.sin(TAU * t / 3.6)), rot=amount * .30 * hand(t, 4.9, .27), zoom=zoom)


@asset('HC-CAM-007', 'Cầm tay gấp, bước chạy', era='ALL', basis='ngôn ngữ máy: chạy theo, hụt hơi')
def hand_run(u, t, amount=1., pace=2.7, zoom=1.11):
    """Nảy theo bước chân (pace bước/giây), vai lắc nửa nhịp, khung lệch vì không kịp ngắm."""
    step, sway = TAU * pace * t, math.pi * pace * t
    dy = 9 * math.cos(step) - 3.2 * math.cos(2 * step + .5) + 6 * hand(t, 7.7, .9)
    dx = 10 * math.sin(sway + .4) + 9 * hand(t, 5.2, .7)
    return dict(dx=amount * dx, dy=amount * dy, rot=amount * (.65 * math.sin(sway) + .35 * hand(t, 6.1, .8)), zoom=zoom + .010 * amount * hand(t, 8.8, .6))


@asset('HC-CAM-008', 'Nghiêng khung tăng dần', era='ALL', basis='ngôn ngữ máy: sự thật bắt đầu lệch')
def dutch(u, t, amount=7., zoom=.12, dir=1):
    """Khung chỉ hơi chệch lúc đầu rồi nghiêng rõ dần; zoom bù cho góc khung."""
    p = soft(u) ** 1.25
    return dict(rot=dir * amount * p, zoom=1 + zoom * p, dx=-dir * 26 * p * amount / 7.)


@asset('HC-CAM-009', 'Rung theo chấn động xa rồi lắng', era='ALL', basis='ngôn ngữ máy: mặt đất truyền tới, không thấy nguồn')
def tremor(u, t, amount=1., hits=(.7,), decay=2.3, zoom=1.03):
    """hits: danh sách giây có chấn động, dùng chung với HC-VFX-016. Rung nhanh tắt dần, sau đó khung chùng xuống rồi về."""
    dx = dy = rot = 0.
    rest = clamp((length(u, t) - t) / .35)
    for i, t0 in enumerate(hits):
        s = t - t0
        if s <= 0:
            continue
        env = soft(s / .16) * math.exp(-max(0., s - .16) * decay)
        dy += env * (12 * math.sin(TAU * 7.3 * s) + 5 * hand(s, 2.2 + i, 5.1))
        dx += env * (7 * math.sin(TAU * 5.4 * s + .8) + 4 * hand(s, 9.4 + i, 4.3))
        rot += env * .32 * math.sin(TAU * 4.1 * s + .3)
        dy += 9 * soft(s / .5) * math.exp(-max(0., s - .5) * 1.5)
    k = amount * soft(rest)
    return dict(dx=dx * k, dy=dy * k, rot=rot * k, zoom=zoom)


@asset('HC-CAM-010', 'Vuốt nhanh sang bên rồi dừng', era='ALL', basis='ngôn ngữ máy: giật mình ngoảnh lại')
def whip(u, t, amount=560., dir=1, at=.30, dur=.42, zoom=1.02):
    """Bắt đầu ở chỗ trống cách khung gốc `amount` px, vuốt về khung gốc trong `dur` giây, lố nhẹ rồi yên. dir=1: vuốt sang phải."""
    p = glide((t - at) / dur, .34, .50)
    s = t - at - dur * .93
    over = .030 * hump(s / .42) if 0 < s < .42 else 0.
    speed = hump((t - at) / dur)
    return dict(dx=-dir * amount * (1 - p - over), rot=-dir * 1.1 * speed, zoom=zoom + .02 * speed)


@asset('HC-CAM-011', 'Đẩy rồi khựng lại một nhịp', era='ALL', basis='ngôn ngữ máy: vừa nhận ra điều gì')
def push_halt(u, t, amount=.20, halt=.42, hold=.16):
    """Đang lại gần thì khựng (hãm gấp, dội ngược một chút), nín một nhịp, rồi mới dám lại gần tiếp thật chậm."""
    a = glide(u / halt, .55, .16)
    back = soft((u - halt + .01) / .055)
    b = glide((u - halt - hold) / (1 - halt - hold), .45)
    return dict(zoom=1 + amount * (.62 * a - .055 * back * (1 - b) + .38 * b), dy=3.5 * hump((u - halt + .01) / .13))


@asset('HC-CAM-012', 'Trôi chéo như dòng nước', era='ALL', basis='ngôn ngữ máy: để dòng nước mang đi')
def drift_water(u, t, amount=130., dir=1, zoom=1.09):
    """Không ai cầm máy: khung trôi xiên xuống, dập dềnh và xoay lững lờ."""
    p, sway = 2 * soft(u) * .55 + 2 * glide(u, .2) * .45 - 1, hump(u)
    return dict(dx=dir * amount * p, dy=amount * .42 * p + 9 * sway * math.sin(TAU * t / 3.3), rot=dir * (.85 * p + .7 * sway * math.sin(TAU * t / 4.7 + .6)), zoom=zoom + .010 * sway * math.sin(TAU * t / 3.9 + 2.))


@asset('HC-CAM-013', 'Nhích từng nấc theo nhịp gõ', era='ALL', basis='ngôn ngữ máy: tiếng gõ đục đưa người xem lại gần')
def notch(u, t, amount=.045, beat=.75, first=.45, move=.17):
    """Mỗi tiếng gõ (giây first + k×beat) khung nhích vào một nấc rồi đứng hẳn. amount là mỗi nấc."""
    end = length(u, t)
    p = side = 0.
    for k in range(40):
        t0 = first + k * beat
        if t0 > t or t0 + move * 1.9 > end:
            break
        e = soft((t - t0) / move)
        p += e + .16 * hump((t - t0 - move * .55) / (move * 1.35))      # chạm nấc, nẩy về
        side += e * (1 if k % 2 else -1)
    return dict(zoom=1 + amount * p, dx=2.6 * side, rot=.16 * side)


@asset('HC-CAM-014', 'Vòng cung nhẹ quanh nhân vật', era='ALL', basis='ngôn ngữ máy: ngắm từ nhiều phía')
def arc(u, t, amount=150., dir=1, zoom=.10):
    """Đi một cung quanh nhân vật: hông khung trượt, tới đỉnh cung thì gần nhất, chân trời nghiêng ngược chiều đi."""
    p = 2 * glide(u, .34) - 1
    near = 1 - p * p
    return dict(dx=dir * amount * p, dy=-16 * near * amount / 150., zoom=1.04 + zoom * near * soft(u * 6) * soft((1 - u) * 6), rot=-dir * 1.5 * p * amount / 150.)


@asset('HC-CAM-015', 'Phập phồng theo ánh đèn', era='ALL', basis='ngôn ngữ máy: căn phòng thở cùng ngọn đèn')
def flicker(u, t, amount=1., f=1.15):
    """Khung co giãn rất nhẹ như ngọn đèn hụt bấc rồi sáng lại; đi cùng HC-VFX-014."""
    k = hand(t, 3.3, f)
    dip = max(0., hand(t, 8.1, f * .33) - .45) / .55                # lâu lâu hụt một nhịp
    return dict(zoom=1.03 + amount * (.011 * k + .022 * dip), dy=amount * (2.6 * k + 6 * dip), dx=amount * 2.4 * hand(t, 5.5, f * .8), rot=amount * .10 * k)


@asset('HC-CAM-016', 'Ngước từ dưới lên', era='ALL', basis='ngôn ngữ máy: từ mặt đất nhìn lên')
def look_up(u, t, amount=280., zoom=.16):
    """Nằm lại ở dưới chân một thoáng rồi ngước dần, dừng ở khung gốc."""
    p = glide((u - .10) / .80, .38, .46)
    return dict(dy=amount * (1 - p), zoom=1 + zoom * (1 - p), rot=.9 * hump(p) * min(1., amount / 280.))


@asset('HC-CAM-017', 'Hạ mắt xuống bàn tay', era='ALL', basis='ngôn ngữ máy: tránh ánh mắt, nhìn đôi tay')
def look_hands(u, t, amount=250., zoom=.34, dx=0.):
    """Giữ mặt một nhịp, rồi hạ xuống và lại gần đôi tay; dx chỉnh sang bên nếu tay ở lệch."""
    p = glide((u - .20) / .62, .36, .44)
    q = soft((u - .26) / .66)
    return dict(dy=amount * p, dx=dx * p, zoom=1 + zoom * q)


@asset('HC-CAM-018', 'Đứng yên tuyệt đối, chỉ trôi rất khẽ', era='ALL', basis='ngôn ngữ máy: im lặng, để diễn xuất tự nói')
def still(u, t, amount=1.):
    """Gần như bất động: vài px trong cả cỡ máy, chỉ đủ để hình không chết."""
    return dict(zoom=1 + .012 * amount * glide(u, .4), dx=1.7 * amount * math.sin(TAU * t / 11.) * hump(u), dy=1.1 * amount * math.sin(TAU * t / 8.3 + .7) * hump(u))
