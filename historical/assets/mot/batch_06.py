"""Chuyển động 115–139: nửa sau phim Thế chiến II, phim Thế chiến III giả tưởng, và các dáng ngồi nằm quỳ dùng chung.

Cách dùng cho đạo diễn (số đo theo H, gốc ở đất giữa hai chân):
- Nền lặp: 120 đi xe đạp, 121 vắt ga, 122 quân nhân trong áo dân, 133–135 và 137–140 các dáng ngồi nằm bò.
- 120 không tự dời chỗ: phông trôi khi đạp, đứng lại ở giây `dung`, trôi tiếp ở giây `di`. Yên cao .53, tay lái (.335, .60), trục bàn đạp (.06, .14).
- 119 là người dắt voi, không phải con voi: rig này là người. Tay gần giữ dây ở sau lưng (-.20, .60), đặt con voi sau người chừng .8 H.
- 127 ẩn nấp trong mười nhịp .6 giây, viết cho MỘT người. Cả làng: chạy cùng clip trên từng người, lệch nhau một nhịp, ai dừng nhịp nào thì đổi nền ở giây ấy;
  bốn mươi dáng lấy từ các nền 003, 007, 009, 014, 128, 134, 137, 139, 140 nhân với bốn vai người (trẻ, đứng tuổi, già, mẹ bế con).
- Cử chỉ có dời thân: 130 chạy theo tàu tới x = +.95 H, 132 đi ba quãng tới +.59 H; cảnh PHẢI kèm các lệnh `move` ở meta `kem` (giây, quãng × chiều cao nhân vật, `dur`), chân đã tính sẵn theo đúng đường đi ấy; hết clip người đứng luôn ở chỗ mới.
- Điểm chạm: 117 mặt khay nước (.30, .44), dây phơi (.33, .80) giây 4.9 | 118 giấy ép ngực bằng tay xa (.30, .56) | 121 ga xoắn cao .585 trước ngực .30
  123 bát (.31, .47), đũa (.38, .44) trên bàn cao .42 | 124 lưng ghế (.26, .50) | 128 tờ giấy (.30, .44) bút (.29, .47) | 132 vali ôm giữa tay gần đỡ đáy (.21, .43) và tay xa vòng mép trên (.30, .585) | 136 tay chạm đất (.55, .03)
  137 nằm nghiêng, đầu ở phía trước mặt (x = +.42), mặt quay ra ống kính, má gối lên tay.
"""
from ...core.registry import asset
from .kit_dien import BET, BUONG, F, Fv, KHOANH, N, NGOI, Nv, QUY, buoc, chan, cu, dap, di, k, lap, run
from .kit_doi import lenh, theo


# ================================================================ Thế chiến II
@asset('HC-MOT-115', 'Vác bao theo hàng, nhịp chân chung', era='WW2', who='HC-CHR-020',
       basis='phu bến cảng xuống cầu ván: bao nằm trên vai gáy, chân lót nhanh và ngắn, cả hàng nhún một nhịp, tay kia vung giữ thăng bằng')
def vac_hang():
    return di(stride=.37, lift=.048, bounce=.024, crouch=.030, dip=.06, lean=13., bend=10., head=-8., arm=30., elbow=46., duty=.62, sway=-.18, speed=.56,
              pose=dict(shrug=.6, nw=1., nx=-.052, ny=.845, hn='flat', roll=.55, brow=-.25, lid=.88, mouth=.10, neck=3., nb=-1.))


@asset('HC-MOT-116', 'Giả vờ không hiểu, ngón tay ra hiệu vụng', era='WW2', who='HC-CHR-002', base='HC-MOT-010',
       basis='hai người được lệnh không nói chuyện: chỉ tai lắc đầu, giơ hai ngón rồi ba ngón, đếm lại, nhún vai quá đà; hiểu cả mà diễn như không')
def gia_vo():
    return cu(7.2, k(0, BUONG, lean=2, bend=4, neck=6, head=0, roll=0, yaw=.40, lid=1, brow=0, smile=0, wry=0, shrug=0, lookx=.5, looky=0, breath=0, mouth=0),
              k(.40, head=5, neck=9, roll=.5, brow=.6, lid=1.2, lean=6), k(.95, Nv(.018, .125, .30, 'point'), roll=.75, lookx=.3), k(1.20, Nv(.034, .125, .30)), k(1.38, Nv(.018, .127, .30)),                             # chỉ tai mình
              k(1.70, yaw=.15, roll=.2), k(1.95, yaw=.60, brow=.3, smile=-.3), k(2.20, yaw=.20), k(2.45, yaw=.42),                                                                                                        # lắc đầu hơi nhiều
              k(2.85, Nv(.060, -.110, .1, 'open'), Fv(.215, .060, 0, 'point'), roll=-.2, lookx=.6, looky=.2, lean=4), k(3.15, Fv(.232, .085)), k(3.35, Fv(.205, .050, 0, 'open')), k(3.60, looky=.1, lookx=.3, brow=-.4, head=3),   # hai, à không, ba
              k(3.85, Nv(.165, .020, .2, 'point'), Fv(.200, .020, 0, 'open'), looky=-.15, head=6), k(4.05, Nv(.185, .010, .2)), k(4.20, Nv(.168, .024, .2)), k(4.36, Nv(.190, .006, .2)), k(4.52, Nv(.172, .022, .2)), k(4.68, Nv(.195, .002, .2)),   # đếm lại ngón tay
              k(5.15, Nv(.020, -.030, .2, 'open'), Fv(.240, -.005, 0, 'open'), shrug=1.4, brow=1.0, smile=-.7, wry=.3, head=-3, neck=2, lean=-4, looky=.1, lookx=.5, roll=.3, lid=.8), k(5.75, shrug=1.3),                            # nhún vai quá đà
              k(6.10, shrug=.1, smile=.5, wry=.6, brow=.2, lookx=-.5, yaw=.10), k(6.55, lookx=.5, yaw=.45, smile=.65, lid=.9), k(7.2, BUONG, lean=2, bend=4, neck=6, head=0, roll=0, brow=0, smile=.2, wry=.2, lid=1), fade=.3)


@asset('HC-MOT-117', 'Nhấc một tờ giấy ướt bằng hai que tre', era='WW2', who='HC-CHR-035', base='HC-MOT-010', luon=1.20, nhac=2.0, phoi=4.90,
       basis='phục chế giấy tờ bị ướt: luồn hai que dưới mép, nín thở nhấc thẳng, chờ giọt cuối rơi, vắt lên dây, buông từng tay')
def giay_uot():
    return cu(6.8, k(0, N(.210, .520, h='hold'), F(.300, .520, h='hold'), lean=12, bend=14, neck=9, head=9, rx=0, looky=-.7, lookx=.2, lid=.95, shrug=.1, breath=0, brow=0, roll=0, smile=0, mouth=0),
              k(.70, N(.245, .455), F(.365, .455), lean=21, bend=17, rx=-.012), k(1.20, N(.262, .428), F(.350, .428), lean=24, breath=1.3, shrug=.35, brow=-.35, head=10), k(1.45, N(.258, .432), F(.354, .432)),
              k(2.00, N(.258, .448), F(.354, .448), lid=1.1), k(3.00, N(.250, .640), F(.348, .640), lean=9, bend=10, head=3, neck=7, looky=-.25, rx=0, breath=1.5, shrug=.5), *run(3.0, 3.6, .08, roll=(.0, .05)),
              k(3.75, looky=-.75, head=9, lid=.85), k(4.05, looky=-.75), k(4.35, looky=.2, head=0, lid=1.05), k(4.90, N(.268, .800), F(.372, .800), lean=5, bend=2, head=-9, neck=3, looky=.55, tnp=14, tfp=14, ry=.006, rx=.012),
              k(5.20, F(.330, .730, h='open'), brow=.2), k(5.45, F(.240, .600, h='relax')), k(5.60, N(.230, .745, h='open')), k(5.85, N(.150, .600, h='open'), dict(tnp=0, tfp=0), ry=0, breath=-.7, shrug=-.15, smile=.35, brow=.1, lean=2, rx=0),
              k(6.8, N(.120, .490, h='relax'), F(.160, .490, h='relax'), head=-3, looky=.35, smile=.4, lean=1, bend=3, neck=5, breath=0), fade=.36)


@asset('HC-MOT-118', 'Chạy giao giấy, trượt qua khe tường', era='WW2', who='HC-CHR-036',
       basis='đường tắt phơi quần áo giữa hai bức tường: chạy bung chân, thân nghiêng lách, tập giấy ép ngực bằng tay xa, tay gần đánh mạnh, mắt đã ở góc rẽ')
def qua_khe():
    return di(stride=.66, lift=.085, bounce=.020, crouch=.040, dip=.10, kick=.10, lean=24., bend=5., head=-15., arm=44., elbow=72., duty=.44, toe=8., sway=.55, speed=1.25,
              pose=dict(yaw=.12, shrug=.55, fw=1., fx=.300, fy=.560, hf='flat', hn='fist', lookx=.85, lid=1.12, brow=-.2, mouth=.18, neck=2., nb=0., fb=-1.))


@asset('HC-MOT-119', 'Dắt voi rón rén qua phố đêm, tay sau giữ dây, ngoái nhìn', era='WW2', who='HC-CHR-012',
       basis='cô trông thú ở Belfast dắt voi con về nhà xe lúc tối: đi trên mũi chân, một tay giữ dây sau lưng, một ngón tay lên môi bảo cả voi lẫn phố im')
def dat_voi():
    return di(stride=.38, lift=.092, bounce=.010, crouch=.028, lean=-3., bend=7., head=2., arm=0., elbow=0., duty=.70, toe=30., kick=.02, sway=.10, speed=.22,
              pose=dict(yaw=-.52, lookx=-.4, lid=1.15, brow=.55, shrug=.65, roll=.15, smile=-.2, nw=1., nx=-.200, ny=.590, hn='fist', fw=1., fx=.108, fy=.742, fk=.30, hf='point', neck=5.))


@asset('HC-MOT-120', 'Đạp xe dừng, nhìn, ghi sổ, đi tiếp', era='WW2', who='HC-CHR-005', dung=3.30, chong=3.55, ghi=4.70, di=8.20,
       basis='ông gác phòng không đi tuần bằng xe đạp cót két: bóp phanh, chống một chân, liếc hai bên, ghi một dòng cụt, đút sổ, đạp tiếp')
def dap_xe():
    lai = {**N(.325, .600, h='fist'), **F(.350, .600, h='fist')}
    keys = [k(0, lai, rx=-.030, ry=.052, lean=17, bend=11, neck=3, head=-9, yaw=.40, lookx=.2, looky=0, roll=0, lid=.95, brow=0, breath=0, shrug=.1), *dap(0, 3.2, .8, tam=(.045, .150), r=.058)]
    keys += [k(.4, roll=.12), k(.8, roll=-.12), k(1.2, roll=.12), k(1.6, roll=-.12), k(2.0, roll=.12), k(2.4, roll=-.12), k(3.0, roll=0, lean=13),
             k(3.30, lean=6, bend=4, head=-2, brow=.3, shrug=.3), k(3.55, chan((-.040, 0, 6), (.095, .160, 0)), ry=.004, rx=-.040, lean=9, roll=-.3), k(3.75, ry=.012, lean=5), k(4.05, yaw=-.40, lookx=-.5, lid=.8, brow=-.3), k(4.45, yaw=.55, lookx=.6),
             k(4.70, N(.180, .560, h='hold'), F(.235, .545, h='flat'), yaw=.36, lookx=0, looky=-.65, head=11, neck=9, bend=9, roll=0), k(5.05, N(.192, .575)), k(5.20, N(.200, .562)), k(5.35, N(.206, .576)), k(5.50, N(.214, .562)), k(5.65, N(.220, .574)), k(5.80, N(.226, .560)),
             k(6.15, N(.235, .600), looky=.1, head=-1, lookx=.7, brow=.4), k(6.55, lookx=-.2, brow=-.2, lid=.7), k(6.80, N(.226, .560), looky=-.6, head=9), k(6.95, N(.232, .552), shrug=.0, breath=1.),                                                       # chấm một chấm hết
             k(7.35, N(.075, .610, .15), F(.130, .600, .2), head=2, looky=-.2, breath=-.7, lid=.9), k(7.90, lai, head=-6, neck=4, looky=0, lean=13, bend=9, brow=0), k(8.20, chan((-.090, 0, 34), (.095, .185, 0)), ry=.030, rx=-.020, lean=22, brow=-.3, shrug=.3),
             *dap(8.4, 10., .8, tam=(.045, .150), r=.058), k(8.6, ry=.052, rx=-.030, lean=19, roll=.2), k(9.0, roll=-.2, brow=0), k(9.4, roll=.14), k(9.8, roll=0, lean=17, shrug=.1)]
    return lap(10., *keys)


@asset('HC-MOT-121', 'Vắt ga hai người, xoắn ngược chiều', era='WW2', who='HC-CHR-016', hit=1.05,
       basis='trạm giặt: hai người đứng hai đầu, mỗi người xoắn một phía, ngả người mà kéo, đổi tay, giũ một cái, nước chảy xuống chân')
def vat_ga():
    keys = [k(0, N(.285, .555, h='fist'), F(.330, .600, h='fist'), chan((-.085,), (.110,)), rx=-.012, ry=-.026, lean=4, bend=6, neck=6, head=4, looky=-.3, lookx=.4, roll=0, shrug=.15, brow=0, lid=.95, breath=0, smile=0, mouth=0)]
    for i in range(3):
        t, m = i * 1.45, .6 + .2 * i
        keys += [k(t + .28, N(.300, .530), F(.318, .635), roll=.12), k(t + .75, N(.318, .640), F(.292, .528), roll=-.45 * m, lean=-3 * m, rx=-.040 * m, shrug=.55 * m, brow=-.5 * m, breath=.9),
                 k(t + 1.05, N(.304, .652), F(.278, .520), lean=-11 * m, rx=-.066 * m, bend=2, head=9, tfp=-16 * m, lid=.55, smile=-.5 * m), k(t + 1.25, lean=-9 * m, breath=-.5), k(t + 1.45, N(.285, .555), F(.330, .600), lean=4, rx=-.012, bend=6, head=4, roll=0, shrug=.15, brow=0, tfp=0, lid=.95, smile=0)]
    keys += [k(4.60, looky=-.9, head=12), k(4.95, N(.290, .690), F(.335, .700), looky=.1, head=-4, lean=1, shrug=.5, breath=.8), k(5.15, N(.300, .500), F(.350, .505), lean=8, shrug=-.1), k(5.32, N(.290, .585), F(.338, .590), smile=.3), k(5.75, smile=.25, lookx=.7)]
    return lap(6.1, *keys)


@asset('HC-MOT-122', 'Dáng đứng quân nhân lộ ra trong áo dân', era='WW2', who='HC-CHR-013', lo=3.6, nga=1.3,
       basis='lính trốn mặc áo dân: chân chụm tay ép đường chỉ quần thành thói quen, nhớ ra thì chùng xuống, rồi cái lưng lại tự thẳng')
def quan_nhan():
    nghiem = {**chan((.004,), (.016,)), **dict(n1=0., n2=1., f1=2., f2=1., nw=0., fw=0., hn='flat', hf='flat', lean=-3., bend=-5., neck=1., head=-4., shrug=-.25, rx=.004, ry=.002, roll=0., breath=.6)}
    return lap(9.2, k(0, nghiem, lookx=0, looky=.05, lid=1, brow=-.1, yaw=.38, smile=0, mouth=0, nb=-1), k(.55, lookx=.9, lid=1.2, brow=.4), k(.90, yaw=.10, lookx=-.8), k(1.12, shrug=.5, brow=.6),
               k(1.45, chan((-.075,), (.075,)), N(.085, .470, .1, 'fist'), Fv(.06, -.262, 0, 'relax'), lean=7, bend=15, neck=12, head=6, rx=-.012, ry=-.018, shrug=.35, roll=.3, breath=-.6, yaw=.36), k(1.75, lean=5, bend=13),
               k(2.10, lookx=.4, looky=.4, mouth=.13, smile=-.5, head=-2, brow=.3, lid=.85), k(2.50, tfp=-22), k(2.62, tfp=0), k(2.80, tfp=-22), k(2.92, tfp=0), k(3.10, mouth=.13, roll=.4),                                       # huýt sáo, gõ mũi giày
               k(3.60, mouth=0, smile=0, roll=.2, looky=.1), k(4.60, bend=8, lean=3, neck=8, head=0), k(5.40, chan((-.040,), (.050,)), N(.040, .455, 0, 'flat'), bend=2, lean=0, neck=4, shrug=.0, roll=.05, lid=1), k(6.30, nghiem, lookx=.2, looky=.05), k(7.4, breath=-.2), k(8.3, breath=.7))


@asset('HC-MOT-123', 'Bày bàn ăn, đặt đũa thẳng hàng', era='WW2', who='HC-CHR-017', base='HC-MOT-010', bat=.95, dua=2.20, ngam=3.45, nhich=4.45,
       basis='bữa cơm thiếu một người vẫn dọn đủ chỗ: đặt bát, rút đôi đũa giơ lên so cho bằng, đặt xuống vuốt thẳng, cúi ngang mặt bàn mà ngắm, nhích một li, phủi tay')
def bay_ban():
    return cu(7.8, k(0, N(.205, .600, h='hold'), F(.290, .600, h='hold'), lean=7, bend=9, neck=8, head=7, looky=-.5, lookx=.3, rx=0, ry=0, roll=0, shrug=.1, lid=1, brow=0, smile=0, breath=0, wry=0, nb=-1, fb=-1),
              k(.78, N(.262, .474), F(.355, .476), lean=20, bend=13), k(.95, N(.262, .462), F(.355, .464), shrug=-.05), k(1.20, N(.225, .540, h='relax'), F(.310, .540, h='relax'), lean=11, bend=9),                                    # bát, hai tay
              k(1.50, N(.300, .555, h='hold'), F(.335, .520, h='fist'), lean=8, looky=-.4), k(1.78, N(.255, .760, h='hold'), lean=2, bend=5, head=-4, neck=5, looky=.1, breath=.8), k(1.98, N(.262, .748)),                               # rút đôi đũa, giơ ngang mắt so hai đầu
              k(2.20, N(.350, .446), lean=23, bend=13, head=9, neck=8, looky=-.7, breath=-.2, shrug=-.05), k(2.36, N(.350, .438)), k(2.62, N(.300, .452, h='flat'), F(.330, .500, h='relax')), k(2.95, N(.405, .452), lean=26), k(3.05, N(.405, .478)),     # đặt, vuốt dọc cho thẳng
              k(3.45, chan((-.095, 0, 20), (.100,)), N(.330, .480, h='flat'), F(.415, .432, h='flat'), lean=39, bend=17, neck=0, head=-22, ry=-.105, rx=-.050, looky=-.05, lookx=.8, lid=.55, brow=-.45, breath=1.), k(3.85, roll=.40, lookx=.7), k(4.10, roll=-.15),    # tì tay, mắt ngang mặt bàn
              k(4.35, N(.352, .470, h='point'), brow=-.6, wry=.3), k(4.45, N(.362, .444)), k(4.62, N(.380, .444)), k(4.76, N(.374, .446)), k(4.94, N(.386, .444)), k(5.15, N(.345, .500), brow=.2), k(5.35, smile=.3, wry=0),                      # nhích một li, rồi một li nữa
              k(5.95, chan((-.06,), (.07,)), N(.185, .600, h='flat'), F(.225, .580, h='flat'), lean=3, bend=6, neck=6, head=3, ry=0, rx=0, lid=.9, roll=.1, breath=-.4), k(6.15, N(.225, .555), F(.205, .615)), k(6.33, N(.185, .605), F(.230, .570)), k(6.50, N(.225, .558), F(.208, .612)),
              k(6.90, smile=.15, sad=.55, looky=-.35, lookx=.7, head=6), k(7.8, BUONG, lean=3, bend=5, neck=8, head=4, roll=0, sad=.5, smile=.1), fade=.34)


@asset('HC-MOT-124', 'Lật ngửa một cái ghế', era='WW2', who='HC-CHR-012', base='HC-MOT-010', nam=.70, lat=1.75, up=2.45, soi=3.4,
       basis='ghế mười năm không ai được ngồi, lật lên mới thấy chỉ xanh dưới đệm: nhấc, xoay tay này trên tay kia dưới, úp xuống bàn, cúi nhìn đáy')
def lat_ghe():
    return cu(6.0, k(0, N(.18, .47, h='open'), F(.23, .47, h='open'), chan((-.065,), (.090,)), lean=9, bend=9, neck=7, head=6, looky=-.55, lookx=.3, rx=0, ry=-.004, roll=0, shrug=.1, lid=1, brow=0, breath=0, smile=0, sad=0, yaw=.40),
              k(.70, N(.232, .515, h='fist'), F(.355, .300, h='hold'), lean=29, bend=18, ry=-.050, rx=-.020), k(1.00, brow=-.2, breath=.9, shrug=.0), k(1.38, N(.215, .640), F(.330, .470), lean=5, bend=6, ry=-.020, rx=-.035, shrug=.45, looky=-.2, head=1),
              k(1.75, N(.330, .720), F(.215, .505), lean=-3, bend=3, rx=-.050, roll=-.3, brow=-.5), k(2.05, N(.385, .600), F(.185, .600), lean=6, rx=-.025), k(2.45, N(.395, .430), F(.225, .470), lean=21, bend=14, rx=-.010, shrug=-.05, roll=0, brow=0, breath=-.3), k(2.60, N(.388, .445), F(.220, .482)),
              k(2.95, N(.330, .600, h='relax'), F(.215, .520, h='hold'), lean=13), k(3.40, N(.300, .575, h='flat'), lean=26, bend=18, head=12, looky=-.8, lid=1.15, brow=.4), k(3.85, N(.352, .560), lookx=.5), k(4.20, N(.300, .566), lookx=.2), k(4.55, N(.325, .560, h='point'), brow=.7, mouth=.10, breath=1.1),
              k(5.05, sad=.85, brow=.2, mouth=0, head=8, lid=.8), k(6.0, N(.240, .540, h='flat'), F(.215, .505), lean=12, bend=12, head=7, neck=9, sad=.6, breath=0, lid=.85), fade=.34)


@asset('HC-MOT-125', 'Đọc báo như diễn trò, tay múa thành thuyền, thành máy bay', era='WW2', who='HC-CHR-008', base='HC-MOT-010', thuyen=2.2, bay=4.3, chao=6.7,
       basis='người đọc báo cho cả xóm mù chữ: tin biển thì tay thành sóng, tin trời thì tay thành cánh, hết tin thì cúi chào')
def doc_bao():
    return cu(8.0, k(0, Nv(.120, -.020, .15, 'hold'), Fv(.235, .000, 0, 'hold'), lean=1, bend=2, neck=6, head=3, looky=-.1, lookx=.2, lid=1, brow=0, mouth=0, smile=0, rx=0, ry=0, roll=0, shrug=.05, breath=0, yaw=.40),
              k(.35, breath=1.3, shrug=.35, head=-5), k(.60, mouth=.30, brow=.6, lean=-4, looky=-.05), k(.85, mouth=.10), k(1.05, mouth=.32), k(1.25, mouth=.08), k(1.45, mouth=.28, brow=-.3, lean=6, head=6), k(1.65, mouth=.05),
              k(1.95, Nv(.080, -.070, .2, 'hold'), Fv(.190, -.030, 0, 'flat'), looky=-.1, lookx=.6, brow=.5, lid=1.15), k(2.20, Fv(.215, .050), roll=.35, rx=.012, mouth=.2), k(2.50, Fv(.250, -.060), roll=-.35, rx=-.010), k(2.80, Fv(.262, .070), roll=.4, rx=.016, mouth=.25), k(3.10, Fv(.285, -.050), roll=-.4, rx=-.006),
              k(3.40, Fv(.292, .020), roll=0, mouth=.05, looky=0), k(3.70, Fv(.130, .100, .1, 'flat'), lean=-6, bend=0, head=-8, looky=.7, brow=.8, breath=1.),
              k(4.30, Fv(.180, .235, 0, 'flat'), mouth=.35, tnp=20, tfp=20, ry=.018, looky=.9, lookx=.4), k(4.65, Fv(.285, .090), lean=9, looky=.2, tnp=0, tfp=0, ry=-.010, rx=.024), k(4.90, Fv(.262, -.120), lean=19, bend=12, looky=-.4, ry=-.040, shrug=.4, brow=-.3), k(5.15, Fv(.290, .040), lean=10, looky=.2), k(5.45, Fv(.170, .240), lean=-5, looky=.9, head=-10, ry=0),
              k(5.75, Fv(.200, .110, 0, 'open'), looky=.3, mouth=.30), k(6.05, Fv(.250, .000, 0, 'open'), lean=2, head=0, looky=0, mouth=0, smile=.6, brow=.4, yaw=.25), k(6.35, breath=1., head=-4),
              k(6.70, Nv(.000, -.130, .1, 'hold'), Fv(.100, -.110, .1, 'flat'), lean=34, bend=22, head=12, lid=.3, rx=-.045, smile=.5), k(7.10, lean=33), k(8.0, Nv(.10, -.10, .15, 'hold'), Fv(.14, -.16, 0, 'relax'), lean=2, bend=3, head=0, lid=1, rx=0, smile=.5, brow=.1), fade=.32)


@asset('HC-MOT-126', 'Đi rừng tiếp tục dáng cúi, tay dò đường', era='WW2', who='HC-CHR-027',
       basis='đi trong rừng rậm không có lối: thân gập thấp dưới cành, tay trước rẽ lá, tay sau xòe giữ thăng bằng, chân nhấc qua rễ rồi mới đặt gót')
def di_rung():
    return di(stride=.42, lift=.098, bounce=.006, crouch=.088, kick=.02, lean=37., bend=17., head=-32., arm=0., elbow=0., duty=.72, sway=.10, speed=.27,
              pose=dict(neck=-4., fw=1., fx=.460, fy=.475, hf='open', nw=1., nx=-.045, ny=.335, hn='open', lookx=.3, looky=.2, lid=1.12, brow=-.15, shrug=.3, roll=-.15))


# ================================================================ Thế chiến III giả tưởng
@asset('HC-MOT-127', 'Ẩn nấp trong mười nhịp, dừng nhịp nào thành dáng ấy', era='WW3', who='HC-CHR-037', base='HC-MOT-010', nhip=.60,
       basis='báo động bằng tay giơ, không tiếng: khựng, ngoái, vơ đồ, lách sang, dán lưng, khom, thụp, thu chân, úp đầu, còn lại đôi mắt; cả làng dùng chung clip này, mỗi người dừng một nhịp')
def an_nap():
    n = .60
    return cu(10 * n + 1.0, k(0, BUONG, chan((-.05,), (.055,)), rx=0, ry=0, lean=2, bend=4, neck=6, head=0, yaw=.36, roll=0, lid=1, brow=0, shrug=0, lookx=0, looky=0, breath=0, mouth=0, nb=-1, fb=-1),
              k(n * .55, looky=.8, head=-9, lid=1.3, brow=.7, shrug=.35, breath=1.),                                                                                                                         # 1 khựng
              k(n * 1.5, yaw=-.55, lookx=-.7, looky=0, head=0), k(n * 2.0, N(.180, .420, h='open'), F(.240, .420, h='open'), yaw=.40, lookx=.3, looky=-.6, lean=20, bend=14, ry=-.020),                              # 2 ngoái, 3 vơ
              k(n * 2.9, N(.125, .520, h='flat'), F(.175, .500, h='flat'), lean=6, bend=12, shrug=.7), k(n * 3.45, chan((-.05,), (-.040, .05, 14)), rx=-.050), k(n * 3.9, chan((-.05,), (-.130,)), rx=-.095, ry=-.012),  # 4 lách lùi
              k(n * 4.4, chan((-.125, .045, 14), (-.130,)), rx=-.130), k(n * 4.9, chan((-.180,), (-.130,)), N(-.215, .440, h='flat'), F(-.110, .425, h='flat'), rx=-.190, lean=-6, bend=0, neck=0, head=-5, shrug=.2, yaw=.05, breath=1.5), k(n * 5.3, lookx=.9, lid=1.35),   # 5 dán lưng
              k(n * 6.0, N(-.040, .330, h='open'), F(.040, .330, h='open'), lean=33, bend=26, head=-10, ry=-.120, rx=-.185, yaw=.36), k(n * 6.9, N(-.020, .210), F(.050, .220), ry=-.335, rx=-.215, lean=28, bend=28, head=0, tnp=14, tfp=14),                            # 6 khom, 7 thụp
              k(n * 7.8, N(-.015, .250, h='hold'), F(.020, .235, h='hold'), chan((-.110,), (-.075,)), ry=-.432, rx=-.255, lean=14, bend=36, neck=16, head=16, shrug=.8, tnp=0, tfp=0),                                       # 8 thu chân
              k(n * 8.7, N(-.050, .440, .1, 'flat'), F(-.010, .420, .1, 'flat'), bend=46, neck=24, head=24, lid=.05, shrug=1.1, breath=1.8, brow=.5), k(n * 9.6, lid=1.2, looky=.75, head=15, neck=20, lookx=.3),                          # 9 úp đầu, 10 còn lại đôi mắt
              k(10 * n + .3, lookx=-.5), k(10 * n + .55, N(-.015, .250, h='hold'), F(.020, .235, h='hold')), k(10 * n + 1.0, lookx=.2, breath=1.7), fade=.2, tre=.42)


@asset('HC-MOT-128', 'Tô chì lên vết hằn cho nét cũ hiện ra', era='WW3', who='HC-CHR-035', base='HC-MOT-005', to=.60, hien=3.5, soi=4.4,
       basis='tờ lót dưới bàn vẽ giữ vết hằn của nét chì cũ: nghiêng chì tô thật nhẹ, qua lại nhanh dần, chậm hẳn khi thấy đường đầu tiên')
def to_chi():
    keys = [k(0, N(.205, .490, h='hold'), F(.250, .445, h='flat'), lean=12, bend=15, neck=9, head=13, looky=-.75, lookx=.15, lid=.95, brow=0, shrug=.1, roll=0, breath=0, mouth=0, sad=0, smile=0)]
    y, t = .480, .60
    for i in range(14):
        dt = .15 if i < 10 else .15 + .05 * (i - 9)
        keys.append(k(t, N(.232 + (.092 if i % 2 else 0) + .002 * i, y - .0022 * i), roll=.06 if i % 2 else -.06)); t += dt
    keys += [k(1.6, lean=14, head=15), k(3.10, brow=.35, lid=1.15), k(3.45, N(.318, .452), breath=1.2, brow=.7, lid=1.3, head=11), k(3.75, N(.262, .456)), k(3.95, N(.292, .450), mouth=.08),
             k(4.40, N(.265, .600, h='hold'), F(.330, .610, h='hold'), lean=5, bend=8, head=3, neck=7, looky=-.05, lookx=.3), k(4.80, F(.340, .640), N(.270, .590), roll=.4), k(5.20, F(.325, .600), N(.262, .625), roll=-.2, sad=.6, mouth=0, breath=-.5), k(5.7, smile=.3, lid=.85),
             k(6.6, N(.24, .47, h='flat'), F(.29, .46, h='flat'), lean=9, bend=12, head=8, neck=8, looky=-.4, roll=0, sad=.4, brow=.1, breath=0)]
    return cu(6.6, *keys, fade=.32)


@asset('HC-MOT-129', 'Trì hoãn bằng tay, năm kiểu cử chỉ nhỏ', era='WW3', who='HC-CHR-031', base='HC-MOT-005', moc=(.7, 2.3, 4.1, 6.0, 7.8),
       basis='người trực ban kéo dài từng giây: đẩy kính, so mép giấy, giơ một ngón xin đợi, lau vết không có trên bàn, xoay cốc cho quai thẳng')
def tri_hoan():
    return cu(9.6, k(0, N(.230, .440, h='flat'), F(.300, .440, h='flat'), lean=5, bend=8, neck=6, head=2, looky=-.1, lookx=.4, lid=1, brow=0, shrug=.05, roll=0, breath=0, mouth=0, smile=0, wry=0, yaw=.40),
              k(.70, N(.170, .660, .25, 'point'), head=4, lid=.6), k(.95, N(.178, .678, .25), head=0, brow=.3, lid=.9), k(1.35, N(.195, .620, .2)),                                                                               # 1 đẩy kính
              k(2.00, N(.235, .500, h='hold'), F(.320, .500, h='hold'), looky=-.6, head=9), k(2.30, N(.240, .446), F(.316, .446)), k(2.48, N(.240, .470), F(.316, .470)), k(2.62, N(.242, .444), F(.314, .444)), k(2.78, N(.242, .468), F(.314, .468)), k(2.92, N(.243, .444), F(.313, .444)), k(3.25, roll=.35, lid=.7),   # 2 so mép giấy
              k(3.80, F(.290, .640, h='point'), looky=.05, head=-3, lookx=.6, roll=0, brow=.6, lid=1.1, lean=2, mouth=.12), k(4.10, F(.300, .665), mouth=.12), k(4.45, mouth=0, smile=.2), k(4.90, F(.296, .655), lookx=.3), k(5.15, F(.300, .670), brow=.8),                                                             # 3 xin đợi
              k(5.60, F(.300, .450, h='flat'), N(.200, .443, h='flat'), looky=-.7, head=11, brow=-.2, lean=9), k(5.85, N(.255, .440)), k(6.05, N(.210, .440)), k(6.25, N(.262, .440)), k(6.45, N(.215, .440)), k(6.75, N(.236, .440, h='point'), brow=-.5, lid=.6), k(6.95, N(.240, .440)), k(7.10, N(.236, .440)),          # 4 lau vết không có
              k(7.55, F(.345, .480, h='hold'), N(.240, .448, h='flat'), lookx=.6, brow=0, lid=.9), k(7.80, F(.352, .470), roll=-.25), k(8.05, F(.342, .476), roll=.2), k(8.25, F(.348, .470), roll=0),                                                                                                                          # 5 xoay cốc
              k(8.60, looky=.1, head=-2, lookx=-.4, yaw=.1, brow=.2), k(8.95, lookx=.6, yaw=.40, smile=.25, wry=.4), k(9.6, F(.30, .44, h='flat'), lean=5, bend=8, head=2, brow=0, smile=.1), fade=.3)


DI_130 = ((1.75, .95, 2.40),)
DI_132 = ((.30, .17, .60), (2.10, .34, .68), (4.10, .59, 1.12))


@asset('HC-MOT-130', 'Vẫy tay từ xa rồi chạy theo tàu, hụt hơi', era='WW3', who='HC-CHR-036', base='HC-MOT-010', chay=1.75, dung=4.30, kem=lenh(DI_130),
       basis='tiễn trẻ lên toa ngủ: vẫy cao, tàu lăn bánh thì chạy với theo cửa kính, chậm lại, chống gối thở, vẫy nốt một cái không ai thấy')
def chay_tau():
    chay = buoc(1.75, .27, (-.05, .055), *[('nf'[i % 2], -.05 + .13 * (i + 1) + (.05 if i else 0)) for i in range(6)], ('n', .90), ('f', 1.00), lift=.085, nhon=30, ry=-.030, nhun=.040)
    keys = [k(0, BUONG, chan((-.05,), (.055,)), lean=0, bend=2, neck=5, head=-2, rx=0, ry=0, looky=.1, lookx=.6, brow=.3, lid=1.1, smile=.4, mouth=0, breath=0, shrug=0, roll=0, sad=0, nb=-1),
            k(.35, Fv(.120, .250, 0, 'open'), dict(tnp=22, tfp=22), ry=.018, lean=3, mouth=.15), k(.55, Fv(.190, .225)), k(.75, Fv(.080, .262)), k(.95, Fv(.190, .225)), k(1.15, Fv(.080, .262)), k(1.35, Fv(.195, .220)), k(1.55, Fv(.120, .250), smile=.1, brow=.7, lid=1.3), k(1.68, dict(tnp=0, tfp=0), ry=-.02),
            *chay, k(1.95, lean=17, bend=6, head=-6, mouth=.25, sad=.6, smile=0), k(2.3, Fv(.285, .085, 0, 'open'), Nv(-.120, -.120, 0, 'open', -1)), k(2.6, Nv(.130, -.090)), k(2.87, Nv(-.130, -.110, khuyu=-1), Fv(.290, .060)), k(3.14, Nv(.130, -.090)), k(3.41, Nv(-.110, -.130, khuyu=-1), Fv(.285, .100), lean=20), k(3.68, Nv(.090, -.130), mouth=.40), k(3.91, Fv(.200, -.020), lean=8),
            k(4.30, Nv(.120, -.235, 0, 'flat'), Fv(.150, -.235, 0, 'flat'), lean=42, bend=22, neck=0, head=2, ry=-.055, rx=.915, mouth=.35, looky=-.5, lid=.6, brow=.2, breath=1.7, shrug=.6), k(4.65, breath=-1.2, bend=27, shrug=0), k(5.0, breath=1.7, bend=21, shrug=.6), k(5.35, breath=-1.1, bend=27, shrug=0), k(5.75, breath=1.5, bend=21, shrug=.4),
            k(6.10, head=-24, looky=.2, lid=1, sad=.9, mouth=.2, breath=-.5), k(6.55, Fv(.215, .120, 0, 'relax'), lean=24, bend=14, head=-14, breath=.8), k(6.80, Fv(.235, .095)), k(7.05, Fv(.210, .125)), k(7.35, Fv(.150, -.120, 0, 'relax'), sad=1., smile=.2, mouth=.05), k(8.0, BUONG, chan((.90,), (1.00,)), lean=7, bend=10, head=2, neck=8, ry=-.004, rx=.95, mouth=0, breath=0)]
    return theo(DI_130, cu(8.0, *keys, fade=.24, tre=.5))


@asset('HC-MOT-131', 'Nói dối giấu tay sau lưng, ba mức ngượng', era='WW3', who='HC-CHR-043', base='HC-MOT-010', muc=(.5, 2.4, 4.4),
       basis='đứa trẻ giấu tay sau lưng: mức một mắt lảng, mức hai mũi chân vẽ đất, mức ba cười nhe răng còn vai lên tới tai')
def noi_doi():
    sau = {**Nv(-.075, -.236, 0, 'fist'), **Fv(-.035, -.236, 0, 'fist')}
    return cu(6.8, k(0, sau, chan((-.045,), (.050,)), lean=0, bend=0, neck=5, head=-2, yaw=.40, lookx=.5, looky=.1, lid=1.05, brow=.2, smile=.15, roll=0, shrug=.1, rx=0, breath=0, mouth=0, wry=0),
              k(.50, lookx=-.7, looky=.35, brow=.35, roll=.15), k(1.05, lookx=.5, looky=.1), k(1.35, lookx=-.6, looky=.4, smile=.3), k(1.80, breath=.9, shrug=.35),
              k(2.40, chan((-.045,), (.110, .012, 34)), yaw=.05, lookx=-.5, looky=-.5, head=9, neck=9, roll=.45, rx=-.012, smile=.1, wry=.3, lean=-2), k(2.70, lfx=.135), k(3.0, lfx=.085), k(3.3, lfx=.130), k(3.6, lfx=.090), k(3.9, chan((-.045,), (.050,)), rx=0, lookx=.7, looky=.2, head=4),   # vẽ đất
              k(4.40, Nv(-.095, -.205, .05), Fv(-.050, -.205, .05), shrug=1.35, neck=0, head=-3, smile=1.25, brow=.95, lid=1.3, lookx=.4, looky=.05, yaw=.42, roll=0, wry=0, lean=-4, bend=-3, mouth=.10), k(5.10, shrug=1.4), k(5.35, rx=.012, roll=.2), k(5.55, rx=-.012, roll=-.2), k(5.75, rx=.010, roll=.15),
              k(6.05, smile=.4, brow=.5, mouth=0), k(6.35, smile=-.35, sad=.8, shrug=.4, head=9, neck=11, looky=-.6, lookx=0, brow=0, rx=0, roll=0), k(6.8, sau, lean=2, bend=5), fade=.3)


@asset('HC-MOT-132', 'Trốn đêm ôm vali bị chào liên tục', era='WW3', who='HC-CHR-034', base='HC-MOT-010', chao=(1.60, 3.30, 6.05), kem=lenh(DI_132),
       basis='người nói dối định bỏ đi trong đêm mà cửa nào cũng còn thức: đi rón rén, khựng, gật đầu đáp lễ, lần nào cũng cười gượng hơn')
def tron_dem():
    def omx(x): return {**N(.215 + x, .430, h='hold'), **F(.300 + x, .585, h='flat')}                      # tay gần đỡ đáy vali, tay xa ôm vòng mép trên: hai tay cách nhau cả chiều cao cái vali
    ren = dict(lean=9, bend=13, neck=6, head=-2, shrug=.75, yaw=.40, lookx=.5, looky=0, roll=0, lid=1.05, brow=.1, smile=0)
    keys = [k(0, omx(0), **ren, breath=.4, mouth=0, nb=-1, fb=-1), *buoc(.30, .30, (-.05, .055), ('n', .14), ('f', .20), lift=.075, nhon=26, ry=-.030, nhun=.022), k(.90, omx(.17), **ren),
            k(1.15, omx(.145), yaw=-.35, lookx=-.7, lid=1.4, brow=1., shrug=1.1, bend=2, lean=0, head=-6), k(1.42, lookx=-.3, smile=.5), k(1.60, head=14, neck=12, lid=.7), k(1.80, head=-2, neck=6, lid=1.), k(1.98, smile=.55),                                       # khựng, gật một cái
            *buoc(2.10, .34, (.14, .20), ('n', .31), ('f', .37), lift=.075, nhon=26, ry=-.030, nhun=.022), k(2.20, ren), k(2.78, omx(.34)),
            k(3.00, yaw=.62, lookx=.9, lid=1.4, brow=1., shrug=1.2, lean=-5, bend=0, head=-5), k(3.30, N(.500, .460), F(.590, .800, h='open'), smile=.8, lookx=.6), k(3.48, F(.620, .785)), k(3.62, F(.585, .805)), k(3.76, F(.620, .785)), k(4.00, omx(.34)),            # vẫy năm đầu ngón
            *buoc(4.10, .28, (.31, .37), ('n', .46), ('f', .53), ('n', .55), ('f', .63), lift=.060, nhon=30, ry=-.034, nhun=.016), k(4.20, ren), k(4.75, omx(.50), lean=16), k(5.22, omx(.58)),
            k(5.40, yaw=-.20, lookx=-.5, lid=.6, brow=.5, shrug=.2, lean=1, bend=7, head=3, breath=1.6), k(5.75, breath=-1., shrug=-.3, sad=.4, smile=.2), k(6.05, head=17, neck=14, lid=.3, bend=16, lean=9), k(6.40, head=4, neck=8, lid=.8), k(7.0, omx(.58), sad=.5, smile=.3, lean=3, bend=9)]
    return theo(DI_132, cu(7.0, *keys, fade=.24, tre=.4))


# ================================================================ dáng ngồi, nằm, quỳ, bò dùng chung
@asset('HC-MOT-133', 'Ngồi bệt sụp xuống, hai tay buông', era='ALL', who='HC-CHR-002',
       basis='không còn việc gì để làm nữa: lưng cong như cái móc, hai chân duỗi, bàn tay ngửa bỏ trên đất, lâu mới chớp mắt')
def ngoi_sup():
    return lap(9.0, k(0, N(-.055, .040, h='relax'), F(.190, .060, h='relax'), chan((.315, .006, -46), (.365, .004, -30)), rx=-.095, ry=-.436, lean=11, bend=38, neck=19, head=20, shrug=-.75, roll=.10, lid=.62, looky=-.5, lookx=.1, sad=.55, breath=0, yaw=.34, brow=0, mouth=.04),
               k(1.8, breath=.9, bend=35, shrug=-.55), k(3.4, breath=-.9, bend=41, shrug=-.7, head=23), k(4.4, lid=.05), k(4.75, lid=.55), k(5.6, looky=-.1, lookx=.5, head=12, neck=15, lid=.75, breath=1.1, bend=41), k(6.6, looky=-.1, breath=-.4),
               k(6.9, N(-.047, .054)), k(7.05, N(-.055, .040)), k(7.6, looky=-.6, head=22, neck=19, lid=.55, bend=40, breath=-.8))


@asset('HC-MOT-134', 'Ngồi bậc cửa chống cằm chờ', era='ALL', who='HC-CHR-018', bac=.17,
       basis='trẻ con và bà già đợi người ở bậc cửa: khuỷu tì gối, má nghiêng trên nắm tay, chân gõ nhịp, đầu trượt khỏi tay rồi chống lại')
def bac_cua():
    ngoi = dict(rx=-.075, ry=-.292, **chan((.100,), (.165,)))
    return lap(9.0, k(0, ngoi, N(.226, .404, .05, 'fist'), F(.238, .398, .05, 'fist'), lean=27, bend=29, neck=6, head=-10, roll=.45, lookx=.6, looky=.05, lid=.80, brow=0, shrug=.35, smile=-.25, breath=0, yaw=.40),
               k(1.0, tfp=-20), k(1.15, tfp=0), k(1.45, tfp=-20), k(1.60, tfp=0), k(1.90, tfp=-20), k(2.05, tfp=0), k(2.6, breath=1.3, shrug=.6), k(3.3, breath=-1.2, shrug=.0, smile=-.5, lid=.55, looky=-.3),
               k(4.3, lid=.35, head=-6), k(4.75, F(.250, .330, h='relax'), head=8, neck=12, roll=-.2, lid=.15), k(4.95, head=-13, neck=4, lid=1.25, brow=.6, roll=0, looky=.1), k(5.35, F(.238, .398, .05, 'fist'), head=-9, neck=6, roll=-.40, brow=.1, lid=.85),
               k(6.2, yaw=-.30, lookx=-.5, brow=.4, lid=1.1), k(7.2, yaw=.40, lookx=.7, brow=0, lid=.85), k(7.9, breath=.8), k(8.4, breath=-.5, roll=.45))


@asset('HC-MOT-135', 'Ngồi khoanh chân trên chiếu', era='ALL', who='HC-CHR-024',
       basis='xếp bằng trên chiếu, lưng tựa vào hơi thở, hai tay ấp gối; thỉnh thoảng nhổm một bên hông đổi chỗ tê')
def khoanh_chan():
    return lap(9.6, k(0, KHOANH, N(.165, .150, h='flat'), F(.215, .145, h='flat'), lean=5, bend=9, neck=7, head=2, roll=0, lookx=.2, looky=0, lid=.95, breath=0, shrug=.05, yaw=.40, smile=.05, brow=0),
               k(1.4, breath=1.0, bend=6), k(2.8, breath=-.7, bend=10), k(3.6, lookx=.8, yaw=.55, head=0), k(4.4, head=7), k(4.7, head=1), k(5.0, head=6), k(5.3, head=1, smile=.2),                               # gật theo câu chuyện
               k(6.1, ry=-.374, rx=-.032, roll=-.3, lean=11, shrug=.35), k(6.6, ry=-.388, rx=-.049, roll=.05, lean=3, shrug=-.1, breath=-.4), k(7.4, N(.120, .185, h='relax'), F(.195, .150), looky=-.3, head=6, yaw=.36, lookx=.1), k(8.6, breath=.6, looky=-.1))


@asset('HC-MOT-136', 'Quỳ dập đầu tạ lỗi', era='ALL', who='HC-CHR-020', base='HC-MOT-008', lay=(1.0, 2.75, 4.5),
       basis='lễ khấu đầu: tay đặt trước, trán theo sau, ba lần; lần cuối ở lại dưới đất lâu hơn, vai run, không dám ngẩng')
def dap_dau():
    keys = [k(0, QUY, N(.200, .160, h='flat'), F(.235, .150, h='flat'), rx=0, lean=8, bend=6, neck=8, head=6, yaw=.70, looky=-.4, lid=.9, sad=.3, shrug=.1, breath=0, roll=0, brow=.2, mouth=0, nb=-1, fb=1), k(.42, N(.270, .140), F(.350, .085), lean=12, breath=1., shrug=.3, fb=1), k(.46, fb=-1)]
    for i, t in enumerate((.30, 2.05, 3.80)):
        keys += [k(t + .13, N(.255, .150), F(.350, .085), lean=11 + 3 * i, bend=6, breath=1., shrug=.3), k(t + .42, N(.440, .095), F(.545, .130), lean=50, bend=22, rx=.010), k(t + .66, N(.545, .036), F(.585, .040), lean=80, bend=14, neck=12, head=14, ry=-.340, rx=-.012, shrug=.5, lid=.05, breath=-.3)]
        if i < 2:
            keys += [k(t + .95, lean=79), k(t + 1.14, N(.500, .060), F(.575, .055)), k(t + 1.45, N(.300, .100), F(.350, .095), lean=22, bend=16, head=12, neck=12, ry=-.352, rx=0, lid=.55, looky=-.8, shrug=.2, sad=.6 + .2 * i)]
    keys += [*run(4.6, 5.9, .09, shrug=(.62, .13), breath=(.2, .3)), k(6.35, head=2, lid=.5, looky=.4, breath=.9), k(6.8, N(.560, .036), F(.640, .040), lean=72, bend=20, sad=1.), k(6.76, fb=-1), k(6.80, fb=1), k(7.2, fb=1)]
    return cu(7.2, *keys, fade=.36)


@asset('HC-MOT-137', 'Nằm co ngủ', era='ALL', who='HC-CHR-002', nam=1,
       basis='ngủ trên sàn thuyền, trong lán, trên toa: nằm nghiêng quay mặt ra ngoài, lưng cong, gối kéo lên bụng, má gối lên tay, giật nhẹ khi mơ')
def nam_co():
    co = chan((-.040, .012, 178), (.012, .004, 178))
    return lap(9.4, k(0, N(.352, .026, h='flat'), F(.010, .050, h='relax'), co, rx=0, ry=-.330, lean=84, bend=26, neck=6, head=50, yaw=.20, nb=-1, fb=-1, shrug=.2, lid=.02, breath=0, roll=0, looky=-.2, lookx=0, brow=0, mouth=.05, smile=0, sad=.1),
               k(1.5, breath=1.3, bend=21, ry=-.326), k(3.1, breath=-1.0, bend=28, ry=-.338, mouth=.02), k(4.6, breath=1.3, bend=21, ry=-.326, mouth=.06), k(5.9, breath=-.9, bend=28, ry=-.338), k(6.3, chan((-.066, .006, 174), (.012, .004, 178)), brow=-.3), k(6.45, co, shrug=.5, bend=31, head=44),
               k(6.9, brow=.2, sad=.5, mouth=.10), k(7.3, mouth=.03), k(7.6, mouth=.09), k(8.3, brow=0, sad=.1, breath=.4, shrug=.2, bend=26, ry=-.334, head=50))


@asset('HC-MOT-138', 'Nằm ngửa gối tay nhìn lên', era='ALL', who='HC-CHR-002', nam=1,
       basis='nằm ngửa trên mái, trên cỏ, trên sàn thuyền xem trời: tay kê gáy, một gối dựng, bàn chân kia ngoe nguẩy theo điều đang nghĩ')
def nam_ngua():
    return lap(10., k(0, N(-.330, .105, h='relax'), F(-.090, .150, h='flat'), chan((.250,), (.462, .012, -74)), rx=.0, ry=-.428, lean=-79, bend=2, neck=16, head=9, shrug=.1, lid=1, breath=0, roll=0, yaw=.34, looky=.35, lookx=.1, smile=.05, brow=.05, mouth=0),
               k(1.6, breath=1.1), k(3.2, breath=-.7), k(3.8, lookx=.6, looky=.5, brow=.3), k(4.8, tfp=-58), k(5.1, tfp=-84), k(5.4, tfp=-60), k(5.7, tfp=-82), k(6.0, tfp=-74, breath=1.0), k(6.6, lookx=-.4, looky=.4, smile=.25),
               k(7.2, F(-.030, .330, h='point'), lookx=.2, looky=.6), k(7.55, F(.015, .345)), k(7.9, F(-.020, .335)), k(8.7, F(-.090, .150, h='flat'), smile=.15, breath=-.4, brow=.05), k(9.3, lid=.4), k(9.6, lid=.95))


@asset('HC-MOT-139', 'Nằm sấp chống cằm nhòm khe', era='ALL', who='HC-CHR-033', nam=1,
       basis='trẻ con nằm sấp trên sàn gác nhìn qua kẽ ván: chống khuỷu, cằm đặt tay, ống chân đung đưa sau lưng, rồi áp mắt xuống khe')
def nam_sap():
    keys = [k(0, N(.350, .205, h='fist'), F(.380, .200, h='fist'), chan((-.300, .165, 120), (-.395, .030, 92)), rx=0, ry=-.420, lean=62, bend=-8, neck=-22, head=-26, shrug=.5, lid=1.05, breath=0, roll=0, yaw=.38, looky=-.4, lookx=.3, smile=.15, brow=.2, mouth=0)]
    for i in range(4):
        t = .55 + i * .95
        keys += [k(t, chan((-.255, .215, 140), (-.390, .045, 95))), k(t + .48, chan((-.375, .070, 100), (-.300, .185, 130)))]
    keys += [k(4.35, chan((-.360, .060, 100), (-.390, .030, 92))), k(4.6, N(.300, .040, h='flat'), F(.360, .040, h='flat'), lean=82, bend=2, neck=-8, head=6, looky=-.9, lid=1.3, brow=.6, shrug=.8, breath=1.3), k(5.4, roll=.3, lookx=.7), k(6.1, lookx=.0, roll=-.1),
             k(6.6, smile=.8, brow=.8, lid=1.1), k(7.2, N(.350, .205, h='fist'), F(.380, .200, h='fist'), lean=62, bend=-8, neck=-22, head=-26, looky=-.4, lookx=.3, shrug=.5, breath=0, roll=0, smile=.35), k(8.0, smile=.15, brow=.2)]
    return lap(8.4, *keys)
