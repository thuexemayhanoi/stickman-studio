"""Nhân vật lõi 001–022: lính thợ và dân thường Thế chiến I, nửa đầu bộ Hàm Đan."""
from ...core import parts as P
from ...core.registry import asset
from . import kit_ao as A
from . import kit_su as U

KAKI, KAKI_DAM, GIAY = '#a08c5e', '#6e6247', '#33291f'


# ================================================================ Thế chiến I
@asset('HC-CHR-001', 'Lành: lính thợ viết thư thuê', era='WW1', base='HC-MOT-001',
       basis='ảnh lính thợ Đông Dương ở Pháp 1916–1918: áo vải kaki cài khuy, quần vải, giày da; túi vải và bút chì là chi tiết hư cấu của vai')
def lanh():
    c = KAKI
    return dict(build=dict(h=1.08, head=.105, neck=.050, torso=.282, shoulder=.056, hip=.044, arm_w=.026, leg_w=.031, hand=.021, tilt=.018, hunch=3,
                           long=1.14, wide=.90, jaw=.62, eye=1.08, nose=1.1, brow_w=.85),
                skin='#e8c79c', sleeve=c, trouser=KAKI_DAM, shoe=GIAY, hair_c='#231d1c', gait='HC-MOT-017',
                wear=[('trunk', P.torso, dict(c=c, chest=.052, waist=.038, hip=.046)), ('trunk', P.pockets, dict(c='#8f7c52')), ('trunk', P.buttons, dict(c='#5e5136', v=.006)),
                      ('skirt', P.skirt, dict(c=c, length=.115, top=.048, flare=.052, folds=1)), ('skirt', P.satchel, dict(c='#b9a57c', strap_c='#6b5638', papers=3, w=.125, h=.110)),
                      ('collar', P.stand_collar, dict(c='#8f7c52', h=.030)),
                      ('hair', P.cap_hair, dict(c='#231d1c', line=50, back=-.10, volume=1.05, part=-22, fringe=.35)), ('hat', P.pencil, {})])


@asset('HC-CHR-002', 'Cả Thìn: lính thợ to tay', era='WW1', base='HC-MOT-016',
       basis='ảnh lính thợ trong nhà máy thuốc súng: áo cánh vải thô cởi cổ, dây đeo quần, tay áo xắn')
def thin():
    c = '#5f7284'
    return dict(build=dict(h=.90, head=.128, neck=.026, torso=.300, thigh=.216, shin=.214, shoulder=.092, hip=.066, arm_w=.044, leg_w=.050, hand=.033, foot=.090, belly=.006,
                           long=.98, wide=1.04, jaw=.92, eye=1.02, nose=1.25, brow_w=1.55, lip=1.2),
                skin='#d9a874', sleeve=c, sleeve_len=.52, trouser='#5b5140', shoe=GIAY, hair_c='#1f1a19', gait='HC-MOT-017',
                wear=[('far_arm', P.arm_ring, dict(side='f', c='#7c8fa0', a=.80, b=1.06, w=1.42)), ('trunk', P.torso, dict(c=c, chest=.078, waist=.066, hip=.066)),
                      ('trunk', P.open_front, dict(inner='#e3d8bf', w=.020, lo=.62)), ('trunk', P.pack_strap, dict(c='#4a3524', w=.013, v=.036)), ('trunk', P.belt, dict(c='#3a2a1e', u=-.02, half=.068, buckle='#b5a27a')),
                      ('hair', P.shaggy, dict(c='#1f1a19', line=44, volume=1.05, n=6, spike=.19)), ('near_arm', P.arm_ring, dict(side='n', c='#7c8fa0', a=.80, b=1.06, w=1.42))])


@asset('HC-CHR-003', 'Bác Tư Kèn: thợ già ngậm tẩu', era='WW1', base='HC-MOT-002',
       basis='áo khoác thợ dài cũ, mũ len và tẩu gỗ phổ biến trong khu lán thợ ở Pháp; nghề thổi kèn đám là chi tiết hư cấu')
def tu_ken():
    c = '#6d5a48'
    return dict(build=dict(h=.95, head=.118, neck=.046, torso=.262, shoulder=.060, hunch=23, arm_w=.030, leg_w=.034, age=1., long=1.10, wide=.94, jaw=.70, eye=.84, nose=1.7, brow_w=1.6, lip=.85), brow_c='#e6dfd2',
                skin='#cf9f70', sleeve=c, trouser='#4a4339', shoe='#2c241d', hair_c='#a59d92', cuff=1.15, gait='HC-MOT-019', hide_ear=True,
                wear=[('trunk', P.torso, dict(c=c, chest=.062, waist=.056, hip=.060)), ('skirt', P.skirt, dict(c=c, length=.215, top=.058, flare=.060, folds=2)), ('skirt', P.patch, dict(c='#8c7a5e', u=-.18, v=-.020, s=.020)),
                      ('trunk', P.buttons, dict(c='#3b3026', n=3, v=.012)), ('collar', P.scarf, dict(c='#7f8a7c', tail=0)), ('face', P.moustache, dict(c='#b5ada1', w=1.15, droop=.9)),
                      ('face', P.pipe, {}), ('hat', P.beanie, dict(c='#4e6157', slump=.30, line=50, ear=-4))])   # vành mũ cao để thấy đôi mày bạc


@asset('HC-CHR-004', 'Jeanne: nữ thợ nhà máy', era='WW1', base='HC-MOT-016',
       basis='ảnh nữ công nhân Pháp (munitionnettes) 1915–1918: khăn trùm tóc, tạp dề dài phủ váy, guốc gỗ')
def jeanne():
    c = '#5d7a8c'
    return dict(build=dict(h=.98, head=.112, neck=.044, torso=.262, shoulder=.054, hip=.062, arm_w=.027, leg_w=.032, hand=.020, long=1.04, wide=.94, jaw=.62, eye=1.14, nose=.85, brow_w=.78, lip=.92),
                skin='#f2d3b6', blush='#e59a86', lash=True, sleeve=c, sleeve_len=.80, trouser='#4b4a52', shoe='#3a3230', hair_c='#8a4a2c', iris='#33505f', gait='HC-MOT-017',
                wear=[('far_leg', P.clog, dict(side='f')), ('near_leg', P.clog, dict(side='n')), ('trunk', P.torso, dict(c=c, chest=.056, waist=.036, hip=.056)),
                      ('skirt', P.skirt, dict(c='#4a5f70', length=.345, top=.046, flare=.088, folds=2)), ('skirt', P.apron, dict(c='#d6c7a4', length=.340)), ('skirt', P.belt, dict(c='#b9a988', w=.014, half=.046)),
                      ('collar', P.lapel, dict(c='#5d7a8c', inner='#efe4cf', depth=.22)),
                      ('hair', P.cap_hair, dict(c='#8a4a2c', line=49, back=.10, volume=1.02, fringe=.4)), ('hat', P.kerchief, dict(c='#b4503f', line=54, puff=.34, dots='#f0dcc0'))])


@asset('HC-CHR-005', 'Viên kiểm duyệt: người đọc thư', era='WW1', base='HC-MOT-002',
       basis='trang phục viên chức bàn giấy đầu thế kỷ 20: gi lê, cổ cồn, bao tay áo đen chống mực, kính tròn')
def kiem_duyet():
    return dict(build=dict(h=1.03, head=.112, neck=.052, torso=.278, shoulder=.050, hunch=9, arm_w=.026, leg_w=.032, long=1.20, wide=.88, jaw=.58, eye=.86, nose=1.75, brow_w=.75, age=.45, lip=.8),
                skin='#ecd2b8', sleeve='#e6dfcd', trouser='#3c3a40', shoe='#1f1c1c', hair_c='#5a4a3e', gait='HC-MOT-024',
                wear=[('far_arm', P.arm_ring, dict(side='f', c='#24232b', a=.92, b=1.90, w=1.55, w2=1.30)), ('trunk', P.torso, dict(c='#e6dfcd', chest=.050, waist=.042, hip=.046)),
                      ('trunk', P.waistcoat, dict(c='#4c4650', shirt='#efe9da', chain='#b7a67a')), ('trunk', P.tie, dict(c='#7b3433')), ('collar', P.stand_collar, dict(c='#f3eee1', h=.036)),
                      ('hair', P.comb_over, dict(c='#5a4a3e')), ('face', P.glasses, dict(c='#2f2a29', r=.29)), ('near_arm', P.arm_ring, dict(side='n', c='#24232b', a=.92, b=1.90, w=1.55, w2=1.30))])


@asset('HC-CHR-006', 'Bà cụ mẹ Thìn: khăn mỏ quạ, áo tứ thân', era='WW1', base='HC-MOT-001',
       basis='y phục phụ nữ nông thôn Bắc Bộ đầu thế kỷ 20: khăn vuông đen chít mỏ quạ, áo tứ thân nâu, váy đụp đen')
def ba_cu():
    c = '#6a4630'
    return dict(build=dict(h=.79, head=.132, neck=.030, torso=.262, shoulder=.050, hunch=17, arm_w=.028, leg_w=.034, hand=.022, age=1., long=.98, wide=.94, jaw=.72, eye=.86, nose=1.0, brow_w=.7, lip=.85),
                skin='#d3a273', sleeve=c, cuff=1.25, trouser='#2a2524', shoe_type='bare', hair_c='#b7afa5', hide_ear=True, gait='HC-MOT-019',
                wear=[('trunk', P.torso, dict(c=c, chest=.066, waist=.058, hip=.064)), ('trunk', P.open_front, dict(inner='#d9c9a2', w=.024, lo=.10)), ('skirt', P.skirt, dict(c='#37312f', length=.360, top=.058, flare=.080, folds=2)),
                      ('skirt', P.front_flaps, dict(c='#7d5439', length=.235, gap=.030)), ('skirt', P.sash, dict(c='#a5853f', tail=.13, half=.064)), ('face', P.wrapped_face, dict(c='#3a3335', beak=.85, chin=-60, wide=1.07, peak=1.20))])


@asset('HC-CHR-007', 'Cô Gấm: người viết thư thuê ở làng', era='WW1', base='HC-MOT-016',
       basis='y phục thiếu nữ Bắc Bộ: nón lá chóp, khăn vấn, áo cánh nâu ngoài yếm, váy đen; vết mực là chi tiết của vai')
def gam():
    c = '#a06c44'
    return dict(build=dict(h=.92, head=.118, neck=.050, torso=.276, shoulder=.050, hip=.056, hunch=-4, arm_w=.025, leg_w=.030, hand=.019, long=1.03, wide=.92, jaw=.60, eye=1.18, nose=.8, brow_w=.72, lip=.9),
                skin='#efcda2', blush='#dd9678', lash=True, eye_in=True, sleeve=c, trouser='#26221f', shoe_type='bare', hair_c='#1f1a19', gait='HC-MOT-024',
                wear=[('trunk', P.torso, dict(c=c, chest=.052, waist=.035, hip=.050)), ('trunk', P.open_front, dict(inner='#efe4cb', w=.021, lo=.12)), ('skirt', P.skirt, dict(c='#2b2626', length=.350, top=.044, flare=.074, folds=2)),
                      ('skirt', P.front_flaps, dict(c=c, length=.185, muc=((-.004, .50, 1.15), (.006, .78, .8), (-.008, .24, .6)))), ('skirt', P.sash, dict(c='#4f7f5a', tail=.15)),
                      ('hair', P.vietnamese_turban, dict(c='#3a2f2c')), ('hat', P.conical_hat, dict(c='#c9ab6c', w=1.95, h=.80, y=.62, up=9.)), ('hat', P.hat_wear, dict(y=.62, up=9.)), ('hat', P.chin_strap, dict(c='#8a4a3a', w=.05))])


@asset('HC-CHR-008', 'Lính thợ A: áo khoác dài, mũ nỉ mềm', era='WW1', base='HC-MOT-010',
       basis='áo khoác dài phát cho lính thợ mùa đông, mũ nỉ thường dân')
def tho_a():
    c = '#5a5648'
    return dict(build=dict(h=1.03, head=.110, torso=.280, shoulder=.074, arm_w=.036, leg_w=.038, long=1.16, wide=.92, jaw=.80, eye=.92, nose=1.35, brow_w=1.5, lip=1.05),
                skin='#d6a878', sleeve=c, cuff=1.15, trouser='#3f3b35', shoe=GIAY, hair_c='#262020', gait='HC-MOT-018',
                wear=[('trunk', P.torso, dict(c=c, chest=.072, waist=.071, hip=.072)), ('skirt', P.skirt, dict(c=c, length=.335, top=.071, flare=.026, folds=0, slit=True)), ('trunk', P.buttons, dict(c='#8d8466', n=4, v=.014, lo=.02)),
                      ('trunk', P.belt, dict(c='#3b3229', u=.12, half=.066, buckle='#9a8c63')), ('collar', P.lapel, dict(c='#6b6656', inner='#b9ab8c', depth=.24)), ('hair', P.cap_hair, dict(c='#262020', line=46, back=-.12)),
                      ('face', P.stubble, dict(c='#3a2f28', a=.20)), ('hat', P.felt_hat, dict(c='#7a6d53', band='#4b4232'))])


@asset('HC-CHR-009', 'Lính thợ B: khăn quấn kín cằm, bụng tròn', era='WW1', base='HC-MOT-003',
       basis='áo bông chần và khăn len lính thợ quấn chống rét')
def tho_b():
    c = '#707b66'
    return dict(build=dict(h=.93, head=.126, neck=.022, torso=.300, thigh=.220, shin=.216, shoulder=.050, hip=.070, arm_w=.040, leg_w=.046, belly=.066, long=.96, wide=1.10, jaw=.96, eye=.90, nose=1.0, brow_w=1.0),
                skin='#e0b484', blush='#d98a6a', sleeve=c, trouser='#4c463c', shoe=GIAY, hair_c='#241e1d', gait='HC-MOT-017',
                wear=[('trunk', P.torso, dict(c=c, chest=.058, waist=.070, hip=.076)), ('skirt', P.skirt, dict(c=c, length=.120, top=.076, flare=.036, folds=0)), ('trunk', P.quilt, dict(c=c)),
                      ('hair', P.cap_hair, dict(c='#241e1d', line=54, back=.12, volume=1.015)), ('face', P.muffler, dict(c='#a8503f', wraps=3, high=-.22, tail=.17, w=.062))])


@asset('HC-CHR-010', 'Lính thợ C: rất trẻ, áo thùng thình', era='WW1', base='HC-MOT-010',
       basis='lính thợ khai tăng tuổi, mặc cỡ áo phát chung quá rộng; mũ lưỡi trai thợ')
def tho_c():
    c = KAKI
    return dict(build=dict(h=.85, head=.138, neck=.040, torso=.262, shoulder=.056, arm_w=.040, leg_w=.040, hand=.018, long=.98, wide=.98, jaw=.70, eye=1.22, nose=.7, brow_w=.8, lip=.8),
                skin='#ecc697', blush='#dc9474', sleeve='#8f8f78', cuff=1.55, trouser='#6a6a58', hem=1.25, shoe=GIAY, hair_c='#241d1c', gait='HC-MOT-017',
                wear=[('trunk', P.torso, dict(c='#8f8f78', chest=.080, waist=.078, hip=.084)), ('skirt', P.skirt, dict(c='#8f8f78', length=.180, top=.082, flare=.050, folds=0)), ('trunk', P.buttons, dict(c='#55553f', n=4, v=.010)),
                      ('trunk', P.pockets, dict(c='#7f7f69', at=((.56, .044), (.56, -.040)), w=.044, h=.050)), ('collar', P.lapel, dict(c='#a3a38b', inner='#d8caa8', depth=.20)),
                      ('hair', P.cap_hair, dict(c='#241d1c', line=36, back=-.05, fringe=.5)), ('hat', P.flat_cap, dict(c='#5b4a3a', y=.40, k=1.30))])


@asset('HC-CHR-011', 'Đốc công nhà máy: râu ghi đông, bụng lớn', era='WW1', base='HC-MOT-002',
       basis='trang phục đốc công châu Âu đầu thế kỷ 20: mũ quả dưa, gi lê, dây đồng hồ, kẹp tay áo')
def doc_cong():
    return dict(build=dict(h=1.03, head=.116, neck=.020, torso=.310, thigh=.218, shin=.214, shoulder=.090, hip=.070, arm_w=.042, leg_w=.046, belly=.078, long=1.0, wide=1.08, jaw=1.0, eye=.84, nose=1.4, brow_w=1.4, age=.35),
                skin='#eebf9e', blush='#d9785f', sleeve='#e8e1cf', trouser='#4a4640', shoe='#1f1a18', hair_c='#6b4326', gait='HC-MOT-024',
                wear=[('far_arm', P.arm_ring, dict(side='f', c='#7d3b2f', a=.48, b=.62, w=1.35)), ('trunk', P.torso, dict(c='#e8e1cf', chest=.078, waist=.068, hip=.072)), ('trunk', P.waistcoat, dict(c='#6e5a3e')),
                      ('collar', P.stand_collar, dict(c='#f3ede0', h=.026)), ('hair', P.cap_hair, dict(c='#6b4326', line=60, back=.02, volume=1.02)), ('face', P.handlebar, dict(c='#6b4326', w=1.12)), ('hat', P.bowler, {}),
                      ('near_arm', P.arm_ring, dict(side='n', c='#7d3b2f', a=.48, b=.62, w=1.35))])


@asset('HC-CHR-012', 'Nữ công nhân nhà máy: bluza thắt eo, tóc búi cao', era='WW1', base='HC-MOT-010',
       basis='áo bluza làm việc của nữ công nhân Pháp trong nhà máy 1916–1918')
def nu_cong_nhan():
    c = '#7e6f86'
    return dict(build=dict(h=1.02, head=.106, neck=.058, torso=.268, shoulder=.056, hip=.070, arm_w=.029, leg_w=.032, hand=.020, long=1.10, wide=.90, jaw=.56, eye=1.10, nose=1.1, brow_w=.70, lip=.95),
                skin='#f0d0b3', blush='#dd917c', lash=True, sleeve=c, cuff=.80, trouser='#3c3a42', shoe='#2b2422', hair_c='#c08a45', iris='#3c5a4a', gait='HC-MOT-017',
                wear=[('trunk', P.torso, dict(c=c, chest=.066, waist=.030, hip=.056)), ('skirt', P.skirt, dict(c=c, length=.360, top=.036, flare=.104, folds=3)), ('skirt', P.belt, dict(c='#3b302c', w=.026, half=.038, buckle='#b9a36a')),
                      ('trunk', P.buttons, dict(c='#e3d8c4', n=4, v=.012, lo=.28)), ('collar', P.lapel, dict(c='#93839b', inner='#efe5d4', depth=.16)),
                      ('hair_back', P.bun, dict(c='#c08a45', x=-.12, y=1.28, r=.46)), ('hair', P.cap_hair, dict(c='#c08a45', line=46, back=.05, volume=1.08, fringe=-.6))])


@asset('HC-CHR-013', 'Người lính về phép: áo choàng xẻ vạt, mũ sắt, ba lô', era='WW1', base='HC-MOT-001',
       basis='bộ binh Pháp 1916: áo choàng xanh xám vén vạt, xà cạp, mũ sắt có sống; bỏ mọi huy hiệu và vũ khí')
def linh_ve_phep():
    c = '#7f93a6'
    return dict(build=dict(h=1.06, head=.108, neck=.036, torso=.284, shoulder=.076, arm_w=.036, leg_w=.040, hunch=6, long=1.12, wide=.92, jaw=.78, eye=.94, nose=1.3, brow_w=1.15, age=.25),
                skin='#e8c6a6', sleeve=c, cuff=1.12, trouser='#6f7f8e', shoe='#3a2b20', hair_c='#5a3f2a', gait='HC-MOT-018',
                wear=[('back', P.field_pack, {}), ('far_leg', P.leg_wrap, dict(side='f', c='#93a3ae')), ('near_leg', P.leg_wrap, dict(side='n', c='#93a3ae')), ('trunk', P.torso, dict(c=c, chest=.072, waist=.058, hip=.064)),
                      ('skirt', P.skirt, dict(c=c, length=.290, top=.062, flare=.096, folds=1)), ('skirt', P.turned_flap, dict(c=c, inner='#5f7183')), ('trunk', P.belt, dict(c='#5a3f28', u=.10, half=.062, buckle='#b5a06a')), ('trunk', P.pack_strap, dict(c='#5a3f28', w=.015)),
                      ('trunk', P.buttons, dict(c='#c4b184', n=3, v=.010, lo=.30)), ('collar', P.scarf, dict(c='#c8b48c', tail=0)), ('hair', P.cap_hair, dict(c='#5a3f2a', line=44, back=-.02, volume=1.02)),
                      ('face', P.stubble, dict(c='#5a3f2a', a=.30)), ('face', P.moustache, dict(c='#5a3f2a', w=1.05, droop=.4)), ('hat', P.crest_helmet, {})])


@asset('HC-CHR-014', 'Phu trạm đưa thư ở làng quê', era='WW1', base='HC-MOT-010',
       basis='phu trạm Bắc Kỳ: áo nâu ngắn, nón chóp nhỏ quai vải, xà cạp, chân đất; túi thư vải bạt')
def phu_tram():
    c = '#7a5236'
    return dict(build=dict(h=.96, head=.112, neck=.044, torso=.262, thigh=.240, shin=.244, shoulder=.066, arm_w=.032, leg_w=.036, hand=.023, tilt=.012, long=1.04, wide=.94, jaw=.72, eye=.96, nose=1.1, brow_w=1.0, age=.25),
                skin='#c99463', sleeve=c, sleeve_len=.74, trouser='#8a7656', shoe_type='bare', hair_c='#211b1a', gait='HC-MOT-017',
                wear=[('far_leg', P.leg_wrap, dict(side='f', c='#cbbd98')), ('near_leg', P.leg_wrap, dict(side='n', c='#cbbd98')), ('trunk', P.torso, dict(c=c, chest=.060, waist=.050, hip=.056, lo=-.10)), ('trunk', P.open_front, dict(inner='#d9ac7c', w=.014, lo=.58)),
                      ('skirt', P.belt, dict(c='#a8472f', u=.06, w=.028, half=.054, knot=True)), ('skirt', P.satchel, dict(c='#8f8a68', strap_c='#4e4a34', w=.185, h=.155, u=-.10, v=-.046, papers=3)),
                      ('hair', P.cap_hair, dict(c='#211b1a', line=46, back=-.10)), ('hat', P.conical_hat, dict(c='#d2b678', w=1.22, h=.72, y=.52)), ('hat', P.chin_strap, dict(c='#a8472f', w=.075))])


@asset('HC-CHR-015', 'Nữ hộ lý: khăn trắng phủ vai', era='WW1', base='HC-MOT-011',
       basis='đồng phục hộ lý tình nguyện Pháp 1914–1918: khăn trùm trắng dài, tạp dề yếm trắng; bỏ dấu chữ thập')
def ho_ly():
    c = '#8fa3b5'
    return dict(build=dict(h=.99, head=.110, neck=.046, torso=.266, shoulder=.052, hip=.058, arm_w=.027, leg_w=.032, hand=.020, long=1.08, wide=.90, jaw=.60, eye=1.06, nose=.95, brow_w=.75, lip=.85),
                skin='#f1d5bc', blush='#e09a88', lash=True, sleeve=c, trouser='#4d5058', shoe='#2c2a2e', hair_c='#4b3021', iris='#3b4f6b', gait='HC-MOT-024', hide_ear=True,
                wear=[('trunk', P.torso, dict(c=c, chest=.054, waist=.038, hip=.054)), ('skirt', P.skirt, dict(c=c, length=.355, top=.046, flare=.080, folds=2)), ('skirt', P.apron, dict(c='#f0ede4', length=.330)), ('skirt', P.belt, dict(c='#f6f4ee', w=.018, half=.048)),
                      ('collar', P.stand_collar, dict(c='#f4f1e8', h=.030)), ('hair', P.cap_hair, dict(c='#4b3021', line=44, back=.0, volume=1.01, fringe=-.5)), ('hat', P.nurse_veil, {})])


# ================================================================ Hàm Đan 259–257 TCN
@asset('HC-CHR-016', 'Mặc: viên lại trẻ coi kho', era='CQ', base='HC-MOT-001',
       basis='viên lại nhỏ thời Chiến Quốc: áo giao lĩnh vạt phải tay hẹp, thắt lưng, búi tóc; dao cạo thẻ tre là đồ nghề chép việc')
def mac():
    c = '#5f7a74'
    return dict(build=dict(h=1.03, head=.108, neck=.050, torso=.278, shoulder=.054, hip=.046, arm_w=.026, leg_w=.032, hand=.021, tilt=.017, hunch=10, long=1.12, wide=.90, jaw=.58, eye=1.16, nose=1.0, brow_w=.80, lip=.9),
                skin='#ecc99e', sleeve=c, cuff=.86, trouser='#7d705a', shoe='#3a2f28', hair_c='#221c1c', gait='HC-MOT-017',
                wear=[('trunk', P.torso, dict(c=c, chest=.050, waist=.038, hip=.046)), ('skirt', P.skirt, dict(c=c, length=.220, top=.046, flare=.062, folds=2, hem='#c7b487')), ('trunk', P.cross_collar, dict(c='#d9cba4', w=.020)),
                      ('skirt', P.belt, dict(c='#4a3526', u=.12, w=.026, half=.046, knot=True)), ('skirt', P.tool_sheath, {}),
                      ('hair_back', P.bun, dict(c='#221c1c', x=-.26, y=1.16, r=.27)), ('hair', P.cap_hair, dict(c='#221c1c', line=54, back=-.08, volume=1.05)), ('hair', P.bun_tie, dict(c='#8a5a3a', x=-.24, y=.98))])


@asset('HC-CHR-017', 'Bà Lựu: khăn vấn cao, giỏ tre', era='CQ', base='HC-MOT-010',
       basis='dân thường nước Triệu: áo giao lĩnh dài vải mộc, khăn vấn tóc nhiều vòng; giỏ tre đeo chéo')
def luu():
    c = '#a08a70'
    return dict(build=dict(h=.91, head=.120, neck=.040, torso=.268, shoulder=.056, hip=.060, arm_w=.030, leg_w=.036, hand=.022, hunch=13, age=.85, long=1.02, wide=.96, jaw=.78, eye=.92, nose=1.2, brow_w=.85, lip=.95),
                skin='#d8a97b', sleeve=c, cuff=1.30, trouser='#5d5244', shoe='#4a3b2d', hair_c='#8d857c', brow_c='#5f564e', gait='HC-MOT-019',
                wear=[('trunk', P.torso, dict(c=c, chest=.060, waist=.050, hip=.060)), ('skirt', A.vay, dict(c=c, dai=.425, eo=.052, hong=.062, loe=.074, nep=2, vien='#6d5a47')), ('trunk', P.cross_collar, dict(c='#6d5a47', w=.024)),
                      ('skirt', P.sash, dict(c='#6e4a3c', w=.036, half=.056, tail=.12)), ('skirt', P.basket, {}), ('hair', P.cap_hair, dict(c='#8d857c', line=54, back=-.16, volume=1.04)), ('hat', P.tall_wrap, dict(c='#7a5a66', h=.56, stripe='#b99aa0', y0=.74))])


@asset('HC-CHR-018', 'Bé Tảo: áo người lớn quét đất', era='CQ', base='HC-MOT-016',
       basis='trẻ nhỏ thời cổ để hai chỏm tóc; áo người lớn mặc lại là chi tiết của vai')
def tao():
    c = '#8a6d52'
    return dict(build=dict(h=.57, head=.190, neck=.018, torso=.270, thigh=.200, shin=.200, shoulder=.062, hip=.060, arm_w=.052, leg_w=.050, upper=.150, fore=.140, hand=.030, foot=.090, long=.96, wide=1.02, jaw=.78, eye=1.16, nose=.6, brow_w=.75, lip=.8),
                skin='#edc598', blush='#dc8f6e', sleeve=c, cuff=1.55, trouser='#6b5a44', shoe_type='bare', hair_c='#241d1c', gait='HC-MOT-022',
                wear=[('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.10)), ('trunk', P.torso, dict(c=c, chest=.082, waist=.080, hip=.092)), ('skirt', P.skirt, dict(c=c, length=.420, top=.088, flare=.120, folds=3, hem='#5d4836')), ('trunk', P.cross_collar, dict(c='#c9b185', w=.034)),
                      ('skirt', P.belt, dict(c='#c2a468', u=.16, w=.030, half=.082, knot=False)), ('skirt', P.patch, dict(c='#b08f63', u=-.22, v=.050, s=.034)), ('hair', P.cap_hair, dict(c='#241d1c', line=52, back=.02, volume=1.04, fringe=.6)),
                      ('hair', P.tufts, {}), ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.10))])


@asset('HC-CHR-019', 'Quan Hứa: quan coi kho, áo rộng dần', era='CQ', base='HC-MOT-002',
       basis='quan nhỏ thời Chiến Quốc: áo dài giao lĩnh tay rộng, mũ quan tấm dẹt ngửa ra sau, quai buộc cằm; dáng áo rộng vì người gầy đi')
def hua():
    c = '#4a4560'
    return dict(build=dict(h=1.12, head=.102, neck=.052, torso=.290, shoulder=.064, arm_w=.032, leg_w=.034, hand=.021, hunch=4, age=.60, long=1.22, wide=.86, jaw=.56, eye=.88, nose=1.45, brow_w=.95, lip=.85),
                skin='#dfb88e', sleeve=c, cuff=1.2, trouser='#3d3947', shoe='#26211f', hair_c='#3b3432', gait='HC-MOT-024',
                wear=[('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.085, lining='#8a4a3c')), ('trunk', P.torso, dict(c=c, chest=.070, waist=.066, hip=.074)), ('skirt', P.skirt, dict(c=c, length=.400, top=.070, flare=.100, folds=4, hem='#8a4a3c')),
                      ('trunk', P.cross_collar, dict(c='#8a4a3c', w=.028)), ('skirt', P.sash, dict(c='#2c2834', w=.040, half=.066, tail=.24)), ('hair', P.cap_hair, dict(c='#3b3432', line=54, back=-.04, volume=1.03)),
                      ('face', P.wisp_beard, dict(c='#4b4340', length=.75)), ('hat', U.mu_quan, dict(c='#25222a', trim='#7d3b2f', toc='#3b3432', dai=.92, ban=.42, cao=.34)), ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.085, lining='#8a4a3c'))])


@asset('HC-CHR-020', 'Khuyển: người bán thịt vai rộng', era='CQ', base='HC-MOT-010',
       basis='người buôn bán ở chợ thời cổ: áo cộc giao lĩnh, tạp dề da, tóc búi; một ống tay xắn là chi tiết của vai')
def khuyen():
    c = '#8a4f3a'
    return dict(build=dict(h=1.02, head=.110, neck=.014, torso=.300, thigh=.222, shin=.218, shoulder=.168, hip=.062, arm_w=.052, leg_w=.052, hand=.032, foot=.090, hunch=13, belly=.018, long=.94, wide=1.08, jaw=1.06, eye=.80, nose=1.5, brow_w=1.9, lip=1.15),
                skin='#c98f62', sleeve=c, sleeve_len_n=.42, trouser='#4c4238', shoe='#2f261f', hair_c='#1f1918', gait='HC-MOT-017',
                wear=[('trunk', P.torso, dict(c=c, chest=.138, waist=.080, hip=.066)), ('trunk', P.cross_collar, dict(c='#4e2f25', w=.026, depth=.44)), ('skirt', P.skirt, dict(c=c, length=.140, top=.070, flare=.074, folds=2)),
                      ('skirt', P.apron, dict(c='#6b4a30', length=.200)), ('skirt', P.belt, dict(c='#2f221a', u=.10, w=.034, half=.072, knot=True)), ('hair_back', P.bun, dict(c='#1f1918', x=-.34, y=1.02, r=.30)),
                      ('hair', P.cap_hair, dict(c='#1f1918', line=48, back=-.20, volume=1.05)), ('face', P.beard, dict(c='#2a201d', length=.10, w=1.0)), ('face', P.moustache, dict(c='#2a201d', w=1.1, droop=.6)),
                      ('near_arm', P.arm_ring, dict(side='n', c='#a5664c', a=.50, b=.80, w=1.50))])


@asset('HC-CHR-021', 'Lính Đỗ: mũ da lệch, giáp da tấm', era='CQ', base='HC-MOT-010',
       basis='bộ binh thời Chiến Quốc: giáp da phiến buộc dây, mũ da, áo ngắn, xà cạp; phục trang sân khấu, không vũ khí')
def do():
    c = '#9a5a44'
    return dict(build=dict(h=.99, head=.114, neck=.040, torso=.280, shoulder=.072, arm_w=.034, leg_w=.038, hand=.024, long=1.0, wide=.98, jaw=.76, eye=1.04, nose=.95, brow_w=1.1, lip=1.05),
                skin='#e0b181', sleeve=c, cuff=.95, trouser='#7a6a50', shoe='#4b3a2a', hair_c='#241c1b', gait='HC-MOT-020',
                wear=[('far_arm', P.shoulder_guard, dict(side='f')), ('far_leg', P.leg_wrap, dict(side='f', c='#b8a57e')), ('near_leg', P.leg_wrap, dict(side='n', c='#b8a57e')), ('near_leg', P.bandage, dict(side='n')),
                      ('trunk', P.torso, dict(c=c, chest=.062, waist=.052, hip=.058)), ('skirt', P.skirt, dict(c=c, length=.170, top=.058, flare=.074, folds=3)), ('skirt', P.lamellar, dict(c='#6f4630')), ('collar', P.scarf, dict(c='#c7b081', tail=0)),
                      ('hair', P.cap_hair, dict(c='#241c1b', line=44, back=-.16, volume=1.03, fringe=.6)), ('hat', P.leather_cap, dict(c='#7b5236', tilt=-15)), ('near_arm', P.shoulder_guard, dict(side='n'))])


@asset('HC-CHR-022', 'Dân phố A: ông lão râu dài, áo vá, chống gậy', era='CQ', base='HC-MOT-004',
       basis='dân nghèo trong thành: áo giao lĩnh vải gai vá, gậy gỗ mộc')
def ong_lao():
    c = '#8c8672'
    return dict(build=dict(h=.94, head=.116, neck=.050, torso=.262, shoulder=.054, hunch=19, arm_w=.026, leg_w=.031, hand=.023, age=1., long=1.10, wide=.92, jaw=.66, eye=.82, nose=1.35, brow_w=1.3, lip=.8),
                skin='#cfa074', sleeve=c, cuff=1.35, trouser='#6d6552', shoe='#54452f', shoe_type='boot', hair_c='#d8d2c6', gait='HC-MOT-019',
                wear=[('trunk', P.torso, dict(c=c, chest=.056, waist=.050, hip=.056)), ('skirt', P.skirt, dict(c=c, length=.270, top=.054, flare=.064, folds=2)), ('trunk', P.cross_collar, dict(c='#6d6550', w=.020)),
                      ('skirt', P.belt, dict(c='#b39a62', u=.12, w=.018, half=.052, knot=True)), ('trunk', P.patch, dict(c='#a9764a', u=.42, v=-.026, s=.022)), ('skirt', P.patch, dict(c='#6f7f86', u=-.24, v=.028, s=.024)), ('skirt', P.patch, dict(c='#b39a62', u=-.50, v=-.014, s=.018)),
                      ('hair', P.bald_fringe, dict(c='#d8d2c6')), ('hair', P.bun, dict(c='#d8d2c6', x=-.30, y=1.08, r=.20, pin='#6b4a2c')), ('face', P.beard, dict(c='#e2ddd2', length=1.55, w=.42)), ('face', P.moustache, dict(c='#e2ddd2', w=1.1, droop=1.2)),
                      ('hat', P.cane, dict(c='#7a5a38', crook=False, length=.62))])
