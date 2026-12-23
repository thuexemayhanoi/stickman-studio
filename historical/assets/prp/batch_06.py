"""Đạo cụ lô 06, HC-PRP-131 đến 160: chim, bò, thuyền, tàu, xe, mô-đun cửa và cổng, đồ nghề nhiều phim cùng cần.

Mọi mã trong lô này do người dựng chọn sau khi đọc các dòng Hình và Shot của 48 kịch bản; phim dùng ghi ở matrix/extra/PRP.csv.
Phương tiện lớn vẽ thu nhỏ so với người (tỉ lệ ghi trong từng docstring), phóng lại khi người đứng cạnh.
"""
from ...core.registry import asset
from .kit_b_vatdung import *
from .kit_b_thu import *


@asset('HC-PRP-131', 'Đàn vịt bơi, lội bờ và vỗ cánh', era='CQ', basis='vịt cỏ/vịt trời: con trống đầu xanh cổ khoang trắng, con mái nâu; phóng 1,3 lần; dùng chung mọi thời kỳ', w=430, h=150)
def dan_vit(g, chi='ca', boi=True, bay=0., cui=0., di=0., con=3, lau=True, key=0):
    """'ca': trống, mái và vịt con trên vạt nước có lau; 'trong','mai','con': từng con, gốc ở mặt nước (boi) hoặc mặt đất. bay: 0..1 vỗ cánh cất lên; cui: 0..1 rúc nước; di: quãng đi (px); con: số vịt con (0..5)."""
    def nho(x, k):
        with g.at(x, 0, scale=.5):
            vit(g, False, di * 2, boi, 0., 0., k)

    if chi in ('trong', 'mai'):
        vit(g, chi == 'trong', di, boi, bay, cui, key)
        return
    if chi == 'con':
        nho(0, key)
        return
    if boi:
        song(g, -214, 214, 6, 22, '#5d8c8a', 'ao vịt')
        if lau:
            r = rnd('lau ao')
            for i in range(9):
                x = -196 + i * 8 + r.uniform(-3, 3)
                h = r.uniform(70, 138)
                w = 5 * math.sin(g.t * 1.1 + i * .6)
                net(g, [(x, 4), (x + 3 + w * .3, -h * .5), (x + 8 + w, -h)], 3.2, '#7d8f4c', 2)
                if i % 2 == 0:
                    ob(g, S([(x + 6 + w, -h + 6), (x + 3 + w, -h - 10), (x + 9 + w, -h - 26), (x + 15 + w, -h - 10), (x + 12 + w, -h + 6)]), ['#a5784a', '#6b4726'], 1.8)
    with g.at(-78, 0):
        vit(g, True, di, boi, 0., cui, key)
    with g.at(40, 2):
        vit(g, False, di, boi, bay, 0., key + 2)
    for i in range(int(clamp(con, 0, 5))):
        nho((112, 150, 186, -24, -140)[i], i + 5)
    if boi:
        for x, y in ((-60, 14), (70, 16), (150, 12)):
            g.curve([(x - 30, y), (x, y + 3), (x + 30, y)], 2.4, '#e2f0ee', .5)


@asset('HC-PRP-132', 'Thuyền gỗ chở khách, sào chống, mui lá', era='CQ', basis='thuyền ván đáy phẳng mũi hếch của sông nước Đông Á, dáng gần như không đổi từ thời cổ tới thế kỷ 20 (đò ngang, ghe tam bản); mui=1: mui lá uốn khum', w=880, h=330)
def thuyen(g, mui=0., khach=0, hang=0, sao=True, cheo=False, di=0., nghieng=0., nuoc=True):
    """Đúng cỡ người (dài chừng 4 m). Gốc ở mặt nước giữa thuyền, mũi về +x; sàn thuyền ở y≈-30, người đứng đặt chân ở đó. mui: 0..1 mui lá hạ/dựng; khach: 0..8 người ngồi (bóng áo đơn giản); hang: 0..4 bao và chum;
    sao: cây sào cắm ở lái; cheo: mái chèo quạt nước; di: quãng đi; nghieng: độ lắc thêm."""
    b = 3.4 * math.sin(g.t * 1.2)
    if nuoc:
        song(g, -450, 450, 14, 34, '#54848c', 'nước đò')
    with g.at(0, b, rot=.9 * math.sin(g.t * .95 + 1) + nghieng):
        c = '#8f6a42'
        if sao:                                                                    # cây sào chống
            net(g, [(-392, 40), (-352, -130), (-318, -290)], 9, '#c9a25c', 2.8, smooth=False)
            for q in (.2, .42, .64, .86):
                x, y = lerp(-392, -318, q), lerp(40, -290, q)
                g.line([(x - 6, y - 1), (x + 6, y + 2)], 2.4, '#6d5226')
        trong_ = S([(-420, -92), (-330, -64), (-180, -48), (0, -44), (180, -48), (330, -66), (428, -108), (330, -40), (0, -20), (-330, -40)])
        ob(g, trong_, [shade(c, -.44), shade(c, -.2)], 2.4)
        for x in (-250, -90, 90, 250):                                             # ván ngồi ngang
            ob(g, L([(x - 26, -54), (x + 26, -54), (x + 22, -44), (x - 22, -44)]), [shade(c, .3), shade(c, 0.)], 2.2, kind='go')
        if mui > .02:                                                              # mui lá khum
            m = ease(clamp(mui))
            h = 138 * m
            x0, x1 = -178, 150
            p = S([(x0, -52), (x0 - 4, -52 - h * .6), (x0 + 26, -52 - h), ((x0 + x1) / 2, -56 - h * 1.06), (x1 - 26, -52 - h), (x1 + 4, -52 - h * .6), (x1, -52)])
            ob(g, p, ['#c2a35e', '#a3813f', '#6f5426'], 3, (0, -52 - h), (0, -50), kind='xuoc', a=.5)
            with g.clip(p):
                r = rnd('lá mui')
                for i in range(26):
                    x = lerp(x0, x1, i / 25)
                    g.curve([(x, -46), (x + r.uniform(-5, 5), -52 - h * .5), (x + r.uniform(-4, 4), -60 - h * 1.05)], 2, '#5f481f' if i % 3 else '#e2c988', .55)
                for y in (.24, .52, .80):
                    g.curve([(x0 - 4, -52 - h * y), ((x0 + x1) / 2, -56 - h * y * 1.04), (x1 + 4, -52 - h * y)], 5, '#4f3b1a', .85)
                    g.curve([(x0 - 4, -53 - h * y), ((x0 + x1) / 2, -57 - h * y * 1.04), (x1 + 4, -53 - h * y)], 2.6, '#d8bd78', .9)
            q = S([(x1 - 6, -50), (x1 - 2, -52 - h * .6), (x1 - 26, -52 - h * .94), (x1 - 52, -52 - h * .7), (x1 - 44, -50)])
            fill(g, q, [('#1d150c', .85), ('#1d150c', .7)])
            g.c.drawPath(q, g.stroke_paint('#5f481f', 3))
        for i in range(int(clamp(khach, 0, 8))):
            x = (214, 268, -232, -284, 322, 34, -40, -120)[i]
            if mui > .5 and i > 4:
                continue
            a = ('#5f7f8f', '#a8523f', '#7d8a4f', '#c49a52', '#6d5a78', '#8f6a52', '#4f6a58', '#b07a5a')[i]
            y = -46 + 1.4 * math.sin(g.t * 1.3 + i)
            ob(g, S([(x - 26, y + 6), (x - 24, y - 34), (x - 11, y - 66), (x + 11, y - 66), (x + 24, y - 34), (x + 27, y + 6)]), [shade(a, .16), shade(a, -.32)], 2.5, kind='min')
            g.curve([(x - 8, y - 64), (x, y - 50), (x + 9, y - 64)], 3, shade(a, .5), .8)
            ob(g, O(x + 2, y - 86, 17, 19.5), ['#e2b48c', '#c08f68'], 2.4)
            g.poly([(x - 16, y - 84), (x - 14, y - 100), (x, y - 107), (x + 15, y - 101), (x + 17, y - 90), (x + 2, y - 95)], '#2b211c', outline=False, smooth=True, shade_k=0)
            g.ellipse(x - 4, y - 109, 8, 7, '#2b211c', outline=False, shade_k=0)
            for q in (4, 12):
                g.ellipse(x + q, y - 85, 1.9, 2.4, '#1a1210', outline=False, shade_k=0)
        for i in range(int(clamp(hang, 0, 4))):
            with g.at((-20, 48, -88, 114)[i], -42):
                if i % 2 == 0:
                    bao_tai(g, 62, 66, '#b79a68', f'bao đò {i}', w_=2.4)
                else:
                    cyl(g, [(-20, 0), (-27, -26), (-20, -50), (-13, -56), (13, -56), (20, -50), (27, -26), (20, 0)], '#8a5a3a', 2.5)
                    ob(g, O(0, -56, 14, 4), ['#c98a5a', '#6b4028'], 2)
        than = S([(-430, -98), (-400, -52), (-330, -6), (-200, 22), (0, 28), (200, 22), (330, -8), (404, -62), (438, -116), (330, -58), (180, -36), (0, -30), (-180, -36), (-330, -54)])
        ob(g, than, [shade(c, .28), c, shade(c, -.42)], 3.6, (0, -90), (0, 28), kind='go', rot=90, a=.5)
        with g.clip(than):
            for dy in (18, 36):
                g.curve([(-440, -94 + dy), (-330, -54 + dy), (-180, -36 + dy * .9), (0, -30 + dy * .9), (180, -36 + dy * .9), (330, -58 + dy), (440, -112 + dy)], 2.6, shade(c, -.55), .7)
            r = rnd('đinh đò')
            for i in range(24):
                x = -390 + i * 34
                y = -30 - 60 * (abs(x) / 430) ** 2.6 + 12
                g.ellipse(x + r.uniform(-2, 2), y, 2.2, 2.2, '#3a2a1c', outline=False, shade_k=0)
        g.curve([(-432, -98), (-330, -55), (-180, -37), (0, -31), (180, -37), (330, -59), (440, -116)], 10, shade(c, -.6))
        g.curve([(-432, -98), (-330, -55), (-180, -37), (0, -31), (180, -37), (330, -59), (440, -116)], 6, shade(c, .34))
        if cheo:
            a = math.sin(g.t * 2.2)
            with g.at(-300, -58, rot=-28 + 20 * a):
                net(g, [(24, -112), (0, 0), (-22, 108)], 8, '#b08a5c', 2.6, smooth=False)
                ob(g, S([(-16, 88), (-34, 150), (-26, 162), (-10, 156), (-8, 96)]), ['#c79a64', '#7d5a34'], 2.4, kind='go')
    if nuoc:
        g.poly([(-420, 14 + b * .4), (-250, 20), (0, 24), (250, 20), (420, 14 - b * .4), (330, 44), (0, 50), (-330, 44)], '#4b7a83', outline=False, smooth=True, shade_k=0, alpha=.62)
        g.curve([(-350, 16), (-180, 24 + b * .3), (0, 26), (180, 24 - b * .3), (350, 14)], 4, '#d3e8e8', .6)
        k = clamp(abs(di) / 40)
        for i in range(3):
            f = (g.t * .7 + i / 3) % 1
            if k > .02:
                g.curve([(376 - f * 30, 4 + f * 10), (404 + f * 10, -2 + f * 14), (430 + f * 20, 10 + f * 14)], 3.6, '#e9f3f3', .7 * k * (1 - f))


@asset('HC-PRP-133', 'Quạ, bồ câu, chim sẻ: đậu, nhảy và cất cánh', era='ALL', basis='quạ đen, bồ câu nhà, chim sẻ; thêm diều hâu lượn (chi=diều); phóng 1,6 lần cho cỡ điện thoại; cọc rào gỗ gãy; dùng chung mọi thời kỳ', w=400, h=300)
def bay_chim(g, chi='ca', bay=0., di=0., mo_=0., cui=0., key=0):
    """'ca': quạ đậu đầu cọc, bồ câu vừa cất cánh, hai chim sẻ mổ dưới đất; hoặc một con: 'qua','cau','se','dieu' (gốc ở chân khi đậu, giữa thân khi bay). bay: 0 đậu … 1 bay; di: quãng nhảy (px); mo_: há mỏ kêu; cui: mổ."""
    if chi != 'ca':
        with g.at(0, 0, scale=1.5):
            chim(g, chi, bay, di / 1.5, mo_, cui, key)
        return
    contact(g, -78, 0, 46, 6, .4)
    k = '#8a7354'
    ob(g, L([(-94, 2), (-96, -150), (-86, -166), (-78, -154), (-66, -160), (-62, 2)]), [shade(k, .22), k, shade(k, -.4)], 2.8, (-96, 0), (-62, 0), kind='go', a=.5)
    ob(g, L([(-160, -104), (-20, -116), (-16, -92), (-34, -96), (-52, -88), (-158, -80)]), [shade(k, .2), shade(k, -.24)], 2.6, kind='go', rot=90, a=.5)
    for x, y in ((-84, -102), (-74, -94)):
        g.ellipse(x, y, 2.8, 2.8, '#2b211a', outline=False, shade_k=0)
    with g.at(-78, -160, scale=1.6):
        chim(g, 'qua', 0., 0., max(mo_, clamp(1.8 * math.sin(g.t * 1.9) - 1.1)), 0., key, bong=False)
    with g.at(136, -214 + 6 * math.sin(g.t * 2), rot=-20, scale=1.4):
        chim(g, 'cau', 1., 0., 0., 0., key + 1)
    for x, z in ((10, 0), (118, 2.6)):
        with g.at(x, 0, scale=1.7):
            chim(g, 'se', 0., di, 0., clamp(1.8 * math.sin(g.t * 2.4 + z) - .3), key + z)
    r = rnd('hạt rơi')
    for _ in range(12):
        g.ellipse(r.uniform(-20, 140), r.uniform(-2, 5), 2.4, 1.6, '#e2c06a', outline=False, shade_k=0)


@asset('HC-PRP-134', 'Bò vàng đứng, đi, gặm cỏ, nằm và thồ bao', era='CQ', basis='bò vàng Đông Á u vai thấp, yếm rủ, sừng ngắn cong lên, mõm trắng; dùng chung mọi thời kỳ', w=400, h=300)
def bo(g, di=0., nam=0., cui=0., tho='', mau='vang', mui=True, key=0):
    """Đầu về +x, gốc ở đất dưới bụng. di: quãng đi (px, chừng 70–100 px/giây); nam: 0..1 nằm nhai lại; cui: gặm cỏ; tho: '' hoặc 'bao' thồ hai bao. mau: 'vang', 'nau', 'loang'."""
    c = {'vang': '#c98f4c', 'nau': '#8f5c3a', 'loang': '#d9c8a8'}[mau]
    bo_vang(g, di, nam, cui, tho, c, key, mui=mui)


@asset('HC-PRP-135', 'Tàu hơi nước chở hàng', era='WW2', basis='tàu hàng hơi nước nhỏ thập niên 1900–1940: mũi dựng, ống khói cao, hai cột cần trục; chuyến tiếp tế đậu và lương thực tới Piraeus 1941; mạn để một vành tròn trơn, không vẽ dấu hiệu; hình thu nhỏ nhiều so với người, chỉ đặt ở lớp xa, không để người đứng sát mạn', w=880, h=440)
def tau_hoi(g, di=0., khoi=1., den_=.4, hang=1., vanh=True, chim_=0., nuoc=True):
    """Thu nhỏ còn chừng 0,12 so với người (cảnh xa, cảnh rộng). Gốc ở mặt nước giữa thân, mũi về +x. di: quãng chạy; khoi: 0..1 khói; den_: đèn cửa sổ; hang: 0..1 hàng trên boong; vanh: vòng tròn trơn sơn ở mạn; chim_: 0..1 mớn nước hạ dần (tàu nặng)."""
    b = 2.6 * math.sin(g.t * .9)
    if nuoc:
        song(g, -440, 440, 10, 32, '#4d6f80', 'nước tàu hơi')
    with g.at(0, b + 26 * clamp(chim_), rot=.45 * math.sin(g.t * .75 + 1)):
        c, tr = '#3d454c', '#e6dcc4'
        for x, h in ((-206, 290), (178, 300)):                                      # cột và cần trục
            rod(g, (x, -84), (x, -h), 9, '#b89a62')
            ob(g, R(x - 13, -h * .72, 26, 7, 2), ['#d8bd84', '#8a6c3c'], 2)
            for s in (-1, 1):
                net(g, [(x + s * 6, -98), (x + s * 74, -h * .66)], 5, '#b89a62', 2.2, smooth=False)
                g.line([(x, -h + 6), (x + s * 74, -h * .66)], 1.8, '#3a3630', .85)
                g.line([(x + s * 74, -h * .66), (x + s * 74, -h * .66 + 40)], 1.6, '#3a3630', .85)
            g.line([(x, -h + 8), (x - 116, -92)], 1.6, '#3a3630', .6)
            g.line([(x, -h + 8), (x + 116, -92)], 1.6, '#3a3630', .6)
        g.curve([(-206, -284), (-20, -262), (178, -294)], 1.6, '#3a3630', .7)
        if hang > .02:                                                             # bao hàng chất hai hầm
            r = rnd('bao đậu tàu')
            for x0 in (-264, 120):
                for i in range(int(18 * clamp(hang))):
                    lop_ = 0 if i < 8 else 1 if i < 14 else 2
                    j = i - (0, 8, 14)[lop_]
                    x, y = x0 + j * 15 + lop_ * 11, -86 - lop_ * 11
                    ob(g, R(x, y - 11, 16, 11, 4), [shade('#d3b680', r.uniform(-.06, .16)), '#9a7c48'], 1.5)
        # thượng tầng giữa tàu
        ob(g, R(-86, -146, 168, 62, 3), [shade(tr, .1), shade(tr, -.2)], 2.8)
        ob(g, R(-56, -196, 116, 52, 3), [shade(tr, .14), shade(tr, -.16)], 2.8)
        ob(g, R(-66, -204, 136, 10, 3), ['#8a6440', '#5c4028'], 2.4)
        ob(g, R(-96, -152, 188, 9, 3), ['#8a6440', '#5c4028'], 2.4)
        for i in range(6):
            o_kinh(g, O(-68 + i * 27, -114, 7.6, 7.6), den_, 2.2, '#4a4238')
        for i in range(4):
            o_kinh(g, R(-46 + i * 25, -186, 19, 22, 2), den_, 2.2, '#4a4238')
        cyl(g, L([(-30, -204), (14, -204), (12, -318), (-28, -318)]), '#a8482f', 3)      # ống khói
        g.poly([(-28.5, -290), (12.6, -290), (12, -318), (-28, -318)], '#24272a', width=2.2, shade_k=0)
        for x in (-28, 14):
            g.line([(x, -300), (x + (-64 if x < 0 else 60), -206)], 1.5, '#3a3630', .7)
        for x in (-78, 78):                                                        # họng gió
            net(g, [(x, -150), (x, -176), (x + 9, -186)], 9, '#d8c8a4', 2.4)
            ob(g, O(x + 14, -186, 7, 10), ['#7c2f22', '#4a1a12'], 2)
        for x in (-128, 104):                                                      # xuồng
            ob(g, S([(x - 30, -112), (x + 32, -114), (x + 22, -96), (x - 22, -96)]), [shade(tr, .1), shade(tr, -.3)], 2.2)
            for s in (-20, 22):
                net(g, [(x + s, -88), (x + s, -122), (x + s * .6, -128)], 3, '#6e6a60', 1.6)
        than = L([(-406, -118), (-398, -60), (-374, 2), (-344, 32), (356, 32), (386, 0), (400, -60), (412, -130), (296, -122), (282, -86), (-256, -86), (-280, -116)])
        ob(g, than, [shade(c, .26), c, shade(c, -.36)], 3.6, (0, -124), (0, 34), kind='xuoc', a=.4)
        with g.clip(than):
            g.poly([(-420, 2), (420, 2), (420, 40), (-420, 40)], '#8c3a2c', outline=False, shade_k=0)
            g.line([(-420, 0), (420, 0)], 3, '#e6dcc4', .85)
            r = rnd('gỉ tàu')
            for _ in range(34):
                x, y = r.uniform(-390, 390), r.uniform(-90, -20)
                g.line([(x, y), (x + r.uniform(-3, 3), y + r.uniform(14, 48))], r.uniform(2, 7), '#9a5228', r.uniform(.2, .5))
            for i in range(14):
                x = -330 + i * 50
                g.ellipse(x, -62, 5, 5, '#11161a', outline='#8a8f92', width=1.6, shade_k=0)
        g.line([(-402, -116), (-280, -114)], 5, tr)
        g.line([(296, -120), (410, -128)], 5, tr)
        g.line([(-256, -85), (282, -85)], 4, tr, .9)
        if vanh:
            g.c.drawPath(O(196, -40, 30, 27), g.paint('#e9e2ce', .95))
            g.c.drawPath(O(196, -40, 30, 27), g.stroke_paint('#a8482f', 5))
        net(g, [(362, -88), (366, -58)], 4, '#6e6a60', 2)                             # mỏ neo
        g.curve([(350, -58), (366, -44), (382, -58)], 6, '#171b1e')
        if khoi > .02:
            smoke(g, -8, -324, 210, 34, c='#55565a', a=.44 * khoi, n=9, wind=-150 if di >= 0 else 130)
    if nuoc:
        g.poly([(-400, 22), (0, 26), (400, 22), (330, 46), (-330, 46)], '#44667a', outline=False, smooth=True, shade_k=0, alpha=.7)
        g.curve([(-380, 22), (-180, 28 + b * .4), (0, 26), (180, 28 - b * .4), (384, 20)], 4.4, '#cfe0e6', .6)
        k = clamp(abs(di) / 40)
        for i in range(4):
            f = (g.t * .6 + i / 4) % 1
            if k > .02:
                g.curve([(372 - f * 60, 16 + f * 10), (398 - f * 40, 4 + f * 12), (420 - f * 14, 18 + f * 12)], 4, '#eef5f6', .75 * k * (1 - f))


@asset('HC-PRP-136', 'Đầu máy hơi nước, toa than và toa gỗ', era='WW2', basis='đầu máy hơi nước chở hàng 1900–1940 bánh lớn nối thanh truyền, toa hàng ván đứng cửa trượt; Leningrad 1941 và 1945, ga trại 1917; không số hiệu; hình thu nhỏ so với người, đặt ở lớp xa, không để người đứng cạnh toa', w=906, h=356)
def dau_may(g, di=0., khoi=1., toa=1, mo=0., den_=1., tay=0., chi='ca'):
    """Thu nhỏ còn chừng 0,45 so với người (phóng 2,2 khi người đứng cạnh). Gốc ở mặt ray giữa đoàn, đầu máy về +x. di: quãng chạy (bánh, thanh truyền theo di); khoi: khói và hơi; toa: 0..4 toa gỗ nối thêm về trái; mo: 0..1 cửa toa trượt; tay: 0..1 bàn tay ấn lên kính toa; den_: đèn trước. chi='toa': riêng một toa gỗ, gốc giữa toa."""
    ray = '#6a6660'

    def banh(x, r, c='#a03a2c', nan=10):
        a = di / r
        ob(g, O(x, -r, r, r), ['#565b5f', '#2b2f32'], 2.6)
        g.c.drawPath(O(x, -r, r * .78, r * .78), g.paint('#1f2224'))
        for i in range(nan):
            z = a + i / nan * TAU
            g.line([(x, -r), (x + r * .8 * math.cos(z), -r + r * .8 * math.sin(z))], 3.6, c)
        g.c.drawPath(O(x, -r, r * .82, r * .82), g.stroke_paint(c, 4))
        ob(g, O(x, -r, r * .24, r * .24), [shade(c, .2), shade(c, -.3)], 2)

    def toa_go(cx, key):
        c = '#8a4a34' if key % 2 == 0 else '#6d6a4a'
        contact(g, cx, 4, 132, 7, .42)
        for x in (cx - 82, cx + 82):
            banh(x, 23, '#7a7f82', 6)
        ob(g, R(cx - 134, -50, 268, 14, 2), ['#4b4f52', '#25282a'], 2.4)
        p = R(cx - 130, -196, 260, 150, 2)
        ob(g, p, [shade(c, .2), shade(c, -.26)], 3, kind='go', a=.45)
        with g.clip(p):
            for i in range(1, 17):
                g.line([(cx - 130 + i * 15.3, -194), (cx - 130 + i * 15.3, -48)], 2, shade(c, -.55), .7)
        for x in (cx - 126, cx + 116):
            ob(g, R(x, -196, 10, 150, 1), [shade(c, .05), shade(c, -.4)], 2)
        ob(g, S([(cx - 142, -194), (cx - 120, -212), (cx, -222), (cx + 120, -212), (cx + 142, -194)]), ['#5a5e60', '#33373a'], 3)
        m = ease(clamp(mo))
        ob(g, R(cx - 40, -184, 80, 136, 1), ['#241a14', '#3a2a1e'], 2.4)              # khoang tối sau cửa
        for i in range(3):
            ob(g, R(cx - 34 + i * 24, -78, 22, 30, 2), ['#b08a5c', '#6f5232'], 2, kind='go')
        with g.at(78 * m, 0):
            ob(g, R(cx - 42, -186, 84, 140, 2), [shade(c, .3), shade(c, -.14)], 2.8, kind='go')
            net(g, [(cx - 38, -180), (cx + 38, -52)], 7, shade(c, .1), 2, smooth=False)
            net(g, [(cx + 38, -180), (cx - 38, -52)], 7, shade(c, .1), 2, smooth=False)
            ob(g, R(cx + 20, -122, 14, 24, 2), ['#9aa0a4', '#5b6165'], 2)
        for x in (cx - 104, cx + 66):                                      # cửa sổ con
            o_kinh(g, R(x, -168, 38, 32, 2), .35, 2.6, '#33241a')
            if tay > .02:
                with g.at(x + 19, -150, alpha=clamp(tay)):
                    ob(g, O(0, 3, 7, 6.6), ['#f0c9a4', '#d29b74'], 1.6)
                    for z in range(4):
                        g.line([(-5.4 + z * 3.6, 0), (-6.6 + z * 4.4, -9)], 3.4, '#eec19a')
                    g.line([(6, 3), (11, -1)], 3.4, '#eec19a')

    if chi == 'toa':
        g.line([(-150, 2), (150, 2)], 5, ray)
        toa_go(0, 0)
        return
    n = int(clamp(toa, 0, 4))
    X = 140 * (1 if n else 0)
    dai = 286 * n
    g.line([(-470 + X - max(0, dai - 286) - (0 if n else -60), 2), (510, 2)], 5, ray)
    g.line([(-470 + X - max(0, dai - 286) - (0 if n else -60), 1), (510, 1)], 1.6, '#c9c5bc')
    for i in range(n):
        toa_go(-332 + X - i * 286 - 28, i)
        ob(g, R(-332 + X - i * 286 + 104, -44, 32, 9, 2), ['#6a6e70', '#35383a'], 2)
    with g.at(X * .98 + 4, 0):
        nh = 1.1 * math.sin(di / 40) if di else 0
        contact(g, 90, 4, 280, 8, .44)
        den = '#2f3437'
        # toa than
        for x in (-168, -98):
            banh(x, 23, '#8a3427', 7)
        ob(g, R(-206, -52, 146, 15, 2), ['#4b4f52', '#25282a'], 2.4)
        r = rnd('than')
        ob(g, S([(-198, -128), (-180, -150), (-150, -160), (-118, -150), (-88, -156), (-66, -130)]), ['#33363a', '#141618'], 2.4)
        for _ in range(16):
            x = r.uniform(-188, -74)
            g.poly([(x - 8, -134), (x - 3, -146), (x + 7, -142), (x + 8, -132)], '#24272b', outline='#0e1012', width=1.4, shade_k=.2)
        ob(g, L([(-206, -134), (-60, -134), (-60, -50), (-206, -50)]), [shade(den, .3), shade(den, -.24)], 3, kind='xuoc', a=.3)
        g.line([(-198, -92), (-68, -92)], 3, '#b0563f', .9)
        # đầu máy
        with g.at(0, nh):
            for x in (292, 326):
                banh(x, 18, '#8a3427', 6)
            for x in (20, 98, 176):
                banh(x, 38, '#b0432f', 12)
            a = di / 38
            cx, cy = 16 * math.cos(a), 16 * math.sin(a)
            net(g, [(20 + cx, -38 + cy), (176 + cx, -38 + cy)], 9, '#c3c8ca', 2.6, smooth=False)      # thanh truyền
            net(g, [(98 + cx, -38 + cy), (262, -44)], 8, '#aeb4b7', 2.6, smooth=False)
            for x in (20, 98, 176):
                g.ellipse(x + cx, -38 + cy, 6, 6, '#e6e9ea', width=2, shade_k=0)
            ob(g, R(236, -60, 54, 34, 4), [shade(den, .34), shade(den, -.2)], 2.6)          # xi lanh
            ob(g, R(-56, -86, 400, 13, 2), ['#b0432f', '#7a2a1c'], 2.4)                    # sàn sơn đỏ
            noi = R(56, -186, 262, 100, 14)
            ob(g, noi, [shade(den, -.1), shade(den, .52), den, shade(den, -.5)], 3.2, (0, -188), (0, -84))      # nồi hơi
            for x in (110, 172, 236):
                ob(g, R(x, -188, 8, 104, 2), ['#c9a04a', '#7d5f22'], 1.6)
            ob(g, R(300, -190, 34, 106, 8), [shade(den, .34), shade(den, -.3)], 3)
            ob(g, O(336, -138, 12, 46), [shade(den, .44), shade(den, -.2)], 2.8)
            cyl(g, L([(272, -186), (308, -186), (304, -246), (318, -258), (262, -258), (276, -246)]), den, 3, hi=.4)      # ống khói
            cyl(g, S([(188, -184), (190, -208), (206, -220), (222, -208), (224, -184)]), '#c9a04a', 2.6)
            cyl(g, S([(128, -184), (130, -202), (144, -210), (158, -202), (160, -184)]), den, 2.6, hi=.4)
            net(g, [(84, -188), (84, -212), (92, -216)], 5, '#c9a04a', 2)                  # còi
            ob(g, L([(-56, -86), (60, -86), (60, -196), (-56, -196)]), [shade(den, .26), shade(den, -.22)], 3.2)      # buồng lái
            for x in (-40, 8):
                ob(g, R(x, -180, 40, 46, 4), ['#ffcf7a', '#b5762e'] if khoi > .1 else ['#3a4348', '#22292d'], 2.6)
            g.line([(-48, -112), (52, -112)], 3, '#b0563f', .9)
            ob(g, S([(-74, -194), (-60, -208), (4, -218), (66, -208), (78, -194)]), ['#4a5053', '#25292b'], 3)
            ob(g, L([(338, -78), (352, -78), (378, -20), (366, -14), (336, -30)]), ['#b0432f', '#6b2318'], 2.8)      # gạt đá
            for q in (350, 362):
                g.line([(q - 6, -72), (q + 6, -18)], 2.4, '#4a1810')
            ob(g, R(318, -208, 24, 20, 4), ['#8f979b', '#4a5154'], 2.4)
            ob(g, O(342, -198, 6, 10), ['#fff3c8', '#e2b04e'] if den_ > .1 else ['#cfd6d8', '#8a9296'], 2)
            if den_ > .1:
                keep, g.tint = g.tint, None
                g.glow(346, -198, 80, '#ffe7ac', .6 * den_)
                g.tint = keep
        if khoi > .02:
            smoke(g, 290, -262, 90, 34, c='#c9c6bf', a=.5 * khoi, n=8, sp=.22, wind=-150 if di >= 0 else 60)
            steam(g, 262, -34, 40, 60, a=.30 * khoi, n=4, sp=.5, key='xi lanh', sway=30)


@asset('HC-PRP-137', 'Xe tải mui bạt', era='WW2', basis='xe tải hai trục mũi dài thập niên 1930–1940, thùng gỗ, mui bạt trên khung cong; làng giấy Nhật 1945 và đường mặt trận; không biển số, không phù hiệu', w=620, h=330)
def xe_tai(g, di=0., bat=1., hang=0., den_=0., khoi=.5, bun=.5, may_=True):
    """Thu nhỏ còn chừng 0,62 so với người (phóng 1,6 khi người đứng cạnh). Gốc ở đất giữa hai trục, đầu xe về +x. di: quãng chạy; bat: 1 mui bạt … 0 tháo bạt còn khung; hang: 0..1 thùng hàng; den_: đèn trước; khoi: khói xả; bun: bùn bám; may_: máy nổ rung."""
    rg = (.9 * math.sin(g.t * 34) if may_ else 0) + (2.2 * math.sin(di / 46) if di else 0)
    c, go = '#6f7a5c', '#8a7354'
    contact(g, 0, 2, 278, 11, .46)
    with g.at(0, rg):
        ob(g, R(-276, -84, 520, 18, 3), ['#3b3f40', '#202324'], 2.6)
        # thùng
        if bat > .5:
            p = S([(-282, -152), (-286, -262), (-270, -290), (-200, -300), (-60, -300), (8, -292), (24, -264), (22, -152)])
            v = '#a89a72'
            ob(g, p, [shade(v, .26), v, shade(v, -.34)], 3.2, (0, -300), (0, -150), kind='min', a=.4)
            with g.clip(p):
                for x in (-218, -148, -78, -10):                                    # khung cong căng dưới bạt
                    g.curve([(x, -302), (x - 2, -230), (x, -150)], 6, shade(v, -.4), .45)
                    g.curve([(x + 6, -302), (x + 4, -230), (x + 6, -150)], 3, shade(v, .5), .5)
                ob(g, S([(-292, -300), (-262, -292), (-252, -220), (-262, -150), (-296, -150)]), [shade(v, -.3), shade(v, -.5)], 2.4)
            dash(g, [(-268, -164), (14, -164)], 4, 5, 22, '#4a4028', .9)
        else:
            for x in (-272, -200, -128, -56, 14):
                net(g, [(x, -150), (x + 1, -268), (x + 12, -292)], 6, '#8d9599', 2.4)
            net(g, [(-262, -292), (24, -292)], 6, '#8d9599', 2.4)
            r = rnd('hàng xe tải')
            for i in range(int(10 * clamp(hang))):
                x, y = -262 + (i % 6) * 46 + (i // 6) * 24, -148 - (i // 6) * 38
                cc = r.choice(('#c2a068', '#a8804a', '#8f9a7a'))
                ob(g, R(x, y - 40, 44, 40, 3), [shade(cc, .14), shade(cc, -.24)], 2.4, kind='go')
                g.line([(x + 4, y - 20), (x + 40, y - 20)], 2.4, shade(cc, -.5), .7)
        for i in range(3):
            ob(g, R(-284, -154 + i * 24, 306, 22, 2), [shade(go, .2), shade(go, -.22)], 2.4, kind='go', rot=90, a=.45)
        for x in (-280, -180, -80, 12):
            ob(g, R(x, -158, 11, 78, 1), ['#5b6165', '#33383b'], 2)
        # ca bin
        cab = S([(32, -84), (32, -232), (42, -250), (112, -252), (130, -238), (146, -176), (148, -84)])
        ob(g, cab, [shade(c, .26), c, shade(c, -.3)], 3.2, kind='xuoc', a=.2)
        o_kinh(g, S([(52, -178), (54, -232), (104, -234), (120, -178)]), .2 * den_, 3, shade(c, -.6))
        g.line([(46, -166), (142, -166)], 2.4, shade(c, -.5), .8)
        g.line([(46, -92), (46, -240)], 2, shade(c, -.5), .6)
        net(g, [(58, -148), (76, -148)], 5, '#aeb4b6', 2)
        ob(g, L([(142, -160), (232, -146), (246, -134), (248, -84), (144, -84)]), [shade(c, .3), c, shade(c, -.28)], 3.2)      # nắp máy
        for i in range(6):
            g.line([(160 + i * 11, -132), (163 + i * 11, -104)], 3, shade(c, -.55), .85)
        ob(g, R(242, -140, 14, 60, 4), ['#9aa1a5', '#4f565a'], 2.6)                       # két nước
        for i in range(4):
            g.line([(245, -132 + i * 14), (253, -132 + i * 14)], 2, '#2a2f32')
        ob(g, R(252, -82, 18, 14, 3), ['#6a7073', '#33383b'], 2.4)
        ob(g, S([(132, -78), (140, -104), (168, -116), (204, -114), (226, -92), (232, -76), (214, -78), (200, -92), (170, -94), (152, -78)]), [shade(c, .14), shade(c, -.36)], 3)      # chắn bùn
        ob(g, O(246, -124, 13, 13), ['#8f979b', '#4a5154'], 2.4)
        ob(g, O(252, -124, 8, 12), ['#fff3c8', '#e2b04e'] if den_ > .1 else ['#cfd6d8', '#8a9296'], 2)
        if den_ > .1:
            keep, g.tint = g.tint, None
            g.beam([(256, -124), (440, -160), (440, -40)], '#ffe9b0', .35 * den_, 8)
            g.glow(256, -124, 54, '#ffe7ac', .5 * den_)
            g.tint = keep
        net(g, [(140, -180), (156, -192)], 3.4, '#6a7073', 2)
        ob(g, R(152, -204, 9, 20, 2), ['#cfd6d8', '#8a9296'], 2)
    for x in (-190, 178):
        banh_lop(g, x, -42, 42, di / 42, '#8a8f7a', 8, 'dia')
        if bun > .05:
            r = rnd(f'bùn bánh{x}')
            for i in range(9):
                a = di / 42 + r.uniform(0, TAU)
                g.ellipse(x + 36 * math.cos(a), -42 + 36 * math.sin(a), 6, 4, '#8f7348', outline=False, shade_k=0, alpha=.8 * bun)
    if khoi > .02 and may_:
        steam(g, -292, -70, 60, 34, '#8d8a84', .26 * khoi, 5, .5, 'xả', -40)
    if di and bun > .05:
        for i in range(4):
            f = (g.t * 1.6 + i / 4) % 1
            soft(g, O(-240 - 70 * f, -10 - 20 * f, 16 + 20 * f, 9 + 9 * f), '#a08a60', .34 * bun * (1 - f), 7)


@asset('HC-PRP-138', 'Xe trượt gỗ chở củi', era='WW2', basis='xe trượt kéo tay Bắc Âu thập niên 1940, hai càng gỗ uốn bịt sắt, dây kéo; trẻ con Na Uy chở củi mùa đông 1942; lá cờ giấy để trắng, không cờ thật', w=396, h=190)
def xe_truot(g, cui_=1., co_=True, keo=0., tuyet=1., di=0.):
    """Gốc ở mặt tuyết giữa hai càng, mũi về +x. cui_: 0..1 lượng củi; co_: lá cờ giấy trắng cắm sau; keo: 0..1 dây kéo căng về phía trước (đầu dây ở (190, -96) khi keo=1); tuyet: tuyết dưới càng; di: quãng trượt."""
    c = '#a5743f'
    if tuyet > .02:
        soft(g, O(-10, 6, 176, 12), '#eef3f8', .9 * tuyet, 6)
        for i in range(4):
            f = (di / 90 + i / 4) % 1
            g.line([(-150 + 60 * f - 30, 8), (-100 + 60 * f - 60, 8)], 3, '#c3d2de', .8 * tuyet)
    contact(g, 0, 2, 130, 6, .34)
    for dy, k in ((-9, -.3), (0, 0.)):                                             # hai càng
        ob(g, tube([(-126, -4 + dy), (-40, -5 + dy), (70, -5 + dy), (118, -18 + dy), (140, -48 + dy), (132, -66 + dy)], 11, 9), [shade(c, .3 + k), shade(c, -.3 + k)], 2.6, kind='go')
        g.curve([(-124, 2 + dy), (-40, 1 + dy), (70, 1 + dy), (116, -11 + dy)], 2.4, '#8d9599')
        for x in (-92, -16, 60):
            ob(g, R(x - 5, -44 + dy, 10, 40, 1), [shade(c, .16 + k), shade(c, -.3 + k)], 2.2, kind='go')
    for i in range(3):
        ob(g, L([(-122, -44 - i * 4), (98, -44 - i * 4), (100, -52 - i * 4), (-120, -52 - i * 4)]), [shade(c, .3 - i * .06), shade(c, -.1)], 2.2, kind='go', rot=90)
    net(g, [(126, -64), (108, -60), (92, -52)], 6, c, 2.2)
    r = rnd('củi trượt')
    n = int(round(11 * clamp(cui_)))
    for i in range(n):                                                             # củi khúc, đầu cắt quay ra
        lop_ = 0 if i < 5 else 1 if i < 9 else 2
        j = i - (0, 5, 9)[lop_]
        x, y = -92 + j * 38 + lop_ * 19, -73 - lop_ * 31
        q = r.uniform(15.5, 18.5)
        cc = r.choice(('#8a6442', '#7a5436', '#e4ddd0'))
        ob(g, O(x, y, q, q), [shade(cc, .1), shade(cc, -.3)], 2.4)
        ob(g, O(x, y, q * .78, q * .78), ['#ecd2a0', '#c79f66'], 1.4)
        for z in (.5, .24):
            g.c.drawPath(O(x + 1, y, q * z, q * z), g.stroke_paint('#a87a44', 1.5, .8))
    if n:
        day(g, [(-116, -50), (-104, -96 - 14 * (n > 5)), (-40, -128 - 18 * (n > 9)), (30, -112), (84, -84), (96, -50)] if n > 5 else [(-116, -50), (-96, -92), (0, -96), (80, -90), (96, -50)], 4, '#c2a46a')
    if tuyet > .3:
        for x, y in ((-96, -92), (-20, -94), (56, -92)):
            if n > 4 and n < 9:
                ob(g, S([(x - 14, y + 4), (x - 6, y - 5), (x + 8, y - 5), (x + 15, y + 4)]), ['#ffffff', '#d5e0ea'], 1.6)
    if co_:
        rod(g, (-118, -46), (-124, -166), 4, '#c9a25c')
        w = 5 * math.sin(g.t * 3.2)
        ob(g, S([(-124, -166), (-146, -170 + w * .4), (-172, -162 + w), (-171, -134 + w), (-146, -140 + w * .4), (-122, -134)]), ['#fbf8ee', '#d9d4c4'], 2.2)
    k = ease(clamp(keo))
    day(g, [(134, -60), (150, lerp(-12, -76, k)), (lerp(176, 170, k), lerp(-2, -86, k)), (lerp(202, 190, k), lerp(-4, -96, k))], 4, '#c2453a')


@asset('HC-PRP-139', 'Thang tre dựng tường, thang gỗ chữ A', era='ALL', basis='thang tre buộc lạt Đông Á và thang gỗ gấp chữ A Âu châu; dùng chung mọi thời kỳ', w=230, h=500)
def thang_(g, kieu='tre', nghieng=13., cao=460., rung=0., do=0.):
    """kieu: 'tre' thang tre dựa tường (gốc ở chân thang, ngả về +x nghieng độ), 'go' thang gỗ thẳng, 'a' thang chữ A đứng tự do (gốc giữa chân). cao: chiều dài; rung: 0..1 rung lắc khi có người leo; do: 0..1 đổ nằm xuống đất. Bậc cách nhau 46, bậc đầu ở 44: leo theo trục nghiêng."""
    w = rung * 1.2 * math.sin(g.t * 17)
    if kieu == 'a':
        c = '#b5894f'
        contact(g, 0, 0, 100, 8, .4)
        for k, dk in ((1, -.26), (-1, 0.)):                                         # chân sau rồi chân trước
            with g.at(0, -cao * .66, rot=k * -14 + w):
                L_ = cao * .68
                for s in (-1, 1):
                    ob(g, L([(s * 20 - 6, 0), (s * 20 + 6, 0), (s * 36 + 7, L_), (s * 36 - 7, L_)]), [shade(c, .2 + dk), shade(c, -.24 + dk)], 2.6, kind='go')
                for i in range(6 if k < 0 else 2):
                    q = (i + 1) / 7 if k < 0 else (i + 1) / 3
                    x = lerp(20, 36, q)
                    ob(g, R(-x - 3, L_ * q - 6, 2 * x + 6, 12, 2), [shade(c, .34 + dk), shade(c, -.1 + dk)], 2.3, kind='go', rot=90)
        ob(g, R(-34, -cao * .66 - 10, 68, 16, 3), [shade(c, .3), shade(c, -.2)], 2.6, kind='go', rot=90)
        day(g, [(-46, -cao * .30), (0, -cao * .27), (46, -cao * .30)], 3.4, '#c2a46a')
        return
    c = '#c9a25c' if kieu == 'tre' else '#9a7044'
    g_ = lerp(nghieng, 88, ease(clamp(do)))
    contact(g, 6, 0, lerp(46, 230, do), 7, .4)
    n = int((cao - 40) / 46)
    with g.at(0, -4 * do, rot=g_ + w):
        for i in range(n):
            y = -44 - i * 46
            x = lerp(33, 26, i / n)
            net(g, [(-x - 7, y), (x + 7, y)], 9 if kieu == 'tre' else 11, shade(c, .08), 2.6, smooth=False)
            g.line([(-x, y - 2), (x, y - 2)], 2.2, shade(c, .5), .7)
        for s in (-1, 1):
            p = tube([(s * 36, 2), (s * 32, -cao * .5), (s * 26, -cao)], 14 if kieu == 'tre' else 13, 11)
            ob(g, p, [shade(c, .34), c, shade(c, -.34)], 2.7, (s * 36 - 7, 0), (s * 36 + 7, 0), kind=None if kieu == 'tre' else 'go')
            if kieu == 'tre':
                for i in range(int(cao / 74)):                                      # mấu tre
                    y = -34 - i * 74 - (16 if s > 0 else 0)
                    x = s * lerp(36, 26, -y / cao)
                    g.line([(x - 7.6, y), (x + 7.6, y)], 3.4, shade(c, -.5), .85)
                    g.line([(x - 7, y - 3), (x + 7, y - 3)], 1.8, shade(c, .5), .8)
            for i in range(n):                                                      # lạt buộc hoặc mộng
                y = -44 - i * 46
                x = s * lerp(33, 26, i / n)
                if kieu == 'tre':
                    for q in (-3, 1, 5):
                        g.line([(x - 8, y + q + 2), (x + 8, y + q - 3)], 2.6, '#6d5226')
                else:
                    g.ellipse(x, y, 2.6, 2.6, '#3a2a1c', outline=False, shade_k=0)


@asset('HC-PRP-140', 'Máy bay nhỏ tìm người, đèn nháy', era='WW3', basis='hư cấu: máy bay cánh cao một chong chóng kiểu dân dụng thập niên 1960–1990, dùng để tìm người và thả hàng; không vũ khí, không phù hiệu', w=640, h=420)
def may_bay(g, goc='ngang', cao=230., nghieng=-3., nhay=1., mo=0., day_nhay=0.):
    """Thu nhỏ (cảnh xa và cảnh ngước). goc: 'ngang' nhìn ngang, 'bung' ngước nhìn bụng máy bay; cao: độ cao so với gốc ở mặt đất (0: gốc giữa thân); nghieng: độ ngóc/chúc hoặc lượn; nhay: 0..1 đèn nháy đỏ, xanh, trắng; mo: 0..1 cửa bụng mở; day_nhay: dời pha nháy."""
    if cao > 60:
        contact(g, 0, 0, 170, 10, .22)
    c, soc = '#e6e2d4', '#c9793a'
    b = 5 * math.sin(g.t * .9)
    pha_ = (g.t * 1.1 + day_nhay) % 1
    do = nhay * (1. if pha_ < .16 else 0.)
    tr = nhay * (1. if .5 < pha_ < .58 or .66 < pha_ < .74 else 0.)

    def den(x, y, cc, k):
        g.ellipse(x, y, 5, 4.4, mix(shade(cc, -.4), '#ffffff', .6 * k), width=1.6, shade_k=0)
        if k > .05:
            keep, g.tint = g.tint, None
            g.glow(x, y, 74, cc, .95 * k)
            g.glow(x, y, 20, '#ffffff', .8 * k)
            g.tint = keep

    with g.at(0, -cao + b, rot=nghieng + .8 * math.sin(g.t * .7)):
        if goc == 'bung':
            ob(g, L([(-300, -34), (-306, -10), (-290, 34), (290, 34), (306, -10), (300, -34)]), [shade(c, -.10), shade(c, -.34)], 3)      # cánh ngang
            for s in (-1, 1):
                g.poly([(s * 300, -32), (s * 250, -33), (s * 246, 33), (s * 290, 32)], soc, outline=False, shade_k=0, alpha=.9)
                g.line([(s * 60, 18), (s * 236, 20)], 2, shade(c, -.55), .7)
                net(g, [(s * 26, 6), (s * 130, 0)], 5, '#9aa1a5', 2.2)
            ob(g, S([(-88, 176), (-96, 192), (-84, 206), (0, 208), (84, 206), (96, 192), (88, 176), (0, 172)]), [shade(c, -.10), shade(c, -.36)], 2.8)
            than = S([(-16, -128), (-28, -96), (-32, -20), (-26, 60), (-12, 190), (0, 214), (12, 190), (26, 60), (32, -20), (28, -96), (16, -128)])
            ob(g, than, [shade(c, -.34), shade(c, .06), shade(c, -.38)], 3, (-32, 0), (32, 0))
            g.line([(-20, 60), (-8, 184)], 3, soc)
            g.line([(20, 60), (8, 184)], 3, soc)
            m = ease(clamp(mo))
            ob(g, R(-15, 14, 30, 44, 3), ['#2b3033', '#3d4447'] if m > .05 else [shade(c, -.1), shade(c, -.3)], 2.2)
            if m > .05:
                for s in (-1, 1):
                    ob(g, L([(s * 15, 14), (s * (15 + 14 * m), 18), (s * (15 + 14 * m), 54), (s * 15, 58)]), [shade(c, 0), shade(c, -.3)], 2)
            for x, y in ((-44, -44), (44, -44), (0, -92)):                             # bánh cố định
                net(g, [(x * .5, y), (x, y)], 4, '#6e7579', 2)
                ob(g, R(x - 6, y - 14, 12, 28, 5), ['#4a4d50', '#1d1f21'], 2)
            g.ellipse(0, -134, 8, 7, '#8d9599', width=2)
            for k in range(3):
                a = g.t * 31 + k * TAU / 3
                g.line([(0, -136), (50 * math.cos(a), -136 + 7 * math.sin(a))], 5, '#2b2f32', .55)
            g.ellipse(0, -136, 52, 7, '#dfe6ea', outline=False, shade_k=0, alpha=.16)
            den(-302, -8, '#ff4a3a', do)
            den(302, -8, '#4ae08a', do)
            den(0, 78, '#ffffff', tr)
            return
        ob(g, S([(-232, -20), (-262, -92), (-240, -98), (-206, -40), (-170, -18)]), [shade(soc, .16), shade(soc, -.24)], 2.8)      # đuôi đứng
        than = S([(-250, -18), (-160, -34), (-60, -52), (20, -60), (78, -44), (150, -34), (178, -12), (166, 14), (100, 32), (0, 34), (-100, 20), (-236, -2)])
        ob(g, than, [shade(c, .24), c, shade(c, -.4)], 3, (0, -58), (0, 34))
        with g.clip(than):
            g.poly([(-260, -14), (-60, -8), (190, -2), (190, 8), (-60, 6), (-260, -4)], soc, outline=False, smooth=True, shade_k=0)
        for q in ([(24, -50), (62, -44), (84, -22), (30, -20)], [(-14, -48), (16, -50), (20, -20), (-14, -18)], [(-48, -42), (-22, -46), (-22, -18), (-48, -16)]):
            o_kinh(g, S(q), .35, 2.4, '#4a4d50')
        ob(g, L([(-256, -20), (-196, -26), (-188, -18), (-250, -10)]), [shade(c, 0), shade(c, -.34)], 2.4)
        for x in (-10, 24):
            net(g, [(x + 22, 6), (x - 6, -58)], 5, '#aeb4b6', 2.2, smooth=False)            # thanh chống cánh
        ob(g, S([(-70, -62), (-76, -70), (-40, -80), (40, -80), (66, -72), (64, -62), (0, -58)]), [shade(c, .3), shade(c, -.2)], 3)      # cánh cao nhìn cạnh
        g.line([(-66, -66), (60, -68)], 4, soc)
        for x, y in ((-22, 62), (118, 60)):
            net(g, [(x - 8 if x < 0 else x - 4, 26), (x, y - 4)], 5, '#6e7579', 2.2)
            ob(g, O(x, y, 14, 14), ['#4a4d50', '#1d1f21'], 2.4)
            ob(g, O(x, y, 5, 5), ['#c2c8ca', '#7c858a'], 1.6)
        if mo > .02:
            with g.at(-52, 28, rot=70 * ease(clamp(mo))):
                ob(g, R(0, -3, 50, 6, 2), [shade(c, .1), shade(c, -.3)], 2)
        ob(g, S([(172, -20), (188, -12), (194, -6), (188, 2), (172, 8)]), ['#8d9599', '#4c5357'], 2.4)
        k = math.sin(g.t * 37)
        g.ellipse(190, -6, 7, 62, '#dfe6ea', outline=False, shade_k=0, alpha=.20)
        g.line([(190, -6 - 60 * k), (190, -6 + 60 * k)], 6, '#2b2f32', .7)
        den(-244, -96, '#ff4a3a', do)
        den(-4, -80, '#4ae08a', do)
        den(10, 38, '#ffffff', tr)


@asset('HC-PRP-141', 'Cáng vải hai người khiêng', era='WW1', basis='cáng quân y 1914–1918: hai đòn gỗ, vải bạt đóng đinh, chân sắt thấp; đường tuyết Carnia 1916; không dấu hiệu, không cảnh thương tích', w=520, h=130)
def cang(g, cao=0., chan_=0., tay=0., tuyet=0., nhun=0., chi='ca'):
    """Gốc ở đất giữa cáng; hai đầu đòn ở x=±250. cao: nâng khỏi đất (px, khiêng ngang hông chừng 130); chan_: 0..1 có người nằm đắp chăn kín (chỉ thấy khối chăn); tay: 0..1 bàn tay thõng khỏi chăn, nắm con tem;
    tuyet: 0..1 tuyết bám chăn; nhun: 0..1 rập rình theo bước khiêng. chi='gap': cáng gấp lại dựng vào vách."""
    c, v = '#a07a4a', '#c8bc98'
    if chi == 'gap':
        contact(g, 0, 0, 46, 7, .42)
        for x, r_ in ((-13, -3), (13, 2.4)):
            with g.at(x, 0, rot=r_):
                ob(g, tube([(0, -4), (0, -230), (0, -456)], 13, 11), [shade(c, .26), shade(c, -.3)], 2.6, kind='go')
        p = S([(-20, -60), (-26, -180), (-22, -390), (0, -398), (24, -390), (27, -180), (20, -60), (0, -54)])
        ob(g, p, [shade(v, .2), shade(v, -.3)], 2.8, kind='min')
        for y in (-110, -230, -344):
            g.line([(-26, y), (27, y + 4)], 8, '#5a4a32')
            g.line([(-26, y), (27, y + 4)], 5, '#a08a5c')
        nep(g, [(-4, -70), (-8, -220), (-2, -380)], 4, v)
        return
    y = -cao - (3.5 * abs(math.sin(g.t * 5.2)) * nhun if cao > 4 else 0)
    contact(g, 0, 2, 210, 9 if cao < 8 else 13, .42 if cao < 8 else .22)
    with g.at(0, y, rot=nhun * .8 * math.sin(g.t * 5.2 / 2)):
        for x in (-150, 150):                                                      # chân sắt
            net(g, [(x - 13, -26), (x - 13, -3), (x + 13, -3), (x + 13, -26)], 5, '#6e7579', 2.4, smooth=False)
        ob(g, tube([(-252, -44), (0, -43), (252, -44)], 11, 11), [shade(c, 0), shade(c, -.44)], 2.5, kind='go', rot=90)      # đòn xa
        vai_ = S([(-182, -44), (-120, -36), (0, -30), (120, -36), (182, -44), (184, -30), (120, -20), (0, -14), (-120, -20), (-184, -30)])
        ob(g, vai_, [shade(v, .22), shade(v, -.26)], 2.6, kind='min', a=.4)
        if chan_ > .02:
            k = clamp(chan_)
            m = '#8d8570'
            ob(g, S([(-170, -40), (-160, -62), (-126, -68), (-112, -54), (-116, -38)]), ['#efe8d6', '#c4baa0'], 2.4, kind='min')      # gối
            p = S([(-120, -34), (-122, -40 - 30 * k), (-104, -44 - 50 * k), (-78, -44 - 46 * k), (-52, -46 - 40 * k), (0, -48 - 42 * k), (60, -46 - 30 * k), (120, -46 - 28 * k), (150, -46 - 44 * k), (168, -44 - 34 * k), (172, -34), (160, -14), (0, -4), (-112, -14)])
            ob(g, p, [shade(m, .3), m, shade(m, -.4)], 3, kind='min', a=.4)
            for a, b in ((-70, -60), (-10, -4), (60, 66), (120, 124)):
                nep(g, [(a, -44 - 36 * k), (b, -34), (b + 4, -14)], 4, m)
            g.curve([(-114, -26), (0, -16), (164, -26)], 5, '#5f3f34', .7)
            if tuyet > .02:
                for x, h in ((-84, 88), (0, 88), (66, 74), (152, 88)):
                    ob(g, S([(x - 26, -h * k + 6 - 4), (x - 10, -h * k - 9), (x + 14, -h * k - 8), (x + 28, -h * k + 4)]), ['#ffffff', '#d5e0ea'], 1.5)
            if tay > .02:
                w = 2 * math.sin(g.t * 1.6)
                with g.at(-46, -22, alpha=clamp(tay)):
                    ob(g, tube([(0, 0), (4 + w * .3, 18), (2 + w, 36)], 15, 11), ['#6f7a6a', '#4c5548'], 2.3)
                    ob(g, S([(-5 + w, 34), (8 + w, 34), (10 + w, 46), (4 + w, 55), (-5 + w, 50)]), ['#eac3a0', '#c69470'], 2)
                    ob(g, R(-4 + w, 47, 14, 12, 0), ['#c2553f', '#8f3324'], 1.6)
        else:
            ob(g, S([(-172, -40), (-170, -60), (-140, -66), (-116, -58), (-114, -38)]), ['#efe8d6', '#c4baa0'], 2.4, kind='min')
            for i in range(3):                                                     # chăn gấp cuối cáng
                ob(g, R(84, -54 - i * 13, 76, 14, 6), [shade('#8d8570', .2 - i * .04), shade('#8d8570', -.28)], 2.3, kind='min')
            for x in (106, 136):
                net(g, [(x, -40), (x - 2, -78), (x + 4, -92)], 4.4, '#6b4a2c', 1.8)
        ob(g, tube([(-254, -32), (0, -30), (254, -32)], 12, 12), [shade(c, .34), shade(c, -.3)], 2.6, kind='go', rot=90)      # đòn gần
        for x in range(-168, 180, 28):
            g.ellipse(x, -28, 2.4, 2.4, '#3a2a1c', outline=False, shade_k=0)


@asset('HC-PRP-142', 'Khung cửa có cánh mở, ánh sáng lọt', era='ALL', basis='ba kiểu cửa dùng lại: ván ghép bản lề sắt Trung cổ, pa-nô sơn Âu châu đầu thế kỷ 20, cửa gỗ hai lớp nẹp Á Đông', w=520, h=480)
def khung_cua(g, mo=.45, kieu='van', sang=.8, khoa=False, tuong=True, mau=''):
    """Gốc ở ngưỡng cửa giữa khung; lòng cửa rộng 170, cao 390. mo: 0 đóng … 1 mở hết (cánh xoay quanh bản lề trái về phía người xem); kieu: 'van', 'pano', 'a_dong'; sang: 0..1 ánh sáng phía sau (0: tối đen); khoa: khóa móc; tuong: viền tường quanh khung; mau: màu sơn cánh."""
    go = '#7a5836'
    W, H = 170., 390.
    c = mau or {'van': '#8a6238', 'pano': '#5f7f78', 'a_dong': '#7a4a30'}[kieu]
    e = ease(clamp(mo))
    contact(g, 0, 2, 232 if tuong else 116, 9, .4)
    if tuong:
        t = {'van': '#a89c88', 'pano': '#b0705a', 'a_dong': '#cdbb94'}[kieu]
        r = rnd(f'mép tường {kieu}')
        bac = lambda i: 126 + 118 * max(0., 1 - i / 7.) ** 1.25 + (14 if i % 2 else 0)      # mảng tường vỡ bậc, chân rộng
        mep = [(-bac(i // 2) + r.uniform(-5, 5), -((i + 1) // 2) * 40) for i in range(23)] + [(-90 + i * 45, -458 + r.uniform(-9, 9)) for i in range(5)] + [(bac(i // 2 + 1) + r.uniform(-5, 5), -((i + 1) // 2) * 40) for i in range(22, -1, -1)]
        p = skia.Op(L(mep), R(-W / 2 - 16, -H - 18, W + 32, H + 40, 2), skia.PathOp.kDifference_PathOp)
        ob(g, p, [shade(t, .16), shade(t, -.24)], 3, kind='dat', a=.4)
        with g.clip(p):
            r = rnd(f'tường cửa {kieu}')
            if kieu != 'a_dong':
                for j in range(12):
                    y = -j * 40
                    g.line([(-270, y), (270, y + r.uniform(-3, 3))], 2.4, shade(t, -.45), .6)
                    for x in range(-280, 290, 62):
                        xx = x + (31 if j % 2 else 0) + r.uniform(-6, 6)
                        g.line([(xx, y), (xx, y - 40)], 2.4, shade(t, -.45), .6)
            else:
                for _ in range(44):
                    x, y = r.uniform(-240, 240), r.uniform(-460, -10)
                    g.line([(x, y), (x + r.uniform(8, 20), y + r.uniform(-3, 3))], 1.8, '#8f7a4c', .6)
    lo = R(-W / 2, -H, W, H)
    keep = g.tint
    if sang > .02:
        fill(g, lo, [mix('#2a2320', '#fff0c4', sang), mix('#1c1715', '#eab566', sang)])
    else:
        fill(g, lo, ['#241d1a', '#12100f'])
    g.c.drawPath(lo, g.stroke_paint('#1d1511', 3))
    if e > .02 and sang > .02:                                                    # vệt sáng đổ ra sàn
        g.tint = None
        g.poly([(-W / 2 + W * .16 * e, 0), (W / 2, 0), (W / 2 + 110, 58), (-W / 2 + 40 * e, 58)], '#ffd993', outline=False, shade_k=0, alpha=.34 * sang * e)
        g.tint = keep
    for x in (-W / 2 - 16, W / 2):                                                 # khung
        ob(g, R(x, -H - 6, 16, H + 6, 1), [shade(go, .2), shade(go, -.26)], 2.8, kind='go')
    ob(g, R(-W / 2 - 22, -H - 22, W + 44, 22, 2), [shade(go, .26), shade(go, -.2)], 2.8, kind='go', rot=90)
    ob(g, R(-W / 2 - 20, -8, W + 40, 14, 2), [shade(go, .3), shade(go, -.24)], 2.6, kind='go', rot=90)
    # cánh cửa xoay về phía người xem
    a = e * math.radians(112)
    x1 = -W / 2 + W * math.cos(a)
    d = 34 * math.sin(a)                                                            # mép ngoài gần người xem: cao thêm
    q = quad((-W / 2, -H + 2), (x1, -H - d), (x1, -4 + d), (-W / 2, -6))
    cc = shade(c, -.12 - .16 * math.sin(a))
    if abs(x1 + W / 2) > 7:
        if e > .05:
            soft(g, L([q(.1, 1), q(1, 1), (x1 + 26, d + 10), (-W / 2 + 10, 10)]), a=.3, blur=8)
        p = L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)])
        ob(g, p, [shade(cc, .26), shade(cc, -.16)], 3, kind='go', a=.5)
        if kieu == 'van':
            for i in range(1, 5):
                g.line([q(i / 5, .005), q(i / 5, .995)], 2.8, shade(cc, -.6), .85)
            for v in (.16, .82):
                g.line([q(0, v), q(.84, v)], 15, '#1e2224')
                g.line([q(0, v), q(.82, v)], 10, '#4d5559')
                for u in (.1, .34, .58, .78):
                    g.ellipse(*q(u, v), 3, 3, '#a4acb0', outline=False, shade_k=0)
        elif kieu == 'pano':
            for v0, v1 in ((.05, .38), (.44, .60), (.66, .95)):
                for u0, u1 in ((.10, .46), (.54, .90)):
                    ob(g, L(manh(q, u0, v0, u1, v1)), [shade(cc, -.16), shade(cc, .20)], 2.2)
        else:
            for v in (.10, .5, .90):
                g.line([q(.02, v), q(.98, v)], 14, shade(cc, -.6))
                g.line([q(.02, v), q(.98, v)], 10, shade(cc, .22))
            for i in range(1, 4):
                g.line([q(i / 4, .01), q(i / 4, .99)], 2.4, shade(cc, -.6), .7)
            g.c.drawPath(O(*q(.86, .54), 8, 10), g.stroke_paint('#c9a04a', 4))
        x, y = q(.88, .54)
        if kieu != 'a_dong':
            net(g, [(x, y - 11), (x - 3, y), (x, y + 11)], 5, '#c9a04a' if kieu == 'pano' else '#5b6367', 2.2)
        if khoa:
            g.c.drawPath(O(x, y + 13, 8, 10), g.stroke_paint('#2a2f32', 6))
            g.c.drawPath(O(x, y + 13, 8, 10), g.stroke_paint('#9aa1a5', 3))
            ob(g, R(x - 12, y + 16, 24, 22, 4), ['#d3a04a', '#8a6426'], 2.4)
            g.ellipse(x, y + 26, 2.6, 4, '#1d1511', outline=False, shade_k=0)
    x, y = q(1, 0)
    g.line([q(1, 0), q(1, 1)], 6 + 3 * math.sin(a), shade(cc, .1))                  # cạnh cánh dày
    for v in (.14, .5, .86):
        ob(g, R(-W / 2 - 6, -H * (1 - v) - 13, 9, 26, 2), ['#6b7276', '#33393c'], 2)


@asset('HC-PRP-143', 'Cổng thành hai cánh đóng đinh, then ngang', era='CQ', basis='cổng thành đất nện Đông Á thời cổ: lối đi hình thang chống cột và xà gỗ (vòm xây chỉ có về sau), lầu gỗ mái ngói, cánh gỗ đóng đinh mũ đồng, then ngang; lau=False: cổng vòm đá cho Âu châu Trung cổ; không biển chữ', w=760, h=850)
def cong_thanh(g, mo=0., then=1., rung=0., duoc=0., sang=.5, lau=True):
    """Gốc ở ngưỡng cổng; lòng cổng rộng 380, cao 440. mo: 0 đóng … 1 mở toang; then: 0..1 then ngang đã cài (0 dựng bên cạnh); rung: 0..1 cánh rung khi bị đập; duoc: 0..1 hai đuốc trên tường cháy; sang: ánh ngoài cổng khi mở; lau: True cổng Đông Á khung gỗ có lầu, False cổng vòm đá trơn."""
    d = '#b39a72'
    contact(g, 0, 2, 340, 12, .42)
    W, H = 190., 440.
    go_ = lau                                                                      # cổng Đông Á cổ: lối đi hình thang chống cột và xà gỗ, vòm đá chỉ có về sau
    vom = L([(-W, 0), (-W * .80, -H), (W * .80, -H), (W, 0)]) if go_ else L([(-W, 0), (-W, -H * .66)] + [(-W * math.cos(math.radians(a)), -H * .66 - H * .34 * math.sin(math.radians(a))) for a in range(0, 181, 12)] + [(W, -H * .66), (W, 0)])
    tg = L([(-336, 0), (-316, -520), (-316, -580), (-262, -580), (-262, -546), (-196, -546), (-196, -580), (-128, -580), (-128, -546), (-62, -546), (-62, -580), (6, -580), (6, -546), (72, -546), (72, -580), (140, -580), (140, -546), (206, -546), (206, -580), (262, -580), (262, -546), (316, -546), (316, -520), (336, 0)])
    if lau:
        go = '#7d3f2c'
        ob(g, R(-196, -716, 392, 180), ['#4a3226', '#2b1d17'], 3, kind='go')
        for i in range(6):                                                         # song cửa giữa các cột
            x = -196 + i * 65.3
            for k in range(1, 5):
                g.line([(x + k * 13, -708), (x + k * 13, -604)], 5, '#a5764a')
            g.line([(x, -656), (x + 65, -656)], 5, '#a5764a')
        ob(g, R(-214, -606, 428, 14, 2), [shade(go, .3), shade(go, -.2)], 2.6, kind='go', rot=90)      # lan can
        for i in range(15):
            ob(g, R(-210 + i * 29.6, -594, 8, 40, 1), [shade(go, .2), shade(go, -.3)], 2, kind='go')
        for i in range(7):
            ob(g, tube([(-196 + i * 65.3, -546), (-196 + i * 65.3, -630), (-196 + i * 65.3, -720)], 15, 14), [shade(go, .34), shade(go, -.36)], 2.6, kind='go')
        ob(g, S([(-292, -704), (-262, -716), (262, -716), (292, -704), (250, -690), (-250, -690)]), ['#3f3a36', '#26221f'], 2.8)
        q = [(-176, -816), (176, -816), (286, -712), (-286, -712)]
        tiles(g, q, 26, 6, '#5f6468', 'ngói lầu cổng')
        for k in (-1, 1):                                                          # góc đao cong
            net(g, [(k * 176, -816), (k * 232, -760), (k * 286, -716), (k * 316, -728)], 13, '#6d7276', 2.8)
        net(g, [(-190, -826), (-150, -820), (0, -818), (150, -820), (190, -826)], 17, '#6d7276', 2.8)
    ob(g, tg, [shade(d, .2), d, shade(d, -.3)], 3.6, (0, -590), (0, 0), kind='dat', a=.55)
    with g.clip(skia.Op(tg, vom, skia.PathOp.kDifference_PathOp)):
        r = rnd('lớp đất nện')
        for i in range(17):                                                        # lớp đất nện
            y = -18 - i * 32
            g.curve([(-340, y + r.uniform(-3, 3)), (-120, y + r.uniform(-4, 4)), (120, y + r.uniform(-4, 4)), (340, y + r.uniform(-3, 3))], 2.6, shade(d, -.42), .55)
        for _ in range(40):
            g.ellipse(r.uniform(-320, 320), r.uniform(-540, -10), 3.4, 3.4, shade(d, -.5), outline=False, shade_k=0, alpha=.7)      # lỗ giàn
        if not go_:
            for a in range(-6, 187, 13):                                               # đá vòm
                x0, y0 = -math.cos(math.radians(a)), math.sin(math.radians(a))
                z = [(W * x0 * k, -H * .66 - H * .34 * y0 * k - 0) for k in (1., 1.2)]
                g.line([(z[0][0], z[0][1]), (z[1][0], z[1][1])], 3, shade(d, -.55), .8)
            g.c.drawPath(L([(-W * 1.2 * math.cos(math.radians(a)), -H * .66 - H * .41 * math.sin(math.radians(a))) for a in range(0, 181, 9)], False), g.stroke_paint(shade(d, -.55), 3.4))
            for s in (-1, 1):
                for i in range(7):
                    g.line([(s * W, -i * 42), (s * W * 1.2, -i * 42)], 3, shade(d, -.55), .7)
                g.line([(s * W * 1.2, 0), (s * W * 1.2, -H * .66)], 3.4, shade(d, -.55))
    fill(g, vom, [mix('#2a2522', '#f2dca8', sang * clamp(mo * 1.6)), mix('#171412', '#c9a46a', sang * clamp(mo * 1.6))])
    if go_:                                                                        # khung gỗ: cột nghiêng, hàng cột phụ, xà chồng
        gk = '#6d4a30'
        for s in (-1, 1):
            for k, w_ in ((1.17, 17), (1.055, 24)):
                x0, x1 = s * W * k, s * W * (.80 + (k - 1) * .9)
                ob(g, tube([(x0, 0), ((x0 + x1) / 2, -H / 2), (x1, -H - 8)], w_, w_ - 3), [shade(gk, .24), shade(gk, -.36)], 2.8, kind='go')
        for i, (hw, y) in enumerate(((.98, -H - 10), (1.10, -H - 34))):
            ob(g, R(-W * hw, y - 20, 2 * W * hw, 22, 3), [shade(gk, .30 - .1 * i), shade(gk, -.24)], 2.8, kind='go', rot=90)
    e = ease(clamp(mo))
    z = rung * 2.4 * math.sin(g.t * 41) * math.exp(-((g.t * 1.4) % 1) * 5)
    with g.clip(vom):
        if e > .3 and sang > .1:
            g.poly([(-60, 0), (60, 0), (22, -150), (-20, -150)], '#e9cf9a', outline=False, shade_k=0, alpha=.8 * e)      # đường ngoài cổng
            g.curve([(-190, -150), (-60, -164), (70, -152), (190, -168)], 4, '#8f8a5c', .8)
        for s in (-1, 1):
            w = W * lerp(1, .20, e)
            k = 46 * math.sin(e * math.pi / 2)
            q = quad((s * W, -H - 6), (s * (W - w) + z * s, -H - 6 + k), (s * (W - w) + z * s, -k * .16), (s * W, 0))
            c = shade('#7d5230', -.18 * e)
            ob(g, L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), [shade(c, .16), shade(c, -.3)], 3.2, kind='go', a=.6)
            for i in range(1, 5):
                g.line([q(i / 5, 0), q(i / 5, 1)], 2.8, shade(c, -.6), .8)
            for v in (.24, .46, .68, .90):
                g.line([q(0, v), q(1, v)], 17 if e < .5 else 12, shade(c, -.62))
                g.line([q(0, v), q(1, v)], 12 if e < .5 else 8, shade(c, .06))
                for i in range(5):
                    x, y = q(.1 + i * .2, v)
                    r_ = 6.4 * lerp(1, .55, e)
                    ob(g, O(x, y, r_ * lerp(1, .5, e), r_), ['#e4c47a', '#8f6a2c'], 1.8)
            if e < .7:
                x, y = q(.80, .39)
                ob(g, O(x, y - 12, 10, 10), ['#c9a04a', '#7d5a22'], 2.2)              # vòng kéo
                g.c.drawPath(O(x, y + 2, 12, 14), g.stroke_paint('#3a2a14', 7))
                g.c.drawPath(O(x, y + 2, 12, 14), g.stroke_paint('#d3a850', 4))
        g.c.drawPath(vom, g.stroke_paint('#1d1511', 9, .5))
    g.c.drawPath(vom, g.stroke_paint(shade(d, -.68), 4))
    t = ease(clamp(then)) * (1 - e)
    if t > .5:                                                                     # then ngang và tai giữ then
        for x in (-150, -46, 46, 150):
            ob(g, R(x - 9, -206, 18, 54, 3), ['#5b6367', '#2c3235'], 2.4)
        ob(g, R(-182 + z, -194, 364, 30, 4), ['#a5743f', '#6b4526'], 3, kind='go', rot=90, a=.6)
        for x in (-150, -46, 46, 150):
            ob(g, R(x - 9, -170, 18, 18, 3), ['#6b7276', '#33393c'], 2.2)
    else:
        with g.at(228, 0, rot=-7):
            ob(g, R(-15, -364, 30, 364, 4), ['#a5743f', '#6b4526'], 3, kind='go', a=.6)
    for s in (-1, 1):
        x = s * 266
        net(g, [(x, -300), (x + s * -4, -330), (x - s * 14, -352)], 7, '#4d5559', 2.4)
        ob(g, L([(x - s * 14 - 9, -352), (x - s * 14 + 9, -352), (x - s * 14 + 13, -378), (x - s * 14 - 13, -378)]), ['#5b6367', '#2c3235'], 2.4)
        if duoc > .02:
            keep, g.tint = g.tint, None
            g.glow(x - s * 14, -400, 130, '#ffa648', .5 * duoc)
            g.tint = keep
            flame(g, x - s * 14, -374, 62 * duoc, phase=s)


@asset('HC-PRP-144', 'Hàng rào và cổng ngõ: tre, ván, kẽm trại', era='ALL', basis='hàng rào nứa cổng chống Bắc Bộ, hàng rào ván sân sau nhà gạch Belfast 1941 có lỗ thủng tròn, rào kẽm lán trại 1916–1917 (dây trơn)', w=640, h=250)
def hang_rao(g, kieu='tre', mo=0., thung=0., do=0., dai=3, cong=True):
    """Gốc ở đất giữa rào; mỗi nhịp 200. kieu: 'tre' nứa đan cổng ngõ, 'van' ván đứng, 'kem' cọc và dây trơn. mo: 0..1 cánh cổng mở (tre, van); thung: 0..1 lỗ thủng tròn ở nhịp giữa ('van'); do: 0..1 một nhịp đổ nghiêng; dai: số nhịp (1..6); cong: nhịp giữa là cổng."""
    n = int(clamp(dai, 1, 6))
    x0 = -n * 100.
    r = rnd(f'rào{kieu}')
    contact(g, 0, 1, n * 104, 7, .36)
    giua = n // 2
    for i in range(n):
        a, b = x0 + i * 200, x0 + (i + 1) * 200
        la_cong = cong and i == giua and kieu != 'kem'
        g.c.save()
        if do > .02 and i == (giua + 1 if n > 1 else 0) % n and not la_cong:
            g.c.translate(a, 0); g.c.skew(.75 * do, .05 * do); g.c.scale(1, 1 - .62 * do); g.c.translate(-a, 0)      # đổ ngửa ra sau
        if kieu == 'tre':
            c = '#b39a5c'
            if la_cong:
                e = ease(clamp(mo))
                with g.at(a + 14, 0):
                    g.c.scale(lerp(1, .34, e), 1)
                    g.c.skew(0, -.18 * e)
                    for k in range(8):
                        x = 6 + k * 22.4
                        net(g, [(x, -8), (x, -168)], 8, shade(c, r.uniform(-.1, .16)), 2.4, smooth=False)
                    for y in (-34, -92, -150):
                        net(g, [(-2, y), (170, y)], 9, shade(c, .1), 2.4, smooth=False)
                    net(g, [(4, -34), (164, -150)], 8, c, 2.4, smooth=False)
                net(g, [(a, -222), (b, -228)], 13, shade(c, -.1), 2.6, smooth=False)      # xà cổng và mái rạ nhỏ
                ob(g, S([(a - 22, -218), (a + 20, -256), (b - 20, -260), (b + 24, -222), ((a + b) / 2, -232)]), ['#c9ad68', '#8a6c34'], 2.8, kind='xuoc', a=.5)
                rom(g, (a + b) / 2, -224, 224, 16, 'mái ngõ', '#d6bb74', 26)
            else:
                for k in range(15):
                    x = a + 8 + k * 13.2
                    h = 150 + r.uniform(-16, 20)
                    cc = shade(c, r.uniform(-.2, .2))
                    net(g, [(x + r.uniform(-3, 3), 0), (x, -h)], 7, cc, 2.2, smooth=False)
                    if k % 3 == 0:
                        g.line([(x - 4, -h * .55), (x + 4, -h * .55)], 2.2, shade(cc, -.5))
                for y in (-46, -112):
                    net(g, [(a, y + r.uniform(-3, 3)), (b, y + r.uniform(-3, 3))], 8, shade(c, .14), 2.4, smooth=False)
                    for k in range(3):
                        x = a + 34 + k * 66
                        g.line([(x - 5, y - 7), (x + 5, y + 7)], 3, '#6d5226')
                        g.line([(x + 5, y - 7), (x - 5, y + 7)], 3, '#6d5226')
            for x in ((a, b) if i == n - 1 else (a,)):
                h = 226 if la_cong or (cong and i == giua + 1) or (x == b and cong and i == giua) else 178
                ob(g, tube([(x, 4), (x + 1, -h * .5), (x, -h)], 17, 14), [shade(c, .24), shade(c, -.4)], 2.7)
                for y in range(40, h, 52):
                    g.line([(x - 8, -y), (x + 8, -y)], 3, shade(c, -.52), .8)
        elif kieu == 'van':
            c = '#8d7a62'
            lo = O((a + b) / 2, -98, 62 * thung, 60 * thung) if thung > .02 and i == giua else None
            for y in (-40, -138):
                p = R(a, y - 7, 200, 14, 1)
                ob(g, skia.Op(p, lo, skia.PathOp.kDifference_PathOp) if lo else p, [shade(c, -.16), shade(c, -.4)], 2.2, kind='go', rot=90)
            for k in range(8):
                x = a + 3 + k * 24.8
                h = 184 + r.uniform(-5, 6)
                cc = shade(c, r.uniform(-.14, .14))
                p = L([(x, 0), (x, -h + 9), (x + 11, -h), (x + 22, -h + 9), (x + 22, 0)])
                if lo:
                    p = skia.Op(p, lo, skia.PathOp.kDifference_PathOp)
                if la_cong and not lo:
                    e = ease(clamp(mo))
                    g.c.save()
                    g.c.translate(a, 0); g.c.scale(lerp(1, .32, e), 1); g.c.skew(0, -.16 * e); g.c.translate(-a, 0)
                ob(g, p, [shade(cc, .2), shade(cc, -.2)], 2.4, kind='go', a=.5)
                for y in (-40, -138):
                    if not lo or abs(x + 11 - (a + b) / 2) > 62 * thung:
                        g.ellipse(x + 11, y, 2.2, 2.2, '#2e261e', outline=False, shade_k=0)
                if la_cong and not lo:
                    g.c.restore()
            if lo:                                                                 # mép ván vỡ quanh lỗ
                for k in range(16):
                    q = k / 16 * TAU
                    x, y = (a + b) / 2 + 62 * thung * math.cos(q), -98 + 60 * thung * math.sin(q)
                    g.line([(x, y), (x - 9 * math.cos(q) + r.uniform(-3, 3), y - 9 * math.sin(q))], 3, '#cdb48a', .9)
            for x in ((a, b) if i == n - 1 else (a,)):
                ob(g, R(x - 8, -200, 16, 202, 2), [shade(c, .1), shade(c, -.36)], 2.6, kind='go')
        else:
            c = '#7d6a54'
            for x in ((a, b) if i == n - 1 else (a,)):
                ob(g, tube([(x, 4), (x + 1, -120), (x - 1, -240)], 16, 13), [shade(c, .2), shade(c, -.4)], 2.7, kind='go')
            for y in (-34, -78, -122, -166, -210):
                g.curve([(a, y), ((a + b) / 2, y + 6), (b, y)], 3.8, '#2e3336')
                g.curve([(a, y), ((a + b) / 2, y + 6), (b, y)], 1.8, '#b2babd')
                g.line([(a - 8, y), (a + 8, y)], 4, '#4d5559')
            for x in (a + 66, a + 133):
                g.line([(x, -30), (x, -208)], 2, '#8d969a', .8)
        g.c.restore()
    if kieu != 'kem':
        grass(g, x0, -x0, 4, 13, '#7d8a4c', 'cỏ rào', int(n * 16))


@asset('HC-PRP-145', 'Cầu lên tàu hạ xuống bến', era='WW2', basis='cầu ván có gờ chân và lan can dây ở cảng thập niên 1930–1940 (Piraeus, cảng Na Uy); dùng cho phà và tàu hư cấu', w=700, h=320)
def cau_tau(g, ha=1., cao=170., tai=0., tranh=True):
    """Chân cầu trên bến bên trái, đầu cao bên phải tựa mạn tàu; gốc ở đất giữa cầu. ha: 0 kéo lên lơ lửng … 1 đặt xuống bến; cao: độ cao đầu trên so với bến; tai: 0..1 ván võng khi đông người; tranh: hai chân đỡ. Người đi trên mặt cầu theo đường (-300, 0) → (300, -cao)."""
    c = '#a8794a'
    e = ease(clamp(ha))
    a = math.degrees(math.atan2(cao, 600))
    len_ = math.hypot(600, cao)
    b = .6 * math.sin(g.t * 1.1)
    contact(g, -286, 2, 52, 6, .42 * e)
    if tranh:
        contact(g, 216, 0, 60, 7, .36)
        for s in (-1, 1):
            net(g, [(216 + s * 44, 0), (216 + s * 14, -cao * .86 + 6)], 11, '#7d8387', 2.8, smooth=False)
        net(g, [(184, -40), (248, -40)], 6, '#7d8387', 2.4)
    ob(g, R(296, -cao - 26, 34, cao + 30, 2), ['#3d454c', '#23292d'], 3, kind='xuoc')      # mép mạn tàu
    g.line([(298, -cao - 22), (328, -cao - 22)], 5, '#e6dcc4')
    with g.at(300, -cao, rot=-a + 24 * (1 - e) + b * (1 - e) * 2):                     # xoay quanh đầu trên; trục x âm đi xuống bến
        v = 14 * clamp(tai)
        P = lambda u, y=0.: (-u * len_, y + 4 * v * u * (1 - u))
        def lan_can(y, k):
            for i in range(8):
                u = .02 + i * .137
                x, yy = P(u, y)
                rod(g, (x, yy), (x, yy - 78), 5 if k else 4, '#aeb4b6' if k else '#7d8387')
            for h in (76, 42):
                pts = [(P(u, y)[0], P(u, y)[1] - h + (5 if j % 2 else 0)) for j, u in enumerate([.02 + i * .0685 for i in range(15)])]
                day(g, pts, 4 if k else 3.2, '#d3b680' if k else '#a58a57')
        lan_can(-15, 0)
        mat_ = L([P(0, -16), P(.25, -16), P(.5, -16), P(.75, -16), P(1, -16), P(1, 4), P(.75, 4), P(.5, 4), P(.25, 4), P(0, 4)])
        ob(g, mat_, [shade(c, .3), shade(c, -.06)], 2.8, kind='go', rot=90, a=.5)
        for i in range(24):                                                        # nẹp chống trượt
            u = (i + .5) / 24
            g.line([P(u, -15), P(u, 3)], 5, shade(c, -.5))
            g.line([P(u, -15), P(u, 3)], 2.6, shade(c, .36))
        ob(g, L([P(0, 2), P(.25, 2), P(.5, 2), P(.75, 2), P(1, 2), P(1, 14), P(.75, 15), P(.5, 16), P(.25, 15), P(0, 14)]), [shade(c, .04), shade(c, -.4)], 2.8, kind='go', rot=90)
        lan_can(4, 1)
        with g.at(*P(1, 12)):                                                      # con lăn chân cầu
            ob(g, O(0, 0, 11, 11), ['#8d9599', '#3f474b'], 2.4)
        with g.at(*P(0, 2)):
            ob(g, O(0, 0, 9, 9), ['#8d9599', '#3f474b'], 2.4)
        if e < .97:
            for u in (.72,):
                x, y = P(u, -78)
                g.line([(x, y), (x + 150, -250)], 2.4, '#3a3630', .8 * (1 - e))


@asset('HC-PRP-146', 'Đèn đường gang, tuyết đọng, quầng sáng', era='WW1', basis='cột đèn đường gang đúc đầu thế kỷ 20, chụp kính bốn mặt (Berlin 1917, phố đêm Warsaw 1943)', w=260, h=640)
def den_duong(g, sang=1., chap=.3, tuyet=.6, den_mat=False):
    """Gốc ở chân cột trên vỉa hè; tâm đèn ở y=-560. sang: 0 tắt (phố bịt đèn) … 1 sáng; chap: 0..1 chập chờn; tuyet: 0..1 tuyết đọng và bay qua quầng; den_mat: chụp vải bịt chỉ để hở đáy."""
    c = '#3a4246'
    k = clamp(sang * (1 - .35 * chap * (math.sin(g.t * 23) > .82) - .06 * chap * (1 + math.sin(g.t * 9))))
    if k > .02:
        keep, g.tint = g.tint, None
        g.beam([(-22, -520), (22, -520), (190, 6), (-190, 6)], '#ffdf9a', .26 * k * (.7 if den_mat else 1), 22)
        pool(g, 0, 6, 190, 26, '#ffd78c', .5 * k)
        if not den_mat:
            g.glow(0, -560, 190, '#ffdc94', .62 * k)
        g.tint = keep
    contact(g, 0, 2, 42, 7, .45)
    ob(g, S([(-32, 2), (-32, -16), (-22, -24), (-20, -58), (-13, -78), (13, -78), (20, -58), (22, -24), (32, -16), (32, 2)]), [shade(c, .36), c, shade(c, -.4)], 3, (-32, 0), (32, 0))
    cyl(g, L([(-9, -76), (9, -76), (6.4, -492), (-6.4, -492)]), c, 2.8, hi=.4)
    for y in (-92, -300, -470):
        ob(g, R(-13, y - 8, 26, 12, 5), [shade(c, .4), shade(c, -.3)], 2.4)
    for s in (-1, 1):                                                              # tay ngang và hoa văn uốn
        net(g, [(0, -448), (s * 30, -446), (s * 44, -450)], 5, c, 2.2)
        g.ellipse(s * 46, -450, 5, 5, shade(c, .2), width=2)
        net(g, [(s * 5, -486), (s * 20, -496), (s * 18, -512)], 4.4, c, 2)
    ob(g, L([(-15, -512), (15, -512), (18, -520), (-18, -520)]), [shade(c, .3), shade(c, -.3)], 2.6)
    kinh = L([(-18, -520), (18, -520), (32, -592), (-32, -592)])
    if k > .02:
        fill(g, kinh, [mix('#6b7276', '#fff4d0', k), mix('#4a5256', '#ffcf72', k)])
    else:
        fill(g, kinh, [('#8d9aa0', .75), ('#4f5c62', .75)])
    keep, g.tint = g.tint, None if k > .02 else g.tint
    if k > .02:
        g.ellipse(0, -556, 8, 14, '#fffbe8', outline=False, shade_k=0)
        g.glow(0, -556, 46, '#fff0c0', .9 * k)
    g.tint = keep
    if den_mat:
        ob(g, L([(-20, -532), (20, -532), (34, -594), (-34, -594)]), ['#2b2f33', '#17191b'], 2.8, kind='min')
    else:
        for x0, x1 in ((-18, -32), (18, 32), (-5, -9), (6, 10)):
            g.line([(x0, -520), (x1, -592)], 3.6, shade(c, -.2))
    ob(g, L([(-38, -590), (38, -590), (18, -616), (-18, -616)]), [shade(c, .34), shade(c, -.3)], 2.8)
    ob(g, S([(-12, -615), (-9, -628), (0, -640), (9, -628), (12, -615)]), [shade(c, .34), shade(c, -.3)], 2.6)
    if tuyet > .02:
        for x, y, w in ((0, -614, 36), (0, -451, 30), (0, -6, 34)):
            ob(g, S([(x - w, y + 3), (x - w * .5, y - 8 * tuyet - 3), (x + w * .4, y - 9 * tuyet - 3), (x + w, y + 3)]), ['#ffffff', '#cfdae4'], 1.6)
        r = rnd('tuyết đèn')
        for i in range(26):
            f = (g.t * r.uniform(.10, .18) + r.random()) % 1
            x = r.uniform(-150, 150) + 14 * math.sin(g.t * 1.2 + i)
            g.ellipse(x, -590 + 590 * f, 2.6, 2.6, '#ffffff', outline=False, shade_k=0, alpha=.8 * tuyet * math.sin(math.pi * f))


@asset('HC-PRP-147', 'Sạp chợ mái vải, đổi hàng bày', era='MED', basis='sạp chợ gỗ mái vải căng, dùng cho chợ thị trấn Anh thế kỷ 14, chợ Hàm Dương thế kỷ 3 TCN (mái mộc) và chợ thế kỷ 20; hàng bày đổi theo cảnh', w=480, h=420)
def sap_cho(g, hang='gom', day_=1., mai='soc', ha=0., gio=.4):
    """Gốc ở đất giữa sạp; mặt bàn ở y=-128. hang: 'gom' bát hũ, 'rau' bắp cải củ quả, 'banh' chồng bánh, 'giay' cuộn và tập giấy, '' trống; day_: 0..1 lượng hàng; mai: 'soc' vải sọc, 'moc' vải mộc trơn; ha: 0..1 dẹp mái; gio: mái phập phồng."""
    go = '#8f6a42'
    contact(g, 0, 2, 226, 10, .42)
    w = 5 * gio * math.sin(g.t * 1.8)
    for x in (-196, 196):                                                          # cột sau
        ob(g, tube([(x * .9, -20), (x * .9, -180), (x * .9, -330)], 10, 9), [shade(go, .04), shade(go, -.4)], 2.5, kind='go')
    m = 1 - ease(clamp(ha))
    if m > .03:
        c1, c2 = ('#c2553f', '#efe2c4') if mai == 'soc' else ('#cbb78c', '#cbb78c')
        y0, y1 = -396, lerp(-380, -300, m)
        q = quad((-186, y0), (186, y0), (232, y1), (-232, y1))
        ob(g, L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), [shade(c2, .1), shade(c2, -.2)], 3, kind='min')
        n = 12
        for i in range(n):
            a, b = i / n, (i + 1) / n
            cc = c1 if i % 2 == 0 else c2
            p = L([q(a, 0), q(b, 0), q(b, 1), q(a, 1)])
            fill(g, p, [shade(cc, .16), shade(cc, -.18)])
            (xa, ya), (xb, yb) = q(a, 1), q(b, 1)
            d = 26 + w * math.sin(i * 1.3 + g.t)
            ob(g, S([(xa, ya - 2), (xb, yb - 2), (xb - 1, yb + d * .7), ((xa + xb) / 2, yb + d), (xa + 1, ya + d * .7)]), [shade(cc, .06), shade(cc, -.26)], 2.2, kind='min')
        g.c.drawPath(L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), g.stroke_paint('#3a241a', 3))
        if mai != 'soc':
            for i in range(5):
                nep(g, [q(.12 + i * .19, .05), q(.10 + i * .2, .9)], 3, c2)
    ob(g, R(-206, -404, 412, 13, 4), [shade(go, .3), shade(go, -.2)], 2.6, kind='go', rot=90)
    # bàn: ván, vải phủ, chân
    for x in (-206, 206):
        ob(g, tube([(x, 0), (x, -160), (x, -402 if m > .03 else -380)], 13, 11), [shade(go, .24), shade(go, -.34)], 2.7, kind='go')
    ob(g, L([(-218, -122), (218, -122), (196, -148), (-196, -148)]), [shade(go, .34), shade(go, .06)], 2.6, kind='go', rot=90)
    ob(g, R(-222, -124, 444, 16, 2), [shade(go, .26), shade(go, -.24)], 2.8, kind='go', rot=90)
    for i in range(6):
        ob(g, R(-204 + i * 68.4, -108, 66, 76, 1), [shade(go, .06 - .08 * (i % 2)), shade(go, -.34)], 2.4, kind='go', a=.5)
    ob(g, R(-210, -36, 420, 12, 1), [shade(go, .1), shade(go, -.3)], 2.4, kind='go', rot=90)
    r = rnd(f'hàng {hang}')
    if hang == 'gom':
        for i in range(int(round(7 * clamp(day_)))):
            x = (-166, 158, -98, 92, -34, 28, -132)[i]
            cc = ('#a86a42', '#6f8a6a', '#c98a5a', '#7d5a48', '#b8a078', '#9a5a3c', '#6f8a6a')[i]
            if i in (0, 3):
                p = [(x - 17, -128), (x - 29, -156), (x - 24, -186), (x - 11, -198), (x - 13, -208), (x + 13, -208), (x + 11, -198), (x + 24, -186), (x + 29, -156), (x + 17, -128)]
                cyl(g, p, cc, 2.6)
                ob(g, O(x, -208, 13, 4), [shade(cc, -.5), shade(cc, -.2)], 2)
            elif i in (1, 4):
                cyl(g, [(x - 20, -128), (x - 24, -150), (x - 19, -172), (x + 19, -172), (x + 24, -150), (x + 20, -128)], cc, 2.5)
                net(g, [(x + 21, -164), (x + 38, -158), (x + 36, -142), (x + 22, -138)], 6, cc, 2.2)
                ob(g, O(x, -172, 19, 5), [shade(cc, -.5), shade(cc, -.2)], 2)
            else:
                for j in range(3 if i != 6 else 2):
                    bat_tron(g, x, -128 - j * 11, 25, 19, cc, None, w=2.2)
    elif hang == 'rau':
        for i in range(int(round(15 * clamp(day_)))):
            x, y = -170 + (i % 8) * 47 + (24 if i > 7 else 0), -138 - (i // 8) * 25
            if i % 3 == 0:
                ob(g, O(x, y - 8, 23, 20), ['#b8cf7c', '#6f8f45'], 2.4)
                for a in (-1, 0, 1):
                    g.curve([(x + a * 4, y + 8), (x + a * 12, y - 8), (x + a * 7, y - 24)], 2.2, '#e6efc0', .8)
            elif i % 3 == 1:
                ob(g, S([(x - 14, y - 12), (x, y - 20), (x + 15, y - 12), (x + 10, y + 4), (x, y + 12), (x - 9, y + 4)]), ['#f0dcd6', '#b05a78'], 2.2)
                for a in (-7, 0, 7):
                    g.curve([(x, y - 18), (x + a, y - 32), (x + a * 1.7, y - 40)], 4, '#6f8f45')
            else:
                for a in (-9, 3, 13):
                    ob(g, O(x + a, y - 4 - abs(a) * .3, 10, 9.4), ['#d8b06a', '#96683a'], 2)
    elif hang == 'banh':
        for i in range(int(round(6 * clamp(day_)))):
            x = -166 + i * 66
            for j in range(3 + (i * 2) % 4):
                cc = shade('#d9a552', r.uniform(-.1, .1))
                ob(g, R(x - 25 + r.uniform(-2, 2), -141 - j * 11, 50, 12, 6), [shade(cc, .26), shade(cc, -.26)], 2.1)
                g.line([(x - 14, -138 - j * 11), (x + 12, -138 - j * 11)], 1.6, shade(cc, .5), .7)
            if g.detail > .3 and i % 2 == 0:
                steam(g, x, -180, 40, 20, a=.2, n=3, key=f'bánh{i}')
    elif hang == 'giay':
        for i in range(int(round(6 * clamp(day_)))):
            x = -166 + i * 66
            if i % 2:
                for a in (-13, 0, 13):
                    lan_ngang(g, x - 24, x + 22, -136 - (12 if a == 0 else 0) - 2, 9, '#e8dab8', 2, key=f'cuộn{i}{a}', vong=2, kind='dat')
            else:
                for j in range(6):
                    ob(g, L([(x - 27, -128 - j * 6), (x + 25, -128 - j * 6), (x + 20, -135 - j * 6), (x - 22, -135 - j * 6)]), ['#f4ead0', '#cdbb90'], 1.6)


@asset('HC-PRP-148', 'Nôi tre còn đưa', era='WW3', basis='nôi tre đan treo dây dưới khung gỗ kiểu nông thôn Việt Nam thế kỷ 20; làng không có trên bản đồ (hư cấu)', w=320, h=330)
def noi(g, dua=.8, be=0., khan=1.):
    """Gốc ở đất giữa khung. dua: 0 đứng yên … 1 còn đưa mạnh (tắt dần: giảm dua theo cảnh); be: 0..1 có em bé quấn khăn ngủ; khan: 0..1 tấm vải che vắt trên dây."""
    go, tr = '#8a6440', '#c9a25c'
    contact(g, 0, 2, 130, 8, .4)
    a = 15 * dua * math.sin(g.t * 2.3)
    for dx, k in ((12, -.3), (0, 0.)):                                             # hai khung chữ A
        for s in (-1, 1):
            net(g, [(s * 136 + dx, -dx * .4), (s * 100 + dx, -296)], 11, shade(go, k), 2.8, smooth=False)
        if k == 0:
            net(g, [(-134, -26), (134, -26)], 8, shade(go, -.1), 2.6, smooth=False)
    ob(g, tube([(-122, -298), (0, -300), (128, -298)], 14, 14), [shade(go, .3), shade(go, -.3)], 2.8, kind='go', rot=90)
    with g.at(0, -298, rot=a):
        for x in (-84, 84):
            for q in (-1, 1):
                day(g, [(x * .62 + q * 3, 0), (x * .92 + q * 9, 96), (x + q * 13, 168)], 3.6, '#c2a46a')
        p = S([(-122, 150), (-116, 200), (-86, 236), (0, 246), (86, 236), (116, 200), (122, 150), (0, 166)])
        ob(g, S([(-122, 150), (-60, 140), (0, 137), (60, 140), (122, 150), (60, 164), (0, 168), (-60, 164)]), [shade(tr, -.5), shade(tr, -.3)], 2.4)
        ob(g, S([(-104, 152), (-70, 138), (0, 134), (72, 138), (104, 152), (0, 170)]), ['#efe6cf', '#c9bb98'], 2, kind='min')      # đệm vải
        if be > .02:
            with g.at(-34, 136, alpha=clamp(be)):
                ob(g, S([(-10, 14), (16, -10), (70, -14), (106, 0), (100, 18), (30, 24)]), ['#e8b0a0', '#b8705f'], 2.4, kind='min')
                ob(g, O(-6, 0, 22, 19), ['#f2cda8', '#d3a07a'], 2.4)
                g.curve([(-22, -8), (-6, -21), (13, -10)], 6, '#2b211c')
                for x in (-13, 1):
                    g.curve([(x - 4, 1), (x, 4), (x + 4, 1)], 1.9, '#3a2a22')
                g.curve([(-9, 9), (-6, 11), (-2, 9)], 1.7, '#a5553f')
        ob(g, p, [shade(tr, .24), tr, shade(tr, -.42)], 3, (0, 146), (0, 246))
        with g.clip(p):                                                            # đan nan
            for i in range(17):
                x = -120 + i * 15
                g.curve([(x, 144), (x * .93, 200), (x * .74, 246)], 5.4, shade(tr, -.44), .55)
                g.curve([(x - 1, 144), (x * .93 - 1, 200), (x * .74 - 1, 246)], 2.6, shade(tr, .4), .6)
            for j in range(5):
                y = 168 + j * 16
                dash(g, [(-122, y - 6), (0, y + 8), (122, y - 6)], 6.4, 10, 8, shade(tr, .3 if j % 2 else -.1), .9, smooth=True)
        g.curve([(-123, 150), (-60, 163), (0, 167), (60, 163), (123, 150)], 11, shade(tr, -.6))
        g.curve([(-123, 150), (-60, 163), (0, 167), (60, 163), (123, 150)], 7, shade(tr, .22))
        for i in range(13):
            x = -114 + i * 19
            y = 166 - 15 * (x / 122) ** 2
            g.line([(x - 3, y - 6), (x + 3, y + 6)], 2.6, '#6d5226')
    if khan > .02:
        k = '#7fa0a8'
        w = 4 * math.sin(g.t * 1.4)
        h = 118 * clamp(khan)
        ob(g, S([(44, -308), (110, -306), (114 + w * .3, -300 + h * .6), (108 + w, -304 + h), (76 + w, -298 + h), (46 + w, -306 + h), (42 + w * .3, -300 + h * .5)]), [shade(k, .24), shade(k, -.26)], 2.6, kind='min')
        for x in (62, 86):
            nep(g, [(x, -300), (x + 2, -300 + h * .5), (x + w, -306 + h)], 3, k)


@asset('HC-PRP-149', 'Tủ ngăn thư chồng tới trần', era='WW1', basis='tủ phân thư gỗ nhiều ô ở phòng kiểm duyệt bưu chính quân sự Pháp (Marseille 1916–1919); nhãn là vạch', w=470, h=640)
def tu_thu(g, day_=1., rut=-1, rut_k=0., thang_go=True, nhan=True):
    """Gốc ở sàn giữa tủ. day_: 0 rỗng (năm 1919) … 1 đầy; rut: ô đang được rút thư (0..62, -1 không), rut_k: 0..1 bó thư thò ra; thang_go: thang đẩy tựa bên phải."""
    c = '#8a6036'
    contact(g, 0, 2, 214, 10, .44)
    ob(g, R(-206, -622, 412, 622, 3), [shade(c, .1), shade(c, -.3)], 3.4, kind='go', a=.5)
    ob(g, R(-218, -638, 436, 22, 3), [shade(c, .34), shade(c, -.1)], 3, kind='go', rot=90)
    ob(g, R(-214, -110, 428, 15, 2), [shade(c, .36), shade(c, -.16)], 2.8, kind='go', rot=90)
    for i in range(3):                                                             # ngăn kéo dưới
        x = -200 + i * 134.6
        ob(g, R(x, -90, 130, 38, 2), [shade(c, .22), shade(c, -.18)], 2.6, kind='go', rot=90)
        ob(g, R(x, -48, 130, 38, 2), [shade(c, .18), shade(c, -.22)], 2.6, kind='go', rot=90)
        for y in (-71, -29):
            net(g, [(x + 52, y - 2), (x + 65, y + 5), (x + 78, y - 2)], 4.4, '#c9a04a', 2)
    r = rnd('tủ thư')
    cols, rows = 7, 9
    w, h = 400 / cols, 500 / rows
    for j in range(rows):
        for i in range(cols):
            x, y = -200 + i * w, -614 + j * h
            ob(g, R(x + 2.5, y + 2.5, w - 5, h - 5, 1), ['#2e2014', '#4a3420'], 1.8)
            k = j * cols + i
            q = r.random()
            n = int(round(day_ * r.uniform(2.4, 8.6)))
            if q > .93:
                n = 0
            for m in range(n):                                                     # thư dựng nghiêng trong ô
                xx = x + 6 + m * (w - 14) / 8.6
                cc = r.choice(('#efe2c0', '#e4d2a4', '#f4ecd6', '#d9c49a', '#c9d3d6', '#dcb79a'))
                hh = (h - 9) * r.uniform(.62, .92)
                lech = r.uniform(-2, 5)
                ob(g, L([(xx, y + h - 4), (xx + 5.4, y + h - 4), (xx + 5.4 + lech, y + h - 4 - hh), (xx + lech, y + h - 4 - hh)]), [shade(cc, .08), shade(cc, -.2)], 1.2)
            if nhan:
                g.rect(x + w / 2 - 12, y + h - 5.5, 24, 7, '#e8d9b0', width=1, shade_k=0)
                g.line([(x + w / 2 - 8, y + h - 2), (x + w / 2 + 8, y + h - 2)], 1.6, '#4a3a28', .8)
            if k == rut and rut_k > .02:
                with g.at(x + w / 2, y + h - 6, scale=1 + .35 * rut_k):
                    for z in range(3):
                        with g.at(-6 + z * 6, 10 * rut_k, rot=-10 + z * 9):
                            phong_bi(g, 44, 30, '#efe2c0', 'truoc', 3, f'rút{z}', line=1.8)
    if thang_go:
        for s, k in ((0, -.2), (1, 0.)):
            net(g, [(96 + s * 60, -4), (62 + s * 60, -560)], 10, shade('#b5894f', k), 2.8, smooth=False)
        for i in range(10):
            u = (i + .6) / 10.4
            x, y = lerp(96, 62, u), lerp(-4, -560, u)
            net(g, [(x, y), (x + 60, y)], 9, '#c79a5c', 2.6, smooth=False)


@asset('HC-PRP-150', 'Giá sách hốc vòm, sách xếp nằm', era='MED', basis='giá sách chia ngăn trong tranh thư viện của al-Wasiti 1237, sách bìa da xếp nằm chồng nhau; hốc vòm nhọn là cách điệu; Baghdad và Maragha 1258–1262; chữ là vạch', w=520, h=560)
def gia_sach(g, voi=0., bui=0., den_=1., roi=0., cot=3):
    """Gốc ở sàn giữa giá. voi: 0 đầy … 1 đã chuyển đi hết; bui: 0..1 bụi phủ; den_: đĩa đèn dầu ở hốc giữa; roi: 0..1 vài cuốn đổ nghiêng, rơi xuống chân giá; cot: số cột hốc (2..4)."""
    n = int(clamp(cot, 2, 4))
    W = n * 160.
    c = '#b88a5a'
    contact(g, 0, 2, W / 2 + 22, 11, .44)
    ob(g, R(-W / 2 - 18, -548, W + 36, 548, 3), [shade(c, .24), c, shade(c, -.3)], 3.4, kind='dat', a=.4)
    ob(g, R(-W / 2 - 28, -560, W + 56, 22, 3), [shade(c, .4), shade(c, 0)], 3, kind='dat', a=.3)
    ob(g, R(-W / 2 - 26, -26, W + 52, 28, 2), [shade(c, .16), shade(c, -.36)], 3, kind='dat', a=.4)
    for i in range(int(W / 26) + 1):                                                # dải gạch men trên đầu giá
        x = -W / 2 - 14 + i * 26.4
        ob(g, L([(x + 13, -536), (x + 24, -525), (x + 13, -514), (x + 2, -525)]), ['#4f9aa0' if i % 2 else '#33607a', '#2c5260'], 1.6)
    r = rnd('sách nằm')
    mau_ = ('#7c3a2a', '#3f5a6a', '#8a6a34', '#4f6a48', '#6a3f5a', '#a8783c', '#5a4632', '#9a4a38')
    for i in range(n):
        for j in range(3):
            x, y = -W / 2 + i * 160 + 80, -34 - j * 160
            h = 142
            vom = L([(x - 64, y), (x - 64, y - h * .62), (x - 56, y - h * .80), (x - 34, y - h * .93), (x, y - h - 6), (x + 34, y - h * .93), (x + 56, y - h * .80), (x + 64, y - h * .62), (x + 64, y)])
            fill(g, vom, ['#33231a', '#5a3f2a'])
            with g.clip(vom):
                giua = i == n // 2 and j == 1
                for z, bx in enumerate((-32, 30)):
                    yy = y - 1
                    if giua and z == 1:
                        continue
                    for m in range(int(round((1 - clamp(voi)) * r.uniform(5.2, 8.4)))):
                        hh, ww = r.uniform(9, 15), r.uniform(44, 56)
                        cc = r.choice(mau_)
                        xx = x + bx - ww / 2 + r.uniform(-4, 4)
                        ob(g, R(xx, yy - hh, ww, hh, 2), [shade(cc, .28), shade(cc, -.26)], 1.8, kind='min', a=.2)
                        g.rect(xx + 5, yy - hh + 2.6, ww - 10, hh - 5.2, '#ecdcb6', outline=False, shade_k=0)      # đầu sách, vạch tên
                        g.line([(xx + 12, yy - hh / 2), (xx + ww - 14, yy - hh / 2)], 2, '#4a3422', .8)
                        yy -= hh
                        if y - yy > h * .7:
                            break
                if giua and den_ >= 0:
                    ob(g, S([(x + 14, y - 1), (x + 10, y - 13), (x + 30, y - 18), (x + 54, y - 13), (x + 50, y - 1)]), ['#c98a4a', '#7d4a22'], 2)
                    if den_ > .05:
                        keep, g.tint = g.tint, None
                        g.glow(x + 34, y - 36, 90, '#ffb860', .7 * den_)
                        g.tint = keep
                        flame(g, x + 34, y - 17, 25 * den_)
                if bui > .02:
                    fill(g, R(x - 66, y - 12, 132, 14), [('#d8cbb0', .0), ('#d8cbb0', .6 * bui)])
            g.c.drawPath(vom, g.stroke_paint(shade(c, -.62), 5))
            g.c.drawPath(vom, g.stroke_paint(shade(c, .42), 1.8, .8))
    if roi > .02:
        for x, a, cc in ((-W / 2 + 40, -24, '#7c3a2a'), (-W / 2 + 92, 8, '#3f5a6a'), (W / 2 - 60, 17, '#8a6a34')):
            with g.at(x, 12, rot=a * roi, alpha=clamp(roi * 2)):
                ob(g, R(-34, -15, 68, 15, 2), [shade(cc, .26), shade(cc, -.26)], 2.2)
                g.rect(-28, -12, 56, 9, '#ecdcb6', outline=False, shade_k=0)


@asset('HC-PRP-151', 'Võng mắc giữa hai cây cao su', era='WW2', basis='võng vải buộc dây của phu cạo mủ Amazon 1942–1946; thân cao su có vết cạo chéo và cốc hứng mủ', w=860, h=660)
def vong(g, dua=.5, nam=0., bao=0., mu=.6, cay=True):
    """Gốc ở đất giữa hai cây; đáy võng ở y≈-92. dua: 0..1 võng đung đưa; nam: 0..1 có người nằm đắp chăn (khối chăn, không mặt); bao: 0..1 tờ báo úp lên mặt; mu: 0..1 mủ chảy theo vết cạo; cay=False: chỉ võng, hai đầu dây ở (±250, -236)."""
    if cay:
        for s in (-1, 1):
            x = s * 282
            c = '#8f8672'
            contact(g, x, 2, 50, 8, .44)
            for dx, y1, w0 in ((-74, -560, 13), (66, -574, 14), (4, -590, 15)):              # chạc cành
                ob(g, tube([(x, -440), (x + dx * .4, -496), (x + dx, y1)], w0 * 2, 9), [shade(c, .1), shade(c, -.44)], 2.8, kind='go')
            p = S([(x - 42, 6), (x - 25, -20), (x - 22, -200), (x - 22, -400), (x - 20, -470), (x, -486), (x + 20, -470), (x + 21, -400), (x + 22, -200), (x + 26, -20), (x + 44, 6), (x + 10, -4), (x - 12, -3)])
            ob(g, p, [shade(c, .26), c, shade(c, -.44)], 3.2, (x - 26, 0), (x + 26, 0), kind='go', a=.5)
            with g.clip(p):
                r = rnd(f'vỏ cao su{s}')
                for _ in range(16):
                    y = r.uniform(-470, -20)
                    g.curve([(x + r.uniform(-24, 6), y), (x + r.uniform(-10, 14), y + 4), (x + r.uniform(4, 26), y - 2)], 2.2, shade(c, -.5), .5)
                for i in range(5):                                                 # vết cạo chéo
                    y = -196 - i * 15
                    g.line([(x - 21, y), (x + 21, y + 24)], 6.4, '#c98a5a')
                    g.line([(x - 21, y + 3), (x + 21, y + 27)], 2.2, '#6b4028')
                if mu > .02:
                    g.line([(x - 20, -194), (x + 13, -175)], 3.4, '#fbf7ec', .95)
                    g.line([(x + 13, -175), (x + 13, lerp(-175, -146, clamp(mu * 2)))], 3.2, '#fbf7ec', .95)
            net(g, [(x + 4, -146), (x + 13, -138), (x + 24, -146)], 3, '#8d969a', 1.8)
            ob(g, S([(x, -146), (x + 26, -146), (x + 22, -122), (x + 13, -118), (x + 4, -122)]), ['#c9d0d2', '#6e7579'], 2.2)      # cốc hứng
            if mu > .02:
                g.ellipse(x + 13, -145, 12 * mu, 3, '#fbf7ec', outline=False, shade_k=0)
                f = (g.t * .7 + (s > 0) * .4) % 1
                if f < .5:
                    g.ellipse(x + 13, -168 + 22 * (f * 2) ** 2, 2.2, 3, '#fbf7ec', outline=False, shade_k=0)
            day(g, [(x - 24, -250), (x, -243), (x + 24, -251)], 6, '#c2a46a')
            day(g, [(x - 23, -240), (x, -233), (x + 23, -241)], 6, '#c2a46a')
            for dx, y1, rx in ((-70, -566, 74), (64, -578, 78), (0, -606, 88)):
                foliage(g, x + dx, y1, rx, 40, '#5f8a4a', f'tán cao su {s}{dx}', 34, 15)
        contact(g, 0, 4, 170, 9, .26)
    a = 6 * dua * math.sin(g.t * 1.7)
    c = '#b5533c'
    e = clamp(nam)
    y = -106 + 10 * e
    X = 262. if cay else 250.
    for s in (-1, 1):                                                              # chùm dây hai đầu
        for i in range(7):
            q = (i - 3) / 3
            g.curve([(s * X, -244 + abs(q)), (s * 216, -214 + q * 9 + a * .2), (s * 176, -190 + q * 22 + a * .4)], 2.8, '#6d5226')
            g.curve([(s * X, -244 + abs(q)), (s * 216, -214 + q * 9 + a * .2), (s * 176, -190 + q * 22 + a * .4)], 1.5, '#e2c988')
    g.c.save()
    g.c.skew(-math.tan(math.radians(a)) * .4, 0)
    ob(g, S([(-180, -212), (-96, -160), (0, -146), (96, -160), (180, -212), (120, -128), (0, y - 6), (-120, -128)]), [shade(c, -.42), shade(c, -.2)], 2.6, kind='min')      # mép xa
    if e > .02:
        m = '#7d8a5c'
        ob(g, S([(-128, -166), (-116, -190 - 6 * e), (-86, -192 - 8 * e), (-68, -174), (-74, -146), (-110, -142)]), ['#c98f68', '#9a6646'], 2.4)
        g.poly([(-130, -168), (-120, -194), (-96, -202), (-74, -192), (-92, -182), (-114, -172)], '#1f1815', outline=False, smooth=True, shade_k=0)
        p = S([(-78, -150), (-70, -178 - 8 * e), (-10, -174 - 10 * e), (60, -178 - 10 * e), (112, -196 - 8 * e), (136, -190), (130, -160), (40, -120), (-40, -122)])
        ob(g, p, [shade(m, .24), shade(m, -.34)], 2.8, kind='min', a=.4)
        for x in (-40, 20, 80):
            nep(g, [(x, -180), (x + 6, -150), (x, -124)], 3.6, m)
        if bao > .02:
            with g.at(-96, -196, rot=-14 + 2 * math.sin(g.t * 1.4), alpha=clamp(bao * 2)):
                ob(g, L([(-46, 10), (0, -8), (44, 8), (40, 30), (0, 14), (-42, 32)]), ['#efe0b4', '#c9ae74'], 2.2)
                for q in range(3):
                    g.line([(-38, 16 + q * 5), (-6, 3 + q * 5)], 1.8, '#4a3f2c', .8)
                    g.line([(6, 3 + q * 5), (36, 15 + q * 5)], 1.8, '#4a3f2c', .8)
    p = S([(-184, -214), (-140, -170), (-80, -140 + 6 * e), (0, -128 + 8 * e), (80, -140 + 6 * e), (140, -170), (184, -214), (150, -138), (84, y + 4), (0, y + 16), (-84, y + 4), (-150, -138)])
    ob(g, p, [shade(c, .28), c, shade(c, -.36)], 3, (0, -190), (0, -84), kind='min', a=.45)
    with g.clip(p):
        for i in range(5):
            k = i / 5
            g.curve([(-184, -206 + 14 * k), (-90, lerp(-134, y + 8, k)), (0, lerp(-120, y + 18, k)), (90, lerp(-134, y + 8, k)), (184, -206 + 14 * k)], 4.4, ('#e9c46a', '#efe2c4', '#e9c46a', '#5f7f78', '#e9c46a')[i], .8)
        for x in (-110, -40, 40, 110):
            nep(g, [(x * 1.2, -180), (x, -130), (x * .8, -90)], 4, c)
    for i in range(17):                                                            # tua viền
        u = i / 16
        x = lerp(-140, 140, u)
        yy = lerp(-128, y + 14, 1 - (2 * u - 1) ** 2)
        g.line([(x, yy), (x + 2 * math.sin(g.t * 1.7 + i), yy + 13)], 2.4, '#efe2c4', .95)
    g.c.restore()


@asset('HC-PRP-152', 'Khung cửi đang dệt, thoi chạy', era='MED', basis='khung cửi gỗ bàn đạp hai go, thế kỷ 12–14 (Novgorod, Giang Nam) và dáng khung chéo thời Tần Hán giản lược; hoa văn là hình thoi trơn', w=440, h=420)
def khung_cui(g, det=1., vai_=.55, mau='do', go_=0., dut_=0.):
    """Gốc ở sàn giữa khung, nhìn từ phía người dệt. det: 0 ngừng … 1 thoi chạy, go nâng hạ, batten dập; vai_: 0..1 phần vải đã dệt trên mặt khung; mau: 'do', 'cham', 'moc'; go_: đặt cố định pha go khi det=0; dut_: 0..1 vài sợi dọc đứt."""
    w = '#9a7044'
    c = {'do': '#b8433a', 'cham': '#3f5a86', 'moc': '#cdbb94'}[mau]
    contact(g, 0, 2, 206, 10, .43)
    pha_ = g.t * .9 % 1 if det > .02 else go_
    s1 = math.sin(TAU * pha_)
    for x in (-150, 150):                                                          # khung sau
        ob(g, tube([(x, -12), (x, -200), (x, -392)], 15, 14), [shade(w, .06), shade(w, -.42)], 2.6, kind='go')
    ob(g, tube([(-176, -388), (0, -388), (176, -388)], 17, 17), [shade(w, .22), shade(w, -.3)], 2.8, kind='go', rot=90)
    ob(g, tube([(-146, -336), (0, -336), (146, -336)], 30, 30), ['#efe4c8', '#c9b78c', '#8f7f5c'], 2.6, (0, -352), (0, -320))      # trục sợi dọc
    for x in (-150, 150):
        ob(g, O(x * .985, -336, 13, 22), [shade(w, .2), shade(w, -.3)], 2.4)
    y1, y0 = -150., -330.
    xt, xd = 118., 142.
    n = 34
    X = lambda u, y: lerp(-1, 1, u) * lerp(xt, xd, (y - y0) / (y1 - y0))
    r = rnd('sợi dọc')
    for i in range(n + 1):                                                         # sợi dọc
        u = i / n
        dut = dut_ > .02 and r.random() < .3 * dut_
        if dut:
            g.curve([(X(u, y0), y0), (X(u, -250) + 5, -262), (X(u, -230) + 12, -232 + 6 * math.sin(g.t + i))], 1.8, '#efe4c8', .9)
            continue
        lech = (7 if i % 2 else -7) * s1
        g.line([(X(u, y0), y0), (X(u, -262), -262 + lech), (X(u, y1), y1)], 2.4, '#8f7f5c')
        g.line([(X(u, y0) - .6, y0), (X(u, -262) - .6, -262 + lech), (X(u, y1) - .6, y1)], 1.3, '#fbf4e0')
    yv = lerp(y1, -226, clamp(vai_))                                               # vải đã dệt
    q = quad((X(0, yv), yv), (X(1, yv), yv), (X(1, y1), y1 + 8), (X(0, y1), y1 + 8))
    p = L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)])
    ob(g, p, [shade(c, .12), shade(c, -.1)], 2.2, kind='xuoc', a=.45)
    with g.clip(p):
        for k in range(9):
            for j in range(3):
                x, y = q((k + .5) / 9, 1)
                y -= 14 + j * 28
                g.poly([(x - 12, y), (x, y - 11), (x + 12, y), (x, y + 11)], '#f2dfb0', outline=False, shade_k=0, alpha=.88)
                g.poly([(x - 5, y), (x, y - 4.6), (x + 5, y), (x, y + 4.6)], c, outline=False, shade_k=0)
    for k, yy in ((1, -286), (-1, -264)):                                          # hai go
        y = yy + 9 * s1 * k
        for x in (-104, 104):
            g.line([(x, y), (x * .96, -380)], 2.6, '#5f4a2a')
        ob(g, R(-134, y - 7, 268, 9, 3), [shade(w, .4), shade(w, -.1)], 2.2, kind='go', rot=90)
        ob(g, R(-134, y + 25, 268, 8, 3), [shade(w, .4), shade(w, -.1)], 2.2, kind='go', rot=90)
        for i in range(24):
            x = -128 + i * 11.1
            g.line([(x, y + 1), (x, y + 25)], 1.5, '#e9dcb8', .8)
    dap = det * max(0., math.sin(TAU * pha_ * 2 + 1.2)) ** 4
    yb = lerp(yv - 26, yv - 5, dap)                                                 # go dập
    ob(g, R(-152, yb - 25, 304, 10, 3), [shade(w, .5), shade(w, 0)], 2.3, kind='go', rot=90)
    ob(g, R(-152, yb - 2, 304, 9, 3), [shade(w, .4), shade(w, -.1)], 2.3, kind='go', rot=90)
    for i in range(46):
        g.line([(-144 + i * 6.4, yb - 15), (-144 + i * 6.4, yb - 2)], 1.4, '#6d5226', .85)
    f = .5 - .5 * math.cos(TAU * pha_) if det > .02 else .82                       # thoi
    xs = lerp(-168, 168, f)
    g.curve([(xs, yb + 9), ((xs + (-140 if s1 > 0 else 140)) / 2, yb + 14), (-140 if s1 > 0 else 140, yb + 10)], 2, c)
    ob(g, S([(xs - 32, yb + 8), (xs - 14, yb + 1), (xs + 14, yb + 1), (xs + 32, yb + 8), (xs + 14, yb + 16), (xs - 14, yb + 16)]), ['#e0b878', '#8a5f34'], 2.3, kind='go')
    ob(g, R(xs - 12, yb + 5, 24, 7, 3), [shade(c, .2), shade(c, -.2)], 1.5)
    for x in (-184, 184):                                                          # khung trước
        ob(g, tube([(x, 0), (x * .995, -100), (x * .98, -196)], 18, 16), [shade(w, .28), shade(w, -.34)], 2.9, kind='go')
        net(g, [(x * .98, -186), (x * .82, -338)], 9, shade(w, .05), 2.6, smooth=False)
    ob(g, tube([(-190, -142), (0, -142), (190, -142)], 26, 26), [shade(c, .3), c, shade(c, -.42)], 2.9, (0, -156), (0, -128), kind='xuoc', a=.4)      # trục cuốn vải
    for x in (-172, 172):
        ob(g, R(x - 11, -157, 22, 30, 4), [shade(w, .3), shade(w, -.3)], 2.6, kind='go')
    for s in (-1, 1):                                                              # bàn đạp
        y = -14 - 9 * s * s1
        ob(g, L([(s * 34 - 19, y), (s * 34 + 19, y), (s * 30 + 14, y - 30), (s * 30 - 14, y - 30)]), [shade(w, .3), shade(w, -.2)], 2.3, kind='go')
        g.line([(s * 30, y - 28), (s * 30, -126)], 2.4, '#5f4a2a')
    ob(g, R(-186, -52, 372, 14, 3), [shade(w, .16), shade(w, -.34)], 2.7, kind='go', rot=90)


@asset('HC-PRP-153', 'Bàn xoay gốm và cái bát có quai', era='MED', basis='bàn xoay đạp chân của thợ gốm thị trấn Anh cuối thế kỷ 14: loại bàn xoay thời này không biết chắc, dựng theo giả thuyết bánh đà đạp chân; gốm men lục; bát có quai theo kịch bản', w=330, h=270)
def ban_xoay(g, nan_=1., quay=1., quai=1., chi='ca', men=0.):
    """Gốc ở đất giữa bàn xoay; mặt xoay ở y=-150. nan_: 0 cục đất … 1 thành bát; quay: 0..1 tốc độ; quai: 0..1 quai gắn dần; men: 0 đất ướt … 1 đã nung men xanh lục. chi='bat': riêng cái bát, gốc giữa đáy."""
    w = '#8f6a42'
    dat = mix('#a87a58', '#6f9a6a', clamp(men))

    def bat(x, y, k, z=1.):
        e = ease(clamp(k))
        with g.at(x, y, scale=z):
            if quai > .02:                                                         # quai hai bên
                for s in (-1, 1):
                    o = lerp(1, 0, clamp(quai))
                    net(g, [(s * 38, -46 - 10 * o), (s * (62 - 14 * o), -50 - 8 * o), (s * (64 - 16 * o), -28), (s * 34, -20)], 10 * clamp(quai * 1.4), dat, 2.6)
            p = S([(-lerp(34, 22, e), 0), (-lerp(38, 36, e), -lerp(14, 22, e)), (-lerp(26, 48, e), -lerp(32, 58, e)), (lerp(26, 48, e), -lerp(32, 58, e)), (lerp(38, 36, e), -lerp(14, 22, e)), (lerp(34, 22, e), 0)])
            ob(g, p, [shade(dat, .3), dat, shade(dat, -.44)], 2.8, (-40, 0), (44, 0), kind='min', a=.2)
            with g.clip(p):
                for i in range(6):
                    yy = -6 - i * 9
                    g.curve([(-50, yy), (0, yy + 5), (50, yy)], 2, shade(dat, -.4 if i % 2 else .35), .55)
            if e > .3:
                ob(g, O(0, -lerp(32, 57, e), lerp(20, 47, e), lerp(4, 11, e)), [shade(dat, -.5), shade(dat, -.12)], 2.6)
            if men > .3:
                g.curve([(-32, -44), (-30, -26), (-24, -12)], 4, '#ffffff', .5 * men)

    if chi == 'bat':
        contact(g, 0, 0, 36, 5, .4)
        bat(0, 0, 1.)
        return
    contact(g, 0, 2, 136, 9, .43)
    a = g.t * 7 * quay
    for x in (-118, 118):                                                          # khung bàn
        ob(g, tube([(x, 0), (x * .94, -80), (x * .88, -128)], 15, 14), [shade(w, .2), shade(w, -.34)], 2.7, kind='go')
    ob(g, R(-122, -74, 244, 13, 2), [shade(w, .1), shade(w, -.34)], 2.6, kind='go', rot=90)
    dia = lambda y, rx, ry, day_: skia.Op(skia.Op(O(0, y, rx, ry), R(-rx, y, 2 * rx, day_, 0), skia.PathOp.kUnion_PathOp), O(0, y + day_, rx, ry), skia.PathOp.kUnion_PathOp)
    ob(g, dia(-28, 92, 15, 12), [shade(w, 0), shade(w, -.4)], 2.8)                    # bánh đà đạp chân
    ob(g, O(0, -28, 92, 15), [shade(w, .34), shade(w, -.1)], 2.4, kind='go')
    for i in range(5):
        q = a + i / 5 * TAU
        g.line([(16 * math.cos(q), -27 + 3 * math.sin(q)), (84 * math.cos(q), -27 + 15 * math.sin(q))], 3, shade(w, -.5), .8)
    cyl(g, L([(-9, -140), (9, -140), (9, -28), (-9, -28)]), '#6e6458', 2.5)
    ob(g, R(-134, -134, 268, 17, 3), [shade(w, .32), shade(w, -.2)], 2.9, kind='go', rot=90, a=.5)
    ob(g, dia(-152, 62, 12, 9), ['#8f6a42', '#5c4128'], 2.6)
    ob(g, O(0, -152, 62, 12), ['#c9a274', '#8f6a42'], 2.2)
    for i in range(3):
        q = a + i / 3 * TAU
        g.curve([(54 * math.cos(q + z), -150 + 10.5 * math.sin(q + z)) for z in (0, .5, 1.)], 2.6, '#e6cfa4', .75)
    lac = 1.4 * math.sin(a) * (1 - .6 * nan_)
    bat(lac, -148, nan_)
    ob(g, S([(92, -134), (88, -152), (104, -166), (124, -160), (130, -144), (126, -134)]), ['#b88a66', '#75503a'], 2.4, kind='dat')      # đất chờ
    ob(g, L([(-124, -134), (-88, -134), (-92, -166), (-120, -166)]), ['#a07a4a', '#5f4428'], 2.4, kind='go')      # chậu nước
    g.ellipse(-106, -165, 14, 3.6, '#7fa0a8', width=1.6, shade_k=0)
    if quay > .05 and nan_ > .1:
        r = rnd('nước gốm')
        for i in range(5):
            f = (g.t * 1.3 + r.random()) % 1
            q = r.uniform(0, TAU)
            g.ellipse((44 + 46 * f) * math.cos(q), -160 + 40 * f * f, 2.4, 2, '#8f6248', outline=False, shade_k=0, alpha=.8 * (1 - f) * quay)


@asset('HC-PRP-154', 'Máy chữ trên bàn nhỏ, trang giấy cuốn', era='WW2', basis='máy chữ đứng văn phòng 1910–1940, phím tròn, cần xoay dòng, chuông cuối dòng; phóng 2 lần; chữ trên giấy là vạch', w=330, h=330)
def may_chu(g, go=0., dong=4, trang=1., ban=True, chuong=0., held=False):
    """Gốc ở sàn giữa bàn (ban=False: gốc ở đáy máy). go: 0 im … 1 đang gõ (phím nhún, cần chữ bật, trục dời dần theo g.t rồi trả về); dong: số dòng đã gõ (0: trang trắng); trang: 0..1 giấy đã cuốn lên; chuong: 0..1 vạch tiếng chuông cuối dòng."""
    y0 = 0.
    if ban:
        w = '#8a6440'
        contact(g, 0, 2, 138, 8, .42)
        for x in (-122, 122):
            ob(g, tube([(x, 0), (x * .98, -56), (x * .97, -112)], 13, 14), [shade(w, .2), shade(w, -.34)], 2.6, kind='go')
        ob(g, R(-126, -116, 252, 26, 2), [shade(w, .14), shade(w, -.3)], 2.7, kind='go', rot=90)
        net(g, [(-8, -106), (0, -101), (8, -106)], 4, '#c9a04a', 2)
        ob(g, L([(-146, -116), (146, -116), (128, -136), (-128, -136)]), [shade(w, .4), shade(w, .1)], 2.8, kind='go', rot=90)
        y0 = -120.
    c = '#2b2f33'
    nhip_ = g.t * 7 if go > .02 else 0.
    phim = int(nhip_) if go > .02 else -1
    f = nhip_ % 1
    dong_ = (nhip_ / 26) % 1
    dx = lerp(26, -26, min(1., dong_ * 1.12)) if go > .02 else 8.
    with g.at(0, y0):
        soft(g, O(0, 2, 104, 7), a=.4, blur=4)
        ob(g, S([(-96, 0), (-100, -20), (-84, -62), (-74, -96), (74, -96), (84, -62), (100, -20), (96, 0)]), [shade(c, .34), c, shade(c, -.4)], 3, (0, -98), (0, 0))
        ob(g, S([(-60, -92), (-52, -58), (0, -48), (52, -58), (60, -92)]), ['#15181a', '#3a4044'], 2.2)      # lòng cần chữ
        for i in range(13):
            q = math.radians(-60 + i * 10)
            g.line([(6 * math.sin(q), -58), (46 * math.sin(q), -62 - 24 * math.cos(q))], 2.2, '#8d969a', .9)
        with g.at(dx, 0):                                                          # trục cuốn dời ngang
            if trang > .02:                                                        # giấy
                h = 112 * clamp(trang)
                cong_ = 5 * math.sin(g.t * 1.1)
                q = quad((-48 + cong_ * .3, -122 - h), (52 + cong_ * .3, -124 - h), (50, -112), (-50, -112))
                p = L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)])
                ob(g, p, ['#fbf6e8', '#dcd2b8'], 2.2)
                r = rnd('dòng máy chữ')
                for i in range(int(dong)):
                    v = 1 - .10 - i * .105
                    if v < .06:
                        break
                    u = .12
                    e = r.uniform(.66, .9) if i or go < .02 else lerp(.12, .88, dong_)
                    while u < e:
                        z = min(e, u + r.uniform(.05, .15))
                        g.line([q(u, v), q(z, v)], 3, '#2b2f33', .9)
                        u = z + .035
            ob(g, R(-94, -124, 188, 25, 5), ['#7d868b', '#3c4246', '#1d2022'], 2.8, (0, -124), (0, -99))
            for s in (-1, 1):
                ob(g, R(s * 98 - 7, -127, 14, 31, 4), ['#6a7277', '#23282b'], 2.4)
            net(g, [(-104, -124), (-124, -140), (-138, -138)], 5, '#aeb4b7', 2.2)       # cần xuống dòng
            ob(g, R(-56, -103, 112, 6, 2), ['#aeb4b7', '#6e7579'], 1.8)
        if go > .02 and f < .45:                                                   # cần chữ bật lên
            q = math.radians(-50 + (phim * 37) % 100)
            g.line([(20 * math.sin(q), -60), (2, -102)], 4, '#d5dadc')
        for x in (-66, 66):                                                        # cuộn ruy băng
            ob(g, O(x, -92, 21, 7.5), ['#5b6367', '#23282b'], 2.3)
            ob(g, O(x, -94, 8, 3), ['#c2453a', '#7a241c'], 1.5)
        for j in range(4):                                                         # phím tròn bốn hàng
            for i in range(10):
                x = -72 + i * 16 + (j % 2) * 4
                k = j * 10 + i
                nhun = 5 if k == (phim * 17 + 3) % 40 and f < .5 else 0
                y = -46 + j * 12.5 + nhun
                xx = x * (1 + .05 * j)
                g.line([(xx, y), (xx, y + 7)], 2, '#8d969a')
                ob(g, O(xx, y, 6.6, 5), ['#fbf6e8', '#c9c0a8'], 1.7)
                g.line([(xx - 2, y), (xx + 2, y)], 1.4, '#2b2f33', .8)
        ob(g, R(-46, 1 - 6, 92, 7, 3), ['#6a7277', '#2b2f33'], 2)
        if chuong > .02:
            for i in range(5):
                q = math.radians(-150 + i * 26)
                g.line([(104 + 12 * math.cos(q), -120 + 12 * math.sin(q)), (104 + 25 * math.cos(q), -120 + 25 * math.sin(q))], 3.4, '#c9a04a', chuong)


@asset('HC-PRP-155', 'Bàn trực đêm: máy ghi băng cuộn, đèn, công tắc', era='WW3', basis='hư cấu: máy ghi băng cuộn nằm dựng và bàn trực kiểu công sở thập niên 1970–1980; không có cơ cấu vũ khí, không nhãn chữ; công tắc và đèn chỉ là hình', w=560, h=360)
def may_ghi(g, quay=1., den_=1., kim=.4, tay_=0., ong=True, bang_=.5):
    """Gốc ở sàn giữa bàn. quay: 0 đã tắt … 1 cuộn băng quay; den_: 0..1 đèn báo và đèn bàn; kim: 0..1 mức kim đồng hồ âm; tay_: 0..1 công tắc lớn gạt xuống; ong: ống nói điện thoại gác bên cạnh; bang_: 0..1 băng đã chạy sang cuộn phải."""
    c, go = '#5f6e6a', '#7d6a50'
    contact(g, 0, 2, 262, 10, .43)
    for x in (-236, 236):
        ob(g, R(x - 11, -120, 22, 120, 2), [shade('#5b6367', .1), shade('#5b6367', -.4)], 2.7)
    ob(g, R(118, -118, 112, 104, 2), [shade(go, .06), shade(go, -.34)], 2.6, kind='go')      # hộc bàn
    for i in range(3):
        ob(g, R(124, -112 + i * 33, 100, 29, 2), [shade(go, .2), shade(go, -.2)], 2.2, kind='go', rot=90)
        net(g, [(166, -98 + i * 33), (182, -98 + i * 33)], 4, '#aeb4b7', 2)
    ob(g, R(-262, -136, 524, 20, 3), [shade(go, .4), shade(go, -.1)], 3, kind='go', rot=90)
    # máy ghi băng dựng
    ob(g, R(-232, -338, 236, 202, 9), [shade(c, .26), c, shade(c, -.32)], 3.2, kind='min', a=.25)
    ob(g, R(-222, -328, 216, 134, 5), ['#2f3638', '#454e50'], 2.4)
    a = g.t * 2.2 * quay
    r1, r2 = lerp(46, 30, bang_), lerp(30, 46, bang_)
    for x, rr, k in ((-168, r1, 1), (-60, r2, 1.2)):
        ob(g, O(x, -264, 54, 54), ['#aab2b4', '#5b6367'], 2.6)
        ob(g, O(x, -264, rr, rr), ['#6b3f2c', '#3a2118'], 2)
        for q in (.9, .78, .66):
            g.c.drawPath(O(x, -264, rr * q, rr * q), g.stroke_paint('#8f5a40', 1.3, .6))
        for i in range(3):
            z = a * k + i / 3 * TAU
            p = S([(x + 19 * math.cos(z - .5), -264 + 19 * math.sin(z - .5)), (x + 46 * math.cos(z - .34), -264 + 46 * math.sin(z - .34)), (x + 49 * math.cos(z), -264 + 49 * math.sin(z)), (x + 46 * math.cos(z + .34), -264 + 46 * math.sin(z + .34)), (x + 19 * math.cos(z + .5), -264 + 19 * math.sin(z + .5))])
            g.c.drawPath(p, g.paint('#d5dadb', .5))
            g.c.drawPath(p, g.stroke_paint('#5b6367', 2))
        ob(g, O(x, -264, 14, 14), ['#e9ecec', '#8d969a'], 2.2)
        for i in range(3):
            z = a * k + i / 3 * TAU
            g.line([(x + 4 * math.cos(z), -264 + 4 * math.sin(z)), (x + 11 * math.cos(z), -264 + 11 * math.sin(z))], 3, '#3a4245')
    g.line([(-168 - r1 * .5, -264 + r1 * .86), (-140, -206), (-88, -206), (-60 + r2 * .5, -264 + r2 * .86)], 2.6, '#6b3f2c')
    ob(g, R(-132, -214, 36, 16, 3), ['#c2c9ca', '#6e7579'], 2.2)                     # đầu từ
    for i, cc in enumerate(('#c2453a', '#d5dadb', '#d5dadb', '#d5dadb')):
        ob(g, R(-218 + i * 27, -178, 22, 15 - (3 if i == 1 and quay > .1 else 0), 3), [shade(cc, .1), shade(cc, -.3)], 2)
    ob(g, R(-98, -186, 88, 38, 4), ['#fbf0cc' if den_ > .1 else '#a8a48f', '#e2c98a' if den_ > .1 else '#7d7a68'], 2.3)      # đồng hồ kim
    z = math.radians(-46 + 92 * clamp(kim + .10 * math.sin(g.t * 7) * quay + .06 * math.sin(g.t * 17) * quay))
    for i in range(7):
        q = math.radians(-46 + i * 15.3)
        g.line([(-54 + 25 * math.sin(q), -150 - 25 * math.cos(q)), (-54 + 30 * math.sin(q), -150 - 30 * math.cos(q))], 2, '#c2453a' if i > 4 else '#2b2f33')
    g.line([(-54, -150), (-54 + 28 * math.sin(z), -150 - 28 * math.cos(z))], 2.6, '#1d2022')
    # bảng công tắc nghiêng
    q = quad((22, -204), (160, -204), (172, -136), (14, -136))
    ob(g, L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), [shade(c, .34), shade(c, -.1)], 3, kind='min', a=.25)
    ob(g, L([(22, -204), (160, -204), (154, -213), (30, -213)]), [shade(c, .5), shade(c, .2)], 2.4)
    for i in range(5):
        x, y = q(.12 + i * .13, .24)
        sang_ = den_ * (1 if i != 2 else .5 + .5 * (math.sin(g.t * 4) > 0))
        cc = ('#7fd08a', '#7fd08a', '#ffc24a', '#7fd08a', '#c9d0d2')[i]
        g.ellipse(x, y, 5.4, 4.6, mix(shade(cc, -.6), cc, clamp(sang_)), width=1.8, shade_k=0)
        if sang_ > .3 and i < 4:
            keep, g.tint = g.tint, None
            g.glow(x, y, 17, cc, .6 * sang_)
            g.tint = keep
        x, y = q(.12 + i * .13, .66)
        ob(g, O(x, y, 6.4, 4.6), ['#c2c9ca', '#6e7579'], 1.8)
        net(g, [(x, y), (x + (3 if i % 2 else -3), y - 12)], 4, '#e9ecec', 1.8)
    x, y = q(.86, .62)                                                             # công tắc lớn
    ob(g, R(x - 13, y - 20, 25, 36, 3), ['#2b2f33', '#454e50'], 2.2)
    t = lerp(-15, 13, ease(clamp(tay_)))
    net(g, [(x, y - 2), (x, y - 2 + t)], 8, '#c2453a', 2.4, smooth=False)
    ob(g, O(x, y - 2 + t, 8, 6.4), ['#e8604c', '#8f2a1e'], 2)
    # đèn bàn cổ cong
    ob(g, O(218, -138, 27, 7), ['#6a7277', '#2b2f33'], 2.6)
    net(g, [(218, -140), (228, -196), (214, -240), (190, -258)], 6, '#8d969a', 2.6)
    if den_ > .05:
        keep, g.tint = g.tint, None
        g.beam([(160, -250), (196, -238), (246, -136), (96, -136)], '#ffe2a0', .32 * den_, 9)
        g.tint = keep
    with g.at(184, -258, rot=22):
        ob(g, S([(-34, 16), (-23, -8), (0, -17), (23, -8), (34, 16), (0, 21)]), ['#4f8a78', '#2a5248'], 2.8)
        g.ellipse(0, 17, 28, 5, '#fff3c8' if den_ > .1 else '#8d969a', width=2, shade_k=0)
    if ong:
        ob(g, S([(20, -218), (26, -232), (52, -236), (78, -232), (84, -218), (74, -213), (30, -213)]), ['#454e50', '#23282b'], 2.4)      # ống nói gác trên hộp
        for x in (24, 80):
            ob(g, O(x, -217, 12, 8), ['#5b6367', '#1d2022'], 2.2)
        g.curve([(24, -210), (12, -190), (17, -160), (10, -138)], 3.4, '#1d2022')


@asset('HC-PRP-156', 'Quang gánh hai thúng, đòn tre cong', era='CQ', basis='đòn gánh tre và quang thúng Đông Á, dáng gần như không đổi từ Tần Hán tới thế kỷ 20; người mang thư thuê, bà bán bánh, người tản cư', w=460, h=230, held=True)
def quang_ganh(g, the=None, trai='thu', phai='goi', nang=.6, di=0., held=False):
    """the: bỏ trống thì tự chọn: cầm hoặc gánh (stage truyền held=True) là 'vai', đặt bằng s.prop là 'dat'; 'dat' hai thúng đặt đất, đòn gác ngang miệng, gốc ở đất giữa; 'vai': gốc ở vai người gánh (giữa đòn), thúng treo hai bên cách vai 170, đáy thúng ở y≈+190.
    trai, phai: thứ trong mỗi thúng: 'thu' bó thư thẻ gỗ, 'goi' gói vải, 'thoc', 'rau', 'gom' chum hũ, 'vit' vịt con thò đầu, '' trống (đòn tự lệch khi một bên trống); nang: 0..1 đòn võng; di: quãng đi (px) để thúng nhún theo bước."""
    the = the or ('vai' if held else 'dat')
    tre = '#c9a25c'

    def trong_thung(k, key):
        r = rnd(f'gánh{key}{k}')
        if k == 'thu':
            for i in range(9):
                x = -30 + i * 7.4
                with g.at(x, -46, rot=-14 + i * 3.4):
                    cc = shade('#d3b27a', r.uniform(-.1, .14))
                    ob(g, R(-4.4, -r.uniform(34, 46), 8.8, 48, 1), [shade(cc, .16), shade(cc, -.16)], 1.6, kind='go')
                    for z in range(3):
                        g.line([(-1, -28 + z * 8), (1.6, -24 + z * 8)], 1.6, '#3a2a1c', .8)
            day(g, [(-32, -62), (0, -56), (32, -64)], 4, '#a8432f')
        elif k == 'goi':
            c = '#5f7f8f'
            ob(g, S([(-36, -46), (-38, -70), (-18, -84), (0, -80), (20, -86), (38, -68), (36, -46)]), [shade(c, .24), shade(c, -.3)], 2.5, kind='min')
            nut(g, 0, -84, 1.1, c)
            nep(g, [(-22, -76), (-12, -62), (-16, -48)], 3, c)
        elif k == 'thoc':
            ob(g, S([(-41, -46), (-26, -64), (0, -74), (26, -64), (41, -46)]), ['#ecc873', '#b98f3c'], 2.3, kind='dat', a=.5)
        elif k == 'rau':
            for i in range(5):
                x = -26 + i * 13
                ob(g, S([(x - 15, -44), (x - 17, -66), (x - 4, -80 - 5 * (i % 2)), (x + 10, -72), (x + 14, -44)]), ['#a5c46a', '#5f8038'], 2.1)
                g.curve([(x - 2, -46), (x - 3, -60), (x - 5, -74)], 2, '#e2efbc', .8)
        elif k == 'gom':
            for x, z in ((-18, 1), (18, .86)):
                cyl(g, [(x - 15 * z, -40), (x - 20 * z, -62 * z - 8), (x - 9 * z, -84 * z), (x + 9 * z, -84 * z), (x + 20 * z, -62 * z - 8), (x + 15 * z, -40)], '#9a5f3c', 2.3)
                ob(g, O(x, -84 * z, 10 * z, 3.4), ['#5a3524', '#8a5538'], 1.8)
        elif k == 'vit':
            for i, x in enumerate((-22, 0, 21)):
                q = 3 * math.sin(g.t * 2.6 + i * 1.7)
                ob(g, tube([(x, -42), (x + 2, -58 + q * .4), (x + 4, -70 + q)], 13, 10), ['#ffe69a', '#dca93a'], 1.9)
                ob(g, O(x + 5, -74 + q, 9.6, 8.8), ['#ffe69a', '#e3b344'], 1.9)
                ob(g, L([(x + 12, -76 + q), (x + 23, -72 + q), (x + 12, -69 + q)]), ['#f0a04a', '#b5661e'], 1.5)
                g.ellipse(x + 8, -76 + q, 1.7, 1.9, '#17120f', outline=False, shade_k=0)

    def thung(k, key):
        """Thúng đan, gốc giữa đáy; miệng ở y=-46."""
        c = '#b98f52'
        ob(g, O(0, -46, 47, 11), [shade(c, -.55), shade(c, -.25)], 2.3)
        trong_thung(k, key)
        p = S([(-47, -46), (-42, -16), (-27, 0), (27, 0), (42, -16), (47, -46), (0, -36)])
        ob(g, p, [shade(c, .24), c, shade(c, -.36)], 2.7, (0, -46), (0, 0))
        with g.clip(p):
            for i in range(13):
                x = -48 + i * 8
                g.curve([(x, -48), (x * .9, -18), (x * .62, 4)], 3, shade(c, -.44), .5)
            for j in range(4):
                dash(g, [(-48, -38 + j * 11), (0, -29 + j * 11), (48, -38 + j * 11)], 4.6, 8, 6, shade(c, .32 if j % 2 else 0.), .85, smooth=True)
        g.curve([(-47, -46), (0, -35), (47, -46)], 8, shade(c, -.6))
        g.curve([(-47, -46), (0, -35), (47, -46)], 5, shade(c, .3))

    def quang(k, key, h, lac):
        """Quang dây treo từ (0, 0) xuống, thúng ở dưới."""
        with g.at(0, 0, rot=lac):
            for x in (-44, 44):
                day(g, [(0, 0), (x * .7, h * .42), (x, h - 44)], 3, '#a5854e', xoan=False)
            with g.at(0, h):
                thung(k, key)
            for x in (-16, 16):
                day(g, [(0, 0), (x * 1.3, h * .5), (x * 1.8, h - 8), (0, h + 4)], 3, '#c2a46a', xoan=False)

    def don(yo, vong_, lech):
        """Đòn gánh tre, giữa ở (0, yo)."""
        pts = [(-206, yo + vong_ + lech + 2), (-120, yo + vong_ * .34 + lech * .6), (0, yo), (120, yo + vong_ * .34 - lech * .6), (206, yo + vong_ - lech + 2)]
        ob(g, tube(pts, 13, 13), [shade(tre, .4), tre, shade(tre, -.34)], 2.7, (0, yo - 7), (0, yo + 9))
        for x in (-150, -74, 74, 150):
            y = yo + vong_ * (x / 206) ** 2 - lech * x / 206
            g.line([(x, y - 6), (x, y + 7)], 3, shade(tre, -.5), .8)
        return pts

    if the == 'dat':
        contact(g, 0, 2, 196, 8, .42)
        for x, k, key in ((-138, trai, 1), (138, phai, 2)):
            with g.at(x, 0, scale=1.28):
                thung(k, key)
                for q in (-40, 40):
                    day(g, [(q, -44), (q * 1.1, -70), (q * .3, -92), (0, -76)] if q < 0 else [(q, -44), (q * 1.05, -26), (q * 1.3, -8), (q * 1.24, 0)], 3, '#a5854e', xoan=False)
        with g.at(0, -112, rot=3):
            don(0, 5, 0)
        return
    nang_ = lambda k: 0. if not k else 1.
    lech = 26 * (nang_(trai) - nang_(phai))
    n = nang * (.5 + .5 * (nang_(trai) + nang_(phai)) / 2)
    b = 5 * math.sin(TAU * di / 84) if di else 1.4 * math.sin(g.t * 1.6)
    with thang(g, 0, held):
        pts = don(0, 24 * n + b * .5, lech)
        for (x, y), k, key in ((pts[0], trai, 1), (pts[-1], phai, 2)):
            with g.at(x * .97, y - 2):
                quang(k, key, 176, 3 * math.sin(g.t * 1.7 + key) + (4 * math.sin(TAU * di / 84 + key) if di else 0))


@asset('HC-PRP-157', 'Đèn bão xách tay', era='WW1', basis='đèn bão dầu hỏa ống gió cuối thế kỷ 19 đến giữa thế kỷ 20 (rừng Carnia 1916, làng Bắc Kỳ, hầm Leningrad); phóng khoảng 1,8 lần cho đọc được', w=72, h=135, held=True)
def den_bao(g, sang=1., che=0., dua=.6, tat=0., held=True):
    """Gốc ở quai, chỗ nắm; đèn treo thẳng xuống. sang: 0..1 ngọn lửa; che: 0..1 tay áo/vải che bớt một bên; dua: đung đưa; tat: 0..1 khói vừa tắt."""
    a = 7 * dua * math.sin(g.t * 2.1)
    k = clamp(sang) * (1 + .05 * math.sin(g.t * 11) + .03 * math.sin(g.t * 23))
    c = '#4f7a6a'
    with thang(g, 0, held), g.at(0, 0, rot=a, scale=.64):
        if k > .02:
            keep, g.tint = g.tint, None
            g.glow(0, 112, 150 if held else 320, '#ffb859', .60 * k)      # cầm tay: quầng nằm gọn trong mặt phẳng phụ của nhân vật (đệm .35 chiều cao)
            g.tint = keep
        net(g, [(-34, 74), (-38, 34), (-16, 4), (0, 0), (16, 4), (38, 34), (34, 74)], 4.4, '#9aa1a5', 2.4)      # quai
        for s in (-1, 1):                                                          # ống gió hai bên
            ob(g, tube([(s * 20, 54), (s * 42, 62), (s * 44, 110), (s * 38, 162)], 12, 12), [shade(c, .34), shade(c, -.34)], 2.6)
        ob(g, S([(-16, 60), (-20, 46), (-10, 34), (10, 34), (20, 46), (16, 60)]), [shade(c, .3), shade(c, -.3)], 2.6)
        ob(g, R(-26, 56, 52, 12, 4), [shade(c, .44), shade(c, -.16)], 2.4)
        kinh = S([(-19, 68), (-31, 96), (-29, 126), (-18, 148), (18, 148), (29, 126), (31, 96), (19, 68)])
        fill(g, kinh, [('#fff2c4', .30 + .45 * k), ('#ffce74', .16 + .5 * k)])
        if k > .02:
            flame(g, 0, 146, 48 * lerp(.6, 1, k))
        elif tat > .02:
            smoke(g, 0, 140, 90, 12, a=.4 * tat)
        else:
            g.line([(0, 148), (0, 138)], 4, '#2b211a')
        g.c.drawPath(kinh, g.stroke_paint('#e9efe6', 2.4, .85))
        g.curve([(-21, 84), (-24, 104), (-19, 128)], 3.4, '#ffffff', .6)
        for y in (92, 122):
            g.curve([(-33, y), (0, y + 6), (33, y)], 2.6, '#8d969a')
        ob(g, R(-24, 146, 48, 11, 3), ['#c9a04a', '#8a6426'], 2.3)
        ob(g, S([(-42, 162), (-46, 176), (-38, 198), (38, 198), (46, 176), (42, 162), (26, 155), (-26, 155)]), [shade(c, .34), c, shade(c, -.4)], 2.9, (-44, 0), (44, 0))
        ob(g, R(-42, 194, 84, 9, 3), [shade(c, .2), shade(c, -.4)], 2.4)
        ob(g, O(27, 158, 7, 4), ['#e4c47a', '#8f6a2c'], 1.8)
        r = rnd('gỉ đèn bão')
        for _ in range(7):
            g.ellipse(r.uniform(-38, 38), r.uniform(168, 192), 3, 1.8, '#9a5a30', outline=False, shade_k=0, alpha=.7)
        if che > .02:
            v = '#3f434a'
            x1 = lerp(-56, 26, clamp(che))
            ob(g, S([(-58, 50), (x1 - 8, 44), (x1 + 4, 96), (x1 - 2, 150), (x1 - 10, 176), (-60, 170), (-64, 110)]), [shade(v, .24), shade(v, -.3)], 2.6, kind='min')
            nep(g, [(-44, 58), (-38, 110), (-46, 160)], 4, v)


@asset('HC-PRP-158', 'Đuốc cầm tay', era='MED', basis='đuốc gỗ quấn giẻ tẩm nhựa, chung cho Đông Á và Âu châu trước đèn dầu; thành Vọng 1174, tường thành và bến sông', w=110, h=250, held=True)
def duoc_(g, chay=1., gio=0., tan=0., held=True):
    """Gốc ở chỗ nắm trên cán; đầu đuốc hướng lên. chay: 0 đã tắt (khói) … 1 cháy đượm; gio: −1..1 ngọn lửa tạt khi chạy (âm: tạt về sau); tan: 0..1 tàn lửa rơi. Khi cầm tay quầng sáng được thu nhỏ cho lọt mặt phẳng nhân vật; cần sáng rộng thì thêm một lớp sáng ở cảnh."""
    w = '#8a6440'
    with thang(g, 2.2 * math.sin(g.t * 1.6), held):
        g.c.scale(1, .86)
        if chay > .02:
            keep, g.tint = g.tint, None
            g.glow(0 if held else 30 * gio, -168, 84 if held else 230, '#ff9e3e', .58 * chay * (1 + .08 * math.sin(g.t * 13)))
            g.tint = keep
        ob(g, tube([(-2, 62), (0, 0), (1, -96)], 13, 17), [shade(w, .26), shade(w, -.36)], 2.7, kind='go', a=.5)
        for y in (-14, 14):
            g.line([(-7, y), (8, y - 3)], 3, shade(w, -.5), .7)
        c = '#5a4636'
        ob(g, S([(-11, -90), (-20, -112), (-19, -138), (-10, -154), (11, -154), (20, -138), (20, -112), (12, -90)]), [shade(c, .2), c, '#1d1612'], 2.8, (0, -90), (0, -156), kind='min', a=.4)
        for i in range(4):                                                         # giẻ quấn
            y = -98 - i * 14
            g.curve([(-19, y), (0, y - 9), (20, y - 4)], 4.6, shade(c, .5), .85)
            g.curve([(-19, y + 3), (0, y - 6), (20, y - 1)], 1.8, '#1d1612', .8)
        g.line([(17, -100), (27, -82), (24, -70)], 4, shade(c, .3))
        if chay > .02:
            g.c.save()
            g.c.translate(0, -130)
            g.c.skew(-.55 * gio, 0)
            for x, h, p in ((-9, 66, 0.), (10, 72, 2.1), (0, 100, 4.)):
                flame(g, x, 0, h * lerp(.5, 1, chay), k=.24, phase=p)
            g.c.restore()
            r = rnd('tàn đuốc')
            keep, g.tint = g.tint, None
            for i in range(int(4 + 10 * tan)):
                f = (g.t * r.uniform(.5, 1.) + r.random()) % 1
                x = r.uniform(-16, 16) + 40 * f * math.sin(g.t * 2 + i) + 90 * gio * f
                y = -190 - 90 * f if i % 3 else -110 + 170 * f
                g.ellipse(x, y, 2.3, 2.3, '#ffd27a', outline=False, shade_k=0, alpha=(1 - f) * chay)
            g.tint = keep
        else:
            smoke(g, 0, -156, 120, 16, a=.4)
            for x, y in ((-6, -146), (7, -138), (0, -152)):
                g.ellipse(x, y, 2.6, 2, '#c2453a', outline=False, shade_k=0, alpha=.8)


@asset('HC-PRP-159', 'Đèn lồng treo cán, cầm tay hoặc treo hiên', era='ALL', basis='đèn lồng khung tre phết giấy dầu (Bắc Kỳ 1916) hoặc bọc lụa (cung và huyện đình cổ đại); giấy trơn, không chữ', w=160, h=260, held=True)
def den_long(g, sang=1., the='can', mau='giay', dua=.7, rach=0., held=True):
    """the: 'can' cầm cán tre, gốc ở tay nắm, đèn treo phía trước; 'treo' gốc ở móc treo trên hiên, đèn buông xuống. sang: 0 tắt … 1; mau: 'giay' ngà, 'do' đỏ, 'lua' vàng nhạt; dua: gió đưa; rach: 0..1 giấy rách lộ khung."""
    c = {'giay': '#ecd9ae', 'do': '#c2453a', 'lua': '#e2c98f'}[mau]
    k = clamp(sang) * (1 + .05 * math.sin(g.t * 9) + .03 * math.sin(g.t * 21))

    def den():
        """Đèn treo từ (0, 0) xuống."""
        a = 9 * dua * math.sin(g.t * 1.9) + 3 * dua * math.sin(g.t * 3.7)
        with g.at(0, 0, rot=a):
            if k > .02:
                keep, g.tint = g.tint, None
                g.glow(0, 84, 74 if held and the == 'can' else 190, mix(c, '#ffb859', .6), .58 * k)
                g.tint = keep
            g.line([(0, 0), (0, 30)], 3, '#4a3826')
            p = S([(-27, 38), (-52, 58), (-60, 88), (-52, 118), (-27, 138), (27, 138), (52, 118), (60, 88), (52, 58), (27, 38)])
            keep = g.tint
            if k > .3:
                g.tint = None
            fill(g, p, [mix(shade(c, .1), '#fff2c0', .75 * clamp(k)), mix(c, '#ffc562', .55 * clamp(k)), mix(shade(c, -.34), shade(c, -.1), clamp(k))], (0, 96), (0, 34))
            g.tint = keep
            g.c.drawPath(p, g.stroke_paint(shade(c, -.68), 2.8))
            with g.clip(p):
                for i in range(7):                                                 # nan tre
                    y = 46 + i * 14
                    g.curve([(-62, y), (0, y + 6), (62, y)], 2, shade(c, -.5), .6)
                for x in (-34, 0, 34):
                    g.curve([(x * .5, 36), (x * 1.3, 88), (x * .5, 140)], 1.6, shade(c, -.5), .35)
                if rach > .02:
                    q = S([(14, 60), (44, 54), (60, 84), (46, 104), (30, 92), (22, 100), (12, 80)])
                    g.c.drawPath(q, g.paint('#2b1d12', .8 * rach))
                    for y in (66, 82, 96):
                        g.curve([(8, y), (34, y + 3), (62, y - 2)], 2.6, '#8a6a3c')
                    g.c.drawPath(q, g.stroke_paint(shade(c, .3), 2, rach))
            if k > .02:
                flame(g, 0, 124, 26 * lerp(.6, 1, k), a=.75)
            for y in (32, 134):
                ob(g, R(-29, y, 58, 11, 3), ['#6b4a2c', '#33211a'], 2.4)
            for x in (-7, 0, 7):
                w = 3 * math.sin(g.t * 1.9 - .7 + x)
                g.curve([(x * .4, 146), (x * .8 + w * .4, 164), (x + w, 184)], 3, '#a8322a' if mau != 'do' else '#e2b04a')
            ob(g, O(0, 149, 6, 5), ['#e4c47a', '#8f6a2c'], 1.8)

    if the == 'treo':
        with thang(g, 0, held):
            den()
        return
    with thang(g, 0, held):
        t = '#b5894f'
        pts = [(-10, 58), (0, 0), (1, -62), (16, -108), (54, -122)]
        ob(g, tube(pts, 11, 7), [shade(t, .3), shade(t, -.34)], 2.6)
        for q in ((-5, 28), (0, -34), (4, -80)):
            g.line([(q[0] - 3, q[1] - 6), (q[0] + 3, q[1] + 6)], 2.8, shade(t, -.5))
        ob(g, O(54, -122, 5, 5), ['#c9a04a', '#7d5a22'], 1.8)
        with g.at(54, -120, scale=.76):
            den()


@asset('HC-PRP-160', 'Tủ kính bảo tàng, đổi hiện vật bên trong', era='ALL', basis='tủ kính trưng bày thế kỷ 20–21: chân gỗ sẫm, chụp kính, đèn rọi; hiện vật bên trong theo phim; nhãn là vạch', w=300, h=390)
def tu_kinh(g, vat='go', den_=1., nhin=0., tay=0., mo=0., bui=0.):
    """Gốc ở sàn giữa tủ; mặt bày ở y=-170, lòng kính rộng 220 cao 190. vat: 'go' mảnh thẻ gỗ thư, 'chuong' chuông nhỏ hai vai, 'gom' bình vá vàng, 'sach' cuốn sách mở, '' trống (gọi mã khác vẽ vào); den_: đèn rọi trong tủ;
    nhin: 0..1 bóng người xem in trên kính; tay: 0..1 dấu bàn tay nhỏ áp kính; mo: 0..1 chụp kính nhấc lên; bui: 0..1 bụi."""
    w = '#4f3a2c'
    contact(g, 0, 2, 138, 10, .45)
    ob(g, L([(-122, 0), (122, 0), (116, -162), (-116, -162)]), [shade(w, .26), shade(w, -.26)], 3.2, kind='go', a=.5)
    ob(g, L([(-98, -18), (98, -18), (94, -142), (-94, -142)]), [shade(w, .06), shade(w, .2)], 2.4, kind='go', a=.4)
    ob(g, R(-130, -10, 260, 12, 2), [shade(w, .1), shade(w, -.4)], 2.7)
    ob(g, R(-30, -128, 60, 28, 1), ['#f2ead6', '#d3c8ac'], 2)                       # nhãn
    for i, q in enumerate((.9, .7, .8)):
        g.line([(-23, -121 + i * 7), (-23 + 46 * q, -121 + i * 7)], 2, '#3a342c', .85)
    ob(g, L([(-132, -162), (132, -162), (120, -178), (-120, -178)]), ['#7d2f2c', '#a8473f'], 2.8, kind='min', a=.4)      # nhung đỏ
    ob(g, R(-134, -166, 268, 12, 2), [shade(w, .4), shade(w, -.1)], 2.8, kind='go', rot=90)
    y1 = -168 - 96 * ease(clamp(mo))
    if den_ > .02:
        keep, g.tint = g.tint, None
        g.beam([(-26, y1 - 196), (26, y1 - 196), (92, -170), (-92, -170)], '#fff0c8', .5 * den_, 9)
        pool(g, 0, -170, 104, 12, '#ffe7ae', .6 * den_)
        g.tint = keep
    y = -171.
    soft(g, O(4, y, 50, 5), a=.45 if vat else 0., blur=3)
    if vat == 'go':
        ob(g, L([(-50, y), (50, y), (36, y - 26), (-36, y - 26)]), ['#e6dcc4', '#b8ab8c'], 2)      # giá nghiêng
        with g.at(0, y - 20, rot=-3):
            ob(g, L([(-54, 4), (52, 0), (54, -30), (30, -34), (24, -44), (-10, -42), (-30, -48), (-56, -40)]), ['#a8794a', '#5f4026'], 2.6, kind='go', rot=90, a=.6)
            r = rnd('thư gỗ')
            for i in range(9):
                x = -44 + i * 11
                for j in range(3):
                    if r.random() < .85:
                        q = -34 + j * 11 + r.uniform(-1, 1)
                        g.line([(x, q), (x + r.uniform(2, 6), q + r.uniform(1, 5))], 2.2, '#241710', .9)
    elif vat == 'chuong':
        net(g, [(-60, y), (-60, y - 128)], 7, '#6b4a2c', 2.4, smooth=False)
        net(g, [(60, y), (60, y - 128)], 7, '#6b4a2c', 2.4, smooth=False)
        net(g, [(-74, y - 128), (74, y - 128)], 9, '#7d5836', 2.6, smooth=False)
        c = '#6f8f7a'
        ob(g, R(-6, y - 126, 12, 30, 3), [shade(c, .3), shade(c, -.3)], 2.2)
        p = S([(-26, y - 96), (26, y - 96), (42, y - 22), (22, y - 32), (0, y - 34), (-22, y - 32), (-42, y - 22)])
        ob(g, p, [shade(c, .34), c, shade(c, -.44)], 2.8, (-40, 0), (40, 0), kind='dat', a=.4)
        for j in range(3):
            for s in (-1, 1):
                for i in range(3):
                    g.ellipse(s * (12 + i * 8), y - 84 + j * 13, 3, 3, shade(c, .5), width=1.4, shade_k=0)
        g.curve([(-36, y - 42), (0, y - 48), (36, y - 42)], 3, shade(c, -.5), .8)
    elif vat == 'gom':
        c = '#8fb0a0'
        cyl(g, [(-22, y), (-46, y - 40), (-40, y - 82), (-16, y - 106), (-18, y - 124), (18, y - 124), (16, y - 106), (40, y - 82), (46, y - 40), (22, y)], c, 2.8)
        for pts in ([(-38, y - 30), (-14, y - 46), (-6, y - 74), (18, y - 92)], [(-14, y - 46), (12, y - 34), (40, y - 48)], [(-6, y - 74), (-32, y - 84)]):
            g.line(pts, 5, '#7d5a1c')
            g.line(pts, 3, '#ffd978')
        ob(g, O(0, y - 124, 18, 5), [shade(c, -.5), shade(c, -.2)], 2.2)
    elif vat == 'sach':
        for s in (-1, 1):
            q = quad((0, y - 56), (s * 72, y - 50), (s * 84, y), (0, y - 4))
            ob(g, L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), ['#f4ead0', '#d5c79e'], 2.4, kind='dat', a=.2)
            dong_chu(g, q, 7, f'sách tủ{s}', 2, MUC, .8, .10, .88, .14, .88)
        g.line([(0, y - 56), (0, y - 2)], 3, '#7d6a44')
    # chụp kính
    k = R(-114, y1 - 196, 228, 196, 2)
    fill(g, k, [('#dcecee', .16), ('#dcecee', .05), ('#dcecee', .12)])
    with g.clip(k):
        g.poly([(-120, y1 - 60), (-26, y1 - 200), (14, y1 - 200), (-120, y1 - 4)], '#ffffff', outline=False, shade_k=0, alpha=.16)
        g.poly([(30, y1), (120, y1 - 130), (120, y1 - 100), (52, y1)], '#ffffff', outline=False, shade_k=0, alpha=.13)
        if nhin > .02:                                                             # bóng người xem
            x = 46 + 3 * math.sin(g.t * .6)
            for q, z in ((x, 1.), (-62, .74)):
                g.c.drawPath(O(q, y1 - 96 * z - 18, 25 * z, 29 * z), g.paint('#e6eef0', .28 * nhin))
                g.c.drawPath(S([(q - 46 * z, y1 + 4), (q - 38 * z, y1 - 46 * z), (q, y1 - 66 * z), (q + 38 * z, y1 - 46 * z), (q + 46 * z, y1 + 4)]), g.paint('#e6eef0', .24 * nhin))
        if tay > .02:                                                              # dấu tay trẻ con
            with g.at(-70, y1 - 44, rot=-8, alpha=clamp(tay)):
                g.c.drawPath(O(0, 6, 12, 12), g.paint('#ffffff', .7))
                for z in range(4):
                    g.line([(-9 + z * 6, 0), (-12 + z * 8, -17 + abs(z - 1.5) * 2)], 5.4, '#ffffff', .7)
                g.line([(9, 8), (19, 1)], 5.4, '#ffffff', .7)
        if bui > .02:
            fill(g, k, [('#cfc4a8', .45 * bui), ('#cfc4a8', .25 * bui)])
    g.c.drawPath(k, g.stroke_paint('#2b2420', 4.6))
    g.c.drawPath(k, g.stroke_paint('#c9b58a', 2.2))
    ob(g, R(-120, y1 - 208, 240, 14, 2), [shade(w, .4), shade(w, -.14)], 2.8, kind='go', rot=90)
    if den_ > .02:
        keep, g.tint = g.tint, None
        g.glow(0, y1 - 192, 44, '#fff3cf', .8 * den_)
        g.tint = keep
    for s in (-1, 1):
        g.line([(s * 114, y1 - 194), (s * 114, y1)], 5, '#2b2420')
        g.line([(s * 114, y1 - 194), (s * 114, y1)], 2.6, '#c9a04a')
