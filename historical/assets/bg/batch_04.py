"""Bối cảnh HC-BG-033..054: Chiến Quốc (sảnh chuông, lò đúc, nhà cửi, trại sông Hoài, đầm sen, kênh, cửa chợ, huyện đình, nhà giam, vườn dâu, đường dài)
và Trung cổ (Tây Đô, mỏ đá, đồng đêm, Thăng Long, mộ Heike, eo biển, kho sách Baghdad, đường núi Maragha).

Mặt diễn ở độ sâu 1, sàn y≈885–900, người cao khoảng 330 px; khoảng x 500–1500 để trống cho người đứng nói chuyện.
Chỉ vẽ nơi chốn, đời thường và hệ quả; cờ trơn một màu, không chữ có thật, không phù hiệu.
"""
from ...core.registry import asset
from .kit_a_canh import *


# ================================================================ dùng riêng trong lô
def chuong(g, x, y, h, c='#a98a4c', quay=1., key=0, chu=0., treo=16):
    """Chuông đồng thân dẹt miệng vòm; (x, y) là đỉnh thân, h cao thân, quay<1: nhìn xiên; chu 0..1: vạch chữ nạm vàng sáng lên."""
    w = h * .74 * quay
    g.line([(x, y - treo), (x, y + 2)], h * .11, shade(c, -.35))                  # cán treo
    B(g, x - h * .10, y - h * .10, h * .20, h * .05, shade(c, .12), r=2)
    p = skia.Path()
    p.moveTo(x - w * .36, y)
    p.lineTo(x + w * .36, y)
    p.lineTo(x + w * .52, y + h)
    p.quadTo(x, y + h * .74, x - w * .52, y + h)
    p.close()
    s = 1 if g.light.dx < 0 else -1
    fill(g, p, [shade(c, -.20), shade(c, .42), c, shade(c, -.55)], (x - s * w * .5, 0), (x + s * w * .5, 0), [0, .26, .55, 1])
    tex(g, p, 'dat', .8, .35, 'Overlay', off=(x, y))
    if h > 26:
        with g.clip(p):
            for j in range(3):
                for i in (-1, 1):
                    for k in range(3):
                        u = (.14 + k * .115) * i * (1 + .22 * (j + 1) / 4)
                        r = h * .028
                        E(g, x + u * w, y + h * (.12 + .13 * j) + r * .6, r * 1.2, r * 1.1, shade(c, -.6), .7)
                        E(g, x + u * w, y + h * (.12 + .13 * j), r, r, shade(c, .35))
            g.line([(x - w * .5, y + h * .54), (x + w * .5, y + h * .54)], h * .018, shade(c, -.55), .7)
            for i in (-1, 1):
                g.line([(x + i * w * .055, y + h * .04), (x + i * w * .075, y + h * .52)], h * .014, shade(c, -.5), .6)
            for i in range(5):                                                    # nét chữ trên thành chuông: chỉ là vạch
                xx = x + (i - 2) * w * .13
                for j in range(3):
                    g.line([(xx, y + h * (.60 + .055 * j)), (xx + w * .05 * (1 if (i + j) % 2 else -1), y + h * (.63 + .055 * j))], max(1.1, h * .013), mix(shade(c, -.5), '#ffe08a', chu), .5 + .5 * chu)
    g.c.drawPath(p, g.stroke_paint(shade(c, -.6), max(1.2, h * .012), .6))
    q = skia.Path()
    q.moveTo(x + w * .52, y + h)
    q.quadTo(x, y + h * .74, x - w * .52, y + h)
    g.c.drawPath(q, g.stroke_paint(shade(c, .35), max(1.4, h * .02), .7))


def tuong_dong(g, x, y, h, c='#8f7440'):
    """Tượng người đồng đỡ xà: áo dài, hai tay giơ lên đầu."""
    fill(g, S([(x - h * .10, y - h * .72), (x + h * .10, y - h * .72), (x + h * .13, y - h * .36), (x + h * .20, y), (x - h * .20, y), (x - h * .13, y - h * .36)]), [shade(c, .28), c, shade(c, -.45)], (x - h * .2, 0), (x + h * .2, 0), [0, .45, 1])
    for k in (-1, 1):
        g.line([(x + k * h * .09, y - h * .68), (x + k * h * .19, y - h * .80), (x + k * h * .15, y - h * .99)], h * .062, shade(c, .10 if k < 0 else -.25))
    g.line([(x - h * .13, y - h * .40), (x + h * .13, y - h * .40)], h * .035, shade(c, -.5))
    E(g, x, y - h * .83, h * .075, h * .10, shade(c, .18))
    B(g, x - h * .085, y - h * .97, h * .17, h * .07, shade(c, -.2), r=2)


def xa_son(g, a, b, t, key):
    """Xà gỗ sơn then vẽ hoa văn đỏ vàng, đầu bịt đồng."""
    (xa, ya), (xb, yb) = a, b
    n = max(4, int(abs(xb - xa) / 34))
    fill(g, L([(xa, ya - t[0] / 2), (xb, yb - t[1] / 2), (xb, yb + t[1] / 2), (xa, ya + t[0] / 2)]), ['#4a342c', '#2a1d1b', '#1c1416'])
    for i in range(n):
        u, v = (i + .15) / n, (i + .85) / n
        p, q = (lerp(xa, xb, u), lerp(ya, yb, u)), (lerp(xa, xb, v), lerp(ya, yb, v))
        w = lerp(t[0], t[1], u)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        g.line([(p[0], p[1] + w * .2), (m[0], m[1] - w * .22), (q[0], q[1] + w * .2)], max(1.4, w * .12), '#b8573a', .9)
        E(g, m[0], m[1] + w * .14, w * .10, w * .10, '#d2a452')
    for (x, y), w in ((a, t[0]), (b, t[1])):
        B(g, x - w * .5, y - w * .62, w, w * 1.24, '#a5843f', r=3, k=.3)


# ================================================================ HC-BG-033
@asset('HC-BG-033', 'Sảnh nhạc nước Tăng, giàn chuông ba tầng hình thước thợ', era='CQ', basis='giàn chuông mộ Tăng hầu Ất ở Tùy Châu, khoảng 433 TCN: 65 quả treo ba tầng, giàn hai cánh vuông góc, xà sơn then bịt đồng, tượng người đồng đỡ xà; sảnh cột sơn và rèm tre dựng theo nhà nền cao thời Chiến Quốc', look='cq_ngay_gio')
def sanh_chuong(b, troi='ngay', chu=0., goc=True):
    """Đứng trong sảnh nhìn vào góc giàn chuông, cánh dài chạy sang phải, cánh ngắn lùi về phía máy bên trái. Mark: 'goc' trước quả chuông to nhất, quay PHẢI là nhìn dọc giàn;
    'gian' giữa cánh dài, 'quan' chỗ quan đứng ghi sổ. troi: 'ngay' nắng qua rèm cao, 'dem' đèn dầu; chu 0..1: chữ vàng trên chuông sáng dần; goc=False: trống móc ở góc, quả to nhất đã hạ xuống."""
    dem = troi == 'dem'
    b.floor = 892
    b.mark('goc', 660)
    b.mark('gian', 1060)
    b.mark('quan', 1500)
    CX, FY, HY = 590, 838, 548                                                    # góc giàn, chân giàn, tầm mắt
    c = '#ab8c4c'

    def P(X, Y, s):
        """Điểm trên cánh ngắn: s=1 ở góc, to dần về phía máy."""
        return CX - (s - 1) * 1150, HY + (FY - HY - Y) * s

    def wall(g):
        """Vách sau: khoảng hở cao treo rèm tre, dưới là vách sơn đỏ sẫm, cột tròn."""
        g.vgrad(-500, -300, 2920, 700, ['#fff2cf', '#ffe9ba', '#f2d79c'] if not dem else ['#2b3a5c', '#33456a', '#3c4c6e'])
        for i in range(12):                                                       # rèm tre cuốn lửng, dài ngắn khác nhau
            x = -470 + i * 250
            h = (250, 170, 300, 210)[i % 4]
            fill(g, R(x, 40, 214, h), [('#a88a4e', .95), ('#c9a85e', .92)])
            for j in range(int(h / 9)):
                g.line([(x, 46 + j * 9), (x + 214, 46 + j * 9)], 1.8, '#6d5530', .55)
            for u in (.16, .84):
                g.line([(x + 214 * u, 40), (x + 214 * u, 46 + h)], 4, '#7a3b2c', .9)
            B(g, x - 4, 34 + h, 222, 15, '#8a6c3a', r=7, k=.3)
            for u in (.16, .84):
                g.line([(x + 214 * u, 49 + h), (x + 214 * u, 82 + h)], 5, '#a8402c')
        fill(g, R(-500, 378, 2920, 480), ['#6a3a34', '#552e2c', '#3a2226'])
        tex(g, R(-500, 378, 2920, 480), 'dat', 1.7, .4, 'Overlay')
        for y, q in ((378, '#2c1f1e'), (404, '#b98d44'), (412, '#2c1f1e')):
            B(g, -500, y, 2920, 22 if q != '#b98d44' else 7, q)
        rnd = g.rng('vân vách')
        for i in range(26):                                                       # dải hoa văn cuộn mây rất mờ trên vách
            x = -480 + i * 114
            g.c.drawPath(O(x, 470, 26, 26), g.stroke_paint('#a5543c', 5, .5))
            g.curve([(x + 26, 470), (x + 56, 440), (x + 88, 470)], 5, '#a5543c', .5)
        for x in (-340, 160, 1000, 1500, 2000):
            post(g, x, -300, 860, 52, '#7d2f26', round_=True)
            for y in (330, 356):
                B(g, x - 28, y, 56, 9, '#c29a4a', k=.3)
        fill(g, R(-500, -300, 2920, 350), [('#241815', 1.), ('#33211b', 1.)])          # xà và trần tối
        for i in range(16):
            B(g, -470 + i * 188, -80, 34, 130, '#4a2f24', k=.4)
        B(g, -500, 24, 2920, 26, '#5a3527', k=.3)
        if dem:
            falloff(g, 1290, 560, 1300, '#0a0a18', .72, inner=.08)

    def rack(g):
        """Giàn chuông: cánh dài chính diện, cánh ngắn phối cảnh về phía máy."""
        soft(g, L([(CX - 20, 826), (1690, 826), (1700, 868), (CX - 10, 868)]), '#160d10', .5, 14)
        soft(g, L([P(0, 0, 1.), P(0, 0, 1.27), (P(0, 0, 1.27)[0] + 120, P(0, 0, 1.27)[1] + 8), (CX + 60, FY + 10)]), '#160d10', .5, 14)
        T = (394, 306, 196)                                                      # cao ba xà
        # cánh dài: xà, tượng, chuông
        for i, Y in enumerate(T):
            xa_son(g, (CX, FY - Y), (1660 - i * 0, FY - Y), ((20, 20), (26, 26), (30, 30))[i], f'xà{i}')
        for x in (CX + 6, 1128, 1650):
            fill(g, S([(x - 46, FY + 4), (x - 38, FY - 20), (x + 38, FY - 20), (x + 46, FY + 4)]), ['#b59450', '#5e4a2a'])
            tuong_dong(g, x, FY - 18, 164, '#94783f')
            tuong_dong(g, x, FY - 210, 84, '#94783f')
        for x in (CX + 6, 860, 1128, 1400, 1650):
            g.line([(x, FY - 300), (x, FY - 392)], 9, '#8f7440')
        for i in range(19):
            x = 640 + i * 54.5
            chuong(g, x, FY - 372, 34 - 8 * abs(i / 18 - 0) * .7, shade(c, .10), key=i, chu=chu, treo=9)
        for i in range(12):
            chuong(g, 668 + i * 82, FY - 280, 78 - 2.3 * i, shade(c, -.02 if i % 3 else .06), key=i, chu=chu)
        for i in range(7):
            h = (0, 154, 146, 138, 128, 120, 112)[i]
            if i and abs(700 + i * 142 - 1128) > 40:
                chuong(g, 700 + i * 142, FY - 176, h, shade(c, -.08), key=i, chu=chu)
        # cánh ngắn
        for i, Y in enumerate(T):
            w = (20, 26, 30)[i]
            xa_son(g, P(0, Y, 1.27), P(0, Y, 1.), (w * 1.27, w), f'xà ngắn{i}')
        x, y = P(0, 0, 1.27)
        fill(g, S([(x - 58, y + 5), (x - 48, y - 25), (x + 48, y - 25), (x + 58, y + 5)]), ['#b59450', '#5e4a2a'])
        tuong_dong(g, x, y - 23, 164 * 1.27, '#94783f')
        tuong_dong(g, P(0, 206, 1.27)[0], P(0, 206, 1.27)[1], 84 * 1.27, '#94783f')
        for i in range(6):
            s = 1.045 + i * .037
            chuong(g, *P(0, 372, s), 36 * s, shade(c, .06), quay=.62, treo=9)
        for i in range(5):
            s = 1.05 + i * .044
            chuong(g, *P(0, 280, s), 90 * s, c, quay=.58, chu=chu)
        for i in range(3):
            s = 1.10 + i * .055
            chuong(g, *P(0, 176, s), 158 * s, shade(c, -.06), quay=.56, chu=chu)
        if goc:                                                                  # quả to nhất ở góc, thấp sát sàn
            chuong(g, 684, FY - 178, 172, shade('#c49b50', .12), chu=chu)
            warm(g, 668, 720, 170, '#fff0b8', .0 if dem else .30)
        else:
            for k in (-1, 1):
                g.line([(684 + k * 9, FY - 184), (684 + k * 9, FY - 150)], 5, '#8f7440')
        if dem:
            falloff(g, 1290, 640, 900, '#0b0a16', .66, inner=.12)
            warm(g, 1290, 700, 560, '#ffb45e', .5)
        else:
            warm(g, 640, 640, 420, '#ffe6a6', .42)
            falloff(g, 760, 560, 1250, '#20130f', .42, inner=.4)

    def beams(g):
        if not dem:                                                              # nắng trưa lọt qua rèm cao rọi vào góc giàn
            for x, w, a in ((150, 120, .34), (420, 90, .26), (820, 130, .20), (1290, 100, .16)):
                shaft(g, [(x, 60), (x + w, 60), (x + w + 430, 900), (x + 300, 900)], '#ffe9b0', a, 16)
            bui(g, 260, 1500, 200, 820, 40, '#fff0c0', .8, 2.4)

    def floor(g):
        floor_planks(g, 836, 1390, 960, HY, '#6e4a38', step=150, fy=892, key='sàn sảnh', across=False)
        rnd = g.rng('chiếu')
        for x0, x1, k in ((-420, 420, 0), (520, 1500, 1), (1600, 2400, 2)):       # chiếu cói viền vải
            q = [(lerp(960, x0, .80), 874), (lerp(960, x1, .80), 874), (lerp(960, x1, 1.32), 1052), (lerp(960, x0, 1.32), 1052)]
            fill(g, L(q), ['#b99c63', '#a48650'])
            with g.clip(L(q)):
                for i in range(48):
                    u = i / 47
                    g.line([(lerp(q[0][0], q[1][0], u), q[0][1]), (lerp(q[3][0], q[2][0], u), q[3][1])], 2.2, '#7d6238', .32)
                for v in (.2, .4, .6, .8):
                    y = lerp(874, 1052, v ** 1.3)
                    g.line([(-600, y), (2500, y)], 2, '#d9c088', .3)
            for a, d in ((q[0], q[1]), (q[3], q[2])):
                g.line([a, d], 9 if a[1] < 900 else 15, '#5e2a26', cap='butt')
        g.glow(820, 900, 520, '#ffe6b0', .0 if dem else .34, sy=.16)
        for x, h in ((684, 172), (840, 150), (980, 142), (1260, 124), (1400, 116)):      # bóng chuông soi trên sàn bóng
            soft(g, O(x, 868, h * .4, 9), '#1c1011', .5, 6)
        falloff(g, 860 if not dem else 1290, 880, 1300, '#140c12', .6 if not dem else .75, inner=.2, sy=.8)
        if dem:
            pool(g, 1290, 884, 460, 90, '#ffb45e', .5)
        den_dia(g, 1290, 868, 20)
        timber(g, [(1290, 892), (1290, 868)], 10, c='#4a3527', grain=0)
        E(g, 1290, 893, 34, 7, '#3a2820')
        fade_top(g, 834, 850)

    def lamp(g):
        ngon(g, 1290, 856, 34, 260 if dem else 90, .8)

    def near(g):
        """Tiền cảnh: vành trống lớn nép góc dưới phải (thấp hơn thân người đứng ở 'quan'), rèm lụa bên trái."""
        c2 = truoc('#7a2c24')
        fill(g, O(2060, 1140, 250, 270), [shade(c2, .1), shade(c2, -.4)])
        fill(g, O(2000, 1130, 190, 236), [truoc('#cdb184'), truoc('#8a7048')])
        g.c.drawPath(O(2000, 1130, 190, 236), g.stroke_paint(truoc('#b98d44'), 16))
        for i in range(6):
            x = -330 + i * 58
            fill(g, L([(x, -300), (x + 60, -300), (x + 44 - i * 6, 1420), (x - 10 - i * 8, 1420)]), [truoc('#8a3a30'), truoc('#4a1e1e'), truoc('#7a3028')], (x, 0), (x + 60, 0))

    b.layer(.45, wall)
    b.layer(.90, rack)
    b.layer(.905, beams, live=True)
    b.layer(1., floor)
    b.layer(1., lamp, live=True)
    b.layer(1.55, near, blur=10)
    if dem:
        b.light(1290, 780, 520, '#ffb45e', .4, flicker=.12)
    else:
        b.light(560, 460, 700, '#ffe9b0', .20, depth=.9)


# ================================================================ HC-BG-034
@asset('HC-BG-034', 'Lò đúc ven sông buổi sớm, hàng khuôn đất', era='CQ', basis='xưởng đúc đồng nước Tăng–Sở thế kỷ V TCN: khuôn đất nhiều mảnh, lò đất hình trụ có miệng gió, lán cột gỗ lợp tranh, bến sông cọc tre; dựng chung chung, không vẽ quy trình đúc', look='cq_som_mai')
def lo_duc(b, troi='som', lua=True, gio=1.):
    """Lán đúc bên trái mở ra bến sông bên phải, mặt trời mọc trên nước. Mark: 'lo' cạnh lò, quay TRÁI là nhìn lửa; 'khuon' giữa hàng khuôn; 'ben' đầu cầu ván xuống bến.
    troi: 'som' | 'chieu' | 'dem'; lua=False: lò nguội."""
    b.floor = 895
    b.mark('lo', 640)
    b.mark('khuon', 1010)
    b.mark('ben', 1460)
    dem = troi == 'dem'
    b.sky = '#e6d4b8'
    SX, SY = 1440, 430

    def sky(g):
        if dem:
            q = ['#1d2846', '#2d3d63', '#4a5a7e']
        else:
            q = ['#9fb9c9', '#cfd8d2', '#f6e2b8', '#ffd59a'] if troi == 'som' else ['#7d9cc0', '#d9bd9c', '#f7b06a', '#ff9a52']
        g.vgrad(-500, -300, 2920, 950, q)
        if dem:
            stars(g, -500, 2420, -280, 480, 170, a=.95)
            trang(g, 1500, 190, 32)
        else:
            may_dai(g, -500, 60, 2920, 420, '#fff6e6', .5, 2.2, 3.4)
            mat_troi(g, SX, SY, 46, '#fff0c0', '#ffc878', .75, 12)

    def far(g):
        nui(g, 520, 90, '#8fa3ad' if not dem else '#33425f', 'đồi xa', .0032, '#c9ccc0' if not dem else '#4a5a78', 620)
        nui(g, 556, 46, '#7f9484' if not dem else '#2a3850', 'đồi gần', .006, '#aab3a0' if not dem else '#3b4b66', 620)
        mist(g, 556, 40, '#fff3da' if not dem else '#7f92b6', .55, 'sương sông', 10)

    def river(g):
        mat_nuoc(g, 560, 900, ['#ffe4b0', '#c8cfc4', '#8fa6a8'] if not dem else ['#5b6d92', '#33456a', '#22304c'], 'sông Vân', n=110, a=.3, stops=[0, .4, 1])
        if not dem:
            g.glow(SX, 566, 700, '#ffd58e', .55, sy=.10)
            for i in range(16):                                                  # vệt nắng dài trên nước
                y = 566 + i * i * 1.2
                E(g, SX + (8 if i % 2 else -10), y, 60 + i * 9, 2.2 + i * .35, '#fff4cc', .7 - i * .03)
        for x, w in ((900, 260), (1740, 300), (300, 240)):                        # bãi lau xa
            lau(g, x - w, x + w, 575, 34, '#8f8f64' if not dem else '#33425a', f'lau xa{x}', 120, None, w=2.)
        # chiếc thuyền độc mộc neo xa
        fill(g, S([(1130, 648), (1150, 666), (1300, 668), (1332, 640), (1290, 652), (1170, 654)]), ['#6b5140', '#33251f'])
        g.line([(1290, 654), (1322, 560)], 3, '#5a4636')
        E(g, 1230, 672, 110, 5, '#4d5a5a', .5)

    def glint(g):
        lap_lanh(g, SX - 340, SX + 340, 580, 840, '#fff6d8' if not dem else '#cfe0ff', .8 if not dem else .5, 46)
        drift(g, 580, 60, '#fff2dc' if not dem else '#93a8cc', .24, 6, 7.)

    def bank(g):
        """Bờ gần, cầu ván và bè tre."""
        w = [(x, 822 + 10 * math.sin(x * .011) + 5 * math.sin(x * .037)) for x in range(-500, 2421, 30)]
        fill(g, L([(-500, 960), *w, (2420, 960)]), ['#8c7a58', '#7a6648'])
        lau(g, 1660, 2380, 852, 190, '#93885a', 'lau bến', 70, '#cdbd8e', w=4)
        lau(g, 700, 900, 832, 60, '#93885a', 'lau thấp', 40, None, w=2.6)
        for x in (1392, 1470, 1556, 1640):
            timber(g, [(x, 850), (x + 3, 742 + (x - 1392) * .10)], 13, c='#6b5542')
        q = [(1340, 838), (1700, 770), (1770, 782), (1440, 862)]
        contact(g, 1540, 836, 220, 12, .35)
        fill(g, L(q), ['#b39a74', '#8a7050'])
        for i in range(1, 11):
            u = i / 11
            g.line([(lerp(q[0][0], q[1][0], u), lerp(q[0][1], q[1][1], u)), (lerp(q[3][0], q[2][0], u), lerp(q[3][1], q[2][1], u))], 2.4, '#4a382a', .7)
        g.line([q[3], q[2]], 9, '#5e4936', cap='butt')

    def mould(g, x, y, s, k):
        """Khuôn đất ghép mảnh, buộc dây, miệng rót tròn."""
        c = shade('#b98f68', (.06, -.10, .0, -.05)[k % 4])
        contact(g, x, y, 48 * s, 7 * s, .45)
        fill(g, S([(x - 40 * s, y), (x - 43 * s, y - 48 * s), (x - 30 * s, y - 84 * s), (x + 30 * s, y - 84 * s), (x + 43 * s, y - 48 * s), (x + 40 * s, y)]), [shade(c, -.3), shade(c, .24), c, shade(c, -.4)][::1 if g.light.dx < 0 else -1], (x - 42 * s, 0), (x + 42 * s, 0), [0, .3, .6, 1])
        g.line([(x, y - 80 * s), (x + 3 * s, y - 2)], 2.4 * s, shade(c, -.55), .7)
        g.line([(x - 42 * s, y - 40 * s), (x + 42 * s, y - 38 * s)], 2. * s, shade(c, -.55), .5)
        for q in (22, 62):
            g.curve([(x - 41 * s, y - q * s), (x, y - (q - 5) * s), (x + 41 * s, y - q * s)], 5 * s, '#8d7748')
        E(g, x, y - 84 * s, 30 * s, 8 * s, shade(c, .28))
        E(g, x, y - 84 * s, 13 * s, 4 * s, '#3a2620')

    def yard(g):
        """Sân đất nện, lò đất, hàng khuôn, đống than."""
        ground(g, 846, '#a0855f', pebbles=70, a=.3)
        soft(g, L([(-500, 850), (700, 850), (560, 1100), (-500, 1300)]), '#2a1f20', .5, 40)
        for i in range(26):                                                      # tro và vụn than quanh lò
            r = g.rng(f'tro{i}')
            E(g, r.uniform(180, 760), r.uniform(872, 980), r.uniform(10, 40), r.uniform(3, 8), '#4a4240', .35)
        if lua:
            pool(g, 560, 896, 420, 70, '#ff9a44', .55)
        if dem:
            falloff(g, 470, 830, 1500, '#080a18', .72, inner=.12, sy=.8)
        fade_top(g, 842, 862)

    def forge(g):
        """Lò đất, bễ gió, hàng khuôn."""
        # bễ gió: hòm da sau lò
        fill(g, S([(90, 858), (96, 790), (190, 776), (262, 806), (262, 858)]), ['#8a6244', '#4e3628'])
        for i in range(4):
            g.curve([(120 + i * 34, 782), (128 + i * 34, 820), (122 + i * 34, 856)], 3, '#38261e', .7)
        g.line([(262, 836), (352, 842)], 17, '#6d5442')
        c = '#a87856'
        contact(g, 450, 876, 180, 18, .5)
        than = S([(318, 874), (334, 760), (362, 640), (398, 566), (502, 566), (538, 640), (566, 760), (582, 874)])
        fill(g, than, [shade(c, -.35), c, shade(c, .22), shade(c, -.25)], (318, 0), (582, 0), [0, .35, .68, 1])
        tex(g, than, 'dat', 1.1, .4, 'Overlay')
        rnd = g.rng('lò')
        for i in range(9):
            y = 600 + i * 31
            g.curve([(330, y), (450, y + 7), (570, y)], 2, shade(c, -.5), .3)
        for i in range(8):
            x, y = rnd.uniform(350, 545), rnd.uniform(620, 740)
            g.line([(x, y), (x + rnd.uniform(-12, 12), y + 22), (x + rnd.uniform(-16, 16), y + 44)], 2, shade(c, -.7), .6)
        E(g, 450, 568, 56, 14, '#2a1a18')
        g.poly([(398, 872), (402, 806), (424, 776), (476, 776), (498, 806), (502, 872)], '#2c1712', outline=False, shade_k=0)
        if lua:
            g.poly([(406, 872), (410, 810), (428, 784), (472, 784), (490, 810), (494, 872)], '#ffb04a', outline=False, shade_k=0)
            g.glow(450, 836, 150, '#fff0b0', .9)
            warm(g, 450, 826, 460, '#ff9a44', .55, sy=.8)
        for i, (x, y, s) in enumerate(((1176, 868, .92), (1262, 872, 1.02), (1356, 878, .86), (1592, 884, 1.06), (1694, 888, 1.16), (1806, 892, .98), (1238, 846, .7), (1650, 852, .8))[::-1]):
            mould(g, x, y, s, i)
        for x, y, r in ((760, 866, 13), (786, 870, 10), (738, 871, 9)):            # vụn khuôn vỡ
            Q(g, [(x - r, y), (x - r * .3, y - r), (x + r, y - r * .4), (x + r * .7, y + r * .3)], '#c39a74')
        if dem:
            falloff(g, 470, 830, 1500, '#080a18', .72, inner=.12, sy=.8)

    def fire(g):
        if lua:
            tu_sang(lambda q: ngon_lua(q, 450, 872, 70 + 6 * math.sin(q.t * 3)))(g)
            tan_lua(g, 450, 560, 260, 40, 12, key='tàn lò', gio=50 * gio)
            smoke(g, 450, 556, 330, 34, '#c9bba8' if not dem else '#6a6470', .3, 8, .07, 'khói lò', 90 * gio)

    def shed(g):
        """Lán tranh bên trái: cột tròn, mái dốc, xà treo dây."""
        for x, w in ((60, 34), (806, 30)):                                       # cột phải lùi khỏi mark 'lo' để không cắt mặt người
            post(g, x, 180, 880, w, '#7a5c42', round_=True)
            contact(g, x, 882, 40, 8, .4)
        timber(g, [(-500, 214), (874, 252)], 26, c='#6d5039')
        thatch(g, [(-500, -260), (520, -120), (960, 302), (-500, 262)], '#a98f5e', 'mái lò', 7, 86)
        soft(g, L([(-500, 262), (960, 302), (956, 332), (-500, 300)]), '#1c1412', .6, 9)
        for x, d in ((186, 120), (262, 92), (566, 110)):                           # móc treo kìm, dây
            g.line([(x, 236), (x, 236 + d)], 3, '#4a3a2c')
            g.curve([(x - 9, 236 + d), (x - 6, 262 + d), (x + 8, 256 + d), (x + 4, 238 + d)], 5, '#3a3432')

    def near(g):
        lau(g, 1690, 2300, 1400, 520, truoc('#7d7448'), 'lau gần', 26, truoc('#b7a878'), w=12)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.16, far)
    b.layer(.40, river)
    b.layer(.41, glint, live=True)
    b.layer(.86, bank)
    b.layer(1., yard)
    b.layer(1., forge)
    b.layer(1., fire, live=True)
    b.layer(1.001, shed)
    b.layer(1.6, near, blur=11)
    if lua:
        b.light(450, 820, 420, '#ff9a44', .5, flicker=.25)
    if not dem:
        b.light(SX, SY, 620, '#ffe2a8', .32, depth=.05)


# ================================================================ HC-BG-035
@asset('HC-BG-035', 'Nhà vách đất có khung cửi, sân mở ra luống dâu', era='CQ', basis='nhà dân vùng An Lục thời Tần chiếm Sở: cột tre gỗ, vách đất trát trên phên, mái tranh, khung cửi nằm nghiêng, bếp đất hai miệng; luống dâu sau nhà theo thư gỗ Thụy Hổ Địa nhắc chuyện vải và áo', look='cq_ngay_gio')
def nha_cui(b, troi='ngay', mua='he', lua=True, vach=0):
    """Đứng trong gian nhà tối nhìn qua khoảng hở rộng ra sân dâu. Mark: 'cui' đứng bên trái khung cửi (khung cửi chiếm x 650–950, thấp dưới tầm mặt), 'cua' giữa khoảng sáng, sát ghế dệt, 'cot' cạnh cột nhà bên phải (vạch than ở x≈1520), 'bep' sát bếp lửa.
    troi: 'ngay' | 'rang' (rạng sáng) | 'dem' | 'mua' (trời mưa); mua: 'he' | 'thu' | 'dong' đổi màu cây; vach: số vạch than trên cột (0–3)."""
    b.floor = 892
    b.mark('cui', 560)
    b.mark('cua', 960)
    b.mark('cot', 1420)
    b.mark('bep', 1600)
    dem, xam = troi == 'dem', troi == 'mua'
    la = {'he': '#6f9a4a', 'thu': '#c09a3c', 'dong': None}[mua]
    b.sky = '#dfe4c8'

    def sky(g):
        q = dict(ngay=['#9cc3d6', '#d8e6d4', '#fff3cd'], rang=['#8fa6c4', '#e3c7b4', '#ffdca0'], dem=['#1b2747', '#2e4168', '#47608a'], mua=['#8b98a4', '#aab4ba', '#c6cdca'])[troi]
        g.vgrad(-500, -300, 2920, 1000, q)
        if dem:
            stars(g, 300, 1600, 0, 460, 90, a=1.)
            trang(g, 1210, 300, 30, khuyet=.5)
        elif not xam:
            may_dun(g, 760, 330, 150, 34, key='a')
            may_dun(g, 1260, 270, 190, 40, key='b')

    def far(g):
        nui(g, 566, 70, '#8fb0a8' if not dem else '#2c3f5e', 'đồi', .0040, '#bccfb0' if not dem else '#3a5072', 640)
        fill(g, R(-500, 596, 2920, 300), ['#b9c98a', '#a3b56c'] if mua == 'he' else ['#d5c186', '#bfa565'] if mua == 'thu' else ['#c9c3b2', '#a89c84'])
        for i in range(7):
            y = 600 + i * i * 3.2
            g.line([(-500, y), (2420, y + 3)], 1.4 + i * .5, '#7d8f4e', .4)
        tre(g, 520, 640, 190, '#7a9550' if mua != 'dong' else '#9a9a70', 'tre xa', 8)
        tre(g, 1500, 640, 160, '#7a9550' if mua != 'dong' else '#9a9a70', 'tre xa', 8)

    def mulberry(g):
        """Ba luống dâu chạy ngang, thân đốn thấp, tán tròn."""
        for r, (y, h, n) in enumerate(((690, 96, 11), (752, 136, 8), (826, 190, 6))):
            fill(g, R(-500, y - 8, 2920, 30 + 14 * r), ['#9a7d52', '#7d6340'])
            for i in range(-1, n + 1):
                x = lerp(420, 1600, (i + .5 * (r % 2)) / (n - 1))
                if r == 2 and 700 < x < 1240:
                    continue                                                     # chừa lối đi giữa vườn
                E(g, x - h * .3, y + 6, h * .5, h * .06, '#4a3a2a', .35)
                g.limb([(x, y + 4), (x + 3, y - h * .3), (x - 2, y - h * .46)], h * .11, h * .08, '#7a6248', outline=False)
                for k in (-.34, -.12, .14, .36):
                    g.curve([(x, y - h * .42), (x + k * h * .5, y - h * .62), (x + k * h, y - h * .9)], h * .035, '#7a6248')
                if la:
                    foliage(g, x, y - h * .78, h * .46, h * .34, la, f'dâu{r}{i}', int(34 + 26 * r), h * .11)
        if xam:
            for i in range(9):
                E(g, 520 + i * 118, 858 + (i % 3) * 10, 56, 5, '#d5dde0', .5)
        if troi == 'dem':
            nhuom(g, '#1c2c58', .66)

    def yard(g):
        ground(g, 838, '#c3a475', pebbles=40, a=.24, x0=-500)
        for x, w in ((760, 26), (1180, 22)):                                      # chậu sợi và cối giã
            chum(g, x, 862, w * 2.2, '#8c6246', 1.05, trong='#e8e0c8')
        phen(g, 1250, 1640, 784, 846, '#a68a5c', 'rào sân', 38, 10)

    def house(g):
        """Khung nhà tối: hai mảng vách, xà, mái rủ; khoét cửa x 500..1510, y 214..872."""
        wall = cut(R(-500, -300, 2920, 1190), R(500, 214, 1010, 690))
        fill(g, wall, ['#6e5538', '#8d704a', '#6b5136'])
        tex(g, wall, 'dat', 1.9, .30, 'Overlay')
        tex(g, wall, 'min', 1.1, .12, 'Overlay')
        rnd = g.rng('vữa')
        with g.clip(wall):
            for x, y, w, h in ((96, 250, 200, 120), (1640, 210, 220, 100), (330, 700, 130, 90)):  # chỗ vữa tróc lộ phên
                p = S([(x + rnd.uniform(-14, 14) + w * math.cos(t) * .5 * rnd.uniform(.8, 1.1), y + h * math.sin(t) * .5 * rnd.uniform(.8, 1.1)) for t in [i * .7 for i in range(9)]])
                fill(g, p, ['#4a3424', '#5a4230'])
                with g.clip(p):
                    for i in range(12):
                        g.line([(x - w / 2 + i * w / 11, y - h), (x - w / 2 + i * w / 11 + 5, y + h)], 7, '#a3834f')
                    for i in range(7):
                        g.line([(x - w, y - h / 2 + i * h / 6), (x + w, y - h / 2 + i * h / 6 + 3)], 6, '#8c6d40')
        thatch(g, [(-500, -300), (2420, -300), (2420, 122), (-500, 122)], '#7d6742', 'mái trong', 5, 120)
        for i in range(18):                                                      # rui mái hắt sáng đầu ngoài
            x = -460 + i * 164
            timber(g, [(x, -300), (x + (x - 960) * .05, 168)], 17, c='#6a5138')
        soft(g, R(-500, 150, 2920, 60), '#140e10', .5, 14)
        for x, w in ((486, 34), (1524, 38)):
            timber(g, [(x, 180), (x, 892)], w, c='#86694a')
        timber(g, [(-500, 196), (2420, 196)], 40, c='#7a5e40')
        for x in (486, 1524):                                                     # dây buộc mối cột xà
            for k in range(4):
                g.line([(x - 24, 176 + k * 11), (x + 24, 182 + k * 11)], 5, '#a68a58')
        for k in range(vach):
            y = 716 - k * 46
            g.line([(1507, y), (1541, y - 2)], 6, '#1c1716', .95)
        timber(g, [(486, 878), (1524, 878)], 20, c='#7a5e40')
        x = 1880                                                                 # gác treo gùi, nón lá
        for y, r in ((330, 62), (420, 50)):
            E(g, x + 6, y + 8, r, r * .86, '#2a1e18', .5)
            fill(g, O(x, y, r, r * .86), ['#c2a163', '#7a5f38'])
            for k in (.75, .5, .25):
                g.c.drawPath(O(x, y, r * k, r * .86 * k), g.stroke_paint('#6d5432', 2, .6))
        falloff(g, 1000, 560, 1250, '#150d12', .62, inner=.42)
        for k in (-1, 1):                                                        # nắng liếm hai mép cửa
            g.line([(1000 + k * 497, 226), (1000 + k * 497, 868)], 6, '#ffe9b4' if not dem else '#9fb6e6', .65 if not xam else .3, blur=2)

    def floor(g):
        ground(g, 868, '#8a6b48', pebbles=26, a=.32)
        tex(g, R(-500, 868, 2920, 520), 'min', 1., .16, 'Overlay')
        if not dem:                                                              # mảng sáng cửa đổ vào nền nhà
            fill(g, L([(500, 872), (1510, 872), (1690, 1130), (420, 1130)]), [('#fff0c2', .62 if not xam else .3), ('#ffe2a0', .0)], blur=9)
        falloff(g, 1000, 900, 1150, '#150d12', .72, inner=.3, sy=.62)
        if lua:
            pool(g, 1700, 900, 300, 56, '#ff9a44', .5 if not dem else .75)
        fade_top(g, 866, 878)

    def loom(g):
        """Khung cửi nghiêng giữa khoảng sáng, ghế thấp; góc trái sợi phơi, hòm vải; bếp đất bên phải."""
        with g.at(800, 892, scale=.70):                                          # khung cửi đứng giữa khoảng sáng, thấp dưới tầm mặt
            g.c.translate(-316, -892)
            contact(g, 270, 892, 230, 13, .5)
            w = '#8a6a46'
            for dx, k in ((26, -.3), (0, 0.)):
                q = shade(w, k)
                timber(g, [(110 + dx, 892), (128 + dx, 512 + dx * .4)], 18, c=q)
                timber(g, [(392 + dx, 892), (384 + dx, 700)], 18, c=q)
                timber(g, [(104 + dx, 556), (408 + dx, 736)], 15, c=q)
                timber(g, [(110 + dx, 836), (396 + dx, 836)], 13, c=q)
            q = [(106, 540), (396, 712), (470, 690), (196, 516)]
            fill(g, L(q), ['#fbf4de', '#e6d8b4'])
            for i in range(15):
                u = i / 14
                g.line([(lerp(q[0][0], q[3][0], u), lerp(q[0][1], q[3][1], u)), (lerp(q[1][0], q[2][0], u), lerp(q[1][1], q[2][1], u))], 1.5, '#a8966c', .7)
            g.line([q[1], q[2]], 9, '#8f3f30', cap='butt')
            E(g, 138, 548, 18, 22, '#6d5236')
            E(g, 412, 724, 20, 22, '#efe6cc')
            g.c.drawPath(O(412, 724, 20, 22), g.stroke_paint('#a8966c', 3))
            for x in (232, 262):                                                     # hai khung go treo
                timber(g, [(x, 520), (x, 660)], 7, c='#a5855a', grain=0)
                g.line([(x, 520), (x + 6, 470), (128 + 200, 430)], 2.4, '#5a4632')
            timber(g, [(128, 512), (340, 430)], 11, c=w)
            B(g, 432, 838, 96, 14, '#7d5f3e', k=.3)
            for x in (442, 514):
                timber(g, [(x, 850), (x, 892)], 11, c='#7d5f3e', grain=0)
        timber(g, [(84, 398), (452, 404)], 11, c='#7a5e40')                         # sào phơi con sợi ở góc trái
        for k, (x, q, d) in enumerate(((132, '#e6d8b4', 150), (190, '#d8c69a', 176), (252, '#8f6a4a', 138), (312, '#e9dfc4', 168), (376, '#5e6f7c', 146), (420, '#cdbb90', 120))):
            for u in range(5):
                g.curve([(x - 13 + u * 2, 398), (x - 19 + u * 3, 398 + d * .55), (x - 6 + u * 3, 398 + d), (x + 9 + u * 2, 398 + d * .55), (x + 7 + u * 2, 398)], 4.5, shade(q, -.22 + .1 * u))
            g.line([(x - 17, 398 + d * .50), (x + 17, 398 + d * .47)], 5, shade(q, -.5))
        hom(g, 176, 894, 268, 104, '#7a5a3a', 'hòm vải', 0., 0., False)
        for k, (x, w_, q) in enumerate(((206, 206, '#e6dcc0'), (214, 188, '#b59a72'), (226, 170, '#d9cba4'))):      # vải dệt xong gấp nếp
            fill(g, S([(x, 790 - k * 19), (x + 2, 774 - k * 19), (x + w_ - 4, 773 - k * 19), (x + w_, 789 - k * 19)]), [shade(q, .16), shade(q, -.28)])
        sot(g, 60, 896, 92, 54, '#a5834f', day='#e9e0c6')
        c = '#8d6a4e'                                                            # bếp đất
        contact(g, 1760, 894, 170, 12, .5)
        p = S([(1610, 892), (1616, 800), (1650, 780), (1880, 780), (1916, 800), (1924, 892)])
        fill(g, p, [shade(c, .16), shade(c, -.36)])
        tex(g, p, 'dat', .9, .4, 'Overlay')
        g.poly([(1654, 892), (1656, 838), (1676, 822), (1716, 822), (1736, 838), (1738, 892)], '#20130f', outline=False, shade_k=0)
        if lua:
            g.glow(1696, 866, 74, '#ffb04a', .9)
            warm(g, 1696, 850, 300, '#ff9a44', .5)
        chum(g, 1700, 782, 84, '#6d5a4a', 1.12)
        fill(g, S([(1650, 704), (1660, 640), (1742, 640), (1752, 704)]), ['#c2a163', '#7d6238'])     # chõ hấp
        E(g, 1701, 640, 44, 10, '#a8874e')
        chum(g, 1850, 782, 62, '#8a5a40', 1.1)
        hang = 1990
        chum(g, hang, 894, 170, '#7a5542', .86)
        if dem:
            falloff(g, 1680, 850, 1300, '#0b0a16', .60, inner=.12)

    def alive(g):
        if lua:
            tu_sang(lambda q: ngon_lua(q, 1696, 890, 46))(g)
        steam(g, 1700, 634, 170, 40, '#fff6e4', .24, 6, .15, 'chõ')
        if xam:
            rem_mua(g, 510, 1500, 214, 850, a=.42, n=40)
        elif not dem:
            shaft(g, [(760, 214), (1290, 214), (1080, 960), (500, 960)], '#fff0c0', .13, 22)
            bui(g, 560, 1380, 300, 860, 30, '#fff2cc', .8, 2.2)

    def near(g):
        c = truoc('#4a3728')
        g.line([(2440, -300), (2470, 1420)], 120, c, cap='butt')                 # cột gần ra ngoài tầm người đứng ở 'bep'
        for i in range(9):                                                       # bó sợi gai phơi trên xà gần
            g.curve([(-330 + i * 34, -300), (-322 + i * 34, 60), (-334 + i * 36, 300 + 26 * (i % 3))], 26, truoc(shade('#b8a678', -.12 * (i % 3))))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.25, far)
    b.layer(.62, mulberry)
    b.layer(.86, yard)
    b.layer(.985, house)
    b.layer(1., floor)
    b.layer(1., loom)
    b.layer(1., alive, live=True)
    b.layer(1.6, near, blur=10)
    if lua:
        b.light(1700, 850, 380 if not dem else 620, '#ff9a44', .36 if not dem else .55, flicker=.2)
    if not dem:
        b.light(1000, 520, 640, '#fff0c8', .22 if not xam else .10, depth=.7)


# ================================================================ HC-BG-036
@asset('HC-BG-036', 'Bãi trại quân Tần ven sông Hoài, khói bếp', era='CQ', basis='trại dã chiến thời Chiến Quốc dựng chung chung theo cảnh hai người lính viết thư nhà, thư gỗ Thụy Hổ Địa 224–223 TCN: lều vải san sát, cờ đuôi nheo trơn, bếp đào, lính gánh nước và vác lương; không trận mạc', look='cq_ngay_gio')
def trai_hoai(b, troi='ngay', gio=1., vang=False):
    """Từ gờ đất cao nhìn xuống bãi trại dốc ra sông. Mark: 'bep' cạnh hố bếp, 'leu' trước lều lớn bên phải, 'doc' đầu con đường xuống bến.
    troi: 'ngay' | 'chieu' | 'dem'; vang=True: bãi sau khi quân đã đi, chỉ còn khung lều, cờ rũ, không người."""
    b.floor = 895
    b.mark('bep', 560)
    b.mark('doc', 960)
    b.mark('leu', 1400)
    dem = troi == 'dem'
    CLO = '#c3b08a'
    LUA_XA = ((676, 716, 34), (1186, 782, 50), (1296, 690, 30), (420, 668, 26), (812, 646, 22), (1560, 742, 42), (180, 752, 44))

    def sky(g):
        q = dict(ngay=['#6fa3c4', '#a9c9cf', '#f1e6c0'], chieu=['#7d8fb4', '#e0b48e', '#ffb465'], dem=['#141d3a', '#25365e', '#4a5f88'])[troi]
        g.vgrad(-500, -300, 2920, 860, q)
        if dem:
            stars(g, -500, 2420, -280, 420, 190, a=1.)
        else:
            for x, y, w, h in ((260, 150, 240, 46), (900, 80, 200, 34), (1330, 210, 280, 44), (1900, 130, 220, 40)):
                may_dun(g, x, y, w, h, '#fff8e8' if troi == 'ngay' else '#ffe0b4', '#b9b3b4', 'hoài')
        if troi == 'chieu':
            mat_troi(g, 420, 400, 50)

    def far(g):
        T = (lambda c: mix(c, '#27395c', .75)) if dem else (lambda c: c)
        nui(g, 452, 60, T('#9db0ac'), 'bờ bắc', .0026, T('#b9c2a8'), 520)
        fill(g, R(-500, 470, 2920, 90), [T('#b8bd8e'), T('#a3ab74')])
        for i in range(60):
            r = g.rng(f'cây bờ{i}')
            x = r.uniform(-500, 2420)
            E(g, x, 480 + r.uniform(-3, 5), r.uniform(8, 26), r.uniform(5, 12), T(shade('#6f8450', r.uniform(-.2, .2))))
        w = [(x, 486 + 5 * math.sin(x * .008)) for x in range(-500, 2421, 40)]
        z = [(x, 578 + 16 * math.sin(x * .0045 + 1.2)) for x in range(-500, 2421, 40)]
        mat_nuoc(g, 480, 600, [T('#e6efe0'), T('#8fc0cc'), T('#5e98ad')], 'sông Hoài', n=80, a=.4, path=L(w + z[::-1]))
        for x in (300, 700, 1240):                                                # thuyền chở lương neo sát bờ
            fill(g, S([(x - 42, 566), (x - 34, 580), (x + 34, 580), (x + 46, 562), (x + 30, 570), (x - 30, 571)]), [T('#7a5f46'), T('#3f3028')])
            Q(g, [(x - 16, 569), (x - 13, 556), (x + 16, 556), (x + 19, 569)], T('#b59a66'))

    def camp(g):
        """Ba dải lều nhỏ dần về phía sông, đường mòn, hố bếp có khói."""
        T = (lambda c: mix(c, '#1d2b4c', .62)) if dem else (lambda c: c)
        z = [(x, 574 + 16 * math.sin(x * .0045 + 1.2)) for x in range(-500, 2421, 40)]
        fill(g, L(z + [(2420, 1000), (-500, 1000)]), [T('#b3a868'), T('#a8995e'), T('#96844f')], (0, 570), (0, 900))
        tex(g, L(z + [(2420, 1000), (-500, 1000)]), 'dat', 1.8, .3, 'Overlay', sx=2.6)
        fill(g, S([(968, 588), (992, 588), (1030, 650), (1010, 740), (1200, 910), (720, 910), (900, 740), (984, 654)]), [T('#d5c090'), T('#bfa270')])      # đường mòn xuống bến
        rnd = g.rng('lều')
        nguoi = []
        for y, w, buoc_, chua in ((604, 46, 58, 34), (624, 62, 76, 44), (650, 84, 104, 58), (690, 116, 150, 92), (748, 164, 222, 150), (806, 216, 330, 330)):
            for i, x in enumerate(range(-470, 2420, buoc_)):
                x += rnd.uniform(-.16, .16) * buoc_
                y_ = y + rnd.uniform(-.09, .09) * w
                if abs(x + w * .5 - 1000) < chua + w * .5 or rnd.random() < .10 or (y == 806 and 480 < x < 640):      # chừa đường xuống bến
                    continue
                if not vang and rnd.random() < .55:                                # lính trước cửa lều
                    nguoi.append((x + w * rnd.uniform(.5, 1.05), y_ + w * .07, w * .36, rnd.choice((None, 'ngoi', 'vac', None))))
                s = '#ffb45e' if dem and rnd.random() < .55 else None
                if vang and i % 3:
                    timber(g, [(x, y_), (x + w * .2, y_ - w * .5)], 4, c='#6b5038', grain=0)
                    timber(g, [(x + w * .4, y_), (x + w * .2, y_ - w * .5)], 4, c='#6b5038', grain=0)
                    timber(g, [(x + w * .2, y_ - w * .5), (x + w * .9, y_ - w * .44)], 4, c='#6b5038', grain=0)
                    continue
                leu(g, x, y_, w, w * rnd.uniform(.50, .60), T(shade(CLO, rnd.uniform(-.16, .12))), f'l{y}', s, cot=w > 80)
        for i, (x, y, h) in enumerate(LUA_XA):                                    # bếp hố, lính ngồi quây
            E(g, x, y, h * .55, h * .13, T('#5a4636'))
            if vang:
                continue
            g.glow(x, y - h * .1, h * .8, '#ff9a44', .8)
            chum(g, x, y - 1, h * .42, T('#5e5048'), 1.2)
            for k in range(5 + i % 3):
                t = k / (5 + i % 3) * 6.283 + i
                nguoi.append((x + h * 1.5 * math.cos(t), y + h * .34 * math.sin(t), h, 'ngoi' if k % 4 else None))
        if not vang:
            for i in range(26):                                                   # hai toán gánh nước, vác lương theo đường mòn
                u = (i + rnd.uniform(0, .4)) / 26
                y = lerp(612, 836, u ** 1.5)
                nguoi.append((lerp(996, 960, u) + (-1 if i % 2 else 1) * lerp(9, 66, u ** 1.5) + rnd.uniform(-6, 6), y, lerp(21, 74, u ** 1.5), rnd.choice(('ganh', 'vac', None, 'ganh', 'vac'))))
            for i in range(34):
                u = rnd.random()
                x, y = rnd.uniform(-400, 2350), lerp(616, 800, u)
                nguoi.append((x, y, lerp(21, 62, u), rnd.choice((None, 'ganh', 'vac', 'ngoi', None))))
            for i, (x, y, h, v) in enumerate(sorted(nguoi, key=lambda q: q[1])):
                bong_nguoi(g, x, y, h, T(shade(dan(g, i), rnd.uniform(-.12, .16))), f'{i}', viec=v, f=rnd.choice((-1, 1)))
        for x, y, s in ((760, 792, 40), (1168, 712, 28), (1330, 838, 48)):          # đống bao lương
            for k, (dx, dy) in enumerate(((0, 0), (1, 0), (2, 0), (.5, -.7), (1.5, -.7), (1, -1.4))):
                if not vang or k < 2:
                    E(g, x + dx * s, y + dy * s * .6, s * .56, s * .36, T(shade('#b8a37c', (-.1, .1, 0)[k % 3])))
                    g.line([(x + (dx - .34) * s, y + dy * s * .6 + s * .2), (x + (dx + .34) * s, y + dy * s * .6 + s * .2)], 2, T('#7d6a4a'), .5)

    def flags(g):
        for i, (x, y0, y1, d, r) in enumerate(((610, 470, 700, 92, 26), (300, 440, 742, 120, 32), (1204, 486, 690, 88, 24), (1530, 452, 738, 118, 32))):
            co_tron(g, x, y0, y1, d, r, ('#8f3a2c', '#3a4048', '#a5763a', '#8f3a2c')[i], gio * (.25 if vang else 1.), i * 1.7)
        if not vang:
            for i, (x, y, h) in enumerate(LUA_XA):
                smoke(g, x, y - h * .3, 150 + h * 4.4, 8 + h * .38, '#e6dcc4' if not dem else '#8a93a8', .27, 7, .05, f'khói{x}', 120 * gio)
        lap_lanh(g, 200, 1700, 496, 566, a=.8 if not dem else .35, n=40, w0=4, w1=30)

    def edge(g):
        """Gờ đất diễn, cỏ rạp."""
        ground(g, 850, '#b39a62', pebbles=80, a=.3)
        rnd = g.rng('cỏ rạp')
        for x0, x1 in ((-480, 460), (1500, 2420), (620, 1360)):
            grass(g, x0, x1, 862, 24 if x0 == 620 else 40, '#9d9150', f'cỏ{x0}', 130, 2.8, 16)
        for _ in range(26):
            x, y = rnd.uniform(-400, 2300), rnd.uniform(930, 1080)
            grass(g, x - 30, x + 30, y, 30, '#a59a58', f'bụi{x}', 9, 3, 12)
        if dem:
            falloff(g, 600, 880, 1200, '#080a18', .66, inner=.10)
        fade_top(g, 846, 866)

    def things(g):
        """Lều lớn mở cửa bên phải, giá giáo làm nền, hố bếp treo nồi bên trái."""
        leu(g, 1520, 888, 640, 350, '#c9b68e', 'lều lớn', '#ffb45e' if dem else None)
        for k in (1452, 1508):                                                    # giá dựng giáo, mũi bọc vải
            timber(g, [(k, 892), (k, 716)], 11, c='#6b5038')
        timber(g, [(1438, 736), (1522, 736)], 10, c='#6b5038')
        for i in range(5):
            x = 1448 + i * 16
            timber(g, [(x + 6, 890), (x - 2 + i * 2, 560 - (i % 2) * 14)], 5.5, c='#7d6242', grain=0)
            E(g, x - 2 + i * 2, 556 - (i % 2) * 14, 6, 16, '#a89a7c')
        contact(g, 400, 892, 150, 12, .4)                                         # hố bếp
        E(g, 400, 888, 118, 17, '#4e3b2c')
        for i in range(11):
            t = i / 11 * 6.283
            E(g, 400 + 116 * math.cos(t), 889 + 17 * math.sin(t), 18, 11, shade('#8f8272', (.2, -.1, .05)[i % 3]))
        for a, d in ((290, 372), (520, 428)):
            timber(g, [(a, 892), (d, 690)], 10, c='#6b5038')
        timber(g, [(330, 706), (470, 700)], 9, c='#6b5038')
        g.line([(400, 704), (400, 776)], 3, '#3a3028')
        chum(g, 400, 856, 82, '#6a5a4c', 1.2)
        for x, r in ((190, 0), (232, 1), (212, 2)):
            bao(g, x, 890 - (52 if r == 2 else 0), 72, 60, '#b8a37c', buoc=False)
        sot(g, 96, 894, 80, 56, day='#d9cfae')
        if dem:
            falloff(g, 400, 860, 1500, '#080a18', .55, inner=.10)

    def fire(g):
        if not vang:
            tu_sang(lambda q: ngon_lua(q, 400, 892, 52))(g)
            steam(g, 400, 776, 150, 34, '#fff6e4' if not dem else '#a9a4ae', .22, 6, .15)

    def near(g):
        c = truoc('#7a3428')
        for x, h in ((-150, 640), (2030, 520)):
            grass(g, x - 160, x + 180, 1420, h, truoc('#8a8048'), f'cỏ gần{x}', 24, 13, 60)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.22, far)
    b.layer(.60, camp)
    b.layer(.601, flags, live=True)
    b.layer(1., edge)
    b.layer(1., things)
    b.layer(1., fire, live=True)
    b.layer(1.6, near, blur=11)
    if not vang:
        b.light(400, 860, 380 if not dem else 620, '#ff9a44', .30 if not dem else .55, flicker=.22)
    if troi == 'chieu':
        b.light(420, 420, 800, '#ffc070', .34, depth=.1)


# ================================================================ HC-BG-037
@asset('HC-BG-037', 'Đường bờ đất giữa đầm Vân Mộng mùa sen', era='CQ', basis='đầm Vân Mộng ở Hồ Bắc thời Chiến Quốc: hồ nông mênh mông, sen, lau, vịt trời; người đưa thư đi trên bờ đất đắp', look='cq_som_mai')
def dam_sen(b, mua='sen', troi='som', vit=True):
    """Bờ đất hẹp chạy ngang giữa hai mặt đầm, chân trời thấp, trời chiếm nửa hình. Mark: 'trai', 'giua', 'phai' trên bờ đất.
    mua: 'sen' lá xanh hoa nở | 'kho' cuối thu lá tàn cuống gãy; troi: 'som' sương sớm | 'trua' | 'mua' | 'dem'; vit=False: không có vịt."""
    b.floor = 896
    b.mark('trai', 420)
    b.mark('giua', 960)
    b.mark('phai', 1500)
    dem, xam, kho = troi == 'dem', troi == 'mua', mua == 'kho'
    LA = '#6a9468' if not kho else '#9a7d4c'
    T = (lambda c: mix(c, '#22335a', .68)) if dem else (lambda c: mix(c, '#8d9aa4', .35)) if xam else (lambda c: c)
    HZ = 604

    def sky(g):
        q = dict(som=['#7fa8bf', '#b9d0cc', '#f6e6c4', '#ffe2ae'], trua=['#4f95c4', '#8fc0d4', '#dbe9dc', '#f4eed4'], mua=['#6d7d8c', '#8e9ca6', '#b3bcbe', '#c4cbc8'], dem=['#111a36', '#1e2d54', '#3a4f7c', '#5a6f98'])[troi]
        g.vgrad(-500, -300, 2920, 960, q)
        if dem:
            stars(g, -500, 2420, -280, 520, 220, a=1.)
            trang(g, 1330, 250, 36)
        elif xam:
            may_dai(g, -500, -280, 2920, 760, '#54626f', .8, 2.6, 2.6)
        else:
            may_dai(g, -500, 40, 2920, 420, '#fff8ea', .55, 2.4, 3.2)
            may_dun(g, 1540, 150, 300, 56, '#fff6e2', '#b7bcc0', 'to')
            may_dun(g, 520, 250, 210, 34, '#fff6e2', '#b7bcc0', 'nhỏ')
        if troi == 'som':
            mat_troi(g, 1290, 452, 40, '#fff4cc', '#ffd08a', .7, 13)

    def far(g):
        nui(g, 592, 74, T('#9fb3b8'), 'đồi mờ', .0024, T('#d3d9cc'), 640)
        nui(g, 602, 26, T('#8aa398'), 'dải cây', .011, T('#a9bba4'), 640)
        mat_nuoc(g, HZ, 900, [T('#fff0ca') if troi == 'som' else T('#d9e6e2'), T('#b8d0cc'), T('#7fa6a2'), T('#5f8d88')], 'đầm', n=120, a=.35, stops=[0, .12, .5, 1])
        fill(g, R(-500, 898, 2920, 110), [T('#5f8d88')] * 2)                       # nước lót dưới bờ đất, khỏi hở khi máy vào gần
        rnd = g.rng('sen xa')
        for i in range(520):                                                      # dải lá sen thành mảng, thưa dần về xa
            v = rnd.random() ** 1.35
            y = lerp(HZ + 7, 800, v)
            x = rnd.uniform(-480, 2400)
            if math.sin(x * .0042 + y * .021) + .55 * math.sin(x * .011 - y * .03) < (.05 if not kho else .5):
                continue
            r = lerp(5, 40, v) * rnd.uniform(.7, 1.2)
            la_sen(g, x, y, r, T(shade(LA, rnd.uniform(-.16, .18))), .95, key=i)
            if not kho and rnd.random() < .16 and y > 640:
                hoa_sen(g, x + r * .4, y - r * .7, r * .42, T('#eeb0bc') if rnd.random() < .7 else T('#f7ead6'), dung=r * .6)
            elif kho and rnd.random() < .5:
                g.line([(x, y), (x + rnd.uniform(-8, 8), y - r * .9), (x + rnd.uniform(-20, 20), y - r * .5)], max(1.2, r * .07), T('#6d5436'))
        lau(g, -500, 120, 668, 110, T('#93a05c') if not kho else T('#b49a5c'), 'lau trái', 60, T('#d9cba0'), w=2.6)
        lau(g, 1800, 2420, 690, 130, T('#93a05c') if not kho else T('#b49a5c'), 'lau phải', 60, T('#d9cba0'), w=2.8)
        if troi in ('som', 'mua'):
            mist(g, 606, 34, '#fff3dc' if not xam else '#ccd4d6', .8, 'sương đầm', 12)

    def alive(g):
        if not xam:
            lap_lanh(g, 960, 1640, 612, 780, '#fff8dc' if not dem else '#cfe0ff', .8, 44)
        if vit:
            for i in range(5):                                                   # đàn vịt bơi chậm, kéo vệt nước
                x = 1180 + i * 46 + (g.t * 7) % 60 - 30 + 6 * math.sin(i * 2.)
                y = 716 + (i % 2) * 13 + 1.2 * math.sin(g.t * 1.6 + i)
                g.line([(x - 40, y + 5), (x - 8, y + 4)], 2, T('#eef4ea'), .5)
                fill(g, S([(x - 15, y - 4), (x - 7, y + 5), (x + 9, y + 5), (x + 13, y - 3), (x, y - 7)]), [T('#a5835c'), T('#5a4636')])
                E(g, x + 13, y - 11, 5, 5, T('#3f6650') if i % 2 else T('#7a5f42'))
                g.line([(x + 17, y - 10), (x + 23, y - 9)], 2.6, T('#d9a040'))
        drift(g, 640, 60, '#fff3e0' if not dem else '#7a8fb8', .20, 6, 10.)
        if xam:
            hat_mua(g, 130, a=.22, dai=30, w=1.3, key='mưa xa')

    def dyke(g):
        """Bờ đất hẹp, phía trước lại là nước."""
        top = [(x, 866 + 5 * math.sin(x * .013) + 3 * math.sin(x * .041)) for x in range(-500, 2421, 30)]
        low = [(x, 966 + 12 * math.sin(x * .009 + 1) + 4 * math.sin(x * .05)) for x in range(-500, 2421, 30)]
        mat_nuoc(g, 930, 1400, [T('#7da5a0'), T('#54827e'), T('#3a625f')], 'nước gần', n=70, a=.3)
        fill(g, L([(x, y + 34) for x, y in low] + [(x, y - 20) for x, y in low[::-1]]), [('#24302e', .0), ('#24302e', .5)], (0, 940), (0, 1010))
        p = L(top + low[::-1])
        fill(g, p, [T('#c2a878'), T('#ad9163'), T('#7a6244')])
        tex(g, p, 'dat', 1.5, .34, 'Overlay', sx=2.4)
        rnd = g.rng('bờ')
        for _ in range(60):
            x, y = rnd.uniform(-480, 2400), rnd.uniform(884, 950)
            E(g, x, y, rnd.uniform(3, 9), rnd.uniform(2, 4), T(shade('#a98d62', rnd.uniform(-.3, .3))))
        for x in range(-460, 2400, 74):                                           # vết chân, vũng
            E(g, x + rnd.uniform(-14, 14), 914 + (x // 74 % 2) * 14, 15, 4.5, T('#7d6546'), .5)
        if xam:
            for i in range(8):
                E(g, 60 + i * 260, 922 + (i % 3) * 12, 80, 8, T('#cfd9dc'), .6)
        g1 = T('#8aa052') if not kho else T('#b89c58')
        grass(g, -500, 2420, 872, 26, g1, 'cỏ bờ sau', 230, 2.6, 8)
        grass(g, -500, 2420, 968, 34, shade(g1, -.12), 'cỏ bờ trước', 230, 3.2, 10, 8)

    def lotus_near(g):
        rnd = g.rng('sen gần')
        for i in range(30):
            y = rnd.uniform(1010, 1090)
            x = rnd.uniform(-460, 2400)
            if 600 < x < 1360 and y < 1040:
                continue
            la_sen(g, x, y, rnd.uniform(60, 104), T(shade(LA, rnd.uniform(-.2, .12))), key=i)

    def back_lotus(g):
        """Lá sen giơ cao sau bờ, chừa khoảng giữa cho mặt người."""
        rnd = g.rng('sen sau bờ')
        for i in range(34):
            x = rnd.choice((rnd.uniform(-460, 470), rnd.uniform(1540, 2400), rnd.uniform(-460, 2400)))
            mid = 480 < x < 1530
            y, r = (rnd.uniform(828, 850), rnd.uniform(26, 38)) if mid else (rnd.uniform(706, 836), rnd.uniform(48, 82))
            la_sen(g, x, y, r, T(shade(LA, rnd.uniform(-.2, .16))), dung=880 - y, key=i)
            if not kho and i % 4 == 0:
                hoa_sen(g, x + r * .9, y - r * .6, r * .55, T('#ec9fb0'), dung=880 - y)

    def rain(g):
        hat_mua(g, 150, a=.36)
        giot(g, -200, 2100, 890, 1100, 34)

    def near(g):
        for x, y, r in ((-120, 1090, 250), (2080, 1080, 270), (1700, 1130, 170)):  # nép mép dưới, thấp hơn thân người ở 'trai' và 'phai'
            la_sen(g, x, y, r, truoc(T('#5f8a5c' if not kho else '#8a6d40')), dung=500)
        if not kho:
            hoa_sen(g, 330, 1090, 74, truoc(T('#d98a9c')), dung=600)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.30, far)
    b.layer(.31, alive, live=True)
    b.layer(.96, back_lotus)
    b.layer(1., dyke)
    b.layer(1., lotus_near)
    if xam:
        b.layer(1.02, rain, live=True)
    b.layer(1.6, near, blur=12)
    if troi == 'som':
        b.light(1290, 470, 760, '#ffe2a8', .36, depth=.06)
    elif dem:
        b.light(1330, 260, 700, '#9fb8ee', .30, depth=.06)


# ================================================================ HC-BG-038
@asset('HC-BG-038', 'Lòng kênh đang đào nhìn dọc, hai vách đất cao', era='CQ', basis='kênh Trịnh Quốc khởi đào khoảng 246 TCN ở vùng hoàng thổ sông Kính: lòng kênh hình thang, vách đất xén bậc, dốc gánh đất, mai gỗ bịt sắt, sọt tre', look='cq_ngay_gio')
def long_kenh(b, troi='trua', nuoc=0., nguoi=True):
    """Đứng dưới đáy kênh nhìn dọc tới điểm tụ, hai vách cao kẹp một dải trời. Mark: 'vach' sát vách trái, 'giua' giữa lòng kênh, 'mai' cạnh cây mai cắm.
    troi: 'trua' | 'mua' | 'chieu'; nuoc 0..1: nước dâng nửa lòng kênh phía sau; nguoi=False: vắng người."""
    b.floor = 895
    b.mark('vach', 540)
    b.mark('giua', 960)
    b.mark('mai', 1430)
    xam = troi == 'mua'
    c = '#c39a62' if not xam else '#94795a'
    VX, VY = 930, 560
    P = Persp(VX, VY, 895)

    def sky(g):
        q = dict(trua=['#4c93c6', '#86bcd6', '#e6eedd'], mua=['#66727e', '#8a959c', '#aab2b2'], chieu=['#7a93b8', '#e6bd92', '#ffbf6e'])[troi]
        g.vgrad(-500, -300, 2920, 900, q)
        if xam:
            may_dai(g, -500, -300, 2920, 800, '#4a545e', .8, 2.4, 2.)
        else:
            may_dun(g, 760, 90, 220, 50, key='k1')
            may_dun(g, 1190, 200, 170, 34, key='k2')
            mat_troi(g, 640, -40, 60, a=.5)

    def walls(g):
        """Hai vách hình thang với ba bậc, bờ trên có đống đất và người."""
        fill(g, L([P(-560, 0, .05), P(560, 0, .05), P(560, 0, 1.25), P(-560, 0, 1.25)]), [shade(c, .22), shade(c, -.02), shade(c, -.16)], (0, VY + 14), (0, 960))
        prof = ((400, 0), (440, 176), (520, 190), (560, 380), (660, 396), (704, 600), (860, 640), (1500, 660))
        dep = P.depth(.06, 2.4, 16)
        for sg in (-1, 1):
            sun = 1 if sg > 0 else -1                                            # nắng từ trái: vách phải sáng, vách trái khuất
            for (X0, Y0), (X1, Y1) in zip(prof, prof[1:]):
                bang = Y1 - Y0 < 60
                t = shade(c, (.38 if bang else .12) if sun > 0 else (.10 if bang else -.36))
                q = [P(sg * X0, Y0, .06), P(sg * X1, Y1, .06), P(sg * X1, Y1, 2.4), P(sg * X0, Y0, 2.4)]
                fill(g, L(q), [mix(t, '#e9dfc4', .5), t, shade(t, -.05)], q[0], ((q[2][0] + q[3][0]) / 2, (q[2][1] + q[3][1]) / 2), [0, .32, 1])
                tex(g, L(q), 'xuoc' if not bang else 'dat', 1.6, .34, 'Overlay')
                g.line([q[1], q[2]], 2.6, shade(t, .35), .5)
            rnd = g.rng(f'vách{sg}')
            for s1, s0 in zip(dep, dep[1:]):                                     # vết xén dọc và lớp đất
                for (X0, Y0), (X1, Y1) in zip(prof[::2], prof[1::2]):
                    for _ in range(4):
                        s = rnd.uniform(s1, s0)
                        g.line([P(sg * lerp(X0, X1, .04), lerp(Y0, Y1, .04), s), P(sg * lerp(X0, X1, .96), lerp(Y0, Y1, .96), s * rnd.uniform(.985, 1.015))], max(.8, 3.2 * s), shade(c, -.5 if sun < 0 else -.3), .34)
            for Y, X in ((90, 420), (300, 543), (500, 682)):                     # lớp đất ngang
                g.line([P(sg * X, Y, .06), P(sg * X, Y, 2.4)], 3, shade(c, -.45), .25)
        # chân trời cuối kênh
        fill(g, L([P(-700, 640, .06), P(700, 640, .06), P(560, 0, .06), P(-560, 0, .06)]), ['#dcd6bc' if not xam else '#a5aaa6', shade(c, .3)])

    def ramps(g):
        """Dốc gánh đất chéo trên hai vách, thang tre, người như kiến."""
        for sg, s0, s1, Y0, Y1, X0, X1 in ((1, .98, .34, 0, 380, 404, 566), (-1, .66, .25, 0, 380, 404, 566), (1, .30, .15, 190, 640, 520, 720), (-1, .92, .40, 390, 640, 664, 720)):
            n = 14
            up, dn = [], []
            for i in range(n + 1):
                u = i / n
                s = 1 / lerp(1 / s0, 1 / s1, u)
                x, y = P(sg * lerp(X0, X1, u) * .985, lerp(Y0, Y1, u), s)
                up.append((x, y)), dn.append((x - sg * 34 * s, y + 13 * s))
            t = shade(c, .30 if sg > 0 else -.06)
            fill(g, L(up + dn[::-1]), [t, shade(t, -.12)])
            g.line(dn, 3, shade(c, -.5), .6)
            if nguoi:
                for i in range(1, n, 2):
                    s = 1 / lerp(1 / s0, 1 / s1, i / n)
                    bong_nguoi(g, (up[i][0] + dn[i][0]) / 2, (up[i][1] + dn[i][1]) / 2 + 2, 150 * s, dan(g, i), f'dốc{sg}{i}', viec=('ganh', 'vac', 'ganh', None)[i // 2 % 4], f=sg)
        if nguoi:
            rnd = g.rng('kiến')
            for i in range(54):                                                  # người đào dưới lòng kênh phía xa
                s = 1 / rnd.uniform(1 / .62, 1 / .09)
                x, y = P(rnd.uniform(-370, 370), 0, s)
                if abs(x - 960) < 60 and s > .3:
                    continue
                bong_nguoi(g, x, y, 185 * s, dan(g, i), f'đáy{i}', viec=rnd.choice(('cuoc', 'ganh', 'cuoc', None)), f=rnd.choice((-1, 1)))
            for i in range(26):                                                  # hàng người trên bờ
                s = rnd.uniform(.12, .5)
                sg = rnd.choice((-1, 1))
                bong_nguoi(g, *P(sg * 830, 640, s), 170 * s, dan(g, i), f'bờ{i}', viec=rnd.choice(('ganh', None, 'vac')), f=-sg)
        for i, (X, s) in enumerate(((-250, .42), (300, .36), (-330, .62), (330, .70))):      # đống đất, sọt
            x, y = P(X, 0, s)
            E(g, x + 20 * s, y + 5 * s, 130 * s, 16 * s, '#4a3626', .4)
            fill(g, S([(x - 110 * s, y), (x - 50 * s, y - 56 * s), (x + 10 * s, y - 84 * s), (x + 70 * s, y - 46 * s), (x + 120 * s, y)]), [shade(c, .28), shade(c, -.28)], (x - 90 * s, y - 80 * s), (x + 100 * s, y))
        if nuoc > 0:                                                            # nước tràn trong lòng kênh phía sau người
            y1 = lerp(VY + 60, 866, nuoc)
            q = [P(-400, 0, .07), P(400, 0, .07), (VX + 400 * (y1 - VY) / 335, y1), (VX - 400 * (y1 - VY) / 335, y1)]
            mat_nuoc(g, VY + 20, y1, ['#e4e8d8', '#a9b7a4', '#8b957e'], 'nước kênh', n=50, a=.4, path=L(q))

    def haze(g):
        if not xam:
            shaft(g, [(420, -200), (900, -200), (1500, 900), (900, 900)], '#fff0c4', .20, 30)
            bui(g, 300, 1700, 300, 860, 34, '#ffeebc', .7, 2.4)
            drift(g, 760, 90, '#f3ddb0', .16, 5, 12.)
        else:
            hat_mua(g, 130, a=.24, dai=34, w=1.4)

    def floor(g):
        ground(g, 842, shade(c, -.04), pebbles=120, a=.34)
        rnd = g.rng('nhát mai')
        for _ in range(70):                                                      # vết mai xén, đất lồi lõm
            x, y = rnd.uniform(-450, 2350), rnd.uniform(866, 1070)
            w = rnd.uniform(24, 60) * (y - 780) / 110
            g.curve([(x, y), (x + w * .5, y + 5), (x + w, y - 2)], 4, shade(c, -.42), .45)
            g.curve([(x, y + 5), (x + w * .5, y + 10), (x + w, y + 3)], 3, shade(c, .3), .4)
        for X in (-150, 60):                                                     # hai vệt xe kéo sọt chạy về điểm tụ
            g.line([P(X, 0, .86), P(X, 0, 1.6)], 20, shade(c, -.3), .35, blur=4)
        if xam:
            for x, y, w in ((300, 930, 240), (1180, 980, 330), (1700, 910, 210), (760, 1040, 260)):
                fill(g, O(x, y, w, w * .10), ['#9fabb0', '#c9d0ce'])
        soft(g, L([(-500, 846), (300, 846), (120, 1400), (-500, 1400)]), '#2a1a18', .42, 30)
        fade_top(g, 838, 864)

    def tools(g):
        """Mai cắm đất, sọt, đòn gánh, bát nước trên bậc đất."""
        for x, r, h in ((1560, 4, 300), (1610, -5, 285)):
            with g.at(x, 890, rot=r):
                timber(g, [(0, -40), (0, -h)], 12, 10, c='#9a7850')
                timber(g, [(-26, -h), (26, -h)], 11, c='#9a7850')
                fill(g, S([(-30, -78), (30, -78), (27, -8), (0, 4), (-27, -8)]), ['#8a6a46', '#6b5038'])
                fill(g, L([(-28, -26), (28, -26), (26, -6), (0, 6), (-26, -6)]), ['#7d8288', '#4a4e54'])
            E(g, x, 892, 40, 8, shade(c, -.25))
        sot(g, 1716, 896, 116, 74, day=shade(c, -.06))
        sot(g, 1840, 902, 124, 80, day=shade(c, -.10))
        sot(g, 226, 900, 118, 76, day=shade(c, -.06))
        timber(g, [(120, 894), (330, 814)], 10, c='#a5835a')
        fill(g, S([(20, 900), (34, 800), (90, 786), (130, 806), (168, 900)]), [shade(c, .16), shade(c, -.36)])
        E(g, 86, 790, 30, 9, '#7d5f42')
        E(g, 86, 787, 26, 6, '#dfe9e4')
        if xam:
            falloff(g, 960, 500, 1500, '#141820', .4, inner=.3)

    def fg_rain(g):
        hat_mua(g, 130, a=.40)
        giot(g, -200, 2100, 880, 1090, 40)

    def near(g):
        c2 = truoc(c)
        fill(g, S([(-520, 1420), (-520, 700), (-300, 760), (-130, 960), (-60, 1180), (0, 1420)]), [shade(c2, -.30), shade(c2, -.55)])
        with g.at(2060, 1450, rot=-12):                                          # cán vồ thấp hơn thân người ở 'mai'
            timber(g, [(0, 0), (0, -560)], 40, 34, c=truoc('#8a6a46'))
            timber(g, [(-90, -560), (90, -560)], 36, c=truoc('#8a6a46'))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.62, walls)
    b.layer(.64, ramps)
    b.layer(.66, haze, live=True)
    b.layer(1., floor)
    b.layer(1., tools)
    if xam:
        b.layer(1.02, fg_rain, live=True)
    b.layer(1.6, near, blur=11)
    if not xam:
        b.light(640, 60, 900, '#fff0c4', .30, depth=.1)


# ================================================================ HC-BG-039
@asset('HC-BG-039', 'Lán công trường ven sông Kính, bếp chung', era='CQ', basis='lán dân phu đào kênh Trịnh Quốc bên sông Kính, 246–236 TCN: bếp rãnh dài đắp đất nhiều miệng nồi, lán mái lau tựa vách hoàng thổ; dựng theo kiểu bếp đào và nhà nửa hầm vùng cao nguyên đất vàng', look='cq_dem_vay')
def lan_song_kinh(b, troi='dem', lua=True, trang_=True):
    """Bãi trong khúc vách đất vàng uốn vòng cung, hai đoạn bếp đắp sáu miệng lửa to nhỏ chắn ngang phía sau. Mark: 'bep' trước bếp, 'lan' trước lán ngủ bên phải, 'cui' cạnh đống củi bên trái.
    troi: 'dem' | 'ngay'; lua=False: bếp tắt."""
    b.floor = 896
    b.mark('cui', 470)
    b.mark('bep', 960)
    b.mark('lan', 1480)
    dem = troi == 'dem'
    c = '#a98a5c'
    BEP = ((516, 862, 1.10, 1.15), (650, 860, .74, .45), (872, 866, 1.26, 1.3), (1054, 862, .82, .75), (1268, 848, .95, 1.), (1372, 850, .66, .3))      # x, đáy, cỡ miệng, sức lửa

    def sky(g):
        g.vgrad(-500, -300, 2920, 900, ['#0f1734', '#1c2a52', '#3a4a78'] if dem else ['#6fa3c4', '#b4d0d0', '#f3e4b8'])
        if dem:
            stars(g, -500, 2420, -280, 430, 260, a=1.)
            may_dai(g, -500, 60, 2920, 300, '#6f86ba', .30, 2.4, 4.)
            if trang_:
                trang(g, 690, 150, 34, khuyet=.4)
        else:
            may_dun(g, 700, 120, 240, 50, key='jing')

    def river(g):
        """Khe hở giữa hai vách: sông Kính sáng, đồi bên kia."""
        T = (lambda q: mix(q, '#1f3058', .72)) if dem else (lambda q: q)
        nui(g, 520, 90, T('#a99a78'), 'đồi kính', .0036, T('#c4b48e'), 640)
        mat_nuoc(g, 566, 760, [T('#dfe8de') if not dem else '#7f97cc', T('#9fb6b4') if not dem else '#41568a', T('#7f9898') if not dem else '#26365e'], 'sông Kính', n=60, a=.4)
        if dem:
            for i in range(12):
                E(g, 760 + (6 if i % 2 else -8), 572 + i * 13, 46 + i * 5, 2 + i * .2, '#dfe8ff', .55)

    def bluffs(g):
        """Hai vách hoàng thổ ôm bãi, có rãnh dọc và cửa hầm."""
        for sg, pts in ((-1, [(-500, 240), (-120, 226), (170, 268), (330, 330), (420, 430), (486, 566), (540, 700), (600, 860)]), (1, [(2420, 190), (2060, 204), (1720, 250), (1480, 322), (1330, 420), (1240, 548), (1190, 700), (1150, 860)])):
            p = L(pts + [(sg * 960 + 960, 860)])
            fill(g, p, [shade(c, .26), c, shade(c, -.2)], (0, 220), (0, 860))
            rnd = g.rng(f'vách{sg}')
            with g.clip(p):
                for i in range(70):
                    x = rnd.uniform(-500, 640) if sg < 0 else rnd.uniform(1140, 2420)
                    y = rnd.uniform(230, 620)
                    g.curve([(x, y), (x + rnd.uniform(-10, 10), y + 90), (x + rnd.uniform(-20, 20), y + rnd.uniform(160, 260))], rnd.uniform(3, 13), shade(c, rnd.choice((-.5, -.35, .3))), .42, blur=1.5)
                for y in (360, 470, 610):
                    g.curve([(x, y + 12 * math.sin(x * .01)) for x in range(-500, 2421, 60)], 5, shade(c, -.35), .3)
            tex(g, p, 'dat', 1.6, .34, 'Overlay')
            g.line(pts, 4, shade(c, .5), .6)
        for x, s in ((210, 1.), (1650, 1.1)):                                     # cửa hầm đất
            q = [(x - 44 * s, 800), (x - 44 * s, 712), (x - 26 * s, 680), (x, 670), (x + 26 * s, 680), (x + 44 * s, 712), (x + 44 * s, 800)]
            g.poly(q, '#2a1c1a', outline=False, shade_k=0, smooth=False)
            if dem:
                g.glow(x, 772, 70, '#ff9a44', .5)
            timber(g, [(x - 48 * s, 804), (x - 46 * s, 690)], 9, c='#6b5038')
            timber(g, [(x + 48 * s, 804), (x + 46 * s, 690)], 9, c='#6b5038')
        fill(g, R(-500, 790, 2920, 120), [shade(c, .05), shade(c, -.12)])
        if dem:
            falloff(g, 960, 760, 1400, '#080b1e', .60, inner=.14, sy=.9)

    def huts(g):
        """Lán mái lau thấp hai bên, bóng người ngồi trong lán."""
        for x0, x1, k in ((-260, 330, 1), (1560, 2260, -1)):
            for i in range(4):
                x = lerp(x0 + 20, x1 - 20, i / 3)
                timber(g, [(x, 858), (x, 706 + (i % 2) * 5)], 13, c='#6b5038')
            fill(g, L([(x0, 706), (x1, 706), (x1, 856), (x0, 856)]), [('#1c1316', .9), ('#33241d', .8)])
            for i in range(3):
                bong_nguoi(g, lerp(x0 + 90, x1 - 90, i / 2), 852, 116, dan(g, i + 2), f'lán{x0}', viec='ngoi', f=k)
            thatch(g, [(x0 + 40 * k + 20, 604), (x1 + 40 * k - 20, 604), (x1 + 30, 724), (x0 - 30, 724)], '#a8905a', f'lán{x0}', 4, 70)
            if dem:
                g.glow((x0 + x1) / 2, 830, 260, '#ff9a44', .42, sy=.5)
        if dem:
            falloff(g, 960, 780, 1500, '#080b1e', .50, inner=.16, sy=.9)

    def stove(g):
        """Hai đoạn bếp đắp lệch nhau, sáu miệng to nhỏ không đều, vò nồi so le."""
        dat = '#8f6c4a'
        for k, (x0, x1, y0, y1) in enumerate(((1172, 1470, 768, 852), (420, 1136, 776, 868))):
            contact(g, (x0 + x1) / 2, y1 - 2, (x1 - x0) * .54, 15, .5)
            q = S([(x0, y1), (x0 + 12, y0 + 26), (x0 + 58, y0 + 4), (lerp(x0, x1, .4), y0 - 5), (lerp(x0, x1, .7), y0 + 6), (x1 - 46, y0), (x1 - 8, y0 + 24), (x1 + 4, y1)])
            fill(g, q, [shade(dat, .22), dat, shade(dat, -.45)])
            tex(g, q, 'dat', 1., .4, 'Overlay')
            g.curve([(x0 + 30, y0 + 17), (lerp(x0, x1, .4), y0 + 6), (x1 - 24, y0 + 15)], 3, shade(dat, .4), .4)
        for i, (x, y, s, lu) in enumerate(BEP):
            w, h = 40 * s, 62 * s
            g.poly([(x - w, y), (x - w * .96, y - h * .7), (x - w * .5, y - h), (x + w * .5, y - h), (x + w * .96, y - h * .7), (x + w, y)], '#3a1a12', outline=False, shade_k=0)
            soft(g, O(x, y - h * 1.1, w * 1.2, 13 * s), '#1a100e', .5, 8)              # muội khói trên miệng bếp
            if lua:
                g.glow(x, y - 24 * s, 40 + 34 * lu, '#ffb04a', min(1., .45 + .5 * lu))
                warm(g, x, y - 30, 90 + 90 * lu, '#ff9a44', .25 + .34 * lu)
                for q in range(5):                                               # than hồng dưới đáy
                    E(g, x - w * .7 + q * w * .35, y - 5, w * .2, 5 * s, ('#ff8a3a', '#c9502a', '#ffb45a')[(q + i) % 3])
        for x, y, h, q, w in ((508, 780, 112, '#5e4a40', 1.24), (610, 782, 46, '#7a5844', 1.1), (664, 780, 62, '#6d5a4a', 1.2), (868, 775, 132, '#584640', 1.20), (1010, 784, 54, '#7a5844', 1.05), (1072, 782, 78, '#5e4a40', 1.24), (1262, 768, 90, '#5e4a40', 1.24), (1372, 772, 58, '#7a5844', 1.15), (1426, 776, 40, '#6d5a4a', 1.1)):
            chum(g, x, y, h, q, w)
        g.line([(892, 664), (942, 596)], 6, '#8a6a46')                             # muôi gỗ gác nồi lớn
        for k in range(5):                                                       # củi đút dở ngoài miệng bếp
            timber(g, [(664 + k * 5, 858 + (k % 3) * 3), (736 + k * 9, 872 + (k * 7) % 11)], 7, c='#7a5a3c', grain=0)

    def fires(g):
        if lua:
            for i, (x, y, s, lu) in enumerate(BEP):
                h = 30 + 30 * lu
                def ngon_(q, x=x, y=y, s=s, h=h, lu=lu):
                    if lu > .6:
                        flame(q, x - 13 * s, y - 10, h * .80, phase=x)
                    if lu > .4:
                        flame(q, x + 13 * s, y - 10, h * (.62 if i % 2 else .9), phase=x * 2)
                    flame(q, x + (4 if i % 2 else -3), y - 9, h * (1.05 if lu > .4 else .5), phase=x * 3)
                tu_sang(ngon_)(g)
            for x, y, h in ((508, 674, 190), (868, 648, 280), (1072, 708, 160), (1262, 682, 220)):
                steam(g, x, y, h, 46, '#ffd9a8' if dem else '#fff6e4', .26, 7, .13, f'nồi{x}', 26)
            tan_lua(g, 872, 780, 240, 420, 16, key='tàn bếp', gio=30)

    def ground_(g):
        ground(g, 850, '#a0835a', pebbles=90, a=.32)
        rnd = g.rng('vết chân')
        for _ in range(60):
            x, y = rnd.uniform(-400, 2300), rnd.uniform(880, 1060)
            E(g, x, y, 16, 5, '#6d553a', .35)
        if lua:
            for x, y, s, lu in BEP:
                pool(g, x, 876, 90 + 100 * lu, 18 + 16 * lu, '#ffa850', (.14 + .22 * lu) * (1. if dem else .45))
        if dem:
            falloff(g, 960, 860, 1500, '#080b1e', .66, inner=.18, sy=.6)
        fade_top(g, 846, 862)

    def things(g):
        """Đống củi, mai dựng, bó thẻ, khúc gỗ ngồi."""
        contact(g, 250, 894, 190, 13, .5)
        rnd = g.rng('củi')
        for j in range(5):
            for i in range(7 - j):
                x, y = 128 + i * 38 + j * 19, 880 - j * 30
                r = rnd.uniform(16, 20)
                E(g, x, y, r, r * .92, shade('#7a5a3c', rnd.uniform(-.2, .1)))
                E(g, x, y, r * .74, r * .66, shade('#c49a68', rnd.uniform(-.15, .1)))
                g.c.drawPath(O(x, y, r * .4, r * .36), g.stroke_paint('#8a6a44', 1.6, .7))
        for x, r in ((400, 9), (430, 13)):                                       # mai tựa đống củi
            with g.at(x, 892, rot=-r):
                timber(g, [(0, -30), (0, -270)], 10, c='#9a7850')
                fill(g, S([(-22, -60), (22, -60), (20, -6), (0, 3), (-20, -6)]), ['#8a6a46', '#5a5e64'])
        timber(g, [(1560, 886), (1790, 892)], 34, 30, c='#7a5a3e')                # thân cây làm ghế
        E(g, 1560, 886, 14, 17, '#c49a68')
        sot(g, 1880, 900, 120, 78, day='#9a7a52')
        chum(g, 1990, 898, 120, '#7a5542', .95)
        if dem:
            falloff(g, 960, 820, 1300, '#080b1e', .50, inner=.2)
            warm(g, 480, 830, 420, '#ff9a44', .40)
            warm(g, 1560, 850, 420, '#ff9a44', .40)

    def near(g):
        for x, h in ((-120, 460), (2040, 420)):
            chum(g, x, 1380, h, truoc('#5e4436'), 1.1)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.24, river)
    b.layer(.62, bluffs)
    b.layer(.86, huts)
    b.layer(.93, stove)
    b.layer(.931, fires, live=True)
    b.layer(1., ground_)
    b.layer(1., things)
    b.layer(1.6, near, blur=11)
    if lua:
        for x, k in ((560, .9), (890, 1.1), (1268, .9)):
            b.light(x, 830, 360 * k, '#ff9a44', (.34 if dem else .14) * k, flicker=.18, depth=.93)


# ================================================================ HC-BG-040
@asset('HC-BG-040', 'Cửa chợ Hàm Dương treo mành thẻ tre cao hai tầng', era='CQ', basis='chuyện bộ sách treo ở cửa chợ Hàm Dương với nghìn vàng, khoảng 239 TCN (Sử ký): cổng chợ hai tầng trên nền đất nện, mái ngói ống đầu tròn, mành thẻ xâu dây; chữ chỉ là vạch', look='cq_som_mai')
def cua_cho(b, troi='sang', manh=True, hom=True, quay=True, cao=0.):
    """Đứng trước cổng chợ nhìn thẳng, mành thẻ khổng lồ phủ từ tầng hai xuống ngang đầu người bên phải lối vào. Mark: 'manh' dưới mành, 'linh' chỗ lính gác hòm, 'quay' trước quầy bên trái, 'cong' giữa lối vào.
    troi: 'sang' | 'chieu' | 'dem'; manh=False: đã gỡ, còn vết đinh; hom=False: không treo hòm vàng; cao 0..1: hòm hạ dần xuống đất; quay=False: chợ dọn trống."""
    b.floor = 896
    b.mark('quay', 380)
    b.mark('cong', 700)
    b.mark('manh', 1120)
    b.mark('linh', 1560)
    dem = troi == 'dem'
    DAT = '#b8925e'

    def sky(g):
        q = dict(sang=['#7fa9c0', '#c9d6c6', '#ffe6b0', '#ffd68c'], chieu=['#6c82ae', '#dba888', '#ff9f58', '#ffb866'], dem=['#111a38', '#1f2f58', '#3d5080', '#5a6894'])[troi]
        g.vgrad(-500, -300, 2920, 1100, q)
        if dem:
            stars(g, -500, 2420, -280, 400, 180, a=1.)
            trang(g, 250, 120, 34)
        else:
            may_dai(g, -500, -120, 2920, 460, '#fff2d6', .5, 2.2, 3.)
            mat_troi(g, 1980 if troi == 'sang' else 1900, 330 if troi == 'sang' else 470, 60)

    def street(g):
        """Phố chợ nhìn qua cổng: mái lán lùi xa, người qua lại, tường thành."""
        T = (lambda c: mix(c, '#1c2a50', .66)) if dem else (lambda c: c)
        fill(g, R(-500, 520, 2920, 400), [T('#d9c69a'), T('#b99c68')])
        rammed(g, L([(-500, 560), (-500, 420), (420, 440), (420, 560)]), T('#b39468'), 'tường xa')
        rammed(g, L([(1480, 560), (1480, 440), (2420, 420), (2420, 560)]), T('#b39468'), 'tường xa 2')
        fill(g, L([(600, 524), (606, 470), (800, 470), (806, 524)]), [T('#c4ab7c'), T('#a98f62')])      # lầu gác cuối phố
        Q(g, [(578, 472), (626, 430), (780, 430), (828, 472)], T('#7f7f76'))
        Q(g, [(640, 432), (672, 402), (734, 402), (766, 432)], T('#7f7f76'))
        P = Persp(700, 610, 896)
        for sg in (-1, 1):
            for i, s in enumerate((.12, .18, .26, .38, .56)):
                x, y = P(sg * 330, 0, s)
                w = 300 * s
                q = T(('#8f4a38', '#b08a4e', '#5f7468', '#a5663c', '#8a7a58')[i])
                for k in (0, 1):
                    g.line([(x + sg * k * w, y), (x + sg * k * w, y - 250 * s)], 12 * s, T('#6b5038'))
                fill(g, L([(x - sg * 40 * s, y - 220 * s), (x + sg * w * 1.1, y - 262 * s), (x + sg * w * 1.1, y - 236 * s), (x - sg * 40 * s, y - 190 * s)]), [shade(q, .2), shade(q, -.25)])
                B(g, min(x, x + sg * w), y - 80 * s, w, 80 * s, T(shade('#8a6a46', -.1)))
        rnd = g.rng('chợ')
        for i in range(26):
            s = 1 / rnd.uniform(1 / .5, 1 / .1)
            bong_nguoi(g, *P(rnd.uniform(-240, 240), 0, s), 300 * s, T(('#8a4a3a', '#5a6a72', '#a0804e', '#6d5a48')[i % 4]), f'{i}', viec=rnd.choice((None, 'ganh', None)), f=rnd.choice((-1, 1)))

    def gate(g):
        """Hai bệ đất nện, cổng gỗ, lầu hai tầng mái ngói."""
        for x0, x1 in ((-500, 440), (960, 2420)):
            rammed(g, L([(x0, 900), (x0 + (14 if x0 > 0 else 0), 316), (x1 - (14 if x1 < 900 else 0), 316), (x1, 900)]), DAT, f'bệ{x0}', 30)
            da_tang(g, x0, x1, 846, 900, 30, '#a59a86', f'kè{x0}')
        fill(g, L([(960, 900), (974, 316), (1010, 316), (1004, 900)]), [(shade(DAT, -.7), .5), (shade(DAT, -.7), .0)], (960, 0), (1010, 0))
        fill(g, R(432, 316, 540, 96), ['#2a1a18', '#2a1a18'])
        for x in (452, 948):                                                     # cột cổng, xà cổng
            post(g, x, 330, 896, 38, '#7a3a2c', round_=True, base='#a59a86')
        timber(g, [(420, 354), (980, 354)], 44, c='#6d3a2c')
        timber(g, [(430, 396), (970, 396)], 20, c='#8a4a36')
        fill(g, R(470, 408, 460, 40), [('#120d14', .5), ('#120d14', .0)])
        for sg, x in ((1, 470), (-1, 930)):                                       # cánh cổng mở vào trong
            q = [(x, 410), (x + sg * 74, 446), (x + sg * 74, 820), (x, 896)]
            fill(g, L(q), ['#7d5638', '#4e3526'], (x, 0), (x + sg * 74, 0))
            for v in (.2, .5, .8):
                for u in (.2, .5, .8):
                    E(g, x + sg * 74 * u, lerp(lerp(410, 446, u), lerp(896, 820, u), v), 5, 6, '#c29a50')
        # lầu tầng hai: hàng cột, lan can, mái
        fill(g, R(-60, 60, 1960, 262), ['#4a2e28', '#6d4434'])
        for i in range(12):
            x = -40 + i * 175
            post(g, x, 40, 322, 26, '#8a3c2e', round_=True)
            if i < 11:
                fill(g, R(x + 20, 90, 135, 130), ['#2c1d1c', '#4a3028'])
                for k in range(5):
                    g.line([(x + 34 + k * 27, 90), (x + 34 + k * 27, 220)], 4, '#8a5a3c')
        B(g, -90, 306, 2020, 20, '#5a3428', k=.3)
        B(g, -90, 236, 2020, 13, '#8a4a36', k=.3)
        for i in range(60):
            B(g, -84 + i * 34, 249, 8, 58, '#7a4230')
        tiles(g, [(80, -190), (1760, -190), (2060, 62), (-220, 62)], 60, 7, '#7b7a72', 'mái cổng')
        for x in (-230, 2070):
            g.curve([(x, 66), (x + (-24 if x < 0 else 24), 50), (x + (-40 if x < 0 else 40), 26)], 15, '#5f5e58')
        soft(g, R(-200, 66, 2240, 34), '#1a1014', .55, 10)
        if dem:
            falloff(g, 1330, 780, 1350, '#090c20', .76, inner=.12)

    MX0, MX1, MY0, MY1 = 1034, 1500, 82, 610

    def curtain(g):
        """Mành thẻ: từng thẻ hẹp, bốn hàng dây xâu, vạch mực thay chữ."""
        if not manh:
            for i in range(9):
                E(g, MX0 + 20 + i * 54, MY0 + 8, 5, 5, '#2a1c1a')
                g.line([(MX0 + 20 + i * 54, MY0 + 12), (MX0 + 22 + i * 54, MY0 + 70)], 4, '#5a4030', .5)
            return
        soft(g, R(MX0 + 26, MY0 + 20, MX1 - MX0, MY1 - MY0 + 6), '#1c1210', .55, 16)
        rnd = g.rng('mành')
        n = 46
        w = (MX1 - MX0) / n
        for i in range(n):
            x = MX0 + i * w
            d = rnd.uniform(-5, 7)
            t = shade('#e6bd66', rnd.uniform(-.12, .16))
            fill(g, R(x + .8, MY0, w - 1.6, MY1 - MY0 + d, 1.5), [shade(t, .28), t, shade(t, -.10)])
            g.line([(x + w - 1.2, MY0), (x + w - 1.2, MY1 + d)], 1.3, '#6d4f28', .8)
            y = MY0 + 20
            while y < MY1 - 14:                                                  # vạch mực
                if rnd.random() < .93:
                    h = rnd.uniform(5, 8)
                    g.line([(x + w * .30, y), (x + w * .70, y + rnd.uniform(-1, 2))], 1.7, '#33241c', .85)
                    g.line([(x + w * rnd.uniform(.35, .65), y - 2), (x + w * rnd.uniform(.35, .65), y + h)], 1.7, '#33241c', .85)
                y += 12.5
        for y in (MY0 + 60, MY0 + 205, MY0 + 350, MY1 - 56):
            pts = [(MX0 - 8 + i * 12, y + 2.4 * math.sin(i * 1.6)) for i in range(int((MX1 - MX0) / 12) + 3)]
            g.line(pts, 6, '#6b2f22')
            g.line([(a, c - 1.5) for a, c in pts], 2, '#c4603e')
        timber(g, [(MX0 - 26, MY0 - 4), (MX1 + 26, MY0 - 4)], 20, c='#7a3a2c')
        for x in (MX0 + 40, (MX0 + MX1) / 2, MX1 - 40):
            rope(g, (x, MY0 - 10), (x, 30), 7, '#a58450')
        if not dem:
            fill(g, R(MX0, MY0, MX1 - MX0, MY1 - MY0), [('#fff0b8', .10), ('#ffe08a', .42), ('#fff0b8', .10)], (MX0, MY0), (MX1, MY1))

    def chest(g):
        """Hòm vàng treo dây trên mép mành."""
        if not hom:
            return
        x, y = 1620, lerp(300, 880, cao)
        for k in (-46, 46):
            rope(g, (x + k * .5, 60), (x + k, y - 96), 6, '#a58450')
        fill(g, R(x - 68, y - 92, 136, 92, 5), ['#8f4a30', '#6b3022', '#4a2018'])
        fill(g, R(x - 74, y - 104, 148, 24, 6), ['#b5653c', '#7a3a26'])
        for k in (-52, 0, 52):
            B(g, x + k - 8, y - 104, 16, 104, '#c99a44', k=.3)
        B(g, x - 15, y - 74, 30, 30, '#e2b858', r=4, k=.3)
        g.line([(x, y - 62), (x, y - 52)], 4, '#4a3018')
        g.glow(x, y - 58, 210, '#ffd76a', .55 if not dem else .4)

    def ground_(g):
        ground(g, 858, '#c0a06c', pebbles=70, a=.28)
        rnd = g.rng('rãnh')
        for X in (-120, 60):
            p = Persp(700, 610, 896)
            g.line([p(X, 0, .9), p(X, 0, 1.7)], 22, '#8f7248', .4, blur=4)
        for _ in range(26):
            x, y = rnd.uniform(-400, 2300), rnd.uniform(890, 1060)
            g.line([(x, y), (x + rnd.uniform(10, 30), y + rnd.uniform(-3, 3))], 2.4, '#d9c186', .7)
        if manh:                                                                 # bóng mành đổ xuống đất
            soft(g, L([(1010, 866), (1480, 866), (1300, 980), (800, 980)]), '#33221c', .38, 14)
        if dem:
            falloff(g, 1330, 890, 1100, '#090c20', .78, inner=.12, sy=.6)
            pool(g, 1330, 896, 420, 60, '#ffb45e', .45)
        fade_top(g, 854, 870)

    def stalls(g):
        """Quầy chép thư bên trái, giá treo và sạp bánh bên phải."""
        if quay:
            contact(g, 180, 892, 220, 13, .45)
            for x in (-10, 366):
                timber(g, [(x, 892), (x, 566)], 13, c='#7a5a3c')
            q = [(-46, 540), (340, 516), (420, 610), (-90, 622)]
            fill(g, L(q), ['#a5553a', '#7a3426'])
            for i in range(1, 8):
                u = i / 8
                g.line([(lerp(q[0][0], q[1][0], u), lerp(q[0][1], q[1][1], u)), (lerp(q[3][0], q[2][0], u), lerp(q[3][1], q[2][1], u))], 12, '#c98a5a', .55, cap='butt')
            planks_h(g, 0, 356, 792, 888, 32, '#8f6c48', 'quầy')
            B(g, -14, 778, 384, 17, '#a5835a', k=.3)
            for i in range(5):                                                   # bó thẻ, nghiên, ống bút
                fill(g, R(30 + i * 34, 752 - (i % 2) * 6, 28, 27 + (i % 2) * 6, 5), ['#d9bb7c', '#a5803f'])
                g.line([(30 + i * 34, 766), (58 + i * 34, 766)], 3, '#7a3a2c')
            chum(g, 250, 779, 46, '#5e6a5e', .9)
            for k in (-7, 0, 8):
                g.line([(250 + k * .4, 742), (250 + k * 1.6, 700)], 4, '#a5835a')
            E(g, 320, 774, 26, 6, '#3a3634')
        for x, w, h in ((1770, 210, 82), (1930, 240, 90)):
            hom_ = '#8a6a46'
            planks_h(g, x, x + w, 896 - h, 894, 30, hom_, f'sạp{x}')
            contact(g, x + w / 2, 896, w * .55, 9, .4)
        for i in range(8):
            E(g, 1800 + i * 44, 806 - (i % 3) * 7, 22, 11, shade('#d9b678', -.1 * (i % 2)))
        timber(g, [(1762, 894), (1762, 560)], 14, c='#7a5a3c')
        fill(g, L([(1740, 560), (2420, 500), (2420, 590), (1716, 640)]), ['#5f7468', '#3f5048'])
        if dem:
            falloff(g, 1330, 860, 1200, '#090c20', .70, inner=.12)

    def alive(g):
        if not dem:
            shaft(g, [(1980, 60), (2300, 60), (1500, 900), (760, 900)], '#ffe6a6', .20, 30, p1=(1100, 900))
            bui(g, 700, 1800, 180, 860, 70, '#ffd97a', .95, 2.8)
        else:
            ngon(g, 1330, 838, 40, 280, .75)

    def torch(g):
        if dem:
            timber(g, [(1330, 896), (1330, 850)], 9, c='#4a3527', grain=0)
            den_dia(g, 1330, 850, 22)

    def near(g):
        for x in (-330, 2090):
            fill(g, L([(x, -300), (x + 190, -300), (x + 170, 1420), (x + 14, 1420)]), [truoc('#7a3a2c'), truoc('#a5553a'), truoc('#4a2420')], (x, 0), (x + 190, 0))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.80, street)
    b.layer(.88, gate)
    b.layer(.90, curtain)
    b.layer(.905, chest)
    b.layer(1., ground_)
    b.layer(1., stalls)
    b.layer(1., torch)
    b.layer(1.01, alive, live=True)
    b.layer(1.6, near, blur=11)
    if dem:
        b.light(1330, 800, 520, '#ffb45e', .42, flicker=.14)
    else:
        b.light(1960, 330, 1100, '#ffdc94', .34, depth=.3)


# ================================================================ HC-BG-041
@asset('HC-BG-041', 'Phòng xâu thẻ trong phủ, vách khung gỗ căng lụa thô', era='CQ', basis='xưởng chép sách trong phủ tướng quốc nước Tần, khoảng 239 TCN: thẻ tre phơi giá, dây xâu, bàn thấp; thời này chưa có giấy nên vách ngăn là hai khung gỗ lớn buộc căng lụa thô, kiểu vách là dựng theo suy đoán cho cảnh bóng in hai bên', look='cq_ngay_gio')
def phong_xau(b, troi='chieu', bong=1, khe=True):
    """Phòng dài bị hai khung gỗ căng lụa thô chắn ngang phía sau; bên kia sáng nên bóng người xâu thẻ in lên lụa, lụa chùng và rung nhẹ. Mark: 'mai' bàn mài mực bên trái, 'khe' trước cột giữa của vách (gõ vào cột, đẩy cuộn dây qua khe hẹp dưới chân khung), 'giam' chỗ người giám việc bên phải.
    troi: 'chieu' | 'rang' | 'dem'; bong: số bóng in trên lụa (0–2, bóng thứ hai ở tấm trái, quay mặt sang bóng kia); khe=False: khe dưới vách bị chèn kín."""
    b.floor = 892
    b.mark('mai', 560)
    b.mark('khe', 1010)
    b.mark('giam', 1490)
    SANG = dict(chieu='#ffd992', rang='#cfe0ea', dem='#ffb860')[troi]
    X0, X1, Y0, Y1, XG = 300, 1620, 196, 838, 960
    TAM = ((X0 + 30, XG - 34), (XG + 34, X1 - 30))                                # hai tấm lụa liền

    def back(g):
        """Tường gỗ hai bên, trần thấp."""
        planks_v(g, -500, 2420, -300, 900, 92, '#7a5438', 'vách phòng')
        for x in (-250, 1850):                                                    # giá phơi thẻ tre
            for y in (330, 470, 610, 750):
                timber(g, [(x - 170, y), (x + 170, y)], 13, c='#8a6a46')
                r = g.rng(f'thẻ{x}{y}')
                for i in range(22):
                    h = r.uniform(82, 104)
                    fill(g, R(x - 160 + i * 14.6, y - h, 11, h, 1.5), [shade('#d9bb7c', r.uniform(-.15, .2)), shade('#b08c4c', r.uniform(-.1, .1))])
        for i in range(12):
            timber(g, [(-470 + i * 260, -300), (-470 + i * 260, 120)], 30, c='#5a3c2a')
        timber(g, [(-500, 128), (2420, 128)], 46, c='#6b452f')
        falloff(g, 960, 520, 1300, '#160e10', .7, inner=.36)

    def mep(x0, x1):
        """Mép tấm lụa: giữa hai mối buộc thì võng vào một chút."""
        nx, ny, a, d = 8, 7, 9, Y1 - 24
        t = Y0 + 30
        tren = [(lerp(x0, x1, i / (4 * nx)), t + a * abs(math.sin(i / 4 * math.pi))) for i in range(4 * nx + 1)]
        phai = [(x1 - a * abs(math.sin(i / 4 * math.pi)), lerp(t, d, i / (4 * ny))) for i in range(4 * ny + 1)]
        duoi = [(lerp(x1, x0, i / (4 * nx)), d - a * abs(math.sin(i / 4 * math.pi))) for i in range(4 * nx + 1)]
        trai = [(x0 + a * abs(math.sin(i / 4 * math.pi)), lerp(d, t, i / (4 * ny))) for i in range(4 * ny + 1)]
        return tren, phai, duoi, trai

    def lua_(x0, x1):
        return L([p for c in mep(x0, x1) for p in c])

    def silk(g):
        """Hai tấm lụa thô liền khổ hắt sáng từ bên kia, sợi ngang mộc, nếp chùng toả từ góc."""
        fill(g, R(X0, Y0, X1 - X0, Y1 - Y0), [mix(SANG, '#fffaf0', .62), mix(SANG, '#fff0d0', .3)])       # kẽ hở quanh mép vải lọt sáng
        rnd = g.rng('lụa thô')
        for k, (x0, x1) in enumerate(TAM):
            p = lua_(x0, x1)
            fill(g, p, [mix('#d8bf90', SANG, .42), mix('#e6d2a6', SANG, .5), mix('#b9946a', SANG, .30)], (0, Y0), (0, Y1))
            with g.clip(p):
                g.glow(1140 if k else 700, 500, 520, '#fff2cc', .62)
                for y in range(int(Y0), int(Y1), 5):                              # sợi ngang dày mỏng không đều
                    c, a = rnd.choice((('#8f6f44', .16), ('#fff6dc', .16), ('#8f6f44', .08), ('#fff6dc', .07)))
                    g.line([(x0, y + rnd.uniform(-1, 1)), ((x0 + x1) / 2, y + 9 * math.sin((y - Y0) / (Y1 - Y0) * math.pi)), (x1, y + rnd.uniform(-1, 1))], rnd.uniform(1., 2.6), c, a)
                for _ in range(34):                                              # gút sợi tơ thô
                    x, y, d = rnd.uniform(x0, x1), rnd.uniform(Y0 + 40, Y1 - 40), rnd.uniform(16, 60)
                    g.line([(x, y), (x + d, y + 1)], rnd.uniform(2.4, 4.), '#7d5f38', .26)
                w = x1 - x0
                for cx, sx in ((x0, 1), (x1, -1)):                                # nếp chùng xoè từ hai góc trên, vải trĩu ở giữa
                    for q in range(6):
                        a = .30 + q * .19
                        d = rnd.uniform(.44, .74) * w
                        m = [(cx + sx * d * u * math.cos(a), Y0 + 34 + d * u * math.sin(a) + 26 * u * u) for u in (0, .35, .7, 1.)]
                        g.curve(m, 15, '#7a5a34', .13, blur=7)
                        g.curve([(x + 3 * sx, y - 11) for x, y in m], 9, '#fff8e2', .24, blur=5)
                for q in range(3):
                    y = Y1 - 74 - q * 66
                    g.curve([(x0, y - 40), (x0 + w * .3, y), (x0 + w * .7, y + 5), (x1, y - 36)], 17, '#7a5a34', .13, blur=8)
                    g.curve([(x0, y - 54), (x0 + w * .3, y - 14), (x0 + w * .7, y - 10), (x1, y - 50)], 9, '#fff8e2', .22, blur=5)
        # khe dưới: ánh sáng bên kia lọt qua
        fill(g, R(X0 + 10, Y1 + 2, X1 - X0 - 20, 46), ['#ffe9b0', SANG] if khe else ['#4a3226', '#3a261e'])

    S1 = '#4a2f22'

    def shades(g):
        """(sống) Bóng người bên kia in lên lụa; lụa thở nên bóng lay theo nếp."""
        def ru(x, y):
            return x + 5.5 * math.sin(y * .011 - g.t * 1.5 + x * .004), y + 2.2 * math.sin(x * .012 + g.t * 1.1)

        def shadow(x, f, s=1., a=.62):
            """Bóng người ngồi cúi xâu thẻ, viền mềm."""
            than = [(-60, 566), (18, 540), (74, 580), (96, 700), (104, 850), (-130, 850), (-112, 680)]
            tay = [(60, 600), (172, 690), (236, 660), (240, 680), (170, 716), (40, 640)]
            for k, bl in ((a * .55, 13), (a * .6, 5)):
                h = ru(x + f * 26 * s, 470)
                g.c.drawPath(O(h[0], h[1], 62 * s, 74 * s), g.paint(S1, k, bl))
                h = ru(x + f * 2 * s, 418)
                g.c.drawPath(O(h[0], h[1], 34 * s, 28 * s), g.paint(S1, k, bl))
                g.c.drawPath(S([ru(x + f * u * s, v) for u, v in than]), g.paint(S1, k, bl))
                g.c.drawPath(L([ru(x + f * u * s, v) for u, v in tay]), g.paint(S1, k, bl))
        with g.clip(lua_(*TAM[1])):
            if bong > 0:
                shadow(1196, 1)
                for i in range(9):                                               # mành thẻ đang xâu in bóng
                    x = 1436 + i * 15
                    g.line([ru(x, 570 + i * 2), ru(x, 660), ru(x, 760)], 8, S1, .42, blur=3)
                g.curve([ru(1428, 640), ru(1490, 646), ru(1568, 640)], 4, S1, .6, blur=2)
        with g.clip(lua_(*TAM[0])):
            if bong > 1:
                shadow(690, 1, .92, .46)
        for k, (x0, x1) in enumerate(TAM):                                        # gợn sáng tối chạy ngang mặt vải
            with g.clip(lua_(x0, x1)):
                for i in range(3):
                    u = (i / 3 + g.t * .055 + k * .4) % 1.
                    a = math.sin(math.pi * u)
                    x = lerp(x0 - 40, x1 + 40, u)
                    m = [(x + 22 * math.sin(y * .008 + g.t * .9 + i), y) for y in range(int(Y0) + 20, int(Y1) + 10, 88)]
                    g.curve(m, 40, '#fff8e4', .20 * a, blur=16)
                    g.curve([(a_ + 44, y) for a_, y in m], 34, '#6d4c2a', .13 * a, blur=16)
        if khe and bong:
            soft(g, R(1106, Y1 + 4, 190, 42), S1, .55, 6)

    def frame(g):
        """Khung gỗ sơn, dây buộc mép lụa, cột giữa mòn chỗ hay gõ."""
        go = '#6d452e'
        for x0, x1 in TAM:
            a, d = x0 - 30, x1 + 30
            for mep_, dx, dy in zip(mep(x0, x1), (0, 1, 0, -1), (-1, 0, 1, 0)):   # dây gai quấn từ mép lụa qua khung
                for x, y in mep_[::4]:
                    g.line([(x - dx * 4 - 3, y - dy * 4), (x + dx * 22 + 3, y + dy * 24)], 4.5, '#5a4630', .95)
                    g.line([(x - dx * 4 + 5, y - dy * 4), (x + dx * 22 - 5, y + dy * 24)], 3.4, '#d9c394', .95)
            for y, w in ((Y0 + 2, 30), (Y1 - 4, 28)):
                timber(g, [(a - 8, y), (d + 8, y)], w, c=go)
        for x, w in ((X0 + 2, 30), (X1 - 2, 30), (XG, 58)):
            timber(g, [(x, Y0 - 30), (x, Y1 + 54)], w, c=go)
        g.line([(XG, Y0 + 20), (XG, Y1 + 40)], 3, '#3a2218', .8)                  # hai khung ghép sát nhau ở cột giữa
        for x, y0, y1 in ((XG + 14, 560, 690),):                                  # vệt gỗ mòn nhẵn ngang tầm tay
            soft(g, R(x - 9, y0, 18, y1 - y0), '#d99a68', .55, 6)
        for x in (X0 + 2, XG, X1 - 2):                                            # chân đế
            B(g, x - 46, Y1 + 40, 92, 16, shade(go, -.12), k=.35)
        for y in (Y0 + 2, Y1 - 4):                                                # nẹp đồng trơn giữ mối ghép giữa
            B(g, XG - 40, y - 9, 80, 18, '#a8803c', r=3, k=.35)

    def floor(g):
        floor_planks(g, 876, 1390, 960, 500, '#7d5a3c', step=130, fy=892, key='sàn xâu')
        if khe:                                                                  # sáng tràn dưới khe thành vệt trên sàn
            fill(g, L([(310, 878), (1610, 878), (1900, 1010), (60, 1010)]), [(SANG, .75), (SANG, .0)], blur=8)
            g.line([(960, 880), (960, 1000)], 46, '#5a3c28', .3, blur=6)
        falloff(g, 960, 880, 1200, '#150d10', .66, inner=.3, sy=.6)
        fade_top(g, 874, 886)

    def desk(g):
        """Bàn thấp mài mực bên trái; giỏ dây và cuộn thẻ bên phải."""
        contact(g, 240, 896, 190, 12, .5)
        B(g, 70, 806, 330, 20, '#8f3f2e', r=3, k=.3)
        B(g, 70, 806, 330, 5, '#c97a58', a=.7)
        for x in (92, 362):
            fill(g, S([(x - 9, 826), (x + 15, 826), (x + 22, 894), (x - 10, 894)]), ['#7a3426', '#4a201a'])
        fill(g, S([(130, 806), (134, 790), (214, 790), (218, 806)]), ['#4e4c50', '#2a2a2e'])      # nghiên, thỏi mực
        E(g, 174, 791, 34, 6, '#17161a')
        B(g, 190, 770, 11, 24, '#1c1a1e', r=2)
        for i in range(6):
            fill(g, R(262 + i * 20, 736 + (i % 2) * 5, 15, 70, 2), ['#e0c486', '#b08c4c'])
        g.line([(258, 768), (384, 768)], 4, '#8f3f2e')
        sot(g, 1700, 896, 128, 72, day='#d9bb7c')
        for x, y, r in ((1600, 884, 17), (1782, 884, 20), (1808, 858, 17)):       # cuộn dây gai
            fill(g, O(x, y, r, r * .92), ['#e6d3a4', '#a5854c'])
            for k in (-.5, 0, .5):
                g.curve([(x - r * .9, y + k * r), (x, y + k * r * 1.4), (x + r * .9, y + k * r)], 1.8, '#8a6a36', .7)
        for i in range(7):                                                        # đống thẻ chờ xâu
            timber(g, [(1850 + i * 9, 890 - i * 11), (2140 - i * 6, 886 - i * 11)], 11, c='#cfae6c', grain=0)

    def alive(g):
        bui(g, 420, 1500, 260, 860, 30, '#fff2cc', .75, 2.2)
        if khe:
            g.glow(960, 862, 700, SANG, .16 + .02 * math.sin(g.t * 1.1), sy=.10)

    def near(g):
        """Mành thẻ xâu dở rủ ở mép trên trái, cột tối bên phải."""
        for i in range(11):
            x = -300 + i * 46
            fill(g, R(x, -300, 36, 760 + 30 * (i % 3), 4), [truoc('#b8944f'), truoc('#7d5f30')])
        g.line([(-320, 40), (240, 40)], 14, truoc('#7a3426'))
        g.line([(-320, 330), (240, 330)], 14, truoc('#7a3426'))
        g.line([(2090, -300), (2100, 1420)], 150, truoc('#4a2f22'), cap='butt')

    b.layer(.72, back)
    b.layer(.90, silk)
    b.layer(.90, shades, live=True)
    b.layer(.90, frame)
    b.layer(1., floor)
    b.layer(1., desk)
    b.layer(1.01, alive, live=True)
    b.layer(1.55, near, blur=10)
    b.light(1100, 500, 760, SANG, .30 if troi != 'dem' else .42, flicker=.10 if troi == 'dem' else 0., depth=.9)


# ================================================================ HC-BG-042
@asset('HC-BG-042', 'Huyện đình quận Nam ngày mưa, bậc đá và mái hiên', era='CQ', basis='huyện đình thời Tần ở quận Nam, khoảng 227 TCN, theo cảnh xử án trong sách mẫu án Thụy Hổ Địa: nhà nền cao, bậc đá, cột sơn, mái ngói ống diềm thẳng, đầu bờ nóc chồng ngói, sân lát đá phiến, cổng tường đất', look='ww2_pho_mua')
def huyen_dinh(b, troi='mua', den=True, kho=True):
    """Đứng giữa sân ướt nhìn chếch lên công đường bên trái, cổng sân bên phải. Mark: 'bac' chân bậc đá, 'san' giữa sân, 'cong' trước cổng cạnh phiến đá khô; 'them' trên hiên (y=742, người nhỏ lại scale .82).
    troi: 'mua' | 'tanh' (sáng tạnh, nắng xiên) | 'dem'; den: đèn trong công đường; kho=True: phiến đá khô hình hai bàn chân ở cổng."""
    b.floor = 898
    b.mark('bac', 700)
    b.mark('san', 1080)
    b.mark('cong', 1580)
    b.mark('them', 560, 742)
    mua_, dem = troi == 'mua', troi == 'dem'
    DA = '#9a9c98'

    def sky(g):
        q = dict(mua=['#5f6e7c', '#8493a0', '#aab4ba'], tanh=['#6ba3c8', '#b9d6da', '#fff0c8'], dem=['#121b38', '#22325a', '#40547f'])[troi]
        g.vgrad(-500, -300, 2920, 1100, q)
        if mua_:
            may_dai(g, -500, -300, 2920, 800, '#48545f', .85, 2.6, 2.4)
        elif troi == 'tanh':
            may_dun(g, 1500, 160, 260, 50, key='tạnh')
        else:
            stars(g, 900, 2420, -280, 400, 90, a=1.)

    def far(g):
        """Ngoài tường: mái nhà, cây, gò xa."""
        nui(g, 560, 80, '#8a9aa0', 'gò', .004, '#aab4b2', 660)
        for x, w in ((1180, 210), (1900, 260), (2200, 240)):
            fill(g, L([(x, 560), (x + w * .2, 508), (x + w * .8, 508), (x + w, 560)]), ['#7f8078', '#5e605c'])
            B(g, x + 16, 560, w - 32, 80, '#a39a86')
        for x, h in ((1340, 210), (1470, 170), (1820, 240)):
            timber(g, [(x, 660), (x + 4, 660 - h * .5)], h * .06, c='#5e5248', grain=0)
            foliage(g, x, 660 - h * .72, h * .34, h * .32, '#64785a', f'cây ngoài{x}', 60, 16)

    def wallgate(g):
        """Tường đất có mái che chạy khuất sau công đường, cổng hai cánh khép hờ, giá giáo bọc mũi; nền sân lót kín dưới chân tường."""
        fill(g, R(-500, 838, 2920, 190), ['#85806f', '#6f6b5f'])
        rammed(g, L([(420, 846), (420, 604), (2420, 604), (2420, 846)]), '#a5937a', 'tường sân')
        cot = '#6d4a3c'
        g.poly([(1440, 850), (1440, 540), (1730, 540), (1730, 850)], '#3a3432', outline=False, shade_k=0, smooth=False)
        fill(g, R(1470, 566, 230, 284), ['#b9c4c8', '#8f9ca2'] if not dem else ['#38496e', '#22304e'])      # lối ngoài cổng
        fill(g, L([(1470, 850), (1540, 760), (1640, 760), (1700, 850)]), ['#8e8878', '#746d60'])
        for x0, d in ((1470, 64), (1700, -64)):
            fill(g, L([(x0, 566), (x0 + d, 592), (x0 + d, 836), (x0, 850)]), [shade(cot, .16), shade(cot, -.35)], (x0, 0), (x0 + d, 0))
        for x in (1452, 1718):
            post(g, x, 520, 850, 28, cot, base=DA)
        timber(g, [(1420, 548), (1750, 548)], 26, c=cot)
        for x0, x1, y in ((390, 1420, 604), (1750, 2440, 604)):
            tiles(g, [(x0, y - 44), (x1, y - 44), (x1, y + 4), (x0, y + 4)], int((x1 - x0) / 26), 2, '#6f716e', f'nóc tường{x0}')
        tiles(g, [(1400, 446), (1770, 446), (1810, 536), (1360, 536)], 18, 4, '#6f716e', 'mái cổng')
        g.line([(1396, 444), (1774, 444)], 17, '#4a4c4a', cap='butt')              # bờ nóc thẳng, hai đầu chồng đầu ngói
        g.line([(1396, 440), (1774, 440)], 6, '#8a8d88', cap='butt')
        for x in (1396, 1774):
            for k in range(3):
                E(g, x, 446 - k * 11, 10, 9, '#2e3032')
                E(g, x, 445 - k * 11, 7.5, 6.5, '#8a8d88')
        soft(g, R(1390, 540, 390, 24), '#10141a', .5, 8)
        for x in (1880, 1990):                                                   # giá giáo
            timber(g, [(x, 850), (x, 690)], 9, c='#5a4638')
        timber(g, [(1866, 706), (2004, 706)], 8, c='#5a4638')
        for i in range(6):
            x = 1884 + i * 21
            timber(g, [(x, 848), (x + 2, 580)], 5, c='#7a6048', grain=0)
            E(g, x + 2, 576, 7, 17, '#a89c86')
        if dem:
            falloff(g, 420, 560, 1500, '#080b1c', .6, inner=.2)

    def hall(g):
        """Công đường: nền đá cao, năm cột, rèm tre, đèn trong nhà; bậc đá ở giữa."""
        x1 = 1130
        fill(g, R(-500, 180, x1 + 420, 570), ['#33282a', '#453434', '#38292a'])
        for i in range(8):                                                       # vách sau và cửa bức bàn
            x = -480 + i * 190
            fill(g, R(x, 300, 172, 440), ['#5e463c', '#48332e'])
            for k in range(4):
                g.line([(x + 34 + k * 34, 316), (x + 34 + k * 34, 520)], 5, '#2e2224')
            g.line([(x, 526), (x + 172, 526)], 8, '#6d5044')
        if den:
            for x, r in ((440, 420), (-60, 320), (850, 260)):
                g.glow(x, 560, r, '#ffbe6a', .62)
            fill(g, R(330, 640, 260, 20), ['#7a3a30', '#4a2420'])                 # án thư
            B(g, 350, 660, 22, 84, '#4a2420'), B(g, 548, 660, 22, 84, '#4a2420')
            for i in range(5):
                B(g, 372 + i * 30, 618 - (i % 2) * 6, 24, 22 + (i % 2) * 6, '#d9bb7c', r=4, k=.25)
        for i in range(5):                                                       # rèm tre cuốn dưới xà
            x = -330 + i * 290
            fill(g, R(x + 22, 212, 246, 70 + 26 * (i % 2)), ['#8f7f5c', '#6d6046'])
            for j in range(9):
                g.line([(x + 22, 218 + j * 10), (x + 268, 218 + j * 10)], 1.6, '#4a4030', .5)
            B(g, x + 18, 280 + 26 * (i % 2), 254, 13, '#6d5a3c', r=6, k=.3)
        for i in range(6):
            post(g, -330 + i * 290, 170, 748, 38, '#7d4438', round_=True, base=DA)
        timber(g, [(-500, 196), (x1 + 20, 196)], 36, c='#6d3f36')
        # nền đá
        da_tang(g, -500, x1, 746, 862, 38, DA, 'nền huyện')
        fill(g, R(-500, 738, x1 + 512, 18), [shade(DA, .42), shade(DA, -.1)])
        for i in range(5):                                                       # năm bậc
            y0, k = 756 + i * 25, i * 13
            fill(g, R(540 - k, y0, 330 + 2 * k, 27), [shade(DA, .34 - .03 * i), shade(DA, -.24)], stops=[0, 1])
            fill(g, R(540 - k, y0, 330 + 2 * k, 8), [shade(DA, .5), shade(DA, .3)])
        for x, sg in ((528, -1), (882, 1)):
            fill(g, L([(x, 740), (x + sg * 26, 740), (x + sg * 96, 882), (x + sg * 62, 882)]), [shade(DA, .22), shade(DA, -.34)])
        if dem:
            falloff(g, 440, 560, 1300, '#080b1c', .66, inner=.18)

    def roof(g):
        """Mái hiên vươn ra phía trên: diềm và bờ dốc đều thẳng, đầu bờ dốc chồng ba đầu ngói tròn."""
        fill(g, L([(-500, 120), (1220, 120), (1190, 172), (-500, 172)]), ['#4a3630', '#33262a'])
        for i in range(30):                                                      # đầu rui
            B(g, -486 + i * 58, 128, 20, 40, '#7a5a48', k=.35)
        tiles(g, [(-500, -300), (980, -300), (1290, 120), (-500, 120)], 52, 9, '#70736f', 'mái huyện')
        g.line([(972, -308), (1290, 116)], 30, '#4a4c4a', cap='butt')
        g.line([(966, -312), (1284, 112)], 13, '#8a8d88', cap='butt')
        for i in range(17):                                                      # ngói úp bờ dốc, từng viên
            u = (i + .5) / 17
            x, y = lerp(972, 1290, u), lerp(-308, 116, u)
            g.line([(x - 13, y + 9), (x + 11, y - 9)], 3, '#2e3032', .7)
        for x, y in ((1290, 112), (1276, 94), (1262, 76)):                        # ba đầu ngói chồng
            E(g, x, y, 15, 15, '#2e3032')
            E(g, x - 1, y - 1, 12, 12, '#8a8d88')
            E(g, x - 1, y - 1, 6, 6, '#565956')

    def yard(g):
        """Sân đá phiến theo phối cảnh, vũng nước soi trời, phiến khô."""
        ground(g, 846, '#8f8a7c', pebbles=20)
        P = Persp(1080, 560, 898)
        rnd = g.rng('phiến')
        dep = P.depth(.85, 2.3, 9)
        for i, (s1, s0) in enumerate(zip(dep, dep[1:])):
            x = -2600 + 140 * (i % 2)
            while x < 2400:
                w = rnd.uniform(240, 330)
                q = [P(x + 5, 0, s0 * .996), P(x + w - 5, 0, s0 * .996), P(x + w - 5, 0, s1 * 1.004), P(x + 5, 0, s1 * 1.004)]
                t = shade('#8c8d88', rnd.uniform(-.18, .14))
                fill(g, L(q), [shade(t, .1), shade(t, -.12)])
                x += w
        tex(g, R(-500, 846, 2920, 560), 'dat', 1.6, .3, 'Overlay', sx=2.4)
        if mua_ or troi == 'dem':
            for x, y, w, h in ((420, 930, 330, 15), (1210, 912, 260, 10), (1700, 960, 330, 20), (820, 1000, 420, 24), (90, 1030, 260, 20)):
                p = S([(x + w * rnd.uniform(.85, 1.1) * math.cos(t * .7), y + h * rnd.uniform(.85, 1.1) * math.sin(t * .7)) for t in range(9)])
                fill(g, p, ['#c4d0d6', '#8c9aa4'] if mua_ else ['#5a6f9c', '#2f4066'])
            for x in (-40, 250, 540, 830):                                        # cột và đèn soi xuống nền ướt
                soft(g, R(x - 16, 872, 32, 190), '#7a463c', .26, 9)
            if den:
                fill(g, L([(330, 866), (700, 866), (800, 1130), (240, 1130)]), [('#ffc478', .40), ('#ffc478', .0)], blur=16)
        if troi == 'tanh':
            fill(g, L([(1180, 858), (1420, 858), (1220, 1050), (820, 1050)]), [('#fff0c0', .65), ('#fff0c0', .35)], blur=5)
        if kho:                                                                  # phiến khô in hai bàn chân
            q = [P(395, 0, 1.12), P(640, 0, 1.12), P(640, 0, 1.0), P(395, 0, 1.0)]
            fill(g, L(q), ['#c9c0aa', '#b5aa92'])
            for k in (-1, 1):
                x, y = P(515 + k * 34, 0, 1.055)
                E(g, x, y, 17, 8, '#e0d8c2', rot=6 * k)
        if dem:
            falloff(g, 520, 860, 1300, '#080b1c', .66, inner=.16, sy=.7)
        fade_top(g, 846, 862)

    def far_rain(g):
        if mua_:
            hat_mua(g, 120, 900, 2300, a=.26, dai=34, w=1.4, key='mưa sân xa')

    def drip(g):
        if mua_:
            rem_mua(g, -300, 1270, 172, 880, a=.42, n=60)

    def rain(g):
        if mua_:
            hat_mua(g, 170, a=.42, dai=60, xien=-10)
            giot(g, -100, 2100, 884, 1080, 46)
        else:
            bui(g, 500, 1800, 300, 860, 24)

    def near(g):
        if troi != 'dem':
            fill(g, L([(1960, -300), (2420, -300), (2420, 250), (2190, 170)]), [truoc('#5a5f5e'), truoc('#3a4042')])
        for x in (-250,):
            g.line([(x, -300), (x, 1420)], 130, truoc('#5a3a34'), cap='butt')

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.30, far)
    b.layer(.70, wallgate)
    b.layer(.72, far_rain, live=True)
    b.layer(.92, hall)
    b.layer(.95, roof)
    b.layer(.96, drip, live=True)
    b.layer(1., yard)
    b.layer(1.03, rain, live=True)
    b.layer(1.6, near, blur=11)
    if den:
        b.light(440, 560, 460, '#ffbe6a', .34, flicker=.08, depth=.92)
    if troi == 'tanh':
        b.light(1500, 300, 900, '#fff0c4', .32, depth=.5)


# ================================================================ HC-BG-043
@asset('HC-BG-043', 'Buồng giam hai ngăn có khe chung', era='CQ', basis='nhà giam huyện thời Tần, dựng theo cảnh giữ riêng hai người chờ xét án: vách đất nện, song gỗ, chiếu rơm, đĩa đèn dầu; mặt cắt sân khấu, không cơ cấu giam giữ thật', look='cq_dem_vay')
def buong_giam(b, troi='dem', den=True, bat=1):
    """Mặt cắt hai ngăn, vách đất ở giữa (x≈960) có khe thấp thông nhau. Mark: 'trai' ngăn trái, 'phai' ngăn phải, 'khe' sát khe (y khe ≈ 770–826), 'cua' ngoài song bên phải.
    troi: 'dem' trăng lọt cửa sổ | 'ngay'; bat 0/1: bát cơm trong khe."""
    b.floor = 894
    b.mark('trai', 640)
    b.mark('phai', 1280)
    b.mark('khe', 860)
    b.mark('cua', 1760)
    dem = troi == 'dem'
    c = '#a3835a'

    def back(g):
        rammed(g, R(-500, -300, 2920, 1200), shade(c, -.08), 'vách giam', 40)
        fill(g, R(-500, 700, 2920, 200), [('#2a1c1a', .0), ('#2a1c1a', .45)])
        for x in (430,):                                                          # cửa sổ cao có song
            fill(g, R(x - 100, 226, 200, 150), ['#c9dcff', '#8fb0ec'] if dem else ['#fff6dc', '#ffe9b4'])
            g.glow(x, 300, 260, '#a8c4ff' if dem else '#fff0c4', .55)
            B(g, x - 112, 208, 224, 22, '#6b5038', k=.3)
            B(g, x - 112, 372, 224, 20, '#7a5c40', k=.3)
            for k in range(5):
                timber(g, [(x - 80 + k * 40, 222), (x - 80 + k * 40, 376)], 13, c='#5a4230')
            for sg in (-1, 1):
                B(g, x + sg * 108 - 8, 214, 16, 172, '#6b5038', k=.3)
        rnd = g.rng('vạch tường')
        for i in range(17):                                                       # vạch đếm ngày trên vách phải: chỉ là gạch
            x = 1330 + (i % 9) * 17
            y = 520 + (i // 9) * 52
            g.line([(x, y), (x + rnd.uniform(-3, 3), y + 32)], 3.4, shade(c, -.55), .8)
            if i % 5 == 4:
                g.line([(x - 74, y + 28), (x + 8, y + 4)], 3.4, shade(c, -.55), .8)
        for x, y in ((700, 480), (1560, 330), (1180, 300), (250, 560)):            # mảng ẩm
            soft(g, O(x, y, rnd.uniform(70, 130), rnd.uniform(50, 90)), shade(c, -.6), .28, 34)
        for i in range(9):                                                       # xà trần
            timber(g, [(-470 + i * 340, -300), (-470 + i * 340, 96)], 40, c='#4f3828')
        timber(g, [(-500, 112), (2420, 112)], 50, c='#5e4430')
        if dem:
            falloff(g, 960, 560, 1250, '#090b1c', .70, inner=.10)

    def beam(g):
        """Tia sáng cửa sổ đổ chéo vào ngăn trái."""
        shaft(g, [(340, 236), (520, 236), (900, 900), (620, 900)], '#a8c4ff' if dem else '#ffeab4', .34, 14)
        bui(g, 420, 860, 300, 860, 18, '#cfdcff' if dem else '#fff0c4', .7, 2.)

    def floor(g):
        ground(g, 858, '#8a6e4c', pebbles=60, a=.34)
        rnd = g.rng('rơm')
        for x0, x1 in ((150, 800), (1120, 1700)):                                 # rơm và chiếu mỗi ngăn
            for _ in range(190):
                x, y = rnd.uniform(x0, x1), 872 + abs(rnd.gauss(0, 1)) * 24
                g.line([(x, y), (x + rnd.uniform(-34, 34), y + rnd.uniform(-7, 7))], 2.6, shade('#c9a860', rnd.uniform(-.35, .2)), .8)
        if dem:
            falloff(g, 960, 860, 1100, '#090b1c', .74, inner=.12, sy=.62)
            pool(g, 960, 900, 420, 60, '#ffb45e', .6 if den else 0.)
            fill(g, L([(590, 872), (850, 872), (960, 990), (640, 990)]), [('#a8c4ff', .30), ('#a8c4ff', .10)], blur=7)
        fade_top(g, 856, 872)

    def cells(g):
        """Vách ngăn cắt ngang, khe thông, chiếu, vò nước, song gỗ hai mép."""
        X0, X1 = 914, 1006
        for x, w in ((330, 250), (1420, 260)):                                    # chiếu gấp làm chỗ nằm
            contact(g, x, 888, w * .5, 9, .4)
            fill(g, S([(x - w / 2, 888), (x - w / 2 + 6, 868), (x + w / 2 - 8, 864), (x + w / 2, 888)]), ['#c9ab68', '#8a7040'])
            for i in range(3):
                g.line([(x - w / 2 + 8, 872 + i * 5), (x + w / 2 - 8, 869 + i * 6)], 1.6, '#6d5632', .6)
        chum(g, 190, 892, 92, '#6d5a4a', .95)
        chum(g, 1610, 892, 84, '#6d5a4a', .95)
        wall = cut(R(X0, 130, X1 - X0, 770), R(X0 - 4, 768, X1 - X0 + 8, 60, 6))
        soft(g, R(X0 - 30, 140, X1 - X0 + 60, 750), '#140d10', .4, 22)
        fill(g, wall, [shade(c, .30), shade(c, .10), shade(c, -.16)], (X0, 130), (X1, 900))
        with g.clip(wall):
            rammed(g, R(X0, 130, X1 - X0, 770), shade(c, .16), 'vách ngăn', 24)
            fill(g, R(X0, 130, X1 - X0, 770), [('#ffe2ae', .35), ('#ffe2ae', .0), ('#2a1a18', .35)], (X0, 0), (X1, 0))
        fill(g, R(X0, 768, X1 - X0, 60), ['#3a261e', '#5e4430'])                    # lòng khe
        B(g, X0 - 7, 824, X1 - X0 + 14, 13, '#8a6a46', k=.35)
        B(g, X0 - 7, 760, X1 - X0 + 14, 11, '#7a5a3c', k=.35)
        if bat:                                                                  # bát trong khe
            fill(g, S([(932, 798), (942, 822), (978, 822), (988, 798)]), ['#b58a5e', '#6b4630'])
            E(g, 960, 798, 28, 7, '#f0e6cc')
            E(g, 960, 794, 21, 8, '#fff6e0')
        # cột và song gỗ hai mép ngoài
        for x0, x1 in ((-420, 70), (1850, 2380)):
            n = 5
            for i in range(n + 1):
                timber(g, [(lerp(x0, x1, i / n), 120), (lerp(x0, x1, i / n), 896)], 26, c='#6b4c34')
            for y in (300, 620):
                timber(g, [(x0 - 20, y), (x1 + 20, y)], 24, c='#6b4c34')
        for x in (96, 1824):
            timber(g, [(x, 96), (x, 898)], 48, c='#5a3f2c')
        B(g, 942, 604, 36, 12, '#5a4230', k=.3)                                    # giá đèn trên đầu vách
        if dem:
            falloff(g, 960, 600, 1300, '#090b1c', .62, inner=.12)

    def lamp(g):
        if den:
            den_dia(g, 960, 604, 22)
            ngon(g, 960, 594, 40, 240, .85)

    def near(g):
        for x in (-250, 2700):                                                   # cột phải ra hẳn ngoài tầm mark 'cua'
            g.line([(x, -300), (x + 14, 1420)], 100, truoc('#4a3426'), cap='butt')
        g.line([(-500, 1210), (240, 1230)], 80, truoc('#4a3426'), cap='butt')

    b.layer(.90, back)
    b.layer(.91, beam, live=True)
    b.layer(1., floor)
    b.layer(1., cells)
    b.layer(1., lamp, live=True)
    b.layer(1.6, near, blur=10)
    if den:
        b.light(960, 590, 640, '#ffb45e', .46, flicker=.12)
    b.light(430, 320, 420, '#a8c4ff' if dem else '#fff0c4', .30, depth=.9)


# ================================================================ HC-BG-044
@asset('HC-BG-044', 'Vườn dâu và nhà góa bụa bị dán niêm', era='CQ', basis='bản kê niêm phong nhà trong sách mẫu án Thụy Hổ Địa: một nhà hai buồng trong lợp ngói, mười cây dâu, một con chó đực; phim đổi thành nhà lợp cỏ; dải niêm vải và cục đất sét đóng dấu trơn', look='cq_ngay_gio')
def vuon_dau(b, troi='ngay', niem=True, cho=True, gio=1.):
    """Đứng ngoài hàng rào nhìn vào nhà bên phải, mười cây dâu xếp hai hàng bên trái. Mark: 'rao' ngoài rào bên trái, 'ngo' ngay lối vào, 'cua' trước cửa dán niêm.
    troi: 'ngay' | 'chieu'; niem=False: đã gỡ niêm, cửa mở; cho=False: không có chó."""
    b.floor = 897
    b.mark('rao', 520)
    b.mark('ngo', 960)
    b.mark('cua', 1390)
    chieu = troi == 'chieu'
    LA = '#7ea24c' if not chieu else '#8f9a44'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#5f9cc4', '#a9d0d6', '#f4edcc'] if not chieu else ['#7488b4', '#e8b88e', '#ffb866'])
        for x, y, w, h in ((420, 120, 260, 52), (980, 210, 200, 34), (1500, 70, 300, 50)):
            may_dun(g, x, y, w, h, '#fffaec' if not chieu else '#ffe0b0', '#b3b8bc' if not chieu else '#b58f9c', 'dâu')
        if chieu:
            mat_troi(g, 330, 430, 54)

    def far(g):
        nui(g, 560, 90, '#8fae9c', 'đồi dâu', .0035, '#c4cfa6', 640)
        fill(g, R(-500, 600, 2920, 300), ['#c5cc8a', '#a9b064'])
        rnd = g.rng('ruộng')
        for i in range(9):
            y = 604 + i * i * 2.6
            g.line([(-500, y), (2420, y + rnd.uniform(-4, 4))], 1.6 + i * .5, '#7f8c48', .45)
        for x in range(-460, 2400, 210):
            E(g, x + rnd.uniform(-50, 50), 604, rnd.uniform(20, 60), rnd.uniform(10, 22), shade('#7a9654', rnd.uniform(-.2, .1)))

    def orchard(g):
        """Mười cây dâu, hai hàng lùi về phía xa bên trái."""
        fill(g, L([(-500, 910), (-500, 720), (300, 660), (1060, 660), (1120, 910)]), ['#b9a06a', '#9a7f4e'])
        for i in range(7):
            u = i / 6
            g.line([(lerp(-420, 420, u), 910), (lerp(420, 760, u), 664)], 9, '#7d6640', .4)
        spots = [(180 + i * 132 - r * 60, 700 + r * 96 - i * 6, (150, 232)[r]) for r in (0, 1) for i in range(5)]
        for i, (x, y, h) in enumerate(spots):
            if i >= 5:
                x = -150 + (i - 5) * 250
            E(g, x + h * .35, y + 5, h * .55, h * .06, '#4a3a24', .4)
            g.limb([(x, y + 6), (x + 4, y - h * .28), (x - 3, y - h * .44)], h * .12, h * .085, '#7a6248', outline=False)
            for k in (-.36, -.14, .12, .34):
                g.curve([(x, y - h * .40), (x + k * h * .5, y - h * .62), (x + k * h, y - h * .88)], h * .038, '#7a6248')
            foliage(g, x, y - h * .80, h * .50, h * .36, shade(LA, (.0, -.08, .06)[i % 3]), f'dâu niêm{i}', 90 if i > 4 else 46, h * .10)

    def house(g):
        """Nhà vách đất mái tranh, một cửa, dải niêm bắt chéo."""
        X0, X1 = 1130, 2060
        contact(g, 1560, 866, 500, 16, .4)
        w = R(X0, 560, X1 - X0, 308)
        fill(g, w, ['#c9a674', '#b08c5c', '#8a6a44'])
        tex(g, w, 'dat', 1.6, .3, 'Overlay')
        fill(g, R(X0, 828, X1 - X0, 40), ['#8f8472', '#6d6252'])
        for x in (X0 + 12, 1322, 1546, X1 - 12):
            timber(g, [(x, 548), (x, 868)], 22, c='#7a5a3c')
        dx = 1346
        fill(g, R(dx, 606, 178, 262), ['#2a1d1a', '#3a2a22'])
        if niem:
            planks_v(g, dx, dx + 178, 606, 868, 45, '#8a6644', 'cửa niêm')
        else:
            fill(g, L([(dx, 606), (dx + 46, 622), (dx + 46, 852), (dx, 868)]), ['#8a6644', '#5a4230'], (dx, 0), (dx + 46, 0))
            g.glow(dx + 110, 780, 110, '#ffb45e', .4)
        B(g, dx - 14, 592, 206, 17, '#6b4c34', k=.3)
        if niem:
            for a, d in (((dx - 8, 650), (dx + 186, 782)), ((dx + 186, 650), (dx - 8, 782))):
                g.line([a, d], 21, '#5a3a28', .35, blur=4)
                g.line([a, d], 18, '#f0e6cc', cap='butt')
                g.line([(a[0], a[1] - 5), (d[0], d[1] - 5)], 3, '#fffaf0', .7, cap='butt')
            for x, y in ((dx + 89, 716), (dx - 6, 652), (dx + 184, 652)):          # cục đất sét đóng dấu trơn
                E(g, x + 2, y + 3, 21, 18, '#2a1a18', .4)
                E(g, x, y, 20, 17, '#a5583a')
                E(g, x - 2, y - 2, 12, 10, '#c4754e')
        fill(g, R(1690, 640, 150, 104), ['#33261f', '#4a382c'])                    # cửa sổ song
        for k in range(6):
            timber(g, [(1702 + k * 25, 638), (1702 + k * 25, 746)], 9, c='#7a5a3c', grain=0)
        if niem:
            g.line([(1676, 654), (1856, 730)], 14, '#f0e6cc', cap='butt')
        thatch(g, [(1200, 330), (2130, 330), (2180, 574), (1070, 574)], '#c4a462', 'mái góa', 6, 90)
        B(g, 1190, 316, 960, 24, '#a5854c', r=10, k=.3)
        soft(g, L([(1090, 578), (2160, 578), (2160, 622), (1090, 612)]), '#2a1a18', .5, 9)
        for x, h in ((1240, 88), (1172, 62)):
            chum(g, x, 872, h, '#8a5e44', .95)

    def fence(g):
        phen(g, -500, 820, 786, 868, '#a6865a', 'rào trái', 44, 11)
        phen(g, 1080, 1180, 800, 868, '#a6865a', 'rào phải', 44, 11)
        for x in (836, 1076):
            timber(g, [(x, 876), (x, 716)], 17, c='#7a5c40')

    def yard(g):
        ground(g, 858, '#c4a26a', pebbles=60, a=.26)
        fill(g, S([(850, 862), (1080, 862), (1250, 960), (1500, 1100), (1700, 1420), (300, 1420), (560, 1080), (760, 960)]), [('#dcc08a', .7), ('#cfae76', .25)], blur=6)
        for x0, x1 in ((-480, 800), (1560, 2400)):
            grass(g, x0, x1, 872, 30, '#93a452', f'cỏ rào{x0}', 170, 2.8, 9)
        rnd = g.rng('bóng lá')
        for _ in range(70):                                                      # nắng lọt lá rắc trên đường
            E(g, rnd.uniform(-420, 760), rnd.uniform(886, 1060), rnd.uniform(14, 44), rnd.uniform(4, 10), '#5e4a2c', .22)
        fade_top(g, 856, 868)

    def dog(g):
        """Con chó nằm trước lối vào, vẫy đuôi, thở."""
        if not cho:
            return
        x, y, c = 1262, 904, '#b07e4c'
        q = 1.5 * math.sin(g.t * 2.2)
        contact(g, x, y, 78, 8, .4)
        w = 10 * math.sin(g.t * 6) * max(0., math.sin(g.t * .7))
        g.curve([(x + 58, y - 16), (x + 86, y - 26 - w), (x + 90, y - 48 - w)], 9, c)
        fill(g, S([(x - 46, y), (x - 40, y - 34 - q), (x + 10, y - 40 - q), (x + 58, y - 30), (x + 66, y - 4), (x + 40, y)]), [shade(c, .22), shade(c, -.3)])
        g.curve([(x + 40, y - 12), (x + 14, y - 4), (x - 4, y - 4)], 13, shade(c, -.08))
        g.curve([(x - 34, y - 14), (x - 62, y - 4), (x - 88, y - 4)], 13, c)
        E(g, x - 58, y - 44, 24, 19, c)
        fill(g, S([(x - 74, y - 48), (x - 98, y - 38), (x - 96, y - 28), (x - 70, y - 28)]), [shade(c, .2), shade(c, -.1)])
        E(g, x - 97, y - 37, 5, 4, '#2a1c18')
        E(g, x - 66, y - 48, 3, 3.4, '#1c1412')
        Q(g, [(x - 58, y - 60), (x - 46, y - 72 - w * .2), (x - 38, y - 48)], shade(c, -.35))

    def alive(g):
        for i in range(9):
            r = g.rng(f'lá rơi{i}')
            u = (g.t * .06 + r.random()) % 1.
            x, y = r.uniform(-100, 900) + 90 * u * gio + 18 * math.sin(g.t * 1.2 + i), lerp(560, 890, u)
            E(g, x, y, 7, 4, shade(LA, .1), math.sin(math.pi * u), rot=60 * math.sin(g.t * 1.5 + i))
        dog(g)

    def near(g):
        foliage(g, -120, 40, 420, 190, truoc(LA), 'tán gần', 150, 44)
        g.curve([(-480, -60), (-160, 40), (190, 130)], 26, truoc('#6d563e'))
        for x in (1880, 2010, 2140, 2270):
            g.line([(x, 1420), (x + 8, 900)], 44, truoc('#7a5c40'))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.26, far)
    b.layer(.80, orchard)
    b.layer(.92, house)
    b.layer(.96, fence)
    b.layer(1., yard)
    b.layer(1., alive, live=True)
    b.layer(1.6, near, blur=12)
    b.light(330 if chieu else 200, 300, 900, '#ffe0a0' if not chieu else '#ffb866', .28, depth=.2)


# ================================================================ HC-BG-045
@asset('HC-BG-045', 'Con đường đất dài từ bắc xuống nam', era='CQ', basis='truyện Mặc tử đi bộ mười ngày mười đêm từ Tề tới kinh đô Sở, thế kỷ V TCN: đường đất nện, ụ đất mốc dặm, ruộng kê, bến lội qua sông; địa hình khái quát', look='cq_som_mai')
def duong_dai(b, troi='som', nguoi=True, di=.35):
    """Đứng trên gò cao thấy cả con đường: núi, sông, đồng, uốn từ chân trời về sát chân gò. Mark: 'go' giữa mặt gò, 'trai', 'phai'.
    troi: 'som' | 'bao' (mây đen kéo từ phải) | 'dem'; nguoi: bóng người nhỏ đi trên đường, di 0..1 là chỗ xuất phát (0 sát chân trời, 1 chân gò)."""
    b.floor = 897
    b.mark('trai', 560)
    b.mark('go', 1000)
    b.mark('phai', 1440)
    dem, bao_ = troi == 'dem', troi == 'bao'
    T = (lambda c: mix(c, '#1a294f', .70)) if dem else (lambda c: mix(c, '#4f5a66', .38)) if bao_ else (lambda c: c)
    HZ = 372
    P = Persp(1010, HZ, 1010)

    def road(s):
        """Tim đường ở độ sâu s: uốn mạnh dần khi tới gần."""
        z = 1 / s
        return 330 * math.sin(z * .52 + 1.1) * (1 + z * .10) - 190 * math.sin(z * .21 + .3)

    def sky(g):
        q = dict(som=['#6f97b8', '#c4cfc8', '#ffdfa6', '#ffc47a'], bao=['#2f3a48', '#4d5a66', '#8c8f88', '#d9b27a'], dem=['#0f1732', '#1b2a52', '#38507e', '#5a7098'])[troi]
        g.vgrad(-500, -300, 2920, 700, q)
        if dem:
            stars(g, -500, 2420, -280, 340, 280, a=1.)
            may_dai(g, -500, -260, 2920, 420, '#8fa4d8', .32, 1.8, 3.6)
            trang(g, 560, 90, 30, khuyet=.35)
        elif bao_:
            may_dai(g, -500, -300, 2920, 560, '#1f2832', 1., 2.2, 2.4)
            for x, y, w, h in ((1700, 40, 460, 120), (1250, -20, 360, 90), (2050, 180, 380, 90), (860, 40, 260, 60)):
                may_dun(g, x, y, w, h, '#59646e', '#222a34', 'bão', 1., 22)
        else:
            may_dai(g, -500, -60, 2920, 400, '#fff2dc', .6, 2.2, 4.)
            mat_troi(g, 1500, 318, 46, '#fff0c0', '#ffb866', .8, 13)

    def mountains(g):
        p = nui(g, 330, 210, T('#7d93ae'), 'núi bắc', .0042, T('#d9cdb4'), 420, gai=.75, vien=T('#fff0cc'))
        suon(g, p, T('#566f92'), T('#e8d8b8'), 'sườn bắc', 150, .55)
        p = nui(g, 366, 96, T('#7f9a94'), 'núi gần', .0066, T('#c4c8a6'), 420, gai=.4)

    def plain(g):
        """Đồng bằng theo phối cảnh: thửa ruộng, sông vắt ngang, đường uốn."""
        base = R(-500, HZ, 2920, 700)
        fill(g, base, [T('#dccfa0'), T('#bfae6c'), T('#93884e')], stops=[0, .35, 1])
        rnd = g.rng('thửa')
        dep = P.depth(.045, 1.3, 26)
        for i, (s1, s0) in enumerate(zip(dep, dep[1:])):
            X = -1560 / s1
            while X < 1460 / s1:
                w = rnd.uniform(240, 620)
                t = T(rnd.choice(('#c9a850', '#a8ad5c', '#8a9a50', '#b59258', '#d2bd74', '#7f8f4a')))
                q = [P(X, 0, s0), P(X + w, 0, s0), P(X + w, 0, s1), P(X, 0, s1)]
                if q[3][0] < 2460 and q[2][0] > -540:
                    fill(g, L(q), [mix(t, T('#e8d8ae'), .5 * clamp(1 - s0 * 3)), t], a=.85)
                    m = 5
                    for k in range(1, m):
                        g.line([(lerp(q[0][0], q[1][0], k / m), q[0][1]), (lerp(q[3][0], q[2][0], k / m), q[2][1])], max(.8, 5 * s0), shade(t, -.3), .35)
                    g.line([q[3], q[2]], max(1, 7 * s0), shade(t, -.4), .5)
                X += w
        for i in range(210):                                                     # cây và xóm rải trên đồng
            s = 1 / rnd.uniform(1.6, 17)
            X = rnd.uniform(-1400, 1300) / s
            if abs(X - road(s)) < 210:
                continue
            x, y = P(X, 0, s)
            if i % 7 == 0:
                w = 170 * s
                B(g, x - w * .5, y - w * .4, w, w * .4, T('#c2a47a'))
                Q(g, [(x - w * .7, y - w * .36), (x - w * .3, y - w * .8), (x + w * .3, y - w * .8), (x + w * .7, y - w * .36)], T('#94794c'))
            else:
                E(g, x + 60 * s, y, 150 * s, 18 * s, T('#4a4a34'), .4)
                g.line([(x, y), (x, y - 110 * s)], 16 * s, T('#6b5540'))
                E(g, x, y - 170 * s, 96 * s, 100 * s, T(shade('#75884a', rnd.uniform(-.2, .15))))
                E(g, x + 26 * s * (1 if g.light.dx > 0 else -1), y - 196 * s, 62 * s, 58 * s, T('#a3aa5c'), .8)
        # sông vắt chéo
        up, dn = [], []
        for x in range(-520, 2461, 40):
            y = 452 + 20 * math.sin(x * .0036 + .6) + (x - 960) * .016
            w = 11 + 3 * math.sin(x * .01)
            up.append((x, y - w)), dn.append((x, y + w * 1.2))
        fill(g, L(up + dn[::-1]), [T('#f6ecd0') if not dem else '#9fb6ea', T('#a9c2c4') if not dem else '#5a74ac'], (0, 430), (0, 484))
        g.line(up, 2.4, T('#7d7a4e'), .7)
        # đường
        n = 90
        a_, b_ = [], []
        for i in range(n + 1):
            s = 1 / lerp(1 / .05, 1 / 1.25, i / n)
            w = 92 + 12 * math.sin(i * .7)
            a_.append(P(road(s) - w, 0, s)), b_.append(P(road(s) + w, 0, s))
        fill(g, L([(x - 5, y + 3) for x, y in a_] + [(x + 7, y + 4) for x, y in b_[::-1]]), [T('#7a6440'), T('#6d5636')], a=.7)
        fill(g, L(a_ + b_[::-1]), [T('#fff4d4'), T('#f4dba4'), T('#e0bd80')], (0, HZ), (0, 900))
        for k in (.32, .68):
            g.line([(lerp(p[0], q[0], k), lerp(p[1], q[1], k)) for p, q in zip(a_[40:], b_[40:])], 3.4, T('#a5844f'), .5)
        for i, s in enumerate((.075, .11, .16, .24, .36, .54, .8)):                # ụ đất mốc dặm có cây
            x, y = P(road(s) + 150 * (1 if i % 2 else -1), 0, s)
            fill(g, S([(x - 60 * s, y), (x - 30 * s, y - 62 * s), (x + 30 * s, y - 62 * s), (x + 60 * s, y)]), [T('#cfae74'), T('#8a6c42')])
            g.line([(x, y - 56 * s), (x, y - 170 * s)], 13 * s, T('#6b5540'))
            E(g, x, y - 200 * s, 70 * s, 60 * s, T('#6f8248'))
        if bao_:
            fill(g, base, [('#1c2430', .10), ('#1c2430', .34)])
        else:
            mist(g, 440, 26, T('#fff0d4'), .6, 'sương đồng', 9)

    def walker(g):
        if bao_:
            for x in (1380, 1640, 1900):                                          # màn mưa xa dưới mây
                g.c.drawPath(L([(x, 180), (x + 170, 180), (x + 60, 420), (x - 110, 420)]), g.paint('#5a6670', .30 + .05 * math.sin(g.t * .6 + x), 18))
        if not nguoi:
            return
        u = clamp(di + g.t * .0035)
        s = 1 / lerp(1 / .09, 1 / .95, u)
        x, y = P(road(s), 0, s)
        h, k = 300 * s, math.sin(g.t * 7)
        c = '#2c2624'
        E(g, x + h * (.5 if troi == 'som' else .1), y + 1, h * .5, h * .05, '#3a2e24', .45)
        for sg in (-1, 1):
            g.line([(x, y - h * .45), (x + sg * k * h * .13, y)], max(1.6, h * .075), c)
        g.line([(x, y - h * .42), (x - h * .02, y - h * .76)], max(2.6, h * .19), '#5e5040')
        E(g, x - h * .02, y - h * .88, h * .10, h * .11, '#a5805a')
        g.line([(x + h * .12, y - h * .72), (x + h * .20 + k * h * .04, y)], max(1.2, h * .035), '#6b5038')
        E(g, x - h * .02, y - h * .95, h * .15, h * .04, '#c2a163')

    def hill(g):
        """Mặt gò cỏ rạp có lối mòn."""
        top = [(x, 858 + 16 * math.sin(x * .0021 + 2.2) + 4 * math.sin(x * .02)) for x in range(-500, 2421, 30)]
        p = L(top + [(2420, 1400), (-500, 1400)])
        fill(g, p, [T('#a99a56'), T('#8f8148'), T('#6d6238')], (0, 850), (0, 1300))
        tex(g, p, 'dat', 1.7, .34, 'Overlay', sx=2.4)
        fill(g, S([(700, 880), (1300, 878), (1660, 950), (1900, 1100), (2000, 1420), (100, 1420), (300, 1080), (460, 950)]), [(T('#d2b478'), .85), (T('#b59660'), .5)], blur=10)
        for x, y, r in ((300, 900, 46), (356, 912, 26), (1660, 906, 38), (1716, 916, 22)):
            contact(g, x, y, r * 1.2, 6, .4)
            fill(g, S([(x - r, y), (x - r * .7, y - r * .7), (x + r * .2, y - r * .86), (x + r * .9, y - r * .4), (x + r, y)]), [T('#c4bca6'), T('#6f6a60')])
        for x0, x1, n in ((-480, 640, 260), (1340, 2400, 260), (640, 1340, 70)):
            grass(g, x0, x1, 872, 46 if n > 100 else 20, T('#b3a75c'), f'cỏ gò{x0}', n, 2.8, 20 if bao_ else 10)

    def near(g):
        for x in (-160, 2040):
            grass(g, x - 200, x + 200, 1420, 560, truoc(T('#9a8f50')), f'cỏ cận{x}', 34, 12, 70)

    b.layer(.04, dan_kho(sky), live=True)
    b.layer(.12, mountains)
    b.layer(.42, plain)
    b.layer(.425, walker, live=True)
    b.layer(1., hill)
    b.layer(1.6, near, blur=11)
    if troi == 'som':
        b.light(1500, 330, 900, '#ffd896', .36, depth=.05)


# ================================================================ HC-BG-046
@asset('HC-BG-046', 'Chân tường thành Tây Đô đang xây, khối đá lớn', era='MED', basis='thành Tây Đô ở An Tôn, Thanh Hóa, xây năm 1397: tường ốp khối đá vôi đẽo rất lớn xếp không vữa, cửa vòm cuốn đá, đắp đất làm dốc kéo đá, con lăn và bi đá', look='med_lang_chieu')
def tuong_tay_do(b, troi='chieu', sap=False, nguoi=True):
    """Tường đá chạy hun hút từ mép trái về điểm tụ bên phải, cửa vòm đang dựng, dốc đất kéo đá ở xa, cây gạo bên phải. Mark: 'mong' sát chân tường, 'giua', 'gao' dưới gốc gạo cạnh phiến đá.
    troi: 'chieu' | 'dem' | 'suong'; sap=True: đoạn tường xa đã đổ thành đống khối; nguoi=False: không có thợ."""
    b.floor = 896
    b.mark('mong', 520)
    b.mark('giua', 980)
    b.mark('gao', 1500)
    dem = troi == 'dem'
    DA = '#b9ad97'
    VX, VY, X0 = 1650, 640, 2150

    def W(z, v):
        """Điểm trên mặt tường: z độ sâu (1 gần), v cao 0..1."""
        return VX - X0 / z, VY + lerp(262, -1010, v) / z

    def sky(g):
        q = dict(chieu=['#6f9fc0', '#c9d0be', '#ffdfa0', '#ffbf6c'], dem=['#101935', '#1f2f5a', '#3f5488'], suong=['#a9b7ba', '#c9cfc6', '#eae0c4'])[troi]
        g.vgrad(-500, -300, 2920, 1000, q)
        if dem:
            stars(g, 300, 2420, -280, 480, 170, a=1.)
            trang(g, 1390, 170, 34)
        else:
            may_dun(g, 1180, 130, 260, 46, '#fff2d8', '#c0a9a4', 'tây')
            may_dun(g, 1700, 60, 220, 36, '#fff2d8', '#c0a9a4', 'đô')
            mat_troi(g, 1860, 430, 56, a=.7 if troi == 'chieu' else .4)

    def far(g):
        """Núi đá vôi, ruộng, lũy tre."""
        for x, w, h in ((1120, 260, 170), (1340, 200, 230), (1560, 300, 190), (1830, 240, 270), (2100, 320, 200)):
            nui_voi(g, x, 630, w, h, '#93a5a4', f'núi{x}', '#7f9a7c', .95)
        fill(g, R(-500, 626, 2920, 260), ['#c9bd7a', '#b09a5c'])
        for i in range(7):
            g.line([(900, 640 + i * i * 4), (2420, 636 + i * i * 4.6)], 2 + i * .5, '#8a8a4a', .5)
        for x in (1290, 1420, 1700, 1980, 2160):
            tre(g, x, 652, 100, '#7f9450', f'lũy{x}', 9, rong=.3)
        if dem:
            nhuom(g)

    def wall(g):
        rows = [0, .175, .34, .49, .62, .74, .85, .95]
        zz = 9.
        cap = (lambda z: .95 if z < 3.1 else .74 if z < 3.9 else .49 if z < 4.8 else .34) if not sap else (lambda z: .95 if z < 2.75 else .34 if z < 3.0 else 0.)
        rnd = g.rng('khối đá')
        GA, GB, GH = 1.62, 2.22, .60                                              # cửa vòm
        nen = [W(1, 0), W(zz, 0)]
        for z in np.arange(zz, .95, -.05):                                       # lõi tối sau mạch đá
            nen.append(W(z, max(0., cap(z) - .012)))
        fill(g, L(nen), [shade(DA, -.55)] * 2)
        for r in range(len(rows) - 1):
            z = 1. - rnd.uniform(0, .3)
            while z < zz:
                z2 = z + rnd.uniform(.20, .40) * (1 + .12 * z)
                m = (z + z2) / 2
                if rows[r + 1] <= cap(m) + .01:
                    v0, v1 = rows[r], rows[r + 1]
                    e = .0035
                    q = [W(z + .008, v0 + e), W(z2 - .008, v0 + e), W(z2 - .008, v1 - e), W(z + .008, v1 - e)]
                    t = mix(shade(DA, rnd.uniform(-.14, .14)), '#e8cf9c', clamp((m - 1) * .10))
                    p = L(q)
                    fill(g, p, [shade(t, .16), shade(t, -.10)], q[3], q[0])
                    if z < 3.4:
                        tex(g, p, 'min', 1.6, .30, 'Overlay')
                        if rnd.random() < .5:                                    # vết đục, rêu
                            x, y = W(lerp(z, z2, rnd.uniform(.2, .8)), lerp(v0, v1, rnd.uniform(.2, .7)))
                            for k in range(4):
                                g.line([(x + k * 11 / m, y), (x + (k * 11 + 9) / m, y + 26 / m)], 2.6 / m, shade(t, -.3), .5)
                    g.line([q[3], q[2]], max(1, 5 / m), shade(t, .42), .7)
                    g.line([q[1], q[2]], max(1, 5 / m), shade(t, -.5), .6)
                z = z2
        # cửa vòm: hốc tối, vòm đá nêm, khung gỗ đỡ
        def arc(dz, dv, n=17):
            z0, z1 = GA - dz, GB + dz
            pts = [W(z0, 0)]
            for i in range(n + 1):
                a = math.pi * i / n
                w = 1 / lerp(1 / z0, 1 / z1, .5 - .5 * math.cos(a))
                pts.append(W(w, (GH - .30) + (.30 + dv) * math.sin(a)))
            return pts + [W(z1, 0)]
        ou, inn = arc(.13, .10), arc(0, 0)
        fill(g, L(ou), [shade(DA, .10), shade(DA, -.12)])
        for i, (a, c) in enumerate(zip(ou, inn)):
            g.line([a, c], 3, shade(DA, -.5), .8)
        g.line(ou, 4, shade(DA, .4), .6)
        fill(g, L(inn), ['#5b4a42', '#2f2526'], inn[-1], inn[0])
        far_ = [(lerp(x, 566, .42), lerp(y, 690, .28)) for x, y in inn]
        fill(g, L(far_), ['#ffe7b0', '#d9b878'] if not dem else ['#5a72a8', '#33477a'])
        for k in (.18, .5, .82):                                                 # cột chống khung vòm
            a = inn[int(1 + k * 17)]
            timber(g, [(a[0], a[1] + 6), (a[0], lerp(inn[0][1], inn[-1][1], k))], 11, c='#7a5c3c')
        timber(g, [(lerp(inn[2][0], inn[-3][0], 0), 470), (inn[-3][0], 508)], 11, c='#7a5c3c')
        if sap:                                                                  # đống khối đổ
            for i in range(26):
                z = rnd.uniform(2.9, 6.5)
                x, y = W(z, 0)
                x += rnd.uniform(-20, 190) / z * 2.2
                s = rnd.uniform(120, 260) / z
                with g.at(x, y + rnd.uniform(0, 60) / z - rnd.uniform(0, 1.) * 210 / z, rot=rnd.uniform(-32, 32)):
                    khoi_tru(g, -s / 2, s * .3, s, s * .62, shade(DA, rnd.uniform(-.1, .15)), s * .22, s * .14)
        # giàn tre áp tường
        for z in (2.55, 2.85, 3.15):
            timber(g, [W(z, -.02), W(z, 1.04 if z < 3 else .9)], 20 / z, c='#b59a5c', grain=0)
        for v in (.30, .56, .82):
            timber(g, [W(2.45, v), W(3.25, v)], 16 / 2.8, c='#b59a5c', grain=0)
            Q(g, [W(2.45, v), W(3.25, v), (W(3.25, v)[0] + 14, W(3.25, v)[1] + 8), (W(2.45, v)[0] + 20, W(2.45, v)[1] + 12)], '#9a7c48')
        soft(g, L([W(1, .03), W(zz, .03), W(zz, -.05), W(1, -.08)]), '#2a1c18', .45, 8)
        if dem:
            nhuom(g)
            for z in (2.4, 3.4):
                warm(g, *W(z, .15), 420 / z * 1.6, '#ffb45e', .75)

    def ramp(g):
        """Dốc đất đắp, khối đá trên con lăn, tốp người kéo dây."""
        p = S([(1080, 706), (1180, 596), (1262, 566), (1420, 640), (1640, 716), (2000, 776), (2000, 800), (1000, 800)]) if not sap else S([(1240, 720), (1400, 676), (1640, 716), (2000, 776), (2000, 800), (1000, 800)])
        fill(g, p, ['#c79e62', '#9a7544'])
        tex(g, p, 'dat', 1.2, .3, 'Overlay')
        if nguoi and not sap:
            for i in range(11):
                u = i / 10
                bong_nguoi(g, lerp(1290, 1400, u), lerp(584, 632, u), 62, dan(g, i), f'kéo{i}', viec='vac' if i % 2 else None, f=-1)
            g.line([(1290, 552), (1440, 610)], 3, '#6b5038')
            with g.at(1478, 640, rot=20):
                khoi_tru(g, -46, 0, 92, 54, '#d6c9ae', 18, 12)
                for k in (-30, 0, 30):
                    E(g, k, 6, 8, 7, '#6b5038')
            for i in range(9):
                bong_nguoi(g, 1530 + i * 46, 700 + i * 9, 72 + i * 2, dan(g, i + 3), f'đẩy{i}', viec=('ganh', None, 'cuoc')[i % 3], f=-1)
            for i in range(7):
                z = 2.5 + i * .5
                x, y = W(z, 0)
                bong_nguoi(g, x + 60, y + 16, 330 / z, dan(g, i), f'chân{i}', viec=('ganh', 'cuoc', 'vac')[i % 3])
        if dem:
            nhuom(g)

    def live(g):
        if not dem:
            drift(g, 730, 70, '#f0d6a0' if not sap else '#e9dcc0', .22 if not sap else .5, 6, 10.)
            bui(g, 500, 1700, 380, 840, 30, '#ffe9b8', .8, 2.4)
        else:
            for z in (2.4, 3.4):
                x, y = W(z, .15)
                tu_sang(lambda q, x=x, y=y, z=z: (flame(q, x, y, 70 / z), q.glow(x, y - 16, 330 / z, '#ffb45e', .5)))(g)
            drift(g, 740, 60, '#8a9cc4', .22, 6, 8.)

    def ground_(g):
        ground(g, 846, '#b8905a', pebbles=110, a=.32)
        rnd = g.rng('vệt đá')
        for y in (888, 934):                                                     # hai vệt lún do kéo đá
            g.curve([(-500, y + 60), (500, y + 10), (1300, y - 16), (2420, y - 26)], 20, '#8a6638', .34, blur=4)
        for _ in range(60):                                                      # mạt đá
            x, y = rnd.uniform(-400, 2350), rnd.uniform(880, 1070)
            Q(g, [(x, y), (x + rnd.uniform(6, 16), y - rnd.uniform(3, 8)), (x + rnd.uniform(14, 24), y + 2)], shade('#d9cfb8', rnd.uniform(-.2, .1)))
        grass(g, 1540, 2420, 866, 24, '#8f9450', 'cỏ gạo', 90, 2.6, 8)
        if dem:
            nhuom(g)
            warm(g, 760, 880, 460, '#ffb45e', .34, .4)
        fade_top(g, 842, 860)

    def things(g):
        """Khối đá chờ dựng bên trái, bi đá, con lăn; phiến đá và cây gạo bên phải."""
        contact(g, 170, 896, 270, 18, .5)
        khoi_tru(g, -120, 894, 440, 196, '#c2b69e', 70, 40)
        tex(g, R(-120, 698, 440, 196), 'min', 1.8, .32, 'Overlay')
        for i in range(8):                                                       # hàng lỗ nêm
            B(g, -84 + i * 50, 716, 20, 11, '#6d6252')
        for x, r in ((404, 24), (452, 19), (424, 15)):
            contact(g, x, 896, r, 5, .4)
            fill(g, O(x, 896 - r, r, r), ['#efe4cc', '#8f8268'], (x + r, 896 - 2 * r), (x - r, 896))
        for i in range(3):
            timber(g, [(1700 + i * 20, 908 - i * 17), (1990 + i * 16, 902 - i * 17)], 24, 22, c='#8a6844')
            E(g, 1700 + i * 20, 908 - i * 17, 10, 12, '#d0a872')
        # cây gạo
        bare_tree(g, 1780, 884, 700, 'gạo', '#7d6a58', w=58, spread=42, levels=5)
        rnd = g.rng('hoa gạo')
        for i in range(70):
            a, r = rnd.uniform(-2.9, -.25), rnd.uniform(150, 330)
            x, y = 1780 + 1.05 * r * math.cos(a), 470 + r * .95 * math.sin(a)
            E(g, x, y, rnd.uniform(6, 11), rnd.uniform(5, 9), shade('#d1452c', rnd.uniform(-.2, .25)))
        for i in range(16):
            E(g, rnd.uniform(1560, 2050), rnd.uniform(890, 950), 7, 4, '#b8402a')
        contact(g, 1610, 896, 84, 8, .4)
        khoi_tru(g, 1540, 894, 130, 30, '#c9bda4', 24, 16)                       # phiến đá lót cơm
        if dem:
            nhuom(g)
            warm(g, 760, 800, 560, '#ffb45e', .30)

    def near(g):
        fill(g, S([(-520, 1420), (-520, 900), (-330, 850), (-150, 960), (-60, 1420)]), [truoc('#a5987f'), truoc('#5e5446')])
        timber(g, [(2060, 1420), (2110, 620)], 46, 40, c=truoc('#a58c52'))
        timber(g, [(1900, 1060), (2420, 1010)], 36, c=truoc('#a58c52'))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.24, far)
    b.layer(.72, wall)
    b.layer(.76, ramp)
    b.layer(.78, live, live=True)
    b.layer(1., ground_)
    b.layer(1., things)
    b.layer(1.6, near, blur=11)
    if dem:
        b.light(760, 700, 520, '#ffb45e', .36, flicker=.14, depth=.78)
    else:
        b.light(1860, 440, 900, '#ffcf86', .34, depth=.1)


# ================================================================ HC-BG-047
@asset('HC-BG-047', 'Bờ ruộng đêm sương cạnh thành, đốm lửa xa', era='MED', basis='đồng lúa An Tôn, Thanh Hóa, năm 1397, theo chuyện ma trên công trường: trâu đá canh bờ ruộng, tường thành dở dang phía xa, sương ngang gối; đốm lửa xanh là trò của dân làng', look='cq_dem_vay')
def ruong_ma(b, lua=5, suong=1., mua=False):
    """Bờ ruộng cong chạy vào sâu giữa các thửa nước soi trăng, trâu đá nằm bên phải. Mark: 'bo' trên bờ bên trái, 'giua', 'trau' ngay sau lưng trâu đá.
    lua: số đốm lửa xanh trôi (0–9); suong 0..1.5: độ dày sương; mua=True: đêm mưa, không trăng."""
    b.floor = 896
    b.mark('bo', 520)
    b.mark('giua', 960)
    b.mark('trau', 1420)

    def sky(g):
        g.vgrad(-500, -300, 2920, 900, ['#0e1734', '#1c2c56', '#3b5286', '#5d74a4'] if not mua else ['#111828', '#222d42', '#3a4a62'])
        if mua:
            may_dai(g, -500, -300, 2920, 800, '#0a101e', .8, 2.4, 2.4)
        else:
            stars(g, -500, 2420, -280, 430, 230, a=1.)
            trang(g, 660, 210, 46)
            may_dai(g, -500, 230, 2920, 260, '#9fb4e0', .34, 2.0, 4.)

    def far(g):
        """Núi đá vôi mờ, tường thành răng cưa còn dở, lũy tre."""
        for x, w, h in ((-160, 320, 200), (120, 220, 260), (1540, 300, 220), (1800, 240, 170), (2100, 340, 240)):
            nui_voi(g, x, 560, w, h, '#4a5f8c', f'voi{x}', '#3b507a')
        q = [(300, 566), (300, 486), (520, 486), (520, 470), (760, 470), (760, 452), (900, 452), (900, 470), (1010, 470), (1010, 500), (1090, 500), (1090, 530), (1180, 530), (1180, 566)]
        fill(g, L(q), ['#3a4a74', '#2c3a62'])
        for y in (490, 512, 534, 552):
            g.line([(306, y), (1176, y)], 1.6, '#1e2a4e', .7)
        rnd = g.rng('mạch')
        for _ in range(70):
            x, y = rnd.uniform(306, 1170), rnd.choice((474, 492, 514, 536))
            g.line([(x, y), (x, y + 18)], 1.6, '#1e2a4e', .7)
        for x in (420, 846):
            g.glow(x, 470, 54, '#ffb45e', .9)
            E(g, x, 470, 4, 6, '#ffe2a0')
        for x in (1240, 1330, 1450, 1950):
            tre(g, x, 574, 120, '#2f4468', f'lũy{x}', 10, rong=.34)

    def paddies(g):
        """Thửa ruộng nước theo phối cảnh, bờ cong; mặt nước bắt trăng."""
        fill(g, R(-500, 560, 2920, 340), ['#6f88b8' if not mua else '#4a5c78', '#3a507e', '#22335a'])
        P = Persp(980, 556, 896)
        rnd = g.rng('mạ')
        for sg in (-1, 1):
            for i in range(14):                                                  # luống mạ non thành hàng
                X = sg * (130 + i * 78)
                for j in range(44):
                    s = 1 / lerp(1.12, 9, (j / 43) ** 1.6)
                    x, y = P(X + 10 * math.sin(j * .8), 0, s)
                    if -480 < x < 2400:
                        for k in (-1, 0, 1):
                            g.line([(x, y), (x + k * 9 * s, y - 28 * s)], max(1, 3.4 * s), '#7f9a86', .75)
        for y, k in ((572, 1.), (592, 1.6), (628, 2.8), (690, 5.)):               # bờ ngang
            g.curve([(-500, y + 3 * k), (400, y - k), (1200, y + 2 * k), (2420, y - k)], 3 * k, '#1f2c44')
            g.curve([(-500, y + 1.6 * k), (400, y - 2.4 * k), (1200, y + .6 * k), (2420, y - 2.4 * k)], .8 * k, '#7f93b4', .5)
        if not mua:
            for i in range(20):                                                  # vệt trăng
                y = 566 + i * 11
                E(g, 690 + 9 * math.sin(i * 1.9), y, 20 + i * 3.2, 1.6 + i * .14, '#eaf0ff', .55)
        a, z = [], []
        for i in range(30):                                                      # bờ ruộng lớn uốn vào sâu
            s = 1 / lerp(1.0, 11, (i / 29) ** 1.5)
            c = 60 * math.sin(i * .28) / s * .55
            a.append(P(c - 62, 0, s)), z.append(P(c + 62, 0, s))
        fill(g, L([(x - 6, y + 12) for x, y in a] + z[::-1]), ['#1c2840', '#182238'])
        fill(g, L(a + z[::-1]), ['#6d7a86', '#4d5a62', '#39434a'])

    def wisps(g):
        def one(q):
            for i in range(lua):
                r = g.rng(f'đốm{i}')
                x = lerp(520, 1500, (i + .5) / max(1, lua)) + r.uniform(-60, 60) + 46 * math.sin(g.t * .32 + i * 2.1)
                y = r.uniform(566, 624) + 9 * math.sin(g.t * .9 + i)
                s = r.uniform(.75, 1.2) * (1 + .12 * math.sin(g.t * 7 + i * 3))
                q.glow(x, y, 92 * s, '#7fe8ff', .55)
                q.glow(x, y, 34 * s, '#d8ffff', .9)
                fill(q, S([(x, y - 20 * s), (x + 8 * s, y - 2 * s), (x + 5 * s, y + 8 * s), (x - 5 * s, y + 8 * s), (x - 8 * s, y - 2 * s)]), ['#c8fbff', '#ffffff'])
                E(q, x, y + 70, 30 * s, 4, '#9feeff', .35)
        tu_sang(one)(g)

    def low_mist(g):
        for y, h, a in ((612, 20, .5), (700, 40, .55), (806, 56, .6)):
            mist(g, y, h, '#b9cdf0' if not mua else '#7d8ca4', min(1., a * suong), f'sương nền{y}', 11)

    def fog(g):
        for y, h, v in ((640, 40, 7.), (720, 52, -6.)):
            drift(g, y, h, '#b9cdf0' if not mua else '#7d8ca4', min(1., .62 * suong), 8, v, f'sương{y}', 520)
        if mua:
            hat_mua(g, 120, a=.26, dai=40, w=1.4)

    def dyke(g):
        ground(g, 856, '#5c5a4c', pebbles=50, a=.36)
        fill(g, S([(520, 862), (1330, 862), (1700, 960), (2000, 1420), (-60, 1420), (180, 960)]), [('#b0a68a', .55), ('#8a8068', .2)], blur=10)
        for x0, x1 in ((-480, 420), (1500, 2400), (420, 1500)):
            grass(g, x0, x1, 870, 50 if x0 != 420 else 18, '#7a8a66', f'cỏ bờ{x0}', 200 if x0 != 420 else 90, 3, 14)
        nhuom(g, '#2a3f7a', .26)
        fade_top(g, 852, 868)

    def buffalo(g):
        """Trâu đá nằm, sừng cong ôm đầu, rêu; đứng nấp sau lưng được."""
        c, x, y = '#a9aca2', 1500, 896
        contact(g, x + 40, y, 250, 18, .5)
        fill(g, R(x - 210, y - 26, 500, 28, 6), ['#8d8f86', '#5a5c58'])
        p = S([(x + 280, y - 24), (x + 290, y - 90), (x + 250, y - 150), (x + 150, y - 178), (x + 30, y - 186), (x - 50, y - 170), (x - 96, y - 120), (x - 90, y - 24)])
        fill(g, p, [shade(c, .28), c, shade(c, -.38)], (x - 60, y - 190), (x + 120, y))
        tex(g, p, 'min', 1.2, .4, 'Overlay')
        for a in ([(x + 210, y - 90), (x + 150, y - 40), (x + 40, y - 30)], [(x - 30, y - 74), (x - 80, y - 36), (x - 150, y - 32)]):
            g.curve(a, 34, shade(c, -.10))
            g.curve([(q[0], q[1] - 9) for q in a], 6, shade(c, .22), .7)
        h = S([(x - 50, y - 176), (x - 110, y - 196), (x - 160, y - 178), (x - 214, y - 104), (x - 206, y - 78), (x - 164, y - 76), (x - 96, y - 100), (x - 50, y - 124)])
        fill(g, h, [shade(c, .32), shade(c, -.26)])
        tex(g, h, 'min', 1.2, .35, 'Overlay')
        for k, w in ((0, 1.), (14, .8)):                                          # sừng cuộn về sau
            g.limb([(x - 112 + k, y - 186), (x - 96 + k, y - 236), (x - 20 + k, y - 246), (x + 26 + k, y - 214)], 24 * w, 7, shade(c, .10 - k * .02), outline=False)
        E(g, x - 158, y - 146, 9, 7, '#4a4e52')
        E(g, x - 156, y - 149, 4, 2.4, '#dfe6ea', .8)
        E(g, x - 208, y - 92, 5, 4, '#4a4e52')
        E(g, x - 76, y - 158, 20, 11, shade(c, -.2), rot=24)
        rnd = g.rng('rêu')
        for _ in range(26):
            soft(g, O(x + rnd.uniform(-80, 270), y - rnd.uniform(130, 184), rnd.uniform(10, 34), rnd.uniform(5, 11)), '#6f8a5c', .5, 5)
        nhuom(g, '#2a3f7a', .20)
        g.curve([(x + 20, y - 185), (x - 40, y - 172), (x - 108, y - 198), (x - 160, y - 178), (x - 212, y - 108)], 4, '#dbe8ff', .75)

    def rain(g):
        hat_mua(g, 130, a=.40)

    def near(g):
        for x, h in ((-180, 620), (150, 380), (2070, 560)):
            grass(g, x - 190, x + 190, 1420, h + 60, truoc('#37486a'), f'lau{x}', 30, 13, 70)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.20, dan_kho(far, y1=900), live=True)
    b.layer(.62, dan_kho(paddies, y1=1000), live=True)
    b.layer(.64, dan_kho(low_mist, y1=1000), live=True)
    b.layer(.645, wisps, live=True)
    b.layer(.66, fog, live=True)
    b.layer(1., dyke)
    b.layer(1., buffalo)
    if mua:
        b.layer(1.02, rain, live=True)
    b.layer(1.6, near, blur=11)
    b.light(660, 260, 900, '#a8c0f4', .26, depth=.1)


# ================================================================ HC-BG-048
@asset('HC-BG-048', 'Mỏ đá núi An Tôn, vách xẻ bậc và khối chờ kéo', era='MED', basis='mỏ đá vôi núi An Tôn cách thành Tây Đô chừng hai cây số, 1397: vách xẻ thành bậc, hàng lỗ nêm, khối đẽo dở, con lăn và bi đá', look='cq_ngay_gio')
def mo_da(b, troi='sang', nguoi=True):
    """Đứng trong lòng mỏ, vách đá cao kín bên phải xẻ bậc thang, bên trái mở ra dãy núi đá vôi. Mark: 'khoi' trước khối đá dở, 'giua', 'vach' chân vách có hàng lỗ nêm.
    troi: 'sang' | 'chieu' | 'dem'; nguoi=False: mỏ nghỉ."""
    b.floor = 896
    b.mark('khoi', 500)
    b.mark('giua', 960)
    b.mark('vach', 1460)
    dem, chieu = troi == 'dem', troi == 'chieu'
    CU, MOI = '#7f8a8a', '#d9cdb2'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#4f97c6', '#9fcadb', '#eaf0dc'] if troi == 'sang' else ['#6d87b4', '#e6bd92', '#ffc27a'] if chieu else ['#101a38', '#20315e', '#4a6096'])
        if dem:
            stars(g, -500, 1300, -280, 480, 160, a=1.)
        else:
            may_dun(g, 260, 130, 300, 60, key='mỏ')
            may_dun(g, 640, 240, 200, 36, key='mỏ2')

    def far(g):
        for x, w, h, c in ((-260, 360, 330, '#8fa9b0'), (60, 260, 260, '#9ab2b6'), (330, 320, 400, '#86a2a8'), (620, 240, 270, '#9ab2b6'), (820, 260, 330, '#8fa9b0')):
            nui_voi(g, x, 700, w, h, c, f'antôn{x}', '#7a9c74')
        fill(g, R(-500, 690, 2920, 200), ['#a9ae72', '#b8a26a'])
        for x in range(-460, 900, 120):
            E(g, x, 700, 60, 18, shade('#7a9456', .1 * math.sin(x)))
        fill(g, S([(470, 700), (540, 700), (620, 780), (900, 890), (420, 890), (520, 780)]), ['#dcc79a', '#cdb283'])      # đường kéo đá về thành
        if dem:
            nhuom(g)

    def cliff(g):
        """Vách: đỉnh phong hóa tối, dưới là mặt đá mới xẻ thành bậc lớn."""
        top = [(2420, -220), (2100, -190), (1840, -110), (1640, -150), (1450, -60), (1290, -90), (1150, 40), (1060, 30), (980, 190), (930, 360), (900, 560), (860, 870)]
        p = L(top + [(2420, 870)])
        fill(g, p, [shade(CU, .12), CU, shade(CU, -.15)], (900, -200), (1500, 870))
        tex(g, p, 'min', 2.4, .22, 'Overlay')
        rnd = g.rng('đá phong')
        with g.clip(p):
            for _ in range(80):                                                  # khe nứt dọc
                x, y = rnd.uniform(900, 2400), rnd.uniform(-220, 420)
                g.curve([(x, y), (x + rnd.uniform(-18, 18), y + 80), (x + rnd.uniform(-30, 10), y + rnd.uniform(130, 230))], rnd.uniform(2, 9), shade(CU, rnd.choice((-.45, -.3, .3))), .5)
        for i in range(24):                                                      # cây bụi trên đỉnh, dây leo
            t = rnd.uniform(0, 10)
            a, d = top[int(t)], top[int(t) + 1]
            x, y = lerp(a[0], d[0], t % 1), lerp(a[1], d[1], t % 1)
            if y < 330:
                foliage(g, x, y - 6, rnd.uniform(34, 74), rnd.uniform(20, 38), '#6f9150', f'bụi đá{i}', 36, 13)
        # các bậc xẻ: mỗi bậc một mặt đứng sáng và một mặt nằm
        bac = [(1010, 1330, 330, 470), (1090, 1560, 470, 610), (1180, 2420, 610, 735), (1000, 2420, 735, 868), (1330, 1760, 190, 470), (1760, 2420, 300, 610)]
        for j, (x0, x1, y0, y1) in enumerate(bac):
            t = shade(MOI, (.06, -.05, .02, -.08, .0, -.12)[j])
            fill(g, L([(x0, y0), (x1, y0 - 12), (x1, y1), (x0, y1)]), [shade(t, .10), t, shade(t, -.14)], (x0, y0), (x1, y1))
            tex(g, L([(x0, y0), (x1, y0 - 12), (x1, y1), (x0, y1)]), 'min', 2., .34, 'Overlay')
            fill(g, L([(x0 - 16, y0 + 5), (x1 + 6, y0 - 9), (x1, y0 - 24), (x0 + 16, y0 - 12)]), [shade(t, .34), shade(t, .18)])
            fill(g, L([(x0, y0), (x0 - 24, y0 + 14), (x0 - 24, y1), (x0, y1)]), [shade(t, .24), shade(t, .06)])
            with g.clip(R(x0, y0 - 12, x1 - x0, y1 - y0 + 12)):
                for x in range(int(x0) + 14, int(x1), 26):                        # vệt đục song song
                    k = rnd.uniform(0, 1)
                    g.line([(x, y0 + 10 + k * 20), (x - 14, y1 - 8 - k * 26)], 2.6, shade(t, -.26), .45)
                x = x0
                while x < x1:
                    x += rnd.uniform(130, 260)
                    g.line([(x, y0 - 12), (x + rnd.uniform(-5, 5), y1)], 4.5, shade(t, -.48), .6)
        for i in range(15):                                                      # hàng lỗ nêm: điểm hút mắt
            x = 1200 + i * 46
            B(g, x, 626, 24, 15, '#4f463c', r=2)
            B(g, x + 5, 612, 13, 20, '#9a7448', r=2)
        if nguoi:
            for i, (x, y, h) in enumerate(((1120, 736, 92), (1255, 736, 90), (1420, 612, 78), (1500, 612, 76), (1690, 736, 92), (1160, 470, 64), (1270, 470, 62), (1420, 190, 48), (1880, 612, 80))):
                bong_nguoi(g, x, y, h, dan(g, i), f'thợ{i}', viec=('cuoc', None, 'cuoc', 'vac')[i % 4], f=1 if i % 2 else -1)
        for x, y0, y1 in ((1356, 470, 196), (1600, 735, 470)):                      # thang tre
            for k in (0, 26):
                timber(g, [(x + k, y0), (x + 20 + k, y1 - 20)], 6, c='#b89a5a', grain=0)
            for i in range(int((y0 - y1) / 24)):
                yy = y0 - 10 - i * 24
                u = (y0 - yy) / (y0 - y1 + 20)
                g.line([(x + 20 * u, yy), (x + 26 + 20 * u, yy)], 4, '#a5854a')
        soft(g, R(840, 850, 1600, 30), '#2a1f1c', .4, 9)
        if dem:
            nhuom(g)
            warm(g, 1300, 760, 520, '#ffb45e', .6)

    def dust(g):
        if not dem:
            shaft(g, [(300, -200), (760, -200), (1500, 880), (1000, 880)], '#fff2cc', .16, 30)
            bui(g, 850, 1800, 380, 860, 40, '#fff4d8', .8, 2.4)
            smoke(g, 1270, 610, 150, 40, '#efe6d0', .22, 5, .10, 'bụi đục', 60)
        else:
            tu_sang(lambda q: (ngon_lua(q, 1300, 850, 50), q.glow(1300, 820, 240, '#ffb45e', .5)))(g)

    def floor(g):
        ground(g, 848, '#c9b890', pebbles=160, a=.32)
        rnd = g.rng('dăm đá')
        for i in range(120):
            x, y = rnd.uniform(-450, 2380), 862 + rnd.random() ** 1.5 * 220
            s = rnd.uniform(6, 18) * (y - 700) / 200
            t = shade('#dcd1b8', rnd.uniform(-.28, .1))
            Q(g, [(x, y), (x + s * .5, y - s * .55), (x + s * 1.3, y - s * .3), (x + s * 1.5, y)], t)
        if dem:
            nhuom(g)
            warm(g, 1300, 880, 520, '#ffb45e', .5, .4)
        fade_top(g, 844, 860)

    def blocks(g):
        """Khối đẽo dở bên trái đặt trên con lăn và bi đá, giỏ đục, vò nước."""
        contact(g, 170, 902, 270, 16, .5)
        for x in (-60, 60, 180, 300):
            fill(g, O(x, 888, 17, 15), ['#efe6d2', '#8c8270'], (x - 14, 872), (x + 12, 902))
        khoi_tru(g, -130, 874, 470, 236, MOI, 74, 46, -1)
        p = R(-130, 638, 470, 236)
        tex(g, p, 'min', 2., .36, 'Overlay')
        rnd = g.rng('đục')
        for _ in range(60):
            x, y = rnd.uniform(-120, 320), rnd.uniform(650, 850)
            g.line([(x, y), (x - 8, y + 18)], 3, shade(MOI, -.3), .5)
        for i in range(9):
            B(g, -104 + i * 48, 654, 22, 12, '#5a5044', r=2)
        for i, x in enumerate((1650, 1702, 1748)):
            contact(g, x, 896, 24, 5, .4)
            fill(g, O(x, 876 - (i == 1) * 2, 22, 21), ['#f1e8d4', '#958a76'], (x - 14, 860), (x + 14, 896))
        sot(g, 1866, 898, 116, 68, day='#8a8f90')
        for i in range(4):
            g.line([(1836 + i * 22, 838), (1828 + i * 26, 790 - i % 2 * 12)], 8, '#6d7278')
        chum(g, 1990, 896, 96, '#8f6a4a', .95)
        if dem:
            nhuom(g)
            warm(g, 1300, 840, 640, '#ffb45e', .4)

    def near(g):
        fill(g, L([(-520, 1420), (-520, 960), (-260, 930), (-90, 1420)]), [truoc('#c9bfa6'), truoc('#7d7463')])
        foliage(g, 2060, 40, 260, 180, truoc('#5f8048'), 'cây mỏ', 90, 40)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.24, far)
    b.layer(.80, cliff)
    b.layer(.82, dust, live=True)
    b.layer(1., floor)
    b.layer(1., blocks)
    b.layer(1.6, near, blur=12)
    if dem:
        b.light(1300, 820, 520, '#ffb45e', .4, flicker=.16, depth=.82)
    else:
        b.light(420, -60, 1000, '#fff0c8', .30, depth=.1)


# ================================================================ HC-BG-049
@asset('HC-BG-049', 'Sân nhuộm chàm Thăng Long, dây phơi và chum', era='MED', basis='nhà nhuộm vải ở kinh thành Thăng Long thời Trần, tháng Chạp 1257 đến Tết 1258: chum nước chàm chôn lưng, giàn phơi tre, hiên lợp ngói mũi, sân lát gạch, cây cau và chuối', look='med_lang_chieu')
def nha_nhuom(b, troi='chieu', gio=1., vai=6, mam=True, giao=False):
    """Sân trong nhìn ngang, vải chàm dài phơi trên giàn cao từ nhạt tới sẫm, chum nhuộm bên trái, hiên bên phải có mâm. Mark: 'chum' cạnh chum, 'giua' dưới dây phơi, 'hien' trước hiên.
    troi: 'chieu' | 'dem' | 'sang'; gio: độ bay; vai: số tấm (0–7); mam: mâm năm bát trên hiên; giao=True: bó cán dài phủ áo tựa cột hiên."""
    b.floor = 896
    b.mark('chum', 500)
    b.mark('giua', 960)
    b.mark('hien', 1420)
    dem = troi == 'dem'
    CH = ('#e9e6d6', '#a5bfcc', '#6793b4', '#3a6a9a', '#2b5188', '#21407a', '#1c3264')

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#8fb4c8', '#d9dcc4', '#ffe2a6'] if troi == 'chieu' else ['#7fb0cc', '#c9dcd8', '#f4ecd0'] if troi == 'sang' else ['#101a3a', '#1f3060', '#44598c'])
        if dem:
            stars(g, -500, 2420, -280, 420, 160, a=1.)
            trang(g, 700, 60, 26, khuyet=.55)
        else:
            may_dai(g, -500, 0, 2920, 380, '#fff4dc', .5, 2.2, 3.)

    def far(g):
        """Mái nhà láng giềng, cau, chuối, chùa tháp mờ."""
        for x, w, y in ((-260, 460, 560), (330, 420, 540), (860, 380, 556), (1350, 460, 536)):
            fill(g, L([(x - 30, y), (x + 40, y - 74), (x + w - 40, y - 74), (x + w + 30, y)]), ['#a5715a', '#84543f'])
            for k in range(3):
                g.line([(x - 6 + k * 14, y - 18 * k - 14), (x + w + 6 - k * 14, y - 18 * k - 14)], 3, '#6d4434', .5)
            B(g, x, y, w, 200, '#cbb58c')
        for i, (w, y) in enumerate(((92, 540), (76, 486), (60, 436), (46, 392))):    # tháp nhiều tầng mờ
            B(g, 760 - w / 2, y - 44, w, 46, '#c4a68a')
            Q(g, [(760 - w * .72, y - 42), (760 - w * .4, y - 56), (760 + w * .4, y - 56), (760 + w * .72, y - 42)], '#9a7460')
        for x, h in ((230, 430), (296, 380), (1290, 450), (1240, 390)):
            co_cay(g, x, 640, h, '#7f9a58', f'cau{x}', 9, '#a5937a')
        if dem:
            nhuom(g)

    def wall(g):
        """Tường gạch thấp cuối sân, chuối, rào."""
        bricks(g, -500, 2420, 620, 830, '#a9674a', 62, 22, 'tường sân nhuộm')
        fill(g, R(-500, 606, 2920, 20), ['#c98a66', '#8a4f38'])
        fill(g, R(-500, 824, 2920, 60), ['#8a5a44', '#b5785a'], stops=[0, .4])
        for x in (140, 1180):
            for i in range(6):                                                   # bụi chuối
                a = -1.2 + i * .48
                q = [(x, 800), (x + 70 * math.sin(a), 640 - 40 * math.cos(a)), (x + 190 * math.sin(a), 640 - 120 * math.cos(a) + abs(a) * 60)]
                g.curve(q, 40, shade('#7f9f50', (.1, -.15, .2, -.05, .05, -.2)[i]), .96)
                g.curve(q, 4, '#c9d68a', .8)
        if dem:
            nhuom(g)
            warm(g, 1500, 740, 560, '#ffb45e', .5)

    def frame(g):
        """Giàn phơi: cột tre cao, sào ngang."""
        for x in (330, 830, 1290):
            timber(g, [(x - 8, 862), (x + 4, -60)], 17, 13, c='#b59a5c', grain=0)
            for i in range(12):
                g.line([(x - 9 + i, 850 - i * 78), (x + 8 + i, 850 - i * 78)], 3, '#7d6636')
        for y0, y1, y2 in ((56, 44, 60), (-20, -34, -16)):
            for a, c in (((230, y0), (830, y1)), ((830, y1), (1400, y2))):
                timber(g, [a, c], 12, c='#c4a868', grain=0)
        if dem:
            nhuom(g)
            warm(g, 1500, 700, 700, '#ffb45e', .4)

    def cloth(g):
        """Vải dài buông từ sào, sóng chạy dọc."""
        xs = [(262, 150), (440, 128), (600, 150), (880, 136), (1046, 148), (1206, 120), (724, 90)][:vai]
        for i, (x, w) in enumerate(xs):
            c = CH[(1, 3, 5, 2, 4, 6, 0)[i]]
            y0, h = 50 + (i % 3) * 4, (500, 460, 530, 470, 520, 440, 380)[i]
            L_, R_ = [], []
            for j in range(13):
                v = j / 12
                s = gio * v * (20 * math.sin(g.t * 1.1 + i * 1.3 - v * 3.2) + 9 * math.sin(g.t * 2.3 + i - v * 5))
                p = w * .5 * (1 - .10 * v + .05 * v * math.sin(g.t * 1.4 + i))
                y = y0 + h * v - gio * 8 * v * math.sin(g.t * 1.1 + i * 1.3)
                L_.append((x + s - p, y)), R_.append((x + s + p, y + 5 * math.sin(i)))
            fill(g, L(L_ + R_[::-1]), [shade(c, .06), shade(c, .24), shade(c, -.10), shade(c, .16), shade(c, -.20)], (x - w / 2, 0), (x + w / 2, 0), [0, .28, .5, .74, 1])
            for u in (.24, .52, .78):
                g.line([(lerp(a[0], d[0], u + .05 * math.sin(j * .5 + i)), a[1]) for j, (a, d) in enumerate(zip(L_, R_))], 5, shade(c, -.32), .30, blur=2.5)
            g.line([L_[-1], R_[-1]], 6, shade(c, -.3), .8)
            g.line([L_[0], R_[0]], 9, shade(c, .3), cap='butt')

    def porch(g):
        """Hiên nhà bên phải: nền cao, cột gỗ, mái ngói mũi, cửa bức bàn hé."""
        fill(g, R(1500, 260, 920, 560), ['#6d4a38', '#7d5642', '#5e4030'])
        for i in range(6):
            x = 1560 + i * 148
            fill(g, R(x, 330, 132, 480), ['#8a5c42', '#6d4632'])
            B(g, x + 14, 350, 104, 180, '#4f3528', k=.2)
            for k in range(6):
                g.line([(x + 24 + k * 17, 352), (x + 24 + k * 17, 528)], 5, '#a5785a')
        B(g, 1712, 330, 60, 480, '#ffcf86' if not dem else '#ffb860')              # khe cửa hé sáng đèn
        g.glow(1742, 600, 260, '#ffb860', .45)
        for x in (1512, 1850, 2200):
            post(g, x, 230, 816, 34, '#7a4432', round_=True, base='#b5a78e')
        timber(g, [(1470, 250), (2420, 250)], 34, c='#6d3f2e')
        tiles(g, [(1560, -110), (2420, -110), (2420, 236), (1400, 236)], 26, 9, '#a5654a', 'mái hiên')
        g.curve([(1560, -110), (1480, 90), (1398, 240), (1356, 214)], 20, '#7d4634')
        soft(g, R(1430, 240, 1000, 40), '#1f1214', .5, 12)
        # nền hiên lát gạch, bậc
        fill(g, R(1452, 812, 968, 22), ['#d9a27c', '#a5654a'])
        bricks(g, 1460, 2420, 834, 898, '#a9674a', 52, 21, 'nền hiên')
        fill(g, R(1420, 866, 210, 36), ['#c9b79a', '#8f7f68'])
        if giao:                                                                 # bó cán dài phủ áo chàm
            for i in range(5):
                timber(g, [(1560 + i * 9, 816), (1520 + i * 8, 380 - (i % 2) * 22)], 6, c='#a5835a', grain=0)
            fill(g, S([(1492, 420), (1548, 396), (1590, 430), (1612, 600), (1622, 740), (1540, 752), (1512, 610)]), ['#2f4f7c', '#1b3054'])
        if mam:                                                                  # mâm năm bát
            E(g, 1660, 806, 74, 11, '#8f3f2e')
            E(g, 1660, 802, 66, 8, '#b5563f')
            for x, y in ((1622, 800), (1660, 794), (1698, 800), (1640, 806), (1680, 806)):
                fill(g, S([(x - 15, y - 13), (x - 8, y), (x + 8, y), (x + 15, y - 13)]), ['#e9e4d0', '#9fae9a'])
                E(g, x, y - 13, 15, 4, '#f7f3e2')
        if dem:
            nhuom(g)
            warm(g, 1742, 640, 520, '#ffb45e', .75)

    def yard(g):
        """Sân gạch xếp chéo, vệt chàm loang."""
        ground(g, 842, '#b5785a', pebbles=10, a=.24)
        P = Persp(960, 520, 896)
        for i in range(-24, 25):
            for d in (-1, 1):
                g.line([P(i * 110, 0, .86), P(i * 110 + d * 620, 0, 2.4)], 2.6, '#7d4a36', .32)
        rnd = g.rng('loang')
        for x, y, w in ((420, 918, 150), (640, 950, 110), (250, 980, 190), (900, 912, 74), (1130, 962, 90)):
            soft(g, O(x, y, w, w * .13), '#2a5288', .55, 7)
        for i in range(12):
            E(g, rnd.uniform(200, 1300), rnd.uniform(900, 1040), rnd.uniform(5, 18), rnd.uniform(2, 5), '#2f5f96', .6)
        if not dem:
            fill(g, L([(1300, 850), (1460, 850), (1000, 1200), (600, 1200)]), [('#ffe2a0', .42), ('#ffe2a0', .10)], blur=10)
        else:
            nhuom(g)
            pool(g, 1600, 900, 480, 50, '#ffb45e', .55)
        fade_top(g, 838, 856)

    def vats(g):
        """Chum nhuộm nửa chìm, que khuấy, chậu, bó vải ướt."""
        for x, h, c, d in ((40, 176, '#7a5240', '#1d3a6c'), (218, 190, '#855a44', '#2a5288'), (380, 150, '#7a5240', '#6f9cc0')):
            chum(g, x, 900, h, c, 1.02, trong=d)
            g.curve([(x - h * .34, 900 - h * .93), (x - h * .40, 900 - h * .7), (x - h * .36, 900 - h * .5)], 9, d, .7)
        timber(g, [(196, 736), (300, 560)], 10, c='#b59a5c', grain=0)
        contact(g, 1790, 902, 100, 9, .4)
        fill(g, S([(1700, 900), (1690, 858), (1880, 858), (1868, 900)]), ['#a5785a', '#6d4632'])
        fill(g, S([(1706, 860), (1730, 826), (1790, 816), (1850, 830), (1866, 860)]), ['#3f73a4', '#1d3a6c'])
        if dem:
            nhuom(g)
            warm(g, 1600, 840, 620, '#ffb45e', .5)

    def steam_(g):
        steam(g, 218, 712, 180, 50, '#dfe8f0', .22, 6, .12)

    def near(g):
        fill(g, S([(-520, -300), (-150, -300), (-120, 200), (-190, 620), (-150, 900), (-520, 920)]), [truoc('#1d3a6c'), truoc('#3f73a4'), truoc('#1d3a6c')], (-520, 0), (-120, 0))
        chum(g, 2080, 1440, 470, truoc('#7a5240'), 1.05)

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.30, far)
    b.layer(.78, wall)
    b.layer(.86, frame)
    b.layer(.87, tu_sang(cloth) if not dem else cloth, live=True)
    b.layer(.93, porch)
    b.layer(1., yard)
    b.layer(1., vats)
    b.layer(1.01, steam_, live=True)
    b.layer(1.6, near, blur=12)
    b.light(1742, 620, 460, '#ffb860', .22 if not dem else .5, flicker=.08, depth=.93)
    if not dem:
        b.light(1700, 60, 900, '#ffe0a0', .26, depth=.2)


# ================================================================ HC-BG-050
@asset('HC-BG-050', 'Phố kinh thành trống trong sương đông', era='MED', basis='kinh thành Thăng Long bỏ trống tháng Chạp năm Đinh Tỵ (đầu 1258): phố phường nhà gỗ thấp lợp ngói mũi hoặc tranh, đường lát gạch chèn, cổng phường, cửa khép hờ; dựng theo mô hình kiến trúc đất nung thời Trần', look='ww1_ben_cang')
def pho_trong(b, troi='som', guoc=True, suong=1.):
    """Nhìn thẳng dọc phố tới cổng phường chìm trong sương, hai dãy nhà cửa hé, không một bóng người. Mark: 'trai', 'giua', 'nguong' trước ngưỡng cửa bên phải có đôi guốc nhỏ.
    troi: 'som' | 'dem' | 'chieu'; guoc=False: ngưỡng cửa trống; suong 0..1.5."""
    b.floor = 896
    b.mark('trai', 580)
    b.mark('giua', 960)
    b.mark('nguong', 1420)
    dem = troi == 'dem'
    VX, VY = 900, 604
    P = Persp(VX, VY, 896)
    SUONG = '#c9d3d6' if not dem else '#3b4d74'

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#9fb0ba', '#c4ced0', '#e2e0d2'] if troi == 'som' else ['#8f9cb0', '#d2c2b0', '#f4d6a8'] if troi == 'chieu' else ['#101a34', '#22325a', '#46598a'])
        if dem:
            stars(g, -500, 2420, -280, 300, 90, a=.8)
        else:
            g.glow(1010, 430, 340, '#fff6dc', .8)
            fill(g, O(1010, 420, 38, 38), ['#fffdf0', '#fff4d4'])

    def gate(g):
        """Cổng phường hai tầng mờ trong sương, tháp chùa sau lưng."""
        c = mix('#8f8274', SUONG, .52)
        dat = mix('#7d7a78', SUONG, .5)
        fill(g, L([(-500, 604), (740, 596), (1060, 596), (2420, 604), (2420, 640), (-500, 640)]), [mix(c, SUONG, .5), mix(c, SUONG, .2)])     # tường phường thấp chìm trong sương, nối cổng với đất
        fill(g, R(-500, 628, 2920, 480), [mix(dat, SUONG, .45), dat])
        for i, w in enumerate((94, 86, 78, 70, 60, 50, 40, 30)):
            y = 602 - i * 44
            B(g, 1120 - w / 2, y - 34, w, 36, mix(c, SUONG, .45))
            Q(g, [(1120 - w * .8, y - 32), (1120 - w * .4, y - 46), (1120 + w * .4, y - 46), (1120 + w * .8, y - 32)], mix(c, SUONG, .25))
        fill(g, L([(740, 630), (748, 478), (1052, 478), (1060, 630)]), [c, shade(c, .12)])
        g.poly([(850, 630), (850, 552), (872, 524), (900, 514), (928, 524), (950, 552), (950, 630)], '#e9ece6' if not dem else '#5a6f9c', outline=False, shade_k=0)
        B(g, 780, 414, 240, 64, shade(c, -.08))
        for x in range(790, 1020, 38):
            B(g, x, 414, 10, 64, shade(c, -.22))
        mai_dao(g, 706, 1094, 484, 462, 770, 1030, shade(c, -.14), 22, 10, 18, 'cổng dưới', 9, shade(c, -.3))
        mai_dao(g, 740, 1060, 414, 366, 810, 990, shade(c, -.14), 26, 12, 18, 'cổng trên', 10, shade(c, -.3))

    def row(sg):
        def houses(g):
            """Một dãy phố: mặt nhà theo phối cảnh, mỗi nhà mái riêng, cửa bức bàn hé."""
            rnd = g.rng(f'dãy{sg}')
            zs = [.17, .23, .31, .43, .61, .92, 1.7]                              # độ sâu các vách ngăn, xa tới gần
            X = 640
            for i in range(len(zs) - 1):
                s0, s1 = zs[i], zs[i + 1]
                f = clamp(1.05 - s1 * 1.5) * .62                                   # xa thì ngả màu sương
                T = lambda c, f=f: mix(c, SUONG, f)
                he, hr = 330 + 24 * (i % 2), 500 + 40 * (i % 3)
                tuong = T(('#b59a74', '#a9825e', '#c2ab84', '#9a7a5a')[i % 4])
                w = [P(sg * X, 0, s0), P(sg * X, 0, s1), P(sg * X, he, s1), P(sg * X, he, s0)]
                fill(g, L(w), [shade(tuong, .06), shade(tuong, -.16)], w[0], w[1])
                n = 3 if s1 < .7 else 4
                for k in range(n):                                               # cửa, vách
                    a = 1 / lerp(1 / s1, 1 / s0, (k + .12) / n)
                    d = 1 / lerp(1 / s1, 1 / s0, (k + .88) / n)
                    q = [P(sg * X, 10, a), P(sg * X, 10, d), P(sg * X, he * .78, d), P(sg * X, he * .78, a)]
                    if (k + i) % 3 == 1:                                         # ô cửa hé: khe đen
                        fill(g, L(q), [T('#2a2224'), T('#3a2f2e')])
                        m = 1 / lerp(1 / a, 1 / d, .56)
                        fill(g, L([P(sg * X, 10, a), P(sg * X, 10, m), P(sg * X, he * .78, m), P(sg * X, he * .78, a)]), [T('#7d5c42'), T('#5e4432')])
                    else:
                        fill(g, L(q), [T('#86644a'), T('#5e4636')])
                        for u in (.25, .5, .75):
                            m = 1 / lerp(1 / a, 1 / d, u)
                            g.line([P(sg * X, 10, m), P(sg * X, he * .78, m)], max(1., 4 * m), T('#3f2f28'), .7)
                for s in (s0 * 1.03, s1 * .985):                                  # cột hiên
                    g.line([P(sg * (X - 60), 0, s), P(sg * (X - 60), he * .92, s)], 22 * s, T('#6d4a38'), cap='butt')
                # mái dốc ra đường
                e0, e1 = P(sg * (X - 110), he * .86, s0 * .995), P(sg * (X - 110), he * .86, s1 * 1.01)
                r0, r1 = P(sg * (X + 170), hr, s0 * .995), P(sg * (X + 170), hr, s1 * 1.01)
                c = T(('#8a5a48', '#9a7d50', '#7d5444', '#8a5a48')[i % 4])
                if i % 4 == 1:
                    fill(g, L([e0, e1, r1, r0]), [shade(c, .15), shade(c, -.2)], r1, e1)
                    for u in np.linspace(.02, .98, 40):
                        g.line([(lerp(r0[0], r1[0], u), lerp(r0[1], r1[1], u)), (lerp(e0[0], e1[0], u), lerp(e0[1], e1[1], u) + 8 * s1)], 3 * s1 + 1, shade(c, .3 * math.sin(u * 90)), .5)
                else:
                    tiles(g, [r0, r1, e1, e0] if sg > 0 else [r1, r0, e0, e1], 12 if s1 < .7 else 18, 7, c, f'mái{sg}{i}', caps=False)
                g.line([e0, e1], max(2., 12 * s1), shade(c, -.42))
                g.line([r0, r1], max(2., 16 * s1), shade(c, -.2))
                soft(g, L([(e0[0], e0[1]), (e1[0], e1[1]), (e1[0], e1[1] + 70 * s1), (e0[0], e0[1] + 70 * s0)]), '#1c1618', .4 * (1 - f), 7 * s1 + 1)
                a, d = P(sg * (X - 90), 0, s0), P(sg * (X - 90), 0, s1)          # thềm gạch
                fill(g, L([a, d, P(sg * X, 0, s1), P(sg * X, 0, s0)]), [T('#b59a84'), T('#8f7360')])
                g.line([a, d], max(1.5, 9 * s1), T('#6d5446'), .8)
            if dem:
                nhuom(g)
        houses.__name__ = f'houses{sg}'
        return houses

    def street(g):
        """Mặt đường gạch chèn gỗ, rãnh nước, lá khô; vải và nón rơi lại."""
        fill(g, L([P(-660, 0, .10), P(660, 0, .10), P(660, 0, 1.02), P(-660, 0, 1.02)]), [mix('#a58a78', SUONG, .7), '#9a7f6e'], (0, VY + 20), (0, 896))
        for s in P.depth(.12, 1.02, 34):
            g.line([P(-560, 0, s), P(560, 0, s)], max(.8, 3 * s), '#6d5548', .20 + .2 * s)
        for X in (-560, 560):
            g.line([P(X, 0, .11), P(X, 0, 1.02)], 14, '#5a463c', .35)

    def fog(g):
        for y, h, v, a in ((560, 90, 9., .5), (690, 70, -7., .30)):
            drift(g, y, h, '#eef2f0' if not dem else '#8ea2cc', a * suong, 7, v, f'mù{y}', 520)

    def ground_(g):
        ground(g, 850, '#94796a', pebbles=16, a=.26)
        for s in P.depth(.9, 2.3, 12):
            g.line([P(-1500, 0, s), P(1500, 0, s)], 4 * s, '#5e483e', .38)
        rnd = g.rng('gạch phố')
        for i, (s1, s0) in enumerate(zip(P.depth(.9, 2.3, 12), P.depth(.9, 2.3, 12)[1:])):
            for k in range(-9, 10):
                X = k * 150 + 75 * (i % 2)
                g.line([P(X, 0, s1), P(X, 0, s0)], 3.4, '#5e483e', .34)
        for _ in range(34):                                                      # lá bàng khô
            x, y = rnd.uniform(-420, 2320), rnd.uniform(880, 1060)
            E(g, x, y, rnd.uniform(7, 14), rnd.uniform(3, 5), rnd.choice(('#a5583a', '#b98a4a', '#7d5a40')), rot=rnd.uniform(-40, 40))
        fill(g, L([(1560, 862), (2420, 862), (2420, 1010), (1700, 1010)]), ['#b8a088', '#937a66'])    # thềm bên phải
        g.line([(1560, 864), (1700, 1010)], 9, '#5e483e')
        if dem:
            nhuom(g)
        fade_top(g, 846, 866)

    def things(g):
        """Ngưỡng cửa gần bên phải, đôi guốc trẻ con; quang gánh bỏ lại bên trái."""
        fill(g, R(1700, -300, 720, 1190), ['#a98a66', '#7d624a'])
        planks_v(g, 1712, 1800, 180, 860, 44, '#7a583e', 'cửa gần')
        fill(g, R(1800, 180, 200, 680), ['#1f1a1c', '#33292a'])                   # cửa mở tối
        planks_v(g, 2000, 2140, 180, 860, 46, '#7a583e', 'cửa gần 2')
        B(g, 1690, 148, 480, 36, '#5e4232', k=.3)
        B(g, 1700, 846, 440, 30, '#8a6648', k=.35)
        post(g, 1676, -300, 890, 40, '#6d4a38', round_=True, base='#a59a88')
        if guoc:
            for x, r in ((1846, -6), (1884, 5)):
                with g.at(x, 846, rot=r):
                    B(g, -15, -11, 31, 7, '#d9a86a', r=3, k=.3)
                    B(g, -11, -5, 6, 6, '#a5784a')
                    B(g, 6, -5, 6, 6, '#a5784a')
                    g.curve([(2, -10), (7, -20), (12, -10)], 4, '#c4402e')
            g.glow(1864, 836, 110, '#fff0d0', .35)
        # quang gánh bỏ lại
        contact(g, 230, 900, 170, 10, .4)
        timber(g, [(90, 888), (400, 836)], 10, c='#b59a5c', grain=0)
        sot(g, 150, 900, 104, 60, day='#6f8a9c')
        sot(g, 330, 902, 104, 60)
        v = S([(120, 846), (170, 830), (206, 862), (236, 896), (330, 900), (440, 896), (556, 908), (590, 922), (500, 926), (400, 918), (300, 924), (214, 916), (176, 886)])
        fill(g, v, ['#b5c6cf', '#7f95a3'])                                        # tấm vải tuột ra
        for q in ([(150, 844), (196, 884), (250, 908), (400, 906)], [(300, 904), (420, 908), (540, 916)]):
            g.curve(q, 4, '#5f7684', .6)
        if dem:
            nhuom(g)

    def leaves(g):
        for i in range(7):
            r = g.rng(f'lá phố{i}')
            u = (g.t * .045 + r.random()) % 1.
            x = lerp(300, 1500, u) + 60 * math.sin(i)
            y = lerp(500, 890, (u * 1.7 + r.random()) % 1.) + 10 * math.sin(g.t * 2 + i)
            E(g, x, y, 7, 3.4, '#a5583a', .8 * math.sin(math.pi * u), rot=70 * math.sin(g.t * 1.4 + i))

    def near(g):
        fill(g, L([(-520, -300), (-150, -300), (-170, 1420), (-520, 1420)]), [truoc('#4f3a30'), truoc('#7d5e48')], (-520, 0), (-150, 0))

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.20, dan_kho(gate), live=True)
    b.layer(.70, street)
    b.layer(.72, row(-1))
    b.layer(.721, row(1))
    b.layer(.74, fog, live=True)
    b.layer(1., ground_)
    b.layer(1., things)
    b.layer(.97, leaves, live=True)
    b.layer(1.6, near, blur=12)
    if not dem:
        b.light(1010, 430, 700, '#fff4d8', .30, depth=.06)


# ================================================================ HC-BG-051
@asset('HC-BG-051', 'Khu mộ rêu sau chùa Akama, đêm trăng', era='MED', basis='mộ dòng Heike sau chùa Amida ở Akamagaseki (Shimonoseki), Nhật Bản, theo truyện Hōichi: hàng bia đá thấp phủ rêu trên bờ đất, cây tuyết tùng, đèn đá; bia để trơn không chữ', look='cq_dem_vay')
def mo_reu(b, lua=7, trang_=True, den=True, mua=False):
    """Khoảng đất trống giữa vòng cung bia đá rêu dưới gốc tuyết tùng khổng lồ. Mark: 'trai', 'giua' giữa vòng bia, 'den' cạnh đèn đá.
    lua: số đốm lửa ma lơ lửng trên bia (0–12); den: đèn đá thắp; mua=True: đêm mưa, lửa tắt bớt."""
    b.floor = 896
    b.mark('trai', 560)
    b.mark('giua', 980)
    b.mark('den', 1480)

    def sky(g):
        g.vgrad(-500, -300, 2920, 1000, ['#0f1a38', '#22366a', '#4c66a0', '#7f98c4'])
        if trang_ and not mua:
            trang(g, 1130, 250, 74, a=.7)
            may_dai(g, -500, 120, 2920, 260, '#cfdcf4', .4, 2.2, 4.)
        rnd = g.rng('rừng tùng')
        for y, n, h0, c in ((700, 26, 300, '#5c77ac'), (730, 19, 390, '#425b92')):
            for i in range(n):
                x = lerp(-520, 2440, (i + rnd.random()) / n)
                if h0 > 350 and 860 < x < 1420:
                    continue
                thong(g, x, y, h0 * rnd.uniform(.7, 1.25), c, f'rừng{y}{i}', .36, 9, than='#2c406c')

    def bank(g):
        """Bờ đất cong có kè đá, bia lớn nhỏ xếp vòng cung."""
        fill(g, S([(-500, 640), (-100, 610), (400, 588), (960, 578), (1500, 590), (1960, 614), (2420, 640), (2420, 900), (-500, 900)]), ['#5c7a4c', '#46603c', '#34482f'])
        tex(g, S([(-500, 640), (-100, 610), (400, 588), (960, 578), (1500, 590), (1960, 614), (2420, 640), (2420, 900), (-500, 900)]), 'dat', 1.6, .35, 'Overlay')
        rubble(g, -500, 2420, 748, 846, '#7f867a', 54, 'kè mộ')
        rnd = g.rng('rêu kè')
        for _ in range(120):
            soft(g, O(rnd.uniform(-480, 2400), rnd.uniform(740, 800), rnd.uniform(16, 60), rnd.uniform(6, 16)), '#6f9450', .6, 6)

        def stele(x, y, w, h, kind, r=0.):
            """Bia đầu tròn, tháp năm khối, hoặc trụ mái."""
            c = shade('#cdd6d0', rnd.uniform(-.14, .10))
            with g.at(x, y, rot=r):
                contact(g, 0, 0, w * .8, w * .10, .5)
                B(g, -w * .66, -h * .10, w * 1.32, h * .12, shade(c, -.2), r=3, k=.35)
                if kind == 0:
                    p = S([(-w * .44, -h * .1), (-w * .45, -h * .8), (-w * .30, -h * .96), (0, -h), (w * .30, -h * .96), (w * .45, -h * .8), (w * .44, -h * .1)])
                    fill(g, p, [shade(c, .22), c, shade(c, -.34)], (-w * .4, 0), (w * .5, 0))
                    tex(g, p, 'min', 1., .4, 'Overlay')
                    g.path(R(-w * .27, -h * .78, w * .54, h * .56, 8), shade(c, -.14), outline=False, shade_k=0)
                elif kind == 1:                                                  # tháp năm khối chồng
                    fill(g, R(-w * .42, -h * .34, w * .84, h * .25, 3), [shade(c, .2), shade(c, -.3)], (-w * .4, 0), (w * .4, 0))
                    fill(g, O(0, -h * .47, w * .43, h * .145), [shade(c, .3), shade(c, -.3)], (-w * .3, -h * .6), (w * .4, -h * .36))
                    fill(g, S([(-w * .60, -h * .60), (-w * .30, -h * .74), (w * .30, -h * .74), (w * .60, -h * .60), (w * .3, -h * .63), (-w * .3, -h * .63)]), [shade(c, .3), shade(c, -.3)])
                    fill(g, O(0, -h * .79, w * .25, h * .055), [shade(c, .2), shade(c, -.2)])
                    fill(g, S([(-w * .15, -h * .84), (-w * .15, -h * .92), (0, -h), (w * .15, -h * .92), (w * .15, -h * .84)]), [shade(c, .3), shade(c, -.2)])
                else:
                    fill(g, R(-w * .32, -h * .82, w * .64, h * .72, 2), [shade(c, .2), shade(c, -.3)], (-w * .3, 0), (w * .3, 0))
                    fill(g, S([(-w * .56, -h * .80), (-w * .34, -h * .90), (0, -h * .99), (w * .34, -h * .90), (w * .56, -h * .80), (0, -h * .84)]), [shade(c, .28), shade(c, -.3)])
                for _ in range(7):                                               # rêu phủ đầu và chân bia
                    top = rnd.random() < .6
                    soft(g, O(rnd.uniform(-.3, .3) * (1 if kind == 0 else .4 if top else 1.) * w, -h * (rnd.uniform(.80, .93) if top else rnd.uniform(.04, .16)), rnd.uniform(.10, .24) * w, h * .03), '#7da356', .85, 4)
        for x, y, w, h, k, r in ((-300, 742, 90, 190, 0, -2), (-130, 736, 84, 210, 1, 0), (40, 730, 82, 170, 2, 2), (190, 726, 86, 212, 0, -1), (350, 722, 74, 178, 1, 1), (490, 718, 72, 150, 0, 3),
                                 (630, 714, 66, 168, 2, -2), (760, 712, 64, 142, 0, 1), (890, 710, 66, 170, 1, 0), (1016, 710, 62, 140, 0, -3), (1146, 712, 66, 164, 1, 1), (1276, 714, 68, 146, 0, 2),
                                 (1410, 718, 72, 178, 2, 0), (1560, 722, 78, 160, 0, -2), (1720, 728, 82, 208, 1, 0), (1890, 734, 86, 176, 0, 3), (2070, 740, 90, 206, 2, -1)):
            stele(x, y + 8, w, h, k, r)
        nhuom(g, '#2a3f7a', .20 if not mua else .4)
        if den:
            warm(g, 1620, 740, 520, '#ffb45e', .5)

    def cedars(g):
        """Ba thân tuyết tùng lớn, vỏ nứt dọc, một cành sà ngang."""
        for x, w, k in ((150, 190, 1), (1730, 230, 2), (-330, 160, 3)):
            q = [(x - w * .62, 872), (x - w * .46, 760), (x - w * .40, 300), (x - w * .36, -320), (x + w * .36, -320), (x + w * .40, 300), (x + w * .48, 760), (x + w * .70, 872)]
            p = S(q)
            fill(g, p, ['#6d5648', '#8a6c58', '#4a3a34'], (x - w * .5, 0), (x + w * .5, 0))
            rnd = g.rng(f'vỏ{k}')
            with g.clip(p):
                for _ in range(60):
                    a, y = rnd.uniform(-.5, .5) * w, rnd.uniform(-320, 800)
                    g.curve([(x + a, y), (x + a + rnd.uniform(-8, 8), y + 90), (x + a * 1.06, y + rnd.uniform(140, 240))], rnd.uniform(3, 8), rnd.choice(('#3a2d2a', '#3a2d2a', '#a5846a')), .6)
                soft(g, O(x - w * .3, 800, w * .4, 130), '#6f9450', .5, 16)
            for sg in (-1, 1):
                g.limb([(x + sg * w * .4, 820), (x + sg * w * .8, 868), (x + sg * w * 1.2, 884)], 44, 12, '#5e4a40', outline=False)
        for x0, x1, y in ((-300, 520, -40), (1180, 2200, -70)):                     # vòm lá trên cao
            for i in range(9):
                foliage(g, lerp(x0, x1, i / 8), y + 36 * math.sin(i * 1.4), 110, 74, '#4f7250', f'tùng{x0}{i}', 46, 26)
        nhuom(g, '#1f3166', .40)
        if den:
            warm(g, 1620, 700, 380, '#ffb45e', .55)

    def wisps(g):
        def one(q):
            for i in range(lua if not mua else lua // 2):
                r = g.rng(f'ma trơi{i}')
                x = lerp(300, 1500, (i + .5) / max(1, lua)) + 24 * math.sin(g.t * .4 + i * 1.7)
                y = r.uniform(420, 545) + 12 * math.sin(g.t * .8 + i * 2)
                s = r.uniform(.7, 1.15) * (1 + .12 * math.sin(g.t * 8 + i))
                q.glow(x, y, 110 * s, '#8fd0ff', .5)
                k = 10 * math.sin(g.t * 1.3 + i)
                fill(q, S([(x + k, y - 44 * s), (x + 9 * s, y - 14 * s), (x + 10 * s, y + 5 * s), (x, y + 12 * s), (x - 10 * s, y + 5 * s), (x - 7 * s, y - 14 * s)]), ['#7fc4ff', '#f4fcff'], a=.92)
        tu_sang(one)(g)

    def clearing(g):
        ground(g, 850, '#6f664e', pebbles=50, a=.36)
        rnd = g.rng('lá tùng')
        for _ in range(150):
            x, y = rnd.uniform(-450, 2380), rnd.uniform(872, 1070)
            g.line([(x, y), (x + rnd.uniform(-16, 16), y + rnd.uniform(-4, 4))], 2.6, rnd.choice(('#a5784a', '#7a5c40', '#93a05c')), .7)
        for x0, x1 in ((-480, 380), (1640, 2420)):
            grass(g, x0, x1, 874, 46, '#7d9a56', f'dương xỉ{x0}', 120, 3.4, 22)
        for x, y, r in ((420, 902, 34), (1330, 912, 26)):
            fill(g, S([(x - r, y), (x - r * .7, y - r * .6), (x + r * .3, y - r * .7), (x + r, y)]), ['#9aa39a', '#5a625c'])
        nhuom(g, '#2a3f7a', .22)
        fill(g, O(960, 930, 620, 60), [('#bcd2ff', .26), ('#bcd2ff', .05)], blur=30)
        if den:
            pool(g, 1620, 902, 340, 48, '#ffb45e', .6)
        fade_top(g, 846, 864)

    def lantern(g):
        """Đèn đá sáu cạnh, ô lửa ấm: điểm tựa màu duy nhất."""
        x, y, c = 1620, 898, '#a3aba0'
        contact(g, x, y, 78, 10, .5)
        fill(g, S([(x - 62, y), (x - 52, y - 28), (x + 52, y - 28), (x + 62, y)]), [shade(c, .1), shade(c, -.3)])
        fill(g, L([(x - 21, y - 28), (x - 17, y - 176), (x + 17, y - 176), (x + 21, y - 28)]), [shade(c, .2), shade(c, -.35)], (x - 20, 0), (x + 20, 0))
        fill(g, S([(x - 52, y - 176), (x - 38, y - 200), (x + 38, y - 200), (x + 52, y - 176)]), [shade(c, .2), shade(c, -.25)])
        fill(g, R(x - 34, y - 262, 68, 62, 3), [shade(c, .1), shade(c, -.2)])
        fill(g, S([(x - 76, y - 258), (x - 40, y - 292), (x, y - 306), (x + 40, y - 292), (x + 76, y - 258), (x, y - 268)]), [shade(c, .25), shade(c, -.3)])
        fill(g, S([(x - 10, y - 302), (x - 13, y - 320), (x, y - 338), (x + 13, y - 320), (x + 10, y - 302)]), [shade(c, .2), shade(c, -.2)])
        nhuom(g, '#2a3f7a', .22)
        for k in (-1, 1):
            soft(g, O(x + k * 44, y - 292, 24, 6), '#7da356', .6, 4)
        if den:
            fill(g, R(x - 21, y - 252, 42, 42, 4), ['#fff0b8', '#ffb347'])
            warm(g, x, y - 230, 150, '#ffb45e', .8)

    def glow_(g):
        if den:
            g.glow(1620, 668, 260 + 8 * math.sin(g.t * 9), '#ffb45e', .55)
        drift(g, 800, 50, '#a9bfe6', .26, 7, 7.)
        if mua:
            hat_mua(g, 150, a=.38)

    def near(g):
        for x in (-120, 2060):
            for i in range(9):
                a = -1.3 + i * .32
                q = [(x, 1180), (x + 240 * math.sin(a), 1180 - 230 * math.cos(a)), (x + 420 * math.sin(a), 1180 - 210 * math.cos(a) + abs(a) * 90)]
                g.curve(q, 26, truoc('#2f4a44'))

    b.layer(.10, dan_kho(sky, y1=800), live=True)
    b.layer(.60, bank)
    b.layer(.62, wisps, live=True)
    b.layer(.90, cedars)
    b.layer(1., clearing)
    b.layer(1., lantern)
    b.layer(1.01, glow_, live=True)
    b.layer(1.6, near, blur=12)
    b.light(1130, 260, 900, '#a9c4ff', .28, depth=.1)
    if den:
        b.light(1620, 668, 420, '#ffb45e', .42, flicker=.10)


# ================================================================ HC-BG-052
@asset('HC-BG-052', 'Eo biển Dan-no-ura trong đêm, đốm lửa trên sóng', era='MED', basis='eo biển Kanmon ở Dan-no-ura, giữa Akamagaseki và bờ Kyūshū, theo truyện Hōichi: eo hẹp, dòng triều chảy xiết xoáy, bến đá thấp, cọc buộc thuyền', look='cq_dem_vay')
def eo_bien(b, troi='dem', lua=16, thuyen=False):
    """Biển đêm chiếm gần hết khung, chân trời cao vừa mắt, bờ bên kia là dải núi sẫm, bến đá thấp nằm ngang phía trước. Mark: 'cot' cạnh cọc buộc thuyền, 'giua' giữa bến, 'bac' đầu bậc xuống nước bên phải.
    troi: 'dem' | 'chieu' | 'bao'; lua: số đốm lửa trên sóng (0–24); thuyen=True: một thuyền nhỏ trống ở xa."""
    b.floor = 896
    b.mark('cot', 520)
    b.mark('giua', 960)
    b.mark('bac', 1430)
    chieu, bao_ = troi == 'chieu', troi == 'bao'
    HZ = 452

    def sky(g):
        q = dict(dem=['#0b1330', '#182a58', '#34508c', '#5d7bb0'], chieu=['#4f6c9c', '#c9909a', '#ff9f5e', '#ffcf7c'], bao=['#1a2230', '#2f3b4c', '#4c5a68', '#6b7880'])[troi]
        g.vgrad(-500, -300, 2920, 780, q)
        if troi == 'dem':
            stars(g, -500, 2420, -280, 330, 260, a=1.)
            may_dai(g, -500, 40, 2920, 280, '#a9bfec', .34, 2.0, 4.)
            trang(g, 1290, 180, 44)
        elif chieu:
            may_dai(g, -500, 60, 2920, 330, '#8f5a78', .55, 2.0, 4.)
            mat_troi(g, 1240, 384, 52, a=.8)
        else:
            may_dai(g, -500, -300, 2920, 760, '#0e141e', .9, 2.4, 2.2)

    def shore(g):
        """Bờ bên kia: ba lớp núi, vài mái nhà chài."""
        k = dict(dem='#2c4274', chieu='#7a5a80', bao='#3c4856')[troi]
        nui(g, 424, 150, mix(k, '#8fa5d0', .28), 'kanmon xa', .0034, mix(k, '#8fa5d0', .5), HZ + 6)
        nui(g, 446, 84, k, 'kanmon', .0052, shade(k, .12), HZ + 6)
        for x in (230, 300, 356, 1580, 1660):
            Q(g, [(x - 20, 452), (x - 13, 440), (x + 13, 440), (x + 20, 452)], shade(k, -.4))
        if troi == 'dem':
            for x in (266, 1622):
                g.glow(x, 446, 30, '#ffb45e', .8)

    def sea(g):
        c = dict(dem=['#7f9cd4', '#3a5594', '#223a74', '#16275a'], chieu=['#ffc68a', '#c98a86', '#6d5a86', '#3f3f6c'], bao=['#8794a0', '#56646f', '#3a4753', '#252f3a'])[troi]
        mat_nuoc(g, HZ, 900, c, 'biển đêm', n=160, a=.34, stops=[0, .10, .45, 1])
        hi = dict(dem='#eaf1ff', chieu='#ffe2a8', bao='#c4ccd2')[troi]
        if not bao_:                                                             # vệt trăng / nắng
            x0 = 1290 if troi == 'dem' else 1240
            for i in range(44):
                v = i / 43
                y = lerp(HZ + 4, 850, v ** 1.35)
                w = lerp(34, 150, v)
                r = g.rng(f'vệt{i}')
                for _ in range(2):
                    E(g, x0 + r.uniform(-w, w) * .7, y, r.uniform(.25, .7) * w, lerp(1.2, 5, v), hi, lerp(.75, .28, v))
        rnd = g.rng('triều')
        for i in range(30):                                                      # sống sóng dài, chỗ nước chảy xiết
            v = rnd.random() ** .7
            y = lerp(HZ + 22, 860, v)
            x = rnd.uniform(-450, 2300)
            w = lerp(60, 420, v)
            pts = [(x + w * j / 8, y + lerp(2, 11, v) * math.sin(j * .9 + i)) for j in range(9)]
            g.curve(pts, lerp(1.5, 7, v), shade(c[2], -.35), .55)
            g.curve([(a, d - lerp(1.5, 6, v)) for a, d in pts], lerp(1, 3.4, v), hi, lerp(.3, .42, v))
        for x, y, r in ((760, 640, 150), (1500, 570, 86), (300, 560, 80)):         # xoáy triều
            for j in range(6):
                k = 1 - j / 6.5
                a0 = j * .9
                g.curve([(x + r * k * math.cos(a0 + t * .42), y + r * .20 * k * math.sin(a0 + t * .42)) for t in range(12)], 2 + 3 * k, hi, .34)

    def fires(g):
        def one(q):
            for i in range(lua):
                r = g.rng(f'lửa sóng{i}')
                v = r.random() ** 1.2
                y = lerp(HZ + 26, 790, v) + 4 * math.sin(g.t * 1.1 + i)
                x = r.uniform(180, 1760) + 26 * math.sin(g.t * .3 + i * 2)
                s = lerp(.35, 1.15, v) * (1 + .15 * math.sin(g.t * 8 + i * 3))
                q.glow(x, y - 12 * s, 74 * s, '#8fd8ff', .6)
                fill(q, S([(x, y - 34 * s), (x + 8 * s, y - 12 * s), (x + 7 * s, y), (x - 7 * s, y), (x - 8 * s, y - 12 * s)]), ['#8fd0ff', '#ffffff'])
                for j in range(4):
                    E(q, x + 3 * math.sin(g.t * 3 + j), y + (5 + j * 8) * s, (14 - j * 2) * s, 1.6 * s, '#bfeaff', .5 - .1 * j)
        tu_sang(one)(g)

    def alive(g):
        lap_lanh(g, 900, 1660, HZ + 10, 820, '#f2f6ff' if not chieu else '#ffe9b8', .85, 60, w1=80)
        if thuyen:
            x, y = 640 + 8 * math.sin(g.t * .4), 556 + 3 * math.sin(g.t * .9)
            with g.at(x, y, rot=2.5 * math.sin(g.t * .9)):
                fill(g, S([(-74, -14), (-58, 8), (56, 8), (80, -20), (52, -10), (-50, -8)]), ['#4a3a34', '#241c20'])
                g.line([(10, -8), (4, -92)], 4, '#3a2d2a')
        drift(g, HZ + 10, 24, '#b9cbee' if troi == 'dem' else '#ffd9b0', .30, 6, 6.)
        if bao_:
            hat_mua(g, 170, a=.34, dai=60, xien=-24)

    def quay(g):
        """Bến đá: phiến lớn, mép nước, rong rêu, bậc xuống."""
        top = [(-500, 856), (300, 850), (1000, 852), (1560, 858), (1700, 866), (2420, 872)]
        fill(g, L(top + [(2420, 1400), (-500, 1400)]), ['#8f9490', '#6d726e', '#4a4e4c'], (0, 850), (0, 1200))
        P = Persp(960, 452, 896)
        rnd = g.rng('phiến bến')
        dep = P.depth(.92, 2.2, 7)
        for i, (s1, s0) in enumerate(zip(dep, dep[1:])):
            x = -2300 + 150 * (i % 2)
            while x < 2300:
                w = rnd.uniform(250, 420)
                q = [P(x + 6, 0, s0), P(x + w - 6, 0, s0), P(x + w - 6, 0, s1), P(x + 6, 0, s1)]
                t = shade('#8f9490', rnd.uniform(-.16, .16))
                fill(g, L(q), [shade(t, .12), shade(t, -.1)])
                g.line([q[3], q[2]], 4, shade(t, -.45), .7)
                x += w
        tex(g, R(-500, 860, 2920, 540), 'min', 1.8, .3, 'Overlay')
        g.line(top, 9, '#c9d0cc', .8)
        for i in range(60):                                                      # rong mép bến
            soft(g, O(rnd.uniform(-480, 2400), rnd.uniform(852, 872), rnd.uniform(14, 50), rnd.uniform(3, 8)), '#5f7f58', .6, 4)
        for x, y, w in ((760, 930, 130), (1240, 980, 170), (250, 1000, 150)):       # vũng nước soi trời
            fill(g, O(x, y, w, w * .1), ['#7f9cd4' if troi == 'dem' else '#ffb98a' if chieu else '#8794a0', '#3a5594' if troi == 'dem' else '#a5708a' if chieu else '#56646f'])
        if troi == 'dem':
            nhuom(g, '#2a3f7a', .30)
        fade_top(g, 846, 856)

    def posts(g):
        """Cọc buộc thuyền quấn dây, lưới vắt, bậc đá có đèn chài tắt."""
        for x, h, w in ((250, 190, 44), (356, 132, 36), (1660, 170, 42)):
            contact(g, x, 898, w, 7, .5)
            timber(g, [(x, 900), (x + 5, 900 - h)], w, w * .92, c='#7a6450')
            E(g, x + 5, 900 - h, w * .46, w * .17, '#a58c70')
            for j in range(4):
                g.curve([(x - w * .52, 900 - h * .62 + j * 9), (x + 2, 900 - h * .58 + j * 9), (x + w * .56, 900 - h * .62 + j * 9)], 8, shade('#b59f74', -.1 * (j % 2)))
        rope(g, (276, 790), (356, 800), 8, '#b59f74', 34)
        rope(g, (374, 806), (640, 868), 8, '#b59f74', 40)
        for i in range(4):
            g.c.drawPath(O(640 + i * 3, 884 - i * 7, 46 - i * 3, 11), g.stroke_paint(shade('#b59f74', -.12 * (i % 2)), 8))
        fill(g, S([(1790, 896), (1800, 846), (1850, 818), (1930, 812), (2010, 836), (2060, 896)]), ['#8a7a5c', '#4f4636'])      # đống lưới
        rnd = g.rng('lưới')
        for _ in range(40):
            x, y = rnd.uniform(1810, 2030), rnd.uniform(830, 890)
            g.curve([(x, y), (x + 16, y + 8), (x + 30, y - 4)], 1.8, '#c4b288', .5)
        for i in range(6):
            E(g, 1826 + i * 38, 850 - 20 * math.sin(i * .6), 9, 7, '#c49a5c')
        if troi == 'dem':
            nhuom(g, '#2a3f7a', .30)

    def near(g):
        g.curve([(-520, 420), (-200, 640), (0, 1020), (60, 1420)], 40, truoc('#7a6a4c'))
        fill(g, S([(1900, 1420), (1960, 1080), (2090, 960), (2260, 980), (2420, 1100), (2420, 1420)]), [truoc('#6d7a80'), truoc('#2f3a44')])

    b.layer(.04, dan_kho(sky), live=True)
    b.layer(.14, dan_kho(shore), live=True)
    b.layer(.50, dan_kho(sea, y1=960), live=True)
    b.layer(.51, fires, live=True)
    b.layer(.52, alive, live=True)
    b.layer(1., quay)
    b.layer(1., posts)
    b.layer(1.6, near, blur=12)
    b.light(1290, 200, 900, '#bcd0ff' if not chieu else '#ffc07a', .28, depth=.06)


# ================================================================ HC-BG-053
@asset('HC-BG-053', 'Kho sách thành Baghdad, kệ cao như hẻm núi', era='MED', basis='thư viện Baghdad trước khi thành thất thủ tháng 2 năm 1258: sách xếp nằm chồng trên kệ, gạch nung, vòm nhọn, thang gỗ, đèn treo; quy mô cường điệu theo lời kể, chữ chỉ là vạch gáy', look='cq_kho_thoc')
def kho_baghdad(b, troi='ngay', tro=0., trong=0., den=True):
    """Hẻm giữa hai vách kệ cao vút, vòm gạch nhọn nối nhau về cửa sổ sáng ở cuối, điểm tụ thấp. Mark: 'thang' chân thang bên trái, 'giua', 'ban' cạnh bàn chép bên phải.
    troi: 'ngay' | 'dem' | 'lua' (ánh cháy đỏ ngoài cửa sổ); tro 0..1: tro giấy bay; trong 0..1: tỉ lệ ngăn kệ đã dọn trống."""
    b.floor = 896
    b.mark('thang', 540)
    b.mark('giua', 980)
    b.mark('ban', 1460)
    VX, VY = 1010, 700
    P = Persp(VX, VY, 896)
    SANG = dict(ngay='#fff0c4', dem='#8fb0f0', lua='#ff7a3c')[troi]

    def end(g):
        """Cuối hẻm: tường gạch, cửa sổ chấn song hoa hình sao."""
        fill(g, R(-700, -300, 3420, 1200), ['#6b4a34', '#8a6244', '#5e4230'])       # tường cuối rộng quá hẻm: máy lệch hai bên không hở
        g.glow(VX, 520, 420, SANG, .9)
        q = [(VX - 86, 730), (VX - 86, 470), (VX - 60, 400), (VX, 340), (VX + 60, 400), (VX + 86, 470), (VX + 86, 730)]
        p = L(q)
        fill(g, p, [mix(SANG, '#ffffff', .4), SANG])
        with g.clip(p):
            for i in range(-6, 7):
                for d in (-1, 1):
                    g.line([(VX + i * 32 - d * 200, 330), (VX + i * 32 + d * 200, 730)], 5, '#5e4230')
            for y in range(380, 740, 48):
                g.line([(VX - 90, y), (VX + 90, y)], 4, '#5e4230')
        g.line(q, 12, '#a5754e')

    def canyon(g):
        """Hai vách kệ theo phối cảnh, sách nằm chồng từng ngăn, vòm gạch bắc ngang."""
        rnd = g.rng('sách')
        X, H = 700, 2300
        dep = [1.9, 1.12, .80, .60, .46, .36, .28, .22, .175]
        fill(g, L([P(-X, 0, .15), P(X, 0, .15), P(X, 0, 1.95), P(-X, 0, 1.95)]), ['#b5845a', '#8a5f40'], (0, VY), (0, 896))
        for s in P.depth(.17, 1.1, 20):
            g.line([P(-X, 0, s), P(X, 0, s)], max(1, 4 * s), '#5e3f2c', .4)
        for sg in (-1, 1):
            fill(g, L([P(sg * X, 0, 1.95), P(sg * X, 0, .16), P(sg * X, H, .16), P(sg * X, H, 1.95)]), ['#3a281f', '#2a1c18'])
            for i in range(len(dep) - 1):
                s0, s1 = dep[i], dep[i + 1]
                f = clamp((.62 - s1) * 1.0) * .8                                   # xa thì chìm vào ánh cửa sổ
                T = lambda c, f=f: mix(c, mix('#c49a68', SANG, .3), f)
                rows = 13
                for r in range(rows):
                    y0, y1 = 70 + r * 168, 70 + (r + 1) * 168
                    if P(0, y0, s0)[1] < -320:
                        break
                    a, d = P(sg * X, y0, s0), P(sg * X, y0, s1)
                    # chồng sách nằm trong ngăn
                    n = 5
                    for k in range(n):
                        if rnd.random() < trong:
                            continue
                        z0 = 1 / lerp(1 / s0, 1 / s1, (k + rnd.uniform(.06, .2)) / n)
                        z1 = 1 / lerp(1 / s0, 1 / s1, (k + rnd.uniform(.8, .98)) / n)
                        top = y0 + 10
                        while top < y1 - rnd.uniform(26, 78):
                            t = rnd.uniform(15, 30)
                            c = rnd.choice(('#8f4a34', '#a5703f', '#6d4a34', '#b98a54', '#7a3a30', '#4f5a50', '#c4a068', '#5e4a5a'))
                            q = [P(sg * X, top, z0), P(sg * X, top, z1), P(sg * X, top + t, z1), P(sg * X, top + t, z0)]
                            fill(g, L(q), [T(shade(c, .18)), T(shade(c, -.18))], q[3], q[0])
                            if s0 > .3:
                                g.line([q[3], q[2]], max(.7, 2.4 * s0), T(shade(c, .5)), .5)
                                m = 1 / lerp(1 / z0, 1 / z1, .16)
                                g.line([P(sg * X, top + 3, m), P(sg * X, top + t - 3, m)], max(.8, 5 * s0), T('#e2c48a'), .6)
                            top += t + 1.5
                    fill(g, L([a, d, P(sg * X, y0 + 16, s1), P(sg * X, y0 + 16, s0)]), [T('#a5764c'), T('#7a5236')])
                p0 = [P(sg * X, 0, s0), P(sg * X, H, s0)]
                g.line(p0, 34 * s0, T('#8a5f40'), cap='butt')
                g.line([(p0[0][0] - sg * 9 * s0, p0[0][1]), (p0[1][0] - sg * 9 * s0, p0[1][1])], 6 * s0, T('#c4925f'), .7)
        for s in (.28, .46, .80):                                                # vòm gạch nhọn, trụ gạch
            f = clamp((.7 - s) * 1.1) * .7
            c = mix('#a86a46', mix('#c49a68', SANG, .3), f)
            w = 90
            ou, inn = [], []
            for i in range(25):
                u = i / 24
                x = lerp(-X, X, u)
                v = 1 - abs(2 * u - 1)
                y = 900 + 620 * v ** .62
                inn.append(P(x, y, s)), ou.append(P(x, y + w * (1.6 + .5 * v), s))
            fill(g, L(ou + inn[::-1]), [shade(c, .10), shade(c, -.22)], (0, min(y for _, y in ou)), (0, inn[0][1]))
            for a, d in zip(ou, inn):
                g.line([a, d], max(1, 5 * s), shade(c, -.4), .6)
            g.line(inn, max(1.5, 9 * s), shade(c, .35), .7)
            for sg in (-1, 1):
                q = [P(sg * X, 0, s), P(sg * (X - 74), 0, s), P(sg * (X - 74), 940, s), P(sg * X, 940, s)]
                fill(g, L(q), [shade(c, .2 if sg < 0 else -.05), shade(c, -.25)], q[1], q[0])
                for k in range(1, 30):
                    y = k * 32
                    g.line([P(sg * X, y, s), P(sg * (X - 74), y, s)], max(.8, 3 * s), shade(c, -.4), .5)
        falloff(g, VX, 560, 1250, '#140b0c', .70 if troi != 'lua' else .6, inner=.16)

    def lamp(g):
        x, y = VX, 330 + 3 * math.sin(g.t * .5)
        for k in (-34, 34):
            g.line([(x, -300), (x, y - 96), (x + k, y - 20)], 3, '#2a1c18')
        fill(g, S([(x - 40, y - 20), (x - 26, y + 26), (x, y + 38), (x + 26, y + 26), (x + 40, y - 20)]), ['#c49a50', '#6d4a28'])
        if den:
            tu_sang(lambda q: (q.glow(x, y - 20, 330, '#ffc06a', .55), flame(q, x, y - 14, 34)))(g)

    def rays(g):
        shaft(g, [(VX - 70, 380), (VX + 70, 380), (VX + 420, 900), (VX - 420, 900)], SANG, .26 if troi != 'dem' else .16, 24)
        bui(g, 600, 1420, 200, 860, 46, '#fff0c8', .8, 2.2)

    def floor(g):
        ground(g, 850, '#9a6c48', pebbles=10, a=.2)
        P2 = P
        for s in P2.depth(.9, 2.3, 10):
            g.line([P2(-1600, 0, s), P2(1600, 0, s)], 4.5 * s, '#5e3f2c', .45)
        for i in range(-12, 13):
            g.line([P2(i * 130, 0, .9), P2(i * 130, 0, 2.3)], 3.4, '#5e3f2c', .35)
        fill(g, L([(VX - 330, 850), (VX + 330, 850), (VX + 760, 1250), (VX - 760, 1250)]), [(SANG, .42), (SANG, .06)], blur=22)
        falloff(g, VX, 880, 1250, '#140b0c', .62, inner=.2, sy=.6)
        fade_top(g, 846, 862)

    def things(g):
        """Thang bên trái, chồng sách, bàn chép có đèn đĩa bên phải."""
        for k in (0, 74):
            timber(g, [(300 + k, 900), (150 + k, 60)], 16, c='#a5794e')
        for i in range(14):
            v = (i + .7) / 15
            g.line([(lerp(300, 150, v), lerp(900, 60, v)), (lerp(374, 224, v), lerp(900, 60, v))], 12, '#8a6240')
        rnd = g.rng('chồng')
        for x, n in ((90, 9), (-70, 6), (1880, 8)):
            y = 898
            contact(g, x, y, 76, 8, .5)
            for i in range(n):
                t, w = rnd.uniform(18, 30), rnd.uniform(110, 150)
                c = rnd.choice(('#8f4a34', '#a5703f', '#6d4a34', '#7a3a30', '#4f5a50'))
                x1 = x + rnd.uniform(-10, 10)
                fill(g, R(x1 - w / 2, y - t, w, t, 3), [shade(c, .2), shade(c, -.25)])
                B(g, x1 - w / 2 + 6, y - t + 4, w - 4, t - 8, '#e6d4a8', r=2)
                g.line([(x1 - w / 2, y - t + 2), (x1 + w / 2, y - t + 2)], 3, shade(c, .3))
                y -= t + 1
        contact(g, 1680, 896, 130, 10, .5)                                       # bàn chép thấp
        B(g, 1568, 806, 240, 18, '#8a5f40', r=3, k=.3)
        for x in (1582, 1778):
            timber(g, [(x, 822), (x, 896)], 15, c='#6d4a34')
        fill(g, S([(1610, 806), (1622, 780), (1680, 792), (1738, 778), (1750, 806)]), ['#f6e9c8', '#c9b384'])
        g.line([(1680, 794), (1680, 806)], 2, '#8a6a46')
        for i in range(5):
            g.line([(1630, 790 + i * 3), (1670, 794 + i * 2.4)], 1.4, '#6d5236', .6)
            g.line([(1690, 794 + i * 2.4), (1732, 788 + i * 3)], 1.4, '#6d5236', .6)
        den_dia(g, 1790, 806, 15)
        falloff(g, VX, 700, 1300, '#140b0c', .5, inner=.3)
        warm(g, 1770, 790, 300, '#ffb45e', .4)

    def front(g):
        ngon(g, 1790, 798, 28, 150, .7)
        n = int(60 * tro)                                                        # tro giấy
        for i in range(n):
            r = g.rng(f'tro{i}')
            u = (g.t * r.uniform(.03, .07) + r.random()) % 1.
            x = r.uniform(200, 1800) + 60 * math.sin(g.t * .5 + i)
            y = lerp(-60, 900, u)
            w = r.uniform(5, 13)
            with g.at(x, y, rot=80 * math.sin(g.t * .9 + i)):
                Q(g, [(-w, -w * .3), (w * .8, -w * .5), (w, w * .3), (-w * .7, w * .5)], '#2a2422' if i % 3 else '#6d625c', .9)
                if troi == 'lua' and i % 4 == 0:
                    g.line([(-w, -w * .3), (w * .8, -w * .5)], 2, '#ff9a4a')

    def near(g):
        for x, sg in ((-510, 1), (1990, -1)):
            for i in range(9):
                c = ('#8f4a34', '#a5703f', '#6d4a34', '#b98a54')[i % 4]
                B(g, x, 1420 - (i + 1) * 74, 380 + 20 * (i % 3), 68, truoc(c), r=6)

    b.layer(.70, dan_kho(end, y1=900), live=True)          # sát độ sâu của hẻm để cửa sổ không trượt mất sau kệ
    b.layer(.74, canyon)
    b.layer(.75, rays, live=True)
    b.layer(.76, lamp, live=True)
    b.layer(1., floor)
    b.layer(1., things)
    b.layer(1.01, front, live=True)
    b.layer(1.6, near, blur=12)
    b.light(VX, 520, 720, SANG, .34, flicker=.0 if troi != 'lua' else .2, depth=.3)
    if den:
        b.light(VX, 310, 460, '#ffc06a', .22, flicker=.08, depth=.76)


# ================================================================ HC-BG-054
@asset('HC-BG-054', 'Đường núi tuyết tan lên Maragha', era='MED', basis='đường núi tây bắc Iran lên Maragha, xuân 1259, thời xây đài thiên văn: dốc chữ chi, suối tuyết tan, cây mơ nở sớm, núi Sahand phủ tuyết', look='cq_som_mai')
def duong_maragha(b, troi='sang', doan=True, tuyet=.6):
    """Đường núi là gờ hẹp trước mặt, bên kia khe suối là sườn dốc có đường chữ chi lên đồi đài thiên văn. Mark: 'trai', 'giua', 'moc' cạnh cột đá xếp bên phải.
    troi: 'sang' | 'chieu' | 'dem'; doan: đoàn lừa chở sách bò trên chữ chi; tuyet 0..1: tuyết còn lại."""
    b.floor = 896
    b.mark('trai', 540)
    b.mark('giua', 970)
    b.mark('moc', 1480)
    dem = troi == 'dem'

    def sky(g):
        q = dict(sang=['#5f9ccc', '#a9cfe2', '#f2ecd8'], chieu=['#6d83b4', '#e2ac98', '#ffc27a'], dem=['#0f1836', '#20356a', '#5470a8'])[troi]
        g.vgrad(-500, -300, 2920, 900, q)
        if dem:
            stars(g, -500, 2420, -280, 400, 260, a=1.)
        else:
            may_dun(g, 420, 70, 280, 50, key='sahand')
            may_dun(g, 1640, 10, 240, 40, key='sahand2')

    def peaks(g):
        T = (lambda c: mix(c, '#223769', .55)) if dem else (lambda c: c)
        p = nui(g, 330, 330, T('#8ba3c2'), 'sahand', .0036, T('#c4d0d8'), 640, gai=.85, vien=T('#ffffff'))
        suon(g, p, T('#5f7ba6'), T('#ffffff'), 'sườn sahand', 220, .5)
        tuyet_dinh(g, p, 150, T('#f7fafc'), T('#a5bcd8'), 'tuyết sahand')

    def valley(g):
        """Hai lớp đồi thấp lấp đáy thung lũng giữa hai sườn."""
        T = (lambda c: mix(c, '#223769', .55)) if dem else (lambda c: c)
        nui(g, 610, 90, T('#a9b3a0'), 'thung xa', .005, T('#c9cbb0'), 780)
        nui(g, 690, 80, T('#a09a70'), 'thung gần', .007, T('#b5aa80'), 940)
        rnd = g.rng('tuyết thung')
        for _ in range(int(30 * tuyet)):
            x, y = rnd.uniform(-400, 1200), rnd.uniform(620, 860)
            fill(g, O(x, y, rnd.uniform(16, 60), rnd.uniform(3, 8)), [T('#ffffff'), T('#cfdcea')])

    ZZ = [(1240, 850), (1700, 742), (1040, 668), (1520, 596), (1120, 534), (1420, 482), (1190, 438), (1300, 398)]

    def slope(g):
        """Sườn đồi lớn bên phải, đường chữ chi, đài thiên văn dang dở trên đỉnh."""
        top = [(560, 900), (700, 780), (800, 660), (900, 560), (1010, 470), (1130, 400), (1230, 366), (1350, 362), (1470, 400), (1640, 470), (1850, 540), (2100, 590), (2420, 640), (2420, 900)]
        p = S(top)
        fill(g, p, ['#b5a584', '#a58f6a', '#8a7450'], (0, 360), (0, 900))
        tex(g, p, 'dat', 1.8, .32, 'Overlay')
        rnd = g.rng('sườn')
        with g.clip(p):
            for i in range(60):                                                  # rãnh xói và cỏ non
                x, y = rnd.uniform(620, 2400), rnd.uniform(400, 840)
                g.curve([(x, y), (x + (x - 1290) * .05, y + 40), (x + (x - 1290) * .12, y + rnd.uniform(70, 130))], rnd.uniform(3, 10), rnd.choice(('#7a6446', '#93a05c', '#cbbd98')), .42)
            for i in range(int(52 * tuyet)):                                      # mảng tuyết còn sót
                x, y = rnd.uniform(640, 2400), rnd.uniform(372, 860)
                w = rnd.uniform(18, 74) * (.5 + (y - 360) / 500)
                fill(g, S([(x - w, y), (x - w * .4, y - w * .22), (x + w * .5, y - w * .16), (x + w, y + 4), (x + w * .3, y + w * .16), (x - w * .5, y + w * .12)]), ['#ffffff', '#c9d8ea'])
        for i, (a, d) in enumerate(zip(ZZ, ZZ[1:])):                              # đường chữ chi
            w = lerp(26, 7, i / 6)
            m = ((a[0] + d[0]) / 2, (a[1] + d[1]) / 2 + 8)
            g.curve([a, m, d], w + 7, '#6d5638', .7)
            g.curve([(a[0], a[1] - 3), (m[0], m[1] - 3), (d[0], d[1] - 3)], w, '#efe0b8')
        # đài thiên văn: khối tròn gạch, giàn giáo, vòm dở
        x, y = 1300, 372
        B(g, x - 62, y - 58, 124, 60, '#c98f62', k=.35)
        E(g, x, y - 58, 62, 9, '#e2b080')
        fill(g, S([(x - 50, y - 60), (x - 44, y - 92), (x - 16, y - 112), (x + 4, y - 112), (x + 4, y - 60)]), ['#4fa5a8', '#2f7478'])
        for k in range(4):
            g.line([(x + 14 + k * 14, y - 60), (x + 14 + k * 14, y - 118)], 2.4, '#7a5c3c')
        g.line([(x + 8, y - 96), (x + 62, y - 96)], 2.4, '#7a5c3c')
        B(g, x + 84, y - 26, 74, 30, '#d9b88a', k=.3)
        B(g, x - 146, y - 14, 64, 30, '#d9b88a', k=.3)
        if doan:                                                                 # đoàn lừa chở sách
            for i in range(11):
                u = i / 11 * 2.6 + .25
                k = int(u)
                a, d = ZZ[k], ZZ[k + 1]
                t = u - k
                px, py = lerp(a[0], d[0], t), lerp(a[1], d[1], t) + 8 * 4 * t * (1 - t) * .5
                h = lerp(64, 34, u / 3)
                f = 1 if d[0] > a[0] else -1
                if i % 3 == 0:
                    bong_nguoi(g, px, py, h, dan(g, i), f'đoàn{i}', f=f)
                else:                                                            # lừa nhỏ
                    for q in (-.3, -.18, .2, .32):
                        g.line([(px + q * h, py - h * .3), (px + q * h, py)], h * .06, '#5e4e42')
                    E(g, px, py - h * .40, h * .40, h * .16, '#7d6a5a')
                    E(g, px, py - h * .50, h * .24, h * .20, '#a5583a' if i % 2 else '#b59a66')
                    g.line([(px + f * h * .34, py - h * .44), (px + f * h * .52, py - h * .66)], h * .12, '#7d6a5a')
                    E(g, px + f * h * .60, py - h * .66, h * .13, h * .08, '#6d5a4c')
        if dem:
            nhuom(g, a=.3)
            g.glow(1300, 340, 120, '#ffb45e', .7)

    def left_bank(g):
        """Sườn trái có thông lùn, khe suối ở giữa, thác tuyết tan."""
        p = S([(-500, 560), (-200, 600), (120, 650), (330, 730), (520, 830), (640, 900), (-500, 900)])
        fill(g, p, ['#a59a78', '#7d6c4c'])
        tex(g, p, 'dat', 1.7, .3, 'Overlay')
        for x, y, h in ((-330, 620, 260), (-190, 640, 190), (-60, 660, 240), (90, 690, 180), (210, 726, 130)):
            thong(g, x, y, h, '#5e7a5a', f'maragha{x}', .34, 7, tuyet='#eef3f8' if tuyet > .3 else None)
        up = [(470, 640), (560, 700), (610, 760), (700, 810), (760, 900)]
        dn = [(500, 636), (620, 690), (700, 750), (800, 800), (960, 900)]
        fill(g, S(up + dn[::-1]), ['#f2f8fa', '#9fc4d6', '#5f94b0'])
        rnd = g.rng('suối')
        for i in range(26):
            v = rnd.random()
            x = lerp(500, 840, v) + rnd.uniform(-20, 20) * (1 + v)
            y = lerp(646, 890, v)
            g.line([(x, y), (x + 20 + 30 * v, y + 12)], 2 + 3 * v, '#ffffff', .7)
        for x, y, r in ((520, 710, 20), (640, 800, 30), (800, 780, 26), (690, 870, 34), (900, 868, 30)):
            fill(g, S([(x - r, y + 6), (x - r * .7, y - r * .5), (x + r * .2, y - r * .66), (x + r, y), (x + r * .8, y + 8)]), ['#c4bca8', '#6d665a'])
        if dem:
            nhuom(g, a=.3)

    def water(g):
        lap_lanh(g, 520, 900, 690, 890, '#ffffff', .9, 30, w0=8, w1=36)
        drift(g, 610, 40, '#ffffff' if not dem else '#8fa5d0', .22, 5, 8.)

    def road(g):
        ground(g, 852, '#a88f66', pebbles=120, a=.32)
        rnd = g.rng('đường')
        for y in (900, 960):
            g.curve([(-500, y + 16), (400, y - 4), (1300, y + 6), (2420, y - 8)], 18, '#7a6242', .34, blur=4)
        for i in range(int(12 * tuyet)):
            x, y = rnd.choice((rnd.uniform(-450, 420), rnd.uniform(1500, 2380), rnd.uniform(420, 1500))), rnd.choice((872, 1010, 1050))
            w = rnd.uniform(60, 170)
            fill(g, S([(x - w, y), (x - w * .4, y - w * .10), (x + w * .5, y - w * .08), (x + w, y + 3), (x + w * .3, y + w * .09), (x - w * .5, y + w * .07)]), ['#ffffff', '#c4d4e6'])
        for x, y, w in ((760, 936, 130), (1230, 968, 160)):                         # vũng tuyết tan
            fill(g, O(x, y, w, w * .11), ['#cfe2ec', '#7f9fb4'] if not dem else ['#5a76ae', '#2f4a80'])
        for x0, x1 in ((-480, 460), (1540, 2400)):
            grass(g, x0, x1, 868, 30, '#93a45c', f'cỏ non{x0}', 100, 2.8, 9)
        if dem:
            nhuom(g, a=.3)
        fade_top(g, 848, 864)

    def things(g):
        """Cột đá xếp mốc đường bên phải, cây mơ nở sớm bên trái."""
        rnd = g.rng('mốc')
        contact(g, 1660, 898, 90, 10, .45)
        y = 898
        for i, w in enumerate((150, 132, 118, 100, 84, 66, 48, 32)):
            h = rnd.uniform(24, 34)
            x = 1660 + rnd.uniform(-8, 8)
            c = shade('#b5ab98', rnd.uniform(-.18, .14))
            fill(g, S([(x - w / 2, y), (x - w * .52, y - h * .5), (x - w * .40, y - h), (x + w * .36, y - h * 1.02), (x + w * .53, y - h * .45), (x + w * .46, y)]), [shade(c, .25), shade(c, -.32)])
            y -= h * .94
        bare_tree(g, 250, 892, 470, 'mơ', '#6d5648', w=34, spread=38, levels=6)
        for i in range(190):                                                     # hoa mơ hồng nhạt
            a, r = rnd.uniform(-2.8, -.35), rnd.uniform(90, 235)
            x, yy = 250 + r * math.cos(a) * 1.05, 610 + r * math.sin(a) * .95
            E(g, x, yy, rnd.uniform(5, 9), rnd.uniform(4, 8), rnd.choice(('#ffe6e6', '#f6c4cc', '#fff6f2')), .95)
        if dem:
            nhuom(g, a=.3)

    def petals(g):
        for i in range(10):
            r = g.rng(f'cánh mơ{i}')
            u = (g.t * .05 + r.random()) % 1.
            E(g, 180 + 700 * u + 20 * math.sin(g.t + i), lerp(480, 890, u) + 12 * math.sin(g.t * 1.6 + i), 5, 3.4, '#ffe0e4', math.sin(math.pi * u), rot=60 * math.sin(g.t * 2 + i))

    def near(g):
        fill(g, S([(1880, 1420), (1920, 1100), (2040, 980), (2200, 960), (2420, 1020), (2420, 1420)]), [truoc('#b5ab98'), truoc('#5e574c')])
        fill(g, S([(1960, 1060), (2040, 984), (2200, 960), (2330, 990), (2200, 1010), (2080, 1020)]), [truoc('#f4f7fb'), truoc('#c4d4e6')])

    b.layer(.05, dan_kho(sky), live=True)
    b.layer(.16, dan_kho(peaks), live=True)
    b.layer(.34, valley)
    b.layer(.56, slope)
    b.layer(.74, left_bank)
    b.layer(.75, water, live=True)
    b.layer(1., road)
    b.layer(1., things)
    b.layer(.98, petals, live=True)
    b.layer(1.6, near, blur=12)
    if not dem:
        b.light(1700, 60, 1000, '#fff0c8', .26, depth=.1)
