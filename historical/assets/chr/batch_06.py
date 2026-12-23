"""Nhân vật mở rộng 132–160: Thế chiến II (WW2-09 đến WW2-12), chuyện hư cấu tương lai gần (WW3-01 đến WW3-05) và vai phụ dùng chung nhiều phim.

Bộ đám đông và nhân vật nhiều độ tuổi là một mã nhiều dáng (xem kit_bo): chọn bằng do=[(-1, 'KHOA', 'set', {'kieu': '3'})].
Phục trang của WW3 là hư cấu, không nước nào, không phù hiệu; mọi giấy tờ chỉ có dòng kẻ, không chữ.
"""
import math

from ...core import parts as P
from ...core.draw import lerp, shade, smooth_path
from ...core.registry import asset
from . import kit_ao as A
from . import kit_do as D
from . import kit_moi as K
from . import kit_mu as M
from . import kit_sau as Q
from .kit_bo import bo
from .kit_nguoi import BA, DA, NAM, NU, ONG, ao_khoac, ao_ngan, be, dam, giao_linh, hai_quan, hai_tay, hai_ung, ng, quan_yem, so_mi
from .kit_voi import DANG, het_voi, voi


def hai_chan(fn, **k):
    return [('far_leg', fn, dict(side='f', **k)), ('near_leg', fn, dict(side='n', **k))]


def tay(side, x, y, **k):
    return ('back', A.dat_tay, dict(side=side, x=x, y=y, **k))


# ================================================================ WW2-09: con voi trong sân nhà
@asset('HC-CHR-132', 'Cô trông thú: ủng cao su cao, áo khoác túi căng bánh mì', era='WW2', base='HC-MOT-001',
       basis='nhân viên sở thú Belfast 1941: áo khoác công việc vải dày, quần ống túm, ủng cao su, khăn buộc tóc kiểu nữ công nhân thời chiến')
def nora():
    c = '#7a7452'
    return dict(build=ng(NU, h=.98, head=.116, neck=.044, shoulder=.064, hip=.054, arm_w=.029, leg_w=.034, hand=.024, jaw=.70, eye=1.08, nose=.95), skin='#f2cba8', blush='#e07a66', lash=True, sleeve=c, cuff=1.2, trouser='#8a6f4c', shoe='#2f4038', hair_c='#a8502c', gait='HC-MOT-017',
                wear=[*hai_ung('#2f4038', cao=.88, w=1.75, mieng='#c9c4a8'), *ao_khoac(c, inner='#c8a15a', dai=.18, nguc=.064, eo=.058, hong=.066, loe=.088, ve=.18, n=3, tui=False, lung='#4a3626', bung=.062), ('skirt', D.tui_banh, dict(c='#8d8660', banh='#c98f4a', u=-.10, v=-.050)), ('skirt', D.tui_banh, dict(c='#8d8660', banh='#d9a25a', u=-.10, v=.046)),
                      ('skirt', Q.o_banh, {}), ('hair_back', P.side_hair, dict(c='#a8502c', length=.52, w=.40)), ('hair', P.cap_hair, dict(c='#a8502c', line=46, fringe=.3)), ('hair', M.khan_chit, dict(c='#3f6f7a', bui=False, x=.10))])


@asset('HC-CHR-133', 'Voi con: đi rất êm, tai tam giác phe phẩy, vòi vươn được', era='WW2', base='HC-MOT-001',
       basis='voi con của sở thú Belfast 1941 (chuyện người đàn bà dắt voi về nhà); các nguồn không thống nhất về loài (WartimeNI ghi voi châu Á, Wikipedia ghi voi châu Phi không dẫn nguồn), vẽ khái quát theo dáng voi châu Á non: lưng cong, trán gồ, tai nhỏ tam giác không trùm vai, không ngà')
def voi_con():
    return dict(build=dict(DANG), skin='#8d8f9c', sleeve='#8d8f9c', trouser='#8d8f9c', shoe='#8d8f9c', hair_c='#5b5d68', gait='HC-MOT-023', wear=[('back', voi, {}), ('over', het_voi, {})])


# ================================================================ WW2-10: tấm ga trải giường trắng
@asset('HC-CHR-134', 'Thợ giặt: thấp đậm vai rộng, hai tay đỏ, tạp dề ướt nhỏ giọt', era='WW2', base='HC-MOT-001',
       basis='thợ giặt làng quê Đức 1945: váy vải thô, áo xắn tay, tạp dề vải dầu, khăn chéo buộc gáy, guốc gỗ')
def marta():
    c = '#5b6a86'
    do = '#dc7a62'
    return dict(build=ng(NU, h=.88, head=.126, neck=.008, torso=.282, shoulder=.092, hip=.074, thigh=.206, shin=.204, belly=.018, arm_w=.040, leg_w=.040, hand=.032, foot=.078, jaw=.92, wide=1.04, eye=.92, nose=1.2, brow_w=1.3, age=.5), skin='#f0c4a0', blush='#d9604a', sleeve=c, sleeve_len=.40, trouser='#cdb294', shoe='#8a6a42', shoe_type='clog', hair_c='#b08a58', gait='HC-MOT-024',
                wear=[*hai_tay(A.tay_nhung, c=do, a=1.12, b=2.0, w=1.05), *hai_tay(_tay_do, c=do), ('skirt', A.vay, dict(c='#6d5a5c', dai=.33, eo=.072, hong=.082, loe=.112, nep=4)), ('trunk', P.torso, dict(c=c, chest=.088, waist=.080, hip=.080)), ('collar', P.lapel, dict(c='#e8e0cc', inner='#e8e0cc', depth=.12)), ('skirt', A.tap_de, dict(c='#cfd4d2', dai=.29, hong=.082, loe=.100, vien='#a9b4b8')), ('skirt', Q.chao_nuoc, {}),
                      ('hair', P.cap_hair, dict(c='#b08a58', line=50, part=0.)), ('hair', M.khan_vuong, dict(c='#c9a24a', nut='gay'))])


def _tay_do(g, S, side='n', c='#dc7a62'):
    """Bàn tay đỏ ửng vì nước lạnh và xà phòng, khớp ngón sưng."""
    x, y = S.pts['ha_' + side]
    r = S.b['hand'] * S.h
    g.ellipse(x + S.f * r * .1, y + r * .30, r * .92, r * .84, c, outline=False, shade_k=0, alpha=.9)
    if g.detail > .3:
        for k in (-.3, .1, .5):
            g.ellipse(x + S.f * r * k, y + r * .40, r * .13, r * .11, shade(c, -.22), outline=False, shade_k=0)


@asset('HC-CHR-135', 'Bé gái đeo túi kẹp phơi trước ngực, hai bím ngắn cong', era='WW2', base='HC-MOT-010',
       basis='trẻ em làng Đức 1945: váy yếm len, áo sơ mi, tất dài, túi vải đựng kẹp gỗ của người phơi quần áo')
def liesl():
    return dict(build=be(8, h=.66), skin='#f6d2b0', blush='#e87a66', lash=True, sleeve='#efe6d2', sleeve_len=.62, trouser='#8a6a5a', shoe='#4a3428', hair_c='#d9a84e', gait='HC-MOT-022',
                wear=[*dam('#7f3f4c', dai=.19, eo=.056, nguc=.058, hong=.064, loe=.104, nep=4), ('trunk', P.open_front, dict(c='#7f3f4c', inner='#efe6d2', w=.024, lo=.46)), ('hair_back', M.bim, dict(c='#d9a84e', dai=.62, w=.30, buoc='#3f6f8a', x=.96)), ('hair', P.cap_hair, dict(c='#d9a84e', line=42, part=0., fringe=.35)), ('over', Q.tui_kep, {})])


def _mu_si_quan(g, S, c='#6a6d62', band='#3a3d38'):
    """Mũ lưỡi trai cứng, chỏm cao, băng trơn: không quốc huy, không đầu lâu, không dây tết."""
    f = S.f
    with g.at(*S.skull(0, .46), rot=S.roll):
        r = S.r
        g.path(smooth_path([(-f * r * 1.16, -r * .42), (-f * r * .60, -r * .82), (f * r * .50, -r * 1.10), (f * r * 1.30, -r * .72), (f * r * 1.02, -r * .30), (-f * r * .96, -r * .26)], True), c)
        g.poly([(-r * .97, -r * .32), (r * .97, -r * .32), (r * .96, r * .02), (-r * .96, r * .02)], band)
        x = f * r * (.30 + .5 * min(1., abs(S.p.get('yaw', 0.))))
        g.path(smooth_path([(x - f * r * .62, 0), (x + f * r * .60, -r * .02), (x + f * r * .84, r * .20), (x + f * r * .2, r * .17), (x - f * r * .5, r * .10)], True), '#1c1b20')


@asset('HC-CHR-136', 'Sĩ quan chỉ huy toán lính: găng tay da, cổ áo cài kín, dáng luôn thẳng', era='WW2', base='HC-MOT-002',
       basis='áo khoác sĩ quan châu Âu 1945 vẽ khái quát: cổ đứng cài kín, đai da, ủng bóng, mũ lưỡi trai cứng; bỏ hết quân hiệu, cầu vai, băng tay; không vũ khí')
def si_quan():
    c = '#6a6d62'
    return dict(build=ng(NAM, h=1.07, head=.102, neck=.044, torso=.280, thigh=.250, shin=.246, shoulder=.076, hunch=-7, arm_w=.027, leg_w=.030, hand=.023, jaw=.70, long=1.12, wide=.88, nose=1.2, eye=.80, brow_w=1.05), skin='#edc8aa', sleeve=c, cuff=1.12, trouser='#4a4c48', shoe='#141318', hair_c='#c9b48a', gait='HC-MOT-024',
                wear=[*hai_quan('#4a4c48', b=1.12, w0=1.9, w1=1.5), *hai_ung('#141318', cao=.94, w=1.42), *ao_khoac(c, dai=.21, nguc=.070, eo=.050, hong=.058, loe=.082, ve=0, n=5, cuc='#a9a68c', lung='#1c1b20', bung=.052), ('collar', P.stand_collar, dict(c='#3a3d38', h=.044)), *hai_tay(A.gang, c='#1c1b20', co=1.66, w=1.12), ('hair', P.cap_hair, dict(c='#c9b48a', line=56)), ('hat', _mu_si_quan, {})])


# ================================================================ WW2-11: chiếc ghế trống ở Liverpool
def _kath(k):
    chung = dict(skin='#f4cdae', blush='#e2806c', lash=True, shoe='#3a2e30')
    if k == 0:      # 22 tuổi: tóc cuộn, tay áo xắn
        c = '#c9574a'
        return dict(chung, build=ng(NU, h=.95, head=.118, neck=.044, shoulder=.056, hip=.054, jaw=.64, eye=1.12), sleeve='#f0e6d2', sleeve_len=.38, trouser='#e0bfa2', hair_c='#a8562e', gait='HC-MOT-017',
                    wear=[*dam('#4a6d86', dai=.27, eo=.042, nguc=.054, hong=.060, loe=.094), ('trunk', P.torso, dict(c='#f0e6d2', chest=.054, waist=.044, hip=.050)), ('skirt', A.tap_de, dict(c=c, dai=.23, yem=True, q0=.26, hong=.060, loe=.080)), ('skirt', _hoa_tap_de, {}), ('hair', M.toc_uon, dict(c='#a8562e', dai=.62, lon=6)), ('hair', M.khan_chit, dict(c='#e8dcc0', bui=False, x=.0))])
    if k == 1:      # 48 tuổi: đậm người, tay chống hông, tóc búi thấp
        return dict(chung, build=ng(NU, h=.92, head=.122, neck=.022, torso=.276, shoulder=.074, hip=.070, belly=.026, arm_w=.034, leg_w=.036, hand=.024, jaw=.80, wide=1.0, eye=.96, age=.4), sleeve='#7f8f6a', sleeve_len=.66, trouser='#d9b698', hair_c='#8a5a3c', gait='HC-MOT-024',
                    wear=[*dam('#7f8f6a', dai=.25, eo=.066, nguc=.072, hong=.076, loe=.092), ('skirt', A.tap_de, dict(c='#c9574a', dai=.23, hong=.076, loe=.088)), ('skirt', _hoa_tap_de, {}), ('hair_back', P.bun, dict(c='#8a5a3c', x=-.88, y=-.08, r=.40)), ('hair', P.cap_hair, dict(c='#8a5a3c', line=50, part=.4))])
    return dict(chung, build=ng(BA, h=.84, hunch=26, shoulder=.058, belly=.014), sleeve='#8a7f9a', trouser='#cdb294', shoe='#7a5a5c', hair_c='#e2ded6', gait='HC-MOT-017',      # 78 tuổi: lưng còng, vẫn bước nhanh
                wear=[*dam('#8a7f9a', dai=.27, eo=.058, nguc=.060, hong=.064, loe=.080), ('skirt', A.tap_de, dict(c='#c9574a', dai=.24, hong=.064, loe=.078)), ('skirt', _hoa_tap_de, {}), ('hair', M.toc_uon, dict(c='#e2ded6', dai=.30, lon=5)), ('face', M.kinh, dict(c='#6d5a5c', r=.25))])


def _hoa_tap_de(g, S, c='#f6e6c4', nhuy='#e2a83c'):
    """Hoa in trên tạp dề: chung cho cả ba độ tuổi để khán giả nhận ra cùng một người."""
    b = S.b['belly']
    for u, v in ((.64, .016), (.40, .040 + b * .7), (.44, .002 + b * .4), (.18, .034 + b)):
        x, y = S.trunk(u, v)
        _bong(g, x, y, S.h * .0095, c, nhuy)
    ta = A.Ta(S, [(.10, .05, .05)], .23, .066, .086, .086)
    for d, q in ((.42, .46), (.48, .84), (.76, .62), (.84, .94)):
        _bong(g, *ta.tai(ta.L * d, q), S.h * .0095, c, nhuy)


def _bong(g, x, y, r, c, nhuy):
    for i in range(5):
        a = i * 1.2566
        g.ellipse(x + math.cos(a) * r, y + math.sin(a) * r, r * .74, r * .74, c, outline=False, shade_k=0)
    g.ellipse(x, y, r * .6, r * .6, nhuy, outline=False, shade_k=0)


@asset('HC-CHR-137', 'Người mẹ Liverpool ba độ tuổi, cùng một tạp dề hoa (dáng 0: 22, dáng 1: 48, dáng 2: 78)', era='WW2', base='HC-MOT-001',
       basis='phụ nữ lao động Liverpool 1942, 1968 và 1998: tóc cuộn kẹp, váy liền, tạp dề vải hoa; tạp dề đỏ giữ nguyên để nối ba thời điểm')
def kath(kieu=0):
    return bo('HC-CHR-137', _kath, 3, kieu)


@asset('HC-CHR-138', 'Thủy thủ người Hoa: áo len xanh cổ cao, đứng dang chân như trên boong, túi vải', era='WW2', base='HC-MOT-001',
       basis='thủy thủ người Hoa của đội tàu buôn ở Liverpool 1942–1946: áo len xanh đậm cổ lọ, quần dạ, mũ len, túi vải thủy thủ; vẽ người thật thà, không biếm họa')
def a_sanh():
    c = '#33517a'
    return dict(build=ng(NAM, h=.99, head=.112, neck=.046, shoulder=.064, arm_w=.026, leg_w=.029, hand=.025, jaw=.70, long=1.05, wide=.92, nose=.92, eye=.96), skin='#e8b98c', blush='#d98a68', sleeve=c, cuff=1.25, trouser='#2a2c38', shoe='#1f1b1e', hair_c='#18151a', gait='HC-MOT-023',
                wear=[('back', Q.dang_chan, {}), ('back', D.bao_lung, dict(c='#d8cdb0', w=.110, h=.28, top=1.02, day_c='#8a7a58', phong=.8)), *hai_quan('#2a2c38', b=1.92, w0=1.35, w1=1.75), ('trunk', P.torso, dict(c=c, chest=.062, waist=.054, hip=.054)), ('skirt', A.vay, dict(c=c, dai=.045, eo=.054, hong=.055, loe=.056, nep=0, vien=shade_hex(c))), ('collar', Q.ao_len_thung, {}), ('trunk', D.quai_vai, dict(c='#8a7a58')), ('collar', P.turtleneck, dict(c=c, h=.050)), ('hair', P.cap_hair, dict(c='#18151a')), ('hat', K.mu_len, dict(c='#22304a', cao=1.16, gap=.20))])


def shade_hex(c, k=-.25):
    r = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(int(max(0, min(255, v * (1 + k) if k < 0 else v + (255 - v) * k))) for v in r)


def _lily(k):
    da = '#f0c9a2'
    chung = dict(skin=da, blush='#de8a72', lash=True, hair_c='#1b171c')
    hech = ('back', Q.hech_cam, dict(k=11))
    if k == 1:      # 9 tuổi: tóc bob mái bằng, váy ngắn
        return dict(chung, build=be(9, h=.70, hunch=-7), sleeve='#c9a24a', sleeve_len=.60, trouser=DA(da), shoe='#7a3a34', gait='HC-MOT-022',
                    wear=[hech, *dam('#c9a24a', dai=.18, eo=.054, nguc=.056, hong=.060, loe=.096), ('collar', P.lapel, dict(c='#f6efe0', inner='#f6efe0', depth=.14)), *hai_chan(P.leg_wrap, c='#efe9da', a=1.45, w=1.3, w2=1.3, plain=True), ('hair_back', P.side_hair, dict(c='#1b171c', length=.86, w=.40)), ('hair', P.cap_hair, dict(c='#1b171c', line=36, fringe=.95))])
    if k == 0:      # 30 tuổi: cao nhất, tóc thẳng dài, áo mưa thắt đai
        c = '#a8513f'
        return dict(chung, build=ng(NU, h=.96, head=.114, neck=.052, hunch=-8, jaw=.66), sleeve=c, cuff=1.1, trouser='#2b2832', shoe='#2a2226', gait='HC-MOT-024',
                    wear=[hech, *ao_khoac(c, inner='#e8dcc0', dai=.27, nguc=.056, eo=.046, hong=.056, loe=.092, ve=.30, n=3, lung='#6d2f26', bung=.050), ('hair_back', M.toc_xoa, dict(c='#1b171c', dai=1.75, w=.62)), ('hair', P.cap_hair, dict(c='#1b171c', line=46, part=0.))])
    if k == 2:      # 55 tuổi: tóc ngắn ngang cằm có sợi bạc, áo len dài, kính đẩy lên trán
        c = '#3f6a68'
        return dict(chung, build=ng(NU, h=.93, head=.120, neck=.036, shoulder=.064, hip=.060, belly=.014, hunch=-5, arm_w=.030, leg_w=.034, jaw=.74, age=.5), sleeve=c, trouser='#3a3640', shoe='#4a3a34', hair_c='#4a464e', gait='HC-MOT-017',
                    wear=[hech, *ao_khoac(c, inner='#d9c9a8', dai=.20, nguc=.066, eo=.062, hong=.066, loe=.076, ve=.46, n=2), ('hair_back', P.side_hair, dict(c='#4a464e', length=.72, w=.40)), ('hair', P.cap_hair, dict(c='#4a464e', line=48, part=.4)), ('hair', _soi_bac, {}), ('face', M.kinh, dict(c='#7a3a34', r=.26))])
    c = '#7a6a8a'   # 79 tuổi: tóc bạc thẳng buộc gọn, gậy mỏng, cằm vẫn hếch
    return dict(chung, build=ng(BA, h=.85, hunch=9, neck=.040), skin='#ecc6a2', sleeve=c, trouser='#4a4650', shoe='#3a3034', hair_c='#dedbd6', gait='HC-MOT-018',
                wear=[('back', Q.hech_cam, dict(k=17)), tay('n', .165, -.150), *ao_khoac(c, inner='#e8e0d0', dai=.17, nguc=.058, eo=.058, hong=.062, loe=.074, ve=0, n=4), ('hair_back', P.ponytail, dict(c='#dedbd6', x=.96, y=-.10, length=1.0, w=.34, out=.05, tie='#a8513f')), ('hair', P.cap_hair, dict(c='#dedbd6', line=52, part=0.)), ('hat', D.gay, dict(c='#6d4a32', tren=.03, w=.014))])


def _soi_bac(g, S):
    k = A.sau(S)
    for x in (.10, .30):
        g.curve([S.skull(-k * x, 1.0), S.skull(-k * (x + .42), .72), S.skull(-k * (x + .56), .34)], S.r * .05, '#c9c4c0', a=.9)


@asset('HC-CHR-139', 'Con gái cằm hếch, bốn độ tuổi (dáng 0: 30, dáng 1: 9, dáng 2: 55, dáng 3: 79)', era='WW2', base='HC-MOT-001',
       basis='người Liverpool gốc Hoa sinh cuối thập niên 1930: phục trang thường ngày 1946, 1967, 1992 và 2016; dấu nhận ra chung là cằm hếch và tóc thẳng')
def lily(kieu=0):
    return bo('HC-CHR-139', _lily, 4, kieu)


# ================================================================ WW2-12: người đọc báo trong rừng cao su
@asset('HC-CHR-140', 'Người đọc báo: cao lêu nghêu, áo sơ mi trắng duy nhất, một tay múa một tay cầm báo', era='WW2', base='HC-MOT-016',
       basis='phu lấy mủ cao su Amazon 1943 (soldados da borracha) từ vùng đông bắc Brazil: sơ mi trắng cài kín, quần vải buộc dây, dép; tờ báo chỉ có cột xám')
def raimundo():
    c = '#f4efe2'
    return dict(build=ng(NAM, h=1.13, head=.096, neck=.066, torso=.256, thigh=.258, shin=.256, upper=.168, fore=.164, shoulder=.058, arm_w=.023, leg_w=.026, hand=.028, foot=.088, jaw=.62, long=1.12, wide=.88, eye=1.08, nose=1.1), skin='#9a6238', blush='#a8503a', sleeve=c, cuff=1.25, trouser='#6d6048', shoe='#4a3426', hair_c='#1f1816', gait='HC-MOT-024',
                wear=[tay('f', .170, -.020), tay('n', .140, -.165, form='open'), *hai_quan('#6d6048', b=1.70, w0=1.5, w1=1.5, xan=True), *ao_ngan(c, None, dai=.07, nguc=.054, eo=.050, hong=.052, loe=.058, nep=1), ('trunk', P.buttons, dict(c='#a99f88', n=5, v=.016, r=.005)), ('collar', P.lapel, dict(c=c, inner=c, depth=.09)), ('skirt', P.belt, dict(c='#8a6a3c', u=.0, w=.014, half=.052, knot=True)), ('hair', P.cap_hair, dict(c='#1f1816', line=52)), ('face', M.ria, dict(c='#1f1816', w=.62, day=.05)), ('far_arm', Q.to_bao, dict(side='f'))])


@asset('HC-CHR-141', 'Người lấy mủ già: lưng cong, mũ lá, ống điếu úp ngược không thuốc, xô mủ', era='WW2', base='HC-MOT-001',
       basis='người lấy mủ cao su Amazon thập niên 1940: mũ đan bằng lá cọ, áo vá, quần xắn, xô thiếc hứng mủ; ống điếu rỗng theo kịch bản')
def tiao():
    c = '#8a7a52'
    da = '#8a5632'
    return dict(build=ng(ONG, h=.97, head=.112, neck=.054, hunch=33, shoulder=.060, arm_w=.025, leg_w=.028, hand=.027, jaw=.64, age=1., eye=.88), skin=da, sleeve=c, sleeve_len=.54, trouser=DA(da), shoe_type='bare', hair_c='#cfcabd', gait='HC-MOT-019',
                wear=[*hai_quan('#5f6a5c', b=1.48, w0=1.4, w1=1.6, xan=True), *ao_ngan(c, None, dai=.09, nguc=.054, eo=.050, hong=.052, loe=.060), ('trunk', P.patch, dict(c='#a8553f', u=.60, v=-.032, s=.030)), ('skirt', P.belt, dict(c='#3a2a20', u=.04, w=.018, half=.056, knot=True)), ('hair', P.cap_hair, dict(c='#cfcabd', line=56)), ('face', P.stubble, dict(c='#cfcabd', a=.55)), ('face', M.tau_ngan, dict(khoi=False, uop=True)), ('hat', M.mu_la, dict(c='#b39a58')), ('near_arm', D.xo, dict(side='n', c='#9aa0a4', w=.085, h=.085, chat='#f4f1e6', dai='#6d7278'))])


@asset('HC-CHR-142', 'Chủ kho cao su: kính gọng vàng, quạt lá, sổ nợ to như cánh cửa', era='WW2', base='HC-MOT-001',
       basis='chủ kho hàng (barracão) vùng Amazon thập niên 1940: bộ vải lanh sáng, nơ con bướm, nhẫn, quạt lá cọ; sổ nợ phóng to là ẩn dụ của kịch bản')
def gaspar():
    c = '#e6d9ba'
    return dict(build=ng(NAM, h=.96, head=.124, neck=.004, torso=.298, thigh=.208, shin=.206, shoulder=.086, hip=.068, belly=.066, arm_w=.038, leg_w=.040, hand=.027, foot=.074, jaw=1.0, wide=1.06, eye=.86, nose=1.1, brow_w=.9), skin='#e0ab80', blush='#cf6f52', sleeve=c, cuff=1.1, trouser='#e6d9ba', shoe='#7a4a2c', hair_c='#2a2022', gait='HC-MOT-024',
                wear=[tay('f', .195, .040), *hai_quan(c, b=1.92, w0=1.5, w1=1.5), *ao_khoac(c, inner='#fbf6e8', dai=.13, nguc=.084, eo=.088, hong=.084, loe=.090, ve=.40, n=2, cuc='#8a6a3c'), ('collar', _no_buom, {}), ('hair', P.cap_hair, dict(c='#2a2022', line=60, part=.5)), ('face', M.ria, dict(c='#2a2022', w=.7, day=.06)), ('face', M.kinh, dict(c='#d9a832', r=.29, lat=2)), ('far_arm', D.quat_la, dict(side='f', c='#c9a85a')), ('hat', D.so_lon, dict(c='#6d2f2a', w=.23, h=.32)), ('near_arm', _nhan, {})])


def _no_buom(g, S, c='#a8382f'):
    x, y = S.trunk(.94, .024)
    r = S.h * .024
    for s in (-1, 1):
        g.poly([(x, y), (x + s * r * 1.25, y - r * .72), (x + s * r * 1.25, y + r * .72)], c)
    g.ellipse(x, y, r * .34, r * .40, shade(c, -.2))


def _nhan(g, S):
    x, y = S.pts['ha_n']
    g.ellipse(x + S.f * S.h * .006, y + S.h * .010, S.h * .008, S.h * .007, '#e2b53c', width=g.width * .7)


# ================================================================ WW3-01: ga tàu điện
@asset('HC-CHR-143', 'An đi trong hầm: mũ có đèn trán, áo mưa ngắn, cuộn dây điện thoại quàng người (vai đã có áo phản quang và túi đồ nghề ở HC-CHR-031)', era='WW3', base='HC-MOT-007',
       basis='nhu cầu gốc "An áo phản quang, túi đồ nghề lớn" đã có ở HC-CHR-031; mã này là bộ đi hầm của cùng nhân vật trong WW3-01: đồ bảo hộ dân sự, không phù hiệu')
def an_ham():
    c = '#3f7f8a'
    return dict(build=ng(NU, h=.88, head=.124, neck=.036, shoulder=.054, arm_w=.027, leg_w=.032, hand=.022, jaw=.68, eye=1.12, nose=.8), skin='#efc49a', blush='#df846a', lash=True, sleeve=c, cuff=1.45, trouser='#33363f', shoe='#5b4a2e', hair_c='#221c20', gait='HC-MOT-023',
                wear=[*hai_ung('#5b4a2e', cao=.60, w=1.7), *ao_khoac(c, dai=.13, nguc=.064, eo=.062, hong=.066, loe=.090, ve=0, n=3, cuc='#e8dfc8', nep=1), ('collar', P.hood_down, dict(c='#33686f')), ('collar', P.strap, dict(c='#26282f', w=.020)), ('trunk', _day_thoai, {}), ('hair_back', P.ponytail, dict(c='#221c20', x=.92, y=-.20, length=.62, w=.36, tie='#d8a03c')), ('hair', P.cap_hair, dict(c='#221c20', line=46, fringe=.5)), ('hat', Q.mu_ham, {})])


def _day_thoai(g, S, c='#26282f'):
    """Cuộn cáp thoại quàng chéo, một đầu thõng có phích cắm."""
    P.rope_coil(g, S, c='#d8783c', r=.092)
    k = A.quay(S)
    a = S.trunk(.02, -.064 * k)
    sw = .006 * math.sin(g.t * 2)
    e = a[0] - S.f * S.h * (.020 + sw), a[1] + S.h * .12
    g.curve([a, (a[0] - S.f * S.h * .030, a[1] + S.h * .06), e], S.h * .012, '#d8783c')
    g.rect(e[0] - S.h * .012, e[1] - S.h * .004, S.h * .024, S.h * .034, c, r=S.h * .005)


# ================================================================ WW3-02: bản đồ
@asset('HC-CHR-144', 'Người vẽ bản đồ: kính tròn, bút chì cài búi tóc, ống bản đồ sau lưng', era='WW3', base='HC-MOT-016',
       basis='nhân vật hư cấu: áo len dài, sơ mi, ống tre đựng bản đồ, vai khom về phía bàn; không cơ quan, không phù hiệu thật')
def diep():
    c = '#6d5a7a'
    return dict(build=ng(NU, h=.93, head=.120, neck=.052, shoulder=.052, hunch=17, arm_w=.024, leg_w=.029, jaw=.62, eye=1.12), skin='#f0c8a0', blush='#dc8a70', lash=True, sleeve=c, cuff=1.3, trouser='#4a4a54', shoe='#4a3428', hair_c='#2a2024', gait='HC-MOT-018',
                wear=[('back', Q.ong_ban_do, {}), *ao_khoac(c, inner='#efe6d2', dai=.22, nguc=.056, eo=.052, hong=.058, loe=.074, ve=.36, n=3, cuc='#d9c08a'), ('collar', P.strap, dict(c='#4a3a2c')), ('hair_back', P.bun, dict(c='#2a2024', x=-.70, y=.78, r=.50)), ('hair', P.cap_hair, dict(c='#2a2024', line=48, part=.3, fringe=.3)), ('hat', _but_bui, {}), ('face', M.kinh, dict(c='#3b2f2a', r=.33, lat=0)), *hai_tay(P.arm_ring, c='#efe6d2', a=1.62, b=1.92, w=1.35)])


def _but_bui(g, S):
    """Bút chì xuyên qua búi tóc."""
    k = A.sau(S)
    a, b = S.skull(k * 1.42, .52), S.skull(k * .10, 1.34)
    D.day(g, S, [a, b], .015, '#e2a83c')
    ux, uy = b[0] - a[0], b[1] - a[1]
    d = math.hypot(ux, uy) or 1.
    D.day(g, S, [b, (b[0] + ux / d * S.h * .012, b[1] + uy / d * S.h * .012)], .010, '#2a2426')
    D.day(g, S, [a, (a[0] - ux / d * S.h * .010, a[1] - uy / d * S.h * .010)], .016, '#c8553f')


def _may_trong(k):
    dat = ('#7a6a4a', '#5f6448', '#8a6a4c', '#6d5a4a', '#746f56')
    if k == 0:      # người đưa thư cao, túi thư xẹp
        c = dat[1]
        return dict(build=ng(NAM, h=1.08, head=.102, neck=.056, shoulder=.064, arm_w=.026, leg_w=.029, jaw=.68, long=1.08), skin='#d9a273', blush='#c9704e', sleeve=c, sleeve_len=.74, trouser='#4f4a3c', shoe='#8a744a', hair_c='#1f1a1c', gait='HC-MOT-023',
                    wear=[*hai_quan('#4f4a3c', b=1.70, w0=1.35, w1=1.35), *ao_ngan(c, None, dai=.09, nguc=.060, eo=.052, hong=.054, loe=.062, co='dung'), ('collar', P.strap, dict(c='#3a3022')), ('skirt', P.satchel, dict(c='#8a744a', strap_c='#3a3022', w=.150, h=.070, u=-.10, v=-.044, papers=0)), ('hair', P.cap_hair, dict(c='#1f1a1c')), ('hat', M.non, dict(c='#8f8354', w=1.35, h=.60))])
    if k == 1:      # trưởng làng nhỏ, lưng thẳng, chùm nút dây ở cổ tay
        c = dat[0]
        return dict(build=ng(BA, h=.84, hunch=-3, neck=.040), skin='#d29a6a', sleeve=c, trouser='#3f3a30', shoe='#6d5a3c', hair_c='#cfcabd', gait='HC-MOT-023',
                    wear=[tay('n', .120, -.105), *hai_quan('#3f3a30', b=1.86, w0=1.7, w1=2.0), *ao_ngan(c, None, dai=.15, nguc=.058, eo=.055, hong=.058, loe=.070), ('trunk', P.buttons, dict(c='#c9b88a', n=4)), ('hair_back', P.bun, dict(c='#cfcabd', x=-.86, y=.0, r=.40)), ('hair', P.cap_hair, dict(c='#cfcabd', line=54, part=0.)), ('near_arm', Q.nut_day, {})])
    if k == 2:      # bé gái bảy tuổi, tóc tơ
        c = dat[2]
        return dict(build=be(7, h=.61), skin='#e0ab7c', blush='#d9785a', lash=True, sleeve=c, sleeve_len=.80, trouser='#5b5040', shoe_type='bare', hair_c='#5b4632', gait='HC-MOT-023',
                    wear=[*hai_quan('#5b5040', b=1.50, w0=1.5, w1=1.7), ('trunk', A.ao_suong, dict(c=c, dai=.15, vai=.054, nguc=.060, eo=.060, hong=.064, loe=.084)), ('hair_back', M.toc_xoa, dict(c='#5b4632', dai=1.15, w=.60)), ('hair', P.shaggy, dict(c='#5b4632', n=11, spike=.12, back=200))])
    if k == 3:      # ông lão đội thúng úp bếp
        c = dat[3]
        return dict(build=ng(ONG, h=.94, hunch=22), skin='#c98f60', sleeve=c, sleeve_len=.66, trouser='#46402f', shoe='#7a6440', hair_c='#b9b2a4', gait='HC-MOT-023',
                    wear=[*hai_quan('#46402f', b=1.60, w0=1.5, w1=1.5), *ao_ngan(c, None, dai=.13, nguc=.056, eo=.052, hong=.054, loe=.064, lung='#8a7a58'), ('back', D.gui, dict(w=.18, h=.20, chat='#5f6a3c', cao=.07)), ('hair', P.cap_hair, dict(c='#b9b2a4', line=56)), ('face', P.wisp_beard, dict(c='#cfcabd', length=.62, w=.3)), ('hair', P.headband, dict(c='#5f6448', y=40, w=.20))])
    c = dat[4]      # đàn bà bế con, khăn trùm lá cây
    return dict(build=ng(NU, h=.92, shoulder=.056), skin='#dba577', blush='#cf7a5a', lash=True, sleeve=c, trouser='#4a4436', shoe='#6d5a3c', hair_c='#231d1f', gait='HC-MOT-023',
                wear=[('skirt', A.vay, dict(c='#5b5240', dai=.36, eo=.050, hong=.058, loe=.080, nep=3)), *ao_ngan(c, None, dai=.08, nguc=.056, eo=.050, hong=.056, loe=.062), ('hair', M.khan_trum, dict(c='#5f6a44', tran=42)), ('hat', P.bundle, dict(c='#8a744a', stripe=None, skin='#dba577'))])


@asset('HC-CHR-145', 'Dân làng Mây Trong, 5 dáng áo màu đất, đi nhón chân', era='WW3', base='HC-MOT-010',
       basis='làng hư cấu giấu mình dưới tán lá: áo vải nhuộm bùn, lá; người đưa thư, trưởng làng, bé gái, ông lão gùi lá, người mẹ; không theo dân tộc thật nào')
def may_trong(kieu=0):
    return bo('HC-CHR-145', _may_trong, 5, kieu)


# ================================================================ WW3-03: phòng trực đêm
@asset('HC-CHR-146', 'Bà lao công ca đêm: thấp đậm, khăn vuông, cây lau cao hơn người', era='WW3', base='HC-MOT-004',
       basis='nhân vật hư cấu đương đại: áo bảo hộ xanh nhạt, quần rộng, dép nhựa, khăn vuông buộc cằm, cây lau cán gỗ')
def ba_bay():
    c = '#5f8f9a'
    return dict(build=ng(BA, h=.80, head=.138, neck=.0, torso=.288, thigh=.196, shin=.192, shoulder=.078, hip=.072, belly=.040, hunch=5, arm_w=.036, leg_w=.040, hand=.028, jaw=.88, wide=1.08, eye=.96, age=.7), skin='#e2ae80', blush='#cf6f52', sleeve=c, sleeve_len=.62, trouser='#3f3a48', shoe='#c8653f', shoe_type='clog', hair_c='#8a8078', gait='HC-MOT-024',
                wear=[tay('n', .180, -.030), *hai_quan('#3f3a48', b=1.84, w0=1.7, w1=1.9), *ao_ngan(c, None, dai=.16, nguc=.080, eo=.082, hong=.082, loe=.096, nep=1), ('trunk', P.buttons, dict(c='#e8e0cc', n=4)), ('skirt', P.pockets, dict(c='#4f7a84', at=((-.10, .056), (-.10, -.040)), w=.044, h=.040)), ('skirt', D.chum_khoa, dict(v=.050, n=3, big=1.0)), ('hair', P.cap_hair, dict(c='#8a8078', line=54, part=0.)), ('hair', M.khan_vuong, dict(c='#c8553f', dom='#f0dcb0')), ('hat', D.gay, dict(side='n', c='#c9a868', tren=.47, w=.015, dau=_gie_lau))])


def _gie_lau(g, S, p, u):
    """Đầu giẻ lau dựng ngược: chùm sợi rủ xuống quanh thanh kẹp."""
    H = S.h
    sw = .006 * math.sin(g.t * 2)
    x, y = p
    g.path(smooth_path([(x - .050 * H, y - .006 * H), (x, y - .026 * H), (x + .050 * H, y - .006 * H), (x + (.066 + sw) * H, y + .080 * H), (x + (.036 + sw) * H, y + .070 * H), (x + sw * H, y + .092 * H), (x - (.036 - sw) * H, y + .070 * H), (x - (.066 - sw) * H, y + .080 * H)], True), '#e6e0cc')
    for k in (-.034, -.012, .012, .034):
        g.curve([(x + k * H * .8, y), (x + (k * 1.3 + sw) * H, y + .066 * H)], g.width * .9, '#a39a80')
    g.line([(x - .046 * H, y - .004 * H), (x + .046 * H, y - .004 * H)], H * .014, '#c8553f')


def _uy_ban(k):
    if k == 0:      # chủ tọa: tóc bạc búi, đồng hồ mặt trong cổ tay
        c = '#4a4458'
        return dict(build=ng(BA, h=.94, head=.116, hunch=-2, neck=.050, shoulder=.058, eye=.90, age=.8), skin='#efc8a6', blush='#d98c76', lash=True, sleeve=c, trouser='#33303a', shoe='#26222a', hair_c='#dcd8d0', gait='HC-MOT-024',
                    wear=[*ao_khoac(c, inner='#e8e4dc', dai=.12, nguc=.058, eo=.052, hong=.058, loe=.066, ve=.30, n=2, tui=False), ('skirt', A.vay, dict(c=c, dai=.30, eo=.052, hong=.060, loe=.070, nep=1)), ('hair_back', P.bun, dict(c='#dcd8d0', x=-.62, y=.86, r=.44)), ('hair', P.cap_hair, dict(c='#dcd8d0', line=54, part=.3)), ('near_arm', Q.dong_ho, {}), ('hat', _nghien_ho_so, {})])
    if k == 1:      # ủy viên sốt ruột: cặp da, bút bấm
        c = '#5b5148'
        return dict(build=ng(NAM, h=1.02, head=.106, neck=.040, shoulder=.070, hunch=9, jaw=.68, long=1.12, nose=1.3, brow_w=1.4, age=.3), skin='#e6b48c', sleeve=c, trouser='#3f3a38', shoe='#26201e', hair_c='#33292a', gait='HC-MOT-017',
                    wear=[*ao_khoac(c, inner='#f0ece2', dai=.13, nguc=.062, eo=.056, hong=.058, loe=.066, ve=.42, n=2), ('collar', P.tie, dict(c='#8a6a2c')), ('hair', P.comb_over, dict(c='#33292a')), ('hair', P.bald_fringe, dict(c='#33292a')), ('face', M.ria, dict(c='#33292a', w=.7, day=.07)), ('near_arm', D.cap, dict(side='n', c='#7a4428', w=.17, h=.115)), ('far_arm', _but_bam, dict(side='f'))])
    c = '#7a8a72'    # ủy viên thứ ba: to tròn, kính đeo dây, hay gật
    return dict(build=ng(NAM, h=.96, head=.128, neck=.0, torso=.296, belly=.060, shoulder=.090, hip=.070, arm_w=.038, leg_w=.040, jaw=1.04, wide=1.10, age=.6), skin='#d9a57c', blush='#cf6a52', sleeve=c, trouser='#4a4c44', shoe='#2f2826', hair_c='#b9b2a4', gait='HC-MOT-025',
                wear=[*ao_khoac(c, inner='#efe6d2', dai=.12, nguc=.086, eo=.088, hong=.084, loe=.088, ve=.36, n=2), ('collar', P.turtleneck, dict(c='#c9a45a', h=.030)), ('hair', P.bald_fringe, dict(c='#b9b2a4')), ('face', M.kinh, dict(c='#3b3230', r=.27, day=True)), ('face', P.beard, dict(c='#b9b2a4', length=.30, w=.95)), ('face', P.moustache, dict(c='#b9b2a4'))])


def _nghien_ho_so(g, S):
    """Tập hồ sơ kẹp dưới tay xa, mép giấy so le."""
    q = A.khung(S, *S.trunk(.36, .010))
    for i, c in enumerate(('#f4eedc', '#e6dcc2', '#8a5a3c')):
        g.poly([q(-.066 + i * .006, -.050 + i * .010), q(.078 + i * .004, -.066 + i * .010), q(.086, .050 + i * .006), q(-.058, .064 + i * .006)], c, width=g.width * .8)


def _but_bam(g, S, side='f'):
    q = A.khung(S, *S.pts['ha_' + side])
    n = .006 if math.sin(g.t * 9) > .4 else 0.
    D.day(g, S, [q(.006, .030), q(.022, -.040)], .011, '#3f5f8a')
    D.day(g, S, [q(.022, -.040), q(.025, -.052 + n)], .006, '#d9d3c2')


@asset('HC-CHR-147', 'Bộ ủy ban điều trần ba người (chủ tọa búi tóc bạc, ủy viên cặp da, ủy viên béo tròn); bàn dài là đạo cụ riêng', era='WW3', base='HC-MOT-005',
       basis='ủy ban hư cấu đương đại: vét, áo len, hồ sơ; không cờ, không quốc huy; dáng nền là ngồi ghế tay đặt bàn')
def uy_ban(kieu=0):
    return bo('HC-CHR-147', _uy_ban, 3, kieu)


def _ca_truc(k):
    vai = '#54606a'     # quân phục hư cấu trơn: áo ngắn cổ bẻ, thắt lưng vải
    q = '#3d4650'
    if k == 0:      # đại úy: thẳng như thước, chùm chìa khóa bên hông
        return dict(build=ng(NAM, h=1.05, head=.104, neck=.040, torso=.284, shoulder=.084, hunch=-8, arm_w=.032, jaw=.88, long=1.08, brow_w=1.6, eye=.84, age=.3), skin='#d9a578', sleeve=vai, cuff=1.1, trouser=q, shoe='#1f1c20', hair_c='#4a4446', gait='HC-MOT-024',
                    wear=[*hai_quan(q, b=1.92, w0=1.3, w1=1.35), *ao_ngan(vai, None, dai=.07, nguc=.074, eo=.056, hong=.056, loe=.060, nep=0), ('trunk', P.buttons, dict(c='#2f363e', n=5, v=.014)), ('collar', P.stand_collar, dict(c='#414b54', h=.040)), ('skirt', P.belt, dict(c='#22252b', u=.10, w=.028, half=.060, buckle='#8a8f94')), ('skirt', D.chum_khoa, dict(v=.036, n=6, big=1.5)), ('hair', P.cap_hair, dict(c='#4a4446', line=58)), ('hat', _mu_ca, {})])
    if k == 1:      # anh nuôi bếp đêm: cao lòng khòng, khay cháo nghiêng
        return dict(build=ng(NAM, h=1.10, head=.098, neck=.070, torso=.254, thigh=.254, shin=.252, shoulder=.054, hunch=11, arm_w=.023, leg_w=.026, hand=.027, foot=.094, jaw=.60, long=1.12, wide=.88, eye=1.14), skin='#e8b98e', blush='#dc7f62', sleeve='#8f9aa0', sleeve_len=.56, trouser=q, shoe='#2a2628', hair_c='#2a2024', gait='HC-MOT-023',
                    wear=[tay('n', .125, -.105), tay('f', .190, -.085), *hai_quan(q, b=1.80, w0=1.3, w1=1.3), *ao_ngan('#8f9aa0', None, dai=.05, nguc=.052, eo=.048, hong=.050, loe=.054, nep=0), ('skirt', A.tap_de, dict(c='#efe9da', dai=.24, hong=.054, loe=.068)), ('hair', P.shaggy, dict(c='#2a2024', n=6, spike=.18)), ('hat', Q.khay_chao, {})])
    if k == 2:      # người nghe bản tin: tai nghe đeo cổ, áo len khoác vai
        return dict(build=ng(NU, h=.94, head=.118, neck=.048, shoulder=.056, eye=1.02), skin='#f0cba8', blush='#d98c78', lash=True, sleeve=vai, trouser=q, shoe='#26222a', hair_c='#33262a', gait='HC-MOT-018',
                    wear=[*hai_quan(q, b=1.90, w0=1.4, w1=1.7), *ao_ngan(vai, None, dai=.08, nguc=.054, eo=.046, hong=.056, loe=.062, nep=0, lung='#22252b', bung=.050), ('collar', P.headphones_neck, dict(k=1.6)), ('hair_back', P.bun, dict(c='#33262a', x=-.80, y=.62, r=.46)), ('hair', P.cap_hair, dict(c='#33262a', line=48, part=.4)), ('hat', _tap_phieu, {})])
    return dict(build=ng(NAM, h=.98, head=.118, neck=.050, shoulder=.058, arm_w=.025, leg_w=.029, hunch=-3, jaw=.66, eye=1.16, nose=.85), skin='#efc49c', blush='#e07a62', sleeve=vai, cuff=1.45, sleeve_len=1., trouser=q, shoe='#1f1c20', hair_c='#3a2c26', gait='HC-MOT-017',      # nhân viên trực bàn rất trẻ, cổ cài kín, áo rộng
                wear=[*hai_quan(q, b=1.92, w0=1.45, w1=1.6), *ao_ngan(vai, None, dai=.10, nguc=.068, eo=.066, hong=.066, loe=.074, nep=1, co='dung', lung='#22252b', bung=.066), ('trunk', P.buttons, dict(c='#2f363e', n=6, v=.014)), ('hair', M.trom_toc, dict(c='#3a2c26', tua=5)), ('hat', _tap_phieu, {})])


def _mu_ca(g, S, c='#54606a'):
    """Mũ vải mềm gập bên, trơn, của ca trực hư cấu."""
    f = S.f
    with g.at(*S.skull(0, .50), rot=S.roll - 6 * f):
        r = S.r
        g.path(smooth_path([(-r * .94, r * .04), (-f * r * 1.02, -r * .48), (-f * r * .2, -r * .74), (f * r * .96, -r * .62), (r * .94, r * .04)], True), c)
        g.poly([(-r * .98, r * .06), (-r * .98, -r * .20), (f * r * .3, -r * .34), (r * .98, -r * .18), (r * .98, r * .06)], shade(c, .12))


def _tap_phieu(g, S):
    """Tập phiếu trực kẹp nách."""
    q = A.khung(S, *S.trunk(.34, .002))
    g.poly([q(-.066, -.048), q(.070, -.060), q(.076, .046), q(-.060, .058)], '#7a5a3c')
    g.poly([q(-.054, -.040), q(.060, -.050), q(.065, .038), q(-.049, .048)], '#f2ecdc', width=g.width * .7)
    for y in (-.022, -.004, .014):
        g.line([q(-.036, y), q(.044, y - .007)], g.width * .8, '#a39c8c')


@asset('HC-CHR-148', 'Ca trực đêm, 4 dáng: trưởng ca, anh nuôi khay cháo, người nghe bản tin, nhân viên trực bàn; quân phục hư cấu trơn', era='WW3', base='HC-MOT-010',
       basis='đồng phục hư cấu xám xanh, không quân hiệu, không cấp bậc, không vũ khí; phân biệt bằng dáng người và đồ mang')
def ca_truc(kieu=0):
    return bo('HC-CHR-148', _ca_truc, 4, kieu)


# ================================================================ WW3-04: chuyến tàu
def _tre(tuoi, ao, kieu_ao='dai', toc='#231c1e', da='#efc49a', quan='#4a4a56', giay='#5b4234', them=(), dau=(), nu=False, dai=.24, day_tay=.030, gait='HC-MOT-022', **b):
    """Khung trẻ em trên tàu: áo khoác người lớn, tay áo rũ, gấu quá gối; mỗi em khác tuổi, vóc, áo, tóc, đồ ôm theo."""
    w = [*hai_quan(quan, b=1.88, w0=1.35, w1=1.5)]
    beo = b.get('belly', 0.)
    if kieu_ao == 'phao':
        w += [('trunk', P.puffer, dict(c=ao, chest=.094, waist=.100, hip=.096, rows=4, lo=-.30)), ('far_arm', P.puffer_sleeve, dict(side='f', c=ao)), ('near_arm', P.puffer_sleeve, dict(side='n', c=ao))]
    elif kieu_ao == 'thung':
        w += [('trunk', A.ao_suong, dict(c=ao, dai=dai, vai=.062, nguc=.070, eo=.072, hong=.074, loe=.092, nep=2))]
    else:
        w += ao_khoac(ao, dai=dai, nguc=.070, eo=.072, hong=.076, loe=.104, ve=0 if kieu_ao == 'dai' else .34, n=3, cuc='#e2d6bc', nep=2)
    if day_tay and kieu_ao != 'phao':
        w += [('far_arm', K.tay_dai, dict(side='f', c=ao, them=day_tay, w=2.0)), ('near_arm', K.tay_dai, dict(side='n', c=ao, them=day_tay, w=2.0))]
    return dict(build=be(tuoi, neck=lerp(.022, .040, max(0., (tuoi - 5) / 8)), **b), skin=da, blush='#e07a62', lash=nu, sleeve=ao, sleeve_len=1., cuff=1.7, trouser=quan, shoe=giay, hair_c=toc, gait=gait, wear=[*w, *them, *dau])


def _tau(k):
    cap = lambda c, **q: ('hair', P.cap_hair, dict(c=c, **q))
    den, nau, hung = '#1f1a1c', '#4a3226', '#7a4a2c'
    return [
        # 0 Mây, 10: gầy, tóc tự cắt lởm chởm, đầu ngón dính phấn
        lambda: _tre(10, '#5f7a6a', toc=den, nu=True, dai=.26, day_tay=.0, gait='HC-MOT-018', them=[*hai_tay(A.gang, c='#f4f1e8', co=1.90, w=.9)], dau=[('hair', M.trom_toc, dict(c=den, tua=9))], h=.80, arm_w=.022, leg_w=.027),
        # 1 Bo, 6: tròn, mũ len tai gấu
        lambda: _tre(6, '#c9783c', 'phao', dau=[cap(nau), ('hat', Q.mu_gau, {})], quan='#5b4a6a', h=.57, belly=.020, wide=1.12, leg_w=.050),
        # 2 Quyên, 12: cao, tóc đuôi ngựa, dây giày sổ
        lambda: _tre(12, '#3a4a6a', 've', toc=hung, nu=True, dai=.24, day_tay=0, gait='HC-MOT-024', them=[*hai_chan(_day_so)], dau=[('hair_back', P.ponytail, dict(c=hung, x=.98, y=.62, length=1.35, w=.42, tie='#d8a03c')), cap(hung, line=48)], h=.84, leg_w=.030),
        # 3 cậu bé áo mưa trùm mũ kín
        lambda: _tre(7, '#e0b23a', toc=nau, giay='#c8553f', dai=.28, dau=[cap(nau), ('hat', P.hoodie, dict(c='#e0b23a'))], them=[*hai_ung('#c8553f', cao=.5, w=1.7)], h=.62),
        # 4 hai búi tóc, ôm búp bê
        lambda: _tre(8, '#b5566a', toc=den, nu=True, dai=.25, day_tay=0, them=[('skirt', P.belt, dict(c='#6d2f3c', u=.10, w=.022, half=.074, knot=True))], dau=[('hair', P.tufts, dict(c=den, tie='#e2c04a')), cap(den, part=0., fringe=.6), ('near_arm', D.bup_be, dict(side='n'))], h=.66),
        # 5 mũ lưỡi trai bẹt, cặp chéo
        lambda: _tre(9, '#8a7a4c', 've', toc=hung, dai=.20, them=[('skirt', P.satchel, dict(c='#6d4a30', strap_c='#3a2a20', w=.15, h=.115, papers=2))], dau=[cap(hung), ('hat', P.flat_cap, dict(c='#5b5a52', k=1.2))], h=.72),
        # 6 bé nhất: khăn ba vòng, mũ có quả bông
        lambda: _tre(5, '#6a8fae', toc=nau, nu=True, dai=.27, dau=[('collar', P.muffler, dict(c='#d8563c', wraps=3, tail=.18)), cap(nau, fringe=.5), ('hat', K.mu_len, dict(c='#efe6d2', tua='#d8563c'))], h=.52),
        # 7 kính, vét của bố, cà vạt lệch
        lambda: _tre(11, '#5b5560', 've', toc=den, dai=.22, them=[('collar', P.tie, dict(c='#a8382f'))], dau=[cap(den, part=.4), ('face', M.kinh, dict(c='#26222a', r=.30))], h=.80, arm_w=.023, leg_w=.026, long=1.08),
        # 8 hai bím dài, chăn choàng vai
        lambda: _tre(9, '#7a5a7a', toc=hung, nu=True, dai=.17, day_tay=0, quan='#6d5a4a', dau=[('hair_back', M.bim, dict(c=hung, dai=1.7, w=.26, buoc='#e2c04a')), cap(hung, line=44, part=0.), ('over', A.khan_vai, dict(c='#c9a45a', dai=.19, rong=.112, vien='#a8553f', tua=True))], h=.71),
        # 9 đầu cạo, áo len người lớn dài quá gối
        lambda: _tre(8, '#9a5a3c', 'thung', dai=.27, day_tay=.055, dau=[('hair', M.dau_troc, dict(da='#e2ae80')), ('collar', P.turtleneck, dict(c='#9a5a3c', h=.040))], da='#e2ae80', h=.65),
        # 10 tóc xõa dài, ba lô
        lambda: _tre(11, '#4f7f7a', toc=den, nu=True, dai=.21, day_tay=0, them=[('back', Q.ba_lo, {}), ('trunk', D.quai_vai, dict(c='#3a3438'))], dau=[('hair_back', M.toc_xoa, dict(c=den, dai=1.25, w=.56)), cap(den, line=42, fringe=.8)], h=.79),
        # 11 mũ da vạt tai, áo phao
        lambda: _tre(7, '#5f8a4a', 'phao', toc=nau, dau=[cap(nau), ('hat', M.mu_da_mem, dict(c='#7a5230', tai=True))], h=.61),
        # 12 tóc ngang tai, áo đỏ, ôm gối
        lambda: _tre(7, '#c23f36', toc=den, nu=True, dai=.24, dau=[('hair_back', P.side_hair, dict(c=den, length=.74, w=.46)), cap(den, line=38, fringe=.95), ('hat', _om_goi, {})], h=.60),
        # 13 mũ len sụp, tay đút túi
        lambda: _tre(12, '#4a4a4c', 've', toc=nau, dai=.23, day_tay=0, gait='HC-MOT-018', them=[('back', K.tay_tui, dict(x=.030, y=-.235)), ('over', K.mieng_tui, dict(c='#5b5b5e'))], dau=[cap(nau), ('hat', K.mu_len, dict(c='#a8783c', cao=1.62))], h=.83, hunch=12),
        # 14 khăn trùm, váy, ủng
        lambda: _tre(10, '#8a6a9a', toc=hung, nu=True, dai=.15, day_tay=0, them=[('skirt', A.vay, dict(c='#5b4a3c', dai=.30, eo=.064, hong=.070, loe=.104)), *hai_ung('#4a4a34', cao=.7, w=1.9)], dau=[('hair', M.khan_trum, dict(c='#e2c98a', tran=44))], h=.75),
        # 15 tóc xoăn, sơ mi bố, dép
        lambda: _tre(5, '#e6e0d0', 'thung', dai=.25, day_tay=.040, quan='#7a6a5a', giay='#3f6f8a', dau=[('hair', P.shaggy, dict(c=nau, n=13, spike=.10, volume=1.24))], da='#c98f60', h=.53),
        # 16 chị cõng em
        lambda: _tre(12, '#6a7a4a', toc=den, nu=True, dai=.18, day_tay=0, gait='HC-MOT-018', them=[('back', D.em_cong, {}), ('over', D.em_tay, {})], dau=[('hair_back', P.bun, dict(c=den, x=-.80, y=-.24, r=.34)), cap(den, line=48, part=.3)], h=.83, hunch=12),
        # 17 chống nạng, một chân quấn băng
        lambda: _tre(10, '#7f8fa0', toc=hung, dai=.21, day_tay=0, gait='HC-MOT-020', them=[('near_leg', A.quan_chan, {})], dau=[cap(hung, part=.5), ('hat', D.nang, {})], h=.76),
        # 18 nơ to, vali buộc dây
        lambda: _tre(8, '#d8a4a8', toc=nau, nu=True, dai=.24, day_tay=0, them=[('near_arm', D.cap, dict(side='n', c='#8a5a34', w=.22, h=.145, khoa='#d9b45a'))], dau=[('hair_back', P.side_hair, dict(c=nau, length=.9, w=.40)), cap(nau, fringe=.6), ('hat', Q.no_lon, dict(c='#3f6f9a'))], h=.66),
        # 19 bụ bẫm, bịt tai, áo cài không hết
        lambda: _tre(9, '#4a6a9a', 've', toc=hung, dai=.14, day_tay=0, gait='HC-MOT-025', them=[('trunk', P.open_front, dict(c='#4a6a9a', inner='#e2b84a', w=.052, lo=-.02))], dau=[cap(hung), ('hat', _bit_tai, {})], h=.70, belly=.046, wide=1.14, jaw=.92, leg_w=.046, arm_w=.040, hip=.060),
    ][k]()


def _day_so(g, S, side='n', c='#efe6d0'):
    """Dây giày không buộc, một sợi quệt dài trên sàn sau gót."""
    a, t = S.pts['an_' + side], S.pts['to_' + side]
    f, H = S.f, S.h
    x, y = lerp(a[0], t[0], .40), lerp(a[1], t[1], .15)
    san = S.y - H * .003
    g.curve([(x, y), (x - f * H * .030, y + H * .012), (x - f * H * .050, san), (x - f * H * .105, san - H * .004)], g.width * .9, c)
    g.curve([(x, y), (x + f * H * .014, y + H * .018), (x + f * H * .004, san)], g.width * .9, c)


def _om_goi(g, S, c='#efe2c4'):
    """Gối ôm trước ngực."""
    def ve(g, S, q):
        g.path(smooth_path([q(-.075, -.060), q(0, -.050), q(.075, -.064), q(.066, 0), q(.076, .064), q(0, .052), q(-.074, .062), q(-.066, 0)], True), c)
        for x in (-.030, .010, .046):
            g.line([q(x, -.044), q(x, .044)], S.h * .010, '#a9bcc8')
    D.om_bo(g, S, ve, u=.40)


def _bit_tai(g, S, c='#d8563c'):
    """Bịt tai lông có gọng qua đầu."""
    g.curve([S.skull(-1.02, .10), S.skull(-.80, .92), S.skull(0, 1.16), S.skull(.80, .92), S.skull(1.02, .10)], S.r * .11 + g.width, '#1b1820')
    g.curve([S.skull(-1.02, .10), S.skull(-.80, .92), S.skull(0, 1.16), S.skull(.80, .92), S.skull(1.02, .10)], S.r * .11, '#8a8f94')
    for lon in (-84, 84):
        q, vis = S.face(lon, 2, 1.04)
        if vis > -.2:
            g.ellipse(*q, S.r * .28, S.r * .32, c)


@asset('HC-CHR-149', 'Bộ trẻ em trên tàu, 20 dáng áo khoác quá cỡ', era='WW3', base='HC-MOT-010',
       basis='chuyến tàu sơ tán hư cấu: trẻ 5 đến 12 tuổi mặc áo người lớn, tay áo rũ; có em chống nạng, em đeo kính, chị cõng em; dáng 0 Mây, 1 Bo, 2 Quyên')
def tre_tau(kieu=0):
    return bo('HC-CHR-149', _tau, 20, kieu)


def _hoa_trang(k):
    vay = ('back', Q.vay_tay, {})
    if k == 0:      # người khăn xanh lơ, khập khiễng, không hóa trang
        c = '#8a7a68'
        return dict(build=ng(NU, h=1.0, head=.114, neck=.044, shoulder=.060, hip=.056, hunch=6, tilt=.012, age=.5), skin='#e2ae82', blush='#cf785c', sleeve=c, trouser='#5b5048', shoe='#4a3a30', hair_c='#5b4a44', gait='HC-MOT-020',
                    wear=[('back', Q.vay_tay, dict(x=.215, y=.125, nhanh=2.6)), ('skirt', A.vay, dict(c='#5f5648', dai=.34, eo=.052, hong=.060, loe=.086)), *ao_ngan(c, None, dai=.10, nguc=.058, eo=.054, hong=.060, loe=.068), ('hair', M.khan_vuong, dict(c='#4fa3c4')), ('over', _duoi_khan, {})])
    if k == 1:      # bao tải làm áo choàng, nồi úp đầu
        c = '#b39a6a'
        return dict(build=ng(NAM, h=1.02, shoulder=.080, belly=.018, arm_w=.034), skin='#d9a273', blush='#cf6a4c', sleeve='#6d7a5a', trouser='#4a4238', shoe='#3a2e26', hair_c='#2a2022', gait='HC-MOT-022',
                    wear=[vay, ('back', A.choang, dict(c=c, dai=.34, lop='sau')), ('trunk', A.ao_suong, dict(c=c, dai=.20, vai=.070, nguc=.080, eo=.078, hong=.080, loe=.098)), ('trunk', P.patch, dict(c='#8a6a42', u=.45, v=.020, s=.040)), ('hair', P.cap_hair, dict(c='#2a2022')), ('face', M.ria, dict(c='#2a2022', w=1.1)), ('hat', Q.noi_doi, {})])
    if k == 2:      # chăn hoa phủ vai, giày đàn ông quá rộng
        c = '#a83f5a'
        return dict(build=ng(BA, h=.88, foot=.120, hunch=10), skin='#e2b088', sleeve='#7a6a5a', trouser='#5b5a52', shoe='#26201e', hair_c='#cfcabd', gait='HC-MOT-018',
                    wear=[vay, ('skirt', A.vay, dict(c='#5b4a5a', dai=.32, eo=.054, hong=.062, loe=.090)), ('over', A.khan_vai, dict(c=c, dai=.36, rong=.128, vien='#e2b85a', buoc=False)), ('over', Q.hoa_choang, dict(at=((.80, -.060), (.50, -.074), (.62, .050), (.22, -.066), (.30, .044)))), ('hair', M.toc_uon, dict(c='#cfcabd', dai=.34))])
    if k == 3:      # cánh bìa cứng, mũ giấy
        c = '#c9d2d6'
        return dict(build=ng(NAM, h=1.06, head=.102, neck=.060, shoulder=.056, arm_w=.024, leg_w=.027, jaw=.60, long=1.12), skin='#e8ba90', sleeve=c, trouser='#5b6a86', shoe='#4a3a30', hair_c='#8a6a42', gait='HC-MOT-023',
                    wear=[('back', Q.canh_bia, {}), vay, *hai_quan('#5b6a86', b=1.62, w0=1.4, w1=1.5), *so_mi(c), ('collar', _day_canh, {}), ('hair', P.cap_hair, dict(c='#8a6a42')), ('hat', Q.mu_giay, {})])
    if k == 4:      # mặc thùng bìa, úp rổ tre
        return dict(build=ng(NAM, h=.96, shoulder=.076, belly=.010, neck=.024), skin='#c98f60', blush='#c25c46', sleeve='#a8553f', sleeve_len=.70, trouser='#3f4a5a', shoe='#33292a', hair_c='#1f1a1c', gait='HC-MOT-025',
                    wear=[vay, ('collar', Q.hop_bia, {}), ('hair', P.cap_hair, dict(c='#1f1a1c')), ('hat', Q.mu_ro, {})])
    if k == 5:      # chụp đèn làm mũ, váy rèm
        c = '#4f7a6a'
        return dict(build=ng(NU, h=.95, jaw=.62), skin='#efc6a0', blush='#df7f68', lash=True, sleeve=c, sleeve_len=.44, trouser='#d9b698', shoe='#a8453a', hair_c='#6b3a2c', gait='HC-MOT-024',
                    wear=[vay, *dam(c, dai=.38, eo=.046, nguc=.054, hong=.062, loe=.130, nep=5, vien='#d9b45a'), ('skirt', K.hoa_van, dict(dai=.38, eo=.046, hong=.062, loe=.130, c='#e2c98a', la='#c8653f', to=1.2)), ('hair_back', P.side_hair, dict(c='#6b3a2c', length=.8, w=.38)), ('hair', P.cap_hair, dict(c='#6b3a2c')), ('hat', Q.chup_den, {})])
    if k == 6:      # tóc giả bằng giẻ lau, váy rơm
        c = '#d8783c'
        return dict(build=ng(NAM, h=1.0, belly=.036, shoulder=.078, neck=.020, arm_w=.034, jaw=.92), skin='#dca67a', blush='#cf5a44', sleeve=c, sleeve_len=.40, trouser='#7a5a4a', shoe='#5b4030', hair_c='#6b4a34', gait='HC-MOT-022',
                    wear=[vay, ('trunk', P.torso, dict(c=c, chest=.076, waist=.074, hip=.072)), ('skirt', Q.vay_rom, {}), ('hair', Q.toc_gie, {}), ('face', M.ria, dict(c='#6b4a34', w=1.2, day=.16)), ('hat', Q.no_lon, dict(c='#3f6f9a', y=1.06, k=.8))])
    if k == 7:      # ông nón lá vẫy như điên, áo tơi lá
        return dict(build=ng(ONG, h=.95, hunch=8), skin='#c98f60', sleeve='#6d5a44', sleeve_len=.7, trouser=DA('#c98f60'), shoe_type='bare', hair_c='#cfcabd', gait='HC-MOT-022',
                    wear=[('back', Q.vay_tay, dict(nhanh=9., x=.225, y=.165)), ('back', Q.vay_tay, dict(side='n', x=-.190, nhanh=8., y=.205)), *hai_quan('#6d6452', b=1.42, w0=1.4, w1=1.5, xan=True), *ao_ngan('#6d5a44', None, dai=.10), ('collar', _ao_toi, {}), ('hair', P.cap_hair, dict(c='#cfcabd', line=56)), ('face', P.wisp_beard, dict(c='#cfcabd', length=.7)), ('hat', M.non, dict(c='#d8c08a', w=1.85))])
    if k == 8:      # tàu lá chuối, áo chắp mảnh
        return dict(build=ng(NU, h=.90, head=.124, neck=.012, torso=.280, shoulder=.080, hip=.076, belly=.030, arm_w=.038, leg_w=.040, jaw=.88, wide=1.04), skin='#d29a6c', blush='#cf5f48', lash=True, sleeve='#c9a45a', cuff=1.3, trouser='#5b4a5a', shoe='#4a3a30', hair_c='#2a2022', gait='HC-MOT-024',
                    wear=[vay, ('trunk', K.ao_chap, dict(dai=.30, eo=.080, hong=.084, loe=.120, mau=('#c8553f', '#e2b85a', '#4f8a7a', '#8a5a8a'))), ('hair_back', P.bun, dict(c='#2a2022', x=-.86, y=-.1, r=.36)), ('hair', P.cap_hair, dict(c='#2a2022', part=0.)), ('hat', Q.mu_bap_cai, {})])
    c = '#5a5f9a'   # vung nồi làm giáp, khăn trải bàn làm áo choàng, vương miện giấy
    return dict(build=be(13, h=.86), skin='#e2b088', blush='#df7058', sleeve=c, trouser='#4a4a54', shoe='#5b4030', hair_c='#3a2a24', gait='HC-MOT-022',
                wear=[vay, ('back', A.choang, dict(c='#c8553f', dai=.30, vien='#f0e6d0', lop='sau')), *ao_ngan(c, None, dai=.10), ('collar', Q.vung_nguc, {}), ('hair', P.shaggy, dict(c='#3a2a24', n=8)), ('hat', _vuong_mien, {})])


def _duoi_khan(g, S, c='#4fa3c4'):
    """Đuôi khăn xanh lơ bay sau gáy: dấu nhận ra từ xa."""
    k = A.sau(S)
    w = .06 * math.sin(g.t * 2.3)
    g.path(smooth_path([S.skull(k * .70, -.50), S.skull(k * 1.35, -.36 + w), S.skull(k * 2.10, -.62 + w * 2), S.skull(k * 2.00, -1.06 + w * 2), S.skull(k * 1.30, -.86 + w), S.skull(k * .66, -.86)], True), c)


def _day_canh(g, S):
    k = A.quay(S)
    g.line([S.trunk(1.02, -.040 * k), S.trunk(.40, .050 * k)], S.h * .010, '#8a5a34')
    g.line([S.trunk(1.02, .042 * k), S.trunk(.40, -.050 * k)], S.h * .010, '#8a5a34')


def _ao_toi(g, S, c='#8a7a48', n=11):
    """Áo tơi lá: lớp lá khô khoác vai, xòe quanh thân."""
    k = A.quay(S)
    for lop, (u0, u1, m) in enumerate(((.55, -.22, 1.0), (1.06, .30, .88))):
        g.path(smooth_path([S.trunk(u0, -.060 * k), S.trunk((u0 + u1) / 2, -.118 * m), S.trunk(u1, -.132 * m), S.trunk(u1 - .04, 0), S.trunk(u1, .120 * m), S.trunk((u0 + u1) / 2, .106 * m), S.trunk(u0, .056 * k)], True), shade(c, .10 * lop))
        for i in range(n):
            v = lerp(-.112, .104, i / (n - 1)) * m
            g.line([S.trunk(u0 - .04, v * .45), S.trunk(u1 - .05 - .05 * (i % 2), v * 1.04)], g.width * 1.2, shade(c, -.30 if i % 2 else .22))


def _vuong_mien(g, S, c='#e2b83c'):
    with g.at(*S.skull(0, .62), rot=S.roll):
        r = S.r
        g.poly([(-r * .92, r * .02), (-r * 1.02, -r * .74), (-r * .52, -r * .34), (0, -r * .90), (r * .52, -r * .34), (r * 1.02, -r * .74), (r * .92, r * .02)], c)


@asset('HC-CHR-150', 'Người vẫy tay bên đường, 10 bộ hóa trang chắp vá từ đồ trong nhà', era='WW3', base='HC-MOT-010',
       basis='dân ven đường tàu hư cấu cải trang bằng bao tải, nồi, chăn hoa, bìa cứng, rổ tre, chụp đèn, giẻ lau, nón lá, lá chuối, vung nồi; dáng 0 là người khăn xanh lơ không hóa trang')
def hoa_trang(kieu=0):
    return bo('HC-CHR-150', _hoa_trang, 10, kieu)


# ================================================================ WW3-05: cảng Sậy
def _cang(k):
    if k == 0:      # bán cá: tay khỏe, ủng cao, rổ cá cắp hông
        c = '#c9574a'
        return dict(build=ng(NU, h=1.0, head=.114, neck=.020, torso=.276, shoulder=.088, hip=.068, arm_w=.039, leg_w=.038, hand=.029, jaw=.84, eye=1.04, nose=1.0), skin='#dba072', blush='#cf5f48', lash=True, sleeve=c, sleeve_len=.42, trouser='#4a5a6a', shoe='#2f5a5a', hair_c='#2a2022', gait='HC-MOT-024',
                    wear=[*hai_ung('#2f5a5a', cao=1.0, w=1.75, mieng='#8fb0a8'), ('trunk', P.torso, dict(c=c, chest=.084, waist=.072, hip=.074)), ('skirt', A.tap_de, dict(c='#8fa9a4', dai=.27, hong=.076, loe=.096)), ('hair_back', P.ponytail, dict(c='#2a2022', x=.92, y=.40, length=.7, w=.40, tie='#e2b85a')), ('hair', P.cap_hair, dict(c='#2a2022', line=48)), ('hat', Q.mam_ca, {})])
    if k == 1:      # thợ giày: kính trễ, kim cài ve, tạp dề da, giày trong tay
        c = '#6d6a5a'
        return dict(build=ng(ONG, h=.92, hunch=20, shoulder=.062), skin='#e0ad86', sleeve=c, sleeve_len=.66, trouser='#4a4238', shoe='#6d3f28', hair_c='#d8d2c6', gait='HC-MOT-018',
                    wear=[*so_mi(c, lung=None), ('trunk', P.waistcoat, dict(c='#4a3a34', shirt=c, chain='#4a3a34')), ('collar', Q.kim_ve, {}), ('skirt', A.tap_de, dict(c='#7a4a2c', dai=.22, yem=False, q0=.16)), ('hair', P.bald_fringe, dict(c='#d8d2c6')), ('face', M.ria, dict(c='#d8d2c6', w=1.0, day=.16)), ('face', M.kinh, dict(c='#8a6a2c', r=.24, lat=-16)), ('near_arm', _chiec_giay, {})])
    if k == 2:      # thị trưởng: đai chéo tự may, diễn văn
        c = '#33303c'
        return dict(build=ng(NAM, h=1.03, head=.112, neck=.012, torso=.294, belly=.052, shoulder=.084, hip=.062, hunch=-9, arm_w=.034, jaw=.96, wide=1.04, brow_w=1.4), skin='#e8b48e', blush='#d8604a', sleeve=c, trouser='#4a4654', shoe='#1f1b20', hair_c='#8a8078', gait='HC-MOT-024',
                    wear=[*CAM, *ao_khoac(c, inner='#f4eede', dai=.16, nguc=.080, eo=.080, hong=.078, loe=.086, ve=.38, n=2), ('collar', P.tie, dict(c='#d8a03c')), ('collar', Q.dai_cheo, {}), ('hair', P.cap_hair, dict(c='#8a8078', part=.4)), ('face', P.handlebar, dict(c='#8a8078')), ('hat', Q.to_dien_van, {})])
    if k == 3:      # lái phà: mũ lưỡi trai mềm, cuộn dây, áo dầu
        c = '#d8a83c'
        return dict(build=ng(NAM, h=1.02, shoulder=.086, neck=.018, arm_w=.036, hand=.028, jaw=.90, age=.3), skin='#c98a5c', sleeve=c, cuff=1.4, trouser='#3a4654', shoe='#26282f', hair_c='#4a4240', gait='HC-MOT-024',
                    wear=[*hai_ung('#26282f', cao=.7, w=1.6), *ao_khoac(c, dai=.18, nguc=.078, eo=.074, hong=.074, loe=.096, ve=0, n=3, cuc='#3a3a40', tui=False), ('face', P.beard, dict(c='#4a4240', length=.42)), ('hair', P.cap_hair, dict(c='#4a4240')), ('hat', P.soft_cap, dict(c='#33466a', tails=False)), ('over', P.rope_coil, dict(r=.078))])
    if k == 4:      # thợ bánh: khay bánh đội đầu
        c = '#f0eada'
        return dict(build=ng(NAM, h=.95, head=.122, neck=.010, belly=.050, shoulder=.080, hip=.066, arm_w=.038, jaw=.98, wide=1.06), skin='#f0c09a', blush='#e2684e', sleeve=c, sleeve_len=.50, trouser='#8a93a0', shoe='#6d5a4a', hair_c='#a8703c', gait='HC-MOT-024',
                    wear=[tay('f', .040, .245), ('trunk', P.torso, dict(c=c, chest=.078, waist=.080, hip=.076)), ('skirt', A.tap_de, dict(c='#fbf7ec', dai=.25, yem=False, q0=.12, hong=.082, loe=.094)), ('collar', P.scarf, dict(c='#d8563c', tail=.08)), ('hair', P.cap_hair, dict(c='#a8703c')), ('face', M.ria, dict(c='#a8703c', w=.8)), ('hat', Q.khay_doi, {})])
    if k == 5:      # cô giáo: áo len dài tay, phấn cổ áo, chồng sách
        c = '#7a6a9a'
        return dict(build=ng(NU, h=.95, head=.116, neck=.056, shoulder=.050, arm_w=.023, leg_w=.028, long=1.08, age=.2), skin='#f0c8a4', blush='#d98a74', lash=True, sleeve=c, cuff=1.4, trouser='#d9b698', shoe='#5b3a34', hair_c='#5b4236', gait='HC-MOT-017',
                    wear=[('skirt', A.vay, dict(c='#4a4a56', dai=.32, eo=.046, hong=.056, loe=.076)), ('trunk', P.torso, dict(c=c, chest=.054, waist=.050, hip=.056)), ('skirt', A.vay, dict(c=c, dai=.08, eo=.050, hong=.056, loe=.060, nep=0)), ('collar', P.lapel, dict(c='#f6f1e4', inner='#f6f1e4', depth=.14)), ('hair_back', P.bun, dict(c='#5b4236', x=-.86, y=.2, r=.38)), ('hair', P.cap_hair, dict(c='#5b4236', line=50, part=.3)), ('hat', _chong_sach, {})])
    if k == 6:      # học trò thích số: bút sau tai, sổ con
        return dict(build=be(9, h=.71), skin='#e8b48a', blush='#e07058', sleeve='#4f8a9a', sleeve_len=.56, trouser=DA('#e8b48a'), shoe='#8a4a34', hair_c='#33262a', gait='HC-MOT-022',
                    wear=[*hai_quan('#6d5a44', b=.92, w0=1.5, w1=1.7), *ao_ngan('#4f8a9a', None, dai=.06, nguc=.056, eo=.054, hong=.056, loe=.060), ('hair', P.shaggy, dict(c='#33262a', n=7, spike=.20)), ('hat', M.cai_tai, dict(c='#d8a03c', ngoi='#1f1b1d')), ('far_arm', _so_con, dict(side='f'))])
    if k == 7:      # vá lưới: lưới vắt vai
        c = '#6d7a86'
        return dict(build=ng(ONG, h=.96, hunch=14, neck=.036, shoulder=.072), skin='#c08a60', sleeve=c, sleeve_len=.60, trouser='#4a4a44', shoe='#33302c', hair_c='#c9c4b8', gait='HC-MOT-019',
                    wear=[*hai_quan('#4a4a44', b=1.5, w0=1.5, w1=1.6, xan=True), *ao_ngan(c, None, dai=.06, nguc=.066, eo=.060, hong=.060, loe=.064), ('collar', Q.luoi_vai, {}), ('hair', P.cap_hair, dict(c='#c9c4b8', line=56)), ('face', P.beard, dict(c='#c9c4b8', length=.5, w=.9)), ('face', P.moustache, dict(c='#c9c4b8')), ('hat', K.mu_len, dict(c='#a8453a', cao=1.10, gap=.18))])
    if k == 8:      # bà đỡ: túi miệng phồng, khăn lúp
        c = '#8fa3b8'
        return dict(build=ng(NU, h=.89, head=.124, neck=.010, torso=.284, shoulder=.076, hip=.074, belly=.034, arm_w=.035, leg_w=.037, jaw=.86, wide=1.04, age=.4), skin='#eec09a', blush='#d96a54', lash=True, sleeve=c, sleeve_len=.6, trouser='#d9b698', shoe='#3a3438', hair_c='#6b5a50', gait='HC-MOT-017',
                    wear=[*dam(c, dai=.32, eo=.074, nguc=.078, hong=.080, loe=.098), ('skirt', A.tap_de, dict(c='#fbf7ee', dai=.28, hong=.080, loe=.092)), ('hair', P.cap_hair, dict(c='#6b5a50', line=52)), ('hair', M.khan_lup, dict(c='#fbf7ee', phu=.10)), ('near_arm', D.cap, dict(side='n', c='#3a2e34', bung=True, w=.16, h=.11))])
    if k == 9:      # gác hải đăng: áo dầu mũ vạt, đèn bão
        c = '#3f5a4c'
        return dict(build=ng(NAM, h=1.08, head=.102, neck=.044, shoulder=.066, hunch=9, arm_w=.028, leg_w=.030, jaw=.70, long=1.14, age=.7), skin='#e0ae88', sleeve=c, cuff=1.5, trouser='#33363f', shoe='#26282a', hair_c='#cfcabd', gait='HC-MOT-018',
                    wear=[tay('f', .190, -.040), *hai_ung('#26282a', cao=.66, w=1.6), *ao_khoac(c, dai=.33, nguc=.066, eo=.064, hong=.066, loe=.108, ve=0, n=4, cuc='#c9b06a', tui=False), ('hair', P.cap_hair, dict(c='#cfcabd', line=56)), ('face', P.beard, dict(c='#cfcabd', length=.55, w=.7)), ('hat', _mu_dau, {}), ('hat', Q.den_bao, dict(side='f'))])
    if k == 10:     # thợ mộc thuyền: vác ván
        c = '#a88a5a'
        return dict(build=ng(NAM, h=1.0, shoulder=.098, neck=.006, torso=.286, arm_w=.041, hand=.031, jaw=.92), skin='#b97f52', sleeve=c, sleeve_len=.30, trouser='#5b6a7a', shoe='#4a3a2c', hair_c='#1f1a1c', gait='HC-MOT-025',
                    wear=[('trunk', P.torso, dict(c=c, chest=.088, waist=.072, hip=.068)), ('skirt', P.belt, dict(c='#4a3024', u=.04, w=.030, half=.074, buckle='#a8935a')), ('trunk', P.tool_sheath, {}), ('collar', D.khuc_go, dict(c='#c9a468', nua=.29, w=.056)), ('hair', P.cap_hair, dict(c='#1f1a1c')), ('hair', P.headband, dict(c='#d8d0bc', tails=True)), ('face', P.stubble, dict(c='#1f1a1c', a=.4))])
    if k == 11:     # thợ máy: yếm xanh, mỏ lết, má lem
        q = '#4a6488'
        return dict(build=ng(NU, h=.93, shoulder=.064, arm_w=.029, hand=.024, jaw=.72, eye=1.12), skin='#d9a478', blush='#cf6f54', lash=True, sleeve='#d8cdb4', sleeve_len=.36, trouser=q, shoe='#4a3626', hair_c='#7a3a24', gait='HC-MOT-017',
                    wear=[*hai_quan(q, b=1.84, w0=1.55, w1=1.7, xan=True), ('trunk', P.torso, dict(c='#d8cdb4', chest=.062, waist=.056, hip=.058)), ('skirt', A.vay, dict(c=q, dai=.03, eo=.058, hong=.060, loe=.060, nep=0)), ('collar', quan_yem, dict(c=q, hong=.060)), ('collar', Q.mo_let, {}), ('hair', P.shaggy, dict(c='#7a3a24', n=8, spike=.10)), ('hair', M.khan_chit, dict(c='#c8553f', bui=False)), ('face', _lem, {})])
    if k == 12:     # nhạc công phong cầm mù: kính đen
        c = '#5b3f34'
        return dict(build=ng(NAM, h=.97, belly=.012, shoulder=.076, neck=.026, jaw=.82, age=.4), skin='#d8a27a', sleeve='#e6dcc4', cuff=1.2, trouser='#3a3438', shoe='#26201e', hair_c='#5b4a40', gait='HC-MOT-018',
                    wear=[tay('n', .010, -.180), tay('f', .185, -.130), *so_mi('#e6dcc4', lung=None), ('trunk', P.waistcoat, dict(c=c, shirt='#e6dcc4', chain=c)), ('hair', P.cap_hair, dict(c='#5b4a40', line=52)), ('face', _kinh_den, {}), ('face', P.moustache, dict(c='#5b4a40')), ('hat', M.beret, dict(c='#7d3433', lech=.40)), ('hat', Q.dan_xep, {})])
    c = '#a8895a'   # bà bán trứng: nhỏ, rổ trứng, khăn
    return dict(build=ng(BA, h=.80, hunch=24), skin='#d9a57c', sleeve=c, trouser='#5b4a44', shoe='#6d4a34', hair_c='#dcd8d0', gait='HC-MOT-019',
                wear=[('skirt', A.vay, dict(c='#6d4a5a', dai=.33, eo=.056, hong=.062, loe=.094)), *ao_ngan(c, None, dai=.07, nguc=.058, eo=.056, hong=.060, loe=.064), ('over', A.khan_vai, dict(c='#4f6a7a', dai=.12, rong=.080, tua=True)), ('hair', M.khan_trum, dict(c='#e6dcc4', tran=46)), ('near_arm', Q.ro_trung, {})])


CAM = [tay('n', .115, -.120), tay('f', .150, -.100)]


def _chiec_giay(g, S, side='n'):
    """Chiếc giày đang sửa cầm ngược gót."""
    q = A.khung(S, *S.pts['ha_' + side])
    g.path(smooth_path([q(-.030, .012), q(-.034, .070), q(.040, .072), q(.080, .058), q(.072, .040), q(.022, .034), q(.012, .010)], True), '#c9683a')
    g.line([q(-.034, .074), q(.080, .062)], S.h * .011, '#2a2022')


def _chong_sach(g, S):
    def ve(g, S, q):
        for i, c in enumerate(('#a8453a', '#4a7a6a', '#d8a84a')):
            y = -.038 + i * .030
            g.poly([q(-.068 + i * .005, y), q(.070 - i * .004, y), q(.070 - i * .004, y + .028), q(-.068 + i * .005, y + .028)], c)
            g.line([q(.062 - i * .004, y + .006), q(.062 - i * .004, y + .022)], g.width * 1.4, '#f4eedc')
    D.om_bo(g, S, ve, u=.36, xoay=-6)


def _so_con(g, S, side='f'):
    q = A.khung(S, *S.pts['ha_' + side])
    g.poly([q(-.010, -.052), q(.050, -.058), q(.054, .020), q(-.006, .026)], '#c8553f')
    g.poly([q(-.004, -.046), q(.044, -.051), q(.048, .014), q(.000, .019)], '#f6f0de', width=g.width * .7)


def _mu_dau(g, S, c='#3f5a4c'):
    """Mũ dầu đi biển: vành sau dài che gáy, vành trước hất lên."""
    k = A.sau(S)
    P.chin_strap(g, S, '#26282a')
    g.path(smooth_path([S.skull(-k * .98, .50), S.skull(-k * .80, 1.04), S.skull(-k * .1, 1.24), S.skull(k * .74, 1.06), S.skull(k * 1.0, .46), S.skull(k * 1.62, -.16), S.skull(k * 1.36, -.24), S.skull(k * .80, .30), S.skull(0, .52)], True), c)
    g.path(smooth_path([S.skull(-k * 1.40, .66), S.skull(-k * .96, .44), S.skull(0, .42), S.skull(k * .96, .32), S.skull(k * .9, .52), S.skull(0, .62), S.skull(-k * .96, .68)], True), shade(c, .14))


def _lem(g, S):
    for lon, lat, r in ((28, -14, .10), (-30, 8, .07)):
        q, vis = S.face(lon, lat)
        if vis > .2:
            g.ellipse(*q, S.r * r, S.r * r * .55, '#4a4448', outline=False, shade_k=0, alpha=.6, rot=-20)


def _kinh_den(g, S):
    """Kính đen của nhạc công mù."""
    for lon in (-26, 26):
        q, vis = S.face(lon, 4, 1.02)
        if vis > .05:
            g.ellipse(*q, S.r * .27 * max(.35, vis), S.r * .25, '#1b1a22')
    a, b = S.face(-10, 8, 1.03), S.face(10, 8, 1.03)
    g.line([a[0], b[0]], g.width * 1.6, '#1b1a22')


@asset('HC-CHR-151', 'Dân cảng Sậy, 14 nghề nhận ra từ dáng (bán cá, thợ giày, thị trưởng, lái phà, thợ bánh, cô giáo, học trò, vá lưới, bà đỡ, gác hải đăng, thợ mộc, thợ máy, nhạc công mù, bán trứng)', era='WW3', base='HC-MOT-010',
       basis='cảng hư cấu không thuộc nước nào; mỗi nghề một vóc dáng, một món đồ nghề; đai chéo của thị trưởng tự may, màu tự đặt')
def dan_cang(kieu=0):
    return bo('HC-CHR-151', _cang, 14, kieu)


@asset('HC-CHR-152', 'Ông Lâm: vest rộng quá khổ, mũ phớt cũ, vali buộc dây', era='WW3', base='HC-MOT-001',
       basis='nhân vật hư cấu: bộ vest mượn quá vai, ống quần chùng, mũ phớt mòn vành, vali bìa chằng dây; dáng gầy, vai xuôi')
def ong_lam():
    c = '#7d7a86'
    return dict(build=ng(NAM, h=1.02, head=.108, neck=.062, shoulder=.054, hunch=7, arm_w=.024, leg_w=.027, hand=.024, jaw=.58, long=1.14, wide=.86, nose=1.35, age=.6, tilt=.010), skin='#e2b48c', sleeve=c, cuff=1.9, sleeve_len=1., trouser='#6d6a76', shoe='#3a2e2a', hair_c='#6b6260', gait='HC-MOT-018',
                wear=[*hai_quan('#6d6a76', b=2.0, w0=1.7, w1=2.2), ('far_arm', K.tay_dai, dict(side='f', c=c, them=.004, w=2.2)), *ao_khoac(c, inner='#e8dcc4', dai=.21, nguc=.092, eo=.090, hong=.090, loe=.104, ve=.56, n=1, nep=2), ('collar', P.tie, dict(c='#a8553f')), ('hair', P.cap_hair, dict(c='#6b6260', line=54)), ('face', P.stubble, dict(c='#6b6260', a=.36)), ('hat', P.felt_hat, dict(c='#5b4a3c', band='#33282a', droop=.3)), ('near_arm', K.tay_dai, dict(side='n', c=c, them=.004, w=2.2)), ('near_arm', D.cap, dict(side='n', c='#9a6f42', w=.20, h=.130, day_='#e2d3ae'))])


# ================================================================ 153–160: vai phụ nhiều phim cùng cần
def _tre_lang(k):
    da = ('#dca577', '#e2ae80', '#d29a6a', '#e6b88c')
    if k == 0:      # cậu bé tóc chỏm buộc, áo ngắn, tay chỉ
        d = da[0]
        return dict(build=be(10, h=.74), skin=d, blush='#d9704e', sleeve='#8a6f4a', sleeve_len=.52, trouser=DA(d), shoe_type='bare', hair_c='#1f1a1c', gait='HC-MOT-022',
                    wear=[*hai_quan('#5f6470', b=1.10, w0=1.6, w1=1.9), *ao_ngan('#8a6f4a', '#d8cba8', dai=.09, nguc=.056, eo=.054, hong=.056, loe=.066, co='cheo', lung='#4a3a2c', bung=.056), ('hair', M.trom_toc, dict(c='#1f1a1c')), ('hair', M.bui_lech, dict(c='#1f1a1c', buoc='#b5463a', x=0., y=1.16, r=.24, line=60))])
    if k == 1:      # chú tiểu mập, chổi dài hơn người
        d = da[3]
        return dict(build=be(11, h=.72, belly=.036, wide=1.12, jaw=.9, leg_w=.044, arm_w=.038, hip=.060, shoulder=.064), skin=d, blush='#e2755c', sleeve='#8a8478', sleeve_len=.74, trouser='#6d675c', shoe='#c9ab7c', hair_c='#6b6470', gait='HC-MOT-022',
                    wear=[tay('n', .222, -.060), *hai_ong('#8a8478', drop=.06), *giao_linh('#8a8478', '#5b564c', lung='#4a463e', dai=.23, eo=.074, nguc=.074, hong=.076, loe=.092, bung=.080), ('hair', M.dau_troc, dict(da=d)), ('hat', D.gay, dict(side='n', c='#a88a4e', tren=.40, w=.015, duoi=_choi))])
    if k == 2:      # bé gái hai búi, áo váy
        d = da[1]
        return dict(build=be(7, h=.60), skin=d, blush='#e0785c', lash=True, sleeve='#b5644a', sleeve_len=.80, trouser='#6d5a4a', shoe='#8a7452', hair_c='#1f1a1c', gait='HC-MOT-022',
                    wear=[*giao_linh('#b5644a', '#e8d6a8', dai=.23, eo=.060, nguc=.062, hong=.064, loe=.094, lung='#5b6f7a'), ('hair', P.tufts, dict(c='#1f1a1c')), ('hair', P.cap_hair, dict(c='#1f1a1c', part=0., fringe=.6))])
    if k == 3:      # bé tí bốn tuổi ngậm tay, áo cộc
        d = da[2]
        return dict(build=be(5, h=.46, head=.212, belly=.030), skin=d, blush='#d9704e', sleeve='#d0bb84', sleeve_len=.36, trouser=DA(d), shoe_type='bare', hair_c='#33262a', gait='HC-MOT-022',
                    wear=[('back', A.dat_tay, dict(side='f', x=.040, y=.070)), ('trunk', A.ao_suong, dict(c='#d0bb84', dai=.14, vai=.058, nguc=.066, eo=.070, hong=.072, loe=.086)), ('hair', M.dau_troc, dict(da=d)), ('hair', _chom, {})])
    if k == 4:      # chị cõng em
        d = da[0]
        return dict(build=be(12, h=.80, hunch=12), skin=d, blush='#d9704e', lash=True, sleeve='#5f7a72', trouser='#4a4438', shoe_type='bare', hair_c='#231d1f', gait='HC-MOT-018',
                    wear=[('back', D.em_cong, {}), ('skirt', A.vay, dict(c='#5b4a40', dai=.32, eo=.050, hong=.056, loe=.080)), *ao_ngan('#5f7a72', '#d8cba8', dai=.07, co='cheo'), ('over', D.em_tay, {}), ('hair_back', P.bun, dict(c='#231d1f', x=-.84, y=-.2, r=.36)), ('hair', P.cap_hair, dict(c='#231d1f', part=0.))])
    if k == 5:      # nón quá to, cầm que
        d = da[2]
        return dict(build=be(8, h=.64), skin=d, sleeve='#6d7a86', sleeve_len=.6, trouser=DA(d), shoe_type='bare', hair_c='#1f1a1c', gait='HC-MOT-023',
                    wear=[*hai_quan('#7a6a50', b=1.36, w0=1.6, w1=1.8, xan=True), *ao_ngan('#6d7a86', None, dai=.13, loe=.078), ('hair', P.cap_hair, dict(c='#1f1a1c')), ('hat', P.brim_hat, dict(c='#d0b06a', crown=.50, brim=2.0, y=.50)), ('far_arm', _que, dict(side='f'))])
    if k == 6:      # cởi trần, ba chỏm, gầy cao
        d = da[2]
        return dict(build=be(11, h=.78, arm_w=.022, leg_w=.026), skin=d, sleeve=DA(d), trouser=DA(d), shoe_type='bare', hair_c='#1f1a1c', gait='HC-MOT-021',
                    wear=[*hai_quan('#8a4a3c', b=1.24, w0=1.7, w1=2.0), ('trunk', A.than_tran, dict(c=DA(d), nguc=.052, eo=.046, hong=.048, suon=True)), ('skirt', P.belt, dict(c='#d8cba8', u=.0, w=.020, half=.050, knot=True)), ('hair', M.dau_troc, dict(da=d)), ('hair', _chom, dict(n=3))])
    d = da[3]       # bé gái một bím dài, váy vá, ôm mèo
    return dict(build=be(9, h=.70), skin=d, blush='#e0785c', lash=True, sleeve='#d9cfb8', sleeve_len=.78, trouser='#8a7a68', shoe='#6d5438', hair_c='#6b4430', gait='HC-MOT-017',
                wear=[*dam('#5a6d8a', dai=.27, eo=.054, nguc=.056, hong=.060, loe=.096), ('trunk', P.open_front, dict(c='#5a6d8a', inner='#d9cfb8', w=.026, lo=.5)), ('hair_back', P.ponytail, dict(c='#6b4430', x=.94, y=.0, length=1.7, w=.28, out=.04, tie='#c8553f')), ('hair', P.cap_hair, dict(c='#6b4430', part=0., line=46)), ('hat', _om_meo, {})])


def hai_ong(c, **k):
    return hai_tay(P.wide_sleeve, c=c, **k)


def _choi(g, S, p, u):
    """Chổi rễ xòe dưới chân cán."""
    n = -u[1], u[0]
    a = lambda x, y: (p[0] + (u[0] * x + n[0] * y) * S.h, p[1] + (u[1] * x + n[1] * y) * S.h)
    g.path(smooth_path([a(-.110, -.012), a(-.050, -.036), a(.0, -.058), a(.006, .0), a(.0, .058), a(-.050, .036), a(-.110, .012)], True), '#b98f4a')
    for y in (-.036, -.018, 0, .018, .036):
        g.line([a(-.090, y * .3), a(-.002, y)], g.width * .9, '#7a5a2c')
    g.line([a(-.096, -.016), a(-.096, .016)], S.h * .012, '#a8453a')


def _chom(g, S, n=1, c='#1f1a1c'):
    """Chỏm tóc trẻ con để lại trên đầu cạo."""
    for x in ((0.,) if n == 1 else (-.80, 0., .80)):
        y = 1.0 if not x else .56
        g.path(smooth_path([S.skull(x - .20, y - .10), S.skull(x - .16, y + .22), S.skull(x + .06, y + .34), S.skull(x + .22, y + .14), S.skull(x + .20, y - .10)], True), c)


def _que(g, S, side='f'):
    q = A.khung(S, *S.pts['ha_' + side])
    D.day(g, S, [q(-.030, .040), q(.110, -.130)], .010, '#7a5a34')


def _om_meo(g, S, c='#d8873c'):
    def ve(g, S, q):
        g.path(smooth_path([q(-.055, .012), q(-.030, -.030), q(.030, -.030), q(.062, .010), q(.040, .056), q(-.040, .056)], True), c)
        g.poly([q(.022, -.044), q(.028, -.082), q(.044, -.062), q(.062, -.062), q(.078, -.082), q(.082, -.044)], c)
        g.ellipse(*q(.052, -.034), S.h * .034, S.h * .029, c)
        for x in (.040, .064):
            g.ellipse(*q(x, -.038), S.h * .004, S.h * .006, '#1b1820', outline=False, shade_k=0)
        g.curve([q(-.050, .020), q(-.090, .050), q(-.084, .104 + .006 * math.sin(g.t * 2))], S.h * .018 + g.width, '#1b1820')
        g.curve([q(-.050, .020), q(-.090, .050), q(-.084, .104 + .006 * math.sin(g.t * 2))], S.h * .018, c)
    D.om_bo(g, S, ve, u=.40, xoay=-4)


@asset('HC-CHR-153', 'Đám trẻ con xúm xem, 8 dáng (trẻ làng quê, có chú tiểu cầm chổi, chị cõng em)', era='ALL', base='HC-MOT-010',
       basis='áo vạt chéo, áo cộc, váy vải thô không theo riêng triều đại nào: dùng làm hậu cảnh cho phim cổ, trung đại và làng quê đầu thế kỷ 20; tóc chỏm, tóc búi theo tranh ảnh trẻ em Đông Á, Đông Nam Á')
def tre_lang(kieu=0):
    return bo('HC-CHR-153', _tre_lang, 8, kieu)


def _xach_den(k):
    if k == 0:      # đèn lồng giấy đầu que, áo choàng có mũ
        c = '#4a4658'
        return dict(build=ng(NAM, h=1.0, neck=.040, shoulder=.066, hunch=7), skin='#dcaa7e', sleeve='#6d6250', trouser='#3f3a34', shoe='#33291f', hair_c='#1f1a1c', gait='HC-MOT-023',
                    wear=[tay('n', .175, -.020), ('back', A.choang, dict(c=c, dai=.36, lop='sau', mu=True)), *giao_linh('#6d6250', '#3a3428', dai=.27, lung='#33291f'), ('hair', P.cap_hair, dict(c='#1f1a1c')), ('hat', A.choang, dict(c=c, dai=.36, lop='vai', mu=True)), ('hat', Q.den_long, dict(side='n'))])
    c = '#5b5648'     # đèn bão, áo khoác dày, mũ mềm
    return dict(build=ng(NAM, h=.97, neck=.020, shoulder=.080, hunch=10, arm_w=.034, jaw=.90, age=.4), skin='#e2ae86', sleeve=c, cuff=1.3, trouser='#3f3d3a', shoe='#26211e', hair_c='#5b5048', gait='HC-MOT-023',
                wear=[tay('f', .180, -.060), *hai_ung('#26211e', cao=.6, w=1.5), *ao_khoac(c, dai=.27, nguc=.076, eo=.074, hong=.074, loe=.100, ve=0, n=4), ('collar', P.muffler, dict(c='#8a4a3c', wraps=2, tail=.14)), ('hair', P.cap_hair, dict(c='#5b5048')), ('face', P.stubble, dict(c='#5b5048', a=.4)), ('hat', P.flat_cap, dict(c='#3a3a40')), ('hat', Q.den_bao, dict(side='f'))])


@asset('HC-CHR-154', 'Người xách đèn đi đêm (dáng 0: đèn lồng giấy, áo choàng; dáng 1: đèn bão, áo khoác dày)', era='ALL', base='HC-MOT-001',
       basis='dáng 0 cho phim cổ và trung đại Á Đông: đèn giấy treo đầu que; dáng 1 cho Thế chiến I và II: đèn bão dầu hỏa, áo khoác vải dày; đèn có quầng sáng thật')
def xach_den(kieu=0):
    return bo('HC-CHR-154', _xach_den, 2, kieu)


def _lai_do(k):
    if k == 0:      # ông lái đò râu dài, sào gác ngang vai
        c = '#6d7a72'
        return dict(build=ng(ONG, h=1.0, head=.112, hunch=12, shoulder=.078, arm_w=.031, hand=.028, jaw=.78), skin='#d9a67e', blush='#c9684c', sleeve=c, sleeve_len=.72, trouser='#5b5444', shoe='#c9ab7c', hair_c='#dcd6c8', gait='HC-MOT-024',
                    wear=[('back', A.dat_tay, dict(side='n', x=-.120, y=.052)), ('back', A.dat_tay, dict(side='f', x=.150, y=.040)), *hai_chan(P.leg_wrap, c='#d2c4a0', a=1.1, w=1.25), ('trunk', A.ao_suong, dict(c=c, dai=.23, vai=.062, nguc=.074, eo=.070, hong=.070, loe=.092)), ('skirt', P.belt, dict(c='#a8553f', u=.10, w=.020, half=.074, knot=True)), ('collar', _sao_ngang, {}), ('hair', P.cap_hair, dict(c='#dcd6c8', line=54)), ('hair', P.headband, dict(c='#a8553f')), ('face', P.beard, dict(c='#dcd6c8', length=1.45, w=.72)), ('face', P.moustache, dict(c='#dcd6c8'))])
    if k == 1:      # tay chèo cởi trần, nón lá rách
        d = '#b97f52'
        return dict(build=ng(NAM, h=.99, shoulder=.090, arm_w=.034, neck=.034, jaw=.78), skin=d, sleeve=DA(d), trouser=DA(d), shoe_type='bare', hair_c='#1f1a1c', gait='HC-MOT-024',
                    wear=[tay('n', .190, -.040), *hai_quan('#33303a', b=1.40, w0=1.5, w1=1.8, xan=True), ('trunk', A.than_tran, dict(c=DA(d), nguc=.074, eo=.054, hong=.052)), ('skirt', P.belt, dict(c='#efe9dc', u=.0, w=.022, half=.056, knot=True)), ('hair', P.cap_hair, dict(c='#1f1a1c')), ('hat', M.non, dict(c='#c9b274', w=1.62, me=True)), ('hat', D.cheo, dict(side='n', tren=.37))])
    c = '#c9bfa4'      # người chở hàng trên sông lớn: vai cháy nắng, áo ba lỗ, mũ rơm
    d = '#a8683c'
    return dict(build=ng(NAM, h=1.02, shoulder=.094, belly=.026, neck=.014, arm_w=.038, jaw=.92, nose=1.2, age=.2), skin=d, blush='#b8503a', sleeve=DA('#b5583c'), trouser='#5f6a72', shoe='#8a6a42', hair_c='#33262a', gait='HC-MOT-024',
                wear=[('trunk', P.torso, dict(c=c, chest=.078, waist=.074, hip=.072)), ('trunk', _day_ao, dict(da='#b5583c')), ('skirt', P.belt, dict(c='#4a3426', u=.02, w=.024, half=.074, buckle='#a8935a')), ('hair', P.cap_hair, dict(c='#33262a')), ('face', P.stubble, dict(c='#33262a', a=.45)), ('hat', P.brim_hat, dict(c='#c9a85c', crown=.60, brim=1.50, y=.54, band='#5b4030')), ('over', P.rope_coil, dict(c='#d8c08a', r=.080))])


def _sao_ngang(g, S):
    """Sào đẩy đò gác ngang vai sau gáy."""
    a, b = S.pts['ha_n'], S.pts['ha_f']
    x, y = S.trunk(1.02, -.030)
    f = S.f * S.h
    D.day(g, S, [(x - f * .36, y - S.h * .010), (x + f * .36, y - S.h * .030)], .018, '#a8844a')


def _day_ao(g, S, da='#b5583c'):
    """Áo ba lỗ: khoét vai lộ da cháy nắng."""
    k = A.quay(S)
    for v in (-1, 1):
        g.path(smooth_path([S.trunk(1.03, v * .034), S.trunk(1.0, v * .084 * k), S.trunk(.74, v * .086 * k), S.trunk(.72, v * .062 * k)], True), DA(da), outline=False)


@asset('HC-CHR-155', 'Người lái đò, 3 dáng: ông râu dài gác sào ngang vai, tay chèo cởi trần nón rách, người chở hàng vai cháy nắng', era='ALL', base='HC-MOT-001',
       basis='dáng 0: bến sông Nga trung đại, áo sơ mi dài thắt lưng, xà cạp, giày vỏ cây; dáng 1: miền Tây Nam Bộ 1945; dáng 2: sông Amazon thập niên 1940; thuyền là đạo cụ riêng')
def lai_do(kieu=0):
    return bo('HC-CHR-155', _lai_do, 3, kieu)


def _cha_xu(k):
    if k == 0:      # 1953: áo chùng đen, mũ vành tròn, tai to
        c = '#26242c'
        da = '#efc3a0'
        return dict(build=ng(ONG, h=.98, neck=.030, belly=.036, shoulder=.066, hunch=6, jaw=.84, wide=1.02), skin=da, blush='#dd705a', sleeve=c, trouser=c, shoe='#1b181c', hair_c='#dcd8ce', hide_ear=True, gait='HC-MOT-018',
                    wear=[('trunk', A.ao_suong, dict(c=c, dai=.43, vai=.060, nguc=.070, eo=.068, hong=.070, loe=.100, nep=2)), ('trunk', _khuy_ao_chung, {}), ('skirt', P.sash, dict(c='#3a3642', u=.10, w=.034, half=.070, tail=.20)), ('collar', _co_trang, {}), ('hair_back', K.tai_to, dict(da=da, k=1.15)), ('hair', P.cap_hair, dict(c='#dcd8ce', line=58)), ('hair', K.tai_gan, dict(da=da, k=1.15)), ('hat', _mu_cha, {})])
    c = '#6d5a44'     # trung đại: áo thụng vá, đầu cạo chừa vành, lưng còng, chuỗi hạt
    return dict(build=ng(ONG, h=.92, hunch=27, neck=.052, shoulder=.058), skin='#ecc2a0', sleeve=c, trouser=c, shoe='#5b4030', hair_c='#cfcabd', gait='HC-MOT-019',
                wear=[*hai_ong(c, drop=.09), ('trunk', A.ao_suong, dict(c=c, dai=.42, vai=.056, nguc=.062, eo=.060, hong=.064, loe=.100, nep=3)), ('trunk', P.patch, dict(c='#8a7a5a', u=.42, v=.022, s=.034)), ('trunk', P.patch, dict(c='#4f4a44', u=.70, v=-.034, s=.028)), ('skirt', P.belt, dict(c='#d8cba8', u=.10, w=.014, half=.062, knot=True)), ('collar', P.hood_down, dict(c='#5b4a38')), ('hair', M.dau_troc, dict(da='#ecc2a0')), ('hair', _vanh_toc, {})])


def _khuy_ao_chung(g, S):
    for i in range(9):
        g.ellipse(*S.trunk(.90 - i * .10, .016 + S.b['belly'] * min(1., i / 5)), S.h * .0055, S.h * .0055, '#5b5668', width=g.width * .4)


def _co_trang(g, S):
    k = A.quay(S)
    g.curve([S.trunk(1.00, -.040 * k), S.trunk(.96, .012), S.trunk(1.00, .044 * k)], S.h * .022 + g.width, '#1b1820')
    g.curve([S.trunk(1.00, -.040 * k), S.trunk(.96, .012), S.trunk(1.00, .044 * k)], S.h * .022, '#f6f2e8')


def _mu_cha(g, S, c='#1f1d24'):
    """Mũ nỉ vành tròn rộng, chỏm tròn thấp."""
    with g.at(*S.skull(0, .54), rot=S.roll):
        r = S.r
        g.path(smooth_path([(-r * .80, 0), (-r * .70, -r * .56), (0, -r * .74), (r * .70, -r * .56), (r * .80, 0)], True), c)
        g.ellipse(0, r * .02, r * 1.62, r * .17, shade(c, .10))
        g.line([(-r * .78, -r * .12), (r * .78, -r * .12)], r * .10, '#3f3a46')


def _vanh_toc(g, S, c='#cfcabd'):
    """Vành tóc quanh đầu cạo của tu sĩ trung đại: mép dưới lởm chởm, đỉnh đầu trống."""
    n = 6
    tren = [S.face(-90 + 180 * i / n, 52, 1.05)[0] for i in range(n + 1)]
    duoi = []
    for i in range(n * 2 + 1):
        duoi.append(S.face(-90 + 90 * i / n, 26 if i % 2 else 36, 1.06)[0])
    g.path(smooth_path(tren + duoi[::-1], True), c, width=g.width * .75)
    if g.detail > .35:
        for i in range(1, n * 2, 2):
            a, b = S.face(-90 + 90 * i / n, 46, 1.06), S.face(-90 + 90 * i / n, 32, 1.07)
            if a[1] > .15:
                g.line([a[0], b[0]], g.width * .6, shade(c, -.25))
    k = A.sau(S)
    g.path(smooth_path([S.skull(k * .56, .80), S.skull(k * 1.02, .62), S.skull(k * 1.12, .10), S.skull(k * 1.00, -.34), S.skull(k * .80, -.10), S.skull(k * .66, .30)], True), c)


@asset('HC-CHR-156', 'Linh mục già (dáng 0: áo chùng đen, mũ vành tròn, tai to; dáng 1: tu sĩ trung đại áo thụng vá, đầu chừa vành tóc)', era='ALL', base='HC-MOT-001',
       basis='dáng 0: giáo sĩ Pháp thập niên 1910–1950, áo chùng đen cổ trắng; dáng 1: linh mục nhà nguyện Anh thế kỷ 14, áo len thô, tonsure; không thánh giá phóng đại, vẽ trang trọng')
def linh_muc(kieu=0):
    return bo('HC-CHR-156', _cha_xu, 2, kieu)


@asset('HC-CHR-157', 'Viên chức đi kiểm tra: mũ quả dưa, cặp da mỏng, ô đen kẹp nách', era='ALL', base='HC-MOT-001',
       basis='công chức dân sự châu Âu từ thập niên 1910 đến 1940: áo khoác sẫm, cổ cồn, mũ quả dưa, ô cuộn; không huy hiệu')
def vien_chuc():
    c = '#4a4d5a'
    return dict(build=ng(NAM, h=1.0, head=.114, neck=.030, shoulder=.064, hunch=-5, arm_w=.028, leg_w=.029, hand=.022, foot=.078, jaw=.78, eye=.80, nose=1.15, brow_w=.9, age=.3), skin='#ecc2a0', blush='#d97a64', sleeve=c, cuff=1.1, trouser='#5b5a5e', shoe='#16151a', hair_c='#4a3a34', gait='HC-MOT-024',
                wear=[*ao_khoac(c, inner='#f6f2e8', dai=.24, nguc=.062, eo=.056, hong=.058, loe=.076, ve=.26, n=3), ('collar', P.tie, dict(c='#5a2f34')), ('hair', P.cap_hair, dict(c='#4a3a34', line=56)), ('face', M.kinh, dict(c='#8a8f94', r=.24, lat=2)), ('face', M.ria, dict(c='#4a3a34', w=.52, day=.10)), ('hat', P.bowler, dict(c='#1f1d24', band='#3a3642')), ('hat', D.o_nach, {}), ('near_arm', D.cap, dict(side='n', c='#6d3f28', w=.165, h=.105))])


def _chu_quan(k):
    if k == 0:      # chủ quán trung niên: khăn vắt vai, ấm trà
        c = '#5f7f8a'
        return dict(build=ng(NAM, h=.96, head=.120, neck=.022, belly=.030, shoulder=.072, arm_w=.033, jaw=.86, wide=1.02), skin='#e8b98e', blush='#d9785e', sleeve=c, sleeve_len=.52, trouser='#33303a', shoe='#26222a', hair_c='#1f1a1c', gait='HC-MOT-017',
                    wear=[tay('f', .165, -.070), ('trunk', P.torso, dict(c=c, chest=.070, waist=.070, hip=.068)), ('collar', P.stand_collar, dict(c=c, h=.034)), ('skirt', A.tap_de, dict(c='#fbf7ec', dai=.29, hong=.074, loe=.086)), ('hair', P.cap_hair, dict(c='#1f1a1c', line=56)), ('over', Q.lua_vai, dict(c='#d8cdb4')), ('far_arm', _am_tra, dict(side='f'))])
    c = '#6d6a74'     # về già: lưng còng, kính buộc dây, vẫn tạp dề trắng
    return dict(build=ng(ONG, h=.87, hunch=24, belly=.010), skin='#e2b48a', sleeve=c, sleeve_len=.7, trouser='#3a3640', shoe='#4a3e3a', hair_c='#e6e2da', gait='HC-MOT-019',
                wear=[('trunk', P.torso, dict(c=c, chest=.060, waist=.058, hip=.058)), ('collar', P.stand_collar, dict(c=c, h=.030)), ('skirt', A.tap_de, dict(c='#fbf7ec', dai=.29, hong=.060, loe=.076)), ('hair', P.bald_fringe, dict(c='#e6e2da')), ('face', P.wisp_beard, dict(c='#e6e2da', length=.40, w=.3)), ('face', M.kinh, dict(c='#5b4a3a', r=.28, day=True)), ('over', Q.lua_vai, dict(c='#d8cdb4'))])


def _am_tra(g, S, side='f', c='#7d9aa8'):
    """Ấm trà cầm quai."""
    q0 = D.treo(S, side)
    l = D.tren_san(S, side, .10)
    q = lambda x, y: q0(x, y - l)
    g.curve([q(-.030, .034), q0(-.012, -.004), q0(.016, -.004), q(.032, .034)], S.h * .010 + g.width, '#1b1820')
    g.curve([q(-.030, .034), q0(-.012, -.004), q0(.016, -.004), q(.032, .034)], S.h * .010, '#a8763c')
    g.path(smooth_path([q(.034, .058), q(.074, .036), q(.082, .040), q(.052, .080)], True), c)
    g.path(smooth_path([q(-.040, .046), q(.0, .030), q(.040, .046), q(.048, .074), q(.030, .098), q(-.030, .098), q(-.048, .074)], True), c)
    g.ellipse(*q(0, .028), S.h * .008, S.h * .007, shade(c, -.2))


@asset('HC-CHR-158', 'Chủ quán gốc Hoa: tạp dề trắng dài, khăn vắt vai (dáng 0: trung niên, ấm trà; dáng 1: già còng, kính buộc dây)', era='ALL', base='HC-MOT-001',
       basis='chủ quán trà, quán ăn người Hoa ở châu Âu từ thập niên 1940 đến 1990: áo cổ đứng, tạp dề trắng dài; vẽ người thật, không biếm họa')
def chu_quan(kieu=0):
    return bo('HC-CHR-158', _chu_quan, 2, kieu)


def _gac(k):
    if k == 0:      # to như cánh cổng, áo ngắn cổ đại, ôm gậy như ôm gối
        c = '#7a4438'
        return dict(build=ng(NAM, h=1.10, head=.104, neck=.0, torso=.300, shoulder=.124, hip=.074, belly=.040, arm_w=.047, leg_w=.046, hand=.033, foot=.090, jaw=1.04, wide=1.06), skin='#d8a277', blush='#cf6a50', sleeve=c, sleeve_len=.72, trouser='#4a4a44', shoe='#33291f', hair_c='#1f1a1c', gait='HC-MOT-025',
                    wear=[('back', Q.ngu_dung, {}), ('back', A.dat_tay, dict(side='n', x=.205, y=-.075, luon=True)), ('back', A.dat_tay, dict(side='f', x=.110, y=.000, luon=True)), *hai_chan(P.leg_wrap, c='#8a7f62', a=1.1, w=1.15), *giao_linh(c, '#2f2826', dai=.20, eo=.098, nguc=.112, hong=.094, loe=.108, lung='#26211e', bung=.106, that='ban'), ('hair', M.khan_chit, dict(c='#3a3430')), ('hat', D.gay, dict(side='n', c='#8a6a42', tren=.15, w=.024))])
    c = '#7a7f6a'      # lính gác trẻ thế kỷ 20: mũ rộng sụp, gậy tuần vác vai
    return dict(build=ng(NAM, h=.95, head=.120, neck=.050, shoulder=.060, arm_w=.026, leg_w=.030, jaw=.66, eye=1.04), skin='#efc8a0', blush='#dd846c', sleeve=c, cuff=1.4, trouser='#6d725e', shoe='#4a3426', hair_c='#1b171b', gait='HC-MOT-018',
                wear=[('back', Q.ngu_dung, dict(gat=.030)), tay('n', .075, -.115, luon=True), *hai_chan(P.leg_wrap, c='#a89f7a', a=1.15, w=1.2), *ao_khoac(c, dai=.12, nguc=.064, eo=.062, hong=.062, loe=.074, ve=0, n=5, cuc='#c9b88a', lung='#5b4030', bung=.064), ('hair', P.cap_hair, dict(c='#1b171b', line=58)), ('hat', P.peaked_cap, dict(c='#7a7f6a', band='#5f6450', k=1.32)), ('hat', Q.sung_go, dict(side='n'))])


@asset('HC-CHR-159', 'Lính gác ngủ đứng (dáng 0: to như cánh cổng, ôm gậy như ôm gối; dáng 1: lính trẻ mũ rộng, gậy tuần vác vai)', era='ALL', base='HC-MOT-001',
       basis='dáng 0: áo ngắn vạt chéo thời Chiến Quốc và Tần; dáng 1: áo cổ đứng, xà cạp kiểu quân dịch đầu thế kỷ 20 không phù hiệu; kích và súng gỗ trong kịch bản thay bằng gậy trơn')
def linh_gac(kieu=0):
    return bo('HC-CHR-159', _gac, 2, kieu)


@asset('HC-CHR-160', 'Cụ già giữ làng: khăn vấn trắng, râu bạc dài, gậy trúc cao hơn vai', era='ALL', base='HC-MOT-004',
       basis='cụ từ giữ đình và bô lão làng Việt nửa đầu thế kỷ 20: áo dài thâm mặc ngoài quần trắng, khăn vấn, guốc mộc, gậy trúc có đốt')
def cu_gia():
    c = '#4a4038'
    return dict(build=ng(ONG, h=.94, head=.118, hunch=22, neck=.050, shoulder=.056, arm_w=.024, leg_w=.028, wide=.90, long=1.14), skin='#dba87e', sleeve=c, trouser='#e6dfcc', shoe='#8a6a42', shoe_type='clog', hair_c='#e2ded4', gait='HC-MOT-019',
                wear=[tay('n', .200, -.095), *hai_quan('#e6dfcc', b=1.86, w0=1.7, w1=2.0), ('trunk', A.ao_suong, dict(c=c, dai=.34, vai=.054, nguc=.056, eo=.054, hong=.058, loe=.082, nep=1)), ('collar', P.stand_collar, dict(c=c, h=.030)), ('trunk', _khuy_lech, {}), ('hair', P.cap_hair, dict(c='#e2ded4', line=56)), ('hair', M.khan_xep, dict(c='#f2ece0', toc='#e2ded4', lop=4)), ('face', P.wisp_beard, dict(c='#e2ded4', length=1.35, w=.42, n=7)), ('face', M.ria, dict(c='#e2ded4', w=1.0, day=.08, cong=-14)), ('hat', D.gay, dict(side='n', c='#b39a4c', tren=.09, w=.017, dau=_dot_truc))])


def _khuy_lech(g, S):
    """Hàng khuy lệch bên phải của áo dài thâm."""
    k = A.quay(S)
    for u, v in ((.92, .026), (.80, .044), (.62, .050), (.44, .050)):
        g.ellipse(*S.trunk(u, v * k), S.h * .0065, S.h * .0065, '#c9b88a', width=g.width * .5)


def _dot_truc(g, S, p, u):
    """Đốt trúc trên thân gậy."""
    n = -u[1], u[0]
    for i in range(6):
        d = -.02 - i * .10
        x, y = p[0] + u[0] * d * S.h, p[1] + u[1] * d * S.h
        if y < S.y - S.h * .02:
            g.line([(x - n[0] * S.h * .013, y - n[1] * S.h * .013), (x + n[0] * S.h * .013, y + n[1] * S.h * .013)], g.width * 1.7, '#6d5a26')
