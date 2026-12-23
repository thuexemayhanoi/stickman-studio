"""Chuyển động 090–114: việc và dáng riêng của phim Thế chiến I và nửa đầu phim Thế chiến II.

Cách dùng cho đạo diễn (số đo theo H, gốc ở đất giữa hai chân người diễn):
- Nền lặp: 092 nghỉ dưới gùi, 093 khắc đồng, 095 dậm chân, 097 chèo thuyền, 099 bào kéo, 110 miết giấy, 111 đạp máy khâu.
  Cả hàng cùng nhịp (095, 110) thì đổi nền bằng lệnh 'base' ở cùng một giây.
- Dáng đi: 091 leo dốc dưới gùi, 094 đi vòng tránh, 107 đếm bước dọc tường, 113 vác củi qua tuyết.
  094 ghép giữa hai đoạn 017: đi tới, giảm nhịp đi vòng chừng .8 H, rồi đi tiếp. Người không đổi chiều sâu, sự kính nể nằm ở bước chân, tay và đầu.
- Cử chỉ có dời thân: 090 lùi .15 H, 105 ngã ngồi về sau (nối nền HC-MOT-133 ở giây `nga`), 112 nhoài tới .10 H. Hết clip thân trôi về chỗ cũ,
  nên cắt cảnh trước khi hết hoặc đổi nền đúng giây ghi ở meta.
- 110 ván giấy cao .11 trước gối.
- Điểm chạm: 093 vỏ đồng (.29, .45) | 098 bè cách .55 H trước mũi | 099 mặt gỗ cao .36, kéo từ .43 về .08 | 100 bàn cao .42, mạch gỗ (.25, .46), giây .95
  103 bao dưới chân (.20, .13), lên vai giây 1.55, đặt xuống giây 3.95 | 104 miệng bao (.24, .34) | 109 mặt bàn (.262, .437), giây 1.35
  111 mặt máy (.34, .44), bánh xe (.40, .52) | 112 mép rèm x = .27.
- 114 đi kèm lệnh 'face' đổi hướng ở giây `quay` + .10 thì thành quay hẳn lưng; không kèm thì chỉ ngoảnh mặt.
"""
from ...core.registry import asset
from .kit_dien import BET, F, Fv, N, NGOI, Nv, QUY, chan, cu, di, k, lap, run


# ================================================================ Thế chiến I
@asset('HC-MOT-090', 'Đám đông rẽ ra hai bên khi có người bước vào đình', era='WW1', who='HC-CHR-014', base='HC-MOT-010', lui=1.05,
       basis='lệ làng: thấy người có chức vào thì dạt ra, lùi hai bước nhỏ, tay buông xuôi, đầu cúi mà mắt vẫn liếc theo')
def re_ra():
    return cu(4.4, k(0, Nv(.01, -.262, 0, 'relax'), Fv(.05, -.262, 0, 'relax'), chan((-.05,), (.055,)), rx=0, ry=0, lean=2, bend=3, neck=6, head=0, yaw=.36, lookx=0, looky=0, lid=1, brow=0, shrug=0, roll=0, breath=0),
              k(.18, lookx=.9, lid=1.15), k(.34, yaw=.62, head=-3, brow=.5, shrug=.35, breath=.8), k(.62, chan((-.16, .035, 8), (.055,)), rx=-.030, lean=-3, ry=-.010),
              k(.84, chan((-.200,), (.055, 0, 20)), rx=-.095, lean=-5), k(1.05, chan((-.200,), (-.060, .030, 6)), rx=-.130), k(1.28, chan((-.200,), (-.095,)), rx=-.150, lean=-2, ry=-.006, shrug=.5, yaw=.44),
              k(1.70, Nv(.040, -.258, 0, 'flat'), Fv(.030, -.258, 0, 'flat'), lean=7, bend=11, neck=12, head=11, looky=-.5, lookx=.3, brow=.1, lid=.75, shrug=.25), k(2.15, lookx=.8, looky=.05, lid=.95), k(2.75, lookx=.0),
              k(3.10, lookx=-.7, yaw=.10), k(3.55, head=5, neck=8, lean=3, bend=6, yaw=-.10, roll=.25), k(4.4, chan((-.05,), (.055,)), rx=0, lean=2, bend=3, neck=6, head=0, yaw=.36, lookx=0, looky=0, shrug=0, roll=0, lid=1), fade=.26)


@asset('HC-MOT-091', 'Leo dốc dưới gùi nặng, một tay gậy, một tay vịn dây', era='WW1', who='HC-CHR-020',
       basis='phụ nữ Carnia vác gùi leo núi: thân đổ dưới gùi, gậy chống trước, tay kia bám dây chăng, gối đẩy từng bước')
def leo_doc():
    return di(stride=.32, lift=.085, bounce=.018, crouch=.044, dip=.10, lean=29., bend=9., head=-17., arm=0., elbow=0., duty=.70, sway=.20, speed=.19,
              pose=dict(shrug=.55, nw=1., nx=.300, ny=.395, hn='fist', fw=1., fx=.428, fy=.690, hf='fist', brow=-.35, mouth=.10, lid=.80, neck=2.))


@asset('HC-MOT-092', 'Ngồi nghỉ mà không tháo gùi, lưng tựa vách đá', era='WW1', who='HC-CHR-023',
       basis='gùi kê lên gờ đá, người nửa ngồi nửa đứng: tháo ra thì không ai nâng giúp lên lại')
def nghi_gui():
    return lap(8.2, k(0, N(.030, .560, h='fist'), F(.095, .570, h='fist'), chan((.120,), (.200,)), rx=-.075, ry=-.105, lean=-7, bend=6, neck=7, head=-9, shrug=.25, lid=.10, mouth=.14, breath=0, roll=0, looky=.1, yaw=.36, brow=0, lookx=0),
               k(.9, breath=1.6, bend=2, shrug=.50, mouth=.20), k(1.9, breath=-1.0, bend=8, shrug=.10, mouth=.10), k(2.7, breath=1.3, bend=4, shrug=.35), k(3.4, breath=-.6, bend=7, mouth=.03, shrug=.05),
               k(3.9, lid=.75, head=-2, looky=-.2), k(4.3, N(-.010, .640), roll=-.4, shrug=.55, brow=-.3), k(4.65, N(-.030, .665), roll=-.6, shrug=.75, bend=3, lid=.4), k(4.95, N(.026, .575), roll=.35, shrug=.0, brow=0, lid=.8),     # nhấc quai cho đỡ hằn
               k(5.5, chan((.120,), (.240, .020, -22)), roll=0, looky=-.5, head=4), k(5.85, chan((.120,), (.240, .024, 8))), k(6.2, chan((.120,), (.240, .020, -22))), k(6.6, chan((.120,), (.200, 0, 0))),               # xoay cổ chân
               k(7.1, head=-8, looky=.15, lid=.85, lookx=.5), k(7.7, lid=.12, lookx=0))


@asset('HC-MOT-093', 'Khắc chữ lên đồng, gõ nhẹ, thổi mạt', era='WW1', who='HC-CHR-003', hit=.36, thoi=3.35,
       basis='khắc vỏ đồng làm bình trong giờ nghỉ của lính thợ: đục nhỏ, búa nhẹ gõ ba cái một, xoay vỏ, thổi mạt')
def khac_dong():
    keys = [k(0, NGOI, chan((.185,), (.245, 0, 12)), F(.278, .456, h='hold'), N(0.250, 0.515, h='fist'), lean=10, bend=18, neck=9, head=14, looky=-.75, lookx=.05, lid=.72, shrug=.25, roll=.15, mouth=0, smile=0, breath=0, brow=-.15)]
    for c in range(3):
        for i in range(3):
            t = c * 1.02 + i * .24
            keys += [k(t + .12, N(0.235, 0.533 - .004 * i), shrug=.34), k(t + .20, N(0.267, 0.463), shrug=.18), k(t + .27, N(0.253, 0.500))]
        keys += [k(c * 1.02 + .80, N(0.259, 0.515)), k(c * 1.02 + .92, F(.290 - .012 * c, .462 + .004 * c), roll=.15 - .2 * c, head=15), k(c * 1.02 + 1.0, F(.280, .456))]
    keys += [k(3.12, F(.290, .545), N(.180, .500), head=6, lean=6, bend=13, breath=1.4, shrug=.6, lid=.9), k(3.35, mouth=.24, smile=-1, lid=.35, head=11, neck=13, breath=-.4, shrug=0, brow=-.3), k(3.78, F(.300, .560), mouth=.18, breath=-1.),
             k(3.92, mouth=0, smile=.25, lid=.95, brow=.2), k(4.30, F(.315, .565), N(0.250, 0.475, h='point'), roll=-.45, head=4, looky=-.4), k(4.70, N(0.295, 0.490)), k(5.0, N(0.307, 0.500), roll=-.35), k(5.4, N(0.250, 0.515, h='fist'), F(.278, .456), smile=0, roll=.15, breath=0, shrug=.25)]
    return lap(5.8, *keys)


@asset('HC-MOT-094', 'Đi vòng tránh một chỗ quen như có người đang nằm', era='WW1', who='HC-CHR-007',
       basis='lối đi trong sân vòng khỏi gốc lê: bước nhẹ và ngắn, người nghiêng ra, tay hạ như sợ làm ai thức, mắt không rời chỗ ấy')
def di_vong():
    return di(stride=.29, lift=.042, bounce=.003, crouch=.014, lean=-5., bend=11., head=9., arm=3., elbow=20., duty=.74, toe=9., sway=0., speed=.21,
              pose=dict(yaw=.04, roll=-.62, looky=-.9, lookx=.25, lid=.72, sad=.45, shrug=.15, nw=1., nx=.045, ny=.505, hn='flat', fw=1., fx=.225, fy=.470, hf='flat', neck=9.))


@asset('HC-MOT-095', 'Dậm chân tại chỗ theo nhịp cả hàng người', era='WW1', who='HC-CHR-009', hit=.40,
       basis='người xếp hàng đêm lạnh: dậm trái phải theo cùng một nhịp, tay kẹp nách, vai so, thở ra khói')
def dam_chan():
    keys = [k(0, N(.115, .648, h='fist'), F(.010, .640, h='fist'), chan((-.045,), (.050,)), rx=0, ry=-.010, lean=2, bend=9, neck=3, head=4, shrug=.85, roll=0, lid=.85, breath=0, mouth=0, brow=0, looky=-.1, lookx=0)]
    for i in range(4):
        t, s, o = i * .62, 'nf'[i % 2], -1 if i % 2 else 1
        x = -.045 if s == 'n' else .050
        up, dn = chan(**{s: (x + .035, .105, 12)}), chan(**{s: (x, 0, 0)})
        keys += [k(t, chan((-.045,), (.050,))), k(t + .20, up, rx=.022 * o, roll=-.32 * o, ry=.000, bend=8), k(t + .40, dn, ry=-.028, shrug=.55, bend=11, breath=.8 - 1.4 * (i % 2)), k(t + .50, ry=-.010, shrug=.85, roll=-.10 * o)]
    keys += [k(1.30, mouth=0), k(1.45, mouth=.16), k(1.85, mouth=.10), k(2.05, mouth=0)]
    return lap(2.48, *keys)


@asset('HC-MOT-096', 'Tựa lưng vào tường, vai hạ xuống khi thấy ấm', era='WW1', who='HC-CHR-009', base='HC-MOT-003', cham=1.0, am=2.5,
       basis='bức tường ấm nhờ lò bên trong: chạm lưng thì giật nhẹ, hai lòng tay áp gạch, rồi vai rơi, mắt khép, người trượt xuống một chút')
def tua_am():
    return cu(6.4, k(0, N(.090, .620, h='flat'), F(.020, .585, h='flat'), chan((-.022,), (.040,)), rx=0, ry=-.020, lean=5, bend=14, neck=3, head=8, shrug=.95, lid=.85, brow=.1, smile=-.2, roll=0, yaw=.36, breath=0, sad=.3, mouth=0, lookx=0),
              k(.35, yaw=-.35, lookx=-.4, lean=1), k(.62, chan((.020, .02, 4), (.040,)), rx=-.022), k(1.0, N(-.115, .490, h='flat'), F(-.060, .470, h='flat'), chan((.055,), (.085,)), rx=-.052, lean=-8, bend=4, neck=5, head=2, yaw=.20, shrug=1.05),
              k(1.12, rx=-.040, lean=-5, brow=.7, lid=1.25), k(1.40, rx=-.052, lean=-8), k(1.80, lookx=-.7, looky=-.3, brow=.4, lid=1.1), k(2.10, breath=1.3, looky=0, lookx=0),
              k(2.55, shrug=.10, breath=-.6, head=-6, neck=2, lid=.30, brow=.05, smile=.15), k(3.10, shrug=-.55, lid=.05, smile=.50, sad=.1, bend=0, head=-9), k(3.6, chan((.085,), (.125,)), ry=-.050, rx=-.056, lean=-10, roll=.35), k(4.2, breath=1.1), k(4.9, breath=-.7, roll=.55, shrug=-.6),
              k(5.4, lid=.45, roll=.45), k(5.6, lid=.05), k(6.4, ry=-.040, shrug=-.3, smile=.3), fade=.34)


@asset('HC-MOT-097', 'Chèo thuyền ngồi, dừng chèo để nghe, thuyền tự quay', era='WW1', who='HC-CHR-024', hit=.70, dung=4.05,
       basis='chèo xuồng một mái ở đảo Thái Bình Dương: cắm mái phía trước, kéo sát mạn, gác ngang đùi rồi lắng nghe rạn')
def cheo_thuyen():
    keys = [k(0, chan((.265,), (.305,)), N(.215, .275, h='fist'), F(.235, .465, h='fist'), rx=-.030, ry=-.345, lean=9, bend=9, neck=6, head=-1, yaw=.42, roll=0, shrug=.15, lid=1, lookx=.1, looky=0, breath=0, mouth=0, brow=0)]
    for i in range(3):
        t = i * 1.30
        keys += [k(t + .38, N(.330, .235), F(.315, .450), lean=25, bend=12, head=-9, shrug=.35), k(t + .55, N(.335, .155), F(.328, .405), lean=27, shrug=.05), k(t + .98, N(.090, .165), F(.200, .440), lean=1, bend=5, head=2, roll=.12, shrug=.30),
                 k(t + 1.18, N(.110, .280), F(.190, .475), lean=2, roll=0)]
    keys += [k(4.05, N(.090, .245), F(.265, .250), lean=2, bend=4, head=-2, shrug=.05), k(4.40, breath=1.2, brow=.4, lid=1.15), k(4.75, roll=-.85, yaw=.10, lookx=-.4, mouth=.06), k(5.6, yaw=-.30, roll=-.75, lookx=-.2, breath=1.1, lean=4),
             k(6.3, yaw=-.45, roll=-.55, looky=.15), k(6.7, breath=-.6, brow=.1, mouth=0, lid=.95), k(7.2, yaw=.42, roll=0, lookx=.2, looky=0), k(7.6, N(.190, .290), F(.222, .460), lean=8, bend=9)]
    return lap(8.0, *keys)


@asset('HC-MOT-098', 'Đẩy bè dừa trôi bằng mái chèo', era='WW1', who='HC-CHR-024', base='HC-MOT-097', cham=.95, buong=2.2,
       basis='giữ khoảng cách ly: đặt bè xuống nước, chống mái chèo đẩy thật chậm cho dừa khỏi lăn, rồi rút mái chèo về ngay')
def day_be():
    return cu(5.4, k(0, N(.170, .330, h='fist'), F(.250, .360, h='fist'), chan((.265,), (.305,)), rx=-.030, ry=-.345, lean=4, bend=8, neck=6, head=4, looky=-.4, lookx=.3, yaw=.45, shrug=.1, breath=0, lid=1, sad=0, roll=0),
              k(.45, N(.095, .350), F(.190, .365), lean=-3, bend=6, shrug=.3, breath=.9), k(.95, N(.190, .270), F(.310, .275), lean=13, bend=9, shrug=.05, head=-2), k(1.05, N(.183, .274), F(.303, .279)),
              k(2.20, N(.345, .245), F(.452, .235), lean=36, bend=15, head=-13, neck=4, looky=-.1, lookx=.7, breath=-.4, rx=.004, tnp=22), k(2.45, N(.350, .262), F(.455, .262), looky=.05),
              k(2.95, N(.205, .330), F(.310, .350), lean=9, bend=8, head=-4, neck=6, rx=-.030, tnp=0, shrug=.2), k(3.35, N(.120, .300), F(.240, .310), lean=0, bend=4, head=-3, lookx=.8, looky=.05, shrug=-.1),
              k(3.9, sad=.6, lid=.85, breath=1.), k(4.5, breath=-.6, head=5, neck=9, looky=-.3), k(5.4, N(.17, .29), F(.22, .36), lean=6, bend=8, neck=6, head=0, looky=0, lookx=.2, sad=0), fade=.4)


@asset('HC-MOT-099', 'Bào gỗ hai tay kéo về phía mình kiểu Nhật', era='WW1', who='HC-CHR-024', hit=.92,
       basis='bào kanna kéo về phía người: vươn hết tay đặt bào, siết bụng, lùi hông kéo một đường dài, ngả ra nghe dăm cuộn')
def bao_go():
    return lap(3.8, k(0, N(.235, .395, h='fist'), F(.310, .400, h='fist'), chan((-.180,), (.130,)), rx=.010, ry=-.040, lean=30, bend=12, neck=2, head=-2, looky=-.5, lookx=.35, shrug=.15, lid=.9, breath=0, brow=0, roll=0, yaw=.45),
               k(.45, N(.405, .420), F(.470, .425), rx=.060, lean=46, bend=14, head=-10, breath=1.1, shrug=.35, tnp=26), k(.62, N(.415, .372), F(.480, .372), lean=49, shrug=-.05, breath=.8, brow=-.35),
               k(.92, N(.350, .370), F(.420, .370), rx=.020, lean=41, tnp=14), k(1.75, N(.075, .372), F(.150, .372), rx=-.085, ry=-.055, lean=9, bend=11, head=9, breath=-.7, shrug=.3, tnp=0, tfp=0, brow=-.5, lid=.75),
               k(1.92, N(.070, .415), F(.145, .415), lean=5, shrug=.45, brow=0, tfp=-14), k(2.30, N(.120, .440, h='flat'), F(.170, .430), lean=9, bend=15, head=15, neck=9, rx=-.060, looky=-.8, lid=.9, tfp=0),
               k(2.65, N(.205, .425), roll=.35), k(2.90, N(.235, .418), roll=.2), k(3.20, N(.220, .440, h='fist'), F(.290, .440), roll=0, lean=22, rx=-.015))


@asset('HC-MOT-100', 'Ghép mộng, gõ nhẹ, vuốt mạch gỗ bằng ngón cái', era='WW1', who='HC-CHR-002', base='HC-MOT-005', hit=.95, go=1.75, vuot=2.75, ngang=4.1,
       basis='mộng khít kêu một tiếng cụp: hai tay ép, đập cạnh bàn tay hai cái, ngón cái dò mạch, rồi mới dám ngẩng lên')
def ghep_mong():
    return cu(5.4, k(0, N(.150, .480, h='hold'), F(.360, .485, h='hold'), lean=9, bend=13, neck=8, head=11, looky=-.7, lookx=.15, lid=.9, shrug=.15, breath=0, brow=-.1, smile=0, roll=0, mouth=0),
              k(.35, N(.165, .500), F(.342, .500), roll=.3, lid=.7), k(.60, N(.180, .490), F(.325, .492), breath=1., shrug=.35, roll=.1), k(.88, N(.196, .484), F(.310, .486), brow=-.5), k(.95, N(.216, .470), F(.290, .470), shrug=-.05, head=13, brow=.4, lid=1.1), k(1.20, brow=0, lid=.9, breath=0),
              k(1.55, N(.170, .580, h='flat'), shrug=.3), k(1.75, N(.205, .492), shrug=0, lean=11), k(1.90, N(.178, .550)), k(2.06, N(.206, .490)), k(2.25, N(.185, .530)),
              k(2.55, N(.195, .492, h='point'), head=14, lid=.55, lean=11), k(2.75, N(.200, .480)), k(3.35, N(.300, .478), lookx=.35), k(3.50, N(.300, .486)), k(3.70, N(.225, .480), lookx=.05, smile=.2),
              k(3.95, breath=.8), k(4.10, head=-6, neck=2, looky=.15, lookx=.6, yaw=.5, brow=.6, lid=1.1, smile=.6, bend=6, lean=5), k(4.45, head=-3, smile=.7), k(5.4, N(.24, .445, h='flat'), F(.30, .445, h='flat'), head=2, neck=6, looky=-.2, lookx=.1, yaw=.36, brow=0, smile=.2, lean=7, bend=9), fade=.3)


@asset('HC-MOT-101', 'Kể chuyện bằng tay trước loa sừng, đứng yên hai chân', era='WW1', who='HC-CHR-008', base='HC-MOT-010',
       basis='người kể bị vạch phấn giữ chân nên câu chuyện dồn hết vào tay: dòng nước, ngọn núi, cặp sừng dê, rồi khép tay lại')
def ke_chuyen():
    dung = chan((-.045,), (.045,))
    return cu(8.0, k(0, dung, Nv(.05, -.262, 0, 'relax'), Fv(.08, -.262, 0, 'relax'), lean=5, bend=4, neck=6, head=-2, rx=.006, ry=0, roll=0, brow=0, lid=1, shrug=0, looky=0, lookx=.3, smile=0, yaw=.36, breath=0),
              k(.40, breath=1.2, shrug=.3, lean=2), k(.75, Nv(.150, -.060, 0, 'flat'), Fv(.230, -.030, 0, 'flat'), lean=8, breath=0, shrug=.05, brow=.3),                                   # dòng nước
              k(1.10, Nv(.190, -.110), Fv(.265, -.075), roll=.25, rx=.014), k(1.45, Nv(.160, -.040), Fv(.245, -.005), roll=-.2), k(1.80, Nv(.215, -.105), Fv(.285, -.070), roll=.2, rx=.020), k(2.10, Nv(.200, -.060), Fv(.275, -.030), roll=0),
              k(2.65, Nv(.120, .035, .2, 'open'), Fv(.170, .100, 0, 'open'), lean=0, bend=-3, head=-13, looky=.7, brow=.7, shrug=.4, rx=0), k(3.20, Nv(-.060, -.120, 0, 'open'), Fv(.265, -.060, 0, 'open'), head=-5, looky=.2, lid=1.15, shrug=.1),                  # ngọn núi xẻ hai sườn
              k(3.85, Nv(-.060, .250, .30, 'point'), Fv(.105, .265, .05, 'point'), lean=11, bend=11, head=9, neck=9, looky=.1, brow=-.5, wry=.4, smile=.5, shrug=.5), k(4.10, head=14, lean=15, rx=.022), k(4.32, head=6, lean=10, rx=.010), k(4.54, head=15, lean=16, rx=.024), k(4.85, head=5, lean=8, smile=.7, wry=0),                  # sừng dê húc
              k(5.45, Nv(.150, -.060, 0, 'open'), Fv(.205, -.040, 0, 'open'), lean=6, bend=5, head=0, neck=6, brow=.4, looky=-.2, smile=.35, shrug=.1, rx=.006), k(6.10, Nv(.115, -.075, 0, 'flat'), Fv(.140, -.080, 0, 'flat'), head=5, looky=-.45, brow=.1, sad=.5, smile=.15), k(6.8, breath=1.),
              k(7.2, breath=-.5, head=7), k(8.0, dung, Nv(.05, -.262, 0, 'relax'), Fv(.07, -.262, 0, 'relax'), lean=3, bend=4, head=1, looky=-.1, sad=0, smile=.1, rx=0, breath=0), fade=.32)


@asset('HC-MOT-102', 'Nghe tai nghe, tay dừng giữa không trung', era='WW1', who='HC-CHR-005', base='HC-MOT-005', dung=1.60,
       basis='đang ghi thì nghe ra điều gì: bút đứng giữa trời, tay kia ép tai nghe, mắt thôi nhìn, mọi thứ ngừng trừ hơi thở')
def nghe_dung():
    return cu(6.4, k(0, F(.262, .640, h='hold'), N(.250, .455, h='hold'), lean=8, bend=11, neck=8, head=9, looky=-.6, lookx=.1, lid=.95, roll=0, breath=0, brow=0, sad=0, mouth=0, shrug=.05, yaw=.36, smile=0),
              k(.30, N(.268, .444)), k(.45, N(.275, .456)), k(.60, N(.284, .444)), k(.80, F(.130, .665, .30, 'flat'), roll=-.4), k(.95, N(.250, .470)), k(1.15, N(.262, .446)), k(1.35, N(.270, .456)),
              k(1.60, N(.318, .548), head=-1, neck=6, bend=6, lid=1.28, brow=.55, breath=1.3, shrug=.4, looky=-.05, lookx=0, roll=-.75), k(1.72, N(.314, .538)), k(2.5, breath=1.4),
              k(3.0, yaw=.12, sad=.55, lid=1.1, mouth=.06), *run(3.0, 3.9, .07, ny=(.538, .0035), roll=(-.8, .04)), k(3.95, breath=-.4, lid=.85, shrug=-.1), k(4.35, lid=.08, head=4), k(4.75, tear=.0, lid=.12, smile=.2),
              k(5.25, N(.115, .525, .1, 'flat'), head=6, neck=9, roll=-.5, smile=.30, sad=.8), k(5.7, breath=1.), k(6.4, F(.29, .45, h='flat'), N(.25, .45, h='relax'), head=3, neck=7, roll=0, lid=.9, sad=.2, smile=.05, yaw=.36, breath=0, looky=-.3), fade=.3)


# ================================================================ Thế chiến II
@asset('HC-MOT-103', 'Vác bao gạo lên vai, đi nghiêng, đặt xuống nhẹ', era='WW2', who='HC-CHR-020', base='HC-MOT-010', om=.75, vai=1.55, dat=4.55,
       basis='phu vác lúa bến sông: xốc gối đỡ đáy bao, hất lên vai, lót hai bước nghiêng, hạ xuống bằng gối chứ không thả')
def vac_bao():
    return cu(6.0, k(0, N(.12, .42, h='open'), F(.18, .42, h='open'), chan((-.080,), (.095,)), rx=0, ry=-.02, lean=20, bend=12, neck=4, head=0, shrug=.1, looky=-.5, roll=0, brow=0, breath=0, mouth=0, lid=1),
              k(.55, N(.185, .175), F(.300, .180), rx=-.055, ry=-.185, lean=48, bend=24, head=-10, breath=.9), k(.75, N(.190, .165, h='hold'), F(.305, .170, h='hold'), brow=-.4), k(1.10, N(.165, .400), F(.270, .420), ry=-.085, lean=14, bend=10, rx=-.020, shrug=.5, brow=-.7, lid=.6, breath=-.3, tnp=18),
              k(1.32, N(.190, .610), F(.290, .650), ry=-.120, lean=9), k(1.55, N(-.050, .845, h='fist'), F(.205, .640, h='open'), chan((-.080, 0, 26), (.095,)), ry=-.010, lean=-6, bend=8, head=7, roll=-.75, shrug=.9, rx=.010, mouth=.20), k(1.75, chan((-.080, 0, 0), (.095,)), ry=-.045, lean=3, brow=-.3, lid=.9, mouth=.04),
              k(2.10, F(.165, .560), chan((-.010, .045, 6), (.095,)), rx=.040, ry=-.025, roll=-.55, lean=9), k(2.38, chan((.060,), (.095, 0, 18)), rx=.055, ry=-.042), k(2.68, chan((.060,), (.200, .045, 0)), rx=.085, ry=-.022, roll=-.85, lean=6), k(2.98, chan((.060, 0, 10), (.255,)), rx=.130, ry=-.044, lean=10, roll=-.6),
              k(3.45, N(.235, .620, h='hold'), F(.345, .640, h='hold'), lean=10, bend=10, ry=-.060, roll=0, shrug=.5, head=2, brow=-.5), k(4.10, N(.310, .300), F(.425, .310), rx=.090, ry=-.190, lean=38, bend=22, head=-6, breath=.6, lid=.8),
              k(4.55, N(.320, .175), F(.430, .180), ry=-.235, lean=47, bend=25, shrug=0, brow=-.1, breath=-.4), k(4.80, dict(hn='flat', hf='flat')), k(5.05, N(.330, .245)), k(5.20, N(.330, .215)), k(5.35, N(.330, .240), smile=.2),
              k(6.0, N(.16, .45, h='relax'), F(.20, .45, h='relax'), chan((-.05,), (.055,)), rx=0, ry=0, lean=4, bend=5, neck=6, head=0, brow=0, looky=-.1, smile=.1, roll=0, shrug=0, breath=0), fade=.32)


@asset('HC-MOT-104', 'Bốc nắm gạo, ngửi, để chảy qua kẽ tay', era='WW2', who='HC-CHR-017', base='HC-MOT-010', boc=.75, ngui=1.75, chay=3.4,
       basis='thử gạo: thọc tay sâu cho biết ẩm, ngửi mốc, xòe tay ngó hạt gãy rồi nghiêng cho chảy về bao, tay kia hứng')
def boc_gao():
    return cu(6.4, k(0, N(.14, .48, h='open'), F(.10, .46, h='flat'), chan((-.06,), (.085,)), rx=0, ry=0, lean=10, bend=10, neck=7, head=6, looky=-.6, lookx=.1, lid=1, breath=0, shrug=0, brow=0, roll=0, smile=0, mouth=0, sad=0),
              k(.55, N(.240, .355), F(.150, .440), lean=30, bend=19, rx=-.020, ry=-.030), k(.75, N(.248, .315), lean=34, shrug=-.1), k(.92, N(.236, .325, h='fist')), k(1.15, N(.215, .420), lean=22, bend=14),
              k(1.60, N(.205, .705, .10), F(.150, .530), lean=6, bend=12, neck=11, head=7, ry=0, rx=0, lid=.5), k(1.75, N(.200, .725, .12), breath=1.6, shrug=.45, lid=.05, head=5), k(2.20, breath=1.7, head=1), k(2.45, breath=-.4, shrug=-.2, lid=.8, brow=.2),
              k(2.80, N(.255, .620, h='open'), F(.215, .505, h='open'), lean=7, bend=12, neck=9, head=11, looky=-.55, lookx=.3, smile=.15), k(3.05, roll=.35, lid=.7), k(3.40, N(.262, .640), roll=.2, head=10), k(3.75, N(.246, .632, h='relax')), k(4.00, N(.260, .640, h='open')), k(4.25, N(.246, .630)), k(4.55, N(.258, .636, h='flat')),
              k(4.70, F(.222, .500), looky=-.8, head=13), k(5.10, F(.216, .498, h='hold'), N(.225, .560, h='relax'), smile=.35, lid=.85, roll=0), k(5.45, F(.180, .520, h='fist'), N(.175, .525, h='flat'), sad=.35, head=9),
              k(6.4, N(.11, .47, h='relax'), F(.13, .47, h='relax'), chan((-.05,), (.055,)), lean=3, bend=4, neck=6, head=1, looky=-.1, lookx=0, sad=0, smile=.1), fade=.36)


@asset('HC-MOT-105', 'Đi trong bùn rút chân không nổi, ngã ngồi', era='WW2', who='HC-CHR-010', base='HC-MOT-010', giat1=.75, bat=2.55, nga=3.05,
       basis='phép hài hình thể: kéo hai lần không lên, cúi ôm đùi kéo lần ba thì chân bật ra, tay quạt gió, ngồi phịch, giữ nguyên vẻ nghiêm')
def lun_bun():
    return cu(6.2, k(0, Nv(.03, -.262, 0, 'relax'), Fv(.06, -.262, 0, 'relax'), chan((-.09,), (.075,)), rx=.010, ry=-.025, lean=5, bend=4, neck=6, head=3, looky=-.6, roll=0, shrug=0, brow=0, lid=1, mouth=0, smile=0, breath=0, lookx=0, yaw=.36),
              k(.55, chan((-.09, .010, 30), (.075,)), lean=14, rx=.035, shrug=.4), k(.75, chan((-.09, .018, 42), (.075,)), lean=20, rx=.055, ry=-.035, brow=-.5),
              k(.90, chan((-.09, 0, 10), (.075,)), lean=4, rx=.008), k(1.20, chan((-.09, .024, 46), (.075,)), lean=24, rx=.066, ry=-.045, brow=-.8, smile=-.4), k(1.35, chan((-.09, 0, 8), (.075,)), lean=6, rx=.010, brow=.2),
              k(1.75, looky=-.9, head=12, lid=1.1, roll=.3), k(2.10, N(.020, .280, h='hold'), F(.080, .300, h='hold'), lean=40, bend=26, ry=-.070, rx=.010, head=2, roll=0, breath=1.2, brow=-.9),
              k(2.40, N(.030, .330), F(.090, .345), chan((-.09, .030, 40), (.075,)), lean=30, ry=-.050, shrug=.8, lid=.3, smile=-.7), k(2.55, N(.060, .560, h='open'), F(.180, .640, h='open'), chan((.040, .190, -20), (.075,)), lean=-14, bend=-4, rx=-.040, ry=-.060, head=-8, lid=1.35, brow=1., mouth=.55, smile=0, shrug=.6),
              k(2.72, N(-.160, .640), F(.260, .800), lean=-24, rx=-.100, ry=-.150), k(2.86, N(-.040, .760), F(.180, .560), rx=-.150, ry=-.290, lean=-18), k(3.05, N(-.300, .035, h='flat'), F(-.100, .040, h='flat'), chan((.180, .015, -40), (.215, 0, -20)), rx=-.185, ry=-.438, lean=-4, bend=14, neck=10, head=12, shrug=.9, mouth=.1),
              k(3.20, ry=-.420, head=2, lean=-9), k(3.35, ry=-.438, head=5, lean=-6, mouth=0), k(3.7, lid=.05, brow=.3), k(3.82, lid=1.1), k(4.05, lid=.05), k(4.17, lid=1.), k(4.6, lookx=-.7, looky=.1), k(5.0, lookx=.7), k(5.3, lookx=0, looky=0, lean=-2, bend=2, neck=4, head=-3, shrug=0, brow=0, smile=-.1), k(6.2, lean=-2), fade=.26)


@asset('HC-MOT-106', 'Cấy lúa vụng, rồi cấy lúa đều tay thành hàng', era='WW2', who='HC-CHR-002', base='HC-MOT-010', cam=(.85, 1.65, 4.35, 5.15, 5.95, 6.75),
       basis='lính thợ Việt ở Camargue: cây đầu nổi lên phải cắm lại, gãi đầu, rồi tay nhớ ra: tách dảnh, cắm ba ngón, lùi nửa bước')
def cay_lua():
    gap = dict(lean=58, bend=26, neck=-2, head=-12, ry=-.075, rx=-.040)
    keys = [k(0, chan((-.10,), (.10,)), N(.22, .34, h='hold'), F(.13, .42, h='hold'), **{**gap, 'lean': 40}, looky=-.7, lookx=.2, shrug=.1, roll=0, brow=0, lid=1, smile=0, breath=0), k(.45, N(.300, .250), **gap), k(.85, N(.345, .085), shrug=-.1), k(1.02, N(.325, .150, h='open')),
            k(1.30, lid=1.25, brow=.6, head=-8), k(1.45, N(.340, .130, h='hold')), k(1.65, N(.350, .070), lean=62, brow=-.4), k(1.80, N(.330, .160, h='open')), k(2.05, N(.350, .110, h='flat')), k(2.20, N(.350, .080)), k(2.35, N(.345, .120)),
            k(2.95, N(.225, .700, .1, 'relax'), F(.150, .430), lean=16, bend=14, ry=-.020, rx=-.004, head=6, neck=8, roll=.5, looky=-.5, brow=.3), k(3.12, N(.205, .720, .1)), k(3.28, N(.228, .700, .1)), k(3.5, brow=-.35, roll=0, breath=.8)]
    for i in range(4):
        t, lui = 3.95 + i * .80, -.030 * i
        keys += [k(t, N(.185 + lui, .345, h='hold'), F(.150 + lui, .370), **{**gap, 'rx': -.040 + lui}, breath=0, looky=-.8), k(t + .12, N(.165 + lui, .360)), k(t + .40, N(.340 + lui, .080), shrug=-.1), k(t + .50, N(.325 + lui, .130, h='open'), shrug=.1)]
        s, x = ('n', -.10) if i % 2 == 0 else ('f', .10)
        keys += [k(t + .52, chan(**{s: (x + lui, 0, 0)})), k(t + .64, chan(**{s: (x + lui - .03, .035, 10)})), k(t + .78, chan(**{s: (x + lui - .06, 0, 0)}))]
    keys += [k(7.6, N(-.030, .490, h='fist'), F(.110, .440), lean=-4, bend=-3, neck=4, head=-6, ry=0, rx=-.080, looky=.05, lookx=.5, smile=.45, brow=.2, shrug=.2), k(8.6, chan((-.05,), (.055,)), rx=0, lean=1, bend=3, head=0, smile=.2)]
    return cu(8.6, *keys, fade=.36)


@asset('HC-MOT-107', 'Đếm bước đi dọc hành lang, dừng đúng chỗ không nhìn', era='WW2', who='HC-CHR-007',
       basis='người mắt mờ thuộc đường bằng số bước: bước dài bằng nhau, lưng thẳng, mu tay lướt tường, mắt để yên phía trước')
def dem_buoc():
    return di(stride=.46, lift=.020, bounce=.006, crouch=.002, lean=-1., bend=1., head=-6., arm=7., elbow=14., duty=.68, sway=.0, speed=.33,
              pose=dict(fw=1., fx=.215, fy=.615, hf='flat', lookx=0., looky=.12, lid=1.08, brow=.12, neck=2., yaw=.52, shrug=-.05, roll=-.35))


@asset('HC-MOT-108', 'Tay tả một bức tranh trong không khí', era='WW2', who='HC-CHR-007', base='HC-MOT-002',
       basis='người dẫn tranh ở Ermitage chỉ khung rỗng: vẽ bốn góc, đặt từng người vào chỗ bằng đầu ngón, lùi ra nhìn')
def ta_tranh():
    return cu(8.4, k(0, Nv(.08, -.262, 0, 'relax'), Fv(.12, -.14, 0, 'relax'), lean=0, bend=1, neck=5, head=-3, looky=.2, lookx=.4, rx=0, roll=0, lid=1, brow=.1, smile=0, shrug=0, breath=0, yaw=.45, sad=0),
              k(.55, Nv(.150, .060, .10, 'flat'), Fv(.180, .150, 0, 'flat'), head=-9, looky=.6, breath=.8, brow=.35), k(1.15, Nv(.150, -.100, 0), Fv(.265, .115), looky=.4), k(1.70, Nv(.205, -.130, 0), Fv(.275, -.090), looky=-.1, head=0, breath=-.2),                    # bốn cạnh khung
              k(2.35, Nv(.05, -.262, 0, 'relax'), Fv(.225, -.075, 0, 'point'), head=2, lookx=.3), k(2.95, Fv(.285, -.070), lookx=.6, smile=.2), k(3.10, Fv(.282, -.062)),                                                                                                      # kéo mặt bàn ăn
              k(3.60, Fv(.200, .040, 0, 'flat'), lookx=.15, looky=.25, head=-3, roll=.2), k(3.95, Fv(.205, -.020)), k(4.10, Fv(.203, -.012), smile=.35),                                                                                                                         # đặt bà cụ xuống ghế
              k(4.60, Fv(.265, -.110, 0, 'relax'), looky=-.35, lookx=.5, head=4), k(4.80, Fv(.250, -.125)), k(5.0, Fv(.268, -.112)), k(5.2, Fv(.252, -.126), smile=.5, lid=.8),                                                                                                   # xoa đầu con chó
              k(5.85, Fv(.255, .075, 0, 'point'), looky=.45, lookx=.7, head=-7, lean=5, rx=.014, lid=1.1, smile=.2, brow=.45, roll=-.2), k(6.2, breath=1.1), k(6.45, Fv(.262, .070), sad=.55),                                                                                    # cô bé sau giếng
              k(7.05, Nv(.110, -.090, 0, 'open'), Fv(.235, -.045, 0, 'open'), lean=-3, rx=-.012, bend=0, head=-4, looky=.2, breath=-.4, smile=.4, sad=.3, roll=0, brow=.15), k(8.4, Nv(.05, -.262, 0, 'relax'), Fv(.08, -.262, 0, 'relax'), lean=0, bend=2, head=0, looky=0, lookx=.1, smile=.1, sad=0, rx=0), fade=.36)


@asset('HC-MOT-109', 'Đặt bàn tay lên một dấu tay không khớp', era='WW2', who='HC-CHR-006', base='HC-MOT-005', cham=1.35, rut=3.75,
       basis='bàn tay già trên dấu tay trẻ: treo tay một nhịp, hạ xuống, xê ngón cho vừa mà không vừa, rút về nhìn lòng tay mình')
def dau_tay():
    return cu(6.6, k(0, N(.170, .440, h='flat'), F(.105, .400, h='fist'), lean=9, bend=14, neck=9, head=11, looky=-.75, lookx=.15, lid=.9, breath=0, sad=.2, shrug=.05, brow=0, roll=0, smile=0, rx=0),
              k(.60, N(.255, .500, h='open'), lean=12, breath=.9, shrug=.25), k(1.05, N(.262, .478)), k(1.35, N(.262, .437), shrug=0, head=13, breath=.3), k(1.75, N(.268, .440, h='flat')), k(2.0, N(.258, .437), roll=.35), k(2.30, N(.264, .440, h='open')), k(2.55, N(.262, .437), roll=.2),
              k(2.95, lid=.65, sad=.8, breath=1.2, head=11), k(3.30, breath=-.5, shrug=-.35), k(3.75, N(.250, .460, h='flat'), lid=.85), k(4.35, N(.195, .560, .05, 'open'), lean=6, bend=12, head=8, looky=-.45, lookx=0, roll=-.3), k(4.95, N(.190, .565, .05), lid=.6), k(5.25, N(.182, .552, .05, 'relax')),
              k(5.55, N(.170, .520, .05, 'fist'), F(.160, .500, h='flat'), sad=.95, head=11, lid=.5, shrug=-.4, breath=-.6), k(6.6, N(.16, .45), F(.19, .45, h='flat'), sad=.3, lid=.85, lean=8, bend=10, head=5, neck=7, shrug=0, breath=0, roll=0), fade=.36)


@asset('HC-MOT-110', 'Miết giấy theo hàng, cả dãy người cùng một nhịp', era='WW2', who='HC-CHR-012', hit=.55,
       basis='dán giấy washi nhiều lớp: quỳ quanh ván, bản chải miết từ giữa ra mép, thân ngả theo tay, bốn nhịp thì lật tay vuốt ngược')
def miet_giay():
    keys = [k(0, QUY, N(0.153, 0.120, h='flat'), F(0.203, 0.123, h='flat'), rx=0, lean=12, bend=12, neck=6, head=6, looky=-.7, lookx=.2, shrug=.15, lid=.85, roll=0, breath=0, yaw=.36)]
    for i in range(3):
        t = i * .92
        keys += [k(t + .12, N(0.148, 0.147), F(0.196, 0.150), lean=10, breath=.5), k(t + .26, N(0.168, 0.117), F(0.220, 0.119), lean=16), k(t + .62, N(0.318, 0.111), F(0.380, 0.113), lean=37, bend=16, head=-4, shrug=0, breath=-.4, lookx=.5), k(t + .74, N(0.313, 0.143), F(0.374, 0.147), lean=33, shrug=.2)]
    keys += [k(2.98, N(0.253, 0.115), F(0.293, 0.117), lean=24, bend=15, head=3), k(3.30, N(0.108, 0.113), F(0.408, 0.117), lean=28, roll=.12, lookx=.1), k(3.45, N(0.113, 0.140), F(0.400, 0.143)), k(3.62, N(0.153, 0.130), F(0.213, 0.133), lean=13, roll=0, head=6, lookx=.2)]
    return lap(3.68, *keys)


@asset('HC-MOT-111', 'Đạp máy khâu, tay lái vải', era='WW2', who='HC-CHR-016', hit=.10, dung=3.9,
       basis='máy khâu bàn đạp: hai bàn chân lệch pha gót mũi, hai tay phẳng đưa vải chậm, tới góc thì dừng, xoay bánh xe bằng tay')
def dap_may():
    keys = [k(0, NGOI, chan((.215,), (.285,)), N(0.285, .458, h='flat'), F(0.350, .460, h='flat'), lean=11, bend=16, neck=9, head=13, looky=-.75, lookx=.15, lid=.85, shrug=.12, roll=0, yaw=.36, breath=0, mouth=0)]
    for i in range(13):
        t = i * .29
        keys += [k(t + .145, dict(tnp=20, tfp=-16), ry=-.183, bend=16.6), k(t + .29, dict(tnp=-14, tfp=22), ry=-.187, bend=15.6)]
    for i in range(2):
        t = i * 1.85
        keys += [k(t + 1.35, N(0.328, .457), F(0.392, .459), lean=13), k(t + 1.55, N(0.322, .474)), k(t + 1.72, N(0.286, .470), lean=11), k(t + 1.84, N(0.285, .457), F(0.352, .460))]
    keys += [k(3.92, dict(tnp=0, tfp=0), shrug=.3), k(4.25, N(0.395, .545, h='fist'), lean=13, head=8, looky=-.4, lookx=.5, roll=.15), k(4.45, N(0.410, .505)), k(4.62, N(0.385, .485)), k(4.80, N(0.378, .540)), k(4.98, N(0.410, .505)),
             k(5.35, N(0.285, .458, h='flat'), lean=11, head=13, looky=-.75, lookx=.15, roll=0, shrug=.12), k(5.55, dict(tnp=0, tfp=0))]
    return lap(5.8, *keys)


@asset('HC-MOT-112', 'Nghe trộm qua rèm, nín thở', era='WW2', who='HC-CHR-033', base='HC-MOT-010', ap=1.5, nin=2.2, hu=3.75,
       basis='trẻ con nghe chuyện người lớn: bước một mũi chân, tay giữ mép rèm, áp tai, phồng má nín, nghe động thì đông cứng')
def nghe_trom():
    return cu(6.2, k(0, Nv(.05, -.262, 0, 'relax'), Fv(.10, -.262, 0, 'relax'), chan((-.05,), (.055,)), rx=0, ry=0, lean=2, bend=4, neck=6, head=0, roll=0, yaw=.36, lid=1, brow=0, lookx=0, looky=0, mouth=0, smile=0, shrug=0, breath=0),
              k(.35, yaw=-.45, lookx=.4, shrug=.4, brow=.3), k(.65, yaw=.40, lookx=.6), k(1.0, chan((-.05, 0, 34), (.150, .060, 26)), rx=.030, lean=9, bend=8, shrug=.6), k(1.25, chan((-.05, 0, 34), (.170, 0, 28)), rx=.075, ry=.006),
              k(1.5, F(.272, .690, h='hold'), N(.180, .590, h='flat'), lean=15, bend=9, rx=.090, roll=-1.25, yaw=.05, head=2, lookx=-.3, lid=1.1), k(2.2, breath=1.9, shrug=.95, smile=-.8, brow=.55, lid=1.2, lookx=.5), k(2.75, lookx=-.5, roll=-1.35, smile=-.9), k(3.25, lookx=.2, smile=.35, brow=.8, breath=1.8),
              k(3.75, rx=.066, lean=8, shrug=1.3, lid=1.35, brow=1.1, smile=-.9, mouth=0, roll=-.6, yaw=.30), k(4.35, rx=.064, lookx=.9), k(4.55, lookx=-.9), k(4.80, lookx=.2),
              k(5.1, F(.240, .660, h='relax'), chan((-.05, 0, 30), (.100, .055, 24)), rx=.030, lean=2, breath=1.6), k(5.4, chan((-.05, 0, 20), (.055, 0, 16)), rx=.004), k(5.75, dict(tnp=0, tfp=0), breath=-.8, shrug=-.1, mouth=.25, smile=0, brow=.2, lid=.8, roll=0),
              k(6.2, Nv(.04, -.262, 0, 'relax'), F(.12, .55, h='relax'), rx=0, lean=2, bend=4, head=0, mouth=.05, lid=1, brow=0, breath=0, shrug=0, lookx=0, yaw=.36), fade=.28)


@asset('HC-MOT-113', 'Vác khúc củi lớn hơn người qua tuyết', era='WW2', who='HC-CHR-043',
       basis='học trò Na Uy góp củi sưởi: khúc gỗ nằm ngang vai gáy, hai tay với lên giữ, chân rút khỏi tuyết từng bước')
def vac_cui():
    return di(stride=.33, lift=.110, bounce=.014, crouch=.034, dip=.08, kick=.02, lean=17., bend=21., head=3., arm=0., elbow=0., duty=.70, sway=.55, speed=.21,
              pose=dict(shrug=.9, nw=1., nx=.045, ny=.890, hn='flat', fw=1., fx=.335, fy=.860, hf='flat', neck=12., looky=.35, brow=-.35, lid=.85, smile=-.35))


@asset('HC-MOT-114', 'Cả lớp quay lưng cùng một nhịp', era='WW2', who='HC-CHR-043', base='HC-MOT-010', quay=.62, liec=2.75,
       basis='bọn trẻ phải tẩy chay bạn mình để che cho bạn: hít vào cùng lúc, ngoảnh phắt, khoanh tay, rồi một cái liếc lại không nỡ')
def quay_lung():
    return cu(4.6, k(0, Nv(.03, -.262, 0, 'relax'), Fv(.06, -.262, 0, 'relax'), chan((-.05,), (.055,)), rx=0, lean=2, bend=3, neck=6, head=0, yaw=.40, lookx=.4, looky=-.1, lid=1, brow=0, shrug=0, breath=0, roll=0, sad=.3, smile=-.15),
              k(.42, breath=1.4, shrug=.5, lean=-1, sad=.7, yaw=.48), k(.62, chan((.010, .028, 14), (.055,)), yaw=-.78, head=-5, lean=-4, bend=-2, lid=.35, lookx=-.2, brow=-.35, sad=0, breath=.6), k(.74, chan((.045,), (.055, 0, 18)), yaw=-.92, rx=.012),
              k(1.05, N(.120, .600, .15, 'fist'), F(.035, .590, h='fist'), chan((.045,), (-.030,)), shrug=.45, head=-8, neck=4, rx=.004), k(1.35, shrug=.25), k(2.2, breath=.9, lid=.30), k(2.45, breath=-.4, head=2, neck=8, shrug=-.05, lid=.6),
              k(2.75, yaw=-.45, lookx=.9, lid=1.05, brow=.1, sad=.9, head=4), k(3.30, lookx=.8, roll=.25), k(3.48, yaw=-.92, lookx=-.3, lid=.35, head=-2, roll=0, sad=.6), k(3.9, breath=1.), k(4.6, chan((-.05,), (.055,)), rx=0, breath=0, sad=.4, shrug=0), fade=.24)
