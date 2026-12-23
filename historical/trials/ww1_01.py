"""Đoạn thử 1 • Thế chiến I • "Người viết thư thuê", cô lại từ historical/films/WW1-01.film.txt.

Nhân vật và thư từ là hư cấu; bối cảnh lính thợ Đông Dương, việc kiểm duyệt thư là có thật (nguồn S1–S5 trong kịch bản).
"""
from ..core.stage import Scene
from ..pipeline.film import Film
from .sound import A, M, S

LANH, THIN, KEN, DUYET, ME, GAM = (f'HC-CHR-00{n}' for n in (1, 2, 3, 5, 6, 7))
THO = ['HC-CHR-008', 'HC-CHR-009', 'HC-CHR-010']
V = dict(LANH='HC-VOX-002', THIN='HC-VOX-015', KEN='HC-VOX-003', DUYET='HC-VOX-013', ME='HC-VOX-016', GAM='HC-VOX-017')


def hang_nguoi():
    s = Scene('S1', 'Hàng người dưới mái hiên', bg='HC-BG-002', look='ww1_ben_cang', space='yard')
    s.cast('LANH', LANH, x='thung', face=1, base='HC-MOT-006', hold={'n': 'HC-PRP-003', 'f': 'HC-PRP-002'}, vox=V['LANH'], name='Lành')
    s.cast('KEN', KEN, x='thung+250', face=-1, base='HC-MOT-001', vox=V['KEN'], name='Bác Tư Kèn')
    s.prop('HC-PRP-006', 'thung', z=-6)
    s.crowd(THO, 10, 850, 1620, 872, 905, ['HC-MOT-010', 'HC-MOT-003', 'HC-MOT-001'], faces=-1, seed=4, s0=.93, s1=1.02, dim=.12)
    s.vfx('HC-VFX-002', 960, 880, z=40)
    s.shot('WS', on=['KEN', 'LANH'], dur=8.6, cam='HC-CAM-005', lines=[('KE', 'Tháng Giêng năm 1917. Một khu lán thợ người Việt, cạnh nhà máy thuốc súng ở Angoulême, nước Pháp.', dict(wait=1.2))])
    s.text('NGƯỜI VIẾT THƯ THUÊ', 1.0, 'S1-.3', y=764, size=104, spacing=6, plate=.5)
    s.text('Angoulême, nước Pháp · tháng Giêng 1917', 1.6, 'S1-.3', y=836, size=54, c='#efe2c8', plate=.5)
    s.shot('AT', at=(1080, 650, 1.9), dur=6.2, cam='HC-CAM-003', lines=[('KE', 'Sáng nào cũng có một hàng người. Họ không chờ cơm. Họ chờ chữ.', dict(wait=.5))])
    s.shot('MS', on=['KEN', 'LANH'], lines=[('LANH', 'Một hào một lá. Khóc thì tính riêng, vì nhòe giấy.')],
           do=[(0, 'LANH', 'gesture', 'HC-MOT-031'), ('L0', 'LANH', 'look', 'KEN'), (0, 'KEN', 'look', 'LANH')], cam='HC-CAM-006', sfx=[(0., S['but'], -3)])
    s.shot('CU', on='KEN', over='LANH', lines=[('KEN', 'Thế cười có được bớt không?')], do=[(0, 'KEN', 'emo', 'HC-MOT-052')])
    s.shot('CU', on='LANH', over='KEN', lines=[('LANH', 'Bác cười bao giờ mà đòi bớt.')], do=[('L0', 'LANH', 'emo', 'HC-MOT-052'), ('L0e', 'LANH', 'look', (600, 1000))], post=1.5)
    s.amb(A['xuong_xa'], -2).amb(A['gio_van'], -6).amb(A['dam_dong'], -5, t1='S3')
    s.music(M['ww1_ru'], 2, fade_in=2.5)
    return s.into('HC-VFX-021', 1.4)


def doc_thu():
    s = Scene('S2', 'Anh Thìn đọc thư', bg='HC-BG-001', look='ww1_lan_dem', space='hut')
    s.cast('LANH', LANH, x='ban', face=-1, base='HC-MOT-006', hold={'n': 'HC-PRP-003', 'f': 'HC-PRP-002'}, vox=V['LANH'], name='Lành')
    s.cast('THIN', THIN, x='ban-420', face=1, base='HC-MOT-016', vox=V['THIN'], name='Cả Thìn')
    s.prop('HC-PRP-006', 'ban', z=-6).prop('HC-PRP-001', 'ban-150', z=12)
    s.crowd(THO, 5, 1180, 1880, 850, 866, ['HC-MOT-009', 'HC-MOT-012'], seed=11, s0=.88, s1=.94, dim=.5)
    s.vfx('HC-VFX-014', 0, 0, screen=True, z=70, opts=dict(x=1000., y=330.), amount=.7)
    s.shot('FS', on=['THIN', 'LANH'], dur=5.4, cam='HC-CAM-001', lines=[('THIN', 'Viết là con ăn ngày ba bữa, có thịt.', dict(wait=1.4))],
           do=[(.2, 'THIN', 'move', 'ban-330'), ('L0', 'THIN', 'gesture', 'HC-MOT-027'), (0, 'LANH', 'gesture', 'HC-MOT-031')], sfx=[(1., S['but'], -5)])
    s.shot('CU', on='LANH', over='THIN', lines=[('LANH', 'Thịt hôm nào?', dict(take=1))], do=[(0, 'LANH', 'look', 'THIN'), (0, 'LANH', 'emo', 'HC-MOT-061')])
    s.shot('CU', on='THIN', over='LANH', lines=[('THIN', 'Hôm nào mẹ hỏi thì hôm ấy có.')], do=[(0, 'THIN', 'look', 'LANH'), ('L0', 'THIN', 'emo', 'HC-MOT-052')], post=.8)
    s.shot('MS', on=['THIN', 'LANH'], lines=[('THIN', 'Viết thêm: chăn ấm lắm, con phải đạp ra.', dict(tone='cười'))],
           do=[('L0', 'THIN', 'gesture', 'HC-MOT-027'), ('L0e+.4', 'LANH', 'emo', 'HC-MOT-052')], cam='HC-CAM-006')
    s.amb(A['lan_dem'], -1).amb(A['gio_van'], -4)
    s.music(M['ww1_nen'], -3, t0='S1', fade_out=1.5)
    return s.into('HC-VFX-026', 1.2)


def me_hoi():
    s = Scene('S3', 'Mẹ hỏi lại', bg='HC-BG-001', look='ww1_lan_dem', space='hut')
    s.cast('LANH', LANH, x='ban', face=-1, base='HC-MOT-006', hold={'n': 'HC-PRP-002'}, vox=V['LANH'], name='Lành')
    s.cast('THIN', THIN, x='ban-440', face=1, base='HC-MOT-007', vox=V['THIN'], name='Cả Thìn')
    s.prop('HC-PRP-006', 'ban', z=-6).prop('HC-PRP-001', 'ban-150', z=12)
    s.crowd(THO, 6, 1160, 1860, 852, 872, ['HC-MOT-009', 'HC-MOT-007'], faces=-1, seed=12, s0=.9, s1=.96, dim=.4, look='LANH')
    s.vfx('HC-VFX-014', 0, 0, screen=True, z=70, opts=dict(x=1000., y=330.), amount=.7)
    s.shot('MS', on=['THIN', 'LANH'], cam='HC-CAM-001', lines=[('ME', 'Con bảo chăn ấm phải đạp ra. Mày nằm với mẹ hai mươi năm, có đạp chăn bao giờ đâu.', dict(space='narrator', wait=.6))],
           do=[(0, 'LANH', 'gesture', 'HC-MOT-036'), (0, 'THIN', 'look', 'LANH'), (0, 'THIN', 'emo', 'HC-MOT-064'), ('L0e-.6', 'THIN', 'emo', 'HC-MOT-059')], sfx=[(.8, S['giay'], -4)])
    s.shot('CU', on='THIN', lines=[('THIN', 'Đấy! Giấu bà ấy bằng trời!', dict(tone='cười', wait=.2))], over='LANH', do=[('L0', 'THIN', 'emo', 'HC-MOT-052'), ('L0', 'THIN', 'look', 'LANH'), ('L0e+.6', 'THIN', 'emo', 'HC-MOT-053')], post=1.5, sfx=[('L0e+.7', S['coi_ca'], -7)])
    s.shot('MCU', on='LANH', lines=[('LANH', 'Còn mười mấy lá nữa. Mà sắp đến ca đêm của tôi.', dict(wait=.4))], do=[(.1, 'LANH', 'emo', 'HC-MOT-060'), ('L0+1.4', 'LANH', 'look', 'THIN')])
    s.shot('MCU', on='THIN', lines=[('THIN', 'Viết đi. Mười mấy bà mẹ đang đợi, tôi thì chỉ có một.', dict(tone='khẽ', wait=.5))],
           do=[(0, 'THIN', 'base', 'HC-MOT-016'), (.1, 'THIN', 'move', 'ban-350'), ('L0', 'THIN', 'gesture', 'HC-MOT-030'), (0, 'THIN', 'look', 'LANH')])
    s.shot('MCU', on='LANH', lines=[('LANH', 'Áo đâu?')], do=[(0, 'LANH', 'look', 'THIN'), (0, 'LANH', 'emo', 'HC-MOT-056')], over='THIN')
    s.shot('WS', on='LANH', lines=[('THIN', 'Tôi đạp chăn quen rồi.', dict(wait=.7))], dur=6.4, cam='HC-CAM-002',
           do=[(.3, 'THIN', 'move', 'cua'), ('L0e+.2', 'LANH', 'look', 'THIN')], sfx=[('L0e+1.1', S['cua_go'], -2)])
    s.amb(A['lan_dem'], -1).amb(A['gio_van'], -2)
    s.music(M['ww1_nen'], -3, t1='S4', fade_in=1.5, fade_out=3.)
    return s.into('HC-VFX-029', 1.8)


def giuong_trong():
    s = Scene('S4', 'Giường gấp chăn', bg='HC-BG-001', look='ww1_van_phong', space='hut')
    s.cast('LANH', LANH, x='giuong+330', face=-1, base='HC-MOT-001', vox=V['LANH'], name='Lành', emo='HC-MOT-054')
    s.cast('KEN', KEN, x='giuong+540', face=-1, base='HC-MOT-001', vox=V['KEN'], name='Bác Tư Kèn', emo='HC-MOT-060', z=8)
    s.prop('HC-PRP-012', 'giuong', z=4)
    s.crowd(THO, 7, 1150, 1840, 868, 896, ['HC-MOT-001', 'HC-MOT-008'], faces=-1, seed=21, s0=.92, s1=1., dim=.25, emo='HC-MOT-054')
    s.vfx('HC-VFX-015', 820, 905, z=35, strength=.3)
    s.shot('WS', on='LANH', dur=6.4, cam='HC-CAM-018')
    s.shot('AT', at=('giuong-35', 790, 3.5), dur=4.4, cam='HC-CAM-001')
    s.shot('MCU', on='KEN', dy=-80, lines=[('KEN', 'Người ta bảo sưng phổi. Đi lúc gà gáy.', dict(tone='khẽ')), ('KEN', 'Mà ở đây làm gì có gà.', dict(tone='buồn', wait=.7))], do=[(0, 'KEN', 'look', 'LANH'), ('L1', 'KEN', 'look', (300, 900))])
    s.shot('CU', on='LANH', lines=[('LANH', 'Ca ấy là ca của tôi.', dict(take=2, tone='buồn', wait=1.0))], do=[('L0e', 'LANH', 'emo', 'HC-MOT-055')], cam='HC-CAM-001', post=1.2)
    s.shot('MS', on=['LANH', 'KEN'], lines=[('KEN', 'Ừ. Nhưng nói câu đó với ai bây giờ.', dict(tone='khẽ', wait=.4))], do=[(0, 'KEN', 'move', 'giuong+490'), ('L0+.4', 'KEN', 'gesture', 'HC-MOT-043'), ('L0+.65', 'KEN', 'set', {'fy': .80}, dict(dur=2.5)), ('L0e+.3', 'LANH', 'gesture', 'HC-MOT-041')], post=2.4)
    s.amb(A['gio_van'], -1)
    s.quiet(0., 'S2')
    return s


def ken_khong_thoi():
    s = Scene('S6', 'Kèn không thổi', bg='HC-BG-002', look='ww1_lan_dem', space='outdoor')
    s.cast('KEN', KEN, x='thung+300', face=-1, base='HC-MOT-014', vox=V['KEN'], name='Bác Tư Kèn', emo='HC-MOT-060')
    s.cast('LANH', LANH, x='thung', face=1, base='HC-MOT-006', hold={'n': 'HC-PRP-002'}, vox=V['LANH'], name='Lành', emo='HC-MOT-054')
    s.prop('HC-PRP-006', 'thung', z=-6)
    s.vfx('HC-VFX-003', 0, 0, screen=True, z=70)
    s.shot('FS', on=['LANH', 'KEN'], cam='HC-CAM-001', lines=[('KEN', 'Tôi thổi cho người chết ba mươi năm. Chưa ai thuê tôi thổi cho người chết giả vờ sống.', dict(wait=1.0))], do=[('L0+2', 'KEN', 'look', 'LANH')])
    s.shot('CU', on='LANH', lines=[('LANH', 'Bà cụ chỉ có mỗi anh ấy.', dict(tone='khẽ', wait=.5))], cam='HC-CAM-001')
    s.shot('CU', on='KEN', over='LANH', lines=[('KEN', 'Thế bao giờ anh cho bà ấy hết có?', dict(wait=.4))], do=[(0, 'KEN', 'look', 'LANH'), (0, 'KEN', 'emo', 'HC-MOT-061')])
    s.shot('MCU', on='LANH', lines=[('LANH', 'Hết chiến tranh.', dict(take=1, tone='buồn', wait=1.1))], do=[(0, 'LANH', 'look', (980, 860)), ('L0', 'LANH', 'look', (1500, 500))], cam='HC-CAM-001', post=2.6)
    s.amb(A['gio_van'], -1).amb(A['xuong_xa'], -8)
    s.quiet('S2', 'S3+1.2')
    return s


def viet_thay():
    s = Scene('S5', 'Lá thư khác', bg='HC-BG-032', look='ww1_lan_dem', look_opts=dict(ambient=(.82, .74, .62), haze_k=0.), space='hut')
    s.vfx('HC-VFX-019', 470, 400, screen=True, size=92, c='#2a1a14', halo=0., speed=9., lines=['Mẹ ơi, con vẫn khỏe.', 'Dạo này con tập viết,', 'chữ còn xấu, mẹ đừng cười.'], t0=.6, z=60)
    s.shot('AT', at=(960, 560, 1.), cam='HC-CAM-001', lines=[('LANH', 'Mẹ ơi, con vẫn khỏe.', dict(tone='khẽ', wait=.6)), ('LANH', 'Dạo này con tập viết, chữ còn xấu, mẹ đừng cười.', dict(tone='khẽ', wait=.5))], post=1.8,
           sfx=[(.2, S['but'], -1)])
    s.amb(A['gio_van'], -3)
    return s.into('HC-VFX-027', 1.0)


def kiem_duyet():
    s = Scene('S7', 'Hai tờ cùng tên', bg='HC-BG-004', look='ww1_van_phong', space='office')
    s.cast('DUYET', DUYET, x='ban-40', y=805, face=1, base='HC-MOT-005', vox=V['DUYET'], name='Viên kiểm duyệt', hold={'f': 'HC-PRP-002'})
    s.prop('HC-PRP-004', 'ban+150', 706, z=14, depth=1.03)
    s.shot('WS', on='DUYET', dur=5.4, cam='HC-CAM-001')
    s.text('Phòng kiểm duyệt thư, Marseille', .8, 'S1-.2', x=110, y=880, size=58, align='left', c='#efe2c8', plate=.4)
    s.shot('MCU', on='DUYET', lines=[('DUYET', 'Chết ngày hai mươi tư. Viết thư ngày hai mươi chín.', dict(wait=.4))], do=[(0, 'DUYET', 'emo', 'HC-MOT-061'), (0, 'DUYET', 'look', (980, 760))], post=.6)
    s.shot('ECU', on='DUYET', dur=4.8, do=[(.8, 'DUYET', 'look', (1300, 300)), (0, 'DUYET', 'emo', 'HC-MOT-062')], cam='HC-CAM-001')
    s.shot('MS', on='DUYET', lines=[('DUYET', 'Không lộ bí mật quân sự. Không chê bai nhà nước.', dict(wait=.3)), ('DUYET', 'Cho qua.', dict(take=2, tone='khẽ', wait=1.5))],
           do=[('L1e+.1', 'DUYET', 'gesture', 'HC-MOT-050')], sfx=[('L1e+.30', S['dau'], 3)], post=2.2)
    s.amb(A['dong_ho'], 2)
    s.quiet('S2', 'S3')
    return s.into('HC-VFX-026', 1.3)


def me_tra_loi():
    s = Scene('S8', 'Mẹ trả lời', bg='HC-BG-001', look='ww1_lan_dem', space='hut')
    s.cast('LANH', LANH, x='ban', face=-1, base='HC-MOT-006', hold={'n': 'HC-PRP-002'}, vox=V['LANH'], name='Lành')
    s.prop('HC-PRP-006', 'ban', z=-6).prop('HC-PRP-001', 'ban-150', z=12)
    s.vfx('HC-VFX-014', 0, 0, screen=True, z=70, opts=dict(x=1000., y=330.), amount=.7)
    s.shot('MLS', on='LANH', cam='HC-CAM-001', lines=[('ME', 'Dạo này con viết khác. Trước chỉ khoe thịt. Giờ biết hỏi mẹ có rét không.', dict(space='narrator', wait=.7))],
           do=[(0, 'LANH', 'gesture', 'HC-MOT-036')], sfx=[(.2, S['giay'], -2)])
    s.shot('CU', on='LANH', lines=[('ME', 'Mẹ thích thằng bây giờ hơn. Nhưng đừng nói cho thằng trước biết.', dict(space='narrator', wait=.2)), ('LANH', 'Thằng trước nó cũng đang nghe đây ạ.', dict(tone='khẽ', wait=1.2))],
           do=[('L0', 'LANH', 'emo', 'HC-MOT-052'), ('L0e+.2', 'LANH', 'emo', 'HC-MOT-055'), (0, 'LANH', 'look', (850, 800)), ('L1', 'LANH', 'look', (500, 500))], cam='HC-CAM-001', post=2.6)
    s.amb(A['lan_dem'], -3)
    s.music(M['ww1_ru'], -1, fade_in=2., fade_out=1.)
    return s.into('HC-VFX-021', 1.8)


def dau_kia():
    s = Scene('S9', 'Đầu kia', bg='HC-BG-008', look='ww1_binh_minh', space='outdoor')
    s.cast('GAM', GAM, x='chong', face=1, base='HC-MOT-006', hold={'n': 'HC-PRP-003', 'f': 'HC-PRP-002'}, vox=V['GAM'], name='Cô Gấm')
    s.cast('TRAM', 'HC-CHR-014', x='chong+560', face=-1, base='HC-MOT-016', vox='HC-VOX-020', name='Phu trạm')
    s.prop('HC-PRP-006', 'chong', z=-6).prop('HC-PRP-005', 'chong+130', z=14)
    s.shot('WS', on='GAM', cam='HC-CAM-005', lines=[('KE', 'Bà cụ mất từ mùa xuân năm trước. Trước cả lá thư đầu tiên.', dict(wait=1.4))], do=[(0, 'GAM', 'gesture', 'HC-MOT-031')], post=1.)
    s.text('Một làng ven sông, Thái Bình', .8, 'S1-.3', x=110, y=880, size=58, align='left', c='#fff3da', plate=.4)
    s.shot('MCU', on='GAM', lines=[('TRAM', 'Lại thư cho anh Thìn à cô?', dict(take=4, wait=.6)), ('GAM', 'Vâng.', dict(take=1, wait=.5)), ('GAM', 'Bên ấy vẫn còn người viết.', dict(wait=.5))],
           do=[(0, 'GAM', 'gesture', 'HC-MOT-031'), ('L0e', 'GAM', 'look', 'TRAM'), ('L2', 'GAM', 'emo', 'HC-MOT-062')], cam='HC-CAM-001', post=1.)
    s.shot('MS', on='GAM', dur=5.4, dx=-110, sfx=[(.5, S['giay'], -1), (1.6, S['giay'], -3)],
           do=[(.9, 'GAM', 'set', dict(fw=1., fx=.215, fy=.02, hf='hold', head=12., looky=-.6, lookx=.35), dict(dur=2.6, fade=1.5)),
               (2.6, 'GAM', 'drop', 'f'), (3.7, 'GAM', 'look', 'TRAM')])
    s.shot('WS', on='GAM', cam='HC-CAM-002', lines=[('KE', 'Hai người viết thuê, hai đầu biển. Chẳng ai biết mặt ai. Nhưng lá thư nào cũng có người đọc.', dict(wait=.8))], post=4.2)
    s.text('Hết đoạn thử · Người viết thư thuê', 'E-3.4', 'E', y=930, size=50, c='#f4ead6', plate=.45)
    s.amb(A['chim_som'], 1)
    s.music(M['ww1_ket'], 3, fade_in=1.5, fade_out=3.)
    return s


def film():
    return Film('WW1-01', 'Người viết thư thuê (đoạn thử)', 'WW1', [hang_nguoi(), doc_thu(), me_hoi(), giuong_trong(), viet_thay(), ken_khong_thoi(), kiem_duyet(), me_tra_loi(), dau_kia()],
                voices={'KE': 'HC-VOX-001', **V}, names={'KE': 'Người kể', 'ME': 'Bà cụ', 'LANH': 'Lành'},
                notice='Nhân vật và thư từ hư cấu trên nền lịch sử có thật.')
