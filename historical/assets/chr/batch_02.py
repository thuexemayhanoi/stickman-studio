"""Nhân vật lõi 023–044: nửa sau bộ Hàm Đan, bộ ga ngầm Tín hiệu An Bình (bối cảnh hư cấu)."""
from ...core import parts as P
from ...core.registry import asset


# ================================================================ Hàm Đan 259–257 TCN
@asset('HC-CHR-023', 'Dân phố B: người mẹ địu con sau lưng', era='CQ', base='HC-MOT-010',
       basis='dân thường thời cổ: áo giao lĩnh ngắn, váy dài, vải địu buộc chéo ngực')
def me_diu_con():
    c = '#b0764e'
    return dict(build=dict(h=.95, head=.114, neck=.042, torso=.268, shoulder=.054, hip=.064, arm_w=.028, leg_w=.034, hand=.021, hunch=9, long=1.06, wide=.93, jaw=.66, eye=1.06, nose=.95, brow_w=.80),
                skin='#e2b585', blush='#d98e6c', lash=True, sleeve=c, cuff=1.1, trouser='#5d5244', shoe='#4a3b2d', hair_c='#2a211e', gait='HC-MOT-017',
                wear=[('back', P.baby_back, dict(cloth='#5f7f86')), ('trunk', P.torso, dict(c=c, chest=.056, waist=.044, hip=.056)), ('skirt', P.skirt, dict(c='#6f5a4a', length=.350, top=.052, flare=.084, folds=3, hem='#b0764e')),
                      ('trunk', P.cross_collar, dict(c='#e0cfa6', w=.020)), ('trunk', P.carry_straps, dict(c='#5f7f86')),
                      ('hair_back', P.bun, dict(c='#2a211e', x=-1.02, y=-.30, r=.34, pin='#c79a5a')), ('hair_back', P.side_hair, dict(c='#2a211e', length=.70)), ('hair', P.cap_hair, dict(c='#2a211e', line=48, back=-.12, volume=1.05, part=10))])


@asset('HC-CHR-024', 'Dân phố C: thợ mộc, khăn buộc trán, cuộn dây', era='CQ', base='HC-MOT-016',
       basis='thợ thủ công thời cổ: áo cộc, khăn buộc trán, dây thừng khoác vai')
def tho_moc():
    c = '#7f8a5c'
    return dict(build=dict(h=1.00, head=.108, neck=.030, torso=.284, shoulder=.090, hip=.054, arm_w=.040, leg_w=.040, hand=.029, long=1.02, wide=.98, jaw=.88, eye=.94, nose=1.2, brow_w=1.3, age=.2),
                skin='#c98f5e', sleeve=c, sleeve_len=.44, trouser='#5e503d', shoe='#4a3827', hair_c='#1f1918', gait='HC-MOT-017',
                wear=[('far_leg', P.leg_wrap, dict(side='f', c='#a89468', a=1.40)), ('near_leg', P.leg_wrap, dict(side='n', c='#a89468', a=1.40)), ('trunk', P.torso, dict(c=c, chest=.078, waist=.056, hip=.058)),
                      ('skirt', P.skirt, dict(c=c, length=.130, top=.058, flare=.062, folds=2)), ('trunk', P.cross_collar, dict(c='#d6c79a', w=.020)), ('skirt', P.belt, dict(c='#6b4a30', u=.10, w=.030, half=.060, knot=True)),
                      ('hair_back', P.bun, dict(c='#1f1918', x=-.05, y=1.22, r=.30)), ('hair', P.cap_hair, dict(c='#1f1918', line=52, back=-.14, volume=1.05)), ('hair', P.headband, dict(c='#d8c79c', y=47)),
                      ('face', P.stubble, dict(c='#2a201b', a=.30)), ('over', P.rope_coil, dict(r=.098))])


@asset('HC-CHR-025', 'Dân phố D: học trò áo dài ống rộng', era='CQ', base='HC-MOT-011',
       basis='người học chữ thời cổ: áo dài giao lĩnh tay rộng, mũ vải mềm có dải')
def hoc_tro():
    c = '#b8a886'
    return dict(build=dict(h=1.05, head=.104, neck=.056, torso=.276, shoulder=.050, arm_w=.028, leg_w=.032, hand=.019, long=1.12, wide=.88, jaw=.54, eye=1.04, nose=.9, brow_w=.75, lip=.85),
                skin='#f0d0a8', sleeve=c, cuff=1.2, trouser='#6f6a5a', shoe='#3a3f46', hair_c='#1f1a1b', gait='HC-MOT-024',
                wear=[('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.150, lining='#5d5a4c')), ('trunk', P.torso, dict(c=c, chest=.056, waist=.046, hip=.056)), ('skirt', P.skirt, dict(c=c, length=.390, top=.054, flare=.086, folds=3, hem='#5d5a4c')),
                      ('trunk', P.cross_collar, dict(c='#5d5a4c', w=.026)), ('skirt', P.sash, dict(c='#4a4438', w=.030, half=.054, tail=.26)), ('hair', P.cap_hair, dict(c='#1f1a1b', line=52, back=-.10, volume=1.02)),
                      ('hat', P.soft_cap, dict(c='#4b463c')), ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.150, lining='#5d5a4c'))])


@asset('HC-CHR-026', 'Dân phố E: người đàn bà trùm khăn kín đầu vai', era='CQ', base='HC-MOT-003',
       basis='dân thành bị vây mùa đông: khăn vải lớn trùm đầu vai, nhiều lớp áo chồng')
def trum_khan():
    c = '#7a5f6e'
    return dict(build=dict(h=.90, head=.112, neck=.024, torso=.282, shoulder=.070, hip=.076, arm_w=.040, leg_w=.040, hand=.021, hunch=8, age=.45, belly=.012, long=1.02, wide=.94, jaw=.70, eye=.96, nose=1.15, brow_w=.85),
                skin='#d8ab80', sleeve=c, cuff=1.4, trouser='#4a4038', shoe='#43362b', hair_c='#4a3f38', hide_ear=True, gait='HC-MOT-018',
                wear=[('trunk', P.torso, dict(c=c, chest=.078, waist=.076, hip=.084)), ('skirt', P.skirt, dict(c='#54483f', length=.375, top=.078, flare=.108, folds=3)), ('skirt', P.skirt, dict(c='#8d7a5c', length=.280, top=.082, flare=.108, folds=2)),
                      ('skirt', P.skirt, dict(c=c, length=.170, top=.086, flare=.104, folds=2, hem='#c2a878')), ('skirt', P.belt, dict(c='#3f342c', u=.14, w=.026, half=.082, knot=True)),
                      ('face', P.wrapped_face, dict(c='#a08a6c', beak=0., open_lat=42, chin=-66, tails=False, drape=.125, wide=1.13, peak=1.18))])


@asset('HC-CHR-027', 'Lính già giữ thành: giáp da, khăn quấn cổ, râu bạc', era='CQ', base='HC-MOT-002',
       basis='lính già thời Chiến Quốc: giáp da phiến cũ, tóc búi lệch, khăn cổ; phục trang sân khấu, không vũ khí')
def linh_gia():
    c = '#5f6a5a'
    return dict(build=dict(h=1.04, head=.112, neck=.032, torso=.292, shoulder=.098, arm_w=.038, leg_w=.040, hand=.026, hunch=7, age=1., long=1.08, wide=1.0, jaw=.88, eye=.84, nose=1.45, brow_w=1.5),
                skin='#c4926a', sleeve=c, cuff=.95, trouser='#5b5142', shoe='#3a2e24', hair_c='#c9c4ba', gait='HC-MOT-018',
                wear=[('far_arm', P.shoulder_guard, dict(side='f', c='#5a4638')), ('far_leg', P.leg_wrap, dict(side='f', c='#7d7360')), ('near_leg', P.leg_wrap, dict(side='n', c='#7d7360')), ('trunk', P.torso, dict(c=c, chest=.078, waist=.064, hip=.066)),
                      ('skirt', P.skirt, dict(c=c, length=.230, top=.064, flare=.082, folds=3)), ('skirt', P.lamellar, dict(c='#5d4738', lace='#a8a08c', chest=.082, hip=.076, lo=-.24, rows=5)), ('skirt', P.belt, dict(c='#2f2620', u=.10, w=.026, half=.074)),
                      ('hair', P.cap_hair, dict(c='#c9c4ba', line=54, back=-.24, volume=1.05)), ('hair', P.bun, dict(c='#c9c4ba', x=.22, y=1.18, r=.30)), ('hair', P.bun_tie, dict(c='#8a4a3c', x=.20, y=1.02)),
                      ('face', P.muffler, dict(c='#8a4a3c', wraps=2, high=-.45, tail=.20, w=.052)), ('face', P.beard, dict(c='#d6d1c6', length=.42, w=.92)), ('face', P.moustache, dict(c='#d6d1c6', w=1.15, droop=.8)), ('near_arm', P.shoulder_guard, dict(side='n', c='#5a4638'))])


@asset('HC-CHR-028', 'Người nhà quyền quý: tóc búi cao cài trâm', era='CQ', base='HC-MOT-011',
       basis='phụ nữ nhà giàu thời cổ: áo khúc cư nhiều viền, tay áo dài rủ, búi tóc cao cài trâm')
def quyen_quy():
    c = '#8f3f4a'
    return dict(build=dict(h=1.03, head=.104, neck=.064, torso=.270, shoulder=.046, hip=.052, hunch=-3, arm_w=.026, leg_w=.030, hand=.018, long=1.10, wide=.88, jaw=.54, eye=1.02, nose=.95, brow_w=.60, lip=.80),
                skin='#f6dec2', blush='#e39a8a', lash=True, sleeve=c, cuff=1.1, trouser='#5a2f38', shoe='#33262a', hair_c='#1c1718', gait='HC-MOT-024',
                wear=[('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.205, lining='#d9b25a')), ('trunk', P.torso, dict(c=c, chest=.050, waist=.034, hip=.046)), ('skirt', P.skirt, dict(c=c, length=.420, top=.042, flare=.122, folds=3, hem='#d9b25a')),
                      ('trunk', P.cross_collar, dict(c='#d9b25a', w=.024)), ('skirt', P.belt, dict(c='#3f2a44', u=.12, w=.050, half=.042)), ('hair_back', P.side_hair, dict(c='#1c1718', length=.95, both=False)),
                      ('hair_back', P.high_knot, dict(c='#1c1718')), ('hair', P.cap_hair, dict(c='#1c1718', line=50, back=-.10, volume=1.08, fringe=-.5)), ('hat', P.hair_pins, {}), ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.205, lining='#d9b25a'))])


@asset('HC-CHR-029', 'Người nấu cháo: tạp dề da, tay áo buộc, người tròn', era='CQ', base='HC-MOT-010',
       basis='người nấu ăn chung trong thành: áo ngắn buộc tay bằng dây, tạp dề da, khăn trùm tóc')
def nau_chao():
    c = '#c2a06a'
    return dict(build=dict(h=.93, head=.128, neck=.016, torso=.296, thigh=.212, shin=.208, shoulder=.072, hip=.084, arm_w=.044, leg_w=.048, hand=.028, belly=.092, long=.92, wide=1.12, jaw=1.02, eye=.92, nose=1.15, brow_w=1.05, lip=1.1),
                skin='#e3ae80', blush='#db7f60', sleeve=c, sleeve_len=.60, trouser='#6d5a44', shoe='#4a3827', hair_c='#2a211e', gait='HC-MOT-024',
                wear=[('far_arm', P.arm_ring, dict(side='f', c='#7d3b2f', a=.86, b=1.00, w=1.42)), ('trunk', P.torso, dict(c=c, chest=.076, waist=.084, hip=.090)), ('skirt', P.skirt, dict(c=c, length=.190, top=.090, flare=.086, folds=2)), ('trunk', P.cross_collar, dict(c='#8a6a40', w=.022)),
                      ('skirt', P.leather_apron, {}), ('trunk', P.crossed_cords, dict(c='#7d3b2f')), ('hair', P.cap_hair, dict(c='#2a211e', line=50, back=-.12)), ('hat', P.kerchief, dict(c='#e3d8bd', line=58, puff=-.05, knot='top')),
                      ('face', P.moustache, dict(c='#2a211e', w=.75, droop=.1)), ('near_arm', P.arm_ring, dict(side='n', c='#7d3b2f', a=.86, b=1.00, w=1.42))])


@asset('HC-CHR-030', 'Người đưa tin: áo choàng ngắn, mũ rộng vành', era='CQ', base='HC-MOT-010',
       basis='người chạy thư thời cổ: áo choàng cỏ ngắn, nón rộng vành buộc cằm, xà cạp; ống tre đựng thẻ')
def dua_tin():
    c = '#4f6670'
    return dict(build=dict(h=.98, head=.106, neck=.038, torso=.262, thigh=.246, shin=.250, shoulder=.060, arm_w=.030, leg_w=.034, hand=.022, hunch=7, long=1.06, wide=.92, jaw=.68, eye=1.0, nose=1.1, brow_w=1.0),
                skin='#d09c6c', sleeve=c, cuff=.86, trouser='#5b5346', shoe='#43342a', hair_c='#1f1a19', gait='HC-MOT-021',
                wear=[('back', P.letter_tube, {}), ('far_leg', P.leg_wrap, dict(side='f', c='#b3a27c')), ('near_leg', P.leg_wrap, dict(side='n', c='#b3a27c')), ('trunk', P.torso, dict(c=c, chest=.058, waist=.046, hip=.052)),
                      ('skirt', P.skirt, dict(c=c, length=.110, top=.052, flare=.062, folds=1)), ('skirt', P.belt, dict(c='#2f2620', u=.08, w=.022, half=.052)), ('over', P.short_cape, dict(c='#9c8a55')),
                      ('hair', P.cap_hair, dict(c='#1f1a19', line=48, back=-.20)), ('hat', P.brim_hat, dict(c='#c2a562', crown=.70, brim=1.95, y=.56, band='#7d3b2f')), ('hat', P.chin_strap, dict(c='#7d3b2f', w=.07))])


# ================================================================ Tín hiệu An Bình: tương lai gần, thành phố hư cấu
@asset('HC-CHR-031', 'An: thợ tín hiệu trẻ, túi đồ nghề to hơn lưng', era='WW3', base='HC-MOT-010',
       basis='trang phục hư cấu: áo gi lê phản quang trơn của thợ kỹ thuật ga, túi đồ nghề; không nhãn, không phù hiệu')
def an():
    c = '#3f5566'
    return dict(build=dict(h=.88, head=.126, neck=.042, torso=.262, shoulder=.054, hip=.052, arm_w=.030, leg_w=.036, hand=.021, foot=.084, hunch=4, long=1.0, wide=.96, jaw=.62, eye=1.22, nose=.75, brow_w=.95, lip=.9),
                skin='#f0cba0', blush='#e2937a', lash=True, sleeve=c, trouser='#39424c', hem=1.1, shoe='#2a2624', hair_c='#2b2224', gait='HC-MOT-017',
                wear=[('back', P.big_pack, dict(w=.172, h=.300)), ('trunk', P.torso, dict(c=c, chest=.056, waist=.046, hip=.052)), ('trunk', P.hi_vis, {}), ('trunk', P.pack_strap, dict(w=.013)), ('collar', P.stand_collar, dict(c='#33475a', h=.034)),
                      ('hair_back', P.side_hair, dict(c='#2b2224', length=.98, flip=.10)), ('hair', P.cap_hair, dict(c='#2b2224', line=47, back=-.40, volume=1.08, part=-24, fringe=.6)), ('hair', P.side_clip, dict(c='#f2c12e', tuft='#2b2224'))])


@asset('HC-CHR-032', 'Ông Bách: trưởng ga già, mũ cũ, chùm chìa khóa', era='WW3', base='HC-MOT-002',
       basis='trang phục hư cấu: đồng phục ga cũ trơn, mũ lưỡi trai cứng bỏ phù hiệu, chùm chìa khóa')
def bach():
    c = '#33425a'
    return dict(build=dict(h=1.13, head=.102, neck=.054, torso=.288, shoulder=.060, hunch=-2, arm_w=.028, leg_w=.032, hand=.023, age=1., long=1.22, wide=.86, jaw=.64, eye=.88, nose=1.55, brow_w=1.3, lip=.85),
                skin='#e2b98f', sleeve=c, cuff=1.05, trouser='#2b3546', shoe='#1c1b1f', hair_c='#d3cec4', gait='HC-MOT-018',
                wear=[('trunk', P.torso, dict(c=c, chest=.056, waist=.048, hip=.052)), ('skirt', P.skirt, dict(c=c, length=.130, top=.052, flare=.056, folds=1)), ('trunk', P.buttons, dict(c='#a9a28e', n=5, v=.014, lo=.02)), ('skirt', P.belt, dict(c='#1f1f24', u=.04, w=.020, half=.053)),
                      ('skirt', P.key_ring, dict(n=5, big=1.35)), ('collar', P.lapel, dict(c='#3d4e68', inner='#dcd8cc', depth=.22)), ('hair', P.cap_hair, dict(c='#d3cec4', line=52, back=-.08, volume=1.02)),
                      ('face', P.moustache, dict(c='#d3cec4', w=1.0, droop=.3)), ('hat', P.peaked_cap, dict(c='#3a4a62', band='#59687e'))])


@asset('HC-CHR-033', 'Nhím: bé 7 tuổi, tóc dựng, áo mưa vàng', era='WW3', base='HC-MOT-010',
       basis='trang phục hư cấu: áo mưa trẻ em quá khổ và ủng cao su')
def nhim():
    c = '#eebc2e'
    return dict(build=dict(h=.53, head=.200, neck=.012, torso=.262, thigh=.196, shin=.196, shoulder=.066, hip=.064, arm_w=.056, leg_w=.052, upper=.140, fore=.134, hand=.034, foot=.104, long=.94, wide=1.04, jaw=.80, eye=1.20, nose=.55, brow_w=.9, lip=.85),
                skin='#f2c9a0', blush='#e58f74', sleeve=c, cuff=1.45, trouser='#4a5668', shoe='#c2452f', hair_c='#33241f', gait='HC-MOT-022',
                wear=[('far_leg', P.leg_wrap, dict(side='f', c='#c2452f', a=1.30, b=1.98, w=1.30, w2=1.24, plain=True)), ('near_leg', P.leg_wrap, dict(side='n', c='#c2452f', a=1.30, b=1.98, w=1.30, w2=1.24, plain=True)),
                      ('trunk', P.torso, dict(c=c, chest=.084, waist=.092, hip=.104)), ('skirt', P.skirt, dict(c=c, length=.265, top=.100, flare=.138, folds=2)), ('trunk', P.buttons, dict(c='#8a5f1c', n=4, v=.012, lo=-.10, r=.013)), ('collar', P.hood_down, dict(c='#d9a322', k=1.7)),
                      ('hair', P.shaggy, dict(c='#33241f', line=44, volume=1.06, n=6, spike=.44, sharp=True, back=188))])


@asset('HC-CHR-034', 'Khôi: người trực đài, tai nghe ở cổ', era='WW3', base='HC-MOT-010',
       basis='trang phục hư cấu: áo len cổ lọ, tai nghe chụp tai kéo xuống cổ')
def khoi():
    c = '#6f4f5a'
    return dict(build=dict(h=1.05, head=.108, neck=.050, torso=.284, shoulder=.066, hunch=8, arm_w=.032, leg_w=.034, hand=.023, long=1.10, wide=.91, jaw=.70, eye=.98, nose=1.15, brow_w=1.15),
                skin='#e8bf95', sleeve=c, cuff=1.12, trouser='#3b4450', shoe='#26262b', hair_c='#2f2523', gait='HC-MOT-017',
                wear=[('trunk', P.torso, dict(c=c, chest=.066, waist=.058, hip=.058, lo=-.16)), ('trunk', P.belt, dict(c='#5b3f49', u=-.13, w=.034, half=.058)), ('collar', P.turtleneck, dict(c='#7d5b67')), ('collar', P.headphones_neck, dict(k=1.35)),
                      ('hair_back', P.side_hair, dict(c='#2f2523', length=.92, both=False)), ('hair', P.shaggy, dict(c='#2f2523', line=38, volume=1.07, n=4, spike=.07, back=206, fringe=9)), ('face', P.stubble, dict(c='#33261f', a=.24))])


@asset('HC-CHR-035', 'Cô Tuyến: dáng vuông, sổ kẹp nách', era='WW3', base='HC-MOT-016',
       basis='trang phục hư cấu: áo khoác vuông vai, băng tay vải trơn không chữ, sổ ghi chép')
def tuyen():
    c = '#5c6f58'
    return dict(build=dict(h=.95, head=.118, neck=.026, torso=.298, thigh=.216, shin=.214, shoulder=.104, hip=.080, arm_w=.040, leg_w=.044, hand=.025, age=.4, long=.94, wide=1.06, jaw=1.00, eye=.98, nose=1.0, brow_w=1.05, lip=1.0),
                skin='#e6b98d', lash=True, sleeve=c, trouser='#40464e', hem=1.1, shoe='#26262b', hair_c='#3a2c28', gait='HC-MOT-024',
                wear=[('far_arm', P.arm_ring, dict(side='f', c='#b8862f', a=.46, b=.80, w=1.45)), ('trunk', P.torso, dict(c=c, chest=.090, waist=.084, hip=.084, lo=-.14)), ('trunk', P.buttons, dict(c='#c9bf9c', n=4, v=.012, lo=.0)), ('trunk', P.pockets, dict(c='#4f614c', at=((.12, .050), (.12, -.046)), w=.050, h=.046)),
                      ('collar', P.lapel, dict(c='#6b7f66', inner='#d8c9b0', depth=.24)), ('hair_back', P.side_hair, dict(c='#3a2c28', length=.62, w=.4)), ('hair', P.cap_hair, dict(c='#3a2c28', line=42, back=-.55, volume=1.09, part=14, fringe=.3)),
                      ('hat', P.ledger, dict(k=1.35)), ('near_arm', P.arm_ring, dict(side='n', c='#b8862f', a=.46, b=.80, w=1.45))])


@asset('HC-CHR-036', 'Người trú A: áo phao phồng, khăn ống', era='WW3', base='HC-MOT-003', basis='trang phục hư cấu: đồ rét dân thường thời nay')
def tru_a():
    c = '#b2502f'
    return dict(build=dict(h=.97, head=.112, neck=.024, torso=.284, shoulder=.082, hip=.056, arm_w=.052, leg_w=.034, hand=.022, long=1.02, wide=.96, jaw=.76, eye=1.0, nose=1.1, brow_w=1.05),
                skin='#e9c096', sleeve=c, trouser='#333a46', shoe='#d9d4c8', hair_c='#2b2320', gait='HC-MOT-018',
                wear=[('far_arm', P.puffer_sleeve, dict(side='f', c=c)), ('trunk', P.torso, dict(c=c, chest=.080, waist=.080, hip=.076)), ('trunk', P.puffer, dict(c=c, chest=.100, waist=.106, hip=.094)), ('hair', P.shaggy, dict(c='#2b2320', line=46, volume=1.05, n=5, spike=.08, back=196)),
                      ('face', P.neck_tube, dict(c='#3f6f7a')), ('near_arm', P.puffer_sleeve, dict(side='n', c=c))])


@asset('HC-CHR-037', 'Người trú B: sinh viên áo trùm mũ, ba lô', era='WW3', base='HC-MOT-010', basis='trang phục hư cấu: áo nỉ trùm mũ trơn, ba lô vải')
def tru_b():
    c = '#4f7a8a'
    return dict(build=dict(h=1.02, head=.112, neck=.034, torso=.272, thigh=.240, shin=.242, shoulder=.058, hunch=15, arm_w=.034, leg_w=.033, hand=.021, foot=.088, long=1.04, wide=.92, jaw=.62, eye=1.10, nose=.95, brow_w=.95),
                skin='#efc9a2', sleeve=c, cuff=1.15, trouser='#59606b', shoe='#e4dfd2', hair_c='#2a211f', gait='HC-MOT-017', hide_ear=True,
                wear=[('back', P.big_pack, dict(c='#8a6f3c', strap_c='#4a3a22', w=.110, h=.225, tools=False, top=.98)), ('trunk', P.torso, dict(c=c, chest=.062, waist=.058, hip=.060, lo=-.12)), ('trunk', P.pouch, dict(c='#446c7a')), ('trunk', P.pack_strap, dict(c='#4a3a22')),
                      ('hair', P.cap_hair, dict(c='#2a211f', line=36, back=.0, volume=1.02, fringe=1.1)), ('hat', P.hoodie, dict(c=c)), ('hat', P.drawstrings, {})])


@asset('HC-CHR-038', 'Người trú C: người mẹ bế con quấn chăn', era='WW3', base='HC-MOT-015', basis='trang phục hư cấu: áo khoác len dài, chăn trẻ em')
def tru_c():
    c = '#6d5f86'
    return dict(build=dict(h=.97, head=.110, neck=.046, torso=.268, shoulder=.054, hip=.064, arm_w=.032, leg_w=.034, hand=.021, hunch=3, long=1.08, wide=.92, jaw=.62, eye=1.04, nose=.9, brow_w=.75, lip=.9),
                skin='#f0cda8', blush='#e0937e', lash=True, sleeve=c, cuff=1.12, trouser='#3d4250', shoe='#3a2f33', hair_c='#4a3024', gait='HC-MOT-025',
                wear=[('trunk', P.torso, dict(c=c, chest=.060, waist=.050, hip=.060)), ('skirt', P.skirt, dict(c=c, length=.250, top=.058, flare=.070, folds=2)), ('collar', P.scarf, dict(c='#d8c7a4', tail=0)),
                      ('hair_back', P.ponytail, dict(c='#4a3024', x=.98, y=.10, length=1.35, w=.46, out=.10, tie='#c8604a')), ('hair', P.cap_hair, dict(c='#4a3024', line=46, back=-.20, volume=1.06, part=-16)), ('hat', P.bundle, dict(c='#d99a5b'))])


@asset('HC-CHR-039', 'Người trú D: đầu bếp tạp dề, mũ vải', era='WW3', base='HC-MOT-010', basis='trang phục hư cấu: áo bếp xắn tay, tạp dề, mũ vải xẹp')
def tru_d():
    c = '#e6e0d2'
    return dict(build=dict(h=1.00, head=.118, neck=.018, torso=.302, thigh=.220, shin=.218, shoulder=.086, hip=.070, arm_w=.046, leg_w=.042, hand=.030, belly=.044, long=.96, wide=1.08, jaw=.98, eye=.92, nose=1.3, brow_w=1.5, lip=1.1),
                skin='#d9a273', blush='#d07a58', sleeve=c, sleeve_len=.62, trouser='#4a4d55', shoe='#2b2624', hair_c='#1f1a19', gait='HC-MOT-024',
                wear=[('far_arm', P.arm_ring, dict(side='f', c='#f3eee2', a=.96, b=1.22, w=1.38)), ('trunk', P.torso, dict(c=c, chest=.078, waist=.070, hip=.072)), ('trunk', P.buttons, dict(c='#8c8672', n=4, v=.030, lo=.50, hi=.90)), ('skirt', P.apron, dict(c='#4f6d5c', length=.330, bib=False)),
                      ('skirt', P.belt, dict(c='#3b5548', u=.10, w=.020, half=.074, knot=True)), ('collar', P.scarf, dict(c='#c2503a', tail=0)), ('hair', P.cap_hair, dict(c='#1f1a19', line=54, back=-.06)), ('face', P.beard, dict(c='#1f1a19', length=.06, w=.9)),
                      ('face', P.moustache, dict(c='#1f1a19', w=1.05, droop=.2)), ('hat', P.chef_cap, {}), ('near_arm', P.arm_ring, dict(side='n', c='#f3eee2', a=.96, b=1.22, w=1.38))])


@asset('HC-CHR-040', 'Người trú E: ông lão áo len dài khuy, ba toong', era='WW3', base='HC-MOT-004', basis='trang phục hư cấu: áo len cài khuy, ba toong gỗ')
def tru_e():
    c = '#a3603c'
    return dict(build=dict(h=.98, head=.114, neck=.040, torso=.284, shoulder=.064, hip=.058, hunch=12, belly=.024, arm_w=.034, leg_w=.037, hand=.024, age=1., long=1.04, wide=1.0, jaw=.82, eye=.86, nose=1.6, brow_w=1.6),
                skin='#eac3a0', blush='#d98a6e', sleeve=c, cuff=1.2, trouser='#6b6456', shoe='#3b2c22', hair_c='#ece8df', gait='HC-MOT-019',
                wear=[('trunk', P.torso, dict(c=c, chest=.068, waist=.062, hip=.066, lo=-.10)), ('trunk', P.open_front, dict(inner='#dfe0d2', w=.020, lo=.60)), ('skirt', P.skirt, dict(c=c, length=.165, top=.066, flare=.066, folds=0, hem='#7f452a')),
                      ('trunk', P.buttons, dict(c='#e8d6a8', n=5, v=.024, lo=-.10, hi=.56, r=.0085)), ('hair', P.bald_fringe, dict(c='#ece8df')), ('face', P.glasses, dict(c='#6b4a2c', r=.25)), ('face', P.moustache, dict(c='#ece8df', w=1.25, droop=.5)), ('hat', P.cane, dict(c='#5a3420', length=.56))])


@asset('HC-CHR-041', 'Người trú F: người giao hàng mũ bảo hiểm tròn', era='WW3', base='HC-MOT-010', basis='trang phục hư cấu: áo gió, mũ bảo hiểm nửa đầu, túi đeo chéo; không nhãn hãng')
def tru_f():
    c = '#2f7d74'
    return dict(build=dict(h=1.00, head=.112, neck=.032, torso=.274, shoulder=.072, arm_w=.036, leg_w=.036, hand=.023, foot=.084, long=1.0, wide=.96, jaw=.74, eye=1.02, nose=1.0, brow_w=1.05),
                skin='#d6a274', sleeve=c, cuff=1.12, trouser='#3a3f48', shoe='#e0d8c6', hair_c='#241d1c', gait='HC-MOT-021', hide_ear=True,
                wear=[('back', P.cargo_box, dict(c='#d9803a')), ('trunk', P.torso, dict(c=c, chest=.068, waist=.058, hip=.062, lo=-.14)), ('trunk', P.belt, dict(c='#25645d', u=-.10, w=.024, half=.062)), ('collar', P.stand_collar, dict(c='#25645d', h=.036)),
                      ('trunk', P.strap, dict(c='#e8dcae', w=.024)), ('trunk', P.strap, dict(c='#33363d', w=.020, flip=-1)), ('hair', P.cap_hair, dict(c='#241d1c', line=50, back=-.05, volume=1.01)), ('hat', P.round_helmet, {})])


@asset('HC-CHR-042', 'Người trú G: bác sĩ áo blouse khoác ngoài áo ấm', era='WW3', base='HC-MOT-010', basis='trang phục hư cấu: áo blouse trắng ngoài áo len, ống nghe; không dấu hiệu tổ chức')
def tru_g():
    return dict(build=dict(h=1.04, head=.106, neck=.050, torso=.278, shoulder=.062, hip=.056, arm_w=.033, leg_w=.034, hand=.022, long=1.10, wide=.90, jaw=.62, eye=1.0, nose=1.05, brow_w=.80, age=.3, lip=.9),
                skin='#eec7a0', lash=True, sleeve='#edeae1', cuff=1.12, trouser='#46505c', shoe='#33363d', hair_c='#5a4a44', gait='HC-MOT-024',
                wear=[('trunk', P.torso, dict(c='#edeae1', chest=.066, waist=.058, hip=.064)), ('trunk', P.open_front, dict(inner='#b0563f', w=.026, lo=.0)), ('skirt', P.skirt, dict(c='#edeae1', length=.300, top=.064, flare=.090, folds=1, slit=True)), ('trunk', P.pockets, dict(c='#dedacd', at=((.06, -.034),), w=.046, h=.050)),
                      ('collar', P.turtleneck, dict(c='#c2654b', h=.05)), ('collar', P.stethoscope, {}), ('hair_back', P.side_hair, dict(c='#5a4a44', length=.72, flip=.06)), ('hair', P.cap_hair, dict(c='#5a4a44', line=44, back=-.45, volume=1.08, part=-20, fringe=.4)), ('face', P.glasses, dict(c='#8a3f3a', r=.25))])


@asset('HC-CHR-043', 'Người trú H: cậu bé khăn len quấn ba vòng', era='WW3', base='HC-MOT-010', basis='trang phục hư cấu: đồ rét trẻ em, khăn len dài của người lớn')
def tru_h():
    c = '#55708f'
    return dict(build=dict(h=.68, head=.170, neck=.030, torso=.262, thigh=.206, shin=.206, shoulder=.056, hip=.054, arm_w=.040, leg_w=.042, upper=.144, fore=.140, hand=.027, foot=.094, long=.98, wide=1.0, jaw=.74, eye=1.18, nose=.65, brow_w=.8, lip=.85),
                skin='#efc7a0', blush='#e08a72', sleeve=c, cuff=1.1, trouser='#5b4a3e', shoe='#3a3430', hair_c='#6b4528', gait='HC-MOT-022',
                wear=[('trunk', P.torso, dict(c=c, chest=.066, waist=.060, hip=.066, lo=-.16)), ('trunk', P.buttons, dict(c='#e3cf9a', n=3, v=.012, lo=-.04, hi=.50, r=.011)), ('hair', P.cap_hair, dict(c='#6b4528', line=42, back=-.05, volume=1.06, fringe=.5)),
                      ('hair', P.cowlick, dict(c='#6b4528')), ('face', P.muffler, dict(c='#d9a441', wraps=3, high=-.62, tail=.34, w=.082))])


@asset('HC-CHR-044', 'Người trú I: nhạc công đeo bao đàn', era='WW3', base='HC-MOT-010', basis='trang phục hư cấu: áo khoác dài, khăn mỏng, bao đàn lớn không nhãn')
def tru_i():
    c = '#3a3540'
    return dict(build=dict(h=1.07, head=.104, neck=.056, torso=.274, shoulder=.054, hunch=5, arm_w=.028, leg_w=.030, hand=.022, long=1.16, wide=.86, jaw=.58, eye=1.0, nose=1.3, brow_w=.9, lip=.9),
                skin='#ecc6a0', sleeve=c, trouser='#26262e', shoe='#4a2f22', hair_c='#6e4a30', gait='HC-MOT-018',
                wear=[('back', P.instrument_case, dict(c='#7a4a33', trim='#c9a05a')), ('trunk', P.torso, dict(c=c, chest=.054, waist=.044, hip=.050)), ('skirt', P.skirt, dict(c=c, length=.270, top=.050, flare=.066, folds=1, slit=True)), ('trunk', P.pack_strap, dict(c='#c9a05a', w=.013)),
                      ('collar', P.scarf, dict(c='#b9893c', tail=.22)), ('hair_back', P.side_hair, dict(c='#6e4a30', length=1.30, flip=.10, both=False)), ('hair', P.cap_hair, dict(c='#6e4a30', line=44, back=-.60, volume=1.08, part=0)), ('face', P.wisp_beard, dict(c='#5a3a24', length=.22, n=3, w=.22))])
