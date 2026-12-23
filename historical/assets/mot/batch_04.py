"""Chuyển động 065–089: việc và dáng riêng của phim Chiến Quốc và Trung cổ.

Cách dùng cho đạo diễn (số đo theo H, gốc ở đất giữa hai chân người diễn):
- Nền lặp dùng lâu được: 065 gõ chuông, 067 may, 069 xúc đất, 075 gác ngủ, 076 kéo đá, 080 tì bà, 084 trát vữa, 086 dệt.
  Muốn cả tốp cùng nhịp (076) thì đổi nền bằng lệnh 'base' ở cùng một giây; muốn lệch thì đặt thẳng ở `cast`.
- Dáng đi: 068 gánh hai đầu, 074 đi đường dài, 077 gánh rón rén, 082 cát lún. Riêng 074 tự mệt dần theo quãng đường trong một lệnh `move`
  (đi hết 4,5 H, chừng 1500 px, thì kiệt sức): cho một lệnh đi dài xuyên qua các cú cắt ngày đêm. Các dáng khác là thông số cố định, muốn mệt dần thì
  chồng HC-MOT-150 lên với `amp` .2 → 1; muốn đổi tâm trạng thì đổi nét mặt và chồng 041, 039, 040.
- Điểm chạm: 065 đầu vồ vượt quá tay xa: tay xa tới (.445, .68) và (.42, .455), giây .80 và 2.72 | 066 mặt chuông x = .335, giây .95 | 070 vách đất x = .37
  076 dây qua vai gần, chạy xuống hai tay (.40, .43) và (.475, .375) lúc dồn sức | 078 đi kèm mâm PRP-056 theo meta `canh`: tâm mâm x = +.42, cỡ .62, lật mặt (`flip`), sáu lượt đổi trạng thái bát và lồng bàn trùng lúc tay che; người mặc áo dài tay, không đeo đai dài kẻo đuôi đai chạm sàn khi quỳ | 084 vách x = .40 | 089 cột ngay sau lưng x = −.10, đầu cột cao .995.
- 067 quay mặt sang PHẢI thì tay xa là tay trái: kim nằm ở tay trái, đúng chi tiết của phim CQ-03. Quay sang trái là thành thuận tay phải.
- 072 bật cho cả đám ở lệch nhau .0–.2 giây thì buồn cười hơn là đúng cùng lúc.
"""
import math

from ...core.registry import asset
from .kit_dien import BET, F, Fv, N, NGOI, Nv, QUY, chan, cu, di, k, lap, run


# ================================================================ Chiến Quốc
@asset('HC-MOT-065', 'Gõ chuông hai điểm giữa và bên, thân xoay theo', era='CQ', who='HC-CHR-016', hit=.80, hit2=2.72,
       basis='chuông đồng Tăng Hầu Ất phát hai âm khi gõ giữa và gõ bên; chuông lớn gõ bằng vồ dài cầm hai tay')
def go_chuong():
    return lap(4.6, k(0, N(.130, .560, h='fist'), F(.255, .585, h='fist'), chan((-.085,), (.085,)), lean=2, bend=4, neck=5, head=0, yaw=.44, rx=0, ry=0, shrug=.1, roll=0, lookx=.45, looky=.2, lid=1, breath=0, nb=-1, fb=-1),
               k(.50, N(-.225, .590), F(-.095, .610), chan((-.085,), (.120, .055, -8)), lean=-14, bend=-3, rx=-.065, head=-3, yaw=.02, shrug=.45, breath=.9, looky=.25),      # xoay cả hông ra sau, nhấc chân trước lấy đà
               k(.80, N(.300, .640), F(.445, .680), chan((-.085, 0, 32), (.135,)), lean=18, bend=8, rx=.065, head=-7, yaw=.62, shrug=0, breath=0),
               k(.94, N(.195, .615), F(.335, .645), lean=8, rx=.030, yaw=.5), k(1.30, N(.120, .555), F(.245, .580), chan((-.085,), (.115,)), lean=1, bend=4, rx=.010, roll=.6, lid=.55, head=6),
               k(1.75, roll=.7, lid=.5), k(2.0, chan((-.125, .035, 10), (.115,)), roll=0, lid=1, yaw=.1, head=6, looky=-.2),
               k(2.42, N(-.225, .440), F(-.090, .470), chan((-.160,), (.115, .012, -12)), rx=-.075, lean=-9, bend=12, ry=-.045, shrug=.45, yaw=-.18, head=4, looky=-.35),        # lần hai hạ gối, vồ đi sát đất lên mép dưới
               k(2.72, N(.270, .420), F(.420, .455), chan((-.160, 0, 28), (.115,)), lean=25, bend=18, rx=.040, ry=-.060, yaw=.64, head=-3, shrug=0),
               k(2.86, N(.180, .440), F(.325, .470), lean=15, rx=.018), k(3.25, N(.120, .535), F(.245, .560), lean=3, bend=6, ry=-.008, roll=-.65, lid=.55, head=4, rx=0, yaw=.5),
               k(3.8, chan((-.125, .025, 12), (.115,)), roll=-.55), k(4.05, chan((-.085,), (.115, .02, 0)), yaw=.42, roll=0, lid=1), k(4.35, chan((-.085,), (.085,))))


@asset('HC-MOT-066', 'Áp tay lên chuông để nghe rung', era='CQ', who='HC-CHR-024', base='HC-MOT-010', hit=.95,
       basis='người lãng tai nghe đồng rung qua lòng bàn tay: áp tay, nhắm mắt, nín thở, đầu ngón cảm từng nhịp')
def ap_chuong():
    x = .335
    return cu(5.2, k(0, N(.12, .52, h='relax'), F(.16, .54, h='relax'), lean=2, bend=4, head=0, neck=6, lid=1, roll=0, breath=0, rx=0, looky=.1),
              k(.45, N(.24, .66, h='open'), F(.27, .72, h='open'), lean=4, rx=.010, looky=.2, head=-3),
              k(.95, N(x - .015, .640, h='flat'), F(x, .735, h='flat'), lean=11, bend=7, rx=.034, tnp=14), k(1.10, N(x - .020, .640), F(x - .005, .735)),
              k(1.30, N(x - .013, .640), F(x + .002, .735)), k(1.75, lid=.04, head=10, neck=12, roll=.55, breath=1.0, shrug=.15), k(2.1, breath=1.1),
              *run(2.1, 3.2, .055, nx=(x - .014, .0032), fx=(x + .001, .0032), roll=(.6, .05)), k(3.2, breath=1.1, head=11), k(3.45, breath=-.7, shrug=-.35, head=13, smile=.2),
              k(3.85, lid=.9, head=6, roll=.2, looky=-.1, breath=0), k(4.15, head=12, neck=11), k(4.4, head=5, neck=8, smile=.35), k(4.6, N(.27, .60), F(.29, .68, h='relax')),
              k(5.2, N(.14, .50, h='relax'), F(.17, .52), lean=2, bend=4, head=1, neck=6, roll=0, rx=0, shrug=0, tnp=0, smile=.1), fade=.4)


@asset('HC-MOT-067', 'May áo bằng tay trái, cắn chỉ', era='CQ', who='HC-CHR-026', hit=5.72,
       basis='đường kim đi ngược chiều vì thuận tay trái: đâm kim, rút chỉ hết tầm tay, ba mũi rồi đưa chỉ lên răng cắn')
def may_ao():
    keys = [k(0, NGOI, chan((.185,), (.240, 0, 14)), N(.125, .372, h='hold'), F(.185, .378, h='hold'), lean=8, bend=19, neck=9, head=14, looky=-.8, lookx=-.1, lid=.85, shrug=.1, roll=0, mouth=0, yaw=.36)]
    for i in range(3):
        t, w = i * 1.42, .012 * i
        keys += [k(t + .22, F(.172 - w, .352), shrug=.22, head=15), k(t + .36, F(.166 - w, .360), N(.122, .380)), k(t + .50, F(.190 - w, .392), shrug=.05),
                 k(t + .95, F(.345, .560 + .02 * i), lean=5, head=8, looky=-.45, lookx=.25, roll=.12), k(t + 1.04, F(.338, .552 + .02 * i)),
                 k(t + 1.38, F(.190 - w, .382), lean=8, head=14, looky=-.8, lookx=-.1, roll=0)]
    keys += [k(4.55, N(.115, .385), F(.180, .390)), k(5.15, N(.120, .500), F(.190, .610, .1), lean=7, bend=21, neck=13, head=17, looky=-.4, shrug=.35),
             k(5.45, N(.128, .515), F(.186, .632, .25), mouth=.22, head=18, yaw=.42), k(5.60, mouth=.03, brow=-.35, lid=.45),
             k(5.72, F(.262, .640, .1), yaw=.14, roll=-.45, head=12, shrug=.5), k(5.95, F(.270, .600), brow=0, lid=.95, yaw=.34, roll=0, mouth=0, shrug=.1),
             k(6.5, N(.120, .440), F(.215, .450), lean=4, bend=13, head=9, lid=.8, smile=.25), k(7.1, N(.128, .430), roll=.35, head=11), k(7.6, smile=0, roll=0)]
    return lap(8.0, *keys)


@asset('HC-MOT-068', 'Đi bộ đường dài gánh hai đầu, nhiều tâm trạng', era='CQ', who='HC-CHR-030',
       basis='đi gánh: bước ngắn nhún theo nhịp đòn, một tay vịn đầu đòn trước, tay kia đánh dài giữ nhịp')
def ganh_duong():
    return di(stride=.43, lift=.030, bounce=.026, crouch=.010, dip=.06, lean=5., bend=5., head=-3., arm=34., elbow=10., duty=.60, sway=.18, speed=.56,
              pose=dict(shrug=.30, nw=1., nx=.240, ny=.692, hn='fist', hf='relax', roll=-.28))


@asset('HC-MOT-069', 'Xúc đất, hất đất, chuyền sọt theo dây người', era='CQ', who='HC-CHR-020', hit=.72, trao=4.62,
       basis='đào kênh bằng mai và sọt: đạp mai, bẩy, hất lên bờ; đầy sọt thì cúi bê, đẩy lên tay người đứng trên bờ')
def xuc_dat():
    return lap(6.0, k(0, N(.150, .600, h='fist'), F(.275, .445, h='fist'), chan((-.105,), (.110,)), lean=12, bend=10, neck=4, head=6, rx=0, ry=-.015, yaw=.70, shrug=.2, looky=-.5, lid=1, roll=0, breath=0, nb=-1, fb=-1),
               k(.38, N(.185, .640), F(.285, .500), chan((-.105,), (.215, .115, 4)), lean=3, bend=6, ry=0, rx=-.012, shrug=.5, breath=.9),                                        # đặt chân lên vai mai
               k(.72, N(.255, .445), F(.375, .265), chan((-.105, 0, 22), (.240, .030, 4)), lean=34, bend=20, ry=-.055, rx=.045, shrug=.1, head=-2, breath=0),                       # dồn cả người đạp xuống
               k(1.02, N(.270, .415), F(.385, .235), chan((-.105, 0, 14), (.170,)), lean=37, bend=22, ry=-.075, rx=.020, brow=-.4),
               k(1.38, N(.090, .440), F(.260, .345), chan((-.105,), (.170,)), lean=22, bend=17, ry=-.060, rx=-.030),                                                                 # kéo cán về bụng để bẩy
               k(1.70, N(.165, .640), F(.400, .760), chan((-.105, 0, 24), (.170,)), lean=1, bend=-2, ry=.004, rx=.035, head=-10, looky=.55, brow=0, shrug=.55), k(1.82, N(.170, .655), F(.405, .785)),
               k(2.30, N(.130, .555), F(.270, .480), chan((-.105,), (.150,)), lean=8, bend=10, rx=.004, ry=-.010, head=4, looky=-.4, shrug=.1, breath=.7),
               k(2.70, N(.170, .570), F(.290, .545), lean=8), k(2.80, dict(hn='open', hf='open'), breath=0),
               k(3.30, N(.215, .225, h='hold'), F(.365, .195, h='hold'), lean=48, bend=26, ry=-.120, rx=-.030, head=-4, neck=6, looky=-.8), k(3.52, N(.212, .220), F(.362, .190), shrug=-.1),
               k(4.05, N(.095, .480), F(.290, .490), chan((-.105,), (.120,)), lean=-6, bend=4, ry=-.025, rx=-.010, head=2, shrug=.45, looky=-.1, brow=-.35, breath=.8),               # ôm sọt tựa vào bụng, thở
               k(4.32, N(.110, .470), F(.300, .475), ry=-.050, lean=-3), k(4.62, N(.270, .690), F(.455, .725), chan((-.105, 0, 28), (.150,)), lean=13, bend=2, ry=.006, rx=.055, head=-10, looky=.6, breath=0, shrug=.6),
               k(4.74, dict(hn='open', hf='open')), k(4.95, N(.275, .705), F(.460, .745), brow=0, smile=.2), k(5.40, N(.150, .560, h='relax'), F(.290, .500, h='relax'), chan((-.105,), (.120,)), lean=5, bend=7, rx=0, ry=-.010, head=2, looky=-.2, shrug=0, smile=0),
               k(5.75, dict(hn='fist', hf='fist')))


@asset('HC-MOT-070', 'Khắc vạch lên cán gỗ, ướm vào vách đất', era='CQ', who='HC-CHR-024', base='HC-MOT-010', hit=.62, cham=3.35,
       basis='lấy cán mai làm thước nước: khắc một vạch, ướm vào vách, hạ mắt ngang vạch để ngắm')
def khac_can():
    keys = [k(0, F(.190, .655, h='fist'), N(.170, .560, h='hold'), lean=3, bend=10, neck=9, head=11, looky=-.5, lookx=.1, lid=.9, shrug=.1, ry=0, rx=0, roll=0, yaw=.36, smile=0)]
    for i, t in enumerate((.40, .92, 1.48)):
        keys += [k(t, N(.168, .628), shrug=.35, bend=9), k(t + .22, N(.228, .585 - .004 * i), shrug=.05, bend=12, head=12, lid=.75), k(t + .34, N(.236, .610), lid=.95)]
    keys += [k(2.05, N(.215, .600), head=7), k(2.30, N(.205, .612, h='point'), head=5, roll=.25),
             k(2.85, F(.262, .690), N(.215, .540, h='relax'), chan((-.06,), (.13,)), lean=5, bend=5, rx=.012, roll=0, head=0),
             k(3.35, F(.352, .640), N(.330, .545, h='flat'), lean=14, bend=8, rx=.035, ry=-.030), k(3.50, F(.345, .640)),
             k(4.00, chan((-.09, 0, 26), (.13,)), ry=-.120, lean=17, bend=11, head=-7, neck=2, looky=0, lookx=.3, rx=.010), k(4.35, roll=.65, lid=.42, wry=-.5), k(4.95, roll=.55, lid=.45),
             k(5.25, lid=1, wry=0, roll=0, head=-3, smile=.35), k(5.6, F(.300, .650), N(.25, .55), chan((-.05,), (.08,)), ry=-.020, lean=6, bend=5, rx=.010),
             k(6.1, F(.19, .60), N(.12, .50, h='relax'), ry=0, lean=2, bend=4, head=0, neck=6, rx=0, smile=.1)]
    return cu(6.1, *keys, fade=.36)


@asset('HC-MOT-071', 'Đọc dò từng thẻ, ngón tay lướt không chạm', era='CQ', who='HC-CHR-025', base='HC-MOT-010', dung=3.55,
       basis='đọc thẻ tre treo theo cột dọc: ngón trỏ đi trước mắt nửa nhịp, giữ cách mặt thẻ, gặp chữ lạ thì tay quay ngược lên')
def do_the():
    keys = [k(0, F(.200, .680, h='point'), dict(nw=1., nx=-.060, ny=.480, nk=0., hn='fist'), lean=3, bend=2, neck=3, head=-7, looky=.55, lookx=.3, mouth=0, roll=0, lid=1.05, brow=.15, rx=0),
            k(.40, F(.292, .925), head=-15, neck=-1, looky=.9)]
    for c, t in enumerate((.55, 1.75)):
        x = .300 - .022 * c
        for i in range(4):
            keys += [k(t + i * .24, F(x, .905 - i * .062), looky=.75 - .27 * i, head=-13 + 3.4 * i, mouth=.13 if i % 2 else .02)]
        keys += [k(t + .98, F(x - .02, .800), looky=.4), k(t + 1.16, F(x - .022, .915), looky=.85, head=-13, neck=-1, mouth=0, rx=-.006 - .012 * c)]
    keys += [k(2.98, F(.262, .905), looky=.7), k(3.30, F(.262, .815), looky=.3, head=-7), k(3.55, F(.262, .770), looky=.15, head=-4, mouth=.10), k(3.66, F(.255, .795), lid=1.3, brow=.75, mouth=.16),
             k(4.05, F(.262, .815), lean=10, bend=7, neck=9, rx=.016, head=-7, lookx=.45, looky=.4, tnp=16), k(4.55, F(.258, .800), roll=-.45, brow=-.2, lid=.85, mouth=.04),
             k(5.05, F(.215, .720, h='relax'), roll=-.2, lean=7), k(5.6, F(.12, .52), lean=3, bend=3, neck=6, head=0, looky=.1, lookx=.1, lid=1, roll=0, brow=0, rx=0, tnp=0)]
    return cu(5.6, *keys, fade=.34)


@asset('HC-MOT-072', 'Đám đông giả vờ không quan tâm rồi cùng ngoái lại', era='CQ', who='HC-CHR-020', base='HC-MOT-010', ngoai=2.05,
       basis='phép hài đám đông: ngó trời huýt sáo, nhún gót, rồi cái đầu quay phắt trước khi thân kịp quay')
def gia_vo():
    keys = [k(0, N(-.075, .470, h='fist'), F(-.045, .480, h='fist'), lean=-2, bend=-1, neck=4, head=-6, yaw=.36, looky=.3, lookx=0, mouth=0, smile=0, roll=0, rx=0, ry=0, shrug=.1, lid=1, brow=0, nb=-1)]
    for i in range(3):
        t = .30 + i * .52
        keys += [k(t, dict(tnp=22, tfp=22), ry=.022, head=-15, looky=.8, mouth=.14, smile=-1, roll=.30 if i % 2 else -.30, brow=.35), k(t + .24, dict(tnp=0, tfp=0), ry=0, mouth=.10, lookx=.3 if i % 2 else -.3)]
    keys += [k(1.86, lookx=-1, looky=.35, head=-9, mouth=.10, roll=0), k(1.94, yaw=.10), k(2.05, yaw=-.95, head=3, neck=10, lean=-6, rx=-.018, lookx=.6, looky=0, mouth=0, smile=0, lid=1.32, brow=.75, shrug=.7),
             k(2.18, yaw=-.86, lean=-4.5), k(2.95, lid=1.28, lookx=.75, shrug=.55), k(3.05, lid=.1), k(3.13, lid=1.2),
             k(3.30, yaw=.55, head=-13, neck=4, lean=0, rx=.010, lookx=0, looky=.75, shrug=.15, mouth=.14, smile=-1, brow=.4, lid=.95), k(3.42, dict(tnp=20, tfp=20), yaw=.40, ry=.018),
             k(3.70, dict(tnp=0, tfp=0), ry=0, roll=.25), k(4.05, lookx=-.8, looky=.4), k(4.6, lookx=0, head=0, neck=6, roll=0, mouth=0, smile=0, brow=0, yaw=.36, lean=1, rx=0, looky=0)]
    return cu(4.6, *keys, fade=.22)


@asset('HC-MOT-073', 'Cãi nhau chỉ tay, bước lên bước xuống nhịp đôi', era='CQ', who='HC-CHR-021', hit=.42,
       basis='cãi nhau kiểu dân dã: tiến hai nhịp chỉ mặt, lùi hai nhịp dang tay kêu trời; hai người lệch nửa vòng thì thành nhịp đôi')
def cai_nhau():
    return lap(3.6, k(0, Fv(.120, -.040, .2, 'point'), Nv(-.075, -.180, 0, 'fist'), chan((-.07,), (.055, .03, -6)), rx=0, lean=2, bend=3, neck=5, head=-3, shrug=.4, brow=-.7, lid=.95, mouth=.15, roll=0, yaw=.44, smile=-.3, looky=0),
               k(.22, chan((-.07, 0, 16), (.135,)), rx=.055, lean=7), k(.42, Fv(.292, -.010), lean=13, bend=6, head=-6, rx=.075, mouth=.55, shrug=.2), k(.60, Fv(.215, -.035), lean=9, mouth=.12),
               k(.80, chan((.000,), (.135,)), rx=.100), k(.92, Fv(.298, .020), lean=15, bend=8, head=-8, mouth=.60, rx=.110), k(1.10, Fv(.235, -.020), lean=11, mouth=.15), k(1.30, Fv(.270, .000), mouth=.35),
               k(1.62, Fv(.150, -.070, 0, 'open'), Nv(-.120, -.150, 0, 'open'), chan((-.030, .03, 0), (.135, 0, 0)), rx=.050, lean=-1, bend=2, mouth=.05, head=0),
               k(1.80, chan((-.115,), (.100, .025, -8)), rx=-.010), k(2.02, Fv(.205, .030), Nv(-.190, -.045), chan((-.115,), (.045,)), rx=-.030, lean=-9, bend=-5, head=-13, looky=.55, shrug=.95, brow=.5, mouth=.60, roll=.35),
               k(2.35, Fv(.190, -.020), Nv(-.175, -.085), shrug=.55, mouth=.25), k(2.55, Fv(.215, .040), Nv(-.200, -.035), shrug=1., mouth=.60, roll=-.35, head=-14), k(2.95, Fv(.160, -.060), Nv(-.120, -.150, 0, 'fist'), shrug=.3, mouth=.08, lean=-3, head=-4, roll=0, looky=.1, brow=-.4),
               k(3.25, Fv(.115, -.030, .2, 'point'), rx=-.012, shrug=.5, bend=5, head=1, brow=-.75, looky=0, breath=1.), k(3.45, chan((-.07,), (.055,)), breath=0))


@asset('HC-MOT-074', 'Đi bộ xuyên ngày đêm, dáng mệt dần mà nhịp không đổi', era='CQ', who='HC-CHR-030',
       basis='chuyện Mặc Tử đi mười ngày mười đêm: bước dài đều, tay giữ quai gói trước ngực; người gập dần, tay hết đánh, chân hết nhấc mà độ dài bước không đổi')
def di_ngay_dem():
    return di(stride=.55, lift=.050, bounce=.012, crouch=.004, lean=3., bend=2., head=-3., arm=26., elbow=26., duty=.62, sway=.0, speed=.50,
              pose=dict(nw=1., nx=.110, ny=.620, nk=.05, nb=-1., hn='fist', shrug=.10, looky=.05, brow=-.1, neck=4., lid=1.),
              cuoi=(4.5, dict(lift=.013, bounce=.020, crouch=.030, lean=17., bend=17., head=15., arm=5., elbow=6., sway=.16, pose=dict(nx=.150, ny=.530, shrug=-.35, looky=-.65, brow=.25, neck=17., lid=.62))))


@asset('HC-MOT-075', 'Đứng gác ngủ gật rồi giật mình', era='CQ', who='HC-CHR-021', giat=4.62,
       basis='ngủ đứng: hai tay bám cán gậy chống đất, người trôi dần về trước cho tới khi cổ rơi thì tỉnh')
def gac_ngu():
    return lap(8.4, tre=1.7, *[k(0, N(.150, .560, h='fist'), F(.158, .640, h='fist'), chan((-.06,), (.05,)), lean=3, bend=5, neck=7, head=5, lid=.55, brow=.1, rx=0, ry=0, shrug=0, yaw=.36, lookx=0, roll=0, mouth=0, breath=0, fb=-1),
               k(.6, lid=.30, head=8), k(.8, lid=.62, brow=.4, head=4), k(1.4, lid=.0, brow=0, head=10, shrug=-.4, neck=10), k(2.1, breath=1.2, lean=5, rx=.010), k(2.9, breath=-.6, lean=7, bend=11, head=15, mouth=.12, roll=.2),
               k(3.7, N(.150, .545), F(.158, .625), breath=1.1, lean=10, rx=.034, head=19, neck=13), k(4.45, chan((-.06, 0, 18), (.05,)), N(.150, .520), F(.158, .600), lean=17, bend=17, rx=.062, head=27, neck=19, lid=0., ry=-.016, mouth=.2, roll=.45, breath=-.4),
               k(4.62, chan((-.06,), (.05,)), N(.150, .585), F(.158, .665), lean=-5, bend=-3, rx=-.022, head=-10, neck=1, lid=1.35, brow=1., ry=.006, shrug=.95, mouth=.34, roll=0, breath=1.4),
               k(4.80, lean=-2, rx=-.012, head=-5), k(5.15, yaw=.85, lookx=.7, mouth=.05, shrug=.6), k(5.55, yaw=-.55, lookx=.5, lid=1.25), k(5.95, yaw=.36, lookx=0, brow=.2, lid=1.05, shrug=.3),
               k(6.4, lean=-3, bend=-4, neck=3, head=-4, shrug=.05, smile=-.25, breath=.6, lid=1.), k(7.3, lid=.95), k(7.7, lid=.50, smile=0, head=2), k(7.9, lid=.8)])


# ================================================================ Trung cổ
@asset('HC-MOT-076', 'Kéo khối đá trên con lăn, tốp mười người', era='MED', who='HC-CHR-002', hit=1.05,
       basis='kéo đá thành Tây Đô bằng bi đá: dây vắt vai, lấy đà theo tiếng hò, dồn cả người, nhích nửa bước')
def keo_da():
    return lap(3.4, k(0, N(.235, .525, h='fist'), F(.330, .475, h='fist'), chan((-.250, 0, 14), (.080,)), rx=0, ry=-.045, lean=20, bend=8, neck=2, head=-5, shrug=.2, brow=-.2, lid=.95, mouth=.05, breath=0, yaw=.62, smile=-.1, nb=-1, fb=-1),
               k(.48, N(.150, .560), F(.255, .515), chan((-.250,), (.080, 0, -8)), lean=5, rx=-.060, bend=12, ry=-.040, breath=1.4, shrug=.8, mouth=.40, head=-10), k(.62, mouth=.5),          # ngả người ra sau hít đầy hơi, dây chùng
               k(1.05, N(.400, .430), F(.475, .375), chan((-.250, 0, 46), (.080,)), rx=.095, ry=-.105, lean=50, bend=8, head=-20, shrug=.9, brow=-.95, lid=.35, mouth=.18, breath=-.5, smile=-.7),   # đổ cả người về trước, chân sau duỗi hết
               *run(1.15, 1.95, .07, roll=(0., .14), breath=(-.4, .4), head=(-21., 1.4)), k(1.60, N(.412, .418), F(.487, .363), rx=.108, lean=52, ry=-.112), k(2.0, rx=.118, lean=53, mouth=.12, head=-24),
               k(2.35, N(.290, .500), F(.385, .450), chan((-.190, .045, 20), (.080,)), rx=.045, lean=32, ry=-.060, brow=-.4, lid=.8, mouth=.38, shrug=.3, smile=-.1, head=-6),
               k(2.60, chan((-.140, 0, 10), (.080,)), rx=.015, lean=24, breath=.8), k(2.95, chan((-.195, .02, 14), (.080,)), rx=.004, lean=20, breath=-.9, shrug=-.1, mouth=.25, head=4), k(3.2, chan((-.250, 0, 14), (.080,)), mouth=.08, head=-3))


@asset('HC-MOT-077', 'Gánh hũ cốt rón rén qua ruộng đêm', era='MED', who='HC-CHR-024',
       basis='gánh vật thiêng trong đêm: đòn không được kêu, tay trước đỡ quang cho khỏi lắc, đặt mũi chân trước')
def ganh_ron_ren():
    return di(stride=.30, lift=.070, bounce=.004, crouch=.040, lean=9., bend=11., head=-3., arm=0., elbow=0., duty=.70, toe=17., sway=.05, speed=.20,
              pose=dict(shrug=.6, nw=1., nx=.235, ny=.715, hn='fist', fw=1., fx=.300, fy=.560, hf='flat', lookx=.55, looky=-.25, roll=-.2, brow=.15))


def mam_078(moc):
    """Mâm PRP-056 đi kèm 078, lật trạng thái đúng lúc tay che: (từ giây, tới giây, lồng bàn, bát nào đã úp). Tâm mâm cách gối .42 chiều cao người."""
    return tuple(('HC-PRP-056', .42, dict(z=-5, scale=.62, flip=True, t0=a, t1=b, long_=lb, up=up, com=(0,) * 5, dua=5, hoi=False)) for a, b, lb, up in moc)


@asset('HC-MOT-078', 'Bày mâm, úp bát, đậy lồng bàn', era='MED', who='HC-CHR-080', base='HC-MOT-008', hit=4.05, day=5.72,
       canh=mam_078(((None, .78, 'dung', (0, 2)), (.78, 2.62, 'dung', (0, 2, 3)), (2.62, 4.05, 'dung', (0, 1, 2, 3)), (4.05, 4.98, 'dung', (0, 1, 2, 3, 4)), (4.98, 5.72, 'nhac', (0, 1, 2, 3, 4)), (5.72, None, 'day', (0, 1, 2, 3, 4)))),
       basis='dọn cơm mâm thấp cho năm người: úp từng cái bát, cái thứ hai lau mép rồi mới úp, cái cuối cầm lên nhìn một lúc; với lồng bàn dựng sau hông đậy lại rồi đặt tay lên')
def bay_mam():
    return cu(7.6, k(0, N(.120, .170, h='relax'), F(.300, .200, h='relax'), lean=9, bend=9, neck=9, head=9, looky=-.7, lookx=.3, roll=0, shrug=0, lid=.9, brow=0, yaw=.40, rx=0, sad=0, breath=0, nb=-1, fb=-1),
              k(.40, F(.415, .140, h='hold'), lean=24, bend=15, head=7), k(.62, F(.440, .185)), k(.78, F(.452, .165, h='flat'), roll=.15), k(.95, F(.433, .142)), k(1.20, F(.400, .220, h='relax'), lean=14, bend=11, roll=0),   # một: lật úp gọn
              k(1.45, N(.285, .185, h='hold'), F(.345, .200, h='flat'), lean=19, bend=15, head=12), *[k(1.62 + .15 * i, F(.325 + .026 * math.cos(i * 1.57), .200 + .012 * math.sin(i * 1.57)), roll=.10 * (-1) ** i) for i in range(6)],      # hai: tay giữ, tay lau mép
              k(2.46, F(.385, .270, h='relax'), N(.300, .200), head=9), k(2.62, N(.340, .210, h='flat')), k(2.80, N(.327, .188)),
              k(3.10, N(.272, .150, h='hold'), F(.330, .235, h='relax'), lean=12, bend=14, head=14), k(3.40, lookx=.1, sad=.55, brow=.2, lid=.7, breath=.8, lean=9), k(3.82, breath=-.4), k(4.05, N(.300, .165, h='flat')), k(4.25, N(.289, .150), lid=.5),      # ba: cái bát cuối, chần chừ
              k(4.68, N(-.085, .262, h='hold'), F(.165, .305, h='hold'), lean=-3, bend=6, yaw=.10, lookx=-.4, looky=-.4, head=7, sad=.2, lid=.95), k(4.82, N(-.090, .252), F(.158, .296), lean=-5), k(5.12, N(.215, .385), F(.410, .505), lean=-4, bend=0, yaw=.42, lookx=.3, looky=-.3, head=3, shrug=.55, breath=.8),   # nhấc bổng lồng bàn
              k(5.45, N(.212, .372), F(.408, .490)), k(5.80, N(.205, .165), F(.415, .302), lean=16, bend=12, head=9, looky=-.75, shrug=0, breath=0), k(5.95, N(.205, .172), F(.415, .306), dict(hn='open')),
              k(6.40, N(.330, .300, h='flat'), F(.300, .225, h='relax'), lean=13, bend=12, sad=.5), k(6.75, N(.330, .292), lid=.4, head=14, breath=.7), k(7.6, N(.300, .250, h='relax'), F(.260, .210), lean=8, bend=8, head=8, neck=7, lid=.9, sad=.2, breath=0), fade=.36)


@asset('HC-MOT-079', 'Ăn vội rồi khựng lại, ăn chậm dần', era='MED', who='HC-CHR-010', base='HC-MOT-008', khung=2.55,
       basis='người đói lâu và: bát áp cằm, đũa lùa liên tục; vị quen làm hàm ngừng nhai trước, rồi tay mới hạ')
def an_voi():
    bat = Fv(.122, -.012, .26, 'hold')
    keys = [k(0, Fv(.120, -.120, .1, 'hold'), Nv(.110, -.150, 0, 'hold'), lean=8, bend=15, neck=9, head=9, looky=-.7, lid=.9, mouth=0, shrug=.2, brow=0, sad=0, roll=0, smile=0, tear=0),
            k(.28, bat, Nv(.170, .030, .30), lean=13, bend=19, head=14, mouth=.35, shrug=.55)]
    for i in range(6):
        t = .40 + i * .33
        keys += [k(t, Nv(.150, .036, .32), mouth=.50, head=15), k(t + .13, Nv(.182, .004, .28), mouth=.12, head=12), k(t + .22, mouth=.26)]
    keys += [k(2.42, Nv(.150, .034, .32), mouth=.45), k(2.55, Nv(.172, .018, .28), mouth=.08, lid=1.3, brow=.55, head=7, neck=6, shrug=.75, breath=.9), k(3.15, lid=1.25, looky=-.45, breath=1.),
             k(3.45, lid=.1), k(3.55, lid=.95, sad=.6, brow=.15), k(3.85, mouth=.10, smile=-.2), k(4.10, mouth=0), k(4.45, mouth=.10), k(4.70, mouth=0, shrug=.15, breath=0),
             k(4.90, Fv(.125, -.085, .1), Nv(.170, -.045, .1), lean=7, bend=14, head=11, looky=-.75, sad=.9, tear=.25), k(5.60, Nv(.160, -.055, .1)), k(6.0, Fv(.120, -.020, .22), Nv(.152, .032, .32), mouth=.26, head=13, tear=.45),
             k(6.35, Nv(.170, .010, .25), mouth=.02), k(6.65, mouth=.10, smile=-.45), k(6.95, mouth=0, shrug=.45), k(7.25, mouth=.09, shrug=.1), k(7.6, Fv(.120, -.110), Nv(.120, -.140), mouth=0, head=9, tear=.3)]
    return cu(7.9, *keys, k(7.9, lean=6, bend=9), fade=.30)


@asset('HC-MOT-080', 'Đàn tì bà, gảy mạnh, dừng, nghiêng tai', era='MED', who='HC-CHR-024', hit=.98, dung=4.05,
       basis='nhà sư mù đàn biwa: phím ở tay trái, miếng gảy lớn quét xuống cả bốn dây, chặn dây bằng cạnh bàn tay rồi nghe đêm')
def ty_ba():
    keys = [k(0, QUY, N(.150, .235, h='hold'), F(.272, .430, h='hold'), lean=3, bend=7, neck=6, head=6, rx=0, lid=.05, brow=0, shrug=.1, roll=0, yaw=.30, mouth=0, breath=0)]
    for t, manh in ((.98, 1.), (1.42, .55), (1.70, .55), (2.22, 1.), (2.62, .6), (2.84, .6), (3.06, .7), (3.50, 1.2)):
        keys += [k(t - .20, N(.118 - .02 * manh, .275 + .10 * manh), shrug=.10 + .4 * manh, lean=3 - 4 * manh, head=6 - 7 * manh), k(t, N(.190, .165), lean=6 + 5 * manh, bend=8 + 4 * manh, head=8 + 7 * manh, shrug=0, roll=.18 * (1 if t < 2.3 else -1))]
    keys += [k(.40, F(.262, .405)), k(1.30, F(.262, .405)), k(1.56, F(.280, .455)), k(2.10, F(.266, .415)), k(2.55, F(.284, .462)), k(3.2, F(.258, .392)), k(3.80, F(.272, .430)),
             k(4.05, N(.168, .262, h='flat'), lean=6, bend=9, head=8, brow=.3, shrug=.55, breath=1.), k(4.40, roll=-1.1, yaw=.55, head=4, lean=9, neck=9), k(5.4, roll=-1.2, breath=1.1, brow=.45), k(6.1, roll=-.9, lean=8, breath=-.5, shrug=0),
             k(6.7, N(.150, .235, h='hold'), lean=3, bend=7, neck=6, head=6, roll=0, yaw=.30, brow=0, breath=0)]
    return lap(7.4, *keys)


@asset('HC-MOT-081', 'Lật sách, ngửi sách, lướt ngón cái theo mép', era='MED', who='HC-CHR-002', base='HC-MOT-010', ngui=2.75, mep=4.1,
       basis='chọn sách bằng tay và mũi: sờn, thâm, dính mỡ là sách có người đọc')
def ngui_sach():
    sach = dict(Fv(.170, -.110, .05, 'flat'))
    return cu(6.6, k(0, sach, Nv(.150, -.130, 0, 'relax'), lean=2, bend=8, neck=8, head=9, looky=-.6, lookx=.15, lid=.95, roll=0, shrug=0, breath=0, brow=0, smile=0, mouth=0),
              k(.35, Nv(.232, -.060, 0, 'hold')), k(.62, Nv(.165, -.030), head=8), k(.85, Nv(.105, -.095), dict(hn='flat')),                       # lật bìa
              k(1.12, Nv(.225, -.075, 0, 'hold'), lookx=.35), k(1.32, Nv(.165, -.040), lookx=0), k(1.48, Nv(.120, -.095)), k(1.66, Nv(.225, -.075), lookx=.35), k(1.84, Nv(.165, -.045), lookx=0), k(2.0, Nv(.130, -.095)),
              k(2.15, wry=.5, head=6, roll=-.3), k(2.75, Fv(.138, .055, .30), Nv(.120, .010, .25, 'flat'), lean=5, bend=11, neck=12, head=9, lid=.05, breath=1.6, shrug=.45, wry=0, roll=0), k(3.05, breath=1.8, head=6),
              k(3.35, Fv(.150, -.020, .18), Nv(.150, -.050, .1), breath=-.4, shrug=-.2, lid=.8, brow=.35, smile=.25, head=4, bend=8, neck=8),
              k(3.75, Fv(.185, -.060), Nv(.232, .005, 0, 'point'), looky=-.35, head=5, brow=.1), k(4.10, Nv(.236, -.020)), k(4.95, Nv(.226, -.160), looky=-.75, head=11, lid=.75), k(5.10, Nv(.222, -.150)),
              k(5.35, Nv(.18, -.13, 0, 'relax'), head=3, neck=5, smile=.45), k(5.6, head=13, neck=11), k(5.85, head=5, neck=7), k(6.6, Fv(.15, -.13), Nv(.13, -.15), lean=2, bend=4, head=1, neck=6, smile=.1, lid=1, looky=-.1, breath=0, shrug=0), fade=.34)


@asset('HC-MOT-082', 'Đi trên cát lún kiệt sức, năm mức mệt', era='MED', who='HC-CHR-002',
       basis='đi cát mềm: bàn chân lún, gối không duỗi hết, tay chống đùi đẩy người lên; chồng HC-MOT-150 với amp .2 đến 1 cho năm mức')
def di_cat():
    return di(stride=.34, lift=.046, bounce=.022, crouch=.050, dip=.12, lean=19., bend=17., head=2., arm=10., elbow=4., duty=.72, sway=.45, speed=.20,
              pose=dict(shrug=-.35, nw=1., nx=.128, ny=.352, hn='flat', hf='relax', lid=.60, looky=-.5, neck=10., mouth=.14, brow=.05, sad=.3))


@asset('HC-MOT-083', 'Chia nước bằng nắp bầu, uống từng giọt', era='MED', who='HC-CHR-020', base='HC-MOT-009', rot=1.15, uong=3.3,
       basis='khẩu phần nước trên sa mạc: rót đúng miệng nắp, bưng hai tay, ngậm rất lâu mới nuốt, dốc nắp lấy giọt cuối')
def chia_nuoc():
    return cu(7.6, k(0, Fv(.080, -.100, .1, 'hold'), Nv(.165, -.130, 0, 'hold'), lean=6, bend=16, neck=8, head=9, looky=-.65, lookx=.2, lid=1, mouth=0, breath=0, shrug=.1, roll=0, smile=0, brow=0),
              k(.55, Nv(.185, -.110)), k(.90, Fv(.130, -.010, .15), shrug=.4, breath=.8), k(1.15, Fv(.158, -.028, .1), roll=.35, head=11, lid=.8), k(1.75, Fv(.160, -.022, .1), breath=1.), k(1.90, Fv(.120, -.040, .15), roll=0, shrug=.2),
              k(2.30, Fv(.150, -.120, 0, 'flat'), Nv(.180, -.095), breath=-.2, head=10), k(2.75, Fv(.155, -.060, .12), Nv(.170, -.030, .15), head=8, looky=-.5),
              k(3.30, Fv(.138, .030, .28), Nv(.150, .032, .32), lean=0, bend=8, neck=2, head=-9, lid=.30, mouth=.18, shrug=.45), k(3.65, Nv(.146, .048, .34), head=-15, lid=.05, mouth=.10),
              k(3.95, Fv(.150, -.060, .1), Nv(.165, -.020, .15), mouth=0, head=-6, neck=4, shrug=.1, smile=-.1), k(4.9, lid=.03, breath=.9, head=-4), k(5.15, head=3, neck=9, shrug=.4), k(5.35, head=-3, neck=4, shrug=-.3, breath=-.6, smile=.3),
              k(5.65, Nv(.180, -.050), lid=.9, looky=-.4, head=6, neck=7), k(5.90, Nv(.172, -.030), wry=.5, roll=.3), k(6.20, Nv(.146, .052, .36), head=-19, neck=-3, mouth=.30, lid=.8, looky=.5, wry=0, roll=0, smile=0), k(6.55, Nv(.144, .066, .36), tnp=0),
              k(6.85, Nv(.165, -.050, .1), mouth=0, head=3, neck=7, looky=-.4, lid=.85, shrug=-.1), k(7.6, Fv(.10, -.13), Nv(.15, -.14), lean=6, bend=16, neck=7, head=6, breath=0), fade=.36)


@asset('HC-MOT-084', 'Trát vữa, miết phẳng, tay trẻ in lên', era='MED', who='HC-CHR-029', hit=1.05, in_tay=5.35,
       basis='trát vách bịt cửa hang kinh: xúc vữa từ bàn xoa, quệt cung từ dưới lên, miết ngang bằng tay; trẻ in tay vào chỗ vữa cuối cùng')
def trat_vua():
    keys = [k(0, N(.190, .545, h='flat'), F(.170, .585, h='hold'), chan((-.080,), (.100,)), lean=4, bend=8, neck=8, head=9, looky=-.45, lookx=.2, rx=0, ry=-.004, shrug=.1, roll=0, lid=1, breath=0, yaw=.44)]
    for i, (y0, y1) in enumerate(((.470, .930), (.560, .960))):
        t = i * 1.85
        keys += [k(t + .30, F(.215, .575), N(.188, .540)), k(t + .62, F(.255, .600), shrug=.2), k(t + 1.05, F(.372, y0), chan((-.080, 0, 18), (.100,)), lean=15, bend=10, rx=.030, ry=-.040, looky=-.3, head=6),
                 k(t + 1.42, F(.385, .5 * (y0 + y1)), looky=.1, head=0), k(t + 1.72, F(.340, y1), chan((-.080, 0, 28), (.100,)), lean=7, bend=0, rx=.030, ry=.006, looky=.6, head=-10, breath=.5),
                 k(t + 2.02, F(.200, .640), chan((-.080,), (.100,)), lean=4, bend=7, rx=.004, ry=-.004, looky=-.4, head=8, breath=0)]
    keys += [k(3.90, F(.350, .800, h='flat'), lean=12, rx=.026, looky=.3, head=-3), k(4.20, F(.372, .790), roll=.15), k(4.55, F(.345, .730), looky=.1), k(4.85, F(.374, .720), roll=-.15), k(5.10, F(.330, .640), lean=9, roll=0),
             k(5.35, F(.378, .630), lean=15, rx=.036, head=4, looky=-.05, lid=.8), k(5.95, F(.380, .630), breath=.9, roll=.45, smile=.2), k(6.25, F(.320, .620), lean=8, breath=-.3), k(6.6, F(.20, .59, h='hold'), smile=0, roll=0, rx=0, ry=-.004)]
    return lap(7.2, *keys)


@asset('HC-MOT-085', 'Khắc chữ lên vỏ cây, ấn mạnh, thổi vụn', era='MED', who='HC-CHR-017', base='HC-MOT-005', hit=.45, thoi=4.25,
       basis='thư vỏ bạch dương Novgorod: que xương ấn thành rãnh chứ không viết mực, cả vai dồn vào nét, thổi vụn rồi nghiêng ra sáng')
def khac_vo_cay():
    keys = [k(0, F(.262, .448, h='flat'), N(.232, .470, h='fist'), lean=13, bend=17, neck=9, head=15, looky=-.8, lookx=.1, shrug=.3, lid=.8, roll=0, brow=-.2, breath=0, mouth=0, smile=0)]
    x = .222
    for i, (dx, dy) in enumerate(((.004, -.018), (.026, .002), (.008, -.018), (.024, .010), (.006, -.020), (.022, .002))):
        t = .30 + i * .52
        keys += [k(t, N(x, .474), shrug=.62, lean=12), k(t + .15, N(x, .452), shrug=.15, lean=16, lid=.6), k(t + .36, N(x + dx, .452 + dy * .4), shrug=.05, lean=18, brow=-.55, head=17), k(t + .44, N(x + dx, .472), shrug=.35, brow=-.2, lid=.8, lean=14)]
        x += .012
    keys += [k(3.55, N(.250, .500, h='hold'), F(.235, .500, h='hold'), lean=8, bend=12, head=8, shrug=.1), k(3.95, F(.325, .600), N(.250, .540), lean=5, bend=9, head=5, breath=1.4, shrug=.5),
             k(4.25, F(.328, .612), mouth=.24, smile=-1, head=10, neck=13, breath=-.3, shrug=0, lid=.4, brow=-.2), k(4.70, F(.342, .628), mouth=.20, breath=-.9), k(4.85, mouth=0, smile=0, lid=1),
             k(5.25, F(.350, .660), head=-2, neck=6, roll=.5, looky=.1, breath=0, brow=.1), k(5.85, F(.345, .645), roll=-.4, lid=.8), k(6.5, F(.27, .455, h='flat'), N(.25, .455, h='flat'), lean=8, bend=10, head=3, roll=0, looky=-.4, neck=6, brow=0)]
    return cu(6.5, *keys, fade=.32)


@asset('HC-MOT-086', 'Dệt đai trên khung nhỏ, tay thoăn thoắt', era='MED', who='HC-CHR-012',
       basis='dệt đai hẹp bằng thẻ: thoi bay từ tay này sang tay kia, dập sợi hai cái, đầu gật theo nhịp dập')
def det_dai():
    keys = [k(0, NGOI, N(.180, .455, h='hold'), F(.262, .470, h='hold'), lean=7, bend=10, neck=7, head=9, looky=-.65, lookx=0, shrug=.1, roll=0, lid=.85, yaw=.36)]
    for i in range(4):
        t, dao = i * .66, i % 2
        keys += [k(t + .12, N(.120 if not dao else .205, .505 if not dao else .470), F(.250 if not dao else .335, .465 if not dao else .520), lookx=-.45 if not dao else .45, roll=-.12 if not dao else .12),
                 k(t + .26, N(.212, .452), F(.232, .452), lookx=0, roll=0), k(t + .36, N(.160, .500), F(.215, .520), shrug=.28, lean=5), k(t + .46, N(.196, .432), F(.250, .438), shrug=0, lean=9, head=13),
                 k(t + .53, N(.190, .458), F(.244, .464), head=10), k(t + .60, N(.198, .434), F(.252, .440), head=12)]
    keys += [k(2.80, N(.165, .470), F(.300, .480), lean=6, head=7), k(3.05, N(.235, .468, h='flat'), F(.300, .480), looky=-.5, roll=.3), k(3.30, N(.160, .470), roll=.2), k(3.5, dict(hn='hold'), roll=0)]
    return lap(3.6, *keys)


@asset('HC-MOT-087', 'Tập đi đứng giả bệnh, sai rồi sửa, không giễu', era='MED', who='HC-CHR-010', base='HC-MOT-010', bi_nhac=2.75,
       basis='lần đầu diễn quá lố, bị nhìn thì đứng thẳng lại, lần sau chỉ còn những điều rất nhỏ: nhìn chân trước khi bước, thử bằng mu tay')
def gia_benh():
    return cu(8.6, k(0, Fv(.10, -.16, 0, 'relax'), Nv(.02, -.20, 0, 'relax'), chan((-.05,), (.055,)), rx=0, ry=0, lean=2, bend=4, neck=6, head=0, shrug=0, roll=0, lid=1, brow=0, sad=0, mouth=0, yaw=.36, lookx=0, looky=0, smile=0),
              k(.45, Fv(.215, -.080), Nv(.130, -.100), chan((-.05, .04, 0), (.055,)), lean=20, bend=26, ry=-.050, roll=1.3, head=12, mouth=.45, lid=.45, sad=.9, shrug=.9, wry=.8),
              k(.80, chan((.02, 0, 0), (.055, 0, 20)), Fv(.240, -.040), Nv(.110, -.140), rx=.045, ry=-.075, roll=-1.2), k(1.20, chan((.02,), (.13, .05, 10)), Fv(.205, -.100), Nv(.150, -.080), rx=.060, ry=-.035, roll=1.2),
              k(1.55, chan((.02, 0, 22), (.17,)), Fv(.245, -.030), rx=.110, ry=-.080, roll=-1.3, mouth=.6), k(2.20, Fv(.215, -.080), roll=1.1, mouth=.5, rx=.105),
              k(2.62, lookx=.8, lid=1.1, roll=.4), k(2.75, yaw=.60, mouth=.05, sad=.2, wry=0, shrug=.6, head=2, lid=1.25, brow=.5), k(3.35, lid=1.2),                         # bị nhìn
              k(3.75, Fv(.06, -.20), Nv(.01, -.21), chan((.03,), (.12,)), lean=1, bend=2, ry=0, roll=0, head=2, neck=6, shrug=-.2, brow=0, lid=1, mouth=0, smile=-.2, rx=.080), k(4.2, breath=1.2), k(4.55, breath=-.3, yaw=.36, lookx=0),
              k(5.0, looky=-.9, head=11, neck=11, lid=.7), k(5.55, chan((.03, 0, 12), (.150, .022, 0)), rx=.085), k(6.0, chan((.03, 0, 6), (.165,)), rx=.098, looky=-.9),        # nhìn chân rồi mới đặt
              k(6.5, Fv(.190, -.120, 0, 'relax'), looky=-.55, lookx=.45, head=7), k(6.95, Fv(.226, -.108), lid=.62, brow=.15), k(7.35, Fv(.200, -.125), lid=.95, roll=.2), k(7.75, looky=0, lookx=.7, yaw=.5, head=0),                # thử bằng mu tay, hỏi ý
              k(8.6, Fv(.08, -.18), Nv(.02, -.20), chan((-.05,), (.055,)), rx=0, lean=2, bend=4, neck=6, head=0, roll=0, yaw=.36, lookx=0, brow=0), fade=.36)


@asset('HC-MOT-088', 'Kiểm tra cảm giác bằng lông chim, nhắm mắt', era='MED', who='HC-CHR-010', base='HC-MOT-005', cham1=1.0, cham2=2.35, cham3=3.8,
       basis='lệ khám ở trại phong: người bị khám nhắm mắt để tay lên bàn; bị nhột mà phải ngồi im, cổ tay và khóe môi phản lại')
def long_chim():
    return cu(6.0, k(0, N(.255, .437, h='flat'), F(.305, .440, h='flat'), lean=5, bend=5, neck=5, head=0, lid=1, brow=0, smile=0, mouth=0, shrug=0, roll=0, breath=0, wry=0),
              k(.40, lid=.02, breath=1.1, shrug=.2, head=-3, bend=2), k(.96, N(.255, .437)), k(1.04, N(.251, .452), wry=.35), k(1.14, N(.255, .437), brow=.25), k(1.5, wry=0, smile=-.15, brow=0),
              k(2.32, N(.255, .437), shrug=.2), k(2.40, N(.246, .458, h='open'), shrug=.75, smile=.5, wry=.6, lid=.0), k(2.52, N(.254, .438, h='flat'), smile=-.7), k(2.72, N(.252, .446), shrug=.5), k(2.85, N(.255, .437), smile=-.55, brow=.6, head=-6, wry=-.3),
              k(3.72, F(.305, .440), breath=1.5, smile=-.5, shrug=.45), k(3.82, F(.297, .463, h='open'), N(.258, .437), roll=.6, smile=.85, brow=.8, lean=2), k(3.96, F(.306, .440, h='flat'), smile=-.9, roll=.3, brow=-.6),
              *run(4.0, 4.8, .055, shrug=(.5, .22), breath=(1.2, .5)), k(4.95, lid=.02, smile=-.3, brow=0, roll=0, breath=-.9, shrug=-.3, mouth=.15, head=2, wry=0), k(5.30, lid=.55, wry=.4, lookx=.5), k(5.5, mouth=0),
              k(6.0, lid=1, wry=0, lookx=.2, smile=0, shrug=0, breath=0, head=0, lean=6, bend=7), fade=.30)


# ================================================================ Thế chiến I
@asset('HC-MOT-089', 'Đứng thẳng lưng vào cột cho người ta đo, nhón gót rồi hạ gót', era='WW1', who='HC-CHR-002', base='HC-MOT-010', nhon=1.45, bi_an=3.05,
       basis='đo chiều cao mộ phu ở đình: lưng và gót áp cột; nhón trộm được một nhịp thì bị cọc gạt ấn xuống')
def do_nguoi():
    return cu(5.4, k(0, dict(n1=-4., n2=8., f1=6., f2=8., hn='relax', hf='relax'), chan((-.05,), (.03,)), rx=-.012, lean=0, bend=0, neck=3, head=0, yaw=.2, shrug=0, lid=1, brow=0, smile=0, lookx=0, looky=0, ry=0, breath=0),
              k(.45, dict(n1=-10., n2=6., f1=8., f2=4., hn='flat', hf='flat'), chan((-.045,), (.010,)), rx=-.040, lean=-4, bend=-6, neck=-2, head=3, yaw=.05, shrug=.15, breath=.9, lid=1.05), k(.95, lookx=.7, lid=1), k(1.2, lookx=-.5),
              k(1.45, dict(tnp=36, tfp=36), ry=.046, neck=-5, head=-4, shrug=.4, lookx=0, looky=.55, brow=.6, smile=.25, breath=1.3), k(1.60, dict(tnp=33, tfp=33), ry=.043), *run(1.7, 2.7, .09, rx=(-.040, .006), roll=(0., .10)),
              k(2.75, lookx=.8, looky=.6, smile=.45), k(3.05, dict(tnp=0, tfp=0), ry=-.022, neck=6, bend=7, head=9, shrug=.95, lid=.2, brow=-.2, smile=-.4, breath=-.5, lookx=0, looky=0), k(3.22, ry=-.010, head=7), k(3.55, ry=-.004, lid=.9, shrug=.5, bend=3),
              k(3.95, lookx=.7, looky=.35, smile=.5, brow=.2, wry=.5, shrug=.2, head=2), k(4.5, wry=0, smile=.25), k(5.4, dict(n1=-4., n2=8., f1=6., f2=8., hn='relax', hf='relax'), chan((-.05,), (.055,)), rx=0, ry=0, lean=2, bend=3, neck=6, head=0, yaw=.36, shrug=0, brow=0, smile=0, lookx=0, looky=0), fade=.32)
