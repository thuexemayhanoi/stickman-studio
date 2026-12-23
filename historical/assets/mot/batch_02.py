"""Chuyển động lõi 027–050: cử chỉ tay, đầu, vai của diễn xuất đời thường.

Cách dùng cho đạo diễn (số đo theo H, người chuẩn cao 330 px):
- Cử chỉ thường đặt tay theo vai nên chạy được cả khi đứng lẫn ngồi; hết clip tự trả về tư thế nền.
- Cử chỉ `add=True` (031, 032, 033, 037, 038, 039, 041, 046, 050) cộng lên tư thế nền: tay làm việc ngay tại chỗ đang đặt ở nền 005, 006, 012.
- Nối lặp: 031 dài 5.0 s, 033 dài 2.3 s, đầu và cuối bằng 0 nên gọi liền nhau không giật; muốn co giãn thì truyền dict(dur=...).
- Meta `hit` là giây chạm tính từ lúc bật cử chỉ (đã co giãn thì nhân theo). Tiếng có trễ riêng thì bật ở: giây cử chỉ + hit − trễ của tiếng.
    028 trao vật .85 | 029 nhận vật 1.05 | 033 nhát đầu .22 | 035 nếp gấp đầu .30, cất thư 2.45 (`cat`) | 036 mở nếp đầu .45
    043 chạm vai .95 | 047 cầm ống nghe .70 | 050 dấu chạm bàn .75 (HC-SFX-007 có tiếng cộp ở .55 s nên bật tiếng sau cử chỉ .20 s)
- 036 thư ở tay GẦN ('n'). 035 thư ở tay XA ('f'): tay xa luồn vào trong vạt nên lá thư khuất sau thân, bỏ vật cầm ở giây `cat`.
- 043 dùng tay xa, tự bước lên nửa bước. Mặc định: vai người ĐỨNG cách 200 px (quay mặt lại hay quay lưng đều được, quay lưng thì 190 px).
    Người kia thấp hơn thì gọi kèm lệnh 'set' cùng giây để hạ tay, opt dict(dur=3.2):
    ngồi nền 006 cách 200 px: {'fx': .51, 'fy': .57} | quỳ nền 008 cách 180 px: {'fx': .52, 'fy': .41, 'lean': 12, 'bend': 10}
    Tầm với tính theo H của người đặt tay. Người thấp, lưng còng an ủi người cao hơn (003 sau lưng 001): đứng cách 155–160 px, 'set' {'fy': .80} sau cử chỉ .25 s, opt dict(dur=2.5).
    Gần hơn 170 px thì cánh tay che mặt người ngồi/quỳ. Người đặt tay phải có z cao hơn người kia thì bàn tay mới hiện.
- 047 đi từ nền đứng sang nền 013: bật nền 013 và vật cầm HC-PRP-026 ở giây `hit`; cuối clip trùng tay với 013.
- 049 miệng đấu thóc: tâm (.17, .60) H trước người đứng.
"""
import math

from ...core.registry import asset
from ...core.rig import _ik


def tay(s, x, y, khuyu=None, co=0.):
    """Góc vai và khuỷu đưa bàn tay tới (x, y) tính từ vai, đơn vị H. s: 'n' tay gần, 'f' tay xa; co: co ngắn bắp tay."""
    up = .152 * (1 - co)
    el, ha = _ik((0., 0.), (x, y), up, .148, khuyu or (-1 if x >= 0 else 1))
    a1 = math.degrees(math.atan2(el[0], -el[1]))
    a2 = math.degrees(math.atan2(ha[0] - el[0], el[1] - ha[1]))
    return {s + '1': a1, s + '2': (a2 - a1 + 180) % 360 - 180, s + 'k': co, s + 'w': 0.}


def cu_chi(dur, *keys, fade=.32, add=False):
    return dict(kind='gesture', dur=dur, fade=fade, add=add, keys=list(keys))


# ================================================================ nói chuyện, trao nhận
@asset('HC-MOT-027', 'Xòe tay phân trần', era='ALL', who='HC-CHR-002', base='HC-MOT-010', basis='cử chỉ đời thường: ngửa hai lòng tay, nhún vai')
def phan_tran():
    # tay gần xòe ra phía sau thân, tay xa xòe ra phía trước: hai lòng tay mở rộng hai bên, không che mặt
    return cu_chi(2.2, (0., dict(tay('n', -.050, -.200), **tay('f', .08, -.18), hn='relax', hf='relax', shrug=.0, head=2., lean=4., bend=5.)),
                  (.42, dict(tay('n', -.172, -.080), **tay('f', .215, -.045), hn='open', hf='open', shrug=.85, head=-5., lean=-1.5, bend=1.)),
                  (.62, dict(tay('n', -.168, -.108), **tay('f', .218, -.080), shrug=.6, head=-3., lean=0.)),
                  (1.10, dict(tay('n', -.178, -.094), **tay('f', .228, -.062), shrug=.7, head=5., roll=.25)),
                  (1.65, dict(tay('n', -.150, -.120), **tay('f', .205, -.105), shrug=.3, head=2., bend=3.)),
                  (2.2, dict(tay('n', -.030, -.21), **tay('f', .10, -.18), hn='relax', hf='relax', shrug=0., lean=2., roll=0.)))


@asset('HC-MOT-028', 'Đưa vật cho người đối diện', era='ALL', who='HC-CHR-007', base='HC-MOT-010', hit=.85, basis='phép lịch sự: tay đưa vật, tay kia đỡ cổ tay')
def dua_vat():
    return cu_chi(2.6, (0., dict(tay('n', .085, -.125), **tay('f', .040, -.150), hn='hold', hf='relax', lean=0., bend=1., head=5., looky=-.3)),
                  (.35, dict(tay('n', .070, -.110), **tay('f', .030, -.140), lean=-1.5, head=5., looky=-.35)),
                  (.85, dict(tay('n', .262, -.040), **tay('f', .125, -.080), hf='flat', lean=9., bend=7., head=-4., looky=.05)),
                  (1.05, dict(tay('n', .252, -.050), **tay('f', .118, -.088), lean=8., head=-3.)),
                  (1.6, dict(tay('n', .255, -.052), **tay('f', .120, -.090), lean=8.5, hn='hold', head=2.)),
                  (1.68, dict(hn='open')), (2.1, dict(tay('n', .200, -.095), **tay('f', .090, -.120), lean=5., hn='relax', hf='relax')),
                  (2.6, dict(tay('n', .080, -.190), **tay('f', .050, -.190), lean=2., bend=3., head=0.)))


@asset('HC-MOT-029', 'Nhận vật bằng hai tay', era='ALL', who='HC-CHR-006', base='HC-MOT-010', hit=1.05, basis='phép lịch sự: đưa cả hai tay, hơi cúi đầu')
def nhan_vat():
    return cu_chi(2.9, (0., dict(tay('n', .09, -.17), **tay('f', .06, -.17), hn='relax', hf='relax', lean=2., bend=4., head=0.)),
                  (.55, dict(tay('n', .250, -.075), **tay('f', .185, -.070), hn='open', hf='open', lean=9., bend=8., head=3., looky=-.2)),
                  (.95, dict(tay('n', .245, -.085), **tay('f', .180, -.080), lean=10., bend=10., neck=12., head=9., looky=-.4)),
                  (1.05, dict(hn='hold', hf='hold')),
                  (1.55, dict(tay('n', .130, -.065), **tay('f', .055, -.070), lean=3., bend=8., neck=9., head=9., looky=-.55, shrug=.25)),
                  (2.35, dict(tay('n', .120, -.070), **tay('f', .045, -.075), lean=2., bend=9., head=11.)),
                  (2.9, dict(tay('n', .10, -.13), **tay('f', .04, -.13), lean=2., bend=4., head=2., shrug=0.)), fade=.36)


@asset('HC-MOT-030', 'Chỉ tay về phía trước', era='ALL', who='HC-CHR-020', base='HC-MOT-010', basis='cử chỉ đời thường: lấy đà ở vai rồi duỗi tay')
def chi_tay():
    # chỉ bằng tay xa: cánh tay vươn ra trước mặt mà không che mặt; tay gần chống nhẹ bên hông giữ thăng bằng
    return cu_chi(2.0, (0., dict(tay('f', .050, -.120), hf='point', lean=0., bend=2., head=-2., lookx=.6, n1=0., n2=30.)),
                  (.28, dict(tay('f', .045, -.085), lean=-3.5, head=-3., lookx=.9, n1=8.)),
                  (.50, dict(tay('f', .296, .040), lean=8., bend=5., head=-5., n1=-30., n2=44.)),
                  (.64, dict(tay('f', .280, .012), lean=6.5, head=-3.)),
                  (1.02, dict(tay('f', .290, .024), lean=7.5)), (1.45, dict(tay('f', .284, .010), lean=6.5, head=-2., n1=-24.)),
                  (2.0, dict(tay('f', .150, -.12), lean=3., bend=3., head=0., hf='relax', lookx=.3, n1=2., n2=20.)), fade=.20)


# ================================================================ viết, khắc, thư từ
@asset('HC-MOT-031', 'Viết chữ, tay chạy theo dòng', era='ALL', who='HC-CHR-001', base='HC-MOT-006', basis='nhịp viết tay: nét ngắn, cuối dòng nhấc tay về đầu dòng')
def viet():
    keys, t = [(0., dict(nx=0., ny=0., n2=16., hn='hold', head=2., looky=-.35, lookx=-.10, lid=.88, shrug=0.))], .06
    for dong, chu in enumerate(((.24, .34, .20, .30), (.30, .20, .36, .22), (.22, .34, .26))):       # chữ dài chữ ngắn
        y = -.005 * dong
        for i, dai in enumerate(chu):
            x = -.030 + .0170 * (i + 1)
            keys += [(t + dai * .22, dict(ny=y + .008, nx=x - .013)), (t + dai * .48, dict(ny=y - .005, nx=x - .009)), (t + dai * .74, dict(ny=y + .007, nx=x - .004)),
                     (t + dai, dict(ny=y - .004, nx=x, n2=16 + 4. * (i % 2), lookx=-.12 + .11 * i, head=2. + .6 * i))]
            t += dai + .05
        if dong < 2:                            # nhấc bút, đưa về đầu dòng dưới, vai theo tay
            keys += [(t + .10, dict(ny=y + .026, nx=x + .004, shrug=.10)), (t + .34, dict(ny=y + .014, nx=-.032, lookx=-.14, head=1.5, shrug=0.)), (t + .40, dict(ny=y))]
            t += .42
    keys += [(t + .06, dict(ny=.012)), (t + .14, dict(ny=-.010)), (t + .24, dict(ny=.020, head=.5, lid=.95))]             # chấm câu, nhấc bút, liếc lại
    keys += [(t + .55, dict(lookx=-.1, looky=-.30)), (5., dict(nx=0., ny=0., n2=16., head=2., lookx=-.10, looky=-.35, lid=.88))]
    return cu_chi(5., *keys, fade=.18, add=True)


@asset('HC-MOT-032', 'Dừng bút, ngẩng lên nghĩ', era='ALL', who='HC-CHR-001', base='HC-MOT-006', basis='khi nhớ chữ, mắt rời giấy trước rồi đầu mới ngẩng')
def dung_but():
    return cu_chi(3.4, (0., dict(nx=0., ny=0., n1=6., n2=16., hn='hold', head=0., neck=6., bend=3., looky=0., lookx=0., brow=0., lid=1.)),
                  (.25, dict(looky=.7, lookx=.25, ny=.010)), (.75, dict(head=-21., neck=-5., bend=-5., ny=.052, nx=-.030, n1=12., n2=34., looky=.9, brow=.35)),
                  (1.35, dict(lookx=.55, head=-18., roll=.35)), (1.95, dict(lookx=-.15, looky=.75, head=-22., roll=.45, ny=.060)),
                  (2.45, dict(brow=.55, looky=.6, lid=1.08)), (2.80, dict(head=-3., neck=5., bend=2., ny=.024, nx=-.006, looky=.0, lookx=0., brow=.15, roll=.1, n1=6., n2=18.)),
                  (3.4, dict(head=0., neck=6., bend=3., ny=0., nx=0., roll=0., brow=0., lid=1., n2=16.)), fade=.20, add=True)


@asset('HC-MOT-033', 'Khắc thẻ tre, nhát ngắn lặp lại', era='ALL', who='HC-CHR-016', base='HC-MOT-006', hit=.42, basis='động tác cạo khắc chữ trên thẻ tre bằng dao nhỏ của người chép việc')
def khac():
    """Tay phải nhấc khỏi gối, đưa mũi dao đặt lên mép trên của thẻ (thẻ ở tay kia, đặt kênh fx=.232, fy=.335), đẩy từng nhát ngắn theo thớ."""
    X, Y = .132, .100                                               # từ chỗ tay nghỉ tới chỗ tì dao
    keys = [(0., dict(nx=X, ny=Y, n2=16., hn='hold', head=2., neck=7., bend=4., shrug=0., looky=-.45, lid=.92))]
    for i, t in enumerate((.30, .74, 1.24, 1.68)):                  # tì dao, đẩy nhát, bật dăm; sau hai nhát dừng ngó
        x = X + .004 * i
        keys += [(t, dict(nx=x - .012, ny=Y + .014, shrug=.16, bend=5.)), (t + .12, dict(nx=x - .014, ny=Y + .002, shrug=.34, bend=6.)),
                 (t + .28, dict(nx=x + .012, ny=Y - .014, shrug=.10, bend=7.5, n2=26., head=4., lid=.80)), (t + .36, dict(nx=x + .020, ny=Y + .024, shrug=.04, n2=18., head=2.5, lid=.92))]
    keys += [(1.18, dict(head=.5, bend=4.5, roll=.12)), (1.36, dict(roll=0.))]
    return cu_chi(2.4, *sorted(keys, key=lambda q: q[0]), (2.4, dict(nx=X, ny=Y, n2=16., shrug=0., bend=4., head=2.)), fade=.30, add=True)


@asset('HC-MOT-034', 'Đưa thẻ lên thổi bụi', era='ALL', who='HC-CHR-016', base='HC-MOT-006', basis='thổi mạt tre sau khi khắc: hít vào, chúm môi, phủi bằng ngón cái')
def thoi_bui():
    return cu_chi(2.6, (0., dict(tay('f', .110, -.150), hf='hold', head=4., neck=6., bend=6., breath=0., shrug=0., mouth=0., lid=1., looky=-.4, brow=0., smile=0.)),
                  (.50, dict(tay('f', .118, .030), head=2., neck=8., bend=4., looky=-.45, breath=.4, shrug=.15)),
                  (.80, dict(tay('f', .120, .040), head=-4., neck=4., bend=0., breath=1.2, shrug=.55, lid=.95)),
                  (.98, dict(tay('f', .120, .046), head=5., neck=11., bend=6., breath=.3, shrug=.05, mouth=.24, smile=-1., lid=.50, brow=-.25)),
                  (1.45, dict(tay('f', .126, .038), head=7., bend=8., breath=-.8, shrug=-.25, mouth=.20, smile=-1., lid=.55)),
                  (1.62, dict(mouth=0., smile=0., brow=.2, lid=1.05)), (2.05, dict(tay('f', .132, .010), head=0., roll=.35, bend=5., breath=0., shrug=0., looky=-.35)),
                  (2.6, dict(tay('f', .110, -.140), head=3., roll=0., bend=6., brow=0., lid=1.)), fade=.34)


@asset('HC-MOT-035', 'Gấp thư, cất vào ngực áo', era='ALL', who='HC-CHR-007', base='HC-MOT-006', hit=.30, cat=2.45, basis='gấp đôi, gấp tư, miết nếp rồi luồn vào trong vạt áo, đặt tay ngoài ngực một nhịp')
def gap_thu():
    return cu_chi(4.6, (0., dict(tay('n', .165, -.150), **tay('f', .115, -.140), hn='hold', hf='hold', head=8., neck=8., bend=10., lean=6., looky=-.65, lookx=.1, shrug=0.)),
                  (.30, dict(tay('n', .200, -.105), **tay('f', .105, -.100))), (.78, dict(tay('n', .150, -.085), **tay('f', .085, -.105), head=9.)),       # gấp đôi
                  (.86, dict(hn='flat')), (1.06, dict(tay('n', .190, -.095), **tay('f', .085, -.108), shrug=.12)), (1.18, dict(tay('n', .185, -.080), hn='hold', shrug=0.)),       # miết nếp
                  (1.56, dict(tay('n', .138, -.080), **tay('f', .080, -.102), head=10.)), (1.62, dict(hn='flat')), (1.84, dict(tay('n', .180, -.095), shrug=.12)),     # gấp tư, miết
                  (2.10, dict(tay('n', .165, -.150), **tay('f', .085, -.050), hn='relax', head=6., looky=-.5, shrug=.1)),
                  (2.45, dict(f1=34., f2=214., fk=0., fw=0., lean=4., bend=8., head=7., shrug=.28)), (2.80, dict(dict(f1=30., f2=216., fk=0., fw=0.), **tay('n', .115, -.120), shrug=.1)),        # luồn vào vạt
                  (3.10, dict(tay('n', .072, -.070, co=.22), hn='flat', head=4., lid=.6, looky=-.3)), (3.22, dict(tay('n', .076, -.080, co=.22))), (3.36, dict(tay('n', .072, -.070, co=.22))),   # vỗ nhẹ ngoài ngực
                  (3.95, dict(tay('n', .073, -.071, co=.22), f1=4., f2=62., breath=.9, head=1., lid=.9, looky=-.05, lean=3., bend=5.)),
                  (4.6, dict(tay('n', .120, -.170), **tay('f', .110, -.170), hn='relax', hf='relax', breath=0., lid=1.)), fade=.34)


@asset('HC-MOT-036', 'Mở thư, nâng lên đọc', era='ALL', who='HC-CHR-001', base='HC-MOT-006', hit=.45, basis='mở hai nếp, đưa ra xa cho rõ, mắt chạy theo dòng')
def mo_thu():
    doc = []
    for i in range(3):                          # ba dòng: mắt lướt chậm rồi nhảy về, đầu theo rất nhẹ
        doc += [(1.95 + i * .85, dict(lookx=-.05, looky=-.20 - .10 * i, head=4. + i)), (2.62 + i * .85, dict(lookx=.62, head=5. + i))]
    return cu_chi(5.8, (0., dict(tay('n', .170, -.140), **tay('f', .110, -.130), hn='hold', hf='hold', head=8., neck=8., bend=10., lean=7., looky=-.6, lookx=.2, lid=1., brow=0.)),
                  (.45, dict(tay('n', .165, -.125), **tay('f', .110, -.110))), (.80, dict(tay('n', .180, -.115), **tay('f', .175, -.150), head=7.)),        # mở nếp một
                  (1.00, dict(tay('f', .130, -.105))), (1.30, dict(tay('n', .205, -.075), **tay('f', .195, -.125), head=5.)),                                 # mở nếp hai
                  (1.70, dict(tay('n', .232, -.020), **tay('f', .180, -.075), head=3., neck=5., bend=5., lean=3., brow=.2)), (1.88, dict(tay('n', .225, -.032), **tay('f', .175, -.085), lid=1.05)),
                  *doc, (4.55, dict(tay('n', .222, -.036), **tay('f', .172, -.088), brow=.5, lid=1.12)), (4.95, dict(tay('n', .200, -.080), **tay('f', .160, -.120), head=1., lookx=.35, looky=.05, brow=.25)),
                  (5.8, dict(tay('n', .170, -.140), **tay('f', .130, -.150), head=6., looky=-.35, lookx=.1, brow=0., lid=1., lean=7., bend=10.)), fade=.36)


# ================================================================ đầu, vai, hơi thở
@asset('HC-MOT-037', 'Lắc đầu chậm', era='ALL', who='HC-CHR-017', base='HC-MOT-010', basis='lắc đầu buồn hoặc từ chối nhẹ: biên độ nhỏ dần')
def lac_dau():
    return cu_chi(2.5, (0., dict(yaw=.36, roll=0., head=0., neck=6., lid=1., looky=0., shrug=0.)), (.32, dict(yaw=.70, roll=-.22, neck=8., head=3., lid=.72, looky=-.25, shrug=-.2)),
                  (.86, dict(yaw=.02, roll=.26, head=4.)), (1.38, dict(yaw=.60, roll=-.18, head=5., lid=.62)), (1.84, dict(yaw=.16, roll=.12, head=4., lid=.78)),
                  (2.5, dict(yaw=.36, roll=0., head=0., neck=6., lid=1., looky=0., shrug=0.)), fade=.16, add=True)


@asset('HC-MOT-038', 'Gật đầu, mắt nhắm một nhịp', era='ALL', who='HC-CHR-003', base='HC-MOT-010', basis='gật thừa nhận: nhấc cằm lấy đà, hạ xuống, nhắm mắt, ngẩng lại chậm')
def gat_dau():
    return cu_chi(1.9, (0., dict(head=0., neck=6., bend=3., lid=1., brow=0.)), (.18, dict(head=-5., neck=3., brow=.15)), (.48, dict(head=14., neck=13., bend=6., lid=.05)),
                  (.86, dict(head=12., neck=12., lid=0.)), (1.02, dict(lid=.10)), (1.24, dict(head=1., neck=6.5, bend=3.5, lid=1.)), (1.44, dict(head=4., neck=8.)),
                  (1.9, dict(head=0., neck=6., bend=3., brow=0.)), fade=.10, add=True)


@asset('HC-MOT-039', 'Ngẩng nhìn lên cao', era='ALL', who='HC-CHR-033', base='HC-MOT-010', basis='mắt đi trước, đầu theo, ngực mở ra sau cùng')
def ngang_nhin():
    return cu_chi(3., (0., dict(head=0., neck=6., bend=3., lean=2., looky=0., brow=0., mouth=0., lid=1.)), (.20, dict(looky=.9, lid=1.12)),
                  (.62, dict(head=-21., neck=-5., bend=-3., lean=-1., brow=.55, mouth=.10)), (.82, dict(head=-18.5, neck=-4.)), (1.35, dict(lookx=.35, mouth=.16, bend=-4.5, lean=-2.)),
                  (1.95, dict(lookx=-.10, head=-20.)), (2.35, dict(head=-19., looky=.85, lid=1.05)), (2.75, dict(looky=.1, head=-4., mouth=.03)),
                  (3., dict(head=0., neck=6., bend=3., lean=2., looky=0., lookx=0., brow=0., mouth=0., lid=1.)), fade=.14, add=True)


@asset('HC-MOT-040', 'Ngoái đầu lại phía sau', era='ALL', who='HC-CHR-018', base='HC-MOT-010', basis='mắt liếc trước, cằm quay qua vai, thân xoay sau cùng')
def ngoai_dau():
    return cu_chi(2.6, (0., dict(yaw=.36, lookx=0., head=0., lean=2., bend=3., roll=0., rx=0., shrug=0.)), (.16, dict(lookx=-1., lid=1.05)), (.34, dict(yaw=.10, head=3.)),
                  (.62, dict(yaw=-.80, head=-2., lean=-4., bend=-1., roll=-.25, rx=-.014, shrug=.35, lookx=.55)), (.82, dict(yaw=-.74, lean=-3., lookx=.35)),
                  (1.35, dict(lookx=.70, looky=.10, head=0.)), (1.80, dict(yaw=-.77, lookx=.30, looky=-.10)), (1.98, dict(lookx=-.5, yaw=-.62)),
                  (2.30, dict(yaw=.30, head=3., lean=1., roll=.05, rx=0., shrug=.05)), (2.6, dict(yaw=.36, head=0., lean=2., bend=3., lookx=0., looky=0., roll=0., shrug=0.)), fade=.12)


@asset('HC-MOT-041', 'Thở dài, vai hạ', era='ALL', who='HC-CHR-019', base='HC-MOT-002', basis='hít sâu nâng vai rồi thả rơi, đầu chùng theo sau vai')
def tho_dai():
    return cu_chi(3.2, (0., dict(breath=0., shrug=0., bend=3., neck=6., head=0., lid=1., mouth=0., looky=0., sad=0., ry=0.)),
                  (.75, dict(breath=1.9, shrug=.95, bend=-4., head=-5., neck=4., lid=.90, looky=.15)), (.92, dict(breath=2., shrug=1.)),
                  (1.38, dict(breath=-.8, shrug=-.95, bend=11., head=3., mouth=.34, lid=.55, ry=-.010)), (1.68, dict(neck=12., head=11., breath=-1.2, mouth=.24, looky=-.5, sad=.45, shrug=-.80)),
                  (2.35, dict(shrug=-.70, bend=9., head=9., mouth=.05, breath=-.6, lid=.62)), (3.2, dict(breath=0., shrug=0., bend=3., neck=6., head=0., lid=1., mouth=0., looky=0., sad=0., ry=0.)), fade=.18, add=True)


@asset('HC-MOT-042', 'Đưa ngón tay lên môi xin im lặng', era='ALL', who='HC-CHR-031', base='HC-MOT-010', basis='cử chỉ xin im lặng: ngón trỏ dựng trước môi, cổ rụt, mắt đảo nghe ngóng')
def suyt():
    return cu_chi(2.5, (0., dict(tay('n', .090, -.080, co=.30), hn='point', shrug=.1, lean=2., bend=4., head=0., lid=1.)),
                  (.32, dict(tay('n', .122, .036, co=.40), shrug=.55, lean=6., bend=8., head=3., lid=1.12, brow=.35, mouth=.08, smile=-.7, lookx=.4)),
                  (.46, dict(tay('n', .119, .026, co=.40), shrug=.45)), (.95, dict(lookx=-.65, head=1.)), (1.40, dict(lookx=.75, head=4., lean=7.)),
                  (1.85, dict(tay('n', .119, .028, co=.40), lookx=.3, shrug=.45, brow=.3, smile=-.6)),
                  (2.5, dict(tay('n', .090, -.150, co=.10), hn='relax', shrug=.1, lean=3., bend=4., head=0., lid=1., brow=0., mouth=0., smile=0., lookx=.1)), fade=.24)


@asset('HC-MOT-043', 'Đặt tay lên vai người bên cạnh', era='ALL', who='HC-CHR-017', base='HC-MOT-010', hit=.95, basis='an ủi: bước nửa bước, tay đặt nhẹ, vỗ hai cái, giữ lại một nhịp')
def dat_tay_vai():
    xa, cao = .530, .665
    return cu_chi(3.6, (0., dict(fx=.17, fy=.46, fw=1., hf='relax', lean=2., bend=3., head=0., rx=0., lfx=.055, lfy=0., tfp=0., n1=4., n2=16.)),
                  (.22, dict(lean=1., rx=-.008, head=-2., lfy=.004)), (.42, dict(fx=.34, fy=.66, lfx=.12, lfy=.034, tfp=-8., rx=.030, hf='flat')),
                  (.62, dict(fx=xa - .06, fy=cao + .055, lfx=.200, lfy=0., tfp=0., rx=.082, lean=5.5, bend=3., n1=-12., n2=24.)),
                  (.95, dict(fx=xa, fy=cao, rx=.092, lean=6., bend=3., head=1., roll=.15)), (1.28, dict(fx=xa - .006, fy=cao + .026)), (1.42, dict(fx=xa, fy=cao)),
                  (1.60, dict(fx=xa - .005, fy=cao + .020)), (1.74, dict(fx=xa, fy=cao, head=2., roll=.26)), (2.70, dict(fx=xa - .002, fy=cao - .004, rx=.088, lean=5.5, head=1.5, roll=.22, lfx=.200, lfy=0.)),
                  (3.05, dict(fx=.34, fy=.62, lfx=.12, lfy=.028, rx=.035, lean=4., hf='relax')), (3.28, dict(lfx=.055, lfy=0., rx=.004, roll=0.)),
                  (3.6, dict(fx=.17, fy=.46, rx=0., lean=2., bend=3., head=0., n1=4., n2=16.)), fade=.30)


@asset('HC-MOT-044', 'Cúi chào, hai tay chắp trước', era='ALL', who='HC-CHR-016', base='HC-MOT-010', basis='lễ chào cúi người: chắp tay trước, gập lưng, dừng rồi thẳng dậy')
def cui_chao():
    return cu_chi(2.7, (0., dict(tay('n', .165, -.060), **tay('f', .070, -.060), hn='fist', hf='fist', lean=2., bend=3., neck=6., head=0., looky=0., lid=1., rx=0.)),
                  (.38, dict(tay('n', .172, -.030), **tay('f', .078, -.030), lean=0., head=2., looky=-.2)),
                  (.98, dict(tay('n', .196, -.108), **tay('f', .104, -.098), lean=20., bend=26., neck=16., head=9., looky=-.9, lid=.42, rx=-.040)),
                  (1.42, dict(lean=21., bend=27., head=10., lid=.35)), (2.02, dict(tay('n', .168, -.050), **tay('f', .074, -.050), lean=3., bend=5., neck=7., head=3., looky=-.1, lid=.95, rx=0.)),
                  (2.7, dict(tay('n', .13, -.12), **tay('f', .04, -.12), hn='relax', hf='relax', lean=2., bend=3., neck=6., head=0., looky=0., lid=1.)), fade=.32)


@asset('HC-MOT-045', 'Quệt mắt bằng cổ tay', era='ALL', who='HC-CHR-002', base='HC-MOT-001', basis='giấu nước mắt: cúi vào cổ tay, quệt một đường ra thái dương, hít mũi')
def quet_mat():
    return cu_chi(2.6, (0., dict(tay('n', .090, -.080, co=.30), hn='fist', head=6., neck=9., bend=8., lid=.8, shrug=.1, looky=-.4)),
                  (.42, dict(tay('n', .118, .118, co=.46), head=13., neck=12., bend=10., lid=.05, shrug=.55, sad=.4)),
                  (.80, dict(tay('n', .080, .128, co=.46), head=10., yaw=.46, roll=-.15)), (1.02, dict(tay('n', .112, .112, co=.46), yaw=.34, roll=0.)),
                  (1.38, dict(tay('n', .066, .122, co=.46), head=8., yaw=.44)), (1.62, dict(tay('n', .078, .020, co=.35), lid=.75, shrug=.35, breath=.2)),
                  (1.78, dict(breath=1.3, shrug=.7, head=-1.)), (2.02, dict(breath=.2, shrug=.1, head=4., lid=.9)), (2.6, dict(tay('n', .060, -.180, co=.05), hn='relax', head=4., bend=6., lid=1., sad=.1, shrug=0., yaw=.36, breath=0., looky=-.2)), fade=.28)


# ================================================================ làm việc, nghe máy, giật mình
@asset('HC-MOT-046', 'Gõ nhịp bằng ngón tay', era='ALL', who='HC-CHR-034', base='HC-MOT-005', basis='gõ bàn theo nhịp ngắn ngắn dài, đầu nhịp theo nhẹ')
def go_nhip():
    keys = [(0., dict(ny=.004, n1=6., n2=16., hn='point', head=0., lookx=0.))]
    for o in (0., 1.36):
        for t, manh in ((.22, .8), (.48, .8), (.74, 1.2)):
            keys += [(o + t - .10, dict(ny=.032 * manh, n2=16. + 13 * manh)), (o + t, dict(ny=-.006, n2=15., head=1.4 * manh)), (o + t + .10, dict(ny=.004, head=0.))]
    keys += [(1.15, dict(lookx=.35, roll=.12)), (2.55, dict(ny=.004, lookx=.1, roll=.05)), (2.8, dict(ny=0., n2=16., lookx=0., roll=0.))]
    return cu_chi(2.8, *sorted(keys, key=lambda q: q[0]), fade=.12, add=True)


@asset('HC-MOT-047', 'Nhấc ống nghe rồi áp tai', era='ALL', who='HC-CHR-034', base='HC-MOT-016', hit=.70, basis='với tay nhấc ống nghe máy gắn vách, đưa vòng lên tai, nghiêng đầu nghe')
def nghe_may():
    # tay đặt theo mốc của nền 013 (nx .022, ny .800, nk .36) để nối thẳng sang tư thế nghe
    return cu_chi(2.8, (0., dict(nx=.16, ny=.52, nw=1., nk=0., hn='relax', lean=2., bend=4., head=0., roll=0., rx=0., lookx=.5, looky=.15, lfx=.055, lfy=0., shrug=0.)),
                  (.18, dict(lookx=.7, looky=.25)), (.30, dict(nx=.26, ny=.72, hn='open', lfx=.10, lfy=.026)), (.50, dict(nx=.355, ny=.870, lean=9., bend=4., rx=.055, head=-3., lfx=.140, lfy=0., shrug=.2)),
                  (.70, dict(nx=.365, ny=.855, lean=10., rx=.060)), (.72, dict(hn='hold')), (.92, dict(nx=.335, ny=.885, lean=8., looky=.2)),
                  (1.22, dict(nx=.200, ny=.800, nk=.15, lean=5., bend=6., rx=.030, head=3., lookx=.3, looky=0.)), (1.55, dict(nx=.030, ny=.806, nk=.36, lean=5., bend=8., head=9., roll=-.32, rx=.006, shrug=.22, lfx=.140, lfy=0.)),
                  (1.75, dict(nx=.022, ny=.797, roll=-.18, shrug=.05, lfx=.10, lfy=.012)), (1.95, dict(ny=.800, head=8., roll=-.2, lookx=.45, looky=.1, lfx=.040, lfy=0., rx=.006, shrug=0.)),
                  (2.8, dict(nx=.022, ny=.800, nk=.36, lean=5., bend=8., head=8., roll=-.2, lookx=.1, looky=-.15)), fade=.24)


@asset('HC-MOT-048', 'Giật mình, rụt vai', era='ALL', who='HC-CHR-037', base='HC-MOT-010', basis='phản xạ giật mình: chớp mắt, rụt cổ, tay co lên, rồi mới trợn mắt nhìn')
def giat_minh():
    return cu_chi(1.9, (0., dict(tay('n', .075, -.070), **tay('f', .060, -.050), hn='open', hf='open', shrug=1., lean=-6., bend=9., neck=-2., head=6., lid=.1, brow=.2, rx=-.020, ry=-.012, mouth=.15)),
                  (.13, dict(tay('n', .095, -.020), **tay('f', .095, .005), shrug=1.25, lean=-9., lid=.1, ry=-.020)), (.24, dict(lid=1.35, brow=.9, mouth=.34, head=1.)),
                  (.40, dict(tay('n', .085, -.045), **tay('f', .080, -.025), shrug=1.0, lean=-7., ry=-.014)), (.80, dict(lookx=.6, shrug=.85, lid=1.25)), (1.12, dict(lookx=-.3, brow=.6, mouth=.2)),
                  (1.45, dict(tay('n', .080, -.110), **tay('f', .070, -.100), shrug=.3, lean=-2., bend=5., neck=4., lid=1.05, breath=.8, mouth=.12)),
                  (1.9, dict(tay('n', .070, -.180), **tay('f', .060, -.180), hn='relax', hf='relax', shrug=0., lean=2., bend=3., neck=6., head=0., lid=1., brow=0., mouth=0., rx=0., ry=0., lookx=0., breath=0.)), fade=.07)


@asset('HC-MOT-049', 'Gạt miệng đấu thóc', era='ALL', who='HC-CHR-016', base='HC-MOT-010', basis='đong thóc bằng đấu: tay ôm đấu, tay kia cầm que gạt ngang miệng cho phẳng, gõ nhẹ')
def gat_dau_thoc():
    giu = tay('f', .105, -.165)
    return cu_chi(3.2, (0., dict(tay('n', .100, -.080), **giu, hn='hold', hf='flat', lean=5., bend=9., neck=9., head=9., looky=-.75, lookx=.2)),
                  (.42, dict(tay('n', .085, -.100), lean=4., shrug=.15)), (.62, dict(tay('n', .092, -.122), shrug=.05)),
                  (1.30, dict(tay('n', .268, -.112), lean=8., bend=11., lookx=.6, head=8.)), (1.48, dict(tay('n', .276, -.060))),
                  (1.80, dict(tay('n', .175, -.075), lean=5., bend=9., lookx=.3)), (1.93, dict(tay('n', .180, -.108), ry=-.004)), (2.04, dict(tay('n', .175, -.080), ry=0.)), (2.17, dict(tay('n', .180, -.108))),
                  (2.45, dict(tay('n', .150, -.060), head=11., roll=.25, lean=6.)), (3.2, dict(tay('n', .110, -.120), head=4., roll=0., lean=3., bend=5., looky=-.2, lookx=0.)), fade=.32)


@asset('HC-MOT-050', 'Đóng dấu xuống bàn', era='ALL', who='HC-CHR-005', base='HC-MOT-005', hit=.75, basis='đóng dấu giấy tờ: chấm hộp mực, nhấc cao, dồn vai ấn xuống, lăn nhẹ mặt dấu rồi nhấc')
def dong_dau():
    return cu_chi(2.2, (0., dict(nx=0., ny=0., n1=6., n2=16., hn='fist', lean=2., bend=3., shrug=0., head=0., looky=-.35, lookx=0., lid=1.)),
                  (.14, dict(nx=.040, ny=.034, lookx=.3)), (.26, dict(nx=.050, ny=.006, shrug=-.10)), (.32, dict(nx=.050, ny=.008)),                  # chấm mực
                  (.56, dict(nx=-.022, ny=.128, n1=26., n2=70., shrug=.55, lean=-2., bend=0., head=-2., lookx=0.)), (.63, dict(nx=-.024, ny=.134, shrug=.60)),   # lấy đà
                  (.75, dict(nx=.004, ny=.004, n1=20., n2=20., shrug=-.25, lean=7., bend=8., head=6., ry=-.004)), (.84, dict(ny=.001, shrug=-.35, lean=7.5, lid=.78)),   # chạm bàn
                  (.92, dict(nx=.010, roll=.12)), (1.00, dict(nx=.000, roll=-.06)), (1.18, dict(ny=.062, nx=-.012, lean=3., bend=4., shrug=.15, head=2., roll=0., ry=0., lid=1.)),
                  (1.55, dict(ny=.050, nx=.010, looky=-.45, head=3.)), (2.2, dict(nx=0., ny=0., n1=6., n2=16., lean=2., bend=3., shrug=0., head=0., looky=-.2)), fade=.13, add=True)

