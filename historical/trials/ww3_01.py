"""Đoạn thử 3 • Thế chiến III GIẢ TƯỞNG • "Ga số 9", cô lại từ historical/films/WW3-01.film.txt.

Toàn bộ hư cấu: thời gian, địa danh, cuộc chiến, tổ chức. Không nói về sự kiện hay nơi chốn có thật.
"""
from ..core.stage import Scene
from ..pipeline.film import Film
from .sound import A, M, S

AN, BACH, NHIM, KHOI, TUYEN = (f'HC-CHR-0{n}' for n in range(31, 36))
TRU = [f'HC-CHR-0{n}' for n in range(36, 42)]
V = dict(AN='HC-VOX-009', BACH='HC-VOX-010', NHIM='HC-VOX-011', KHOI='HC-VOX-012', TUYEN='HC-VOX-019', LOA='HC-VOX-014', NAM='HC-VOX-021', NU='HC-VOX-022')
QUA_DAY = dict(space='phone')


DAY_AN, DAY_KHOI = (1312, 676), (608, 676)      # chỗ dây ống nghe cắm vào đáy máy trên BG-020 và BG-022


def may(s, x=1330, ong=False, **k):
    """Máy thoại gắn vách, cùng lớp sâu với tấm ốp của phông."""
    return s.prop('HC-PRP-025', x, 590, z=-200, depth=.92, ong=ong, day=ong, **k)


def phong_an(id, title, shots, look='ww3_phong_day', **k):
    """Phòng dây của An: nhân vật nhìn sang phải."""
    s = Scene(id, title, bg='HC-BG-020', bg_opts=dict(may=False), look=look, space='room', **k)
    may(s)
    s.cast('AN', AN, x='may', face=1, base='HC-MOT-013', vox=V['AN'], name='An', hold={'n': ('HC-PRP-026', dict(tai=0, day_toi=DAY_AN))})
    shots(s)
    return s.amb(A['dien_u'], -3)


def phong_khoi(id, title, shots, look='ww3_ga_dem', **k):
    """Phòng dây ở đầu bên kia: nhân vật nhìn sang trái, ánh lạnh hơn."""
    s = Scene(id, title, bg='HC-BG-022', bg_opts=dict(may=False), look=look, space='room', **k)
    may(s, 590, lat=True, c='#4c423a')
    s.cast('KHOI', KHOI, x='may', face=-1, base='HC-MOT-013', vox=V['KHOI'], name='Khôi', hold={'n': ('HC-PRP-026', dict(tai=0, day_toi=DAY_KHOI))})
    shots(s)
    return s.amb(A['dien_u'], -5)


def chuyen_cuoi():
    s = Scene('S1', 'Chuyến tàu cuối', bg='HC-BG-019', look='ww3_ga_dem', space='station')
    s.cast('BACH', BACH, x=1010, face=-1, base='HC-MOT-002', vox=V['BACH'], name='Ông Bách')
    s.cast('NHIM', NHIM, x=890, face=1, base='HC-MOT-010', vox=V['NHIM'], name='Nhím', hold={'n': 'HC-PRP-035'}, z=6)
    s.crowd(TRU, 16, -60, 1980, 866, 906, ['HC-MOT-016', 'HC-MOT-009', 'HC-MOT-010', 'HC-MOT-001'], seed=5, s0=.9, s1=1.02, dim=.22, gap=(800, 1120))
    s.vfx('HC-VFX-013', 0, 0, screen=True, z=80, t0='S3', keys=[(0, 1.), (.5, .55), (.8, .9), (1.5, .35), (3., .6)])
    s.vfx('HC-VFX-016', 960, 180, z=60, t0='S3')
    s.shot('WS', on=['BACH', 'NHIM'], cam='HC-CAM-005', dur=11., lines=[('KE', 'Một thành phố không có thật. Một mùa đông chưa từng xảy ra. Điện và mạng mất cùng một đêm.', dict(wait=2.2))])
    s.text('TRUYỆN GIẢ TƯỞNG · mọi địa danh và sự kiện đều hư cấu', .5, 'S1-.3', y=836, size=54, c='#ffd9a0', plate=.5)
    s.text('GA SỐ 9', 1.0, 'S1-.3', y=758, size=130, spacing=14, plate=.5)
    s.shot('AT', at=(1500, 560, 1.9), dur=5.4, cam='HC-CAM-013', lines=[('LOA', 'Chuyến tàu tiếp theo sẽ đến sau hai phút. Cảm ơn quý khách đã kiên nhẫn.', dict(wait=.7, space='radio'))], sfx=[(0., S['loa_chuong'], -4)])
    s.shot('MS', on=['BACH', 'NHIM'], dy=-55, lines=[('NHIM', 'Hai phút là bao lâu hả ông?'), ('BACH', 'Hôm nay thì hơi lâu.', dict(wait=.6))],
           do=[(0, 'NHIM', 'look', 'BACH'), (0, 'BACH', 'look', 'NHIM'), ('L1', 'BACH', 'emo', 'HC-MOT-052')])
    s.shot('WS', on=['BACH', 'NHIM'], dur=4.6, cam='HC-CAM-009', do=[(.5, 'NHIM', 'gesture', 'HC-MOT-048'), (.7, 'BACH', 'gesture', 'HC-MOT-039'), (.6, 'NHIM', 'emo', 'HC-MOT-057')], sfx=[(.2, S['rung'], 4), (1.2, S['den_tat'], 1)])
    s.amb(A['ga_ngam'], 1).amb(A['dam_ham'], -5)
    s.music(M['ww3_nen'], 0, t1='S3', fade_in=2.)
    return s.into('HC-VFX-025', 1.6)


def may_cu():
    s = Scene('S2', 'Máy thoại cũ', bg='HC-BG-020', bg_opts=dict(may=False), look='ww3_phong_day', space='room')
    s.cast('AN', AN, x='may+80', face=1, base='HC-MOT-016', vox=V['AN'], name='An')
    s.cast('BACH', BACH, x='may-360', face=1, base='HC-MOT-002', vox=V['BACH'], name='Ông Bách')
    s.prop('HC-PRP-028', 'may-190', z=8)
    may(s, ong=True, t1='S1+1.1')       # ống nghe còn treo tới lúc An nhấc
    may(s, t0='S1+1.1')
    s.shot('FS', on=['AN', 'BACH'], cam='HC-CAM-001', lines=[('BACH', 'Cái máy ấy từ hồi ông mới vào nghề. Gọi cho nhau hỏi ăn cơm chưa.', dict(wait=.5))], do=[(0, 'AN', 'look', (1250, 620))])
    s.shot('MCU', on='AN', dur=5.4, do=[(.4, 'AN', 'gesture', 'HC-MOT-047'), (1.1, 'AN', 'base', 'HC-MOT-013'), (1.1, 'AN', 'hold', {'n': ('HC-PRP-026', dict(tai=.6, day_toi=DAY_AN))}), (1.2, 'AN', 'emo', 'HC-MOT-064')], sfx=[(1.05, S['nhac_ong'], 1), (1.6, S['chuong_may'], -3)])
    s.amb(A['dien_u'], -2).amb(A['nhieu'], -7, t0='S1+3.2')
    return s


def canh_noi_day():
    def a1(s):
        s.vfx('HC-VFX-017', 0, 0, screen=True, z=75, opts=dict(y=900.), amp=60., level=.7)
        s.shot('CU', on='AN', dur=3.6, lines=[('KHOI', 'A lô? Ai đấy?', dict(QUA_DAY, take=4, wait=1.))], do=[(0, 'AN', 'emo', 'HC-MOT-064'), ('L0+.2', 'AN', 'emo', 'HC-MOT-059')], cam='HC-CAM-001')

    def k1(s):
        s.shot('MS', on='KHOI', lines=[('KHOI', 'Nói đi, tôi tưởng máy này để trang trí.', dict(wait=.2)), ('AN', 'Tôi ở Ga 9. Anh ở ga nào?', dict(QUA_DAY, wait=.3))], cam='HC-CAM-006', do=[('L1', 'KHOI', 'emo', 'HC-MOT-064')])
        s.shot('MCU', on='KHOI', lines=[('KHOI', 'Ga tôi... biển rơi mất rồi. Chỗ tôi có một trăm ba người với một con vẹt.')], do=[('L0+.7', 'KHOI', 'look', (700, 400)), ('L0+2.2', 'KHOI', 'emo', 'HC-MOT-052')])

    def a2(s):
        s.shot('MCU', on='AN', lines=[('AN', 'Chỗ tôi trăm hai mươi. Không có vẹt.', dict(wait=.3)), ('KHOI', 'Vậy bên cô hơn.', dict(QUA_DAY, wait=.4))], do=[('L1e-.3', 'AN', 'emo', 'HC-MOT-052')], post=.9)

    def k2(s):
        s.shot('MCU', on='KHOI', lines=[('KHOI', 'Đèn hai bên chung một dây. Cô bớt đi thì chỗ tôi sáng, tôi bớt đi thì chỗ cô sáng.', dict(wait=.4))], cam='HC-CAM-015',
               do=[('L0+1.5', 'KHOI', 'set', dict(fw=0., f1=26., f2=62., hf='open'), dict(dur=2.6, fade=.45))])

    def a3(s):
        s.vfx('HC-VFX-013', 0, 0, screen=True, z=80, keys=[(0, .62), (1.8, 1.), (4., .75), (6., 1.)])
        s.shot('MS', on='AN', lines=[('AN', 'Vậy chia ca. Chỗ tôi có trẻ con, tối sợ từ tám giờ đến mười giờ.', dict(wait=.3)), ('KHOI', 'Tám đến mười của cô.', dict(QUA_DAY, wait=.4))], do=[('L0', 'AN', 'emo', 'HC-MOT-062'), ('L0+.3', 'AN', 'set', dict(fw=0., f1=24., f2=66., hf='open'), dict(dur=1.7, fade=.4))], cam='HC-CAM-001')

    def k3(s):
        s.vfx('HC-VFX-016', 960, 180, z=-40, t0='S2')
        s.shot('CU', on='KHOI', lines=[('KHOI', 'Mẹ tôi dặn, canh mặn thì thả củ khoai vào. Giờ tôi có canh mặn với khoai mặn.', dict(wait=.2))], do=[('L0+2.5', 'KHOI', 'emo', 'HC-MOT-052'), ('L0+1.', 'KHOI', 'set', dict(fw=0., f1=34., f2=48., hf='open'), dict(dur=1.5, fade=.4))], post=.3)
        s.shot('MS', on='KHOI', lines=[('AN', 'Mẹ tôi thì bảo, mặn quá thì gọi là kho.', dict(QUA_DAY, wait=.2)), ('KHOI', 'Cô vừa cứu bữa tối của một trăm ba người.', dict(tone='cười', wait=.3))], do=[(0, 'KHOI', 'emo', 'HC-MOT-064'), ('L0e-.3', 'KHOI', 'emo', 'HC-MOT-052')], cam='HC-CAM-001')
        s.shot('MS', on='KHOI', dur=2.6, do=[(.35, 'KHOI', 'look', (900, -500)), (.45, 'KHOI', 'set', dict(head=-15.), dict(dur=9.)), (.3, 'KHOI', 'emo', 'HC-MOT-056')], cam='HC-CAM-009', sfx=[(.1, S['rung'], 2)])

    def a4(s):
        s.vfx('HC-VFX-016', 960, 180, z=-40)
        s.shot('CU', on='AN', lines=[('AN', 'Anh có nghe thấy rung không?', dict(tone='khẽ', wait=.9)), ('KHOI', 'Có. Vừa xong. Ở đâu nghe cũng như trên đầu mình.', dict(QUA_DAY, wait=.6))],
               do=[(.1, 'AN', 'look', (1200, -500)), (.1, 'AN', 'set', dict(head=-15.), dict(dur=2.6)), (.1, 'AN', 'emo', 'HC-MOT-056'), ('L1-.2', 'AN', 'look', (1330, 560)), ('L1+1.', 'AN', 'emo', 'HC-MOT-054')], sfx=[(0., S['rung'], -1)], post=1.4, cam='HC-CAM-001')
    out = [phong_an('S3', 'Có người nhấc máy', a1), phong_khoi('S4', 'Đầu bên kia', k1), phong_an('S5', 'Không có vẹt', a2), phong_khoi('S6', 'Chung một dây', k2),
           phong_an('S7', 'Chia ca', a3), phong_khoi('S8', 'Canh mặn', k3), phong_an('S9', 'Rung', a4)]
    out[-1].into('HC-VFX-024', 1.5)
    return out


def ga_cuoi():
    s = Scene('S10', 'Ga không có trên bản đồ', bg='HC-BG-019', look='ww3_ga_dem', look_opts=dict(ambient=(.92, .78, .58), actor=(1., .90, .77), rim='#ffc37a', keys=()), space='station')
    s.cast('BACH', BACH, x=1130, face=-1, base='HC-MOT-002', vox=V['BACH'], name='Ông Bách')
    s.cast('AN', AN, x=800, face=1, base='HC-MOT-016', vox=V['AN'], name='An')
    s.cast('NHIM', NHIM, x=640, face=1, base='HC-MOT-010', vox=V['NHIM'], name='Nhím', hold={'n': 'HC-PRP-035'}, z=6)
    s.prop('HC-PRP-027', 965, 640, z=-20)
    s.crowd(TRU, 9, -60, 1980, 862, 884, ['HC-MOT-009', 'HC-MOT-012', 'HC-MOT-016'], seed=9, s0=.88, s1=.96, dim=.4, gap=(600, 1260))
    s.shot('MS', on=['AN', 'NHIM'], lines=[('NHIM', 'Chú Khôi ở đây. Ga Con Vẹt.')], do=[('L0', 'NHIM', 'gesture', 'HC-MOT-030'), (0, 'AN', 'look', (965, 560))])
    s.shot('MCU', on='BACH', lines=[('BACH', 'Ngày xưa tàu chạy suốt sang Tân Khê.', dict(wait=.5))], do=[(0, 'BACH', 'look', (965, 560)), (0, 'BACH', 'emo', 'HC-MOT-062')], cam='HC-CAM-001')
    s.shot('CU', on='AN', lines=[('AN', 'Tân Khê là... bên kia.', dict(take=2, tone='khẽ', wait=.5))], do=[(0, 'AN', 'emo', 'HC-MOT-059'), (0, 'AN', 'look', 'BACH')])
    s.shot('MCU', on='BACH', lines=[('BACH', 'Hồi ấy thì gọi là ga cuối.', dict(wait=.5))], do=[(0, 'BACH', 'look', 'AN')], post=.8)
    s.shot('MS', on=['AN', 'BACH'], lines=[('AN', 'Vậy là cháu nói chuyện với bên kia hai tuần nay.'), ('BACH', 'Cháu nói chuyện với một thằng nấu canh mặn. Còn lại là ông vừa nói thêm.', dict(wait=.6))],
           do=[(0, 'AN', 'emo', 'HC-MOT-056'), ('L1e-1', 'AN', 'emo', 'HC-MOT-054')], post=.9)
    s.amb(A['ga_ngam'], 0)
    s.music(M['ww3_nen'], -5, t0='S1')
    return s


def cat_day():
    s = Scene('S11', 'Tám giờ không đèn', bg='HC-BG-019', look='ww3_ga_dem', look_opts=dict(ambient=(.80, .67, .50), actor=(1., .90, .77), rim='#ffc37a', keys=()), space='station')
    s.cast('TUYEN', TUYEN, x=1170, face=-1, base='HC-MOT-016', vox=V['TUYEN'], name='Cô Tuyến', emo='HC-MOT-058')
    s.cast('AN', AN, x=860, face=1, base='HC-MOT-016', vox=V['AN'], name='An')
    s.cast('NHIM', NHIM, x=700, face=1, base='HC-MOT-010', vox=V['NHIM'], name='Nhím', z=6)
    s.crowd(TRU, 18, -60, 1980, 864, 906, ['HC-MOT-016', 'HC-MOT-010', 'HC-MOT-001'], seed=14, s0=.9, s1=1.02, dim=.22, gap=(640, 1270), look='AN', emo='HC-MOT-058')
    s.vfx('HC-VFX-013', 0, 0, screen=True, z=80, t0='S5', keys=[(0, 1.), (1.2, .6), (2.2, .22), (3.4, .24), (5.4, .40), (30., .40)])       # đèn tắt, rồi mắt quen dần với bóng tối
    s.shot('MS', on=['TUYEN', 'AN'], lines=[('TUYEN', 'Hai tuần cô nói cho họ nghe mình có bao nhiêu người, mấy giờ tối đèn?')], do=[('L0', 'TUYEN', 'gesture', 'HC-MOT-030'), (0, 'AN', 'look', 'TUYEN'), (0, 'AN', 'emo', 'HC-MOT-056')])
    s.shot('CU', on='AN', over='TUYEN', lines=[('AN', 'Họ cũng nói cho cháu nghe đúng chừng ấy.', dict(wait=.3))])
    s.shot('MCU', on='TUYEN', lines=[('TUYEN', 'Thằng Lâm nhà tôi ở trên kia. Cô bảo tôi nghĩ sao?', dict(wait=.4))], do=[(0, 'TUYEN', 'emo', 'HC-MOT-055')], cam='HC-CAM-001', post=.7)
    s.shot('CU', on='AN', lines=[('AN', 'Cháu không biết. Cháu chỉ biết tám giờ tối nào họ cũng trả đèn.', dict(tone='khẽ', wait=.5))], do=[(0, 'AN', 'emo', 'HC-MOT-054')])
    s.shot('WS', on=['AN', 'TUYEN'], dur=3.4, lines=[('NAM', 'Cắt dây đi!', dict(take=1, tone='gọi to', wait=.2)), ('NU', 'Cắt đi! Cắt dây đi!', dict(tone='gọi to'))], cam='HC-CAM-007')
    s.shot('WS', on='AN', dur=4.4, cam='HC-CAM-018', do=[(.6, 'AN', 'emo', 'HC-MOT-054'), (.3, 'TUYEN', 'move', 1500), (.8, 'AN', 'look', (300, 300))], sfx=[(1., S['den_tat'], 3)])
    s.shot('MCU', on=['NHIM', 'AN'], dy=-70, lines=[('NHIM', 'Chú Khôi giận mình à cô?', dict(take=3, tone='khẽ', wait=.3)), ('AN', 'Không. Mình giận chú ấy.', dict(tone='khẽ', wait=.5)), ('NHIM', 'Vì sao?', dict(tone='khẽ', wait=.3)), ('AN', 'Vì chú ấy ở xa quá.', dict(tone='buồn', wait=.8))],
           do=[(0, 'NHIM', 'look', 'AN'), (0, 'AN', 'look', 'NHIM'), ('L3', 'AN', 'look', (300, 500))], cam='HC-CAM-001', post=1.2)
    s.amb(A['ga_ngam'], -1, t1='S5+2').amb(A['dam_ham'], -2, t1='S5')
    s.quiet('S5+1.5', 'S6')
    return s


def van_giu_den():
    def a(s):
        s.vfx('HC-VFX-013', 0, 0, screen=True, z=80, keys=[(0, .22), (2.2, .22), (2.35, 1.), (2.5, .8), (2.7, 1.), (30., 1.)])
        s.shot('MS', on='AN', dur=4.6, do=[(0, 'AN', 'emo', 'HC-MOT-063'), (2.5, 'AN', 'emo', 'HC-MOT-059')], sfx=[(.6, S['nhac_ong'], 1), (2.2, S['cau_dao'], 2)],
               lines=[('KHOI', 'Ba nghìn bốn trăm hai. Ba nghìn bốn trăm ba.', dict(QUA_DAY, take=3, wait=2.7, tone='khẽ'))])
        s.shot('CU', on='AN', lines=[('KHOI', 'A lô? Cô An à?', dict(QUA_DAY, wait=.2)), ('AN', 'Anh đang làm gì đấy?', dict(tone='khẽ', wait=.6))], do=[(0, 'AN', 'emo', 'HC-MOT-055')], cam='HC-CAM-001')

    def k(s):
        s.shot('MCU', on='KHOI', cam='HC-CAM-001', lines=[('KHOI', 'Giữ ca tám giờ. Cô đi đâu thì đi, đèn trẻ con thì tôi vẫn phải giữ chứ.', dict(wait=.5))], do=[(0, 'KHOI', 'emo', 'HC-MOT-060'), ('L0+3', 'KHOI', 'emo', 'HC-MOT-062')], post=.3)
        s.shot('CU', on='KHOI', cam='HC-CAM-001', lines=[('AN', 'Hai đêm rồi mà.', dict(QUA_DAY, wait=.6, tone='khẽ')), ('KHOI', 'Ừ. Tay của tôi mỏi rồi.', dict(take=2, wait=.9))], do=[(0, 'KHOI', 'emo', 'HC-MOT-060'), ('L1', 'KHOI', 'emo', 'HC-MOT-052')], post=1.)
    s = Scene('S14', 'Hai đầu cùng sáng', bg='HC-BG-019', look='ww3_ga_dem', look_opts=dict(ambient=(1., .88, .66), actor=(1., .90, .77), rim='#ffc37a', keys=()), space='station')
    s.cast('BACH', BACH, x=1080, face=-1, base='HC-MOT-002', vox=V['BACH'], name='Ông Bách', emo='HC-MOT-052')
    s.cast('NHIM', NHIM, x=950, face=1, base='HC-MOT-010', vox=V['NHIM'], name='Nhím', hold={'n': 'HC-PRP-035'}, z=6, emo='HC-MOT-052')
    s.crowd(TRU, 18, -60, 1980, 864, 906, ['HC-MOT-016', 'HC-MOT-010', 'HC-MOT-009'], seed=5, s0=.9, s1=1.02, dim=.18, gap=(860, 1190), look=[960, 300], emo='HC-MOT-052')
    s.shot('WS', on=['BACH', 'NHIM'], cam='HC-CAM-002', lines=[('NHIM', 'Tám giờ rồi ông ơi. Đèn về.', dict(wait=.8)), ('KE', 'Đầu bên kia chiến tuyến, có người vừa bớt đi một dãy đèn.', dict(wait=.9))], post=4.4, do=[('L0', 'NHIM', 'gesture', 'HC-MOT-039')])
    s.text('Hết đoạn thử · Ga số 9 · truyện giả tưởng', 'E-3.6', 'E', y=930, size=50, c='#f4ead6', plate=.45)
    s.amb(A['ga_ngam'], 0)
    s.music(M['ww3_ket'], 3, fade_in=.6, fade_out=3.)
    a_, k_ = phong_an('S12', 'Họ vẫn trả đèn', a), phong_khoi('S13', 'Giữ ca', k)
    a_.quiet(0., 'S0+2.2')
    k_.music(M['ww3_ket'], -2, fade_in=1.5, fade_out=.3)
    k_.into('HC-VFX-028', 1.5)
    return [a_, k_, s]


def film():
    return Film('WW3-01', 'Ga số 9 (đoạn thử, giả tưởng)', 'WW3', [chuyen_cuoi(), may_cu(), *canh_noi_day(), ga_cuoi(), cat_day(), *van_giu_den()],
                voices={'KE': 'HC-VOX-001', **V}, names={'KE': 'Người kể', 'LOA': 'Loa ga', 'KHOI': 'Khôi', 'AN': 'An', 'NAM': 'Người trong ga', 'NU': 'Người trong ga'},
                score=[dict(id=M['ww3_day'], t0='S4', t1='S8e-2.5', gain=-3, fade_in=2., fade_out=1.5)],
                notice='Truyện giả tưởng, mọi địa danh và sự kiện đều hư cấu.')
