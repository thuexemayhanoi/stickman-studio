"""Lô 03 máy quay: HC-CAM-040..060.

040..045 theo ý đồ ghi sẵn trong danh sách. 046..060 đặt tên từ các dòng `Shot:` lặp lại ở nhiều phim mà kho chưa có cú máy tương ứng (danh sách phim ở matrix/extra/CAM.csv).
Cỡ máy đạo diễn đặt là khung rộng nhất; dx, dy là px màn hình của cỡ máy đó. Tham số chỉ người, chỉ vật (x, y…) đo từ tâm cỡ máy.
"""
import math

from ...core.registry import asset
from .kit_may import TAU, bat, chang, gap, giay, glide, hand, hump, rung, soft


@asset('HC-CAM-040', 'Lướt ngang dãy nhà, mỗi ô cửa một mẩu chuyện', era='WW2', bg='HC-BG-030', basis='WW2-09: cả phố kể một chuyện, mỗi nhà một câu')
def windows(u, t, amount=330., tang=(34, -58, 20), ghe=.20):
    """Ghé từng ô cửa: chồm vào nghe một câu rồi rút ra đi tiếp, ô sau cao thấp khác ô trước; ô cuối nghe lâu nhất và không rút ra nữa. tang: độ cao từng ô (px)."""
    n = len(tang)
    w = min(n - 1e-6, u * (n + .15))
    k = min(n - 1, int(w))
    v = min(1., u * (n + .15) - k)
    di = 0. if k == n - 1 else glide((v - .60) / .40, .32)
    x0, y0 = -amount + 2 * amount * k / (n - 1), tang[k]
    x1, y1 = (x0, y0) if k == n - 1 else (-amount + 2 * amount * (k + 1) / (n - 1), tang[k + 1])
    chom = soft((v - .02) / .22) * (1 if k == n - 1 else 1 - soft((v - .48) / .18))
    return dict(dx=x0 + (x1 - x0) * di, dy=y0 + (y1 - y0) * di, zoom=1.02 + ghe * chom, rot=.9 * hump(di) * (1 if k % 2 else -1))


@asset('HC-CAM-041', 'Theo người đi xuyên những lớp ga phơi, chỉ thấy bóng và chân', era='WW2', bg='HC-BG-049', lop=(.20, .46, .72), basis='WW2-10: đi giữa các lớp ga, chỉ còn chân và bóng')
def through_sheets(u, t, amount=430., lop=(.20, .46, .72), thap=640., gan=.75):
    """Đặt cỡ MS: máy hạ hẳn xuống ngang bắp chân nên khung chỉ còn vạt áo, bàn chân và bóng (cỡ khác thì chỉnh thap, gan). Gặp mỗi lớp ga ở u = lop thì cúi chui (khung hụp xuống, nghiêng né), qua rồi ngẩng lên một chút; sau lớp cuối đứng lại, vì chân đã dừng."""
    p = glide(u / .90, .14, .26)
    chui = [hump((u - q + .07) / .14) for q in lop]
    ngang = sum(c * (1 if i % 2 else -1) for i, c in enumerate(chui))
    return dict(dx=amount * (2 * p - 1), dy=thap + 62 * sum(chui) + 5 * math.sin(TAU * 1.9 * t) * (1 - soft((u - .82) / .1)), zoom=1 + gan + .09 * sum(chui), rot=2.6 * ngang)


@asset('HC-CAM-042', 'Máy cố định đầu bàn, thời gian trôi quanh cái ghế', era='WW2', bg='HC-BG-031', nam=(.24, .50, .74), khung=(1290, 660, 1.75),
       luot=((('HC-CHR-138', 1035, 1, 'HC-MOT-010'), ('HC-CHR-137', 1540, -1, 'HC-MOT-010')), (('HC-CHR-137', 1035, 1, 'HC-MOT-010'),), (('HC-CHR-139', 1540, -1, 'HC-MOT-010'),), ()), noi=('HC-VFX-101', .42, dict(ro=((-.08, .42),), lo=False, noi=0.)),
       basis='WW2-11: khung bàn ăn đứng nguyên qua nhiều năm; mọi thứ quanh cái ghế đổi, chỉ khung hình và cái ghế thì không')
def head_of_table(u, t, amount=1., nam=(.24, .50, .74), lech=((0., 0., 0., 1.), (17., -10., .38, 1.018), (-15., 11., -.42, 1.034), (6., 3., .14, 1.010))):
    """Máy đứng nguyên một chỗ suốt cỡ máy: không lia, không đẩy. Năm tháng chỉ lộ ở mối nối: sang mỗi quãng năm (u trong `nam`) khung hình tuột khỏi cửa phim, nhảy dọc hai nấc rồi mới ngồi vào chỗ; quãng mới nằm lệch hẳn quãng trước, vì chẳng ai đặt lại chân máy đúng y chỗ cũ.
    Đúng các mốc `nam`, cảnh PHẢI kèm ba việc: vệt sáng nối phim (meta `noi`: HC-VFX-101, bật .42 giây), đổi người bằng hide/show, đổi đồ trên bàn. Cái ghế thì để yên. Mẫu bốn quãng ở meta `luot`."""
    i = sum(u >= q for q in nam)
    x, y, r, z = lech[min(i, len(lech) - 1)]
    s = (u - nam[i - 1]) * giay(u, t) if i else 9.
    tuot = -96. if s < .125 else 38. if s < .21 else -12. if s < .26 else 0.      # hai khung phim trượt lên, hai khung bật xuống, một khung lắng
    return dict(dx=amount * x, dy=amount * (y + tuot), rot=amount * r, zoom=1 + amount * (z - 1 + (.05 if s < .21 else 0.)))


@asset('HC-CAM-043', 'Đảo khung hình lộn ngược theo tờ báo', era='WW2', bg='HC-BG-032', basis='WW2-12: người mù chữ cầm báo ngược; máy nghiêng đầu đọc thử, rồi lộn hẳn cho vừa tờ báo')
def upside_down(u, t, amount=180., lat=.46, ve=False):
    """Nghiêng đầu thử một chút, ngượng, trả về; rồi quyết: lộn nguyên khung cho chữ xuôi lại, quá đà vài độ, yên. ve=True thì cuối cỡ máy lộn trở về.
    Lúc khung nằm ngang máy ép vào tới 1.5 lần cho góc khung không hở; dùng từ cỡ MS trở vào (hoặc AT có zoom >= 1.4)."""
    thu = 17 * (glide((u - .08) / .12, .3, .5) - glide((u - .27) / .12, .5, .3))
    p, q = glide((u - lat) / .26, .34, .44), glide((u - .84) / .15, .40) if ve else 0.
    r = thu + amount * (p - q) + 6.5 * rung((u - lat - .235) * giay(u, t), 1.0, 2.6) * (1 if u > lat + .235 else 0)
    return dict(rot=r, zoom=1.04 + .48 * max(hump(p), hump(q)) + .06 * p)


@asset('HC-CAM-044', 'Máy quay tròn quanh phòng trực, mỗi lần một điểm nhìn', era='WW3', bg='HC-BG-020', basis='WW3-03: năm người, năm lần kể; cú máy là một vòng tròn, chỉ khác chỗ dừng')
def night_room(u, t, amount=250., diem=0, so=5, nghieng=1.7):
    """Bay một vòng bầu dục quanh phòng rồi dừng ở điểm nhìn thứ `diem` (0..so-1). Lần kể sau dùng diem + 1: vòng ấy dài hơn một khúc và đáp xuống chỗ của người kế tiếp."""
    a0 = -.62 * math.pi
    a = a0 + (TAU + TAU * diem / so) * glide(u / .92, .22, .38)
    den = soft((u - .80) / .18)
    return dict(dx=amount * math.cos(a), dy=.46 * amount * math.sin(a), zoom=1.05 + .13 * den, rot=nghieng * math.sin(a + .5) * (1 - den))


@asset('HC-CAM-045', 'Nhìn qua cửa kính chạy ngang, phản chiếu mặt trẻ em', era='WW3', bg='HC-BG-023', basis='WW3-04: tàu chạy vòng, mặt trẻ con in trên kính; nhịp mối ray đều như ru')
def train_glass(u, t, amount=1., ray=1.15, sat=.17):
    """Khung đi theo toa: hai cái nấc của mối ray ("tạch tạch") rồi êm, thân toa đong đưa chậm; trong lúc đó mắt thôi nhìn cảnh ngoài mà lần tới gần khuôn mặt in trên kính."""
    k = t % ray
    nac = 8 * hump(k / .11) + 6 * hump((k - .17) / .11)
    p = glide((u - .22) / .70, .44)
    return dict(dx=amount * (9 * math.sin(TAU * t / 2.9) - 66 * p), dy=amount * (nac - 36 * p), zoom=1.03 + sat * p, rot=amount * (.75 * math.sin(TAU * t / 2.9 + .9) + .22 * hump(k / .11)))


@asset('HC-CAM-046', 'Lia sang chỗ trống rồi ở lại', era='ALL', bg='HC-BG-031', basis='CQ-02, CQ-06, MED-02, MED-07, MED-08, WW2-05, WW2-06, WW2-08, WW2-09, WW2-10, WW2-11, WW3-02: người ta nhìn chỗ trống lâu hơn nhìn người')
def empty_place(u, t, amount=1., x=230., y=54.):
    """Đứng với người còn lại cho hết câu; rồi như theo ánh mắt họ, lia sang chỗ trống ở (x, y). Không ai ở đó. Máy không quay về, chỉ khẽ nhích lại gần thêm."""
    p = glide((u - .30) / .34, .40, .50)
    q = soft((u - .70) / .30)
    return dict(dx=amount * (-x * .74 + (x * 1.74) * p), dy=amount * y * p, zoom=1.03 + .15 * q)


@asset('HC-CAM-047', 'Nhảy từng gương mặt trong vòng người', era='ALL', bg='HC-BG-039', basis='24 phim có vòng người hoặc chuỗi gương mặt: một câu nói rơi xuống, mỗi mặt đỡ một kiểu')
def face_ring(u, t, amount=1., mat=((-255, 26), (-120, -62), (118, -66), (262, 18), (6, 74)), sat=.40):
    """Đi quanh vòng người theo thứ tự ngồi: mỗi mặt một cú liếc gọn rồi đứng; nhịp đứng ngắn dần vì ai cũng nhìn sang người kế; mặt cuối (người im lặng) được nhìn lâu và gần nhất.
    mat: chỗ từng gương mặt so với tâm cỡ máy."""
    n = len(mat)
    w = [.84 ** i for i in range(n - 1)] + [1.55]
    tong, moc, s = sum(w), [], 0.
    for q in w:
        moc.append(s / tong)
        s += q
    x, y = mat[0]
    nhac = 0.
    for i in range(1, n):
        p = gap((u - moc[i] + .02) / .085)
        x, y = x + (mat[i][0] - x) * p, y + (mat[i][1] - y) * p
        nhac += hump(p) * .10
    z = 1 + sat - nhac + .22 * soft((u - moc[-1] - .08) / (.94 - moc[-1]))
    return dict(dx=amount * x * z, dy=amount * y * z, zoom=z)


@asset('HC-CAM-048', 'Dò theo dòng chữ, vấp ở một chữ', era='ALL', bg='HC-BG-032', basis='CQ-02, CQ-06, MED-04, MED-07, MED-08, WW1-01, WW1-08, WW2-01, WW2-12, WW3-05: đọc bằng ngón tay, mắt đi sau ngón tay')
def read_lines(u, t, amount=210., dong=3, cao=58., tu=4, vap=.62):
    """Mắt đọc: mỗi dòng nhảy `tu` cụm chữ, hết dòng lướt về đầu dòng dưới. Dòng cuối đi tới `vap` chiều ngang thì vấp: quay lại nửa chữ, đọc lại, và đứng ở đó."""
    m = [(0., dict(dx=-amount, dy=-cao * (dong - 1) / 2, zoom=1.34))]
    buoc = .80 / (dong * (tu + 1.4) - (1 - vap) * tu)
    s = .05
    for d in range(dong):
        cuoi = d == dong - 1
        for k in range(1, tu + 1):
            x = -amount + 2 * amount * k / tu
            if cuoi and x > -amount + 2 * amount * vap:
                break
            m += [(s + buoc * .52, dict(dx=x), gap), (s + buoc, {})]
            s += buoc
        if not cuoi:
            m += [(s + buoc * 1.2, dict(dx=-amount, dy=-cao * (dong - 1) / 2 + cao * (d + 1)))]
            s += buoc * 1.4
            m += [(s, {})]
    x = m[-1][1].get('dx', m[-2][1].get('dx', 0.))
    m += [(s + .05, dict(dx=x - amount * .20)), (s + .08, {}), (min(.97, s + .16), dict(dx=x, zoom=1.52))]
    return chang(u, *m)


@asset('HC-CAM-049', 'Rình qua khe: ló ra, thụt lại', era='ALL', bg='HC-BG-043', basis='16 phim có cảnh nhìn qua khe cửa, khe vách, khe rèm: người nhìn trộm có thân thể và biết sợ')
def peek(u, t, amount=1., nap=-185., lo=.24, thut=.44, lai=.62):
    """Bắt đầu nấp sau mép (khung lệch `nap`); ló ra thật chậm; có tiếng động thì thụt phắt vào, nín thở; rồi ló lại, lần này thấp hơn, đầu nghiêng, và nhìn thẳng vào điều không định thấy."""
    a = glide((u - .06) / (lo - .06), .52, .30)
    b = gap((u - thut) / .055)
    c = glide((u - lai) / .26, .50, .36)
    p = a * (1 - b) + c
    nin = .5 * hand(t, 6.4, 2.2) * soft((u - thut) / .06) * (1 - soft((u - lai) / .05))
    return dict(dx=amount * (nap * (1 - p) - 26 * b * (1 - c) + nin), dy=amount * (12 * hump(b) + 62 * c + nin), zoom=1.08 + .15 * soft((u - lai - .16) / .22), rot=amount * (2.4 * a * (1 - b) - 5.2 * c))


@asset('HC-CAM-050', 'Nhìn thẳng từ trên xuống, xoay chậm quanh vòng tròn', era='ALL', bg='HC-BG-032', basis='20 phim có khung TOP: mâm cơm, bản đồ, vòng người nhìn từ trên')
def top_turn(u, t, amount=34., nhac=.24):
    """Cho khung nhìn thẳng xuống (vẽ mặt bàn, sàn, bản đồ). Cả vòng tròn xoay rất chậm và ĐỀU dưới mắt như cái mâm quay; máy nhấc lên từng chút nên vòng nhỏ dần. Không lấy đà: cắt vào là đã đang xoay.
    Biên xoay chia đều hai bên khung gốc. Đặt AT có zoom từ 1.15 trở lên để góc khung không lộ mép."""
    return dict(rot=amount * (u - .5), zoom=1.06 + nhac * (1 - soft(u)), dx=7 * math.cos(TAU * u), dy=7 * math.sin(TAU * u))


@asset('HC-CAM-051', 'Theo sợi dây: võng xuống rồi căng lên', era='ALL', bg='HC-BG-049', basis='WW1-06, WW2-03, WW2-08, WW2-10, WW3-02, WW3-05: sợi dây nối hai người, máy đi trên dây')
def along_rope(u, t, amount=300., vong=150., cang=.80):
    """Đi từ nút buộc này xuống chỗ võng nhất, rồi lên nút buộc kia; khung nghiêng theo đúng độ dốc của dây. Tới nơi thì có người kéo: dây bật căng ở u = cang, khung nẩy lên rung mấy nhịp."""
    p = glide(u / (cang - .04), .26, .34)
    q = 2 * p - 1
    s = (u - cang) * giay(u, t)
    keo = soft(s / .12) if s > 0 else 0.
    return dict(dx=amount * q, dy=vong * (1 - q * q) - 70 - 58 * keo + 20 * rung(s, 3.1, 3.6), rot=-4.6 * q * soft(u * 9) * (1 - soft((p - .90) / .1)), zoom=1.12)


@asset('HC-CAM-052', 'Đi bên cạnh người, trễ một nhịp rồi bắt kịp', era='ALL', bg='HC-BG-045', basis='CQ-02, WW1-05, WW2-04, WW2-08, WW2-10: đi cùng ai đó không phải lúc nào cũng kịp')
def fall_in_step(u, t, amount=165., dir=1, buoc=1.75):
    """Dùng cùng `follow=True`. Người bước trước, khung bị bỏ lại nửa bước; rảo chân theo, vượt lên một chút để thấy mặt họ, rồi đi đều bên cạnh. Khung nhún theo bước chân, lúc rảo thì nhún mau hơn."""
    tre = -amount * soft(u / .16)
    kip = glide((u - .26) / .34, .40, .34)
    lui = soft((u - .64) / .24)
    ph = TAU * buoc * (t + .35 * kip)
    song = soft(t / .5)
    return dict(dx=dir * (tre + amount * 1.52 * kip - amount * .30 * lui), dy=song * 5.5 * math.cos(ph), rot=song * .38 * math.sin(ph / 2), zoom=1.05 - .03 * hump(kip))


@asset('HC-CAM-053', 'Theo một đoạn rồi đứng lại nhìn họ đi khuất', era='ALL', bg='HC-BG-045', basis='MED-01, MED-04, MED-05, WW1-01, WW1-03, WW1-04, WW2-01, WW2-02: tiễn')
def see_off(u, t, amount=260., dir=1, dung=.46):
    """Đi cùng họ một đoạn; chân chậm dần; đứng lại. Bước thêm nửa bước nữa rồi thôi. Từ đó chỉ rướn lên và lùi ra cho đường dài thêm, tới khi họ nhỏ như dấu chấm."""
    a = glide(u / dung, .16, .62)
    b = hump((u - dung - .05) / .16)
    p = glide((u - dung - .16) / (.97 - dung - .16), .42, .50)
    return dict(dx=dir * amount * (a - 1) + dir * 30 * soft((u - dung - .05) / .10), dy=5 * b - 88 * p, zoom=1 + .26 * (1 - p), rot=dir * .5 * b)


@asset('HC-CAM-054', 'Ngồi trên xe: xóc ổ gà, lắc theo trục', era='ALL', bg='HC-BG-045', basis='CQ-02, MED-04, WW2-05, WW3-04: xe bò, xe kéo, xe sách, toa tàu đang chạy')
def cart_ride(u, t, amount=1., o_ga=(.9, 2.35, 2.75, 4.6, 6.3, 6.75, 8.8), truc=.92):
    """Bánh lệch tâm nên cả khung nghiêng qua lại đều đều; mỗi ổ gà (giây) thì hẫng xuống, xốc lên, lắc ngang rồi tắt. Đường không bao giờ xóc đều, đừng đặt ổ gà cách đều nhau."""
    dx, dy, rot = 5 * math.sin(TAU * truc * t * .5), 6 * math.sin(TAU * truc * t), 1.15 * math.sin(TAU * truc * t * .5 + .6)
    for i, q in enumerate(o_ga):
        s, ben = t - q, 1 if i % 2 else -1
        dy += 40 * rung(s, 1.9, 3.3) - 14 * rung(s - .08, 4.1, 5.)
        rot += ben * 2.7 * rung(s - .03, 1.45, 2.7)
        dx += ben * 15 * rung(s - .05, 1.45, 2.9)
    v = soft(t / .25)
    return dict(dx=amount * dx * v, dy=amount * dy * v, rot=amount * rot * v, zoom=1.10)


@asset('HC-CAM-055', 'Qua lại giữa hai người đang cãi', era='ALL', bg='HC-BG-013', basis='CQ-02, CQ-05, CQ-06, CQ-07, MED-04, MED-07, WW1-02, WW1-07, WW2-01, WW2-05, WW2-10, WW3-01: hài đối đáp')
def quarrel(u, t, amount=235., nhip=(.17, .33, .46, .56, .64, .71), sat=.24):
    """Quay sang A, quay sang B, mỗi lượt một ngắn hơn, tới lúc không kịp tới nơi đã phải quay lại; rồi máy bỏ cuộc: lùi ra giữa, để cả hai cùng nói một lúc.
    nhip: u của mỗi lần đổi người. Bắt đầu ở người bên trái."""
    x = -amount
    for i, q in enumerate(nhip):
        dich = (1 if i % 2 == 0 else -1) * amount * (1 if i < 3 else (.80, .56, .34)[min(i - 3, 2)])
        x += (dich - x) * gap((u - q) / (.085 if i < 3 else .062))
    p = glide((u - nhip[-1] - .06) / .15, .30, .56)
    z = 1 + sat * (1 - p)
    return dict(dx=x * (1 - p) * z, zoom=z)


@asset('HC-CAM-056', 'Lướt qua rồi giật mình quay lại', era='ALL', bg='HC-BG-011', basis='CQ-02, CQ-05, CQ-06, MED-02, MED-03, MED-04, WW1-06, WW2-07, WW3-05: hài nhận ra chậm nửa nhịp')
def double_take(u, t, amount=330., dir=1, cho=.13):
    """Lướt ngang thong dong, đi QUA điều lạ ở giữa khung mà không để ý, đi thêm một đoạn, đứng. Một nhịp trống. Rồi quay phắt lại, lố qua bên kia một chút, và chúi vào nhìn cho rõ."""
    a = glide(u / .46, .20, .34)
    ve = gap((u - .46 - cho) / .095)
    s = (u - .46 - cho - .085) * giay(u, t)
    chui = glide((u - .76) / .20, .36, .50)
    return dict(dx=dir * (-amount + 1.62 * amount * a - .62 * amount * ve) - dir * 24 * rung(s, 1.7, 4.2), zoom=1.04 + .26 * chui, dy=16 * chui, rot=-dir * 1.9 * hump(ve))


@asset('HC-CAM-057', 'Theo vật rơi, nẩy rồi nằm yên', era='ALL', bg='HC-BG-011', basis='CQ-01, CQ-06, CQ-07, MED-01, MED-02, MED-04, WW2-01, WW3-04: nhúm gạo, đồng tiền, viên sỏi, gói cơm rơi')
def falling(u, t, amount=330., roi=.75, nang=.52, sat=.30):
    """Đứng ở bàn tay phía trên; giây `roi` vật tuột: khung hụt theo, trễ một chút, rơi nhanh dần; chạm đất thì nẩy hai cái nhỏ dần; rồi cúi sát vật đang nằm yên. nang: giây rơi (vật nặng thì ngắn). Cỡ máy nên dài từ 3.5 giây."""
    s = t - roi - .07
    p = min(1., max(0., s / nang)) ** 2
    d = s - nang
    nay = 0.
    if d > 0:
        for h, q0, dq in ((62., 0., .34), (22., .34, .22)):
            v = (d - q0) / dq
            nay += h * 4 * v * (1 - v) if 0 < v < 1 else 0.
    cui = soft((d - .72) / 1.1) if d > 0 else 0.
    return dict(dy=-amount + (amount + 96) * p - nay + 26 * cui, zoom=1.04 + sat * cui, rot=1.4 * rung(d, 2.6, 4.) if d > 0 else 0.)


@asset('HC-CAM-058', 'Nháy ký ức: giật vào rồi trả về', era='ALL', bg='HC-BG-032', nhay=(.9, 1.9, 3.0), basis='CQ-02, MED-04, MED-07, WW1-03, WW2-06, WW2-07, WW2-09, WW2-12, WW3-02: ký ức chớp lên không xin phép')
def memory_flash(u, t, amount=.60, nhay=(.9, 1.9, 3.0), giu=(.10, .16, .30)):
    """Hiện tại đứng yên. Ký ức giật khung vào trong ba, bốn hình, giữ đúng một thoáng, rồi nhả ra chậm như thở. Lần sau sâu hơn, giữ lâu hơn lần trước. Đặt hình ký ức đúng trong khoảng giữ: [nhay, nhay + .13 + giu]. Cỡ máy phải dài hơn lần nháy cuối ít nhất 1.1 giây."""
    k = 0.
    ben = 0.
    for i, (q, g) in enumerate(zip(nhay, giu)):
        muc = (.55, .78, 1.)[min(i, 2)]
        e = gap((t - q) / .13) * (1 - soft((t - q - .13 - g) / .62)) * muc
        k += e
        ben += e * (1 if i % 2 else -1)
    return dict(zoom=1.02 + amount * k, rot=5.2 * ben, dx=-64 * ben, dy=-34 * k)


@asset('HC-CAM-059', 'Lần từ bóng trên vách về người đổ bóng', era='ALL', bg='HC-BG-017', basis='CQ-01, CQ-02, CQ-06, CQ-07, MED-03, WW1-01, WW1-02, WW2-04, WW2-05, WW2-08, WW3-01: bóng to mà người bé')
def shadow_to_owner(u, t, amount=1., bong=(-250, -210), chan=(-40, 150)):
    """Tưởng là khổng lồ: khung ở với cái bóng trên vách, chập chờn theo lửa; đi dọc theo bóng xuống tới chân, thấy bóng dính vào một đôi chân bé tí; rồi mới ngước lên mặt người.
    bong, chan: chỗ đỉnh bóng và chỗ bàn chân so với tâm cỡ máy (mặt người)."""
    c = chang(u, (.24, dict(dx=bong[0], dy=bong[1], zoom=1.)), (.58, dict(dx=chan[0], dy=chan[1], zoom=1.16)), (.68, {}), (.93, dict(dx=0, dy=0, zoom=1.24)))
    lua = 1 - soft((u - .24) / .2)
    return dict(dx=amount * (c['dx'] + 7 * lua * hand(t, 3.7, 1.1)), dy=amount * (c['dy'] + 5 * lua * hand(t, 8.3, 1.3)), zoom=c['zoom'] + .012 * lua * hand(t, 5.9, 1.2))


@asset('HC-CAM-060', 'Lách qua vai người đứng chắn để thấy', era='ALL', bg='HC-BG-012', basis='18 phim có khung OTS: người thấp hơn, đến muộn hơn, phải lách mới thấy chuyện')
def over_shoulder(u, t, amount=1., vai=1):
    """Đứng sau lưng người khác. Ngó bên này: bị chắn. Ngó bên kia: vẫn chắn. Nhón chân lên thì thấy, lảo đảo giữ thăng bằng trên đầu ngón chân, rồi rướn thêm một chút. vai=1: người chắn ở nửa trái."""
    c = chang(u, (.06, dict(dx=0, dy=44, zoom=1.03, rot=0)), (.20, dict(dx=-104, dy=52, rot=-2.8)), (.28, {}), (.44, dict(dx=120, dy=50, rot=3.0)), (.51, {}), (.66, dict(dx=92, dy=-86, rot=.4)), (.74, {}), (.95, dict(dx=142, dy=-104, zoom=1.20)))
    nhon = soft((u - .60) / .08) * (1 - soft((u - .90) / .1))
    return dict(dx=vai * amount * c['dx'] + 5 * nhon * hand(t, 1.9, 1.5), dy=amount * c['dy'] + 6 * nhon * hand(t, 7.1, 1.7), zoom=c['zoom'], rot=vai * c['rot'] + .5 * nhon * hand(t, 4.4, 1.4))
