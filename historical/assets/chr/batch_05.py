"""Nhân vật mở rộng 103–131: cuối Thế chiến I (WW1-07, WW1-08) và Thế chiến II (WW2-01 đến WW2-09).

Bộ đám đông và nhân vật nhiều độ tuổi là một mã nhiều dáng (xem kit_bo): chọn bằng do=[(-1, 'KHOA', 'set', {'kieu': '3'})].
Phục trang theo ảnh và hiện vật mô tả chung; không phù hiệu, không chữ, không cờ, không vũ khí.
"""
import math

from ...core import parts as P
from ...core.draw import lerp, shade, smooth_path
from ...core.registry import asset
from . import kit_ao as A
from . import kit_do as D
from . import kit_moi as K
from . import kit_mu as M
from .kit_bo import bo
from .kit_nguoi import BA, DA, NAM, NU, ONG, ao_khoac, ao_ngan, be, dam, hai_quan, hai_tay, hai_ung, ng, quan_yem, so_mi

CAM_NHAC = [('back', A.dat_tay, dict(side='n', x=.115, y=-.120)), ('back', A.dat_tay, dict(side='f', x=.150, y=-.100))]


def hai_chan(fn, **k):
    return [('far_leg', fn, dict(side='f', **k)), ('near_leg', fn, dict(side='n', **k))]


# ================================================================ WW1-07: dàn hợp xướng trại Bandō
def _hop_xuong(k):
    nhac = [*CAM_NHAC, ('hat', K.to_nhac, {})]
    if k == 0:      # giọng trầm: to cao, ngực nở
        c = '#5f6a5e'
        return dict(build=ng(NAM, h=1.09, head=.106, neck=.018, torso=.294, shoulder=.108, belly=.030, arm_w=.040, leg_w=.042, hand=.030, jaw=1.0, wide=1.04), skin='#ecbf9a', blush='#d9785e', sleeve=c, trouser='#4a4c46', shoe='#2f2826', hair_c='#6b4a30', gait='HC-MOT-024',
                    wear=[*nhac, *ao_khoac(c, dai=.10, nguc=.092, eo=.084, hong=.074, loe=.078, ve=0, n=5, cuc='#3a3f3a'), ('hair', P.cap_hair, dict(c='#6b4a30', part=.4)), ('face', P.beard, dict(c='#6b4a30', length=.40, w=.9)), ('face', P.moustache, dict(c='#6b4a30'))])
    if k == 1:      # người đội khăn hát bè nữ: khăn hoa, khăn vai, vẫn quần lính
        c = '#7a7f76'
        return dict(build=ng(NAM, h=.96, head=.120, neck=.044, shoulder=.062, arm_w=.028, jaw=.74, wide=1.0, eye=1.12), skin='#f2cba8', blush='#e0705c', sleeve=c, trouser='#4a4c46', shoe='#2f2826', hair_c='#a8703c', gait='HC-MOT-022',
                    wear=[*nhac, *ao_khoac(c, dai=.10, nguc=.062, eo=.058, hong=.056, loe=.062, ve=0, n=4, tui=False), ('skirt', A.tap_de, dict(c='#e8dcc0', dai=.22, yem=False, q0=.2)), ('hair', P.cap_hair, dict(c='#a8703c', line=52)), ('hair', M.khan_vuong, dict(c='#b5463a', dom='#f0dcb0')), ('face', M.ria, dict(c='#a8703c', w=.8)), ('over', A.khan_vai, dict(c='#d9b45a', dai=.13, rong=.076, tua=True))])
    if k == 2:      # gầy, cổ dài, kính
        c = '#4a5568'
        return dict(build=ng(NAM, h=1.05, head=.104, neck=.068, shoulder=.052, arm_w=.024, leg_w=.027, jaw=.56, long=1.14, wide=.86), skin='#f0cdae', sleeve=c, trouser='#5b5850', shoe='#2f2826', hair_c='#c9a060', gait='HC-MOT-018',
                    wear=[*nhac, *ao_khoac(c, dai=.11, nguc=.052, eo=.046, hong=.048, loe=.056, ve=0, n=5), ('hair', P.comb_over, dict(c='#c9a060')), ('face', P.glasses, dict(c='#3b3230'))])
    if k == 3:      # nhạc trưởng râu dài, đũa nhịp
        c = '#3b3f4a'
        return dict(build=ng(NAM, h=1.0, neck=.030, shoulder=.070, hunch=6, age=.5, brow_w=1.7), skin='#e6b898', sleeve=c, trouser='#3b3f4a', shoe='#2f2826', hair_c='#8a8078', gait='HC-MOT-024',
                    wear=[('back', A.dat_tay, dict(side='n', x=.225, y=.020)), ('back', A.dat_tay, dict(side='f', x=.200, y=-.030, form='open')), *ao_khoac(c, dai=.20, nguc=.066, eo=.060, hong=.060, loe=.076, ve=.36, nep=1), ('hair', P.shaggy, dict(c='#8a8078', n=8, spike=.26)), ('face', P.beard, dict(c='#8a8078', length=1.25, w=.92)), ('hat', _dua_nhip, {})])
    if k == 4:      # lính biển trẻ, mũ mềm, áo cổ rộng
        c = '#2f4468'
        return dict(build=ng(NAM, h=.98, shoulder=.076, jaw=.72, eye=1.06), skin='#efc49e', blush='#de8a70', sleeve=c, trouser='#e2dac6', shoe='#2f2826', hair_c='#7a5030', gait='HC-MOT-017',
                    wear=[*nhac, *hai_quan('#e2dac6', b=1.92, w0=1.4, w1=1.9), *ao_ngan(c, None, dai=.05, nguc=.066, eo=.056, hong=.054, loe=.056, nep=0), ('collar', _co_thuy_thu, {}), ('hair', P.cap_hair, dict(c='#7a5030')), ('hat', M.mu_thuy_thu, dict(c='#33415c', vien='#1f2838', dai=0.))])
    if k == 5:      # lùn, bụng tròn, hói
        c = '#6d6048'
        return dict(build=ng(NAM, h=.88, head=.130, neck=.006, torso=.290, belly=.058, shoulder=.080, arm_w=.036, leg_w=.040, jaw=1.0, wide=1.08), skin='#efc2a0', blush='#d9705a', sleeve=c, trouser='#4a4c46', shoe='#2f2826', hair_c='#7a6a58', gait='HC-MOT-024',
                    wear=[*nhac, *ao_khoac(c, dai=.09, nguc=.080, eo=.086, hong=.080, loe=.084, ve=0, n=4), ('hair', P.bald_fringe, dict(c='#7a6a58')), ('face', P.handlebar, dict(c='#7a6a58'))])
    c = '#7d7460'   # lính già chống nạng
    return dict(build=ng(ONG, h=.97, neck=.034, shoulder=.066, hunch=9, age=.7), skin='#e0b08c', sleeve=c, trouser='#565248', shoe='#2f2826', hair_c='#b9b2a4', gait='HC-MOT-020',
                wear=[('near_leg', A.quan_chan, {}), *ao_khoac(c, dai=.24, nguc=.066, eo=.062, hong=.062, loe=.082, ve=.2, lung='#3a2e26', bung=.064), ('hair', P.cap_hair, dict(c='#b9b2a4', line=60)), ('face', M.ria, dict(c='#b9b2a4', w=1.1, day=.16)), ('hat', D.nang, {})])


def _dua_nhip(g, S):
    """Đũa nhịp gọt từ đũa ăn."""
    q = A.khung(S, *S.pts['ha_n'])
    D.day(g, S, [q(-.012, .008), q(.105, -.085)], .008, '#f0e2bc')


def _co_thuy_thu(g, S, c='#dfe6ee', soc='#2f4468'):
    """Cổ lật vuông của áo lính biển, không phù hiệu."""
    k = A.quay(S)
    g.poly([S.trunk(1.04, -.044), S.trunk(.90, -.070 * k), S.trunk(.80, -.050 * k), S.trunk(.62, .010), S.trunk(.80, .058 * k), S.trunk(.92, .066 * k), S.trunk(1.04, .046), S.trunk(.86, .008)], c)
    if g.detail > .3:
        g.curve([S.trunk(.90, -.058 * k), S.trunk(.70, .006), S.trunk(.90, .056 * k)], g.width * 1.1, soc)
    g.poly([S.trunk(.70, -.006), S.trunk(.70, .020), S.trunk(.42, .024), S.trunk(.44, -.012)], '#1f2430')


@asset('HC-CHR-103', 'Dàn hợp xướng nam của trại, 7 dáng, có người đội khăn hát bè nữ', era='WW1', base='HC-MOT-011',
       basis='ảnh dàn hợp xướng nam trại Bandō 1918: tù binh mặc lẫn áo lục quân, hải quân đã tháo phù hiệu; bè nữ do nam hát, khăn hoa là chi tiết hài của kịch bản')
def hop_xuong(kieu=0):
    return bo('HC-CHR-103', _hop_xuong, 7, kieu)


# ================================================================ WW1-08: đĩa ghi âm
def _topi(g, S, c='#6d5a48', vien='#8a7458'):
    """Mũ vải Himalaya: chỏm lệch, vành gập, vải dệt trơn."""
    k = A.sau(S)
    with g.at(*S.skull(-k * .02, .48), rot=S.roll + 6 * S.f):
        r = S.r
        g.poly([(-r * .96, 0), (-r * .84, -r * .54), (-r * .20 * S.f, -r * .86), (r * .84, -r * .58), (r * .96, 0)], c, smooth=True)
        g.line([(-r * .98, -r * .03), (r * .98, -r * .03)], r * .24 + g.width, '#1b1820')
        g.line([(-r * .98, -r * .03), (r * .98, -r * .03)], r * .24, vien)


@asset('HC-CHR-104', 'Tù binh Himalaya kể chuyện: khăn dày quấn cổ, áo lính cũ', era='WW1', base='HC-MOT-016',
       basis='ảnh và hồ sơ ghi âm trại Halbmond 1915–1918: tù binh người Nepal và Garhwal mặc áo khoác lính cũ không phù hiệu, mũ vải, xà cạp, khăn len')
def kharka():
    c = '#77705a'
    return dict(build=ng(NAM, h=.94, head=.120, neck=.016, torso=.284, shoulder=.098, arm_w=.036, leg_w=.040, hand=.029, jaw=.90, wide=1.04, nose=.95, brow_w=1.2, eye=1.0), skin='#c9925e', blush='#b8694a', sleeve=c, cuff=1.25, trouser='#5f5a48', shoe='#3a2e26', hair_c='#1f1a19', gait='HC-MOT-024',
                wear=[*hai_chan(P.leg_wrap, c='#8a7f62', a=1.10, b=1.94, w=1.15), *ao_khoac(c, dai=.25, nguc=.084, eo=.076, hong=.072, loe=.094, ve=0, n=4, lung='#4a3a2c', bung=.078), ('hair', P.cap_hair, dict(c='#1f1a19')), ('face', M.ria, dict(c='#1f1a19', w=.95, day=.10)), ('collar', P.muffler, dict(c='#b5563a', wraps=2, tail=.24, w=.064)), ('hat', _topi, {})])


@asset('HC-CHR-105', 'Cô thư ký 1916: cổ áo trắng, tóc tết vòng, đầu ngón dính mực giấy than', era='WW1', base='HC-MOT-016',
       basis='ảnh thư ký đánh máy Đức thập niên 1910: áo sẫm cổ trắng rộng, tay áo che bụi, váy dài ngang mắt cá, tóc tết quấn đầu')
def elsa():
    c = '#3f4a63'
    return dict(build=ng(NU, h=.95, head=.114, neck=.054, shoulder=.054, arm_w=.024, leg_w=.029, jaw=.60, long=1.08, eye=1.08), skin='#f4d3b2', blush='#e2907e', lash=True, sleeve=c, trouser='#2f3038', shoe='#2a2428', hair_c='#a87444', gait='HC-MOT-017',
                wear=[*dam(c, dai=.42, eo=.040, nguc=.050, hong=.054, loe=.090, nep=2), ('skirt', P.belt, dict(c='#22242e', u=.08, w=.026, half=.046, buckle='#c9b06a')), ('collar', _co_rong, {}), *hai_tay(P.arm_ring, c='#22242e', a=1.10, b=1.86, w=1.30, w2=1.05), *hai_tay(_ngon_muc, c='#33385c'),
                      ('hair', P.cap_hair, dict(c='#a87444', line=52, part=0.)), ('hair', M.vong_tet, dict(c='#a87444'))])


def _co_rong(g, S, c='#f8f4e8'):
    """Cổ áo trắng bản rộng, hai cánh tròn phủ vai."""
    k = A.quay(S)
    g.path(smooth_path([S.trunk(1.06, -.040), S.trunk(.98, -.076 * k), S.trunk(.80, -.074 * k), S.trunk(.68, -.036 * k), S.trunk(.78, .002), S.trunk(.90, .012)], True), c)
    g.path(smooth_path([S.trunk(1.06, .044), S.trunk(.98, .078 * k), S.trunk(.80, .080 * k), S.trunk(.67, .046 * k), S.trunk(.78, .018), S.trunk(.90, .014)], True), c)
    g.ellipse(*S.trunk(.88, .013), S.h * .012, S.h * .012, '#b5463a', width=g.width * .7)


def _ngon_muc(g, S, side='n', c='#33385c'):
    """Đầu ngón tay dính mực giấy than."""
    h = S.pts['ha_' + side]
    r = S.b['hand'] * S.h
    g.ellipse(h[0] + S.f * r * .30, h[1] + r * .42, r * .62, r * .50, c, outline=False, shade_k=0, alpha=.85)
    if g.detail > .3:
        g.ellipse(h[0] - S.f * r * .4, h[1] - r * .1, r * .22, r * .18, c, outline=False, shade_k=0, alpha=.7)


@asset('HC-CHR-106', 'Người giữ kho lưu trữ: găng tay vải trắng, áo len, bưng hộp phẳng', era='WW1', base='HC-MOT-011',
       basis='nhân viên lưu trữ âm thanh Berlin năm 2014 (khung hiện đại của phim): áo len cài khuy, sơ mi, găng vải trắng khi chạm đĩa')
def weidner():
    c = '#6f7f6a'
    return dict(build=ng(ONG, h=.99, head=.110, neck=.054, torso=.268, shoulder=.056, hunch=9, arm_w=.026, leg_w=.029, hand=.025, jaw=.60, long=1.12, wide=.90, age=.7), skin='#eec6a4', blush='#dd8c76', sleeve=c, cuff=1.2, trouser='#5b5650', shoe='#3a322e', hair_c='#cfc9be', gait='HC-MOT-023',
                wear=[('back', A.dat_tay, dict(side='n', x=.130, y=-.120)), ('back', A.dat_tay, dict(side='f', x=.175, y=-.120)), ('trunk', P.torso, dict(c=c, chest=.060, waist=.060, hip=.060)), ('skirt', A.vay, dict(c=c, dai=.05, eo=.060, hong=.060, loe=.060, nep=0, vien='#55624f')), ('trunk', P.open_front, dict(c=c, inner='#eee7d8', w=.016, lo=.40)), ('trunk', P.buttons, dict(c='#3f4a3c', n=3, v=.014, lo=.06, hi=.36)), ('collar', P.lapel, dict(c='#eee7d8', inner='#eee7d8', depth=.12)),
                      ('hair', P.bald_fringe, dict(c='#cfc9be')), ('hair', P.comb_over, dict(c='#cfc9be')), ('face', M.kinh, dict(c='#5b4a3a', r=.24, lat=-4, day=True)), ('hat', K.hop_luu, {}), *hai_tay(A.gang, c='#f7f4ec', co=1.66, w=1.10)])


# ================================================================ WW2-01: chuyến ghe gạo
def _mau_don(g, S, p, u):
    """Mấu đòn gánh: đầu tre vát có khấc giữ quang."""
    n = -u[1], u[0]
    g.poly([(p[0] + u[0] * a * S.h + n[0] * b * S.h, p[1] + u[1] * a * S.h + n[1] * b * S.h) for a, b in ((-.03, -.013), (.018, -.006), (.018, .006), (-.03, .013))], '#8a6a34')
    g.line([(p[0] - u[0] * .018 * S.h + n[0] * -.013 * S.h, p[1] - u[1] * .018 * S.h + n[1] * -.013 * S.h), (p[0] - u[0] * .018 * S.h + n[0] * .013 * S.h, p[1] - u[1] * .018 * S.h + n[1] * .013 * S.h)], g.width * 1.6, '#3a2c18')


@asset('HC-CHR-107', 'Bà chủ ghe miền Nam: khăn rằn vấn đầu, đòn gánh chống như gậy', era='WW2', base='HC-MOT-004',
       basis='phụ nữ buôn ghe đồng bằng sông Cửu Long thập niên 1940: áo bà ba, quần lãnh đen ống rộng, khăn rằn, chân đất; đòn gánh tre')
def ba_sau():
    c = '#6f5a7a'
    da = '#c98f62'
    return dict(build=ng(BA, h=.84, head=.130, neck=.018, torso=.262, shoulder=.064, hip=.058, hunch=6, arm_w=.030, leg_w=.034, hand=.026, jaw=.80, wide=1.0, eye=.92, brow_w=1.2), skin=da, blush='#b8644a', sleeve=c, sleeve_len=.72, trouser='#2a2628', shoe_type='bare', hair_c='#8a8078', gait='HC-MOT-024',
                wear=[('back', A.dat_tay, dict(side='n', x=.195, y=-.050)), *hai_quan('#2a2628', b=1.72, w0=1.7, w1=2.3), *ao_ngan(c, None, dai=.13, nguc=.064, eo=.060, hong=.062, loe=.076, nep=0), ('trunk', P.buttons, dict(c='#d9cfb8', n=4, v=.012, r=.005)), ('hair_back', P.bun, dict(c='#8a8078', x=-.86, y=-.30, r=.34)), ('hair', P.cap_hair, dict(c='#8a8078', line=54, part=0.)), ('hat', M.khan_ran, dict(kieu='dau')),
                      ('hat', D.gay, dict(c='#c2a256', tren=.40, w=.026, dau=_mau_don, duoi=_mau_don))])


@asset('HC-CHR-108', 'Phu cao su già: lưng khòm, nón mê sờn vành, áo vá, tay nải nhỏ', era='WW2', base='HC-MOT-001',
       basis='phu đồn điền cao su gốc Bắc thập niên 1940: áo cánh vá, quần xắn, chân đất, nón mê cũ mang từ quê')
def ong_hoi():
    c = '#6d5540'
    da = '#c48c5e'
    return dict(build=ng(ONG, h=.95, head=.116, neck=.056, torso=.262, shoulder=.060, hunch=30, arm_w=.026, leg_w=.029, hand=.030, jaw=.62, age=.8, eye=.88), skin=da, sleeve=c, sleeve_len=.62, trouser=DA(da), shoe_type='bare', hair_c='#5b544c', gait='HC-MOT-019',
                wear=[*hai_quan('#6d675a', b=1.42, w0=1.35, w1=1.45, xan=True), *ao_ngan(c, None, dai=.11, nguc=.056, eo=.052, hong=.054, loe=.062, lung='#8a7a58'), ('trunk', P.patch, dict(c='#8a7a5a', u=.72, v=-.030, s=.030)), ('trunk', P.patch, dict(c='#4a5a60', u=.34, v=.018, s=.024)), ('collar', D.bao_vai, dict(c='#8d8468', w=.15, h=.085, x=-.075, y=.010)),
                      ('hair', P.cap_hair, dict(c='#5b544c', line=56)), ('face', P.wisp_beard, dict(c='#8a8078', n=3, length=.40, w=.26)), ('hat', M.non, dict(c='#b39a66', w=1.55, h=.74, me=True))])


@asset('HC-CHR-109', 'Bé gái mặc áo người lớn dài quá gối, tóc cháy nắng', era='WW2', base='HC-MOT-001',
       basis='trẻ lạc gia đình trên đường đói 1945 miền Trung: áo cánh người lớn buộc dây chuối ngang lưng, tay áo rũ quá bàn tay, chân đất')
def chim():
    c = '#7d93a6'
    da = '#c08a5c'
    return dict(build=be(9, h=.68, arm_w=.024, leg_w=.029, shoulder=.050, neck=.040), skin=da, blush='#b8644a', lash=True, sleeve=c, sleeve_len=1., cuff=1.7, trouser=DA(da), shoe_type='bare', hair_c='#8a5a34', gait='HC-MOT-022',
                wear=[('far_arm', K.tay_dai, dict(side='f', c=c, them=.060, w=1.9)), ('trunk', A.ao_suong, dict(c=c, dai=.27, vai=.060, nguc=.062, eo=.060, hong=.064, loe=.086, nep=2)), ('trunk', P.open_front, dict(c=c, inner=DA(da), w=.010, lo=.66)), ('skirt', P.belt, dict(c='#a8895a', u=.12, w=.016, half=.060, knot=True)), ('trunk', P.patch, dict(c='#6d7a80', u=.55, v=-.028, s=.030)), ('hair', P.shaggy, dict(c='#8a5a34', n=9, spike=.22, back=214)), ('near_arm', K.tay_dai, dict(side='n', c=c, them=.060, w=1.9))])


# ================================================================ WW2-02: Camargue
@asset('HC-CHR-110', 'Thợ cắt tóc Hải Phòng: ria tỉa, tóc bóng, lược kéo giắt túi áo', era='WW2', base='HC-MOT-002',
       basis='lính thợ Đông Dương ở Pháp 1939–1945; bộ dạng thợ cắt tóc thành thị: áo bờ lu ngắn trắng, sơ mi, tóc chải dầu, ria mỏng')
def tao():
    c = '#e9e4d6'
    return dict(build=ng(NAM, h=.96, head=.114, neck=.042, shoulder=.066, hunch=-5, arm_w=.028, leg_w=.032, hand=.023, jaw=.68, long=1.08, wide=.90, brow_w=.95, eye=.96), skin='#d9a878', sleeve=c, cuff=1.2, sleeve_len=.94, trouser='#3b4252', shoe='#1f1a1c', hair_c='#17131a', gait='HC-MOT-024',
                wear=[*ao_khoac(c, inner='#6f8a9a', dai=.15, nguc=.062, eo=.052, hong=.056, loe=.066, ve=.26, cuc='#8a8478', n=3), ('collar', P.tie, dict(c='#7b3433')), ('collar', D.mieng_luoc, dict(keo='#aab2b8')), ('hair', P.cap_hair, dict(c='#17131a', line=54, part=.45, volume=1.10)), ('hair', _vet_sang, {}), ('face', M.ria, dict(c='#17131a', w=.82, day=.055))])


def _vet_sang(g, S):
    """Vệt sáng trên tóc chải dầu và đường rẽ ngôi."""
    k = A.sau(S)
    g.curve([S.skull(-k * .30, .98), S.skull(k * .20, .94), S.skull(k * .66, .62)], S.r * .07, '#6d7488', a=.75)


@asset('HC-CHR-111', 'Chủ trang trại miền nam nước Pháp: bụng to, mũ rơm, khăn đỏ', era='WW2', base='HC-MOT-016',
       basis='chủ trại vùng Camargue thập niên 1940: sơ mi không cổ, gi lê, quần dạ đeo dải, khăn cổ đỏ, mũ rơm, ria rậm')
def roumestan():
    c = '#efe6d0'
    return dict(build=ng(NAM, h=.97, head=.126, neck=.004, torso=.300, thigh=.206, shin=.204, shoulder=.096, hip=.076, belly=.078, arm_w=.042, leg_w=.044, hand=.032, jaw=1.06, wide=1.10, nose=1.5, brow_w=1.7, age=.35), skin='#e6a67c', blush='#c9553f', sleeve=c, sleeve_len=.62, trouser='#6d5a42', shoe='#4a3426', hair_c='#b9b2a4', gait='HC-MOT-024',
                wear=[('trunk', P.torso, dict(c=c, chest=.092, waist=.098, hip=.092)), ('trunk', P.waistcoat, dict(c='#5b6b4a', shirt=c, chain='#c9a24a')), ('skirt', P.belt, dict(c='#7a3a2c', u=.02, w=.026, half=.084)), ('collar', P.scarf, dict(c='#c8322a', tail=.13)), ('collar', P.neck_tube, dict(c='#c8322a')), ('hair', P.cap_hair, dict(c='#b9b2a4', line=58)), ('face', P.moustache, dict(c='#8a7a68', w=1.35, droop=.3)), ('hat', P.brim_hat, dict(c='#dcbf78', crown=.56, brim=1.62, y=.56, band='#8a3a2c'))])


@asset('HC-CHR-112', 'Người chăn ngựa: mũ nồi, giày vải đế dây buộc cổ chân, đai vải đen', era='WW2', base='HC-MOT-014',
       basis='người Tây Ban Nha lưu vong làm chăn ngựa ở Camargue sau 1939: mũ nồi, đai vải quấn eo, áo gi lê, giày espadrille đế đay, cuộn dây thừng')
def vicente():
    c = '#8a8f9a'
    da = '#cf9a6c'
    return dict(build=ng(NAM, h=1.04, head=.106, neck=.046, torso=.264, thigh=.250, shin=.246, shoulder=.070, arm_w=.028, leg_w=.031, hand=.027, foot=.080, jaw=.72, long=1.12, wide=.88, nose=1.35, eye=.86, brow_w=1.3), skin=da, sleeve=c, sleeve_len=.60, trouser=DA(da), shoe='#e2d8c0', hair_c='#2f2826', gait='HC-MOT-023',
                wear=[*hai_chan(K.day_giay), *hai_quan('#4f4a40', b=1.58, w0=1.30, w1=1.25), *so_mi(c, nguc=.062, eo=.050, hong=.050, lung=None), ('trunk', P.open_front, dict(c='#3a332e', inner=c, w=.030, lo=.02)), ('skirt', P.belt, dict(c='#7d3b34', u=.07, w=.040, half=.046)), ('skirt', P.sash, dict(c='#7d3b34', u=.06, w=.018, half=.046, tail=.13)), ('trunk', P.rope_coil, dict(r=.085)),
                      ('hair', P.cap_hair, dict(c='#2f2826')), ('face', P.stubble, dict(c='#2f2826', a=.42)), ('hat', M.beret, dict(c='#1f1c24', lech=.46, y=.58))])


# ================================================================ WW2-03: bảo tàng khung trống
@asset('HC-CHR-113', 'Người dẫn khách bảo tàng: áo khoác dài, khăn len vá, tay xa lướt trên tường', era='WW2', base='HC-MOT-001',
       basis='nhân viên bảo tàng Leningrad mùa đông 1941–1942: áo dạ dài, khăn len lớn vá, ủng dạ, găng hở ngón; dáng tay lướt tường theo kịch bản')
def vera():
    c = '#3a3f52'
    return dict(build=ng(NU, h=1.03, head=.106, neck=.050, torso=.276, shoulder=.060, hunch=-3, arm_w=.027, leg_w=.032, jaw=.62, long=1.12, wide=.88, eye=.92, age=.5, nose=1.1), skin='#ecc8a8', sleeve=c, cuff=1.25, trouser='#5b564e', shoe='#6d6458', hair_c='#6b6058', gait='HC-MOT-018',
                wear=[('back', A.dat_tay, dict(side='f', x=.205, y=.045, form='flat')), *hai_ung('#6d6458', cao=.55, w=1.6), *ao_khoac(c, inner='#7d7468', dai=.40, nguc=.060, eo=.052, hong=.058, loe=.106, ve=0, cuc='#1f1e28', n=5, nep=2), ('hair_back', P.bun, dict(c='#6b6058', x=-.86, y=.06, r=.36)), ('hair', P.cap_hair, dict(c='#6b6058', line=52, part=.3)), ('over', A.khan_vai, dict(c='#a08a78', dai=.17, rong=.086, tua=True)), ('over', _va_khan, {})])


def _va_khan(g, S):
    """Hai miếng vá trên khăn len, đường mạng thô."""
    for u, v, s, c in ((.62, -.060, .024, '#6f7f8a'), (.52, .010, .020, '#b56a4a')):
        x, y = S.trunk(u, v)
        r = s * S.h
        g.poly([(x - r, y - r), (x + r, y - r * .9), (x + r * .9, y + r), (x - r * .9, y + r * .9)], c, width=g.width * .7)
        if g.detail > .3:
            for d in (-.6, 0, .6):
                g.line([(x - r * 1.25, y + r * d), (x - r * .75, y + r * d)], g.width * .8, '#efe6d0')


@asset('HC-CHR-114', 'Thủy thủ trẻ: mũ dải băng, áo sọc, tai to vểnh', era='WW2', base='HC-MOT-010',
       basis='thủy thủ Baltic thập niên 1940: mũ không lưỡi trai có hai dải băng trơn không chữ, áo khoác dạ ngắn, áo lót sọc ngang')
def lyosha():
    c = '#26304a'
    da = '#f2caa4'
    return dict(build=ng(NAM, h=1.0, head=.118, neck=.054, torso=.262, shoulder=.064, arm_w=.029, leg_w=.032, hand=.030, foot=.096, jaw=.70, eye=1.10, nose=.95), skin=da, blush='#e5836a', sleeve=c, cuff=1.2, sleeve_len=.86, trouser='#20273a', shoe='#1c1a20', hair_c='#c9a060', hide_ear=True, gait='HC-MOT-022',
                wear=[*hai_quan('#20273a', b=1.92, w0=1.35, w1=1.9), ('trunk', P.torso, dict(c='#eef0ee', chest=.060, waist=.054, hip=.052)), ('trunk', _ao_soc, {}), ('skirt', A.vay, dict(c=c, dai=.09, eo=.058, hong=.060, loe=.070, nep=0)), ('trunk', _vat_da, dict(c=c)), ('skirt', P.belt, dict(c='#14141a', u=.03, w=.024, half=.062, buckle='#c9a24a')),
                      ('hair_back', K.tai_to, dict(da=da, k=1.25)), ('hair', P.cap_hair, dict(c='#c9a060', line=48)), ('hair', K.tai_gan, dict(da=da, k=1.25)), ('hat', M.mu_thuy_thu, dict(c='#26304a', vien='#161b2a', dai=1.15))])


def _ao_soc(g, S, c='#33466e', n=8):
    """Sọc ngang của áo lót thủy thủ."""
    for i in range(n):
        u = .10 + .84 * i / (n - 1)
        g.curve([S.trunk(u, -.050), S.trunk(u - .012, .004), S.trunk(u, .054)], S.h * .010, c, cap='butt')


def _vat_da(g, S, c='#26304a'):
    """Áo khoác dạ ngắn mở ngực: hai vạt và ve to."""
    k = A.quay(S)
    b = S.b['belly']
    g.poly([S.trunk(1.03, -.044), S.trunk(.94, -.070 * k), S.trunk(.40, -.066 * k), S.trunk(-.04, -.064 * k), S.trunk(-.04, -.006), S.trunk(.46, -.020 * k), S.trunk(.98, -.030)], c)
    g.poly([S.trunk(1.03, .046), S.trunk(.94, .066 * k), S.trunk(.40, .064 * k + b), S.trunk(-.04, .062 * k + b), S.trunk(-.04, .010), S.trunk(.46, .036 * k), S.trunk(.96, .044)], c)
    g.poly([S.trunk(1.02, -.040), S.trunk(.88, -.052 * k), S.trunk(.66, -.040 * k), S.trunk(.56, -.018 * k), S.trunk(.96, -.030)], shade(c, .16))
    g.poly([S.trunk(1.02, .046), S.trunk(.88, .062 * k), S.trunk(.68, .056 * k), S.trunk(.56, .034 * k), S.trunk(.94, .044)], shade(c, .16))


@asset('HC-CHR-115', 'Thợ mộc già của bảo tàng: râu rậm, đinh ngậm miệng, tạp dề túi búa', era='WW2', base='HC-MOT-001',
       basis='thợ mộc bảo tàng Nga thập niên 1940: áo sơ mi cổ đứng, tạp dề vải bạt, mũ lưỡi trai, ủng; đinh ngậm môi là thói quen nghề')
def stepan():
    c = '#7a6f5a'
    return dict(build=ng(ONG, h=.94, head=.124, neck=.012, torso=.284, shoulder=.088, hip=.056, hunch=12, arm_w=.036, leg_w=.038, hand=.031, jaw=.90, wide=1.02, nose=1.7, brow_w=1.9), skin='#e0ae88', blush='#c96a52', sleeve=c, sleeve_len=.64, trouser='#4a463e', shoe='#33291f', hair_c='#d3ccbe', gait='HC-MOT-018',
                wear=[*hai_ung('#33291f', cao=.74, w=1.5), ('trunk', P.torso, dict(c=c, chest=.080, waist=.074, hip=.070)), ('skirt', A.vay, dict(c=c, dai=.08, eo=.070, hong=.070, loe=.076, nep=0)), ('collar', P.stand_collar, dict(c=c, h=.034)), ('skirt', A.tap_de, dict(c='#8d7a55', dai=.25, tui='#6d5c3c', hong=.070, loe=.078)), ('skirt', _bua_tui, {}), ('hair', P.cap_hair, dict(c='#d3ccbe', line=58)), ('face', P.beard, dict(c='#d3ccbe', length=.80, w=.95)), ('face', M.ria, dict(c='#d3ccbe', w=1.2, day=.20)), ('face', M.ngam_dinh, {}), ('hat', P.flat_cap, dict(c='#4a4a52'))])


def _bua_tui(g, S):
    """Búa giắt quai tạp dề."""
    q = A.khung(S, *S.trunk(.02, -.048))
    D.day(g, S, [q(0, -.02), q(-.004, .100)], .012, '#a8804a')
    g.poly([q(-.034, -.040), q(.026, -.040), q(.026, -.014), q(-.020, -.014), q(-.038, -.024)], '#6d7278')


# ================================================================ WW2-04: thư kẹp trong giấy
@asset('HC-CHR-116', 'Nữ sinh Nhật thời chiến: băng trán, hai bím tóc, tay áo buộc xắn, quần thụng', era='WW2', base='HC-MOT-008',
       basis='nữ sinh lao động công xưởng Nhật 1944: áo thủy thủ hoặc áo kimono cắt ngắn, dây tasuki buộc tay áo, quần monpe túm gấu; băng trán trắng trơn, không ký hiệu')
def chiyo_tre():
    c = '#4a5878'
    return dict(build=ng(NU, h=.90, head=.122, neck=.048, shoulder=.052, arm_w=.025, leg_w=.032, jaw=.66, eye=1.10, wide=.98), skin='#f0cda6', blush='#e08a74', lash=True, sleeve=c, sleeve_len=.44, trouser='#5b5148', shoe_type='boot', shoe='#c9ab7c', hair_c='#1a161c', gait='HC-MOT-017',
                wear=[*hai_quan('#5b5148', b=1.86, w0=2.0, w1=2.1, tum=True), ('trunk', P.torso, dict(c=c, chest=.054, waist=.048, hip=.052)), ('collar', P.cross_collar, dict(c='#efe9dc', w=.018)), ('skirt', P.belt, dict(c='#5b5148', u=.06, w=.050, half=.052, knot=True)), ('collar', P.crossed_cords, dict(c='#efe9dc')), ('hair_back', M.bim, dict(c='#1a161c', dai=1.35, w=.24, buoc='#efe9dc')), ('hair', P.cap_hair, dict(c='#1a161c', line=46, part=0., fringe=.35)), ('hair', P.headband, dict(c='#f6f2e8', w=.20, tails=True))])


@asset('HC-CHR-117', 'Bà lão áo len xám: lưng thẳng, hai tay luôn đút túi', era='WW2', base='HC-MOT-001',
       basis='phụ nữ Nhật gần sáu mươi tuổi năm 1987: áo len cài khuy rộng có túi, váy dạ, tóc uốn ngắn, giày bệt')
def chiyo_gia():
    c = '#9a9da4'
    return dict(build=ng(BA, h=.88, head=.124, neck=.042, torso=.262, shoulder=.056, hunch=-4, arm_w=.029, leg_w=.029, jaw=.70, age=.8, eye=.86), skin='#ecc6a2', blush='#d98c76', sleeve=c, cuff=1.2, trouser='#cdb294', shoe='#4a3a3c', hair_c='#b9b6b8', gait='HC-MOT-024',
                wear=[('back', K.tay_tui, {}), ('trunk', A.vay, dict(c='#5a4a5c', dai=.31, eo=.054, hong=.060, loe=.074)), ('trunk', P.torso, dict(c=c, chest=.064, waist=.064, hip=.066)), ('skirt', A.vay, dict(c=c, dai=.13, eo=.064, hong=.066, loe=.074, nep=0, vien='#7d8088')), ('trunk', P.open_front, dict(c=c, inner='#efe6d8', w=.012, lo=.34)), ('trunk', P.buttons, dict(c='#5b5e66', n=3, v=.012, lo=-.02, hi=.30)), ('collar', P.turtleneck, dict(c='#efe6d8', h=.034)), ('hair', M.toc_uon, dict(c='#b9b6b8', dai=.36)), ('over', K.mieng_tui, dict(c='#a6a9b0'))])


@asset('HC-CHR-118', 'Cô bé trang trại: tóc rơm buộc hai chùm, váy yếm, đầu gối trầy dán băng', era='WW2', base='HC-MOT-002',
       basis='trẻ em nông trại miền tây nước Mỹ 1945: váy yếm vải bông kẻ, áo sơ mi ngắn tay, bốt da cũ, băng dán đầu gối')
def helen():
    da = '#f4cda6'
    return dict(build=be(8, h=.67, leg_w=.036), skin=da, blush='#e8836a', lash=True, sleeve='#f0e2c0', sleeve_len=.30, trouser=DA(da), shoe='#7a4a2c', hair_c='#e2b85a', gait='HC-MOT-022',
                wear=[*hai_chan(A.goi_tray), ('near_leg', P.bandage, dict(side='n', c='#e8c9a8')), *hai_ung('#7a4a2c', cao=.34, w=1.45), ('trunk', P.torso, dict(c='#f0e2c0', chest=.056, waist=.054, hip=.056)), ('skirt', A.vay, dict(c='#c8553f', dai=.17, eo=.056, hong=.062, loe=.096, nep=3)), ('collar', quan_yem, dict(c='#c8553f', hong=.056)), ('hair_back', K_hai_chum, dict(c='#e2b85a')), ('hair', P.shaggy, dict(c='#e2b85a', n=7, spike=.14, back=190)), ('face', _tan_nhang, {})])


def K_hai_chum(g, S, c='#e2b85a', buoc='#4f7a9a'):
    """Hai chùm tóc rơm buộc lệch, xòe ra hai bên: tóc (hair) không nhuộm lại trong đám đông."""
    sw = .05 * math.sin(g.t * 2.1)
    for s, y in ((-1, .02), (1, .18)):
        a = S.skull(s * .92, y)
        g.poly([a, S.skull(s * 1.30, y + .22), S.skull(s * (1.72 + sw), y - .02), S.skull(s * (1.50 + sw), y - .16), S.skull(s * (1.76 + sw), y - .40), S.skull(s * 1.38, y - .36), S.skull(s * 1.30, y - .66), S.skull(s * 1.04, y - .26)], c)
        g.ellipse(*S.skull(s * 1.02, y), S.r * .13, S.r * .15, buoc)


def _tan_nhang(g, S, c='#c98a5c'):
    for lon in (-34, -26, -30, 26, 34, 30):
        q, vis = S.face(lon, -10 - (lon % 4) * 3)
        if vis > .3 and g.detail > .4:
            g.ellipse(*q, S.r * .022, S.r * .022, c, outline=False, shade_k=0)


# ================================================================ WW2-05: tấm rèm ở Hồng Khẩu
def _blum(k):
    chung = dict(skin='#ecc6a4', trouser='#33323c', shoe='#1f1c20', hair_c='#5b4a40')
    if not k:       # lúc mới tới: bành tô dài, mũ homburg, dáng thẳng
        c = '#4a3f4c'
        return dict(chung, build=ng(NAM, h=1.10, head=.100, neck=.054, shoulder=.064, hunch=-3, arm_w=.026, leg_w=.029, jaw=.58, long=1.14, wide=.86, nose=1.35, eye=.90, age=.35), sleeve=c, cuff=1.15, gait='HC-MOT-024',
                    wear=[*ao_khoac(c, inner='#efe8da', dai=.40, nguc=.060, eo=.050, hong=.056, loe=.092, ve=.36, cuc='#1f1a20', n=3, nep=1), ('collar', _co_long, {}), ('collar', P.tie, dict(c='#7b3433')), ('collar', D.thuoc_day, {}), ('hair', P.cap_hair, dict(c='#5b4a40', line=54)), ('face', M.ria, dict(c='#5b4a40', w=.9)), ('hat', _mu_homburg, {})])
    return dict(chung, build=ng(NAM, h=1.08, head=.102, neck=.060, shoulder=.058, hunch=8, arm_w=.024, leg_w=.027, jaw=.54, long=1.16, wide=.84, nose=1.4, eye=.92, age=.6), sleeve='#6f8a7a', cuff=1.3, hair_c='#8a8078', gait='HC-MOT-018',       # về sau: áo chắp vải rèm, đầu trần
                wear=[('trunk', K.ao_chap, {}), ('far_arm', P.arm_ring, dict(side='f', c='#a8573f', a=1.0, b=1.6, w=1.2)), ('collar', P.lapel, dict(c='#c9a45a', inner='#e2dac6', depth=.22)), ('collar', D.thuoc_day, {}), ('hair', P.comb_over, dict(c='#8a8078')), ('hair', P.bald_fringe, dict(c='#8a8078')), ('face', P.stubble, dict(c='#8a8078', a=.35)), ('near_arm', P.arm_ring, dict(side='n', c='#5b5f78', a=1.0, b=1.55, w=1.2))])


def _co_long(g, S, c='#2a2228'):
    """Cổ áo khoác viền nhung đen."""
    k = A.quay(S)
    g.poly([S.trunk(1.05, -.046), S.trunk(.93, -.064 * k), S.trunk(.80, -.040 * k), S.trunk(.98, -.024)], c)
    g.poly([S.trunk(1.05, .048), S.trunk(.93, .068 * k), S.trunk(.80, .056 * k), S.trunk(.98, .034)], c)


def _mu_homburg(g, S, c='#33303a', band='#1c1a20'):
    """Mũ phớt cứng vành cong, chỏm lõm giữa."""
    with g.at(*S.skull(0, .52), rot=S.roll):
        r = S.r
        g.path(smooth_path([(-r * .82, 0), (-r * .78, -r * .74), (-r * .34, -r * .98), (0, -r * .84), (r * .34, -r * .98), (r * .78, -r * .74), (r * .82, 0)], True), c)
        g.line([(-r * .82, -r * .10), (r * .82, -r * .10)], r * .20, band)
        g.path(smooth_path([(-r * 1.36, -r * .14), (-r * .8, r * .08), (r * .8, r * .08), (r * 1.36, -r * .14), (r * .9, -r * .04), (-r * .9, -r * .04)], True), shade(c, .08))


@asset('HC-CHR-119', 'Thợ may Vienna: bành tô dài thanh lịch (dáng 0), về sau áo chắp mảnh rèm (dáng 1)', era='WW2', base='HC-MOT-002',
       basis='người tị nạn Do Thái ở Hồng Khẩu 1941–1945: bành tô Trung Âu, mũ phớt; áo chắp từ rèm là chi tiết của kịch bản; thước dây quàng cổ')
def blum(kieu=0):
    return bo('HC-CHR-119', _blum, 2, kieu)


@asset('HC-CHR-120', 'Người kéo xe Thượng Hải: nón nan, quần xắn cao, bắp chân gân guốc (xe kéo là đạo cụ riêng)', era='WW2', base='HC-MOT-007',
       basis='ảnh phu kéo xe Thượng Hải thập niên 1930–1940: áo ngắn hở ngực, quần xắn quá gối, giày cỏ, nón nan tròn, khăn lau vắt cổ')
def tham():
    c = '#5f6f80'
    da = '#c08a5a'
    return dict(build=ng(NAM, h=.98, head=.110, neck=.044, torso=.258, thigh=.246, shin=.244, shoulder=.072, arm_w=.027, leg_w=.037, hand=.027, foot=.086, jaw=.74, long=1.08, wide=.92, eye=.88), skin=da, sleeve=c, sleeve_len=.34, trouser=DA(da), shoe='#c2a468', hair_c='#2a2424', gait='HC-MOT-021',
                wear=[*hai_chan(_bap_chan, da=da), *hai_quan('#4a4a4c', b=.96, w0=1.5, w1=1.6, xan=True), ('trunk', A.than_tran, dict(c=DA(da), nguc=.062, eo=.050, hong=.050, suon=True)), ('skirt', A.vay, dict(c=c, dai=.08, eo=.056, hong=.058, loe=.068, nep=0)), ('trunk', P.open_front, dict(c=c, inner=DA(da), w=.032, lo=-.02)), ('skirt', P.belt, dict(c='#2f2a2a', u=.02, w=.024, half=.058, knot=True)), ('collar', P.scarf, dict(c='#efe8d8', tail=.17)), ('collar', P.neck_tube, dict(c='#efe8d8')),
                      ('hair', P.cap_hair, dict(c='#2a2424')), ('face', P.stubble, dict(c='#2a2424', a=.36)), ('hat', K.mu_nan, {})])


def _bap_chan(g, S, side='n', da='#c08a5a'):
    """Bắp chân nổi khối và hai đường gân."""
    k, a = S.pts['kn_' + side], S.pts['an_' + side]
    c = shade(da, -.18) if side == 'f' else da
    w = S.b['leg_w'] * S.h
    at = lambda z, d: (lerp(k[0], a[0], z) - S.f * d * w, lerp(k[1], a[1], z))
    g.path(smooth_path([at(.04, .30), at(.20, .74), at(.40, .84), at(.62, .56), at(.80, .34), at(.80, -.34), at(.40, -.46), at(.04, -.46)], True), c)
    if g.detail > .3:
        g.curve([at(.16, .10), at(.38, .34), at(.64, .10)], g.width * .8, shade(da, -.34))
        g.curve([at(.30, -.18), at(.56, -.10), at(.78, -.16)], g.width * .7, shade(da, -.30))


@asset('HC-CHR-121', 'Bé gái chui rèm: mép rèm hoa vắt trên đầu và lưng, đầu tròn tóc mái', era='WW2', base='HC-MOT-007',
       basis='trẻ em ngõ Thượng Hải thập niên 1940: áo bông cài vạt, quần bông, giày vải; mảnh rèm là đạo cụ của phim gắn theo người')
def tieu_mai():
    c = '#d9a24a'
    r = '#a8483c'
    return dict(build=be(6, h=.56, head=.196, wide=1.10, long=.98), skin='#f2cda4', blush='#e5806a', lash=True, sleeve=c, cuff=1.4, trouser='#4a5a74', shoe='#26242c', hair_c='#17141a', gait='HC-MOT-022',
                wear=[('back', K.rem_trum, dict(c=r, lop='sau')), *hai_quan('#4a5a74', b=1.86, w0=1.5, w1=1.6), ('trunk', P.torso, dict(c=c, chest=.072, waist=.074, hip=.074)), ('skirt', A.vay, dict(c=c, dai=.07, eo=.072, hong=.074, loe=.082, nep=0)), ('trunk', P.quilt, dict(c=c, n=3)), ('collar', P.stand_collar, dict(c=r, h=.030)), ('hair', P.cap_hair, dict(c='#17141a', line=40, fringe=.9)), ('hat', K.rem_trum, dict(c=r, lop='tren'))])


# ================================================================ WW2-06: những người thầy
@asset('HC-CHR-122', 'Cô bé mũ len đỏ chóp dài, ủng quá cỡ', era='WW2', base='HC-MOT-010',
       basis='học trò Na Uy mùa đông 1942: mũ len đỏ có chóp, áo khoác len, váy dày, tất len, ủng mượn quá cỡ; không huy hiệu')
def solveig():
    c = '#5d7080'
    return dict(build=be(12, h=.80, head=.146, foot=.124, neck=.030), skin='#f6d4b6', blush='#e8786a', lash=True, sleeve=c, cuff=1.35, trouser='#e2d8c4', shoe='#3a2e2a', hair_c='#d9b46a', gait='HC-MOT-018',
                wear=[*hai_ung('#3a2e2a', cao=.70, w=2.15), *ao_khoac(c, dai=.16, nguc=.062, eo=.060, hong=.064, loe=.084, ve=0, n=4), ('trunk', A.vay, dict(c='#3f3a4c', dai=.25, eo=.054, hong=.062, loe=.090)), ('collar', P.muffler, dict(c='#d9cba8', wraps=1, tail=.18)), ('hair_back', M.bim, dict(c='#d9b46a', dai=1.2, w=.22, buoc='#5d7080')), ('hair', P.cap_hair, dict(c='#d9b46a', line=46, part=0.)), ('hat', K.mu_len_chop, dict(line=30))])


def _phan(g, S, c='#f6f3ea'):
    """Bụi phấn trên vai và ngực áo."""
    if g.detail < .15:
        return
    r = g.rng('phan')
    for u0, v0, n, a in ((.93, -.052, 20, .9), (.90, .052, 14, .8), (.60, .020, 10, .5)):
        for _ in range(n):
            x, y = S.trunk(u0 + r.uniform(-.09, .05), v0 + r.uniform(-.020, .020))
            k = S.h * r.uniform(.0025, .0060)
            g.ellipse(x, y, k * 1.3, k, c, outline=False, shade_k=0, alpha=a)


@asset('HC-CHR-123', 'Thầy giáo áo cổ lọ: vai dính phấn, đi khập khiễng, kẹp chồng vở', era='WW2', base='HC-MOT-001',
       basis='giáo viên Na Uy 1942 bị đưa đi Kirkenes: áo len cổ lọ, vét dạ cũ, kính; không huy hiệu; viên phấn và chồng vở là đồ nghề')
def aas():
    c = '#5a4a3c'
    return dict(build=ng(NAM, h=1.03, head=.108, neck=.046, shoulder=.070, hunch=7, arm_w=.029, leg_w=.032, hand=.025, jaw=.70, long=1.10, wide=.92, nose=1.25, age=.4), skin='#efc6a2', blush='#dd846c', sleeve=c, cuff=1.15, trouser='#5b5e66', shoe='#2f2826', hair_c='#8a6a48', gait='HC-MOT-020',
                wear=[*ao_khoac(c, inner='#8d9aa6', dai=.15, nguc=.064, eo=.056, hong=.058, loe=.068, ve=.52, n=2), ('collar', P.turtleneck, dict(c='#8d9aa6', h=.066)), ('collar', _phan, {}), ('hair', P.cap_hair, dict(c='#8a6a48', line=56, part=.4, volume=1.12)), ('face', M.kinh, dict(c='#3b3230', r=.25, lat=2)), ('hat', _vo_nach, {}), *hai_tay(P.arm_ring, c='#7a6650', a=.86, b=1.16, w=1.32)])


def _vo_nach(g, S):
    """Chồng vở kẹp nách, viên phấn cài dưới dây buộc."""
    q = A.khung(S, *S.trunk(.40, -.006))
    for i, c in enumerate(('#7d8a6a', '#b5764a', '#5a6f8a')):
        y = -.040 + i * .026
        g.poly([q(-.095, y), q(.085, y - .014), q(.088, y + .010), q(-.092, y + .024)], c)
    D.day(g, S, [q(-.004, -.052), q(.002, .040)], .008, '#33282a')


@asset('HC-CHR-124', 'Lao công coi lò: tạp dề da, que cời lò, râu quai nón bạc', era='WW2', base='HC-MOT-004',
       basis='lao công trường học Bắc Âu thập niên 1940: tạp dề da, sơ mi xắn tay, dải đeo quần, ủng, que cời lò than; vết muội trên má')
def tollef():
    c = '#8a8f86'
    return dict(build=ng(ONG, h=.90, head=.126, neck=.008, torso=.292, thigh=.206, shin=.204, shoulder=.098, hip=.064, belly=.030, hunch=17, arm_w=.040, leg_w=.040, hand=.033, jaw=1.0, wide=1.06, nose=1.6, brow_w=2.0), skin='#dba17c', blush='#c25c46', sleeve=c, sleeve_len=.46, trouser='#4a4640', shoe='#2a2422', hair_c='#c9c4b8', gait='HC-MOT-019',
                wear=[('back', A.dat_tay, dict(side='n', x=.185, y=-.150)), *hai_ung('#2a2422', cao=.50, w=1.4), ('trunk', P.torso, dict(c=c, chest=.086, waist=.084, hip=.076)), ('skirt', A.tap_de, dict(c='#7a4a2c', dai=.29, hong=.078, loe=.092, vien='#5a3520')), ('hair', P.bald_fringe, dict(c='#c9c4b8')), ('face', _quai_non, {}), ('face', _muoi_lo, {}), ('hat', D.gay, dict(c='#4a4a50', tren=.05, w=.013, dau=_tay_cam, duoi=_moc_lo))])


def _quai_non(g, S, c='#c9c4b8'):
    """Râu quai nón rậm hai má, cằm cạo."""
    for s in (-1, 1):
        g.path(smooth_path([S.face(s * 78, 18, 1.04)[0], S.face(s * 52, 6, 1.03)[0], S.face(s * 40, -26, 1.03)[0], S.face(s * 52, -44, 1.10)[0], S.face(s * 80, -34, 1.16)[0]], True), c)


def _muoi_lo(g, S):
    q, vis = S.face(30, -8)
    g.ellipse(*q, S.r * .13, S.r * .07, '#4a4040', outline=False, shade_k=0, alpha=.6, rot=-20)


def _tay_cam(g, S, p, u):
    g.c.drawCircle(p[0] + u[0] * S.h * .018, p[1] + u[1] * S.h * .018, S.h * .018, g.stroke_paint('#1b1820', S.h * .012 + g.width))
    g.c.drawCircle(p[0] + u[0] * S.h * .018, p[1] + u[1] * S.h * .018, S.h * .018, g.stroke_paint('#6d6f78', S.h * .010))


def _moc_lo(g, S, p, u):
    n = -u[1] * S.f, u[0] * S.f
    a = p[0] - u[0] * S.h * .012, p[1] - u[1] * S.h * .012
    D.day(g, S, [a, (a[0] - n[0] * S.h * .030, a[1] - n[1] * S.h * .030 - S.h * .004), (a[0] - n[0] * S.h * .044, a[1] - n[1] * S.h * .044 - S.h * .024)], .012, '#c8592f')


# ================================================================ WW2-07: con tàu chở lúa mì
@asset('HC-CHR-125', 'Thư ký cảng: áo khoác xám rộng thùng thình, sổ kẹp nách, chìa khóa đeo cổ', era='WW2', base='HC-MOT-001',
       basis='nhân viên cảng Piraeus mùa đông 1941–1942: áo khoác cũ rộng ra vì sụt cân, sơ mi khép cổ, sổ kiểm hàng, chìa khóa kho')
def thanasis():
    c = '#8d9096'
    return dict(build=ng(NAM, h=1.0, head=.110, neck=.066, shoulder=.050, arm_w=.022, leg_w=.026, hand=.024, hunch=8, jaw=.52, long=1.14, wide=.84, nose=1.45, eye=1.04, age=.6, brow_w=1.3), skin='#dcae84', sleeve=c, cuff=1.9, sleeve_len=1., trouser='#5b5a60', shoe='#33292a', hair_c='#3a3232', gait='HC-MOT-018',
                wear=[('far_arm', K.tay_dai, dict(side='f', c=c, them=.004, w=2.1)), *hai_quan('#5b5a60', b=1.94, w0=1.5, w1=1.7), *ao_khoac(c, inner='#e8e2d4', dai=.24, nguc=.084, eo=.088, hong=.090, loe=.112, ve=.44, cuc='#4a4c54', n=2, nep=2), ('collar', D.chia_co, {}), ('hair', P.comb_over, dict(c='#3a3232')), ('hair', P.bald_fringe, dict(c='#3a3232')), ('face', M.ria, dict(c='#3a3232', w=.9, day=.12)), ('hat', _so_kiem, {}), ('near_arm', K.tay_dai, dict(side='n', c=c, them=.004, w=2.1))])


def _so_kiem(g, S, c='#33465a'):
    """Sổ kiểm hàng kẹp nách, bút chì cài gáy."""
    q = A.khung(S, *S.trunk(.36, .004))
    g.poly([q(-.082, -.050), q(.084, -.064), q(.090, .036), q(-.076, .050)], c)
    g.poly([q(-.076, .050), q(.090, .036), q(.090, .050), q(-.074, .064)], '#efe6cc')
    D.day(g, S, [q(-.050, -.066), q(.060, -.076)], .009, '#c9a24a')


@asset('HC-CHR-126', 'Phu khuân vác cảng: vai rộng, khăn quấn đầu, ria muối tiêu, bao lúa trên vai', era='WW2', base='HC-MOT-001',
       basis='phu bốc vác Istanbul và Piraeus thập niên 1940 (hamal): khăn quấn đầu, áo gi lê nỉ, đai vải rộng, quần thụng; bao lúa mì')
def hasan():
    c = '#d9d0bc'
    da = '#c08a5e'
    return dict(build=ng(NAM, h=1.04, head=.104, neck=.004, torso=.298, shoulder=.122, hip=.064, belly=.016, hunch=9, arm_w=.045, leg_w=.044, hand=.036, foot=.094, jaw=.98, wide=1.04, nose=1.4, brow_w=1.7), skin=da, sleeve=c, sleeve_len=.52, trouser='#4a4238', shoe='#33261f', hair_c='#5b524c', gait='HC-MOT-025',
                wear=[*hai_quan('#4a4238', b=1.84, w0=1.75, w1=1.7, tum=True), ('trunk', P.torso, dict(c=c, chest=.102, waist=.086, hip=.076)), ('trunk', P.open_front, dict(c='#7a3f34', inner=c, w=.040, lo=.02)), ('skirt', P.belt, dict(c='#3f5f6a', u=.07, w=.060, half=.070)), ('collar', D.bao_vai, dict(c='#c9ab74', w=.33, h=.125, x=-.05, y=.052)),
                      ('hair', P.cap_hair, dict(c='#5b524c')), ('face', P.moustache, dict(c='#9a938a', w=1.3)), ('face', P.stubble, dict(c='#5b524c', a=.40)), ('hat', M.khan_dong, dict(c='#b0563c', lop=2, day=.24, duoi=.5))])


@asset('HC-CHR-127', 'Bé gái váy may từ rèm hoa: khuyên rèm còn ở gấu, đầu gối to hơn bắp chân', era='WW2', base='HC-MOT-010',
       basis='Athens mùa đông đói 1941–1942: quần áo trẻ em cắt lại từ vải nhà; vẽ gầy vừa phải, không khai thác hình ảnh đau đớn')
def myrto():
    da = '#dcae86'
    c = '#7f9a78'
    return dict(build=be(9, h=.70, arm_w=.021, leg_w=.023, neck=.046, shoulder=.044, eye=1.24), skin=da, lash=True, sleeve='#c9bfae', sleeve_len=.90, trouser=DA(da), shoe='#5b4234', hair_c='#2a2226', gait='HC-MOT-017',
                wear=[*hai_chan(K.dau_goi, da=da, k=2.1), *dam(c, dai=.185, eo=.050, nguc=.052, hong=.058, loe=.104, nep=4), ('skirt', K.hoa_van, dict(dai=.185, eo=.050, hong=.058, loe=.104, c='#f0e2c4', la='#c8553f', to=1.15)), ('skirt', _khuyen_gau, {}), ('hair_back', P.side_hair, dict(c='#2a2226', length=.70, w=.34)), ('hair', P.cap_hair, dict(c='#2a2226', line=44, fringe=.6))])


def _khuyen_gau(g, S, dai=.185, n=6):
    """Khuyên rèm bằng đồng còn sót ở gấu váy."""
    ta = A.Ta(S, [(.10, .05, .05)], dai, .058, .104, .104)
    for i in range(n):
        x, y = ta.tai(ta.L * .985, .06 + .88 * i / (n - 1))
        g.c.drawCircle(x, y + S.h * .012, S.h * .013, g.stroke_paint('#1b1820', S.h * .009 + g.width))
        g.c.drawCircle(x, y + S.h * .012, S.h * .013, g.stroke_paint('#d9b45a', S.h * .008))


# ================================================================ WW2-08: kho danh sách phơi giấy
@asset('HC-CHR-128', 'Nhân viên phơi giấy: blouse xám, găng vải, hai tay giữ tờ giấy ướt', era='WW2', base='HC-MOT-011',
       basis='kho lưu trữ tị nạn châu Âu 1946: áo blouse xám, tóc cắt ngắn, găng vải mềm; giấy ướt vớt từ nước không vẽ chữ')
def hanna():
    c = '#9296a0'
    return dict(build=ng(NU, h=.97, head=.114, neck=.054, shoulder=.052, arm_w=.024, leg_w=.029, jaw=.62, eye=1.10, long=1.08), skin='#f0cdb0', blush='#d98e80', lash=True, sleeve=c, cuff=1.1, trouser='#cdb294', shoe='#3a3236', hair_c='#4a3a34', gait='HC-MOT-023',
                wear=[('back', A.dat_tay, dict(side='n', x=.110, y=-.010)), ('back', A.dat_tay, dict(side='f', x=.215, y=-.005)), *ao_khoac(c, inner='#efe6dc', dai=.29, nguc=.056, eo=.052, hong=.056, loe=.076, ve=.16, cuc='#5b5e68', n=4, lung='#7d818c', bung=.055), ('hair', M.toc_bup, dict(c='#4a3a34', dai=.16, mai=.3)), ('hat', K.to_giay, {}), *hai_tay(A.gang, c='#f2ede0', co=1.70, w=1.12)])


@asset('HC-CHR-129', 'Cậu bé đưa giấy: mũ lưỡi trai to, quần cụt, cặp học trò thò giấy', era='WW2', base='HC-MOT-002',
       basis='trẻ trại tị nạn Đức 1946: áo khoác cắt lại, quần cụt, tất len, mũ lưỡi trai người lớn, cặp da học trò đeo chéo')
def dawid():
    c = '#5b6b4f'
    da = '#efc8a4'
    return dict(build=be(12, h=.80, head=.142), skin=da, blush='#e0806a', sleeve=c, cuff=1.25, trouser=DA(da), shoe='#4a3428', hair_c='#6b4430', gait='HC-MOT-021',
                wear=[*hai_chan(P.leg_wrap, c='#8a7f70', a=1.30, w=1.35, w2=1.35, plain=True), *hai_quan('#4a4238', b=.88, w0=1.5, w1=1.7), *ao_khoac(c, inner='#c8553f', dai=.10, nguc=.060, eo=.056, hong=.058, loe=.066, ve=.24, n=2), ('hair', M.toc_bup, dict(c='#6b4430', dai=.26)), ('hat', P.flat_cap, dict(c='#6d5a48', k=1.32, y=.46)), ('hat', _cap_hoc_tro, {})])


def _cap_hoc_tro(g, S, c='#9a6236'):
    """Cặp học trò đeo chéo, giấy thò ra khỏi nắp."""
    P.strap(g, S, '#5b3a22', w=.014)
    q = A.khung(S, *S.trunk(-.02, -.050))
    for x, a in ((-.050, -.010), (.000, .012), (.036, .030)):
        g.poly([q(x - .022, .02), q(x - .020 + a, -.062), q(x + .026 + a, -.056), q(x + .024, .02)], '#f4eedc', width=g.width * .8)
    g.poly([q(-.092, 0), q(.082, 0), q(.082, .110), q(-.092, .110)], c)
    g.poly([q(-.096, -.004), q(.086, -.004), q(.076, .058), q(-.086, .058)], shade(c, .12))
    for x in (-.044, .034):
        D.day(g, S, [q(x, .040), q(x, .072)], .012, '#5b3a22')


@asset('HC-CHR-130', 'Thợ máy xúc: quần yếm, tay to, đi nhón rón rén quanh giấy', era='WW2', base='HC-MOT-001',
       basis='công nhân tị nạn Ba Lan 1946: yếm vải bò, áo len chui đầu, mũ len, ủng lao động to')
def janek():
    c = '#b58a4a'
    q = '#3f587a'
    return dict(build=ng(NAM, h=1.08, head=.106, neck=.010, torso=.288, shoulder=.108, hip=.060, arm_w=.041, leg_w=.042, hand=.043, foot=.108, jaw=.94, wide=1.02, eye=1.08, nose=1.2), skin='#eebf98', blush='#dc735a', sleeve=c, sleeve_len=.70, cuff=1.3, trouser=q, shoe='#4a3626', hair_c='#c99a52', gait='HC-MOT-023',
                wear=[*hai_quan(q, b=1.86, w0=1.35, w1=1.5, xan=True), ('trunk', P.torso, dict(c=c, chest=.092, waist=.078, hip=.070)), ('skirt', A.vay, dict(c=q, dai=.03, eo=.070, hong=.070, loe=.064, nep=0)), ('collar', quan_yem, dict(c=q, hong=.072)), ('collar', P.turtleneck, dict(c='#8a6432', h=.040)), ('hair', P.cap_hair, dict(c='#c99a52')), ('face', P.stubble, dict(c='#c99a52', a=.3)), ('hat', K.mu_len, dict(c='#5b4a4c'))])


# ================================================================ WW2-09: con voi trong sân nhà
@asset('HC-CHR-131', 'Ông gác phòng không: mũ sắt trơn, bụng tròn, dắt xe đạp cũ', era='WW2', base='HC-MOT-001',
       basis='ảnh nhân viên gác phòng không Belfast 1941: mũ sắt vành bẹt, áo khoác dạ, túi mặt nạ vải; bỏ chữ trên mũ và mọi phù hiệu; sổ gác buộc dây ở yên xe')
def mcilroy():
    c = '#33405a'
    return dict(build=ng(NAM, h=.98, head=.122, neck=.002, torso=.296, thigh=.212, shin=.210, shoulder=.088, hip=.072, belly=.062, arm_w=.037, leg_w=.039, hand=.028, jaw=1.02, wide=1.08, nose=1.5, brow_w=1.5, age=.5), skin='#eeb694', blush='#d0604c', sleeve=c, cuff=1.15, trouser='#2a3040', shoe='#1f1b1e', hair_c='#a89e92', gait='HC-MOT-024',
                wear=[('back', K.xe_dap, {}), *ao_khoac(c, inner='#e2dcd0', dai=.17, nguc=.086, eo=.090, hong=.084, loe=.092, ve=.16, cuc='#c9c4b4', n=4, lung='#1f1b1e', bung=.088), ('trunk', P.strap, dict(c='#8d8468')), ('hat', P.pouch, dict(c='#8d8468')), ('hair', P.cap_hair, dict(c='#a89e92', line=60)), ('face', P.moustache, dict(c='#a89e92', w=1.2)), ('hair', P.chin_strap, dict(c='#4a3a2c')), ('hat', M.mu_vanh_sat, dict(c='#3f4a44'))])
