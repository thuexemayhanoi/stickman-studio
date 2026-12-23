"""Chuyển động 215–240: cử chỉ ánh sáng và cửa nẻo, cười và khóc cả thân, rồi mười sáu nét mặt CÓ DIỄN TIẾN.

Cách dùng cho đạo diễn (số đo theo H, gốc ở đất giữa hai chân):
- 215 cửa đóng về phía x = -.10 sau lưng, mép cửa chạm ở `dong`; từ đó tới hết clip lưng tựa cửa | 216 vật soi ở (.215, .945) | 217 đèn treo ở (.33, .80), nền lặp, mặt người được soi ở x = .55
  218 quẹt ở `quet`, lửa cháy trong lòng tay (.235, .640) | 219 tay chìa tới (.36, .60) giây `chia`, rụt về ở `rut` | 220 bánh gãy ở `be`, nửa to đưa sang (.37, .58)
  221 chân trượt tới x = .33 rồi kéo về | 222 xà nhà cao .97, đầu chạm ở `cham`.
- 228 và 237 dùng các kênh mặt press, puff, crinkle, wink (rig.py): đạo diễn đặt lẻ được bằng `set`, ví dụ {'puff': .8} cho má phồng.
- Mặt 225–240 giữ nguyên nét cuối tới khi có nét mặt khác. Dài 2.4–4.6 giây: chừa đủ hơi cho nửa sau, đừng cắt ở giữa vì cú lật nằm ở cuối.
  Mốc đổi: 225 hiểu ở 1.3, nước mắt ở 2.4 | 226 lật từ cười sang khóc ở 2.2 | 230 hối ở 1.2 | 233 xẹp ở 1.7 | 236 giật mình ở 2.5 | 239 mềm ở 1.9.
"""
from ...core.registry import asset
from .kit_dien import BUONG, F, Fv, N, Nv, buoc, chan, cu, k, lap, mat, run

DUNG = dict(rx=0., ry=0., lean=2, bend=4, neck=6, head=0, yaw=.38, lookx=.5, looky=0, lid=1, brow=0, wry=0, sad=0, smile=0, mouth=0, roll=0, shrug=0, breath=0)


@asset('HC-MOT-215', 'Khép cửa, tựa vào cửa', era='ALL', who='HC-CHR-016', base='HC-MOT-010', dong=1.15, truot=3.2,
       basis='về tới nơi an toàn, hoặc vừa giấu ai: ngó ra lần cuối, đẩy cửa sau lưng, áp cả lưng vào, thở bật ra, đầu ngửa tựa, gối chùng xuống')
def khep_cua():
    return cu(5.6, k(0, DUNG, BUONG, chan((-.05,), (.055,)), nb=-1, fb=-1), k(.35, N(-.235, .560, h='flat'), yaw=-.55, lookx=-.9, lid=1.2, brow=.4), k(.80, N(-.250, .570), F(-.140, .520, h='flat'), breath=1.2, shrug=.6, lean=-2),
              k(1.15, N(-.120, .470, h='flat'), F(-.060, .470, h='flat'), chan((.030,), (.090,)), rx=-.020, lean=-9, bend=0, neck=2, head=-3, yaw=.20, lookx=.3), k(1.28, lean=-7, shrug=1.), k(1.55, breath=1.5, lid=1.3, lookx=-.6), k(2.0, lookx=.4),
              k(2.35, breath=-1.4, mouth=.2, shrug=-.3, lid=.05, head=-13, brow=.2, looky=.3), k(2.75, mouth=.05), k(3.20, chan((.075,), (.140,)), ry=-.045, rx=-.022, lean=-8, breath=.8), k(3.8, breath=-.7), k(4.3, lid=.75, looky=.1, head=-6, lookx=.5), k(4.9, smile=.25, sad=.3), fade=.3)


@asset('HC-MOT-216', 'Soi vật lên ánh sáng', era='ALL', who='HC-CHR-034', base='HC-MOT-010', soi=.85,
       basis='soi phim, soi giấy, soi quả trứng: giơ ngược sáng, nheo một mắt, xoay vật, nghiêng đầu theo, tay kia che bớt chói')
def soi():
    return cu(5.0, k(0, DUNG, BUONG, nb=-1), k(.35, F(.225, .640, h='hold'), looky=-.4, head=5), k(.85, F(.225, .945, h='hold'), head=-14, neck=2, bend=0, lean=-4, looky=.75, lookx=.6, lid=.7, wry=.5, brow=-.1), k(1.40, F(.205, .960), roll=.45), k(1.95, F(.240, .935), roll=-.30),
              k(2.40, N(.265, .860, .1, 'flat'), lid=.55), k(2.85, F(.215, .900), head=-10, lid=1.25, wry=0, brow=.7, breath=1.1), k(3.05, mouth=.08), k(3.6, F(.215, .900), smile=.2), k(4.0, N(.220, .640, h='open'), F(.230, .660), head=6, neck=8, bend=7, lean=4, looky=-.45, lid=.9, brow=.2, mouth=0), k(4.6, looky=.05, lookx=.7, head=0), fade=.3)


@asset('HC-MOT-217', 'Giơ đèn soi mặt người', era='ALL', who='HC-CHR-020', den=(.33, .80),
       basis='người gác đêm: đèn giơ ngang mặt mình, chồm tới nhìn, dời đèn sang phải trái, lùi ra che mắt vì chói ngược')
def gio_den():
    return lap(6.8, k(0, chan((-.080,), (.095,)), F(.330, .800, h='fist'), Nv(-.010, -.240, 0, 'relax', -1), rx=0, ry=-.006, lean=5, bend=6, neck=8, head=2, lookx=.9, looky=0, lid=.7, brow=-.25, roll=0, shrug=.35, breath=0, yaw=.44, smile=0, nb=-1),
               k(.9, F(.340, .820), rx=.030, lean=12, head=3, lid=.60), k(1.5, breath=.7), k(2.1, F(.315, .830), roll=.25, lookx=.7), k(2.8, F(.350, .775), roll=-.20, lookx=1., looky=-.3), k(3.4, F(.345, .800), brow=.5, lid=1.15, looky=0, roll=0), k(3.9, rx=0, lean=3),
               k(4.2, N(.210, .520, 0, 'flat')), k(4.5, F(.310, .745), N(.265, .665, 0, 'flat'), head=5, lid=.4, brow=-.3), k(5.1, F(.300, .730), breath=-.6), k(5.6, N(.140, .490, h='relax'), lid=.8, brow=.1, yaw=.20, lookx=.2), k(6.2, yaw=.44, lookx=.9, brow=-.25), k(6.6, F(.330, .800), Nv(-.010, -.240, 0, 'relax', -1), lid=.7))


@asset('HC-MOT-218', 'Quẹt diêm, khum tay che lửa', era='ALL', who='HC-CHR-002', base='HC-MOT-010', quet=(.75, 1.25, 1.85), lua=(.235, .64), tat=4.3,
       basis='que diêm quý trong gió: quẹt hai cái không cháy, cái thứ ba bén, khum tay che, lưng xoay chắn gió, mặt sáng lên, lửa liếm tay thì vẩy')
def quet_diem():
    return cu(5.2, k(0, DUNG, BUONG), k(.45, F(.220, .600, h='hold'), N(.175, .620, h='hold'), looky=-.5, head=9, bend=11, lean=5, shrug=.3), k(.62, N(.165, .630)), k(.75, N(.255, .612)), k(.95, N(.170, .628), brow=-.2), k(1.12, N(.160, .632)), k(1.25, N(.258, .610)), k(1.40, brow=.3, lid=.8), k(1.70, N(.155, .634), breath=1.),
              k(1.85, N(.262, .612), brow=.1), k(2.00, N(.235, .640), lid=1.25, brow=.6), k(2.25, F(.290, .650, .1, 'open'), N(.215, .640, h='hold'), bend=17, shrug=.9, yaw=.25, head=12, roll=.2), k(2.8, breath=-.4, smile=.35, lid=.85), k(3.6, F(.280, .665, .1), smile=.45, lid=.7),
              k(4.15, lid=.7), k(4.30, N(.250, .610), lid=1.35, brow=.9, smile=-.1, shrug=1.1, mouth=.12), k(4.42, N(.150, .560, h='open')), k(4.54, N(.260, .600)), k(4.66, N(.150, .560)), k(4.78, N(.250, .595), mouth=0, shrug=.2), k(5.0, F(.180, .560)), fade=.3, tre=.45)


@asset('HC-MOT-219', 'Chìa tay rồi rụt lại', era='ALL', who='HC-CHR-016', base='HC-MOT-010', chia=.70, rut=1.55,
       basis='muốn chạm mà không dám: tay chìa ra, ngón tay chựng cách một gang, nắm lại, rút về ngực, tay kia giữ lấy nó như giữ một đứa trẻ')
def rut_tay():
    return cu(4.8, k(0, DUNG, BUONG), k(.25, breath=.9, lookx=.7), k(.70, N(.340, .600, h='open'), lean=10, bend=6, brow=.4, sad=.3), k(.95, N(.362, .604), rx=.012), *run(1.0, 1.4, .08, ny=(.604, .005)), k(1.42, N(.352, .600), lid=1.15), k(1.55, N(.300, .592, h='fist')), k(1.95, N(.150, .600), lean=0, rx=-.010, bend=9, shrug=.5, looky=-.5, lookx=.3, head=8, lid=.75),
              k(2.40, F(.170, .585, h='flat'), sad=.85, breath=-.6), k(3.0, breath=.7), k(3.40, lookx=.8, looky=.1, head=1, lid=.95), k(3.65, mouth=.10), k(3.85, mouth=0, looky=-.45, head=8, lid=.55), k(4.4, breath=-.5), fade=.3, tre=.6)


@asset('HC-MOT-220', 'Bẻ bánh chia đôi, nhường nửa to', era='ALL', who='HC-CHR-020', base='HC-MOT-016', be=1.10, cach=.46,
       basis='chia miếng cuối: bẻ, so hai nửa, thấy lệch, đổi tay đưa nửa to, liếm vụn trên ngón')
def be_banh():
    return cu(5.4, k(0, DUNG, BUONG), k(.45, N(.205, .570, h='hold'), F(.265, .572, h='hold'), looky=-.55, head=9, bend=10, lookx=.4), k(.80, N(.212, .575), F(.258, .577), shrug=.5, brow=-.3), k(1.10, N(.165, .590), F(.305, .592), shrug=.1, brow=0), k(1.30, N(.170, .580), F(.300, .582)),
              k(1.75, N(.190, .625), F(.300, .560), lookx=.1, roll=.2), k(2.20, lookx=.6, roll=-.2), k(2.55, brow=.5, wry=.5), k(2.85, brow=.1, wry=0, smile=.3, roll=0), k(3.25, F(.370, .585, h='hold'), lean=9, looky=.05, lookx=.8, head=0), k(3.60, F(.385, .590, h='open'), smile=.5), k(3.95, F(.250, .560, h='relax'), lean=3),
              k(4.25, N(.190, .715, .1, 'point'), looky=-.2, lid=.7, mouth=.12), k(4.45, N(.215, .690, .1), mouth=0), k(4.62, N(.190, .715, .1), mouth=.12), k(4.80, N(.220, .660, .1), mouth=0, lid=.5, smile=.55), fade=.3, tre=.6)


@asset('HC-MOT-221', 'Trượt chân, giữ được thăng bằng', era='ALL', who='HC-CHR-002', base='HC-MOT-010', truot=.40, dung=2.05,
       basis='hài hình thể: gót trượt đi trước, thân ngả sau, hai tay quay cối xay ngược pha, chụp lại thăng bằng, đứng thẳng ngay như không có gì, liếc xem ai thấy, phủi áo')
def truot_chan():
    # hai tay quay trọn vòng bằng góc (FK) nên khuỷu không bao giờ đảo phía
    keys = [k(0, DUNG, BUONG, chan((-.05,), (.055,))), k(.40, chan(None, (.140, 0, -14)), lean=-5, lid=1.35, brow=.9), k(.62, chan(None, (.330, .050, -34)), rx=-.010, ry=-.060, lean=-24, bend=6, head=8, mouth=.35, shrug=.8)]
    vong = ((.62, 118, -86, -24), (.78, 196, -10, -14), (.93, 282, 66, 8), (1.08, 366, 140, 16), (1.23, 446, 212, -2), (1.38, 522, 276, -14), (1.53, 590, 318, -4), (1.72, 650, 344, 9))
    for i, (t, a, b, le) in enumerate(vong):
        keys.append(k(t, n1=a, n2=18, f1=b, f2=20, hn='open', hf='open', lean=le, ry=-.055 + .01 * (i % 2), roll=.25 * (-1) ** i))
    keys += [k(1.25, chan(None, (.250, .110, -20))), k(1.70, chan(None, (.120, .040, 0))), k(1.90, chan(None, (.075, 0, 0)), ry=-.040), k(2.06, BUONG, n1=720 + BUONG['n1'], f1=360 + BUONG['f1'], ry=0, rx=0, lean=0, bend=2, head=-3, roll=0, mouth=0, shrug=.1, brow=.2, lid=1), k(2.0602, n1=BUONG['n1'], f1=BUONG['f1']),
             k(2.45, yaw=-.35, lookx=-.8, smile=.1), k(2.95, BUONG, yaw=.45, lookx=.8), k(3.35, Nv(.120, -.115, 0, 'flat', -1), Fv(.105, -.120, 0, 'flat', -1), breath=1., yaw=.38), k(3.65, Nv(.110, -.225, 0, 'flat', -1), Fv(.090, -.230, 0, 'flat', -1), breath=-.5), k(4.1, BUONG, smile=.35, lookx=.5, brow=0)]
    return cu(4.4, *keys, fade=.2, tre=.4)


@asset('HC-MOT-222', 'Đụng đầu xà nhà, xoa đầu', era='ALL', who='HC-CHR-034', base='HC-MOT-010', cham=.62,
       basis='người cao trong nhà thấp: nhón lên thì đụng, thụt cổ, bàn tay chụp lên đỉnh đầu xoa, ngước nhìn cái xà như nhìn người có lỗi, lấy tay đo rồi khom đi')
def dung_dau():
    def dinh(dx=0., dy=0.):                                # tay úp đỉnh đầu, khuỷu dang ra sau; +360 để cẳng tay gập qua vai như người thật
        d = Nv(.082 + dx, .188 + dy, 0, 'flat', 1)
        return {**d, 'n2': d['n2'] + 360}
    vai_ = Nv(.030, -.075, 0, 'relax', -1)
    keys = [k(0, DUNG, BUONG, fb=-1), k(.35, lean=0, looky=.2), k(.55, chan((-.05, 0, 24), (.055, 0, 24)), ry=.030, head=-2), k(.62, ry=.012, neck=16, head=16, lid=.05, brow=-.6, shrug=1.3, mouth=.25), k(.78, chan((-.05,), (.055,)), ry=-.090, bend=17, lean=8), k(.88, vai_), k(.95, ry=-.070, mouth=.08), k(1.12, dinh(), roll=.35, wry=-.5)]
    for i in range(6):
        keys.append(k(1.30 + i * .17, dinh(.026 if i % 2 else -.024, -.006 if i % 2 else -.004)))
    keys += [k(2.55, dinh(-.020, .045), looky=.9, head=-14, neck=3, bend=8, lid=.75, brow=-.5, roll=.2, shrug=.4, ry=-.040, lookx=.2), k(2.85, vai_), k(3.10, F(.200, .960, 0, 'flat'), Nv(.020, -.250, 0, 'relax', -1)), k(3.30, F(.200, .935)), k(3.45, F(.200, .960)), k(3.85, F(.275, .860, 0, 'flat'), looky=.2, brow=.2, head=-4), k(4.08, F(.350, .600, 0, 'relax')), k(4.35, F(.160, .400), BUONG, wry=0, smile=-.2, looky=0, head=6, bend=15, lean=8, fw=1)]
    return cu(4.8, *keys, fade=.28, tre=.55)


@asset('HC-MOT-223', 'Cười gập bụng', era='ALL', who='HC-CHR-002', base='HC-MOT-010', no=.75,
       basis='cố nín, bật ra, gập người ôm bụng, dậm chân, đập đùi, chùi mắt, tưởng hết lại bật thêm một tràng nhỏ')
def cuoi_gap():
    keys = [k(0, DUNG, BUONG, chan((-.05,), (.055,)), nb=-1, fb=-1, press=0, puff=0), k(.30, smile=.4, lid=.8, shrug=.6, brow=.4, press=1, puff=.7), k(.55, smile=.1, shrug=1.1, breath=1.4, lid=1.1, puff=1.), k(.66, press=1, puff=1.), k(.75, lean=-9, bend=-3, head=-14, mouth=.7, smile=1., lid=.08, brow=.6, breath=.4, press=0, puff=0)]
    for i in range(5):
        t = 1.05 + i * .30
        keys += [k(t, N(.085, .490, h='flat'), F(.140, .450, h='flat'), lean=26 + 2 * (i % 2), bend=21, head=4, shrug=.9, mouth=.6, ry=-.050), k(t + .14, shrug=.2, mouth=.35, lean=22, bend=17, ry=-.035)]
    keys += [k(1.05, chan(None, (.055, 0, 0))), k(1.60, chan(None, (.090, 0, 0))), k(1.80, chan(None, (.090, .060, 0))), k(1.95, chan(None, (.090, 0, 0))), k(2.10, chan(None, (.090, .060, 0))), k(2.25, chan(None, (.090, 0, 0))), k(3.6, chan(None, (.090, 0, 0))), k(3.9, chan(None, (.060, 0, 0))),
             k(2.65, N(.150, .330, h='flat'), lean=30), k(2.78, N(.170, .420)), k(2.90, N(.150, .330)), k(3.02, N(.170, .420)), k(3.14, N(.150, .335)), k(3.16, F(.150, .440)), k(3.36, F(.360, .560, .0, 'relax')),
             k(3.62, F(.215, .860, 0, 'point'), N(.080, .500, h='flat'), lean=5, bend=9, ry=0, head=0, mouth=.10, smile=.8, lid=.3, breath=1.3), k(3.80, F(.200, .845)), k(4.00, breath=-1., mouth=.05), k(4.02, F(.215, .860)), k(4.22, F(.340, .620, 0, 'relax')), k(4.42, F(.150, .480, h='flat'), lid=.8, smile=.45), k(4.55, lean=15, bend=16, mouth=.45, smile=1., lid=.1, shrug=1.), k(4.70, shrug=.3, mouth=.25), k(4.85, shrug=.9, mouth=.4), k(5.05, shrug=.1, mouth=.05, lean=6, lid=.6)]
    return cu(5.4, *keys, fade=.25, tre=.4)


@asset('HC-MOT-224', 'Quay đi khóc, vai rung', era='ALL', who='HC-CHR-002', base='HC-MOT-010', quay=.85,
       basis='không cho ai thấy: ngửa mặt giữ nước mắt, quay mặt hẳn đi, vai giật không tiếng, tay đưa ra sau xua đừng lại gần, quệt mặt, hít một hơi, quay lại')
def quay_khoc():
    keys = [k(0, DUNG, BUONG, nb=1), k(.35, sad=.8, head=-8, looky=.6, lid=.9, breath=1.1), k(.85, yaw=-1.35, head=12, neck=11, bend=15, lookx=-.8, looky=-.5, lid=.3, tear=.4)]
    for i in range(4):
        t = 1.15 + i * .42
        keys += [k(t, shrug=1.2, breath=.9), k(t + .12, shrug=.5), k(t + .22, shrug=.95), k(t + .36, shrug=.2, breath=-.7)]
    keys += [k(2.0, F(.245, .560, .1, 'open')), k(2.20, F(.300, .565, .1)), k(2.40, F(.240, .558, .1)), k(2.60, F(.300, .565, .1)), k(2.95, F(.130, .500, h='relax')),
             k(3.32, N(-.064, .893, .05, 'fist'), head=13, lid=.12), k(3.50, N(-.050, .880, .05), head=9), k(3.66, N(-.070, .898, .05)), k(3.84, N(-.045, .872, .05), head=6), k(4.02, N(-.110, .760, .1), lid=.5),   # nắm tay dụi đúng mắt, hai lượt, mắt nhắm
             k(4.32, N(-.030, .455, h='relax'), breath=1.6, shrug=.7, bend=3, head=-3, lid=.6), k(4.60, BUONG), k(4.75, yaw=.38, lookx=.6, looky=0, breath=-.8, shrug=0, lid=.8, sad=.6, smile=.25, tear=.15, bend=5, neck=6, head=0)]
    return cu(5.4, *keys, fade=.3, tre=.5)


# ================================================================ nét mặt có diễn tiến
@asset('HC-MOT-225', 'Nhận ra: ngỡ ngàng, hiểu, ngấn nước', era='ALL', who='HC-CHR-016', base='HC-MOT-010', hieu=1.3, le=2.4,
       basis='ba nấc của nhận ra: nheo mắt chưa chắc, mày bật khi khớp, rồi miệng muốn cười mà mắt đã đầy nước')
def nhan_ra():
    return mat(3.8, k(0, brow=0, lid=.95, lookx=.6, head=0, mouth=0, smile=0, sad=0, tear=0, roll=0, shrug=0, lean=2, wry=0, breath=0), k(.35, lid=.55, brow=-.40, wry=.35, head=6, lean=6, roll=.20), k(.95, lid=.50, roll=-.10), k(1.30, brow=.95, lid=1.40, wry=0, head=-3, lean=0, mouth=.26, roll=0, breath=1.2, shrug=.5),
               k(1.95, mouth=.14, sad=.45, brow=.75), k(2.40, sad=1., smile=.25, tear=.30, lid=1.05, breath=-.7, shrug=.1), k(2.85, mouth=.05, smile=-.10), k(3.25, smile=.40, tear=.50, lid=.85, head=2), k(3.8, smile=.32, tear=.54))


@asset('HC-MOT-226', 'Cười ra nước mắt rồi khóc thật', era='ALL', who='HC-CHR-017', base='HC-MOT-010', lat=2.2,
       basis='cú lật trên cùng một nhịp vai: cười giật vai, nước mắt trào, nhịp chậm lại, khóe miệng rơi mà vai vẫn giật')
def cuoi_khoc():
    return mat(4.6, k(0, smile=.9, lid=.30, mouth=.40, brow=.45, shrug=.9, head=-4, sad=0, tear=0, bend=4, neck=6, looky=0, breath=.4), k(.16, shrug=.2, mouth=.25), k(.32, shrug=.95, mouth=.48, head=-7), k(.48, shrug=.2, mouth=.25), k(.64, shrug=.9, mouth=.45), k(.80, shrug=.15, mouth=.22, lid=.20), k(1.0, shrug=.8, mouth=.36, tear=.35), k(1.2, shrug=.1, mouth=.18),
               k(1.5, shrug=.6, mouth=.20, smile=.7, tear=.6), k(1.8, shrug=.1, mouth=.08, lid=.55, brow=.3), k(2.2, smile=.05, sad=.9, lid=.75, head=2, mouth=.03), k(2.6, smile=-.65, sad=1., lid=.35, tear=.78, head=9, neck=10, brow=.15, looky=-.6), k(2.8, shrug=.9, mouth=.14), k(3.0, shrug=.1), k(3.25, shrug=.8, mouth=.18), k(3.5, shrug=.05, mouth=.04), k(4.0, lid=.08, smile=-.8, bend=12, breath=-1.), k(4.6, shrug=.3, tear=.85))


@asset('HC-MOT-227', 'Ngượng, tránh mắt', era='ALL', who='HC-CHR-012', base='HC-MOT-010',
       basis='bị nhìn trúng: mắt chạy đi trước, mặt quay theo sau, môi cắn cười, liếc trộm về rồi chạy tiếp')
def nguong():
    return mat(3.2, k(0, lookx=.7, looky=0, yaw=.38, smile=.05, lid=1.1, brow=.3, head=0, shrug=0, roll=0, wry=0, neck=6), k(.22, lookx=-.5, looky=-.4, lid=.8), k(.55, yaw=-.05, smile=.42, wry=.35, head=6, shrug=.55, roll=.30, brow=.45), k(1.20, looky=-.8, lookx=-.2, lid=.5), k(1.65, lookx=.95, looky=-.05, lid=.9), k(1.95, lookx=.95), k(2.10, lookx=-.4, looky=-.75, lid=.5, smile=.65), k(2.6, yaw=-.15, head=9, shrug=.75), k(3.2, smile=.5, shrug=.5))


@asset('HC-MOT-228', 'Cố nhịn cười', era='ALL', who='HC-CHR-002', base='HC-MOT-010', lot=2.3,
       basis='nhịn cười trong lúc không được cười: môi mím chặt lượn sóng, má phồng lên xẹp xuống, mắt lúc trợn lên trần lúc híp lại, vai rung, lọt một tiếng mũi rồi ngậm phắt')
def nhin_cuoi():
    keys = [k(0, smile=0, mouth=0, lid=1., brow=0, looky=0, lookx=.4, shrug=.1, head=0, breath=0, wry=0, sad=0, press=0, puff=0), k(.16, smile=.75, lid=.65), k(.30, press=1, puff=.55, smile=.35, lid=1.25, brow=.45, shrug=.7, breath=1.3), k(.52, puff=1., lid=1.3, looky=.3), k(.70, lid=.22, smile=.80, puff=.75, brow=-.3, head=5, shrug=.4), k(.86, shrug=.95), k(1.00, shrug=.45),
            k(1.10, looky=.95, lid=1.25, brow=.75, head=-6, smile=.15, puff=1., lookx=.1), k(1.24, shrug=.95, puff=.65), k(1.38, shrug=.5, puff=1.), k(1.52, lid=.20, smile=.85, brow=-.25, shrug=1., puff=.7), k(1.66, shrug=.5, puff=1.), k(1.80, shrug=1., puff=.7), k(1.92, lid=1.2, lookx=-.7, looky=.1, smile=.1, puff=1.), k(2.16, press=1, puff=1.),
            k(2.30, press=0, puff=0, smile=1., lid=.05, mouth=.34, head=7, breath=-1.2, shrug=.4, brow=.4), k(2.42, mouth=.20), k(2.56, press=1, puff=.35, smile=-.35, lid=1.25, mouth=0, head=-3, brow=-.45, looky=0, lookx=.6), k(3.0, puff=.75, smile=.1, lid=1.05), k(3.5, puff=.45, shrug=.4, press=.9, brow=-.2, lid=1.)]
    return mat(3.5, *keys, tre=.35)


@asset('HC-MOT-229', 'Đau mà nén', era='ALL', who='HC-CHR-034', base='HC-MOT-010',
       basis='không muốn ai lo: cơn đau siết mắt một nhịp, môi cắn, hơi thở ngắn, rồi vuốt mặt bình thường, lại nhói')
def dau_nen():
    return mat(3.4, k(0, lid=.95, brow=0, smile=.10, head=0, shrug=.1, mouth=0, sad=0, wry=0, breath=0, lean=2, roll=0, looky=0), k(.20, lid=.06, brow=-.75, smile=-.55, head=7, shrug=.95, breath=1.3, lean=6, wry=.40), k(.75, lid=.10, mouth=.10), k(.95, mouth=0, breath=-.8), k(1.15, breath=.6), k(1.35, lid=.80, brow=.15, sad=.5, smile=.22, head=1, shrug=.2, breath=-.4, lean=2, wry=.1), k(2.05, smile=.30, lookx=.6),
               k(2.25, lid=.12, brow=-.6, smile=-.35, shrug=.8, roll=.30), k(2.55, lid=.55, smile=-.10, roll=.1), k(3.4, lid=.70, sad=.65, brow=-.05, smile=.08, shrug=.35, breath=-.3))


@asset('HC-MOT-230', 'Giận rồi hối ngay', era='ALL', who='HC-CHR-034', base='HC-MOT-010', hoi=1.2,
       basis='lỡ lời với người mình thương: bùng lên, nghe thấy chính mình, mày sụp từ chụm sang nhấc, miệng còn mở, mắt tìm mặt người kia')
def gian_hoi():
    return mat(3.4, k(0, brow=-.6, lid=1.1, mouth=.10, smile=-.4, head=2, lean=4, shrug=.4, sad=0, lookx=.7, looky=0, breath=1., bend=4), k(.18, brow=-1.05, mouth=.60, head=6, lean=11, lid=1.25, shrug=.8), k(.42, mouth=.30), k(.58, mouth=.65, head=8), k(.90, mouth=.35, brow=-.95), k(1.20, brow=.2, sad=.6, lid=1.35, lean=4, mouth=.24, head=0, shrug=.2, smile=-.2),
               k(1.70, sad=1., brow=.35, mouth=.08, lid=1.05, breath=-1.2, bend=9, shrug=-.4), k(2.10, lookx=.1, looky=-.6, head=8, lid=.6), k(2.65, lookx=.8, looky=-.05, lid=.95, head=3), k(2.85, mouth=.14), k(3.05, mouth=.02), k(3.4, smile=-.35, looky=-.3, lid=.75))


@asset('HC-MOT-231', 'Chột dạ, đứng hình', era='ALL', who='HC-CHR-010', base='HC-MOT-010',
       basis='nghe nhắc đúng chuyện mình giấu: mọi thứ dừng, chỉ mắt trượt sang bên, nuốt khan, rồi cười giả một nửa miệng')
def chot_da():
    return mat(3.4, k(0, lid=1., brow=0, smile=.25, mouth=.06, lookx=.4, looky=0, head=0, shrug=0, neck=6, wry=0, breath=.3), k(.12, lid=1.42, brow=.7, smile=0, mouth=.03, shrug=.75, neck=1, head=-3, breath=1.4), k(.95, lookx=.4), k(1.25, lookx=-.95), k(1.60, lookx=-.95, lid=1.25), k(1.85, lookx=.95), k(2.10, head=5, neck=9, shrug=.95), k(2.28, head=-2, neck=2, shrug=.6), k(2.65, smile=.55, wry=.85, lid=1.1, brow=.45, lookx=.6, breath=-.5), k(3.4, smile=.40, wry=.75, looky=-.1))


@asset('HC-MOT-232', 'Khinh khỉnh', era='ALL', who='HC-CHR-019', base='HC-MOT-010',
       basis='nhìn người qua sống mũi: cằm nâng, mí sụp nửa, khóe miệng kéo một bên, mắt quét từ đầu xuống chân rồi quay đi')
def khinh():
    return mat(3.4, k(0, head=0, neck=6, lid=.9, brow=0, wry=0, smile=0, looky=0, lookx=.7, yaw=.38, roll=0, breath=0, shrug=0), k(.40, head=-13, neck=0, lid=.42, brow=.30, wry=.55, smile=-.12, breath=.8), k(.95, looky=.05), k(1.60, looky=-.85, lid=.38), k(2.00, looky=-.10, wry=.90, smile=.10), k(2.25, breath=-.9, shrug=-.25), k(2.65, yaw=-.05, lookx=-.35, lid=.22, roll=-.25), k(3.4, head=-11, lid=.28))


@asset('HC-MOT-233', 'Háo hức rồi xẹp', era='ALL', who='HC-CHR-018', base='HC-MOT-010', xep=1.7,
       basis='chờ quà mà không phải: nhấp nhổm, miệng mở cười, nghe câu trả lời, cái cười đứng lại một nhịp rồi tuột dần từng phần')
def hao_huc_xep():
    return mat(3.6, k(0, smile=.4, brow=.4, lid=1.15, mouth=.10, head=-1, shrug=.2, neck=6, sad=0, looky=.1, bend=3, lookx=.6, breath=.4), k(.18, smile=1., brow=.85, lid=1.35, mouth=.42, shrug=.7, head=-6, bend=0), k(.36, shrug=.2, head=-3), k(.54, shrug=.75, head=-7), k(.72, shrug=.25, head=-3), k(.90, shrug=.7, head=-7, mouth=.34), k(1.15, shrug=.4), k(1.70, smile=.95, mouth=.30, lid=1.25),
               k(2.05, mouth=.08, brow=.5, smile=.55), k(2.45, brow=.15, sad=.7, lid=.95, smile=.18, shrug=0), k(2.90, smile=-.30, mouth=0, sad=1., looky=-.6, head=7, bend=9, shrug=-.7, breath=-1.1), k(3.6, lid=.62, smile=-.38, head=9))


@asset('HC-MOT-234', 'Thở phào', era='ALL', who='HC-CHR-035', base='HC-MOT-010', tho=.95,
       basis='tin lành tới muộn: nín, mắt nhắm lại trước, hơi thở ra kéo cả vai xuống, rồi mới cười mệt')
def tho_phao():
    return mat(3.4, k(0, lid=1.25, brow=.5, sad=.5, shrug=.9, breath=1.5, mouth=0, smile=-.2, head=-2, neck=3, bend=2, looky=0, roll=0), k(.45, breath=1.8, shrug=1.05), k(.70, lid=.05, brow=.35), k(.95, mouth=.32, head=-7, sad=.3), k(1.65, breath=-1.6, shrug=-.7, bend=10, mouth=.22, head=2), k(2.0, mouth=.04, head=8, neck=10, brow=0), k(2.45, smile=.35, lid=.35, breath=.3), k(2.9, lid=.75, smile=.5, head=2, roll=.2), k(3.4, smile=.42, breath=-.2, shrug=-.35))


@asset('HC-MOT-235', 'Trống rỗng, nhìn xa', era='ALL', who='HC-CHR-013', base='HC-MOT-010',
       basis='cái nhìn xuyên qua mọi người: mặt không còn cơ nào làm việc, mắt không bám vật nào, chớp rất chậm và lệch nhịp thở')
def trong_rong():
    return mat(4.2, k(0, lid=.95, brow=0, smile=0, sad=.1, mouth=0, lookx=.5, looky=0, head=0, neck=6, shrug=0, breath=.3, roll=0, yaw=.38), k(.70, lid=.72, brow=.10, lookx=.10, looky=.12, smile=-.12, mouth=.07, neck=9, shrug=-.55, yaw=.24, breath=0), k(1.70, lookx=.06), k(2.05, lid=.02), k(2.55, lid=.10), k(2.95, lid=.68), k(3.5, mouth=.09, roll=.12), k(4.2, lid=.66, lookx=.04, looky=.15))


@asset('HC-MOT-236', 'Buồn ngủ, chống mí', era='ALL', who='HC-CHR-043', base='HC-MOT-010', giat=2.5,
       basis='trẻ con không chịu đi ngủ: mí sụp từng nấc, nhướn mày để kéo mí lên, đầu gục, giật tỉnh, làm như chưa hề ngủ')
def chong_mi():
    return mat(3.8, k(0, lid=.70, brow=0, head=2, neck=7, roll=0, mouth=0, smile=0, shrug=0, looky=0, breath=0, lookx=.4), k(.35, lid=.28, head=6), k(.60, brow=1., lid=.62, head=0), k(1.00, lid=.30, brow=.9), k(1.25, brow=.2, lid=.10, head=9, roll=.25), k(1.50, brow=1., lid=.45, head=5), k(1.85, lid=.04, brow=.1, mouth=.12, breath=-.6), k(2.36, head=24, neck=15, roll=.55, mouth=.18, lid=.02, brow=.05), k(2.50, head=-5, neck=4, roll=0, lid=1.40, brow=.9, mouth=0, shrug=.7), k(2.95, lookx=-.6, lid=1.15, shrug=.2), k(3.25, lookx=.6, brow=.4, smile=.2), k(3.8, lid=.55, head=2, brow=.3, smile=.05))


@asset('HC-MOT-237', 'Nhăn mũi vì mùi', era='ALL', who='HC-CHR-016', base='HC-MOT-010',
       basis='mùi đến trước, lý lẽ đến sau: hít hai cái dò, sống mũi nhăn, mặt co rúm về giữa, nhắm một mắt, rụt đầu ra sau, quay đi mà vẫn liếc lại tìm nguồn')
def nhan_mui():
    keys = [k(0, lid=1., brow=.1, smile=0, mouth=0, head=0, neck=6, wry=0, roll=0, breath=0, yaw=.38, lookx=.5, looky=0, lean=2, shrug=0, crinkle=0, wink=0, press=0, bend=3), k(.14, breath=.8, head=-5, crinkle=.35), k(.24, breath=.4, crinkle=.05), k(.36, breath=1.1, head=-7, crinkle=.5), k(.46, brow=.35),
            k(.62, crinkle=1., wink=.95, brow=-.95, lid=.55, smile=-.85, press=.7, head=10, neck=-4, lean=-8, bend=8, shrug=1.15, breath=.6), k(1.05, roll=-.35, yaw=.10, lookx=.9), k(1.20, mouth=0), k(1.45, press=0, mouth=.16, smile=-.9, crinkle=.85), k(1.70, press=.7, mouth=0),
            k(1.95, wink=0, lid=.50, looky=-.2, wry=.45, brow=-.5), k(2.30, breath=.9, yaw=.25, crinkle=.7), k(2.46, crinkle=1., wink=1., brow=-.95, head=12, shrug=1.2, breath=-.6), k(2.95, wink=.85), k(3.3, wink=.5, lid=.6, crinkle=.75, shrug=.8, head=6)]
    return mat(3.3, *keys, tre=.5)


@asset('HC-MOT-238', 'Mỉm cười qua nước mắt', era='ALL', who='HC-CHR-012', base='HC-MOT-010',
       basis='tiễn mà muốn người đi yên lòng: nước mắt đã đầy, khóe miệng vẫn nhấc lên, run, giữ được, gật nhỏ')
def cuoi_nuoc_mat():
    return mat(3.8, k(0, sad=1., tear=.45, lid=.85, smile=-.35, brow=.2, head=4, mouth=0, breath=.5, looky=-.2, lookx=.6, roll=0, shrug=.3, neck=8), k(.40, tear=.75, lid=.60, breath=1.2), k(.75, smile=.10), k(.90, smile=-.18), k(1.10, smile=.30, lid=.80, looky=.05, head=0, neck=5), k(1.30, smile=.12), k(1.60, smile=.55, brow=.45, roll=.25, shrug=0, breath=-.6), k(2.20, tear=.80, smile=.50), k(2.50, head=6), k(2.75, head=0), k(3.0, head=5), k(3.25, head=1), k(3.8, smile=.45, lid=.62, breath=.2))


@asset('HC-MOT-239', 'Cứng rồi mềm', era='ALL', who='HC-CHR-005', base='HC-MOT-010', mem=1.9,
       basis='người làm phận sự nghe tới câu chạm vào mình: mặt đóng chặt, quai hàm, một cái chớp lâu, mày nhả, giọng chưa nói mà mặt đã cho qua')
def cung_mem():
    return mat(3.8, k(0, brow=-.35, lid=.80, smile=-.20, head=-1, neck=4, shrug=.2, sad=0, looky=0, lookx=.6, roll=0, breath=.3, mouth=0, wry=0), k(.35, brow=-.70, lid=.58, smile=-.42, head=-5, neck=1, shrug=.45, breath=1.), k(1.10, wry=.15, smile=-.50), k(1.45, lookx=.1, looky=-.35), k(1.90, lid=.04, brow=-.25, head=2), k(2.35, lid=.10, breath=-1.2, shrug=-.3), k(2.65, lid=.88, brow=.30, sad=.55, smile=-.05, head=5, neck=8, wry=0, looky=-.05, lookx=.6), k(3.2, smile=.22, roll=.20, head=3), k(3.8, smile=.28, lid=.80, sad=.40))


@asset('HC-MOT-240', 'Mắt sáng háo hức trẻ con', era='ALL', who='HC-CHR-033', base='HC-MOT-010',
       basis='trẻ nghe tới đoạn hay: mắt mở, đầu nhô ra khỏi vai, miệng quên khép, lắc lư, hít vào chờ câu sau')
def mat_sang():
    return mat(3.2, k(0, lid=1.05, brow=.2, smile=.15, mouth=0, head=0, neck=6, lean=2, roll=0, shrug=0, looky=.1, breath=0, lookx=.6, bend=4), k(.25, lid=1.45, brow=1., mouth=.22, neck=13, head=-7, lean=9, breath=1.3, smile=.50, bend=8), k(.75, roll=.40, smile=.70), k(1.15, roll=-.35, mouth=.14), k(1.45, lid=.15), k(1.56, lid=1.45), k(1.85, looky=.35, mouth=.30, roll=.15, breath=1.6, shrug=.6), k(2.40, smile=.95, lid=1.25, roll=-.20, breath=.4, shrug=.1), k(3.2, roll=.10, smile=.85, mouth=.18, neck=12))
