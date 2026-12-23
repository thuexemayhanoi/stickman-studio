"""Chuyển động lõi 001–026: 16 tư thế nền và 10 dáng đi.

Số đo để đặt đạo cụ, tính theo chiều cao H của nhân vật (người chuẩn H = 330 px):
- Mặt ghế, thùng, bậc ngồi (005, 006, 012): .26 H ≈ 86 px. Bàn trước mặt người ngồi: cao .42 H ≈ 138 px, mép bàn cách hông .14 H.
- Giấy kê trên gối (006): tâm (.18, .33) H trước hông. Vật ôm trước bụng (011): tâm (.13, .53) H. Trẻ bế (015): tâm (.10, .60) H.
- Cột tựa (014): mặt cột ở sau lưng, cách gốc .115 H.
"""
from ...core.registry import asset
from ...core.rig import REST


def nen(dur, goc, *lech, hands=None):
    """Tư thế nền lặp: `goc` là tư thế ở t=0, mỗi mốc sau chỉ ghi độ lệch của vài kênh nên các kênh lệch nhịp nhau, không cứng."""
    goc = dict(goc)
    for _, d in lech:
        for k in d:
            goc.setdefault(k, REST[k])
    keys = [(0., {**goc, **(hands or {})})] + [(t, {k: goc[k] + v for k, v in d.items()}) for t, d in lech]
    return dict(kind='base', dur=dur, loop=True, keys=keys)


def di(**g):
    return dict(kind='gait', gait=g)


# ================================================================ tư thế nền
@asset('HC-MOT-001', 'Đứng thở, vai rũ vì mệt', era='ALL', basis='quan sát đời thường: người mệt gù ngực, đầu rơi trước vai')
def dung_met():
    return nen(6.4, dict(lean=3.5, bend=12, neck=9, head=7, shrug=-.75, n1=5, n2=9, f1=13, f2=9, ry=-.010, rx=-.006, lnx=-.046, lfx=.062, looky=-.25),
               (1.5, dict(bend=-4.5, shrug=.55)), (1.9, dict(head=-4, ry=.007)), (2.5, dict(rx=.012, n1=2, f1=1)),
               (3.3, dict(bend=2., shrug=-.12)), (3.9, dict(head=3, neck=2, ry=-.003)), (5., dict(rx=.004, roll=.12)))


@asset('HC-MOT-002', 'Đứng thẳng, hai tay chắp sau lưng', era='ALL', basis='dáng đứng của người có tuổi, người coi việc')
def dung_chap_lung():
    return nen(7.2, dict(lean=-2.5, bend=-1, neck=4, head=-1, n1=-30, n2=54, fw=1., fx=-.050, fy=.470, lnx=-.035, lfx=.050, shrug=.05),
               (2.2, dict(bend=-1.8, shrug=.12)), (2.9, dict(rx=.010, lean=1.2)), (3.6, dict(head=2.5, n1=2)),
               (4.6, dict(bend=.8, shrug=-.05)), (5.4, dict(rx=-.006, lean=-.6, tfp=9)), (6.2, dict(head=0., tfp=0.)),
               hands=dict(hn='fist', hf='fist'))


@asset('HC-MOT-003', 'Đứng co ro ôm người vì lạnh', era='ALL', basis='phản xạ giữ ấm: rụt cổ, khép tay, xoa bắp tay, run từng đợt')
def dung_co_ro():
    p = nen(5.2, dict(lean=5, bend=15, neck=2, head=9, shrug=.95, nw=1., nx=.108, ny=.640, fw=1., fx=.004, fy=.590, ry=-.022, lnx=-.022, lfx=.030, looky=-.15),
            (.8, dict(ny=.022, bend=1.5)), (1.5, dict(ny=-.024)), (2.1, dict(ny=.020, shrug=.12, rx=.008)), (2.8, dict(ny=-.018, bend=-1.)),
            (3.1, dict(tnp=15, rx=.012)), (3.4, dict(tnp=0.)), (3.7, dict(tnp=13)), (4.1, dict(tnp=0., rx=0.)),
            hands=dict(hn='flat', hf='flat'))
    goc = p['keys'][0][1]
    for i in range(14):         # một đợt run gần cuối chu kỳ
        p['keys'].append((4.15 + i * .062, dict(roll=(.16 if i % 2 else -.16) * (1 - i / 14), breath=(.5 if i % 2 else -.5) * (1 - i / 14))))
    goc.update(roll=0., breath=0.)
    p['keys'].sort(key=lambda q: q[0])
    return p


@asset('HC-MOT-004', 'Đứng chống gậy, dồn sức lên một tay', era='ALL', who='HC-CHR-022', basis='dáng người già hoặc người đau chân tựa gậy')
def dung_chong_gay():
    return nen(7., dict(lean=9, bend=9, neck=3, head=-5, shrug=.30, nw=1., nx=.185, ny=.495, f1=-24, f2=40, ry=-.012, rx=.006, lnx=-.070, lfx=.028),
               (1.7, dict(bend=-2.5, shrug=.18)), (2.4, dict(rx=.010, lean=1.6)), (3.2, dict(head=2.5, f1=3)),
               (4., dict(bend=1.5, shrug=-.05)), (4.9, dict(rx=-.008, lean=-1.2, ry=-.006)), (5.8, dict(head=-1., nx=.004)),
               hands=dict(hn='fist', hf='fist'))


NGOI = dict(ry=-.185, lnx=.200, lfx=.262, lny=0., lfy=0.)


@asset('HC-MOT-005', 'Ngồi ghế, hai tay đặt trên bàn', era='ALL', basis='dáng ngồi bàn giấy')
def ngoi_ban():
    return nen(6.8, dict(NGOI, lean=7, bend=9, neck=6, head=1, nw=1., nx=.262, ny=.435, fw=1., fx=.300, fy=.437),
               (1.9, dict(bend=-2.2, shrug=.14)), (2.6, dict(nx=-.012, head=2)), (3.4, dict(lean=1.6)), (4., dict(bend=1.2, shrug=-.04)),
               (4.7, dict(nx=.008, fx=.010)), (5.5, dict(lean=-.8, head=-1.5)), hands=dict(hn='flat', hf='flat'))


@asset('HC-MOT-006', 'Ngồi thùng, kê giấy lên gối để viết', era='ALL', basis='ảnh lính viết thư ngoài bàn trong Thế chiến I: giấy kê trên đùi')
def ngoi_viet_goi():
    return nen(7.4, dict(NGOI, lnx=.185, lfx=.235, lfy=0., tfp=16, lean=11, bend=21, neck=8, head=15, looky=-.75, lookx=-.1,
                         nw=1., nx=.150, ny=.348, fw=1., fx=.242, fy=.330),
               (1.8, dict(bend=-2.4, shrug=.12)), (2.6, dict(nx=.012, head=1.5)), (3.5, dict(lean=1.4, tfp=5)), (4.3, dict(bend=1.4, shrug=-.04)),
               (5., dict(nx=.004, head=-2)), (6.2, dict(lean=-.8, tfp=-3)), hands=dict(hn='hold', hf='flat'))


@asset('HC-MOT-007', 'Ngồi xổm, hai khuỷu tay tì gối', era='ALL', basis='kiểu ngồi xổm chờ việc phổ biến ở Đông Á')
def ngoi_xom():
    return nen(6.6, dict(rx=-.055, ry=-.335, lnx=.020, lfx=.075, lean=24, bend=20, neck=-6, head=-14, n1=46, n2=-20, f1=54, f2=-24, shrug=.45),
               (1.8, dict(bend=-3, shrug=.12)), (2.5, dict(n2=8, rx=.005)), (3.3, dict(head=3, f2=7)), (4.1, dict(bend=1.5)),
               (4.9, dict(n2=-4, rx=-.004, head=-2)), (5.7, dict(f2=-3)), hands=dict(hn='relax', hf='relax'))


@asset('HC-MOT-008', 'Quỳ gối, lưng thẳng, tay đặt đùi', era='ALL', basis='lối ngồi quỳ gót trong nhà, thấy ở tượng và gạch vẽ Chiến Quốc–Hán')
def quy_goi():
    return nen(7., dict(ry=-.352, lnx=-.026, lfx=.012, tnp=176, tfp=176, lean=1.5, bend=2, neck=5, head=2, nw=1., nx=.118, ny=.165, fw=1., fx=.158, fy=.170),
               (2.2, dict(bend=-2.2, shrug=.14)), (3., dict(head=-2, nx=-.004)), (4.2, dict(bend=1., shrug=-.03)), (5.2, dict(lean=1.4, head=1.)),
               hands=dict(hn='flat', hf='flat'))


@asset('HC-MOT-009', 'Ngồi bệt co chân, tay ôm gối', era='ALL', basis='dáng ngồi đất thu mình')
def ngoi_om_goi():
    return nen(7.2, dict(rx=-.090, ry=-.432, lnx=.120, lfx=.165, lean=10, bend=24, neck=4, head=4, shrug=.35, nw=1., nx=.165, ny=.150, fw=1., fx=.170, fy=.165),
               (2., dict(bend=-3., shrug=.15)), (2.8, dict(rx=-.008, head=-2)), (3.9, dict(lean=2.)), (4.7, dict(bend=2.)),
               (5.8, dict(rx=.006, head=2.5, lean=-1.)), hands=dict(hn='fist', hf='fist'))


@asset('HC-MOT-010', 'Đứng xếp hàng, đổi chân trụ', era='ALL', basis='người đứng chờ lâu đổi chân, nghiêng cổ nhìn lên đầu hàng')
def dung_xep_hang():
    return nen(9., dict(lean=1, bend=6, neck=6, head=2, rx=-.026, n1=8, n2=14, f1=8, f2=32, lnx=-.050, lfx=.052, tfp=14, tnp=0., ry=-.006),
               (2.2, dict(bend=-2., shrug=.10)), (3., dict(rx=0., head=1)), (3.5, dict(tfp=-14, n1=-4)), (3.9, dict(rx=.050, lean=1.5, f2=-12)),
               (4.3, dict(tnp=16, head=-5, neck=4)), (5.6, dict(neck=5, head=-6, lookx=.35)), (6.6, dict(head=0., neck=0., lookx=0.)),
               (7.2, dict(rx=.048, bend=1.5)), (7.7, dict(tnp=0., n1=3)), (8.3, dict(tfp=-2, rx=.012, lean=-.5)),
               hands=dict(hn='relax', hf='relax'))


@asset('HC-MOT-011', 'Đứng ôm vật trước bụng bằng hai tay', era='ALL', basis='dáng ôm gói, ôm đấu thóc, ôm hộp')
def dung_om_vat():
    return nen(6.6, dict(lean=-3.5, bend=5, neck=6, head=3, shrug=.18, nw=1., nx=.120, ny=.505, fw=1., fx=.165, fy=.545, lnx=-.055, lfx=.058),
               (1.8, dict(bend=-1.8, ny=.008, fy=.008)), (2.7, dict(rx=.010, lean=.8)), (3.6, dict(ny=-.006, fy=-.006, head=2)),
               (4.5, dict(rx=-.006, lean=-.8)), (5.2, dict(ny=.014, fy=.014, shrug=.2)), (5.7, dict(ny=0., fy=0., shrug=0.)),
               hands=dict(hn='hold', hf='hold'))


@asset('HC-MOT-012', 'Ngồi ngủ gục, đầu gật', era='ALL', basis='người ngủ ngồi: đầu chìm dần rồi giật nhẹ lên')
def ngoi_ngu():
    return nen(8., dict(NGOI, lnx=.215, lfx=.290, lean=4, bend=22, neck=12, head=14, shrug=-.4, lid=.0, looky=-.4,
                        nw=1., nx=.110, ny=.330, fw=1., fx=.160, fy=.335, roll=.10, mouth=.0),
               (1.6, dict(bend=-1.5, shrug=.15)), (3.2, dict(bend=3., shrug=-.05)), (5.6, dict(head=15, neck=8, bend=4., roll=.35, mouth=.10)),
               (5.95, dict(head=-4, neck=-3, bend=-1., shrug=.40, brow=.5)), (6.5, dict(head=3, neck=1, shrug=.05, mouth=0., brow=0., roll=.1)),
               hands=dict(hn='relax', hf='relax'))


@asset('HC-MOT-013', 'Đứng áp ống nghe vào tai', era='ALL', basis='dáng nghe điện thoại dây lâu: tay kia ôm khuỷu tay cầm máy')
def dung_nghe():
    return nen(7.6, dict(lean=5, bend=8, neck=6, head=8, roll=-.2, nw=1., nk=.36, nx=.022, ny=.800, fw=1., fx=.074, fy=.590, lnx=-.050, lfx=.040, rx=.006, looky=-.15),
               (2., dict(bend=-2.2, shrug=.12)), (2.9, dict(head=3, ny=-.004)), (3.8, dict(rx=.010, fy=.008)), (4.6, dict(bend=1.4)),
               (5.5, dict(head=-2, fx=-.006, fy=-.004)), (6.4, dict(rx=0., roll=.08)), hands=dict(hn='hold', hf='flat'))


@asset('HC-MOT-014', 'Đứng tựa vai vào cột, chân bắt chéo', era='ALL', basis='dáng đứng tựa nghỉ')
def dung_tua():
    return nen(7.4, dict(rx=.020, lean=-10, bend=4, neck=9, head=5, lnx=.150, lfx=.075, tnp=46, ry=-.010, nw=1., nx=.085, ny=.600, f1=34, f2=-112, shrug=.10),
               (2.1, dict(bend=-1.8, shrug=.10)), (3., dict(head=-3, tnp=7)), (4., dict(ny=-.005, tnp=0.)), (4.8, dict(bend=1.2)),
               (5.7, dict(head=2, roll=.12)), (6.4, dict(tnp=5)), hands=dict(hn='flat', hf='fist'))


@asset('HC-MOT-015', 'Đứng bế con, đung đưa nhẹ', era='ALL', who='HC-CHR-038', basis='dáng ru con')
def dung_be_con():
    return nen(4.6, dict(lean=-4.5, bend=6, neck=9, head=14, looky=-.65, shrug=.22, nw=1., nx=.125, ny=.560, fw=1., fx=.135, fy=.630, rx=-.018, ry=-.006, lnx=-.060, lfx=.062, tfp=10),
               (1.15, dict(ry=-.008, bend=-1.2)), (1.5, dict(tfp=-10)), (2.3, dict(rx=.040, lean=1.8, ry=0., ny=.006, fy=.006, tnp=10)), (2.6, dict(head=3, roll=.14)),
               (3.45, dict(ry=-.008, bend=.8, tnp=0.)), (3.9, dict(tfp=0., ny=-.003, fy=-.003)), hands=dict(hn='flat', hf='flat'))


@asset('HC-MOT-016', 'Đứng thoải mái, chuyện trò, trọng tâm đổi chậm', era='ALL', basis='dáng đứng trò chuyện: một chân chùng, một tay chống hông')
def dung_noi_chuyen():
    return nen(8.4, dict(lean=0., bend=3, neck=6, head=1, rx=.016, n1=-24, n2=72, f1=16, f2=30, lnx=-.048, lfx=.088, tfp=0., ry=-.006),
               (2., dict(bend=-1.8, shrug=.10)), (2.9, dict(f2=10, f1=3, head=2)), (3.8, dict(rx=-.024, lean=1.8)), (4.4, dict(tfp=11, bend=1.)),
               (5.4, dict(head=-3, f2=-4, roll=.12)), (6.6, dict(rx=-.020, n1=2)), (7.3, dict(tfp=0., roll=0.)), hands=dict(hn='fist', hf='relax'))


# ================================================================ dáng đi
@asset('HC-MOT-017', 'Đi thường của người trẻ', era='ALL', basis='chu kỳ đi thường: gót trước, mũi sau, tay đánh chéo chân')
def di_thuong():
    return di(stride=.62, lift=.040, bounce=.0185, crouch=0., lean=3., arm=25., elbow=16., sway=.10, speed=.68)


@asset('HC-MOT-018', 'Đi chậm, đầu cúi, chân kéo', era='ALL', basis='dáng đi nặng lòng hoặc kiệt sức, bàn chân gần như lết')
def di_cui():
    return di(stride=.40, lift=.010, bounce=.007, crouch=.006, lean=5., bend=11., head=12., arm=8., elbow=8., duty=.70, sway=.16, speed=.27,
              pose=dict(shrug=-.6, looky=-.55, neck=9.))


@asset('HC-MOT-019', 'Đi già, lưng còng, bước ngắn', era='ALL', who='HC-CHR-003', basis='dáng đi người già: bước ngắn, gối chùng, đầu ngẩng bù lưng còng')
def di_gia():
    return di(stride=.27, lift=.017, bounce=.004, crouch=.022, lean=10., bend=13., head=-9., arm=9., elbow=34., duty=.70, sway=.28, speed=.27,
              pose=dict(shrug=.25))


@asset('HC-MOT-020', 'Đi khập khiễng một chân', era='ALL', basis='dáng đi tránh đau: chân đau chạm đất ngắn, thân rơi về chân lành')
def di_khap_khieng():
    return di(stride=.42, lift=.034, bounce=.007, crouch=.004, lean=5., bend=5., head=1., arm=13., elbow=26., duty=.64, limp=1.2, sway=.42, speed=.42,
              pose=dict(shrug=.2))


@asset('HC-MOT-021', 'Chạy gấp', era='ALL', basis='chu kỳ chạy có pha bay, gót hất cao')
def chay():
    return di(stride=1.02, lift=.060, kick=.200, bounce=.016, crouch=.020, dip=.17, lean=14., bend=3., head=-7., arm=44., elbow=78., duty=.36, speed=1.95,
              pose=dict(shrug=.2, hn='fist', hf='fist'))


@asset('HC-MOT-022', 'Trẻ con lon ton, nhún', era='ALL', who='HC-CHR-018', basis='bước nhún của trẻ 6–8 tuổi: nhịp nhanh, đầu lắc, tay vung')
def lon_ton():
    return di(stride=.54, lift=.085, bounce=.024, crouch=-.008, kick=.05, dip=.10, lean=1., bend=-2., head=-3., arm=36., elbow=30., duty=.50, sway=.75, speed=.86,
              pose=dict(shrug=.15))


@asset('HC-MOT-023', 'Rón rén trong đêm', era='ALL', basis='đi trên mũi chân, gối nhấc cao, hai tay thủ trước ngực')
def ron_ren():
    return di(stride=.46, lift=.105, bounce=.008, crouch=.030, lean=13., bend=15., head=-12., arm=5., elbow=106., duty=.62, toe=24., sway=.10, speed=.27,
              pose=dict(shrug=.75, lookx=.4, hn='relax', hf='relax'))


@asset('HC-MOT-024', 'Đi đĩnh đạc, thân thẳng, tay ít đung đưa', era='ALL', basis='dáng đi của người có chức phận: thân thẳng, bước đều')
def di_dinh_dac():
    return di(stride=.53, lift=.026, bounce=.0165, crouch=.004, lean=-2.5, bend=-3., head=-1., arm=8., elbow=12., duty=.64, sway=0., speed=.48,
              pose=dict(neck=3.))


@asset('HC-MOT-025', 'Đi vác nặng, thân đổ trước', era='ALL', basis='phu vác bao: tay xa giữ vật trên vai, gối chùng, bước chắc')
def di_vac():
    return di(stride=.44, lift=.026, bounce=.008, crouch=.024, lean=16., bend=17., head=-12., arm=16., elbow=26., duty=.68, sway=.20, speed=.38,
              pose=dict(shrug=.4, fw=1., fx=.205, fy=.905, hf='fist', brow=-.25))


@asset('HC-MOT-026', 'Đi ngược gió, tay che mặt', era='ALL', basis='người đi ngược gió mạnh: thân đổ vào gió, tay che ngang mày')
def di_nguoc_gio():
    return di(stride=.38, lift=.030, bounce=.006, crouch=.018, lean=21., bend=8., head=6., arm=14., elbow=36., duty=.68, sway=.16, speed=.30,
              pose=dict(shrug=.7, fw=1., fx=.318, fy=.895, hf='flat', nw=1., nx=.120, ny=.600, hn='fist', lid=.55, brow=-.4, looky=-.2))
