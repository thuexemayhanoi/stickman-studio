"""Mẫu cảnh lõi 001–012: hàm trả về một Scene đã có cỡ máy, nhịp và diễn xuất, thay người, nơi chốn và lời là dùng được.

    get('HC-TPL-001')(id='S4', bg='HC-BG-012', look='cq_dem_vay', a=('MAC', 'HC-CHR-016', 'ban'), b=(...), lines=[('MAC', '...'), ...])

Người là bộ ba (khóa, mã CHR, vị trí). Vị trí nhận số hoặc điểm đặt của bối cảnh. Trả về Scene nên sửa tiếp bằng .prop/.vfx/.amb như thường.
"""
from functools import partial

from ...core.registry import asset as _asset
from ...core.stage import Scene

asset = partial(_asset, era='ALL', source='Tự dựng bằng mã trong repo')
LANH, THIN, KEN = ('LANH', 'HC-CHR-001', 'ban'), ('THIN', 'HC-CHR-002', 'ban-330'), ('KEN', 'HC-CHR-003', 'thung+250')
THO, DAN = [f'HC-CHR-00{n}' for n in (8, 9)] + ['HC-CHR-010'], [f'HC-CHR-0{n}' for n in range(22, 27)]
STAND, QUEUE = 'HC-MOT-016', ['HC-MOT-010', 'HC-MOT-003', 'HC-MOT-001']


def _who(s, p, face, base=STAND, **k):
    key, chr_, x = p[:3]
    s.cast(key, chr_, x=x, face=face, base=(p[3] if len(p) > 3 else base), **k)
    return key


@asset('HC-TPL-001', 'Đối thoại cận hai người, đổi vai nói', basis='trục 180 độ: người trái nhìn phải, người phải nhìn trái, cỡ hẹp dần theo lời',
       demo=dict(lines=[('THIN', 'Viết là con ăn ngày ba bữa.'), ('LANH', 'Thịt hôm nào?'), ('THIN', 'Hôm nào mẹ hỏi thì hôm ấy có.')]))
def doi_thoai(lines, id='T1', bg='HC-BG-001', look='ww1_lan_dem', a=THIN, b=(*LANH, 'HC-MOT-006'), frames=('MS', 'MCU', 'CU'), space='room'):
    """lines luân phiên tùy ý. Câu đầu cỡ rộng có cả hai, càng về sau máy càng gần người nói, người nghe thành bóng vai."""
    s = Scene(id, 'Đối thoại', bg=bg, look=look, space=space)
    ka, kb = _who(s, a, 1), _who(s, b, -1)
    for n, (who, text, *opt) in enumerate(lines):
        other = kb if who == ka else ka
        frame = frames[min(n, len(frames) - 1)]
        s.shot(frame, on=[ka, kb] if n == 0 else who, over=None if n == 0 else other, lines=[(who, text, *opt)], cam='HC-CAM-001' if n == len(lines) - 1 else 'HC-CAM-006',
               do=[(0, who, 'look', other), (0, other, 'look', who)], post=.9 if n == len(lines) - 1 else .5)
    return s


@asset('HC-TPL-002', 'Hàng người trước cổng, máy trượt ngang', basis='cảnh chờ phát chẩn, chờ thư, chờ tàu trong nhiều phim đã viết', demo={})
def hang_nguoi(id='T2', bg='HC-BG-010', look='cq_som_mai', chars=DAN, n=12, x0=-60, x1=1000, y=(868, 906), face=1, dur=(6., 4.), focus=None, seed=3, line=None, space='yard'):
    """focus: x của đoạn hàng được nhìn gần ở cỡ máy thứ hai. line: lời kể trên hình rộng."""
    s = Scene(id, 'Hàng người', bg=bg, look=look, space=space)
    s.crowd(chars, n, x0, x1, *y, QUEUE, faces=face, seed=seed, s0=.92, s1=1.03, dim=.14)
    s.shot('AT', at=(960, 600, 1.12), cam='HC-CAM-003', dur=dur[0], lines=[line] if line else [])
    return s.shot('AT', at=(focus if focus is not None else (x0 + x1) / 2, 660, 2.1), cam='HC-CAM-006', dur=dur[1])


@asset('HC-TPL-003', 'Đối thoại qua điện thoại hai đầu dây', basis='cắt thẳng giữa hai phòng, hai người nhìn ngược hướng nhau nên như đối mặt', deps=('HC-PRP-026', 'HC-MOT-013'),
       demo=dict(line='Ga tôi biển rơi mất rồi.', reply='Chỗ tôi trăm hai mươi người.'))
def hai_dau_day(line, reply, id='T3', here=('AN', 'HC-CHR-031', 'may'), there=('KHOI', 'HC-CHR-034', 'may'), bg='HC-BG-020', look='ww3_phong_day', face=1, frame='MCU'):
    """Một đầu dây: người trong hình nói `line`, đầu kia đáp `reply` qua tiếng điện thoại. Cảnh sau gọi lại với here/there đổi chỗ, face=-1."""
    s = Scene(id, 'Điện thoại', bg=bg, look=look, space='room')
    k = _who(s, here, face, 'HC-MOT-013', hold={'n': 'HC-PRP-026'})
    lines = [(k, line)] + ([(there[0], reply, dict(space='phone', wait=.4))] if reply else [])
    do = [('L1', k, 'emo', 'HC-MOT-064')] if reply else []
    return s.shot(frame, on=k, lines=lines, cam='HC-CAM-001', do=do, post=.6)


@asset('HC-TPL-004', 'Viết thư: tay viết, mặt nghĩ, chữ hiện', basis='thư từ thời chiến', deps=('HC-MOT-031', 'HC-MOT-032', 'HC-VFX-019', 'HC-BG-032'), demo=dict(text=['Mẹ ơi, con vẫn khỏe.', 'Dạo này con tập viết.']))
def viet_thu(text, id='T4', bg='HC-BG-001', look='ww1_lan_dem', who=(*LANH, 'HC-MOT-006'), dur=(3., 3., 5.), read=None, space='room'):
    """Ba nhịp: người ngồi viết, ngẩng nghĩ, rồi dòng chữ hiện ngay trên khung. read: câu đọc thầm chạy cùng dòng chữ."""
    s = Scene(id, 'Viết thư', bg=bg, look=look, space=space)
    k = _who(s, who, -1, hold={'n': 'HC-PRP-003', 'f': 'HC-PRP-002'})
    s.prop('HC-PRP-006', who[2], z=-6)
    s.shot('MLS', on=k, dur=dur[0], do=[(0, k, 'gesture', 'HC-MOT-031')], cam='HC-CAM-001')
    s.shot('CU', on=k, dur=dur[1], do=[(.2, k, 'gesture', 'HC-MOT-032'), (.4, k, 'emo', 'HC-MOT-062')], cam='HC-CAM-018')
    s.vfx('HC-VFX-019', 130, 420, screen=True, z=60, t0='S2+.2', lines=list(text), size=78, speed=11.)
    return s.shot('AT', at=(720, 660, 1.6), dur=dur[2], lines=[read] if read else [], cam='HC-CAM-018')


@asset('HC-TPL-005', 'Một người đi qua cảnh toàn vắng', basis='người nhỏ trong không gian lớn', demo={})
def di_qua(id='T5', bg='HC-BG-011', look='cq_kho_thoc', who=('MAC', 'HC-CHR-016', 300), to=1500, dur=8., line=None, space='store'):
    s = Scene(id, 'Đi qua', bg=bg, look=look, space=space)
    k = _who(s, who, 1 if to > (who[2] if not isinstance(who[2], str) else 0) else -1)
    return s.shot('AT', at=(960, 600, 1.05), dur=dur, cam='HC-CAM-018', do=[(.4, k, 'move', to, dict(dur=dur - 1.2))], lines=[line] if line else [])


@asset('HC-TPL-006', 'Đám đông lặng, một người bước ra nói', basis='đám đông làm nền, một dáng tách khỏi hàng', demo=dict(line=('KHUYEN', 'Kho rỗng! Tôi nghe nó kêu!')), deps=('HC-MOT-030',))
def buoc_ra(line, id='T6', bg='HC-BG-010', look='cq_ngay_gio', who=('KHUYEN', 'HC-CHR-020', 500), to=1080, chars=DAN, n=12, area=(-60, 960, 868, 906), emo='HC-MOT-058', seed=8, space='yard'):
    s = Scene(id, 'Bước ra', bg=bg, look=look, space=space)
    k = _who(s, who, 1, emo=emo, z=12)
    s.crowd(chars, n, *area, QUEUE, faces=1, seed=seed, s0=.92, s1=1.03, dim=.14, look=k)
    s.shot('WS', on=k, dur=3.4, cam='HC-CAM-018', do=[(.4, k, 'move', to)], follow=True)
    return s.shot('MCU', on=k, lines=[line], do=[('L0', k, 'gesture', 'HC-MOT-030')], cam='HC-CAM-011', post=1.4)


@asset('HC-TPL-007', 'Mở phim: toàn cảnh, tiêu đề, người kể', basis='mở đầu ba đoạn thử', demo=dict(title='NGƯỜI VIẾT THƯ THUÊ', place='Angoulême, nước Pháp · tháng Giêng 1917', line='Sáng nào cũng có một hàng người.'))
def mo_phim(title, place, line, id='T7', bg='HC-BG-002', look='ww1_ben_cang', notice=None, dur=8., c='#f4ead6', plate=.45, space='yard'):
    """notice: dòng ghi 'truyện giả tưởng' cho phim hư cấu, đặt trên đầu khung để không vướng phụ đề."""
    s = Scene(id, 'Mở phim', bg=bg, look=look, space=space)
    s.shot('AT', at=(960, 600, 1.1), dur=dur, cam='HC-CAM-005', lines=[('KE', line, dict(wait=1.4))])
    s.text(title, 1., 'E-.3', y=800, size=min(96, int(1640 / max(8, len(title)) * 1.5)), spacing=6, c=c, plate=plate).text(place, 1.6, 'E-.3', y=872, size=44, c=c, plate=plate)
    return s.text(notice, .5, 'E-.3', y=110, size=48, c='#ffd9a0', plate=.4) if notice else s


@asset('HC-TPL-008', 'Kết: kéo ra, để đồ vật lại', basis='người đi khỏi khung, vật ở lại', deps=('HC-CAM-002',), demo={})
def ket(id='T8', bg='HC-BG-001', look='ww1_lan_dem', who=('LANH', 'HC-CHR-001', 'ban-120'), out=2300, thing='HC-PRP-012', at='ban', end='Hết', line=None, dur=8., space='room'):
    s = Scene(id, 'Kết', bg=bg, look=look, space=space)
    k = _who(s, who, 1)
    s.prop(thing, at, z=4)
    s.shot('MLS', on=k, dur=3., cam='HC-CAM-001', do=[(0, k, 'look', (0, 860)), (1.9, k, 'move', out)])
    s.shot('AT', at=(at, 690, 2.2), dur=dur, cam='HC-CAM-002', lines=[line] if line else [])
    return s.text(end, 'E-3.2', 'E', y=560, size=52)


@asset('HC-TPL-009', 'Khoảng lặng nhìn một đồ vật', basis='nhịp nghỉ sau tin buồn, tắt nhạc', deps=('HC-CAM-018',), demo={})
def lang_nhin(id='T9', bg='HC-BG-001', look='ww1_van_phong', who=('LANH', 'HC-CHR-001', 'giuong+330'), thing='HC-PRP-012', at='giuong', dur=(3.2, 3.6), space='room'):
    s = Scene(id, 'Khoảng lặng', bg=bg, look=look, space=space)
    k = _who(s, who, -1, 'HC-MOT-001', emo='HC-MOT-054')
    s.prop(thing, at, z=4)
    s.shot('AT', at=(at, 780, 3.2), dur=dur[0], cam='HC-CAM-001')
    s.shot('CU', on=k, dur=dur[1], cam='HC-CAM-018', do=[(0, k, 'look', (300, 980)), (1.4, k, 'gesture', 'HC-MOT-041')])
    return s.quiet(0., 'E')


@asset('HC-TPL-010', 'Biến cố ngoài khung: rung, đèn yếu, người ngước lên', basis='chỉ cho thấy hệ quả với người trong khung, không cho thấy vũ khí', deps=('HC-CAM-009', 'HC-VFX-013', 'HC-VFX-016', 'HC-MOT-039'), demo={})
def ngoai_khung(id='T10', bg='HC-BG-019', look='ww3_ga_dem', chars=None, n=14, who=('BACH', 'HC-CHR-032', 960), at=1.2, dur=6., seed=5, space='station'):
    s = Scene(id, 'Rung', bg=bg, look=look, space=space)
    k = _who(s, who, -1, 'HC-MOT-002')
    s.crowd(chars or [f'HC-CHR-0{q}' for q in range(36, 42)], n, -60, 1980, 866, 906, ['HC-MOT-016', 'HC-MOT-009', 'HC-MOT-010'], seed=seed, s0=.9, s1=1.02, dim=.22, gap=(820, 1100))
    s.vfx('HC-VFX-013', screen=True, z=80, t0=at, keys=[(0, 1.), (.5, .5), (.9, .95), (1.6, .3), (3., .6)]).vfx('HC-VFX-016', 960, 180, z=60, t0=at)
    return s.shot('WS', on=k, dur=dur, cam='HC-CAM-009', do=[(at + .2, k, 'gesture', 'HC-MOT-039'), (at + .1, k, 'emo', 'HC-MOT-056')])


@asset('HC-TPL-011', 'Ba người quanh bàn', basis='toàn cảnh rồi vào từng người theo lời', demo=dict(lines=[('KEN', 'Ở nhà tôi thổi kèn đám ma.'), ('THIN', 'Sang đây bác thổi gì?'), ('KEN', 'Thổi cháo.')]))
def quanh_ban(lines, id='T11', bg='HC-BG-003', look='ww1_van_phong', left=('THIN', 'HC-CHR-002', 'ban-330'), mid=('LANH', 'HC-CHR-001', 'ban-40'), right=('KEN', 'HC-CHR-003', 'ban+300'), y=(None, None, None), space='hall'):
    s = Scene(id, 'Quanh bàn', bg=bg, look=look, space=space)
    keys = [_who(s, left, 1, 'HC-MOT-005', y=y[0]), _who(s, mid, 1, 'HC-MOT-005', y=y[1]), _who(s, right, -1, 'HC-MOT-005', y=y[2])]
    for n, (who, text, *opt) in enumerate(lines):
        others = [q for q in keys if q != who]
        s.shot('FS' if n == 0 else 'MCU', on=keys if n == 0 else who, lines=[(who, text, *opt)], cam='HC-CAM-001' if n == 0 else 'HC-CAM-006', do=[(0, q, 'look', who) for q in others] + [(0, who, 'look', others[0])], post=.5)
    return s


@asset('HC-TPL-012', 'Ký ức xen giữa hiện tại', basis='mặt người, rồi nơi chốn cũ ngả màu sáng, lời dẫn chạy xuyên', demo=dict(line=('KE', 'Ở quê, giờ này mẹ đang ngồi bậc cửa.')))
def ky_uc(line, id='T12', bg='HC-BG-008', look='ww1_binh_minh', who=('GAM', 'HC-CHR-007', 'chong'), dur=6., haze=.62, space='outdoor'):
    """Một cảnh ký ức: nền sáng nhạt, viền tối, máy trôi. Nối trước và sau bằng HC-VFX-021 hoặc HC-VFX-030."""
    s = Scene(id, 'Ký ức', bg=bg, look=look, look_opts=dict(haze_k=haze, vignette=.6), space=space)
    k = _who(s, who, 1, 'HC-MOT-006')
    return s.shot('MLS', on=k, dur=dur, cam='HC-CAM-012', lines=[line]).into('HC-VFX-030', 1.6)
