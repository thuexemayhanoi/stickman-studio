"""Đạo cụ HC-PRP-001..028 và 035 phần dành cho ba đoạn thử: lán thợ Pháp 1917, Hàm Đan thế kỷ 3 TCN, ga ngầm giả tưởng.

Quy ước: gốc (0, 0) ở điểm chạm sàn, y âm là lên trên; người lớn cao khoảng 330, nên 2 đơn vị ≈ 1 cm.
Vật cầm tay: gốc ở lòng bàn tay, x dọc cẳng tay hướng ra ngoài. Vật treo: xem docstring.
"""
from ...core.registry import asset
from ._kit import *


# ================================================================ Thế chiến I
@asset('HC-PRP-001', 'Bàn viết thấp có đèn dầu, giấy, lọ mực', era='WW1', basis='bàn đóng từ ván thùng trong lán lính, dựng khái quát', w=176, h=228)
def ban_viet(g, den=True):
    """Mặt bàn cao 138, hợp dáng ngồi viết HC-MOT-006 cách hông 150; đèn lệch trái, xa mặt người viết ngồi bên phải."""
    contact(g, 0, 0, 90, 9, .5)
    g.limb([(-66, -26), (62, -112)], 8, 8, '#5f4833', outline=False)
    for x in (-76, 62):
        plank(g, x, -128, 15, 128, '#7a5d42', rot=0)
    plank(g, -68, -34, 134, 11, '#6d533b')
    plank(g, -84, -138, 168, 14, '#93714f')
    g.line([(-78, -137), (70, -137)], 2, '#d0ae80', .55)
    g.ellipse(-10, -131, 7, 3, '#4a3626', outline=False, shade_k=0)
    paper(g, [(-14, -146), (36, -148), (42, -139), (-12, -138)], '#e7dabb')
    paper(g, [(-4, -151), (46, -150), (50, -143), (-4, -144)], '#f3e9cf')
    letters(g, 58, -138, 4, 38, 'thư bàn', tie=False)
    ink_pot(g, -26, -138, .9)
    letters(g, -20, -36, 3, 60, 'thư kệ dưới')
    if den:
        oil_lamp(g, -58, -138, .98)


@asset('HC-PRP-002', 'Lá thư mở', era='WW1', basis='thư tay gấp tư thời Thế chiến I, chữ chỉ là vạch', w=64, h=84, held=True)
def la_thu(g, held=True, net=9, nhoe=False):
    """Cầm ở mép dưới; tờ giấy dựng theo cẳng tay. net: số dòng đã viết; nhoe: một góc mực nhòe vì ướt."""
    with g.at(4, 0, rot=24 + 1.6 * math.sin(g.t * 1.3)):
        paper(g, [(-26, -76), (28, -80), (31, -4), (-24, 0)], '#f1e6ca', net, 2.2, 'lá thư')
        for a, e in (((-25, -38), (29.5, -42)), ((1, -78), (3, -2))):            # nếp gấp tư
            g.line([a, e], 1.8, '#b9a67e', .8)
            g.line([(a[0] + 1.6, a[1] + 1.8), (e[0] + 1.6, e[1] + 1.8)], 1.2, '#fffaf0', .7)
        fill(g, L([(31, -4), (18, -3), (30, -18)]), ['#cdbd95', '#e3d6b4'])     # góc quăn
        if nhoe:
            g.ellipse(10, -26, 13, 10, '#6a7486', outline=False, shade_k=0, alpha=.35, blur=3)


@asset('HC-PRP-003', 'Bút sắt', era='WW1', basis='bút chấm mực quản gỗ ngòi thép', w=84, h=36, held=True)
def but_sat(g, held=True):
    """Gốc ở chỗ ba ngón cầm; ngòi hướng ra ngoài và chúc xuống giấy, quản gỗ ngả về sau."""
    with g.at(6, 2, rot=22):
        g.limb([(-52, 0), (-20, 0), (8, 0)], 5, 8.5, '#a2482f', outline=False)
        g.line([(-50, -1.6), (4, -2.2)], 1.8, '#e0977a', .8)
        g.limb([(6, 0), (15, 0)], 9, 8, '#b99a55', outline=False)
        g.poly([(14, -4), (21, -3.2), (32, 0), (21, 3.2), (14, 4)], '#8f989c', outline='#33383c', width=1.6, shade_k=0)
        g.line([(20, 0), (31, 0)], 1.2, '#2a2f33')
        g.ellipse(30, 0, 2.6, 2., '#1d2a3a', outline=False, shade_k=0)


@asset('HC-PRP-004', 'Lọ mực, hộp mực dấu và con dấu gỗ', era='WW1', basis='đồ bàn giấy văn phòng đầu thế kỷ 20; mặt dấu để trơn', w=168, h=66)
def dau_muc(g, dau=True):
    """Bộ đồ đặt trên mặt bàn: gốc là mặt bàn (HC-BG-004: y=704, depth=1.03 để nằm trước bàn). dau=False: con dấu đang ở trên tay người khác."""
    contact(g, 0, 0, 84, 6, .4)
    ink_pot(g, -56, 0, 1.55)
    ob(g, L([(-22, -12), (34, -12), (42, -44), (-14, -44)]), ['#8f9a9c', '#5c6668'], 2.2)     # hộp mực dấu mở nắp
    ob(g, R(-28, -14, 66, 14, 3), ['#a3adae', '#626c6e'], 2.4)
    fill(g, R(-23, -14, 56, 6, 2), ['#5c2433', '#3a1722'])
    if dau:
        with g.at(62, 0, rot=5):                                                 # dấu gỗ tay tròn
            ob(g, R(-17, -13, 34, 12, 2), ['#b98a58', '#7a5636'], 2.4, kind='go')
            g.rect(-15, -3, 30, 3.4, '#7a2c3a', outline=False, shade_k=0)
            ob(g, S([(-6, -13), (-5, -28), (-11, -42), (-8, -54), (0, -59), (8, -54), (11, -42), (5, -28), (6, -13)]), ['#c89a66', '#7d5836'], 2.4, (-10, 0), (10, 0))
            g.curve([(-5, -46), (-3, -53)], 2.6, '#f0cfa0', .8)


@asset('HC-PRP-005', 'Hộp thiếc đựng thư hai ngăn, nắp mở', era='WW1', basis='hộp bánh thiếc giữ thư, phổ biến đầu thế kỷ 20', w=150, h=128)
def hop_thiec(g, thu=(9, 6), mo=1.):
    """Hai ngăn: trái là thư đã đến, phải là thư chưa gửi. thu: số phong mỗi ngăn; mo: 0..1 độ mở nắp."""
    contact(g, 0, 0, 78, 8, .5)
    k = clamp(mo)
    if k > .05:                                                                   # nắp ngả ra sau, lòng nắp sáng
        h = 56 * k
        ob(g, L([(-56, -62), (62, -62), (70, -62 - h), (-48, -62 - h)]), ['#b9b39c', '#8d8a7a'], 2.6)
        ob(g, L([(-48, -67), (56, -67), (62, -56 - h), (-41, -56 - h)]), ['#d8d1b8', '#a9a48f'], 1.6)
        g.curve([(-30, -76 - h * .2), (0, -90 - h * .2), (34, -80 - h * .3)], 2.4, '#8a8674', .6)
    fill(g, L([(-64, -48), (64, -48), (62, -62), (-56, -62)]), ['#2c2a26', '#4a463c'])
    rnd = g.rng('thư hộp')
    for side, (x0, x1) in enumerate(((-58, -2), (6, 58))):                        # thư xếp đứng
        n = thu[side]
        for i in range(n):
            u = i / max(1, n - 1)
            x, h = lerp(x0 + 2, x1 - 16, u), rnd.uniform(20, 30)
            c = rnd.choice(('#e3d6b4', '#d3c196', '#efe4c8') if side == 0 else ('#f1e8d0', '#e9ddc0'))
            ob(g, L([(x, -46), (x + 17, -46), (x + 19 + rnd.uniform(-2, 3), -46 - h), (x + 2, -48 - h)]), [c, shade(c, -.12)], 1.5, ink='#7d6d50')
            if i == n - 1:
                g.rect(x + 9, -40 - h, 6, 7, '#a35442', outline=False, shade_k=0)
    front = L([(-66, -50), (66, -50), (62, 0), (-62, 0)])
    ob(g, front, ['#8fa08c', '#4f6052'], 2.8, kind='xuoc', a=.4)
    with g.clip(front):
        for x in (-30, 30):                                                       # hoa văn in phai, gỉ mép
            g.c.drawPath(O(x, -25, 17, 12), g.stroke_paint('#d9c78c', 2.2, .7))
            g.ellipse(x, -25, 6, 5, '#d9c78c', outline=False, shade_k=0, alpha=.7)
        for x, y, r in ((-60, -4, 14), (58, -44, 12), (20, 2, 10)):
            g.ellipse(x, y, r, r * .7, '#8a5638', outline=False, shade_k=0, alpha=.45, blur=3)
    ob(g, R(-70, -55, 140, 9, 3), ['#a8b8a4', '#6b7c6c'], 2.4)
    ob(g, R(-2, -60, 7, 12, 1), '#7f8f7c', 1.6)
    g.rect(-7, -52, 16, 12, '#c7a85a', outline='#4d3f22', width=1.8, r=3)


@asset('HC-PRP-006', 'Thùng gỗ đóng nan để ngồi viết', era='WW1', basis='thùng hàng quân nhu bằng ván thưa', w=122, h=88)
def thung_nan(g):
    """Mặt thùng cao 87, vừa dáng ngồi HC-MOT-006."""
    contact(g, 0, 0, 66, 8, .55)
    fill(g, R(-54, -80, 108, 78), ['#2a2019', '#1c1512'])
    rnd = g.rng('nan')
    for j in range(4):
        plank(g, -57 + rnd.uniform(-1.5, 1.5), -76 + j * 19.4, 114, 15.4, shade('#a07d58', rnd.uniform(-.14, .08)))
    for x in (-58, 44):
        plank(g, x, -80, 14, 80, '#8a6a49', rot=0)
        for y in (-69, -49, -30, -10):
            g.ellipse(x + 7, y, 2.2, 2.2, '#3c342d', outline=False, shade_k=0)
    plank(g, -61, -88, 122, 11, '#b08c64')
    g.line([(-56, -87), (54, -87)], 2, '#e0c294', .6)
    g.poly([(-26, -53), (6, -53), (6, -42), (-26, -42)], '#4a3a2c', outline=False, shade_k=0, alpha=.35)       # dấu sơn phai, không chữ
    g.line([(14, -53), (30, -42)], 4, '#4a3a2c', .35)


@asset('HC-PRP-012', 'Đôi giày há mõm và chăn gấp trên giường trống', era='WW1', basis='giường gỗ lán thợ, đồ của người đã mất được xếp lại; hư cấu', w=420, h=164)
def giuong_trong(g, giay='duoi'):
    """Giường khớp vị trí và cỡ giường của HC-BG-001: đặt tại mark 'giuong' là trùm kín giường vẽ sẵn. Mặt đệm cao 96.
    giay: 'duoi' đôi giày xếp ngay ngắn dưới đất sát mép giường | 'tren' đặt trên đệm cạnh chăn | None."""
    contact(g, 0, 0, 200, 12, .5)
    for x in (-192, 176):
        plank(g, x, -96, 17, 96, '#6d533b', rot=0)
    plank(g, 180, -160, 17, 160, '#7a5d42', rot=0)                                # thành đầu giường
    plank(g, -196, -80, 388, 19, '#7a5d42')
    ob(g, S([(-194, -78), (-196, -94), (-150, -100), (0, -98), (140, -100), (178, -98), (182, -80)]), ['#d3cab2', '#a39a84'], 2.6)
    for x in range(-176, 176, 26):                                                 # sọc vải đệm rơm
        g.line([(x, -97), (x + 3, -81)], 2.4, '#8593a0', .55)
    for x, y in ((-120, -80), (30, -80), (108, -80)):                              # rơm chòi ra
        g.curve([(x, y), (x + 5, y + 8), (x - 2, y + 15)], 1.6, '#c9ac62', .9)
    ob(g, S([(96, -98), (92, -114), (112, -126), (150, -128), (174, -118), (176, -100)]), ['#e6dfcc', '#b9b19b'], 2.4)      # gối lép
    for i, (w, dx) in enumerate(((132, 0), (128, 3), (131, -2), (124, 2))):         # chăn gấp vuông bốn lớp
        y = -100 - i * 13
        c = shade('#76808c', .05 * i - .06)
        x = -72 + dx
        ob(g, S([(x, y), (x - 4, y - 7), (x + 2, y - 14), (x + w, y - 14), (x + w + 4, y - 7), (x + w, y)]), [shade(c, .15), shade(c, -.18)], 2.4)
        g.line([(x + 8, y - 11), (x + w - 8, y - 11)], 1.8, shade(c, .4), .4)
    g.line([(-64, -146), (50, -146)], 3, '#c9b88a', .5)
    if giay:
        dx, dy = (0, 6) if giay == 'duoi' else (100, -99)
        if giay == 'duoi':
            contact(g, 0, 7, 78, 7, .6)
        for x, c in ((-34, '#5d4635'), (32, '#6a5140')):                            # mũi há, dây sờn, đế bong
            x += dx * .8
            ob(g, S([(x - 36, dy - 6), (x - 38, dy - 17), (x - 16, dy - 23), (x + 2, dy - 44), (x + 26, dy - 46), (x + 29, dy - 20), (x + 29, dy - 4)]), [shade(c, .26), shade(c, -.25)], 2.6)
            g.poly([(x + 3, dy - 43), (x + 25, dy - 45), (x + 22, dy - 38), (x + 6, dy - 37)], '#1d1512', outline=False, shade_k=0)
            g.poly([(x - 40, dy - 12), (x - 6, dy - 8), (x - 6, dy - 4), (x - 42, dy - 2)], '#1d1512', outline=False, shade_k=0)
            g.curve([(x - 43, dy - 1), (x - 12, dy + 1), (x + 30, dy - 1)], 5.4, '#3a2b21')
            for q in (-30, -22, -14):                                              # đinh đế thò
                g.line([(x + q, dy - 4), (x + q, dy - 9)], 1.6, '#a9a08c', .9)
            for k in range(3):
                g.line([(x - 9 + k * 6, dy - 26 - k * 6), (x + 3 + k * 6, dy - 22 - k * 6)], 2.2, '#cdbd95', .9)
            g.curve([(x + 8, dy - 38), (x - 8, dy - 34), (x - 16, dy - 12)], 1.8, '#cdbd95', .9)


# ================================================================ Hàm Đan, thế kỷ 3 TCN
@asset('HC-PRP-013', 'Thẻ tre lớn treo cổng kho', era='CQ', basis='thẻ tre khía răng làm chứng số lượng, theo thẻ kho thời Tần; nét mực là vạch trừu tượng', w=100, h=230)
def the_treo(g, khia=3, gio=1., rung=0.):
    """TREO CAO: gốc là TÂM thẻ, dây buộc xà ở y=−130, đáy thẻ y≈+92. khia: số nấc khía bên phải; gio: biên độ đung đưa; rung: 0..1 cú gõ."""
    r = gio * (2.1 * math.sin(g.t * 1.15) + 1.1 * math.sin(g.t * 2.02 + 1)) + 5 * rung * math.sin(g.t * 16)
    with g.at(0, -130, rot=r):
        for x in (-30, 30):
            g.curve([(x, -4), (x * .72, 24), (x * .5, 52)], 4, '#a88a5a')
        p = L([(-31, 44), (31, 44), (32, 218), (28, 223), (-28, 223), (-32, 218)])
        for i in range(khia):
            y = 92 + i * 34
            p = cut(p, L([(36, y - 9), (18, y), (36, y + 9)]))
        ob(g, p, ['#dcc084', '#c2a164', '#9c7d47'], 3.2, (-31, 0), (31, 0), kind='go', a=.4)
        for x in (-11, 9):                                                       # ba thanh tre ghép
            g.line([(x, 48), (x, 220)], 2.2, '#7d6135', .75)
        for y in (62, 204):
            g.line([(-31, y), (30, y)], 5, '#8a4a34')
            g.line([(-31, y - 1.6), (30, y - 1.6)], 1.6, '#d08a6a', .7)
        for x in (-15, 15):
            g.ellipse(x, 52, 4, 4, '#4d3a20', outline=False, shade_k=0)
        rnd = g.rng('nét thẻ')
        for x, n in ((-21, 6), (-1, 5)):                                          # vạch mực trừu tượng
            for i in range(n):
                y = 82 + i * 19
                g.line([(x - rnd.uniform(2, 6), y), (x + rnd.uniform(3, 7), y - rnd.uniform(-2, 3))], 3.2, '#2a2018', .85)
                if i % 2:
                    g.line([(x, y + 3), (x + rnd.uniform(-2, 2), y + 11)], 2.8, '#2a2018', .8)


@asset('HC-PRP-015', 'Chồng bao thóc xẹp', era='CQ', basis='bao vải gai; chồng xẹp là dấu kho cạn, hư cấu', w=440, h=118)
def bao_xep(g, lop=3):
    """Ba lớp bao rỗng vắt lên nhau, một bao còn lưng lửng tựa cạnh. lop: số lớp."""
    contact(g, 0, 0, 200, 12, .55)
    rnd = g.rng('bao xẹp')
    rows = (((-118, 0, 172), (52, 0, 182)), ((-66, -27, 176), (84, -28, 128)), ((-24, -55, 158),))
    for j, row in enumerate(rows[:lop]):
        for x, y, w in row:
            c = shade('#bfa67a', rnd.uniform(-.12, .10))
            h = 34
            p = S([(x - w * .50, y), (x - w * .53, y - h * .5), (x - w * .36, y - h * .92), (x - w * .1, y - h * .74), (x + w * .16, y - h * 1.04), (x + w * .40, y - h * .80), (x + w * .54, y - h * .44), (x + w * .50, y)])
            ob(g, p, [shade(c, .2), shade(c, -.32)], 2.8, kind='dat', a=.35)
            for k in (-.3, -.06, .2, .38):
                g.curve([(x + k * w, y - h * .85), (x + (k + .05) * w, y - h * .45), (x + (k - .02) * w, y - h * .08)], 2.4, shade(c, -.48), .6)
            g.curve([(x + w * .48, y - h * .3), (x + w * .58, y - h * .1), (x + w * .66, y - 2)], 7, shade(c, -.1))
            g.line([(x + w * .52, y - h * .34), (x + w * .55, y - h * .06)], 3.4, '#6b4d30')
    x, c = 168, '#b59b6c'
    ob(g, S([(x - 40, 0), (x - 46, -34), (x - 30, -72), (x - 12, -92), (x - 20, -112), (x + 2, -104), (x + 20, -114), (x + 14, -92), (x + 32, -66), (x + 40, -28), (x + 36, 0)]), [shade(c, .2), shade(c, -.34)], 3., (x - 40, -100), (x + 40, 0), kind='dat', a=.35)
    g.line([(x - 13, -92), (x + 15, -92)], 5, '#6b4d30')
    for k in (-14, 4, 20):
        g.curve([(x + k * .5, -86), (x + k * 1.2, -48), (x + k * 1.4, -8)], 2.4, shade(c, -.45), .55)
    for _ in range(16):
        q = rnd.gauss(30, 80)
        g.line([(q, rnd.uniform(-2, 6)), (q + 5, rnd.uniform(-2, 6))], 2.2, '#dcc072')


@asset('HC-PRP-016', 'Dao khắc thẻ của viên lại', era='CQ', basis='thư đao: dao nhỏ cạo sửa thẻ tre, đồ văn phòng của viên lại', w=88, h=44, held=True)
def dao_khac(g, held=True):
    """Đồ văn phòng để cạo nét mực. Chuôi vòng tròn ở phía tay, lưỡi ngắn tù hướng xuống mặt thẻ."""
    with g.at(4, 2, rot=20):
        g.c.drawPath(O(-28, 0, 8, 8), g.stroke_paint('#4d3f22', 7))
        g.c.drawPath(O(-28, 0, 8, 8), g.stroke_paint('#b49350', 4))
        g.limb([(-20, 0), (12, 0)], 9, 10, '#6a4a30', outline=False)
        for i in range(6):
            g.line([(-16 + i * 5, -4.6), (-13 + i * 5, 4.6)], 1.8, '#c9a56a', .85)
        ob(g, S([(12, -5), (34, -5), (41, -1), (38, 4), (12, 5)]), ['#c3b27c', '#84764a'], 1.8, (0, -5), (0, 5))
        g.line([(14, -2.6), (35, -2.6)], 1.4, '#f2e8c0', .8)


@asset('HC-PRP-017', 'Thẻ tre nhỏ', era='CQ', basis='thẻ tre đơn, khía cạnh; nét mực là vạch trừu tượng', w=104, h=52, held=True)
def the_nho(g, held=True, khia=2):
    """Cầm ở một phần ba đầu thẻ. khia: số nấc khía."""
    with g.at(0, 0, rot=-12):
        p = L([(-26, -8), (68, -8.5), (70, -6), (70, 6), (68, 8.5), (-26, 8)])
        for i in range(khia):
            p = cut(p, L([(22 + i * 15, 11), (27 + i * 15, 2.4), (32 + i * 15, 11)]))
        ob(g, p, ['#e4c98c', '#b7955a'], 2.2, (0, -8), (0, 8), kind='go', rot=90, a=.3)
        g.line([(-24, -5.4), (66, -5.8)], 1.6, '#fbeabb', .7)
        for i in range(6):
            x = -6 + i * 11
            g.line([(x, -3), (x + 5, -3 + (i % 3) * 1.6)], 2.2, '#2a2018', .85)
        g.ellipse(-19, 0, 2.4, 2.4, '#4d3a20', outline=False, shade_k=0)
        d, _ = ground_dir(g)
        g.curve([(-19, 0), (-19 + d[0] * 14 - 3, d[1] * 14), (-19 + d[0] * 30 + 2, d[1] * 30)], 2.2, '#8a4a34')


@asset('HC-PRP-018', 'Giỏ tre có nắp', era='CQ', basis='giỏ đan nan tre có quai, đồ gia dụng Chiến Quốc', w=104, h=118, held=True)
def gio_tre(g, held=True):
    """Gốc ở đỉnh quai; giỏ luôn buông thẳng đứng dù tay nghiêng, lắc nhẹ theo thời gian."""
    d, _ = ground_dir(g)
    ang = math.degrees(math.atan2(-d[0], d[1]))
    with g.at(0, 0, rot=ang + 2.2 * math.sin(g.t * 1.7)):
        g.curve([(-38, 50), (-32, 16), (0, 0), (32, 16), (38, 50)], 7.5, '#5a4025')
        g.curve([(-38, 50), (-32, 16), (0, 0), (32, 16), (38, 50)], 4., '#b08a52')
        body = S([(-43, 48), (-45, 72), (-36, 104), (-22, 112), (22, 112), (36, 104), (45, 72), (43, 48)])
        ob(g, body, ['#cda766', '#8a673a'], 2.8, (-44, 0), (44, 0))
        with g.clip(body):
            for j in range(7):
                for i in range(12):
                    if (i + j) % 2:
                        g.rect(-46 + i * 8, 50 + j * 9, 7.4, 7.6, shade('#a67f48', .18 - .035 * i), outline=False, shade_k=0, alpha=.85)
        ob(g, S([(-48, 50), (-42, 38), (-16, 27), (0, 25), (16, 27), (42, 38), (48, 50)]), ['#dcb875', '#9b7644'], 2.8)
        for k in (-.6, -.2, .2, .6):
            g.curve([(0, 27), (k * 34, 34), (k * 78, 49)], 2, '#7d5a30', .7)
        ob(g, R(-49, 48, 98, 7, 3), ['#c79f5e', '#7d5a30'], 2.)


@asset('HC-PRP-019', 'Que gõ của bé Tảo', era='CQ', basis='hư cấu: cành dâu gọt vỏ để gõ tường nghe rỗng đặc', w=128, h=30, held=True)
def que_go(g, held=True):
    """Cầm ở một phần tư đầu que, que hướng ra ngoài."""
    with g.at(0, 0, rot=-6):
        g.limb([(-28, 1), (10, 0), (52, 2), (92, -2)], 8, 5.5, '#b98f5c')
        for x, k in ((14, -1), (44, 1), (70, -1)):                                # mắt cành
            g.ellipse(x, k * 1.5, 4.4, 4, '#8f6a40', outline=False)
        g.limb([(-28, 1), (-10, .6)], 9, 9, '#8a4a34', outline=False)               # quấn vải đỏ bạc
        for x in (-25, -19, -13):
            g.line([(x, -3.6), (x + 2.4, 5)], 1.4, '#d59a7c', .8)
        g.ellipse(92, -2, 3.6, 3.4, '#ecd2a0', outline=False)


@asset('HC-PRP-020', 'Bàn thấp khắc thẻ, đèn đĩa dầu, đống mạt tre', era='CQ', basis='án thấp, đèn đĩa có chân kiểu Chiến Quốc; mạt tre do cạo thẻ', w=236, h=184)
def an_khac(g, den=True, the=7):
    """Mặt án cao 64. den: đèn đang cháy; the: số thẻ còn trên án."""
    contact(g, 0, 0, 108, 9, .55)
    c = '#7a4a34'
    for x, k in ((-80, -1), (80, 1)):                                             # chân án cong
        ob(g, S([(x - 9, -54), (x + 9, -54), (x + 8 + k * 2, -24), (x + 8 + k * 10, 0), (x - 8 + k * 10, 0), (x - 8 + k * 2, -26)]), [shade(c, .1), shade(c, -.25)], 2.6)
    ob(g, R(-104, -64, 208, 13, 3), ['#a06a4a', '#6d4230'], 2.8, kind='go', rot=90, a=.35)
    g.line([(-98, -63), (98, -63)], 2, '#dca47c', .55)
    rnd = g.rng('án')
    for i in range(the):                                                          # thẻ xếp lệch
        x = -92 + i * 8.6
        ob(g, L([(x, -67), (x + 52, -69 - i * .6), (x + 52, -74 - i * .6), (x, -72)]), shade('#d9bd80', rnd.uniform(-.14, .1)), 1.4, ink='#6b5228')
    fill(g, S([(-6, -64), (2, -76), (16, -86), (30, -78), (44, -64)]), ['#ecd9a4', '#bf9f62'])       # đống mạt trên án
    for _ in range(30):
        x, y = rnd.uniform(-6, 46), rnd.uniform(-84, -63)
        g.curve([(x, y), (x + rnd.uniform(-7, 7), y - rnd.uniform(2, 7)), (x + rnd.uniform(-11, 11), y + rnd.uniform(-2, 3))], 2., rnd.choice(('#f5e6b8', '#cfae6c', '#a98a50')), .95)
    for _ in range(26):                                                           # mạt vương dưới sàn
        x, y = rnd.gauss(20, 50), rnd.uniform(-4, 8)
        g.curve([(x, y), (x + 5, y - rnd.uniform(3, 8)), (x + rnd.uniform(6, 13), y)], 2., rnd.choice(('#ecd9a4', '#cfae6c')), .9)
    x = 76                                                                        # đèn đĩa chân cao
    ob(g, S([(x - 21, -64), (x - 17, -71), (x - 4, -75), (x - 4, -116), (x + 4, -116), (x + 4, -75), (x + 17, -71), (x + 21, -64)]), ['#8a7a4e', '#4f4428'], 2.4, (x - 18, 0), (x + 18, 0))
    ob(g, S([(x - 27, -126), (x - 21, -115), (x + 21, -115), (x + 27, -126)]), ['#a39058', '#5d5030'], 2.4)
    g.ellipse(x, -126, 27, 4.6, '#3d2f1a', outline='#5d5030', width=2, shade_k=0)
    if den:
        flame(g, x + 7, -126, 34, phase=.7)
        g.glow(x + 7, -140, 170, '#ffb04e', .5 + .06 * math.sin(g.t * 8.3) + .04 * math.sin(g.t * 19.7))
    else:
        g.curve([(x + 7, -127), (x + 9, -134), (x + 12, -136)], 2.4, '#2a2018')


# ================================================================ Ga ngầm giả tưởng
@asset('HC-PRP-026', 'Ống nghe có dây xoắn', era='WW3', basis='tổ hợp nghe của máy thoại bảo trì quay số', w=236, h=196, held=True)
def ong_nghe(g, held=True, day=(148., 74.)):
    """Khớp dáng áp tai HC-MOT-013: gốc ở giữa thân ống, loa tai về phía x dương, ống nói về phía x âm.
    day: điểm cuối dây xoắn so với tay, tính theo thế giới (x về trước mặt, y xuống); lõi tự tính khi hold có day_toi='day' (mốc cổ cắm của BG-020/022). None: dây buông tự do."""
    down, fwd = ground_dir(g)
    a, (dx, dy) = (-37., 9.), day or (10., 150.)
    e = (fwd[0] * dx + down[0] * dy, fwd[1] * dx + down[1] * dy)
    coil(g, a, e, down, 92 + 5 * math.sin(g.t * 1.1) if day else 4, 30 if day else 22)
    c = '#2f383c'
    ob(g, S([(-44, -6), (-24, -11), (0, -12), (24, -11), (44, -6), (42, 5), (20, 1), (0, 0), (-20, 1), (-42, 5)]), [shade(c, .28), shade(c, -.2)], 2.6, (0, -12), (0, 6))
    for x, w in ((38, 15), (-38, 14)):
        ob(g, S([(x - w, -4), (x + w, -4), (x + w * .95, 10), (x + w * .6, 17), (x - w * .6, 17), (x - w * .95, 10)]), [shade(c, .2), shade(c, -.3)], 2.6)
        g.ellipse(x, 16, w * .66, 3.2, '#8b9699', outline=False, shade_k=0)
    g.line([(-26, -8), (26, -8)], 2.2, '#9fb0b4', .7)


@asset('HC-PRP-027', 'Bản đồ tuyến tàu vẽ thêm bằng bút màu', era='WW3', basis='hư cấu: sơ đồ tuyến không có tên ga thật, phần vẽ thêm là nét trẻ con', w=336, h=250)
def ban_do(g, them=1., chan=True):
    """TREO: gốc là TÂM bảng (đặt y≈640 trên BG-019). chan: hai chân đứng tới sàn ở y=+200.
    them: 0..1 phần trẻ con vẽ thêm: tuyến mới nối qua sông sang bờ bên kia."""
    if chan:
        for x in (-128, 128):
            g.limb([(x, 90), (x, 204)], 9, 9, '#6f7b80')
            g.limb([(x - 24, 206), (x + 24, 206)], 8, 8, '#59646a')
        contact(g, 0, 209, 160, 7, .4)
    ob(g, R(-160, -112, 320, 224, 6), ['#7c888c', '#525c60'], 3.)
    face = R(-149, -101, 298, 202, 3)
    ob(g, face, ['#f0ecdc', '#d6d0ba'], 1.8, ink='#59646a')
    with g.clip(face):
        g.curve([(18, -110), (40, -50), (24, 0), (46, 50), (30, 110)], 25, '#bfd3d6')        # sông
        lines = (('#c4573f', [(-140, -40), (-90, -40), (-60, -10), (-10, -10)]), ('#d29a34', [(-130, 60), (-80, 60), (-40, 20), (-40, -80)]),
                 ('#4f8094', [(-120, -84), (-100, -10), (-70, 30), (-10, 30)]))
        for c, q in lines:
            g.line(q, 6.5, c, cap='butt')
        for x, y in ((-140, -40), (-90, -40), (-60, -10), (-10, -10), (-130, 60), (-80, 60), (-40, 20), (-40, -80), (-120, -84), (-106, -32), (-10, 30)):
            g.ellipse(x, y, 5.6, 5.6, '#fbf8ec', outline='#3a4246', width=2.4, shade_k=0)
        for i in range(4):                                                        # chú giải chỉ là vạch
            g.line([(-140, 78 + i * 6), (-108 + (i * 13 % 17), 78 + i * 6)], 1.8, '#7d8486', .7)
        k = clamp(them)
        if k > 0:                                                                 # nét bút màu trẻ con
            def wax(pts, c, w, u0, u1):
                u = clamp((k - u0) / (u1 - u0))
                if u <= 0:
                    return
                m = max(2, round(len(pts) * u))
                rnd = g.rng(c + str(u0))
                q = [(x + rnd.uniform(-1, 1), y + rnd.uniform(-1, 1)) for x, y in pts[:m]]
                g.curve(q, w, c, .85)
                g.curve([(x + 1.6, y - 1.8) for x, y in q], w * .45, shade(c, .3), .6)
            curve = [(-10 + 124 * i / 22, -10 - 24 * math.sin(i / 22 * math.pi * 1.5) - 14 * i / 22) for i in range(23)]
            wax(curve, '#d2503c', 7.5, 0., .4)                                    # tuyến mới qua sông
            wax([(114 + 13 * math.cos(i * .5), -2 + 13 * math.sin(i * .5)) for i in range(15)], '#3f8a5c', 5, .35, .5)
            wax([(84, 66), (84, 36), (100, 20), (118, 36), (118, 66), (84, 66)], '#4a70b0', 5, .45, .65)          # nhà
            for i, x in enumerate((-30, 70, 134)):                               # ba người que nắm tay
                u0 = .6 + i * .1
                if k > u0:
                    y = 74 if i != 1 else 78
                    c = ('#b0573f', '#3f7a8a', '#8a5a9a')[i]
                    g.c.drawPath(O(x, y - 19, 5, 5), g.stroke_paint(c, 3))
                    for q in ([(x, y - 14), (x, y)], [(x, y), (x - 6, y + 13)], [(x, y), (x + 6, y + 13)], [(x - 9, y - 6), (x + 9, y - 9)]):
                        g.line(q, 3, c)
            if k > .85:
                g.c.drawPath(O(120, -78, 12, 12), g.stroke_paint('#e0a52e', 4.4))       # mặt trời
                for i in range(8):
                    a = i * math.tau / 8
                    g.line([(120 + 17 * math.cos(a), -78 + 17 * math.sin(a)), (120 + 24 * math.cos(a), -78 + 24 * math.sin(a))], 3.4, '#e0a52e')
        g.poly([(-149, -101), (-90, -101), (-149, -20)], '#ffffff', outline=False, shade_k=0, alpha=.16)
    for x, y in ((-143, -95), (143, -95), (-143, 95), (143, 95)):
        g.ellipse(x, y, 3.4, 3.4, '#8f9a9d', outline='#3a4246', width=1.4, shade_k=0)
    ob(g, R(60, 104, 70, 9, 2), ['#8d999d', '#59646a'], 2.)                        # máng để bút
    for i, c in enumerate(('#d2503c', '#4a70b0', '#3f8a5c')):
        g.limb([(68 + i * 19, 101), (81 + i * 19, 102)], 5, 5, c, outline=False)


@asset('HC-PRP-028', 'Túi đồ nghề mở nắp', era='WW3', basis='túi bạt thợ bảo trì', w=176, h=118)
def tui_do_nghe(g):
    contact(g, 0, 0, 78, 9, .55)
    c = '#7d6a48'
    fill(g, S([(-62, -56), (-52, -74), (52, -74), (62, -56), (50, -46), (-50, -46)]), ['#241f18', '#3c3426'])
    for x0, y0, x1, y1, w, col in ((-40, -50, -52, -100, 9, '#b5533d'), (-22, -50, -26, -92, 5, '#a9b2b5'), (20, -50, 32, -104, 8, '#4a7386'), (36, -50, 52, -88, 6, '#c79a45')):
        g.limb([(x0, y0), (lerp(x0, x1, .4), lerp(y0, y1, .4))], 5, 5, '#a9b2b5', outline=False)       # cán tua vít
        g.limb([(lerp(x0, x1, .4), lerp(y0, y1, .4)), (x1, y1)], w, w + 2, col, outline=True)
    for k, (x, col) in enumerate(((-2, '#2f3639'), (4, '#a5473a'))):               # cuộn dây và đồng hồ đo
        g.c.drawPath(O(x, -66, 17 - k * 5, 15 - k * 4), g.stroke_paint(col, 6))
    body = S([(-68, -4), (-74, -34), (-64, -58), (-30, -52), (0, -50), (30, -52), (64, -58), (74, -34), (68, -4), (0, 2)])
    ob(g, body, [shade(c, .22), c, shade(c, -.3)], 3., (-60, -58), (60, 0), kind='dat', a=.35)
    for x in (-36, 36):                                                            # túi con, quai da
        ob(g, S([(x - 21, -34), (x + 21, -34), (x + 19, -6), (x - 19, -6)]), [shade(c, .1), shade(c, -.2)], 2.2)
        ob(g, L([(x - 23, -36), (x + 23, -36), (x + 14, -22), (x - 14, -22)]), ['#8f7a54', '#6b583a'], 2.2)
        g.ellipse(x, -25, 3, 3, '#cdb06c', outline=False)
    ob(g, S([(-64, -58), (-88, -48), (-94, -22), (-80, -14), (-72, -34)]), ['#8f7a54', '#5f4e34'], 2.6)        # nắp túi lật sang bên
    g.curve([(-46, -56), (-34, -92), (0, -80), (34, -92), (46, -56)], 7, '#4a3826')
    g.curve([(-46, -57), (-34, -92), (0, -81), (34, -92), (46, -57)], 3, '#8a6a48')
    g.limb([(78, -4), (104, -5)], 6, 6, '#c79a45')                                  # bút thử rơi cạnh túi
    g.limb([(66, -4), (78, -4)], 3, 3, '#a9b2b5', outline=False)


@asset('HC-PRP-035', 'Hộp bút màu', era='WW3', basis='hộp thiếc bút sáp trẻ em, không nhãn', w=86, h=74, held=True)
def hop_but(g, held=True, but=('#d2503c', '#e0a52e', '#4f9a62', '#4a70b0', '#8a5a9a', '#e8e0cc')):
    """Gốc ở cạnh hộp chỗ bàn tay nắm; hộp luôn đứng thẳng, bút chĩa lên."""
    d, f = ground_dir(g)
    ang = math.degrees(math.atan2(-d[0], d[1]))
    with g.at(0, 0, rot=ang):
        with g.at(6, 4, rot=4):
            for i, c in enumerate(but):
                x, h = -27 + i * 10.8, (19, 27, 15, 24, 20, 11)[i % 6]
                ob(g, L([(x - 4.6, -18), (x + 4.6, -18), (x + 4.6, -20 - h), (x + 1.8, -29 - h), (x - 1.8, -29 - h), (x - 4.6, -20 - h)]), [shade(c, .16), shade(c, -.16)], 1.9)
                g.line([(x - 4, -19 - h), (x + 4, -19 - h)], 2, shade(c, -.4), .7)
            ob(g, L([(-36, -22), (36, -22), (33, 24), (-33, 24)]), ['#6f9aa6', '#3f6470'], 2.8, kind='xuoc', a=.35)
            ob(g, R(-38, -25, 76, 7, 2), ['#8fb4bd', '#557a86'], 2.)
            g.curve([(-24, 6), (-12, -6), (0, 6), (12, -6), (24, 6)], 4, '#f0dfae', .9)
            g.ellipse(24, 14, 5, 4, '#8a5638', outline=False, shade_k=0, alpha=.5)
