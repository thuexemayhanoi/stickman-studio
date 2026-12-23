"""Lô 02 máy quay: HC-CAM-019..039, mỗi mã gắn với một ý đồ có trong kịch bản.

Cách đặt cảnh: đặt cỡ máy theo khung RỘNG NHẤT hoặc theo chỗ máy ĐỨNG LẠI như từng mã ghi; dx, dy là px màn hình của cỡ máy đó.
Mã có tham số giây (at, cham, nhip…) đo từ đầu cỡ máy, dùng chung mốc với cử chỉ, âm thanh, hiệu ứng.
"""
import math

from ...core.registry import asset
from .kit_may import TAU, bat, chang, gap, giay, glide, hand, hump, rung, soft


@asset('HC-CAM-019', 'Trượt dọc giàn chuông theo vòng thước thợ', era='CQ', bg='HC-BG-033', basis='CQ-02: giàn chuông xếp hình thước thợ, máy đi hết cạnh dài thì quặt theo góc')
def bell_corner(u, t, amount=1., goc=.60, chuong=7):
    """Đi dọc cạnh dài, qua mỗi quả chuông khung võng xuống một chút; tới góc thì hãm, xoay người, rồi tiến dọc cạnh ngắn về phía người xem."""
    a, b = glide(u / goc, .22, .36), glide((u - goc + .06) / (1.06 - goc), .40)
    vong = math.sin(math.pi * chuong * a) ** 2 * (1 - b) * soft(u * 8)
    return dict(dx=amount * (-330 + 390 * a + 60 * b), dy=amount * (9 * vong - 62 * b), zoom=1.02 + .30 * b, rot=2.6 * hump((u - goc + .16) / .34))


@asset('HC-CAM-020', 'Cú lia thời gian dọc lòng kênh, mùa đổi theo bước', era='CQ', bg='HC-BG-038', mua=(.25, .50, .75), basis='CQ-04: một bước chân là một mùa, lòng kênh dài ra theo năm tháng')
def season_walk(u, t, amount=430., mua=4, zoom=.22):
    """Mỗi mùa một sải: lao đi, đặt chân (khung nhún), đứng ngẫm. Đổi mùa đúng lúc khung nhún, ở u = k/mua. Mỗi mùa khung lại rộng hơn vì kênh đã dài hơn."""
    i = min(mua - 1, int(u * mua))
    v = u * mua - i
    p = (i + glide(v / .62, .30, .42)) / mua
    nhun = hump((v - .50) / .34)
    return dict(dx=amount * (2 * p - 1), dy=15 * nhun, zoom=1 + zoom * (1 - p), rot=.8 * (1 if i % 2 else -1) * hump(v / .62))


@asset('HC-CAM-021', 'Đẩy máy từ mành thẻ khổng lồ vào một chữ', era='CQ', bg='HC-BG-040', basis='CQ-05: mắt lạc giữa rừng chữ rồi bị một chữ giữ lại')
def into_word(u, t, amount=1.9, x=0., y=-60.):
    """Mắt quét mành thẻ thành hình chữ chi, càng lúc càng rối, rồi thấy MỘT chữ: khựng, lao vào. (x, y) là chỗ chữ ấy tính từ tâm cỡ máy."""
    c = chang(u, (0., dict(dx=-300, dy=-150)), (.13, dict(dx=250, dy=-120)), (.24, dict(dx=-190, dy=-30), gap), (.34, dict(dx=170, dy=40), gap), (.42, dict(dx=x + 46, dy=y + 22), gap), (.54, dict(dx=x + 40, dy=y + 18)), (.60, dict(dx=x, dy=y)))
    p = glide((u - .54) / .42, .30, .52)
    c['zoom'] = 1.02 * (1 + amount) ** p
    c['dx'], c['dy'] = c['dx'] * c['zoom'], c['dy'] * c['zoom']
    return c


@asset('HC-CAM-022', 'Cú máy lùi thời gian, vật trên mâm trở lại chỗ cũ', era='MED', bg='HC-BG-031', basis='MED-02: mâm cơm trở lại nguyên vẹn; máy đi giật lùi đúng con đường nó đã tới')
def rewind_tray(u, t, amount=1., nhip=.42):
    """Bắt đầu sát chỗ vỡ, giật lùi từng khấc như tua phim: khấc nào cũng lùi hai, tiến lại một chút. Khấc thưa dần rồi dừng ở mâm nguyên vẹn (khung gốc)."""
    p = glide(u / .92, .14, .60)
    k = (p * 9) % 1.
    p2 = min(1., p + .030 * math.sin(TAU * k) * (1 - p) ** .5 * soft(u * 9))
    q = 1 - p2
    return dict(dx=amount * 210 * q, dy=amount * (150 * q ** 1.6 + 40 * math.sin(math.pi * q)), zoom=1 + amount * .62 * q ** 1.25, rot=-3.4 * amount * q * math.cos(1.5 * math.pi * q))


@asset('HC-CAM-023', 'Ba cú máy y hệt cho ba lần kể', era='MED', bg='HC-BG-060', basis='MED-06: ba lần kể cùng một đêm, chỉ lần cuối trục máy lệch đi')
def told_thrice(u, t, amount=1., lan=1, lech=3.2):
    """Tính bằng GIÂY chứ không theo độ dài cỡ máy, nên ba cỡ máy dài ngắn khác nhau vẫn có cú máy trùng khít: 0.5 đứng ngoài cửa, tới 2.0 đi ngang qua khung cửa,
    2.3 tới 3.6 cúi xuống đôi tay (cỡ máy phải dài từ 4 giây). lan=3: cùng đường ấy nhưng trục nghiêng `lech` độ và không cúi hết, vì người kể đã biết mình nói dối chỗ nào."""
    c = chang(t, (.5, dict(dx=-240, dy=-26, zoom=1.)), (2.0, dict(dx=36, dy=-26, zoom=1.03)), (2.3, {}), (3.6, dict(dx=0, dy=96 if lan < 3 else 52, zoom=1.24)))
    return dict(dx=amount * c['dx'], dy=amount * c['dy'], zoom=1 + amount * (c['zoom'] - 1), rot=lech if lan >= 3 else 0.)


@asset('HC-CAM-024', 'Cận bàn tay viết, tiêu cự chuyển sang mặt người đọc cho viết', era='WW1', bg='HC-BG-001', basis='WW1-01: chữ của người này, đời của người kia')
def pen_to_face(u, t, amount=1., tay=(-250, 330), mat=(165, -34), doi=.50, dong=2):
    """Bám ngòi bút chạy chữ, hết dòng thì nhảy về; tới `doi` câu nói làm bút ngừng, khung bỏ tay đi tìm mặt người nói, hụt quá một chút như ống kính lấy lại nét."""
    v = min(.999, u / doi) * dong
    chu = (v % 1.) / .86
    x = -34 + 68 * min(1., chu) if chu < 1 else 34 - 68 * soft((v % 1. - .86) / .14)
    p = gap((u - doi) / .26)
    net = rung((u - doi - .20) * giay(u, t), 1.1, 3.2) if u > doi + .20 else 0.
    return dict(dx=amount * (tay[0] * (1 - p) + mat[0] * p + x * (1 - p)), dy=amount * (tay[1] * (1 - p) + mat[1] * p + 5 * (v // 1) * (1 - p)), zoom=1 + amount * (.85 - .55 * p + .040 * net))


@asset('HC-CAM-025', 'Khung chính diện cố định, từng người bước vào đứng cạnh thước', era='WW1', bg='HC-BG-008', cham=.45, basis='WW1-02: khung cố định trước cây thước; người thay, con số thay, khung không nhúc nhích')
def measure_row(u, t, amount=1., nguoi=3, cham=.45):
    """Chân máy chôn một chỗ: không lia, không đẩy, không trôi. Người bước vào, đứng cạnh thước, bước ra; mỗi lượt chỉ có đúng một cái cộp khi cọc gạt hạ xuống đỉnh đầu, chân máy đứng chung sàn ván nên khung nảy vài px rồi lặng hẳn.
    nguoi: số lượt trong cỡ máy, chia đều; cham: lúc cọc gạt chạm đầu trong mỗi lượt (0..1). Lượt cuối gạt mạnh hơn vì người ấy nhón gót."""
    i = min(nguoi - 1, int(u * nguoi))
    s = (u * nguoi - i - cham) * giay(u, t) / nguoi
    manh = 1.7 if i == nguoi - 1 else 1.
    return dict(dy=amount * 7 * manh * rung(s, 3.2, 5.5), rot=.10 * manh * amount * rung(s, 2.3, 6.) * (1 if i % 2 else -1))


@asset('HC-CAM-026', 'Máy leo song song với đoàn người, chênh cao thấy rõ', era='WW1', bg='HC-BG-054', basis='WW1-03: phụ nữ gùi hàng leo dốc tuyết; máy cũng phải leo')
def climb_along(u, t, amount=1., doc=-5.5, buoc=5):
    """Khung nghiêng theo dốc, lên từng bước nặng: nhấc, đặt, tụt lại một chút. Hai bước cuối ngắn và lâu hơn vì hụt hơi."""
    q = 1 - (1 - glide(u, .16, .30)) ** 1.25
    s = q * buoc
    p = (math.floor(s) + soft((s % 1.) / .62)) / buoc if q < 1 else 1.
    tut = 13 * hump(((s % 1.) - .55) / .45) * (0 if q >= 1 else 1)
    return dict(dx=amount * (-215 + 430 * p), dy=amount * (205 - 410 * p + tut), rot=doc + .7 * math.sin(math.pi * s) * (1 - soft((u - .9) / .1)), zoom=1.16)


@asset('HC-CAM-027', 'Xoay quanh chiếc bình, mỗi mặt mở sang một năm', era='WW1', bg='HC-BG-031', mat_moi=(.25, .50, .75), vong=True, vat=('HC-PRP-074', 1240, 774, dict(xoay='cam'), 2.5), basis='WW1-04: đi trọn một vòng quanh vỏ đạn làm bình hoa, mỗi mặt khắc một năm')
def around_vase(u, t, amount=170., mat=4, sau=.10):
    """Đi TRỌN một vòng quanh vật: vật đứng yên giữa khung và quay từng mặt về phía người xem, còn căn phòng phía sau trượt ngang; mỗi mặt dừng một nhịp để đọc, giữa hai mặt máy ép vào sát thành vật rồi nhả ra.
    Vật phải nhận góc của máy: s.prop('HC-PRP-074', x, y=…, xoay='cam'). Mặt thứ k nằm ngay ngắn ở u = k/mat, đổi năm (ánh sáng, đồ vật quanh bình) đúng lúc khung ép sát nhất, u = (k + .5)/mat. Đặt cỡ MCU trở vào để mép kệ chỉ còn là một đường ngang."""
    w = min(u, 1.) * mat
    k = min(mat - 1, math.floor(w))
    p = glide((w - k - .20) / .60, .40)
    ep = hump(p)
    return dict(truot=amount * (2 * (k + p) / mat - 1), xoay=k + p, zoom=1.02 + sau * ep, rot=.9 * ep * (1 if k % 2 else -1), dy=-8 * ep)


@asset('HC-CAM-028', 'Máy lia dọc hàng người, đi về vẫn cùng một đường', era='WW1', bg='HC-BG-030', basis='WW1-05: đi hết hàng mới biết hết phần, rồi lại đi về qua đúng những người ấy')
def queue_and_back(u, t, amount=290., toi=.40, dung=.13):
    """Lượt đi nhanh, đều, đầy hy vọng; tới cuối hàng đứng lặng; lượt về cùng đường ấy nhưng chậm hơn và khung thấp xuống vì phải nhìn mặt từng người."""
    a, b = glide(u / toi, .24), glide((u - toi - dung) / (1 - toi - dung), .30)
    return dict(dx=amount * (2 * a * (1 - b) - 1), dy=26 * soft((u - toi) / dung) + 3 * hand(t, 2.2, .6) * hump(u), zoom=1.04 + .07 * b)


@asset('HC-CAM-029', 'Máy sát mặt nước, đường chân trời lắc nhẹ', era='WW1', bg='HC-BG-052', basis='WW1-06: ngồi trong thuyền nhỏ, mắt ngang mép nước')
def waterline(u, t, amount=1., song=3.7, liem=2.6):
    """Khung thấp sát nước, chân trời nghiêng qua lại theo từng con sóng; cứ vài nhịp một ngọn sóng liếm lên, khung bị nhấc rồi hụt xuống. liem: giây sóng đầu tiên."""
    w = TAU * t / song
    s = (t - liem) % (song * 1.5) if t >= liem else -1.
    nhac = 34 * hump(s / 1.1) - 20 * hump((s - .9) / 1.1) if s >= 0 else 0.
    return dict(dy=amount * (72 + 13 * math.sin(w) - nhac), dx=amount * 11 * math.sin(w * .5 + .7), rot=amount * (2.6 * math.sin(w + 1.1) + .8 * math.sin(w * .62)), zoom=1.09)


@asset('HC-CAM-030', 'Cận bàn tay hai người trên cùng một thanh gỗ', era='WW1', bg='HC-BG-001', basis='WW1-07: thợ mộc già và người tù cùng giữ một thanh gỗ; máy đi dọc thớ gỗ từ tay này sang tay kia')
def along_wood(u, t, amount=1., nua=270., ha=320., zoom=.90):
    """Bắt đầu ở tay người thứ nhất, trượt dọc thớ gỗ, vấp nhẹ ở cái mắt gỗ giữa đường, tới tay người thứ hai; lùi về giữa để thấy cả bốn bàn tay cùng một nhịp thở."""
    c = chang(u, (.10, dict(dx=-nua, dy=ha, zoom=1 + zoom)), (.30, dict(dx=-24)), (.37, {}), (.58, dict(dx=nua)), (.70, {}), (.96, dict(dx=0, dy=ha * .60, zoom=1 + zoom * .50)))
    tho = math.sin(TAU * t / 3.2)
    vap = hump((u - .29) / .08)
    return dict(dx=amount * c['dx'], dy=amount * (c['dy'] + 4 * tho + 7 * vap), zoom=c['zoom'], rot=.9 * vap)


@asset('HC-CAM-031', 'Đẩy từ rãnh đĩa vào không gian câu chuyện', era='WW1', bg='HC-BG-032', basis='WW1-08: kim đi theo rãnh xoáy, người xem cũng bị cuốn theo rãnh mà vào chuyện')
def groove(u, t, amount=1.5, vong=2.6, ban=150.):
    """Xoáy theo rãnh đĩa: vòng ngoài rộng và chậm, vòng trong hẹp và gần dần, khung lảo theo vòng rồi rơi vào tâm và yên."""
    p = glide(u / .94, .30, .34)
    r, a = ban * (1 - p) ** .8, TAU * vong * p - .5 * math.pi
    z = (1 + amount) ** (p ** 1.4)
    return dict(dx=r * math.cos(a) * soft(u * 6 + .4) * z ** .5, dy=r * .72 * math.sin(a) * z ** .5, zoom=z, rot=6.5 * math.sin(a) * (1 - p))


@asset('HC-CAM-032', 'Toàn cảnh rất rộng, đoàn người nhỏ xíu đi ngang khung', era='WW2', bg='HC-BG-037', basis='WW2-01: đất rộng đến mức máy không buồn theo; mãi sau mới khẽ ngoái nhìn')
def tiny_crossing(u, t, amount=150., tre=.52):
    """Dùng với WS hoặc EWS. Máy đứng lặng hơn nửa cỡ máy, để người đi gần hết khung; rồi như chợt nghĩ tới họ, khẽ ngoái theo, vẫn không kịp và thôi không theo nữa.
    Đoàn người đi về phía dx dương. Khi đứng lặng khung vẫn sống bằng một hơi gió rất dài."""
    p = glide((u - tre) / (.94 - tre), .52, .42)
    gio = math.sin(TAU * t / 6.5)
    return dict(dx=amount * p + 3.5 * gio, dy=-22 * p + 2.2 * math.sin(TAU * t / 5.1 + .8), zoom=1.03)


@asset('HC-CAM-033', 'Toàn cảnh đối xứng hài, cả đội xếp hàng đứng nghiêm trong bùn', era='WW2', bg='HC-BG-005', nac=(.70, 1.60), basis='WW2-02: khung cân đúng giữa, giật lùi từng nấc lộ thêm người, và chính cái máy cũng đang lún')
def solemn_mud(u, t, amount=.62, nac=(.70, 1.60), lun=74., nhac=.80):
    """Mở sát người đứng giữa; hai lần giật lùi thẳng tắp lộ thêm hai người rồi cả đội. Máy lún dần cùng họ mà không ai dám nói; tới `nhac` thì có người rút máy lên: bật thẳng, lúc lắc, nghiêm lại."""
    z = 1 + amount * (1 - .52 * bat(t, nac[0], .26) - .48 * bat(t, nac[1], .26))
    L = giay(u, t)
    s = t - nhac * L
    up = gap(s / .30)
    p = soft((u - .10) / (nhac - .10)) if u < nhac else 1.
    return dict(zoom=z, dy=lun * p * (1 - up) - 16 * hump(s / .42), rot=3.0 * p * (1 - up) + 2.2 * rung(s - .1, 2.1, 3.4))


@asset('HC-CAM-034', 'Đẩy xuyên khung rỗng vào không gian bức tranh', era='WW2', bg='HC-BG-029', qua=.52, basis='WW2-03: cô gái kể tranh cho lính mù trước khung trống; qua khỏi khung thì trời đất mở ra')
def through_frame(u, t, amount=.85, qua=.52, canh=(230., -96.)):
    """Rụt rè tiến tới khung tranh, chỉnh trái chỉnh phải cho lọt, NÍN ở mép khung; qua được rồi thì hết sợ, lượn ngang ra khoảng rộng và ngẩng lên. Chuyển nền đúng ở u = qua."""
    chinh = hump(u / qua) * math.sin(TAU * 1.5 * u / qua)
    a, b = glide(u / (qua - .08), .34, .40), glide((u - qua) / .16, .20, .50)
    c = glide((u - qua - .10) / (.90 - qua), .34, .44)
    return dict(zoom=1 + amount * (.42 * a + .58 * b - .34 * c), dx=34 * chinh + canh[0] * c, dy=11 * chinh + canh[1] * c, rot=1.1 * chinh - 2.4 * hump(c))


@asset('HC-CAM-035', 'Cảnh chuyển ngược bằng vật thể trở về trạng thái cũ', era='WW2', bg='HC-BG-032', gap_mo=(.18, .42, .66), basis='WW2-04: con hạc mở ngược từng nếp thành tờ giấy phẳng; mỗi nếp mở là khung lật lại một góc')
def unfold_back(u, t, amount=1., nep=(-15., 11., -7., 0.)):
    """Mỗi nếp giấy bật mở thì khung lật ngả sang bên kia, biên nhỏ dần, tới nếp cuối thì phẳng và ngay ngắn. Khung nới ra từng nếp cho giấy có chỗ nằm. Mốc nếp: u = .18, .42, .66."""
    m = (.18, .42, .66)
    rot, z = nep[0], 1.50
    for i, q in enumerate(m):
        p = gap((u - q + .02) / .17)
        rot += (nep[i + 1] - nep[i]) * p
        z -= .50 / 3 * soft((u - q + .02) / .20)
    lay = sum(hump((u - q) / .20) for q in m)
    return dict(rot=amount * rot, zoom=z, dx=-1.6 * rot * amount, dy=-13 * lay)


@asset('HC-CAM-036', 'Khung chính diện cắt đôi bởi mép rèm', era='WW2', bg='HC-BG-031', basis='WW2-05: một phòng hai nhà; mép rèm nằm đúng giữa khung và máy không được đứng về phe nào')
def curtain_edge(u, t, amount=1., trai=-175., phai=175.):
    """Mép rèm ở chính giữa. Máy nghiêng sang nhà bên này nghe một câu, vội về giữa cho công bằng; sang nhà bên kia đúng ngần ấy thời gian; về giữa, và lần này lùi lại vì đã hiểu là một nhà."""
    c = chang(u, (.08, dict(dx=0, zoom=1.10)), (.24, dict(dx=trai, zoom=1.16)), (.38, {}), (.47, dict(dx=0, zoom=1.10), gap), (.53, {}), (.67, dict(dx=phai, zoom=1.16)), (.81, {}), (.97, dict(dx=0, zoom=1.)))
    return dict(dx=amount * c['dx'], zoom=c['zoom'])


@asset('HC-CAM-037', 'Tiêu đề môn học viết phấn lên bảng, máy lùi ra thành cảnh', era='WW2', bg='HC-BG-029', basis='WW2-06: chữ phấn là tiêu đề, rồi mới thấy lớp học cấm và lũ trẻ ngồi quanh lò')
def chalk_title(u, t, amount=.95, net=5, xong=.52):
    """Bám viên phấn: mỗi nét một cú đưa sang phải và một tiếng gõ xuống (khung nẩy theo); gạch chân một đường dài, rồi buông, lùi ra và hạ xuống ngang đầu lũ trẻ."""
    v = min(1., u / (xong * .74)) * net
    k, r = int(min(v, net - 1e-6)), v - int(min(v, net - 1e-6))
    x = -215 + 400 * (k + soft(r / .7)) / net
    go = 11 * hump((r - .62) / .38) if u < xong * .74 else 0.
    gach = glide((u - xong * .76) / (xong * .24), .24, .30)
    x = x - 330 * hump(gach * .5) if gach > 0 else x
    p = glide((u - xong) / (.97 - xong), .30, .52)
    return dict(dx=x * (1 - p), dy=(-128 + go + 26 * gach) * (1 - p), zoom=1 + amount * (1 - p))


@asset('HC-CAM-038', 'Cảnh cập bến lặp năm lần cùng một góc', era='WW2', bg='HC-BG-009', cham=1.5, basis='WW2-07: năm chuyến tàu, đúng một góc máy; chỉ khác người bước xuống')
def same_quay(u, t, amount=1., cham=1.5):
    """Chân máy đặt trên cầu cảng, không bao giờ đổi góc. Tới giây `cham` mạn tàu tựa vào bến: cả cầu cảng và khung bị đẩy ngang, đong đưa chậm rồi lặng, còn lệch lại đúng một gang so với lúc đầu.
    Tính bằng giây nên năm lần dài ngắn khác nhau vẫn trùng khít."""
    s = t - cham
    p = soft(s / .55) if s > 0 else 0.
    return dict(dx=amount * (15 * p + 27 * rung(s, .62, .95)), dy=amount * 9 * rung(s - .15, 1.24, 1.3), rot=amount * 1.9 * rung(s - .08, .62, .85), zoom=1.05)


@asset('HC-CAM-039', 'Đẩy sát vật nhỏ rồi mở ra ký ức bằng chính bề mặt nó', era='WW2', bg='HC-BG-032', cham=.46, basis='WW2-08: một vật chôn dưới đất; áp sát tới khi chỉ còn bề mặt, rồi bề mặt ấy là mặt sông, là trời')
def surface_memory(u, t, amount=2.1, cham=.46, x=70., y=120.):
    """Cúi xuống vật ở (x, y), áp sát tới khi bề mặt đầy khung, đứng một nhịp để đổi cảnh ở u = cham + .03, rồi từ bề mặt ấy bay ngược ra, nhấc lên cao thành một nơi khác."""
    a = glide(u / cham, .38, .30)
    b = glide((u - cham - .07) / (.95 - cham - .07), .22, .56)
    z = (1 + amount) ** (a * (1 - b))
    return dict(zoom=z, dx=x * a * (1 - b) * z, dy=y * a * (1 - b) * z - 84 * hump(b) - 30 * b, rot=2.4 * a - 2.4 * b + 3.2 * hump(b))
