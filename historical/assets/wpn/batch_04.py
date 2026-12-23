"""Lô 04 đạo cụ sân khấu: HC-WPN-073..096, bối cảnh Trung cổ (thế kỷ XI–XV: Đại Việt, Nhật Bản, Tây Á, Sahara, Đôn Hoàng, Novgorod, Anh).

Đạo cụ cách điệu cho sân khấu, KHÔNG vận hành: chỉ khối dáng ngoài bằng gỗ, da, vải; không cơ cấu, không số đo, không gia huy hay cờ hiệu thật.
Gốc (0, 0) là điểm chạm sàn; y âm đi lên; người đứng cao 330 đơn vị.
Tags: tien_canh = mô-đun lớn làm khung hình; gia_kho = nhiều món xếp trật tự; bong_xa = bóng nhỏ ở chân trời; bo_lai = vật nằm lại sau khi người đã đi.
"""
from ...core.registry import asset
from .kit_kho import *

WOOD, WOOD2, ASH, IRON, STONE, HIDE, LINEN, RED, INDIGO, OCHRE, EARTH, LEATHER = '#8a6844', '#694c33', '#b08d5e', '#7a7f87', '#a39c8e', '#b98f5f', '#e9e0c8', '#a8432f', '#3f5a7a', '#c99a3f', '#75604a', '#6a4630'
FAR, FAR2, FAR3 = '#86705f', '#544439', '#a48e7b'
BASIS = 'đạo cụ sân khấu cách điệu, không vận hành; dựng khái quát từ dáng hiện vật trưng bày: '


def spear(g, x, y, L, rot=0., c=ASH, tip=IRON, w=9., ink=True, tassel=None, head=1.):
    """Ngọn giáo: một cán gỗ và một miếng gỗ hình lá sơn xám. Gốc ở chân cán."""
    k = dict(outline=ink, shade_k=.17 if ink else 0)
    with g.at(x, y, rot=rot):
        g.rect(-w / 2, -L, w, L, c, r=2, width=3, **k)
        g.path(smooth_path([(-3, -L + 2), (-10 * head, -L - 18 * head), (0, -L - 52 * head), (10 * head, -L - 18 * head), (3, -L + 2)], True), tip, width=3, **k)
        if tassel:
            g.path(smooth_path([(-5, -L + 4), (-13, -L + 30), (-4, -L + 36), (4, -L + 34), (12, -L + 30), (5, -L + 4)], True), tassel, width=2.6, **k)


def disc(g, x, y, r, c, c2, kind=0, rot=0., boss=IRON, sq=1.):
    """Khiên tròn gỗ, hoa văn hình học trơn. kind: 0 bốn múi, 1 vành đôi, 2 xoáy, 3 trơn ghép ván."""
    with g.at(x, y, rot=rot, sy=sq):
        g.ellipse(0, 0, r, r, c)
        p = skia.Path()
        p.addCircle(0, 0, r - 3)
        with g.clip(p):
            if kind == 0:
                for a in (0, 180):
                    q = skia.Path()
                    q.moveTo(0, 0)
                    q.arcTo(rect_(-r, -r, 2 * r, 2 * r), a, 90, False)
                    q.close()
                    g.path(q, c2, outline=False, shade_k=.12)
            elif kind == 1:
                g.c.drawCircle(0, 0, r * .68, g.stroke_paint(c2, r * .20))
            elif kind == 2:
                for i in range(6):
                    g.curve([turn(r * .2, 0, i * 60), turn(r * .62, 0, i * 60 + 34), turn(r * 1.02, 0, i * 60 + 74)], r * .17, c2)
            else:
                for i in range(-2, 3):
                    g.line([(i * r * .36, -r), (i * r * .36, r)], 2.4, shade(c, -.45), .7)
        g.c.drawCircle(0, 0, r - 5, g.stroke_paint(shade(c, -.4), 5, .55))
        g.ellipse(0, 0, r * .22, r * .22, boss, width=3)


def kite(g, x, y, h, c, c2, kind=0, rot=0.):
    """Khiên hình hạnh nhân, (x, y) là mũi dưới."""
    with g.at(x, y, rot=rot):
        w = h * .30
        p = smooth_path([(0, 0), (-w * .62, -h * .38), (-w, -h * .74), (-w * .62, -h * .96), (0, -h * 1.02), (w * .62, -h * .96), (w, -h * .74), (w * .62, -h * .38)], True)
        g.path(p, c)
        with g.clip(p):
            if kind == 0:
                g.poly([(0, -h * 1.1), (w * 1.2, -h * 1.1), (w * 1.2, 0), (0, 0)], c2, outline=False, shade_k=.14)
            elif kind == 1:
                for i in range(5):
                    g.poly([(-w * 1.2, -h * (.1 + i * .24)), (0, -h * (.22 + i * .24)), (w * 1.2, -h * (.1 + i * .24)), (w * 1.2, -h * (.0 + i * .24)), (0, -h * (.12 + i * .24)), (-w * 1.2, -h * (.0 + i * .24))], c2, outline=False, shade_k=0)
            elif kind == 2:
                for q in (.34, .78):
                    g.poly([(-w * 1.2, -h * (q + .20)), (w * 1.2, -h * (q - .12)), (w * 1.2, -h * (q + .03)), (-w * 1.2, -h * (q + .35))], c2, outline=False, shade_k=0)
            else:
                for u, v in ((-.42, .80), (.42, .80), (0, .62), (0, .92), (-.30, .46), (.30, .46), (0, .28)):
                    g.c.drawCircle(u * w, -h * v, h * .035, g.paint(c2))
        g.c.drawPath(p, g.stroke_paint(INK, 4))
        g.c.drawPath(p, g.stroke_paint(shade(c, .3), 1.6, .6))


def tiles(g, x0, x1, y, c, n, r=14.):
    """Hàng đầu ngói tròn dưới mái."""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n
        g.ellipse(x, y, r * .62, r * .62, c, width=2.8)


def blocks(g, p, x0, x1, y0, y1, c, key, bh=62., bw=128.):
    """Mạch đá xây trong lòng đường p."""
    rnd = random.Random(f'đá{key}')
    with g.clip(p):
        y, row = y1, 0
        while y > y0:
            x = x0 - (row % 2) * bw * .5
            while x < x1:
                w = bw * rnd.uniform(.86, 1.14)
                g.c.drawRoundRect(rect_(x + 3, y - bh + 3, w - 6, bh - 6), 7, 7, g.paint(shade(c, rnd.uniform(-.13, .11)), 1))
                x += w
            y -= bh
            row += 1


# ---- [dựng tiền cảnh]
@asset('HC-WPN-074', 'Bó giáo dựa hiên phủ áo khoác, đạo cụ nền', era='MED', basis=BASIS + 'giáo cán dài và áo khoác lông của lính đi xa, hiên nhà gỗ Thăng Long, thế kỷ XIII', tags=('tien_canh',), w=690, h=575)
def porch_spears(g):
    shadow(g, -320, 330, 6, 34)
    for i, (w, y) in enumerate(((640, 0), (560, -30))):       # hai bậc thềm
        g.rect(-w / 2, y - 30, w, 34, shade(STONE, -.05 + i * .1), r=4)
    plank(g, -262, -84, 524, 24, WOOD2, 'sàn')
    for x in (-214, 206):               # cột hiên
        g.rect(x - 26, -98, 52, 16, STONE, r=4)
        g.rect(x - 19, -470, 38, 374, '#7d4a34', r=5)
        g.line([(x - 9, -460), (x - 9, -104)], 2, '#4f2c1f', .5)
    g.rect(-270, -476, 540, 26, WOOD2, r=3)
    g.path(smooth_path([(-250, -556), (250, -556), (292, -508), (338, -478), (300, -470), (0, -462), (-300, -470), (-338, -478), (-292, -508)], True), '#6c5548')
    for i in range(12):
        x = -264 + i * 48
        g.line([(x * .92, -550), (x * 1.06, -478)], 3, shade('#6c5548', -.35), .7)
    tiles(g, -306, 306, -472, '#8a6c58', 15)
    for x, rot, L in ((-88, 17, 420), (-56, 12, 398), (-24, 9, 428), (12, 5, 404), (44, 1, 416)):
        spear(g, x + 30, -84, L * .74, rot, shade(ASH, -.12 + (x % 3) * .06), tassel=RED if L > 418 else None)
    rope(g, [(18, -292), (50, -284), (82, -290)], 7)
    # áo khoác lông trùm lên bó giáo như người ngồi ngủ
    cloth(g, [(30, -262), (72, -262), (112, -238), (128, -170), (106, -166), (98, -196), (98, -122), (40, -114), (-30, -122), (-22, -196), (-38, -164), (-58, -172), (-28, -238)], '#7c6a55',
          [[(18, -246), (4, -190), (6, -126)], [(58, -246), (62, -180), (58, -124)]])
    for i in range(9):                  # viền lông: gấu áo, cổ áo, hai cửa tay
        g.ellipse(-28 + 126 * i / 8, -119 - 3 * math.sin(i * 2), 11, 9, '#cbb898', width=2.6, shade_k=0)
    for i in range(6):
        g.ellipse(16 + i * 13, -264 + abs(i - 2.5) * 3, 11, 9, '#cbb898', width=2.6, shade_k=0)
    for x, a in ((-48, -28), (117, 12)):
        for q in (-8, 6):
            u, v = turn(q, 0, a)
            g.ellipse(x + u, -166 + v, 9, 8, '#cbb898', width=2.6, shade_k=0)
    g.ellipse(150, -88, 30, 9, '#5a4a3c', width=3)                              # bát cơm úp cạnh chân cột
    g.path(smooth_path([(124, -90), (132, -112), (150, -117), (168, -112), (176, -90), (150, -86)], True), '#d8d2bf', width=3.2)
    g.rect(142, -122, 16, 8, '#d8d2bf', r=2, width=2.6)


@asset('HC-WPN-075', 'Giáo lính dựng trước cổng chùa, bóng nền', era='MED', basis=BASIS + 'giáo cán dài dựng nghỉ ở cổng chùa ven biển, Nhật Bản, thế kỷ XIV; bóng nền', tags=('tien_canh',), w=1240, h=720)
def temple_gate(g):
    c, c2, c3 = '#6e5a50', '#4c3d38', '#8d7666'
    shadow(g, -480, 480, 6, 34)
    F = lambda pts, col, s=False: flat(g, pts, col, s)
    F([(-470, 6), (-440, -34), (440, -34), (470, 6)], c3)
    # hàng rào tường vữa hai bên
    for s in (-1, 1):
        F([(s * 340, -34), (s * 600, -34), (s * 600, -168), (s * 340, -168)], c3)
        F([(s * 330, -160), (s * 616, -160), (s * 600, -196), (s * 340, -196)], c)
    for x in (-300, -110, 110, 300):    # bốn cột lớn
        g.c.drawRect(rect_(x - 20, -452, 40, 420), g.paint(c2))
        g.c.drawRect(rect_(x - 28, -48, 56, 16), g.paint(c))
    g.c.drawRect(rect_(-344, -398, 688, 26), g.paint(c2))
    g.c.drawRect(rect_(-330, -330, 660, 16), g.paint(c2))
    for s in (-1, 1):                   # cánh cổng khép hờ
        F([(s * 24, -34), (s * 100, -34), (s * 100, -314), (s * 24, -320)], c)
        for i in range(4):
            g.c.drawCircle(s * 62, -90 - i * 62, 6, g.paint(c2))
    for x in range(-280, 281, 80):      # đấu củng
        F([(x - 26, -452), (x + 26, -452), (x + 12, -424), (x - 12, -424)], c2)
    # mái cong hai lớp
    p = skia.Path()
    p.moveTo(-586, -486)
    p.quadTo(-420, -470, -352, -560)
    p.quadTo(-300, -640, -270, -690)
    p.lineTo(270, -690)
    p.quadTo(300, -640, 352, -560)
    p.quadTo(420, -470, 586, -486)
    p.quadTo(480, -430, 400, -436)
    p.lineTo(-400, -436)
    p.quadTo(-480, -430, -586, -486)
    p.close()
    g.c.drawPath(p, g.paint(c2))
    for i in range(-9, 10):
        g.line([(i * 28, -684), (i * 42, -444)], 2.6, c, .55)
    F([(-292, -684), (-300, -712), (-270, -704), (270, -704), (300, -712), (292, -684)], c2)
    # chín ngọn giáo dựa thành hàng, ngọn thứ chín đổ chệch
    for i in range(8):
        spear(g, -452 + i * 23, -26, 372 + (i * 29 % 41), 9 + (i % 3) * 1.4, '#3a2e2b', '#3a2e2b', 8, ink=False)
    spear(g, -196, -10, 372, 38, '#3a2e2b', '#3a2e2b', 8, ink=False)
    for x, r in ((250, 34), (318, 28)):         # thừng cuộn
        for k in (1., .72, .44):
            g.c.drawOval(rect_(x - r * k, -20 - r * .52 * k - 8, r * 2 * k, r * 1.04 * k), g.stroke_paint('#a98f6c', 7))
    F([(392, -30), (400, -86), (424, -112), (448, -86), (456, -30)], '#3a2e2b', True)        # chổi quét lá và đống lá
    g.line([(500, -26), (470, -210)], 7, '#3a2e2b')
    F([(484, -22), (490, -74), (504, -78), (522, -24)], '#3a2e2b')
    for i in range(9):
        g.c.drawOval(rect_(372 + i * 19, -30 + (i * 7 % 9), 15, 7), g.paint('#b0793f', .9))


@asset('HC-WPN-077', 'Khung cổng thành, song gỗ kéo lưng chừng có chim câu làm tổ', era='MED', basis=BASIS + 'cổng thị trấn có tường và lưới song gỗ, miền nam nước Anh, thế kỷ XIV; ghép khái quát', tags=('tien_canh', 'khung'), w=1080, h=920)
def town_gate(g):
    shadow(g, -520, 520, 6, 36)
    p = line_path([(-510, 0), (-510, -760), (510, -760), (510, 0)])
    hole = skia.Path()
    hole.moveTo(-250, 2)
    hole.lineTo(-250, -430)
    hole.quadTo(-236, -600, 0, -676)
    hole.quadTo(236, -600, 250, -430)
    hole.lineTo(250, 2)
    hole.close()
    wall = skia.Path()
    wall.addPath(p)
    wall.addPath(hole)
    wall.setFillType(skia.PathFillType.kEvenOdd)
    # song gỗ, dừng lưng chừng
    with g.clip(hole):
        for x in range(-204, 205, 68):
            g.rect(x - 10, -700, 20, 372, WOOD2, r=2, width=3.4)
            g.poly([(x - 10, -330), (x + 10, -330), (x, -292)], IRON, width=3.2)
        for y in (-620, -540, -460, -380):
            g.rect(-260, y, 520, 19, shade(WOOD2, .1), r=2, width=3.4)
            for x in range(-204, 205, 68):
                g.c.drawCircle(x, y + 9.5, 3.4, g.paint(INK))
    g.path(wall, '#8d8779', shade_k=0)
    blocks(g, wall, -510, 510, -760, 0, '#a59e8f', '077')
    n = 11                              # vòm đá nêm
    m = skia.PathMeasure(hole, False)
    L0, L1 = 432, m.getLength() - 432 - 502
    for i in range(n):
        d = L0 + (L1 - L0) * (i + .5) / n
        q, tan = m.getPosTan(d)
        with g.at(q.x(), q.y(), rot=math.degrees(math.atan2(tan.y(), tan.x()))):
            g.rect(-(L1 - L0) / n / 2, -44, (L1 - L0) / n, 46, shade('#b8b09f', (-.08, .04, -.02)[i % 3]), r=4, width=3.4)
    g.poly([(-26, -664), (-36, -732), (36, -732), (26, -664), (0, -678)], '#c2baa8')
    g.c.drawPath(hole, g.stroke_paint(INK, 4.4))
    g.c.drawPath(p, g.stroke_paint(INK, 4))
    for i in range(6):                  # lỗ châu mai trên đầu tường
        x = -510 + i * 184
        g.rect(x, -872, 100, 116, '#a59e8f', r=3)
        g.rect(x - 5, -888, 110, 20, '#b8b09f', r=3)
    for x in (-384, 384):               # khe cửa hẹp có rêu
        g.rect(x - 11, -560, 22, 128, '#37312c', r=8)
        for i in range(4):
            leaf(g, x - 26 + i * 17, -428, -40 + i * 27, .9, '#7c8a4b')
    with g.at(68, -398):                # tổ chim câu trên thanh ngang
        for i in range(9):
            g.line([(-46 + i * 9, 14 - (i % 3) * 6), (-22 + i * 9, 6 + (i % 2) * 10)], 5, INK)
            g.line([(-46 + i * 9, 14 - (i % 3) * 6), (-22 + i * 9, 6 + (i % 2) * 10)], 2.6, '#c9a867')
        bird(g, 6, 0, 1.5, '#b9bcc4', '#e4e2dc', -1)
    bird(g, -140, -462, 1.4, '#9aa0aa', '#d8d5ce', 1)
    with g.at(-330, 4):                 # cọc đá và rổ trứng ai để quên phiên chợ
        shadow(g, -60, 70, 4, 14)
        g.path(smooth_path([(-34, 2), (-32, -78), (-18, -98), (18, -98), (32, -78), (34, 2)], False), '#b8b09f')
        for u, v in ((-17, -120), (0, -126), (17, -120), (-8, -114), (9, -114)):
            g.ellipse(u, v, 9.5, 12, '#f0e4cc', width=2.8)
        g.path(smooth_path([(-34, -118), (34, -118), (25, -96), (-25, -96)], True), '#b98d52')
        cord(g, [(-30, -118), (-18, -152), (18, -152), (30, -118)], 5, '#8d6535')


@asset('HC-WPN-078', 'Giàn ném đá bỏ không, trẻ con mắc xích đu vào cần', era='MED', basis=BASIS + 'giàn gỗ lớn vây thành, nói chung châu Âu và Tây Á, thế kỷ XIII–XIV; chỉ còn khung, không dây ném, không cơ cấu', tags=('tien_canh', 'khung'), w=1060, h=760)
def swing_engine(g):
    soil(g, -500, 500, 14, '#7a6a4b', '078')
    beam(g, -300, -14, 260, -14, 34, WOOD2, 'đế', 1)
    for s in (-1, 1):                   # hai chân chữ A phía sau
        beam(g, s * 190 - 20, -20, s * 26 - 20, -470, 26, shade(WOOD2, -.12), f'sau{s}')
    beam(g, -350, -196, 420, -664, 36, shade(WOOD, -.04), 'cần')               # cần nghiêng, đứng im
    for t in (.12, .3, .62, .82):
        x, y = -350 + 770 * t, -196 - 468 * t
        with g.at(x, y, rot=-31):
            for i in (-8, 2, 12):
                g.rect(i - 5, -21, 9, 42, '#b79a63', r=2, width=2.4)
    for s in (-1, 1):
        beam(g, s * 200, -8, s * 22, -486, 30, WOOD, f'trước{s}', 1)
    beam(g, -126, -200, 126, -200, 22, WOOD2, 'giằng', 1)
    g.ellipse(-6, -414, 26, 26, WOOD2)
    g.ellipse(-6, -414, 9, 9, shade(WOOD2, -.4), width=3, shade_k=0)
    with g.at(-330, -190):              # sọt đá: giờ chỉ còn cỏ
        g.poly([(-58, 0), (44, 0), (32, 104), (-46, 104)], shade(WOOD2, .06))
        for q in (30, 66):
            g.line([(-54 + q * .08, q), (40 - q * .08, q)], 3, INK, .6)
        for i in range(6):
            leaf(g, -46 + i * 17, 2, -34 + i * 13, 1.2, '#8a9a50')
    a = 9 * math.sin(g.t * 1.5)         # xích đu
    with g.at(330, -608, rot=a):
        rope(g, [(-34, 2), (-35, 230), (-36, 474)], 6)
        rope(g, [(34, -26), (35, 230), (36, 474)], 6)
        plank(g, -56, 470, 112, 16, '#c98f4e', 'xíchđu')
        g.path(smooth_path([(-20, 470), (-26, 446), (-4, 436), (20, 446), (24, 470)], True), RED, width=3)
    for x, k in ((-420, 'a'), (-60, 'b'), (180, 'c'), (452, 'd')):
        tuft(g, x, 8, 9, 66, key=k)
    for x, h in ((262, 44), (288, 34), (-230, 40), (-206, 30)):
        bloom(g, x, 8, h, 6, size=10)


@asset('HC-WPN-079', 'Lều che nắng dựng từ lao và khiên da, bầu nước treo giữa', era='MED', basis=BASIS + 'lao dài và khiên da lớn của người dẫn đoàn buôn, Sahara, thế kỷ XIV', tags=('tien_canh',), w=980, h=480)
def spear_tent(g):
    sand = '#d3b27a'
    shadow(g, -430, 430, 8, 40)
    g.path(smooth_path([(-480, 8), (-360, -14), (-120, -22), (160, -16), (380, -20), (480, 8), (0, 18)], True), sand, outline=False, shade_k=.1)
    for x0, x1 in ((-330, -190), (-60, -200), (60, 196), (330, 190)):           # bốn chùm lao chéo
        d = math.dist((x0, 0), (x1, -372))
        spear(g, x0, 6, d + 34, math.degrees(math.atan2(x1 - x0, 372)), ASH, w=10, tassel='#8d3f36')
    w = 7 * math.sin(g.t * .9)
    cloth(g, [(-196, -376), (-90, -330 + w * .4), (0, -318 + w * .6), (90, -330 + w * .4), (196, -376), (300, -262 + w * .3), (424, -132 + w), (380, -128 + w), (280, -196), (150, -238 + w * .3), (0, -232 + w * .5), (-150, -238 + w * .3), (-280, -196), (-380, -128 + w), (-424, -132 + w), (-300, -262 + w * .3)], INDIGO,
          [[(-190, -362), (-250, -262), (-370, -146)], [(-120, -330), (-130, -286), (-140, -246)], [(0, -312), (2, -276), (0, -240)], [(120, -330), (130, -286), (140, -246)], [(190, -362), (250, -262), (370, -146)]])
    for q in (-1, 1):                   # dây neo mép vải, buộc vào đá
        cord(g, [(q * 404, -132 + w), (q * 446, -60), (q * 466, -8)], 4, '#cbb787')
        g.path(smooth_path([(q * 466 - 26, 6), (q * 466 - 18, -18), (q * 466 + 8, -24), (q * 466 + 25, -8), (q * 466 + 24, 8)], True), '#9a8a72')
    for x, r, c in ((-262, -7, '#c7a377'), (258, 8, '#d6bd94')):                # khiên da lớn dựng làm vách
        with g.at(x, 6, rot=r):
            g.path(smooth_path([(-66, -10), (-78, -90), (-64, -186), (0, -214), (64, -186), (78, -90), (66, -10), (0, 2)], True), c)
            g.c.drawPath(smooth_path([(-54, -18), (-64, -90), (-52, -176), (0, -200), (52, -176), (64, -90), (54, -18), (0, -8)], True), g.stroke_paint(shade(c, -.4), 3, .8))
            for u, v in ((0, -56), (0, -152), (-34, -104), (34, -104)):
                g.ellipse(u, v, 7, 7, RED, width=2.6, shade_k=0)
            g.line([(0, -56), (34, -104), (0, -152), (-34, -104), (0, -56)], 3, RED)
    a = 3 * math.sin(g.t * 1.1)         # bầu da nước
    with g.at(0, -236 + w * .5, rot=a):
        cord(g, [(0, 0), (-16, 26), (-28, 44)], 4)
        cord(g, [(0, 0), (16, 26), (28, 44)], 4)
        g.path(smooth_path([(-32, 40), (-50, 78), (-40, 122), (0, 138), (40, 122), (50, 78), (32, 40), (0, 54)], True), '#7d5236')
        g.curve([(-26, 74), (-22, 104), (-6, 122)], 4, '#b08358', .8)
        k = (g.t * .55) % 1
        g.ellipse(4, 142 + 78 * k * k, 4.5, 6.5, '#9cc3d2', width=2, shade_k=0)
    g.path(smooth_path([(-34, -18), (34, -18), (22, 6), (-22, 6)], True), '#c98f4e')                   # nắp bầu hứng giọt
    g.ellipse(0, -18, 34, 7, '#8fb6c6', width=3, shade_k=0)
    cloth(g, [(-150, -2), (-140, -22), (-64, -24), (-54, -4), (-60, 10), (-144, 10)], '#b5533f')       # chiếu gấp
    cloth(g, [(62, 10), (58, -8), (120, -20), (160, -10), (158, 10)], '#c99a3f')


@asset('HC-WPN-080', 'Bốn khiên hạnh nhân bên rào cọc nhọn, len nhuộm phơi vắt ngang', era='MED', basis=BASIS + 'khiên gỗ hình hạnh nhân và rào cọc quanh phố gỗ, Novgorod, thế kỷ XII–XIII; hoa văn hình học trơn', tags=('tien_canh',), w=1120, h=410)
def palisade(g):
    soil(g, -540, 540, 14, '#6e5d47', '080')
    for i in range(17):
        x = -512 + i * 64
        h = 300 + (i * 43 % 47)
        with g.at(x, 4, rot=(i * 7 % 5 - 2) * .6):
            g.poly([(-30, 0), (-30, -h + 40), (0, -h), (30, -h + 40), (30, 0)], shade('#80674b', (.06, -.08, .0, .1, -.04)[i % 5]))
            g.line([(-14, -10), (-12, -h + 60)], 2.2, '#4a3826', .55)
            g.line([(10, -40), (9, -h + 90)], 2.2, '#4a3826', .5)
    for y in (-236, -92):
        beam(g, -536, y, 536, y + 5, 20, WOOD2, f'gi{y}', 1)
    for i, (x, r, c, c2, k) in enumerate(((-354, -5, '#b5533f', '#e3d3a8', 0), (-118, 4, '#4c6b78', '#e3d3a8', 1), (124, -3, '#d6b25c', '#7a3a2c', 2), (360, 6, '#e3d3a8', '#4c6b78', 3))):
        shadow(g, x - 62, x + 70, 6, 16)
        kite(g, x, 8, 252, c, c2, k, r)
    pts = [(-540, -300), (-300, -268), (-60, -292), (180, -266), (420, -290), (540, -306)]
    cord(g, pts, 4, '#d8c9a4')
    m = skia.PathMeasure(smooth_path(pts), False)
    for i, c in enumerate(('#a8432f', '#3f6a7a', '#c99a3f', '#7a8a4a', '#a8432f', '#e6dcc4', '#3f6a7a')):         # con len
        q, _ = m.getPosTan(m.getLength() * (.09 + i * .137))
        a = 3 * math.sin(g.t * 1.2 + i)
        with g.at(q.x(), q.y(), rot=a):
            g.path(smooth_path([(-9, -5), (-21, 34), (-19, 82), (0, 96), (19, 82), (21, 34), (9, -5)], True), c, width=3.4)
            for u in (-9, 0, 9):
                g.curve([(u * .5, 4), (u * 1.2, 42), (u * .9, 86)], 2.4, shade(c, -.35), .7)
            g.rect(-13, 16, 26, 9, '#e6dcc4', r=3, width=2.4, shade_k=0)
    bird(g, -256, -324, 1.1)
    for x, k in ((-470, 'a'), (6, 'b'), (246, 'c'), (500, 'd')):
        tuft(g, x, 8, 7, 48, key=k)


@asset('HC-WPN-081', 'Thuyền gỗ kéo lên bến, khiên tròn xếp mạn, lưới cá phơi cột buồm', era='MED', basis=BASIS + 'thuyền sông ghép ván chồng mí và khiên tròn gỗ, sông Volkhov, thế kỷ XI–XII', tags=('tien_canh', 'khung'), w=1360, h=640)
def beached_boat(g):
    soil(g, -640, 640, 18, '#7d6e55', '081')
    for x in (-330, -110, 110, 330):    # con lăn gỗ dưới sống thuyền
        g.ellipse(x, -14, 20, 20, ASH)
        g.ellipse(x, -14, 8, 8, shade(ASH, -.3), width=2.4, shade_k=0)
    beam(g, 26, -140, 26, -600, 24, WOOD, 'cột')
    beam(g, -200, -548, 240, -566, 16, WOOD2, 'xà buồm')
    a = 6 * math.sin(g.t * .8)          # lưới phơi
    net = smooth_path([(-190, -550), (-60, -540), (120, -552), (232, -562), (330 + a, -330), (250 + a, -222), (120, -260), (0, -212), (-120, -250), (-262 + a, -220), (-296 + a, -330)], True)
    g.c.drawPath(net, g.paint('#cbb787', .20))
    with g.clip(net):
        for i in range(-12, 24):
            g.line([(-420 + i * 34, -600), (-140 + i * 34, -190)], 2.4, '#5f4c38', .85)
            g.line([(140 + i * 34 - 280, -600), (-140 + i * 34 - 280, -190)], 2.4, '#5f4c38', .85)
    g.c.drawPath(net, g.stroke_paint(INK, 5))
    g.c.drawPath(net, g.stroke_paint('#cbb787', 2.4))
    for x, y in ((-262, -222), (-120, -250), (0, -214), (120, -260), (250, -224)):      # phao gỗ
        g.ellipse(x + a * .8, y, 13, 9, '#c98f4e', width=2.8)
    hull = skia.Path()
    hull.moveTo(-560, -296)
    hull.quadTo(-540, -196, -430, -158)
    hull.quadTo(0, -120, 430, -158)
    hull.quadTo(540, -196, 566, -290)
    hull.quadTo(560, -130, 420, -62)
    hull.quadTo(0, -10, -420, -62)
    hull.quadTo(-556, -130, -560, -296)
    hull.close()
    g.path(hull, '#8a5f3e')
    with g.clip(hull):
        for k in (.3, .58, .84):
            g.curve([(-570, -290 + 150 * k), (-430, -158 + 98 * k), (0, -134 + 118 * k), (430, -158 + 98 * k), (570, -290 + 150 * k)], 3.6, '#4e3422', .8)
        for i in range(24):
            x = -500 + i * 43
            g.c.drawCircle(x, -92 + (abs(x) / 500) ** 3 * -40, 2.8, g.paint(INK, .7))
    for x, y, s in ((-560, -296, -1), (566, -290, 1)):         # mũi và đuôi cuộn tròn
        g.path(smooth_path([(x, y + 20), (x + s * 4, y - 22), (x - s * 14, y - 48), (x - s * 40, y - 44), (x - s * 42, y - 20), (x - s * 22, y - 18), (x - s * 18, y + 6)], True), '#6d472c')
    for i, (c, c2, k) in enumerate((('#b5533f', '#e3d3a8', 0), ('#e3d3a8', '#3f5a7a', 1), ('#4c6b78', '#d6b25c', 2), ('#d6b25c', '#7a3a2c', 0), ('#a07c50', '#a07c50', 3), ('#b5533f', '#d6b25c', 1), ('#3f5a7a', '#e3d3a8', 2))):
        x = -348 + i * 116
        y = -134 - (abs(x) / 348) ** 2 * 22
        if i == 4:                      # một chỗ trống: mèo con ngồi thay khiên
            g.path(smooth_path([(x - 24, y - 6), (x - 26, y - 44), (x - 8, y - 66), (x + 14, y - 60), (x + 26, y - 30), (x + 24, y - 4)], True), '#d0803f', width=3.2)
            g.ellipse(x - 12, y - 74, 19, 17, '#d0803f', width=3.2)
            for q in (-24, -4):
                g.poly([(x + q - 5, y - 84), (x + q - 1, y - 102), (x + q + 7, y - 88)], '#d0803f', width=2.8, shade_k=0)
            for q in (-18, -6):
                g.c.drawCircle(x + q, y - 75, 2.2, g.paint(INK))
            g.curve([(x + 22, y - 10), (x + 46, y - 14), (x + 50, y - 40)], 9, INK)
            g.curve([(x + 22, y - 10), (x + 46, y - 14), (x + 50, y - 40)], 5, '#d0803f')
            continue
        disc(g, x, y, 50, c, c2, k, rot=(i * 37) % 60 - 20)
    beam(g, 470, 10, 560, -180, 14, ASH, 'mái')           # mái chèo dựa
    g.path(smooth_path([(548, -170), (576, -200), (598, -262), (582, -268), (556, -220)], True), ASH, width=3.4)
    tuft(g, -590, 8, 8, 60, key='a')


@asset('HC-WPN-082', 'Chóp bi đá xếp như cam bày chợ, một viên lăn ra làm ghế', era='MED', basis=BASIS + 'bi đá kê kéo khối đá xây thành và đạn đá tròn, Thanh Hóa, Đại Việt, cuối thế kỷ XIV', tags=('tien_canh',), w=700, h=400)
def stone_oranges(g):
    shadow(g, -330, 300, 6, 34)
    beam(g, -326, -10, 190, -10, 24, WOOD2, 'kê', 1)

    def ball(x, y, r, i):
        c = shade(STONE, (.05, -.08, .12, -.02)[i % 4])
        g.ellipse(x, y, r, r * .98, c)
        g.c.drawCircle(x - r * .3, y - r * .36, r * .34, g.paint(shade(c, .35), .55, r * .16))
        rnd = random.Random(f'bi{i}')
        for _ in range(5):
            a, d = rnd.uniform(0, 6.28), rnd.uniform(.2, .75) * r
            g.c.drawCircle(x + d * math.cos(a), y + d * math.sin(a), rnd.uniform(1.6, 3.4), g.paint(shade(c, -.4), .7))
    i = 0
    for row, n in enumerate((4, 3, 2, 1)):
        for k in range(n):
            ball(-68 + (k - (n - 1) / 2) * 92, -68 - row * 76, 47, i)
            i += 1
    for q in (-14, 0, 14):              # cành lá cắm chơi trên đỉnh như trái cam thật
        leaf(g, -68, -340, q * 3.2, 1.2, '#6f8f4a')
    with g.at(250, 4, scale=.9):                  # viên lăn ra: đệm rơm, nón lá đặt lên
        shadow(g, -66, 66, 2, 16)
        ball(0, -54, 57, 11)
        g.path(smooth_path([(-58, -96), (-30, -110), (30, -110), (58, -96), (40, -88), (-40, -88)], True), '#d3b468', width=3.2)
        g.path(smooth_path([(-56, -106), (-6, -158), (6, -158), (56, -106), (0, -98)], True), '#e2cb8e', width=3.4)
        for u in (-28, 0, 28):
            g.line([(0, -154), (u, -106)], 2, '#9a7f45', .7)
    for x, y, r in ((174, -2, 9), (192, 4, 7), (156, 5, 7), (206, -6, 6)):       # đám bi sỏi trẻ con
        g.ellipse(x, y, r, r, ('#c98f6a', '#8fa3a8', '#d6b25c', '#a86a5a')[int(r) % 4], width=2.4)
    g.c.drawOval(rect_(136, -12, 90, 24), g.stroke_paint('#5f4c38', 2.6, .7))


# ---- [giá trưng bày trong kho]
@asset('HC-WPN-073', 'Giá giáo và mộc lính canh công trường, bóng nền', era='MED', basis=BASIS + 'giáo cán dài và mộc gỗ của lính canh, công trường thành đá Thanh Hóa, Đại Việt, cuối thế kỷ XIV; bóng nền', tags=('gia_kho',), w=760, h=430)
def site_rack(g):
    c, c2, c3 = '#6f5a48', '#4b3b31', '#8f7762'
    shadow(g, -330, 340, 6, 28)
    F = lambda pts, col, sm=False: flat(g, pts, col, sm)
    for s in (-1, 1):                   # khung giá chữ A bằng tre
        g.line([(s * 236 - 30, 0), (s * 236, -276)], 13, c2)
        g.line([(s * 236 + 30, 0), (s * 236, -276)], 13, c2)
    g.line([(-262, -258), (262, -258)], 13, c2)
    g.line([(-250, -60), (250, -60)], 11, c2)
    for i, x in enumerate((-186, -124, -62, 0, 62, 124)):       # sáu ngọn giáo, một chỗ khuyết
        spear(g, x, -4, 344 + (i * 31 % 26), 1.6 * ((i % 3) - 1), c, c2, 8, ink=False)
    g.line([(186, -264), (186, -244), (194, -238)], 6, c2)
    for i, x in enumerate((-176, -58, 60)):     # ba tấm mộc chữ nhật bo tròn
        col = (c3, shade(c3, -.12), c3)[i]
        with g.at(x, 0, rot=(-3, 2, -2)[i]):
            F([(-50, 0), (-56, -90), (-46, -168), (0, -184), (46, -168), (56, -90), (50, 0)], col, True)
            g.c.drawPath(smooth_path([(-38, -14), (-43, -90), (-35, -152), (0, -166), (35, -152), (43, -90), (38, -14)], True), g.stroke_paint(c2, 4, .75))
            g.c.drawCircle(0, -92, 15, g.paint(c2, .85))
            for a in range(8):
                u, v = turn(0, -24, a * 45)
                g.c.drawCircle(u, v - 92, 3.4, g.paint(c2, .85))
    F([(150, 0), (162, -64), (214, -84), (262, -60), (272, 0)], c, True)        # viên bi đá và cái nón lá đội lên
    F([(132, -66), (206, -126), (220, -126), (292, -66), (212, -56)], c3)
    g.line([(-300, 0), (-338, -214)], 9, c)     # đòn gánh dựa cột, đôi quang
    for q in (-318, -352):
        g.line([(-338, -206), (q, -42)], 3, c)
    F([(-368, -44), (-302, -44), (-314, 0), (-356, 0)], c3)


@asset('HC-WPN-083', 'Giá cung dựng như khung đàn hạc, chim nhỏ đậu dây', era='MED', basis=BASIS + 'cung gỗ sừng cất trên giá, Tây Á, thế kỷ XIII; để không, chỉ là dáng cong', tags=('gia_kho',), w=680, h=430)
def bow_harp(g):
    shadow(g, -290, 290, 4, 24)
    plank(g, -300, -30, 600, 30, WOOD2, 'đế', 1)
    beam(g, -268, -20, -276, -344, 26, WOOD, 'trụ')
    beam(g, 262, -20, 268, -196, 26, WOOD, 'trụ2')
    crown = smooth_path([(-284, -336), (-200, -398), (-90, -372), (40, -296), (160, -248), (276, -196)], False)           # vai đàn cong
    g.c.drawPath(crown, g.stroke_paint(INK, 32))
    g.c.drawPath(crown, g.stroke_paint(shade(WOOD, .08), 24))
    g.curve([(-272, -342), (-196, -400), (-88, -376), (44, -300)], 4, shade(WOOD, .45), .6)
    g.path(smooth_path([(-300, -330), (-318, -356), (-300, -382), (-272, -376), (-268, -350), (-284, -342)], True), WOOD)
    m = skia.PathMeasure(crown, False)
    for i in range(5):                  # năm cây cung: một chiều cong rõ như chữ D, dây căng thẳng hai đầu, tay nắm quấn đậm
        q, _ = m.getPosTan(m.getLength() * (.155 + i * .163))
        x, y0, y1 = q.x() - 14, q.y() + 24, -34.
        h, b = y1 - y0, 74 - i * 5
        c = ('#a5622f', '#6f4129', '#c08a4c', '#7f3f2c', '#a5622f')[i]
        g.line([(x, y1 - 6), (x, y0 + 6)], 6, INK)
        g.line([(x, y1 - 6), (x, y0 + 6)], 3.2, '#f6ecd0')
        n = 22
        giua = [(x - 9 + (b + 9) * math.sin(math.pi * k / n) ** .72, y1 - h * k / n) for k in range(n + 1)]
        ngoai, trong = [], []
        for k, (u, v) in enumerate(giua):       # cánh cung dày ở giữa, thuôn về hai đầu
            d = 3.4 + 7.4 * math.sin(math.pi * k / n)
            (u0, v0), (u1, v1) = giua[max(0, k - 1)], giua[min(n, k + 1)]
            L = math.dist((u0, v0), (u1, v1)) or 1.
            nx, ny = -(v1 - v0) / L, (u1 - u0) / L
            ngoai.append((u + nx * d, v + ny * d))
            trong.append((u - nx * d, v - ny * d))
        g.path(smooth_path([*ngoai, *trong[::-1]], True), c, width=3.6)
        g.curve([(u + 1, v) for u, v in giua[4:9]], 2.6, shade(c, .5), .7)
        gx, gy = giua[n // 2]
        g.rect(gx - 13, gy - h * .085, 26, h * .17, RED if i % 2 else INDIGO, r=5)
        for k in (-1, 0, 1):
            g.line([(gx - 12, gy + k * h * .045 + 3), (gx + 12, gy + k * h * .045 - 3)], 2.6, '#efe0bd')
        for v in (y1 - 6, y0 + 6):      # núm giữ dây
            g.ellipse(x - 4, v, 7, 6, '#e8dcc0', width=2.8, shade_k=0)
    bird(g, -86, -388, 1.15, '#b0683c', '#ead9b8', 1)
    with g.at(228, -30):                # cuộn dây thay để dưới chân giá
        for k in (0, 1, 2):
            g.ellipse(4, -8 - k * 9, 24 - k * 3, 8, '#e3d3a8', width=2.6)


@asset('HC-WPN-084', 'Yên cương và áo ngựa trên giá gỗ, cây chổi làm đầu ngựa', era='MED', basis=BASIS + 'áo choàng ngựa và yên gỗ bọc da trên giá mộc, Tây Âu, thế kỷ XIV; hoa văn ô trơn, không gia huy', tags=('gia_kho',), w=700, h=460)
def broom_horse(g):
    shadow(g, -270, 250, 4, 26)
    for x in (-150, 150):               # chân giá
        for s in (-1, 1):
            beam(g, x, -250, x + s * 34, 4, 18, shade(WOOD2, .08 * s), f'chân{x}{s}')
    c, c2 = '#4c6b78', '#e3d3a8'
    w = 5 * math.sin(g.t * .9)
    beam(g, -196, -262, -262, -398, 16, ASH, 'cán chổi')            # chổi rơm buộc chúc xuống thành đầu ngựa
    g.path(smooth_path([(-246, -408), (-268, -424), (-292, -410), (-336, -360), (-368, -318), (-352, -296), (-318, -306), (-272, -340), (-250, -372)], True), '#d3b468')
    for i in range(6):
        g.curve([(-262 - i * 4, -404 + i * 8), (-306 - i * 3, -358 + i * 8), (-346 + i * 5, -314 + i * 3)], 2.6, '#8f7436', .75)
    rope(g, [(-286, -412), (-274, -390), (-256, -376)], 6, RED)
    for a, x in ((-26, -258), (8, -244)):
        leaf(g, x, -412, a, 1.0, '#8a5a3c', .8)                    # hai mảnh da làm tai
    cord(g, [(-330, -330), (-250, -262), (-150, -262), (-60, -306)], 5, LEATHER)
    drape = smooth_path([(-190, -286), (-60, -276), (70, -276), (190, -290), (218, -230), (222, -120), (226 + w, -44), (170, -52), (110 + w * .5, -42), (50, -52), (-10 + w * .5, -42), (-70, -52), (-130 + w * .5, -42), (-206 + w * .4, -46), (-214, -130), (-212, -230)], True)
    g.path(drape, c)
    with g.clip(drape):
        for i in range(9):              # hàng ô vuông gấu áo
            for j in range(2):
                if (i + j) % 2:
                    g.c.drawRect(rect_(-222 + i * 50, -112 + j * 34, 50, 34), g.paint(c2))
        g.line([(-230, -114), (240, -114)], 4, INK, .8)
        g.curve([(200, -280), (190, -190), (196, -60)], 5, shade(c, -.4), .6)
        for x in (-140, -20, 100):
            g.curve([(x, -270), (x - 8, -190), (x + 4, -120)], 3.4, shade(c, -.4), .6)
    g.c.drawPath(drape, g.stroke_paint(INK, 4))
    g.path(smooth_path([(-86, -278), (-104, -330), (-84, -350), (-62, -318), (-20, -300), (40, -302), (76, -326), (98, -366), (118, -346), (104, -286), (60, -262), (-50, -262)], True), '#8a4d30')     # yên
    g.path(smooth_path([(-30, -290), (36, -292), (50, -206), (34, -168), (-14, -168), (-32, -206)], True), '#a4623c')
    for x in (-18, 24):
        g.line([(x, -274), (x * .9, -190)], 2.4, '#5b3621', .8)
    cord(g, [(8, -180), (10, -140), (8, -104)], 6, LEATHER)
    g.curve([(-14, -74), (-10, -102), (8, -112), (26, -102), (30, -74)], 10, INK)
    g.curve([(-14, -74), (-10, -102), (8, -112), (26, -102), (30, -74)], 5, IRON)
    g.line([(-16, -73), (32, -73)], 11, INK)
    g.line([(-16, -73), (32, -73)], 6, IRON)
    for i in range(5):                  # đuôi bằng cây chổi đót thứ hai
        g.curve([(204, -262), (252 + i * 7, -236 + i * 5), (254 + i * 14 + w, -150 + i * 9)], 9, INK)
        g.curve([(204, -262), (252 + i * 7, -236 + i * 5), (254 + i * 14 + w, -150 + i * 9)], 5, '#c9a867')
    with g.at(-316, 4):                 # xô cà rốt cho con ngựa không có thật
        bucket(g, 0, 0, 66, 54, '#9a6b42', handle=False)
        for a, x in ((-20, -16), (4, 0), (26, 15)):
            with g.at(x, -50, rot=a):
                g.path(smooth_path([(-7, 6), (-8, -20), (0, -30), (8, -20), (7, 6)], True), '#e08a3a', width=2.6)
                for q in (-20, 0, 20):
                    leaf(g, 0, -28, q, .55, '#6f8f4a', .7)


@asset('HC-WPN-085', 'Bốn mũ trụ khác xứ trên cọc gỗ, chiếc cuối là cái nồi súp', era='MED', basis=BASIS + 'mũ trụ chóp nhọn, mũ vành rộng, mũ ghép mảnh từ Đông Âu, Tây Âu, Trung Á, thế kỷ XII–XIV', tags=('gia_kho',), w=760, h=330)
def four_helms(g):
    shadow(g, -340, 340, 4, 24)
    plank(g, -350, -34, 700, 34, WOOD2, 'kệ', 1)
    plank(g, -330, -48, 660, 16, WOOD, 'mặt')
    for i, x in enumerate((-258, -86, 86, 258)):
        g.rect(x - 11, -170, 22, 124, ASH, r=3)
        g.ellipse(x, -166, 32, 26, shade(ASH, .1))
        g.rect(x - 34, -56, 68, 12, shade(ASH, -.1), r=3)
    # 1. chóp nhọn có diềm lưới sắt
    x = -258
    mail = smooth_path([(x - 58, -186), (x + 58, -186), (x + 66, -130), (x + 58, -92), (x + 20, -84), (x - 20, -84), (x - 58, -92), (x - 66, -130)], True)
    g.path(mail, '#8b9098')
    with g.clip(mail):
        for j in range(8):
            for i in range(12):
                g.c.drawCircle(x - 66 + i * 12 + (j % 2) * 6, -184 + j * 13, 5, g.stroke_paint('#4d525a', 2, .8))
    g.c.drawPath(mail, g.stroke_paint(INK, 4))
    g.path(smooth_path([(x - 62, -180), (x - 54, -226), (x - 24, -268), (x - 5, -308), (x + 5, -308), (x + 24, -268), (x + 54, -226), (x + 62, -180), (x, -172)], True), '#a7acb3')
    g.curve([(x, -300), (x - 4, -240), (x, -176)], 3, '#5f656e', .7)
    g.rect(x - 64, -194, 128, 18, '#c99a3f', r=4, width=3.4)
    # 2. vành rộng, úp nghiêng như cái nón
    with g.at(-86, -176, rot=-7):
        g.path(smooth_path([(-50, -4), (-46, -46), (-22, -78), (18, -80), (46, -48), (52, -4)], True), '#8a8f97')
        g.path(smooth_path([(-104, 24), (-60, -8), (0, -16), (62, -8), (106, 24), (58, 14), (0, 10), (-58, 14)], True), '#a2a7ae')
        g.line([(0, -80), (0, -14)], 3, '#5f656e', .7)
        g.curve([(-30, -46), (-18, -62), (-4, -66)], 5, '#dfe2e6', .7)
    # 3. ghép mảnh, chòm lông đuôi ngựa
    x = 86
    a = 5 * math.sin(g.t * 1.3)
    for i in range(6):
        g.curve([(x, -262), (x + 8 + i * 4, -298 - i * 2), (x + 36 + i * 6 + a, -272 + i * 4), (x + 42 + i * 5 + a, -232 + i * 4)], 8, INK)
        g.curve([(x, -262), (x + 8 + i * 4, -298 - i * 2), (x + 36 + i * 6 + a, -272 + i * 4), (x + 42 + i * 5 + a, -232 + i * 4)], 4.4, '#8a3527')
    for j in range(3):                  # diềm vảy da che gáy
        for i in range(6):
            g.rect(x - 60 + i * 20, -174 + j * 26, 19, 30, shade('#8a5a3a', (-.1, .06)[(i + j) % 2]), r=5, width=2.8)
    g.path(smooth_path([(x - 62, -168), (x - 58, -212), (x - 34, -248), (x, -264), (x + 34, -248), (x + 58, -212), (x + 62, -168), (x, -162)], True), '#b98d52')
    for q in (-36, -12, 12, 36):
        g.curve([(x + q * .25, -258), (x + q * 1.05, -216), (x + q * 1.25, -168)], 3, '#6d4c27', .8)
    # 4. nồi súp úp ngược, còn cái môi vắt qua
    x = 258
    g.path(smooth_path([(x - 64, -170), (x - 70, -214), (x - 50, -252), (x, -264), (x + 50, -252), (x + 70, -214), (x + 64, -170), (x, -162)], True), '#4a4644')
    g.rect(x - 74, -180, 148, 18, '#5e5956', r=6)
    for q in (-1, 1):
        g.c.drawArc(rect_(x + q * 76 - 17, -232, 34, 38), 90 if q < 0 else -90, 180, False, g.stroke_paint(INK, 12))
        g.c.drawArc(rect_(x + q * 76 - 17, -232, 34, 38), 90 if q < 0 else -90, 180, False, g.stroke_paint('#5e5956', 6))
    g.curve([(x - 44, -212), (x - 34, -236), (x - 14, -246)], 5, '#a8a29d', .7)
    g.path(smooth_path([(x + 22, -166), (x + 32, -148), (x + 28, -128), (x + 18, -128), (x + 12, -146)], True), '#d9a03a', width=2.8, shade_k=0)       # vệt súp chảy
    beam(g, x - 104, -52, x - 60, -196, 8, '#c49a62', 'cán môi')
    g.ellipse(x - 106, -46, 20, 13, '#c49a62', rot=-20)


@asset('HC-WPN-086', 'Thảm treo gác ba thanh gươm cong ngủ trong bao', era='MED', basis=BASIS + 'gươm cong trong bao da và thảm dệt hình học, Tây Á và rìa Sahara, thế kỷ XIII–XIV', tags=('gia_kho',), w=560, h=470)
def carpet_swords(g):
    for s in (-1, 1):
        shadow(g, s * 226 - 52, s * 226 + 52, 4, 14)
        beam(g, s * 226, 4, s * 226, -430, 20, WOOD2, f'c{s}')
        g.poly([(s * 226 - 40, 4), (s * 226 - 12, -40), (s * 226 + 12, -40), (s * 226 + 40, 4)], WOOD2)
    beam(g, -262, -422, 262, -422, 20, WOOD, 'xà')
    w = 3 * math.sin(g.t * .8)
    rug = line_path([(-184, -424), (184, -424), (186 + w, -64), (-182 + w, -64)])
    g.path(rug, '#8f3b30', shade_k=.08)
    with g.clip(rug):
        for d, c in ((16, '#d9b56a'), (34, '#34506b'), (58, '#d9b56a')):
            g.c.drawRect(rect_(-184 + d + w * .5, -424 + d, 368 - 2 * d, 360 - 2 * d), g.stroke_paint(c, 9 if c != '#34506b' else 20))
        for j in range(4):              # hàng thoi lòng thảm
            for i in range(4):
                x, y = -94 + i * 63 + w * .5, -334 + j * 62
                g.poly([(x, y - 24), (x + 24, y), (x, y + 24), (x - 24, y)], ('#d9b56a', '#34506b')[(i + j) % 2], outline=False, shade_k=0)
                g.poly([(x, y - 11), (x + 11, y), (x, y + 11), (x - 11, y)], '#8f3b30', outline=False, shade_k=0)
    g.c.drawPath(rug, g.stroke_paint(INK, 4))
    for i in range(24):                 # tua thảm
        x = -176 + i * 15.4 + w
        g.line([(x, -62), (x + w * .4, -40)], 6, INK)
        g.line([(x, -62), (x + w * .4, -42)], 3, '#e9dcb8')
    for k, (y, c, t) in enumerate(((-318, '#4a3326', '#d9b56a'), (-226, '#2f5d5a', '#d8d2bf'), (-134, '#6b2f3c', '#d9b56a'))):
        f = 1 if k % 2 == 0 else -1
        with g.at(0, y):
            g.c.scale(f, 1)
            blade = smooth_path([(-112, -10), (-20, -20), (90, -10), (186, 28), (232, 66), (214, 70), (160, 48), (70, 18), (-20, 6), (-110, 12)], True)          # bao cong
            g.path(blade, c)
            for x, yy, a in ((-60, -4, -3), (60, 0, 10), (150, 28, 25)):
                with g.at(x, yy, rot=a):
                    g.rect(-9, -17, 18, 34, t, r=3, width=2.8, shade_k=0)
            g.line([(-116, -30), (-116, 32)], 14, INK)
            g.line([(-116, -30), (-116, 32)], 8, t)
            g.path(smooth_path([(-124, -9), (-176, -10), (-208, -22), (-222, -8), (-206, 8), (-172, 10), (-124, 10)], True), '#d8c6a0')
            cord(g, [(-60, 14), (-40, 38), (10, 40), (54, 18)], 4, '#b98d52')
            g.path(smooth_path([(-14, 38), (-20, 62), (-6, 66), (2, 40)], True), t, width=2.6, shade_k=0)


@asset('HC-WPN-087', 'Rương mở nắp: áo lưới sắt gấp như chăn, mèo ngủ trên', era='MED', basis=BASIS + 'áo lưới sắt cất rương gỗ nẹp đai, Âu châu, thế kỷ XIII–XIV', tags=('gia_kho',), w=600, h=366)
def cat_chest(g):
    shadow(g, -240, 250, 4, 28)
    g.path(smooth_path([(-214, -176), (-218, -300), (-190, -338), (0, -350), (190, -338), (218, -300), (214, -176)], False), shade(WOOD2, -.12))              # nắp dựng sau
    g.poly([(-190, -180), (-192, -292), (-170, -316), (170, -316), (192, -292), (190, -180)], shade(WOOD2, .12))
    for x in (-110, 110):
        g.line([(x, -314), (x, -182)], 14, INK, cap='butt')
        g.line([(x, -314), (x, -182)], 8, IRON, cap='butt')
    mail = smooth_path([(-184, -150), (-176, -196), (-120, -214), (0, -208), (120, -216), (180, -194), (186, -146), (150, -88), (60, -96), (-20, -84), (-80, -92), (-130, -140)], True)
    g.path(mail, '#8b9098')
    with g.clip(mail):
        for j in range(12):
            for i in range(32):
                g.c.drawCircle(-190 + i * 12.4 + (j % 2) * 6.2, -212 + j * 12, 5.2, g.stroke_paint('#4d525a', 2, .85))
        g.curve([(-180, -172), (-60, -184), (70, -178), (182, -172)], 6, '#3f444c', .8)
        g.curve([(-176, -188), (-60, -200), (70, -194), (176, -190)], 4, '#d2d6db', .7)
    g.c.drawPath(mail, g.stroke_paint(INK, 4))
    # mèo cuộn tròn
    b = 2.4 * math.sin(g.t * 1.6)
    g.path(smooth_path([(-92, -202), (-104, -236), (-74, -268 - b), (-10, -284 - b), (56, -270 - b), (86, -236), (76, -204), (0, -196)], True), '#c98a4a')
    for x in (-34, -6, 24):
        g.curve([(x, -280 - b), (x + 8, -262 - b), (x + 6, -244)], 5, '#8f5a2c', .8)
    g.path(smooth_path([(-94, -204), (-112, -224), (-104, -250), (-78, -258), (-52, -248), (-44, -224), (-58, -204)], True), '#d59a5a')
    for x in (-100, -64):
        g.poly([(x - 9, -246), (x - 4 + (x + 82) * .1, -274), (x + 12, -252)], '#d59a5a', width=3, shade_k=0)
    for x in (-92, -66):
        g.curve([(x - 7, -230), (x, -226), (x + 7, -230)], 2.8, INK)
    g.poly([(-82, -222), (-75, -222), (-78.5, -217)], '#8a3f3a', width=1.6, shade_k=0)
    g.curve([(80, -214), (40, -198), (-20, -196), (-44, -206)], 17, INK)
    g.curve([(80, -214), (40, -198), (-20, -196), (-44, -206)], 11, '#c98a4a')
    g.path(line_path([(-212, -128), (212, -128), (204, 0), (-204, 0)]), WOOD)
    for y in (-88, -44):
        g.line([(-208, y), (208, y)], 3, shade(WOOD, -.5), .8)
    # vạt áo lưới rủ qua mép rương
    flap = smooth_path([(-20, -160), (120, -160), (126, -110), (112, -74), (84, -86), (60, -66), (34, -84), (6, -70), (-14, -106)], True)
    g.path(flap, '#8b9098')
    with g.clip(flap):
        for j in range(9):
            for i in range(13):
                g.c.drawCircle(-22 + i * 12.4 + (j % 2) * 6.2, -160 + j * 12, 5.2, g.stroke_paint('#4d525a', 2, .85))
    g.c.drawPath(flap, g.stroke_paint(INK, 4))
    for x in (-150, 160):
        g.rect(x - 9, -132, 18, 134, IRON, r=2, width=3.4)
        for y in (-112, -66, -18):
            g.c.drawCircle(x, y, 3.2, g.paint(INK))
    with g.at(-262, 4):                 # quả cầu len lăn ra
        g.ellipse(0, -21, 22, 21, RED)
        for a in (-30, 20, 70):
            with g.at(0, -21, rot=a):
                g.curve([(-19, 0), (0, -9), (19, 0)], 2.4, shade(RED, -.4), .8)
        g.curve([(18, -8), (44, 2), (70, -6), (58, 4)], 3, RED)


# ---- [bóng xa ở chân trời]
@asset('HC-WPN-076', 'Cờ hiệu và giáo lính xa trên đường chân trời, chỉ trong hồi một', era='MED', basis=BASIS + 'cờ đuôi nheo trơn và giáo dài của một đoàn quân ở xa, Con đường tơ lụa, thế kỷ XI; bóng xa', tags=('bong_xa',), w=1620, h=430)
def far_banners(g):
    red, red2, dust = '#8a4a3c', '#5e2f2a', '#c08a6a'
    for i in range(9):                  # màn bụi sau
        k = 14 * math.sin(g.t * .4 + i)
        w, h = 280, 116 + (i * 23 % 50)
        g.c.drawOval(rect_(-640 + i * 160 + k - w / 2, -84 - (i * 37 % 40) - h / 2, w, h), g.paint(dust, .34, 24))
    ridge(g, -800, 800, [(-600, -34), (-300, -58), (0, -40), (300, -62), (620, -30)], dust, 16)
    rnd = random.Random('quân xa')
    for i in range(58):                 # rừng giáo, cao thấp theo đội
        x = -640 + i * 22.4
        e = math.sin(math.pi * (i + .5) / 58)
        h = 92 + 118 * e ** .7 + rnd.uniform(-20, 20)
        r = rnd.uniform(-5, 5) + 2 * math.sin(g.t * 1.1 + i)
        with g.at(x, -34, rot=r):
            g.line([(0, 0), (0, -h)], 3.4, red)
            flat(g, [(-4.5, -h), (0, -h - 20), (4.5, -h)], red, False)
    for i, (x, h, s) in enumerate(((-470, 262, .86), (-250, 330, 1.), (-20, 372, 1.14), (230, 318, 1.), (450, 258, .84))):         # năm lá cờ trơn
        with g.at(x, -30, rot=1.2 * math.sin(g.t * .7 + i)):
            g.line([(0, 0), (0, -h)], 7, red2)
            w = [9 * math.sin(g.t * 2.4 + i + q) for q in (0, 1.1, 2.2, 3.3)]
            L, H = 132 * s, 62 * s
            flat(g, [(0, -h + 4), (L * .35, -h + 2 + w[0]), (L * .7, -h + 10 + w[1]), (L, -h + 12 + w[2]), (L * .78, -h + H * .55 + w[2] * .8), (L * .96, -h + H + 6 + w[3]), (L * .62, -h + H * .94 + w[1]), (L * .3, -h + H + w[0]), (0, -h + H)], red2, False)
            g.c.drawCircle(0, -h, 6, g.paint(red2))
    ridge(g, -800, 800, [(-560, -20), (-240, -44), (40, -30), (330, -46), (600, -18)], red2, 18)
    for i in range(6):                  # bụi chân đoàn
        k = (i / 6 + g.t * .10) % 1
        g.c.drawOval(rect_(-690 + 1240 * k, -72, 200, 62), g.paint(dust, .5 * math.sin(math.pi * k), 14))


@asset('HC-WPN-088', 'Đàn voi trận về, bành trống, trẻ con chạy theo sau', era='MED', basis=BASIS + 'voi mang bành gỗ trong quân nhà Trần, Đại Việt, thế kỷ XIII; bóng xa', tags=('bong_xa',), w=1660, h=460)
def elephants_home(g):
    ridge(g, -790, 790, [(-620, -110), (-440, -170), (-240, -110), (0, -150), (260, -100), (480, -160), (680, -90)], FAR3)
    for x, h in ((-660, 210), (640, 230), (700, 180)):         # tre
        for q in range(5):              # cần tre uốn ngọn, lá rủ thành chùm
            d = (q - 2) * 34
            g.curve([(x + q * 7, 6), (x + q * 7 + d * .3, -h * .62), (x + d * 1.1, -h - 8 * (2 - abs(q - 2))), (x + d * 1.7, -h * .86)], 5.5, FAR3)
            for i in range(6):
                t = .52 + i * .1
                with g.at(x + q * 7 + d * (.2 + t * .7), -h * t, rot=(118 if (i + q) % 2 else 242) + 1.5 * math.sin(g.t + i + q)):
                    flat(g, [(0, 0), (-6, -18), (0, -44), (6, -18)], FAR3)

    def elephant(x, s, c, howdah, k):
        a = 5 * math.sin(g.t * 1.6 + k)
        with g.at(x, -4 + abs(a) * .3, scale=s):
            for i, q in enumerate((-58, -26, 52, 84)):                  # chân
                d = a * (1 if i % 2 else -1)
                flat(g, [(q - 17, -96), (q + 17, -96), (q + 15 + d, 0), (q - 15 + d, 0)], shade(c, -.12) if i % 2 else c, False)
            flat(g, [(-84, -92), (-92, -134), (-60, -172), (0, -184), (62, -176), (106, -146), (112, -100), (92, -74), (20, -66), (-50, -72)], c)
            flat(g, [(-72, -176), (-98, -196), (-128, -190), (-146, -160), (-144, -126), (-120, -104), (-88, -108), (-66, -134)], c)       # đầu
            g.curve([(-138, -140), (-156, -96), (-152, -46), (-164 + a, -16), (-180 + a, -14)], 17, c)
            g.curve([(-138, -122), (-158, -110), (-176, -114)], 6, '#d9c9a8')
            flat(g, [(-94, -176), (-66, -172), (-52, -134), (-72, -104), (-92, -118), (-100, -146)], shade(c, .16))        # tai
            g.curve([(108, -140), (124, -104), (118 + a * .6, -66)], 5, c)
            if howdah:
                flat(g, [(-44, -178), (60, -178), (56, -194), (-40, -194)], shade(c, -.25), False)
                for q in (-34, 8, 50):
                    g.line([(q, -192), (q, -258)], 5, shade(c, -.25))
                g.c.drawRect(rect_(-40, -220, 96, 7), g.paint(shade(c, -.25)))
                flat(g, [(-62, -252), (8, -292), (78, -252)], shade(c, -.25), False)
                flat(g, [(-30, -178), (46, -178), (40, -112), (-22, -112)], shade(c, .3), False)
                for q in range(5):
                    g.line([(-20 + q * 14, -112), (-20 + q * 14, -102)], 4, shade(c, .3))
    elephant(360, .80, FAR, True, 2.)
    elephant(20, .96, FAR, True, 1.)
    elephant(-370, 1.18, FAR2, True, 0.)
    man(g, -600, -2, 1.05, FAR2, step=5 * math.sin(g.t * 3))            # quản tượng đi trước, tay không
    ridge(g, -790, 790, [(-520, -12), (-200, -18), (160, -10), (520, -16)], FAR2, 16)
    for i, (x, s) in enumerate(((520, .62), (566, .54), (604, .60))):
        man(g, x, -8 - 5 * abs(math.sin(g.t * 5 + i)), s, FAR2, step=9 * math.sin(g.t * 5 + i))


@asset('HC-WPN-089', 'Trại lều tròn trên thảo nguyên, giáo cắm thành hàng rào phơi sữa', era='MED', basis=BASIS + 'lều tròn bọc nỉ và cột phơi của người du mục, Trung Á, thế kỷ XIII; bóng xa', tags=('bong_xa',), w=1600, h=330)
def felt_camp(g):
    ridge(g, -790, 790, [(-560, -110), (-260, -170), (60, -120), (380, -190), (660, -100)], FAR3)

    def ger(x, s, c, y=-6):
        with g.at(x, y, scale=s):
            p = skia.Path()             # thân trụ thấp, mái chỏm cầu, vành thoát khói
            p.moveTo(-104, 4)
            p.lineTo(-110, -56)
            p.quadTo(-92, -106, -26, -122)
            p.lineTo(26, -122)
            p.quadTo(92, -106, 110, -56)
            p.lineTo(104, 4)
            p.close()
            g.c.drawPath(p, g.paint(c))
            with g.clip(p):
                g.c.drawRect(rect_(-120, -62, 240, 8), g.paint(shade(c, -.3)))
                g.c.drawRect(rect_(-120, -26, 240, 6), g.paint(shade(c, -.3)))
                for q in (-78, -40, 40, 78):
                    g.curve([(q, -58), (q * .72, -96), (q * .3, -122)], 3.6, shade(c, -.3))
            g.c.drawRoundRect(rect_(-30, -131, 60, 13), 6, 6, g.paint(shade(c, -.35)))
            g.c.drawRect(rect_(-20, -54, 40, 58), g.paint(shade(c, -.42)))
            g.c.drawRect(rect_(-14, -47, 28, 51), g.paint('#c8743f', .8))
            smoke(g, 0, -128, 6, 74, -96, 7, 26, '#efe4d2', .55, .16)
    ger(-560, .62, FAR3, -34)
    ger(470, .66, FAR3, -30)
    ger(-250, 1.05, FAR)
    ger(120, 1.3, FAR2)
    pts = []
    for i in range(6):                  # giáo cắm hàng, dây căng treo những dải sữa phơi
        x = 330 + i * 72
        spear(g, x, 4, 150 - i * 5, (i % 3 - 1) * 2, FAR2, FAR2, 6, ink=False, head=.8)
        pts.append((x, -112 + i * 4))
    for a, b in zip(pts, pts[1:]):
        g.curve([a, ((a[0] + b[0]) / 2, a[1] + 16), b], 2.6, FAR2)
        for q in (.3, .5, .7):
            u, v = a[0] + (b[0] - a[0]) * q, a[1] + 13
            g.c.drawRect(rect_(u - 5, v, 10, 32), g.paint('#efe4d2'))

    def pony(x, s, c, eat):
        with g.at(x, 2, scale=s):
            for q in (-40, -26, 34, 48):
                g.line([(q, -44), (q + (3 if q > 0 else -2), 0)], 9, c)
            flat(g, [(-56, -58), (-46, -86), (0, -84), (46, -88), (62, -64), (54, -40), (0, -36), (-46, -40)], c)
            if eat:
                flat(g, [(-34, -84), (-66, -62), (-88, -26), (-98, -6), (-84, -4), (-70, -22), (-50, -46)], c)
            else:
                flat(g, [(-30, -84), (-56, -112), (-66, -128), (-92, -108), (-88, -98), (-68, -100), (-52, -62)], c)
            g.curve([(58, -74), (76, -50), (70, -16)], 9, c)
    pony(-470, .95, FAR2, True)
    pony(-80, .8, FAR, False)
    pony(-650, .85, FAR2, math.sin(g.t * .6) > -.4)
    ridge(g, -790, 790, [(-540, -10), (-180, -16), (200, -8), (560, -14)], FAR2, 16)
    man(g, 262, -6, .74, '#3f322a')     # người vắt sữa ngồi xa


@asset('HC-WPN-090', 'Lâu đài trên gò ngủ quên, cối xay gió vẫn quay', era='MED', basis=BASIS + 'lâu đài đá trên gò và cối xay trụ gỗ, miền nam nước Anh, thế kỷ XIV; bóng xa', tags=('bong_xa',), w=1600, h=620)
def castle_mill(g):
    ridge(g, -790, 790, [(-640, -60), (-420, -120), (-120, -80), (240, -130), (560, -90)], FAR3)
    ridge(g, -720, 340, [(-560, -84), (-420, -190), (-250, -250), (-60, -246), (90, -170), (230, -70)], FAR, 14)

    def tower(x, y, w, h, c, roof=False):
        g.c.drawRect(rect_(x - w / 2, y - h, w, h + 30), g.paint(c))
        g.c.drawRect(rect_(x - w / 2 - 7, y - h - 16, w + 14, 18), g.paint(c))
        for i in range(4):
            g.c.drawRect(rect_(x - w / 2 - 7 + i * (w + 14) / 3.5, y - h - 32, (w + 14) / 7, 18), g.paint(c))
        if roof:
            flat(g, [(x - w / 2 - 14, y - h - 14), (x, y - h - 96), (x + w / 2 + 14, y - h - 14)], c, False)
        g.c.drawRoundRect(rect_(x - 4, y - h * .66, 8, 24), 4, 4, g.paint(FAR3))
    tower(-166, -226, 118, 236, FAR2)
    tower(-330, -206, 66, 176, FAR2, True)
    tower(4, -206, 66, 154, FAR2)
    g.c.drawRect(rect_(-330, -290, 334, 96), g.paint(FAR2))
    for i in range(8):
        g.c.drawRect(rect_(-318 + i * 42, -306, 20, 18), g.paint(FAR2))
    p = skia.Path()
    p.addRoundRect(rect_(-104, -244, 36, 72), 18, 18)
    g.c.drawPath(p, g.paint(FAR3))
    g.line([(-166, -490), (-166, -536)], 4, FAR2)             # cột cờ trống: chỉ có con quạ
    flat(g, [(-184, -532), (-170, -546), (-156, -548), (-146, -540), (-162, -530)], FAR2)
    for x, y, r in ((-470, -128, 30), (-440, -142, 26), (150, -124, 26), (184, -104, 30)):
        g.c.drawCircle(x, y, r, g.paint(FAR))
    # cối xay trụ gỗ
    with g.at(470, -84):
        g.line([(-56, 40), (0, -70)], 12, FAR2)
        g.line([(56, 40), (0, -70)], 12, FAR2)
        g.line([(0, 40), (0, -80)], 16, FAR2)
        flat(g, [(-58, -66), (62, -66), (58, -196), (-50, -196)], FAR2, False)
        flat(g, [(-72, -190), (4, -254), (80, -190)], FAR2, False)
        g.c.drawRect(rect_(6, -156, 22, 26), g.paint('#e8c87a', .9))
        g.line([(60, -90), (128, 34)], 7, FAR2)
        with g.at(-34, -176, rot=(g.t * 26) % 360):         # bốn cánh quay chậm
            for a in range(4):
                with g.at(0, 0, rot=a * 90 + 20):
                    g.line([(0, 0), (0, -196)], 7, FAR2)
                    g.c.drawRect(rect_(4, -190, 34, 140), g.paint(FAR3, .9))
                    for i in range(6):
                        g.line([(0, -56 - i * 26), (40, -56 - i * 26)], 4, FAR2)
                    g.line([(38, -190), (38, -52)], 4, FAR2)
    ridge(g, -790, 790, [(-560, -34), (-240, -60), (60, -44), (320, -70), (480, -78), (640, -40)], FAR2, 16)
    for x in (-30, 26, 60):             # đàn cừu trên đường
        g.c.drawOval(rect_(x, -68, 34, 20), g.paint('#e6dcc8'))
        g.c.drawCircle(x - 2, -60, 6, g.paint(FAR2))


@asset('HC-WPN-091', 'Xác chiến thuyền nghiêng trên bãi triều, lưới cá phơi cột buồm', era='MED', basis=BASIS + 'thuyền gỗ lớn mắc cạn sau trận biển, eo Dan-no-ura, Nhật Bản, thế kỷ XII–XIV; bóng xa', tags=('bong_xa',), w=1600, h=560)
def tide_wreck(g):
    ridge(g, -790, 790, [(-600, -86), (-420, -136), (-200, -104), (100, -88), (420, -132), (620, -80)], FAR3, 6)
    nuoc = smooth_path([(-800, 8), (-640, -40), (-430, -70), (-120, -76), (240, -75), (500, -66), (680, -38), (800, 8)], False)          # mặt nước vuốt nhọn hai đầu như các bóng xa khác
    g.c.drawPath(nuoc, g.paint('#c3b5a2'))
    with g.clip(nuoc):
        for i in range(16):
            x = -700 + (i * 211) % 1340
            g.line([(x, -62 + (i % 4) * 13), (x + 84, -62 + (i % 4) * 13)], 2.6, '#efe3cf', .8)
    top = skia.Path()
    top.addRect(rect_(-790, -600, 1580, 598))
    with g.clip(top), g.at(-60, -40, rot=-15):       # thân thuyền nghiêng, sườn hở
        flat(g, [(-420, -196), (-398, -120), (-300, -20), (-120, 26), (160, 26), (320, -26), (398, -150), (356, -146), (270, -96), (-240, -96), (-356, -146)], FAR2, False)
        for i in range(8):              # sườn gỗ lộ
            x = -30 + i * 42
            g.curve([(x, -94), (x + 14, -30), (x - 6, 22)], 8, FAR3)
        flat(g, [(-52, -98), (-36, -40), (-64, 26), (-120, 26), (-240, -4), (-240, -98)], FAR2, False)
        g.c.drawRect(rect_(-230, -168, 170, 74), g.paint(FAR2))                    # lầu thuyền
        flat(g, [(-258, -164), (-226, -202), (-66, -202), (-34, -164)], FAR2, False)
        for q in (-196, -146, -96):
            g.c.drawRect(rect_(q - 14, -148, 28, 34), g.paint(FAR3))
        g.line([(56, -80), (56, -412)], 15, FAR2)
        g.line([(-86, -360), (214, -372)], 9, FAR2)
        a = 7 * math.sin(g.t * .8)      # lưới phơi thay buồm
        net = smooth_path([(-82, -360), (60, -352), (210, -370), (252 + a, -230), (176 + a, -128), (60, -160), (-40 + a, -122), (-108 + a, -216)], True)
        g.c.drawPath(net, g.paint(FAR3, .35))
        with g.clip(net):
            for i in range(-6, 26):
                g.line([(-260 + i * 26, -380), (-120 + i * 26, -110)], 2.6, FAR2, .8)
                g.line([(-40 + i * 26 - 80, -380), (-180 + i * 26 - 80, -110)], 2.6, FAR2, .8)
        g.c.drawPath(net, g.stroke_paint(FAR2, 4))
    ridge(g, -790, 790, [(-620, -10), (-380, -34), (-60, -30), (240, -44), (520, -16)], FAR2, 16)
    man(g, 420, -26, .86, '#3f322a', step=3 * math.sin(g.t * 2))           # người vá lưới, đứa bé, giỏ cá
    man(g, 470, -22, .56, '#3f322a', step=3 * math.sin(g.t * 2 + 1))
    g.c.drawOval(rect_(500, -40, 38, 24), g.paint('#3f322a'))
    for u, v in ((330, -430), (404, -390), (-470, -330)):
        g.curve([(u - 18, v), (u - 7, v + 9), (u, v + 3), (u + 7, v + 9), (u + 18, v)], 3.8, FAR2)


# ---- [bỏ lại sau biến cố]
@asset('HC-WPN-092', 'Áo giáp quá to vắt cạnh áo bông bé tí vá chỉ hồng', era='MED', basis=BASIS + 'giáp ghép vảy da và áo bông trần của lính trẻ đi xa, Thăng Long, thế kỷ XIII', tags=('bo_lai',), w=760, h=440)
def armour_and_coat(g):
    shadow(g, -330, 330, 4, 24)
    for s in (-1, 1):                   # sào phơi vải nhà nhuộm
        beam(g, s * 326 - 20, 4, s * 318 + 14, -410, 15, '#b9a25a', f'a{s}')
        beam(g, s * 326 + 24, 4, s * 318 - 14, -410, 15, '#a08a48', f'b{s}')
    beam(g, -366, -376, 366, -380, 17, '#c4ad66', 'sào')
    w = 3 * math.sin(g.t * .9)
    # giáp: thân và hai vai xòe rộng như bóng người lớn
    with g.at(-120, -376, rot=w * .3):
        body = smooth_path([(-70, -8), (70, -8), (150, 26), (176, 110), (128, 126), (104, 92), (112, 250), (120, 318), (0, 330), (-120, 318), (-112, 250), (-104, 92), (-128, 126), (-176, 110), (-150, 26)], True)
        g.path(body, '#6d5a4c')
        with g.clip(body):
            for j in range(13):
                for i in range(14):
                    x, y = -186 + i * 28 + (j % 2) * 14, -14 + j * 27
                    g.rect(x, y, 26, 34, shade('#7d6350', (-.14, .05, -.04)[(i + j * 2) % 3]), r=8, width=2.6, shade_k=0)
                    g.c.drawCircle(x + 13, y + 8, 2, g.paint('#d9b56a'))
        g.c.drawPath(body, g.stroke_paint(INK, 4.4))
        g.path(smooth_path([(-36, -12), (0, 26), (36, -12), (0, -4)], True), '#3a2d27')
        for y in (150, 162):
            rope(g, [(-104, y), (0, y + 10), (104, y)], 6, '#b5533f')
        g.path(smooth_path([(88, 206), (104, 214), (100, 240), (84, 236)], True), '#3a2d27', width=2.8, shade_k=0)      # một mảng vảy rơi mất
    # áo bông bé
    with g.at(200, -378, rot=-w * .6):
        c = '#5d7f95'
        coat = smooth_path([(-26, -4), (26, -4), (62, 16), (92, 74), (66, 90), (44, 58), (48, 128), (0, 136), (-48, 128), (-44, 58), (-66, 90), (-92, 74), (-62, 16)], True)
        g.path(coat, c)
        for x in (-28, 0, 28):
            g.curve([(x * .7, 10), (x, 70), (x * 1.1, 128)], 2.6, shade(c, -.35), .7)
        g.path(smooth_path([(-14, -6), (0, 14), (14, -6), (0, 0)], True), '#e9dcc4', width=2.6, shade_k=0)
        for y in (34, 62, 90):
            g.rect(-7, y, 14, 7, '#c9a35a', r=3, width=2.2, shade_k=0)
        for q in ([(16, 72), (24, 80), (20, 92), (30, 102)], [(-34, 40), (-26, 50), (-34, 60)]):          # đường vá chỉ hồng
            for (x0, y0), (x1, y1) in zip(q, q[1:]):
                for k in (0, .5):
                    u, v = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
                    g.line([(u - 5, v + 3), (u + 5, v - 3)], 4, '#e26f92')
        for x in (-88, 88):
            g.ellipse(x * .9, 82, 13, 8, '#e9dcc4', rot=-30 if x > 0 else 30, width=2.6, shade_k=0)
    with g.at(196, 4):                  # chậu nhuộm chàm dưới áo bé
        shadow(g, -70, 70, 2, 14)
        g.path(smooth_path([(-66, -48), (66, -48), (52, 0), (-52, 0)], True), '#7a5a3c')
        g.ellipse(0, -48, 66, 13, '#2f4a68', width=3.4, shade_k=0)
        g.line([(-60, -24), (60, -24)], 5, '#b9a25a')


@asset('HC-WPN-093', 'Khiên lật ngửa kê đá thành máng nước, ngựa già cúi uống', era='MED', basis=BASIS + 'khiên tròn gỗ bọc da lật ngửa trong trại ngựa, Trung Á, thế kỷ XIII', tags=('bo_lai',), w=860, h=390)
def shield_trough(g):
    coat, dark = '#a9714a', '#6b4530'
    shadow(g, -90, 330, 6, 28)
    shadow(g, -330, -110, 6, 24)
    for x0, x1, x2 in ((-6, -18, -10), (244, 262, 250)):         # chân xa
        g.path(smooth_path([(x0 - 20, -170), (x1 - 13, -86), (x2 - 11, -4), (x2 + 13, -4), (x1 + 11, -86), (x0 + 24, -170)], True), shade(coat, -.28))
    a = 6 * math.sin(g.t * 1.1)
    g.path(smooth_path([(292, -262), (330, -236), (346 + a, -160), (330 + a, -84), (314 + a, -96), (310, -170), (284, -222)], True), dark)        # đuôi
    g.path(smooth_path([(-52, -190), (-46, -244), (2, -272), (74, -256), (150, -262), (236, -284), (296, -258), (310, -206), (286, -160), (206, -136), (110, -124), (10, -138)], True), coat)
    for x0, x1, x2 in ((-30, -48, -36), (272, 296, 280)):        # chân gần
        g.path(smooth_path([(x0 - 26, -176), (x1 - 13, -90), (x2 - 12, -10), (x2 + 14, -10), (x1 + 14, -90), (x0 + 34, -160)], True), coat)
        g.poly([(x2 - 14, -20), (x2 + 15, -20), (x2 + 20, 4), (x2 - 20, 4)], '#3f322a')
    # máng: khiên ngửa kê ba hòn đá
    for x, r in ((-306, 30), (-222, 26), (-146, 31)):
        g.path(smooth_path([(x - r, 6), (x - r * .8, -r * .95), (x + r * .2, -r * 1.15), (x + r * .95, -r * .6), (x + r, 6)], True), STONE)
    g.path(smooth_path([(-346, -58), (-320, -34), (-226, -14), (-132, -34), (-106, -58), (-226, -48)], True), '#8a4a34')
    g.ellipse(-226, -58, 121, 19, '#c99a5a')
    g.ellipse(-226, -57, 104, 13, '#86aebb', width=3, shade_k=0)
    k = (g.t * .5) % 1
    g.c.drawOval(rect_(-222 - 20 - 50 * k, -57 - 3 - 7 * k, 40 + 100 * k, 6 + 13 * k), g.stroke_paint('#e4f0f2', 2.4, .8 * (1 - k)))
    cord(g, [(-338, -50), (-366, -26), (-352, -4), (-330, 2)], 5, LEATHER)     # quai khiên lòng thòng
    n = 1.6 * math.sin(g.t * 1.4)
    g.path(smooth_path([(14, -270), (-44, -262), (-112, -216), (-168, -150 + n), (-150, -112 + n), (-112, -132), (-66, -160), (-18, -176)], True), coat)      # cổ cúi
    g.path(smooth_path([(-146, -186 + n), (-178, -172 + n), (-206, -124 + n), (-232, -78 + n), (-226, -62 + n), (-202, -60 + n), (-184, -82 + n), (-150, -112 + n), (-134, -146 + n)], True), coat)
    g.path(smooth_path([(-232, -86 + n), (-240, -66 + n), (-222, -55 + n), (-200, -60 + n), (-206, -84 + n)], True), shade(coat, .3), width=3.2)
    g.c.drawCircle(-222, -72 + n, 3.4, g.paint(INK))
    g.ellipse(-178, -140 + n, 5, 6.5, INK, outline=False, shade_k=0)
    g.path(smooth_path([(-152, -186 + n), (-168, -210 + n), (-150, -218 + n), (-138, -190 + n)], True), coat, width=3)
    for i in range(8):                  # bờm rủ
        t = i / 7
        x, y = 8 - 150 * t, -270 + 82 * t ** 1.3
        g.path(smooth_path([(x + 12, y - 4), (x - 8, y + 2), (x - 6 + a * .4, y + 40), (x + 6 + a * .4, y + 46), (x + 16, y + 12)], True), dark, width=2.8, shade_k=0)
    for x, k in ((-392, 'a'), (96, 'b'), (352, 'c')):
        tuft(g, x, 8, 8, 52, key=k)


@asset('HC-WPN-094', 'Bù nhìn mặc giáp giữa ruộng lúa, quạ đậu trên vai', era='MED', basis=BASIS + 'giáp da cũ và mũ nón mặc cho bù nhìn đuổi chim, đồng lúa châu Á, thế kỷ XIV', tags=('bo_lai',), w=640, h=510)
def armoured_scarecrow(g):
    soil(g, -290, 290, 14, '#7b6a45', '094')
    beam(g, 0, 6, 0, -392, 18, WOOD2, 'cọc')
    beam(g, -196, -276, 196, -262, 15, WOOD, 'tay')
    a = 3 * math.sin(g.t * 1.1)
    for s, x, y in ((-1, -196, -276), (1, 196, -262)):         # tay rơm
        for i in range(7):
            g.line([(x - s * 8, y), (x + s * (20 + i % 3 * 9), y - 20 + i * 8)], 6, INK)
            g.line([(x - s * 8, y), (x + s * (19 + i % 3 * 9), y - 20 + i * 8)], 3.2, '#d8bb6c')
    for s in (-1, 1):                   # tay áo vá
        cloth(g, [(s * 40, -296), (s * 176, -292), (s * 182, -248), (s * 120, -232 + a), (s * 44, -226)], '#7d8f9a', [[(s * 70, -284), (s * 90, -256), (s * 84, -236)]])
    body = smooth_path([(-66, -306), (66, -306), (84, -240), (78, -170), (96, -106), (40, -96), (0, -104), (-40, -96), (-96, -106), (-78, -170), (-84, -240)], True)
    g.path(body, '#7a5238')
    with g.clip(body):
        for j in range(8):
            for i in range(9):
                g.rect(-104 + i * 25 + (j % 2) * 12, -310 + j * 28, 23, 34, shade('#8a5f42', (-.14, .08, -.02)[(i + 2 * j) % 3]), r=7, width=2.6, shade_k=0)
    g.c.drawPath(body, g.stroke_paint(INK, 4.4))
    rope(g, [(-80, -180), (0, -170), (80, -182)], 8)
    for i in range(12):                 # rơm lòi gấu giáp
        x = -78 + i * 14
        g.line([(x, -104), (x * 1.12 + a, -66 - (i % 3) * 7)], 6, INK)
        g.line([(x, -104), (x * 1.12 + a, -67 - (i % 3) * 7)], 3.2, '#d8bb6c')
    g.ellipse(0, -346, 40, 42, '#e0cf9f')           # đầu bao tải
    for x in (-15, 15):
        g.ellipse(x, -349, 7.5, 7.5, ('#4f86ad', '#a8432f')[x > 0], width=2.8)          # hai cúc áo lệch màu
        for q in (-2.4, 2.4):
            g.c.drawCircle(x + q, -349, 1.4, g.paint(INK))
    g.curve([(-18, -328), (-6, -322), (8, -323), (18, -330)], 3.6, INK)
    g.path(smooth_path([(-86, -368), (-34, -404), (-6, -448), (6, -448), (34, -404), (86, -368), (0, -358)], True), '#8e8468')              # nón chóp cũ
    for q in (-40, 0, 40):
        g.line([(0, -442), (q * 1.4, -368)], 2.4, '#544d38', .7)

    def crow(x, y, s, f):
        with g.at(x, y, scale=s):
            g.c.scale(f, 1)
            for q in (-3, 5):
                g.line([(q, -8), (q, 0)], 3, INK)
            g.path(smooth_path([(-46, 0), (-20, -14), (-6, -32), (14, -34), (22, -18), (10, -6), (-10, -3)], True), '#3b3a44', width=2.8)
            g.ellipse(18, -38, 13, 12, '#3b3a44', width=2.8)
            g.poly([(28, -43), (48, -35), (28, -32)], '#8a8578', width=2.2, shade_k=0)
            g.c.drawCircle(21, -40, 2.6, g.paint('#f2e9d2'))
    crow(120, -276, 1.15, -1)
    crow(-142, -290, 1.05, 1)
    crow(4, -446, 1.0, 1)
    for i in range(22):                 # lúa trĩu bông
        x = -286 + i * 27 + (i * 13 % 9)
        if abs(x) < 26:
            continue
        h, l = 92 + (i * 29 % 34), 16 if i % 2 else -14
        w = 3 * math.sin(g.t * 1.2 + i * .6)
        pts = [(x, 8), (x + l * .2, -h * .6), (x + l * .7 + w, -h), (x + l * 1.9 + w, -h + 16)]
        g.curve(pts, 6, INK)
        g.curve(pts, 3, '#8b9a45')
        for k in range(4):
            g.ellipse(x + l * (.8 + k * .32) + w, -h + 1 + k * 6, 6, 4.4, '#d9b24a', rot=40, width=2)


@asset('HC-WPN-095', 'Thanh kiếm gỉ cắm đất thành cọc buộc dê', era='MED', basis=BASIS + 'kiếm thẳng gỉ sét dùng làm cọc trên đồng cỏ, miền nam nước Anh, thế kỷ XIV–XV', tags=('bo_lai',), w=760, h=320)
def goat_peg(g):
    soil(g, -360, 360, 14, '#7c7a4c', '095')
    shadow(g, -286, -90, 4, 18)
    # kiếm: một thanh gỗ dẹt sơn gỉ, cành chắn, núm tròn
    with g.at(208, 6, rot=9):
        g.poly([(-13, 0), (13, 0), (15, -168), (-15, -168)], '#9a7460')
        g.line([(0, -8), (0, -160)], 3, '#6d4a3a', .8)
        for x, y, r in ((-5, -40, 8), (6, -86, 9), (-4, -128, 7)):
            g.ellipse(x, y, r * .8, r * 1.6, '#b9683e', outline=False, shade_k=0, alpha=.85)
        g.path(smooth_path([(-60, -160), (-54, -178), (0, -184), (54, -178), (60, -160), (0, -166)], True), '#7d6a58')
        g.rect(-9, -240, 18, 62, LEATHER, r=4)
        for y in (-226, -212, -198):
            g.line([(-8, y), (8, y + 5)], 2.6, '#3a2519')
        g.ellipse(0, -252, 17, 17, '#8a7a5c')
        for q in (-24, 26):             # dây leo
            leaf(g, 0, -66 + q, 60 if q > 0 else -60, .95, '#6f8f4a')
        g.curve([(6, 0), (-14, -44), (14, -92), (-10, -140)], 3, '#4f6b34')
    rope(g, [(190, -34), (206, -28), (226, -36)], 7)
    b = 5 * math.sin(g.t * .9)
    # dê
    c = '#e9e0cc'
    for x, y in ((-262, -70), (-128, -70)):
        g.poly([(x - 11, y), (x + 11, y), (x + 8, 2), (x - 8, 2)], shade(c, -.25))
    g.path(smooth_path([(-306, -120), (-300, -158), (-260, -172), (-180, -166), (-122, -172), (-96, -140), (-104, -96), (-150, -72), (-250, -72), (-296, -88)], True), c)
    for x, y in ((-284, -76), (-108, -84)):
        g.poly([(x - 12, y), (x + 13, y), (x + 8, 4), (x - 8, 4)], c)
        g.rect(x - 9, -9, 18, 13, '#4a3d33', r=2, width=3)
    g.path(smooth_path([(-302, -146), (-326, -168 + b), (-318, -178 + b), (-294, -160)], True), c, width=3.2)         # đuôi vểnh
    g.path(smooth_path([(-134, -168), (-112, -206), (-84, -214), (-76, -178), (-90, -120), (-118, -108)], True), c)
    n = 2 * math.sin(g.t * 5)
    g.path(smooth_path([(-114, -226), (-92, -246), (-66, -238), (-36, -204), (-30, -188 + n), (-44, -180 + n), (-74, -186), (-104, -196)], True), c)
    for q in ([(-94, -240), (-104, -274), (-130, -290)], [(-82, -242), (-88, -276), (-110, -298)]):
        g.curve(q, 13, INK)
        g.curve(q, 7.5, '#9c8a6c')
    g.path(smooth_path([(-104, -226), (-134, -218), (-140, -204), (-112, -208)], True), shade(c, -.14), width=3)
    g.path(smooth_path([(-52, -184 + n), (-42, -184 + n), (-46, -152 + n), (-56, -150 + n)], True), c, width=2.8, shade_k=0)
    g.c.drawOval(rect_(-78, -222, 9, 8), g.paint(INK))
    for q in (-6, 6):                   # đang nhai cọng cỏ có hoa
        g.curve([(-34, -186 + n), (-16, -190 + q + n), (-4, -200 + q * 2 + n)], 3.4, '#6f8f4a')
    g.ellipse(-2, -212 + n, 7, 7, '#d9604a', width=2.2, shade_k=0)
    rope(g, [(196, -32), (110, 2 + b * .3), (20, -16), (-62, -84), (-104, -132)], 5)
    cord(g, [(-128, -146), (-108, -130), (-84, -140)], 6, LEATHER)
    g.ellipse(-105, -128, 7, 7, '#c9a35a', width=2.6)
    for x, k in ((-344, 'a'), (-20, 'b'), (270, 'c'), (330, 'd')):
        tuft(g, x, 8, 9, 50, key=k)
    for x, h in ((56, 42), (84, 32), (148, 38), (300, 46)):
        bloom(g, x, 8, h, 5, size=9)


@asset('HC-WPN-096', 'Khiên hạnh nhân thành xe trượt tuyết, găng len để quên', era='MED', basis=BASIS + 'khiên gỗ hình hạnh nhân úp làm ván trượt, Novgorod, mùa đông thế kỷ XII–XIII', tags=('bo_lai',), w=910, h=360)
def shield_sled(g):
    hill = smooth_path([(-446, 8), (-424, -96), (-376, -206), (-318, -258), (-250, -246), (-160, -188), (-40, -110), (110, -48), (260, -24), (440, 8), (200, 14), (-200, 14)], True)
    shadow(g, -430, 430, 8, 34)
    for x, h, b in ((-352, 118, -204), (392, 84, 4)):      # cây con đội tuyết, cây trái mọc khuất sau đỉnh dốc
        for k in range(3):
            w = (44 - k * 11) * h / 100
            y = -k * h * .30 + b
            g.poly([(x - w, y), (x, y - h * .48), (x + w, y)], shade('#4f6b52', k * .08), width=3.2)
            g.path(smooth_path([(x - w * .5, y - h * .20), (x, y - h * .50), (x + w * .5, y - h * .20), (x + w * .16, y - h * .24), (x - w * .2, y - h * .16)], True), '#f4f7f9', width=2.2, shade_k=0)
    g.path(hill, '#e9eef2', outline='#7f8fa3', shade_k=.07)
    for d in (0, 22):                   # vệt trượt xuống dốc
        g.curve([(-318 + d * .3, -250 + d * .6), (-190 + d * .3, -190 + d), (-60, -104 + d), (70, -52 + d * .9)], 6, '#a9b9cb', .9)
    for i in range(6):                  # dấu ủng leo ngược lên
        g.c.drawOval(rect_(-126 - i * 44, -96 - i * 23 + (i % 2) * 14, 21, 9), g.paint('#93a4b8', .95))
    with g.at(120, -58, rot=13):        # khiên úp, mũi nhọn hếch lên
        shadow(g, -160, 170, 30, 26)
        hull = smooth_path([(-168, -6), (-140, -30), (-40, -34), (80, -30), (150, -44), (196, -84), (204, -74), (172, -22), (90, 14), (-60, 20), (-150, 14)], True)
        g.path(hull, '#b5533f')
        with g.clip(hull):
            for x in (-110, -20, 70):
                g.poly([(x, -60), (x + 34, -60), (x + 22, 40), (x - 12, 40)], '#e3d3a8', outline=False, shade_k=0)
        g.c.drawPath(hull, g.stroke_paint(INK, 4.4))
        g.curve([(-150, -16), (-30, -22), (90, -18), (160, -36)], 3, '#efe0c2', .7)
        cloth(g, [(-116, -30), (-112, -58), (-60, -68), (10, -66), (44, -50), (50, -28), (-20, -26)], '#c9b48c', [[(-70, -64), (-66, -46), (-70, -28)], [(-6, -66), (-2, -46), (-6, -28)]])         # đệm da cừu
        for i in range(8):
            g.ellipse(-112 + i * 22, -66 + abs(i - 3.5) * 2.4, 14, 10, '#efe6d2', width=2.6, shade_k=0)
        rope(g, [(180, -66), (232, -40), (252, 6), (300, 8)], 6, '#c99a3f')
    for x, y, r, f in ((-116, -76, 62, 1), (-286, -262, -16, -1)):         # hai chiếc găng, mỗi chiếc một nơi
        with g.at(x, y, rot=r, scale=1.25):
            g.c.scale(f, 1)
            g.path(smooth_path([(-13, 6), (-15, -26), (-8, -42), (6, -43), (14, -28), (14, -16), (25, -24), (32, -15), (18, 0), (13, 6)], True), '#3f6a7a', width=3)
            g.rect(-16, 2, 31, 13, '#e3d3a8', r=4, width=3)
            g.poly([(-7, -20), (0, -29), (7, -20), (0, -11)], '#e3d3a8', outline=False, shade_k=0)
