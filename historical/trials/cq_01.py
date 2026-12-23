"""Đoạn thử 2 • Chiến Quốc • "Thẻ tre thành Hàm Đan", cô lại từ historical/films/CQ-01.film.txt.

Cuộc vây Hàm Đan 259–257 TCN và nạn đói là có thật (Sử ký, quyển 73 và 76); nhân vật, kho phường Đông và tấm thẻ là hư cấu.
"""
from ..core.stage import Scene
from ..pipeline.film import Film
from .sound import A, M, S

MAC, LUU, TAO, HUA, KHUYEN, DO = (f'HC-CHR-0{n}' for n in range(16, 22))
DAN = [f'HC-CHR-0{n}' for n in range(22, 27)]
V = dict(MAC='HC-VOX-005', LUU='HC-VOX-006', TAO='HC-VOX-007', HUA='HC-VOX-008', KHUYEN='HC-VOX-018', NAM='HC-VOX-021', NU='HC-VOX-022')


def hang(s, n=11, seed=3, emo=None, bases=('HC-MOT-010', 'HC-MOT-003', 'HC-MOT-001', 'HC-MOT-016'), look=None):
    return s.crowd(DAN, n, -40, 960, 868, 908, list(bases), faces=1, seed=seed, s0=.92, s1=1.03, dim=.14, emo=emo, look=look)


def cho_kho():
    s = Scene('S1', 'Hàng người trước kho', bg='HC-BG-010', look='cq_som_mai', space='yard')
    s.cast('LUU', LUU, x='cong-330', face=1, base='HC-MOT-010', vox=V['LUU'], name='Bà Lựu')
    s.cast('TAO', TAO, x='cong-215', face=1, base='HC-MOT-010', vox=V['TAO'], name='Bé Tảo', hold={'n': 'HC-PRP-019'}, z=6)
    s.cast('MAC', MAC, x='cong+190', face=-1, base='HC-MOT-016', vox=V['MAC'], name='Mặc', emo='HC-MOT-056', hidden=True)
    s.prop('HC-PRP-013', 'the', 560, z=-20)
    hang(s)
    s.vfx('HC-VFX-002', 960, 890, z=40).vfx('HC-VFX-003', 0, 0, screen=True, z=70)
    s.shot('WS', on=['LUU', 'TAO'], cam='HC-CAM-005', dur=8.4, lines=[('KE', 'Năm 259 trước Công nguyên, quân Tần vây Hàm Đan. Trong thành, sáng nào cũng có một hàng người đứng chờ thóc.', dict(wait=1.2))])
    s.text('THẺ TRE THÀNH HÀM ĐAN', .9, 'S1-.3', x=100, y=822, size=104, spacing=5, c='#2f2118', align='left')
    s.text('Kinh thành nước Triệu · năm 259 trước Công nguyên', 1.8, 'S1-.3', x=106, y=892, size=54, c='#3d2d20', align='left')
    s.shot('AT', at=(430, 650, 2.0), cam='HC-CAM-003', dur=4.6, lines=[('NAM', 'Sao hôm nay mở muộn? Hết rồi phải không?', dict(wait=.5))])
    s.shot('MS', on=['LUU', 'TAO'], lines=[('TAO', 'Bà ơi, người ta bảo số trên thẻ là số thóc. Thế số nào là số người?', dict(wait=.2)), ('LUU', 'Số người thì khỏi ghi. Cứ ngoái lại mà đếm.', dict(wait=.4))],
           do=[(0, 'TAO', 'look', (1300, 520)), ('L0+1.5', 'TAO', 'look', 'LUU'), ('L1', 'LUU', 'look', 'TAO'), ('L1', 'LUU', 'emo', 'HC-MOT-052'), ('L1+1.2', 'TAO', 'gesture', 'HC-MOT-040')], cam='HC-CAM-006')
    s.shot('MLS', on='MAC', lines=[('MAC', 'Xin... xin bà con lùi một bước. Kho mở ngay đây.', dict(wait=.7))],
           do=[(0, 'MAC', 'show'), (.0, 'MAC', 'move', 'cong+60'), ('L0', 'MAC', 'gesture', 'HC-MOT-044')], sfx=[(.1, S['cua_go'], -2)], post=.7)
    s.amb(A['chim_som'], 0).amb(A['dam_dong'], -4)
    s.music(M['cq_nen'], 0, t1='S3', fade_in=2.5)
    return s.into('HC-VFX-022', 1.4)


def tieng_vang():
    s = Scene('S2', 'Tiếng vang', bg='HC-BG-011', look='cq_kho_thoc', space='store')
    s.cast('HUA', HUA, x='bac', face=1, base='HC-MOT-002', vox=V['HUA'], name='Quan Hứa', emo='HC-MOT-060')
    s.cast('MAC', MAC, x='giua+620', face=-1, base='HC-MOT-016', vox=V['MAC'], name='Mặc', emo='HC-MOT-056')
    s.prop('HC-PRP-015', 'giua+470', z=-30, scale=.95)
    s.vfx('HC-VFX-001', 1180, 890, z=-30, strength=.45)
    s.shot('WS', on=['HUA', 'MAC'], dur=6.2, cam='HC-CAM-018', do=[(.3, 'MAC', 'move', 'bac+330')], sfx=[(.4, S['chan_da'], 2)])
    s.shot('MCU', on='HUA', lines=[('HUA', 'Cậu nghe thấy gì?', dict(take=5))], over='MAC')
    s.shot('CU', on='MAC', lines=[('MAC', 'Tiếng chân con.', dict(take=4, wait=.5))], over='HUA', post=.7)
    s.shot('MCU', on='HUA', lines=[('HUA', 'Ta nghe thấy ba trăm thạch. Tháng trước, đi ở đây không có tiếng vang.')], do=[('L0+1.8', 'HUA', 'look', (1500, 300))], cam='HC-CAM-001')
    s.shot('MS', on=['HUA', 'MAC'], lines=[('MAC', 'Vậy thẻ hôm nay ghi bao nhiêu, thưa quan?'), ('HUA', 'Lệnh trên là giữ yên lòng dân. Không ai dạy ta giữ bằng cách nào.', dict(wait=.8))],
           do=[('L1', 'HUA', 'gesture', 'HC-MOT-041'), ('L1', 'MAC', 'emo', 'HC-MOT-054')], post=1.1)
    s.amb(A['kho_rong'], 2)
    s.quiet(0., 'S1')
    return s


def nhat_dao():
    s = Scene('S3', 'Nhát dao thừa', bg='HC-BG-012', look='cq_dem_vay', space='store')
    s.cast('MAC', MAC, x='ban', face=1, base='HC-MOT-006', vox=V['MAC'], name='Mặc', hold={'n': 'HC-PRP-016', 'f': 'HC-PRP-017'})
    s.cast('HUA', HUA, x='cua', face=-1, base='HC-MOT-002', vox=V['HUA'], name='Quan Hứa')
    s.prop('HC-PRP-020', 'ban+140', z=14)
    s.vfx('HC-VFX-009', 'ban+70', 800, z=30, scale=.45)
    s.shot('MS', on='MAC', dur=4.8, do=[(.3, 'MAC', 'gesture', 'HC-MOT-033'), (2.6, 'MAC', 'gesture', 'HC-MOT-033')], cam='HC-CAM-001', sfx=[(.5, S['dao_tre'], 2), (2.8, S['dao_tre'], 2)])
    s.shot('CU', on='MAC', lines=[('MAC', 'Ba trăm với ba nghìn chỉ hơn nhau một khía thôi, quan ạ.', dict(tone='khẽ', wait=.3))], do=[('L0e-.6', 'MAC', 'look', 'HUA')], cam='HC-CAM-001')
    s.shot('MCU', on='HUA', lines=[('HUA', 'Một khía ấy, sau này cậu trả bằng gì?', dict(wait=.4))], do=[(0, 'HUA', 'look', 'MAC')], post=.9)
    s.shot('CU', on='MAC', dur=4., do=[(0, 'MAC', 'emo', 'HC-MOT-063'), (1.3, 'MAC', 'gesture', 'HC-MOT-033')], sfx=[(1.6, S['dao_tre'], 5)], cam='HC-CAM-011')
    s.amb(A['dem_vay'], -1)
    s.quiet('S2-.4', 'S3+1.4')
    return s.into('HC-VFX-023', 1.6)


def ba_nghin():
    s = Scene('S4', 'Ba nghìn', bg='HC-BG-010', look='cq_ngay_gio', space='yard')
    s.cast('LUU', LUU, x='cong-330', face=1, base='HC-MOT-010', vox=V['LUU'], name='Bà Lựu')
    s.cast('TAO', TAO, x='cong-240', face=1, base='HC-MOT-010', vox=V['TAO'], name='Bé Tảo', hold={'n': 'HC-PRP-019'}, z=6)
    s.cast('MAC', MAC, x='cong+90', face=-1, base='HC-MOT-016', vox=V['MAC'], name='Mặc')
    s.prop('HC-PRP-013', 'the', 560, z=-20)
    hang(s, 12, 8, look=[1250, 500])
    s.shot('AT', at=('the', 520, 3.0), dur=2.8, cam='HC-CAM-011', sfx=[(.2, S['the_tre'], 2)])
    s.shot('WS', on='LUU', dur=4.4, lines=[('NU', 'Ba nghìn! Còn những ba nghìn!', dict(wait=.5))], cam='HC-CAM-003', sfx=[('L0+1.2', S['cuoi_dam'], -5)])
    s.shot('MS', on=['TAO', 'MAC'], lines=[('TAO', 'Ba nghìn là bao nhiêu hả chú?', dict(wait=.2)), ('MAC', 'Là... đếm đến mùa xuân chưa hết.', dict(wait=.5))], do=[(0, 'TAO', 'look', 'MAC'), ('L1', 'MAC', 'look', 'TAO'), ('L1', 'MAC', 'emo', 'HC-MOT-056')])
    s.shot('MS', on=['LUU', 'MAC'], lines=[('LUU', 'Khắc đẹp đấy. Khía cuối hơi sâu tay.', dict(wait=.8))], do=[(0, 'LUU', 'look', (1250, 520)), ('L0+1.', 'LUU', 'look', 'MAC'), ('L0e', 'MAC', 'emo', 'HC-MOT-056')], post=1.4)
    s.amb(A['dam_dong'], -2).amb(A['chim_som'], -2)
    s.music(M['cq_hang'], -2, fade_in=.8, fade_out=1.5)
    return s


def hai_cai_bat():
    s = Scene('S5', 'Bát úp', bg='HC-BG-017', look='cq_dem_vay', space='room')
    s.cast('LUU', LUU, x='chieu-120', face=1, base='HC-MOT-009', vox=V['LUU'], name='Bà Lựu')
    s.cast('TAO', TAO, x='chieu+230', face=-1, base='HC-MOT-009', vox=V['TAO'], name='Bé Tảo')
    s.shot('FS', on=['LUU', 'TAO'], cam='HC-CAM-001', lines=[('TAO', 'Bát này của ai mà úp thế bà?', dict(take=1, wait=.9))], do=[(0, 'TAO', 'look', (900, 1000)), ('L0e', 'LUU', 'look', (900, 1000))])
    s.shot('CU', on='LUU', cam='HC-CAM-001', lines=[('LUU', 'Của thằng Thạch. Nó đi Trường Bình.', dict(tone='khẽ', wait=.7))], do=[(0, 'LUU', 'emo', 'HC-MOT-054'), (0, 'LUU', 'look', (1100, 1000))], post=.8)
    s.shot('MCU', on='TAO', lines=[('TAO', 'Bao giờ anh ấy về?', dict(tone='khẽ', wait=.3))], do=[(0, 'TAO', 'look', 'LUU')])
    s.shot('MS', on=['LUU', 'TAO'], lines=[('LUU', 'Về muộn thì bát úp cho khỏi bụi. Cháu ăn đi, đừng nói chuyện với bát.', dict(wait=1.))], do=[('L0', 'LUU', 'look', 'TAO'), ('L0+1.', 'LUU', 'emo', 'HC-MOT-062')], cam='HC-CAM-018', post=1.4)
    s.amb(A['dem_vay'], -2)
    s.quiet('S1', 'S2')
    return s


def so_that():
    s = Scene('S6', 'Số thật', bg='HC-BG-012', look='cq_dem_vay', space='store')
    s.cast('MAC', MAC, x='ban', face=1, base='HC-MOT-006', vox=V['MAC'], name='Mặc', hold={'n': 'HC-PRP-017'})
    s.cast('HUA', HUA, x='ban+330', face=-1, base='HC-MOT-002', vox=V['HUA'], name='Quan Hứa', emo='HC-MOT-060')
    s.prop('HC-PRP-020', 'ban+140', z=14)
    s.shot('MS', on=['MAC', 'HUA'], cam='HC-CAM-001', lines=[('MAC', 'Nói dối cũng phải biết chia. Hôm nay bớt bốn mươi, mai bớt ba mươi tám.', dict(wait=.6)), ('HUA', 'Còn số thật?', dict(take=4, wait=.4))], do=[(0, 'MAC', 'look', (900, 980)), ('L1', 'HUA', 'look', 'MAC')])
    s.shot('CU', on='MAC', lines=[('MAC', 'Số thật mới lạ. Đáng lẽ hết từ mười hôm trước rồi, quan ạ.', dict(tone='khẽ', wait=.5))], do=[('L0', 'MAC', 'look', 'HUA'), ('L0+.8', 'MAC', 'emo', 'HC-MOT-059')], cam='HC-CAM-001')
    s.shot('MCU', on='HUA', lines=[('HUA', 'Chuột nhà này chắc đem thóc đến.', dict(wait=1.0))], do=[(0, 'HUA', 'emo', 'HC-MOT-061'), ('L0e', 'HUA', 'emo', 'HC-MOT-052')], post=1.4)
    s.amb(A['dem_vay'], -1)
    return s


def kho_rong():
    s = Scene('S7', 'Kho rỗng', bg='HC-BG-010', look='cq_ngay_gio', space='yard')
    s.cast('LUU', LUU, x='cong-330', face=1, base='HC-MOT-010', vox=V['LUU'], name='Bà Lựu')
    s.cast('TAO', TAO, x='cong-440', face=1, base='HC-MOT-010', vox=V['TAO'], name='Bé Tảo', hold={'n': 'HC-PRP-019'}, z=6)
    s.cast('MAC', MAC, x='cong+200', face=-1, base='HC-MOT-016', vox=V['MAC'], name='Mặc')
    s.cast('KHUYEN', KHUYEN, x='cong-760', face=1, base='HC-MOT-016', vox=V['KHUYEN'], name='Khuyển', z=12, emo='HC-MOT-058')
    s.prop('HC-PRP-013', 'the', 560, z=-20)
    hang(s, 12, 9, look='KHUYEN')
    s.shot('MLS', on='KHUYEN', follow=True, lines=[('KHUYEN', 'Cái kho này rỗng rồi! Tôi ngủ sát vách, tôi nghe nó kêu!', dict(take=1, tone='gọi to', wait=.4))],
           do=[(0, 'KHUYEN', 'move', 'cong-60'), ('L0+1.', 'KHUYEN', 'gesture', 'HC-MOT-030')], cam='HC-CAM-006')
    s.shot('MCU', on='KHUYEN', lines=[('KHUYEN', 'Thằng này nó bịp cả phố!', dict(take=2, tone='gọi to'))], do=[('L0', 'KHUYEN', 'gesture', 'HC-MOT-030')], post=.2)
    s.shot('WS', on=['LUU', 'MAC'], dur=3.8, cam='HC-CAM-018', do=[(0, 'MAC', 'emo', 'HC-MOT-057')])
    s.shot('MCU', on='LUU', lines=[('LUU', 'Rỗng thì sáng nào cậu cũng dậy sớm đứng đây làm gì? Ngắm nó à?', dict(wait=.2))], do=[(0, 'LUU', 'look', 'KHUYEN'), ('L0+2', 'LUU', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='KHUYEN', lines=[('KHUYEN', 'Tôi... tôi đứng cho ấm.', dict(tone='khẽ', wait=.4))], do=[(0, 'KHUYEN', 'face', -1), (0, 'KHUYEN', 'look', 'LUU'), ('L0', 'KHUYEN', 'emo', 'HC-MOT-059')])
    s.shot('MS', on=['LUU', 'KHUYEN'], lines=[('LUU', 'Ừ. Thế thì xích vào, chừa chỗ cho người khác ấm với.')], do=[('L0', 'LUU', 'gesture', 'HC-MOT-027'), (0, 'KHUYEN', 'face', -1)], sfx=[('L0e+.2', S['cuoi_dam'], -3)], post=1.7)
    s.amb(A['dam_dong'], -2, t1='S2').amb(A['chim_som'], -2)
    s.quiet('S2', 'S3')
    return s.into('HC-VFX-030', 1.5)


def thu_that():
    s = Scene('S8', 'Biết từ hôm nào', bg='HC-BG-010', look='cq_som_mai', space='yard')
    s.cast('MAC', MAC, x='cong+20', face=-1, base='HC-MOT-008', vox=V['MAC'], name='Mặc', hold={'n': 'HC-PRP-017'}, emo='HC-MOT-054')
    s.cast('LUU', LUU, x='cong-330', face=1, base='HC-MOT-010', vox=V['LUU'], name='Bà Lựu')
    s.cast('TAO', TAO, x='cong-440', face=1, base='HC-MOT-010', vox=V['TAO'], name='Bé Tảo', hold={'n': 'HC-PRP-019'}, z=6)
    hang(s, 13, 15, emo='HC-MOT-062', look='MAC')
    s.vfx('HC-VFX-003', 0, 0, screen=True, z=70)
    s.shot('WS', on=['MAC', 'LUU'], lines=[('MAC', 'Hết rồi. Kho hết thóc rồi.', dict(wait=1.2, tone='buồn'))], cam='HC-CAM-018')
    s.shot('CU', on='MAC', lines=[('MAC', 'Những số con treo... con bịa ra cả. Từ hôm đầu tiên.', dict(tone='buồn', wait=.3))], do=[(0, 'MAC', 'look', (900, 950)), ('L0e-.5', 'MAC', 'emo', 'HC-MOT-055')], cam='HC-CAM-001', post=1.6)
    s.shot('MS', on=['LUU', 'MAC'], lines=[('LUU', 'Biết rồi. Biết từ hôm cậu khắc cái khía sâu tay.', dict(wait=1.3))],
           do=[(.1, 'LUU', 'move', 'cong-105'), ('L0+.2', 'LUU', 'base', 'HC-MOT-008'), ('L0+1.2', 'LUU', 'set', dict(nw=1., nx=.33, ny=.415, hn='flat'), dict(dur=3.4, fade=.6)), ('L0+.6', 'MAC', 'look', 'LUU'), ('L0e', 'MAC', 'emo', 'HC-MOT-059')], post=1.2)
    s.shot('CU', on='MAC', lines=[('MAC', 'Vậy... sao sáng nào bà con cũng đến?', dict(tone='khẽ', wait=.4))], do=[(0, 'MAC', 'emo', 'HC-MOT-055'), (0, 'MAC', 'look', 'LUU')])
    s.shot('MCU', on=['LUU', 'MAC'], cam='HC-CAM-001', lines=[('LUU', 'Sáng nào mở mắt ra cũng nghĩ, phải dậy.', dict(wait=.4)), ('LUU', 'Không thì thằng bé coi kho nó đứng một mình.', dict(wait=.4))], do=[(0, 'LUU', 'look', 'MAC'), (0, 'LUU', 'emo', 'HC-MOT-062')], post=1.3)
    s.amb(A['chim_som'], 0)
    s.quiet('S1-.5', 'S2+.8')
    s.music(M['cq_ket'], -1, t0='S4', fade_in=3.)
    return s.into('HC-VFX-030', 1.8)


def chuot_dem_thoc():
    s = Scene('S9', 'Chuột đem thóc đến', bg='HC-BG-013', look='cq_dem_vay', space='yard')
    s.cast('LUU', LUU, x='cua-260', face=1, base='HC-MOT-011', vox=V['LUU'], name='Bà Lựu', hold={'n': 'HC-PRP-018'})
    s.cast('TAO', TAO, x='cua-370', face=1, base='HC-MOT-010', vox=V['TAO'], name='Bé Tảo', hold={'n': 'HC-PRP-019'}, z=6)
    s.crowd(DAN, 8, -120, 760, 870, 902, ['HC-MOT-011', 'HC-MOT-010'], faces=1, seed=33, s0=.93, s1=1., dim=.2)
    s.vfx('HC-VFX-003', 0, 0, screen=True, z=70)
    s.shot('WS', on=['LUU', 'TAO'], cam='HC-CAM-003', lines=[('KE', 'Mỗi sáng họ nhận nửa đấu. Mỗi đêm, ai còn cầm được, đem trả lại một nắm.', dict(wait=1.2))], do=[(.6, 'LUU', 'move', 'cua-130'), (.9, 'TAO', 'move', 'cua-240')],
           sfx=[('L0+3', S['thoc'], -3)], post=.8)
    s.shot('MS', on=['TAO', 'LUU'], lines=[('TAO', 'Bà ơi, cho rồi lại lấy, lấy rồi lại cho, thế thì để làm gì?', dict(take=1, tone='khẽ'))], do=[(0, 'TAO', 'look', 'LUU')])
    s.shot('ECU', on='LUU', lines=[('LUU', 'Để có cái mà đi lấy.', dict(tone='khẽ', wait=.9))], do=[('L0', 'LUU', 'look', 'TAO'), ('L0', 'LUU', 'emo', 'HC-MOT-052')], cam='HC-CAM-001', post=1.2)
    s.shot('EWS', on=['LUU', 'TAO'], dur=6.4, cam='HC-CAM-004')
    s.text('Hết đoạn thử · Thẻ tre thành Hàm Đan', 'S3+1.8', 'E', y=930, size=50, c='#f4ead6', plate=.45)
    s.amb(A['dem_vay'], 0)
    s.music(M['cq_ket'], 3, fade_in=.5, fade_out=3.)
    return s


def film():
    return Film('CQ-01', 'Thẻ tre thành Hàm Đan (đoạn thử)', 'CQ', [cho_kho(), tieng_vang(), nhat_dao(), ba_nghin(), hai_cai_bat(), so_that(), kho_rong(), thu_that(), chuot_dem_thoc()],
                voices={'KE': 'HC-VOX-001', **V}, names={'KE': 'Người kể', 'NAM': 'Người trong hàng', 'NU': 'Người trong hàng'},
                notice='Nhân vật và tấm thẻ hư cấu trên nền cuộc vây Hàm Đan 259–257 TCN.')
