"""Đạo cụ HC-PRP-001..028 và 035 phần dành cho ba đoạn thử: lán thợ Pháp 1917, Hàm Đan thế kỷ 3 TCN, ga ngầm giả tưởng.

Quy ước: gốc (0, 0) ở điểm chạm sàn, y âm là lên trên; người lớn cao khoảng 330, nên 2 đơn vị ≈ 1 cm.
Vật cầm tay: gốc ở lòng bàn tay, x dọc cẳng tay hướng ra ngoài. Vật treo: xem docstring.
"""
from ...core.draw import ease
from ...core.registry import asset
from ._kit import *


# ================================================================ Thế chiến I
@asset('HC-PRP-001', 'Bàn viết thấp có đèn dầu, giấy, lọ mực', era='WW1', basis='bàn đóng từ ván thùng trong lán lính, dựng khái quát', w=176, h=228)
def ban_viet(g, den=True, viet=False, chong=4):
    """Mặt bàn cao 138, hợp dáng ngồi viết HC-MOT-006 cách hông 150; đèn lệch trái, xa mặt người viết ngồi bên phải.
    viet: True dọn chỗ trước mặt người viết: một tờ giấy trải phẳng x 12..82, chồng thư dạt vào giữa bàn (`chong` lá), hợp dáng HC-MOT-005."""
    contact(g, 0, 0, 90, 9, .5)
    g.limb([(-66, -26), (62, -112)], 8, 8, '#5f4833', outline=False)
    for x in (-76, 62):
        plank(g, x, -128, 15, 128, '#7a5d42', rot=0)
    plank(g, -68, -34, 134, 11, '#6d533b')
    plank(g, -84, -138, 168, 14, '#93714f')
    g.line([(-78, -137), (70, -137)], 2, '#d0ae80', .55)
    g.ellipse(-10, -131, 7, 3, '#4a3626', outline=False, shade_k=0)
    if viet:
        letters(g, -1, -138, chong, 27, 'thư bàn', tie=False)
        paper(g, [(23, -150), (79, -151), (84, -138), (16, -137)], '#f6ecd2', 0, 2.)
        for k, (a, e) in enumerate(((27, 68), (25, 74), (24, 52))):              # dòng chữ nhìn xiên trên tờ giấy
            g.line([(a, -147.4 + k * 2.9), (e, -147.8 + k * 2.9)], 1.4, '#5b4a3a', .8)
    else:
        paper(g, [(-14, -146), (36, -148), (42, -139), (-12, -138)], '#e7dabb')
        paper(g, [(-4, -151), (46, -150), (50, -143), (-4, -144)], '#f3e9cf')
        letters(g, 58, -138, 4, 38, 'thư bàn', tie=False)
    ink_pot(g, -26, -138, .9)
    letters(g, -20, -36, 3, 60, 'thư kệ dưới')
    if den:
        oil_lamp(g, -58, -138, .98)


@asset('HC-PRP-002', 'Lá thư mở', era='WW1', basis='thư tay gấp tư thời Thế chiến I, chữ chỉ là vạch', w=64, h=84, held=True)
def la_thu(g, held=True, net=9, nhoe=False, bang=False, dung=None, phong=False):
    """Cầm ở mép dưới; tờ giấy dựng theo cẳng tay. net: số dòng đã viết; nhoe: một góc mực nhòe vì ướt.
    bang: tấm ván nhỏ kê trên đùi có tờ giấy trải phẳng, tay xa giữ mép trước, luôn nằm ngang theo mặt đất: hợp HC-MOT-006 và bút HC-PRP-003 goc.
    phong: phong thư dán kín cầm ở mép trên, buông thẳng theo mặt đất. dung: (giây, px) chính phong ấy vừa rời tay, tụt xuống chừng ấy px trong chừng ấy giây
    rồi nằm yên (đặt làm đạo cụ; gốc là chỗ tay vừa cầm)."""
    if phong or dung:
        q = lambda f, u: (f, u)
        if dung:
            y = dung[1] * clamp(g.t / dung[0]) ** 2
            q = lambda f, u: (f, u + y)
        else:
            (dx, dy), (fx, fy) = ground_dir(g)
            q = lambda f, u: (fx * f + dx * u, fy * f + dy * u)
        ob(g, L([q(-19, -9), q(20, -12), q(22, 45), q(-17, 47)]), ['#fbf3dc', '#e2d3ae'], 2.2, ink='#6d5d42')
        for a, e in (((-13, 12), (4, 11)), ((-13, 20), (12, 18)), ((-12, 28), (7, 27))):
            g.line([q(*a), q(*e)], 1.8, '#5b4a3a', .85)
        g.poly([q(8, -6), q(17, -7), q(18, 5), q(9, 6)], '#a35442', outline=False, shade_k=0)      # tem
        return
    if bang:
        (dx, dy), (fx, fy) = ground_dir(g)
        q = lambda f, u: (fx * f - dx * u, fy * f - dy * u)                       # f: về trước mặt, u: lên trên
        ob(g, L([q(-78, 1), q(24, 7), q(25, 1), q(-78, -6)]), ['#a07a52', '#6d5036'], 2.2, kind='go')
        paper(g, [q(-60, 9), q(20, 14), q(18, 6), q(-72, 1)], '#f6ecd2', 0, 1.8)
        for k, (a, e) in enumerate(((-54, 8), (-57, -2), (-60, -26))):
            g.line([q(a, 7.8 - k * 2.2), q(e, 8.9 - k * 2.2 + .05 * e)], 1.3, '#5b4a3a', .8)
        return
    with g.at(4, 0, rot=24 + 1.6 * math.sin(g.t * 1.3)):
        paper(g, [(-26, -76), (28, -80), (31, -4), (-24, 0)], '#f1e6ca', net, 2.2, 'lá thư')
        for a, e in (((-25, -38), (29.5, -42)), ((1, -78), (3, -2))):            # nếp gấp tư
            g.line([a, e], 1.8, '#b9a67e', .8)
            g.line([(a[0] + 1.6, a[1] + 1.8), (e[0] + 1.6, e[1] + 1.8)], 1.2, '#fffaf0', .7)
        fill(g, L([(31, -4), (18, -3), (30, -18)]), ['#cdbd95', '#e3d6b4'])     # góc quăn
        if nhoe:
            g.ellipse(10, -26, 13, 10, '#6a7486', outline=False, shade_k=0, alpha=.35, blur=3)


@asset('HC-PRP-003', 'Bút sắt', era='WW1', basis='bút chấm mực quản gỗ ngòi thép', w=84, h=36, held=True)
def but_sat(g, held=True, goc=None, quan=52):
    """Gốc ở chỗ ba ngón cầm; ngòi hướng ra ngoài và chúc xuống giấy, quản gỗ ngả về sau.
    goc: độ ngòi chúc xuống so với hướng trước mặt, giữ nguyên theo mặt đất dù cẳng tay xoay; ngòi cách tay 30 px nên chạm được mặt giấy.
    quan: chiều dài quản sau tay, px; rút ngắn khi người viết cúi sát để quản không chạm cằm."""
    x, y, rot = 6, 2, 22
    if goc is not None:
        (dx, dy), (fx, fy) = ground_dir(g)
        a = math.radians(goc)
        x, y, rot = 0, 0, math.degrees(math.atan2(fy * math.cos(a) + dy * math.sin(a), fx * math.cos(a) + dx * math.sin(a)))
    with g.at(x, y, rot=rot):
        g.limb([(-quan, 0), (-20, 0), (8, 0)], 5, 8.5, '#a2482f', outline=False)
        g.line([(2 - quan, -1.6), (4, -2.2)], 1.8, '#e0977a', .8)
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
def hop_thiec(g, thu=(9, 6), mo=1., phan=None):
    """Hai ngăn: trái là thư đã đến, phải là thư chưa gửi. thu: số phong mỗi ngăn; mo: 0..1 độ mở nắp.
    phan: 'sau' (nắp, lòng hộp, thư) và 'truoc' (thành trước) đặt thành hai đạo cụ khác z để bàn tay thò được vào lòng hộp."""
    k = clamp(mo)
    if phan != 'truoc':
        contact(g, 0, 0, 78, 8, .5)
    if k > .05 and phan != 'truoc':                                                                   # nắp ngả ra sau, lòng nắp sáng
        h = 56 * k
        ob(g, L([(-56, -62), (62, -62), (70, -62 - h), (-48, -62 - h)]), ['#b9b39c', '#8d8a7a'], 2.6)
        ob(g, L([(-48, -67), (56, -67), (62, -56 - h), (-41, -56 - h)]), ['#d8d1b8', '#a9a48f'], 1.6)
        g.curve([(-30, -76 - h * .2), (0, -90 - h * .2), (34, -80 - h * .3)], 2.4, '#8a8674', .6)
    if phan != 'truoc':
        fill(g, L([(-64, -48), (64, -48), (62, -62), (-56, -62)]), ['#2c2a26', '#4a463c'])
    rnd = g.rng('thư hộp')
    for side, (x0, x1) in enumerate(((-58, -2), (6, 58))):                        # thư xếp đứng
        n = thu[side] if phan != 'truoc' else 0
        for i in range(n):
            u = i / max(1, n - 1)
            x, h = lerp(x0 + 2, x1 - 16, u), rnd.uniform(20, 30)
            c = rnd.choice(('#e3d6b4', '#d3c196', '#efe4c8') if side == 0 else ('#f1e8d0', '#e9ddc0'))
            ob(g, L([(x, -46), (x + 17, -46), (x + 19 + rnd.uniform(-2, 3), -46 - h), (x + 2, -48 - h)]), [c, shade(c, -.12)], 1.5, ink='#7d6d50')
            if i == n - 1:
                g.rect(x + 9, -40 - h, 6, 7, '#a35442', outline=False, shade_k=0)
    if phan == 'sau':
        return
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
def giuong_trong(g, giay='duoi', ao=None):
    """Giường khớp vị trí và cỡ giường của HC-BG-001: đặt tại mark 'giuong' là trùm kín giường vẽ sẵn. Mặt đệm cao 96.
    giay: 'duoi' đôi giày xếp ngay ngắn dưới đất sát mép giường | 'tren' đặt trên đệm cạnh chăn | None.
    ao: chỉ vẽ chiếc áo bông vá của chủ giường, không vẽ giường: 'khoac' khoác hờ trên vai người ngồi HC-MOT-005 (gốc giữa hai vai, mặt về +x, tay áo buông không),
    'phu' như 'khoac' nhưng đầu cảnh còn ở tay người đứng sau, .8 giây thì xuống tới vai; 'cam' vắt trên cẳng tay (cầm tay); 'gap' gấp vuông (cầm tay hoặc đặt lên chỗ nằm)."""
    if ao:
        c, va, ink = '#3b7a8c', '#dda63e', '#13262c'

        def mieng_va(x, y, w, h, rot):
            with g.at(x, y, rot=rot):
                ob(g, R(-w / 2, -h / 2, w, h, 2), [shade(va, .10), shade(va, -.16)], 2., ink='#5a3d12')
                for k in range(4):                                               # mũi khâu to, vụng
                    for sy in (-1, 1):
                        g.line([(-w / 2 + (k + .5) * w / 4, sy * (h / 2 - 3)), (-w / 2 + (k + .5) * w / 4, sy * (h / 2 + 4))], 1.8, '#f3e2b4', .95)
        if ao in ('khoac', 'phu'):
            u = 1. if ao == 'khoac' else ease(g.t / .8)
            tho = .8 * math.sin(g.t * 1.7)
            with g.at(-52 * (1 - u), -30 * (1 - u) - 16 * math.sin(math.pi * u) + tho, rot=9 * (1 - u)):      # từ tay người phủ, nhấc qua vai rồi thả xuống
                lay = 10 * (1 - u) * math.sin(g.t * 14)
                body = S([(-2, -17), (-24, -9), (-40, 14), (-48, 58), (-55 - lay, 108), (-50 - lay, 121), (-14, 124 + lay * .4), (20 + lay, 119), (27, 78), (31, 34), (33, 6), (20, -8), (8, -13)])
                ob(g, body, [shade(c, .16), shade(c, -.26)], 3.4, (-10, -20), (0, 124), ink=ink)
                g.curve([(-30, 26), (-37, 70), (-38, 116)], 2.6, shade(c, -.5), .7)
                g.curve([(24, 14), (20, 60), (13, 117)], 2.6, shade(c, -.5), .7)
                sleeve = [(-14, 6), (-17, 48), (-11 + lay * .6, 92)]               # tay áo không, buông thõng
                g.limb(sleeve, 31, 24, shade(c, .07), outline=ink)
                g.ellipse(-11 + lay * .6, 95, 12, 5, shade(c, -.55), outline=ink, width=2.4, shade_k=0)
                mieng_va(-17, 47, 24, 22, 5)
                ob(g, S([(-14, -17), (4, -21), (24, -13), (37, 4), (27, 13), (14, -3), (-4, -6), (-17, -5)]), [shade(c, .30), shade(c, -.05)], 2.8, ink=ink)      # cổ áo ôm gáy
            return
        if ao == 'cam':
            (dx, dy), (fx, fy) = ground_dir(g)
            q = lambda f, u: (fx * f + dx * u, fy * f + dy * u)
            v = 3 * math.sin(g.t * 1.9)
            ob(g, S([q(-46, -9), q(-8, -12), q(8, -7), q(13 + v, 48), q(10 + v, 112), q(-12 + v, 118), q(-40 + v, 113), q(-50 + v * .5, 50)]), [shade(c, .16), shade(c, -.26)], 3.2, q(0, -10), q(0, 118), ink=ink)
            g.limb([q(-40, 8), q(-45 + v, 78), q(-41 + v * 1.4, 140)], 27, 21, shade(c, .05), outline=ink)
            g.curve([q(-14, 4), q(-12 + v, 60), q(-15 + v, 110)], 2.6, shade(c, -.5), .7)
            with g.at(*q(-10 + v * .8, 62), rot=math.degrees(math.atan2(fy, fx))):
                mieng_va(0, 0, 26, 24, 6)
            return
        up = ground_dir(g) if ao == 'gap' else None                              # gấp vuông: nằm ngang theo mặt đất
        (dx, dy), (fx, fy) = up
        with g.at(0, 0, rot=math.degrees(math.atan2(fy, fx)), sy=1 if fx * dy - fy * dx > 0 else -1):
            for k, (w, lech) in enumerate(((94, 0), (90, 2), (86, -1))):
                y = 8 - k * 12
                ob(g, S([(-w / 2 + lech, y), (-w / 2 - 4 + lech, y - 6), (-w / 2 + lech, y - 13), (w / 2 + lech, y - 13), (w / 2 + 5 + lech, y - 6), (w / 2 + lech, y)]), [shade(c, .20 - .05 * k), shade(c, -.20)], 2.8, ink=ink)
            ob(g, S([(-22, -28), (-16, -37), (4, -39), (24, -36), (28, -28), (4, -25)]), [shade(c, .34), shade(c, 0)], 2.4, ink=ink)                    # cổ áo gập
            mieng_va(-27, -9, 26, 21, -4)
        return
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
def _ban_tay(g, s, skin, sleeve, form='tha', mo=0., nhan=0., cuff=1.):
    """Bàn tay cỡ cận, cùng lối vẽ với tay của khung nhân vật. Gốc ở cổ tay, ngón về phía x dương, tay áo chạy ra x âm.
    form: 'nam' nắm cán (cán chạy dọc x), 'giu' đè lên vật, 'tha' úp lòng bàn tay buông vật; mo: 0..1 độ mở của 'tha'; nhan: nếp nhăn; s: nửa bề rộng bàn tay (px)."""
    w, line = max(3., s * .085), shade(skin, -.52)
    g.limb([(-1.25 * s, 0), (-.3 * s, .02 * s), (.35 * s, 0)], s * 1.12, s * 1.16, skin)
    if form == 'tha':
        for i in (3, 2, 1, 0):                                                    # ngón út tới ngón trỏ, gần máy nhất vẽ sau
            x0, k = (.62 + .33 * (3 - i)) * s, (.86, 1., 1.06, .96)[i]
            a = lerp(1.0, .28, mo) + .10 * (1.5 - i) * (1 if mo > .3 else .4)
            q = (x0 + k * s * (.46 * math.cos(1.25 - a * .2)), (.35 + .55 * k) * s)
            e = (q[0] + k * s * .62 * math.cos(math.pi / 2 + a), q[1] + k * s * .62 * math.sin(math.pi / 2 + a))
            g.limb([(x0, .12 * s), q, e], s * .50, s * .38, shade(skin, -.04 * i), shade_k=.10)
        g.ellipse(.72 * s, .02 * s, .98 * s, .62 * s, skin, shade_k=.12)
        g.ellipse(.62 * s, .20 * s, .78 * s, .40 * s, skin, outline=False, shade_k=0)
        for i in range(3):                                                        # khớp đốt
            g.curve([((.80 + .30 * i) * s, -.34 * s), ((.90 + .30 * i) * s, -.24 * s), ((.98 + .30 * i) * s, -.30 * s)], w * .7, line, .8)
        g.limb([(.10 * s, .22 * s), (.36 * s, .78 * s), (lerp(.78, .52, mo) * s, lerp(1.22, 1.34, mo) * s)], s * .52, s * .38, skin, shade_k=.12)
    elif form == 'giu':
        for i, (k, n) in enumerate(((-.60, 1.36), (-.20, 1.56), (.20, 1.50), (.58, 1.22))):
            g.limb([(.60 * s, k * s), (1.15 * s, k * 1.12 * s), (n * 1.28 * s, k * 1.20 * s)], s * .46, s * .37, skin, shade_k=.10)
            g.ellipse(n * 1.28 * s - .06 * s, k * 1.20 * s, .13 * s, .11 * s, shade(skin, .28), outline=line, width=w * .4, shade_k=0)
        g.limb([(.05 * s, -.45 * s), (.45 * s, -1.02 * s), (1.0 * s, -1.22 * s)], s * .50, s * .38, skin, shade_k=.10)
        g.ellipse(.42 * s, 0, .86 * s, .86 * s, skin, shade_k=.12)
        g.ellipse(.66 * s, 0, .62 * s, .66 * s, skin, outline=False, shade_k=0)
    else:
        g.ellipse(.62 * s, -.04 * s, .92 * s, .84 * s, skin, shade_k=.12)
        g.limb([(.20 * s, -.55 * s), (.95 * s, -.62 * s), (1.95 * s, -.30 * s)], s * .46, s * .36, skin, shade_k=.10)          # ngón cái tì sống dao
        for i in range(4):                                                        # bốn ngón quấn qua cán
            x = (.42 + .40 * i) * s
            g.limb([(x, -.30 * s), (x + .13 * s, .20 * s), (x + .02 * s, (.72 - .03 * i) * s)], s * .46, s * .40, skin, shade_k=.10)
            g.curve([(x - .14 * s, -.16 * s), (x, -.24 * s), (x + .15 * s, -.17 * s)], w * .6, line, .7)
    if nhan:
        for i in range(3):
            g.curve([((-.45 + .2 * i) * s, -.40 * s), ((-.36 + .2 * i) * s, -.12 * s), ((-.42 + .2 * i) * s, .16 * s)], w * .55, line, .55 * nhan)
        for x, y in ((.45, -.18), (.95, -.02), (.65, .12)):
            g.ellipse(x * s, y * s, .07 * s, .05 * s, shade(skin, -.28), outline=False, shade_k=0, alpha=.6 * nhan)
    g.limb([(-16 * s, 0), (-6 * s, 0), (-.86 * s, 0)], s * 1.5 * cuff, s * 1.72 * cuff, sleeve)                                   # tay áo và miệng tay áo
    g.ellipse(-.86 * s, 0, .20 * s, .86 * s * cuff, shade(sleeve, -.45), shade_k=0)
    for k in (-1, 1):
        g.curve([(-5.5 * s, k * .34 * s), (-3.2 * s, k * .16 * s), (-1.5 * s, k * .30 * s)], w * .8, shade(sleeve, -.45), .55)


def _dao(g, dai=44.):
    """Thư đao đồng: vòng chuôi, cán quấn dây, lưỡi thẳng một cạnh bén vát mũi. Gốc ở giữa cán, mũi ở (dai, 3)."""
    g.c.drawPath(O(-28, 0, 8, 8), g.stroke_paint('#3c2f18', 7.4))
    g.c.drawPath(O(-28, 0, 8, 8), g.stroke_paint('#c2a056', 4))
    ob(g, L([(12, -5.4), (dai - 9, -5), (dai, 3), (dai - 3, 5), (12, 5.2)]), ['#9fae93', '#66785f'], 1.9, (0, -5), (0, 5), ink='#20281f')
    g.poly([(12, 1.4), (dai - 5, 1.2), (dai, 3), (dai - 3, 5), (12, 5.2)], '#eef3e2', outline=False, shade_k=0)                 # cạnh bén mài sáng
    g.line([(14, -3.2), (dai - 11, -3)], 1.2, '#dfe8cf', .8)
    g.limb([(-20, 0), (12, 0)], 9.6, 10.6, '#6a4a30', outline='#24170f')
    for i in range(6):
        g.line([(-16 + i * 5, -4.6), (-13 + i * 5, 4.6)], 1.8, '#c9a56a', .85)


def _tam_the(g, khia, k, moi=False):
    """Thân thẻ ba thanh ghép, y 44..223, khía ở mép x dương. k: 0..1 độ sâu của khía cuối lỡ tay; moi: bộ nét mực của tấm thẻ khắc lại."""
    p = L([(-31, 44), (31, 44), (32, 218), (28, 223), (-28, 223), (-32, 218)])
    for i in range(khia):
        y = 92 + i * (34 if k <= 0 else 27)
        p = cut(p, L([(36, y - 9), (18, y), (36, y + 9)]))
    deep = None
    if k > 0:
        y, x, h = 179, 32 - 37 * k, 5 + 13 * k
        m = lerp(34, x, .48)
        deep = [(36, y - h - 2), (m - 2 * k, y - h * .50), (x, y + 2 * k), (m + 1.5 * k, y + h * .56), (36, y + h + 1)]
        p = cut(p, L(deep))
    ob(g, p, ['#dcc084', '#c2a164', '#9c7d47'], 3.2, (-31, 0), (31, 0), kind='go', a=.4)
    with g.clip(p):
        for x in (-11, 9):                                                   # ba thanh tre ghép
            g.line([(x, 48), (x, 220)], 2.2, '#7d6135', .75)
        if deep:                                                             # thớ tre mới lộ ra sáng, vết nứt chạy tiếp
            g.line(deep[:3], 6.4, '#fff0c4')
            g.line(deep[2:], 6.4, '#fff0c4')
            g.curve([deep[2], (deep[2][0] - 7 * k, y - 2), (deep[2][0] - 15 * k, y + 3)], 2, '#5a4020', k)
    for y in (62, 204):
        g.line([(-31, y), (30, y)], 5, '#8a4a34')
        g.line([(-31, y - 1.6), (30, y - 1.6)], 1.6, '#d08a6a', .7)
    for x in (-15, 15):
        g.ellipse(x, 52, 4, 4, '#4d3a20', outline=False, shade_k=0)
    rnd = g.rng('nét thẻ' if not moi else 'nét thẻ mới')
    for x, n in ((-21, 6), (-1, 5)):                                          # vạch mực trừu tượng
        for i in range(n):
            y = 82 + i * 19
            if k > 0 and x > -5 and y > 160:
                continue
            g.line([(x - rnd.uniform(2, 6), y), (x + rnd.uniform(3, 7), y - rnd.uniform(-2, 3))], 3.2, '#2a2018', .85)
            if i % 2:
                g.line([(x, y + 3), (x + rnd.uniform(-2, 2), y + 11)], 2.8, '#2a2018', .8)


@asset('HC-PRP-013', 'Thẻ tre lớn treo cổng kho', era='CQ', basis='thẻ tre khía răng làm chứng số lượng, theo thẻ kho thời Tần; nét mực là vạch trừu tượng', w=100, h=230)
def the_treo(g, khia=3, gio=1., rung=0., sau=0., can=None):
    """TREO CAO: gốc là TÂM thẻ, dây buộc xà ở y=−130, đáy thẻ y≈+92. khia: số nấc khía bên phải; gio: biên độ đung đưa; rung: 0..1 cú gõ.
    sau: 0..1 khía thêm ở cuối, lỡ tay nên sâu và rộng gấp bội (khía đổi ba trăm thành ba nghìn).
    can: (giây tì dao, giây nhát sâu): CỠ CẬN phủ kín khung 1920×1080, gốc ở tâm khung (đặt depth=2 với cỡ máy AT (960, 540, 1.)): chính tấm thẻ này nằm trên án, tay Mặc khắc khía cuối."""
    if can is None:
        r = gio * (2.1 * math.sin(g.t * 1.15) + 1.1 * math.sin(g.t * 2.02 + 1)) + 5 * rung * math.sin(g.t * 16)
        with g.at(0, -130, rot=r):
            for x in (-30, 30):
                g.curve([(x, -4), (x * .72, 24), (x * .5, 52)], 4, '#a88a5a')
            _tam_the(g, khia, sau, sau > 0)
        return

    # ---- cỡ cận: mặt án, thẻ nằm ngang, tay trái giữ, tay phải tì dao
    t, (t0, t1), z, tilt = g.t, can, 7., -5.
    hit = clamp((t - t1) / .10)                                                   # nhát trượt: nhanh, không kịp hãm
    lift = ease((t - t1 - .55) / .40)
    nay = math.exp(-max(0., t - t1) * 8) * (t > t1)                               # cả tay lẫn thẻ nảy lên
    run = 1.2 * math.sin(t * 31) * clamp((t - t0) / .3) * (1 - hit) + 5 * nay * math.sin(t * 60) + 1.6 * lift * math.sin(t * 27)
    full = R(-1300, -800, 2600, 1600)
    fill(g, full, ['#5e3c2a', '#7c5036', '#4c2f20'])
    tex(g, full, 'go', 3.2, .55, 'Overlay', rot=90)
    for y in (-300, 60, 420):
        g.line([(-1300, y), (1300, y + 14)], 7, '#24150d', .8)
        g.line([(-1300, y + 7), (1300, y + 21)], 3, '#c08a5c', .3)
    g.glow(520, -460, 1300, '#ffb04e', .66)
    rnd = g.rng('mạt án')

    def phoi(x, y, q, r, c, w=6.):
        with g.at(x, y, rot=r):
            e = [(math.cos(u * 1.15) * q * (1 - .11 * u) + q * .16 * u, math.sin(u * 1.15) * q * (1 - .11 * u)) for u in range(7)]
            g.curve(e, w + 4, '#4a371a')
            g.curve(e, w, c)
    for i in range(46):                                                           # mạt tre vương trên án
        phoi(rnd.uniform(-940, 940), 330 + abs(rnd.gauss(0, 95)), rnd.uniform(6, 13), rnd.uniform(0, 360), rnd.choice(('#e6cf92', '#c4a463', '#f3e2b0')), 4)
    k = max(.02, .15 * ease((t - t0) / .3) + (sau - .15) * hit)
    with g.at(-70, 40 - 7 * nay, rot=tilt + run * .10):
        with g.at(-133 * z, 0, rot=-90, scale=z):
            soft(g, L([(-41, 41), (20, 41), (20, 230), (-41, 230)]), '#160c06', .62, 3.)
            _tam_the(g, khia, k, True)
        with g.at(-440, 352, rot=-64):                                            # tay trái đè đầu thẻ
            _ban_tay(g, 116, '#ecc99e', '#5f7a74', 'giu', cuff=.86)
        tip = (179 - 133) * z, -(32 - 37 * k) * z
        rot = 126 - 13 * hit + 8 * lift + run * .5                                 # mũi dao luôn nằm đúng đáy khía cho tới lúc nhấc lên
        ax, ay = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        d = 290 * lift + 26 * max(0., 1 - (t / max(.01, t0)))
        with g.at(tip[0] - ax * (44 * 8.4 + d) + 60 * lift, tip[1] - ay * (44 * 8.4 + d), rot=rot):
            soft(g, L([(-60, -30), (330, -22), (330, 40), (-60, 60)]), '#160c06', .35 * (1 - lift), 14)
            with g.at(0, 0, scale=8.4):
                _dao(g)
            with g.at(-150, 4, scale=1., sy=-1.):
                _ban_tay(g, 104, '#ecc99e', '#5f7a74', 'nam', cuff=.86)
        for i in range(20):                                                       # phoi bật ra ở nhát sâu, vụn nhỏ lúc tì dao
            big, u = i >= 5, t - (t1 + .012 * (i % 5) if i >= 5 else t0 + .09 * i)
            if u <= 0:
                continue
            v = rnd.uniform(560, 1350) if big else rnd.uniform(120, 260)
            w = math.radians(rnd.uniform(-160, -48))
            x, y = tip[0] + v * math.cos(w) * u * (1 - .18 * u), min(tip[1] - 20 + v * math.sin(w) * u + 1500 * u * u, 330 + rnd.uniform(-60, 150))
            phoi(x, y, rnd.uniform(16, 34) if big else rnd.uniform(7, 12), rnd.uniform(0, 360) + 700 * min(u, .8) * rnd.choice((-1, 1)), rnd.choice(('#f6e6b4', '#e2c988', '#c9b06a')), 8 if big else 5)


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
def dao_khac(g, held=True, goc=20.):
    """Đồ văn phòng để cạo nét mực. Chuôi vòng tròn ở phía tay, lưỡi thẳng cạnh sáng. goc: độ chúc mũi so với cẳng tay."""
    with g.at(4, 2, rot=goc):
        _dao(g)


@asset('HC-PRP-017', 'Thẻ tre nhỏ', era='CQ', basis='thẻ tre khía cạnh, khía răng ghi số; nét mực là vạch trừu tượng', w=104, h=52, held=True)
def the_nho(g, held=True, khia=3, sau=0., goc=-12.):
    """Chính tấm thẻ HC-PRP-013 khi còn cầm trên tay: cầm ở một phần ba đầu thẻ, khía quay lên trên. sau: 0..1 khía cuối lỡ tay."""
    with g.at(0, 0, rot=goc):
        with g.at(-55, 0, rot=-90, scale=.56):
            _tam_the(g, khia, sau, sau > 0)
        d, _ = ground_dir(g)
        g.curve([(-26, 0), (-28 + d[0] * 12 - 3, d[1] * 12), (-27 + d[0] * 26 + 2, d[1] * 26)], 2.2, '#8a4a34')


@asset('HC-PRP-018', 'Giỏ tre có nắp', era='CQ', basis='giỏ đan nan tre có quai, thúng đan đựng thóc; đồ gia dụng Chiến Quốc', w=104, h=118, held=True)
def gio_tre(g, held=True, kieu='gio', thoc=.35, roi=(), cao=150., can=None):
    """kieu='gio': giỏ có nắp cầm tay, gốc ở đỉnh quai; luôn buông thẳng đứng dù tay nghiêng, lắc nhẹ theo thời gian.
    kieu='thung': thúng đan để hở, gốc ở điểm chạm sàn, miệng rộng 150 ở y=−74. thoc: 0..1 lượng thóc; roi: các giây có một nắm thóc rơi từ độ cao `cao` trên miệng thúng.
    can=[(giây, 'luu'|'khuyen'|'tao'), ...]: CỠ CẬN phủ kín khung 1920×1080, gốc ở tâm khung (depth=2, cỡ máy AT (960, 540, 1.)):
    trong kho tối, từng bàn tay luồn qua cánh cửa hé, thả một nắm thóc vào thúng rồi rút ra."""
    def hat(x, y, r, c, z=1.):
        a = math.radians(r)
        dx, dy = 3.4 * z * math.cos(a), 3.4 * z * math.sin(a)
        g.line([(x - dx, y - dy), (x + dx, y + dy)], 4.2 * z, '#6b4a1c')
        g.line([(x - dx, y - dy), (x + dx, y + dy)], 2.7 * z, c)

    vang = ('#f2d27c', '#e2b95a', '#f8e2a0', '#cf9f45')

    def vanh(nua):
        """Vành thúng, chỉ phần nằm trong khung nua."""
        with g.clip(nua):
            g.c.drawPath(O(0, -73, 74, 15), g.stroke_paint('#1c110a', 9.4))
            g.c.drawPath(O(0, -73, 74, 15), g.stroke_paint('#c79a55', 5.4))
            for i in range(26):                                                   # nan nức miệng
                a = i * math.tau / 26
                x, y = 74 * math.cos(a), -73 + 15 * math.sin(a)
                g.line([(x - 2.4, y - 2.4), (x + 2.4, y + 2.4)], 1.6, '#6b4a24')

    def thung(muc, z=1.):
        """Thúng tre, gốc ở đáy; muc: lượng thóc."""
        rnd = g.rng('thúng')
        be = [(lerp(47, 73, (i / 12) ** .72), -73 * i / 12) for i in range(13)]
        body = L([(-x, y) for x, y in be[::-1]] + be)
        ob(g, O(0, -73, 74, 15), ['#4a3018', '#2c1b0d'], 2.6, ink='#1c110a')
        vanh(R(-90, -113, 180, 40))                                                # vành sau vẽ trước thóc: ngọn đống thóc đè lên vành, không bị vành cắt đôi
        m = clamp(muc)
        if m > .01:
            with g.clip(cut(R(-90, -200, 180, 140), R(-90, -59.5, 180, 1))):
                y, w, hh = lerp(-60, -70, m), lerp(56, 69, m), lerp(6, 42, m)
                heap = S([(-w, y), (-w * .62, y - hh * .52), (-w * .16, y - hh), (w * .20, y - hh * .94), (w * .66, y - hh * .46), (w, y), (w * .5, y + 9), (-w * .5, y + 9)])
                ob(g, heap, ['#f0ce78', '#b98a3c'], 2.2, ink='#6b4a1c')
                with g.clip(heap):
                    for _ in range(int(150 + 120 * m)):
                        hat(rnd.uniform(-w, w), rnd.uniform(y - hh, y + 10), rnd.uniform(-50, 50), rnd.choice(vang), .72)
        with g.clip(cut(R(-90, -74, 180, 90), O(0, -73, 70, 13))):                 # thành thúng, phần trước miệng
            ob(g, body, ['#d0a864', '#7d5a30'], 2.8, (-70, 0), (74, 0), ink='#1c110a')
            with g.clip(body):
                for j in range(9):                                                # nan đan lóng mốt, thưa dần về hai cạnh
                    for i in range(-10, 10):
                        u = (i + .5) / 10
                        x, y = 74 * math.sin(u * 1.45) * lerp(1.02, .70, j / 8), -66 + j * 7.6 + 12 * math.cos(u * 1.5)
                        w, c = max(2.4, 9.6 * math.cos(u * 1.3)), shade('#c79c58', .14 - .34 * (u + 1) / 2)
                        g.rect(x - w / 2, y - 6.6, w, 5.6, c if (i + j) % 2 else shade(c, -.30), outline=False, shade_k=0, r=1.4)
                fill(g, R(-80, -60, 160, 22), [('#1c110a', .5), ('#1c110a', 0)])
            g.c.drawPath(body, g.stroke_paint('#1c110a', 2.8))
        vanh(R(-90, -73, 180, 40))

    def dong(t0, x, y0, y1, n, z, key, tan=.62, r=9.):
        """Một nắm thóc rơi từ (x, y0) xuống y1, vài hạt nảy khi chạm."""
        rnd = g.rng(key)
        for i in range(n):
            u = g.t - t0 - tan * (i / n) ** 1.15
            px, vx, v0, r0, c = rnd.gauss(0, r), rnd.gauss(0, 16), rnd.uniform(20, 90), rnd.uniform(-90, 90), rnd.choice(vang)
            nay, side = rnd.uniform(.05, .22), rnd.uniform(-1, 1)
            if u <= 0:
                continue
            G = 560. * z
            land = (-v0 + math.sqrt(v0 * v0 + 2 * G * max(1., y1 - y0 + abs(px) * .4))) / G
            if u < land:
                hat(x + px + vx * u, y0 + v0 * u + G * u * u / 2, r0 + 400 * u, c, z)
            elif u < land + nay * 2:
                w = u - land
                hat(x + px + vx * land + side * 90 * z * w, y1 + abs(px) * .4 - 90 * z * w * (1 - w / (nay * 2)), r0 + 700 * w, c, z)

    if can is not None:
        t, full = g.t, R(-1300, -800, 2600, 1700)
        fill(g, full, ['#1d1a24', '#2b221d', '#1a1311'])
        rnd = g.rng('kho tối')
        for x in (180, 620, 980):                                                 # cột và vách kho chìm trong tối
            timber(g, [(x, -800), (x, 300)], 74 if x != 620 else 54, c='#4a3626')
        soft(g, R(-1300, 300, 2600, 60), '#0a0708', .6, 24)
        fill(g, R(-1300, 350, 2600, 600), ['#4a3425', '#2a1c14'])
        tex(g, R(-1300, 350, 2600, 600), 'go', 3., .5, 'Overlay', rot=90)
        for y in (420, 520):
            g.line([(-1300, y), (1300, y)], 5, '#170e09', .8)
        for x, y, r in ((620, -260, 520), (980, 120, 420)):
            soft(g, O(x, y, r, r), '#0d0b12', .35, 90)
        khe = L([(-800, -800), (-470, -800), (-470, 372), (-800, 372)])             # khe cửa: ánh đuốc và tuyết đêm ngoài sân
        fill(g, khe, ['#5a4a58', '#d98a3e', '#ffc877', '#e8953f'])
        for i in range(12):
            x, v = rnd.uniform(-790, -480), rnd.uniform(80, 170)
            g.ellipse(x + 14 * math.sin(t * 1.3 + i), -560 + (rnd.uniform(0, 900) + t * v) % 900, 5, 5, '#fff6e4', outline=False, shade_k=0, alpha=.8)
        fill(g, L([(-470, 372), (-800, 372), (-620, 900), (520, 900)]), [('#ffb35a', .75), ('#ffb35a', .0)], (0, 372), (0, 800), blur=20)
        g.glow(-560, -40, 1150, '#ff9d45', .60)
        muc = thoc + sum(.17 * ease((t - q[0] - .85) / .8) for q in can)
        soft(g, O(170, 480, 420, 56), '#090506', .75, 26)
        with g.at(150, 486, scale=5.4):
            thung(muc, 1.)
        fill(g, L([(-330, 0), (-150, -30), (-190, 380), (-240, 400)]), [('#ffb35a', .30), ('#ffb35a', .0)], (-330, 0), (-100, 0), blur=16)
        nguoi = dict(luu=(104, '#d8a97b', '#a08a70', 1., 1.12, -372), khuyen=(136, '#c98f62', '#8a4f3a', .35, 1.02, -392), tao=(78, '#edc598', '#8a6d52', 0., 1.36, -306))
        for i, (t0, ai) in enumerate(can):
            u, (s, skin, ao, nhan, cuff, y) = t - t0, nguoi[ai]
            if not 0 < u < 2.05:
                continue
            x = lerp(-900, 60 + 26 * i, ease(u / .5)) + lerp(0, -1000, ease((u - 1.45) / .55))
            y += 14 * math.sin(math.pi * clamp(u / .5)) + 10 * ease((u - .5) / .2) - 26 * ease((u - 1.3) / .4)
            dong(t0 + .66, x + 1.05 * s if u < 1.45 else 60 + 26 * i + 1.05 * s, y + 1.35 * s, 486 + 5.4 * (lerp(-60, -70, min(1., muc)) - .72 * lerp(6, 42, min(1., muc))), 150 if ai != 'tao' else 80, 3.4, f'nắm{i}', .66 if ai != 'tao' else .5, .30 * s)
            with g.at(x, y, rot=9 + 5 * ease((u - .5) / .2) - 6 * ease((u - 1.3) / .3)):
                _ban_tay(g, s, skin, ao, 'tha', mo=ease((u - .58) / .24) * (1 - ease((u - 1.35) / .3)), nhan=nhan, cuff=cuff)
        with g.clip(R(-1300, -800, 640, 1220)):                                   # cánh cửa che phần tay còn ở ngoài
            fill(g, R(-1300, -800, 640, 1210), ['#3a281b', '#2a1b12'])
            for x in range(-1240, -660, 116):
                fill(g, R(x, -800, 108, 1210), ['#5a4029', '#38261a'], (x, 0), (x + 108, 0))
                tex(g, R(x, -800, 108, 1210), 'go', 2.2, .5, 'Overlay')
                g.line([(x + 111, -800), (x + 111, 410)], 6, '#120b07')
            for y in (-250, 190):
                timber(g, [(-1300, y), (-664, y)], 62, c='#5f442c')
        g.line([(-664, -800), (-664, 410)], 22, '#140c08', cap='butt')
        g.line([(-667, -800), (-667, 410)], 9, '#ffbe6a', .95, cap='butt')
        return

    if kieu == 'thung':
        contact(g, 0, 0, 74, 8, .55)
        thung(thoc + sum(.06 * ease((g.t - q - .3) / .4) for q in roi))
        for i, q in enumerate(roi):
            dong(q, 0, -74 - cao, -78, 46, 1., f'nắm{i}', .5, 5.)
        return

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
    a, (dx, dy) = (-30., 9.), day or (10., 150.)
    e = (fwd[0] * dx + down[0] * dy, fwd[1] * dx + down[1] * dy)
    coil(g, a, e, down, 78 + 5 * math.sin(g.t * 1.1) if day else 4, 34 if day else 22)
    than_ong(g)


def than_ong(g, c='#2f383c'):
    """Thân ống nghe, loa tai về phía x dương. Dùng chung cho ống cầm tay và ống còn treo trên HC-PRP-025."""
    ob(g, S([(-36, -6), (-20, -10), (0, -11), (20, -10), (36, -6), (34, 5), (17, 1), (0, 0), (-17, 1), (-34, 5)]), [shade(c, .28), shade(c, -.2)], 2.6, (0, -11), (0, 6))
    for x, w in ((30, 13), (-30, 12)):
        ob(g, S([(x - w, -4), (x + w, -4), (x + w * .95, 10), (x + w * .6, 17), (x - w * .6, 17), (x - w * .95, 10)]), [shade(c, .2), shade(c, -.3)], 2.6)
        g.ellipse(x, 16, w * .66, 3.2, '#8b9699', outline=False, shade_k=0)
    g.line([(-21, -7.5), (21, -7.5)], 2.2, '#9fb0b4', .7)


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
