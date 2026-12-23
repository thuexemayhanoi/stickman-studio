"""Đoạn thử 3 • Thế chiến III GIẢ TƯỞNG • "Ga số 9", cô lại từ historical/films/WW3-01.film.txt.

Toàn bộ hư cấu: thời gian, địa danh, cuộc chiến, tổ chức. Không nói về sự kiện hay nơi chốn có thật.
"""
from ..core.stage import Scene
from ..pipeline.film import Film
from .blocking import tay
from .sound import A, M, S

AN, BACH, NHIM, KHOI, TUYEN = (f'HC-CHR-0{n}' for n in range(31, 36))
TRU = [f'HC-CHR-0{n}' for n in range(36, 45)]
V = dict(AN='HC-VOX-009', BACH='HC-VOX-010', NHIM='HC-VOX-011', KHOI='HC-VOX-012', TUYEN='HC-VOX-019', LOA='HC-VOX-014', NAM='HC-VOX-021', NU='HC-VOX-022')
QUA_DAY = dict(space='phone')


DAY_AN, DAY_KHOI = (1312, 741), (608, 676)      # chỗ dây ống nghe cắm vào đáy máy trên BG-020 (máy treo thấp vừa tầm An) và BG-022
NHAC = dict(tai=.6, day_toi=DAY_AN, tu=(1262, 649))      # nhấc ống từ chỗ treo


def may(s, x=1330, y=655, ong=False, giac=1, **k):
    """Máy thoại gắn vách, cùng lớp sâu với tấm ốp của phông. giac: chỗ nối dây bên trái máy."""
    return s.prop('HC-PRP-025', x, y, z=-200, depth=1., ong=ong, day=ong, giac=giac, **k)


def phong_an(id, title, shots, look='ww3_phong_day', **k):
    """Phòng dây của An: nhân vật nhìn sang phải."""
    s = Scene(id, title, bg='HC-BG-020', bg_opts=dict(may=False), look=look, space='room', **k)
    may(s)
    s.cast('AN', AN, x='may', face=1, base='HC-MOT-013', vox=V['AN'], name='An', hold={'n': ('HC-PRP-026', dict(tai=0, day_toi=DAY_AN))})
    shots(s)
    return s.amb(A['dien_u'], -3)


def phong_khoi(id, title, shots, look='ww3_ga_dem', can=1, **k):
    """Phòng dây ở đầu bên kia: nhân vật nhìn sang trái, ánh lạnh hơn."""
    s = Scene(id, title, bg='HC-BG-022', bg_opts=dict(may=False), look=look, space='room', **k)
    may(s, 590, 590, lat=True, c='#4c423a', giac=None, can=can) if can is not None else None
    s.cast('KHOI', KHOI, x='may', face=-1, base='HC-MOT-013', vox=V['KHOI'], name='Khôi', hold={'n': ('HC-PRP-026', dict(tai=0, day_toi=DAY_KHOI))})
    shots(s)
    return s.amb(A['dien_u'], -5)


def chuyen_cuoi():
    s = Scene('S1', 'Chuyến tàu cuối', bg='HC-BG-019', look='ww3_ga_dem', space='station')
    s.cast('BACH', BACH, x=1010, face=-1, base='HC-MOT-002', vox=V['BACH'], name='Ông Bách')
    s.cast('NHIM', NHIM, x=890, face=1, base='HC-MOT-010', vox=V['NHIM'], name='Nhím', hold={'n': 'HC-PRP-035'}, z=6)
    for a, b, n, k, ai in ((-60, 770, 6, 5, TRU[:6]), (1190, 1290, 1, 8, TRU[6:7]), (1700, 1990, 2, 9, TRU[7:])):       # chừa chỗ cho vai chính và cụm loa; chín người chín mẫu, không ai có bản sao
        s.crowd(ai, n, a, b, 866, 906, ['HC-MOT-010', 'HC-MOT-009', 'HC-MOT-002', 'HC-MOT-001'], seed=k, s0=.9, s1=1.02, dim=.22)
    s.prop('HC-PRP-034', 1500, 874, z=-60, scale=.94, noi=0., t1='S1')
    s.prop('HC-PRP-034', 1500, 874, z=-60, scale=.94, noi=1., t0='S1', t1='S2')
    s.prop('HC-PRP-034', 1500, 874, z=-60, scale=.94, noi=0., t0='S2')
    s.vfx('HC-VFX-013', 0, 0, screen=True, z=80, t0='S3', keys=[(0, 1.), (.5, .55), (.8, .9), (1.5, .35), (3., .6)])
    s.vfx('HC-VFX-016', 960, 180, z=60, t0='S3')
    s.shot('WS', on=['BACH', 'NHIM'], cam='HC-CAM-005', dur=11., lines=[('KE', 'Một thành phố không có thật. Một mùa đông chưa từng xảy ra. Điện và mạng mất cùng một đêm.', dict(wait=2.2))])
    s.text('TRUYỆN GIẢ TƯỞNG · mọi địa danh và sự kiện đều hư cấu', .5, 'S1-.3', y=836, size=54, c='#ffd9a0', plate=.5)
    s.text('GA SỐ 9', 1.0, 'S1-.3', y=758, size=130, spacing=14, plate=.5)
    s.shot('AT', at=(1500, 520, 1.9), dur=5.4, cam='HC-CAM-013', lines=[('LOA', 'Chuyến tàu tiếp theo sẽ đến sau hai phút. Cảm ơn quý khách đã kiên nhẫn.', dict(wait=.7, space='radio'))], sfx=[(0., S['loa_chuong'], -4)])
    s.shot('MS', on=['BACH', 'NHIM'], dy=-55, lines=[('NHIM', 'Hai phút là bao lâu hả ông?'), ('BACH', 'Hôm nay thì hơi lâu.', dict(wait=.6))],
           do=[(0, 'NHIM', 'look', 'BACH'), (0, 'BACH', 'look', 'NHIM'), ('L1', 'BACH', 'emo', 'HC-MOT-052')])
    s.shot('WS', on=['BACH', 'NHIM'], dur=4.6, cam='HC-CAM-009', do=[(.5, 'NHIM', 'gesture', 'HC-MOT-048'), (.7, 'BACH', 'gesture', 'HC-MOT-039'), (.6, 'NHIM', 'emo', 'HC-MOT-057')], sfx=[(.2, S['rung'], 4), (1.2, S['den_tat'], 1)])
    s.amb(A['ga_ngam'], 1).amb(A['dam_ham'], -5)
    s.music(M['ww3_nen'], 0, t1='S3', fade_in=2.)
    return s.into('HC-VFX-025', 1.6)


def may_cu():
    s = Scene('S2', 'Máy thoại cũ', bg='HC-BG-020', bg_opts=dict(may=False), look='ww3_phong_day', space='room')
    s.cast('AN', AN, x='may+50', face=1, base='HC-MOT-010', vox=V['AN'], name='An')
    s.cast('BACH', BACH, x='may-360', face=1, base='HC-MOT-002', vox=V['BACH'], name='Ông Bách')
    s.prop('HC-PRP-028', 'may-190', z=8)
    may(s, ong=True, t1='S1+1.1')       # ống nghe còn treo tới lúc An nhấc
    may(s, t0='S1+1.1')
    s.shot('FS', on=['AN', 'BACH'], cam='HC-CAM-001', lines=[('BACH', 'Cái máy ấy từ hồi ông mới vào nghề. Gọi cho nhau hỏi ăn cơm chưa.', dict(wait=.5))], do=[(0, 'AN', 'look', (1262, 640)), ('L0+2.6', 'AN', 'look', 'BACH'), ('L0+3.4', 'BACH', 'gesture', 'HC-MOT-039')])
    s.shot('MCU', on='AN', dur=5.4, do=[(0, 'AN', 'look', (1262, 640)), (.35, 'AN', 'set', dict(tay(AN, 1170, 1, ('n', 1262, 655)), hn='open', lean=11.), dict(dur=1.7, fade=.45)), (1., 'AN', 'set', dict(hn='hold'), dict(dur=1.4, fade=.1)), (1.45, 'AN', 'set', tay(AN, 1170, 1, ('n', 1226, 722)), dict(dur=.75, fade=.25)), (1.1, 'AN', 'base', 'HC-MOT-013'), (1.1, 'AN', 'hold', {'n': ('HC-PRP-026', NHAC)}), (1.5, 'AN', 'emo', 'HC-MOT-064')], sfx=[(1.05, S['nhac_ong'], 1), (1.6, S['chuong_may'], -3)])
    s.amb(A['dien_u'], -2).amb(A['nhieu'], -7, t0='S1+3.2')
    return s


CAN = tay(KHOI, 800, -1, ('f', 690, 583))      # tay xa đặt lên cần đèn
HA = tay(KHOI, 800, -1, ('f', 690, 649))       # cần đã hạ


def canh_noi_day():
    def a1(s):
        s.vfx('HC-VFX-017', 0, 0, screen=True, z=75, opts=dict(y=900.), amp=60., level=.7)
        s.shot('CU', on='AN', dur=3.6, lines=[('KHOI', 'A lô? Ai đấy?', dict(QUA_DAY, take=4, wait=1.))], do=[(0, 'AN', 'emo', 'HC-MOT-064'), ('L0+.2', 'AN', 'emo', 'HC-MOT-059'), ('L0+.2', 'AN', 'set', dict(mouth=0., smile=.35), dict(fade=.2))], cam='HC-CAM-001')

    def k1(s):
        s.shot('MS', on='KHOI', lines=[('KHOI', 'Nói đi, tôi tưởng máy này để trang trí.', dict(take=1, wait=.2)), ('AN', 'Tôi ở Ga 9. Anh ở ga nào?', dict(QUA_DAY, wait=.3))], cam='HC-CAM-006', do=[('L1', 'KHOI', 'emo', 'HC-MOT-064')])
        s.shot('MCU', on='KHOI', lines=[('KHOI', 'Ga tôi... biển rơi mất rồi. Chỗ tôi có một trăm ba người với một con vẹt.')], do=[('L0+.7', 'KHOI', 'look', (700, 400)), ('L0+2.2', 'KHOI', 'emo', 'HC-MOT-052')])

    def a2(s):
        s.shot('MCU', on='AN', lines=[('AN', 'Chỗ tôi trăm hai mươi. Không có vẹt.', dict(wait=.3)), ('KHOI', 'Thế thì bên cô hơn rồi.', dict(QUA_DAY, take=2,  wait=.4))], do=[('L1e-.3', 'AN', 'emo', 'HC-MOT-052')], post=.9)

    def k2(s):
        gat = 'S1+3.4'                                                          # nói tới đâu đèn trong phòng đổi tới đó: người bên kia bớt thì bên này sáng, và ngược lại
        may(s, 590, 590, lat=True, c='#4c423a', giac=None, can=1, t1=gat)
        may(s, 590, 590, lat=True, c='#4c423a', giac=None, can='ha', t0=gat)
        s.vfx('HC-VFX-013', 0, 0, screen=True, z=80, keys=[(0, .66), (30., .66)], t1='S1')
        s.vfx('HC-VFX-013', 0, 0, screen=True, z=80, keys=[(0, .66), (1.15, .66), (1.45, 1.), (4.2, 1.), (4.55, .62), (30., .62)], t0='S1')
        s.shot('MCU', on='KHOI', lines=[('KHOI', 'Cô ơi, đèn hai bên mắc chung một đường dây.', dict(take=3, wait=.4))], cam='HC-CAM-015', do=[('L0+.2', 'KHOI', 'look', (690, 580)), ('L0+1.6', 'KHOI', 'look', (590, 600))], post=.2)
        s.shot('MS', on='KHOI', cam='HC-CAM-001', lines=[('KHOI', 'Bên cô tắt bớt đèn thì bên tôi sáng.', dict(take=1, wait=.4)), ('KHOI', 'Còn tôi tắt bớt thì bên cô sáng.', dict(take=3, wait=.4))], sfx=[(1.2, S['den_tat'], -6), (4.25, S['cau_dao'], -3)], post=.8,
               do=[(0, 'KHOI', 'look', (690, 560)), (-1, 'KHOI', 'set', dict(CAN, hf='hold'), dict(dur=9., fade=.1)), (1.25, 'KHOI', 'look', (760, 100)), (2.9, 'KHOI', 'look', (690, 600)), (3.6, 'KHOI', 'set', dict(HA, hf='hold'), dict(dur=3., fade=.9))])

    def a3(s):
        s.vfx('HC-VFX-013', 0, 0, screen=True, z=80, keys=[(0, .62), (1.8, 1.), (4., .75), (6., 1.)])
        s.shot('MS', on='AN', lines=[('AN', 'Vậy chia ca. Chỗ tôi có trẻ con, tối sợ từ tám giờ đến mười giờ.', dict(wait=.3)), ('KHOI', 'Được, tám đến mười là của cô.', dict(QUA_DAY, wait=.4))], do=[('L0', 'AN', 'emo', 'HC-MOT-062'), ('L0+.3', 'AN', 'set', dict(fw=0., f1=24., f2=66., hf='open'), dict(dur=1.7, fade=.4))], cam='HC-CAM-001')

    def k3(s):
        s.vfx('HC-VFX-016', 960, 180, z=-40, t0='S2')
        s.shot('CU', on='KHOI', lines=[('KHOI', 'Mẹ tôi dặn, canh mặn thì thả củ khoai vào. Giờ tôi có canh mặn với khoai mặn.', dict(take=1, wait=.2))], do=[('L0+2.5', 'KHOI', 'emo', 'HC-MOT-052'), ('L0+1.', 'KHOI', 'set', dict(fw=0., f1=34., f2=48., hf='open'), dict(dur=1.5, fade=.4))], post=.3)
        s.shot('MS', on='KHOI', lines=[('AN', 'Mẹ tôi thì bảo, mặn quá thì gọi là kho.', dict(QUA_DAY, wait=.2)), ('KHOI', 'Cô vừa cứu bữa tối của một trăm ba người.', dict(tone='cười', wait=.3))], do=[(0, 'KHOI', 'emo', 'HC-MOT-064'), ('L0e-.3', 'KHOI', 'emo', 'HC-MOT-052')], cam='HC-CAM-001')
        s.shot('MS', on='KHOI', dur=2.6, do=[(.35, 'KHOI', 'look', (900, -500)), (.45, 'KHOI', 'set', dict(head=-15.), dict(dur=9.)), (.3, 'KHOI', 'emo', 'HC-MOT-056')], cam='HC-CAM-009', sfx=[(.1, S['rung'], 2)])

    def a4(s):
        s.vfx('HC-VFX-016', 960, 180, z=-40)
        s.shot('CU', on='AN', lines=[('AN', 'Anh có nghe thấy rung không?', dict(take=1, tone='khẽ', wait=.9)), ('KHOI', 'Có. Vừa xong. Ở đâu nghe cũng như trên đầu mình.', dict(QUA_DAY, wait=.6))],
               do=[(.1, 'AN', 'look', (1200, -500)), (.1, 'AN', 'set', dict(head=-15.), dict(dur=2.6)), (.1, 'AN', 'emo', 'HC-MOT-056'), ('L1-.2', 'AN', 'look', (1330, 560)), ('L1+1.', 'AN', 'emo', 'HC-MOT-054')], sfx=[(0., S['rung'], -1)], post=1.4, cam='HC-CAM-001')
    out = [phong_an('S3', 'Có người nhấc máy', a1), phong_khoi('S4', 'Đầu bên kia', k1), phong_an('S5', 'Không có vẹt', a2), phong_khoi('S6', 'Chung một dây', k2, can=None),
           phong_an('S7', 'Chia ca', a3), phong_khoi('S8', 'Canh mặn', k3), phong_an('S9', 'Rung', a4)]
    out[-1].into('HC-VFX-024', 1.5)
    return out


def ga_cuoi():
    s = Scene('S10', 'Ga không có trên bản đồ', bg='HC-BG-019', look='ww3_ga_dem', look_opts=dict(ambient=(.92, .78, .58), actor=(1., .90, .77), rim='#ffc37a', keys=()), space='station')
    s.cast('BACH', BACH, x=1130, face=-1, base='HC-MOT-002', vox=V['BACH'], name='Ông Bách')
    s.cast('AN', AN, x=800, face=1, base='HC-MOT-010', vox=V['AN'], name='An')
    s.cast('NHIM', NHIM, x=640, face=1, base='HC-MOT-010', vox=V['NHIM'], name='Nhím', hold={'n': 'HC-PRP-035'}, z=6)
    s.prop('HC-PRP-027', 965, 640, z=-20)
    s.crowd(TRU, 9, -60, 1980, 862, 884, ['HC-MOT-009', 'HC-MOT-010', 'HC-MOT-001'], seed=9, s0=.88, s1=.96, dim=.4, gap=(500, 1260))
    s.shot('MS', on=['AN', 'NHIM'], lines=[('NHIM', 'Chú Khôi ở đây. Ga Con Vẹt.')], do=[('L0', 'NHIM', 'gesture', 'HC-MOT-030'), (0, 'AN', 'look', (965, 560))])
    s.shot('MCU', on='BACH', lines=[('BACH', 'Ngày xưa tàu chạy suốt sang Tân Khê.', dict(wait=.5))], dx=170, do=[(0, 'BACH', 'look', (965, 560)), (0, 'BACH', 'emo', 'HC-MOT-062')], cam='HC-CAM-001')
    s.shot('CU', on='AN', dx=120, lines=[('AN', 'Tân Khê là... bên kia.', dict(take=2, tone='khẽ', wait=.5))], do=[(0, 'AN', 'emo', 'HC-MOT-059'), (0, 'AN', 'look', 'BACH'), ('L0e', 'AN', 'emo', 'HC-MOT-054'), ('L0e', 'AN', 'set', dict(mouth=0.), dict(fade=.15))])
    s.shot('MCU', on='BACH', dx=170, lines=[('BACH', 'Hồi ấy thì gọi là ga cuối.', dict(wait=.5))], do=[(0, 'BACH', 'look', 'AN')], post=.8)
    s.shot('MS', on=['AN', 'BACH'], lines=[('AN', 'Vậy là cháu nói chuyện với bên kia hai tuần nay.')], post=.4,
           do=[(0, 'AN', 'emo', 'HC-MOT-056'), (0, 'AN', 'look', 'BACH'), ('L0+.6', 'AN', 'gesture', 'HC-MOT-030'), ('L0+1.6', 'BACH', 'look', 'AN'), ('L0e', 'AN', 'look', (965, 760))])
    s.shot('MCU', on='BACH', dx=170, lines=[('BACH', 'Cháu nói chuyện với một thằng nấu canh mặn. Còn lại là ông vừa nói thêm.', dict(wait=.35))], cam='HC-CAM-001',
           do=[(0, 'BACH', 'emo', 'HC-MOT-062'), ('L0+.2', 'BACH', 'gesture', 'HC-MOT-039'), ('L0+2.6', 'BACH', 'look', (965, 560))], post=.2)
    s.shot('CU', on='AN', dur=2.2, do=[(0, 'AN', 'look', (965, 560)), (0, 'AN', 'emo', 'HC-MOT-054'), (1.2, 'AN', 'look', (1500, 520)), (1.3, 'AN', 'emo', 'HC-MOT-056')], cam='HC-CAM-001')
    s.amb(A['ga_ngam'], 0)
    s.music(M['ww3_nen'], -5, t0='S1')
    return s


OM_SO = dict(nw=0., n1=-6., n2=62., hn='hold')      # tay gần kẹp cuốn sổ vào sườn, bàn tay đỡ mép trước
GA_AM = dict(actor=(1., .90, .77), rim='#ffc37a', keys=())


def cat_day():
    s = Scene('S11', 'Tám giờ không đèn', bg='HC-BG-019', look='ww3_ga_dem', look_opts=dict(ambient=(.80, .67, .50), **GA_AM), space='station')
    s.cast('TUYEN', TUYEN, x=1170, face=-1, base='HC-MOT-016', vox=V['TUYEN'], name='Cô Tuyến', emo='HC-MOT-058')
    s.cast('AN', AN, x=800, face=1, base='HC-MOT-010', vox=V['AN'], name='An')
    s.cast('NHIM', NHIM, x=640, face=1, base='HC-MOT-010', vox=V['NHIM'], name='Nhím', hold={'n': 'HC-PRP-035'}, z=6)
    s.cast('BACH', BACH, x=1490, face=-1, base='HC-MOT-002', name='Ông Bách', z=-8, emo='HC-MOT-054')
    s.prop('HC-PRP-027', 965, 640, z=-20)
    s.cast('NAM', TRU[3], x=440, face=1, base='HC-MOT-010', vox=V['NAM'], name='Người trong ga', emo='HC-MOT-058')
    s.cast('NU', TRU[2], x=1620, face=-1, base='HC-MOT-015', vox=V['NU'], name='Người trong ga', emo='HC-MOT-058')
    for a, b, n, k in ((-60, 340, 4, 14), (1740, 2010, 3, 21)):
        s.crowd([TRU[q] for q in ((0, 1, 4, 5) if a < 0 else (6, 7, 8))], n, a, b, 864, 906, ['HC-MOT-016', 'HC-MOT-010', 'HC-MOT-001'], seed=k, s0=.9, s1=1.02, dim=.22, look='AN', emo='HC-MOT-058')
    s.shot('MS', on=['TUYEN', 'AN'], lines=[('TUYEN', 'Hai tuần cô nói cho họ nghe mình có bao nhiêu người, mấy giờ tối đèn?')], do=[('L0', 'TUYEN', 'gesture', 'HC-MOT-030'), (0, 'AN', 'look', 'TUYEN'), (0, 'AN', 'emo', 'HC-MOT-056'), ('L0+2.6', 'AN', 'look', (1000, 800))])
    s.shot('CU', on='AN', over='TUYEN', lines=[('AN', 'Họ cũng nói cho cháu nghe đúng chừng ấy.', dict(wait=.3))], do=[(0, 'AN', 'look', 'TUYEN')])
    s.shot('MCU', on='TUYEN', dx=230, lines=[('TUYEN', 'Thằng Lâm nhà tôi ở trên kia. Cô bảo tôi nghĩ sao?', dict(wait=.4))], do=[(0, 'TUYEN', 'emo', 'HC-MOT-055'), (-.3, 'TUYEN', 'set', dict(f1=2., f2=16.), dict(fade=.2)), ('L0+.2', 'TUYEN', 'look', (1240, 200)), ('L0+2.2', 'TUYEN', 'look', 'AN')], post=.7)
    s.shot('CU', on='AN', lines=[('AN', 'Cháu không biết. Cháu chỉ biết tám giờ tối nào họ cũng trả đèn.', dict(tone='khẽ', wait=.5))], do=[(0, 'AN', 'emo', 'HC-MOT-054')])
    s.shot('WS', on=['AN', 'TUYEN'], dur=3.6, lines=[('NAM', 'Cắt dây đi!', dict(take=1, tone='gọi to', wait=.2)), ('NU', 'Cắt đi! Cắt dây đi!', dict(tone='gọi to'))], cam='HC-CAM-007',
           do=[('L0', 'NAM', 'set', dict(f1=118., f2=34., hf='fist'), dict(dur=1.2, fade=.2)), ('L1', 'NU', 'look', 'AN'), ('L0+.2', 'AN', 'look', 'NAM'), ('L1+.2', 'AN', 'look', 'NU'), ('L0+.3', 'TUYEN', 'look', 'NU'), (0, 'NHIM', 'emo', 'HC-MOT-057')])
    s.amb(A['ga_ngam'], -1).amb(A['dam_ham'], -2)
    # rút dây: thấy tận mắt chỗ nối rời ra, và đèn tắt theo
    r = Scene('S11B', 'Rút dây', bg='HC-BG-020', bg_opts=dict(may=False), look='ww3_phong_day', space='room')
    r.cast('TUYEN', TUYEN, x=1080, face=1, base='HC-MOT-010', vox=V['TUYEN'], name='Cô Tuyến', emo='HC-MOT-054')
    may(r, ong=True, giac=1, t1=1.5)
    may(r, ong=True, giac='rut', t0=1.5)
    r.vfx('HC-VFX-013', 0, 0, screen=True, z=80, keys=[(0, 1.), (1.55, 1.), (1.62, .5), (1.72, .85), (1.9, .46), (6., .46)])
    cho, rut = (1180, 741), (1146, 761)
    r.shot('AT', at=(1190, 712, 3.3), dur=3.5, cam='HC-CAM-001', sfx=[(1.5, S['cau_dao'], 0), (1.62, S['den_tat'], 3)],
           do=[(0, 'TUYEN', 'look', (1200, 720)), (0, 'TUYEN', 'set', dict(tay(TUYEN, 1080, 1, ('f', *cho)), hf='hold', lean=15., bend=9., **OM_SO), dict(dur=2.3, fade=.5)), (1.5, 'TUYEN', 'set', dict(tay(TUYEN, 1080, 1, ('f', *rut)), hf='hold', lean=10., bend=7., **OM_SO), dict(dur=1.15, fade=.14)), (2.6, 'TUYEN', 'set', dict(OM_SO), dict(fade=.4)),
               (2.3, 'TUYEN', 'look', (1000, 900))])
    r.amb(A['dien_u'], -3, t1=1.6, fade=.1)
    r.quiet(1.9, 'E')
    # ga tối
    d = Scene('S11C', 'Ga tối', bg='HC-BG-019', look='ww3_ga_dem', look_opts=dict(ambient=(.80, .67, .50), **GA_AM), space='station')
    d.cast('AN', AN, x=860, face=1, base='HC-MOT-010', vox=V['AN'], name='An', emo='HC-MOT-054')
    d.cast('NHIM', NHIM, x=700, face=1, base='HC-MOT-010', vox=V['NHIM'], name='Nhím', z=6)
    d.cast('BACH', BACH, x=1080, face=-1, base='HC-MOT-002', name='Ông Bách', z=-8, emo='HC-MOT-054')
    d.prop('HC-PRP-027', 965, 640, z=-20)
    for a, b, n, k in ((-60, 520, 4, 14), (1230, 1980, 5, 21)):
        d.crowd(TRU[:4] if a < 0 else TRU[4:], n, a, b, 864, 906, ['HC-MOT-009', 'HC-MOT-010', 'HC-MOT-001'], seed=k, s0=.9, s1=1.02, dim=.22, emo='HC-MOT-054')
    d.vfx('HC-VFX-013', 0, 0, screen=True, z=80, keys=[(0, .34), (.8, .50), (2.2, .68), (30., .70)])       # mắt quen dần với bóng tối
    d.shot('WS', on=['AN', 'NHIM'], dur=3.4, cam='HC-CAM-018', do=[(.5, 'NHIM', 'move', 770), (1.2, 'AN', 'face', -1), (1.3, 'AN', 'look', 'NHIM')])
    d.shot('MCU', on=['NHIM', 'AN'], dy=-165, lines=[('NHIM', 'Cô ơi, chú Khôi giận mình à?', dict(take=3, tone='khẽ', wait=.3)), ('AN', 'Không. Mình giận chú ấy.', dict(tone='khẽ', wait=.5)), ('NHIM', 'Vì sao?', dict(tone='khẽ', wait=.3)), ('AN', 'Vì chú ấy ở xa quá.', dict(tone='buồn', wait=.8))],
           do=[(0, 'NHIM', 'look', 'AN'), ('L1-.2', 'AN', 'set', dict(tay(AN, 860, -1, ('f', 784, 792)), hf='flat'), dict(fade=.5)), ('L1e', 'AN', 'look', (640, 900)), ('L2', 'AN', 'look', 'NHIM'), ('L3-.2', 'AN', 'emo', 'HC-MOT-055'), ('L3+.3', 'AN', 'look', (520, 820))], cam='HC-CAM-001', post=1.2)
    d.amb(A['ga_ngam'], -9)
    d.quiet(0., 1.4)
    return [s, r, d]


def van_giu_den():
    a_ = Scene('S12', 'Họ vẫn trả đèn', bg='HC-BG-020', bg_opts=dict(may=False), look='ww3_phong_day', space='room')
    a_.cast('AN', AN, x=1090, face=1, base='HC-MOT-010', vox=V['AN'], name='An')
    may(a_, ong=True, giac='cam', t0=1.4, t1=4.7)
    may(a_, ong=True, giac=1, t0=4.7, t1='S1+.9')
    may(a_, ong=False, giac=1, t0='S1+.9')
    a_.prop('HC-PRP-025', 1330, 655, z=-200, ong=True, giac='cho', t1=1.4)
    a_.vfx('HC-VFX-013', 0, 0, screen=True, z=80, keys=[(0, .60), (2.45, .60), (2.55, .70), (30., .70)], t1='S2')
    a_.vfx('HC-VFX-013', 0, 0, screen=True, z=80, t0='S2', keys=[(0, .70), (.35, .70), (.5, 1.), (.65, .85), (.85, 1.), (30., 1.)])
    cho, noi = (1146, 761), (1180, 741)
    a_.shot('AT', at=(1190, 712, 3.), dur=4.3, cam='HC-CAM-001', sfx=[(2.5, S['cau_dao'], 0)],
            do=[(0, 'AN', 'emo', 'HC-MOT-063'), (0, 'AN', 'look', (1180, 720)), (-1, 'AN', 'set', dict(tay(AN, 1090, 1, ('n', *cho)), hn='hold', lean=9., f1=-10., f2=14., fw=0.), dict(dur=4., fade=.1)),
                (2.3, 'AN', 'set', dict(tay(AN, 1090, 1, ('n', *noi)), hn='hold', lean=16., f1=-10., f2=14., fw=0.), dict(dur=1., fade=.26)), (3.3, 'AN', 'look', (1262, 640)), (3.35, 'AN', 'move', 1170)])
    a_.text('Hai đêm sau', .3, 2.9, y=930, size=88, c='#f4ead6', plate=.5)
    a_.shot('MCU', on='AN', dx=150, dur=3.4, sfx=[(.85, S['nhac_ong'], 1)], cam='HC-CAM-001',
            do=[(.15, 'AN', 'set', dict(tay(AN, 1170, 1, ('n', 1262, 655)), hn='open', lean=11.), dict(dur=1.7, fade=.45)), (.8, 'AN', 'set', dict(hn='hold'), dict(dur=1.4, fade=.1)), (1.25, 'AN', 'set', tay(AN, 1170, 1, ('n', 1226, 722)), dict(dur=.75, fade=.25)), (.9, 'AN', 'base', 'HC-MOT-013'), (.9, 'AN', 'hold', {'n': ('HC-PRP-026', NHAC)}), (1.5, 'AN', 'emo', 'HC-MOT-064')])
    a_.shot('CU', on='AN', dur=4.4, sfx=[(.35, S['cau_dao'], 2)], lines=[('KHOI', 'Ba nghìn bốn trăm hai. Ba nghìn bốn trăm ba.', dict(QUA_DAY, take=3, wait=.7, tone='khẽ'))], do=[(.5, 'AN', 'look', (1100, 200)), (.55, 'AN', 'emo', 'HC-MOT-056'), ('L0+1.', 'AN', 'look', (1330, 640))])
    a_.shot('MCU', on='AN', lines=[('KHOI', 'A lô? Cô An đấy à?', dict(QUA_DAY, take=1, wait=.2)), ('AN', 'Anh đang làm gì đấy?', dict(tone='khẽ', wait=.6))], do=[(0, 'AN', 'emo', 'HC-MOT-055')], cam='HC-CAM-001')
    a_.amb(A['dien_u'], -6)
    a_.quiet(0., 2.2)

    def k(s):
        s.shot('MCU', on='KHOI', cam='HC-CAM-001', lines=[('KHOI', 'Giữ ca tám giờ. Cô đi đâu thì đi, đèn trẻ con thì tôi vẫn phải giữ chứ.', dict(wait=.5))],
               do=[(0, 'KHOI', 'emo', 'HC-MOT-060'), (-1, 'KHOI', 'set', dict(CAN, hf='hold'), dict(fade=.1)), (.2, 'KHOI', 'look', (690, 580)), ('L0+1.6', 'KHOI', 'look', (560, 610)), ('L0+3', 'KHOI', 'emo', 'HC-MOT-062')], post=.3)
        s.shot('CU', on='KHOI', cam='HC-CAM-001', lines=[('AN', 'Anh giữ hai đêm liền rồi mà.', dict(QUA_DAY, take=3, wait=.6)), ('KHOI', 'Ừ. Tay của tôi mỏi rồi.', dict(take=2, wait=.9))], do=[(0, 'KHOI', 'emo', 'HC-MOT-060'), ('L1-.3', 'KHOI', 'look', (690, 580)), ('L1+.6', 'KHOI', 'emo', 'HC-MOT-052')], post=1.)
        may(s, 590, 590, lat=True, c='#4c423a', giac=None, can=1, t1='S2+.3')
        may(s, 590, 590, lat=True, c='#4c423a', giac=None, can='ha', t0='S2+.3')
        s.vfx('HC-VFX-013', 0, 0, screen=True, z=80, t0='S2', keys=[(0, 1.), (1.15, 1.), (1.45, .62), (30., .62)])
        s.shot('AT', at=(740, 610, 2.5), dur=3., cam='HC-CAM-001', sfx=[(1.15, S['cau_dao'], 2)],        # nguyên nhân trước: tay hạ cần, phòng này tối đi
               do=[(0, 'KHOI', 'look', (690, 600)), (-1, 'KHOI', 'set', dict(CAN, hf='hold'), dict(dur=6., fade=.1)), (.5, 'KHOI', 'set', dict(HA, hf='hold'), dict(dur=3., fade=.9))])
    k_ = phong_khoi('S13', 'Giữ ca', k, can=None)
    k_.into('HC-VFX-028', 1.5)
    s = Scene('S14', 'Đèn về', bg='HC-BG-019', look='ww3_ga_dem', look_opts=dict(ambient=(1., .88, .66), **GA_AM), space='station')
    s.cast('BACH', BACH, x=1130, face=-1, base='HC-MOT-002', vox=V['BACH'], name='Ông Bách', emo='HC-MOT-052')
    s.cast('AN', AN, x=800, face=1, base='HC-MOT-010', vox=V['AN'], name='An', emo='HC-MOT-052')
    s.cast('NHIM', NHIM, x=960, face=1, base='HC-MOT-010', vox=V['NHIM'], name='Nhím', hold={'n': 'HC-PRP-035'}, z=6, emo='HC-MOT-052')
    s.prop('HC-PRP-027', 965, 640, z=-20)
    s.crowd(TRU, 12, -60, 1980, 864, 906, ['HC-MOT-010', 'HC-MOT-009', 'HC-MOT-001'], seed=5, s0=.9, s1=1.02, dim=.18, gap=(680, 1260), look=[960, 300], emo='HC-MOT-052')
    s.vfx('HC-VFX-013', 0, 0, screen=True, z=80, keys=[(0, .42), (1.5, .42), (1.62, .9), (1.8, .6), (2., 1.), (30., 1.)])
    s.shot('MLS', on=['AN', 'NHIM', 'BACH'], dy=-60, cam='HC-CAM-002', sfx=[(1.5, S['cau_dao'], 0)], lines=[('NHIM', 'Tám giờ rồi ông ơi. Đèn về.', dict(take=3, wait=2.2))], post=1.2,
           do=[(1.7, 'AN', 'look', (960, 200)), (1.6, 'BACH', 'look', (960, 200)), (1.6, 'NHIM', 'look', (960, 200)), ('L0', 'NHIM', 'look', 'BACH'), ('L0+.2', 'NHIM', 'gesture', 'HC-MOT-039'), ('L0+.6', 'BACH', 'look', 'NHIM')])
    s.amb(A['ga_ngam'], 0)

    def cuoi(z):
        may(z, 590, 590, lat=True, c='#4c423a', giac=None, can=0)
        z.vfx('HC-VFX-013', 0, 0, screen=True, z=80, keys=[(0, .66), (30., .66)])
        z.shot('MS', on='KHOI', cam='HC-CAM-002', lines=[('KE', 'Đầu bên kia chiến tuyến, có người vừa bớt đi một dãy đèn.', dict(wait=.7))], post=5.2,
               do=[(0, 'KHOI', 'emo', 'HC-MOT-062'), (-1, 'KHOI', 'set', dict(HA, hf='hold'), dict(dur=4.6, fade=.1)), ('L0', 'KHOI', 'look', (690, 620)), (3.6, 'KHOI', 'set', dict(fw=0., f1=26., f2=74., hf='open'), dict(dur=2.2, fade=.6)),
                   ('L0e', 'KHOI', 'look', (590, 600)), ('L0e+.3', 'KHOI', 'emo', 'HC-MOT-052')])
        z.text('Hết đoạn thử · Ga số 9 · truyện giả tưởng', 'E-3.9', 'E', y=940, size=66, c='#f4ead6', plate=.45)
    e = phong_khoi('S15', 'Bớt một dãy đèn', cuoi, can=None)
    return [a_, k_, s, e]


def film():
    return Film('WW3-01', 'Ga số 9 (đoạn thử, giả tưởng)', 'WW3', [chuyen_cuoi(), may_cu(), *canh_noi_day(), ga_cuoi(), *cat_day(), *van_giu_den()],
                voices={'KE': 'HC-VOX-001', **V}, names={'KE': 'Người kể', 'LOA': 'Loa ga', 'KHOI': 'Khôi', 'AN': 'An', 'NAM': 'Người trong ga', 'NU': 'Người trong ga'},
                score=[dict(id=M['ww3_day'], t0='S4', t1='S8e-2.5', gain=-3, fade_in=2., fade_out=1.5),
                       dict(id=M['ww3_ket'], t0='S13', t1='S15e', gain=1, fade_in=1.5, fade_out=3.2)],
                notice='Truyện giả tưởng, mọi địa danh và sự kiện đều hư cấu.', luat=1)
