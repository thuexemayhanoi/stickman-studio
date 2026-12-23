"""Chuyển động 190–214: cử chỉ che chở, lễ nghĩa, ngại ngần và hài hình thể nhỏ, dùng chung mọi thời kỳ.

Cách dùng cho đạo diễn (số đo theo H, gốc ở đất giữa hai chân):
- Hai người: người kia đứng cách `cach` H. 190 đứa trẻ cao .62 đứng trước, vai trẻ ở (.24, .46) | 191 cổ tay người kia ở (-.25, .50); cảnh PHẢI kèm lệnh move cho cả hai từ giây `di`
  192 người ngã ngồi bệt cách .42 H, tay chìa ở (.40, .30) giây `nam_tay`, đứng lên ở `len_` | 200 tai người nghe ở (.33, .80).
- Nền lặp: 197 chống nạnh, 198 khoanh tay. Hai nền này chịu được mọi nét mặt và cử chỉ đầu (037, 038, 040) chồng lên.
- 202, 203 dùng dáng tay 'so1'…'so5' (rig.py) nên đếm được số ngón từ cỡ MS trở vào; số khác thì chồng lệnh `set` {'hn': 'so2'}. 203 bàn tay ở (.20, .88), chỉ đất ở `chi`.
- 209 từ đứng xuống ghế cao .26 H đặt ở x = -.02; hết clip đổi nền sang HC-MOT-005. 210 bật khi nền là HC-MOT-005; hết clip đổi nền sang một nền đứng. 208 hết clip đổi sang HC-MOT-009.
- 211 vật dưới đất ở (.36, .02), nhặt ở `nhat`. 212 vách ở x = .27. 213 cửa ở x = .40, gõ ở `go`. 214 khe ở (.30, .70). 206 túi áo (.10, .62), túi quần (.06, .46), túi sau (-.09, .45).
"""
import math

from ...core.registry import asset
from .kit_dien import BUONG, F, Fv, N, NGOI, Nv, XOM, buoc, chan, cu, k, lap, run

DUNG = dict(rx=0., ry=0., lean=2, bend=4, neck=6, head=0, yaw=.38, lookx=.5, looky=0, lid=1, brow=0, wry=0, sad=0, smile=0, mouth=0, roll=0, shrug=0, breath=0)


@asset('HC-MOT-190', 'Kéo con sát vào, che chở', era='ALL', who='HC-CHR-016', base='HC-MOT-010', cach=.24, keo=.85,
       basis='phản xạ người mẹ: tay vòng ra kéo con vào trước khi kịp nhìn, xoay lưng ra phía nguy hiểm, tay kia che đầu, rồi vuốt cho con yên')
def keo_con():
    return cu(6.0, k(0, DUNG, BUONG), k(.22, lid=1.45, brow=.8, breath=1.2, shrug=.7, head=-4, lookx=.9), k(.50, F(.330, .560, h='open'), N(.290, .470, h='open'), lean=10, bend=8, looky=-.4),
              k(.85, F(.270, .500, h='flat'), N(.215, .440, h='flat'), lean=7, bend=15, rx=-.010, shrug=.9, head=10), k(1.15, yaw=-.45, lookx=-.9, looky=.05, head=-2, bend=17, lid=1.3), k(1.45, N(.205, .610, h='flat')), k(2.4, breath=1.4, shrug=1.0), k(2.9, yaw=-.30, lookx=-.7),
              k(3.35, yaw=.35, lookx=.2, looky=-.8, head=12, neck=9, lid=.8, brow=.2, sad=.6, shrug=.2, breath=-.9), k(3.75, N(.250, .600)), k(4.05, N(.225, .545)), k(4.35, N(.205, .615)), k(4.70, N(.252, .600)), k(5.0, N(.226, .545), smile=.25), k(5.5, breath=.4, lid=.6), fade=.25)


@asset('HC-MOT-191', 'Nắm tay kéo đi', era='ALL', who='HC-CHR-016', base='HC-MOT-010', chop=.55, di=1.45, kem=((1.45, 'move', .95, dict(dur=2.5)),),
       basis='kéo người còn ngập ngừng: chộp cổ tay, giật một cái chưa nhúc nhích, ngả cả người ra trước mà kéo, mặt vẫn ngoái lại giục, đi được rồi thì quay lên vẫy tay kia gọi tới')
def keo_di():
    # người kia ở phía sau: tay gần với ra sau, thân đổ tới trước. Bước chân do lệnh move của cảnh lo nên không trôi, đi xa gần tùy cảnh.
    return cu(4.6, k(0, DUNG, BUONG, nb=-1, fb=-1), k(.30, yaw=-.40, lookx=-.8, looky=-.2, brow=.3), k(.55, N(-.250, .500, h='fist'), roll=.2), k(.85, N(-.200, .530), F(.250, .520, .1, 'open'), lean=13, bend=6, shrug=.7, mouth=.16, brow=-.3), k(1.05, N(-.255, .505), lean=5, mouth=.03, lid=1.2), k(1.25, brow=.4),
              k(1.45, N(-.205, .535), F(.290, .560), lean=19, bend=9, neck=2, head=-6, shrug=.6, mouth=.16, lid=1), k(1.75, mouth=.03), k(2.00, mouth=.15), k(2.25, mouth=.02, lean=16), k(2.55, F(.330, .600, .1, 'open'), yaw=.45, lookx=.9, looky=.1, brow=.1, lean=14), k(2.80, F(.350, .740, .1)), k(3.02, F(.330, .610, .1)), k(3.24, F(.352, .740, .1)),
              k(3.46, F(.320, .610, .1)), k(3.75, yaw=-.35, lookx=-.8, smile=.35, brow=.4, lean=11), k(4.25, F(.200, .480, h='relax'), N(-.190, .500), lean=6), fade=.3)


@asset('HC-MOT-192', 'Đỡ người ngã dậy', era='ALL', who='HC-CHR-020', base='HC-MOT-010', cach=.42, nam_tay=1.10, len_=2.35,
       basis='chìa tay cho người ngã: khuỵu gối cho ngang tầm mắt, nắm cổ tay, tay kia luồn dưới nách, dồn sức vào chân sau, đứng lên phủi áo cho người ta')
def do_day():
    return cu(5.8, k(0, DUNG, BUONG, chan((-.07,), (.075,))), k(.30, lookx=.6, looky=-.7, head=10, brow=.5, lid=1.2), k(.75, chan((-.110, 0, 30), (.120,)), N(.330, .360, h='open'), F(.300, .400, h='open'), rx=.010, ry=-.110, lean=30, bend=16),
              k(1.10, N(.400, .305, h='fist'), F(.365, .370, h='flat'), ry=-.130, lean=36, bend=18, looky=-.3, sad=.3, smile=.15), k(1.50, breath=1.3, shrug=.5), k(1.80, N(.385, .330), F(.350, .400), brow=-.4, lid=.6, shrug=.9, rx=-.030, ry=-.120),
              k(2.35, chan((-.110, 0, 0), (.120,)), N(.300, .560), F(.315, .610), rx=-.034, ry=-.010, lean=-1, bend=5, mouth=.1, looky=0, head=0), k(2.55, N(.310, .550), F(.325, .600), lean=3, rx=-.010, shrug=.1, brow=0, lid=1, breath=-1., mouth=0),
              k(3.10, N(.330, .600, h='flat'), F(.345, .680, h='flat'), looky=-.4, head=6), k(3.30, N(.300, .560)), k(3.48, N(.345, .600)), k(3.66, N(.305, .545)), k(3.84, N(.350, .585)), k(4.02, N(.300, .530), smile=.35),
              k(4.45, F(.340, .740), N(.170, .500, h='relax'), looky=.05, lookx=.7, head=-1, brow=.3), k(4.70, F(.345, .715)), k(4.90, F(.340, .742)), k(5.3, smile=.25), fade=.3)


@asset('HC-MOT-193', 'Chào kiểu nhà binh vụng', era='ALL', who='HC-CHR-010', base='HC-MOT-010', cham=.62,
       basis='dân thường được đội nón lính: giơ tay chào quá nhanh, đập trúng vành mũ, mũ sụp, đứng nghiêm quên thở, liếc xem người ta đã chào xong chưa')
def chao_vung():
    return cu(5.2, k(0, DUNG, BUONG, nb=-1), k(.25, chan((-.020,), (.028,)), lean=-5, bend=-4, neck=1, head=-5, shrug=.6, breath=1.6, lid=1.2),
              k(.46, Nv(.235, .090, .1, 'flat')), k(.62, N(.115, .905, .1, 'flat'), head=6, lid=.05, brow=.6), k(.74, N(.140, .890, .1), head=-2, roll=.35, lid=.5), k(.95, N(.118, .892, .1), roll=.15, lid=1.2),
              *run(1.05, 1.9, .07, n1=(0., 0.)), *run(1.05, 1.95, .07, nx=(.118, .006), roll=(.15, .05)), k(2.25, lookx=-.7, looky=.1), k(2.60, lookx=.9), k(3.05, lookx=-.7, brow=.7), k(3.35, breath=-1.4, mouth=.12, shrug=0, lean=1, bend=3), k(3.55, BUONG, mouth=0, lookx=.5), k(3.75, chan((-.045,), (.050,))),
              k(4.05, N(.150, .880, .1, 'hold'), roll=0, looky=.5, head=-3), k(4.25, N(.130, .915, .1, 'hold'), smile=-.2, brow=0), k(4.60, N(.190, .640, h='relax')), k(4.85, BUONG, looky=0), fade=.25, tre=.5)


@asset('HC-MOT-194', 'Chắp tay khấn, lần hạt', era='ALL', who='HC-CHR-034', base='HC-MOT-010', vai_=(1.55, 2.75, 3.95),
       basis='khấn thầm: mắt khép, môi mấp máy, tay chắp ngang ngực, ngón cái lần từng hạt, vái nhỏ ba cái')
def khan():
    keys = [k(0, DUNG, BUONG), k(.60, N(.185, .610, h='flat'), F(.200, .618, h='flat'), lean=4, bend=9, neck=8, head=9, lid=.35, looky=-.4), k(.95, lid=.03, sad=.35, breath=.8)]
    for i in range(3):
        t = 1.25 + i * 1.2
        keys += [k(t + .30, N(.222, .655), F(.238, .663), lean=15, bend=14, head=15, breath=-.4), k(t + .62, N(.185, .610), F(.200, .618), lean=4, bend=9, head=9, breath=.4), k(t + .72, mouth=.07), k(t + .82, N(.189, .602), mouth=0), k(t + .92, N(.185, .612), mouth=.07), k(t + 1.02, N(.189, .602), mouth=0), k(t + 1.12, N(.185, .610))]
    keys += [k(5.15, lid=.55, looky=.35, head=-3, lookx=.4, breath=1.), k(5.7, N(.150, .560), F(.165, .568), lid=.9, breath=-.6, sad=.2)]
    return cu(6.0, *keys, fade=.35)


@asset('HC-MOT-195', 'Đặt tay lên ngực, cảm ơn', era='ALL', who='HC-CHR-012', base='HC-MOT-010', dat=.75,
       basis='cảm ơn không cần tiếng chung: bàn tay phẳng áp ngực trái, hơi cúi, mắt vẫn giữ mắt người kia, lòng bàn tay mở ra trao lại')
def cam_on():
    return cu(4.4, k(0, DUNG, BUONG), k(.25, breath=1.1, brow=.4, lid=1.1), k(.75, N(.098, .635, 0, 'flat'), head=2, smile=.2), k(.92, N(.092, .628)), k(1.30, lean=13, bend=11, head=9, neck=8, lid=.45, looky=.25, sad=.4), k(1.95, breath=-.4), k(2.40, lean=3, bend=5, head=0, lid=1, smile=.55, looky=.05),
              k(2.85, N(.300, .600, h='open'), F(.180, .520, h='open'), lean=7, brow=.5, mouth=.14), k(3.02, mouth=.04), k(3.18, mouth=.12), k(3.36, mouth=0), k(3.75, N(.270, .570), breath=.5, sad=.2), fade=.35)


@asset('HC-MOT-196', 'Giơ tay xin nói, rồi hạ xuống', era='ALL', who='HC-CHR-016', base='HC-MOT-010', gio=1.35, bo=3.0,
       basis='người ít được nói: giơ nửa chừng, ngó quanh xem có ai cản, vươn hẳn lên nhón gót, không ai nhìn, tay cụp dần thành vuốt tóc mái')
def gio_tay():
    return cu(5.0, k(0, DUNG, BUONG), k(.35, F(.215, .690, .1, 'point'), lid=1.1, brow=.4), k(.65, F(.218, .675, .1), yaw=-.15, lookx=-.7), k(1.00, yaw=.38, lookx=.6, breath=1.3), k(1.35, F(.262, .935, 0, 'open'), chan((-.05, 0, 30), (.055, 0, 30)), ry=.038, lean=-3, head=-6, looky=.35, shrug=.8, brow=.8, lid=1.3),
              k(1.55, F(.280, .918)), k(1.75, F(.242, .945)), k(1.95, F(.280, .918), mouth=.15), k(2.15, F(.242, .945)), k(2.35, F(.272, .925), mouth=.03), k(2.7, lookx=.9), k(3.00, chan((-.05,), (.055,)), ry=0, brow=.2, sad=.6, lid=.85, breath=-.8, mouth=0, looky=0),
              k(3.30, F(.275, .850, .1, 'relax'), head=2, lean=3), k(3.65, F(.205, .940, .1, 'flat'), roll=.30, looky=-.4, wry=.4, shrug=.3), k(3.85, F(.165, .965, .1)), k(4.05, F(.210, .935, .1)), k(4.22, F(.168, .962, .1)), k(4.7, BUONG, roll=0, looky=-.2), fade=.3)


@asset('HC-MOT-197', 'Đứng chống nạnh', era='ALL', who='HC-CHR-012',
       basis='chống nạnh chờ câu trả lời: hai khuỷu bạnh ra, trọng tâm đổi hông, mũi chân gõ, nghiêng đầu')
def chong_nanh():
    tay = dict(N(-.036, .522, 0, 'fist'), **F(.082, .522, 0, 'fist'))
    keys = [k(0, tay, chan((-.070,), (.085,)), rx=-.012, ry=-.004, lean=-2, bend=3, neck=5, head=2, yaw=.40, lookx=.7, looky=0, lid=.8, brow=-.15, roll=0, shrug=.15, breath=0, smile=-.15, wry=0, tfp=0),
            k(1.1, breath=1., head=0), k(2.0, breath=-.7, rx=-.012)]
    for i in range(4):
        keys += [k(2.35 + i * .32, tfp=-24), k(2.51 + i * .32, tfp=0)]
    keys += [k(3.95, rx=.022, roll=.40, lookx=.5), k(3.95, N(.002, .520), F(.114, .520)), k(4.9, wry=.5, brow=.3, breath=.8), k(5.7, roll=.1, wry=0, brow=-.15, yaw=.20, lookx=.2, looky=.35), k(6.3, breath=-.9, shrug=0), k(7.0, yaw=.40, lookx=.7, looky=0, roll=0, rx=-.012), k(7.0, tay)]
    return lap(7.4, *keys)


@asset('HC-MOT-198', 'Khoanh tay trước ngực', era='ALL', who='HC-CHR-020',
       basis='khoanh tay nghe mà chưa tin: hai cẳng tay khóa chéo, vai nâng, đổi chân, gật chậm một cái không cam kết, mím môi')
def khoanh_tay():
    return lap(7.6, k(0, N(.135, .625, h='fist'), F(.055, .610, h='flat'), chan((-.075,), (.070,)), rx=-.010, ry=-.002, lean=-4, bend=5, neck=5, head=2, yaw=.40, lookx=.7, looky=0, lid=.75, brow=-.2, roll=0, shrug=.35, breath=0, smile=-.2, wry=0),
               k(1.0, breath=1.1, shrug=.55), k(1.05, N(.138, .636), F(.058, .621)), k(1.9, breath=-.8, shrug=.25), k(1.95, N(.133, .619), F(.053, .604)), k(2.7, rx=.018, lnx=-.085, roll=-.2), k(2.75, N(.160, .624), F(.080, .609)), k(3.5, head=8, looky=-.15), k(3.95, head=0, looky=0, wry=.5), k(4.8, yaw=-.10, lookx=-.4, brow=.3, wry=.2), k(5.6, yaw=.40, lookx=.7, brow=-.2, wry=0, smile=-.35),
               k(6.3, breath=.8), k(6.9, rx=-.010, lnx=-.075, roll=0, smile=-.2), k(6.95, N(.135, .625), F(.055, .610)))


@asset('HC-MOT-199', 'Vẫy tay thấp như sợ làm phiền', era='ALL', who='HC-CHR-016', base='HC-MOT-010', vay=.62,
       basis='chào mà không dám chắc: khuỷu ép sát sườn, cẳng tay dựng trước ngực, vẫy bằng cẳng và cổ tay ba cái, tay kia níu lấy khuỷu, thấy không ai đáp thì vẫy cụt dần rồi chùi tay vào áo')
def vay_thap():
    def tay(goc, h='open'):                                # khuỷu ghim ở (.045, -.150) so với vai, cẳng tay quạt theo góc tính từ phương thẳng đứng
        a = math.radians(goc)
        return Nv(.045 + .148 * math.sin(a), -.150 + .148 * math.cos(a), 0, h, -1)
    keys = [k(0, DUNG, BUONG), k(.38, tay(58), F(.115, .560, h='hold'), smile=.35, brow=.5, lookx=.85, shrug=.7, head=5, roll=.15)]
    for i, (a, b) in enumerate(((8, 66), (6, 68), (8, 64))):
        keys += [k(.62 + i * .40, tay(a), roll=.05), k(.82 + i * .40, tay(b), roll=.22)]
    keys += [k(1.80, tay(24), lid=1.25), k(2.35, tay(30), smile=.05, brow=.7, sad=.45), k(2.50, tay(50)), k(2.64, tay(26)), k(2.90, tay(46), lookx=.3, looky=-.3, shrug=.9), k(3.20, N(.085, .560, 0, 'flat'), head=8, lid=.8, smile=.15), k(3.38, N(.080, .490)), k(3.56, N(.088, .555)), k(3.74, N(.080, .488), shrug=.1), k(4.15, BUONG, roll=0, looky=-.1, sad=.2)]
    return cu(4.6, *keys, fade=.3, tre=.5)


@asset('HC-MOT-200', 'Ghé tai thì thầm, che miệng', era='ALL', who='HC-CHR-002', base='HC-MOT-016', cach=.36, thi_tham=(1.1, 3.0),
       basis='nói nhỏ: ngó trước sau, nhón nghiêng người, khum tay bên miệng, môi đi nhanh, rồi lùi ra xem người kia hiểu chưa, gật')
def thi_tham():
    keys = [k(0, DUNG, BUONG), k(.35, yaw=-.45, lookx=-.9, brow=.2), k(.70, yaw=.45, lookx=.9), k(1.10, F(.300, .795, .1, 'flat'), N(.150, .540, h='relax'), chan((-.05, 0, 26), (.110,)), rx=.030, ry=.006, lean=15, bend=9, neck=8, head=5, shrug=.4, lookx=.8, looky=.1, lid=.75)]
    for i in range(8):
        keys += [k(1.22 + i * .22, mouth=.14 if i % 3 else .08), k(1.33 + i * .22, mouth=.02)]
    keys += [k(2.0, yaw=.10, lookx=-.6, lid=1.1), k(2.45, yaw=.45, lookx=.8, lid=.75), k(3.35, chan((-.05,), (.110,)), F(.250, .640, h='open'), rx=.005, ry=0, lean=1, bend=4, neck=6, head=0, shrug=0, lid=1.15, brow=.6, mouth=0), k(3.75, head=9), k(4.00, head=-2), k(4.25, head=8, smile=.3), k(4.50, head=0), k(4.9, F(.120, .500, h='relax'), brow=.1)]
    return cu(5.2, *keys, fade=.3)


@asset('HC-MOT-201', 'Bịt miệng nén tiếng', era='ALL', who='HC-CHR-016', base='HC-MOT-010', bit=.42,
       basis='tiếng kêu suýt bật ra: hai tay chồng lên miệng, vai co, nín thở, mắt đảo nghe ngóng, thở ra từng chút qua kẽ tay')
def bit_mieng():
    return cu(5.0, k(0, DUNG, BUONG), k(.20, mouth=.55, lid=1.45, brow=1., breath=1.6, shrug=.8, lean=-3), k(.42, N(.118, .825, .25, 'flat'), F(.148, .812, .2, 'flat'), head=5, bend=9), k(.55, N(.114, .828, .25), mouth=.1), *run(.70, 1.7, .08, shrug=(1., .10), bend=(11., .8)),
              k(1.95, lookx=-.8), k(2.35, lookx=.9, lid=1.3), k(2.80, yaw=-.20, lookx=-.7), k(3.30, yaw=.38, lookx=.4, lid=.6, sad=.5, brow=.4), k(3.55, breath=.8), k(3.80, breath=.1, shrug=.6), k(4.00, breath=.5), k(4.30, breath=-1.2, shrug=.2, lid=.12, bend=14), k(4.75, N(.215, .680, .1, 'relax'), F(.235, .672, .1, 'relax'), lid=.7), fade=.2, tre=.5)


@asset('HC-MOT-202', 'Đếm trên ngón tay', era='ALL', who='HC-CHR-002', base='HC-MOT-010', dem=(.85, 1.35, 1.85, 2.35), quen=2.95,
       basis='đếm người, đếm bát: một tay xòe năm ngón dựng trước ngực, ngón trỏ tay kia gập từng ngón, môi đếm theo, tới ngón cuối thì quên, xòe lại đếm từ đầu nhanh hơn')
def dem_ngon():
    # số ngón còn duỗi: 'so5' xuống 'so1', người xem đếm được theo
    keys = [k(0, DUNG, BUONG, nb=-1, fb=-1), k(.50, F(.245, .700, h='so5'), N(.150, .610, h='point'), looky=-.25, head=5, bend=7, lid=.9)]
    for i in range(4):
        t = .85 + i * .5
        keys += [k(t - .16, N(.165, .640)), k(t, N(.215, .735 - .006 * i), mouth=.14, head=8), k(t + .08, F(.245, .690, h=f'so{4 - i}')), k(t + .20, N(.165, .635), F(.245, .700), mouth=.02, head=5)]
    keys += [k(2.75, N(.200, .690), mouth=.12), k(2.95, lid=1.3, brow=.7, looky=.6, lookx=.1, head=-6, mouth=.06), k(3.40, N(.175, .660, .1, 'point'), roll=.40, wry=.5), k(3.80, F(.235, .690), looky=-.3, lookx=.5, roll=0, wry=0, head=6, mouth=0), k(3.95, F(.250, .705, h='so5'))]
    for i in range(5):
        t = 4.05 + i * .22
        keys += [k(t, N(.175, .650, h='point')), k(t + .11, N(.215, .730 - .006 * i), F(.245, .695, h=f'so{4 - i}'), mouth=.12 if i % 2 else .03)]
    keys += [k(5.35, F(.300, .690, h='fist'), N(.190, .560, h='relax'), smile=.5, looky=0, head=-1, mouth=0, brow=.4), k(5.60, F(.290, .660), head=6), k(5.85, head=0)]
    return cu(6.2, *keys, fade=.3)


@asset('HC-MOT-203', 'Giơ ba ngón, ra dấu số', era='ALL', who='HC-CHR-034', base='HC-MOT-010', gio=.55, nhip=(.85, 1.25, 1.65), chi=2.35,
       basis='nói bằng tay với người khác tiếng: giơ ba ngón trước mặt nhấn ba nhịp, giữ nguyên ba ngón mà tay kia chỉ xuống chỗ này, rồi ngửa hai tay hỏi bằng lông mày')
def ba_ngon():
    # tay xa giơ số vì nằm ngoài mép mặt nên đọc được cả ở cỡ trung; tay gần chỉ đất
    return cu(5.4, k(0, DUNG, BUONG, nb=-1, fb=-1), k(.55, F(.300, .850, 0, 'so3'), brow=.5, lid=1.15, head=-2, lookx=.8, yaw=.45, lean=1), k(.85, F(.345, .860), lean=6, mouth=.12), k(1.02, F(.302, .842), lean=3, mouth=.02), k(1.25, F(.345, .860), lean=6, mouth=.12), k(1.42, F(.302, .842), lean=3, mouth=.02), k(1.65, F(.348, .862), lean=6, mouth=.12), k(1.85, F(.312, .845), lean=4, mouth=0),
              k(2.35, N(.205, .490, 0, 'point'), looky=-.6, head=8, lean=9), k(2.50, N(.212, .530)), k(2.66, N(.205, .488)), k(2.82, N(.212, .528)), k(2.98, N(.205, .488)), k(3.35, looky=.05, head=-2, lean=4, brow=.8), k(3.50, F(.350, .860), mouth=.12), k(3.68, F(.312, .845), mouth=0),
              k(4.15, Nv(.180, -.090, 0, 'open', -1), Fv(.250, -.040, 0, 'open', -1), roll=.4, brow=1.0, shrug=.9, lean=-1), k(4.45, shrug=.7), k(5.0, brow=.6), fade=.3)


@asset('HC-MOT-204', 'Gãi đầu ngượng', era='ALL', who='HC-CHR-002', base='HC-MOT-010', gai=.75,
       basis='bị bắt quả tang hay được khen: khuỷu dang ra sau, tay gãi gáy, cười méo, mắt nhìn chân, mũi chân di di trên đất, liếc lên dò')
def gai_dau():
    def gay(dx=0., dy=0.):                                 # khuỷu dang ra ngoài và ra sau nên cẳng tay không cắt ngang mặt; +360 để cẳng tay gập qua vai chứ không vung ngược ra sau
        d = Nv(-.035 + dx, .118 + dy, 0, 'open', 1)
        return {**d, 'n2': d['n2'] + 360}
    vai_ = Nv(.030, -.075, 0, 'relax', -1)
    keys = [k(0, DUNG, BUONG), k(.30, lookx=.1, looky=-.6, smile=.3, head=5), k(.52, vai_), k(.78, gay(), roll=.35, wry=.6, shrug=.4, lid=.85)]
    for i in range(6):
        keys.append(k(.92 + i * .13, gay(.012 if i % 2 else -.010, -.030 if i % 2 else .012)))
    keys += [k(1.9, chan(None, (.095, 0, 26)), rx=-.018), k(2.15, chan(None, (.120, .004, 26))), k(2.40, chan(None, (.080, .004, 26)), gay(.012, -.030)), k(2.54, gay()), k(2.65, chan(None, (.118, .004, 26))), k(2.68, gay(.012, -.030)), k(2.90, chan(None, (.085, 0, 20)), gay()),
             k(3.10, lookx=.8, looky=.15, brow=.5, smile=.6), k(3.35, mouth=.1), k(3.60, gay(), mouth=0, looky=-.4, lookx=.3), k(3.9, chan(None, (.055,)), vai_, rx=0), k(4.20, BUONG, wry=.2, shrug=.1, roll=0)]
    return cu(4.8, *keys, fade=.3, tre=.6)


@asset('HC-MOT-205', 'Phẩy tay xua: thôi, bỏ đi', era='ALL', who='HC-CHR-003', base='HC-MOT-010', phay=(.62, 1.05),
       basis='không thèm nói tiếp: quay mặt đi trước, phẩy mu bàn tay hai cái, nhún vai, tay rơi xuống đùi một tiếng')
def phay_tay():
    return cu(3.8, k(0, DUNG, BUONG), k(.35, N(.125, .690, .1, 'relax'), yaw=.05, lookx=-.2, lid=.5, head=-4, wry=.4, breath=.8), k(.62, N(.350, .665, 0, 'open'), lean=-2, brow=-.2, roll=-.2), k(.84, N(.190, .690, .1, 'relax')), k(1.05, N(.360, .640, 0, 'open'), yaw=-.25, lookx=-.7), k(1.30, N(.330, .610, 0, 'relax')),
              k(1.62, shrug=1.1, head=4, mouth=.1, breath=1.), k(1.85, Nv(.030, -.240, 0, 'flat'), shrug=-.2, breath=-1.2, mouth=.02), k(1.98, Nv(.048, -.232, 0)), k(2.10, Nv(.020, -.250, 0)), k(2.7, yaw=.25, lookx=.7, looky=-.2, lid=.7, wry=.1), k(3.3, sad=.35, lookx=.2, looky=-.5, head=6), fade=.25, tre=.5)


@asset('HC-MOT-206', 'Vỗ túi tìm chìa khóa', era='ALL', who='HC-CHR-034', base='HC-MOT-010', vo=(.55, 1.05, 1.55, 2.10), thay=3.55,
       basis='mất chìa khóa: vỗ ngực, vỗ hai hông, vỗ túi sau, càng lúc càng nhanh, đứng lặng, rồi nhận ra nó vẫn trên tay từ đầu')
def vo_tui():
    return cu(5.4, k(0, DUNG, Nv(-.010, -.240, 0, 'relax', -1), Fv(.110, -.190, 0, 'fist'), nb=-1), k(.42, N(.180, .655, h='flat'), looky=-.4, lookx=.2), k(.55, N(.100, .628), head=6), k(.68, N(.160, .640)), k(.80, N(.098, .622), breath=.6),
              k(1.05, N(.030, .478, h='flat'), F(.130, .480, h='fist'), brow=.3, bend=8), k(1.18, N(.060, .490), F(.165, .495)), k(1.30, N(.030, .476), F(.130, .478)), k(1.55, N(-.090, .462, h='flat'), yaw=-.10, lookx=-.5, looky=-.6, roll=.2, lean=0, lid=1.2), k(1.68, N(-.125, .470)), k(1.80, N(-.088, .458)),
              k(1.98, N(.110, .635), yaw=.35, lookx=.2, roll=0), k(2.10, N(.030, .480)), k(2.22, N(-.088, .460)), k(2.34, N(.105, .630), brow=.7, shrug=.5), k(2.50, N(.050, .520, h='open'), F(.165, .520), lean=-3, head=-5, looky=.4, breath=1.4), k(2.95, lookx=.6),
              k(3.25, F(.270, .640, h='fist'), lookx=.5, looky=-.1, head=3), k(3.55, lid=1.4, brow=1., head=0, mouth=.1), k(3.75, F(.275, .655)), k(3.88, F(.270, .630)), k(4.00, F(.275, .655)), k(4.25, lid=.15, breath=-1.3, shrug=-.3, mouth=0, brow=.2, head=9), k(4.8, smile=.45, lid=.7, wry=.3), fade=.25, tre=.55)


@asset('HC-MOT-207', 'Ho che miệng, xua tay bảo không sao', era='ALL', who='HC-CHR-017', base='HC-MOT-010', ho=(.75, 1.08, 1.40, 2.35),
       basis='cơn ho của người yếu: nắm tay lên miệng, ngực giật ba lần, tưởng hết lại giật thêm một, tay kia xua xua, nuốt, cười trấn an')
def ho():
    keys = [k(0, DUNG, BUONG), k(.30, breath=1.6, shrug=.8, lid=.7, brow=.3, mouth=.1), k(.55, N(.190, .752, .2, 'fist'), head=4)]
    for t, m in ((.75, 1.), (1.08, .85), (1.40, 1.1), (2.35, .8)):
        keys += [k(t, bend=6 + 15 * m, lean=4 + 7 * m, head=8 + 6 * m, shrug=.9, lid=.05, brow=-.5, mouth=.28, breath=-1.3 * m), k(t + .15, bend=9, lean=5, head=6, shrug=.5, mouth=.05, breath=.2)]
    keys += [k(1.85, lid=.7, breath=1.1), k(2.10, breath=.6, lid=1.1, brow=.4), k(2.75, F(.300, .600, .1, 'open'), lid=.6), k(2.95, F(.250, .605, .1)), k(3.15, F(.320, .600, .1)), k(3.35, F(.255, .605, .1)), k(3.55, F(.315, .600, .1), breath=-.4, shrug=.1, head=3),
             k(3.85, N(.130, .610, 0, 'flat'), head=-2, neck=4, bend=5), k(4.05, head=4, neck=7), k(4.4, smile=.4, lid=.85, lookx=.7, sad=.3, brow=.3), k(4.8, Fv(.080, -.225, 0, 'relax'))]
    return cu(5.0, *keys, fade=.25, tre=.5)


@asset('HC-MOT-208', 'Ngồi thụp xuống, ôm mặt', era='ALL', who='HC-CHR-016', base='HC-MOT-010', thup=1.25, om=1.75,
       basis='đứng không nổi nữa: lùi nửa bước, gối nhũn, thụp xuống gót, hai tay úp mặt, thân đu đưa, vai giật từng cơn')
def ngoi_thup():
    keys = [k(0, DUNG, BUONG, chan((-.05,), (.055,)), nb=-1, fb=-1), k(.35, lid=1.2, brow=.7, sad=.6, breath=1., mouth=.12), k(.70, rx=-.030, ry=-.018, lean=-3, bend=12, head=8, shrug=-.4), k(1.05, Nv(.090, -.200, 0, 'open'), Fv(.150, -.190, 0, 'open'), ry=-.180, rx=-.050, lean=14, bend=18),
            k(1.25, chan((-.045, 0, 34), (.055, 0, 20)), ry=-.350, rx=-.050, lean=22, bend=24), k(1.40, ry=-.330), k(1.75, N(.205, .490, .1, 'flat'), F(.230, .485, .1, 'flat'), lean=26, bend=30, neck=12, head=20, lid=.02, looky=-.6, mouth=0, shrug=.7)]
    for i in range(6):
        t = 2.15 + i * .52
        keys += [k(t, shrug=1.2, breath=.8, bend=27, lean=24), k(t + .13, shrug=.6, bend=31), k(t + .24, shrug=1.0, breath=.3), k(t + .42, shrug=.4, breath=-.8, lean=28)]
    return cu(5.6, *keys, fade=.3, tre=.5)


@asset('HC-MOT-209', 'Ngồi phịch xuống ghế', era='ALL', who='HC-CHR-003', base='HC-MOT-010', phich=.85,
       basis='hết hơi sau một ngày: quay lưng ghế, tay mò mặt ghế, buông cả người, nảy lên một nhịp, chân duỗi, đầu ngả ra sau thở')
def ngoi_phich():
    return cu(4.8, k(0, DUNG, BUONG, chan((-.05,), (.055,)), sad=.2), k(.30, Nv(-.105, -.215, 0, 'open'), yaw=-.15, lookx=-.6, looky=-.7, lean=8, bend=10, ry=-.030), k(.60, chan((.090,), (.140,)), ry=-.080, rx=-.015, lean=16),
              k(.85, chan((.190,), (.250,)), Nv(-.060, -.200, 0, 'open'), Fv(.120, -.180, 0, 'open'), ry=-.215, rx=0, lean=6, bend=18, neck=12, head=13, yaw=.30, lid=.3, shrug=-.5, mouth=.18, breath=-1.2), k(1.00, ry=-.150, lean=0, bend=11, head=2, shrug=.6, lnx=.200, lny=.025, lfy=.030), k(1.18, ry=-.198, lean=2, bend=14, head=9, shrug=-.3, lny=0, lfy=0), k(1.32, ry=-.180), k(1.45, ry=-.185),
              k(2.05, chan((.300, 0, -28), (.340, 0, -28)), Nv(-.030, -.225, 0, 'relax'), Fv(.070, -.225, 0, 'relax'), lean=-15, bend=4, neck=0, head=-14, lid=.05, looky=.3, mouth=.10), k(2.6, breath=1.2), k(3.4, breath=-1.3, mouth=.16), k(3.9, mouth=.03, breath=0), k(4.3, lid=.4, lookx=.3), fade=.3, tre=.6)


@asset('HC-MOT-210', 'Đứng bật dậy khỏi ghế', era='ALL', who='HC-CHR-002', base='HC-MOT-005', bat=.62,
       basis='nghe đúng tiếng mình chờ: ngẩng phắt, chống tay lên bàn, bật dậy quá đà phải nhón gót, đứng sững nghe, bàn tay tìm chỗ vịn')
def bat_day():
    return cu(3.8, k(0, NGOI, N(.300, .440, h='flat'), F(.350, .440, h='flat'), rx=0, lean=5, bend=11, neck=7, head=4, yaw=.38, lookx=.4, looky=-.3, lid=.85, brow=0, shrug=0, roll=0, mouth=0, breath=0), k(.18, lid=1.4, brow=.8, head=-7, looky=.1, lookx=.8, breath=1.4, shrug=.5), k(.40, chan((.130,), (.215,)), ry=-.200, rx=.045, lean=26, bend=14),
              k(.62, chan((.120, 0, 20), (.205, 0, 8)), ry=.022, rx=.150, lean=6, bend=2), k(.78, chan((.115,), (.205,)), ry=-.012, rx=.152, lean=-2, bend=3, head=-3), k(.95, ry=0, lean=1), k(1.05, N(.340, .455), F(.390, .470)),
              k(1.70, yaw=.45, lookx=.9, roll=.2, breath=.3), k(2.10, breath=1.2, mouth=.1), k(2.60, N(.270, .580, h='open'), F(.370, .470), lean=6, rx=.158, brow=.5, sad=.3), k(3.2, breath=-.4, mouth=.03), fade=.18, tre=.5)


@asset('HC-MOT-211', 'Cúi nhặt vật dưới đất', era='ALL', who='HC-CHR-002', base='HC-MOT-010', nhat=1.25,
       basis='thấy vật rơi: bước một chân, gập gối và lưng, tay chống gối, nhặt, lưng đơ một nhịp rồi mới lên, phủi và nhìn vật')
def cui_nhat():
    return cu(4.6, k(0, DUNG, BUONG, chan((-.05,), (.055,)), fb=-1), k(.28, looky=-.8, lookx=.6, head=11, brow=.3, lid=1.15), k(.70, F(.200, .330, h='flat'), N(.260, .260, h='open'), chan((-.060, 0, 18), (.165,)), rx=.050, ry=-.060, lean=26, bend=16),
              k(1.10, N(.350, .050, h='open'), ry=-.150, rx=.045, lean=62, bend=26, neck=4, head=2), k(1.25, N(.360, .030, h='hold')), k(1.60, N(.300, .200), ry=-.110, lean=50, bend=24), k(1.80, lid=.4, brow=-.5, mouth=.1), k(2.05, ry=-.108, lean=49), k(2.65, chan((-.030,), (.110,)), N(.235, .590, h='hold'), F(.150, .500, h='relax'), rx=.028, ry=0, lean=-2, bend=2, head=7, neck=8, looky=-.4, lid=.9, brow=0, mouth=0, breath=-.7),
              k(2.95, F(.250, .610, h='flat')), k(3.10, F(.205, .575)), k(3.25, F(.255, .610)), k(3.42, F(.205, .575)), k(3.85, N(.250, .640), F(.140, .500, h='relax'), roll=.25, looky=-.2, brow=.35), k(4.3, roll=0), fade=.3)


@asset('HC-MOT-212', 'Áp tai vào vách nghe', era='ALL', who='HC-CHR-016', base='HC-MOT-010', vach=.27, ap=1.05, nghe=(2.6, 3.0),
       basis='nghe qua vách: rón tới, hai tay áp vách trước, đặt tai, mắt nhìn vào khoảng không, nín thở, giật mình rồi áp lại')
def ap_tai():
    return cu(5.4, k(0, DUNG, BUONG, chan((-.05,), (.055,))), k(.45, chan((-.05, 0, 18), (.120,)), rx=.028, lean=8), k(.70, N(.268, .720, .1, 'flat'), F(.268, .610, .1, 'flat'), lean=10, bend=8), k(1.05, yaw=-.55, roll=.85, rx=.055, lean=17, bend=7, neck=8, head=2, lookx=-.4, looky=.35, shrug=.5, lid=1.1),
              k(1.6, breath=.9), k(2.0, lookx=.3, looky=.45), k(2.40, lid=.6, brow=-.2, lookx=-.2), k(2.60, lid=1.5, brow=1., roll=.4, rx=.028, lean=9, shrug=1.1, mouth=.15), k(3.00, mouth=0, lid=1.2),
              k(3.40, roll=.9, rx=.056, lean=18, shrug=.5, brow=.4), k(3.8, lookx=-.5, looky=.5), k(4.2, sad=.6, lid=.7, smile=.2, breath=-.8), k(4.9, lid=.25), fade=.3)


@asset('HC-MOT-213', 'Gõ cửa, chần chừ', era='ALL', who='HC-CHR-002', base='HC-MOT-010', cua=.40, go=(2.75, 2.95, 3.35),
       basis='mang tin khó nói tới cửa: giơ tay gõ, dừng cách cửa một gang, hạ, vuốt áo, thở, gõ hai cái nhỏ, một cái nữa, lùi nửa bước')
def go_cua():
    return cu(5.6, k(0, DUNG, BUONG, chan((-.05,), (.055,))), k(.50, N(.330, .740, 0, 'fist'), lookx=.8, lean=4), k(.72, N(.362, .742)), k(1.00, N(.345, .730), brow=.4, sad=.5, lid=.9), k(1.45, N(.215, .600, 0, 'relax'), looky=-.6, head=9, lean=1, breath=-.6), k(1.75, N(.085, .620, 0, 'flat'), F(.145, .615, 0, 'flat')), k(2.05, N(.080, .500), F(.140, .505)),
              k(2.40, head=0, looky=.1, breath=1.5, shrug=.5, lean=-1), k(2.60, N(.310, .745, 0, 'fist'), lean=4), k(2.75, N(.385, .748)), k(2.84, N(.340, .745)), k(2.95, N(.385, .748)), k(3.05, N(.330, .744)), k(3.22, N(.325, .744)), k(3.35, N(.390, .750), shrug=.2, breath=-.5), k(3.46, N(.330, .740)),
              k(3.90, Nv(.020, -.240, 0, 'relax'), chan((-.130, 0, 0), (.055,)), rx=-.030, lean=0), k(4.15, chan(None, (-.030,)), rx=-.070), k(4.5, looky=-.5, head=8), k(4.95, looky=.05, head=0, lid=1.2, breath=1.), fade=.3)


@asset('HC-MOT-214', 'Nhòm qua khe', era='ALL', who='HC-CHR-043', base='HC-MOT-010', khe=(.30, .70), 
       basis='trẻ nhòm qua khe ván: khom người, một tay chống vách, một mắt ghé sát, mông chổng, đổi mắt, bị phát hiện thì ngồi thụp')
def nhom_khe():
    return cu(5.6, k(0, DUNG, BUONG, chan((-.05,), (.055,)), nb=-1), k(.35, yaw=-.40, lookx=-.8, brow=.2), k(.80, F(.318, .470, 0, 'flat'), N(.060, .420, 0, 'flat'), chan((-.110,), (.045,)), rx=-.045, ry=-.040, lean=34, bend=10, neck=0, head=-10, yaw=.50, lookx=.9, looky=0, shrug=.3), k(1.10, rx=-.030, lean=37, lid=.65, wry=.6, mouth=.05),
              k(1.8, breath=.7), k(2.10, roll=-.35, lean=39, brow=.4), k(2.75, roll=.35, wry=-.6, ry=-.060), k(3.30, lid=1.3, smile=.7, brow=.6, wry=0, mouth=.18), k(3.60, tnp=20, ry=-.045), k(4.05, mouth=.05), k(4.30, lid=1.5, brow=1., smile=0, head=-14, shrug=.9), k(4.60, N(.110, .260, 0, 'flat'), F(.180, .260, 0, 'flat'), chan((-.080, 0, 20), (.045,)), ry=-.320, rx=-.050, lean=22, bend=20, head=8, tnp=20, shrug=1., lid=.05, mouth=0, roll=0),
              k(5.05, yaw=-.30, lookx=-.7, lid=1.1), k(5.4, smile=.6), fade=.3, tre=.55)
