"""Đoạn thử 1 • Thế chiến I • "Người viết thư thuê", cô lại từ historical/films/WW1-01.film.txt.

Nhân vật và thư từ là hư cấu; bối cảnh lính thợ Đông Dương, việc kiểm duyệt thư là có thật (nguồn S1–S5 trong kịch bản).
Hai vật nối cả phim: chiếc áo xanh vá vàng của Thìn (HC-PRP-012 ao=...) và bàn tay cầm bút (HC-VFX-019 tay=...).
"""
from ..core.stage import Scene
from ..pipeline.film import Film
from .blocking import tay
from .sound import A, M, S

LANH, THIN, KEN, DUYET, ME, GAM = (f'HC-CHR-00{n}' for n in (1, 2, 3, 5, 6, 7))
TRAM = 'HC-CHR-014'
THO = ['HC-CHR-008', 'HC-CHR-009', 'HC-CHR-010']
V = dict(LANH='HC-VOX-002', THIN='HC-VOX-015', KEN='HC-VOX-003', DUYET='HC-VOX-013', ME='HC-VOX-016', GAM='HC-VOX-017')
NOTICE = 'Nhân vật và thư từ hư cấu trên nền lịch sử có thật.'

BUT_GOI = {'n': ('HC-PRP-003', dict(goc=52)), 'f': ('HC-PRP-002', dict(bang=True))}     # viết trên ván kê gối
BUT_BAN = {'n': ('HC-PRP-003', dict(goc=46, quan=34))}                                           # viết trên mặt bàn, tay kia giữ giấy
PHONG = ('HC-PRP-002', dict(phong=True))
BUON = (0, 'KEN', 'set', dict(brow=0., sad=1., wry=0., lid=.86, head=-6., neck=2.), dict(fade=.3))       # mày bạc nhấc đầu trong, mắt mở: buồn, không cau
AO_TAY, AO_GAP = ('HC-PRP-012', dict(ao='cam')), ('HC-PRP-012', dict(ao='gap'))
THU = ['Mẹ ơi, con vẫn khỏe.', 'Dạo này con tập viết,', 'chữ còn xấu, mẹ đừng cười.']


def viet(ai, giay=0., tu=0.):
    """Tay cầm bút đặt ngòi đúng mặt giấy rồi đưa bút trong chừng ấy giây: nhích theo từng chữ, hết dòng nhấc về đầu dòng. giay=0: chỉ tì tay chờ."""
    x0, y0, dx, xa = {'LANH': (.275, .484, -.060, dict(fw=1., fx=.372, fy=.420, hf='flat')),                    # trên bàn, quay trái: chữ đi về phía người viết
                      'LANH_GOI': (.115, .415, .062, {}), 'GAM': (.105, .452, .062, {})}[ai]                     # trên ván kê gối, quay phải
    ai, out, n = ai.split('_')[0], [], int(giay / .17)
    out.append((tu, ai, 'set', dict(nw=1., nx=x0, ny=y0, hn='hold', **xa), dict(fade=.01 if tu == 0 else .3)))
    for k in range(1, n):
        u = k % 14 / 13
        out.append((tu + k * .17, ai, 'set', dict(nw=1., nx=x0 + dx * u, ny=y0 + (.022 if u == 0 else .0055 * (k % 2))), dict(fade=.17)))
    return out


def ban_viet(s, ao=None, chong=4, toi=900.):
    """Lành ngồi bàn trong lán, quay trái. ao: 'khoac' là đã có áo của Thìn trên vai. toi: tầm sáng của đèn trên khung."""
    s.prop('HC-PRP-006', 'ban', z=-6).prop('HC-PRP-001', 'ban-150', z=12, viet=True, chong=chong)
    if ao:
        s.prop('HC-PRP-012', 'ban-22', 697, z=1, flip=True, ao=ao)
    s.vfx('HC-VFX-014', 0, 0, screen=True, z=70, opts=dict(x=1000., y=330., reach=toi), amount=.7)
    return s


def ngoi_doi(s, seed):
    """Ba người chờ viết thư ngồi mép giường bên trái: lối ra cửa bên phải để trống.
    Lõi gieo ngẫu nhiên theo mã cảnh, nên mỗi cảnh một hạt để cùng ba người ngồi đúng thứ tự khi nối S2 sang S3."""
    return s.crowd(THO, 3, 150, 460, 886, 890, ['HC-MOT-006'], faces=1, seed=seed, s0=.93, s1=.97, dim=.35, look='LANH')


def hang_nguoi():
    s = Scene('S1', 'Hàng người dưới mái hiên', bg='HC-BG-002', look='ww1_ben_cang', space='yard')
    s.cast('LANH', LANH, x='thung', face=1, base='HC-MOT-006', hold=BUT_GOI, vox=V['LANH'], name='Lành')
    s.cast('KEN', KEN, x='thung+250', face=-1, base='HC-MOT-001', vox=V['KEN'], name='Bác Tư Kèn')
    s.prop('HC-PRP-006', 'thung', z=-6)
    s.crowd(THO, 9, 850, 1800, 872, 905, ['HC-MOT-010', 'HC-MOT-003', 'HC-MOT-001'], faces=-1, seed=4, s0=.93, s1=1.02, dim=.12, drift=-3.)
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.shot('WS', on=['KEN', 'LANH'], dur=12., cam='HC-CAM-001', lines=[('KE', 'Tháng Giêng năm 1917. Một khu lán thợ người Việt, cạnh nhà máy thuốc súng ở Angoulême, nước Pháp.', dict(wait=5.))],
           do=[*viet('LANH_GOI', 12.), (0, 'LANH', 'gesture', 'HC-MOT-031'), (5.2, 'LANH', 'gesture', 'HC-MOT-031')])
    s.text('NGƯỜI VIẾT THƯ THUÊ', .5, 5.3, y=938, size=104, spacing=6, plate=.6)
    s.text(NOTICE, .8, 5.3, y=1022, size=70, c='#efe2c8')
    s.shot('AT', at=(1080, 650, 1.9), dur=6.2, cam='HC-CAM-003', lines=[('KE', 'Sáng nào cũng có một hàng người. Họ không chờ cơm. Họ chờ chữ.', dict(take=3, wait=.5))])
    s.shot('MS', on=['KEN', 'LANH'], lines=[('LANH', 'Một hào một lá. Khóc thì tính riêng, vì nhòe giấy.')],
           do=[*viet('LANH_GOI', 1.), ('L0', 'LANH', 'look', 'KEN'), (0, 'KEN', 'look', 'LANH')], cam='HC-CAM-006', sfx=[(0., S['but'], -3)])
    s.shot('CU', on='KEN', over='LANH', lines=[('KEN', 'Thế cười có được bớt không?')], do=[(0, 'KEN', 'emo', 'HC-MOT-052')], dy=-22)
    s.shot('CU', on='LANH', over='KEN', lines=[('LANH', 'Bác cười bao giờ mà đòi bớt.')], do=[('L0', 'LANH', 'emo', 'HC-MOT-052'), ('L0e', 'LANH', 'look', (600, 1000))], post=1.5)
    s.amb(A['xuong_xa'], -2).amb(A['gio_van'], -6).amb(A['dam_dong'], -5, t1='S3')
    s.music(M['ww1_ru'], 0, fade_in=2.5)
    return s.into('HC-VFX-021', 1.4)


def doc_thu():
    s = Scene('S2', 'Anh Thìn đọc thư', bg='HC-BG-001', bg_opts=dict(treo=64), look='ww1_lan_dem', space='hut')
    s.cast('LANH', LANH, x='ban', face=-1, base='HC-MOT-005', hold=BUT_BAN, vox=V['LANH'], name='Lành')
    s.cast('THIN', THIN, x='ban-390', face=1, base='HC-MOT-016', hold={'n': AO_TAY}, vox=V['THIN'], name='Cả Thìn')
    ban_viet(s)
    ngoi_doi(s, 12)
    s.shot('FS', on=['THIN', 'LANH'], dur=5.4, cam='HC-CAM-001', lines=[('THIN', 'Viết là con ăn ngày ba bữa, có thịt.', dict(wait=1.4))],
           do=[*viet('LANH', 5.4), (.2, 'THIN', 'move', 'ban-335'), ('L0', 'THIN', 'gesture', 'HC-MOT-027'), (0, 'LANH', 'gesture', 'HC-MOT-031')], sfx=[(1., S['but'], -5)])
    s.shot('CU', on='LANH', over='THIN', lines=[('LANH', 'Có thịt hôm nào?', dict(take=1))], do=[(0, 'LANH', 'look', 'THIN'), (0, 'LANH', 'emo', 'HC-MOT-061')])
    s.shot('CU', on='THIN', over='LANH', lines=[('THIN', 'Hôm nào mẹ hỏi thì hôm ấy có.')], do=[(0, 'THIN', 'look', 'LANH'), ('L0', 'THIN', 'emo', 'HC-MOT-052')], post=.8)
    s.shot('MS', on=['THIN', 'LANH'], lines=[('THIN', 'Viết thêm: chăn ấm lắm, con phải đạp ra.', dict(tone='cười'))],
           do=[('L0', 'THIN', 'gesture', 'HC-MOT-027'), (0, 'LANH', 'emo', 'HC-MOT-064'), *viet('LANH', 4.2), (.1, 'LANH', 'gesture', 'HC-MOT-031'), ('L0e+.4', 'LANH', 'emo', 'HC-MOT-052')], cam='HC-CAM-006')
    s.amb(A['lan_dem'], -1).amb(A['gio_van'], -4)
    s.music(M['ww1_nen'], -3, t0='S1', fade_out=1.5)
    return s.into('HC-VFX-026', 2.4)          # nhanh hơn 2,2 giây thì tờ giấy sáng lật thành chớp quá 3 lần/giây


def me_hoi():
    s = Scene('S3', 'Mẹ hỏi lại', bg='HC-BG-001', bg_opts=dict(treo=64), look='ww1_lan_dem', space='hut')
    s.cast('LANH', LANH, x='ban', face=-1, base='HC-MOT-005', hold={'n': 'HC-PRP-002'}, vox=V['LANH'], name='Lành')
    s.cast('THIN', THIN, x='ban-330', y=862, face=1, base='HC-MOT-016', z=-28, scale=.95, hold={'n': AO_TAY}, vox=V['THIN'], name='Cả Thìn')     # đứng sâu hơn bàn: đi sau lưng Lành, không cắt qua ai
    ban_viet(s, chong=7, toi=1300.)          # tầm rộng hơn: Thìn đứng mép khung không sầm mặt khi cắt cỡ
    ngoi_doi(s, 3516)
    s.text('Tháng Ba, thư nhà sang tới nơi', 1.5, 4.7, x=110, y=170, size=66, align='left', c='#efe2c8', plate=.4)
    s.shot('MS', on=['THIN', 'LANH'], cam='HC-CAM-001', lines=[('ME', 'Con bảo chăn ấm phải đạp ra. Mày nằm với mẹ hai mươi năm, có đạp chăn bao giờ đâu.', dict(space='narrator', wait=3.2))],
           do=[(0, 'LANH', 'gesture', 'HC-MOT-036'), (0, 'THIN', 'look', 'LANH'), (0, 'THIN', 'emo', 'HC-MOT-064'), ('L0e-.6', 'THIN', 'emo', 'HC-MOT-059')], sfx=[(.8, S['giay'], -4)])
    s.shot('CU', on='THIN', lines=[('THIN', 'Đấy! Giấu bà ấy bằng trời!', dict(tone='cười', wait=.2))], over='LANH', do=[('L0', 'THIN', 'emo', 'HC-MOT-052'), ('L0', 'THIN', 'look', 'LANH'), ('L0e+.6', 'THIN', 'emo', 'HC-MOT-053')], post=1.5, sfx=[('L0e+.7', S['coi_ca'], -7)])
    s.shot('MS', on='LANH', dx=40, lines=[('LANH', 'Còn mười mấy lá nữa. Mà sắp đến ca đêm của tôi.', dict(wait=.4))],
           do=[(0, 'LANH', 'hold', BUT_BAN), *viet('LANH', 1.6), (.1, 'LANH', 'emo', 'HC-MOT-060'), ('L0', 'LANH', 'look', (820, 740)), ('L0+1.6', 'LANH', 'look', 'THIN'), ('L0+1.3', 'THIN', 'move', 'ban+112', dict(dur=2.7))], post=1.)
    s.shot('MCU', on='THIN', dx=-60, lines=[('THIN', 'Viết đi.', dict(tone='khẽ', wait=.3))],            # áo còn trên tay, giơ thấp dưới cằm; nhát cắt sang cỡ sau là lúc áo đáp xuống vai
           do=[(0, 'THIN', 'face', -1), (0, 'THIN', 'look', 'LANH'), ('L0+.1', 'THIN', 'set', dict(nw=1., nx=.250, ny=.60, fw=1., fx=.330, fy=.60, hn='hold', hf='hold', lean=6.), dict(fade=.5))], post=.45)
    s.shot('MS', on=['LANH', 'THIN'], lines=[('THIN', 'Mười mấy bà mẹ đang đợi, tôi thì chỉ có một.', dict(tone='khẽ', wait=.9))],
           do=[(0, 'THIN', 'drop', 'n'), (0, 'THIN', 'set', dict(nw=1., nx=.250, ny=.690, fw=1., fx=.330, fy=.690, hn='flat', hf='flat', lean=9.), dict(fade=.01)),
               (.05, 'THIN', 'set', dict(nw=1., nx=.300, ny=.585, fw=1., fx=.345, fy=.600, hn='flat', hf='flat', lean=10.), dict(fade=.7)), (.5, 'LANH', 'look', 'THIN'), (.3, 'LANH', 'emo', 'HC-MOT-059'), (.95, 'LANH', 'emo', 'HC-MOT-056'),
               (1.5, 'THIN', 'set', dict(nw=0., fw=0., lean=2., hn='relax', hf='relax'), dict(fade=.7))], post=.7, sfx=[(.05, S['ao'], -4)])
    s.prop('HC-PRP-012', 'ban-22', 697, z=1, flip=True, t0='S4-.01', ao='phu')
    s.shot('MCU', on='LANH', lines=[('LANH', 'Thế còn áo của anh?', dict(take=2, wait=.3))], do=[(0, 'LANH', 'look', 'THIN'), (0, 'LANH', 'emo', 'HC-MOT-056')])
    s.shot('MCU', on='THIN', lines=[('THIN', 'Tôi đạp chăn quen rồi.', dict(wait=.5))], do=[(0, 'THIN', 'look', 'LANH'), ('L0', 'THIN', 'emo', 'HC-MOT-052'), (.1, 'THIN', 'gesture', 'HC-MOT-027')], post=.8)
    s.amb(A['lan_dem'], -1).amb(A['gio_van'], -2)
    s.music(M['ww1_nen'], -3, fade_in=1.5, fade_out=2.)
    return s


def cua_sap():
    s = Scene('S31', 'Đổi ca', bg='HC-BG-001', bg_opts=dict(treo=64, cua=[2.1, 4.83]), look='ww1_lan_dem', space='hut')
    s.cast('LANH', LANH, x='ban', face=-1, base='HC-MOT-005', hold=BUT_BAN, vox=V['LANH'], name='Lành', emo='HC-MOT-056')
    s.cast('THIN', THIN, x='ban+200', y=862, face=1, base='HC-MOT-016', z=-28, scale=.95, vox=V['THIN'], name='Cả Thìn')
    ban_viet(s, ao='khoac', chong=7)
    s.shot('AT', at=(1395, 640, 1.3), dur=7.2, do=[*viet('LANH'), (.15, 'THIN', 'move', 2010), (1.55, 'THIN', 'set', dict(f1=64., f2=26., hf='open'), dict(dur=1., fade=.3)), (.9, 'LANH', 'look', 'THIN'), (5.6, 'LANH', 'look', (820, 740))],
           sfx=[(2.0, S['cua_go'], 1, .4), (2.5, A['gio_van'], 5, .4, 2.6)])
    s.amb(A['lan_dem'], -1).amb(A['gio_van'], 0)
    return s.into('HC-VFX-029', 1.8)


def giuong_trong():
    s = Scene('S4', 'Giường gấp chăn', bg='HC-BG-001', bg_opts=dict(treo=64), look='ww1_van_phong', space='hut')
    s.cast('LANH', LANH, x='giuong+430', face=-1, base='HC-MOT-011', hold={'f': AO_GAP}, vox=V['LANH'], name='Lành', emo='HC-MOT-054')
    s.cast('KEN', KEN, x='giuong+585', face=-1, base='HC-MOT-001', vox=V['KEN'], name='Bác Tư Kèn', emo='HC-MOT-054', z=8)
    s.prop('HC-PRP-012', 'giuong', z=4)
    s.crowd(THO, 6, 1310, 1870, 868, 896, ['HC-MOT-001', 'HC-MOT-010'], faces=-1, seed=21, s0=.92, s1=1., dim=.25, emo='HC-MOT-054')
    s.vfx('HC-VFX-015', 820, 905, z=35, strength=.3)
    s.shot('WS', on='LANH', dur=6.2, cam='HC-CAM-001', do=[BUON, (1.0, 'LANH', 'move', 'giuong+325', dict(gait='HC-MOT-018')), (1.6, 'KEN', 'move', 'giuong+530', dict(gait='HC-MOT-019')), (3.6, 'LANH', 'look', (420, 880)), (3.2, 'KEN', 'look', 'LANH')],
           sfx=[(1.4, S['chan_go'], -9), (2.2, S['chan_go'], -10)])
    s.shot('AT', at=('giuong-35', 790, 3.3), dur=3.6, cam='HC-CAM-002', do=[(0, 'LANH', 'hide'), (0, 'KEN', 'hide'), ('E', 'LANH', 'show'), ('E', 'KEN', 'show')])
    s.shot('MCU', on='KEN', dx=70, dy=-70, lines=[('KEN', 'Người ta bảo sưng phổi. Đi lúc gà gáy.', dict(tone='khẽ', wait=.5)), ('KEN', 'Mà ở đây làm gì có gà.', dict(tone='buồn', wait=.8))],
           do=[(0, 'KEN', 'look', 'LANH'), (0, 'KEN', 'gesture', 'HC-MOT-041'), ('L0+.9', 'KEN', 'look', (420, 860)), ('L1-.5', 'KEN', 'look', 'LANH'), ('L1+.9', 'KEN', 'look', (300, 940))], post=.9)
    s.shot('MCU', on='LANH', dx=100, lines=[('LANH', 'Ca ấy là ca của tôi.', dict(take=2, tone='buồn', wait=1.2))], do=[(0, 'LANH', 'look', (700, 880)), ('L0', 'LANH', 'look', (420, 800)), ('L0e', 'LANH', 'emo', 'HC-MOT-055'), ('L0e+.6', 'LANH', 'look', (690, 900))], cam='HC-CAM-001', post=1.6)
    s.shot('MS', on=['LANH', 'KEN'], lines=[('KEN', 'Ừ. Nhưng nói câu đó với ai bây giờ.', dict(tone='khẽ', wait=.4))],
           do=[(0, 'KEN', 'move', 'giuong+490'), (0, 'LANH', 'set', dict(lid=.74), dict(fade=.5)), ('L0+.4', 'KEN', 'gesture', 'HC-MOT-043'), ('L0+.65', 'KEN', 'set', {'fy': .80}, dict(dur=2.5)), ('L0e+.5', 'LANH', 'gesture', 'HC-MOT-041')], post=2.6)
    s.amb(A['gio_van'], -4).amb(A['kho_rong'], -6)          # lặng: không nhạc, chỉ còn hơi gió lùa khe ván quanh -42 dBFS
    return s


def viet_thay():
    s = Scene('S5', 'Lá thư khác', bg='HC-BG-001', bg_opts=dict(treo=64), look='ww1_lan_dem', space='hut')
    s.cast('LANH', LANH, x='ban', face=-1, base='HC-MOT-005', hold=BUT_BAN, vox=V['LANH'], name='Lành', emo='HC-MOT-054')
    ban_viet(s, ao='khoac', chong=2)
    s.shot('MS', on='LANH', dx=-60, dur=4., cam='HC-CAM-001', do=[*viet('LANH'), *viet('LANH', 2.4, 2.1), (0, 'LANH', 'look', (430, 760)), (1.7, 'LANH', 'look', (880, 750)), (2.2, 'LANH', 'gesture', 'HC-MOT-031')], sfx=[(2.3, S['but'], -5)])
    s.shot('MS', on='LANH', lines=[('LANH', 'Mẹ ơi, con vẫn khỏe.', dict(tone='khẽ', wait=.5, gain=2.5)), ('LANH', 'Dạo này con tập viết, chữ còn xấu, mẹ đừng cười.', dict(tone='khẽ', wait=.7))], dur=10., sfx=[(.2, S['but'], -1), (4.0, S['but'], -2)])
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S1', giay='thu', tay='lanh', vung=1., cho=.35, size=104, c='#2a1a14', speed=11.5, lines=THU)
    s.amb(A['lan_dem'], -3).amb(A['gio_van'], -3)
    return s.into('HC-VFX-027', 1.0)


def ken_khong_thoi():
    s = Scene('S6', 'Kèn không thổi', bg='HC-BG-002', look='ww1_lan_dem', space='outdoor')
    s.cast('KEN', KEN, x='thung+300', face=-1, base='HC-MOT-014', vox=V['KEN'], name='Bác Tư Kèn', emo='HC-MOT-054')
    s.cast('LANH', LANH, x='thung', face=1, base='HC-MOT-006', hold={'n': ('HC-PRP-002', dict(net=3))}, vox=V['LANH'], name='Lành', emo='HC-MOT-054')
    s.prop('HC-PRP-006', 'thung', z=-6).prop('HC-PRP-012', 'thung+30', 708, z=1, ao='khoac')
    s.vfx('HC-VFX-003', 0, 0, screen=True, z=70)
    s.shot('FS', on=['LANH', 'KEN'], cam='HC-CAM-001', lines=[('KEN', 'Tôi thổi cho người chết ba mươi năm.', dict(wait=1.0))],
           do=[(0, 'KEN', 'look', (1500, 500)), ('L0+.6', 'KEN', 'look', 'LANH'), (.6, 'LANH', 'look', 'KEN')], post=.4)
    s.shot('CU', on='KEN', over='LANH', dy=-26, lines=[('KEN', 'Chưa ai thuê tôi thổi cho người chết giả vờ sống.', dict(wait=.3))], do=[(0, 'KEN', 'look', 'LANH'), (0, 'KEN', 'emo', 'HC-MOT-061'), ('L0e', 'KEN', 'look', (820, 850))], post=.9)
    s.shot('MCU', on='LANH', dy=-62, lines=[('LANH', 'Bà cụ chỉ có mỗi anh ấy.', dict(tone='khẽ', wait=.5))], do=[(0, 'LANH', 'look', (860, 860)), ('L0+.6', 'LANH', 'look', 'KEN')], cam='HC-CAM-001')
    s.shot('CU', on='KEN', over='LANH', dy=-26, lines=[('KEN', 'Thế bao giờ anh cho bà ấy hết có?', dict(wait=.4))], do=[(0, 'KEN', 'look', 'LANH'), (0, 'KEN', 'emo', 'HC-MOT-054')])
    s.shot('MCU', on='LANH', dy=-78, lines=[('LANH', 'Hết chiến tranh.', dict(take=1, tone='buồn', wait=1.1))], do=[(0, 'LANH', 'look', (980, 860)), ('L0', 'LANH', 'look', (1500, 500)), ('L0e+.4', 'LANH', 'gesture', 'HC-MOT-041')], cam='HC-CAM-001', post=2.4)
    s.amb(A['gio_van'], 2).amb(A['xuong_xa'], -8)
    s.quiet('S3', 'S4+1.2')
    return s


def kiem_duyet():
    s = Scene('S7', 'Hai tờ cùng tên', bg='HC-BG-004', look='ww1_van_phong', space='office')
    s.cast('DUYET', DUYET, x='ban-40', y=805, face=1, base='HC-MOT-005', vox=V['DUYET'], name='Viên kiểm duyệt', hold={'f': 'HC-PRP-002'})
    s.prop('HC-PRP-004', 'ban+150', 706, z=14, depth=1.03)
    s.shot('WS', on='DUYET', dur=4.6, cam='HC-CAM-001', do=[(1.2, 'DUYET', 'look', (1300, 300)), (2.4, 'DUYET', 'look', (980, 760))])
    s.text('Phòng kiểm duyệt thư, Marseille', .8, 'S1-.2', x=110, y=880, size=58, align='left', c='#efe2c8', plate=.4)
    s.shot('MCU', on='DUYET', dur=2.6, do=[(0, 'DUYET', 'look', (980, 760)), (.9, 'DUYET', 'emo', 'HC-MOT-061'), (1.1, 'DUYET', 'set', dict(head=7., lean=10.), dict(dur=1.5))])
    s.shot('MCU', on='DUYET', lines=[('DUYET', 'Chết ngày hai mươi tư. Viết thư ngày hai mươi chín.', dict(take=1, wait=.7))], dur=6.4, sfx=[(.05, S['giay'], -5), (1.55, S['but'], -8, 0., .8), (3.2, S['but'], -8, 0., .8)])
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S2', t1='S3', giay='hai_to', thang='tháng Ba 1917', moc=[1.55, 3.2], lines=['Mẹ ơi, con vẫn khỏe.', 'Dạo này con tập viết,', 'chữ còn xấu…'])
    s.shot('ECU', on='DUYET', dur=4.2, dy=-24, do=[(0, 'DUYET', 'look', (975, 790)), (1.1, 'DUYET', 'look', (950, 330)), (0, 'DUYET', 'emo', 'HC-MOT-054')], cam='HC-CAM-001')
    s.shot('MS', on='DUYET', lines=[('DUYET', 'Không lộ bí mật quân sự. Không chê bai nhà nước.', dict(take=1, wait=.3))], do=[(0, 'DUYET', 'look', (980, 760)), ('L0e-1.', 'DUYET', 'look', (1150, 760))], post=.5)
    s.shot('MS', on='DUYET', lines=[('DUYET', 'Vậy thì cho qua.', dict(tone='khẽ', wait=.7))], dur=7.2, sfx=[(2.75 - .55, S['dau'], 3)])
    s.vfx('HC-VFX-019', screen=True, z=90, t0='S5', giay='dau', moc=[2.75], thang='tháng Ba 1917', khoanh=True, lines=['Mẹ ơi, con vẫn khỏe.', 'Dạo này con tập viết,', 'chữ còn xấu…'])
    s.amb(A['dong_ho'], 3).amb(A['kho_rong'], 2)
    s.quiet('S3', 'S4')
    return s.into('HC-VFX-026', 2.4)


def me_tra_loi():
    s = Scene('S8', 'Mẹ trả lời', bg='HC-BG-001', bg_opts=dict(treo=64, tuyet=False), look='ww1_lan_dem', space='hut')
    s.cast('LANH', LANH, x='ban', face=-1, base='HC-MOT-005', hold={'n': 'HC-PRP-002'}, vox=V['LANH'], name='Lành')
    ban_viet(s, ao='khoac', chong=5)
    s.text('Ba tháng sau', 1.5, 4.5, x=110, y=170, size=66, align='left', c='#efe2c8', plate=.4)
    s.shot('MLS', on='LANH', dx=-70, cam='HC-CAM-001', lines=[('ME', 'Dạo này con viết khác. Trước chỉ khoe thịt. Giờ biết hỏi mẹ có rét không.', dict(take=5, space='narrator', wait=3.4))],
           do=[(0, 'LANH', 'gesture', 'HC-MOT-036')], sfx=[(.2, S['giay'], -2)])
    s.shot('CU', on='LANH', lines=[('ME', 'Mẹ thích thằng bây giờ hơn. Nhưng đừng nói cho thằng trước biết.', dict(space='narrator', wait=.2)), ('LANH', 'Thằng trước nó cũng đang nghe đây ạ.', dict(tone='khẽ', wait=1.2))],
           do=[('L0', 'LANH', 'emo', 'HC-MOT-052'), ('L0e+.2', 'LANH', 'emo', 'HC-MOT-055'), (0, 'LANH', 'look', (850, 800)), ('L1', 'LANH', 'look', (430, 700))], cam='HC-CAM-001', post=2.4)
    s.amb(A['lan_dem'], -3)
    s.music(M['ww1_ru'], -1, fade_in=2., fade_out=1.)
    return s.into('HC-VFX-021', 1.8)


def quan_nuoc(id, ten):
    s = Scene(id, ten, bg='HC-BG-008', look='ww1_binh_minh', space='outdoor')
    s.prop('HC-PRP-006', 'chong', z=-6)
    s.amb(A['chim_som'], 1)
    return s


HOM, TRAO, NHAN = 'chong+190', (857, 716), (842, 726)      # chỗ đặt hòm thư (cả hai cảnh); tay phu trạm chìa thư; tay Gấm giữ mép thư bên này


def dau_kia():
    s = quan_nuoc('S9', 'Đầu kia')
    s.cast('GAM', GAM, x='chong', face=1, base='HC-MOT-006', hold=BUT_GOI, vox=V['GAM'], name='Cô Gấm', z=2)
    s.cast('TRAM', TRAM, x='chong+430', y=880, z=-8, face=-1, base='HC-MOT-016', vox='HC-VOX-020', name='Phu trạm', hold={'n': PHONG}, hidden=True)
    s.prop('HC-PRP-005', HOM, z=-3, phan='sau').prop('HC-PRP-005', HOM, z=14, phan='truoc')
    s.shot('WS', on='GAM', dur=5.4, sfx=[(1.7, S['but'], -3)])
    s.vfx('HC-VFX-019', screen=True, z=90, t1='S1', giay='thu', tay='gam', cho=1.7, size=112, c='#2b2038', speed=8.5, lines=['Con ạ, mẹ vẫn khỏe.'])
    s.shot('WS', on='GAM', cam='HC-CAM-005', lines=[('KE', 'Bà cụ mất từ mùa xuân năm trước.', dict(wait=1.3))], do=[*viet('GAM', 5.), (0, 'GAM', 'gesture', 'HC-MOT-031')])
    s.shot('MCU', on='GAM', cam='HC-CAM-001', dx=30, lines=[('KE', 'Trước cả lá thư đầu tiên.', dict(wait=.7))], do=[*viet('GAM', .8), (.8, 'GAM', 'gesture', 'HC-MOT-032'), (0, 'GAM', 'emo', 'HC-MOT-054')], post=.9)
    s.text('Một làng ở Thái Bình', 'S1+.3', 'S1+3.9', x=110, y=880, size=58, align='left', c='#fff3da', plate=.4)
    s.shot('MS', on=['GAM', 'TRAM'], lines=[('TRAM', 'Cô Gấm ơi, lại có thư anh Thìn.', dict(wait=.5))],
           do=[(0, 'TRAM', 'show', None), (0, 'TRAM', 'move', 'chong+262', dict(dur=1.2)), (.4, 'GAM', 'look', 'TRAM'), (-.01, 'GAM', 'drop', 'f'), (0, 'GAM', 'set', dict(nw=1., nx=.17, ny=.36, hn='hold'), dict(fade=.01)),     # bút còn trong tay, ván viết nằm lại trên đùi
              
               ('L0', 'TRAM', 'look', 'GAM'), ('L0+.9', 'TRAM', 'set', dict(tay(TRAM, 962, -1, ('n', *TRAO)), hn='hold', lean=15., bend=8.), dict(fade=.6)),
               ('L0e-.5', 'GAM', 'set', dict(tay(GAM, 700, 1, ('f', *NHAN)), hf='open', lean=21.), dict(fade=.6)), ('L0e+.2', 'GAM', 'set', dict(hf='hold'), dict(fade=.05))], post=.6)      # hai tay cùng giữ lá thư, cắt cảnh ở đúng nhịp ấy
    s.shot('MCU', on='GAM', over='TRAM', lines=[('GAM', 'Vâng. Bên ấy vẫn còn người viết.', dict(wait=.6))], do=[(-.01, 'GAM', 'hold', {'f': PHONG}), (0, 'GAM', 'set', dict(tay(GAM, 700, 1, ('f', *NHAN)), nw=1., nx=.17, ny=.36, hn='hold', hf='hold', lean=16., neck=2., head=-6.), dict(fade=.01)), (.05, 'GAM', 'set', dict(fw=1., fx=.27, fy=.50, lean=6.), dict(fade=.8)), (0, 'GAM', 'look', 'TRAM'), (0, 'GAM', 'emo', 'HC-MOT-054'), ('L0+1.', 'GAM', 'look', (790, 840))], cam='HC-CAM-001', post=.9)
    s.shot('AT', at=(800, 745, 3.5), dur=5.4,       # cất thư: đưa phong thư vào giữa nắp và thành trước, tay chạm miệng hộp rồi mới buông
           do=[(0, 'GAM', 'look', (790, 720)), (0, 'TRAM', 'hide', None),
               (1.3, 'GAM', 'look', (870, 830)), (1.3, 'GAM', 'set', dict(fx=.52, fy=.435, lean=30.), dict(fade=1.)),
               (2.4, 'GAM', 'set', dict(fx=.52, fy=.345, lean=35.), dict(fade=.6)), (3.1, 'GAM', 'drop', 'f'), (3.1, 'GAM', 'set', dict(hf='open'), dict(fade=.1)),
               (3.3, 'GAM', 'set', dict(fx=.24, fy=.40, hf='relax', lean=9.), dict(fade=.8))], sfx=[(2.45, S['giay'], -3)])
    s.prop('HC-PRP-002', 'chong+150', 783, z=2, t0='S5+3.1', dung=[.35, 32])
    s.prop('HC-PRP-002', 'chong+73', 800, z=2.5, t0='S3-.01', bang=True)
    return s


def hai_ban_viet():
    """Câu cuối chẻ làm ba: hai người viết ở hai đầu biển, cùng cỡ máy, cùng nét bút, quay mặt vào nhau."""
    a = Scene('S91', 'Hai người viết thuê: Lành', bg='HC-BG-001', bg_opts=dict(treo=64, tuyet=False), look='ww1_lan_dem', space='hut')
    a.cast('LANH', LANH, x='ban', face=-1, base='HC-MOT-005', hold=BUT_BAN, vox=V['LANH'], name='Lành')
    ban_viet(a, ao='khoac', chong=5)
    a.shot('AT', at=(872, 690, 3.5), lines=[('KE', 'Hai người viết thuê, hai đầu biển.', dict(wait=.5))], do=[*viet('LANH', 4.), (-.6, 'LANH', 'gesture', 'HC-MOT-031')], post=.75, sfx=[(0., S['but'], -5)])
    a.amb(A['lan_dem'], -4)
    b = quan_nuoc('S92', 'Hai người viết thuê: Gấm')
    b.cast('GAM', GAM, x='chong', face=1, base='HC-MOT-006', hold=BUT_GOI, vox=V['GAM'], name='Cô Gấm')
    b.prop('HC-PRP-005', HOM, z=-3, thu=[10, 5])
    b.shot('AT', at=(808, 730, 3.5), lines=[('KE', 'Chẳng ai biết mặt ai.', dict(wait=.45))], do=[*viet('GAM', 4.), (-.6, 'GAM', 'gesture', 'HC-MOT-031')], post=.9)
    b.shot('WS', on='GAM', cam='HC-CAM-002', lines=[('KE', 'Nhưng lá thư nào cũng có người đọc.', dict(wait=.6))], do=[(.2, 'GAM', 'gesture', 'HC-MOT-032'), *viet('GAM', 5., 3.4), (3.4, 'GAM', 'gesture', 'HC-MOT-031')], post=4.4)
    b.text('Hết đoạn thử · Người viết thư thuê', 'E-3.6', 'E', y=940, size=70, c='#f4ead6', plate=.45)
    return [a, b]


def film():
    return Film('WW1-01', 'Người viết thư thuê (đoạn thử)', 'WW1', [hang_nguoi(), doc_thu(), me_hoi(), cua_sap(), giuong_trong(), viet_thay(), ken_khong_thoi(), kiem_duyet(), me_tra_loi(), dau_kia(), *hai_ban_viet()],
                voices={'KE': 'HC-VOX-001', **V}, names={'KE': 'Người kể', 'ME': 'Bà cụ', 'LANH': 'Lành'}, notice=NOTICE,
                score=[dict(id=M['ww1_ket'], t0='S9', t1='S92e', gain=3, fade_in=1.5, fade_out=3.)])
