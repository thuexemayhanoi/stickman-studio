"""Lô 02 đạo cụ sân khấu: HC-WPN-025..048, bối cảnh thời Thế chiến thứ hai (1939–1945 và những năm sau).

Đạo cụ cách điệu cho sân khấu, KHÔNG vận hành: chỉ khối dáng ngoài bằng gỗ, bìa, vải; không cơ cấu, không số đo, không nhà chế tạo, không cờ hay phù hiệu.
Gốc (0, 0) là điểm chạm sàn; y âm đi lên; người đứng cao 330 đơn vị.
Tags: tien_canh = mô-đun lớn làm khung hình; gia_kho = nhiều món xếp trật tự; bong_xa = bóng nhỏ ở chân trời; bo_lai = vật nằm lại sau khi người đã đi.
"""
from ...core.registry import asset
from .kit_kho import *

WOOD, WOOD2, PINE, STEEL, CONC, CANVAS, LINEN, RED, EARTH, LEATHER = '#8a6844', '#6b4e34', '#b48c5c', '#5d646e', '#9b9c98', '#a2946f', '#efeadd', '#a8392d', '#6b5a47', '#6a4630'
FAR, FAR2, FAR3 = '#55606e', '#3a4350', '#707b89'
BASIS = 'đạo cụ sân khấu cách điệu, không vận hành; dựng khái quát từ dáng hiện vật trưng bày: '


def boardgun(g, L=228., c=PINE, strap=True):
    """Súng tập bằng gỗ: một tấm ván cưa theo dáng và một thanh tròn, thấy rõ đinh và vết cưa. Gốc ở đế báng, hướng lên."""
    k = L / 228.
    g.rect(-3.6 * k, -L, 7.2 * k, L * .5, '#7c8086', r=3, width=3)
    g.path(line_path([(-17 * k, 0), (13 * k, -4 * k), (12 * k, -48 * k), (5 * k, -70 * k), (7 * k, -152 * k), (-7 * k, -152 * k), (-7 * k, -80 * k), (-15 * k, -58 * k)]), c, width=3.4)
    g.line([(-10 * k, -12 * k), (-6 * k, -58 * k), (0, -96 * k), (1, -142 * k)], 1.8, shade(c, -.4), .7)
    g.line([(4 * k, -14 * k), (3 * k, -48 * k)], 1.8, shade(c, -.4), .6)
    for q in (102, 142):
        g.c.drawCircle(0, -q * k, 2.4 * k, g.paint(INK))
    if strap:
        cord(g, [(7 * k, -146 * k), (22 * k, -110 * k), (20 * k, -62 * k), (12 * k, -28 * k)], 3.6 * k, '#cdbb92')


def shoe(g, x, y, s=1., c='#5a4032', face=1):
    """Giày trẻ con cổ thấp; (x, y) giữa đế."""
    with g.at(x, y, scale=s):
        g.c.scale(face, 1)
        g.path(smooth_path([(-20, -2), (-21, -18), (-14, -24), (0, -22), (10, -14), (24, -10), (26, -2), (0, 0)], True), c, width=3)
        g.line([(-20, -1), (26, -1)], 4, shade(c, -.55))
        g.line([(-1, -21), (8, -13)], 2.4, '#d8c9a4')


# ---- [dựng tiền cảnh]
@asset('HC-WPN-025', 'Súng trường gỗ đạo cụ dựng thành bó, không ai cầm', era='WW2', basis=BASIS + 'súng tập bằng gỗ của trường học, châu Âu, 1939–1945; ván cưa theo dáng, đóng đinh', tags=('tien_canh',), w=480, h=290)
def sheaf(g):
    shadow(g, -150, 210, 4, 26)
    for x, rot, L, c in ((-92, 38, 236, shade(PINE, -.16)), (90, -37, 230, shade(PINE, -.10)), (-46, 21, 242, PINE), (46, -20, 228, shade(PINE, .10)), (0, 1, 246, shade(PINE, .03))):
        with g.at(x, 0, rot=rot):
            boardgun(g, L, c, strap=x in (-78, 34))
    for y in (-126, -115):              # buộc bằng dây phơi
        rope(g, [(-30, y + 2), (0, y + 8), (30, y + 1)], 6, '#d6c9a6')
    rope(g, [(27, -112), (50, -94), (46, -70)], 5, '#d6c9a6')
    rope(g, [(27, -114), (62, -108), (74, -88)], 5, '#d6c9a6')
    with g.at(146, 2):                  # cặp sách học trò
        shadow(g, -54, 54, 2)
        cord(g, [(-18, -68), (-13, -88), (13, -88), (18, -68)], 5, '#5b3621')
        g.rect(-50, -72, 100, 72, '#8b5531', r=7)
        g.path(smooth_path([(-52, -72), (52, -72), (50, -38), (26, -26), (-26, -26), (-50, -38)], True), '#9c6239', width=3.6)
        for q in (-24, 24):
            g.rect(q - 6, -46, 12, 30, '#5b3621', r=2, width=2.6)
            g.rect(q - 7, -28, 14, 9, '#c9a65a', r=2, width=2.2)
    helmet(g, -168, -3, 1.0, '#6a7168', rot=-7, kind=1)
    shadow(g, -230, -112, 4, 16)


@asset('HC-WPN-026', 'Ô cửa sổ dán băng chữ X, bao cát chèn tới bậu', era='WW2', basis=BASIS + 'cửa kính nhà công cộng dán giấy chống mảnh vỡ và chèn bao cát, các thành phố châu Âu, 1939–1945', tags=('tien_canh', 'khung'), w=1000, h=900)
def taped_window(g):
    wall, trim = '#7f8a80', '#c9c2a8'
    shadow(g, -500, 500, 6, 34)
    rnd = random.Random('tường')
    hole = [(230, -196), (230, -590), (206, -690), (130, -764), (0, -792), (-130, -764), (-206, -690), (-230, -590), (-230, -196)]
    p = line_path([(-480, 0), (-480, -880), (480, -880), (480, 0)])
    q = skia.Path()
    q.moveTo(*hole[0])
    q.lineTo(*hole[1])
    q.arcTo(rect_(-230, -820, 460, 460), 0, -180, False)
    q.lineTo(*hole[-1])
    q.close()
    p.addPath(q)
    p.setFillType(skia.PathFillType.kEvenOdd)
    g.path(p, wall, shade_k=0)
    with g.clip(p):                     # mảng vữa bong lộ gạch
        for x, y, w in ((-470, -300, 130), (330, -640, 150), (-420, -780, 100)):
            hole2 = smooth_path([(x, y), (x + w * .5, y - 40), (x + w, y - 6), (x + w * .9, y + 60), (x + w * .4, y + 84), (x + w * .06, y + 50)], True)
            g.path(hole2, '#a3604a', outline=False, shade_k=0)
            with g.clip(hole2):
                for i in range(-1, 4):
                    g.line([(x - 10, y - 4 + i * 26), (x + w + 12, y - 2 + i * 26)], 2.6, '#d8c9b4', .8)
                    for j in range(-1, 5):
                        k = x + 24 + j * 40 + (i % 2) * 18
                        g.line([(k, y - 4 + i * 26), (k, y + 22 + i * 26)], 2.4, '#d8c9b4', .7)
            g.c.drawPath(hole2, g.stroke_paint(INK, 2.8))
    with g.clip(q):                     # kính, chỉ là lớp mỏng nhìn xuyên được
        g.c.drawPath(q, g.paint('#9fc0d4', .30))
        g.poly([(-230, -420), (60, -830), (170, -830), (-230, -260)], '#ffffff', outline=False, shade_k=0, alpha=.12)
        panes = [(-222, -590, -78), (-74, -590, 74), (78, -590, 222), (-222, -394, -78), (-74, -394, 74), (78, -394, 222)]
        for i, (x0, y0, x1) in enumerate(panes):
            y1 = y0 + 190
            if i == 5:                  # ô vỡ thay bằng bìa
                g.rect(x0, y0, x1 - x0, 190, '#b08a5a', width=3)
                g.line([(x0 + 14, y0 + 60), (x1 - 16, y0 + 54)], 2.2, '#7a5c38')
                for u, v in ((x0 + 12, y0 + 12), (x1 - 12, y0 + 12), (x0 + 12, y1 - 14), (x1 - 12, y1 - 14)):
                    g.c.drawCircle(u, v, 3.4, g.paint(INK))
                continue
            for a, b in (((x0 + 4, y0 + 4), (x1 - 4, y1 - 4)), ((x1 - 4, y0 + 4), (x0 + 4, y1 - 4))):
                g.line([a, b], 17, INK, .75, cap='butt')
                g.line([a, b], 12, '#e9dcb8', cap='butt')
        for a in (-150, 0, 150):
            g.line([(a * .55, -590), (a * 1.7, -830)], 13, INK, .75)
            g.line([(a * .55, -590), (a * 1.7, -830)], 8, '#e9dcb8')
        for x in (-76, 76):
            g.line([(x, -190), (x, -780)], 17, INK, cap='butt')
            g.line([(x, -190), (x, -780)], 11, trim, cap='butt')
        for y in (-592, -396):
            g.line([(-230, y), (230, y)], 17, INK, cap='butt')
            g.line([(-230, y), (230, y)], 11, trim, cap='butt')
    g.c.drawPath(q, g.stroke_paint(INK, 30))
    g.c.drawPath(q, g.stroke_paint(trim, 22))
    g.poly([(-34, -806), (34, -806), (24, -862), (-24, -862)], trim)
    g.rect(-272, -204, 544, 28, trim, r=3)
    for row, n in enumerate((6, 5, 4)):
        for i in range(n):
            bag(g, (i - (n - 1) / 2) * 164 + rnd.uniform(-5, 5), 2 - row * 62, 178, 70, '#a69a7c', key=f'{row}')
    with g.at(196, -204):               # chậu hoa nhỏ ai để lại trên bậu
        g.poly([(-24, -40), (24, -40), (17, 0), (-17, 0)], '#b5643f')
        for a, s in ((-30, 1.1), (22, 1.2), (-4, 1.35)):
            leaf(g, 0, -40, a, s)
        bloom(g, 2, -40, 62, 6, '#d9604a', 10)


@asset('HC-WPN-027', 'Răng rồng bê tông thành cọc phơi ga trắng', era='WW2', basis=BASIS + 'chướng ngại hình chóp bê tông ở vùng biên và cửa ngõ làng, Trung Âu, 1938–1945', tags=('tien_canh',), w=1180, h=430)
def dragon_teeth(g):
    soil(g, -580, 580, 16, '#6f6b52', '027')

    def tooth(x, y, h, w, c):
        shadow(g, x - w * .56, x + w * .62, y + 3, 20)
        g.poly([(x - w * .5, y), (x - w * .16, y - h), (x + w * .16, y - h), (x + w * .5, y)], c)
        g.poly([(x + w * .04, y - 2), (x + w * .07, y - h + 3), (x + w * .155, y - h + 3), (x + w * .47, y - 2)], shade(c, -.2), outline=False, shade_k=0)
        for q, b in ((.3, .1), (.62, -.12)):
            g.line([(x + w * b - 13, y - h * q), (x + w * b + 9, y - h * q - 3)], 2.4, shade(c, -.35), .6)
    for x in (-400, -170, 60, 290, 480):
        tooth(x, -26, 118, 128, shade(CONC, -.16))
    for s in (-1, 1):                   # hai sào chống dây, buộc vào răng
        beam(g, s * 530, 4, s * 516, -392, 15, WOOD2, f's{s}')
    y = lambda x: -372 + 30 * (1 - (x / 516) ** 2)
    pts = [(x, y(x)) for x in range(-516, 517, 86)]
    g.curve(pts, 5, INK)
    g.curve(pts, 2, '#d9cfb6')
    sheet(g, -440, y(-370), 210, 214, LINEN, 'a', 10)
    sheet(g, -196, y(-110), 236, 196, '#f6f3ea', 'b', 12)
    sheet(g, 78, y(120), 118, 122, '#c65a48', 'c', 8, folds=2)
    sheet(g, 232, y(320), 196, 206, '#e6e3da', 'd', 9)
    for i, x in enumerate((-500, -285, -60, 170, 395)):
        tooth(x, 8, 150 + (i % 2) * 14, 160, shade(CONC, (.04, -.05, .08, -.02, .05)[i]))
    with g.at(-62, -44):                # trẻ con vẽ phấn lên bê tông
        for a in range(8):
            u, v = turn(0, -25, a * 45)
            w, z = turn(0, -36, a * 45)
            g.line([(u, v), (w, z)], 4, '#f3e6a8')
        g.c.drawCircle(0, 0, 18, g.stroke_paint('#f3e6a8', 4))
        g.curve([(-8, 3), (0, 9), (8, 3)], 3, '#f3e6a8')
    with g.at(278, 10):                 # giỏ kẹp gỗ
        g.path(smooth_path([(-44, -34), (44, -34), (34, 0), (-34, 0)], True), '#b98d52')
        cord(g, [(-38, -34), (-22, -72), (22, -72), (38, -34)], 5, '#8d6535')
        for i in range(6):
            g.rect(-28 + i * 10, -44 - (i % 3) * 4, 7, 20, '#d9b57c', r=2, width=2.2, shade_k=0)
        for q in (-22, -10):
            g.line([(-40, q), (40, q)], 2.2, '#7f5a2e', .8)
    tuft(g, -404, 8, 8, 60, key='a')
    tuft(g, 520, 6, 9, 72, key='b')


@asset('HC-WPN-028', 'Con nhím thép chắn đường, chiếc xe trượt trẻ con buộc vào', era='WW2', basis=BASIS + 'chướng ngại ba thanh thép hàn chéo trên đường phố, Đông Âu, 1941–1944', tags=('tien_canh',), w=720, h=330)
def hedgehog(g):
    snow(g, -330, 350, 30, '028')

    def rail(x0, y0, x1, y1, c, w=36, key=''):
        d = math.dist((x0, y0), (x1, y1))
        with g.at(x0, y0, rot=math.degrees(math.atan2(y1 - y0, x1 - x0))):
            g.rect(0, -w / 2, d, w, c, r=2)
            g.rect(4, -w * .5 + 9, d - 8, w - 18, shade(c, -.28), outline=False, shade_k=0)
            for q in (-w / 2 + 9, w / 2 - 9):
                g.line([(3, q), (d - 3, q)], 2.6, INK, .75)
            rnd = random.Random(f'gỉ{key}')
            for _ in range(5):
                u = rnd.uniform(14, d - 40)
                g.c.drawOval(rect_(u, rnd.uniform(-w * .3, w * .1), rnd.uniform(14, 34), rnd.uniform(5, 10)), g.paint('#a2593a', .75))
    rail(-196, -112, 200, -186, shade(STEEL, -.16), 32, 'c')
    rail(140, 8, -112, -286, STEEL, 38, 'a')
    rail(-140, 8, 116, -292, shade(STEEL, .10), 38, 'b')
    g.poly([(-34, -140), (-4, -186), (34, -156), (4, -110)], shade(STEEL, .24))
    for q in ((-12, -148), (6, -166), (12, -140), (-4, -128)):
        g.c.drawCircle(*q, 4, g.paint(INK))
    for pts in ([(-130, -290), (-112, -308), (-88, -290), (-100, -280)], [(98, -294), (118, -314), (136, -294), (116, -286)], [(150, -186), (180, -204), (206, -196), (200, -184), (170, -178)], [(-200, -122), (-176, -136), (-150, -130), (-160, -118)]):
        g.path(smooth_path(pts, True), '#eef3f7', outline='#8b9aad', width=2.6, shade_k=0)
    # xe trượt gỗ
    rope(g, [(70, -44), (92, -62), (98, -40), (76, -34)], 5, '#c8433a')
    rope(g, [(92, -44), (150, -30), (196, -48), (226, -36)], 5, '#c8433a')
    with g.at(276, 2):
        shadow(g, -78, 84, 4, 16)
        cord(g, [(-66, -2), (40, -2), (70, -14), (76, -40), (62, -50)], 6, '#7a8088')
        for q in (-44, 0, 40):
            g.rect(q - 4, -34, 8, 32, WOOD2, r=2, width=2.6)
        for i in range(2):
            plank(g, -66, -44 - i * 0, 128, 13, '#c98f4e', f'x{i}')
        cloth(g, [(-54, -44), (-48, -74), (-14, -80), (26, -74), (38, -46), (26, -30), (-8, -34), (-40, -28)], '#8d5f7c', [[(-24, -74), (-20, -52), (-24, -36)], [(10, -74), (14, -52), (10, -36)]], width=3.4)
        with g.at(-52, -52, rot=-20):   # găng len rơi lại
            g.path(smooth_path([(-8, 0), (-10, -22), (0, -32), (10, -22), (9, -14), (18, -16), (18, -8), (8, -2)], True), '#d8a23c', width=2.8)
    for x, y in ((-272, -4), (-244, 4), (-216, -6), (-188, 3)):     # dấu chân nhỏ đi khỏi
        g.c.drawOval(rect_(x, y - 10, 17, 7), g.paint('#93a4b8', .9))


@asset('HC-WPN-029', 'Khí cầu chắn phố xẹp nằm ngủ trên bãi cỏ', era='WW2', basis=BASIS + 'khí cầu neo dây trên các thành phố cảng, đảo Anh, 1939–1945; hạ xuống đất, không khí tài', tags=('tien_canh',), w=1120, h=440)
def grounded_balloon(g):
    skin, dark = '#b9c0c4', '#8f999f'
    soil(g, -540, 540, 12, '#6c7a4c', '029', crumbs=False)
    shadow(g, -430, 470, 0, 44, .34)
    b = 4 * math.sin(g.t * .7)              # thở rất nhẹ theo gió
    g.path(smooth_path([(250, -250), (330, -372 - b), (420, -396 - b), (446, -340), (400, -262), (330, -214)], True), dark)            # vây trên, vây xa
    g.path(smooth_path([(-440, -120), (-404, -214), (-280, -300 - b), (-90, -338 - b), (90, -318 - b * .6), (250, -262), (372, -196), (420, -140), (380, -76), (240, -34), (40, -8), (-200, -6), (-370, -30)], True), skin)
    for q, k in ((-330, .86), (-210, 1.), (-70, 1.06), (80, 1.02), (220, .84)):         # đường ghép múi
        g.curve([(q + 34, -168 - 150 * k), (q - 14, -160), (q + 6, -10 - 12 * (1.1 - k) * 4)], 3, shade(skin, -.42), .7)
    g.curve([(-430, -140), (-200, -196), (60, -190), (300, -168), (414, -140)], 3, shade(skin, -.42), .6)
    g.curve([(-300, -268), (-120, -306), (60, -292)], 10, '#eef2f3', .65)
    for pts in ([(-20, -330), (0, -286), (-14, -240)], [(150, -300), (156, -262), (140, -228)], [(-250, -40), (-200, -62), (-150, -44)], [(60, -36), (120, -64), (190, -48)]):       # nếp xẹp
        g.curve(pts, 4, shade(skin, -.5), .6)
    g.path(smooth_path([(262, -130), (380, -190), (500, -206), (536, -160), (512, -92), (420, -52), (330, -66)], True), shade(skin, -.12))     # vây dưới xệp xuống cỏ
    g.curve([(320, -112), (420, -134), (506, -146)], 3, shade(skin, -.45), .7)
    g.curve([(330, -86), (420, -98), (500, -104)], 3, shade(skin, -.45), .6)
    with g.at(-60, -210, rot=-6):           # miếng vá
        g.rect(-44, -30, 88, 60, '#d7cda9', r=6, width=3)
        for i in range(7):
            for s in (-1, 1):
                g.line([(-38 + i * 12.6, s * 30 - 5), (-38 + i * 12.6, s * 30 + 5)], 2.6, '#6b4e34')
    for x0, y0, x1 in ((-392, -90, -500), (-250, -26, -300), (180, -60, 236), (-130, -20, -110)):
        rope(g, [(x0, y0), ((x0 + x1) / 2 - 6, y0 * .35), (x1, 0)], 6, '#cbb787')
        g.poly([(x1 - 7, -26), (x1 + 7, -26), (x1 + 2, 12), (x1 - 2, 12)], WOOD, width=3)
    for x, k in ((-452, 'a'), (-370, 'b'), (300, 'c')):
        bag(g, x, 8, 96, 44, key=k)
    for x, k in ((-520, 'a'), (66, 'b'), (480, 'c')):
        tuft(g, x, 6, 8, 46, key=k)
    for x, h in ((-196, 40), (-170, 30), (130, 36), (520, 34)):
        bloom(g, x, 8, h, 5, size=9)


@asset('HC-WPN-030', 'Đèn rọi trời trùm vải, nhện chăng tơ', era='WW2', basis=BASIS + 'đèn rọi phòng không trên bệ xoay, nói chung, 1939–1945; tắt, bịt vải', tags=('tien_canh',), w=430, h=430)
def shrouded_lamp(g):
    c = '#6a7566'
    shadow(g, -180, 180, 4, 28)
    for x in (-128, 128):
        spoked(g, x, -30, 32, '#4d4238', 6, .28, tyre='#33302e')
    g.rect(-168, -74, 336, 26, shade(c, -.25), r=6)
    g.rect(-54, -106, 108, 36, shade(c, -.12), r=6)
    g.path(line_path([(-150, -262), (-126, -262), (-104, -128), (104, -128), (126, -262), (150, -262), (128, -96), (-128, -96)]), shade(c, -.05))        # càng chữ U
    with g.at(0, -244, rot=-24):
        g.path(smooth_path([(-118, -58), (-96, 60), (-52, 104), (52, 104), (96, 60), (118, -58)], False), c, shade_k=.2)
        g.rect(-126, -76, 252, 34, shade(c, .12), r=8)
        for i in range(5):
            g.line([(-66 + i * 33, 92 - abs(i - 2) * 7), (-66 + i * 33, 40)], 5, shade(c, -.5), .8)
        w = 5 * math.sin(g.t * 1.2)
        # khăn trải giường trùm mặt đèn, buộc dây, một góc tuột
        cloth(g, [(-134, -46), (-140, -80), (-96, -116), (0, -130), (98, -114), (142, -78), (136, -42), (150 + w, 26), (120 + w, 34), (108, -26), (60, -34), (0, -28), (-62, -34), (-112, -24)], '#e2dac2',
              [[(-60, -120), (-66, -80), (-60, -40)], [(30, -126), (34, -84), (28, -36)], [(98, -108), (112, -60), (124 + w, 16)]])
        rope(g, [(-136, -56), (-60, -48), (40, -46), (136, -54)], 6, '#9f7f4c')
    for x in (-138, 138):
        g.ellipse(x, -262, 21, 21, shade(c, .15))
        g.ellipse(x, -262, 8, 8, shade(c, -.4), width=3, shade_k=0)
    with g.at(-104, -128):              # tơ nhện ở góc càng
        for a in (6, -18, -42, -62):
            u, v = turn(62, 0, a)
            g.line([(0, 0), (u, v)], 2., '#f1f4f5', .9)
        for r in (20, 36, 52):
            g.curve([turn(r, 0, a) for a in (6, -18, -42, -62)], 1.8, '#f1f4f5', .9)
        g.line([turn(52, 0, -4), (56, 34)], 1.6, '#f1f4f5', .9)
        g.ellipse(56, 38, 6, 7, '#2a2326', outline=False, shade_k=0)
    tuft(g, -182, 6, 7, 44, key='a', spread=22)
    tuft(g, 176, 6, 7, 56, key='b', spread=24)


@asset('HC-WPN-031', 'Vỏ khí cầu giấy phồng dở trên sàn, một dấu tay trẻ con', era='WW2', basis=BASIS + 'vỏ khí cầu giấy dó dán tay trong nhà thể dục trường học, Nhật Bản, 1944–1945; chỉ là vỏ giấy rỗng, không mang gì', tags=('tien_canh',), w=1000, h=560)
def paper_balloon(g):
    c = '#d9c48e'
    shadow(g, -480, 480, 4, 40, .30)
    b = 10 * math.sin(g.t * .8)
    dome = smooth_path([(-450, 2), (-430, -70), (-360, -230), (-250, -390 - b), (-90, -500 - b), (70, -516 - b), (230, -446 - b * .8), (340, -300 - b * .4), (400, -150), (470, -60), (484, 0), (260, 10), (0, 12), (-260, 10)], True)
    g.path(dome, c, shade_k=.14)
    top = (6, -514 - b)
    with g.clip(dome):
        for x1, bend in ((-470, -150), (-330, -112), (-180, -66), (-40, -18), (110, 40), (260, 96), (400, 138)):       # múi giấy
            g.curve([top, (top[0] + bend * 1.9, -330 - b * .5), (x1, 6)], 3.4, shade(c, -.42), .7)
        for y, k in ((-404, .30), (-292, .5), (-176, .74), (-70, .95)):
            g.curve([(-470 * k, y + 54), (-150 * k, y - 6), (150 * k, y - 8), (470 * k, y + 50)], 2.4, shade(c, -.36), .5)
        rnd = random.Random('giấy')
        for _ in range(15):             # các tờ dán chồng, đậm nhạt khác nhau
            x, y = rnd.uniform(-330, 330), rnd.uniform(-420, -40)
            with g.at(x, y, rot=rnd.uniform(-26, 26)):
                g.rect(-40, -27, 80, 54, shade(c, rnd.choice((-.13, .2, .3))), outline=False, shade_k=0, alpha=.55)
        g.curve([(-280, -340), (-200, -430), (-90, -474)], 14, '#f6ebca', .6)
        for pts in ([(-420, -60), (-330, -110), (-250, -70)], [(-200, -26), (-110, -78), (-20, -40)], [(120, -40), (210, -96), (300, -54)], [(330, -150), (380, -120), (440, -50)]):      # chân giấy còn xẹp
            g.curve(pts, 5, shade(c, -.45), .6)
    with g.at(-150, -262, rot=-14, scale=1.5):          # dấu bàn tay trái, ngón út cong
        ink = '#3d6480'            # hồ pha chàm
        g.path(smooth_path([(-19, 4), (-20, -20), (0, -27), (19, -20), (20, 4), (10, 22), (-10, 22)], True), ink, outline=False, shade_k=0, alpha=.85)
        for pts, w in (([(13, -20), (18, -38), (20, -54)], 9.5), ([(3, -24), (4, -46), (4, -63)], 10), ([(-8, -23), (-11, -42), (-13, -57)], 9.5), ([(-17, -16), (-26, -30), (-24, -41)], 8), ([(19, 2), (32, -6), (40, -18)], 10)):
            g.curve(pts, w, ink, .85)
    for x0, x1, y1 in ((-440, -492, 14), (-250, -300, 18), (110, 60, 20), (420, 466, 18)):          # dây rủ chưa buộc gì
        rope(g, [(x0, -8), ((x0 + x1) / 2 + 16, 14), (x1, y1)], 5, '#b69a62')
    with g.at(-364, 16):                # chậu hồ dán và chổi
        g.ellipse(0, -16, 42, 14, '#8a5a3c')
        g.path(smooth_path([(-42, -18), (-34, 6), (0, 12), (34, 6), (42, -18), (0, -8)], True), '#8a5a3c')
        g.ellipse(0, -18, 33, 8, '#efe6cf', width=2.6, shade_k=0)
        beam(g, 10, -20, 58, -66, 8, WOOD, 'chổi')


@asset('HC-WPN-032', 'Chòi gác bỏ trống, thanh chắn dựng ngược lên trời', era='WW2', basis=BASIS + 'chòi gỗ và thanh chắn ở lối ra khu phố hạn chế, châu Á và châu Âu, 1940–1945; sọc trơn, không hiệu', tags=('tien_canh', 'khung'), w=790, h=530)
def empty_post(g):
    shadow(g, -330, 40, 4, 26)
    shadow(g, 120, 290, 4, 22)
    cream, blue = '#ddd3b8', '#4f6478'
    # lòng chòi
    g.rect(-296, -330, 200, 330, '#3a3430', shade_k=0)
    for i in range(1, 5):
        g.line([(-296 + i * 40, -326), (-296 + i * 40, -4)], 2.4, '#262120')
    plank(g, -290, -70, 188, 14, WOOD, 'ghế')
    with g.at(-166, -70):               # phích nước, áo choàng để quên
        g.rect(-13, -54, 26, 54, '#8d3f36', r=5)
        g.rect(-9, -66, 18, 13, '#d8d2c2', r=3, width=3)
    cloth(g, [(-268, -290), (-244, -300), (-222, -286), (-206, -200), (-212, -112), (-240, -104), (-274, -116), (-282, -200)], '#5f6b58', [[(-250, -286), (-252, -200), (-248, -116)]])
    g.line([(-248, -304), (-248, -290)], 5, INK)
    for x in (-318, -112):              # hai má chòi sọc chéo
        p = skia.Path()
        p.addRect(rect_(x, -340, 38, 342))
        g.path(p, cream)
        with g.clip(p):
            for i in range(-1, 8):
                g.poly([(x - 4, -340 + i * 74), (x + 42, -376 + i * 74), (x + 42, -340 + i * 74), (x - 4, -304 + i * 74)], blue, outline=False, shade_k=0)
        g.c.drawPath(p, g.stroke_paint(INK, 4))
    g.rect(-318, -350, 244, 44, cream)
    g.poly([(-344, -342), (-196, -424), (-48, -342)], '#6d5140')
    g.line([(-326, -350), (-196, -422), (-66, -350)], 5, shade('#6d5140', .3), .6)
    # trụ và thanh chắn dựng đứng
    g.rect(172, -122, 44, 124, '#8d8f8c', r=3)
    g.rect(162, -4, 64, 10, '#6f716e', r=2)
    with g.at(194, -104, rot=-68):
        g.rect(-100, -13, 520, 26, cream, r=8)
        for i in range(6):
            g.poly([(-40 + i * 78, -13), (-4 + i * 78, -13), (-16 + i * 78, 13), (-52 + i * 78, 13)], RED, outline=False, shade_k=0)
        g.c.drawRoundRect(rect_(-100, -13, 520, 26), 8, 8, g.stroke_paint(INK, 4))
    g.ellipse(194, -104, 17, 17, '#6f716e')
    with g.at(153, -8):                 # quả đối trọng: chỉ là rọ đá
        g.rect(-34, -56, 62, 56, '#7c776d', r=7)
        for q in (-16, 6):
            g.line([(q, -54), (q, -2)], 3, INK, .6)
        g.line([(-32, -28), (26, -28)], 3, INK, .6)
    bird(g, 352, -492, 1.2, face=-1)
    tuft(g, 250, 6, 8, 54, key='a')
    tuft(g, -62, 6, 6, 40, key='b', spread=20)


# ---- [giá trưng bày trong kho]
@asset('HC-WPN-033', 'Hàng móc áo lớp học: năm mũ sắt quá rộng, năm đôi giày nhỏ', era='WW2', basis=BASIS + 'mũ sắt dáng chung treo giá móc trường làng, Trung Âu, mùa xuân 1945', tags=('gia_kho',), w=760, h=330)
def school_hooks(g):
    shadow(g, -350, 350, 4, 24)
    for x in (-338, 312):
        plank(g, x, -318, 26, 320, WOOD2, f'cột{x}')
    for i in range(3):
        plank(g, -346, -300 + i * 34, 692, 35, shade('#7f927f', (.06, -.05, .0)[i]), f'ván{i}')
    plank(g, -356, -318, 712, 20, WOOD, 'nóc', nails=1)
    plank(g, -350, -74, 700, 20, shade(WOOD, .08), 'ghế', nails=1)
    for i, x in enumerate((-262, -131, 0, 131, 262)):
        g.line([(x, -250), (x, -226), (x + 9, -222)], 8, INK)
        if i in (1, 4):                 # khăn len, cặp sách
            col = ('#b5533f', '#c79a3e')[i == 4]
            g.poly([(x + 22, -214), (x + 56, -214), (x + 58, -92), (x + 26, -92)], col, width=3.4)
            for q in (0, 1):
                g.line([(x + 25, -118 - q * 16), (x + 57, -118 - q * 16)], 6, '#efe5cb', cap='butt')
            for q in range(4):
                g.line([(x + 30 + q * 8, -90), (x + 30 + q * 8, -80)], 3.4, col)
        helmet(g, x + (0, 3, -2, 4, 0)[i], -196, 1.12, ('#667058', '#6e746c', '#5f6956', '#70705a', '#667058')[i], rot=(-9, 6, -3, 10, -6)[i], kind=(2, 1, 2, 1, 2)[i])
        for q in (-24, 20):
            shoe(g, x + q, -74, .86, ('#5a4032', '#7a4a34', '#3f3c42', '#6b4b35', '#54453a')[i], 1)


@asset('HC-WPN-034', 'Giá sáu xô cát đỏ, chiếc xẻng dài và tòa lâu đài cát', era='WW2', basis=BASIS + 'xô cát dập lửa của tổ gác phòng không khu phố, đảo Anh, 1940–1941', tags=('gia_kho',), w=640, h=360)
def sand_buckets(g):
    shadow(g, -250, 290, 4, 26)
    beam(g, 232, 2, 260, -330, 13, WOOD, 'cán xẻng')
    for s in (-1, 1):
        beam(g, s * 210 - 24, 2, s * 196, -334, 20, WOOD2, f'a{s}')
        beam(g, s * 210 + 24, 2, s * 196, -334, 20, shade(WOOD2, -.12), f'b{s}')
    for i, y in enumerate((-326, -168)):
        plank(g, -240, y, 480, 24, WOOD, f'xà{i}', nails=1)
        for j, x in enumerate((-138, 0, 138)):
            if i == 1 and j == 2:       # móc trống: xô này đang ở dưới đất
                g.curve([(x, y + 22), (x, y + 38), (x + 12, y + 40), (x + 14, y + 30)], 7, INK)
                continue
            with g.at(x, y + 30, rot=(2, -3, 1.5, -2, 3)[(i * 3 + j) % 5]):
                g.line([(0, -10), (0, 2)], 7, INK)
                bucket(g, 0, 104, 74, 62, shade(RED, (.05, -.06, .02)[j]), fill='#d9bd84')
    g.path(smooth_path([(214, -40), (232, -52), (254, -46), (262, 0), (238, 14), (208, 4)], True), '#7d858c')     # lưỡi xẻng
    with g.at(98, 4):                   # lâu đài cát trẻ con đắp
        sand = '#dcbf83'
        shadow(g, -104, 84, 4, 18)
        g.path(smooth_path([(-104, 4), (-70, -18), (0, -26), (60, -18), (88, 4), (0, 10)], True), sand)
        for x, h, w in ((-52, 58, 40), (34, 50, 36), (-8, 84, 44)):
            g.poly([(x - w * .5, -10), (x - w * .38, -h), (x + w * .38, -h), (x + w * .5, -10)], shade(sand, .1 if h > 80 else 0))
            for q in (-.28, .0, .28):
                g.rect(x + w * q - 5, -h - 9, 10, 11, sand, r=1, width=2.6, shade_k=0)
        g.line([(-8, -92), (-8, -126)], 4, WOOD2)
        g.poly([(-7, -126), (26, -116), (-7, -104)], '#f0ead8', width=2.6, shade_k=0)
        g.rect(-15, -32, 14, 22, '#8a6c3e', r=6, width=2.4, shade_k=0)
    bucket(g, -176, 6, 66, 56, shade(RED, .03), fill=None, rot=-7)
    leaf(g, -190, -52, -22, 1.2)
    leaf(g, -170, -54, 14, 1.5)


@asset('HC-WPN-035', 'Xe kéo trẻ con chất hộp mặt nạ, chiếc mặt nạ đỏ ngồi trên cùng', era='WW2', basis=BASIS + 'hộp bìa đựng mặt nạ phòng độc phát cho trẻ em, đảo Anh, 1938–1941; dáng ngoài', tags=('gia_kho',), w=520, h=370)
def mask_wagon(g):
    shadow(g, -170, 210, 4, 26)
    cord(g, [(-150, -70), (-206, -110), (-238, -176)], 7, '#7a8088')
    g.line([(-254, -170), (-220, -186)], 13)
    g.line([(-254, -170), (-220, -186)], 7, WOOD)
    box = '#c19a63'

    def carton(x, y, w, h, c, rot=0., lid=True):
        with g.at(x, y, rot=rot):
            g.rect(-w / 2, -h, w, h, c, r=2)
            if lid:
                g.rect(-w / 2 - 3, -h - 3, w + 6, 22, shade(c, .1), r=2, width=3.4)
            g.line([(-w * .14, -h - 2), (-w * .14, -2)], 3, '#efe5cb')
            g.line([(-w / 2 + 2, -h * .46), (w / 2 - 2, -h * .46)], 3, '#efe5cb')
            g.rect(w * .1, -h * .36, w * .28, h * .2, '#efe5cb', r=1, width=2, shade_k=0)
    for x, y, w, h, c, r in ((-86, -86, 88, 80, box, 0), (8, -86, 92, 84, shade(box, -.1), 0), (104, -86, 90, 78, shade(box, .06), 0), (-58, -168, 86, 76, shade(box, -.06), -3), (40, -172, 90, 78, shade(box, .1), 2)):
        carton(x, y, w, h, c, r)
    cord(g, [(76, -240), (128, -200), (134, -130), (120, -96)], 3.4, '#efe5cb')
    g.rect(-146, -100, 312, 46, '#456a86', r=6)
    g.rect(-150, -106, 320, 14, shade('#456a86', .18), r=5, width=3.4)
    for x in (-98, 116):
        spoked(g, x, -32, 34, '#d8d0bb', 6, .26, tyre='#33302e')
    with g.at(-14, -250, rot=-5):       # mặt nạ trẻ con: đỏ, mũi xanh, như mặt chuột
        m = '#c8443a'
        g.path(smooth_path([(-48, 0), (-54, -44), (-36, -82), (0, -94), (36, -82), (54, -44), (48, 0), (0, 12)], True), m)
        for q in (-24, 24):
            g.ellipse(q, -48, 18, 18, '#27343d', width=4)
            g.ellipse(q, -48, 13, 13, '#bcd3da', outline=False, shade_k=0)
            g.c.drawCircle(q - 4, -53, 4, g.paint('#ffffff', .9))
        g.path(smooth_path([(-9, -26), (9, -26), (16, -4), (0, 6), (-16, -4)], True), '#4f86ad', width=3)
        g.rect(-17, -8, 34, 30, '#8c9298', r=7, width=3.4)
        for q in (-6, 2, 10):
            g.line([(-11, q + 2), (11, q + 2)], 2, INK, .7)
        cord(g, [(-50, -40), (-70, -28), (-66, -6)], 4, '#e8dfc6')
    with g.at(196, 0):                  # búp bê vải cũng có hộp
        shadow(g, -30, 34, 4, 12)
        for q in (-9, 9):
            g.limb([(q, -30), (q * 1.4, -14), (q * 2.2, -2)], 11, 9, '#e6cba6')
        g.path(smooth_path([(-14, -66), (14, -66), (25, -24), (0, -18), (-25, -24)], True), '#5f86a0', width=3.2)
        g.ellipse(0, -82, 20, 19, '#e6cba6', width=3.2)
        g.path(smooth_path([(-21, -82), (-14, -104), (14, -104), (21, -82), (8, -92), (-8, -92)], True), '#8a4a2c', width=3)
        for q in (-7, 7):
            g.c.drawCircle(q, -82, 2.4, g.paint(INK))
        cord(g, [(-12, -66), (6, -46), (16, -36)], 2.6, '#efe5cb')
        g.rect(8, -40, 20, 18, box, r=1, width=2.4)


@asset('HC-WPN-036', 'Đống củi bạch dương, vài khẩu súng xếp lẫn như củi khô', era='WW2', basis=BASIS + 'súng dài kiểu cũ và củi bạch dương xếp giá, Na Uy, 1942–1945', tags=('gia_kho',), w=700, h=330)
def woodpile(g):
    snow(g, -340, 340, 22, '036')
    bark, core = '#e6e2d8', '#d8b27c'
    rnd = random.Random('củi')
    for x in (-306, -14, 286):
        plank(g, x, -286, 20, 290, WOOD2, f'cột{x}')
    for r in range(5):                  # nửa trái: thấy đầu khúc củi
        for i in range(5):
            x, y = -258 + i * 53 + (r % 2) * 14 - 6, -26 - r * 48
            R = 25 + rnd.uniform(-3, 2)
            if x > -26:
                continue
            g.ellipse(x, y, R, R, bark)
            g.ellipse(x, y, R * .80, R * .80, core, width=2.4, shade_k=0)
            g.c.drawCircle(x + 1, y, R * .46, g.stroke_paint(shade(core, -.35), 2))
            g.c.drawCircle(x + 1, y, R * .14, g.paint(shade(core, -.5)))
    for r in range(6):                  # nửa phải: củi nằm dọc và súng lẫn vào
        y = -22 - r * 41
        if r in (1, 3, 4):
            with g.at(268 if r != 3 else 12, y + 9, rot=-90 if r != 3 else 90):
                k = 256 / 228
                g.rect(-5, -252, 10, 130, STEEL, r=3, width=3)
                g.path(smooth_path([(-19 * k, 0), (13 * k, -5), (12 * k, -52), (5 * k, -82), (7 * k, -190), (0, -198), (-8 * k, -190), (-8 * k, -90), (-16 * k, -62)], True), ('', '#7d5233', '', '#8f6340', '#70462c')[r], width=3.6)
                g.rect(-10, -150, 20, 7, shade(STEEL, .15), r=2, width=2.4)
                g.curve([(-8, -20), (-4, -60), (0, -100)], 2.4, '#c89a6c', .7)
            continue
        g.rect(8, y - 21, 278, 41, bark, r=17)
        for _ in range(9):
            u, v = rnd.uniform(24, 250), y + rnd.uniform(-14, 14)
            g.line([(u, v), (u + rnd.uniform(8, 24), v)], 3.4, '#4a443f', .85)
        g.ellipse(278, y, 9, 19, core, width=3)
    g.path(smooth_path([(-322, -270), (-300, -306), (-160, -298), (-20, -316), (120, -298), (260, -312), (316, -290), (310, -264), (200, -258), (60, -262), (-100, -254), (-250, -262)], True), '#eef3f7', outline='#8b9aad', width=3)
    bird(g, 96, -302, 1.3, '#6b5f55', '#c8573a', -1)


@asset('HC-WPN-037', 'Giá treo máy bay gỗ đen để học nhận dạng, lẫn một chiếc gấp giấy', era='WW2', basis=BASIS + 'mô hình gỗ sơn đen dùng tập nhận bóng máy bay, đảo Anh, 1939–1944; dáng gộp chung, không hiệu', tags=('gia_kho',), w=760, h=470)
def plane_mobile(g):
    for s in (-1, 1):
        shadow(g, s * 320 - 60, s * 320 + 60, 4, 16)
        beam(g, s * 320 - 44, 2, s * 320, -440, 18, WOOD2, f'a{s}')
        beam(g, s * 320 + 44, 2, s * 320, -440, 18, shade(WOOD2, -.12), f'b{s}')
    plank(g, -362, -458, 724, 24, WOOD, 'xà', nails=1)

    def plane(x, L, rot, kind, i):
        q = 3 * math.sin(g.t * .8 + i * 1.7)
        with g.at(x, -436, rot=q):
            g.line([(0, 0), (0, L)], 2.6, '#e8e0cc')
            with g.at(0, L, rot=rot):
                c = '#2b2f36'
                if kind == 'giay':      # máy bay gấp giấy báo
                    g.poly([(-52, 8), (58, 0), (-46, -30)], '#ece3c6', width=3)
                    g.poly([(-52, 8), (58, 0), (-34, 26)], '#d6cbaa', width=3)
                    for u in range(3):
                        g.line([(-34 + u * 6, -14 + u * 5), (-6 + u * 8, -8 + u * 4)], 1.8, '#6b6455', .8)
                    return
                n = (0, 2, 4)[kind]
                W = (74, 98, 112)[kind]
                g.path(smooth_path([(16, -6), (6, -W), (-10, -W - 4), (-20, -8), (-20, 8), (-10, W + 4), (6, W), (16, 6)], True), c, width=3)
                g.path(smooth_path([(72, 0), (48, -11), (0, -12), (-62, -5), (-70, 0), (-62, 5), (0, 12), (48, 11)], True), shade(c, .06), width=3)
                g.path(smooth_path([(-50, 0), (-60, -32), (-72, -33), (-70, 0), (-72, 33), (-60, 32)], True), c, width=3)
                for e in range(n):
                    y = (e // 2 * 34 + 34) * (1 if e % 2 else -1)
                    g.rect(-8, y - 6, 34, 12, shade(c, .12), r=5, width=2.6)
                g.curve([(48, -5), (10, -6), (-30, -3)], 2.6, '#7d8792', .8)
    plane(-196, 128, -32, 1, 0)
    plane(-92, 262, 22, 0, 1)
    plane(34, 146, -8, 2, 2)
    plane(134, 276, -24, 'giay', 3)
    plane(196, 112, 38, 0, 4)
    with g.at(-10, 4):                  # ghế đẩu, dao gọt, phoi gỗ
        shadow(g, -64, 64, 4, 14)
        for q in (-40, 40):
            g.poly([(q - 5, -66), (q + 5, -66), (q * 1.25 + 5, 0), (q * 1.25 - 5, 0)], WOOD2, width=3.2)
        plank(g, -58, -80, 116, 16, WOOD, 'ghế')
        g.path(smooth_path([(-30, -82), (-6, -92), (22, -86), (30, -82)], True), '#2b2f36', width=3)
        for i, x in enumerate((-56, -30, 8, 44, 70)):
            g.curve([(x, 2), (x + 8, -8 - i % 2 * 4), (x + 16, -2), (x + 9, 2)], 3.4, '#dcb67d')


@asset('HC-WPN-038', 'Tủ kính bảo tàng: mũ bẹp, bi đông, và một đế trống', era='WW2', basis=BASIS + 'hiện vật đời lính trong tủ kính bảo tàng địa phương, cuối thế kỷ XX; đồ bẹp, rỗng', tags=('gia_kho',), w=560, h=430)
def vitrine(g):
    shadow(g, -240, 240, 4, 26)
    base = '#4a4f59'
    g.rect(-226, -128, 452, 128, base, r=3)
    g.rect(-238, -146, 476, 22, shade(base, .16), r=3)
    g.rect(-204, -20, 408, 20, shade(base, -.4), r=2, width=3)
    with g.at(0, -76):                  # bảng chú thích, chữ chỉ là vạch
        g.rect(-70, -24, 140, 48, '#e9e3d2', r=2, width=3, shade_k=0)
        for i, w in enumerate((60, 112, 98)):
            g.line([(-56, -11 + i * 12), (-56 + w, -11 + i * 12)], 3, '#6d675c')
    g.rect(-220, -394, 440, 250, '#c4d6dc', r=2, alpha=.30, shade_k=0, outline=False)
    g.poly([(-150, -166), (-160, -386), (-60, -386), (-70, -166)], '#fff4cf', outline=False, shade_k=0, alpha=.22)
    g.poly([(-60, -166), (-20, -386), (30, -386), (70, -166)], '#fff4cf', outline=False, shade_k=0, alpha=.22)
    g.poly([(94, -166), (120, -386), (160, -386), (196, -166)], '#fff4cf', outline=False, shade_k=0, alpha=.22)
    for x, h in ((-124, 54), (12, 84), (140, 40)):          # ba đế
        g.rect(x - 52, -148 - h, 104, h + 2, '#efe9da', r=2)
    helmet(g, -124, -211, .95, '#75705f', rot=-5, kind=1)
    for x, y, rx, ry in ((-150, -240, 13, 7), (-112, -252, 10, 6), (-100, -226, 12, 5), (-134, -222, 9, 4)):          # gỉ loang
        g.ellipse(x, y, rx, ry, '#a2593a', outline=False, shade_k=0, alpha=.75)
    g.curve([(-136, -262), (-124, -254), (-112, -258)], 3.4, '#3b372f', .8)
    with g.at(12, -232):                # bi đông vải và chiếc thìa
        g.ellipse(-8, -34, 31, 35, '#7a7458')
        g.rect(-15, -82, 15, 18, '#8e9499', r=3, width=3)
        cord(g, [(-38, -46), (-46, -10), (-30, -1)], 4.5, LEATHER)
        g.line([(36, -4), (36, -48)], 8, INK)
        g.line([(36, -4), (36, -48)], 4, '#c3c7c9')
        g.ellipse(36, -58, 8.5, 13, '#c3c7c9', width=3)
    g.path(smooth_path([(112, -190), (126, -196), (152, -196), (170, -189), (150, -186), (128, -186)], True), '#cfc7b3', outline=False, shade_k=0)     # đế trống còn vết nhạt
    tag(g, 140, -186, 1.05, 3)
    for x in (-222, 222):
        g.line([(x, -146), (x, -396)], 11, INK, cap='butt')
        g.line([(x, -146), (x, -396)], 5, '#aeb6bb', cap='butt')
    g.rect(-232, -412, 464, 22, base, r=3)
    for q in ((-190, -190, -120, -376), (-160, -190, -104, -340)):
        g.line([(q[0], q[1]), (q[2], q[3])], 5, '#ffffff', .35)
    with g.at(196, -232, rot=14, scale=.62):            # dấu tay trẻ con in trên kính
        for u, v in ((-14, -26), (-5, -33), (5, -32), (14, -24)):
            g.line([(u * .5, 0), (u, v)], 8, '#ffffff', .55)
        g.c.drawCircle(0, 5, 11, g.paint('#ffffff', .55))
        g.line([(8, 6), (20, -6)], 8, '#ffffff', .55)


# ---- [bóng xa ở chân trời]
@asset('HC-WPN-039', 'Khí cầu chắn neo trên mái phố như đàn voi ngủ đứng, bóng xa', era='WW2', basis=BASIS + 'khí cầu neo dây trên phố cảng, đảo Anh, 1940–1941; bóng xa', tags=('bong_xa',), w=1620, h=780)
def balloon_herd(g):
    def blimp(x, y, s, c, face, ground):
        q = 6 * math.sin(g.t * .5 + x)
        y += q
        g.line([(x, y + 30 * s), (x + 10, ground)], 2.2, c, .8)
        with g.at(x, y, rot=-7 * face + q * .3, scale=s):
            g.c.scale(face, 1)
            flat(g, [(-120, 6), (-96, -38), (-30, -54), (50, -40), (104, -14), (112, 4), (90, 22), (20, 42), (-60, 42), (-106, 28)], c)
            flat(g, [(70, -20), (112, -66), (150, -64), (136, -20), (104, 6)], c)
            flat(g, [(66, 10), (110, 2), (156, 26), (140, 48), (96, 40)], c)
            flat(g, [(40, 26), (88, 34), (104, 74), (74, 80), (46, 56)], c)
            g.c.drawPath(smooth_path([(-100, -28), (-30, -46), (44, -34), (20, -22), (-50, -26)], True), g.paint('#ffffff', .16))
    blimp(330, -600, .62, FAR3, 1, -120)
    blimp(-120, -540, .74, FAR3, 1, -150)
    for x, y, w, h in ((-700, 0, 220, 76), (-520, 0, 220, 170), (-320, 0, 250, 140), (-90, 0, 230, 190), (120, 0, 260, 150), (360, 0, 190, 210), (530, 0, 180, 92)):           # dãy nhà xa
        flat(g, [(x, 8), (x, -h + 40), (x + w * .5, -h - 10), (x + w, -h + 40), (x + w, 8)], FAR3, False)
        g.c.drawRect(rect_(x + w * .7, -h - 14, 20, 50), g.paint(FAR3))
    blimp(-480, -610, 1.0, FAR, 1, -100)
    blimp(130, -430, 1.12, FAR, 1, -90)
    blimp(560, -500, .92, FAR, 1, -90)
    rnd = random.Random('phố')
    x = -750
    while x < 740:                      # mái phố gần, ống khói đôi
        w = rnd.choice((118, 134, 150))
        k = min(1., (770 - abs(x + w / 2)) / 330)            # phố thấp dần rồi tan vào mặt đất ở hai đầu
        h = rnd.uniform(74, 112) * k
        flat(g, [(x, 12), (x, -h), (x + w * .5, -h - 44 * k), (x + w, -h), (x + w, 12)], FAR2, False)
        for q in (.14, .80):
            g.c.drawRect(rect_(x + w * q - 9, -h - 48 * k, 22, 52 * k), g.paint(FAR2))
            g.c.drawRect(rect_(x + w * q - 12, -h - 52 * k, 28, 7), g.paint(FAR2))
        x += w
    ridge(g, -800, 800, [(-600, -14), (-200, -20), (240, -20), (620, -14)], FAR2, 14)
    g.c.drawRect(rect_(-214, -86, 15, 18), g.paint('#e8c66f', .85))      # một ô cửa còn sáng đèn


@asset('HC-WPN-040', 'Đoàn tàu hàng nối đuôi có tàu hộ tống, im lìm ở chân trời', era='WW2', basis=BASIS + 'đoàn tàu buôn và tàu nhỏ đi kèm trên Bắc Đại Tây Dương, 1940–1943; bóng xa, dáng gộp chung', tags=('bong_xa',), w=1800, h=330)
def convoy(g):
    def freighter(x, s, c, y=0.):
        b = 2.5 * math.sin(g.t * .7 + x)
        with g.at(x, y + b, rot=.5 * math.sin(g.t * .5 + x), scale=s):
            smoke(g, 4, -122, 7, 190, -44, 11, 46, c, .5, .12)
            flat(g, [(-180, -40), (-162, -40), (-156, -32), (150, -32), (160, -48), (190, -48), (168, 6), (-166, 6)], c, False)
            g.c.drawRect(rect_(-34, -76, 74, 46), g.paint(c))
            g.c.drawRect(rect_(-22, -92, 46, 20), g.paint(c))
            flat(g, [(-6, -90), (-4, -126), (18, -126), (20, -90)], c, False)
            g.c.drawRect(rect_(-164, -62, 34, 26), g.paint(c))
            for q in (-100, 98):
                g.line([(q, -30), (q, -126)], 5, c)
                g.line([(q, -48), (q - 40, -104)], 3, c)
                g.line([(q, -48), (q + 40, -104)], 3, c)
                g.line([(q, -122), (q - 40, -104)], 1.6, c)
                g.line([(q, -122), (q + 40, -104)], 1.6, c)
    for x, s, c in ((-620, .50, FAR3), (-290, .46, FAR3), (30, .50, FAR3), (350, .46, FAR3), (640, .50, FAR3)):
        freighter(x, s, c, -30)
    freighter(-560, 1., FAR)
    freighter(20, 1.08, FAR)
    freighter(600, .98, FAR)
    with g.at(-196, 10 + 2 * math.sin(g.t * .9), rot=-.8):          # tàu nhỏ hộ tống: thon, cột cao, không khí tài
        flat(g, [(-96, -34), (-50, -28), (86, -24), (102, -20), (92, 6), (-82, 6)], FAR2, False)
        g.c.drawRect(rect_(-36, -58, 50, 32), g.paint(FAR2))
        g.c.drawRect(rect_(-24, -72, 26, 16), g.paint(FAR2))
        flat(g, [(24, -26), (26, -64), (42, -64), (44, -26)], FAR2, False)
        g.line([(-2, -70), (-2, -122)], 4, FAR2)
        g.line([(-16, -106), (12, -106)], 3, FAR2)
        smoke(g, 34, -66, 6, 130, -26, 8, 28, FAR2, .5, .12)
    p = skia.Path()                     # mặt biển
    p.moveTo(-880, 26)
    for i in range(45):
        x = -880 + i * 40
        p.lineTo(x, 2 + 4 * math.sin(i * 1.3 + g.t * .8))
    p.lineTo(880, 26)
    p.close()
    g.c.drawPath(p, g.paint(FAR2))
    for i in range(9):
        x = -760 + i * 190
        g.line([(x, 12), (x + 70, 12)], 2.4, FAR3, .8)


@asset('HC-WPN-041', 'Đoàn xe xích bịt bạt qua làng, tấm ga trắng vướng trên mũi xe đầu', era='WW2', basis=BASIS + 'xe xích phủ bạt đi qua làng, Trung Âu, tháng 4 năm 1945; bóng xa, dáng gộp chung', tags=('bong_xa',), w=1500, h=520)
def tarped_column(g):
    ridge(g, -740, 740, [(-560, -60), (-300, -104), (0, -70), (320, -118), (580, -70)], FAR3)
    # làng: tháp chuông mái củ hành, nhà
    flat(g, [(-120, 8), (-120, -270), (-20, -270), (-20, 8)], FAR3, False)
    flat(g, [(-126, -266), (-128, -300), (-96, -330), (-78, -372), (-70, -430), (-62, -372), (-44, -330), (-12, -300), (-14, -266)], FAR3)
    g.line([(-70, -426), (-70, -462)], 3.4, FAR3)
    g.c.drawRect(rect_(-80, -244, 20, 32), g.paint('#aab2bb', .7))
    for x, w, h in ((-330, 190, 120), (-10, 210, 136), (210, 170, 104), (-560, 200, 98), (420, 180, 116)):
        flat(g, [(x, 8), (x, -h), (x + w * .5, -h - 62), (x + w, -h), (x + w, 8)], FAR3, False)
    ridge(g, -750, 750, [(-500, -20), (-160, -12), (200, -18), (520, -10)], FAR2, 14)

    def crawler(x, s, sheetd=False):
        j = 1.2 * math.sin(g.t * 9 + x)
        with g.at(x, -8, scale=s):
            flat(g, [(-120, -10), (-132, -30), (-112, -48), (112, -48), (134, -32), (120, -8), (96, 2), (-96, 2)], FAR2)
            for q in range(-88, 89, 35):
                g.c.drawCircle(q, -20, 12, g.paint(FAR))
                g.c.drawCircle(q, -20, 4, g.paint(FAR2))
            with g.at(0, j):            # đống bạt to che kín, buộc dây
                flat(g, [(-120, -42), (-112, -80), (-72, -98), (-44, -138), (20, -148), (56, -130), (76, -96), (108, -86), (124, -46)], FAR2)
                for a, b in ((-54, -128), (24, -146)):
                    g.curve([(a, b + 6), (a - 7, -92), (a + 4, -46)], 3, FAR, .9)
                if sheetd:              # tấm ga trắng quấn vào mũi xe, bay về sau
                    w = 9 * math.sin(g.t * 2.2)
                    ga = smooth_path([(-130, -84), (-100, -104), (-46, -128 + w * .4), (20, -126 + w), (92, -150 + w * 1.4), (104, -112 + w * 1.4), (40, -90 + w), (-20, -72 + w * .6), (-70, -58), (-122, -40)], True)
                    g.path(ga, '#f1ede2', outline=False, shade_k=0)
                    with g.clip(ga):    # ga kẻ sọc xanh của nhà quê, để không lẫn với tuyết
                        for q in range(-2, 9):
                            g.curve([(-160 + q * 34, -20), (-138 + q * 34, -84 + w * .5), (-108 + q * 34, -170 + w)], 7, '#6f8fae')
                    g.curve([(-150, -92), (-60, -146 + w * .4), (40, -146 + w), (128, -176 + w * 1.4)], 3, FAR2)          # sợi dây phơi đứt kéo theo
                    for u, v in ((-100, -112), (-6, -140 + w * .8), (86, -160 + w * 1.4)):
                        g.c.drawRect(rect_(u - 3, v, 7, 18), g.paint('#c9874f'))
        for i in range(5):              # bụi đường
            k = (i / 5 + g.t * .35) % 1
            g.ellipse(x + (120 + 120 * k) * s, -14 - 26 * k, 28 + 34 * k, 13 + 16 * k, FAR3, outline=False, shade_k=0, alpha=.34 * (1 - k))
    crawler(540, .78)
    crawler(230, .9)
    crawler(-130, 1.0)
    crawler(-520, 1.12, True)


@asset('HC-WPN-042', 'Cầu sắt gãy nhịp bên chòi gác trống, người gánh hàng đi vòng dưới bãi', era='WW2', basis=BASIS + 'cầu giàn thép gãy nhịp và chòi canh ven sông, châu Á, 1940–1945; bóng xa', tags=('bong_xa',), w=1500, h=470)
def broken_bridge(g):
    ridge(g, -740, 740, [(-600, -70), (-380, -120), (-120, -66), (180, -96), (460, -140), (660, -84)], FAR3, 10)

    def span(x0, y0, x1, y1, n, c=FAR):
        d, a = math.dist((x0, y0), (x1, y1)), math.degrees(math.atan2(y1 - y0, x1 - x0))
        with g.at(x0, y0, rot=a):
            g.line([(0, 0), (d, 0)], 12, c)
            g.line([(d / n * .5, -86), (d - d / n * .5, -86)], 8, c)
            for i in range(n):
                u = d / n * i
                g.line([(u, 0), (u + d / n * .5, -86)], 6, c)
                g.line([(u + d / n * .5, -86), (u + d / n, 0)], 6, c)
                if i:
                    g.line([(u, 0), (u, -86)], 3.4, c)
    for x in (-700, -330, 330, 700):    # trụ
        flat(g, [(x - 30, 14), (x - 22, -174), (x + 22, -174), (x + 30, 14)], FAR2, False)
        g.c.drawRect(rect_(x - 30, -184, 60, 14), g.paint(FAR2))
    span(-700, -188, -330, -188, 4)
    span(330, -188, 700, -188, 4)
    span(-322, -190, 14, 4, 4)          # nhịp gãy chúi xuống nước
    g.line([(322, -190), (268, -184), (248, -150)], 6, FAR)
    for q in (300, 282):
        g.line([(q, -188), (q - 6, -138)], 2.4, FAR)
    # chòi canh chân cao, cửa trống, thang gãy
    with g.at(520, 2):
        for q in (-44, 44):
            g.line([(q * 1.3, 8), (q, -250)], 8, FAR2)
        g.line([(-52, -90), (50, -170)], 4, FAR2)
        g.line([(52, -90), (-50, -170)], 4, FAR2)
        g.c.drawRect(rect_(-60, -262, 120, 14), g.paint(FAR2))
        for q in (-52, 0, 52):
            g.line([(q, -258), (q, -330)], 7, FAR2)
        g.c.drawRect(rect_(-56, -292, 112, 36), g.paint(FAR2))
        flat(g, [(-84, -326), (0, -384), (84, -326)], FAR2, False)
        g.line([(66, -250), (86, -120)], 4, FAR2)
        g.line([(80, -250), (98, -132)], 4, FAR2)
        for i in range(4):
            g.line([(68 + i * 5, -230 + i * 32), (82 + i * 5, -230 + i * 32)], 3, FAR2)
        for i, (u, v) in enumerate(((-40, -392), (18, -396))):
            g.curve([(u - 12, v), (u - 4, v + 6), (u, v + 2), (u + 4, v + 6), (u + 12, v)], 3, FAR2)
    ridge(g, -750, 750, [(-560, -26), (-300, -8), (-60, 4), (160, 2), (420, -16), (640, -26)], FAR2, 18)
    for i in range(5):                  # mặt nước quanh nhịp gãy
        g.line([(-60 + i * 44, 2 + (i % 2) * 5), (-26 + i * 44, 2 + (i % 2) * 5)], 3, '#aab2bb', .8)
    for i, (x, s) in enumerate(((-430, .92), (-520, .86), (-240, .9))):
        man(g, x + 6 * math.sin(g.t * .4), -14 if i < 2 else -4, s, '#262d38', 'ganh' if i != 1 else 'bao', step=4 * math.sin(g.t * 3 + i))


@asset('HC-WPN-043', 'Lô cốt nghiêng trên bãi biển, cừu gặm cỏ trên nóc', era='WW2', basis=BASIS + 'công sự bê tông bỏ không trên bờ biển Tây Âu, sau 1945; bóng xa', tags=('bong_xa',), w=1500, h=480)
def sheep_bunker(g):
    p = skia.Path()
    p.addRect(rect_(-740, -40, 1480, 54))
    g.c.drawPath(p, g.paint('#8794a3', .8))
    for i in range(12):
        x = -720 + (i * 127) % 1380
        g.line([(x, -32 + (i % 4) * 9), (x + 74, -32 + (i % 4) * 9)], 2.4, '#c5ced6', .7)
    ridge(g, -745, 745, [(-640, -50), (-440, -112), (-160, -140), (140, -112), (380, -70), (620, -26)], FAR, 14)
    with g.at(-90, -78, rot=-5, scale=1.36):        # khối bê tông: mái vát, khe ngang tối
        flat(g, [(-270, 30), (-250, -92), (-190, -128), (170, -128), (236, -96), (256, 30)], FAR2, False)
        flat(g, [(-264, -88), (-196, -138), (176, -138), (248, -94), (240, -84), (-256, -76)], '#4b5663', False)
        g.c.drawRect(rect_(-150, -70, 262, 24), g.paint('#1c222b'))
        g.line([(-150, -45), (112, -45)], 5, FAR)
        for x in (-206, 176):
            g.curve([(x, -80), (x + 8, -40), (x - 4, 10)], 3, '#262d37', .8)
        rnd = random.Random('cỏ nóc')
        for i in range(26):
            x = -190 + i * 14.5
            h = rnd.uniform(9, 22)
            g.line([(x, -136), (x + rnd.uniform(-7, 7), -136 - h)], 3.4, FAR2)

        def lamb(x, s, eat, face=1):
            with g.at(x, -138, scale=s):
                g.c.scale(face, 1)
                for q in (-20, -10, 12, 21):
                    g.line([(q, -20), (q, 0)], 4.6, '#262d37')
                for u, v, r in ((-20, -34, 14), (-6, -40, 16), (10, -39, 15), (20, -32, 12), (0, -28, 16), (-14, -26, 12)):
                    g.c.drawCircle(u, v, r, g.paint('#d9dcdc'))
                hx, hy = (38, -12) if eat else (34, -48)
                g.line([(24, -36), (hx, hy)], 9, '#262d37')
                g.ellipse(hx + 4, hy + 2, 10, 6.5, '#262d37', rot=50 if eat else 20, outline=False, shade_k=0)
        k = math.sin(g.t * .9)
        lamb(-128, 1.2, True, -1)
        lamb(4, 1.3, k > .2, 1)
        lamb(132, 1.16, True, -1)
    ridge(g, -745, 745, [(-600, -14), (-380, -36), (-180, -22), (60, -44), (320, -26), (600, -8)], FAR2, 16)
    with g.at(540, -20, rot=8):         # khối nhỏ đã trượt xuống cát
        flat(g, [(-70, 26), (-62, -44), (-36, -60), (40, -58), (66, -34), (70, 26)], FAR2, False)
        g.c.drawRect(rect_(-34, -36, 62, 12), g.paint('#1c222b'))
    man(g, 366, -30, .8, '#262d37', step=3 * math.sin(g.t * 3))
    for u, v in ((330, -400), (412, -366), (-520, -360)):
        g.curve([(u - 16, v), (u - 6, v + 8), (u, v + 3), (u + 6, v + 8), (u + 16, v)], 3.4, FAR2)


# ---- [bỏ lại sau biến cố]
@asset('HC-WPN-044', 'Mũ sắt thành nồi cháo treo trên ba que, thìa gỗ còn cắm', era='WW2', basis=BASIS + 'mũ sắt cũ dùng làm nồi trong nhà dân, châu Á, 1945–1946', tags=('bo_lai',), w=460, h=390)
def porridge_helmet(g):
    shadow(g, -170, 180, 4, 26)
    beam(g, 20, -10, 6, -360, 14, shade(WOOD2, -.12), 'q3')
    for i in range(4):                  # củi và than
        beam(g, -96 + i * 14, -6 - i * 3, 74 + i * 14, -16 + (i % 2) * 14, 15, shade(WOOD2, -.1 * i), f'c{i}')
    for i, (x, r) in enumerate(((-96, 24), (-54, 20), (60, 21), (102, 26), (4, 22), (-22, 18), (34, 17))):
        g.path(smooth_path([(x - r, 6), (x - r * .8, -r * .9), (x + r * .1, -r * 1.2), (x + r * .9, -r * .7), (x + r, 6)], True), shade('#84858a', (-.1, .1, 0, -.15)[i % 4]))
    g.glow(0, -34, 74, '#ff9a3c', .5 + .1 * math.sin(g.t * 5))
    for i, (x, h) in enumerate(((-26, 34), (0, 48), (24, 30))):
        k = h * (1 + .16 * math.sin(g.t * 7 + i * 2))
        g.path(smooth_path([(x - 13, -24), (x - 9, -24 - k * .5), (x + 2, -24 - k), (x + 11, -24 - k * .45), (x + 13, -24)], True), '#f39a3a', width=2.6, shade_k=0)
        g.path(smooth_path([(x - 6, -24), (x + 1, -24 - k * .55), (x + 6, -24)], True), '#ffe08a', outline=False, shade_k=0)
    beam(g, -156, 6, 34, -372, 15, WOOD2, 'q1')
    beam(g, 164, 6, -28, -374, 15, shade(WOOD2, .12), 'q2')
    for y in (-332, -322):
        rope(g, [(-20, y), (2, y + 5), (24, y)], 6)
    # mũ sắt lật ngửa: đúng dáng mũ trên cọc rào của mã 045, treo bằng chính quai cằm da
    quai = [(-72, -168), (-40, -244), (-4, -318)], [(74, -176), (42, -248), (6, -318)]
    cord(g, quai[0], 9, '#8a5a36')
    with g.at(0, -150, rot=-5, scale=1.62):
        vo = smooth_path([(-50, -8), (-52, 18), (-37, 50), (0, 64), (37, 52), (53, 20), (51, -8)], True)
        g.path(vo, '#6d7a5c')
        with g.clip(vo):                # sơn tróc, vết lõm, muội khói dưới đáy
            g.c.drawOval(rect_(-44, 40, 88, 44), g.paint('#25241f', .55, 8))
            for x, y, w in ((-34, 14, 13), (24, 26, 10), (2, 8, 7)):
                g.c.drawOval(rect_(x, y, w, w * .6), g.paint('#a9aa9a', .75))
            g.curve([(18, 10), (28, 16), (40, 14)], 2.6, '#434c39', .9)
        g.curve([(-45, 4), (-41, 26), (-27, 45)], 3.2, '#aab795', .7)
        for x in (-30, 32):             # đinh tán giữ lòng mũ
            g.ellipse(x, 4, 3.4, 3.4, '#4b5540', width=1.8, shade_k=0)
        g.path(smooth_path([(-50, -8), (-54, -9), (-54, -1), (-46, 2), (0, 8), (50, 1), (66, -4), (71, -13), (51, -8), (0, 2)], True), '#7d8b6a', width=3)          # vành ngắn, lưỡi trai chìa ra một bên
        g.ellipse(0, -9, 50, 11, '#3b3229', width=3, shade_k=0)
        for x, k in ((-35, -16), (-18, -8), (0, 0), (18, 8), (35, 16)):          # lòng lót da: các múi tam giác quanh miệng
            y = -9 - 11 * math.sqrt(1 - (x / 50) ** 2)
            g.poly([(x - 9, y + 1), (x + 9, y + 1), (x - k * .35, y + 11)], '#b98a57', width=2, shade_k=0)
        g.ellipse(0, -4.6, 41, 5.6, '#f3e8ca', width=2, shade_k=0)
        for x, y in ((-20, -5), (6, -3), (22, -6)):
            g.c.drawCircle(x, y, 1.8, g.paint('#8fa35a'))
    cord(g, quai[1], 9, '#8a5a36')
    with g.at(46, -240, rot=-27):       # khóa quai
        g.rect(-10, -13, 20, 26, '#d9b45e', r=3, width=3)
        g.rect(-5, -7, 10, 14, '#8a5a36', r=1, width=2, shade_k=0)
    cord(g, [(8, -314), (26, -296), (22, -268)], 7, '#8a5a36')      # đầu quai thừa thò xuống
    beam(g, 10, -160, 60, -236, 9, '#c49a62', 'thìa')
    for i in range(3):                  # hơi nóng
        k = (i / 3 + g.t * .3) % 1
        g.curve([(-34 + i * 16, -176 - 50 * k), (-42 + i * 16, -196 - 50 * k), (-30 + i * 16, -218 - 50 * k)], 5, '#ffffff', .55 * (1 - k))
    for x, c in ((-196, '#e6dcc4'), (196, '#c9d4d2'), (166, '#e6dcc4')):         # bát chờ
        g.path(smooth_path([(x - 22, -20), (x - 15, 2), (x, 5), (x + 15, 2), (x + 22, -20), (x, -15)], True), c, width=3.2)
        g.ellipse(x, -20, 22, 5.5, shade(c, -.3), width=2.6, shade_k=0)


@asset('HC-WPN-045', 'Mũ sắt úp trên cọc rào, chim sẻ đậu', era='WW2', basis=BASIS + 'mũ sắt treo hàng rào vườn, Trung Âu, sau tháng 5 năm 1945', tags=('bo_lai',), w=560, h=360)
def fence_helmet(g):
    shadow(g, -260, 260, 4, 20)
    for y in (-150, -66):
        beam(g, -264, y + 4, 264, y - 4, 18, shade(WOOD, -.12), f'x{y}')
    for i, x in enumerate((-232, -172, -112, -52, 74, 134, 194, 246)):
        h = 186 + (i * 37 % 22)
        with g.at(x, 4, rot=(1, -2, 0, 2, -1, 3, 12, -1)[i]):
            g.poly([(-17, 0), (-17, -h), (0, -h - 22), (17, -h), (17, 0)], shade('#a08a68', (.05, -.08, .1, -.02)[i % 4]))
            g.line([(-6, -14), (-5, -h + 10)], 1.8, '#5b4a34', .6)
            g.line([(7, -40), (6, -h + 30)], 1.8, '#5b4a34', .5)
    beam(g, 11, 6, 11, -236, 26, WOOD2, 'cọc')
    helmet(g, 12, -230, 1.24, '#69725f', rot=7, kind=1)
    cord(g, [(-44, -232), (-52, -196), (-40, -172)], 4, LEATHER)
    bird(g, 8, -309 + 1.5 * math.sin(g.t * 2), 1.25)
    bird(g, -172, -202, 1.05, '#7a6650', face=1)
    for i in range(6):                  # dây leo trèo lên cọc
        t = i / 5
        x, y = 11 + 22 * math.sin(i * 1.9), -14 - 178 * t
        leaf(g, x, y, 60 if i % 2 else -60, 1.05, '#6f8f4a')
    g.curve([(2, 2), (30, -50), (-4, -104), (28, -158), (8, -196)], 3.4, '#4f6b34')
    bloom(g, 28, -158, 0, 0, '#d9705a', 12)
    bloom(g, -8, -100, 0, 0, '#d9705a', 11)
    for x, k in ((-236, 'a'), (-80, 'b'), (110, 'c'), (222, 'd')):
        tuft(g, x, 8, 9, 62, key=k)


@asset('HC-WPN-046', 'Vòng bao cát thành vườn cà chua', era='WW2', basis=BASIS + 'ụ bao cát cũ giữ lại làm bồn trồng rau trong thành phố, châu Âu, 1945–1947', tags=('bo_lai',), w=850, h=350)
def tomato_ring(g):
    shadow(g, -350, 350, 6, 34)
    rnd = random.Random('vườn')
    for i, x in enumerate((-216, -108, 0, 108, 216)):        # dàn cà chua
        h = (208, 262, 236, 282, 220)[i]
        beam(g, x, -60, x + (6, -5, 4, -6, 3)[i], -60 - h, 9, '#b98d52', f'cọc{i}')
        g.curve([(x + 6, -70), (x - 8, -60 - h * .4), (x + 6, -60 - h * .85)], 5, '#4f7236')
        for j in range(8):
            y = -96 - j * h * .105
            leaf(g, x + (4 if j % 2 else -4), y, (62 if j % 2 else -62) + rnd.uniform(-16, 16), 1.35 - j * .06, shade('#6c9446', rnd.uniform(-.15, .12)), 1.25)
        for j in range(3):
            tx, ty = x + rnd.choice((-1, 1)) * rnd.uniform(20, 34), -116 - j * h * .24
            r = 14 - j * 2.4
            g.line([(x, ty - 18), (tx, ty - r)], 3, '#4f7236')
            g.ellipse(tx, ty, r, r * .94, ('#d2452f', '#d2452f', '#dfa03a')[j], width=3)
            g.line([(tx - 5, ty - r + 1), (tx, ty - r + 4), (tx + 5, ty - r + 1)], 3, '#3f5c2a')
    g.path(smooth_path([(-262, -96), (-150, -122), (0, -114), (150, -124), (262, -96), (250, -60), (-250, -60)], True), EARTH)
    for row, (n, y) in enumerate(((6, 2), (5, -48))):
        for i in range(n):
            bag(g, (i - (n - 1) / 2) * 122, y, 136, 60, '#a69a7c', key=f'{row}')
    for x, y in ((-292, -44), (-30, -8), (180, -88)):          # bao bục, mầm mọc ra
        for a in (-34, 0, 32):
            leaf(g, x, y, a, .8, '#7fa24e')
    with g.at(356, 4):                  # bình tưới
        shadow(g, -50, 60, 2, 12)
        g.path(line_path([(-32, -46), (-74, -84), (-66, -92), (-30, -64)]), '#7f98a3')
        g.ellipse(-73, -90, 9, 14, '#7f98a3', rot=-48, width=3)
        cord(g, [(30, -64), (62, -58), (56, -22), (32, -14)], 6, '#5f7883')
        g.poly([(-34, -72), (34, -72), (30, 0), (-30, 0)], '#7f98a3')
        g.ellipse(0, -72, 34, 8, '#4d626c', width=3, shade_k=0)
    with g.at(-352, 4):                 # rổ cà chua
        for u, v in ((-20, -38), (0, -46), (20, -38), (-9, -34), (11, -34)):
            g.ellipse(u, v, 12, 11.5, '#d2452f', width=2.8)
        g.path(smooth_path([(-40, -34), (40, -34), (30, 0), (-30, 0)], True), '#b98d52')
        for q in (-22, -11):
            g.line([(-35, q), (35, q)], 2.2, '#7f5a2e', .8)


@asset('HC-WPN-047', 'Xe xích chìm nửa trong ao làng, vịt bơi quanh', era='WW2', basis=BASIS + 'xác xe xích gỉ dưới ao, đồng bằng Tây Âu, sau 1945; vỏ rỗng, dáng gộp chung', tags=('bo_lai',), w=1040, h=350)
def pond_crawler(g):
    rust, dark = '#96644a', '#6d4635'
    g.path(smooth_path([(-500, 0), (-380, -46), (-120, -66), (160, -64), (400, -44), (500, 0), (380, 14), (0, 18), (-380, 14)], True), '#7d8453', width=3.4)        # bờ
    g.path(smooth_path([(-462, -4), (-350, -38), (-100, -54), (160, -52), (370, -34), (462, -4), (350, 8), (0, 10), (-350, 8)], True), '#7fa0ab', width=3)            # nước
    top = skia.Path()
    top.addRect(rect_(-600, -500, 1200, 494))
    with g.clip(top), g.at(-20, -18, rot=-9):
        g.path(smooth_path([(-214, 24), (-232, -20), (-206, -66), (-150, -82), (150, -82), (212, -62), (236, -20), (216, 24)], False), dark)
        for i, x in enumerate((-168, -112, -56, 0, 56, 112, 168)):
            if i != 5:
                g.ellipse(x, -28, 28, 28, shade(rust, -.12))
                g.ellipse(x, -28, 9, 9, dark, width=3, shade_k=0)
        for i in range(17):             # mắt xích
            x = -190 + i * 24
            g.line([(x, -86), (x + 5, -74)], 5, INK, .8)
        g.poly([(-236, -92), (-196, -152), (150, -152), (222, -108), (226, -88), (-232, -84)], rust)
        g.path(smooth_path([(-104, -148), (-96, -196), (-52, -220), (54, -220), (92, -190), (98, -148)], True), shade(rust, .08))           # tháp tròn, cửa nóc mở, bên trong rỗng
        g.ellipse(-8, -220, 42, 11, '#2f2622')
        with g.at(36, -222, rot=28):
            g.rect(-4, -62, 13, 64, shade(rust, -.08), r=5)
        for x, y, w in ((-150, -128, 46), (40, -124, 60), (130, -128, 34), (-60, -186, 40), (30, -194, 30)):
            g.ellipse(x, y, w * .5, 8, '#b98052', outline=False, shade_k=0, alpha=.8)
        for i, x in enumerate((-30, -14, 4, 18)):         # cây mọc từ trong ra
            leaf(g, x, -218, (-34, -10, 12, 30)[i], 1.7 - abs(i - 1.5) * .2, '#7d9a4c', 1.1)
        for x in (-176, -150, 96, 122):
            leaf(g, x, -150, (x % 40) - 20, 1., '#87a052')
    # mặt nước trước xe, che nửa dưới
    p = smooth_path([(-452, -4), (-330, -26), (-120, -30), (120, -28), (340, -24), (452, -4), (340, 8), (0, 10), (-340, 8)], True)
    g.c.drawPath(p, g.paint('#86a8b3', .93))
    for x, y, w in ((-330, -8, 90), (-150, -16, 120), (60, -12, 150), (270, -10, 96), (-40, 0, 110)):
        g.line([(x, y), (x + w, y)], 3, '#cfe0e4', .85)

    def duck(x, y, s, c, face):
        y += 2.4 * math.sin(g.t * 1.7 + x)
        with g.at(x, y, scale=s):
            g.c.scale(face, 1)
            g.path(smooth_path([(-40, -6), (-46, -26), (-28, -18), (4, -22), (28, -12), (24, 4), (-20, 6)], True), c, width=3)
            g.path(smooth_path([(14, -12), (18, -36), (32, -46), (44, -36), (40, -20), (30, -6)], True), shade(c, .06), width=3)
            g.poly([(42, -36), (60, -31), (42, -27)], '#e0953a', width=2.4, shade_k=0)
            g.c.drawCircle(34, -36, 2.4, g.paint(INK))
            g.curve([(-26, -10), (-8, -6), (10, -10)], 2.6, shade(c, -.4))
        g.line([(x - 60 * s, y + 7), (x + 50 * s, y + 7)], 2.6, '#cfe0e4')
    duck(-324, -4, 1.1, '#f0ead8', 1)
    for i in range(3):
        duck(-392 - i * 36 + 4, -2 + i, .46, '#e6c65a', 1)
    duck(322, -6, 1.0, '#a68a62', -1)
    for x, h, l in ((-468, 190, -14), (-440, 226, 8), (-414, 168, 18), (412, 206, -10), (440, 238, 6), (466, 180, 18)):
        reed(g, x, 8, h, l)
    tuft(g, -442, 10, 8, 90, key='a')
    tuft(g, 442, 10, 8, 96, key='b')


@asset('HC-WPN-048', 'Vỏ thép rỗng treo làm kẻng gọi làng', era='WW2', basis=BASIS + 'vỏ thép rỗng cưa ngang treo làm kẻng, làng quê châu Á, sau 1945; ống rỗng, không ruột', tags=('bo_lai',), w=520, h=490)
def village_gong(g):
    shadow(g, -190, 210, 4, 24)
    for s in (-1, 1):
        beam(g, s * 170, 8, s * 156, -404, 24, WOOD2 if s < 0 else shade(WOOD2, .1), f'c{s}')
        beam(g, s * 164, -334, s * 96, -398, 15, WOOD, f'chống{s}')
    beam(g, -204, -398, 204, -404, 24, WOOD, 'xà')
    rnd = random.Random('tranh')            # mái tranh một mái, gấu lởm chởm
    x, hem = 226., [(-196, -470), (196, -474), (236, -384)]
    while x > -214:
        hem += [(x - 9, -372 + rnd.uniform(-6, 8)), (x - 18, -386 + rnd.uniform(-4, 4))]
        x -= 18
    g.path(line_path([*hem, (-236, -382)]), '#b69a5a')
    for i in range(30):
        u = -190 + i * 13.2
        g.line([(u, -466 + rnd.uniform(0, 26)), (u * 1.16, -398 + rnd.uniform(-10, 14))], 2.4, shade('#b69a5a', rnd.choice((-.35, -.25, .25))), .75)
    beam(g, -206, -462, 206, -466, 12, '#c0a55d', 'nẹp')
    a = 2.2 * math.sin(g.t * 1.4)
    with g.at(0, -390, rot=a):
        rope(g, [(-3, 0), (-30, 40), (-30, 74)], 7)
        rope(g, [(3, 0), (30, 40), (30, 74)], 7)
        c = '#7d8168'
        # ống miệng cưa ngang, dưới loe rỗng nhìn thấy lòng tối
        g.path(smooth_path([(-40, 66), (-60, 100), (-64, 170), (-62, 236), (62, 236), (64, 170), (60, 100), (40, 66), (0, 56)], True), c)
        g.ellipse(0, 232, 61, 15, shade(c, .1))
        g.ellipse(0, 233, 50, 10, '#211d1c', width=3, shade_k=0)
        g.line([(-61, 118), (61, 118)], 3, shade(c, -.45), .8)
        for x, y, rx, ry in ((-30, 150, 16, 26), (28, 190, 20, 14), (10, 92, 18, 9), (-38, 208, 12, 10)):
            g.ellipse(x, y, rx, ry, '#a4623f', outline=False, shade_k=0, alpha=.75)
        g.ellipse(6, 168, 22, 17, shade(c, .42), outline=False, shade_k=0, alpha=.9)         # chỗ gõ mòn sáng
        for i in range(2):
            g.c.drawArc(rect_(-86 - i * 20, 128 - i * 14, 172 + i * 40, 84 + i * 28), 154, 52, False, g.stroke_paint('#f4e6b8', 4 - i, .5 + .3 * math.sin(g.t * 3 - i)))
            g.c.drawArc(rect_(-86 - i * 20, 128 - i * 14, 172 + i * 40, 84 + i * 28), -26, 52, False, g.stroke_paint('#f4e6b8', 4 - i, .5 + .3 * math.sin(g.t * 3 - i)))
    cord(g, [(150, -286), (158, -262), (152, -240)], 3.6, '#b79a63')           # dùi gỗ treo cột
    beam(g, 152, -244, 146, -132, 20, '#b98d52', 'dùi')
    for x, k in ((-196, 'a'), (182, 'b'), (30, 'c')):
        tuft(g, x, 8, 8, 52, key=k)
    with g.at(-96, 4):                  # hai đôi dép trẻ con chạy ra xem
        for q, r in ((-22, -12), (8, 14)):
            with g.at(q, 0, rot=r):
                g.ellipse(0, -4, 18, 6, '#8d6535', width=2.8)
                g.line([(-2, -4), (6, -10), (12, -4)], 3, '#5b3621')
