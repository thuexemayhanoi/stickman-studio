"""Đoạn thử 2 • Chiến Quốc • "Thẻ tre thành Hàm Đan", cô lại từ historical/films/CQ-01.film.txt.

Cuộc vây Hàm Đan 259–257 TCN và nạn đói là có thật (Sử ký, quyển 73 và 76); nhân vật, kho phường Đông và tấm thẻ là hư cấu.
"""
from ..core.stage import Scene
from ..pipeline.film import Film
from .blocking import tay
from .sound import A, M, S

MAC, LUU, TAO, HUA, KHUYEN, DO = (f'HC-CHR-0{n}' for n in range(16, 22))
DAN = [f'HC-CHR-0{n}' for n in range(22, 27)]
NEN = [DAN[0], DAN[3], DAN[4], 'HC-CHR-027', 'HC-CHR-029', 'HC-CHR-030']             # người trong đám đông: không trùng mẫu với hai người có tên trong hàng (DAN[1], DAN[2])
V = dict(MAC='HC-VOX-005', LUU='HC-VOX-006', TAO='HC-VOX-007', HUA='HC-VOX-008', KHUYEN='HC-VOX-018', NAM='HC-VOX-021', NU='HC-VOX-022')


CAN = dict(x=960, y=540, depth=2.)                                       # đạo cụ cỡ cận phủ kín khung, đi với cỡ máy AT (960, 540, 1.)
THE_CU, THE_MOI = dict(khia=3), dict(khia=3, sau=1.)                     # thẻ ba trăm; thẻ ba nghìn có thêm khía cuối lỡ tay


def hang(s, n=7, seed=3, emo=None, bases=('HC-MOT-010', 'HC-MOT-003', 'HC-MOT-001'), look=None, x1=520, nam=True, nen=NEN, nu=True, noi='HC-MOT-010'):
    """Hàng chờ thóc: đám đông ở đuôi hàng, hai người có mặt có tên ngay sau vai chính để phản ứng và nói thay cả hàng."""
    if nu:
        s.cast('NU', DAN[1], x='cong-452', face=1, base=noi, vox=V['NU'], name='Người trong hàng', z=-4, emo=emo)
    if nam:
        s.cast('NAM', DAN[2], x='cong-612', face=1, base=noi, vox=V['NAM'], name='Người trong hàng', z=-6, emo=emo)
    return s.crowd(nen, n, -60, x1, 868, 902, list(bases), faces=1, seed=seed, s0=.94, s1=1.02, dim=.14, emo=emo, look=look)


def cho_kho():
    s = Scene('S1', 'Hàng người trước kho', bg='HC-BG-010', look='cq_som_mai', space='yard')
    s.cast('LUU', LUU, x='cong-330', face=1, base='HC-MOT-010', vox=V['LUU'], name='Bà Lựu')
    s.cast('TAO', TAO, x='cong-205', face=1, base='HC-MOT-010', vox=V['TAO'], name='Bé Tảo', hold={'n': 'HC-PRP-019'}, z=6)
    s.cast('MAC', MAC, x='cong+190', face=-1, base='HC-MOT-011', vox=V['MAC'], name='Mặc', emo='HC-MOT-056', hidden=True)
    s.prop('HC-PRP-013', 'the', 560, z=-20, **THE_CU)
    hang(s, emo='HC-MOT-060', nen=NEN[:4] + NEN[5:])
    s.vfx('HC-VFX-002', 960, 890, z=40).vfx('HC-VFX-003', 0, 0, screen=True, z=70)
    s.shot('WS', on=['LUU', 'TAO'], cam='HC-CAM-005', dur=8.4, lines=[('KE', 'Năm 259 trước Công nguyên, quân Tần vây Hàm Đan. Trong thành, sáng nào cũng có một hàng người đứng chờ thóc.', dict(wait=1.2))])
    s.text('THẺ TRE THÀNH HÀM ĐAN', .7, 'S1-.3', x=100, y=156, size=122, spacing=5, c='#fff3d6', align='left', plate=1.)
    s.text('Nước Triệu, năm 259 trước Công nguyên · chuyện hư cấu', 1.5, 'S1-.3', x=104, y=248, size=76, c='#fff3d6', align='left')
    s.shot('MS', on=['NAM', 'NU'], cam='HC-CAM-018', dx=-70, dur=4.6, lines=[('NAM', 'Sao hôm nay mở cửa muộn thế? Hết thóc rồi à?', dict(take=1, wait=.5))],
           do=[(.1, 'NAM', 'gesture', 'HC-MOT-039'), ('L0+.6', 'NAM', 'look', 'NU'), ('L0+.9', 'NU', 'face', -1), ('L0+1.2', 'NU', 'look', 'NAM'), ('L0+1.5', 'NU', 'gesture', 'HC-MOT-037')])
    s.shot('MS', on=['LUU', 'TAO'], lines=[('TAO', 'Bà ơi, người ta bảo số trên thẻ là số thóc. Thế số nào là số người?', dict(wait=.2)), ('LUU', 'Số người thì khỏi ghi. Cứ ngoái lại mà đếm.', dict(wait=.4))],
           do=[(0, 'NU', 'face', 1), (0, 'TAO', 'look', (1300, 520)), (.3, 'TAO', 'gesture', 'HC-MOT-030'), ('L0+2.4', 'TAO', 'look', 'LUU'), ('L1', 'LUU', 'look', 'TAO'), ('L1', 'LUU', 'emo', 'HC-MOT-052'), ('L1+1.2', 'TAO', 'gesture', 'HC-MOT-040')], cam='HC-CAM-006', dx=170, dy=-50)
    s.shot('MLS', on='MAC', lines=[('MAC', 'Xin... xin bà con lùi một bước. Kho mở ngay đây.', dict(wait=.7))],
           do=[(0, 'MAC', 'show'), (.0, 'MAC', 'move', 'cong+60'), ('L0', 'MAC', 'gesture', 'HC-MOT-044')], sfx=[(.1, S['cua_go'], -2)], post=.7)
    s.amb(A['chim_som'], 0).amb(A['dam_dong'], -4)
    s.music(M['cq_nen'], 0, t1='S3', fade_in=2.5)
    return s.into('HC-VFX-022', 1.4)


def tieng_vang():
    s = Scene('S2', 'Tiếng vang', bg='HC-BG-011', look='cq_kho_thoc', space='store')
    s.cast('HUA', HUA, x='bac', face=1, base='HC-MOT-002', vox=V['HUA'], name='Quan Hứa', emo='HC-MOT-060')
    s.cast('MAC', MAC, x='giua+620', face=-1, base='HC-MOT-011', vox=V['MAC'], name='Mặc', emo='HC-MOT-056')
    s.prop('HC-PRP-015', 'giua+470', z=-30, scale=.95)
    s.vfx('HC-VFX-001', 1180, 890, z=-30, strength=.45)
    s.shot('WS', on=['HUA', 'MAC'], dur=6.2, cam='HC-CAM-018', do=[(.3, 'MAC', 'move', 'bac+350', dict(dur=5.4)), (1.2, 'HUA', 'look', 'MAC'), (5.4, 'MAC', 'gesture', 'HC-MOT-039')], sfx=[(1.08, S['chan_da'], 2), (3.48, S['chan_da'], 1)])
    s.shot('MCU', on='HUA', lines=[('HUA', 'Cậu nghe thấy gì?', dict(take=5))], over='MAC', do=[(0, 'HUA', 'look', 'MAC')])
    s.shot('CU', on='MAC', lines=[('MAC', 'Dạ, tiếng chân con.', dict(take=2, wait=.5))], over='HUA', post=.7, do=[(0, 'MAC', 'look', (1200, 1000)), ('L0', 'MAC', 'look', 'HUA')])
    s.shot('MCU', on='HUA', lines=[('HUA', 'Ta nghe thấy ba trăm thạch. Tháng trước, đi ở đây không có tiếng vang.')], cam='HC-CAM-018', dx=-185,
           do=[(0, 'HUA', 'look', (1500, 300)), (.1, 'HUA', 'gesture', 'HC-MOT-039'), ('L0e-1.6', 'HUA', 'gesture', 'HC-MOT-037')])
    s.shot('MS', on=['HUA', 'MAC'], lines=[('MAC', 'Vậy thẻ hôm nay ghi bao nhiêu, thưa quan?'), ('HUA', 'Lệnh trên là giữ yên lòng dân. Không ai dạy ta giữ bằng cách nào.', dict(wait=.8))], cam='HC-CAM-018',
           do=[(0, 'HUA', 'look', 'MAC'), (.1, 'MAC', 'gesture', 'HC-MOT-027'), ('L1-.5', 'HUA', 'gesture', 'HC-MOT-041'), ('L1+1.6', 'HUA', 'look', (1500, 700)), ('L1+2', 'MAC', 'emo', 'HC-MOT-054'), ('L1e-.6', 'MAC', 'look', (700, 1000)), ('L1e-.9', 'HUA', 'gesture', 'HC-MOT-037')], post=1.1)
    s.amb(A['kho_rong'], 2)
    s.quiet(0., 'S1')
    return s


def nhat_dao():
    """Nhát khắc quyết định nằm trong khung cỡ cận (S3): ba khía đều tay, khía thứ tư trượt sâu; rồi mới tới mặt Mặc."""
    s = Scene('S3', 'Nhát dao thừa', bg='HC-BG-012', look='cq_dem_vay', space='room')
    s.cast('MAC', MAC, x='ban', face=1, base='HC-MOT-006', vox=V['MAC'], name='Mặc', hold={'n': ('HC-PRP-016', dict(goc=78.)), 'f': ('HC-PRP-017', dict(khia=3, goc=-2.))})
    s.cast('HUA', HUA, x='cua', face=-1, base='HC-MOT-002', vox=V['HUA'], name='Quan Hứa')
    s.prop('HC-PRP-020', 'ban+140', z=14)
    s.prop('HC-PRP-013', **CAN, t0='S3', t1='S4', can=[.35, 1.05], sau=1.)
    s.vfx('HC-VFX-009', 'ban+133', 764, z=30, scale=.45, t0=.7, t1='S1')
    s.shot('AT', at=(935, 742, 2.9), dur=4.8, do=[(0, 'MAC', 'set', dict(fx=.232, fy=.335), dict(fade=.01)), (.3, 'MAC', 'gesture', 'HC-MOT-033'), (2.6, 'MAC', 'gesture', 'HC-MOT-033')], cam='HC-CAM-001', sfx=[(.7, S['dao_tre'], 2), (3., S['dao_tre'], 2)])
    s.shot('MCU', on='MAC', lines=[('MAC', 'Ba trăm với ba nghìn chỉ hơn nhau một khía thôi, quan ạ.', dict(tone='khẽ', wait=.3))], do=[(0, 'MAC', 'look', (1000, 800)), ('L0e-1.2', 'MAC', 'look', 'HUA')], cam='HC-CAM-018')
    s.shot('MCU', on='HUA', dy=-35, lines=[('HUA', 'Một khía ấy, sau này cậu trả bằng gì?', dict(wait=.4))], do=[(0, 'HUA', 'look', 'MAC'), ('L0e-.2', 'HUA', 'gesture', 'HC-MOT-037')], post=.9)
    s.shot('AT', at=(960, 540, 1.), dur=2.3, cam='HC-CAM-018', sfx=[(.4, S['dao_tre'], -2), (1.02, S['dao_tre'], 6), (1.06, S['the_tre'], 1)])
    s.shot('MCU', on='MAC', dur=3.6, cam='HC-CAM-011',
           do=[(-1., 'MAC', 'hold', {'f': ('HC-PRP-017', dict(khia=3, sau=1., goc=-2.))}), (-1., 'MAC', 'emo', 'HC-MOT-057', dict(amp=1.25)), (-1., 'MAC', 'look', (1010, 770)), (-.8, 'MAC', 'set', dict(mouth=.05, fx=.225, fy=.40)),
               (.05, 'MAC', 'set', dict(lean=-7, bend=2, neck=-4, head=-3, shrug=.7), dict(dur=1.5, fade=.16)), (2., 'MAC', 'look', 'HUA')])
    s.amb(A['dem_vay'], -1)
    s.quiet('S2-.4', 'S4+1.6')
    return s.into('HC-VFX-023', 1.6)


def ba_nghin():
    s = Scene('S4', 'Ba nghìn', bg='HC-BG-010', look='cq_ngay_gio', space='yard')
    s.cast('LUU', LUU, x='cong-330', face=1, base='HC-MOT-010', vox=V['LUU'], name='Bà Lựu')
    s.cast('TAO', TAO, x='cong-205', face=1, base='HC-MOT-010', vox=V['TAO'], name='Bé Tảo', hold={'n': 'HC-PRP-019'}, z=6)
    s.cast('MAC', MAC, x='cong+90', face=-1, base='HC-MOT-002', vox=V['MAC'], name='Mặc', emo='HC-MOT-056')
    s.prop('HC-PRP-013', 'the', 560, z=-20, **THE_MOI)
    hang(s, 5, 8, look=[1250, 500], emo='HC-MOT-060', noi='HC-MOT-003', x1=380, nen=NEN[1:])
    s.cast('ONG', DAN[0], x='cong-800', face=1, base='HC-MOT-004', name='Ông lão', z=-8, emo='HC-MOT-060')
    s.shot('AT', at=('the', 630, 2.75), dur=2.8, cam='HC-CAM-011', do=[(0, 'NU', 'hide'), ('E', 'NU', 'show')], sfx=[(.2, S['the_tre'], 2)])
    s.shot('MS', on=['ONG', 'NU'], dur=5.4, lines=[('NU', 'Ba nghìn! Còn những ba nghìn!', dict(take=3, wait=.7))], cam='HC-CAM-018', dx=-50,             # tin truyền dọc hàng, từng cái lưng thẳng dậy
           do=[(.1, 'NU', 'look', (1250, 480)), (.15, 'NU', 'base', 'HC-MOT-016', dict(fade=.8)), ('L0', 'NU', 'emo', 'HC-MOT-053'), ('L0', 'NU', 'gesture', 'HC-MOT-030'), ('L0+.5', 'NAM', 'gesture', 'HC-MOT-039'), ('L0+.4', 'NAM', 'base', 'HC-MOT-010', dict(fade=.6)),
               ('L0+.7', 'NAM', 'emo', 'HC-MOT-052'), ('L0+1.5', 'NAM', 'face', -1), ('L0+1.6', 'NAM', 'look', 'ONG'), ('L0+1.7', 'NAM', 'set', dict(fw=1., fx=.27, fy=.55, hf='open', lean=6)), ('L0+1.9', 'ONG', 'emo', 'HC-MOT-052'), ('L0+1.9', 'ONG', 'look', 'NAM'), ('L0+2.4', 'ONG', 'gesture', 'HC-MOT-038'), ('L0e+.2', 'NU', 'gesture', 'HC-MOT-045')],
           sfx=[('L0+1.4', S['cuoi_dam'], -5)])
    s.shot('MS', on=['TAO', 'MAC'], lines=[('TAO', 'Ba nghìn là bao nhiêu hả chú?', dict(wait=.2)), ('MAC', 'Là... đếm tới mùa xuân cũng chưa hết.', dict(take=1, wait=.5))], cam='HC-CAM-018', dx=60,
           do=[(0, 'TAO', 'look', 'MAC'), (0, 'MAC', 'look', 'TAO'), ('L1-.2', 'MAC', 'gesture', 'HC-MOT-027'), ('L1e-.6', 'MAC', 'look', (900, 1000)), ('L1e-.4', 'TAO', 'gesture', 'HC-MOT-038')])
    s.shot('MS', on=['LUU', 'MAC'], lines=[('LUU', 'Khắc đẹp đấy. Khía cuối hơi sâu tay.', dict(wait=.8))], cam='HC-CAM-001', dx=90,
           do=[(0, 'LUU', 'look', (1165, 640)), (0, 'MAC', 'look', 'LUU'), ('L0+1.', 'LUU', 'set', dict(fw=1., fx=.44, fy=.80, hf='point', lean=4.), dict(dur=2.3, fade=.45)), ('L0e-.2', 'LUU', 'look', 'MAC'), ('L0e-.3', 'MAC', 'emo', 'HC-MOT-057'), ('L0e-.3', 'MAC', 'set', dict(mouth=0.)), ('L0e+.5', 'MAC', 'look', (900, 1000)), ('L0e+.3', 'LUU', 'emo', 'HC-MOT-052')], post=1.6)
    s.amb(A['dam_dong'], -2).amb(A['chim_som'], -2)
    s.music(M['cq_hang'], -2, fade_in=.8, fade_out=1.5)
    return s


def hai_cai_bat():
    s = Scene('S5', 'Bát úp', bg='HC-BG-017', look='cq_dem_vay', space='room', bg_opts=dict(mam=False))
    s.cast('LUU', LUU, x='chieu-120', face=1, base='HC-MOT-009', vox=V['LUU'], name='Bà Lựu')
    s.cast('TAO', TAO, x='chieu+212', face=-1, base='HC-MOT-009', vox=V['TAO'], name='Bé Tảo')
    s.prop('HC-PRP-022', 'chieu+62', 893, z=30, kieu='mam')
    s.shot('AT', at=(905, 765, 2.7), cam='HC-CAM-001', lines=[('TAO', 'Bát này của ai mà úp thế bà?', dict(take=1, wait=1.))],
           do=[(0, 'TAO', 'look', (912, 900)), ('L0', 'TAO', 'gesture', 'HC-MOT-030'), ('L0e-.7', 'TAO', 'look', 'LUU'), (0, 'LUU', 'look', 'TAO'), ('L0e-.3', 'LUU', 'look', (912, 900))], post=.4)
    s.shot('AT', at=(918, 846, 8.3), dur=2., cam='HC-CAM-001', do=[(0, 'LUU', 'hide'), (0, 'TAO', 'hide'), ('E', 'LUU', 'show'), ('E', 'TAO', 'show')])
    s.shot('CU', on='LUU', cam='HC-CAM-018', lines=[('LUU', 'Của thằng Thạch. Nó đi Trường Bình.', dict(tone='khẽ', wait=.4))], do=[(0, 'LUU', 'emo', 'HC-MOT-054'), (0, 'LUU', 'look', (1100, 1000))], post=.8)
    s.shot('MCU', on='TAO', cam='HC-CAM-018', dx=190, lines=[('TAO', 'Bao giờ anh ấy về?', dict(tone='khẽ', wait=.3))], do=[(0, 'TAO', 'look', 'LUU')])
    s.shot('AT', at=(900, 770, 2.9), lines=[('LUU', 'Về muộn thì bát úp cho khỏi bụi. Cháu ăn đi, đừng nói chuyện với bát.', dict(wait=1.))], cam='HC-CAM-018', post=1.4,
           do=[(0, 'LUU', 'look', (912, 900)), ('L0+.9', 'LUU', 'look', 'TAO'), ('L0+1.', 'LUU', 'emo', 'HC-MOT-062'), ('L0+2.1', 'LUU', 'gesture', 'HC-MOT-028'), ('L0e-1.4', 'TAO', 'gesture', 'HC-MOT-038'), ('L0e-.2', 'TAO', 'set', dict(tay(TAO, 1062, -1, ('f', 992, 850), ('n', 1000, 860)), hf='flat', hn='flat', lean=12.), dict(dur=4., fade=.7)), ('L0e+.1', 'TAO', 'look', (985, 870)), ('L0e+.5', 'LUU', 'look', (912, 900))])
    s.amb(A['dem_vay'], -2)
    s.quiet('S1', 'S3')
    return s


def so_that():
    s = Scene('S6', 'Số thật', bg='HC-BG-012', look='cq_dem_vay', space='room')
    s.cast('MAC', MAC, x='ban', face=1, base='HC-MOT-006', vox=V['MAC'], name='Mặc', hold={'f': ('HC-PRP-017', dict(khia=2, goc=-2.))})
    s.cast('HUA', HUA, x='ban+450', face=-1, base='HC-MOT-002', vox=V['HUA'], name='Quan Hứa', emo='HC-MOT-060')
    s.prop('HC-PRP-020', 'ban+140', z=14)
    s.shot('MS', on=['MAC', 'HUA'], cam='HC-CAM-018', lines=[('MAC', 'Nói dối cũng phải biết chia. Hôm nay bớt bốn mươi, mai bớt ba mươi tám.', dict(wait=.6)), ('HUA', 'Vậy còn con số thật?', dict(take=1, wait=.4))],
           do=[(0, 'MAC', 'look', (980, 800)), (0, 'HUA', 'look', (980, 800)), ('L0+1.7', 'MAC', 'gesture', 'HC-MOT-046'), ('L0+2.', 'HUA', 'gesture', 'HC-MOT-041'), ('L1-.3', 'HUA', 'look', 'MAC'), ('L1+.2', 'MAC', 'look', 'HUA')])
    s.shot('MCU', on='MAC', lines=[('MAC', 'Số thật mới lạ. Đáng lẽ hết từ mười hôm trước rồi, quan ạ.', dict(tone='khẽ', wait=.5))], cam='HC-CAM-018',
           do=[(0, 'MAC', 'emo', 'HC-MOT-056'), ('L0', 'MAC', 'look', 'HUA'), ('L0+1.2', 'MAC', 'gesture', 'HC-MOT-037'), ('L0e', 'MAC', 'emo', 'HC-MOT-061'), ('L0e', 'MAC', 'set', dict(mouth=0.))])
    s.shot('MCU', on='HUA', cam='HC-CAM-018', dx=250, dy=-85, lines=[('HUA', 'Có khi, chuột nó mang thóc đến cho ta.', dict(wait=1.0))], do=[(0, 'HUA', 'emo', 'HC-MOT-061'), (.1, 'HUA', 'gesture', 'HC-MOT-039'), ('L0e-.3', 'HUA', 'look', 'MAC'), ('L0e', 'HUA', 'emo', 'HC-MOT-052')], post=1.4)
    s.amb(A['dem_vay'], -1)
    return s


def kho_rong():
    s = Scene('S7', 'Kho rỗng', bg='HC-BG-010', look='cq_ngay_gio', space='yard')
    s.cast('LUU', LUU, x='cong-360', face=1, base='HC-MOT-010', vox=V['LUU'], name='Bà Lựu')
    s.cast('TAO', TAO, x='cong-500', face=1, base='HC-MOT-010', vox=V['TAO'], name='Bé Tảo', hold={'n': 'HC-PRP-019'}, z=6)
    s.cast('MAC', MAC, x='cong+225', face=-1, base='HC-MOT-002', vox=V['MAC'], name='Mặc', emo='HC-MOT-056')
    s.cast('KHUYEN', KHUYEN, x='cong-215', face=1, base='HC-MOT-003', vox=V['KHUYEN'], name='Khuyển', z=12, emo='HC-MOT-058')
    s.prop('HC-PRP-013', 'the', 560, z=-20, **THE_MOI)
    hang(s, 5, 9, look='KHUYEN', nu=False, x1=540)
    s.shot('MLS', on='KHUYEN', lead=0., dx=-60, lines=[('KHUYEN', 'Cái kho này rỗng rồi! Tôi ngủ sát vách, tôi nghe nó kêu!', dict(take=1, tone='gọi to', wait=.4))], cam='HC-CAM-018',
           do=[(0, 'KHUYEN', 'base', 'HC-MOT-016'), (.1, 'KHUYEN', 'move', 'cong-70'), ('L0+.3', 'KHUYEN', 'gesture', 'HC-MOT-030'), ('L0+2.1', 'KHUYEN', 'face', -1), ('L0+2.1', 'KHUYEN', 'look', 'LUU'), ('L0+2.3', 'KHUYEN', 'gesture', 'HC-MOT-027')])
    s.shot('MCU', on='KHUYEN', cam='HC-CAM-018', dx=80, lines=[('KHUYEN', 'Thằng này nó bịp cả phố!', dict(take=2, tone='gọi to'))], do=[(0, 'KHUYEN', 'face', 1), (0, 'KHUYEN', 'look', 'MAC'), ('L0', 'KHUYEN', 'gesture', 'HC-MOT-030')], post=.2)
    s.shot('WS', on=['LUU', 'MAC'], dur=3.8, cam='HC-CAM-018', do=[(0, 'MAC', 'emo', 'HC-MOT-057'), (0, 'MAC', 'set', dict(mouth=0.)), (.2, 'MAC', 'gesture', 'HC-MOT-048'), (1., 'TAO', 'look', 'LUU'), (1.7, 'LUU', 'gesture', 'HC-MOT-039'), (2.4, 'MAC', 'look', (900, 1000))])
    s.shot('MCU', on='LUU', cam='HC-CAM-018', dx=290, lines=[('LUU', 'Rỗng thì sáng nào cậu cũng dậy sớm đứng đây làm gì? Ngắm nó à?', dict(wait=.2))], do=[(0, 'KHUYEN', 'face', -1), (0, 'LUU', 'look', 'KHUYEN'), ('L0+1.8', 'LUU', 'gesture', 'HC-MOT-027'), ('L0+2', 'LUU', 'emo', 'HC-MOT-052')])
    s.shot('MCU', on='KHUYEN', cam='HC-CAM-018', dx=60, lines=[('KHUYEN', 'Tôi... tôi đứng cho ấm.', dict(tone='khẽ', wait=.4))], do=[(0, 'KHUYEN', 'look', (900, 1000)), (0, 'KHUYEN', 'base', 'HC-MOT-011'), (0, 'KHUYEN', 'set', dict(shrug=.75, bend=9., head=6.), dict(dur=30., fade=.4)), ('L0', 'KHUYEN', 'emo', 'HC-MOT-056'), ('L0+.8', 'KHUYEN', 'look', 'LUU')])
    s.shot('MS', on=['LUU', 'KHUYEN'], cam='HC-CAM-018', dx=60, lines=[('LUU', 'Ừ. Thế thì xích vào, chừa chỗ cho người khác ấm với.')], do=[('L0+.5', 'LUU', 'gesture', 'HC-MOT-028'), ('L0e-.6', 'KHUYEN', 'move', 'cong-185'), ('L0e+.2', 'KHUYEN', 'emo', 'HC-MOT-052'), ('L0e+.5', 'KHUYEN', 'face', 1)], sfx=[('L0e+.2', S['cuoi_dam'], -3)], post=2.)
    s.amb(A['dam_dong'], -2, t1='S2').amb(A['chim_som'], -2)
    s.quiet('S2', 'S3')
    return s.into('HC-VFX-029', 1.8)


DAT_TAY = dict(tay(LUU, 1144, 1, ('f', 1267, 838)), hf='flat', lean=7., bend=4., lookx=.9)      # bàn tay bà Lựu úp lên tay Mặc đang giữ tấm thẻ


def thu_that():
    s = Scene('S8', 'Biết từ hôm nào', bg='HC-BG-010', look='cq_som_mai', space='yard')
    s.cast('MAC', MAC, x='cong+40', face=-1, base='HC-MOT-008', vox=V['MAC'], name='Mặc', hold={'n': ('HC-PRP-017', THE_MOI)}, emo='HC-MOT-054')
    s.cast('LUU', LUU, x='cong-330', face=1, base='HC-MOT-010', vox=V['LUU'], name='Bà Lựu')
    s.cast('TAO', TAO, x='cong-470', face=1, base='HC-MOT-010', vox=V['TAO'], name='Bé Tảo', hold={'n': 'HC-PRP-019'}, z=6)
    hang(s, 6, 15, emo='HC-MOT-062', look='MAC', nu=False)
    s.vfx('HC-VFX-003', 0, 0, screen=True, z=70)
    s.shot('MLS', on=['MAC', 'LUU'], lines=[('MAC', 'Hết rồi. Kho hết thóc rồi.', dict(wait=1.2, tone='buồn'))], cam='HC-CAM-018')
    s.shot('MCU', on='MAC', lines=[('MAC', 'Những số con treo... con bịa ra cả. Từ hôm đầu tiên.', dict(tone='buồn', wait=.3))], do=[(0, 'MAC', 'look', (900, 950)), ('L0e-.5', 'MAC', 'emo', 'HC-MOT-055'), ('L0e+.1', 'MAC', 'set', dict(neck=16, head=9, shrug=.55), dict(dur=3., fade=.7))], cam='HC-CAM-018', dx=150, post=1.6)
    s.shot('MS', on=['LUU', 'MAC'], lines=[('LUU', 'Cả phường biết rồi. Biết từ hôm cậu khắc cái khía sâu tay.', dict(take=2, wait=2.3))], cam='HC-CAM-018',
           do=[(0, 'LUU', 'move', 'cong-126', dict(dur=1.75)), (1.8, 'LUU', 'base', 'HC-MOT-008', dict(fade=1.2)), ('L0+.55', 'LUU', 'set', dict(DAT_TAY), dict(fade=.6)), ('L0+.6', 'MAC', 'look', 'LUU'), ('L0e-.2', 'MAC', 'emo', 'HC-MOT-055'), ('L0e-.2', 'MAC', 'set', dict(mouth=0.), dict(dur=2.))], post=1.2)
    s.shot('MCU', on='MAC', lines=[('MAC', 'Vậy... sao sáng nào bà con cũng đến?', dict(tone='khẽ', wait=.4))], do=[(0, 'MAC', 'emo', 'HC-MOT-055'), (0, 'MAC', 'look', 'LUU')], cam='HC-CAM-018')
    s.shot('MCU', on=['LUU', 'MAC'], cam='HC-CAM-018', lines=[('LUU', 'Sáng nào mở mắt ra cũng nghĩ, phải dậy.', dict(wait=.4)), ('LUU', 'Không thì thằng bé coi kho nó đứng một mình.', dict(wait=.4))],
           do=[(0, 'LUU', 'look', 'MAC'), (0, 'LUU', 'emo', 'HC-MOT-062'), (0, 'LUU', 'set', dict(fw=0., lean=0, bend=0), dict(fade=.5)), ('L0+.3', 'LUU', 'gesture', 'HC-MOT-027'), ('L1+.9', 'LUU', 'set', dict(DAT_TAY), dict(fade=.6)), ('L1e-.8', 'MAC', 'emo', 'HC-MOT-062'), ('L1e-.6', 'MAC', 'look', (900, 1000))], post=1.5)
    s.amb(A['chim_som'], 0)
    s.quiet('S1-.5', 'S2+.8')
    s.music(M['cq_ket'], -1, t0='S4', fade_in=3.)
    return s.into('HC-VFX-021', 1.8)


def chuot_dem_thoc():
    s = Scene('S9', 'Chuột đem thóc đến', bg='HC-BG-013', look='cq_dem_vay', space='yard')
    s.cast('LUU', LUU, x='cua-300', face=1, base='HC-MOT-011', vox=V['LUU'], name='Bà Lựu', hold={'n': 'HC-PRP-018'})
    s.cast('TAO', TAO, x='cua-430', face=1, base='HC-MOT-010', vox=V['TAO'], name='Bé Tảo', hold={'n': 'HC-PRP-019'}, z=6)
    s.crowd(DAN, 6, -120, 640, 870, 902, ['HC-MOT-011', 'HC-MOT-010'], faces=1, seed=33, s0=.93, s1=1., dim=.2)
    s.vfx('HC-VFX-003', 0, 0, screen=True, z=70, t1='S1')
    s.prop('HC-PRP-018', **CAN, t0='S1', t1='S2', can=[[.15, 'luu'], [1.75, 'khuyen'], [3.35, 'tao']], thoc=.25)
    s.shot('WS', on=['LUU', 'TAO'], cam='HC-CAM-003', lines=[('KE', 'Mỗi sáng họ nhận nửa đấu. Mỗi đêm, ai còn cầm được, đem trả lại một nắm.', dict(wait=1.2))], do=[(.6, 'LUU', 'move', 'cua-130'), (.9, 'TAO', 'move', 'cua-250')], post=.3)
    s.shot('AT', at=(960, 540, 1.), dur=6.2, cam='HC-CAM-018', sfx=[(.95, S['thoc'], 9), (2.55, S['thoc'], 8), (4.1, S['thoc'], 5)])
    s.shot('MS', on=['TAO', 'LUU'], cam='HC-CAM-018', dx=-185, lines=[('TAO', 'Bà ơi, cho rồi lại lấy, lấy rồi lại cho, thế thì để làm gì?', dict(take=1, tone='khẽ'))], do=[(0, 'TAO', 'look', 'LUU'), ('L0+1.', 'TAO', 'gesture', 'HC-MOT-027'), ('L0e-1.', 'LUU', 'face', -1), ('L0e-.9', 'LUU', 'look', 'TAO')])
    s.shot('MCU', on='LUU', dy=40, lines=[('LUU', 'Để có cái mà đi lấy.', dict(tone='khẽ', wait=.9))], do=[(0, 'LUU', 'look', 'TAO'), ('L0', 'LUU', 'emo', 'HC-MOT-052')], cam='HC-CAM-018', post=1.2)
    s.amb(A['dem_vay'], 0)
    s.music(M['cq_ket'], 1, fade_in=.5, fade_out=1.5)
    s.quiet('S1+.4', 'S2-.3')
    return s.into('HC-VFX-028', 1.4)


def con_chuot():
    """Hình trả lời: đêm nào cũng vậy, Mặc ngủ gục bên que tính, còn 'chuột' thì rón rén vào thả một nắm."""
    s = Scene('S10', 'Con chuột', bg='HC-BG-012', look='cq_dem_vay', space='room')
    s.cast('MAC', MAC, x='ban', face=1, base='HC-MOT-012', name='Mặc')
    s.cast('TAO', TAO, x='ban+740', face=-1, base='HC-MOT-010', name='Bé Tảo', emo='HC-MOT-052')
    s.prop('HC-PRP-020', 'ban+140', z=14)
    s.prop('HC-PRP-018', 'ban+395', z=24, kieu='thung', thoc=.45, roi=[3.8], cao=38.)
    s.shot('AT', at=('ban+230', 742, 2.05), dur=11., cam='HC-CAM-018',
           do=[(0, 'MAC', 'set', dict(lean=14, bend=17, neck=30, head=16), dict(fade=.01)), (.3, 'TAO', 'move', 'ban+452', dict(gait='HC-MOT-023', dur=2.5)), (0, 'TAO', 'look', 'MAC'), (2.9, 'TAO', 'look', (1255, 830)),
               (2.7, 'TAO', 'set', dict(nw=1., nx=.30, ny=.60, hn='fist', bend=9), dict(dur=2.3, fade=.5)), (3.75, 'TAO', 'set', dict(nw=1., nx=.30, ny=.585, hn='open', bend=10), dict(dur=1.1, fade=.2)), (5., 'TAO', 'look', 'cam'), (5.1, 'TAO', 'gesture', 'HC-MOT-042'), (7.6, 'TAO', 'look', 'MAC')], sfx=[(3.9, S['thoc'], 10)])
    s.text('Hết đoạn thử · Thẻ tre thành Hàm Đan', 6.6, 'E', y=925, size=74, c='#fff3d6', plate=1.)
    s.text('Câu chuyện và nhân vật hư cấu trên nền thời Chiến Quốc', 7., 'E', y=1008, size=64, c='#fff3d6')
    s.amb(A['dem_vay'], 0)
    s.music(M['cq_ket'], 2, t0=4.9, fade_in=.3, fade_out=3.)
    return s


def film():
    return Film('CQ-01', 'Thẻ tre thành Hàm Đan (đoạn thử)', 'CQ', [cho_kho(), tieng_vang(), nhat_dao(), ba_nghin(), hai_cai_bat(), so_that(), kho_rong(), thu_that(), chuot_dem_thoc(), con_chuot()],
                voices={'KE': 'HC-VOX-001', **V}, names={'KE': 'Người kể', 'NAM': 'Người trong hàng', 'NU': 'Người trong hàng'},
                notice='Câu chuyện và nhân vật hư cấu trên nền thời Chiến Quốc.', luat=1)
