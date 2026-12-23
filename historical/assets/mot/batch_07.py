"""Chuyển động 140–164: dáng đi có tình huống và việc nhà bếp núc, dùng chung mọi thời kỳ.

Cách dùng cho đạo diễn (số đo theo H, gốc ở đất giữa hai chân):
- Dáng đi (142–146, 148, 149, 151–155, 157, 158) gọi bằng gait của lệnh `move`. 146 cầm gậy dò ở tay xa (.315, .50), đầu gậy chạm đất chừng x = .62.
- 150 là lớp CỘNG lên trên mọi dáng đi và dáng đứng: `amp` .2 (hơi mỏi) → .5 (rã rời) → 1 (sắp khuỵu). Dài 10 giây, mệt tăng dần trong clip rồi tan ở .5 giây cuối.
- Cử chỉ có dời thân: 156 nhảy tới .58 H; cảnh PHẢI kèm các lệnh `move` ở meta `kem` (giây, quãng × chiều cao nhân vật, `dur`), chân đã tính sẵn theo đúng đường đi ấy; hết clip người đứng luôn ở chỗ mới.
  147 lùi .35 H rồi lưng chạm vật cản ở giây `cham`: lệnh `move` làm mặt quay theo hướng đi nên ở đây dùng lệnh `set` (meta `kem`) giữ người ở chỗ mới; cảnh sau đặt lại x.
- 157 giày rộng là kênh `giay` của rig: đặt `set` giay=1 từ đầu cảnh (meta `kem`) thì lúc đứng giày cũng to như lúc đi.
- 141, 142 cõng người: người trên lưng đặt lệch sau -.10 H; 141 hai tay móc dưới đùi ở (.055, .46) và (.225, .44), 142 ở (.06, .47).
- 148 người khiêng: đòn trên vai cao .775, tay xa vịn đòn, tay gần giữ dây treo trước bụng (tay neo theo vai nên vật treo phải gắn vào người, không gắn vào đất); hai người cùng dáng, cùng `speed`, người trước xuất phát cùng giây.
- Điểm chạm: 159 cửa bếp (.42, .12) | 160 miệng nồi (.34, .44) | 161 miệng nồi (.33, .42), bát chìa ra (.44, .55) giây 2.75 | 162 chậu (.24, .10) | 163 vật nhỏ (.215, .447) | 164 hai tay nắm cán ở (.205, .455) và (.150, .61), giẻ chạm đất từ .37 (kéo về) tới .73 (đẩy hết tầm).
- 154 ngoái hẳn ra sau suốt dáng chạy; đoạn nào phải nhìn tới thì chồng cử chỉ đầu (037, 038) lên. Vật ôm: tay gần áp mặt trước, tay xa đỡ đáy.
"""
import math

from ...core.registry import asset
from .kit_dien import BUONG, F, Fv, N, NGOI, Nv, XOM, buoc, chan, cu, di, k, lap, run
from .kit_doi import lenh, theo


@asset('HC-MOT-140', 'Bò bốn chân lần tìm', era='ALL', who='HC-CHR-002',
       basis='tìm một vật rơi trong tối: gối và tay chống đất, một tay rà vòng cung, vỗ nhẹ, áp má thò tay vào gầm, rồi nhích tới')
def bo_tim():
    bon = chan((-.215, .012, 96), (-.180, .010, 92))
    return lap(8.0, k(0, bon, N(.250, .030, h='flat'), F(.405, .030, h='flat'), rx=-.010, ry=-.222, lean=70, bend=10, neck=-8, head=-18, lid=1.1, looky=-.6, lookx=.3, roll=0, brow=.15, shrug=.2, breath=0, yaw=.62, mouth=0, smile=0, nb=-1, fb=-1),
               k(.45, N(.330, .085)), k(.85, N(.500, .030), lookx=.7, rx=.014), k(1.15, N(.455, .040)), k(1.35, N(.395, .062)), k(1.52, N(.392, .028)), k(1.70, N(.390, .066)), k(1.86, N(.386, .028)), k(2.02, N(.352, .060), brow=-.3, lid=.8),     # rà rồi vỗ
               k(2.40, N(.265, .030), rx=-.010, head=-14), k(3.05, N(.440, .036), F(.555, .045, h='open'), lean=88, bend=6, neck=4, head=2, roll=.8, ry=-.240, lookx=.8, looky=-.2, lid=1.25, brow=.5), k(3.35, F(.575, .050)), k(3.65, F(.545, .040)), k(3.9, F(.572, .050), roll=.9, lookx=.4, breath=1.),                   # áp má, thò tay xa vào gầm khua
               k(4.60, N(.265, .030), F(.405, .030, h='flat'), lean=70, bend=10, neck=-8, head=-18, roll=0, ry=-.222, brow=.1, lid=1.05, breath=-.5), k(5.0, chan((-.160, .030, 80), (-.180, .010, 92)), rx=.020), k(5.3, chan((-.150, .012, 96), (-.180, .010, 92))),
               k(5.6, F(.455, .075), chan(None, (-.140, .030, 80))), k(5.9, F(.500, .030), chan(None, (-.120, .010, 92)), rx=.045, lookx=.6), k(6.5, yaw=-.30, lookx=-.4, head=-10, brow=.4), k(7.1, yaw=.62, lookx=.3, brow=.1), k(7.35, F(.450, .055)), k(7.6, bon, F(.405, .030), rx=-.010, head=-18))


@asset('HC-MOT-141', 'Đứng cõng người, xốc lại', era='ALL', who='HC-CHR-002', xoc=3.2,
       basis='cõng người mệt: lưng gập đỡ sức nặng, tay vòng sau đùi, cứ một lúc lại nhún gối xốc lên và ngoái hỏi')
def cong_dung():
    return lap(6.8, k(0, N(.055, .462, h='fist'), F(.225, .440, h='fist'), chan((-.075,), (.090,)), rx=-.006, ry=-.022, lean=26, bend=13, neck=0, head=-17, shrug=.35, roll=0, lid=.85, mouth=.08, breath=0, yaw=.52, lookx=.2, looky=0, brow=-.1, sad=0, nb=-1, fb=-1),
               k(1.2, breath=1.1, shrug=.55), k(2.3, breath=-.8, ry=-.034, shrug=.15, lean=28), k(2.85, N(.050, .425), F(.222, .400), ry=-.078, lean=32, bend=16, brow=-.4), k(3.05, N(.050, .500), F(.222, .480), ry=.006, lean=20, bend=8, shrug=1.0, tnp=12, lid=.4, mouth=.18), k(3.20, N(.055, .492), F(.226, .472), ry=-.004),
               k(3.42, N(.052, .450), F(.224, .428), ry=-.034, lean=28, bend=14, shrug=.2, tnp=0, lid=.9, mouth=.06, brow=0), k(3.62, N(.055, .462), F(.225, .440), ry=-.022, lean=26, bend=13), k(4.3, yaw=-.55, roll=.25, lookx=-.6, looky=.2, head=-8, brow=.35), k(4.65, mouth=.14), k(4.85, mouth=.05), k(5.5, sad=.4),
               k(6.1, yaw=.52, roll=0, lookx=.3, looky=0, head=-17, brow=-.1, sad=0, breath=.4))


@asset('HC-MOT-142', 'Đi cõng người', era='ALL', who='HC-CHR-002',
       basis='đi đường dài với người trên lưng: trọng tâm dồn trước, bước ngắn chắc, thân đu theo người được cõng')
def di_cong():
    return di(stride=.38, lift=.044, bounce=.018, crouch=.030, dip=.07, lean=27., bend=13., head=-18., arm=0., elbow=0., duty=.68, sway=.42, speed=.34,
              pose=dict(shrug=.45, nw=1., nx=.040, ny=.462, hn='fist', fw=1., fx=.095, fy=.474, hf='fist', neck=0., lid=.85, mouth=.10, brow=-.15))


@asset('HC-MOT-143', 'Dắt trẻ, tay thấp, bước chờ', era='ALL', who='HC-CHR-017',
       basis='người lớn đi bằng nhịp trẻ con: vai trĩu về phía tay dắt, bước rút ngắn, mắt cứ ngó xuống đứa bé phía sau')
def dat_tre():
    return di(stride=.31, lift=.034, bounce=.008, crouch=.014, lean=5., bend=7., head=8., arm=17., elbow=16., duty=.71, sway=.16, speed=.27,
              pose=dict(nw=1., nx=-.145, ny=.438, hn='hold', roll=.40, yaw=-.22, lookx=-.45, looky=-.60, lid=.88, smile=.22, brow=.15, shrug=-.1, neck=9.))


@asset('HC-MOT-144', 'Lội nước, tay giơ giữ thăng bằng', era='ALL', who='HC-CHR-024',
       basis='lội ruộng, lội đầm: nước cản nên gối đẩy tới trước, chân nhấc chậm khỏi mặt nước, hai tay giơ ngang khuỷu, dò đáy rồi mới dồn sức')
def loi_nuoc():
    return di(stride=.35, lift=.120, bounce=.005, crouch=.036, lean=9., bend=8., head=5., arm=0., elbow=0., duty=.74, sway=.34, dip=.05, speed=.19,
              pose=dict(nw=1., nx=-.170, ny=.655, hn='open', fw=1., fx=.265, fy=.690, hf='open', shrug=.55, looky=-.65, lookx=.3, lid=.95, brow=.15, neck=9.))


@asset('HC-MOT-145', 'Đi tuyết, rút chân cao từng bước', era='ALL', who='HC-CHR-013',
       basis='tuyết quá gối: chân phải rút thẳng lên rồi mới bước, thân chúi, một tay giữ cổ áo, tay kia đánh mạnh lấy đà')
def di_tuyet():
    return di(stride=.36, lift=.165, bounce=.014, crouch=.024, kick=.045, lean=15., bend=9., head=3., arm=36., elbow=44., duty=.66, sway=.30, dip=.06, speed=.24,
              pose=dict(nw=1., nx=.098, ny=.690, hn='fist', shrug=.75, lid=.62, brow=-.30, mouth=.06, looky=-.2, neck=9.))


@asset('HC-MOT-146', 'Người mù dò đường bằng gậy', era='ALL', who='HC-CHR-007',
       basis='người mù đi bằng tai: lưng thẳng, mặt hơi ngẩng, mắt khép, gậy đưa trước, bàn chân đặt êm trước khi dồn sức')
def nguoi_mu():
    return di(stride=.26, lift=.024, bounce=.003, crouch=.010, lean=-4., bend=1., head=-10., arm=0., elbow=0., duty=.77, sway=.05, speed=.19,
              pose=dict(fw=1., fx=.315, fy=.500, hf='hold', nw=1., nx=.120, ny=.520, hn='open', lid=.03, roll=-.40, brow=.30, neck=3., yaw=.25, smile=.05))


@asset('HC-MOT-147', 'Lùi từng bước, mắt không rời', era='ALL', who='HC-CHR-010', base='HC-MOT-010', cham=4.15, kem=((5.2, 'set', dict(rx=-.35, lnx=-.40, lfx=-.30), dict(fade=.3)),),
       basis='gặp điều không dám quay lưng lại: hai tay nâng nửa chừng, lùi gót trước, bước ngắn dần, lưng đụng vật cản thì bắn vai lên')
def lui_buoc():
    return cu(6.0, k(0, BUONG, lean=2, bend=4, neck=6, head=0, yaw=.40, lookx=.6, lid=1, brow=0, shrug=0, roll=0, breath=0, mouth=0, looky=0, sad=0),
              k(.35, lid=1.3, brow=.6, breath=1.2, shrug=.4, lean=-3, head=-4), k(.75, Nv(.105, -.115, .2, 'open'), Fv(.180, -.085, .1, 'open'), lean=-5, bend=5, shrug=.6),
              *buoc(.95, .52, (-.05, .055), ('n', -.180), ('f', -.075), ('n', -.300), ('f', -.200), ('n', -.400), ('f', -.300), lift=.026, nhon=4, ry=-.026, nhun=.008),
              k(2.0, sad=.4, mouth=.05), k(2.9, Nv(.100, -.130, .2), Fv(.175, -.105, .1), lid=1.2, breath=-.5), k(3.5, Nv(-.020, -.150, .2), breath=1.), k(3.95, Nv(-.170, -.140, 0, 'open'), lookx=.6),
              k(4.15, rx=-.368, shrug=1.2, lid=1.45, brow=1.0, head=-8, lean=-1), k(4.32, rx=-.350, shrug=.8), k(4.75, Nv(-.150, -.190, 0, 'flat'), Fv(-.050, -.205, 0, 'flat'), yaw=-.40, lookx=-.7, brow=.4), k(5.25, yaw=.42, lookx=.7, lid=1.25, brow=.7), k(6.0, breath=1.4, shrug=.7), fade=.3)


@asset('HC-MOT-148', 'Khiêng đòn hai người, bước đều', era='ALL', who='HC-CHR-020',
       basis='hai người một đòn: bước ngắn và cùng chân để vật treo khỏi đu, tay vịn đòn, tay giữ dây, đầu nghiêng tránh đòn')
def khieng():
    return di(stride=.35, lift=.040, bounce=.021, crouch=.034, dip=.02, lean=7., bend=8., head=-3., arm=0., elbow=0., duty=.66, sway=-.10, speed=.38,
              pose=dict(shrug=.55, roll=-.65, yaw=.62, nw=1., nx=.165, ny=.500, hn='fist', fw=1., fx=.205, fy=.815, hf='flat', lid=.85, brow=-.25, neck=4., mouth=.05))


@asset('HC-MOT-149', 'Đi bụng bầu, tay đỡ lưng', era='ALL', who='HC-CHR-012',
       basis='những tháng cuối: lưng ngả sau, chân dạng và lạch bạch, một tay chống thắt lưng, tay kia che bụng')
def bung_bau():
    return di(stride=.32, lift=.030, bounce=.009, crouch=.018, lean=-10., bend=-7., head=9., arm=0., elbow=0., duty=.70, sway=.62, dip=.05, speed=.24,
              pose=dict(nw=1., nx=-.075, ny=.515, hn='flat', fw=1., fx=.150, fy=.520, hf='flat', lid=.85, smile=.12, neck=9., shrug=-.05, breath=.5))


@asset('HC-MOT-150', 'Mệt lả dần, lớp cộng chồng lên dáng đi', era='ALL', who='HC-CHR-002', base='HC-MOT-010', cung='150',
       basis='kiệt sức không đến một lúc: đầu gục trước, rồi vai, rồi gối; chốc chốc giật ngẩng lên, lần sau lên thấp hơn lần trước')
def met_la():
    keys = [k(0, lean=2, bend=3, neck=6, head=0, ry=0, shrug=0, lid=1, mouth=0, roll=0, breath=0, sad=0, brow=0, looky=0)]
    for i in range(5):                                       # năm nấc, nấc sau sâu hơn
        t, m = i * 1.9, .30 + .175 * i
        keys += [k(t + .55, breath=1.5 * m, shrug=.35 * m), k(t + 1.05, lean=2 + 15 * m, bend=3 + 19 * m, neck=6 + 9 * m, head=17 * m, ry=-.052 * m, shrug=-1.1 * m, lid=1 - .72 * m, mouth=.20 * m, roll=.5 * m * (-1) ** i, breath=-1.3 * m, sad=.8 * m, looky=-.6 * m),
                 k(t + 1.42, head=19 * m, lid=1 - .85 * m, ry=-.060 * m), k(t + 1.62, head=4 * m, neck=6 + 3 * m, lid=1 - .30 * m, brow=.5 * m, ry=-.030 * m, roll=.1 * m), k(t + 1.88, head=10 * m, lid=1 - .5 * m, brow=0)]
    return cu(10.0, *keys, fade=.5, add=True, tre=0)


@asset('HC-MOT-151', 'Đi chống nạng', era='ALL', who='HC-CHR-009',
       basis='nạng dưới nách bên đau: vai đội lên, thân đu qua nạng, chân đau co nhẹ không dám dồn sức, chân lành bước ngắn')
def chong_nang():
    return di(stride=.33, lift=.060, bounce=.030, crouch=.012, kick=.055, limp=.90, lean=11., bend=5., head=4., arm=22., elbow=30., duty=.62, sway=.35, dip=.18, speed=.25,
              pose=dict(shrug=.95, nw=1., nx=.085, ny=.500, hn='fist', roll=.20, lid=.85, brow=-.35, smile=-.3, looky=-.35, neck=7.))


@asset('HC-MOT-152', 'Đi loạng choạng không giữ được thẳng', era='ALL', who='HC-CHR-020',
       basis='say, sốt hay kiệt sức: hông lắc trước thân lắc sau, tay quơ tìm chỗ vịn, đầu lúc nào cũng tới muộn')
def loang_choang():
    return di(stride=.30, lift=.062, bounce=.020, crouch=.030, kick=.03, dip=.42, lean=10., bend=9., head=11., arm=52., elbow=8., duty=.64, sway=1.65, limp=.25, speed=.30,
              pose=dict(lid=.48, mouth=.14, sad=.3, neck=10., roll=.2, looky=-.3, shrug=-.35, breath=.4))


@asset('HC-MOT-153', 'Đi nép tường, liếc ngang', era='ALL', who='HC-CHR-034',
       basis='không muốn ai thấy: lưng dán tường, hai bàn tay áp ra sau, chân lần từng bước ngang, chỉ có mắt là chạy trước')
def nep_tuong():
    return di(stride=.23, lift=.018, bounce=.003, crouch=.022, lean=-7., bend=-3., head=-2., arm=0., elbow=0., duty=.76, sway=0., speed=.15,
              pose=dict(yaw=.02, nw=1., nx=-.185, ny=.545, hn='flat', fw=1., fx=.180, fy=.545, hf='flat', lookx=1.0, lid=1.12, brow=.25, shrug=.30, neck=0., breath=1.3, smile=-.25))


@asset('HC-MOT-154', 'Chạy ôm vật trước ngực, ngoái lại', era='ALL', who='HC-CHR-016',
       basis='cứu một vật quý khỏi mưa, khỏi lửa, khỏi người đuổi: hai tay khóa vật vào ngực nên chạy bằng vai và gối, mặt ngoái hẳn ra sau')
def chay_om():
    return di(stride=.70, lift=.095, bounce=.034, crouch=.018, kick=.095, lean=17., bend=9., head=-6., arm=0., elbow=0., duty=.44, sway=.40, speed=1.02,
              pose=dict(**Nv(.150, -.105, 0, 'flat'), **Fv(.125, -.215, 0, 'hold'), shrug=.60, yaw=-.80, lookx=-.7, looky=.05, lid=1.25, brow=.60, mouth=.18, neck=4., sad=.35))


@asset('HC-MOT-155', 'Bước duyệt binh vụng, tay chân cùng bên', era='ALL', who='HC-CHR-010',
       basis='đội dân tập bước đều: căng quá nên tay phải đi với chân phải, gối cứng, cằm hếch, tin chắc là mình làm đúng')
def duyet_binh():
    return di(stride=.46, lift=.135, bounce=.022, crouch=.0, lean=-6., bend=-6., head=-7., arm=-50., elbow=4., duty=.60, sway=.0, dip=.0, speed=.46,
              pose=dict(neck=0., shrug=.25, lid=1.1, brow=-.20, smile=-.30, breath=1.4, looky=.1, yaw=.40, hn='flat', hf='flat'))


DI_156 = ((.68, .58, 2.12),)


@asset('HC-MOT-156', 'Nhảy lò cò qua các ô', era='ALL', who='HC-CHR-043', base='HC-MOT-010', tiep=(.90, 1.36, 1.82, 2.28, 2.80), kem=lenh(DI_156),
       basis='trò lò cò: co một chân, tay giơ thăng bằng, ba nhảy nhỏ, suýt đổ, một nhảy dài, chụm hai chân xuống ô cuối rồi giơ tay ăn mừng')
def lo_co():
    keys = [k(0, chan((-.05,), (.055,)), Nv(-.06, -.24, 0, 'open'), Fv(.10, -.22, 0, 'open'), rx=0, ry=0, lean=2, bend=4, neck=6, head=6, looky=-.7, lookx=.3, lid=1, brow=0, smile=.2, shrug=0, roll=0, breath=0, mouth=0, nb=-1)]
    keys += [k(.45, chan((-.080, .150, 62), (.055,)), Nv(-.200, .030, 0, 'open'), Fv(.220, .040, 0, 'open'), rx=.036, ry=-.022, shrug=.3, breath=.8)]
    x = .055
    for i, (d, h) in enumerate(((.115, .055), (.115, .055), (.125, .060), (.160, .085))):
        t = .68 + i * .46
        keys += [k(t, rx=x - .012, ry=-.050, lean=8), k(t + .12, chan(None, (x + d * .5, h * .9, 26)), ry=.010 + h, rx=x + d * .5, lean=5), k(t + .22, chan(None, (x + d, 0, 0)), rx=x + d - .012, ry=-.012, lnx=x + d - .135), k(t + .32, ry=-.046)]
        x += d
    keys += [k(1.62, roll=.4, lean=1), k(2.18, Nv(-.215, .110), Fv(.160, -.120), roll=-.7, lean=-6, lid=1.35, brow=.9, mouth=.2), k(2.42, roll=.3, lean=12), k(2.60, chan((x - .02, .075, 10), (x + .06, .075, 10)), Nv(-.130, .200), Fv(.150, .210), rx=x + .02, ry=.055),
             k(2.80, chan((x - .045,), (x + .060,)), Nv(-.150, .040), Fv(.230, .030), rx=x, ry=-.090, lean=20, roll=0, mouth=0), k(3.10, Nv(-.080, .250, 0, 'open'), Fv(.130, .255, 0, 'open'), ry=.004, lean=-3, smile=1.0, brow=.6, lid=.85, head=-8, looky=.3, mouth=.25), k(3.5, dict(tnp=20, tfp=20), ry=.020), k(3.7, dict(tnp=0, tfp=0), ry=0),
             k(4.1, BUONG, lean=2, bend=4, head=0, smile=.7, mouth=0, brow=.2, looky=0, lid=1)]
    return theo(DI_156, cu(4.4, *keys, fade=.22, tre=.45))


@asset('HC-MOT-157', 'Đi giày quá rộng, lẹp kẹp', era='ALL', who='HC-CHR-043', kem=((0, 'set', dict(giay=1.), dict(fade=.01)),),
       basis='giày của người khác: chân nhấc mà giày chưa chịu nhấc, gót tuột ra khỏi miệng giày, mũi giày quệt đất rồi vỗ bẹp xuống; một tay túm quần kéo gối lên, mắt canh hai mũi giày')
def giay_rong():
    return di(stride=.32, lift=.030, bounce=.022, crouch=.040, dip=.18, kick=.085, lean=6., bend=12., head=13., arm=0., elbow=0., duty=.66, sway=.70, speed=.27, limp=.12,
              pose=dict(giay=1., looky=-.8, lookx=.35, lid=1., brow=.35, smile=-.25, wry=.35, neck=11., shrug=.35, press=.5, **Nv(.060, -.200, 0, 'fist', -1), **Fv(.130, -.235, .1, 'open')))


@asset('HC-MOT-158', 'Đi vênh váo ưỡn ngực', era='ALL', who='HC-CHR-020',
       basis='người vừa được chút quyền: ngực đi trước, tay chống sườn, bước dài mà chậm cho người ta kịp nhìn')
def venh_vao():
    return di(stride=.48, lift=.060, bounce=.020, crouch=.0, lean=-12., bend=-9., head=-9., arm=32., elbow=26., duty=.66, sway=.36, kick=.02, speed=.33,
              pose=dict(nw=1., nx=.052, ny=.522, hn='fist', lid=.52, brow=.40, smile=.35, wry=.40, neck=0., shrug=-.15, breath=1.6, looky=-.15))


# ================================================================ bếp núc, giặt giũ, lau chùi
@asset('HC-MOT-159', 'Ngồi quạt bếp', era='ALL', who='HC-CHR-006',
       basis='bếp than, bếp củi ướt: tay quạt nhanh từng tràng, tay che khói, nheo mắt, đẩy củi, quay đi ho rồi lại quạt')
def quat_bep():
    keys = [k(0, XOM, N(.265, .270, h='hold'), F(.170, .300, h='relax'), lean=18, bend=17, neck=6, head=6, looky=-.5, lookx=.3, lid=.8, brow=-.1, roll=0, shrug=.15, breath=0, mouth=0, yaw=.40)]
    for i in range(9):
        keys += [k(.18 + i * .30, N(.335, .235)), k(.33 + i * .30, N(.262, .300))]
    keys += [k(2.4, lid=.45, brow=-.5, head=0), k(3.00, F(.215, .480, h='flat'), yaw=-.10, head=-6, roll=.35, lid=.10, lean=9), k(3.30, bend=24, mouth=.25, shrug=.6), k(3.45, bend=18, mouth=.05), k(3.60, bend=25, mouth=.25, shrug=.7), k(3.80, bend=17, mouth=0, shrug=.1),
             k(4.40, F(.400, .110, h='hold'), N(.255, .260), yaw=.40, roll=0, lid=.7, lean=26, head=2), k(4.60, F(.370, .115)), k(4.80, F(.415, .105)), k(5.15, F(.170, .300, h='relax'), lean=20)]
    for i in range(4):
        keys += [k(5.40 + i * .30, N(.335, .235)), k(5.55 + i * .30, N(.262, .300))]
    keys += [k(6.3, smile=.2, lid=.9, brow=.1)]
    return lap(6.6, *keys)


@asset('HC-MOT-160', 'Khuấy nồi lớn bằng hai tay', era='ALL', who='HC-CHR-029', mieng=(.34, .44),
       basis='nồi cháo trăm người: mái chèo khuấy quay vòng cả thân, hơi nóng làm ngửa mặt, dừng múc lên xem đặc loãng')
def khuay_noi():
    keys = [k(0, chan((-.100,), (.105,)), rx=0, ry=-.020, looky=-.6, lookx=.35, lid=.8, neck=7, shrug=.15, brow=0, roll=0, breath=0, mouth=0, smile=0, yaw=.42)]
    for i in range(25):
        a = math.tau * i / 8
        keys.append(k(i * .2, N(.262 + .058 * math.cos(a), .600 + .022 * math.sin(a), h='fist'), F(.300 + .046 * math.cos(a), .745 + .020 * math.sin(a), h='fist'), lean=14 + 6.5 * math.cos(a), bend=9 + 2 * math.sin(a), rx=.016 * math.cos(a), roll=.18 * math.sin(a), head=3 - 3 * math.cos(a)))
    keys += [k(2.6, head=-9, lid=.35), k(3.2, lid=.8), k(5.20, N(.285, .700), F(.320, .850), lean=6, head=2), k(5.45, N(.292, .665), F(.326, .815)), k(5.65, N(.285, .700), F(.320, .850), lid=1), k(6.1, looky=-.4, lookx=.6, head=6, roll=.3, brow=.3), k(6.6, roll=0, smile=.2, brow=0),
             k(7.1, N(.300, .610), F(.330, .755), lean=18)]
    return lap(7.4, *keys)


@asset('HC-MOT-161', 'Múc cháo chia bát, chìa ra từng người', era='ALL', who='HC-CHR-029', muc=.70, rot=1.75, chia=2.75,
       basis='chia phần: vục muôi, gạt đáy muôi vào miệng nồi, rót, thêm một chút cho người nhỏ, chìa bát và nhìn vào mặt người nhận')
def muc_chao():
    return lap(4.6, k(0, chan((-.080,), (.095,)), N(.250, .640, h='hold'), F(.215, .540, h='hold'), rx=0, ry=-.010, lean=8, bend=10, neck=7, head=6, looky=-.5, lookx=.3, lid=.9, shrug=.1, roll=0, brow=0, smile=0, breath=0, yaw=.42),
               k(.50, N(.325, .520), lean=17, bend=13), k(.70, N(.335, .470), lean=20, shrug=0), k(.92, N(.300, .462)), k(1.10, N(.330, .560), lean=14), k(1.22, N(.345, .548)),                                    # vục, gạt đáy muôi
               k(1.55, N(.265, .690), F(.240, .580), lean=7, bend=10, head=8), k(1.75, N(.250, .678), roll=.2, looky=-.6), k(2.00, N(.262, .690)), k(2.12, N(.252, .680), smile=.25), k(2.25, N(.275, .640)),                 # rót, thêm chút nữa
               k(2.75, F(.415, .585, h='hold'), N(.255, .560), lean=17, bend=8, rx=.020, head=-2, looky=.05, lookx=.6, brow=.35, smile=.4, roll=0), k(3.10, F(.418, .575), head=5), k(3.25, head=-1), k(3.55, F(.360, .575, h='open')),
               k(3.95, F(.170, .500, h='open'), lean=8, rx=0, smile=.1, brow=0, looky=-.4), k(4.20, F(.190, .520, h='hold')))


@asset('HC-MOT-162', 'Rửa bát ngồi xổm', era='ALL', who='HC-CHR-017', chau=(.24, .10),
       basis='rửa bát ở sân giếng: xoay bát trong chậu, giơ lên soi, vẩy nước, úp sang bên, thò tay mò cái tiếp theo')
def rua_bat():
    keys = [k(0, XOM, N(.235, .130, h='flat'), F(.275, .125, h='hold'), lean=24, bend=22, neck=6, head=8, looky=-.7, lookx=.2, lid=.8, shrug=.1, roll=0, brow=0, breath=0, yaw=.40, mouth=0)]
    for i in range(12):
        a = math.tau * i / 6
        keys.append(k(.15 + i * .20, N(.262 + .026 * math.cos(a), .132 + .014 * math.sin(a)), F(.275 + .006 * math.sin(a), .118), roll=.05 * math.sin(a)))
    keys += [k(2.95, N(.200, .285, h='relax'), F(.268, .345, h='hold'), lean=15, bend=16, head=6, looky=-.35, lid=1), k(3.30, roll=.35, lid=.7), k(3.50, F(.290, .300)), k(3.62, F(.300, .225), shrug=-.1), k(3.76, F(.285, .310)), k(3.90, F(.300, .230)), k(4.05, F(.285, .300), roll=0),
             k(4.55, F(.400, .110, h='hold'), lean=28, rx=-.035, lookx=.7), k(4.75, F(.395, .140, h='open')), k(5.20, F(.275, .125, h='open'), N(.235, .130, h='flat'), lean=24, rx=-.055, lookx=.1, lid=.85), k(5.45, F(.250, .110)), k(5.65, F(.285, .115, h='hold'))]
    return lap(5.9, *keys)


@asset('HC-MOT-163', 'Lau một vật nhỏ rất lâu', era='ALL', who='HC-CHR-017', vat=(.215, .447),
       basis='lau cho có việc để nghĩ: vòng tròn nhỏ dần, hà hơi, lau lại đúng chỗ đã sạch, cầm yên mà quên cả lau')
def lau_vat():
    keys = [k(0, NGOI, F(.215, .432, h='hold'), N(.205, .487, h='flat'), lean=6, bend=14, neck=10, head=11, looky=-.65, lookx=.05, lid=.75, sad=.35, shrug=0, roll=0, breath=0, brow=0, smile=0, mouth=0, yaw=.36)]
    for i in range(16):
        a, r = math.tau * i / 5, .020 - .0007 * i
        keys.append(k(.2 + i * .17, N(.222 + r * math.cos(a), .470 + r * .8 * math.sin(a))))
    keys += [k(3.30, F(.180, .575), N(.150, .470, h='relax'), head=8, neck=12, breath=1.1), k(3.55, mouth=.16, breath=-.6), k(3.80, mouth=0), k(4.10, F(.215, .432), N(.205, .487, h='flat'), head=11, neck=10)]
    for i in range(8):
        a = math.tau * i / 5
        keys.append(k(4.3 + i * (.17 + .02 * i), N(.212 + .010 * math.cos(a), .470 + .008 * math.sin(a))))
    keys += [k(6.4, N(.224, .472), lookx=.7, looky=.05, head=2, neck=7, sad=.75, lid=.85), k(7.6, breath=1.2, shrug=.2), k(8.2, breath=-.8, shrug=-.3), k(8.6, looky=-.65, lookx=.05, head=11, neck=10, sad=.35, lid=.75, shrug=0)]
    return lap(9.0, *keys)


@asset('HC-MOT-164', 'Lau sàn bằng cây lau', era='ALL', who='HC-CHR-042',
       basis='bà lao công ca đêm: bước tới đẩy cán dài ra xa, kéo rê về sát chân, lau vòng qua chân người đang ngồi, chống cán đứng thở một nhịp')
def lau_san():
    keys = [k(0, chan((-.100,), (.120,)), N(.205, .455, h='fist'), F(.150, .610, h='fist'), rx=-.040, ry=-.020, lean=6, bend=10, neck=8, head=12, looky=-.9, lookx=.2, lid=.8, shrug=.1, roll=0, breath=0, brow=0, yaw=.55, nb=-1, fb=-1)]
    for i in range(3):
        t, s = i * 1.35, (-1) ** i
        keys += [k(t + .12, rx=-.048, lean=4), k(t + .60, N(.470, .335), F(.375, .465), chan((-.100, 0, 26), (.170,)), rx=.050, ry=-.052, lean=33, bend=16, head=0, roll=.30 * s, lookx=.75, breath=-.6), k(t + .74, N(.462, .345), F(.368, .475)),       # đẩy hết tầm, chân sau nhón
                 k(t + 1.22, N(.205, .455), F(.150, .610), chan((-.100,), (.120, 0, -10)), rx=-.040, ry=-.020, lean=6, bend=10, head=12, roll=-.30 * s, lookx=.2, breath=.8), k(t + 1.35, tfp=0)]
    keys += [k(4.65, N(.205, .640, h='fist'), F(.235, .715, h='fist'), lean=9, bend=15, neck=12, head=8, rx=-.010, shrug=.45, lid=.35, breath=1.3, roll=.2), k(5.35, breath=-1.2, shrug=-.1, mouth=.08), k(5.80, lookx=.8, looky=-.1, lid=.9, head=0, mouth=0, brow=.3), k(6.35, looky=-.9, lookx=.3, brow=0, head=10)]
    return lap(6.9, *keys)
