"""Chuyển động 165–189: việc tay chân trong nhà, ngoài sân, và cử chỉ chăm nhau.

Cách dùng cho đạo diễn (số đo theo H, gốc ở đất giữa hai chân):
- Nền lặp 165–180. 172 leo thang tại chỗ: mỗi vòng 3.2 giây người lên .36 H, cho phông hoặc `y` của người trôi đều cùng tốc độ.
- Điểm chạm: 165 tay trên (.275, .645), tay dưới (.225, .455), đầu chổi quét đất từ .04 tới .60 | 166 dây giữa hai tay (.25, .52) | 167 chậu (.27, .12) | 168 dây phơi cao .955 | 169 kim đan (.26, .44)
  170 bó dây trên cẳng tay xa (.26, .60) | 171 đinh trên vách (.375, .665), giây búa chạm ở `bua` | 172 bậc thang x = .26 (tay), .165 (chân), cách nhau .18
  173 thớt (.29, .43) | 174 bàn phím (.34, .44) | 175 đống tro (.38, .03) | 176 nia giữa hai tay (.27, .55) | 177 ngọn lửa (.56, .06) | 178 lửa (.55, .10)
  179 đầu que chạm đất .45–.70 | 180 bảng ở x = .37, dòng chữ cao .84 rồi .74.
- Cử chỉ hai người: người kia đứng cách `cach` H. 182 người được chải tóc NGỒI quay cùng hướng, đỉnh đầu cao .77 | 183 vai người mặc áo cao .76, quay cùng hướng
  189 ôm: hai người cùng bật clip, cách .30 H, `face` ngược nhau.
- 181 đi dọc hàng: bước ngang .22 H giữa hai lần phát, tổng .44 H; cảnh PHẢI kèm các lệnh `move` ở meta `kem` (giây, quãng × chiều cao nhân vật, `dur`), chân đã tính sẵn theo đúng đường đi ấy; hết clip người đứng luôn ở chỗ mới.
"""
import math

from ...core.registry import asset
from .kit_dien import BUONG, F, Fv, N, NGOI, Nv, QUY, XOM, buoc, chan, cu, k, lap, run
from .kit_doi import lenh, theo


@asset('HC-MOT-165', 'Quét chổi, vun lại, đứng nhìn chỗ vừa sạch', era='ALL', who='HC-CHR-016',
       basis='quét sân bằng chổi cán dài: tay trên làm chốt, tay dưới đẩy một cung dài từ sát chân ra trước, vun bốn nhát rồi gõ chổi, gạt tóc bằng cổ tay')
def quet():
    nghi_ = dict(rx=-.006, ry=-.014, lean=8, bend=10, roll=0, head=9)
    keys = [k(0, chan((-.080,), (.095,)), N(.225, .455, h='fist'), F(.275, .645, h='fist'), **nghi_, neck=9, looky=-.8, lookx=.3, lid=.85, shrug=.1, breath=0, brow=0, yaw=.55, smile=0, nb=-1, fb=-1)]
    for i in range(4):
        t = i * .95
        keys += [k(t + .22, N(.190, .462), F(.290, .640), roll=-.18, rx=-.022, lookx=.1), k(t + .52, N(.360, .470), F(.262, .650), lean=19, bend=12, roll=.22, rx=.026, shrug=.2, lookx=.7), k(t + .64, N(.352, .492)), k(t + .95, N(.225, .455), F(.275, .645), **nghi_, shrug=.1, lookx=.3)]
    keys += [k(4.15, N(.235, .520), F(.275, .700)), k(4.28, N(.235, .462), F(.275, .642), ry=-.022), k(4.42, N(.235, .515), F(.275, .695), ry=-.014), k(4.56, N(.235, .462), F(.275, .642), ry=-.022),                             # gõ chổi hai cái
             k(5.10, N(.200, .790, .15, 'relax'), F(.270, .610), lean=1, bend=4, head=-2, neck=6, looky=-.3, breath=.9, ry=0), k(5.35, N(.150, .835, .15), roll=.25, lid=.5),
             k(5.80, N(.225, .500, h='fist'), F(.275, .650), roll=0, lookx=.7, looky=-.35, smile=.35, breath=-.5, lid=.9), k(6.35, smile=.15, looky=-.6)]
    return lap(6.9, *keys)


@asset('HC-MOT-166', 'Thắt nút dây đếm ngày', era='ALL', who='HC-CHR-016', nut=2.55,
       basis='đếm ngày bằng nút dây: luồn, rút chặt bằng hai tay kéo ngược chiều, miết ngón cái lên nút, rồi lần ngược các nút cũ')
def that_nut():
    return lap(7.2, k(0, NGOI, N(.225, .500, h='hold'), F(.285, .505, h='hold'), lean=9, bend=15, neck=9, head=11, looky=-.65, lookx=.1, lid=.8, brow=-.05, roll=0, shrug=.05, sad=0, breath=0, mouth=0, yaw=.38, smile=0),
               k(.45, N(.262, .532)), k(.75, N(.292, .505)), k(1.05, N(.275, .478)), k(1.35, N(.242, .500)), k(1.70, N(.262, .520)),                                       # vòng, luồn
               k(2.10, N(.235, .508, h='fist'), F(.288, .508, h='fist'), shrug=.2, breath=.6), k(2.35, N(.165, .525), F(.352, .528), shrug=.5, brow=-.4), k(2.55, N(.150, .528), F(.366, .532), head=14, mouth=.05), k(2.75, N(.168, .520), F(.348, .522), shrug=0, brow=0, breath=-.5, mouth=0),
               k(3.20, N(.262, .505, h='hold'), F(.292, .500, h='hold')), k(3.40, N(.274, .515)), k(3.60, N(.260, .502)),                                                     # miết nút
               k(4.10, F(.330, .560), N(.300, .545), head=7, looky=-.45, lookx=.3), k(4.55, F(.330, .590), N(.300, .520), mouth=.10), k(4.72, mouth=0), k(5.00, F(.330, .618), N(.300, .515), mouth=.10), k(5.17, mouth=0), k(5.45, F(.330, .640), N(.300, .515), mouth=.10), k(5.62, mouth=0),   # lần nút, đếm nhẩm
               k(6.05, lookx=.8, looky=.15, head=-1, neck=5, sad=.55, lid=.9, breath=.8), k(6.7, sad=.3, breath=-.4), k(7.0, F(.285, .505), N(.225, .500)))


@asset('HC-MOT-167', 'Giặt vò trong chậu, vắt nước', era='ALL', who='HC-CHR-017', chau=(.27, .12), vat=3.6,
       basis='giặt tay bên giếng: hai nắm tay vò ngược chiều, cả thân nhún theo, nhấc lên vắt xoắn, vai gồng rồi buông, lau trán bằng cẳng tay')
def giat():
    keys = [k(0, XOM, N(.235, .165, h='fist'), F(.310, .150, h='fist'), lean=27, bend=20, neck=5, head=5, looky=-.7, lookx=.3, lid=.8, roll=0, shrug=.15, breath=0, brow=0, mouth=0, yaw=.40)]
    for i in range(7):
        t = .2 + i * .36
        keys += [k(t + .14, N(.300, .140), F(.245, .165), lean=31, rx=-.045, shrug=.3), k(t + .32, N(.235, .168), F(.312, .145), lean=26, rx=-.060, shrug=.12)]
    keys += [k(3.15, N(.245, .345), F(.320, .350), lean=16, bend=15, head=3, looky=-.4), k(3.40, N(.262, .372), F(.318, .322), shrug=.6, brow=-.4, roll=.15), k(3.60, N(.275, .388), F(.310, .305), shrug=.9, brow=-.6, lid=.55, mouth=.08, roll=.22), k(4.0, N(.270, .384), F(.313, .310)), k(4.2, N(.245, .345), F(.320, .350), shrug=0, brow=0, lid=.85, mouth=0, roll=0, breath=-.6),
             k(4.65, N(.180, .580, .1, 'relax'), F(.310, .230), lean=17, head=-2, lid=.4), k(4.95, N(.110, .610, .1), roll=.22), k(5.4, N(.235, .220, h='fist'), F(.312, .160), roll=0, lid=.8, lean=25, bend=20, head=5, looky=-.7)]
    return lap(5.8, *keys)


@asset('HC-MOT-168', 'Phơi vải lên dây, kẹp hai đầu', era='ALL', who='HC-CHR-012', day=.955,
       basis='phơi đồ: giũ phạch, nhón gót vắt qua dây, vuốt phẳng, lấy kẹp ngậm trên môi kẹp hai góc, lùi mặt ngắm nghiêng đầu')
def phoi():
    return lap(7.4, k(0, chan((-.060,), (.070,)), N(.220, .520, h='hold'), F(.300, .530, h='hold'), rx=0, ry=0, lean=8, bend=9, neck=7, head=6, looky=-.4, lookx=.4, lid=.9, tnp=0, tfp=0, shrug=0, roll=0, breath=0, brow=0, yaw=.40, mouth=0, smile=0, nb=-1),
               k(.35, N(.215, .690), F(.300, .700), lean=1, bend=2, breath=.8), k(.52, N(.275, .500), F(.355, .510), lean=13, bend=11, lid=.3), k(.70, N(.262, .545), F(.345, .555), lid=.9), k(.95, N(.215, .680), F(.300, .690), lean=2, bend=3), k(1.12, N(.275, .500), F(.355, .510), lean=13, bend=11, lid=.3), k(1.32, N(.255, .560), F(.340, .570), lid=.9),   # giũ hai cái
               k(1.90, N(.215, .955), F(.300, .960), lean=-1, bend=-3, neck=2, head=-14, looky=.75, ry=.044, tnp=34, tfp=34, shrug=1.1), k(2.30, N(.150, .950), F(.345, .955)), k(2.75, N(.160, .800, h='flat'), F(.340, .800, h='flat'), ry=0, tnp=0, tfp=0, shrug=.2, head=-5, looky=.2), k(3.10, N(.170, .700), F(.335, .690), looky=-.1),       # vắt qua dây, vuốt xuống
               k(3.55, N(.215, .770, .1, 'point'), F(.330, .820, h='hold'), head=0), k(3.90, N(.170, .945, h='hold'), ry=.040, tnp=30, tfp=30, shrug=.9, head=-13, looky=.75), k(4.10, N(.172, .930)), k(4.55, N(.215, .770, .1, 'point'), ry=0, tnp=0, tfp=0, shrug=.2, head=0, looky=.2), k(4.95, N(.325, .945, h='hold'), ry=.040, tnp=30, tfp=30, shrug=.9, head=-13, looky=.75, lookx=.7), k(5.15, N(.325, .930)),
               k(5.65, Nv(-.020, -.230, .1, khuyu=-1), Fv(.055, -.240, .1), ry=0, tnp=0, tfp=0, shrug=0, lean=-5, bend=-1, head=-3, looky=.35, roll=.45, rx=-.020, smile=.3, breath=.9), k(6.4, roll=-.2, breath=-.5), k(6.9, smile=0, roll=0, lean=12, bend=13, looky=-.7, rx=0, head=8))


@asset('HC-MOT-169', 'Đan len, đếm mũi, tháo ra đan lại', era='ALL', who='HC-CHR-042', len_=(.26, .44),
       basis='đan len không cần nhìn: hai đầu kim nháy đều sát bụng, mắt để nơi khác; chợt đếm lại, sai một mũi, thở ra và tháo')
def dan_len():
    keys = [k(0, NGOI, N(.225, .440, h='hold'), F(.285, .450, h='hold'), lean=-2, bend=12, neck=8, head=3, looky=-.05, lookx=.6, lid=.85, smile=.10, brow=0, roll=0, shrug=.05, breath=0, sad=0, mouth=0, yaw=.38)]
    def mui(t0, n, buocnhip):
        out = []
        for i in range(n):
            t = t0 + i * buocnhip
            out += [k(t + buocnhip * .35, N(.262, .468), F(.272, .440)), k(t + buocnhip * .60, N(.240, .474)), k(t + buocnhip, N(.225, .440), F(.285, .450))]
        return out
    keys += mui(0, 7, .42)
    keys += [k(3.30, F(.300, .515), N(.262, .500), head=11, looky=-.65, lookx=.1, bend=15, brow=.2, smile=0), k(3.62, N(.275, .512), mouth=.07), k(3.74, mouth=0), k(3.94, N(.290, .516), mouth=.07), k(4.06, mouth=0), k(4.26, N(.305, .520), mouth=.07), k(4.40, mouth=0, brow=-.45),
             k(4.75, head=4, lid=.25, breath=1.3, shrug=.6), k(5.20, breath=-1.2, shrug=-.4, mouth=.08), k(5.50, N(.350, .540, h='hold'), lid=.8, looky=-.55, mouth=0, brow=.1), k(5.70, N(.290, .505)), k(5.95, N(.365, .545)), k(6.15, N(.240, .450), F(.285, .450), shrug=.05, smile=.15)]
    keys += mui(6.3, 2, .42)
    return lap(7.4, *keys)


@asset('HC-MOT-170', 'Cuốn dây vào cẳng tay', era='ALL', who='HC-CHR-024',
       basis='thu dây: quấn vòng qua bàn tay và khuỷu tay kia, đếm bằng nhịp thân, gỡ một chỗ rối, buộc ngang bó')
def cuon_day():
    keys = [k(0, chan((-.080,), (.090,)), F(.255, .720, h='open'), N(.215, .505, h='fist'), rx=0, ry=-.006, lean=2, bend=6, neck=7, head=6, looky=-.25, lookx=.4, lid=.9, roll=0, shrug=.1, breath=0, brow=0, yaw=.42, mouth=0)]
    for i in range(6):
        t = i * .62
        keys += [k(t + .16, N(.345, .560), roll=.06), k(t + .31, N(.340, .735), shrug=.3, ry=.004), k(t + .46, N(.195, .740), roll=-.06), k(t + .62, N(.215, .505), shrug=.05, ry=-.012)]
    keys += [k(4.05, N(.130, .470), lean=-3, brow=-.35, shrug=.4), k(4.20, N(.150, .478)), k(4.38, N(.115, .462), lean=-5, brow=-.6), k(4.60, N(.200, .490), looky=-.8, lookx=.1, head=12, lean=6), k(4.85, N(.225, .470)), k(5.05, N(.185, .500), brow=0), k(5.25, N(.215, .505), head=6, looky=-.25, lookx=.4, lean=2),
             k(5.55, N(.300, .575)), k(5.75, N(.262, .630)), k(5.95, N(.215, .600)), k(6.15, N(.300, .585)), k(6.40, N(.225, .610, h='fist'), shrug=.4), k(6.60, N(.150, .600), shrug=.6, brow=-.2), k(6.9, smile=.15, brow=0, shrug=.1)]
    return lap(7.2, *keys)


@asset('HC-MOT-171', 'Đóng đinh, đinh ngậm môi', era='ALL', who='HC-CHR-020', dinh=(.375, .665), bua=(1.32, 1.80, 2.28, 2.70),
       basis='đóng tấm ván cửa: lấy đinh ở môi, giữ, gõ mồi hai cái nhẹ rồi hai cái đủ lực; rụt tay kia ra trước, phẩy tay vì suýt trúng')
def dong_dinh():
    return lap(5.4, k(0, chan((-.100,), (.095,)), F(.350, .640, h='hold'), N(.130, .560, h='fist'), rx=0, ry=-.010, lean=3, bend=5, neck=6, head=1, looky=.05, lookx=.7, lid=.8, shrug=.2, roll=0, breath=0, brow=-.1, mouth=.03, yaw=.45),
               k(.30, F(.180, .775, .1, 'point'), lookx=.2, looky=-.3, head=5), k(.52, F(.190, .760, .1, 'hold')), k(.85, F(.352, .663, h='hold'), lookx=.7, looky=.1, head=0, brow=-.3),              # lấy đinh ở môi, đặt
               k(1.15, N(.200, .680)), k(1.32, N(.328, .680)), k(1.42, N(.285, .690)), k(1.62, N(.200, .685)), k(1.80, N(.330, .680)), k(1.90, N(.280, .690)),                                         # gõ mồi
               k(2.02, F(.290, .640, h='open'), N(.090, .735), lean=-4, rx=-.014, breath=1., lid=1), k(2.28, N(.335, .680), lean=9, rx=.018, shrug=.5, lid=.35), k(2.36, N(.300, .700), lid=.8), k(2.52, N(.085, .745), lean=-5, rx=-.014), k(2.70, N(.338, .677), lean=11, rx=.020, lid=.30), k(2.80, N(.300, .695), lid=1.1),
               k(3.05, F(.330, .600), looky=-.2, brow=.4, head=6), k(3.20, F(.270, .640)), k(3.34, F(.335, .605)), k(3.48, F(.270, .640)), k(3.62, F(.330, .610), brow=.1, mouth=.12), k(3.85, F(.250, .600), mouth=.03),   # phẩy tay
               k(4.20, F(.345, .695, h='flat'), N(.120, .520), lean=5, head=-3, looky=.2, lookx=.8), k(4.55, F(.348, .660)), k(4.90, smile=.2), k(5.2, smile=0, breath=-.4))


@asset('HC-MOT-172', 'Leo thang, tay chân thay nhau', era='ALL', who='HC-CHR-002', len_=.36, bac=.18,
       basis='leo thang dựng: ba điểm bám, một điểm đổi; tay với trước, chân lên sau, hông sát thang, giữa chừng nhìn lên còn bao xa')
def leo_thang():
    # hệ quy chiếu gắn với người: tay chân đứng yên trên bậc nghĩa là trôi xuống .1125 H mỗi giây
    y1, y2 = .800, .980
    cx, tx = .165, .262
    return lap(3.2, k(0, chan((cx, .180, 8), (cx, .000, 14)), N(tx, y1, h='fist'), F(tx, y2, h='fist'), rx=-.020, ry=-.030, lean=4, bend=3, neck=4, head=-8, looky=.55, lookx=.5, lid=1, shrug=.5, roll=.10, breath=0, brow=0, yaw=.48, mouth=.04),
               k(.22, chan((cx, .155, 8), (cx - .050, .070, 24)), N(tx - .02, .860), F(tx, y2 - .025), ry=-.026), k(.50, N(tx - .012, 1.020), chan(None, (cx - .060, .215, 20)), roll=-.05), k(.72, N(tx, .985), chan(None, (cx, .275, 8)), ry=-.050, shrug=.7),
               k(1.10, breath=.8), k(1.60, chan((cx, .000, 14), (cx, .180, 8)), N(tx, .885 + .0), F(tx, y1), ry=-.030, roll=-.10, breath=-.4),
               k(1.82, chan((cx - .050, .070, 24), (cx, .155, 8)), F(tx - .02, .860), N(tx, .860)), k(2.10, F(tx - .012, 1.020), chan((cx - .060, .215, 20), None), roll=.05, looky=.85, head=-14), k(2.32, F(tx, .985), chan((cx, .275, 8), None), ry=-.050, shrug=.7, lid=1.1),
               k(2.75, looky=.55, head=-8, breath=.6))


@asset('HC-MOT-173', 'Xắt rau, gạt vào rổ, nếm trộm', era='ALL', who='HC-CHR-008', thot=(.29, .43),
       basis='xắt rau trên bàn: ngón tay trái co lại lùi dần, nhịp đều sát thớt, gạt cả nắm, liếc quanh rồi bỏ một miếng vào miệng')
def xat_rau():
    keys = [k(0, chan((-.080,), (.085,)), N(.270, .470, h='hold'), F(.325, .455, h='fist'), rx=0, ry=-.008, lean=13, bend=13, neck=8, head=9, looky=-.65, lookx=.35, lid=.8, roll=0, shrug=.1, breath=0, brow=-.05, mouth=0, smile=0, yaw=.42)]
    for i in range(12):
        x = .285 - .0030 * i
        keys += [k(.12 + i * .20, N(x, .480), F(x + .045, .455)), k(.21 + i * .20, N(x + .004, .446), head=10)]
    keys += [k(2.80, N(.225, .455, h='flat')), k(3.10, N(.345, .455), F(.365, .500), lean=17), k(3.40, F(.320, .470), N(.275, .470, h='hold'), lean=12),
             k(3.80, yaw=-.35, lookx=-.8, looky=0, head=0, brow=.3, lid=1.05), k(4.20, yaw=.45, lookx=.8), k(4.42, N(.225, .640)), k(4.60, N(.180, .775, .1), mouth=.35, head=2, looky=-.1, lookx=.3), k(4.80, N(.260, .560), mouth=0, smile=.5, lid=.7),
             k(5.00, mouth=.10), k(5.15, mouth=0), k(5.30, mouth=.10), k(5.45, mouth=0, smile=.3), k(5.7, N(.270, .470), F(.325, .455), smile=0, head=9, looky=-.65, lid=.8, brow=-.05)]
    return lap(6.0, *keys)


@asset('HC-MOT-174', 'Gõ phím, đọc lại, xóa, gõ tiếp', era='ALL', who='HC-CHR-034', phim=(.34, .44), xoa=2.75,
       basis='người gõ bàn phím hay máy chữ: gõ thành tràng, dừng khựng giữa câu, một ngón xóa lùi từng nhát, chống cằm, rồi gõ dồn')
def go_phim():
    keys = [k(0, NGOI, N(.315, .455, h='flat'), F(.360, .455, h='flat'), lean=8, bend=13, neck=6, head=2, looky=-.15, lookx=.7, lid=.9, roll=0, shrug=.15, breath=0, brow=-.05, mouth=0, smile=0, yaw=.45)]
    for i in range(11):
        keys += [k(.10 + i * .17, N(.312 + .010 * ((i * 7) % 3 - 1), .470 if i % 2 else .446), F(.362 + .010 * ((i * 5) % 3 - 1), .446 if i % 2 else .470))]
    keys += [k(2.20, N(.312, .468), F(.360, .468), lid=1.15, brow=.4, head=-3, lean=5)]
    for i in range(5):
        keys += [k(2.55 + i * .22, F(.385, .470, h='point'), brow=-.3), k(2.65 + i * .22, F(.385, .446))]
    keys += [k(4.00, N(.215, .585, .1, 'fist'), F(.355, .450, h='flat'), lean=15, bend=16, head=4, neck=6, looky=.05, lid=.7, brow=.1, breath=.6), k(4.75, lookx=.3, looky=.45, breath=-.4), k(5.25, lookx=.8, looky=0, lid=1.2, brow=.6, breath=1.), k(5.50, N(.315, .462, h='flat'), lean=11, head=0)]
    for i in range(9):
        keys += [k(5.62 + i * .13, N(.312 + .012 * ((i * 7) % 3 - 1), .446 if i % 2 else .474), F(.362 + .012 * ((i * 5) % 3 - 1), .474 if i % 2 else .446), smile=.3 if i > 4 else 0)]
    return lap(7.0, *keys)


@asset('HC-MOT-175', 'Bới tro bằng que, nhặt lên thổi', era='ALL', who='HC-CHR-033', dong=(.38, .03), nhat=3.35,
       basis='bới đống tro tìm thứ còn lại: que gạt hai bên, khều, dừng khi chạm vật cứng, nhặt bằng hai ngón, thổi, xoay nhìn')
def boi_tro():
    return lap(6.6, k(0, XOM, N(.255, .240, h='hold'), F(.190, .260, h='relax'), lean=20, bend=19, neck=6, head=8, looky=-.8, lookx=.45, lid=.9, roll=0, shrug=.1, breath=0, brow=0, mouth=0, sad=.2, yaw=.40, smile=0),
               k(.35, N(.320, .215), roll=.08), k(.65, N(.240, .225), roll=-.08), k(.95, N(.325, .210), roll=.08), k(1.25, N(.250, .230), roll=-.05), k(1.55, N(.300, .195)), k(1.72, N(.300, .230)), k(1.88, N(.302, .195)),
               k(2.05, N(.300, .200), lid=1.3, brow=.6, head=12, lookx=.5, breath=1.), k(2.45, lean=30, bend=22, head=6), k(2.90, N(.240, .180, h='relax'), F(.370, .090, h='open')), k(3.35, F(.385, .040, h='hold'), lean=36, ry=-.300), k(3.75, F(.290, .390), lean=16, bend=15, head=6, looky=-.4, lookx=.4, ry=-.285),
               k(4.05, breath=1.3, mouth=0), k(4.25, mouth=.35, breath=-.8), k(4.60, mouth=0), k(4.90, F(.310, .430), N(.265, .390, h='hold'), roll=.35, lid=1.1), k(5.30, F(.300, .420), roll=-.15, sad=.5), k(5.75, smile=.3, sad=.5, lid=.8), k(6.2, F(.200, .270, h='fist'), N(.255, .250), smile=0, sad=.2, looky=-.8, head=8, lean=19))


@asset('HC-MOT-176', 'Sàng nia, hất thóc', era='ALL', who='HC-CHR-007', nia=(.27, .55), hat=(2.30, 2.95),
       basis='sàng gạo: nia xoay vòng sát bụng, hông đi theo, rồi hất lên hứng lại, thổi trấu, nhặt một hạt sạn')
def sang_nia():
    keys = [k(0, chan((-.090,), (.100,)), N(.205, .545, h='fist'), F(.345, .555, h='fist'), rx=0, ry=-.014, lean=2, bend=8, neck=8, head=9, looky=-.55, lookx=.35, lid=.85, roll=0, shrug=.05, breath=0, brow=0, mouth=0, yaw=.42)]
    for i in range(16):
        a = math.tau * i / 8
        keys.append(k(i * .125, N(.205 + .020 * math.cos(a), .545 + .014 * math.sin(a)), F(.345 + .016 * math.cos(a), .555 + .014 * math.sin(a)), rx=.014 * math.cos(a - .7), roll=.05 * math.sin(a)))
    for t in (2.10, 2.75):
        keys += [k(t, N(.205, .500), F(.345, .505), ry=-.040, lean=6, rx=0, roll=0), k(t + .20, N(.215, .620), F(.355, .665), ry=.004, lean=-2, looky=.1, head=2, shrug=.4), k(t + .42, N(.205, .520), F(.345, .515), ry=-.034, lean=5, looky=-.55, head=9, shrug=0)]
    keys += [k(3.55, N(.215, .570), F(.350, .575), ry=-.012, breath=1.2, lean=7, bend=12), k(3.80, mouth=.35, breath=-.9, roll=.1), k(4.20, mouth=0, roll=-.15), k(4.55, N(.285, .600, h='hold'), roll=0, looky=-.7, head=12), k(4.75, N(.290, .580)), k(5.00, N(.150, .560, h='open'), roll=.1), k(5.12, N(.120, .575)), k(5.45, N(.205, .545, h='fist'), F(.345, .555), roll=0, lean=2, bend=8, head=9)]
    return lap(5.8, *keys)


@asset('HC-MOT-177', 'Cúi thổi lửa nhóm bếp', era='ALL', who='HC-CHR-002', lua=(.56, .06), bung=5.05,
       basis='nhóm bếp ẩm: chống tay cúi sát, hít sâu qua mũi quay đi, thổi dài má phồng, khói vào mắt, lửa bén thì ngả ra mặt sáng lên')
def thoi_lua():
    return lap(7.0, k(0, QUY, N(.425, .035, h='flat'), F(.545, .055, h='flat'), lean=66, bend=16, neck=-4, head=-8, looky=-.35, lookx=.7, lid=.9, brow=-.1, roll=0, shrug=.35, breath=0, mouth=0, yaw=.42, smile=0),
               k(.55, yaw=.05, breath=1.5, shrug=.7, head=-12), k(.85, yaw=.45, head=-4, lean=69), k(1.05, mouth=.45, brow=-.4, lid=.6), k(1.95, breath=-1.2, shrug=.2, mouth=.35), k(2.10, mouth=0),
               k(2.55, yaw=.05, breath=1.6, shrug=.8, head=-12, lid=.9), k(2.85, yaw=.45, head=-4, lean=70), k(3.05, mouth=.5, brow=-.6, lid=.5), k(3.75, breath=-1.2, mouth=.35, shrug=.2), k(3.90, mouth=0),
               k(4.10, yaw=-.20, lid=.04, roll=.35, lean=58, head=-14, brow=-.5), k(4.30, F(.545, .055), bend=22, mouth=.2), k(4.45, bend=16, mouth=0), k(4.70, yaw=.42, roll=0, lid=.7),
               k(5.05, lid=1.25, brow=.6, head=-8), k(5.50, N(.240, .300, h='relax'), F(.330, .310, h='open'), lean=30, bend=9, neck=4, head=0, shrug=0, breath=.9, smile=.6, lid=.9, brow=.2, looky=-.5), k(6.2, breath=-.5, smile=.45), k(6.7, N(.385, .080), F(.450, .090), smile=.1, lean=52, bend=14, neck=0, head=-4))


@asset('HC-MOT-178', 'Hơ tay trên lửa', era='ALL', who='HC-CHR-013', lua=(.55, .10),
       basis='sưởi nhờ lửa chung: chìa lòng bàn tay, lật mu, xoa, rụt lại vì nóng quá, áp hai tay ấm lên má')
def ho_tay():
    return lap(7.0, k(0, XOM, N(.335, .320, h='flat'), F(.390, .335, h='flat'), lean=14, bend=17, neck=7, head=5, looky=-.45, lookx=.6, lid=.7, shrug=.55, roll=0, breath=0, brow=0, mouth=0, smile=0, yaw=.40),
               k(.9, N(.345, .330), F(.400, .345), breath=.8), k(1.5, N(.330, .312, h='open'), F(.388, .328, h='open'), breath=-.4), k(2.2, N(.350, .300, h='flat'), F(.405, .315, h='flat'), lean=18), k(2.42, N(.270, .350), F(.300, .372), lean=9, lid=1.2, brow=.5, shrug=.9), k(2.65, brow=0, smile=.3, lid=.75, shrug=.5),
               k(2.85, N(.285, .355), F(.292, .378)), k(3.00, N(.300, .372), F(.278, .360)), k(3.15, N(.280, .355), F(.296, .378)), k(3.30, N(.300, .372), F(.278, .360)), k(3.45, N(.282, .355), F(.296, .378)),
               k(3.95, N(.175, .478, .2, 'flat'), F(.238, .490, .2, 'flat'), head=10, neck=9, lid=.10, breath=1.2, shrug=.8), k(5.0, breath=-.9, smile=.45, shrug=.4), k(5.4, lid=.5), k(5.9, N(.320, .325), F(.375, .340), lookx=.9, looky=.1, lid=.85, head=0, smile=.2), k(6.6, lookx=.6, looky=-.45, head=5, smile=0, shrug=.55))


@asset('HC-MOT-179', 'Vẽ bằng que trên đất, xóa bằng bàn tay', era='ALL', who='HC-CHR-043', dau=(.45, .70), xoa=4.55,
       basis='trẻ vẽ trên đất: lưỡi thò theo nét, nghiêng đầu ngắm, chấm hai con mắt, thấy sai thì lấy bàn tay xoa đi vẽ lại')
def ve_dat():
    keys = [k(0, XOM, N(.260, .230, h='hold'), F(.175, .270, h='relax'), lean=17, bend=19, neck=7, head=10, looky=-.8, lookx=.45, lid=.95, roll=.10, shrug=.1, breath=0, brow=0, mouth=.06, yaw=.40, smile=0)]
    for i in range(9):
        a = math.tau * i / 8 + 1.6
        keys.append(k(.20 + i * .20, N(.305 + .055 * math.cos(a), .215 + .030 * math.sin(a)), lean=20 + 3 * math.cos(a), roll=.10 + .10 * math.sin(a)))
    keys += [k(2.20, N(.290, .260), mouth=0), k(2.32, N(.292, .205)), k(2.44, N(.300, .255)), k(2.60, N(.328, .250)), k(2.72, N(.330, .205)), k(2.86, N(.320, .260)),
             k(3.20, N(.230, .270), lean=9, head=4, roll=.55, lid=1.05), k(3.75, roll=-.45), k(4.00, brow=-.5, smile=-.4), k(4.30, F(.330, .060, h='flat'), lean=32, bend=22, roll=0, head=6), k(4.55, F(.410, .035)), k(4.72, F(.320, .035)), k(4.90, F(.415, .035)), k(5.08, F(.330, .040)),
             k(5.50, F(.175, .270, h='relax'), lean=17, bend=19, head=10, brow=.1, smile=.2), k(5.75, F(.190, .330)), k(5.88, F(.170, .280)), k(6.0, F(.190, .325)), k(6.3, F(.175, .270), mouth=.06, smile=0, roll=.1)]
    return lap(6.6, *keys)


@asset('HC-MOT-180', 'Viết phấn lên bảng, lùi xem, ngoảnh xuống lớp', era='ALL', who='HC-CHR-035', bang=(.37, .84),
       basis='cô giáo viết bảng: tay trượt ngang nhấp nhô từng chữ, chấm mạnh cuối dòng, xuống dòng, phủi phấn, ngoảnh lại lớp')
def viet_bang():
    keys = [k(0, chan((-.070,), (.080,)), F(.300, .860, h='hold'), N(-.060, .520, h='relax'), rx=-.020, ry=0, lean=0, bend=2, neck=4, head=-6, looky=.45, lookx=.7, lid=.9, roll=0, shrug=.3, breath=0, brow=0, mouth=0, yaw=.50, smile=0, nb=-1)]
    for i in range(9):
        keys.append(k(.15 + i * .17, F(.300 + .0085 * i, .868 if i % 2 else .842), rx=-.020 + .004 * i))
    keys += [k(1.85, F(.350, .860)), k(1.95, F(.372, .842)), k(2.05, F(.355, .855)), k(2.40, F(.295, .765), head=-2, looky=.2, rx=-.016)]
    for i in range(7):
        keys.append(k(2.55 + i * .17, F(.297 + .0085 * i, .770 if i % 2 else .744), rx=-.016 + .004 * i))
    keys += [k(4.00, F(.250, .560, h='open'), N(.200, .555, h='open'), rx=-.050, lean=-4, looky=.35, head=-6, shrug=0), k(4.18, F(.225, .585), N(.225, .545)), k(4.36, F(.250, .560), N(.200, .570)), k(4.54, F(.225, .585), N(.225, .545)),
             k(5.00, F(.130, .520, h='relax'), N(.035, .500, h='relax'), yaw=-.50, lookx=-.7, looky=-.25, head=2, brow=.5, smile=.35, lid=1, roll=.1), k(5.55, mouth=.18), k(5.70, mouth=.05), k(5.85, mouth=.18), k(6.0, mouth=0, breath=.6), k(6.4, brow=.2, smile=.2), k(6.75, yaw=.50, lookx=.7, looky=.45, brow=0, smile=0, roll=0)]
    return lap(7.0, *keys)


# ================================================================ cử chỉ chăm nhau
DI_181 = ((1.62, .2225, .80), (3.32, .4425, .80))


@asset('HC-MOT-181', 'Phát thẻ, phát giấy dọc hàng', era='ALL', who='HC-CHR-002', base='HC-MOT-010', phat=(1.05, 2.75, 4.45), kem=lenh(DI_181),
       basis='phát từng người: rút tờ trên cùng, nhìn mặt mới đưa, bước ngang một bước; người cuối thì hết, xòe tay lật xấp giấy')
def phat_the():
    def dua(t, x, het=False):
        return [k(t - .45, N(.215 + x, .570, h='hold'), F(.185 + x, .545, h='hold'), looky=-.55, lookx=.2, head=9, lean=5), k(t - .25, N(.250 + x, .600)),
                k(t, N(.385 + x, .610), lean=10, head=-1, looky=.05, lookx=.7, brow=.3), k(t + .28, N(.375 + x, .605, h='open'), smile=.25), k(t + .52, N(.250 + x, .570), smile=.05, brow=0, lean=4)]
    return theo(DI_181, cu(6.4, k(0, BUONG, rx=0, lean=3, bend=5, neck=7, head=2, yaw=.42, lookx=.3, looky=0, lid=.95, brow=0, smile=0, roll=0, shrug=0, breath=0, mouth=0), *dua(1.05, 0),
              *buoc(1.62, .40, (-.05, .055), ('f', .275), ('n', .170), lift=.028, nhon=6, ry=-.012, nhun=.006), *dua(2.75, .22),
              *buoc(3.32, .40, (.170, .275), ('f', .495), ('n', .390), lift=.028, nhon=6, ry=-.012, nhun=.006),
              k(4.10, F(.625, .545, h='hold'), N(.655, .575, h='hold'), looky=-.6, lookx=.2, head=11, lean=6), k(4.45, N(.690, .570)), k(4.62, N(.660, .585), brow=.5, lid=1.25), k(4.80, F(.610, .600), N(.680, .555), roll=.25), k(5.00, F(.620, .530), roll=-.2),   # lật xấp, hết rồi
              k(5.40, Nv(.190, -.130, .1, 'open'), Fv(.250, -.120, .1, 'open'), shrug=1.1, lean=0, head=2, looky=0, lookx=.7, roll=.35, sad=.4, smile=-.2, brow=.7), k(6.1, shrug=.7), fade=.3))


@asset('HC-MOT-182', 'Chải tóc, cắt tóc cho người ngồi', era='ALL', who='HC-CHR-017', base='HC-MOT-016', cach=.36, cat=(3.05, 3.45),
       basis='người thân cắt tóc cho nhau: tay trái giữ đỉnh đầu, lược đi từ đỉnh xuống gáy ba đường, tỉa hai nhát, phủi vai, nghiêng ngắm')
def chai_toc():
    return cu(6.6, k(0, BUONG, lean=3, bend=5, neck=7, head=4, yaw=.40, lookx=.4, looky=-.2, lid=.9, brow=0, smile=.1, roll=0, shrug=0, breath=0, rx=0, mouth=0),
              k(.55, F(.385, .783, h='flat'), N(.290, .788, h='hold'), lean=9, bend=9, head=8, looky=-.45), k(.75, N(.320, .803)), k(1.05, N(.260, .678)), k(1.20, N(.235, .648)), k(1.45, N(.330, .808)), k(1.75, N(.265, .678)), k(1.90, N(.240, .643)), k(2.15, N(.335, .808), smile=.3), k(2.50, N(.260, .668)),
              k(2.85, N(.270, .683, h='hold'), F(.320, .693, h='hold'), head=12, brow=-.2, lid=.75, rx=.010, smile=0), k(3.05, N(.283, .678)), k(3.18, N(.267, .686)), k(3.45, N(.285, .668)), k(3.58, N(.269, .678)),
              k(4.00, F(.385, .608, h='flat'), N(.235, .628, h='flat'), head=8, brow=0, lid=.9), k(4.15, F(.415, .588), N(.205, .613)), k(4.32, F(.380, .613), N(.240, .628)), k(4.47, F(.417, .588), N(.205, .613)),
              k(4.95, F(.365, .598), N(.245, .608), lean=-1, bend=3, rx=-.025, roll=.5, head=4, smile=.45), k(5.5, roll=-.3, breath=.7), k(5.95, roll=0, sad=.45, smile=.35), k(6.3, F(.355, .628, h='open')), fade=.35)


@asset('HC-MOT-183', 'Khoác áo cho người khác', era='ALL', who='HC-CHR-002', base='HC-MOT-016', cach=.30, khoac=1.95,
       basis='thấy người kia run: nâng áo bằng hai tay, choàng qua vai từ phía sau, kéo hai vạt lại, vuốt phẳng, vỗ nhẹ một cái')
def khoac_ao():
    return cu(5.8, k(0, BUONG, lean=2, bend=4, neck=7, head=3, yaw=.38, lookx=.5, looky=0, lid=.9, brow=0, smile=0, roll=0, shrug=0, breath=0, rx=0, sad=.2, mouth=0),
              k(.55, N(.185, .560, h='hold'), F(.255, .575, h='hold'), looky=-.4, head=7), k(1.05, N(.150, .830), F(.260, .850), lean=-3, bend=1, head=-1, looky=.1, breath=1., shrug=.5), k(1.45, N(.225, .870), F(.350, .880), rx=.012, lean=5),
              k(1.95, N(.235, .765), F(.372, .760), lean=11, bend=8, shrug=.1, breath=-.5, head=6, looky=-.2), k(2.20, N(.238, .752), F(.370, .748)), k(2.65, N(.330, .660), F(.385, .655), lean=15, bend=10, rx=.020, head=8, looky=-.35), k(2.95, N(.352, .645), F(.372, .640), shrug=.2), k(3.20, N(.345, .652), F(.376, .648)),
              k(3.65, N(.250, .745, h='flat'), F(.360, .745, h='flat'), lean=9, bend=7), k(4.05, N(.255, .640), F(.365, .650), looky=-.2), k(4.45, N(.245, .770), smile=.35), k(4.60, N(.248, .745)), k(4.95, roll=.25, lookx=.7, looky=.15, sad=.3), k(5.5, N(.220, .700)), fade=.35)


@asset('HC-MOT-184', 'Cởi mũ ôm trước ngực', era='ALL', who='HC-CHR-002', base='HC-MOT-010', coi=1.0, dat=2.05,
       basis='tỏ lòng kính, xin lỗi hay báo tin buồn: tay đưa lên vành mũ, nhấc khẽ, hạ xuống áp ngực, tay kia úp lên, đầu cúi theo sau')
def coi_mu():
    return cu(5.4, k(0, BUONG, lean=2, bend=3, neck=6, head=0, yaw=.38, lookx=.5, looky=0, lid=1, brow=0, smile=0, sad=0, roll=0, shrug=0, breath=0, mouth=0),
              k(.40, F(.255, .800, h='open'), looky=.1), k(.80, F(.205, .985, h='hold'), head=4, lid=.8), k(1.00, F(.205, .985)), k(1.25, F(.275, 1.010), head=2), k(1.60, F(.300, .800), head=5, looky=-.3), k(2.05, F(.165, .600, h='hold'), lean=4, bend=8, shrug=.1), k(2.45, N(.150, .570, h='flat'), head=9, looky=-.5),
              k(3.05, lean=9, bend=13, neck=9, head=17, lid=.15, sad=.7, breath=-.7), k(4.0, breath=.7), k(4.45, lid=.75, head=6, lookx=.5, looky=.15, lean=5, bend=8, sad=.85), k(5.0, breath=-.3), fade=.35)


@asset('HC-MOT-185', 'Đội và chỉnh mũ cho ngay ngắn', era='ALL', who='HC-CHR-002', base='HC-MOT-010', doi=1.0,
       basis='sửa soạn trước lúc gặp ai: đặt mũ bằng hai tay, ấn xuống, xoay lệch rồi xoay lại, kéo vành, hất cằm thử dáng, vuốt vạt áo')
def doi_mu():
    return cu(5.0, k(0, BUONG, lean=2, bend=3, neck=6, head=0, yaw=.36, lookx=.4, looky=0, lid=1, brow=0, smile=0, roll=0, shrug=0, breath=0, mouth=0),
              k(.45, N(.120, .860, .1, 'hold'), F(.260, .880, .1, 'hold'), looky=.3, head=-3), k(.80, N(-.015, 1.030, .1), F(.205, 1.035, .1), shrug=.8, looky=.6), k(1.00, N(-.015, .985, .1), F(.200, .990, .1), head=5, neck=9, lid=.5, looky=0), k(1.15, N(-.015, .995, .1), F(.200, 1.0, .1), head=2, neck=6, lid=1),
              k(1.50, N(-.030, .960, .1), F(.200, 1.005, .1), roll=-.45, brow=.4), k(1.95, N(-.010, 1.005, .1), F(.205, .960, .1), roll=.35), k(2.30, N(-.020, .980, .1), F(.200, .985, .1), roll=0, brow=0),
              k(2.48, N(.150, .740, h='relax'), F(.215, .965)), k(2.74, N(.010, .470), F(.235, .945, h='hold'), shrug=.1), k(2.85, F(.240, .925), head=6), k(3.10, F(.255, .900, h='open'), yaw=.10, head=-8, lid=.6, smile=.4, brow=.35),
              k(3.45, yaw=.55), k(3.75, N(.075, .640, h='flat'), F(.140, .640, h='flat'), yaw=.36, head=8, looky=-.6, lid=.9, smile=.15, brow=0), k(4.10, N(.070, .500), F(.135, .505), breath=1.2, lean=-1), k(4.55, BUONG, head=-2, looky=.05, lookx=.6, breath=.9, smile=.2), fade=.3)


@asset('HC-MOT-186', 'Tháo giày đổ sỏi, xỏ lại', era='ALL', who='HC-CHR-002', base='HC-MOT-005', do=2.35,
       basis='dừng giữa chặng đường dài: gác chân, tuột giày bằng hai tay, dốc ngược gõ ba cái, ngó vào, bóp bàn chân, xỏ lại dậm thử')
def do_soi():
    gac = chan(None, (.105, .270, -28))
    return cu(7.2, k(0, NGOI, N(.175, .355), F(.235, .360), lean=4, bend=9, neck=8, head=4, yaw=.38, lookx=.3, looky=-.3, lid=.9, brow=0, mouth=0, roll=0, shrug=0, breath=0, smile=0),
              k(.55, gac, N(.130, .330, h='open'), F(.205, .335, h='open'), lean=14, bend=17, head=10, looky=-.7),
              k(.85, N(.095, .300, h='hold'), F(.205, .300, h='hold'), shrug=.3), k(1.15, N(.110, .305), F(.215, .305), brow=-.5, lid=.5, shrug=.7), k(1.40, N(.205, .400), F(.275, .415), lean=5, bend=11, brow=.2, lid=1, shrug=.1),
              k(1.90, F(.330, .560), N(.255, .500, h='flat'), lean=2, looky=-.2, head=3, lookx=.6), k(2.15, F(.330, .520)), k(2.25, F(.335, .560)), k(2.35, F(.330, .515)), k(2.45, F(.335, .558)), k(2.55, F(.330, .515)), k(2.68, F(.335, .555)),
              k(3.00, F(.285, .640), lookx=.5, looky=-.1, lid=1.25, roll=.3, brow=.4), k(3.40, F(.330, .600), lid=.5, roll=-.1, brow=-.3, head=-3),
              k(3.85, F(.300, .420, h='hold'), N(.125, .300, h='hold'), lean=13, bend=16, head=9, looky=-.7, roll=0, lid=.8, brow=0), k(4.10, N(.120, .312)), k(4.35, N(.130, .295), breath=1.), k(4.60, N(.120, .312), lid=.3, breath=-1., mouth=.08), k(4.90, mouth=0, lid=.85),
              k(5.35, F(.215, .300), N(.105, .300, h='hold'), lean=16), k(5.60, F(.200, .290), N(.095, .292), shrug=.6, brow=-.4), k(6.05, chan(None, (.235, .060, 0)), N(.175, .355, h='relax'), F(.235, .360, h='relax'), lean=5, bend=9, head=6, shrug=0, brow=0), k(6.22, chan(None, (.235, 0, 0))), k(6.42, chan(None, (.235, .050, 0))), k(6.56, chan(None, (.235, 0, 0)), smile=.3), k(6.9, looky=0, lookx=.6, head=0), fade=.35)


@asset('HC-MOT-187', 'Hà hơi xoa tay', era='ALL', who='HC-CHR-002', base='HC-MOT-003', ha=.95, vfx=(('HC-VFX-006', 74, -240, .95, 2.4),),
       basis='tay cóng: khum hai bàn sát môi, hà hơi dài, xoa nhanh, kẹp vào nách, nhún gối cho ấm; đi cùng làn hơi HC-VFX-006 đặt ở miệng đúng giây hà')
def ha_hoi():
    keys = [k(0, BUONG, lean=4, bend=8, neck=9, head=5, shrug=.6, yaw=.50, lookx=.3, looky=-.2, lid=.8, mouth=0, brow=0, roll=0, breath=0, ry=0, smile=0, nb=-1, fb=1), k(.34, N(.170, .560, h='open'), F(.300, .475, h='open'), fb=1), k(.38, fb=-1),
            k(.62, N(.222, .772, 0, 'open'), F(.262, .800, 0, 'open'), head=11, neck=11, looky=-.6), k(.80, breath=1.6, shrug=1.05, head=7), k(.95, mouth=.45, lid=.40, head=13), k(1.70, breath=-1.3, shrug=.5, mouth=.35, head=15), k(1.90, mouth=0)]
    for i in range(9):
        s = 1 if i % 2 else -1
        keys.append(k(2.2 + i * .13, N(.232 + .022 * s, .640 + .016 * s, 0, 'flat'), F(.262 - .022 * s, .652 - .016 * s, 0, 'flat'), lid=.8, roll=.06 * s, head=8, shrug=.45 + .15 * s))
    keys += [k(3.75, N(.165, .600, h='fist'), F(.215, .555, h='fist'), shrug=1.0, head=8, roll=0, bend=11), k(3.90, ry=-.030), k(4.06, ry=0), k(4.22, ry=-.030), k(4.38, ry=0), k(4.54, ry=-.030), k(4.70, ry=0, lid=.5, breath=1.), k(5.05, breath=-.6, smile=.15, lookx=.6, looky=0), k(5.30, F(.270, .440, h='relax'), fb=-1), k(5.34, fb=1), k(5.6, fb=1)]
    return cu(5.6, *keys, fade=.25)


@asset('HC-MOT-188', 'Cúi gập, tay áp đùi kiểu Nhật', era='ALL', who='HC-CHR-034', base='HC-MOT-010', day=1.15, len_=2.75,
       basis='lễ cúi Nhật Bản: chân khép, lòng tay trượt dọc mặt đùi tới sát gối, lưng và cổ một đường, giữ ở đáy, lên chậm hơn lúc xuống')
def cui_nhat():
    return cu(4.6, k(0, chan((-.022,), (.028,)), N(.000, .462, h='flat'), F(.070, .458, h='flat'), lean=0, bend=1, neck=4, head=0, yaw=.50, lookx=.6, looky=0, lid=1, rx=0, shrug=0, breath=0, roll=0, sad=0, nb=-1, fb=-1),
              k(.35, breath=.9, lean=-2), k(.72, N(-.020, .420), F(.030, .415), lean=22, rx=-.034), k(1.15, N(.004, .345), F(.044, .340), lean=57, bend=6, neck=0, head=0, rx=-.080, lid=.10, looky=-.6, breath=-.6), k(1.30, lean=59), k(1.50, lean=57.5), k(2.75, lean=57.5, breath=.2),
              k(3.35, N(-.020, .420), F(.030, .415), lean=24, rx=-.036), k(3.85, N(.000, .462), F(.070, .458), lean=0, bend=1, neck=6, head=3, rx=0, lid=.7, looky=-.35, breath=.7), k(4.2, head=0, neck=4, lid=1, looky=0), fade=.28, tre=.95)


@asset('HC-MOT-189', 'Ôm chầm rồi mới tin là thật', era='ALL', who='HC-CHR-002', base='HC-MOT-010', cach=.30, cham=1.05,
       basis='gặp lại: khựng, lao tới, vòng tay siết, mắt nhắm, vỗ lưng, đẩy ra nhìn mặt, rồi ôm lại lần nữa chặt hơn')
def om_cham():
    return cu(6.2, k(0, BUONG, chan((-.05,), (.055,)), rx=0, ry=0, lean=2, bend=3, neck=6, head=0, yaw=.40, lookx=.7, lid=1.2, brow=.5, mouth=.1, sad=0, smile=0, shrug=0, roll=0, breath=.8, looky=0, tnp=0, tfp=0),
              k(.45, Nv(.180, -.100, .1, 'open'), Fv(.245, -.080, .1, 'open'), lean=-3, sad=.5), k(.80, chan((-.05, 0, 22), (.115,)), Nv(.250, -.010, .1, 'open'), Fv(.290, .010, .1, 'open'), rx=.040, lean=8),
              k(1.05, N(.335, .660, h='flat'), F(.372, .780, h='flat'), rx=.060, lean=14, bend=9, head=11, neck=12, roll=.35, lid=.05, mouth=0, shrug=.7, brow=.2), k(1.25, N(.315, .650), F(.350, .770), lean=12), k(2.0, breath=-1., shrug=.9, sad=.8),
              k(2.30, N(.345, .690)), k(2.42, N(.318, .660)), k(2.62, N(.345, .690)), k(2.74, N(.318, .660)),
              k(3.30, N(.290, .735, h='hold'), F(.330, .745, h='hold'), rx=.010, lean=-2, bend=3, head=0, neck=5, roll=0, lid=1.2, brow=.7, shrug=.1, breath=1., lookx=.7, smile=.3), k(3.70, lookx=.3, looky=-.15), k(4.00, lookx=.9, looky=.15, smile=.6, sad=.8, mouth=.12),
              k(4.45, N(.330, .640, h='flat'), F(.368, .800, h='flat'), rx=.062, lean=16, bend=11, head=14, neck=13, roll=-.4, lid=.03, shrug=1.1, mouth=0, breath=-1.), k(5.0, N(.312, .635), F(.350, .790), breath=.6), k(5.8, breath=-.8), fade=.35)
