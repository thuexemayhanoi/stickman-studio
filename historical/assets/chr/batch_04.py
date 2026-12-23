"""Nhân vật mở rộng 074–102: trung đại phần sau (MED-05 đến MED-08) và Thế chiến I (WW1-01 đến WW1-07).

Bộ đám đông là một mã nhiều dáng (xem kit_bo): đám đông tự chia dáng, vai đứng riêng chọn bằng do=[(-1, 'KHOA', 'set', {'kieu': '3'})].
Phục trang theo ảnh, tranh và hiện vật mô tả chung; không phù hiệu, không cờ, không vũ khí.
"""
from ...core import parts as P
from ...core.registry import asset
from . import kit_ao as A
from . import kit_do as D
from . import kit_mu as M
from . import kit_su as U
from .kit_bo import bo
from .kit_nguoi import BA, DA, NAM, NU, ONG, ao_khoac, ao_ngan, be, dam, giao_linh, hai_quan, hai_tay, hai_ung, ng


# ================================================================ MED-05: Taghaza
def _dau_cuoc(g, S, p, u):
    """Đầu cuốc chim đẽo muối."""
    n = -u[1], u[0]
    at = lambda a, b: (p[0] + u[0] * a * S.h + n[0] * b * S.h, p[1] + u[1] * a * S.h + n[1] * b * S.h)
    g.poly([at(.012, -.090), at(.018, 0), at(-.004, .070), at(-.022, .066), at(-.016, 0), at(-.012, -.084)], '#5d6064')


def _gio_muoi(g, S):
    """Giỏ muối tảng đội đầu."""
    p = S.skull(0, 1.02)
    q = A.khung(S, *p)
    g.ellipse(*q(0, -.006), S.r * .62, S.r * .18, '#8a6a4a')
    for x, y, r in ((-.055, -.105, .036), (.010, -.120, .042), (.062, -.100, .032)):
        g.poly([q(x - r, y + r * .8), q(x - r * .8, y - r * .5), q(x + r * .2, y - r), q(x + r, y - r * .2), q(x + r * .8, y + r * .8)], '#e9ebe6')
    D.thung_tre(g, S, lambda x, y: q(x, y - .085), c='#b08a50', w=.215, h=.080)


def _bau(g, S, side='n', c='#8a5f35'):
    """Vỏ bầu khô đựng nước, bưng hai tay."""
    a, b = S.pts['ha_n'], S.pts['ha_f']
    q = A.khung(S, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    from ...core.draw import smooth_path
    g.path(smooth_path([q(-.070, -.020), q(.070, -.020), q(.056, .034), q(0, .054), q(-.056, .034)], True), c)
    g.ellipse(*q(0, -.020), S.h * .070, S.h * .014, '#3f2c1c')


def _taghaza(k):
    da = ('#5f3c26', '#6d4429', '#7a4f31', '#54341f', '#80543a')[k % 5]
    vai, bac = ('#cfc3a4', '#b9a57c', '#8d9a94', '#a87a55', '#c9b48c', '#8a7c66')[k % 6], '#d9d3c7'
    muoi = hai_tay(A.tay_nhung, c='#d6cdbb', a=1.58)
    quan = lambda c, b=1.25: hai_quan(c, b=b, w0=1.45, w1=1.6)
    tran = dict(skin=da, sleeve=DA(da), trouser=DA(da), shoe_type='bare', hair_c='#17120f')
    khan = lambda c, **q: ('hat', M.khan_dong, dict(c=c, lop=2, day=.26, **q))
    if k == 0:      # cao, cõng phiến muối
        return dict(tran, build=ng(NAM, h=1.05, shoulder=.090, arm_w=.034, hand=.031), gait='HC-MOT-025',
                    wear=[('back', D.phien_muoi, {}), ('trunk', A.than_tran, dict(c=DA(da), nguc=.072, eo=.052, hong=.050, suon=True)), ('skirt', A.vay, dict(c=vai, dai=.21, eo=.054, hong=.058, loe=.070)), ('trunk', D.quai_vai, dict(c='#7a5a38')), khan('#cfc3a4', duoi=.8), *muoi])
    if k == 1:      # vai rộng, vác thanh muối dài trên vai, luôn đứng cạnh người yếu
        return dict(tran, build=ng(NAM, h=1.0, neck=.016, shoulder=.112, torso=.290, arm_w=.043, leg_w=.042, hand=.035, jaw=.96), gait='HC-MOT-025',
                    wear=[('back', A.dat_tay, dict(side='n', x=.03, y=.050)), ('collar', D.khuc_go, dict(c='#e9ebe6', nua=.235, w=.092, y=.046)), *quan(vai, 1.1), ('trunk', A.than_tran, dict(c=DA(da), nguc=.090, eo=.066, hong=.058)), ('skirt', P.belt, dict(c='#7a5a38', u=.04, w=.022, half=.062, knot=True)), ('hair', M.trom_toc, dict(c='#17120f')), *muoi])
    if k == 2:      # ông già gầy, gậy, áo choàng vai
        return dict(tran, build=ng(ONG, h=.95, hunch=20, neck=.056, shoulder=.052), hair_c=bac, sleeve=vai, sleeve_len=.6, gait='HC-MOT-019',
                    wear=[('trunk', A.ao_suong, dict(c=vai, dai=.28, vai=.054, nguc=.058, eo=.056, hong=.060, loe=.082)), ('hair', M.trom_toc, dict(c=bac)), ('face', P.beard, dict(c=bac, length=.4, w=.6)), ('hat', P.cane, dict(length=.62, crook=False, c='#6b4a2c')), *muoi])
    if k == 3:      # cậu bé vác túi da nước
        return dict(tran, build=be(12, shoulder=.060), sleeve=vai, sleeve_len=.4, gait='HC-MOT-022', wear=[('trunk', A.ao_suong, dict(c=vai, dai=.17, vai=.056, nguc=.058, eo=.056, hong=.060, loe=.074)), ('hair', M.trom_toc, dict(c='#17120f')), ('collar', D.bao_vai, dict(c='#5b3c28', w=.26, h=.062, x=-.07, y=.012)), *muoi])
    if k == 4:      # cầm cuốc chim
        return dict(tran, build=ng(NAM, h=.99, shoulder=.082), gait='HC-MOT-017',
                    wear=[('back', A.dat_tay, dict(side='n', x=.185, y=-.110)), *quan(vai, 1.4), ('trunk', A.than_tran, dict(c=DA(da), nguc=.070, eo=.052, hong=.050)), ('skirt', A.vay, dict(c=vai, dai=.06, eo=.052, hong=.054, loe=.056, nep=0)), khan('#33477e', duoi=1.2), *muoi, ('hat', D.gay, dict(c='#7a5a38', tren=.07, dau=_dau_cuoc))])
    if k == 5:      # trùm khăn kín chống cát, áo rộng
        return dict(build=ng(NAM, h=1.02, shoulder=.062), skin=da, sleeve=vai, trouser=DA(da), shoe_type='bare', hair_c='#17120f', gait='HC-MOT-026',
                    wear=[('trunk', A.ao_suong, dict(c=vai, dai=.36, vai=.064, nguc=.074, eo=.076, hong=.082, loe=.112)), ('hat', M.khan_sa_mac, dict(c='#a99a78')), *hai_tay(P.wide_sleeve, c=vai, drop=.12)])
    if k == 6:      # đội giỏ muối
        return dict(tran, build=ng(NAM, h=.95, neck=.050), sleeve=vai, sleeve_len=.45, gait='HC-MOT-024',
                    wear=[('back', A.dat_tay, dict(side='f', x=.105, y=.200, form='open')), ('trunk', A.ao_suong, dict(c=vai, dai=.20, vai=.060, nguc=.062, eo=.058, hong=.060, loe=.076)), ('hair', M.trom_toc, dict(c='#17120f')), ('hat', _gio_muoi, {}), *muoi])
    if k == 7:      # lùn chắc, cuộn dây thừng
        return dict(tran, build=ng(NAM, h=.88, head=.126, neck=.012, shoulder=.098, belly=.014, arm_w=.041, leg_w=.044, jaw=1.), gait='HC-MOT-017',
                    wear=[*quan(vai, 1.0), ('trunk', A.than_tran, dict(c=DA(da), nguc=.082, eo=.074, hong=.066)), ('skirt', A.vay, dict(c=vai, dai=.05, eo=.068, hong=.068, loe=.068, nep=0)), ('trunk', P.rope_coil, dict(r=.105)), khan('#b0563c', duoi=.6), ('face', P.beard, dict(c='#17120f', length=.16, w=.8)), *muoi])
    if k == 8:      # chân đau quấn vải, chống nạng
        return dict(tran, build=ng(NAM, h=.98, hunch=8, shoulder=.066, arm_w=.026, leg_w=.029), sleeve=vai, sleeve_len=.4, gait='HC-MOT-020',
                    wear=[('near_leg', A.quan_chan, {}), ('trunk', A.ao_suong, dict(c=vai, dai=.16, vai=.056, nguc=.056, eo=.050, hong=.052, loe=.066)), ('hair', M.trom_toc, dict(c='#17120f')), ('hair', P.headband, dict(c='#cfc3a4')), ('hat', D.nang, {}), *muoi])
    if k == 9:      # bưng bầu nước
        return dict(tran, build=ng(NAM, h=.96, neck=.052, shoulder=.058, jaw=.62, eye=1.1), gait='HC-MOT-018',
                    wear=[('back', A.dat_tay, dict(side='n', x=.130, y=-.110)), ('back', A.dat_tay, dict(side='f', x=.150, y=-.120)), ('trunk', A.than_tran, dict(c=DA(da), nguc=.054, eo=.044, hong=.046, suon=True)), ('skirt', A.vay, dict(c=vai, dai=.36, eo=.050, hong=.056, loe=.078)), khan('#c9b48c', duoi=1.), *muoi, ('hat', _bau, {})])
    if k == 10:     # gầy cao, khăn vắt vai, tay che nắng
        return dict(tran, build=ng(NAM, h=1.08, head=.100, neck=.064, shoulder=.056, arm_w=.024, leg_w=.027, jaw=.58), gait='HC-MOT-018',
                    wear=[('back', A.dat_tay, dict(side='f', x=.165, y=.180, form='flat')), ('trunk', A.than_tran, dict(c=DA(da), nguc=.052, eo=.042, hong=.044, suon=True)), ('skirt', A.vay, dict(c=vai, dai=.24, eo=.046, hong=.050, loe=.066)), ('hair', M.trom_toc, dict(c='#17120f')), ('collar', P.muffler, dict(c='#8d9a94', wraps=1, tail=.24, w=.050)), *muoi])
    return dict(tran, build=ng(NU, h=.90, shoulder=.060, hunch=6, age=.5), sleeve='#8a5a48', sleeve_len=.6, gait='HC-MOT-025',      # người đàn bà nấu ăn cho mỏ, xách nồi
                wear=[('trunk', P.torso, dict(c='#8a5a48', chest=.056, waist=.050, hip=.056)), ('skirt', A.vay, dict(c='#6d5a7a', dai=.42, eo=.052, hong=.062, loe=.092)), ('hat', M.khan_dong, dict(c='#c98f4a', lop=2, day=.30, duoi=1.4)), ('near_arm', D.xo, dict(c='#4a4038', w=.12, h=.09, dai='#2f2a26'))])


@asset('HC-CHR-074', 'Người đào muối Taghaza, 12 dáng, tay bạc muối', era='MED', base='HC-MOT-010',
       basis='mỏ muối Taghaza theo ký sự Ibn Battuta: người bị bắt làm nô lệ đào muối phiến; vải bông quấn hông, khăn quấn đầu, chân đất, giỏ, cuốc, phiến muối; không vẽ xiềng xích')
def dao_muoi(kieu=0):
    return bo('HC-CHR-074', _taghaza, 12, kieu)


@asset('HC-CHR-075', 'Thương nhân đoàn muối: áo choàng đẹp, túi giấy tờ ôm trước ngực', era='MED', base='HC-MOT-011',
       basis='thương nhân Maghreb thế kỷ 14: áo dài qamis hoặc jubba, áo choàng burnus, khăn đóng quấn dưới cằm, vòng dây thủy ngân xua chấy theo Ibn Battuta')
def tariq():
    c, k = '#7d2f35', '#e2d3a8'
    return dict(build=ng(NAM, h=.99, head=.114, neck=.032, shoulder=.076, belly=.022, jaw=.78, nose=1.2, age=.3), skin='#c98f5e', sleeve='#e8dcc0', trouser='#d9cba8', shoe='#8a4a2c', hair_c='#1f1917', gait='HC-MOT-024',
                wear=[('back', A.dat_tay, dict(side='n', x=.120, y=-.125)), ('back', A.dat_tay, dict(side='f', x=.105, y=-.170)), ('back', A.choang, dict(c=c, dai=.40, lung=.092, loe=.140, vien=k)), ('trunk', A.ao_suong, dict(c='#e8dcc0', dai=.42, vai=.060, nguc=.068, eo=.066, hong=.072, loe=.104)), ('skirt', P.sash, dict(c='#c98f3a', w=.034, half=.070, tail=.18)),
                      ('collar', _vong_day, {}), ('hair', P.cap_hair, dict(c='#1f1917')), ('face', P.beard, dict(c='#1f1917', length=.30, w=.62)), ('face', M.ria, dict(c='#1f1917', w=1.)), ('hat', M.khan_dong, dict(c='#f0e8d2', lop=3, day=.32, duoi=1.1)), ('hat', D.tui_giay, dict(c='#9a6a3c', w=.13, h=.12)), ('hat', A.choang, dict(c=c, dai=.40, lop='vai', vien=k))])


def _vong_day(g, S):
    """Vòng dây tẩm thủy ngân xua chấy: dây len đỏ có nút, đeo sát cổ."""
    from ...core.draw import lerp
    a, m, b = S.trunk(1.02, -.040), S.trunk(.90, .008), S.trunk(1.02, .044)
    D.day(g, S, [a, m, b], .011, '#c9402f', True)
    for i in range(5):
        q = (i + .5) / 5
        x, y = lerp(lerp(a[0], m[0], q), lerp(m[0], b[0], q), q), lerp(lerp(a[1], m[1], q), lerp(m[1], b[1], q), q)
        g.ellipse(x, y, S.h * .008, S.h * .008, '#d9d3c2', width=g.width * .5)


# ================================================================ MED-06: hang Mạc Cao, Đôn Hoàng
def _ca_sa(g, S, c='#a05f38', soi='#e0b878', dai=.20):
    """Cà sa vá: tấm vải quấn chéo từ vai xa xuống hông gần, buông quá hông; ô vá to và đường chỉ sáng."""
    from ...core.draw import lerp, shade
    k = A.quay(S)
    b = S.b['belly'] * .8
    ta = A.Ta(S, [(.10, .064, .064)], dai, .064, .078, .078)
    g.path(ta.path, c)
    t = [S.trunk(1.05, .050), S.trunk(1.03, -.004), S.trunk(.60, -.060 * k), S.trunk(-.02, -.066 * k), S.trunk(-.02, .068 * k + b), S.trunk(.50, .068 * k + b), S.trunk(.90, .066)]
    g.poly(t, c)
    o = lambda u, v: S.trunk(u, v * k)
    for u, v, w, h, m in ((.50, .030, .040, .20, '#c98a4a'), (.16, -.026, .042, .22, '#7d4a30'), (.70, .034, .028, .10, '#7d4a30')):
        g.poly([o(u + h / 2, v - w / 2), o(u + h / 2, v + w / 2), o(u - h / 2, v + w / 2), o(u - h / 2, v - w / 2)], m, width=g.width * .7)
    for d, q, m in ((.055, .30, '#c98a4a'), (.120, .66, '#7d4a30')):
        a = [ta.tai((d + dy) * S.h, q + dq) for dy, dq in ((-.030, -.15), (-.030, .15), (.030, .15), (.030, -.15))]
        g.poly(a, m, width=g.width * .7)
    if g.detail > .25:
        g.curve([S.trunk(1.00, .010), S.trunk(.62, -.040 * k), S.trunk(.10, -.052 * k)], g.width * 1.1, soi)
        g.line([ta.tai((dai - .018) * S.h, .03), ta.tai((dai - .018) * S.h, .5), ta.tai((dai - .018) * S.h, .97)], g.width * 1.1, soi)


@asset('HC-CHR-076', 'Sư coi hang: áo nâu vá, tràng hạt gỗ', era='MED', base='HC-MOT-002',
       basis='tăng nhân Đôn Hoàng cuối thế kỷ 10 đầu thế kỷ 11 trong tranh và tượng: áo trong tay rộng, cà sa vá ô quấn chéo, đầu cạo, tràng hạt')
def su():
    c, da = '#8a7452', '#dcae80'
    return dict(build=ng(NAM, h=1.02, head=.110, neck=.056, shoulder=.054, torso=.276, hunch=5, arm_w=.024, leg_w=.029, hand=.022, jaw=.58, long=1.12, wide=.88, eye=.86, nose=1.1, age=.5), skin=da, sleeve=c, trouser='#6b5a40', shoe='#5a4430', hair_c='#6d6660', gait='HC-MOT-018',
                wear=[('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.14, lining='#5a4430')), *giao_linh(c, '#5a4430', dai=.43, eo=.050, nguc=.054, hong=.058, loe=.090, that=None, co=.022), ('collar', _ca_sa, {}), ('collar', D.trang_hat, dict(c='#4a2a1a', r=.0145, n=15, dai=.26)), ('hair', M.dau_troc, dict(da=da)),
                      ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.14, lining='#5a4430'))])


@asset('HC-CHR-077', 'Nữ thợ trát vữa: tay áo buộc dây vải, bay giắt lưng, xách thùng vữa', era='MED', base='HC-MOT-001',
       basis='thợ hang Mạc Cao có tên trong văn thư Đôn Hoàng; nữ thợ là hư cấu của kịch bản: áo ngắn, quần túm gấu, khăn bọc tóc, bay gỗ sắt, thùng vữa')
def tho_vua():
    c = '#a8623c'
    return dict(build=ng(NU, h=.97, head=.114, neck=.040, shoulder=.074, hip=.052, arm_w=.031, leg_w=.035, hand=.025, jaw=.72, eye=.96), skin='#d29a68', blush='#c4704f', sleeve=c, sleeve_len=.52, trouser='#6b7a80', shoe='#4a3a2c', hair_c='#211b1a', gait='HC-MOT-020',
                wear=[*hai_quan('#6b7a80', b=1.84, w0=1.7, w1=1.8, tum=True), *ao_ngan(c, '#e2d3a8', dai=.13, nguc=.064, eo=.052, hong=.058, loe=.070, lung='#3f4a4c', co='cheo'), ('skirt', A.tap_de, dict(c='#cdbf9f', dai=.21, yem=False, q0=.30)), *hai_tay(P.arm_ring, c='#3f4a4c', a=.80, b=.94, w=1.35),
                      ('hair_back', P.bun, dict(c='#211b1a', x=-.72, y=.78, r=.34)), ('hair', P.head_cloth, dict(c='#d6c08a', line=50, knot=True)), ('skirt', D.bay, dict(v=-.030)), ('near_arm', D.xo, dict(c='#8a6a42', chat='#cbbfa6', w=.125, h=.11))])


@asset('HC-CHR-078', 'Lái buôn Con đường tơ lụa: mũ nỉ nhọn, râu xoăn, giày đường xa', era='MED', base='HC-MOT-016',
       basis='tượng gốm và tranh tường người Sogdiana: áo kaftan ve lật, đai treo túi nhỏ, mũ nỉ nhọn, ủng da cao; theo hình thế kỷ 6 đến 8, nhân vật giữ lối áo cũ của tổ tiên; vẽ như một người lịch thiệp, không phóng đại nét mặt')
def lai_buon():
    c = '#3f6a5e'
    return dict(build=ng(NAM, h=1.0, head=.112, neck=.036, shoulder=.076, belly=.010, jaw=.78, nose=1.25, brow_w=1.4), skin='#dcab7c', sleeve=c, cuff=1.25, trouser='#7a4a34', shoe='#5a3a26', hair_c='#33241c', gait='HC-MOT-024',
                wear=[*hai_ung('#5a3a26', cao=.86, w=1.5, mieng='#c9a24a'), *ao_khoac(c, inner='#d98f4a', dai=.24, nguc=.070, eo=.060, hong=.062, loe=.094, ve=.40, cuc=None, tui=False, vien='#d98f4a', nep=2), ('skirt', P.belt, dict(c='#3a2a20', u=.12, w=.028, half=.064, buckle='#d9b45a')), ('skirt', P.pouch, dict(c='#a8623c')), *hai_tay(P.arm_ring, c='#d98f4a', a=1.66, b=1.86, w=1.4),
                      ('hair', M.toc_bup, dict(c='#33241c', dai=.36)), ('face', M.rau_xoan, dict(c='#33241c')), ('hat', M.mu_non_da, dict(c='#b0563c', cao=1.15, vanh='#e2cf9e', nga=-10))])


# ================================================================ MED-07: Novgorod
def _novgorod(k):
    if not k:       # Lada: tóc bện, ủng to, áo vải len đỏ
        c = '#b0452f'
        return dict(build=be(9, h=.68, foot=.112), skin='#f2d0ac', blush='#e58f78', lash=True, sleeve=c, cuff=1.3, trouser='#8a7a60', shoe='#4a3322', hair_c='#c08a4a', gait='HC-MOT-022',
                    wear=[*hai_ung('#4a3322', cao=.78, w=1.95), ('trunk', P.torso, dict(c=c, chest=.062, waist=.060, hip=.064)), ('skirt', A.vay, dict(c='#5b6b7a', dai=.24, eo=.062, hong=.068, loe=.092, vien='#d9b45a')), ('skirt', A.vay, dict(c=c, dai=.05, eo=.062, hong=.066, loe=.070, nep=0, vien='#e2cf9e')), ('collar', U.vien_det, dict(c='#e2cf9e', hoa='#4f6f8a')), *hai_tay(P.arm_ring, c='#e2cf9e', a=1.72, b=1.90, w=1.35),
                          ('hair', P.cap_hair, dict(c='#c08a4a', line=52, part=0.)), ('hair_back', M.bim, dict(c='#c08a4a', dai=1.15, w=.26, buoc='#4f6f8a')), ('hair', P.headband, dict(c='#4f6f8a', tails=False, y=42))])
    c = '#6f7f5a'   # Oleg: gầy, mũ sụp
    return dict(build=be(10, h=.74, shoulder=.044, arm_w=.027, leg_w=.033, foot=.108), skin='#efc8a2', blush='#dd8f78', sleeve=c, cuff=1.35, sleeve_len=.98, trouser='#5b4a3a', shoe='#33251c', hair_c='#a06a3a', gait='HC-MOT-017',
                wear=[*hai_ung('#33251c', cao=.70, w=1.9), *ao_ngan(c, '#d9c08a', dai=.15, nguc=.056, eo=.054, hong=.056, loe=.066, lung='#a8623c', bung=.058, nep=0), ('collar', U.vien_det, dict(c='#d9c08a', hoa='#7d3b2f', xe=.70)), *hai_tay(P.arm_ring, c='#d9c08a', a=1.72, b=1.90, w=1.40), ('hair', M.toc_bup, dict(c='#a06a3a', dai=.30)), ('hat', M.mu_da_mem, dict(c='#7a5a3e', vanh='#c9ab7c', chop=.80, y=.40))])


@asset('HC-CHR-079', 'Trẻ em Novgorod: áo vải len viền dệt, ủng to (hai em: bé gái tóc bện, cậu bé mũ sụp)', era='MED', base='HC-MOT-010',
       basis='vải len dệt, băng dệt viền, dây lưng dệt và ủng da cỡ trẻ con khai quật ở Novgorod, không phải áo len đan; thư vỏ bạch dương của cậu bé Onfim; hiện vật tham chiếu (thế kỷ 13) muộn hơn phim (khoảng năm 1100)')
def tre_novgorod(kieu=0):
    return bo('HC-CHR-079', _novgorod, 2, kieu)


def _dai_hoa(g, S, c='#a8382f', hoa='#e2c25a'):
    """Đai lưng dệt hoa bản rộng, tua buông trước."""
    from ...core.draw import lerp
    k = A.quay(S)
    w = .070 * k
    p = [S.trunk(.20, -w), S.trunk(.20, w + S.b['belly']), S.trunk(.02, w + S.b['belly']), S.trunk(.02, -w)]
    g.poly(p, c)
    if g.detail > .22:
        for i in range(5):
            v = lerp(-w * .84, (w + S.b['belly']) * .84, i / 4)
            x, y = S.trunk(.11, v)
            r = S.h * .014
            g.poly([(x - r, y), (x, y - r), (x + r, y), (x, y + r)], hoa, width=g.width * .5, shade_k=0)
    q = A.khung(S, *S.trunk(.04, .030))
    for dx in (-.014, .014):
        D.day(g, S, [q(dx * .4, 0), q(dx, .11)], .018, c)
        g.line([q(dx, .085), q(dx, .112)], S.h * .016, hoa)


@asset('HC-CHR-080', 'Bà giáo phố cổ: thấp chắc, đai dệt hoa, que xương cài tóc', era='MED', base='HC-MOT-016',
       basis='bút que (pisalo) bằng xương và thư vỏ bạch dương Novgorod; áo dài vải len, đai dệt, khăn trùm nửa đầu của phụ nữ có tuổi; hiện vật tham chiếu muộn hơn phim (khoảng năm 1100)')
def marfa():
    c = '#4f6472'
    return dict(build=ng(BA, h=.87, head=.128, neck=.018, torso=.268, shoulder=.078, hip=.070, hunch=3, belly=.022, arm_w=.034, leg_w=.040, hand=.025, jaw=.92, wide=1.06, brow_w=1.3), skin='#e8bd94', blush='#d98468', sleeve=c, cuff=1.2, trouser='#8a7a60', shoe='#4a3322', hair_c='#c9c0b0', gait='HC-MOT-024',
                wear=[('trunk', P.torso, dict(c=c, chest=.074, waist=.070, hip=.074)), ('skirt', A.vay, dict(c=c, dai=.42, eo=.070, hong=.076, loe=.112, nep=3, vien='#a8382f')), ('skirt', _dai_hoa, {}), ('collar', P.stand_collar, dict(c='#e8e0cc', h=.034)), *hai_tay(P.arm_ring, c='#a8382f', a=1.68, b=1.88, w=1.35),
                      ('hair_back', M.cai_toc, dict(c='#efe6d0', x=.86, y=.62, dai=1.25, goc=38, w=.10)), ('hair', P.bun, dict(c='#c9c0b0', x=-.42, y=1.00, r=.42)), ('hair', P.cap_hair, dict(c='#c9c0b0', line=52, part=0.)), ('hair', P.headband, dict(c='#e8e0cc', tails=False, y=40, w=.30))])


@asset('HC-CHR-081', 'Lái buôn da: bụng to, áo lông, túi thư nợ', era='MED', base='HC-MOT-001',
       basis='thương nhân Novgorod buôn da và lông thú: áo khoác lông lật cổ, mũ viền lông, đai da, túi da đầy cuộn vỏ bạch dương ghi nợ; hiện vật tham chiếu muộn hơn phim (khoảng năm 1100)')
def fyodor():
    c, l = '#6b3a30', '#c9a77c'
    return dict(build=ng(NAM, h=.99, head=.120, neck=.008, torso=.292, thigh=.214, shin=.212, shoulder=.100, hip=.074, belly=.062, arm_w=.044, leg_w=.044, hand=.030, jaw=1.02, wide=1.08, nose=1.4, brow_w=1.6, age=.3), skin='#e8b48c', blush='#d0644c', sleeve=c, cuff=1.3, trouser='#4a4038', shoe='#3a2a20', hair_c='#7a4a2c', gait='HC-MOT-024',
                wear=[*hai_ung('#3a2a20', cao=.70, w=1.4), ('trunk', P.torso, dict(c=c, chest=.094, waist=.096, hip=.092)), ('skirt', A.vay, dict(c=c, dai=.28, eo=.092, hong=.094, loe=.116, nep=2, vien=l)), ('collar', _ve_long, dict(c=l)), ('skirt', P.belt, dict(c='#2f221a', u=.10, w=.032, half=.090, buckle='#c9a24a')), ('skirt', _tui_thu_no, {}), *hai_tay(P.arm_ring, c=l, a=1.62, b=1.90, w=1.55),
                      ('hair', M.toc_bup, dict(c='#7a4a2c', dai=.36)), ('face', P.beard, dict(c='#7a4a2c', length=.78, w=.95)), ('hat', M.mu_da_mem, dict(c='#8a5238', vanh=l, chop=.55))])


def _ve_long(g, S, c='#c9a77c'):
    """Ve lông chạy từ cổ xuống gấu trước."""
    from ...core.draw import lerp
    b = S.b['belly']
    ps = [S.trunk(1.03, -.046), S.trunk(.92, .000), S.trunk(.55, .034 + b * .5), S.trunk(.02, .040 + b * .8)]
    qs = [S.trunk(1.03, .050), S.trunk(.90, .054), S.trunk(.55, .070 + b * .7), S.trunk(.02, .072 + b * .9)]
    rng = g.rng('ve')
    ria = []
    for i in range(3):
        for j in range(4):
            q = j / 4
            ria.append((lerp(ps[i][0], ps[i + 1][0], q) + rng.uniform(-1, 1) * S.h * .005, lerp(ps[i][1], ps[i + 1][1], q)))
    g.poly(ria + [ps[3]] + qs[::-1], c, smooth=True)


def _tui_thu_no(g, S, c='#8a5a34'):
    """Túi da đeo chéo nhét đầy cuộn vỏ cây ghi nợ."""
    P.strap(g, S, '#3a2a20', w=.016)
    q = A.khung(S, *S.trunk(-.04, -.052))
    for x, y in ((-.052, -.050), (-.020, -.064), (.014, -.056), (.044, -.044)):
        g.limb([q(x, .02), q(x + .002, y * .5), q(x + .006, y)], S.h * .026, S.h * .024, '#e2d3b0')
        g.ellipse(*q(x + .006, y), S.h * .009, S.h * .006, '#a88a5a', width=g.width * .5)
    g.poly([q(-.078, 0), q(.070, 0), q(.076, .100), q(.050, .128), q(-.056, .128), q(-.084, .100)], c)
    g.poly([q(-.080, -.002), q(.072, -.002), q(.050, .052), q(-.056, .052)], '#9a6a40')


# ================================================================ MED-08: nhà trú ở Anh
@asset('HC-CHR-082', 'Bà quản nhà: cao, khăn lúp, tạp dề trắng, chùm chìa khóa bên hông', era='MED', base='HC-MOT-002',
       basis='quản nhà ở trại phong nước Anh thế kỷ 14: áo len dài sẫm, khăn lúp trắng phủ cằm, tạp dề vải lanh, chùm chìa khóa sắt')
def joan():
    c = '#3f4a5c'
    return dict(build=ng(NU, h=1.03, head=.108, neck=.044, torso=.276, shoulder=.060, hip=.052, hunch=-3, arm_w=.026, leg_w=.031, hand=.022, jaw=.70, long=1.12, wide=.88, eye=.90, age=.7, nose=1.2), skin='#e8c3a0', sleeve=c, cuff=1.1, trouser='#33303a', shoe='#2a2426', hair_c='#8a8078', gait='HC-MOT-018',
                wear=[*dam(c, dai=.450, eo=.044, nguc=.054, hong=.058, loe=.108), ('skirt', A.tap_de, dict(c='#f2eee2', dai=.36, q0=.24, q1=1.02)), ('skirt', D.chum_khoa, dict(v=.024, n=5, big=1.2)), ('hat', M.khan_lup, dict(c='#f2eee2'))])


@asset('HC-CHR-083', 'Thầy thuốc trung cổ: áo thụng gọn gàng, túi da rút dây đeo hông, găng tay trái không tháo', era='MED', base='HC-MOT-001',
       basis='thầy thuốc đi khám ở Anh thế kỷ 14: áo dài cổ kín chỉ vài cúc ở cổ, mũ ôm đầu có nắp nhỏ, túi da rút dây đeo hông (cặp da có khóa là đồ thế kỷ 19); một tay găng da là chi tiết của vai')
def walter():
    c = '#4d2f3a'
    return dict(build=ng(NAM, h=1.0, head=.108, neck=.050, shoulder=.064, hunch=-2, arm_w=.027, leg_w=.031, hand=.022, jaw=.60, long=1.12, wide=.88, eye=.84, nose=1.2, brow_w=1.0), skin='#e6bf98', sleeve=c, cuff=1.0, trouser='#2a2428', shoe='#1f1a1c', hair_c='#5a4a40', gait='HC-MOT-024',
                wear=[('trunk', A.ao_suong, dict(c=c, dai=.445, vai=.054, nguc=.058, eo=.052, hong=.058, loe=.094, nep=3, vien='#2a1a22')), ('trunk', P.buttons, dict(c='#c9a24a', n=3, v=.014, lo=.70, hi=.90)), ('collar', P.stand_collar, dict(c='#efe8d8', h=.036)), ('skirt', P.belt, dict(c='#1f1a1c', u=.10, w=.018, half=.056, buckle='#c9a24a')), ('hair', M.mu_coif, dict(c='#f2eee2')), ('hat', _mu_nap, {}),
                      ('far_arm', A.gang, dict(side='f', c='#2f2420', co=1.42, w=1.25)), ('skirt', U.tui_rut, dict(c='#9a5c34', u=.10, v=-.062))])


def _mu_nap(g, S, c='#7d2f35'):
    """Mũ tròn thấp của người có học."""
    from ...core.draw import shade
    with g.at(*S.skull(0, .56), rot=S.roll):
        r = S.r
        g.poly([(-r * .92, 0), (-r * .84, -r * .46), (-r * .40, -r * .74), (r * .40, -r * .74), (r * .84, -r * .46), (r * .92, 0)], c, smooth=False)
        g.line([(-r * .94, -r * .04), (r * .94, -r * .04)], r * .14, shade(c, -.3))


def _nguoi_tron(k):
    if k == 0:      # Tom: to lớn, vai rộng, mũ trùm
        c = '#7a6a48'
        return dict(build=ng(NAM, h=1.10, head=.104, neck=.012, torso=.300, shoulder=.118, hip=.066, belly=.020, arm_w=.046, leg_w=.046, hand=.036, foot=.096, jaw=.98, wide=1.04), skin='#e0ac80', blush='#cf6f56', sleeve=c, sleeve_len=.60, trouser='#4f4a3c', shoe='#3a2c20', hair_c='#8a5a32', gait='HC-MOT-025',
                    wear=[*ao_ngan(c, None, dai=.17, nguc=.096, eo=.084, hong=.078, loe=.094, lung='#3a2c20', bung=.082), ('hair', M.toc_bup, dict(c='#8a5a32', dai=.32)), ('face', P.stubble, dict(c='#8a5a32', a=.4)), ('collar', P.hood_down, dict(c='#5f4a34'))])
    if k == 1:      # Alice: tóc cắt vội, váy cưới nhuộm nâu
        c = '#7d5a3c'
        return dict(build=ng(NU, h=.93, neck=.052, shoulder=.050), skin='#f0cda8', blush='#df8f7c', lash=True, sleeve=c, trouser='#5a4030', shoe='#3a2c20', hair_c='#a8683a', gait='HC-MOT-017',
                    wear=[('far_arm', P.wide_sleeve, dict(side='f', c=c, drop=.17, start=1., lining='#d9c49a')), *dam(c, dai=.455, eo=.036, nguc=.048, hong=.054, loe=.128, vien='#d9c49a', nep=4), ('collar', P.sash, dict(c='#d9c49a', u=.06, w=.020, half=.044, tail=.22)), ('hair', M.trom_toc, dict(c='#a8683a')), ('near_arm', P.wide_sleeve, dict(side='n', c=c, drop=.17, start=1., lining='#d9c49a'))])
    if k == 2:      # bà góa trùm khăn, giỏ gà
        c = '#5b5260'
        return dict(build=ng(BA, h=.82, hunch=19), skin='#dcae88', sleeve=c, trouser='#3f3a40', shoe='#33282a', hair_c='#c9c2b6', gait='HC-MOT-019',
                    wear=[*dam(c, dai=.42, eo=.054, nguc=.056, hong=.064, loe=.098), ('hat', M.khan_trum, dict(c='#8d8478', phu=.14)), ('near_arm', D.xo, dict(c='#a98748', w=.15, h=.085, quai=.06, chat='#e8e0cc', dai='#6b4a2c'))])
    if k == 3:      # người hát rong, đàn đeo lưng, mũ lông chim
        c = '#a8452f'
        return dict(build=ng(NAM, h=1.0, neck=.054, shoulder=.056, arm_w=.025, leg_w=.027, jaw=.58, long=1.12), skin='#ecc39c', sleeve=c, trouser='#3f5a4c', shoe='#5a3a24', hair_c='#33241c', gait='HC-MOT-022',
                    wear=[('back', D.dan_lung, dict(c='#9a5a30')), *ao_ngan(c, '#e2b04a', dai=.13, nguc=.056, eo=.046, hong=.050, loe=.066, lung='#3a2c20', bung=.050), ('trunk', P.strap, dict(c='#3a2c20')), ('hair', M.toc_bup, dict(c='#33241c', dai=.44)), ('hat', _mu_long_chim, {})])
    if k == 4:      # thầy tu bỏ dòng, đầu cạo giữa
        c = '#4a4038'
        return dict(build=ng(NAM, h=.95, head=.122, neck=.024, shoulder=.070, belly=.036, jaw=.90, wide=1.04), skin='#e8bd96', blush='#d98468', sleeve=c, trouser='#33302c', shoe='#8a6a42', hair_c='#5a4030', gait='HC-MOT-017',
                    wear=[('trunk', A.ao_suong, dict(c=c, dai=.435, vai=.062, nguc=.074, eo=.078, hong=.082, loe=.112)), ('skirt', P.belt, dict(c='#e2d3b0', u=.10, w=.016, half=.074, knot=True)), ('collar', P.hood_down, dict(c=c)), ('hair', M.dau_troc, dict(c='#5a4030', da='#e8bd96')), ('hair', P.bald_fringe, dict(c='#5a4030')), *hai_tay(P.wide_sleeve, c=c, drop=.10)])
    if k == 5:      # cậu bé học việc bỏ trốn
        c = '#6f8a7a'
        return dict(build=be(11), skin='#f0cba6', blush='#e58f78', sleeve=c, sleeve_len=.8, trouser='#6b5a40', shoe='#4a3322', hair_c='#c98f4a', gait='HC-MOT-022', wear=[*ao_ngan(c, None, dai=.15, nguc=.056, eo=.052, hong=.056, loe=.068, lung='#4a3322'), ('hair', P.shaggy, dict(c='#c98f4a')), ('back', D.bao_lung, dict(w=.10, h=.13, c='#b9a57c', top=.98))])
    if k == 6:      # người chép sách gầy, sách ôm ngực
        c = '#2f3a4c'
        return dict(build=ng(NAM, h=1.04, head=.110, neck=.064, shoulder=.048, arm_w=.022, leg_w=.026, hunch=9, jaw=.54, long=1.14, wide=.86, eye=.9, age=.5), skin='#e8c8a8', sleeve=c, trouser='#2a2a30', shoe='#1f1a1c', hair_c='#8a8078', gait='HC-MOT-018',
                    wear=[('back', A.dat_tay, dict(side='n', x=.105, y=-.135)), ('back', A.dat_tay, dict(side='f', x=.090, y=-.165)), ('trunk', A.ao_suong, dict(c=c, dai=.425, vai=.048, nguc=.050, eo=.048, hong=.054, loe=.088)), ('hair', M.mu_coif, dict(c='#e8e2d0')), ('hat', P.ledger, dict(c='#7d2f35'))])
    if k == 7:      # lính cũ một chân, nạng
        c = '#8a7a5a'
        return dict(build=ng(NAM, h=.98, shoulder=.082, hunch=7, jaw=.88, age=.4), skin='#d9a67c', sleeve=c, trouser='#5b4f40', shoe='#33282a', hair_c='#4a3a30', gait='HC-MOT-020',
                    wear=[('far_leg', D.giau_cang, {}), ('near_leg', D.chan_go, dict(ong='#5b4f40')), *ao_ngan(c, None, dai=.16, nguc=.070, eo=.060, hong=.060, loe=.074, lung='#33282a', nep=1), ('trunk', P.quilt, dict(c=c)), ('hair', P.cap_hair, dict(c='#4a3a30')), ('face', P.beard, dict(c='#4a3a30', length=.26, w=.8)), ('hat', D.nang, {})])
    c = '#a8703c'   # bà nấu bếp to béo, muôi
    return dict(build=ng(NU, h=.91, head=.126, neck=.010, shoulder=.088, hip=.078, belly=.040, arm_w=.040, leg_w=.044, jaw=1.0, wide=1.08, age=.4), skin='#e8b892', blush='#d9644c', sleeve=c, sleeve_len=.48, trouser='#5a4030', shoe='#3a2c20', hair_c='#6b4a34', gait='HC-MOT-025',
                wear=[('back', A.dat_tay, dict(side='n', x=.185, y=-.110)), *dam(c, dai=.40, eo=.076, nguc=.080, hong=.086, loe=.120), ('skirt', A.tap_de, dict(c='#e2d8c2', dai=.27, hong=.086, loe=.104)), ('hat', M.khan_lup, dict(c='#e8e0cc')), ('hat', _muoi_go, {})])


def _mu_long_chim(g, S, c='#3f5a4c'):
    from ...core.draw import smooth_path
    r = P._rear(S)
    with g.at(*S.skull(0, .50), rot=S.roll - 8 * S.f):
        h = S.r
        g.poly([(-h * 1.0, 0), (-h * .80, -h * .50), (0, -h * .78), (h * .80, -h * .50), (h * 1.0, 0)], c, smooth=True)
        g.poly([(S.f * h * 1.42, -h * .10), (S.f * h * .10, -h * .22), (-S.f * h * 1.02, -h * .06), (-S.f * h * .9, h * .10), (S.f * h * .2, h * .02)], '#33483e', smooth=False)
        g.path(smooth_path([(-S.f * h * .70, -h * .20), (-S.f * h * 1.10, -h * .95), (-S.f * h * 1.70, -h * 1.30), (-S.f * h * 1.45, -h * .72), (-S.f * h * .90, -h * .14)], True), '#e2b04a')


def _muoi_go(g, S):
    h = S.pts['ha_n']
    q = A.khung(S, *h)
    D.day(g, S, [q(-.012, .05), q(.046, -.115)], .013, '#a87e4a')
    g.ellipse(*q(.054, -.137), S.h * .024, S.h * .030, '#8a6238')


@asset('HC-CHR-084', 'Nhóm người trốn trong nhà phong, 9 dáng', era='MED', base='HC-MOT-016',
       basis='người Anh thế kỷ 14 đủ hạng: nông nô, cô dâu bỏ trốn váy nhuộm vỏ cây, bà góa, người hát rong, thầy tu bỏ dòng, cậu học việc, người chép sách, lính cũ chân gỗ, bà nấu bếp')
def nguoi_tron(kieu=0):
    return bo('HC-CHR-084', _nguoi_tron, 9, kieu)


# ================================================================ WW1-01: hai vai đã có mã, làm thêm bộ dạng ở hồi ba
@asset('HC-CHR-085', 'Lành ngày về làng: áo dạ dài, mũ nỉ cũ, kèn đeo lưng, tay nải (vai đã có áo thợ ở HC-CHR-001)', era='WW1', base='HC-MOT-010',
       basis='lính thợ hồi hương 1919 mặc áo dạ cũ phát lại, mũ nỉ thường dân, khăn len; kèn là vật bác Tư Kèn trao trong kịch bản')
def lanh_ve():
    c = '#5b5a4c'
    return dict(build=dict(h=1.08, head=.105, neck=.050, torso=.282, shoulder=.058, hip=.044, arm_w=.028, leg_w=.031, hand=.021, tilt=.018, hunch=5, long=1.14, wide=.90, jaw=.62, eye=1.04, nose=1.1, brow_w=.85, age=.12), skin='#e2bf94', sleeve=c, cuff=1.25, trouser='#4a4030', shoe='#3a2a20', hair_c='#231d1c', gait='HC-MOT-018',
                wear=[('back', _ken_lung, {}), *ao_khoac(c, inner='#8a4a3a', dai=.33, nguc=.062, eo=.058, hong=.060, loe=.086, ve=.30, nep=0), ('collar', P.muffler, dict(c='#8a4a3a', wraps=1, tail=.20)), ('trunk', P.strap, dict(c='#6b5638')), ('hair', P.cap_hair, dict(c='#231d1c', line=50, part=-22)), ('hat', P.felt_hat, dict(c='#6b6250')), ('near_arm', _tui_xach, {})])


def _ken_lung(g, S, c='#c9973a'):
    """Kèn đồng nhỏ đeo sau lưng, loa hướng xuống."""
    from ...core.draw import shade, smooth_path
    p = S.trunk(.52, -.076)
    with g.at(*p, rot=(18) * S.f):
        q = A.khung(S, 0, 0)
        D.day(g, S, [q(.0, -.190), q(.0, .060)], .015, c)
        g.path(smooth_path([q(-.012, .040), q(.012, .040), q(.022, .100), q(.064, .150), q(-.064, .150), q(-.022, .100)], True), c)
        import skia
        for w, col in ((S.h * .013 + g.width, '#1b1820'), (S.h * .013, c)):
            a, b = q(-.055 * S.f, -.100), q(.0, .010)
            g.c.drawOval(skia.Rect.MakeLTRB(min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), g.stroke_paint(col, w))
        g.line([q(-.056, .148), q(.056, .148)], S.h * .010, shade(c, .3))


def _tui_xach(g, S, c='#a88a5e'):
    """Tay nải buộc túm xách tay."""
    from ...core.draw import shade, smooth_path
    q = D.treo(S, 'n')
    g.poly([q(-.016, .004), q(-.034, -.026), q(0, -.012), q(.036, -.026), q(.016, .004)], shade(c, .12), smooth=True)
    g.path(smooth_path([q(0, .004), q(.060, .034), q(.066, .090), q(.030, .120), q(-.040, .120), q(-.072, .086), q(-.056, .030)], True), c)
    if g.detail > .3:
        g.curve([q(-.040, .046), q(0, .066), q(.046, .046)], g.width * .6, shade(c, -.4))


@asset('HC-CHR-086', 'Cô Gấm ngồi quán đêm đông: khăn mỏ quạ, áo bông chần, giỏ ấm tích (vai đã có nón ở HC-CHR-007)', era='WW1', base='HC-MOT-001',
       basis='phụ nữ Bắc Bộ mùa rét đầu thế kỷ 20: khăn vuông mỏ quạ đen, áo bông chần quả trám, váy thâm, giỏ mây ủ ấm tích của hàng nước')
def gam_dem():
    c = '#6d4a5a'
    return dict(build=dict(h=.92, head=.118, neck=.050, torso=.276, shoulder=.056, hip=.056, hunch=-4, arm_w=.029, leg_w=.030, hand=.019, long=1.03, wide=.92, jaw=.60, eye=1.18, nose=.8, brow_w=.72, lip=.9), skin='#efcda2', blush='#dd8468', lash=True, eye_in=True, sleeve=c, cuff=1.3, trouser='#26221f', shoe_type='clog', shoe='#a87e4a', hair_c='#1f1a19', gait='HC-MOT-024',
                wear=[('trunk', P.torso, dict(c=c, chest=.064, waist=.058, hip=.062)), ('skirt', A.vay, dict(c='#2b2626', dai=.40, eo=.052, hong=.060, loe=.094)), ('skirt', A.vay, dict(c=c, dai=.09, eo=.058, hong=.064, loe=.074, nep=0, vien='#3a2a34')), ('trunk', P.quilt, dict(c=c, n=4)), ('collar', P.stand_collar, dict(c='#3a2a34', h=.036)), ('collar', _vet_muc, {}),
                      ('hat', M.khan_trum, dict(c='#3a3340', mo=1., tran=46, cam=-64, duoi=True, rong=1.06, vien='#8a7f98')), ('near_arm', _gio_am, {})])


def _vet_muc(g, S, c='#2a2f55'):
    for u, v, r in ((-.02, .040, .012), (.10, .050, .007), (-.10, .030, .006)):
        g.ellipse(*S.trunk(u, v), S.h * r, S.h * r * .85, c, outline=False, shade_k=0)


def _gio_am(g, S, c='#b08a50'):
    """Giỏ mây ủ ấm tích, vòi ấm và nắp ló ra."""
    from ...core.draw import shade, smooth_path
    len_ = D.tren_san(S, 'n', .20)
    q0 = D.treo(S, 'n')
    q = lambda x, y: q0(x, y - len_)
    g.curve([q(-.050, .072), q(-.030, .010), q0(0, 0), q(.030, .010), q(.050, .072)], S.h * .010 + g.width, '#1b1820')
    g.curve([q(-.050, .072), q(-.030, .010), q0(0, 0), q(.030, .010), q(.050, .072)], S.h * .010, shade(c, -.2))
    g.path(smooth_path([q(-.034, .078), q(-.026, .052), q(0, .044), q(.026, .052), q(.034, .078)], True), '#e8e0cc')
    g.ellipse(*q(0, .042), S.h * .009, S.h * .008, '#3f5a8a', width=g.width * .6)
    g.limb([q(.036, .100), q(.066, .088), q(.082, .064)], S.h * .020, S.h * .012, '#e8e0cc')
    g.path(smooth_path([q(-.058, .074), q(.058, .074), q(.068, .130), q(.050, .186), q(-.050, .186), q(-.068, .130)], True), c)
    if g.detail > .28:
        for y in (.100, .130, .160):
            g.curve([q(-.062, y), q(0, y + .006), q(.062, y)], g.width * .6, shade(c, -.4))


# ================================================================ WW1-02: cây thước ở làng Vạc
@asset('HC-CHR-087', 'Lý Khoan: khăn xếp, áo the đen, ô đen kẹp nách', era='WW1', base='HC-MOT-001',
       basis='chức dịch làng Bắc Bộ thời Pháp thuộc: khăn đóng, áo the thâm ngoài áo trắng, quần trắng ống rộng, giày Gia Định, ô đen')
def ly_khoan():
    c = '#26242e'
    return dict(build=ng(NAM, h=1.09, head=.101, neck=.058, shoulder=.054, torso=.276, thigh=.250, shin=.248, arm_w=.024, leg_w=.028, hand=.021, jaw=.56, long=1.16, wide=.85, nose=1.25, eye=.86, age=.45, brow_w=.9), skin='#e2b588', sleeve=c, trouser='#e8e2d2', shoe='#1f1b20', hair_c='#4a423e', gait='HC-MOT-024',
                wear=[*hai_quan('#e8e2d2', b=1.90, w0=1.5, w1=2.0), ('trunk', A.ao_suong, dict(c=c, dai=.31, vai=.052, nguc=.056, eo=.050, hong=.054, loe=.074, nep=1)), ('collar', P.stand_collar, dict(c='#efe9da', h=.030)), ('trunk', P.buttons, dict(c='#c9a24a', n=3, v=.030, lo=.42, hi=.92)),
                      ('hair', P.cap_hair, dict(c='#4a423e', line=54)), ('hat', M.khan_xep, dict(c='#33303e', toc='#4a423e')), ('face', M.ria, dict(c='#4a423e', w=1., day=.06)), ('face', P.wisp_beard, dict(c='#4a423e', n=1, length=.62, w=.10)), ('hat', D.o_nach, {})])


@asset('HC-CHR-088', 'Phó Bền: thợ mộc lùn vai rộng, tóc búi cài bút chì đỏ', era='WW1', base='HC-MOT-001',
       basis='thợ mộc làng Bắc Bộ đầu thế kỷ 20: tóc còn búi, áo cánh nâu cộc tay, quần lửng, chân đất, đục giắt lưng')
def pho_ben():
    c = '#5b4a58'
    da = '#c08558'
    return dict(build=ng(NAM, h=.86, head=.130, neck=.010, torso=.300, thigh=.198, shin=.196, shoulder=.116, hip=.060, arm_w=.044, leg_w=.044, hand=.035, foot=.096, jaw=.98, wide=1.06, nose=1.2, brow_w=1.5, eye=.88), skin=da, sleeve=c, sleeve_len=.40, trouser=DA(da), shoe_type='bare', hair_c='#1f1a19', gait='HC-MOT-018',
                wear=[*hai_quan('#3f3830', b=1.25, w0=1.4, w1=1.6), *ao_ngan(c, None, dai=.09, nguc=.096, eo=.080, hong=.074, loe=.080), ('trunk', P.open_front, dict(c=c, inner=DA(da), w=.018, lo=.02)), ('skirt', P.belt, dict(c='#a8895a', u=.02, w=.022, half=.078, knot=True)), ('skirt', P.tool_sheath, dict(u=.02, v=-.060)),
                      ('hair_back', M.cai_toc, dict(c='#c8372c', x=.50, y=1.24, dai=1.6, goc=14, w=.12, ngoi='#2a2224')), ('hair', M.bui_lech, dict(c='#1f1a19', x=-.10, y=1.20, r=.40, buoc='#6d3f2c')), ('face', P.stubble, dict(c='#1f1a19', a=.35))])


@asset('HC-CHR-089', 'Trai làng áo vá, cõng em gái trên lưng', era='WW1', base='HC-MOT-001',
       basis='nông dân nghèo Bắc Bộ 1916: áo cánh vá vai, quần xắn, chân đất, khăn đầu rìu; em nhỏ hai trái đào')
def nho():
    c = '#7a5a40'
    da = '#c08656'
    return dict(build=ng(NAM, h=.98, head=.114, neck=.038, shoulder=.076, hunch=11, arm_w=.029, leg_w=.034, hand=.027, foot=.090, jaw=.74, eye=1.04), skin=da, sleeve=c, sleeve_len=.55, trouser=DA(da), shoe_type='bare', hair_c='#1f1a19', gait='HC-MOT-025',
                wear=[('back', D.em_cong, dict(da='#d9a273')), ('back', A.dat_tay, dict(side='n', x=-.035, y=-.190, luon=True)), *hai_quan('#3f3a34', b=1.35, w0=1.35, w1=1.5, xan=True), *ao_ngan(c, None, dai=.10, nguc=.064, eo=.056, hong=.056, loe=.062, lung='#a8895a'), ('trunk', P.patch, dict(c='#a88a62', u=.84, v=-.030, s=.028)), ('trunk', P.patch, dict(c='#5d6b72', u=.40, v=.022, s=.022)),
                      ('hair', M.khan_dau_riu, dict(c='#4a3f38')), ('near_arm', D.em_tay, dict(da='#d9a273'))])


# ================================================================ WW1-03: nữ phu gùi Carnia
def _bang_do(g, S, side='n', vach=3):
    """Băng tay đỏ: số đơn vị vẽ thành vạch đếm, không phải phù hiệu thật."""
    P.arm_ring(g, S, side, c='#c8372c', a=.30, b=.84, w=1.60)
    if g.detail > .3:
        a, b = P._arm_at(S, side, .36), P._arm_at(S, side, .78)
        for i in range(vach):
            x, y = a[0] + (b[0] - a[0]) * (.2 + .3 * i), a[1] + (b[1] - a[1]) * (.2 + .3 * i)
            g.line([(x - S.h * .010, y), (x + S.h * .010, y)], g.width * .9, '#f6ecd6')


@asset('HC-CHR-090', 'Nữ phu gùi Carnia: khăn đen, váy dài, gùi gerla, gậy sắt, băng tay đỏ vạch đếm', era='WW1', base='HC-MOT-004',
       basis='ảnh portatrici carniche 1915–1917: khăn đen buộc gáy, áo sẫm, váy dài, tạp dề, tất len, gùi gerla đan nan; băng tay đỏ có số được thay bằng vạch đếm')
def marta():
    c = '#4a4550'
    return dict(build=ng(NU, h=1.02, head=.110, neck=.036, torso=.272, shoulder=.076, hip=.054, hunch=9, arm_w=.032, leg_w=.036, hand=.025, jaw=.78, eye=.92, nose=1.1, brow_w=1.0, age=.2), skin='#e6bd96', blush='#d07a60', sleeve=c, cuff=1.1, trouser='#8a8478', shoe='#5a4a3c', hair_c='#2f2624', gait='HC-MOT-025',
                wear=[('back', D.gui, dict(c='#a8824a', w=.19, h=.27, chat='#d9cba8', cao=.07)), *dam(c, dai=.41, eo=.050, nguc=.060, hong=.062, loe=.106), ('skirt', A.tap_de, dict(c='#6d7078', dai=.31, yem=False)), ('trunk', D.quai_vai, dict(c='#5a4028')), ('hair', P.kerchief, dict(c='#1f1c22', line=46, puff=.18)), ('hat', D.gay, dict(c='#6d7078', tren=.10, w=.012)), ('near_arm', _bang_do, {})])


@asset('HC-CHR-091', 'Bà già gùi hàng Carnia: lưng cong, tẩu nhỏ, tay chắp sau', era='WW1', base='HC-MOT-002',
       basis='phụ nữ lớn tuổi vùng núi Friuli: khăn buộc cằm, khăn len vai, tạp dề, giày vải khâu (scarpet); tẩu nhỏ là chi tiết của vai')
def rosa():
    c = '#5a4a44'
    return dict(build=ng(BA, h=.84, head=.128, neck=.050, torso=.262, shoulder=.056, hip=.058, hunch=36, arm_w=.026, leg_w=.033, hand=.024, jaw=.66, nose=1.5, eye=.90), skin='#dba982', blush='#cf6f56', sleeve=c, trouser='#a39a88', shoe='#33303a', hair_c='#d9d4ca', gait='HC-MOT-019',
                wear=[*dam(c, dai=.40, eo=.054, nguc=.058, hong=.066, loe=.104), ('skirt', A.tap_de, dict(c='#8a8f9a', dai=.29, yem=False)), ('hair', M.khan_vuong, dict(c='#7d3b34', dom='#e2c98a')), ('over', A.khan_vai, dict(c='#8a7a5e', dai=.15, tua=True)), ('face', M.tau_ngan, {})])


# ================================================================ WW1-04: cây lê ở Flanders
@asset('HC-CHR-092', 'Thợ Hoa ở Flanders: mũ da vạt tai, áo bông, tay áo dài hơn tay', era='WW1', base='HC-MOT-001',
       basis='ảnh Chinese Labour Corps 1917–1919: áo bông chần xanh sẫm cài vạt, quần độn buộc gấu, mũ lót lông có vạt tai; thẻ số không vẽ')
def tao_nhi():
    c = '#3f566e'
    return dict(build=ng(NAM, h=.97, head=.120, neck=.030, torso=.274, shoulder=.074, arm_w=.036, leg_w=.040, hand=.022, jaw=.84, wide=1.02, eye=1.02, nose=.85), skin='#dcab7c', blush='#cf7f5a', sleeve=c, sleeve_len=1., cuff=1.5, trouser='#4a4c50', shoe='#2a2628', hair_c='#1c1718', gait='HC-MOT-017',
                wear=[('far_arm', _tay_dai, dict(side='f', c=c)), *hai_quan('#4a4c50', b=1.84, w0=1.7, w1=1.85, tum=True), ('trunk', P.torso, dict(c=c, chest=.080, waist=.078, hip=.076)), ('skirt', A.vay, dict(c=c, dai=.13, eo=.076, hong=.078, loe=.086, nep=0)), ('trunk', P.quilt, dict(c=c, n=4)), ('collar', P.stand_collar, dict(c='#33475a', h=.040)), ('collar', _khuy_vai, {}), ('skirt', P.belt, dict(c='#6d5a42', u=.04, w=.020, half=.080, knot=True)),
                      ('hair', P.cap_hair, dict(c='#1c1718')), ('hat', M.mu_da_mem, dict(c='#6b4a30', vanh='#a88a62', chop=.52, tai=True)), ('hat', _vat_tai, {}), ('near_arm', _tay_dai, dict(side='n', c=c))])


def _tay_dai(g, S, side='n', c='#3f566e'):
    """Tay áo dài hơn tay: ống rũ quá đầu ngón."""
    from ...core.draw import shade
    c = shade(c, -.16) if side == 'f' else c
    e, h = P._arm_at(S, side, 1.5), S.pts['ha_' + side]
    w = S.b['arm_w'] * S.h
    d = ((h[0] - e[0]) ** 2 + (h[1] - e[1]) ** 2) ** .5 or 1.
    u = (h[0] - e[0]) / d, (h[1] - e[1]) / d
    b = h[0] + u[0] * S.h * .020, h[1] + u[1] * S.h * .014 + S.h * .030
    g.limb([e, h, b], w * 1.55, w * 1.75, c)
    if g.detail > .3:
        g.curve([(h[0] - w * .7, h[1] - w * .1), (h[0], h[1] + w * .2), (h[0] + w * .7, h[1] - w * .1)], g.width * .7, shade(c, -.4))


def _khuy_vai(g, S):
    pts = [S.trunk(.98, .022), S.trunk(.84, -.010), S.trunk(.76, -.046), S.trunk(.20, -.058)]
    g.curve(pts, g.width * 1.6, '#22303e')
    for p in (S.trunk(.88, .000), S.trunk(.76, -.046), S.trunk(.46, -.054)):
        g.line([(p[0] - S.h * .012, p[1]), (p[0] + S.h * .012, p[1])], S.h * .008, '#d9c49a')


def _vat_tai(g, S, c='#6b4a30', l='#c9ab7c'):
    """Hai vạt tai mũ xòe ngang như tai thỏ: nét nhận ra từ bóng dáng."""
    from ...core.draw import smooth_path
    for s in (-1, 1):
        a, b = S.skull(s * .92, .52), S.skull(s * .96, .22)
        t = S.skull(s * 1.75, .06 + .05 * s)
        m = S.skull(s * 1.50, -.18)
        g.path(smooth_path([a, S.skull(s * 1.40, .42), t, m, b], True), c)
        g.path(smooth_path([S.skull(s * 1.10, .38), S.skull(s * 1.38, .30), S.skull(s * 1.56, .06), S.skull(s * 1.42, -.04), S.skull(s * 1.10, .22)], True), l, width=g.width * .6)


def _achiel(k):
    c = '#5b6350'
    chung = dict(sleeve=c, trouser='#4a4238', shoe='#a98a58', shoe_type='boot')
    if not k:       # bản trẻ 1919
        return dict(chung, build=ng(NAM, h=1.03, head=.108, neck=.022, torso=.286, shoulder=.108, hip=.054, arm_w=.039, leg_w=.040, hand=.031, foot=.092, jaw=.94, nose=1.2, brow_w=1.4), skin='#e6b48c', blush='#d0745a', hair_c='#7a4f30', gait='HC-MOT-017',
                    wear=[*[(f'{t}_leg', P.clog, dict(side=t[0])) for t in ('far', 'near')], *ao_khoac(c, inner='#d9d3c2', dai=.12, nguc=.088, eo=.074, hong=.066, loe=.076, ve=.26), ('collar', P.muffler, dict(c='#a8452f', wraps=1, tail=.10, w=.042)), ('hair', P.cap_hair, dict(c='#7a4f30')), ('face', P.moustache, dict(c='#7a4f30', w=1.)), ('hat', P.flat_cap, dict(c='#5a4a3c', y=.52, k=1.08))])
    return dict(chung, build=ng(ONG, h=.98, head=.114, neck=.026, torso=.280, shoulder=.100, hip=.060, belly=.024, hunch=15, arm_w=.036, leg_w=.038, hand=.031, foot=.092, jaw=.94, wide=1.0, nose=1.6), skin='#dba682', blush='#c96a54', hair_c='#d3cdc2', gait='HC-MOT-019',     # bản già 1953
                wear=[*[(f'{t}_leg', P.clog, dict(side=t[0])) for t in ('far', 'near')], *ao_khoac(c, inner='#a8452f', dai=.14, nguc=.084, eo=.080, hong=.074, loe=.084, ve=.24), ('collar', P.waistcoat, dict(c='#6d5040', shirt='#d9d3c2', chain='#c9a24a')), ('hair', P.cap_hair, dict(c='#d3cdc2', line=62)), ('face', P.moustache, dict(c='#d3cdc2', w=1.1, droop=.4)), ('hat', P.flat_cap, dict(c='#4a4a52', y=.56, k=1.08)), ('hat', P.cane, dict(length=.56, c='#6b4a30'))])


@asset('HC-CHR-093', 'Chủ trại Flanders đội mũ lưỡi trai vải: bản trẻ 1919 (dáng 0) và bản già 1953 (dáng 1)', era='WW1', base='HC-MOT-001',
       basis='nông dân Tây Flanders: mũ lưỡi trai vải (chưa có nguồn cho mũ nồi), áo khoác vải bông gân, khăn cổ, guốc gỗ; hai tuổi cách nhau 34 năm')
def achiel(kieu=0):
    return bo('HC-CHR-093', _achiel, 2, kieu)


def _hop_om(g, S, c='#b98a3e'):
    """Bình đồng làm từ vỏ đạn ôm trước ngực: hình trụ loe miệng, khía hoa cúc."""
    from ...core.draw import shade
    q = A.khung(S, *S.trunk(.50, .085))
    g.poly([q(-.034, -.110), q(.034, -.110), q(.026, -.084), q(.032, .070), q(-.032, .070), q(-.026, -.084)], c)
    for y in (-.084, .050):
        g.line([q(-.030, y), q(.030, y)], S.h * .008, shade(c, .35))
    if g.detail > .3:
        for i in range(8):
            import math
            a = math.pi * i / 4
            g.line([q(0, -.014), q(math.cos(a) * .022, -.014 + math.sin(a) * .022)], g.width * .9, shade(c, -.45))


@asset('HC-CHR-094', 'Cô sinh viên 1975: tóc ngắn, áo len rộng, ôm bình đồng', era='WW1', base='HC-MOT-011',
       basis='thời trang trẻ Bỉ giữa thập niên 1970: áo len chui đầu quá cỡ, quần ống loe, tóc cắt ngắn; bình đồng vỏ đạn là đạo cụ của phim')
def leen():
    c = '#c98a3a'
    return dict(build=ng(NU, h=.98, head=.116, neck=.044, torso=.262, thigh=.244, shin=.242, shoulder=.068, arm_w=.036, leg_w=.032, hand=.020, foot=.076, jaw=.62, eye=1.12), skin='#f2d0ae', blush='#e2907c', lash=True, sleeve=c, cuff=1.7, trouser='#3f5670', shoe='#6b4a34', hair_c='#6b4a30', gait='HC-MOT-017',
                wear=[('back', A.dat_tay, dict(side='n', x=.120, y=-.130)), ('back', A.dat_tay, dict(side='f', x=.100, y=-.185)), *hai_quan('#3f5670', b=1.94, w0=1.25, w1=2.3), ('trunk', P.torso, dict(c=c, chest=.080, waist=.084, hip=.078)), ('skirt', A.vay, dict(c=c, dai=.07, eo=.080, hong=.080, loe=.078, nep=0, vien='#a86a2a')), ('collar', P.turtleneck, dict(c='#a86a2a', h=.070)),
                      ('hair', M.toc_bup, dict(c='#6b4a30', dai=.30, mai=.5)), ('hat', _hop_om, {})])


# ================================================================ WW1-05: hàng người trước tiệm bà Vogel
@asset('HC-CHR-095', 'Bà chủ tiệm: áo khoác mặc trong nhà, tay quấn vải, chùm chìa khóa', era='WW1', base='HC-MOT-011',
       basis='thành phố Đức mùa đông củ cải 1916–1917: áo dạ dài mặc trong nhà, khăn len vai, tay quấn giẻ chống cước, chìa khóa tiệm đeo thắt lưng')
def vogel():
    c = '#4a5248'
    return dict(build=ng(BA, h=.83, head=.128, neck=.020, torso=.258, shoulder=.058, hip=.054, hunch=11, arm_w=.032, leg_w=.034, hand=.026, jaw=.70, nose=1.35, eye=.86, brow_w=1.1), skin='#e2bc9a', blush='#cf8068', sleeve=c, cuff=1.2, trouser='#5a5650', shoe='#2a2628', hair_c='#b9b2a6', gait='HC-MOT-018',
                wear=[('trunk', A.vay, dict(c='#33303a', dai=.43, eo=.054, hong=.064, loe=.096)), *ao_khoac(c, inner='#8a8f9a', dai=.32, nguc=.066, eo=.064, hong=.068, loe=.092, ve=0, cuc='#1f1c1e', n=5), ('collar', P.muffler, dict(c='#7d5a62', wraps=2, tail=.12)), ('skirt', P.belt, dict(c='#33282a', u=.10, w=.018, half=.068)), ('skirt', D.chum_khoa, dict(v=.030, n=6, big=1.3)),
                      ('hair', P.bun, dict(c='#b9b2a6', x=-.30, y=1.02, r=.34)), ('hair', P.cap_hair, dict(c='#b9b2a6', line=54, part=0.)), *hai_tay(_quan_tay, c='#e2dac6')])


def _quan_tay(g, S, side='n', c='#e2dac6'):
    """Bàn tay quấn vải, ngón ló ra, đuôi vải buông."""
    from ...core.draw import shade
    c = shade(c, -.14) if side == 'f' else c
    P.arm_ring(g, S, side, c=c, a=1.52, b=1.96, w=1.45)
    h = S.pts['ha_' + side]
    r = S.b['hand'] * S.h
    g.ellipse(h[0], h[1], r * 1.02, r * .96, c)
    if g.detail > .3:
        for q in (1.60, 1.74, 1.88):
            x, y = P._arm_at(S, side, q)
            g.line([(x - r * .9, y - r * .25), (x + r * .9, y + r * .25)], g.width * .6, shade(c, -.4))
    g.limb([(h[0], h[1] + r * .4), (h[0] - r * .3, h[1] + r * 1.5), (h[0] + r * .1, h[1] + r * 2.4)], r * .5, r * .7, c)


def _vong_the(g, S, day_c='#e2dac6', c='#f0e6cc', n=6):
    """Vòng dây dài xâu thẻ số trước bụng, thẻ to đủ thấy từ xa, chỉ có vạch đếm."""
    import math
    from ...core.draw import lerp, shade
    ps = [S.trunk(1.02, -.030), S.trunk(.62, -.010), S.trunk(.16, .030), S.trunk(.10, .074), S.trunk(.56, .082), S.trunk(1.02, .050)]
    D.day(g, S, ps, .008, day_c, True)
    for i in range(n):
        q = .9 + i * 3.2 / (n - 1)
        j = min(4, int(q))
        x, y = lerp(ps[j][0], ps[j + 1][0], q - j), lerp(ps[j][1], ps[j + 1][1], q - j)
        with g.at(x, y, rot=(14 if i % 2 else -12) + 4 * math.sin(g.t * 2 + i)):
            w, h = S.h * .044, S.h * .058
            g.rect(-w / 2, -h * .1, w, h, shade(c, -.08 * (i % 2)), r=2, width=g.width * .8, shade_k=0)
            if g.detail > .4:
                for k in range(1 + i % 3):
                    g.line([(-w * .22 + k * w * .22, h * .22), (-w * .22 + k * w * .22, h * .66)], g.width * .8, '#8a3a30')


@asset('HC-CHR-096', 'Cậu bé giữ chỗ thuê: mũ len quá to, dây xâu thẻ số', era='WW1', base='HC-MOT-010',
       basis='trẻ em thành phố Đức 1917: áo khoác sửa từ áo người lớn, quần cụt, tất len tụt, giày đế gỗ; thẻ chỉ vẽ vạch đếm')
def emil():
    c = '#6d5f4a'
    da = '#efcaa8'
    return dict(build=be(10, h=.72), skin=da, blush='#e07f68', sleeve=c, cuff=1.4, trouser=DA(da), shoe='#5a4636', hair_c='#b98a50', gait='HC-MOT-022',
                wear=[*[(f'{t}_leg', P.leg_wrap, dict(side=t[0], c='#7a8078', a=1.42, w=1.4, w2=1.6, plain=True)) for t in ('far', 'near')], *hai_quan('#4a4c58', b=.90, w0=1.5, w1=1.7), *ao_khoac(c, inner='#a8452f', dai=.12, nguc=.064, eo=.062, hong=.064, loe=.074, ve=0, n=3), ('collar', P.muffler, dict(c='#a8452f', wraps=1, tail=.14, w=.046)), ('hat', _vong_the, {}),
                      ('hair', M.toc_bup, dict(c='#b98a50', dai=.24)), ('hat', P.beanie, dict(c='#3f5a72', line=44, ear=26, slump=.26, volume=1.24, pom='#d9b45a'))])


@asset('HC-CHR-097', 'Lính phục viên: áo khoác nhuộm lại, một ống tay ghim lên', era='WW1', base='HC-MOT-010',
       basis='thương binh Đức 1917–1918: áo khoác lính nhuộm sẫm bỏ cầu vai và khuy hiệu, mũ mềm không phù hiệu, ống tay trống gập ghim; kịch bản mất tay trái: cho vai quay mặt sang trái khung hình thì tay gần là tay trái')
def jakob():
    c = '#4d5660'
    return dict(build=ng(NAM, h=1.04, head=.108, neck=.046, shoulder=.076, torso=.278, arm_w=.032, leg_w=.034, jaw=.70, long=1.10, wide=.90, eye=1.0, nose=1.15), skin='#e8c3a0', sleeve=c, cuff=1.15, trouser='#5b5a52', shoe='#33282a', hair_c='#8a6a48', gait='HC-MOT-017',
                wear=[('back', A.an_tay, dict(side='n')), *[(f'{t}_leg', P.leg_wrap, dict(side=t[0], c='#7a7668', a=1.12)) for t in ('far', 'near')], *ao_khoac(c, inner='#d9d3c2', dai=.27, nguc=.070, eo=.062, hong=.064, loe=.088, ve=.16, cuc='#8a8478', n=5, lung='#33282a', bung=.066), ('hair', P.cap_hair, dict(c='#8a6a48')), ('hat', _mu_vai, {}), ('near_arm', A.tay_ghim, dict(side='n', c='#5b6570', dai=.6))])


def _mu_vai(g, S, c='#5a6470'):
    """Mũ vải tròn không vành, không huy hiệu."""
    from ...core.draw import shade
    with g.at(*S.skull(.02, .44), rot=S.roll + 5 * S.f):
        r = S.r
        g.poly([(-r * .98, 0), (-r * 1.12, -r * .46), (-r * .60, -r * .70), (r * .62, -r * .70), (r * 1.10, -r * .46), (r * .98, 0)], c, smooth=True)
        g.line([(-r * 1.0, -r * .04), (r * 1.0, -r * .04)], r * .24 + g.width, '#1b1820')
        g.line([(-r * 1.0, -r * .04), (r * 1.0, -r * .04)], r * .24, shade(c, -.28))


# ================================================================ WW1-06: canh biển Samoa
def _lavalava(g, S, c='#a8382f', hoa='#f0dcb0', dai=.27):
    """Vải quấn hông tới dưới gối, mép vắt trước, hoa lá in to."""
    A.vay(g, S, c=c, dai=dai, u=.08, eo=.056, hong=.058, loe=.072, nep=0, vat=True)
    ta = A.Ta(S, [(.08, .056, .056)], dai, .058, .072, .072)
    if g.detail > .22:
        for q, d in ((.22, .05), (.62, .09), (.36, .16), (.78, .20), (.20, .24)):
            if d > dai - .03:
                continue
            x, y = ta.tai(d * S.h, q)
            for a, b in ((0, -1), (.87, .5), (-.87, .5)):
                g.ellipse(x + a * S.h * .012, y + b * S.h * .012, S.h * .009, S.h * .009, hoa, outline=False, shade_k=0)


@asset('HC-CHR-098', 'Người gác biển Samoa: tóc cắt ngắn, khăn vải quấn hông, mái chèo gác ngang đùi', era='WW1', base='HC-MOT-009',
       basis='Tây và Đông Samoa 1918: vải lavalava quấn hông, tóc cắt ngắn theo lệ nhà thờ từ thập niên 1870, dây vỏ ốc; hình xăm truyền thống không vẽ vì cần người trong cuộc xem')
def tasi():
    da = '#a06a40'
    return dict(build=ng(NAM, h=1.05, head=.108, neck=.020, torso=.290, shoulder=.114, hip=.056, arm_w=.045, leg_w=.046, hand=.032, foot=.094, jaw=.92, wide=1.0, brow_w=1.4, lip=1.3, nose=1.1), skin=da, sleeve=DA(da), trouser=DA(da), shoe_type='bare', hair_c='#191416', gait='HC-MOT-017',
                wear=[('back', A.dat_tay, dict(side='n', x=.195, y=-.080)), ('trunk', A.than_tran, dict(c=DA(da), nguc=.092, eo=.066, hong=.060)), ('skirt', _lavalava, {}), ('collar', D.trang_hat, dict(c='#efe6d0', n=13, r=.009, dai=.18)), ('hair', U.toc_sat, dict(c='#191416', line=54, chai=.07, day=1.06)), ('hat', D.cheo, {})])


def _sina(k):
    c, v = '#a8553f', '#d9b45a'
    da = '#a86f45'
    s = dict(build=ng(NU, h=1.0, head=.112, neck=.050, torso=.278, shoulder=.064, hip=.056, hunch=-5, arm_w=.029, leg_w=.036, jaw=.70, eye=1.05, lip=1.3, brow_w=.9), skin=da, blush='#b85f45', lash=True, sleeve=c, sleeve_len=.55, trouser=DA(da), shoe_type='bare', hair_c='#191416', gait='HC-MOT-024',
             wear=[*dam(c, dai=.39, eo=.050, nguc=.056, hong=.060, loe=.092, vien='#7d3428'), ('hair_back', P.long_hair, dict(c='#191416', length=1.9, w=.70)), ('hair', P.cap_hair, dict(c='#191416', part=0.)), ('hair', _hoa_tai, {}), ('over', A.khan_vai, dict(c=v, dai=.24, rong=.100, tua=True))])
    if k:
        s['bong'] = ('#0b1020', '#9db8d8')
    return s


def _hoa_tai(g, S, c='#f6efe2'):
    x, y = S.skull(-.72, .30)
    r = S.r * .15
    import math
    for i in range(5):
        a = math.radians(72 * i - 90)
        g.ellipse(x + math.cos(a) * r, y + math.sin(a) * r, r * .72, r * .72, c, width=g.width * .5, shade_k=0)
    g.ellipse(x, y, r * .5, r * .5, '#e2b04a', outline=False)


@asset('HC-CHR-099', 'Người phụ nữ Samoa khăn quấn vai: dáng 0 đủ màu, dáng 1 bóng đen ven trăng', era='WW1', base='HC-MOT-008',
       basis='phụ nữ Samoa đầu thế kỷ 20: áo dài vải bông kiểu nhà truyền giáo, khăn quấn vai, hoa cài tai; bóng đen có ven sáng để đặt trước mặt trăng')
def sina(kieu=0):
    return bo('HC-CHR-099', _sina, 2, kieu)


@asset('HC-CHR-100', 'Bé gái Samoa tám tuổi quấn chăn, vòng cổ vỏ ốc (thuyền là đạo cụ riêng)', era='WW1', base='HC-MOT-009',
       basis='trẻ em Samoa 1918: váy vải bông ngắn, tóc xõa ngang vai, chân đất, chăn vải dệt quấn vai')
def losa():
    da = '#b0774a'
    c = '#4f8a86'
    return dict(build=be(8, h=.66, arm_w=.030), skin=da, blush='#c8694c', lash=True, sleeve=c, sleeve_len=.3, trouser=DA(da), shoe_type='bare', hair_c='#191416', gait='HC-MOT-022',
                wear=[('back', A.dat_tay, dict(side='n', x=.070, y=-.130, form='fist')), *dam(c, dai=.21, eo=.056, nguc=.056, hong=.062, loe=.090, vien='#e8dcc0', nep=2), ('collar', D.trang_hat, dict(c='#efe6d0', n=11, r=.012, dai=.16)), ('hair_back', P.side_hair, dict(c='#191416', length=1.15, w=.44)), ('hair', P.cap_hair, dict(c='#191416', fringe=.4)), ('hair', _hoa_tai, dict(c='#e8604a')),
                      ('over', A.khan_vai, dict(c='#c9a77c', dai=.27, rong=.112, vien='#8a5238', tua=False))])


# ================================================================ WW1-07: trại Bandō
@asset('HC-CHR-101', 'Thợ mộc Nhật già: khăn quấn trán, bút mực giắt tai', era='WW1', base='HC-MOT-001',
       basis='thợ mộc vùng Shikoku thời Taishō: áo hanten không chữ, yếm haragake, quần momohiki bó, tabi vải, khăn tenugui vặn quanh trán')
def genzo():
    c = '#2f4a6b'
    return dict(build=ng(ONG, h=.87, head=.128, neck=.010, torso=.292, thigh=.200, shin=.198, shoulder=.098, hip=.058, hunch=14, arm_w=.040, leg_w=.038, hand=.031, foot=.088, jaw=.90, wide=1.04, nose=1.15, brow_w=1.6, eye=.80), skin='#c98f62', sleeve=c, sleeve_len=.62, trouser='#26303f', shoe='#1f2630', hair_c='#b9b2a8', gait='HC-MOT-018',
                wear=[('trunk', P.torso, dict(c='#26303f', chest=.082, waist=.074, hip=.070)), ('skirt', A.vay, dict(c=c, dai=.12, eo=.072, hong=.074, loe=.086, nep=0)), ('trunk', P.open_front, dict(c=c, inner='#26303f', w=.034, lo=-.02)), ('skirt', P.belt, dict(c='#d9cba8', u=.08, w=.026, half=.076, knot=True)), ('skirt', P.tool_sheath, dict(u=.04, v=-.058)),
                      ('hair', P.cap_hair, dict(c='#b9b2a8', line=62)), ('hair', M.vong_tet, dict(c='#e8e2d2', line=46)), ('face', P.stubble, dict(c='#8a8478', a=.4)), ('hat', M.cai_tai, dict(c='#c9a86a', ngoi='#1f1b1d', dai=1.15, w=.12))])


@asset('HC-CHR-102', 'Tù binh Đức cao lêu nghêu: áo lính cũ, tạp dề mộc, ngón tay to', era='WW1', base='HC-MOT-001',
       basis='tù binh trại Bandō 1917–1920: áo hải quân đánh bộ cũ tháo khuy hiệu và cầu vai, tạp dề vải thô mượn của xưởng mộc')
def karl():
    c = '#7a8276'
    return dict(build=ng(NAM, h=1.14, head=.098, neck=.060, torso=.264, thigh=.262, shin=.258, shoulder=.066, upper=.166, fore=.162, arm_w=.027, leg_w=.031, hand=.036, foot=.094, hunch=6, jaw=.68, long=1.12, wide=.88, nose=1.2, eye=1.0), skin='#f0c8a6', blush='#e08a72', sleeve=c, sleeve_len=.88, trouser='#5b5a50', hem=.92, shoe='#5a4030', hair_c='#d0a860', gait='HC-MOT-017',
                wear=[*ao_khoac(c, inner='#e2dac6', dai=.10, nguc=.058, eo=.050, hong=.052, loe=.060, ve=0, cuc='#5a5f56', n=5), ('skirt', A.tap_de, dict(c='#c9ab7c', dai=.24, tui='#a88a5a')), ('hair', P.cap_hair, dict(c='#d0a860', line=50, part=.4, volume=1.10)), ('hair', P.cowlick, dict(c='#d0a860')), ('hat', M.cai_tai, dict(c='#c8372c', but=False))])
