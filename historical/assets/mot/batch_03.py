"""Chuyển động lõi 051–064: 14 nét mặt giữ, đọc được ở cỡ cận và trung cận.

Cách dùng cho đạo diễn:
- Nét mặt cộng lên tư thế nền và cử chỉ, vào mượt .45 giây rồi giữ tới khi có nét mặt khác; `amp` .5–1.2 để nhẹ hay mạnh hơn.
- Mỗi nét có nhịp riêng trong một hai giây đầu (chớp mắt, nén, rung) rồi đứng yên; 053 và 055 có diễn tiến nên đừng bật quá sớm.
- 055 chỉ ngấn nước, không rơi. Muốn rơi một giọt thì gọi thêm (giây, KEY, 'set', {'tear': .9}).
- Lệnh 'look' ghi đè hướng mắt của nét mặt, mày, mí và miệng vẫn giữ.
"""
from ...core.registry import asset


def mat(dur, *keys):
    return dict(kind='face', dur=dur, loop=False, keys=list(keys))


@asset('HC-MOT-051', 'Bình thản', era='ALL', who='HC-CHR-016', base='HC-MOT-010', basis='cơ mặt nghỉ, mí hạ nhẹ, thở đều')
def binh_than():
    return mat(1.6, (0., dict(lid=.88, brow=.04, smile=.10, mouth=0., head=1., shrug=-.12, sad=0.)), (.8, dict(lid=.84, breath=.5)), (1.6, dict(lid=.86, breath=0.)))


@asset('HC-MOT-052', 'Cười nhẹ', era='ALL', who='HC-CHR-001', base='HC-MOT-010', basis='khóe môi nhấc trước, mắt hơi khép theo sau')
def cuoi_nhe():
    return mat(1.2, (0., dict(smile=.30, lid=1., brow=.10, head=0., roll=0.)), (.40, dict(smile=.74, brow=.24, head=-2.5, roll=.14)), (.70, dict(lid=.80)), (1.2, dict(smile=.66, lid=.82, brow=.18, head=-1.5, roll=.12)))


@asset('HC-MOT-053', 'Cười rồi tắt dần', era='ALL', who='HC-CHR-002', base='HC-MOT-010', basis='nụ cười tắt ở mắt trước, khóe môi rơi sau cùng')
def cuoi_tat():
    return mat(3.2, (0., dict(smile=.9, mouth=.16, lid=.84, brow=.35, sad=0., head=-3., looky=0., shrug=.10)), (.75, dict(smile=.95, mouth=.10)), (1.25, dict(lid=.98, brow=.10, mouth=0., sad=.15)),
               (1.9, dict(smile=.34, head=1., sad=.40, looky=-.15, shrug=0.)), (2.6, dict(smile=-.20, lid=.66, brow=-.08, sad=.80, looky=-.72, head=7., shrug=-.32)), (3.2, dict(smile=-.28, lid=.60)))


@asset('HC-MOT-054', 'Buồn nén lại', era='ALL', who='HC-CHR-001', base='HC-MOT-010', basis='môi mím ngang, đầu mày nhấc, mắt tránh xuống')
def buon_nen():
    return mat(2.2, (0., dict(sad=.55, brow=-.05, smile=-.15, lid=.80, looky=-.30, lookx=.1, head=4., neck=8., shrug=-.20, mouth=0., breath=0.)), (.6, dict(sad=1., lid=.58, looky=-.80, lookx=.30, head=10., neck=10.)),
               (1.1, dict(smile=-.48, breath=.9, shrug=.10)), (1.6, dict(smile=-.34, breath=-.3, shrug=-.42)), (2.2, dict(sad=.95, lid=.56, head=9.5, breath=0.)))


@asset('HC-MOT-055', 'Sắp khóc, mắt ngấn nước', era='ALL', who='HC-CHR-017', base='HC-MOT-010', basis='đầu mày kéo cao, môi run, mắt mở to giữ nước')
def sap_khoc():
    return mat(2.4, (0., dict(sad=.7, brow=.10, lid=1., tear=.12, smile=-.35, mouth=0., head=0., looky=.05, shrug=.10)), (.45, dict(tear=.34, sad=1., brow=.30, head=-2.)), (.80, dict(smile=-.72, mouth=.05)),
               (.98, dict(smile=-.50, mouth=.0)), (1.16, dict(smile=-.78, mouth=.05, shrug=.32)), (1.36, dict(smile=-.56, mouth=0.)), (1.60, dict(tear=.52, lid=.93, smile=-.72)), (2.4, dict(smile=-.64, lid=.97, shrug=.18, head=-1.)))


@asset('HC-MOT-056', 'Lo lắng', era='ALL', who='HC-CHR-037', base='HC-MOT-010', basis='mắt đảo tìm, vai co, môi mím lệch')
def lo_lang():
    return mat(2.6, (0., dict(sad=.60, brow=.05, lid=1.10, smile=-.25, lookx=0., head=2., shrug=.40, bend=5., wry=0., mouth=0.)), (.35, dict(lookx=.55, sad=.85)), (.95, dict(lookx=-.60, head=3., yaw=.24, wry=-.12)), (1.55, dict(lookx=.40, smile=-.42, yaw=.40, wry=.10)),
               (2.1, dict(lookx=.05, looky=-.12, shrug=.48)), (2.6, dict(lookx=.12, looky=0., sad=.80, yaw=.36, wry=0.)))


@asset('HC-MOT-057', 'Sợ', era='ALL', who='HC-CHR-033', base='HC-MOT-010', basis='mắt mở hết, mày nhấc và chụm, miệng hé, cổ rụt')
def so():
    return mat(1.8, (0., dict(lid=1.30, brow=.55, sad=.75, mouth=.18, smile=-.45, shrug=.75, lean=-1.5, bend=6., head=0., neck=3., lookx=0.)), (.22, dict(lid=1.35, mouth=.30, shrug=1.05, lean=-4.)), (.50, dict(mouth=.20, breath=1.2)),
               (.80, dict(breath=.2, mouth=.26)), (1.10, dict(breath=1.1, mouth=.20)), (1.45, dict(breath=.2)), (1.8, dict(lid=1.30, mouth=.22, shrug=.95, breath=.5)))


@asset('HC-MOT-058', 'Giận mà nén', era='ALL', who='HC-CHR-020', base='HC-MOT-010', basis='mày hạ, mí dưới căng, môi mím chặt, thở mạnh bằng mũi')
def gian_nen():
    return mat(2.2, (0., dict(brow=-.45, lid=.82, smile=-.22, mouth=0., head=2., shrug=.10, neck=7., breath=0., sad=0.)), (.35, dict(brow=-.80, lid=.60, smile=-.34, head=6.)), (.90, dict(breath=1.3, shrug=.42)),
               (1.45, dict(breath=-.4, shrug=.06, smile=-.50)), (2.2, dict(breath=.1, brow=-.74, lid=.62, shrug=.15)))


@asset('HC-MOT-059', 'Ngạc nhiên', era='ALL', who='HC-CHR-002', base='HC-MOT-010', basis='mày bật lên trước, miệng mở tròn sau, đầu ngả lại')
def ngac_nhien():
    return mat(1.4, (0., dict(brow=.8, lid=1.22, mouth=.06, head=0., lean=2., shrug=.2, smile=.1)), (.16, dict(brow=1.10, lid=1.35, lean=-1.)), (.32, dict(mouth=.74, head=-5., shrug=.45)), (.70, dict(mouth=.56, head=-3.5)),
               (1.4, dict(brow=.95, lid=1.26, mouth=.48, shrug=.20, lean=.5, head=-3.)))


@asset('HC-MOT-060', 'Mệt, mí nặng', era='ALL', who='HC-CHR-003', base='HC-MOT-001', basis='mí sụp rồi cố nhấc, đầu chùng, hơi thở ra dài')
def met():
    return mat(3., (0., dict(lid=.56, brow=-.10, sad=.22, smile=-.16, mouth=0., head=5., neck=9., shrug=-.45, bend=6., looky=-.30, roll=0.)), (.7, dict(lid=.26, head=10., neck=11.)), (1.05, dict(lid=.15, head=11.)), (1.35, dict(lid=.50, brow=.15, head=6.)),
               (1.9, dict(lid=.38, brow=-.06, mouth=.10, breath=-.8, roll=.25)), (2.4, dict(mouth=0.)), (3., dict(lid=.34, head=9., neck=10.5, breath=0., roll=.28)))


@asset('HC-MOT-061', 'Nghi ngờ, một bên mày nhướn', era='ALL', who='HC-CHR-005', base='HC-MOT-010', basis='một mày nhướn một mày hạ, mắt liếc ngang, miệng lệch')
def nghi_ngo():
    return mat(1.6, (0., dict(wry=.45, lid=.90, lookx=.10, roll=0., head=0., smile=-.08, brow=0.)), (.40, dict(wry=1.05, lid=.76, lookx=.52, roll=-.42, head=-3.)), (.85, dict(smile=-.20, lean=0.)), (1.6, dict(wry=.95, lid=.74, lookx=.46, roll=-.36, head=-2.5)))


@asset('HC-MOT-062', 'Dịu dàng', era='ALL', who='HC-CHR-007', base='HC-MOT-010', basis='đầu nghiêng, mí hạ mềm, đầu mày nhấc nhẹ, khóe môi cong')
def diu_dang():
    return mat(1.9, (0., dict(smile=.20, sad=.15, lid=.90, roll=0., head=1., looky=0., shrug=-.12, brow=.06)), (.70, dict(smile=.52, sad=.45, lid=.60, roll=.95, head=4., looky=-.20)), (1.30, dict(breath=.7, lid=.56)), (1.9, dict(smile=.50, lid=.60, roll=.88, breath=0.)))


@asset('HC-MOT-063', 'Quyết tâm', era='ALL', who='HC-CHR-016', base='HC-MOT-010', basis='cằm nâng, mày hạ thẳng, mắt mở vững nhìn thẳng, môi khép chắc')
def quyet_tam():
    return mat(1.7, (0., dict(brow=-.20, lid=.86, smile=.02, head=2., bend=3., shrug=0., breath=0., lean=2.)), (.30, dict(lid=.45, head=5.)), (.62, dict(brow=-.50, lid=.98, head=-5., bend=-2., breath=1.3, shrug=.12, lean=3.5)),
               (1.05, dict(smile=.16, breath=.3, shrug=-.15)), (1.7, dict(brow=-.46, lid=.96, head=-4.5, bend=-1.5, breath=.2)))


@asset('HC-MOT-064', 'Lắng nghe chăm chú', era='ALL', who='HC-CHR-034', base='HC-MOT-010', basis='nghiêng tai về phía tiếng, mắt ngừng đảo, môi hé nhẹ')
def lang_nghe():
    return mat(2.4, (0., dict(brow=.18, lid=1.04, head=0., roll=0., lean=2., yaw=.36, lookx=.1, looky=0., mouth=0., bend=3.)), (.55, dict(brow=.45, lid=1.10, roll=-1.00, lean=6., bend=5., yaw=.48, lookx=-.30, looky=.18, mouth=.075)),
               (1.4, dict(head=2., lid=1., brow=.36)), (1.55, dict(head=4.5)), (1.80, dict(head=1.)), (2.4, dict(roll=-.92, brow=.40, lid=1.06)))
