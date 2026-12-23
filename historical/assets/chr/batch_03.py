"""Nhân vật mở rộng 045–073: Chiến Quốc và Tần (CQ-01 đến CQ-07), trung đại phần đầu (MED-01 đến MED-05).

Bộ đám đông là một mã nhiều dáng (xem kit_bo): đám đông tự chia dáng, vai đứng riêng chọn bằng do=[(-1, 'KHOA', 'set', {'kieu': '3'})].
Kiểu dáng phục trang theo tượng đất, thẻ tre, tranh cuộn và mô tả chung; mọi hoa văn tự vẽ, không phù hiệu thật.
"""
from ...core import parts as P
from ...core.registry import asset
from . import kit_ao as A
from . import kit_do as D
from . import kit_mu as M
from .kit_bo import bo
from .kit_nguoi import BA, DA, NAM, NU, ONG, ao_ngan, be, giao_linh, hai_ong, hai_quan, hai_tay, hai_ung, ng


def _ao_roi(g, S, c='#b99b5c'):
    """Áo tơi rơm: hai tầng rơm phủ vai và lưng, gấu tua."""
    from ...core.draw import lerp, shade
    for t, (u0, u1, w0, w1) in enumerate(((.60, -.20, .074, .100), (1.02, .40, .046, .098))):
        n = 9
        tren = [S.trunk(u0, lerp(-w0, w0 * .62, i / n)) for i in range(n + 1)]
        duoi = []
        for i in range(n + 1):
            v = lerp(-w1, w1 * .74, i / n)
            duoi.append(S.trunk(u1 - (.045 if i % 2 else 0.), v))
            if i < n:
                duoi.append(S.trunk(u1 + .045, v + w1 * .10))
        g.poly(tren + duoi[::-1], shade(c, -.10 if t == 0 else .04))
        if g.detail > .22:
            for i in range(1, n):
                a, b = tren[i], S.trunk(u1 + .03, lerp(-w1, w1 * .74, i / n))
                g.line([a, b], g.width * .6, shade(c, -.42))
    D.day(g, S, [S.trunk(1.03, -.046), S.trunk(.97, .0), S.trunk(1.03, .042)], .016, '#8a6a3a', True)


# ================================================================ CQ-01: hàng người nhận thóc mùa đông
def _nhan_thoc(k):
    gai, da, toc = ('#8b7a5c', '#a08a64', '#6f6a58', '#94785a', '#7c6f5e', '#a59272')[k % 6], ('#d9a97a', '#c99464', '#e2b88c')[k % 3], '#231d1b'
    if k == 0:      # người cao khoác áo tơi, đội nón
        return dict(build=ng(NAM, h=1.04, neck=.036, shoulder=.076, hunch=8), skin=da, sleeve=gai, trouser='#5b5140', shoe='#4a3b2b', hair_c=toc, gait='HC-MOT-018',
                    wear=[*giao_linh(gai, '#5b5140', dai=.22), ('hat', _ao_roi, {}), ('hair', P.cap_hair, dict(c=toc)), ('hat', M.non, dict(c='#c2a468', w=1.62, h=.62, quai='#5b4630')), ('face', P.stubble, dict(c='#2a211d'))])
    if k == 1:      # bà già chống gậy, khăn trùm phủ vai
        return dict(build=ng(BA, h=.80, hunch=24), skin='#cf9f74', sleeve='#6d5f57', trouser='#544a40', shoe='#463a30', hair_c='#c9c2b5', gait='HC-MOT-019',
                    wear=[*giao_linh('#7d6c60', '#544a40', dai=.36, that=None), ('hat', P.wrapped_face, dict(c='#5a5048', tails=False, drape=.15)), ('hat', P.cane, dict(length=.60, crook=False, c='#8a6a42'))])
    if k == 2:      # người mẹ ôm con trước ngực
        return dict(build=ng(NU, h=.93, hunch=4), skin=da, blush='#cf8566', sleeve='#9a6a52', trouser='#5b4b40', shoe='#463a30', hair_c=toc, gait='HC-MOT-025',
                    wear=[('back', A.dat_tay, dict(side='n', x=.115, y=-.150)), ('back', A.dat_tay, dict(side='f', x=.085, y=-.165)), *giao_linh('#9a6a52', '#d6c39a', dai=.40, loe=.082), ('hair_back', P.bun, dict(c=toc, x=-1.0, y=-.1, r=.36)),
                          ('hair', P.head_cloth, dict(c='#c0a878', line=48, knot=False)), ('hat', P.bundle, dict(c='#6f7a72', stripe=None))])
    if k == 3:      # đứa bé đội cái đấu úp trên đầu
        return dict(build=be(7), skin='#e8bd90', blush='#df9070', sleeve='#8b7a5c', cuff=1.7, trouser='#5b5140', shoe='#4a3b2b', hair_c=toc, gait='HC-MOT-022',
                    wear=[*giao_linh('#8b7a5c', '#6b4b3a', dai=.32, nguc=.062, eo=.062, hong=.066, loe=.082, bung=.066), ('hair', P.cap_hair, dict(c=toc)), ('hat', _dau_up, {})])
    if k == 4:      # người khuân bao rỗng vắt vai, vai rất rộng
        return dict(build=ng(NAM, h=.98, neck=.022, shoulder=.098, arm_w=.040, leg_w=.042, hand=.030, torso=.284), skin='#b98052', sleeve='#7c6f5e', sleeve_len=.5, trouser='#4f473a', shoe='#3f3428', hair_c=toc, gait='HC-MOT-017',
                    wear=[*ao_ngan('#7c6f5e', '#c9b483', dai=.13, nguc=.080, eo=.066, hong=.064, loe=.070, lung='#4a3a2a', co='cheo', bung=.068), ('hair', M.bui_lech, dict(c=toc)), ('face', P.beard, dict(c='#2a201c', length=.18, w=.7)),
                          ('collar', D.bao_vai, dict(c='#b7a67e', w=.26, h=.050, x=-.075, y=.010))])
    if k == 5:      # ông già râu bạc, tay đút ống áo
        return dict(build=ng(ONG, h=.95, hunch=11), skin='#d3a075', sleeve='#7a7466', trouser='#565044', shoe='#4a3e30', hair_c='#d6d0c4', gait='HC-MOT-018',
                    wear=[('back', A.dat_tay, dict(side='n', x=.095, y=-.150, form='fist')), ('back', A.dat_tay, dict(side='f', x=.075, y=-.155, form='fist')), *giao_linh('#8a8474', '#4c473d', dai=.42, loe=.086, that='ban', lung='#4c473d'),
                          ('hair', M.khan_chit, dict(c='#4c473d', bui=True)), ('face', P.beard, dict(c='#d6d0c4', length=1.0, w=.5)), *hai_ong('#8a8474', drop=.105)])
    if k == 6:      # người đàn bà lưng gùi
        return dict(build=ng(NU, h=.97, shoulder=.062, hunch=9, jaw=.74), skin='#c98f62', sleeve='#6f7a62', trouser='#5a4d3e', shoe='#463a2c', hair_c=toc, gait='HC-MOT-025',
                    wear=[('back', D.gui, dict(chat=None, w=.15, h=.22)), *giao_linh('#6f7a62', '#c9b483', dai=.30, loe=.080), ('trunk', D.quai_vai, {}), ('hair_back', P.bun, dict(c=toc, x=-.9, y=.3, r=.36)), ('hair', P.cap_hair, dict(c=toc, part=0.)), ('hair', P.headband, dict(c='#b9a273', tails=False))])
    if k == 7:      # cô gái hai búi, ôm vò
        return dict(build=ng(NU, h=.86, head=.128, shoulder=.050), skin='#ecc498', blush='#dd8f78', lash=True, sleeve='#b98a62', trouser='#6a5a48', shoe='#4a3b2b', hair_c=toc, gait='HC-MOT-017',
                    wear=[('back', A.dat_tay, dict(side='n', x=.105, y=-.175)), ('back', A.dat_tay, dict(side='f', x=.120, y=-.130)), *giao_linh('#b98a62', '#7a4a3a', dai=.43, loe=.088, that='ban', lung='#7a4a3a'), ('hair', P.cap_hair, dict(c=toc, fringe=.5)),
                          ('hair', P.tufts, dict(c=toc, tie='#8a4a3a', y=.86, r=.26)), ('hat', _vo, {})])
    if k == 8:      # người đàn ông chống nạng, một chân gỗ
        return dict(build=ng(NAM, h=.97, hunch=6, tilt=.010), skin='#cf9a6c', sleeve='#94785a', trouser='#5b5140', shoe='#463a2c', hair_c=toc, gait='HC-MOT-020',
                    wear=[('far_leg', D.giau_cang, {}), ('near_leg', D.chan_go, dict(ong='#5b5140')), *ao_ngan('#94785a', '#4d443a', dai=.17, lung='#4d443a', co='cheo'), ('hair', M.khan_chit, dict(c='#8b5a3c', bui=False)), ('face', P.wisp_beard, dict(c=toc)), ('hat', D.nang, {})])
    if k == 9:      # cậu gầy cao lều khều, áo cộc hở mắt cá
        return dict(build=ng(NAM, h=1.05, head=.106, neck=.058, torso=.250, thigh=.254, shin=.250, shoulder=.052, arm_w=.024, leg_w=.027, hand=.025, jaw=.62, eye=1.05), skin='#dfb084', sleeve='#8f8562', sleeve_len=.82, trouser='#5e5644', hem=.95, shoe='#cf9f73', shoe_type='bare', hair_c=toc, gait='HC-MOT-017',
                    wear=[*ao_ngan('#8f8562', '#5a4d3a', dai=.10, nguc=.050, eo=.046, hong=.050, loe=.052, lung='#5a4d3a', co='cheo', bung=.050), ('hair', M.bui_lech, dict(c=toc, x=.10, y=1.24, r=.26, buoc='#c2a468'))])
    if k == 10:     # bà to béo quấn chăn quanh người
        return dict(build=ng(NU, h=.89, head=.124, neck=.022, shoulder=.070, hip=.066, belly=.026, arm_w=.034, leg_w=.040, jaw=.90, age=.4, wide=1.04), skin='#d8a578', sleeve='#7a5a4c', trouser='#574b40', shoe='#463a30', hair_c='#4d423c', gait='HC-MOT-018',
                    wear=[*giao_linh('#7a5a4c', '#4d3a30', dai=.36, nguc=.070, eo=.068, hong=.074, loe=.098, that=None), ('hair_back', P.bun, dict(c='#4d423c', x=-.7, y=.7, r=.34)), ('hair', P.cap_hair, dict(c='#4d423c')), ('over', A.khan_vai, dict(c='#a08a64', dai=.20, rong=.112, buoc=False))])
    return dict(build=ng(ONG, h=.86, hunch=30, torso=.250), skin='#c48f60', sleeve='#75694f', trouser='#4f4636', shoe='#c48f60', shoe_type='bare', hair_c='#a9a294', gait='HC-MOT-019',       # ông lão gập người dưới bao trấu
                wear=[('back', D.bao_lung, dict(c='#b09a6c', w=.18, h=.22, top=1.10)), ('back', A.dat_tay, dict(side='n', x=.055, y=-.060)), *ao_ngan('#75694f', '#3f382c', dai=.14, lung='#3f382c', co='cheo'), ('trunk', D.quai_vai, {}), ('hair', M.khan_chit, dict(c='#75694f', bui=False)), ('face', P.wisp_beard, dict(c='#a9a294', n=4))])


def _dau_up(g, S):
    """Cái đấu gỗ úp trên đầu làm mũ, tựa trên chân mày."""
    from ...core.draw import shade
    with g.at(*S.skull(0, .50), rot=S.roll - 6 * S.f):
        r = S.r
        g.poly([(-r * 1.02, 0), (-r * .84, -r * .86), (r * .84, -r * .86), (r * 1.02, 0)], '#a87e4a')
        for q in (.24, .66):
            g.line([(-r * (1.02 - .18 * q), -r * .86 * q), (r * (1.02 - .18 * q), -r * .86 * q)], r * .10, shade('#a87e4a', -.35))
        g.line([(-r * 1.06, 0), (r * 1.06, 0)], r * .13, shade('#a87e4a', .14))


def _vo(g, S, c='#8a5f48'):
    """Vò gốm ôm trước bụng."""
    from ...core.draw import shade, smooth_path
    q = A.khung(S, *S.trunk(.40, .092 + S.b['belly']))
    g.path(smooth_path([q(-.034, -.070), q(.034, -.070), q(.030, -.050), q(.082, .000), q(.068, .070), q(.034, .096), q(-.034, .096), q(-.068, .070), q(-.082, .000), q(-.030, -.050)], True), c)
    g.line([q(-.038, -.070), q(.038, -.070)], S.h * .014, shade(c, .2))
    if g.detail > .35:
        g.curve([q(-.074, -.008), q(0, .008), q(.074, -.008)], g.width * .7, shade(c, -.4))


@asset('HC-CHR-045', 'Bộ đám đông xếp hàng nhận thóc mùa đông, 12 dáng', era='CQ', base='HC-MOT-010',
       basis='dân trong thành thời Chiến Quốc: áo giao lĩnh vải gai, áo tơi rơm, khăn chít, gùi tre, đấu gỗ; người già, trẻ nhỏ, người chống nạng')
def nhan_thoc(kieu=0):
    return bo('HC-CHR-045', _nhan_thoc, 12, kieu)


# ================================================================ CQ-02: chuông nước Tăng
@asset('HC-CHR-046', 'Thợ chỉnh chuông già lưng gù, tạp dề da', era='CQ', base='HC-MOT-001',
       basis='thợ đúc đồng Tăng hầu Ất (433 TCN): áo ngắn tay xắn buộc dây, tạp dề da che tia đồng nóng, khăn vải bó tóc')
def tho_chuong():
    c = '#7a6248'
    return dict(build=ng(ONG, h=.88, head=.122, neck=.030, torso=.276, thigh=.212, shin=.208, shoulder=.088, hunch=26, arm_w=.037, leg_w=.040, hand=.033, jaw=.86, wide=1.0, belly=.012, nose=1.6), skin='#b97d50', sleeve=c, sleeve_len=.50, trouser='#4d4336', shoe='#3a2f26', hair_c='#cfc8ba', gait='HC-MOT-019',
                wear=[*ao_ngan(c, '#3f352a', dai=.17, nguc=.078, eo=.072, hong=.068, loe=.074, lung='#2f2720', co='cheo', bung=.070), ('skirt', A.tap_de, dict(c='#5f3f28', dai=.25, vien='#3a2718')), ('hair_back', P.tool_sheath, dict(u=.04, v=-.052)),
                      ('hair', M.khan_chit, dict(c='#9a8258', bui=False)), ('face', P.beard, dict(c='#cfc8ba', length=.34, w=.8)), *hai_tay(P.arm_ring, c='#c9b483', a=.86, b=1.02, w=1.35)])


def _go_chuong(k):
    b = ng(NU, h=(.95, .74, 1.00, .92, .97, .90)[k], head=(.112, .146, .108, .118, .114, .120)[k], neck=(.052, .030, .058, .044, .050, .046)[k], shoulder=(.052, .046, .050, .060, .054, .056)[k], jaw=(.60, .70, .54, .76, .62, .66)[k])
    ao, lung = ('#a8433a', '#a8433a', '#35595a', '#a8433a', '#35595a', '#8a6a3a')[k], ('#e2c98a', '#e2c98a', '#d9b978', '#35595a', '#d99a7a', '#a8433a')[k]
    toc = '#1c1718'
    tren = [('hair', P.cap_hair, dict(c=toc, line=54, part=0.))]
    dau = ([('hair_back', P.bun, dict(c=toc, x=-1.0, y=-.42, r=.32)), ('hair_back', P.bun, dict(c=toc, x=.98, y=-.42, r=.30))], [('hair', P.tufts, dict(c=toc, tie='#e2c98a', y=.74, r=.30))], [('hair_back', P.high_knot, dict(c=toc, h=.75)), ('hair_back', P.hair_pins, {})],
           [('hair_back', P.bun, dict(c=toc, x=-1.05, y=.15, r=.42))], [('hair_back', P.long_hair, dict(c=toc, length=2.3, w=.40, tie='#e2c98a'))], [('hair_back', P.bun, dict(c=toc, x=-.10, y=1.26, r=.40, pin='#e0b85a'))])[k]
    tay = [('back', A.dat_tay, dict(side='n', x=(.125, .165, .140, .095, .120, .140)[k], y=(-.090, -.060, -.075, -.130, -.100, -.090)[k]))]
    vo = ([('hat', D.vo_go, dict(dai=.26))], [('hat', D.gay, dict(c='#a57b48', tren=.36, w=.017, nghieng=.02, dau=D.dau_vo(dai=.15, w=.066)))], [('hat', D.vo_go, dict(dai=.30, goc=-76))],
          [('hat', D.vo_go, dict(dai=.24, goc=-30))], [('hat', D.vo_go, dict(dai=.28, goc=-50))], [('hat', D.vo_go, dict(dai=.34, goc=-66, to=1.3))])[k]
    return dict(build=b, skin=('#efc9a0', '#f0cda6', '#e8bd92', '#e2b286', '#edc59b', '#dcab7e')[k], blush='#df8f7c', lash=True, sleeve=ao, trouser='#5b3a34', shoe='#2c2426', hair_c=toc, gait='HC-MOT-024' if k != 1 else 'HC-MOT-022',
                wear=[*tay, ('far_arm', P.wide_sleeve, dict(side='f', c=ao, drop=.12, lining=lung)), *giao_linh(ao, lung, lung=lung, dai=.455, eo=.038, nguc=.048, hong=.050, loe=.105, loe_t=.085, that='ban', bung=.046, vien_ta=lung), *dau, *tren, *vo, ('near_arm', P.wide_sleeve, dict(side='n', c=ao, drop=.12, lining=lung))])


@asset('HC-CHR-047', 'Đội nữ gõ chuông nước Tăng, váy dài, vồ gỗ (6 dáng, dáng 1 là em nhỏ cầm vồ dài nhất)', era='CQ', base='HC-MOT-002',
       basis='tượng người gõ nhạc và giàn chuông mộ Tăng hầu Ất: áo dài sát thân tay rộng quét đất, đai màu, vồ gỗ hai cỡ')
def go_chuong(kieu=0):
    return bo('HC-CHR-047', _go_chuong, 6, kieu)


# ================================================================ CQ-03: người mang thư, lính Tần, người đàn bà nước Sở
def _bo_thu(g, S, q):
    D.bo_the(g, S, q, w=.11, h=.13, n=6)


def _bo_ao(g, S, q):
    """Bọc áo rét buộc túm."""
    from ...core.draw import shade, smooth_path
    g.path(smooth_path([q(0, -.012), q(.070, .020), q(.078, .080), q(.040, .118), q(-.040, .118), q(-.078, .080), q(-.070, .020)], True), '#8f7f9a')
    g.poly([q(-.020, .006), q(-.040, -.030), q(0, -.018), q(.040, -.032), q(.020, .006)], shade('#8f7f9a', .14), smooth=True)
    if g.detail > .35:
        g.curve([q(-.050, .040), q(0, .066), q(.056, .044)], g.width * .6, shade('#8f7f9a', -.4))


@asset('HC-CHR-048', 'Người mang thư thuê, đòn gánh hai đầu: một đầu thư, một đầu áo', era='CQ', base='HC-MOT-010',
       basis='thư gỗ Thụy Hổ Địa (lính Tần nhờ người đồng hương mang thư và xin áo): áo cộc vải gai, quần xắn lệch, giày cỏ, đòn gánh tre')
def mang_thu():
    c = '#9a8a5e'
    return dict(build=ng(NAM, h=1.0, head=.114, neck=.050, torso=.240, thigh=.258, shin=.262, shoulder=.056, arm_w=.026, leg_w=.030, hand=.024, foot=.090, jaw=.64, eye=1.12, nose=.9, brow_w=.9), skin='#d99f6c', blush='#cf7f5a', sleeve=c, sleeve_len=.55, trouser=DA('#d99f6c'), shoe='#b99a5a', hair_c='#1f1a1b', gait='HC-MOT-021',
                wear=[('back', A.dat_tay, dict(side='n', x=.090, y=.010)), ('back', D.don_ganh, dict(truoc=_bo_thu, cuoi=_bo_ao, day_=.25)), ('far_leg', A.quan, dict(side='f', c='#6d6248', b=1.02, xan=True, w0=1.4, w1=1.4)), ('near_leg', A.quan, dict(side='n', c='#6d6248', b=1.50, xan=True, w0=1.4, w1=1.4)),
                      *ao_ngan(c, '#54493a', dai=.12, nguc=.054, eo=.050, hong=.052, loe=.058, lung='#54493a', co='cheo', bung=.054), ('hair', M.bui_lech, dict(c='#1f1a1b', x=.18, y=1.18, r=.30, buoc='#c9b483')), ('collar', D.don_ganh, dict(lop='don'))])


@asset('HC-CHR-049', 'Lính Tần cấp thấp: áo giáp mảnh, khăn chít đầu', era='CQ', base='HC-MOT-001',
       basis='tượng đất lăng Tần Thủy Hoàng, lớp lính bộ: giáp mảnh che ngực và vai nối dây, áo dài tới gối, xà cạp, tóc búi lệch bọc khăn; không vũ khí')
def linh_tan():
    c = '#5f6f5c'
    return dict(build=ng(NAM, h=.99, head=.116, neck=.030, shoulder=.090, torso=.280, thigh=.226, shin=.224, arm_w=.035, leg_w=.040, hand=.028, jaw=.92, wide=1.0, belly=.006, brow_w=1.5), skin='#c98e5f', sleeve=c, trouser='#6b5848', shoe='#3a3028', hair_c='#1f1a1b', gait='HC-MOT-018',
                wear=[*[(f'{t}_leg', P.leg_wrap, dict(side=t[0], c='#a39572', a=1.10)) for t in ('far', 'near')], ('trunk', P.torso, dict(c=c, chest=.074, waist=.064, hip=.064)), ('skirt', A.vay, dict(c=c, dai=.24, eo=.062, hong=.066, loe=.080, nep=1)),
                      ('skirt', P.lamellar, dict(c='#7a5a42', lace='#b5483a', rows=5, chest=.076, hip=.074, lo=-.12)), ('collar', P.muffler, dict(c='#b9a273', wraps=1, tail=0, w=.050)), ('hair', M.khan_chit, dict(c='#8b4a38', bui=True, x=.30)), ('face', P.moustache, dict(c='#1f1a1b', w=.9)),
                      *hai_tay(P.shoulder_guard, c='#7a5a42', lace='#b5483a')])


@asset('HC-CHR-050', 'Người đàn bà nước Sở: khăn trùm thấp, tay trái cầm kim', era='CQ', base='HC-MOT-011',
       basis='tơ lụa và tượng gỗ mộ Sở (Mã Sơn): áo dài vạt chéo viền bản lớn; khăn vải trùm thấp của người đi trốn')
def ba_so():
    c = '#5d6b72'
    return dict(build=ng(NU, h=.84, head=.122, neck=.034, torso=.246, shoulder=.044, hip=.046, hunch=13, arm_w=.022, leg_w=.028, hand=.021, age=.7, jaw=.56, wide=.88, eye=.98, nose=1.1), skin='#dbab7e', sleeve=c, trouser='#4a4a4c', shoe='#33302f', hair_c='#57504c', gait='HC-MOT-018', hn='open',
                wear=[('back', A.dat_tay, dict(side='f', x=.110, y=-.090, form='point')), ('back', A.dat_tay, dict(side='n', x=.075, y=-.165)), *giao_linh(c, '#a9543f', dai=.43, eo=.042, nguc=.048, hong=.052, loe=.092, that='ban', lung='#a9543f', bung=.048, co=.026, vien_ta='#a9543f'),
                      ('hair', P.cap_hair, dict(c='#57504c')), ('hat', P.wrapped_face, dict(c='#84776a', peak=1.18, open_lat=30, chin=-66, tails=True, drape=.12, wide=1.18, edge='#5b5048')), ('hat', D.kim_chi, dict(side='f'))])


# ================================================================ CQ-04: dân phu đào kênh, quan đo đất
def _dao_kenh(k):
    toc = '#1f1a1b'
    if k == 0:      # trai tráng cởi trần vác cuốc gỗ
        da = '#a86f43'
        return dict(build=ng(NAM, h=1.02, shoulder=.092, neck=.034, arm_w=.040, leg_w=.041, hand=.030, foot=.090), skin=da, sleeve=DA(da), trouser=DA(da), hem=.85, shoe_type='bare', hair_c=toc, gait='HC-MOT-025',
                    wear=[('back', A.dat_tay, dict(side='n', x=.080, y=-.030)), *hai_quan('#6b5d46', b=.98, w0=1.45, w1=1.55, xan=True), ('trunk', A.than_tran, dict(c=DA(da), nguc=.074, eo=.056, hong=.052)), ('skirt', A.vay, dict(c='#6b5d46', dai=.07, eo=.054, hong=.056, loe=.056, nep=0)), ('skirt', P.belt, dict(c='#c2a468', u=.10, w=.024, half=.056, knot=True)),
                          ('hair', M.bui_lech, dict(c=toc, buoc='#c2a468')), ('hat', _cuoc, {})])
    if k == 1:      # ông lão lưng gập đôi xách giỏ đất
        da = '#9c6a44'
        return dict(build=ng(ONG, h=.90, hunch=34, neck=.040, foot=.088), skin=da, sleeve='#8a7d5e', sleeve_len=.5, trouser=DA(da), shoe_type='bare', hair_c='#cfc8ba', gait='HC-MOT-019',
                    wear=[('far_leg', A.quan, dict(side='f', c='#5e533f', b=1.1, w0=1.4, w1=1.4)), ('near_leg', A.quan, dict(side='n', c='#5e533f', b=1.2, w0=1.4, w1=1.4)), *ao_ngan('#8a7d5e', '#4f4636', dai=.10, lung='#c2a468', co='cheo'), ('hair', M.khan_chit, dict(c='#8a7d5e', bui=False)), ('face', P.wisp_beard, dict(c='#cfc8ba', length=1.15, n=4, w=.26)), ('near_arm', D.xo, dict(c='#a98748', chat='#6b4f36', w=.12, h=.08))])
    da = '#c08254'  # đứa trẻ đội thúng đất
    return dict(build=be(10, foot=.098), skin=da, sleeve='#a08d62', sleeve_len=.45, trouser=DA(da), shoe_type='bare', hair_c=toc, gait='HC-MOT-022',
                wear=[('back', A.dat_tay, dict(side='f', x=.115, y=.215, form='open')), *hai_quan('#6b5d46', b=1.15, w0=1.4, w1=1.6), *ao_ngan('#a08d62', None, dai=.09, nguc=.058, eo=.056, hong=.058, loe=.062, lung='#5a4a34'), ('hair', P.shaggy, dict(c=toc)), ('hat', _thung_dau, dict(chat='#6b4f36'))])


def _cuoc(g, S):
    """Cuốc gỗ vác vai, lưỡi gỗ bịt sắt chĩa sau lưng."""
    h = S.pts['ha_n']
    s = S.pts['sh_n']
    u = (s[0] - S.f * S.h * .02 - h[0], s[1] - S.h * .040 - h[1])
    d = (u[0] ** 2 + u[1] ** 2) ** .5 or 1.
    u = u[0] / d, u[1] / d
    if (u[0] * S.f) > -.25:
        u = -S.f * .80, -.60
    a, b = (h[0] - u[0] * S.h * .10, h[1] - u[1] * S.h * .10), (h[0] + u[0] * S.h * .42, h[1] + u[1] * S.h * .42)
    D.day(g, S, [a, b], .018, '#9a7442')
    n = -u[1] * S.f, u[0] * S.f
    at = lambda x, y: (b[0] + u[0] * x * S.h + n[0] * y * S.h, b[1] + u[1] * x * S.h + n[1] * y * S.h)
    g.poly([at(-.022, -.014), at(.026, -.014), at(.032, .100), at(-.032, .100)], '#7d6040')
    g.poly([at(-.030, .080), at(.032, .080), at(.034, .114), at(-.034, .114)], '#5d6064', width=g.width * .8)


def _thung_dau(g, S, chat=None, c='#b08a50'):
    """Thúng đội trên đầu, có vòng rế vải."""
    p = S.skull(0, 1.04)
    q = A.khung(S, *p)
    r = S.r / S.h
    g.ellipse(*q(0, -.004), S.r * .60, S.r * .16, '#8b5a4a')
    D.thung_tre(g, S, lambda x, y: q(x, y - .085), c=c, w=r * 2.5, h=.082, day_=chat)


@asset('HC-CHR-051', 'Dân phu đào kênh đủ ba lứa tuổi, chân trần', era='CQ', base='HC-MOT-001',
       basis='công trình thủy lợi thời Tần (kênh Trịnh Quốc, Đô Giang Yển): người cởi trần, quần xắn trên gối, cuốc gỗ bịt sắt, thúng đất')
def dao_kenh(kieu=0):
    return bo('HC-CHR-051', _dao_kenh, 3, kieu)


@asset('HC-CHR-052', 'Quan đo đất: áo sạch, mũ sa nhỏ, thước dài', era='CQ', base='HC-MOT-002',
       basis='quan lại nhỏ thời Tần: áo dài giao lĩnh thẳng nếp, mũ quan nhỏ có quai, thước gỗ khắc khía')
def quan_do():
    c = '#dcd3bd'
    return dict(build=ng(NAM, h=1.03, head=.108, neck=.056, shoulder=.060, torso=.282, arm_w=.027, leg_w=.032, hand=.020, jaw=.60, long=1.12, wide=.88, nose=1.25, brow_w=.8, lip=.8), skin='#eac59c', sleeve=c, trouser='#c4b99e', shoe='#26232a', hair_c='#1f1a1b', gait='HC-MOT-024', hn='hold',
                wear=[('back', A.dat_tay, dict(side='n', x=.135, y=-.085)), ('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.12, lining='#3f5a6b')), *giao_linh(c, '#3f5a6b', lung='#3f5a6b', dai=.45, eo=.046, nguc=.054, hong=.054, loe=.088, that='ban', bung=.052, co=.026, vien_ta='#3f5a6b'),
                      ('hair', P.cap_hair, dict(c='#1f1a1b', line=54)), ('hat', P.official_cap, dict(c='#23212a', trim='#3f5a6b', h=.24)), ('face', M.ria, dict(c='#1f1a1b', w=.9, day=.07)), ('face', P.wisp_beard, dict(c='#1f1a1b', length=.5, n=1, w=.16)), ('hat', D.thuoc, dict(dai=.60, goc=-72)),
                      ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.12, lining='#3f5a6b'))])


# ================================================================ CQ-05: Hàm Dương
@asset('HC-CHR-053', 'Người chép thư thuê: bàn gỗ đeo ngực, bút cài tai', era='CQ', base='HC-MOT-011',
       basis='nghề chép thuê thời Tần: thẻ tre, bút lông cán tre, nghiên nhỏ; bàn đeo cổ là suy đoán theo kịch bản, không phải hiện vật')
def chep_thue():
    c = '#7d8a78'
    return dict(build=ng(NAM, h=1.01, head=.113, neck=.054, shoulder=.048, torso=.264, arm_w=.023, leg_w=.027, hand=.022, jaw=.54, long=1.10, wide=.88, eye=1.12, nose=1.2, brow_w=.9), skin='#e6bb8d', sleeve=c, trouser='#5a5548', shoe='#4a3f30', hair_c='#1d191b', gait='HC-MOT-017', hn='hold',
                wear=[('back', A.dat_tay, dict(side='n', x=.135, y=-.130)), ('back', A.dat_tay, dict(side='f', x=.150, y=-.185, form='flat')), *giao_linh(c, '#3e463c', dai=.36, eo=.042, nguc=.048, hong=.050, loe=.074, bung=.046), ('skirt', A.vat_truoc, dict(c='#3e463c', dai=.18, q0=.55, q1=.70)),
                      ('hair', M.bui_lech, dict(c='#1d191b', x=.04, y=1.24, r=.27, buoc='#3e463c')), ('hat', M.cai_tai, dict(c='#c9a86a', ngoi='#1d191b')), ('hat', D.ban_deo, {}), ('face', P.wisp_beard, dict(c='#1d191b', length=.28, n=2, w=.12))])


def _mon_khach(k):
    h = (1.02, .90, 1.08, .96, .99, .93, 1.04, .88)[k]
    b = (ng(NAM, h=h, belly=.0), ng(NAM, h=h, neck=.020, shoulder=.084, belly=.036, jaw=.95, wide=1.06, head=.122), ng(NAM, h=h, neck=.066, shoulder=.050, jaw=.52, long=1.14, wide=.86, arm_w=.024, leg_w=.028, nose=1.5), ng(ONG, h=h, hunch=14),
         ng(NAM, h=h, hunch=-6, shoulder=.080, jaw=.86), ng(NAM, h=h, neck=.050, head=.124, eye=1.2, jaw=.66, nose=.8), ng(ONG, h=h, hunch=4, long=1.14, neck=.058), ng(NAM, h=h, head=.128, neck=.030, shoulder=.062, belly=.018, nose=1.4, jaw=.80))[k]
    ao, vien = ('#6e4a56', '#8a7a4a', '#4d6472', '#7a7466', '#94503c', '#a99a72', '#54604e', '#62567a')[k], ('#d9c79a', '#4a3a2a', '#d6c8a4', '#3f3a34', '#2f2a2c', '#5b6f66', '#c9b483', '#d0b27a')[k]
    toc = ('#1f1a1b', '#2a211e', '#1f1a1b', '#d3cdc0', '#241d1c', '#1f1a1b', '#bdb6a8', '#2a211e')[k]
    mu = ([('hat', M.mu_cao, dict(cao=1.35, dai=vien))], [('hat', M.mu_cao, dict(cao=.80, w=.70, dai='#7d3b2f'))], [('hat', M.mu_cao, dict(cao=1.52, w=.40, dai='#3f5a6b', nga=-6))], [('hat', M.mu_cao, dict(cao=1.05, w=.55, dai='#4a3a2a', nga=10))],
          [('hat', P.official_cap, dict(c='#23201f', trim=vien, h=.34))], [('hair', P.cap_hair, dict(c=toc)), ('hat', P.soft_cap, dict(c='#5b6f66'))], [('hat', M.mu_cao, dict(cao=1.5, w=.60, c='#3a3140', dai='#c9b483', nga=-3))], [('hat', M.mu_cao, dict(cao=.95, w=.44, dai='#d0b27a', nga=-18))])[k]
    rau = ([('face', M.ria, dict(c=toc))], [('face', P.beard, dict(c=toc, length=.42, w=.8))], [('face', P.wisp_beard, dict(c=toc, n=3, length=.9))], [('face', P.beard, dict(c=toc, length=1.1, w=.46))], [('face', P.moustache, dict(c=toc, w=1.1, droop=.6)), ('face', P.wisp_beard, dict(c=toc, n=1, length=.5, w=.1))], [], [('face', P.beard, dict(c=toc, length=.75, w=.62))], [('face', P.moustache, dict(c=toc, w=1.0))])[k]
    tay = ([dict(side='n', x=.175, y=.060, form='point')], [dict(side='n', x=.10, y=-.17), dict(side='f', x=.13, y=-.16)], [dict(side='f', x=.150, y=.185, form='open')], [dict(side='n', x=.08, y=-.14)], [dict(side='n', x=.01, y=-.175, form='fist'), dict(side='f', x=.165, y=.02, form='open')],
           [dict(side='n', x=.14, y=-.02, form='flat'), dict(side='f', x=.16, y=.0, form='flat')], [dict(side='n', x=.170, y=.030, form='point')], [dict(side='n', x=.185, y=.020, form='open'), dict(side='f', x=.17, y=.07, form='open')])[k]
    return dict(build=b, skin=('#e6bb8d', '#d8a674', '#eac59c', '#d3a075', '#cf9a6c', '#efcba2', '#dcb088', '#e0b082')[k], sleeve=ao, trouser='#4d4438', shoe='#2a2628', hair_c=toc, gait='HC-MOT-024',
                wear=[*[('back', A.dat_tay, t) for t in tay], ('far_arm', P.wide_sleeve, dict(side='f', c=ao, drop=.17, lining=vien)), *giao_linh(ao, vien, lung=vien, dai=(.44, .40, .45, .42, .38, .43, .45, .36)[k], nguc=(.058, .072, .050, .056, .066, .056, .056, .064)[k], eo=(.050, .072, .042, .052, .056, .050, .050, .062)[k], hong=(.056, .076, .050, .056, .058, .056, .056, .066)[k], loe=(.095, .100, .084, .088, .100, .092, .096, .094)[k], that='ban', co=.026, vien_ta=vien),
                      *mu, *rau, ('near_arm', P.wide_sleeve, dict(side='n', c=ao, drop=.17, lining=vien))])


@asset('HC-CHR-054', 'Môn khách mũ cao, bộ 8 dáng đang cãi nhau', era='CQ', base='HC-MOT-016',
       basis='kẻ sĩ và môn khách nhà Lã Bất Vi: áo dài thụng tay rộng, mũ cao (tranh lụa Trần Gia Đại Sơn, Mã Vương Đôi); mỗi người một tư thế tay')
def mon_khach(kieu=0):
    return bo('HC-CHR-054', _mon_khach, 8, kieu)


def _cho(k):
    toc = '#1f1a1b'
    rau_ = lambda g, S, q: D.thung_tre(g, S, q, w=.17, h=.09, day_='#7f9a4e')
    dua = lambda g, S, q: D.thung_tre(g, S, q, w=.17, h=.09, day_='#d9a24a')
    if k == 0:      # bà hàng rau gánh hai thúng, khăn đỏ, người tròn
        c = '#6f8a86'
        return dict(build=ng(NU, h=.95, head=.120, neck=.022, shoulder=.072, hip=.064, belly=.026, arm_w=.034, leg_w=.040, hand=.025, jaw=.90, wide=1.06, age=.4, nose=1.1), skin='#d39b6b', blush='#cf7256', sleeve=c, sleeve_len=.6, trouser='#57493c', shoe='#4a3b2b', hair_c='#2f2624', gait='HC-MOT-025',
                    wear=[('back', A.dat_tay, dict(side='n', x=.085, y=.015)), ('back', D.don_ganh, dict(truoc=rau_, cuoi=dua)), *giao_linh(c, '#3d4a4a', dai=.30, nguc=.074, eo=.072, hong=.076, loe=.094, that='day', bung=.074), ('skirt', A.tap_de, dict(c='#c9b483', dai=.24, yem=False, hong=.076, loe=.082)),
                          ('hair', P.cap_hair, dict(c='#2f2624')), ('hair', P.kerchief, dict(c='#b0402f', knot='top', puff=.25)), ('collar', D.don_ganh, dict(lop='don'))])
    if k == 1:      # khách mua gầy, tay nải, mũ mềm
        c = '#a3785a'
        return dict(build=ng(NAM, h=1.03, neck=.056, shoulder=.054, jaw=.60, arm_w=.025, leg_w=.030), skin='#e2b588', sleeve=c, trouser='#5b4d40', shoe='#2f2a2a', hair_c=toc, gait='HC-MOT-024',
                    wear=[('back', A.dat_tay, dict(side='f', x=.13, y=-.06, form='open')), *giao_linh(c, '#3c3230', dai=.40, that='ban', lung='#3c3230'), ('hair', P.cap_hair, dict(c=toc)), ('hat', P.soft_cap, dict(c='#3c3230')), ('trunk', P.satchel, dict(c='#c9b483', strap_c='#8a7a5a')), ('face', M.ria, dict(c=toc))])
    if k == 2:      # người bán gà: lồng tre sau lưng
        c = '#8a7650'
        return dict(build=ng(NAM, h=.95, shoulder=.080, hunch=8, jaw=.86), skin='#bd8557', sleeve=c, sleeve_len=.5, trouser=DA('#bd8557'), shoe='#a98748', hair_c=toc, gait='HC-MOT-025',
                    wear=[('back', _long_ga, {}), *hai_quan('#5b5040', b=1.25, xan=True), *ao_ngan(c, '#3f3628', dai=.12, lung='#3f3628', co='cheo', nguc=.068, eo=.062), ('trunk', D.quai_vai, {}), ('hair', M.khan_chit, dict(c='#c9b483', bui=True)), ('face', P.stubble, {})])
    if k == 3:      # cô gái xách làn
        c = '#c07a62'
        return dict(build=ng(NU, h=.94, neck=.054, shoulder=.048), skin='#efc9a0', blush='#df8f7c', lash=True, sleeve=c, trouser='#6a4a40', shoe='#2f2624', hair_c=toc, gait='HC-MOT-017',
                    wear=[*giao_linh(c, '#e2cf9e', dai=.45, eo=.038, nguc=.046, hong=.050, loe=.098, that='ban', lung='#4d6a5c', bung=.044), ('hair_back', P.long_hair, dict(c=toc, length=2.0, w=.42, tie='#4d6a5c')), ('hair', P.cap_hair, dict(c=toc, part=0.)), ('near_arm', D.xo, dict(c='#b98f52', w=.13, h=.075, quai=.060, chat='#c9563c', dai='#7a5a30'))])
    if k == 4:      # ông già bán que đường, cắm bó rơm
        c = '#6d6a58'
        return dict(build=ng(ONG, h=.90, hunch=12), skin='#cd9a70', sleeve=c, trouser='#4d4638', shoe='#4a3b2b', hair_c='#d3cdc0', gait='HC-MOT-019',
                    wear=[('back', A.dat_tay, dict(side='n', x=.205, y=-.030)), *giao_linh(c, '#c9b483', dai=.28), ('hair_back', P.bun, dict(c='#d3cdc0', x=-.1, y=1.18, r=.26)), ('hair', P.bald_fringe, dict(c='#d3cdc0')), ('face', P.beard, dict(c='#d3cdc0', length=.6)), ('hat', _que_duong, {})])
    c = '#8f8a5a'   # thằng bé chạy hàng ôm chồng bánh
    return dict(build=be(9), skin='#e2b080', blush='#d98060', sleeve=c, sleeve_len=.55, trouser='#5b5040', shoe='#4a3b2b', hair_c=toc, gait='HC-MOT-022',
                wear=[('back', A.dat_tay, dict(side='n', x=.135, y=-.030, form='flat')), ('back', A.dat_tay, dict(side='f', x=.140, y=-.025, form='flat')), *ao_ngan(c, '#4a4030', dai=.13, nguc=.060, eo=.058, hong=.060, loe=.066, lung='#a8453a', co='cheo'), ('hair', P.cap_hair, dict(c=toc, fringe=.6)), ('hair', P.tufts, dict(c=toc)), ('hat', _chong_banh, {})])


def _long_ga(g, S):
    from ...core.draw import shade, smooth_path
    q = A.khung(S, *S.trunk(.92, -.062))
    g.path(smooth_path([q(-.020, -.030), q(-.120, -.030), q(-.185, .060), q(-.185, .190), q(-.150, .225), q(-.020, .225), q(.004, .190), q(.004, .040)], True), '#6b5636')
    for x, y, cc in ((-.060, .080, '#c9703f'), (-.120, .130, '#e2d3b0')):
        g.path(smooth_path([q(x - .040, y + .010), q(x - .020, y - .026), q(x + .020, y - .020), q(x + .036, y - .044), q(x + .044, y - .020), q(x + .028, y + .036), q(x - .020, y + .040)], True), cc)
        g.ellipse(*q(x + .040, y - .046), S.h * .008, S.h * .008, '#b5372f', outline=False)
    for i in range(6):
        x = -.012 - .032 * i
        g.curve([q(x, -.026), q(x - .006, .10), q(x + .002, .222)], g.width * 1.3, '#c2a05c')
    for y in (.040, .130, .222):
        g.curve([q(.006, y), q(-.09, y + .010), q(-.188, y)], g.width * 1.5, '#b98f52')


def _que_duong(g, S):
    """Cây sào quấn rơm cắm que quả ngào."""
    def ve(g, S, p, u):
        at = lambda a, b: (p[0] + u[0] * a * S.h - u[1] * b * S.h, p[1] + u[1] * a * S.h + u[0] * b * S.h)
        g.limb([at(-.14, 0), at(-.07, 0), at(.0, 0)], S.h * .070, S.h * .060, '#d0ae62')
        for i, (a, b) in enumerate(((-.12, .06), (-.08, -.06), (-.05, .055), (-.02, -.050), (.0, .02), (-.13, -.055))):
            q = at(a, b * .4), at(a + .035, b * 1.25)
            g.line(q, g.width * 1.2, '#8a6a3c')
            for k in (0, .35, .7):
                g.ellipse(q[1][0] + (q[0][0] - q[1][0]) * k, q[1][1] + (q[0][1] - q[1][1]) * k, S.h * .010, S.h * .010, '#b0342c', width=g.width * .5)
    D.gay(g, S, 'n', '#9a7442', tren=.36, dau=ve)


def _chong_banh(g, S):
    a, b = S.pts['ha_n'], S.pts['ha_f']
    q = A.khung(S, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    g.poly([q(-.070, .000), q(.080, .000), q(.080, -.014), q(-.070, -.014)], '#9a7442')
    for i in range(4):
        g.ellipse(*q(.005 + .006 * (i % 2), -.026 - .024 * i), S.h * (.060 - .006 * i), S.h * .017, ('#d9b478', '#cfa566')[i % 2])


@asset('HC-CHR-055', 'Người chợ Hàm Dương: gánh hàng, khách mua, bán gà, xách làn, que ngào, chạy bánh (6 dáng)', era='CQ', base='HC-MOT-016',
       basis='chợ thành Hàm Dương thời Lã thị Xuân Thu: đòn gánh, lồng tre, làn đan, áo giao lĩnh vải nhuộm thường')
def cho(kieu=0):
    return bo('HC-CHR-055', _cho, 6, kieu)


# ================================================================ CQ-06: viên lại chép án, hai lính, quan huyện
@asset('HC-CHR-056', 'Viên lại chép án: lưng thẳng quá mức, chùm thẻ và túi mực bên hông', era='CQ', base='HC-MOT-002',
       basis='mộ viên lại Hỉ ở Thụy Hổ Địa: thẻ tre, dao cạo chữ, bút, nghiên; áo tay hẹp, mũ lại nhỏ')
def chep_an():
    c = '#4c4a5e'
    return dict(build=ng(NAM, h=.90, head=.122, neck=.056, torso=.276, thigh=.216, shin=.212, shoulder=.056, hunch=-7, arm_w=.024, leg_w=.030, hand=.020, jaw=.58, eye=1.14, nose=.85, brow_w=1.0), skin='#eec69c', sleeve=c, cuff=1.0, trouser='#38343c', shoe='#242028', hair_c='#1b1719', gait='HC-MOT-024',
                wear=[*giao_linh(c, '#cfc09a', lung='#7d3b2f', dai=.33, eo=.044, nguc=.052, hong=.052, loe=.068, that='khoa', bung=.050, co=.018), ('hair', P.cap_hair, dict(c='#1b1719', line=56)), ('hat', M.mu_cao, dict(cao=.52, w=.62, c='#26232a', dai='#7d3b2f', y=.68)),
                      ('hat', D.the_hong, dict(u=.10, v=-.040, n=5, h=.14, tui='#2f2a30'))])


def _bun(g, S, muc=.50, c='#7a5b3c'):
    """Bùn khô bám từ giữa cẳng xuống giày, mép trên loang."""
    from ...core.draw import lerp, shade
    for s in 'fn':
        k, a, t = S.pts['kn_' + s], S.pts['an_' + s], S.pts['to_' + s]
        cc = shade(c, -.16) if s == 'f' else c
        w = S.b['leg_w'] * S.h * .62
        d = ((a[0] - k[0]) ** 2 + (a[1] - k[1]) ** 2) ** .5 or 1.
        ux, uy = (a[0] - k[0]) / d, (a[1] - k[1]) / d
        at = lambda q, v: (k[0] + ux * d * q - uy * v * w, k[1] + uy * d * q + ux * v * w)
        g.poly([at(muc + .10, -1), at(muc - .02, -.45), at(muc + .12, 0), at(muc - .06, .5), at(muc + .06, 1), at(1.02, 1.05), at(1.02, -1.05)], cc, smooth=True, width=g.width * .7)
        if g.detail > .2:
            for q, v, r in ((.16, .3, .008), (.32, -.4, .010)):
                g.ellipse(*at(q, v), S.h * r, S.h * r * .8, cc, outline=False, shade_k=0)
            g.line([(lerp(a[0], t[0], .1), lerp(a[1], t[1], .3)), (lerp(a[0], t[0], .8), lerp(a[1], t[1], .7))], S.h * .012, cc)


def _hai_linh(k):
    if k:           # Sài: ngang, cổ ngắn
        c = '#6b6148'
        return dict(build=ng(NAM, h=.90, head=.128, neck=.010, torso=.280, thigh=.206, shin=.204, shoulder=.108, hip=.060, arm_w=.043, leg_w=.046, hand=.032, foot=.092, jaw=1.02, wide=1.08, long=.98, belly=.016, brow_w=1.7, nose=1.3), skin='#b67c50', sleeve=c, trouser='#5b4f3e', shoe='#6b5238', hair_c='#1f1a1b', gait='HC-MOT-025',
                    wear=[*ao_ngan(c, '#8b4a38', dai=.20, nguc=.092, eo=.082, hong=.080, loe=.098, lung='#3a2e24', co='cheo', bung=.084), ('skirt', P.lamellar, dict(c='#5f4632', lace='#a89468', rows=3, chest=.092, hip=.090, lo=.06, shoulder=False)), ('near_leg', _bun, {}), ('hair', M.khan_chit, dict(c='#8b4a38', bui=True)), ('face', P.stubble, dict(c='#1f1a1b', a=.45))])
    c = '#74785a'   # Mộc: cao, vai lệch
    return dict(build=ng(NAM, h=1.10, head=.100, neck=.072, torso=.262, thigh=.256, shin=.252, shoulder=.060, tilt=.020, arm_w=.025, leg_w=.029, hand=.024, foot=.082, upper=.166, fore=.160, jaw=.56, long=1.14, wide=.86, eye=.9, nose=1.5, brow_w=.9), skin='#c99266', sleeve=c, sleeve_len=.86, trouser='#5b5444', shoe='#6b5238', hair_c='#1f1a1b', gait='HC-MOT-018',
                wear=[*ao_ngan(c, '#4a4232', dai=.20, nguc=.054, eo=.046, hong=.050, loe=.070, lung='#4a4232', co='cheo', bung=.050), ('skirt', P.strap, dict(c='#5f4632', w=.016)), ('near_leg', _bun, {}), ('hair', M.bui_lech, dict(c='#1f1a1b', x=.34, y=1.10, r=.26)), ('face', P.wisp_beard, dict(c='#1f1a1b', n=2, length=.4, w=.14))])


@asset('HC-CHR-057', 'Hai người lính Tần lấm bùn: một cao vai lệch (dáng 0), một ngang cổ ngắn (dáng 1)', era='CQ', base='HC-MOT-001',
       basis='án tranh công trong Phong chẩn thức: hai lính thường ra khỏi mương, áo vải, một người còn nửa tấm giáp da; không vũ khí')
def hai_linh(kieu=0):
    return bo('HC-CHR-057', _hai_linh, 2, kieu)


@asset('HC-CHR-058', 'Quan huyện béo chân đau, ghế đẩu thấp xách theo', era='CQ', base='HC-MOT-004',
       basis='quan huyện thời Tần: áo dài màu sẫm, đai có móc, mũ quan; ghế thấp và chân quấn vải là chi tiết hài của kịch bản')
def quan_huyen():
    c = '#5a3f4a'
    return dict(build=ng(NAM, h=.94, head=.130, neck=.008, torso=.292, thigh=.200, shin=.196, shoulder=.086, hip=.076, belly=.058, arm_w=.036, leg_w=.044, hand=.025, foot=.082, jaw=1.08, wide=1.12, long=.96, eye=.86, nose=1.2, brow_w=1.1, age=.4), skin='#e0ac80', blush='#d07a5c', sleeve=c, trouser='#3c3136', shoe='#26222a', hair_c='#2f2828', gait='HC-MOT-020',
                wear=[('near_leg', A.quan_chan, dict(c='#d9cba6')), *giao_linh(c, '#c9a65a', lung='#23202a', dai=.37, nguc=.082, eo=.080, hong=.086, loe=.108, that='khoa', bung=.084, co=.026, vien_ta='#c9a65a'), ('hat', P.official_cap, dict(c='#23201f', trim='#c9a65a', h=.26)), ('face', P.moustache, dict(c='#2f2828', w=1.0, droop=.5)), ('face', P.wisp_beard, dict(c='#2f2828', length=.36, n=1, w=.1)),
                      ('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.10, lining='#c9a65a')), ('hat', P.cane, dict(length=.50, c='#3a2a20')), ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.10, lining='#c9a65a')), ('back', _ghe_lung, {})])


def _ghe_lung(g, S):
    """Ghế đẩu thấp buộc sau lưng; ngồi xuống thì nằm dưới mông."""
    from ...core.draw import lerp, shade
    k = D.ngoi(S)
    a, b = S.trunk(.30, -.120), S.pts['pelvis']
    x, y = lerp(a[0], b[0], k), lerp(a[1], min(b[1] + S.h * .050, S.y - S.h * .05), k)
    c = '#8a5f38'
    with g.at(x, y, rot=lerp(-96 * S.f, 0, k)):
        h = S.h
        for s in (-1, 1):
            g.limb([(s * .058 * h, 0), (s * .066 * h, .035 * h), (s * .074 * h, .072 * h)], h * .020, h * .018, shade(c, -.15))
        g.rect(-.088 * h, -.014 * h, .176 * h, .028 * h, c, r=3)


# ================================================================ CQ-07: người gác cổng, ông lão, đoàn thợ
@asset('HC-CHR-059', 'Người gác cổng: mũ lệch, ôm bó phù gỗ', era='CQ', base='HC-MOT-011',
       basis='lính giữ cửa thành thời Mặc Tử: áo ngắn chần, mũ da mềm buộc quai, phù gỗ chẻ đôi để đối chiếu')
def gac_cong():
    c = '#7c6a4a'
    return dict(build=ng(NAM, h=.90, head=.124, neck=.024, torso=.294, thigh=.196, shin=.192, shoulder=.074, hunch=12, arm_w=.033, leg_w=.040, hand=.027, jaw=.84, wide=1.02, belly=.020, eye=.98, nose=1.3, age=.4), skin='#cf9768', sleeve=c, trouser='#54493a', shoe='#3a3028', hair_c='#3a322e', gait='HC-MOT-018',
                wear=[('back', A.dat_tay, dict(side='n', x=.110, y=-.135)), ('back', A.dat_tay, dict(side='f', x=.095, y=-.170)), *[(f'{t}_leg', P.leg_wrap, dict(side=t[0], c='#9a8a68', a=1.2)) for t in ('far', 'near')], *ao_ngan(c, '#3f3428', dai=.19, nguc=.074, eo=.072, hong=.072, loe=.084, lung='#7d3b2f', co='cheo', bung=.074),
                      ('trunk', P.quilt, dict(c=c)), ('hair', P.cap_hair, dict(c='#3a322e')), ('hat', P.leather_cap, dict(c='#5f4028', tilt=-24, flap=True)), ('face', P.moustache, dict(c='#3a322e', w=1., droop=.4)), ('hat', D.om_bo, dict(ve=_phu))])


def _phu(g, S, q):
    """Bó phù gỗ: những thẻ to chẻ đôi, răng cưa ở mép."""
    from ...core.draw import lerp, shade
    r = lambda x, y: q(x, y - .085)
    for i in range(4):
        x = lerp(-.050, .050, i / 3)
        L = .165 + .016 * (i % 2)
        c = shade('#c0935a', -.08 * (i % 2))
        g.poly([r(x - .017, -.012 * (i % 2)), r(x + .017, -.012 * (i % 2)), *[r(x + (.017 if j % 2 else .008), L * (j + 1) / 7) for j in range(6)], r(x - .017, L)], c, width=g.width * .8)
    for y in (.050, .120):
        D.day(g, S, [r(-.072, y), r(.072, y)], .010, '#7d3b2f')


@asset('HC-CHR-060', 'Ông lão chân quấn vải, thắt lưng bằng dây rơm', era='CQ', base='HC-MOT-001',
       basis='Mặc Tử đi bộ mười ngày, xé áo quấn chân (Mặc Tử, Công Thâu): áo cộc vải thô sờn, dây rơm, không trang sức')
def ong_lao_quan_chan():
    c = '#5f5444'
    da = '#8f5f3c'
    return dict(build=ng(ONG, h=1.0, head=.106, neck=.060, torso=.262, thigh=.240, shin=.240, shoulder=.060, hunch=7, arm_w=.024, leg_w=.027, hand=.025, jaw=.62, long=1.14, wide=.86, eye=.98, nose=1.3, brow_w=1.6), skin=da, sleeve=c, sleeve_len=.74, trouser='#4a4236', hem=.9, shoe=da, shoe_type='bare', hair_c='#8f887c', gait='HC-MOT-017',
                wear=[*[(f'{t}_leg', A.quan_chan, dict(side=t[0])) for t in ('far', 'near')], *ao_ngan(c, '#3a332a', dai=.20, nguc=.052, eo=.046, hong=.050, loe=.066, co='cheo'), ('skirt', _day_rom, {}), ('trunk', P.patch, dict(c='#7a6d56', u=.62, v=-.022, s=.020)), ('skirt', P.patch, dict(c='#7d705a', u=-.10, v=.020, s=.024)),
                      ('hair_back', P.bun, dict(c='#8f887c', x=-.10, y=1.20, r=.26)), ('hair', P.cap_hair, dict(c='#8f887c', line=58)), ('face', P.beard, dict(c='#8f887c', length=.62, w=.58)), ('back', _tay_nai, {})])


def _day_rom(g, S, c='#d0ae62'):
    """Thắt lưng bện rơm, đầu rơm xơ."""
    from ...core.draw import shade
    k = A.quay(S)
    a, b = S.trunk(.12, -.058 * k), S.trunk(.12, .058 * k + S.b['belly'] * .8)
    D.day(g, S, [a, b], .026, c)
    if g.detail > .25:
        for i in range(7):
            q = (i + .5) / 7
            x, y = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
            g.line([(x - S.h * .007, y - S.h * .010), (x + S.h * .007, y + S.h * .010)], g.width * .6, shade(c, -.42))
    q = A.khung(S, *S.trunk(.12, .026))
    for dx in (-.026, -.010, .006, .022):
        g.line([q(0, 0), q(dx, .070 + .012 * abs(dx) * 40 % .02)], g.width * 1.9, shade(c, -.10))
    g.ellipse(*q(0, .004), S.h * .018, S.h * .016, c, width=g.width * .8)


def _tay_nai(g, S, c='#a39474'):
    """Tay nải vải vắt sau vai."""
    from ...core.draw import shade, smooth_path
    q = A.khung(S, *S.trunk(.80, -.066))
    g.path(smooth_path([q(.02, -.050), q(-.040, -.030), q(-.092, .030), q(-.084, .100), q(-.030, .116), q(.020, .070)], True), c)
    if g.detail > .3:
        g.curve([q(-.050, .000), q(-.060, .050), q(-.036, .092)], g.width * .6, shade(c, -.4))


def _tho_mac(k):
    c = ('#6f6650', '#7d6f58', '#5d6152', '#85755a', '#6a5a4a', '#77705c')[k]
    da = ('#b98052', '#9f6b43', '#cb9566', '#ae764a', '#d3a075', '#8f5f3c')[k]
    b = (ng(NAM, h=1.0, shoulder=.078), ng(NAM, h=1.09, neck=.062, shoulder=.058, arm_w=.025, leg_w=.029, head=.102, jaw=.6, long=1.12), ng(NU, h=.92, shoulder=.064, jaw=.74), ng(NAM, h=.88, head=.126, neck=.014, shoulder=.100, arm_w=.042, leg_w=.045, jaw=1., belly=.014), ng(ONG, h=.92, hunch=13), be(13, shoulder=.060))[k]
    do = ([('back', A.dat_tay, dict(side='n', x=.03, y=.050)), ('collar', D.khuc_go, dict(nua=.30))], [('back', A.dat_tay, dict(side='n', x=.205, y=-.030)), ('hat', D.gay, dict(tren=.36, c='#b08a50'))], [('back', D.gui, dict(w=.15, h=.20, chat='#8a6a42', cao=.09))],
          [('trunk', P.rope_coil, dict(r=.105)), ('near_arm', D.xo, dict(c='#8a6a42'))], [('back', A.dat_tay, dict(side='n', x=.115, y=-.105)), ('hat', D.thuoc, dict(dai=.46, goc=-62))], [('back', D.bao_lung, dict(w=.13, h=.17, c='#9a8a68'))])[k]
    dau = ([('hair', M.bui_lech, dict(c='#1f1a1b', buoc='#c2a468'))], [('hair', P.cap_hair, dict(c='#1f1a1b')), ('hat', M.non, dict(c='#c2a468', w=1.55, h=.55))], [('hair', M.khan_chit, dict(c='#8a7a5c', bui=True))], [('hair', P.cap_hair, dict(c='#2a211e', line=62)), ('hair', P.headband, dict(c='#c9b483')), ('face', P.beard, dict(c='#2a211e', length=.26, w=.85))],
           [('hair_back', P.bun, dict(c='#c9c2b4', x=-.1, y=1.2, r=.24)), ('hair', P.cap_hair, dict(c='#c9c2b4', line=60)), ('face', P.beard, dict(c='#c9c2b4', length=.5))], [('hair', P.shaggy, dict(c='#1f1a1b'))])[k]
    than = ao_ngan(c, '#4a4234', dai=(.15, .13, .22, .12, .19, .15)[k], nguc=(.068, .052, .056, .086, .058, .058)[k], eo=(.060, .046, .052, .076, .056, .054)[k], hong=(.060, .050, .056, .074, .058, .056)[k], lung='#c2a468', co='cheo', bung=(.062, .052, .056, .076, .058, .058)[k])
    return dict(build=b, skin=da, sleeve=c, sleeve_len=(.5, .5, .62, .42, .8, .55)[k], trouser=DA(da), shoe_type='bare', hair_c=('#1f1a1b', '#1f1a1b', '#1f1a1b', '#2a211e', '#c9c2b4', '#1f1a1b')[k], gait=('HC-MOT-025', 'HC-MOT-017', 'HC-MOT-025', 'HC-MOT-018', 'HC-MOT-019', 'HC-MOT-022')[k],
                wear=[*[w for w in do if w[0] == 'back'], *hai_quan('#4f4636', b=(1.2, 1.05, 1.5, 1.0, 1.4, 1.1)[k], xan=k % 2 == 0, w0=1.4, w1=1.45), *than, *dau, *[w for w in do if w[0] != 'back']])


@asset('HC-CHR-061', 'Đoàn thợ áo thô chân đất, 6 dáng', era='CQ', base='HC-MOT-016',
       basis='môn đồ Mặc gia: áo vải thô nâu xám, dây rơm, chân đất, mang dụng cụ giữ thành: gỗ, sào, thước, dây; không vũ khí')
def tho_mac(kieu=0):
    return bo('HC-CHR-061', _tho_mac, 6, kieu)


# ================================================================ MED-01: đàn Nam Giao và làng gánh đêm
def _kho(g, S, c='#8a4a36'):
    """Khố vải: quấn hông, vạt trước buông tới nửa đùi."""
    A.vay(g, S, c=c, dai=.045, u=.08, eo=.052, hong=.054, loe=.056, nep=0)
    A.vat_truoc(g, S, c=c, dai=.19, q0=.52, q1=.88, u=.08)


def _day_doi(g, S, c='#e2d3b0'):
    """Dây dọi đeo cổ, quả dọi đồng trước ngực."""
    p = S.trunk(.42, .030)
    g.curve([S.trunk(1.03, -.030), S.trunk(.76, -.008), p], g.width * 1.4, c)
    g.curve([S.trunk(1.03, .038), S.trunk(.78, .040), p], g.width * 1.4, c)
    q = A.khung(S, *p)
    g.poly([q(-.016, 0), q(.016, 0), q(.020, .022), q(0, .062), q(-.020, .022)], '#b98a3a')


@asset('HC-CHR-062', 'Thợ đá Đại Việt: cởi trần đóng khố, khăn đầu rìu', era='MED', base='HC-MOT-001',
       basis='dân phu và thợ thời Hồ (thành Tây Đô, 1397–1402): khố vải, khăn đầu rìu, xăm mình không vẽ vì không rõ kiểu; dây dọi theo kịch bản')
def tho_da():
    da = '#a8703f'
    return dict(build=ng(NAM, h=1.08, head=.102, neck=.046, torso=.268, thigh=.246, shin=.244, shoulder=.094, arm_w=.037, leg_w=.040, hand=.032, foot=.090, jaw=.80, long=1.08, brow_w=1.4), skin=da, sleeve=DA(da), trouser=DA(da), shoe_type='bare', hair_c='#1c1718', gait='HC-MOT-017',
                wear=[('trunk', A.than_tran, dict(c=DA(da), nguc=.076, eo=.052, hong=.050)), ('skirt', _kho, {}), ('collar', _day_doi, {}), ('hair', M.khan_dau_riu, dict(c='#6d3f2c')), ('near_arm', P.arm_ring, dict(side='n', c='#6d3f2c', a=1.62, b=1.86, w=1.25))])


def _ganh_trang(k):
    tr = ('#e4ddcb', '#d9d1bd', '#ece6d6', '#d3cab4', '#e0d8c4', '#cfc7b3', '#e8e1cf', '#dad2bf')[k]
    toc = '#1d1819'
    tieu = lambda g, S, q: _tieu(g, S, q)
    dat = lambda g, S, q: D.thung_tre(g, S, q, w=.145, h=.09, day_='#6b5138')
    kq = [*hai_quan(tr, b=1.35, w0=1.4, w1=1.6)]
    vn = lambda **q: [('hair', P.vietnamese_turban, dict(c=tr, **q))]
    if k == 0:      # bà Ngải: nhỏ, khăn mỏ quạ trắng, gánh tiểu sành
        return dict(build=ng(NU, h=.91, neck=.036, shoulder=.054, tilt=.014, hunch=9, age=.5, jaw=.60), skin='#cf9a6c', sleeve=tr, trouser='#d3cab4', shoe_type='bare', hair_c='#4d4441', gait='HC-MOT-025',
                    wear=[('back', A.dat_tay, dict(side='n', x=.085, y=.015)), ('back', D.don_ganh, dict(truoc=tieu, cuoi=tieu, day_=.24)), *ao_ngan(tr, None, dai=.13, nguc=.052, eo=.050, hong=.056, loe=.064, lung='#b9ae96'), ('skirt', A.vay, dict(c='#cfc7b3', dai=.37, u=.06, loe=.080, hong=.058)), ('hat', P.wrapped_face, dict(c=tr, beak=.9, tails=True)), ('collar', D.don_ganh, dict(lop='don'))])
    if k == 1:      # trai to gánh đất
        return dict(build=ng(NAM, h=.97, shoulder=.090, neck=.030, arm_w=.038, leg_w=.040), skin='#b0754a', sleeve=tr, sleeve_len=.5, trouser=DA('#b0754a'), shoe_type='bare', hair_c=toc, gait='HC-MOT-025',
                    wear=[('back', A.dat_tay, dict(side='n', x=.085, y=.015)), ('back', D.don_ganh, dict(truoc=dat, cuoi=dat, nua=.225)), *kq, *ao_ngan(tr, None, dai=.10, nguc=.076, eo=.064, hong=.062, loe=.066), ('hair', M.khan_dau_riu, dict(c=tr)), ('collar', D.don_ganh, dict(lop='don', nua=.225))])
    if k == 2:      # ông già cầm đuốc tắt, râu, khăn vấn
        return dict(build=ng(ONG, h=.94, hunch=13), skin='#c99366', sleeve=tr, trouser='#cfc7b3', shoe_type='bare', hair_c='#d9d3c7', gait='HC-MOT-019',
                    wear=[('back', A.dat_tay, dict(side='n', x=.215, y=-.030)), *giao_linh(tr, '#b9ae96', dai=.34, that='day', lung='#b9ae96'), *vn(hair='#d9d3c7', tail='#d9d3c7'), ('face', P.beard, dict(c='#d9d3c7', length=.9, w=.44)), ('hat', D.gay, dict(tren=.18, c='#8a6a42'))])
    if k == 3:      # đứa trẻ xách đèn che
        return dict(build=be(9), skin='#dba878', sleeve=tr, sleeve_len=.7, trouser='#cfc7b3', shoe_type='bare', hair_c=toc, gait='HC-MOT-022',
                    wear=[*ao_ngan(tr, None, dai=.15, nguc=.058, eo=.058, hong=.060, loe=.068, lung='#b9ae96'), ('hair', P.tufts, dict(c=toc, tie=tr)), ('hair', P.cap_hair, dict(c=toc, line=58)), ('near_arm', _den_che, {})])
    if k == 4:      # người đàn bà bế con ngủ
        return dict(build=ng(NU, h=.95), skin='#dcab7e', sleeve=tr, trouser='#cfc7b3', shoe_type='bare', hair_c=toc, gait='HC-MOT-025',
                    wear=[('back', A.dat_tay, dict(side='n', x=.115, y=-.150)), ('back', A.dat_tay, dict(side='f', x=.085, y=-.165)), *ao_ngan(tr, None, dai=.12, nguc=.050, eo=.044, hong=.054, loe=.060), ('skirt', A.vay, dict(c='#bfb6a0', dai=.41, u=.06, loe=.090)), *vn(), ('hat', P.bundle, dict(c='#cfc7b3', stripe=None))])
    if k == 5:      # người gùi chum trên lưng, cúi thấp
        return dict(build=ng(NAM, h=.98, hunch=20, shoulder=.078), skin='#a86f43', sleeve=tr, sleeve_len=.4, trouser=DA('#a86f43'), shoe_type='bare', hair_c=toc, gait='HC-MOT-025',
                    wear=[('back', D.gui, dict(w=.17, h=.21, chat=None)), *kq, *ao_ngan(tr, None, dai=.09, lung='#b9ae96'), ('trunk', D.quai_vai, dict(c='#8a6a42')), ('hair_back', P.bun, dict(c=toc, x=-1., y=.1, r=.32)), ('hair', P.cap_hair, dict(c=toc)), ('hair', P.headband, dict(c=tr))])
    if k == 6:      # cô gái cao, nón, tay cầm cành lá xóa dấu chân
        return dict(build=ng(NU, h=.97, neck=.054, shoulder=.050), skin='#e2b486', lash=True, sleeve=tr, trouser='#cfc7b3', shoe_type='bare', hair_c=toc, gait='HC-MOT-023',
                    wear=[*ao_ngan(tr, None, dai=.12, nguc=.048, eo=.042, hong=.052, loe=.058, lung='#a99c82'), ('skirt', A.vay, dict(c='#c9c0aa', dai=.42, u=.06, loe=.088)), ('hair_back', P.long_hair, dict(c=toc, length=2., w=.4, tie=tr)), ('hair', P.cap_hair, dict(c=toc)), ('hat', M.non, dict(c='#d6c79c', w=1.8, h=.7)), ('near_arm', _canh_la, {})])
    return dict(build=ng(BA, h=.82, hunch=28), skin='#c08a5e', sleeve=tr, trouser='#cfc7b3', shoe_type='bare', hair_c='#e2ddd2', gait='HC-MOT-019',      # bà cụ gập lưng chống gậy
                wear=[*ao_ngan(tr, None, dai=.12, nguc=.052, eo=.054, hong=.058, loe=.064), ('skirt', A.vay, dict(c='#bfb6a0', dai=.38, u=.06, loe=.080)), *vn(hair='#e2ddd2', tail='#e2ddd2'), ('hat', P.cane, dict(length=.56, crook=False)), ('back', D.bao_lung, dict(w=.12, h=.14, c='#cfc7b3', top=.96))])


def _tieu(g, S, q, c='#a4583c'):
    """Tiểu sành có nắp, treo dây: hộp thuôn, không để lộ gì bên trong."""
    from ...core.draw import shade, smooth_path
    g.poly([q(-.078, .024), q(.078, .024), q(.066, .100), q(-.066, .100)], c)
    g.path(smooth_path([q(-.088, .028), q(-.060, -.006), q(0, -.018), q(.060, -.006), q(.088, .028)], True), shade(c, .10))
    if g.detail > .35:
        g.line([q(-.068, .062), q(.068, .062)], g.width * .7, shade(c, -.4))


def _den_che(g, S):
    q = D.treo(S, 'n')
    g.line([q(0, 0), q(0, .034)], g.width * 1.6, '#4a3b2b')
    g.poly([q(-.042, .034), q(.042, .034), q(.054, .136), q(-.054, .136)], '#8a6a42')
    g.poly([q(-.018, .052), q(.028, .052), q(.032, .118), q(-.020, .118)], '#f0b85a', width=g.width * .7, shade_k=0)
    D.day(g, S, [q(-.050, .034), q(.050, .034)], .012, '#5b4630')


def _canh_la(g, S, c='#6f8f55'):
    """Cành lá kéo sau gót để xóa dấu chân."""
    from ...core.draw import lerp, shade
    q = D.treo(S, 'n')
    cao = D.tren_san(S, 'n', .30)
    a, b = q(.010, -.03), q(-.130, .29 - cao)
    n, m = 5, 1.35
    vien = []
    for s in (1, -1):
        for i in range(n * 2 + 1):
            k = .26 + .74 * i / (n * 2)
            if s < 0:
                k = 1.26 - k
            r = S.h * (.052 if (i % 2) else .024) * (1. if k < .92 else .5)
            x, y = lerp(a[0], b[0], k), lerp(a[1], b[1], k)
            dx, dy = b[0] - a[0], b[1] - a[1]
            d = (dx * dx + dy * dy) ** .5 or 1.
            vien.append((x - dy / d * r * s * m, y + dx / d * r * s * m))
    g.poly(vien, c)
    D.day(g, S, [a, b], .008, '#6b5636')
    if g.detail > .25:
        for i in range(n):
            k = .34 + .13 * i
            x, y = lerp(a[0], b[0], k), lerp(a[1], b[1], k)
            for s in (-1, 1):
                g.line([(x, y), (x - s * (b[1] - a[1]) * .16 + (b[0] - a[0]) * .06, y + s * (b[0] - a[0]) * .16 + (b[1] - a[1]) * .06)], g.width * .7, shade(c, -.40))


@asset('HC-CHR-063', 'Dân làng gánh trắng ban đêm, 8 dáng', era='MED', base='HC-MOT-010',
       basis='làng Đại Việt cuối Trần đầu Hồ dời mộ trong đêm: áo vải mộc trắng ngà, khăn vấn, khăn mỏ quạ, váy, đòn gánh, tiểu sành có nắp')
def ganh_trang(kieu=0):
    return bo('HC-CHR-063', _ganh_trang, 8, kieu)


# ================================================================ MED-02: nhà nhuộm chàm
@asset('HC-CHR-064', 'Bà chủ nhà nhuộm: tay chàm tới khuỷu, váy đụp thời Trần', era='MED', base='HC-MOT-016',
       basis='đời Trần: áo tứ thân ngắn hoặc áo cánh, yếm, váy đụp (váy kín), khăn vấn; nghề nhuộm chàm vùng Đông Kinh')
def ba_nham():
    c = '#7a5a3e'
    da = '#cf9a6c'
    return dict(build=ng(BA, h=.86, head=.126, neck=.026, torso=.262, shoulder=.066, hip=.062, hunch=6, arm_w=.033, leg_w=.037, hand=.026, jaw=.82, wide=1.0, eye=.92, belly=.016, age=.9), skin=da, sleeve=c, sleeve_len=.44, trouser='#2b2a33', shoe=da, shoe_type='bare', hair_c='#8a8078', gait='HC-MOT-018',
                wear=[('trunk', P.torso, dict(c='#b9402f', chest=.060, waist=.058, hip=.060)), ('trunk', P.front_flaps, dict(c=c, length=.16)), ('trunk', P.open_front, dict(c=c, inner='#b9402f', w=.024)), ('skirt', A.vay, dict(c='#2b3350', dai=.38, u=.09, eo=.060, hong=.066, loe=.094, nep=4, vien='#46568a')), ('skirt', P.sash, dict(c='#4a5f3e', w=.030, half=.064, tail=.18)),
                      ('hair', P.vietnamese_turban, dict(c='#3a2f33', hair='#8a8078', tail='#8a8078')), *hai_tay(A.tay_nhung, c='#33477e', a=1.12), ('near_arm', P.arm_ring, dict(side='n', c='#b9402f', a=.80, b=.92, w=1.3))])


def _noi_long(g, S):
    """Mũ da nỉ rộng quá, tụt nghiêng nhưng vành vẫn trên mày; dây quai lòng thòng."""
    from ...core.draw import shade
    P.chin_strap(g, S, '#5b4630', w=.05)
    with g.at(*S.skull(-.06, .56), rot=S.roll - 14 * S.f):
        r = S.r
        g.poly([(-r * 1.24, r * .02), (-r * 1.12, -r * .66), (-r * .46, -r * 1.02), (r * .46, -r * 1.02), (r * 1.10, -r * .66), (r * 1.24, r * .02)], '#6b4530', smooth=True)
        g.line([(-r * 1.26, 0), (r * 1.26, 0)], r * .18 + g.width, '#2a2024')
        g.line([(-r * 1.26, 0), (r * 1.26, 0)], r * .18, '#a5763f')
        g.limb([(0, -r * .98), (0, -r * 1.10), (0, -r * 1.24)], r * .16, r * .10, '#a5763f')
        if g.detail > .35:
            for q in (-.6, 0, .6):
                g.line([(r * q, -r * .08), (r * q * .8, -r * .92)], g.width * .6, shade('#6b4530', -.4))


@asset('HC-CHR-065', 'Lính trinh sát Đại Lý: áo giáp mượn quá khổ', era='MED', base='HC-MOT-001',
       basis='lính người Đại Lý trong quân Mông Cổ 1257–1258: giáp da mảnh to hơn người, áo vải thô, chân đất hoặc dép cỏ; không vũ khí, không cờ')
def linh_dai_ly():
    c = '#7f6f4e'
    return dict(build=ng(NAM, h=.95, head=.120, neck=.050, torso=.252, shoulder=.048, arm_w=.022, leg_w=.026, hand=.023, foot=.080, jaw=.56, eye=1.16, nose=.9, brow_w=.85, wide=.90), skin='#c58e60', sleeve=c, sleeve_len=1., cuff=1.8, trouser='#5d5140', shoe='#a98748', hair_c='#1c1718', gait='HC-MOT-023',
                wear=[('trunk', P.torso, dict(c=c, chest=.052, waist=.048, hip=.050)), ('skirt', A.vay, dict(c=c, dai=.25, eo=.050, hong=.054, loe=.072)), ('hat', P.lamellar, dict(c='#8a4f32', lace='#d9b978', rows=5, chest=.098, hip=.098, lo=-.30)), ('hat', P.belt, dict(c='#3a2a20', u=.14, w=.018, half=.090, knot=True)),
                      ('hair', P.cap_hair, dict(c='#1c1718')), ('hat', _noi_long, {}), *hai_tay(P.shoulder_guard, c='#8a4f32', lace='#d9b978')])


@asset('HC-CHR-066', 'Lính nhà Trần: tóc ngắn, khăn chàm buộc cổ tay', era='MED', base='HC-MOT-016',
       basis='quân nhà Trần thế kỷ 13: tóc cắt ngắn, áo cộc tay, quần ngắn, chân đất, thắt lưng vải; không vũ khí, chữ thích trên tay không vẽ')
def linh_tran():
    c = '#8a4334'
    da = '#b0754a'
    return dict(build=ng(NAM, h=1.0, head=.112, neck=.034, shoulder=.096, torso=.278, arm_w=.040, leg_w=.042, hand=.030, foot=.090, jaw=.94, wide=1.0, eye=.96, nose=1.1, brow_w=1.5, lip=1.2), skin=da, sleeve=c, sleeve_len=.36, trouser=DA(da), shoe_type='bare', hair_c='#1c1718', gait='HC-MOT-017',
                wear=[*hai_quan('#4d4336', b=1.0, w0=1.45, w1=1.65), *ao_ngan(c, '#e0c98f', dai=.13, nguc=.080, eo=.060, hong=.060, loe=.068, co='cheo', bung=.062), ('skirt', P.sash, dict(c='#d9b978', w=.036, half=.064, tail=.20)), ('hair', P.shaggy, dict(c='#1c1718', line=58, volume=1.03, n=8, spike=.10)),
                      ('near_arm', P.arm_ring, dict(side='n', c='#33477e', a=1.66, b=1.92, w=1.5)), ('near_arm', _duoi_khan, {})])


def _duoi_khan(g, S, c='#33477e'):
    x, y = A.tren_tay(S, 'n', 1.80)
    for dx, L in ((-.014, .070), (.010, .085)):
        g.limb([(x, y), (x + S.f * dx * S.h * .6, y + L * S.h * .5), (x + S.f * dx * S.h, y + L * S.h)], S.h * .016, S.h * .022, c)


# ================================================================ MED-03: tì bà và lính chắp vá
@asset('HC-CHR-067', 'Người đàn tì bà mù: đầu cạo, đàn đeo lưng', era='MED', base='HC-MOT-004',
       basis='biwa hōshi thời Muromachi trong tranh cuộn (Shichijū-ichiban shokunin uta-awase): đầu cạo, áo tu sĩ, dép rơm, gậy, đàn đeo lưng')
def biwa():
    c = '#5b5a66'
    da = '#e2b588'
    return dict(build=ng(NAM, h=.99, head=.114, neck=.050, shoulder=.052, hunch=9, arm_w=.024, leg_w=.029, hand=.024, jaw=.62, long=1.12, wide=.92, eye=1.0, nose=1.1, brow_w=.9, tilt=.010), skin=da, sleeve=c, trouser='#8a8272', shoe='#c2a468', hair_c='#57504c', gait='HC-MOT-018',
                wear=[('back', D.dan_lung, {}), *[(f'{t}_leg', P.leg_wrap, dict(side=t[0], c='#cfc6b0', a=1.2)) for t in ('far', 'near')], ('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.13, lining='#8a8272')), *giao_linh(c, '#e6dfcc', dai=.33, eo=.048, nguc=.054, hong=.056, loe=.076, that='ban', lung='#8a5a34', co=.022), ('trunk', P.strap, dict(c='#8a5a34', w=.020)),
                      ('hair', M.dau_troc, dict(da=da)), ('face', M.mat_duc, dict(ben=(), nham=(-1, 1), da=da)), ('hat', P.cane, dict(length=.72, crook=False, c='#a98a58')), ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.13, lining='#8a8272'))])


@asset('HC-CHR-068', 'Người đàn bà giả ma Heike: áo nhiều lớp, tóc xõa', era='MED', base='HC-MOT-002',
       basis='áo nhiều lớp thời Heian còn trong kho chùa, lót màu lộ ở cổ và gấu; tóc dài buông theo lối xưa (thế kỷ 12) mà dân thế kỷ 15 dùng để dọa lính')
def ma_heike():
    c = '#d9d6de'
    toc = '#14121a'
    return dict(build=ng(NU, h=1.0, head=.112, neck=.044, shoulder=.050, torso=.270, arm_w=.023, leg_w=.030, hand=.018, jaw=.56, long=1.12, wide=.92, eye=.96, nose=.75, brow_w=.6), skin='#f2e2d2', lash=True, sleeve=c, trouser='#8a3a4a', shoe='#e8e2d6', hair_c=toc, gait='HC-MOT-023',
                wear=[('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.24, lining='#8a3a4a')), ('trunk', A.ao_suong, dict(c='#8a3a4a', dai=.470, vai=.058, nguc=.066, eo=.070, hong=.084, loe=.170, loe_t=.120)), ('trunk', A.ao_suong, dict(c='#4f6a72', dai=.445, vai=.060, nguc=.068, eo=.072, hong=.084, loe=.155, loe_t=.106)), ('trunk', A.ao_suong, dict(c=c, dai=.415, vai=.062, nguc=.070, eo=.074, hong=.084, loe=.140, loe_t=.092, vat=True)),
                      ('collar', P.cross_collar, dict(c='#8a3a4a', w=.046, depth=.60)), ('collar', P.cross_collar, dict(c='#4f6a72', w=.030, depth=.60)), ('collar', P.cross_collar, dict(c='#f0ece2', w=.014, depth=.60)), ('hair_back', M.toc_xoa, dict(c=toc, dai=4.2)), ('hair', P.cap_hair, dict(c=toc, line=50, part=0.)), ('hair', M.toc_lon, dict(c=toc, dai=2.7, w=.34)),
                      ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.24, lining='#8a3a4a'))])


@asset('HC-CHR-069', 'Lính bắt phu thời Nam Bắc triều Nhật: giáp chắp vá, buộc dây lệch', era='MED', base='HC-MOT-001',
       basis='lính ashigaru thế kỷ 14: haramaki cũ thiếu mảnh, quần hakama xắn, đầu buộc khăn; giáp chắp nhiều màu, không gia huy, không vũ khí')
def linh_bat_phu():
    c = '#6c6a58'
    return dict(build=ng(NAM, h=.95, head=.118, neck=.018, torso=.276, thigh=.218, shin=.216, shoulder=.104, hip=.056, arm_w=.038, leg_w=.042, hand=.029, jaw=1.0, wide=1.02, long=1.0, eye=.84, nose=1.2, brow_w=1.8, tilt=.012), skin='#cf9a6c', sleeve=c, sleeve_len=.6, trouser='#54503f', shoe='#a98a58', hair_c='#201b1c', gait='HC-MOT-020',
                wear=[*[(f'{t}_leg', P.leg_wrap, dict(side=t[0], c='#8a7f66', a=1.08)) for t in ('far', 'near')], *hai_quan('#6b5d74', b=1.12, w0=1.9, w1=1.8, tum=True), ('trunk', P.torso, dict(c=c, chest=.084, waist=.066, hip=.064)), ('skirt', _giap_va, {}), ('skirt', _day_giap, {}),
                      ('hair', P.cap_hair, dict(c='#201b1c', line=60)), ('hair_back', P.bun, dict(c='#201b1c', x=-.50, y=1.02, r=.24)), ('hair', P.headband, dict(c='#d9cba6')), ('face', P.stubble, dict(c='#201b1c', a=.5)), ('near_arm', P.shoulder_guard, dict(side='n', c='#8a5238', lace='#d9b978'))])


def _giap_va(g, S):
    """Giáp chắp vá: ba mảng khác màu, một mảng thiếu thay bằng vải, bốn miếng váy giáp so le dài ngắn."""
    from ...core.draw import lerp, shade
    k = A.quay(S)
    mau = ('#4d4a5a', '#8a5238', '#4d4a5a')
    for i, c in enumerate(mau):
        u1, u0 = lerp(.90, .02, i / 3), lerp(.90, .02, (i + 1) / 3) - .02
        w1, w0 = (.092 - .006 * i) * k, (.092 - .006 * (i + 1)) * k
        g.poly([S.trunk(u1, -w1), S.trunk(u1, w1), S.trunk(u0, w0), S.trunk(u0, -w0)], c, width=g.width * .8)
        if g.detail > .3:
            for j in (1, 2, 3):
                q = lerp(-w1, w1, j / 4)
                g.line([S.trunk(u1 - .07, q), S.trunk(u0 + .07, q)], g.width * 1.1, shade(c, .38))
    g.poly([S.trunk(.66, .004), S.trunk(.70, .076 * k), S.trunk(.34, .072 * k), S.trunk(.30, .012)], '#b9a273', width=g.width * .8)
    kn, p = max(S.pts['kn_n'], S.pts['kn_f'], key=lambda q: q[0] * S.f), S.pts['pelvis']
    for i, (v, L) in enumerate(((-.066, .150), (-.022, .096), (.024, .156), (.064, .110))):
        a = S.trunk(.04, v * k * 1.1)
        dx, dy = kn[0] - p[0], kn[1] - p[1]
        d = (dx * dx + dy * dy) ** .5 or 1.
        b = a[0] + dx / d * L * S.h, a[1] + dy / d * L * S.h
        n = -dy / d * .023 * S.h, dx / d * .023 * S.h
        c = ('#4d4a5a', '#8a5238', '#6b6358', '#4d4a5a')[i]
        g.poly([(a[0] - n[0], a[1] - n[1]), (a[0] + n[0], a[1] + n[1]), (b[0] + n[0] * 1.15, b[1] + n[1] * 1.15), (b[0] - n[0] * 1.15, b[1] - n[1] * 1.15)], c, width=g.width * .8)


def _day_giap(g, S):
    D.day(g, S, [S.trunk(.18, -.078), S.trunk(.08, .080)], .016, '#c2a468')
    p = S.trunk(.10, .046)
    D.day(g, S, [p, (p[0] + S.f * S.h * .020, p[1] + S.h * .070)], .012, '#c2a468')


# ================================================================ MED-04: Baghdad 1258
@asset('HC-CHR-070', 'Phu khuân vác Baghdad: đệm vai da, dây thừng', era='MED', base='HC-MOT-001',
       basis='phu khuân (hammal) thời Abbas: áo dài ngang gối, quần rộng túm gấu, khăn quấn đầu gọn, đệm da trên vai và lưng')
def phu_baghdad():
    c = '#a98a62'
    return dict(build=ng(NAM, h=1.01, head=.108, neck=.012, torso=.296, thigh=.224, shin=.222, shoulder=.112, hip=.056, hunch=9, arm_w=.043, leg_w=.042, hand=.034, foot=.090, jaw=.92, nose=1.3, brow_w=1.6, age=.2), skin='#a8713f', sleeve=c, sleeve_len=.52, trouser='#d0c3a4', shoe='#6b4a2e', hair_c='#1f1816', gait='HC-MOT-025',
                wear=[('back', _dem_lung, {}), *hai_quan('#d0c3a4', b=1.86, w0=1.8, w1=1.9, tum=True), ('trunk', P.torso, dict(c=c, chest=.092, waist=.074, hip=.066)), ('skirt', A.vay, dict(c=c, dai=.23, eo=.070, hong=.070, loe=.090, nep=2)), ('skirt', P.sash, dict(c='#6d3a30', w=.046, half=.074, tail=.10)),
                      ('hair', P.cap_hair, dict(c='#1f1816')), ('face', P.beard, dict(c='#1f1816', length=.14, w=.8)), ('hat', M.khan_dong, dict(c='#c9b48a', lop=2, day=.28, duoi=.7)), ('over', _dem_vai, {})])


def _dem_lung(g, S, c='#6f4527'):
    from ...core.draw import shade, smooth_path
    pts = [S.trunk(1.05, -.050), S.trunk(.96, -.130), S.trunk(.60, -.142), S.trunk(.28, -.116), S.trunk(.24, -.050), S.trunk(.6, -.02)]
    g.path(smooth_path(pts, True), c)
    if g.detail > .3:
        for u in (.80, .62, .44):
            g.line([S.trunk(u, -.136), S.trunk(u, -.080)], g.width * .8, shade(c, .35))


def _dem_vai(g, S, c='#6f4527'):
    """Đệm da ở vai gần, đường khâu, vết mòn; quai chéo ngực."""
    from ...core.draw import shade, smooth_path
    x, y = S.pts['sh_n']
    q = A.khung(S, x, y)
    g.path(smooth_path([q(-.056, -.026), q(-.010, -.056), q(.044, -.040), q(.058, .010), q(.030, .056), q(-.036, .056), q(-.066, .016)], True), c)
    if g.detail > .3:
        g.curve([q(-.040, -.016), q(-.004, -.038), q(.034, -.026)], g.width * .8, shade(c, .4))
        g.curve([q(-.044, .034), q(-.004, .044), q(.034, .034)], g.width * .8, shade(c, .4))


@asset('HC-CHR-071', 'Học giả già băng mắt, áo dài sờn', era='MED', base='HC-MOT-004',
       basis='người chép sách Baghdad thế kỷ 13 (tranh Maqamat al-Hariri): áo dài qayqab tay rộng, khăn đóng lớn; dải băng mắt theo kịch bản')
def hoc_gia_mu():
    c = '#5a7078'
    return dict(build=ng(ONG, h=1.05, head=.110, neck=.062, torso=.268, thigh=.246, shin=.244, shoulder=.050, hunch=10, arm_w=.023, leg_w=.027, hand=.024, jaw=.54, long=1.16, wide=.86, nose=1.6, brow_w=1.0), skin='#d6a677', sleeve=c, trouser='#8a8272', shoe='#5a3f2c', hair_c='#e2ddd2', gait='HC-MOT-018',
                wear=[('back', A.dat_tay, dict(side='f', x=.175, y=-.010, form='open')), ('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.16, lining='#c9b483')), ('trunk', A.ao_suong, dict(c=c, dai=.440, vai=.050, nguc=.056, eo=.056, hong=.062, loe=.100, vien='#c9b483')), ('trunk', P.open_front, dict(c=c, inner='#ddd2b6', w=.018, lo=-.1)),
                      ('trunk', P.patch, dict(c='#7a8a8c', u=.34, v=-.030, s=.022)), ('skirt', P.patch, dict(c='#486068', u=-.18, v=.030, s=.026)), ('hair', P.cap_hair, dict(c='#e2ddd2')), ('face', P.beard, dict(c='#e2ddd2', length=1.25, w=.62)), ('hat', M.khan_dong, dict(c='#e6dfca', lop=3, day=.34, duoi=1.2)), ('face', M.bang_mat, dict(c='#8d5a48')),
                      ('hat', P.cane, dict(length=.58, crook=False, c='#7a5a38')), ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.16, lining='#c9b483'))])


@asset('HC-CHR-072', 'Lính Mông Cổ trẻ: mũ lông, áo deel, ủng mềm (ngựa là đạo cụ riêng)', era='MED', base='HC-MOT-016',
       basis='áo deel cài vạt phải, thắt lưng vải bản rộng, ủng da mũi hất, mũ lông che tai trong tranh Jami al-tawarikh; không vũ khí')
def linh_mong():
    c = '#4d6a7a'
    return dict(build=ng(NAM, h=.95, head=.128, neck=.028, torso=.276, thigh=.206, shin=.204, shoulder=.080, arm_w=.034, leg_w=.040, hand=.026, foot=.080, jaw=.90, wide=1.06, long=.98, eye=.96, nose=.8, brow_w=1.2), skin='#d69a68', blush='#cf6f50', sleeve=c, cuff=1.2, trouser='#4a3b30', shoe='#5a3a28', hair_c='#1c1718', gait='HC-MOT-017',
                wear=[*hai_ung('#5a3a28', cao=.80, w=1.45, mieng='#c2703f'), ('trunk', P.torso, dict(c=c, chest=.074, waist=.064, hip=.066)), ('skirt', A.vay, dict(c=c, dai=.30, eo=.064, hong=.068, loe=.100, nep=2, vien='#c2703f')), ('skirt', P.belt, dict(c='#c98f3a', u=.18, w=.058, half=.068)), ('collar', _vat_deel, {}),
                      *hai_tay(P.arm_ring, c='#c2703f', a=1.70, b=1.90, w=1.35), ('hair', P.cap_hair, dict(c='#1c1718')), ('hair', M.bim, dict(c='#1c1718', dai=.55, w=.20, buoc='#c2703f', day=3, x=.92)), ('hat', M.mu_da_mem, dict(c='#8a3f34', vanh='#7a6248', chop=.70, nhon=.45, tai=True))])


def _vat_deel(g, S, c='#c2703f'):
    """Viền vạt deel: từ cổ chếch sang vai gần rồi xuống nách, ba khuy."""
    pts = [S.trunk(1.0, .034), S.trunk(.88, .004), S.trunk(.80, -.040), S.trunk(.50, -.056)]
    D.day(g, S, pts, .012, c)
    for p in pts[1:3]:
        g.ellipse(*p, S.h * .009, S.h * .009, '#e2c98a', width=g.width * .6)
    P.stand_collar(g, S, c='#4d6a7a', h=.030)


# ================================================================ MED-05: Sahara
@asset('HC-CHR-073', 'Người dẫn đường sa mạc: khăn chàm, một mắt mờ một mắt đục', era='MED', base='HC-MOT-004',
       basis='người dẫn đường Massufa trong ký sự Ibn Battuta (1352), mù một mắt và mắt kia có tật: khăn quấn chàm, áo thụng rộng, dép da')
def dan_duong():
    c = '#dcd2b8'
    return dict(build=ng(NAM, h=1.09, head=.102, neck=.058, torso=.270, thigh=.256, shin=.254, shoulder=.064, arm_w=.024, leg_w=.026, hand=.026, foot=.086, jaw=.60, long=1.12, wide=.88, eye=1.0, nose=1.4, brow_w=1.3, age=.8), skin='#7a5236', sleeve='#33477e', trouser='#33477e', shoe='#8a5a34', hair_c='#4a403a', gait='HC-MOT-018',
                wear=[('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.21, start=.2)), ('trunk', A.ao_suong, dict(c=c, dai=.375, vai=.070, nguc=.082, eo=.084, hong=.090, loe=.128, loe_t=.110, nep=4)), ('collar', _yem_thung, {}), ('face', M.mat_duc, dict(ben=(1,), nham=(-1,), da='#7a5236')), ('hat', M.khan_sa_mac, dict(c='#2f416e')),
                      ('hat', P.cane, dict(length=.74, crook=False, c='#6b4a2c')), ('collar', P.pouch, dict(c='#8a5a34')), ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.21, start=.2))])


def _yem_thung(g, S):
    """Đường thêu cổ áo thụng: túi ngực vuông và viền cổ chữ V."""
    g.curve([S.trunk(1.0, -.030), S.trunk(.66, .012), S.trunk(1.0, .040)], S.h * .010, '#33477e')
    if g.detail > .25:
        for u in (.60, .52, .44):
            g.line([S.trunk(u, .000), S.trunk(u, .034)], g.width * 1.2, '#33477e')
