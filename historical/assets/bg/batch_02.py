"""Bối cảnh HC-BG-019..032: ga ngầm giả tưởng, làng và sảnh Trung cổ, phố và bếp Thế chiến II, mặt giấy thư.

Mặt diễn ở độ sâu 1, sàn y≈880–900. Phòng dây của An (020) và của Khôi (022) lật ngược nhau: máy thoại của An ở bên PHẢI khung,
của Khôi ở bên TRÁI, để cắt đối vẫn thấy hai người quay mặt vào nhau.
"""
from ...core.registry import asset
from ._kit import *

AMBER = '#ffa03c'


# ================================================================ dùng riêng trong lô
def _front(c):
    """Bù độ tối lõi áp lên các lớp đứng trước nhân vật (độ sâu > 1)."""
    return tuple(min(255, round(v * 1.62)) for v in rgb(c))


def _amber_lamp(g, x, y, w=120, on=True):
    """Đèn khẩn cấp hình hộp dài treo trần, tự phát sáng."""
    g.rect(x - w / 2 - 6, y - 12, w + 12, 13, '#59636b', outline=False, r=3)
    if on:
        g.rect(x - w / 2, y, w, 9, '#ffe2a0', outline=False, r=4, shade_k=0)
        g.glow(x, y + 5, w * .95, AMBER, .75, core=.05)
    else:
        g.rect(x - w / 2, y, w, 9, '#8b918f', outline=False, r=4, shade_k=0)


def _so_chin(g, x, y, r):
    """Đĩa số 9 của ga: tự vẽ nét tròn đều, không dùng phông hay ký hiệu có thật."""
    g.ellipse(x, y, r, r, '#ece7d6', outline=False, shade_k=0)
    g.ellipse(x, y, r * .85, r * .85, '#24434d', outline=False, shade_k=0)
    pen = g.stroke_paint('#f6efdc', r * .19)
    g.c.drawPath(O(x, y - r * .19, r * .25, r * .27), pen)
    p = skia.Path()
    p.moveTo(x + r * .25, y - r * .19)
    p.cubicTo(x + r * .27, y + r * .22, x + r * .10, y + r * .47, x - r * .20, y + r * .50)
    g.c.drawPath(p, pen)


def _tent(g, x, y, w, h, c, key='lều', open_=True, light=None):
    """Lều vải dựng tạm từ rèm và dây: dáng chữ A thấp, vải rủ."""
    rnd = g.rng(key)
    contact(g, x, y, w * .56, w * .05, .5)
    if open_:
        fill(g, L([(x - w * .28, y), (x + w * .02, y - h * .92), (x + w * .30, y)]), ['#1c2024', '#2c2f30'])
        if light:
            g.glow(x + w * .02, y - h * .25, h * .62, light, .7)
    left = S([(x - w * .52, y), (x - w * .34, y - h * .5), (x - w * .02, y - h), (x + w * .03, y - h * .97), (x - w * .10, y - h * .45), (x - w * .20, y)])
    right = S([(x + w * .52, y), (x + w * .34, y - h * .52), (x + w * .02, y - h), (x - w * .01, y - h * .97), (x + w * .14, y - h * .45), (x + w * .26, y)])
    fill(g, left, [shade(c, .18), shade(c, -.10)])
    fill(g, right, [shade(c, .02), shade(c, -.30)])
    for side, path in ((-1, left), (1, right)):
        with g.clip(path):
            for k in range(6):
                u = .14 + k * .075
                g.curve([(x, y - h), (x + side * w * u * .75, y - h * .5), (x + side * w * u * 1.5, y)], rnd.uniform(1.6, 4), shade(c, rnd.choice((-.4, -.35, .25))), .35)
            if key.endswith('vá'):
                g.poly([(x + side * w * .26, y - h * .42), (x + side * w * .36, y - h * .40), (x + side * w * .38, y - h * .22), (x + side * w * .27, y - h * .23)], '#b9895a', outline=False)


def _mat(g, x, y, w, c='#c0a468', roll=False):
    if roll:
        contact(g, x, y, w * .5, 6, .4)
        g.limb([(x - w / 2, y - 12), (x + w / 2, y - 12)], 24, 24, c, outline=False)
        g.ellipse(x + w / 2, y - 12, 9, 12, shade(c, -.3), outline=False)
        g.ellipse(x + w / 2, y - 12, 4, 6, shade(c, .1), outline=False)
        return
    fill(g, L([(x - w * .44, y - w * .13), (x + w * .44, y - w * .13), (x + w * .5, y), (x - w * .5, y)]), [shade(c, .06), shade(c, -.14)])
    g.line([(x - w * .44, y - w * .13), (x + w * .44, y - w * .13)], 2.4, shade(c, -.4), .6)
    g.line([(x - w * .5, y), (x + w * .5, y)], 3, shade(c, -.4), .7)


# ---------------- hình học toa tàu dùng chung với HC-PRP-031 (xem docstring của nó)
@asset('HC-BG-019', 'Sân ga ngầm số 9 thành nơi trú', era='WW3', basis='hư cấu: ga ngầm hiện đại không thuộc thành phố thật nào', look='ww3_ga_dem')
def san_ga(b, den='hophach', cho_tru=True, so=True):
    """Sân ga chạy ngang khung. Mép ga (gờ vàng) ở y=806; sau mép là hào ray và vách hầm.
    ĐẶT TÀU: prop HC-PRP-031 tại (960, 806) với z âm: chân cửa toa đúng bằng mặt sân ga, gầm khuất sau gờ.
    Mark: 'bang' chỗ treo/dựng bảng giờ tàu (PRP-034), 'leu' cụm lều, 'mep' mép ga.
    den: 'hophach' chỉ một dãy khẩn cấp | 'trang' điện đã trở lại | 'tat' tắt hẳn; cho_tru=False: ga trống, không lều chiếu; so=False: bỏ số 9."""
    b.floor = 895
    b.mark('bang', 1480, 880)
    b.mark('leu', 430, 890)
    b.mark('mep', 960, 806)
    tile = '#a9b7b6'
    on = den == 'hophach'

    def tone(g, a, y=330):
        if den == 'trang':
            falloff(g, 960, 420, 2000, '#0c1418', .18, inner=.4)
            return
        if on:
            for x in (120, 960, 1800):
                warm(g, x, y, 560, AMBER, .30, sy=.8)
        falloff(g, 960, y + 160, 1500, '#050c14', a, inner=.14, sy=.62)

    def tunnel_wall(g):
        """Vách bên kia đường ray: gạch men lớn, dải màu tuyến, khung quảng cáo trống, miệng hầm hai đầu."""
        g.c.drawRect(skia.Rect.MakeLTRB(-500, -300, 2420, 1000), g.paint('#8d9a9b'))
        rnd = g.rng('gạch hầm')
        for j in range(18):
            for i in range(37):
                x, y = -500 + i * 80, 96 + j * 46
                g.c.drawRect(skia.Rect.MakeXYWH(x + 1.5, y + 1.5, 77, 43), g.paint(shade(tile, rnd.uniform(-.10, .10))))
        fill(g, R(-500, 520, 2920, 46), ['#c98a3e', '#a86f2e'])                   # dải màu tuyến
        g.line([(-500, 518), (2420, 518)], 3, '#e8dcc0', .7)
        g.line([(-500, 568), (2420, 568)], 3, '#e8dcc0', .7)
        for x in (250, 1330):                                                     # khung quảng cáo: chỉ còn giấy rách
            g.rect(x, 250, 330, 220, '#4b555a', outline=False, r=4)
            g.rect(x + 14, 264, 302, 192, '#c9cdc6', outline=False, shade_k=0)
            g.poly([(x + 14, 264), (x + 180, 264), (x + 120, 340), (x + 150, 400), (x + 14, 456)], '#8fa3a4' if x < 900 else '#b79a86', outline=False, shade_k=0)
            g.poly([(x + 230, 264), (x + 316, 264), (x + 316, 330), (x + 262, 306)], '#9aa58c', outline=False, shade_k=0)
        if so:                                                                    # số ga trên đĩa tròn
            _so_chin(g, 910, 360, 92)
        for x0, x1 in ((-500, -250), (2170, 2420)):                                 # miệng hầm
            fill(g, R(x0, 150, x1 - x0, 800), ['#0a0f12', '#10171b'])
        fill(g, R(-500, 700, 2920, 300), ['#3c4648', '#1c2224'])                  # hào ray
        for k in range(5):
            y = 612 + k * 20
            g.line([(-500, y), (2420, y)], 6, ('#3d484d', '#59656a')[k % 2], .9)
            for x in range(-440, 2420, 260):
                g.rect(x, y - 7, 10, 14, '#6f7b7f', outline=False, shade_k=0)
        tex(g, R(-500, 96, 2920, 700), 'xuoc', 1.7, .30, 'Overlay')
        tex(g, R(-500, 96, 2920, 700), 'dat', 2.2, .24, 'SoftLight')
        tone(g, .72)

    def track(g):
        fill(g, R(-500, 740, 2920, 180), ['#262d2f', '#15191b'])
        for x in range(-480, 2420, 66):
            g.rect(x, 772, 44, 9, '#4a4640', outline=False, shade_k=0)
        for y in (764, 786):
            g.line([(-500, y), (2420, y)], 7, '#7d8788')
            g.line([(-500, y - 2), (2420, y - 2)], 2, '#cfd6d2', .6)
        tone(g, .60)

    def ceiling(g):
        """Trần: dầm ngang, ống dẫn, máng cáp, dãy đèn."""
        fill(g, R(-500, -300, 2920, 420), ['#525d61', '#6c7779'])
        for x in range(-460, 2420, 236):
            fill(g, L([(x, 118), (x + 48, 118), (x + 48 + (x - 960) * .20, -300), (x + (x - 960) * .20, -300)]), ['#454f53', '#596468'])
        for y, w, c in ((36, 26, '#7a8587'), (72, 15, '#8a6f52'), (-24, 34, '#6b7678')):
            g.line([(-500, y), (2420, y)], w, c)
            g.line([(-500, y - w * .25), (2420, y - w * .25)], w * .22, shade(c, .35), .6)
            for x in range(-420, 2420, 330):
                g.rect(x, y - w * .7, 14, w * 1.4, shade(c, -.35), outline=False)
        g.rect(-500, 104, 2920, 18, '#434d51', outline=False)
        tex(g, R(-500, -300, 2920, 424), 'dat', 2., .26, 'SoftLight')
        for x in range(-420, 2420, 276):                                          # dãy tuýp trắng đã tắt / đã sáng
            g.rect(x, 128, 170, 11, '#f7fbf8' if den == 'trang' else '#808b8c', outline=False, r=5, shade_k=0)
            if den == 'trang':
                g.glow(x + 85, 134, 190, '#eafcff', .55, sy=.5)
        tone(g, .52, 150)

    def lamps(g):
        for x in range(-300, 2420, 420):
            _amber_lamp(g, x, 176, 128, den == 'hophach')

    def columns(g):
        """Cột ga ốp gạch, đứng giữa sân; mỗi cột gắn đĩa số 9 nhỏ."""
        for x in (-250, 560, 1370, 2180):
            contact(g, x, 812, 90, 14, .5)
            g.rect(x - 52, 100, 104, 712, '#7f8c8d', outline=False, shade_k=0)
            rnd = g.rng(f'cột{x}')
            for j in range(22):
                for i in range(3):
                    g.c.drawRect(skia.Rect.MakeXYWH(x - 50 + i * 33.6, 102 + j * 32.4, 32, 30.6), g.paint(shade('#9fb0b0', rnd.uniform(-.12, .10) - (.24 if i == 2 else 0) + (.1 if i == 0 else 0))))
            fill(g, R(x - 52, 520, 104, 40), ['#c98a3e', '#a86f2e'])
            g.rect(x - 60, 780, 120, 34, '#5d696b', outline=False)
            if so:
                _so_chin(g, x, 400, 42)
            tex(g, R(x - 52, 100, 104, 712), 'xuoc', 1.2, .3, 'Overlay')
        tone(g, .56)

    def platform(g):
        """Mặt sân ga: gờ mép, dải xúc giác vàng, gạch lát phối cảnh, đồ đạc của người trú ở rìa."""
        base = R(-500, 806, 2920, 600)
        fill(g, base, ['#8f9a99', '#a3aca8', '#868f8c'], stops=[0, .3, 1])
        vx, vy = 960, 500
        with g.clip(base):
            rnd = g.rng('lát')
            ys = [806 + 9.4 * i + 1.9 * i * i for i in range(20)]
            for j, (y0, y1) in enumerate(zip(ys, ys[1:])):
                for i in range(-26, 26):
                    a, c = (y0 - vy) / 395, (y1 - vy) / 395
                    g.poly([(vx + i * 150 * a, y0), (vx + (i + 1) * 150 * a, y0), (vx + (i + 1) * 150 * c, y1), (vx + i * 150 * c, y1)], shade('#9aa5a2', rnd.uniform(-.13, .10)), outline=False, shade_k=0, alpha=.55)
                g.line([(-500, y0), (2420, y0)], 1.8 + j * .12, '#59645f', .5)
            for i in range(-26, 27):
                g.line([(vx + i * 150 * .77, 806), (vx + i * 150 * 2.3, 1408)], 2.2, '#59645f', .5)
        fill(g, R(-500, 800, 2920, 13), ['#c9cfc8', '#8b9491'])                    # gờ mép ga
        g.line([(-500, 800), (2420, 800)], 3, '#eef2ea', .7)
        fill(g, R(-500, 820, 2920, 17), ['#e2b44a', '#c0933a'])                    # dải vàng
        for x in range(-496, 2420, 22):
            g.ellipse(x, 829, 6, 3.4, '#f3d27c', outline=False, shade_k=0, alpha=.8)
        tex(g, base, 'dat', 2.2, .30, 'SoftLight', sx=2)
        tone(g, .60, 700)
        if den == 'hophach':
            for x in range(-300, 2420, 420):                                      # đèn phản trên nền gạch bóng
                g.glow(x, 872, 190, AMBER, .34, sy=.20)
        elif den == 'trang':
            for x in range(-420, 2420, 276):
                g.glow(x + 85, 868, 170, '#eafcff', .30, sy=.18)

    def shelter(g):
        """Lều vải, chiếu, hành lý ở hai cánh; giữa sân để trống cho đám đông."""
        _tent(g, 330, 872, 300, 214, '#7f9aa6', 'lều a vá', light=AMBER if den != 'tat' else None)
        _tent(g, 30, 862, 290, 190, '#b0a184', 'lều b')
        _tent(g, 1960, 868, 310, 206, '#a88672', 'lều c vá', light=AMBER if den != 'tat' else None)
        rope(g, (330, 660), (110, 610), 4, '#b9a67c', 10)
        rope(g, (330, 660), (720, 540), 4, '#b9a67c', 46)
        for x, c, h in ((470, '#c9beaa', 92), (540, '#8ba0a0', 74), (604, '#b98f7a', 84)):        # đồ phơi trên dây
            y = 640 - (x - 330) * .30 + 30
            fill(g, L([(x - 24, y), (x - 8, y - 2), (x, y + 8), (x + 8, y - 4), (x + 24, y - 6), (x + 42, y + 30), (x + 30, y + 38), (x + 23, y + 26), (x + 25, y + h), (x - 22, y + h + 5), (x - 22, y + 32), (x - 30, y + 44), (x - 42, y + 36)]), [shade(c, .12), shade(c, -.24)])
            for k in (-19, 19):
                g.rect(x + k - 2, y - 8, 4, 12, '#a87f4a', outline=False)
        _mat(g, 560, 906, 260)
        _mat(g, 1690, 900, 250, '#a9b58a')
        fill(g, S([(500, 884), (520, 868), (600, 864), (640, 878), (636, 896), (520, 900)]), ['#7f8f9c', '#5e6d79'])
        for x, y, w, h, c in ((1810, 872, 84, 62, '#8a5f42'), (1826, 812, 66, 40, '#5f7480'), (180, 880, 78, 56, '#7a6a52')):   # va li
            contact(g, x, y, w * .6, 6, .4)
            g.rect(x - w / 2, y - h, w, h, c, outline=False, r=6)
            g.line([(x - w / 2, y - h * .55), (x + w / 2, y - h * .55)], 3, shade(c, -.45), .7)
            g.rect(x - 11, y - h - 8, 22, 8, shade(c, -.3), outline=False, r=3)
        g.rect(700, 846, 42, 46, '#5f7f8a', outline=False, r=4)                   # thùng nước, xô
        g.poly([(1610, 860), (1652, 860), (1646, 900), (1616, 900)], '#a7b0ae', outline=False)
        tone(g, .42, 760)

    def near(g):
        g.rect(-420, -300, 210, 1700, '#8fa0a0', outline=False, shade_k=.3)
        fill(g, S([(1500, 1400), (1540, 1240), (1700, 1130), (1890, 1090), (2100, 1130), (2250, 1240), (2300, 1400)]), ['#9fb0b8', '#6f7f88'])
        g.curve([(1700, 1130), (1740, 1260), (1700, 1400)], 8, '#59666e', .6)

    b.layer(.42, tunnel_wall)
    b.layer(.62, track)
    b.layer(.68, ceiling)
    b.layer(.70, lamps)
    b.layer(.90, columns)
    b.layer(1., platform)
    if cho_tru:
        b.layer(1., shelter)
    b.layer(1.6, near, blur=11)
    if on:
        for x in (120, 960, 1800):
            b.light(x, 240, 600, '#ff8420', .62, flicker=.10, depth=.7)
            b.light(x, 880, 520, '#ff8420', .24, flicker=.10)
    elif den == 'trang':
        b.light(960, 200, 1100, '#e6fbff', .30, depth=.7)


def _rack(g, x, y0, y1, w, key, c='#6f7d84', dense=1.):
    """Tủ đấu dây mở cánh: hàng cọc đấu, bó dây lượn, đèn chỉ thị. Hình trang trí, không theo sơ đồ thật."""
    rnd = g.rng(key)
    contact(g, x + w / 2, y1, w * .56, 9, .5)
    g.rect(x, y0, w, y1 - y0, c, outline=False, r=4, shade_k=.1)
    g.rect(x + 9, y0 + 9, w - 18, y1 - y0 - 18, '#2b3336', outline=False, r=3, shade_k=0)
    n = int((y1 - y0 - 30) / 34)
    for j in range(n):
        y = y0 + 22 + j * 34
        g.rect(x + 15, y, w - 30, 15, '#8d9a9c' if j % 3 else '#a78f62', outline=False, r=2, shade_k=0)
        for i in range(int((w - 38) / 11)):
            xx = x + 22 + i * 11
            g.ellipse(xx, y + 7, 2.8, 2.8, rnd.choice(('#d9c27a', '#4a5558', '#c7cdc8')), outline=False, shade_k=0)
        for _ in range(int(3 * dense)):
            xa, xb = x + rnd.uniform(20, w - 20), x + rnd.uniform(20, w - 20)
            col = rnd.choice(('#b0503e', '#c79a45', '#4f7f96', '#6d8f5a', '#c9c2b0', '#3b4346'))
            g.curve([(xa, y + 9), (lerp(xa, xb, .3), y + rnd.uniform(22, 42)), (xb, y + 41)], 3, col, .95)
    g.line([(x, y0), (x + w, y0)], 4, shade(c, .35), .6)


def _conduits(g, pts_list, key='ống'):
    for pts, w, c in pts_list:
        for q, (a, d) in enumerate(((w, shade(c, -.35)), (w * .66, c), (w * .2, shade(c, .4)))):
            off = 0 if q < 2 else -w * .16
            p = L([(x + off, y + off) for x, y in pts], False)
            g.c.drawPath(p, g.stroke_paint(d, a))


@asset('HC-BG-020', 'Phòng dây của An', era='WW3', basis='hư cấu: phòng kỹ thuật ga ngầm, tủ dây và máy thoại bảo trì kiểu cũ', look='ww3_phong_day')
def phong_an(b, den=True, may=True, ong=False):
    """Phòng hẹp, chật, dây rối: tủ dây choán bên TRÁI, máy thoại gắn vách bên PHẢI, cửa hé sang sân ga ở mép trái.
    Người nghe máy đứng/ngồi ở mark 'may' quay mặt sang PHẢI. Cặp cắt đối của HC-BG-022 (lật ngược).
    Máy thoại thật là HC-PRP-025 đặt tại mark 'ong' (tâm máy trên vách); may=False để vẽ trống vách cho prop. den=False: đèn khẩn cấp tắt.
    ong=False (mặc định): ống nghe đã nhấc khỏi máy vì nhân vật thường đang cầm HC-PRP-026; ong=True: ống nghe còn treo."""
    b.floor = 900
    b.mark('may', 1120)
    b.mark('ghe', 760)
    b.mark('ong', 1330, 590)
    b.mark('day', 1312, 676)                                                      # cổ cắm dây dưới đáy máy: dùng cho day_toi của HC-PRP-026
    LX, LY = 1010, 236
    wall_c = '#8f9a95'

    def tone(g, a=.76):
        if den:
            warm(g, LX, 420, 640, AMBER, .30)
            falloff(g, LX + 60, 480, 1080, '#070b12', a, inner=.12)
        else:
            falloff(g, LX, 500, 1100, '#04070c', .66)

    def beyond(g):
        """Sân ga nhìn qua khe cửa."""
        fill(g, R(-500, 100, 800, 800), ['#5d6f76', '#8fa0a0', '#6f7c7c'])
        fill(g, R(-500, 520, 800, 30), '#c98a3e')
        for x in (-60, 60):
            g.glow(x, 250, 170, AMBER, .8)
        _tent(g, 20, 800, 210, 150, '#7f9aa6', 'xa')

    def wall(g):
        hole = R(-70, 214, 190, 606)
        face = cut(R(-500, -300, 2920, 1120), hole)
        bricks(g, -500, 2420, -300, 820, wall_c, 118, 40, 'tường an', -.22, face)
        fill(g, cut(R(-500, 560, 2920, 262), hole), ['#5d7570', '#4c625e'], a=.82)            # nửa dưới sơn xanh cũ bong
        rnd = g.rng('bong sơn')
        for _ in range(26):
            x, y, w = rnd.uniform(140, 2380), rnd.uniform(556, 800), rnd.uniform(10, 44)
            g.poly([(x - w, y), (x - w * .3, y - w * .5), (x + w * .7, y - w * .3), (x + w, y + w * .3), (x - w * .1, y + w * .45)], shade(wall_c, rnd.uniform(-.1, .1)), outline=False, smooth=True, shade_k=0)
        g.line([(130, 560), (2420, 560)], 5, '#3f524e', .7)
        for q in ((-80, 206, -80, 822), (130, 206, 130, 822), (-94, 206, 144, 206)):
            timber(g, [q[:2], q[2:]], 22, c='#5f6b6f', grain=0)
        fill(g, L([(128, 214), (244, 176), (244, 872), (128, 820)]), ['#64757c', '#4e5d63'])      # cánh cửa mở vào
        for y in (330, 560, 700):
            g.line([(140, y - 6), (232, y - 14)], 4, '#3f4a4f', .6)
        g.ellipse(222, 548, 8, 10, '#c9a25a', outline=False)
        tone(g)

    def pipes(g):
        _conduits(g, [([(250, 120), (1340, 120), (1340, 470)], 22, '#7c868a'), ([(250, 154), (1290, 154), (1290, 250), (2420, 250)], 15, '#8a6f52'),
                      ([(300, 88), (2420, 88)], 30, '#6b7579'), ([(1420, 88), (1420, 900)], 18, '#7c868a')])
        for x in range(320, 2400, 260):
            g.rect(x, 66, 16, 104, '#4c565a', outline=False)
        rnd = g.rng('dây võng')
        for i in range(9):                                                        # bó dây rối võng từ tủ sang máy
            c = rnd.choice(('#2f3639', '#5c3a33', '#3c5560', '#6b5a35', '#23292b'))
            g.curve([(700, 250 + i * 9), (860 + rnd.uniform(-30, 30), 330 + i * 16 + rnd.uniform(0, 30)), (1090, 340 + i * 9), (1250, 420 + i * 5), (1318, 480)], rnd.uniform(4, 8), c)
        tone(g)

    def racks(g):
        _rack(g, 330, 196, 836, 176, 'tủ1')
        _rack(g, 514, 230, 836, 158, 'tủ2', '#7d8a82', 1.5)
        # cánh tủ mở có dán giấy vạch
        fill(g, L([(672, 230), (730, 262), (730, 862), (672, 836)]), ['#8d9a92', '#66726c'])
        g.poly([(682, 330), (720, 344), (720, 440), (682, 432)], '#d9d2b8', outline=False, shade_k=0)
        for i in range(5):
            g.line([(687, 350 + i * 16), (713 - i % 2 * 6, 356 + i * 16)], 2, '#6d6a5a', .7)
        rnd = g.rng('dây đất')
        for i in range(8):                                                        # dây xổ xuống sàn
            g.curve([(420 + i * 30, 780), (440 + i * 38, 850), (500 + i * 40, 868 + rnd.uniform(-6, 8)), (600 + i * 42, 862), (690 + i * 26, 880)], 5, rnd.choice(('#2f3639', '#7a3f35', '#3c5560', '#8a7238')))
        # đồng hồ kim trên tủ
        g.ellipse(418, 164, 34, 34, '#d9d6c6', outline='#3f4a4f', width=5)
        g.line([(418, 168), (436, 146)], 3.4, '#a33f30')
        tone(g, .70)

    def corner(g):
        """Kệ đồ nghề và biển mũi tên bên phải."""
        g.rect(1560, 380, 420, 18, '#6c777b', outline=False)
        g.rect(1560, 560, 420, 18, '#6c777b', outline=False)
        for x in (1576, 1964):
            g.line([(x, 260), (x, 860)], 13, '#59646a')
        rnd = g.rng('kệ')
        for y in (380, 560):
            x = 1592
            while x < 1930:
                w, h = rnd.uniform(34, 76), rnd.uniform(34, 94)
                c = rnd.choice(('#8a7f6a', '#6f858a', '#a07a4c', '#7f8a74'))
                g.rect(x, y - h, w, h, c, outline=False, r=3)
                g.rect(x + 5, y - h * .7, w - 10, h * .24, '#d9d2b8', outline=False, shade_k=0, alpha=.7)
                x += w + rnd.uniform(4, 18)
        for k in range(4):                                                        # cuộn dây treo
            g.c.drawPath(O(1690 + k * 74, 660, 30, 38), g.stroke_paint(('#2f3639', '#8a4a3c', '#4a6672', '#8a7238')[k], 13))
        tone(g, .70)

    def phone_niche(g):
        """Tấm ốp gỗ quanh máy thoại: ghi chú vạch, bút chì buộc dây."""
        g.rect(1226, 410, 208, 330, '#6b5a45', outline=False, r=4)
        g.rect(1236, 420, 188, 310, '#8a7355', outline=False, r=3)
        tex(g, R(1226, 410, 208, 330), 'go', 1., .3, 'Overlay')
        if may:
            wall_phone(g, 1330, 590, ong=ong)
        for x, y, r in ((1452, 446, 4), (1462, 540, -5), (1450, 640, 3)):
            with g.at(x, y, rot=r):
                g.rect(0, 0, 62, 76, '#e3dcc4', outline=False, shade_k=0)
                for i in range(4):
                    g.line([(8, 14 + i * 15), (52 - (i * 13 % 18), 14 + i * 15)], 2.4, '#6d6a5a', .65)
        tone(g, .60)

    def lamp(g):
        r = 1.1 * math.sin(g.t * .7)
        with g.at(LX, 96, rot=r):
            g.line([(0, 0), (0, 118)], 3, '#2c3336')
            g.poly([(-34, 134), (34, 134), (15, 112), (-15, 112)], '#59656a', outline=False)
            g.ellipse(0, 142, 14, 17, '#fff0c0' if den else '#8f9490', outline=False, shade_k=0)
            if den:
                g.glow(0, 142, 74, '#ffd488', .95, core=.12)

    def floor(g):
        ground(g, 812, '#737d7a', pebbles=0, a=.22)
        for i in range(8):
            y = 830 + i * 9 + i * i * 6
            g.line([(-500, y), (2420, y)], 2.4, '#4c5553', .45)
        for i in range(-20, 21):
            g.line([(1000 + i * 150, 812), (1000 + i * 290, 1390)], 2.4, '#4c5553', .45)
        soft(g, R(-500, 806, 2920, 26), '#0a0e12', .6, 10)
        if den:
            falloff(g, LX, 880, 1150, '#070b12', .80, inner=.10, sy=.5)
            pool(g, LX, 900, 560, 90, AMBER, .55)
        else:
            falloff(g, LX, 880, 1100, '#04070c', .66, sy=.5)
        g.glow(60, 850, 260, AMBER, .30, sy=.3)
        # ghế: thùng gỗ lót đệm ở mark 'ghe'
        x, y = 760, 900
        contact(g, x, y, 72, 9, .55)
        g.rect(x - 58, y - 78, 116, 78, '#83694c', outline=False)
        for k in (.33, .66):
            g.line([(x - 58, y - 78 + 78 * k), (x + 58, y - 78 + 78 * k)], 3, '#4b3a29', .7)
        g.rect(x - 60, y - 94, 120, 18, '#7f5a52', outline=False, r=8)

    def near(g):
        for i in range(5):
            g.curve([(1700 + i * 60, -300), (1760 + i * 52, 300), (1700 + i * 70, 800), (1900 + i * 46, 1400)], 18 + i * 3, ('#4f5b60', '#7a4a40', '#4f6a76', '#8a7646', '#40484b')[i])

    b.layer(.45, beyond)
    b.layer(.74, wall)
    b.layer(.80, pipes)
    b.layer(.86, corner)
    b.layer(.88, racks)
    b.layer(.92, phone_niche)
    b.layer(.93, lamp, live=True)
    b.layer(1., floor)
    b.layer(1.7, near, blur=11)
    if den:
        b.light(LX, LY, 460, AMBER, .50, flicker=.16, depth=.93)
        b.light(LX, 640, 720, AMBER, .18, flicker=.14)
    b.light(30, 520, 260, AMBER, .22, flicker=.05, depth=.45)


@asset('HC-BG-021', 'Đường hầm dài, đèn nối nhau mất hút', era='WW3', basis='hư cấu: hầm tàu điện vỏ bê tông đúc, tính sáng theo khoảng cách tới từng đèn', look='ww3_ga_dem')
def duong_ham(b, den=True, tat=0):
    """Hầm vòm cong nhẹ sang phải, đèn nối nhau trên vách trái, ray chạy giữa, lối đi bộ sát vách trái. Người đi ở y≈900, x 420…1500.
    den=False: chỉ còn đèn cầm tay; tat: số đèn gần nhất đã tắt (bóng tối tiến lại gần)."""
    b.floor = 900
    b.mark('ray', 960)
    F, CAM, VX, VY = 900., 430., 900., 470.
    RX, WALL, TOP = 640., 300., 690.                                              # nửa rộng, chân vòm, đỉnh vòm
    base, lit = rgb('#33464c'), rgb('#ffc27a')

    def at(X, Y, z):
        """Điểm thế giới (z = khoảng cách, 1 tại mặt diễn) ra màn hình; hầm cong dần."""
        s = 1 / z
        return VX + X * s + 13. * (z - 1) * (1 if z > 1 else .3), VY + (CAM - Y) * s

    ring = [(-RX, 0.), (-RX, 150.)] + [(-RX * math.cos(math.pi * i / 20), WALL + (TOP - WALL) * math.sin(math.pi * i / 20)) for i in range(21)] + [(RX, 150.), (RX, 0.)]
    lamps = [(-RX * .87, 540., .66 + .98 * i) for i in range(13)]

    def light(X, Y, z):
        if not den:
            return .02
        t = 0.
        for i, (lx, ly, lz) in enumerate(lamps):
            if i < tat:
                continue
            d2 = (X - lx) ** 2 + (Y - ly) ** 2 + ((z - lz) * F * .62) ** 2
            t += 1 / (1 + d2 / 235. ** 2)
        return min(1., t * .78)

    def shade_at(X, Y, z, c, jitter=0.):
        k = light(X, Y, z)
        q = rgb(c)
        return tuple(int(clamp((q[i] * (.30 + 1.05 * k) * (1 - .45 * k) + lit[i] * .62 * k * k) * (1 + jitter), 0, 255)) for i in range(3))

    def tube(zs):
        def draw(g):
            rnd = g.rng(f'vỏ{zs[0]}')
            for z1, z0 in zip(zs[::-1], zs[::-1][1:]):                            # xa trước, gần sau
                j = round(math.log(z0) * 40)
                for i, (a, c) in enumerate(zip(ring, ring[1:])):
                    q = [at(*a, z0), at(*c, z0), at(*c, z1), at(*a, z1)]
                    zm, X, Y = (z0 + z1) / 2, (a[0] + c[0]) / 2, (a[1] + c[1]) / 2
                    g.poly(q, shade_at(X, Y, zm, '#6f8488', rnd.uniform(-.07, .07)), outline=False, shade_k=0)
                for p_, w in ((z0, 5.),):                                        # khe nối vòng vỏ hầm
                    g.line([at(*q, p_) for q in ring], max(1., w / p_), '#121a1d', .55)
                    g.line([at(q[0], q[1], p_ * 1.012) for q in ring], max(.8, 3 / p_), '#9fb2b4', .16)
            for i in (5, 9, 13, 17, 20):                                          # khe dọc
                g.line([at(*ring[i], z) for z in zs], 1.6, '#121a1d', .35)
            floor(g, zs)
        return draw

    def floor(g, zs):
        for z1, z0 in zip(zs[::-1], zs[::-1][1:]):
            zm = (z0 + z1) / 2
            for X0, X1, c, Y in ((-RX, -330., '#8b9796', 46.), (-330., 330., '#5d6361', 0.), (330., RX, '#6c7573', 22.)):
                n = 3
                for i in range(n):
                    a, e = lerp(X0, X1, i / n), lerp(X0, X1, (i + 1) / n)
                    g.poly([at(a, Y, z0), at(e, Y, z0), at(e, Y, z1), at(a, Y, z1)], shade_at((a + e) / 2, Y, zm, c), outline=False, shade_k=0)
            g.poly([at(-330., 46., z0), at(-330., 46., z1), at(-330., 0., z1), at(-330., 0., z0)], shade_at(-330., 0., zm, '#3c4443'), outline=False, shade_k=0)
            g.line([at(-330., 46., z0), at(-330., 46., z1)], 5 / z0, shade_at(-330., 46., zm, '#d9b04c'))
            g.poly([at(330., 22., z0), at(330., 22., z1), at(330., 0., z1), at(330., 0., z0)], shade_at(330., 0., zm, '#3c4443'), outline=False, shade_k=0)
        z = zs[-1]
        while z > zs[0]:                                                         # tà vẹt
            zz = z - .055 * min(z, 3)
            g.poly([at(-250., 5., z), at(250., 5., z), at(250., 5., zz), at(-250., 5., zz)], shade_at(0, 0, z, '#4c4138'), outline=False, shade_k=0)
            z -= .17 if z < 3 else .4
        for part in (0, 1):                                                      # ray: má ray trước, mặt ray bóng đè lên sau
            for X in (-165., 165.):
                for z1, z0 in zip(zs[::-1], zs[::-1][1:]):
                    k = light(X, 0, (z0 + z1) / 2)
                    e = X - 11 if X > 0 else X + 11
                    if part:
                        g.poly([at(X - 11, 16., z0), at(X + 11, 16., z0), at(X + 11, 16., z1), at(X - 11, 16., z1)], mix('#5c6a6d', '#ffd9a0', k), outline=False, shade_k=0)
                    else:
                        g.poly([at(e, 16., z0), at(e, 16., z1), at(e, 0., z1), at(e, 0., z0)], '#1d2426', outline=False, shade_k=0)
        for Y, w, c in ((470., 15., '#7a5b41'), (440., 10., '#38454a'), (416., 19., '#53626a'), (386., 9., '#7a3f35')):       # cáp vách phải
            X = RX * .955 - (470 - Y) * -.1
            for z1, z0 in zip(zs[::-1], zs[::-1][1:]):
                sag = 7 * math.sin(z0 * 9)
                g.line([at(X, Y + sag, z0), at(X, Y + 7 * math.sin(z1 * 9), z1)], w / ((z0 + z1) / 2), shade_at(X, Y, (z0 + z1) / 2, c))
        for lx, ly, lz in lamps:                                                 # đế đèn
            if zs[0] <= lz <= zs[-1]:
                x, y = at(lx, ly, lz)
                g.rect(x - 16 / lz, y - 15 / lz, 44 / lz, 34 / lz, '#39464b', outline=False, r=5 / lz)

    def steps(a, c, n):
        return [a * (c / a) ** (i / n) for i in range(n + 1)]

    far, mid, near_ = steps(2.2, 13., 24), steps(1.25, 3.4, 15), steps(.30, 1.6, 24)

    def dark(g):
        fill(g, R(-500, -300, 2920, 1700), '#0b1114')
        x, y = at(0, 300, 12.)
        g.glow(x, y, 130, AMBER, .5 if den else 0)

    def bulbs(lo, hi):
        def draw(g):
            if not den:
                return
            for i, (lx, ly, lz) in enumerate(lamps):
                if i < tat or not lo <= lz < hi:
                    continue
                k = 1.
                if i == 2:                                                       # một bóng sắp hỏng
                    n = math.sin(g.t * 9.) * math.sin(g.t * 5.3 + 1.) * math.sin(g.t * 2.1)
                    k = .45 if n > .34 else 1.
                x, y = at(lx, ly, lz)
                tint, g.tint = g.tint, None                                      # bóng tự phát sáng, không ăn màu môi trường
                g.ellipse(x + 8 / lz, y + 2 / lz, 21 / lz, 12 / lz, '#ffe9b8', outline=False, shade_k=0, alpha=k)
                g.tint = tint
                g.glow(x + 8 / lz, y, 150 / lz ** .8, '#ff9c3c', .95 * k, core=.08)
        return draw

    def near(g):
        """Ống cáp và hộp nối sát ống kính, mờ."""
        for x, w, c in ((1905, 74, '#5c6d73'), (2010, 40, '#7a5b41')):
            g.curve([(x, -320), (x - 26, 300), (x + 10, 900), (x - 14, 1420)], w, c)
        g.rect(1800, 560, 250, 330, '#6f8086', outline=False, r=16)

    b.layer(.6, dark)
    b.layer(.95, tube(far))
    b.layer(.95, bulbs(3.4, 20.), live=True)
    b.layer(.98, tube(mid))
    b.layer(.98, bulbs(1.6, 3.4), live=True)
    b.layer(1., tube(near_))
    b.layer(1., bulbs(.3, 1.6), live=True)
    b.layer(1.6, near, blur=12)
    if den:
        for i, (lx, ly, lz) in enumerate(lamps[:4]):
            if i >= tat:
                x, y = at(lx, ly, lz)
                b.light(x, y + 80, 520 / lz ** .7, '#ff8a2a', .34, flicker=.05, depth=(1., .98, .98, .95)[i])


@asset('HC-BG-022', 'Phòng dây ở đầu bên kia (Khôi)', era='WW3', basis='hư cấu: cùng đời thiết bị với HC-BG-020, ga ngầm phía bên kia sông', look='ww3_phong_day')
def phong_khoi(b, den=True, may=True, ong=False, bien=False):
    """Lật ngược của HC-BG-020: máy thoại gắn vách bên TRÁI, tủ dây gọn ở bên PHẢI, người nghe ở mark 'may' quay mặt sang TRÁI.
    Phòng cao và ngăn nắp hơn: tường ốp gạch men màu đất nung (mảng gạch lạ), vòm trần, bàn gỗ có bếp nhỏ, chậu cây.
    bien=True: lộ tấm biển ga dài trên tường (chỉ vạch, chữ do cảnh tự ghi). Máy thoại thật: HC-PRP-025 (lat=True) tại mark 'ong'.
    ong=False (mặc định): ống nghe đã nhấc; ong=True: ống nghe còn treo."""
    b.floor = 900
    b.mark('may', 800)
    b.mark('ghe', 1150)
    b.mark('ong', 590, 590)
    b.mark('day', 608, 676)                                                       # cổ cắm dây dưới đáy máy
    LX, LY = 910, 250
    wall_c = '#a39a8c'

    def tone(g, a=.76):
        if den:
            warm(g, LX, 430, 640, AMBER, .30)
            falloff(g, LX - 60, 490, 1080, '#0a0810', a, inner=.12)
        else:
            falloff(g, LX, 500, 1100, '#050408', .66)

    def wall(g):
        """Vách trát vữa, dải gạch men màu đất nung ngang ngực, vòm trần cuốn."""
        fill(g, R(-500, -300, 2920, 1130), ['#8f877b', wall_c, '#8d8478'], stops=[0, .4, 1])
        tex(g, R(-500, -300, 2920, 1130), 'dat', 2.2, .34, 'Overlay')
        rnd = g.rng('gạch khôi')
        for j in range(5):
            for i in range(49):
                x, y = -500 + i * 60, 520 + j * 60
                c = '#b5694a' if (i + j) % 2 else '#c98a5e'
                if rnd.random() < .06:
                    c = '#8d8478'                                                # viên đã rơi
                g.rect(x + 1.5, y + 1.5, 57, 57, shade(c, rnd.uniform(-.14, .10)), outline=False, shade_k=0)
                if (i + j) % 2 == 0 and c != '#8d8478':
                    g.ellipse(x + 30, y + 30, 13, 13, shade('#b5694a', rnd.uniform(-.1, .05)), outline=False, shade_k=0)
        fill(g, R(-500, 506, 2920, 16), ['#6d8a86', '#4f6b68'])
        fill(g, R(-500, 820, 2920, 12), '#4f6b68')
        tex(g, R(-500, 506, 2920, 330), 'xuoc', 1.5, .28, 'Overlay')
        if bien:                                                                 # biển ga dài
            g.rect(1010, 330, 470, 96, '#3a4a50', outline=False, r=5)
            g.rect(1022, 342, 446, 72, '#e2dcc8', outline=False, r=3, shade_k=0)
        tone(g)

    def vault(g):
        """Hai sườn vòm và ống to chạy cao: phòng này cao, thoáng."""
        for x0, x1 in ((-500, 520), (520, 1540), (1540, 2560)):
            m = (x0 + x1) / 2
            p = skia.Path()
            p.addRect(skia.Rect.MakeLTRB(x0, -300, x1, 200))
            p = cut(p, S([(x0 + 26, 230), (x0 + 60, 80), (m - 180, -34), (m, -66), (m + 180, -34), (x1 - 60, 80), (x1 - 26, 230), (m, 420)]))
            fill(g, p, ['#6f695f', '#857e72'])
            tex(g, p, 'dat', 1.8, .26, 'Overlay')
        for x in (520, 1540):
            fill(g, R(x - 27, 190, 54, 640), ['#8c8578', '#6c665c'], (x - 27, 0), (x + 27, 0))
            g.rect(x - 38, 176, 76, 26, '#9a9284', outline=False)
        _conduits(g, [([(560, 250), (560, 214), (2420, 214)], 16, '#7c868a'), ([(610, 470), (610, 250), (1300, 250)], 12, '#8a6f52')])
        tone(g)

    def rack(g):
        """Một tủ dây khép gọn, dây bó thẳng hàng; sổ treo."""
        _rack(g, 1292, 300, 838, 196, 'tủ khôi', '#7f7568', .7)
        for i in range(5):                                                       # dây bó song song, buộc đều
            c = ('#2f3639', '#7a3f35', '#3c5560', '#8a7238', '#4a5a40')[i]
            g.c.drawPath(L([(1340 + i * 10, 300), (1340 + i * 10, 262 - i * 9 + 40), (640, 302 - i * 9), (640 - 10 + i * 4, 470)], False), g.stroke_paint(c, 5))
        for x in (760, 900, 1040, 1180):
            g.rect(x, 258, 8, 48, '#d2c8b0', outline=False, shade_k=0)
        g.ellipse(1390, 250, 34, 34, '#d9d6c6', outline='#4c463e', width=5)
        g.line([(1390, 254), (1372, 234)], 3.4, '#a33f30')
        # móc treo áo khoác, mũ
        x = 1590
        fill(g, S([(x - 26, 420), (x + 26, 420), (x + 62, 452), (x + 56, 640), (x + 70, 700), (x - 66, 704), (x - 56, 620), (x - 60, 452)]), ['#6d6459', '#4c453d'])
        g.poly([(x - 34, 418), (x + 38, 418), (x + 22, 388), (x - 22, 388)], '#7a6a4f', outline=False, smooth=True)
        tone(g, .70)

    def table(g):
        """Bàn gỗ với bếp cồn, nồi, chậu cây con; chuyện nấu canh hỏng."""
        x0, x1, y = 1660, 2150, 742
        for x in (x0 + 24, x1 - 24):
            timber(g, [(x, y), (x, 868)], 20, c='#75583f')
        timber(g, [(x0, y), (x1, y)], 24, c='#8d6c4d')
        g.poly([(1700, 730), (1790, 730), (1776, 660), (1714, 660)], '#7f8b8d', outline=False)
        g.rect(1702, 652, 86, 12, '#98a4a5', outline=False, r=4)
        g.line([(1788, 690), (1838, 676)], 8, '#4c5558')
        for i in range(3):
            g.ellipse(1872 + i * 6, 722 - i * 9, 30, 8, '#cfc8b4', outline=False)
        g.poly([(1980, 730), (2040, 730), (2048, 684), (1972, 684)], '#b0694c', outline=False)
        for k in range(7):
            a = -2.7 + k * .37
            g.curve([(2010, 686), (2010 + 26 * math.cos(a), 660 + 24 * math.sin(a)), (2010 + 56 * math.cos(a), 662 + 40 * math.sin(a))], 8, shade('#6f9a5a', -.1 + k * .03))
        tone(g, .70)

    def phone_niche(g):
        """Hốc tường ốp gạch xanh quanh máy thoại, mép kệ có cốc."""
        g.rect(478, 410, 224, 336, '#4f6b68', outline=False, r=6)
        g.rect(490, 422, 200, 312, '#7f9a94', outline=False, r=4)
        for i in range(1, 5):
            g.line([(490 + i * 40, 422), (490 + i * 40, 734)], 2, '#5f7a75', .8)
        for i in range(1, 8):
            g.line([(490, 422 + i * 39), (690, 422 + i * 39)], 2, '#5f7a75', .8)
        if may:
            wall_phone(g, 590, 590, c='#4c423a', ong=ong, lat=True)
        timber(g, [(464, 746), (716, 746)], 16, c='#8d6c4d')
        g.rect(650, 712, 30, 27, '#d9d0b8', outline=False, r=3)
        # lịch gạch ngày: hàng vạch đếm
        g.rect(300, 440, 120, 160, '#d9d2b8', outline=False, shade_k=0)
        for j in range(5):
            for i in range(5):
                g.line([(316 + i * 15, 458 + j * 28), (316 + i * 15, 476 + j * 28)], 2.6, '#5c5546', .75)
            g.line([(312, 472 + j * 28), (382, 460 + j * 28)], 2.6, '#a33f30', .75)
        tone(g, .60)

    def lamp(g):
        """Bóng đèn trần treo thấp, chao tráng men tròn (khác chao của An)."""
        r = 1.3 * math.sin(g.t * .62 + 1.2)
        with g.at(LX, -40, rot=r * .6):
            g.line([(0, 0), (0, 262)], 3, '#2c2a28')
            g.poly([(-58, 280), (58, 280), (44, 262), (14, 250), (-14, 250), (-44, 262)], '#c9c2b0', outline=False)
            g.ellipse(0, 286, 14, 15, '#fff0c0' if den else '#8f8c84', outline=False, shade_k=0)
            if den:
                g.glow(0, 286, 74, '#ffd488', .95, core=.12)

    def floor(g):
        floor_planks(g, 822, 1390, 900, 470, '#7d6a55', step=130, across=False)
        soft(g, R(-500, 814, 2920, 26), '#0c0a10', .6, 10)
        fill(g, L([(560, 868), (1000, 868), (1040, 940), (500, 940)]), ['#7d8f86', '#64766e'])                 # thảm nhỏ
        for x in (600, 700, 800, 900):
            g.line([(x, 868), (x + (x - 780) * .12, 940)], 5, '#b5a581', .6)
        if den:
            falloff(g, LX, 880, 1150, '#0a0810', .80, inner=.10, sy=.5)
            pool(g, LX, 900, 560, 90, AMBER, .55)
        else:
            falloff(g, LX, 880, 1100, '#050408', .66, sy=.5)
        # ghế: ghế gỗ có lưng tựa ở mark 'ghe'
        x, y = 1150, 900
        contact(g, x, y, 60, 8, .55)
        for q in ((x - 44, y, x - 40, y - 84), (x + 44, y, x + 40, y - 84), (x + 30, y - 12, x + 32, y - 84), (x + 40, y - 84, x + 54, y - 196), (x + 14, y - 84, x + 28, y - 190)):
            timber(g, [q[:2], q[2:]], 11, c='#8d6c4d')
        g.rect(x - 52, y - 94, 104, 13, '#9a7856', outline=False, r=4)
        for yy in (130, 160, 188):
            timber(g, [(x + 16, y - yy), (x + 50, y - yy - 2)], 11, c='#9a7856')

    def near(g):
        fill(g, R(-460, -300, 190, 1700), ['#a89c8c', '#8c8172'])
        g.rect(1980, 1000, 420, 400, '#a08468', outline=False, r=8)

    b.layer(.72, wall)
    b.layer(.78, vault)
    b.layer(.86, rack)
    b.layer(.90, table)
    b.layer(.92, phone_niche)
    b.layer(.93, lamp, live=True)
    b.layer(1., floor)
    b.layer(1.7, near, blur=11)
    if den:
        b.light(LX, LY, 460, AMBER, .50, flicker=.16, depth=.93)
        b.light(LX, 640, 720, AMBER, .18, flicker=.14)


@asset('HC-BG-032', 'Mặt giấy thư cũ phủ kín khung cho tiêu đề và chữ hiện', era='ALL', basis='giấy viết thư kẻ tay gấp tư, ngả vàng; vết ố và nếp gấp vẽ tay', look='ww1_lan_dem')
def giay_thu(b, den=True, vet=True):
    """Vùng x 440..1480, y 380..820 để sạch cho chữ. den: ánh đèn dầu chập chờn quét lên giấy; vet: vết mực, vết ố ở mép."""
    b.floor = 880
    b.mark('chu', 960, 600)
    c = '#efe0bd'

    def paper(g):
        fill(g, R(-500, -300, 2920, 1700), [shade(c, .10), c, shade(c, -.10)], (0, -300), (2420, 1400))
        for kind, sc, a in (('may', 3.2, .34), ('dat', 1.1, .20), ('min', .8, .22)):
            tex(g, R(-500, -300, 2920, 1700), kind, sc, a, 'Overlay')
        rnd = g.rng('xơ giấy')
        for _ in range(420):                                                     # xơ giấy
            x, y, t = rnd.uniform(-500, 2420), rnd.uniform(-300, 1400), rnd.uniform(0, 6.28)
            n = rnd.uniform(8, 30)
            g.curve([(x, y), (x + n * .5 * math.cos(t) + 3, y + n * .5 * math.sin(t)), (x + n * math.cos(t), y + n * math.sin(t))], 1.3, rnd.choice(('#b89d6c', '#fffaf0', '#a88a5a')), rnd.uniform(.12, .34))

    def folds(g):
        """Nếp gấp tư: mỗi nếp một mép sáng một mép tối, giao nhau sờn thủng nhẹ."""
        for y in (236, 912):
            fill(g, R(-500, y, 2920, 90), [('#6b4f2c', .26), ('#6b4f2c', 0)])
            fill(g, R(-500, y - 60, 2920, 60), [('#fff8e6', 0), ('#fff8e6', .36)])
            g.line([(-500, y), (300, y + 1), (960, y - 2), (1500, y + 1), (2420, y)], 2.6, '#8f7142', .75)
        for x in (330, 1610):
            fill(g, R(x, -300, 80, 1700), [('#6b4f2c', .22), ('#6b4f2c', 0)], (x, 0), (x + 80, 0))
            fill(g, R(x - 50, -300, 50, 1700), [('#fff8e6', 0), ('#fff8e6', .32)], (x - 50, 0), (x, 0))
            g.line([(x, -300), (x + 1, 240), (x - 2, 900), (x, 1400)], 2.4, '#8f7142', .65)
        for x in (330, 1610):
            for y in (236, 912):
                g.ellipse(x, y, 15, 10, '#7a5c34', outline=False, shade_k=0, alpha=.5, blur=5)
                g.poly([(x - 7, y - 1), (x + 2, y - 5), (x + 8, y + 1), (x + 1, y + 4)], '#3a2a1a', outline=False, shade_k=0, alpha=.8)

    def marks(g):
        """Vết ố, giọt mực và nét chữ mặt sau hằn qua, chỉ nằm ngoài vùng chữ."""
        if not vet:
            return
        for x, y, r, w in ((1850, 190, 118, 10), (1836, 204, 112, 4)):                # vòng cốc
            g.c.drawPath(O(x, y, r, r * .97), g.stroke_paint('#a8814c', w, .34))
        for x, y, rx, ry, a in ((60, 1010, 330, 190, .26), (2120, 960, 280, 330, .24), (120, 60, 240, 150, .20)):
            soft(g, O(x, y, rx, ry), '#a87f46', a, 40)
        rnd = g.rng('mực rơi')
        for x, y, r in ((1712, 948, 17), (1752, 972, 7), (1690, 984, 4), (214, 958, 9), (240, 940, 4)):
            q = [(x + r * rnd.uniform(.8, 1.15) * math.cos(t * .785), y + r * rnd.uniform(.8, 1.15) * math.sin(t * .785)) for t in range(8)]
            g.poly(q, '#2c2230', outline=False, smooth=True, shade_k=0, alpha=.82)
        for y in (46, 104, 162, 980, 1040, 1100):                                  # chữ mặt sau hằn qua
            x = 420
            while x < 1530:
                w = rnd.uniform(36, 120)
                g.curve([(x + i * w / 6, y + rnd.uniform(-8, 8)) for i in range(7)], 3.4, '#8a6f52', .17)
                x += w + rnd.uniform(18, 40)

    def lamp(g):
        k = 1 + .05 * math.sin(g.t * 5.1) + .03 * math.sin(g.t * 12.7)
        g.glow(1240 + 14 * math.sin(g.t * .7), 300, 1500 * k, '#ffd08a', .26 * k)

    def dark(g):
        falloff(g, 1010, 560, 1420, '#2a180c', .62, inner=.42, sy=.72)

    def corner(g):
        """Cán bút và mép tờ giấy khác ở góc gần máy, mờ."""
        fill(g, L([(-700, 1010), (120, 1120), (60, 1500), (-700, 1500)]), ['#dccba2', '#b09a6c'])
        g.limb([(1880, 1190), (2160, 1030), (2560, 800)], 20, 36, '#8a3f2a', outline=False)
        g.limb([(1820, 1225), (1880, 1190)], 12, 22, '#a68a4c', outline=False)

    b.layer(.90, paper)
    b.layer(.94, folds)
    b.layer(1., marks)
    if den:
        b.layer(1., lamp, live=True)
    b.layer(1., dark)
    b.layer(1.35, corner, blur=9)
